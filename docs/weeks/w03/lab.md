# W3 实验手册 · 吃豆人搜索

在同一迷宫展示 DFS 和 BFS 的路径及扩展数。预算 9 小时｜学习 2 小时，编程调试 5.25 小时，整理 1 小时，讨论 0.75 小时。

进入 `labs/w03-search` 或[解压下载包](../../downloads/w03-search.zip)。使用 Python 标准库运行：

```text
python -m unittest -v
python run_search.py q1
python run_search.py q2
python run_search.py compare --layout mediumMaze
```

首次运行评分命令会下载 CS188 Fall 2024 Search 分发包。网络受限时从官方项目页下载 `search.zip` 放在实验目录后重试。编辑 `search_tasks.py`，阅读 `test_lab.py` 的小图和上游 `util.py` 的栈、队列接口（也可用 Python 容器）。课程入口在本地上游 `search.py` 末尾接入两项实现，评分器、布局和 SearchAgent 保持原版。图形界面可用 `python run_search.py bfs --layout mediumMaze` 打开，依赖 Python 自带的 Tk；验收命令为文本模式。

1. **W03-T1 Q1**：实现 `depthFirstSearch(problem)`。返回走到目标的一串动作，无路或起点即目标时返回空列表。先跑公开 `test_t1_depth`，再跑 q1。公开用例含环。
2. **W03-T2 Q2**：实现 `breadthFirstSearch(problem)`，每步等价时返回最短动作序列。跑公开 `test_t2_breadth` 和 q2。
3. **W03-T3 比较**：运行 compare，将两行 Path found 的 cost（此地图每步代价为 1）及各自 Search nodes expanded 写入同一表，解释取出顺序如何导致差别。

本地实现前会得到明确 TODO 或上游评分失败。Q1、Q2 各满分且完成对比即达到必做。UCS、A* 是选做，可在下载的上游 `search.py` 单独尝试，并仅运行相应题号。

提交两项实现、同地图的动作长度/扩展数、运行命令和周反思。讨论如何证明 BFS 的层序；现场在小图交换一对后继，预测路径长度是否改变。

卡住先在小图打印 frontier 的状态和路径长度。结果进入环时，画出何时打上 visited 标记。评分顺序不匹配时，核对栈的后进先出与框架返回后继的顺序。
