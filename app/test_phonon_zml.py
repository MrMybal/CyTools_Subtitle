"""Exercise the public Subtitle API with a controlled Phonon launcher."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
import unittest
from unittest.mock import patch
import wave

import tool

STUB = '''
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time
import wave

p = argparse.ArgumentParser()
for flag in ("backend", "expected-pjrt", "expected-device", "encoder", "tdt", "probe", "tokenizer", "audio", "scratch"):
    p.add_argument("--" + flag, required=True)
p.add_argument("--chunk-seconds", type=float, required=True)
p.add_argument("--overlap-seconds", type=float, required=True)
a = p.parse_args()
assert a.chunk_seconds == 5 and a.overlap_seconds == 2
with wave.open(a.audio, "rb") as audio:
    assert audio.getframerate() == 16000 and audio.getnchannels() == 1 and audio.getsampwidth() == 2
    assert audio.getnframes() == 96000
mode = Path(a.encoder).read_text(encoding="utf-8")
if mode == "cancel":
    child = subprocess.Popen([sys.executable, "-B", "-c", "import time; time.sleep(60)"])
    Path(a.encoder).with_suffix(".pid").write_text(str(child.pid), encoding="ascii")
    time.sleep(60)
if mode == "exit":
    sys.exit("test launcher failure")
print(json.dumps({
    "seconds": 6, "text": "Bonjour tout le monde.",
    "words": [{"text": "Bonjour", "start": .3, "end": .8}, {"text": "tout le monde.", "start": 5.2, "end": 5.7}],
    "segments": [{"start": 0, "end": 5, "window_start": 0, "window_end": 6},
                 {"start": 5, "end": 6, "window_start": 4, "window_end": 6}],
    "placement": {"backend": a.backend, "pjrt": a.expected_pjrt if mode != "wrong-device" else "cpu",
                  "device": a.expected_device, "shards": 1},
}))
'''


class PhononZmlTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory(prefix="subtitle-zml-test-")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.config = self.root / "phonon.json"
        self.encoder = self.root / "encoder.safetensors"
        self.encoder.write_text("ok", encoding="utf-8")
        launcher = self.root / "launcher.py"
        launcher.write_text(STUB, encoding="utf-8")
        self.config.write_text(json.dumps({
            "python": sys.executable, "launcher": str(launcher), "probe": str(launcher),
            "tokenizer": str(launcher), "backend": "cuda", "expected_pjrt": "iree_cuda",
            "expected_device": "RTX 3090", "models": {"phonon-2.5": {
                "encoder": str(self.encoder), "tdt": str(launcher)
            }}
        }), encoding="utf-8")
        media = self.root / "audio.wav"
        with wave.open(str(media), "wb") as audio:
            audio.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
            audio.writeframes(bytes(96000 * 2))
        self.parameters = {"media": str(media), "model": "phonon-2.5", "asr_engine": "zml",
                           "chunk_seconds": 5, "overlap_seconds": 2, "auto_timing": False}
        self.addCleanup(patch.stopall)
        patch.dict(os.environ, {"CYTOOLS_PHONON_ZML_CONFIG": str(self.config),
                                "PYTHONDONTWRITEBYTECODE": "1"}).start()
        patch("shared_models.shared_phonon", return_value=None).start()
        patch.object(tool, "ROOT", self.root).start()
        patch.object(tool, "MODELS", self.root / "models.json").start()

    def test_generation_configuration_round_trip(self):
        from cytools_core import load_manifest
        from desktop import defaults, restore_form
        from generation_config import load, recipe, save

        manifest = load_manifest(tool.APP / "CyTool.json")
        self.assertEqual(defaults()["asr_engine"], "fermion")
        form = defaults() | self.parameters
        path = self.root / "preset.json"
        save(path, recipe(manifest, "transcribe", form))
        restored = {}
        restore_form(restored, load(path, manifest))
        self.assertEqual(restored, form)

    def test_public_cli_exports(self):
        params = self.root / "params.json"
        params.write_text(json.dumps(self.parameters), encoding="utf-8")
        output = self.root / "exports"
        output.mkdir()
        result = subprocess.run([sys.executable, "-B", str(tool.APP / "tool.py"),
                                 "--data-dir", str(self.root / "cli-jobs"), "invoke", "transcribe",
                                 "--params-file", str(params), "--export-dir", str(output), "--timeout", "40"],
                                capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        document = json.loads(next(output.rglob("subtitles.json")).read_text(encoding="utf-8"))
        self.assertEqual(document["placement"]["pjrt"], "iree_cuda")
        self.assertEqual(document["words"][1], {"text": "tout le monde.", "start": 5.2, "end": 5.7})
        self.assertEqual([(c["start"], c["end"]) for c in document["chunks"]], [(0, 6), (4, 6)])
        self.assertIn("00:00:05,200 -->", next(output.rglob("subtitles.srt")).read_text(encoding="utf-8"))
        self.assertIn("00:00:05.200 -->", next(output.rglob("subtitles.vtt")).read_text(encoding="utf-8"))

    def test_job_rejects_wrong_placement_bad_options_and_missing_runtime(self):
        with tool.create_runtime(self.root / "jobs") as runtime:
            actor = runtime.authenticate(runtime.create_client("Phonon ZML test")["token"])
            session = runtime.create_session(actor)["sessionId"]

            def assert_error(code, **changes):
                job = runtime.submit(actor, session, "transcribe", self.parameters | changes)
                result = runtime.wait(actor, job["jobId"], timeout=30)
                self.assertEqual(result["state"], "Failed", result)
                self.assertEqual(result["error"]["code"], code)
                self.assertFalse(list(Path(result["workspace"]).rglob("phonon-zml-*")))
                self.assertFalse(list(Path(result["workspace"]).rglob("subtitles.srt")))

            assert_error("InvalidParameters", hotwords=["Bonjour"])
            assert_error("InvalidParameters", chunk_seconds=28, overlap_seconds=4)
            assert_error("ModelNotInstalled", model="phonon-2")
            assert_error("ModelNotInstalled", asr_engine="fermion")
            self.encoder.write_text("wrong-device", encoding="utf-8")
            assert_error("BackendError")
            self.encoder.write_text("exit", encoding="utf-8")
            assert_error("BackendError")
            del os.environ["CYTOOLS_PHONON_ZML_CONFIG"]
            assert_error("MissingDependency")
            runtime.finish_task(actor, session)

    def test_cancellation_stops_launcher_and_removes_scratch(self):
        import psutil

        self.encoder.write_text("cancel", encoding="utf-8")
        with tool.create_runtime(self.root / "jobs") as runtime:
            actor = runtime.authenticate(runtime.create_client("Phonon ZML cancellation")["token"])
            session = runtime.create_session(actor)["sessionId"]
            job = runtime.submit(actor, session, "transcribe", self.parameters)["jobId"]
            pid_file = self.encoder.with_suffix(".pid")
            deadline = time.monotonic() + 20
            while not pid_file.is_file() and time.monotonic() < deadline:
                current = runtime.get_job(actor, job)
                self.assertNotEqual(current["state"], "Failed", current)
                time.sleep(.05)
            child = int(pid_file.read_text(encoding="ascii"))
            runtime.cancel(actor, job)
            result = runtime.wait(actor, job, timeout=20)
            self.assertEqual(result["state"], "Cancelled", result)
            self.assertFalse(psutil.pid_exists(child))
            self.assertFalse(list(Path(result["workspace"]).rglob("phonon-zml-*")))
            runtime.finish_task(actor, session)


if __name__ == "__main__":
    unittest.main()
