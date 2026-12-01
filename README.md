# Tri-Agent Workflow (`Antigravity` + `Codex` + `Muse Agent`)

![Tri-Agent Workflow](assets/cover-tri-agent-workflow.jpg)

English | [简体中文](README.zh-CN.md)

[![⚡ One-Click Agent Setup](https://img.shields.io/badge/%E2%9A%A1_One--Click_Agent_Setup-0f62fe?style=for-the-badge)](INSTALL_FOR_AGENT.md)

A lightweight, cross-workspace multi-agent orchestration framework that connects **Antigravity** (lead coordinator, frontend craft & high-clarity writing), **Native Codex** (contract-locked backend modules, strict read-only code/plan review & cover image generation), and **Muse Agent** (cloud + Chrome extension for authenticated, token-heavy browser workflows).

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

- **Antigravity (`Gemini 4 Neon` / `flash`)**: Your single point of contact. Handles requirement discovery, planning, UI/visual polish, strong long-form writing & editing, quick `<50`-line edits, and parallel read-only searches.
- **Native Codex (`GPT-6.2-Sol` / `GPT-6-Luna` / ImageGen)**: Dispatched locally via `agy-powertools_external` for isolated backend modules (`workspace-write`), strict two-tier diff/plan reviews (`read-only`, max 2 rounds), and cover image generation.
- **Muse Agent (`Muse for Chrome` + `MuseLink`)**: Runs directly inside your authenticated Chrome session for multi-step web tasks and bulk collection via a local shared `task.md -> result.md` bridge folder.

### 2. Task-to-Model, Reasoning Effort & Permission Matrix

![Model & Effort Routing Matrix](assets/02-model-effort-routing.png)

| Role | Engine / Model | Default Effort | Permission Ceiling | Primary Scope |
| :--- | :--- | :--- | :--- | :--- |
| `pm_lead` / `creative_ui_writer` | Antigravity (`Gemini 4 Neon`) | `medium` / `high` | Main workspace | Planning, UI/UX, writing, integration |
| `fast_helper` | Antigravity `flash` / `GPT-6-Luna` | `low` | `read-only` | Repo-wide search, batch triage |
| `hardcore_dev` | Native Codex (`GPT-6.2-Sol`) | `medium` (`high` if complex) | `workspace-write` | Contract-locked backend & tests |
| `strict_reviewer` | Native Codex (`GPT-6.2-Sol`) | `medium` (`high` for high-risk) | `read-only` (2-round cap) | Blind plan & diff review |
| `cover_image_gen` | Native Codex (`image_gen__imagegen`) | `medium` | `workspace-write` | Article cover generation |
| `browser_ops` | Muse Agent (`MuseLink`) | Default (auto) | Shared folder only | Authenticated Chrome workflows |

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
2. **Create your local roster config** (kept out of git via `.gitignore`):
   ```bash
   cp team-dispatch/roster.example.json team-dispatch/roster.json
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
├── muse-bridge/                       # Shared-folder async handoff protocol & onboarding prompts
├── snippets/                          # Global GEMINI.md entry snippets
├── scripts/doctor.py                  # Zero-dependency environment & roster validator
└── tests/test_doctor.py               # Automated unit tests for doctor.py
```

## License

[MIT](LICENSE)
