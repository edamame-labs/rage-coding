# ![Rage Coding](assets/rage-coding.webp)

18 standalone skills inspired by xQc, plus one [shared entry point](skills/rage-coding/SKILL.md) · [简体中文](README.zh-CN.md)

After direct installation, use `/skill-name` in Claude Code or Grok Build and `$skill-name` in Codex (e.g. `$zerg-it`). You can also describe the task and let your agent pick a skill.

| Skill | What it does | Example |
| --- | --- | --- |
| [`/rage-translator`](skills/rage-translator/SKILL.md) | Turn a rant into a testable brief | `/rage-translator This camera feels like jelly.` |
| [`/hallucinate`](skills/hallucinate/SKILL.md) | Invent ideas in a sandbox | `/hallucinate Invent two racing rules. Keep the original.` |
| [`/zerg-it`](skills/zerg-it/SKILL.md) | Coordinate parallel agents | `/zerg-it Split scoring and UI, then test both together.` |
| [`/keep-the-best`](skills/keep-the-best/SKILL.md) | Refine a favorite | `/keep-the-best Keep v2. Vary only the controls.` |
| [`/make-me-feel`](skills/make-me-feel/SKILL.md) | Design from player feedback | `/make-me-feel This trail feels lonely. Keep the route.` |
| [`/reference-first`](skills/reference-first/SKILL.md) | Build from real references | `/reference-first Match the proportions in these photos.` |
| [`/more-spells`](skills/more-spells/SKILL.md) | Find unused tools | `/more-spells What else could help debug this scene?` |
| [`/do-the-thing`](skills/do-the-thing/SKILL.md) | Handle technical details | `/do-the-thing Isolate my Git changes. Keep all edits.` |
| [`/spellbook`](skills/spellbook/SKILL.md) | Define project shorthand | `/spellbook Today, “roll call” means show each agent’s work.` |
| [`/live-board`](skills/live-board/SKILL.md) | Inspect active work | `/live-board Who’s working? Show me their output.` |
| [`/overnight-cook`](skills/overnight-cook/SKILL.md) | Run a batch with checkpoints | `/overnight-cook Run until 9 AM Pacific. Save each result.` |
| [`/pause-and-reiterate`](skills/pause-and-reiterate/SKILL.md) | Pause and realign | `/pause-and-reiterate Stop. Where did we drift from the goal?` |
| [`/no-workarounds`](skills/no-workarounds/SKILL.md) | Verify the exact fix | `/no-workarounds Test the pedal with another app in focus.` |
| [`/mega-cook`](skills/mega-cook/SKILL.md) | Polish a specific deliverable | `/mega-cook Make the cars look great up close.` |
| [`/overcooked`](skills/overcooked/SKILL.md) | Drop an unnecessary step | `/overcooked Skip blueprints. Keep the car variants.` |
| [`/act-it-out`](skills/act-it-out/SKILL.md) | Match a recorded movement | `/act-it-out Match the roll in my clip when I press Shift.` |
| [`/smooth-transition`](skills/smooth-transition/SKILL.md) | Hand work to another agent | `/smooth-transition Prepare a handoff with the failing test.` |
| [`/listen-mode`](skills/listen-mode/SKILL.md) | Collect feedback before acting | `/listen-mode I have three edits. Wait until I say go.` |

Using the Claude Code plugin? Look for the namespaced command in the `/` menu, such as `/rage-coding:zerg-it`.

## Five shortcuts for the shared entry point

These are arguments to `rage-coding`. Installing that skill alone is enough. Use `/rage-coding observe` after direct installation in Claude Code or try these Codex examples.

| Example | Result |
| --- | --- |
| `$rage-coding observe How long does the wheel coast after release in my clip?` | Timestamped observations only |
| `$rage-coding yoink Match that coast time. Keep steering unchanged.` | Compare runs under the same conditions and review the best version |
| `$rage-coding enhance The tires look like they float.` | Check a likely cause such as contact shadows and compare frames |
| `$rage-coding sweatshop Show the latest work at each desk.` | Inspect existing tasks and their outputs without starting workers |
| `$rage-coding hypercook Match the coasting and lighting in my clip.` | Tune motion and visuals together until the target is met or improvement stalls |

Adapted from research notes on the [Dec 22 video](https://www.youtube.com/watch?v=8JgklFfu6uU&t=2580s). We haven't independently verified the full transcript or original skill files.

## Try the translator

Use the same commands in English or Mandarin. Example rewrite:

> **You**　`$rage-translator` The camera feels like jelly when I stop. Leave the follow distance alone.
>
> **Agent**　Release movement after walking straight. The camera should settle without bouncing back. Keep the follow distance fixed and compare the same stop before and after the change.

## Quick start

Sign in with [GitHub CLI](https://cli.github.com/manual/gh_skill_install) and run one command in your project.

```sh
gh skill install edamame-labs/rage-coding --all --agent grok --scope project
gh skill install edamame-labs/rage-coding --all --agent claude-code --scope project
gh skill install edamame-labs/rage-coding --all --agent codex --scope project
```

For just one skill, replace `--all` with its name, such as `hallucinate`. Start a new session and try `$hallucinate` in Codex or `/hallucinate` in Claude Code. The full pack also supports `$rage-coding hallucinate` in Codex.

[More clients, plugins and setup](docs/install.md) · [Skill entry point](skills/rage-coding/SKILL.md)

Independent fan project, unaffiliated with xQc. Each skill cites a timestamped stream or transcript excerpt.

## License

The [MIT License](LICENSE) covers the original code, skill instructions and documentation. It excludes quoted material and artwork in `assets/`.
