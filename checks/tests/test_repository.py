import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from checks.repository_checks import RepositoryChecks

ROOT = Path(__file__).resolve().parents[2]
VALID = """---
name: sample
description: Check a synthetic decision.
---

Read [the evidence](references/evidence.md).
"""


class RepositoryTest(unittest.TestCase):
    def test_working_tree(self) -> None:
        self.assertEqual(RepositoryChecks(root=ROOT).run(), [])


class SyntheticSkillTest(unittest.TestCase):
    def setUp(self) -> None:
        local = ROOT / ".local"
        local.mkdir(exist_ok=True)
        temp = TemporaryDirectory(dir=local)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        self.skill = self.root / "skills" / "sample"
        self.doc = self.skill / "SKILL.md"
        self.evidence = self.skill / "references" / "evidence.md"
        self.evidence.parent.mkdir(parents=True)
        self.evidence.write_text("# Synthetic evidence\n", encoding="utf-8")
        self.doc.write_text(VALID, encoding="utf-8")
        self.checks = RepositoryChecks(root=self.root)

    def test_complete_install(self) -> None:
        self.assertEqual(self.checks.run(), [])

    def test_invalid_metadata(self) -> None:
        for bad, expected in [
            (VALID.replace("description:", "unknown:"), "description"),
            (VALID.replace("name: sample", "name: ["), "YAML"),
            (VALID.replace("name: sample", "name: other"), "must match"),
        ]:
            with self.subTest(expected=expected):
                self.doc.write_text(bad, encoding="utf-8")
                self.assertIn(expected, "\n".join(self.checks.run()))

    def test_missing_manifest(self) -> None:
        self.doc.rename(self.skill / "draft.md")
        self.assertIn("missing SKILL.md", "\n".join(self.checks.run()))

    def test_import_needs_both_client_guards(self) -> None:
        self.check_client_guards(name="whymemo-import")

    def test_audit_needs_both_client_guards(self) -> None:
        self.check_client_guards(name="whymemo-audit")

    def check_client_guards(self, name: str) -> None:
        folder = self.skill.rename(self.skill.with_name(name))
        manifest = folder / "SKILL.md"
        body = VALID.replace("name: sample", f"name: {name}")
        manifest.write_text(body, encoding="utf-8")
        self.assertIn("disable-model-invocation", "\n".join(self.checks.run()))
        manifest.write_text(
            body.replace("description:", "disable-model-invocation: true\ndescription:"),
            encoding="utf-8",
        )
        self.assertIn("agents/openai.yaml", "\n".join(self.checks.run()))
        policy = folder / "agents" / "openai.yaml"
        policy.parent.mkdir()
        policy.write_text("policy:\n  allow_implicit_invocation: true\n", encoding="utf-8")
        self.assertIn("allow_implicit_invocation", "\n".join(self.checks.run()))
        policy.write_text("policy:\n  allow_implicit_invocation: false\n", encoding="utf-8")
        self.assertEqual(self.checks.run(), [])

    def test_missing_resource_and_script(self) -> None:
        self.evidence.rename(self.skill / "elsewhere.md")
        self.doc.write_text(VALID + "Run `scripts/probe.py`.\n", encoding="utf-8")
        errors = "\n".join(self.checks.run())
        self.assertIn("references/evidence.md", errors)
        self.assertIn("scripts/probe.py", errors)

    def test_checkout_only_link_fails_in_separate_install(self) -> None:
        (self.root / "README.md").write_text("# Root\n", encoding="utf-8")
        self.doc.write_text(VALID + "[Guide](../../README.md)\n", encoding="utf-8")
        self.assertIn("../../README.md", "\n".join(self.checks.run()))

    def test_document_integrity(self) -> None:
        (self.root / "README.md").write_text(
            "![Missing](bad.png) \n\n| File |\n| --- |\n| [Link](gone.md) |\n"
            "\n```\n[Example](ignore.md)\n```\n",
            encoding="utf-8",
        )
        errors = "\n".join(self.checks.run())
        self.assertIn("bad.png", errors)
        self.assertIn("gone.md", errors)
        self.assertIn("README.md:1: trailing whitespace", errors)
        self.assertNotIn("ignore.md", errors)
