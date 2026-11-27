#!/usr/bin/env python3
"""Offline structural checks for the portable suno-song-workshop skill."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "SKILL.md",
    "README.md",
    "references/lyric-craft.md",
    "references/suno-workflow.md",
    "references/sharing-rights.md",
    "templates/creation-brief.md",
    "templates/generation-log.md",
]


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def check_skill(root):
    for relative in REQUIRED:
        check((root / relative).is_file(), f"missing: {relative}")
        check((root / relative).stat().st_size > 80, f"empty or too short: {relative}")

    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    check(
        skill.startswith("---\nname: suno-song-workshop\ndescription:"),
        "frontmatter must contain the expected name and description",
    )
    check(skill.count("---") >= 2, "frontmatter is not closed")

    for relative in ["SKILL.md", "README.md"]:
        text = (root / relative).read_text(encoding="utf-8")
        for link in re.findall(r"`((?:references|templates)/[^`]+\.md)`", text):
            check((root / link).is_file(), f"broken reference in {relative}: {link}")

    public_files = [root / relative for relative in REQUIRED]
    forbidden = {
        "private song share URL": re.compile(r"suno\.com/s/[A-Za-z0-9]"),
        "local user path": re.compile(r"/Users/"),
        "previous song title": re.compile("下班以后"),
        "previous account handle": re.compile(r"wanggaoxing(?!nb-cyber)", re.IGNORECASE),
    }
    for file in public_files:
        text = file.read_text(encoding="utf-8")
        for label, pattern in forbidden.items():
            check(not pattern.search(text), f"{label} in {file.name}")

    for text, expected in [
        ("我完全没用过，想做个生日歌", "主题"),
        ("我想做没有人声的阅读背景音乐", "纯音乐"),
        ("我的中文说唱听不清", "听不清"),
    ]:
        check(expected in skill, f"missing beginner route: {text}")

    print(f"skill structure passed · {len(REQUIRED)} public files · beginner routes checked")


if __name__ == "__main__":
    check_skill(ROOT)
