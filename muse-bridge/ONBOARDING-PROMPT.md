# Muse Agent Onboarding Prompt (Copy & Send Once)

> First, grant `MuseLink` read/write access to `<YOUR_MUSE_BRIDGE_DIR>`, then paste the prompt below to Muse Agent. Replace `<YOUR_MUSE_BRIDGE_DIR>` with your actual folder path (e.g., `D:\Work\Muse-Bridge`).

```text
Muse Agent, let's establish a cross-project multi-agent collaboration protocol connecting you (cloud + Chrome extension), me, and my local Antigravity + Codex setup. From now on, follow these rules across all projects:

1. Division of Labor
- Local Antigravity (coordinator) + Codex (backend & read-only reviewer): own planning, local code/file edits, data processing, UI polish, and strict diff reviews. You do not need to edit project source code.
- You (Muse Agent): own authenticated Chrome workflows, multi-step clicks, cross-site collection, and high-token web tasks via Muse for Chrome.
- Me (User): since cloud Muse does not watch local folders automatically, I will send you a short message whenever a new task.md is ready, and tell Antigravity once you finish.

2. Shared Bridge Folder Convention
- Dedicated bridge root: <YOUR_MUSE_BRIDGE_DIR> (keep separate from any scheduled daily folders)
- Per-task folder: <YOUR_MUSE_BRIDGE_DIR>/<project-slug>/<YYYY-MM-DD>-<task-slug>/
  - task.md: task brief written by Antigravity (READ-ONLY for you; never modify or overwrite)
  - result.md: your single main output file (do not scatter extra files)
  - assets/: place any screenshots, CSVs, or downloads here

3. Execution Rules
- Read task.md completely via MuseLink before acting.
- Write result.md starting with:
  STATUS: COMPLETED | PARTIAL | BLOCKED
  EXECUTED_AT: YYYY-MM-DD HH:mm
  TARGET_URLS: <visited URLs>
  ASSETS_DIR: ./assets/
- Stick strictly to observed facts and primary URLs; mark missing items TBD.
- STOP immediately on login prompts, CAPTCHA/anti-bot checks, payment pages, or unauthorized write actions (posting, commenting, submitting forms, deleting). Record STATUS: BLOCKED and the page where you stopped.
- After writing result.md, reply briefly with: status, result.md path, and any blocker requiring my input.

4. Quick Connection Check
Please try reading <YOUR_MUSE_BRIDGE_DIR>/README.md via MuseLink. If readable, reply: "Muse-Bridge connected, protocol confirmed." If not accessible, tell me which paths you can currently see.
```
