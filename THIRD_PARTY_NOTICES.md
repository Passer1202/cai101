# 第三方代码与数据

- 课程网站标题字体为[霞鹜文楷 Lite v1.530](https://github.com/lxgw/LxgwWenKai-Lite/releases/tag/v1.530) Regular 的网页 WOFF2 子集，按 SIL OFL 1.1 提供。[字体许可](docs/assets/course-hand-OFL.txt)保留原作者声明和网页子集的附加授权。

- W1 运行时获取 [CS50 2023 Tic-Tac-Toe 分发包](https://cdn.cs50.net/ai/2023/x/projects/0/tictactoe.zip)，以原始 `runner.py` 及资产启动，使用本课程实现的同名逻辑模块。参见 [CS50 许可](https://cs50.harvard.edu/ai/license/)。
- W2 按 [CS50 Minesweeper 项目](https://cs50.harvard.edu/ai/projects/1/minesweeper/) 的句子和决策接口编写标准库脚手架，提供直接规则调度和终端演示。课程包不分发 CS50 的 UI。
- W3 运行时获取 [Berkeley CS188 Fall 2024 Search 分发包](https://inst.eecs.berkeley.edu/~cs188/fa24/assets/projects/search.zip)。入口在下载后的 `search.py` 末尾接入学生的 DFS、BFS 和选做 UCS、A*。下载包的教师署名和许可保留，课程仓库不再分发其源码、布局、评测用例或资源。
- W4–5 使用 [GTSRB](https://benchmark.ini.rub.de/) 官方数据，通过 torchvision 0.21.0 下载。依赖和数据按各自的说明使用。课程不再分发原始图像、训练权重或 CS50 Traffic 源码。
- W6 运行时获取 [CS50 2023 Nim 分发包](https://cdn.cs50.net/ai/2023/x/projects/4/nim.zip)，原版玩法和自我对弈由加载器调用，课堂策略替换 NimAI 并提供评估。参见 [CS50 许可](https://cs50.harvard.edu/ai/license/)。
- W7 参考 [Micrograd（MIT）](https://github.com/karpathy/micrograd) 的标量图概念，课程起始代码独立编写。
- W8 从 [Makemore（MIT）](https://github.com/karpathy/makemore) 固定提交 `8f79bd0126eaef5eb82d346c9f85ae20ea1c476a` 获取其 `names.txt`，内容 SHA-256 为 `0a30b5557f192f32ab962680889aac5f6fda0f4cecf40a6d0b5694f58ea8cc4d`。上游 README 标明来自美国 SSA 2018 年常用名字数据。课程包不分发数据副本。
