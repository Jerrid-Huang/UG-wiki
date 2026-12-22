# ADMM 的应用与变体

ADMM 的真正开销在子问题，因此所有技巧都在把子问题变简单。本页先给出“线性化”的两条出口：可微时退化成一步梯度下降，不可微时退化成一步近似点梯度步；再列出缓存分解、优化转移、自适应罚因子与多块更新四个常用手段。最后用 LASSO 与 consensus 两个结构把格式用足：前者两步都有闭式解，后者在多机上一次邻近算子加一次平均就完成一轮。

!!! tip "前置与后续"
    前置：[ADMM 的推导与迭代格式](admm-derivation.md) 的三步格式与缩放形式、[ADMM 的收敛性](admm-convergence.md) 的原始残差、对偶残差与停机判据、[梯度类方法与加速](gradient-accelerated.md) 的邻近算子与近似点梯度法、[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的投影算子。本页属于[交替方向乘子法](admm.md) 这一组，是这一组的出口页；下一步可读 [对偶算法](dual-algorithms.md) 与[最小二乘](../numerical-linear-algebra/least-squares.md)。

## 1. 线性化子问题：从梯度步到近似点梯度步

第一块子问题是

$$x_1^{k+1}=\arg\min_{x_1}\Big\{f_1(x_1)+(y^k)^\top A_1x_1+\frac{\rho}{2}\|A_1x_1+A_2x_2^k-b\|_2^2\Big\}, \tag{1}$$

当 $A_1$ 不是单位阵、也不是能被快速求解的结构时，(1) 只能靠迭代法求解，这与直接解原问题的代价相当。把二次项在 $x_1^k$ 处线性化、再加上一个邻近项，就把 (1) 换成一步显式更新。

!!! abstract "命题 1.1（线性化即一步近似点梯度）"
    记 $v^k=b-A_2x_2^k-y^k/\rho$，$\varphi(x_1)=f_1(x_1)+\frac{\rho}{2}\|A_1x_1-v^k\|^2$。若 $f_1$ 可微，则以 $\eta_k$ 为步长把 $\varphi$ 线性化并加邻近项的迭代等价于在 $\varphi$ 上做一步梯度下降；若 $f_1$ 不可微而只线性化二次项，则等价于做一步近似点梯度步。

??? note "推导"
    **目标**：把线性化后的极小问题化为 $x_1^{k+1}=x_1^k-\eta_k\nabla\varphi(x_1^k)$，写出 $\nabla\varphi$ 的表达式，并给出只线性化二次项时的近似点梯度形式。

    **已知**：$v^k=b-A_2x_2^k-y^k/\rho$，$\varphi(x_1)=f_1(x_1)+\frac{\rho}{2}\|A_1x_1-v^k\|_2^2$；$f_1$ 可微；(1) 是 $x_1$ 步的子问题。

    **第一步（验证 $v^k$ 的来历：把 (1) 配成 $\varphi$）。** 这一步说明命题里的 $v^k$ 不是凭空设的。先用 $v^k$ 的定义把 (1) 的二次项改写：$A_1x_1+A_2x_2^k-b=A_1x_1-v^k-y^k/\rho$，而

    $$\frac{\rho}{2}\big\|(A_1x_1-v^k)-y^k/\rho\big\|_2^2=\frac{\rho}{2}\|A_1x_1-v^k\|_2^2-(y^k)^\top(A_1x_1-v^k)+\frac{1}{2\rho}\|y^k\|_2^2,$$

    再与 (1) 的线性项 $(y^k)^\top A_1x_1$ 相加：$-(y^k)^\top A_1x_1$ 与 $+(y^k)^\top A_1x_1$ 相消，只剩 $\frac{\rho}{2}\|A_1x_1-v^k\|^2$ 与不含 $x_1$ 的常数，故 (1) 等价于 $\min\varphi$。

    **第二步（线性化 + 邻近项 = 梯度步）。** 把 $\varphi$ 在 $x_1^k$ 处线性化再加邻近项，目标为 $\big(\nabla f_1(x_1^k)+\rho A_1^\top(A_1x_1^k-v^k)\big)^\top x_1+\frac{1}{2\eta_k}\|x_1-x_1^k\|_2^2$；它是 $x_1$ 的强凸二次函数，梯度为零即得解 $x_1^{k+1}=x_1^k-\eta_k\big(\nabla f_1(x_1^k)+\rho A_1^\top(A_1x_1^k-v^k)\big)$，而括号正是 $\nabla\varphi(x_1^k)=\nabla f_1(x_1^k)+\rho A_1^\top(A_1x_1^k-v^k)$。这就是 $\varphi$ 上步长为 $\eta_k$ 的一步梯度下降。

    **第三步（只线性化二次项 = 近似点梯度）。** 若 $f_1$ 不可微，就只能保留 $f_1(x_1)$、只把二次项在 $x_1^k$ 处线性化：把上式的 $\nabla f_1(x_1^k)^\top x_1$ 换回 $f_1(x_1)$，目标变成 $f_1(x_1)+\frac{1}{2\eta_k}\big\|x_1-\big(x_1^k-\eta_k\rho A_1^\top(A_1x_1^k-v^k)\big)\big\|_2^2$（只差一个常数），故解为 $x_1^{k+1}=\mathrm{prox}_{\eta_kf_1}\big(x_1^k-\eta_k\rho A_1^\top(A_1x_1^k-v^k)\big)$。

    **结论**：可微时是梯度步，不可微时是近似点梯度步；又 $\frac{\rho}{2}\|A_1x_1-v^k\|^2$ 的梯度 $\rho A_1^\top(A_1x_1-v^k)$ 关于 $x_1$ 是 $\rho\|A_1\|_2^2$-Lipschitz 的，故步长取 $\eta_k\le1/(\rho\|A_1\|_2^2)$ 才能保证这一线性化迭代收敛。$\square$

## 2. 让子问题更便宜的其他技巧

- **缓存分解**：若 $f_1(x_1)=\frac12\|Cx_1-d\|^2$，则 (1) 等价于线性方程组 $(C^\top C+\rho A_1^\top A_1)x_1=C^\top d+\rho A_1^\top v^k$。对系数阵做一次 Cholesky 分解并缓存，每步只解三角形方程组；$\rho$ 一改就得重新分解。
- **优化转移**：用易解矩阵 $D$ 近似 $A_1^\top A_1$，在子问题中加上 $\frac{\rho}{2}(x_1-x_1^k)^\top(D-A_1^\top A_1)(x_1-x_1^k)$。取 $D=\eta_k I/\rho$ 时退化为近似点梯度步，取 $D$ 为对角或三对角阵时子问题有快速解。
- **自适应罚因子**：$\rho$ 太大则 $\|r^k\|$ 降得快而 $\|s^k\|$ 降得慢，太小则相反。常用的调节规则是

$$\rho^{k+1}=\begin{cases}\gamma_p\rho^k, & \|r^k\|>\mu\|s^k\|,\\ \rho^k/\gamma_d, & \|s^k\|>\mu\|r^k\|,\\ \rho^k, & \text{其他},\end{cases} \tag{2}$$

  取 $\mu=10$、$\gamma_p=\gamma_d=2$ 可把两个残差保持在彼此的 $\mu$ 倍以内。注意 $\rho$ 一变，$u$ 与缓存的分解都需要相应处理。
- **多块 ADMM**：直接把 (1) 那样的分块极小推广为 $x_1,x_2,\dots,x_N$ 的逐块更新，$N\ge3$ 时没有收敛保证，见 [ADMM 的收敛性](admm-convergence.md) 的多块警告。

## 3. LASSO：两步都有闭式解

!!! abstract "命题 3.1（$\ell_1$ 范数的邻近算子即软阈值）"
    设 $\lambda>0$，$v\in\mathbb{R}^n$。则 $\mathrm{prox}_{\lambda\|\cdot\|_1}(v)=\arg\min_z\big\{\lambda\|z\|_1+\frac12\|z-v\|_2^2\big\}$ 的分量形式为

    $$\big(\mathrm{prox}_{\lambda\|\cdot\|_1}(v)\big)_i=\operatorname{sign}(v_i)\max\{|v_i|-\lambda,0\},\qquad i=1,\dots,n.$$

??? note "推导"
    **目标**：把 $n$ 维问题拆成 $n$ 个一维问题，解出 $\mathrm{prox}_{\lambda\|\cdot\|_1}$ 的闭式分量形式。

    **已知**：$\lambda>0$；目标 $\lambda\|z\|_1+\frac12\|z-v\|_2^2$ 关于 $z$ 可分且严格凸，故极小点唯一、可逐分量求；$\partial|t|=\{1\}$（$t>0$）、$\{-1\}$（$t<0$）、$[-1,1]$（$t=0$）。

    **第一步（可分性把问题降维）。** 两个求和都逐分量，$\arg\min$ 的每个分量各自解 $\min_{z_i}\{\lambda|z_i|+\frac12(z_i-v_i)^2\}$；严格凸保证每个一维问题至多一个解，故拼起来就是原问题的解。

    **第二步（一阶条件的三种情形）。** 一阶条件 $0\in\lambda\partial|z_i|+z_i-v_i$。若 $z_i>0$，则 $0=\lambda+z_i-v_i$，即 $z_i=v_i-\lambda$，自洽要求 $v_i>\lambda$；若 $z_i<0$，则 $0=-\lambda+z_i-v_i$，即 $z_i=v_i+\lambda$，自洽要求 $v_i<-\lambda$；若 $z_i=0$，条件化为 $v_i\in\lambda[-1,1]$，即 $|v_i|\le\lambda$。三条要求互斥且合起来覆盖 $v_i$ 的全部取值，故每种情形给出唯一解、没有遗漏。

    **第三步（合写成分段形式）。** 于是 $|v_i|>\lambda$ 时 $z_i=v_i-\operatorname{sign}(v_i)\lambda$，$|v_i|\le\lambda$ 时 $z_i=0$；两者合成 $z_i=\operatorname{sign}(v_i)\max\{|v_i|-\lambda,0\}$（$v_i=0$ 时两边都是 $0$）。

    **结论**：$\ell_1$ 的邻近算子是对称的软阈值算子，阈值取 $\lambda$，它把绝对值不超过 $\lambda$ 的分量精确压成零。$\square$

LASSO 问题 $\min_x\ \mu\|x\|_1+\frac12\|Ax-b\|_2^2$（$\mu>0$）引入分裂变量后成为两块问题的特例：

$$\min_{x,z}\ \underbrace{\tfrac12\|Ax-b\|_2^2}_{f_1(x)}+\underbrace{\mu\|z\|_1}_{f_2(z)}\quad\text{s.t.}\quad x-z=0,$$

即 $A_1=I$、$A_2=-I$。取 $\tau=1$ 得

$$x^{k+1}=(A^\top A+\rho I)^{-1}(A^\top b+\rho z^k-y^k),\qquad z^{k+1}=\mathrm{prox}_{(\mu/\rho)\|\cdot\|_1}\big(x^{k+1}+y^k/\rho\big),\qquad y^{k+1}=y^k+\rho(x^{k+1}-z^{k+1}). \tag{3}$$

$x$ 步是一个岭回归问题（$\ell_2$ 平方正则化的最小二乘），因 $\rho>0$ 而 $A^\top A+\rho I$ 恒正定；$z$ 步是命题 3.1 的软阈值，两步都有闭式解。当 $m\ll n$ 时 $A^\top A$ 低秩，用 Sherman–Morrison–Woodbury 公式

$$(A^\top A+\rho I)^{-1}=\rho^{-1}I-\rho^{-1}A^\top(\rho I+AA^\top)^{-1}A \tag{4}$$

把 $\mathcal{O}(n^3)$ 的分解换成 $m\times m$ 的分解。也可以直接在**对偶问题** $\min\ b^\top y+\frac12\|y\|^2$ s.t. $\|A^\top y\|_\infty\le\mu$ 上做 ADMM：此时 $z$ 步是向无穷范数球 $\{\|z\|_\infty\le\mu\}$ 的欧几里得投影（分量截断到 $[-\mu,\mu]$），$y$ 步解 $(I+\rho AA^\top)y=A(x^k-\rho z^{k+1})-b$，只需 $\mathcal{O}(m^3)$ 的计算量，远小于原始形式的 $\mathcal{O}(n^3)$。这正是“在哪个空间做分裂”会显著影响效率的例子。

## 4. consensus 形式与分布式迭代

另一类常见结构是 **consensus 形式** $\min\sum_{i=1}^Nf_i(x_i)$ s.t. $x_i=z$：把局部变量与全局共识变量分开后，$x_i$ 步是对 $f_i$ 的邻近算子，$z$ 步只是求平均 $z^{k+1}=\frac1N\sum_i(x_i^{k+1}+u_i^{k+1})$，$u_i$ 步累加各自的偏离量 $u_i^{k+1}=u_i^k+x_i^{k+1}-z^{k+1}$。它把“多台机器各算一次邻近算子 + 一次平均”变成一次分布式迭代，是 ADMM 在联邦优化中流行的原因。

这里的 $u_i$ 就是缩放形式里的缩放乘子，因此“累加偏离量”与 [ADMM 的推导与迭代格式](admm-derivation.md) 中 $u^{k+1}=u^k+r^{k+1}$ 是同一件事：每台机器只需要广播自己的局部变量，中心节点做一次平均就把对偶信息带回去。

## 例题

!!! example "例题 1.1（LASSO 的一次 ADMM 迭代）"
    设 $A=(1\ \ 1)\in\mathbb{R}^{1\times2}$，$b=1$，$\mu=1$，$\rho=2$。取 $z^0=(0,0)$、$y^0=0$，完成 $k=0$ 一步迭代。

??? note "解答"
    先算 $x$ 步需要的矩阵。$A^\top A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$，故

    $$(A^\top A+\rho I)^{-1}=\begin{pmatrix}3&1\\1&3\end{pmatrix}^{-1}=\frac18\begin{pmatrix}3&-1\\-1&3\end{pmatrix}.$$

    代入 (3)，$A^\top b=(1,1)^\top$，$\rho z^0-y^0=0$，得 $x^1=\frac18\begin{pmatrix}3&-1\\-1&3\end{pmatrix}(1,1)^\top=(0.25,0.25)$。

    $z$ 步：$v=x^1+y^0/\rho=(0.25,0.25)$，阈值 $\mu/\rho=0.5$。由命题 3.1，两个分量都满足 $|v_i|\le0.5$，故 $z^1=(0,0)$。

    $y$ 步：$y^1=y^0+\rho(x^1-z^1)=2\cdot(0.25,0.25)=(0.5,0.5)$。

    于是 $r^1=x^1-z^1=(0.25,0.25)$，$\|r^1\|=0.354$；$s^1=\rho(z^1-z^0)=0$。注意 $x$ 仍在向 $0$ 收缩：该问题的最优解确为 $x^*=(0,0)$，因为 $\mu=1$ 已大到足以把两个分量都压成零。

!!! example "例题 1.2（consensus 形式的一次迭代）"
    设 $N=2$，$f_1(x)=\frac12(x-3)^2$、$f_2(x)=\frac12(x+1)^2$，$\rho=1$。取 $z^0=0$、$u_1^0=u_2^0=0$，算两步。

??? note "解答"
    对二次函数 $f_i(x)=\frac12(x-a_i)^2$，$x_i$ 步的解为 $x_i=\frac{a_i+z^k-u_i^k}{2}$。

    $k=0$：$x_1^1=(3+0)/2=1.5$，$x_2^1=(-1+0)/2=-0.5$；$z^1=\frac12(1.5-0.5)=0.5$；$u_1^1=0+1.5-0.5=1$，$u_2^1=0-0.5-0.5=-1$。

    $k=1$：$x_1^2=(3+0.5-1)/2=1.25$，$x_2^2=(-1+0.5+1)/2=0.25$；$z^2=\frac12\big[(1.25+1)+(0.25-1)\big]=0.75$。

    序列 $z^1=0.5$、$z^2=0.75$ 正走向 $z^*=\bar a=1$，即两个二次函数极小点的平均——这正是 consensus 形式的解。也可看出 $u_1^k+u_2^k\equiv0$ 恒成立，因为两个 $u_i$ 的增量之和是 $\sum_i(x_i-z)=0$。

## 习题

1. 写出用 ADMM 求解**基追踪**问题 $\min\|x\|_1$ s.t. $Ax=b$ 的完整迭代格式，并说明 $x$ 步为什么仍是线性方程组、$z$ 步是什么。
2. 验证 Sherman–Morrison–Woodbury 恒等式 (4)：把等式右端右乘 $A^\top A+\rho I$，直接乘开并化简。
3. 就 consensus 形式说明：为什么 $z$ 步的更新量与 $u_i$ 的更新量互为相反数，从而 $\sum_i u_i^k$ 是常数。

??? note "习题答案"
    **1.** 取 $\mathcal{C}=\{x:Ax=b\}$，把问题写成 $\min_{x,z}\ \|x\|_1+\iota_{\mathcal{C}}(z)$ s.t. $x-z=0$，即两块问题中 $f_1=\|\cdot\|_1$、$f_2=\iota_{\mathcal{C}}$、$A_1=I$、$A_2=-I$、$b=0$。于是

    $$x^{k+1}=\mathrm{prox}_{\|\cdot\|_1/\rho}(z^k-y^k/\rho),\qquad z^{k+1}=P_{\mathcal{C}}(x^{k+1}+y^k/\rho),\qquad y^{k+1}=y^k+\rho(x^{k+1}-z^{k+1}).$$

    $x$ 步仍是软阈值（命题 3.1）；$z$ 步是向仿射集 $\mathcal{C}$ 的欧几里得投影 $P_{\mathcal{C}}(v)=v-A^\top(AA^\top)^{-1}(Av-b)$，它确实是一个线性方程组。若改取 $Ax=z$ 作为耦合约束，则 $x$ 步变成 $\arg\min\{\|x\|_1+\frac{\rho}{2}\|Ax-z^k+y^k/\rho\|^2\}$，一般没有闭式解，必须再线性化——**把哪一块作为分裂变量，决定了子问题是邻近算子还是线性方程组**。

    **2.** 右端右乘 $A^\top A+\rho I$：

    $$\big[\rho^{-1}I-\rho^{-1}A^\top(\rho I+AA^\top)^{-1}A\big](A^\top A+\rho I)=\rho^{-1}A^\top A+I-\rho^{-1}A^\top(\rho I+AA^\top)^{-1}(AA^\top A+\rho A).$$

    注意 $AA^\top A+\rho A=A(\rho I+A^\top A)$，而 $A^\top(\rho I+AA^\top)^{-1}A(\rho I+A^\top A)=A^\top(\rho I+AA^\top)^{-1}(\rho I+AA^\top)A=A^\top A$，故上式 $=\rho^{-1}A^\top A+I-\rho^{-1}A^\top A=I$，证毕。

    **3.** $z$ 步给出 $z^{k+1}=\frac1N\sum_i(x_i^{k+1}+u_i^{k+1})$，而 $u_i$ 步给出 $u_i^{k+1}=u_i^k+x_i^{k+1}-z^{k+1}$。对 $i$ 求和得 $\sum_i u_i^{k+1}=\sum_i u_i^k+\sum_i x_i^{k+1}-Nz^{k+1}=\sum_i u_i^k+Nz^{k+1}-Nz^{k+1}=\sum_i u_i^k$，故 $\sum_i u_i^k$ 是常数；初值取零时它恒为零，也就是例题 1.2 里 $u_1^k+u_2^k\equiv0$ 的来源。

## 相关页面

- 本组：[交替方向乘子法](admm.md)（概览）、[ADMM 的推导与迭代格式](admm-derivation.md)、[ADMM 的收敛性](admm-convergence.md)
- 邻近算子与近似点梯度：[梯度类方法与加速](gradient-accelerated.md)、[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的投影算子
- 应用背景：基追踪与稀疏恢复见 [基追踪与对偶视角](alm-basis-pursuit-dual.md)
- 子问题求解：[最小二乘](../numerical-linear-algebra/least-squares.md) 的正规方程与分解、[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)
