# Jensen 不等式与保凸运算

按定义验证凸性往往繁琐，更常用的办法是把目标函数写成几个简单凸函数经保凸运算的组合。本页先给出凸函数最重要的不等式形式——Jensen 不等式，再系统列出保凸运算：非负加权和与仿射复合、逐点上确界、部分最小化、与标量函数的复合，以及透视。分段线性函数、支撑函数、Schur 补与对数障碍函数之所以是凸的，原因全在这一页。

!!! tip "前置与后续"
    前置：凸函数的定义、上方图判据与二阶条件见[凸函数的定义与一二阶判据](convex-functions-basics.md)，本页反复引用其中的定义 2.1（凸性不等式）与定理 6.1（二阶条件）；凸集的交、仿射映射下的原像见[保凸运算与分离超平面](convex-sets-operations.md)。
    后续：兄弟页[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)用本页的逐点上确界证明共轭函数恒为闭凸；[对偶理论](duality.md)把部分最小化写成 Lagrange 对偶函数，[梯度类方法与加速](gradient-accelerated.md)用它解释邻近算子。

## 1. Jensen 不等式

凸函数最重要的不等式形式是「函数的期望不小于期望的函数」，它是熵与相对熵非负、EM 算法与变分推断的出发点。

!!! abstract "定理 1.1（Jensen 不等式）"
    设 $f$ 是凸函数且在 $\operatorname{dom} f$ 上连续（$f$ 在 $\mathbb{R}^n$ 上取有限值时自动成立），$z$ 是取值于 $\operatorname{dom} f$ 的随机变量，$\mathbb{E}\lVert z\rVert$ 与 $\mathbb{E}f(z)$ 都存在。则

    $$f(\mathbb{E}z)\le\mathbb{E}f(z).$$

??? note "证明"
    **要证**：$f(\mathbb{E}z)\le\mathbb{E}f(z)$。

    **已知**：[凸函数的定义与一二阶判据](convex-functions-basics.md)的定义 2.1 给出的凸性不等式；$f$ 凸且在 $\operatorname{dom} f$ 上连续；$\mathbb{E}\lVert z\rVert<+\infty$，$\mathbb{E}f(z)$ 有限。

    **第一步**（离散情形，对取值个数 $n$ 归纳）：设 $z$ 以概率 $\theta_i\ge0$ 取 $x_i$，$\sum_{i=1}^n\theta_i=1$。$n=2$ 就是定义 2.1，设 $n-1$ 时成立。若 $\theta_1=1$ 结论平凡，故设 $\theta_1<1$，令 $\tilde\theta_i=\theta_i/(1-\theta_1)$，则 $\tilde\theta_i\ge0$ 且 $\sum_{i\ge2}\tilde\theta_i=1$。

    **第二步**（把第 1 项与其余点的加权平均分开）：把两点 $x_1$ 与 $\sum_{i\ge2}\tilde\theta_ix_i$ 按权重 $\theta_1$、$1-\theta_1$ 代入定义 2.1，得

    $$f\Big(\sum_{i=1}^n\theta_ix_i\Big)\le\theta_1f(x_1)+(1-\theta_1)f\Big(\sum_{i\ge2}\tilde\theta_ix_i\Big).$$

    **第三步**（对剩下的 $n-1$ 个点用归纳假设）：右端第二项满足 $f\big(\sum_{i\ge2}\tilde\theta_ix_i\big)\le\sum_{i\ge2}\tilde\theta_if(x_i)$，两边乘 $1-\theta_1>0$ 并与 $\theta_1f(x_1)$ 相加，得 $f\big(\sum_i\theta_ix_i\big)\le\sum_i\theta_if(x_i)$，归纳完成。

    **第四步**（一般情形：离散近似后取极限）：取 $z_n$ 为 $z$ 的截断—量化版本，它只取有限个值且 $z_n\to z$；$\mathbb{E}\lVert z\rVert<+\infty$ 保证截断误差可控，故 $\mathbb{E}z_n\to\mathbb{E}z$。对每个 $n$ 用离散结论得 $f(\mathbb{E}z_n)\le\mathbb{E}f(z_n)$；由 $f$ 连续得 $f(\mathbb{E}z_n)\to f(\mathbb{E}z)$，由 $f(z_n)\to f(z)$ 与截断上的控制收敛得 $\mathbb{E}f(z_n)\to\mathbb{E}f(z)$。令 $n\to\infty$ 即得 $f(\mathbb{E}z)\le\mathbb{E}f(z)$。

    **结论**：$f(\mathbb{E}z)\le\mathbb{E}f(z)$；反之在两点分布上它就是定义 2.1 的不等式，故两者等价。$\square$

对凹函数不等号反向。条件期望形式 $\mathbb{E}[f(z)\mid\mathcal{G}]\ge f(\mathbb{E}[z\mid\mathcal{G}])$ 是[鞅过程](../math/probability/martingale.md)中构造下鞅的标准手段。

## 2. 非负加权和与仿射复合

两条最简单的保凸运算——非负加权和与仿射复合——把「凸函数之和」与「凸函数在仿射映射下的原像」都留在凸函数类里：在线性模型里换坐标、加正则项、乘正系数都不会破坏凸性。

!!! abstract "定理 2.1（非负加权和与仿射复合）"
    设 $f,f_1,f_2$ 是凸函数，$\alpha\ge0$，$A\in\mathbb{R}^{m\times n}$、$b\in\mathbb{R}^m$ 且 $\operatorname{dom} f_1\cap\operatorname{dom} f_2\ne\varnothing$。则 $\alpha f$、$f_1+f_2$ 与 $f(Ax+b)$ 都是凸函数。

前两条由定义 2.1 直接验证。第三条是因为 $\operatorname{epi} f(Ax+b)$ 恰为凸集 $\operatorname{epi} f$ 在仿射映射 $(x,t)\mapsto(Ax+b,t)$ 下的原像，而凸集在仿射映射下的原像仍凸。

## 3. 逐点上确界

上确界是构造新凸函数最省力的一条：只要每一项关于 $x$ 凸，包络就自动凸，不必知道上确界在哪一点取到。

!!! abstract "定理 3.1（逐点上确界保凸）"
    设对每个 $y\in\mathcal{A}$，$f(\cdot,y)$ 是凸函数，则 $g(x)=\sup_{y\in\mathcal{A}}f(x,y)$ 是凸函数。

??? note "证明"
    **要证**：$g(\theta x_1+(1-\theta)x_2)\le\theta g(x_1)+(1-\theta)g(x_2)$ 对一切 $x_1,x_2$ 与 $\theta\in[0,1]$ 成立。

    **已知**：对每个 $y\in\mathcal{A}$，$f(\cdot,y)$ 凸；$g(x)=\sup_{y\in\mathcal{A}}f(x,y)$，故 $f(x_i,y)\le g(x_i)$ 对一切 $y$ 成立。

    **第一步**（固定 $y$，把凸性与上确界拼起来）：对任意 $y\in\mathcal{A}$，$f(\cdot,y)$ 的凸性给 $f(\theta x_1+(1-\theta)x_2,y)\le\theta f(x_1,y)+(1-\theta)f(x_2,y)$；又 $f(x_i,y)\le g(x_i)$ 且权重非负，故 $\theta f(x_1,y)+(1-\theta)f(x_2,y)\le\theta g(x_1)+(1-\theta)g(x_2)$。两式相接得 $f(\theta x_1+(1-\theta)x_2,y)\le R$，其中 $R=\theta g(x_1)+(1-\theta)g(x_2)$。

    **第二步**（对 $y$ 取上确界，用 $R$ 与 $y$ 无关）：$R$ 不含 $y$，故它是左端关于 $y$ 的上确界的一个上界，即 $g(\theta x_1+(1-\theta)x_2)=\sup_{y\in\mathcal{A}}f(\theta x_1+(1-\theta)x_2,y)\le R$。

    **结论**：$g$ 满足定义 2.1 的不等式，故 $g$ 凸。$\square$

由此得一批结论：分段线性函数 $\max_i(a_i^Tx+b_i)$ 凸；前 $r$ 大分量之和 $x_{[1]}+\cdots+x_{[r]}=\max\{\sum_{k=1}^rx_{i_k}\}$ 凸；支撑函数 $S_C(x)=\sup_{y\in C}y^Tx$ 凸；点到集合的最远距离 $\sup_{y\in C}\lVert x-y\rVert$ 凸；最大特征值 $\lambda_{\max}(X)=\sup_{\lVert y\rVert_2=1}y^TXy$ 关于 $X$ 凸。

## 4. 部分最小化

把一部分变量「最小化掉」仍然保凸，这一条把无约束优化、Schur 补与对偶函数串在一起：对偶函数就是对 $(x,\lambda)$ 联合凸的函数在 $x$ 上取下确界。

!!! abstract "定理 4.1（部分最小化保凸）"
    设 $f(x,y)$ 关于 $(x,y)$ 联合凸，$C$ 为凸集，则 $g(x)=\inf_{y\in C}f(x,y)$ 是凸函数。

??? note "证明"
    **要证**：$g(x)=\inf_{y\in C}f(x,y)$ 仍满足凸性不等式。

    **已知**：$f(x,y)$ 关于 $(x,y)$ 联合凸；$C$ 是凸集；$\inf$ 的含义：$g(x)\le f(x,y)$ 对一切 $y\in C$ 成立。

    **第一步**（取 $\varepsilon$-最优的 $y_1,y_2$）：取 $x_1,x_2$ 与 $\theta\in[0,1]$。若某个 $g(x_i)=-\infty$，右端为 $-\infty$，结论自动成立，故设 $g(x_i)$ 有限。任给 $\varepsilon>0$，可取 $y_1,y_2\in C$ 使 $f(x_i,y_i)\le g(x_i)+\varepsilon$。

    **第二步**（凸组合仍是可行点，故可直接用 $f$ 估计 $g$）：由 $C$ 凸得 $y_\theta=\theta y_1+(1-\theta)y_2\in C$，它是 $x_\theta=\theta x_1+(1-\theta)x_2$ 处的一个可行选择，故 $g(x_\theta)\le f(x_\theta,y_\theta)$。

    **第三步**（用联合凸性，再令 $\varepsilon\to0^+$）：$f(x_\theta,y_\theta)\le\theta f(x_1,y_1)+(1-\theta)f(x_2,y_2)\le\theta g(x_1)+(1-\theta)g(x_2)+\varepsilon$。上式对一切 $\varepsilon>0$ 成立，令 $\varepsilon\to0^+$ 得 $g(x_\theta)\le\theta g(x_1)+(1-\theta)g(x_2)$。

    **结论**：$g$ 满足定义 2.1 的不等式，故凸。$\square$

重要例子是 Schur 补：若二次型 $f(x,y)=x^TAx+2x^TBy+y^TCy$ 的系数矩阵 $\begin{pmatrix}A&B\\B^T&C\end{pmatrix}\succeq0$ 且 $C\succ0$，则 $f$ 凸，对 $y$ 求最小值得 $g(x)=x^T(A-BC^{-1}B^T)x$，由定理 4.1 知 $g$ 凸，从而 Schur 补 $A-BC^{-1}B^T\succeq0$。另一例：点到凸集的距离 $\operatorname{dist}(x,S)=\inf_{y\in S}\lVert x-y\rVert$ 是凸函数。

## 5. 与标量函数的复合和透视

!!! abstract "定理 5.1（与标量函数的复合）"
    设 $f(x)=h(g(x))$，其中 $g:\mathbb{R}^n\to\mathbb{R}$、$h:\mathbb{R}\to\mathbb{R}$。若 $g$ 凸、$h$ 凸且其延拓 $\tilde h$ 单调不减，或 $g$ 凹、$h$ 凸且 $\tilde h$ 单调不增，则 $f$ 是凸函数。这里 $\tilde h$ 指 $h$ 在 $\operatorname{dom} f$ 之外取 $+\infty$ 的延拓；单调性必须加在 $\tilde h$ 上，只对 $h$ 要求会得到反例。

??? note "推导"
    **目标**：在一元且 $g,h$ 二阶可微时写出 $f^{\prime\prime}$ 的表达式，并逐项判定符号。

    **已知**：$g$ 凸给 $g^{\prime\prime}\ge0$，$g$ 凹给 $g^{\prime\prime}\le0$；$\tilde h$ 与 $h$ 在内部导数相同，故 $\tilde h$ 凸给 $h^{\prime\prime}(g(x))\ge0$；$\tilde h$ 单调不减给 $h^{\prime}(g(x))\ge0$，单调不增给 $h^{\prime}(g(x))\le0$（单调性必须加在 $\tilde h$ 上，见定理 5.1 的说明）。

    **第一步**（算 $f^{\prime\prime}$，看清两项各自的符号来源）：由链式法则

    $$f^{\prime\prime}(x)=h^{\prime\prime}(g(x))g^{\prime}(x)^2+h^{\prime}(g(x))g^{\prime\prime}(x).$$

    第一项的符号由 $h^{\prime\prime}$ 决定，第二项是 $h^{\prime}(g(x))$ 的符号与 $g^{\prime\prime}$ 的符号之积。

    **第二步**（$g$ 凸、$\tilde h$ 凸不减）：此处 $g^{\prime\prime}\ge0$、$h^{\prime\prime}\ge0$、$h^{\prime}(g(x))\ge0$，故 $h^{\prime\prime}(g(x))g^{\prime}(x)^2\ge0$ 与 $h^{\prime}(g(x))g^{\prime\prime}(x)\ge0$ 同时成立。

    **第三步**（$g$ 凹、$\tilde h$ 凸不增）：此处 $g^{\prime\prime}\le0$、$h^{\prime\prime}\ge0$、$h^{\prime}(g(x))\le0$，第一项仍 $\ge0$，第二项是两个非正数之积，也 $\ge0$。

    **结论**：两种情形都有 $f^{\prime\prime}(x)\ge0$，由[凸函数的定义与一二阶判据](convex-functions-basics.md)的定理 6.1（二阶条件）知 $f$ 凸。$\square$

由此得两条常用推论：$g$ 凸时 $e^{g}$ 凸；$g$ 正值凹时 $1/g$ 凸。线性不等式的对数障碍函数 $f(x)=-\sum_{i=1}^{m}\log(b_i-a_i^Tx)$ 就是后者：在 $\{x\mid a_i^Tx<b_i\}$ 上每个 $b_i-a_i^Tx$ 是正值的仿射函数。透视函数 $g(x,t)=tf(x/t)$（$t>0$）同样保凸，$f(x)=-\log x$ 给出相对熵 $t\log t-t\log x$。

## 例题

!!! example "例 1（对数障碍函数：复合与求和）"
    设 $f(x)=-\sum_{i=1}^{m}\log(b_i-a_i^Tx)$，定义域取 $\{x\mid a_i^Tx<b_i,\ i=1,\dots,m\}$。用保凸运算证明 $f$ 在定义域上凸；再取 $m=1$、$a_1=(1,0)$、$b_1=1$，写出 $f$ 在 $x=(0,0)$ 处的海瑟矩阵。

??? note "解答"
    把 $f$ 拆成 $m$ 项之和，第 $i$ 项是 $h\big(g_i(x)\big)$，其中 $h(t)=-\log t$、$g_i(x)=b_i-a_i^Tx$。仿射函数 $g_i$ 既凸又凹，且在定义域上 $g_i(x)>0$。

    $h(t)=-\log t$ 在 $(0,+\infty)$ 上凸且单调递减，其延拓 $\tilde h$ 在 $(0,+\infty)$ 之外取 $+\infty$，仍凸且单调不增。于是 $g_i$ 凹、$\tilde h$ 凸且单调不增，正合定理 5.1 的第二种情形，故每项 $-\log g_i$ 凸；再由定理 2.1 的非负加权和（权重全为 $1$）得 $f$ 凸。

    取 $m=1$ 时 $f(x)=-\log(1-x_1)$。直接求导得 $\partial^2f/\partial x_1^2=1/(1-x_1)^2$，其余二阶偏导为零，故 $\nabla^2f(0,0)=\operatorname{diag}(1,0)\succeq0$，与二阶条件给出的判断一致。

!!! example "例 2（Schur 补：部分最小化）"
    设二次型 $f(x,y)=x^TAx+2x^TBy+y^TCy$ 的系数矩阵 $\begin{pmatrix}A&B\\B^T&C\end{pmatrix}\succeq0$ 且 $C\succ0$。求 $g(x)=\inf_y f(x,y)$ 的显式表达式，说明 $g$ 凸，并由此读出 Schur 补的半正定性。

??? note "解答"
    第一步（$f$ 联合凸）：$f$ 的海瑟矩阵就是系数矩阵，它半正定，由[凸函数的定义与一二阶判据](convex-functions-basics.md)的定理 6.1 知 $f$ 关于 $(x,y)$ 联合凸。

    第二步（对 $y$ 求最小）：固定 $x$，令 $\partial f/\partial y=2B^Tx+2Cy=0$ 得 $y^\star=-C^{-1}B^Tx$。$C\succ0$ 保证这是最小值点，代入得 $g(x)=x^TAx-2x^TBC^{-1}B^Tx+x^TBC^{-1}CC^{-1}B^Tx=x^T(A-BC^{-1}B^T)x$。

    第三步（用部分最小化）：$C=\mathbb{R}^m$ 是凸集，由定理 4.1 得 $g$ 凸；而 $g$ 是二次型，其海瑟矩阵为 $2(A-BC^{-1}B^T)$，由二阶条件得 $A-BC^{-1}B^T\succeq0$。这正是 Schur 补的半正定性。$\square$

## 习题

1. 设 $g$ 是正值凹函数，用定理 5.1 证明 $1/g$ 是凸函数，并说明 $g(x)=1-x^2$ 在 $(-1,1)$ 上满足全部条件。
2. 用定理 3.1 证明最大特征值 $\lambda_{\max}(X)=\sup_{\lVert y\rVert_2=1}y^TXy$ 关于 $X$ 是凸函数。
3. 设 $S$ 是凸集，用定理 4.1 证明点到集合的距离 $\operatorname{dist}(x,S)=\inf_{y\in S}\lVert x-y\rVert$ 是凸函数。

??? note "习题答案"
    **1.** $-\log$ 凸且单调递减、$g$ 凹，由定理 5.1 的第二种情形知 $\log(1/g)=-\log g$ 凸，即 $1/g$ 凸。$g(x)=1-x^2$ 在 $(-1,1)$ 上为正且 $g^{\prime\prime}=-2<0$，满足条件。

    **2.** 对每个固定的 $y$，$X\mapsto y^TXy=\operatorname{tr}(Xyy^T)$ 是 $X$ 的线性函数，故凸；$\lambda_{\max}$ 是这族凸函数的逐点上确界，由定理 3.1 得凸。

    **3.** $f(x,y)=\lVert x-y\rVert$ 是仿射映射 $(x,y)\mapsto x-y$ 与范数的复合，故关于 $(x,y)$ 联合凸（定理 2.1 的仿射复合）；$S$ 凸，于是由定理 4.1 得 $g(x)=\inf_{y\in S}f(x,y)$ 凸。

## 相关页面

- 前置：[凸函数的定义与一二阶判据](convex-functions-basics.md)（凸性不等式、上方图、二阶条件）
- 兄弟页：[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md)（共轭函数、拟凸、对数凸、$K$-凸）
- 上级概览：[凸函数](convex-functions.md)（三张子页的分工与判定流程）
- 后续：[对偶理论](duality.md)（Lagrange 对偶函数与弱对偶）、[梯度类方法与加速](gradient-accelerated.md)（邻近算子的二次模型）
- 相关：[保凸运算与分离超平面](convex-sets-operations.md)（集合版本的保凸运算与分离超平面）
- 本区索引：[最优化](./index.md)