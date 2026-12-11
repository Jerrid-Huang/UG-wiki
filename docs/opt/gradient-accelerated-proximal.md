# 邻近算子与近似点梯度法

复合问题 $\min\ f(\boldsymbol{x})+h(\boldsymbol{x})$ 里 $f$ 光滑、$h$ 非光滑但结构简单（$\ell_1$ 范数、指示函数、核范数）。本页先给出邻近算子这一“把 $h$ 一次解到最优”的算子及其变分刻画，再把它与梯度步拼成近似点梯度法（ISTA），并说明复合问题的速率为什么能从 $O(1/\sqrt{k})$ 提高到 $O(1/k)$。

!!! tip "前置与后续"
    前置：[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)（次微分、投影与投影梯度法）、[凸函数](convex-functions.md) 的强凸性与一阶条件、[梯度下降法](gradient-descent.md) 的 $L$-光滑下降引理、[凸集](convex-sets.md) 的指示函数与法锥。后续：[重球法与 Nesterov 加速](gradient-accelerated-momentum.md) 把动量与外推加到这里的迭代上，得到 LASSO 与矩阵补全常用的 FISTA；应用背景见[最小二乘问题](../math/numerical-linear-algebra/least-squares.md) 与[奇异值分解与低秩逼近](../math/numerical-linear-algebra/svd.md)。全区的阅读顺序见[最优化](index.md)。
## 1. 邻近算子

非光滑项 $h$ 虽然不能求梯度，但它往往结构简单（$\ell_1$ 范数、指示函数、核范数）；只要能把握住“$h$ 尽量小”与“离当前点尽量近”这两个要求，就仍能把它化成一次子问题求解——这就是邻近算子的出发点。

!!! abstract "定义 1.1（邻近算子）"
    设 $h:\mathbb{R}^n\to\mathbb{R}\cup\{+\infty\}$ 为闭凸函数，$t>0$。点 $\boldsymbol{x}$ 处的**邻近算子**（proximal operator）为

    $$\operatorname{prox}_{th}(\boldsymbol{x})=\arg\min_{\boldsymbol{u}}\left\{h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2\right\}.$$

$t=1$ 时简记为 $\operatorname{prox}_h(\boldsymbol{x})$；$h$ 取闭凸集 $C$ 的指示函数时它退化为投影。参数 $t$ 权衡“$h$ 要小”与“离 $\boldsymbol{x}$ 要近”这两个目标：$t$ 越大越强调 $h$ 小，$t\to0^{+}$ 时 $\operatorname{prox}_{th}(\boldsymbol{x})\to\boldsymbol{x}$。

## 2. 邻近算子的良定义与变分刻画

!!! abstract "定理 2.1（邻近算子的良定义与变分刻画）"
    设 $h$ 为适当闭凸函数。则

    1. 对任意 $\boldsymbol{x}$，$\operatorname{prox}_{th}(\boldsymbol{x})$ 存在且唯一；
    2. $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})$ 当且仅当 $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。

??? note "证明"
    **要证**：(1) $\varphi(\boldsymbol{u})=h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$ 的最小点存在且唯一；(2) $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})$ 当且仅当 $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。

    **已知**：$h$ 为适当闭凸函数、$t>0$；正常凸函数有仿射下界（存在 $\boldsymbol{s},c$ 使 $h(\boldsymbol{u})\ge\boldsymbol{s}^T\boldsymbol{u}+c$，即凸函数不会下降得比线性更快）；$\varphi$ 以 $1/t$ 强凸（二次项的强凸模为 $1/t$，见[凸函数](convex-functions.md) 定义 1.4）；Weierstrass 定理（下半连续函数在非空紧集上取到最小值）；[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定理 1.1（$\boldsymbol{0}\in\partial f(\boldsymbol{x}^*)$ 即全局极小）。

    **第一步（存在性：$\varphi$ 强制增长，故下水平集有界，再用 Weierstrass）**：取 $\boldsymbol{s},c$ 为 $h$ 的仿射下界，则 $\varphi(\boldsymbol{u})\ge\boldsymbol{s}^T\boldsymbol{u}+c+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2\to+\infty$（$\|\boldsymbol{u}\|_2\to\infty$ 时二次项增长更快），故每个下水平集 $\{\varphi\le M\}$ 有界；又 $\varphi$ 闭（$h$ 闭、二次项连续）且下水平集非空（取 $\boldsymbol{u}\in\operatorname{dom} h$、$M=\varphi(\boldsymbol{u})$），故该水平集紧，Weierstrass 给出最小值点。

    **第二步（唯一性：中点会更小）**：设 $\boldsymbol{u}_1\ne\boldsymbol{u}_2$ 都取到最小值 $\varphi^*$。强凸性在 $\lambda=\frac12$ 处的形式是 $\varphi\big(\frac{\boldsymbol{u}_1+\boldsymbol{u}_2}{2}\big)\le\frac12\varphi(\boldsymbol{u}_1)+\frac12\varphi(\boldsymbol{u}_2)-\frac{1}{8t}\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2^2<\varphi^*$，矛盾；故最小点唯一。

    **第三步（等价刻画：把二次项配方到 $h$ 的次梯度不等式中，残差与修正项分离）**：这一步是定理的实质，且不需要次微分的和规则。由恒等式

    $$\varphi(\boldsymbol{v})-\varphi(\boldsymbol{u})=\Big[h(\boldsymbol{v})-h(\boldsymbol{u})-\frac{1}{t}(\boldsymbol{x}-\boldsymbol{u})^T(\boldsymbol{v}-\boldsymbol{u})\Big]+\frac{1}{2t}\|\boldsymbol{v}-\boldsymbol{u}\|_2^2 ,$$

    方括号正是「$\frac{1}{t}(\boldsymbol{x}-\boldsymbol{u})$ 作为 $h$ 在 $\boldsymbol{u}$ 处次梯度的残差」，它对一切 $\boldsymbol{v}$ 非负 $\iff$ $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。若如此，则 $\varphi(\boldsymbol{v})\ge\varphi(\boldsymbol{u})$，即 $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})$。反之，若 $\boldsymbol{u}$ 是 $\varphi$ 的最小点而某个 $\boldsymbol{v}$ 使方括号为负，令 $\boldsymbol{u}_\lambda=\boldsymbol{u}+\lambda(\boldsymbol{v}-\boldsymbol{u})$：由 $h$ 的凸性，方括号在 $\boldsymbol{u}_\lambda$ 处不超过原方括号的 $\lambda$ 倍，仍为负，而修正项 $\frac{1}{2t}\|\boldsymbol{u}_\lambda-\boldsymbol{u}\|_2^2=\frac{\lambda^2}{2t}\|\boldsymbol{v}-\boldsymbol{u}\|_2^2$ 是 $\lambda$ 的二阶小量，$\lambda>0$ 充分小时 $\varphi(\boldsymbol{u}_\lambda)<\varphi(\boldsymbol{u})$，与最小性矛盾。

    **结论**：$\operatorname{prox}_{th}(\boldsymbol{x})$ 存在唯一，且 $\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})\iff\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。$\square$

## 3. $\ell_1$ 范数的邻近算子：软阈值

!!! abstract "定理 3.1（$\ell_1$ 范数的邻近算子是软阈值）"
    设 $h(\boldsymbol{x})=\|\boldsymbol{x}\|_1$，$t>0$，则 $\operatorname{prox}_{th}$ 逐分量作用：

    $$\big[\operatorname{prox}_{th}(\boldsymbol{x})\big]_i=\operatorname{sgn}(x_i)\max\{|x_i|-t,\,0\},\qquad i=1,\dots,n.$$

    该算子把每个分量向零收缩 $t$，绝对值不超过 $t$ 的分量被直接置零，故称**软阈值**（soft thresholding）；它正是 LASSO 产生稀疏解的原因。

??? note "证明"
    **要证**：$[\operatorname{prox}_{th}(\boldsymbol{x})]_i=\operatorname{sgn}(x_i)\max\{|x_i|-t,0\}$ 对 $i=1,\dots,n$ 逐分量成立。

    **已知**：定理 2.1（变分刻画与唯一性）、第 1 节给出的 $\partial|u|$ 公式（$u>0$ 时为 $\{1\}$、$u=0$ 时为 $[-1,1]$、$u<0$ 时为 $\{-1\}$）；$\ell_1$ 范数与 $\frac12\|\cdot\|_2^2$ 都按坐标分离。

    **第一步（解耦：$\mathbb{R}^n$ 上的问题拆成 $n$ 个一元问题）**：此时目标函数是 $\sum_i\big(t|u_i|+\frac12(u_i-x_i)^2\big)$，即各坐标一元函数之和，对每个坐标分别取极小，把这些极小点拼起来就是全局极小（各一元极小点存在且唯一）。故只需解 $\min_u\{t|u|+\frac12(u-x)^2\}$。

    **第二步（用定理 2.1 的变分刻画代替求导，写出 $t\,\partial|u|$）**：一元问题的最优性条件是 $x-u\in t\,\partial|u|$，其中

    $$\partial|u|=\begin{cases}\{1\},&u>0,\\ [-1,1],&u=0,\\ \{-1\},&u<0.\end{cases}$$

    **第三步（分三种情形把 $u$ 算出来，再合并成一个公式）**：$x>t$ 时取 $u=x-t>0$，则 $x-u=t\in t\,\partial|u|=\{t\}$；$x<-t$ 时取 $u=x+t<0$，则 $x-u=-t\in\{-t\}$；$|x|\le t$ 时取 $u=0$，则 $x\in[-t,t]=t\,\partial|u|$。这三种情形分别落在 $u>0$、$u<0$、$u=0$，既无遗漏也无重叠，故解唯一（定理 2.1(1)），并能合并写成 $u=\operatorname{sgn}(x)\max\{|x|-t,0\}$：$x>t$ 时右端为 $x-t$，$x<-t$ 时为 $x+t$，$|x|\le t$ 时为 $0$。

    **结论**：软阈值逐分量作用，绝对值不超过 $t$ 的分量被精确置零，这正是 LASSO 产生稀疏解的原因。$\square$

## 4. 复合优化问题与近似点梯度法（ISTA）

!!! abstract "定义 4.1（复合优化问题与近似点梯度法）"
    考虑**复合优化问题**（composite optimization）

    $$\min_{\boldsymbol{x}\in\mathbb{R}^n}\ \psi(\boldsymbol{x})=f(\boldsymbol{x})+h(\boldsymbol{x}),$$

    其中 $f$ 凸且 $\nabla f$ 为 $L$-Lipschitz 连续（$\operatorname{dom} f=\mathbb{R}^n$），$h$ 为适当闭凸函数且邻近算子容易计算。给定步长 $t_k>0$，**近似点梯度法**（proximal gradient method，复合凸问题中也称 ISTA）的迭代为

    $$\boldsymbol{x}^{k+1}=\operatorname{prox}_{t_kh}\big(\boldsymbol{x}^k-t_k\nabla f(\boldsymbol{x}^k)\big).$$

LASSO 是标准例子：$f(\boldsymbol{x})=\frac12\|\boldsymbol{Ax}-\boldsymbol{b}\|_2^2$、$h(\boldsymbol{x})=\mu\|\boldsymbol{x}\|_1$，此时 $\nabla f(\boldsymbol{x})=\boldsymbol{A}^T(\boldsymbol{Ax}-\boldsymbol{b})$，$\operatorname{prox}_{t\mu\|\cdot\|_1}$ 由定理 3.1 给出，一步迭代就是“先做梯度下降、再做软阈值”。

## 5. 一次迭代等价于二次模型的极小化

!!! abstract "命题 5.1（一次迭代等价于二次模型的极小化）"
    记 $\boldsymbol{g}_k=\nabla f(\boldsymbol{x}^k)$。定义 4.1 的迭代等价于

    $$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{u}}\left\{h(\boldsymbol{u})+f(\boldsymbol{x}^k)+\boldsymbol{g}_k^T(\boldsymbol{u}-\boldsymbol{x}^k)+\frac{1}{2t_k}\|\boldsymbol{u}-\boldsymbol{x}^k\|_2^2\right\},$$

    并且存在 $\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$ 使 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-t_k\boldsymbol{g}_k-t_k\boldsymbol{s}_k$。

??? note "推导"
    **目标**：把定义 4.1 的迭代改写为「对 $f$ 线性化、对 $h$ 隐式」的二次模型极小化，并读出其中的次梯度关系。

    **已知**：定义 1.1（邻近算子）、定理 2.1(2) 的变分刻画、定义 4.1 的迭代 $\boldsymbol{x}^{k+1}=\operatorname{prox}_{t_kh}(\boldsymbol{x}^k-t_k\boldsymbol{g}_k)$，其中 $\boldsymbol{g}_k=\nabla f(\boldsymbol{x}^k)$。

    **第一步（记 $\hat{\boldsymbol{x}}^k=\boldsymbol{x}^k-t_k\boldsymbol{g}_k$，把 prox 的平方项展开）**：这样 prox 的自变量就与 $\boldsymbol{x}^k$ 只差一个梯度步，展开后 $\boldsymbol{g}_k$ 会变成一个线性项。由 $\boldsymbol{u}-\hat{\boldsymbol{x}}^k=(\boldsymbol{u}-\boldsymbol{x}^k)+t_k\boldsymbol{g}_k$，

    $$\|\boldsymbol{u}-\hat{\boldsymbol{x}}^k\|_2^2=\|\boldsymbol{u}-\boldsymbol{x}^k\|_2^2+2t_k\boldsymbol{g}_k^T(\boldsymbol{u}-\boldsymbol{x}^k)+t_k^2\|\boldsymbol{g}_k\|_2^2 .$$

    **第二步（除以 $2t_k$ 并丢掉与 $\boldsymbol{u}$ 无关的项，得到二次模型）**：这一步把「离 $\hat{\boldsymbol{x}}^k$ 近」翻译成「离 $\boldsymbol{x}^k$ 近 + 沿 $-\boldsymbol{g}_k$ 的线性项」；末项 $t_k^2\|\boldsymbol{g}_k\|_2^2/(2t_k)$ 不含 $\boldsymbol{u}$，删去不改变极小点，于是得到命题 5.1 的第一式

    $$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{u}}\Big\{h(\boldsymbol{u})+f(\boldsymbol{x}^k)+\boldsymbol{g}_k^T(\boldsymbol{u}-\boldsymbol{x}^k)+\frac{1}{2t_k}\|\boldsymbol{u}-\boldsymbol{x}^k\|_2^2\Big\} ,$$

    即对光滑部分 $f$ 用线性化加曲率 $1/t_k$ 的二次项代替，对 $h$ 精确求解。

    **第三步（由定理 2.1(2) 读出次梯度关系）**：把 $\hat{\boldsymbol{x}}^k$ 当作定理 2.1 中的 $\boldsymbol{x}$、$\boldsymbol{x}^{k+1}$ 当作 $\boldsymbol{u}$，得 $\hat{\boldsymbol{x}}^k-\boldsymbol{x}^{k+1}\in t_k\,\partial h(\boldsymbol{x}^{k+1})$；代入 $\hat{\boldsymbol{x}}^k=\boldsymbol{x}^k-t_k\boldsymbol{g}_k$ 并除以 $t_k>0$，得 $\boldsymbol{x}^k-\boldsymbol{x}^{k+1}-t_k\boldsymbol{g}_k\in t_k\,\partial h(\boldsymbol{x}^{k+1})$，即存在 $\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$ 使 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-t_k\boldsymbol{g}_k-t_k\boldsymbol{s}_k$。

    **结论**：迭代等于「$f$ 线性化 + 曲率 $1/t_k$ 的二次项 + 对 $h$ 精确求解」，且光滑部分取显式（前向）梯度步、非光滑部分取隐式（后向）梯度步，故也称前向–后向分裂。$\square$

## 6. 固定步长下的 $O(1/k)$ 收敛率与步长选择

!!! abstract "定理 6.1（固定步长近似点梯度法的 $O(1/k)$ 收敛率）"
    设 $f$ 凸且 $L$-光滑，$h$ 为适当闭凸函数，$\psi$ 的最小值 $\psi^*$ 在 $\boldsymbol{x}^*$ 处取到，步长取定 $t_k\equiv t\le1/L$。则由定义 4.1 生成的序列满足

    $$\psi(\boldsymbol{x}^k)-\psi^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2kt},\qquad k\ge1.$$

    对比次梯度法的 $O(1/\sqrt{k})$（[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定理 3.1），$O(1/k)$ 高一阶，这正是引入邻近算子的回报。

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

    **结论**：$\psi(\boldsymbol{x}^k)-\psi^*\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2kt)$，比次梯度法的 $O(1/\sqrt{k})$ 高一阶。$\square$

步长可取固定值 $t\le1/L$；$L$ 未知时可用线搜索 $f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)+\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\rangle+\frac{1}{2t_k}\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\|_2^2$，或用 BB 步长 $t_k^{\mathrm{BB1}}=\boldsymbol{s}_{k-1}^T\boldsymbol{y}_{k-1}/\|\boldsymbol{y}_{k-1}\|_2^2$、$t_k^{\mathrm{BB2}}=\|\boldsymbol{s}_{k-1}\|_2^2/(\boldsymbol{s}_{k-1}^T\boldsymbol{y}_{k-1})$ 作为 $t_k$ 的初值再配非单调线搜索，其中 $\boldsymbol{s}_{k-1}=\boldsymbol{x}^k-\boldsymbol{x}^{k-1}$、$\boldsymbol{y}_{k-1}=\nabla f(\boldsymbol{x}^k)-\nabla f(\boldsymbol{x}^{k-1})$。

## 例题

!!! example "例 1（软阈值、稀疏性与 LASSO 的一步解）"
    取 $\boldsymbol{A}=\boldsymbol{I}$、$\boldsymbol{b}=(3,-1)^T$，用近似点梯度法求解 $\min_{\boldsymbol{x}}\mu\|\boldsymbol{x}\|_1+\frac12\|\boldsymbol{x}-\boldsymbol{b}\|_2^2$，初值 $\boldsymbol{x}^0=\boldsymbol{0}$、步长 $t=1$。分别对 $\mu=0.5$ 与 $\mu=1.5$ 求 $\boldsymbol{x}^1$，并验证最优性。

??? note "解答"
    此时 $f(\boldsymbol{x})=\frac12\|\boldsymbol{x}-\boldsymbol{b}\|_2^2$、$L=1$，故 $t=1/L$ 合法且 $\nabla f(\boldsymbol{0})=-\boldsymbol{b}$，第一步 $\boldsymbol{y}=(0,0)+(3,-1)=(3,-1)^T$，再做软阈值 $\boldsymbol{x}^1=\operatorname{sgn}(\boldsymbol{y})\max\{|\boldsymbol{y}|-t\mu,0\}$（逐分量）。

    $\mu=0.5$：$\boldsymbol{x}^1=(2.5,-0.5)^T$，两个分量都没被置零。$\mu=1.5$：$\boldsymbol{x}^1=(1.5,0)^T$，第二分量因 $|-1|<1.5$ 被置零——稀疏解由此产生，而最小二乘解 $(3,-1)^T$ 是稠密的。

    由于 $\boldsymbol{A}=\boldsymbol{I}$ 问题按坐标解耦，$\boldsymbol{x}^1$ 就是最优解。直接验证 $\mu=1.5$ 的情形：$\nabla f(\boldsymbol{x}^1)=\boldsymbol{x}^1-\boldsymbol{b}=(-1.5,1)^T$，而 $1.5\,\partial\|\boldsymbol{x}^1\|_1=\{1.5\}\times[-1.5,1.5]$，取第二分量的次梯度 $-1$ 便有 $(-1.5,1)+(1.5,-1)=\boldsymbol{0}$，即 $\boldsymbol{0}\in\partial\psi(\boldsymbol{x}^1)$。

!!! example "例 2（核范数的邻近算子是奇异值软阈值）"
    记 $\|\boldsymbol{X}\|_*=\sum_i\sigma_i(\boldsymbol{X})$ 为核范数（$\sigma_i$ 为奇异值）。说明 $\operatorname{prox}_{t\|\cdot\|_*}$ 对奇异值做软阈值，并对对角矩阵 $\boldsymbol{X}=\operatorname{diag}(5,1)$、$t=2$ 算出结果。

??? note "解答"
    对一般 $\boldsymbol{X}$，把问题化到对角情形即可：核范数只依赖奇异值，而 Frobenius 范数 $\|\cdot\|_F$ 在正交变换下不变，故由奇异值分解 $\boldsymbol{X}=\boldsymbol{U}\operatorname{diag}(\boldsymbol{\sigma})\boldsymbol{V}^T$ 得 $\operatorname{prox}_{t\|\cdot\|_*}(\boldsymbol{X})=\boldsymbol{U}\operatorname{diag}\big(\operatorname{prox}_{t\|\cdot\|_1}(\boldsymbol{\sigma})\big)\boldsymbol{V}^T$，即对奇异值逐个做软阈值（定理 3.1）。

    对角情形可直接算：$\boldsymbol{X}=\operatorname{diag}(5,1)$ 的两个对角线元就是它的奇异值，问题按对角线元解耦成两个一元软阈值问题，$\max\{5-2,0\}=3$ 与 $\max\{1-2,0\}=0$，故 $\operatorname{prox}_{2\|\cdot\|_*}(\boldsymbol{X})=\operatorname{diag}(3,0)$。第二个奇异值被精确置零，矩阵的秩从 $2$ 降到 $1$——低秩逼近与矩阵补全正是靠这一性质得到低秩解。

## 习题

1. 设 $C$ 为非空闭凸集，$I_C$ 为其指示函数。证明 $\operatorname{prox}_{tI_C}(\boldsymbol{x})=\operatorname{Proj}_C(\boldsymbol{x})$，并说明投影梯度法是近似点梯度法的特例。
2. 求 $\operatorname{prox}_{0.3\|\cdot\|_1}(\boldsymbol{x})$，$\boldsymbol{x}=(2,-1,0.5)^T$，并指出被置零的分量。
3. 设 $h$ 为适当闭凸函数，$t>0$，$\boldsymbol{u}_i=\operatorname{prox}_{th}(\boldsymbol{x}_i)$（$i=1,2$）。用定理 2.1(2) 的变分刻画证明邻近算子是非扩张的：$\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2\le\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2$。

??? note "习题答案"
    **1.** $\operatorname{prox}_{tI_C}$ 的极小化目标是 $I_C(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$，它在 $C$ 外取 $+\infty$，在 $C$ 上等于 $\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$，故最小点恰为 $\arg\min_{\boldsymbol{z}\in C}\|\boldsymbol{x}-\boldsymbol{z}\|_2=\operatorname{Proj}_C(\boldsymbol{x})$。在定义 4.1 中取 $h=I_C$，迭代即 $\boldsymbol{x}^{k+1}=\operatorname{Proj}_C(\boldsymbol{x}^k-t_k\nabla f(\boldsymbol{x}^k))$。

    **2.** 逐分量软阈值：$\max\{2-0.3,0\}=1.7$、$\operatorname{sgn}(-1)\max\{1-0.3,0\}=-0.7$、$\max\{0.5-0.3,0\}=0.2$，故结果为 $(1.7,-0.7,0.2)^T$，没有分量被置零（三个绝对值都大于 $0.3$）。

    **3.** 由定理 2.1(2)，$\boldsymbol{x}_i-\boldsymbol{u}_i\in t\,\partial h(\boldsymbol{u}_i)$，即 $\boldsymbol{s}_i=(\boldsymbol{x}_i-\boldsymbol{u}_i)/t\in\partial h(\boldsymbol{u}_i)$。次梯度的定义（[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定义 1.1）给出 $h(\boldsymbol{u}_2)\ge h(\boldsymbol{u}_1)+\langle\boldsymbol{s}_1,\boldsymbol{u}_2-\boldsymbol{u}_1\rangle$ 与 $h(\boldsymbol{u}_1)\ge h(\boldsymbol{u}_2)+\langle\boldsymbol{s}_2,\boldsymbol{u}_1-\boldsymbol{u}_2\rangle$；两式相加得 $\langle\boldsymbol{s}_1-\boldsymbol{s}_2,\boldsymbol{u}_1-\boldsymbol{u}_2\rangle\ge0$，把 $\boldsymbol{s}_i$ 代入并乘 $t>0$：

    $$\langle(\boldsymbol{x}_1-\boldsymbol{u}_1)-(\boldsymbol{x}_2-\boldsymbol{u}_2),\, \boldsymbol{u}_1-\boldsymbol{u}_2\rangle\ge0 .$$

    展开得 $\langle\boldsymbol{x}_1-\boldsymbol{x}_2,\boldsymbol{u}_1-\boldsymbol{u}_2\rangle\ge\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2^2$，再用 Cauchy–Schwarz 不等式得 $\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2\ge\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2^2$。若 $\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2>0$，两端同除以这个正数；若 $\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2=0$，结论化成 $0\le\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2$，由范数非负成立。

## 相关页面

- 前置：[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)、[梯度下降法](gradient-descent.md)、[凸函数](convex-functions.md)
- 同组：[重球法与 Nesterov 加速](gradient-accelerated-momentum.md)（把外推加到这里的迭代上）
- 概览：[梯度类方法与加速](gradient-accelerated.md)、栏目索引：[最优化](index.md)
- 应用：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)（LASSO）、[奇异值分解与低秩逼近](../math/numerical-linear-algebra/svd.md)（核范数与矩阵补全）
- 相关：[对偶算法](dual-algorithms.md)（近似点步与分裂）、[交替方向乘子法](admm.md)
