# Muse Async Handoff Template (`MuseLink` Shared Folder)

Usage: When delegating an authenticated or high-token browser workflow to cloud Muse Agent via `Muse for Chrome`, Antigravity writes this file as `task.md` inside `<YOUR_MUSE_BRIDGE_DIR>/<project-slug>/<YYYY-MM-DD>-<task-slug>/`, then the user sends a short trigger message to Muse Agent.

---

## Template Body (`task.md`)

```markdown
# Muse Browser Task Brief

- **Task Name**: <Short descriptive name>
- **Target Executor**: Muse Agent (via local Chrome session extension)
- **Output Path**: <Shared task directory>/result.md (save screenshots/attachments under `./assets/`)
- **Write Scope**: Write only `result.md` and `./assets/`; never modify or overwrite `task.md` or unrelated files.

## 1. Target URLs & Steps
1. Open: <Full URL>
2. Actions: <Pagination / filters / click-to-expand / extraction steps>
3. Extract: <Exact fields, source URLs, timestamps, or specific screenshots>

## 2. Safety & Stop Conditions (Stop Immediately, Never Bypass)
- If you hit a login wall, CAPTCHA / anti-bot check, payment confirmation, or sensitive permission prompt, **STOP immediately**. Never attempt to bypass or guess credentials; record the blocking page in `result.md` with `STATUS: BLOCKED` and notify the user.
- Default to read-only collection. Do NOT submit forms, post, like, comment, delete, or purchase unless explicitly instructed in this brief and approved by the user.

## 3. Deliverable Format (`result.md`)
- Header lines: `STATUS: COMPLETED | PARTIAL | BLOCKED`, `EXECUTED_AT: YYYY-MM-DD HH:mm (Timezone)`, `TARGET_URLS`, `ASSETS_DIR: ./assets/`.
- Body: structured items with primary source URLs and verbatim key quotes; mark unknown values `TBD` without fabrication.
- List relative paths and descriptions for any saved screenshots.
```
