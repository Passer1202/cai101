# 环境准备

使用 Python 3.12、Git 和任意代码编辑器。每次开始前从课程目录激活虚拟环境。首次克隆使用老师发送的真实仓库 URL，或者从课程首页下载单周代码包。只下载代码包时，在解压目录之外保留同一个虚拟环境，并安装当周依赖。

## W1 基础环境

Windows PowerShell：

```powershell
git --version
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-base.txt
```

macOS / Linux：

```bash
git --version
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-base.txt
```

PowerShell 若限制激活脚本，可直接把 `python` 换成 `.\.venv\Scripts\python.exe`。单周 ZIP 的 W1 只需在对应虚拟环境安装 `pygame==2.6.1`，W2、W3 的文本验收与 W6 使用标准库。W3 图形演示需要 Python 的 Tk 支持。

## W4–5 AI 环境

Windows/Linux 的 CPU 路径：

```text
python -m pip install -r requirements-notebook.txt
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.6.0 torchvision==0.21.0
python -c "import torch, torchvision; print(torch.__version__, torchvision.__version__)"
```

macOS 可运行 `python -m pip install -r requirements-ai.txt`。默认设备是 CPU。CUDA/MPS 可按 [PyTorch 官方安装说明](https://pytorch.org/get-started/locally/) 配对安装，在 Notebook 显式改 `Config(device=...)`。W7、W8 只依赖 Notebook 依赖，不必为它们安装 PyTorch。

从实验目录运行 `python -m jupyter lab`。选择当前虚拟环境的 Python 内核。如果 Notebook 找不到依赖，在虚拟环境中运行 `python -m ipykernel install --user --name cai101 --display-name "Python (CAI101)"`，选择 **Python (CAI101)** 并重启。可在 Notebook 打印 `sys.executable`，确认与终端 `python` 一致。

## 基本 Git 操作

从课程仓库克隆前，将 `COURSE_URL` 替换成课程仓库真实地址。首次提交填写自己的姓名和邮箱，创建自己的私有提交仓库后，将其地址用作 `SUBMISSION_URL`。

```text
git clone COURSE_URL
cd cai101
git config user.name "YOUR_NAME"
git config user.email "YOUR_EMAIL"
git remote add submission SUBMISSION_URL
git status
git add labs/w01-tictactoe/tictactoe.py
git commit -m "Complete W1 implementation"
git push submission HEAD
```

推送前检查暂存内容；学生答案、笔记及结果只推送到自己的私有提交仓库。更多提交说明见[学习约定](handbook.md)。
