#!/usr/bin/env python3
"""
repo_jumper.py — RepoJumper (SudarshanTechLabs)

Fuzzy-find any repo across your tree and open it in an editor / terminal / Finder.
Caches the repo list for instant search (refresh with --refresh). Stdlib only.

Usage:
  python3 repo_jumper.py [query]            # list matching repos
  python3 repo_jumper.py --open [query]     # open the top match (editor)
  python3 repo_jumper.py --open query --editor code|cursor|finder|terminal
  python3 repo_jumper.py --refresh          # rebuild the repo cache from the current folder
  python3 repo_jumper.py --about
"""
import os
import sys
import argparse
import subprocess
from pathlib import Path

CACHE = Path.home() / "Library" / "Application Support" / "RepoJumper" / "repos.txt"
PRUNE = {"node_modules", "build", ".gradle", "DerivedData", "Pods", ".next", "dist"}
ABOUT = ("\n  RepoJumper v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. MIT License.\n  sunny.sudarshan@gmail.com\n")


def scan():
    repos = []
    for dp, dn, _ in os.walk(Path.cwd()):
        if (Path(dp) / ".git").exists():
            repos.append(dp); dn[:] = []; continue
        dn[:] = [d for d in dn if d not in PRUNE and d != ".worktrees"]
    repos.sort()
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text("\n".join(repos))
    return repos


def load():
    if CACHE.exists():
        cached = [l for l in CACHE.read_text().splitlines() if l.strip()]
        if cached:
            return cached
    return scan()


def score(query: str, path: str, root: str) -> int:
    """Simple subsequence fuzzy score on the repo's basename + rel path."""
    q = query.lower()
    name = os.path.basename(path).lower()
    rel = os.path.relpath(path, root).lower()
    if not q:
        return 1
    if q == name:
        return 100
    if name.startswith(q):
        return 90
    if q in name:
        return 70
    # subsequence in rel path
    it = iter(rel)
    if all(c in it for c in q):
        return 40
    return 0


def common_root(repos: list) -> str:
    """Deepest folder that holds every cached repo."""
    return os.path.commonpath(repos) if repos else ""


def matches(query: str, repos: list):
    root = common_root(repos)
    scored = [(score(query, p, root), p) for p in repos]
    return [p for s, p in sorted(((s, p) for s, p in scored if s > 0), key=lambda x: -x[0])]


def open_repo(path: str, editor: str):
    cmds = {
        "cursor": ["cursor", path], "code": ["code", path],
        "finder": ["open", path], "terminal": ["open", "-a", "Terminal", path],
    }
    from shutil import which
    if editor in ("cursor", "code") and which(editor) is None:
        editor = "finder"
    subprocess.run(cmds.get(editor, ["open", path]), check=False)
    print(f"opened: {path}  ({editor})")


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="RepoJumper — fuzzy find/open repos")
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--open", action="store_true")
    ap.add_argument("--editor", default="cursor", choices=["cursor", "code", "finder", "terminal"])
    ap.add_argument("--refresh", action="store_true")
    a = ap.parse_args()

    repos = scan() if a.refresh else load()
    if a.refresh and not a.query:
        print(f"  cached {len(repos)} repos"); return
    hits = [p for p in matches(a.query, repos) if os.path.isdir(p)]  # drop stale cache entries
    if not hits:
        print(f"  no repos match '{a.query}'"); sys.exit(1)
    if a.open:
        open_repo(hits[0], a.editor)
        return
    root = common_root(repos)
    for p in hits[:20]:
        print("  " + p.removeprefix(root + "/"))
    if len(hits) > 20:
        print(f"  … +{len(hits)-20} more")


if __name__ == "__main__":
    main()
