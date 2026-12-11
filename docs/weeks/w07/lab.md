# W7 实验手册 · Micrograd

提交标量引擎、共享节点的梯度图和有限差分对照。所有耗时均为估计。学习 2 小时 45 分钟，其中视频与暂停 65 分钟，本地精读和读图 35 分钟，手推变式与回顾及预留 65 分钟。环境、编程和调试 5 小时 30 分钟，整理 1 小时，讨论 45 分钟，总计 10 小时。用讲义的一次完整手推替代重复抄算视频中的神经元例子，用分步检查替代反复运行整本 Notebook。视频范围沿用已核对的区间。

按[环境准备](../../setup.md)装 Notebook 依赖。进入 `labs/w07-micrograd` 或[解压后的目录](../../downloads/w07-micrograd.zip)，运行 `python -m jupyter lab micrograd.ipynb`。先打开 Notebook 的「写代码前」活动，它能在核心 TODO 空白时运行。只在 `engine.py` 实现求导规则。`observe.py` 提供画图与有限差分，无需安装 Graphviz。修改 `engine.py` 后重启内核，再执行到刚完成的小节。

## 1 · W07-T1 从前向值到局部梯度

1. 在 `engine.py` 先完成 `Value.__add__` 与 `Value.__mul__` 的前向部分。输入为两个 `Value` 或其中一个普通数字，输出为新 `Value`，记录真实输入对象与前向值。用 `x=Value(3); u=x*x; y=u+x` 检查 `u.data==9`、`y.data==12`。检查 `u.parents[0] is u.parents[1]`，它应为真，因为两个位置都引用 x。
2. 按脚手架的 `wrap` 处理普通数字。试 `x+2` 与 `2+x` 的 `.data` 都是 5，`x*0.5` 与 `0.5*x` 都是 1.5。反向运算的 Python 分派由已有 `__radd__` 和 `__rmul__` 处理。
3. 保存局部回调。单独创建一张新图 `x=Value(3); u=x*x`，手动令 `u.grad=2` 再调用 `u._backward()`。x 应收到 `2×3+2×3=12`，无需整图 `backward()`。再用同样方式检查加法按两个输入位置传回贡献。若 x 得到 6，先查是否覆盖了其中一次累加。若回调提示 `NoneType` 不可调用，检查保存的是函数还是调用结果。

```text
python -m unittest -v test_lab.W07.test_t1_local test_lab.W07.test_t1_mixed_operands
```

## 2 · W07-T2 检查 ReLU 的三个位置

实现 `Value.relu()`，由一个输入节点生成新节点。先只看 `.data`，从 −2、0、2 应得到 0、0、2。再分别构造新图，设每个输出的梯度为 1 并调用其局部回调，三个输入梯度依次是 0、0、1。若 0 的梯度为 1，检查用于判断正区间的比较符号。运行 `python -m unittest -v test_lab.W07.test_t2_relu`。

## 3 · W07-T3 验证共享、顺序和重复反传

实现 `Value.backward()`。输入是调用该方法的输出节点。通过更新可达节点的 `.grad` 交付结果，不需要返回梯度列表。

1. 从输出找出所有可达节点，临时查看顺序表。对 `u=x*x; y=u+x`，前向顺序应为 `x, u, y`，重复出现的 x 只进表一次。
2. 清零可达节点，再把 y 的梯度设为 1。逆序开始时，先看 y 的一次回调是否留下 `u.grad=1` 和 `x.grad=1`。整遍结束，x 应为 7。
3. 改用 `y=u+u+x`，检查 `u.grad=2`、`x.grad=13`，验证 u 在执行局部回调前已收到两份贡献。同一张图连续调用两次 `backward()`，应两次都得到 13。若第二次结果变化，优先查清零是否覆盖了中间节点和叶节点。

```text
python -m unittest -v test_lab.W07.test_t3_shared test_lab.W07.test_t3_mixed_gradient
```

## 4 · W07-T4 用独立差分核对

重启内核，从头执行 Notebook。先看 `x*x+x` 在 x=3 的反传和中心差分是否都接近 7。再看 `max(0, x*x+x)` 在 x=−0.25，ReLU 输入为 −0.1875，离折点足够远，两种方法均应得到 0。记录 `h=1e-5`、两种结果和差值，要求绝对误差小于 `1e-5`。若差别明显，先比对差分里的普通数函数和图中实际计算，再定位局部导数或传播顺序。折点另用 T2 的零梯度约定核对。

## 运行状态和提交

命令报带 `W07-T1` 到 `W07-T3` 编号的 `NotImplementedError` 时，说明运行到了尚未填写的代码。只验证当前小步即可。Jupyter 无法启动、无法导入 `matplotlib` 或找不到 `engine` 时，先检查虚拟环境和工作目录。完成后跑 `python -m unittest -v`，保留 5 项通过输出，并在 Notebook 中记录图与两组差分结果。

提交 `engine.py`、已执行的 Notebook 和反思。45 分钟讨论里，可把 `u` 的使用次数再增加一次，先预测梯度再运行。小型 MLP 仍为选做。
