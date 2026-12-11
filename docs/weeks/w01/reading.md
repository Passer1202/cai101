# W1 学习资料

先做一次 [W1 基础自检](../../setup.md#w1-self-check)，单列约 25 分钟，已计入本周 10 小时。

**主线阅读 · 预计 75–90 分钟。** 读[本周讲义](lecture.md)，运行求和栈与浅拷贝示例，用纸手推三空格博弈树。上述阅读与[实验手册](lab.md)的棋盘热身共用 2 小时。能解释「先算孩子，再回到父节点」后，就开始分阶段实现和自测。

## 辅助阅读

按遇到的问题查阅对应段落，可以替换 2 小时内的重复阅读或回顾。

- **约 10–15 分钟**。[CS50 AI · Search](https://cs50.harvard.edu/ai/notes/0/#adversarial-search) 的 Adversarial Search 与 Minimax。用课程讲义里的三空格盘面对照状态、动作与终局效用（utility）。其它搜索策略留给 W3。
- **查接口时阅读**。[CS50 Tic-Tac-Toe](https://cs50.harvard.edu/ai/projects/0/tictactoe/) 的 Understanding。查看官方 `runner.py` 绘图和你的 `tictactoe.py` 规则之间的关系。提交按本站实验手册执行。

## 拓展

- [CS50 AI · Alpha-Beta Pruning](https://cs50.harvard.edu/ai/notes/0/#alpha-beta-pruning)。完成原始搜索后再考虑为何某些分支不影响决策。
- 观察大型棋类有限深度搜索为什么需要估计尚未终局的局面。尝试指出这一估计与本周终局分数的区别。
