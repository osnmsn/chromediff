[English](README.md) | [简体中文](docs/zh_README.md)

# ChromeDiff 2.0

Windows 10/11 x64 平台 Chrome/Chromium 原生符号清单工具。

## 项目结构

- `run.py`：项目根目录下唯一的 Python 入口文件。
- `chromediff/`：模块目录，按照网络请求、版本解析、归档文件、PE/PDB 文件处理、清单生成、版本比较、报告生成和流程编排等功能进行划分。
- `dependencies/requirements.txt`：项目依赖列表。
- `README.md`：项目说明文档。
- `cache/`、`state/`、`output/`：运行时自动生成的目录。

## 安装与使用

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

**运行要求：**

- Windows 10/11 x64。
- Python 3.10 或更高版本。
- 网络连接。
- 建议安装 LLVM 工具，尤其是 `llvm-pdbutil`。