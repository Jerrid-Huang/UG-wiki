# 交替方向乘子法

增广拉格朗日函数法把约束违反度写进乘子与二次罚项，但它每步要联合极小化所有原始变量；当目标本身是两项之和、二次罚项又把两块耦合起来时，这个联合子问题往往不可分。交替方向乘子法（alternating direction method of multipliers，ADMM）把这一次联合极小拆成两次交替的单块极小：固定一块、只优化另一块，因此每一步都退化成一次邻近算子计算或一个线性方程组。代价是失去 ALM 的单调性论证，需要用残差与 Lyapunov 函数重新建立收敛性。本页给出两块问题的 ADMM 格式与缩放形式、残差与停止准则、常见变形，以 LASSO 为例演示其应用，并通过 Douglas–Rachford 分裂说明 ADMM 的来源。

!!! tip "前置与后续"
    前置：[增广拉格朗日函数法](./alm.md) 中的增广拉格朗日函数与乘子更新，[对偶理论](./duality.md) 中的 Slater 条件与 KKT 条件，[凸集与投影](./convex-sets.md) 中的投影算子，以及 [梯度类方法与加速](./gradient-accelerated.md) 中的邻近算子。后续：[对偶算法](./dual-algorithms.md) 给出从对偶侧出发的分裂方法；子问题中的线性方程组由 [最小二乘](../math/numerical-linear-algebra/least-squares.md) 的正规方程视角处理。

## 1. 从增广拉格朗日到 ADMM

本页讨论**两块可分**的等式约束凸问题

$$\min_{x_1,x_2}\ f_1(x_1)+f_2(x_2)\quad\text{s.t.}\quad A_1x_1+A_2x_2=b, \tag{1}$$

其中 $f_i:\mathbb{R}^{n_i}\to\mathbb{R}\cup\{+\infty\}$ 是闭凸真函数（可以不光滑），$A_i\in\mathbb{R}^{m\times n_i}$，$b\in\mathbb{R}^m$。变量分裂的意义在于把“数据拟合项”与“正则项”分到两块：$f_1$ 光滑而 $f_2$ 非光滑时，两者所需的解法完全不同。

!!! abstract "定义 1.1（增广拉格朗日函数）"
    设罚因子 $\rho>0$、乘子 $y\in\mathbb{R}^m$，称

    $$L_\rho(x_1,x_2,y)=f_1(x_1)+f_2(x_2)+y^\top(A_1x_1+A_2x_2-b)+\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|_2^2 \tag{2}$$

    为问题 (1) 的**增广拉格朗日函数**。它与普通拉格朗日函数只差二次罚项；对等式约束问题，加入罚项不改变极小点，只改变子问题的条件数。

增广拉格朗日函数法的更新是“联合极小 + 乘子上升”：

$$(x_1^{k+1},x_2^{k+1})=\arg\min_{x_1,x_2}L_\rho(x_1,x_2,y^k),\qquad y^{k+1}=y^k+\tau\rho\,(A_1x_1^{k+1}+A_2x_2^{k+1}-b), \tag{3}$$

其中 $\tau$ 为步长。困难在于 (2) 中的二次项 $\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|^2$ 把两块耦合在一起，只有当 $A_1^\top A_2=0$ 时联合子问题才自动分离；而一般情形下联合求极小与直接解原问题一样难。

ADMM 的思路是：既然联合极小难，就轮流固定一块、只极小化另一块——这正是 Gauss–Seidel 式的做法。

!!! abstract "定义 1.2（交替方向乘子法）"
    给定初始点 $x_2^0$ 与乘子 $y^0$。对 $k=0,1,2,\dots$ 依次计算

    $$x_1^{k+1}=\arg\min_{x_1}L_\rho(x_1,x_2^k,y^k),\qquad x_2^{k+1}=\arg\min_{x_2}L_\rho(x_1^{k+1},x_2,y^k), \tag{4}$$

    $$y^{k+1}=y^k+\tau\rho\,(A_1x_1^{k+1}+A_2x_2^{k+1}-b), \tag{5}$$

    其中 $\rho>0$ 为罚因子，步长 $\tau$ 通常取值于 $(0,(1+\sqrt5)/2)$。

与 (3) 的唯一差别是 $x_2$ 步用的是刚算出的 $x_1^{k+1}$ 而不是 $x_1^{k}$。这个“用新信息”的细节让两个子问题各自只含一块变量，代价是 (3) 作为整体极小不再成立，收敛性必须另行论证。

## 2. ADMM 迭代格式

### 2.1 三个子问题

把 (4)(5) 写开，$x_1$ 步是“光滑项 + 线性项 + 二次项”的极小：

$$x_1^{k+1}=\arg\min_{x_1}\Big\{f_1(x_1)+(y^k)^\top A_1x_1+\frac{\rho}{2}\|A_1x_1+A_2x_2^k-b\|_2^2\Big\}, \tag{6}$$

$$x_2^{k+1}=\arg\min_{x_2}\Big\{f_2(x_2)+(y^k)^\top A_2x_2+\frac{\rho}{2}\|A_1x_1^{k+1}+A_2x_2-b\|_2^2\Big\}. \tag{7}$$

两式的共同结构是 $f_i$ 加一个关于 $A_ix_i$ 的二次函数。当 $f_i$ 非光滑时它写成邻近算子，当 $f_i$ 是二次函数时它写成线性方程组；若 $A_i=I$，则第一块就是对 $f_1$ 的邻近算子。

### 2.2 缩放形式

记缩放乘子 $u=y/\rho$，可以把乘子与罚项合并成一个完整的平方，这是实践中更常用的写法。

!!! abstract "命题 2.1（缩放形式）"
    设 $u=y/\rho$，$w=A_1x_1+A_2x_2-b$，$w^{k+1}=A_1x_1^{k+1}+A_2x_2^{k+1}-b$。则

    $$L_\rho(x_1,x_2,y)=f_1(x_1)+f_2(x_2)+\frac{\rho}{2}\|w+u\|_2^2-\frac{\rho}{2}\|u\|_2^2,$$

    且当 $\tau=1$ 时 ADMM 迭代 (4)(5) 等价于

    $$x_1^{k+1}=\arg\min_{x_1}\Big\{f_1(x_1)+\frac{\rho}{2}\|A_1x_1+A_2x_2^k-b+u^k\|_2^2\Big\},\qquad x_2^{k+1}=\arg\min_{x_2}\Big\{f_2(x_2)+\frac{\rho}{2}\|A_1x_1^{k+1}+A_2x_2-b+u^k\|_2^2\Big\},$$

    $$u^{k+1}=u^k+w^{k+1},\qquad y^k=\rho u^k.$$

??? note "推导"
    **目标**：把 $y^\top w+\frac{\rho}{2}\|w\|^2$ 配成关于 $w+u$ 的完整平方，并由此读出缩放形式的三步。

    由恒等式

    $$\frac{\rho}{2}\|w+u\|_2^2=\frac{\rho}{2}\|w\|_2^2+y^\top w+\frac{1}{2\rho}\|y\|_2^2,$$

    移项即得 $y^\top w+\frac{\rho}{2}\|w\|^2=\frac{\rho}{2}\|w+u\|^2-\frac{\rho}{2}\|u\|^2$，这就是 $L_\rho$ 的缩放写法。由于末项 $-\frac{\rho}{2}\|u^k\|^2$ 与 $(x_1,x_2)$ 无关，(6)(7) 的极小点分别等于上面两式给出的极小点；再把 $y^{k+1}=y^k+\rho\,w^{k+1}$ 两边除以 $\rho$，得 $u^{k+1}=u^k+w^{k+1}$。

    **结论**：$L_\rho$ 的乘子项被吸收进平方，$\tau=1$ 时 ADMM 变为“两次带偏置 $u^k$ 的极小 + 累加残差”，且 $y^k=\rho u^k$。$\square$

缩放形式的好处是：$u^k$ 就是“原始残差的累积量”，$u^{k+1}=u^k+r^{k+1}$，停止判据与乘子尺度无关，程序里也不容易被 $\rho$ 的量纲干扰。

### 2.3 与 ALM、Douglas–Rachford 的关系

三个算法是同一族方法的不同拆法。ALM 每步做一次**联合**极小，等价于在对偶问题上做一步邻近点算法；ADMM 把这次联合极小换成 Gauss–Seidel 式的两次单块极小，因而每步更便宜、但失去联合极小的单调性；Douglas–Rachford 分裂是对偶侧视角，在对偶问题上做 DR 迭代就逐字得到原问题的 ADMM（第 6 节给出等价性证明）。因此 ADMM 的收敛理论、收敛率都可以由 DR 的非扩张性推出，这也是本页收敛性一节只保留结论的原因。

## 3. 收敛性

### 3.1 残差与单步最优性

记原始残差与对偶残差为

$$r^k=A_1x_1^k+A_2x_2^k-b,\qquad s^k=A_1^\top A_2\,(x_2^{k-1}-x_2^k). \tag{8}$$

$r^k$ 度量原始可行性 $A_1x_1^*+A_2x_2^*=b$ 被违反了多少；$s^k$ 度量子问题的解与真实 KKT 条件差多少。下面的命题说明这两个量正好是 ADMM 单步迭代偏离 KKT 条件的全部来源。

!!! abstract "命题 3.1（单步迭代的近似 KKT 条件）"
    设 $\tau=1$，且 (6)(7) 的子问题均被精确求解。则对每个 $k\ge1$，ADMM 的迭代点满足

    $$0\in\partial f_2(x_2^k)+A_2^\top y^k,\qquad 0\in\partial f_1(x_1^k)+A_1^\top\big(y^k+\rho A_2(x_2^{k-1}-x_2^k)\big).$$

??? note "证明"
    **要证**：$x_2^k$ 精确满足第二块的 KKT 条件 $0\in\partial f_2(x_2^k)+A_2^\top y^k$，而 $x_1^k$ 只差一项 $\rho A_1^\top A_2(x_2^{k-1}-x_2^k)$。

    由 $x_2^k$ 是 (7) 的极小点，一阶条件为

    $$0\in\partial f_2(x_2^k)+A_2^\top\big[y^{k-1}+\rho(A_1x_1^k+A_2x_2^k-b)\big].$$

    当 $\tau=1$ 时 (5) 说明方括号内的表达式恰为 $y^k$，故第一式成立。再由 $x_1^k$ 是 (6) 的极小点，

    $$0\in\partial f_1(x_1^k)+A_1^\top\big[\rho(A_1x_1^k+A_2x_2^{k-1}-b)+y^{k-1}\big].$$

    又由 (5) 取 $\tau=1$ 有 $y^k=y^{k-1}+\rho(A_1x_1^k+A_2x_2^k-b)$，移项得 $y^{k-1}=y^k-\rho(A_1x_1^k+A_2x_2^k-b)$；代入方括号得 $y^k-\rho(A_1x_1^k+A_2x_2^k-b)+\rho(A_1x_1^k+A_2x_2^{k-1}-b)=y^k+\rho A_2(x_2^{k-1}-x_2^k)$，第二式成立。对比 KKT 条件 $0\in\partial f_1(x_1^*)+A_1^\top y^*$ 可见多出的项正是 $\rho A_1^\top A_2(x_2^{k-1}-x_2^k)$。

    **结论**：两个子问题的精确性使 $x_2$ 块的条件自动成立，$x_1$ 块的条件只差 $\rho s^k$，故只需检测 $r^k$ 与 $s^k$ 是否同时趋于零。$\square$

### 3.2 收敛假设与收敛定理

!!! abstract "假设 3.1（ADMM 的基本假设）"
    (i) $f_1,f_2$ 为闭凸真函数，每个 ADMM 子问题存在唯一解；(ii) 问题 (1) 的原始解集非空；(iii) Slater 条件成立，因而 KKT 条件是最优性的充要条件。

约束是线性的，Slater 条件自动成立（只要 (1) 可行），所以 (iii) 实际上不需要额外检查；真正起作用的是 (i) 的唯一性与下面的列满秩条件。

!!! abstract "定理 3.1（ADMM 的收敛性）"
    在假设 3.1 下，进一步设 $A_1,A_2$ 列满秩。若步长 $\tau\in(0,(1+\sqrt5)/2)$，则由 (4)(5) 生成的序列 $\{(x_1^k,x_2^k,y^k)\}$ 收敛到问题 (1) 的一个 KKT 对。

??? note "证明"
    **要证**：在列满秩与 $\tau<(1+\sqrt5)/2$ 下，迭代序列收敛到某个 KKT 对 $(x_1^*,x_2^*,y^*)$。

    设 $(x_1^*,x_2^*,y^*)$ 是一个 KKT 对，记误差 $e_1^k=x_1^k-x_1^*$、$e_2^k=x_2^k-x_2^*$、$e_y^k=y^k-y^*$，并取 Lyapunov 函数

    $$\Phi_k=\frac{1}{\tau\rho}\|e_y^k\|^2+\rho\|A_2e_2^k\|^2+\max(1-\tau,1-\tau^{-1})\,\rho\,\|A_1e_1^k+A_2e_2^k\|^2.$$

    把命题 3.1 的两个包含式与 KKT 条件相减，代入 $u^k=-A_1^\top\big[y^k+(1-\tau)\rho(A_1e_1^k+A_2e_2^k)+\rho A_2(x_2^{k-1}-x_2^k)\big]$、$v^k=-A_2^\top\big[y^k+(1-\tau)\rho(A_1e_1^k+A_2e_2^k)\big]$，逐项配方即得讲义第 10 讲的 (18) 式：

    $$\Phi_k-\Phi_{k+1}\ \ge\ \min(\tau,1+\tau-\tau^2)\,\rho\,\|A_2(x_2^k-x_2^{k+1})\|^2+\min(1,1+\tau^{-1}-\tau)\,\rho\,\|A_1e_1^{k+1}+A_2e_2^{k+1}\|^2.$$

    注意 $1+\tau-\tau^2>0$ 与 $1+\tau^{-1}-\tau>0$ 都等价于 $\tau<(1+\sqrt5)/2$，故右端非负：$\Phi_k$ 单调不增且非负，从而 $\Phi_k\to\Phi_\infty$，右端两个和式可和并趋于零。于是 $A_2(x_2^k-x_2^{k+1})\to0$，由 $A_2$ 列满秩得 $x_2^k-x_2^{k+1}\to0$；同时 $\|e_y^k\|$ 有界、$A_1e_1^k+A_2e_2^k\to0$，再由 $A_1,A_2$ 列满秩得 $e_1^k$、$e_2^k$ 有界。任一聚点 $(\hat x_1,\hat x_2,\hat y)$ 使命题 3.1 的两个包含式取极限，即为 KKT 对；而 $\Phi_k$ 的极限唯一确定了该聚点，故整个序列收敛。

    **结论**：$\{(x_1^k,x_2^k,y^k)\}$ 收敛到问题 (1) 的一个 KKT 对，从而 $r^k\to0$、$s^k\to0$。$\square$

!!! warning "多块情形没有收敛保证"
    把 (1) 推广到 $N\ge3$ 块、逐块更新（多块 ADMM）时，上面的 Lyapunov 论证失效，且存在反例表明迭代可以发散。三块以上必须改用其他分裂或对偶化技巧，这是 ADMM 与 ALM 的关键差别。

### 3.3 收敛率与停止准则

一般凸问题下 ADMM 只有遍历意义下的 $\mathcal{O}(1/k)$ 收敛率：$k$ 步平均的原始残差、对偶残差与目标值间隙都不超过 $C/k$；若某一块强凸且另一块梯度 Lipschitz，则可证明线性收敛。实用中不追究率，而用 (8) 的两个残差配阈值停机：

$$\|r^k\|\le\epsilon^{\mathrm{pri}},\qquad \|s^k\|\le\epsilon^{\mathrm{dual}}, \tag{9}$$

其中绝对–相对混合阈值 $\epsilon^{\mathrm{pri}}=\sqrt{m}\,\epsilon^{\mathrm{abs}}+\epsilon^{\mathrm{rel}}\max\{\|A_1x_1^k\|,\|A_2x_2^k\|,\|b\|\}$，$\epsilon^{\mathrm{dual}}$ 同理把 $\|b\|$ 换成 $\|A_1^\top y^k\|$。两个残差必须**同时**检查：只查 $r^k$ 会在对偶未收敛时误停（见例题 7.3）。

## 4. 常见变形与技巧

ADMM 的真正开销在子问题，因此所有技巧都在把子问题变简单。

!!! abstract "命题 4.1（线性化即一步近似点梯度）"
    记 $v^k=b-A_2x_2^k-y^k/\rho$，$\varphi(x_1)=f_1(x_1)+\frac{\rho}{2}\|A_1x_1-v^k\|^2$。若 $f_1$ 可微，则以 $\eta_k$ 为步长把 $\varphi$ 线性化并加邻近项的迭代等价于在 $\varphi$ 上做一步梯度下降；若 $f_1$ 不可微而只线性化二次项，则等价于做一步近似点梯度步。

??? note "推导"
    **目标**：把线性化后的极小问题化为 $x_1^{k+1}=x_1^k-\eta_k\nabla\varphi(x_1^k)$，并写出 $\nabla\varphi$ 的表达式。

    线性化把 (6) 换成

    $$x_1^{k+1}=\arg\min_{x_1}\Big\{\big(\nabla f_1(x_1^k)+\rho A_1^\top(A_1x_1^k-v^k)\big)^\top x_1+\frac{1}{2\eta_k}\|x_1-x_1^k\|_2^2\Big\}.$$

    目标函数关于 $x_1$ 是强凸二次函数，令梯度为零得 $x_1^{k+1}=x_1^k-\eta_k\big(\nabla f_1(x_1^k)+\rho A_1^\top(A_1x_1^k-v^k)\big)=x_1^k-\eta_k\nabla\varphi(x_1^k)$。把上式中的 $\nabla f_1(x_1^k)^\top x_1$ 换回 $f_1(x_1)$，即得只线性化二次项的版本，其解为 $x_1^{k+1}=\mathrm{prox}_{\eta_k f_1}\big(x_1^k-\eta_k\rho A_1^\top(A_1x_1^k-v^k)\big)$。

    **结论**：可微时是梯度步，不可微时是近似点梯度步。由于 $\frac{\rho}{2}\|A_1x_1-v^k\|^2$ 的梯度 Lipschitz 常数为 $\rho\|A_1\|_2^2$，步长取 $\eta_k\le1/(\rho\|A_1\|_2^2)$ 才能保证这一线性化迭代收敛。$\square$

其余常用技巧：

- **缓存分解**：若 $f_1(x_1)=\frac12\|Cx_1-d\|^2$，则 (6) 等价于线性方程组 $(C^\top C+\rho A_1^\top A_1)x_1=C^\top d+\rho A_1^\top v^k$。对系数阵做一次 Cholesky 分解并缓存，每步只解三角形方程组；$\rho$ 一改就得重新分解。
- **优化转移**：用易解矩阵 $D$ 近似 $A_1^\top A_1$，在子问题中加上 $\frac{\rho}{2}(x_1-x_1^k)^\top(D-A_1^\top A_1)(x_1-x_1^k)$。取 $D=\eta_k I/\rho$ 时退化为近似点梯度步，取 $D$ 为对角或三对角阵时子问题有快速解。
- **自适应罚因子**：$\rho$ 太大则 $\|r^k\|$ 降得快而 $\|s^k\|$ 降得慢，太小则相反。常用的调节规则是

$$\rho^{k+1}=\begin{cases}\gamma_p\rho^k, & \|r^k\|>\mu\|s^k\|,\\ \rho^k/\gamma_d, & \|s^k\|>\mu\|r^k\|,\\ \rho^k, & \text{其他},\end{cases} \tag{10}$$

  取 $\mu=10$、$\gamma_p=\gamma_d=2$ 可把两个残差保持在彼此的 $\mu$ 倍以内。注意 $\rho$ 一变，$u$ 与缓存的分解都需要相应处理。
- **多块 ADMM**：直接把 (4) 推广为 $x_1,x_2,\dots,x_N$ 的逐块更新，$N\ge3$ 时无收敛保证（见 3.2 节的警告）。

## 5. 应用举例：LASSO

!!! abstract "命题 5.1（$\ell_1$ 范数的邻近算子即软阈值）"
    设 $\lambda>0$，$v\in\mathbb{R}^n$。则 $\mathrm{prox}_{\lambda\|\cdot\|_1}(v)=\arg\min_z\big\{\lambda\|z\|_1+\frac12\|z-v\|_2^2\big\}$ 的分量形式为

    $$\big(\mathrm{prox}_{\lambda\|\cdot\|_1}(v)\big)_i=\operatorname{sign}(v_i)\max\{|v_i|-\lambda,0\},\qquad i=1,\dots,n.$$

??? note "推导"
    **目标**：把 $n$ 维问题拆成 $n$ 个一维问题解出闭式解。

    目标函数关于 $z$ 的各分量可分离，故逐分量求解 $\min_{z_i}\{\lambda|z_i|+\frac12(z_i-v_i)^2\}$。一阶条件 $0\in\lambda\,\partial|z_i|+z_i-v_i$ 给出：$z_i>0$ 时 $z_i=v_i-\lambda$（要求 $v_i>\lambda$），$z_i<0$ 时 $z_i=v_i+\lambda$（要求 $v_i<-\lambda$），$|v_i|\le\lambda$ 时 $z_i=0$。合写即 $z_i=\operatorname{sign}(v_i)\max\{|v_i|-\lambda,0\}$。

    **结论**：$\ell_1$ 的邻近算子是对称的软阈值算子，阈值取 $\lambda$，它把绝对值不超过 $\lambda$ 的分量精确压成零。$\square$

LASSO 问题 $\min_x\ \mu\|x\|_1+\frac12\|Ax-b\|_2^2$（$\mu>0$）引入分裂变量后成为 (1) 的特例：

$$\min_{x,z}\ \underbrace{\tfrac12\|Ax-b\|_2^2}_{f_1(x)}+\underbrace{\mu\|z\|_1}_{f_2(z)}\quad\text{s.t.}\quad x-z=0,$$

即 $A_1=I$、$A_2=-I$。取 $\tau=1$ 得

$$x^{k+1}=(A^\top A+\rho I)^{-1}(A^\top b+\rho z^k-y^k),\qquad z^{k+1}=\mathrm{prox}_{(\mu/\rho)\|\cdot\|_1}\big(x^{k+1}+y^k/\rho\big),\qquad y^{k+1}=y^k+\rho(x^{k+1}-z^{k+1}). \tag{11}$$

$x$ 步是一个岭回归问题（$\ell_2$ 平方正则化的最小二乘），因 $\rho>0$ 而 $A^\top A+\rho I$ 恒正定；$z$ 步是命题 5.1 的软阈值，两步都有闭式解。当 $m\ll n$ 时 $A^\top A$ 低秩，用 Sherman–Morrison–Woodbury 公式

$$(A^\top A+\rho I)^{-1}=\rho^{-1}I-\rho^{-1}A^\top(\rho I+AA^\top)^{-1}A \tag{12}$$

把 $\mathcal{O}(n^3)$ 的分解换成 $m\times m$ 的分解。也可以直接在**对偶问题** $\min\ b^\top y+\frac12\|y\|^2$ s.t. $\|A^\top y\|_\infty\le\mu$ 上做 ADMM：此时 $z$ 步是向无穷范数球 $\{\|z\|_\infty\le\mu\}$ 的欧几里得投影（分量截断到 $[-\mu,\mu]$），$y$ 步解 $(I+\rho AA^\top)y=A(x^k-\rho z^{k+1})-b$，只需 $\mathcal{O}(m^3)$ 的计算量，远小于原始形式的 $\mathcal{O}(n^3)$。这正是“在哪个空间做分裂”会显著影响效率的例子。

另一类常见结构是 **consensus 形式** $\min\sum_{i=1}^Nf_i(x_i)$ s.t. $x_i=z$：把局部变量与全局共识变量分开后，$x_i$ 步是对 $f_i$ 的邻近算子，$z$ 步只是求平均 $z^{k+1}=\frac1N\sum_i(x_i^{k+1}+u_i^{k+1})$，$u_i$ 步累加各自的偏离量。它把“多台机器各算一次邻近算子 + 一次平均”变成一次分布式迭代，是 ADMM 在联邦优化中流行的原因。

## 6. Douglas–Rachford 分裂

考虑复合问题 $\min_x\ g(x)+h(x)$，$g,h$ 闭凸。取 $t>0$，**Douglas–Rachford 迭代**为

$$x^k=\mathrm{prox}_{th}(z^{k-1}),\qquad y^k=\mathrm{prox}_{tg}(2x^k-z^{k-1}),\qquad z^k=z^{k-1}+y^k-x^k. \tag{13}$$

把它写成不动点迭代 $z^k=F(z^{k-1})$，其中

$$F(z)=z+\mathrm{prox}_{tg}\big(2\,\mathrm{prox}_{th}(z)-z\big)-\mathrm{prox}_{th}(z),\qquad G(z)=z-F(z). \tag{14}$$

$F$ 与 $G$ 都是固定非扩张的（即 $(F(z)-F(\hat z))^\top(z-\hat z)\ge\|F(z)-F(\hat z)\|^2$），这一点由 $\mathrm{prox}_{th}$、$\mathrm{prox}_{tg}$ 的固定非扩张性直接推出。于是松弛迭代 $z^k=(1-\rho_k)z^{k-1}+\rho_kF(z^{k-1})$ 在 $\rho_k\in[\rho_{\min},\rho_{\max}]\subset(0,2)$ 时收敛到 $F$ 的不动点 $z^*$，再由 $\mathrm{prox}_{th}$ 的连续性得 $x^k\to x^*=\mathrm{prox}_{th}(z^*)$ 是 $g+h$ 的极小点：若 $z$ 是 $F$ 的不动点，则 $\mathrm{prox}_{tg}(2x-z)=x=\mathrm{prox}_{th}(z)$ 给出 $x-z\in t\partial g(x)$、$z-x\in t\partial h(x)$，相加得 $0\in\partial(g+h)(x)$。

!!! abstract "定理 6.1（DR 与 ADMM 的等价性）"
    对两块问题 (1)，取其拉格朗日对偶 $\max_z\ -b^\top z-f_1^*(-A_1^\top z)-f_2^*(-A_2^\top z)$，并令 $g(z)=b^\top z+f_1^*(-A_1^\top z)$、$h(z)=f_2^*(-A_2^\top z)$。则以步长 $t=\rho$ 对 $g+h$ 做 DR 迭代（取自变量替换 $w=z-x$ 后的等价形式）与问题 (1) 的 ADMM 迭代逐项一致：DR 的 $x^k$ 即 ADMM 的乘子 $y^{k-1}$，且不变式 $w^k=-\rho A_2x_2^{k-1}$ 成立。

??? note "证明"
    **要证**：在 $x^k\leftrightarrow y^{k-1}$、$w^k=-\rho A_2x_2^{k-1}$ 的对应下，DR 的三步与 ADMM 的三步等价。

    DR 的等价形式（把 (13) 的 $z$ 与 $x$ 更新互换并令 $w=z-x$）是

    $$y^{k+1}=\mathrm{prox}_{tg}(x^k-w^k),\qquad x^{k+1}=\mathrm{prox}_{th}(y^{k+1}+w^k),\qquad w^{k+1}=w^k+y^{k+1}-x^{k+1}.$$

    第一式的最优性条件为 $0\in t\partial g(y^{k+1})-(x^k-w^k-y^{k+1})$。由 $\partial g(z)=b-A_1\partial f_1^*(-A_1^\top z)$ 知存在 $x_1^k\in\partial f_1^*(-A_1^\top y^{k+1})$ 使 $y^{k+1}=x^k-w^k+t(A_1x_1^k-b)$；把 $w^k=-\rho A_2x_2^{k-1}$ 代入，这正是 ADMM 的 $x_1$ 步 (6) 的最优性条件。第二式同理给出 $x^{k+1}=x^k+t(A_1x_1^k+A_2x_2^k-b)$，对应 $x_2$ 步 (7)。于是 $x^{k+1}$ 恰是乘子更新 (5)（$\tau=1$），而 $w^{k+1}=w^k+y^{k+1}-x^{k+1}=-\rho A_2x_2^k$ 恢复不变式，归纳即可。

    **结论**：DR 作用于对偶问题与 ADMM 作用于原问题给出同一组迭代点，故 ADMM 的收敛性可由 $F$ 的固定非扩张性与 DR 的松弛收敛定理继承。$\square$

这条等价性解释了两件事：其一，(2) 中的罚因子 $\rho$ 与 DR 的步长 $t$ 是同一个量；其二，ADMM 的收敛性证明本质上是在证 $F$ 的迭代收敛，因此(18) 式里出现的 $\tau$ 上界 $(1+\sqrt5)/2$ 与 DR 的松弛参数区间 $(0,2)$ 是同源的。

## 例题

!!! example "例题 7.1（LASSO 的一次 ADMM 迭代）"
    设 $A=(1\ \ 1)\in\mathbb{R}^{1\times2}$，$b=1$，$\mu=1$，$\rho=2$。取 $z^0=(0,0)$、$y^0=0$，完成 $k=0$ 一步迭代。

??? note "解答"
    先算 $x$ 步需要的矩阵。$A^\top A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$，故

    $$(A^\top A+\rho I)^{-1}=\begin{pmatrix}3&1\\1&3\end{pmatrix}^{-1}=\frac18\begin{pmatrix}3&-1\\-1&3\end{pmatrix}.$$

    代入 (11)，$A^\top b=(1,1)^\top$，$\rho z^0-y^0=0$，得 $x^1=\frac18\begin{pmatrix}3&-1\\-1&3\end{pmatrix}(1,1)^\top=(0.25,0.25)$。

    $z$ 步：$v=x^1+y^0/\rho=(0.25,0.25)$，阈值 $\mu/\rho=0.5$。由命题 5.1，两个分量都满足 $|v_i|\le0.5$，故 $z^1=(0,0)$。

    $y$ 步：$y^1=y^0+\rho(x^1-z^1)=2\cdot(0.25,0.25)=(0.5,0.5)$。

    于是 $r^1=x^1-z^1=(0.25,0.25)$，$\|r^1\|=0.354$；$s^1=\rho(z^1-z^0)=0$。注意 $x$ 仍在向 $0$ 收缩：该问题的最优解确为 $x^*=(0,0)$，因为 $\mu=1$ 已大到足以把两组分都压成零。

!!! example "例题 7.2（consensus 形式的一次迭代）"
    设 $N=2$，$f_1(x)=\frac12(x-3)^2$、$f_2(x)=\frac12(x+1)^2$，$\rho=1$。取 $z^0=0$、$u_1^0=u_2^0=0$，算两步。

??? note "解答"
    对二次函数 $f_i(x)=\frac12(x-a_i)^2$，$x_i$ 步的解为 $x_i=\frac{a_i+z^k-u_i^k}{2}$。

    $k=0$：$x_1^1=(3+0)/2=1.5$，$x_2^1=(-1+0)/2=-0.5$；$z^1=\frac12(1.5-0.5)=0.5$；$u_1^1=0+1.5-0.5=1$，$u_2^1=0-0.5-0.5=-1$。

    $k=1$：$x_1^2=(3+0.5-1)/2=1.25$，$x_2^2=(-1+0.5+1)/2=0.25$；$z^2=\frac12\big[(1.25+1)+(0.25-1)\big]=0.75$。

    序列 $z^1=0.5$、$z^2=0.75$ 正走向 $z^*=\bar a=1$，即两个二次函数极小点的平均——这正是 consensus 形式的解。也可看出 $u_1^k+u_2^k\equiv0$ 恒成立，因为两个 $u_i$ 的增量之和是 $\sum_i(x_i-z)=0$。

!!! example "例题 7.3（停止准则：为什么两个残差都要检查）"
    沿例题 7.1 的 $k=1$ 状态，取 $\epsilon^{\mathrm{pri}}=\epsilon^{\mathrm{dual}}=10^{-3}$，判断能否停机。

??? note "解答"
    由 (9)，$\|r^1\|=0.354\gg10^{-3}$，不满足原始可行性；而 $s^1=\rho(z^1-z^0)=0$ 已经“满足”对偶判据。原因是 $z^0=0$ 是初值，$z$ 的第一步还没有变化，对偶残差暂时为零，但这并不表示乘子已经收敛：$y^1=(0.5,0.5)$ 与最优乘子相差甚远。

    若只看 $s^k$ 就会在第一步误停。两个判据分别对应“$x$ 与 $z$ 重合”和“乘子不再变化”，缺一不可；一般还需配合最小迭代次数（如 $k\ge10$）与最大迭代次数。

## 习题

1. 写出用 ADMM 求解**基追踪**问题 $\min\|x\|_1$ s.t. $Ax=b$ 的完整迭代格式，并说明 $x$ 步为什么仍是线性方程组、$z$ 步是什么。
2. 验证 Sherman–Morrison–Woodbury 恒等式 (12)：把等式右端右乘 $A^\top A+\rho I$，直接乘开并化简。
3. 证明 $\mathrm{prox}_{th}$ 是固定非扩张的：设 $u=\mathrm{prox}_{th}(x)$、$v=\mathrm{prox}_{th}(y)$，用次梯度单调性证明 $(u-v)^\top(x-y)\ge\|u-v\|^2$，并由此推出 $\|\mathrm{prox}_{th}(x)-\mathrm{prox}_{th}(y)\|\le\|x-y\|$。

??? note "习题答案"
    **1.** 取 $\mathcal{C}=\{x:Ax=b\}$，把问题写成 $\min_{x,z}\ \|x\|_1+\iota_{\mathcal{C}}(z)$ s.t. $x-z=0$，即 (1) 中 $f_1=\|\cdot\|_1$、$f_2=\iota_{\mathcal{C}}$、$A_1=I$、$A_2=-I$、$b=0$。于是

    $$x^{k+1}=\mathrm{prox}_{\|\cdot\|_1/\rho}(z^k-y^k/\rho),\qquad z^{k+1}=P_{\mathcal{C}}(x^{k+1}+y^k/\rho),\qquad y^{k+1}=y^k+\rho(x^{k+1}-z^{k+1}).$$

    $x$ 步仍是软阈值（命题 5.1）；$z$ 步是向仿射集 $\mathcal{C}$ 的欧几里得投影 $P_{\mathcal{C}}(v)=v-A^\top(AA^\top)^{-1}(Av-b)$，它确实是一个线性方程组。若改取 $Ax=z$ 作为耦合约束，则 $x$ 步变成 $\arg\min\{\|x\|_1+\frac{\rho}{2}\|Ax-z^k+y^k/\rho\|^2\}$，一般没有闭式解，必须再线性化——**把哪一块作为分裂变量，决定了子问题是邻近算子还是线性方程组**。

    **2.** 右端右乘 $A^\top A+\rho I$：

    $$\big[\rho^{-1}I-\rho^{-1}A^\top(\rho I+AA^\top)^{-1}A\big](A^\top A+\rho I)=\rho^{-1}A^\top A+I-\rho^{-1}A^\top(\rho I+AA^\top)^{-1}(AA^\top A+\rho A).$$

    注意 $AA^\top A+\rho A=A(\rho I+A^\top A)$，而 $A^\top(\rho I+AA^\top)^{-1}A(\rho I+A^\top A)=A^\top(\rho I+AA^\top)^{-1}(\rho I+AA^\top)A=A^\top A$，故上式 $=\rho^{-1}A^\top A+I-\rho^{-1}A^\top A=I$，证毕。

    **3.** 由邻近算子的定义，$x-u\in t\partial h(u)$、$y-v\in t\partial h(v)$；由极大单调算子的单调性，$(x-u-y+v)^\top(u-v)\ge0$，即 $(u-v)^\top(x-y)\ge\|u-v\|^2$。再用 Cauchy–Schwarz：$\|u-v\|^2\le(x-y)^\top(u-v)\le\|x-y\|\cdot\|u-v\|$，$u\neq v$ 时约去 $\|u-v\|$ 得 $\|u-v\|\le\|x-y\|$。这同时给出固定非扩张与非扩张性，是定理 6.1 之后 DR 收敛论证的起点。

## 相关页面

- [增广拉格朗日函数法](./alm.md)：ADMM 的直接前身，本页第 1 节由它出发。
- [对偶算法](./dual-algorithms.md)：从对偶问题出发的近似点方法，与 ADMM 的对偶视角互补。
- [凸集与投影](./convex-sets.md)：投影算子与指示函数的邻近算子，是 consensus 与 LASSO 对偶形式的基本工具。
- [梯度类方法与加速](./gradient-accelerated.md)：邻近算子、近似点梯度步与收敛率，对应第 4 节的线性化技巧。
- [最小二乘](../math/numerical-linear-algebra/least-squares.md)：$x$ 步岭回归子问题的正规方程与分解方法。

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 10 讲「ADMM：交替方向乘子法」，PDF p.1–37。

对应的讲义小节（按讲授顺序）：增广拉格朗日函数法、交替方向乘子法、原问题最优性条件、ADMM 单步迭代最优性条件与两个残差；常见变形与技巧（线性化、缓存分解、优化转移、二次罚项系数的动态调节、多块 ADMM）；应用举例（LASSO 的原始形式与对偶形式）；Douglas–Rachford splitting 算法、等价形式、不动点刻画、松弛形式与 DR 迭代的收敛性分析；DR 与 ADMM 的等价性；ADMM 的收敛性分析（假设、记号、Lyapunov 下降引理、收敛定理与多块反例）。
