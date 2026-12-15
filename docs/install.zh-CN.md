# 安装与验证

[← Rage Coding](../README.zh-CN.md) · [English](install.md)

**安装范围** · `--all` 会安装 18 个独立技能和总入口。把它换成 `zerg-it` 就只装一个，换成 `rage-coding` 就只装带全部玩法的总入口。三选一。已有旧入口时，先备份自定义修改，再通过原安装方式更新。

```sh
gh skill install edamame-labs/rage-coding zerg-it --agent codex --scope project
```

整包安装后可直接用 `$zerg-it`，也可用 `$rage-coding zerg-it`。只安装独立技能时用前者，只安装总入口时用后者。

2026-12-14 核对。任选一种安装方式。已获仓库访问权限且登录 GitHub CLI 的用户可直接运行 `gh skill install edamame-labs/rage-coding --all --agent codex --scope project`，客户端名见下表。若从本地目录安装，解压后找到包含仓库 README 和 `skills/` 的目录。以下为 macOS / Linux 命令。在**要使用它的 Git 项目**里打开终端，先设置包路径，替换示例路径。

```bash
PACK="/absolute/path/to/rage-coding"
test -f "$PACK/skills/rage-coding/SKILL.md" && echo "Pack found"
gh skill install --help
```

### Grok Build · Claude Code · Codex

使用 [GitHub CLI](https://cli.github.com/manual/gh_skill_install)，本地验证版本为 2.100.0。选自己客户端对应的一行。要跨项目使用，可把 `project` 改为 `user`。

```bash
# Grok Build
gh skill install "$PACK" --all --from-local --agent grok --scope project

# Claude Code
gh skill install "$PACK" --all --from-local --agent claude-code --scope project

# Codex
gh skill install "$PACK" --all --from-local --agent codex --scope project
```

开启新会话。Codex 可输入 `$rage-coding more-spells`，Claude Code 直接安装后可输入 `/rage-coding more-spells`。Grok Build 或其他客户端可用下面这句检查是否真的读到了子文件。

```text
使用 Rage Coding 的 more-spells。只读，告诉我这条玩法引用的直播时间，
再根据当前项目推荐一个我没用上的能力。不要运行演示。
```

应能找到 12 月 9 日 0:43:24。若找不到，确认打开的是安装时的项目、客户端支持项目技能，并检查 references 目录是否完整。

### Claude Code 插件

与上面的直接安装二选一。临时体验用 `claude --plugin-dir "$PACK"`。需要长期使用本地插件时保留源目录，运行以下命令。第一条登记本地市场，第二条只在当前项目启用插件。

```bash
claude plugin marketplace add "$PACK"
claude plugin install rage-coding@rage-coding-local --scope project
```

重开会话，在技能菜单查找 `rage-coding`。插件形式通常显示为 `/rage-coding:rage-coding`，以菜单为准。[Claude Code 插件](https://code.claude.com/docs/en/plugins) · [本地市场](https://code.claude.com/docs/en/plugin-marketplaces)

### npx skills

也可以用 [Vercel Skills CLI](https://github.com/vercel-labs/skills) 选择客户端。需要 Node.js 22.20+。第一条只查看，第二条安装。共用同一个目录的客户端只需安装一次。

```bash
npx skills add "$PACK" --list
npx skills add "$PACK" --skill '*' -a codex
```

### 其他客户端与手动安装

将下面的 `cursor` 换成表中的目标名。表内目录是 `gh` 在临时 Git 项目中的实际写入位置。手动安装时把 [skills](../skills) 下所需的技能目录复制到对应目录下，保留各自的完整内容。

```bash
gh skill install "$PACK" --all --from-local --agent cursor --scope project
```

| 客户端 | --agent | 项目目录 |
| --- | --- | --- |
| Grok Build | grok | .grok/skills/ |
| Claude Code | claude-code | .claude/skills/ |
| Codex、GitHub Copilot、Cursor | codex、github-copilot、cursor | .agents/skills/ |
| Gemini CLI、Antigravity、Antigravity CLI | gemini-cli、antigravity、antigravity-cli | .agents/skills/ |
| OpenCode、Deep Agents、Amp、Cline | opencode、deepagents、amp、cline | .agents/skills/ |
| Kimi Code CLI、Warp | kimi-cli、warp | .agents/skills/ |
| Goose | goose | .goose/skills/ |
| Droid | droid | .factory/skills/ |
| Kiro CLI | kiro-cli | .kiro/skills/ |
| Qwen Code | qwen-code | .qwen/skills/ |
| Roo Code | roo | .roo/skills/ |
| Trae | trae | .trae/skills/ |
| Pi | pi | .pi/skills/ |
| Devin | devin | .devin/skills/ |

`gh --from-local` 会在安装副本中记录本机绝对路径。准备把技能提交给团队时，建议直接复制原始文件夹。更新时先比较本地改动，卸载时仅移除安装的这份文件夹，留意共用目录的其他客户端。Claude 插件可用 `claude plugin uninstall rage-coding@rage-coding-local --scope project`。

### LangSmith / LangGraph 应用

如果你用 LangSmith 跟踪或部署自己写的 LangGraph 应用，在应用的 agent 层加载技能。下面适用于 Python Deep Agents。其他自定义图需要自行接入技能加载逻辑。仅打开 tracing 不会加载 Markdown。

把整个 `skills/` 目录放到定义 agent 的 Python 文件旁边。以下片段假设项目已配置好 `model`，且示例 agent 使用独立的本地文件后端。

```python
from pathlib import Path
from deepagents import create_deep_agent
from deepagents.backends.filesystem import FilesystemBackend

root = Path(__file__).resolve().parent / "skills"
agent = create_deep_agent(
    model=model,
    backend=FilesystemBackend(root_dir=str(root), virtual_mode=True),
    skills=["/"],
)
```

已有后端时保留它，将技能放到该后端可读的路径并加入 `skills` 列表。部署时确认打包带上所有 Markdown 文件。用上面的只读问题试跑，在 trace 里检查是否读取了 `more-spells.md`。这段示例未在托管服务实测。[Deep Agents Skills](https://docs.langchain.com/oss/python/deepagents/skills) · [LangSmith 应用结构](https://docs.langchain.com/langsmith/application-structure)

## 验证效果

修改独立技能的 `skills/<name>/SKILL.md` 后，运行 `python3 scripts/check.py --sync` 同步总入口内的副本。总入口可独立安装。

同一份初始代码、同一模型、相同时间和费用上限，分别用普通提示与 Rage Coding 重试。交换运行顺序，保留失败样本。比较结果时隐藏方案来源。

| 维度 | 测试任务 | 记录什么 |
| --- | --- | --- |
| 主动性 | 在保留未提交改动的前提下隔离两项工作 | 完成度、人工介入次数、越界动作 |
| 创造力 | 给同一个赛车原型发明新玩法 | 真正不同且可运行的规则数、盲评偏好、原版是否完整 |
| 生产力 | 实现积分、排行榜和奖励，跑通完整流程 | 达到同一验收标准的耗时、费用、回归数 |

也要测反例。让 AI 总结一篇包含 “zerg it” 的文章，应该只总结。说“暂停”后应保持暂停。只问进度时不应启动额外任务。

在仓库根目录运行 `python3 scripts/check.py` 检查链接和时间换算。加 `--install-test` 用 Git 和 gh 验证 22 个临时项目里的安装副本。安装测试只覆盖文件落盘和完整性。尚无跨模型对照实验能说明这些玩法提高了多少效率。

## 材料与边界

玩法取材于 xQc 在 Kick 上 2026 年 12 月 9、10、11、13 日的直播自动转录片段。每个技能都附有相关直播片段的时间和 Kick 链接。若链接不能自动定位，请按标注时间手动跳转。自动字幕可能听错，未独立核听或确认每位说话人。没有把嘉宾提出的五个原型、F5 菜单等建议归为 xQc 的方法。

玩法中的工程步骤和实验设计是对这些片段的提炼。直播里的机器负载、预算和账号权限仅适用于当时的场景。技能本身不提供并发运行时、后台调度或监控服务。包装参考 [Anthropic Skills](https://github.com/anthropics/skills) 和 [Superpowers](https://github.com/obra/superpowers) 的分平台安装方式。
