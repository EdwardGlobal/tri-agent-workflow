# Tri-Agent Workflow (`Antigravity` + `Codex` + `Muse Agent`)

![Tri-Agent Workflow](assets/cover-tri-agent-workflow.jpg)

English | [简体中文](README.zh-CN.md)

[![⚡ One-Click Agent Setup](https://img.shields.io/badge/%E2%9A%A1_One--Click_Agent_Setup-0f62fe?style=for-the-badge)](INSTALL_FOR_AGENT.md)

A lightweight, cross-workspace orchestration framework for **Antigravity/Gemini** (coordination, frontend visuals and motion, Chinese writing, web and MCP), **Native Codex** (local non-visual implementation, image generation, and independent diff review), and **Muse Agent** (authenticated and token-heavy Chrome workflows).

Stop chasing a single "do-it-all" model or acting as a human copy-paste bridge between chat windows. Assign each agent to what it does best, lock down permissions and reasoning effort in a single `roster.json`, and reuse the exact same workflow across every project.

---

## ⚡ One-Click Setup via Your Agent (Recommended)

Copy this prompt directly to **Antigravity** (or your coding agent) — it will clone this repo, wire up the local skills/templates/doctor checks automatically, and leave you only 3 short login/pairing clicks:

```text
Please set up the tri-agent-workflow system for me by following https://github.com/EdwardGlobal/tri-agent-workflow/blob/main/INSTALL_FOR_AGENT.md:
1. Clone https://github.com/EdwardGlobal/tri-agent-workflow.git into my local projects folder (ask me only if the target path is unclear).
2. Execute all automated local steps in INSTALL_FOR_AGENT.md: install/check prerequisites, set up the shared team-dispatch skill and roster.json, create a dedicated Muse-Bridge folder, append the global GEMINI.md snippet without overwriting my existing rules, and run scripts/doctor.py + tests/test_doctor.py.
3. Do NOT guess credentials or bypass logins. When done with local setup, give me a short checklist of the remaining manual steps (Codex Desktop login, Powertools toggle, Tailscale/MuseLink pairing, and Muse onboarding prompt).
```

Full agent checklist: [INSTALL_FOR_AGENT.md](INSTALL_FOR_AGENT.md) | [INSTALL_FOR_AGENT.zh-CN.md](INSTALL_FOR_AGENT.zh-CN.md)

---

## Architecture & Model Routing

### 1. Three-Agent Collaboration Flow

![Three-Agent Architecture](assets/01-three-agent-architecture.png)

- **Antigravity (`Gemini 4 Neon` / `flash`)** coordinates requirements and integration, owns frontend layout, visual polish and motion, and handles Chinese writing, external web research, and MCP.
- **Native Codex (`GPT-6.2-Sol` / `GPT-6-Luna` / ImageGen)** runs via `agy-powertools_external` for scoped code, scripts, tests, and non-visual frontend logic. It also generates images and uses a fresh `read-only` thread to review every change in scope.
- **Muse Agent (`Muse for Chrome` + `MuseLink`)**: Runs directly inside your authenticated Chrome session for multi-step web tasks and bulk collection via a local shared `task.md -> result.md` bridge folder.

### 2. Task-to-Model, Reasoning Effort & Permission Matrix

![Model & Effort Routing Matrix](assets/02-model-effort-routing.png)

| Role | Engine / Model | Default Effort | Permission Ceiling | Primary Scope |
| :--- | :--- | :--- | :--- | :--- |
| `pm_lead` / `creative_ui_writer` | Antigravity (`Gemini 4 Neon`) | `medium` / `high` | Main workspace | Planning, frontend visuals and motion, Chinese writing, web and MCP |
| `fast_helper` | Antigravity `flash` or `GPT-6-Luna`, by preset | `low` | `read-only` | Scoped discovery and triage |
| `hardcore_dev` | Native Codex (`GPT-6.2-Sol`) | `medium` | `workspace-write` | Code, scripts, tests and non-visual frontend logic |
| `strict_reviewer` | Native Codex (`GPT-6.2-Sol`) | `medium` (`high` for high-risk) | `read-only` (2-round cap) | Blind plan review and fresh-context diff review |
| `cover_image_gen` | Native Codex (`image_gen__imagegen`) | `medium` | `workspace-write` | Image generation and export self-check |
| `browser_ops` | Muse Agent (`MuseLink`) | Default (auto) | Shared folder only | Authenticated Chrome workflows |

### Routing Presets (`balanced` vs `codex-first`)

| | [`balanced`](team-dispatch/presets/balanced.roster.json) | [`codex-first`](team-dispatch/presets/codex-first.roster.json) |
| :--- | :--- | :--- |
| Subscription fit | Similar capacity on Antigravity and Codex | More capacity for local Codex work |
| Local discovery | Antigravity `flash`, with read-only Luna fallback | Read-only Luna only when discovery spans more than 5 files |
| Implementation | Codex for isolated backend and complex modules | Codex as the primary local worker for scoped code, scripts, tests, and non-visual frontend logic |
| Codex effort | Luna fallback at `low`; Sol up to `high` | Luna `low`–`medium`, Sol `medium`, heavy Sol `high`–`xhigh` |

Both presets follow the [Fresh-Context independent diff review template](team-dispatch/templates/codex-review.md). Open a new `read-only` thread without the development `sessionId` and pass the full diff in scope or explicitly name the changed files.

### Two-Way Token Guardrails

- **Antigravity** — In codex-first, prefer eligible Codex workers over built-in subagents for local tasks worth delegating. Keep returns concise, have Codex self-check generated images before the lead spot-checks, and save a HANDOFF before `/compact` on long projects.
- **Codex** — Have the lead read 1–3 known files directly to avoid a potential 45K–60K-token cold start. Batch related changes, pair local investigation with implementation, and reuse the same module's development `sessionId`. Cache reuse can reach 95%+ depending on the runtime and context. Keep fresh-context reviews limited to the diff or named changed files.

---

## Prerequisites & Upstream Plugins

This repository provides the orchestration protocols, sanitized templates, and environment checker. Install these three open-source glue plugins first (all credit belongs to their respective authors):

1. **[Agy Powertools](https://github.com/WhiteBr1ck/agy-powertools)** — Bridges Antigravity with your local Codex Desktop runtime for async background workers and live diff tracking.
   - Install guide: [INSTALL_AGENT.md](https://github.com/WhiteBr1ck/agy-powertools/blob/main/docs/INSTALL_AGENT.md) | [Releases](https://github.com/WhiteBr1ck/agy-powertools/releases)
2. **[agy-fast](https://github.com/INK-Q/agy-fast)** — Batches search, symbol outlines, atomic multi-file edits, and concurrent checks to cut context bloat and tool-call latency (requires Node.js >= 20).
   - Quick install: `npx -y agy-fast install` ([Quick Start](https://github.com/INK-Q/agy-fast#quick-start))
3. **[MuseLink](https://github.com/Aenvo/MuseLink)** — Exposes a permission-scoped local folder over encrypted HTTPS to cloud Muse Agent (paired with [Tailscale](https://tailscale.com/download) or Cloudflare Tunnel).
   - Download: [MuseLink Releases](https://github.com/Aenvo/MuseLink/releases/latest)

---

## Manual Quick Start (3 Minutes)

1. **Clone this repository**:
   ```bash
   git clone https://github.com/EdwardGlobal/tri-agent-workflow.git
   cd tri-agent-workflow
   ```
2. **Copy one preset to your local `roster.json`** (kept out of git via `.gitignore`). Use the command for your chosen preset.
   ```bash
   cp team-dispatch/presets/balanced.roster.json team-dispatch/roster.json
   ```
   ```bash
   cp team-dispatch/presets/codex-first.roster.json team-dispatch/roster.json
   ```
3. **Run the zero-dependency environment & guardrail doctor**:
   ```bash
   python scripts/doctor.py --roster team-dispatch/roster.json
   ```
   Optional: verify your local `Muse-Bridge` folder at the same time:
   ```bash
   python scripts/doctor.py --roster team-dispatch/roster.json --bridge-dir /path/to/Muse-Bridge
   ```
4. **Install `team-dispatch` as a shared personal skill** (or symlink it into your agent skills folder) and paste `snippets/GEMINI.example.md` into your global `~/.gemini/GEMINI.md`.
5. **Prepare `Muse-Bridge`**:
   - Copy `muse-bridge/README.md` into your dedicated `<YOUR_MUSE_BRIDGE_DIR>` folder, mount it in `MuseLink` with read/write permissions, and send `muse-bridge/ONBOARDING-PROMPT.md` once to Muse Agent.

---

## Two-Step Smoke Test (Recommended)

1. **Verify Codex link**: Start a fresh session and ask Antigravity to send a `read-only` check or code review to `codex::gpt-6.2-sol` via `agy-powertools_external`. Confirm the receipt shows your local `codex-desktop` backend and `read-only` permission.
2. **Verify Muse Agent link**: Place `muse-bridge/README.md` inside your mounted `<YOUR_MUSE_BRIDGE_DIR>` and ask Muse Agent to read it. Confirm it reads successfully via `MuseLink` before assigning real `task.md -> result.md` jobs.

> **Verification Scope Note**: Local Codex `read-only` review dispatch, `MuseLink` read verification, and `scripts/doctor.py` + `tests/test_doctor.py` have been tested locally. Full `workspace-write` backend deliveries and `result.md` write-backs depend on your local project contracts and `MuseLink` folder write permissions.

---

## Repository Structure

```text
tri-agent-workflow/
├── README.md                          # English documentation
├── README.zh-CN.md                    # Simplified Chinese documentation
├── INSTALL_FOR_AGENT.md               # Agent auto-install checklist (EN)
├── INSTALL_FOR_AGENT.zh-CN.md         # Agent auto-install checklist (ZH-CN)
├── LICENSE                            # MIT License
├── assets/                            # Architecture & routing diagrams
├── team-dispatch/                     # Shared orchestration skill & templates (EN + ZH-CN)
│   ├── SKILL.md
│   ├── SKILL.zh-CN.md
│   ├── roster.example.json            # Backward-compatible balanced example
│   ├── presets/
│   │   ├── balanced.roster.json
│   │   └── codex-first.roster.json
│   └── templates/
│       ├── codex-task.md
│       ├── codex-task.zh-CN.md
│       ├── codex-review.md
│       ├── codex-review.zh-CN.md
│       ├── muse-handoff.md
│       └── muse-handoff.zh-CN.md
├── muse-bridge/                       # Shared-folder async handoff protocol & onboarding prompts
├── snippets/                          # Global GEMINI.md entry snippets
├── scripts/doctor.py                  # Zero-dependency environment & roster validator
└── tests/test_doctor.py               # Automated unit tests for doctor.py
```

## License

[MIT](LICENSE)
