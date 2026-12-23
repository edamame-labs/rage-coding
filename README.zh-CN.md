# ![Rage Coding](assets/rage-coding.webp)

18 个来自 xQc 直播的独立技能，一个[总入口](skills/rage-coding/SKILL.md)。 [English](README.md)

直接安装后，Claude Code 和 Grok Build 用 `/技能名`，Codex 用 `$技能名`，例如 `$zerg-it`。也可以直接描述任务，让助手自动匹配。

| 技能 | 作用 | 调用示例 |
| --- | --- | --- |
| [`/rage-translator`](skills/rage-translator/SKILL.md) | 把吐槽变成可验收的需求 | `/rage-translator 这镜头晃得跟果冻似的。` |
| [`/hallucinate`](skills/hallucinate/SKILL.md) | 在沙盒里探索新玩法 | `/hallucinate 想两套赛车新规则，保留原版。` |
| [`/zerg-it`](skills/zerg-it/SKILL.md) | 让多个助手分工协作 | `/zerg-it 计分和界面分头做，最后联调。` |
| [`/keep-the-best`](skills/keep-the-best/SKILL.md) | 保留选中的版本再做变体 | `/keep-the-best 保留第二版，只改操作方式。` |
| [`/make-me-feel`](skills/make-me-feel/SKILL.md) | 按体验反馈调整设计 | `/make-me-feel 这条路太冷清了，路线别改。` |
| [`/reference-first`](skills/reference-first/SKILL.md) | 对照实物制作 | `/reference-first 先按这组照片把比例做准。` |
| [`/more-spells`](skills/more-spells/SKILL.md) | 发现没用上的工具 | `/more-spells 还有什么招能排查场景卡顿？` |
| [`/do-the-thing`](skills/do-the-thing/SKILL.md) | 接手技术细节 | `/do-the-thing 帮我用 Git 隔离改动，别丢代码。` |
| [`/spellbook`](skills/spellbook/SKILL.md) | 约定项目暗号 | `/spellbook 今天说“点名”就展示每个助手的成果。` |
| [`/live-board`](skills/live-board/SKILL.md) | 查看实时进度 | `/live-board 谁还在跑？给我看成果。` |
| [`/overnight-cook`](skills/overnight-cook/SKILL.md) | 分批执行，逐项保存 | `/overnight-cook 跑到北京时间早九点，每项都存档。` |
| [`/pause-and-reiterate`](skills/pause-and-reiterate/SKILL.md) | 暂停并重新对齐 | `/pause-and-reiterate 先停。我们从哪一步跑偏了？` |
| [`/no-workarounds`](skills/no-workarounds/SKILL.md) | 按原故障场景验证修复 | `/no-workarounds 切到别的应用后再测踏板。` |
| [`/mega-cook`](skills/mega-cook/SKILL.md) | 集中打磨关键细节 | `/mega-cook 车拉近看也要经得起推敲。` |
| [`/overcooked`](skills/overcooked/SKILL.md) | 撤回多余要求 | `/overcooked 蓝图那步算了，不同车型照做。` |
| [`/act-it-out`](skills/act-it-out/SKILL.md) | 按演示还原动作 | `/act-it-out 按 Shift 时照视频里的节奏翻滚。` |
| [`/smooth-transition`](skills/smooth-transition/SKILL.md) | 把工作交给下个助手 | `/smooth-transition 交接时带上能复现问题的测试。` |
| [`/listen-mode`](skills/listen-mode/SKILL.md) | 听完再动手 | `/listen-mode 我要说三处修改，等我说开始。` |

通过 Claude Code 插件安装时，在 `/` 菜单里选择带插件名的命令，例如 `/rage-coding:zerg-it`。

## 总入口的五个口令

这五个词是 `rage-coding` 的参数，单装总入口就能用。Claude Code 直接安装后可用 `/rage-coding observe`，Codex 示例见下表。

| 示例 | 做到哪一步 |
| --- | --- |
| `$rage-coding observe 看这段录像里松手后车轮滑了多久。` | 标出时间点和观察结果，到此停手 |
| `$rage-coding yoink 按刚才的滑行时间调这辆车，转向别动。` | 同条件反复对比，保留最佳版并复核 |
| `$rage-coding enhance 轮胎看起来悬空了。` | 针对接触阴影等具体问题做前后对比 |
| `$rage-coding sweatshop 看看各工位的最新成果。` | 展示已有任务和证据，不启动新助手 |
| `$rage-coding hypercook 对照我的样片调滑行和光影。` | 在同一轮对照中兼顾手感和画面，没改善就停 |

口令根据 [12 月 22 日视频](https://www.youtube.com/watch?v=8JgklFfu6uU&t=2580s)的研究笔记改编，未独立核对完整字幕或原始技能文件。

## 把吐槽翻成需求

同一套命令支持中英文。下面是改写示例。

> **你**　`$rage-translator` 松手了镜头还跟果冻似的，别动跟随距离。
>
> **AI**　直线移动后松开方向键，镜头应平稳停住，不再来回回弹。保持跟随距离，用同一路线对比修改前后。

## 快速安装

在目标项目里用已登录的 [GitHub CLI](https://cli.github.com/manual/gh_skill_install) 运行对应的一行。

```sh
gh skill install edamame-labs/rage-coding --all --agent grok --scope project
gh skill install edamame-labs/rage-coding --all --agent claude-code --scope project
gh skill install edamame-labs/rage-coding --all --agent codex --scope project
```

只装一个技能时，把 `--all` 换成技能名，例如 `hallucinate`。新开会话，用 `$hallucinate`（Codex）或 `/hallucinate`（Claude Code）加上你的创意。整包也支持原来的 `$rage-coding hallucinate`。

[更多安装方式和验证步骤](docs/install.zh-CN.md) · [技能入口](skills/rage-coding/SKILL.md)

非官方项目，与 xQc 无隶属关系。点击技能可查看直播或剪辑转录的时间戳和原话。

## 许可证

本项目的原创代码、技能指令和文档采用 [MIT 许可证](LICENSE)。引用的原文和 `assets/` 目录中的美术作品不在授权范围内。
