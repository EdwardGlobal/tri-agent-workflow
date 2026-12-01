# Muse-Bridge — 跨项目异步协作规范

> **用途**：本目录是本地 Agent（**Antigravity + Codex**）与云端 **Muse Agent**（`Muse for Chrome` + `MuseLink`）之间的统一跨项目异步交接根目录。
> **目录隔离**：请将本目录与每日定时采集目录严格隔开，避免自动化任务与临时项目任务互相覆盖。

---

## 一、目录结构约定

每个跨项目交接任务在本目录下按「项目 / 日期-任务」建立独立子目录：

```text
<YOUR_MUSE_BRIDGE_DIR>/
├── README.md                              # 本协议说明
├── ONBOARDING-PROMPT.md                   # 发给 Muse Agent 的一次性协作初始化 Prompt
└── <project-slug>/
    └── <YYYY-MM-DD>-<task-slug>/
        ├── task.md                        # Antigravity 写入的任务单（Muse 只读，禁止修改）
        ├── result.md                      # Muse 执行完写入的结果文件
        └── assets/                        # Muse 保存的截图、CSV 或导出附件
```

---

## 二、三方职责与交互流

1. **Antigravity + Codex（本机主控与开发/审查）**：
   - 负责需求规划、本地代码与文件读写、数据加工、网页开发与严格只读审查。
   - 只有遇到「需要真实 Chrome 登录态」「跨站多步操作」或「高 Token 批量采集」时，才在对应子目录生成 `task.md`。
2. **Muse Agent（云端 + `Muse for Chrome` + `MuseLink`）**：
   - 通过 **MuseLink** 访问本目录，**只读 `task.md`**，在你的真实 Chrome 会话中按步骤执行浏览器操作。
   - 将结构化结果写入同目录 `result.md`，截图/附件存同目录 `assets/`，并在 `result.md` 顶部写清状态。
3. **你（唯一人工触发与拍板节点）**：
   - 首次配置：在 `MuseLink` 中授权挂载 `<YOUR_MUSE_BRIDGE_DIR>`（保留读写权限以便写回 `result.md`）。
   - 日常协作：
     1. Antigravity 写好 `task.md` 后，你对 Muse Agent 发一句：「跑一下 `<YOUR_MUSE_BRIDGE_DIR>/<project>/<task>/task.md`」。
     2. Muse 回复完成后，你对 Antigravity 说一句：「Muse 跑完了，读一下 `result.md` 继续」。

---

## 三、`result.md` 交付头格式（Muse 必写）

```markdown
STATUS: COMPLETED | PARTIAL | BLOCKED
EXECUTED_AT: YYYY-MM-DD HH:mm (Timezone)
TARGET_URLS: <实际访问过的核心 URL>
ASSETS_DIR: ./assets/

## 执行摘要
...

## 提取结果（逐条附一手来源 URL；缺失标 TBD，禁止脑补）
...

## 阻塞/未完成说明（如有）
...
```

---

## 四、硬性安全与不覆盖规则

- **不覆盖任务单**：Muse Agent 绝不修改、覆盖或删除 `task.md`。
- **不替用户越权操作**：遇到未登录页面、验证码/人机验证、付款确认或敏感权限弹窗时，立即停止并在 `result.md` 标记 `STATUS: BLOCKED` 说明停在哪一页，由你亲自处理。
- **默认只读采集**：除非 `task.md` 明确授权且标明用户已批准，否则禁止执行发帖、点赞、评论、提交表单、购买或删除。
