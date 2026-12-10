# 梯度类方法与加速

目标函数不可微（如 $\ell_1$ 范数、核范数）或带约束时，梯度下降不再适用，而基追踪、矩阵补全、LASSO 这类问题恰好都属于这种情况。本页先用次梯度把“梯度为零”推广为“零向量落在次微分中”，再依次讨论无约束的次梯度算法、处理约束的投影梯度法、处理非光滑项的邻近算子与近似点梯度法（ISTA），最后用重球方法与 Nesterov 加速把 $O(1/k)$ 的收敛速度提升到 $O(1/k^2)$。

!!! tip "前置与后续"
    前置：先读[梯度下降法](gradient-descent.md)（步长、Armijo/Wolfe 线搜索、光滑强凸的线性收敛），以及凸函数的一阶条件、$L$-光滑与 $\mu$-强凸的定义、向量内积与 2 范数（见[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)）。后续阅读：[最优化栏目索引](index.md) 给出本区全部页面的阅读顺序；把非线性方程组改写为范数极小化见[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)，第 5 节的数值算例可参看[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)，第 6 节的连续化解释可参看[常微分方程数值解](../math/numerical-analysis/ode.md)。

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
    
    **已知**：$f$ 为适当凸函数、$\operatorname{epi} f=\{(\boldsymbol{y},t):f(\boldsymbol{y})\le t\}$ 为凸集；支撑超平面定理（[凸集](convex-sets.md) 定理 6.3：凸集 $C$ 的每个边界点 $\boldsymbol{x}_0$ 处存在非零向量 $\boldsymbol{a}$ 使 $\boldsymbol{a}^T\boldsymbol{x}\le\boldsymbol{a}^T\boldsymbol{x}_0$ 对一切 $\boldsymbol{x}\in C$ 成立）；定义 1.1 的次梯度不等式。
    
    **第一步（把 $(\boldsymbol{x},f(\boldsymbol{x}))$ 放到 $\operatorname{epi} f$ 的边界上）**：支撑超平面定理只对边界点成立，所以先确认这一条。若 $t<f(\boldsymbol{x})$，则 $(\boldsymbol{x},t)\notin\operatorname{epi} f$ 而 $(\boldsymbol{x},t)\to(\boldsymbol{x},f(\boldsymbol{x}))$，故 $(\boldsymbol{x},f(\boldsymbol{x}))$ 是边界点。于是存在 $(\boldsymbol{a},b)\ne\boldsymbol{0}$ 使在 $\operatorname{epi} f$ 上
    
    $$\boldsymbol{a}^T(\boldsymbol{y}-\boldsymbol{x})+b\,(t-f(\boldsymbol{x}))\le0 .$$
    
    **第二步（先证 $b<0$，再把不等式除以 $|b|$ 得到次梯度）**：只有当 $b\ne0$ 时才能把超平面法向归一成 $\boldsymbol{g}=\boldsymbol{a}/|b|$，所以这一步先排除 $b=0$。固定 $\boldsymbol{y}\in\operatorname{dom} f$ 并令 $t\to+\infty$：若 $b>0$ 则左端无界，与「不超过 $0$」矛盾，故 $b\le0$。若 $b=0$，则 $\boldsymbol{a}\ne\boldsymbol{0}$；由 $\boldsymbol{x}\in\operatorname{int}\operatorname{dom} f$ 可取 $\epsilon>0$ 充分小使 $\boldsymbol{x}+\epsilon\boldsymbol{a}\in\operatorname{dom} f$，把 $(\boldsymbol{x}+\epsilon\boldsymbol{a},f(\boldsymbol{x}+\epsilon\boldsymbol{a}))$ 代入上式得 $\epsilon\|\boldsymbol{a}\|_2^2\le0$，矛盾。故 $b<0$。取 $t=f(\boldsymbol{y})$、两端同除以 $|b|>0$，得 $\boldsymbol{g}^T(\boldsymbol{y}-\boldsymbol{x})\le\frac{-b}{|b|}\big(f(\boldsymbol{y})-f(\boldsymbol{x})\big)=f(\boldsymbol{y})-f(\boldsymbol{x})$，即 $\boldsymbol{g}\in\partial f(\boldsymbol{x})$，次梯度存在。
    
    **第三步（把 $\boldsymbol{g}=\boldsymbol{0}$ 代入定义 1.1，可见最优性条件就是极小性本身）**：这一步不需要任何估计。「$\boldsymbol{x}^*$ 全局极小」即「对一切 $\boldsymbol{y}\in\operatorname{dom} f$ 有 $f(\boldsymbol{y})\ge f(\boldsymbol{x}^*)$」；「$\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$」即「对一切 $\boldsymbol{y}\in\operatorname{dom} f$ 有 $f(\boldsymbol{y})\ge f(\boldsymbol{x}^*)+\boldsymbol{0}^T(\boldsymbol{y}-\boldsymbol{x}^*)$」。两式右端逐字相同，故互为充要条件。（若 $\boldsymbol{x}^*$ 还是 $\operatorname{dom} f$ 的内点，也可取 $\partial f(\boldsymbol{x}^*)$ 中任一 $\boldsymbol{g}$、令 $\boldsymbol{y}=\boldsymbol{x}^*+\epsilon\boldsymbol{g}$，得 $\epsilon\|\boldsymbol{g}\|_2^2\le0$，故非零次梯度不存在——这与上面的等价性一致。）
    
    **结论**：内点处次梯度必存在，且 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$ 与全局极小性逐字等价。$\square$

定理 1.1 把“梯度为零”换成“零属于次微分”，这是非光滑问题最优性理论的起点，也说明非光滑时不能照搬梯度下降：讲义 p.12–13 用 $f(u,v)=\max\{\frac12u^2+(v-1)^2,\frac12u^2+(v+1)^2\}=\frac12u^2+(1+|v|)^2$ 说明，带精确线搜索的梯度法从 $(2+2|\delta|,\delta)^T$ 出发迭代点趋于 $(2,0)^T$，而 $\partial f(2,0)=\{2\}\times[-2,2]$ 不含零向量，收敛到的是非稳定点。

## 2. 次梯度算法

把梯度换成任意次梯度，就得到次梯度算法：$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\boldsymbol{g}_k$，$\boldsymbol{g}_k\in\partial f(\boldsymbol{x}^k)$，$\alpha_k>0$ 为步长。讲义列出四种步长取法：固定步长 $\alpha_k=\alpha$；固定位移，即 $\alpha_k\|\boldsymbol{g}_k\|_2$ 为常数；消失步长 $\alpha_k\to0$ 且 $\sum_k\alpha_k=+\infty$；由某种线搜索确定。

!!! abstract "定理 2.1（次梯度法的 $O(1/\sqrt{k})$ 收敛率）"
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

次梯度法结构极简、能处理一般不可微凸函数，但代价是收敛很慢（$O(1/\sqrt{k})$，且常数含梯度上界 $G$）、没有可靠的停机准则（$\|\boldsymbol{g}_k\|$ 与最优性的距离没有直接关系）。讲义 p.17–18 用 $\ell_1$ 极小化 $\min\|\boldsymbol{Ax}-\boldsymbol{b}\|_1$（$\boldsymbol{A}\in\mathbb{R}^{500\times100}$，取次梯度 $\boldsymbol{A}^T\operatorname{sign}(\boldsymbol{Ax}-\boldsymbol{b})$）对比了固定位移步长与两类消失步长的效果。

## 3. 投影梯度法

约束问题 $\min f(\boldsymbol{x})$ s.t. $\boldsymbol{x}\in C$（$C$ 闭凸）的最优性条件是 $\langle\nabla f(\boldsymbol{x}^*),\boldsymbol{x}^*-\boldsymbol{y}\rangle\le0$ 对一切 $\boldsymbol{y}\in C$ 成立，即 $-\nabla f(\boldsymbol{x}^*)$ 落在 $C$ 在 $\boldsymbol{x}^*$ 处的法锥中。指示函数 $I_C$ 的次微分正是法锥，故该条件就是 $\boldsymbol{0}\in\partial(f+I_C)(\boldsymbol{x}^*)$，与定理 1.1 一致。

!!! abstract "定义 3.1（投影与投影梯度法）"
    设 $C\subseteq\mathbb{R}^n$ 非空闭凸。点 $\boldsymbol{x}$ 到 $C$ 的**投影**（projection）为
    
    $$\operatorname{Proj}_C(\boldsymbol{x})=\arg\min_{\boldsymbol{z}\in C}\|\boldsymbol{x}-\boldsymbol{z}\|_2 .$$
    
    给定步长 $\alpha_k>0$，**投影梯度法**（projected gradient method）的迭代格式为
    
    $$\boldsymbol{x}^{k+1}=\operatorname{Proj}_C\big(\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)\big).$$

!!! abstract "定理 3.1（投影的非扩张性）"
    设 $C\subseteq\mathbb{R}^n$ 非空闭凸，则对任意 $\boldsymbol{x},\boldsymbol{y}\in\mathbb{R}^n$，
    
    $$\|\operatorname{Proj}_C(\boldsymbol{x})-\operatorname{Proj}_C(\boldsymbol{y})\|_2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2 .$$

??? note "证明"
    **要证**：$\|\boldsymbol{u}-\boldsymbol{v}\|_2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$，其中 $\boldsymbol{u}=\operatorname{Proj}_C(\boldsymbol{x})$、$\boldsymbol{v}=\operatorname{Proj}_C(\boldsymbol{y})$。
    
    **已知**：$C$ 非空闭凸，$\operatorname{Proj}_C$ 由定义 3.1 给出；本节开头的有约束一阶条件：若 $\boldsymbol{u}$ 是 $\min_{\boldsymbol{z}\in C}g(\boldsymbol{z})$ 的解、$g$ 可微，则 $(\boldsymbol{z}-\boldsymbol{u})^T\nabla g(\boldsymbol{u})\ge0$ 对一切 $\boldsymbol{z}\in C$ 成立。
    
    **第一步（把「$\boldsymbol{u}$ 是投影」翻译成两个变分不等式）**：投影 $\boldsymbol{u}$ 是 $g(\boldsymbol{z})=\frac12\|\boldsymbol{z}-\boldsymbol{x}\|_2^2$ 在 $C$ 上的极小点，$\nabla g(\boldsymbol{u})=\boldsymbol{u}-\boldsymbol{x}$；代入一阶条件得 $(\boldsymbol{z}-\boldsymbol{u})^T(\boldsymbol{u}-\boldsymbol{x})\ge0$，即 $(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{z}-\boldsymbol{u})\le0$ 对一切 $\boldsymbol{z}\in C$ 成立。对 $\boldsymbol{v}$ 同理有 $(\boldsymbol{y}-\boldsymbol{v})^T(\boldsymbol{z}-\boldsymbol{v})\le0$。
    
    **第二步（在 $C$ 内分别取 $\boldsymbol{z}=\boldsymbol{v}$ 与 $\boldsymbol{z}=\boldsymbol{u}$，两式相加）**：取 $\boldsymbol{z}=\boldsymbol{v}$ 得 $(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{v}-\boldsymbol{u})\le0$；取 $\boldsymbol{z}=\boldsymbol{u}$ 得 $(\boldsymbol{y}-\boldsymbol{v})^T(\boldsymbol{u}-\boldsymbol{v})\le0$，等价地 $(\boldsymbol{v}-\boldsymbol{y})^T(\boldsymbol{v}-\boldsymbol{u})\le0$。两式相加得 $\big[(\boldsymbol{x}-\boldsymbol{y})-(\boldsymbol{u}-\boldsymbol{v})\big]^T(\boldsymbol{v}-\boldsymbol{u})\le0$，即 $\|\boldsymbol{u}-\boldsymbol{v}\|_2^2\le(\boldsymbol{x}-\boldsymbol{y})^T(\boldsymbol{u}-\boldsymbol{v})$；再用 Cauchy–Schwarz 不等式（[凸集](convex-sets.md) 定理 1.1）：
    
    $$\|\boldsymbol{u}-\boldsymbol{v}\|_2^2\le(\boldsymbol{x}-\boldsymbol{y})^T(\boldsymbol{u}-\boldsymbol{v})\le\|\boldsymbol{x}-\boldsymbol{y}\|_2\|\boldsymbol{u}-\boldsymbol{v}\|_2 .$$
    
    **第三步（约去 $\|\boldsymbol{u}-\boldsymbol{v}\|_2$）**：若 $\|\boldsymbol{u}-\boldsymbol{v}\|_2>0$，两端同除以这个正数，结论立即成立。若 $\|\boldsymbol{u}-\boldsymbol{v}\|_2=0$，结论化成 $0\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$，由范数非负成立——之所以「显然」，是因为两端被同一个非负量隔开，而不是省略了计算。
    
    **结论**：$\|\operatorname{Proj}_C(\boldsymbol{x})-\operatorname{Proj}_C(\boldsymbol{y})\|_2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$，投影是 $1$-Lipschitz 映射。$\square$

有了定理 3.1，投影梯度法的分析与无约束梯度法平行：利用 $\operatorname{Proj}_C(\boldsymbol{x}^*)=\boldsymbol{x}^*$，

$$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2=\|\operatorname{Proj}_C(\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k))-\operatorname{Proj}_C(\boldsymbol{x}^*)\|_2\le\|\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)-\boldsymbol{x}^*\|_2 .$$

于是当 $f$ 为 $\mu$-强凸且 $L$-光滑、最优解落在 $C$ 内部时，取 $\alpha_k=1/L$ 仍有 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le(1-\mu/L)^k\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$；取 $\alpha_k=2/(L+\mu)$ 时收敛因子为 $(\kappa-1)/(\kappa+1)$，$\kappa=L/\mu$。最优解在边界上时线性收敛一般不再成立，但一般凸且 $L$-光滑时仍有 $f(\boldsymbol{x}^k)-f^*\le\big(3L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2+f(\boldsymbol{x}^0)-f(\boldsymbol{x}^*)\big)/(k+1)$，与无约束情形同阶。到超平面与仿射集的投影有闭式公式。

到超平面 $C=\{\boldsymbol{x}:\boldsymbol{a}^T\boldsymbol{x}=b\}$ 的投影为 $P_C(\boldsymbol{x})=\boldsymbol{x}+\frac{b-\boldsymbol{a}^T\boldsymbol{x}}{\|\boldsymbol{a}\|_2^2}\boldsymbol{a}$；到行满秩仿射集 $C=\{\boldsymbol{x}:\boldsymbol{Ax}=\boldsymbol{b}\}$ 的投影为 $P_C(\boldsymbol{x})=\boldsymbol{x}+\boldsymbol{A}^T(\boldsymbol{AA}^T)^{-1}(\boldsymbol{b}-\boldsymbol{Ax})$，$p\ll n$ 或 $\boldsymbol{AA}^T=\boldsymbol{I}$ 时代价很低。

## 4. 邻近算子

非光滑项 $h$ 虽然不能求梯度，但它往往结构简单（$\ell_1$ 范数、指示函数、核范数）；只要能把握住“$h$ 尽量小”与“离当前点尽量近”这两个要求，就仍能把它化成一次子问题求解——这就是邻近算子的出发点。

!!! abstract "定义 4.1（邻近算子）"
    设 $h:\mathbb{R}^n\to\mathbb{R}\cup\{+\infty\}$ 为闭凸函数，$t>0$。点 $\boldsymbol{x}$ 处的**邻近算子**（proximal operator）为
    
    $$\operatorname{prox}_{th}(\boldsymbol{x})=\arg\min_{\boldsymbol{u}}\left\{h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2\right\}.$$
    
$t=1$ 时简记为 $\operatorname{prox}_h(\boldsymbol{x})$；$h$ 取闭凸集 $C$ 的指示函数时它退化为投影。参数 $t$ 权衡“$h$ 要小”与“离 $\boldsymbol{x}$ 要近”这两个目标：$t$ 越大越强调 $h$ 小，$t\to0^{+}$ 时 $\operatorname{prox}_{th}(\boldsymbol{x})\to\boldsymbol{x}$。

!!! abstract "定理 4.1（邻近算子的良定义与变分刻画）"
    设 $h$ 为适当闭凸函数。则
    
    1. 对任意 $\boldsymbol{x}$，$\operatorname{prox}_{th}(\boldsymbol{x})$ 存在且唯一；
    2. $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})$ 当且仅当 $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。

??? note "证明"
    **要证**：(1) $\varphi(\boldsymbol{u})=h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$ 的最小点存在且唯一；(2) $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})$ 当且仅当 $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。
    
    **已知**：$h$ 为适当闭凸函数、$t>0$；正常凸函数有仿射下界（存在 $\boldsymbol{s},c$ 使 $h(\boldsymbol{u})\ge\boldsymbol{s}^T\boldsymbol{u}+c$，即凸函数不会下降得比线性更快）；$\varphi$ 以 $1/t$ 强凸（二次项的强凸模为 $1/t$，见[凸函数](convex-functions.md) 定义 1.4）；Weierstrass 定理（下半连续函数在非空紧集上取到最小值）；定理 1.1 的最优性判据。
    
    **第一步（存在性：$\varphi$ 强制增长，故下水平集有界，再用 Weierstrass）**：取 $\boldsymbol{s},c$ 为 $h$ 的仿射下界，则 $\varphi(\boldsymbol{u})\ge\boldsymbol{s}^T\boldsymbol{u}+c+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2\to+\infty$（$\|\boldsymbol{u}\|_2\to\infty$ 时二次项增长更快），故每个下水平集 $\{\varphi\le M\}$ 有界；又 $\varphi$ 闭（$h$ 闭、二次项连续）且下水平集非空（取 $\boldsymbol{u}\in\operatorname{dom} h$、$M=\varphi(\boldsymbol{u})$），故该水平集紧，Weierstrass 给出最小值点。
    
    **第二步（唯一性：中点会更小）**：设 $\boldsymbol{u}_1\ne\boldsymbol{u}_2$ 都取到最小值 $\varphi^*$。强凸性在 $\lambda=\frac12$ 处的形式是 $\varphi\big(\frac{\boldsymbol{u}_1+\boldsymbol{u}_2}{2}\big)\le\frac12\varphi(\boldsymbol{u}_1)+\frac12\varphi(\boldsymbol{u}_2)-\frac{1}{8t}\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2^2<\varphi^*$，矛盾；故最小点唯一。
    
    **第三步（等价刻画：把二次项配方到 $h$ 的次梯度不等式中，残差与修正项分离）**：这一步是定理的实质，且不需要次微分的和规则。由恒等式
    
    $$\varphi(\boldsymbol{v})-\varphi(\boldsymbol{u})=\Big[h(\boldsymbol{v})-h(\boldsymbol{u})-\frac{1}{t}(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{v}-\boldsymbol{u})\Big]+\frac{1}{2t}\|\boldsymbol{v}-\boldsymbol{u}\|_2^2 ,$$
    
    方括号正是「$\frac{1}{t}(\boldsymbol{x}-\boldsymbol{u})$ 作为 $h$ 在 $\boldsymbol{u}$ 处次梯度的残差」，它对一切 $\boldsymbol{v}$ 非负 $\iff$ $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。若如此，则 $\varphi(\boldsymbol{v})\ge\varphi(\boldsymbol{u})$，即 $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})$。反之，若 $\boldsymbol{u}$ 是 $\varphi$ 的最小点而某个 $\boldsymbol{v}$ 使方括号为负，令 $\boldsymbol{u}_\lambda=\boldsymbol{u}+\lambda(\boldsymbol{v}-\boldsymbol{u})$：由 $h$ 的凸性，方括号在 $\boldsymbol{u}_\lambda$ 处不超过原方括号的 $\lambda$ 倍，仍为负，而修正项 $\frac{1}{2t}\|\boldsymbol{u}_\lambda-\boldsymbol{u}\|_2^2=\frac{\lambda^2}{2t}\|\boldsymbol{v}-\boldsymbol{u}\|_2^2$ 是 $\lambda$ 的二阶小量，$\lambda>0$ 充分小时 $\varphi(\boldsymbol{u}_\lambda)<\varphi(\boldsymbol{u})$，与最小性矛盾。
    
    **结论**：$\operatorname{prox}_{th}(\boldsymbol{x})$ 存在唯一，且 $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})\iff\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。$\square$

!!! abstract "定理 4.2（$\ell_1$ 范数的邻近算子是软阈值）"
    设 $h(\boldsymbol{x})=\|\boldsymbol{x}\|_1$，$t>0$，则 $\operatorname{prox}_{th}$ 逐分量作用：
    
    $$\big[\operatorname{prox}_{th}(\boldsymbol{x})\big]_i=\operatorname{sgn}(x_i)\max\{|x_i|-t,\,0\},\qquad i=1,\dots,n.$$
    
    该算子把每个分量向零收缩 $t$，绝对值不超过 $t$ 的分量被直接置零，故称**软阈值**（soft thresholding）；它正是 LASSO 产生稀疏解的原因。

??? note "证明"
    **要证**：$[\operatorname{prox}_{th}(\boldsymbol{x})]_i=\operatorname{sgn}(x_i)\max\{|x_i|-t,0\}$ 对 $i=1,\dots,n$ 逐分量成立。
    
    **已知**：定理 4.1（变分刻画与唯一性）、第 1 节给出的 $\partial|u|$ 公式（$u>0$ 时为 $\{1\}$、$u=0$ 时为 $[-1,1]$、$u<0$ 时为 $\{-1\}$）；$\ell_1$ 范数与 $\frac12\|\cdot\|_2^2$ 都按坐标分离。
    
    **第一步（解耦：$\mathbb{R}^n$ 上的问题拆成 $n$ 个一元问题）**：此时目标函数是 $\sum_i\big(t|u_i|+\frac12(u_i-x_i)^2\big)$，即各坐标一元函数之和，对每个坐标分别取极小，把这些极小点拼起来就是全局极小（各一元极小点存在且唯一）。故只需解 $\min_u\{t|u|+\frac12(u-x)^2\}$。
    
    **第二步（用定理 4.1 的变分刻画代替求导，写出 $t\,\partial|u|$）**：一元问题的最优性条件是 $x-u\in t\,\partial|u|$，其中
    
    $$\partial|u|=\begin{cases}\{1\},&u>0,\\ [-1,1],&u=0,\\ \{-1\},&u<0.\end{cases}$$
    
    **第三步（分三种情形把 $u$ 算出来，再合并成一个公式）**：$x>t$ 时取 $u=x-t>0$，则 $x-u=t\in t\,\partial|u|=\{t\}$；$x<-t$ 时取 $u=x+t<0$，则 $x-u=-t\in\{-t\}$；$|x|\le t$ 时取 $u=0$，则 $x\in[-t,t]=t\,\partial|u|$。这三种情形分别落在 $u>0$、$u<0$、$u=0$，既无遗漏也无重叠，故解唯一（定理 4.1(1)），并能合并写成 $u=\operatorname{sgn}(x)\max\{|x|-t,0\}$：$x>t$ 时右端为 $x-t$，$x<-t$ 时为 $x+t$，$|x|\le t$ 时为 $0$。
    
    **结论**：软阈值逐分量作用，绝对值不超过 $t$ 的分量被精确置零，这正是 LASSO 产生稀疏解的原因。$\square$

## 5. 近似点梯度法与 ISTA

!!! abstract "定义 5.1（复合优化问题与近似点梯度法）"
    考虑**复合优化问题**（composite optimization）
    
    $$\min_{\boldsymbol{x}\in\mathbb{R}^n}\ \psi(\boldsymbol{x})=f(\boldsymbol{x})+h(\boldsymbol{x}),$$
    
    其中 $f$ 凸且 $\nabla f$ 为 $L$-Lipschitz 连续（$\operatorname{dom} f=\mathbb{R}^n$），$h$ 为适当闭凸函数且邻近算子容易计算。给定步长 $t_k>0$，**近似点梯度法**（proximal gradient method，复合凸问题中也称 ISTA）的迭代为
    
    $$\boldsymbol{x}^{k+1}=\operatorname{prox}_{t_kh}\big(\boldsymbol{x}^k-t_k\nabla f(\boldsymbol{x}^k)\big).$$

LASSO 是标准例子：$f(\boldsymbol{x})=\frac12\|\boldsymbol{Ax}-\boldsymbol{b}\|_2^2$、$h(\boldsymbol{x})=\mu\|\boldsymbol{x}\|_1$，此时 $\nabla f(\boldsymbol{x})=\boldsymbol{A}^T(\boldsymbol{Ax}-\boldsymbol{b})$，$\operatorname{prox}_{t\mu\|\cdot\|_1}$ 由定理 4.2 给出，一步迭代就是“先做梯度下降、再做软阈值”。

!!! abstract "命题 5.1（一次迭代等价于二次模型的极小化）"
    记 $\boldsymbol{g}_k=\nabla f(\boldsymbol{x}^k)$。定义 5.1 的迭代等价于
    
    $$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{u}}\left\{h(\boldsymbol{u})+f(\boldsymbol{x}^k)+\boldsymbol{g}_k^T(\boldsymbol{u}-\boldsymbol{x}^k)+\frac{1}{2t_k}\|\boldsymbol{u}-\boldsymbol{x}^k\|_2^2\right\},$$
    
    并且存在 $\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$ 使 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-t_k\boldsymbol{g}_k-t_k\boldsymbol{s}_k$。

??? note "推导"
    **目标**：把定义 5.1 的迭代改写为「对 $f$ 线性化、对 $h$ 隐式」的二次模型极小化，并读出其中的次梯度关系。
    
    **已知**：定义 4.1（邻近算子）、定理 4.1(2) 的变分刻画、定义 5.1 的迭代 $\boldsymbol{x}^{k+1}=\operatorname{prox}_{t_kh}(\boldsymbol{x}^k-t_k\boldsymbol{g}_k)$，其中 $\boldsymbol{g}_k=\nabla f(\boldsymbol{x}^k)$。
    
    **第一步（记 $\hat{\boldsymbol{x}}^k=\boldsymbol{x}^k-t_k\boldsymbol{g}_k$，把 prox 的平方项展开）**：这样 prox 的自变量就与 $\boldsymbol{x}^k$ 只差一个梯度步，展开后 $\boldsymbol{g}_k$ 会变成一个线性项。由 $\boldsymbol{u}-\hat{\boldsymbol{x}}^k=(\boldsymbol{u}-\boldsymbol{x}^k)+t_k\boldsymbol{g}_k$，
    
    $$\|\boldsymbol{u}-\hat{\boldsymbol{x}}^k\|_2^2=\|\boldsymbol{u}-\boldsymbol{x}^k\|_2^2+2t_k\boldsymbol{g}_k^T(\boldsymbol{u}-\boldsymbol{x}^k)+t_k^2\|\boldsymbol{g}_k\|_2^2 .$$
    
    **第二步（除以 $2t_k$ 并丢掉与 $\boldsymbol{u}$ 无关的项，得到二次模型）**：这一步把「离 $\hat{\boldsymbol{x}}^k$ 近」翻译成「离 $\boldsymbol{x}^k$ 近 + 沿 $-\boldsymbol{g}_k$ 的线性项」；末项 $t_k^2\|\boldsymbol{g}_k\|_2^2/(2t_k)$ 不含 $\boldsymbol{u}$，删去不改变极小点，于是得到命题 5.1 的第一式
    
    $$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{u}}\Big\{h(\boldsymbol{u})+f(\boldsymbol{x}^k)+\boldsymbol{g}_k^T(\boldsymbol{u}-\boldsymbol{x}^k)+\frac{1}{2t_k}\|\boldsymbol{u}-\boldsymbol{x}^k\|_2^2\Big\} ,$$
    
    即对光滑部分 $f$ 用线性化加曲率 $1/t_k$ 的二次项代替，对 $h$ 精确求解。
    
    **第三步（由定理 4.1(2) 读出次梯度关系）**：把 $\hat{\boldsymbol{x}}^k$ 当作定理 4.1 中的 $\boldsymbol{x}$、$\boldsymbol{x}^{k+1}$ 当作 $\boldsymbol{u}$，得 $\hat{\boldsymbol{x}}^k-\boldsymbol{x}^{k+1}\in t_k\,\partial h(\boldsymbol{x}^{k+1})$；代入 $\hat{\boldsymbol{x}}^k=\boldsymbol{x}^k-t_k\boldsymbol{g}_k$ 并除以 $t_k>0$，得 $\boldsymbol{x}^k-\boldsymbol{x}^{k+1}-t_k\boldsymbol{g}_k\in t_k\,\partial h(\boldsymbol{x}^{k+1})$，即存在 $\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$ 使 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-t_k\boldsymbol{g}_k-t_k\boldsymbol{s}_k$。
    
    **结论**：迭代等于「$f$ 线性化 + 曲率 $1/t_k$ 的二次项 + 对 $h$ 精确求解」，且光滑部分取显式（前向）梯度步、非光滑部分取隐式（后向）梯度步，故也称前向–后向分裂。$\square$

!!! abstract "定理 5.1（固定步长近似点梯度法的 $O(1/k)$ 收敛率）"
    设 $f$ 凸且 $L$-光滑，$h$ 为适当闭凸函数，$\psi$ 的最小值 $\psi^*$ 在 $\boldsymbol{x}^*$ 处取到，步长取定 $t_k\equiv t\le1/L$。则由定义 5.1 生成的序列满足
    
    $$\psi(\boldsymbol{x}^k)-\psi^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2kt},\qquad k\ge1.$$
    
    对比定理 2.1，$O(1/k)$ 优于次梯度法的 $O(1/\sqrt{k})$，这正是引入邻近算子的回报。

??? note "证明"
    **要证**：$t\le1/L$ 时 $\psi(\boldsymbol{x}^k)-\psi^*\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2kt)$ 对一切 $k\ge1$ 成立。
    
    **已知**：$f$ 凸且 $L$-光滑（$\operatorname{dom} f=\mathbb{R}^n$）、$h$ 适当闭凸、$t\le1/L$、$\psi^*=\psi(\boldsymbol{x}^*)$；命题 5.1 给出的 $\boldsymbol{G}_k:=(\boldsymbol{x}^k-\boldsymbol{x}^{k+1})/t=\nabla f(\boldsymbol{x}^k)+\boldsymbol{s}_k$，其中 $\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$。
    
    **第一步（三条基本不等式相加，消去 $\nabla f(\boldsymbol{x}^k)$）**：这一步把 $\psi(\boldsymbol{x}^{k+1})-\psi(\boldsymbol{u})$ 估成「关于 $\boldsymbol{G}_k$ 的二次式」，之后所有估计都从它来。三条不等式是：$h$ 的凸性（$\boldsymbol{s}_k=\boldsymbol{G}_k-\nabla f(\boldsymbol{x}^k)\in\partial h(\boldsymbol{x}^{k+1})$）给出 $h(\boldsymbol{x}^{k+1})\le h(\boldsymbol{u})+\langle\boldsymbol{G}_k-\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^{k+1}-\boldsymbol{u}\rangle$；$f$ 的 $L$-光滑给出 $f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)+\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\rangle+\frac L2\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\|_2^2$；$f$ 的凸性给出 $f(\boldsymbol{x}^k)\le f(\boldsymbol{u})+\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^k-\boldsymbol{u}\rangle$。三式相加时 $\nabla f(\boldsymbol{x}^k)$ 的系数和为 $-\big(\boldsymbol{x}^{k+1}-\boldsymbol{u}\big)+\big(\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\big)+\big(\boldsymbol{x}^k-\boldsymbol{u}\big)=\boldsymbol{0}$，于是只剩 $\psi(\boldsymbol{u})$、一个 $\boldsymbol{G}_k$ 的内积与二次项；再代入 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^k=-t\boldsymbol{G}_k$、把 $\|\boldsymbol{G}_k\|_2^2$ 的系数合并：
    
    $$\psi(\boldsymbol{x}^{k+1})\le\psi(\boldsymbol{u})+\langle\boldsymbol{G}_k,\boldsymbol{x}^k-\boldsymbol{u}\rangle-t\Big(1-\frac{Lt}{2}\Big)\|\boldsymbol{G}_k\|_2^2 .$$
    
    **第二步（取 $\boldsymbol{u}=\boldsymbol{x}^k$：函数值单调下降）**：此时内积为 $0$，而 $t\le1/L$ 蕴含 $1-\frac{Lt}{2}\ge\frac12>0$，故 $\psi(\boldsymbol{x}^{k+1})\le\psi(\boldsymbol{x}^k)-\frac t2\|\boldsymbol{G}_k\|_2^2\le\psi(\boldsymbol{x}^k)$。
    
    **第三步（取 $\boldsymbol{u}=\boldsymbol{x}^*$：把 $\langle\boldsymbol{G}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle$ 换成距离差）**：由 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=\boldsymbol{x}^k-\boldsymbol{x}^*-t\boldsymbol{G}_k$ 展开得 $\langle\boldsymbol{G}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle=\frac{1}{2t}\big(\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\big)+\frac t2\|\boldsymbol{G}_k\|_2^2$；代回第一步，并把两个 $\|\boldsymbol{G}_k\|_2^2$ 的系数合并为 $-\frac t2(1-Lt)\le0$：
    
    $$\psi(\boldsymbol{x}^{k+1})-\psi^*\le\frac{1}{2t}\big(\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\big)-\frac t2(1-Lt)\|\boldsymbol{G}_k\|_2^2 .$$
    
    **第四步（对 $k$ 求和，再用第二步的下降性让 $\psi(\boldsymbol{x}^N)$ 小于平均值）**：丢掉末项（非正）并对 $k=0,\dots,N-1$ 求和，中间项相消得 $\sum_{k=1}^{N}\big(\psi(\boldsymbol{x}^k)-\psi^*\big)\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2t)$；由第二步 $\psi(\boldsymbol{x}^N)\le\psi(\boldsymbol{x}^k)$（$k\le N$），故
    
    $$\psi(\boldsymbol{x}^N)-\psi^*\le\frac1N\sum_{k=1}^{N}\big(\psi(\boldsymbol{x}^k)-\psi^*\big)\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2Nt} ,$$
    
    把 $N$ 换成任意正整数 $k$ 就是命题中的不等式。
    
    **结论**：$\psi(\boldsymbol{x}^k)-\psi^*\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2kt)$，比定理 2.1 的 $O(1/\sqrt{k})$ 高一阶。$\square$

步长可取固定值 $t\le1/L$；$L$ 未知时可用线搜索 $f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)+\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\rangle+\frac{1}{2t_k}\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\|_2^2$，或用 BB 步长 $t_k^{\mathrm{BB1}}=\boldsymbol{s}_{k-1}^T\boldsymbol{y}_{k-1}/\|\boldsymbol{y}_{k-1}\|_2^2$、$t_k^{\mathrm{BB2}}=\|\boldsymbol{s}_{k-1}\|_2^2/(\boldsymbol{s}_{k-1}^T\boldsymbol{y}_{k-1})$ 作为 $t_k$ 的初值再配非单调线搜索，其中 $\boldsymbol{s}_{k-1}=\boldsymbol{x}^k-\boldsymbol{x}^{k-1}$、$\boldsymbol{y}_{k-1}=\nabla f(\boldsymbol{x}^k)-\nabla f(\boldsymbol{x}^{k-1})$。

## 6. 重球方法与 Nesterov 加速

梯度下降只看当前梯度，路径常呈锯齿状，且迭代复杂度只有 $\mathcal{O}(\kappa\log(1/\epsilon))$（强凸光滑）与 $\mathcal{O}(1/\epsilon)$（凸光滑）。朴素的想法是利用历史信息、加一个“动量”缓冲来平滑轨迹；重球法与 Nesterov 加速正是这一思路的两个层次。

!!! abstract "定义 6.1（重球法）"
    对无约束光滑问题 $\min_{\boldsymbol{x}\in\mathbb{R}^n}f(\boldsymbol{x})$，**重球法**（heavy ball method，Polyak 1964）的迭代为
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\eta_k\nabla f(\boldsymbol{x}^k)+\theta_k(\boldsymbol{x}^k-\boldsymbol{x}^{k-1}),\qquad \boldsymbol{x}^{-1}=\boldsymbol{x}^0,$$
    
    其中 $\eta_k>0$ 为步长，$\theta_k\ge0$ 为动量（momentum）系数，$\theta_k(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})$ 称为动量项。

用差分 $\ddot{\boldsymbol{x}}\approx(\boldsymbol{x}^{k+1}-2\boldsymbol{x}^k+\boldsymbol{x}^{k-1})/h_1$、$\dot{\boldsymbol{x}}\approx(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})/h_2$ 代入可见，重球法是阻尼二阶系统 $\beta\ddot{\boldsymbol{x}}+\dot{\boldsymbol{x}}=-\nabla f(\boldsymbol{x})$ 的离散化（$\eta_k=h_1/\beta$，$\theta_k=1-h_1/(\beta h_2)$）：$\beta$ 是质量，二阶项提供“惯性”，故轨迹更平滑。

!!! abstract "定理 6.1（二次问题的重球法收敛率）"
    设 $f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^TQ(\boldsymbol{x}-\boldsymbol{x}^*)$，$Q\succ0$，$f$ 的 $L$-光滑与 $\mu$-强凸由 $Q$ 的特征值给出，$\kappa=L/\mu$。取
    
    $$\eta_k\equiv\frac{4}{(\sqrt L+\sqrt\mu)^2},\qquad \theta_k\equiv\max\big\{(1-\sqrt{\eta_kL})^2,\ (1-\sqrt{\eta_k\mu})^2\big\},$$
    
    则对充分大的 $k$ 与某个 $\epsilon>0$，
    
    $$\left\|\begin{pmatrix}\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\\ \boldsymbol{x}^k-\boldsymbol{x}^*\end{pmatrix}\right\|_2\le\Big(\frac{\sqrt\kappa-1}{\sqrt\kappa+1}+\epsilon\Big)^{k}\left\|\begin{pmatrix}\boldsymbol{x}^{1}-\boldsymbol{x}^*\\ \boldsymbol{x}^0-\boldsymbol{x}^*\end{pmatrix}\right\|_2 .$$

分析的入口是把迭代写成系统形式：记 $\boldsymbol{e}^k=\boldsymbol{x}^k-\boldsymbol{x}^*$，则 $\nabla f(\boldsymbol{x}^k)=Q\boldsymbol{e}^k$，迭代等价于

$$\begin{pmatrix}\boldsymbol{e}^{k+1}\\ \boldsymbol{e}^{k}\end{pmatrix}=H_k\begin{pmatrix}\boldsymbol{e}^{k}\\ \boldsymbol{e}^{k-1}\end{pmatrix},\qquad H_k=\begin{pmatrix}(1+\theta_k)I-\eta_kQ&-\theta_kI\\ I&0\end{pmatrix},$$

收敛性由 $H_k$ 的谱范数控制，关键在于用 $\eta_k,\theta_k$ 把谱半径压到 $(\sqrt\kappa-1)/(\sqrt\kappa+1)$。于是迭代复杂度为 $\mathcal{O}(\sqrt\kappa\log(1/\epsilon))$，优于梯度法的 $\mathcal{O}(\kappa\log(1/\epsilon))$：以 $Q=\operatorname{diag}(1,100)$（$\kappa=100$）为例，把误差降 $10^{-6}$，梯度法需 $\ln10^6/\ln(100/99)\approx1374$ 步，重球法只需 $\ln10^6/\ln(11/9)\approx69$ 步。代价是必须预知 $L$ 与 $\mu$，而一般凸情形下重球法只能退回与梯度法同阶的全局收敛性。

!!! abstract "定义 6.2（Nesterov 加速梯度法）"
    任意给定 $\boldsymbol{x}^0$，令 $\boldsymbol{y}^0=\boldsymbol{x}^0$，对 $k\ge1$ 迭代
    
    $$\boldsymbol{x}^k=\boldsymbol{y}^{k-1}-s\nabla f(\boldsymbol{y}^{k-1}),\qquad \boldsymbol{y}^k=\boldsymbol{x}^k+\frac{k-1}{k+2}\big(\boldsymbol{x}^k-\boldsymbol{x}^{k-1}\big),$$
    
    其中 $s>0$ 为步长，通常取 $s\le1/L$。该格式称为 **Nesterov 加速梯度法**（Nesterov's accelerated gradient method，1983）。

它的每步成本与梯度法几乎相同（只算一次梯度），却不是下降方法（不保证 $f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)$）；系数 $(k-1)/(k+2)$ 的来历只能从连续极限看出。

!!! abstract "定理 6.2（Nesterov 加速的 $O(1/k^2)$ 收敛率）"
    设 $f$ 凸且 $L$-光滑，步长取 $s=1/L$，则由定义 6.2 生成的序列满足
    
    $$f(\boldsymbol{x}^k)-f^*\le\frac{2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{(k+1)^2},$$
    
    即把误差降到 $\epsilon$ 只需 $\mathcal{O}(1/\sqrt\epsilon)$ 次迭代。

这个速率是最优的：对任何一阶方法（第 $k$ 步只允许使用 $f$ 的取值与梯度的线性组合），当 $k\le(n-1)/2$ 时存在同一问题类中的 $f$ 使 $f(\boldsymbol{x}^k)-f^*\ge3L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/\big(32(k+1)^2\big)$（Nesterov，见 Lectures on Convex Optimization 定理 2.1.7），故梯度法的 $1/k$ 速率不是最优的，而 Nesterov 加速已达最优阶。把这一外推用到复合问题上，就得到 ISTA 的加速版 FISTA（Beck–Teboulle 2009）。

!!! abstract "命题 6.1（Nesterov 加速的连续极限）"
    把定义 6.2 的迭代改写为
    
    $$\frac{\boldsymbol{x}^{k+1}-\boldsymbol{x}^k}{\sqrt s}=\frac{k-1}{k+2}\cdot\frac{\boldsymbol{x}^k-\boldsymbol{x}^{k-1}}{\sqrt s}-\sqrt s\,\nabla f(\boldsymbol{y}^k),$$
    
    并设存在光滑曲线 $\boldsymbol{X}(\tau)$ 使 $\boldsymbol{x}^k\approx\boldsymbol{X}(k\sqrt s)$。则当 $s\to0$ 时 $\boldsymbol{X}$ 满足
    
    $$\ddot{\boldsymbol{X}}+\frac{3}{\tau}\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0,\qquad \boldsymbol{X}(0)=\boldsymbol{x}^0,\quad\dot{\boldsymbol{X}}(0)=0.$$

??? note "推导"
    **目标**：由命题 6.1 的差分格式导出 $\ddot{\boldsymbol{X}}+\frac{3}{\tau}\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$ 与初值条件 $\boldsymbol{X}(0)=\boldsymbol{x}^0$、$\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$。
    
    **已知**：定义 6.2 的迭代与命题 6.1 的改写形式 $(\boldsymbol{x}^{k+1}-\boldsymbol{x}^k)/\sqrt s=\frac{k-1}{k+2}\cdot(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})/\sqrt s-\sqrt s\,\nabla f(\boldsymbol{y}^k)$；存在光滑曲线使 $\boldsymbol{x}^k\approx\boldsymbol{X}(k\sqrt s)$；$\sqrt s>0$ 是小参数。
    
    **第一步（把时间尺度换成 $\tau=k\sqrt s$，让差分变成导数）**：$\tau=k\sqrt s$ 时 $(\boldsymbol{x}^{k+1}-\boldsymbol{x}^k)/\sqrt s$ 是 $\boldsymbol{X}$ 在 $\tau$ 处的**前向**差分、$(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})/\sqrt s$ 是**后向**差分，两者的二阶项相差一个符号：
    
    $$\frac{\boldsymbol{x}^{k+1}-\boldsymbol{x}^k}{\sqrt s}=\dot{\boldsymbol{X}}+\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}+o(\sqrt s),\qquad \frac{\boldsymbol{x}^{k}-\boldsymbol{x}^{k-1}}{\sqrt s}=\dot{\boldsymbol{X}}-\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}+o(\sqrt s).$$
    
    **第二步（把动量系数展开到 $\sqrt s$ 的一阶）**：这是唯一产生 $\frac{3}{\tau}\dot{\boldsymbol{X}}$ 的地方。由 $k=\tau/\sqrt s$ 得 $\frac{k-1}{k+2}=1-\frac{3}{k+2}=1-\frac{3}{\tau/\sqrt s+2}=1-\frac{3\sqrt s}{\tau}+\mathcal{O}(s)$；又由第一步知 $\boldsymbol{x}^k-\boldsymbol{x}^{k-1}=\mathcal{O}(\sqrt s)$，故 $\boldsymbol{y}^k=\boldsymbol{X}(\tau)+\mathcal{O}(\sqrt s)$，从而 $\sqrt s\,\nabla f(\boldsymbol{y}^k)=\sqrt s\,\nabla f(\boldsymbol{X}(\tau))+o(\sqrt s)$。
    
    **第三步（代入并比较 $\sqrt s$ 的一次项）**：把前两步代回命题 6.1 的改写格式，只保留到 $\sqrt s$ 的一阶：
    
    $$\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}=-\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}-\frac{3\sqrt s}{\tau}\dot{\boldsymbol{X}}-\sqrt s\,\nabla f(\boldsymbol{X})+o(\sqrt s),$$
    
    两端除以 $\sqrt s>0$，得到 $\ddot{\boldsymbol{X}}+\frac{3}{\tau}\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$。
    
    **第四步（初值：$\boldsymbol{X}(0)=\boldsymbol{x}^0$ 与 $\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$）**：$k=0$ 时 $\tau=0$，而定义 6.2 取 $\boldsymbol{y}^0=\boldsymbol{x}^0$，故 $\boldsymbol{X}(0)=\boldsymbol{x}^0$。又 $k=1$ 时 $\tau=\sqrt s$：由 $\boldsymbol{x}^1=\boldsymbol{y}^0-s\nabla f(\boldsymbol{y}^0)=\boldsymbol{x}^0-s\nabla f(\boldsymbol{x}^0)$ 得 $(\boldsymbol{x}^1-\boldsymbol{x}^0)/\sqrt s=-\sqrt s\,\nabla f(\boldsymbol{x}^0)=o(1)$，即初始速度 $\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$。
    
    **结论**：Nesterov 加速的连续极限是阻尼系数 $3/\tau$ 的二阶方程；$r=3$ 是保证 $\mathcal{O}(1/\tau^2)$ 收敛的最小常数，任意 $r\ge3$ 仍收敛（Su–Boyd–Candès 2016）。$\square$

!!! abstract "定理 6.3（连续极限的 $O(1/\tau^2)$ 收敛率）"
    设 $\boldsymbol{X}(\tau)$ 是命题 6.1 中 ODE 的解，$f$ 凸。则对任意 $\tau>0$，
    
    $$f(\boldsymbol{X}(\tau))-f^*\le\frac{2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{\tau^2}.$$

??? note "证明"
    **要证**：对命题 6.1 的 ODE 解 $\boldsymbol{X}$，$f(\boldsymbol{X}(\tau))-f^*\le 2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/\tau^2$，办法是找一个关于 $\tau$ 不增的 Lyapunov 函数。
    
    **已知**：$\boldsymbol{X}$ 满足 $\ddot{\boldsymbol{X}}+\frac3\tau\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$ 且 $\boldsymbol{X}(0)=\boldsymbol{x}^0$、$\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$（命题 6.1）；$f$ 凸，故一阶条件给出 $f(\boldsymbol{X})-f^*\le\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\rangle$（[凸函数](convex-functions.md) 的一阶条件）。
    
    **第一步（先算 $\boldsymbol{Z}=\boldsymbol{X}+\frac\tau2\dot{\boldsymbol{X}}-\boldsymbol{x}^*$ 的导数）**：Lyapunov 函数里会出现 $\boldsymbol{Z}$，它的导数要靠 ODE 化简。把 ODE 乘以 $\frac\tau2$ 得 $\frac\tau2\ddot{\boldsymbol{X}}=-\frac32\dot{\boldsymbol{X}}-\frac\tau2\nabla f(\boldsymbol{X})$，于是
    
    $$\frac{d}{d\tau}\Big(\boldsymbol{X}+\frac\tau2\dot{\boldsymbol{X}}\Big)=\frac32\dot{\boldsymbol{X}}+\frac\tau2\ddot{\boldsymbol{X}}=-\frac\tau2\nabla f(\boldsymbol{X}).$$
    
    **第二步（对 $E(\tau)=\tau^2\big(f(\boldsymbol{X})-f^*\big)+2\|\boldsymbol{Z}\|_2^2$ 求导：含 $\dot{\boldsymbol{X}}$ 的两项相消）**：由第一步，$\frac{d}{d\tau}\|\boldsymbol{Z}\|_2^2=2\big\langle\boldsymbol{Z},-\frac\tau2\nabla f(\boldsymbol{X})\big\rangle=-\tau\langle\boldsymbol{Z},\nabla f(\boldsymbol{X})\rangle$，乘以系数 $2$ 即 $-2\tau\langle\boldsymbol{Z},\nabla f\rangle$；把 $\boldsymbol{Z}=(\boldsymbol{X}-\boldsymbol{x}^*)+\frac\tau2\dot{\boldsymbol{X}}$ 展开成两项后，其中 $-\tau^2\langle\dot{\boldsymbol{X}},\nabla f\rangle$ 与 $\tau^2\big\langle\nabla f(\boldsymbol{X}),\dot{\boldsymbol{X}}\big\rangle$ 因内积对称而相消：
    
    $$\dot E=2\tau\big(f(\boldsymbol{X})-f^*\big)+\tau^2\big\langle\nabla f(\boldsymbol{X}),\dot{\boldsymbol{X}}\big\rangle-2\tau\Big\langle(\boldsymbol{X}-\boldsymbol{x}^*)+\frac\tau2\dot{\boldsymbol{X}},\,\nabla f(\boldsymbol{X})\Big\rangle=2\tau\big(f(\boldsymbol{X})-f^*\big)-2\tau\big\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\big\rangle .$$
    
    **第三步（用凸性看出 $\dot E\le0$）**：这一步说明 $E$ 是 Lyapunov 函数。凸性的一阶条件即 $f(\boldsymbol{X})-f^*\le\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\rangle$，把它代入第二步的结果得 $\dot E\le0$，故 $E$ 关于 $\tau$ 不增，$E(\tau)\le E(0)$。
    
    **第四步（读出结论：丢掉非负项，$E(0)$ 又恰是可算的初值）**：$E(\tau)\ge\tau^2\big(f(\boldsymbol{X}(\tau))-f^*\big)$（丢掉了 $\ge0$ 的范数项），而 $E(0)=2\|\boldsymbol{x}^0+\boldsymbol{0}-\boldsymbol{x}^*\|_2^2=2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$（用了 $\boldsymbol{X}(0)=\boldsymbol{x}^0$、$\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$），故
    
    $$f(\boldsymbol{X}(\tau))-f^*\le\frac{E(\tau)}{\tau^2}\le\frac{E(0)}{\tau^2}=\frac{2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{\tau^2} .$$
    
    **结论**：$f(\boldsymbol{X}(\tau))-f^*=\mathcal{O}(1/\tau^2)$；以 $\tau\approx k\sqrt s$ 代入就解释了 Nesterov 加速的 $\mathcal{O}(1/k^2)$。$\square$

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

!!! example "例 3（软阈值、稀疏性与 LASSO 的一步解）"
    取 $\boldsymbol{A}=\boldsymbol{I}$、$\boldsymbol{b}=(3,-1)^T$，用近似点梯度法求解 $\min_{\boldsymbol{x}}\mu\|\boldsymbol{x}\|_1+\frac12\|\boldsymbol{x}-\boldsymbol{b}\|_2^2$，初值 $\boldsymbol{x}^0=\boldsymbol{0}$、步长 $t=1$。分别对 $\mu=0.5$ 与 $\mu=1.5$ 求 $\boldsymbol{x}^1$，并验证最优性。

??? note "解答"
    此时 $f(\boldsymbol{x})=\frac12\|\boldsymbol{x}-\boldsymbol{b}\|_2^2$、$L=1$，故 $t=1/L$ 合法且 $\nabla f(\boldsymbol{0})=-\boldsymbol{b}$，第一步 $\boldsymbol{y}=(0,0)+(3,-1)=(3,-1)^T$，再做软阈值 $\boldsymbol{x}^1=\operatorname{sgn}(\boldsymbol{y})\max\{|\boldsymbol{y}|-t\mu,0\}$（逐分量）。
    
    $\mu=0.5$：$\boldsymbol{x}^1=(2.5,-0.5)^T$，两个分量都没被置零。$\mu=1.5$：$\boldsymbol{x}^1=(1.5,0)^T$，第二分量因 $|-1|<1.5$ 被置零——稀疏解由此产生，而最小二乘解 $(3,-1)^T$ 是稠密的。
    
    由于 $\boldsymbol{A}=\boldsymbol{I}$ 问题按坐标解耦，$\boldsymbol{x}^1$ 就是最优解。直接验证 $\mu=1.5$ 的情形：$\nabla f(\boldsymbol{x}^1)=\boldsymbol{x}^1-\boldsymbol{b}=(-1.5,1)^T$，而 $1.5\,\partial\|\boldsymbol{x}^1\|_1=\{1.5\}\times[-1.5,1.5]$，取第二分量的次梯度 $-1$ 便有 $(-1.5,1)+(1.5,-1)=\boldsymbol{0}$，即 $\boldsymbol{0}\in\partial\psi(\boldsymbol{x}^1)$。

## 习题

1. 设 $C$ 为非空闭凸集，$I_C$ 为其指示函数。证明 $\operatorname{prox}_{tI_C}(\boldsymbol{x})=\operatorname{Proj}_C(\boldsymbol{x})$，并说明投影梯度法是近似点梯度法的特例。
2. 求 $\operatorname{prox}_{0.3\|\cdot\|_1}(\boldsymbol{x})$，$\boldsymbol{x}=(2,-1,0.5)^T$，并指出被置零的分量。
3. 设 $f$ 为 $L=2$ 的光滑凸函数，$\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2=1$，梯度上界取 $G=2$。估计把 $f(\boldsymbol{x}^k)-f^*$ 降到 $10^{-4}$ 所需的迭代次数：分别用次梯度法（定理 2.1）、梯度法（$f(\boldsymbol{x}^k)-f^*\le L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2k)$）与 Nesterov 加速。

??? note "习题答案"
    **1.** $\operatorname{prox}_{tI_C}$ 的极小化目标是 $I_C(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$，它在 $C$ 外取 $+\infty$，在 $C$ 上等于 $\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$，故最小点恰为 $\arg\min_{\boldsymbol{z}\in C}\|\boldsymbol{x}-\boldsymbol{z}\|_2=\operatorname{Proj}_C(\boldsymbol{x})$。在定义 5.1 中取 $h=I_C$，迭代即 $\boldsymbol{x}^{k+1}=\operatorname{Proj}_C(\boldsymbol{x}^k-t_k\nabla f(\boldsymbol{x}^k))$。
    
    **2.** 逐分量软阈值：$\max\{2-0.3,0\}=1.7$、$\operatorname{sgn}(-1)\max\{1-0.3,0\}=-0.7$、$\max\{0.5-0.3,0\}=0.2$，故结果为 $(1.7,-0.7,0.2)^T$，没有分量被置零（三个绝对值都大于 $0.3$）。
    
    **3.** 次梯度法 $RG/\sqrt N=2/\sqrt N\le10^{-4}$ 给出 $N\ge4\times10^8$；梯度法 $L/(2k)=1/k\le10^{-4}$ 给出 $k\ge10^4$；Nesterov 加速 $2L/(k+1)^2=4/(k+1)^2\le10^{-4}$ 给出 $k+1\ge200$，即 $k\ge199$。三者依次为 $10^8$、$10^4$、$2\times10^2$ 量级，正好体现了 $O(1/\sqrt k)$、$O(1/k)$、$O(1/k^2)$ 的差别。

## 相关页面

- 承接：[梯度下降法](gradient-descent.md)
- 栏目索引：[最优化](index.md)
- 先修：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)、[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)
- 相关：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../math/numerical-linear-algebra/svd.md)（核范数与矩阵补全的正则项）
- 相关：[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)（迭代格式与收敛率对照）、[常微分方程数值解](../math/numerical-analysis/ode.md)（连续极限的数值验证）

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 6 讲「梯度类方法及加速」，PDF p.1–63。