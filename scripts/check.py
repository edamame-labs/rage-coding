"""Validate playbook links and optionally test GitHub CLI installations."""

import argparse
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/rage-coding"
TARGETS = """grok claude-code codex github-copilot cursor gemini-cli antigravity
antigravity-cli opencode deepagents amp cline goose droid kimi-cli kiro-cli
qwen-code roo trae warp pi devin""".split()
TIMESTAMP = re.compile(
    r"· (\d+:\d+:\d+)\]\(https://kick.com/xqc/videos/[\w-]+\?t=(\d+)\)"
)


def check_links(sync=False):
    doc = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    links = re.findall(r"\((references/[a-z-]+\.md)\)", doc)
    paths = {SKILL / link for link in links}
    if len(links) != len(paths):
        raise ValueError("Each playbook must be linked exactly once")
    if not paths:
        raise ValueError("No playbooks found")
    names = {p.parent.name for p in SKILL.parent.glob("*/SKILL.md")}
    if names != {path.stem for path in paths} | {SKILL.name}:
        raise ValueError("Standalone skills and router references must match")
    for path in sorted(paths):
        entry = SKILL.parent / path.stem / "SKILL.md"
        body = skill_body(entry)
        if sync:
            path.write_text(body + "\n", encoding="utf-8")
        if path.read_text(encoding="utf-8").strip() != body:
            raise ValueError(f"Stale {path.name}. Run scripts/check.py --sync")
        match = TIMESTAMP.search(body)
        if not match:
            raise ValueError(f"Missing source timestamp in {path.name}")
        stamp, offset = match.groups()
        hours, minutes, seconds = map(int, stamp.split(":"))
        if max(minutes, seconds) >= 60 or hours * 3600 + minutes * 60 + seconds != int(offset):
            raise ValueError(f"Invalid playback offset in {path.name}")
    if paths != set((SKILL / "references").glob("*.md")):
        raise ValueError("Unlinked reference in the router")
    for readme in [*ROOT.glob("README*.md"), *ROOT.glob("docs/*.md")]:
        if readme.name.startswith("README"):
            listed = set(re.findall(r"\]\(skills/([a-z-]+)/SKILL.md\)", readme.read_text(encoding="utf-8")))
            if listed != names:
                raise ValueError(f"Incomplete skill list in {readme.name}")
        for link in re.findall(r"\]\(([^)#]+)\)", readme.read_text(encoding="utf-8")):
            if "://" not in link and not (readme.parent / link).exists():
                raise ValueError(f"Broken link in {readme.name}: {link}")
    print(f"Checked documentation links and {len(paths)} playbook timestamps")


def skill_body(path):
    # gh adds installation metadata and may reformat the frontmatter.
    return path.read_text(encoding="utf-8").split("---\n", 2)[2].strip()


def test_install(agent, selection="--all"):
    with tempfile.TemporaryDirectory() as tmp:
        cwd = Path(tmp)
        subprocess.run(["git", "init", "-q"], cwd=cwd, check=True)
        result = subprocess.run(
            [
                "gh", "skill", "install", str(ROOT), selection,
                "--from-local", "--agent", agent, "--scope", "project",
            ],
            cwd=cwd,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
        )
        if result.returncode:
            raise RuntimeError(f"{agent} installation failed: {result.stderr}")
        expected = {p.parent.name for p in SKILL.parent.glob("*/SKILL.md")}
        if selection != "--all":
            expected = {selection}
        entries = list(cwd.glob("**/SKILL.md"))
        if len(entries) != len(expected) or {p.parent.name for p in entries} != expected:
            raise ValueError(f"{agent} installed the wrong skills for {selection}")
        for entry in entries:
            source = SKILL.parent / entry.parent.name
            if skill_body(entry) != skill_body(source / "SKILL.md"):
                raise ValueError(f"{agent} changed {entry.parent.name}")
            for ref in (source / "references").glob("*.md"):
                if (entry.parent / "references" / ref.name).read_bytes() != ref.read_bytes():
                    raise ValueError(f"{agent} changed {ref.name}")
        print(agent, selection, len(entries), "installed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-test", action="store_true", help="Test local gh installs")
    parser.add_argument("--sync", action="store_true", help="Refresh bundled playbooks")
    args = parser.parse_args()
    check_links(args.sync)
    if args.install_test:
        for target in TARGETS:
            test_install(target)
        for entry in sorted(SKILL.parent.glob("*/SKILL.md")):
            test_install("codex", entry.parent.name)
