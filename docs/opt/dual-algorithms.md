# 对偶算法

原问题的复合结构 $f(\boldsymbol{x})+h(A\boldsymbol{x})$ 常常让近端方法无从下手：即使 $h$ 的近似点算子有闭式解，$h(A\boldsymbol{x})$ 一般也没有。对偶算法把这一困难搬到对偶变量上，在对偶问题里做一阶方法，再用 Moreau 分解把结果翻译回原始变量。本页讲两条路线：只在对偶变量上迭代的**对偶近似点梯度法**，以及同时更新两类变量的**原始–对偶混合梯度算法**（primal–dual hybrid gradient，PDHG）与其 Chambolle–Pock 变体，最后给出收敛性。

!!! tip "前置与后续"
    前置：凸函数、共轭函数与 Lagrangian 对偶，以及近似点梯度法的基本格式。后续阅读：[对偶理论](duality.md)、[梯度类方法与加速](gradient-accelerated.md)、[交替方向乘子法](admm.md)；[增广拉格朗日函数法](alm.md)给出了与本页第 2 节同源的另一条推导。
    
## 1. 从原问题到对偶问题

!!! abstract "定义 1.1（分离形式与原–对偶问题）"
    设 $f$ 与 $h$ 分别是 $\mathbb{R}^n$ 与 $\mathbb{R}^m$ 上的适当闭凸函数，$A\in\mathbb{R}^{m\times n}$。称
    
    $$(P)\quad\min_{\boldsymbol{x}}\ \psi(\boldsymbol{x})=f(\boldsymbol{x})+h(A\boldsymbol{x})$$
    
    为**原问题**（primal problem）。引入辅助变量 $\boldsymbol{y}$ 把两个函数分离，得到等价约束问题 $\min f(\boldsymbol{x})+h(\boldsymbol{y})$ 与约束 $A\boldsymbol{x}=\boldsymbol{y}$，其拉格朗日函数 $L(\boldsymbol{x},\boldsymbol{y},\boldsymbol{z})=f(\boldsymbol{x})+h(\boldsymbol{y})+\boldsymbol{z}^T(A\boldsymbol{x}-\boldsymbol{y})$ 对应的对偶问题是
    
    $$(D)\quad\max_{\boldsymbol{z}}\ \varphi(\boldsymbol{z})=-f^{*}(-A^T\boldsymbol{z})-h^{*}(\boldsymbol{z}).$$
    
对偶问题对一阶算法很“友好”：$(D)$ 无约束或只有简单约束；$\varphi$ 可微，或者非光滑部分带有闭式的近似点算子；$\varphi$ 还常有**可分**结构，能拆成更小的并行子问题。直接对 $(P)$ 用次梯度法太慢且步长难选，用梯度法又要求 $h(A\boldsymbol{x})$ 可微，于是本讲把 $\varphi$ 拆成“梯度 Lipschitz 的光滑项 + 近似点算子好算的非光滑项”。

!!! abstract "定理 1.1（强凸函数共轭的光滑性）"
    设 $f$ 是适当且闭的强凸函数，强凸参数 $\mu>0$。则 $f^{*}$ 在全空间 $\mathbb{R}^n$ 上有定义且可微，并获得如下**余强制性**（coercivity）：对任意 $\boldsymbol{y}_1,\boldsymbol{y}_2$，
    
    $$(\boldsymbol{y}_1-\boldsymbol{y}_2)^T\left(\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\right)\ge\mu\left\|\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\right\|_2^2,$$
    
    从而 $\nabla f^{*}$ 是 $\frac{1}{\mu}$-Lipschitz 连续的。
    
??? note "证明"
    **要证**：$f^{*}$ 处处有限且可微，并且 $\nabla f^{*}$ 满足常数为 $\frac{1}{\mu}$ 的 Lipschitz 估计。
    
    对固定的 $\boldsymbol{y}$，$f(\boldsymbol{x})-\boldsymbol{y}^T\boldsymbol{x}$ 强凸，有唯一极小点 $\boldsymbol{x}(\boldsymbol{y})$，故 $f^{*}(\boldsymbol{y})=\boldsymbol{y}^T\boldsymbol{x}(\boldsymbol{y})-f(\boldsymbol{x}(\boldsymbol{y}))$ 有限。最优性条件 $\boldsymbol{y}\in\partial f(\boldsymbol{x})$ 等价于 $f^{*}(\boldsymbol{y})=\boldsymbol{x}^T\boldsymbol{y}-f(\boldsymbol{x})$，再配合 $f^{**}=f$ 可知 $f^{*}$ 在 $\boldsymbol{y}$ 处的次微分只含唯一的 $\boldsymbol{x}$，故 $f^{*}$ 可微且 $\nabla f^{*}(\boldsymbol{y})=\boldsymbol{x}$。
    
    记 $\boldsymbol{x}_i=\nabla f^{*}(\boldsymbol{y}_i)$。由 $\tilde f(\boldsymbol{x})=f(\boldsymbol{x})-\frac{\mu}{2}\|\boldsymbol{x}\|_2^2$ 是凸函数与 $\boldsymbol{y}_i-\mu\boldsymbol{x}_i\in\partial\tilde f(\boldsymbol{x}_i)$，写出 $i=1,2$ 的两次次梯度不等式并相加，得
    
    $$(\boldsymbol{y}_1-\boldsymbol{y}_2)^T(\boldsymbol{x}_1-\boldsymbol{x}_2)\ge\mu\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2^2,$$
    
    把 $\boldsymbol{x}_i=\nabla f^{*}(\boldsymbol{y}_i)$ 代入即得余强制性；再由 Cauchy–Schwarz 不等式约去公因子 $\|\nabla f^{*}(\boldsymbol{y}_1)-\nabla f^{*}(\boldsymbol{y}_2)\|_2$，就是 $\frac{1}{\mu}$-Lipschitz 估计。$\square$
    
!!! abstract "命题 1.1（复合项的光滑性）"
    在与定理 1.1 相同的假设下，$g(\boldsymbol{z})=f^{*}(-A^T\boldsymbol{z})$ 可微，且 $\nabla g(\boldsymbol{z})=-A\nabla f^{*}(-A^T\boldsymbol{z})$ 是 $\frac{\|A\|_2^2}{\mu}$-Lipschitz 连续的。
    
??? note "证明"
    **要证**：$\|\nabla g(\boldsymbol{z}_1)-\nabla g(\boldsymbol{z}_2)\|_2\le\frac{\|A\|_2^2}{\mu}\|\boldsymbol{z}_1-\boldsymbol{z}_2\|_2$ 对一切 $\boldsymbol{z}_1,\boldsymbol{z}_2$ 成立。
    
    由链式法则与算子范数的定义，
    
    $$\left\|\nabla g(\boldsymbol{z}_1)-\nabla g(\boldsymbol{z}_2)\right\|_2\le\|A\|_2\left\|\nabla f^{*}(-A^T\boldsymbol{z}_1)-\nabla f^{*}(-A^T\boldsymbol{z}_2)\right\|_2\le\frac{\|A\|_2}{\mu}\left\|A^T(\boldsymbol{z}_1-\boldsymbol{z}_2)\right\|_2\le\frac{\|A\|_2^2}{\mu}\|\boldsymbol{z}_1-\boldsymbol{z}_2\|_2,$$
    
    第二个不等号用了定理 1.1 的 Lipschitz 估计。故 $\nabla g$ 的 Lipschitz 常数为 $\frac{\|A\|_2^2}{\mu}$，命题得证。$\square$
    
于是 $\varphi(\boldsymbol{z})=-f^{*}(-A^T\boldsymbol{z})-h^{*}(\boldsymbol{z})$ 正好是“光滑项 + 简单非光滑项”的复合结构，适合用近似点梯度法求解；矩阵的尺度通过 $\frac{\|A\|_2^2}{\mu}$ 直接决定了可用的步长。

## 2. 对偶近似点梯度法

最简单的做法是对偶（次）梯度法。以等式约束问题 $\min\ f(\boldsymbol{x})$，s.t. $A\boldsymbol{x}=\boldsymbol{b}$ 为例，其对偶问题为 $\min\ f^{*}(-A^T\boldsymbol{z})+\boldsymbol{b}^T\boldsymbol{z}$（设 $\operatorname{dom}f^{*}=\mathbb{R}^m$），迭代为

$$\hat{\boldsymbol{x}}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+\boldsymbol{z}^TA\boldsymbol{x}\right\},\qquad \boldsymbol{z}^{+}=\boldsymbol{z}+t(A\hat{\boldsymbol{x}}-\boldsymbol{b}),$$

其中 $\hat{\boldsymbol{x}}\in\partial f^{*}(-A^T\boldsymbol{z})$ 是 $f^{*}$ 在 $-A^T\boldsymbol{z}$ 处的次梯度，$\boldsymbol{b}-A\hat{\boldsymbol{x}}$ 是对偶目标在 $\boldsymbol{z}$ 处的次梯度，故这是次梯度上升法；$f$ 强凸时 $f^{*}$ 可微，它就退化为对偶梯度上升法。当 $\hat{\boldsymbol{x}}$ 容易计算时该方法很有效，但总体上速度慢、步长难选，且对偶函数的定义域可能非平凡——这正是要用近似点梯度法的原因。

$(D)$ 是极大化问题，故近似点梯度法取上升方向。取步长 $t>0$，迭代格式为

$$\boldsymbol{z}^{k+1}=\operatorname{prox}_{th^{*}}\left(\boldsymbol{z}^{k}+tA\nabla f^{*}(-A^T\boldsymbol{z}^{k})\right),$$

先沿光滑项 $-f^{*}(-A^T\boldsymbol{z})$ 的梯度上升，再对非光滑项 $-h^{*}$ 做近似点映射。若 $f$ 可分，下面的 $\boldsymbol{x}$ 子问题随之分解为若干独立的小问题；步长既可取常数，也可用回溯线搜索确定。

!!! abstract "定理 2.1（Moreau 分解）"
    设 $f$ 是适当闭凸函数，$\operatorname{prox}_{f}(\boldsymbol{x})=\arg\min_{\boldsymbol{u}}\left\{f(\boldsymbol{u})+\frac{1}{2}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2\right\}$。则对任意 $\boldsymbol{x}$ 与任意 $\lambda>0$，
    
    $$\boldsymbol{x}=\operatorname{prox}_{\lambda f}(\boldsymbol{x})+\lambda\operatorname{prox}_{\lambda^{-1}f^{*}}\left(\frac{\boldsymbol{x}}{\lambda}\right),$$
    
    取 $\lambda=1$ 即 $\boldsymbol{x}=\operatorname{prox}_{f}(\boldsymbol{x})+\operatorname{prox}_{f^{*}}(\boldsymbol{x})$：恒等映射总可以拆成 $f$ 与 $f^{*}$ 两个近似点算子之和。
    
??? note "证明"
    **要证**：若 $\boldsymbol{p}=\operatorname{prox}_{\lambda f}(\boldsymbol{x})$，则 $\boldsymbol{x}-\boldsymbol{p}=\lambda\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$。
    
    由 $\boldsymbol{p}$ 的最优性条件 $0\in\lambda\partial f(\boldsymbol{p})+\boldsymbol{p}-\boldsymbol{x}$ 得 $\frac{\boldsymbol{x}-\boldsymbol{p}}{\lambda}\in\partial f(\boldsymbol{p})$；而共轭理论给出 $\boldsymbol{y}\in\partial f(\boldsymbol{p})$ 与 $\boldsymbol{p}\in\partial f^{*}(\boldsymbol{y})$ 等价，故 $\boldsymbol{p}\in\partial f^{*}\left(\frac{\boldsymbol{x}-\boldsymbol{p}}{\lambda}\right)$。
    
    另一方面，$\boldsymbol{w}=\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)$ 的最优性条件是 $\boldsymbol{x}-\lambda\boldsymbol{w}\in\partial f^{*}(\boldsymbol{w})$。取 $\boldsymbol{w}=\frac{\boldsymbol{x}-\boldsymbol{p}}{\lambda}$ 时左端恰为 $\boldsymbol{p}$，故它就是所求的近似点，即 $\lambda\operatorname{prox}_{\lambda^{-1}f^{*}}(\boldsymbol{x}/\lambda)=\boldsymbol{x}-\boldsymbol{p}$。$\square$
    
对偶迭代还有一层等价解释：令 $\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^T\boldsymbol{z}^k)$，整步迭代就可以只用原始变量写出，这正是讲义所说的**交替极小**（alternating minimization）形式。

!!! abstract "定理 2.2（对偶近似点梯度法的原始形式）"
    设 $f,h$ 适当闭凸，$h^{**}=h$，$\boldsymbol{x}^{k+1}=\nabla f^{*}(-A^T\boldsymbol{z}^k)$。则第 2 节开头的对偶迭代等价于三步格式
    
    $$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+(A^T\boldsymbol{z}^k)^T\boldsymbol{x}\right\},\quad \boldsymbol{y}^{k+1}=\arg\min_{\boldsymbol{y}}\left\{h(\boldsymbol{y})-(A^T\boldsymbol{z}^k)^T(\boldsymbol{y}-A\boldsymbol{x}^{k+1})+\frac{t}{2}\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}\|_2^2\right\},\quad \boldsymbol{z}^{k+1}=\boldsymbol{z}^k+t(A\boldsymbol{x}^{k+1}-\boldsymbol{y}^{k+1}),$$
    
    也就是“先对 $\boldsymbol{x}$ 极小化 $L$、再对 $\boldsymbol{y}$ 极小化增广拉格朗日函数 $L_t$、最后对 $\boldsymbol{z}$ 做上升”的交替极小格式。
    
??? note "推导"
    **目标**：用定理 2.1 把 $\boldsymbol{z}^{k+1}=\operatorname{prox}_{th^{*}}(\boldsymbol{z}^k+tA\boldsymbol{x}^{k+1})$ 化为上述关于 $\boldsymbol{x},\boldsymbol{y},\boldsymbol{z}$ 的三步格式。
    
    由共轭函数定义 $f^{*}(\boldsymbol{y})=\sup_{\boldsymbol{x}}\{\boldsymbol{y}^T\boldsymbol{x}-f(\boldsymbol{x})\}$，上确界在 $\boldsymbol{x}=\nabla f^{*}(\boldsymbol{y})$ 处取到，取 $\boldsymbol{y}=-A^T\boldsymbol{z}^k$ 即得第一步。在定理 2.1 中取 $\lambda=t$、$f=h^{*}$ 并注意 $h^{**}=h$，
    
    $$\boldsymbol{z}^k+tA\boldsymbol{x}^{k+1}=\operatorname{prox}_{th^{*}}\left(\boldsymbol{z}^k+tA\boldsymbol{x}^{k+1}\right)+t\operatorname{prox}_{t^{-1}h}\left(\frac{\boldsymbol{z}^k}{t}+A\boldsymbol{x}^{k+1}\right)=\boldsymbol{z}^{k+1}+t\boldsymbol{y}^{k+1},$$
    
    即 $\boldsymbol{z}^{k+1}=\boldsymbol{z}^k+t(A\boldsymbol{x}^{k+1}-\boldsymbol{y}^{k+1})$。另一边，
    
    $$\frac{t}{2}\left\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}-\frac{\boldsymbol{z}^k}{t}\right\|_2^2=\frac{t}{2}\left\|\boldsymbol{y}-A\boldsymbol{x}^{k+1}\right\|_2^2-(\boldsymbol{z}^k)^T(\boldsymbol{y}-A\boldsymbol{x}^{k+1})+\frac{1}{2t}\|\boldsymbol{z}^k\|_2^2,$$
    
    末项与 $\boldsymbol{y}$ 无关，故 $\boldsymbol{y}^{k+1}$ 的定义恰是第二步的二次正则极小化。
    
    **结论**：对偶近似点梯度法的每一步都对应原始变量的一次极小化、一次近端极小化与一次对偶上升，故它等价于上述交替极小格式。$\square$
    
## 3. 应用举例

第一个应用是**正则化范数近似**：设 $f$ 强凸，$\|\cdot\|$ 是任意范数，考虑 $\min_{\boldsymbol{x}} f(\boldsymbol{x})+\|A\boldsymbol{x}-\boldsymbol{b}\|$。此时 $h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|$，其共轭是对偶范数单位球的指示函数（见命题 3.1），对偶问题变成球约束上的光滑极大化，非光滑步只是一次投影。

!!! abstract "命题 3.1（范数项的共轭与近似点算子）"
    设 $\|\cdot\|_*$ 是 $\|\cdot\|$ 的对偶范数，$h(\boldsymbol{y})=\|\boldsymbol{y}-\boldsymbol{b}\|$。则
    
    $$h^{*}(\boldsymbol{z})=\begin{cases}\boldsymbol{b}^T\boldsymbol{z},&\|\boldsymbol{z}\|_*\le1,\\+\infty,&\text{其他},\end{cases}\qquad \operatorname{prox}_{th^{*}}(\boldsymbol{w})=P_{\|\boldsymbol{z}\|_*\le1}(\boldsymbol{w}-t\boldsymbol{b}),$$
    
    其中 $P$ 表示到集合上的欧氏投影。
    
??? note "推导"
    **目标**：求出 $h^{*}$ 的表达式与 $\operatorname{prox}_{th^{*}}$ 的闭式解。
    
    由共轭函数定义并作换元 $\boldsymbol{u}=\boldsymbol{y}-\boldsymbol{b}$，
    
    $$h^{*}(\boldsymbol{z})=\sup_{\boldsymbol{u}}\left\{(\boldsymbol{u}+\boldsymbol{b})^T\boldsymbol{z}-\|\boldsymbol{u}\|\right\}=\boldsymbol{b}^T\boldsymbol{z}+\sup_{\boldsymbol{u}}\left\{\boldsymbol{u}^T\boldsymbol{z}-\|\boldsymbol{u}\|\right\},$$
    
    而对偶范数满足 $\|\boldsymbol{z}\|_*=\sup_{\boldsymbol{u}\ne\boldsymbol{0}}\frac{\boldsymbol{u}^T\boldsymbol{z}}{\|\boldsymbol{u}\|}$，故最后一个上确界当 $\|\boldsymbol{z}\|_*\le1$ 时为零，否则为 $+\infty$。再算近似点算子，
    
    $$\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\arg\min_{\|\boldsymbol{z}\|_*\le1}\left\{t\boldsymbol{b}^T\boldsymbol{z}+\frac{1}{2}\|\boldsymbol{z}-\boldsymbol{w}\|_2^2\right\}=\arg\min_{\|\boldsymbol{z}\|_*\le1}\frac{1}{2}\left\|\boldsymbol{z}-(\boldsymbol{w}-t\boldsymbol{b})\right\|_2^2.$$
    
    **结论**：$h^{*}(\boldsymbol{z})=\boldsymbol{b}^T\boldsymbol{z}+\delta_{\{\|\boldsymbol{z}\|_*\le1\}}(\boldsymbol{z})$（其中 $\delta_{S}$ 表示集合 $S$ 的指示函数，$S$ 内取 $0$、外取 $+\infty$），$\operatorname{prox}_{th^{*}}$ 是从 $\boldsymbol{w}-t\boldsymbol{b}$ 到对偶范数单位球的投影；相应地 $(D)$ 为 $\max_{\|\boldsymbol{z}\|_*\le1}-f^{*}(-A^T\boldsymbol{z})-\boldsymbol{b}^T\boldsymbol{z}$，迭代为 $\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\{f(\boldsymbol{x})+(A^T\boldsymbol{z}^k)^T\boldsymbol{x}\}$ 与 $\boldsymbol{z}^{k+1}=P_{\|\boldsymbol{z}\|_*\le1}(\boldsymbol{z}^k+t(A\boldsymbol{x}^{k+1}-\boldsymbol{b}))$。
    
第二个应用是**分块范数之和**：设 $B_i\in\mathbb{R}^{m_i\times n}$，求解 $\min_{\boldsymbol{x}} f(\boldsymbol{x})+\sum_{i=1}^{p}\|B_i\boldsymbol{x}\|_2$。取 $\boldsymbol{y}=(\boldsymbol{y}_1,\dots,\boldsymbol{y}_p)$、$h(\boldsymbol{y})=\sum_{i}\|\boldsymbol{y}_i\|_2$、$A=[B_1^T\ \cdots\ B_p^T]^T$，则共轭按分块求和，对偶变量被限制在 $p$ 个欧氏单位球里。

!!! abstract "命题 3.2（分块范数之和的对偶）"
    设 $C_i$ 是 $\mathbb{R}^{m_i}$ 中的单位欧氏球。则 $h^{*}(\boldsymbol{z})=\sum_{i=1}^{p}\delta_{C_i}(\boldsymbol{z}_i)$，对偶问题与迭代分别为
    
    $$\max_{\|\boldsymbol{z}_i\|_2\le1}\ -f^{*}\left(-\sum_{i=1}^{p}B_i^T\boldsymbol{z}_i\right),\qquad \boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+\left(\sum_{i=1}^{p}B_i^T\boldsymbol{z}_i^k\right)^T\boldsymbol{x}\right\},\quad \boldsymbol{z}_i^{k+1}=P_{C_i}\left(\boldsymbol{z}_i^k+tB_i\boldsymbol{x}^{k+1}\right),$$
    
    即每个 $\boldsymbol{z}_i$ 的更新彼此独立，只是各自的球投影。
    
这里体现了对偶方法的“可分”优势：$p$ 个投影互不耦合、可以并行。讲义用 $C\in\mathbb{R}^{2000\times1000}$、$B_i\in\mathbb{R}^{10\times1000}$、$p=500$、$f(\boldsymbol{x})=\frac{1}{2}\|C\boldsymbol{x}-\boldsymbol{d}\|_2^2$ 的算例，画出了梯度型与 FISTA 加速型对偶近似点梯度法的收敛曲线。

## 4. 原始–对偶混合梯度算法

由于 $h$ 闭凸，$h^{**}=h$，原问题可以写成一个极小–极大问题，即鞍点问题：

$$(\mathrm{LPD})\quad\min_{\boldsymbol{x}}\max_{\boldsymbol{z}}\ \psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z})=f(\boldsymbol{x})-h^{*}(\boldsymbol{z})+\boldsymbol{z}^TA\boldsymbol{x}.$$

另一种常用写法是对约束问题直接构造拉格朗日函数 $(\mathrm{LP})\ \min_{\boldsymbol{x},\boldsymbol{y}}\max_{\boldsymbol{z}}\ f(\boldsymbol{x})+h(\boldsymbol{y})+\boldsymbol{z}^T(A\boldsymbol{x}-\boldsymbol{y})$。对凸问题，强对偶成立时求原问题的最小值等价于求 $L$ 的鞍点；但 min–max 本身属于困难的一类问题，非凸情形下鞍点结构异常复杂，故以下只讨论 $f,h$ 均为凸函数的情形。

!!! abstract "定义 4.1（鞍点）"
    设 $X,Z$ 分别是 $\boldsymbol{x},\boldsymbol{z}$ 的取值空间。若 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 满足
    
    $$\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}),\qquad\forall\boldsymbol{x}\in X,\ \boldsymbol{z}\in Z,$$
    
    则称它为 $(\mathrm{LPD})$ 的一个**鞍点**（saddle point）：对固定的 $\hat{\boldsymbol{z}}$ 它关于 $\boldsymbol{x}$ 极小，对固定的 $\hat{\boldsymbol{x}}$ 它关于 $\boldsymbol{z}$ 极大。
    
PDHG 的思想是分别对两类变量做近似点梯度：先固定 $\boldsymbol{x}^k$ 对 $\boldsymbol{z}$ 做近似点梯度上升，再固定更新后的 $\boldsymbol{z}^{k+1}$ 对 $\boldsymbol{x}$ 做近似点梯度下降。两步都写成带二次正则的极值问题，从而可以化为近似点算子。

!!! abstract "命题 4.1（PDHG 的近似点形式）"
    设步长 $\alpha_k,\delta_k>0$。迭代
    
    $$\boldsymbol{z}^{k+1}=\arg\max_{\boldsymbol{z}}\left\{-h^{*}(\boldsymbol{z})+\left\langle A\boldsymbol{x}^{k},\boldsymbol{z}-\boldsymbol{z}^{k}\right\rangle-\frac{1}{2\delta_k}\|\boldsymbol{z}-\boldsymbol{z}^{k}\|_2^2\right\},\qquad \boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x})+(A^T\boldsymbol{z}^{k+1})^T(\boldsymbol{x}-\boldsymbol{x}^{k})+\frac{1}{2\alpha_k}\|\boldsymbol{x}-\boldsymbol{x}^{k}\|_2^2\right\}$$
    
    等价于 $\boldsymbol{z}^{k+1}=\operatorname{prox}_{\delta_kh^{*}}(\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k})$ 与 $\boldsymbol{x}^{k+1}=\operatorname{prox}_{\alpha_kf}(\boldsymbol{x}^{k}-\alpha_kA^T\boldsymbol{z}^{k+1})$，其中 $\alpha_k,\delta_k$ 分别是原始变量与对偶变量的步长。
    
??? note "推导"
    **目标**：把两个带二次正则的极值问题分别化为 $h^{*}$ 与 $f$ 的近似点算子。
    
    把对偶半步的二次项配方，
    
    $$-\frac{1}{2\delta_k}\left\|\boldsymbol{z}-\boldsymbol{z}^{k}-\delta_kA\boldsymbol{x}^{k}\right\|_2^2=-\frac{1}{2\delta_k}\|\boldsymbol{z}-\boldsymbol{z}^{k}\|_2^2+\left\langle A\boldsymbol{x}^{k},\boldsymbol{z}-\boldsymbol{z}^{k}\right\rangle-\frac{\delta_k}{2}\left\|A\boldsymbol{x}^{k}\right\|_2^2,$$
    
    末项与 $\boldsymbol{z}$ 无关，故该极大化等价于极大化 $-h^{*}(\boldsymbol{z})-\frac{1}{2\delta_k}\|\boldsymbol{z}-\boldsymbol{z}^{k}-\delta_kA\boldsymbol{x}^{k}\|_2^2$，即 $\boldsymbol{z}^{k+1}=\operatorname{prox}_{\delta_kh^{*}}(\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k})$。原始半步同理，
    
    $$\frac{1}{2\alpha_k}\left\|\boldsymbol{x}-\boldsymbol{x}^{k}+\alpha_kA^T\boldsymbol{z}^{k+1}\right\|_2^2=\frac{1}{2\alpha_k}\|\boldsymbol{x}-\boldsymbol{x}^{k}\|_2^2+(A^T\boldsymbol{z}^{k+1})^T(\boldsymbol{x}-\boldsymbol{x}^{k})+\frac{\alpha_k}{2}\left\|A^T\boldsymbol{z}^{k+1}\right\|_2^2,$$
    
    末项与 $\boldsymbol{x}$ 无关，故 $\boldsymbol{x}^{k+1}=\operatorname{prox}_{\alpha_kf}(\boldsymbol{x}^{k}-\alpha_kA^T\boldsymbol{z}^{k+1})$。
    
    **结论**：PDHG 每一步只用到 $f$ 与 $h^{*}$ 的近似点算子，从不需要计算 $h(A\boldsymbol{x})$ 的近似点。$\square$
    
原始变量与对偶变量的更新顺序无关紧要：先更新原始变量等价于在另一初值下先更新对偶变量。但 PDHG 的收敛性需要较强条件，某些情形下未必收敛；Chambolle–Pock 算法只在 PDHG 的对偶半步里把 $\boldsymbol{x}^{k}$ 换成外推点 $\boldsymbol{y}^{k}$。

!!! abstract "命题 4.2（Chambolle–Pock 迭代）"
    取常步长 $\alpha_k=t$、$\delta_k=s$，初值 $\boldsymbol{y}^{0}=\boldsymbol{x}^{0}$，交替执行
    
    $$\boldsymbol{z}^{k+1}=\operatorname{prox}_{sh^{*}}\left(\boldsymbol{z}^{k}+sA\boldsymbol{y}^{k}\right),\quad \boldsymbol{x}^{k+1}=\operatorname{prox}_{tf}\left(\boldsymbol{x}^{k}-tA^T\boldsymbol{z}^{k+1}\right),\quad \boldsymbol{y}^{k+1}=2\boldsymbol{x}^{k+1}-\boldsymbol{x}^{k}=\boldsymbol{x}^{k+1}+\theta_k\left(\boldsymbol{x}^{k+1}-\boldsymbol{x}^{k}\right),$$
    
    与 PDHG 的唯一差别是多了一个外推步 $\boldsymbol{y}^{k+1}$，讲义取 $\theta_k=1$。
    
外推把 $\boldsymbol{x}$ 的历史带进对偶更新，使算法在 $st\|A\|_2^2<1$ 时对任意闭凸 $f,h$（只要鞍点存在）收敛，见第 5 节。 以第 3 节的 LASSO 为例，Chambolle–Pock 与 PDHG 的差别只是把对偶半步里的 $\boldsymbol{x}^{k}$ 换成 $\boldsymbol{y}^{k}$，即 $\boldsymbol{z}^{k+1}=(\boldsymbol{z}^{k}+\delta_kA\boldsymbol{y}^{k}-\delta_k\boldsymbol{b})/(\delta_k+1)$，原始半步仍是 $\operatorname{prox}_{\alpha_k\mu\|\cdot\|_1}$；讲义比较了这两种格式在 LASSO 上的收敛曲线。

## 5. 收敛性分析

要谈收敛，先要有度量“离鞍点多远”的尺子。讲义用**部分原始–对偶间隙**：把对偶变量的收益在 $B_2$ 内全部兑现、把原始变量的代价在 $B_1$ 内压到最低，剩下的差就是间隙。

!!! abstract "定义 5.1（部分原始–对偶间隙）"
    设 $B_1\subset X$、$B_2\subset Z$ 非空，称
    
    $$G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})=\max_{\boldsymbol{z}'\in B_2}\psi_{\mathrm{PD}}(\boldsymbol{x},\boldsymbol{z}')-\min_{\boldsymbol{x}'\in B_1}\psi_{\mathrm{PD}}(\boldsymbol{x}',\boldsymbol{z})$$
    
    为**部分原始–对偶间隙**（partial primal–dual gap）。它非负且在鞍点处为零，故可以当作最优性残差。
    
!!! abstract "命题 5.1（间隙的非负性与零点）"
    若 $B_1\times B_2$ 含 $(\mathrm{LPD})$ 的一个鞍点 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$，则对一切 $(\boldsymbol{x},\boldsymbol{z})\in X\times Z$ 有 $G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge0$，且 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$。
    
??? note "证明"
    **要证**：间隙恒非负，并在鞍点处取零。
    
    因 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\in B_1\times B_2$，上确界与下确界分别在 $B_2$、$B_1$ 上取，故
    
    $$G_{B_1\times B_2}(\boldsymbol{x},\boldsymbol{z})\ge\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})-\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z})=\left(\psi_{\mathrm{PD}}(\boldsymbol{x},\hat{\boldsymbol{z}})-\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\right)+\left(\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})-\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z})\right)\ge0,$$
    
    两个括号由鞍点不等式均非负。在鞍点处，$\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}')\le\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 与 $\psi_{\mathrm{PD}}(\boldsymbol{x}',\hat{\boldsymbol{z}})\ge\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 给出 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\le0$，结合非负性即得 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$。$\square$
    
反过来，若 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\in\operatorname{int}(B_1\times B_2)$ 且间隙为零，则它必是鞍点（习题 3），故间隙为零在有内点的情形下可作为鞍点的判据。

!!! abstract "定理 5.1（Chambolle–Pock 的收敛性）"
    设 $f,h$ 为闭凸函数，$(\mathrm{LPD})$ 存在鞍点 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$。在命题 4.2 的迭代中取常步长 $\alpha_k=t$、$\delta_k=s$ 且 $st<\frac{1}{L}$，其中 $L=\|A\|_2^2$，则序列 $\{(\boldsymbol{x}^{k},\boldsymbol{z}^{k})\}$ 具有下列性质：
    (a) 取常数 $C\le(1-Lst)^{-1}$，对一切 $k$ 有
    
    $$\frac{\|\boldsymbol{x}^{k}-\hat{\boldsymbol{x}}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{k}-\hat{\boldsymbol{z}}\|_2^2}{2s}\le C\left(\frac{\|\boldsymbol{x}^{0}-\hat{\boldsymbol{x}}\|_2^2}{2t}+\frac{\|\boldsymbol{z}^{0}-\hat{\boldsymbol{z}}\|_2^2}{2s}\right);$$
    
    (b) 记遍历平均 $\bar{\boldsymbol{x}}^{N}=\frac{1}{N}\sum_{k=1}^{N}\boldsymbol{x}^{k}$、$\bar{\boldsymbol{z}}^{N}=\frac{1}{N}\sum_{k=1}^{N}\boldsymbol{z}^{k}$，则对任意 $B_1\times B_2\subset X\times Z$，
    
    $$G_{B_1\times B_2}(\bar{\boldsymbol{x}}^{N},\bar{\boldsymbol{z}}^{N})\le\frac{D(B_1,B_2)}{N},\qquad D(B_1,B_2)=\sup_{(\boldsymbol{x},\boldsymbol{z})\in B_1\times B_2}\left\{\frac{\|\boldsymbol{x}-\boldsymbol{x}^{0}\|_2^2}{2t}+\frac{\|\boldsymbol{z}-\boldsymbol{z}^{0}\|_2^2}{2s}\right\},$$
    
    且 $\{(\bar{\boldsymbol{x}}^{N},\bar{\boldsymbol{z}}^{N})\}$ 的聚点是 $(\mathrm{LPD})$ 的一个鞍点；
    (c) 存在 $(\mathrm{LPD})$ 的一个鞍点 $(\boldsymbol{x}^{*},\boldsymbol{z}^{*})$，使 $\boldsymbol{x}^{k}\to\boldsymbol{x}^{*}$、$\boldsymbol{z}^{k}\to\boldsymbol{z}^{*}$。
    
这三条各有分工：(a) 是能量意义下的有界性，$C$ 只比 $1$ 大一点；(b) 是平均意义下的 $\mathcal{O}(1/N)$ 速率，$D$ 只依赖初值与步长；(c) 说明点列本身收敛，但讲义没有给出点列的速率，非强凸情形下一般也没有更好的速率。步长条件 $st\|A\|_2^2<1$ 与第 1 节的 Lipschitz 常数 $\frac{\|A\|_2^2}{\mu}$ 同源：$A$ 越大，可用步长越小。

## 例题

!!! example "例 1（LASSO 的 PDHG 一步）"
    设 $A=I_2$、$\boldsymbol{b}=(3,-0.5)^T$、$\mu=1$，求解 LASSO 问题 $\min_{\boldsymbol{x}}\mu\|\boldsymbol{x}\|_1+\frac{1}{2}\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2$。取 $\boldsymbol{x}^{0}=\boldsymbol{z}^{0}=\boldsymbol{0}$、步长 $\alpha_0=\delta_0=1$，用 PDHG 算一步。
    
??? note "解答"
    取 $f(\boldsymbol{x})=\mu\|\boldsymbol{x}\|_1$、$h(\boldsymbol{y})=\frac{1}{2}\|\boldsymbol{y}-\boldsymbol{b}\|_2^2$。由 $h^{*}(\boldsymbol{z})=\frac{1}{2}\|\boldsymbol{z}\|_2^2+\boldsymbol{b}^T\boldsymbol{z}$（上确界在 $\boldsymbol{y}=\boldsymbol{z}+\boldsymbol{b}$ 处取到），对偶半步为
    
    $$\boldsymbol{z}^{k+1}=\frac{\boldsymbol{z}^{k}+\delta_kA\boldsymbol{x}^{k}-\delta_k\boldsymbol{b}}{1+\delta_k}=\frac{(-3,\ 0.5)^T}{2}=(-1.5,\ 0.25)^T.$$
    
    原始半步是软阈值（soft-thresholding）：$\boldsymbol{x}^{k+1}=S_{\mu\alpha_k}\left(\boldsymbol{x}^{k}-\alpha_kA^T\boldsymbol{z}^{k+1}\right)=S_1\left((1.5,\ -0.25)^T\right)=(0.5,\ 0)$，其中 $S_{\lambda}(t)=\operatorname{sgn}(t)\max\{|t|-\lambda,0\}$。
    
    一步之后 $\boldsymbol{z}$ 已经指向 $-\boldsymbol{b}$ 方向，而 $\boldsymbol{x}$ 的分量 $0.5$ 恰好是 $1.5$ 减去阈值 $1$，另一个分量被压到 $0$。
    
!!! example "例 2（步长条件的检查）"
    设 $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，问 Chambolle–Pock 的等步长 $(t,s)=(0.4,0.4)$ 与 $(0.6,0.6)$ 是否满足定理 5.1 的条件；若把 $A$ 的每个元素乘以 $2$，结论如何变化？
    
??? note "解答"
    $A^TA=\operatorname{diag}(1,4)$，故 $L=\|A\|_2^2=4$，条件是 $st<\frac{1}{4}=0.25$。$(0.4,0.4)$ 给出 $st=0.16<0.25$，满足；$(0.6,0.6)$ 给出 $st=0.36>0.25$，不满足。若 $A\leftarrow2A$，则 $L\leftarrow4L=16$，条件收紧为 $st<0.0625$，步长必须缩小到原来的四分之一。
    
!!! example "例 3（范数项的投影步）"
    在命题 3.1 中取 $\|\cdot\|=\|\cdot\|_2$（自对偶）、$\boldsymbol{b}=(1,1)^T$、$t=0.5$，求 $\boldsymbol{w}=(4,1)^T$ 处的 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})$。
    
??? note "解答"
    由命题 3.1，$\operatorname{prox}_{th^{*}}(\boldsymbol{w})=P_{\|\boldsymbol{z}\|_2\le1}(\boldsymbol{w}-t\boldsymbol{b})$。先算 $\boldsymbol{w}-t\boldsymbol{b}=(3.5,0.5)^T$，其 2 范数为 $\sqrt{12.5}\approx3.536>1$，故需向单位球投影：
    
    $$\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\frac{(3.5,\ 0.5)^T}{3.536}\approx(0.990,\ 0.141)^T.$$
    
    若 $\boldsymbol{w}-t\boldsymbol{b}$ 的范数本来不超过 $1$，投影是恒等映射，此时球约束不起作用。
    
## 习题

1. 设 $h(\boldsymbol{y})=\|\boldsymbol{y}\|_1$，求 $h^{*}$ 与 $\operatorname{prox}_{th^{*}}$，并说明对偶变量被限制在哪个集合中。
2. 设 $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，给出两组满足定理 5.1 的等步长 $(t,t)$。
3. 设 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})\in\operatorname{int}(B_1\times B_2)$ 且 $G_{B_1\times B_2}(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})=0$，证明 $(\hat{\boldsymbol{x}},\hat{\boldsymbol{z}})$ 是 $(\mathrm{LPD})$ 的鞍点。

??? note "习题答案"
    **1.** $h^{*}(\boldsymbol{z})=\delta_{\{\|\boldsymbol{z}\|_\infty\le1\}}(\boldsymbol{z})$，其近似点算子是逐分量的截断 $\operatorname{prox}_{th^{*}}(\boldsymbol{w})=\operatorname{clip}_{[-1,1]}(\boldsymbol{w})$，故对偶变量落在 $\ell_\infty$ 单位方盒内。
    
    **2.** $L=\|A\|_2^2=4$，条件为 $t^2<0.25$ 即 $t<0.5$，例如 $t=0.4$ 或 $t=0.1$。
    
    **3.** 由内点性，间隙中的上确界与下确界分别在 $B_2$、$B_1$ 的内部取到，于是 $\psi_{\mathrm{PD}}(\hat{\boldsymbol{x}},\boldsymbol{z}')$ 在 $\hat{\boldsymbol{z}}$ 处取极大、$\psi_{\mathrm{PD}}(\boldsymbol{x}',\hat{\boldsymbol{z}})$ 在 $\hat{\boldsymbol{x}}$ 处取极小；又间隙为零说明两者相等，故鞍点不等式成立。
    
## 相关页面

- 先修：[对偶理论](duality.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 后续：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)
- 相关：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../math/numerical-linear-algebra/svd.md)、[Krylov 子空间方法与共轭梯度法](../math/numerical-linear-algebra/krylov-cg.md)

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 8 讲「对偶算法」，PDF p.1–29。
