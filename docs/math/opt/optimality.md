# 最优性条件

判断一个点是不是最优解，按定义要比较邻域内所有点的目标值，既不可行也算不出。本页把这件事化成可验证的方程与不等式：先说明最小值何时存在与唯一，再推出无约束问题的一阶、二阶条件，最后把约束问题归结为 Karush–Kuhn–Tucker（KKT）条件，并说明在凸性与 Slater 条件下它成为充要条件。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md) 与[凸函数](convex-functions.md)（凸性的一阶判据 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^\top(\boldsymbol{y}-\boldsymbol{x})$）；多元泰勒展开与矩阵（半）正定性见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。
    后续：[对偶理论](duality.md) 把乘子解释成对偶变量，[梯度下降法](gradient-descent.md) 以 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 作为迭代的收敛终点。

## 1. 极小点的存在与唯一性

考虑 $\min_{\boldsymbol{x}\in X}f(\boldsymbol{x})$，其中 $X\subseteq\mathbb{R}^n$ 为可行域、$\|\cdot\|_2$ 为欧氏范数，并把 $f$ 在 $X$ 外取 $+\infty$。Weierstrass 定理要求 $X$ 紧、$f$ 连续，而实际可行域常无界；下面的推广只要求 $f$ **恰当**（proper，$f>-\infty$ 且 $\operatorname{dom}f\ne\varnothing$）且**闭**（closed，上方图 $\operatorname{epi}f=\{(\boldsymbol{x},t):f(\boldsymbol{x})\le t\}$ 为闭集，等价于下半连续）。

!!! abstract "定理 1.1（推广的 Weierstrass 定理）"
    设 $f$ 恰当且闭，且下列条件之一成立：

    1. 有效定义域 $\operatorname{dom}f$ 有界；
    2. 存在常数 $\bar\gamma$ 使下水平集 $C_{\bar\gamma}=\{\boldsymbol{x}\in X:f(\boldsymbol{x})\le\bar\gamma\}$ 非空且有界；
    3. $f$ 强制（coercive）：$\{\boldsymbol{x}_k\}\subseteq X$ 且 $\|\boldsymbol{x}_k\|_2\to+\infty$ 时必有 $f(\boldsymbol{x}_k)\to+\infty$。

    则最小值点集 $\{\boldsymbol{x}\in X:f(\boldsymbol{x})\le f(\boldsymbol{y}),\ \forall\boldsymbol{y}\in X\}$ 非空且紧。

??? note "证明"
    **要证**：三个条件任一成立时 $t=\inf_{\boldsymbol{x}\in X}f(\boldsymbol{x})$ 有限，且最小值点集 $C_t=\{\boldsymbol{x}\in X:f(\boldsymbol{x})\le t\}$ 非空且紧。

    **已知**：$f$ 恰当且闭，故每个下水平集闭，且 $\boldsymbol{x}_k\to\boldsymbol{x}^*$ 时 $f(\boldsymbol{x}^*)\le\liminf_k f(\boldsymbol{x}_k)$；条件 1、2、3 之一成立。

    **第一步（把条件 1、3 归到条件 2）**：由恰当性取 $\boldsymbol{x}_0$ 使 $f(\boldsymbol{x}_0)<+\infty$。若条件 1 成立，则 $C_{f(\boldsymbol{x}_0)}\subseteq\operatorname{dom}f$ 非空有界。若条件 3 成立而条件 2 不成立，则 $C_{f(\boldsymbol{x}_0)}$ 无界，可在其中取 $\|\boldsymbol{x}_k\|_2\to+\infty$；一方面 $f(\boldsymbol{x}_k)\to+\infty$，另一方面 $f(\boldsymbol{x}_k)\le f(\boldsymbol{x}_0)$，矛盾。故只需在条件 2 下证明。

    **第二步（$t$ 有限且最小值点集非空）**：$C_{\bar\gamma}$ 闭且有界，故紧。若 $t=-\infty$，取 $\boldsymbol{x}_k$ 使 $f(\boldsymbol{x}_k)\le-k$；充分大的 $k$ 有 $\boldsymbol{x}_k\in C_{\bar\gamma}$，紧性抽出收敛子列，闭性给 $f(\boldsymbol{x}^*)=-\infty$，与 $f$ 恰当矛盾。故 $t>-\infty$；又 $C_{\bar\gamma}\ne\varnothing$ 给 $t\le\bar\gamma$。若 $t=\bar\gamma$，任取 $C_{\bar\gamma}$ 中的点即有 $f=t$；若 $t<\bar\gamma$，对任一 $\varepsilon\in(0,\bar\gamma-t]$，下确界定义给 $\boldsymbol{x}\in C_{\bar\gamma}$ 使 $f(\boldsymbol{x})<t+\varepsilon$。故总可取 $\boldsymbol{x}_k\in C_{\bar\gamma}$ 使 $f(\boldsymbol{x}_k)\to t$，紧性给收敛子列 $\boldsymbol{x}_{k_j}\to\boldsymbol{x}^*\in C_{\bar\gamma}$，闭性给 $f(\boldsymbol{x}^*)\le t$，又 $t$ 是下确界故 $f(\boldsymbol{x}^*)=t$。

    **第三步（$C_t$ 紧）**：$t\le\bar\gamma$ 故 $C_t\subseteq C_{\bar\gamma}$；$C_t$ 是闭集，因而是紧集 $C_{\bar\gamma}$ 的闭子集，紧。

    **结论**：$t$ 有限，$C_t$ 非空且紧。$\square$

三个条件都在排除最小值在无穷远处取到的情形；定理不要求 $f$ 连续，因此比数学分析的版本适用面更宽。$f(\boldsymbol{x})=\|\boldsymbol{x}\|_2^2$ 在 $X=\mathbb{R}^n$ 上强制，极小点存在；$f(x)=e^{-x}$ 在 $X=\mathbb{R}$ 上恰当且闭，三个条件都不满足，全局极小点确实不存在。

存在性之外还要问唯一性：解不唯一时不同算法会收敛到不同的最优点，收敛速度的比较就失去意义。

!!! abstract "定义 1.1（强拟凸函数）"
    设 $X$ 凸，$f:X\to(-\infty,+\infty]$。若对任意 $\boldsymbol{x}\ne\boldsymbol{y}$ 与 $\theta\in(0,1)$ 有 $f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})<\max\{f(\boldsymbol{x}),f(\boldsymbol{y})\}$，则称 $f$ 为**强拟凸**（strongly quasiconvex）的。强凸函数一定强拟凸；凸函数不一定强拟凸，$f(x)=\max\{x,0\}$ 的极小点集是 $(-\infty,0]$。

!!! abstract "定理 1.2（最小值点唯一性）"
    设 $X$ 非空、紧且凸，$f:X\to(-\infty,+\infty]$ 恰当、闭且强拟凸，则存在唯一 $\boldsymbol{x}^*$ 使 $f(\boldsymbol{x}^*)<f(\boldsymbol{x})$ 对一切 $\boldsymbol{x}\in X\setminus\{\boldsymbol{x}^*\}$ 成立。

??? note "证明"
    **要证**：最小值点集恰含一个点。

    **已知**：$X$ 非空、紧且凸；$f$ 恰当、闭且强拟凸；定理 1.1。

    **第一步（存在性）**：取 $\boldsymbol{x}_0\in X$，则 $C_{f(\boldsymbol{x}_0)}\subseteq X$ 非空有界，定理 1.1 的条件 2 成立，故最小值点集非空，取其一记为 $\boldsymbol{x}^*$。

    **第二步（唯一性）**：若 $\boldsymbol{x}^*\ne\boldsymbol{y}^*$ 都是最小值点，由 $X$ 凸，$\boldsymbol{z}=\tfrac12\boldsymbol{x}^*+\tfrac12\boldsymbol{y}^*\in X$；强拟凸性给 $f(\boldsymbol{z})<\max\{f(\boldsymbol{x}^*),f(\boldsymbol{y}^*)\}=f(\boldsymbol{x}^*)$，与 $\boldsymbol{x}^*$ 最小矛盾。

    **结论**：最小值点唯一，且对 $\boldsymbol{x}\ne\boldsymbol{x}^*$ 有 $f(\boldsymbol{x})>f(\boldsymbol{x}^*)$。$\square$

强拟凸性用于保证最小值点唯一；下面转向可微函数的一阶判据。

## 2. 无约束问题的一阶条件

无约束问题 $\min_{\boldsymbol{x}\in\mathbb{R}^n}f(\boldsymbol{x})$，设 $f$ 连续可微。一阶条件只用梯度，核心是「往哪个方向走能让函数变小」。

!!! abstract "定义 2.1（下降方向）"
    对可微函数 $f$ 与点 $\boldsymbol{x}$，若向量 $\boldsymbol{d}$ 满足 $\nabla f(\boldsymbol{x})^\top\boldsymbol{d}<0$，则称 $\boldsymbol{d}$ 是 $f$ 在 $\boldsymbol{x}$ 处的**下降方向**（descent direction）。由可微性 $f(\boldsymbol{x}+t\boldsymbol{d})=f(\boldsymbol{x})+t\nabla f(\boldsymbol{x})^\top\boldsymbol{d}+o(t)$，存在 $T>0$ 使一切 $t\in(0,T]$ 有 $f(\boldsymbol{x}+t\boldsymbol{d})<f(\boldsymbol{x})$；故局部极小点处不存在下降方向。

!!! abstract "定理 2.1（一阶必要条件）"
    设 $f$ 在 $\mathbb{R}^n$ 上可微。若 $\boldsymbol{x}^*$ 是 $f$ 的局部极小点，则 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$。

??? note "证明"
    **要证**：局部极小点处梯度为零。

    **已知**：$f$ 可微，即 $f(\boldsymbol{x}+t\boldsymbol{v})=f(\boldsymbol{x})+t\nabla f(\boldsymbol{x})^\top\boldsymbol{v}+o(t)$；$\boldsymbol{x}^*$ 局部极小，即存在 $\delta>0$ 使 $\|\boldsymbol{x}-\boldsymbol{x}^*\|_2<\delta$ 时 $f(\boldsymbol{x})\ge f(\boldsymbol{x}^*)$。

    **第一步（两个单侧差商）**：固定 $\boldsymbol{v}\ne\boldsymbol{0}$。当 $0<|t|<\delta/\|\boldsymbol{v}\|_2$ 时，$f(\boldsymbol{x}^*+t\boldsymbol{v})-f(\boldsymbol{x}^*)\ge0$。除以 $t>0$ 后令 $t\to0^+$ 得 $\nabla f(\boldsymbol{x}^*)^\top\boldsymbol{v}\ge0$；除以 $t<0$ 后令 $t\to0^-$ 得 $\nabla f(\boldsymbol{x}^*)^\top\boldsymbol{v}\le0$，故该内积为零。

    **第二步（$\boldsymbol{v}$ 任意）**：取 $\boldsymbol{v}=\nabla f(\boldsymbol{x}^*)$ 得 $\|\nabla f(\boldsymbol{x}^*)\|_2^2=0$，即 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$。

    **结论**：局部极小点是一阶稳定点。$\square$

满足 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 的点称为**一阶稳定点**（stationary point），但反过来不成立：$f(x)=x^3$ 在 $0$ 处梯度为零，$0$ 却既非局部极小点也非局部极大点。目标函数凸时，零梯度就够了。

!!! abstract "定理 2.2（凸问题的一阶充要条件）"
    设 $f$ 在 $\mathbb{R}^n$ 上可微且凸，则 $\boldsymbol{x}^*$ 是 $f$ 的全局极小点当且仅当 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$。

??? note "证明"
    **要证**：可微凸函数的全局极小点集与零梯度点集相同。

    **已知**：$f$ 可微且凸，故对一切 $\boldsymbol{x},\boldsymbol{y}$ 有 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^\top(\boldsymbol{y}-\boldsymbol{x})$；定理 2.1。

    **第一步（必要性）**：全局极小点也是局部极小点，由定理 2.1 得 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$。

    **第二步（充分性）**：设 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$。在凸函数的一阶判据中取 $\boldsymbol{x}=\boldsymbol{x}^*$，对任意 $\boldsymbol{y}$ 有 $f(\boldsymbol{y})\ge f(\boldsymbol{x}^*)+\boldsymbol{0}^\top(\boldsymbol{y}-\boldsymbol{x}^*)=f(\boldsymbol{x}^*)$，故 $\boldsymbol{x}^*$ 全局最优。

    **结论**：零梯度是全局最优的充要条件。$\square$

凸性把一阶必要条件升级为充要条件；非凸情形要区分极小、极大与鞍点，还需要曲率信息。

## 3. 无约束问题的二阶条件

一阶条件满足时仍有极小、极大、鞍点三种可能，区分它们要看曲率，即**海瑟矩阵**（Hessian）$\nabla^2f(\boldsymbol{x})$。以下设 $f$ 二阶连续可微，于是在稳定点处

$$f(\boldsymbol{x}^*+\boldsymbol{d})=f(\boldsymbol{x}^*)+\tfrac12\boldsymbol{d}^\top\nabla^2f(\boldsymbol{x}^*)\boldsymbol{d}+o(\|\boldsymbol{d}\|_2^2).$$

!!! abstract "定理 3.1（二阶最优性条件）"
    设 $f$ 在 $\mathbb{R}^n$ 上二阶连续可微。则

    1. （必要）若 $\boldsymbol{x}^*$ 是局部极小点，则 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 且 $\nabla^2f(\boldsymbol{x}^*)\succeq0$；
    2. （充分）若 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 且 $\nabla^2f(\boldsymbol{x}^*)\succ0$，则 $\boldsymbol{x}^*$ 是严格局部极小点。

??? note "证明"
    **要证**：局部极小 $\Rightarrow$ 零梯度且海瑟半正定；零梯度加海瑟正定 $\Rightarrow$ 严格局部极小。

    **已知**：$f$ 二阶连续可微；上述展开式；定理 2.1；$\nabla^2f(\boldsymbol{x}^*)$ 对称，故特征值全为实数并可取单位正交特征向量。

    **第一步（必要性）**：前半由定理 2.1。若 $H=\nabla^2f(\boldsymbol{x}^*)$ 有负特征值 $\lambda_-<0$，取单位特征向量 $\boldsymbol{u}$ 并令 $\boldsymbol{d}=t\boldsymbol{u}$，则 $f(\boldsymbol{x}^*+t\boldsymbol{u})-f(\boldsymbol{x}^*)=\tfrac12t^2\lambda_-+o(t^2)<0$ 对充分小的 $t\ne0$ 成立，与极小性矛盾。故 $H\succeq0$。

    **第二步（充分性）**：设 $H\succ0$，最小特征值 $\lambda_{\min}>0$。对 $\boldsymbol{d}\ne\boldsymbol{0}$ 有 $\boldsymbol{d}^\top H\boldsymbol{d}\ge\lambda_{\min}\|\boldsymbol{d}\|_2^2$，故

    $$\frac{f(\boldsymbol{x}^*+\boldsymbol{d})-f(\boldsymbol{x}^*)}{\|\boldsymbol{d}\|_2^2}\ge\tfrac12\lambda_{\min}+o(1)>0$$

    对充分小的 $\boldsymbol{d}\ne\boldsymbol{0}$ 成立，即 $f(\boldsymbol{x}^*+\boldsymbol{d})>f(\boldsymbol{x}^*)$。

    **结论**：半正定是局部极小的必要条件，正定是严格局部极小的充分条件；半正定不充分。$\square$

若海瑟矩阵在稳定点处既有正特征值又有负特征值，则该点是**鞍点**（saddle point）：沿正、负特征方向函数分别上升与下降。二阶必要条件并不充分；凸问题由定理 2.2 只需一阶条件，二阶条件主要用于非凸问题。

## 4. 约束问题的 KKT 条件

一般约束问题写作 $\min_{\boldsymbol{x}\in\mathbb{R}^n}f(\boldsymbol{x})$，约束为 $c_i(\boldsymbol{x})\le0\ (i\in I)$ 与 $c_i(\boldsymbol{x})=0\ (i\in E)$，可行域记为 $X$，其中 $I,E$ 为有限指标集。无约束时可行方向可以任意挑选，现在只能在可行方向里找。

!!! abstract "定义 4.1（积极集、Lagrange 函数与两个锥）"
    对可行点 $\boldsymbol{x}$，称 $A(\boldsymbol{x})=E\cup\{i\in I:c_i(\boldsymbol{x})=0\}$ 为**积极集**（active set），并定义 Lagrange 函数

    $$L(\boldsymbol{x},\lambda,\nu)=f(\boldsymbol{x})+\sum_{i\in I}\lambda_ic_i(\boldsymbol{x})+\sum_{i\in E}\nu_ic_i(\boldsymbol{x}),$$

    其中 $\lambda_i\ge0$ 是不等式约束的乘子、$\nu_i\in\mathbb{R}$ 是等式约束的乘子。称

    $$T_X(\boldsymbol{x})=\{\boldsymbol{d}:\exists\,\boldsymbol{z}_k\in X,\ t_k\downarrow0,\ (\boldsymbol{z}_k-\boldsymbol{x})/t_k\to\boldsymbol{d}\}$$

    为 $X$ 在 $\boldsymbol{x}$ 处的**切锥**（tangent cone），称

    $$F(\boldsymbol{x})=\{\boldsymbol{d}:\boldsymbol{d}^\top\nabla c_i(\boldsymbol{x})=0\ (i\in E),\ \boldsymbol{d}^\top\nabla c_i(\boldsymbol{x})\le0\ (i\in A(\boldsymbol{x})\cap I)\}$$

    为**线性化可行锥**（linearized feasible cone）。

切锥只由可行域决定但难以计算；$F(\boldsymbol{x})$ 由约束的代数写法决定、便于计算。

!!! abstract "命题 4.1（切锥含于线性化可行锥）"
    设 $c_i\ (i\in I\cup E)$ 一阶连续可微，则对任意可行点 $\boldsymbol{x}$ 有 $T_X(\boldsymbol{x})\subseteq F(\boldsymbol{x})$。

??? note "证明"
    **要证**：切锥的每个方向满足线性化条件。

    **已知**：$c_i$ 一阶连续可微，故 $\nabla c_i$ 在 $\boldsymbol{x}$ 处连续；$\boldsymbol{x}$ 可行；定义 4.1 的两个锥；一阶泰勒展开。

    **第一步（改写切锥方向）**：设 $\boldsymbol{d}\in T_X(\boldsymbol{x})$，即存在 $\boldsymbol{z}_k\in X$、$t_k\downarrow0$ 使 $(\boldsymbol{z}_k-\boldsymbol{x})/t_k\to\boldsymbol{d}$。记 $\boldsymbol{e}_k=\boldsymbol{z}_k-\boldsymbol{x}-t_k\boldsymbol{d}$，则 $\boldsymbol{z}_k-\boldsymbol{x}=t_k\boldsymbol{d}+\boldsymbol{e}_k$ 且 $\|\boldsymbol{e}_k\|_2=o(t_k)$，故 $\boldsymbol{z}_k\to\boldsymbol{x}$。

    **第二步（等式约束）**：对 $i\in E$，$c_i(\boldsymbol{z}_k)=c_i(\boldsymbol{x})=0$。将一阶展开除以 $t_k$ 并令 $k\to\infty$，得 $\nabla c_i(\boldsymbol{x})^\top\boldsymbol{d}=0$。

    **第三步（积极不等式约束）**：对 $i\in A(\boldsymbol{x})\cap I$，$c_i(\boldsymbol{x})=0$ 且 $c_i(\boldsymbol{z}_k)\le0$，同法得 $\nabla c_i(\boldsymbol{x})^\top\boldsymbol{d}\le0$。合起来 $\boldsymbol{d}\in F(\boldsymbol{x})$。

    **结论**：$T_X(\boldsymbol{x})\subseteq F(\boldsymbol{x})$。$\square$

!!! abstract "定义 4.2（线性无关约束品性）"
    给定可行点 $\boldsymbol{x}$ 及其积极集 $A(\boldsymbol{x})$。若梯度组 $\{\nabla c_i(\boldsymbol{x}):i\in A(\boldsymbol{x})\}$ 线性无关，则称**线性无关约束品性**（linear independence constraint qualification，LICQ）在 $\boldsymbol{x}$ 处成立。

LICQ 是一种**约束品性**（constraint qualification）：它保证 $T_X(\boldsymbol{x})=F(\boldsymbol{x})$；线性约束问题对一切可行点都有该等式，故可直接用 $T_X=F$，不必检查 LICQ。

下面把「$F(\boldsymbol{x}^*)$ 内没有下降方向」翻译成乘子，所需工具是 Farkas 引理。

!!! abstract "引理（Farkas）"
    给定 $\boldsymbol{a}_1,\dots,\boldsymbol{a}_p,\boldsymbol{b}_1,\dots,\boldsymbol{b}_q,\boldsymbol{c}\in\mathbb{R}^n$。不等式组 $\boldsymbol{d}^\top\boldsymbol{a}_i=0\ (i=1,\dots,p)$、$\boldsymbol{d}^\top\boldsymbol{b}_j\ge0\ (j=1,\dots,q)$、$\boldsymbol{d}^\top\boldsymbol{c}<0$ 无解，当且仅当存在 $\alpha_i\in\mathbb{R}$ 与 $\beta_j\ge0$ 使

    $$\boldsymbol{c}=\sum_{i=1}^p\alpha_i\boldsymbol{a}_i+\sum_{j=1}^q\beta_j\boldsymbol{b}_j.$$

    它由[保凸运算与分离超平面](convex-sets-operations.md) 的分离超平面定理得到。

!!! abstract "定理 4.1（KKT 必要条件）"
    设 $\boldsymbol{x}^*$ 是一般约束问题的局部极小点，各函数在 $\boldsymbol{x}^*$ 处连续可微，且 $T_X(\boldsymbol{x}^*)=F(\boldsymbol{x}^*)$（例如 LICQ 成立）。则存在乘子 $\lambda_i^*\ge0\ (i\in I)$ 与 $\nu_i^*\in\mathbb{R}\ (i\in E)$ 使稳定性条件

    $$\nabla f(\boldsymbol{x}^*)+\sum_{i\in I}\lambda_i^*\nabla c_i(\boldsymbol{x}^*)+\sum_{i\in E}\nu_i^*\nabla c_i(\boldsymbol{x}^*)=\boldsymbol{0}$$

    成立，且 $c_i(\boldsymbol{x}^*)\le0\ (i\in I)$、$c_i(\boldsymbol{x}^*)=0\ (i\in E)$（原始可行性），$\lambda_i^*\ge0$（对偶可行性），$\lambda_i^*c_i(\boldsymbol{x}^*)=0\ (i\in I)$（互补松弛）。

??? note "证明"
    **要证**：存在乘子使稳定性、原始可行性、对偶可行性与互补松弛成立。

    **已知**：$\boldsymbol{x}^*$ 局部极小且可行，各函数可微；$T_X(\boldsymbol{x}^*)=F(\boldsymbol{x}^*)$；Farkas 引理；定义 4.1。

    **第一步（$F(\boldsymbol{x}^*)$ 内没有下降方向）**：若 $\boldsymbol{d}\in T_X(\boldsymbol{x}^*)$ 且 $\nabla f(\boldsymbol{x}^*)^\top\boldsymbol{d}<0$，取切锥定义中的 $\boldsymbol{z}_k\in X$ 与 $t_k\downarrow0$，则 $f(\boldsymbol{z}_k)=f(\boldsymbol{x}^*)+t_k\nabla f(\boldsymbol{x}^*)^\top(\boldsymbol{z}_k-\boldsymbol{x}^*)/t_k+o(t_k)<f(\boldsymbol{x}^*)$ 对充分大的 $k$ 成立，与局部极小矛盾。由 $T_X=F$ 得 $F(\boldsymbol{x}^*)\cap\{\boldsymbol{d}:\nabla f(\boldsymbol{x}^*)^\top\boldsymbol{d}<0\}=\varnothing$。

    **第二步（用 Farkas 引理读出乘子）**：在 Farkas 引理中取 $\boldsymbol{a}_i=\nabla c_i(\boldsymbol{x}^*)\ (i\in E)$、$\boldsymbol{b}_i=-\nabla c_i(\boldsymbol{x}^*)\ (i\in A(\boldsymbol{x}^*)\cap I)$、$\boldsymbol{c}=\nabla f(\boldsymbol{x}^*)$。第一步说明对应的不等式组无解，故存在 $\alpha_i$ 与 $\beta_i\ge0$ 使

    $$\nabla f(\boldsymbol{x}^*)=\sum_{i\in E}\alpha_i\nabla c_i(\boldsymbol{x}^*)-\sum_{i\in A(\boldsymbol{x}^*)\cap I}\beta_i\nabla c_i(\boldsymbol{x}^*).$$

    令 $\nu_i^*=-\alpha_i\ (i\in E)$、$\lambda_i^*=\beta_i\ (i\in A(\boldsymbol{x}^*)\cap I)$、$\lambda_i^*=0\ (i\in I\setminus A(\boldsymbol{x}^*))$，移项即得稳定性。

    **第三步（其余条件）**：原始可行性由 $\boldsymbol{x}^*$ 可行给出；对偶可行性中积极集上 $\beta_i\ge0$、非积极集上取 $0$；若 $\lambda_i^*>0$ 则 $i\in A(\boldsymbol{x}^*)\cap I$，此时 $c_i(\boldsymbol{x}^*)=0$，故互补松弛成立。

    **结论**：在 $T_X(\boldsymbol{x}^*)=F(\boldsymbol{x}^*)$ 下局部极小点满足 KKT 条件。$\square$

满足 KKT 条件的 $(\boldsymbol{x}^*,\lambda^*,\nu^*)$ 称为 **KKT 对**。KKT 只是必要条件；凸问题中它反过来是充分的。

!!! abstract "定理 4.2（凸问题中 KKT 条件的充分性）"
    设 $f$ 与 $c_i\ (i\in I)$ 在 $\mathbb{R}^n$ 上凸且连续可微，$c_i\ (i\in E)$ 仿射，且 $\bar{\boldsymbol{x}}$ 可行、$(\lambda,\nu)$ 使 $(\bar{\boldsymbol{x}},\lambda,\nu)$ 满足 KKT 条件（其中 $\lambda_i\ge0$）。则 $\bar{\boldsymbol{x}}$ 是该问题的全局最优解。

??? note "证明"
    **要证**：任一可行点 $\boldsymbol{y}$ 都满足 $f(\boldsymbol{y})\ge f(\bar{\boldsymbol{x}})$。

    **已知**：$f$ 与 $c_i\ (i\in I)$ 凸且可微，$c_i\ (i\in E)$ 仿射；$(\bar{\boldsymbol{x}},\lambda,\nu)$ 满足 KKT 条件；定理 2.2。

    **第一步（$L(\cdot,\lambda,\nu)$ 凸且 $\bar{\boldsymbol{x}}$ 是其稳定点）**：$L(\boldsymbol{x},\lambda,\nu)=f(\boldsymbol{x})+\sum_{i\in I}\lambda_ic_i(\boldsymbol{x})+\sum_{i\in E}\nu_ic_i(\boldsymbol{x})$ 是凸函数与仿射函数之和（$\lambda_i\ge0$），且稳定性条件就是 $\nabla_{\boldsymbol{x}}L(\bar{\boldsymbol{x}},\lambda,\nu)=\boldsymbol{0}$。由定理 2.2，$\bar{\boldsymbol{x}}$ 是 $L(\cdot,\lambda,\nu)$ 的全局极小点，即 $L(\boldsymbol{y},\lambda,\nu)\ge L(\bar{\boldsymbol{x}},\lambda,\nu)$ 对一切 $\boldsymbol{y}$ 成立。

    **第二步（代回目标值）**：对可行 $\boldsymbol{y}$，$c_i(\boldsymbol{y})\le0\ (i\in I)$、$\lambda_i\ge0$ 给 $\lambda_ic_i(\boldsymbol{y})\le0$，等式约束项为零，故

    $$f(\boldsymbol{y})\ge f(\boldsymbol{y})+\sum_{i\in I}\lambda_ic_i(\boldsymbol{y})+\sum_{i\in E}\nu_ic_i(\boldsymbol{y})=L(\boldsymbol{y},\lambda,\nu)\ge L(\bar{\boldsymbol{x}},\lambda,\nu).$$

    互补松弛与可行性给 $L(\bar{\boldsymbol{x}},\lambda,\nu)=f(\bar{\boldsymbol{x}})$，于是 $f(\boldsymbol{y})\ge f(\bar{\boldsymbol{x}})$。

    **结论**：凸问题的每个 KKT 点都是全局最优解。$\square$

凸性把 KKT 条件从必要条件升级为充分条件，但还不保证乘子存在；要得到充要条件，需要约束品性保证对偶最优乘子存在。

## 5. 凸问题中 KKT 条件的充要性

本节考虑凸问题

$$\min_{\boldsymbol{x}} f(\boldsymbol{x})\quad\text{s.t.}\quad c_i(\boldsymbol{x})\le0\ (i=1,\dots,m),\quad A\boldsymbol{x}=\boldsymbol{b},$$

其中 $f,c_i$ 在 $\mathbb{R}^n$ 上凸且连续可微，$A\in\mathbb{R}^{p\times n}$、$\boldsymbol{b}\in\mathbb{R}^p$。记 $p^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$，并令

$$L(\boldsymbol{x},\lambda,\nu)=f(\boldsymbol{x})+\sum_{i=1}^m\lambda_ic_i(\boldsymbol{x})+\nu^\top(A\boldsymbol{x}-\boldsymbol{b}),\qquad g(\lambda,\nu)=\inf_{\boldsymbol{x}}L(\boldsymbol{x},\lambda,\nu),$$

其中 $\lambda\in\mathbb{R}^m$、$\lambda\ge0$，$\nu\in\mathbb{R}^p$ 无符号限制。

!!! abstract "定义 5.1（Slater 条件）"
    若存在 $\bar{\boldsymbol{x}}\in\mathbb{R}^n$ 使 $c_i(\bar{\boldsymbol{x}})<0\ (i=1,\dots,m)$ 且 $A\bar{\boldsymbol{x}}=\boldsymbol{b}$，则称该凸问题满足 **Slater 条件**（Slater constraint qualification）；若前 $k$ 个不等式约束是仿射的，可把这些约束的严格不等式放宽为 $c_i(\bar{\boldsymbol{x}})\le0$。一般定义域下的完整版本见[Slater 条件与鞍点](duality-strong.md)。

!!! abstract "定理 5.1（Slater 条件下的 KKT 充要条件）"
    设上述凸问题满足 Slater 条件。则 $\boldsymbol{x}^*$ 是全局最优解当且仅当存在 $\lambda^*\ge0$ 与 $\nu^*\in\mathbb{R}^p$ 使 $(\boldsymbol{x}^*,\lambda^*,\nu^*)$ 满足 KKT 条件。

??? note "证明"
    **要证**：$\boldsymbol{x}^*$ 全局最优，与存在满足 KKT 条件的乘子等价。

    **已知**：问题凸且满足 Slater 条件；[Slater 条件与鞍点](duality-strong.md) 的定理 3.1（Slater 强对偶定理）；定理 4.2；定理 2.2；$L$ 与 $g$ 的定义。

    **第一步（充分性）**：把 $A\boldsymbol{x}=\boldsymbol{b}$ 视为 $p$ 个仿射等式约束，不依赖 Slater 条件，直接由定理 4.2 得到。

    **第二步（必要性）**：设 $\boldsymbol{x}^*$ 全局最优，则 $p^*=f(\boldsymbol{x}^*)$ 有限。由 Slater 强对偶定理，存在 $\lambda^*\ge0$、$\nu^*$ 使 $g(\lambda^*,\nu^*)=p^*$。对可行点 $\boldsymbol{x}^*$ 有 $\lambda_i^*c_i(\boldsymbol{x}^*)\le0$ 且等式项为零，故

    $$f(\boldsymbol{x}^*)\ge L(\boldsymbol{x}^*,\lambda^*,\nu^*)\ge g(\lambda^*,\nu^*)=p^*=f(\boldsymbol{x}^*).$$

    两端相等，故 $\sum_{i=1}^m\lambda_i^*c_i(\boldsymbol{x}^*)=0$；各项均 $\le0$，和为 $0$ 故每项为 $0$，即互补松弛成立，且 $\boldsymbol{x}^*$ 是 $L(\cdot,\lambda^*,\nu^*)$ 的全局极小点。$L(\cdot,\lambda^*,\nu^*)$ 凸且可微，由定理 2.2 得 $\nabla_{\boldsymbol{x}}L(\boldsymbol{x}^*,\lambda^*,\nu^*)=\boldsymbol{0}$，即稳定性成立；其余条件由可行性与 $\lambda^*\ge0$ 给出。

    **结论**：Slater 条件下凸问题的 KKT 条件是全局最优的充要条件。$\square$

Slater 条件只是强对偶的充分条件而非必要条件；它在本页的作用是保证对偶最优乘子存在，从而把 KKT 的充分性补成充要性。没有约束品性时，凸问题的最优解也可能不是 KKT 点。

## 例题

!!! example "例 1（二阶必要条件不充分）"
    设 $f(\boldsymbol{x})=x_1^3+x_2^2$，取 $\boldsymbol{x}^*=\boldsymbol{0}$。验证定理 3.1 的二阶必要条件成立，但 $\boldsymbol{0}$ 不是局部极小点。

??? note "解答"
    **解**：在 $\boldsymbol{0}$ 处 $\nabla f(\boldsymbol{0})=(0,0)^\top=\boldsymbol{0}$，$\nabla^2f(\boldsymbol{0})=\operatorname{diag}(0,2)\succeq0$，定理 3.1 的必要条件全部成立。但 $f(-\epsilon,0)=-\epsilon^3<0=f(\boldsymbol{0})$ 对 $\epsilon>0$ 成立，故 $\boldsymbol{0}$ 不是局部极小点：半正定不充分，正定才给出充分性。

!!! example "例 2（约束品性失效时最优点不是 KKT 点）"
    求 $\min\ x$，约束为 $(3-x)^3\le0$。判断最优解处是否满足 KKT 条件，并与等价写法 $3-x\le0$ 比较。

??? note "解答"
    **解**：记约束函数 $c(x)=(3-x)^3$，可行域 $X=[3,+\infty)$，$x^*=3$ 是全局最优解。但 $c'(x)=-3(3-x)^2$，$c'(3)=0$，于是 $F(3)=\{d:0\cdot d\le0\}=\mathbb{R}$，而 $T_X(3)=\{d:d\ge0\}$，两锥不相等，定理 4.1 的前提失效；稳定性条件 $1+\lambda\cdot0=0$ 无解。若把同一可行域写成 $3-x\le0$，则 $c'(3)=-1$，取 $\lambda=1$ 即满足 KKT 条件。可见 KKT 条件是否成立取决于约束的代数写法，约束品性刻画的正是这一步。

## 习题

1. 举出恰当且闭、但全局极小点不存在的 $f:\mathbb{R}\to(-\infty,+\infty]$，并说明定理 1.1 的三个条件为何都不满足。
2. 求 $\min\ x_1+x_2$，约束为 $x_1^2+x_2^2\le2$ 的全部 KKT 对，并用定理 4.2 判定最优性。

??? note "习题答案"
    **1.** $f(x)=e^{-x}$ 恰当且闭，$\inf f=0$ 取不到，故极小点不存在。$\operatorname{dom}f=\mathbb{R}$ 无界，条件 1 不成立；对 $\bar\gamma>0$，下水平集 $C_{\bar\gamma}=[\ln(1/\bar\gamma),+\infty)$ 无界，$\bar\gamma\le0$ 时为空，故条件 2 不成立；取 $x_k\to+\infty$ 时 $|x_k|\to+\infty$ 而 $f(x_k)\to0$，故 $f$ 不强制，条件 3 不成立。

    **2.** $L(\boldsymbol{x},\lambda)=x_1+x_2+\lambda(x_1^2+x_2^2-2)$，稳定性给 $1+2\lambda x_1=1+2\lambda x_2=0$，故 $x_1=x_2=-1/(2\lambda)$；对偶可行性 $\lambda\ge0$ 要求 $x_1=x_2<0$，再由互补松弛取等号得 $x_1^2+x_2^2=2$，即 $\lambda=1/2$、$\boldsymbol{x}^*=(-1,-1)^\top$。唯一 KKT 对为 $(\boldsymbol{x}^*,\lambda^*)=((-1,-1)^\top,1/2)$，由定理 4.2 它是全局最优解，最优值 $-2$。

## 相关页面

- 前置：[凸集](convex-sets.md)、[凸函数](convex-functions.md)
- 后续：[对偶理论](duality.md)、[梯度下降法](gradient-descent.md)、[对偶算法](dual-algorithms.md)
- 对照：[牛顿法](newton.md)
- 本区索引：[最优化](index.md)
