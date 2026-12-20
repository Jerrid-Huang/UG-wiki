# 二次规划与可行方向法

二次规划的目标函数是二次函数、约束全为线性，可行域因而保持为凸集，而 KKT 条件则化为线性方程组，可以借助线性规划求解。本页先给出二次规划的模型、凸性与 KKT 充要条件，再说明 KKT 条件的线性化及带人工变量的辅助线性规划，最后介绍 Zoutendijk 可行方向法的方向子问题、步长选择与适用条件。

!!! tip "前置与后续"
    前置：线性规划的单纯形法与对偶理论见[线性规划](linear-programming.md)与[对偶理论与敏感性分析](lp-duality.md)；一般 Lagrange 乘子、KKT 条件与凸规划见[非线性规划](nonlinear-programming.md)。

    后续：更一般的 KKT 条件与对偶证明见[最优性条件](../opt/optimality.md)与[对偶理论](../opt/duality.md)，乘子型算法见[增广拉格朗日法](../opt/alm.md)，全部知识点见[运筹学总览](index.md)与[最优化](../opt/index.md)。

## 1. 二次规划的模型与凸性

二次规划的可行域由线性不等式与非负约束围成，因此是凸集；问题的性质主要由目标函数的二次项决定。取对称矩阵 $Q=(c_{jk})$，并以 $c=(c_1,\dots,c_n)^{\mathrm T}$ 记一次项系数，标准模型为

$$
\begin{aligned}
\min\quad & f(X)=\sum_{j=1}^n c_jx_j+\frac12\sum_{j=1}^n\sum_{k=1}^n c_{jk}x_jx_k,\\
\text{s.t.}\quad & g_i(X)=\sum_{j=1}^n a_{ij}x_j+b_i\ge0,\quad i=1,\dots,m,\\
& x_j\ge0,\quad j=1,\dots,n,
\end{aligned}
$$

其中 $c_{jk}=c_{kj}$。目标函数可写为 $f(X)=c^{\mathrm T}X+\frac12X^{\mathrm T}QX$，梯度为 $\nabla f(X)=c+QX$。

!!! abstract "定义 1.1（二次规划）"
    若目标函数为二次函数、约束条件全为线性，则称该规划为二次规划。矩阵 $Q$ 称为二次项矩阵；当 $Q$ 正定（半正定）时，$f$ 为严格凸（凸）函数，问题称为严格凸（凸）二次规划。极大化问题中若 $Q$ 负定（半负定），则目标函数严格凹（凹），同样属于凸规划。

目标函数的凸性完全由 $Q$ 决定；凸性一旦成立，KKT 条件就从必要条件升级为充分条件。

!!! abstract "定理 1.1（凸二次规划的 KKT 充要条件）"
    设 $Q$ 半正定，$X^*$ 为可行点。则 $X^*$ 是全局最优解当且仅当存在 $y_j\ge0$（$j=1,\dots,n+m$）使 $\nabla f(X^*)-\sum_{i=1}^m y_{n+i}\nabla g_i(X^*)-\sum_{j=1}^n y_j e_j=0$，且 $y_jx_j^*=0$（$j=1,\dots,n$）、$y_{n+i}g_i(X^*)=0$（$i=1,\dots,m$）。其中 $e_j$ 为第 $j$ 个单位向量。

??? note "证明"
    **要证**：在 $Q$ 半正定条件下，$X^*$ 全局最优与存在上述非负乘子等价。
    **已知**：(1) $Q$ 半正定；(2) $a_i=(a_{i1},\dots,a_{in})^{\mathrm T}$，$g_i(X)=a_i^{\mathrm T}X+b_i$；(3) $X^*$ 可行，记 $J=\{i:g_i(X^*)=0\}$，$J_0=\{j:x_j^*=0\}$。

    **第一步**（充分性）。任取可行 $X$，由二次展开及 $Q$ 半正定得 $f(X)-f(X^*)\ge\nabla f(X^*)^{\mathrm T}(X-X^*)$；代入梯度等式并注意 $y_j=0$（$j\notin J_0$）、$y_{n+i}=0$（$i\notin J$），有 $\nabla f(X^*)^{\mathrm T}(X-X^*)=\sum_{i\in J}y_{n+i}a_i^{\mathrm T}(X-X^*)+\sum_{j\in J_0}y_j(x_j-x_j^*)$。对 $i\in J$，$a_i^{\mathrm T}(X-X^*)=g_i(X)-g_i(X^*)=g_i(X)\ge0$；对 $j\in J_0$，$x_j^*=0$ 且 $x_j\ge0$。两项均非负，故 $f(X)\ge f(X^*)$。

    **第二步**（必要性）。设 $X^*$ 为全局最优，令 $D$ 满足 $a_i^{\mathrm T}D\ge0$（$i\in J$）与 $d_j\ge0$（$j\in J_0$）。充分小的 $\lambda>0$ 下 $X^*+\lambda D$ 仍可行，故 $f(X^*+\lambda D)\ge f(X^*)$；两边除以 $\lambda$ 并令 $\lambda\to0^+$，得 $\nabla f(X^*)^{\mathrm T}D\ge0$。

    **第三步**（Farkas 引理）。第二步说明 $\nabla f(X^*)$ 属于上述方向锥的对偶锥；由 Farkas 引理，它可写成 $\sum_{i\in J}y_{n+i}a_i+\sum_{j\in J_0}y_je_j$，其中系数非负。令其余乘子为零，即得梯度等式与互补条件。

    **结论**：$X^*$ 最优当且仅当 KKT 条件成立。$\square$

由于约束全为线性，定理 1.1 不需要再单独假设起作用约束的梯度线性无关；这一点与一般非线性规划不同。

## 2. KKT 条件的线性化与辅助线性规划

对一般非线性规划，KKT 条件是非线性方程组；对二次规划，由于 $\nabla f(X)=c+QX$，KKT 条件成为线性方程加互补条件。这正是它适合用线性规划求解的原因。

对约束 $g_i(X)\ge0$ 的乘子记为 $y_{n+i}$，对非负约束 $x_j\ge0$ 的乘子记为 $y_j$。引入松弛变量 $x_{n+i}=g_i(X)\ge0$，即得 $\sum_{j=1}^n a_{ij}x_j-x_{n+i}+b_i=0$（$i=1,\dots,m$）。

!!! abstract "定理 2.1（KKT 条件的线性化）"
    二次规划的 KKT 条件等价于线性方程组

    $$
    -\sum_{k=1}^n c_{jk}x_k+\sum_{i=1}^m a_{ij}y_{n+i}+y_j=c_j,\qquad j=1,\dots,n,
    $$

    松弛方程 $\sum_{j=1}^n a_{ij}x_j-x_{n+i}+b_i=0$（$i=1,\dots,m$），以及互补条件 $x_jy_j=0$（$j=1,\dots,n+m$）和非负性 $x_j,y_j\ge0$。

??? note "推导"
    **要证**：把 KKT 条件逐项代入 $\nabla f(X)=c+QX$ 后得到上述线性方程组与互补条件。
    **已知**：(1) $g_i(X)=a_i^{\mathrm T}X+b_i$；(2) 约束 $x_j\ge0$ 的梯度为 $e_j$；(3) KKT 条件为 $\nabla f(X^*)-\sum_{i=1}^m y_{n+i}a_i-\sum_{j=1}^n y_je_j=0$ 与 $y_jx_j^*=y_{n+i}g_i(X^*)=0$。

    **第一步**（目标梯度）。$\nabla f(X^*)=c+QX^*$，其第 $j$ 分量为 $c_j+\sum_{k=1}^n c_{jk}x_k^*$。代入梯度等式并移项即得线性方程的第一组。

    **第二步**（松弛变量）。由 $g_i(X^*)=x_{n+i}^*\ge0$ 得 $\sum_j a_{ij}x_j^*-x_{n+i}^*+b_i=0$。

    **第三步**（互补条件）。$y_jx_j^*=0$ 与 $y_{n+i}g_i(X^*)=y_{n+i}x_{n+i}^*=0$ 合并为 $x_jy_j=0$（$j=1,\dots,n+m$）。

    **结论**：KKT 条件化为上述线性方程组与互补条件。$\square$

方程组第一组的右端 $c_j$ 可正可负，需引入人工变量才能立刻得到初始基本可行解。为此对第 $j$ 行加入 $z_j\ge0$，其系数取符号函数 $\operatorname{sgn}(c_j)$：$c_j\ge0$ 时取 $1$，$c_j<0$ 时取 $-1$。线性方程组改写为

$$
-\sum_{k=1}^n c_{jk}x_k+\sum_{i=1}^m a_{ij}y_{n+i}+y_j+\operatorname{sgn}(c_j)z_j=c_j,\qquad j=1,\dots,n.
$$

取 $z_j=\operatorname{sgn}(c_j)c_j=|c_j|$、$x_{n+i}=b_i$、$x_j=y_j=0$，便得到初始基本可行解（这要求 $b_i\ge0$）。为迫使人工变量为零，考虑辅助线性规划

$$
\begin{aligned}
\min\quad & \varphi(Z)=\sum_{j=1}^n z_j,\\
\text{s.t.}\quad & -\sum_{k=1}^n c_{jk}x_k+\sum_{i=1}^m a_{ij}y_{n+i}+y_j+\operatorname{sgn}(c_j)z_j=c_j,\\
& \sum_{j=1}^n a_{ij}x_j-x_{n+i}+b_i=0,\\
& x_j,y_j,z_j\ge0.
\end{aligned}
$$

其中 $x_j,y_j$ 取 $j=1,\dots,n+m$，$z_j$ 取 $j=1,\dots,n$。求解时还必须保持互补条件，即对每个 $j$，$x_j$ 与 $y_j$ 不能同时为基变量；一旦单纯形法的枢轴使两者同时为正，所得解就不再对应原问题。这就是 Wolfe 辅助线性规划的要点。

若辅助线性规划的最优解中 $z_1=\dots=z_n=0$，则 $(x_1,\dots,x_n)$ 就是原二次规划的最优解；若 $\sum z_j>0$，则该问题没有满足 KKT 条件的点（在 $Q$ 半正定且可行时通常不会发生）。

## 3. 可行方向法的方向子问题

现在转向约束极值问题的一般求解。设 $X^{(k)}$ 是可行点但不是极小点；只要找到一个既可行又使目标下降的方向，就能继续迭代。Zoutendijk 可行方向法把“找方向”写成线性规划。

记起作用约束下标集为 $J(X^{(k)})=\{j:g_j(X^{(k)})=0\}$。方向 $D$ 在 $X^{(k)}$ 处可行，需对 $j\in J(X^{(k)})$ 有 $\nabla g_j(X^{(k)})^{\mathrm T}D\ge0$；为下降，还需 $\nabla f(X^{(k)})^{\mathrm T}D<0$。把这两个要求对齐并引入变量 $\eta$，得到方向子问题

$$
\begin{aligned}
\min\quad & \eta\\
\text{s.t.}\quad & \nabla f(X^{(k)})^{\mathrm T}D\le\eta,\\
& -\nabla g_j(X^{(k)})^{\mathrm T}D\le\eta,\quad j\in J(X^{(k)}),\\
& -1\le d_i\le1,\quad i=1,\dots,n.
\end{aligned}
$$

其中 $d_i$ 是 $D$ 的分量。最后一行限制方向的各个分量，避免线性规划无界；方向的实际作用只取决于各分量的相对大小。由于 $D=0$ 可行并给出 $\eta=0$，最优值 $\eta_k$ 必不大于零。

!!! abstract "定理 3.1（方向子问题的判别）"
    设 $X^{(k)}$ 可行，$J(X^{(k)})\ne\varnothing$，$(D^{(k)},\eta_k)$ 为上述线性规划的最优解。若 $\eta_k<0$，则 $D^{(k)}$ 是可行下降方向；若 $\eta_k=0$ 且起作用约束的梯度线性无关，则 $X^{(k)}$ 是 KKT 点。

??? note "证明"
    **要证**：$\eta_k<0$ 时 $D^{(k)}$ 可行且下降，$\eta_k=0$ 且正则时 $X^{(k)}$ 满足 KKT。
    **已知**：(1) $X^{(k)}$ 可行，$J=J(X^{(k)})$ 非空；(2) $(D^{(k)},\eta_k)$ 取最低值，且 $\eta_k\le0$；(3) 起作用约束梯度线性无关。

    **第一步**（下降与可行）。由约束得 $\nabla f(X^{(k)})^{\mathrm T}D^{(k)}\le\eta_k<0$，故 $D^{(k)}$ 是下降方向；同时对 $j\in J$ 有 $-\nabla g_j(X^{(k)})^{\mathrm T}D^{(k)}\le\eta_k<0$，即 $\nabla g_j(X^{(k)})^{\mathrm T}D^{(k)}>0$。对未起作用约束，由连续性，充分小的 $\lambda>0$ 下仍满足 $g_j(X^{(k)}+\lambda D^{(k)})\ge0$，故 $D^{(k)}$ 可行。

    **第二步**（$\eta_k=0$ 推出 KKT）。反设不存在 $y_j\ge0$（$j\in J$）使 $\nabla f(X^{(k)})=\sum_{j\in J}y_j\nabla g_j(X^{(k)})$。令 $a_0=\nabla f(X^{(k)})$、$a_j=-\nabla g_j(X^{(k)})$（$j\in J$），以它们为行构成矩阵 $A$；由 Gordan 择一定理，非负解 $A^{\mathrm T}\lambda=0$ 与满足 $A D<0$ 的方向 $D$ 恰有一个成立。若前者成立，$\lambda_0=0$ 时 $\sum_{j\in J}\lambda_j\nabla g_j(X^{(k)})=0$ 与线性无关矛盾，$\lambda_0>0$ 时又解出乘子，与反设矛盾；故后者成立，即存在 $D$ 使 $\nabla f(X^{(k)})^{\mathrm T}D<0$、$\nabla g_j(X^{(k)})^{\mathrm T}D>0$。

    **第三步**（缩放得到更小的 $\eta$）。上述不等式是严格齐次的，把 $D$ 缩放使 $|d_i|\le1$，取 $\eta=\max\{\nabla f(X^{(k)})^{\mathrm T}D,\,-\nabla g_j(X^{(k)})^{\mathrm T}D\}<0$，则 $D$ 满足子问题约束，与 $\eta_k=0$ 矛盾。故乘子存在；对未起作用约束取乘子为零，即得 KKT 条件。

    **结论**：判别准则成立。$\square$

## 4. 步长与算法流程

方向确定后，步长要同时保证新点可行和目标下降：先求保持可行的最大步长 $\bar\lambda_k=\max\{\lambda\ge0:g_j(X^{(k)}+\lambda D^{(k)})\ge0,\ j=1,\dots,\ell\}$，再解一维极值问题 $\lambda_k=\arg\min_{0\le\lambda\le\bar\lambda_k}f(X^{(k)}+\lambda D^{(k)})$。由于约束是线性的，由 $g_j(X^{(k)})+\lambda\nabla g_j(X^{(k)})^{\mathrm T}D^{(k)}\ge0$ 可直接算出 $\bar\lambda_k$；若没有约束给出有限上界，则取 $\bar\lambda_k=+\infty$，步长完全由一维搜索决定。于是算法从可行初始点 $X^{(0)}$ 出发循环：求 $J(X^{(k)})$，若 $J(X^{(k)})=\varnothing$ 且 $\|\nabla f(X^{(k)})\|^2\le\varepsilon_1$ 则停止，若 $J$ 为空但梯度范数大于 $\varepsilon_1$ 就取 $D^{(k)}=-\nabla f(X^{(k)})$；$J$ 非空时解方向子问题得 $(D^{(k)},\eta_k)$，当 $|\eta_k|\le\varepsilon_2$ 时停止；再用上面的式子求 $\lambda_k$ 并令 $X^{(k+1)}=X^{(k)}+\lambda_kD^{(k)}$，$k:=k+1$ 后回到求 $J$ 的一步。

算法产生的每个迭代点都保持可行，目标函数值单调下降，这是可行方向法的共同特点；Zoutendijk 方法的特点在于用线性规划系统给出方向，并以最优值 $\eta_k$ 判别是否已接近 KKT 点。

## 5. 读解说明与适用条件

辅助线性规划中的 $y$ 就是 KKT 乘子：$y_{n+i}$ 对应约束 $g_i(X)\ge0$，$y_j$ 对应 $x_j\ge0$。在凸问题中，$y_{n+i}$ 也可解释为增加一单位右端 $b_i$ 带来的最优值变化，具有影子价格的含义，与[对偶理论](lp-duality.md)中的对偶变量一致。

使用辅助线性规划时应注意三点。其一，初始解要求 $b_i\ge0$；若某个 $b_i<0$，需先引入人工变量或使用第一阶段方法获得初始基本可行解。其二，求解过程中必须维护互补条件，不能让同一对 $x_j,y_j$ 同时成为基变量。其三，只有 $Q$ 正定或半正定时，KKT 条件才充分；$Q$ 不定时，辅助线性规划给出的点可能只是鞍点，必须再检查二阶条件或直接比较目标值。

可行方向法适用于目标与约束连续可微、能够产生可行初始点的场合；它每一步都保持可行，适合对不可行中间点敏感的工程问题。但其收敛依赖方向子问题的求解，迭代点在约束边界附近可能出现锯齿，且一般只保证收敛到 KKT 点；对非凸问题，所得点可能只是局部极小点。若模型含等式约束，把它改写成两个方向相反的不等式会人为造成起作用梯度线性相关，此时应保留等式形式并改用带等式乘子的 KKT 条件。

## 例题

!!! example "例 2.1（二次规划的辅助线性规划）"
    求解二次规划

    $$
    \max\ F(X)=8x_1+10x_2-x_1^2-x_2^2,\qquad \text{s.t.}\quad 3x_1+2x_2\le6,\quad x_1,x_2\ge0.
    $$

??? note "解答"
    化为极小化：$\min\ f(x_1,x_2)=x_1^2+x_2^2-8x_1-10x_2$，约束为 $g_1(X)=6-3x_1-2x_2\ge0$。对照标准模型，有 $c_1=-8$、$c_2=-10$、$c_{11}=c_{22}=2$、$c_{12}=0$、$b_1=6$、$a_{11}=-3$、$a_{12}=-2$。二次项矩阵 $Q=2I$ 正定，故为严格凸二次规划。

    因为 $c_1,c_2<0$，人工变量前均取负号。辅助线性规划为

    $$
    \begin{aligned}
    \min\quad & \varphi=z_1+z_2\\
    \text{s.t.}\quad & 2x_1+3y_3-y_1+z_1=8,\\
    & 2x_2+2y_3-y_2+z_2=10,\\
    & 3x_1+2x_2+x_3=6,\\
    & x_1,x_2,x_3,y_1,y_2,y_3,z_1,z_2\ge0,
    \end{aligned}
    $$

    并保持 $x_1y_1=x_2y_2=x_3y_3=0$。用单纯形法求得最优解

    $$
    x_1=\frac4{13},\quad x_2=\frac{33}{13},\quad x_3=0,\quad y_1=y_2=0,\quad y_3=\frac{32}{13},\quad z_1=z_2=0.
    $$

    于是原问题的最优解为 $x_1^*=4/13$、$x_2^*=33/13$，且

    $$
    F(X^*)=8\cdot\frac4{13}+10\cdot\frac{33}{13}-\left(\frac4{13}\right)^2-\left(\frac{33}{13}\right)^2=\frac{277}{13}\approx21.31.
    $$

    对应的 KKT 乘子为 $y_1=y_2=0$、$y_3=32/13$，满足 $\nabla f=(2x_1-8,2x_2-10)=(-96/13,-64/13)=y_3\nabla g_1$ 及 $x_3y_3=0$；由定理 1.1，这也是全局最优解。

!!! example "例 3.1（可行方向法的两步迭代）"
    用 Zoutendijk 可行方向法求解

    $$
    \max\ \bar f(X)=4x_1+4x_2-x_1^2-x_2^2,\qquad \text{s.t.}\quad x_1+2x_2\le4.
    $$

    从 $X^{(0)}=(0,0)^{\mathrm T}$ 出发，并取足够小的 $\varepsilon_1$。

??? note "解答"
    写为极小化形式：$\min\ f(X)=-4x_1-4x_2+x_1^2+x_2^2$，$g_1(X)=4-x_1-2x_2\ge0$。此时 $\nabla f=(2x_1-4,2x_2-4)^{\mathrm T}$，$\nabla g_1=(-1,-2)^{\mathrm T}$。

    在 $X^{(0)}=(0,0)$ 处，$f(X^{(0)})=0$，$g_1(X^{(0)})=4>0$，故 $J(X^{(0)})=\varnothing$；又 $\|\nabla f(X^{(0)})\|^2=32>\varepsilon_1$，取 $D^{(0)}=-\nabla f(X^{(0)})=(4,4)^{\mathrm T}$。沿射线有

    $$
    X^{(1)}=X^{(0)}+\lambda D^{(0)}=(4\lambda,4\lambda)^{\mathrm T},\qquad f(X^{(1)})=32\lambda^2-32\lambda,\qquad g_1(X^{(1)})=4-12\lambda.
    $$

    可行步长上限为 $\bar\lambda=1/3$，而 $f$ 的无约束极小点在 $\lambda=1/2$，故取 $\lambda_0=1/3$，得 $X^{(1)}=(4/3,4/3)^{\mathrm T}$、$f(X^{(1)})=-64/9$。

    在 $X^{(1)}$ 处 $g_1(X^{(1)})=0$，$J(X^{(1)})=\{1\}$。方向子问题是

    $$
    \begin{aligned}
    \min\quad & \eta\\
    \text{s.t.}\quad & -\frac43(d_1+d_2)\le\eta,\\
    & d_1+2d_2\le\eta,\\
    & -1\le d_1,d_2\le1.
    \end{aligned}
    $$

    用单纯形法解得 $(D^{(1)},\eta_1)=((1,-7/10)^{\mathrm T},-2/5)$。沿此方向

    $$
    X^{(2)}=(4/3+\lambda,\ 4/3-7\lambda/10)^{\mathrm T},\qquad f(X^{(2)})=\frac{149}{100}\lambda^2-\frac25\lambda-\frac{64}{9}.
    $$

    一维极小点 $\lambda_1=20/149\approx0.134$，于是 $X^{(2)}=(656/447,554/447)^{\mathrm T}\approx(1.468,1.239)^{\mathrm T}$，$g_1(X^{(2)})=8/149>0$，$f(X^{(2)})\approx-7.138$。继续迭代可得 $X^*=(1.6,1.2)^{\mathrm T}$、$f(X^*)=-7.2$，故原问题的最优值为 $\bar f(X^*)=7.2$。

## 习题

**习题 1.** 判断二次规划 $\min (x_1-1)^2+(x_2-1)^2$（约束 $x_1+x_2\le1$，$x_1,x_2\ge0$）的凸性，写出其 KKT 条件与辅助线性规划，并求最优解。

**习题 2.** 对 $\min (x_1-1)^2+(x_2-2)^2$（约束 $x_1+x_2\le2$，$x_1,x_2\ge0$），从 $X^{(0)}=(0,2)^{\mathrm T}$ 出发，用 Zoutendijk 可行方向法完成一步迭代。

**习题 3.** 考虑 $\min x_1^2-x_2^2+x_1x_2$（约束 $x_1,x_2\ge0$，$x_1+x_2\le2$）。判断它是否为凸规划，验证 $(0,0)$ 满足 KKT 条件，并求全局最优解。

??? note "习题答案"
    **习题 1**：目标函数的二次项矩阵为 $Q=2I$，正定，故为严格凸规划。KKT 条件为 $2x_1-2+y_3-y_1=0$、$2x_2-2+y_3-y_2=0$、$x_1+x_2+x_3=1$ 及互补条件。辅助线性规划中人工变量 $z_1,z_2$ 的方程为 $2x_1+y_3-y_1+z_1=2$、$2x_2+y_3-y_2+z_2=2$，目标为 $\min z_1+z_2$。解得 $x_1=x_2=1/2$、$x_3=0$、$y_1=y_2=0$、$y_3=1$、$z_1=z_2=0$，故最优解为 $(1/2,1/2)$，最优值 $1/2$。

    **习题 2**：记 $f=(x_1-1)^2+(x_2-2)^2$。在 $X^{(0)}=(0,2)$ 处 $\nabla f=(-2,0)^{\mathrm T}$，起作用约束为 $g_1=2-x_1-x_2\ge0$ 与 $x_1\ge0$，故方向子问题为 $\min\eta$，s.t. $-2d_1\le\eta$、$d_1+d_2\le\eta$、$-d_1\le\eta$、$-1\le d_1,d_2\le1$。解得 $D^{(0)}=(1/2,-1)^{\mathrm T}$、$\eta_0=-1/2$。沿 $X^{(0)}+\lambda D^{(0)}=(\lambda/2,2-\lambda)$ 有 $f=1+\frac54\lambda^2-\lambda$，极小点为 $\lambda=2/5$，且此步长满足所有约束，故 $X^{(1)}=(1/5,8/5)^{\mathrm T}$、$f(X^{(1)})=4/5$。

    **习题 3**：二次项矩阵 $Q=\begin{pmatrix}2&1\\1&-2\end{pmatrix}$ 的特征值为 $\pm\sqrt5$，不定，故不是凸规划。在 $(0,0)$ 处 $\nabla f=(0,0)$，取乘子为零即满足 KKT 条件，但 $f(0,0)=0$，而可行点 $(0,2)$ 处 $f=-4$，说明 KKT 条件不是充分的。固定 $x_1$ 时 $f$ 关于 $x_2$ 为凹二次函数，最小值在边界上；在 $x_2=0$ 上 $f=x_1^2\ge0$，在 $x_2=2-x_1$ 上 $f=-4+6x_1-x_1^2$ 在端点取最小值 $-4$（$x_1=0$）或 $4$（$x_1=2$），故全局最优解为 $(0,2)$，最优值 $-4$。

## 相关页面

- [非线性规划](nonlinear-programming.md)：KKT 条件、凸规划与外点罚函数的一般理论。
- [线性规划](linear-programming.md)：单纯形法、对偶与退化处理。
- [对偶理论与敏感性分析](lp-duality.md)：影子价格与经济解释。
- [最优化](../opt/index.md)：凸优化与算法总览。
- [最优性条件](../opt/optimality.md)：KKT 条件与二阶条件的严格推导。
- [增广拉格朗日法](../opt/alm.md)：乘子型约束算法。
- [运筹学总览](index.md)：本区全部知识点与阅读顺序。

