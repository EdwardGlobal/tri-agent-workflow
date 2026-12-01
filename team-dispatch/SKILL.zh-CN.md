---
name: team-dispatch
description: 跨工作区通用的多 Agent 协作调度系统（Antigravity 主控 + Native Codex 执行/审查 + Muse Agent 异步浏览器交接）。适用于任何新老项目的跨模型分工、大方案双脑评审、独立模块委托开发、严格代码/逻辑审查、/swarm 群聊协作，以及按需切换模型与推理深度。
---

# Team Dispatch — 跨工作区多 Agent 协作系统

本 Skill 适用于任意本地项目与工作区：由 **Antigravity** 担任唯一面对用户沟通的总控与创作主力，通过 `agy-powertools_external` 调度本机 **Native Codex** 执行独立硬核模块与严格只读审查，并在合适场景下通过 `MuseLink` 共享目录与云端 **Muse Agent** 异步交接。

---

## 一、模型花名册与动态换模规则

1. **每次调度前先读 `roster.json`**：将同目录的 `roster.example.json` 复制为 `roster.json` 按需调整，并运行 `scripts/doctor.py` 校验配置。
2. **硬性成本与强度红线**：
   - 严禁在默认调度中调用 `costGuardrails.forbidDefaultModels` 所列的高消耗模型。
   - GPT 层默认封顶为 **`codex::gpt-6.2-sol`**，最高推理强度为 **`high`**（常规任务用 `medium`，高风险或顽固排障才升 `high`；轻活可用 `codex::gpt-6-luna` `low`）。
3. **随时口头覆盖**：只要用户在对话中明确指定某环节使用的模型或思考强度，立即按当次任务覆盖默认配置，不擅自修改全局 `roster.json`。

---

## 二、核心分工原则（谁做什么）

| 角色 | 归属 | 做什么 | 绝对不做什么 |
| :--- | :--- | :--- | :--- |
| **`pm_lead` / `creative_ui_writer`** | Antigravity（`Gemini 4 Neon` 等） | 需求理解、规划拆解、前端页面与视觉动效、高质量写作与润色、几十行内小改、联调与最终验收 | 不把小改或强前端耦合的活外包给 Codex；不在未经核验时宣称完成 |
| **`fast_helper`** | Antigravity `flash` / `codex::gpt-6-luna (low)` | 批量只读搜索、多文件整理、大输出摘要 | 不负责高风险决策与最终交付 |
| **`hardcore_dev`** | Native Codex（`gpt-6.2-sol`，`medium`~`high`） | **接口已锁死、边界清晰**的独立后端/算法/数据处理模块、复杂重构与顽固 Bug 修复 | 不做几十行内的小修小补、不负责视觉审美与中文用户文案 |
| **`strict_reviewer`** | Native Codex（`gpt-6.2-sol`，`read-only`） | 大方案独立盲审、交付前代码 diff 审查、逻辑/边界漏洞挑刺 | 不得绕过只读权限直接改文件 |
| **`browser_ops`** | Muse Agent（`MuseLink` 共享目录） | 定时采集、需本机真实 Chrome 登录态的高消耗跨站操作、大体积网页素材落盘 | 不用来做 1–2 个公开网页查证或 `localhost` 页面验收（由主控直接完成） |

---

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
   - `reasoningEffort`：默认 `"medium"`，复杂模块或底层排障用 `"high"`；
   - `permission`：`"workspace-write"`（严禁无故要更高权限）；
   - `prompt`：按 `templates/codex-task.zh-CN.md` 填写，写清锁死的接口、允许改动的目录/文件、禁止改动范围与验收命令。
2. **后台并发与不超时等待**：
   - 多模块并发时传 `waitMs: 0`（或 `async: true`）同时拉起多个 worker，随后用 `external_worker_run({ sessionId, waitOnly: true })` 收结果；
   - 任务超过单次等待返回 `stillRunning: true` 时，绝不重发 prompt，继续用 `waitOnly: true` 接续；
   - 同任务追问或修补用 `external_worker_run({ sessionId, prompt, cwd })` 续接原有线程上下文。
3. **主控强制验收**：Codex 交回后，Antigravity 必须亲自读取相关文件 diff 并运行验证命令，确认通过后再向用户汇报。

### 3. 严格审查门禁（两级制 + 最多 2 轮 + 棘轮原则）
重要代码改动、自动化脚本或关键交付物完成后，必须走一轮 `strict_reviewer`（`permission: "read-only"`）：
- **深度选择**：常规代码审查用 `medium`；涉及**资金/账单、权限/认证、数据删除、外部发送/发布**的文件升至 `high`。
- **问题分级（防止吹毛求疵卡死进度）**：
  - **阻断级（Blocking）**：会算错数/钱、丢数据、越权/泄漏凭据、破坏已有流程或导致发布失败，且能说明具体触发路径的问题 → 必须修复。
  - **建议级（Advisory）**：风格偏好、极端理论假设且无现实路径的边缘问题 → 记录即可，不阻断交付。
- **2 轮封顶**：同一改动最多审查 **2 轮**；第 2 轮仍被阻断级问题拦住时，停止循环，直接把分歧摘要和选项交给用户拍板。
- **棘轮原则**：一旦出现被审查退回或被用户纠正的同类错误，优先在当次改动里补成**自动类型检查、单元测试或脚本守卫**，而不是无限加长文字规则。

---

## 四、两种运行形态（日常模式 vs `/swarm` 群聊模式）

1. **模式 A：日常主控派活模式（默认，覆盖约 80% 任务）**
   - 普通单人对话形态，Token 性价比最高。用户只与 Antigravity 对话，轻量搜索派内置 `flash` 子代理，硬核模块与审查通过 Powertools 后台并发派给 Codex。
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
