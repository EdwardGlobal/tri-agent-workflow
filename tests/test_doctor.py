import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from uuid import uuid4

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import doctor  # noqa: E402


class DoctorTests(unittest.TestCase):
    def make_fixture_dir(self):
        # Inherit the temp root's permissions so restricted Windows runners can use it.
        path = Path(tempfile.gettempdir()) / f"tri-agent-doctor-{uuid4().hex}"
        path.mkdir()
        self.addCleanup(shutil.rmtree, path)
        return path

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

    def test_balanced_preset_passes(self):
        self.assert_preset_passes("balanced")

    def test_codex_first_preset_passes(self):
        self.assert_preset_passes("codex-first")

    def assert_preset_passes(self, name):
        roster_path = REPO_ROOT / "team-dispatch" / "presets" / f"{name}.roster.json"
        report = doctor.run_doctor(REPO_ROOT, roster_path)
        self.assertEqual(report["exit_code"], 0, report["checks"])
        checks = {check["name"]: check for check in report["checks"]}
        self.assertEqual(checks["repo_templates"]["status"], "PASS")
        self.assertEqual(checks["roster_guardrails"]["status"], "PASS")

    def test_strict_reviewer_must_be_read_only(self):
        base = json.loads((REPO_ROOT / "team-dispatch" / "roster.example.json").read_text(encoding="utf-8"))
        base["roles"]["strict_reviewer"]["permission"] = "workspace-write"
        bad_roster = self.make_fixture_dir() / "roster.json"
        bad_roster.write_text(json.dumps(base), encoding="utf-8")
        result = doctor.check_roster(bad_roster)
        self.assertEqual(result.status, "FAIL")
        self.assertIn("read-only", result.detail)

    def test_forbidden_default_model_fails(self):
        base = json.loads((REPO_ROOT / "team-dispatch" / "roster.example.json").read_text(encoding="utf-8"))
        base["roles"]["hardcore_dev"]["target"] = "codex::flagship-expensive-model"
        bad_roster = self.make_fixture_dir() / "roster.json"
        bad_roster.write_text(json.dumps(base), encoding="utf-8")
        result = doctor.check_roster(bad_roster)
        self.assertEqual(result.status, "FAIL")
        self.assertIn("forbidden", result.detail)

    def test_role_effort_cannot_exceed_global_cap(self):
        preset = REPO_ROOT / "team-dispatch" / "presets" / "balanced.roster.json"
        base = json.loads(preset.read_text(encoding="utf-8"))
        base["roles"]["hardcore_dev"]["maxReasoningEffort"] = "xhigh"
        bad_roster = self.make_fixture_dir() / "roster.json"
        bad_roster.write_text(json.dumps(base), encoding="utf-8")

        result = doctor.check_roster(bad_roster)

        self.assertEqual(result.status, "FAIL")
        self.assertIn(
            "roles.hardcore_dev.maxReasoningEffort ('xhigh') exceeds costGuardrails.gptMaxReasoningEffort ('high')",
            result.detail,
        )

    def test_tier_effort_must_be_allowed_and_within_global_cap(self):
        preset = REPO_ROOT / "team-dispatch" / "presets" / "balanced.roster.json"
        base = json.loads(preset.read_text(encoding="utf-8"))
        standard = {}
        base["costGuardrails"]["gptTiering"] = {"standard": standard}
        bad_roster = self.make_fixture_dir() / "roster.json"

        for effort, message in (("xhigh", "exceeds"), ("ultra", "must be one of"), ([], "must be one of")):
            with self.subTest(effort=effort):
                standard["reasoningEffort"] = effort
                bad_roster.write_text(json.dumps(base), encoding="utf-8")

                result = doctor.check_roster(bad_roster)

                self.assertEqual(result.status, "FAIL")
                self.assertIn("costGuardrails.gptTiering.standard.reasoningEffort", result.detail)
                self.assertIn(message, result.detail)

    def test_missing_role_or_corrupt_json_fails(self):
        tmp_path = self.make_fixture_dir()
        corrupt = tmp_path / "corrupt.json"
        corrupt.write_text("{not valid json", encoding="utf-8")
        self.assertEqual(doctor.check_roster(corrupt).status, "FAIL")

        incomplete = tmp_path / "incomplete.json"
        incomplete.write_text(json.dumps({"costGuardrails": {"gptMaxReasoningEffort": "high"}, "roles": {}}), encoding="utf-8")
        res = doctor.check_roster(incomplete)
        self.assertEqual(res.status, "FAIL")
        self.assertIn("Missing required roles", res.detail)

    def test_bridge_dir_check_states(self):
        tmp_path = self.make_fixture_dir()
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
