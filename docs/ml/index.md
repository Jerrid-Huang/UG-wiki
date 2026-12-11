# 机器学习与深度学习

本区 8 个页面从三种视角建立同一套深度学习的语言：概率视角（分布、推断与似然）、可视化视角（几何直觉与图示）、工程视角（可运行的实现）。

| 页面 | 主要内容 |
| :--- | :--- |
| [概率分布与推断](bishop-probabilistic.md) | 概率分布、指数族、贝叶斯推断、线性回归 |
| [深度神经网络](bishop-deep.md) | 网络结构、反向传播、训练与正则化 |
| [生成模型](bishop-generative.md) | 潜变量、变分自编码器、扩散模型 |
| [神经网络基础与训练](prince-neural.md) | 浅层与深层网络、损失函数、拟合与梯度 |
| [生成模型与扩散](prince-generative.md) | GAN、归一化流、VAE、扩散模型 |
| [线性网络与多层感知机](d2l-linear-mlp.md) | 线性回归、softmax、MLP、反向传播 |
| [卷积神经网络](d2l-cnn.md) | 卷积、池化、经典 CNN、批量归一化 |
| [循环网络与注意力](d2l-rnn-attention.md) | RNN、LSTM/GRU、注意力、Transformer |

## 阅读顺序

工程入门：[线性网络与多层感知机](d2l-linear-mlp.md) → [卷积神经网络](d2l-cnn.md) → [循环网络与注意力](d2l-rnn-attention.md)；理论补强：[概率分布与推断](bishop-probabilistic.md) → [深度神经网络](bishop-deep.md) → [生成模型](bishop-generative.md)；可视化直觉：[神经网络基础与训练](prince-neural.md) → [生成模型与扩散](prince-generative.md)。

数学准备：线性代数见[线性代数](../math/linear-algebra/index.md)，概率与随机过程见[概率与随机过程](../math/probability/index.md)，最优化见[最优化](../opt/index.md)。
