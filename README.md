# RepoJumper

Fuzzy-find any repo across your tree and open it in an editor / terminal / Finder.
Caches the repo list for instant search. Stdlib only.

```bash
python3 repo_jumper.py [query]              # list matching repos
python3 repo_jumper.py --open [query]       # open top match (default: cursor)
python3 repo_jumper.py --open query --editor code|cursor|finder|terminal
python3 repo_jumper.py --refresh            # rebuild the cache
```
Cache: ~/Library/Application Support/RepoJumper/repos.txt
