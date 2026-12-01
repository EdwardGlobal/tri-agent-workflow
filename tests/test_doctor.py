import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import doctor  # noqa: E402


class DoctorTests(unittest.TestCase):
    def test_default_example_roster_passes(self):
        report = doctor.run_doctor(
            REPO_ROOT,
            REPO_ROOT / "team-dispatch" / "roster.example.json",
        )
        self.assertEqual(report["exit_code"], 0)
        by_name = {c["name"]: c for c in report["checks"]}
        self.assertEqual(by_name["python_version"]["status"], "PASS")
        self.assertEqual(by_name["repo_templates"]["status"], "PASS")
        self.assertEqual(by_name["roster_guardrails"]["status"], "PASS")

    def test_strict_reviewer_must_be_read_only(self):
        base = json.loads((REPO_ROOT / "team-dispatch" / "roster.example.json").read_text(encoding="utf-8"))
        base["roles"]["strict_reviewer"]["permission"] = "workspace-write"
        with tempfile.TemporaryDirectory() as tmp:
            bad_roster = Path(tmp) / "roster.json"
            bad_roster.write_text(json.dumps(base), encoding="utf-8")
            result = doctor.check_roster(bad_roster)
            self.assertEqual(result.status, "FAIL")
            self.assertIn("read-only", result.detail)

    def test_forbidden_default_model_fails(self):
        base = json.loads((REPO_ROOT / "team-dispatch" / "roster.example.json").read_text(encoding="utf-8"))
        base["roles"]["hardcore_dev"]["target"] = "codex::flagship-expensive-model"
        with tempfile.TemporaryDirectory() as tmp:
            bad_roster = Path(tmp) / "roster.json"
            bad_roster.write_text(json.dumps(base), encoding="utf-8")
            result = doctor.check_roster(bad_roster)
            self.assertEqual(result.status, "FAIL")
            self.assertIn("forbidden", result.detail)

    def test_missing_role_or_corrupt_json_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            corrupt = Path(tmp) / "corrupt.json"
            corrupt.write_text("{not valid json", encoding="utf-8")
            self.assertEqual(doctor.check_roster(corrupt).status, "FAIL")

            incomplete = Path(tmp) / "incomplete.json"
            incomplete.write_text(json.dumps({"costGuardrails": {"gptMaxReasoningEffort": "high"}, "roles": {}}), encoding="utf-8")
            res = doctor.check_roster(incomplete)
            self.assertEqual(res.status, "FAIL")
            self.assertIn("Missing required roles", res.detail)

    def test_bridge_dir_check_states(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            missing = doctor.check_bridge_dir(tmp_path / "nope")
            self.assertEqual(missing.status, "FAIL")

            no_readme = tmp_path / "bridge_empty"
            no_readme.mkdir()
            self.assertEqual(doctor.check_bridge_dir(no_readme).status, "WARN")

            (no_readme / "README.md").write_text("# Bridge", encoding="utf-8")
            self.assertEqual(doctor.check_bridge_dir(no_readme).status, "PASS")

    def test_cli_json_output(self):
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "doctor.py"), "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertIn(payload["overall"], ("PASS", "WARN"))
        self.assertGreaterEqual(len(payload["checks"]), 4)


if __name__ == "__main__":
    unittest.main()
