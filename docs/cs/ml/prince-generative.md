# 生成模型与扩散

无标签的数据只告诉我们「长什么样」，生成模型还要回答怎样采样与怎样给出概率。本页先按密度的处理方式把生成路线分成四类，再依次写出生成对抗网络（generative adversarial network，GAN）的极小极大目标、归一化流（normalizing flow）的密度变换、变分自编码器（variational autoencoder，VAE）的证据下界（evidence lower bound，ELBO）与扩散模型（diffusion model）的噪声预测目标，最后给出评价与选型判据。每条结论都落在训练损失或采样步骤上；下文 $\ln$ 为自然对数，Kullback–Leibler（KL）散度以 nat 计。

!!! tip "前置与后续"
    前置：条件概率、高斯分布与 KL 散度见[概率论基础](../../math/probability/foundations.md)；把负对数似然写成经验风险见[机器学习与最优化](../../math/opt/intro.md)；监督学习的似然与反向传播见[神经网络基础与训练](prince-neural.md)；本区索引见[机器学习](index.md)。
    后续：变分推断与 EM 的完整展开见[生成模型](bishop-generative.md)；四类模型的训练都依赖[随机优化算法](../../math/opt/sgd.md)；交替更新的收敛分析见[梯度下降法](../../math/opt/gradient-descent.md)。

## 1. 生成任务与四类模型

无监督学习只用无标签样本，目标可以是生成、去噪、插值、压缩、聚类或异常检测；本页只讨论生成一侧。四条路线都引入未观测变量来简化建模，差别在于这个变量如何被消去。

!!! abstract "定义 1.1（概率生成模型）"
    设 $N$ 个无标签样本 $\boldsymbol{X}=\{\boldsymbol{x}_n\}_{n=1}^{N}$，$\boldsymbol{x}_n\in\mathbb{R}^{D}$。先采潜变量（latent variable）$\boldsymbol{z}\in\mathbb{R}^{M}$，再经映射 $g$ 得到 $\boldsymbol{x}=g(\boldsymbol{z},\boldsymbol{\phi})$，这类模型称为**生成模型**（generative model）；若还能写出归一化密度 $p(\boldsymbol{x}\mid\boldsymbol{\phi})$，则称**概率生成模型**（probabilistic generative model），其训练目标为负对数似然

    $$L(\boldsymbol{\phi})=-\frac1N\sum_{n=1}^{N}\ln p(\boldsymbol{x}_n\mid\boldsymbol{\phi}).$$

    这里的 $\boldsymbol{\phi}$ 是模型参数，$\boldsymbol{z}$ 在观测数据中没有对应取值；下文各节的 $L$ 均指对样本的平均损失，对噪声步等内部指标另行求和时会写明。

按密度如何处理，四条路线分别是：GAN 不写密度，只训练采样路径与判别器；归一化流用可逆映射，密度可精确计算；VAE 用可处理的变分分布得到似然下界；扩散把前向加噪过程固定，只学反向去噪。流直接优化定义 1.1 的负对数似然；VAE 与扩散改为优化对数似然的下界（等价于最小化负对数似然的上界）；GAN 不优化似然，而通过判别器间接比较分布。

## 2. 生成对抗网络

GAN 的判据是：若判别器分不清样本来自数据还是生成器，生成器就成功了。训练因此在判别器与生成器之间交替进行。

!!! abstract "定义 2.1（GAN 的极小极大目标）"
    设生成器（generator）$g(\boldsymbol{z},\boldsymbol{\theta})$ 把 $\boldsymbol{z}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$ 映到数据空间，判别器（discriminator）$f(\boldsymbol{x},\boldsymbol{\phi})$ 输出打分，$\operatorname{sig}(s)=1/(1+e^{-s})$ 把打分化为「输入是真实样本」的概率。记真实数据密度为 $p$、生成分布密度为 $p_*$，两个期望损失为

    $$L(\boldsymbol{\phi})=-\mathbb{E}_{\boldsymbol{x}\sim p}\ln\operatorname{sig}\big(f(\boldsymbol{x},\boldsymbol{\phi})\big)-\mathbb{E}_{\boldsymbol{z}}\ln\big(1-\operatorname{sig}\big(f(g(\boldsymbol{z},\boldsymbol{\theta}),\boldsymbol{\phi})\big)\big),$$

    $$L(\boldsymbol{\theta})=\mathbb{E}_{\boldsymbol{z}}\ln\big(1-\operatorname{sig}\big(f(g(\boldsymbol{z},\boldsymbol{\theta}),\boldsymbol{\phi})\big)\big).$$

    训练交替最小化 $L(\boldsymbol{\phi})$ 与 $L(\boldsymbol{\theta})$，小批量实现时用样本均值估计期望。理想终点是生成分布与数据分布重合，判别器对任何输入都输出 $1/2$。

判别器固定时，生成器最小化 $L(\boldsymbol{\theta})$ 等价于让生成样本被打分为真的对数概率最大，即提高 $\operatorname{sig}(f(g(\boldsymbol{z},\boldsymbol{\theta}),\boldsymbol{\phi}))$；但判别器也在更新，所以这不是一个普通的最小化问题。

!!! abstract "定理 2.1（最优判别器下损失是 Jensen–Shannon 散度）"
    沿用定义 2.1。使 $L(\boldsymbol{\phi})$ 逐点最小的判别器满足 $\operatorname{sig}(f(\boldsymbol{x},\boldsymbol{\phi}))=\lambda(\boldsymbol{x})=p(\boldsymbol{x})/(p(\boldsymbol{x})+p_*(\boldsymbol{x}))$，在此处

    $$L(\boldsymbol{\phi})=\ln 4-2D_{\mathrm{JS}}(p_*\|p),\qquad D_{\mathrm{JS}}(p_*\|p)=\frac12D_{\mathrm{KL}}\Big(p_*\Big\|\frac{p_*+p}{2}\Big)+\frac12D_{\mathrm{KL}}\Big(p\Big\|\frac{p_*+p}{2}\Big),$$

    其中 $D_{\mathrm{JS}}$ 是 Jensen–Shannon（JS）散度。特别地 $p_*=p$ 时 $L(\boldsymbol{\phi})=\ln 4$，判别器处处输出 $1/2$。

??? note "证明"
    **要证**：逐点最优判别器 $\lambda=p/(p+p_*)$ 下 $L(\boldsymbol{\phi})=\ln4-2D_{\mathrm{JS}}(p_*\|p)$，且两分布重合时取 $\ln4$。

    **已知**：$p,p_*$ 是归一化密度；定义 2.1 的两个期望按密度写成积分；KL 散度定义 $D_{\mathrm{KL}}(p\|q)=\int p\ln(p/q)$。

    **第一步（代入最优先验判别器）**：$\operatorname{sig}(f)=\lambda$ 时 $1-\lambda=p_*/(p+p_*)$，故

    $$L(\boldsymbol{\phi})=-\int p_*\ln\frac{p_*}{p_*+p}\,d\boldsymbol{x}-\int p\ln\frac{p}{p_*+p}\,d\boldsymbol{x}.$$

    **第二步（凑成对半平均，拆出常数）**：记 $m=(p_*+p)/2$，两个对数的分母都是 $2m$，再用 $\int p_*=\int p=1$ 各提出一个 $\ln2$：

    $$L(\boldsymbol{\phi})=\ln4-\Big(D_{\mathrm{KL}}(p_*\|m)+D_{\mathrm{KL}}(p\|m)\Big).$$

    **第三步（识别 JS 散度）**：两条 KL 之和即 $2D_{\mathrm{JS}}(p_*\|p)$；当 $p_*=p$ 时 $m=p_*=p$，两条 KL 为零，$L(\boldsymbol{\phi})=\ln4$，sigmoid 输出 $1/2$。

    **结论**：判别器损失是 $\ln4$ 减去两倍 JS 散度，训练判别器等价于估计真实与生成分布的距离；但支撑集几乎不相交时 JS 饱和于 $\ln2$，$L(\boldsymbol{\phi})$ 趋于 $0$，生成器一侧梯度消失，这是训练不稳与模式崩溃（mode collapse）的一个结构性原因。$\square$

训练落地时，一次迭代先固定生成器更新判别器、再固定判别器更新生成器；若判别器损失迅速降到接近 $0$，说明它已经能完全分开两批样本，应先减弱判别器或加大生成器的更新，而不是继续压低损失。

## 3. 归一化流

流把简单基分布「推」成数据分布：映射可逆，于是既能正向采样，又能反向换算密度。密度的变化量就是映射局部的体积伸缩率，一维时就是长度伸缩率。

!!! abstract "定理 3.1（一维流的密度变换）"
    设 $f(\cdot,\boldsymbol{\phi})$ 严格单调、可微且 $f'\ne0$，$\boldsymbol{z}=f^{-1}(\boldsymbol{x},\boldsymbol{\phi})$，基变量 $\boldsymbol{z}$ 的密度为 $p(\boldsymbol{z})$。则模型密度为

    $$p(\boldsymbol{x}\mid\boldsymbol{\phi})=\frac{p(\boldsymbol{z})}{|f'(\boldsymbol{z},\boldsymbol{\phi})|}.$$

??? note "证明"
    **要证**：$p(\boldsymbol{x})=p(\boldsymbol{z})/|f'(\boldsymbol{z})|$。

    **已知**：$f$ 严格单调可微；记 $F_X(x)=P(X\le x)$，则 $F_X'(x)=p(x)$；链式法则。

    **第一步（用分布函数对齐变量）**：记 $z=f^{-1}(x)$。$f$ 递增时事件 $\{X\le x\}$ 与 $\{Z\le z\}$ 相同，故 $F_X(x)=F_Z(z)$；递减时两者互补，故 $F_X(x)=1-F_Z(z)$。

    **第二步（对 $x$ 求导）**：递增时 $F_X'(x)=F_Z'(z)\cdot dz/dx=p(z)/f'(z)$；递减时 $F_X'(x)=-F_Z'(z)\cdot dz/dx$，而 $dz/dx<0$，结果仍为正。

    **第三步（两种情形合写）**：递增时 $p(x)=p(z)/f'(z)$、递减时 $p(x)=p(z)/(-f'(z))$，合写为 $p(x)=p(z)/|f'(z)|$，这正是必须取绝对值的原因。

    **结论**：密度在压缩处变大、拉伸处变小；高维情形由行列式的体积含义得到同一形式。$\square$

高维情形的公式把 $|f'|$ 换成雅可比行列式的绝对值 $\big|\det\partial f/\partial\boldsymbol{z}\big|$，因为行列式正是局部体积的伸缩比；导数绝对值大于 $1$ 时密度变小、小于 $1$ 时变大，以保证总概率质量为 $1$。

!!! abstract "定义 3.1（流的训练目标与可逆层）"
    取基分布 $\boldsymbol{z}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，把 $K$ 个可逆层复合为 $f=f_K\circ\cdots\circ f_1$。由行列式的乘法性质，整个映射的绝对行列式等于各层之积，训练目标为

    $$L(\boldsymbol{\phi})=\frac1N\sum_{n=1}^{N}\left[\ln\Big|\det\frac{\partial f(\boldsymbol{z}_n,\boldsymbol{\phi})}{\partial\boldsymbol{z}_n}\Big|-\ln p(\boldsymbol{z}_n)\right],\qquad \boldsymbol{z}_n=f^{-1}(\boldsymbol{x}_n,\boldsymbol{\phi}).$$

    每层要同时满足：整体足够表达、每层是双射、逆映射可高效计算、行列式可高效计算。耦合层（coupling layer）把输入分成两半，一半保持不变、另一半经依赖前一半的可逆变换，雅可比呈三角阵，其行列式等于对角元之积。

可逆映射要求潜变量与数据的维数相同，即 $M=D$；训练时负对数似然精确可算，代价是每步都要计算并累加行列式。与 GAN 相比，流能直接报告测试似然；与 VAE 相比，它没有下界间隙，但表达受可逆性限制。

## 4. 变分自编码器

VAE 走潜变量模型这条路：把 $p(\boldsymbol{x})$ 写成对潜变量的积分，用网络给出解码分布的均值。积分对神经网络解码器不可算，因此不直接优化似然，而优化它的下界。

!!! abstract "定义 4.1（非线性潜变量模型）"
    取标准正态先验与球状高斯似然

    $$p(\boldsymbol{z})=\mathcal{N}(\boldsymbol{0},\boldsymbol{I}),\qquad p(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{\phi})=\mathcal{N}\big(f(\boldsymbol{z},\boldsymbol{\phi}),\tau^2\boldsymbol{I}\big),$$

    其中 $f$ 是解码网络、$\tau^2$ 是给定噪声方差。则 $p(\boldsymbol{x}\mid\boldsymbol{\phi})=\int p(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{\phi})p(\boldsymbol{z})\,d\boldsymbol{z}$；生成用祖先采样（ancestral sampling）：先抽 $\boldsymbol{z}$ 再抽 $\boldsymbol{x}$。

这个积分是无穷多个高斯的混合，既无闭式，也无法按点精确评估；定义 1.1 中的负对数似然因此算不出。下面的下界允许我们改用可处理的 $q$，把不可算的后验替换成一个可优化的近似。

!!! abstract "定理 4.1（ELBO 是似然的下界）"
    对任意归一化分布 $q(\boldsymbol{z}\mid\boldsymbol{x})$，

    $$\ln p(\boldsymbol{x}\mid\boldsymbol{\phi})=\mathrm{ELBO}+\mathrm{KL}\big(q(\boldsymbol{z}\mid\boldsymbol{x})\|p(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\phi})\big)\ge \mathrm{ELBO},$$

    其中

    $$\mathrm{ELBO}=\mathbb{E}_q\Big[\ln\frac{p(\boldsymbol{x},\boldsymbol{z}\mid\boldsymbol{\phi})}{q(\boldsymbol{z}\mid\boldsymbol{x})}\Big]=\mathbb{E}_q\big[\ln p(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{\phi})\big]-\mathrm{KL}\big(q(\boldsymbol{z}\mid\boldsymbol{x})\|p(\boldsymbol{z})\big),$$

    等号当且仅当 $q$ 等于真实后验。

??? note "证明"
    **要证**：$\ln p(\boldsymbol{x})=\mathrm{ELBO}+\mathrm{KL}\big(q\|p(\boldsymbol{z}\mid\boldsymbol{x})\big)$，并给出「重构项减先验 KL」的形式。

    **已知**：条件概率法则 $p(\boldsymbol{x},\boldsymbol{z})=p(\boldsymbol{z}\mid\boldsymbol{x})p(\boldsymbol{x})$；$\int q\,d\boldsymbol{z}=1$；KL 非负且仅在两分布相同时为零。

    **第一步（分解联合分布）**：$\ln\frac{p(\boldsymbol{x},\boldsymbol{z})}{q}=\ln p(\boldsymbol{x})+\ln\frac{p(\boldsymbol{z}\mid\boldsymbol{x})}{q}$。

    **第二步（对 $q$ 积分）**：第一项与 $\boldsymbol{z}$ 无关，用 $\int q=1$ 留下 $\ln p(\boldsymbol{x})$；第二项为 $-\mathrm{KL}\big(q\|p(\boldsymbol{z}\mid\boldsymbol{x})\big)$。

    **第三步（得下界并改写）**：KL 非负给出不等号与等号条件；再把 $p(\boldsymbol{x},\boldsymbol{z})=p(\boldsymbol{x}\mid\boldsymbol{z})p(\boldsymbol{z})$ 代入 ELBO 定义，同样拆分即得重构项减先验 KL。

    **结论**：ELBO 是似然的下界，间隙等于 $\mathrm{KL}(q\|p_{\text{后验}})$；收紧间隙只能让 $q$ 逼近后验。$\square$

VAE 用参数为 $\boldsymbol{\theta}$ 的编码网络输出对角高斯的均值向量 $\boldsymbol{\mu}(\boldsymbol{x},\boldsymbol{\theta})$ 与标准差向量 $\boldsymbol{\sigma}(\boldsymbol{x},\boldsymbol{\theta})$，以此参数化 $q$，使每个数据点的变分推断由一次前向给出，与解码器一起训练。采样不可导，**重参数化技巧**（reparameterization trick）把随机性移到与参数无关的噪声旁支上：先抽 $\boldsymbol{\epsilon}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，再算

$$\boldsymbol{z}=\boldsymbol{\mu}(\boldsymbol{x},\boldsymbol{\theta})+\boldsymbol{\sigma}(\boldsymbol{x},\boldsymbol{\theta})\odot\boldsymbol{\epsilon},$$

其中 $\odot$ 为逐元素乘积，于是 $\boldsymbol{z}$ 对编码器参数可导，梯度可以回传。对角高斯与标准正态之间的 KL 有闭式

$$\mathrm{KL}\big(q(\boldsymbol{z}\mid\boldsymbol{x})\|p(\boldsymbol{z})\big)=\frac12\sum_{j=1}^{M}\big(\mu_j^2+\sigma_j^2-1-\ln\sigma_j^2\big),$$

重构项用 $q$ 的样本估计；变分族受限时，ELBO 与真实对数似然的间隙通常大于零，KL 权重过大时编码器会把所有输入映到先验附近，称为后验崩塌（posterior collapse）。

## 5. 扩散模型

扩散把 VAE 的编码器固定成一条加噪链：前向逐步加噪到标准正态，反向学着逐步去噪。可学的只有去噪网络，训练目标最终化为预测噪声的平方误差。

!!! abstract "定义 5.1（前向扩散过程）"
    给定数据 $\boldsymbol{x}\in\mathbb{R}^{D}$ 与噪声表 $0<\beta_1<\cdots<\beta_T<1$，令 $\boldsymbol{z}_0=\boldsymbol{x}$，前向过程为

    $$\boldsymbol{z}_t=\sqrt{1-\beta_t}\,\boldsymbol{z}_{t-1}+\sqrt{\beta_t}\,\boldsymbol{\epsilon}_t,\qquad \boldsymbol{\epsilon}_t\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I}),$$

    其中各 $\boldsymbol{\epsilon}_t$ 相互独立。等价地 $q(\boldsymbol{z}_t\mid\boldsymbol{z}_{t-1})=\mathcal{N}\big(\sqrt{1-\beta_t}\boldsymbol{z}_{t-1},\beta_t\boldsymbol{I}\big)$，整条链是马尔可夫链，$q(\boldsymbol{z}_{1:T}\mid\boldsymbol{x})=\prod_{t=1}^{T}q(\boldsymbol{z}_t\mid\boldsymbol{z}_{t-1})$。

这个前向过程没有可学参数：每步把上一状态按 $\sqrt{1-\beta_t}$ 收缩，再按 $\sqrt{\beta_t}$ 混入新噪声。马尔可夫性保证给定当前状态时下一步只依赖 $t$，因此每一步的条件分布都是高斯。

!!! abstract "定理 5.1（前向核的闭式）"
    记 $\alpha_t=\prod_{s=1}^{t}(1-\beta_s)$（约定 $\alpha_0=1$）。则对一切 $t\ge1$

    $$q(\boldsymbol{z}_t\mid\boldsymbol{x})=\mathcal{N}\big(\sqrt{\alpha_t}\boldsymbol{x},(1-\alpha_t)\boldsymbol{I}\big),\qquad \boldsymbol{z}_t=\sqrt{\alpha_t}\boldsymbol{x}+\sqrt{1-\alpha_t}\,\boldsymbol{\epsilon},\quad \boldsymbol{\epsilon}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I}),$$

    其中 $\boldsymbol{\epsilon}$ 是累计到第 $t$ 步的总噪声。$T$ 足够大、使 $\alpha_T\to0$ 时 $q(\boldsymbol{z}_T\mid\boldsymbol{x})$ 趋于先验 $\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$。

??? note "证明"
    **要证**：$\boldsymbol{z}_t$ 的形式中，$\boldsymbol{x}$ 的系数为 $\sqrt{\alpha_t}$、总噪声的方差为 $1-\alpha_t$。

    **已知**：定义 5.1 的递推式；独立高斯之和仍为高斯，均值相加、方差相加。

    **第一步（$t=2$ 验证）**：展开两步得

    $$\boldsymbol{z}_2=\sqrt{(1-\beta_2)(1-\beta_1)}\boldsymbol{x}+\sqrt{(1-\beta_2)\beta_1}\,\boldsymbol{\epsilon}_1+\sqrt{\beta_2}\,\boldsymbol{\epsilon}_2,$$

    两个噪声项的方差和为 $(1-\beta_2)\beta_1+\beta_2=1-\alpha_2$。

    **第二步（归纳）**：设 $\boldsymbol{z}_{t-1}=\sqrt{\alpha_{t-1}}\boldsymbol{x}+\sqrt{1-\alpha_{t-1}}\,\boldsymbol{\epsilon}$，代入递推式得

    $$\boldsymbol{z}_t=\sqrt{\alpha_t}\boldsymbol{x}+\sqrt{(1-\beta_t)(1-\alpha_{t-1})}\,\boldsymbol{\epsilon}+\sqrt{\beta_t}\,\boldsymbol{\epsilon}_t,$$

    两个噪声项独立，方差和为 $(1-\beta_t)(1-\alpha_{t-1})+\beta_t=1-\alpha_t$。

    **结论**：$\boldsymbol{z}_t$ 的分布只依赖 $\boldsymbol{x}$ 与 $t$，故训练时可按任意 $t$ 一步构造样本；$\alpha_T\to0$ 时均值趋于零、协方差趋于 $\boldsymbol{I}$，极限分布与先验重合。$\square$

闭式核使训练可以随机抽一个 $t$，把 $\boldsymbol{x}$ 一步加噪到 $\boldsymbol{z}_t$ 并直接回归噪声，不必展开前 $t$ 步。生成样本则需要反向条件分布，而它依赖未知的 $\boldsymbol{x}$，下一步交给网络逼近。

!!! abstract "定义 5.2（反向过程与噪声预测损失）"
    给定 $\boldsymbol{x}$ 与 $\boldsymbol{z}_t$，由贝叶斯公式可得真实反向条件

    $$q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})=\mathcal{N}\big(\boldsymbol{m}_t,\sigma_t^2\boldsymbol{I}\big),\qquad \boldsymbol{m}_t=\frac{(1-\alpha_{t-1})\sqrt{1-\beta_t}\,\boldsymbol{z}_t+\sqrt{\alpha_{t-1}}\,\beta_t\,\boldsymbol{x}}{1-\alpha_t},\qquad \sigma_t^2=\frac{\beta_t(1-\alpha_{t-1})}{1-\alpha_t}.$$

    生成时拿不到 $\boldsymbol{x}$，故用网络 $\boldsymbol{h}(\boldsymbol{z}_t,t,\boldsymbol{\phi})$ 预测从 $\boldsymbol{x}$ 到 $\boldsymbol{z}_t$ 的总噪声，训练损失为

    $$L(\boldsymbol{\phi})=\frac1N\sum_{n=1}^{N}\sum_{t=1}^{T}\Big\|\boldsymbol{h}\big(\sqrt{\alpha_t}\boldsymbol{x}_n+\sqrt{1-\alpha_t}\,\boldsymbol{\epsilon}_{n,t},\,t,\boldsymbol{\phi}\big)-\boldsymbol{\epsilon}_{n,t}\Big\|^2.$$

    采样从 $\boldsymbol{z}_T\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$ 出发，按学习的反向高斯迭代 $T$ 步。

网络预测的是总噪声，不是第 $t$ 步新加的 $\boldsymbol{\epsilon}_t$；实现时必须按定义 5.2 构造目标，否则同一个网络会在不同噪声水平上学到互相矛盾的量。忽略与参数无关的步权重后，该损失就是扩散 ELBO 的化简结果，完整推导见[生成模型](bishop-generative.md)的定理 4.1。

## 6. 评价、对照与选型

四类模型回答同一个生成问题，但代价不同：是否给出显式似然、采样要几次网络前向、训练是否稳定。下表把这几项并列，用于选型时逐项对照。

| 模型 | 训练目标 | 采样 | 主要限制 |
| :--- | :--- | :--- | :--- |
| GAN | 极小极大目标，最优判别器下为 JS 散度 | 噪声经生成器一次前向 | 无显式似然，训练不稳、模式崩溃 |
| 归一化流 | 精确负对数似然（含行列式项） | 先验经可逆变换一次前向 | 每层必须可逆且行列式易算 |
| VAE | ELBO：重构项减 KL | 从先验采样后解码器一次前向 | 变分间隙，KL 过强时后验崩塌 |
| 扩散 | 噪声预测平方误差 | 从 $\boldsymbol{z}_T$ 迭代去噪 $T$ 步 | 采样需 $T$ 次前向，似然需估计 |

评价分两条线，不能互相替代。**似然线**报告测试集上的 $\ln p$ 或 ELBO：流是精确值，VAE 与扩散报告的是下界或估计，GAN 没有似然，报告时必须注明是哪一种估计、用了多少样本。**样本线**看质量与覆盖：Inception 分数（Inception score，IS）对每张生成图的类别分布与边缘类别分布之间的 KL 取平均再取指数，奖励类别预测尖锐且边缘类别多样，但不与真实数据比较；Fréchet Inception 距离（Fréchet inception distance，FID）把真实与生成样本的深层特征各近似为高斯再算距离，越低越好，同时反映质量与多样性；流形精确率与召回率把「生成得像」与「真实被覆盖」分开统计。

选型与诊断按可测判据执行：需要精确似然选流；只要高质量样本且能容忍交替训练的不稳定，就选 GAN；能接受 $T$ 次网络前向、追求稳定训练选扩散；VAE 的编码器还能给出供下游任务使用的潜表示。诊断时同时看训练/验证似然与样本覆盖：训练 ELBO 升而验证 ELBO 不升，先查过拟合与编码器记样本；ELBO 高但样本模糊时先查 KL 权重与后验崩塌；FID 降但召回率低说明模式缺失。测试集指标只在最后报告一次。

## 例题

!!! example "例 2.1（数值：两个高斯间的最优判别器）"
    设真实分布 $p=\mathcal{N}(2,1)$、生成分布 $p_*=\mathcal{N}(0,1)$；生成器为 $g(z,\theta)=z+\theta$ 且 $\theta=0$。求 $x=2$ 与 $x=0$ 处最优先验判别器给出的「真实概率」。

??? note "解答"
    **求解**：$\lambda(2)$ 与 $\lambda(0)$。

    标准正态密度在 $u$ 处为 $0.39894e^{-u^2/2}$，故 $p(2)=0.39894$、$p_*(2)=0.39894e^{-2}=0.05399$。由定理 2.1 的最优判别器，

    $$\lambda(2)=\frac{0.39894}{0.39894+0.05399}\approx0.881.$$

    对称地 $\lambda(0)=0.05399/(0.05399+0.39894)\approx0.119$，而在两个密度相等的 $x=1$ 处 $\lambda=0.5$。**结论**：判别器在分布重叠处只能给出 $0.5$，偏离 $0.5$ 的幅度取决于两密度的比值，与定理 2.1 一致。

!!! example "例 5.1（算法轨迹：两步扩散的核与逐步结果对照）"
    取 $T=2$、$\beta_1=\beta_2=0.1$，一维数据 $x=1$（下文省略粗体）。求 $q(z_2\mid x)$，并与逐步计算（所有噪声取零）对照。

??? note "解答"
    **求解**：$\alpha_2$、$q(z_2\mid1)$ 及逐步计算的均值与方差。

    $\alpha_1=0.9$、$\alpha_2=0.9\times0.9=0.81$。由定理 5.1，$z_2=0.9\cdot1+\sqrt{0.19}\epsilon$，即 $q(z_2\mid1)=\mathcal{N}(0.9,0.19)$。逐步计算（噪声取零）时 $z_1=\sqrt{0.9}=0.9487$、$z_2=\sqrt{0.9}\cdot0.9487=0.9$，与闭式均值一致；噪声方差逐步累加为 $0.1+0.9\times0.1=0.19$，也与闭式一致。若 $T=100$、$\beta_t=0.03$，则 $\alpha_{100}=0.97^{100}\approx0.048$，均值几乎归零、方差几乎为 $1$。**结论**：闭式核与逐步递推给出同一分布，训练时可按任意 $t$ 直接构造加噪样本。

## 习题

1. 证明 $q$ 取真实后验时定理 4.1 的等号成立，并说明实践中为什么取不到这个后验。
2. 设先验为标准正态、$M=2$，$q=\mathcal{N}(\boldsymbol{\mu},\boldsymbol{I})$ 且 $\boldsymbol{\mu}=(1,0)$。(a) 用 $D_{\mathrm{KL}}(q\|p)=\frac12(\operatorname{tr}\boldsymbol{\Sigma}+\boldsymbol{\mu}^{\mathsf T}\boldsymbol{\mu}-M-\ln\det\boldsymbol{\Sigma})$ 求 KL 值，并说明 ELBO 与对数似然差多少；(b) 取 $\beta_1=0.02$、$\beta_2=0.04$，求 $\alpha_2$ 与 $q(z_2\mid x)$ 的均值、方差，并说明 $T$ 很大时 $q(z_T\mid x)$ 为何逼近先验。

??? note "习题答案"
    **1.** $q$ 取后验 $p(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\phi})$ 时定理 4.1 中的 KL 为零，故等号成立。但这个后验按贝叶斯公式需要分母 $p(\boldsymbol{x}\mid\boldsymbol{\phi})=\int p(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{\phi})p(\boldsymbol{z})d\boldsymbol{z}$，而定义 4.1 已指出该积分不可算，所以只能用可处理的 $q$ 逼近后验，间隙一般大于零。

    **2.** (a) $\operatorname{tr}\boldsymbol{I}=2$、$\ln\det\boldsymbol{I}=0$、$\boldsymbol{\mu}^{\mathsf T}\boldsymbol{\mu}=1$，故 $D_{\mathrm{KL}}=\frac12(2+1-2-0)=0.5$；由定理 4.1，$\mathrm{ELBO}=\ln p(\boldsymbol{x}\mid\boldsymbol{\phi})-0.5$，即下界与真值差 $0.5$ nat。(b) $\alpha_1=0.98$、$\alpha_2=0.98\times0.96=0.9408$，故均值为 $\sqrt{0.9408}\,x\approx0.9699x$、方差为 $1-0.9408=0.0592$；$\alpha_T=\prod_{s=1}^{T}(1-\beta_s)$ 随 $T$ 单调降到 $0$，由定理 5.1 的闭式，均值趋于零、协方差趋于 $\boldsymbol{I}$，于是 $q(z_T\mid x)\to\mathcal{N}(0,1)$。

## 相关页面

- 本区：[机器学习](index.md)：本区四条阅读线与本页在生成研究线的位置。
- 后续：[生成模型](bishop-generative.md)：EM、ELBO 与扩散损失的完整推导，本页的 VAE 与扩散与之互为对照。
- 对照：[自编码器](autoencoders.md)：无显式概率目标的编码—解码模型，可比较潜表示的用法。
