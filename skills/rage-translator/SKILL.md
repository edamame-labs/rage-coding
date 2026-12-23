---
name: rage-translator
description: "Use for turning rough gameplay ideas into a testable loop (梳理玩法循环). Use when asked to translate a rough, emotional or dictated coding request into a precise prompt or technical brief. Frustration alone is insufficient. Exclude literal language translation. 中文触发示例「把我的吐槽整理成开发需求」。"
---

# Translate the rant

> “and it translates me into being a good prompter.”

[Dec 13, 2026 · 4:59:01](https://kick.com/xqc/videos/01a270cd-fac8-71fa-94f6-f3f3c0af0ee8?t=17941) · Stream caption excerpt

## Apply it

xQc proposed a translator after a discussion about terminology. This workflow implements that idea. The excerpt does not establish that a tool was built.

Keep the user's intended experience, concrete examples and latest corrections. Translate vague words into observable behavior before naming possible technical causes. Separate known facts from guesses. Preserve exclusions, especially anything the user wants left alone.

Return a paste-ready instruction in the user’s language with the trigger, expected result, constraints and a way to check it. For “the camera feels like jelly when I stop,” try “Release movement on a straight path. The camera should settle without bouncing back. Keep the existing follow distance. Compare the same stop before and after.” Do not assume a particular smoothing algorithm.

If the request ends at rewriting, deliver the prompt and stop. If implementation was also requested, use that brief to guide the change.

For a gameplay loop, trace input → state change → feedback → failure or reward → retry or next action. Sketch it before implementation when requested. Turn physics words into tests. For example, “inertia” could mean that releasing forward lets the wheel coast to a stop. Mark unspecified thresholds as open.

## 把吐槽翻成需求 · 中文

输入「松手了镜头还跟果冻似的，别动跟随距离。」输出「直线移动后松开方向键，镜头应平稳停住，不再来回回弹。保持跟随距离，用同一路线对比修改前后。」

保留用户原话里的场景、目标和限制，按最后一次修正为准。先写触发条件和可观察的结果，把猜测的原因单列。只要求改写时，给一段能直接复制的提示就停。

梳理玩法时写清输入、状态变化、反馈、成败和下一步。把“惯性”写成“松开前进键后轮子继续滑行，逐渐停下”，未约定的距离留待确认。
