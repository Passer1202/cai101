# W7 实验手册 · Micrograd

提交标量引擎、图上共享节点的梯度和有限差分对照。预算 10 小时｜学习 2.75 小时，编程调试 5.5 小时，整理 1 小时，讨论 0.75 小时。

按[环境准备](../../setup.md)装 Notebook 依赖。进入 `labs/w07-micrograd` 或[解压后的目录](../../downloads/w07-micrograd.zip)。在终端跑 `python -m unittest -v`，再用 `python -m jupyter lab micrograd.ipynb` 打开。只在 `engine.py` 实现求导规则。Notebook 调用引擎，`observe.py` 负责图和有限差分，不需装 Graphviz。

1. **W07-T1 加法和乘法**：支持两个 `Value`，也支持 `int` 或 `float` 出现在运算符任意一侧。产出带结果和父节点的新 `Value`，回调将每条边的贡献累加。跑 `python -m unittest -v test_lab.W07.test_t1_local test_lab.W07.test_t1_mixed_operands`，检查前向值和局部梯度。脚手架已提供反向运算入口 `__radd__` 和 `__rmul__`。
2. **W07-T2 ReLU**：负数输出与梯度均为零，正数沿原值传递，零点梯度约定为 0。跑 `python -m unittest test_lab.W07.test_t2_relu`。
3. **W07-T3 整图反传**：收集可达节点，先清零，再给输出梯度 1，按逆拓扑顺序传播。跑 `python -m unittest -v test_lab.W07.test_t3_shared test_lab.W07.test_t3_mixed_gradient`，验证共享子图、重复执行，以及含数字常量的表达式能沿多条路径正确累加梯度。
4. **W07-T4 梯度核对**：重启内核运行 Notebook 全部单元，查看图和对照；再选一个落在 ReLU 负侧且远离折点的输入。记录中心差分步长 `1e-5`，两种梯度之差小于 `1e-5`。

初始 TODO 会在第一个运算或求导处出现。单测全过、图和两组有限差分可解释即完成。小型 MLP 选做。

提交 `engine.py`、已执行的 Notebook 和反思。现场将共享项的使用次数从两次变三次，先预测梯度再运行。卡住先把图画成两条汇入同一点的边；若每条边贡献都对但结果少一半，检查 `+=`；若第二次反传多了一倍，检查清零覆盖所有可达节点。
