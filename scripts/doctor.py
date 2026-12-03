"""Zero-dependency environment and roster sanity checker for tri-agent-workflow."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

REQUIRED_FILES = (
    "INSTALL_FOR_AGENT.md",
    "INSTALL_FOR_AGENT.zh-CN.md",
    "team-dispatch/SKILL.md",
    "team-dispatch/SKILL.zh-CN.md",
    "team-dispatch/roster.example.json",
    "team-dispatch/presets/balanced.roster.json",
    "team-dispatch/presets/codex-first.roster.json",
    "team-dispatch/templates/codex-task.md",
    "team-dispatch/templates/codex-task.zh-CN.md",
    "team-dispatch/templates/codex-review.md",
    "team-dispatch/templates/codex-review.zh-CN.md",
    "team-dispatch/templates/muse-handoff.md",
    "team-dispatch/templates/muse-handoff.zh-CN.md",
    "muse-bridge/README.md",
    "muse-bridge/README.zh-CN.md",
    "muse-bridge/ONBOARDING-PROMPT.md",
    "muse-bridge/ONBOARDING-PROMPT.zh-CN.md",
)

REQUIRED_ROLES = (
    "pm_lead",
    "creative_ui_writer",
    "fast_helper",
    "hardcore_dev",
    "strict_reviewer",
    "browser_ops",
)

EFFORT_ORDER = {"low": 1, "medium": 2, "high": 3, "xhigh": 4}
ALLOWED_EFFORTS = set(EFFORT_ORDER)
EFFORT_FIELDS = (
    "defaultReasoningEffort",
    "fallbackReasoningEffort",
    "heavyReasoningEffort",
    "highRiskReasoningEffort",
    "minReasoningEffort",
    "maxReasoningEffort",
    "reasoningEffort",
)


@dataclass
class CheckResult:
    name: str
    status: str  # PASS | WARN | FAIL
    detail: str


def check_python() -> CheckResult:
    ver = sys.version_info
    ver_str = f"{ver.major}.{ver.minor}.{ver.micro}"
    if (ver.major, ver.minor) >= (3, 10):
        return CheckResult("python_version", "PASS", f"Python {ver_str} (>= 3.10)")
    return CheckResult("python_version", "FAIL", f"Python {ver_str} found; >= 3.10 is required")


def check_node() -> CheckResult:
    node_bin = shutil.which("node")
    if not node_bin:
        return CheckResult(
            "node_version",
            "WARN",
            "Node.js not found in PATH (Node.js >= 20 is required if installing agy-fast)",
        )
    try:
        proc = subprocess.run([node_bin, "--version"], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError) as exc:
        return CheckResult("node_version", "WARN", f"Failed to inspect Node.js version: {exc}")
    raw = (proc.stdout or proc.stderr or "").strip()
    match = re.match(r"v?(\d+)", raw)
    if proc.returncode != 0 or not match:
        return CheckResult("node_version", "WARN", f"Unexpected node --version output: {raw!r}")
    major = int(match.group(1))
    if major >= 20:
        return CheckResult("node_version", "PASS", f"Node.js {raw} (>= 20)")
    return CheckResult("node_version", "WARN", f"Node.js {raw} found; >= 20 recommended for agy-fast")


def check_repo_files(root: Path) -> CheckResult:
    missing = [rel for rel in REQUIRED_FILES if not (root / rel).is_file()]
    if missing:
        return CheckResult("repo_templates", "FAIL", f"Missing required files: {', '.join(missing)}")
    return CheckResult("repo_templates", "PASS", f"All {len(REQUIRED_FILES)} protocol/template files present")


def effort_error(config: dict, path: str, max_effort: str) -> str | None:
    for field in EFFORT_FIELDS:
        if field not in config:
            continue
        effort = config[field]
        if not isinstance(effort, str) or effort not in ALLOWED_EFFORTS:
            return f"{path}.{field} must be one of {sorted(ALLOWED_EFFORTS)} (got {effort!r})"
        if EFFORT_ORDER[effort] > EFFORT_ORDER[max_effort]:
            return f"{path}.{field} ({effort!r}) exceeds costGuardrails.gptMaxReasoningEffort ({max_effort!r})"
    return None


def check_roster(roster_path: Path) -> CheckResult:
    if not roster_path.is_file():
        return CheckResult("roster_guardrails", "FAIL", f"Roster file not found: {roster_path}")
    try:
        data = json.loads(roster_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return CheckResult("roster_guardrails", "FAIL", f"Invalid JSON in {roster_path}: {exc}")

    if not isinstance(data, dict):
        return CheckResult("roster_guardrails", "FAIL", "Roster root must be a JSON object")

    guardrails = data.get("costGuardrails")
    roles = data.get("roles")
    if not isinstance(guardrails, dict) or not isinstance(roles, dict):
        return CheckResult("roster_guardrails", "FAIL", "Roster must contain 'costGuardrails' and 'roles' objects")

    missing_roles = [r for r in REQUIRED_ROLES if r not in roles]
    if missing_roles:
        return CheckResult("roster_guardrails", "FAIL", f"Missing required roles: {', '.join(missing_roles)}")

    max_effort = guardrails.get("gptMaxReasoningEffort")
    if not isinstance(max_effort, str) or max_effort not in ALLOWED_EFFORTS:
        return CheckResult(
            "roster_guardrails",
            "FAIL",
            f"costGuardrails.gptMaxReasoningEffort must be one of {sorted(ALLOWED_EFFORTS)} (got {max_effort!r})",
        )

    forbidden = set(guardrails.get("forbidDefaultModels") or [])
    for role_name, role_cfg in roles.items():
        if not isinstance(role_cfg, dict):
            return CheckResult("roster_guardrails", "FAIL", f"Role '{role_name}' must be an object")
        error = effort_error(role_cfg, f"roles.{role_name}", max_effort)
        if error:
            return CheckResult("roster_guardrails", "FAIL", error)
        for key in ("target", "fallbackCodexTarget", "model"):
            val = role_cfg.get(key)
            if val in forbidden:
                return CheckResult(
                    "roster_guardrails",
                    "FAIL",
                    f"Role '{role_name}.{key}' uses forbidden default model '{val}'",
                )

    reviewer_permission = roles["strict_reviewer"].get("permission")
    if reviewer_permission != "read-only":
        return CheckResult(
            "roster_guardrails",
            "FAIL",
            f"strict_reviewer.permission must be 'read-only' (got {reviewer_permission!r})",
        )

    tiers = guardrails.get("gptTiering", {})
    if not isinstance(tiers, dict):
        return CheckResult("roster_guardrails", "FAIL", "costGuardrails.gptTiering must be an object")
    for tier_name, tier_cfg in tiers.items():
        path = f"costGuardrails.gptTiering.{tier_name}"
        if not isinstance(tier_cfg, dict):
            return CheckResult("roster_guardrails", "FAIL", f"{path} must be an object")
        error = effort_error(tier_cfg, path, max_effort)
        if error:
            return CheckResult("roster_guardrails", "FAIL", error)

    return CheckResult(
        "roster_guardrails",
        "PASS",
        f"Roster valid ({len(roles)} roles, strict_reviewer=read-only, maxEffort={max_effort})",
    )


def check_bridge_dir(bridge_dir: Path | None) -> CheckResult | None:
    if bridge_dir is None:
        return None
    if not bridge_dir.is_dir():
        return CheckResult("muse_bridge_dir", "FAIL", f"Bridge directory does not exist: {bridge_dir}")
    has_readme = (bridge_dir / "README.md").is_file() or (bridge_dir / "README.zh-CN.md").is_file()
    if not has_readme:
        return CheckResult(
            "muse_bridge_dir",
            "WARN",
            f"Bridge directory exists ({bridge_dir}) but lacks README.md for MuseLink connection checks",
        )
    return CheckResult("muse_bridge_dir", "PASS", f"Bridge directory ready: {bridge_dir}")


def run_doctor(root: Path, roster_path: Path, bridge_dir: Path | None = None) -> dict:
    checks = [
        check_python(),
        check_node(),
        check_repo_files(root),
        check_roster(roster_path),
    ]
    bridge_check = check_bridge_dir(bridge_dir)
    if bridge_check is not None:
        checks.append(bridge_check)

    has_fail = any(c.status == "FAIL" for c in checks)
    has_warn = any(c.status == "WARN" for c in checks)
    overall = "FAIL" if has_fail else ("WARN" if has_warn else "PASS")
    return {
        "overall": overall,
        "exit_code": 1 if has_fail else 0,
        "root": str(root),
        "roster": str(roster_path),
        "checks": [asdict(c) for c in checks],
    }


def main(argv: list[str] | None = None) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=repo_root, help="Repository root directory")
    parser.add_argument("--roster", type=Path, help="Path to roster.json (defaults to team-dispatch/roster.example.json)")
    parser.add_argument("--bridge-dir", type=Path, help="Optional local Muse-Bridge folder path to verify")
    parser.add_argument("--json", action="store_true", help="Output structured JSON report")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    roster_path = (args.roster or (root / "team-dispatch" / "roster.example.json")).resolve()
    bridge_dir = args.bridge_dir.resolve() if args.bridge_dir else None

    report = run_doctor(root, roster_path, bridge_dir)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Tri-Agent Workflow Doctor ({report['overall']})")
        for item in report["checks"]:
            print(f"[{item['status']}] {item['name']}: {item['detail']}")
    return report["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
