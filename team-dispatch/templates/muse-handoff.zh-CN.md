# Muse 异步任务交接单模板（`MuseLink` 共享目录）

使用说明：当需要让云端 Muse Agent 通过本机 Chrome 插件执行高消耗/强登录态网页任务时，由 Antigravity 将本交接单写入 MuseLink 挂载的共享子目录（如 `<YOUR_MUSE_BRIDGE_DIR>/<project-slug>/<YYYY-MM-DD>-<task-slug>/task.md`），再由用户用一句话唤醒 Muse 读取执行。

---

## 模板正文（`task.md`）

```markdown
# Muse 浏览器执行任务单

- **任务名称**：<简短任务名>
- **目标执行端**：Muse Agent（使用本机 Chrome 登录态插件）
- **输出位置**：<共享任务目录>/result.md（如需保存截图，存放在同目录 `./assets/` 下）
- **写入模式**：仅写 `result.md` 与 `assets/`，严禁修改或覆盖同目录 `task.md` 及其他已有文件。

## 一、目标站点与操作步骤
1. 打开：<完整 URL>
2. 执行动作：<翻页 / 筛选 / 点击展开 / 抓取字段等具体步骤>
3. 提取内容：<明确需要的字段、原始链接、时间戳或局部截图>

## 二、安全与停止条件（遇到即停，禁止绕过）
- 若遇到需要重新登录账号、验证码 / 人机校验、付款确认或敏感权限弹窗，**立即停止**，不要尝试自动登录或绕过，在 `result.md` 标明 `STATUS: BLOCKED` 及停在哪个页面并通知用户处理。
- 默认只读采集，除非任务单明确写明且用户已确认，否则禁止执行提交表单、发帖、点赞、评论、删除或购买操作。

## 三、交付格式要求（写入 `result.md`）
- 首部标注：`STATUS: COMPLETED | PARTIAL | BLOCKED`、`EXECUTED_AT: YYYY-MM-DD HH:mm`、`TARGET_URLS`、`ASSETS_DIR: ./assets/`。
- 正文按条整理原始数据（保留一手链接与原文关键句，未知标 `TBD`，不脑补）。
- 若有截图，注明相对路径及每张图对应的条目说明。
```
