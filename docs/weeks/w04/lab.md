# W4 实验手册 · 交通标志识别

完成小型 CNN，使用 GTSRB 真实样本完成训练、验证、保存与加载，展示每轮两套指标。总计预计 10 小时，含学习 2 小时 15 分钟、环境与编程调试 6 小时、整理 1 小时、讨论 45 分钟。学习时安排约 35 分钟看图、手算和运行合成单批，替代整段重看 PyTorch 的网络构建和优化入门。编程阶段留约 60 分钟排查安装、下载与训练问题。

## 启动与文件地图

按[环境准备](../../setup.md)安装 AI 依赖。进入仓库的 `labs/w04-w05-traffic`（或解压[实验包](../../downloads/w04-w05-traffic.zip)后进入同名目录），在激活的虚拟环境运行：

```text
python -m unittest -v
python -m jupyter lab traffic.ipynb
```

编辑 `model.py` 的四项 TODO，在 `traffic.ipynb` 观察和训练。测试放在 `test_lab.py`，数据准备和运行编排分别由 `data_tools.py` 与 `experiment.py` 负责。改动 Python 模块后重启内核，开发中按下面的顺序运行单元，全部通过后再 Run All。

默认 `small` 是真实数据的固定 CPU 路径，3 轮、批大小 64，每类最多取 48 张训练、16 张验证，共 2,064 张训练与 688 张验证图像。脚手架按同一类别下的文件名前缀分组后再抽取。索引、种子、数据顺序摘要存入 `runs/split-*.json`。训练与验证使用独立变换。教师在 Windows CPU 上实测首次三轮训练与验证约 9 秒，耗时受模型、设备和缓存影响。选做将 `Config(profile="full")` 用于完整训练/验证划分。首次下载预留约 1 GB 磁盘。若自动下载失败，在 [torchvision 0.21.0 GTSRB 数据类](https://github.com/pytorch/vision/blob/v0.21.0/torchvision/datasets/gtsrb.py) 的 `download()` 查对应归档与校验和，将原文件放到 `data/gtsrb/` 后重试。

## 写代码前先观察一批

在 Notebook 先运行「W4 单批参数更新」的合成观察单元，暂停在 GTSRB 数据单元之前。这一段只需 PyTorch，核心 TODO 未完成时也能运行。先根据[讲义图 2](lecture.md)预测一个权重的变化，再核对初始损失约 0.6931、初始梯度 −0.25、权重 0.00 → 0.10。接着运行「W4 观察真实输入」，抄下一批图像、标签的形状、类型和范围。默认第一批为 `[64,3,32,32]` 和 `[64]`，标签为整数，范围落在 0–42。只读数据即可看到这些值。

本周单项测试用 `python -m unittest -v 测试名`。带 `W04-Tn` 的 `NotImplementedError` 表示走到了尚未填写的任务。合成单元报 `ModuleNotFoundError` 时先查 Notebook 内核和 PyTorch 安装，GTSRB 归档或目录报错时查下载位置及权限。

## 按顺序完成任务

1. **W04-T1 · `TrafficCNN.__init__` 和 `forward`**。输入为一批 RGB 张量，返回 `[B,43]` 原始 logits。先接通第一个卷积和池化，把 `torch.zeros(2,3,32,32)` 走到该处，应见 `[2,16,16,16]`。再接第二组，检查 `[2,32,8,8]`，最后展开成 `[2,2048]` 并得到 `[2,43]`。用 `python -m unittest -v test_lab.W04.test_t1_shape`。全连接形状不符时，优先检查前一层以及展平是否保留批维度。
2. **W04-T2 · `train_epoch(model, batches, optimizer, criterion, device)`**。每个批次是 `(images, labels)`，返回 `(mean_loss, accuracy_fraction)`。先对 CPU 上一批 2 张图观察，检查训练模式已启用、损失为标量、反传后至少一个参数有梯度、更新后至少一个权重改变。再循环所有批次，按样本累计损失和正确个数。用 `python -m unittest -v test_lab.W04.test_t2_updates` 检查一次小训练的参数变化。若参数未变，依序检查优化器绑定的参数、清梯度时机、反传和更新是否执行。
3. **W04-T3 · `evaluate(model, batches, criterion, device)`**。与训练使用相同的输入格式，返回相同的两项统计。先验证一批，确认 `model.training` 为假且无梯度记录，再验证 3 张加 2 张的两个批次。这两个批次如果各对 3 张和 0 张，准确率应为 0.6。用 `python -m unittest -v test_lab.W04.test_t3_metrics` 检查评估模式、无梯度和尾批加权。如果得到 0.5，核对是否直接平均两个批次的准确率。
4. **W04-T4 · `save_model(model, path)` 和 `load_model(path, device)`**。先把参数字典（`state_dict`）保存到调用端指定的文件，确认文件出现。再把参数读入一个同结构的新实例并放到指定设备。两份模型都切到评估模式，对同一批 2 张图比较 logits，形状应都为 `[2,43]`，同时数值一致。用 `python -m unittest -v test_lab.W04.test_t4_restore`。若恢复不一致，检查模型结构、权重键名和设备映射。

小检查通过后重启内核，运行 CPU `small` 基线的三个 epoch，记录 Baseline ID 和恢复验证值。错误样本可视化和 `full` 配置保留为选做。官方测试集留到 W5 选定方案后再使用。

## 提交与讨论

四项单测通过、小规模三轮训练完成且能用加载后的模型重现验证指标，即达到必做标准。交 Notebook、模型源码、运行 ID、配置及结果记录和周反思，权重留在本地。为什么验证要用两个不同的开关？现场把批大小改成不能整除样本数的值，说明平均损失如何正确处理尾批，随后用公开小测试验证。

## 卡住时

先打印一批输入的 shape、dtype 和标签范围。形状错误时画出每一层的尺寸，不猜全连接输入长度。损失异常先确认输入是 logits，再检查参数是否发生变化。还卡住时，暂时用一批跑一次前向和更新，先把设备、梯度和权重顺序理顺。
