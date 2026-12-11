# 几何规划与凸松弛

几何规划（geometric program, GP）是一类**在自然变量下并不凸、却能靠一次对数变换整体搬进凸框架**的问题族：单项式在对数坐标下变成仿射函数，正项式变成「指数之和」，再取对数就是 log-sum-exp。本页先定义单项式与正项式、写出 GP 的标准形式，再证明对数变换给出的凸形式，说明这一步是**零间隙的精确凸化**而不是有代价的凸松弛，最后用加权 AM–GM 推出 GP 的**拉格朗日松弛**，并证明无约束时对偶间隙为零。

!!! tip "前置与后续"
    前置：[凸函数](convex-functions.md)中 log-sum-exp 的凸性与复合保凸规则、指数与对数的代数、Hölder 不等式与加权 AM–GM；[对偶理论](duality.md)中 Lagrange 对偶与弱对偶的语言。后续：把非凸问题改写成可解凸问题的整套建模范式见[凸优化建模](boyd-modeling.md)；本页只给出 GP 的变换与对偶骨架，它的解由内点法一类的算法算出。

## 1. 单项式与正项式

GP 的全部结构都来自两个函数类：单项式（乘积幂）与正项式（单项式之和）。这里沿用工程文献的叫法——「单项式」的指数允许是任意实数，与代数里「指数必须是非负整数」的定义不同，这一放宽正是 GP 能覆盖应力、面积、浓度这类量纲组合的原因。

!!! abstract "定义 1.1（单项式）"
    设 $c>0$、$\boldsymbol a=(a_1,\dots,a_n)\in\mathbb{R}^n$，定义在开正卦限 $\operatorname{dom}f=\mathbb{R}^n_{++}=\{\boldsymbol x\mid x_i>0\}$ 上的函数
    
    $$f(\boldsymbol x)=c\,x_1^{a_1}x_2^{a_2}\cdots x_n^{a_n}=c\,\boldsymbol x^{\boldsymbol a}$$
    
    称为**单项式**（monomial）。指数 $a_i$ 可取任意实数（含分数与负数），系数 $c$ 只能取正数。

!!! abstract "定义 1.2（正项式）"
    设 $K$ 为正整数，$c_k>0$、$\boldsymbol a_k\in\mathbb{R}^n$，则
    
    $$f(\boldsymbol x)=\sum_{k=1}^{K}c_k\,\boldsymbol x^{\boldsymbol a_k}$$
    
    称为含 $K$ 项的**正项式**（posynomial）；$K=1$ 时正项式退化为单项式，即定义 1.1。

!!! abstract "命题 1.1（两个函数类的封闭性）"
    正项式对加法、乘法与非负数乘封闭；单项式对乘法与除法封闭；正项式乘或除一个单项式仍是正项式。

??? note "证明"
    **要证**：四条封闭性——正项式之和、之积、非负倍数仍是正项式，单项式之商仍是单项式，正项式乘或除一个单项式仍是正项式。
    **已知**：定义 1.1、1.2；$x_i>0$ 时 $x_i^{a}x_i^{b}=x_i^{a+b}$、$x_i^{a}/x_i^{b}=x_i^{a-b}$；正数之和与积仍为正数。
    **第一步（和与倍数）**：两个正项式相加只是把两个单项式列表拼起来，项数 $K_1+K_2$，每项系数仍为正；乘 $\lambda>0$ 时每项系数变为 $\lambda c_k>0$，仍为正项式（$\lambda=0$ 是零函数的退化情形，不在讨论范围内）。
    **第二步（单项式之积与商）**：$c\boldsymbol x^{\boldsymbol a}\cdot c'\boldsymbol x^{\boldsymbol a'}=(cc')\boldsymbol x^{\boldsymbol a+\boldsymbol a'}$，而 $cc'>0$、$\boldsymbol a+\boldsymbol a'\in\mathbb{R}^n$，仍是单项式；相除得 $(c/c')\boldsymbol x^{\boldsymbol a-\boldsymbol a'}$，$c/c'>0$，同理。
    **第三步（正项式与单项式乘除）**：乘积按分配律展开成 $K$ 个单项式之积之和，由第二步每个积是单项式、由第一步其和是正项式；相除时逐项用第二步再求和，结论相同。
    **结论**：四类运算的结果都落在原来的函数类内。$\square$

## 2. 几何规划的标准形式

GP 的约束一律规范成「右端为 $1$」：把常数挪进系数 $c_k$，右端就只剩 $1$，问题于是只由系数与指数两组数据决定。

!!! abstract "定义 2.1（几何规划）"
    设 $f_0,\dots,f_m$ 是正项式，$h_1,\dots,h_p$ 是单项式，$\boldsymbol x\in\mathbb{R}^n_{++}$，称
    
    $$\min\ f_0(\boldsymbol x)\quad\text{s.t.}\quad f_i(\boldsymbol x)\le1,\ i=1,\dots,m;\qquad h_j(\boldsymbol x)=1,\ j=1,\dots,p$$
    
    为**几何规划**（GP）。其定义域为 $\mathbb{R}^n_{++}$，即约束 $\boldsymbol x\succ0$ 隐含在问题之中；$K_i$ 记正项式 $f_i$ 的项数。

!!! abstract "命题 2.1（常见改写仍落在 GP 之内）"
    设 $f$ 是正项式，$h,h_1,h_2$ 是非零单项式。则 (a) $f(\boldsymbol x)\le h(\boldsymbol x)$ 等价于 $f(\boldsymbol x)/h(\boldsymbol x)\le1$；(b) $h_1(\boldsymbol x)=h_2(\boldsymbol x)$ 等价于 $h_1(\boldsymbol x)/h_2(\boldsymbol x)=1$；(c) 最大化 $h$ 等价于最小化 $1/h$，最优解集相同。三种改写的结果仍是「正项式 $\le1$」或「单项式 $=1$」，故问题仍是 GP。

??? note "证明"
    **要证**：三种改写都在 $\mathbb{R}^n_{++}$ 上保持可行集与最优解集不变，且改写后的函数仍是正项式或单项式。
    **已知**：定义 1.1、1.2 与命题 1.1 的封闭性；$x_i>0$ 时单项式取正值，故 $h(\boldsymbol x)>0$、$h_2(\boldsymbol x)>0$。
    **第一步（除以正量）**：对任意 $\boldsymbol x\succ0$ 有 $h(\boldsymbol x)>0$，于是 $f\le h\iff f/h\le1$；由命题 1.1，$f/h$ 是正项式，右端为 $1$，恰是定义 2.1 的正项式约束。
    **第二步（等式的除法）**：$h_2>0$ 保证可除，$h_1=h_2\iff h_1/h_2=1$；由封闭性 $h_1/h_2$ 是单项式，符合定义 2.1 的单项式等式。
    **第三步（最大化改最小化）**：$t\mapsto1/t$ 在 $(0,\infty)$ 上严格递减，故 $h(\boldsymbol x)\ge h(\boldsymbol x')\iff1/h(\boldsymbol x)\le1/h(\boldsymbol x')$，两个问题的最优解集相同；$1/h$ 是系数取倒数、指数取反的单项式。
    **结论**：三类改写都是等价变形，且结果保持 GP 结构。$\square$

这些改写是工程建模的入口：设计问题里的「应力不超过额定值」「面积恰为 $A_i$」「宽高比落在区间内」都能写成单项式不等式，整体落进 GP。

## 3. 对数变换与凸形式

正项式一般不是凸函数：取 $f(\boldsymbol x)=x/y$，其 Hessian 在 $\mathbb{R}^2_{++}$ 上行列式为 $-1/y^4<0$，故不定，$f$ 非凸。因此 GP 在自然变量下是非凸问题。救命的是变量替换 $y_i=\log x_i$。

!!! abstract "定理 3.1（对数变换把 GP 化为凸问题）"
    令 $y_i=\log x_i$（即 $x_i=e^{y_i}$）。则单项式 $f(\boldsymbol x)=c\boldsymbol x^{\boldsymbol a}$ 满足 $f(e^{\boldsymbol y})=e^{\boldsymbol a^{\top}\boldsymbol y+b}$（$b=\log c$），正项式满足 $f(e^{\boldsymbol y})=\sum_{k=1}^{K}e^{\boldsymbol a_k^{\top}\boldsymbol y+b_k}$（$b_k=\log c_k$）。于是定义 2.1 的 GP 与下述**凸形式**同解：
    
    $$\min_{\boldsymbol y}\ \log\Big(\sum_{k=1}^{K_0}e^{\boldsymbol a_{0k}^{\top}\boldsymbol y+b_{0k}}\Big)\quad\text{s.t.}\quad\log\Big(\sum_{k=1}^{K_i}e^{\boldsymbol a_{ik}^{\top}\boldsymbol y+b_{ik}}\Big)\le0,\ i=1,\dots,m;\quad\boldsymbol g_j^{\top}\boldsymbol y+\beta_j=0,\ j=1,\dots,p,$$
    
    其中 $\beta_j=\log c_j$ 是单项式等式 $h_j$ 的系数对数。目标与不等式约束是 log-sum-exp 型凸函数、等式约束是仿射的，故这是凸优化问题；最优解满足 $x_i^{\star}=e^{y_i^{\star}}$。

??? note "证明"
    **要证**：变换后目标与每个不等式约束都是凸函数、等式约束是仿射函数，且两问题的可行集在双射 $\boldsymbol x=e^{\boldsymbol y}$ 下互相对应、对应点目标值相同。
    **已知**：定义 1.1、1.2；$(e^{y})^{a}=e^{ay}$、$e^{u}e^{v}=e^{u+v}$；$\log$ 在 $(0,\infty)$ 上严格递增；Hölder 不等式 $\sum_k u_k^{\theta}v_k^{1-\theta}\le\big(\sum_ku_k\big)^{\theta}\big(\sum_kv_k\big)^{1-\theta}$（$\theta\in[0,1]$，$u_k,v_k\ge0$）。
    **第一步（单项式变仿射）**：$f(e^{\boldsymbol y})=c\prod_ie^{a_iy_i}=e^{\sum_ia_iy_i+\log c}$，故 $\log f(e^{\boldsymbol y})=\boldsymbol a^{\top}\boldsymbol y+b$ 关于 $\boldsymbol y$ 仿射；用它把等式约束写成 $\log h_j(e^{\boldsymbol y})=\boldsymbol g_j^{\top}\boldsymbol y+\beta_j=0$。
    **第二步（正项式变 log-sum-exp，且凸）**：记 $g(\boldsymbol y)=\log\sum_{k=1}^Ke^{\boldsymbol a_k^{\top}\boldsymbol y+b_k}$、$z_k(\boldsymbol y)=\boldsymbol a_k^{\top}\boldsymbol y+b_k$。对 $\theta\in[0,1]$ 与任意 $\boldsymbol u,\boldsymbol v$，把 $e^{\theta z_k(\boldsymbol u)+(1-\theta)z_k(\boldsymbol v)}=\big(e^{z_k(\boldsymbol u)}\big)^{\theta}\big(e^{z_k(\boldsymbol v)}\big)^{1-\theta}$ 代入 Hölder 并取对数：
    
    $$g(\theta\boldsymbol u+(1-\theta)\boldsymbol v)=\log\sum_ke^{\theta z_k(\boldsymbol u)+(1-\theta)z_k(\boldsymbol v)}\le\log\Big[\Big(\sum_ke^{z_k(\boldsymbol u)}\Big)^{\theta}\Big(\sum_ke^{z_k(\boldsymbol v)}\Big)^{1-\theta}\Big]=\theta g(\boldsymbol u)+(1-\theta)g(\boldsymbol v),$$
    
    即 $g$ 满足凸函数定义；每项 $e^{\cdot}$ 为正、和有限，故 $g$ 是 $\mathbb{R}^n$ 上的凸函数。
    **第三步（对应可行集与目标值）**：$\boldsymbol x\mapsto\boldsymbol y=\log\boldsymbol x$ 是 $\mathbb{R}^n_{++}\to\mathbb{R}^n$ 的双射。由 $\log$ 严格增，$f_i(\boldsymbol x)\le1\iff\log f_i(e^{\boldsymbol y})\le0$，右端正是第二步的 log-sum-exp；等式约束由第一步给出；目标同理：$f_0(\boldsymbol x)<f_0(\boldsymbol x')\iff\log f_0(e^{\boldsymbol y})<\log f_0(e^{\boldsymbol y'})$，故极小点对应。
    **结论**：变换后得到凸问题，最优值与 GP 相同，最优解由 $x_i^{\star}=e^{y_i^{\star}}$ 恢复。$\square$

## 4. 凸松弛还是精确凸化

「凸松弛」通常意味着付出代价：松弛问题的最优值只是下界，把秩函数换成核范数、把 0–1 损失换成 hinge 都是如此（见[机器学习与最优化](intro.md)的例题）。GP 的对数变换不属于这一类，把两者的区别说清，才看得出 GP 为什么值得单列。

!!! abstract "定义 4.1（凸松弛、松弛间隙与精确凸化）"
    设 $\mathcal{P}$ 是问题、$\mathcal{R}$ 是凸问题。若 $\mathcal{P}$ 的每个可行点都对应 $\mathcal{R}$ 的某个可行点，且对应的 $\mathcal{R}$ 目标值不超过 $\mathcal{P}$ 的目标值，则称 $\mathcal{R}$ 为 $\mathcal{P}$ 的**凸松弛**；此时 $\mathcal{R}$ 的最优值不超过 $\mathcal{P}$ 的最优值，两者之差称为**松弛间隙**。间隙为零时称该松弛是**紧的**；若还存在可行集的自然一一对应，称**精确凸化**。

!!! abstract "命题 4.1（对数变换是零间隙的精确凸化）"
    定理 3.1 的变换在 $\mathbb{R}^n_{++}$ 与 $\mathbb{R}^n$ 之间是双射，GP 与凸形式的可行集在该双射下一一对应、对应点目标值相同，故凸形式是 GP 的紧松弛，松弛间隙为 $0$。

??? note "证明"
    **要证**：凸形式是 GP 的凸松弛（定义 4.1 的前半），且松弛间隙为零、可行集有自然一一对应（后半）。
    **已知**：定理 3.1 及其证明中的三个对应关系——正项式约束与凸不等式对应、单项式等式与仿射等式对应、目标值逐点相等；双射的逆是 $\boldsymbol y\mapsto e^{\boldsymbol y}$。
    **第一步（它是松弛）**：任取 GP 的可行点 $\boldsymbol x\succ0$，令 $\boldsymbol y=\log\boldsymbol x$，由定理 3.1 第三步 $\boldsymbol y$ 是凸形式的可行点且目标值相同，故凸形式最优值不超过 GP 最优值。
    **第二步（没有间隙）**：反过来，任取凸形式的可行点 $\boldsymbol y$，$e^{\boldsymbol y}\succ0$ 是 GP 的可行点且目标值相同，故 GP 最优值也不超过凸形式最优值；两个方向合起来即 $f_{\mathrm{GP}}^{\star}=f_{\mathrm{cvx}}^{\star}$，差额为零。
    **结论**：凸形式是紧松弛，且可行集自然一一对应，属于精确凸化。$\square$

!!! abstract "命题 4.2（全单项式的 GP 就是 LP）"
    若定义 2.1 中的 $f_0,\dots,f_m$ 都只有一项（即都是单项式），则凸形式退化为一般的线性规划；因此 GP 是 LP 的推广。

??? note "证明"
    **要证**：$K_i=1$（$i=0,\dots,m$）时凸形式的目标与全部约束都是仿射函数，即得到一个线性规划。
    **已知**：定理 3.1 的凸形式；$K=1$ 时 log-sum-exp 只有一项。
    **第一步**：$K_0=1$ 时目标为 $\log e^{\boldsymbol a_{01}^{\top}\boldsymbol y+b_{01}}=\boldsymbol a_{01}^{\top}\boldsymbol y+b_{01}$，仿射。
    **第二步**：同理每条不等式约束化为 $\boldsymbol a_{i1}^{\top}\boldsymbol y+b_{i1}\le0$，仿射；等式约束本来就仿射。
    **结论**：目标与约束全为仿射，凸形式是 LP；反之任一 LP 也可写成全单项式的 GP。$\square$

## 5. 拉格朗日松弛

把第 3 节的凸形式送进 Lagrange 对偶，对偶化的工具不是别的，正是加权 AM–GM：给正项式的每一项配一个非负权重，把「和」换成 AM–GM 的乘积下界。

!!! abstract "命题 5.1（加权 AM–GM 的对数形式）"
    设 $y_k>0$、$\delta_k\ge0$，$S=\sum_k\delta_k>0$（约定 $\delta_k=0$ 的项取 $0$）。则
    
    $$\prod_{k}\Big(\frac{y_k}{\delta_k}\Big)^{\delta_k}\le\Big(\frac{1}{S}\sum_ky_k\Big)^{S};\qquad\text{等价地}\quad\sum_k\delta_k\log\frac{y_k}{\delta_k}\le S\log\Big(\frac{1}{S}\sum_ky_k\Big).$$

??? note "证明"
    **要证**：上述乘形式不等式对一切 $y_k>0$、$\delta_k\ge0$、$S>0$ 成立，且与对数形式等价。
    **已知**：加权 AM–GM——对 $w_k\ge0$、$\sum_kw_k=1$ 与 $u_k>0$ 有 $\prod_ku_k^{w_k}\le\sum_kw_ku_k$；指数与对数的单调性。
    **第一步（归一化后套 AM–GM）**：取 $w_k=\delta_k/S$，则 $\sum_kw_k=1$；把 $u_k=y_k/\delta_k$ 代入，得 $\prod_k(y_k/\delta_k)^{\delta_k/S}\le\sum_k\frac{\delta_k}{S}\cdot\frac{y_k}{\delta_k}=\frac{1}{S}\sum_ky_k$。
    **第二步（两边取 $S$ 次方）**：上式两边为正，取 $S$ 次方得乘形式；两边再取 $\log$ 即得对数形式。
    **结论**：两种写法等价，不等式成立。$\square$

!!! abstract "定理 5.1（GP 的拉格朗日松弛下界）"
    设 $\boldsymbol x\succ0$ 是定义 2.1 中 GP 的可行点。取 $\delta_{0k}\ge0$ 且 $\sum_{k=1}^{K_0}\delta_{0k}=1$，取 $\delta_{ik}\ge0$ 并记 $\lambda_i=\sum_{k=1}^{K_i}\delta_{ik}\ge0$（$\lambda_i=0$ 表示该约束不带权重，下式中对应的乘积按 $1$ 计）。若**平衡条件**
    
    $$\sum_{k=1}^{K_0}\delta_{0k}\boldsymbol a_{0k}+\sum_{i=1}^{m}\sum_{k=1}^{K_i}\delta_{ik}\boldsymbol a_{ik}=\boldsymbol 0$$
    
    成立，则
    
    $$f_0(\boldsymbol x)\ \ge\ \prod_{k=1}^{K_0}\Big(\frac{c_{0k}}{\delta_{0k}}\Big)^{\delta_{0k}}\ \prod_{i=1}^{m}\prod_{k=1}^{K_i}\Big(\frac{\lambda_ic_{ik}}{\delta_{ik}}\Big)^{\delta_{ik}}.$$
    
    右端与 $\boldsymbol x$ 无关，故它是 $f_0^{\star}$ 的下界；在平衡条件下对 $\delta$ 取最大，就是 GP 的**拉格朗日松弛**对偶问题：约束是线性的，目标是对数凹的。

??? note "证明"
    **要证**：在平衡条件下，对 GP 的每个可行点 $\boldsymbol x$，$f_0(\boldsymbol x)$ 不小于右端那个只含 $\delta$ 的乘积。
    **已知**：命题 5.1；$\boldsymbol x$ 可行即 $f_i(\boldsymbol x)\le1$ 且 $f_i(\boldsymbol x)>0$（$i=1,\dots,m$）。
    **第一步（目标项，$S=1$）**：取 $y_k=c_{0k}\boldsymbol x^{\boldsymbol a_{0k}}$，由命题 5.1（$S=\sum_k\delta_{0k}=1$）得
    
    $$f_0(\boldsymbol x)=\sum_ky_k\ \ge\ \prod_k\Big(\frac{c_{0k}}{\delta_{0k}}\Big)^{\delta_{0k}}\boldsymbol x^{\sum_k\delta_{0k}\boldsymbol a_{0k}}.$$
    
    **第二步（约束项，$S=\lambda_i$）**：对第 $i$ 条正项式约束取 $y_k=c_{ik}\boldsymbol x^{\boldsymbol a_{ik}}$，命题 5.1 两边乘 $\lambda_i^{\lambda_i}$ 得
    
    $$\prod_{k=1}^{K_i}\Big(\frac{\lambda_ic_{ik}}{\delta_{ik}}\Big)^{\delta_{ik}}\boldsymbol x^{\sum_k\delta_{ik}\boldsymbol a_{ik}}\le f_i(\boldsymbol x)^{\lambda_i}.$$
    
    **第三步（相加变相乘，用可行性收尾）**：由 $f_i\le1$ 与 $\lambda_i\ge0$ 得 $f_i^{-\lambda_i}\ge1$，于是
    
    $$f_0=f_0\prod_if_i^{\lambda_i}\prod_if_i^{-\lambda_i}\ \ge\ f_0\prod_if_i^{\lambda_i}\ \ge\ \Big[\prod_k\Big(\frac{c_{0k}}{\delta_{0k}}\Big)^{\delta_{0k}}\Big]\Big[\prod_{i,k}\Big(\frac{\lambda_ic_{ik}}{\delta_{ik}}\Big)^{\delta_{ik}}\Big]\boldsymbol x^{\sum_k\delta_{0k}\boldsymbol a_{0k}+\sum_i\sum_k\delta_{ik}\boldsymbol a_{ik}},$$
    
    最后那个 $\boldsymbol x$ 的指数向量正是平衡条件里的向量，故它等于 $\boldsymbol 0$，$\boldsymbol x$ 的因子消失。
    **结论**：$f_0(\boldsymbol x)$ 不小于只含 $\delta$ 的乘积，故对任意满足平衡条件的 $\delta$ 都是 $f_0^{\star}$ 的下界。$\square$

这个下界在无约束时是紧的，且取等的权重有明确含义——就是各项在目标值中的份额。

!!! abstract "命题 5.2（无约束 GP 的对偶无间隙）"
    设无约束 GP $\min_{\boldsymbol x\succ0}f_0(\boldsymbol x)$ 在内点 $\boldsymbol x^{\star}\succ0$ 处取到最优，且 $f_0$ 在 $\boldsymbol x^{\star}$ 可微。取项权重 $\delta_k=c_{0k}x^{\star\boldsymbol a_{0k}}/f_0(\boldsymbol x^{\star})$，则 $\delta$ 落在单纯形上、满足平衡条件，且定理 5.1 的下界取等号：$\prod_k(c_{0k}/\delta_k)^{\delta_k}=f_0(\boldsymbol x^{\star})$。

??? note "证明"
    **要证**：该 $\delta$ 满足 $\sum_k\delta_k=1$、平衡条件 $\sum_k\delta_k\boldsymbol a_{0k}=\boldsymbol 0$，并使下界等于 $f_0(\boldsymbol x^{\star})$。
    **已知**：$f_0(\boldsymbol x^{\star})=\sum_kc_{0k}x^{\star\boldsymbol a_{0k}}$ 且各项为正；$\boldsymbol x^{\star}$ 是内点最优解，故 $\nabla f_0(\boldsymbol x^{\star})=\boldsymbol 0$；$\partial\boldsymbol x^{\boldsymbol a}/\partial x_i=a_ix^{\boldsymbol a}/x_i$。
    **第一步（在单纯形上）**：$\sum_k\delta_k=\sum_kc_{0k}x^{\star\boldsymbol a_{0k}}/f_0(\boldsymbol x^{\star})=f_0(\boldsymbol x^{\star})/f_0(\boldsymbol x^{\star})=1$，且 $\delta_k\ge0$。
    **第二步（平衡条件即一阶最优性条件）**：$\nabla f_0(\boldsymbol x^{\star})=\boldsymbol 0$ 的第 $i$ 个分量是 $\sum_kc_{0k}a_{ik}x^{\star\boldsymbol a_{0k}}/x_i^{\star}=0$，乘以 $x_i^{\star}$、再除以 $f_0(\boldsymbol x^{\star})$，得 $\sum_k\delta_ka_{ik}=0$，即平衡条件成立。
    **第三步（代入下界）**：由第一步的定义 $c_{0k}/\delta_k=f_0(\boldsymbol x^{\star})x^{\star-\boldsymbol a_{0k}}$，故
    
    $$\prod_k\Big(\frac{c_{0k}}{\delta_k}\Big)^{\delta_k}=f_0(\boldsymbol x^{\star})^{\sum_k\delta_k}\cdot\boldsymbol x^{\star-\sum_k\delta_k\boldsymbol a_{0k}}=f_0(\boldsymbol x^{\star})\cdot1.$$
    
    **结论**：下界等于原问题最优值，对偶间隙为零；$\delta_k$ 就是第 $k$ 项在最优目标值里占的份额。$\square$

有约束时同样的取法给出的是「按份额加权」的下界而不是等式，这正是经典 GP 对偶（Duffin–Peterson–Zener）与 Slater 条件讨论的接口；本页只保留无约束这一干净情形。

## 例题

!!! example "例 1（Frobenius 范数下的对角缩放）"
    设 $M\in\mathbb{R}^{n\times n}$，用正对角阵 $D=\operatorname{diag}(d)$ 做坐标缩放，希望 $DMD^{-1}$ 尽量小。按 Frobenius 范数计算，$(DMD^{-1})_{ij}=M_{ij}d_i/d_j$，故目标为
    
    $$\|DMD^{-1}\|_F^2=\sum_{i,j=1}^{n}M_{ij}^2\frac{d_i^2}{d_j^2},$$
    
    它是 $d$ 的正项式（$n^2$ 项，指数向量为 $2(\boldsymbol e_i-\boldsymbol e_j)$，$b_{ij}=\log M_{ij}^2$），故「选缩放使范数最小」是一个无约束 GP。令 $y_i=\log d_i$，凸形式是 $\min_{\boldsymbol y}\log\sum_{i,j}e^{2(y_i-y_j)+\log M_{ij}^2}$：变量只有 $n$ 个，项有 $n^2$ 个。注意指数成对出现 $\pm2(\boldsymbol e_i-\boldsymbol e_j)$，这解释了目标在 $d\mapsto td$ 下不变——整体缩放不改变 $DMD^{-1}$，故问题的最优解本质上只取决于 $n-1$ 个自由度。

!!! example "例 2（用对偶下界手算 $\min_{x>0}(x+x^{-1})$）"
    目标 $f_0=x+x^{-1}$ 有两项：$c_1=c_2=1$，$a_1=1$，$a_2=-1$。取单纯形上的 $\delta$，平衡条件为 $\delta_1-\delta_2=0$，联立 $\delta_1+\delta_2=1$ 得 $\delta=(1/2,1/2)$，这是唯一的平衡权重。定理 5.1 于是断言
    
    $$f_0(x)\ \ge\ \Big(\frac{1}{1/2}\Big)^{1/2}\Big(\frac{1}{1/2}\Big)^{1/2}=2,$$
    
    即最优值不小于 $2$。而 $x=1$ 时 $f_0=2$，故最优值恰为 $2$，对偶间隙为零：命题 5.2 中的权重 $\delta_k=c_kx^{\star a_k}/f_0(x^{\star})$ 在 $x^{\star}=1$ 处正是 $(1/2,1/2)$，两项各占一半。若把目标换成 $x+2x^{-1}$，同一套计算给出下界 $2\sqrt{2}\approx2.828$（$\delta=(1/2,1/2)$），而 $x=\sqrt2$ 处取到该值，可见平衡权重与最优解互相决定。

## 习题

1. 用命题 2.1 把 $\max\ x/y$ 受 $2\le x\le3$、$x^2+3y/z\le\sqrt{y}$、$x/y=z^2$ 约束的问题化为定义 2.1 的标准 GP，写出目标、每条约束的形式，并数出凸形式的变量个数与项数。

2. 证明正项式 $f(\boldsymbol x)=x/y$ 在 $\mathbb{R}^2_{++}$ 上非凸（算出 Hessian 并说明其不定），据此解释：为什么 GP 的目标一般非凸，而对数变换之后的 $\log f$ 却是凸的。

3. 设 $f_0(\boldsymbol x)=c_1x^{a_1}+c_2x^{a_2}$（$x>0$，$a_1>0>a_2$）。写出它的对偶问题（即对 $\delta$ 的最大化），解出平衡权重 $\delta$，并用命题 5.2 验证下界与原始最优值相等。

??? note "习题答案"
    1. 目标改为最小化 $x^{-1}y$；$2\le x\le3$ 拆成 $2x^{-1}\le1$ 与 $x/3\le1$；$x^2+3y/z\le\sqrt y$ 两边除以 $\sqrt y$ 得 $x^2y^{-1/2}+3y^{1/2}z^{-1}\le1$（正项式 $\le1$）；$x/y=z^2$ 化为 $xy^{-1}z^{-2}=1$（单项式等式）。凸形式有 $3$ 个变量，目标 $1$ 项、不等式共 $3$ 条（项数 $1$、$1$、$2$）、等式 $1$ 条。
    2. $\partial^2f/\partial x^2=0$，$\partial^2f/\partial x\partial y=-1/y^2$，$\partial^2f/\partial y^2=2x/y^3$，Hessian 行列式为 $-1/y^4<0$，故不定，$f$ 非凸。而 $\log f(\boldsymbol y)=\log(e^{y_1-y_2})$ 是仿射函数，凸性来自「取对数」这一步而非函数本身。
    3. 单纯形 $\delta_1+\delta_2=1$，平衡条件 $\delta_1a_1+\delta_2a_2=0$ 给出 $\delta_1=-a_2/(a_1-a_2)$、$\delta_2=a_1/(a_1-a_2)$，下界为 $\prod_k(c_k/\delta_k)^{\delta_k}$，它等于 $f_0(x^{\star})$，其中 $x^{\star}=\big(-c_2a_2/(c_1a_1)\big)^{1/(a_1-a_2)}$；由命题 5.2 无间隙。

## 相关页面

- [凸函数](convex-functions.md)：log-sum-exp 的凸性与复合保凸规则，定理 3.1 第二步用的 Hölder 论证在那里也有；
- [机器学习与最优化](intro.md)：问题分类与「凸松弛」的代价，第 4 节的松弛间隙概念与该页第 2 节的秩松弛、hinge 代理对照阅读；
- [对偶理论](duality.md)：Lagrange 对偶、弱对偶与 Slater 条件，第 5 节的下界放回这个框架就是弱对偶；
- [凸优化建模](boyd-modeling.md)：LP/QP/SOCP/SDP 的建模范式，命题 4.2 说 GP 在这条层级里如何接住 LP；
- [增广拉格朗日函数法](alm.md)：把约束放松成罚项的近似路线，与第 5 节不用罚项的精确对偶互为参照。

## 教材出处

教材：*Convex Optimization*（Boyd & Vandenberghe，Cambridge University Press, 2004），第 4 章「Convex optimization problems」§4.5「Geometric programming」，PDF p.174–181。本页定义 1.1–2.1 与定理 3.1 对应 p.174–177（单项式与正项式、GP 标准形式、对数变换与凸形式），命题 4.2 对应 p.177 的「全部项都是单项式时凸形式退化为 LP」一句，例 1 对应 p.177 的 Frobenius 范数对角缩放，同节 p.178–179 的悬臂梁设计与 p.179–181 用 Perron–Frobenius 定理把谱半径极小化写成 GP 是其余两个例子，例 2 的对偶手算则对应本页定理 5.1 与命题 5.2（教材未收此例）；选址与布局中的应用见第 8 章「Geometric problems」§8.8.3，PDF p.458–459。

