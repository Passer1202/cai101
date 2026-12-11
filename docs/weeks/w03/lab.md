# W3 实验手册 · 吃豆人搜索

在同一迷宫展示 DFS 和 BFS 的路径及扩展数。总预算估计 **9 小时**，含 45 分钟讨论。

- **学习 2 小时**。估计 55 分钟手推两张轨迹表，25 分钟读 Berkeley 项目必读段落，40 分钟改后继顺序并核对框架接口。本地手推替代原先例行重读 CS50 搜索讲义。
- **准备、编程与调试 5 小时 15 分钟**。估计 30 分钟准备框架和检查第一步，90 分钟实现 DFS，75 分钟实现 BFS，30 分钟运行同图对照，预留 90 分钟调试。先用小图定位，减少直接在完整迷宫里反复试跑。
- **整理 1 小时，讨论 45 分钟**。整理两种算法的路径和扩展数，准备解释第一个与手推不同的中间状态。

## 启动和文件地图

进入 `labs/w03-search` 或[解压下载包](../../downloads/w03-search.zip)。四条命令统一从实验目录启动：

```text
python run_search.py test
python run_search.py q1
python run_search.py q2
python run_search.py compare --layout mediumMaze
```

首次运行任何子命令都会准备 CS188 Fall 2024 Search 分发包。网络受限时从[官方项目页](https://inst.eecs.berkeley.edu/~cs188/archive/fa24/projects/proj1/)下载 `search.zip`，放在实验目录后重试。公开自测和正式评分由 `run_search.py` 在同一框架内启动。学生函数都通过官方 `search` 模块接入，允许在待实现文件中直接写 `import util` 并使用官方 `util.Stack`、`util.Queue` 或 `util.PriorityQueue`，也可用 Python 标准库容器。

必做编辑 `search_tasks.py`，选做编辑 `search_optional.py`。用 `test_lab.py` 查看小图，用本地 `upstream/util.py` 查容器接口。入口负责接入本目录的实现，`upstream/` 由工具生成且不提交。图形界面可用 `python run_search.py bfs --layout mediumMaze` 打开，需要 Python 自带的 Tk。公开自测、评分和 compare 可在文本模式运行。

第一次先运行 `python run_search.py test`。如果输出带有 `NotImplementedError` 和 `W03-T1`、`W03-T2`，说明框架已经导入并调用了待实现函数。若出现分发包下载错误，按上文准备 `search.zip`。若报模块导入错误，核对工作目录和命令，确保使用 `run_search.py test` 启动。

## 必做检查点

1. **W03-T1 的第一小步**。在 `search_tasks.py` 的 `depthFirstSearch(problem)` 中读出 `problem.getStartState()`，把起点和空动作列表作为一个候选。公开小图的第一次调用应得到 `('S', [])`。临时打印第一次扩展的后继，应按顺序见到 `[('A', 'E', 1), ('B', 'N', 1)]`。公开小图和讲义图用的是不同的边与动作名。逐个压栈后，B 应先弹出。此时测试仍可在剩余 TODO 停住。
2. **W03-T1 完成 DFS**。从栈中取候选并跳过已访问状态。用原先积累的路径与新动作构造新的候选。函数的输入是实现 `getStartState()`、`isGoalState(state)` 和 `getSuccessors(state)` 的问题，输出是到目标的动作列表。起点为目标或无路可走时返回 `[]`。再跑 `python run_search.py test`，先看 `test_t1_depth` 是否通过。若无路的用例循环，查访问标记和跳过条件。通过后运行 `python run_search.py q1`。
3. **W03-T2 完成 BFS**。在 `breadthFirstSearch(problem)` 中沿用相同的输入和输出，改用队列。公开小图从 S 给队列先加 A、再加 B，A 应先出队。把状态入队和标记放在同一处，可避免多个前驱重复加入同一状态。用 `python run_search.py test` 查 `test_t2_breadth`，等代价的公开图应返回 `['N', 'E']`。若动作不够短，先检查队列取出顺序、状态何时标记，以及路径列表有无串到别的候选。通过后运行 `python run_search.py q2`。
4. **W03-T3 比较同一迷宫**。运行 `python run_search.py compare --layout mediumMaze`。每种方法都有一行 `Path found with total cost of ...` 和一行 `Search nodes expanded: ...`。此图每步代价为 1，将 cost 作为路径长度，再各自记下扩展数。用这两个数字解释两种取出顺序的影响。

必做验收包括公开自测通过、Q1 与 Q2 各满分以及完成路径对比。调试时，优先记录分歧的那一步的弹出状态、已有路径、frontier 与 `visited`，验证后删除临时打印。

## 选做 Q3 与 Q4

- **Q3 一致代价搜索（UCS）**。在 `search_optional.py` 实现 `uniformCostSearch(problem)`，按累计路径代价找解。运行 `python run_search.py q3`。
- **Q4 A\* 搜索**。在同一文件实现 `aStarSearch(problem, heuristic)`，按累计代价加剩余估计找解。估计的参数顺序为 `heuristic(state, problem)`。官方用例包含需要重新扩展状态的情形：已经扩展过的状态若有新的更低代价路径，要重新加入候选。运行 `python run_search.py q4`；图形演示可运行 `python run_search.py astar --layout mediumMaze`，使用框架的曼哈顿距离估计。

根据评分器输出的 `Question qN` 分数判断结果。已有旧版选做代码的同学，把写在 `upstream/search.py` 里的函数体迁到 `search_optional.py`，再运行对应题号。新版入口会在复用已有框架时绑定这个文件里的实现。

## 提交和讨论

在个人私有仓库提交 `search_tasks.py`、同地图的动作长度与扩展数、运行命令和周反思。完成选做的同学另提交 `search_optional.py`，在报告标明完成题号并附评分输出。讨论如何证明 BFS 的层序；现场在小图交换一对后继，预测路径长度是否改变。
