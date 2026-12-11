# 生成模型（Bishop）

生成模型要回答的问题不是「给定 $\boldsymbol{x}$ 预测 $y$」，而是「数据 $\boldsymbol{x}$ 本身服从什么分布」。当分布由潜变量驱动时，似然变成对隐变量的积分或求和，直接最大化往往不可行；EM、变分下界与重参数化就是绕开这个积分的三种办法。本页从高斯混合与概率 PCA 出发，经 EM 与 ELBO 到变分自编码器，最后落到扩散模型的前向加噪与反向去噪。

!!! tip "前置与后续"
    前置：多元高斯、贝叶斯公式与最大似然，见[概率分布与推断](bishop-probabilistic.md)；神经网络与反向传播见[深度神经网络](bishop-deep.md)。后续：把生成模型用于具体任务时，采样与优化分别见[随机优化算法](../opt/sgd.md) 与[概率与随机过程](../math/probability/index.md)。

## 1. 潜变量模型

潜变量模型假设观测背后有一个更低维或更离散的隐变量：先采 $z$，再由 $z$ 生成 $\boldsymbol{x}$。这样做的好处是隐空间通常更简单（低维、连续、近似高斯），而复杂的边缘分布 $p(\boldsymbol{x})$ 由简单的条件分布混合出来。代价是似然要对 $z$ 积分，通常没有解析解。

!!! abstract "定义 1.1（潜变量模型）"
    设隐变量 $\boldsymbol{z}$ 有先验 $p(\boldsymbol{z})$，观测 $\boldsymbol{x}$ 由条件分布 $p(\boldsymbol{x}\mid\boldsymbol{z})$ 生成，则**边缘似然**与**后验**为
    
    $$p(\boldsymbol{x})=\int p(\boldsymbol{x}\mid\boldsymbol{z})\,p(\boldsymbol{z})\,\mathrm{d}\boldsymbol{z},\qquad p(\boldsymbol{z}\mid\boldsymbol{x})=\frac{p(\boldsymbol{x}\mid\boldsymbol{z})p(\boldsymbol{z})}{p(\boldsymbol{x})}.$$
    
    $p(\boldsymbol{x}\mid\boldsymbol{z})$ 称为**解码器**或生成网络，$p(\boldsymbol{z}\mid\boldsymbol{x})$ 称为**编码器**；$\boldsymbol{z}$ 离散时积分换成求和。

!!! abstract "定义 1.2（高斯混合与响应度）"
    设 $z$ 取 $K$ 个 one-hot 状态、$p(z_k=1)=\pi_k$，且 $p(\boldsymbol{x}\mid z_k=1)=\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)$，则
    
    $$p(\boldsymbol{x})=\sum_{k=1}^{K}\pi_k\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k),\qquad \gamma(z_k)=\frac{\pi_k\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)}{\sum_j\pi_j\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_j,\boldsymbol{\Sigma}_j)}.$$
    
    $\gamma(z_k)=p(z_k=1\mid\boldsymbol{x})$ 称为第 $k$ 个分量的**响应度**（responsibility），即该分量解释这个观测的后验概率。

连续隐变量的标准例子是**概率 PCA**：取 $p(\boldsymbol{z})=\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$、$p(\boldsymbol{x}\mid\boldsymbol{z})=\mathcal{N}(\boldsymbol{W}\boldsymbol{z}+\boldsymbol{\mu},\sigma^2\boldsymbol{I})$，则边缘分布仍是高斯，

$$p(\boldsymbol{x})=\mathcal{N}\big(\boldsymbol{x}\mid\boldsymbol{\mu},\ \boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I}\big).$$

低秩协方差 $\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I}$ 把数据约束在一个低维子空间附近的高斯「薄饼」上，这正是 PCA 的概率版本。

## 2. 证据下界与 EM

对隐变量求和/积分后，对数里出现和式，最大似然方程不再有闭式解。EM 的做法是：先猜隐变量的后验，再用它构造一个更容易最大化的下界；反复抬高下界，边际似然也随之上升。这个下界就是**证据下界**（evidence lower bound，ELBO）。

!!! abstract "定义 2.1（EM 算法）"
    设观测为 $\boldsymbol{X}$、隐变量为 $\boldsymbol{Z}$、参数为 $\boldsymbol{\theta}$。EM 从初值 $\boldsymbol{\theta}^{\mathrm{old}}$ 出发交替执行：
    
    **E 步**：计算后验 $p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{old}})$，并构造
    
    $$Q(\boldsymbol{\theta},\boldsymbol{\theta}^{\mathrm{old}})=\sum_{\boldsymbol{Z}}p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{old}})\ln p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta});$$
    
    **M 步**：令 $\boldsymbol{\theta}^{\mathrm{new}}=\arg\max_{\boldsymbol{\theta}}Q(\boldsymbol{\theta},\boldsymbol{\theta}^{\mathrm{old}})$。

!!! abstract "定理 2.1（ELBO 分解）"
    对任意分布 $q(\boldsymbol{Z})$，
    
    $$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=L(q,\boldsymbol{\theta})+\mathrm{KL}\big(q(\boldsymbol{Z})\,\|\,p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})\big),$$
    
    其中
    
    $$L(q,\boldsymbol{\theta})=\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\ln\frac{p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})}{q(\boldsymbol{Z})},\qquad \mathrm{KL}(q\|p)=-\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\ln\frac{p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})}{q(\boldsymbol{Z})}\ge0.$$
    
    故 $L(q,\boldsymbol{\theta})\le\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})$，且等号当且仅当 $q$ 等于后验。

??? note "证明"
    **要证**：$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=L(q,\boldsymbol{\theta})+\mathrm{KL}(q\|p)$。
    
    **已知**：乘积规则 $p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})p(\boldsymbol{X}\mid\boldsymbol{\theta})$；$q$ 是归一化分布，$\sum_{\boldsymbol{Z}}q=1$。
    
    **第一步（把联合分布拆开）**：$\ln p(\boldsymbol{X},\boldsymbol{Z})=\ln p(\boldsymbol{Z}\mid\boldsymbol{X})+\ln p(\boldsymbol{X})$，代入 $L$ 得
    
    $$L=\sum_{\boldsymbol{Z}}q\ln\frac{p(\boldsymbol{Z}\mid\boldsymbol{X})}{q}+\sum_{\boldsymbol{Z}}q\ln p(\boldsymbol{X})=\sum_{\boldsymbol{Z}}q\ln\frac{p(\boldsymbol{Z}\mid\boldsymbol{X})}{q}+\ln p(\boldsymbol{X}).$$
    
    **第二步（认出 KL）**：$\sum_{\boldsymbol{Z}}q\ln\frac{p(\boldsymbol{Z}\mid\boldsymbol{X})}{q}=-\mathrm{KL}(q\|p)$，故 $L=\ln p(\boldsymbol{X})-\mathrm{KL}(q\|p)$，移项即得分解。
    
    **结论**：$\mathrm{KL}\ge0$ 给出下界；$q$ 取后验时 KL 为零，下界等于对数似然。$\square$

!!! abstract "定理 2.2（EM 不降低边际似然）"
    设 $q(\boldsymbol{Z})=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{old}})$，$\boldsymbol{\theta}^{\mathrm{new}}$ 为 M 步的解，则
    
    $$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{new}})\ge\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}}).$$

??? note "证明"
    **要证**：每轮 E 步与 M 步之后，边际对数似然不降。
    
    **已知**：定理 2.1 的分解；E 步取后验使 KL 为零；M 步使 $Q$ 最大，而 $L(q,\boldsymbol{\theta})=Q(\boldsymbol{\theta},\boldsymbol{\theta}^{\mathrm{old}})-\sum_{\boldsymbol{Z}}q\ln q$，第二项与 $\boldsymbol{\theta}$ 无关。
    
    **第一步（E 步让下界贴合）**：$q$ 取后验时 $\mathrm{KL}=0$，故 $L(q,\boldsymbol{\theta}^{\mathrm{old}})=\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}})$。
    
    **第二步（M 步抬高下界）**：$\boldsymbol{\theta}^{\mathrm{new}}$ 最大化 $Q$，故 $L(q,\boldsymbol{\theta}^{\mathrm{new}})\ge L(q,\boldsymbol{\theta}^{\mathrm{old}})$。
    
    **第三步（KL 非负收尾）**：$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{new}})=L(q,\boldsymbol{\theta}^{\mathrm{new}})+\mathrm{KL}\big(q\|p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{new}})\big)\ge L(q,\boldsymbol{\theta}^{\mathrm{new}})\ge\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}})$。
    
    **结论**：EM 的每一轮都不降低边际似然；它停在似然的驻点，但不保证全局最优（混合模型有对称性与奇异解）。$\square$

## 3. 变分推断

EM 要求 E 步能精确算出后验；深度生成模型中后验由神经网络定义，积分不可解，这个要求落空。变分推断把 E 步换成「在一个可处理的分布族里找最接近后验的 $q$」，于是最大化 ELBO 同时优化 $q$ 与模型参数。

!!! abstract "定义 3.1（变分推断）"
    取一个由参数 $\boldsymbol{\phi}$ 控制的分布族 $q_{\boldsymbol{\phi}}(\boldsymbol{Z})$（例如各分量独立的高斯），把推断问题定义为
    
    $$\max_{\boldsymbol{\phi}}\ L(q_{\boldsymbol{\phi}},\boldsymbol{\theta})=\max_{\boldsymbol{\phi}}\ \mathbb{E}_{q_{\boldsymbol{\phi}}}\left[\ln\frac{p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})}{q_{\boldsymbol{\phi}}(\boldsymbol{Z})}\right].$$
    
    对固定 $\boldsymbol{\theta}$，最大化 ELBO 等价于最小化 $\mathrm{KL}(q_{\boldsymbol{\phi}}\|p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}))$；两者之差称为**变分间隙**。若 $q$ 不受限制，最优解就是后验；受限时只能近似。

这一步的意义在于把「求后验」变成「优化一个函数」，从而可以借梯度下降。代价是间隙：$q$ 越简单，ELBO 离真实对数似然越远，但下界仍然有效，优化它不会把模型带向更差的方向。

## 4. 变分自编码器

变分自编码器（variational autoencoder，VAE）把变分推断里的 $q$ 交给一个编码器网络：输入 $\boldsymbol{x}$，输出隐高斯的均值与方差；解码器网络则把 $\boldsymbol{z}$ 映回数据空间。两个网络联合训练，目标就是逐样本的 ELBO。

!!! abstract "定义 4.1（变分自编码器）"
    设先验 $p(\boldsymbol{z})=\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，解码器 $p(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{w})=\mathcal{N}\big(\boldsymbol{x}\mid\boldsymbol{g}(\boldsymbol{z},\boldsymbol{w}),\sigma^2\boldsymbol{I}\big)$，编码器
    
    $$q(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\phi})=\prod_{j=1}^{M}\mathcal{N}\big(z_j\mid\mu_j(\boldsymbol{x},\boldsymbol{\phi}),\ \sigma_j^2(\boldsymbol{x},\boldsymbol{\phi})\big).$$
    
    训练目标为 $\max_{\boldsymbol{w},\boldsymbol{\phi}}\sum_{n=1}^{N}L_n$，其中
    
    $$L_n=\mathbb{E}_{q(\boldsymbol{z}\mid\boldsymbol{x}_n,\boldsymbol{\phi})}\big[\ln p(\boldsymbol{x}_n\mid\boldsymbol{z},\boldsymbol{w})\big]-\mathrm{KL}\big(q(\boldsymbol{z}\mid\boldsymbol{x}_n,\boldsymbol{\phi})\,\|\,p(\boldsymbol{z})\big).$$

!!! abstract "定理 4.1（VAE 的 ELBO 与重参数化）"
    在定义 4.1 下，KL 项有闭式
    
    $$\mathrm{KL}\big(q\|p\big)=\frac12\sum_{j=1}^{M}\big(\mu_j^2+\sigma_j^2-1-\ln\sigma_j^2\big),$$
    
    且令 $\boldsymbol{z}=\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon}$、$\boldsymbol{\epsilon}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$ 后，$\nabla_{\boldsymbol{\phi}}L_n$ 可以写成对 $\boldsymbol{\epsilon}$ 的期望，从而用反向传播计算。

??? note "推导"
    **目标**：写出 KL 的闭式，并说明重参数化后梯度为何能穿过采样。
    
    **已知**：两个对角高斯的 KL 逐分量相加；$q_j=\mathcal{N}(\mu_j,\sigma_j^2)$、$p_j=\mathcal{N}(0,1)$，故 $\mathrm{KL}(q_j\|p_j)=\frac12\big(\mu_j^2+\sigma_j^2-1-\ln\sigma_j^2\big)$。
    
    **第一步（KL 求和）**：对角协方差使 KL 可分离，对 $j$ 求和即得上式；它是 $\boldsymbol{\phi}$ 的可微函数，可直接反传。
    
    **第二步（蒙特卡洛估计重构项）**：$\mathbb{E}_q[\ln p(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{w})]\approx\frac1L\sum_{l=1}^{L}\ln p(\boldsymbol{x}\mid\boldsymbol{z}^{(l)},\boldsymbol{w})$，其中 $\boldsymbol{z}^{(l)}=\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon}^{(l)}$。
    
    **第三步（梯度穿过的原因）**：$\boldsymbol{\epsilon}$ 的分布与 $\boldsymbol{\phi}$ 无关，故 $\nabla_{\boldsymbol{\phi}}\mathbb{E}_{\boldsymbol{\epsilon}}[f(\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon})]=\mathbb{E}_{\boldsymbol{\epsilon}}[\nabla_{\boldsymbol{\phi}}f(\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon})]$，采样本身不再阻断梯度。
    
    **结论**：VAE 的 ELBO 由「重构项减 KL」构成；KL 有闭式，重构项用重参数化后的单样本估计，梯度可回传到编码器。$\square$

KL 项起双重作用：它把编码分布拉向先验，使先验区域解码出的样本仍然像数据；若 KL 权重过大，编码器会把所有输入映到先验附近，隐变量不再携带信息，这就是**后验崩塌**（posterior collapse）。

## 5. 扩散模型

扩散模型把生成过程拆成很多步：前向过程按固定方差的噪声逐步破坏数据，反向过程用一个网络逐步去噪。与 VAE 不同，前向编码器没有参数，训练目标可以化为「预测每一步加入的噪声」的平方误差。

!!! abstract "定义 5.1（前向扩散过程）"
    设方差表 $0<\beta_1<\dots<\beta_T<1$，前向链为
    
    $$\boldsymbol{z}_t=\sqrt{1-\beta_t}\,\boldsymbol{z}_{t-1}+\sqrt{\beta_t}\,\boldsymbol{\epsilon}_t,\qquad \boldsymbol{\epsilon}_t\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I}),$$
    
    即 $q(\boldsymbol{z}_t\mid\boldsymbol{z}_{t-1})=\mathcal{N}\big(\sqrt{1-\beta_t}\boldsymbol{z}_{t-1},\beta_t\boldsymbol{I}\big)$。记 $\alpha_t=\prod_{\tau=1}^{t}(1-\beta_\tau)$，则对原图 $\boldsymbol{x}$ 有
    
    $$q(\boldsymbol{z}_t\mid\boldsymbol{x})=\mathcal{N}\big(\sqrt{\alpha_t}\boldsymbol{x},(1-\alpha_t)\boldsymbol{I}\big),\qquad \boldsymbol{z}_t=\sqrt{\alpha_t}\boldsymbol{x}+\sqrt{1-\alpha_t}\,\boldsymbol{\epsilon}.$$
    
    当 $T$ 足够大、$\alpha_T\to0$ 时，$q(\boldsymbol{z}_T\mid\boldsymbol{x})\to\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，数据信息被完全破坏。

!!! abstract "定理 5.1（反向条件分布是高斯）"
    在定义 5.1 下，以原图 $\boldsymbol{x}$ 为条件的反向分布为
    
    $$q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})=\mathcal{N}\big(\boldsymbol{z}_{t-1}\mid\boldsymbol{m}_t(\boldsymbol{x},\boldsymbol{z}_t),\ \sigma_t^2\boldsymbol{I}\big),$$
    
    其中
    
    $$\boldsymbol{m}_t=\frac{(1-\alpha_{t-1})\sqrt{1-\beta_t}\,\boldsymbol{z}_t+\sqrt{\alpha_{t-1}}\,\beta_t\,\boldsymbol{x}}{1-\alpha_t},\qquad \sigma_t^2=\frac{\beta_t(1-\alpha_{t-1})}{1-\alpha_t}.$$

??? note "证明"
    **要证**：$q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})$ 是均值为 $\boldsymbol{m}_t$、协方差为 $\sigma_t^2\boldsymbol{I}$ 的高斯。
    
    **已知**：贝叶斯公式 $q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})\propto q(\boldsymbol{z}_t\mid\boldsymbol{z}_{t-1})q(\boldsymbol{z}_{t-1}\mid\boldsymbol{x})$；两个因子分别是定义 5.1 的两个高斯；马尔可夫性使 $q(\boldsymbol{z}_t\mid\boldsymbol{z}_{t-1},\boldsymbol{x})=q(\boldsymbol{z}_t\mid\boldsymbol{z}_{t-1})$。
    
    **第一步（写出指数）**：两个高斯密度相乘，指数为
    
    $$-\frac{\|\boldsymbol{z}_t-\sqrt{1-\beta_t}\boldsymbol{z}_{t-1}\|^2}{2\beta_t}-\frac{\|\boldsymbol{z}_{t-1}-\sqrt{\alpha_{t-1}}\boldsymbol{x}\|^2}{2(1-\alpha_{t-1})}.$$
    
    **第二步（对 $\boldsymbol{z}_{t-1}$ 配方）**：这是 $\boldsymbol{z}_{t-1}$ 的二次型，二次项系数为 $\frac{1-\beta_t}{\beta_t}+\frac{1}{1-\alpha_{t-1}}=\frac{1-\alpha_t}{\beta_t(1-\alpha_{t-1})}$，故协方差为它的逆，即 $\sigma_t^2\boldsymbol{I}$。
    
    **第三步（一次项定均值）**：一次项来自 $\frac{\sqrt{1-\beta_t}}{\beta_t}\boldsymbol{z}_t^{\top}\boldsymbol{z}_{t-1}+\frac{\sqrt{\alpha_{t-1}}}{1-\alpha_{t-1}}\boldsymbol{x}^{\top}\boldsymbol{z}_{t-1}$，除以二次项系数即得 $\boldsymbol{m}_t$。
    
    **结论**：反向条件分布是高斯，均值是 $\boldsymbol{z}_t$ 与 $\boldsymbol{x}$ 的线性组合，方差只由噪声表决定。$\square$

我们无法在生成时使用 $\boldsymbol{x}$，故用一个网络 $\boldsymbol{\mu}(\boldsymbol{z}_t,\boldsymbol{w},t)$ 近似 $\boldsymbol{m}_t$，并取 $p(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{w})=\mathcal{N}\big(\boldsymbol{\mu}(\boldsymbol{z}_t,\boldsymbol{w},t),\beta_t\boldsymbol{I}\big)$。把 $\boldsymbol{m}_t$ 中的 $\boldsymbol{x}$ 用噪声表示、把 $\boldsymbol{\mu}$ 中的去噪目标用预测噪声 $\boldsymbol{g}$ 表示，训练目标就化为噪声的平方误差。

!!! abstract "定理 5.2（扩散模型的噪声预测目标）"
    在上述模型下，忽略与 $\boldsymbol{w}$ 无关的常数与每一步的权重，扩散模型的 ELBO 等价于最小化
    
    $$\mathcal{L}(\boldsymbol{w})=\sum_{t=1}^{T}\big\|\boldsymbol{g}\big(\sqrt{\alpha_t}\boldsymbol{x}+\sqrt{1-\alpha_t}\,\boldsymbol{\epsilon}_t,\ \boldsymbol{w},\ t\big)-\boldsymbol{\epsilon}_t\big\|^2,$$
    
    其中 $\boldsymbol{g}$ 预测的是从 $\boldsymbol{x}$ 加噪到 $\boldsymbol{z}_t$ 时加入的**总噪声**，$\boldsymbol{\epsilon}_t\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，$t$ 在 $\{1,\dots,T\}$ 中随机抽取。

??? note "推导"
    **目标**：从 ELBO 推出噪声预测的平方误差目标。
    
    **已知**：ELBO 可写成重构项减去一致性项之和，
    
    $$L(\boldsymbol{w})=\int q(\boldsymbol{z}_1\mid\boldsymbol{x})\ln p(\boldsymbol{x}\mid\boldsymbol{z}_1,\boldsymbol{w})\,\mathrm{d}\boldsymbol{z}_1-\sum_{t=2}^{T}\int\mathrm{KL}\big(q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})\|p(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{w})\big)q(\boldsymbol{z}_t\mid\boldsymbol{x})\,\mathrm{d}\boldsymbol{z}_t;$$
    
    **第一步（高斯 KL 化成平方误差）**：$q$ 的协方差为 $\sigma_t^2\boldsymbol{I}$、$p$ 的协方差为 $\beta_t\boldsymbol{I}$，两高斯 KL 中只含 $\boldsymbol{w}$ 的部分为 $\frac{1}{2\beta_t}\|\boldsymbol{m}_t-\boldsymbol{\mu}\|^2$，其余项与 $\boldsymbol{w}$ 无关。
    
    **第二步（把均值写成噪声）**：由 $\boldsymbol{x}=\frac{1}{\sqrt{\alpha_t}}\boldsymbol{z}_t-\frac{\sqrt{1-\alpha_t}}{\sqrt{\alpha_t}}\boldsymbol{\epsilon}_t$ 代入 $\boldsymbol{m}_t$，得
    
    $$\boldsymbol{m}_t=\frac{1}{\sqrt{1-\beta_t}}\left(\boldsymbol{z}_t-\frac{\beta_t}{\sqrt{1-\alpha_t}}\boldsymbol{\epsilon}_t\right),\qquad \boldsymbol{\mu}=\frac{1}{\sqrt{1-\beta_t}}\left(\boldsymbol{z}_t-\frac{\beta_t}{\sqrt{1-\alpha_t}}\boldsymbol{g}\right).$$
    
    **第三步（合并系数）**：两式相减得 $\boldsymbol{m}_t-\boldsymbol{\mu}=-\frac{\beta_t}{\sqrt{(1-\beta_t)(1-\alpha_t)}}(\boldsymbol{\epsilon}_t-\boldsymbol{g})$，故 KL 中与 $\boldsymbol{w}$ 有关的部分为 $\frac{\beta_t}{2(1-\beta_t)(1-\alpha_t)}\|\boldsymbol{g}-\boldsymbol{\epsilon}_t\|^2$；丢弃这个正权重并对 $t$ 求和，即得定理中的目标（重构项 $t=1$ 同形）。
    
    **结论**：最大化 ELBO 等价于让网络在每一噪声水平上预测总噪声；DDPM 进一步丢弃权重，使各步等权。$\square$

训练完成后，生成从 $\boldsymbol{z}_T\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$ 开始，反复用 $p(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{w})$ 采样，最后得到 $\boldsymbol{x}$。噪声预测与**得分匹配**（score matching）等价：网络学的 $\boldsymbol{g}$ 正比于 $\nabla_{\boldsymbol{z}_t}\ln q(\boldsymbol{z}_t\mid\boldsymbol{x})$，反向采样就是沿得分逐步爬向高密度区。

## 例题

!!! example "例 1（高斯混合的一次 E 步与 M 步）"
    数据 $\{0,1,2,6\}$，$K=2$，初值 $\pi_1=\pi_2=0.5$、$\mu_1=0$、$\mu_2=4$、$\sigma_1^2=\sigma_2^2=2$。求各点的响应度，并更新两个均值。

??? note "解答"
    记 $p_k(x)=\mathcal{N}(x\mid\mu_k,2)$，公共因子 $1/\sqrt{4\pi}\approx0.2821$ 在比值中约掉。
    
    $x=0$：$p_1\propto1$、$p_2\propto e^{-4}\approx0.0183$，故 $\gamma_1\approx0.982$；$x=1$：$p_1\propto e^{-1/4}=0.7788$、$p_2\propto e^{-9/4}=0.1054$，故 $\gamma_1\approx0.881$；$x=2$：两个分量等距，$\gamma_1=0.5$；$x=6$：$\gamma_1\approx0$。
    
    于是 $N_1=0.982+0.881+0.5=2.363$、$N_2=0.018+0.119+0.5+1=1.637$，
    
    $$\mu_1^{\mathrm{new}}=\frac{0\cdot0.982+1\cdot0.881+2\cdot0.5}{2.363}\approx0.796,\qquad \mu_2^{\mathrm{new}}=\frac{2\cdot0.5+6\cdot1}{1.637}\approx4.276.$$
    
    两个均值分别被各自「负责」的点拉向数据密集处；方差与混合权重在 M 步用同样的响应度加权更新。$\square$

!!! example "例 2（VAE 的 KL 与 ELBO）"
    一维隐变量上，编码器输出 $\mu=1$、$\sigma^2=2$，先验为标准正态；解码器的重构项蒙特卡洛估计为 $-0.8$。求 KL 与 ELBO。

??? note "解答"
    由定理 4.1 的一维形式，
    
    $$\mathrm{KL}=\frac12\big(1^2+2-1-\ln2\big)=\frac12(2-0.6931)\approx0.6534.$$
    
    故 $L=\text{重构}-\mathrm{KL}\approx-0.8-0.6534=-1.4534$。KL 不为零说明编码分布尚未贴紧先验；训练会同时压低 KL、抬高重构项。$\square$

!!! example "例 3（扩散的一步加噪与损失）"
    取 $\beta_1=0.1$、$\beta_2=0.2$、$x=1$、$\epsilon_2=0.5$。求 $\alpha_2$、$z_2$ 与 $q(z_2\mid x)$；若网络预测 $g=0.3$，求这一步的噪声损失。

??? note "解答"
    $\alpha_1=0.9$、$\alpha_2=0.9\times0.8=0.72$。由定义 5.1，
    
    $$z_2=\sqrt{0.72}\cdot1+\sqrt{0.28}\cdot0.5\approx0.8485+0.2646=1.1131,$$
    
    且 $q(z_2\mid x)=\mathcal{N}(0.8485,\,0.28)$。噪声损失为 $(g-\epsilon_2)^2=(0.3-0.5)^2=0.04$。$\square$

## 习题

1. 对例 1 的混合模型，计算 $x=3$ 的响应度 $\gamma_1$，并写出它对 $\mu_1^{\mathrm{new}}$ 的分子贡献。

2. 证明 ELBO 分解 $\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=L(q,\boldsymbol{\theta})+\mathrm{KL}(q\|p)$，并说明：对固定 $\boldsymbol{\theta}$，最大化 $L$ 关于 $q$ 的最优解是什么？为什么 VAE 里这个最优解取不到？

3. 取 $\beta_1=0.1$、$\beta_2=0.2$、$x=2$、$\epsilon_2=0.5$。求 $z_2$ 与 $q(z_2\mid x)$；若 $g=0.4$，求噪声损失，并说明 $g$ 预测的是总噪声还是第 $2$ 步的增量噪声。

??? note "习题答案"
    **1.** $p_1(3)\propto e^{-9/4}=0.1054$、$p_2(3)\propto e^{-1/4}=0.7788$，故 $\gamma_1=0.1054/(0.1054+0.7788)\approx0.119$；分子贡献为 $3\gamma_1\approx0.357$。
    
    **2.** 由 $p(\boldsymbol{X},\boldsymbol{Z})=p(\boldsymbol{Z}\mid\boldsymbol{X})p(\boldsymbol{X})$ 代入 $L$，得 $L=\ln p(\boldsymbol{X})-\mathrm{KL}(q\|p)$，移项即证。固定 $\boldsymbol{\theta}$ 时 $\ln p(\boldsymbol{X})$ 是常数，故最大化 $L$ 等价于最小化 KL，最优 $q$ 就是后验 $p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})$，此时 KL 为零。VAE 中后验不可解，只能用编码器网络近似，故 KL 一般不为零。
    
    **3.** $\alpha_2=0.72$，$z_2=\sqrt{0.72}\cdot2+\sqrt{0.28}\cdot0.5\approx1.6971+0.2646=1.9616$，$q(z_2\mid x)=\mathcal{N}(1.6971,\,0.28)$。损失 $(0.4-0.5)^2=0.01$。$g$ 预测的是从 $x$ 到 $z_2$ 加入的总噪声 $\epsilon_2$，不是第 $2$ 步的增量噪声。
    
## 相关页面

- [概率分布与推断](bishop-probabilistic.md)：高斯、贝叶斯公式与最大似然，本页的混合模型与 ELBO 都建立在其上。
- [深度神经网络](bishop-deep.md)：编码器与解码器的网络结构、反向传播与优化器。
- [机器学习与最优化](../opt/intro.md)：变分目标仍是优化问题，这里给出其一般语言。
- [随机优化算法](../opt/sgd.md)：VAE 与扩散模型都用小批量随机梯度训练。
- [概率与随机过程](../math/probability/index.md)：条件期望、马尔可夫链与高斯变换的系统背景。
- [机器学习与深度学习](index.md)：本区全部页面的阅读顺序。

## 教材出处

教材：*Deep Learning: Foundations and Concepts*（Bishop & Bishop，Springer 2024），第 15–16、19–20 章，PDF p.474–545、p.574–624。

其中第 15 章 p.474–508（K-means、高斯混合、EM、证据下界），第 16 章 p.509–545（PCA、概率 PCA、连续潜变量与 ELBO），第 19 章 p.574–590（自编码器与 VAE），第 20 章 p.591–624（扩散模型、得分匹配与引导扩散）。
