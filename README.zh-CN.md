# Tri-Agent Workflow（`Antigravity` + `Codex` + `Muse Agent` 跨项目协作流）

![Tri-Agent Workflow](assets/cover-tri-agent-workflow.jpg)

[English](README.md) | 简体中文

[![⚡ 一键交给 Agent 自动部署](https://img.shields.io/badge/%E2%9A%A1_%E4%B8%80%E9%94%AE%E4%BA%A4%E7%BB%99_Agent_%E8%87%AA%E5%8A%A8%E9%83%A8%E7%BD%B2-0f62fe?style=for-the-badge)](INSTALL_FOR_AGENT.zh-CN.md)

一套轻量、可跨项目复用的多 Agent 协作编排脚手架：把 **Antigravity**（总控、前端审美与高质量写作）、**Native Codex**（接口锁死的独立后端模块、严格只读代码/方案审查与封面出图）以及 **Muse Agent**（云端 + Chrome 插件处理真实登录态与高消耗网页任务）接成一套稳定流水线。

不用再等“全能单模型”，也不用自己在几个对话框之间当上下文搬运工。按模型脾气分好工、把思考强度与权限上限写进一份 `roster.json`，开任何新项目都能直接复用。

---

## ⚡ 懒得手动配？点右上角复制，直接交给你的 Agent（推荐）

把下面这段指令直接复制发给 **Antigravity**（或其他本地编码 Agent），它会自动完成克隆、目录搭建、Skill 联接、规则追加和 `doctor.py` 自检，最后只留给你 3 步需要自己点鼠标的登录与配对：

```text
请帮我按 https://github.com/EdwardGlobal/tri-agent-workflow/blob/main/INSTALL_FOR_AGENT.zh-CN.md 复刻这套三端多 Agent 协作系统：
1. 将 https://github.com/EdwardGlobal/tri-agent-workflow.git 克隆到我本地的项目目录（如果不确定放哪个盘再问我）。
2. 严格按文档里的「Agent 自动执行步骤」把本地能自动配的步全部配完：建好独立的 Muse-Bridge 共享目录、生成并替换好 roster.json、安装/联接 team-dispatch Skill、把路由片段追加进我的全局 GEMINI.md（保留我原有规则不覆盖）、按需安装 agy-fast 与 Agy Powertools，并跑通 doctor.py 和单元测试。
3. 不要猜测或绕过任何账号登录。本地全部配完并自检通过后停下来，把需要我手动点鼠标的 3 步清单列给我。
```

完整 Agent 清单：[INSTALL_FOR_AGENT.zh-CN.md](INSTALL_FOR_AGENT.zh-CN.md) | [INSTALL_FOR_AGENT.md](INSTALL_FOR_AGENT.md)

---

## 整体架构与模型路由

### 1. 三端协作调度结构

![三端协作架构图](assets/01-three-agent-architecture.png)

- **Antigravity（`Gemini 4 Neon` / `flash`）**：唯一面对你的前台总控。负责需求拆解、架构规划、前端页面与动效打磨、高质量写作与编辑润色、几十行内顺手改完，以及并行只读检索。
- **Native Codex（`GPT-6.2-Sol` / `GPT-6-Luna` / 生图模型）**：通过 `agy-powertools_external` 在后台异步调起本机 Codex，负责独立后端模块（`workspace-write`）、两级制严格审查（`read-only`，最多 2 轮）与封面生图。
- **Muse Agent（`Muse for Chrome` + `MuseLink`）**：直接运行在你自己的 Chrome 会话里，通过本地共享目录 `task.md -> result.md` 协议承接强登录态和重网页操作。

### 2. 按任务分配模型、思考强度与权限边界

![模型与思考强度路由表](assets/02-model-effort-routing.png)

| 角色 | 归属与模型 | 默认思考强度 | 权限上限 | 主要职责 |
| :--- | :--- | :--- | :--- | :--- |
| `pm_lead` / `creative_ui_writer` | Antigravity（`Gemini 4 Neon`） | 常规 `medium` / 复杂 `high` | 主控工作区 | 统筹规划、前端视觉、文案与联调 |
| `fast_helper` | Antigravity `flash` / `GPT-6-Luna` | `low` | `read-only` | 全仓搜索、批量整理与摘要 |
| `hardcore_dev` | Native Codex（`GPT-6.2-Sol`） | `medium`（复杂升 `high`） | `workspace-write` | 接口锁死的独立后端与测试 |
| `strict_reviewer` | Native Codex（`GPT-6.2-Sol`） | `medium`（高风险升 `high`） | `read-only`（2 轮封顶） | 大方案盲审与代码 diff 门禁 |
| `cover_image_gen` | Native Codex（`image_gen__imagegen`） | `medium` | `workspace-write` | 封面出图与局部精修 |
| `browser_ops` | Muse Agent（`MuseLink`） | 默认档（自动） | 仅限指定共享目录 | 登录态网页操作与批量采集 |

---

## 前置依赖（三个开源胶水插件）

本仓库仅包含编排协议、脱敏模板与自检脚本；三个上游插件请按官方仓库独立安装（版权与功劳归各自原作者所有）：

1. **[Agy Powertools](https://github.com/WhiteBr1ck/agy-powertools)** — 打通 Antigravity 与本机 Codex Desktop，支持后台异步派发与侧边栏查看差异。
   - 安装指南：[INSTALL_AGENT.md](https://github.com/WhiteBr1ck/agy-powertools/blob/main/docs/INSTALL_AGENT.md) | [Releases](https://github.com/WhiteBr1ck/agy-powertools/releases)
2. **[agy-fast](https://github.com/INK-Q/agy-fast)** — 合并本地搜索、符号大纲、跨文件原子编辑与并发检查，压低上下文膨胀（需 Node.js >= 20）。
   - 安装命令：`npx -y agy-fast install`（见 [快速开始](https://github.com/INK-Q/agy-fast#quick-start)）
3. **[MuseLink](https://github.com/Aenvo/MuseLink)** — 按目录树精确限权，通过加密 HTTPS（搭配 [Tailscale](https://tailscale.com/download) 或 Cloudflare 隧道）把指定本地目录挂给云端 Muse Agent。
   - 客户端下载：[MuseLink Releases](https://github.com/Aenvo/MuseLink/releases/latest)

---

## 手动 3 分钟快速上手

1. **克隆本仓库**：
   ```bash
   git clone https://github.com/EdwardGlobal/tri-agent-workflow.git
   cd tri-agent-workflow
   ```
2. **生成你的本地花名册配置**（`team-dispatch/roster.json` 已加入 `.gitignore`，不会误传私有修改）：
   ```bash
   cp team-dispatch/roster.example.json team-dispatch/roster.json
   ```
3. **运行零外部依赖的一键环境自检脚本**：
   ```bash
   python scripts/doctor.py --roster team-dispatch/roster.json
   ```
   若已建好 `Muse-Bridge` 目录，可一并检查目录准备情况：
   ```bash
   python scripts/doctor.py --roster team-dispatch/roster.json --bridge-dir /path/to/Muse-Bridge
   ```
4. **注册全局 Skill 与入口片段**：
   - 将 `team-dispatch/` 放入你的个人 Skill 目录（并按需给 Codex 建立目录联接），把 `snippets/GEMINI.zh-CN.example.md` 的片段贴进全局 `~/.gemini/GEMINI.md`。
5. **初始化 `Muse-Bridge` 共享目录**：
   - 在与定时任务隔离的位置新建共享目录并放入 `muse-bridge/README.zh-CN.md`，在 `MuseLink` 中授予读写权限后，把 `muse-bridge/ONBOARDING-PROMPT.zh-CN.md` 一次性发给 Muse Agent 完成绑定。

---

## 装完建议先跑两步连通验收

1. **验 Codex 链路**：新开会话让 Antigravity 用 `read-only` 权限向 `codex::gpt-6.2-sol` 发一次代码或方案审校，确认回执显示本机 `codex-desktop` 引擎与只读权限。
2. **验 Muse Agent 链路**：先让 Muse Agent 试读 `Muse-Bridge` 根目录下的 `README.md`，确认返回 `HTTP 200` 并能准确复述内容，再派真实 `task.md -> result.md` 网页任务。

> **实测范围说明**：本仓库的 `scripts/doctor.py`、单元测试、本地 Codex `read-only` 审校调度以及 `MuseLink` 只读试读已完成实测验证；具体业务项目的 `workspace-write` 后端交付和 `result.md` 写回权限需结合你本机环境与 `MuseLink` 授权验证。

---

## 仓库目录结构

```text
tri-agent-workflow/
├── README.md                          # 英文主说明
├── README.zh-CN.md                    # 简体中文说明
├── INSTALL_FOR_AGENT.md               # Agent 自动安装清单（英文）
├── INSTALL_FOR_AGENT.zh-CN.md         # Agent 自动安装清单（中文）
├── LICENSE                            # MIT 开源协议
├── assets/                            # 架构与路由示意图
├── team-dispatch/                     # 中英双语调度规范、花名册模板与派活单
├── muse-bridge/                       # 中英双语共享目录交接协议与初始化 Prompt
├── snippets/                          # 全局 GEMINI.md 触发入口片段
├── scripts/doctor.py                  # 零外部依赖环境与护栏自检脚本
└── tests/test_doctor.py               # doctor.py 自动化单元测试
```

## 开源协议

[MIT](LICENSE)
