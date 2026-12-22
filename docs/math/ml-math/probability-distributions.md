# 概率、分布与推断

机器学习要的是能求期望、能条件化、能对参数求导的概率对象。这一页按「概率空间与矩 → 协方差几何 → 常见分布与指数族 → 高斯的四条运算律 → 共轭先验与最大似然/最大后验 → 熵、KL 与采样」走一遍：先固定随机变量与矩，再用指数族统一分布，最后把推断落到共轭更新与散度比较。这里只保留机器学习用到的形式，严格处理见[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)与[随机变量与常见分布](../probability/foundations-random-variables.md)。

!!! tip "前置与后续"
    前置：公理化、期望与相关系数的界见[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)；分布函数见[随机变量与常见分布](../probability/foundations-random-variables.md)；内积与正定矩阵见[线性代数与矩阵分解](linear-algebra.md)（严格版见[线性代数](../linear-algebra/index.md)）；协方差的几何见[解析几何与几何变换](analytic-geometry.md)；本子模块地图见[机器学习数学基础](index.md)。
    后续：拟合模型见[从数据到模型](models-from-data.md)与[密度估计与 EM 算法](../../cs/ml/density-estimation.md)；估计与区间见[点估计](../statistics/estimation-mle.md)；采样见[蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)。

## 1. 概率空间、随机变量与期望

严格的概率论从三元组出发，但机器学习几乎不直接碰它：一张图片的样本空间是整个像素空间，真正想要的只是「取值落在哪个数值附近」的概率。随机变量把 $\Omega$ 上的概率搬到数值空间 $\mathcal{T}$，此后计算只涉及 $\mathcal{T}$。

!!! abstract "定义 1.1（概率空间、随机变量与矩）"
    设 $(\Omega,\mathcal{A},P)$ 为**概率空间**（probability space）：$\Omega$ 是样本空间，$\mathcal{A}$ 是对补与可数并封闭的 $\sigma$-代数，$P:\mathcal{A}\to[0,1]$ 满足 $P(\Omega)=1$ 与不相交事件的可数可加性。**随机变量**（random variable）是可测映射 $X:\Omega\to\mathcal{T}$，分布为 $P_X:=P\circ X^{-1}$；取值在 $\mathbb{R}^D$ 的**随机向量**（random vector）写作 $\boldsymbol{x}$。二阶矩有限时定义

    $$\mathbb{E}[X]=\int_{\mathcal{T}}x\,\mathrm{d}P_X,\qquad V[X]=\mathbb{E}[X^2]-(\mathbb{E}[X])^2,\qquad \mathrm{Cov}[\boldsymbol{x}]=\mathbb{E}[(\boldsymbol{x}-\mathbb{E}[\boldsymbol{x}])(\boldsymbol{x}-\mathbb{E}[\boldsymbol{x}])^\top].$$

名字叫「变量」其实是函数；连续密度可以大于 $1$，但积分必须为 $1$。机器学习里分布多是参数族，推断变成对参数的运算。

!!! abstract "定理 1.1（仿射变换的矩）"
    设随机向量 $\boldsymbol{x}$ 的均值为 $\boldsymbol{\mu}$、协方差为 $\boldsymbol{\Sigma}$，$A$、$\boldsymbol{b}$ 为确定的矩阵与向量，则 $\boldsymbol{y}=A\boldsymbol{x}+\boldsymbol{b}$ 满足

    $$\mathbb{E}[\boldsymbol{y}]=A\boldsymbol{\mu}+\boldsymbol{b},\qquad \mathrm{Cov}[\boldsymbol{y}]=A\boldsymbol{\Sigma}A^\top.$$

??? note "证明"
    **要证**：$\mathbb{E}[\boldsymbol{y}]=A\boldsymbol{\mu}+\boldsymbol{b}$、$\mathrm{Cov}[\boldsymbol{y}]=A\boldsymbol{\Sigma}A^\top$。

    **已知**：$\mathbb{E}$ 线性，$\mathbb{E}[\boldsymbol{x}]=\boldsymbol{\mu}$，$\boldsymbol{\Sigma}=\mathbb{E}[(\boldsymbol{x}-\boldsymbol{\mu})(\boldsymbol{x}-\boldsymbol{\mu})^\top]$。

    **第一步（均值）**：$\mathbb{E}[A\boldsymbol{x}+\boldsymbol{b}]=A\mathbb{E}[\boldsymbol{x}]+\boldsymbol{b}=A\boldsymbol{\mu}+\boldsymbol{b}$。

    **第二步（协方差）**：$\boldsymbol{y}-\mathbb{E}[\boldsymbol{y}]=A(\boldsymbol{x}-\boldsymbol{\mu})$，故 $\mathrm{Cov}[\boldsymbol{y}]=A\,\mathbb{E}[(\boldsymbol{x}-\boldsymbol{\mu})(\boldsymbol{x}-\boldsymbol{\mu})^\top]A^\top=A\boldsymbol{\Sigma}A^\top$。

    **结论**：平移只改均值，线性部分把协方差夹成 $A\boldsymbol{\Sigma}A^\top$；$A$ 降秩时协方差奇异。$\square$

标准化取对角 $A$，白化取 $A=\boldsymbol{\Sigma}^{-1/2}$（$\boldsymbol{\Sigma}$ 正定），主成分分析（principal component analysis，PCA）投影取降秩 $A$——三者都是这条定理的实例。

## 2. 协方差矩阵：中心化向量的内积

协方差是中心化随机变量的内积：对 $\tilde{x}=x-\mathbb{E}[x]$、$\tilde{y}=y-\mathbb{E}[y]$，令 $\langle\tilde{x},\tilde{y}\rangle:=\mathrm{Cov}[x,y]$，长度是标准差、夹角余弦是相关系数。随机向量的协方差矩阵就是各分量的内积矩阵，所以白化就是正交化。

!!! abstract "命题 2.1（协方差的半正定性与马氏距离）"
    协方差矩阵 $\boldsymbol{\Sigma}=\mathrm{Cov}[\boldsymbol{x}]$ 对称半正定：对任意 $\boldsymbol{a}$，$\boldsymbol{a}^\top\boldsymbol{\Sigma}\boldsymbol{a}=V[\boldsymbol{a}^\top\boldsymbol{x}]\ge0$。若 $\boldsymbol{\Sigma}$ 正定，则 $\boldsymbol{a}^\top\boldsymbol{\Sigma}^{-1}\boldsymbol{a}$ 是位移 $\boldsymbol{a}$ 的马氏距离平方；对非退化标量随机变量 $x,y$，$\rho(x,y)=\mathrm{Cov}[x,y]/\sqrt{V[x]V[y]}$ 满足 $|\rho(x,y)|\le1$。

??? note "证明"
    **要证**：二次型非负、马氏距离是白化后的欧氏距离、相关系数有界。

    **已知**：$\boldsymbol{\Sigma}=\mathbb{E}[\tilde{\boldsymbol{x}}\tilde{\boldsymbol{x}}^\top]$；Cauchy–Schwarz 不等式 $|\langle\boldsymbol{u},\boldsymbol{v}\rangle|\le\|\boldsymbol{u}\|\,\|\boldsymbol{v}\|$。

    **第一步（二次型）**：$\boldsymbol{a}^\top\boldsymbol{\Sigma}\boldsymbol{a}=\mathbb{E}[(\boldsymbol{a}^\top\tilde{\boldsymbol{x}})^2]\ge0$，故半正定；正定时可逆。

    **第二步（马氏距离）**：由定理 1.1，$\boldsymbol{\Sigma}^{-1/2}\tilde{\boldsymbol{x}}$ 的协方差是单位阵，故 $\boldsymbol{a}^\top\boldsymbol{\Sigma}^{-1}\boldsymbol{a}$ 是白化后的欧氏距离平方。

    **第三步（相关系数）**：$\rho(x,y)$ 是 $\tilde{x},\tilde{y}$ 的夹角余弦，由 Cauchy–Schwarz 落在 $[-1,1]$。

    **结论**：协方差是中心化特征的内积矩阵，相关性是夹角，白化是正交化。$\square$

半正定使 $\boldsymbol{\Sigma}$ 可特征分解，特征值是各主方向的方差，PCA 取最大的几个；白化后欧氏距离等于马氏距离，数值上用 Cholesky 因子 $LL^\top=\boldsymbol{\Sigma}$ 比求逆便宜（见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)）。

## 3. 常见分布与指数族

分布的名字来自场景，决定用途的却是结构。先列出机器学习用到的几种，再用指数族统一其矩与估计。

!!! abstract "定义 3.1（常见分布）"
    离散：伯努利（Bernoulli）$\mathrm{Ber}(\mu)$ 的 $p(x)=\mu^x(1-\mu)^{1-x}$（$x\in\{0,1\}$，$\mathbb{E}[x]=\mu$、$V[x]=\mu(1-\mu)$）；分类（categorical）$\mathrm{Cat}(\boldsymbol{\mu})$ 的 $p(x=k)=\mu_k$（$k\in\{1,\dots,K\}$，$\sum_k\mu_k=1$）。连续：高斯（Gaussian）$\mathcal{N}(\boldsymbol{\mu},\boldsymbol{\Sigma})$ 的 $p(\boldsymbol{x})=(2\pi)^{-D/2}|\boldsymbol{\Sigma}|^{-1/2}\exp\big(-\tfrac12(\boldsymbol{x}-\boldsymbol{\mu})^\top\boldsymbol{\Sigma}^{-1}(\boldsymbol{x}-\boldsymbol{\mu})\big)$（$\boldsymbol{x}\in\mathbb{R}^D$）；贝塔（Beta）$\mathrm{Beta}(\alpha,\beta)$ 的 $p(\mu)\propto\mu^{\alpha-1}(1-\mu)^{\beta-1}$（$\mathbb{E}[\mu]=\frac{\alpha}{\alpha+\beta}$）；狄利克雷（Dirichlet）$\mathrm{Dir}(\boldsymbol{\alpha})$ 的 $p(\boldsymbol{\pi})\propto\prod_k\pi_k^{\alpha_k-1}$（$\boldsymbol{\pi}$ 在 $K$ 维单纯形上，$\mathbb{E}[\pi_k]=\frac{\alpha_k}{\alpha_0}$、$\alpha_0=\sum_k\alpha_k$）；伽马（Gamma）$\mathrm{Gamma}(\alpha,\beta)$ 的 $p(\lambda)\propto\lambda^{\alpha-1}e^{-\beta\lambda}$（$\mathbb{E}[\lambda]=\frac{\alpha}{\beta}$、$V[\lambda]=\frac{\alpha}{\beta^2}$）。参数均为正，$\boldsymbol{\Sigma}$ 正定，$\mu\in(0,1)$、$\lambda>0$。

伯努利与分类分布描述「选择」，贝塔与狄利克雷描述「比例」，伽马描述正数（常作精度），高斯描述无界的加性噪声；将它们统一起来的是指数族（exponential family）。

!!! abstract "定理 3.1（指数族的对数配分函数）"
    设 $p(\boldsymbol{x}\mid\boldsymbol{\theta})=h(\boldsymbol{x})\exp(\boldsymbol{\theta}^\top\boldsymbol{\phi}(\boldsymbol{x})-A(\boldsymbol{\theta}))$，其中 $\boldsymbol{\theta}$ 为自然参数、$\boldsymbol{\phi}$ 为充分统计量、$A$ 为**对数配分函数**（log-partition function）；$\mathbb{E}_{\boldsymbol{\theta}}$ 表示在 $p(\boldsymbol{x}\mid\boldsymbol{\theta})$ 下取期望。在积分号下可求导时

    $$\nabla A(\boldsymbol{\theta})=\mathbb{E}_{\boldsymbol{\theta}}[\boldsymbol{\phi}(\boldsymbol{x})],\qquad \nabla^2A(\boldsymbol{\theta})=\mathrm{Cov}_{\boldsymbol{\theta}}[\boldsymbol{\phi}(\boldsymbol{x})]\succeq0,$$

    故 $A$ 凸；在正则条件下 $\boldsymbol{\theta}\mapsto\nabla A(\boldsymbol{\theta})$ 把自然参数映到矩参数 $\boldsymbol{m}=\mathbb{E}_{\boldsymbol{\theta}}[\boldsymbol{\phi}]$，逆映射由 $A$ 的凸共轭梯度给出。

??? note "证明"
    **要证**：$\nabla A=\mathbb{E}_{\boldsymbol{\theta}}[\boldsymbol{\phi}]$、$\nabla^2A=\mathrm{Cov}_{\boldsymbol{\theta}}[\boldsymbol{\phi}]\succeq0$，故 $A$ 凸且矩映射可逆。

    **已知**：归一化 $\int h\,e^{\boldsymbol{\theta}^\top\boldsymbol{\phi}}\,\mathrm{d}\boldsymbol{x}=e^{A(\boldsymbol{\theta})}$；积分号下可求导。

    **第一步（一阶导）**：两边求梯度得 $\int h\,e^{\boldsymbol{\theta}^\top\boldsymbol{\phi}}\boldsymbol{\phi}=e^{A}\nabla A$，除以 $e^{A}$ 即得。

    **第二步（二阶导）**：再求一次导得 $\int h\,e^{\boldsymbol{\theta}^\top\boldsymbol{\phi}}\boldsymbol{\phi}\boldsymbol{\phi}^\top=e^{A}(\nabla^2A+\nabla A\nabla A^\top)$，故 $\nabla^2A=\mathbb{E}[\boldsymbol{\phi}\boldsymbol{\phi}^\top]-\mathbb{E}[\boldsymbol{\phi}]\mathbb{E}[\boldsymbol{\phi}]^\top$。

    **第三步（凸性与对偶）**：协方差半正定（命题 2.1）故 $A$ 凸；记 $A^*$ 为 $A$ 的凸共轭，它的最优性条件恰为 $\boldsymbol{m}=\nabla A(\boldsymbol{\theta})$，故 $\nabla A^*$ 是 $\nabla A$ 的逆。

    **结论**：$A$ 像矩的生成函数，求导就是取矩；凸性保证自然参数与矩参数的换元可逆。$\square$

sigmoid 与 softmax 都是指数族的矩映射：Bernoulli 的 $A(\theta)=\ln(1+e^\theta)$、$\nabla A=\sigma(\theta)=\mu$，Categorical 的对应物正是 softmax，所以 logits 天然是自然参数。最大似然（maximum likelihood，MLE）的最优点把 $\nabla A$ 对齐到样本均值，估计退化成累加充分统计量 $\sum_n\boldsymbol{\phi}(\boldsymbol{x}_n)$（见[密度估计与 EM 算法](../../cs/ml/density-estimation.md)）；有有限维充分统计量的族只有指数族（Pitman–Darmois–Koopman 定理），充分性见[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](../statistics/sufficiency-crlb.md)。

## 4. 高斯的四条运算律

高斯的地位来自封闭性：边缘、条件、乘积与线性变换后仍是高斯，参数有闭式。四条合起来支撑线性回归、Kalman 滤波、高斯过程与深度生成模型的重参数化。

!!! abstract "定理 4.1（边缘与条件）"
    设 $(\boldsymbol{x},\boldsymbol{y})$ 联合高斯、$\boldsymbol{\Sigma}_{yy}$ 正定，均值分块为 $\boldsymbol{\mu}_x,\boldsymbol{\mu}_y$，协方差分块为 $\boldsymbol{\Sigma}_{xx},\boldsymbol{\Sigma}_{xy},\boldsymbol{\Sigma}_{yx},\boldsymbol{\Sigma}_{yy}$，则

    $$p(\boldsymbol{x})=\mathcal{N}(\boldsymbol{\mu}_x,\boldsymbol{\Sigma}_{xx}),\qquad p(\boldsymbol{x}\mid\boldsymbol{y})=\mathcal{N}\big(\boldsymbol{\mu}_x+\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}(\boldsymbol{y}-\boldsymbol{\mu}_y),\ \boldsymbol{\Sigma}_{xx}-\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}\boldsymbol{\Sigma}_{yx}\big).$$

??? note "证明"
    **要证**：边缘与条件如上。

    **已知**：精度矩阵 $\boldsymbol{\Lambda}=\boldsymbol{\Sigma}^{-1}$ 同块分块；记 Schur 补 $\boldsymbol{S}=\boldsymbol{\Sigma}_{xx}-\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}\boldsymbol{\Sigma}_{yx}$，分块求逆给出 $\boldsymbol{\Lambda}_{xx}=\boldsymbol{S}^{-1}$、$\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy}=-\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}$、$(\boldsymbol{\Lambda}_{yy}-\boldsymbol{\Lambda}_{yx}\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy})^{-1}=\boldsymbol{\Sigma}_{yy}$。

    **第一步（写二次型）**：记 $\tilde{\boldsymbol{x}}=\boldsymbol{x}-\boldsymbol{\mu}_x$、$\tilde{\boldsymbol{y}}=\boldsymbol{y}-\boldsymbol{\mu}_y$，联合密度的指数是 $-\tfrac12\tilde{\boldsymbol{x}}^\top\boldsymbol{\Lambda}_{xx}\tilde{\boldsymbol{x}}-\tilde{\boldsymbol{x}}^\top\boldsymbol{\Lambda}_{xy}\tilde{\boldsymbol{y}}-\tfrac12\tilde{\boldsymbol{y}}^\top\boldsymbol{\Lambda}_{yy}\tilde{\boldsymbol{y}}$。

    **第二步（对 $\boldsymbol{x}$ 配方）**：它等于 $-\tfrac12(\tilde{\boldsymbol{x}}+\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy}\tilde{\boldsymbol{y}})^\top\boldsymbol{\Lambda}_{xx}(\tilde{\boldsymbol{x}}+\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy}\tilde{\boldsymbol{y}})-\tfrac12\tilde{\boldsymbol{y}}^\top(\boldsymbol{\Lambda}_{yy}-\boldsymbol{\Lambda}_{yx}\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy})\tilde{\boldsymbol{y}}$，故中心为 $\boldsymbol{\mu}_x-\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy}\tilde{\boldsymbol{y}}$。

    **第三步（识别因子）**：由分块逆恒等式，$\boldsymbol{\Lambda}_{xx}^{-1}=\boldsymbol{S}$、$-\boldsymbol{\Lambda}_{xx}^{-1}\boldsymbol{\Lambda}_{xy}=\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}$，故中心为 $\boldsymbol{\mu}_x+\boldsymbol{\Sigma}_{xy}\boldsymbol{\Sigma}_{yy}^{-1}\tilde{\boldsymbol{y}}$，余项协方差为 $\boldsymbol{\Sigma}_{yy}$；第一因子对 $\boldsymbol{x}$ 积分为 $1$，联合密度分解为「条件 × 边缘」。

    **结论**：条件均值是 $\boldsymbol{y}$ 的仿射函数，条件协方差为 Schur 补 $\boldsymbol{S}\preceq\boldsymbol{\Sigma}_{xx}$ 且与 $\boldsymbol{x}$ 无关。$\square$

条件化减小方差；条件均值是 $\boldsymbol{y}$ 的仿射函数，所以高斯先验配线性观测的后验仍是高斯；Kalman 滤波与高斯过程回归的预测都靠它。

!!! abstract "定理 4.2（两个高斯密度的乘积）"
    设 $A,B\in\mathbb{R}^{D\times D}$ 都对称正定，则

    $$\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{a},A)\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{b},B)=c\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{m},C),$$

    其中 $C=(A^{-1}+B^{-1})^{-1}$、$\boldsymbol{m}=C(A^{-1}\boldsymbol{a}+B^{-1}\boldsymbol{b})$，标量 $c=\mathcal{N}(\boldsymbol{a}\mid\boldsymbol{b},A+B)$。

??? note "证明"
    **要证**：乘积仍是高斯，协方差 $C$、均值 $\boldsymbol{m}$、标量系数 $c$ 如上。

    **已知**：行列式引理 $|A|\,|B|\,|A^{-1}+B^{-1}|=|A+B|$；Woodbury 恒等式 $(A^{-1}+B^{-1})^{-1}=A(A+B)^{-1}B$；高斯积分为 $(2\pi)^{D/2}|C|^{1/2}$。

    **第一步（配方）**：两指数相加，二次项系数为 $A^{-1}+B^{-1}$，故协方差 $C$、众数 $\boldsymbol{m}=C(A^{-1}\boldsymbol{a}+B^{-1}\boldsymbol{b})$。

    **第二步（常数与归一化）**：指数常数是 $-\tfrac12\boldsymbol{a}^\top A^{-1}\boldsymbol{a}-\tfrac12\boldsymbol{b}^\top B^{-1}\boldsymbol{b}+\tfrac12\boldsymbol{m}^\top C^{-1}\boldsymbol{m}=-\tfrac12(\boldsymbol{a}-\boldsymbol{b})^\top(A+B)^{-1}(\boldsymbol{a}-\boldsymbol{b})$；分母 $|A|^{1/2}|B|^{1/2}|C|^{-1/2}=|A+B|^{1/2}$，两项合起来正是 $\mathcal{N}(\boldsymbol{a}\mid\boldsymbol{b},A+B)$。

    **结论**：高斯相乘 = 精度相加的贝叶斯更新；证据 $\mathcal{N}(\boldsymbol{a}\mid\boldsymbol{b},A+B)$ 是边际似然。$\square$

这是高斯–高斯共轭与 Kalman 一步更新的代数来源：先验精度与似然精度相加得到后验精度，均值被精度加权拉向数据。

!!! abstract "定理 4.3（线性变换、求和与采样）"
    若 $\boldsymbol{x}\sim\mathcal{N}(\boldsymbol{\mu},\boldsymbol{\Sigma})$，则 $\boldsymbol{y}=A\boldsymbol{x}+\boldsymbol{b}\sim\mathcal{N}(A\boldsymbol{\mu}+\boldsymbol{b},A\boldsymbol{\Sigma}A^\top)$；若 $\boldsymbol{x},\boldsymbol{y}$ 独立、均值分别为 $\boldsymbol{\mu}_x,\boldsymbol{\mu}_y$、协方差分别为 $\boldsymbol{\Sigma}_x,\boldsymbol{\Sigma}_y$，则 $\boldsymbol{x}+\boldsymbol{y}\sim\mathcal{N}(\boldsymbol{\mu}_x+\boldsymbol{\mu}_y,\boldsymbol{\Sigma}_x+\boldsymbol{\Sigma}_y)$；若 $AA^\top=\boldsymbol{\Sigma}$，则 $\boldsymbol{\mu}+A\boldsymbol{z}\sim\mathcal{N}(\boldsymbol{\mu},\boldsymbol{\Sigma})$（$\boldsymbol{z}\sim\mathcal{N}(0,I)$）。

??? note "证明"
    **要证**：三种运算的结果仍是高斯且参数如上。

    **已知**：特征函数 $\varphi_{\boldsymbol{x}}(\boldsymbol{t})=\mathbb{E}[e^{i\boldsymbol{t}^\top\boldsymbol{x}}]=\exp\big(i\boldsymbol{t}^\top\boldsymbol{\mu}-\tfrac12\boldsymbol{t}^\top\boldsymbol{\Sigma}\boldsymbol{t}\big)$；特征函数唯一决定分布；独立时特征函数相乘。

    **第一步（线性变换）**：$\varphi_{\boldsymbol{y}}(\boldsymbol{t})=e^{i\boldsymbol{t}^\top\boldsymbol{b}}\varphi_{\boldsymbol{x}}(A^\top\boldsymbol{t})=\exp\big(i\boldsymbol{t}^\top(A\boldsymbol{\mu}+\boldsymbol{b})-\tfrac12\boldsymbol{t}^\top A\boldsymbol{\Sigma}A^\top\boldsymbol{t}\big)$，正是 $\mathcal{N}(A\boldsymbol{\mu}+\boldsymbol{b},A\boldsymbol{\Sigma}A^\top)$ 的特征函数；取 $A$ 使 $AA^\top=\boldsymbol{\Sigma}$、$\boldsymbol{\mu}=0$ 即得采样公式。

    **第二步（求和）**：独立性给出 $\varphi_{\boldsymbol{x}+\boldsymbol{y}}=\varphi_{\boldsymbol{x}}\varphi_{\boldsymbol{y}}=\exp\big(i\boldsymbol{t}^\top(\boldsymbol{\mu}_x+\boldsymbol{\mu}_y)-\tfrac12\boldsymbol{t}^\top(\boldsymbol{\Sigma}_x+\boldsymbol{\Sigma}_y)\boldsymbol{t}\big)$。

    **结论**：高斯的封闭性由特征函数一眼看出；对协方差分解一次即可从标准正态造出任意高斯样本。$\square$

四条合起来是闭式推断机器：$O(D^3)$ 分解一次，采样 $O(D^2)$、条件化一次三角回代；线性回归、Kalman 滤波、高斯过程与概率 PCA 都是这四条的排列组合；变分自编码器（variational autoencoder，VAE）的重参数化（reparameterization）把随机性搬到标准正态噪声上。

## 5. 共轭先验、最大似然与 MAP

贝叶斯更新 $p(\theta\mid D)\propto p(D\mid\theta)p(\theta)$ 一般要算积分；若先验与似然同族，后验就是参数相加。设 $\theta$ 为参数、$D$ 为数据，最大后验（maximum a posteriori，MAP）估计为 $\hat\theta_{\mathrm{MAP}}=\arg\max_\theta p(\theta\mid D)$。

!!! abstract "定义 5.1（共轭先验）"
    若先验 $p(\theta)$ 与似然 $p(D\mid\theta)$ 使后验 $p(\theta\mid D)$ 与先验同族，则称 $p(\theta)$ 为似然的**共轭先验**（conjugate prior）。常用配对：Bernoulli/Binomial–Beta、Categorical–Dirichlet、高斯均值–高斯、高斯精度–Gamma、高斯协方差–逆 Wishart。

!!! abstract "定理 5.1（Beta–Bernoulli 与 Dirichlet–Categorical）"
    设 $\mu\sim\mathrm{Beta}(\alpha,\beta)$，$x_1,\dots,x_N$ 独立服从 $\mathrm{Ber}(\mu)$ 且其中有 $h$ 个 $1$，记 $D=(x_1,\dots,x_N)$，则 $\mu\mid D\sim\mathrm{Beta}(\alpha+h,\beta+N-h)$，且后验预测 $P(x_{N+1}=1\mid D)=\frac{\alpha+h}{\alpha+\beta+N}$。同理，$\boldsymbol{\pi}\sim\mathrm{Dir}(\boldsymbol{\alpha})$ 配 Categorical 计数 $\boldsymbol{n}=(n_1,\dots,n_K)$ 给出 $\boldsymbol{\pi}\mid D\sim\mathrm{Dir}(\boldsymbol{\alpha}+\boldsymbol{n})$。

??? note "证明"
    **要证**：后验是参数为 $(\alpha+h,\beta+N-h)$ 的 Beta，预测概率等于后验均值。

    **已知**：Beta 密度正比于 $\mu^{\alpha-1}(1-\mu)^{\beta-1}$；似然正比于 $\mu^{h}(1-\mu)^{N-h}$；$\mathrm{Beta}(a,b)$ 的均值为 $a/(a+b)$。

    **第一步（相乘）**：$p(\mu\mid D)\propto\mu^{h}(1-\mu)^{N-h}\cdot\mu^{\alpha-1}(1-\mu)^{\beta-1}=\mu^{\alpha+h-1}(1-\mu)^{\beta+N-h-1}$。

    **第二步（识别）**：右端是 $\mathrm{Beta}(\alpha+h,\beta+N-h)$ 的核，归一化即得后验；指数相加即先验伪计数加数据计数。

    **第三步（预测）**：$P(x_{N+1}=1\mid D)=\int\mu\,p(\mu\mid D)\,\mathrm{d}\mu=\mathbb{E}[\mu\mid D]=\frac{\alpha+h}{\alpha+\beta+N}$。

    **结论**：共轭把积分变成加法；预测概率是先验均值与样本频率的加权平均，权重由「先验样本量」$\alpha+\beta$ 决定。$\square$

这就是收缩：$\alpha+\beta$ 是先验的伪观测数，越小数据越容易推翻先验；$N\to\infty$ 时后验均值趋于 MLE $h/N$，先验的作用只体现在有限样本的偏差里。

!!! abstract "定理 5.2（MAP 是加正则的 MLE）"
    设 $\boldsymbol{y}=X\boldsymbol{w}+\boldsymbol{\epsilon}$，$\boldsymbol{\epsilon}\sim\mathcal{N}(0,\sigma^2I)$，先验 $\boldsymbol{w}\sim\mathcal{N}(0,\tau^2I)$，$X\in\mathbb{R}^{N\times D}$ 列满秩、$\sigma^2,\tau^2>0$。则 MAP 估计为 $\hat{\boldsymbol{w}}=(X^\top X+\lambda I)^{-1}X^\top\boldsymbol{y}$，$\lambda=\sigma^2/\tau^2$；$\tau^2\to\infty$ 时退化为最小二乘。

??? note "证明"
    **要证**：最大化对数后验等价于最小化 $\|\boldsymbol{y}-X\boldsymbol{w}\|^2/(2\sigma^2)+\|\boldsymbol{w}\|^2/(2\tau^2)$，其解是 $(X^\top X+\lambda I)^{-1}X^\top\boldsymbol{y}$。

    **已知**：高斯对数密度为 $-\frac{1}{2\sigma^2}\|\boldsymbol{y}-X\boldsymbol{w}\|^2+\text{常数}$；先验为 $-\frac{1}{2\tau^2}\|\boldsymbol{w}\|^2+\text{常数}$；$\nabla_{\boldsymbol{w}}\|\boldsymbol{y}-X\boldsymbol{w}\|^2=-2X^\top(\boldsymbol{y}-X\boldsymbol{w})$。

    **第一步（写目标）**：$\ln p(\boldsymbol{w}\mid\boldsymbol{y})=-\frac{1}{2\sigma^2}\|\boldsymbol{y}-X\boldsymbol{w}\|^2-\frac{1}{2\tau^2}\|\boldsymbol{w}\|^2+\text{常数}$。

    **第二步（求导置零）**：$-\frac{1}{\sigma^2}X^\top(\boldsymbol{y}-X\boldsymbol{w})-\frac{1}{\tau^2}\boldsymbol{w}=\boldsymbol{0}$，即 $(X^\top X+\frac{\sigma^2}{\tau^2}I)\boldsymbol{w}=X^\top\boldsymbol{y}$。

    **第三步（极限）**：$\tau^2\to\infty$ 时 $\lambda\to0$，方程化为正规方程 $X^\top X\boldsymbol{w}=X^\top\boldsymbol{y}$，即最小二乘（$X$ 列满秩时解唯一）。

    **结论**：高斯先验就是 $\ell_2$ 正则，强度等于「噪声方差 / 先验方差」；先验越确定，收缩越强。$\square$

换成拉普拉斯（Laplace）先验得到 $\ell_1$（稀疏），换成均匀先验得到 MLE：正则化（regularization）在贝叶斯语言里就是先验选择。MAP 是众数，后验均值才是贝叶斯答案，两者只在后验对称时重合；样本量增大后三者趋同。同一结论在[从数据到模型](models-from-data.md)的定理 2.2 以岭回归（ridge regression）的解出现。

## 6. 熵、KL 散度与采样

比较两个分布不能用欧氏距离：密度必须非负且积分为 $1$。熵度量不确定度，KL 散度度量「用 $p$ 编码来自 $q$ 的数据要多付多少代价」。

!!! abstract "定义 6.1（熵、交叉熵与 KL 散度）"
    设 $p,q$ 是同一空间上的概率密度（离散时为质量函数），$\mathbb{E}_q$ 表示按 $q$ 取期望。$H(X)=-\mathbb{E}_p[\ln p(X)]$ 为**熵**（entropy），连续时称微分熵，记作 $h(X)$；$H(q,p)=-\mathbb{E}_q[\ln p(X)]$ 为**交叉熵**（cross-entropy）；$\mathrm{KL}(q\|p)=\mathbb{E}_q\big[\ln\frac{q(X)}{p(X)}\big]=H(q,p)-H(q)$ 为 **KL 散度**（Kullback–Leibler divergence）。

$\mathrm{KL}(q\|p)$ 的期望在 $q$ 下取，方向固定；它等于交叉熵减熵。

!!! abstract "定理 6.1（KL 非负，但不是距离）"
    $\mathrm{KL}(q\|p)\ge0$，等号当且仅当 $q=p$ 几乎处处；KL 不对称、不满足三角不等式，故称散度。

??? note "证明"
    **要证**：KL 非负与等号条件。

    **已知**：Jensen 不等式 $\mathbb{E}[\ln Y]\le\ln\mathbb{E}[Y]$，$\ln$ 严格凹。

    **第一步（取负）**：$-\mathrm{KL}(q\|p)=\mathbb{E}_q\big[\ln\frac{p}{q}\big]\le\ln\mathbb{E}_q\big[\frac{p}{q}\big]=\ln\int p\,\mathrm{d}x=0$。

    **第二步（等号）**：严格凹的 Jensen 取等要求 $p/q$ 在 $q>0$ 处为常数，两边积分为 $1$ 迫使该常数为 $1$，即 $q=p$。

    **结论**：KL 是「对数似然差的期望」，非负但方向敏感，$\mathrm{KL}(q\|p)\ne\mathrm{KL}(p\|q)$ 是常态。$\square$

!!! abstract "定理 6.2（高斯的熵与 KL）"
    设 $X\sim\mathcal{N}(\boldsymbol{\mu},\boldsymbol{\Sigma})$ 为 $D$ 维高斯、$\boldsymbol{\Sigma}$ 正定，则 $h(X)=\tfrac12\ln\big((2\pi e)^D|\boldsymbol{\Sigma}|\big)$，且对 $\mathcal{N}_i=\mathcal{N}(\boldsymbol{\mu}_i,\boldsymbol{\Sigma}_i)$（$i=1,2$，协方差正定）有

    $$\mathrm{KL}(\mathcal{N}_1\|\mathcal{N}_2)=\tfrac12\Big[\operatorname{tr}(\boldsymbol{\Sigma}_2^{-1}\boldsymbol{\Sigma}_1)+(\boldsymbol{\mu}_2-\boldsymbol{\mu}_1)^\top\boldsymbol{\Sigma}_2^{-1}(\boldsymbol{\mu}_2-\boldsymbol{\mu}_1)-D+\ln\frac{|\boldsymbol{\Sigma}_2|}{|\boldsymbol{\Sigma}_1|}\Big].$$

??? note "证明"
    **要证**：两式。

    **已知**：$\ln p(\boldsymbol{x})=-\frac D2\ln(2\pi)-\tfrac12\ln|\boldsymbol{\Sigma}|-\tfrac12(\boldsymbol{x}-\boldsymbol{\mu})^\top\boldsymbol{\Sigma}^{-1}(\boldsymbol{x}-\boldsymbol{\mu})$；$\mathbb{E}\big[(\boldsymbol{x}-\boldsymbol{\mu})^\top\boldsymbol{\Sigma}^{-1}(\boldsymbol{x}-\boldsymbol{\mu})\big]=\operatorname{tr}(\boldsymbol{\Sigma}^{-1}\boldsymbol{\Sigma})=D$；记 $\mathbb{E}_i$ 为在 $\mathcal{N}_i$ 下的期望。

    **第一步（熵）**：$h=-\mathbb{E}[\ln p]=\frac D2\ln(2\pi)+\tfrac12\ln|\boldsymbol{\Sigma}|+\tfrac D2=\tfrac12\ln\big((2\pi e)^D|\boldsymbol{\Sigma}|\big)$。

    **第二步（KL 的两段）**：记 $q_i(\boldsymbol{x})=(\boldsymbol{x}-\boldsymbol{\mu}_i)^\top\boldsymbol{\Sigma}_i^{-1}(\boldsymbol{x}-\boldsymbol{\mu}_i)$（$i=1,2$），则 $2\mathrm{KL}=\mathbb{E}_1\big[\ln|\boldsymbol{\Sigma}_2|-\ln|\boldsymbol{\Sigma}_1|+q_2-q_1\big]$，其中 $\mathbb{E}_1[q_1]=D$，而 $\mathbb{E}_1[q_2]=\operatorname{tr}(\boldsymbol{\Sigma}_2^{-1}\boldsymbol{\Sigma}_1)+(\boldsymbol{\mu}_2-\boldsymbol{\mu}_1)^\top\boldsymbol{\Sigma}_2^{-1}(\boldsymbol{\mu}_2-\boldsymbol{\mu}_1)$（把 $\boldsymbol{x}-\boldsymbol{\mu}_2$ 拆成 $(\boldsymbol{x}-\boldsymbol{\mu}_1)+(\boldsymbol{\mu}_1-\boldsymbol{\mu}_2)$ 后交叉项期望为零）。

    **结论**：熵只通过 $\ln|\boldsymbol{\Sigma}|$ 依赖协方差；KL 的均值差被 $\boldsymbol{\Sigma}_2$ 加权，$\boldsymbol{\Sigma}_2$ 越小惩罚越重。$\square$

两处用法。交叉熵就是负对数似然：对独热标签 $y$，模型分布 $p_{\text{model}}$ 给出 $H(q,p)=-\ln p_{\text{model}}(y)$，softmax 配交叉熵的梯度因此化简为「预测减标签」。KL 的方向决定近似的性格：$\mathrm{KL}(q\|p)$ 惩罚 $q$ 在 $p$ 很小处放质量（mode-seeking，变分推断与 VAE 用），$\mathrm{KL}(p\|q)$ 惩罚 $q$ 漏掉 $p$ 的质量（mass-covering，矩匹配与期望传播用）；最大似然等价于最小化 $\mathrm{KL}(p_{\text{data}}\|p_\theta)$，其中 $p_{\text{data}}$ 为数据分布、$p_\theta$ 为模型分布。细节见[近似推断与配分函数](../../cs/ml/approximate-inference.md)。

采样有三条常用路径：逆变换把 $u\sim U(0,1)$ 映成 $x=F^{-1}(u)$（$F$ 为累积分布函数，可逆时精确）；Box–Muller 用两个均匀数造一对正态；Cholesky 线性变换用定理 4.3 造高斯向量。深度学习还要可微采样：重参数化把随机性移到标准正态噪声 $\boldsymbol{\epsilon}\sim\mathcal{N}(0,I)$ 上，梯度才能穿过采样层（见[蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)）。

## 例题

!!! example "例 4.1（二维高斯的边缘、条件与马氏距离）"
    设 $(X_1,X_2)$ 联合高斯，均值 $(1,-2)^\top$，协方差 $\begin{pmatrix}4&3\\3&9\end{pmatrix}$。求边缘 $p(x_1)$、条件方差 $V[x_1\mid x_2]$、$x_2=1$ 与 $x_2=5$ 时的条件均值、相关系数，以及点 $(2,1)^\top$ 到均值的马氏距离。

??? note "解答"
    相关系数 $\rho=\frac{3}{2\cdot3}=0.5$；边缘是 $\mathcal{N}(1,4)$，条件方差 $\sigma^2_{1\mid2}=4-\frac{3\cdot3}{9}=3$，与观测值无关。条件均值 $\mu_{1\mid2}=1+\frac{3}{9}(x_2+2)$：$x_2=1$ 时得 $2$；$x_2=5$ 时得 $1+\frac{7}{3}\approx3.333$。

    马氏距离：$\boldsymbol{d}=(1,3)^\top$，$\boldsymbol{\Sigma}^{-1}=\frac{1}{27}\begin{pmatrix}9&-3\\-3&4\end{pmatrix}$，$\boldsymbol{\Sigma}^{-1}\boldsymbol{d}=\frac{1}{27}(0,9)^\top=(0,\tfrac13)^\top$，故 $\boldsymbol{d}^\top\boldsymbol{\Sigma}^{-1}\boldsymbol{d}=3\cdot\tfrac13=1$——该点恰在一个标准差之外。

    条件方差 $3<4$ 正是定理 4.1 的 $\boldsymbol{S}\preceq\boldsymbol{\Sigma}_{xx}$；$x_2$ 与 $x_1$ 正相关，所以 $x_2$ 越大条件均值越大。

!!! example "例 5.1（Beta–Bernoulli 的收缩）"
    先验 $\mu\sim\mathrm{Beta}(2,3)$。先投 $10$ 次得 $7$ 次正面，再投 $100$ 次累计 $70$ 次正面。分别求先验均值、最大似然、后验均值、MAP 与后验标准差。

??? note "解答"
    先验均值 $\frac{2}{5}=0.4$；$10$ 次中 $7$ 次时最大似然为 $0.7$，后验 $\mathrm{Beta}(9,6)$，均值 $\frac{9}{15}=0.6$，MAP 为 $\frac{8}{13}\approx0.6154$，标准差 $\sqrt{\frac{54}{225\cdot16}}=\sqrt{0.015}\approx0.1225$。

    $100$ 次中 $70$ 次时后验 $\mathrm{Beta}(72,33)$：均值 $\frac{72}{105}\approx0.6857$，MAP $\frac{71}{103}\approx0.6893$，标准差 $\sqrt{\frac{2376}{105^2\cdot106}}\approx0.0451$。

    数据量增 $10$ 倍，后验均值从 $0.6$ 挪到 $0.6857$、逼近最大似然 $0.7$，标准差缩小到约 $0.37$ 倍；先验相当于 $5$ 个伪观测，其拉力被真实样本稀释。

## 习题

1. 证明全协方差公式 $\mathrm{Cov}[\boldsymbol{x}]=\mathbb{E}[\mathrm{Cov}[\boldsymbol{x}\mid\boldsymbol{y}]]+\mathrm{Cov}[\mathbb{E}[\boldsymbol{x}\mid\boldsymbol{y}]]$，并用等权混合 $\mathcal{N}(0,1)$ 与 $\mathcal{N}(4,1)$ 验证两边都等于 $5$。
2. 三类分类器取先验 $\mathrm{Dir}(1,1,1)$，观测计数为 $(10,4,2)$。求后验、后验均值与 MAP，并与 MLE 比较；若先验改为 $\mathrm{Dir}(2,2,2)$，后验均值与 MAP 怎么变？

??? note "习题答案"
    **1.** 记 $\boldsymbol{m}(\boldsymbol{y})=\mathbb{E}[\boldsymbol{x}\mid\boldsymbol{y}]$，则 $\mathbb{E}[\boldsymbol{m}]=\mathbb{E}[\boldsymbol{x}]$。由全期望公式 $\mathbb{E}[\boldsymbol{x}\boldsymbol{x}^\top]=\mathbb{E}\big[\mathbb{E}[\boldsymbol{x}\boldsymbol{x}^\top\mid\boldsymbol{y}]\big]=\mathbb{E}\big[\mathrm{Cov}[\boldsymbol{x}\mid\boldsymbol{y}]+\boldsymbol{m}\boldsymbol{m}^\top\big]$，减去 $\mathbb{E}[\boldsymbol{x}]\mathbb{E}[\boldsymbol{x}]^\top$ 即得。混合情形：组内为 $1$，组间 $\mathrm{Cov}[\boldsymbol{m}]=\frac{0^2+4^2}{2}-2^2=4$，合计 $5$；直接算 $\mathbb{E}[X^2]=9$、$\mathbb{E}[X]=2$，也得 $9-4=5$。

    **2.** 后验 $\mathrm{Dir}(11,5,3)$，$\alpha_0=19$，均值 $(\frac{11}{19},\frac{5}{19},\frac{3}{19})\approx(0.5789,0.2632,0.1579)$；MAP 为 $(\frac{10}{16},\frac{4}{16},\frac{2}{16})=(0.625,0.25,0.125)$，与 MLE 相同，因为均匀先验的 $\alpha_k-1=0$ 不改变众数。改成 $\mathrm{Dir}(2,2,2)$ 后后验 $\mathrm{Dir}(12,6,4)$：均值 $(\frac{12}{22},\frac{6}{22},\frac{4}{22})\approx(0.5455,0.2727,0.1818)$，MAP $(\frac{11}{20},\frac{5}{20},\frac{3}{20})=(0.55,0.25,0.2)$——先验把估计拉向均匀。

## 相关页面

- 同模块：[线性代数与矩阵分解](linear-algebra.md)：协方差矩阵的谱分解与白化所需的矩阵工具（第 2 节）。
- 先修：[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)：期望、方差、协方差的运算与相关系数的界（第 1–2 节）。
- 后续/应用：[密度估计与 EM 算法](../../cs/ml/density-estimation.md)：把分布当作模型做最大似然与隐变量拟合（第 3、5 节）。
