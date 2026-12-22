# Jensen 不等式与保凸运算

按定义验证凸性往往繁琐，更常用的办法是把目标函数写成几个简单凸函数经保凸运算的组合。本页先给出凸函数最重要的不等式形式——Jensen 不等式，再系统列出保凸运算：非负加权和与仿射复合、逐点上确界、部分最小化、与标量函数的复合以及透视。分段线性函数、支撑函数、Schur 补与对数障碍函数之所以是凸的，原因全在这一页。

!!! tip "前置与后续"
    前置：凸函数的定义、上方图判据与二阶条件见[凸函数的定义与一二阶判据](convex-functions-basics.md)，本页反复引用其中的定义 2.1（凸性不等式）与定理 6.1（二阶条件）；凸集的交、仿射映射下的原像见[保凸运算与分离超平面](convex-sets-operations.md)。
    后续：兄弟页[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)用本页的逐点上确界证明共轭函数恒为闭凸；[对偶理论](duality.md)把部分最小化写成 Lagrange 对偶函数，[梯度类方法与加速](gradient-accelerated.md)用它解释邻近算子。

## 1. Jensen 不等式

凸函数最重要的不等式形式是「函数的期望不小于期望的函数」，它是熵与相对熵非负、EM 算法与变分推断的出发点。

!!! abstract "定理 1.1（Jensen 不等式）"
    设 $f$ 是凸函数且在 $\operatorname{dom} f$ 上连续（$f$ 在 $\mathbb{R}^n$ 上取有限值时自动成立），$\boldsymbol{z}$ 是取值于 $\operatorname{dom} f$ 的随机向量，$\mathbb{E}\|\boldsymbol{z}\|_2$ 与 $\mathbb{E}f(\boldsymbol{z})$ 都存在。则

    $$f(\mathbb{E}\boldsymbol{z})\le\mathbb{E}f(\boldsymbol{z}).$$

??? note "证明"
    **要证**：$f(\mathbb{E}\boldsymbol{z})\le\mathbb{E}f(\boldsymbol{z})$。

    **已知**：[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 2.1 给出的凸性不等式；$f$ 凸且在 $\operatorname{dom} f$ 上连续；$\mathbb{E}\|\boldsymbol{z}\|_2<+\infty$，$\mathbb{E}f(\boldsymbol{z})$ 有限。

    **第一步**（离散情形，对取值个数 $n$ 归纳）：设 $\boldsymbol{z}$ 以概率 $\theta_i\ge0$ 取 $\boldsymbol{x}_i$，$\sum_{i=1}^n\theta_i=1$。$n=2$ 就是定义 2.1，设 $n-1$ 时成立。若 $\theta_1=1$ 结论平凡，故设 $\theta_1<1$，令 $\tilde\theta_i=\theta_i/(1-\theta_1)$，则 $\tilde\theta_i\ge0$ 且 $\sum_{i\ge2}\tilde\theta_i=1$。

    **第二步**（把第 1 项与其余点的加权平均分开）：把两点 $\boldsymbol{x}_1$ 与 $\sum_{i\ge2}\tilde\theta_i\boldsymbol{x}_i$ 按权重 $\theta_1$、$1-\theta_1$ 代入定义 2.1，得

    $$f\Big(\sum_{i=1}^n\theta_i\boldsymbol{x}_i\Big)\le\theta_1f(\boldsymbol{x}_1)+(1-\theta_1)f\Big(\sum_{i\ge2}\tilde\theta_i\boldsymbol{x}_i\Big).$$

    **第三步**（对剩下的 $n-1$ 个点用归纳假设）：右端第二项满足 $f\big(\sum_{i\ge2}\tilde\theta_i\boldsymbol{x}_i\big)\le\sum_{i\ge2}\tilde\theta_if(\boldsymbol{x}_i)$，两边乘 $1-\theta_1>0$ 并与 $\theta_1f(\boldsymbol{x}_1)$ 相加，得 $f\big(\sum_i\theta_i\boldsymbol{x}_i\big)\le\sum_i\theta_if(\boldsymbol{x}_i)$，归纳完成。

    **第四步**（一般情形：离散近似后取极限）：取 $\boldsymbol{z}_n$ 为 $\boldsymbol{z}$ 的截断—量化版本，它只取有限个值且 $\boldsymbol{z}_n\to\boldsymbol{z}$；$\mathbb{E}\|\boldsymbol{z}\|_2<+\infty$ 保证截断误差可控，故 $\mathbb{E}\boldsymbol{z}_n\to\mathbb{E}\boldsymbol{z}$。对每个 $n$ 用离散结论得 $f(\mathbb{E}\boldsymbol{z}_n)\le\mathbb{E}f(\boldsymbol{z}_n)$；由 $f$ 连续得 $f(\mathbb{E}\boldsymbol{z}_n)\to f(\mathbb{E}\boldsymbol{z})$，由 $\boldsymbol{z}_n\to\boldsymbol{z}$ 与截断上的控制收敛得 $\mathbb{E}f(\boldsymbol{z}_n)\to\mathbb{E}f(\boldsymbol{z})$。令 $n\to\infty$ 即得 $f(\mathbb{E}\boldsymbol{z})\le\mathbb{E}f(\boldsymbol{z})$。

    **结论**：$f(\mathbb{E}\boldsymbol{z})\le\mathbb{E}f(\boldsymbol{z})$；反之在两点分布上它就是定义 2.1 的不等式，故两者等价。$\square$

对凹函数不等号反向。条件期望形式 $\mathbb{E}[f(\boldsymbol{z})\mid\mathcal{G}]\ge f(\mathbb{E}[\boldsymbol{z}\mid\mathcal{G}])$（$\mathcal{G}$ 为概率空间上的子 $\sigma$-代数）是[鞅过程](../probability/martingale.md)中构造下鞅的标准手段。

## 2. 非负加权和与仿射复合

两条最简单的保凸运算——非负加权和与仿射复合——把「凸函数之和」与「凸函数在仿射映射下的原像」都留在凸函数类里：在线性模型里换坐标、加正则项、乘正系数都不会破坏凸性。

!!! abstract "定理 2.1（非负加权和与仿射复合）"
    设 $f_1,f_2:\mathbb{R}^n\to\overline{\mathbb{R}}$ 与 $f:\mathbb{R}^m\to\overline{\mathbb{R}}$ 是凸函数，$\alpha\ge0$，$A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$，且 $\operatorname{dom} f_1\cap\operatorname{dom} f_2\ne\varnothing$、$\{\boldsymbol{x}\in\mathbb{R}^n\mid A\boldsymbol{x}+\boldsymbol{b}\in\operatorname{dom} f\}\ne\varnothing$。则 $\alpha f_1$、$f_1+f_2$ 与 $f(A\boldsymbol{x}+\boldsymbol{b})$ 都是凸函数。

??? note "证明"
    **要证**：$\alpha f_1$、$f_1+f_2$ 与 $f(A\boldsymbol{x}+\boldsymbol{b})$ 各自的定义域是凸集且满足凸性不等式。

    **已知**：[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定义 2.1（凸函数的定义域凸且满足凸性不等式）；$\alpha\ge0$；$\operatorname{dom} f_1\cap\operatorname{dom} f_2\ne\varnothing$。

    **第一步**（非负倍数与和：逐点相加不等式）：对 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{dom} f_1$ 与 $\theta\in[0,1]$，由 $f_1$ 凸得 $f_1(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\theta f_1(\boldsymbol{x})+(1-\theta)f_1(\boldsymbol{y})$；两边乘 $\alpha\ge0$ 即得 $\alpha f_1$ 的凸性不等式，而 $\operatorname{dom}(\alpha f_1)=\operatorname{dom} f_1$ 凸。对 $f_1+f_2$，其定义域为 $\operatorname{dom} f_1\cap\operatorname{dom} f_2$，是两个凸集的交，故凸；把 $f_1$、$f_2$ 的凸性不等式相加得

    $$(f_1+f_2)(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\theta(f_1+f_2)(\boldsymbol{x})+(1-\theta)(f_1+f_2)(\boldsymbol{y}),$$

    这正是 $f_1+f_2$ 的凸性不等式。

    **第二步**（仿射复合：把 $A\boldsymbol{x}+\boldsymbol{b}$ 代入 $f$ 的凸性）：记 $h(\boldsymbol{x})=f(A\boldsymbol{x}+\boldsymbol{b})$。若 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{dom} h$，则 $A\boldsymbol{x}+\boldsymbol{b},A\boldsymbol{y}+\boldsymbol{b}\in\operatorname{dom} f$，且由 $\operatorname{dom} f$ 凸，$A(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})+\boldsymbol{b}=\theta(A\boldsymbol{x}+\boldsymbol{b})+(1-\theta)(A\boldsymbol{y}+\boldsymbol{b})\in\operatorname{dom} f$，故 $\operatorname{dom} h$ 凸。再由 $f$ 凸，

    $$h(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})=f\big(\theta(A\boldsymbol{x}+\boldsymbol{b})+(1-\theta)(A\boldsymbol{y}+\boldsymbol{b})\big)\le\theta h(\boldsymbol{x})+(1-\theta)h(\boldsymbol{y}).$$

    **结论**：三种运算都保凸。$\square$

前两条就是定义 2.1 的逐点加总。

仿射复合的几何版本是 $\operatorname{epi} f(A\boldsymbol{x}+\boldsymbol{b})$ 为 $\operatorname{epi} f$ 在仿射映射 $(\boldsymbol{x},t)\mapsto(A\boldsymbol{x}+\boldsymbol{b},t)$ 下的原像，参见[保凸运算与分离超平面](convex-sets-operations.md) 的定理 1.1。

## 3. 逐点上确界

上确界是构造新凸函数最省力的一条：只要每一项关于 $\boldsymbol{x}$ 凸，包络就自动凸，不必知道上确界在哪一点取到。

!!! abstract "定理 3.1（逐点上确界保凸）"
    设 $\mathcal{A}$ 为非空集合，对每个 $y\in\mathcal{A}$，$f(\cdot,y)$ 是凸函数，且 $\operatorname{dom} g\ne\varnothing$，其中 $g(\boldsymbol{x})=\sup_{y\in\mathcal{A}}f(\boldsymbol{x},y)$。则 $g$ 是凸函数。

??? note "证明"
    **要证**：$g(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2)\le\theta g(\boldsymbol{x}_1)+(1-\theta)g(\boldsymbol{x}_2)$ 对一切 $\boldsymbol{x}_1,\boldsymbol{x}_2$ 与 $\theta\in[0,1]$ 成立。

    **已知**：对每个 $y\in\mathcal{A}$，$f(\cdot,y)$ 凸；$g(\boldsymbol{x})=\sup_{y\in\mathcal{A}}f(\boldsymbol{x},y)$，故 $f(\boldsymbol{x}_i,y)\le g(\boldsymbol{x}_i)$ 对一切 $y$ 成立。

    **第一步**（固定 $y$，把凸性与上确界拼起来）：对任意 $y\in\mathcal{A}$，$f(\cdot,y)$ 的凸性给 $f(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2,y)\le\theta f(\boldsymbol{x}_1,y)+(1-\theta)f(\boldsymbol{x}_2,y)$；又 $f(\boldsymbol{x}_i,y)\le g(\boldsymbol{x}_i)$ 且权重非负，故 $\theta f(\boldsymbol{x}_1,y)+(1-\theta)f(\boldsymbol{x}_2,y)\le\theta g(\boldsymbol{x}_1)+(1-\theta)g(\boldsymbol{x}_2)$。两式相接得 $f(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2,y)\le R$，其中 $R=\theta g(\boldsymbol{x}_1)+(1-\theta)g(\boldsymbol{x}_2)$。

    **第二步**（对 $y$ 取上确界，用 $R$ 与 $y$ 无关）：$R$ 不含 $y$，故它是左端关于 $y$ 的上确界的一个上界，即 $g(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2)=\sup_{y\in\mathcal{A}}f(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2,y)\le R$。当 $\boldsymbol{x}_1,\boldsymbol{x}_2\in\operatorname{dom} g$ 时右端有限，故 $\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\in\operatorname{dom} g$，定义域凸。

    **结论**：$g$ 满足定义 2.1 的不等式，故 $g$ 凸。$\square$

由此得一批结论（$\boldsymbol{a}_i\in\mathbb{R}^n$、$b_i\in\mathbb{R}$，$C\subseteq\mathbb{R}^n$ 为非空集合，$X$ 为对称矩阵）：

- 分段线性函数 $\max_i(\boldsymbol{a}_i^{\top}\boldsymbol{x}+b_i)$ 凸；
- 前 $r$ 大分量之和 $\sum_{k=1}^r x_{[k]}$ 凸：对 $\boldsymbol{x}\in\mathbb{R}^n$，若 $x_{[1]}\ge\cdots\ge x_{[n]}$ 为分量降序排列，则 $\sum_{k=1}^r x_{[k]}=\max\{\sum_{k=1}^r x_{i_k}\}$（取遍 $r$ 个不同指标），是线性函数的逐点上确界；
- 支撑函数 $S_C(\boldsymbol{x})=\sup_{\boldsymbol{y}\in C}\boldsymbol{y}^{\top}\boldsymbol{x}$ 凸；
- 点到集合的最远距离 $\sup_{\boldsymbol{y}\in C}\|\boldsymbol{x}-\boldsymbol{y}\|_2$ 凸；
- 最大特征值 $\lambda_{\max}(X)=\sup_{\|\boldsymbol{y}\|_2=1}\boldsymbol{y}^{\top}X\boldsymbol{y}$ 关于 $X$ 凸。

## 4. 部分最小化

把一部分变量「最小化掉」仍然保凸，这一条把无约束优化、Schur 补与对偶函数串在一起：对偶函数就是对 $(\boldsymbol{x},\lambda)$ 联合凸的函数在 $\boldsymbol{x}$ 上取下确界。

!!! abstract "定理 4.1（部分最小化保凸）"
    设 $f(\boldsymbol{x},\boldsymbol{y})$ 关于 $(\boldsymbol{x},\boldsymbol{y})$ 联合凸，$\mathcal{C}\subseteq\mathbb{R}^m$ 为凸集，且 $g(\boldsymbol{x})=\inf_{\boldsymbol{y}\in\mathcal{C}}f(\boldsymbol{x},\boldsymbol{y})$ 是恰当的。则 $g$ 是凸函数。

??? note "证明"
    **要证**：$g(\boldsymbol{x})=\inf_{\boldsymbol{y}\in\mathcal{C}}f(\boldsymbol{x},\boldsymbol{y})$ 满足定义 2.1 的凸性不等式且 $\operatorname{dom} g$ 凸。

    **已知**：$f(\boldsymbol{x},\boldsymbol{y})$ 关于 $(\boldsymbol{x},\boldsymbol{y})$ 联合凸；$\mathcal{C}$ 是凸集；$g$ 恰当，故 $\operatorname{dom} g\ne\varnothing$ 且 $g(\boldsymbol{x})\le f(\boldsymbol{x},\boldsymbol{y})$ 对一切 $\boldsymbol{y}\in\mathcal{C}$ 成立。

    **第一步**（取 $\varepsilon$-最优的 $\boldsymbol{y}_1,\boldsymbol{y}_2$）：取 $\boldsymbol{x}_1,\boldsymbol{x}_2\in\operatorname{dom} g$ 与 $\theta\in[0,1]$。任给 $\varepsilon>0$，可取 $\boldsymbol{y}_1,\boldsymbol{y}_2\in\mathcal{C}$ 使 $f(\boldsymbol{x}_i,\boldsymbol{y}_i)\le g(\boldsymbol{x}_i)+\varepsilon$。

    **第二步**（凸组合仍是可行点，故可直接用 $f$ 估计 $g$）：由 $\mathcal{C}$ 凸得 $\boldsymbol{y}_\theta=\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\in\mathcal{C}$，它是 $\boldsymbol{x}_\theta=\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2$ 处的一个可行选择，故 $g(\boldsymbol{x}_\theta)\le f(\boldsymbol{x}_\theta,\boldsymbol{y}_\theta)$。

    **第三步**（用联合凸性，再令 $\varepsilon\to0^+$）：$f(\boldsymbol{x}_\theta,\boldsymbol{y}_\theta)\le\theta f(\boldsymbol{x}_1,\boldsymbol{y}_1)+(1-\theta)f(\boldsymbol{x}_2,\boldsymbol{y}_2)\le\theta g(\boldsymbol{x}_1)+(1-\theta)g(\boldsymbol{x}_2)+\varepsilon$。上式对一切 $\varepsilon>0$ 成立，令 $\varepsilon\to0^+$ 得 $g(\boldsymbol{x}_\theta)\le\theta g(\boldsymbol{x}_1)+(1-\theta)g(\boldsymbol{x}_2)$；右端有限也说明 $\boldsymbol{x}_\theta\in\operatorname{dom} g$，故 $\operatorname{dom} g$ 凸。

    **结论**：$g$ 满足定义 2.1 的不等式，故凸。$\square$

重要例子是 Schur 补：设 $A\in\mathbb{R}^{n\times n}$、$B\in\mathbb{R}^{n\times m}$、$C\in\mathbb{R}^{m\times m}$ 且 $A,C$ 对称，若二次型 $f(\boldsymbol{x},\boldsymbol{y})=\boldsymbol{x}^{\top}A\boldsymbol{x}+2\boldsymbol{x}^{\top}B\boldsymbol{y}+\boldsymbol{y}^{\top}C\boldsymbol{y}$ 的系数矩阵 $\begin{pmatrix}A&B\\B^{\top}&C\end{pmatrix}\succeq0$ 且 $C\succ0$，则 $f$ 联合凸，对 $\boldsymbol{y}$ 求最小值得 $g(\boldsymbol{x})=\boldsymbol{x}^{\top}(A-BC^{-1}B^{\top})\boldsymbol{x}$，由定理 4.1 知 $g$ 凸，从而 Schur 补 $A-BC^{-1}B^{\top}\succeq0$。

另一例：点到凸集的距离 $\operatorname{dist}(\boldsymbol{x},S)=\inf_{\boldsymbol{y}\in S}\|\boldsymbol{x}-\boldsymbol{y}\|_2$ 是凸函数。

!!! note "注（恰当性条件）"
    定理 4.1 中若去掉 $g$ 恰当的条件，$g$ 可能恒为 $+\infty$，此时它在定义 2.1 下不是凸函数；恰当性保证 $\operatorname{dom} g\ne\varnothing$，证明中的 $\varepsilon$-最优选择才有意义。

## 5. 与标量函数的复合

凸函数经过单调凸函数作用后仍凸，这条规则把 $e^{g}$、$1/g$ 与对数障碍函数都纳入保凸工具箱；单调性的方向决定了 $g$ 取凸还是凹。

!!! abstract "定理 5.1（与标量函数的复合）"
    设 $g:\mathbb{R}^n\to\mathbb{R}$，$h$ 是定义在区间 $\operatorname{dom} h\subseteq\mathbb{R}$ 上的凸函数，$\tilde h$ 为其在 $\mathbb{R}$ 上取 $+\infty$ 的延拓，并记 $f(\boldsymbol{x})=\tilde h(g(\boldsymbol{x}))$。若 $g$ 凸且 $\tilde h$ 凸、单调不减，或 $g$ 凹且 $\tilde h$ 凸、单调不增，并且 $\operatorname{dom} f\ne\varnothing$，则 $f$ 是凸函数。

??? note "证明"
    **要证**：两种情形下 $\operatorname{dom} f$ 凸且 $f$ 满足定义 2.1 的凸性不等式。

    **已知**：$g$ 的凸性或凹性（定义 2.1）；$\tilde h$ 凸（定义 2.1）且单调；$f(\boldsymbol{x})=\tilde h(g(\boldsymbol{x}))$，$\operatorname{dom} f\ne\varnothing$。

    **第一步**（把 $g$ 的凸性或凹性与 $\tilde h$ 的单调性接起来）：取 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{dom} f$ 与 $\theta\in[0,1]$。若 $g$ 凸，则 $g(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\le\theta g(\boldsymbol{x})+(1-\theta)g(\boldsymbol{y})$；由于 $\tilde h$ 单调不减，$f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})=\tilde h(g(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}))\le\tilde h(\theta g(\boldsymbol{x})+(1-\theta)g(\boldsymbol{y}))$。

    若 $g$ 凹、$\tilde h$ 单调不增，则 $g(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})\ge\theta g(\boldsymbol{x})+(1-\theta)g(\boldsymbol{y})$，再由 $\tilde h$ 单调不增也得同一个不等式。

    **第二步**（用 $\tilde h$ 的凸性，并确认定义域凸）：由 $\boldsymbol{x},\boldsymbol{y}\in\operatorname{dom} f$ 得 $g(\boldsymbol{x}),g(\boldsymbol{y})\in\operatorname{dom} h$；又 $\tilde h$ 凸，故

    $$\tilde h(\theta g(\boldsymbol{x})+(1-\theta)g(\boldsymbol{y}))\le\theta\tilde h(g(\boldsymbol{x}))+(1-\theta)\tilde h(g(\boldsymbol{y}))=\theta f(\boldsymbol{x})+(1-\theta)f(\boldsymbol{y}).$$

    右端有限，结合第一步说明 $f(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y})$ 有限，即 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in\operatorname{dom} f$，故 $\operatorname{dom} f$ 凸。

    **结论**：$f$ 是凸函数。$\square$

由此得两条常用推论：$g$ 凸时 $e^{g}$ 凸（$\tilde h=e^{t}$ 凸且单调不减）；$g$ 正值凹时 $1/g$ 凸（$\tilde h=1/t$ 凸且单调不增）。

线性不等式的对数障碍函数 $f(\boldsymbol{x})=-\sum_{i=1}^{m}\log(b_i-\boldsymbol{a}_i^{\top}\boldsymbol{x})$ 属于后者：在 $\{\boldsymbol{x}\mid\boldsymbol{a}_i^{\top}\boldsymbol{x}<b_i\}$ 上每个 $b_i-\boldsymbol{a}_i^{\top}\boldsymbol{x}$ 是正值的仿射函数。

## 6. 透视

透视把 $n$ 维凸函数升成 $n+1$ 维的齐次凸函数：它允许先按变量 $t$ 缩放，再除以同一个 $t$，这正是相对熵与对数障碍的几何来源。

!!! abstract "定义 6.1（透视函数）"
    设 $f:\mathbb{R}^n\to\overline{\mathbb{R}}$。它的**透视函数**（perspective function）为

    $$g(\boldsymbol{x},t)=t f(\boldsymbol{x}/t),\qquad \operatorname{dom} g=\{(\boldsymbol{x},t)\mid t>0,\ \boldsymbol{x}/t\in\operatorname{dom} f\}.$$

!!! abstract "定理 6.1（透视保凸）"
    若 $f$ 是凸函数，则其透视 $g$ 是凸函数。

??? note "证明"
    **要证**：$g(\boldsymbol{x},t)=t f(\boldsymbol{x}/t)$ 满足凸性不等式且 $\operatorname{dom} g$ 凸。

    **已知**：$f$ 凸（定义 2.1）；$\operatorname{dom} g=\{(\boldsymbol{x},t)\mid t>0,\ \boldsymbol{x}/t\in\operatorname{dom} f\}$。

    **第一步**（把凸组合除以 $t$，凑成 $\boldsymbol{x}_1/t_1$ 与 $\boldsymbol{x}_2/t_2$ 的凸组合）：取 $(\boldsymbol{x}_1,t_1),(\boldsymbol{x}_2,t_2)\in\operatorname{dom} g$、$\theta\in[0,1]$，记 $t=\theta t_1+(1-\theta)t_2>0$，$\alpha=\theta t_1/t\in[0,1]$。则

    $$\frac{\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2}{t}=\alpha\frac{\boldsymbol{x}_1}{t_1}+(1-\alpha)\frac{\boldsymbol{x}_2}{t_2}.$$

    **第二步**（用 $f$ 的凸性，乘以 $t>0$）：由上式与 $f$ 凸，

    $$f\Big(\frac{\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2}{t}\Big)\le\alpha f\Big(\frac{\boldsymbol{x}_1}{t_1}\Big)+(1-\alpha)f\Big(\frac{\boldsymbol{x}_2}{t_2}\Big),$$

    两边乘 $t>0$ 得 $g(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2,t)\le\theta t_1f(\boldsymbol{x}_1/t_1)+(1-\theta)t_2f(\boldsymbol{x}_2/t_2)=\theta g(\boldsymbol{x}_1,t_1)+(1-\theta)g(\boldsymbol{x}_2,t_2)$；右端有限也说明 $\theta(\boldsymbol{x}_1,t_1)+(1-\theta)(\boldsymbol{x}_2,t_2)\in\operatorname{dom} g$，故定义域凸。

    **结论**：$g$ 是凸函数。$\square$

取 $f(x)=-\log x$（$x>0$）得 $g(x,t)=t\log t-t\log x$，它是相对熵的齐次部分；对数障碍 $-\log(b-\boldsymbol{a}^{\top}\boldsymbol{x})$ 的透视也是凸的。

透视是把非齐次凸函数齐次化的标准工具，凸优化建模中许多齐次约束的凸形式都由此得到。

## 例题

!!! example "例 1（对数障碍函数：复合与求和）"
    设 $\boldsymbol{a}_i\in\mathbb{R}^n$、$b_i\in\mathbb{R}$，$f(\boldsymbol{x})=-\sum_{i=1}^{m}\log(b_i-\boldsymbol{a}_i^{\top}\boldsymbol{x})$，定义域取 $\{\boldsymbol{x}\mid \boldsymbol{a}_i^{\top}\boldsymbol{x}<b_i,\ i=1,\dots,m\}$。用保凸运算证明 $f$ 在定义域上凸；再取 $m=1$、$\boldsymbol{a}_1=(1,0)^{\top}$、$b_1=1$，写出 $f$ 在 $\boldsymbol{x}=(0,0)^{\top}$ 处的海瑟矩阵。

??? note "解答"
    把 $f$ 拆成 $m$ 项之和，第 $i$ 项是 $h\big(g_i(\boldsymbol{x})\big)$，其中 $h(t)=-\log t$、$g_i(\boldsymbol{x})=b_i-\boldsymbol{a}_i^{\top}\boldsymbol{x}$。仿射函数 $g_i$ 既凸又凹，且在定义域上 $g_i(\boldsymbol{x})>0$。

    $h(t)=-\log t$ 在 $(0,+\infty)$ 上凸且单调递减，其延拓 $\tilde h$ 在 $(0,+\infty)$ 之外取 $+\infty$，仍凸且单调不增。于是 $g_i$ 凹、$\tilde h$ 凸且单调不增，正合定理 5.1 的第二种情形，故每项 $-\log g_i$ 凸；再由定理 2.1 的非负加权和（权重全为 $1$）得 $f$ 凸。

    取 $m=1$ 时 $f(\boldsymbol{x})=-\log(1-x_1)$。直接求导得 $\partial^2f/\partial x_1^2=1/(1-x_1)^2$，其余二阶偏导为零，故 $\nabla^2f(0,0)=\operatorname{diag}(1,0)\succeq0$，与二阶条件给出的判断一致。

!!! example "例 2（Schur 补：部分最小化）"
    设 $A\in\mathbb{R}^{n\times n}$、$B\in\mathbb{R}^{n\times m}$、$C\in\mathbb{R}^{m\times m}$ 且 $A,C$ 对称，二次型 $f(\boldsymbol{x},\boldsymbol{y})=\boldsymbol{x}^{\top}A\boldsymbol{x}+2\boldsymbol{x}^{\top}B\boldsymbol{y}+\boldsymbol{y}^{\top}C\boldsymbol{y}$ 的系数矩阵 $\begin{pmatrix}A&B\\B^{\top}&C\end{pmatrix}\succeq0$ 且 $C\succ0$。求 $g(\boldsymbol{x})=\inf_{\boldsymbol{y}}f(\boldsymbol{x},\boldsymbol{y})$ 的显式表达式，说明 $g$ 凸，并由此读出 Schur 补的半正定性。

??? note "解答"
    第一步（$f$ 联合凸）：$f$ 的海瑟矩阵为 $2\begin{pmatrix}A&B\\B^{\top}&C\end{pmatrix}\succeq0$，由[凸函数的定义与一二阶判据](convex-functions-basics.md) 的定理 6.1 知 $f$ 关于 $(\boldsymbol{x},\boldsymbol{y})$ 联合凸。

    第二步（对 $\boldsymbol{y}$ 求最小）：固定 $\boldsymbol{x}$，令 $\partial f/\partial\boldsymbol{y}=2B^{\top}\boldsymbol{x}+2C\boldsymbol{y}=\boldsymbol{0}$ 得 $\boldsymbol{y}^\star=-C^{-1}B^{\top}\boldsymbol{x}$。$C\succ0$ 保证这是最小值点，代入得 $g(\boldsymbol{x})=\boldsymbol{x}^{\top}(A-BC^{-1}B^{\top})\boldsymbol{x}$。

    第三步（用部分最小化）：$\mathbb{R}^m$ 是凸集，由定理 4.1 得 $g$ 凸；而 $g$ 是二次型，其海瑟矩阵为 $2(A-BC^{-1}B^{\top})$，由二阶条件得 $A-BC^{-1}B^{\top}\succeq0$。这正是 Schur 补的半正定性。$\square$

## 习题

1. 用定理 3.1 证明最大特征值 $\lambda_{\max}(X)=\sup_{\|\boldsymbol{y}\|_2=1}\boldsymbol{y}^{\top}X\boldsymbol{y}$ 关于对称矩阵 $X$ 是凸函数。
2. 设 $S$ 是凸集，用定理 4.1 证明点到集合的距离 $\operatorname{dist}(\boldsymbol{x},S)=\inf_{\boldsymbol{y}\in S}\|\boldsymbol{x}-\boldsymbol{y}\|_2$ 是凸函数。

??? note "习题答案"
    **1.** 对每个固定的 $\boldsymbol{y}$，$X\mapsto\boldsymbol{y}^{\top}X\boldsymbol{y}=\operatorname{tr}(X\boldsymbol{y}\boldsymbol{y}^{\top})$ 是 $X$ 的线性函数，故凸；$\lambda_{\max}$ 是这族凸函数的逐点上确界，由定理 3.1 得凸。

    **2.** $f(\boldsymbol{x},\boldsymbol{y})=\|\boldsymbol{x}-\boldsymbol{y}\|_2$ 是仿射映射 $(\boldsymbol{x},\boldsymbol{y})\mapsto\boldsymbol{x}-\boldsymbol{y}$ 与范数的复合，故关于 $(\boldsymbol{x},\boldsymbol{y})$ 联合凸（定理 2.1 的仿射复合）；$S$ 凸，于是由定理 4.1 得 $g(\boldsymbol{x})=\inf_{\boldsymbol{y}\in S}f(\boldsymbol{x},\boldsymbol{y})$ 凸。

## 相关页面

- 前置与同组：[凸函数的定义与一二阶判据](convex-functions-basics.md)、[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)
- 上级与索引：[凸函数](convex-functions.md)、[最优化](index.md)
- 后续与相关：[对偶理论](duality.md)、[梯度类方法与加速](gradient-accelerated.md)、[保凸运算与分离超平面](convex-sets-operations.md)
