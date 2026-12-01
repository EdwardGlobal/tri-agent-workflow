---
name: team-dispatch
description: Cross-workspace multi-agent orchestration system (Antigravity lead + Native Codex dev/review + Muse Agent async browser handoff). Use for model routing, blind two-brain reviews, isolated module delegation, strict read-only diff gates, and /swarm coordination.
---

# Team Dispatch — Cross-Workspace Multi-Agent System

This skill works in any local workspace: **Antigravity** acts as the sole coordinator facing the user, delegates isolated backend work and strict read-only reviews to local **Native Codex** via `agy-powertools_external`, and hands off authenticated or token-heavy browser workflows to **Muse Agent** through a shared `MuseLink` folder.

---

## 1. Model Roster & Dynamic Overrides

1. **Read `roster.json` before dispatching** (copy `roster.example.json` to `roster.json` in your local skill folder and run `scripts/doctor.py` to validate).
2. **Hard Cost & Effort Guardrails**:
   - Never route default tasks to models listed under `costGuardrails.forbidDefaultModels`.
   - Cap default Codex runs at **`codex::gpt-6.2-sol`** with max reasoning effort **`high`** (`medium` for routine tasks; `high` only for high-risk or stubborn issues; `codex::gpt-6-luna` at `low` for lightweight tasks).
3. **Explicit User Overrides**: Whenever the user explicitly specifies a model or reasoning effort for a turn, apply it for that task without silently rewriting the global roster.

---

## 2. Role Boundaries (Who Owns What)

| Role | Owner | Owns | Never Owns |
| :--- | :--- | :--- | :--- |
| **`pm_lead` / `creative_ui_writer`** | Antigravity (`Gemini 4 Neon`, etc.) | Requirements, planning, UI/visual polish, high-clarity writing & editing, quick <50-line edits, integration, final verification | Delegating trivial edits; claiming completion without evidence |
| **`fast_helper`** | Antigravity `flash` / `codex::gpt-6-luna (low)` | Batch read-only search, document triage, large-output summarization | High-risk decisions or final sign-off |
| **`hardcore_dev`** | Native Codex (`gpt-6.2-sol`, `medium`~`high`) | Contract-locked isolated backend modules, algorithms, data scripts, complex refactors | Small UI tweaks or user-facing editorial copy |
| **`strict_reviewer`** | Native Codex (`gpt-6.2-sol`, `read-only`) | Independent blind architecture review, pre-delivery diff auditing, edge-case checks | Modifying repository files directly |
| **`browser_ops`** | Muse Agent (`MuseLink` shared folder) | Authenticated Chrome workflows, multi-step scraping, scheduled web collection, large web asset dumps | Quick 1-2 page doc lookups or local `localhost` checks |

---

## 3. Standard Collaboration Protocols

### A. Blind Two-Brain Architecture Review
For architecture design, storage choices, automation pipelines, or high-risk refactors:
1. Antigravity drafts its own plan internally.
2. Simultaneously call `external_ask` or `external_worker_run` (`permission: "read-only"`, `target: "codex::gpt-6.2-sol"`, `reasoningEffort: "medium"` or `"high"`) passing **only the raw user goal and objective codebase facts**—never Antigravity's draft or bias.
3. Verify Codex's claims against actual files, then present consensus, disagreements, and a clear recommendation to the user.

### B. Isolated Module Delegation (`hardcore_dev`)
Delegate only when interfaces are locked and changes are cleanly decoupled:
1. Pass strict parameters to `external_worker_run`:
   - `cwd`: absolute project root path;
   - `target`: `"codex::gpt-6.2-sol"`;
   - `reasoningEffort`: `"medium"` by default, `"high"` for complex modules;
   - `permission`: `"workspace-write"`;
   - `prompt`: structured per `templates/codex-task.md`.
2. **Async & Continuity**:
   - Launch parallel workers with `waitMs: 0` (or `async: true`), then collect results via `external_worker_run({ sessionId, waitOnly: true })`.
   - If `stillRunning: true`, continue waiting with `waitOnly: true` instead of re-sending the prompt.
3. **Mandatory Lead Verification**: After Codex returns, Antigravity must inspect the actual diff and run verification commands before reporting success.

### C. Strict Review Gate (Two-Tier + 2-Round Cap + Ratchet)
Run `strict_reviewer` (`permission: "read-only"`) before finalizing significant code or automation changes:
- **Effort**: `medium` by default; escalate to `high` for billing/money, auth/permissions, data deletion, or external publishing/sending.
- **Two-Tier Findings**:
  - **Blocking**: Real trigger path causing wrong math/money, data loss, privilege leak, broken workflow, or failed release -> must fix.
  - **Advisory**: Style preferences or theoretical edge cases without a realistic path -> log only, do not block delivery.
- **2-Round Cap**: Maximum **2 review rounds** per change. If round 2 still hits a blocking disagreement, stop and escalate to the user.
- **Ratchet Rule**: Turn repeated review catches into automated tests, type checks, or script guards instead of bloating prose rules.

---

## 4. Daily Mode vs. `/swarm` Mode

1. **Daily Lead Mode (Default, ~80% of tasks)**: Single conversation with Antigravity; `flash` handles parallel searches while Powertools dispatches Codex silently in the background.
2. **`/swarm` Board Mode**: Triggered only when the user explicitly invokes `/swarm` for multi-module builds. Antigravity acts as `coordinator` (assigning `workspace: "share"` for parallel authors) while still using `agy-powertools_external` for Codex review gates.

---

## 5. Async Handoff with Muse Agent

Cloud-hosted Muse Agent does **not** automatically watch local folders (aside from its own scheduled runs). Follow this handoff loop:
1. Maintain a dedicated shared bridge root (`<YOUR_MUSE_BRIDGE_DIR>`), isolated from any scheduled topic directories.
2. For each browser task, create `<YOUR_MUSE_BRIDGE_DIR>/<project-slug>/<YYYY-MM-DD>-<task-slug>/task.md` using `templates/muse-handoff.md`.
3. Ask the user to send a one-line trigger to Muse Agent (e.g., `"Run <YOUR_MUSE_BRIDGE_DIR>/<project>/<task>/task.md"`).
4. Once Muse writes `result.md` (and optional `assets/`), Antigravity reads the local files directly without manual copy-paste.
