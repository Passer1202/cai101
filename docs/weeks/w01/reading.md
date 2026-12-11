# W1 学习资料

**主线 · 预计 75–90 分钟。** 先读[本周讲义](lecture.md)，动手运行求和栈与浅拷贝两个示例，最后用纸手推三空格博弈树。进入[实验手册](lab.md)时，先做半小时以内的热身和环境确认。上述时间计入本周 2 小时学习准备，剩余时间用于准备和回顾。在讲义里已经能解释「先算孩子，再回到父节点」时，可以直接开始实验。

## 辅助阅读

- **约 10–15 分钟**。[CS50 AI · Search](https://cs50.harvard.edu/ai/notes/0/#adversarial-search) 的 Adversarial Search 与 Minimax。用课程讲义里的三空格盘面对照状态、动作与终局效用（utility）。其它搜索策略留给 W3。
- **查接口时阅读**。[CS50 Tic-Tac-Toe](https://cs50.harvard.edu/ai/projects/0/tictactoe/) 的 Understanding。查看官方 `runner.py` 绘图和你的 `tictactoe.py` 规则之间的关系。提交按本站实验手册执行。

## 拓展

- [CS50 AI · Alpha-Beta Pruning](https://cs50.harvard.edu/ai/notes/0/#alpha-beta-pruning)。完成原始搜索后再考虑为何某些分支不影响决策。
- 观察大型棋类有限深度搜索为什么需要估计尚未终局的局面。尝试指出这一估计与本周终局分数的区别。
