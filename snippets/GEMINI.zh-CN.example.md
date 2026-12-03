# 全局多 Agent 路由入口片段（`GEMINI.zh-CN.example.md`）

> 将以下片段粘贴到 Antigravity 全局规则文件（`~/.gemini/GEMINI.md`）中，即可让所有新老工作区自动继承这套三端协作调度规范。

```markdown
## 多 Agent 协作

- 加载 `team-dispatch` 并按当前 `roster.json` 调度。按订阅选用 `presets/balanced.roster.json` 或 `presets/codex-first.roster.json`，遵守推理强度上限和 `forbidDefaultModels`，在配置允许时按用户的明确要求覆盖当次任务。
- Gemini 负责统筹、前端视觉与动效、审美打磨、中文写作、外网和 MCP。Codex 负责范围明确的非视觉实现、生图和独立审查。
- 应用双向省 Token 护栏。Codex-first 下，值得派发的本地任务优先用符合条件的 Codex，精简回传。生图先由 Codex 自检、主控再抽检。长项目先落盘 HANDOFF 再 `/compact`。已知的 1–3 个文件由主控直读，关联小改合并派发，本地摸底与编码同派，同模块开发续接原 `sessionId`。
- 用 `templates/codex-review.zh-CN.md` 新开 `read-only` 线程，启动时省略开发 `sessionId`。只读 Diff 或指定改动文件，审查范围内的全部改动。交付前由主控查看 Diff 并运行验证。
```
