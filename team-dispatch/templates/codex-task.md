# Codex Delegation Task Template (`external_worker_run`)

Usage: Fill in every section below when dispatching `hardcore_dev` (`workspace-write`) or `strict_reviewer` (`read-only`). Always pass an absolute `cwd`, `target: "codex::gpt-6.2-sol"`, `reasoningEffort` (`medium` or `high`), and the minimal `permission`.

---

## Prompt Template

```text
Role: <Isolated Backend Developer / Strict Read-Only Reviewer>
Project Directory: <Absolute path cwd>

1. Objective
<1-3 sentences describing the exact feature to build or diff to review, and the verifiable outcome.>

2. Allowed & Forbidden Scope
- Allowed to read: <Relevant files or directories>
- Allowed to modify: <Specific target files for workspace-write; write "DO NOT MODIFY ANY FILES" for read-only tasks>
- Forbidden to touch: <Frontend UI, unrelated config, shared data folders, etc.>

3. Locked Interfaces & Constraints
- Input / output contract: <Field names, types, return values>
- Edge cases: <Invalid inputs, idempotency, encoding/path rules>

4. Acceptance Criteria & Verification Commands
- Commands that MUST be run: <Exact test / build / lint / dry-run commands>
- Report only observed command outputs; never claim unexecuted checks passed.

5. Return Format
- For dev tasks: list modified files, key logic summary, actual command outputs, and remaining risks.
- For review tasks: split findings into [Blocking] (with concrete trigger path and impact) and [Advisory]; write PASS explicitly if no blocking issues exist.
```
