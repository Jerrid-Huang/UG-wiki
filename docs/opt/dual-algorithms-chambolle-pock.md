# 原始–对偶混合梯度与 Chambolle–Pock

对偶近似点梯度法要求 $f$ 强凸，才能让 $f^{*}$ 光滑；把原问题写成极小–极大问题之后，两类变量可以各走一步近似点算子，对 $f$ 只要求凸。本页给出原始–对偶混合梯度算法（PDHG）与它的 Chambolle–Pock 变体，再用部分原始–对偶间隙证明遍历平均的 $\mathcal{O}(1/N)$ 速率与点列本身的收敛。

!!! tip "前置与后续"
    前置：[从原问题到对偶问题](dual-algorithms-dual-problem.md) 中的分离形式与对偶问题 $(D)$，[对偶近似点梯度法](dual-algorithms-proximal.md) 中的 Moreau 分解与近似点步，[Slater 条件与鞍点](duality-strong.md) 中的鞍点刻画。本页是[对偶算法](dual-algorithms.md) 这一组的第三篇；后续：[交替方向乘子法](admm.md) 把同样的交替结构用到分块问题上，加速与下界的讨论见[重球法与 Nesterov 加速](gradient-accelerated-momentum.md)。

## 1. 极小–极大问题与鞍点

由于 $h$ 闭凸，$h^{**}=h$，原问题可以写成一个极小–极大问题，即鞍点问题：

$$(\mathrm{LPD})\quad\min_{\boldsymbol{x}}\max_{\boldsymbol{z}}\ \psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z})=f(\boldsymbol{x})-h^{*}(\boldsymbol{z})+\boldsymbol{z}^TA\boldsymbol{x}.$$

另一种常用写法是对约束问题直接构造拉格朗日函数 $(\mathrm{LP})\ \min_{\boldsymbol{x},\boldsymbol{y}}\max_{\boldsymbol{z}}\ f(\boldsymbol{x})+h(\boldsymbol{y})+\boldsymbol{z}^T(A\boldsymbol{x}-\boldsymbol{y})$。对凸问题，强对偶成立时求原问题的最小值等价于求 $L$ 的鞍点；但 min–max 本身属于困难的一类问题，非凸情形下鞍点结构异常复杂，故以下只讨论 $f,h$ 均为凸函数的情形。

!!! abstract "定义 1.1（鞍点）"
    设 $X,Z$ 分别是 $\boldsymbol{x},\boldsymbol{z}$ 的取值空间。若 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 满足

    $$\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}),\qquad\forall\boldsymbol{x}\in X,\ \boldsymbol{z}\in Z,$$

    则称它为 $(\mathrm{LPD})$ 的一个**鞍点**（saddle point）：对固定的 $\hat{\boldsymbol{z}}$ 它关于 $\boldsymbol{x}$ 极小，对固定的 $\hat{\boldsymbol{x}}$ 它关于 $\boldsymbol{z}$ 极大。

## 2. PDHG 的两步近似点梯度

PDHG 的思想是分别对两类变量做近似点梯度：先固定 $\boldsymbol{x}^k$ 对 $\boldsymbol{z}$ 做近似点梯度上升，再固定更新后的 $\boldsymbol{z}^{k+1}$ 对 $\boldsymbol{x}$ 做近似点梯度下降。两步都写成带二次正则的极值问题，从而可以化为近似点算子。

!!! abstract "命题 2.1（PDHG 的近似点形式）"
    设步长 $\alpha_k,\delta_k>0$。迭代

    $$\boldsymbol{z}^{k+1}=\arg\max_{\boldsymbol{z}}\left\{-h^{*}(\boldsymbol{z})+\left\langle A\boldsymbol{x}^{k},\boldsymbol{z}-\boldsymbol{z}^{k}\right\rangle-\frac{1}{2\delta_k}\|\boldsymbol{z}-\boldsymbol{z}^{k}\|_2^2\right\},\qquad \boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+(A^T\boldsymbol{z}^{k+1})^T(\boldsymbol{x}-\boldsymbol{x}^{k})+\frac{1}{2\alpha_k}\|\boldsymbol{x}-\boldsymbol{x}^{k}\|_2^2\right\}$$

    等价于 $\boldsymbol{z}^{k+1}=\operatorname{prox}_{\delta_kh^{*}}(\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k})$ 与 $\boldsymbol{x}^{k+1}=\operatorname{prox}_{\alpha_kf}(\boldsymbol{x}^{k}-\alpha_kA^T\boldsymbol{z}^{k+1})$，其中 $\alpha_k,\delta_k$ 分别是原始变量与对偶变量的步长。

??? note "推导"
    **要证**：命题 2.1 中两个带二次正则的极值问题，分别等于 $\operatorname{prox}_{\delta_kh^{*}}(\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k})$ 与 $\operatorname{prox}_{\alpha_kf}(\boldsymbol{x}^{k}-\alpha_kA^T\boldsymbol{z}^{k+1})$。

    **已知**：邻近算子的定义与存在唯一性（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 定义 1.1、定理 2.1）；$\boldsymbol{z}$ 半步是**极大化**，$\boldsymbol{x}$ 半步是**极小化**；$f,h^{*}$ 适当闭凸。

    **第一步：配方，把交叉项并进平方。** 这一步的目的是把 $\langle A\boldsymbol{x}^{k},\boldsymbol{z}-\boldsymbol{z}^{k}\rangle$ 吸收到以 $\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k}$ 为中心的平方里。取 $\boldsymbol{a}=\boldsymbol{z}-\boldsymbol{z}^{k}$、$\boldsymbol{c}=-\delta_kA\boldsymbol{x}^{k}$，由 $\|\boldsymbol{a}+\boldsymbol{c}\|_2^2=\|\boldsymbol{a}\|_2^2+2\boldsymbol{a}^T\boldsymbol{c}+\|\boldsymbol{c}\|_2^2$ 再除以 $-2\delta_k$，得

    $$-\frac{1}{2\delta_k}\left\|\boldsymbol{z}-\boldsymbol{z}^{k}-\delta_kA\boldsymbol{x}^{k}\right\|_2^2=-\frac{1}{2\delta_k}\|\boldsymbol{z}-\boldsymbol{z}^{k}\|_2^2+\left\langle A\boldsymbol{x}^{k},\boldsymbol{z}-\boldsymbol{z}^{k}\right\rangle-\frac{\delta_k}{2}\left\|A\boldsymbol{x}^{k}\right\|_2^2.$$

    **第二步：删去与 $\boldsymbol{z}$ 无关的项，认出 $\boldsymbol{z}$ 半步是近似点算子。** 上式末项与 $\boldsymbol{z}$ 无关，故对偶半步的极大化等价于极大化 $-h^{*}(\boldsymbol{z})-\frac{1}{2\delta_k}\|\boldsymbol{z}-\boldsymbol{z}^{k}-\delta_kA\boldsymbol{x}^{k}\|_2^2$，也就是极小化

    $$h^{*}(\boldsymbol{z})+\frac{1}{2\delta_k}\left\|\boldsymbol{z}-\left(\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k}\right)\right\|_2^2.$$

    按定义这正是 $\operatorname{prox}_{\delta_kh^{*}}(\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k})$：把邻近算子的定义 $h(\boldsymbol{z})+\frac{1}{2t}\|\boldsymbol{z}-\boldsymbol{u}\|_2^2$ 中的 $t$ 取 $\delta_k$、$\boldsymbol{u}$ 取 $\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k}$ 即可对上。

    **第三步：原始半步同理，只差一个符号。** 现在是极小化，中心点为 $\boldsymbol{x}^{k}-\alpha_kA^T\boldsymbol{z}^{k+1}$。同法展开（取 $\boldsymbol{a}=\boldsymbol{x}-\boldsymbol{x}^{k}$、$\boldsymbol{c}=\alpha_kA^T\boldsymbol{z}^{k+1}$）

    $$\frac{1}{2\alpha_k}\left\|\boldsymbol{x}-\boldsymbol{x}^{k}+\alpha_kA^T\boldsymbol{z}^{k+1}\right\|_2^2=\frac{1}{2\alpha_k}\|\boldsymbol{x}-\boldsymbol{x}^{k}\|_2^2+(A^T\boldsymbol{z}^{k+1})^T(\boldsymbol{x}-\boldsymbol{x}^{k})+\frac{\alpha_k}{2}\left\|A^T\boldsymbol{z}^{k+1}\right\|_2^2,$$

    末项与 $\boldsymbol{x}$ 无关，故 $\boldsymbol{x}^{k+1}=\operatorname{prox}_{\alpha_kf}(\boldsymbol{x}^{k}-\alpha_kA^T\boldsymbol{z}^{k+1})$（取 $t=\alpha_k$、$\boldsymbol{u}=\boldsymbol{x}^{k}-\alpha_kA^T\boldsymbol{z}^{k+1}$）。

    **结论**：PDHG 每一步只用到 $f$ 与 $h^{*}$ 的近似点算子，从不需要计算 $h(A\boldsymbol{x})$ 的近似点。$\square$

## 3. Chambolle–Pock 的外推

原始变量与对偶变量的更新顺序无关紧要：先更新原始变量等价于在另一初值下先更新对偶变量。但 PDHG 的收敛性需要较强条件，某些情形下未必收敛；Chambolle–Pock 算法只在 PDHG 的对偶半步里把 $\boldsymbol{x}^{k}$ 换成外推点 $\boldsymbol{y}^{k}$。

!!! abstract "命题 3.1（Chambolle–Pock 迭代）"
    取常步长 $\alpha_k=t$、$\delta_k=s$，初值 $\boldsymbol{y}^{0}=\boldsymbol{x}^{0}$，交替执行

    $$\boldsymbol{z}^{k+1}=\operatorname{prox}_{sh^{*}}\left(\boldsymbol{z}^{k}+sA\boldsymbol{y}^{k}\right),\quad \boldsymbol{x}^{k+1}=\operatorname{prox}_{tf}\left(\boldsymbol{x}^{k}-tA^T\boldsymbol{z}^{k+1}\right),\quad \boldsymbol{y}^{k+1}=2\boldsymbol{x}^{k+1}-\boldsymbol{x}^{k}=\boldsymbol{x}^{k+1}+\theta_k\left(\boldsymbol{x}^{k+1}-\boldsymbol{x}^{k}\right),$$

    与 PDHG 的唯一差别是多了一个外推步 $\boldsymbol{y}^{k+1}$，这里取 $\theta_k=1$。

外推把 $\boldsymbol{x}$ 的历史带进对偶更新，使算法在 $st\|A\|_2^2<1$ 时对任意闭凸 $f,h$（只要鞍点存在）收敛，见第 5 节。 以本页例 1.1 的 LASSO 为例，Chambolle–Pock 与 PDHG 的差别只是把对偶半步里的 $\boldsymbol{x}^{k}$ 换成 $\boldsymbol{y}^{k}$，即 $\boldsymbol{z}^{k+1}=(\boldsymbol{z}^{k}+\delta_kA\boldsymbol{y}^{k}-\delta_k\boldsymbol{b})/(\delta_k+1)$，原始半步仍是 $\operatorname{prox}_{\alpha_k\mu\|\cdot\|_1}$；两种格式只差这一个外推点，可以在同一初值下直接比较收敛曲线。

## 4. 部分原始–对偶间隙

要谈收敛，先要有度量“离鞍点多远”的尺子。这里用**部分原始–对偶间隙**：把对偶变量的收益在 $B_2$ 内全部兑现、把原始变量的代价在 $B_1$ 内压到最低，剩下的差就是间隙。

!!! abstract "定义 4.1（部分原始–对偶间隙）"
    设 $B_1\subset X$、$B_2\subset Z$ 非空，称

    $$G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})=\max_{\boldsymbol{z}'\in B_2}\psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z}')-\min_{\boldsymbol{x}'\in B_1}\psi_{\mathrm{PD}}(\boldsymbol{x}',\boldsymbol{z})$$

    为**部分原始–对偶间隙**（partial primal–dual gap）。它非负且在鞍点处为零，故可以当作最优性残差。

!!! abstract "命题 4.1（间隙的非负性与零点）"
    若 $B_1\times B_2$ 含 $(\mathrm{LPD})$ 的一个鞍点 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$，则对一切 $(\boldsymbol{x},\boldsymbol{z})\in X\times Z$ 有 $G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge0$，且 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$。

??? note "证明"
    **要证**：$G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge0$ 对一切 $(\boldsymbol{x},\boldsymbol{z})\in X\times Z$ 成立，且 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$。

    **已知**：部分原始–对偶间隙的定义（定义 4.1）；鞍点定义（定义 1.1）：$\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z})$ 对一切 $\boldsymbol{x}\in X$、$\boldsymbol{z}\in Z$ 成立；$(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\in B_1\times B_2$。

    **第一步：用鞍点作“替身”，把间隙化成四项之差。** 因为 $\hat{\boldsymbol{z}}\in B_2$、$\hat{\boldsymbol{x}}\in B_1$ 都落在取极值的集合里，上确界不小于“取到某个具体点”的值，下确界不大于它，故

    $$G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})-\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z})=\left(\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})-\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\right)+\left(\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})-\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z})\right).$$

    **第二步：两个括号由鞍点不等式非负，故 $G\ge0$。** 第一个括号 $\ge0$ 就是鞍点定义里“固定 $\hat{\boldsymbol{z}}$ 时 $\psi_{\mathrm{PD}}(\cdot,\hat{\boldsymbol{z}})$ 在 $\hat{\boldsymbol{x}}$ 处取极小”那一条（$\boldsymbol{x}\in X$），第二个括号 $\ge0$ 是“固定 $\hat{\boldsymbol{x}}$ 时 $\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\cdot)$ 在 $\hat{\boldsymbol{z}}$ 处取极大”那一条（$\boldsymbol{z}\in Z$）。相加得 $G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge0$。

    **第三步：在鞍点处把间隙收到零。** 取 $(\boldsymbol{x},\boldsymbol{z})=(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$：由鞍点不等式，$B_2$ 内的一切 $\boldsymbol{z}'$ 满足 $\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}')\le\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$，故上确界就是 $\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$；同理 $B_1$ 内的一切 $\boldsymbol{x}'$ 满足 $\psi_{\mathrm{PD}}(\boldsymbol{x}',\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$，故下确界也是它。两者相减得 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$。

    **结论**：部分原始–对偶间隙是非负的最优性残差，且在鞍点处恰好为零，故可用它度量迭代点离鞍点有多远。$\square$

反过来，若 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\in\operatorname{int}(B_1\times B_2)$ 且间隙为零，则它必是鞍点（习题 2），故间隙为零在有内点的情形下可作为鞍点的判据。

## 5. 收敛性

!!! abstract "定理 5.1（Chambolle–Pock 的收敛性）"
    设 $f,h$ 为闭凸函数，$(\mathrm{LPD})$ 存在鞍点 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$。在命题 3.1 的迭代中取常步长 $\alpha_k=t$、$\delta_k=s$ 且 $st<\frac{1}{L}$，其中 $L=\|A\|_2^2$，则序列 $\{(\boldsymbol{x}^{k},\boldsymbol{z}^{k})\}$ 具有下列性质：
    (a) 取 $C=(1-Lst)^{-1}$（因 $Lst<1$，有 $C>1$），对一切 $k$ 有

    $$\frac{\|\boldsymbol{x}^{k}-\hat{\boldsymbol{x}}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k}-\hat{\boldsymbol{z}}\|_2^2}{2s}\le C\left(\frac{\|\boldsymbol{x}^{0}-\hat{\boldsymbol{x}}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{0}-\hat{\boldsymbol{z}}\|_2^2}{2s}\right);$$

    (b) 记遍历平均 $\bar{\boldsymbol{x}}^{N}=\frac{1}{N}\sum_{k=1}^{N}\boldsymbol{x}^{k}$、$\bar{\boldsymbol{z}}^{N}=\frac{1}{N}\sum_{k=1}^{N}\boldsymbol{z}^{k}$，则对任意 $B_1\times B_2\subset X\times Z$，

    $$G_{B_1\times B_2}(\bar{\boldsymbol{x}}^{N},\bar{\boldsymbol{z}}^{N})\le\frac{D(B_1,B_2)}{N},\qquad D(B_1,B_2)=\sup_{(\boldsymbol{x},\boldsymbol{z})\in B_1\times B_2}\left\{\frac{\|\boldsymbol{x}-\boldsymbol{x}^{0}\|_2^2}{2t}+\frac{\|\boldsymbol{z}-\boldsymbol{z}^{0}\|_2^2}{2s}\right\},$$

    且 $\{(\bar{\boldsymbol{x}}^{N},\bar{\boldsymbol{z}}^{N})\}$ 的聚点是 $(\mathrm{LPD})$ 的一个鞍点；
    (c) 存在 $(\mathrm{LPD})$ 的一个鞍点 $(\boldsymbol{x}^{*},\boldsymbol{z}^{*})$，使 $\boldsymbol{x}^{k}\to\boldsymbol{x}^{*}$、$\boldsymbol{z}^{k}\to\boldsymbol{z}^{*}$。

这三条各有分工：(a) 是能量意义下的有界性，$C$ 只比 $1$ 大一点；(b) 是平均意义下的 $\mathcal{O}(1/N)$ 速率，$D$ 只依赖初值与步长；(c) 说明点列本身收敛，但这里没有给出点列的速率，非强凸情形下一般也没有更好的速率。步长条件 $st\|A\|_2^2<1$ 与[从原问题到对偶问题](dual-algorithms-dual-problem.md) 中复合项的 Lipschitz 常数 $\frac{\|A\|_2^2}{\mu}$ 同源：$A$ 越大，可用步长越小。

## 例题

!!! example "例 1.1（LASSO 的 PDHG 一步）"
    设 $A=I_2$、$\boldsymbol{b}=(3,-0.5)^T$、$\mu=1$，求解 LASSO 问题 $\min_{\boldsymbol{x}}\mu\|\boldsymbol{x}\|_1+\frac{1}{2}\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$。取 $\boldsymbol{x}^{0}=\boldsymbol{z}^{0}=\boldsymbol{0}$、步长 $\alpha_0=\delta_0=1$，用 PDHG 算一步。

??? note "解答"
    取 $f(\boldsymbol{x})=\mu\|\boldsymbol{x}\|_1$、$h(\boldsymbol{y})=\frac{1}{2}\|\boldsymbol{y}-\boldsymbol{b}\|_2^2$。由 $h^{*}(\boldsymbol{z})=\frac{1}{2}\|\boldsymbol{z}\|_2^2+\boldsymbol{b}^T\boldsymbol{z}$（上确界在 $\boldsymbol{y}=\boldsymbol{z}+\boldsymbol{b}$ 处取到），对偶半步为

    $$\boldsymbol{z}^{k+1}=\frac{\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k}-\delta_k\boldsymbol{b}}{1+\delta_k}=\frac{(-3,\ 0.5)^T}{2}=(-1.5,\ 0.25)^T.$$

    原始半步是软阈值（soft-thresholding）：$\boldsymbol{x}^{k+1}=S_{\mu\alpha_k}\left(\boldsymbol{x}^{k}-\alpha_kA^T\boldsymbol{z}^{k+1}\right)=S_1\left((1.5,\ -0.25)^T\right)=(0.5,\ 0)$，其中 $S_{\lambda}(t)=\operatorname{sgn}(t)\max\{|t|-\lambda,0\}$。

    一步之后 $\boldsymbol{z}$ 已经指向 $-\boldsymbol{b}$ 方向，而 $\boldsymbol{x}$ 的分量 $0.5$ 恰好是 $1.5$ 减去阈值 $1$，另一个分量被压到 $0$。

!!! example "例 1.2（步长条件的检查）"
    设 $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，问 Chambolle–Pock 的等步长 $(t,s)=(0.4,0.4)$ 与 $(0.6,0.6)$ 是否满足定理 5.1 的条件；若把 $A$ 的每个元素乘以 $2$，结论如何变化？

??? note "解答"
    $A^TA=\operatorname{diag}(1,4)$，故 $L=\|A\|_2^2=4$，条件是 $st<\frac{1}{4}=0.25$。$(0.4,0.4)$ 给出 $st=0.16<0.25$，满足；$(0.6,0.6)$ 给出 $st=0.36>0.25$，不满足。若 $A\leftarrow2A$，则 $L\leftarrow4L=16$，条件收紧为 $st<0.0625$，步长必须缩小到原来的四分之一。

## 习题

1. 设 $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，给出两组满足定理 5.1 的等步长 $(t,t)$。

2. 设 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\in\operatorname{int}(B_1\times B_2)$ 且 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$，证明 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 是 $(\mathrm{LPD})$ 的鞍点。

3. 在例 1.2 的 $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$ 下取等步长 $(t,s)=(0.4,0.4)$，算出定理 5.1(a) 中的 $C$；再说明 $st\to0$ 时 $C\to1$。

??? note "习题答案"
    **1.** $L=\|A\|_2^2=4$，条件为 $t^2<0.25$ 即 $t<0.5$，例如 $t=0.4$ 或 $t=0.1$。

    **2.** 由内点性，间隙中的上确界与下确界分别在 $B_2$、$B_1$ 的内部取到，于是 $\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}')$ 在 $\hat{\boldsymbol{z}}$ 处取极大、$\psi_{\mathrm{PD}}(\boldsymbol{x}',\hat{\boldsymbol{z}})$ 在 $\hat{\boldsymbol{x}}$ 处取极小；又间隙为零说明两者相等，故鞍点不等式成立。

    **3.** $st=0.16$、$L=4$，故 $Lst=0.64$、$C=(1-0.64)^{-1}=\frac{25}{9}\approx2.78$。$st\to0$ 时 $Lst\to0$，从而 $C\to1$，与 “$C$ 只比 $1$ 大一点” 的说法吻合。

## 相关页面

- 概览：[对偶算法](dual-algorithms.md)
- 兄弟页：[从原问题到对偶问题](dual-algorithms-dual-problem.md)、[对偶近似点梯度法](dual-algorithms-proximal.md)
- 先修：[对偶理论](duality.md)、[梯度类方法与加速](gradient-accelerated.md)
- 后续：[交替方向乘子法](admm.md)、[增广拉格朗日函数法](alm.md)
- 相关：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../math/numerical-linear-algebra/svd.md)
