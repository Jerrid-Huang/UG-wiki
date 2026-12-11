# 自编码器

自编码器把输入当作自己的目标：编码器 $f$ 把 $\boldsymbol x$ 压成码 $\boldsymbol h$，解码器 $g$ 再把 $\boldsymbol h$ 还原成重构 $\boldsymbol r=g(f(\boldsymbol x))$，训练时只要求 $\boldsymbol r$ 接近 $\boldsymbol x$。如果它真能处处还原，就没有任何用处——设计的核心是**让它还原得不完美**，只对像训练数据那样的输入还原得好。这一页讲这个「故意做不好」的约束如何把有用的结构逼进码里，以及它怎样通向生成模型。

!!! tip "前置与后续"
    前置：[概率分布与推断](bishop-probabilistic.md) 的条件期望与最大似然，[奇异值分解](../math/numerical-linear-algebra/svd.md) 与[特征值](../math/numerical-linear-algebra/eigenvalue.md) 的低秩逼近与谱。后续：把编码器当作潜变量模型的推断网络，见[生成模型](bishop-generative.md)；训练细节见[深度网络的训练](deep-learning-training.md)。

## 1. 编码、解码与欠完备约束

把输入复制成输出本身没有信息量，收获在中间那层：我们从不使用解码器的输出，而是使用码 $\boldsymbol h$。所以训练目标是一句有点别扭的话——让网络学会复制，但复制得不够好。

!!! abstract "定义 1.1（自编码器）"
    设编码器 $f:\mathbb{R}^{n}\to\mathbb{R}^{d}$、解码器 $g:\mathbb{R}^{d}\to\mathbb{R}^{n}$，重构与训练目标为

    $$\boldsymbol r=g(f(\boldsymbol x)),\qquad \min_{f,g}\ \mathbb{E}_{\boldsymbol x\sim\hat p_{\text{data}}}\big[L(\boldsymbol x,\ g(f(\boldsymbol x)))\big].$$

    $L$ 罚重构与输入的差异，常用均方误差；$f(\boldsymbol x)$ 称为**码**或表示，$d$ 称为码维数。

!!! abstract "定义 1.2（欠完备、完整与过完备）"
    比较码维数与输入维数：$d<n$ 时称**欠完备**（undercomplete），$d=n$ 时称**完整**，$d>n$ 时称**过完备**（overcomplete）。欠完备的码放不下输入的全部信息，网络只能保留数据里最显著的结构。

当 $f,g$ 都线性、$L$ 为均方误差时，「最显著」有精确含义：它就是 PCA 的主子空间。

!!! abstract "定理 1.1（线性欠完备自编码器学到主子空间）"
    设 $\boldsymbol x$ 已中心化，协方差 $\hat\Sigma=\mathbb{E}[\boldsymbol x\boldsymbol x^\top]$ 的特征值为 $\lambda_1\ge\cdots\ge\lambda_n$；编码与解码均为线性，$\boldsymbol h=\boldsymbol U\boldsymbol x$、$\boldsymbol r=\boldsymbol W\boldsymbol h$，$\boldsymbol U\in\mathbb{R}^{d\times n}$、$\boldsymbol W\in\mathbb{R}^{n\times d}$，$d<n$。则总体风险 $\mathbb{E}\|\boldsymbol x-\boldsymbol W\boldsymbol U\boldsymbol x\|^2$ 的最优解使 $\boldsymbol W\boldsymbol U$ 的列空间等于前 $d$ 个特征向量张成的子空间，最优风险为 $\sum_{i>d}\lambda_i$。

??? note "证明"
    **要证**：最优解把输入投影到前 $d$ 个主方向，残差恰为被丢弃的特征值之和。

    **已知**：(1) 风险可写成 $\mathrm{tr}\big((\boldsymbol I-\boldsymbol M)\hat\Sigma(\boldsymbol I-\boldsymbol M)^\top\big)$，其中 $\boldsymbol M=\boldsymbol W\boldsymbol U$；(2) 每个秩不超过 $d$ 的矩阵都能写成这样的 $\boldsymbol W\boldsymbol U$；(3) Eckart–Young 定理：$\min_{\mathrm{rank}\boldsymbol M\le d}\mathrm{tr}\big((\boldsymbol I-\boldsymbol M)\hat\Sigma(\boldsymbol I-\boldsymbol M)^\top\big)=\sum_{i>d}\lambda_i$，且最优 $\boldsymbol M$ 是到前 $d$ 个特征向量的正交投影。

    **第一步（把网络化成低秩逼近）**：$\boldsymbol h=\boldsymbol U\boldsymbol x$ 把数据压到 $d$ 维，$\boldsymbol W$ 再送回 $n$ 维，故 $\mathrm{rank}(\boldsymbol W\boldsymbol U)\le d$；反之任何秩不超过 $d$ 的矩阵都有这种分解。于是「训练线性自编码器」与「在秩不超过 $d$ 的矩阵里找最优」是同一个问题。

    **第二步（读出最优解）**：由已知 (3)，最优 $\boldsymbol M=\boldsymbol V_d\boldsymbol V_d^\top$，$\boldsymbol V_d$ 由前 $d$ 个特征向量组成；代入风险得 $\mathrm{tr}\hat\Sigma-\mathrm{tr}(\boldsymbol V_d^\top\hat\Sigma\boldsymbol V_d)=\sum_{i>d}\lambda_i$，正是被截掉的那部分方差。

    **第三步（码就是主坐标）**：取 $\boldsymbol U=\boldsymbol V_d^\top$、$\boldsymbol W=\boldsymbol V_d$ 即达到最优，码 $\boldsymbol h=\boldsymbol V_d^\top\boldsymbol x$ 就是前 $d$ 个主成分得分；若换成别的 $d$ 维子空间，Ky Fan 最大原理给出更小的 $\mathrm{tr}(\boldsymbol V_d^\top\hat\Sigma\boldsymbol V_d)$，风险只会更大。

    **结论**：线性、欠完备、平方误差三个条件凑齐时，网络在「还原输入」这个副业里顺手算出了 PCA；把 $f,g$ 换成非线性映射，得到的就是 PCA 的非线性推广。$\square$

## 2. 表示能力、容量与深度

上一节的结论依赖一个隐含前提：容量不够，网络不得不压缩。容量一旦给足，前提就崩了——完整情形取 $\boldsymbol W=\boldsymbol U^{-1}$ 即可精确复制；过完备情形取 $\boldsymbol U$ 的左逆同样精确复制，两个方向都没有学到任何关于数据分布的信息。

!!! abstract "定义 2.1（正则化自编码器）"
    除了用架构限制容量，也可以改为在损失里罚别的性质：

    $$\min\ \mathbb{E}_{\boldsymbol x\sim\hat p_{\text{data}}}\big[L(\boldsymbol x,g(f(\boldsymbol x)))+\Omega(\boldsymbol h,\boldsymbol x)\big].$$

    $\Omega$ 鼓励的性质包括表示的稀疏性、表示导数小、对噪声或缺失输入鲁棒。这样即使自编码器非线性且过完备，只要容量还不足以让它学出平凡的恒等，它仍能学到关于数据分布的有用信息。

!!! abstract "定理 2.1（一维码可以零误差记住训练集）"
    设训练点 $\boldsymbol x^{(1)},\dots,\boldsymbol x^{(N)}$ 互不相同，码维 $d=1$。则存在编码器 $f:\mathbb{R}^{n}\to\mathbb{R}$ 与解码器 $g:\mathbb{R}\to\mathbb{R}^{n}$，使 $g(f(\boldsymbol x^{(i)}))=\boldsymbol x^{(i)}$ 对每个 $i$ 成立。

??? note "证明"
    **要证**：即使把码压到一维，也存在零误差重构全部训练点的 $f$ 与 $g$。

    **已知**：(1) 训练点两两不同，故差向量 $\boldsymbol x^{(i)}-\boldsymbol x^{(j)}$（$i\ne j$）都非零；(2) 与某个给定非零向量正交的方向集是过原点的超平面，有限个超平面并不覆盖整个空间；(3) 有限个点上的任意取值都可以用分段线性函数延拓到 $\mathbb{R}$。

    **第一步（构造编码器）**：取 $\boldsymbol w$ 与所有差向量都不正交（由已知 (1)(2) 这样的 $\boldsymbol w$ 存在），令 $f(\boldsymbol x)=\boldsymbol w^\top\boldsymbol x$。于是 $f(\boldsymbol x^{(i)})\ne f(\boldsymbol x^{(j)})$，$N$ 个训练点得到 $N$ 个互不相同的码。

    **第二步（构造解码器）**：在码值集合 $\{f(\boldsymbol x^{(1)}),\dots,f(\boldsymbol x^{(N)})\}$ 上令 $g$ 取对应原像 $\boldsymbol x^{(i)}$，其余点按已知 (3) 延拓。这样的 $g$ 让每个训练点零误差。

    **结论**：容量本身不保证学到结构；一维码此时只是「索引」而非「表示」，重构误差为零却几乎不携带数据分布的信息。真正的约束必须来自损失函数或架构，而不是码维数。$\square$

这就解释了正则化自编码器为何值得存在：它不靠把网络做小，而靠把「复制」换成「复制之外还要满足某个性质」。深度是另一条路。单隐层的编码器能任意好地逼近恒等，但从输入到码的映射是浅的，无法对它施加「码要稀疏」这类任意约束；给编码器内部再加一层，它就能逼近输入到码的任意映射。深度还能让某些函数族以指数级更少的参数与样本被表达，实验上深层自编码器的压缩也明显优于浅层与线性版本；常见训法是逐层贪心预训练，把一串浅自编码器叠起来再整体微调。

## 3. 稀疏自编码器

另一种阻止恒等的办法是要求码里大多数坐标为零：少数非零坐标必须承担还原输入的任务，于是它们只能去描述数据集独有的统计特征，而不是原样搬运输入。

!!! abstract "定义 3.1（稀疏自编码器）"
    在重构项之外加一个稀疏惩罚 $\Omega(\boldsymbol h)$：

    $$\min\ \mathbb{E}\big[L(\boldsymbol x,g(f(\boldsymbol x)))+\Omega(\boldsymbol h)\big],\qquad \Omega(\boldsymbol h)=\lambda\sum_{i}|h_i|.$$

    其中 $\boldsymbol h=f(\boldsymbol x)$ 是码层输出，$\lambda\ge0$ 控制强度。稀疏码通常用于为下游任务（如分类）提供特征。

$\Omega$ 看起来像权重衰减那样的正则项，但它依赖数据（依赖 $\boldsymbol h$），所以不能解释成参数上的先验。换一个角度，把它看成隐变量的先验，整个框架就成了对潜变量生成模型的近似最大似然。

!!! abstract "定理 3.1（拉普拉斯先验等价于绝对值惩罚）"
    设潜变量模型 $p_{\text{model}}(\boldsymbol h,\boldsymbol x)=p_{\text{model}}(\boldsymbol h)p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$，先验取拉普拉斯 $p_{\text{model}}(h_i)=\frac{\lambda}{2}e^{-\lambda|h_i|}$，则

    $$-\ln p_{\text{model}}(\boldsymbol h,\boldsymbol x)=-\ln p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)+\lambda\sum_i|h_i|+d\ln\frac{2}{\lambda}.$$

??? note "推导"
    **目标**：把负对数联合概率拆成「重构项 + 绝对值惩罚 + 常数」。

    **已知**：(1) $p_{\text{model}}(\boldsymbol h)=\prod_{i}\frac{\lambda}{2}e^{-\lambda|h_i|}$；(2) $p_{\text{model}}(\boldsymbol h,\boldsymbol x)=p_{\text{model}}(\boldsymbol h)p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$；(3) $-\ln p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$ 就是「给定码还原输入」的误差，$p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$ 取高斯时即平方误差。

    **第一步（分解联合对数）**：由已知 (2) 有 $-\ln p(\boldsymbol h,\boldsymbol x)=-\ln p(\boldsymbol h)-\ln p(\boldsymbol x\mid\boldsymbol h)$，第二项是重构误差，第一项待算。

    **第二步（代入拉普拉斯先验）**：由已知 (1)，$-\ln p(\boldsymbol h)=\sum_i\big(\lambda|h_i|-\ln\frac{\lambda}{2}\big)=\lambda\sum_i|h_i|+d\ln\frac{2}{\lambda}$，常数项只依赖 $\lambda$ 与 $d$。

    **第三步（认出惩罚）**：与第一步合并，$\lambda\sum_i|h_i|$ 正是绝对值型稀疏惩罚 $\Omega(\boldsymbol h)$；常数项与 $\boldsymbol h$ 无关，对优化没有影响，可以丢弃。

    **结论**：稀疏惩罚不是事后硬加的正则项，而是「模型对隐变量有拉普拉斯先验」的直接后果；反过来，训练稀疏自编码器就是在近似训练一个有潜变量的生成模型。$\square$

这个视角给出两点收获：特征之所以有用，是因为它们描述了能解释输入的潜变量；实践中想让码真的取零，可以用 ReLU 作码层并配绝对值先验，从而间接控制表示中的平均非零个数。

## 4. 去噪自编码器

更彻底的做法是既不改惩罚也不改架构，而是改数据：先把输入污染成 $\tilde{\boldsymbol x}$，再要求网络还原干净的 $\boldsymbol x$。要完成这件事，网络必须学会去掉污染，恒等映射不再是可行的偷懒方案。

!!! abstract "定义 4.1（去噪自编码器）"
    给定污染过程 $C(\tilde{\boldsymbol x}\mid\boldsymbol x)$，

    $$\min\ \mathbb{E}_{\boldsymbol x\sim\hat p_{\text{data}}}\mathbb{E}_{\tilde{\boldsymbol x}\sim C(\cdot\mid\boldsymbol x)}\big[L(\boldsymbol x,\ g(f(\tilde{\boldsymbol x})))\big].$$

    采样流程：取一个训练点 $\boldsymbol x$；按 $C$ 采污染样本 $\tilde{\boldsymbol x}$；用配对 $(\boldsymbol x,\tilde{\boldsymbol x})$ 训练重构分布 $p_{\text{reconstruct}}(\boldsymbol x\mid\tilde{\boldsymbol x})=p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)$，其中 $\boldsymbol h=f(\tilde{\boldsymbol x})$。编码器确定时整个网络仍是前馈网络，用同样的小批量梯度下降即可。

去噪训练迫使 $f,g$ 隐式地学到 $p_{\text{data}}$ 的结构；这一点可以精确到一个梯度场。

!!! abstract "定理 4.1（高斯污染下最优重构给出得分）"
    设 $C(\tilde{\boldsymbol x}\mid\boldsymbol x)=\mathcal{N}(\tilde{\boldsymbol x};\boldsymbol x,\sigma^{2}\boldsymbol I)$、$L$ 为平方误差，$p_{\text{data}}$ 光滑。则对每个 $\tilde{\boldsymbol x}$ 有

    $$g(f(\tilde{\boldsymbol x}))=\mathbb{E}[\boldsymbol x\mid\tilde{\boldsymbol x}],\qquad \frac{g(f(\tilde{\boldsymbol x}))-\tilde{\boldsymbol x}}{\sigma^{2}}=\nabla_{\tilde{\boldsymbol x}}\ln p_{\tilde{\boldsymbol x}}(\tilde{\boldsymbol x}),$$

    其中 $p_{\tilde{\boldsymbol x}}$ 是加噪后的边缘密度；$\sigma\to0$ 时它趋近 $p_{\text{data}}$，右端趋近数据密度的得分 $\nabla_{\boldsymbol x}\ln p_{\text{data}}(\boldsymbol x)$。

??? note "推导"
    **目标**：先说明平方误差下的最优重构是条件均值，再把「重构减输入」认成得分。

    **已知**：(1) 固定 $\tilde{\boldsymbol x}$ 时，关于 $\boldsymbol r$ 最小化 $\mathbb{E}[\|\boldsymbol x-\boldsymbol r\|^{2}\mid\tilde{\boldsymbol x}]$ 的解是条件期望；(2) 高斯核对 $\tilde{\boldsymbol x}$ 的梯度为 $\nabla_{\tilde{\boldsymbol x}}\mathcal{N}(\tilde{\boldsymbol x};\boldsymbol x,\sigma^{2}\boldsymbol I)=-\frac{\tilde{\boldsymbol x}-\boldsymbol x}{\sigma^{2}}\mathcal{N}(\tilde{\boldsymbol x};\boldsymbol x,\sigma^{2}\boldsymbol I)$。

    **第一步（条件均值）**：对每个 $\tilde{\boldsymbol x}$ 逐点最小化 $\mathbb{E}[\|\boldsymbol x-\boldsymbol r\|^{2}\mid\tilde{\boldsymbol x}]$，它是 $\boldsymbol r$ 的二次函数，驻点给出 $\boldsymbol r=\mathbb{E}[\boldsymbol x\mid\tilde{\boldsymbol x}]$，这就是 $g(f(\tilde{\boldsymbol x}))$。

    **第二步（对密度求导）**：$p_{\tilde{\boldsymbol x}}(\tilde{\boldsymbol x})=\int p_{\text{data}}(\boldsymbol x)\mathcal{N}(\tilde{\boldsymbol x};\boldsymbol x,\sigma^{2}\boldsymbol I)\,\mathrm{d}\boldsymbol x$，用已知 (2) 求梯度得

    $$\nabla_{\tilde{\boldsymbol x}}\ln p_{\tilde{\boldsymbol x}}(\tilde{\boldsymbol x})=\frac{1}{\sigma^{2}}\Big(\mathbb{E}[\boldsymbol x\mid\tilde{\boldsymbol x}]-\tilde{\boldsymbol x}\Big),$$

    即「条件均值减观测」再除以噪声方差。

    **第三步（合起来）**：把第一步的 $\boldsymbol r=\mathbb{E}[\boldsymbol x\mid\tilde{\boldsymbol x}]$ 代进第二步，即得定理中的等式。$\sigma\to0$ 时加噪几乎不改分布，于是 $g(f(\boldsymbol x))-\boldsymbol x$ 与数据密度的梯度同向，长度正比于离高密度区多远。

    **结论**：训练去噪自编码器的副产品是数据分布得分场的一个估计；$\sigma$ 固定时该估计有偏（恢复的是被模糊的分布），只有 $\sigma\to0$ 且样本趋于无穷时才一致。$\square$

这张图像也是理解流形的入口：数据聚在低维流形附近，污染圆盘内的点要被映回流形，箭头 $g(f(\tilde{\boldsymbol x}))-\tilde{\boldsymbol x}$ 指向流形上最近的高密度点，而在密度极大处箭头收缩为零。

## 5. 收缩自编码器与深度结构

第三种办法是对导数加罚：不要求码稀疏，也不要求抗噪，只要求编码函数在训练点附近变化平缓。

!!! abstract "定义 5.1（收缩自编码器）"
    把正则项换成编码函数的雅可比范数：

    $$\min\ \mathbb{E}\big[L(\boldsymbol x,g(f(\boldsymbol x)))+\Omega(\boldsymbol h,\boldsymbol x)\big],\qquad \Omega(\boldsymbol h,\boldsymbol x)=\lambda\Big\|\frac{\partial f(\boldsymbol x)}{\partial\boldsymbol x}\Big\|_{F}^{2}=\lambda\sum_{i,j}\Big(\frac{\partial h_i}{\partial x_j}\Big)^{2}.$$

    该惩罚只作用在训练点上，所以它允许 $f$ 在数据之间变化剧烈，只在数据附近保持平坦——码于是只能记录数据真正变化的那几个方向，成为流形的局部坐标。这与去噪在 $\sigma\to0$ 时的极限是同一件事。

!!! abstract "定理 5.1（多层编码器的收缩惩罚）"
    设 $f(\boldsymbol x)=\boldsymbol U\phi(\boldsymbol V\boldsymbol x)$，$\phi$ 逐元素可微，$\boldsymbol V\in\mathbb{R}^{m\times n}$、$\boldsymbol U\in\mathbb{R}^{d\times m}$，记 $\boldsymbol D=\mathrm{diag}\big(\phi'(\boldsymbol V\boldsymbol x)\big)$。则

    $$\frac{\partial f(\boldsymbol x)}{\partial\boldsymbol x}=\boldsymbol U\boldsymbol D\boldsymbol V,\qquad \Omega=\lambda\|\boldsymbol U\boldsymbol D\boldsymbol V\|_{F}^{2};$$

    单层线性 $f(\boldsymbol x)=\boldsymbol U\boldsymbol x$ 时 $\Omega=\lambda\|\boldsymbol U\|_{F}^{2}$，与权重衰减重合。

??? note "推导"
    **目标**：用链式法则算出雅可比，并说明收缩惩罚与 L2 权重衰减在何处相同、何处不同。

    **已知**：(1) 链式法则 $\frac{\partial(\boldsymbol A\boldsymbol y)}{\partial\boldsymbol x}=\boldsymbol A\frac{\partial\boldsymbol y}{\partial\boldsymbol x}$；(2) $\phi$ 逐元素作用时 $\frac{\partial\phi(\boldsymbol z)}{\partial\boldsymbol z}=\mathrm{diag}\big(\phi'(\boldsymbol z)\big)$；(3) $\|\cdot\|_{F}^{2}$ 是元素的平方和。

    **第一步（内层）**：令 $\boldsymbol z=\boldsymbol V\boldsymbol x$，由已知 (2) 得 $\frac{\partial\phi(\boldsymbol z)}{\partial\boldsymbol x}=\boldsymbol D\boldsymbol V$，其中 $\boldsymbol D$ 的第 $k$ 个对角元是 $\phi'(\boldsymbol v_k^\top\boldsymbol x)$。

    **第二步（外层）**：再乘 $\boldsymbol U$，由已知 (1) 得 $\frac{\partial f}{\partial\boldsymbol x}=\boldsymbol U\boldsymbol D\boldsymbol V$；由已知 (3)，把它的元素平方求和就是 $\Omega/\lambda$。

    **第三步（两个极端）**：若 $\phi$ 为恒等且只有一层，则 $\boldsymbol V=\boldsymbol I$、$\boldsymbol D=\boldsymbol I$，$\Omega=\lambda\|\boldsymbol U\|_{F}^{2}$，与权重衰减完全相同；若有非线性且某分量饱和（$\phi'\approx0$），该分量的权重在惩罚里自动消失，惩罚因而是按激活灵敏度加权的。

    **结论**：收缩惩罚在线性层上就是权重衰减，在非线性层上是数据相关的加权版本；它把「改变 $\boldsymbol h$ 的方向」压到数据真正有变化的方向上。$\square$

深度自编码器把编码器与解码器各自做成多层前馈网络。这带来两重好处：深度带来的表达效率与样本效率在编码器、解码器上各算一遍；而且编码器足够深时，我们才能真正施加「码要稀疏」这类约束。训练上常用逐层贪心预训练，再对整体目标微调。

## 6. 随机编码器与生成模型

把确定函数 $f(\boldsymbol x)$ 放宽成一个条件分布 $p_{\text{encoder}}(\boldsymbol h\mid\boldsymbol x)$，自编码器就从压缩器变成了推断网络。这是它与潜变量生成模型的接口。

!!! abstract "定义 6.1（随机编码器与随机解码器）"
    编码器给分布 $p_{\text{encoder}}(\boldsymbol h\mid\boldsymbol x)$，解码器给分布 $p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)$，训练目标取负对数似然的蒙特卡洛近似：

    $$\min\ -\mathbb{E}_{\boldsymbol x\sim\hat p_{\text{data}}}\mathbb{E}_{\boldsymbol h\sim p_{\text{encoder}}(\cdot\mid\boldsymbol x)}\big[\ln p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)\big].$$

    输出的具体形式决定损失：实数输入用线性输出单元配高斯，得平方误差；二值输入用 sigmoid 配伯努利；离散输入用 softmax。

!!! abstract "定理 6.1（潜变量模型给出相容的随机编码器与解码器）"
    设 $p_{\text{model}}(\boldsymbol h,\boldsymbol x)$ 是任一潜变量模型，取 $p_{\text{encoder}}(\boldsymbol h\mid\boldsymbol x)=p_{\text{model}}(\boldsymbol h\mid\boldsymbol x)$、$p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)=p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$，则二者是同一联合分布的相容条件分布，且

    $$\ln p_{\text{model}}(\boldsymbol x)=\mathbb{E}_{q}\big[\ln p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)\big]+\mathbb{E}_{q}\big[\ln p_{\text{model}}(\boldsymbol h)\big]+\mathrm{H}(q),\qquad q=p_{\text{model}}(\boldsymbol h\mid\boldsymbol x),$$

    其中 $\mathrm{H}(q)$ 是 $q$ 的熵。

??? note "推导"
    **目标**：把边缘对数似然写成「重构项 + 隐先验项 + 熵」，并说明这两个分布来自同一个联合分布。

    **已知**：(1) 条件分布由联合分布定义：$p_{\text{model}}(\boldsymbol h\mid\boldsymbol x)=p_{\text{model}}(\boldsymbol h,\boldsymbol x)/p_{\text{model}}(\boldsymbol x)$；(2) $p_{\text{model}}(\boldsymbol x)=\sum_{\boldsymbol h}p_{\text{model}}(\boldsymbol h,\boldsymbol x)$；(3) 对任意 $q$，$\ln p(\boldsymbol x)=\mathbb{E}_{q}\big[\ln\frac{p(\boldsymbol x,\boldsymbol h)}{q(\boldsymbol h)}\big]+\mathrm{KL}\big(q\|p(\boldsymbol h\mid\boldsymbol x)\big)$，后一项非负。

    **第一步（取后验时 KL 为零）**：令 $q=p_{\text{model}}(\boldsymbol h\mid\boldsymbol x)$，由已知 (3) 知 KL 项为零，$\mathbb{E}_{q}[\ln\frac1{q}]=\mathrm{H}(q)$，故 $\ln p_{\text{model}}(\boldsymbol x)=\mathbb{E}_{q}\big[\ln p_{\text{model}}(\boldsymbol h,\boldsymbol x)\big]+\mathrm{H}(q)$。

    **第二步（拆联合分布）**：$p_{\text{model}}(\boldsymbol h,\boldsymbol x)=p_{\text{model}}(\boldsymbol h)p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$，代入上式，把期望拆成 $\mathbb{E}_q[\ln p_{\text{decoder}}(\boldsymbol x\mid\boldsymbol h)]+\mathbb{E}_q[\ln p_{\text{model}}(\boldsymbol h)]$。

    **第三步（说明相容）**：两个分布都出自同一个 $p_{\text{model}}(\boldsymbol h,\boldsymbol x)$，故乘积 $p_{\text{model}}(\boldsymbol h)p_{\text{model}}(\boldsymbol x\mid\boldsymbol h)$ 对 $\boldsymbol h$ 求和归一；反之若编码器与解码器各自独立参数化，一般不存在共同的联合分布，只有在容量与样本足够时去噪训练才渐近地让它们相容。

    **结论**：任一潜变量模型都自带一对随机编码器与解码器，其边缘对数似然等于「重构项 + 隐先验项 + 后验熵」；自编码器与生成模型的差别只在是否要求这对分布来自同一个联合分布。$\square$

变分自编码器与生成随机网络正是这样做的：它们训练的是近似最大似然而不是复制输入，所以不需要额外的正则项就能让高容量的过完备编码变得有用——编码有用是因为它解释了数据，而不是因为它把输入搬运了一遍。

## 例题

!!! example "例 1.1（线性欠完备自编码器复现 PCA）"
    二维数据协方差 $\hat\Sigma=\mathrm{diag}(4,1)$，码维 $d=1$，$f,g$ 线性，$L$ 为平方误差。求最优的 $\boldsymbol U,\boldsymbol W$ 与最小风险，并说明选错子空间要付多少代价。

??? note "解答"
    由定理 1.1，最优子空间是最大特征值 $4$ 对应的方向 $(1,0)^\top$。取 $\boldsymbol U=(1,0)$、$\boldsymbol W=(1,0)^\top$，则 $\boldsymbol h=x_1$、$\boldsymbol r=(x_1,0)^\top$，风险 $\mathbb{E}[x_2^2]=\lambda_2=1$，正好等于被丢弃的特征值。

    若误取 $(0,1)^\top$，则 $\boldsymbol r=(0,x_2)^\top$，风险 $\mathbb{E}[x_1^2]=4$：同样一个码维，子空间选错让误差翻四倍。另外 $\boldsymbol U$ 与 $\boldsymbol W$ 都不唯一（$c\boldsymbol U$ 配 $\boldsymbol W/c$ 给出同一风险），唯一的是子空间。

!!! example "例 3.1（拉普拉斯先验下的软阈值）"
    一维码，重构项为 $(h-3)^2$，惩罚 $\lambda|h|$。分别取 $\lambda=1$ 与 $\lambda=6$ 求最优 $h$，并说明码何时被完全压成零。

??? note "解答"
    $h>0$ 时目标为 $(h-3)^2+\lambda h$，驻点方程 $2(h-3)+\lambda=0$ 给出 $h=3-\lambda/2$。

    $\lambda=1$：$h=2.5$，目标值 $0.25+2.5=2.75$；无惩罚时 $h=3$，可见惩罚把码拉向零。

    $\lambda=6$：驻点 $h=0$ 落在边界上，此时次梯度为 $-6+[-6,6]$（含 $0$），故 $h=0$ 是最优点，目标值 $9$；$\lambda>6$ 时同理。合并两种情形即软阈值 $h=\max\big(0,3-\lambda/2\big)$，阈值正是 $\lambda$。

!!! example "例 4.1（高斯污染下的重构与得分）"
    数据为 $\mathcal{N}(0,1)$，污染方差 $\sigma^{2}=0.25$，观测到 $\tilde{\boldsymbol x}=0.5$。求最优重构、该点的得分与向量场 $\boldsymbol r-\tilde{\boldsymbol x}$。

??? note "解答"
    加噪后的密度是 $\mathcal{N}(0,\,1.25)$，得分 $\nabla_{\tilde{\boldsymbol x}}\ln p_{\tilde{\boldsymbol x}}(\tilde{\boldsymbol x})=-\tilde{\boldsymbol x}/1.25=-0.4$。

    条件均值为 $\dfrac{\tilde{\boldsymbol x}}{1+\sigma^{2}}=\dfrac{0.5}{1.25}=0.4$，由定理 4.1，

    $$\frac{0.4-0.5}{0.25}=-0.4,$$

    与得分一致。向量场指向高密度方向（此处朝 $0$ 收拢），长度正比于离高密度区多远；在 $\tilde{\boldsymbol x}=0$ 附近它最长，在密度极大处才收缩为零。

## 习题

1. 设二维协方差 $\hat\Sigma=\begin{pmatrix}2&1\\1&2\end{pmatrix}$、$d=1$，求主子空间方向与最小风险；若把码维提到 $d=2$，风险是多少，这说明什么？

2. 求 $\arg\min_h\ \frac12(h-a)^2+\lambda|h|$，并说明 $\lambda$ 的几何含义。

3. 数据在 $\{-1,+1\}$ 上等概率取值，污染为 $\mathcal{N}(0,\sigma^{2})$。求最优重构函数 $g(f(\tilde{\boldsymbol x}))$，并解释 $\tilde{\boldsymbol x}=0$ 处向量场为何为零。

??? note "习题答案"
    **1.** 特征值为 $3$ 与 $1$，特征向量 $(1,1)^\top/\sqrt2$ 与 $(1,-1)^\top/\sqrt2$；主子空间沿 $(1,1)$，最小风险 $=\lambda_2=1$。$d=2$ 时 $\boldsymbol W\boldsymbol U$ 可取可逆矩阵，风险为 $0$，但码不再压缩，也就没学到低维结构——「零风险」与「有用」是两件事。

    **2.** 分三段看：$h>0$ 的驻点是 $h=a-\lambda$（要求 $a>\lambda$）；$h<0$ 的驻点是 $h=a+\lambda$（要求 $a<-\lambda$）；$h=0$ 处次梯度为 $-(a-0)+[-\lambda,\lambda]=-a+[-\lambda,\lambda]$，含零当且仅当 $|a|\le\lambda$。合并得 $h=\mathrm{sign}(a)\max(|a|-\lambda,0)$，即 $\lambda$ 是码值被压到零的阈值。

    **3.** 由定理 4.1，$g(f(\tilde{\boldsymbol x}))=\mathbb{E}[x\mid\tilde{\boldsymbol x}]$。先算对数几率：$\ln\frac{p(\tilde{\boldsymbol x}\mid1)}{p(\tilde{\boldsymbol x}\mid-1)}=\frac{(\tilde{\boldsymbol x}+1)^2-(\tilde{\boldsymbol x}-1)^2}{2\sigma^{2}}=\frac{2\tilde{\boldsymbol x}}{\sigma^{2}}$，故 $P(x=1\mid\tilde{\boldsymbol x})=1/\big(1+e^{-2\tilde{\boldsymbol x}/\sigma^{2}}\big)$，条件均值为 $\tanh(\tilde{\boldsymbol x}/\sigma^{2})$。$\tilde{\boldsymbol x}=0$ 时两团概率相等、条件均值为零，向量场 $0-0=0$：这里是两团高密度之间的低密度鞍点，得分恰为零。

## 相关页面

- [奇异值分解与低秩逼近](../math/numerical-linear-algebra/svd.md)：Eckart–Young 低秩逼近，§1 的线性自编码器就是它的网络版。
- [特征值问题的数值方法](../math/numerical-linear-algebra/eigenvalue.md)：协方差谱与 Ky Fan 最大原理，主子空间由此定义。
- [生成模型](bishop-generative.md)：VAE 与扩散模型，本页 §6 的潜变量视角在那里展开。
- [深度网络的训练：正则化、优化与归一化](deep-learning-training.md)：小批量梯度下降与权重衰减，可与收缩惩罚对照。
- [机器学习与深度学习](index.md)：本区全部页面的阅读顺序。
