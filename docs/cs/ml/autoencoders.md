# 自编码器

自编码器（autoencoder）把输入当作重构目标：编码器 $f$ 把 $\boldsymbol x\in\mathbb{R}^n$ 压成码 $\boldsymbol h=f(\boldsymbol x)\in\mathbb{R}^d$，解码器 $g$ 再把码还原成 $\boldsymbol r=g(\boldsymbol h)$。若网络能精确复制输入，它学不到任何结构；本页先说明欠完备约束怎样把主方向逼进码里，再依次讨论稀疏、去噪、收缩三种变体，最后把确定编码器换成条件分布，接通潜变量生成模型。

!!! tip "前置与后续"
    前置：[概率分布与推断](bishop-probabilistic.md) 的条件期望与最大似然，[奇异值分解与低秩逼近](../../math/numerical-linear-algebra/svd.md) 与[特征值问题的数值方法](../../math/numerical-linear-algebra/eigenvalue.md) 的低秩逼近与协方差谱；本区索引见[机器学习](index.md)。
    后续：[生成模型](bishop-generative.md) 用随机编码器推导变分自编码器（variational autoencoder，VAE），[深度网络的训练：正则化、优化与归一化](deep-learning-training.md) 给出小批量梯度下降与权重衰减（weight decay）。

## 1. 编码、解码与欠完备约束

训练时只使用码 $\boldsymbol h$，从不使用重构 $\boldsymbol r$；目标是「让重构接近输入，但不能太容易」。码维数是最直接的约束。

!!! abstract "定义 1.1（自编码器与欠完备）"
    设编码器 $f:\mathbb{R}^{n}\to\mathbb{R}^{d}$、解码器 $g:\mathbb{R}^{d}\to\mathbb{R}^{n}$，重构与训练目标为

    $$\boldsymbol r=g(f(\boldsymbol x)),\qquad \min_{f,g}\ \mathbb{E}_{\boldsymbol x\sim\hat p_{\text{data}}}\big[L(\boldsymbol x,\ g(f(\boldsymbol x)))\big].$$

    $L$ 罚重构与输入的差异；$f(\boldsymbol x)$ 称为**码**或表示。$d<n$ 时称**欠完备**（undercomplete），$d=n$ 时称完整，$d>n$ 时称**过完备**（overcomplete）。

欠完备的码放不下输入的全部信息，网络只能保留数据里方差最大的方向；当 $f,g$ 线性、$L$ 为平方误差时，这一点有精确结论。

!!! abstract "定理 1.1（线性欠完备自编码器学到主子空间）"
    设 $\boldsymbol x$ 已中心化，$\hat\Sigma=\mathbb{E}[\boldsymbol x\boldsymbol x^\top]$ 的特征值为 $\lambda_1\ge\cdots\ge\lambda_n$；$\boldsymbol h=\boldsymbol U\boldsymbol x$、$\boldsymbol r=\boldsymbol W\boldsymbol h$，$\boldsymbol U\in\mathbb{R}^{d\times n}$、$\boldsymbol W\in\mathbb{R}^{n\times d}$，$d<n$。则总体风险 $\mathbb{E}\|\boldsymbol x-\boldsymbol W\boldsymbol U\boldsymbol x\|^2$ 的最优解使 $\boldsymbol W\boldsymbol U$ 的列空间等于前 $d$ 个特征向量张成的子空间，最优风险为 $\sum_{i>d}\lambda_i$。

??? note "证明"
    **要证**：最优解把输入投影到前 $d$ 个主方向，残差恰为被丢弃的特征值之和。

    **已知**：令 $\boldsymbol M=\boldsymbol W\boldsymbol U$，风险可写为 $\mathrm{tr}\big((\boldsymbol I-\boldsymbol M)\hat\Sigma(\boldsymbol I-\boldsymbol M)^\top\big)$；秩不超过 $d$ 的矩阵都可写成 $\boldsymbol W\boldsymbol U$；Eckart–Young 定理给出该式在 $\mathrm{rank}\boldsymbol M\le d$ 下的最优 $\boldsymbol M=\boldsymbol V_d\boldsymbol V_d^\top$，其中 $\boldsymbol V_d$ 由前 $d$ 个特征向量组成，最小值为 $\sum_{i>d}\lambda_i$。

    **第一步（化成低秩逼近）**：$\mathrm{rank}(\boldsymbol W\boldsymbol U)\le d$，反之任何秩不超过 $d$ 的矩阵都有这种分解，因此训练线性自编码器等价于在秩不超过 $d$ 的矩阵中最小化上述风险。

    **第二步（读出最优解）**：由已知，最优 $\boldsymbol M=\boldsymbol V_d\boldsymbol V_d^\top$，风险等于 $\mathrm{tr}\hat\Sigma-\mathrm{tr}(\boldsymbol V_d^\top\hat\Sigma\boldsymbol V_d)=\sum_{i>d}\lambda_i$，正是被截掉的方差。

    **第三步（码是主坐标）**：取 $\boldsymbol U=\boldsymbol V_d^\top$、$\boldsymbol W=\boldsymbol V_d$ 即达到最优，码 $\boldsymbol h=\boldsymbol V_d^\top\boldsymbol x$ 就是前 $d$ 个主成分得分。

    **结论**：线性、欠完备与平方误差三个条件同时成立时，自编码器在重构输入的同时算出了主成分分析（principal component analysis，PCA）；把 $f,g$ 换成非线性映射，就得到 PCA 的非线性推广。$\square$

## 2. 容量、正则化与深度

容量一旦给足，欠完备的前提就失效：$d=n$ 取 $\boldsymbol W=\boldsymbol U^{-1}$、$d>n$ 取 $\boldsymbol U$ 的左逆都能精确复制。另一种限制来自损失。

!!! abstract "定义 2.1（正则化自编码器）"
    在重构项之外加入惩罚 $\Omega$：

    $$\min\ \mathbb{E}_{\boldsymbol x\sim\hat p_{\text{data}}}\big[L(\boldsymbol x,g(f(\boldsymbol x)))+\Omega(\boldsymbol h,\boldsymbol x)\big].$$

    $\Omega$ 可以是稀疏惩罚或编码函数的雅可比范数。

!!! abstract "定理 2.1（一维码可以零误差记住训练集）"
    设训练点 $\boldsymbol x^{(1)},\dots,\boldsymbol x^{(N)}$ 互不相同，码维 $d=1$。则存在编码器 $f:\mathbb{R}^{n}\to\mathbb{R}$ 与解码器 $g:\mathbb{R}\to\mathbb{R}^{n}$，使 $g(f(\boldsymbol x^{(i)}))=\boldsymbol x^{(i)}$ 对每个 $i$ 成立。

??? note "证明"
    **要证**：即使把码压到一维，也存在零误差重构全部训练点的 $f$ 与 $g$。

    **已知**：训练点两两不同，故差向量 $\boldsymbol x^{(i)}-\boldsymbol x^{(j)}$（$i\ne j$）都非零；与给定非零向量正交的方向构成过原点的超平面，有限个超平面不覆盖整个 $\mathbb{R}^n$；有限个点上的任意取值都可用分段线性函数延拓到 $\mathbb{R}$。

    **第一步（构造编码器）**：取与所有差向量都不正交的 $\boldsymbol w$，令 $f(\boldsymbol x)=\boldsymbol w^\top\boldsymbol x$。于是 $f(\boldsymbol x^{(i)})\ne f(\boldsymbol x^{(j)})$，$N$ 个训练点得到 $N$ 个互不相同的码。

    **第二步（构造解码器）**：在码值集合 $\{f(\boldsymbol x^{(1)}),\dots,f(\boldsymbol x^{(N)})\}$ 上令 $g$ 取对应原像 $\boldsymbol x^{(i)}$，其余点按已知的分段线性延拓补齐。这样的 $g$ 让每个训练点零误差。

    **结论**：容量本身不保证学到结构；一维码此时只是「索引」而非「表示」，重构误差为零却几乎不携带数据分布的信息。有效约束必须来自损失函数或架构，而不是码维数。$\square$

深度是另一条路：多层编码器能逼近输入到码的复杂映射，从而支持对码施加稀疏等约束；层数增加还能以更少参数与样本表达同一函数族。常见训法是逐层贪心预训练一串浅自编码器，再整体微调。

## 3. 稀疏自编码器

另一种阻止恒等的办法是要求码里大多数坐标为零：少数非零坐标必须承担还原输入的任务，于是它们只能描述数据集独有的统计特征。

!!! abstract "定义 3.1（稀疏自编码器）"
    在重构项之外加绝对值型稀疏惩罚：

    $$\min\ \mathbb{E}\big[L(\boldsymbol x,g(f(\boldsymbol x)))+\Omega(\boldsymbol h)\big],\qquad \Omega(\boldsymbol h)=\lambda\sum_{i}|h_i|,$$

    其中 $\boldsymbol h=f(\boldsymbol x)$，$\lambda\ge0$ 控制强度。稀疏码常作为下游分类等任务的特征。

$\Omega$ 依赖数据（依赖 $\boldsymbol h$），不能解释成参数上的先验；但它可以解释成潜变量的先验，此时整个框架是潜变量生成模型的近似最大似然。

!!! abstract "定理 3.1（拉普拉斯先验等价于绝对值惩罚）"
    设潜变量 $\boldsymbol h\in\mathbb{R}^d$ 的模型为 $p_{\text{model}}(\boldsymbol h,\boldsymbol x)=p_{\text{model}}(\boldsymbol h)p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$，取 $\lambda>0$，先验为拉普拉斯 $p_{\text{model}}(h_i)=\frac{\lambda}{2}e^{-\lambda|h_i|}$，则

    $$-\ln p_{\text{model}}(\boldsymbol h,\boldsymbol x)=-\ln p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)+\lambda\sum_i|h_i|+d\ln\frac{2}{\lambda}.$$

??? note "推导"
    **目标**：把负对数联合概率拆成「重构项 + 绝对值惩罚 + 常数」。

    **已知**：$p_{\text{model}}(\boldsymbol h)=\prod_{i}\frac{\lambda}{2}e^{-\lambda|h_i|}$；$p_{\text{model}}(\boldsymbol h,\boldsymbol x)=p_{\text{model}}(\boldsymbol h)p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$；$-\ln p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$ 是给定码还原输入的误差，$p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$ 取高斯时即平方误差。

    **第一步（分解联合对数）**：$-\ln p_{\text{model}}(\boldsymbol h,\boldsymbol x)=-\ln p_{\text{model}}(\boldsymbol h)-\ln p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$，第二项是重构误差，第一项待算。

    **第二步（代入先验）**：$-\ln p_{\text{model}}(\boldsymbol h)=\sum_i\big(\lambda|h_i|-\ln\frac{\lambda}{2}\big)=\lambda\sum_i|h_i|+d\ln\frac{2}{\lambda}$，常数只依赖 $\lambda$ 与 $d$。

    **第三步（认出惩罚）**：与第一步合并，$\lambda\sum_i|h_i|$ 正是 $\Omega(\boldsymbol h)$；常数与 $\boldsymbol h$ 无关，对优化没有影响。

    **结论**：稀疏惩罚不是事后硬加的正则项，而是「模型对潜变量有拉普拉斯先验」的直接后果；反过来，训练稀疏自编码器就是在近似训练一个潜变量生成模型。$\square$

想让码真的取零，可用修正线性单元（rectified linear unit，ReLU）作码层并配绝对值先验，从而控制表示的平均非零个数。

## 4. 去噪自编码器

第三种办法既不改惩罚也不改架构，而是改数据：先把输入污染成 $\tilde{\boldsymbol x}$，再要求网络还原干净的 $\boldsymbol x$；恒等映射不再可行。

!!! abstract "定义 4.1（去噪自编码器）"
    给定污染过程 $C(\tilde{\boldsymbol x}\mid\boldsymbol x)$，

    $$\min\ \mathbb{E}_{\boldsymbol x\sim\hat p_{\text{data}}}\mathbb{E}_{\tilde{\boldsymbol x}\sim C(\cdot\mid\boldsymbol x)}\big[L(\boldsymbol x,\ g(f(\tilde{\boldsymbol x})))\big].$$

    采样流程：取一个训练点 $\boldsymbol x$，按 $C$ 采污染样本 $\tilde{\boldsymbol x}$，再用配对 $(\boldsymbol x,\tilde{\boldsymbol x})$ 最小化重构损失；编码器确定时整个网络仍是前馈网络，用同样的小批量梯度下降即可优化。

!!! abstract "定理 4.1（高斯污染下最优重构给出得分）"
    设 $C(\tilde{\boldsymbol x}\mid\boldsymbol x)=\mathcal{N}(\tilde{\boldsymbol x};\boldsymbol x,\sigma^{2}\boldsymbol I)$、$L$ 为平方误差。则对每个 $\tilde{\boldsymbol x}$ 有

    $$g(f(\tilde{\boldsymbol x}))=\mathbb{E}[\boldsymbol x\mid\tilde{\boldsymbol x}],\qquad \frac{g(f(\tilde{\boldsymbol x}))-\tilde{\boldsymbol x}}{\sigma^{2}}=\nabla_{\tilde{\boldsymbol x}}\ln p_{\tilde{\boldsymbol x}}(\tilde{\boldsymbol x}),$$

    其中 $p_{\tilde{\boldsymbol x}}$ 是加噪后的边缘密度；$p_{\text{data}}$ 光滑时，$\sigma\to0$ 下右端趋近数据密度的得分（score）$\nabla_{\boldsymbol x}\ln p_{\text{data}}(\boldsymbol x)$。

??? note "推导"
    **目标**：先说明平方误差下的最优重构是条件均值，再把「重构减输入」认成得分。

    **已知**：固定 $\tilde{\boldsymbol x}$ 时，最小化 $\mathbb{E}[\|\boldsymbol x-\boldsymbol r\|^{2}\mid\tilde{\boldsymbol x}]$ 的解是条件期望；高斯核对 $\tilde{\boldsymbol x}$ 的梯度为 $\nabla_{\tilde{\boldsymbol x}}\mathcal{N}(\tilde{\boldsymbol x};\boldsymbol x,\sigma^{2}\boldsymbol I)=-\frac{\tilde{\boldsymbol x}-\boldsymbol x}{\sigma^{2}}\mathcal{N}(\tilde{\boldsymbol x};\boldsymbol x,\sigma^{2}\boldsymbol I)$。

    **第一步（条件均值）**：对每个 $\tilde{\boldsymbol x}$ 逐点最小化关于 $\boldsymbol r$ 的二次函数 $\mathbb{E}[\|\boldsymbol x-\boldsymbol r\|^{2}\mid\tilde{\boldsymbol x}]$，驻点给出 $\boldsymbol r=\mathbb{E}[\boldsymbol x\mid\tilde{\boldsymbol x}]$，这就是 $g(f(\tilde{\boldsymbol x}))$。

    **第二步（对密度求导）**：$p_{\tilde{\boldsymbol x}}(\tilde{\boldsymbol x})=\int p_{\text{data}}(\boldsymbol x)\mathcal{N}(\tilde{\boldsymbol x};\boldsymbol x,\sigma^{2}\boldsymbol I)\,\mathrm{d}\boldsymbol x$，用已知的梯度求导得

    $$\nabla_{\tilde{\boldsymbol x}}\ln p_{\tilde{\boldsymbol x}}(\tilde{\boldsymbol x})=\frac{1}{\sigma^{2}}\Big(\mathbb{E}[\boldsymbol x\mid\tilde{\boldsymbol x}]-\tilde{\boldsymbol x}\Big).$$

    **第三步（合起来）**：把第一步的 $\boldsymbol r=\mathbb{E}[\boldsymbol x\mid\tilde{\boldsymbol x}]$ 代入第二步即得定理等式；$p_{\text{data}}$ 光滑的极限下 $\sigma\to0$ 时加噪几乎不改分布，$g(f(\boldsymbol x))-\boldsymbol x$ 与数据密度的得分同向，长度正比于离高密度区多远。

    **结论**：训练去噪自编码器的副产品是数据分布得分场的一个估计；$\sigma$ 固定时该估计有偏（恢复的是被模糊的分布），只有 $\sigma\to0$ 且样本趋于无穷时才一致。$\square$

加噪点被拉向数据分布的高密度区域：箭头 $g(f(\tilde{\boldsymbol x}))-\tilde{\boldsymbol x}$ 指向高密度方向，在密度极大处收缩为零。

## 5. 收缩自编码器

第四种办法对导数加罚：不要求码稀疏，也不要求抗噪，只要求编码函数在训练点附近变化平缓，于是码只记录数据真正变化的方向，成为流形的局部坐标。

!!! abstract "定义 5.1（收缩自编码器）"
    把正则项换成编码函数的雅可比范数：

    $$\min\ \mathbb{E}\big[L(\boldsymbol x,g(f(\boldsymbol x)))+\Omega(\boldsymbol h,\boldsymbol x)\big],\qquad \Omega(\boldsymbol h,\boldsymbol x)=\lambda\Big\|\frac{\partial f(\boldsymbol x)}{\partial\boldsymbol x}\Big\|_{F}^{2}=\lambda\sum_{i,j}\Big(\frac{\partial h_i}{\partial x_j}\Big)^{2}.$$

    惩罚只作用在训练点上，因此允许 $f$ 在数据之间变化剧烈、只在数据附近保持平坦；这与去噪在 $\sigma\to0$ 时的极限是同一件事。

!!! abstract "定理 5.1（多层编码器的收缩惩罚）"
    设 $f(\boldsymbol x)=\boldsymbol U\phi(\boldsymbol V\boldsymbol x)$，$\phi$ 逐元素可微，$\boldsymbol V\in\mathbb{R}^{m\times n}$、$\boldsymbol U\in\mathbb{R}^{d\times m}$，记 $\boldsymbol D=\mathrm{diag}\big(\phi'(\boldsymbol V\boldsymbol x)\big)$。则

    $$\frac{\partial f(\boldsymbol x)}{\partial\boldsymbol x}=\boldsymbol U\boldsymbol D\boldsymbol V,\qquad \Omega=\lambda\|\boldsymbol U\boldsymbol D\boldsymbol V\|_{F}^{2};$$

    单层线性 $f(\boldsymbol x)=\boldsymbol U\boldsymbol x$ 时 $\Omega=\lambda\|\boldsymbol U\|_{F}^{2}$，与权重衰减重合。

??? note "推导"
    **目标**：用链式法则算出雅可比，并说明收缩惩罚与 L2 权重衰减在何处相同。

    **已知**：链式法则 $\frac{\partial(\boldsymbol A\boldsymbol y)}{\partial\boldsymbol x}=\boldsymbol A\frac{\partial\boldsymbol y}{\partial\boldsymbol x}$；$\phi$ 逐元素作用时 $\frac{\partial\phi(\boldsymbol z)}{\partial\boldsymbol z}=\mathrm{diag}\big(\phi'(\boldsymbol z)\big)$；$\|\cdot\|_{F}^{2}$ 是元素的平方和。

    **第一步（内层）**：令 $\boldsymbol z=\boldsymbol V\boldsymbol x$，由已知得 $\frac{\partial\phi(\boldsymbol z)}{\partial\boldsymbol x}=\boldsymbol D\boldsymbol V$，其中 $\boldsymbol D$ 的第 $k$ 个对角元是 $\phi'(\boldsymbol v_k^\top\boldsymbol x)$，$\boldsymbol v_k^\top$ 为 $\boldsymbol V$ 的第 $k$ 行。

    **第二步（外层）**：再乘 $\boldsymbol U$，得 $\frac{\partial f}{\partial\boldsymbol x}=\boldsymbol U\boldsymbol D\boldsymbol V$；把它的元素平方求和就是 $\Omega/\lambda$。

    **第三步（线性情形）**：若 $\phi$ 为恒等且只有一层，则 $\boldsymbol V=\boldsymbol I$、$\boldsymbol D=\boldsymbol I$，$\Omega=\lambda\|\boldsymbol U\|_{F}^{2}$，与 L2 权重衰减相同；非线性分量饱和（$\phi'\approx0$）时，该分量在惩罚里自动消失。

    **结论**：收缩惩罚在线性层上就是权重衰减，在非线性层上是按激活灵敏度加权的版本；它把「改变 $\boldsymbol h$ 的方向」压到数据真正有变化的方向上。$\square$

## 6. 随机编码器与生成模型

把确定函数 $f(\boldsymbol x)$ 放宽成条件分布 $p_{\text{encoder}}(\boldsymbol h\mid\boldsymbol x)$，自编码器就从压缩器变成推断网络；这是它与潜变量生成模型的接口。

!!! abstract "定义 6.1（随机编码器与随机解码器）"
    编码器给分布 $p_{\text{encoder}}(\boldsymbol h\mid\boldsymbol x)$，解码器给分布 $p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)$，训练目标取负对数似然的蒙特卡洛（Monte Carlo）近似：

    $$\min\ -\mathbb{E}_{\boldsymbol x\sim\hat p_{\text{data}}}\mathbb{E}_{\boldsymbol h\sim p_{\text{encoder}}(\cdot\mid\boldsymbol x)}\big[\ln p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)\big].$$

    输出形式决定损失：实数输入用线性输出单元配高斯，得平方误差；二值输入用 sigmoid 配伯努利（Bernoulli）分布；离散输入用 softmax 配类别分布。

!!! abstract "定理 6.1（潜变量模型给出相容的随机编码器与解码器）"
    设 $p_{\text{model}}(\boldsymbol h,\boldsymbol x)=p_{\text{model}}(\boldsymbol h)p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$ 是任一潜变量模型，取 $p_{\text{encoder}}(\boldsymbol h\mid\boldsymbol x)=p_{\text{model}}(\boldsymbol h\mid\boldsymbol x)$、$p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)=p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$，则二者相容，且

    $$\ln p_{\text{model}}(\boldsymbol x)=\mathbb{E}_{q}\big[\ln p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)\big]+\mathbb{E}_{q}\big[\ln p_{\text{model}}(\boldsymbol h)\big]+\mathrm{H}(q),\qquad q=p_{\text{model}}(\boldsymbol h\mid\boldsymbol x),$$

    其中 $\mathrm{H}(q)$ 是 $q$ 的熵。

??? note "推导"
    **目标**：把边缘对数似然写成「重构项 + 潜变量先验项 + 熵」，并说明这两个分布来自同一个联合分布。

    **已知**：$p_{\text{model}}(\boldsymbol h\mid\boldsymbol x)=p_{\text{model}}(\boldsymbol h,\boldsymbol x)/p_{\text{model}}(\boldsymbol x)$；$p_{\text{model}}(\boldsymbol x)=\sum_{\boldsymbol h}p_{\text{model}}(\boldsymbol h,\boldsymbol x)$；对任意 $q$，$\ln p(\boldsymbol x)=\mathbb{E}_{q}\big[\ln\frac{p(\boldsymbol x,\boldsymbol h)}{q(\boldsymbol h)}\big]+\mathrm{KL}\big(q\|p(\boldsymbol h\mid\boldsymbol x)\big)$，后一项是 Kullback–Leibler（KL）散度，非负。

    **第一步（取后验时 KL 为零）**：令 $q=p_{\text{model}}(\boldsymbol h\mid\boldsymbol x)$，则 KL 项为零；又 $\mathbb{E}_{q}[\ln\frac1{q}]=\mathrm{H}(q)$，故 $\ln p_{\text{model}}(\boldsymbol x)=\mathbb{E}_{q}\big[\ln p_{\text{model}}(\boldsymbol h,\boldsymbol x)\big]+\mathrm{H}(q)$。

    **第二步（拆联合分布）**：把联合分布拆成 $p_{\text{model}}(\boldsymbol h)p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$，期望相应拆成 $\mathbb{E}_q[\ln p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)]+\mathbb{E}_q[\ln p_{\text{model}}(\boldsymbol h)]$，即得定理。

    **第三步（说明相容）**：两个分布都出自同一个联合分布：$p_{\text{encoder}}(\boldsymbol h\mid\boldsymbol x)$ 是给定 $\boldsymbol x$ 时 $\boldsymbol h$ 的条件分布，$p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)$ 是给定 $\boldsymbol h$ 的生成分布，与 $p_{\text{model}}(\boldsymbol h)$ 配合可还原 $p_{\text{model}}(\boldsymbol h,\boldsymbol x)$；反之若编码器与解码器各自独立参数化，一般不存在共同的联合分布。

    **结论**：任一潜变量模型都自带一对随机编码器与解码器，其边缘对数似然等于「重构项 + 潜变量先验项 + 后验熵」；自编码器与生成模型的差别只在是否要求这对分布来自同一个联合分布。$\square$

变分自编码器正是这样做的：它训练近似最大似然而不是复制输入，因此高容量的过完备编码也有用——编码解释了数据，而非搬运了输入。

## 例题

!!! example "例 1.1（线性欠完备自编码器复现 PCA）"
    二维数据协方差 $\hat\Sigma=\mathrm{diag}(4,1)$，码维 $d=1$，$f,g$ 线性，$L$ 为平方误差。求最优的 $\boldsymbol U,\boldsymbol W$ 与最小风险，并说明选错子空间要付多少代价。

??? note "解答"
    **求解**：最优子空间、最小风险与选错子空间的代价。

    由定理 1.1，最优子空间是最大特征值 $4$ 对应的方向 $(1,0)^\top$。取 $\boldsymbol U=(1,0)$、$\boldsymbol W=(1,0)^\top$，则 $\boldsymbol h=x_1$、$\boldsymbol r=(x_1,0)^\top$，风险 $\mathbb{E}[x_2^2]=\lambda_2=1$，正好等于被丢弃的特征值。

    若误取 $(0,1)^\top$，则 $\boldsymbol r=(0,x_2)^\top$，风险 $\mathbb{E}[x_1^2]=4$：同一个码维，子空间选错让误差变成四倍。另外 $\boldsymbol U$ 与 $\boldsymbol W$ 都不唯一（$c\boldsymbol U$ 配 $\boldsymbol W/c$ 给出同一风险），唯一的是子空间。

!!! example "例 4.1（高斯污染下的重构与得分）"
    数据为 $\mathcal{N}(0,1)$，污染方差 $\sigma^{2}=0.25$，观测到 $\tilde{\boldsymbol x}=0.5$。求最优重构、该点的得分与向量场 $\boldsymbol r-\tilde{\boldsymbol x}$。

??? note "解答"
    **求解**：最优重构、得分与向量场。

    加噪后的密度是 $\mathcal{N}(0,\,1.25)$，得分 $\nabla_{\tilde{\boldsymbol x}}\ln p_{\tilde{\boldsymbol x}}(\tilde{\boldsymbol x})=-\tilde{\boldsymbol x}/1.25=-0.4$。

    条件均值为 $\dfrac{\tilde{\boldsymbol x}}{1+\sigma^{2}}=\dfrac{0.5}{1.25}=0.4$，由定理 4.1，

    $$\frac{0.4-0.5}{0.25}=-0.4,$$

    与得分一致。向量场朝 $0$ 收拢，长度随 $|\tilde{\boldsymbol x}|$ 增大，在 $\tilde{\boldsymbol x}=0$ 处收缩为零。

## 习题

1. 设二维协方差 $\hat\Sigma=\begin{pmatrix}2&1\\1&2\end{pmatrix}$、$d=1$，求主子空间方向与最小风险；若把码维提到 $d=2$，风险是多少，这说明什么？
2. 数据在 $\{-1,+1\}$ 上等概率取值，污染为 $\mathcal{N}(0,\sigma^{2})$。求最优重构函数 $g(f(\tilde{\boldsymbol x}))$，并解释 $\tilde{\boldsymbol x}=0$ 处向量场为何为零。

??? note "习题答案"
    **1.** 特征值为 $3$ 与 $1$，特征向量 $(1,1)^\top/\sqrt2$ 与 $(1,-1)^\top/\sqrt2$；主子空间沿 $(1,1)$，最小风险 $=\lambda_2=1$。$d=2$ 时 $\boldsymbol W\boldsymbol U$ 可取可逆矩阵，风险为 $0$，但码不再压缩，也就没学到低维结构——「零风险」与「有用」是两件事。

    **2.** 由定理 4.1，$g(f(\tilde{\boldsymbol x}))=\mathbb{E}[x\mid\tilde{\boldsymbol x}]$。先算对数几率：$\ln\frac{p(\tilde{\boldsymbol x}\mid1)}{p(\tilde{\boldsymbol x}\mid-1)}=\frac{(\tilde{\boldsymbol x}+1)^2-(\tilde{\boldsymbol x}-1)^2}{2\sigma^{2}}=\frac{2\tilde{\boldsymbol x}}{\sigma^{2}}$，故 $P(x=1\mid\tilde{\boldsymbol x})=1/\big(1+e^{-2\tilde{\boldsymbol x}/\sigma^{2}}\big)$，条件均值为 $\tanh(\tilde{\boldsymbol x}/\sigma^{2})$。$\tilde{\boldsymbol x}=0$ 时两团概率相等、条件均值为零，向量场 $0-0=0$：这里是两团高密度之间的低密度谷底，得分恰为零。

## 相关页面

- [奇异值分解与低秩逼近](../../math/numerical-linear-algebra/svd.md)：Eckart–Young 低秩逼近，第 1 节的线性自编码器就是它的网络版。
- [生成模型](bishop-generative.md)：变分自编码器与扩散模型，第 6 节的潜变量视角在那里展开。
- [机器学习](index.md)：本区全部页面的阅读顺序。
