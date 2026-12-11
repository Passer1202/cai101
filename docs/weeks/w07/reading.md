# W7 学习资料

## 阅读顺序

先读[本课 W7 讲义](lecture.md)并手推图 1（估计 35 分钟），确认两条乘法输入边都通向同一个 x。再按下表观看，在反传段暂停预测下一条边会收到多少梯度。观看后在[实验手册](lab.md)查 TODO 和运行顺序，从 Notebook 的写前观察起步。

## 必看视频

Andrej Karpathy 的 [Zero to Hero 第一讲 · Building micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0)。以下片段共约 60 分钟，留出约 5 分钟暂停手算。链接会跳到起点，到右侧时刻即可暂停。

| 开始 | 看到 | 观看提示 |
| --- | --- | --- |
| [00:08:08](https://www.youtube.com/watch?v=VMj-3S1tku0&t=488s) | 00:14:12 | 改变输入一点点，观察差商如何近似导数。 |
| [00:19:09](https://www.youtube.com/watch?v=VMj-3S1tku0&t=1149s) | 00:32:10 | 看 `Value` 怎样记录运算及其输入，画出一个计算图。 |
| [00:32:10](https://www.youtube.com/watch?v=VMj-3S1tku0&t=1930s) | 00:51:10 | 跟着手算反传，区分局部导数和沿路径传回的梯度。 |
| [01:09:02](https://www.youtube.com/watch?v=VMj-3S1tku0&t=4142s) | 01:27:05 | 观察局部反传回调、逆拓扑访问顺序，以及一个节点被两次使用时为什么要累加梯度。 |
| [01:27:05](https://www.youtube.com/watch?v=VMj-3S1tku0&t=5225s) | 01:31:09 | 看数字怎样包装成 `Value`，以及数字在运算左边时 Python 怎样调用反向运算方法。到指数运算开始处暂停。 |

本实验的非线性函数是 ReLU。视频中 tanh 的推导、指数与幂运算、MLP 和训练过程均可跳过。把视频里的计算图和反传顺序应用到 [W7 实验](lab.md) 的加法、乘法和 ReLU 上。

## 进一步阅读

- **回顾**。用本地三节点例子解释梯度为什么要累加。第一次练习只推这一个图，视频中的神经元推导和后续训练均无需另抄。
- **完成后选读 · 15 分钟**。[Micrograd 官方仓库](https://github.com/karpathy/micrograd) 阅读 README 中的示例，比较标量运算与小网络的联系。
