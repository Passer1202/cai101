# W5 学习资料

**必读。** 依次完成[讲义](lecture.md)中的泛化、曲线、超参数和控制变量一线内容。接着读[实验手册中的实测报告](lab.md#worked-report)。自己写下比较规则和一个可由三组训练记录回答的问题，再动手运行。预计读课、例题与准备约 65 分钟。

## 按需查阅

| 想解决的问题 | 可查资料 |
|---|---|
| 为什么训练成绩高也可能泛化较差？ | [CS50 AI · Neural Networks](https://cs50.harvard.edu/ai/notes/5/) 的 Overfitting 段，区分现象和减少过拟合的干预方式。 |
| 如何用图理解欠拟合、过拟合和泛化？ | [Google ML Crash Course · Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting) 的训练结果与未见数据例子。读完解释“差距小”和“准确率高”为什么是两件事。 |
| 学习率如何进入更新？ | [PyTorch · Optimizing Model Parameters](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html) 的 Hyperparameters 段。 |
| 旋转幅度和补像素如何设置？ | [torchvision · RandomRotation](https://docs.pytorch.org/vision/stable/generated/torchvision.transforms.RandomRotation.html) 的 degrees、fill。 |

## 拓展

多种子或增加独立改动有助于进一步区分一次性差异与稳定效果。先说明重复多少次、比较哪个指标、还会固定哪些设置，再追加实验。必做沿用三组运行，选择和自主分析都使用你自己的记录。
