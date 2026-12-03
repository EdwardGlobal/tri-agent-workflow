---
name: team-dispatch
description: 跨工作区通用的多 Agent 协作调度系统（Antigravity 主控 + Native Codex 执行/审查 + Muse Agent 异步浏览器交接）。适用于任何新老项目的跨模型分工、大方案双脑评审、独立模块委托开发、严格代码/逻辑审查、/swarm 群聊协作，以及按需切换模型与推理深度。
---

# Team Dispatch — 跨工作区多 Agent 协作系统

**Antigravity/Gemini** 负责统筹、前端视觉与动效、中文写作、外网调研和 MCP。通过 `agy-powertools_external` 调度本机 **Native Codex** 完成范围明确的非视觉实现、生图和独立只读审查。需要真实登录态或高消耗的浏览器任务由 **Muse Agent** 通过 `MuseLink` 共享目录承接。

---

## 一、模型花名册与动态换模规则

1. **按订阅选择预设。** 将 [balanced](presets/balanced.roster.json) 或 [codex-first](presets/codex-first.roster.json) 复制为 Skill 目录下的 `roster.json`，用 `scripts/doctor.py` 校验。每次调度前读取当前花名册。`roster.example.json` 仍保留为兼容的 balanced 示例。
2. **遵守当前配置的成本与强度上限。** 默认调度避开 `costGuardrails.forbidDefaultModels` 中的模型。Balanced 的 Sol 上限为 `high`，轻量回退用 Luna `low`。Codex-first 按角色允许的范围选档，轻量用 Luna `low`–`medium`，常规用 Sol `medium`，重任务用 Sol `high`–`xhigh`。
3. 启用 `allowUserExplicitOverride` 时，用户明确指定的模型或推理强度只覆盖当次任务，保存的配置沿用原设置。

---

## 二、核心分工原则（谁做什么）

| 角色 | 归属 | 做什么 | 绝对不做什么 |
| :--- | :--- | :--- | :--- |
| **`pm_lead` / `creative_ui_writer`** | Antigravity（`Gemini 4 Neon` 等） | 规划拆解、联调、前端视觉与动效、中文写作、外网研究和 MCP | 生图 |
| **`fast_helper`** | Balanced 用 `flash`，可回退到 Luna。Codex-first 用 `codex::gpt-6-luna` | 只读摸底。Codex-first 仅在摸底涉及超过 5 个文件时派此角色 | 高风险决策与最终验收 |
| **`hardcore_dev`** | Native Codex（`gpt-6.2-sol`，`workspace-write`） | 范围明确的代码、脚本、测试与非视觉前端逻辑 | 视觉设计与用户文案 |
| **`strict_reviewer`** | Native Codex（`gpt-6.2-sol`，`read-only`） | 大方案独立盲审，在全新线程中审查范围内全部改动 | 修改文件或在 Diff 审查中扫全库 |
| **`cover_image_gen`** | Native Codex（`image_gen__imagegen`，`workspace-write`） | 生图、导出自检，之后交主控抽检 | 前端视觉设计 |
| **`browser_ops`** | Muse Agent（`MuseLink` 共享目录） | 定时采集、需本机真实 Chrome 登录态的高消耗跨站操作、大体积网页素材落盘 | 不用来做 1–2 个公开网页查证或 `localhost` 页面验收（由主控直接完成） |

---

### 双向省 Token 护栏

- **Antigravity 侧**。使用 codex-first 时，值得派发的本地子任务优先交给符合条件的 Codex worker。精简派活和回传。生图由 Codex 先自检，主控再抽检导出产物。长项目先落盘 HANDOFF，写清已核实状态和下一步，再运行 `/compact`。
- **Codex 侧**。已知的 1–3 个文件由主控直读，避开可能消耗 45K–60K Token 的冷启动。关联小改合并派发，本地摸底与编码放在一次任务。同模块开发续接原 `sessionId`，缓存复用可能达到 95% 以上，实际取决于运行环境和上下文。审查新开线程，只读 Diff 或明确点名的改动文件。

## 三、标准协作流程（按任务类型自动选路）

### 1. 大方案“双脑盲审”制（避免单模型盲区）
遇到架构设计、数据库/存储选型、长期自动化方案或高风险改造时：
1. Antigravity 自己拟定一版方案；
2. 同时调用 `external_ask` / `external_worker_run`（`permission: "read-only"`，`target: "codex::gpt-6.2-sol"`，`reasoningEffort: "medium"` 或 `"high"`），**只把用户的原始需求与客观代码/事实背景发给 Codex**，**不附带 Antigravity 自己的草稿和倾向**，让 Codex 独立给出风险点和方案意见；
3. Antigravity 核实 Codex 指出的问题与代码事实是否属实，综合两方意见后向用户汇报“共识 / 分歧与推荐选择 / 影响”，由用户拍板。

### 2. 独立模块派活制（Codex Worker 规范）
满足“接口已定死、改动成块、与页面交互解耦”时再派给 `hardcore_dev`：
1. 调用 `external_worker_run` 必须严格传参：
   - `cwd`：**项目根目录绝对路径**；
   - `target`：`"codex::gpt-6.2-sol"`；
   - `reasoningEffort`：按当前花名册选档，常规使用 `"medium"`；
   - `permission`：`"workspace-write"`（严禁无故要更高权限）；
   - `prompt`：按 `templates/codex-task.zh-CN.md` 填写，写清锁死的接口、允许改动的目录/文件、禁止改动范围与验收命令。
2. **后台并发与不超时等待**：
   - 多模块并发时传 `waitMs: 0`（或 `async: true`）同时拉起多个 worker，随后用 `external_worker_run({ sessionId, waitOnly: true })` 收结果；
   - 任务超过单次等待返回 `stillRunning: true` 时，绝不重发 prompt，继续用 `waitOnly: true` 接续；
   - 同任务追问或修补用 `external_worker_run({ sessionId, prompt, cwd })` 续接原有线程上下文。
3. **主控强制验收**：Codex 交回后，Antigravity 必须亲自读取相关文件 diff 并运行验证命令，确认通过后再向用户汇报。

### 3. 严格审查门禁（两级制 + 最多 2 轮 + 棘轮原则）
重要代码改动、自动化脚本或关键交付物完成后，必须走一轮 `strict_reviewer`（`permission: "read-only"`）：
- **全新上下文**。每轮使用 [独立 Diff 审查模板](templates/codex-review.zh-CN.md) 新开线程，启动时省略开发 `sessionId`。提交用户契约和范围内完整 Diff，或明确点名改动文件。审查仅读这些证据，回传不超过 500 字。
- **深度选择**：常规代码审查用 `medium`；涉及**资金/账单、权限/认证、数据删除、外部发送/发布**的文件升至 `high`。
- **问题分级（防止吹毛求疵卡死进度）**：
  - **阻断级（Blocking）**。给出精确文件与行号、具体触发路径和现实后果。无阻断项时写 `PASS`。
  - **建议级（Advisory）**：风格偏好、极端理论假设且无现实路径的边缘问题 → 记录即可，不阻断交付。
- **2 轮封顶**：同一改动最多审查 **2 轮**；第 2 轮仍被阻断级问题拦住时，停止循环，直接把分歧摘要和选项交给用户拍板。
- **棘轮原则**：一旦出现被审查退回或被用户纠正的同类错误，优先在当次改动里补成**自动类型检查、单元测试或脚本守卫**，而不是无限加长文字规则。

---

## 四、两种运行形态（日常模式 vs `/swarm` 群聊模式）

1. **模式 A：日常主控派活模式（默认）**
   - 用户与 Antigravity 在同一对话协作，主控按当前预设调度本地摸底与实现。
2. **模式 B：`/swarm` 群聊工作台模式**
   - 当开发多模块网站、复杂工程或用户明确输入 `/swarm` 时切换。
   - Antigravity 担任 `coordinator`（群主）：按模块创建命名成员（并行写代码成员设 `workspace: "share"` 避免写冲突）；同时群主照常通过 `agy-powertools_external` 把硬核后端或最终审查关卡派给 Codex 把关。

---

## 五、与 Muse Agent 的异步协作规范

云端 Muse Agent **不会自动轮询本地文件夹**（除非是另配的定时任务），因此严格遵守以下边界：
- **何时用 Muse Agent**：
  1. 定时自动采集产出文件，由本地 Antigravity/Codex 接手处理；
  2. 需要本机真实 Chrome 登录态、多步点击或高 Token 消耗的跨站抓取/操作；
  3. 需要中转大量网页原文、CSV 或成批截图。
- **怎么交接**：
  1. 建立独立的共享桥接根目录 `<YOUR_MUSE_BRIDGE_DIR>`（与每日定时任务目录隔离，严禁混用）。
  2. Antigravity 按 `templates/muse-handoff.zh-CN.md` 在子目录 `<YOUR_MUSE_BRIDGE_DIR>/<project-slug>/<YYYY-MM-DD>-<task-slug>/` 里写好 `task.md`。
  3. 提示用户给 Muse Agent 发**一句话唤醒口令**（例如：“跑一下 `<YOUR_MUSE_BRIDGE_DIR>/<project>/<task>/task.md`”）。
  4. Muse Agent 落盘 `result.md`（及 `assets/`）后，Antigravity 直接本地读取消化，不需要用户手动复制粘贴长文本。
