#!/usr/bin/env python3
"""Check links, frontmatter and sources. Run from anywhere: python3 scripts/check.py"""
import os
import re
import sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOT_NOTES = {"README.md", "INDEX.md", "Home.md", "TODO.md", "CONTRIBUTING.md"}
problems = []
notes = links = 0

for folder, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if not d.startswith(".")]
    for name in files:
        if not name.endswith(".md"):
            continue
        path = os.path.join(folder, name)
        rel = os.path.relpath(path, ROOT)
        text = open(path, encoding="utf-8").read()
        notes += 1
        if rel not in NOT_NOTES:
            if not text.startswith("---\n"):
                problems.append(f"{rel}: no frontmatter")
            if "## Sources" not in text:
                problems.append(f"{rel}: no Sources section")
        prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
        if "[[" in prose:
            problems.append(f"{rel}: [[wikilink]] does not work on GitHub")
        for url in re.findall(r"\]\(((?:[^()\s]|\([^()\s]*\))+)\)", prose):
            if url.startswith(("http:", "https:", "mailto:", "#")):
                continue
            links += 1
            if not os.path.exists(os.path.join(folder, unquote(url.split("#")[0]))):
                problems.append(f"{rel}: broken link {url}")

print(f"{notes} files, {links} internal links, {len(problems)} problems")
print("\n".join(problems[:50]))
sys.exit(1 if problems else 0)
