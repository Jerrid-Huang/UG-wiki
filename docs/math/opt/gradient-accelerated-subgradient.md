# 次梯度法与投影梯度法

梯度下降要求目标函数可微，但 $\ell_1$ 极小化、基追踪与矩阵补全的目标在最优点附近往往不可微；带约束的问题还要求每一步落在可行域内。

本页回答两件事：$\boldsymbol{0}\in\partial f(\boldsymbol{x})$ 如何取代“梯度为零”，以及给定闭凸约束 $C$ 后如何用投影把梯度步拉回可行域。

次梯度法结构极简，只有 $\mathcal{O}(1/\sqrt{k})$ 的速率；投影的非扩张性使投影梯度法的分析与无约束梯度法平行。这两条结论分别落在第 3 节的速率定理与第 5 节的收敛分析。

!!! tip "前置与后续"
    前置：[梯度下降法](gradient-descent.md) 的步长与线性收敛、[凸函数](convex-functions.md) 的一阶条件与仿射下界、[保凸运算与分离超平面](convex-sets-operations.md) 的支撑超平面定理、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md) 的内积与 2 范数。
    后续：[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 把投影推广为邻近算子并把速率提高到 $\mathcal{O}(1/k)$；[重球法与 Nesterov 加速](gradient-accelerated-momentum.md) 则在光滑情形达到 $\mathcal{O}(1/k^2)$。全区的阅读顺序见[最优化](index.md)。

## 1. 非光滑优化与次梯度

可微凸函数的一阶等价条件是 $f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$，即一阶近似是全局面下界。非光滑时这个下界仍然成立，只是“斜率”不唯一。以 $f(x)=|x|$ 为例，$x=0$ 处左右导数为 $-1$ 与 $1$，而对任意 $g\in[-1,1]$ 都有 $|y|\ge gy$：这些 $g$ 都充当“斜率”。

!!! abstract "定义 1.1（次梯度与次微分）"
    设 $f:\mathbb{R}^n\to\mathbb{R}\cup\{+\infty\}$ 为适当凸函数（至少在一个点有限），$\boldsymbol{x}\in\operatorname{dom} f$（即 $f(\boldsymbol{x})$ 有限）。若 $\boldsymbol{g}\in\mathbb{R}^n$ 满足

    $$f(\boldsymbol{y})\ge f(\boldsymbol{x})+\boldsymbol{g}^{\top}(\boldsymbol{y}-\boldsymbol{x}),\qquad \forall \boldsymbol{y}\in\operatorname{dom} f,$$

    则称 $\boldsymbol{g}$ 为 $f$ 在 $\boldsymbol{x}$ 处的一个**次梯度**（subgradient），全体次梯度的集合 $\partial f(\boldsymbol{x})$ 称为 $f$ 在 $\boldsymbol{x}$ 处的**次微分**（subdifferential）。

次微分是集合，次梯度是其中的元素；$f$ 在 $\boldsymbol{x}$ 处可微时 $\partial f(\boldsymbol{x})=\{\nabla f(\boldsymbol{x})\}$。两个标准例子：$f(x)=|x|$ 在 $x\ne0$ 处 $\partial f(x)=\{\operatorname{sgn}x\}$、在 $x=0$ 处 $\partial f(0)=[-1,1]$；$f(\boldsymbol{x})=\|\boldsymbol{x}\|_2$ 在 $\boldsymbol{x}\ne\boldsymbol{0}$ 处 $\partial f(\boldsymbol{x})=\{\boldsymbol{x}/\|\boldsymbol{x}\|_2\}$、在 $\boldsymbol{x}=\boldsymbol{0}$ 处 $\partial f(\boldsymbol{0})=\{\boldsymbol{g}:\|\boldsymbol{g}\|_2\le1\}$。

次微分可能为空（定义域的边界点处），也可能无界；下面的存在性定理给出内点处非空的条件。

!!! abstract "定理 1.1（次梯度的存在性与最优性条件）"
    设 $f$ 为适当凸函数。则：

    1. 若 $\boldsymbol{x}$ 是 $\operatorname{dom} f$ 的内点，则 $\partial f(\boldsymbol{x})\ne\varnothing$；

    2. $\boldsymbol{x}^*$ 是 $f$ 的全局极小点，当且仅当 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$。

??? note "证明"
    **要证**：内点处次梯度存在；且 $\boldsymbol{x}^*$ 全局极小当且仅当 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$。

    **已知**：$\operatorname{epi} f=\{(\boldsymbol{y},t):t\ge f(\boldsymbol{y})\}$ 是凸集；[保凸运算与分离超平面](convex-sets-operations.md) 定理 5.3（凸集的每个边界点处存在非零法向量的支撑超平面）；定义 1.1 的次梯度不等式。

    **第一步（确认 $(\boldsymbol{x},f(\boldsymbol{x}))$ 在 $\operatorname{epi} f$ 的边界上）**：对任意 $t<f(\boldsymbol{x})$，由定义有 $(\boldsymbol{x},t)\notin\operatorname{epi} f$；而 $(\boldsymbol{x},f(\boldsymbol{x}))\in\operatorname{epi} f$。故 $(\boldsymbol{x},f(\boldsymbol{x}))$ 是边界点，存在 $(\boldsymbol{a},b)\ne\boldsymbol{0}$ 使

    $$\boldsymbol{a}^{\top}(\boldsymbol{y}-\boldsymbol{x})+b\bigl(t-f(\boldsymbol{x})\bigr)\le0,\qquad \forall(\boldsymbol{y},t)\in\operatorname{epi} f.$$

    **第二步（先得到 $b\le0$，再排除 $b=0$）**：取 $\boldsymbol{y}=\boldsymbol{x}$、$t\ge f(\boldsymbol{x})$，上式给出 $b(t-f(\boldsymbol{x}))\le0$，故 $b\le0$。若 $b=0$，则 $\boldsymbol{a}\ne\boldsymbol{0}$；由 $\boldsymbol{x}$ 是内点，取小 $\epsilon>0$ 使 $\boldsymbol{x}+\epsilon\boldsymbol{a}\in\operatorname{dom} f$，再取 $(\boldsymbol{y},t)=(\boldsymbol{x}+\epsilon\boldsymbol{a},f(\boldsymbol{x}+\epsilon\boldsymbol{a}))$，得 $\epsilon\|\boldsymbol{a}\|_2^2\le0$，与 $\boldsymbol{a}\ne\boldsymbol{0}$ 矛盾。故 $b<0$。

    **第三步（归一化得到次梯度）**：令 $\boldsymbol{g}=\boldsymbol{a}/|b|$。对任意 $\boldsymbol{y}\in\operatorname{dom} f$ 取 $t=f(\boldsymbol{y})$，两端除以 $|b|>0$ 得

    $$\boldsymbol{g}^{\top}(\boldsymbol{y}-\boldsymbol{x})\le f(\boldsymbol{y})-f(\boldsymbol{x}),$$

    即 $\boldsymbol{g}\in\partial f(\boldsymbol{x})$，故内点处 $\partial f(\boldsymbol{x})\ne\varnothing$。

    **第四步（最优性条件与极小性逐字等价）**：在定义 1.1 中取 $\boldsymbol{g}=\boldsymbol{0}$，条件成为对一切 $\boldsymbol{y}\in\operatorname{dom} f$ 有 $f(\boldsymbol{y})\ge f(\boldsymbol{x}^*)$，这正是 $\boldsymbol{x}^*$ 为全局极小点。

    **结论**：内点处次梯度必存在，且 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$ 与全局极小性等价。$\square$

定理 1.1 把“梯度为零”换成“零属于次微分”，这是非光滑最优性理论的起点。

它也说明非光滑时不能照搬梯度下降：在 $f(u,v)=\frac12u^2+(1+|v|)^2$ 上，精确线搜索的梯度法从 $(2+2|\delta|,\delta)$ 出发的点列趋于 $(2,0)$，而 $\partial f(2,0)=\{2\}\times[-2,2]$ 不含零，故收敛到的是非稳定点。

## 2. 次梯度算法

把梯度换成次梯度，就得到次梯度法。它的迭代只用到经过点处的某一个次梯度，因此不需要可微性；代价是每步的“下降方向”不再一定与函数值下降挂钩，步长必须另行控制。

!!! abstract "定义 2.1（次梯度法）"
    设 $f$ 为凸函数，$\boldsymbol{x}^0\in\operatorname{dom} f$，且沿迭代 $\partial f(\boldsymbol{x}^k)\ne\varnothing$。取 $\boldsymbol{g}_k\in\partial f(\boldsymbol{x}^k)$ 与步长 $\alpha_k>0$，**次梯度法**（subgradient method）的迭代格式为

    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\boldsymbol{g}_k.$$

    步长有四种常见取法：固定步长 $\alpha_k\equiv\alpha$；固定位移（$\alpha_k\|\boldsymbol{g}_k\|_2$ 为常数）；消失步长（$\alpha_k\to0$ 且 $\sum_k\alpha_k=+\infty$）；由线搜索确定。

固定步长能在给定步数 $N\ge1$ 下选到与 $N$ 匹配的常数，见下一节的速率定理；其余三种步长分别对应“次梯度范数可估计”“没有先验的范数上界”“有函数值信息”三种情形。

本页只对固定步长证明速率。

## 3. 次梯度法的 $\mathcal{O}(1/\sqrt{k})$ 收敛率

固定步长下，函数值的下降量由次梯度范数上界与初始距离控制。下面选一个依赖于总步数 $N$ 的步长，给出 $N$ 步内的最优函数值界。

!!! abstract "定理 3.1（次梯度法的 $\mathcal{O}(1/\sqrt{k})$ 收敛率）"
    设 $f$ 为适当凸函数，极小点 $\boldsymbol{x}^*$ 存在，$f^*=f(\boldsymbol{x}^*)$；$\boldsymbol{x}^0\in\operatorname{dom} f$，$R=\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2>0$；沿迭代 $\boldsymbol{g}_k\in\partial f(\boldsymbol{x}^k)$ 且 $\|\boldsymbol{g}_k\|_2\le G$（$G>0$，$k=0,\dots,N-1$）。给定步数 $N\ge1$，取固定步长 $\alpha_k\equiv\alpha=R/(G\sqrt N)$，则由定义 2.1 生成的点满足

    $$f(\bar{\boldsymbol{x}}^N)-f^*\le\frac{RG}{\sqrt N},\qquad \bar{\boldsymbol{x}}^N=\arg\min_{0\le k\le N-1}f(\boldsymbol{x}^k).$$

??? note "证明"
    **要证**：步长取 $\alpha=R/(G\sqrt N)$ 时，前 $N$ 步中函数值最小的点满足 $f(\bar{\boldsymbol{x}}^N)-f^*\le RG/\sqrt N$。

    **已知**：$f$ 凸、极小点在 $\boldsymbol{x}^*$ 处取到；$R=\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$、$\|\boldsymbol{g}_k\|_2\le G$、$\alpha=R/(G\sqrt N)$；定义 1.1 取 $\boldsymbol{y}=\boldsymbol{x}^*$ 得 $\langle\boldsymbol{g}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle\ge f(\boldsymbol{x}^k)-f^*$。

    **第一步（展开距离平方）**：由 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=\boldsymbol{x}^k-\boldsymbol{x}^*-\alpha\boldsymbol{g}_k$，

    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2=\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-2\alpha\langle\boldsymbol{g}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle+\alpha^2\|\boldsymbol{g}_k\|_2^2.$$

    **第二步（用凸性把内积换成函数值差，再用梯度上界）**：这一步是唯一用到凸性的地方，得到

    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-2\alpha\bigl(f(\boldsymbol{x}^k)-f^*\bigr)+\alpha^2G^2.$$

    **第三步（对 $k$ 求和，中间项相消）**：把 $k=0,\dots,N-1$ 的 $N$ 个式子相加，相邻的距离平方相消，只剩初值与非负的 $-\|\boldsymbol{x}^N-\boldsymbol{x}^*\|_2^2$：

    $$2\alpha\sum_{k=0}^{N-1}\bigl(f(\boldsymbol{x}^k)-f^*\bigr)\le R^2+\alpha^2G^2N.$$

    **第四步（代入步长，再用最小值不超过平均值）**：两端除以 $2\alpha N$，得

    $$\frac1N\sum_{k=0}^{N-1}\bigl(f(\boldsymbol{x}^k)-f^*\bigr)\le\frac{R^2}{2\alpha N}+\frac{\alpha G^2}{2}=\frac{RG}{\sqrt N}.$$

    $\bar{\boldsymbol{x}}^N$ 的函数值是这 $N$ 个点中最小的，故不超过算术平均，结论成立。

    **结论**：次梯度法以 $\mathcal{O}(1/\sqrt N)$ 收敛；界中的常数 $RG$ 含初始距离与梯度上界。$\square$

次梯度法结构极简，能处理一般不可微凸函数；代价是速率只有 $\mathcal{O}(1/\sqrt{k})$，常数含梯度上界 $G$。又因为 $\|\boldsymbol{g}_k\|_2$ 与到最优点的距离没有直接关系，它没有可靠的停机准则。

若要求 $f(\bar{\boldsymbol{x}}^N)-f^*\le\epsilon$，定理 3.1 给出 $N\ge(RG/\epsilon)^2$；$G$ 增大十倍，步数上界增大一百倍。

## 4. 投影与投影梯度法

约束问题 $\min_{\boldsymbol{x}\in C}f(\boldsymbol{x})$（$C$ 闭凸）的迭代点必须留在 $C$ 内，且约束最优点处的梯度一般不再为零。投影把一次无约束梯度步拉回 $C$，既保证可行性，也把误差递推保留下来。

!!! abstract "定义 4.1（投影与投影梯度法）"
    设 $C\subseteq\mathbb{R}^n$ 非空闭凸。点 $\boldsymbol{x}$ 到 $C$ 的**投影**（projection）为

    $$\operatorname{Proj}_C(\boldsymbol{x})=\arg\min_{\boldsymbol{z}\in C}\frac12\|\boldsymbol{z}-\boldsymbol{x}\|_2^2.$$

    给定步长 $\alpha_k>0$，**投影梯度法**（projected gradient method）的迭代格式为

    $$\boldsymbol{x}^{k+1}=\operatorname{Proj}_C\bigl(\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)\bigr).$$

非空闭凸性保证投影存在且唯一：目标函数严格凸且在 $C$ 上强制增长。

投影还有下面的非扩张性，它是整个收敛分析的支点。

!!! abstract "定理 4.1（投影的非扩张性）"
    设 $C\subseteq\mathbb{R}^n$ 非空闭凸，则对任意 $\boldsymbol{x},\boldsymbol{y}\in\mathbb{R}^n$，

    $$\|\operatorname{Proj}_C(\boldsymbol{x})-\operatorname{Proj}_C(\boldsymbol{y})\|_2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2.$$

??? note "证明"
    **要证**：$\|\boldsymbol{u}-\boldsymbol{v}\|_2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$，其中 $\boldsymbol{u}=\operatorname{Proj}_C(\boldsymbol{x})$、$\boldsymbol{v}=\operatorname{Proj}_C(\boldsymbol{y})$。

    **已知**：$C$ 非空闭凸；$\boldsymbol{u}$ 是 $g(\boldsymbol{z})=\frac12\|\boldsymbol{z}-\boldsymbol{x}\|_2^2$ 在 $C$ 上的极小点，该问题的一阶条件是 $(\boldsymbol{z}-\boldsymbol{u})^{\top}\nabla g(\boldsymbol{u})\ge0$ 对一切 $\boldsymbol{z}\in C$ 成立。

    **第一步（把“$\boldsymbol{u}$ 是投影”写成变分不等式）**：$\nabla g(\boldsymbol{u})=\boldsymbol{u}-\boldsymbol{x}$，代入一阶条件得

    $$(\boldsymbol{z}-\boldsymbol{u})^{\top}(\boldsymbol{u}-\boldsymbol{x})\ge0,\qquad \forall \boldsymbol{z}\in C.$$

    即 $(\boldsymbol{x}-\boldsymbol{u})^{\top}(\boldsymbol{z}-\boldsymbol{u})\le0$；同理 $(\boldsymbol{y}-\boldsymbol{v})^{\top}(\boldsymbol{z}-\boldsymbol{v})\le0$ 对一切 $\boldsymbol{z}\in C$ 成立。

    **第二步（分别取 $\boldsymbol{z}=\boldsymbol{v}$ 与 $\boldsymbol{z}=\boldsymbol{u}$ 并相加）**：两式相加后整理得

    $$\|\boldsymbol{u}-\boldsymbol{v}\|_2^2\le(\boldsymbol{x}-\boldsymbol{y})^{\top}(\boldsymbol{u}-\boldsymbol{v}).$$

    再用 Cauchy–Schwarz 不等式（[常见凸集与范数](convex-sets-common.md) 定理 1.1），

    $$\|\boldsymbol{u}-\boldsymbol{v}\|_2^2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2\|\boldsymbol{u}-\boldsymbol{v}\|_2.$$

    **第三步（约去 $\|\boldsymbol{u}-\boldsymbol{v}\|_2$）**：若 $\|\boldsymbol{u}-\boldsymbol{v}\|_2>0$，两端同除以它即得结论；若 $\|\boldsymbol{u}-\boldsymbol{v}\|_2=0$，结论化为 $0\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$，由范数非负成立。

    **结论**：投影是 $1$-Lipschitz 映射。$\square$

投影不放大距离，因此每步投影后的误差不超过“先走梯度步、不做投影”的误差。第 5 节把它写成递推，并给出常用约束下的投影公式。

## 5. 投影梯度法的收敛性与常用投影

设 $\boldsymbol{x}^*$ 是约束问题 $\min_{\boldsymbol{x}\in C}f(\boldsymbol{x})$ 的解（$C$ 非空闭凸）。由 $\operatorname{Proj}_C(\boldsymbol{x}^*)=\boldsymbol{x}^*$ 与定理 4.1，对任意步长 $\alpha_k>0$，

$$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2=\|\operatorname{Proj}_C(\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k))-\operatorname{Proj}_C(\boldsymbol{x}^*)\|_2\le\|\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)-\boldsymbol{x}^*\|_2.$$

右端与无约束梯度法的误差递推形式相同，投影只通过 $\operatorname{Proj}_C(\boldsymbol{x}^*)=\boldsymbol{x}^*$ 与非扩张性进入分析。设 $f$ 为 $\mu$-强凸且 $L$-光滑，即存在 $\mu,L>0$ 使对一切 $\boldsymbol{x},\boldsymbol{y}$ 有

$$\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2,\qquad f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})+\frac{\mu}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2,$$

记 $\kappa=L/\mu$。

取 $\alpha_k=1/L$ 时，投影梯度法的速率与无约束梯度法相同：$f$ 强凸时线性收敛，$f$ 仅凸时 $f(\boldsymbol{x}^k)-f^*=\mathcal{O}(1/k)$。

常用投影有闭式公式：到超平面 $C=\{\boldsymbol{x}:\boldsymbol{a}^{\top}\boldsymbol{x}=b\}$ 的投影为

$$\operatorname{Proj}_C(\boldsymbol{x})=\boldsymbol{x}+\frac{b-\boldsymbol{a}^{\top}\boldsymbol{x}}{\|\boldsymbol{a}\|_2^2}\boldsymbol{a};$$

到行满秩仿射集 $C=\{\boldsymbol{x}:\boldsymbol{Ax}=\boldsymbol{b}\}$（$\boldsymbol{A}\in\mathbb{R}^{p\times n}$）的投影为

$$\operatorname{Proj}_C(\boldsymbol{x})=\boldsymbol{x}+\boldsymbol{A}^{\top}(\boldsymbol{AA}^{\top})^{-1}(\boldsymbol{b}-\boldsymbol{Ax}),$$

$p\ll n$ 或 $\boldsymbol{AA}^{\top}=\boldsymbol{I}$ 时每步投影的代价很低，其中 $\boldsymbol{I}$ 是单位矩阵。

## 例题

!!! example "例 1（极大值函数的次微分）"
    设 $f(x)=\max\{x^2,2x\}$。求 $\partial f(0)$、$\partial f(1)$、$\partial f(2)$、$\partial f(3)$，并用定理 1.1 判断极小点。

??? note "解答"
    $x=1$ 处 $x^2=1<2$，$f=2x$ 在附近生效，$\partial f(1)=\{2\}$；$x=3$ 处 $x^2=9>6$，$\partial f(3)=\{6\}$。$x=2$ 处两支相平（$4=4$），梯度分别为 $4$ 与 $2$，故 $\partial f(2)=\operatorname{conv}\{2,4\}=[2,4]$；$x=0$ 处两支也相平，$\partial f(0)=\operatorname{conv}\{0,2\}=[0,2]$。

    $f$ 在 $x=0$ 取最小值 $0$，而 $\partial f(0)\ni0$，与定理 1.1 一致；$\partial f(2)=[2,4]$ 不含 $0$，故 $x=2$ 不是极小点。

极大值函数的次微分在“两支打平”的点上才是一片区间。

!!! example "例 2（到超平面的投影与一次投影梯度迭代）"
    设 $C=\{\boldsymbol{x}\in\mathbb{R}^2:x_1+2x_2=3\}$，$f(\boldsymbol{x})=\frac12\|\boldsymbol{x}-(2,1)^{\top}\|_2^2$，$\boldsymbol{x}^0=(0,0)^{\top}$，步长 $\alpha=0.5$。求 $\operatorname{Proj}_C(\boldsymbol{x}^0)$、$\boldsymbol{x}^1$ 与问题的解。

??? note "解答"
    取 $\boldsymbol{a}=(1,2)^{\top}$、$b=3$，由超平面投影公式，$\operatorname{Proj}_C(\boldsymbol{x}^0)=(0,0)+\frac{3}{5}(1,2)=(0.6,1.2)^{\top}$（验证 $0.6+2.4=3$）。

    又 $\nabla f(\boldsymbol{x})=\boldsymbol{x}-(2,1)^{\top}$，故 $\boldsymbol{x}^0-0.5\nabla f(\boldsymbol{x}^0)=(1,0.5)^{\top}$，再投影得 $\boldsymbol{x}^1=(1,0.5)+\frac{1}{5}(1,2)=(1.2,0.9)^{\top}$（验证 $1.2+1.8=3$）。

    无约束极小点 $(2,1)^{\top}$ 不在 $C$ 上（$2+2\ne3$），它在 $C$ 上的投影为 $(2,1)+\frac{3-4}{5}(1,2)=(1.8,0.6)^{\top}$，这就是约束问题的解。它是投影梯度映射的不动点：$\operatorname{Proj}_C\bigl((1.8,0.6)-0.5(-0.2,-0.4)\bigr)=(1.8,0.6)$，迭代从 $(1.2,0.9)$ 出发逐步逼近它。

## 习题

1. 设 $f(x)=\max\{2x,-x+3\}$。用定理 1.1 求 $\partial f(1)$，并判断 $x=1$ 是否为全局极小点。
2. 由定理 3.1 说明：若要求 $f(\bar{\boldsymbol{x}}^N)-f^*\le\epsilon$，则迭代次数必须满足 $N\ge(RG/\epsilon)^2$；并说明 $G$ 增大十倍时这个下界如何变化。

??? note "习题答案"
    **1.** $x=1$ 处两支相平（$2=2$），故 $\partial f(1)=\operatorname{conv}\{2,-1\}=[-1,2]$。它含 $0$，由定理 1.1 得 $x=1$ 是全局极小点。也可直接验证：$x\le1$ 时 $f(x)=-x+3\ge2=f(1)$，$x\ge1$ 时 $f(x)=2x\ge2$。

    **2.** 由 $f(\bar{\boldsymbol{x}}^N)-f^*\le RG/\sqrt N\le\epsilon$ 得 $\sqrt N\ge RG/\epsilon$，即 $N\ge(RG/\epsilon)^2$。$G$ 换成 $10G$ 时右端乘 $100$，所需次数增加 $100$ 倍。

## 相关页面

- 概览与同组：[梯度类方法与加速](gradient-accelerated.md)、[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)、[重球法与 Nesterov 加速](gradient-accelerated-momentum.md)
- 先修：[梯度下降法](gradient-descent.md)、[凸函数](convex-functions.md)、[凸集](convex-sets.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 相关：[对偶理论](duality.md)（约束问题的最优性条件）、[最优化](index.md)（栏目索引）
