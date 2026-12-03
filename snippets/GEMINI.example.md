# Global Multi-Agent Routing Snippet (`GEMINI.example.md`)

> Paste this snippet into your Antigravity global rules file (`~/.gemini/GEMINI.md`) so every new workspace automatically follows the tri-agent dispatch protocol.

```markdown
## Multi-Agent Dispatch

- Load `team-dispatch` and follow the active `roster.json`. Choose `presets/balanced.roster.json` or `presets/codex-first.roster.json` for the subscription mix. Respect effort caps and `forbidDefaultModels`, with per-task overrides when the user explicitly requests them and the roster allows them.
- Gemini owns planning, frontend visuals and motion, aesthetic polish, Chinese writing, and external web/MCP work. Route bounded non-visual implementation, image generation, and independent review to Codex.
- Apply both token guardrails. In codex-first, prefer eligible Codex workers for delegated local tasks and keep returns concise. Have Codex self-check images before lead spot-checks, and save a HANDOFF before `/compact` on long projects. Read 1–3 known files directly, batch related edits, keep local investigation with implementation, and resume the same development `sessionId` for same-module follow-ups.
- Use `templates/codex-review.md` to launch a fresh `read-only` thread without the development `sessionId`. Review every supplied change using only the diff or named changed files. The lead inspects the diff and runs verification before delivery.
```
