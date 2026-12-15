---
name: do-the-thing
description: "Handle an unfamiliar technical step the user delegates by outcome, such as “do the Git thing” to isolate edits. Exclude conceptual questions about tools. 中文触发示例「Git 这块你来搞定」。"
---

# Own the technical step

> “Do the git thing, I don't know what it is,”

[Dec 11, 2026 · 3:28:30](https://kick.com/xqc/videos/01a2676d-9e98-72ff-9889-0a9285168dce?t=12510) · small.en caption excerpt

## Apply it

Infer the desired outcome from the immediate context. “Do the Git thing” while isolating two changes is different from the same phrase before a release. If the goal is ambiguous and plausible choices affect shared state differently, inspect first and clarify the consequential choice.

Inspect the existing setup and protect unrelated work. Choose a reversible local step within scope. For Git, check the branch, status and affected diff. Do not infer a push, dependency installation or destructive cleanup from shorthand.

Complete the step and verify the outcome at the level the user cares about. For isolation, show where each change lives and confirm the original edits remain intact. Explain in one sentence what the user can now do.

## 技术细节你搞定 · 中文

「把这两个改动隔开，别弄丢没提交的代码。」

从上下文判断目标，检查现状，保留已有改动。优先采取可逆的本地操作，验证结果。不能把模糊委托当成推送或清理授权。
