# 环境准备

使用 Python 3.12、Git 和任意代码编辑器。可以[克隆课程仓库](#git-basics)，也可以从[课程首页](index.md)下载单周代码包。每次开始先在终端激活课程虚拟环境，再进入实验目录。只下载代码包时，可以在各周解压目录的上一级共用一个虚拟环境。

## W1 基础环境 {#w1-environment}

在仓库根目录或存放解压后实验文件夹的上一级目录执行。第一次创建环境后，下次只需重新激活。W1 基础自检和井字棋单元测试只用 Python 标准库。

Windows PowerShell：

```powershell
git --version
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux：

```bash
git --version
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
```

`python --version` 应显示 `3.12.x`。Windows 已安装 Python Launcher 时，也可用 `py -3.12 -m venv .venv` 明确指定版本。PowerShell 若限制激活脚本，可以从创建环境的目录运行 `(Resolve-Path .\.venv\Scripts\python.exe).Path`。切换目录后，用 `& "完整路径\python.exe"` 代替后续命令里的 `python`。

### 运行图形版本 {#w1-gui}

准备运行 W1 图形版本时，在课程仓库根目录或解压后的 W1 实验目录运行 `python -m pip install -r requirements-base.txt`，该文件固定了 `pygame==2.6.1`。然后在实验目录按[W1 实验手册](weeks/w01/lab.md)启动窗口。W2、W3 的文本验收与 W6 使用标准库。W3 的图形演示需要 Python 的 Tk 支持。

## W1 基础自检 · 约 25 分钟 {#w1-self-check}

这 25 分钟计入第一周。用下面的小脚本练习运行、检查返回值和定位报错，随后确认公开测试能找到课程代码。此时只需要 Python，无须安装 PyTorch 或 pygame。

```python
def long_reading_minutes(entries):
    total = 0
    for minutes in entries:
        if minutes >= 10:
            total += minutes
    return total


print(long_reading_minutes([10, 20, 5]))
```

1. **找到目录并运行文件（约 5 分钟）。** 从课程仓库根目录运行 `cd labs/w01-tictactoe`。如果使用[W1 实验包](downloads/w01-tictactoe.zip)，请进入解压后的 `w01-tictactoe` 文件夹。确认目录里能看到 `test_lab.py` 和 `tictactoe.py`。把上方代码保存为同一目录下的 `w1_self_check.py`，在终端运行 `python w1_self_check.py`。应看到 `30`。若提示找不到文件，检查终端当前目录与编辑器里的文件位置，回看[W1 基础环境](#w1-environment)或[Python 解释器用法](https://docs.python.org/zh-cn/3.12/tutorial/interpreter.html)。
2. **改输入、预测并运行（约 8 分钟）。** 把最后一行的 `5` 改成 `15`。运行前用纸列出哪些条目会计入，再运行，预期输出 `45`。结果不同就逐次记录 `minutes` 和 `total`，回看[Python 的 `for` 与 `if`](https://docs.python.org/zh-cn/3.12/tutorial/controlflow.html)。
3. **解释返回值（约 4 分钟）。** 把最后一行拆成 `answer = long_reading_minutes([10, 20, 15])` 和 `print(answer)` 两行。第二行仍应输出 `45`。向同伴解释 `answer` 保存的量，以及哪一行负责把这个量显示到终端。说不清时，回看[定义函数](https://docs.python.org/zh-cn/3.12/tutorial/controlflow.html#defining-functions)中的 `return`。
4. **根据报错找文件和行（约 4 分钟）。** 暂时把输入里的 `20` 改为字符串 `"20"`，再运行脚本。检查报错最后一行的 `TypeError`，沿 `Traceback` 找到 `w1_self_check.py` 里执行 `if minutes >= 10` 的行号，再把输入改回整数并确认输出恢复为 `45`。找不到时，回看[错误和异常](https://docs.python.org/zh-cn/3.12/tutorial/errors.html#exceptions)。
5. **运行一条公开自测（约 4 分钟）。** 仍在同一目录运行 `python -m unittest -v test_lab.W01.test_t1_state`。起始版会先列出 `test_t1_state`，随后报告 `NotImplementedError`，消息包含 `W01-T1`。这表示测试已调用你的代码，等你在实验中完成 T1。若看到 `ModuleNotFoundError`、无法导入 `test_lab` 或终端找不到 `python`，先回看[W1 基础环境](#w1-environment)，检查目录和解释器。核心代码的自测与实现见[W1 实验手册](weeks/w01/lab.md)。练习脚本留在本地即可，提交时只暂存实验所需文件。

## W4–W5 设备与 AI 环境 {#w4-w5-hardware}

W4、W5 的必做共用同一个 Notebook 和 `small` 数据配置，默认使用 CPU。下载数据和依赖、安装软件、运行训练分别占用时间，实际开销取决于网络与电脑。GPU 可选用于加速。见[W4 实验手册](weeks/w04/lab.md)的准备步骤，以及[W5 实验手册](weeks/w05/lab.md)对正式基线与对照的要求。

Windows/Linux 的 CPU 路径：

```text
python -m pip install -r requirements-notebook.txt
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.6.0 torchvision==0.21.0
python -c "import torch, torchvision; print(torch.__version__, torchvision.__version__)"
```

macOS 可运行 `python -m pip install -r requirements-ai.txt`。默认设备是 CPU。CUDA/MPS 可按 [PyTorch 官方安装说明](https://pytorch.org/get-started/locally/) 配对安装，在 Notebook 显式改 `Config(device=...)`。W7、W8 只依赖 Notebook 依赖，不必为它们安装 PyTorch。

从实验目录运行 `python -m jupyter lab`。选择当前虚拟环境的 Python 内核。如果 Notebook 找不到依赖，在虚拟环境中运行 `python -m ipykernel install --user --name cai101 --display-name "Python (CAI101)"`，选择 **Python (CAI101)** 并重启。可在 Notebook 打印 `sys.executable`，确认与终端 `python` 一致。

## 基本 Git 操作 {#git-basics}

第一次打开终端时，进入准备存放课程文件的目录，再克隆并进入仓库。

```text
git clone https://github.com/Passer1202/cai101.git
cd cai101
git status
```

做完实验后，从仓库根目录准备第一次提交。把 `YOUR_NAME` 和 `YOUR_EMAIL` 换成自己的姓名和邮箱，在 GitHub 创建私有提交仓库，再用它的地址替换 `SUBMISSION_URL`。

```text
git config user.name "YOUR_NAME"
git config user.email "YOUR_EMAIL"
git remote add submission SUBMISSION_URL
git status
git add labs/w01-tictactoe/tictactoe.py
git diff --cached
git commit -m "Complete W1 implementation"
git push submission HEAD
```

提交前确认暂存区只包含打算提交的文件。学生答案、笔记及结果只推送到自己的私有提交仓库。更多提交说明见[学习约定](handbook.md)。
