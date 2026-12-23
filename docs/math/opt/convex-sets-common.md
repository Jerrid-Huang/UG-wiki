# 常见凸集与范数

本页回答哪些集合天生就是凸的：先统一范数、内积与 Cauchy–Schwarz 不等式的写法，再逐类判定超平面、半空间、多面体、单纯形、球、椭球、范数锥与半正定锥。认出这些基本块后，复杂可行域的凸性由[保凸运算与分离超平面](convex-sets-operations.md)用仿射映射与透视变换拼装，凸函数的二阶判别则落在二次锥与半正定锥上。

!!! tip "前置与后续"
    前置：范数公理、$\ell_p$ 范数与算子范数见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)，仿射集、凸集、凸组合、凸包与凸锥的定义见[凸集、凸组合与凸包](convex-sets-basics.md)。
    后续：[保凸运算与分离超平面](convex-sets-operations.md)用仿射映射与透视变换把本页的基本块拼成新集合，并证明分离与支撑定理；[凸函数](convex-functions.md)用本页的球、二次锥与半正定锥写出一阶与二阶判别。

## 1. 范数、内积与 Cauchy–Schwarz 不等式

凸集的分离、支撑与包含都要度量远近，因此先统一范数与内积的记号，并证明后面反复使用的估计。

!!! abstract "定义 1.1（向量范数）"
    $\mathbb{R}^n$ 上的**范数**（norm）是函数 $\|\cdot\|:\mathbb{R}^n\to\mathbb{R}$，对一切 $\boldsymbol{v},\boldsymbol{w}\in\mathbb{R}^n$ 与 $\alpha\in\mathbb{R}$ 满足：
    - **正定性**：$\|\boldsymbol{v}\|\ge0$，且 $\|\boldsymbol{v}\|=0$ 当且仅当 $\boldsymbol{v}=\boldsymbol{0}$；
    - **齐次性**：$\|\alpha\boldsymbol{v}\|=|\alpha|\,\|\boldsymbol{v}\|$；
    - **三角不等式**：$\|\boldsymbol{v}+\boldsymbol{w}\|\le\|\boldsymbol{v}\|+\|\boldsymbol{w}\|$。

最常用的是 $\ell_p$ 范数（$p\ge1$）：

$$\|\boldsymbol{v}\|_p=\left(\sum_{i=1}^{n}|v_i|^p\right)^{1/p},\qquad \|\boldsymbol{v}\|_\infty=\max_{1\le j\le n}|v_j|.$$

其中 $p=1,2,\infty$ 分别刻画折线距离、欧氏距离与最大坐标差。

!!! abstract "定义 1.2（矩阵内积与核范数）"
    对 $A,B\in\mathbb{R}^{m\times n}$ 定义矩阵内积 $\langle A,B\rangle=\operatorname{tr}(AB^{\top})=\sum_{i,j}a_{ij}b_{ij}$，其中 $\operatorname{tr}$ 为迹；它诱导的 **Frobenius 范数**（Frobenius norm）为 $\|A\|_F=\sqrt{\langle A,A\rangle}$。若 $\sigma_1,\dots,\sigma_r$ 是 $A$ 的非零奇异值，$r=\operatorname{rank}A$，则 $\|A\|_*=\sum_{i=1}^{r}\sigma_i$ 称为**核范数**（nuclear norm）；奇异值与秩见[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)。

!!! abstract "定理 1.1（Cauchy–Schwarz 不等式）"
    设 $\boldsymbol{a},\boldsymbol{b}\in\mathbb{R}^n$，则 $|\boldsymbol{a}^{\top}\boldsymbol{b}|\le\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$，且等号成立当且仅当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 线性相关。

??? note "证明"
    **要证**：$|\boldsymbol{a}^{\top}\boldsymbol{b}|\le\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$ 对一切 $\boldsymbol{a},\boldsymbol{b}\in\mathbb{R}^n$ 成立，且等号当且仅当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 线性相关。
    
    **已知**：范数的正定性与齐次性（定义 1.1）；展开式 $\|\boldsymbol{a}+t\boldsymbol{b}\|_2^2=\|\boldsymbol{a}\|_2^2+2t\,\boldsymbol{a}^{\top}\boldsymbol{b}+t^2\|\boldsymbol{b}\|_2^2$；实系数二次函数 $\alpha t^2+\beta t+\gamma$（$\alpha>0$）在 $\mathbb{R}$ 上非负当且仅当判别式 $\beta^2-4\alpha\gamma\le0$。
    
    **第一步（把不等式化为二次函数非负）**：令 $\varphi(t)=\|\boldsymbol{a}+t\boldsymbol{b}\|_2^2$，由正定性得 $\varphi(t)\ge0$ 对一切 $t\in\mathbb{R}$ 成立。
    
    **第二步（用判别式非正导出不等式）**：当 $\boldsymbol{b}=\boldsymbol{0}$ 时 $\boldsymbol{a}^{\top}\boldsymbol{b}=0$，两端均为零，结论成立。以下设 $\boldsymbol{b}\ne\boldsymbol{0}$，则二次项系数 $\|\boldsymbol{b}\|_2^2>0$，由 $\varphi\ge0$ 恒成立得判别式非正：
    
    $$(2\boldsymbol{a}^{\top}\boldsymbol{b})^2-4\|\boldsymbol{a}\|_2^2\|\boldsymbol{b}\|_2^2\le0,$$
    
    即 $(\boldsymbol{a}^{\top}\boldsymbol{b})^2\le\|\boldsymbol{a}\|_2^2\|\boldsymbol{b}\|_2^2$，开平方得 $|\boldsymbol{a}^{\top}\boldsymbol{b}|\le\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$。
    
    **第三步（等号条件）**：判别式为零时 $\varphi$ 有唯一实根 $t_0=-(\boldsymbol{a}^{\top}\boldsymbol{b})/\|\boldsymbol{b}\|_2^2$，由 $\varphi(t_0)=\|\boldsymbol{a}+t_0\boldsymbol{b}\|_2^2=0$ 与正定性得 $\boldsymbol{a}=-t_0\boldsymbol{b}$。反之，若 $\boldsymbol{a}=\lambda\boldsymbol{b}$，则 $|\boldsymbol{a}^{\top}\boldsymbol{b}|=|\lambda|\,\|\boldsymbol{b}\|_2^2=\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$；$\boldsymbol{b}=\boldsymbol{0}$ 时两端同为零。
    
    **结论**：$|\boldsymbol{a}^{\top}\boldsymbol{b}|\le\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$，且等号当且仅当 $\boldsymbol{a},\boldsymbol{b}$ 线性相关。$\square$

把 $A,B$ 逐行展成 $mn$ 维向量 $\operatorname{vec}(A),\operatorname{vec}(B)$，定理 1.1 即给出矩阵版 Cauchy–Schwarz 不等式 $|\langle A,B\rangle|\le\|A\|_F\|B\|_F$，等号当且仅当 $A,B$ 线性相关。

## 2. 超平面、半空间与多面体

线性等式与不等式是最容易验证的约束，它们给出最基本的凸集，也是分离定理中用来切开集合的平面。

!!! abstract "定义 2.1（超平面与半空间）"
    设 $\boldsymbol{a}\in\mathbb{R}^n$ 非零、$b\in\mathbb{R}$。集合 $H=\{\boldsymbol{x}\in\mathbb{R}^n\mid\boldsymbol{a}^{\top}\boldsymbol{x}=b\}$ 称为**超平面**（hyperplane），$H_-=\{\boldsymbol{x}\in\mathbb{R}^n\mid\boldsymbol{a}^{\top}\boldsymbol{x}\le b\}$ 称为**半空间**（halfspace），$\boldsymbol{a}$ 是它们的法向量。超平面是 $n-1$ 维仿射集；它是 $H_-$ 与 $\{\boldsymbol{x}\in\mathbb{R}^n\mid\boldsymbol{a}^{\top}\boldsymbol{x}\ge b\}$ 的交。
    
    半空间只取超平面的一侧，因此不是仿射集。

!!! abstract "定义 2.2（多面体与单纯形）"
    设 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$、$C\in\mathbb{R}^{p\times n}$、$\boldsymbol{d}\in\mathbb{R}^p$，则 $\{\boldsymbol{x}\in\mathbb{R}^n\mid A\boldsymbol{x}\le\boldsymbol{b},\ C\boldsymbol{x}=\boldsymbol{d}\}$ 称为**多面体**（polyhedron），其中向量不等式按分量理解；多面体是有限个半空间与超平面的交。由 $k+1$ 个仿射无关的点 $\boldsymbol{x}_0,\dots,\boldsymbol{x}_k$ 的凸包构成的集合称为**单纯形**（simplex），其中仿射无关指这 $k+1$ 个点不落在同一个低于 $k$ 维的仿射集内；单纯形是最简单的有界多面体。

!!! abstract "定理 2.1（线性约束定义集的凸性）"
    设 $\boldsymbol{a}\in\mathbb{R}^n$ 非零、$b\in\mathbb{R}$，则半空间 $\{\boldsymbol{x}\mid\boldsymbol{a}^{\top}\boldsymbol{x}\le b\}$、超平面 $\{\boldsymbol{x}\mid\boldsymbol{a}^{\top}\boldsymbol{x}=b\}$ 与多面体都是凸集。

??? note "证明"
    **要证**：半空间、超平面与多面体都是凸集。
    
    **已知**：凸集的定义（[凸集、凸组合与凸包](convex-sets-basics.md) 的定义 1.2）；任意多凸集的交仍凸（[凸集、凸组合与凸包](convex-sets-basics.md) 的定理 2.1）；超平面与多面体的交表示（定义 2.1、定义 2.2）。
    
    **第一步（半空间对凸组合封闭）**：取 $\boldsymbol{x},\boldsymbol{y}$ 满足 $\boldsymbol{a}^{\top}\boldsymbol{x}\le b$、$\boldsymbol{a}^{\top}\boldsymbol{y}\le b$ 与 $\theta\in[0,1]$，则
    
    $$\boldsymbol{a}^{\top}\bigl(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\bigr)=\theta\,\boldsymbol{a}^{\top}\boldsymbol{x}+(1-\theta)\,\boldsymbol{a}^{\top}\boldsymbol{y}\le\theta b+(1-\theta)b=b,$$
    
    故凸组合仍属于半空间。
    
    **第二步（超平面与多面体是凸集的交）**：超平面是 $\{\boldsymbol{a}^{\top}\boldsymbol{x}\le b\}$ 与 $\{\boldsymbol{a}^{\top}\boldsymbol{x}\ge b\}$ 的交，多面体是有限个半空间与超平面的交；由凸集对交封闭（[凸集、凸组合与凸包](convex-sets-basics.md) 的定理 2.1），二者都是凸集。
    
    **结论**：半空间、超平面与多面体都是凸集。$\square$

于是凡由线性等式与不等式写出的集合都自动凸；多面体可以无界，单纯形则是其有界情形中最基本的一类。

## 3. 范数球与椭球

度量给定后，以一点为中心、给定半径的范数球是最自然的凸集；对它作可逆线性变换得到椭球，后者是二次约束的几何原型。

!!! abstract "定义 3.1（范数球与椭球）"
    设中心 $\boldsymbol{x}_c\in\mathbb{R}^n$、半径 $r>0$，则 $\{\boldsymbol{x}\in\mathbb{R}^n\mid\|\boldsymbol{x}-\boldsymbol{x}_c\|\le r\}=\{\boldsymbol{x}_c+r\boldsymbol{u}\mid\|\boldsymbol{u}\|\le1\}$ 称为（范数）**球**（norm ball）。设 $P\in\mathbb{R}^{n\times n}$ 对称且 $\boldsymbol{v}^{\top}P\boldsymbol{v}>0$ 对一切 $\boldsymbol{v}\ne\boldsymbol{0}$，取非奇异 $A\in\mathbb{R}^{n\times n}$ 使 $P=AA^{\top}$，则
    
    $$\{\boldsymbol{x}\in\mathbb{R}^n\mid(\boldsymbol{x}-\boldsymbol{x}_c)^{\top}P^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)\le1\}=\{\boldsymbol{x}_c+A\boldsymbol{u}\mid\|\boldsymbol{u}\|_2\le1\}$$
    
    称为**椭球**（ellipsoid）。

定义中的 $A$ 非奇异保证椭球不退化；$P$ 的特征值是各半轴长度的平方。当 $\|\cdot\|=\|\cdot\|_p$ 时，$n=2$ 的球分别是 $p=1$ 的菱形、$p=2$ 的圆与 $p=\infty$ 的正方形。

!!! abstract "定理 3.1（范数球是凸集）"
    设 $\|\cdot\|$ 是 $\mathbb{R}^n$ 上的范数，$\boldsymbol{x}_c\in\mathbb{R}^n$、$r>0$，则球 $B=\{\boldsymbol{x}\in\mathbb{R}^n\mid\|\boldsymbol{x}-\boldsymbol{x}_c\|\le r\}$ 是凸集。

??? note "证明"
    **要证**：对任意 $\boldsymbol{x},\boldsymbol{y}\in B$ 与 $\theta\in[0,1]$，有 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in B$。
    
    **已知**：范数的齐次性与三角不等式（定义 1.1），球的定义（定义 3.1）。
    
    **第一步（平移后写出凸组合）**：令 $\boldsymbol{z}=\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}$，则 $\boldsymbol{z}-\boldsymbol{x}_c=\theta(\boldsymbol{x}-\boldsymbol{x}_c)+(1-\theta)(\boldsymbol{y}-\boldsymbol{x}_c)$。
    
    **第二步（用三角不等式与齐次性估计）**：由三角不等式与齐次性，
    
    $$\|\boldsymbol{z}-\boldsymbol{x}_c\|\le\theta\|\boldsymbol{x}-\boldsymbol{x}_c\|+(1-\theta)\|\boldsymbol{y}-\boldsymbol{x}_c\|\le\theta r+(1-\theta)r=r,$$
    
    故 $\boldsymbol{z}\in B$。
    
    **结论**：$B$ 对凸组合封闭，是凸集。$\square$

椭球是单位 $\ell_2$ 球在仿射映射下的原像，其凸性由[保凸运算与分离超平面](convex-sets-operations.md) 的定理 1.1 得到；而球面 $\{\boldsymbol{x}\mid\|\boldsymbol{x}\|_2=1\}$ 不是凸集，球面上两点的连线除端点外都落在球的内部。

## 4. 范数锥与二次锥

把不同半径的球按高度 $t$ 叠起来就得到锥；它对锥组合封闭，是二次约束的几何对象。

!!! abstract "定义 4.1（范数锥与二次锥）"
    设 $\|\cdot\|$ 是 $\mathbb{R}^n$ 上的范数，集合 $K=\{(\boldsymbol{x},t)\in\mathbb{R}^{n+1}\mid\|\boldsymbol{x}\|\le t\}$ 称为**范数锥**（norm cone）；取 $\|\cdot\|=\|\cdot\|_2$ 所得的特例 $\{(\boldsymbol{x},t)\in\mathbb{R}^{n+1}\mid\|\boldsymbol{x}\|_2\le t\}$ 称为**二次锥**（second-order cone），亦称二阶锥。

在 $t$ 方向作截面得到半径为 $t$ 的球，$t<0$ 时截面为空，故范数锥只向 $t\ge0$ 张开。

!!! abstract "定理 4.1（范数锥是凸锥）"
    设 $\|\cdot\|$ 是 $\mathbb{R}^n$ 上的范数，则范数锥 $K=\{(\boldsymbol{x},t)\in\mathbb{R}^{n+1}\mid\|\boldsymbol{x}\|\le t\}$ 是凸锥。

??? note "证明"
    **要证**：对任意 $\alpha,\beta\ge0$ 与 $(\boldsymbol{x}_1,t_1),(\boldsymbol{x}_2,t_2)\in K$，有 $\alpha(\boldsymbol{x}_1,t_1)+\beta(\boldsymbol{x}_2,t_2)\in K$。
    
    **已知**：范数的齐次性与三角不等式（定义 1.1），范数锥的定义（定义 4.1），凸锥的定义（[凸集、凸组合与凸包](convex-sets-basics.md) 的定义 4.2）。
    
    **第一步（估计第一分量的范数）**：由三角不等式与齐次性，
    
    $$\|\alpha\boldsymbol{x}_1+\beta\boldsymbol{x}_2\|\le\alpha\|\boldsymbol{x}_1\|+\beta\|\boldsymbol{x}_2\|\le\alpha t_1+\beta t_2,$$
    
    故锥组合的第一分量范数不超过第二分量 $\alpha t_1+\beta t_2$。
    
    **第二步（确认落在 $K$ 内并读出凸性）**：由 $\alpha,\beta\ge0$ 与 $t_1,t_2\ge0$ 得 $\alpha t_1+\beta t_2\ge0$，故上述锥组合属于 $K$。取 $\beta=0$ 得 $K$ 对非负数乘封闭，取 $\alpha=\beta=1$ 得对加法封闭，故 $K$ 是凸锥；取 $\alpha=\theta$、$\beta=1-\theta$ 得凸性。
    
    **结论**：范数锥是凸锥。$\square$

二次锥是 $\|\cdot\|=\|\cdot\|_2$ 的特例，它在 $t=1$ 处的截面是单位球，每个 $t>0$ 的截面是以 $t$ 为半径的球；锥的尖在 $t=0$。

## 5. 半正定锥

向量范数与球描述的是 $\mathbb{R}^n$ 中的几何；把二次型非负作为定义，同样的“球与锥”结构搬到对称矩阵上，就得到半正定规划的可行域。

!!! abstract "定义 5.1（半正定锥）"
    记 $\mathbb{S}^n=\{X\in\mathbb{R}^{n\times n}\mid X^{\top}=X\}$ 为对称矩阵空间，
    
    $$\mathbb{S}^n_+=\{X\in\mathbb{S}^n\mid \boldsymbol{v}^{\top}X\boldsymbol{v}\ge0\ \text{对一切}\ \boldsymbol{v}\in\mathbb{R}^n\},\qquad \mathbb{S}^n_{++}=\{X\in\mathbb{S}^n\mid \boldsymbol{v}^{\top}X\boldsymbol{v}>0\ \text{对一切}\ \boldsymbol{v}\in\mathbb{R}^n\setminus\{\boldsymbol{0}\}\}.$$
    
    对 $X,Y\in\mathbb{S}^n$，$X\succeq Y$（等价地 $Y\preceq X$）表示 $X-Y\in\mathbb{S}^n_+$。$\mathbb{S}^n_+$ 称为**半正定锥**（positive semidefinite cone）。

!!! abstract "命题 5.1（二维半正定锥的刻画）"
    对 $x,y,z\in\mathbb{R}$，$\begin{pmatrix}x&y\\y&z\end{pmatrix}\in\mathbb{S}^2_+$ 当且仅当 $x\ge0$、$z\ge0$、$xz\ge y^{2}$。

??? note "证明"
    **要证**：$X=\begin{pmatrix}x&y\\y&z\end{pmatrix}\in\mathbb{S}^2_+$ 当且仅当 $x\ge0$、$z\ge0$、$xz\ge y^{2}$。
    
    **已知**：$\mathbb{S}^2_+$ 的定义（定义 5.1）；实对称矩阵半正定当且仅当其特征值都非负（谱定理 $X=Q\Lambda Q^{\top}$，$Q$ 正交，$\boldsymbol{v}^{\top}X\boldsymbol{v}=\lambda_1(Q^{\top}\boldsymbol{v})_1^{2}+\lambda_2(Q^{\top}\boldsymbol{v})_2^{2}$）；二阶矩阵的 $\lambda_1+\lambda_2=\operatorname{tr}X=x+z$、$\lambda_1\lambda_2=\det X=xz-y^{2}$。
    
    **第一步（把二次型条件换成特征值条件）**：$\mathbb{S}^2_+$ 的定义是二次型非负；由谱定理，它等价于两个特征值 $\lambda_1,\lambda_2\ge0$。二维时特征值由迹与行列式确定，再把条件翻译成 $x,y,z$ 的代数条件。
    
    **第二步（必要性）**：设 $X\in\mathbb{S}^2_+$，则 $\lambda_1,\lambda_2\ge0$，故 $x+z=\lambda_1+\lambda_2\ge0$、$xz-y^{2}=\lambda_1\lambda_2\ge0$，后者即 $xz\ge y^{2}$。由 $xz\ge y^{2}\ge0$ 知 $x,z$ 同号或至少一个为零；若同为负或一个为零另一个为负，则 $x+z<0$，与 $x+z\ge0$ 矛盾，故 $x\ge0$、$z\ge0$。
    
    **第三步（充分性）**：设 $x,z\ge0$ 且 $xz\ge y^{2}$，则 $\operatorname{tr}X=x+z\ge0$、$\det X=xz-y^{2}\ge0$。$\det X\ge0$ 说明 $\lambda_1,\lambda_2$ 同号或至少一个为零；若同为负或一个为零另一个为负，则 $\operatorname{tr}X<0$，与 $\operatorname{tr}X\ge0$ 矛盾，故 $\lambda_1,\lambda_2\ge0$，即 $X\in\mathbb{S}^2_+$。
    
    **结论**：$\begin{pmatrix}x&y\\y&z\end{pmatrix}\in\mathbb{S}^2_+$ 当且仅当 $x\ge0$、$z\ge0$、$xz\ge y^{2}$。$\square$

由命题 5.1，$\mathbb{S}^2_+$ 在 $(x,y,z)$ 坐标下就是 $\{(x,y,z)\mid x\ge0,\ z\ge0,\ xz\ge y^{2}\}$，边界是锥面 $xz=y^{2}$，截面 $x+z=1$ 满足 $(x-\tfrac12)^2+y^{2}\le\tfrac14$。对一般 $n$，对 $X,Y\succeq0$ 与 $\alpha,\beta\ge0$，由 $\boldsymbol{v}^{\top}(\alpha X+\beta Y)\boldsymbol{v}=\alpha\boldsymbol{v}^{\top}X\boldsymbol{v}+\beta\boldsymbol{v}^{\top}Y\boldsymbol{v}\ge0$（对一切 $\boldsymbol{v}\in\mathbb{R}^n$）知 $\mathbb{S}^n_+$ 对锥组合封闭，是凸锥。

## 例题

!!! example "例 1（线性矩阵不等式的解集）"
    设 $A_1=\begin{pmatrix}1&0\\0&0\end{pmatrix}$，$A_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$，$B=I_2$（$I_2$ 为二阶单位矩阵）。求 $C=\{\boldsymbol{x}\in\mathbb{R}^2\mid x_1A_1+x_2A_2\preceq B\}$，并说明它为什么是凸集。

??? note "解答"
    $B-(x_1A_1+x_2A_2)=\begin{pmatrix}1-x_1&-x_2\\-x_2&1\end{pmatrix}$。由命题 5.1，它属于 $\mathbb{S}^2_+$ 当且仅当 $1-x_1\ge0$、$1\ge0$ 且 $(1-x_1)\cdot1\ge(-x_2)^2$，即 $x_1+x_2^{2}\le1$。因此
    
    $$C=\{\boldsymbol{x}\in\mathbb{R}^2\mid x_1+x_2^{2}\le1\}.$$
    
    这是抛物线 $x_1=1-x_2^{2}$ 左侧的区域，边界弯曲但仍是凸集。凸性也可由[保凸运算与分离超平面](convex-sets-operations.md) 的定理 1.1 直接看出：$C$ 是仿射映射 $\boldsymbol{x}\mapsto B-(x_1A_1+x_2A_2)$ 在半正定锥 $\mathbb{S}^2_+$ 下的原像。

!!! example "例 2（用二次锥的截面表示 $\ell_2$ 球）"
    设 $\boldsymbol{x}\in\mathbb{R}^2$，$K=\{(\boldsymbol{x},t)\in\mathbb{R}^3\mid\|\boldsymbol{x}\|_2\le t\}$ 是二次锥。求 $K\cap\{t=1\}$，并说明这个截面为什么是二维单位球。

??? note "解答"
    按定义 4.1，$K\cap\{t=1\}=\{(\boldsymbol{x},1)\mid\|\boldsymbol{x}\|_2\le1\}$。把点 $(\boldsymbol{x},1)\in\mathbb{R}^3$ 与 $\boldsymbol{x}\in\mathbb{R}^2$ 对应，该截面就是单位圆盘 $\{\boldsymbol{x}\in\mathbb{R}^2\mid\|\boldsymbol{x}\|_2\le1\}$。
    
    它凸有两层理由：由定理 4.1，$K$ 是凸锥，截面中两点 $(\boldsymbol{x}_1,1),(\boldsymbol{x}_2,1)$ 的凸组合仍在 $K$ 中且第二分量仍为 $1$，故截面凸；也可由 $\{t=1\}$ 是超平面、而任意多凸集的交仍凸（[凸集、凸组合与凸包](convex-sets-basics.md) 的定理 2.1）得到。这说明二次锥在 $t=1$ 处的截面是有界凸集，锥的尖在 $t=0$。

## 习题

1. 设 $P\in\mathbb{S}^n_{++}$，证明椭球 $E=\{\boldsymbol{x}\in\mathbb{R}^n\mid(\boldsymbol{x}-\boldsymbol{x}_c)^{\top}P^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)\le1\}$ 是凸集。
2. 证明 $\ell_1$ 球 $C=\{\boldsymbol{x}\in\mathbb{R}^n\mid\|\boldsymbol{x}\|_1\le1\}$ 是 $2^{n}$ 个半空间的交，因而是一个多面体。
3. 把 $A,B\in\mathbb{R}^{m\times n}$ 逐行展成 $mn$ 维向量，证明矩阵版 Cauchy–Schwarz 不等式 $|\langle A,B\rangle|\le\|A\|_F\|B\|_F$，并说明等号成立的条件。

??? note "习题答案"
    **1.** 取 $A=P^{1/2}$（正定矩阵存在唯一的正定平方根），则 $P^{-1}=A^{-2}$ 且 $E=\{\boldsymbol{x}\mid\|A^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)\|_2\le1\}$，即单位球在仿射映射 $f(\boldsymbol{x})=A^{-1}(\boldsymbol{x}-\boldsymbol{x}_c)$ 下的原像；由[保凸运算与分离超平面](convex-sets-operations.md) 的定理 1.1，原像凸，故 $E$ 是凸集（由 $P\in\mathbb{S}^n_{++}$ 知 $A$ 可逆，$f$ 是仿射映射）。
    
    **2.** 对每个符号向量 $\boldsymbol{s}\in\{\pm1\}^{n}$，半空间 $H_{\boldsymbol{s}}=\{\boldsymbol{x}\mid\boldsymbol{s}^{\top}\boldsymbol{x}\le1\}$ 都是凸集。若 $\|\boldsymbol{x}\|_1\le1$，则 $\boldsymbol{s}^{\top}\boldsymbol{x}=\sum_i s_ix_i\le\sum_i|x_i|=\|\boldsymbol{x}\|_1\le1$，故 $\boldsymbol{x}\in H_{\boldsymbol{s}}$，得 $C\subseteq\bigcap_{\boldsymbol{s}}H_{\boldsymbol{s}}$。反向地，对任意 $\boldsymbol{x}$，取 $s_i=\operatorname{sign}(x_i)$（$x_i=0$ 时任取）得 $\boldsymbol{s}^{\top}\boldsymbol{x}=\|\boldsymbol{x}\|_1$；若 $\boldsymbol{x}\in\bigcap_{\boldsymbol{s}}H_{\boldsymbol{s}}$，则 $\|\boldsymbol{x}\|_1=\boldsymbol{s}^{\top}\boldsymbol{x}\le1$，故 $\boldsymbol{x}\in C$。于是 $C=\bigcap_{\boldsymbol{s}}H_{\boldsymbol{s}}$ 是有限个半空间之交，即多面体。
    
    **3.** 记 $\operatorname{vec}(A)$ 为按行展开得到的 $mn$ 维向量，则 $\langle A,B\rangle=\operatorname{vec}(A)^{\top}\operatorname{vec}(B)$、$\|A\|_F=\|\operatorname{vec}(A)\|_2$、$\|B\|_F=\|\operatorname{vec}(B)\|_2$；对 $\operatorname{vec}(A)$ 与 $\operatorname{vec}(B)$ 用定理 1.1 得 $|\langle A,B\rangle|\le\|A\|_F\|B\|_F$。等号成立当且仅当 $\operatorname{vec}(A)$ 与 $\operatorname{vec}(B)$ 线性相关，也就是 $A$ 与 $B$ 线性相关（$A$ 或 $B$ 为零矩阵时两端同为零）。

## 相关页面

- 概览与索引：[凸集](convex-sets.md)、[最优化](index.md)
- 同组：[凸集、凸组合与凸包](convex-sets-basics.md)、[保凸运算与分离超平面](convex-sets-operations.md)
- 前置：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[凸函数](convex-functions.md)
- 相关：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)
