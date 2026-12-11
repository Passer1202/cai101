# W4 学习资料

按顺序学习。时间均为估计，包含在本周学习预算内。

1. **约 35 分钟**。先读[本周讲义](lecture.md)，用 B=2 推出逐层形状，手算一个权重的变化，再运行实验 Notebook 开头的单批观察。该过程替代整段重看 PyTorch 的网络构建和优化入门。
2. **约 20 分钟**。读 [CS50 AI · Convolutional Neural Networks](https://cs50.harvard.edu/ai/notes/5/#convolutional-neural-networks)，找出卷积如何复用参数、池化如何缩小特征图。前面的损失与梯度下降章节按需回顾，下方的 TensorFlow 代码可跳过。
3. **约 25 分钟**。用 [PyTorch · Optimization Loop](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html#optimization-loop) 核对梯度清除和更新顺序，再看 [Saving and Loading Model Weights](https://docs.pytorch.org/tutorials/beginner/basics/saveloadrun_tutorial.html#saving-and-loading-model-weights)，确认参数字典的用途。
4. **约 10 分钟**。用 [torchvision · GTSRB](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.GTSRB.html) 的 `split`、`transform`、`download` 参数核对数据来路。区分官方 train/test 与本课从 train 内另划的验证集。
- **选读 · 10 分钟**。[CS50 Traffic](https://cs50.harvard.edu/ai/projects/5/traffic/) 的 Background，了解改编来源。课程实现使用 PyTorch。

学习预算余下约 45 分钟用于做讲义自查、重算尾批统计，以及打开[实验手册](lab.md)逐项确认要改的函数和预期输出。
