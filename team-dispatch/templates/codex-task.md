# Codex Implementation Task Template (`external_worker_run`)

Use this template for `hardcore_dev` (`workspace-write`). Choose [balanced](../presets/balanced.roster.json) or [codex-first](../presets/codex-first.roster.json) for your subscription mix. Pass an absolute `cwd`, the role's `target`, and an effort within the active roster's limits.

- Antigravity/Gemini handles frontend visuals, motion, aesthetic polish, and Chinese writing. Native Codex handles non-visual implementation, image generation, and independent review.
- Apply the [two-way token guardrails](../SKILL.md#two-way-token-guardrails). The lead reads 1–3 known files directly. Batch related work and combine local investigation with implementation. Reuse `sessionId` for same-module development follow-ups and keep results concise.
- Start a fresh `read-only` thread for independent review using [codex-review.md](codex-review.md), with reads limited to the diff or named changed files.

---

## Prompt Template

```text
Role: Scoped local implementation worker
Project Directory: <Absolute path cwd>

1. Objective
<1–3 sentences describing the exact feature to build and the verifiable outcome.>

2. Allowed & Forbidden Scope
- Allowed to read: <Relevant files or directories>
- Allowed to modify: <Specific target files for workspace-write>
- Forbidden to touch: <Frontend UI, unrelated config, shared data folders, etc.>

3. Locked Interfaces & Constraints
- Input / output contract: <Field names, types, return values>
- Edge cases: <Invalid inputs, idempotency, encoding/path rules>

4. Acceptance Criteria & Verification Commands
- Commands that MUST be run: <Exact test / build / lint / dry-run commands>
- Report only observed command outputs; never claim unexecuted checks passed.

5. Return Format
- List modified files, key implementation details, actual command outputs, and remaining risks.
```
