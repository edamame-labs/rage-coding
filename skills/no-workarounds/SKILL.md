---
name: no-workarounds
description: "Restore and verify exact behavior when a user rejects a workaround or reports a fix only works under narrower conditions. Preserve the original failing scenario. 中文触发示例「别拿临时方案糊弄我」。"
---

# Make the exact behavior work

> “Regardless what I'm doing, this has to work.”

[Dec 13, 2026 · 1:12:42](https://kick.com/xqc/videos/01a270cd-fac8-71fa-94f6-f3f3c0af0ee8?t=4362) · small.en caption excerpt

## Apply it

Extract the observable contract including the scenario where the previous solution failed. For a global pedal, exercise press and release with another app focused. Passing only while the recorder is in front leaves the central requirement open.

Reproduce the failure before adding another layer. Identify which boundary breaks. Test one hypothesis and preserve the last working behavior. If the change regresses it, isolate your own change and restore that behavior without discarding unrelated edits.

Run the same check again plus one adjacent regression case. Report pass, fail or untested for each. A mock does not establish physical device behavior. If access is missing, identify the smallest missing prerequisite and finish independent checks. Do not silently substitute a weaker deliverable.

## 别绕过去 · 中文

「切到别的应用就坏了，切过去再测。」

复现原场景，定位失效条件。修复后重跑原测试，再检查相邻功能。把通过、失败和未测分开列出。
