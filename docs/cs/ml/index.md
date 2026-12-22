# 机器学习

本区 18 个知识点页面，分「机器学习基础」与「深度学习」两层：前者从概率视角建立分布、推断与似然，后者从工程与研究视角展开网络、训练、表示与生成模型。

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| **机器学习基础（6）** | |
| [概率分布与推断](bishop-probabilistic.md) | 概率分布、指数族、贝叶斯推断、线性回归 |
| [密度估计与 EM 算法](density-estimation.md) | 最大似然、核密度、混合模型、EM、模型选择 |
| [潜变量与线性因子模型](latent-variable-models.md) | 因子分析、概率 PCA、ICA、稀疏编码 |
| [近似推断与配分函数](approximate-inference.md) | 正负相、变分推断、ELBO、MAP、配分函数 |
| [蒙特卡罗方法与马尔可夫链采样](monte-carlo.md) | 重要性采样、MCMC、Gibbs、混合与诊断 |
| [结构化概率模型](graphical-models.md) | 条件独立、有向/无向模型、因子图、能量与配分函数 |
| **深度学习（12）** | |
| [线性网络与多层感知机](d2l-linear-mlp.md) | 线性回归、softmax、MLP、反向传播 |
| [卷积神经网络](d2l-cnn.md) | 卷积、池化、经典 CNN、批量归一化 |
| [循环网络与注意力](d2l-rnn-attention.md) | RNN、LSTM/GRU、注意力、Transformer |
| [神经网络基础与训练](prince-neural.md) | 浅层与深层网络、损失函数、拟合与梯度 |
| [深度神经网络](bishop-deep.md) | 网络结构、反向传播、训练与正则化 |
| [深度网络的训练：正则化、优化与归一化](deep-learning-training.md) | L2/dropout/早停、Adam、批归一化 |
| [深度学习的实践方法](deep-practice.md) | 目标与基线、超参数搜索、调试、梯度检查、大规模训练 |
| [自编码器](autoencoders.md) | 欠完备、稀疏、去噪、收缩自编码器、随机编码器 |
| [表示学习](representation-learning.md) | 好表示的性质、逐层预训练、迁移、解耦、流形假设 |
| [生成模型](bishop-generative.md) | 潜变量、变分自编码器、扩散模型 |
| [生成模型与扩散](prince-generative.md) | GAN、归一化流、VAE、扩散模型 |
| [语言模型：从 N 元语法到大模型](language-models.md) | N 元语法与平滑、词元化、前馈/RNN/Transformer 语言模型、解码策略、困惑度 |

## 阅读顺序

- **工程线**：[线性网络与多层感知机](d2l-linear-mlp.md) → [卷积神经网络](d2l-cnn.md) → [循环网络与注意力](d2l-rnn-attention.md) → [神经网络基础与训练](prince-neural.md) → [深度神经网络](bishop-deep.md) → [深度网络的训练：正则化、优化与归一化](deep-learning-training.md) → [深度学习的实践方法](deep-practice.md)。
- **概率线**：[概率分布与推断](bishop-probabilistic.md) → [密度估计与 EM 算法](density-estimation.md) → [潜变量与线性因子模型](latent-variable-models.md) → [近似推断与配分函数](approximate-inference.md) → [蒙特卡罗方法与马尔可夫链采样](monte-carlo.md)。
- **大模型线**：[语言模型：从 N 元语法到大模型](language-models.md) → [循环网络与注意力](d2l-rnn-attention.md) → [生成模型与扩散](prince-generative.md)。
- **生成与研究线**：[结构化概率模型](graphical-models.md) → [表示学习](representation-learning.md) → [自编码器](autoencoders.md) → [生成模型](bishop-generative.md) → [生成模型与扩散](prince-generative.md)。

四条线共享同一套数学：概率见[概率与随机过程](../../math/probability/index.md)，线性代数与 SVD 见[线性代数](../../math/linear-algebra/index.md)，优化见[最优化](../../math/opt/index.md)。

## 学习建议

先读工程线把「模型怎么跑起来」建立起来，再用概率线补上「为什么这样估计是对的」，最后读研究线理解「表示与推断是怎么统一的」。每页的折叠块里都放完整推导，卡住时展开即可。
