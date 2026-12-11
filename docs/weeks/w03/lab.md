# W3 实验手册 · 吃豆人搜索

在同一迷宫展示 DFS 和 BFS 的路径及扩展数。预算 9 小时｜学习 2 小时，编程调试 5.25 小时，整理 1 小时，讨论 0.75 小时。

进入 `labs/w03-search` 或[解压下载包](../../downloads/w03-search.zip)。使用 Python 标准库运行：

```text
python run_search.py test
python run_search.py q1
python run_search.py q2
python run_search.py compare --layout mediumMaze
```

首次运行任何子命令都会准备 CS188 Fall 2024 Search 分发包。网络受限时从[官方项目页](https://inst.eecs.berkeley.edu/~cs188/archive/fa24/projects/proj1/)下载 `search.zip`，放在实验目录后重试。公开自测和正式评分由 `run_search.py` 在同一框架内启动。学生函数都通过官方 `search` 模块接入，允许在待实现文件中直接写 `import util` 并使用官方 `util.Stack`、`util.Queue` 或 `util.PriorityQueue`，也可用 Python 标准库容器。

必做编辑 `search_tasks.py`，选做编辑 `search_optional.py`。用 `test_lab.py` 查看小图，用本地 `upstream/util.py` 查容器接口。入口负责接入本目录的实现，`upstream/` 由工具生成且不提交。图形界面可用 `python run_search.py bfs --layout mediumMaze` 打开，需要 Python 自带的 Tk。公开自测、评分和 compare 可在文本模式运行。

1. **W03-T1 Q1**：实现 `depthFirstSearch(problem)`。返回走到目标的一串动作，无路或起点即目标时返回空列表。用 `python run_search.py test` 检查 `test_t1_depth`，再跑 q1。公开用例含环。
2. **W03-T2 Q2**：实现 `breadthFirstSearch(problem)`，每步等价时返回最短动作序列。用同一 test 命令检查 `test_t2_breadth`，再跑 q2。
3. **W03-T3 比较**：运行 compare，将两行 Path found 的 cost（此地图每步代价为 1）及各自 Search nodes expanded 写入同一表，解释取出顺序如何导致差别。

本地实现前会得到带任务编号的 TODO。公开自测通过、Q1 与 Q2 各满分并完成路径对比即达到必做。

## 选做 Q3 与 Q4

- **Q3 一致代价搜索（UCS）**。在 `search_optional.py` 实现 `uniformCostSearch(problem)`，按累计路径代价找解。运行 `python run_search.py q3`。
- **Q4 A\* 搜索**。在同一文件实现 `aStarSearch(problem, heuristic)`，按累计代价加剩余估计找解。估计的参数顺序为 `heuristic(state, problem)`。官方用例包含需要重新扩展状态的情形：已经扩展过的状态若有新的更低代价路径，要重新加入候选。运行 `python run_search.py q4`；图形演示可运行 `python run_search.py astar --layout mediumMaze`，使用框架的曼哈顿距离估计。

根据评分器输出的 `Question qN` 分数判断结果。已有旧版选做代码的同学，把写在 `upstream/search.py` 里的函数体迁到 `search_optional.py`，再运行对应题号。新版入口会在复用已有框架时绑定这个文件里的实现。

## 提交和讨论

在个人私有仓库提交 `search_tasks.py`、同地图的动作长度与扩展数、运行命令和周反思。完成选做的同学另提交 `search_optional.py`，在报告标明完成题号并附评分输出。讨论如何证明 BFS 的层序；现场在小图交换一对后继，预测路径长度是否改变。

卡住先在小图打印 frontier 的状态和路径长度。结果进入环时，画出何时打上 visited 标记。评分顺序不匹配时，核对栈的后进先出与框架返回后继的顺序。
