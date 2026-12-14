# 概率、分布与推断

机器学习不直接操作概率空间：它要的是能求期望、能条件化、能对参数求导的对象。于是「事件 → 随机变量 → 分布」这条抽象链在工程里被压成三件事：一个数值向量、一个密度、一组可更新的参数。这一页按这个顺序走：先把概率压成随机变量与它的矩，再把协方差看成几何，然后用指数族统一常见分布，接着写出高斯的四条闭式运算律，最后用共轭先验与熵、KL 说明「更新」与「比较」在算法里怎么落地。

!!! tip "前置与后续"
    前置：概率的公理化、期望的线性性与相关系数的界见[概率论基础](../probability/foundations-moments-limits.md)；向量内积与正定矩阵见[线性代数](../linear-algebra/index.md)；本子模块的地图见[机器学习数学基础](index.md)。
    后续：把分布当作模型去拟合见[密度估计与 EM 算法](../../ml/density-estimation.md)；估计量的相合性与区间见[点估计：矩估计与最大似然](../statistics/estimation-mle.md)；从分布里取样本见[蒙特卡罗与马尔可夫链采样](../../ml/monte-carlo.md)。

## 1. 概率空间、随机变量与期望

严格的概率论从三元组出发，但机器学习几乎不直接碰它：一张图片的样本空间是整个像素空间，我们真正想要的只是「取值落在哪个数值附近」的概率。随机变量做的正是这件事——把 $\Omega$ 上的概率搬到数值空间 $\mathcal{T}$ 上，此后所有计算只涉及 $\mathcal{T}$。

期望、方差、协方差都是搬过来的分布上的积分：$\mathbb{E}[X]=\int_{\mathcal{T}}x\,\mathrm{d}P_X$，$V[X]=\mathbb{E}[(X-\mathbb{E}X)^2]=\mathbb{E}[X^2]-(\mathbb{E}X)^2$，$\mathrm{Cov}[\boldsymbol{x},\boldsymbol{y}]=\mathbb{E}[(\boldsymbol{x}-\mathbb{E}\boldsymbol{x})(\boldsymbol{y}-\mathbb{E}\boldsymbol{y})^\top]$。LOTUS 保证 $\mathbb{E}[g(X)]=\int g(x)p(x)\,\mathrm{d}x$ 可以直接算，不必先求 $g(X)$ 的分布——这是后面所有「换元」省略掉的依据。

!!! abstract "定义 1.1（概率空间与随机变量）"
    **概率空间**是三元组 $(\Omega,\mathcal{A},P)$：$\Omega$ 是样本空间，事件域 $\mathcal{A}$ 是 $\Omega$ 上的 $\sigma$-代数（对补与可数并封闭），$P:\mathcal{A}\to[0,1]$ 满足 $P(\Omega)=1$ 与不相交事件的可数可加性。**随机变量**是可测映射 $X:\Omega\to\mathcal{T}$，$\mathcal{T}$ 称为目标空间；它的**分布**是推前测度 $P_X:=P\circ X^{-1}$，即 $P_X(S)=P\big(\{\omega:X(\omega)\in S\}\big)$。

名字叫「变量」，其实是函数；离散时 $P_X$ 是概率质量函数，连续时是密度，密度本身可以大于 $1$，只有积分必须等于 $1$。机器学习里 $\mathcal{T}$ 几乎总是 $\mathbb{R}^D$ 或其子集，于是分布可以写成参数族，推断变成对参数的运算。

!!! abstract "定理 1.1（仿射变换的矩）"
    设 $X$ 的均值为 $\boldsymbol{\mu}$、协方差为 $\boldsymbol{\Sigma}$，$A$ 与 $\boldsymbol{b}$ 是确定矩阵与向量，则 $Y=AX+\boldsymbol{b}$ 满足

    $$\mathbb{E}[Y]=A\boldsymbol{\mu}+\boldsymbol{b},\qquad V[Y]=A\boldsymbol{\Sigma}A^\top.$$

??? note "证明"
    **要证**：$\mathbb{E}[AX+\boldsymbol{b}]=A\boldsymbol{\mu}+\boldsymbol{b}$ 且 $V[AX+\boldsymbol{b}]=A\boldsymbol{\Sigma}A^\top$。

    **已知**：期望是线性算子，$\mathbb{E}[X]=\boldsymbol{\mu}$，$\boldsymbol{\Sigma}=\mathbb{E}[(X-\boldsymbol{\mu})(X-\boldsymbol{\mu})^\top]$；$(A\boldsymbol{u})^\top=\boldsymbol{u}^\top A^\top$。

    **第一步（均值）**：由线性性 $\mathbb{E}[AX+\boldsymbol{b}]=A\mathbb{E}[X]+\boldsymbol{b}=A\boldsymbol{\mu}+\boldsymbol{b}$。

    **第二步（协方差）**：$Y-\mathbb{E}Y=A(X-\boldsymbol{\mu})$，故

    $$V[Y]=\mathbb{E}\big[A(X-\boldsymbol{\mu})(X-\boldsymbol{\mu})^\top A^\top\big]=A\,\mathbb{E}\big[(X-\boldsymbol{\mu})(X-\boldsymbol{\mu})^\top\big]A^\top=A\boldsymbol{\Sigma}A^\top,$$

    期望与固定矩阵可以交换，因为每个元素都是一次线性组合。

    **结论**：平移只改均值，线性部分把协方差夹成 $A\boldsymbol{\Sigma}A^\top$；$A$ 降秩时协方差必然奇异。$\square$

标准化是 $A$ 取对角矩阵、白化是 $A$ 取 $\boldsymbol{\Sigma}^{-1/2}$、PCA 的投影是降秩的 $A$——三个常见动作都是这条定理的实例，区别只在 $A$ 怎么选。

## 2. 协方差矩阵：中心化向量的内积

协方差常被当成二阶混合矩来背，它在几何上却是内积：把中心化向量 $\tilde{\boldsymbol{x}}=\boldsymbol{x}-\boldsymbol{\mu}$ 看成向量空间中的元素，$\langle\boldsymbol{x},\boldsymbol{y}\rangle:=\mathrm{Cov}[\boldsymbol{x},\boldsymbol{y}]$ 是内积，长度 $\|\tilde{\boldsymbol{x}}\|=\sigma[\boldsymbol{x}]$ 是标准差，夹角的余弦是相关系数。所谓「去相关」「白化」，因此都是正交化。

!!! abstract "命题 2.1（协方差的半正定性与马氏距离）"
    $\boldsymbol{\Sigma}=\mathrm{Cov}[\boldsymbol{x}]$ 对称半正定，且对任意 $\boldsymbol{a}$ 有 $\boldsymbol{a}^\top\boldsymbol{\Sigma}\boldsymbol{a}=V[\boldsymbol{a}^\top\boldsymbol{x}]\ge0$。若 $\boldsymbol{\Sigma}$ 正定，则 $\boldsymbol{a}^\top\boldsymbol{\Sigma}^{-1}\boldsymbol{a}$ 是**马氏距离**的平方，且 $|\rho(x,y)|\le1$。

??? note "证明"
    **要证**：二次型非负、马氏距离是白化后的欧氏距离、相关系数有界。

    **已知**：$\boldsymbol{\Sigma}=\mathbb{E}[\tilde{\boldsymbol{x}}\tilde{\boldsymbol{x}}^\top]$；内积空间的 Cauchy–Schwarz 不等式 $|\langle u,v\rangle|\le\|u\|\,\|v\|$。

    **第一步（二次型）**：$\boldsymbol{a}^\top\boldsymbol{\Sigma}\boldsymbol{a}=\mathbb{E}\big[(\boldsymbol{a}^\top\tilde{\boldsymbol{x}})^2\big]\ge0$，故半正定，特征值全非负；正定时可逆。

    **第二步（马氏距离）**：由定理 1.1，$\boldsymbol{\Sigma}^{-1/2}\tilde{\boldsymbol{x}}$ 的协方差是单位阵，故 $\boldsymbol{a}^\top\boldsymbol{\Sigma}^{-1}\boldsymbol{a}=\|\boldsymbol{\Sigma}^{-1/2}\boldsymbol{a}\|^2$ 就是把椭球拉成球之后的欧氏距离。

    **第三步（相关系数）**：$\rho=\langle\tilde{\boldsymbol{x}},\tilde{\boldsymbol{y}}\rangle/(\|\tilde{\boldsymbol{x}}\|\,\|\tilde{\boldsymbol{y}}\|)$ 是夹角余弦，由 Cauchy–Schwarz 落在 $[-1,1]$。

    **结论**：协方差是中心化特征的内积矩阵，相关性是夹角，白化是正交化。$\square$

半正定这个事实有两个算法后果。其一是特征分解 $\boldsymbol{\Sigma}=\sum_d\lambda_d\boldsymbol{u}_d\boldsymbol{u}_d^\top$ 中 $\lambda_d$ 就是第 $d$ 个主方向的方差，PCA 取最大的几个；其二是白化把椭球变成球，之后欧氏距离才等于马氏距离，数值上这一步用 Cholesky 因子 $LL^\top=\boldsymbol{\Sigma}$ 比求逆便宜（见[Cholesky 与 LU](../numerical-linear-algebra/gauss-lu.md)）。

!!! abstract "定理 2.2（全协方差公式）"
    对任意随机向量 $\boldsymbol{x}$ 与 $\boldsymbol{y}$，

    $$\mathrm{Cov}[\boldsymbol{x}]=\mathbb{E}\big[\mathrm{Cov}[\boldsymbol{x}\mid\boldsymbol{y}]\big]+\mathrm{Cov}\big[\mathbb{E}[\boldsymbol{x}\mid\boldsymbol{y}]\big].$$

这条公式是隐变量模型的语言：$\boldsymbol{y}$ 是簇、类别或潜变量时，总协方差被拆成「组内平均」与「组间」。$\boldsymbol{y}$ 解释得越多，总协方差越小；混合模型、LDA 与 PCA 都在最大化组间那一项。证明与数值验证见习题 1。

## 3. 常见分布与指数族

分布的名字多半来自诞生的场景，决定用途的却是结构：Bernoulli 与 Categorical 描述「选择」，Beta 与 Dirichlet 描述「比例的分布」——正好当它们的先验；Gamma 描述正数（常作精度），高斯描述无界的加性噪声。

!!! abstract "定义 3.1（常见分布）"
    离散：$\mathrm{Ber}(\mu)$ 的 $p(x)=\mu^{x}(1-\mu)^{1-x}$（$\mathbb{E}=\mu$、$V=\mu(1-\mu)$）；$\mathrm{Bin}(N,\mu)$ 的 $p(m)=\binom{N}{m}\mu^{m}(1-\mu)^{N-m}$（$\mathbb{E}=N\mu$、$V=N\mu(1-\mu)$）；$\mathrm{Cat}(\boldsymbol{\mu})$ 的 $p(x=k)=\mu_k$、$\sum_k\mu_k=1$（one-hot 的均值为 $\boldsymbol{\mu}$、协方差为 $\operatorname{diag}(\boldsymbol{\mu})-\boldsymbol{\mu}\boldsymbol{\mu}^\top$）。

    连续：$\mathcal{N}(\boldsymbol{\mu},\boldsymbol{\Sigma})$ 的 $p(\boldsymbol{x})=(2\pi)^{-D/2}|\boldsymbol{\Sigma}|^{-1/2}\exp\big(-\tfrac12(\boldsymbol{x}-\boldsymbol{\mu})^\top\boldsymbol{\Sigma}^{-1}(\boldsymbol{x}-\boldsymbol{\mu})\big)$；$\mathrm{Beta}(\alpha,\beta)$ 的 $p(\mu)\propto\mu^{\alpha-1}(1-\mu)^{\beta-1}$（$\mathbb{E}=\frac{\alpha}{\alpha+\beta}$）；$\mathrm{Dir}(\boldsymbol{\alpha})$ 的 $p(\boldsymbol{\pi})\propto\prod_k\pi_k^{\alpha_k-1}$，$\pi_k\ge0$、$\sum_k\pi_k=1$（$\mathbb{E}[\pi_k]=\alpha_k/\alpha_0$）；$\mathrm{Gamma}(\alpha,\beta)$ 的 $p(\lambda)\propto\lambda^{\alpha-1}e^{-\beta\lambda}$（$\mathbb{E}=\alpha/\beta$、$V=\alpha/\beta^2$）。

把这张表统一起来的是指数族，它要求的三件事正是机器学习对分布的要求：对贝叶斯更新封闭、参数个数不随数据增长、估计有可用的代数。

!!! abstract "定理 3.1（指数族的对数配分函数）"
    设 $p(\boldsymbol{x}\mid\boldsymbol{\theta})=h(\boldsymbol{x})\exp\big(\boldsymbol{\theta}^\top\boldsymbol{\phi}(\boldsymbol{x})-A(\boldsymbol{\theta})\big)$，则

    $$\nabla A(\boldsymbol{\theta})=\mathbb{E}_{\boldsymbol{\theta}}[\boldsymbol{\phi}(\boldsymbol{x})],\qquad \nabla^2A(\boldsymbol{\theta})=\mathrm{Cov}_{\boldsymbol{\theta}}[\boldsymbol{\phi}(\boldsymbol{x})]\succeq0,$$

    故 $A$ 凸；$\boldsymbol{\theta}\mapsto\nabla A(\boldsymbol{\theta})$ 把自然参数一一映到矩参数，逆映射由 $A$ 的凸共轭的梯度给出。

??? note "证明"
    **要证**：$A$ 的一阶导是充分统计量的均值，二阶导是它的协方差，因而 $A$ 凸。

    **已知**：归一化恒等式 $\int h(\boldsymbol{x})e^{\boldsymbol{\theta}^\top\boldsymbol{\phi}(\boldsymbol{x})}\,\mathrm{d}\boldsymbol{x}=e^{A(\boldsymbol{\theta})}$ 对一切 $\boldsymbol{\theta}$ 成立；积分号下可求导。

    **第一步（一阶导）**：两边对 $\boldsymbol{\theta}$ 求梯度得 $\int h\,e^{\boldsymbol{\theta}^\top\boldsymbol{\phi}}\boldsymbol{\phi}=e^{A}\nabla A$，除以 $e^{A}$ 即 $\nabla A=\mathbb{E}_{\boldsymbol{\theta}}[\boldsymbol{\phi}]$。

    **第二步（二阶导）**：再求一次导，$\int h\,e^{\boldsymbol{\theta}^\top\boldsymbol{\phi}}\boldsymbol{\phi}\boldsymbol{\phi}^\top=e^{A}\big(\nabla^2A+\nabla A\nabla A^\top\big)$，故 $\nabla^2A=\mathbb{E}[\boldsymbol{\phi}\boldsymbol{\phi}^\top]-\mathbb{E}[\boldsymbol{\phi}]\mathbb{E}[\boldsymbol{\phi}]^\top$。

    **第三步（凸性与对偶）**：协方差半正定（命题 2.1），故 $A$ 凸；凸共轭 $A^*(\boldsymbol{m})=\sup_{\boldsymbol{\theta}}(\boldsymbol{\theta}^\top\boldsymbol{m}-A(\boldsymbol{\theta}))$ 的最优性条件恰是 $\boldsymbol{m}=\nabla A(\boldsymbol{\theta})$，所以 $\nabla A^*$ 是 $\nabla A$ 的逆。

    **结论**：$A$ 像矩的生成函数，求导就是取矩；凸性保证自然参数与矩参数之间的换元是光滑可逆的。$\square$

三个直接推论。其一，sigmoid 与 softmax 都是指数族的矩映射：Bernoulli 的 $A(\theta)=\ln(1+e^{\theta})$、$\nabla A=\sigma(\theta)=\mu$，Categorical 的对应物正是 softmax，所以 logits 天然是自然参数。其二，最大似然在最优点把 $\nabla A$ 对齐到样本均值，估计退化成累加充分统计量 $\sum_n\boldsymbol{\phi}(\boldsymbol{x}_n)$（证明见[密度估计与 EM 算法](../../ml/density-estimation.md)）。其三，有有限维充分统计量的族只有指数族（Pitman–Darmois–Koopman），这就是这张表里的分布能一次遍历压缩整份数据的原因；充分性的严格处理见[充分统计量与 Cramér–Rao 下界](../statistics/sufficiency-crlb.md)。

## 4. 高斯的四条运算律

高斯在机器学习里的地位来自封闭性：边缘、条件、乘积、线性变换四种运算的结果仍是高斯，而且参数有闭式。四条合起来足以支撑线性回归、Kalman 滤波、高斯过程与 VAE 的重参数化。

!!! abstract "定理 4.1（边缘与条件）"
    设 $\boldsymbol{x},\boldsymbol{y}$ 联合高斯，均值分块为 $\boldsymbol{\mu}_x,\boldsymbol{\mu}_y$，协方差分块为 $\boldsymbol{\Sigma}_{xx},\boldsymbol{\Sigma}_{xy},\boldsymbol{\Sigma}_{yx},\boldsymbol{\Sigma}_{yy}$，则

    $$p(\boldsymbol{x})=\mathcal{N}(\boldsymbol{\mu}_x,\boldsymbol{\Sigma}_{xx}),\qquad p(\boldsymbol{x}\mid\boldsymbol{y})=\mathcal{N}\big(\boldsymbol{\mu}_x+\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}(\boldsymbol{y}-\boldsymbol{\mu}_y),\ \boldsymbol{\Sigma}_{xx}-\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}\boldsymbol{\Sigma}_{yx}\big).$$

??? note "证明"
    **要证**：边缘为 $\mathcal{N}(\boldsymbol{\mu}_x,\boldsymbol{\Sigma}_{xx})$，条件为上式给出的均值与协方差。

    **已知**：精度矩阵 $\boldsymbol{\Lambda}=\boldsymbol{\Sigma}^{-1}$ 按同样方式分块；记 Schur 补 $\boldsymbol{S}=\boldsymbol{\Sigma}_{xx}-\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}\boldsymbol{\Sigma}_{yx}$，分块求逆给出 $\boldsymbol{\Lambda}_{xx}=\boldsymbol{S}^{-1}$、$\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy}=-\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}$、$(\boldsymbol{\Lambda}_{yy}-\boldsymbol{\Lambda}_{yx}\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy})^{-1}=\boldsymbol{\Sigma}_{yy}$。

    **第一步（写二次型）**：联合密度的指数是 $-\tfrac12(\boldsymbol{x}-\boldsymbol{\mu}_x)^\top\boldsymbol{\Lambda}_{xx}(\boldsymbol{x}-\boldsymbol{\mu}_x)-(\boldsymbol{x}-\boldsymbol{\mu}_x)^\top\boldsymbol{\Lambda}_{xy}(\boldsymbol{y}-\boldsymbol{\mu}_y)-\tfrac12(\boldsymbol{y}-\boldsymbol{\mu}_y)^\top\boldsymbol{\Lambda}_{yy}(\boldsymbol{y}-\boldsymbol{\mu}_y)$。

    **第二步（对 $\boldsymbol{x}$ 配方）**：以 $\boldsymbol{m}(\boldsymbol{y})=\boldsymbol{\mu}_x-\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy}(\boldsymbol{y}-\boldsymbol{\mu}_y)$ 为心配平方，上式等于 $-\tfrac12(\boldsymbol{x}-\boldsymbol{m}(\boldsymbol{y}))^\top\boldsymbol{\Lambda}_{xx}(\boldsymbol{x}-\boldsymbol{m}(\boldsymbol{y}))$ 加只含 $\boldsymbol{y}$ 的余项 $-\tfrac12(\boldsymbol{y}-\boldsymbol{\mu}_y)^\top\big(\boldsymbol{\Lambda}_{yy}-\boldsymbol{\Lambda}_{yx}\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy}\big)(\boldsymbol{y}-\boldsymbol{\mu}_y)$。

    **第三步（识别因子）**：用第 3 条分块恒等式，余项对应 $\mathcal{N}(\boldsymbol{y}\mid\boldsymbol{\mu}_y,\boldsymbol{\Sigma}_{yy})$；第一个因子对 $\boldsymbol{x}$ 积分等于 $1$。于是联合密度分解为「条件 × 边缘」，边缘就是余项，条件就是第一个因子。

    **结论**：条件均值 $\boldsymbol{\mu}_x+\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}(\boldsymbol{y}-\boldsymbol{\mu}_y)$ 是观测的仿射函数，条件协方差是 Schur 补 $\boldsymbol{S}\preceq\boldsymbol{\Sigma}_{xx}$，且与 $\boldsymbol{x}$ 无关。$\square$

三句读法：条件化只会减小方差，观测越多不确定性越小；条件均值是 $\boldsymbol{y}$ 的仿射函数，所以「高斯先验 + 线性观测」的后验仍是高斯；Kalman 滤波每一步就是这条公式，高斯过程回归的预测均值与方差也是它。

!!! abstract "定理 4.2（两个高斯密度的乘积）"
    设 $A,B$ 对称正定，则

    $$\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{a},A)\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{b},B)=c\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{c},C),$$

    其中 $C=(A^{-1}+B^{-1})^{-1}$、$\boldsymbol{c}=C(A^{-1}\boldsymbol{a}+B^{-1}\boldsymbol{b})$，标量常数 $c=\mathcal{N}(\boldsymbol{a}\mid\boldsymbol{b},A+B)$。

??? note "推导"
    **要证**：乘积仍是高斯，协方差是精度相加的逆，均值是精度加权的平均，常数由归一化确定。

    **已知**：行列式引理 $|A|\,|B|\,|A^{-1}+B^{-1}|=|A+B|$；Woodbury 恒等式 $(A^{-1}+B^{-1})^{-1}=A(A+B)^{-1}B$；高斯积分为 $(2\pi)^{D/2}|C|^{1/2}$。

    **第一步（配方）**：把两个指数相加，$\boldsymbol{x}$ 的二次项系数为 $A^{-1}+B^{-1}$，故协方差为 $C$；一次项为 $-\boldsymbol{x}^\top(A^{-1}\boldsymbol{a}+B^{-1}\boldsymbol{b})$，故众数为 $\boldsymbol{c}$。

    **第二步（常数项）**：指数上的常数是 $-\tfrac12\boldsymbol{a}^\top A^{-1}\boldsymbol{a}-\tfrac12\boldsymbol{b}^\top B^{-1}\boldsymbol{b}+\tfrac12\boldsymbol{c}^\top C^{-1}\boldsymbol{c}=-\tfrac12(\boldsymbol{a}-\boldsymbol{b})^\top(A+B)^{-1}(\boldsymbol{a}-\boldsymbol{b})$，用 Woodbury 把 $C^{-1}$ 展开即可验证；分母上的 $|A|^{1/2}|B|^{1/2}|C|^{-1/2}$ 由行列式引理化成 $|A+B|^{1/2}$。

    **第三步（归一化）**：两项合起来正好是 $\mathcal{N}(\boldsymbol{a}\mid\boldsymbol{b},A+B)$，故乘积的标量系数就是它。

    **结论**：高斯相乘 = 精度相加的贝叶斯更新，证据 $\mathcal{N}(\boldsymbol{a}\mid\boldsymbol{b},A+B)$ 是边际似然。$\square$

这条推导就是共轭先验的代数来源：先验精度与似然精度相加得到后验精度，均值被精度加权拉向数据；下一节的高斯–高斯共轭与 Kalman 滤波的一步更新都是它。

!!! abstract "定理 4.3（线性变换、求和与采样）"
    若 $\boldsymbol{x}\sim\mathcal{N}(\boldsymbol{\mu},\boldsymbol{\Sigma})$，则 $\boldsymbol{y}=A\boldsymbol{x}+\boldsymbol{b}\sim\mathcal{N}(A\boldsymbol{\mu}+\boldsymbol{b},A\boldsymbol{\Sigma}A^\top)$；若 $\boldsymbol{x},\boldsymbol{y}$ 独立且各自高斯，则 $\boldsymbol{x}+\boldsymbol{y}\sim\mathcal{N}(\boldsymbol{\mu}_x+\boldsymbol{\mu}_y,\boldsymbol{\Sigma}_x+\boldsymbol{\Sigma}_y)$；对任意满足 $AA^\top=\boldsymbol{\Sigma}$ 的 $A$，$\boldsymbol{\mu}+A\boldsymbol{z}$ 在 $\boldsymbol{z}\sim\mathcal{N}(0,I)$ 时服从 $\mathcal{N}(\boldsymbol{\mu},\boldsymbol{\Sigma})$。

??? note "证明"
    **要证**：三种运算的结果仍是高斯且参数如上。

    **已知**：特征函数 $\varphi_X(\boldsymbol{t})=\mathbb{E}[e^{i\boldsymbol{t}^\top\boldsymbol{x}}]=\exp\big(i\boldsymbol{t}^\top\boldsymbol{\mu}-\tfrac12\boldsymbol{t}^\top\boldsymbol{\Sigma}\boldsymbol{t}\big)$；特征函数唯一决定分布；独立时特征函数相乘。

    **第一步（线性变换）**：$\varphi_Y(\boldsymbol{t})=e^{i\boldsymbol{t}^\top\boldsymbol{b}}\varphi_X(A^\top\boldsymbol{t})=\exp\big(i\boldsymbol{t}^\top(A\boldsymbol{\mu}+\boldsymbol{b})-\tfrac12\boldsymbol{t}^\top A\boldsymbol{\Sigma}A^\top\boldsymbol{t}\big)$，正是 $\mathcal{N}(A\boldsymbol{\mu}+\boldsymbol{b},A\boldsymbol{\Sigma}A^\top)$ 的特征函数。

    **第二步（求和）**：独立性给出 $\varphi_{X+Y}=\varphi_X\varphi_Y=\exp\big(i\boldsymbol{t}^\top(\boldsymbol{\mu}_x+\boldsymbol{\mu}_y)-\tfrac12\boldsymbol{t}^\top(\boldsymbol{\Sigma}_x+\boldsymbol{\Sigma}_y)\boldsymbol{t}\big)$。

    **第三步（采样）**：取 $\boldsymbol{z}\sim\mathcal{N}(0,I)$，第一步给出 $\boldsymbol{\mu}+A\boldsymbol{z}\sim\mathcal{N}(\boldsymbol{\mu},AA^\top)$；取 $A$ 为 Cholesky 因子即得采样算法。

    **结论**：高斯的封闭性由特征函数一眼看出；实践中只需对协方差分解一次，就能从标准正态造出任意高斯样本。$\square$

四条合起来是一台闭式推断机器：$O(D^3)$ 做一次分解，之后每次采样只要 $O(D^2)$，每次条件化只要一次三角回代。高斯过程、Kalman 滤波与概率 PCA 都是这四条的排列组合。

## 5. 共轭先验、最大似然与 MAP

贝叶斯更新 $p(\theta\mid D)\propto p(D\mid\theta)p(\theta)$ 一般要算积分，但若先验与似然同族，后验就是参数相加——这是「推断」在工程里最省事的一条路。

!!! abstract "定义 5.1（共轭先验）"
    若先验 $p(\theta)$ 与似然 $p(D\mid\theta)$ 使后验 $p(\theta\mid D)$ 与先验同族，称该先验对似然**共轭**（conjugate）。常用配对：Bernoulli/Binomial–Beta、Categorical–Dirichlet、高斯均值–高斯、高斯精度–Gamma、高斯协方差–逆 Wishart。

!!! abstract "定理 5.1（Beta–Bernoulli 与 Dirichlet–Categorical）"
    设 $\mu\sim\mathrm{Beta}(\alpha,\beta)$，$x_1,\dots,x_N$ 独立服从 $\mathrm{Ber}(\mu)$ 且其中有 $h$ 个 $1$，则 $\mu\mid D\sim\mathrm{Beta}(\alpha+h,\beta+N-h)$，且后验预测 $P(x_{N+1}=1\mid D)=\frac{\alpha+h}{\alpha+\beta+N}$。同理 $\boldsymbol{\pi}\sim\mathrm{Dir}(\boldsymbol{\alpha})$ 配 Categorical 计数 $\boldsymbol{n}$ 给出 $\mathrm{Dir}(\boldsymbol{\alpha}+\boldsymbol{n})$。

??? note "证明"
    **要证**：后验是参数为 $(\alpha+h,\beta+N-h)$ 的 Beta，预测概率等于后验均值。

    **已知**：Beta 密度正比于 $\mu^{\alpha-1}(1-\mu)^{\beta-1}$；似然正比于 $\mu^{h}(1-\mu)^{N-h}$；$\mathrm{Beta}(a,b)$ 的均值为 $a/(a+b)$。

    **第一步（相乘）**：$p(\mu\mid D)\propto\mu^{h}(1-\mu)^{N-h}\cdot\mu^{\alpha-1}(1-\mu)^{\beta-1}=\mu^{\alpha+h-1}(1-\mu)^{\beta+N-h-1}$。

    **第二步（识别）**：右端是 $\mathrm{Beta}(\alpha+h,\beta+N-h)$ 的核，归一化即得后验；指数相加读作「先验的伪计数 + 数据计数」。

    **第三步（预测）**：$P(x_{N+1}=1\mid D)=\int\mu\,p(\mu\mid D)\,\mathrm{d}\mu=\mathbb{E}[\mu\mid D]=\frac{\alpha+h}{\alpha+\beta+N}$。

    **结论**：共轭把积分变成加法；预测概率是先验均值与样本频率的加权平均，权重由「先验样本量」$\alpha+\beta$ 决定。$\square$

这就是收缩：$\alpha+\beta$ 越大小，数据越容易推翻先验；$N\to\infty$ 时后验均值趋于最大似然 $\hat\mu=h/N$，先验的作用只体现在有限样本的偏差里。

!!! abstract "定理 5.2（MAP 是加正则的 MLE）"
    设 $\boldsymbol{y}=X\boldsymbol{w}+\boldsymbol{\epsilon}$、$\boldsymbol{\epsilon}\sim\mathcal{N}(0,\sigma^2I)$、先验 $\boldsymbol{w}\sim\mathcal{N}(0,\tau^2I)$，则 MAP 估计为 $\hat{\boldsymbol{w}}=(X^\top X+\lambda I)^{-1}X^\top\boldsymbol{y}$，$\lambda=\sigma^2/\tau^2$；$\tau^2\to\infty$ 时退化为最小二乘。

??? note "证明"
    **要证**：最大化对数后验等价于最小化 $\|\boldsymbol{y}-X\boldsymbol{w}\|^2/(2\sigma^2)+\|\boldsymbol{w}\|^2/(2\tau^2)$，其解是岭回归。

    **已知**：高斯对数密度为 $-\frac{1}{2\sigma^2}\|\boldsymbol{y}-X\boldsymbol{w}\|^2+\text{const}$；先验为 $-\frac{1}{2\tau^2}\|\boldsymbol{w}\|^2+\text{const}$；$\nabla_{\boldsymbol{w}}\|\boldsymbol{y}-X\boldsymbol{w}\|^2=-2X^\top(\boldsymbol{y}-X\boldsymbol{w})$。

    **第一步（写目标）**：$\ln p(\boldsymbol{w}\mid\boldsymbol{y})=-\frac{1}{2\sigma^2}\|\boldsymbol{y}-X\boldsymbol{w}\|^2-\frac{1}{2\tau^2}\|\boldsymbol{w}\|^2+\text{const}$。

    **第二步（求导置零）**：$-\frac{1}{\sigma^2}X^\top(\boldsymbol{y}-X\boldsymbol{w})-\frac{1}{\tau^2}\boldsymbol{w}=\boldsymbol{0}$，即 $(X^\top X+\frac{\sigma^2}{\tau^2}I)\boldsymbol{w}=X^\top\boldsymbol{y}$。

    **第三步（极限）**：$\tau^2\to\infty$ 时 $\lambda\to0$，方程化为正规方程 $X^\top X\boldsymbol{w}=X^\top\boldsymbol{y}$，即最小二乘。

    **结论**：高斯先验就是 $L_2$ 正则，强度等于「噪声方差 / 先验方差」；先验越确定，收缩越强。$\square$

换成 Laplace 先验得到 $L_1$（稀疏），换成均匀先验得到 MLE：所谓「正则化」在贝叶斯语言里就是先验的选择。要记住 MAP 只是众数，后验均值才是贝叶斯答案，两者只在后验对称时重合；样本量增大后验集中，三者一起趋同。

## 6. 熵、KL 散度与采样

比较两个分布不能用欧氏距离：密度必须非负且积分为 $1$，分布落在一个统计流形上。熵度量不确定度，KL 度量「用 $p$ 编码来自 $q$ 的数据要多付多少代价」。

!!! abstract "定义 6.1（熵、交叉熵与 KL 散度）"
    $H(X)=-\mathbb{E}[\ln p(X)]$ 为**熵**（连续时称微分熵）；$H(q,p)=-\mathbb{E}_q[\ln p(X)]$ 为**交叉熵**；$\mathrm{KL}(q\|p)=\mathbb{E}_q\big[\ln\frac{q(X)}{p(X)}\big]=H(q,p)-H(q)$ 为 **KL 散度**。

!!! abstract "定理 6.1（KL 非负，但不是距离）"
    $\mathrm{KL}(q\|p)\ge0$，等号当且仅当 $q=p$ 几乎处处；KL 不对称、不满足三角不等式，故称散度。

??? note "证明"
    **要证**：KL 非负与等号条件。

    **已知**：Jensen 不等式 $\mathbb{E}[\ln Y]\le\ln\mathbb{E}[Y]$，$\ln$ 严格凹。

    **第一步（取负）**：$-\mathrm{KL}(q\|p)=\mathbb{E}_q\big[\ln\frac{p}{q}\big]\le\ln\mathbb{E}_q\big[\frac{p}{q}\big]=\ln\int p\,\mathrm{d}x=0$。

    **第二步（等号）**：严格凹的 Jensen 取等要求 $p/q$ 在 $q>0$ 处为常数，两边积分为 $1$ 迫使该常数为 $1$，即 $q=p$。

    **结论**：KL 是「对数似然差的期望」，非负但方向敏感，$\mathrm{KL}(q\|p)\ne\mathrm{KL}(p\|q)$ 是常态。$\square$

!!! abstract "定理 6.2（高斯的熵与 KL）"
    设 $X\sim\mathcal{N}(\boldsymbol{\mu},\boldsymbol{\Sigma})$，则 $h(X)=\tfrac12\ln\big((2\pi e)^D|\boldsymbol{\Sigma}|\big)$，且

    $$\mathrm{KL}(\mathcal{N}_1\|\mathcal{N}_2)=\tfrac12\Big[\operatorname{tr}(\boldsymbol{\Sigma}_2^{-1}\boldsymbol{\Sigma}_1)+(\boldsymbol{\mu}_2-\boldsymbol{\mu}_1)^\top\boldsymbol{\Sigma}_2^{-1}(\boldsymbol{\mu}_2-\boldsymbol{\mu}_1)-D+\ln\frac{|\boldsymbol{\Sigma}_2|}{|\boldsymbol{\Sigma}_1|}\Big].$$

??? note "推导"
    **要证**：两式。

    **已知**：$\ln p(\boldsymbol{x})=-\frac D2\ln(2\pi)-\tfrac12\ln|\boldsymbol{\Sigma}|-\tfrac12(\boldsymbol{x}-\boldsymbol{\mu})^\top\boldsymbol{\Sigma}^{-1}(\boldsymbol{x}-\boldsymbol{\mu})$；$\mathbb{E}\big[(\boldsymbol{x}-\boldsymbol{\mu})^\top\boldsymbol{\Sigma}^{-1}(\boldsymbol{x}-\boldsymbol{\mu})\big]=\operatorname{tr}(\boldsymbol{\Sigma}^{-1}\boldsymbol{\Sigma})=D$。

    **第一步（熵）**：$h=-\mathbb{E}[\ln p]=\frac D2\ln(2\pi)+\tfrac12\ln|\boldsymbol{\Sigma}|+\tfrac D2=\tfrac12\ln\big((2\pi e)^D|\boldsymbol{\Sigma}|\big)$。

    **第二步（KL 的两段）**：$2\mathrm{KL}=\mathbb{E}_1\big[\ln|\boldsymbol{\Sigma}_2|-\ln|\boldsymbol{\Sigma}_1|+\text{二次型}_2-\text{二次型}_1\big]$，其中 $\mathbb{E}_1[\text{二次型}_1]=D$，而 $\mathbb{E}_1[\text{二次型}_2]=\operatorname{tr}(\boldsymbol{\Sigma}_2^{-1}\boldsymbol{\Sigma}_1)+(\boldsymbol{\mu}_2-\boldsymbol{\mu}_1)^\top\boldsymbol{\Sigma}_2^{-1}(\boldsymbol{\mu}_2-\boldsymbol{\mu}_1)$（把 $\boldsymbol{x}-\boldsymbol{\mu}_2$ 拆成 $(\boldsymbol{x}-\boldsymbol{\mu}_1)+(\boldsymbol{\mu}_1-\boldsymbol{\mu}_2)$ 后交叉项期望为零）。

    **结论**：熵只通过 $\ln|\boldsymbol{\Sigma}|$ 依赖协方差；KL 的均值差被 $\boldsymbol{\Sigma}_2$ 加权，$\boldsymbol{\Sigma}_2$ 越小惩罚越重。$\square$

两处用法。交叉熵就是负对数似然：one-hot 标签下 $H(q,p)=-\ln p_{\text{model}}(y)$，softmax 配交叉熵的梯度因此化简为「预测减标签」。KL 的方向决定近似的性格：$\mathrm{KL}(q\|p)$ 惩罚 $q$ 在 $p$ 很小处放质量（mode-seeking，变分推断与 VAE 用），$\mathrm{KL}(p\|q)$ 惩罚 $q$ 漏掉 $p$ 的质量（mass-covering，矩匹配与期望传播用）；最大似然等价于最小化 $\mathrm{KL}(p_{\text{data}}\|p_\theta)$，这是「拟合」的统一说法，细节见[近似推断与配分函数](../../ml/approximate-inference.md)。

采样有三条路：逆变换（$u\sim U(0,1)$、$x=F^{-1}(u)$，CDF 可逆时精确）、Box–Muller（两个均匀数造一对正态）、以及高斯的 Cholesky 线性变换（定理 4.3）。深度学习还需要可微采样：重参数化 $\boldsymbol{x}=\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon}$ 把随机性搬到 $\boldsymbol{\epsilon}$ 上，梯度才能穿过采样层（见[蒙特卡罗与马尔可夫链采样](../../ml/monte-carlo.md)）。

## 例题

!!! example "例 1（二维高斯的边缘、条件与马氏距离）"
    设 $(X_1,X_2)$ 联合高斯，均值 $(1,-2)^\top$，协方差 $\begin{pmatrix}4&3\\3&9\end{pmatrix}$。求边缘 $p(x_1)$、条件方差 $V[x_1\mid x_2]$、$x_2=1$ 与 $x_2=5$ 时的条件均值、相关系数，以及点 $(2,1)^\top$ 到均值的马氏距离。

??? note "解答"
    相关系数 $\rho=\frac{3}{2\cdot3}=0.5$；边缘是 $\mathcal{N}(1,4)$，条件方差 $\sigma^2_{1\mid2}=4-\frac{3\cdot3}{9}=3$，与观测值无关。条件均值 $\mu_{1\mid2}=1+\frac{3}{9}(x_2+2)$：$x_2=1$ 时得 $1+1=2$；$x_2=5$ 时得 $1+\frac{7}{3}\approx3.333$。

    马氏距离：$\boldsymbol{d}=(1,3)^\top$，$\boldsymbol{\Sigma}^{-1}=\frac{1}{27}\begin{pmatrix}9&-3\\-3&4\end{pmatrix}$，$\boldsymbol{\Sigma}^{-1}\boldsymbol{d}=\frac{1}{27}(0,9)^\top=(0,\tfrac13)^\top$，故 $\boldsymbol{d}^\top\boldsymbol{\Sigma}^{-1}\boldsymbol{d}=3\cdot\tfrac13=1$——该点恰在一个标准差之外。

    条件比边缘「更窄」：$3<4$，这正是定理 4.1 的 $\boldsymbol{S}\preceq\boldsymbol{\Sigma}_{xx}$；$x_2$ 与 $x_1$ 正相关，所以 $x_2$ 越大条件均值越大。$\square$

!!! example "例 2（Beta–Bernoulli 的收缩）"
    先验 $\mu\sim\mathrm{Beta}(2,3)$。先投 $10$ 次得 $7$ 次正面，再投 $100$ 次累计 $70$ 次正面。分别求先验均值、最大似然、后验均值、MAP 与后验标准差。

??? note "解答"
    先验均值 $\frac{2}{5}=0.4$；$10$ 次中 $7$ 次时 MLE 为 $0.7$，后验 $\mathrm{Beta}(9,6)$，均值 $\frac{9}{15}=0.6$，MAP 为 $\frac{8}{13}\approx0.6154$，标准差 $\sqrt{\frac{54}{225\cdot16}}=\sqrt{0.015}\approx0.1225$。

    $100$ 次中 $70$ 次时后验 $\mathrm{Beta}(72,33)$：均值 $\frac{72}{105}\approx0.6857$，MAP $\frac{71}{103}\approx0.6893$，标准差 $\sqrt{\frac{2376}{105^2\cdot106}}\approx0.0451$。

    数据量增 $10$ 倍，后验均值从 $0.6$ 挪到 $0.6857$、逼近 MLE $0.7$，标准差缩小到约 $0.37$ 倍（$\approx1/\sqrt{10}$）：先验是「$5$ 个伪观测」，它的拉力随真实样本增加而稀释。$\square$

!!! example "例 3（KL 的两个方向）"
    取 $p=\mathcal{N}(1,2)$、$q=\mathcal{N}(0,1)$（括号内为方差）。计算 $\mathrm{KL}(q\|p)$ 与 $\mathrm{KL}(p\|q)$，并解释哪个方向会「覆盖」$p$ 的两个峰。

??? note "解答"
    用定理 6.2 的一维形式 $\mathrm{KL}=\tfrac12\big[\ln\frac{\sigma_2^2}{\sigma_1^2}+\frac{\sigma_1^2+(\mu_1-\mu_2)^2}{\sigma_2^2}-1\big]$。

    $\mathrm{KL}(q\|p)=\tfrac12\big[\ln2+\frac{1+1}{2}-1\big]=\tfrac12\ln2\approx0.3466$；$\mathrm{KL}(p\|q)=\tfrac12\big[\ln\tfrac12+\frac{2+1}{1}-1\big]=\tfrac12(2-\ln2)\approx0.6534$。两者之和恰为 $1$，但数值不等——KL 不是距离。

    把 $q$ 当作近似时，最小化 $\mathrm{KL}(q\|p)$ 的 $q$ 会挑 $p$ 的一个峰并把其余质量压平（mode-seeking）；最小化 $\mathrm{KL}(p\|q)$ 的 $q$ 必须覆盖 $p$ 的全部质量，于是倾向于把方差撑大。这也解释了变分推断为什么低估后验方差。$\square$

## 习题

1. 证明全协方差公式 $\mathrm{Cov}[\boldsymbol{x}]=\mathbb{E}[\mathrm{Cov}[\boldsymbol{x}\mid\boldsymbol{y}]]+\mathrm{Cov}[\mathbb{E}[\boldsymbol{x}\mid\boldsymbol{y}]]$，并用等权混合 $\mathcal{N}(0,1)$ 与 $\mathcal{N}(4,1)$ 验证两边都等于 $5$。
2. 三类分类器取先验 $\mathrm{Dir}(1,1,1)$，观测计数为 $(10,4,2)$。求后验、后验均值与 MAP，并与 MLE 比较；若先验改为 $\mathrm{Dir}(2,2,2)$，后验均值与 MAP 怎么变？
3. 证明：方差固定为 $\sigma^2$ 的任意密度 $q$ 满足 $h(q)\le\tfrac12\ln(2\pi e\sigma^2)$，等号仅在高斯时成立；并算出标准正态的熵（奈特）。

??? note "习题答案"
    **1.** 记 $\boldsymbol{m}(\boldsymbol{y})=\mathbb{E}[\boldsymbol{x}\mid\boldsymbol{y}]$，则 $\mathbb{E}[\boldsymbol{m}]=\mathbb{E}[\boldsymbol{x}]$。由全期望公式 $\mathbb{E}[\boldsymbol{x}\boldsymbol{x}^\top]=\mathbb{E}\big[\mathbb{E}[\boldsymbol{x}\boldsymbol{x}^\top\mid\boldsymbol{y}]\big]=\mathbb{E}\big[\mathrm{Cov}[\boldsymbol{x}\mid\boldsymbol{y}]+\boldsymbol{m}\boldsymbol{m}^\top\big]$，减去 $\mathbb{E}[\boldsymbol{x}]\mathbb{E}[\boldsymbol{x}]^\top$ 即得。混合情形：组内 $\mathbb{E}[\mathrm{Cov}]=1$，组间 $\mathrm{Cov}[\boldsymbol{m}]=\frac{0^2+4^2}{2}-2^2=4$，合计 $5$；直接算 $\mathbb{E}[X^2]=\frac{1+17}{2}=9$、$\mathbb{E}[X]=2$，$9-4=5$，一致。
    **2.** 后验 $\mathrm{Dir}(11,5,3)$，$\alpha_0=19$，均值 $(\frac{11}{19},\frac{5}{19},\frac{3}{19})\approx(0.5789,0.2632,0.1579)$；MAP 为 $(\frac{10}{16},\frac{4}{16},\frac{2}{16})=(0.625,0.25,0.125)$，与 MLE 相同，因为均匀先验的 $\alpha_k-1=0$ 不改变众数。改成 $\mathrm{Dir}(2,2,2)$ 后后验 $\mathrm{Dir}(12,6,4)$：均值 $(\frac{12}{22},\frac{6}{22},\frac{4}{22})\approx(0.5455,0.2727,0.1818)$，MAP $(\frac{11}{20},\frac{5}{20},\frac{3}{20})=(0.55,0.25,0.2)$——先验把估计拉向均匀。
    **3.** 取 $g=\mathcal{N}(m_q,\sigma^2)$，其中 $m_q$ 是 $q$ 的均值。由定理 6.1，$0\le\mathrm{KL}(q\|g)=-h(q)+h(g)$，故 $h(q)\le h(g)=\tfrac12\ln(2\pi e\sigma^2)$，等号当且仅当 $q=g$。标准正态的熵为 $\tfrac12\ln(2\pi e)\approx1.4189$ 奈特。

## 相关页面

- [概率论基础](../probability/foundations-moments-limits.md)：期望、方差、协方差的运算，相关系数的界与中心极限定理。
- [随机变量与分布](../probability/foundations-random-variables.md)：分布函数、密度与离散分布的系统处理，本页只取机器学习用到的部分。
- [充分统计量与 Cramér–Rao 下界](../statistics/sufficiency-crlb.md)：因子分解定理与估计精度的下界，指数族那一节的统计侧对应。
- [密度估计与 EM 算法](../../ml/density-estimation.md)：最大似然、混合模型与 ELBO，把本页的分布当作要拟合的对象。
- [蒙特卡罗与马尔可夫链采样](../../ml/monte-carlo.md)：重要性采样、MCMC 与采样诊断，接续本页的采样三法与可微采样。
- [线性代数](../linear-algebra/index.md)与[Cholesky 与 LU](../numerical-linear-algebra/gauss-lu.md)：协方差的谱分解与白化所需的数值分解。
