import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from handoff_check import main, validate

SAMPLE = Path(__file__).resolve().parents[1] / "examples/handoff-pilot/record.json"

class HandoffCheckTests(unittest.TestCase):
    def fixture(self):
        return json.loads(SAMPLE.read_text(encoding="utf-8"))

    def test_blocked_example_is_well_formed(self):
        self.assertEqual(validate(self.fixture()), [])

    def test_claiming_done_with_blocker_fails(self):
        row = self.fixture()
        row["status"] = "verified"
        self.assertTrue(any("cannot have a blocker" in err for err in validate(row)))
        self.assertTrue(any("record cannot be verified" in err for err in validate(row)))

    def test_verified_with_only_passed_checks(self):
        row = self.fixture()
        row["status"] = "verified"
        del row["blocker"]
        row["checks"].pop()
        self.assertEqual(validate(row, require_verified=True), [])

    def test_pass_without_evidence_fails(self):
        row = self.fixture()
        row["checks"][0]["evidence"] = " "
        self.assertTrue(any("needs evidence" in err for err in validate(row)))

    def test_blocked_check_without_reason_fails(self):
        row = self.fixture()
        del row["checks"][-1]["reason"]
        self.assertTrue(any("needs a reason" in err for err in validate(row)))

    def test_full_commit_and_next_action_required(self):
        row = self.fixture()
        row.update(base_commit="deadbee", next_action="")
        errors = validate(row)
        self.assertTrue(any("base_commit" in err for err in errors))
        self.assertTrue(any("next_action" in err for err in errors))

    def test_duplicate_check_names_rejected(self):
        row = self.fixture()
        row["checks"].append(row["checks"][0])
        self.assertTrue(any("duplicates" in err for err in validate(row)))

    def test_invalid_shapes_are_errors(self):
        self.assertTrue(validate(None))
        self.assertTrue(validate({}))
        row = self.fixture()
        row["status"] = {}
        row["checks"] = [False, {"name": "value", "result": []}]
        self.assertGreaterEqual(len(validate(row)), 3)

    def test_gate_rejects_blocked_record(self):
        with contextlib.redirect_stderr(io.StringIO()) as error:
            self.assertEqual(main([str(SAMPLE), "--require-verified"]), 1)
        self.assertIn("requires status=verified", error.getvalue())

    def test_duplicate_fields_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "record.json"
            path.write_text('{"status":"blocked","status":"verified"}', encoding="utf-8")
            with contextlib.redirect_stderr(io.StringIO()) as error:
                self.assertEqual(main([str(path)]), 1)
            self.assertIn("duplicate JSON field", error.getvalue())

    def test_valid_cli_distinguishes_status_and_proof(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(main([str(SAMPLE)]), 0)
        self.assertIn("status=blocked", output.getvalue())
        self.assertIn("not independently checked", output.getvalue())
