# 给你的 AI 写一页工作说明

Claude Code 提示词的新闻提供了一个更值得亲手验证的问题：把自己的工作规矩交给 AI，下次接活，它究竟能不能照办？这里有一份中文项目模板、一个打开就能用的离线工具，以及五条带坑的素材登记。

## 先玩 30 秒：五条素材能剪出几秒？

**[下载离线镜头表工作台和模板（ZIP）](https://github.com/zysen1/agent-instructions-lab/archive/refs/heads/main.zip)**。解压 ZIP，双击根目录的 `try.html`，点「生成镜头表」。页面内置虚构教学数据，计算在本机完成，无需账号、API Key 或 Python。也可以导入自己的同格式 CSV。

你会看到可剪的是 **S01、S03、S05，共 10 秒**。S02 写着「本次可用」却没登记来源，S04 有来源但使用范围还待确认。页面会把两条送回待核区，并给出具体原因。在 CSV 副本中把 S04 的状态改成「本次可用」，再次导入：总时长变成 **14 秒**。在真实项目里，先由负责人核实使用范围，再改登记。工具负责按登记筛选。

## 让自己的 AI 也做一次

1. 打开[六条项目规则](templates/AGENTS.md)、[示例素材 CSV](examples/shotlist/素材.csv)和[任务文本](examples/shotlist/任务.md)。普通聊天窗口可直接粘贴三份内容。用 Claude Code、Codex、Gemini CLI、Cursor 或 Copilot，可按[对应工具的安装方法](templates/README.md)让规则随项目载入。
2. 新开一次对话，只给规则、素材和任务。让 AI 返回镜头表与待核表，把它首次生成的 JSON 保存为 `我的结果.json`。练习时让 AI 独立拟表，验收阶段再打开参考结果。
3. 想核对每条字段，下载整个仓库（Code → Download ZIP），解压后在 `examples/shotlist` 里运行下面的命令。Windows 用户可把 `python3` 换成 `py -3`。

```sh
python3 shotlist.py 素材.csv --check 我的结果.json
```

4. 换一份输入再试。只要它把未确认授权的镜头算进去，即使总时长碰巧算对，校验器也会报错。[完整练习、故意做错的反例与测试](examples/shotlist/README.md)

网页和 Python 版都做确定性计算；在聊天窗口实做的那次才是你的模型结果。两者可以相互核对。

## 从爆料里能确认什么？

社区文件在固定版本有 7,832 行、953,659 个 Unicode 字符。我们按具名函数定义数出 129 个，按独立技能条目数出 44 份。文件有多大可以复核；它与某次实际部署逐字一致，目前缺少官方确认。[证据、计数口径与官方披露范围](docs/原帖核查.md)

和这件事放在一起看的是 Anthropic 工程师 2026 年 7 月公开的一次迭代。团队为部分 Claude 5 模型删去超过 80% 的 Claude Code 系统提示词，在他们自己的编程评测上没有测到下降。这是另一项实验，和 11 月社区文件并非同一份材料。[Anthropic 工程原文](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)

## 按你的工作选入口

| 如果你想… | 从这里开始 |
|---|---|
| 五种工具共用一份项目规矩 | [项目文件放置与验证](templates/README.md) |
| 场景复杂时，把一项重复流程封装成 Skill | [原创镜头表审查 Skill](templates/skills/shotlist-review/SKILL.md) |
| 找厂商文档，弄清规则、权限、技能、评测各管什么 | [按问题整理的官方资源导航](docs/资源导航.md) |
| 看别人真实的项目说明、选一门值得做的练习 | [公开项目与交互课程](docs/公开实例.md) |
| 把这套做法用在选题核查、会议交接 | [两份可以直接复制的练习](docs/换一个任务.md) |

原创代码、模板和示例按 [MIT](LICENSE) 提供。外部作品归原作者，本仓库只链接来源。资料整理于 2026-11-27。
