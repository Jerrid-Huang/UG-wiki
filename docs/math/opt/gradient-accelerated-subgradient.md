# 次梯度法与投影梯度法

梯度下降要求目标函数可微，但 $\ell_1$ 极小化、基追踪、矩阵补全的目标在最优点附近往往不可微，而带约束的问题还要求每一步都落在可行域内。本页回答两件事：$\boldsymbol{0}\in\partial f$ 如何取代“梯度为零”，以及给定闭凸约束 $C$ 后如何用投影把梯度步拉回可行域。次梯度法只有 $O(1/\sqrt{k})$ 的速率，但每一步都只在原空间里做一次减法与一次投影。

!!! tip "前置与后续"
    前置：[梯度下降法](gradient-descent.md)（步长、Armijo/Wolfe 线搜索、光滑强凸下的线性收敛）、[凸函数](convex-functions.md) 的一阶条件与仿射下界、[凸集](convex-sets.md) 的分离超平面定理与法锥、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md) 的内积与 2 范数。后续：[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 把这里的投影推广成邻近算子，并在复合问题上把速率提到 $O(1/k)$；[重球法与 Nesterov 加速](gradient-accelerated-momentum.md) 再把光滑情形提到 $O(1/k^2)$。全区的阅读顺序见[最优化](index.md)。

## 1. 非光滑优化与次梯度

回顾可微凸函数的一阶等价条件：$f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^T(\boldsymbol{y}-\boldsymbol{x})$，即一阶近似是 $f$ 的全局下界。非光滑时这个下界依然存在，只是“斜率”不再唯一。以 $f(x)=|x|$ 为例，$x=0$ 处左右导数为 $-1$ 与 $1$，而对任意 $g\in[-1,1]$ 都有 $|y|\ge g\,y$，这些 $g$ 都充当了“斜率”。

!!! abstract "定义 1.1（次梯度与次微分）"
    设 $f$ 为适当凸函数（存在 $\boldsymbol{x}$ 使 $f(\boldsymbol{x})<+\infty$，取值允许为 $+\infty$），$\boldsymbol{x}\in\operatorname{dom} f$。若向量 $\boldsymbol{g}\in\mathbb{R}^n$ 满足

    $$f(\boldsymbol{y})\ge f(\boldsymbol{x})+\boldsymbol{g}^T(\boldsymbol{y}-\boldsymbol{x}),\qquad \forall \boldsymbol{y}\in\operatorname{dom} f,$$

    则称 $\boldsymbol{g}$ 为 $f$ 在 $\boldsymbol{x}$ 处的一个**次梯度**（subgradient）；全体次梯度构成的集合 $\partial f(\boldsymbol{x})$ 称为 $f$ 在 $\boldsymbol{x}$ 处的**次微分**（subdifferential）。

次微分是集合，次梯度是其中的元素；$f$ 在 $\boldsymbol{x}$ 处可微时 $\partial f(\boldsymbol{x})=\{\nabla f(\boldsymbol{x})\}$。两个常备例子：$f(x)=|x|$ 在 $x\neq0$ 处 $\partial f(x)=\{\operatorname{sgn}x\}$、在 $x=0$ 处 $\partial f(0)=[-1,1]$；$f(\boldsymbol{x})=\|\boldsymbol{x}\|_2$ 在 $\boldsymbol{x}\neq\boldsymbol{0}$ 处 $\partial f(\boldsymbol{x})=\{\boldsymbol{x}/\|\boldsymbol{x}\|_2\}$、在 $\boldsymbol{x}=\boldsymbol{0}$ 处 $\partial f(\boldsymbol{0})=\{\boldsymbol{g}:\|\boldsymbol{g}\|_2\le1\}$。次微分可能为空（边界点处），也可能无界。

!!! abstract "定理 1.1（次梯度的存在性与最优性条件）"
    设 $f$ 为适当凸函数。

    1. 若 $\boldsymbol{x}\in\operatorname{int}\operatorname{dom} f$，则 $\partial f(\boldsymbol{x})\neq\varnothing$；
    2. $\boldsymbol{x}^*$ 是 $f$ 的全局极小点，当且仅当 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$。

??? note "证明"
    **要证**：凸函数在定义域的内点处必有次梯度；并且「$\boldsymbol{x}^*$ 全局极小」与「$\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$」互为充要条件。

    **已知**：$f$ 为适当凸函数、$\operatorname{epi} f=\{(\boldsymbol{y},t):f(\boldsymbol{y})\le t\}$ 为凸集；支撑超平面定理（[保凸运算与分离超平面](convex-sets-operations.md) 定理 5.3：凸集 $C$ 的每个边界点 $\boldsymbol{x}_0$ 处存在非零向量 $\boldsymbol{a}$ 使 $\boldsymbol{a}^T\boldsymbol{x}\le\boldsymbol{a}^T\boldsymbol{x}_0$ 对一切 $\boldsymbol{x}\in C$ 成立）；定义 1.1 的次梯度不等式。

    **第一步（把 $(\boldsymbol{x},f(\boldsymbol{x}))$ 放到 $\operatorname{epi} f$ 的边界上）**：支撑超平面定理只对边界点成立，所以先确认这一条。若 $t<f(\boldsymbol{x})$，则 $(\boldsymbol{x},t)\notin\operatorname{epi} f$ 而 $(\boldsymbol{x},t)\to(\boldsymbol{x},f(\boldsymbol{x}))$，故 $(\boldsymbol{x},f(\boldsymbol{x}))$ 是边界点。于是存在 $(\boldsymbol{a},b)\ne\boldsymbol{0}$ 使在 $\operatorname{epi} f$ 上

    $$\boldsymbol{a}^T(\boldsymbol{y}-\boldsymbol{x})+b\,(t-f(\boldsymbol{x}))\le0 .$$

    **第二步（先证 $b<0$，再把不等式除以 $|b|$ 得到次梯度）**：只有当 $b\ne0$ 时才能把超平面法向归一成 $\boldsymbol{g}=\boldsymbol{a}/|b|$，所以这一步先排除 $b=0$。固定 $\boldsymbol{y}\in\operatorname{dom} f$ 并令 $t\to+\infty$：若 $b>0$ 则左端无界，与「不超过 $0$」矛盾，故 $b\le0$。若 $b=0$，则 $\boldsymbol{a}\ne\boldsymbol{0}$；由 $\boldsymbol{x}\in\operatorname{int}\operatorname{dom} f$ 可取 $\epsilon>0$ 充分小使 $\boldsymbol{x}+\epsilon\boldsymbol{a}\in\operatorname{dom} f$，把 $(\boldsymbol{x}+\epsilon\boldsymbol{a},f(\boldsymbol{x}+\epsilon\boldsymbol{a}))$ 代入上式得 $\epsilon\|\boldsymbol{a}\|_2^2\le0$，矛盾。故 $b<0$。取 $t=f(\boldsymbol{y})$、两端同除以 $|b|>0$，得 $\boldsymbol{g}^T(\boldsymbol{y}-\boldsymbol{x})\le\frac{-b}{|b|}\big(f(\boldsymbol{y})-f(\boldsymbol{x})\big)=f(\boldsymbol{y})-f(\boldsymbol{x})$，即 $\boldsymbol{g}\in\partial f(\boldsymbol{x})$，次梯度存在。

    **第三步（把 $\boldsymbol{g}=\boldsymbol{0}$ 代入定义 1.1，可见最优性条件就是极小性本身）**：这一步不需要任何估计。「$\boldsymbol{x}^*$ 全局极小」即「对一切 $\boldsymbol{y}\in\operatorname{dom} f$ 有 $f(\boldsymbol{y})\ge f(\boldsymbol{x}^*)$」；「$\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$」即「对一切 $\boldsymbol{y}\in\operatorname{dom} f$ 有 $f(\boldsymbol{y})\ge f(\boldsymbol{x}^*)+\boldsymbol{0}^T(\boldsymbol{y}-\boldsymbol{x}^*)$」。两式右端逐字相同，故互为充要条件。（若 $\boldsymbol{x}^*$ 还是 $\operatorname{dom} f$ 的内点，也可取 $\partial f(\boldsymbol{x}^*)$ 中任一 $\boldsymbol{g}$、令 $\boldsymbol{y}=\boldsymbol{x}^*+\epsilon\boldsymbol{g}$，得 $\epsilon\|\boldsymbol{g}\|_2^2\le0$，故非零次梯度不存在——这与上面的等价性一致。）

    **结论**：内点处次梯度必存在，且 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$ 与全局极小性逐字等价。$\square$

定理 1.1 把“梯度为零”换成“零属于次微分”，这是非光滑问题最优性理论的起点，也说明非光滑时不能照搬梯度下降：以 $f(u,v)=\max\{\frac12u^2+(v-1)^2,\frac12u^2+(v+1)^2\}=\frac12u^2+(1+|v|)^2$ 为例，带精确线搜索的梯度法从 $(2+2|\delta|,\delta)^T$ 出发迭代点趋于 $(2,0)^T$，而 $\partial f(2,0)=\{2\}\times[-2,2]$ 不含零向量，收敛到的是非稳定点。

## 2. 次梯度算法

把梯度换成任意次梯度，就得到次梯度算法：$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\boldsymbol{g}_k$，$\boldsymbol{g}_k\in\partial f(\boldsymbol{x}^k)$，$\alpha_k>0$ 为步长。本页列出四种步长取法：固定步长 $\alpha_k=\alpha$；固定位移，即 $\alpha_k\|\boldsymbol{g}_k\|_2$ 为常数；消失步长 $\alpha_k\to0$ 且 $\sum_k\alpha_k=+\infty$；由某种线搜索确定。

## 3. 次梯度法的 $O(1/\sqrt{k})$ 收敛率

!!! abstract "定理 3.1（次梯度法的 $O(1/\sqrt{k})$ 收敛率）"
    设 $f$ 凸，$R=\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$，且迭代过程中 $\|\boldsymbol{g}_k\|_2\le G$。给定迭代步数 $N$，取固定步长 $\alpha_k\equiv\alpha=R/(G\sqrt{N})$，则由 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha\boldsymbol{g}_k$ 生成的点满足

    $$f(\bar{\boldsymbol{x}}^N)-f^*\le\frac{RG}{\sqrt{N}},\qquad \bar{\boldsymbol{x}}^N=\arg\min_{0\le k\le N-1}f(\boldsymbol{x}^k).$$

??? note "证明"
    **要证**：步长取 $\alpha=R/(G\sqrt{N})$ 时，前 $N$ 步中最优的函数值满足 $f(\bar{\boldsymbol{x}}^N)-f^*\le RG/\sqrt{N}$。

    **已知**：$f$ 凸、$R=\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$、$\|\boldsymbol{g}_k\|_2\le G$（$k=0,\dots,N-1$）、$\alpha=R/(G\sqrt{N})$；定义 1.1 的次梯度不等式（取 $\boldsymbol{y}=\boldsymbol{x}^*$、$\boldsymbol{g}=\boldsymbol{g}_k$）即 $\langle\boldsymbol{g}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle\ge f(\boldsymbol{x}^k)-f^*$。

    **第一步（展开距离平方，把迭代写成「距离递推」）**：目标是让 $f(\boldsymbol{x}^k)-f^*$ 出现在一个可以逐项相消的距离式子里。由 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=\boldsymbol{x}^k-\boldsymbol{x}^*-\alpha\boldsymbol{g}_k$ 与 $\|\boldsymbol{a}-\boldsymbol{c}\|_2^2=\|\boldsymbol{a}\|_2^2-2\boldsymbol{a}^T\boldsymbol{c}+\|\boldsymbol{c}\|_2^2$，

    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2=\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-2\alpha\langle\boldsymbol{g}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle+\alpha^2\|\boldsymbol{g}_k\|_2^2 .$$

    **第二步（用凸性把内积换成函数值差，再用 $\|\boldsymbol{g}_k\|_2\le G$）**：这是唯一用到凸性的地方。内积 $\ge f(\boldsymbol{x}^k)-f^*$ 使中间项变成 $-2\alpha\big(f(\boldsymbol{x}^k)-f^*\big)$，而 $\alpha^2\|\boldsymbol{g}_k\|_2^2\le\alpha^2G^2$，故

    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-2\alpha\big(f(\boldsymbol{x}^k)-f^*\big)+\alpha^2G^2 .$$

    **第三步（对 $k$ 求和，中间项相消）**：把 $k=0,\dots,N-1$ 的 $N$ 个式子相加，$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2$（$1\le k\le N-1$）在右端与下一式左端各出现一次而抵消，只剩 $\|\boldsymbol{x}^N-\boldsymbol{x}^*\|_2^2\ge0$ 与初值：

    $$2\alpha\sum_{k=0}^{N-1}\big(f(\boldsymbol{x}^k)-f^*\big)\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2+\alpha^2G^2N=R^2+\alpha^2G^2N .$$

    **第四步（代入 $\alpha$，再用「最小值不超过平均值」）**：两端除以 $2\alpha N$ 得 $\frac1N\sum_k\big(f(\boldsymbol{x}^k)-f^*\big)\le\frac{R^2}{2\alpha N}+\frac{\alpha G^2}{2}$；代入 $\alpha=R/(G\sqrt{N})$，两项都等于 $\frac{RG}{2\sqrt{N}}$，合计 $RG/\sqrt{N}$。又 $\bar{\boldsymbol{x}}^N$ 是这 $N$ 个点中函数值最小的，故 $f(\bar{\boldsymbol{x}}^N)-f^*$ 不超过算术平均。

    **结论**：$f(\bar{\boldsymbol{x}}^N)-f^*\le RG/\sqrt{N}$，次梯度法以 $O(1/\sqrt{N})$ 收敛，常数含梯度上界 $G$。$\square$

次梯度法结构极简、能处理一般不可微凸函数，但代价是收敛很慢（$O(1/\sqrt{k})$，且常数含梯度上界 $G$）、没有可靠的停机准则（$\|\boldsymbol{g}_k\|$ 与最优性的距离没有直接关系）。取 $\ell_1$ 极小化 $\min\|\boldsymbol{Ax}-\boldsymbol{b}\|_1$（$\boldsymbol{A}\in\mathbb{R}^{500\times100}$，次梯度取 $\boldsymbol{A}^T\operatorname{sign}(\boldsymbol{Ax}-\boldsymbol{b})$）做实验就能看到这类差异：固定位移步长前期下降快、后期在某个精度附近徘徊，消失步长下降慢但不会停下。

## 4. 投影、法锥与投影梯度法

约束问题 $\min f(\boldsymbol{x})$ s.t. $\boldsymbol{x}\in C$（$C$ 闭凸）的最优性条件是 $\langle\nabla f(\boldsymbol{x}^*),\boldsymbol{x}^*-\boldsymbol{y}\rangle\le0$ 对一切 $\boldsymbol{y}\in C$ 成立，即 $-\nabla f(\boldsymbol{x}^*)$ 落在 $C$ 在 $\boldsymbol{x}^*$ 处的法锥中。指示函数 $I_C$ 的次微分正是法锥，故该条件就是 $\boldsymbol{0}\in\partial(f+I_C)(\boldsymbol{x}^*)$，与定理 1.1 一致。

!!! abstract "定义 4.1（投影与投影梯度法）"
    设 $C\subseteq\mathbb{R}^n$ 非空闭凸。点 $\boldsymbol{x}$ 到 $C$ 的**投影**（projection）为

    $$\operatorname{Proj}_C(\boldsymbol{x})=\arg\min_{\boldsymbol{z}\in C}\|\boldsymbol{x}-\boldsymbol{z}\|_2 .$$

    给定步长 $\alpha_k>0$，**投影梯度法**（projected gradient method）的迭代格式为

    $$\boldsymbol{x}^{k+1}=\operatorname{Proj}_C\big(\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)\big).$$

!!! abstract "定理 4.1（投影的非扩张性）"
    设 $C\subseteq\mathbb{R}^n$ 非空闭凸，则对任意 $\boldsymbol{x},\boldsymbol{y}\in\mathbb{R}^n$，

    $$\|\operatorname{Proj}_C(\boldsymbol{x})-\operatorname{Proj}_C(\boldsymbol{y})\|_2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2 .$$

??? note "证明"
    **要证**：$\|\boldsymbol{u}-\boldsymbol{v}\|_2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$，其中 $\boldsymbol{u}=\operatorname{Proj}_C(\boldsymbol{x})$、$\boldsymbol{v}=\operatorname{Proj}_C(\boldsymbol{y})$。

    **已知**：$C$ 非空闭凸，$\operatorname{Proj}_C$ 由定义 4.1 给出；本节开头的有约束一阶条件：若 $\boldsymbol{u}$ 是 $\min_{\boldsymbol{z}\in C}g(\boldsymbol{z})$ 的解、$g$ 可微，则 $(\boldsymbol{z}-\boldsymbol{u})^T\nabla g(\boldsymbol{u})\ge0$ 对一切 $\boldsymbol{z}\in C$ 成立。

    **第一步（把「$\boldsymbol{u}$ 是投影」翻译成两个变分不等式）**：投影 $\boldsymbol{u}$ 是 $g(\boldsymbol{z})=\frac12\|\boldsymbol{z}-\boldsymbol{x}\|_2^2$ 在 $C$ 上的极小点，$\nabla g(\boldsymbol{u})=\boldsymbol{u}-\boldsymbol{x}$；代入一阶条件得 $(\boldsymbol{z}-\boldsymbol{u})^T(\boldsymbol{u}-\boldsymbol{x})\ge0$，即 $(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{z}-\boldsymbol{u})\le0$ 对一切 $\boldsymbol{z}\in C$ 成立。把 $\boldsymbol{u},\boldsymbol{x}$ 换成 $\boldsymbol{v},\boldsymbol{y}$、再重复一遍这一步：$\boldsymbol{v}$ 是 $g(\boldsymbol{z})=\frac12\|\boldsymbol{z}-\boldsymbol{y}\|_2^2$ 在 $C$ 上的极小点，$\nabla g(\boldsymbol{v})=\boldsymbol{v}-\boldsymbol{y}$，代入同一个一阶条件便有 $(\boldsymbol{y}-\boldsymbol{v})^T(\boldsymbol{z}-\boldsymbol{v})\le0$ 对一切 $\boldsymbol{z}\in C$ 成立。

    **第二步（在 $C$ 内分别取 $\boldsymbol{z}=\boldsymbol{v}$ 与 $\boldsymbol{z}=\boldsymbol{u}$，两式相加）**：取 $\boldsymbol{z}=\boldsymbol{v}$ 得 $(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{v}-\boldsymbol{u})\le0$；取 $\boldsymbol{z}=\boldsymbol{u}$ 得 $(\boldsymbol{y}-\boldsymbol{v})^T(\boldsymbol{u}-\boldsymbol{v})\le0$，等价地 $(\boldsymbol{v}-\boldsymbol{y})^T(\boldsymbol{v}-\boldsymbol{u})\le0$。两式相加得 $\big[(\boldsymbol{x}-\boldsymbol{y})-(\boldsymbol{u}-\boldsymbol{v})\big]^T(\boldsymbol{v}-\boldsymbol{u})\le0$，即 $\|\boldsymbol{u}-\boldsymbol{v}\|_2^2\le(\boldsymbol{x}-\boldsymbol{y})^T(\boldsymbol{u}-\boldsymbol{v})$；再用 Cauchy–Schwarz 不等式（[常见凸集与范数](convex-sets-common.md) 定理 1.1）：

    $$\|\boldsymbol{u}-\boldsymbol{v}\|_2^2\le(\boldsymbol{x}-\boldsymbol{y})^T(\boldsymbol{u}-\boldsymbol{v})\le\|\boldsymbol{x}-\boldsymbol{y}\|_2\|\boldsymbol{u}-\boldsymbol{v}\|_2 .$$

    **第三步（约去 $\|\boldsymbol{u}-\boldsymbol{v}\|_2$）**：若 $\|\boldsymbol{u}-\boldsymbol{v}\|_2>0$，两端同除以这个正数，结论立即成立。若 $\|\boldsymbol{u}-\boldsymbol{v}\|_2=0$，结论化成 $0\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$，由范数非负成立——这一步不是省去了计算：两端被同一个非负量隔开，$0\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$ 由范数非负直接成立。

    **结论**：$\|\operatorname{Proj}_C(\boldsymbol{x})-\operatorname{Proj}_C(\boldsymbol{y})\|_2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$，投影是 $1$-Lipschitz 映射。$\square$

## 5. 投影梯度法的收敛性与常用投影

有了定理 4.1，投影梯度法的分析与无约束梯度法平行：利用 $\operatorname{Proj}_C(\boldsymbol{x}^*)=\boldsymbol{x}^*$，

$$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2=\|\operatorname{Proj}_C(\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k))-\operatorname{Proj}_C(\boldsymbol{x}^*)\|_2\le\|\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)-\boldsymbol{x}^*\|_2 .$$

于是当 $f$ 为 $\mu$-强凸且 $L$-光滑、最优解落在 $C$ 内部时，取 $\alpha_k=1/L$ 仍有 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le(1-\mu/L)^k\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$；取 $\alpha_k=2/(L+\mu)$ 时收敛因子为 $(\kappa-1)/(\kappa+1)$，$\kappa=L/\mu$。最优解在边界上时线性收敛一般不再成立，但一般凸且 $L$-光滑时仍有 $f(\boldsymbol{x}^k)-f^*\le\big(3L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2+f(\boldsymbol{x}^0)-f(\boldsymbol{x}^*)\big)/(k+1)$，与无约束情形同阶。到超平面与仿射集的投影有闭式公式。

到超平面 $C=\{\boldsymbol{x}:\boldsymbol{a}^T\boldsymbol{x}=b\}$ 的投影为 $P_C(\boldsymbol{x})=\boldsymbol{x}+\frac{b-\boldsymbol{a}^T\boldsymbol{x}}{\|\boldsymbol{a}\|_2^2}\boldsymbol{a}$；到行满秩仿射集 $C=\{\boldsymbol{x}:\boldsymbol{Ax}=\boldsymbol{b}\}$ 的投影为 $P_C(\boldsymbol{x})=\boldsymbol{x}+\boldsymbol{A}^T(\boldsymbol{AA}^T)^{-1}(\boldsymbol{b}-\boldsymbol{Ax})$，$p\ll n$ 或 $\boldsymbol{AA}^T=\boldsymbol{I}$ 时代价很低。

## 例题

!!! example "例 1（极大值函数的次微分）"
    设 $f(x)=\max\{x^2,\,2x\}$。求 $\partial f(0)$、$\partial f(1)$、$\partial f(2)$ 与 $\partial f(3)$，并用定理 1.1 判断极小点。

??? note "解答"
    在 $x=1$ 处 $x^2=1<2$，于是 $f=2x$ 在附近生效，$\partial f(1)=\{2\}$；在 $x=3$ 处 $x^2=9>6$，$\partial f(3)=\{6\}$。在 $x=2$ 处两支相平（$4=4$），两个梯度分别为 $4$ 与 $2$，故 $\partial f(2)$ 是它们的凸包 $[2,4]$；在 $x=0$ 处两支也相平，$\partial f(0)=[0,2]$。

    $f$ 在 $x=0$ 取最小值 $0$，而 $\partial f(0)=[0,2]\ni0$，与定理 1.1 一致；$\partial f(2)=[2,4]$ 不含 $0$，故 $x=2$ 不是极小点。可见极大值函数的次微分在“两支打平”的点上才是一片区间。

!!! example "例 2（到超平面的投影与一次投影梯度迭代）"
    设 $C=\{\boldsymbol{x}\in\mathbb{R}^2:x_1+2x_2=3\}$，$f(\boldsymbol{x})=\frac12\|\boldsymbol{x}-(2,1)^T\|_2^2$，$\boldsymbol{x}^0=(0,0)^T$，步长 $\alpha=0.5$。求 $\operatorname{Proj}_C(\boldsymbol{x}^0)$、$\boldsymbol{x}^1$，以及问题的解。

??? note "解答"
    取 $\boldsymbol{a}=(1,2)^T$、$b=3$，由超平面投影公式 $P_C(\boldsymbol{x})=\boldsymbol{x}+\frac{3-\boldsymbol{a}^T\boldsymbol{x}}{\|\boldsymbol{a}\|_2^2}\boldsymbol{a}$，得到 $\operatorname{Proj}_C(\boldsymbol{x}^0)=(0,0)+\frac35(1,2)=(0.6,1.2)^T$（验证 $0.6+2.4=3$）。

    又 $\nabla f(\boldsymbol{x})=\boldsymbol{x}-(2,1)^T$，故 $\boldsymbol{x}^0-0.5\nabla f(\boldsymbol{x}^0)=(0,0)-0.5(-2,-1)=(1,0.5)^T$，再投影得 $\boldsymbol{x}^1=(1,0.5)+\frac{3-1-1}{5}(1,2)=(1.2,0.9)^T$（验证 $1.2+1.8=3$）。

    无约束极小点 $(2,1)^T$ 不在 $C$ 上（$2+2\neq3$），它在 $C$ 上的投影为 $(2,1)+\frac{3-4}{5}(1,2)=(1.8,0.6)^T$，这就是问题的解——它是投影映射的不动点，投影迭代从 $(1.2,0.9)$ 出发逐步逼近它。

## 习题

1. 设 $f(x)=\max\{2x,-x+3\}$（一维）。用定理 1.1 求 $\partial f(1)$，并判断 $x=1$ 是否为 $f$ 的全局极小点。

2. 设 $C=\{\boldsymbol{x}\in\mathbb{R}^n:\boldsymbol{Ax}=\boldsymbol{b}\}$，$\boldsymbol{A}$ 行满秩。验证 $P_C(\boldsymbol{x})=\boldsymbol{x}+\boldsymbol{A}^T(\boldsymbol{AA}^T)^{-1}(\boldsymbol{b}-\boldsymbol{Ax})$ 是 $C$ 上的投影：先验证 $P_C(\boldsymbol{x})\in C$，再用第 4 节开头的有约束一阶条件。

3. 由定理 3.1 说明：若要求 $f(\bar{\boldsymbol{x}}^N)-f^*\le\epsilon$，则迭代次数必须满足 $N\ge(RG/\epsilon)^2$；并说明梯度上界 $G$ 增大十倍时这个下界如何变化。

??? note "习题答案"
    **1.** $x=1$ 处两支相平（$2=2$），故 $\partial f(1)=\operatorname{conv}\{2,-1\}=[-1,2]$。它含 $0$，由定理 1.1 得 $x=1$ 是全局极小点：$x\le1$ 时 $2x\le2$ 且 $-x+3\ge2$，故 $f(x)=-x+3\ge2$；$x\ge1$ 时 $f(x)=2x\ge2$；两种情形都有 $f(x)\ge f(1)=2$。

    **2.** 记 $\boldsymbol{u}=P_C(\boldsymbol{x})$ 与 $\boldsymbol{y}=(\boldsymbol{AA}^T)^{-1}(\boldsymbol{b}-\boldsymbol{Ax})$。先验证可行性：$\boldsymbol{Au}=\boldsymbol{Ax}+(\boldsymbol{AA}^T)(\boldsymbol{AA}^T)^{-1}(\boldsymbol{b}-\boldsymbol{Ax})=\boldsymbol{Ax}+\boldsymbol{b}-\boldsymbol{Ax}=\boldsymbol{b}$，故 $\boldsymbol{u}\in C$。再验证变分不等式：$\boldsymbol{x}-\boldsymbol{u}=-\boldsymbol{A}^T\boldsymbol{y}$，而对任意 $\boldsymbol{z}\in C$ 有 $\boldsymbol{A}(\boldsymbol{z}-\boldsymbol{u})=\boldsymbol{b}-\boldsymbol{b}=\boldsymbol{0}$，于是 $(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{z}-\boldsymbol{u})=-\boldsymbol{y}^T\boldsymbol{A}(\boldsymbol{z}-\boldsymbol{u})=0\le0$。这正是第 4 节开头的有约束一阶条件（取 $g(\boldsymbol{z})=\frac12\|\boldsymbol{z}-\boldsymbol{x}\|_2^2$），由定理 4.1 证明的第一步即可读出 $\boldsymbol{u}=\operatorname{Proj}_C(\boldsymbol{x})$。

    **3.** 由 $f(\bar{\boldsymbol{x}}^N)-f^*\le RG/\sqrt N\le\epsilon$ 得 $\sqrt N\ge RG/\epsilon$，即 $N\ge(RG/\epsilon)^2$。$G$ 换成 $10G$ 时右端乘 $100$，所需次数增加 $100$ 倍——次梯度法对梯度上界极敏感，而 $G$ 通常只能估计。

## 相关页面

- 前置：[梯度下降法](gradient-descent.md)、[凸函数](convex-functions.md)、[凸集](convex-sets.md)（分离超平面定理、法锥与投影）
- 同组：[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)、[重球法与 Nesterov 加速](gradient-accelerated-momentum.md)
- 概览：[梯度类方法与加速](gradient-accelerated.md)、栏目索引：[最优化](index.md)
- 相关：[对偶理论](duality.md)（约束问题的最优性条件）、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)（$|cdot|_2$ 与核范数）
