# ADMM 的应用与变体

ADMM 每轮的代价集中在两个单块子问题上；当 $A_1$ 没有快速求解结构时，$x_1$ 步只能靠迭代法求解，整个方法就失去意义。本页先给出把子问题化成一步显式更新的线性化出口，再整理缓存分解、优化转移、自适应罚因子与多块更新四个常用手段，最后在 LASSO 与 consensus 两个结构上写出可执行的迭代格式。命题 1.1 与命题 3.1 是本组入口页直接引用的两条核心结论。

!!! tip "前置与后续"
    前置：[ADMM 的推导与迭代格式](admm-derivation.md) 的三步格式与缩放形式、[ADMM 的收敛性](admm-convergence.md) 的原始残差与对偶残差、[梯度类方法与加速](gradient-accelerated.md) 的邻近算子、[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的投影算子。
    后续：与[对偶算法](dual-algorithms.md) 的原始–对偶方法对照，子问题中的线性方程组见[最小二乘问题](../numerical-linear-algebra/least-squares.md)。

## 1. 线性化子问题：从梯度步到近似点梯度步

第一块子问题为

$$x_1^{k+1}=\arg\min_{x_1}\Big\{f_1(x_1)+(y^k)^\top A_1x_1+\frac{\rho}{2}\|A_1x_1+A_2x_2^k-b\|_2^2\Big\}, \tag{1}$$

其中 $f_1$ 为闭凸函数，$A_1\in\mathbb{R}^{m\times n_1}$、$A_2\in\mathbb{R}^{m\times n_2}$、$b\in\mathbb{R}^m$ 来自两块问题 $A_1x_1+A_2x_2=b$（见 [ADMM 的推导与迭代格式](admm-derivation.md)），$\rho>0$，$y^k\in\mathbb{R}^m$ 为乘子。当 $A_1$ 不是单位阵、也不是能被快速求解的结构时，(1) 只能迭代求解，代价与直接解原问题相当；把二次项在 $x_1^k$ 处线性化并加邻近项，就得到一步显式更新。以下记 $v^k=b-A_2x_2^k-y^k/\rho$，$\varphi(x_1)=f_1(x_1)+\frac{\rho}{2}\|A_1x_1-v^k\|_2^2$，并记 $\operatorname{prox}_{tf}(v)=\arg\min_u\{f(u)+\frac{1}{2t}\|u-v\|_2^2\}$（$t>0$）为 $f$ 的**邻近算子**（proximal operator）。

!!! abstract "命题 1.1（线性化即一步梯度步或近似点梯度步）"
    若 $f_1$ 可微，则把 $\varphi$ 在 $x_1^k$ 处线性化再加邻近项 $\frac{1}{2\eta_k}\|x_1-x_1^k\|_2^2$ 后，极小点等于 $\varphi$ 上步长 $\eta_k$ 的一步梯度下降 $x_1^{k+1}=x_1^k-\eta_k\nabla\varphi(x_1^k)$；若 $f_1$ 不可微而只线性化 (1) 的二次项，则极小点为 $\operatorname{prox}_{\eta_kf_1}\big(x_1^k-\eta_k\rho A_1^\top(A_1x_1^k-v^k)\big)$。二次项梯度是 $\rho\|A_1\|_2^2$-Lipschitz 的，故只线性化二次项时步长常取 $\eta_k\le1/(\rho\|A_1\|_2^2)$。

??? note "推导"
    **目标**：把线性化后的极小问题化为 $x_1^{k+1}=x_1^k-\eta_k\nabla\varphi(x_1^k)$，写出 $\nabla\varphi$ 的表达式，并给出只线性化二次项时的近似点梯度形式。

    **已知**：$v^k=b-A_2x_2^k-y^k/\rho$，$\varphi(x_1)=f_1(x_1)+\frac{\rho}{2}\|A_1x_1-v^k\|_2^2$；(1) 是 $x_1$ 步的子问题；第二步设 $f_1$ 可微，第三步设 $f_1$ 不可微。

    **第一步（把 (1) 配成 $\varphi$ 的极小）**：先用 $v^k$ 的定义改写二次项：$A_1x_1+A_2x_2^k-b=A_1x_1-v^k-y^k/\rho$，而

    $$\frac{\rho}{2}\big\|(A_1x_1-v^k)-y^k/\rho\big\|_2^2=\frac{\rho}{2}\|A_1x_1-v^k\|_2^2-(y^k)^\top(A_1x_1-v^k)+\frac{1}{2\rho}\|y^k\|_2^2,$$

    再与 (1) 的线性项 $(y^k)^\top A_1x_1$ 相加：$-(y^k)^\top A_1x_1$ 与 $+(y^k)^\top A_1x_1$ 相消，只剩 $\frac{\rho}{2}\|A_1x_1-v^k\|_2^2$ 与不含 $x_1$ 的常数，故 (1) 等价于 $\min\varphi$。

    **第二步（线性化加邻近项就是梯度步）**：把 $\varphi$ 在 $x_1^k$ 处线性化再加邻近项，目标为 $(\nabla f_1(x_1^k)+\rho A_1^\top(A_1x_1^k-v^k))^\top x_1+\frac{1}{2\eta_k}\|x_1-x_1^k\|_2^2$；它是 $x_1$ 的强凸二次函数，梯度为零即得解 $x_1^{k+1}=x_1^k-\eta_k(\nabla f_1(x_1^k)+\rho A_1^\top(A_1x_1^k-v^k))$，而括号正是 $\nabla\varphi(x_1^k)$。这就是 $\varphi$ 上步长为 $\eta_k$ 的一步梯度下降。

    **第三步（只线性化二次项就是近似点梯度步）**：若 $f_1$ 不可微，就保留 $f_1(x_1)$、只把二次项在 $x_1^k$ 处线性化：把上式的 $\nabla f_1(x_1^k)^\top x_1$ 换回 $f_1(x_1)$，目标变成 $f_1(x_1)+\frac{1}{2\eta_k}\big\|x_1-\big(x_1^k-\eta_k\rho A_1^\top(A_1x_1^k-v^k)\big)\big\|_2^2$（只差一个常数），故解为 $x_1^{k+1}=\operatorname{prox}_{\eta_kf_1}\big(x_1^k-\eta_k\rho A_1^\top(A_1x_1^k-v^k)\big)$。

    **结论**：可微时是 $\varphi$ 上的梯度步，不可微时是近似点梯度步；又 $\frac{\rho}{2}\|A_1x_1-v^k\|_2^2$ 的梯度 $\rho A_1^\top(A_1x_1-v^k)$ 关于 $x_1$ 是 $\rho\|A_1\|_2^2$-Lipschitz 的，故只线性化二次项时标准步长条件为 $\eta_k\le1/(\rho\|A_1\|_2^2)$。$\square$

线性化后每步只需一次梯度步或一次邻近算子；代价是引入步长 $\eta_k$，当 $A_1$ 病态时 $\|A_1\|_2^2$ 大，步长被迫变小。

## 2. 让子问题更便宜的四个手段

即使子问题可解，求解成本也决定 ADMM 是否实用。以下四个手段分别从矩阵分解、二次项替换、罚因子尺度与分块数入手。记原始残差 $r^k=A_1x_1^k+A_2x_2^k-b$ 与对偶残差 $s^k=A_1^\top A_2(x_2^{k-1}-x_2^k)$，其定义见 [ADMM 的收敛性](admm-convergence.md) 的式 (2)。

!!! abstract "命题 2.1（缓存分解）"
    设 $f_1(x_1)=\frac12\|Cx_1-d\|_2^2$，且 $C^\top C+\rho A_1^\top A_1$ 可逆。则 (1) 的解为

    $$x_1^{k+1}=(C^\top C+\rho A_1^\top A_1)^{-1}(C^\top d+\rho A_1^\top v^k),$$

    对系数阵做一次 Cholesky 分解并缓存后，每步只需解三角形方程组；$\rho$ 一改就得重新分解。

??? note "推导"
    **目标**：把 (1) 化为上述线性方程组，并说明 $v^k$ 只出现在右端。

    **已知**：$f_1(x_1)=\frac12\|Cx_1-d\|_2^2$，$v^k=b-A_2x_2^k-y^k/\rho$，$C^\top C+\rho A_1^\top A_1$ 可逆。

    **第一步（消去乘子项）**：命题 1.1 推导的第一步说明 $(y^k)^\top A_1x_1+\frac{\rho}{2}\|A_1x_1+A_2x_2^k-b\|_2^2$ 与 $\frac{\rho}{2}\|A_1x_1-v^k\|_2^2$ 只差与 $x_1$ 无关的常数，故 (1) 等价于 $\min_{x_1}\frac12\|Cx_1-d\|_2^2+\frac{\rho}{2}\|A_1x_1-v^k\|_2^2$。

    **第二步（一阶条件）**：目标可微，令梯度为零：$C^\top(Cx_1-d)+\rho A_1^\top(A_1x_1-v^k)=0$，整理即得 $(C^\top C+\rho A_1^\top A_1)x_1=C^\top d+\rho A_1^\top v^k$；系数阵可逆时解唯一，故它就是 (1) 的解。$x_1^{k+1}$ 只通过右端的 $v^k$ 依赖 $x_2^k,y^k$，分解不随迭代改变，因此可以缓存。

    **结论**：每步只需回代，代价从每步一次分解降到一次分解加若干次三角回代。$\square$

!!! abstract "命题 2.2（优化转移）"
    在 (1) 的目标中加上 $\frac{\rho}{2}(x_1-x_1^k)^\top(D-A_1^\top A_1)(x_1-x_1^k)$ 后，目标在 $x_1^k$ 处的值与梯度不变、二次项的海瑟矩阵（Hessian）变为 $\rho D$；取 $D=I/(\rho\eta_k)$ 时，新问题的解等于命题 1.1 中只线性化二次项的近似点梯度步。

??? note "推导"
    **目标**：验证二次项的海瑟矩阵被换成 $\rho D$，并说明 $D=I/(\rho\eta_k)$ 时得到步长 $\eta_k$ 的近似点梯度步。

    **已知**：$q(x_1)=\frac{\rho}{2}\|A_1x_1-v^k\|_2^2$，其梯度为 $\rho A_1^\top(A_1x_1-v^k)$、海瑟矩阵为 $\rho A_1^\top A_1$；(1) 等价于极小化 $f_1+q$（命题 1.1 推导第一步）。

    **第一步（修正项在 $x_1^k$ 处消失）**：记修正项 $h(x_1)=\frac{\rho}{2}(x_1-x_1^k)^\top(D-A_1^\top A_1)(x_1-x_1^k)$。显然 $h(x_1^k)=0$ 且 $\nabla h(x_1^k)=0$，故加 $h$ 后目标在 $x_1^k$ 处的值与梯度不变；而 $\nabla^2h=\rho(D-A_1^\top A_1)$，与 $\nabla^2q=\rho A_1^\top A_1$ 相加得海瑟矩阵 $\rho D$。

    **第二步（取 $D=I/(\rho\eta_k)$ 得到线性化加邻近项）**：此时 $f_1+q+h$ 的二次部分是以 $x_1^k$ 为中心、海瑟矩阵为 $\eta_k^{-1}I$、梯度与 $q$ 在 $x_1^k$ 处相同的二次函数，即 $q(x_1^k)+\nabla q(x_1^k)^\top(x_1-x_1^k)+\frac{1}{2\eta_k}\|x_1-x_1^k\|_2^2$（差一个常数）。这与命题 1.1 第二步的线性化加邻近项相同，只是保留了 $f_1$，故极小点是 $\operatorname{prox}_{\eta_kf_1}\big(x_1^k-\eta_k\rho A_1^\top(A_1x_1^k-v^k)\big)$。

    **结论**：$D$ 取对角或三对角阵时，新子问题的二次项便于求解；取 $D=I/(\rho\eta_k)$ 时退化为一次近似点梯度步。$\square$

另两个手段不改变二次项的求法，而是调整罚因子尺度与分块数。

- **自适应罚因子**：$\rho$ 太大则 $\|r^k\|$ 降得快而 $\|s^k\|$ 降得慢，太小则相反。对预设常数 $\mu>1$、$\gamma_p>1$、$\gamma_d>1$，常用的调节规则是

$$\rho^{k+1}=\begin{cases}\gamma_p\rho^k, & \|r^k\|>\mu\|s^k\|,\\ \rho^k/\gamma_d, & \|s^k\|>\mu\|r^k\|,\\ \rho^k, & \text{其他},\end{cases} \tag{2}$$

  取 $\mu=10$、$\gamma_p=\gamma_d=2$ 可把两个残差保持在彼此的 $\mu$ 倍以内。注意 $\rho$ 一变，缩放乘子 $u=y/\rho$ 与缓存的分解都需要相应处理。
- **多块更新**：把 (1) 那样的分块极小推广为 $x_1,x_2,\dots,x_N$ 的逐块更新，$N\ge3$ 时没有收敛保证。

!!! warning "多块 ADMM 没有收敛保证"
    两块 ADMM 的收敛定理不能外推到 $N\ge3$ 的逐块更新：多块 ADMM 存在发散反例，见 [ADMM 的收敛性](admm-convergence.md) 的多块警告。三块以上须改用其他分裂或对偶化技巧。

## 3. LASSO：两步都有闭式解

LASSO 是变量分裂最常见的例子：数据拟合项与 $\ell_1$ 正则项各占一块，两块子问题各有闭式解。设 $A\in\mathbb{R}^{m\times n}$、$b\in\mathbb{R}^m$，考虑 $\mu>0$ 时的 LASSO 问题

$$\min_x\ \mu\|x\|_1+\frac12\|Ax-b\|_2^2,$$

引入分裂变量后成为两块问题的特例：

$$\min_{x,z}\ \underbrace{\frac12\|Ax-b\|_2^2}_{f_1(x)}+\underbrace{\mu\|z\|_1}_{f_2(z)}\quad\text{s.t.}\quad x-z=0,$$

即 $A_1=I$、$A_2=-I$。$z$ 步的核心是 $\ell_1$ 范数的邻近算子。

!!! abstract "命题 3.1（$\ell_1$ 范数的邻近算子即软阈值）"
    设 $\lambda>0$，$v\in\mathbb{R}^n$。则 $\operatorname{prox}_{\lambda\|\cdot\|_1}(v)=\arg\min_z\{\lambda\|z\|_1+\frac12\|z-v\|_2^2\}$ 的分量形式为

    $$\big(\operatorname{prox}_{\lambda\|\cdot\|_1}(v)\big)_i=\operatorname{sign}(v_i)\max\{|v_i|-\lambda,0\},\qquad i=1,\dots,n.$$

??? note "推导"
    **目标**：把 $n$ 维问题拆成 $n$ 个一维问题，解出 $\operatorname{prox}_{\lambda\|\cdot\|_1}$ 的闭式分量形式。

    **已知**：$\lambda>0$；目标 $\lambda\|z\|_1+\frac12\|z-v\|_2^2$ 关于 $z$ 可分且严格凸，故极小点唯一、可逐分量求；$\partial|t|=\{1\}$（$t>0$）、$\{-1\}$（$t<0$）、$[-1,1]$（$t=0$）。

    **第一步（可分性把问题降维）**：两个求和都逐分量，$\arg\min$ 的每个分量各自解 $\min_{z_i}\{\lambda|z_i|+\frac12(z_i-v_i)^2\}$；严格凸保证每个一维问题至多一个解，故拼起来就是原问题的解。

    **第二步（一阶条件的三种情形）**：一阶条件 $0\in\lambda\partial|z_i|+z_i-v_i$。若 $z_i>0$，则 $0=\lambda+z_i-v_i$，即 $z_i=v_i-\lambda$，自洽要求 $v_i>\lambda$；若 $z_i<0$，则 $0=-\lambda+z_i-v_i$，即 $z_i=v_i+\lambda$，自洽要求 $v_i<-\lambda$；若 $z_i=0$，条件化为 $v_i\in\lambda[-1,1]$，即 $|v_i|\le\lambda$。三条要求互斥且合起来覆盖 $v_i$ 的全部取值，故每种情形给出唯一解、没有遗漏。

    **第三步（合写成分段形式）**：于是 $|v_i|>\lambda$ 时 $z_i=v_i-\operatorname{sign}(v_i)\lambda$，$|v_i|\le\lambda$ 时 $z_i=0$；两者合成 $z_i=\operatorname{sign}(v_i)\max\{|v_i|-\lambda,0\}$（$v_i=0$ 时两边都是 $0$）。

    **结论**：$\ell_1$ 的邻近算子是对称的软阈值算子，阈值取 $\lambda$，它把绝对值不超过 $\lambda$ 的分量精确压成零。$\square$

取乘子步长 $\tau=1$ 得

$$x^{k+1}=(A^\top A+\rho I)^{-1}(A^\top b+\rho z^k-y^k),\qquad z^{k+1}=\operatorname{prox}_{(\mu/\rho)\|\cdot\|_1}(x^{k+1}+y^k/\rho),\qquad y^{k+1}=y^k+\rho(x^{k+1}-z^{k+1}). \tag{3}$$

$x$ 步是一个岭回归问题（$\ell_2$ 平方正则化的最小二乘），因 $\rho>0$ 而 $A^\top A+\rho I$ 恒正定；$z$ 步是命题 3.1 的软阈值，两步都有闭式解。当 $m\ll n$ 时 $A^\top A$ 低秩，用 Sherman–Morrison–Woodbury 恒等式

$$(A^\top A+\rho I)^{-1}=\rho^{-1}I-\rho^{-1}A^\top(\rho I+AA^\top)^{-1}A \tag{4}$$

把 $\mathcal{O}(n^3)$ 的分解换成 $m\times m$ 的分解。也可以直接在**对偶问题** $\min_\beta\ b^\top\beta+\frac12\|\beta\|^2$ s.t. $\|A^\top\beta\|_\infty\le\mu$ 上做 ADMM：把约束拆成 $A^\top\beta=\zeta$，则 $\zeta$ 步是向无穷范数球 $\{\|\zeta\|_\infty\le\mu\}$ 的欧几里得投影（分量截断到 $[-\mu,\mu]$），$\beta$ 步解 $(I+\rho AA^\top)\beta=\rho A(\zeta^k-\xi^k)-b$，其中 $\xi^k$ 是缩放乘子，只需 $\mathcal{O}(m^3)$ 的计算量，远小于原始形式的 $\mathcal{O}(n^3)$。这正是“在哪个空间做分裂”会显著影响效率的例子。

## 4. consensus 形式与分布式迭代

另一类常见结构是把各台机器上的局部目标分开，只保留一个全局共识变量。

!!! abstract "定义 4.1（consensus 形式）"
    设 $f_i:\mathbb{R}^n\to\mathbb{R}\cup\{+\infty\}$（$i=1,\dots,N$）为闭凸函数，称

    $$\min_{x_1,\dots,x_N,z}\ \sum_{i=1}^N f_i(x_i)\quad\text{s.t.}\quad x_i-z=0,\ i=1,\dots,N$$

    为 **consensus 形式**（consensus form）。消去 $z$ 后它等价于 $\min_x\sum_i f_i(x)$；保留 $z$ 是为了让各 $x_i$ 步可并行、$z$ 步只做平均。

!!! abstract "命题 4.2（consensus 的三步更新）"
    记 $u_i^k$ 为第 $i$ 块的缩放乘子。则定义 4.1 的一轮 ADMM 为

    $$x_i^{k+1}=\operatorname{prox}_{f_i/\rho}(z^k-u_i^k),\quad z^{k+1}=\frac1N\sum_{i=1}^N(x_i^{k+1}+u_i^k),\quad u_i^{k+1}=u_i^k+x_i^{k+1}-z^{k+1}, \tag{5}$$

    $i=1,\dots,N$，且 $\sum_i u_i^k$ 在迭代中保持不变。

??? note "推导"
    **目标**：从缩放形式的两块 ADMM 写出共识迭代 (5)，并验证 $\sum_i u_i^k$ 保持不变。

    **已知**：定义 4.1 的 consensus 问题；缩放形式的增广拉格朗日函数 $\sum_i f_i(x_i)+\frac{\rho}{2}\sum_i\|x_i-z+u_i\|_2^2$（省略只含 $u_i$ 的常数 $-\frac{\rho}{2}\sum_i\|u_i\|_2^2$），见 [ADMM 的推导与迭代格式](admm-derivation.md) 的命题 3.1 与式 (5)。

    **第一步（$x_i$ 步：一次邻近算子）**：固定 $z^k$ 与 $u_i^k$，对 $x_i$ 极小化 $f_i(x_i)+\frac{\rho}{2}\|x_i-(z^k-u_i^k)\|_2^2$，由邻近算子的定义即得 $x_i^{k+1}=\operatorname{prox}_{f_i/\rho}(z^k-u_i^k)$。

    **第二步（$z$ 步：一次平均）**：对 $z$ 极小化 $\frac{\rho}{2}\sum_i\|x_i^{k+1}-z+u_i^k\|_2^2$，令梯度为零得 $\sum_i(z-x_i^{k+1}-u_i^k)=0$，即 $z^{k+1}=\frac1N\sum_i(x_i^{k+1}+u_i^k)$。

    **第三步（$u_i$ 步与不变式）**：缩放乘子的更新 $u_i^{k+1}=u_i^k+x_i^{k+1}-z^{k+1}$ 是 $u^{k+1}=u^k+w^{k+1}$ 逐块写开的结果。对 $i$ 求和：$\sum_i u_i^{k+1}=\sum_i u_i^k+\sum_i x_i^{k+1}-Nz^{k+1}=\sum_i u_i^k+\sum_i x_i^{k+1}-\sum_i(x_i^{k+1}+u_i^k)=\sum_i u_i^k$，故 $\sum_i u_i^k$ 是常数；初值取零时它恒为零。

    **结论**：consensus 的一轮迭代就是各块做一次邻近算子、中心做一次平均、再累加各自的偏离量；若 $\sum_i u_i^0=0$，则各块的偏离量之和始终为零。$\square$

这里的 $u_i$ 就是缩放形式里的缩放乘子，因此“累加偏离量”与 [ADMM 的推导与迭代格式](admm-derivation.md) 中 $u^{k+1}=u^k+r^{k+1}$ 是同一件事：每台机器只需要广播自己的局部变量，中心节点做一次平均就把对偶信息带回去。

## 例题

!!! example "例 1（LASSO 的一次 ADMM 迭代）"
    设 $A=(1\ \ 1)\in\mathbb{R}^{1\times2}$，$b=1$，$\mu=1$，$\rho=2$。取 $z^0=(0,0)$、$y^0=0$，完成 $k=0$ 一步迭代。

??? note "解答"
    先算 $x$ 步需要的矩阵。$A^\top A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$，故

    $$(A^\top A+\rho I)^{-1}=\begin{pmatrix}3&1\\1&3\end{pmatrix}^{-1}=\frac18\begin{pmatrix}3&-1\\-1&3\end{pmatrix}.$$

    代入 (3)，$A^\top b=(1,1)^\top$，$\rho z^0-y^0=0$，得 $x^1=\frac18\begin{pmatrix}3&-1\\-1&3\end{pmatrix}(1,1)^\top=(0.25,0.25)$。

    $z$ 步：$v=x^1+y^0/\rho=(0.25,0.25)$，阈值 $\mu/\rho=0.5$。由命题 3.1，两个分量都满足 $|v_i|\le0.5$，故 $z^1=(0,0)$。

    $y$ 步：$y^1=y^0+\rho(x^1-z^1)=2\cdot(0.25,0.25)=(0.5,0.5)$。

    于是 $r^1=x^1-z^1=(0.25,0.25)$，$\|r^1\|=0.354$；$s^1=\rho(z^1-z^0)=0$。注意 $x$ 仍在向 $0$ 收缩：该问题的最优解确为 $x^*=(0,0)$，因为 $\mu=1$ 已大到足以把两个分量都压成零。

!!! example "例 2（consensus 形式的两步迭代）"
    设 $N=2$，$f_1(x)=\frac12(x-3)^2$、$f_2(x)=\frac12(x+1)^2$，$\rho=1$。取 $z^0=0$、$u_1^0=u_2^0=0$，算两步。

??? note "解答"
    对二次函数 $f_i(x)=\frac12(x-a_i)^2$，$x_i$ 步的解为 $x_i=\frac{a_i+z^k-u_i^k}{2}$。

    $k=0$：$x_1^1=(3+0)/2=1.5$，$x_2^1=(-1+0)/2=-0.5$；$z^1=\frac12(1.5-0.5)=0.5$；$u_1^1=0+1.5-0.5=1$，$u_2^1=0-0.5-0.5=-1$。

    $k=1$：$x_1^2=(3+0.5-1)/2=1.25$，$x_2^2=(-1+0.5+1)/2=0.25$；$z^2=\frac12\big[(1.25+1)+(0.25-1)\big]=0.75$。

    序列 $z^1=0.5$、$z^2=0.75$ 正走向 $z^*=\bar a=1$，即两个二次函数极小点的平均——这正是 consensus 形式的解。也可看出 $u_1^k+u_2^k\equiv0$ 恒成立，因为两个 $u_i$ 的增量之和是 $\sum_i(x_i-z)=0$。

## 习题

1. 记 $\mathcal{C}=\{x:Ax=b\}$，$\iota_{\mathcal{C}}$ 为 $\mathcal{C}$ 的指示函数。写出用 ADMM 求解**基追踪**问题 $\min\|x\|_1$ s.t. $Ax=b$ 的完整迭代格式，并说明 $x$ 步与 $z$ 步各是什么。
2. 验证 Sherman–Morrison–Woodbury 恒等式 (4)：把等式右端右乘 $A^\top A+\rho I$，直接乘开并化简。
3. 用命题 4.2 的三步更新证明：对 consensus 形式，$\sum_i u_i^k$ 是常数；初值取零时它恒为零。

??? note "习题答案"
    **1.** 取分裂 $x-z=0$，写成两块问题中 $f_1(x)=\|x\|_1$、$f_2(z)=\iota_{\mathcal{C}}(z)$、$A_1=I$、$A_2=-I$。于是

    $$x^{k+1}=\operatorname{prox}_{\|\cdot\|_1/\rho}(z^k-y^k/\rho),\qquad z^{k+1}=P_{\mathcal{C}}(x^{k+1}+y^k/\rho),\qquad y^{k+1}=y^k+\rho(x^{k+1}-z^{k+1}).$$

    $x$ 步是软阈值（命题 3.1）；$z$ 步是向仿射集 $\mathcal{C}$ 的欧几里得投影（设 $A$ 行满秩）$P_{\mathcal{C}}(v)=v-A^\top(AA^\top)^{-1}(Av-b)$，计算它需要解一个 $m\times m$ 的线性方程组。若改取 $Ax=z$ 作为耦合约束，则 $x$ 步变成 $\arg\min\{\|x\|_1+\frac{\rho}{2}\|Ax-z^k+y^k/\rho\|^2\}$，一般没有闭式解，必须再线性化——**把哪一块作为分裂变量，决定了子问题是邻近算子还是线性方程组**。

    **2.** 右端右乘 $A^\top A+\rho I$：

    $$\big[\rho^{-1}I-\rho^{-1}A^\top(\rho I+AA^\top)^{-1}A\big](A^\top A+\rho I)=\rho^{-1}A^\top A+I-\rho^{-1}A^\top(\rho I+AA^\top)^{-1}(AA^\top A+\rho A).$$

    注意 $AA^\top A+\rho A=A(\rho I+A^\top A)$，而 $A^\top(\rho I+AA^\top)^{-1}A(\rho I+A^\top A)=A^\top(\rho I+AA^\top)^{-1}(\rho I+AA^\top)A=A^\top A$，故上式 $=\rho^{-1}A^\top A+I-\rho^{-1}A^\top A=I$，证毕。

    **3.** 由 (5)，$u_i^{k+1}=u_i^k+x_i^{k+1}-z^{k+1}$ 而 $Nz^{k+1}=\sum_i(x_i^{k+1}+u_i^k)$。对 $i$ 求和得 $\sum_i u_i^{k+1}=\sum_i u_i^k+\sum_i x_i^{k+1}-Nz^{k+1}=\sum_i u_i^k+\sum_i x_i^{k+1}-\sum_i(x_i^{k+1}+u_i^k)=\sum_i u_i^k$，故 $\sum_i u_i^k$ 是常数；初值取零时它恒为零，也就是例 2 里 $u_1^k+u_2^k\equiv0$ 的来源。

## 相关页面

- 本组：[交替方向乘子法](admm.md)（概览）、[ADMM 的推导与迭代格式](admm-derivation.md)、[ADMM 的收敛性](admm-convergence.md)
- 工具：[梯度类方法与加速](gradient-accelerated.md) 的邻近算子、[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的投影算子
- 应用与子问题：[基追踪与对偶视角](alm-basis-pursuit-dual.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)
- 同族：[对偶算法](dual-algorithms.md)、[增广拉格朗日函数法](alm.md)
