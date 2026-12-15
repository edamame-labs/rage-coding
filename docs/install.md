# Installation and validation

[← Rage Coding](../README.md) · [简体中文](install.zh-CN.md)

**Choose a scope.** Use `--all` for 18 standalone skills and the router. Replace it with `zerg-it` to install one skill, or `rage-coding` for the self-contained router with all playbooks. Back up any local customizations before upgrading an existing installation.

```sh
gh skill install edamame-labs/rage-coding zerg-it --agent codex --scope project
```

In Codex, use `$zerg-it` with the standalone skill or `$rage-coding zerg-it` with the router. Both work with the full pack.

Choose one method. Run the commands in the project where you want to use the skill. For private repositories, sign in with a GitHub account that has read access.

### Grok Build, Claude Code and Codex

Use [GitHub CLI](https://cli.github.com/manual/gh_skill_install) with `gh skill install` support. Pick one line. Replace `project` with `user` for a personal installation across projects.

```sh
gh skill install edamame-labs/rage-coding --all --agent grok --scope project
gh skill install edamame-labs/rage-coding --all --agent claude-code --scope project
gh skill install edamame-labs/rage-coding --all --agent codex --scope project
```

Open a new session. Try `$rage-coding more-spells` in Codex or `/rage-coding more-spells` for a direct Claude Code installation. For Grok Build and other clients, try this read-only prompt.

> Use Rage Coding's more-spells playbook. What stream timestamp does it cite? Suggest one unused capability that would help this project. Don't run a demo.

The expected timestamp is December 9 at 0:43:24. If the agent cannot find it, check that the installed folder contains both `SKILL.md` and `references/`.

### From a local checkout

Set `PACK` to the absolute path of this repository. Pick either [GitHub CLI](https://cli.github.com/manual/gh_skill_install) or the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
PACK="/absolute/path/to/rage-coding"

# GitHub CLI
gh skill install "$PACK" --all --from-local --agent codex --scope project

# Alternative using Node.js 22.20+
npx skills add "$PACK" --skill '*' -a codex
```

When sharing a project, copy the selected [skill folders](../skills) directly to avoid the machine-specific path that GitHub CLI records for local installations.

### Claude Code plugin

As an alternative to direct skill installation, try `claude --plugin-dir "$PACK"` for one session. For a persistent installation, keep the checkout in place and register the [local marketplace](https://code.claude.com/docs/en/plugin-marketplaces).

```sh
claude plugin marketplace add "$PACK"
claude plugin install rage-coding@rage-coding-local --scope project
```

Restart Claude Code and look for Rage Coding in the skills menu. To uninstall, run `claude plugin uninstall rage-coding@rage-coding-local --scope project`.

### Other clients

Substitute one of these agent IDs in the GitHub CLI commands above. For manual installation, copy the desired folders from `skills/` into the indicated project directory. Clients sharing a directory need only one copy.

| GitHub CLI agent IDs | Project directory |
| --- | --- |
| `grok` | `.grok/skills/` |
| `claude-code` | `.claude/skills/` |
| `codex`, `github-copilot`, `cursor`, `gemini-cli`, `antigravity`, `antigravity-cli` | `.agents/skills/` |
| `opencode`, `deepagents`, `amp`, `cline`, `kimi-cli`, `warp` | `.agents/skills/` |
| `goose` | `.goose/skills/` |
| `droid` | `.factory/skills/` |
| `kiro-cli` | `.kiro/skills/` |
| `qwen-code` | `.qwen/skills/` |
| `roo` | `.roo/skills/` |
| `trae` | `.trae/skills/` |
| `pi` | `.pi/skills/` |
| `devin` | `.devin/skills/` |

### LangSmith and LangGraph

For a Python [Deep Agents](https://docs.langchain.com/oss/python/deepagents/skills) app, copy the `skills/` directory beside the agent module. This example assumes a configured model and a dedicated local skills backend.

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

For an existing backend, place the skill where that backend can read it and add the corresponding path to its skills list. Include the Markdown files in your [deployment](https://docs.langchain.com/langsmith/application-structure). LangSmith tracing can help verify the playbook was read. Loading it requires support in your agent. This example has not been tested on a hosted deployment.

## Validation

Edit standalone skills in `skills/<name>/SKILL.md`. Run `python3 scripts/check.py --sync` to refresh the bundled copies before committing. The router remains usable without its siblings.

Run from the repository root with Python 3. The optional installation check requires Git and GitHub CLI with skill support.

```sh
python3 scripts/check.py
python3 scripts/check.py --install-test
```

The checks cover playbook links, timestamp arithmetic and file integrity across 22 temporary project installations with GitHub CLI 2.100.0. They do not measure model behavior. To compare results, hold the model, starting code and budget constant. Record interventions, independently playable ideas, time to pass the same tests and any regressions. Blind the reviewer to the approach when comparing creative work.

## Sources

Each skill links to a relevant moment in xQc’s December 9, 10, 11 or 13, 2026 Kick streams. Captions may contain transcription or speaker errors. Use the printed timestamp if the player does not seek automatically. The engineering steps are our interpretation of those moments. No productivity gains have been established.

Packaging references include [Anthropic Skills](https://github.com/anthropics/skills) and [Superpowers](https://github.com/obra/superpowers).
