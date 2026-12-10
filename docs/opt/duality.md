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
    对偶函数 $g(\lambda,\nu)=\inf_{\boldsymbol{x}}L(\boldsymbol{x},\lambda,\nu)$ 在其定义域上恒为凹函数——不论原问题是否凸，也不论 $f$、$c_i$ 是否凸。

??? note "证明"
    **要证**：$g$ 在 $\operatorname{dom}g$ 上是凹函数，即对任意两个对偶可行点 $(\lambda_1,\nu_1)$、$(\lambda_2,\nu_2)$ 与 $\theta\in[0,1]$，有 $g(\theta\lambda_1+(1-\theta)\lambda_2,\ \theta\nu_1+(1-\theta)\nu_2)\ge\theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2)$。

    **已知**：$L(x,\lambda,\nu)=f(x)+\sum_{i\in I}\lambda_ic_i(x)+\sum_{i\in E}\nu_ic_i(x)$（定义 1.1），它关于 $(\lambda,\nu)$ 是仿射的；$g(\lambda,\nu)=\inf_x L(x,\lambda,\nu)$（定义 1.2）。下面只用到这两条，**不用**到 $f$ 或 $c_i$ 的任何凸性——这正是本定理对非凸问题也成立的原因。

    **第一步：把 $L$ 关于 $(\lambda,\nu)$ 的仿射性写成等式。** 这一步是为了把“加权平均点处的值”与“两处的值”联系起来。固定 $x$，映射 $(\lambda,\nu)\mapsto L(x,\lambda,\nu)$ 是仿射映射，而仿射映射按定义就满足 $\ell(\theta u_1+(1-\theta)u_2)=\theta\ell(u_1)+(1-\theta)\ell(u_2)$，故

    $$L(x,\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)=\theta L(x,\lambda_1,\nu_1)+(1-\theta)L(x,\lambda_2,\nu_2).$$

    **第二步：用 $g\le L$ 把等式换成不等式。** 需要这一步是因为目标式的右端是 $g$ 而不是 $L$。由 $g$ 是下确界，对 $j=1,2$ 与一切 $x$ 有 $g(\lambda_j,\nu_j)\le L(x,\lambda_j,\nu_j)$；分别乘正数 $\theta$ 与 $1-\theta$ 后相加（不等式同向相加），再接第一步的等式，得

    $$L(x,\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)\ \ge\ \theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2)\qquad(\forall x).$$

    **第三步：对 $x$ 取下确界，把左端化成 $g$。** 上式的右端与 $x$ 无关，故它是左端关于 $x$ 的一个下界；而下确界是最大的下界，于是

    $$g(\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)=\inf_x L(x,\theta\lambda_1+(1-\theta)\lambda_2,\theta\nu_1+(1-\theta)\nu_2)\ \ge\ \theta g(\lambda_1,\nu_1)+(1-\theta)g(\lambda_2,\nu_2).$$

    若某个 $g(\lambda_j,\nu_j)=-\infty$，右端为 $-\infty$，不等式自动成立；故上式在扩充实数范围内恒成立。

    **结论**：$g$ 是凹函数，因此对偶问题（定义 2.1）总是“极大化凹函数”的凸优化问题，与原问题凸不凸无关。$\square$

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
    **要证**：$g(\lambda,\nu)\le p^*$ 对一切 $\lambda\ge0$、$\nu\in\mathbb{R}^p$ 成立；于是对 $(\lambda,\nu)$ 取上确界得 $q^*\le p^*$，对偶间隙非负。

    **已知**：可行域 $X=\{x:c_i(x)\le0\ (i\in I),\ c_i(x)=0\ (i\in E)\}$ 与 $p^*=\inf_{x\in X}f(x)$ 的定义；$L$ 的表达式（定义 1.1）；$g(\lambda,\nu)=\inf_{x\in\mathbb{R}^n}L(x,\lambda,\nu)$（定义 1.2）；约束 $\lambda_i\ge0$。

    **第一步：在可行点上把乘子项压成非正。** 这一步给出 $L(\tilde{x},\lambda,\nu)$ 与 $f(\tilde{x})$ 的大小关系，是全部论证的关键。对 $i\in I$，$\lambda_i\ge0$ 乘上 $c_i(\tilde{x})\le0$ 得 $\lambda_ic_i(\tilde{x})\le0$；对 $i\in E$，$c_i(\tilde{x})=0$ 故 $\nu_ic_i(\tilde{x})=0$。相加得

    $$L(\tilde{x},\lambda,\nu)=f(\tilde{x})+\sum_{i\in I}\lambda_ic_i(\tilde{x})+\sum_{i\in E}\nu_ic_i(\tilde{x})\ \le\ f(\tilde{x}).$$

    **第二步：用下确界的定义把 $g$ 压到 $L(\tilde{x},\lambda,\nu)$ 以下。** 这一步不需任何假设：$g$ 是对**全体** $x\in\mathbb{R}^n$ 取下确界，而 $\tilde{x}$ 只是其中一个点，故

    $$g(\lambda,\nu)=\inf_{x\in\mathbb{R}^n}L(x,\lambda,\nu)\ \le\ L(\tilde{x},\lambda,\nu).$$

    **第三步：串起来，并对可行点取下确界。** 两步合起来给出 $g(\lambda,\nu)\le f(\tilde{x})$，它对每个 $\tilde{x}\in X$ 都成立，即 $g(\lambda,\nu)$ 是数集 $\{f(\tilde{x}):\tilde{x}\in X\}$ 的下界；而 $p^*=\inf_{\tilde{x}\in X}f(\tilde{x})$ 是最大的下界，故 $g(\lambda,\nu)\le p^*$。若 $X=\varnothing$ 则 $p^*=+\infty$，不等式同样成立。最后对一切 $\lambda\ge0$、$\nu$ 取上确界，得 $q^*\le p^*$。

    **结论**：每个对偶可行点都给出最优值 $p^*$ 的一个下界，故 $p^*-q^*\ge0$；论证只用到 $\lambda_i\ge0$ 与可行性，所以对凸与非凸问题一律成立。$\square$

弱对偶的价值在于它无条件成立：即便原问题非凸、可行域不连通，它仍给出一个可计算的下界，这正是松弛方法与分支定界的基础。反方向的两个结论同样由它立即得到：若 $p^*=-\infty$（原问题可行但无界），则 $q^*\le p^*=-\infty$，对偶问题没有可行解；若 $q^*=+\infty$，则 $+\infty=q^*\le p^*$，原问题不可行。至于强对偶，它对一般问题通常不成立，对凸问题也需要附加的**约束品性条件**（constraint qualification condition）才能保证，见第 4 节。

## 3. 几何解释

把约束的右端看成可以“松动”的量，对偶值就有一个直接的图形含义：它等于用某个斜率的超平面从下方托住“扰动后的可行图形”所能达到的最大高度。

!!! abstract "命题 3.1（对偶函数是扰动集合上的支撑函数）"
    设 $D$ 为 $f$ 与各 $c_i$ 的公共定义域，令

    $$A=\left\{(u,v,t)\in\mathbb{R}^m\times\mathbb{R}^p\times\mathbb{R}\ \middle|\ \exists x\in D,\ c_i(x)\le u_i\ (i\in I),\ Ax-b=v,\ f(x)\le t\right\}.$$

    则对任意 $\lambda\ge0$ 与 $\nu\in\mathbb{R}^p$，

    $$g(\lambda,\nu)=\inf_{(u,v,t)\in A}\left\{\lambda^Tu+\nu^Tv+t\right\}\ \le\ p^*.$$

??? note "证明"
    **要证**：$g(\lambda,\nu)$ 等于仿射函数 $(u,v,t)\mapsto\lambda^Tu+\nu^Tv+t$ 在扰动集 $A$ 上的下确界，且这个下确界不超过 $p^*$。

    **已知**：命题 3.1 中扰动集 $A$ 的定义（$A$ 既是集合名，也出现在 $Ax=b$ 中作为约束矩阵，按上下文区分）；$D$ 为 $f$ 与各 $c_i$ 的公共定义域；$g(\lambda,\nu)=\inf_{x}L(x,\lambda,\nu)$（定义 1.2）；$\lambda\ge0$；可行域 $X$ 与最优值 $p^*$ 的定义。

    **第一步：证“$\le$”，即 $\inf_A\{\lambda^Tu+\nu^Tv+t\}\le g(\lambda,\nu)$。** 思路是让每个 $x\in D$ 都对应 $A$ 中的一个点。设 $x\in D$，取 $u_i=c_i(x)$、$v=Ax-b$、$t=f(x)$（三组条件都取等号，故满足定义），则 $(u,v,t)\in A$ 且三项相加恰好是 $L(x,\lambda,\nu)$：

    $$\lambda^Tu+\nu^Tv+t=\lambda^Tc(x)+\nu^T(Ax-b)+f(x)=L(x,\lambda,\nu).$$

    于是 $\inf_{(u,v,t)\in A}\{\lambda^Tu+\nu^Tv+t\}\le\inf_{x\in D}L(x,\lambda,\nu)$。又若某个函数在 $x$ 处无定义（取值为 $+\infty$），则 $L(x,\lambda,\nu)=+\infty$，把这些点并入下确界不改变结果，故 $\inf_{x\in D}L(x,\lambda,\nu)=\inf_{x\in\mathbb{R}^n}L(x,\lambda,\nu)=g(\lambda,\nu)$。

    **第二步：证“$\ge$”，即 $A$ 中每个点都满足 $\lambda^Tu+\nu^Tv+t\ge g(\lambda,\nu)$。** 这一步要用 $\lambda\ge0$。任取 $(u,v,t)\in A$，按定义存在 $x\in D$ 使 $c_i(x)\le u_i\ (i\in I)$、$Ax-b=v$、$f(x)\le t$。由 $\lambda_i\ge0$ 得 $\lambda_iu_i\ge\lambda_ic_i(x)$，逐项比较即得

    $$\lambda^Tu+\nu^Tv+t\ \ge\ \lambda^Tc(x)+\nu^T(Ax-b)+f(x)=L(x,\lambda,\nu)\ \ge\ g(\lambda,\nu),$$

    最后一个不等号用的是“$g$ 是 $L$ 在全体 $x$ 上的下确界”。对 $A$ 中一切点取下确界得反向不等式，与第一步合并即为等号。

    **第三步：证 $\inf_A\{\lambda^Tu+\nu^Tv+t\}\le p^*$。** 这一步把扰动集与原问题接上。取任意可行点 $x\in X$（即 $c_i(x)\le0$、$Ax=b$），则 $u=0$、$v=0$、$t=f(x)$ 给出 $(0,0,f(x))\in A$，故 $\inf_{(u,v,t)\in A}\{\lambda^Tu+\nu^Tv+t\}\le f(x)$；对可行点取下确界即得 $\le p^*$（$X$ 为空时 $p^*=+\infty$，不等式自动成立）。

    **结论**：$g(\lambda,\nu)$ 是把超平面沿方向 $(-\lambda,-\nu,-1)$ 从下方推到接触扰动集 $A$ 时的高度，而弱对偶保证这个高度不超过 $p^*$。$\square$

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
    **要证**：Slater 条件下 $p^*=q^*$；且当 $q^*>-\infty$ 时存在对偶可行点 $(\lambda^*,\nu^*)$ 使 $g(\lambda^*,\nu^*)=p^*$。

    **已知**：分离超平面定理（[凸集](convex-sets.md) 定理 6.1）：两个不相交的凸集可被一张超平面分离——本页的两个集合只有相对内点，故用的是它的相对内部形式；命题 3.1 的扰动集 $A$ 与恒等式 $g(\lambda,\nu)=\inf_{(u,v,t)\in A}\{\lambda^Tu+\nu^Tv+t\}$；弱对偶（定理 2.1）；$f$ 与各 $c_i$ 凸，即问题凸；Slater 条件给出 $x_S\in\operatorname{int}D$ 满足 $c_i(x_S)<0$、$Ax_S=b$。为简化记号，设 $\operatorname{relint}D=\operatorname{int}D$、$A$ 行满秩、$p^*$ 有限。

    **第一步：构造两个不相交的凸集。** 取 $B=\{(0,0,s)\in\mathbb{R}^m\times\mathbb{R}^p\times\mathbb{R}:s<p^*\}$，即第三坐标轴上一段向下的半射线。先说明 $A$ 凸：设 $(u_j,v_j,t_j)\in A$ 由 $x_j\in D$ 实现（$j=1,2$），取 $x=\theta x_1+(1-\theta)x_2$，则由 $c_i$ 凸、$f$ 凸与 $A$ 的线性性，

    $$c_i(x)\le\theta c_i(x_1)+(1-\theta)c_i(x_2)\le\theta u_{1i}+(1-\theta)u_{2i},\quad Ax-b=\theta(Ax_1-b)+(1-\theta)(Ax_2-b),\quad f(x)\le\theta t_1+(1-\theta)t_2,$$

    故 $\theta(u_1,v_1,t_1)+(1-\theta)(u_2,v_2,t_2)$ 由同一个 $x$ 实现，仍属于 $A$。$B$ 显然凸（一条直线上的一段，对凸组合封闭）。再说明 $A\cap B=\varnothing$：若 $(0,0,t)\in A\cap B$，则存在 $x\in D$ 使 $c_i(x)\le0$、$Ax=b$、$f(x)\le t<p^*$，即 $x$ 可行而目标值小于最优值，矛盾。

    **第二步：分离，并把三个系数的符号定下来。** 由第一步与分离超平面定理，存在 $(\lambda,\nu,\mu)\ne0$ 与实数 $\alpha$ 使

    $$\lambda^Tu+\nu^Tv+\mu t\ge\alpha\ \ \big((u,v,t)\in A\big),\qquad \lambda^Tu+\nu^Tv+\mu t\le\alpha\ \ \big((u,v,t)\in B\big).$$

    下面三个符号的定法都用“某个集合在该方向上无界”。(i) $\mu\ge0$：$B$ 中的点形如 $(0,0,t)$ 而 $t$ 可取任意小于 $p^*$ 的值；若 $\mu<0$，令 $t\to-\infty$ 则左端 $\mu t\to+\infty$，与“$\le\alpha$”矛盾。(ii) $\lambda_i\ge0$：$A$ 对 $u_i$ 单调——若 $(u,v,t)$ 由 $x$ 实现，则把 $u_i$ 换成更大的值后同一个 $x$ 仍是实现者，故仍属 $A$；若某 $\lambda_i<0$，令 $u_i\to+\infty$ 则左端 $\to-\infty$，与“$\ge\alpha$”矛盾。(iii) $\mu p^*\le\alpha$：由分离不等式中关于 $B$ 的那一半，$\mu t\le\alpha$ 对一切 $t<p^*$ 成立，令 $t\uparrow p^*$ 即得。

    **第三步：$\mu>0$ 时归一化，得到强对偶与可达性。** 对任意 $x\in D$，向量 $(c(x),Ax-b,f(x))$ 按定义属于 $A$（三条要求都取等号），代入分离不等式，得 $\lambda^Tc(x)+\nu^T(Ax-b)+\mu f(x)\ge\alpha\ge\mu p^*$；两边除以正数 $\mu$，记 $\lambda^*=\lambda/\mu$、$\nu^*=\nu/\mu$，则 $\lambda^*\ge0$ 且

    $$L(x,\lambda^*,\nu^*)=f(x)+\lambda^{*T}c(x)+\nu^{*T}(Ax-b)\ \ge\ p^*\qquad(\forall x\in D),$$

    而 $x\notin D$ 时 $L(x,\lambda^*,\nu^*)=+\infty$，不等式自动成立，故 $g(\lambda^*,\nu^*)=\inf_x L(x,\lambda^*,\nu^*)\ge p^*$。另一方面弱对偶（定理 2.1）给出 $g(\lambda^*,\nu^*)\le p^*$，两式合并得 $g(\lambda^*,\nu^*)=p^*$。于是 $q^*\ge g(\lambda^*,\nu^*)=p^*$，再与弱对偶的 $q^*\le p^*$ 合并得 $p^*=q^*$；又 $p^*$ 有限，故 $q^*=p^*>-\infty$，定理第二句的条件自动满足，且 $(\lambda^*,\nu^*)$ 就是取到它的对偶可行点。

    **第四步：$\mu=0$ 时用 Slater 条件导出矛盾，故必有 $\mu>0$。** 由 $\mu=0$ 与 $\mu p^*\le\alpha$ 得 $\alpha\ge0$；把 $(c(x),Ax-b,f(x))\in A$ 代入第二步第一个不等式，并去掉乘零的 $\mu f(x)$，得

    $$\lambda^Tc(x)+\nu^T(Ax-b)\ \ge\ \alpha\ \ge\ 0\qquad(\forall x\in D).$$

    取 Slater 点 $x_S$：由 $Ax_S=b$ 代入上式得 $\lambda^Tc(x_S)\ge0$；另一方面 $c_i(x_S)<0$ 与 $\lambda_i\ge0$ 给出逐项 $\lambda_ic_i(x_S)\le0$，求和得 $\lambda^Tc(x_S)\le0$。两者推出 $\lambda^Tc(x_S)=0$，而每一项都 $\le0$，故 $\lambda_i=0\ (i\in I)$。此时上式化为

    $$\nu^T(Ax-b)\ \ge\ 0\qquad(\forall x\in D).$$

    又 $(\lambda,\nu,\mu)\ne0$ 而 $\lambda=0$、$\mu=0$，故 $\nu\ne0$；$A$ 行满秩等价于 $A^T$ 列满秩，故 $A^T\nu\ne0$。取 $e=-\epsilon A^T\nu$（$\epsilon>0$），则 $Ae=-\epsilon AA^T\nu$，从而

    $$\nu^T\big(A(x_S+e)-b\big)=\nu^T(Ax_S-b)-\epsilon\|A^T\nu\|_2^2=-\epsilon\|A^T\nu\|_2^2<0.$$

    而 $x_S\in\operatorname{int}D$，故 $\epsilon$ 充分小时 $x_S+e\in D$，这与 $\nu^T(Ax-b)\ge0$ 对一切 $x\in D$ 成立矛盾。故 $\mu>0$。

    **结论**：Slater 条件的作用是排除 $\mu=0$；$\mu>0$ 时归一化的分离超平面就是高度恰为 $p^*$ 的支撑超平面，故强对偶成立且对偶最优值可达。$\square$

证明的关键是 Slater 条件保证 $\mu\neq0$：正是严格可行的 $x_S$ 排除了 $\mu=0$ 的分支。反过来，Slater 条件不满足时，即使凸问题有全局最优解，也可能不存在任何乘子使 KKT 条件成立。例如

$$\min_{x}\ x\qquad \text{s.t.}\ \ x^2\le0$$

的唯一可行点是 $x=0$，而此处 $\nabla c(0)=0$，稳定性条件 $\nabla f(0)+\lambda\nabla c(0)=1$ 无法取零，故 $x=0$ 处不存在 Lagrange 乘子。

## 5. 鞍点刻画

对偶关系还可以用“零和博弈的平衡点”来刻画。若点 $(x^*,\lambda^*,\nu^*)$ 使 $L$ 关于 $x$ 取极小、关于 $(\lambda,\nu)$ 取极大，就称它为 $L$ 的**鞍点**（saddle point）。下面的定理说明：鞍点、强对偶、原问题与对偶问题同时取到最优，三者是一回事。

!!! abstract "定理 5.1（鞍点与强对偶的等价）"
    设 $x^*\in X$，$\lambda^*\ge0$，$\nu^*\in\mathbb{R}^p$。则以下两条等价：

    (i) 对一切 $x\in\mathbb{R}^n$、$\lambda\ge0$、$\nu\in\mathbb{R}^p$，有 $L(x^*,\lambda,\nu)\le L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*)$；

    (ii) $x^*$ 与 $(\lambda^*,\nu^*)$ 分别是原问题与对偶问题的最优解，且强对偶成立 $p^*=q^*$。

??? note "证明"
    **要证**：两条断言等价：(i) $L(x^*,\lambda,\nu)\le L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*)$ 对一切 $x\in\mathbb{R}^n$、$\lambda\ge0$、$\nu\in\mathbb{R}^p$ 成立；(ii) $x^*$ 与 $(\lambda^*,\nu^*)$ 分别是原问题与对偶问题的最优解，且 $p^*=q^*$。

    **已知**：$x^*\in X$、$\lambda^*\ge0$、$\nu^*\in\mathbb{R}^p$；$g$ 与 $q^*$ 的定义（定义 1.2、定义 2.1）；弱对偶 $q^*\le p^*$（定理 2.1）。两个方向都要用同一件事：$x^*$ 可行时乘子项非正。

    **第一步（(i) ⇒ (ii)：右半不等式给出极小点）。** (i) 的右半正是 $L(x^*,\lambda^*,\nu^*)\le L(x,\lambda^*,\nu^*)$ 对一切 $x\in\mathbb{R}^n$ 成立，即 $x^*$ 取到了 $L(\cdot,\lambda^*,\nu^*)$ 的下确界，故

    $$g(\lambda^*,\nu^*)=\inf_x L(x,\lambda^*,\nu^*)=L(x^*,\lambda^*,\nu^*).$$

    **第二步（(i) ⇒ (ii)：左半不等式给出可行性）。** 左半写成显式形式（注意 $\nu$ 无符号限制，可正可负）：

    $$L(x^*,\lambda,\nu)=f(x^*)+\sum_{i\in I}\lambda_i c_i(x^*)+\nu^T(Ax^*-b)\ \le\ L(x^*,\lambda^*,\nu^*)\qquad(\forall\lambda\ge0,\ \forall\nu).$$

    右端是与 $\lambda,\nu$ 无关的实数，故左端必须有上界。若某个 $c_i(x^*)>0$，令对应 $\lambda_i\to+\infty$ 则左端 $\to+\infty$，矛盾；若 $Ax^*-b\ne0$，取 $\nu=s(Ax^*-b)$，左端含 $s\|Ax^*-b\|_2^2\to+\infty$（$s\to+\infty$），同样矛盾。故 $x^*\in X$。

    **第三步（(i) ⇒ (ii)：算出 $f(x^*)=L(x^*,\lambda^*,\nu^*)$）。** 由可行性（$c_i(x^*)\le0$、$\lambda^*\ge0$、$Ax^*=b$），上侧 $L(x^*,\lambda^*,\nu^*)=f(x^*)+\sum_i\lambda_i^*c_i(x^*)\le f(x^*)$；反向取自左半在 $(\lambda,\nu)=(0,0)$ 处的取值 $f(x^*)=L(x^*,0,0)\le L(x^*,\lambda^*,\nu^*)$。两式合并得 $f(x^*)=L(x^*,\lambda^*,\nu^*)$。

    **第四步（(i) ⇒ (ii)：串成一条链，两端夹住）。** $x^*$ 可行给出 $p^*\le f(x^*)$；第一步给出 $f(x^*)=g(\lambda^*,\nu^*)$；上确界的定义给出 $g(\lambda^*,\nu^*)\le q^*$；弱对偶（定理 2.1）给出 $q^*\le p^*$。合起来

    $$p^*\ \le\ f(x^*)=g(\lambda^*,\nu^*)\ \le\ q^*\ \le\ p^*,$$

    首尾相等，故四个量全部相等，对偶间隙为零，(ii) 成立。

    **第五步（(ii) ⇒ (i)：右侧不等式）。** 由 $g(\lambda^*,\nu^*)=p^*$ 与下确界的含义，$L(x,\lambda^*,\nu^*)\ge p^*$ 对一切 $x$ 成立；另一方面可行性给出 $L(x^*,\lambda^*,\nu^*)=f(x^*)+\sum_i\lambda_i^*c_i(x^*)\le f(x^*)=p^*$。两式比较得 $L(x^*,\lambda^*,\nu^*)=p^*$，于是 $L(x,\lambda^*,\nu^*)\ge L(x^*,\lambda^*,\nu^*)$。

    **第六步（(ii) ⇒ (i)：左侧不等式）。** 对任意 $\lambda\ge0$ 与 $\nu$，用 $x^*$ 可行（$c_i(x^*)\le0$、$Ax^*=b$）把乘子项压成非正：

    $$L(x^*,\lambda,\nu)=f(x^*)+\sum_{i\in I}\lambda_i c_i(x^*)+\nu^T(Ax^*-b)=f(x^*)+\sum_{i\in I}\lambda_i c_i(x^*)\ \le\ f(x^*)=L(x^*,\lambda^*,\nu^*).$$

    **结论**：两个方向合起来给出 (i) $\iff$ (ii)，即鞍点、两端同时最优、强对偶三者是同一件事。$\square$

鞍点刻画把强对偶翻译成一个无约束的极小极大问题：$x^*$ 使 $L(\cdot,\lambda^*,\nu^*)$ 取极小，$(\lambda^*,\nu^*)$ 使 $L(x^*,\cdot,\cdot)$ 取极大，因而 $L(x^*,\lambda^*,\nu^*)$ 同时是两侧的最优值。这正是[对偶算法](dual-algorithms.md) 的出发点：交替地对 $x$ 做极小、对 $(\lambda,\nu)$ 做极大，把带约束问题拆成两个容易求解的子问题；[增广拉格朗日函数法](alm.md) 则在 $L$ 上再加一项二次罚，改善对偶问题的条件数。

## 6. 互补松弛与敏感性

强对偶成立时，原最优解与对偶最优解之间还有逐坐标的对应关系：每个不等式约束要么取等号，要么乘子为零。同时，乘子刻画了最优值对约束右端的敏感程度，这正是经济学与工程中“影子价格”的来源。

!!! abstract "定理 6.1（互补松弛与敏感性）"
    设强对偶成立（$p^*=q^*$），$x^*\in X$ 与 $(\lambda^*,\nu^*)$ 分别是原问题与对偶问题的最优解。则

    (1) **互补松弛**（complementary slackness）：$\lambda_i^*c_i(x^*)=0$ 对一切 $i\in I$ 成立；

    (2) **敏感性**（sensitivity）：把约束改为 $c_i(x)\le u_i\ (i\in I)$ 与 $c_i(x)=v_i\ (i\in E)$，相应问题的最优值记作 $p^*(u,v)$，则对一切 $u\in\mathbb{R}^{|I|}$、$v\in\mathbb{R}^{|E|}$，

    $$p^*(u,v)\ \ge\ p^*-\sum_{i\in I}\lambda_i^*u_i-\sum_{j\in E}\nu_j^*v_j.$$

??? note "证明"
    **要证**：(1) 每个 $i\in I$ 都有 $\lambda_i^*c_i(x^*)=0$；(2) 扰动问题的最优值满足 $p^*(u,v)\ge p^*-\lambda^{*T}u-\nu^{*T}v$ 对一切 $(u,v)\in\mathbb{R}^m\times\mathbb{R}^p$ 成立。

    **已知**：强对偶 $p^*=q^*$；$x^*$ 可行、$(\lambda^*,\nu^*)$ 对偶可行且最优，故 $g(\lambda^*,\nu^*)=q^*=p^*$（定义 2.1）；$g(\lambda,\nu)\le L(x,\lambda,\nu)$ 恒成立（定义 1.2）；弱对偶（定理 2.1）。

    **第一步：用 $L(x^*,\lambda^*,\nu^*)$ 从两侧夹住 $f(x^*)$。** 这一步的目的是把“最优”与“可行”两个条件拼成一个等式。上侧：$x^*$ 可行与 $\lambda^*\ge0$ 给出 $\lambda_i^*c_i(x^*)\le0$、$\nu^{*T}(Ax^*-b)=0$（$Ax^*=b$），故

    $$L(x^*,\lambda^*,\nu^*)=f(x^*)+\sum_{i\in I}\lambda_i^*c_i(x^*)\ \le\ f(x^*).$$

    下侧：$g$ 是 $L$ 关于 $x$ 的下确界，故 $L(x^*,\lambda^*,\nu^*)\ge g(\lambda^*,\nu^*)$；而对偶最优给出 $g(\lambda^*,\nu^*)=q^*=p^*=f(x^*)$，所以 $L(x^*,\lambda^*,\nu^*)\ge f(x^*)$。两式合并得 $L(x^*,\lambda^*,\nu^*)=f(x^*)$，即

    $$\sum_{i\in I}\lambda_i^*c_i(x^*)=0.$$

    **第二步：由和式为零推出逐项为零。** 和式共有 $|I|$ 项，每一项 $\lambda_i^*c_i(x^*)\le0$（非负乘子乘非正数）。有限个非正数之和若为零，则每个都必须是零——否则和严格小于零，故 $\lambda_i^*c_i(x^*)=0$，即 (1)。

    **第三步：写出扰动问题的对偶函数。** 这一步是为了使用弱对偶做准备。扰动问题把约束换成 $c_i(x)\le u_i$ 与 $Ax-b=v$，其 Lagrange 函数逐项展开为

    $$L_{u,v}(x,\lambda,\nu)=f(x)+\sum_i\lambda_i\left(c_i(x)-u_i\right)+\sum_i\nu_i\left((Ax-b)_i-v_i\right)=L(x,\lambda,\nu)-\lambda^Tu-\nu^Tv.$$

    其中后两项正好是 $-\lambda^Tu$ 与 $-\nu^Tv$，与 $x$ 无关；对 $x$ 取下确界得 $g_{u,v}(\lambda,\nu)=g(\lambda,\nu)-\lambda^Tu-\nu^Tv$。

    **第四步：在扰动问题上用弱对偶。** $(\lambda^*,\nu^*)$ 对扰动问题仍是对偶可行的：$\lambda^*\ge0$，且 $g_{u,v}(\lambda^*,\nu^*)=p^*-\lambda^{*T}u-\nu^{*T}v>-\infty$。把定理 2.1 用于扰动问题（原问题换成 $(u,v)$ 参数化的这一族），得

    $$p^*(u,v)\ \ge\ g_{u,v}(\lambda^*,\nu^*)=g(\lambda^*,\nu^*)-\lambda^{*T}u-\nu^{*T}v=p^*-\lambda^{*T}u-\nu^{*T}v,$$

    即 (2)。

    **结论**：强对偶下“紧约束的乘子可以非零、不紧约束的乘子必为零”，且最优乘子给出扰动最优值的一阶下界（影子价格）。$\square$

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
