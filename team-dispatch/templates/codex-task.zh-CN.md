# Codex 本地实现派活模板（`external_worker_run`）

本模板用于 `hardcore_dev`（`workspace-write`）。按订阅选择 [balanced](../presets/balanced.roster.json) 或 [codex-first](../presets/codex-first.roster.json)，传入绝对路径 `cwd`、角色的 `target` 和当前花名册允许的 `reasoningEffort`。

- Antigravity/Gemini 负责前端视觉、动效、审美打磨和中文写作。Native Codex 负责非视觉实现、生图以及独立审查。
- 遵循 [双向省 Token 护栏](../SKILL.zh-CN.md#双向省-token-护栏)。已知的 1–3 个文件由主控直读，关联小改合并派发，本地摸底和编码放在一次任务。同模块开发续接 `sessionId`，回传保持精简。
- 独立审查用 [codex-review.zh-CN.md](codex-review.zh-CN.md) 新开 `read-only` 线程，只读 Diff 或点名的改动文件。

---

## 模板正文

```text
角色：范围明确的本地实现执行端
项目目录：<绝对路径 cwd>

1. 任务目标
<用 1–3 句话说清要完成什么功能，达到什么可验证结果>

2. 允许与禁止范围
- 允许读取：<列明相关文件或目录>
- 允许修改：<列出 workspace-write 范围内的具体文件或模块>
- 禁止触碰：<列明前端 UI、无关配置、共享数据目录等边界>

3. 锁死的接口与约束（必须严格遵守）
- 输入 / 输出结构：<字段名、类型、返回值约定>
- 边界条件：<异常输入、幂等性、编码/路径要求等>

4. 验收标准与验证命令
- 完成后必须运行或核对：<具体的 test / build / lint / dry-run 命令>
- 仅报告实际运行输出，未跑过的检查不要宣称通过。

5. 回传格式
- 列出改动文件、关键实现、实际运行的验证命令及输出，以及剩余风险。
```
