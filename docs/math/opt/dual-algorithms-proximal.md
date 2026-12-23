# 对偶近似点梯度法

复合问题 $\min_{\boldsymbol{x}} f(\boldsymbol{x})+h(A\boldsymbol{x})$ 的困难在于 $h(A\boldsymbol{x})$ 一般没有可算的邻近算子；转到对偶侧后，非光滑项变成 $h^{*}$，它的近似点算子往往有闭式解。本页只在对偶变量上做近似点梯度：先沿光滑项 $-f^{*}(-A^{\top}\boldsymbol{z})$ 梯度上升，再对 $h^{*}$ 做一次近似点映射，并用 Moreau 分解还原原始变量，同时给出对偶目标值的 $\mathcal{O}(1/k)$ 速率。当 $h$ 是范数或分块范数之和时，非光滑步退化为一次投影，这是本页的落点。

!!! tip "前置与后续"
    前置：原–对偶问题的构造、$f^{*}$ 的光滑性与光滑性常数见[从原问题到对偶问题](dual-algorithms-dual-problem.md)，邻近算子与近似点梯度法见[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)。
    后续：不要求 $f$ 强凸的[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md)，以及从增广拉格朗日侧导出同一迭代的[增广拉格朗日函数法](alm.md)。

## 1. 从对偶次梯度法到近似点格式

以下设 $f$ 为 $\mu$-强凸的适当闭函数，$h$ 为适当闭凸函数，$A\in\mathbb{R}^{m\times n}$，并沿用[从原问题到对偶问题](dual-algorithms-dual-problem.md) 的记号：原问题 $\min_{\boldsymbol{x}}f(\boldsymbol{x})+h(A\boldsymbol{x})$ 的对偶问题是

$$(D)\quad \max_{\boldsymbol{z}}\ \varphi(\boldsymbol{z})=-f^{*}(-A^{\top}\boldsymbol{z})-h^{*}(\boldsymbol{z}).$$

由该页的定理 3.1，$f^{*}$ 可微；由该页的命题 4.1，$g(\boldsymbol{z})=f^{*}(-A^{\top}\boldsymbol{z})$ 的梯度是 $\|A\|_2^2/\mu$-Lipschitz 的，故 $(D)$ 是「光滑凹项 + 非光滑凹项」的复合极大化。若只用对偶次梯度法（例如等式约束问题 $\min f$ s.t. $A\boldsymbol{x}=\boldsymbol{b}$ 中取 $\hat{\boldsymbol{x}}\in\partial f^{*}(-A^{\top}\boldsymbol{z})$、$\boldsymbol{z}^{+}=\boldsymbol{z}+t(A\hat{\boldsymbol{x}}-\boldsymbol{b})$），步长难选且没有利用 $h^{*}$ 的结构；把非光滑项隐式处理就得到下面的迭代。

!!! abstract "定义 1.1（对偶近似点梯度法）"
    设 $f$ 为 $\mu$-强凸的适当闭函数，$h$ 为适当闭凸函数，$A\in\mathbb{R}^{m\times n}$，$(D)$ 如上。给定步长 $t>0$，**对偶近似点梯度法**（dual proximal gradient method）的迭代为

    $$\boldsymbol{z}^{k+1}=\operatorname{prox}_{th^{*}}\left(\boldsymbol{z}^{k}+tA\nabla f^{*}(-A^{\top}\boldsymbol{z}^{k})\right),\qquad k=0,1,\dots,$$

    其中 $\operatorname{prox}_{th^{*}}$ 是 $h^{*}$ 的**邻近算子**（proximal operator，[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 定义 1.1），并取 $\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^{\top}\boldsymbol{z}^{k})$ 还原原始变量。步长可取固定值或由回溯线搜索确定；$f$ **可分**（separable）时，还原 $\boldsymbol{x}$ 的子问题按分量分解。

这一步每步只算一次 $\nabla f^{*}$ 与一次 $h^{*}$ 的近似点算子；当 $h$ 是范数时，这一近似点步退化为投影。下面先给出它的收敛率。

!!! abstract "定理 1.2（对偶目标值的 $\mathcal{O}(1/k)$ 速率）"
    设 $f$ 为 $\mu$-强凸的适当闭函数，$h$ 为适当闭凸函数，$(D)$ 在 $\boldsymbol{z}^{*}$ 处取到最大值 $\varphi^{*}$。取步长 $t\le\mu/\|A\|_2^2$，则由定义 1.1 生成的序列满足

    $$\varphi^{*}-\varphi(\boldsymbol{z}^{k})\le\frac{\|\boldsymbol{z}^{0}-\boldsymbol{z}^{*}\|_2^2}{2kt},\qquad k\ge1.$$

??? note "证明"
    **要证**：在定理 1.2 的假设下，$\varphi^{*}-\varphi(\boldsymbol{z}^{k})\le\|\boldsymbol{z}^{0}-\boldsymbol{z}^{*}\|_2^2/(2kt)$ 对一切 $k\ge1$ 成立。

    **已知**：定义 1.1 的迭代；[从原问题到对偶问题](dual-algorithms-dual-problem.md) 的定理 3.1（$f^{*}$ 可微）与命题 4.1（$g(\boldsymbol{z})=f^{*}(-A^{\top}\boldsymbol{z})$ 的梯度是 $\|A\|_2^2/\mu$-Lipschitz）；[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 6.1（固定步长 $t\le1/L$ 的近似点梯度法满足 $\psi(\boldsymbol{z}^{k})-\psi^{*}\le\|\boldsymbol{z}^{0}-\boldsymbol{z}^{*}\|_2^2/(2kt)$）。

    **第一步（把对偶问题改写成极小化问题）**：令 $\psi(\boldsymbol{z})=-\varphi(\boldsymbol{z})=g(\boldsymbol{z})+h^{*}(\boldsymbol{z})$。由 $f^{*}$ 凸且 $g$ 是仿射复合，$g$ 凸；$h^{*}$ 适当闭凸，故 $\psi$ 为凸函数，并在 $\boldsymbol{z}^{*}$ 处取到最小值 $\psi^{*}=-\varphi^{*}$。

    **第二步（核对迭代就是近似点梯度法）**：由 $g(\boldsymbol{z})=f^{*}(-A^{\top}\boldsymbol{z})$ 得 $\nabla g(\boldsymbol{z})=-A\nabla f^{*}(-A^{\top}\boldsymbol{z})$，于是

    $$\boldsymbol{z}^{k}-t\nabla g(\boldsymbol{z}^{k})=\boldsymbol{z}^{k}+tA\nabla f^{*}(-A^{\top}\boldsymbol{z}^{k}).$$

    故定义 1.1 正是 $\psi=g+h^{*}$ 的近似点梯度迭代；$t\le\mu/\|A\|_2^2$ 即 $t\le1/L$，其中 $L=\|A\|_2^2/\mu$。

    **第三步（套用固定步长速率并换回对偶目标）**：由[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 6.1，

    $$\psi(\boldsymbol{z}^{k})-\psi^{*}\le\frac{\|\boldsymbol{z}^{0}-\boldsymbol{z}^{*}\|_2^2}{2kt}.$$

    代入 $\psi=-\varphi$、$\psi^{*}=-\varphi^{*}$ 即得所证。

    **结论**：对偶目标值以 $\mathcal{O}(1/k)$ 的速率逼近最优值，步长上界由光滑性常数 $\|A\|_2^2/\mu$ 决定。$\square$

代价是要求 $f$ 强凸；$h$ 只需闭凸，其非光滑性全部由一次 $h^{*}$ 的近似点算子吸收。

## 2. Moreau 分解：把原始变量要回来

对偶变量上的一步只更新 $\boldsymbol{z}$，原始变量以 $\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^{\top}\boldsymbol{z}^{k})$ 出现。要把对偶更新中的 $\operatorname{prox}_{th^{*}}$ 翻译成原始变量侧的极小化，需要把恒等映射拆成 $h^{*}$ 与 $h$ 两个邻近算子，这就是 **Moreau 分解**（Moreau decomposition）。

!!! abstract "定理 2.1（Moreau 分解）"
    设 $f$ 为适当闭凸函数，$\operatorname{prox}_{\lambda f}$ 为其邻近算子（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 定义 1.1）。则对任意 $\boldsymbol{x}\in\mathbb{R}^n$ 与 $\lambda>0$，

    $$\boldsymbol{x}=\operatorname{prox}_{\lambda f}(\boldsymbol{x})+\lambda\operatorname{prox}_{\lambda^{-1}f^{*}}\left(\frac{\boldsymbol{x}}{\lambda}\right).$$

    取 $\lambda=1$ 得 $\boldsymbol{x}=\operatorname{prox}_{f}(\boldsymbol{x})+\operatorname{prox}_{f^{*}}(\boldsymbol{x})$：恒等映射总可以拆成 $f$ 与 $f^{*}$ 两个近似点算子之和。

??? note "证明"
    **要证**：记 $\boldsymbol{p}=\operatorname{prox}_{\lambda f}(\boldsymbol{x})$，则 $\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)=(\boldsymbol{x}-\boldsymbol{p})/\lambda$，即 $\boldsymbol{x}-\boldsymbol{p}=\lambda\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$。

    **已知**：邻近算子的存在唯一性与变分刻画（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的定理 2.1：$\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})\iff\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$）；共轭的次微分关系 $\boldsymbol{y}\in\partial f(\boldsymbol{p})\iff\boldsymbol{p}\in\partial f^{*}(\boldsymbol{y})$（$f$ 适当闭凸）。

    **第一步（把 $\boldsymbol{p}$ 的最优性条件写成次微分包含式）**：在变分刻画中取 $h=f$、$t=\lambda$，得 $\boldsymbol{x}-\boldsymbol{p}\in\lambda\partial f(\boldsymbol{p})$，即

    $$\frac{\boldsymbol{x}-\boldsymbol{p}}{\lambda}\in\partial f(\boldsymbol{p}).$$

    **第二步（用共轭的次微分关系把它搬到 $f^{*}$ 上）**：由已知的对偶关系，上式等价于

    $$\boldsymbol{p}\in\partial f^{*}\left(\frac{\boldsymbol{x}-\boldsymbol{p}}{\lambda}\right).$$

    **第三步（认出这就是 $\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$ 的刻画）**：记 $\boldsymbol{w}=\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$。在变分刻画中取 $h=\lambda^{-1}f^{*}$、$t=1$，得 $\boldsymbol{0}\in\lambda^{-1}\partial f^{*}(\boldsymbol{w})+\boldsymbol{w}-\boldsymbol{x}/\lambda$；两边乘正数 $\lambda$ 化为

    $$\boldsymbol{x}-\lambda\boldsymbol{w}\in\partial f^{*}(\boldsymbol{w}).$$

    因此「$\boldsymbol{w}$ 是 $\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$」等价于「$\boldsymbol{x}-\lambda\boldsymbol{w}\in\partial f^{*}(\boldsymbol{w})$」。取 $\boldsymbol{w}=(\boldsymbol{x}-\boldsymbol{p})/\lambda$，其左端为 $\boldsymbol{x}-(\boldsymbol{x}-\boldsymbol{p})=\boldsymbol{p}$，正是第二步的包含式，故它满足刻画；再由刻画（充分方向）与近似点的唯一性得 $\boldsymbol{w}=\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$，从而 $\lambda\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)=\lambda\boldsymbol{w}=\boldsymbol{x}-\boldsymbol{p}$。

    **结论**：恒等映射总可以拆成 $f$ 与 $f^{*}$ 两个近似点算子之和，原变量与对偶变量由此可以互算。$\square$

有了它，对偶一步可以重写成只涉及 $\boldsymbol{x},\boldsymbol{y},\boldsymbol{z}$ 的三步格式，这是下一节的交替极小。

## 3. 原始形式：交替极小

对偶变量上的更新可以用 Moreau 分解改写。下面把定义 1.1 的一步写成只涉及原始变量 $\boldsymbol{x}$、分离变量 $\boldsymbol{y}$ 与对偶变量 $\boldsymbol{z}$ 的格式，这就是**交替极小**（alternating minimization）。

!!! abstract "定理 3.1（对偶近似点梯度法的原始形式）"
    设 $f$ 为 $\mu$-强凸的适当闭函数，$h$ 为适当闭凸函数，$A\in\mathbb{R}^{m\times n}$。则定义 1.1 的一步等价于：先取

    $$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+(A^{\top}\boldsymbol{z}^{k})^{\top}\boldsymbol{x}\right\},$$

    再取

    $$\boldsymbol{y}^{k+1}=\arg\min_{\boldsymbol{y}}\left\{h(\boldsymbol{y})-(A^{\top}\boldsymbol{z}^{k})^{\top}(\boldsymbol{y}-A\boldsymbol{x}^{k+1})+\frac{t}{2}\left\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}\right\|_2^2\right\},$$

    最后令

    $$\boldsymbol{z}^{k+1}=\boldsymbol{z}^{k}+t\left(A\boldsymbol{x}^{k+1}-\boldsymbol{y}^{k+1}\right).$$

??? note "推导"
    **要证**：定义 1.1 的一步（$\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^{\top}\boldsymbol{z}^{k})$ 与 $\boldsymbol{z}^{k+1}=\operatorname{prox}_{th^{*}}(\boldsymbol{z}^{k}+tA\boldsymbol{x}^{k+1})$）恰好等价于定理 3.1 的三步格式。

    **已知**：定理 2.1（Moreau 分解，取 $\lambda=t$ 与 $f=h^{*}$，并用 $h$ 闭凸给出 $(h^{*})^{*}=h$）；共轭的定义 $f^{*}(\boldsymbol{s})=\sup_{\boldsymbol{x}}\{\boldsymbol{s}^{\top}\boldsymbol{x}-f(\boldsymbol{x})\}$ 与[从原问题到对偶问题](dual-algorithms-dual-problem.md) 的定理 3.1（上确界在 $\boldsymbol{x}=\nabla f^{*}(\boldsymbol{s})$ 处取到）；邻近算子的定义（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 定义 1.1）。

    **第一步（把 $\boldsymbol{x}$ 的更新写成一次极小化）**：取 $\boldsymbol{s}=-A^{\top}\boldsymbol{z}^{k}$。由共轭的定义与上确界在 $\nabla f^{*}(\boldsymbol{s})$ 处取到，

    $$\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^{\top}\boldsymbol{z}^{k})=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+(A^{\top}\boldsymbol{z}^{k})^{\top}\boldsymbol{x}\right\},$$

    这就是三步格式的第一步。

    **第二步（用 Moreau 分解把对偶一步拆成两项）**：在定理 2.1 中把自变量换成 $\boldsymbol{z}^{k}+tA\boldsymbol{x}^{k+1}$，取 $\lambda=t$、$f=h^{*}$，并注意 $(h^{*})^{*}=h$：

    $$\boldsymbol{z}^{k}+tA\boldsymbol{x}^{k+1}=\operatorname{prox}_{th^{*}}\left(\boldsymbol{z}^{k}+tA\boldsymbol{x}^{k+1}\right)+t\operatorname{prox}_{t^{-1}h}\left(\frac{\boldsymbol{z}^{k}}{t}+A\boldsymbol{x}^{k+1}\right).$$

    第一项正是 $\boldsymbol{z}^{k+1}$；把第二项记为 $t\boldsymbol{y}^{k+1}$，得 $\boldsymbol{y}^{k+1}=\operatorname{prox}_{t^{-1}h}(\boldsymbol{z}^{k}/t+A\boldsymbol{x}^{k+1})$ 与 $\boldsymbol{z}^{k+1}=\boldsymbol{z}^{k}+t(A\boldsymbol{x}^{k+1}-\boldsymbol{y}^{k+1})$，这就是三步格式的第三步。

    **第三步（把 $\boldsymbol{y}^{k+1}$ 写成增广拉格朗日函数的极小化）**：由邻近算子的定义（目标乘正数 $t$ 不改变极小点），

    $$\boldsymbol{y}^{k+1}=\arg\min_{\boldsymbol{y}}\left\{h(\boldsymbol{y})+\frac{t}{2}\left\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}-\frac{\boldsymbol{z}^{k}}{t}\right\|_2^2\right\}.$$

    记 $\boldsymbol{u}=\boldsymbol{y}-A\boldsymbol{x}^{k+1}$，把平方项展开：

    $$\frac{t}{2}\left\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}-\frac{\boldsymbol{z}^{k}}{t}\right\|_2^2=\frac{t}{2}\left\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}\right\|_2^2-(\boldsymbol{z}^{k})^{\top}(\boldsymbol{y}-A\boldsymbol{x}^{k+1})+\frac{1}{2t}\|\boldsymbol{z}^{k}\|_2^2.$$

    末项与 $\boldsymbol{y}$ 无关，去掉它即得三步格式的第二步。

    **结论**：对偶近似点梯度法等价于交替极小格式——先对 $\boldsymbol{x}$ 极小化，再对 $\boldsymbol{y}$ 极小化，最后对 $\boldsymbol{z}$ 做上升。$\square$

三步中的前两步都是极小化；$h$ 取范数时，第二步中的 $\operatorname{prox}_{t^{-1}h}$ 也是投影。下一节先说明对偶侧的 $h^{*}$ 近似点步为何是投影。

## 4. 非光滑步为什么常常只是一次投影

对偶迭代的代价集中在 $\operatorname{prox}_{th^{*}}$。当 $h$ 是范数时，$h^{*}$ 是某个单位球的指示函数，于是近似点算子退化为到该球的欧氏投影；把这一事实用于单范数与分块范数之和，就得到两种只需投影的迭代。

设 $\|\cdot\|$ 是 $\mathbb{R}^m$ 上的范数，其**对偶范数**（dual norm）为

$$\|\boldsymbol{z}\|_*=\sup_{\boldsymbol{u}\ne\boldsymbol{0}}\frac{\boldsymbol{u}^{\top}\boldsymbol{z}}{\|\boldsymbol{u}\|}.$$

先看**正则化范数近似**：设 $f$ 强凸，$h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|$，即求解 $\min_{\boldsymbol{x}}f(\boldsymbol{x})+\|A\boldsymbol{x}-\boldsymbol{b}\|$。此时 $(D)$ 是球约束上的光滑极大化，非光滑步只是一次投影。

!!! abstract "命题 4.1（范数项的共轭与近似点算子）"
    设 $\|\cdot\|_*$ 是 $\|\cdot\|$ 的对偶范数，$h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|$，$B_{*}=\{\boldsymbol{z}:\|\boldsymbol{z}\|_*\le1\}$ 为对偶范数单位球。则

    $$h^{*}(\boldsymbol{z})=\boldsymbol{b}^{\top}\boldsymbol{z}+\delta_{B_{*}}(\boldsymbol{z}),\qquad \operatorname{prox}_{th^{*}}(\boldsymbol{w})=P_{B_{*}}(\boldsymbol{w}-t\boldsymbol{b}),$$

    其中 $\delta_{S}$ 是集合 $S$ 的**指示函数**（indicator function，$S$ 内取 $0$、外取 $+\infty$），$P_{S}$ 是到闭凸集 $S$ 的欧氏投影（[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定义 4.1）。

??? note "推导"
    **要证**：$h^{*}(\boldsymbol{z})=\boldsymbol{b}^{\top}\boldsymbol{z}+\delta_{B_{*}}(\boldsymbol{z})$，且 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})=P_{B_{*}}(\boldsymbol{w}-t\boldsymbol{b})$。

    **已知**：共轭定义 $h^{*}(\boldsymbol{z})=\sup_{\boldsymbol{y}}\{\boldsymbol{z}^{\top}\boldsymbol{y}-h(\boldsymbol{y})\}$ 与 $h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|$；对偶范数定义 $\|\boldsymbol{z}\|_{*}=\sup_{\boldsymbol{u}\ne\boldsymbol{0}}\boldsymbol{u}^{\top}\boldsymbol{z}/\|\boldsymbol{u}\|$，等价地 $\boldsymbol{u}^{\top}\boldsymbol{z}\le\|\boldsymbol{z}\|_{*}\|\boldsymbol{u}\|$；指示函数与投影的定义（[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定义 4.1）、邻近算子的定义（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 定义 1.1）。

    **第一步（换元，把 $h^{*}$ 拆成「$\boldsymbol{b}$ 项 + 一个标准上确界」）**：令 $\boldsymbol{u}=\boldsymbol{y}-\boldsymbol{b}$，则

    $$h^{*}(\boldsymbol{z})=\sup_{\boldsymbol{u}}\left\{(\boldsymbol{u}+\boldsymbol{b})^{\top}\boldsymbol{z}-\|\boldsymbol{u}\|\right\}=\boldsymbol{b}^{\top}\boldsymbol{z}+\sup_{\boldsymbol{u}}\left\{\boldsymbol{u}^{\top}\boldsymbol{z}-\|\boldsymbol{u}\|\right\}.$$

    **第二步（算出剩下的上确界，它决定 $h^{*}$ 的定义域）**：若 $\|\boldsymbol{z}\|_*\le1$，由对偶范数定义得 $\boldsymbol{u}^{\top}\boldsymbol{z}\le\|\boldsymbol{z}\|_{*}\,\|\boldsymbol{u}\|\le\|\boldsymbol{u}\|$，括号内 $\le0$，而 $\boldsymbol{u}=\boldsymbol{0}$ 时它等于 $0$，故上确界为 $0$。若 $\|\boldsymbol{z}\|_{*}>1$，按上确界的定义存在 $\boldsymbol{u}_0$ 使 $\boldsymbol{u}_0^{\top}\boldsymbol{z}>\|\boldsymbol{u}_0\|$；沿 $\boldsymbol{u}=s\boldsymbol{u}_0$ 令 $s\to+\infty$，括号内变为 $s(\boldsymbol{u}_0^{\top}\boldsymbol{z}-\|\boldsymbol{u}_0\|)\to+\infty$。故该上确界在 $\|\boldsymbol{z}\|_*\le1$ 时为 $0$、其余情形为 $+\infty$，即 $\delta_{B_{*}}(\boldsymbol{z})$。

    **第三步（把 $t\boldsymbol{b}^{\top}\boldsymbol{z}$ 配进平方，认出投影）**：由邻近算子定义并把指示函数写成约束，

    $$\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\arg\min_{\|\boldsymbol{z}\|_{*}\le1}\left\{t\boldsymbol{b}^{\top}\boldsymbol{z}+\frac{1}{2}\|\boldsymbol{z}-\boldsymbol{w}\|_2^2\right\}.$$

    由 $\frac{1}{2}\|\boldsymbol{z}-(\boldsymbol{w}-t\boldsymbol{b})\|_2^2=\frac{1}{2}\|\boldsymbol{z}-\boldsymbol{w}\|_2^2+t\boldsymbol{b}^{\top}(\boldsymbol{z}-\boldsymbol{w})+\frac{t^2}{2}\|\boldsymbol{b}\|_2^2$ 解出目标中的线性项，得

    $$t\boldsymbol{b}^{\top}\boldsymbol{z}+\frac{1}{2}\|\boldsymbol{z}-\boldsymbol{w}\|_2^2=\frac{1}{2}\left\|\boldsymbol{z}-(\boldsymbol{w}-t\boldsymbol{b})\right\|_2^2+t\boldsymbol{b}^{\top}\boldsymbol{w}-\frac{t^2}{2}\|\boldsymbol{b}\|_2^2.$$

    末项不含 $\boldsymbol{z}$，故问题化为在球 $\{\|\boldsymbol{z}\|_{*}\le1\}$ 上找离 $\boldsymbol{w}-t\boldsymbol{b}$ 最近的点，即欧氏投影；球是闭凸集，投影存在且唯一。

    **结论**：$h^{*}(\boldsymbol{z})=\boldsymbol{b}^{\top}\boldsymbol{z}+\delta_{B_{*}}(\boldsymbol{z})$，且 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})=P_{B_{*}}(\boldsymbol{w}-t\boldsymbol{b})$。$\square$

于是 $(D)$ 化为

$$\max_{\|\boldsymbol{z}\|_*\le1}\ -f^{*}(-A^{\top}\boldsymbol{z})-\boldsymbol{b}^{\top}\boldsymbol{z},$$

即球约束上的光滑极大化；用 $\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^{\top}\boldsymbol{z}^{k})$，迭代的非光滑步为

$$\boldsymbol{z}^{k+1}=P_{B_{*}}\left(\boldsymbol{z}^{k}+t(A\boldsymbol{x}^{k+1}-\boldsymbol{b})\right).$$

第二个应用是**分块范数之和**：设 $B_i\in\mathbb{R}^{m_i\times n}$，求解 $\min_{\boldsymbol{x}}f(\boldsymbol{x})+\sum_{i=1}^{p}\|B_i\boldsymbol{x}\|_2$。取 $\boldsymbol{y}=(\boldsymbol{y}_1,\dots,\boldsymbol{y}_p)$、$h(\boldsymbol{y})=\sum_{i}\|\boldsymbol{y}_i\|_2$、$A=[B_1^{\top}\ \cdots\ B_p^{\top}]^{\top}$。由命题 4.1 逐块应用，$h^{*}(\boldsymbol{z})=\sum_{i=1}^{p}\delta_{C_i}(\boldsymbol{z}_i)$（$C_i$ 为 $\mathbb{R}^{m_i}$ 的单位欧氏球），对偶问题与迭代分别为

$$\max_{\|\boldsymbol{z}_i\|_2\le1}\ -f^{*}\left(-\sum_{i=1}^{p}B_i^{\top}\boldsymbol{z}_i\right),$$

$$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+\left(\sum_{i=1}^{p}B_i^{\top}\boldsymbol{z}_i^k\right)^{\top}\boldsymbol{x}\right\},\qquad \boldsymbol{z}_i^{k+1}=P_{C_i}\left(\boldsymbol{z}_i^k+tB_i\boldsymbol{x}^{k+1}\right).$$

每个 $\boldsymbol{z}_i$ 的更新彼此独立，$p$ 个球投影互不耦合、可以并行；这就是对偶方法利用**可分**（separable）结构的方式。

## 例题

!!! example "例 1（范数项的投影步）"
    在命题 4.1 中取 $\|\cdot\|=\|\cdot\|_2$（自对偶）、$\boldsymbol{b}=(1,1)^{\top}$、$t=0.5$，求 $\boldsymbol{w}=(4,1)^{\top}$ 处的 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})$。

??? note "解答"
    由命题 4.1，$\operatorname{prox}_{th^{*}}(\boldsymbol{w})=P_{\|\boldsymbol{z}\|_2\le1}(\boldsymbol{w}-t\boldsymbol{b})$。计算得 $\boldsymbol{w}-t\boldsymbol{b}=(3.5,0.5)^{\top}$，其 2 范数为

    $$\|\boldsymbol{w}-t\boldsymbol{b}\|_2=\sqrt{3.5^2+0.5^2}=\sqrt{12.5}=\frac{5\sqrt2}{2}>1,$$

    故需要投影到单位球：

    $$\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\frac{(3.5,0.5)^{\top}}{\sqrt{12.5}}=\left(\frac{7\sqrt2}{10},\frac{\sqrt2}{10}\right)^{\top}\approx(0.990,0.141)^{\top}.$$

    若 $\boldsymbol{w}-t\boldsymbol{b}$ 的 2 范数不超过 $1$，投影是恒等映射，此时球约束不起作用。

!!! example "例 2（交替极小格式的两步轨迹）"
    取 $f(x)=\frac12x^2$、$A=1$、$h(y)=|y-3|$、$t=\frac12$、$z^0=0$。按定理 3.1 的三步格式计算 $x^1,y^1,z^1$ 与 $x^2,y^2,z^2$，并与定义 1.1 的对偶迭代对照。

??? note "解答"
    第一步：$x^{k+1}=\arg\min_x\{\frac12x^2+z^kx\}=-z^k$。

    第二步：$t=\frac12$，故

    $$y^{k+1}=\arg\min_y\left\{|y-3|-z^k(y-x^{k+1})+\frac14(y-x^{k+1})^2\right\}.$$

    $k=0$ 时 $z^0=0$、$x^1=0$，目标为 $|y-3|+\frac14y^2$。在 $y<3$ 段导数为 $-1+\frac12y$，零点 $y=2$；在 $y\ge3$ 段目标单调增，故 $y^1=2$。

    第三步：$z^1=0+\frac12(0-2)=-1$，$x^2=-z^1=1$。此时 $z^1=-1$、$x^2=1$，第二步的目标为 $|y-3|+(y-1)+\frac14(y-1)^2$；在 $y<3$ 段导数为 $\frac12(y-1)$，零点 $y=1$，故 $y^2=1$，再由第三步得 $z^2=-1+\frac12(1-1)=-1$。因此两步后到达不动点 $(x,y,z)=(1,1,-1)$。

    对照定义 1.1：$f^{*}(z)=\frac12z^2$，$h^{*}(z)=3z+\delta_{[-1,1]}(z)$（命题 4.1 取 $\|\cdot\|=|\cdot|$），故

    $$z^{k+1}=P_{[-1,1]}\left(z^k+\frac12(-z^k)-\frac32\right)=P_{[-1,1]}\left(\frac12z^k-\frac32\right).$$

    从 $z^0=0$ 得 $z^1=-1$、$z^2=-1$，与三步格式一致；原始解由 $x^{*}=\nabla f^{*}(-A^{\top}z^{*})=-z^{*}=1$ 还原。本例验证了定理 3.1 的两条路径给出同一迭代。

## 习题

1. 设 $h(\boldsymbol{y})=\|\boldsymbol{y}\|_1$，求 $h^{*}$ 与 $\operatorname{prox}_{th^{*}}$，并说明对偶变量被限制在哪个集合中。

2. 用定理 2.1（在其中取 $f=h$、$\lambda=t$）推出 $\operatorname{prox}_{t^{-1}h^{*}}(\boldsymbol{w}/t)=\frac{\boldsymbol{w}-\operatorname{prox}_{th}(\boldsymbol{w})}{t}$。

??? note "习题答案"
    **1.** $h^{*}(\boldsymbol{z})=\delta_{\{\|\boldsymbol{z}\|_\infty\le1\}}(\boldsymbol{z})$，其近似点算子逐分量截断 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\operatorname{clip}_{[-1,1]}(\boldsymbol{w})$，故对偶变量落在 $\ell_\infty$ 单位方盒内。

    **2.** 在定理 2.1 中取 $\boldsymbol{x}=\boldsymbol{w}$、$\lambda=t$、$f=h$，得 $\boldsymbol{w}=\operatorname{prox}_{th}(\boldsymbol{w})+t\operatorname{prox}_{t^{-1}h^{*}}(\boldsymbol{w}/t)$，移项除以 $t$ 即得该恒等式；它把「对 $h^{*}$ 求近似点」换成「对 $h$ 求近似点」，是命题 4.1 那类投影步的另一种算法。

## 相关页面

- 概览：[对偶算法](dual-algorithms.md)
- 同组：[从原问题到对偶问题](dual-algorithms-dual-problem.md)、[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md)
- 先修：[对偶理论](duality.md)、[梯度类方法与加速](gradient-accelerated.md)
- 后续：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)
- 相关：[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)
