# 二次规划与可行方向法

二次规划的目标函数是二次函数、约束全为线性，此时 KKT（Karush–Kuhn–Tucker）条件的梯度方程是线性方程，最优性条件化为线性方程组加互补条件，可用线性规划技术求解。本页先给出二次规划模型与 KKT 条件，再说明 Wolfe 辅助线性规划与 Zoutendijk 可行方向法的初始化与迭代规则，最后交代正确性与适用边界。结论形态是全局最优解或 KKT 点，其成立范围取决于 $Q$ 的定性与约束规格。

!!! tip "前置与后续"
    前置：[非线性规划](nonlinear-programming.md) 的 KKT 条件与凸规划；[线性规划](linear-programming.md) 的单纯形法；[对偶理论与敏感性分析](lp-duality.md) 的影子价格。

    后续：更一般的 KKT 与对偶见[最优性条件](../opt/optimality.md)、[对偶理论](../opt/duality.md)，乘子型算法见[增广拉格朗日函数法](../opt/alm.md)。

## 1. 模型、记法与 KKT 条件

本节定出决策变量、参数与 KKT 条件；后文的辅助线性规划与方向子问题都在此记号下展开。

记决策变量 $X=(x_1,\dots,x_n)^{\mathrm T}$、对称矩阵 $Q=(q_{jk})$、向量 $c=(c_1,\dots,c_n)^{\mathrm T}$，取 $a_i=(a_{i1},\dots,a_{in})^{\mathrm T}$、右端 $b_i$，$e_j$ 为第 $j$ 个单位坐标向量，$I$ 为单位矩阵。二次规划的标准型为

$$
\begin{aligned}
\min\quad & f(X)=c^{\mathrm T}X+\tfrac12 X^{\mathrm T}QX,\\
\text{s.t.}\quad & g_i(X)=a_i^{\mathrm T}X+b_i\ge0,\quad i=1,\dots,m,\\
& x_j\ge0,\quad j=1,\dots,n.
\end{aligned}
$$

其中 $q_{jk}=q_{kj}$，梯度 $\nabla f(X)=c+QX$，$\nabla g_i(X)=a_i$；可行域 $S=\{X:x_j\ge0,\ g_i(X)\ge0\}$ 是多面体。

!!! abstract "定义 1.1（二次规划）"
    目标函数为二次函数、约束全为线性的规划称为二次规划（quadratic programming, QP），$Q$ 称为二次项矩阵。若 $Q$ 半正定，则 $f$ 凸、$S$ 凸，称凸二次规划；$Q$ 正定时 $f$ 严格凸。$\max$ 型问题把目标乘以 $-1$ 化为上述 $\min$ 型。

!!! abstract "定义 1.2（KKT 条件）"
    对约束 $g_i\ge0$ 与 $x_j\ge0$ 分别引入乘子 $\mu_i\ge0$、$\nu_j\ge0$。可行点 $X$ 满足

    $$
    c+QX-\sum_{i=1}^m\mu_i a_i-\nu=0,\qquad \mu_i g_i(X)=0,\quad \nu_jx_j=0,
    $$

    其中 $\nu=(\nu_1,\dots,\nu_n)^{\mathrm T}$，则称 $X$ 为 KKT 点。

$Q$ 半正定时，由[非线性规划](nonlinear-programming.md)中凸规划的 KKT 充分性，KKT 点即全局最优解；非凸时 KKT 点只是候选点。

## 2. 初始化：人工变量与初始可行点

由于 $\nabla f(X)=c+QX$ 是线性的，KKT 的梯度方程是线性方程；令 $x_{n+i}=g_i(X)$（$i=1,\dots,m$）为松弛变量，互补条件保留为乘积条件。为使方程组取得初始基可行解，引入人工变量。此时 KKT 条件中的线性部分为

$$
\begin{aligned}
-\sum_{k=1}^n q_{jk}x_k+\sum_{i=1}^m a_{ij}\mu_i+\nu_j&=c_j,\quad j=1,\dots,n,\\
\sum_{j=1}^n a_{ij}x_j-x_{n+i}+b_i&=0,\quad i=1,\dots,m,
\end{aligned}
$$

互补条件为 $x_j\nu_j=0$（$j=1,\dots,n$）与 $x_{n+i}\mu_i=0$（$i=1,\dots,m$）。由于 $c_j$ 可正可负，对第 $j$ 行加入 $z_j\ge0$，系数取 $\operatorname{sgn}(c_j)$（$c_j\ge0$ 取 $1$，$c_j<0$ 取 $-1$），得 Wolfe 辅助线性规划

$$
\begin{aligned}
\min\quad & \varphi=\sum_{j=1}^n z_j,\\
\text{s.t.}\quad & -\sum_{k=1}^n q_{jk}x_k+\sum_{i=1}^m a_{ij}\mu_i+\nu_j+\operatorname{sgn}(c_j)z_j=c_j,\quad j=1,\dots,n,\\
& \sum_{j=1}^n a_{ij}x_j-x_{n+i}+b_i=0,\quad i=1,\dots,m,\\
& x_j,x_{n+i},\nu_j,\mu_i,z_j\ge0.
\end{aligned}
$$

求解时必须保持互补条件 $x_j\nu_j=0$（$j=1,\dots,n$）与 $x_{n+i}\mu_i=0$（$i=1,\dots,m$）。

初始解按下列方式构造：

1. 辅助规划：取 $z_j=|c_j|$、$x_{n+i}=b_i$，以 $z_j$ 与 $x_{n+i}$ 为基变量，其余变量为 $0$。要求 $b_i\ge0$；若某个 $b_i<0$，先对相应松弛方程引入人工变量并用第一阶段法求可行基。此时每对互补变量不同时在基中。
2. 方向法：取可行点 $X^{(0)}$（可由第一阶段线性规划求得），再取容差 $\varepsilon_1,\varepsilon_2>0$。

## 3. 迭代规则与停止判据

本节把两类算法写成可执行的步骤：Wolfe 辅助线性规划沿单纯形法迭代并保持互补性；Zoutendijk 可行方向法把方向选择写成线性规划。

**Wolfe 辅助线性规划。** 每轮按如下规则进行：

1. 选择：按单纯形法的检验数（reduced cost）准则选入基变量，按最小比值规则选出基变量，并旋转。
2. 保持互补：每步只允许互补对 $(x_j,\nu_j)$、$(x_{n+i},\mu_i)$ 至多一个变量在基中；若换基会破坏这一点，按 Wolfe 规则调整入基变量。
3. 停止与读解：$\varphi$ 最优时停止。若 $\sum z_j=0$（即各 $z_j=0$），解满足全部 KKT 条件；若 $\sum z_j>0$，则无 KKT 点（$Q$ 半正定且可行时通常不会发生）。读解时 $x_j$ 为原问题解，$\mu_i,\nu_j$ 为乘子；凸问题中 $\mu_i$ 是右端 $b_i$ 的影子价格（shadow price），与[对偶理论与敏感性分析](lp-duality.md)的对偶变量一致。

**Zoutendijk 方向子问题。** 设 $X^{(k)}$ 为第 $k$ 轮可行点，方向 $D=(d_1,\dots,d_n)^{\mathrm T}$；对可行点 $X$ 记 $J(X)=\{i:g_i(X)=0\}$、$J_0(X)=\{j:x_j=0\}$。

!!! abstract "定义 3.1（可行方向与下降方向）"
    设 $X$ 可行。若存在 $\delta>0$ 使 $X+\lambda D$ 对一切 $\lambda\in[0,\delta]$ 可行，则称 $D$ 为 $X$ 处的可行方向（feasible direction）；若 $\nabla f(X)^{\mathrm T}D<0$，则称 $D$ 为下降方向（descent direction）；两者兼有称可行下降方向。

对线性约束，$D$ 可行当且仅当 $a_i^{\mathrm T}D\ge0$（$i\in J(X)$）、$d_j\ge0$（$j\in J_0(X)$）。

把“可行”与“下降”统一进一个线性规划，引入 $\eta$ 得方向子问题

$$
\begin{aligned}
\min\quad & \eta,\\
\text{s.t.}\quad & \nabla f(X^{(k)})^{\mathrm T}D\le\eta,\\
& -a_i^{\mathrm T}D\le\eta,\quad i\in J(X^{(k)}),\\
& -d_j\le\eta,\quad j\in J_0(X^{(k)}),\\
& -1\le d_j\le1,\quad j=1,\dots,n.
\end{aligned}
$$

末行保证子问题有界；$D=0$ 可行，故最优值 $\eta_k\le0$。记 $J=J(X^{(k)})$、$J_0=J_0(X^{(k)})$，每轮按如下步骤迭代：

1. 若 $J(X^{(k)})\cup J_0(X^{(k)})=\varnothing$ 且 $\|\nabla f(X^{(k)})\|^2\le\varepsilon_1$，停止；若 $J\cup J_0=\varnothing$ 而 $\|\nabla f(X^{(k)})\|^2>\varepsilon_1$，取 $D^{(k)}=-\nabla f(X^{(k)})$。
2. 否则解方向子问题；若 $|\eta_k|\le\varepsilon_2$，停止。
3. 求最大可行步长 $\bar\lambda_k$（由 $g_i(X^{(k)})+\lambda a_i^{\mathrm T}D^{(k)}\ge0$ 与 $x_j^{(k)}+\lambda d_j^{(k)}\ge0$ 直接得出；无上界时取 $+\infty$），令 $\lambda_k=\arg\min_{0\le\lambda\le\bar\lambda_k}f(X^{(k)}+\lambda D^{(k)})$。
4. 令 $X^{(k+1)}=X^{(k)}+\lambda_kD^{(k)}$、$k:=k+1$，返回第 1 步；停止时输出 $X^{(k)}$ 与 $f(X^{(k)})$。

## 4. 正确性与终止性

方向子问题给出的方向是否可行下降、何时已经到达 KKT 点，以及迭代点是否保持可行且严格改进目标，由下面的定理与命题回答。

!!! abstract "定理 4.1（方向子问题的判别）"
    设 $X^{(k)}$ 可行，$(D^{(k)},\eta_k)$ 是方向子问题的最优解。若 $\eta_k<0$，则 $D^{(k)}$ 是可行下降方向；若 $\eta_k=0$ 且 $J(X^{(k)})$ 中各约束梯度 $a_i$ 与 $J_0(X^{(k)})$ 中各 $e_j$ 线性无关，则 $X^{(k)}$ 是 KKT 点。

??? note "证明"
    **要证**：$\eta_k<0$ 时 $D^{(k)}$ 可行且下降；$\eta_k=0$ 且线性无关时 $X^{(k)}$ 满足 KKT 条件。
    **已知**：$X^{(k)}$ 可行；$D=0$ 可行，故 $\eta_k\le0$；记 $J=J(X^{(k)})$、$J_0=J_0(X^{(k)})$。
    **第一步（$\eta_k<0$）**：由约束得 $\nabla f(X^{(k)})^{\mathrm T}D^{(k)}\le\eta_k<0$，故 $D^{(k)}$ 下降；对 $i\in J$ 有 $-a_i^{\mathrm T}D^{(k)}\le\eta_k<0$，即 $a_i^{\mathrm T}D^{(k)}>0$；对 $j\in J_0$ 有 $d_j^{(k)}>0$。未起作用约束在 $X^{(k)}$ 处严格为正，故充分小的 $\lambda>0$ 下 $X^{(k)}+\lambda D^{(k)}$ 可行，$D^{(k)}$ 是可行下降方向。
    **第二步（$\eta_k=0$）**：若不存在 $\mu_i\ge0$（$i\in J$）、$\nu_j\ge0$（$j\in J_0$）使 $\nabla f(X^{(k)})=\sum_{i\in J}\mu_i a_i+\sum_{j\in J_0}\nu_je_j$，由 Gordan 择一定理（齐次 Farkas 引理）并结合线性无关条件，存在 $\tilde D$ 满足 $\nabla f(X^{(k)})^{\mathrm T}\tilde D<0$、$a_i^{\mathrm T}\tilde D>0$（$i\in J$）、$\tilde d_j>0$（$j\in J_0$）；缩放使 $-1\le\tilde d_j\le1$，令 $\tilde\eta=\max\{\nabla f(X^{(k)})^{\mathrm T}\tilde D,\ -a_i^{\mathrm T}\tilde D,\ -\tilde d_j\}<0$，则 $(\tilde D,\tilde\eta)$ 满足子问题，与 $\eta_k=0$ 矛盾。
    **第三步（补全乘子）**：令 $i\notin J$、$j\notin J_0$ 的乘子为零；因 $i\in J$ 时 $g_i(X^{(k)})=0$、$j\in J_0$ 时 $x_j^{(k)}=0$，互补条件成立，故 $X^{(k)}$ 是 KKT 点。
    **结论**：判别成立。$\square$

!!! abstract "命题 4.1（迭代的可行性与下降性）"
    设 $X^{(k)}$ 可行、$D^{(k)}$ 为可行下降方向，$\lambda_k$ 在 $[0,\bar\lambda_k]$ 上使 $f$ 取最小且 $\lambda_k>0$。则 $X^{(k+1)}$ 可行且 $f(X^{(k+1)})<f(X^{(k)})$。

??? note "证明"
    **要证**：新点可行且目标值严格下降。
    **已知**：$0<\lambda_k\le\bar\lambda_k$；约束关于 $\lambda$ 线性，故可行步长集为 $[0,\bar\lambda_k]$；$\nabla f(X^{(k)})^{\mathrm T}D^{(k)}<0$。
    **第一步（可行性）**：由 $\lambda_k\le\bar\lambda_k$ 及线性约束，$g_i(X^{(k)}+\lambda_kD^{(k)})\ge0$ 与 $x_j^{(k)}+\lambda_kd_j^{(k)}\ge0$ 成立，故 $X^{(k+1)}$ 可行。
    **第二步（下降）**：充分小的 $\lambda>0$ 下 $f(X^{(k)}+\lambda D^{(k)})=f(X^{(k)})+\lambda\nabla f(X^{(k)})^{\mathrm T}D^{(k)}+o(\lambda)<f(X^{(k)})$；$\lambda_k$ 使目标在 $[0,\bar\lambda_k]$ 上取最小，故 $f(X^{(k+1)})\le f(X^{(k)}+\lambda D^{(k)})<f(X^{(k)})$。
    **结论**：每步保持可行且严格下降。$\square$

由定理 4.1，当 $\eta_k=0$ 时（在线性无关条件下）迭代已到 KKT 点，故算法以 $|\eta_k|\le\varepsilon_2$ 作为近似停机判据。

## 5. 退化、适用条件与收敛边界

上述判据依赖 $Q$ 的定性、约束的线性无关性与线搜索的精确性；去掉这些前提时按下述方式处理。

- **$Q$ 不定**：辅助线性规划所得 KKT 点可能是鞍点或局部极大点，必须再检查二阶条件或比较目标值；只有 $Q$ 半正定时 KKT 条件才充分。
- **等式约束**：不要把等式拆成两条方向相反的不等式，否则起作用梯度线性相关，破坏定理 4.1 的条件；应保留等式乘子或先消去变量。
- **退化**：若 $z_j=0$ 仍留在基中或最小比值并列，按[单纯形表的计算与修正单纯形法](simplex-tableau.md)的 Bland 规则防止循环。
- **收敛**：可行方向法每步保持可行，但依赖方向子问题与线搜索；在约束规格下聚点为 KKT 点，非凸时可能只是局部极小点，边界附近可能出现锯齿，且不保证有限步终止。

## 例题

!!! example "例 2.1（辅助线性规划：凸二次规划）"
    求解 $\max F(X)=8x_1+10x_2-x_1^2-x_2^2$，约束 $3x_1+2x_2\le6$，$x_1,x_2\ge0$。

??? note "解答"
    化为 $\min f=x_1^2+x_2^2-8x_1-10x_2$，$g_1=6-3x_1-2x_2\ge0$，故 $c=(-8,-10)^{\mathrm T}$、$Q=2I$、$a_1=(-3,-2)^{\mathrm T}$、$b_1=6$。$Q$ 正定，是凸二次规划。因 $c_1,c_2<0$，人工变量在方程中取系数 $-1$；前两行乘 $-1$ 整理后辅助线性规划为

    $$
    \begin{aligned}
    \min\quad & \varphi=z_1+z_2,\\
    \text{s.t.}\quad & 2x_1+3\mu_1-\nu_1+z_1=8,\quad 2x_2+2\mu_1-\nu_2+z_2=10,\\
    & 3x_1+2x_2+x_3=6,\\
    & x_1,x_2,x_3,\nu_1,\nu_2,\mu_1,z_1,z_2\ge0,
    \end{aligned}
    $$

    并保持 $x_1\nu_1=x_2\nu_2=x_3\mu_1=0$。单纯形法解得 $x_1=4/13$、$x_2=33/13$、$x_3=0$、$\mu_1=32/13$、$\nu_1=\nu_2=z_1=z_2=0$。故 $x^*=(4/13,33/13)$，$F(X^*)=277/13\approx21.31$；由凸规划的 KKT 充分性，这是全局最优解。

!!! example "例 3.1（可行方向法：一步迭代）"
    用 Zoutendijk 方法求解 $\min f(X)=x_1^2+x_2^2$，约束 $x_1+x_2\ge2$、$x_1,x_2\ge0$，从 $X^{(0)}=(2,0)^{\mathrm T}$ 出发，完成一步迭代。

??? note "解答"
    在 $X^{(0)}$ 处 $J=\{1\}$、$J_0=\{2\}$，$\nabla f=(4,0)^{\mathrm T}$、$a_1=(1,1)^{\mathrm T}$。方向子问题为

    $$
    \min\ \eta\quad\text{s.t.}\quad 4d_1\le\eta,\quad -(d_1+d_2)\le\eta,\quad -d_2\le\eta,\quad -1\le d_1,d_2\le1.
    $$

    令 $\eta=-t$（$t>0$），约束给出 $d_1\le-t/4$、$d_2\ge t$、$d_1+d_2\ge t$；结合 $d_1\ge-1$、$d_2\le1$ 得 $t\le4/5$，在 $D^{(0)}=(-1/5,1)^{\mathrm T}$ 处取到，故 $\eta_0=-4/5$，$D^{(0)}$ 是可行下降方向。沿 $X^{(0)}+\lambda D^{(0)}=(2-\lambda/5,\lambda)^{\mathrm T}$ 有 $f(\lambda)=4-\frac45\lambda+\frac{26}{25}\lambda^2$，极小点 $\lambda_0=5/13$，故 $X^{(1)}=(25/13,5/13)^{\mathrm T}$、$f(X^{(1)})=50/13$。继续迭代以 $(1,1)^{\mathrm T}$ 为最优解，最优值 $2$。

## 习题

1. 求 $\min (x_1-1)^2+(x_2-1)^2$（$x_1+x_2\le1$，$x_1,x_2\ge0$）的 KKT 条件，并求最优解。
2. 对 $\min f=x_1^2-x_2^2+x_1x_2$（$x_1,x_2\ge0$，$x_1+x_2\le2$），判断它是否为凸规划，验证 $(0,0)$ 满足 KKT 条件但不是全局最优解，并求全局最优解。

??? note "习题答案"
    **1.** $Q=2I$ 正定，是凸规划。记 $g_1=1-x_1-x_2\ge0$，KKT 条件为 $2x_1-2+\mu_1-\nu_1=0$、$2x_2-2+\mu_1-\nu_2=0$ 及互补条件 $\mu_1(1-x_1-x_2)=0$、$\nu_1x_1=\nu_2x_2=0$。内点极小点必须为 $(1,1)$，不可行，故最小值在边界：在 $g_1=0$ 上 $f=(x_1-1)^2+x_1^2$，极小点为 $x_1=x_2=1/2$；在 $x_1=0$ 或 $x_2=0$ 上最小值为 $1$。故最优解为 $(1/2,1/2)$，最优值 $1/2$，此时 $\mu_1=1$、$\nu_1=\nu_2=0$。

    **2.** 二次项矩阵 $Q=\begin{pmatrix}2&1\\1&-2\end{pmatrix}$ 的特征值为 $\pm\sqrt5$，不定，故不是凸规划。在 $(0,0)$ 处 $\nabla f=(0,0)$，取乘子为零即满足 KKT 条件；但 $f(0,0)=0$，而 $(0,2)$ 处 $f=-4$，故 KKT 条件不充分。固定 $x_1$ 时 $f$ 关于 $x_2$ 为凹二次函数，最小值在边界：$x_2=0$ 上 $f=x_1^2\ge0$；$x_2=2-x_1$ 上 $f=-x_1^2+6x_1-4$ 也是凹函数，最小值在 $x_1=0$ 或 $x_1=2$ 处取得，分别为 $-4$ 与 $4$。故全局最优解为 $(0,2)$，最优值 $-4$。

## 相关页面

- [非线性规划](nonlinear-programming.md)：先修；KKT 条件、约束规格与凸规划的 KKT 充分性。
- [最优化](../opt/index.md)：对照；凸分析、对偶与内点法的连续优化体系。
- [运筹学](index.md)：本区目录与阅读顺序。