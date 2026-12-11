# W3 实验手册 · 吃豆人搜索

给吃豆人一张地图，让它事先算出走法，再把动作交给游戏重放。你会做两个搜索器，用同一地图比较路线长度与扩展数。开始前应能用栈、队列手推讲义的三张便签与六节点图。学时预计 **9 小时**，含读讲义与手推 120 分钟、环境与实践 315 分钟（其中留约 75 分钟调试）、整理 60 分钟、讨论 45 分钟。先跟踪小图，避免在迷宫动画里盲调。

## 先看完成后的运行

![原版 Pacman 图形窗口中，mediumMaze 起点在右上，目标豆子在左下。](pacman-medium-start.png){.teaching-figure}

图 1　隔离教师运行截图。官方 CS188 Fall 2024 `mediumMaze` 的原始界面。[项目来源](https://inst.eecs.berkeley.edu/~cs188/archive/fa24/projects/proj1/)

![同一真实迷宫中，BFS 已扩展的格子带有官方画布的红褐色覆盖。](pacman-medium-expanded.png){.teaching-figure}

图 2　用官方绘图器对教师 BFS 的扩展记录着色，豆子仍在原位，因为这是规划完成、移动开始前的画面。着色范围包含搜索过的岔路，最后返回的路线只走其中一部分。普通图形运行可能另把目标画入访问显示，比较时用文本输出的扩展计数。

<span id="framework-map"></span>

## 准备与框架关系

进入 `labs/w03-search` 或解压[实验包](../../downloads/w03-search.zip)。先运行 `python run_search.py test`。第一次会准备 CS188 Fall 2024 官方分发包。没有网络时从[官方项目页](https://inst.eecs.berkeley.edu/~cs188/archive/fa24/projects/proj1/)保存 `search.zip` 到实验目录再试。若能看到 `W03-T1`、`W03-T2` 的 TODO，环境已经找到你的函数。下载失败、找不到 `util`、Tk 无法启动是另一类问题，应先核对命令和当前目录。公开自测与正式评分都从本课入口启动。

| 文件 | 作用 |
|---|---|
| `run_search.py` | 准备官方缓存，让公开测试和评分器在同一目录与导入环境运行。 |
| `search_tasks.py` | 你负责的两种必做搜索。 |
| `test_lab.py` | 可逐步跟踪的公开小图，含环、起点即目标和无解用例。 |
| `search_optional.py` | Q3/Q4 的选做实现提交在此。 |
| `upstream/` | 官方迷宫、绘图器、`SearchAgent`、`util` 和评分器。缓存由入口生成。 |

游戏主程序启动 `SearchAgent`。它用地图构造 `PositionSearchProblem`，通过官方 `search` 模块调用你的函数。函数用问题对象查询邻居，返回动作列表。代理按列表逐步走，绘图器只显示状态。公开测试和评分器直接交给你的函数同一种接口，可以在没有窗口的环境排查搜索。不要把墙、豆子或界面对象插进你的搜索函数，地图细节由 `problem` 隐藏。

开写前用上面的文件地图说出谁会调用 `search_tasks.py`，再用[三个查询接口表](lecture.md#search-problem-queries)说明 `getStartState()`、`isGoalState(state)` 和 `getSuccessors(state)` 分别接收什么、返回什么。最后实际跑一次讲义的[小图后继查询](lecture.md#first-successor)，能读出状态、动作、单步代价即可。练习计入原有 40 分钟接口预习。上游绘图、游戏循环和完整评分器留到遇到具体问题时再查。

## 任务一 · DFS 沿一条路深入

**背景**。用栈可以立即追踪刚发现的路线。你要同时保留从别处开始的候选，以便当前路线走不通时继续。

**接口与示例**。`depthFirstSearch(problem)` 接收实现 `getStartState()`、`isGoalState(state)`、`getSuccessors(state)` 的对象，返回动作列表。在公开小图里，第一个候选是 `('S', [])`，S 给出的后继依次为 `[('A', 'E', 1), ('B', 'N', 1)]`。按该顺序入栈，下一项应是 `('B', ['N'])`。起点就是终点或确实无路都返回 `[]`。

**实现与观察**。先让第一项带着空路径入栈，打印第一次取出的候选和后继。再处理某个状态已经访问的情形，并验证 S 有回边时程序仍然前进。构造后继时让每条路线有自己的动作列表。目标出栈后把它附带的路径交回代理。可用官方 `util.Stack` 或列表；尽量保持上游给出的后继顺序，方便与 Q1 的轨迹对照。

**自测与排错**。先运行 `python run_search.py test`，优先看 `test_t1_depth`，此时 BFS 可以仍是 TODO。再运行 `python run_search.py q1`，预期 `3/3`。一直运行而不结束先查看第一次重复的出栈状态；路径非法时，打印它由哪个旧路径和动作拼成。第一次不一致就停下记录，别跟完整局一起调。

**思考**。如果在 S 把 A 和 B 的压栈顺序交换，可能改变什么？为什么目标坐标正确还要核对整个动作列表？

## 任务二 · BFS 按步数排队

**背景**。当每一步的代价都相同，先处理离起点一层的候选，才能找到步数最少的路线。

**接口与示例**。`breadthFirstSearch(problem)` 的输入、返回和边界约定与 DFS 相同。公开小图从 S 先加 A 再加 B，下一项应是 `('A', ['E'])`，最终最短路线为 `['N', 'E']`。

**实现与观察**。从起点候选开始，把发现一个新状态与加入队列放在同一处。在讲义图中，B 加入 C 后，A 再看到 C 时队列应该保持原样。给自己留一列日志标记深度，看看是否从 1 步、2 步逐层推进。可以使用 `util.Queue` 或 `collections.deque`。

**自测与排错**。运行 `python run_search.py test`，查 `test_t2_breadth`，再运行 `python run_search.py q2`，预期 `3/3`。若路线合法却偏长，先核实实际调用的是队首取出，再核对访问标记和路径复制。若扩展数偏高，在第一次发现同一状态的两条边上做断点。

**思考**。把某条边的代价从 1 改为 5 后，最少步数仍是最小代价吗？举出讲义里的反例。

## 任务三 · 用三张地图认识指标

运行 `python run_search.py compare --layout mediumMaze`。相同命令可把地图换成 `tinyMaze` 或 `bigMaze`。至少记录 `mediumMaze` 两行输出，并挑第二张图确认你的观察是否仍成立。每次记录 DFS/BFS 的 `Path found with total cost of ...` 和 `Search nodes expanded: ...`。这些图每步代价为 1，cost 就是步数。图形模式可运行 `python run_search.py bfs --layout mediumMaze`，需要 Python 自带 Tk。

| 教师隔离实测 | DFS 步数 / 扩展 | BFS 步数 / 扩展 |
|---|---:|---:|
| `tinyMaze` | 10 / 15 | 8 / 15 |
| `mediumMaze` | 130 / 146 | 68 / 269 |
| `bigMaze` | 210 / 390 | 210 / 620 |

教师逐个重放动作并确认真实框架判为到达终点。你可以发现：`mediumMaze` 上路线改短却扩展更多，`bigMaze` 上步数相等也不表示算法查过同样多的格子。DFS 的具体路线受后继顺序与去重惯例影响。提交时解释实际结果，教师表是示范。

## 选做 · 路径分值与目标方向

- **Q3 UCS**。在 `search_optional.py` 实现 `uniformCostSearch(problem)`，将优先级改为累计路径代价，运行 `python run_search.py q3`。
- **Q4 A\***。在同一文件实现 `aStarSearch(problem, heuristic)`，用 `heuristic(state, problem)` 估计剩余代价，运行 `python run_search.py q4`。官方用例包含需要用更低成本重新加入已扩展状态的情况。图形演示可运行 `python run_search.py astar --layout mediumMaze`。
- 旧版选做若写在缓存文件里，把实现移到 `search_optional.py` 后重新评分。只提交受 Git 管理文件。

## 提交与讨论

私有仓库提交 `search_tasks.py`、对照表、运行命令和周反思。必做为公开自测通过、Q1/Q2 各满分与路径比较。选做另提交 `search_optional.py` 和对应评分。讨论时先说出自己的一个失败用例，再现场改变小图的邻居顺序，预测容器里下一项与最终动作路径的变化。
