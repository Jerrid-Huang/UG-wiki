# 多项式插值：Lagrange 与 Newton

给定若干互异节点上的函数值，本页回答“插值多项式怎么写出来”：先证明这样的多项式存在且唯一，再给出两种显式格式——对称的 Lagrange 形式与便于逐次加密的 Newton 形式，最后把差商与被插值函数的高阶导数联系起来。

误差与节点选择留给[插值余项、Runge 现象与插值矩阵](interpolation-error-runge.md)。

!!! tip "前置与后续"
    前置：微积分中的 Rolle 定理与高阶导数，线性代数中的线性方程组、行列式与条件数。
    
    后续：插值多项式与 $f$ 的误差见[插值余项、Runge 现象与插值矩阵](interpolation-error-runge.md)；要求一阶导数也吻合或分段光滑，见[Hermite 插值与三次样条](interpolation-hermite-spline.md)。三页的总入口是[插值法](interpolation.md)。

## 1. 插值问题与存在唯一性

给定 $[a,b]$ 内 $n+1$ 个互不相同的节点 $x_0,\dots,x_n$ 与任意数值 $y_0,\dots,y_n$（应用中通常取 $y_i=f(x_i)$），要求一个次数不超过 $n$ 的多项式 $p_n$ 满足

$$p_n(x_i)=y_i\qquad(i=0,\dots,n).$$

把 $p_n(x)=a_0+a_1x+\cdots+a_nx^n$ 代入，这是以 $a_0,\dots,a_n$ 为未知量的线性方程组，其系数矩阵为 Vandermonde 矩阵 $V=(x_i^{j})_{0\le i,j\le n}$。

行列式非零只保证理论可解，条件数决定数值可靠性，后者在[插值余项、Runge 现象与插值矩阵](interpolation-error-runge.md)中展开。

!!! abstract "定义 1.1（插值多项式）"
    给定 $[a,b]$ 内互不相同的节点 $x_0,\dots,x_n$ 与值 $y_0,\dots,y_n$。若次数不超过 $n$ 的多项式 $p_n$ 满足
    
    $$p_n(x_i)=y_i\qquad(i=0,\dots,n),$$
    
    则称 $p_n$ 为这组数据在 $x_0,\dots,x_n$ 上的**插值多项式**（interpolating polynomial），上述条件称为**插值条件**。

!!! abstract "定理 1.2（插值多项式的存在唯一性）"
    设 $x_0,\dots,x_n$ 互不相同。则对任意 $y_0,\dots,y_n$，存在唯一的次数不超过 $n$ 的多项式 $p_n$ 满足 $p_n(x_i)=y_i$（$i=0,\dots,n$）。

??? note "证明"
    **要证**：插值多项式 $p_n$ 存在且唯一。
    
    **已知**：节点互不相同；Vandermonde 矩阵 $V=(x_i^{j})_{0\le i,j\le n}$ 的行列式为
    
    $$\det V=\prod_{0\le j<i\le n}(x_i-x_j);$$
    
    $y_0,\dots,y_n$ 任意。
    
    **第一步（化为线性方程组）**：设 $p_n(x)=\sum_{k=0}^{n}a_kx^k$，则插值条件等价于
    
    $$V\boldsymbol a=\boldsymbol y,\qquad \boldsymbol a=(a_0,\dots,a_n)^{\mathsf T},\quad \boldsymbol y=(y_0,\dots,y_n)^{\mathsf T}.$$
    
    **第二步（存在唯一性）**：因节点互异，每个因子 $x_i-x_j$（$i>j$）非零，故 $\det V\ne0$。线性方程组 $V\boldsymbol a=\boldsymbol y$ 有唯一解，该解给出次数不超过 $n$ 的插值多项式，存在性与唯一性同时得证。
    
    **结论**：插值多项式由唯一的一组系数 $a_0,\dots,a_n$ 确定。$\square$

由定理 1.2，插值多项式只由节点与节点值决定。

直接解 Vandermonde 方程组代价高且数值上受条件数限制，下一节给出不需求解方程组的显式公式。

## 2. Lagrange 基与 Lagrange 公式

Vandermonde 方程组的解可以用节点直接写出，这就是 Lagrange 形式。它的基函数在节点上取“一个 $1$、其余 $0$”的值。

!!! abstract "定义 2.1（Lagrange 基函数，Lagrange basis）"
    设节点 $x_0,\dots,x_n$ 互不相同。对 $k=0,\dots,n$ 定义
    
    $$\ell_k(x)=\prod_{j=0,\ j\ne k}^{n}\frac{x-x_j}{x_k-x_j}.$$
    
    每个 $\ell_k$ 是次数为 $n$ 的多项式，且在节点上满足 $\ell_k(x_i)=1$（$i=k$）、$\ell_k(x_i)=0$（$i\ne k$）。

!!! abstract "定理 2.2（Lagrange 插值公式）"
    设 $x_0,\dots,x_n$ 互不相同，$y_0,\dots,y_n$ 任意，$\ell_k$ 为定义 2.1 的基函数。令
    
    $$L_n(x)=\sum_{k=0}^{n}y_k\ell_k(x),$$
    
    则 $L_n$ 是次数不超过 $n$ 的插值多项式，特别地 $L_n=p_n$。

??? note "证明"
    **要证**：$L_n(x_i)=y_i$（$i=0,\dots,n$）且 $\deg L_n\le n$，从而 $L_n=p_n$。
    
    **已知**：每个 $\ell_k$ 次数为 $n$，且 $\ell_k(x_i)=1$（$i=k$）、$0$（$i\ne k$）；$p_n$ 由定理 1.2 唯一。
    
    **第一步（次数）**：$L_n$ 是有限个次数不超过 $n$ 的多项式之和，故 $\deg L_n\le n$。
    
    **第二步（插值条件）**：在 $x_i$ 处，
    
    $$L_n(x_i)=\sum_{k=0}^{n}y_k\ell_k(x_i)=y_i\ell_i(x_i)+\sum_{k\ne i}y_k\cdot0=y_i.$$
    
    **第三步（唯一性）**：$L_n$ 与 $p_n$ 都插值这组数据且次数不超过 $n$，由定理 1.2 得 $L_n=p_n$。
    
    **结论**：按上式组合基函数即得唯一的插值多项式。$\square$

Lagrange 形式对称，适合理论分析。

但它增加节点时全部 $\ell_k$ 都要重算，这正是下一节差商与 Newton 形式的出发点。

## 3. 差商与 Newton 公式

为了让“增加节点时只补一项”，把节点逐次加入来写插值多项式，需要先定义差商。

!!! abstract "定义 3.1（差商，divided difference）"
    设 $f$ 在节点上的值已知。零阶差商定义为 $f[x_k]=f(x_k)$；对 $k\ge1$，
    
    $$f[x_0,x_1,\dots,x_k]=\frac{f[x_1,\dots,x_k]-f[x_0,\dots,x_{k-1}]}{x_k-x_0}.$$
    
    称 $f[x_0,\dots,x_k]$ 为 $k$ 阶差商。计算时把各阶差商排成三角形表：第一列放函数值，后面每列由前一列相邻两项作差、再除以两端节点之差得到。

一张 $n$ 阶差商表共有 $\mathcal{O}(n^{2})$ 个条目，每列比上一列少一项。

由此写出 **Newton 插值公式**（Newton interpolation formula）：

$$N_n(x)=f[x_0]+f[x_0,x_1](x-x_0)+\cdots+f[x_0,\dots,x_n]\prod_{j=0}^{n-1}(x-x_j).$$

约定空乘积为 $1$，则 $n=0$ 时上式退化为 $f[x_0]$；求 $N_n$ 只需取差商表中各阶首个差商。

它与 Lagrange 公式是同一个多项式（由定理 1.2 的唯一性）；新增节点 $x_{n+1}$ 时，在差商表边上补一列，并在 $N_n$ 末尾追加

$$f[x_0,\dots,x_{n+1}]\prod_{j=0}^{n}(x-x_j).$$

## 4. Neville 算法

**Neville 算法**（Neville's algorithm）是差商思想的逐点版本：不写出多项式，而直接计算插值多项式在某点 $x$ 的值。记 $P_{i,j}(x)$ 为过 $x_i,\dots,x_{i+j}$ 的插值多项式在 $x$ 处的值，则

$$P_{i,0}(x)=y_i,\qquad P_{i,j}(x)=\frac{(x-x_{i+j})P_{i,j-1}(x)-(x-x_i)P_{i+1,j-1}(x)}{x_i-x_{i+j}}.$$

只需 $\mathcal{O}(n^{2})$ 次运算即可算出单点的插值值，中间结果组成三角形表；发现精度不够时，增加节点只需在表边补一列，旧值仍可复用。

每个 $P_{i,j}$ 只依赖于节点 $x_i,\dots,x_{i+j}$，故可按对角线逐列计算。

!!! example "例 4.1（Neville 表）"
    已知 $f(2)=\frac12$、$f(3)=\frac13$、$f(4)=\frac14$（即 $f(x)=1/x$），用 Neville 算法求 $f(3.5)$ 的二次插值近似。

??? note "解答"
    **解**：记 $x=3.5$，$P_{i,0}=f(x_i)$。一阶：
    
    $$P_{0,1}=\frac{(3.5-3)\cdot\frac12-(3.5-2)\cdot\frac13}{2-3}=\frac14,$$
    
    $$P_{1,1}=\frac{(3.5-4)\cdot\frac13-(3.5-3)\cdot\frac14}{3-4}=\frac7{24}.$$
    
    二阶：
    
    $$P_{0,2}=\frac{(3.5-4)\cdot\frac14-(3.5-2)\cdot\frac7{24}}{2-4}=\frac9{32}.$$
    
    与真值 $\frac{1}{3.5}=\frac27$ 相比，误差为 $\frac9{32}-\frac27=-\frac1{224}\approx-4.5\times10^{-3}$。$\square$

## 5. 差商与高阶导数

差商与导数的关系是余项与误差估计的枢纽。

!!! abstract "定理 5.1（差商与高阶导数）"
    设 $n\ge1$，$f\in C^{n}[a,b]$，节点 $x_0,\dots,x_n\in[a,b]$ 互不相同。则存在 $\xi$ 介于 $\min_i x_i$ 与 $\max_i x_i$ 之间，使
    
    $$f[x_0,x_1,\dots,x_n]=\frac{f^{(n)}(\xi)}{n!}.$$

??? note "证明"
    **要证**：存在 $\xi$ 介于 $\min_i x_i$ 与 $\max_i x_i$ 之间，使 $f[x_0,\dots,x_n]=f^{(n)}(\xi)/n!$。
    
    **已知**：$f\in C^{n}[a,b]$，故可对 $g=f-p_n$ 反复使用 Rolle 定理；$p_n$ 是 $f$ 在 $x_0,\dots,x_n$ 上的插值多项式（定理 1.2），并由 Newton 公式写成
    
    $$p_n(x)=f[x_0]+f[x_0,x_1](x-x_0)+\cdots+f[x_0,\dots,x_n]\prod_{j=0}^{n-1}(x-x_j).$$
    
    **第一步（读出最高次项系数）**：上式只有最后一项含 $\prod_{j=0}^{n-1}(x-x_j)$，这是首项系数为 $1$ 的 $n$ 次多项式，其余各项次数都低于 $n$，故 $p_n$ 的 $x^n$ 系数为 $f[x_0,\dots,x_n]$。
    
    **第二步（求 $n$ 阶导）**：次数不超过 $n$ 的多项式的 $n$ 阶导数为 $n!$ 乘最高次项系数，故
    
    $$p_n^{(n)}(x)=n!\,f[x_0,\dots,x_n].$$
    
    **第三步（数零点并用 Rolle 定理）**：令 $g=f-p_n$。由插值条件 $g(x_i)=0$（$i=0,\dots,n$），$g$ 有 $n+1$ 个互异零点。逐次施用 Rolle 定理：$g'$ 至少有 $n$ 个零点，$g''$ 至少有 $n-1$ 个，……，$g^{(n)}$ 至少有 $1$ 个零点，记为 $\xi$；这些零点都取自相邻零点之间，故 $\xi$ 落在 $\min_i x_i$ 与 $\max_i x_i$ 之间。
    
    **第四步（在 $\xi$ 处取值）**：
    
    $$0=g^{(n)}(\xi)=f^{(n)}(\xi)-p_n^{(n)}(\xi)=f^{(n)}(\xi)-n!\,f[x_0,\dots,x_n],$$
    
    即 $f[x_0,\dots,x_n]=f^{(n)}(\xi)/n!$。
    
    **结论**：$n$ 阶差商等于 $f^{(n)}$ 在某个内点处的取值除以 $n!$。$\square$

当 $n=1$ 时定理 5.1 就是中值定理 $f[x_0,x_1]=f'(\xi)$；若 $f$ 是次数不超过 $n$ 的多项式，则 $n$ 阶差商恒等于 $f$ 的 $x^n$ 系数。


## 例题

!!! example "例 6.1（差商表与 Newton 插值）"
    取 $f(x)=\ln x$，已知 $f(1)=0$、$f(2)=0.693147$、$f(3)=1.098612$、$f(4)=1.386294$，作差商表并用 Newton 公式估计 $f(2.5)$。

??? note "解答"
    **解**：一阶差商：
    
    - $f[1,2]=0.693147$；
    - $f[2,3]=0.405465$；
    - $f[3,4]=0.287682$。
    
    二阶差商：
    
    $$f[1,2,3]=\frac{0.405465-0.693147}{3-1}=-0.143841,\qquad f[2,3,4]=\frac{0.287682-0.405465}{4-2}=-0.058892.$$
    
    三阶差商：
    
    $$f[1,2,3,4]=\frac{-0.058892-(-0.143841)}{4-1}=0.028316.$$
    
    代入 Newton 公式（节点 $1,2,3,4$）：
    
    $$p_3(x)=0+0.693147(x-1)-0.143841(x-1)(x-2)+0.028316(x-1)(x-2)(x-3).$$
    
    取 $x=2.5$：$p_3(2.5)=1.039721-0.107881-0.010619=0.921221$。真值 $\ln 2.5=0.916291$，误差约 $4.9\times10^{-3}$。误差随节点的变化见[插值余项、Runge 现象与插值矩阵](interpolation-error-runge.md)。$\square$

## 习题

1. 证明：若 $p$ 是次数不超过 $n$ 的多项式，则它在 $n+1$ 个互异节点上的插值多项式就是 $p$ 本身。
2. 设 $x_0,\dots,x_n$ 为互异节点，证明 $\sum_{k=0}^{n}\ell_k(x)\equiv1$，并说明其几何意义。
3. 用差商定义证明 $f[x_0,x_1]=f[x_1,x_0]$，并说明 Newton 公式换一种节点顺序展开得到的是同一个多项式。

??? note "习题答案"
    **1.** 设 $q$ 是插值多项式，令 $r=p-q$。则 $\deg r\le n$，且 $r$ 在 $n+1$ 个互异节点为零；次数不超过 $n$ 的多项式不可能有 $n+1$ 个互异零点，故 $r\equiv0$，即 $q=p$。
    
    **2.** 取 $y_k\equiv1$。常函数 $1$ 是次数为 $0$ 的插值多项式，由定理 1.2 的唯一性，$\sum_k\ell_k$ 与它相等。几何意义：Lagrange 基函数在节点上构成“取节点值”的坐标，常函数的坐标为全 $1$。
    
    **3.** $f[x_0,x_1]=\frac{f(x_1)-f(x_0)}{x_1-x_0}$，而 $f[x_1,x_0]=\frac{f(x_0)-f(x_1)}{x_0-x_1}=\frac{f(x_1)-f(x_0)}{x_1-x_0}$。按两种节点顺序写 Newton 公式，所得多项式都满足同一组插值条件且次数不超过 $n$，由定理 1.2 的唯一性，它们是同一个多项式。

## 相关页面

- 先修：[误差分析与计算机算术](error-arithmetic.md)（误差与数值稳定性）
- 概览：[插值法](interpolation.md)
- 同组：[插值余项、Runge 现象与插值矩阵](interpolation-error-runge.md)、[Hermite 插值与三次样条](interpolation-hermite-spline.md)
- 后续：[函数逼近与最小二乘拟合](approximation.md)、[数值积分与数值微分](numerical-integration.md)
- 线性代数：[线性方程组直接解法](linear-systems-direct.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)
