# Agent 自动安装与复刻清单（`INSTALL_FOR_AGENT.zh-CN.md`）

[English](INSTALL_FOR_AGENT.md) | 简体中文

本清单专门写给 **Antigravity**（或其他本地编码 Agent）读取执行。新用户只需把下方的一键指令直接发给自己的 Agent，即可自动完成本地全部目录、Skill、模板、规则片段与自检配置，最后只需人工点完 3 步登录与配对。

---

## 一键复制指令（直接发给你的 Agent）

```text
请帮我按 https://github.com/EdwardGlobal/tri-agent-workflow/blob/main/INSTALL_FOR_AGENT.zh-CN.md 复刻这套三端多 Agent 协作系统：
1. 将 https://github.com/EdwardGlobal/tri-agent-workflow.git 克隆到我本地的项目目录（如果不确定放哪个盘再问我）。
2. 严格按文档里的「Agent 自动执行步骤」把本地能自动配的步全部配完：建好独立的 Muse-Bridge 共享目录、生成并替换好 roster.json、安装/联接 team-dispatch Skill、把路由片段追加进我的全局 GEMINI.md（保留我原有规则不覆盖）、按需安装 agy-fast 与 Agy Powertools，并跑通 doctor.py 和单元测试。
3. 不要猜测或绕过任何账号登录。本地全部配完并自检通过后停下来，把需要我手动点鼠标的 3 步清单列给我。
```

---

## Agent 自动执行步骤（按顺序执行）

执行以下每一步时，严禁覆盖用户原有配置文件或无关目录。

### 第 1 步：克隆仓库并检查运行环境
1. 将 `https://github.com/EdwardGlobal/tri-agent-workflow.git` 克隆到用户指定或常用的本地工作目录（例如 `D:\Projects\tri-agent-workflow` 或 `~/Projects/tri-agent-workflow`）。
2. 检查 `python --version`（需 `>= 3.10`）与 `node --version`（`agy-fast` 需要 `>= 20`）。若缺失或版本不足，明确提示用户。

### 第 2 步：创建独立的 `Muse-Bridge` 共享目录
1. 在与任何定时采集目录隔离的位置，新建专用共享根目录 `<BRIDGE_DIR>`（例如 `D:\Muse-Bridge` 或 `~/Muse-Bridge`）。
2. 将仓库中的 `muse-bridge/README.zh-CN.md` 复制为 `<BRIDGE_DIR>/README.md`；将 `muse-bridge/ONBOARDING-PROMPT.zh-CN.md` 复制为 `<BRIDGE_DIR>/ONBOARDING-PROMPT.md`，并把其中的 `<YOUR_MUSE_BRIDGE_DIR>` 替换为实际 `<BRIDGE_DIR>` 路径。

### 第 3 步：配置 `team-dispatch` 共享 Skill 与 `roster.json`
1. 将 `team-dispatch/roster.example.json` 复制为 `team-dispatch/roster.json`。
2. 把 `team-dispatch/roster.json` 中的 `<YOUR_MUSE_BRIDGE_DIR>` 替换为实际 `<BRIDGE_DIR>` 路径（注意 JSON 字符串转义）。
3. 将 `team-dispatch/` 安装到用户本地的共享个人 Skill 目录：
   - Antigravity 个人 Skill 目录（如 `~/.gemini/antigravity/skills/team-dispatch` 或当前宿主使用的个人 Skill 根目录）；
   - 若本机存在 Codex Skill 目录（如 `~/.agents/skills/`），为其建立指向同一 `team-dispatch` 目录的目录联接（Windows Junction / POSIX Symlink），确保两端共用同一份 `SKILL.md` 与 `roster.json`。

### 第 4 步：非破坏性追加全局路由入口
1. 找到用户的 `~/.gemini/GEMINI.md`（若不存在则新建）。
2. 检查其中是否已有 `team-dispatch` 路由规则；若无，将 `snippets/GEMINI.zh-CN.example.md` 的内容**追加**到文件末尾，绝不覆盖原有规则。

### 第 5 步：安装前置胶水插件（可脚本化部分）
1. **agy-fast**：若 `node >= 20` 可用且尚未安装，运行 `npx -y agy-fast install`（或参照 [agy-fast 快速开始](https://github.com/INK-Q/agy-fast#quick-start)）。
2. **Agy Powertools**：若尚未安装，参照 [Agy Powertools Agent 安装指南](https://github.com/WhiteBr1ck/agy-powertools/blob/main/docs/INSTALL_AGENT.md) 为 Antigravity 安装。

### 第 6 步：运行本地自检与单元测试
在克隆后的 `tri-agent-workflow` 根目录运行：
```bash
python -m unittest discover -s tests -v
python scripts/doctor.py --roster team-dispatch/roster.json --bridge-dir "<BRIDGE_DIR>"
```
确认单元测试全部通过且 `doctor.py` 返回退出码 `0`（Python、11+ 份模板、`roster.json` 护栏与 `bridge-dir` 均为 `PASS`）。

---

## 必须停下交由用户手动完成的 3 步清单

第 6 步验证通过后，向用户汇报已完成项，并把以下 **3 步人工操作**清晰列给用户：

1. **Codex Desktop 登录与 Powertools 开关**：
   - 确认本机已安装并登录 **Codex Desktop**；
   - 重启 **Antigravity**，打开 **Powertools → 设置 → 高级功能** 启用子智能体，默认目标选 `codex::gpt-6.2-sol`（`medium`）。
2. **Tailscale 与 MuseLink 客户端绑定**：
   - 安装并登录 [Tailscale](https://tailscale.com/download)；
   - 安装 [MuseLink](https://github.com/Aenvo/MuseLink/releases/latest)，授权挂载 `<BRIDGE_DIR>`（保留读写权限），保存设备名称并生成专用令牌。
3. **安装 Chrome 扩展并绑定云端 Muse Agent**：
   - 在你的常用 Chrome 浏览器中手动安装 **Muse for Chrome** 扩展并登录你的 Muse 账号；
   - 打开 `<BRIDGE_DIR>/ONBOARDING-PROMPT.md`，全文复制发给 **Muse Agent**，再把 MuseLink 令牌填入它发回的安全卡片，确认回复「Muse-Bridge 已连通，协议已确认」。
4. **最后做一次连通验收**：
   - 新开一个 Antigravity 对话，让它用 `read-only` 模式向 `codex::gpt-6.2-sol` 发一次只读测试或代码检查，确认本地 Codex 链路畅通。
