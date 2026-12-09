# 对偶理论

约束优化问题往往无法直接求解，但把约束“乘上乘子”并入目标后，只需求一个关于 $x$ 的无约束极小，就能得到原问题最优值的一个下界。本页定义 Lagrange 函数与对偶函数，证明弱对偶原理，讨论对偶间隙与强对偶成立的条件（Slater 条件），并从几何、鞍点、互补松弛三个角度刻画对偶关系，最后说明乘子的敏感性含义。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md) 中的分离超平面定理与[凸函数](convex-functions.md) 的一阶判别。后续阅读：[最优性条件](optimality.md) 用对偶解释 KKT 条件，[对偶算法](dual-algorithms.md) 与[增广拉格朗日函数法](alm.md) 直接在对偶问题上迭代，交替方向乘子法则把它拆成可分离的小块。

## 1. Lagrange 函数与对偶函数

本页考虑一般的约束优化问题（不假设凸性）

$$\begin{aligned}\min_{x\in\mathbb{R}^n}\ & f(x)\\ \text{s.t.}\ & c_i(x)\le 0,\ i\in I;\qquad c_i(x)=0,\ i\in E,\end{aligned}$$

其中 $|I|=m$、$|E|=p$，各 $c_i$ 是 $\mathbb{R}^n$ 上的实值函数，$X$ 为可行域，$p^*$ 为最优值（允许 $p^*=+\infty$，表示不可行）。把可行域的示性函数并入目标可以得到无约束问题，但所得目标函数在可行域外取 $+\infty$，既不连续也不可微，难以分析性质、也难以设计算法。对偶理论走的是另一条路：用乘子把约束线性化进目标，得到一族关于 $x$ 的仿射函数，再对这个族的逐点下确界求极大。

!!! abstract "定义 1.1（Lagrange 函数）"
    设 $|I|=m$、$|E|=p$。称

    $$L(x,\lambda,\nu)=f(x)+\sum_{i\in I}\lambda_i c_i(x)+\sum_{i\in E}\nu_i c_i(x)$$

    为问题的 **Lagrange 函数**（Lagrangian），其中 $\lambda\in\mathbb{R}^m$ 且 $\lambda_i\ge 0$ 是第 $i$ 个不等式约束的**Lagrange 乘子**（Lagrange multiplier），$\nu\in\mathbb{R}^p$ 是等式约束的乘子。称 $x$ 为**原始变量**，$(\lambda,\nu)$ 为**对偶变量**。

!!! abstract "定义 1.2（Lagrange 对偶函数）"
    称

    $$g(\lambda,\nu)=\inf_{x\in\mathbb{R}^n}\ L(x,\lambda,\nu)$$

    为问题的 **Lagrange 对偶函数**，它取值于 $[-\infty,+\infty)$。记 $\operatorname{dom}g=\{(\lambda,\nu):\lambda\ge0,\ g(\lambda,\nu)>-\infty\}$，其中的点称为**对偶可行解**（dual feasible point）。

对偶函数是仿射函数族 $\{L(x,\cdot,\cdot)\}_{x\in\mathbb{R}^n}$ 的逐点下确界，这一结构性事实给出下面的凹性；注意它完全不依赖 $f$ 与 $c_i$ 的凸性。

!!! abstract "定理 1.1（对偶函数的凹性）"
    对任意 $x$，映射 $(\lambda,\nu)\mapsto L(x,\lambda,\nu)$ 是仿射函数，故 $g$ 作为一族仿射函数的逐点下确界是凹函数；这一结论对非凸的原问题同样成立。

??? note "证明"
    **要证**：$g$ 在 $\operatorname{dom}g$ 上是凹函数，即对任意对偶可行点 $(\lambda_1,\nu_1)$、$(\lambda_2,\nu_2)$ 与 $\theta\in[0,1]$，有

    $$g(\theta\lambda_1+(1-\theta)\lambda_2,\ \theta\nu_1+(1-\theta)\nu_2)\ \ge\ \theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2).$$

    固定 $x$。由 $L(x,\lambda,\nu)$ 对 $(\lambda,\nu)$ 仿射，

    $$L(x,\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)=\theta L(x,\lambda_1,\nu_1)+(1-\theta)L(x,\lambda_2,\nu_2)\ \ge\ \theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2).$$

    右端与 $x$ 无关，而左端对每个 $x$ 都不小于右端，故左端关于 $x$ 的下确界也不小于右端，即得所要的不等式；某一侧取 $-\infty$ 时不等式自动成立。$\square$

凹性是对偶方法的基础：无论原问题是否凸，对偶问题总是一个最大化凹函数的凸优化问题，可以用凸优化的全部工具处理。当约束是向量值的广义不等式 $c_i(x)\preceq_{K_i}0$（$K_i$ 为适当锥）时，只需把乘子限制在对偶锥 $K_i^*=\{y:\langle x,y\rangle\ge0,\ \forall x\in K_i\}$ 中，把 $\lambda_i c_i(x)$ 换成 $\langle c_i(x),\lambda_i\rangle$；取 $K_i=\mathbb{R}^{k_i}_+$ 时 $K_i^*=\mathbb{R}^{k_i}_+$，即退化为定义 1.1。半定规划、二阶锥规划都由这一推广纳入同一框架。

## 2. 弱对偶与对偶间隙

对偶函数给出的是原问题最优值的**下界**：每个对偶可行点都对应一个不大于 $p^*$ 的数。把这族下界中的最大者取出来，就得到对偶问题。

!!! abstract "定义 2.1（对偶问题与对偶间隙）"
    称

    $$\max_{\lambda\ge0,\ \nu\in\mathbb{R}^p}\ g(\lambda,\nu)=\max_{\lambda\ge0,\ \nu}\ \inf_{x\in\mathbb{R}^n}\ L(x,\lambda,\nu)$$

    为原问题的 **Lagrange 对偶问题**，其最优值记为 $q^*$（允许 $q^*=+\infty$）。称 $p^*-q^*\ge 0$ 为**对偶间隙**（duality gap）；若 $p^*=q^*$，称**强对偶**（strong duality）成立。

!!! abstract "定理 2.1（弱对偶原理）"
    对任意 $\lambda\ge0$ 与 $\nu\in\mathbb{R}^p$，有 $g(\lambda,\nu)\le p^*$；从而 $q^*\le p^*$，对偶间隙非负。该结论对凸问题与非凸问题一律成立。

??? note "证明"
    **要证**：每个对偶可行点处的对偶值都不超过原问题的最优值，即 $g(\lambda,\nu)\le p^*$。

    任取可行点 $\tilde{x}\in X$。由 $\lambda_i\ge 0$、$c_i(\tilde{x})\le 0\ (i\in I)$ 与 $c_i(\tilde{x})=0\ (i\in E)$ 得

    $$L(\tilde{x},\lambda,\nu)=f(\tilde{x})+\sum_{i\in I}\lambda_i c_i(\tilde{x})+\sum_{i\in E}\nu_i c_i(\tilde{x})\ \le\ f(\tilde{x}).$$

    另一方面，由下确界的定义 $g(\lambda,\nu)=\inf_x L(x,\lambda,\nu)\le L(\tilde{x},\lambda,\nu)$。合并两式得 $g(\lambda,\nu)\le f(\tilde{x})$ 对一切可行点成立，再对右端取下确界，即得 $g(\lambda,\nu)\le\inf_{\tilde{x}\in X}f(\tilde{x})=p^*$。$\square$

弱对偶的价值在于它无条件成立：即便原问题非凸、可行域不连通，它仍给出一个可计算的下界，这正是松弛方法与分支定界的基础。反方向的两个结论同样由它立即得到：若 $p^*=-\infty$（原问题可行但无界），则 $q^*\le p^*=-\infty$，对偶问题没有可行解；若 $q^*=+\infty$，则 $+\infty=q^*\le p^*$，原问题不可行。至于强对偶，它对一般问题通常不成立，对凸问题也需要附加的**约束品性条件**（constraint qualification condition）才能保证，见第 4 节。

## 3. 几何解释

把约束的右端看成可以“松动”的量，对偶值就有一个直接的图形含义：它等于用某个斜率的超平面从下方托住“扰动后的可行图形”所能达到的最大高度。

!!! abstract "命题 3.1（对偶函数是扰动集合上的支撑函数）"
    设 $D$ 为 $f$ 与各 $c_i$ 的公共定义域，令

    $$A=\left\{(u,v,t)\in\mathbb{R}^m\times\mathbb{R}^p\times\mathbb{R}\ \middle|\ \exists x\in D,\ c_i(x)\le u_i\ (i\in I),\ Ax-b=v,\ f(x)\le t\right\}.$$

    则对任意 $\lambda\ge0$ 与 $\nu\in\mathbb{R}^p$，

    $$g(\lambda,\nu)=\inf_{(u,v,t)\in A}\left\{\lambda^Tu+\nu^Tv+t\right\}\ \le\ p^*.$$

??? note "证明"
    **要证**：$g(\lambda,\nu)$ 等于仿射函数 $\lambda^Tu+\nu^Tv+t$ 在 $A$ 上的下确界，且该下确界不超过 $p^*$。

    先证“$\le$”。设 $x\in D$，取 $u_i=c_i(x)$、$v=Ax-b$、$t=f(x)$，则 $(u,v,t)\in A$ 且 $\lambda^Tu+\nu^Tv+t=L(x,\lambda,\nu)$，故 $\inf_A\{\lambda^Tu+\nu^Tv+t\}\le\inf_x L(x,\lambda,\nu)=g(\lambda,\nu)$。

    再证“$\ge$”。任取 $(u,v,t)\in A$，存在 $x\in D$ 使 $c_i(x)\le u_i$、$Ax-b=v$、$f(x)\le t$。由 $\lambda\ge0$ 得

    $$\lambda^Tu+\nu^Tv+t\ \ge\ \lambda^Tc(x)+\nu^T(Ax-b)+f(x)=L(x,\lambda,\nu)\ \ge\ g(\lambda,\nu),$$

    对 $A$ 中一切点取下确界即得反向不等式，两式合并为等号。最后，对任意可行点 $x\in X$，由于 $c_i(x)\le 0=u_i$ 与 $Ax-b=0$，有 $(0,0,f(x))\in A$，于是 $\inf_A\{\lambda^Tu+\nu^Tv+t\}\le f(x)$，再对可行点取 $f$ 的下确界得 $\le p^*$。$\square$

几何上，$A$ 是约束右端被放松后的“可行图形”，$B=\{(0,0,s):s<p^*\}$ 是从原点正下方射出的一条射线。命题 3.1 说明：沿方向 $(-\lambda,-\nu,-1)$ 把一张超平面从下方推到恰好接触 $A$，它的高度就是对偶值 $g(\lambda,\nu)$，而弱对偶保证这个高度总不超过 $p^*$。对偶间隙因此有了图形含义：最优的支撑超平面够不到射线的顶点 $(0,0,p^*)$。第 4 节的强对偶证明正是此事的逆命题——用超平面分离定理把 $A$ 与 $B$ 分开，若所得分离超平面在 $t$ 方向有非零系数（$\mu>0$），除以 $\mu$ 归一化便得到一张高度恰为 $p^*$ 的支撑超平面，即强对偶成立。

## 4. Slater 条件与强对偶

对凸问题，仅有凸性还不足以保证强对偶，需要排除“可行域退化到没有内点”一类的病态情形。最常用、也最容易验证的约束品性条件如下。

!!! abstract "定义 4.1（Slater 约束品性）"
    考虑凸优化问题

    $$\min_{x\in D}f(x),\qquad \text{s.t.}\ \ c_i(x)\le0\ (i=1,\dots,m),\ \ Ax=b.$$

    若存在 $x\in\operatorname{relint}D$ 满足 $c_i(x)<0\ (i=1,\dots,m)$ 且 $Ax=b$，则称此问题满足 **Slater 约束品性**（Slater constraint qualification），也称 **Slater 条件**。这里 $\operatorname{aff}D$ 是 $D$ 的仿射包，$\operatorname{relint}D=\{x\in D:\exists r>0,\ B(x,r)\cap\operatorname{aff}D\subseteq D\}$ 是 $D$ 的**相对内点集**。若前 $k$ 个不等式约束是仿射的，条件可放宽为 $c_i(x)\le0\ (i\le k)$、$c_i(x)<0\ (i>k)$。

相对内点是内点的推广：维数不足的集合（如 $\mathbb{R}^3$ 中的一张平面片）没有内点，但在自己的仿射包里可以有相对内点。Slater 条件只要求存在一个严格可行的相对内点；对仿射不等式不作严格性要求，因为“两个方向都取等号”的约束组合（如 $a^Tx\le b$ 与 $a^Tx\ge b$ 同时出现）本来就没有严格可行点。

!!! abstract "定理 4.1（Slater 强对偶定理）"
    若凸优化问题满足 Slater 条件，则强对偶成立，即 $p^*=q^*$。进一步，若 $q^*>-\infty$，则对偶最优值可达：存在对偶可行点 $(\lambda^*,\nu^*)$ 使 $g(\lambda^*,\nu^*)=p^*$。

??? note "证明"
    **要证**：在 Slater 条件下 $p^*=q^*$，且 $q^*>-\infty$ 时存在对偶可行点取到 $q^*$。

    为简化记号，设 $\operatorname{relint}D=\operatorname{int}D$、$A$ 行满秩、$p^*$ 有限。沿用命题 3.1 的集合 $A$，并令 $B=\{(0,0,s)\in\mathbb{R}^m\times\mathbb{R}^p\times\mathbb{R}:s<p^*\}$。

    首先 $A$ 与 $B$ 不相交：若 $(0,0,t)\in A\cap B$，则存在可行点 $x\in D$ 使 $f(x)\le t<p^*$，与 $p^*$ 是最优值矛盾。又 $A$、$B$ 均为凸集，由超平面分离定理，存在 $(\lambda,\nu,\mu)\neq0$ 与 $\alpha$ 使

    $$\lambda^Tu+\nu^Tv+\mu t\ge\alpha\ \ \big((u,v,t)\in A\big),\qquad \lambda^Tu+\nu^Tv+\mu t\le\alpha\ \ \big((u,v,t)\in B\big).$$

    由 $B$ 中 $t$ 可任意趋于 $-\infty$ 知 $\mu\ge0$；由 $A$ 中 $u_i$ 与 $t$ 可任意增大知 $\lambda\ge0$；又对一切 $t<p^*$ 有 $\mu t\le\alpha$，故 $\mu p^*\le\alpha$。

    若 $\mu>0$：对任意 $x\in D$，取 $(c(x),Ax-b,f(x))\in A$ 代入得 $\lambda^Tc(x)+\nu^T(Ax-b)+\mu f(x)\ge\alpha\ge\mu p^*$，两边除以 $\mu$ 得 $L(x,\lambda/\mu,\nu/\mu)\ge p^*$ 对一切 $x$ 成立，故 $g(\lambda/\mu,\nu/\mu)\ge p^*$；与弱对偶（定理 2.1）合并即得 $g(\lambda/\mu,\nu/\mu)=p^*$，强对偶成立且对偶最优值可达。

    若 $\mu=0$：对一切 $x\in D$ 有 $\lambda^Tc(x)+\nu^T(Ax-b)\ge0$。取 Slater 点 $x_S$（$c_i(x_S)<0$，$Ax_S=b$），由 $\lambda_i\ge0$ 得 $\sum_i\lambda_i c_i(x_S)\ge0$，而每一项都 $\le0$，故 $\lambda=0$，上式化为 $\nu^T(Ax-b)\ge0$ 对一切 $x\in D$ 成立。由于 $(\lambda,\nu,\mu)\neq0$，此时 $\nu\neq0$，再由 $A$ 行满秩得 $A^T\nu\neq0$，于是可取向量 $e$ 使 $x_S+e\in D$ 且 $\nu^TAe<0$，从而 $\nu^T(A(x_S+e)-b)<0$，与上式矛盾。故必有 $\mu>0$。$\square$

证明的关键是 Slater 条件保证 $\mu\neq0$：正是严格可行的 $x_S$ 排除了 $\mu=0$ 的分支。反过来，Slater 条件不满足时，即使凸问题有全局最优解，也可能不存在任何乘子使 KKT 条件成立。例如

$$\min_{x}\ x\qquad \text{s.t.}\ \ x^2\le0$$

的唯一可行点是 $x=0$，而此处 $\nabla c(0)=0$，稳定性条件 $\nabla f(0)+\lambda\nabla c(0)=1$ 无法取零，故 $x=0$ 处不存在 Lagrange 乘子。

## 5. 鞍点刻画

对偶关系还可以用“零和博弈的平衡点”来刻画。若点 $(x^*,\lambda^*,\nu^*)$ 使 $L$ 关于 $x$ 取极小、关于 $(\lambda,\nu)$ 取极大，就称它为 $L$ 的**鞍点**（saddle point）。下面的定理说明：鞍点、强对偶、原问题与对偶问题同时取到最优，三者是一回事。

!!! abstract "定理 5.1（鞍点与强对偶的等价）"
    设 $x^*\in X$，$\lambda^*\ge0$，$\nu^*\in\mathbb{R}^p$。则以下两条等价：

    (i) 对一切 $x\in\mathbb{R}^n$、$\lambda\ge0$、$\nu\in\mathbb{R}^p$，有 $L(x^*,\lambda,\nu)\le L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*)$；

    (ii) $x^*$ 与 $(\lambda^*,\nu^*)$ 分别是原问题与对偶问题的最优解，且强对偶成立 $p^*=q^*$。

??? note "证明（由鞍点得强对偶）"
    **要证**：若 (i) 成立，则 $f(x^*)=p^*=q^*=g(\lambda^*,\nu^*)$，即两端最优且对偶间隙为零。

    由 (i) 的左半不等式，$x^*$ 是 $L(\cdot,\lambda^*,\nu^*)$ 的极小点，故 $g(\lambda^*,\nu^*)=\inf_x L(x,\lambda^*,\nu^*)=L(x^*,\lambda^*,\nu^*)$。由右半不等式，对一切 $\lambda\ge0$ 与 $\nu$ 有

    $$f(x^*)+\sum_{i\in I}\lambda_i c_i(x^*)+\nu^T(Ax^*-b)\ \le\ L(x^*,\lambda^*,\nu^*).$$

    若某个 $c_i(x^*)>0$，令对应的 $\lambda_i\to+\infty$ 即可使左端无界；若 $Ax^*-b\neq0$，令 $\nu$ 沿 $Ax^*-b$ 方向趋于无穷同样使左端无界。两者都与左端被有限的 $L(x^*,\lambda^*,\nu^*)$ 控制矛盾，故 $x^*$ 可行，且此时 $L(x^*,\lambda^*,\nu^*)\le f(x^*)$，结合上式得 $L(x^*,\lambda^*,\nu^*)=f(x^*)$。于是

    $$p^*\ \le\ f(x^*)=L(x^*,\lambda^*,\nu^*)=g(\lambda^*,\nu^*)\ \le\ q^*\ \le\ p^*,$$

    其中最后一个不等号是弱对偶（定理 2.1）。故两端全部取等号。$\square$

??? note "证明（由强对偶得鞍点）"
    **要证**：若 $f(x^*)=p^*=q^*=g(\lambda^*,\nu^*)$，则 (i) 中的双侧不等式成立。

    先证右侧。由 $g(\lambda^*,\nu^*)=\inf_x L(x,\lambda^*,\nu^*)=p^*$ 得 $L(x,\lambda^*,\nu^*)\ge p^*$ 对一切 $x$ 成立；另一方面，由 $x^*$ 可行、$\lambda^*\ge0$ 得 $L(x^*,\lambda^*,\nu^*)=f(x^*)+\sum_i\lambda_i^*c_i(x^*)\le f(x^*)=p^*$。两式比较得 $L(x^*,\lambda^*,\nu^*)=p^*$，于是 $L(x,\lambda^*,\nu^*)\ge L(x^*,\lambda^*,\nu^*)$。

    再证左侧。对任意 $\lambda\ge0$ 与 $\nu$，利用 $c_i(x^*)\le0$、$\lambda_i\ge0$ 与 $Ax^*=b$，

    $$L(x^*,\lambda,\nu)=f(x^*)+\sum_{i\in I}\lambda_i c_i(x^*)\ \le\ f(x^*)=L(x^*,\lambda^*,\nu^*).$$

    两侧不等式合起来即 (i)。$\square$

鞍点刻画把强对偶翻译成一个无约束的极小极大问题：$x^*$ 使 $L(\cdot,\lambda^*,\nu^*)$ 取极小，$(\lambda^*,\nu^*)$ 使 $L(x^*,\cdot,\cdot)$ 取极大，因而 $L(x^*,\lambda^*,\nu^*)$ 同时是两侧的最优值。这正是[对偶算法](dual-algorithms.md) 的出发点：交替地对 $x$ 做极小、对 $(\lambda,\nu)$ 做极大，把带约束问题拆成两个容易求解的子问题；[增广拉格朗日函数法](alm.md) 则在 $L$ 上再加一项二次罚，改善对偶问题的条件数。

## 6. 互补松弛与敏感性

强对偶成立时，原最优解与对偶最优解之间还有逐坐标的对应关系：每个不等式约束要么取等号，要么乘子为零。同时，乘子刻画了最优值对约束右端的敏感程度，这正是经济学与工程中“影子价格”的来源。

!!! abstract "定理 6.1（互补松弛与敏感性）"
    设强对偶成立（$p^*=q^*$），$x^*\in X$ 与 $(\lambda^*,\nu^*)$ 分别是原问题与对偶问题的最优解。则

    (1) **互补松弛**（complementary slackness）：$\lambda_i^*c_i(x^*)=0$ 对一切 $i\in I$ 成立；

    (2) **敏感性**（sensitivity）：把约束改为 $c_i(x)\le u_i\ (i\in I)$ 与 $Ax-b=v$，相应问题的最优值记作 $p^*(u,v)$，则对一切 $u\in\mathbb{R}^m$、$v\in\mathbb{R}^p$，

    $$p^*(u,v)\ \ge\ p^*-\sum_{i\in I}\lambda_i^*u_i-\sum_{j\in E}\nu_j^*v_j.$$

??? note "证明"
    **要证**：(1) 每个 $i\in I$ 都有 $\lambda_i^*c_i(x^*)=0$；(2) 扰动问题的最优值满足上述下界。

    (1) 由 $x^*$ 可行与 $\lambda^*\ge0$，有 $L(x^*,\lambda^*,\nu^*)=f(x^*)+\sum_i\lambda_i^*c_i(x^*)\le f(x^*)$；另一方面 $L(x^*,\lambda^*,\nu^*)\ge\inf_x L(x,\lambda^*,\nu^*)=g(\lambda^*,\nu^*)=p^*=f(x^*)$。两式给出 $\sum_i\lambda_i^*c_i(x^*)=0$，而每一项 $\lambda_i^*c_i(x^*)$ 都 $\le0$，故每项为零。

    (2) 扰动问题的 Lagrange 函数为 $L_{u,v}(x,\lambda,\nu)=L(x,\lambda,\nu)-\lambda^Tu-\nu^Tv$，其对偶函数 $g_{u,v}(\lambda,\nu)=g(\lambda,\nu)-\lambda^Tu-\nu^Tv$。对扰动问题用弱对偶（定理 2.1）并代入对偶可行点 $(\lambda^*,\nu^*)$，得 $p^*(u,v)\ge g_{u,v}(\lambda^*,\nu^*)=p^*-\lambda^{*T}u-\nu^{*T}v$。$\square$

互补松弛的含义是：$c_i(x^*)<0$ 的约束（不起作用的约束）必有 $\lambda_i^*=0$，而 $\lambda_i^*>0$ 的约束必定取等号（是紧约束）；而对每个 $i$，$\lambda_i^*$ 与 $c_i(x^*)$ 恰有一个为零时，称**严格互补松弛**（strict complementary slackness）成立。敏感性不等式说明乘子是**影子价格**（shadow price）：放松第 $i$ 个约束至多使最优值下降 $\lambda_i^*u_i$，收紧它至少使最优值上升 $\lambda_i^*|u_i|$；对凸问题，$p^*(u,v)$ 关于 $(u,v)$ 是凸函数，$(-\lambda^*,-\nu^*)$ 正是它在原点的次梯度。

## 例题

!!! example "例 1（最小范数解的 Lagrange 对偶）"
    设 $A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}$，$b=(2,1)^T$，求 $\min\{x^Tx:\ Ax=b\}$ 的对偶函数与对偶最优解，并验证强对偶。

??? note "解答"
    对等式约束取乘子 $\nu\in\mathbb{R}^2$，$L(x,\nu)=x^Tx+\nu^T(Ax-b)$。由一阶条件 $\nabla_xL=2x+A^T\nu=0$ 得 $x=-\tfrac12A^T\nu$，代回得

    $$g(\nu)=L\left(-\tfrac12A^T\nu,\nu\right)=-\tfrac14\nu^TAA^T\nu-b^T\nu,$$

    它是关于 $\nu$ 的凹二次函数。这里 $AA^T=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，令 $\nabla_\nu g=-\tfrac12AA^T\nu-b=0$，即 $AA^T\nu^*=-2b$，展开为 $2\nu_1+\nu_2=-4$、$\nu_1+2\nu_2=-2$，解得 $\nu^*=(-2,0)^T$。

    于是 $x^*=-\tfrac12A^T\nu^*=(1,0,1)^T$，它满足 $Ax^*=(2,1)^T=b$ 且 $x^{*T}x^*=2$；对偶值 $g(\nu^*)=-\tfrac14\cdot8-(-4)=2$。故 $p^*=q^*=2$，强对偶成立且对偶最优解可达。

!!! example "例 2（线性规划的对偶与互补松弛）"
    取 $A=(1\ \ 1)$、$b=1$、$c=(1,2)^T$，求标准形线性规划 $\min\{c^Tx:\ Ax=b,\ x\ge0\}$ 的对偶问题，并验证强对偶与互补松弛。

??? note "解答"
    原问题的可行点满足 $x_1+x_2=1$、$x\ge0$，故 $c^Tx=x_1+2x_2=1+x_2$，在 $x^*=(1,0)^T$ 取到 $p^*=1$。

    把 $x\ge0$ 也看成约束，取乘子 $s\ge0$ 与 $\nu\in\mathbb{R}$，

    $$L(x,s,\nu)=c^Tx+\nu(Ax-b)-s^Tx=-b^T\nu+(A^T\nu-s+c)^Tx,$$

    故 $g(s,\nu)=-b^T\nu$（当 $A^T\nu-s+c=0$）或 $-\infty$。对偶问题为 $\max\{-b^T\nu:\ s=A^T\nu+c\ge0\}$，令 $y=-\nu$ 化为 $\max\{b^Ty:\ A^Ty\le c\}$，即 $\max\{y:\ y\le1,\ y\le2\}$。其最优解 $y^*=1$，$q^*=1=p^*$。

    互补松弛给出 $x_1(c-A^Ty^*)_1=1\cdot(1-1)=0$ 与 $x_2(c-A^Ty^*)_2=0\cdot(2-1)=0$：第二个约束 $y\le2$ 不紧，对应的 $x_2$ 取零；这正是定理 6.1(1) 的情形。

!!! example "例 3（$\ell_1$ 正则化问题的对偶）"
    取 $A=I$、$b=(2,1/2)^T$、$\mu=1$，求 $\min_x\{\tfrac12\|x-b\|^2+\mu\|x\|_1\}$ 的对偶问题、对偶最优解与最优值。

??? note "解答"
    令 $r=x-b$，问题等价于 $\min_{x,r}\{\tfrac12\|r\|^2+\mu\|x\|_1\}$，$\text{s.t.}\ r=x-b$。取乘子 $\lambda\in\mathbb{R}^2$，

    $$L(x,r,\lambda)=\tfrac12\|r\|^2+\mu\|x\|_1-\lambda^T(x-b-r)=\tfrac12\|r\|^2+\lambda^Tr+\mu\|x\|_1-\lambda^Tx+b^T\lambda.$$

    关于 $r$ 的极小为 $-\tfrac12\|\lambda\|^2$；关于 $x$ 的极小当 $\|\lambda\|_\infty\le\mu$ 时为零，否则为 $-\infty$。故对偶问题为

    $$\max_{\lambda}\ \left\{b^T\lambda-\tfrac12\|\lambda\|^2\right\}\qquad \text{s.t.}\ \ \|\lambda\|_\infty\le\mu,$$

    这是箱约束下的强凹二次规划。取 $\mu=1$、$b=(2,1/2)^T$，最优解为 $\lambda^*=(1,1/2)^T$（即把 $b$ 逐分量截断到 $[-1,1]$），$q^*=b^T\lambda^*-\tfrac12\|\lambda^*\|^2=\tfrac94-\tfrac58=\tfrac{13}{8}$。

    原问题的解为软阈值 $x^*=(1,0)^T$，此时 $\tfrac12\|x^*-b\|^2+\|x^*\|_1=\tfrac12\cdot\tfrac54+1=\tfrac{13}{8}=q^*$，强对偶成立。

## 习题

1. 求范数逼近问题 $\min\{\|Ax-b\|:\ x\in\mathbb{R}^n\}$ 的对偶问题，其中 $\|\cdot\|_*$ 表示 $\|\cdot\|$ 的对偶范数。
2. 求带边界约束的线性规划 $\min\{c^Tx:\ Ax=b,\ -1\le x\le 1\}$ 的对偶问题（提示：把边界约束隐式化，即把 $-1\le x\le1$ 移入目标函数）。
3. 用弱对偶原理证明：若原问题可行但无界（$p^*=-\infty$），则对偶问题没有可行解；若对偶问题无界（$q^*=+\infty$），则原问题不可行。
4. 对 $\min\{x^2:\ 1-x\le0\}$ 写出对偶函数与对偶问题，验证 Slater 条件与强对偶，并说明互补松弛的含义。

??? note "习题答案"
    **1.** 引入 $y=Ax-b$，即 $\min_{x,y}\{\|y\|:\ y-Ax+b=0\}$，$L(x,y,\nu)=\|y\|+\nu^Ty-\nu^TAx+b^T\nu$。由 $\inf_y\{\|y\|+\nu^Ty\}$ 当 $\|\nu\|_*\le1$ 时为零、否则为 $-\infty$，且 $\inf_x\{-\nu^TAx\}$ 当 $A^T\nu=0$ 时为零，得 $g(\nu)=b^T\nu$（$A^T\nu=0$、$\|\nu\|_*\le1$）或 $-\infty$。故对偶问题为 $\max\{b^T\nu:\ A^T\nu=0,\ \|\nu\|_*\le1\}$。

    **2.** 令 $f_0(x)=c^Tx$（当 $-1\le x\le1$）或 $+\infty$（否则），问题化为 $\min\{f_0(x):\ Ax=b\}$，$L(x,\nu)=f_0(x)+\nu^T(Ax-b)$。在箱约束上极小 $\nu$ 的线性项：$\inf_{-1\le x\le1}(A^T\nu+c)^Tx=-\|A^T\nu+c\|_1$，故 $g(\nu)=-b^T\nu-\|A^T\nu+c\|_1$，对偶问题为 $\max\{-b^T\nu-\|A^T\nu+c\|_1\}$。

    **3.** 若 $p^*=-\infty$，则由定理 2.1，任一 $\lambda\ge0$、$\nu$ 都满足 $g(\lambda,\nu)\le p^*=-\infty$，不可能成立，故对偶问题无可行解。若 $q^*=+\infty$，则 $+\infty=q^*\le p^*$，故 $p^*=+\infty$，即原问题没有可行点。

    **4.** $L(x,\lambda)=x^2+\lambda(1-x)$，$\lambda\ge0$，$\inf_x L(x,\lambda)=\inf_x(x^2-\lambda x+\lambda)=\lambda-\lambda^2/4$，对偶问题 $\max_{\lambda\ge0}\{\lambda-\lambda^2/4\}$，最优 $\lambda^*=2$，$q^*=1$。原问题 $p^*=1$（$x^*=1$），故强对偶成立；Slater 条件成立（取 $x=2$ 得 $1-2=-1<0$）。互补松弛 $\lambda^*(1-x^*)=2\cdot0=0$ 自动满足，且 $\lambda^*>0$ 表明约束 $1-x\le0$ 是紧约束。

## 相关页面

- 先修：[凸集](convex-sets.md)、[凸函数](convex-functions.md)
- 后续：[最优性条件](optimality.md)、[对偶算法](dual-algorithms.md)
- 相关：[增广拉格朗日函数法](alm.md)、[机器学习与最优化](intro.md)、[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 4 讲「最优性理论」中的对偶理论部分，PDF p.20–42。

补充：Slater 约束品性与强对偶原理见同讲 PDF p.73–79，互补松弛条件见同讲 PDF p.61–62。
