import json
import tempfile
import unittest
from pathlib import Path
from shutil import copytree

from tools.validate import ROOT, validate


class ValidationTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name in ("schemas", "templates"):
            copytree(ROOT / name, self.root / name)

    def record(self, folder, template, name, **updates):
        data = json.loads((self.root / "templates" / f"{template}.meta.json").read_text())
        data.update(updates)
        location = self.root / folder
        location.mkdir(parents=True, exist_ok=True)
        (location / f"{name}.md").write_text("# Demonstration\n")
        (location / f"{name}.meta.json").write_text(json.dumps(data))
        return data

    def test_bootstrap(self):
        self.assertEqual(validate(self.root), (7, 0))

    def test_proposed_principle(self):
        self.record("philosophy", "principle", "one")
        self.assertEqual(validate(self.root), (7, 1))

    def test_duplicate_id(self):
        self.record("philosophy", "principle", "one")
        self.record("philosophy", "principle", "two")
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            validate(self.root)

    def test_undefined_reference(self):
        self.record("rules", "rule", "one")
        with self.assertRaisesRegex(ValueError, "invalid reference PRIN"):
            validate(self.root)

    def test_invalid_enum_and_unknown_field(self):
        self.record("rules", "rule", "one", strength="OPTIONAL")
        with self.assertRaisesRegex(ValueError, "invalid value"):
            validate(self.root)
        self.record("rules", "rule", "one", invented=True)
        with self.assertRaisesRegex(ValueError, "unexpected"):
            validate(self.root)

    def test_misplaced_record_and_missing_companion(self):
        self.record("rules", "principle", "one")
        with self.assertRaisesRegex(ValueError, "misplaced"):
            validate(self.root)
        (self.root / "rules" / "one.md").unlink()
        with self.assertRaisesRegex(ValueError, "missing Markdown companion"):
            validate(self.root)

    def test_approval_required(self):
        self.record("philosophy", "principle", "one", status="approved")
        with self.assertRaisesRegex(ValueError, "matching author decision"):
            validate(self.root)

    def test_approval_does_not_cover_new_revision(self):
        self.record("philosophy", "principle", "one", status="approved", decision="DEC-0001")
        self.record("decisions", "approval", "one")
        self.assertEqual(validate(self.root), (7, 2))
        self.record("philosophy", "principle", "one", revision="2", status="approved", decision="DEC-0001")
        with self.assertRaisesRegex(ValueError, "revision"):
            validate(self.root)

    def test_rule_needs_approved_principle(self):
        self.record("philosophy", "principle", "one")
        self.record("rules", "rule", "one", status="approved", decision="DEC-0001")
        self.record("decisions", "approval", "one", subject="RULE-0001")
        with self.assertRaisesRegex(ValueError, "approved parent principles"):
            validate(self.root)

    def test_m0_forbids_canonical(self):
        self.record("corpus", "example", "one", classification="canonical")
        with self.assertRaisesRegex(ValueError, "canonical corpus forbidden"):
            validate(self.root)
