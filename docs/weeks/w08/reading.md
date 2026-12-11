# W8 学习资料

**必读与基础练习 · 估计 90 分钟。** 读[讲义](lecture.md)第 1–4 节，用三步概率说明什么是生成完整名字，用 `ab`、`aa` 手数六次转移并按固定签值走一次，从真实热图挑一行比较「计数大」与「条件概率大」。完成下方的第 5 节短观察后，接着读第 6–7 节。

**W7→W8 观察 · 20 分钟。** 读[讲义第 5 节](lecture.md#count-vs-logits)并运行演示。在 Notebook 写下关于求梯度、参数更新和上下文的三句观察，再按[实验手册](lab.md)从词表任务开始。观察用掉原先 30 分钟回看与概念回查里的 20 分钟，学习预算仍为 120 分钟。

**按需回看 · 预留约 10 分钟。** Andrej Karpathy 的 [Zero to Hero 第二讲 · Building makemore](https://www.youtube.com/watch?v=PaCmpygFfXo)提供作者的实现视角。挑最需要的一段或片段回看；下表三段连看约 26 分钟，有余力可另计。

| 开始 | 看到 | 观看提示 |
| --- | --- | --- |
| [00:12:45](https://www.youtube.com/watch?v=PaCmpygFfXo&t=765s) | 00:24:02 | 对照二维表行列和单个边界符的用法。张量只是视频的存储方式，实验使用 Python 列表。 |
| [00:24:02](https://www.youtube.com/watch?v=PaCmpygFfXo&t=1442s) | 00:36:17 | 找出如何由计数得到抽样分布，以及什么时候停止生成。 |
| [01:00:50](https://www.youtube.com/watch?v=PaCmpygFfXo&t=3650s) | 01:02:57 | 看加一平滑对零计数转移的影响。 |

开头计数与张量提速可按需跳过。后半段神经网络训练的指定入口和边界见[选做任务](lab.md#neural-bigram)。

**完成后选读 · 估计 15 分钟**。[Makemore 官方 README](https://github.com/karpathy/makemore) 的 About 和 Usage 用于了解语料来源，不需运行默认模型。
