[English](README.md) | [简体中文](docs/zh_README.md)

# ChromeDiff 2.0

Windows 10/11 x64 Chrome/Chromium native-symbol inventory tool.

## Layout
- `run.py`: only root-level Python entry point.
- `chromediff/`: modules separated by network, release resolution, archives, PE/PDB, inventory, comparison, reporting and orchestration.
- `dependencies/requirements.txt`: dependencies.
- `docs/README.md`: documentation.
- `cache/`, `state/`, `output/`: generated at runtime.

## Setup
```powershell
python -m pip install -r dependencies/requirements.txt
python run.py
python run.py -v stable
python run.py -v beta
python run.py -v dev
python run.py -v canary
python run.py -v all
python run.py -v canary --force
```
Requires Windows 10/11 x64, Python 3.10+, network access and preferably LLVM `llvm-pdbutil`.