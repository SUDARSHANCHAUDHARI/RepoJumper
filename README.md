<h1 align="center">RepoJumper</h1>

<p align="center">Fuzzy-find any repo across your tree and open it in an editor / terminal / Finder</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Fuzzy-find any repo across your tree and open it in an editor / terminal / Finder. Caches the repo list for instant search (refresh with --refresh). Stdlib only.

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="RepoJumper screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/RepoJumper.git
cd RepoJumper
```

## Usage

```bash
python3 repo_jumper.py [query]            # list matching repos
python3 repo_jumper.py --open [query]     # open the top match (editor)
python3 repo_jumper.py --open query --editor code|cursor|finder|terminal
python3 repo_jumper.py --refresh          # rebuild the repo cache
python3 repo_jumper.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**RepoJumper** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
