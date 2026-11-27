# 把规则装进自己的项目

先在一个空练习目录试。上层 AI 工具要打开这个目录，项目文件才能和你的提问处于同一工作范围。

| 正在使用的工具 | 在自己的练习目录怎么放 | 如何检查 |
| --- | --- | --- |
| Claude Code | 把这里的 `AGENTS.md` 和 `CLAUDE.md` 同放在根目录。后者用 `@AGENTS.md` 导入共用规则 | 从根目录启动，输入 `/memory` 查看项目文件，再用示例 CSV 测结果 |
| Codex | 把这里的 `AGENTS.md` 放到根目录 | 在项目里开新任务，用样例验证默认规则 |
| Gemini CLI | 把这里的 `AGENTS.md` 和 `GEMINI.md` 同放根目录。后者通过 `@./AGENTS.md` 导入 | 输入 `/memory show`，查找「每个编号」 |
| GitHub Copilot（VS Code） | 将这里 `AGENTS.md` 的正文复制进项目的 `.github/copilot-instructions.md` | 在该仓库的 Copilot Chat 中执行同一任务，检查输出 |
| Cursor | 在当前项目创建一条 Project Rule，选 Always Apply，把这里 `AGENTS.md` 的正文粘进去 | 在 Rules 页面核对其启用状态，再打开新对话测试 |
| 普通聊天窗口 | 把规则正文、素材 CSV 和任务文本一并贴进去 | 按同样的验收命令核对结果 |

**已有规则的项目**先比对内容，把需要的条目合并进去。这里示范的是视频素材登记，换数据时同步改字段和验收方式。

**需要重复审镜头表时**，Claude Code 用户还可将整个 [shotlist-review](skills/shotlist-review/SKILL.md) 文件夹复制到项目的 `.claude/skills/` 下，再在该工作目录输入 `/shotlist-review` 并给出 CSV 和候选 JSON 路径。

[打开五条素材的练习](../examples/shotlist/README.md) · [查看各平台官方说明](../docs/资源导航.md)
