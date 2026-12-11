# 对偶近似点梯度法

对偶问题 $(D)$ 正好是 “光滑项 + 非光滑项” 的复合结构，合近似点梯度法的胃口。本页只在对偶变量上迭代：先沿 $-f^{*}(-A^T\boldsymbol{z})$ 的梯度上升，再对 $-h^{*}$ 做一次近似点映射，然后用 Moreau 分解把结果翻回原始变量；最后看两个具体的 $h$，它们的非光滑步都只是一次投影。

!!! tip "前置与后续"
    前置：[从原问题到对偶问题](dual-algorithms-dual-problem.md) 中的对偶问题 $(D)$、强凸函数共轭的光滑性与复合项的光滑性常数，[梯度类方法与加速](gradient-accelerated.md) 中的近似点梯度法与邻近算子的变分刻画。本页属于[对偶算法](dual-algorithms.md) 这一组；后续：[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md) 不再要求 $f$ 强凸，[增广拉格朗日函数法](alm.md) 从增广拉格朗日侧推出同一个迭代。

## 1. 从对偶次梯度法到近似点格式

最简单的做法是对偶（次）梯度法。以等式约束问题 $\min\ f(\boldsymbol{x})$，s.t. $A\boldsymbol{x}=\boldsymbol{b}$ 为例，其对偶问题为 $\min\ f^{*}(-A^T\boldsymbol{z})+\boldsymbol{b}^T\boldsymbol{z}$（设 $\operatorname{dom}f^{*}=\mathbb{R}^m$），迭代为

$$\hat{\boldsymbol{x}}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+\boldsymbol{z}^TA\boldsymbol{x}\right\},\qquad \boldsymbol{z}^{+}=\boldsymbol{z}+t(A\hat{\boldsymbol{x}}-\boldsymbol{b}),$$

其中 $\hat{\boldsymbol{x}}\in\partial f^{*}(-A^T\boldsymbol{z})$ 是 $f^{*}$ 在 $-A^T\boldsymbol{z}$ 处的次梯度，$\boldsymbol{b}-A\hat{\boldsymbol{x}}$ 是对偶目标在 $\boldsymbol{z}$ 处的次梯度，故这是次梯度上升法；$f$ 强凸时 $f^{*}$ 可微，它就退化为对偶梯度上升法。当 $\hat{\boldsymbol{x}}$ 容易计算时该方法很有效，但总体上速度慢、步长难选，且对偶函数的定义域可能非平凡——这正是要用近似点梯度法的原因。

$(D)$ 是极大化问题，故近似点梯度法取上升方向。取步长 $t>0$，迭代格式为

$$\boldsymbol{z}^{k+1}=\operatorname{prox}_{th^{*}}\left(\boldsymbol{z}^{k}+tA\nabla f^{*}(-A^T\boldsymbol{z}^{k})\right),$$

先沿光滑项 $-f^{*}(-A^T\boldsymbol{z})$ 的梯度上升，再对非光滑项 $-h^{*}$ 做近似点映射。若 $f$ 可分，下面的 $\boldsymbol{x}$ 子问题随之分解为若干独立的小问题；步长既可取常数，也可用回溯线搜索确定。

## 2. Moreau 分解：把原始变量要回来

!!! abstract "定理 2.1（Moreau 分解）"
    设 $f$ 是适当闭凸函数，$\operatorname{prox}_{f}(\boldsymbol{x})=\arg\min_{\boldsymbol{u}}\left\{f(\boldsymbol{u})+\frac{1}{2}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2\right\}$。则对任意 $\boldsymbol{x}$ 与任意 $\lambda>0$，

    $$\boldsymbol{x}=\operatorname{prox}_{\lambda f}(\boldsymbol{x})+\lambda\operatorname{prox}_{\lambda^{-1}f^{*}}\left(\frac{\boldsymbol{x}}{\lambda}\right),$$

    取 $\lambda=1$ 即 $\boldsymbol{x}=\operatorname{prox}_{f}(\boldsymbol{x})+\operatorname{prox}_{f^{*}}(\boldsymbol{x})$：恒等映射总可以拆成 $f$ 与 $f^{*}$ 两个近似点算子之和。

??? note "证明"
    **要证**：记 $\boldsymbol{p}=\operatorname{prox}_{\lambda f}(\boldsymbol{x})$，则 $\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)=\frac{\boldsymbol{x}-\boldsymbol{p}}{\lambda}$，即 $\boldsymbol{x}-\boldsymbol{p}=\lambda\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$。

    **已知**：邻近算子的变分刻画（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 定理 2.1：$\boldsymbol{u}=\operatorname{prox}_{th}(\boldsymbol{x})\iff\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$）；共轭的次微分关系 $\boldsymbol{y}\in\partial f(\boldsymbol{p})\iff\boldsymbol{p}\in\partial f^{*}(\boldsymbol{y})$（$f$ 适当闭凸时的共轭次微分关系）。

    **第一步：把 $\boldsymbol{p}$ 的最优性条件写成次微分包含式。** 这一步的目的是在 $\partial f^{*}$ 里找到元素。在变分刻画中取 $h=f$、$t=\lambda$，得 $\boldsymbol{x}-\boldsymbol{p}\in\lambda\partial f(\boldsymbol{p})$，即

    $$\frac{\boldsymbol{x}-\boldsymbol{p}}{\lambda}\in\partial f(\boldsymbol{p}).$$

    **第二步：用共轭的次微分关系把它搬到 $f^{*}$ 上。** 由已知的对偶关系，上式等价于

    $$\boldsymbol{p}\in\partial f^{*}\left(\frac{\boldsymbol{x}-\boldsymbol{p}}{\lambda}\right).$$

    **第三步：认出这就是 $\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$ 的刻画。** 记 $\boldsymbol{w}=\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$。在变分刻画中取 $h=\lambda^{-1}f^{*}$、$t=1$，得 $0\in\lambda^{-1}\partial f^{*}(\boldsymbol{w})+\boldsymbol{w}-\boldsymbol{x}/\lambda$；两边乘正数 $\lambda$ 化为

    $$\boldsymbol{x}-\lambda\boldsymbol{w}\in\partial f^{*}(\boldsymbol{w}).$$

    于是“$\boldsymbol{w}$ 是 $\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$”与“$\boldsymbol{x}-\lambda\boldsymbol{w}\in\partial f^{*}(\boldsymbol{w})$”等价。取 $\boldsymbol{w}=\frac{\boldsymbol{x}-\boldsymbol{p}}{\lambda}$，左端为 $\boldsymbol{x}-(\boldsymbol{x}-\boldsymbol{p})=\boldsymbol{p}$，正是第二步的包含式，故它满足刻画；再由刻画（充分方向）与近似点的唯一性得 $\boldsymbol{w}=\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$，从而 $\lambda\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)=\lambda\boldsymbol{w}=\boldsymbol{x}-\boldsymbol{p}$。

    **结论**：恒等映射总可以拆成 $f$ 与 $f^{*}$ 两个近似点算子之和，原变量与对偶变量由此可以互算。$\square$

## 3. 原始形式：交替极小

对偶迭代还有一层等价解释：令 $\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^T\boldsymbol{z}^k)$，整步迭代就可以只用原始变量写出，这正是**交替极小**（alternating minimization）形式。

!!! abstract "定理 3.1（对偶近似点梯度法的原始形式）"
    设 $f,h$ 适当闭凸，$h^{**}=h$，$\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^T\boldsymbol{z}^k)$。则第 1 节开头的对偶迭代等价于三步格式

    $$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+(A^T\boldsymbol{z}^k)^T\boldsymbol{x}\right\},\quad \boldsymbol{y}^{k+1}=\arg\min_{\boldsymbol{y}}\left\{h(\boldsymbol{y})-(A^T\boldsymbol{z}^k)^T(\boldsymbol{y}-A\boldsymbol{x}^{k+1})+\frac{t}{2}\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}\|_2^2\right\},\quad \boldsymbol{z}^{k+1}=\boldsymbol{z}^k+t(A\boldsymbol{x}^{k+1}-\boldsymbol{y}^{k+1}),$$

    也就是“先对 $\boldsymbol{x}$ 极小化 $L$、再对 $\boldsymbol{y}$ 极小化增广拉格朗日函数 $L_t$、最后对 $\boldsymbol{z}$ 做上升”的交替极小格式。

??? note "推导"
    **要证**：对偶近似点梯度法的一步（$\boldsymbol{z}^{k+1}=\operatorname{prox}_{th^{*}}(\boldsymbol{z}^k+tA\boldsymbol{x}^{k+1})$ 与 $\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^T\boldsymbol{z}^k)$）恰好等价于定理 3.1 的三步格式。

    **已知**：定理 2.1（Moreau 分解，取 $\lambda=t$ 与 $f=h^{*}$，并用 $h$ 闭凸给出 $(h^{*})^{*}=h$）；共轭的定义 $f^{*}(\boldsymbol{y})=\sup_{\boldsymbol{x}}\{\boldsymbol{y}^T\boldsymbol{x}-f(\boldsymbol{x})\}$ 与[从原问题到对偶问题](dual-algorithms-dual-problem.md) 中“强凸函数共轭的光滑性”定理（$f^{*}$ 可微，该上确界在 $\boldsymbol{x}=\nabla f^{*}(\boldsymbol{y})$ 处取到）；邻近算子的定义（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 定义 1.1）。

    **第一步：把 $\boldsymbol{x}$ 的更新写成一次极小化。** 取 $\boldsymbol{y}=-A^T\boldsymbol{z}^k$。由共轭的定义 $f^{*}(\boldsymbol{y})=\sup_{\boldsymbol{x}}\{\boldsymbol{y}^T\boldsymbol{x}-f(\boldsymbol{x})\}$ 与前一页的同一结论（上确界在 $\nabla f^{*}(\boldsymbol{y})$ 处取到），

    $$\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^T\boldsymbol{z}^k)=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+(A^T\boldsymbol{z}^k)^T\boldsymbol{x}\right\},$$

    这就是三步格式的第一步。

    **第二步：用 Moreau 分解把对偶一步拆成两项。** 在定理 2.1 中取 $\boldsymbol{x}=\boldsymbol{z}^k+tA\boldsymbol{x}^{k+1}$、$\lambda=t$、$f=h^{*}$，并注意 $(h^{*})^{*}=h$：

    $$\boldsymbol{z}^k+tA\boldsymbol{x}^{k+1}=\operatorname{prox}_{th^{*}}\left(\boldsymbol{z}^k+tA\boldsymbol{x}^{k+1}\right)+t\operatorname{prox}_{t^{-1}h}\left(\frac{\boldsymbol{z}^k}{t}+A\boldsymbol{x}^{k+1}\right).$$

    第一项正是 $\boldsymbol{z}^{k+1}$；把第二项记为 $t\boldsymbol{y}^{k+1}$，则 $\boldsymbol{y}^{k+1}=\operatorname{prox}_{t^{-1}h}\left(\frac{\boldsymbol{z}^k}{t}+A\boldsymbol{x}^{k+1}\right)$，移项得 $\boldsymbol{z}^{k+1}=\boldsymbol{z}^k+t(A\boldsymbol{x}^{k+1}-\boldsymbol{y}^{k+1})$，这就是三步格式的第三步。

    **第三步：把 $\boldsymbol{y}^{k+1}$ 写成增广拉格朗日函数的极小化。** 由邻近算子的定义（目标乘正数 $t$ 不改变极小点），

    $$\boldsymbol{y}^{k+1}=\arg\min_{\boldsymbol{y}}\left\{h(\boldsymbol{y})+\frac{t}{2}\left\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}-\frac{\boldsymbol{z}^k}{t}\right\|_2^2\right\}.$$

    再把平方项展开。记 $\boldsymbol{u}=\boldsymbol{y}-A\boldsymbol{x}^{k+1}$，由 $\left\|\boldsymbol{u}-\boldsymbol{z}^k/t\right\|_2^2=\|\boldsymbol{u}\|_2^2-\frac{2}{t}(\boldsymbol{z}^k)^T\boldsymbol{u}+\frac{1}{t^2}\|\boldsymbol{z}^k\|_2^2$ 得

    $$\frac{t}{2}\left\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}-\frac{\boldsymbol{z}^k}{t}\right\|_2^2=\frac{t}{2}\left\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}\right\|_2^2-(\boldsymbol{z}^k)^T(\boldsymbol{y}-A\boldsymbol{x}^{k+1})+\frac{1}{2t}\|\boldsymbol{z}^k\|_2^2.$$

    末项与 $\boldsymbol{y}$ 无关，去掉它即得三步格式的第二步。

    **结论**：对偶近似点梯度法等价于交替极小格式——先对 $\boldsymbol{x}$ 极小化 $L$，再对 $\boldsymbol{y}$ 极小化 $\boldsymbol{z}^k$ 处的增广拉格朗日函数，最后对 $\boldsymbol{z}$ 做上升。$\square$

## 4. 非光滑步为什么常常只是一次投影

第一个应用是**正则化范数近似**：设 $f$ 强凸，$\|\cdot\|$ 是任意范数，考虑 $\min_{\boldsymbol{x}} f(\boldsymbol{x})+\|A\boldsymbol{x}-\boldsymbol{b}\|$。此时 $h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|$，其共轭是对偶范数单位球的指示函数（见命题 4.1），对偶问题变成球约束上的光滑极大化，非光滑步只是一次投影。

!!! abstract "命题 4.1（范数项的共轭与近似点算子）"
    设 $\|\cdot\|_*$ 是 $\|\cdot\|$ 的对偶范数，$h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|$。则

    $h^{*}(\boldsymbol{z})=\begin{cases}\boldsymbol{b}^T\boldsymbol{z},&\boldsymbol{z}\in B_{*},\\+\infty,&\text{其他},\end{cases}\qquad \operatorname{prox}_{th^{*}}(\boldsymbol{w})=P_{B_{*}}(\boldsymbol{w}-t\boldsymbol{b}),$

    其中 $B_{*}=\{\boldsymbol{z}:\|\boldsymbol{z}\|_*\le1\}$ 是对偶范数单位球，$P_{S}$ 表示到集合 $S$ 上的欧氏投影。

??? note "推导"
    **要证**：$h^{*}(\boldsymbol{z})=\boldsymbol{b}^T\boldsymbol{z}+\delta_{\{\|\boldsymbol{z}\|_*\le1\}}(\boldsymbol{z})$，且 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})$ 是 $\boldsymbol{w}-t\boldsymbol{b}$ 到对偶范数单位球的欧氏投影。

    **已知**：共轭定义 $h^{*}(\boldsymbol{z})=\sup_{\boldsymbol{y}}\{\boldsymbol{z}^T\boldsymbol{y}-h(\boldsymbol{y})\}$ 与 $h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|$；对偶范数的定义 $\|\boldsymbol{z}\|_*=\sup_{\boldsymbol{u}\ne\boldsymbol{0}}\frac{\boldsymbol{u}^T\boldsymbol{z}}{\|\boldsymbol{u}\|}$，等价说法是 $\boldsymbol{u}^T\boldsymbol{z}\le\|\boldsymbol{z}\|_*\,\|\boldsymbol{u}\|$；$\delta_S$ 是集合 $S$ 的指示函数；投影（[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定义 4.1）与邻近算子（[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 定义 1.1）。

    **第一步：换元，把 $h^{*}$ 拆成“$\boldsymbol{b}$ 项 + 一个标准上确界”。** 令 $\boldsymbol{u}=\boldsymbol{y}-\boldsymbol{b}$，则 $\boldsymbol{y}=\boldsymbol{u}+\boldsymbol{b}$ 且 $\|\boldsymbol{y}-\boldsymbol{b}\|=\|\boldsymbol{u}\|$，故

    $$h^{*}(\boldsymbol{z})=\sup_{\boldsymbol{u}}\left\{(\boldsymbol{u}+\boldsymbol{b})^T\boldsymbol{z}-\|\boldsymbol{u}\|\right\}=\boldsymbol{b}^T\boldsymbol{z}+\sup_{\boldsymbol{u}}\left\{\boldsymbol{u}^T\boldsymbol{z}-\|\boldsymbol{u}\|\right\}.$$

    **第二步：算出剩下的上确界，它决定 $h^{*}$ 的定义域。** 若 $\|\boldsymbol{z}\|_*\le1$，由对偶范数的定义得 $\boldsymbol{u}^T\boldsymbol{z}\le\|\boldsymbol{z}\|_*\,\|\boldsymbol{u}\|\le\|\boldsymbol{u}\|$，故括号内 $\le0$，又 $\boldsymbol{u}=\boldsymbol{0}$ 时它等于 $0$，故上确界为 $0$。若 $\|\boldsymbol{z}\|_*>1$，按上确界的定义存在 $\boldsymbol{u}_0$ 使 $\boldsymbol{u}_0^T\boldsymbol{z}>\|\boldsymbol{u}_0\|$；沿 $\boldsymbol{u}=s\boldsymbol{u}_0$ 令 $s\to+\infty$，括号内变为 $s\left(\boldsymbol{u}_0^T\boldsymbol{z}-\|\boldsymbol{u}_0\|\right)\to+\infty$。故该上确界在 $\|\boldsymbol{z}\|_*\le1$ 时为 $0$、其余情形为 $+\infty$。

    **第三步：把 $t\boldsymbol{b}^T\boldsymbol{z}$ 配进平方，认出投影。** 由邻近算子定义并把指示函数写成约束，

    $$\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\arg\min_{\|\boldsymbol{z}\|_*\le1}\left\{t\boldsymbol{b}^T\boldsymbol{z}+\frac{1}{2}\|\boldsymbol{z}-\boldsymbol{w}\|_2^2\right\}.$$

    把 $t\boldsymbol{b}^T\boldsymbol{z}$ 并入平方：由 $\frac{1}{2}\|\boldsymbol{z}-(\boldsymbol{w}-t\boldsymbol{b})\|_2^2=\frac{1}{2}\|\boldsymbol{z}-\boldsymbol{w}\|_2^2+t\boldsymbol{b}^T(\boldsymbol{z}-\boldsymbol{w})+\frac{t^2}{2}\|\boldsymbol{b}\|_2^2$ 解出 $\frac{1}{2}\|\boldsymbol{z}-\boldsymbol{w}\|_2^2$ 再与 $t\boldsymbol{b}^T\boldsymbol{z}$ 相加，得

    $$t\boldsymbol{b}^T\boldsymbol{z}+\frac{1}{2}\|\boldsymbol{z}-\boldsymbol{w}\|_2^2=\frac{1}{2}\left\|\boldsymbol{z}-(\boldsymbol{w}-t\boldsymbol{b})\right\|_2^2+t\boldsymbol{b}^T\boldsymbol{w}-\frac{t^2}{2}\|\boldsymbol{b}\|_2^2,$$

    末项（$t\boldsymbol{b}^T\boldsymbol{w}-\frac{t^2}{2}\|\boldsymbol{b}\|_2^2$）不含 $\boldsymbol{z}$，与极小点无关，故问题化为“在球 $\{\|\boldsymbol{z}\|_*\le1\}$ 上找离 $\boldsymbol{w}-t\boldsymbol{b}$ 最近的点”，即欧氏投影；对偶范数的单位球是闭凸集，投影存在且唯一。

    **结论**：$h^{*}(\boldsymbol{z})=\boldsymbol{b}^T\boldsymbol{z}+\delta_{\{\|\boldsymbol{z}\|_*\le1\}}(\boldsymbol{z})$（其中 $\delta_{S}$ 表示集合 $S$ 的指示函数，$S$ 内取 $0$、外取 $+\infty$），$\operatorname{prox}_{th^{*}}$ 是从 $\boldsymbol{w}-t\boldsymbol{b}$ 到对偶范数单位球的投影；相应地 $(D)$ 为 $\max_{\|\boldsymbol{z}\|_*\le1}-f^{*}(-A^T\boldsymbol{z})-\boldsymbol{b}^T\boldsymbol{z}$，迭代为 $\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\{f(\boldsymbol{x})+(A^T\boldsymbol{z}^k)^T\boldsymbol{x}\}$ 与 $\boldsymbol{z}^{k+1}=P_{\|\boldsymbol{z}\|_*\le1}(\boldsymbol{z}^k+t(A\boldsymbol{x}^{k+1}-\boldsymbol{b}))$。$\square$

第二个应用是**分块范数之和**：设 $B_i\in\mathbb{R}^{m_i\times n}$，求解 $\min_{\boldsymbol{x}} f(\boldsymbol{x})+\sum_{i=1}^{p}\|B_i\boldsymbol{x}\|_2$。取 $\boldsymbol{y}=(\boldsymbol{y}_1,\dots,\boldsymbol{y}_p)$、$h(\boldsymbol{y})=\sum_{i}\|\boldsymbol{y}_i\|_2$、$A=[B_1^T\ \cdots\ B_p^T]^T$，则共轭按分块求和，对偶变量被限制在 $p$ 个欧氏单位球里。

!!! abstract "命题 4.2（分块范数之和的对偶）"
    设 $C_i$ 是 $\mathbb{R}^{m_i}$ 中的单位欧氏球。则 $h^{*}(\boldsymbol{z})=\sum_{i=1}^{p}\delta_{C_i}(\boldsymbol{z}_i)$，对偶问题与迭代分别为

    $$\max_{\|\boldsymbol{z}_i\|_2\le1}\ -f^{*}\left(-\sum_{i=1}^{p}B_i^T\boldsymbol{z}_i\right),\qquad \boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+\left(\sum_{i=1}^{p}B_i^T\boldsymbol{z}_i^k\right)^T\boldsymbol{x}\right\},\quad \boldsymbol{z}_i^{k+1}=P_{C_i}\left(\boldsymbol{z}_i^k+tB_i\boldsymbol{x}^{k+1}\right),$$

    即每个 $\boldsymbol{z}_i$ 的更新彼此独立，只是各自的球投影。

这里体现了对偶方法的“可分”优势：$p$ 个投影互不耦合、可以并行。这里用 $C\in\mathbb{R}^{2000\times1000}$、$B_i\in\mathbb{R}^{10\times1000}$、$p=500$、$f(\boldsymbol{x})=\frac{1}{2}\|C\boldsymbol{x}-\boldsymbol{d}\|_2^2$ 的算例，画出了梯度型与 FISTA 加速型对偶近似点梯度法的收敛曲线。

## 例题

!!! example "例 1.1（范数项的投影步）"
    在命题 4.1 中取 $\|\cdot\|=\|\cdot\|_2$（自对偶）、$\boldsymbol{b}=(1,1)^T$、$t=0.5$，求 $\boldsymbol{w}=(4,1)^T$ 处的 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})$。

??? note "解答"
    由命题 4.1，$\operatorname{prox}_{th^{*}}(\boldsymbol{w})=P_{\|\boldsymbol{z}\|_2\le1}(\boldsymbol{w}-t\boldsymbol{b})$。先算 $\boldsymbol{w}-t\boldsymbol{b}=(3.5,0.5)^T$，其 2 范数为 $\sqrt{12.5}\approx3.536>1$，故需向单位球投影：

    $$\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\frac{(3.5,\ 0.5)^T}{3.536}\approx(0.990,\ 0.141)^T.$$

    若 $\boldsymbol{w}-t\boldsymbol{b}$ 的范数本来不超过 $1$，投影是恒等映射，此时球约束不起作用。

## 习题

1. 设 $h(\boldsymbol{y})=\|\boldsymbol{y}\|_1$，求 $h^{*}$ 与 $\operatorname{prox}_{th^{*}}$，并说明对偶变量被限制在哪个集合中。

2. 设 $h(\boldsymbol{y})=\frac12\|\boldsymbol{y}-\boldsymbol{b}\|_2^2$，求 $h^{*}$ 与 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})$。

3. 用定理 2.1（在其中取 $f=h$、$\lambda=t$）推出 $\operatorname{prox}_{t^{-1}h^{*}}(\boldsymbol{w}/t)=\frac{\boldsymbol{w}-\operatorname{prox}_{th}(\boldsymbol{w})}{t}$。

??? note "习题答案"
    **1.** $h^{*}(\boldsymbol{z})=\delta_{\{\|\boldsymbol{z}\|_\infty\le1\}}(\boldsymbol{z})$，其近似点算子是逐分量的截断 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\operatorname{clip}_{[-1,1]}(\boldsymbol{w})$，故对偶变量落在 $\ell_\infty$ 单位方盒内。

    **2.** 上确界 $\sup_{\boldsymbol{y}}\{\boldsymbol{z}^T\boldsymbol{y}-\frac12\|\boldsymbol{y}-\boldsymbol{b}\|_2^2\}$ 在 $\boldsymbol{y}=\boldsymbol{z}+\boldsymbol{b}$ 处取到，代入得 $h^{*}(\boldsymbol{z})=\frac12\|\boldsymbol{z}\|_2^2+\boldsymbol{b}^T\boldsymbol{z}$；于是 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\arg\min_{\boldsymbol{z}}\{t(\frac12\|\boldsymbol{z}\|_2^2+\boldsymbol{b}^T\boldsymbol{z})+\frac12\|\boldsymbol{z}-\boldsymbol{w}\|_2^2\}$，梯度条件 $(t+1)\boldsymbol{z}=\boldsymbol{w}-t\boldsymbol{b}$ 给出 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\frac{\boldsymbol{w}-t\boldsymbol{b}}{1+t}$。

    **3.** 在定理 2.1 中取 $\boldsymbol{x}=\boldsymbol{w}$、$\lambda=t$、$f=h$，得 $\boldsymbol{w}=\operatorname{prox}_{th}(\boldsymbol{w})+t\operatorname{prox}_{t^{-1}h^{*}}(\boldsymbol{w}/t)$，移项除以 $t$ 即得该恒等式；它把 “对 $h^{*}$ 求近似点” 换成 “对 $h$ 求近似点”，是命题 4.1 那类投影步的另一种算法。

## 相关页面

- 概览：[对偶算法](dual-algorithms.md)
- 兄弟页：[从原问题到对偶问题](dual-algorithms-dual-problem.md)、[原始–对偶混合梯度与 Chambolle–Pock](dual-algorithms-chambolle-pock.md)
- 先修：[对偶理论](duality.md)、[梯度类方法与加速](gradient-accelerated.md)
- 后续：[增广拉格朗日函数法](alm.md)（乘子更新与本页的 Moreau 分解同源）、[交替方向乘子法](admm.md)
- 具体问题：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 求解子问题：[Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)
