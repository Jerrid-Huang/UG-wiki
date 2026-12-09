# 最优性条件

判断一个点是不是最优解，若回到定义就要检查它邻域内所有点的目标值，这既不可行也算不出。本页把这件事化成可验证的方程与不等式：先说最小值何时一定存在，再给出无约束问题的一阶、二阶条件，最后把约束问题归结为 KKT 条件，并说明在凸问题里它恰好由必要条件变成充要条件。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md) 与 [凸函数](convex-functions.md)（凸性的一阶判据 $f(y)\ge f(x)+\nabla f(x)^\top(y-x)$ 在第 2、4 节反复使用），多元泰勒展开与半连续性，矩阵（半）正定性的记号见[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)。后续：[对偶理论](duality.md) 把这里的乘子解释成对偶变量，[梯度下降法](gradient-descent.md) 则以 $\nabla f(x^*)=0$ 作为迭代的收敛终点。

## 1. 解的存在性

考虑问题 $\min_{x\in X}f(x)$，$X\subseteq\mathbb R^n$ 为可行域。数学分析里的 Weierstrass 定理要求 $X$ 紧、$f$ 连续，而实际问题的可行域常常无界。下面的推广只要求 $f$ 适当（$f>-\infty$ 且 $\operatorname{dom}f\ne\varnothing$）且闭（$\operatorname{epi}f$ 为闭集，等价于 $f$ 下半连续），并不要求连续性。

!!! abstract "定理 1.1（推广的 Weierstrass 定理）"
    设 $f:X\to(-\infty,+\infty]$ 适当且闭，且下列条件之一成立：

    1. $\operatorname{dom}f=\{x\in X:f(x)<+\infty\}$ 有界；
    2. 存在常数 $\bar\gamma$ 使下水平集 $C_{\bar\gamma}=\{x\in X:f(x)\le\bar\gamma\}$ 非空且有界；
    3. $f$ 强制的，即 $\{x_k\}\subseteq X$ 且 $\|x_k\|\to+\infty$ 时必有 $f(x_k)\to+\infty$。

    则最小值点集 $\{x\in X:f(x)\le f(y),\ \forall y\in X\}$ 非空且紧。

??? note "证明"
    **要证**：以上任一条件下 $t=\inf_{x\in X}f(x)$ 有限，且最小值点集 $C_t$ 非空且紧。先把条件 1、3 归结为条件 2，再在条件 2 下证明结论。
    若条件 1 成立，由 $f$ 适当取 $x_0$ 使 $f(x_0)<+\infty$，则 $C_{f(x_0)}\subseteq\operatorname{dom}f$ 非空有界。若条件 2 不成立，即某个下水平集无界，取 $x_k\in C_{\bar\gamma}$ 使 $\|x_k\|\to+\infty$，强制性给 $f(x_k)\to+\infty$，与 $f(x_k)\le\bar\gamma$ 矛盾，故条件 3 也推条件 2。
    设条件 2 成立。若 $t=-\infty$，由下确界定义可取 $x_k\in C_{\bar\gamma}$ 使 $f(x_k)\to-\infty$；$C_{\bar\gamma}$ 有界故有子列 $x_k\to x^*$，而 $f$ 闭即 $\operatorname{epi}f$ 闭，极限点落在 $\operatorname{epi}f$ 内，得 $f(x^*)\le-\infty$，与 $f$ 适当矛盾，故 $t$ 有限。
    $f$ 闭又使 $C_{\bar\gamma}$ 闭，配合有界性得 $C_{\bar\gamma}$ 紧。因 $t\le\bar\gamma$，可取 $x_k\in C_{\bar\gamma}$ 使 $f(x_k)\to t$，紧性给子列 $x_k\to x^*\in C_{\bar\gamma}$，再由闭性 $f(x^*)\le\liminf_kf(x_k)=t$，于是 $f(x^*)=t$，$C_t\ne\varnothing$。最后 $C_t=C_{\bar\gamma}\cap\{f\le t\}$ 是紧集的闭子集，故非空且紧。$\square$

三个条件本质上都在保证最小值不会在无穷远处取到，定理也不要求 $f$ 连续，因此比数学分析的版本适用面更宽。$f(x)=x^2$ 在 $X=\mathbb R$ 上强制，全局极小点必存在；$f(x)=e^{-x}$ 在 $X=\mathbb R$ 上适当且闭，三个条件一个都不满足，而它的全局极小点确实不存在。

存在性之外还要问唯一性：解不唯一时不同算法收敛到不同的最优值点，收敛速度的比较就失去意义。

!!! abstract "定义 1.1（强拟凸函数）"
    设 $X$ 凸，$f:X\to(-\infty,+\infty]$。若对任意 $x\ne y$ 与 $\lambda\in(0,1)$ 有

    $$f(\lambda x+(1-\lambda)y)<\max\{f(x),f(y)\},$$

    则称 $f$ 为**强拟凸**的。强凸函数一定强拟凸；凸函数不一定，$f(x)=\max\{x,0\}$ 的极小点集是整条半轴 $(-\infty,0]$。

!!! abstract "定理 1.2（唯一性定理）"
    设 $X$ 非空、紧且凸，$f:X\to(-\infty,+\infty]$ 适当、闭且强拟凸，则存在唯一 $x^*$ 使 $f(x^*)<f(x)$ 对一切 $x\in X\setminus\{x^*\}$ 成立。

??? note "证明"
    **要证**：最小值点集恰有一个点。
    由定理 1.1（$X$ 紧即有界，取条件 2）至少存在一个极小点 $x^*$。若 $x^*,y^*$ 都是极小点且 $x^*\ne y^*$，由 $X$ 凸知 $\lambda x^*+(1-\lambda)y^*\in X$，强拟凸性给 $f(\lambda x^*+(1-\lambda)y^*)<\max\{f(x^*),f(y^*)\}=f(x^*)$，与 $x^*$ 的极小性矛盾。$\square$

## 2. 无约束问题的一阶条件

无约束问题 $\min_{x\in\mathbb R^n}f(x)$，$f$ 连续可微。一阶条件只用梯度，核心概念是“往哪个方向走能让函数变小”。

!!! abstract "定义 2.1（下降方向）"
    对可微函数 $f$ 与点 $x$，若向量 $d$ 满足 $\nabla f(x)^\top d<0$，则称 $d$ 是 $f$ 在 $x$ 处的**下降方向**。由可微性 $f(x+td)=f(x)+t\nabla f(x)^\top d+o(t)$，故存在 $T>0$ 使一切 $t\in(0,T]$ 都有 $f(x+td)<f(x)$；因此局部极小点处不可能有下降方向。

!!! abstract "定理 2.1（一阶必要条件）"
    设 $f$ 在 $\mathbb R^n$ 上可微。若 $x^*$ 是 $f$ 的局部极小点，则 $\nabla f(x^*)=0$。

??? note "证明"
    **要证**：局部极小点处的梯度必为零向量。
    任取 $v\in\mathbb R^n$。$|t|$ 充分小时 $x^*+tv$ 落在极小邻域内，故 $f(x^*+tv)-f(x^*)\ge0$，除以 $t$ 后取单侧极限得 $v^\top\nabla f(x^*)\ge0\ (t\to0^+)$ 与 $v^\top\nabla f(x^*)\le0\ (t\to0^-)$，即 $v^\top\nabla f(x^*)=0$。由 $v$ 的任意性（逐坐标取 $v$）得 $\nabla f(x^*)=0$。$\square$

一阶条件反过来不成立：$f(x)=x^3$ 在 $0$ 处梯度为零，而 $0$ 既非局部极小点也非局部极大点。但目标函数凸时零梯度就够了。

!!! abstract "定理 2.2（凸问题的一阶充要条件）"
    设 $f$ 可微且凸，则 $x^*$ 是 $f$ 的全局极小点当且仅当 $\nabla f(x^*)=0$。

??? note "证明"
    **要证**：可微凸函数的全局极小点与一阶稳定点（零梯度点）是同一批点。
    必要性由定理 2.1（全局极小当然是局部极小）。反之设 $\nabla f(x^*)=0$，用凸函数的一阶判据，对任意 $y$ 有 $f(y)\ge f(x^*)+\nabla f(x^*)^\top(y-x^*)=f(x^*)$，故 $x^*$ 是全局极小点。$\square$

## 3. 无约束问题的二阶条件

一阶条件满足时仍有极小、极大、鞍点三种可能，区分它们要看曲率，即海瑟矩阵 $\nabla^2f(x)$。以下设 $f$ 二阶连续可微，于是在 $\nabla f(x^*)=0$ 处

$$f(x^*+d)=f(x^*)+\tfrac12d^\top\nabla^2f(x^*)d+o(\|d\|^2).$$

!!! abstract "定理 3.1（二阶最优性条件）"
    设 $f$ 二阶连续可微。则

    1. （必要）若 $x^*$ 是局部极小点，则 $\nabla f(x^*)=0$ 且 $\nabla^2f(x^*)\succeq0$；
    2. （充分）若 $\nabla f(x^*)=0$ 且 $\nabla^2f(x^*)\succ0$，则 $x^*$ 是严格局部极小点。

??? note "证明"
    **要证**：局部极小点处的海瑟矩阵半正定；零梯度加上正定海瑟矩阵则给出严格局部极小点。
    必要性：零梯度由定理 2.1 得到。反设 $\nabla^2f(x^*)$ 有负特征值 $\lambda_-<0$，对应单位特征向量 $u$（海瑟矩阵对称，特征值均为实）。沿 $d=tu$ 用二阶展开并除以 $t^2$，得 $\lambda_-+o(1)<0$，即 $f(x^*+d)<f(x^*)$，与极小性矛盾，故无负特征值。
    充分性：记 $\lambda_{\min}>0$ 为最小特征值，则对一切充分小的 $d\ne0$ 有 $\dfrac{f(x^*+d)-f(x^*)}{\|d\|^2}\ge\tfrac12\lambda_{\min}+o(1)>0$，即 $f(x^*+d)>f(x^*)$。$\square$

满足一阶条件的点称为**一阶稳定点**；若海瑟矩阵在稳定点处既有正特征值又有负特征值，则该点是**鞍点**：取对应的单位特征向量 $d_1,d_2$，充分小的 $t>0$ 使 $f(\bar x+td_1)>f(\bar x)>f(\bar x+td_2)$。二阶必要条件并不充分，反例见例题 1。凸问题则不需要二阶条件：由定理 2.2，零梯度已经是全局最优的充要条件；二阶条件真正发挥作用的地方是非凸问题，以及下节约束问题中沿临界锥的判定。

## 4. 约束问题的 KKT 条件

一般约束问题写作 $\min_{x\in\mathbb R^n}f(x)$，约束为 $c_i(x)\le0\ (i\in I)$ 与 $c_i(x)=0\ (i\in E)$，可行域记为 $X$。和无约束情形一样，先看一阶条件，只是这次“可行方向”不由我们任意挑选。

!!! abstract "定义 4.1（拉格朗日函数、积极集与两个方向锥）"
    定义积极集 $A(x)=E\cup\{i\in I:c_i(x)=0\}$ 与拉格朗日函数

    $$L(x,\lambda)=f(x)+\sum_{i\in I\cup E}\lambda_ic_i(x).$$

    称 $T_X(x)=\{d:\exists\,z_k\in X,\ t_k\downarrow0,\ (z_k-x)/t_k\to d\}$ 为 $X$ 在 $x$ 处的**切锥**，称

    $$F(x)=\{d:d^\top\nabla c_i(x)=0\ (i\in E),\ d^\top\nabla c_i(x)\le0\ (i\in A(x)\cap I)\}$$

    为**线性化可行锥**。切锥只由可行域本身决定但难以计算，$F(x)$ 由约束的代数写法决定、便于计算，两者的差距正是下面要处理的全部问题。

!!! abstract "命题 4.1（切锥含于线性化可行锥）"
    设 $c_i\ (i\in I\cup E)$ 一阶连续可微，则对任意可行点 $x$ 有 $T_X(x)\subseteq F(x)$。

??? note "证明"
    **要证**：任一方向的切向量都满足线性化约束。
    设 $d\in T_X(x)$，即存在 $z_k\in X$、$t_k\downarrow0$ 使 $z_k=x+t_kd+e_k$，其中 $\|e_k\|=o(t_k)$。对 $i\in E$，由 $c_i(z_k)=0$ 与泰勒展开得 $0=\frac1{t_k}c_i(z_k)=\nabla c_i(x)^\top d+\nabla c_i(x)^\top\frac{e_k}{t_k}+o(1)$，令 $k\to\infty$ 得 $\nabla c_i(x)^\top d=0$。对 $i\in A(x)\cap I$ 同理，由 $c_i(z_k)\le0$ 得 $\nabla c_i(x)^\top d\le0$。$\square$

!!! abstract "定义 4.2（线性无关约束品性）"
    给定可行点 $x$ 及其积极集 $A(x)$。若梯度向量组 $\{\nabla c_i(x):i\in A(x)\}$ 线性无关，则称**线性无关约束品性**（LICQ）在 $x$ 处成立。

!!! abstract "定理 4.1（约束品性沟通两个锥）"
    若 LICQ 在可行点 $x$ 处成立，则 $T_X(x)=F(x)$。

证明的机制是隐函数定理：把积极集对应的 $m$ 个约束排成矩阵 $A$，取零空间基 $Z$，则 $\begin{pmatrix}A\\ Z^\top\end{pmatrix}$ 非奇异；对给定 $d\in F(x)$ 解 $R(z,t)=0$ 得可行点列 $z_k$，且 $(z_k-x)/t_k\to d$，故 $F(x)\subseteq T_X(x)$，与命题 4.1 合起来即得相等。于是 LICQ 成立时最优点处的几何条件可以只用 $F(x)$ 表述。

LICQ 有两个常用的替代：**Mangasarian–Fromovitz 约束品性**（MFCQ）只要求存在 $w$ 使 $\nabla c_i(x)^\top w<0\ (i\in A(x)\cap I)$、$\nabla c_i(x)^\top w=0\ (i\in E)$，且等式约束的梯度组线性无关，它由 LICQ 推出而反之不然，同样蕴含 $T_X(x)=F(x)$；**线性约束品性**则指全部 $c_i$ 都是线性函数，此时对一切可行点都有 $T_X(x)=F(x)$，于是线性规划、二次规划不必再检查梯度是否线性无关。

!!! abstract "命题 4.2（Farkas 引理）"
    给定 $a_1,\dots,a_p,b_1,\dots,b_q,c\in\mathbb R^n$。不等式组 $d^\top a_i=0\ (i\le p)$、$d^\top b_i\ge0\ (i\le q)$、$d^\top c<0$ 无解，当且仅当存在 $\lambda_i\in\mathbb R$ 与 $\mu_i\ge0$ 使 $c=\sum_{i\le p}\lambda_ia_i+\sum_{i\le q}\mu_ib_i$。右端张成的闭凸锥与点 $c$ 可用严格分离超平面定理分开，这正是[对偶理论](duality.md)里的分离论证。

有了 Farkas 引理，把 $x^*$ 局部极小给出的几何条件 $F(x^*)\cap\{d:\nabla f(x^*)^\top d<0\}=\varnothing$ 翻译成乘子，就得到 KKT 条件。

!!! abstract "定理 4.2（KKT 必要条件）"
    设 $x^*$ 是一般约束问题的局部极小点，各函数在 $x^*$ 处连续可微，且 $T_X(x^*)=F(x^*)$（例如 LICQ 成立）。则存在乘子 $\lambda^*$ 使五组条件同时成立：稳定性 $\nabla f(x^*)+\sum_{i\in I\cup E}\lambda_i^*\nabla c_i(x^*)=0$；原始可行性 $c_i(x^*)=0\ (i\in E)$ 与 $c_i(x^*)\le0\ (i\in I)$；对偶可行性 $\lambda_i^*\ge0\ (i\in I)$；互补松弛 $\lambda_i^*c_i(x^*)=0\ (i\in I)$。

??? note "证明"
    **要证**：存在满足稳定性、原始可行、对偶可行与互补松弛的 $\lambda^*$。
    若 $d\in T_X(x^*)$ 而 $\nabla f(x^*)^\top d<0$，沿方向 $d$ 的可行点列使 $f$ 严格下降，与局部极小性矛盾，故 $F(x^*)\cap\{d:\nabla f(x^*)^\top d<0\}=\varnothing$。

    在命题 4.2 中取 $a_i=\nabla c_i(x^*)\ (i\in E)$、$b_i=\nabla c_i(x^*)\ (i\in A(x^*)\cap I)$、$c=-\nabla f(x^*)$，该不等式组无解，于是存在 $\lambda_i^*\in\mathbb R\ (i\in E)$ 与 $\lambda_i^*\ge0\ (i\in A(x^*)\cap I)$ 使 $-\nabla f(x^*)=\sum_{i\in E}\lambda_i^*\nabla c_i(x^*)~+\sum_{i\in A(x^*)\cap I}\lambda_i^*\nabla c_i(x^*)$。再令 $\lambda_i^*=0\ (i\in I\setminus A(x^*))$，即得稳定性条件。$x^*$ 可行给原始可行性；不等式乘子非负给对偶可行性；$\lambda_i^*>0$ 时必有 $i\in A(x^*)\cap I$，即 $c_i(x^*)=0$，故 $\lambda_i^*c_i(x^*)=0$。$\square$

满足 KKT 条件的 $(x^*,\lambda^*)$ 称为 **KKT 对**，$x^*$ 称为 KKT 点。若对每个 $i\in I$，$\lambda_i^*>0$ 与 $c_i(x^*)=0$ 恰有一个成立，则称**严格互补松弛**成立。KKT 只是必要条件，KKT 点不一定是局部极小点；而且没有约束品性时最优点本身也可能不是 KKT 点（例题 3）。但凸问题里 KKT 条件反过来是充分的。

!!! abstract "定理 4.3（凸问题中 KKT 条件的充分性）"
    设 $f$ 与 $c_i\ (i\in I)$ 凸、$c_i\ (i\in E)$ 仿射，且 $\bar x$ 可行、$\bar\lambda$ 使 $(\bar x,\bar\lambda)$ 满足 KKT 条件，则 $\bar x$ 是该问题的全局最优解。

??? note "证明"
    **要证**：任何可行点 $y$ 的目标值都不低于 $f(\bar x)$。
    固定 $\lambda=\bar\lambda$。由 $\bar\lambda_i\ge0$、$c_i\ (i\in I)$ 凸与等式约束仿射知 $L(x,\bar\lambda)$ 关于 $x$ 凸，而稳定性条件正是 $\nabla_xL(\bar x,\bar\lambda)=0$，由定理 2.2，$\bar x$ 是 $L(\cdot,\bar\lambda)$ 在 $D$ 上的全局极小点。对任意可行 $y$，有 $c_i(y)\le0$、$\bar\lambda_i\ge0\ (i\in I)$ 与 $a_i^\top y=b_i\ (i\in E)$，故 $f(y)\ge f(y)+\sum_{i\in I}\bar\lambda_ic_i(y)=L(y,\bar\lambda)\ge L(\bar x,\bar\lambda)=f(\bar x)$，最后一步用了互补松弛。$\square$

## 5. 带约束凸问题的最优性

本节的问题取 $\min_{x\in D}f(x)$，约束为 $c_i(x)\le0\ (i=1,\dots,m)$ 与 $Ax=b$，其中 $f$ 凸、$c_i$ 凸且 $\operatorname{dom}c_i=\mathbb R^n$、$A\in\mathbb R^{p\times n}$，$D=\operatorname{dom}f$ 是自变量的自然定义域。典型例子包括稀疏优化的 $\min\|x\|_1$ s.t. $Ax=b$、低秩矩阵恢复的 $\min\|X\|_*$ s.t. $X_{ij}=M_{ij}\ ((i,j)\in\Omega)$ 以及矩阵分离的 $\min\|X\|_*+\mu\|S\|_1$ s.t. $X+S=M$。可行域是凸集，所以等式约束只能是线性的。第 4 节的 KKT 条件在凸问题里是否也充分、乃至必要？答案在于一个可以验证的约束品性。

!!! abstract "定义 5.1（相对内点）"
    集合 $D$ 的仿射包为 $\operatorname{affine}D=\{\sum_{i\le k}\theta_ix_i:x_i\in D,\ \sum_i\theta_i=1\}$，相对内点集为 $\operatorname{relint}D=\{x\in D:\exists\,r>0,\ B(x,r)\cap\operatorname{affine}D\subseteq D\}$。$D$ 维数偏低时它没有内点，但在自己的仿射包里可以有相对内点。

!!! abstract "定义 5.2（Slater 条件）"
    若存在 $\bar x\in\operatorname{relint}D$ 使 $c_i(\bar x)<0\ (i=1,\dots,m)$ 且 $A\bar x=b$，则称该凸问题满足 **Slater 条件**。若前 $k$ 个不等式约束是仿射的，条件可放宽为对这些约束只要求 $c_i(\bar x)\le0$。

!!! abstract "定理 5.1（Slater 条件下的强对偶）"
    设凸问题满足 Slater 条件，则强对偶成立：$p^*=q^*$；且当 $q^*>-\infty$ 时对偶最优值可以取到，即存在对偶可行 $(\lambda^*,\nu^*)$ 使 $g(\lambda^*,\nu^*)=q^*=p^*$。

??? note "证明"
    **要证**：$p^*=q^*$ 且对偶最优值可达。不妨设 $D$ 的内部非空（于是 $\operatorname{relint}D=\operatorname{int}D$）、$A$ 行满秩且 $p^*$ 有限，否则先删去多余的线性等式约束。
    令 $\mathcal A=\{(u,v,t):\exists x\in D,\ c_i(x)\le u_i,\ Ax-b=v,\ f(x)\le t\}$、$\mathcal B=\{(0,0,s):s<p^*\}$，两者都是凸集且不相交（否则存在可行点使 $f(x)<p^*$）。由超平面分离定理，存在 $(\lambda,\nu,\mu)\ne0$ 与 $\alpha$ 使 $\lambda^\top u+\nu^\top v+\mu t\ge\alpha$ 在 $\mathcal A$ 上成立、$\le\alpha$ 在 $\mathcal B$ 上成立。$\mathcal B$ 是无界射线，故 $\lambda\ge0$、$\mu\ge0$ 且 $\mu p^*\le\alpha$。
    取 $(u,v,t)=(c(x),Ax-b,f(x))\in\mathcal A$，得 $\sum_i\lambda_ic_i(x)+\nu^\top(Ax-b)+\mu f(x)\ge\mu p^*$ 对一切 $x\in D$ 成立。若 $\mu>0$，除以 $\mu$ 得 $L(x,\lambda/\mu,\nu/\mu)\ge p^*$，即 $g(\lambda/\mu,\nu/\mu)\ge p^*$，配合弱对偶 $g\le p^*$ 得等号成立。若 $\mu=0$，在 Slater 点 $\bar x$ 处得 $\lambda=0$，进而 $\nu^\top(Ax-b)\ge0$ 对一切 $x\in D$；但 $\bar x$ 是 $D$ 的内点，取充分小的 $e$ 使 $\nu^\top Ae<0$，则 $\bar x+e\in D$ 违反该不等式，矛盾。故 $\mu>0$，强对偶成立。$\square$

!!! abstract "定理 5.2（凸问题的一阶充要条件与零对偶间隙）"
    设凸问题满足 Slater 条件且 $p^*$ 有限，则 $x^*$ 是全局最优解当且仅当存在 $\lambda^*,\nu^*$ 使 $(x^*,\lambda^*,\nu^*)$ 满足 KKT 条件；并且此时 $p^*=q^*=g(\lambda^*,\nu^*)$，即对偶间隙为 $0$。

??? note "证明"
    **要证**：最优性与 KKT 条件互为充要，且取等时对偶间隙为零。
    充分性即定理 4.3（凸问题中 KKT 条件给出全局最优）。反之设 $x^*$ 最优，由定理 5.1 存在对偶最优 $(\lambda^*,\nu^*)$，即 $g(\lambda^*,\nu^*)=\inf_{x\in D}L(x,\lambda^*,\nu^*)=p^*=f(x^*)$。对可行点 $x^*$ 有 $f(x^*)\ge L(x^*,\lambda^*,\nu^*)\ge\inf_{x\in D}L=f(x^*)$，两处都取等，故 $x^*$ 是 $L(\cdot,\lambda^*,\nu^*)$ 的极小点、且 $\sum_{i\in I}\lambda_i^*c_i(x^*)=0$；后者逐项非正求和为零，给互补松弛 $\lambda_i^*c_i(x^*)=0$。$L$ 关于 $x$ 可微，由定理 2.1 得 $\nabla_xL(x^*,\lambda^*,\nu^*)=0$，即稳定性条件，其余四组条件由可行性与乘子非负性直接成立。$\square$

## 例题

**例 1（二阶必要条件不充分）** $f(x_1,x_2)=x_1^3+x_2^2$。在 $x=0$ 处 $\nabla f=(3x_1^2,2x_2)^\top=0$，$\nabla^2f=\operatorname{diag}(6x_1,2)$ 在 $0$ 处为 $\operatorname{diag}(0,2)\succeq0$，定理 3.1 的必要条件全部成立。但 $f(-\epsilon,0)=-\epsilon^3<0=f(0)$，故 $0$ 不是局部极小点：半正定是不够的，正定才能给出充分性。

**例 2（KKT 求解与临界锥上的二阶判定）** 求 $\min\ x_1^2+x_2^2$，约束为 $c(x)=x_1^2/4+x_2^2-1=0$。此时 $\nabla c(x)=(x_1/2,2x_2)\ne0$ 在可行域上成立，LICQ 成立故 $T_X(x)=F(x)$；又无不等式约束，临界锥就是 $F(x)$。由稳定性 $2x_1+\lambda x_1/2=0$、$2x_2+2\lambda x_2=0$ 与可行性，得四个 KKT 对：$x_1\ne0$ 时 $\lambda=-4$、$x=(\pm2,0)$；$x_2\ne0$ 时 $\lambda=-1$、$x=(0,\pm1)$。

海瑟矩阵 $\nabla^2_{xx}L=\operatorname{diag}(2+\lambda/2,\,2+2\lambda)$。在 $(2,0,-4)$ 处它为 $\operatorname{diag}(0,-6)$，而 $F=\{d:d_1=0\}$，取 $d=(0,1)$ 得 $d^\top\nabla^2_{xx}Ld=-6<0$，故不是局部极小点；在 $(0,1,-1)$ 处它为 $\operatorname{diag}(3/2,0)$，而 $F=\{d:d_2=0\}$，对一切 $d=(d_1,0)\ne0$ 有 $d^\top\nabla^2_{xx}Ld=\frac32d_1^2>0$，故是严格局部极小点。这与 $f(0,\pm1)=1<4=f(\pm2,0)$ 一致。

**例 3（约束规范失效时最优点不是 KKT 点）** 求 $\min\ x$，约束为 $(3-x)^3\le0$。可行域是 $[3,+\infty)$，$x^*=3$ 是全局最优解。但 $c'(x)=-3(3-x)^2$，在 $c'(3)=0$，于是 $F(3)=\{d:0\cdot d\le0\}=\mathbb R$ 而 $T_X(3)=\{d:d\ge0\}$，两锥不相等，定理 4.2 的前提失效。稳定性条件要求 $1+\lambda\cdot0=0$，即 $1=0$，无解，故最优点处 KKT 条件不成立。若把同一可行域写成 $3-x\le0$，则 $c'(3)=-1$，取 $\lambda=1$ 即满足 KKT 条件。可见 KKT 条件是否成立取决于约束的代数写法，这正是约束品性要管的事。

## 习题

1. 举出适当且闭、但全局极小点不存在的 $f:\mathbb R\to(-\infty,+\infty]$，并说明定理 1.1 的三个条件为何都不满足。
2. 设 $f$ 在凸集 $X$ 上强凸、$X$ 闭，证明 $f$ 在 $X$ 上至多有一个极小点，并说明定理 1.2 中的强拟凸性不能换成凸性。
3. 求 $\min\ x_1+x_2$，约束为 $x_1^2+x_2^2\le2$ 的全部 KKT 对，并用定理 4.3 判定最优性。
4. 举一个 LICQ 失效、但 KKT 条件在最优点处仍成立的例子。

??? note "习题答案"
    **1.** $f(x)=e^{-x}$ 适当且闭，$\inf f=0$ 取不到，故极小点不存在。$\operatorname{dom}f=\mathbb R$ 无界，条件 1 不成立；下水平集 $C_{\bar\gamma}=[\ln(1/\bar\gamma),+\infty)$ 无界，条件 2 不成立；取 $x_k\to+\infty$ 时 $\|x_k\|\to+\infty$ 而 $f(x_k)\to0$，故 $f$ 不强制，条件 3 不成立。
    **2.** 若 $x\ne y$ 都是极小点，取 $\lambda=1/2$，强凸性给 $f((x+y)/2)<\frac12f(x)+\frac12f(y)=\min f$，矛盾。仅设凸时取 $X=[-1,0]$ 与 $f(x)=\max\{x,0\}$，整段 $[-1,0]$ 都是极小点，故强拟凸不可弱化为凸。
    **3.** $L=x_1+x_2+\lambda(x_1^2+x_2^2-2)$，稳定性给 $1+2\lambda x_1=1+2\lambda x_2=0$，故 $x_1=x_2=-1/(2\lambda)$；对偶可行性 $\lambda\ge0$ 要求 $x_1=x_2<0$，再由互补松弛取等号得 $x_1^2+x_2^2=2$，即 $\lambda=1/2$、$x=(-1,-1)$。唯一 KKT 对为 $((-1,-1),1/2)$，由定理 4.3 它是全局最优解，最优值 $-2$。
    **4.** 取 $\min\ x^2$，约束为 $x^3\le0$。可行域 $(-\infty,0]$，最优点 $x^*=0$。但 $c'(0)=0$，积极集的梯度线性相关，LICQ 失效（此时 $F(0)=\mathbb R\ne T_X(0)$）。而在 $x^*$ 处 $\nabla f(0)=0$，取 $\lambda^*=0$ 即可验证五组 KKT 条件全部成立。$\square$

## 相关页面

- [凸集](convex-sets.md)：可行域的凸性、分离超平面定理，约束品性与对偶论证的几何来源。
- [凸函数](convex-functions.md)：一阶、二阶判别与强凸性，定理 2.2、定理 4.3 的出发点。
- [对偶理论](duality.md)：拉格朗日对偶函数、弱对偶与 Slater 条件，本页乘子的对偶解释。
- [梯度下降法](gradient-descent.md)：以 $\nabla f(x^*)=0$ 为收敛终点，用一阶条件证明收敛率。
- [牛顿法](newton.md)：用海瑟矩阵的正定性实现定理 3.1 的充分条件。
- [对偶算法](dual-algorithms.md)：利用 KKT 结构设计对偶迭代格式。

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 4 讲「最优性理论」，PDF p.2–19 与 p.43–82。对偶理论部分（p.20–42）见[对偶理论](duality.md)，总结部分（p.83–85）不再单独成节。
