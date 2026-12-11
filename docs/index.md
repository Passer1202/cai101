<section class="course-opening" id="cai101" markdown="1">

<p class="course-number">CAI101</p>

# 从代码到智能

<p class="course-subtitle">八周计算机与 AI 项目实践</p>

<div class="course-details" markdown="1">

从写出井字棋 AI，到训练交通标志识别模型、生成英文名字。每周完成一个可演示的项目，练习独立编程、调试和对比实验。

适合高中毕业、准备进入大学的同学。能独立运行简单 Python 程序，就可以从基础自检开始。每周计划 8–10 小时，包含环境准备、调试和 45 分钟讨论。必做实验默认使用 CPU。

</div>

<div class="course-entry" markdown="1">

- [开始学习](weeks/w01/lecture.md)
- [W1 基础自检](setup.md#w1-self-check)
- [环境准备](setup.md)
- [学习约定](handbook.md)
<!-- repository -->

</div>

</section>

## 八周课表 {#_2 .hand-heading}

<!-- weeks -->

## 先修、时间与设备 {#before-starting}

- **开课前应会**用变量、条件、循环、函数和列表、字典、集合写简单程序，并能从终端运行一个 Python 文件。先用 [20–30 分钟基础自检](setup.md#w1-self-check) 找出需要回看的内容。
- **课程内按需补齐**[Git 基本提交](setup.md#git-basics)、递归、类和对象的必要用法、框架接口阅读、张量形状、偏导与链式法则。无需提前系统学完面向对象编程、线性代数或多元微积分。能在 Notebook 里运行 PyTorch 示例、查看张量形状会有帮助，W4 会带着你检查这些操作。
- **时间与设备**。八周必做计划 75 小时，含阅读、下载与安装、编程、训练、调试、整理和每周 45 分钟讨论。下载、安装和训练分别预留时间，实际耗时随网络和电脑而变。W4–W5 默认为 CPU 和 `small` 数据配置，GPU 可选。参见[环境与设备](setup.md#w4-w5-hardware)和 [W4 实验手册](weeks/w04/lab.md#w04-compute)。学时会在首轮教学后按实测耗时调整。

## 完成后能做什么 {#outcomes}

- 用小例子演示并解释搜索、集合推理和动作价值学习中的关键步骤。
- 从一次 Notebook 检查开始，调试并复现交通标志模型的训练与验证。
- 复用 W4 的代码与基线做单变量对照，处理实验记录并解释证据的局限。
- 在小计算图上解释反向传播，说明字符生成如何从条件概率中抽样。

必做任务覆盖课程达标要求。选做供有余力的同学拓展，耗时另计，跳过也可达标。时间超出计划时，按[学习约定](handbook.md#workload-help)缩减非核心工作，带着最小复现求助。

## 提交与讨论 {#_3 .hand-heading}

每周在自己的 GitHub 私有仓库提交代码、复现实验的步骤、必要截图或指标，以及 200–400 字反思。讨论时现场运行，解释关键代码并完成一个小修改。

可以请 AI 解释概念和报错、给提示或建议验证方法。核心算法和训练关键步骤由你独立完成，并能解释、修改和验证。见[使用 AI 的约定](handbook.md#ai)。

## 来源与致谢 {#_4 .hand-heading}

本课独立编写，参考 [CS50 AI](https://cs50.harvard.edu/ai/)、[UC Berkeley CS188](https://inst.eecs.berkeley.edu/~cs188/archive/fa24/)、[PyTorch Tutorials](https://docs.pytorch.org/tutorials/) 和 [Andrej Karpathy 的 Zero to Hero](https://karpathy.ai/zero-to-hero.html)。感谢 [JYY 的课程主页](https://jyywiki.cn/GSE/2026/) 提供课程目录组织参考。
