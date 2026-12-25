import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
LEDGER = ROOT / "skills" / "whymemo-import" / "scripts" / "ledger.py"
SCOPE = {"store": "pilot", "project": "demo1", "source": "synthetic:7"}
FIRST = {"id": "turn-1", "revision": "a"}
SECOND = {"id": "turn-2", "revision": "b"}
KEY = "demo1/queue/release"


class ImportTest(unittest.TestCase):
    def setUp(self) -> None:
        local = ROOT / ".local"
        local.mkdir(exist_ok=True)
        home = TemporaryDirectory(dir=local)
        self.addCleanup(home.cleanup)
        self.home = Path(home.name)

    def send(self, op: str, *, error: str = "", **payload: object) -> Any:
        result = subprocess.run(
            [sys.executable, "-B", LEDGER],
            cwd=self.home,
            env={**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home)},
            input=json.dumps({"op": op, **payload}),
            capture_output=True,
            encoding="utf-8",
            timeout=10,
        )
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
            return None
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_partial_coverage_empty_range_reorder_and_append(self) -> None:
        first, second = self.send("check", **SCOPE, units=[FIRST, SECOND])
        for op in ("stage", "finish"):
            self.send(op, ticket=second["ticket"], keys=[])
        done, pending, new = self.send(
            "check", **SCOPE, units=[SECOND, FIRST, {"id": "turn-3", "revision": "c"}],
        )
        self.assertEqual(done["state"], "skip")
        self.assertEqual(done["keys"], [])
        self.assertEqual(pending["ticket"], first["ticket"])
        self.assertEqual(new["state"], "inspect")

    def test_interrupt_and_retry(self) -> None:
        (unit,) = self.send("check", **SCOPE, units=[FIRST])
        ticket = unit["ticket"]
        self.send("finish", ticket=ticket, keys=[], error="stage")
        self.send("stage", ticket=ticket, keys=[KEY, "demo1/facts/inline"])
        (retry,) = self.send("check", **SCOPE, units=[FIRST])
        self.assertEqual(retry["state"], "resume")
        self.assertIn(KEY, retry["planned"])
        self.send("finish", ticket=ticket, keys=[KEY], error="differ")
        self.send("finish", ticket=ticket, keys=retry["planned"])
        (done,) = self.send("check", **SCOPE, units=[FIRST])
        self.assertEqual(done["state"], "skip")
        self.assertEqual(done["keys"], retry["planned"])

    def test_new_revision_invalidates_ticket_and_retains_prior_keys(self) -> None:
        (old,) = self.send("check", **SCOPE, units=[FIRST])
        self.send("stage", ticket=old["ticket"], keys=[KEY])
        edited = dict(FIRST, revision="changed")
        (new,) = self.send("check", **SCOPE, units=[edited])
        self.assertEqual(new["previous"], [KEY])
        self.send("finish", ticket=old["ticket"], keys=[KEY], error="stale")
        for op in ("stage", "finish"):
            self.send(op, ticket=new["ticket"], keys=[KEY])
        (restored,) = self.send("check", **SCOPE, units=[FIRST])
        self.assertEqual(restored["state"], "inspect")
        self.assertEqual(restored["previous"], [KEY])

    def test_namespace_and_content_privacy(self) -> None:
        units = [{"id": "turn-1", "text": "PRIVATE-SYNTHETIC-EXCERPT"}]
        (unit,) = self.send("check", **SCOPE, units=units)
        for op in ("stage", "finish"):
            self.send(op, ticket=unit["ticket"], keys=[KEY])
        for field in SCOPE:
            (other,) = self.send("check", **{**SCOPE, field: "another"}, units=units)
            self.assertEqual(other["state"], "inspect")
        units[0]["text"] += " changed"
        (edited,) = self.send("check", **SCOPE, units=units)
        self.assertEqual(edited["state"], "inspect")
        for file in (self.home / ".whymemo").iterdir():
            self.assertNotIn(b"PRIVATE-SYNTHETIC-EXCERPT", file.read_bytes())
            self.assertNotIn(b"synthetic:7", file.read_bytes())
            if os.name == "posix":
                self.assertEqual(file.stat().st_mode & 0o077, 0)

    def test_invalid_batch_cannot_invalidate_checked_work(self) -> None:
        (first,) = self.send("check", **SCOPE, units=[FIRST])
        self.send("check", **SCOPE, units=[dict(FIRST, revision="b"), FIRST], error="duplicate")
        self.send("stage", ticket=first["ticket"], keys=["raw conversation"], error="technical")
        self.assertEqual(self.send("stage", ticket=first["ticket"], keys=[]), "staged")

    @unittest.skipUnless(os.name == "posix", "POSIX mode check")
    def test_refuse_shared_progress_directory(self) -> None:
        directory = self.home / ".whymemo"
        directory.mkdir()
        directory.chmod(0o755)
        self.send("check", **SCOPE, units=[FIRST], error="restrict ledger")
        self.assertFalse((directory / "imports.sqlite3").exists())
