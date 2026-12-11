# W2 实验手册 · 自动扫雷

运行一盘可复现扫雷并展示两条规则、知识更新与随机退路。预算 9 小时｜学习 2 小时，编程调试 5.25 小时，整理 1 小时，讨论 0.75 小时。

时间为估计。用约 25 分钟推演局部棋盘和逐轮约束，替代重复阅读原项目的集合推理长例子。小检查放在完整对局前，实践中留约 45 分钟调试。

进入 `labs/w02-minesweeper` 或解压[实验包](../../downloads/w02-minesweeper.zip)后进入同名目录。使用 Python 标准库。修改 `minesweeper.py`，邻居枚举、棋盘模拟和直接推理调度已提供。先按顺序运行下方小检查，最后用 `python -m unittest -v` 和 `python runner.py --seed 101` 验收。未完成时 `W02-Tn` TODO 属预期；若连模块名都找不到，先核对当前目录和 Python 环境。

讲义的 a、b、c 为 `(1,0)`、`(1,1)`、`(1,2)`。以下调用均使用这组坐标。

1. **W02-T1 直接规则**。在 `Sentence` 写 `known_safes`、`known_mines`。先试 `Sentence({a,b}, 0).known_safes()` 得 `{a,b}`，再试 `Sentence({c}, 1).known_mines()` 得 `{c}`。半数有雷的 `({b,c},1)` 两个方法都应返回空集合。若查询改变了原有格子，检查返回的是新集合。运行 `python -m unittest test_lab.W02.test_t1_direct`。
2. **W02-T2 标记传播**。对 `Sentence({b,c}, 1)` 先调用 `mark_safe(b)`，观察 `cells == {c}` 而 `count == 1`。再调用 `mark_mine(c)`，观察 `cells == set()`、`count == 0`。重复标记 c 不应出现 −1。运行 `python -m unittest test_lab.W02.test_t2_updates`。
3. **W02-T3 写入线索**。在 `MinesweeperAI.remaining_sentence(adjacent, count)` 先求未知格集合，再校正计数。若邻居为 `{b,c,(0,1)}`、原计数 1，上排中间格与 b 已知安全、c 仍未知，应返回 `({c},1)`。若 c 已知是雷，则返回 `(set(),0)`。再用提供的 `add_knowledge` 将新句送进调度，运行 `python -m unittest test_lab.W02.test_t3_clues` 检查传播。计数不对时打印原数字以及邻居内的已知雷。
4. **W02-T4 行动**。先实现 `make_safe_move()`。a 已访问，a、b 均已知安全时应选 b。再实现 `make_random_move()`。若其余格都访问过且 c 已标雷，则两者都应返回 `None`；另留一个未访问、非已知雷的格时，随机步只能选它。运行 `python -m unittest test_lab.W02.test_t4_choices`，再跑完整对局，观察输出标记 `known safe` 或 `random fallback`。

四项单测通过、演示能解释所有移动理由即完成必做。不设胜率目标。选做子集推理或替换调度，并添加能区分两种推理方式的用例。

提交代码、一段带 `--seed` 的演示输出、推理过程和周反思。讨论时解释为何推理后仍可能踩雷；现场将句子中一个未知格标成雷，预测更新后的格子和计数，再跑测试。

卡住时先打印翻开坐标、邻居和原始数字。若扣错次数，记住每条句子的数字指句内剩余数量。再用两个互相影响的句子逐轮记录集合变化，将推理 bug 与随机选择分开排查。
