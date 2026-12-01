# Global Multi-Agent Routing Snippet (`GEMINI.example.md`)

> Paste this snippet into your Antigravity global rules file (`~/.gemini/GEMINI.md`) so every new workspace automatically follows the tri-agent dispatch protocol.

```markdown
## Multi-Agent Dispatch

- For cross-module implementation, blind two-brain architecture reviews, independent pre-delivery diff gates, or multi-model routing, load the shared skill `team-dispatch` and follow `roster.json`.
- Default Codex cost/effort ceiling: cap default dispatches at `codex::gpt-6.2-sol` (`high` max; `medium` for routine tasks); never call models listed in `forbidDefaultModels` unless explicitly requested by the user.
- Enforce `read-only` permission on all review tasks; grant `workspace-write` only to contract-locked isolated backend modules, and always inspect diffs plus run tests locally before reporting completion.
```
