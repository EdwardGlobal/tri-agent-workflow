---
name: team-dispatch
description: Cross-workspace multi-agent orchestration system (Antigravity lead + Native Codex dev/review + Muse Agent async browser handoff). Use for model routing, blind two-brain reviews, isolated module delegation, strict read-only diff gates, and /swarm coordination.
---

# Team Dispatch — Cross-Workspace Multi-Agent System

**Antigravity/Gemini** owns coordination, frontend visuals and motion, Chinese writing, external web research, and MCP. **Native Codex** takes scoped non-visual implementation, image generation, and independent read-only reviews via `agy-powertools_external`. **Muse Agent** handles authenticated or token-heavy browser workflows via a shared `MuseLink` folder.

---

## 1. Model Roster & Dynamic Overrides

1. **Select a preset for your subscription mix.** Copy [balanced](presets/balanced.roster.json) or [codex-first](presets/codex-first.roster.json) to `roster.json` in the skill folder and validate it with `scripts/doctor.py`. Read the active roster before dispatching. `roster.example.json` remains a compatible copy of balanced.
2. **Use the active limits.** Exclude models in `costGuardrails.forbidDefaultModels` from default dispatches. Balanced uses Sol through `high` with Luna at `low` as a lightweight fallback. Codex-first uses Luna `low`–`medium` for light tasks, Sol `medium` for standard tasks, and Sol `high`–`xhigh` for heavy tasks, as allowed by the role.
3. Apply a user's explicit model or effort override to the current task when `allowUserExplicitOverride` is enabled. Keep the saved roster as-is.

---

## 2. Role Boundaries (Who Owns What)

| Role | Owner | Owns | Never Owns |
| :--- | :--- | :--- | :--- |
| **`pm_lead` / `creative_ui_writer`** | Antigravity (`Gemini 4 Neon`, etc.) | Planning, integration, frontend visuals and motion, Chinese writing, external web and MCP | Image generation |
| **`fast_helper`** | Balanced: `flash` with Luna fallback. Codex-first: `codex::gpt-6-luna` | Read-only discovery. In codex-first, use this role only when discovery spans more than 5 files | High-risk decisions or final sign-off |
| **`hardcore_dev`** | Native Codex (`gpt-6.2-sol`, `workspace-write`) | Bounded code, scripts, tests and non-visual frontend logic | Visual design and editorial copy |
| **`strict_reviewer`** | Native Codex (`gpt-6.2-sol`, `read-only`) | Blind architecture review and fresh-context review of every supplied change | File edits and repo-wide scans during a diff review |
| **`cover_image_gen`** | Native Codex (`image_gen__imagegen`, `workspace-write`) | Image generation and export self-check before lead spot-check | Frontend visual design |
| **`browser_ops`** | Muse Agent (`MuseLink` shared folder) | Authenticated Chrome workflows, multi-step scraping, scheduled web collection, large web asset dumps | Quick 1-2 page doc lookups or local `localhost` checks |

---

### Two-Way Token Guardrails

- **Antigravity side** — With codex-first, prefer eligible Codex workers over built-in subagents for local tasks worth delegating. Keep handoffs and results concise. Have Codex self-check exported images before the lead spot-checks them. In long projects, save verified state and next steps to a HANDOFF file before `/compact`.
- **Codex side** — The lead reads 1–3 known files directly to avoid a potential 45K–60K-token cold start. Batch related small edits and keep local investigation and implementation together. Reuse the development `sessionId` for follow-ups in the same module. Cache reuse can reach 95%+ and depends on the runtime and context. Start a fresh review thread and limit reads to the diff or explicitly named changed files.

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
   - `reasoningEffort`: select from the active roster, normally `"medium"`;
   - `permission`: `"workspace-write"`;
   - `prompt`: structured per `templates/codex-task.md`.
2. **Async & Continuity**:
   - Launch parallel workers with `waitMs: 0` (or `async: true`), then collect results via `external_worker_run({ sessionId, waitOnly: true })`.
   - If `stillRunning: true`, continue waiting with `waitOnly: true` instead of re-sending the prompt.
3. **Mandatory Lead Verification**: After Codex returns, Antigravity must inspect the actual diff and run verification commands before reporting success.

### C. Strict Review Gate (Two-Tier + 2-Round Cap + Ratchet)
Run `strict_reviewer` (`permission: "read-only"`) before finalizing significant code or automation changes:
- **Fresh context** — Use [the independent diff review template](templates/codex-review.md). Start a new thread without a development `sessionId` for each round. Supply the user contract and the full diff in scope, or explicitly name the changed files. The reviewer reads only that evidence and returns at most 500 words.
- **Effort**: `medium` by default; escalate to `high` for billing/money, auth/permissions, data deletion, or external publishing/sending.
- **Two-Tier Findings**:
  - **Blocking**: Give the exact file and line, real trigger path, and realistic consequence. Write `PASS` when there are no blockers.
  - **Advisory**: Style preferences or theoretical edge cases without a realistic path -> log only, do not block delivery.
- **2-Round Cap**: Maximum **2 review rounds** per change. If round 2 still hits a blocking disagreement, stop and escalate to the user.
- **Ratchet Rule**: Turn repeated review catches into automated tests, type checks, or script guards instead of bloating prose rules.

---

## 4. Daily Mode vs. `/swarm` Mode

1. **Daily Lead Mode (Default)** — Antigravity coordinates in one conversation and dispatches local discovery and implementation by the active preset.
2. **`/swarm` Board Mode**: Triggered only when the user explicitly invokes `/swarm` for multi-module builds. Antigravity acts as `coordinator` (assigning `workspace: "share"` for parallel authors) while still using `agy-powertools_external` for Codex review gates.

---

## 5. Async Handoff with Muse Agent

Cloud-hosted Muse Agent does **not** automatically watch local folders (aside from its own scheduled runs). Follow this handoff loop:
1. Maintain a dedicated shared bridge root (`<YOUR_MUSE_BRIDGE_DIR>`), isolated from any scheduled topic directories.
2. For each browser task, create `<YOUR_MUSE_BRIDGE_DIR>/<project-slug>/<YYYY-MM-DD>-<task-slug>/task.md` using `templates/muse-handoff.md`.
3. Ask the user to send a one-line trigger to Muse Agent (e.g., `"Run <YOUR_MUSE_BRIDGE_DIR>/<project>/<task>/task.md"`).
4. Once Muse writes `result.md` (and optional `assets/`), Antigravity reads the local files directly without manual copy-paste.
