"""Bridge to an operator-configured Phonon ZML installation."""
import json
import math
import os
from pathlib import Path
import subprocess
import sys

CONFIG_ENV = "CYTOOLS_PHONON_ZML_CONFIG"


def backend_config(model):
    def local_file(value):
        path = Path(value)
        if not path.is_absolute() or not path.is_file():
            raise ValueError(f"Expected an existing absolute file path: {path}")
        return str(path)

    path = local_file(os.environ[CONFIG_ENV])
    config = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    backend, pjrt, device = (config[key] for key in ("backend", "expected_pjrt", "expected_device"))
    if backend not in ("cpu", "cuda", "rocm", "vulkan"):
        raise ValueError("Invalid ZML backend")
    if not all(isinstance(value, str) and value.strip() for value in (pjrt, device)):
        raise ValueError("expected_pjrt and expected_device must be nonempty strings")
    weights = config["models"].get(model)
    if weights is None:
        return None
    files = {key: local_file(config[key]) for key in ("python", "launcher", "probe", "tokenizer")}
    files.update({key: local_file(weights[key]) for key in ("encoder", "tdt")})
    return dict(files, backend=backend, expected_pjrt=pjrt, expected_device=device)


def infer(request):
    config = request["config"]
    args = [config["python"], "-B", config["launcher"]]
    for key in ("probe", "tokenizer", "encoder", "tdt", "backend", "expected_pjrt", "expected_device"):
        args.extend(("--" + key.replace("_", "-"), config[key]))
    for key in ("audio", "scratch", "chunk_seconds", "overlap_seconds"):
        args.extend(("--" + key.replace("_", "-"), str(request[key])))

    env = os.environ.copy()
    env.update({key: request["scratch"] for key in ("TMP", "TEMP", "TMPDIR", "NUMBA_CACHE_DIR")})
    env.update({key: str(request["threads"]) for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")})
    result = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace",
                            env=env, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    if result.stderr:
        print(result.stderr[-8000:], file=sys.stderr)
    if result.returncode:
        raise RuntimeError(f"Phonon ZML exited with status {result.returncode}: {result.stderr[-2000:].strip()}")

    try:
        report = json.loads(result.stdout)
        placement = report["placement"]
        if (placement["backend"], placement["pjrt"], placement["shards"]) != (
            config["backend"], config["expected_pjrt"], 1
        ) or config["expected_device"].casefold() not in placement["device"].casefold():
            raise ValueError(f"Unexpected model placement: {placement}")

        duration = request["duration"]
        if not math.isclose(report["seconds"], duration, abs_tol=0.0001):
            raise ValueError("Duration differs from the normalized audio")
        segments = report.get("segments", [{"start": 0., "end": duration}])
        if not segments or ("segments" not in report and duration > request["chunk_seconds"]):
            raise ValueError("Missing segment timings")
        chunks, end = [], 0.
        for segment in segments:
            start, stop = segment["start"], segment["end"]
            left, right = segment.get("window_start", start), segment.get("window_end", stop)
            if not math.isclose(start, end, abs_tol=0.0001) or not 0 <= left <= start < stop <= right <= duration + 0.0001:
                raise ValueError("Invalid segment timings")
            chunks.append({"start": left, "end": min(duration, right), "engine": "zml", "backend": placement["backend"]})
            end = stop
        if not math.isclose(end, duration, abs_tol=0.0001):
            raise ValueError("Segments do not cover the full recording")
        words = report["words"]
        if not isinstance(words, list) or (report["text"].strip() and not words):
            raise ValueError("Missing word timings")
        for word in words:
            start, end = word["start"], word["end"]
            if not word["text"].strip() or not 0 <= start <= end <= duration + 0.0001:
                raise ValueError("Invalid word timings")
            word.update(start=min(start, duration), end=min(end, duration))
    except (AttributeError, KeyError, TypeError, ValueError) as exc:
        raise RuntimeError(f"Invalid Phonon ZML result: {exc}") from exc
    return {"words": words, "chunks": chunks, "placement": placement}
