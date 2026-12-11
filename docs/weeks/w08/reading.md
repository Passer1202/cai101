# W8 学习资料

**必读与练习 · 估计 90 分钟。** 先读[讲义](lecture.md)并用三步概率说明什么是生成完整名字。用 `ab`、`aa` 手数六次转移，再按固定签值走一次，最后从真实热图挑一行比较「计数大」与「条件概率大」。完成三类练习后，按[实验手册](lab.md)的词表任务动手。

**按需回看 · 预留约 30 分钟。** Andrej Karpathy 的 [Zero to Hero 第二讲 · Building makemore](https://www.youtube.com/watch?v=PaCmpygFfXo)提供作者的实现视角。下表三段共约 26 分钟，有问题时选段回看。其余时间用于回查局部概念或整理待验证的问题。

| 开始 | 看到 | 观看提示 |
| --- | --- | --- |
| [00:12:45](https://www.youtube.com/watch?v=PaCmpygFfXo&t=765s) | 00:24:02 | 对照二维表行列和单个边界符的用法。张量只是视频的存储方式，实验使用 Python 列表。 |
| [00:24:02](https://www.youtube.com/watch?v=PaCmpygFfXo&t=1442s) | 00:36:17 | 找出如何由计数得到抽样分布，以及什么时候停止生成。 |
| [01:00:50](https://www.youtube.com/watch?v=PaCmpygFfXo&t=3650s) | 01:02:57 | 看加一平滑对零计数转移的影响。 |

开头计数与张量提速可按需跳过。负对数似然和后半段神经网络实现留作拓展，需要时再读。

**完成后选读 · 估计 15 分钟**。[Makemore 官方 README](https://github.com/karpathy/makemore) 的 About 和 Usage 用于了解语料来源，不需运行默认模型。
