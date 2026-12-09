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
    **要证**：(1) 凸函数在定义域的内点处必有次梯度；(2) 全局极小点与“零向量属于次微分”互为充要条件。
    
    (1) 点 $(\boldsymbol{x},f(\boldsymbol{x}))$ 位于 $\operatorname{epi} f$ 的边界上，故存在过该点的支撑超平面：存在 $(\boldsymbol{a},b)\neq\boldsymbol{0}$ 使
    
    $$\boldsymbol{a}^T(\boldsymbol{y}-\boldsymbol{x})+b\,(t-f(\boldsymbol{x}))\le0,\qquad\forall(\boldsymbol{y},t)\in\operatorname{epi} f.$$
    
    令 $t\to+\infty$ 得 $b\le0$；再取 $\boldsymbol{y}=\boldsymbol{x}+\epsilon\boldsymbol{a}\in\operatorname{dom} f$（$\boldsymbol{x}$ 是内点，$\epsilon>0$ 充分小），若 $b=0$ 则 $\epsilon\|\boldsymbol{a}\|_2^2\le0$，与 $\boldsymbol{a}\neq\boldsymbol{0}$ 矛盾，故 $b<0$。令 $\boldsymbol{g}=\boldsymbol{a}/|b|$ 并代入 $t=f(\boldsymbol{y})$，得 $\boldsymbol{g}^T(\boldsymbol{y}-\boldsymbol{x})\le f(\boldsymbol{y})-f(\boldsymbol{x})$，即 $\boldsymbol{g}\in\partial f(\boldsymbol{x})$。
    
    (2) 若 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$，定义 1.1 直接给出 $f(\boldsymbol{y})\ge f(\boldsymbol{x}^*)$，故 $\boldsymbol{x}^*$ 全局极小。反之设 $\boldsymbol{x}^*$ 全局极小，取 $\boldsymbol{g}\in\partial f(\boldsymbol{x}^*)$ 并在定义中令 $\boldsymbol{y}=\boldsymbol{x}^*+\epsilon\boldsymbol{g}$：由全局极小性 $f(\boldsymbol{x}^*+\epsilon\boldsymbol{g})\le f(\boldsymbol{x}^*)$，而定义给出 $f(\boldsymbol{x}^*+\epsilon\boldsymbol{g})\ge f(\boldsymbol{x}^*) +\epsilon\|\boldsymbol{g}\|_2^2$，故 $\epsilon\|\boldsymbol{g}\|_2^2\le0$，即 $\boldsymbol{g}=\boldsymbol{0}$，于是 $\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$。$\square$

定理 1.1 把“梯度为零”换成“零属于次微分”，这是非光滑问题最优性理论的起点，也说明非光滑时不能照搬梯度下降：讲义 p.12–13 用 $f(u,v)=\max\{\frac12u^2+(v-1)^2,\frac12u^2+(v+1)^2\}=\frac12u^2+(1+|v|)^2$ 说明，带精确线搜索的梯度法从 $(2+2|\delta|,\delta)^T$ 出发迭代点趋于 $(2,0)^T$，而 $\partial f(2,0)=\{2\}\times[-2,2]$ 不含零向量，收敛到的是非稳定点。

## 2. 次梯度算法

把梯度换成任意次梯度，就得到次梯度算法：$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\boldsymbol{g}_k$，$\boldsymbol{g}_k\in\partial f(\boldsymbol{x}^k)$，$\alpha_k>0$ 为步长。讲义列出四种步长取法：固定步长 $\alpha_k=\alpha$；固定位移，即 $\alpha_k\|\boldsymbol{g}_k\|_2$ 为常数；消失步长 $\alpha_k\to0$ 且 $\sum_k\alpha_k=+\infty$；由某种线搜索确定。

!!! abstract "定理 2.1（次梯度法的 $O(1/\sqrt{k})$ 收敛率）"
    设 $f$ 凸，$R=\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$，且迭代过程中 $\|\boldsymbol{g}_k\|_2\le G$。给定迭代步数 $N$，取固定步长 $\alpha_k\equiv\alpha=R/(G\sqrt{N})$，则由 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha\boldsymbol{g}_k$ 生成的点满足
    
    $$f(\bar{\boldsymbol{x}}^N)-f^*\le\frac{RG}{\sqrt{N}},\qquad \bar{\boldsymbol{x}}^N=\arg\min_{0\le k\le N-1}f(\boldsymbol{x}^k).$$

??? note "证明"
    **要证**：在步长 $\alpha=R/(G\sqrt{N})$ 下，前 $N$ 步中最优函数值满足 $f(\bar{\boldsymbol{x}}^N)-f^*\le RG/\sqrt{N}$。
    
    展开平方得
    
    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2=\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-2\alpha\langle\boldsymbol{g}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle+\alpha^2\|\boldsymbol{g}_k\|_2^2,$$
    
    而次梯度不等式给出 $\langle\boldsymbol{g}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle\ge f(\boldsymbol{x}^k)-f^*$，故
    
    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-2\alpha\big(f(\boldsymbol{x}^k)-f^*\big)+\alpha^2G^2 .$$
    
    对 $k=0,\dots,N-1$ 求和，中间项相互抵消，得
    
    $$2\alpha\sum_{k=0}^{N-1}\big(f(\boldsymbol{x}^k)-f^*\big)\le R^2+\alpha^2G^2N\ \Longrightarrow\ \sum_{k=0}^{N-1}\big(f(\boldsymbol{x}^k)-f^*\big)\le\frac{R^2}{2\alpha}+\frac{\alpha G^2N}{2}.$$
    
    代入 $\alpha=R/(G\sqrt{N})$，右端两项都等于 $RG\sqrt{N}/2$，故总和不超过 $RG\sqrt{N}$；除以 $N$ 后最小值不超过平均值，即 $f(\bar{\boldsymbol{x}}^N)-f^*\le RG/\sqrt{N}$。$\square$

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
    **要证**：闭凸集上的投影是 1-Lipschitz 映射，即 $\|\boldsymbol{u}-\boldsymbol{v}\|_2\le\|\boldsymbol{x}-\boldsymbol{y}\|_2$，其中 $\boldsymbol{u}=\operatorname{Proj}_C(\boldsymbol{x})$、$\boldsymbol{v}=\operatorname{Proj}_C(\boldsymbol{y})$。
    
    由投影的最优性条件 $\boldsymbol{0}\in\boldsymbol{u}-\boldsymbol{x}+\partial I_C(\boldsymbol{u})$ 知 $\boldsymbol{x}-\boldsymbol{u}\in\partial I_C(\boldsymbol{u})$，按次梯度定义对一切 $\boldsymbol{z}\in C$ 有 $(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{z}-\boldsymbol{u})\le0$。取 $\boldsymbol{z}=\boldsymbol{v}$ 得 $(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{v}-\boldsymbol{u})\le0$；对称地 $(\boldsymbol{y}-\boldsymbol{v})^T(\boldsymbol{u}-\boldsymbol{v})\le0$。两式相加，利用 $\boldsymbol{u}-\boldsymbol{v}=-(\boldsymbol{v}-\boldsymbol{u})$ 得
    
    $$\|\boldsymbol{u}-\boldsymbol{v}\|_2^2\le(\boldsymbol{x}-\boldsymbol{y})^T(\boldsymbol{u}-\boldsymbol{v})\le\|\boldsymbol{x}-\boldsymbol{y}\|_2\|\boldsymbol{u}-\boldsymbol{v}\|_2,$$
    
    最后一步是 Cauchy–Schwarz 不等式；约去 $\|\boldsymbol{u}-\boldsymbol{v}\|_2>0$（为零时结论平凡）即得非扩张性。$\square$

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
    **要证**：(1) $\varphi(\boldsymbol{u})=h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$ 的最小点存在且唯一；(2) $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})\iff\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。
    
    (1) $h$ 闭凸保证 $\varphi$ 是闭函数，且 $\varphi$ 以 $1/t$ 强凸。强凸函数的所有下水平集有界，由 Weierstrass 定理 $\varphi$ 的最小点存在；强凸性保证最小点唯一。
    
    (2) $\varphi$ 的最优性条件是 $\boldsymbol{0}\in\partial h(\boldsymbol{u})+\frac{1}{t}(\boldsymbol{u}-\boldsymbol{x})$，即 $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。反之若 $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$，则对任意 $\boldsymbol{v}\in\operatorname{dom} h$ 有 $h(\boldsymbol{v})\ge h(\boldsymbol{u})+(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{v}-\boldsymbol{u})/t$，两边加上 $\frac{1}{2t}\|\boldsymbol{v}-\boldsymbol{x}\|_2^2$，并把 $\|\boldsymbol{v}-\boldsymbol{x}\|_2^2=\|\boldsymbol{v}-\boldsymbol{u}\|_2^2+2(\boldsymbol{v}-\boldsymbol{u})^T(\boldsymbol{u}-\boldsymbol{x})+\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$ 代入，得
    
    $$h(\boldsymbol{v})+\frac{1}{2t}\|\boldsymbol{v}-\boldsymbol{x}\|_2^2\ge h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{v}-\boldsymbol{u}\|_2^2+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2\ge h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2,$$
    
    即 $\boldsymbol{u}$ 是 $\varphi$ 的最小点，于是 $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})$。$\square$

!!! abstract "定理 4.2（$\ell_1$ 范数的邻近算子是软阈值）"
    设 $h(\boldsymbol{x})=\|\boldsymbol{x}\|_1$，$t>0$，则 $\operatorname{prox}_{th}$ 逐分量作用：
    
    $$\big[\operatorname{prox}_{th}(\boldsymbol{x})\big]_i=\operatorname{sgn}(x_i)\max\{|x_i|-t,\,0\},\qquad i=1,\dots,n.$$
    
    该算子把每个分量向零收缩 $t$，绝对值不超过 $t$ 的分量被直接置零，故称**软阈值**（soft thresholding）；它正是 LASSO 产生稀疏解的原因。

??? note "证明"
    **要证**：$\ell_1$ 范数的邻近算子把每个分量向零收缩 $t$ 并保留符号，即 $u=\operatorname{sgn}(x)\max\{|x|-t,0\}$ 逐分量成立。
    
    一维情形即 $\min_u\{t|u|+\frac12(u-x)^2\}$，由定理 4.1 的变分刻画 $x-u\in t\,\partial|u|$，而
    
    $$\partial|u|=\begin{cases}\{1\},&u>0,\\ [-1,1],&u=0,\\ \{-1\},&u<0.\end{cases}$$
    
    当 $x>t$ 时取 $u=x-t>0$，确有 $x-u=t\in t\,\partial|u|$；当 $x<-t$ 时取 $u=x+t<0$ 同理；当 $|x|\le t$ 时取 $u=0$，此时 $x\in[-t,t]=t\,\partial|u|$。三种情形合并即 $u=\operatorname{sgn}(x)\max\{|x|-t,0\}$。由于 $\|\cdot\|_1$ 与 $\frac12\|\cdot\|_2^2$ 都可分离变量，$\mathbb{R}^n$ 上的问题逐分量解耦，结论对每个坐标成立。$\square$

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
    **目标**：把定义 5.1 的迭代改写成“对 $f$ 显式、对 $h$ 隐式”的二次模型极小化，并读出其中的次梯度关系。
    
    记 $\hat{\boldsymbol{x}}^k=\boldsymbol{x}^k-t_k\boldsymbol{g}_k$。由定义 4.1，$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{u}}\{h(\boldsymbol{u})+\frac{1}{2t_k}\|\boldsymbol{u}-\hat{\boldsymbol{x}}^k\|_2^2\}$。把
    
    $$\|\boldsymbol{u}-\hat{\boldsymbol{x}}^k\|_2^2=\|\boldsymbol{u}-\boldsymbol{x}^k\|_2^2+2t_k\boldsymbol{g}_k^T(\boldsymbol{u}-\boldsymbol{x}^k)+t_k^2\|\boldsymbol{g}_k\|_2^2$$
    
    代入并除以 $2t_k$，末项 $\frac{t_k}{2}\|\boldsymbol{g}_k\|_2^2$ 与 $\boldsymbol{u}$ 无关，可以丢掉，即得命题 5.1 的第一式：用 $f$ 在 $\boldsymbol{x}^k$ 处的线性化加上曲率 $1/t_k$ 的二次项代替 $f$，再对 $h$ 精确求解。再由定理 4.1 的变分刻画，$\boldsymbol{x}^k-\boldsymbol{x}^{k+1}\in t_k\partial h(\boldsymbol{x}^{k+1})+t_k\boldsymbol{g}_k$，故存在 $\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$ 使 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-t_k\boldsymbol{g}_k-t_k\boldsymbol{s}_k$。
    
    **结论**：对光滑部分取显式（前向）梯度步、对非光滑部分取隐式（后向）梯度步，故该法也称前向–后向分裂（forward–backward splitting）。$\square$

!!! abstract "定理 5.1（固定步长近似点梯度法的 $O(1/k)$ 收敛率）"
    设 $f$ 凸且 $L$-光滑，$h$ 为适当闭凸函数，$\psi$ 的最小值 $\psi^*$ 在 $\boldsymbol{x}^*$ 处取到，步长取定 $t_k\equiv t\le1/L$。则由定义 5.1 生成的序列满足
    
    $$\psi(\boldsymbol{x}^k)-\psi^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2kt},\qquad k\ge1.$$
    
    对比定理 2.1，$O(1/k)$ 优于次梯度法的 $O(1/\sqrt{k})$，这正是引入邻近算子的回报。

??? note "证明"
    **要证**：在 $t\le1/L$ 下，$\psi(\boldsymbol{x}^k)-\psi^*\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2kt)$。
    
    记 $\boldsymbol{G}_k=(\boldsymbol{x}^k-\boldsymbol{x}^{k+1})/t$，由命题 5.1 有 $\boldsymbol{G}_k=\nabla f(\boldsymbol{x}^k)+\boldsymbol{s}_k$，$\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$。对任意 $\boldsymbol{u}$，由 $h$ 的凸性 $h(\boldsymbol{x}^{k+1})\le h(\boldsymbol{u})+\langle\boldsymbol{G}_k-\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^{k+1}-\boldsymbol{u}\rangle$，由 $f$ 的 $L$-光滑性 $f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)+\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\rangle+\frac L2\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\|_2^2$，由 $f$ 的凸性 $f(\boldsymbol{x}^k)\le f(\boldsymbol{u})-\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{u}-\boldsymbol{x}^k\rangle$。三式相加并用 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^k=-t\boldsymbol{G}_k$ 消去所有 $\nabla f(\boldsymbol{x}^k)$ 的项，得三点点估计
    
    $$\psi(\boldsymbol{x}^{k+1})\le\psi(\boldsymbol{u})+\langle\boldsymbol{G}_k,\boldsymbol{x}^k-\boldsymbol{u}\rangle-t\Big(1-\frac{Lt}{2}\Big)\|\boldsymbol{G}_k\|_2^2,\qquad\forall\boldsymbol{u}.$$
    
    取 $\boldsymbol{u}=\boldsymbol{x}^k$ 得下降性 $\psi(\boldsymbol{x}^{k+1})\le\psi(\boldsymbol{x}^k)$；取 $\boldsymbol{u}=\boldsymbol{x}^*$ 并利用 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-t\boldsymbol{G}_k$ 的恒等式
    
    $$\langle\boldsymbol{G}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle=\frac{1}{2t}\big(\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\big)+\frac{t}{2}\|\boldsymbol{G}_k\|_2^2,$$
    
    以及 $t\le1/L$ 蕴含 $1-\frac{Lt}{2}\ge\frac12$，便得到单步估计 $\psi(\boldsymbol{x}^{k+1})-\psi^*\le\frac{1}{2t}\big(\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\big)$。对 $k=0,\dots,N-1$ 求和得 $\sum_{k=1}^{N}\big(\psi(\boldsymbol{x}^k)-\psi^*\big)\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2t)$；再由下降性 $\psi(\boldsymbol{x}^N)\le\psi(\boldsymbol{x}^k)$（$k\le N$），有
    
    $$\psi(\boldsymbol{x}^N)-\psi^*\le\frac1N\sum_{k=1}^{N}\big(\psi(\boldsymbol{x}^k)-\psi^*\big)\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2Nt},$$
    
    把 $N$ 换成任意正整数 $k$ 即得所证收敛率。$\square$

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
    **目标**：由上面的差分格式导出 $\ddot{\boldsymbol{X}}+\frac3\tau\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$ 及初值条件。
    
    令 $\tau=k\sqrt s$，则 $\boldsymbol{x}^k\approx\boldsymbol{X}(\tau)$、$\boldsymbol{x}^{k\pm1}\approx\boldsymbol{X}(\tau\pm\sqrt s)$。Taylor 展开给出
    
    $$\frac{\boldsymbol{x}^{k+1}-\boldsymbol{x}^k}{\sqrt s}=\dot{\boldsymbol{X}}+\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}+o(\sqrt s),\qquad \frac{\boldsymbol{x}^{k}-\boldsymbol{x}^{k-1}}{\sqrt s}=\dot{\boldsymbol{X}}-\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}+o(\sqrt s),$$
    
    又 $\frac{k-1}{k+2}=1-\frac3k+\mathcal{O}(1/k^2)=1-\frac{3\sqrt s}{\tau}+\mathcal{O}(s)$，且 $\sqrt s\nabla f(\boldsymbol{y}^k)=\sqrt s\nabla f(\boldsymbol{X}(\tau))+o(\sqrt s)$。代入命题 6.1 的格式并比较 $\sqrt s$ 的一次项：
    
    $$\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}=-\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}-\frac{3\sqrt s}{\tau}\dot{\boldsymbol{X}}-\sqrt s\nabla f(\boldsymbol{X})+o(\sqrt s),$$
    
    两边除以 $\sqrt s$ 即 $\ddot{\boldsymbol{X}}+\frac3\tau\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$；$k=1$ 时 $(\boldsymbol{x}^2-\boldsymbol{x}^1)/\sqrt s=-\sqrt s\nabla f(\boldsymbol{y}^1)=o(1)$，故 $\dot{\boldsymbol{X}}(0)=0$。
    
    **结论**：Nesterov 加速的连续极限是阻尼系数 $3/\tau$ 的二阶方程；$r=3$ 是保证 $\mathcal{O}(1/\tau^2)$ 收敛的最小常数（换成任意 $r\ge3$ 仍收敛，见 Su–Boyd–Candès 2016）。$\square$

!!! abstract "定理 6.3（连续极限的 $O(1/\tau^2)$ 收敛率）"
    设 $\boldsymbol{X}(\tau)$ 是命题 6.1 中 ODE 的解，$f$ 凸。则对任意 $\tau>0$，
    
    $$f(\boldsymbol{X}(\tau))-f^*\le\frac{2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{\tau^2}.$$

??? note "证明"
    **要证**：$f(\boldsymbol{X}(\tau))-f^*\le2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/\tau^2$，用 Lyapunov 函数的单调性实现。
    
    定义 $E(\tau)=\tau^2\big(f(\boldsymbol{X})-f^*\big)+2\big\|\boldsymbol{X}+\frac\tau2\dot{\boldsymbol{X}}-\boldsymbol{x}^*\big\|_2^2$。沿 ODE 求导并用 $\frac\tau2\ddot{\boldsymbol{X}}=-\frac32\dot{\boldsymbol{X}}-\frac\tau2\nabla f(\boldsymbol{X})$：
    
    $$\dot E=2\tau(f(\boldsymbol{X})-f^*)+\tau^2\big\langle\nabla f(\boldsymbol{X}),\dot{\boldsymbol{X}}\big\rangle+4\Big\langle\boldsymbol{X}+\frac\tau2\dot{\boldsymbol{X}}-\boldsymbol{x}^*,\ \frac32\dot{\boldsymbol{X}}+\frac\tau2\ddot{\boldsymbol{X}}\Big\rangle,$$
    
    把第二处内积的后一项换成 $-\frac\tau2\nabla f(\boldsymbol{X})$，得到 $-2\tau\big\langle\boldsymbol{X}-\boldsymbol{x}^*,\nabla f(\boldsymbol{X})\big\rangle-\tau^2\big\langle\dot{\boldsymbol{X}},\nabla f(\boldsymbol{X})\big\rangle$，与前一内积恰好抵消，于是
    
    $$\dot E=2\tau\big(f(\boldsymbol{X})-f^*\big)-2\tau\big\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\big\rangle\le0,$$
    
    最后一步是凸性 $f(\boldsymbol{x}^*)\ge f(\boldsymbol{X})+\langle\nabla f(\boldsymbol{X}),\boldsymbol{x}^*-\boldsymbol{X}\rangle$。故 $E$ 关于 $\tau$ 不增；又 $\|\boldsymbol{X}+\frac\tau2\dot{\boldsymbol{X}}-\boldsymbol{x}^*\|_2^2\ge0$，$E(0)=2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$，故
    
    $$f(\boldsymbol{X}(\tau))-f^*\le\frac{E(\tau)}{\tau^2}\le\frac{E(0)}{\tau^2}=\frac{2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{\tau^2}.$$
    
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