# 几何规划与凸松弛

**几何规划**（geometric program，GP）是一类在自然变量下并不凸、却能靠一次对数变换整体搬进凸框架的问题族：乘积幂结构在对数坐标下变成仿射函数，指数和在对数坐标下变成凸函数。本页把这套变换拆成可复算的步骤，说明它是零间隙的**精确凸化**（exact convexification）而非有代价的**凸松弛**（convex relaxation），并用加权 AM–GM 推出 GP 的**拉格朗日松弛**（Lagrangian relaxation）下界。

!!! tip "前置与后续"
    前置：[凸函数](convex-functions.md) 中的二阶判据与保凸运算，[对偶理论](duality.md) 中 Lagrange 对偶与弱对偶。
    后续：把非凸问题改写成可解凸问题的建模方法见[凸优化建模：LP、QP、SOCP、SDP](boyd-modeling.md)；GP 的数值求解见[内点法](boyd-interior-point.md)。

## 1. 单项式与正项式

GP 的全部结构都来自两个函数类：单项式（乘积幂）与正项式（单项式之和）。这里单项式的指数允许任意实数，不同于代数中「指数为非负整数」的要求——正是这一放宽让应力、面积、浓度这类量纲组合可以写进 GP。

!!! abstract "定义 1.1（单项式）"
    记正卦限 $\mathbb{R}^n_{++}=\{\boldsymbol x\in\mathbb{R}^n:x_i>0,\ i=1,\dots,n\}$。设 $c>0$、$\boldsymbol a=(a_1,\dots,a_n)\in\mathbb{R}^n$，定义在 $\mathbb{R}^n_{++}$ 上的函数

    $$f(\boldsymbol x)=c\,x_1^{a_1}x_2^{a_2}\cdots x_n^{a_n}=c\,\boldsymbol x^{\boldsymbol a}$$

    称为**单项式**（monomial）。指数 $a_i$ 可取任意实数（含分数与负数），系数 $c$ 必须为正。

!!! abstract "定义 1.2（正项式）"
    设 $K$ 为正整数，$c_k>0$、$\boldsymbol a_k\in\mathbb{R}^n$，称

    $$f(\boldsymbol x)=\sum_{k=1}^{K}c_k\,\boldsymbol x^{\boldsymbol a_k}$$

    为含 $K$ 项的**正项式**（posynomial）。$K=1$ 时正项式退化为单项式。

单项式允许任意实指数，正项式要求系数全为正；前一条自由度正是 GP 能覆盖乘除与量纲组合的原因。

## 2. 几何规划的标准形式

GP 的约束一律规范成「右端为 $1$」：把常数挪进系数，问题只由系数与指数两组数据决定。

!!! abstract "定义 2.1（几何规划）"
    设 $K_i\ge1$ 为整数，$f_i(\boldsymbol x)=\sum_{k=1}^{K_i}c_{ik}\boldsymbol x^{\boldsymbol a_{ik}}$（$i=0,\dots,m$）是含 $K_i$ 项的正项式，$h_j(\boldsymbol x)=d_j\boldsymbol x^{\boldsymbol g_j}$（$j=1,\dots,p$）是单项式，其中 $c_{ik},d_j>0$、$\boldsymbol a_{ik},\boldsymbol g_j\in\mathbb{R}^n$，$\boldsymbol x\in\mathbb{R}^n_{++}$。称

    $$\min\ f_0(\boldsymbol x)\quad\text{s.t.}\quad f_i(\boldsymbol x)\le1,\ i=1,\dots,m;\qquad h_j(\boldsymbol x)=1,\ j=1,\dots,p$$

    为**几何规划**（GP）。记最优值为 $f_0^*$（若最优解存在，记其为 $\boldsymbol x^*$）；可行域自动落在 $\mathbb{R}^n_{++}$ 中。

!!! abstract "命题 2.1（常见改写仍落在 GP 之内）"
    设 $f$ 是正项式，$h(\boldsymbol x)=c\boldsymbol x^{\boldsymbol a}$、$h_1(\boldsymbol x)=d_1\boldsymbol x^{\boldsymbol g_1}$、$h_2(\boldsymbol x)=d_2\boldsymbol x^{\boldsymbol g_2}$ 是单项式。则 (a) $f(\boldsymbol x)\le h(\boldsymbol x)$ 等价于 $f(\boldsymbol x)/h(\boldsymbol x)\le1$；(b) $h_1(\boldsymbol x)=h_2(\boldsymbol x)$ 等价于 $h_1(\boldsymbol x)/h_2(\boldsymbol x)=1$；(c) 最大化 $h$ 与最小化 $1/h$ 有相同的最优解集。三种改写把约束化为「正项式 $\le1$」或「单项式 $=1$」、把目标化为单项式，故仍是 GP。

??? note "证明"
    **要证**：三种改写保持可行集与最优解集不变，且改写后的函数仍是正项式或单项式。

    **已知**：定义 1.1、1.2；$\boldsymbol x\in\mathbb{R}^n_{++}$ 时 $x_i^{a}x_i^{b}=x_i^{a+b}$、$x_i^{a}/x_i^{b}=x_i^{a-b}$，正数之和、积与商仍为正数。

    **第一步（除以正量）**：$h(\boldsymbol x)=c\boldsymbol x^{\boldsymbol a}>0$，故 $f\le h\iff f/h\le1$；逐项相除得 $f/h=\sum_k\frac{c_k}{c}\boldsymbol x^{\boldsymbol a_k-\boldsymbol a}$，系数为正、项数有限，是正项式，右端恰是定义 2.1 的不等式形式。

    **第二步（等式的除法）**：$h_2>0$，故 $h_1=h_2\iff h_1/h_2=1$；由指数相减，$h_1/h_2$ 是系数 $d_1/d_2$、指数 $\boldsymbol g_1-\boldsymbol g_2$ 的单项式。

    **第三步（最大化改最小化）**：$t\mapsto1/t$ 在 $(0,\infty)$ 上严格递减，故 $h(\boldsymbol x)\ge h(\boldsymbol x')\iff1/h(\boldsymbol x)\le1/h(\boldsymbol x')$；$1/h$ 是系数 $1/c$、指数 $-\boldsymbol a$ 的单项式。

    **结论**：三类改写都是等价变形，结果保持 GP 形式。$\square$

工程建模里的「应力不超过额定值」「面积恰为 $A_i$」「宽高比落在区间内」都能先写成单项式不等式，再用命题 2.1 归一到定义 2.1。

## 3. 对数变换与凸形式

正项式一般不是凸函数：取 $f(\boldsymbol x)=x_1/x_2$，其**海瑟矩阵**（Hessian）为

$$\nabla^2 f(\boldsymbol x)=\begin{pmatrix}0 & -1/x_2^2\\ -1/x_2^2 & 2x_1/x_2^3\end{pmatrix},\qquad \det\nabla^2f(\boldsymbol x)=-\frac{1}{x_2^4}<0,$$

故在 $\mathbb{R}^2_{++}$ 上不定，$f$ 非凸。换元 $y_i=\log x_i$ 是接下来要用的工具。

!!! abstract "定理 3.1（对数变换把 GP 化为凸问题）"
    令 $\boldsymbol y=(y_1,\dots,y_n)$，$y_i=\log x_i$（即 $x_i=e^{y_i}$）。对单项式 $h_j(\boldsymbol x)=d_j\boldsymbol x^{\boldsymbol g_j}$ 记 $\beta_j=\log d_j$，则 $h_j(e^{\boldsymbol y})=e^{\boldsymbol g_j^\top\boldsymbol y+\beta_j}$；对正项式 $f_i$ 记 $b_{ik}=\log c_{ik}$，则 $f_i(e^{\boldsymbol y})=\sum_{k=1}^{K_i}e^{\boldsymbol a_{ik}^\top\boldsymbol y+b_{ik}}$。于是定义 2.1 的 GP 与下述**凸形式**同解：

    $$\min_{\boldsymbol y}\ \log\Big(\sum_{k=1}^{K_0}e^{\boldsymbol a_{0k}^{\top}\boldsymbol y+b_{0k}}\Big)\quad\text{s.t.}\quad \log\Big(\sum_{k=1}^{K_i}e^{\boldsymbol a_{ik}^{\top}\boldsymbol y+b_{ik}}\Big)\le0,\ i=1,\dots,m;\qquad \boldsymbol g_j^{\top}\boldsymbol y+\beta_j=0,\ j=1,\dots,p.$$

    这里 log-sum-exp 指 $\boldsymbol z\mapsto\log(\sum_k e^{z_k})$；目标与不等式约束是 log-sum-exp 型凸函数，等式约束是仿射的，故这是凸优化问题。若 $\boldsymbol y^*$ 是凸形式的最优解，则 GP 的最优解满足 $x_i^*=e^{y_i^*}$。
    由于 $f_0>0$，$f_0$ 与 $\log f_0$ 有相同的极小点，凸形式的最优值为 $\log f_0^*$。

??? note "证明"
    **要证**：变换后目标与每个不等式约束都是凸函数、等式约束是仿射函数，且两问题的可行集在双射 $\boldsymbol x=e^{\boldsymbol y}$ 下互相对应、极小点一一对应。

    **已知**：定义 1.1、1.2、2.1；$(e^{y})^{a}=e^{ay}$、$e^{u}e^{v}=e^{u+v}$；$\log$ 在 $(0,\infty)$ 上严格递增；Hölder 不等式 $\sum_k u_k^{\theta}v_k^{1-\theta}\le\big(\sum_ku_k\big)^{\theta}\big(\sum_kv_k\big)^{1-\theta}$（$\theta\in[0,1]$，$u_k,v_k\ge0$）。

    **第一步（单项式与等式变仿射）**：对单项式 $h(\boldsymbol x)=d\boldsymbol x^{\boldsymbol g}$，$h(e^{\boldsymbol y})=d\prod_ie^{g_iy_i}=e^{\boldsymbol g^\top\boldsymbol y+\beta}$（$\beta=\log d$），故 $\log h(e^{\boldsymbol y})=\boldsymbol g^\top\boldsymbol y+\beta$ 关于 $\boldsymbol y$ 仿射；对 $h_j$ 即得等式约束 $\boldsymbol g_j^\top\boldsymbol y+\beta_j=0$。

    **第二步（正项式变 log-sum-exp，且凸）**：记 $g(\boldsymbol y)=\log\sum_{k=1}^Ke^{\boldsymbol a_k^\top\boldsymbol y+b_k}$、$z_k(\boldsymbol y)=\boldsymbol a_k^\top\boldsymbol y+b_k$。对 $\theta\in[0,1]$ 与任意 $\boldsymbol u,\boldsymbol v$，把 $e^{\theta z_k(\boldsymbol u)+(1-\theta)z_k(\boldsymbol v)}=\big(e^{z_k(\boldsymbol u)}\big)^{\theta}\big(e^{z_k(\boldsymbol v)}\big)^{1-\theta}$ 代入 Hölder 并取对数：

    $$g(\theta\boldsymbol u+(1-\theta)\boldsymbol v)=\log\sum_ke^{\theta z_k(\boldsymbol u)+(1-\theta)z_k(\boldsymbol v)}\le\log\Big[\Big(\sum_ke^{z_k(\boldsymbol u)}\Big)^{\theta}\Big(\sum_ke^{z_k(\boldsymbol v)}\Big)^{1-\theta}\Big]=\theta g(\boldsymbol u)+(1-\theta)g(\boldsymbol v),$$

    即 $g$ 满足凸函数定义；每项为正、和有限，故 $g$ 是 $\mathbb{R}^n$ 上的凸函数。

    **第三步（可行集与目标值对应）**：$\boldsymbol x\mapsto\boldsymbol y=\log\boldsymbol x$ 是 $\mathbb{R}^n_{++}\to\mathbb{R}^n$ 的双射。由 $\log$ 严格增，$f_i(\boldsymbol x)\le1\iff\log f_i(e^{\boldsymbol y})\le0$，右端正是第二步的 log-sum-exp；等式约束由第一步给出；目标同理：$f_0(\boldsymbol x)<f_0(\boldsymbol x')\iff\log f_0(e^{\boldsymbol y})<\log f_0(e^{\boldsymbol y'})$，故极小点对应。

    **结论**：变换后得到凸问题，极小点与 GP 一一对应；凸形式的最优值为 $\log f_0^*$，最优解由 $x_i^*=e^{y_i^*}$ 恢复。$\square$

对数变换不改变可行点的对应关系，只改变函数的形状与目标的尺度：GP 在 $\boldsymbol x$ 下非凸，换到 $\boldsymbol y$ 下就是标准凸问题。

## 4. 凸松弛还是精确凸化

「凸松弛」通常意味着付出代价：松弛问题的最优值只是下界（例如把秩函数换成核范数）。GP 的对数变换不存在这种代价：它是精确凸化。

!!! abstract "定义 4.1（凸松弛、松弛间隙与精确凸化）"
    设 $\mathcal P$ 是问题、$\mathcal R$ 是凸问题。若 $\mathcal P$ 的每个可行点都对应 $\mathcal R$ 的某个可行点，且对应点处 $\mathcal R$ 的目标值不超过 $\mathcal P$ 的目标值，则称 $\mathcal R$ 为 $\mathcal P$ 的**凸松弛**（convex relaxation）；此时 $\mathcal R$ 的最优值不超过 $\mathcal P$ 的最优值，两者之差称为**松弛间隙**（relaxation gap）。间隙为零时称该松弛是**紧的**（tight）；若可行集还存在自然的一一对应，则称**精确凸化**（exact convexification）。

!!! abstract "命题 4.1（对数变换是零间隙的精确凸化）"
    把 GP 的目标换成等价的 $\log f_0$ 后，定理 3.1 的变换在 $\mathbb{R}^n_{++}$ 与 $\mathbb{R}^n$ 之间是双射，该等价问题与凸形式的可行集在该双射下一一对应、对应点目标值相同，故凸形式是它的紧松弛，松弛间隙为 $0$。

??? note "证明"
    **要证**：把 GP 的目标换成等价的 $\log f_0$ 后，凸形式是该等价问题的凸松弛（定义 4.1 的前半），且松弛间隙为零、可行集有自然一一对应（后半）。

    **已知**：定理 3.1：正项式约束与凸不等式对应、单项式等式与仿射等式对应，且对应点的 $f_0$ 值相同（故 $\log f_0$ 值相同）；双射的逆是 $\boldsymbol y\mapsto e^{\boldsymbol y}$。

    **第一步（它是松弛）**：任取该等价问题的可行点 $\boldsymbol x\in\mathbb{R}^n_{++}$，令 $\boldsymbol y=\log\boldsymbol x$。由定理 3.1 第三步，$\boldsymbol y$ 是凸形式的可行点，且 $\log f_0(e^{\boldsymbol y})=\log f_0(\boldsymbol x)$，故凸形式的最优值不超过 $\log f_0^*$。

    **第二步（没有间隙）**：反之任取凸形式的可行点 $\boldsymbol y$，则 $\boldsymbol x=e^{\boldsymbol y}\in\mathbb{R}^n_{++}$ 是该等价问题的可行点，且 $\log f_0(\boldsymbol x)=\log f_0(e^{\boldsymbol y})$；故 $\log f_0^*$ 也不超过凸形式最优值。合起来，两者都等于 $\log f_0^*$，松弛间隙为 $0$。

    **结论**：在等价的目标标度 $\log f_0$ 下，凸形式是紧松弛、松弛间隙为零，且可行集自然一一对应，属于精确凸化。$\square$

!!! abstract "命题 4.2（全单项式时 GP 化为线性规划）"
    若定义 2.1 中的 $f_0,\dots,f_m$ 都只有一项（即都是单项式），则定理 3.1 的凸形式的目标与全部约束都是仿射函数，即化为线性规划。

??? note "证明"
    **要证**：$K_i=1$（$i=0,\dots,m$）时目标与全部不等式约束都是仿射函数。

    **已知**：定理 3.1 的凸形式；$K_i=1$ 时 log-sum-exp 只有一项。

    **第一步（目标变线性）**：$K_0=1$ 时目标为 $\log e^{\boldsymbol a_{01}^\top\boldsymbol y+b_{01}}=\boldsymbol a_{01}^\top\boldsymbol y+b_{01}$，仿射。

    **第二步（约束变线性）**：同理每条不等式约束化为 $\boldsymbol a_{i1}^\top\boldsymbol y+b_{i1}\le0$，仿射；等式约束本来就仿射。

    **结论**：目标与约束全为仿射，凸形式是线性规划。$\square$

线性规划是 GP 的凸形式的一类特例：GP 在全部项都只剩一项时退化为线性规划，而对数变换对「多个单项式之和」的处理正是它超出线性规划的部分。

## 5. 拉格朗日松弛

对第 3 节的凸形式取 Lagrange 对偶时，关键工具是加权 AM–GM：给正项式的每一项配一个非负权重，把「和」换成乘积形式的下界。

!!! abstract "命题 5.1（加权 AM–GM 的对数形式）"
    设 $y_k>0$、$\delta_k\ge0$，$S=\sum_k\delta_k>0$，约定 $\delta_k=0$ 的项在乘积中按 $1$ 计、在对数和中按 $0$ 计。则

    $$\prod_{k}\Big(\frac{y_k}{\delta_k}\Big)^{\delta_k}\le\Big(\frac{1}{S}\sum_ky_k\Big)^{S};\qquad\text{等价地}\quad\sum_k\delta_k\log\frac{y_k}{\delta_k}\le S\log\Big(\frac{1}{S}\sum_ky_k\Big).$$

??? note "证明"
    **要证**：乘形式不等式对一切 $y_k>0$、$\delta_k\ge0$、$S>0$ 成立，且与对数形式等价。

    **已知**：加权 AM–GM——对 $w_k\ge0$、$\sum_kw_k=1$ 与 $u_k>0$ 有 $\prod_ku_k^{w_k}\le\sum_kw_ku_k$（$w_k=0$ 的项按 $1$ 计）；指数与对数的单调性。

    **第一步（归一化后套 AM–GM）**：先设 $\delta_k>0$。取 $w_k=\delta_k/S$，则 $\sum_kw_k=1$；把 $u_k=y_k/\delta_k$ 代入，得 $\prod_k(y_k/\delta_k)^{\delta_k/S}\le\sum_k\frac{\delta_k}{S}\cdot\frac{y_k}{\delta_k}=\frac{1}{S}\sum_ky_k$。

    **第二步（取幂与取对数）**：上式两边为正，取 $S$ 次方得乘形式；两边再取 $\log$ 即得对数形式。$\delta_k=0$ 的项按约定在两处都不贡献，结论由取极限得到。

    **结论**：两种写法等价，不等式成立。$\square$

!!! abstract "定理 5.1（GP 的拉格朗日松弛下界）"
    设 $\boldsymbol x\in\mathbb{R}^n_{++}$ 是 GP 的可行点。取 $\delta_{0k}\ge0$ 且 $\sum_{k=1}^{K_0}\delta_{0k}=1$，取 $\delta_{ik}\ge0$（$i=1,\dots,m$，$k=1,\dots,K_i$）并记 $\lambda_i=\sum_{k=1}^{K_i}\delta_{ik}\ge0$（$\lambda_i=0$ 时这条约束的因子按 $1$ 计）。若**平衡条件**（balance condition）

    $$\sum_{k=1}^{K_0}\delta_{0k}\boldsymbol a_{0k}+\sum_{i=1}^{m}\sum_{k=1}^{K_i}\delta_{ik}\boldsymbol a_{ik}=\boldsymbol 0$$

    成立，则

    $$f_0(\boldsymbol x)\ \ge\ \prod_{k=1}^{K_0}\Big(\frac{c_{0k}}{\delta_{0k}}\Big)^{\delta_{0k}}\ \prod_{i=1}^{m}\prod_{k=1}^{K_i}\Big(\frac{\lambda_ic_{ik}}{\delta_{ik}}\Big)^{\delta_{ik}}.$$

    右端与 $\boldsymbol x$ 无关，故它是 $f_0^*$ 的下界；在平衡条件下对 $\delta$ 取最大，所得下界与 $f_0^*$ 之差称为**对偶间隙**（duality gap），这个最大化就是 GP 的拉格朗日松弛对偶问题。

??? note "证明"
    **要证**：在平衡条件下，对 GP 的每个可行点 $\boldsymbol x$，$f_0(\boldsymbol x)$ 不小于右端只含 $\delta$ 的乘积。

    **已知**：命题 5.1；$\boldsymbol x$ 可行即 $f_i(\boldsymbol x)\le1$ 且 $f_i(\boldsymbol x)>0$（$i=1,\dots,m$）。

    **第一步（目标项，$S=1$）**：取 $y_k=c_{0k}\boldsymbol x^{\boldsymbol a_{0k}}$，由命题 5.1（$S=\sum_k\delta_{0k}=1$）得

    $$f_0(\boldsymbol x)=\sum_ky_k\ \ge\ \prod_k\Big(\frac{c_{0k}}{\delta_{0k}}\Big)^{\delta_{0k}}\boldsymbol x^{\sum_k\delta_{0k}\boldsymbol a_{0k}}.$$

    **第二步（约束项，$S=\lambda_i$）**：对第 $i$ 条正项式约束取 $y_k=c_{ik}\boldsymbol x^{\boldsymbol a_{ik}}$，在 $\lambda_i>0$ 时用命题 5.1 并两边乘 $\lambda_i^{\lambda_i}$ 得

    $$\prod_{k=1}^{K_i}\Big(\frac{\lambda_ic_{ik}}{\delta_{ik}}\Big)^{\delta_{ik}}\boldsymbol x^{\sum_k\delta_{ik}\boldsymbol a_{ik}}\le f_i(\boldsymbol x)^{\lambda_i};$$

    $\lambda_i=0$ 时该因子按 $1$ 计，不等式同样成立。

    **第三步（相乘并用可行性收尾）**：由 $f_i(\boldsymbol x)\le1$ 与 $\lambda_i\ge0$ 得 $f_i(\boldsymbol x)^{-\lambda_i}\ge1$，于是

    $$f_0=f_0\prod_if_i^{\lambda_i}\prod_if_i^{-\lambda_i}\ \ge\ f_0\prod_if_i^{\lambda_i}\ \ge\ \Big[\prod_k\Big(\frac{c_{0k}}{\delta_{0k}}\Big)^{\delta_{0k}}\Big]\Big[\prod_{i,k}\Big(\frac{\lambda_ic_{ik}}{\delta_{ik}}\Big)^{\delta_{ik}}\Big]\boldsymbol x^{\sum_k\delta_{0k}\boldsymbol a_{0k}+\sum_i\sum_k\delta_{ik}\boldsymbol a_{ik}},$$

    最后那个 $\boldsymbol x$ 的指数向量正是平衡条件左端，故它等于 $\boldsymbol 0$，$\boldsymbol x$ 的因子消失。

    **结论**：$f_0(\boldsymbol x)$ 不小于只含 $\delta$ 的乘积，故对任意满足平衡条件的 $\delta$ 都是 $f_0^*$ 的下界。$\square$

无约束时这个下界能顶到最优值，且取等的权重有明确含义。

!!! abstract "命题 5.2（无约束 GP 的对偶无间隙）"
    设无约束 GP $\min_{\boldsymbol x\in\mathbb{R}^n_{++}}f_0(\boldsymbol x)$ 在 $\boldsymbol x^*\in\mathbb{R}^n_{++}$ 处达到最优。取项权重 $\delta_k=c_{0k}x^{*\boldsymbol a_{0k}}/f_0(\boldsymbol x^*)$，则 $\delta_k\ge0$、$\sum_k\delta_k=1$，且满足平衡条件，并使定理 5.1 的下界取等号：$\prod_k(c_{0k}/\delta_k)^{\delta_k}=f_0(\boldsymbol x^*)$。

??? note "证明"
    **要证**：该 $\delta$ 满足 $\sum_k\delta_k=1$、平衡条件 $\sum_k\delta_k\boldsymbol a_{0k}=0$，并使下界等于 $f_0(\boldsymbol x^*)$。

    **已知**：$f_0(\boldsymbol x^*)=\sum_kc_{0k}x^{*\boldsymbol a_{0k}}$ 且各项为正；$\boldsymbol x^*$ 是 $\mathbb{R}^n_{++}$ 的内点最优解，故 $\nabla f_0(\boldsymbol x^*)=\boldsymbol 0$；$\partial\boldsymbol x^{\boldsymbol a}/\partial x_i=a_ix^{\boldsymbol a}/x_i$。

    **第一步（归一化）**：$\sum_k\delta_k=\sum_kc_{0k}x^{*\boldsymbol a_{0k}}/f_0(\boldsymbol x^*)=f_0(\boldsymbol x^*)/f_0(\boldsymbol x^*)=1$，且 $\delta_k\ge0$。

    **第二步（平衡条件即一阶最优性条件）**：$\nabla f_0(\boldsymbol x^*)=\boldsymbol 0$ 的第 $i$ 个分量是 $\sum_kc_{0k}a_{ik}x^{*\boldsymbol a_{0k}}/x_i^*=0$，乘以 $x_i^*$、再除以 $f_0(\boldsymbol x^*)$，得 $\sum_k\delta_ka_{ik}=0$，即平衡条件成立。

    **第三步（代入下界）**：由第一步的定义 $c_{0k}/\delta_k=f_0(\boldsymbol x^*)x^{*-\boldsymbol a_{0k}}$，故

    $$\prod_k\Big(\frac{c_{0k}}{\delta_k}\Big)^{\delta_k}=f_0(\boldsymbol x^*)^{\sum_k\delta_k}\cdot\boldsymbol x^{*-\sum_k\delta_k\boldsymbol a_{0k}}=f_0(\boldsymbol x^*)\cdot1.$$

    **结论**：下界等于原问题最优值，对偶间隙为零；$\delta_k$ 就是第 $k$ 项在最优目标值里占的份额。$\square$

有约束时同样的取法一般只给出下界而不是等式；零间隙需要额外的约束品性（例如 Slater 条件），相关讨论见[Slater 条件与鞍点](duality-strong.md)。

## 例题

!!! example "例 1（Frobenius 范数下的对角缩放）"
    设 $M\in\mathbb{R}^{n\times n}$ 且 $M_{ij}\ne0$，用正对角阵 $D=\operatorname{diag}(d)$ 做坐标缩放，并以 Frobenius 范数 $\|A\|_F=(\sum_{i,j}A_{ij}^2)^{1/2}$ 衡量大小。把 $\min_{d>0}\|DMD^{-1}\|_F^2$ 写成无约束 GP，并给出其凸形式的变量数与项数。

??? note "解答"
    **求解**：把目标展开成正项式，再数出对数变换后的规模。

    **第一步（写出目标）**：$(DMD^{-1})_{ij}=M_{ij}d_i/d_j$，故

    $$\|DMD^{-1}\|_F^2=\sum_{i,j=1}^{n}M_{ij}^2\frac{d_i^2}{d_j^2}.$$

    每项 $M_{ij}^2d_i^2d_j^{-2}$ 是系数为正的单项式，总和是正项式，故这是无约束 GP。

    **第二步（取对数）**：令 $y_i=\log d_i$，凸形式为 $\min_{\boldsymbol y}\log\sum_{i,j}e^{2(y_i-y_j)+\log M_{ij}^2}$：变量 $n$ 个、项 $n^2$ 个。

    **第三步（读结构）**：指数成对出现 $\pm2(\boldsymbol e_i-\boldsymbol e_j)$（$\boldsymbol e_i$ 为第 $i$ 个标准基向量），故目标在 $d\mapsto td$ 下不变——整体缩放不改变 $DMD^{-1}$，最优解本质上只取决于 $n-1$ 个自由度。

!!! example "例 2（用对偶下界手算 $\min_{x>0}(x+x^{-1})$）"
    求 $\min_{x>0}(x+x^{-1})$ 的最优值，用定理 5.1 的对偶下界与命题 5.2 验证间隙为零；再把目标换成 $x+2x^{-1}$ 重算下界。

??? note "解答"
    **求解**：用平衡权重造下界，再与可行点的值比较。

    **第一步（平衡权重）**：目标 $f_0(x)=x+x^{-1}$ 的两项有 $c_1=c_2=1$、$a_1=1$、$a_2=-1$。取 $\delta_k\ge0$、$\delta_1+\delta_2=1$ 的权重，平衡条件为 $\delta_1-\delta_2=0$，联立 $\delta_1+\delta_2=1$ 得 $\delta=(1/2,1/2)$，这是唯一的平衡权重。

    **第二步（下界）**：定理 5.1 断言

    $$f_0(x)\ \ge\ \Big(\frac{1}{1/2}\Big)^{1/2}\Big(\frac{1}{1/2}\Big)^{1/2}=2.$$

    **第三步（取等与命题 5.2）**：$x=1$ 时 $f_0=2$，故最优值恰为 $2$；命题 5.2 的权重 $\delta_k=c_kx^{*a_k}/f_0(x^*)$ 在 $x^*=1$ 处正是 $(1/2,1/2)$，两项各占一半。

    **第四步（换目标）**：$x+2x^{-1}$ 的平衡权重仍为 $(1/2,1/2)$，下界为 $\big(1/(1/2)\big)^{1/2}\big(2/(1/2)\big)^{1/2}=2\sqrt{2}$，而 $x=\sqrt2$ 处取到该值，可见平衡权重与最优解互相决定。

## 习题

1. 在 $x,y,z>0$ 与约束 $2\le x\le3$、$x^2+3y/z\le\sqrt{y}$、$x/y=z^2$ 下，用命题 2.1 把 $\max\ x/y$ 化为定义 2.1 的标准 GP，写出目标与每条约束，并数出凸形式的变量个数与项数。
2. 设 $f_0(x)=c_1x^{a_1}+c_2x^{a_2}$（$x>0$，$a_1>0>a_2$）。写出对 $\delta$ 的最大化问题，解出平衡权重 $\delta$，并用命题 5.2 验证下界等于原始最优值。

??? note "习题答案"
    **1.** 目标改为最小化 $x^{-1}y$；$2\le x\le3$ 拆成 $2x^{-1}\le1$ 与 $x/3\le1$；$x^2+3y/z\le\sqrt{y}$ 两边除以 $\sqrt{y}$ 得 $x^2y^{-1/2}+3y^{1/2}z^{-1}\le1$（正项式 $\le1$）；$x/y=z^2$ 化为 $xy^{-1}z^{-2}=1$（单项式等式）。凸形式有 $3$ 个变量，目标 $1$ 项、不等式共 $3$ 条（项数 $1$、$1$、$2$）、等式 $1$ 条。

    **2.** 归一化 $\delta_1+\delta_2=1$，平衡条件 $\delta_1a_1+\delta_2a_2=0$ 给出 $\delta_1=-a_2/(a_1-a_2)$、$\delta_2=a_1/(a_1-a_2)$，下界为 $\prod_k(c_k/\delta_k)^{\delta_k}$，它等于 $f_0(x^*)$，其中 $x^*=\big(-c_2a_2/(c_1a_1)\big)^{1/(a_1-a_2)}$；由命题 5.2 无间隙。

## 相关页面

- 前置：[凸函数](convex-functions.md)、[对偶理论](duality.md)
- 建模：[凸优化建模：LP、QP、SOCP、SDP](boyd-modeling.md)、[内点法](boyd-interior-point.md)
- 对照：[机器学习与最优化](intro.md)、[增广拉格朗日函数法](alm.md)
