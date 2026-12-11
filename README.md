# CAI101 · 从代码到智能

面向高中毕业至大学一年级同学的八周计算机与 AI 项目实践。依次完成井字棋、扫雷、吃豆人搜索、交通标志训练与对比、Nim、标量自动求导、人名 Bigram。每周计划 8–10 小时，W1 为 10 小时，八周必做合计 75 小时，含环境准备、调试和每周 45 分钟讨论。

[课程网站](https://passer1202.github.io/cai101/)

## 开始学习

从 [W1 基础自检](https://passer1202.github.io/cai101/setup/#w1-self-check)开始，再进入 [W1 讲义](docs/weeks/w01/lecture.md)和[学习约定](docs/handbook.md)。八周入口以构建后的首页为准，或直接浏览 `docs/weeks/w01` 至 `w08`。学生脚手架在 `labs/`，W5 复用 W4 的代码、Notebook 与基线。每个实验目录附公开自测。

## 本地预览与构建

使用 Python 3.12 的虚拟环境。在仓库根目录运行：

```text
python -m pip install -r requirements-site.txt
python -m mkdocs serve
```

浏览终端提示的地址（默认 [127.0.0.1:8000](http://127.0.0.1:8000/)）。`python -m mkdocs build --strict` 生成 `site/`，`python scripts/check_course.py` 检查内部路径与学生包。网站生成只读取课程 Markdown 和学生版资源。GitHub Pages 选择 **GitHub Actions** 为发布源，由 `.github/workflows/pages.yml` 构建与发布。

[来源](SOURCES.md) · [第三方说明](THIRD_PARTY_NOTICES.md) · [实测记录](VALIDATION.md)
