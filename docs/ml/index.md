# 机器学习与深度学习

本区 8 个页面取自三本开放教材：Bishop《Deep Learning: Foundations and Concepts》（2024，概率视角）、Prince《Understanding Deep Learning》（2026，可视化视角）、Zhang 等《动手学深度学习》（中文，工程视角）。

| 页面 | 来源 | 主要内容 |
| :--- | :--- | :--- |
| [概率分布与推断](bishop-probabilistic.md) | Bishop 第 2–4 章 | 概率分布、指数族、贝叶斯推断、线性回归 |
| [深度神经网络](bishop-deep.md) | Bishop 第 5–7 章 | 网络结构、反向传播、训练与正则化 |
| [生成模型（Bishop）](bishop-generative.md) | Bishop 第 8–10 章 | 潜变量、变分自编码器、扩散模型 |
| [神经网络基础与训练](prince-neural.md) | Prince 第 4–9 章 | 浅层与深层网络、损失函数、拟合与梯度 |
| [生成模型与扩散（Prince）](prince-generative.md) | Prince 第 16–20 章 | GAN、归一化流、VAE、扩散模型 |
| [线性网络与多层感知机](d2l-linear-mlp.md) | D2L 第 3–4 章 | 线性回归、softmax、MLP、反向传播 |
| [卷积神经网络](d2l-cnn.md) | D2L 第 6–7 章 | 卷积、池化、经典 CNN、批量归一化 |
| [循环网络与注意力](d2l-rnn-attention.md) | D2L 第 8–10 章 | RNN、LSTM/GRU、注意力、Transformer |

## 阅读顺序

工程入门：[线性网络与多层感知机](d2l-linear-mlp.md) → [卷积神经网络](d2l-cnn.md) → [循环网络与注意力](d2l-rnn-attention.md)；理论补强：[概率分布与推断](bishop-probabilistic.md) → [深度神经网络](bishop-deep.md) → [生成模型（Bishop）](bishop-generative.md)；可视化直觉：[神经网络基础与训练](prince-neural.md) → [生成模型与扩散（Prince）](prince-generative.md)。

数学准备：线性代数见[线性代数](../math/linear-algebra/index.md)，概率与随机过程见[概率与随机过程](../math/probability/index.md)，最优化见[最优化](../opt/index.md)。

## 教材来源

Bishop & Bishop, Deep Learning: Foundations and Concepts（Springer 2024）；Prince, Understanding Deep Learning（MIT Press 2023，作者版）；Zhang, Lipton, Li, Smola, Dive into Deep Learning（中文版，CC BY-SA）。
