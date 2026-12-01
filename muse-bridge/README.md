# Muse-Bridge — Cross-Project Async Handoff Protocol

> **Purpose**: Shared local bridge root between local coding agents (**Antigravity + Codex**) and cloud **Muse Agent** (`Muse for Chrome` + `MuseLink`).
> **Isolation**: Keep this directory strictly separate from any scheduled daily topic/feed folders so automated runs never collide with ad-hoc project tasks.

---

## 1. Directory Layout

```text
<YOUR_MUSE_BRIDGE_DIR>/
├── README.md                              # Protocol specification
├── ONBOARDING-PROMPT.md                   # One-time setup prompt for Muse Agent
└── <project-slug>/
    └── <YYYY-MM-DD>-<task-slug>/
        ├── task.md                        # Task brief written by Antigravity (read-only for Muse)
        ├── result.md                      # Structured output written by Muse Agent
        └── assets/                        # Screenshots, CSVs, or downloaded files
```

---

## 2. Three-Party Responsibilities

1. **Antigravity + Codex (Local Lead, Dev & Reviewer)**:
   - Owns planning, local file/code edits, data processing, UI polish, and read-only reviews.
   - Writes `task.md` only when a task requires real Chrome login sessions, multi-step clicks, or high-token web collection.
2. **Muse Agent (Cloud + `Muse for Chrome` + `MuseLink`)**:
   - Reads `task.md` via `MuseLink` (never modifies it) and executes browser steps inside your active Chrome session.
   - Writes structured results to `result.md` and saves attachments under `./assets/`.
3. **You (Human Trigger & Gatekeeper)**:
   - One-time setup: grant `MuseLink` read/write access to `<YOUR_MUSE_BRIDGE_DIR>`.
   - Daily loop:
     1. When `task.md` is ready, tell Muse Agent: `"Run <YOUR_MUSE_BRIDGE_DIR>/<project>/<task>/task.md"`.
     2. When Muse finishes, tell Antigravity: `"Muse finished, read result.md and continue"`.

---

## 3. Required `result.md` Header

```markdown
STATUS: COMPLETED | PARTIAL | BLOCKED
EXECUTED_AT: YYYY-MM-DD HH:mm (Timezone)
TARGET_URLS: <Core visited URLs>
ASSETS_DIR: ./assets/

## Summary
...

## Extracted Results (Primary URLs attached; mark missing values TBD)
...

## Blockers / Pending Items (if any)
...
```

---

## 4. Safety & Non-Overwrite Rules

- **Never overwrite `task.md`**: Muse Agent must not edit, overwrite, or delete `task.md`.
- **Stop on auth / CAPTCHA / payment**: If a site asks for login, CAPTCHA, human verification, payment, or sensitive permissions, stop immediately and write `STATUS: BLOCKED` in `result.md`.
- **Read-only by default**: Never submit forms, post, comment, like, buy, or delete unless explicitly authorized in `task.md` and approved by the user.
