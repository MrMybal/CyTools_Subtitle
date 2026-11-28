"""Official NVIDIA Parakeet TDT v3 weights and isolated CPU transcription."""

import hashlib
import importlib.util
import os
import math
from pathlib import Path
import re
import subprocess
import sys
import wave

from cytools_core import CyToolError
from cytools_core.model_assets import package, present

MODEL_ID = "parakeet-tdt-0.6b-v3"
NAME = "NVIDIA Parakeet TDT 0.6B v3"
REPOSITORY = "nvidia/parakeet-tdt-0.6b-v3"
REVISION = "541d1f99c6b0c3cd0b11a95167540bb8edefd82b"
PAGE = "https://huggingface.co/" + REPOSITORY
LICENSE = "CC-BY-4.0"
SAMPLE_RATE = 16000

FILES = (
    ("model.safetensors", 2508311120, "3a2026366188c8c68598edbbff92f8d11590a08e0ae2e6775544e7b07d6a5e11"),
    ("config.json", 1153, "e747b85e1bdfd300c8b8ac63bac8dd5221f8fe9bc275b48d06c735fcd6971b6e"),
    ("generation_config.json", 289, "b141de6ec6d7f982ece13f98f604e3fe1807ea9c0e839185d0ab7064604209d0"),
    ("processor_config.json", 392, "8346a93a3b987fa1dec57a78f045cd0817d21786589a5a096b41a57a446fd1d7"),
    ("tokenizer.json", 1159960, "bd321b096832a3f270bd3b2a88823957920f1a5c5ada71114a26ea729d0cbe91"),
    ("tokenizer_config.json", 290, "0b2fe0037599ee335f0b972fa682bf0ece74e4ccfec755cb7daa3405d3d3e874"),
)


def directory(root):
    return Path(root) / "data/models/speech" / MODEL_ID


def contract():
    # Use the same package identity as AIChat so either Tool can supply the weights.
    return package("Parakeet TDT 0.6B v3 (25 languages, French included)",
                   [{"path": name, "size": size, "sha256": digest} for name, size, digest in FILES],
                   repository=REPOSITORY, revision=REVISION,
                   classification={"format": "safetensors", "architecture": "parakeet", "modality": "audio"})


def complete(root):
    return present(root, contract()["files"])


def verify(path, cancellation=None):
    path = Path(path).resolve()
    hashes = {}
    for name, size, expected in FILES:
        file = path / name
        if not file.is_file() or file.stat().st_size != size:
            raise ValueError("Missing or incomplete NVIDIA Parakeet file: " + name)
        digest = hashlib.sha256()
        with file.open("rb") as stream:
            while block := stream.read(4 * 1024**2):
                if cancellation is not None:
                    cancellation.check()
                digest.update(block)
        if digest.hexdigest() != expected:
            raise ValueError("NVIDIA Parakeet SHA-256 mismatch: " + name)
        hashes[name] = expected
    return {"path": str(path), "sha256": hashes, "format": "safetensors",
            "license": LICENSE, "source": PAGE}


def download(ctx, root):
    from cytools_core.downloads import DownloadManager

    manager = DownloadManager(directory(root))
    total = sum(size for _, size, _ in FILES)
    received = 0
    for name, size, digest in FILES:
        result = manager.download(
            name, f"{PAGE}/resolve/{REVISION}/{name}", size=size, sha256=digest,
            revision=REVISION, cancellation=ctx.cancellation,
            progress=lambda current, _: ctx.progress(5 + 92 * (received + current) / total,
                                                      currentStep="Downloading NVIDIA Parakeet"),
        )
        if result["state"] != "Completed":
            raise CyToolError("DownloadFailed", "NVIDIA Parakeet download did not complete", recoverable=True)
        received += size
    ctx.progress(98, currentStep="Verifying NVIDIA Parakeet")
    return verify(directory(root), ctx.cancellation)



def audio_directory(root):
    return Path(root) / "runtime/components/parakeet-audio-0.11.0"


def audio_ready(root):
    return ((audio_directory(root) / "librosa/__init__.py").is_file()
            or importlib.util.find_spec("librosa") is not None)


def activate_audio(root):
    path = audio_directory(root)
    if path.is_dir():
        sys.path.insert(0, str(path))


def install_audio(root, destination):
    from runtime_components import PIP_SHA256, PIP_WHEEL

    root, destination = Path(root).resolve(), Path(destination).resolve()
    base = audio_directory(root).parent.resolve()
    if (destination.parent.parent != base or not destination.parent.name.startswith(".parakeet-audio-")
            or destination.name != "verified" or destination.exists()):
        raise ValueError("Expected a private Parakeet staging directory")
    wheel = root / "app/packages" / PIP_WHEEL
    if hashlib.sha256(wheel.read_bytes()).hexdigest() != PIP_SHA256:
        raise RuntimeError("The bundled installer wheel failed SHA-256 verification")
    bootstrap = ("import sys; sys.path.insert(0, sys.argv.pop(1)); "
                 "from pip._internal.cli.main import main; raise SystemExit(main(sys.argv[1:]))")
    options = ["install", "--isolated", "--disable-pip-version-check", "--keyring-provider", "disabled",
               "--index-url", "https://pypi.org/simple", "--only-binary=:all:", "--no-deps", "--no-compile",
               "--target", str(destination), "-r", str(root / "app/requirements-parakeet-audio.txt")]
    subprocess.run([sys.executable, "-c", bootstrap, str(wheel), *options],
                   stdout=sys.stderr, stderr=sys.stderr, check=True,
                   creationflags=0x08000000 if os.name == "nt" else 0)
    sys.path.insert(0, str(destination))
    import librosa
    filters = librosa.filters.mel(sr=SAMPLE_RATE, n_fft=512, n_mels=80)
    if filters.shape != (80, 257):
        raise RuntimeError("Parakeet audio runtime probe failed")
    return {"verified": True}


def word_timings(tokens, seconds):
    """Group pieces emitted by the official decoder using its word boundaries."""
    words = []
    current = None
    for token in tokens:
        start, end = float(token["start"]), float(token["end"])
        if not (math.isfinite(start) and math.isfinite(end) and 0 <= start <= end):
            raise ValueError("Invalid timing from NVIDIA Parakeet")
        start, end = min(start, seconds), min(end, seconds)
        for part in re.split(r"(\s+)", token["token"]):
            if part.isspace():
                if current:
                    words.append(current)
                    current = None
            elif part:
                if current is None:
                    current = {"text": part, "start": start, "end": end}
                else:
                    current["text"] += part
                    current["end"] = max(end, current["end"])
    if current:
        words.append(current)
    return words


def transcribe(request):
    # Import the model only inside the cancellable media worker.
    import numpy as np
    import torch
    from transformers import AutoProcessor, ParakeetForTDT

    torch.set_num_threads(request["threads"])
    model_path = request["model_path"]
    processor = AutoProcessor.from_pretrained(model_path, local_files_only=True)
    model = ParakeetForTDT.from_pretrained(
        model_path, local_files_only=True, use_safetensors=True, dtype=torch.float32,
    ).eval()
    width = request["chunk_seconds"]
    half_overlap = request["overlap_seconds"] / 2
    words, chunks = [], []
    with wave.open(request["audio"], "rb") as audio, torch.inference_mode():
        duration = audio.getnframes() / SAMPLE_RATE
        for index in range(math.ceil(duration / width)):
            core_start = index * width
            core_end = min(duration, core_start + width)
            first = round(max(0, core_start - half_overlap) * SAMPLE_RATE)
            last = round(min(duration, core_end + half_overlap) * SAMPLE_RATE)
            audio.setpos(first)
            samples = np.frombuffer(audio.readframes(last - first), dtype="<i2").astype(np.float32) / 32768
            left, right = first / SAMPLE_RATE, last / SAMPLE_RATE
            chunks.append({"start": left, "end": right, "engine": "transformers", "backend": MODEL_ID})
            if len(samples) < SAMPLE_RATE // 5:
                continue
            inputs = processor(samples, sampling_rate=SAMPLE_RATE, return_tensors="pt")
            output = model.generate(**inputs)
            text, tokens = processor.decode(output.sequences.cpu(), durations=output.durations.cpu(),
                                            skip_special_tokens=True)
            timings = word_timings(tokens[0], right - left)
            if text[0].strip() and not timings:
                raise ValueError("NVIDIA Parakeet returned text without word timings")
            for word in timings:
                start, end = left + word["start"], left + word["end"]
                if core_start <= (start + end) / 2 < core_end:
                    words.append({"text": word["text"], "start": round(start, 3),
                                  "end": round(min(duration, max(end, start + .04)), 3)})
    return {"words": words, "chunks": chunks}
