# Lagrange 函数与弱对偶

把约束「乘上乘子」并入目标，就得到一个关于 $x$ 的无约束极小问题；它对每个取定的乘子给出原问题最优值的一个下界。本页给出 Lagrange 函数与对偶函数的定义、对偶函数恒凹的证明，再取这族下界的上确界定义对偶问题、证明弱对偶原理，最后用扰动集合上的支撑函数说明对偶值的几何含义。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md) 的分离超平面定理与[凸函数](convex-functions.md) 的一阶判别。后续：兄弟页[Slater 条件与鞍点](duality-strong.md) 讨论这些下界何时能顶到 $p^*$，兄弟页[互补松弛与敏感性](duality-sensitivity.md) 在强对偶成立时读最优乘子的含义；[对偶算法](dual-algorithms.md) 直接把对偶问题当作迭代对象。

## 1. 约束问题与 Lagrange 函数

本页考虑一般的约束优化问题（不假设凸性）

$$\begin{aligned}\min_{x\in\mathbb{R}^n}\ & f(x)\\ \text{s.t.}\ & c_i(x)\le 0,\ i\in I;\qquad c_i(x)=0,\ i\in E,\end{aligned}$$

其中 $|I|=m$、$|E|=p$，各 $c_i$ 是 $\mathbb{R}^n$ 上的实值函数，$X$ 为可行域，$p^*$ 为最优值（允许 $p^*=+\infty$，表示不可行）。

把可行域的示性函数并入目标可以得到无约束问题，但所得目标函数在可行域外取 $+\infty$，既不连续也不可微，难以分析性质、也难以设计算法。对偶理论走的是另一条路：用乘子把约束线性化进目标，得到一族关于 $x$ 的仿射函数，再对这个族的逐点下确界求极大。

!!! abstract "定义 1.1（Lagrange 函数）"
    设 $|I|=m$、$|E|=p$。称

    $$L(x,\lambda,\nu)=f(x)+\sum_{i\in I}\lambda_i c_i(x)+\sum_{i\in E}\nu_i c_i(x)$$

    为问题的 **Lagrange 函数**（Lagrangian），其中 $\lambda\in\mathbb{R}^m$ 且 $\lambda_i\ge 0$ 是第 $i$ 个不等式约束的**Lagrange 乘子**（Lagrange multiplier），$\nu\in\mathbb{R}^p$ 是等式约束的乘子。称 $x$ 为**原始变量**，$(\lambda,\nu)$ 为**对偶变量**。

乘子的符号限制 $\lambda_i\ge0$ 是全部对偶理论的源头：下面§3 的弱对偶证明只用到这一条与可行性，所以它对非凸问题也成立。若约束是向量值的广义不等式 $c_i(x)\preceq_{K_i}0$（$K_i$ 为适当锥），只需把乘子限制在对偶锥 $K_i^*=\{y:\langle x,y\rangle\ge0,\ \forall x\in K_i\}$ 中，把 $\lambda_i c_i(x)$ 换成 $\langle c_i(x),\lambda_i\rangle$；取 $K_i=\mathbb{R}^{k_i}_+$ 时 $K_i^*=\mathbb{R}^{k_i}_+$，即退化为定义 1.1。半定规划、二阶锥规划都由这一推广纳入同一框架，锥与对偶锥的细节见[保凸运算与分离超平面](convex-sets-operations.md)。

## 2. 对偶函数与其凹性

!!! abstract "定义 2.1（Lagrange 对偶函数）"
    称

    $$g(\lambda,\nu)=\inf_{x\in\mathbb{R}^n}\ L(x,\lambda,\nu)$$

    为问题的 **Lagrange 对偶函数**，它取值于 $[-\infty,+\infty)$。记 $\operatorname{dom}g=\{(\lambda,\nu):\lambda\ge0,\ g(\lambda,\nu)>-\infty\}$，其中的点称为**对偶可行解**（dual feasible point）。

对偶函数是仿射函数族 $\{L(x,\cdot,\cdot)\}_{x\in\mathbb{R}^n}$ 的逐点下确界，这一结构性事实给出下面的凹性；注意它完全不依赖 $f$ 与 $c_i$ 的凸性。

!!! abstract "定理 2.1（对偶函数的凹性）"
    对偶函数 $g(\lambda,\nu)=\inf_{\boldsymbol{x}}L(\boldsymbol{x},\lambda,\nu)$ 在其定义域上恒为凹函数——不论原问题是否凸，也不论 $f$、$c_i$ 是否凸。

??? note "证明"
    **要证**：$g$ 在 $\operatorname{dom}g$ 上是凹函数，即对任意两个对偶可行点 $(\lambda_1,\nu_1)$、$(\lambda_2,\nu_2)$ 与 $\theta\in[0,1]$，有 $g(\theta\lambda_1+(1-\theta)\lambda_2,\ \theta\nu_1+(1-\theta)\nu_2)\ge\theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2)$。

    **已知**：$L(x,\lambda,\nu)=f(x)+\sum_{i\in I}\lambda_ic_i(x)+\sum_{i\in E}\nu_ic_i(x)$（定义 1.1），它关于 $(\lambda,\nu)$ 是仿射的；$g(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$（定义 2.1）。下面只用到这两条，**不用**到 $f$ 或 $c_i$ 的任何凸性——这正是本定理对非凸问题也成立的原因。

    **第一步：把 $L$ 关于 $(\lambda,\nu)$ 的仿射性写成等式。** 这一步是为了把“加权平均点处的值”与“两处的值”联系起来。固定 $x$，映射 $(\lambda,\nu)\mapsto L(x,\lambda,\nu)$ 是仿射映射，而仿射映射按定义就满足 $\ell(\theta u_1+(1-\theta)u_2)=\theta\ell(u_1)+(1-\theta)\ell(u_2)$，故

    $$L(x,\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)=\theta L(x,\lambda_1,\nu_1)+(1-\theta)L(x,\lambda_2,\nu_2).$$

    **第二步：用 $g\le L$ 把等式换成不等式。** 需要这一步是因为目标式的右端是 $g$ 而不是 $L$。由 $g$ 是下确界，对 $j=1,2$ 与一切 $x$ 有 $g(\lambda_j,\nu_j)\le L(x,\lambda_j,\nu_j)$；分别乘正数 $\theta$ 与 $1-\theta$ 后相加（不等式同向相加），再接第一步的等式，得

    $$L(x,\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)\ \ge\ \theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2)\qquad(\forall x).$$

    **第三步：对 $x$ 取下确界，把左端化成 $g$。** 上式的右端与 $x$ 无关，故它是左端关于 $x$ 的一个下界；而下确界是最大的下界，于是

    $$g(\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)=\inf_x L(x,\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)\ \ge\ \theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2).$$

    若某个 $g(\lambda_j,\nu_j)=-\infty$，右端为 $-\infty$，不等式自动成立；故上式在扩充实数范围内恒成立。

    **结论**：$g$ 是凹函数，因此对偶问题（定义 3.1）总是“极大化凹函数”的凸优化问题，与原问题凸不凸无关。$\square$

凹性是对偶方法的基础：无论原问题是否凸，对偶问题总是一个最大化凹函数的凸优化问题，可以用凸优化的全部工具处理。这也是把难解的原问题换成「可算下界」的代价之处——凹性只保证对偶问题是凸的，并不保证它等于原问题，二者的差就是定义 3.1 的对偶间隙。

## 3. 对偶问题与弱对偶

对偶函数给出的是原问题最优值的**下界**：每个对偶可行点都对应一个不大于 $p^*$ 的数。把这族下界中的最大者取出来，就得到对偶问题。

!!! abstract "定义 3.1（对偶问题与对偶间隙）"
    称

    $$\max_{\lambda\ge0,\ \nu\in\mathbb{R}^p}\ g(\lambda,\nu)=\max_{\lambda\ge0,\ \nu}\ \inf_{x\in\mathbb{R}^n}\ L(x,\lambda,\nu)$$

    为原问题的 **Lagrange 对偶问题**，其最优值记为 $q^*$（允许 $q^*=+\infty$）。称 $p^*-q^*\ge 0$ 为**对偶间隙**（duality gap）；若 $p^*=q^*$，称**强对偶**（strong duality）成立。

!!! abstract "定理 3.1（弱对偶原理）"
    对任意 $\lambda\ge0$ 与 $\nu\in\mathbb{R}^p$，有 $g(\lambda,\nu)\le p^*$；从而 $q^*\le p^*$，对偶间隙非负。该结论对凸问题与非凸问题一律成立。

??? note "证明"
    **要证**：$g(\lambda,\nu)\le p^*$ 对一切 $\lambda\ge0$、$\nu\in\mathbb{R}^p$ 成立；于是对 $(\lambda,\nu)$ 取上确界得 $q^*\le p^*$，对偶间隙非负。

    **已知**：可行域 $X=\{x:c_i(x)\le0\ (i\in I),\ c_i(x)=0\ (i\in E)\}$ 与 $p^*=\inf_{x\in X}f(x)$ 的定义；$L$ 的表达式（定义 1.1）；$g(\lambda,\nu)=\inf_{x\in\mathbb{R}^n}L(x,\lambda,\nu)$（定义 2.1）；约束 $\lambda_i\ge0$。

    **第一步：在可行点上把乘子项压成非正。** 这一步给出 $L(\tilde{x},\lambda,\nu)$ 与 $f(\tilde{x})$ 的大小关系，是全部论证的关键。对 $i\in I$，$\lambda_i\ge0$ 乘上 $c_i(\tilde{x})\le0$ 得 $\lambda_ic_i(\tilde{x})\le0$；对 $i\in E$，$c_i(\tilde{x})=0$ 故 $\nu_ic_i(\tilde{x})=0$。相加得

    $$L(\tilde{x},\lambda,\nu)=f(\tilde{x})+\sum_{i\in I}\lambda_ic_i(\tilde{x})+\sum_{i\in E}\nu_ic_i(\tilde{x})\ \le\ f(\tilde{x}).$$

    **第二步：用下确界的定义把 $g$ 压到 $L(\tilde{x},\lambda,\nu)$ 以下。** 这一步不需任何假设：$g$ 是对**全体** $x\in\mathbb{R}^n$ 取下确界，而 $\tilde{x}$ 只是其中一个点，故

    $$g(\lambda,\nu)=\inf_{x\in\mathbb{R}^n}L(x,\lambda,\nu)\ \le\ L(\tilde{x},\lambda,\nu).$$

    **第三步：串起来，并对可行点取下确界。** 两步合起来给出 $g(\lambda,\nu)\le f(\tilde{x})$，它对每个 $\tilde{x}\in X$ 都成立，即 $g(\lambda,\nu)$ 是数集 $\{f(\tilde{x}):\tilde{x}\in X\}$ 的下界；而 $p^*=\inf_{\tilde{x}\in X}f(\tilde{x})$ 是最大的下界，故 $g(\lambda,\nu)\le p^*$。若 $X=\varnothing$ 则 $p^*=+\infty$，不等式同样成立。最后对一切 $\lambda\ge0$、$\nu$ 取上确界，得 $q^*\le p^*$。

    **结论**：每个对偶可行点都给出最优值 $p^*$ 的一个下界，故 $p^*-q^*\ge0$；论证只用到 $\lambda_i\ge0$ 与可行性，所以对凸与非凸问题一律成立。$\square$

## 4. 对偶间隙与两种退化情形

弱对偶的价值在于它无条件成立：即便原问题非凸、可行域不连通，它仍给出一个可计算的下界，这正是松弛方法与分支定界的基础。把定理 3.1 反过来用，还立刻得到两个结论：

1. 若 $p^*=-\infty$（原问题可行但无界），则 $q^*\le p^*=-\infty$，对偶问题没有可行解；
2. 若 $q^*=+\infty$，则 $+\infty=q^*\le p^*$，于是 $p^*=+\infty$，原问题没有可行点。

也就是说，「一个有限的下界都写不出来」与「原问题不可行」是同一件事的两种说法。至于强对偶，它对一般问题通常不成立，对凸问题也需要附加的**约束品性条件**（constraint qualification condition）才能保证，这条主线见兄弟页[Slater 条件与鞍点](duality-strong.md)；间隙非零时，$p^*$ 与 $q^*$ 之间的距离就是需要额外条件才能消掉的那一段。

## 5. 几何解释

把约束的右端看成可以“松动”的量，对偶值就有一个直接的图形含义：它等于用某个斜率的超平面从下方托住“扰动后的可行图形”所能达到的最大高度。

!!! abstract "命题 5.1（对偶函数是扰动集合上的支撑函数）"
    设 $D$ 为 $f$ 与各 $c_i$ 的公共定义域，令

    $$A=\left\{(u,v,t)\in\mathbb{R}^m\times\mathbb{R}^p\times\mathbb{R}\ \middle|\ \exists x\in D,\ c_i(x)\le u_i\ (i\in I),\ Ax-b=v,\ f(x)\le t\right\}.$$

    则对任意 $\lambda\ge0$ 与 $\nu\in\mathbb{R}^p$，

    $$g(\lambda,\nu)=\inf_{(u,v,t)\in A}\left\{\lambda^Tu+\nu^Tv+t\right\}\ \le\ p^*.$$

??? note "证明"
    **要证**：$g(\lambda,\nu)$ 等于仿射函数 $(u,v,t)\mapsto\lambda^Tu+\nu^Tv+t$ 在扰动集 $A$ 上的下确界，且这个下确界不超过 $p^*$。

    **已知**：命题 5.1 中扰动集 $A$ 的定义（$A$ 既是集合名，也出现在 $Ax=b$ 中作为约束矩阵，按上下文区分）；$D$ 为 $f$ 与各 $c_i$ 的公共定义域；$g(\lambda,\nu)=\inf_{x}L(x,\lambda,\nu)$（定义 2.1）；$\lambda\ge0$；可行域 $X$ 与最优值 $p^*$ 的定义。

    **第一步：证“$\le$”，即 $\inf_A\{\lambda^Tu+\nu^Tv+t\}\le g(\lambda,\nu)$。** 思路是让每个 $x\in D$ 都对应 $A$ 中的一个点。设 $x\in D$，取 $u_i=c_i(x)$、$v=Ax-b$、$t=f(x)$（三组条件都取等号，故满足定义），则 $(u,v,t)\in A$ 且三项相加恰好是 $L(x,\lambda,\nu)$：

    $$\lambda^Tu+\nu^Tv+t=\lambda^Tc(x)+\nu^T(Ax-b)+f(x)=L(x,\lambda,\nu).$$

    于是 $\inf_{(u,v,t)\in A}\{\lambda^Tu+\nu^Tv+t\}\le\inf_{x\in D}L(x,\lambda,\nu)$。又若某个函数在 $x$ 处无定义（取值为 $+\infty$），则 $L(x,\lambda,\nu)=+\infty$，把这些点并入下确界不改变结果，故 $\inf_{x\in D}L(x,\lambda,\nu)=\inf_{x\in\mathbb{R}^n}L(x,\lambda,\nu)=g(\lambda,\nu)$。

    **第二步：证“$\ge$”，即 $A$ 中每个点都满足 $\lambda^Tu+\nu^Tv+t\ge g(\lambda,\nu)$。** 这一步要用 $\lambda\ge0$。任取 $(u,v,t)\in A$，按定义存在 $x\in D$ 使 $c_i(x)\le u_i\ (i\in I)$、$Ax-b=v$、$f(x)\le t$。由 $\lambda_i\ge0$ 得 $\lambda_iu_i\ge\lambda_ic_i(x)$，逐项比较即得

    $$\lambda^Tu+\nu^Tv+t\ \ge\ \lambda^Tc(x)+\nu^T(Ax-b)+f(x)=L(x,\lambda,\nu)\ \ge\ g(\lambda,\nu),$$

    最后一个不等号用的是“$g$ 是 $L$ 在全体 $x$ 上的下确界”。对 $A$ 中一切点取下确界得反向不等式，与第一步合并即为等号。

    **第三步：证 $\inf_A\{\lambda^Tu+\nu^Tv+t\}\le p^*$。** 这一步把扰动集与原问题接上。取任意可行点 $x\in X$（即 $c_i(x)\le0$、$Ax=b$），则 $u=0$、$v=0$、$t=f(x)$ 给出 $(0,0,f(x))\in A$，故 $\inf_{(u,v,t)\in A}\{\lambda^Tu+\nu^Tv+t\}\le f(x)$；对可行点取下确界即得 $\le p^*$（$X$ 为空时 $p^*=+\infty$，不等式自动成立）。

    **结论**：$g(\lambda,\nu)$ 是把超平面沿方向 $(-\lambda,-\nu,-1)$ 从下方推到接触扰动集 $A$ 时的高度，而弱对偶保证这个高度不超过 $p^*$。$\square$

几何上，$A$ 是约束右端被放松后的“可行图形”，$B=\{(0,0,s):s<p^*\}$ 是从原点正下方射出的一条射线。命题 5.1 说明：沿方向 $(-\lambda,-\nu,-1)$ 把一张超平面从下方推到恰好接触 $A$，它的高度就是对偶值 $g(\lambda,\nu)$，而弱对偶保证这个高度总不超过 $p^*$。对偶间隙因此有了图形含义：最优的支撑超平面够不到射线的顶点 $(0,0,p^*)$。兄弟页[Slater 条件与鞍点](duality-strong.md) 的强对偶证明正是此事的逆命题——用超平面分离定理把 $A$ 与 $B$ 分开，若所得分离超平面在 $t$ 方向有非零系数（$\mu>0$），除以 $\mu$ 归一化便得到一张高度恰为 $p^*$ 的支撑超平面，即强对偶成立。

## 例题

!!! example "例 1（最小范数解的 Lagrange 对偶）"
    设 $A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}$，$b=(2,1)^T$，求 $\min\{x^Tx:\ Ax=b\}$ 的对偶函数与对偶最优解，并验证强对偶。

??? note "解答"
    对等式约束取乘子 $\nu\in\mathbb{R}^2$，$L(x,\nu)=x^Tx+\nu^T(Ax-b)$。由一阶条件 $\nabla_xL=2x+A^T\nu=0$ 得 $x=-\tfrac12A^T\nu$，代回得

    $$g(\nu)=L\left(-\tfrac12A^T\nu,\nu\right)=-\tfrac14\nu^TAA^T\nu-b^T\nu,$$

    它是关于 $\nu$ 的凹二次函数。这里 $AA^T=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，令 $\nabla_\nu g=-\tfrac12AA^T\nu-b=0$，即 $AA^T\nu^*=-2b$，展开为 $2\nu_1+\nu_2=-4$、$\nu_1+2\nu_2=-2$，解得 $\nu^*=(-2,0)^T$。

    于是 $x^*=-\tfrac12A^T\nu^*=(1,0,1)^T$，它满足 $Ax^*=(2,1)^T=b$ 且 $x^{*T}x^*=2$；对偶值 $g(\nu^*)=-\tfrac14\cdot8-(-4)=2$。故 $p^*=q^*=2$，强对偶成立且对偶最优解可达。

    这个例子把§1–§3 的三步走完了：写 $L$ → 用一阶条件把 $x$ 消掉得到 $g$ → 解对偶问题，得到的 $g(\nu^*)$ 正好等于可行点 $x^*$ 的目标值，这正是定理 3.1 的下界被取等号的样子。

## 习题

1. 求范数逼近问题 $\min\{\|Ax-b\|:\ x\in\mathbb{R}^n\}$ 的对偶问题，其中 $\|\cdot\|_*$ 表示 $\|\cdot\|$ 的对偶范数。
2. 求带边界约束的线性规划 $\min\{c^Tx:\ Ax=b,\ -1\le x\le 1\}$ 的对偶问题（提示：把边界约束隐式化，即把 $-1\le x\le1$ 移入目标函数）。
3. 用弱对偶原理证明：若原问题可行但无界（$p^*=-\infty$），则对偶问题没有可行解；若对偶问题无界（$q^*=+\infty$），则原问题不可行。

??? note "习题答案"
    **1.** 引入 $y=Ax-b$，即 $\min_{x,y}\{\|y\|:\ y-Ax+b=0\}$，$L(x,y,\nu)=\|y\|+\nu^Ty-\nu^TAx+b^T\nu$。由 $\inf_y\{\|y\|+\nu^Ty\}$ 当 $\|\nu\|_*\le1$ 时为零、否则为 $-\infty$，且 $\inf_x\{-\nu^TAx\}$ 当 $A^T\nu=0$ 时为零，得 $g(\nu)=b^T\nu$（$A^T\nu=0$、$\|\nu\|_*\le1$）或 $-\infty$。故对偶问题为 $\max\{b^T\nu:\ A^T\nu=0,\ \|\nu\|_*\le1\}$。

    **2.** 令 $f_0(x)=c^Tx$（当 $-1\le x\le1$）或 $+\infty$（否则），问题化为 $\min\{f_0(x):\ Ax=b\}$，$L(x,\nu)=f_0(x)+\nu^T(Ax-b)$。在箱约束上极小 $\nu$ 的线性项：$\inf_{-1\le x\le1}(A^T\nu+c)^Tx=-\|A^T\nu+c\|_1$，故 $g(\nu)=-b^T\nu-\|A^T\nu+c\|_1$，对偶问题为 $\max\{-b^T\nu-\|A^T\nu+c\|_1\}$。

    **3.** 若 $p^*=-\infty$，则由定理 3.1，任一 $\lambda\ge0$、$\nu$ 都满足 $g(\lambda,\nu)\le p^*=-\infty$，不可能成立，故对偶问题无可行解。若 $q^*=+\infty$，则 $+\infty=q^*\le p^*$，故 $p^*=+\infty$，即原问题没有可行点。

## 相关页面

- 兄弟页：[Slater 条件与鞍点](duality-strong.md)（约束品性、Slater 强对偶定理、鞍点与强对偶的等价）
- 兄弟页：[互补松弛与敏感性](duality-sensitivity.md)（互补松弛、扰动问题、影子价格与次梯度）
- 上级：[对偶理论](duality.md)（本主题的入口与三页分工）
- 先修：[凸集](convex-sets.md)、[凸函数](convex-functions.md)
- 后续：[最优性条件](optimality.md)、[对偶算法](dual-algorithms.md)
- 本区索引：[最优化](./index.md)
