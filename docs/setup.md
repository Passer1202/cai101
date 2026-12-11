# 环境准备

使用 Python 3.12、Git 和任意代码编辑器。推荐先[克隆课程仓库](#clone-course)，后续在同一份目录中学习和提交。也可从[课程首页](index.md)下载单周代码包，首次提交前再[迁移到克隆仓库](#git-zip-migration)。每次实验先激活虚拟环境，再进入实验目录。使用单周包练习时，可以在各周解压目录的上一级共用一个虚拟环境。

## 各周工具 {#course-tools}

| 周次 | 编写代码与运行实验 |
|---|---|
| W1–W3 | 编辑 `.py` 文件，在终端启动自测或演示。 |
| W4–W5 | 在 `model.py` 实现核心步骤，在 `traffic.ipynb` 中观察、训练、记录和分析。 |
| W6 | 编辑 `.py` 文件，在终端训练和评估。 |
| W7–W8 | 在 `.py` 中实现核心功能，在 Notebook 中观察、记录和分析。 |

W1 无需安装 PyTorch 或 Jupyter。进入对应周次再安装所需依赖，Notebook 与 `.py` 的具体分工以[各周实验手册](index.md#_2)为准。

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

## Git 基本操作与私有仓库提交 {#git-basics}

这些步骤沿用 W1 的环境准备和提交时间。每周从同一个克隆仓库向自己的 GitHub 私有仓库提交。

### 准备并克隆课程仓库 {#clone-course}

按 [Git 安装说明](https://git-scm.com/install/)安装 Git，打开一个新终端，运行 `git --version` 确认能看到版本号。按 [GitHub 账号准备指南](https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github)注册或登录个人账号，确认邮箱已经验证。

从准备存放课程文件的上一级目录运行以下命令。成功后进入新建的 `cai101`，`git status` 应能显示当前工作区状态。

```text
git clone https://github.com/Passer1202/cai101.git
cd cai101
git status
```

从克隆开始的同学按 [W1 基础环境](#w1-environment)创建虚拟环境，再在 `cai101/labs/` 对应周目录动手。完成实验后进入[首次配置](#git-first-setup)。

### 从单周 ZIP 迁移 {#git-zip-migration}

如果已经用 ZIP 做过练习，先按[上一步](#clone-course)克隆课程仓库，保留解压目录作备份。在文件管理器中只复制自己修改的实验文件和需要提交的记录，放进 `cai101/labs/wXX-*` 对应周目录。以 W1 为例：

| 从解压目录复制 | 粘贴到克隆仓库 |
|---|---|
| `w01-tictactoe/tictactoe.py` | `cai101/labs/w01-tictactoe/tictactoe.py` |
| `w01-tictactoe/W1-notes.md`（记录文件示例） | `cai101/labs/w01-tictactoe/W1-notes.md` |

若目标文件也有自己的改动，先保留两份，在编辑器中比较并合并后再保存。复制完成后，激活虚拟环境，在克隆仓库根目录 `cai101` 执行以下命令。检查 Git 列出的改动属于自己的实验，并确认自测结果与迁移前一致。若只完成了某个阶段，改跑 [W1 实验手册](weeks/w01/lab.md)中对应阶段的自测。最后一行回到仓库根目录。

```text
git status --short
git --no-pager diff -- labs/w01-tictactoe/tictactoe.py
cd labs/w01-tictactoe
python -m unittest -v
cd ../..
```

接下来和从克隆开始的同学一样，进入[首次配置](#git-first-setup)。Git 提交命令都从克隆仓库根目录执行。

### 首次配置 · 私有仓库、署名与登录 {#git-first-setup}

1. 登录 GitHub，打开[新建仓库](https://github.com/new)。Owner 选自己的个人账号，填仓库名，选择 **Private**。保持空仓库：不添加 README、`.gitignore` 或 License。创建成功后应看到 **Quick setup**，切到 **HTTPS**，复制类似 `https://github.com/你的用户名/你的仓库名.git` 的地址。[GitHub 空仓库说明](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)
2. 在克隆仓库根目录设置本仓库的提交署名。先把 `YOUR_NAME` 和 `YOUR_EMAIL` 换成自己的名字和在 GitHub 验证过的邮箱，也可使用 GitHub 提供的私密提交邮箱。两项只用于标记提交作者，登录授权在下一步办理。末尾两条应显示你刚填写的值。[GitHub 提交邮箱说明](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)

    ```text
    git config --local user.name "YOUR_NAME"
    git config --local user.email "YOUR_EMAIL"
    git config --local --get user.name
    git config --local --get user.email
    ```

3. 安装 [GitHub CLI](https://github.com/cli/cli#installation)。在终端的克隆仓库根目录运行以下命令。按终端提示，用私有仓库的所有者账号在浏览器登录和授权。若询问是否让 Git 使用 GitHub 凭据，选 **Yes**。最后一条应显示已登录，并显示正确的 GitHub 用户名。[浏览器登录](https://cli.github.com/manual/gh_auth_login) · [让 Git 使用该登录凭据](https://cli.github.com/manual/gh_auth_setup-git)

    ```text
    gh auth login --hostname github.com --git-protocol https --web
    gh auth setup-git --hostname github.com
    gh auth status --hostname github.com
    ```

4. 仍在克隆仓库根目录，把 `SUBMISSION_URL` 换成第 1 步复制的真实 HTTPS 地址。添加后检查 `submission` 的推送地址是自己的私有仓库，`origin` 仍指向课程仓库。接着执行[每周提交步骤](#git-weekly-submit)，完成第一次推送。

    ```text
    git remote add submission "SUBMISSION_URL"
    git remote -v
    ```

### 每周提交 · 检查、提交与推送 {#git-weekly-submit}

完成当周自测后，从克隆仓库根目录执行。下面用 W1 的实现文件为例。运行 `git add` 时按实际文件名逐个暂存本周要交的代码和记录。检查暂存文件清单和差异，确认里面只有预期的改动，再提交并推送。

```text
git status --short
git add -- labs/w01-tictactoe/tictactoe.py
git diff --cached --name-only
git --no-pager diff --cached
```

```text
git commit -m "Complete W1 implementation"
git push submission HEAD
```

推送成功后，在浏览器打开自己的私有仓库。在 **Code** 页核对最新提交的消息和所需文件，例如 `labs/w01-tictactoe/tictactoe.py` 与实际提交的周记录。各周提交要求见[学习约定](handbook.md)。

### 首次推送后 · 确认老师能访问 {#git-teacher-access}

在自己私有仓库的网页打开 **Settings → Access → Collaborators → Add people**，搜索老师提供的 GitHub 用户名，核对后发送邀请。请老师接受邀请，再回到 **Collaborators** 确认该账号已列为协作者；如仍显示待接受，老师尚未取得访问权限。[GitHub 协作者邀请说明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository)
