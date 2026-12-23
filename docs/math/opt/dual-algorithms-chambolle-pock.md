# 原始–对偶混合梯度与 Chambolle–Pock

对偶近似点梯度法靠 $f$ 的强凸性保证共轭函数光滑；把原问题写成极小–极大问题后，两类变量可以各走一步近似点算子，对 $f$ 只要求凸。本页给出原始–对偶混合梯度法（primal–dual hybrid gradient，PDHG）与带外推的 Chambolle–Pock 算法，并定义部分原始–对偶间隙、证明遍历平均的 $\mathcal{O}(1/N)$ 速率。

!!! tip "前置与后续"
    前置：[从原问题到对偶问题](dual-algorithms-dual-problem.md) 中的分离形式与对偶问题，[对偶近似点梯度法](dual-algorithms-proximal.md) 中的近似点步，[Slater 条件与鞍点](duality-strong.md) 中的鞍点刻画。后续：[交替方向乘子法](admm.md) 与[重球法与 Nesterov 加速](gradient-accelerated-momentum.md)。

## 1. 极小–极大问题与鞍点

设 $f$ 与 $h$ 分别是 $\mathbb{R}^n$ 与 $\mathbb{R}^m$ 上的适当闭凸函数，$A\in\mathbb{R}^{m\times n}$，记 $h^{*}(\boldsymbol{z})=\sup_{\boldsymbol{y}}\{\boldsymbol{z}^{\top}\boldsymbol{y}-h(\boldsymbol{y})\}$ 为 $h$ 的共轭函数。原问题是 $(P)\quad\min_{\boldsymbol{x}} f(\boldsymbol{x})+h(A\boldsymbol{x})$。因为 $h$ 闭凸，$h^{**}=h$，所以 $(P)$ 可写成极小–极大问题

$$(\mathrm{LPD})\quad \min_{\boldsymbol{x}}\max_{\boldsymbol{z}}\ \psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z})=f(\boldsymbol{x})-h^{*}(\boldsymbol{z})+\boldsymbol{z}^{\top}A\boldsymbol{x}.$$

以下只讨论 $f,h$ 均为凸函数的情形；非凸时这类极小–极大问题的结构会复杂得多。

!!! abstract "定义 1.1（鞍点）"
    设 $X=\mathbb{R}^n$、$Z=\mathbb{R}^m$ 分别是 $\boldsymbol{x}$、$\boldsymbol{z}$ 的取值空间。若 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 满足

    $$\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}),\qquad\forall\boldsymbol{x}\in X,\ \boldsymbol{z}\in Z,$$

    则称它为 $(\mathrm{LPD})$ 的一个**鞍点**（saddle point）：对固定的 $\hat{\boldsymbol{z}}$ 它关于 $\boldsymbol{x}$ 极小，对固定的 $\hat{\boldsymbol{x}}$ 它关于 $\boldsymbol{z}$ 极大。

鞍点的原始分量给出 $(P)$ 的最优解，对偶分量给出对偶问题的最优解；后续的算法都围绕寻找鞍点展开。

## 2. PDHG 的两步近似点梯度

直接对 $(P)$ 用近似点梯度法要计算 $h(A\boldsymbol{x})$ 的近似点算子，而它一般没有闭式解。PDHG 改为交替对两类变量各做一次近似点步：先固定 $\boldsymbol{x}^k$ 对 $\boldsymbol{z}$ 做近似点上升，再固定更新后的 $\boldsymbol{z}^{k+1}$ 对 $\boldsymbol{x}$ 做近似点下降。

!!! abstract "定义 2.1（原始–对偶混合梯度法，PDHG）"
    取步长 $\alpha_k,\delta_k>0$ 与初值 $(\boldsymbol{x}^0,\boldsymbol{z}^0)$，交替执行

    $$\boldsymbol{z}^{k+1}=\operatorname{prox}_{\delta_k h^{*}}\left(\boldsymbol{z}^{k}+\delta_k A\boldsymbol{x}^{k}\right),\qquad \boldsymbol{x}^{k+1}=\operatorname{prox}_{\alpha_k f}\left(\boldsymbol{x}^{k}-\alpha_k A^{\top}\boldsymbol{z}^{k+1}\right).$$

    其中 $\operatorname{prox}_{tg}(\boldsymbol{u})=\arg\min_{\boldsymbol{w}}\{g(\boldsymbol{w})+\frac{1}{2t}\|\boldsymbol{w}-\boldsymbol{u}\|_2^2\}$ 是 $g$ 的**邻近算子**（proximal operator），其变分刻画见[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 2.1。

!!! abstract "命题 2.1（PDHG 的二次正则形式）"
    定义 2.1 的两个半步分别等价于

    $$\boldsymbol{z}^{k+1}=\arg\max_{\boldsymbol{z}}\left\{-h^{*}(\boldsymbol{z})+\langle A\boldsymbol{x}^{k},\boldsymbol{z}-\boldsymbol{z}^{k}\rangle-\frac{1}{2\delta_k}\|\boldsymbol{z}-\boldsymbol{z}^{k}\|_2^2\right\},\qquad \boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+(A^{\top}\boldsymbol{z}^{k+1})^{\top}(\boldsymbol{x}-\boldsymbol{x}^{k})+\frac{1}{2\alpha_k}\|\boldsymbol{x}-\boldsymbol{x}^{k}\|_2^2\right\}.$$

??? note "推导"
    **要证**：定义 2.1 的两个邻近算子更新分别等价于上述两个带二次正则的极值问题。

    **已知**：邻近算子的定义（定义 2.1 下方）与恒等式 $\|\boldsymbol{p}-\boldsymbol{q}\|_2^2=\|\boldsymbol{p}\|_2^2-2\langle\boldsymbol{p},\boldsymbol{q}\rangle+\|\boldsymbol{q}\|_2^2$。

    **第一步（$\boldsymbol{z}$ 半步配方）**：把定义 2.1 的 $\boldsymbol{z}$ 更新写成极小化并展开平方：

    $$h^{*}(\boldsymbol{z})+\frac{1}{2\delta_k}\|\boldsymbol{z}-(\boldsymbol{z}^{k}+\delta_k A\boldsymbol{x}^{k})\|_2^2=h^{*}(\boldsymbol{z})-\langle A\boldsymbol{x}^{k},\boldsymbol{z}-\boldsymbol{z}^{k}\rangle+\frac{1}{2\delta_k}\|\boldsymbol{z}-\boldsymbol{z}^{k}\|_2^2+\frac{\delta_k}{2}\|A\boldsymbol{x}^{k}\|_2^2.$$

    末项与 $\boldsymbol{z}$ 无关，故极小点就是所给极大化问题的解。

    **第二步（$\boldsymbol{x}$ 半步配方）**：同法展开

    $$f(\boldsymbol{x})+\frac{1}{2\alpha_k}\|\boldsymbol{x}-(\boldsymbol{x}^{k}-\alpha_k A^{\top}\boldsymbol{z}^{k+1})\|_2^2=f(\boldsymbol{x})+\langle A^{\top}\boldsymbol{z}^{k+1},\boldsymbol{x}-\boldsymbol{x}^{k}\rangle+\frac{1}{2\alpha_k}\|\boldsymbol{x}-\boldsymbol{x}^{k}\|_2^2+\frac{\alpha_k}{2}\|A^{\top}\boldsymbol{z}^{k+1}\|_2^2,$$

    末项与 $\boldsymbol{x}$ 无关，故极小点就是所给极小化问题的解。

    **结论**：两个邻近算子更新与带二次正则的极值问题等价。$\square$

每步的代价是一次 $A\boldsymbol{x}$ 与 $A^{\top}\boldsymbol{z}$ 的矩阵–向量乘法，再加 $f$ 与 $h^{*}$ 的近似点算子；整个过程不需要计算 $h(A\boldsymbol{x})$ 的近似点。若 $f$ 可分，原始半步也按分量分解，这也是 PDHG 适合大规模问题的原因。

## 3. Chambolle–Pock 的外推

PDHG 的收敛性需要较强条件，某些情形下未必收敛。Chambolle–Pock 算法只在 PDHG 的对偶半步里把 $\boldsymbol{x}^{k}$ 换成外推点 $\boldsymbol{y}^{k}$。

!!! abstract "定义 3.1（Chambolle–Pock 算法）"
    取步长 $t,s>0$ 与初值 $(\boldsymbol{x}^0,\boldsymbol{z}^0)$，令 $\boldsymbol{y}^0=\boldsymbol{x}^0$，交替执行

    $$\boldsymbol{z}^{k+1}=\operatorname{prox}_{s h^{*}}\left(\boldsymbol{z}^{k}+sA\boldsymbol{y}^{k}\right),\qquad \boldsymbol{x}^{k+1}=\operatorname{prox}_{t f}\left(\boldsymbol{x}^{k}-tA^{\top}\boldsymbol{z}^{k+1}\right),\qquad \boldsymbol{y}^{k+1}=2\boldsymbol{x}^{k+1}-\boldsymbol{x}^{k}.$$

    最后一步是外推参数 $\theta=1$ 的写法；一般地取 $\boldsymbol{y}^{k+1}=\boldsymbol{x}^{k+1}+\theta(\boldsymbol{x}^{k+1}-\boldsymbol{x}^{k})$，$\theta\in[0,1]$。

与定义 2.1 的 PDHG 相比，差别只有对偶半步中的 $\boldsymbol{x}^{k}$ 换成了 $\boldsymbol{y}^{k}$；两类变量的更新顺序可以互换。外推把原始变量的历史带进对偶更新，在 $st\|A\|_2^2<1$ 时保证收敛，速率见第 5 节。

当 $\theta=0$ 时 $\boldsymbol{y}^k=\boldsymbol{x}^k$，迭代退化为定义 2.1 的 PDHG；外推是两种算法的唯一差别。

## 4. 部分原始–对偶间隙

要谈收敛，先要有度量“离鞍点多远”的尺子。这里用**部分原始–对偶间隙**（partial primal–dual gap）：把对偶变量的收益限制在 $B_2$ 内、把原始变量的代价限制在 $B_1$ 内，剩下的差就是间隙。

!!! abstract "定义 4.1（部分原始–对偶间隙）"
    设 $B_1\subset X$、$B_2\subset Z$ 非空，称

    $$G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})=\sup_{\boldsymbol{z}'\in B_2}\psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z}')-\inf_{\boldsymbol{x}'\in B_1}\psi_{\mathrm{PD}}(\boldsymbol{x}',\boldsymbol{z})$$

    为部分原始–对偶间隙。

!!! abstract "命题 4.1（间隙的非负性与零点）"
    若 $B_1\times B_2$ 含 $(\mathrm{LPD})$ 的一个鞍点 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$，则对一切 $(\boldsymbol{x},\boldsymbol{z})\in X\times Z$ 有 $G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge0$，且 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$。

??? note "证明"
    **要证**：对一切 $(\boldsymbol{x},\boldsymbol{z})\in X\times Z$ 有 $G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge0$，且 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$。

    **已知**：定义 4.1 与定义 1.1；$(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\in B_1\times B_2$，且对一切 $\boldsymbol{x}\in X$、$\boldsymbol{z}\in Z$ 有 $\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z})$。

    **第一步（用鞍点作替身）**：因为 $\hat{\boldsymbol{z}}\in B_2$、$\hat{\boldsymbol{x}}\in B_1$ 都落在取上、下确界的集合里，上确界不小于取该点的值、下确界不大于它，故

    $$G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})-\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}).$$

    右边加减 $\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 后分成两个括号；由鞍点不等式，第一个括号非负（$\boldsymbol{x}\in X$），第二个括号也非负（$\boldsymbol{z}\in Z$），故 $G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge0$。

    **第二步（在鞍点处间隙为零）**：取 $(\boldsymbol{x},\boldsymbol{z})=(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$。由鞍点不等式，对一切 $\boldsymbol{z}'\in B_2$ 有 $\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}')\le\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$，且 $\hat{\boldsymbol{z}}\in B_2$，故上确界等于 $\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$。同理由 $\hat{\boldsymbol{x}}\in B_1$ 得下确界也等于它，两者相减得 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$。

    **结论**：部分原始–对偶间隙是非负的最优性残差，且在鞍点处为零。$\square$

因此在含鞍点的集合上，间隙可以作为最优性残差；第 5 节把它作为速率定理中的误差口径。

## 5. 收敛性

现在给出 Chambolle–Pock 的遍历速率。记 $L=\|A\|_2^2$。

!!! abstract "定理 5.1（遍历平均的 $\mathcal{O}(1/N)$ 速率）"
    设 $f,h$ 为适当闭凸函数，$(\mathrm{LPD})$ 存在鞍点。在定义 3.1 中取常步长 $t,s>0$ 且

    $$stL<1.$$

    记 $\bar{\boldsymbol{x}}^N=\frac1N\sum_{k=1}^N\boldsymbol{x}^k$、$\bar{\boldsymbol{z}}^N=\frac1N\sum_{k=1}^N\boldsymbol{z}^k$。则对任意非空有界 $B_1\subset X$、$B_2\subset Z$，

    $$G_{B_1\times B_2}(\bar{\boldsymbol{x}}^N,\bar{\boldsymbol{z}}^N)\le\frac{D(B_1,B_2)}{N},\qquad D(B_1,B_2)=\sup_{(\boldsymbol{x},\boldsymbol{z})\in B_1\times B_2}\left\{\frac{\|\boldsymbol{x}-\boldsymbol{x}^0\|_2^2}{2t}+\frac{\|\boldsymbol{z}-\boldsymbol{z}^0\|_2^2}{2s}\right\}.$$

??? note "证明"
    **要证**：$G_{B_1\times B_2}(\bar{\boldsymbol{x}}^N,\bar{\boldsymbol{z}}^N)\le D(B_1,B_2)/N$ 对一切 $N\ge1$ 成立，其中 $D$ 如定理所定义。

    **已知**：邻近算子的变分刻画（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 2.1）$\boldsymbol{u}=\operatorname{prox}_{tg}(\boldsymbol{v})\iff\boldsymbol{v}-\boldsymbol{u}\in t\partial g(\boldsymbol{u})$；$f$ 与 $h^{*}$ 适当闭凸，故 $\psi_{\mathrm{PD}}$ 关于 $\boldsymbol{x}$ 凸、关于 $\boldsymbol{z}$ 凹；定义 3.1 中 $\boldsymbol{y}^k=2\boldsymbol{x}^k-\boldsymbol{x}^{k-1}$，取 $\boldsymbol{x}^{-1}=\boldsymbol{x}^0$，且 $L=\|A\|_2^2$、$stL<1$；$\partial g$ 表示 $g$ 的次微分。

    **第一步（两个半步的最优性不等式）**：由变分刻画，

    $$\boldsymbol{z}^{k}+sA\boldsymbol{y}^{k}-\boldsymbol{z}^{k+1}\in s\partial h^{*}(\boldsymbol{z}^{k+1}),\qquad \boldsymbol{x}^{k}-tA^{\top}\boldsymbol{z}^{k+1}-\boldsymbol{x}^{k+1}\in t\partial f(\boldsymbol{x}^{k+1}).$$

    对任意 $\boldsymbol{x}\in X$、$\boldsymbol{z}\in Z$，由凸性得

    $$h^{*}(\boldsymbol{z})\ge h^{*}(\boldsymbol{z}^{k+1})+\left\langle\frac{\boldsymbol{z}^{k}+sA\boldsymbol{y}^{k}-\boldsymbol{z}^{k+1}}{s},\boldsymbol{z}-\boldsymbol{z}^{k+1}\right\rangle,$$

    $$f(\boldsymbol{x})\ge f(\boldsymbol{x}^{k+1})+\left\langle\frac{\boldsymbol{x}^{k}-tA^{\top}\boldsymbol{z}^{k+1}-\boldsymbol{x}^{k+1}}{t},\boldsymbol{x}-\boldsymbol{x}^{k+1}\right\rangle.$$

    **第二步（合成单步估计）**：把两式分别改写成 $h^{*}(\boldsymbol{z}^{k+1})-h^{*}(\boldsymbol{z})$ 与 $f(\boldsymbol{x}^{k+1})-f(\boldsymbol{x})$ 的上界，相加并加上 $\psi_{\mathrm{PD}}$ 中的线性项，再用恒等式 $\langle\boldsymbol{p},\boldsymbol{q}\rangle=\frac12(\|\boldsymbol{p}\|_2^2+\|\boldsymbol{q}\|_2^2-\|\boldsymbol{p}-\boldsymbol{q}\|_2^2)$ 整理。记 $E_k=\frac{\|\boldsymbol{x}-\boldsymbol{x}^{k}\|_2^2}{2t}+\frac{\|\boldsymbol{z}-\boldsymbol{z}^{k}\|_2^2}{2s}$（其中 $\boldsymbol{x},\boldsymbol{z}$ 固定），得

    $$\psi_{\mathrm{PD}}(\boldsymbol{x}^{k+1},\boldsymbol{z})-\psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z}^{k+1})+E_{k+1}+\frac{\|\boldsymbol{x}^{k}-\boldsymbol{x}^{k+1}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k}-\boldsymbol{z}^{k+1}\|_2^2}{2s}+(\boldsymbol{z}^{k+1}-\boldsymbol{z})^{\top}A(\boldsymbol{x}^{k+1}-\boldsymbol{y}^{k})\le E_k.$$

    **第三步（代入外推并求和）**：记 $\boldsymbol{u}^k=\boldsymbol{x}^k-\boldsymbol{x}^{k-1}$，则 $\boldsymbol{x}^{k+1}-\boldsymbol{y}^k=\boldsymbol{u}^{k+1}-\boldsymbol{u}^k$，且

    $$(\boldsymbol{z}^{k+1}-\boldsymbol{z})^{\top}A(\boldsymbol{u}^{k+1}-\boldsymbol{u}^k)=\langle A\boldsymbol{u}^{k+1},\boldsymbol{z}^{k+1}-\boldsymbol{z}\rangle-\langle A\boldsymbol{u}^{k},\boldsymbol{z}^{k}-\boldsymbol{z}\rangle-\langle A\boldsymbol{u}^{k},\boldsymbol{z}^{k+1}-\boldsymbol{z}^{k}\rangle.$$

    由 $\|A\|_2=\sqrt{L}$ 与 Young 不等式，最后一项满足

    $$-\langle A\boldsymbol{u}^{k},\boldsymbol{z}^{k+1}-\boldsymbol{z}^{k}\rangle\le\sqrt{stL}\left(\frac{\|\boldsymbol{u}^{k}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k+1}-\boldsymbol{z}^{k}\|_2^2}{2s}\right).$$

    因为 $stL<1$，有 $\sqrt{stL}<1$。由上一式得 $-\langle A\boldsymbol{u}^{k},\boldsymbol{z}^{k+1}-\boldsymbol{z}^{k}\rangle\ge -\sqrt{stL}\left(\frac{\|\boldsymbol{u}^{k}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k+1}-\boldsymbol{z}^{k}\|_2^2}{2s}\right)$；把第 2 步单步估计中的这一项换成该下界，得

    $$\psi_{\mathrm{PD}}(\boldsymbol{x}^{k+1},\boldsymbol{z})-\psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z}^{k+1})+E_{k+1}+\frac{\|\boldsymbol{u}^{k+1}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k}-\boldsymbol{z}^{k+1}\|_2^2}{2s}+\langle A\boldsymbol{u}^{k+1},\boldsymbol{z}^{k+1}-\boldsymbol{z}\rangle-\langle A\boldsymbol{u}^{k},\boldsymbol{z}^{k}-\boldsymbol{z}\rangle-\sqrt{stL}\left(\frac{\|\boldsymbol{u}^{k}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k+1}-\boldsymbol{z}^{k}\|_2^2}{2s}\right)\le E_k.$$

    对 $k=0,\dots,N-1$ 求和，利用 $\boldsymbol{u}^0=\boldsymbol{0}$ 与相邻项抵消，得

    $$\sum_{k=1}^{N}\left[\psi_{\mathrm{PD}}(\boldsymbol{x}^{k},\boldsymbol{z})-\psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z}^{k})\right]+\sum_{k=1}^{N}\left(\frac{\|\boldsymbol{u}^{k}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k}-\boldsymbol{z}^{k-1}\|_2^2}{2s}\right)-\sqrt{stL}\sum_{k=1}^{N}\left(\frac{\|\boldsymbol{u}^{k-1}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k}-\boldsymbol{z}^{k-1}\|_2^2}{2s}\right)+E_N+\langle A\boldsymbol{u}^{N},\boldsymbol{z}^{N}-\boldsymbol{z}\rangle\le E_0.$$

    因而

    $$\sum_{k=1}^{N}\left[\psi_{\mathrm{PD}}(\boldsymbol{x}^{k},\boldsymbol{z})-\psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z}^{k})\right]\le E_0-E_N-\sum_{k=1}^{N}\left(\frac{\|\boldsymbol{u}^{k}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k}-\boldsymbol{z}^{k-1}\|_2^2}{2s}\right)+\sqrt{stL}\sum_{k=1}^{N}\left(\frac{\|\boldsymbol{u}^{k-1}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k}-\boldsymbol{z}^{k-1}\|_2^2}{2s}\right)-\langle A\boldsymbol{u}^{N},\boldsymbol{z}^{N}-\boldsymbol{z}\rangle.$$

    由 $\|A\|_2=\sqrt{L}$ 与 Young 不等式，最后一项满足

    $$-\langle A\boldsymbol{u}^{N},\boldsymbol{z}^{N}-\boldsymbol{z}\rangle\le\sqrt{stL}\left(\frac{\|\boldsymbol{u}^{N}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{N}-\boldsymbol{z}\|_2^2}{2s}\right).$$

    代入并合并同类项：除 $E_0$ 外，各平方项的系数为 $-1$ 或 $-(1-\sqrt{stL})$，均非正，故

    $$\sum_{k=1}^{N}\left[\psi_{\mathrm{PD}}(\boldsymbol{x}^{k},\boldsymbol{z})-\psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z}^{k})\right]\le E_0=\frac{\|\boldsymbol{x}-\boldsymbol{x}^{0}\|_2^2}{2t}+\frac{\|\boldsymbol{z}-\boldsymbol{z}^{0}\|_2^2}{2s}.$$

    **第四步（化成平均点的间隙）**：$f$ 凸、$h^{*}$ 凸，故 $\psi_{\mathrm{PD}}(\cdot,\boldsymbol{z})$ 对每个固定的 $\boldsymbol{z}$ 凸、$\psi_{\mathrm{PD}}(\boldsymbol{x},\cdot)$ 对每个固定的 $\boldsymbol{x}$ 凹。于是

    $$\psi_{\mathrm{PD}}(\bar{\boldsymbol{x}}^N,\boldsymbol{z})\le\frac1N\sum_{k=1}^N\psi_{\mathrm{PD}}(\boldsymbol{x}^k,\boldsymbol{z}),\qquad \psi_{\mathrm{PD}}(\boldsymbol{x},\bar{\boldsymbol{z}}^N)\ge\frac1N\sum_{k=1}^N\psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z}^k).$$

    因此对一切 $(\boldsymbol{x},\boldsymbol{z})\in B_1\times B_2$，由上一式与 $D$ 的定义有

    $$\psi_{\mathrm{PD}}(\bar{\boldsymbol{x}}^N,\boldsymbol{z})-\psi_{\mathrm{PD}}(\boldsymbol{x},\bar{\boldsymbol{z}}^N)\le\frac{D(B_1,B_2)}{N}.$$

    左边在 $\boldsymbol{z}\in B_2$ 上取上确界、在 $\boldsymbol{x}\in B_1$ 上取下确界就是 $G_{B_1\times B_2}(\bar{\boldsymbol{x}}^N,\bar{\boldsymbol{z}}^N)$，故定理成立。

    **结论**：由单步估计与 $\psi_{\mathrm{PD}}$ 的凸凹性，$G_{B_1\times B_2}(\bar{\boldsymbol{x}}^N,\bar{\boldsymbol{z}}^N)\le D(B_1,B_2)/N$。$\square$

在有限维情形下，同一能量估计还可推出点列 $(\boldsymbol{x}^k,\boldsymbol{z}^k)$ 自身收敛到某个鞍点；点列一般只有次线性速率，本页只把遍历平均的速率写成定理。

与对偶近似点梯度法相比，这里不要求 $f$ 强凸，但步长必须满足 $st\|A\|_2^2<1$；速率由这个乘积与初值到 $B_1\times B_2$ 的距离决定。

## 例题

!!! example "例 1（LASSO 的 PDHG 一步）"
    设 $A=I_2$、$\boldsymbol{b}=(3,-0.5)^{\top}$、$\mu=1$，求解 LASSO 问题 $\min_{\boldsymbol{x}}\mu\|\boldsymbol{x}\|_1+\frac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$。取 $\boldsymbol{x}^{0}=\boldsymbol{z}^{0}=\boldsymbol{0}$、步长 $\alpha_0=\delta_0=1$，用 PDHG 算一步。

??? note "解答"
    取 $f(\boldsymbol{x})=\mu\|\boldsymbol{x}\|_1$、$h(\boldsymbol{y})=\frac12\|\boldsymbol{y}-\boldsymbol{b}\|_2^2$。由 $h^{*}(\boldsymbol{z})=\frac12\|\boldsymbol{z}\|_2^2+\boldsymbol{b}^{\top}\boldsymbol{z}$（上确界在 $\boldsymbol{y}=\boldsymbol{z}+\boldsymbol{b}$ 处取到），对偶半步为

    $$\boldsymbol{z}^{1}=\operatorname{prox}_{\delta_0 h^{*}}(\boldsymbol{z}^{0}+\delta_0A\boldsymbol{x}^{0})=\frac{\boldsymbol{z}^{0}+\delta_0A\boldsymbol{x}^{0}-\delta_0\boldsymbol{b}}{1+\delta_0}=\frac{(-3,\ 0.5)^{\top}}{2}=(-1.5,\ 0.25)^{\top}.$$

    原始半步是软阈值（soft-thresholding）：$\boldsymbol{x}^{1}=S_{\mu\alpha_0}(\boldsymbol{x}^{0}-\alpha_0A^{\top}\boldsymbol{z}^{1})=S_1\left((1.5,\ -0.25)^{\top}\right)=(0.5,\ 0)$，其中 $S_{\lambda}(t)=\operatorname{sgn}(t)\max\{|t|-\lambda,0\}$。

    一步之后 $\boldsymbol{z}$ 已指向 $-\boldsymbol{b}$ 方向，而 $\boldsymbol{x}$ 的分量 $0.5$ 恰好是 $1.5$ 减去阈值 $1$，另一个分量被压到 $0$。

!!! example "例 2（步长条件的检查）"
    设 $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，问 Chambolle–Pock 的等步长 $(t,s)=(0.4,0.4)$ 与 $(0.6,0.6)$ 是否满足定理 5.1 的条件；若把 $A$ 的每个元素乘以 $2$，结论如何变化？

??? note "解答"
    这里 $A$ 为对角矩阵，$A^{\top}A=\operatorname{diag}(1,4)$，故 $L=\|A\|_2^2=4$，条件是 $st<1/4$。$(0.4,0.4)$ 给出 $st=0.16<0.25$，满足；$(0.6,0.6)$ 给出 $st=0.36>0.25$，不满足。若 $A\leftarrow2A$，则 $L\leftarrow4L=16$，条件收紧为 $st<1/16$；例如把 $t,s$ 各缩小为原来的二分之一，乘积才缩小到原来的四分之一。

## 习题

1. 设 $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，给出两组满足定理 5.1 的等步长 $(t,t)$。
2. 设 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\in\operatorname{int}(B_1\times B_2)$ 且 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$，证明 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 是 $(\mathrm{LPD})$ 的鞍点。

??? note "习题答案"
    **1.** $L=\|A\|_2^2=4$，条件为 $t^2<1/4$ 即 $t<1/2$，例如 $t=0.4$ 或 $t=0.1$。

    **2.** 由 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$ 与 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\in B_1\times B_2$ 得 $\sup_{\boldsymbol{z}'\in B_2}\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}')=\inf_{\boldsymbol{x}'\in B_1}\psi_{\mathrm{PD}}(\boldsymbol{x}',\hat{\boldsymbol{z}})=\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$，故 $\hat{\boldsymbol{z}}$ 是 $\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\cdot)$ 在 $B_2$ 上的极大点、$\hat{\boldsymbol{x}}$ 是 $\psi_{\mathrm{PD}}(\cdot,\hat{\boldsymbol{z}})$ 在 $B_1$ 上的极小点。由 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 在内部，邻域内的最优性结合 $\psi_{\mathrm{PD}}$ 关于 $\boldsymbol{x}$ 凸、关于 $\boldsymbol{z}$ 凹，推出全局的鞍点不等式。

## 相关页面

- 概览：[对偶算法](dual-algorithms.md)
- 同组：[从原问题到对偶问题](dual-algorithms-dual-problem.md)、[对偶近似点梯度法](dual-algorithms-proximal.md)
- 先修：[对偶理论](duality.md)、[梯度类方法与加速](gradient-accelerated.md)
- 后续：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)
- 相关：[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)
