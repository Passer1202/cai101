# W4 学习资料

**必读。** 从[讲义](lecture.md)的 RGB 表开始，按顺序走过三个代码示例。再到[实验手册](lab.md)启动 Notebook，核对合成单批、真实数据与 T1 的形状。这条路线可以独立完成本周准备，预计读课、手算和自测约 65 分钟，留余量给环境和动手。

## 遇到问题时查阅

| 想解决的问题 | 可查资料 |
|---|---|
| 一个小核怎样提取局部特征？池化保留了什么？ | [CS50 AI · Neural Networks](https://cs50.harvard.edu/ai/notes/5/) 的 Computer Vision 和 Convolutional Neural Networks 两节。课程原材料用 TensorFlow，本课用 PyTorch。 |
| `forward` 与调用模型实例是什么关系？ | [PyTorch · Build the Neural Network](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html) 的 Define the Class 和 Model Layers。 |
| 训练的清梯度、反传、更新分别做了什么？ | [PyTorch · Optimizing Model Parameters](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html) 的 Optimization Loop。 |
| 怎么把权重装进一个新模型并运行？ | [PyTorch · Save and Load the Model](https://docs.pytorch.org/tutorials/beginner/basics/saveloadrun_tutorial.html) 的 Saving and Loading Model Weights。 |
| 图像是怎样读入的？ | [torchvision · GTSRB](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.GTSRB.html) 的参数定义及[GTSRB 官方说明](https://benchmark.ini.rub.de/gtsrb_dataset.html)。 |

## 拓展

想进一步计算卷积输出大小时，可看 [PyTorch 的 Conv2d 参数和形状公式](https://docs.pytorch.org/docs/stable/generated/torch.nn.Conv2d.html)。能稳定运行小模型后，再尝试解释错误样本来自光照、角度、分辨率，还是模型无法区分相近图案。不需要在 W4 增加复杂模型。
