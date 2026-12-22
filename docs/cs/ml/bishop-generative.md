# 生成模型

生成模型（generative model）要回答的不是给定 $\boldsymbol{x}$ 预测 $y$，而是数据 $\boldsymbol{x}$ 本身服从什么分布。先由潜变量模型与高斯混合给出边缘似然，再经期望最大化（expectation–maximization，EM）与证据下界（evidence lower bound，ELBO）推进到变分自编码器（variational autoencoder，VAE）与扩散模型（diffusion model）。这些结论最终落在训练目标（重构项减 KL、噪声平方误差）与采样步骤上。

!!! tip "前置与后续"
    前置：多元高斯、贝叶斯公式与最大似然见[概率分布与推断](bishop-probabilistic.md)；编码器—解码器的网络实现见[深度神经网络](bishop-deep.md)；本区索引见[机器学习](index.md)。
    后续：生成家族对照与 GAN、归一化流见[生成模型与扩散](prince-generative.md)；小批量随机梯度训练见[随机优化算法](../../math/opt/sgd.md)；条件期望与马尔可夫链见[概率与随机过程](../../math/probability/index.md)。

## 1. 潜变量模型

观测的分布往往由更简单的潜变量驱动：先采 $\boldsymbol{z}$，再由条件分布生成 $\boldsymbol{x}$。这样可以用简单条件分布的混合表示复杂边缘分布，代价是边缘似然要对 $\boldsymbol{z}$ 积分或求和，通常没有解析解。

!!! abstract "定义 1.1（潜变量模型）"
    记观测为 $\boldsymbol{x}$、潜变量为 $\boldsymbol{z}$、模型参数为 $\boldsymbol{\theta}$；$N$ 个样本的数据集为 $\boldsymbol{X}=\{\boldsymbol{x}_1,\dots,\boldsymbol{x}_N\}$，对应潜变量为 $\boldsymbol{Z}=\{\boldsymbol{z}_1,\dots,\boldsymbol{z}_N\}$。设 $\boldsymbol{z}$ 有先验 $p(\boldsymbol{z})$，观测由条件分布 $p(\boldsymbol{x}\mid\boldsymbol{z})$ 生成，则**边缘似然**与**后验**为

    $$p(\boldsymbol{x})=\int p(\boldsymbol{x}\mid\boldsymbol{z})\,p(\boldsymbol{z})\,\mathrm{d}\boldsymbol{z},\qquad p(\boldsymbol{z}\mid\boldsymbol{x})=\frac{p(\boldsymbol{x}\mid\boldsymbol{z})p(\boldsymbol{z})}{p(\boldsymbol{x})}.$$

    $p(\boldsymbol{x}\mid\boldsymbol{z})$ 称为**解码器**（decoder）或生成网络，$p(\boldsymbol{z}\mid\boldsymbol{x})$ 称为**编码器**（encoder）；$\boldsymbol{z}$ 离散时积分换成求和。

!!! abstract "定义 1.2（高斯混合模型与响应度）"
    设 $z$ 取 $K$ 个独热（one-hot）状态、$p(z_k=1)=\pi_k$，且 $p(\boldsymbol{x}\mid z_k=1)=\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)$，则

    $$p(\boldsymbol{x})=\sum_{k=1}^{K}\pi_k\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k),\qquad \gamma(z_k)=\frac{\pi_k\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)}{\sum_{j=1}^{K}\pi_j\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_j,\boldsymbol{\Sigma}_j)}.$$

    $\gamma(z_k)=p(z_k=1\mid\boldsymbol{x})$ 称为第 $k$ 个分量的**响应度**（responsibility），即该分量解释这个观测的后验概率。

连续潜变量的标准例子是概率主成分分析（probabilistic PCA）：取 $p(\boldsymbol{z})=\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$、$p(\boldsymbol{x}\mid\boldsymbol{z})=\mathcal{N}(\boldsymbol{W}\boldsymbol{z}+\boldsymbol{\mu},\sigma^2\boldsymbol{I})$，其中 $\boldsymbol{W}$ 为载荷矩阵、$\boldsymbol{\mu}$ 为均值、$\sigma^2$ 为噪声方差。此时边缘分布仍是高斯：

$$p(\boldsymbol{x})=\mathcal{N}\big(\boldsymbol{x}\mid\boldsymbol{\mu},\ \boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I}\big).$$

低秩协方差 $\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I}$ 把数据约束在低维子空间附近的高斯薄饼上，是主成分分析（PCA）的概率版本。

## 2. 证据下界与 EM

对潜变量积分或求和后，对数内出现和式，直接最大似然没有闭式解。EM 先取潜变量的后验，再用这个后验构造一个易于最大化的下界；这个下界就是证据下界（ELBO）。下文 $\ln$ 均为自然对数。

!!! abstract "定义 2.1（EM 算法）"
    沿用第 1 节的 $\boldsymbol{X},\boldsymbol{Z},\boldsymbol{\theta}$。EM 从初值 $\boldsymbol{\theta}^{\mathrm{old}}$ 出发交替执行：

    **E 步**：计算后验 $p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{old}})$，并构造

    $$Q(\boldsymbol{\theta},\boldsymbol{\theta}^{\mathrm{old}})=\sum_{\boldsymbol{Z}}p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{old}})\ln p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta});$$

    **M 步**：令 $\boldsymbol{\theta}^{\mathrm{new}}=\arg\max_{\boldsymbol{\theta}}Q(\boldsymbol{\theta},\boldsymbol{\theta}^{\mathrm{old}})$。

!!! abstract "定理 2.1（ELBO 分解）"
    对任意归一化分布 $q(\boldsymbol{Z})$ 与任意 $\boldsymbol{\theta}$，

    $$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=L(q,\boldsymbol{\theta})+\mathrm{KL}\big(q(\boldsymbol{Z})\|p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})\big),$$

    其中

    $$L(q,\boldsymbol{\theta})=\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\ln\frac{p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})}{q(\boldsymbol{Z})},\qquad \mathrm{KL}(q\|p)=-\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\ln\frac{p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})}{q(\boldsymbol{Z})}\ge0.$$

    故 $L(q,\boldsymbol{\theta})\le\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})$，当且仅当 $q$ 等于后验时等号成立。

??? note "证明"
    **要证**：$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=L(q,\boldsymbol{\theta})+\mathrm{KL}\big(q\|p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})\big)$。

    **已知**：乘积规则 $p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})p(\boldsymbol{X}\mid\boldsymbol{\theta})$；$q$ 归一化，即 $\sum_{\boldsymbol{Z}}q=1$。

    **第一步（拆开联合分布）**：把 $\ln p(\boldsymbol{X},\boldsymbol{Z})=\ln p(\boldsymbol{Z}\mid\boldsymbol{X})+\ln p(\boldsymbol{X})$ 代入 $L$（下文省略 $\boldsymbol{\theta}$）得

    $$L=\sum_{\boldsymbol{Z}}q\ln\frac{p(\boldsymbol{Z}\mid\boldsymbol{X})}{q}+\sum_{\boldsymbol{Z}}q\ln p(\boldsymbol{X})=\sum_{\boldsymbol{Z}}q\ln\frac{p(\boldsymbol{Z}\mid\boldsymbol{X})}{q}+\ln p(\boldsymbol{X}).$$

    **第二步（认出 KL）**：$\sum_{\boldsymbol{Z}}q\ln\frac{p(\boldsymbol{Z}\mid\boldsymbol{X})}{q}=-\mathrm{KL}(q\|p)$，故 $L=\ln p(\boldsymbol{X})-\mathrm{KL}(q\|p)$，移项即得分解。

    **结论**：KL 非负给出下界；$q$ 取后验时 KL 为零，下界等于对数似然。$\square$

!!! abstract "定理 2.2（EM 不降低边际似然）"
    设 $q(\boldsymbol{Z})=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{old}})$，$\boldsymbol{\theta}^{\mathrm{new}}$ 为 M 步的解，则

    $$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{new}})\ge\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}}).$$

??? note "证明"
    **要证**：E 步与 M 步各执行一次后，边际对数似然不降。

    **已知**：定理 2.1 的分解；E 步取后验使 KL 为零；由定义 2.1，$Q(\boldsymbol{\theta},\boldsymbol{\theta}^{\mathrm{old}})=\sum_{\boldsymbol{Z}}q\ln p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})$，且

    $$L(q,\boldsymbol{\theta})=Q(\boldsymbol{\theta},\boldsymbol{\theta}^{\mathrm{old}})-\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\ln q(\boldsymbol{Z}),$$

    其中第二项与 $\boldsymbol{\theta}$ 无关。

    **第一步（E 步贴合）**：$q$ 取后验时 $\mathrm{KL}=0$，故 $L(q,\boldsymbol{\theta}^{\mathrm{old}})=\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}})$。

    **第二步（M 步抬高下界）**：$\boldsymbol{\theta}^{\mathrm{new}}$ 最大化 $Q$，故 $L(q,\boldsymbol{\theta}^{\mathrm{new}})\ge L(q,\boldsymbol{\theta}^{\mathrm{old}})$。

    **第三步（KL 非负收尾）**：$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{new}})=L(q,\boldsymbol{\theta}^{\mathrm{new}})+\mathrm{KL}\big(q\|p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{new}})\big)\ge L(q,\boldsymbol{\theta}^{\mathrm{new}})\ge\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}})$。

    **结论**：EM 每一轮都不降低边际似然；它停在驻点，但不保证全局最优（混合模型有对称解与奇异解）。$\square$

实际 E 步对每个观测计算响应度，M 步用响应度加权更新 $\pi_k,\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k$；每轮单调，但初值不同可能收敛到不同局部解。

## 3. 变分自编码器

EM 的 E 步要求精确后验；当解码器是神经网络时后验通常不可算。变分推断（variational inference）把 E 步换成在一个可处理的分布族内最大化 ELBO，并让编码器网络输出该族的参数；这就是变分自编码器（VAE）。

!!! abstract "定义 3.1（变分自编码器）"
    设潜变量维数为 $M$，先验为 $p(\boldsymbol{z})=\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，解码器为

    $$p(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{w})=\mathcal{N}\big(\boldsymbol{x}\mid\boldsymbol{g}(\boldsymbol{z},\boldsymbol{w}),\sigma^2\boldsymbol{I}\big),$$

    编码器为对角高斯

    $$q(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\phi})=\prod_{j=1}^{M}\mathcal{N}\big(z_j\mid\mu_j(\boldsymbol{x},\boldsymbol{\phi}),\ \sigma_j^2(\boldsymbol{x},\boldsymbol{\phi})\big),$$

    其中 $\boldsymbol{g}$ 是解码网络，$\boldsymbol{w},\boldsymbol{\phi}$ 分别是解码器与编码器参数。逐样本 ELBO 为

    $$L_n=\mathbb{E}_{q(\boldsymbol{z}\mid\boldsymbol{x}_n,\boldsymbol{\phi})}\big[\ln p(\boldsymbol{x}_n\mid\boldsymbol{z},\boldsymbol{w})\big]-\mathrm{KL}\big(q(\boldsymbol{z}\mid\boldsymbol{x}_n,\boldsymbol{\phi})\|p(\boldsymbol{z})\big),$$

    训练目标是 $\max_{\boldsymbol{w},\boldsymbol{\phi}}\sum_{n=1}^{N}L_n$。

!!! abstract "定理 3.1（VAE 的 KL 闭式与重参数化）"
    在定义 3.1 下，KL 项有闭式

    $$\mathrm{KL}\big(q(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\phi})\|p(\boldsymbol{z})\big)=\frac12\sum_{j=1}^{M}\big(\mu_j^2+\sigma_j^2-1-\ln\sigma_j^2\big),$$

    其中 $\mu_j,\sigma_j^2$ 是 $\mu_j(\boldsymbol{x},\boldsymbol{\phi}),\sigma_j^2(\boldsymbol{x},\boldsymbol{\phi})$ 的简写。令 $\boldsymbol{z}=\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon}$、$\boldsymbol{\epsilon}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，其中 $\boldsymbol{\mu}=(\mu_1,\dots,\mu_M)$、$\boldsymbol{\sigma}=(\sigma_1,\dots,\sigma_M)$、$\odot$ 为逐元素乘积，则重构项的重参数化估计的梯度可以写成对 $\boldsymbol{\epsilon}$ 的期望，KL 项直接求导，二者都可由反向传播计算。

??? note "推导"
    **目标**：写出 KL 的闭式，并说明重参数化后梯度为何能穿过采样。

    **已知**：定理 2.1 的下界取 $q(\boldsymbol{Z})=q(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\phi})$、$p(\boldsymbol{x},\boldsymbol{z})=p(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{w})p(\boldsymbol{z})$ 即得 $L_n$；对每个分量 $q_j=\mathcal{N}(\mu_j,\sigma_j^2)$、$p_j=\mathcal{N}(0,1)$；$\boldsymbol{\epsilon}$ 的分布与 $\boldsymbol{\phi}$ 无关。

    **第一步（KL 逐分量相加）**：对角协方差使 KL 可分离。对一维情形，

    $$\mathbb{E}_{q_j}\left[\ln\frac{q_j(z_j)}{p_j(z_j)}\right]=\frac12\big(\mu_j^2+\sigma_j^2-1-\ln\sigma_j^2\big),$$

    其中用到 $\mathbb{E}_{q_j}[(z_j-\mu_j)^2]=\sigma_j^2$、$\mathbb{E}_{q_j}[z_j^2]=\sigma_j^2+\mu_j^2$；对 $j$ 求和即得闭式，且它是 $\boldsymbol{\phi}$ 的可微函数。

    **第二步（重参数化采样）**：由 $z_j=\mu_j+\sigma_j\epsilon_j$、$\epsilon_j\sim\mathcal{N}(0,1)$ 可得 $\boldsymbol{z}=\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon}$；取 $S$ 个 $\boldsymbol{\epsilon}$ 样本，重构项估计为

    $$L_n^{\mathrm{rec}}=\frac1S\sum_{s=1}^{S}\ln p\big(\boldsymbol{x}_n\mid\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon}^{(s)},\boldsymbol{w}\big).$$

    **第三步（梯度穿过的原因）**：$\boldsymbol{\epsilon}$ 的分布与 $\boldsymbol{\phi}$ 无关，故

    $$\nabla_{\boldsymbol{\phi}}\mathbb{E}_{\boldsymbol{\epsilon}}\big[f(\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon})\big]=\mathbb{E}_{\boldsymbol{\epsilon}}\big[\nabla_{\boldsymbol{\phi}}f(\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon})\big],$$

    采样本身不再阻断梯度。

    **结论**：VAE 的 ELBO 由重构项减 KL 构成；KL 有闭式，重构项用重参数化后的样本估计，梯度可回传到编码器。$\square$

KL 项把编码分布拉向先验，使先验区域解码出的样本仍像数据；若人为放大 KL 权重，编码器会把所有输入映到先验附近，潜变量不再携带信息，称为**后验崩塌**（posterior collapse）。变分族受限时，ELBO 与真实对数似然的间隙为 $\mathrm{KL}(q\|p_{\text{后验}})$，通常大于零。

## 4. 扩散模型

扩散模型把生成拆成多步：前向按固定方差逐步加噪破坏数据，反向用网络逐步去噪。前向编码器没有可学参数，训练目标最终化为预测总噪声的平方误差；训练完成后从纯噪声出发迭代采样。

!!! abstract "定义 4.1（前向扩散过程）"
    设扩散步数为 $T$，方差表满足 $0<\beta_1<\dots<\beta_T<1$，约定 $\alpha_0=1$。前向链从 $\boldsymbol{z}_0=\boldsymbol{x}$ 出发：

    $$\boldsymbol{z}_t=\sqrt{1-\beta_t}\,\boldsymbol{z}_{t-1}+\sqrt{\beta_t}\,\boldsymbol{\epsilon}_t,\qquad \boldsymbol{\epsilon}_t\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I}),$$

    即 $q(\boldsymbol{z}_t\mid\boldsymbol{z}_{t-1})=\mathcal{N}(\sqrt{1-\beta_t}\boldsymbol{z}_{t-1},\beta_t\boldsymbol{I})$。记 $\alpha_t=\prod_{\tau=1}^{t}(1-\beta_\tau)$，递推得

    $$q(\boldsymbol{z}_t\mid\boldsymbol{x})=\mathcal{N}\big(\sqrt{\alpha_t}\boldsymbol{x},(1-\alpha_t)\boldsymbol{I}\big),\qquad \boldsymbol{z}_t=\sqrt{\alpha_t}\boldsymbol{x}+\sqrt{1-\alpha_t}\,\boldsymbol{\epsilon},$$

    其中 $\boldsymbol{\epsilon}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$ 是与步数无关的总噪声。当 $\alpha_T\to0$ 时 $q(\boldsymbol{z}_T\mid\boldsymbol{x})\to\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$。

反向生成需要 $q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})$。由贝叶斯公式把两个高斯相乘并对 $\boldsymbol{z}_{t-1}$ 配方，得

$$q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})=\mathcal{N}\big(\boldsymbol{z}_{t-1}\mid\boldsymbol{m}_t,\ \sigma_t^2\boldsymbol{I}\big),\qquad \boldsymbol{m}_t=\frac{(1-\alpha_{t-1})\sqrt{1-\beta_t}\,\boldsymbol{z}_t+\sqrt{\alpha_{t-1}}\,\beta_t\,\boldsymbol{x}}{1-\alpha_t},\qquad \sigma_t^2=\frac{\beta_t(1-\alpha_{t-1})}{1-\alpha_t}.$$

生成时不能使用 $\boldsymbol{x}$，故用网络 $\boldsymbol{\mu}(\boldsymbol{z}_t,\boldsymbol{w},t)$ 近似 $\boldsymbol{m}_t$，并取 $p(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{w})=\mathcal{N}(\boldsymbol{\mu}(\boldsymbol{z}_t,\boldsymbol{w},t),\beta_t\boldsymbol{I})$；最终输出由 $p(\boldsymbol{x}\mid\boldsymbol{z}_1)$ 给出。

!!! abstract "定理 4.1（扩散的噪声预测目标）"
    设网络预测总噪声 $\boldsymbol{g}(\boldsymbol{z}_t,\boldsymbol{w},t)$，并取

    $$\boldsymbol{\mu}(\boldsymbol{z}_t,\boldsymbol{w},t)=\frac{1}{\sqrt{1-\beta_t}}\left(\boldsymbol{z}_t-\frac{\beta_t}{\sqrt{1-\alpha_t}}\,\boldsymbol{g}(\boldsymbol{z}_t,\boldsymbol{w},t)\right).$$

    则忽略与 $\boldsymbol{w}$ 无关的常数和各步权重后，扩散 ELBO 等价于最小化

    $$\mathcal{L}(\boldsymbol{w})=\sum_{t=1}^{T}\big\|\boldsymbol{g}\big(\sqrt{\alpha_t}\boldsymbol{x}+\sqrt{1-\alpha_t}\,\boldsymbol{\epsilon},\ \boldsymbol{w},\ t\big)-\boldsymbol{\epsilon}\big\|^2,$$

    其中 $\boldsymbol{\epsilon}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，$t$ 在 $\{1,\dots,T\}$ 中随机抽取；$\boldsymbol{g}$ 预测的是从 $\boldsymbol{x}$ 加噪到 $\boldsymbol{z}_t$ 时加入的总噪声。

??? note "推导"
    **目标**：从扩散 ELBO 推出噪声预测的平方误差目标。

    **已知**：定义 4.1 的前向核与 $q(\boldsymbol{z}_t\mid\boldsymbol{x})$；上一段的 $q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})$（均值 $\boldsymbol{m}_t$、协方差 $\sigma_t^2\boldsymbol{I}$）与 $p(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{w})$（均值 $\boldsymbol{\mu}$、协方差 $\beta_t\boldsymbol{I}$）。

    **第一步（写出 ELBO）**：对固定 $\boldsymbol{x}$，

    $$\ln p(\boldsymbol{x})\ge\mathbb{E}_{q(\boldsymbol{z}_1\mid\boldsymbol{x})}\big[\ln p(\boldsymbol{x}\mid\boldsymbol{z}_1)\big]-\sum_{t=2}^{T}\mathbb{E}_{q(\boldsymbol{z}_t\mid\boldsymbol{x})}\Big[\mathrm{KL}\big(q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})\|p(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{w})\big)\Big].$$

    **第二步（高斯 KL 只剩均值差）**：两高斯协方差分别为 $\sigma_t^2\boldsymbol{I}$ 与 $\beta_t\boldsymbol{I}$，KL 中只含 $\boldsymbol{w}$ 的部分为 $\frac{1}{2\beta_t}\|\boldsymbol{m}_t-\boldsymbol{\mu}\|^2$，其余项与 $\boldsymbol{w}$ 无关。

    **第三步（把均值写成总噪声）**：由 $\boldsymbol{x}=\frac{1}{\sqrt{\alpha_t}}\boldsymbol{z}_t-\frac{\sqrt{1-\alpha_t}}{\sqrt{\alpha_t}}\boldsymbol{\epsilon}$ 得

    $$\boldsymbol{m}_t=\frac{1}{\sqrt{1-\beta_t}}\left(\boldsymbol{z}_t-\frac{\beta_t}{\sqrt{1-\alpha_t}}\boldsymbol{\epsilon}\right),$$

    而 $\boldsymbol{\mu}$ 是同一式把 $\boldsymbol{\epsilon}$ 换成 $\boldsymbol{g}$。两式相减得 $\boldsymbol{m}_t-\boldsymbol{\mu}=-\frac{\beta_t}{\sqrt{(1-\beta_t)(1-\alpha_t)}}(\boldsymbol{\epsilon}-\boldsymbol{g})$，故与 $\boldsymbol{w}$ 有关的 KL 项为 $\frac{\beta_t}{2(1-\beta_t)(1-\alpha_t)}\|\boldsymbol{g}-\boldsymbol{\epsilon}\|^2$。

    **结论**：丢弃正权重并对 $t$ 求和（$t=1$ 的重构项同形），最大化 ELBO 等价于让网络在每一噪声水平预测总噪声；实际实现常令各步等权。$\square$

采样时从 $\boldsymbol{z}_T\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$ 开始，逐步按 $p(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{w})$ 采样，最后得到 $\boldsymbol{x}$。预测噪声与**得分匹配**（score matching）等价：$\boldsymbol{\epsilon}=-\sqrt{1-\alpha_t}\nabla_{\boldsymbol{z}_t}\ln q(\boldsymbol{z}_t\mid\boldsymbol{x})$，反向采样就是沿得分走向高密度区。

## 5. 生成家族对照

生成对抗网络（generative adversarial network，GAN）用判别器估计生成分布与数据分布的可分性，归一化流（normalizing flow）用可逆变换直接给似然；它们与本页的 VAE、扩散模型的比较如下。

| 模型 | 训练目标 | 采样 | 主要限制 |
| :--- | :--- | :--- | :--- |
| VAE | ELBO：重构项减 KL | 从先验采 $\boldsymbol{z}$，解码器一次前向 | 后验受编码器族限制，有变分间隙；KL 过强会后验崩塌 |
| GAN | 极小极大目标，最优判别器下等价于 Jensen–Shannon（JS）散度 | 从噪声经生成器一次前向 | 训练不稳定、模式塌缩（mode collapse），无显式似然 |
| 归一化流 | 精确对数似然（含雅可比（Jacobian）行列式） | 从先验经可逆变换一次前向 | 需可逆且计算雅可比行列式，维度受设计约束 |
| 扩散模型 | 噪声预测平方误差（ELBO 的简化） | 从噪声迭代 $T$ 步去噪 | 采样需 $T$ 次网络前向；精确似然需额外估计 |

VAE 与扩散都优化潜变量 ELBO，区别在扩散把编码器固定成无参数的加噪链；GAN 不优化似然，流给出精确似然但要求可逆。选型时先看是否需要似然估计、能否接受 $T$ 步采样，再看训练稳定性。

## 6. 评价与接口

生成模型的评价分两条线：密度估计在测试集上报告对数似然或 ELBO，样本生成看质量与覆盖；两者不能互相替代。

- **似然**：VAE 报告的是 ELBO 下界而非精确对数似然；归一化流给出精确似然；扩散需用变分界或其他估计，报告时注明估计类型与样本数。
- **样本与覆盖**：低 ELBO 不必然对应差样本，高似然也不保证覆盖全部模式；诊断时同时看重构误差、KL 项与样本覆盖。
- **训练判据与操作**：若训练集 ELBO 持续高于验证集 ELBO 且 KL 很小，先查后验崩塌与 KL 权重；若扩散损失在不同 $t$ 上差异大，检查方差表 $\beta_t$ 与时间步输入方式。
- **接口**：VAE 的编码器给出结构化潜表示，可接表示学习（representation learning）与下游任务；自编码器（autoencoder）是无显式概率目标的对照，扩散可看作固定编码器链上的层次潜变量模型。

## 例题

!!! example "例 2.1（EM 的一次 E 步与 M 步）"
    数据 $\{0,1,2,6\}$，$K=2$，初值 $\pi_1=\pi_2=0.5$、$\mu_1=0$、$\mu_2=4$、$\sigma_1^2=\sigma_2^2=2$。求各点的响应度，并更新两个均值。

??? note "解答"
    **求解**：各点响应度 $\gamma_1(x)$ 与更新后的 $\mu_1^{\mathrm{new}},\mu_2^{\mathrm{new}}$。

    记 $p_k(x)=\mathcal{N}(x\mid\mu_k,2)$，公共因子 $1/\sqrt{4\pi}\approx0.2821$ 在比值中约掉。

    $x=0$：$p_1\propto1$、$p_2\propto e^{-4}\approx0.0183$，故 $\gamma_1\approx0.982$；$x=1$：$p_1\propto e^{-1/4}=0.7788$、$p_2\propto e^{-9/4}=0.1054$，故 $\gamma_1\approx0.881$；$x=2$：两个分量等距，$\gamma_1=0.5$；$x=6$：$\gamma_1\approx0$。

    于是 $N_1=0.982+0.881+0.5=2.363$、$N_2=0.018+0.119+0.5+1=1.637$，按定义 1.2 的响应度加权，

    $$\mu_1^{\mathrm{new}}=\frac{0\cdot0.982+1\cdot0.881+2\cdot0.5}{2.363}\approx0.796,\qquad \mu_2^{\mathrm{new}}=\frac{2\cdot0.5+6\cdot1}{1.637}\approx4.276.$$

    两个均值分别被各自负责的点拉向数据密集处；方差与混合权重在 M 步用同样的响应度加权更新。$\square$

!!! example "例 3.1（VAE 的 KL 与 ELBO）"
    一维潜变量上，编码器输出 $\mu=1$、$\sigma^2=2$，先验为标准正态；解码器的重构项蒙特卡罗（Monte Carlo）估计为 $-0.8$。求 KL 与 ELBO。

??? note "解答"
    **求解**：$\mathrm{KL}(q\|p)$ 与 $L_n$。

    由定理 3.1 的一维形式，

    $$\mathrm{KL}=\frac12\big(1^2+2-1-\ln2\big)=\frac12(2-0.6931)\approx0.6534.$$

    故 $L_n=\text{重构}-\mathrm{KL}\approx-0.8-0.6534=-1.4534$。KL 不为零说明编码分布尚未贴紧先验；训练会同时压低 KL、抬高重构项。$\square$

## 习题

1. 证明 ELBO 分解 $\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=L(q,\boldsymbol{\theta})+\mathrm{KL}\big(q\|p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})\big)$，并说明：固定 $\boldsymbol{\theta}$ 时，最大化 $L$ 关于 $q$ 的最优解是什么？为什么 VAE 中该最优解取不到？
2. 取标量情形 $\beta_1=0.1$、$\beta_2=0.2$、$x=1$、总噪声 $\epsilon=0.5$。求 $\alpha_2$、$z_2$ 与 $q(z_2\mid x)$；若网络预测 $g=0.3$，求这一步的噪声损失，并说明 $g$ 预测的是总噪声还是第 $2$ 步的增量噪声。

??? note "习题答案"
    **1.** 由 $p(\boldsymbol{X},\boldsymbol{Z})=p(\boldsymbol{Z}\mid\boldsymbol{X})p(\boldsymbol{X})$ 代入 $L$ 得 $L=\ln p(\boldsymbol{X})-\mathrm{KL}(q\|p(\boldsymbol{Z}\mid\boldsymbol{X}))$（其中 $\boldsymbol{\theta}$ 从略），移项即证。固定 $\boldsymbol{\theta}$ 时 $\ln p(\boldsymbol{X})$ 为常数，故最大化 $L$ 等价于最小化 KL，最优 $q$ 就是后验 $p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})$，此时 KL 为零。VAE 中后验不可解，只能用编码器网络近似，故 KL 一般不为零。

    **2.** $\alpha_1=0.9$、$\alpha_2=0.9\times0.8=0.72$；由定义 4.1，

    $$z_2=\sqrt{0.72}\cdot1+\sqrt{0.28}\cdot0.5\approx0.8485+0.2646=1.1131,$$

    且 $q(z_2\mid x)=\mathcal{N}(0.8485,0.28)$。噪声损失为 $(g-\epsilon)^2=(0.3-0.5)^2=0.04$。$g$ 预测的是从 $x$ 加噪到 $z_2$ 加入的总噪声，不是第 $2$ 步的增量噪声。

## 相关页面

- 本区：[机器学习](index.md)：18 页的四条阅读线与本页在生成研究线的位置。
- 对照：[生成模型与扩散](prince-generative.md)：GAN 与归一化流的并列视角，与第 3、4 节的 VAE/扩散互补。
- 先修/数学：[机器学习与最优化](../../math/opt/intro.md)：变分目标仍是优化问题，这里给出其一般语言。
