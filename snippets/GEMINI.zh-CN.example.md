# 全局多 Agent 路由入口片段（`GEMINI.zh-CN.example.md`）

> 将以下片段粘贴到 Antigravity 全局规则文件（`~/.gemini/GEMINI.md`）中，即可让所有新老工作区自动继承这套三端协作调度规范。

```markdown
## 多 Agent 协作

- 跨模块开发、大方案盲审、独立代码/逻辑审查或需多模型分工时，加载共享 Skill `team-dispatch` 并按 `roster.json` 路由（GPT 默认封顶 `codex::gpt-6.2-sol` `high`，禁止默认调用 `forbidDefaultModels` 所列高消耗模型；用户口头指定模型时优先覆盖）。
- 审查类派活强制 `read-only`（最多 2 轮）；仅接口锁死的独立模块给 `workspace-write`，交回后由主控读 diff 并运行本地测试核验。
```
