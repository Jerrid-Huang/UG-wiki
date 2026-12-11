# 拟牛顿条件、BFGS 与 L-BFGS

经典牛顿法每步要形成海瑟矩阵并解一个 $n$ 阶方程组，代价 $\mathcal{O}(n^3)$，维数一大就撑不住；拟牛顿法把海瑟矩阵换成一个只由梯度差累积出来的近似矩阵，代价降到 $\mathcal{O}(n^2)$，再把记忆截断就得到每步 $\mathcal{O}(mn)$ 的 L-BFGS。本页先给出所有拟牛顿法共同的约束——割线方程，再说明曲率条件与线搜索的关系，然后推导 BFGS 公式、证明它保持正定，最后把三类方法的代价与速率放在一起比较。

!!! tip "前置与后续"
    前置：[经典牛顿法与局部二次收敛](newton-classical.md) 中的牛顿方程与局部二次收敛定理；[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) 中的阻尼牛顿法、线搜索与命题 2.1 的下降性判断；[梯度下降法](gradient-descent.md) 中的 Wolfe 准则。后续：把一阶方法用到大规模数据上见[随机优化算法](sgd.md) 与[方差缩减与前沿](variance-reduction.md)；三页的总入口是概览[牛顿法](newton.md)。
    
## 1. 拟牛顿框架与割线方程

把 $\nabla^2f(\boldsymbol{x}_k)$ 换成只由梯度信息构造的近似矩阵 $\boldsymbol{B}_k$（或直接近似其逆 $\boldsymbol{H}_k=\boldsymbol{B}_k^{-1}$），就得到**拟牛顿法**（quasi-Newton method）的框架：$\boldsymbol{d}_k=-\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$，$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k$，再用新的信息更新 $\boldsymbol{B}_k$ 或 $\boldsymbol{H}_k$。更新公式必须满足的首要条件，是让近似矩阵沿 $\boldsymbol{s}_k$ 方向与真实海瑟矩阵作用相同。

!!! abstract "命题 1.1（割线方程）"
    设 $f$ 二阶连续可微，$\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$ 为**点差**，$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$ 为**梯度差**。若要求近似海瑟矩阵 $\boldsymbol{B}_{k+1}$ 在 $\boldsymbol{s}_k$ 上与 $\nabla^2f$ 的一阶行为一致（略去 $\mathcal{O}(\|\boldsymbol{s}_k\|^2)$ 的余项），则它应满足
    
    $$\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k ,$$
    
    等价地，其逆近似 $\boldsymbol{H}_{k+1}=\boldsymbol{B}_{k+1}^{-1}$ 满足 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$。这两个方程都称为**割线方程**（secant equation）。
    
??? note "推导"
    **要证**：从 $\nabla f$ 的一阶 Taylor 近似推出割线方程 $\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k$ 及其逆形式 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$。
    
    **已知**：$f$ 二阶连续可微；$\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$ 为点差、$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$ 为梯度差；$\boldsymbol{B}_{k+1}$ 要求在 $\boldsymbol{s}_k$ 上与 $\nabla^2f$ 的一阶行为一致（略去 $\mathcal{O}(\|\boldsymbol{s}_k\|_2^2)$ 的余项）。
    
    **第一步（在 $\boldsymbol{x}_{k+1}$ 处展开 $\nabla f$）**：这一步把「近似海瑟该满足什么」翻译成 $\nabla f$ 的差商：$\nabla f(\boldsymbol{x})=\nabla f(\boldsymbol{x}_{k+1})+\nabla^2f(\boldsymbol{x}_{k+1})(\boldsymbol{x}-\boldsymbol{x}_{k+1})+\mathcal{O}(\|\boldsymbol{x}-\boldsymbol{x}_{k+1}\|_2^2)$。
    
    **第二步（取 $\boldsymbol{x}=\boldsymbol{x}_k$，注意 $\boldsymbol{x}_k-\boldsymbol{x}_{k+1}=-\boldsymbol{s}_k$）**：代入上式、移项并把 $\boldsymbol{s}_k$ 提到前面：
    
    $$\nabla^2f(\boldsymbol{x}_{k+1})\boldsymbol{s}_k+\mathcal{O}(\|\boldsymbol{s}_k\|_2^2)=\boldsymbol{y}_k .$$
    
    **第三步（略去余项：要求 $\boldsymbol{B}_{k+1}$ 沿 $\boldsymbol{s}_k$ 的作用与海瑟矩阵相同）**：略去 $\mathcal{O}(\|\boldsymbol{s}_k\|_2^2)$ 得 $\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k$；若 $\boldsymbol{B}_{k+1}$ 可逆，两端左乘 $\boldsymbol{H}_{k+1}=\boldsymbol{B}_{k+1}^{-1}$ 得 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{B}_{k+1}^{-1}\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{s}_k$。
    
    **结论**：割线方程 $\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k$（等价地 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$）是所有拟牛顿法共同的约束，不同公式的区别只在于「在满足割线方程的矩阵中如何挑选」。$\square$
    
## 2. 曲率条件与 Wolfe 线搜索

割线方程只规定了近似矩阵在 $\boldsymbol{s}_k$ 这一个方向上的作用，剩下的自由度要靠额外的要求来消耗。最要紧的一条是正定：只有 $\boldsymbol{B}_{k+1}$ 正定，方向才必为下降方向（见[阻尼牛顿法](newton-damped-inexact.md) 的命题 2.1）。

!!! abstract "定义 2.1（曲率条件）"
    若拟牛顿法的点差与梯度差满足 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$ 对一切 $k$ 成立，则称迭代满足**曲率条件**（curvature condition）。它是 $\boldsymbol{B}_{k+1}$ 正定的必要条件：由割线方程 $\boldsymbol{s}_k^T\boldsymbol{y}_k=\boldsymbol{s}_k^T\boldsymbol{B}_{k+1}\boldsymbol{s}_k$，$\boldsymbol{B}_{k+1}$ 正定时该式自动成立。
    
!!! abstract "命题 2.1（Wolfe 线搜索保证曲率条件）"
    设步长 $\alpha_k$ 满足 Wolfe 准则 $\nabla f(\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k)^T\boldsymbol{d}_k\ge c_2\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k$，其中 $c_2\in(0,1)$，且 $\boldsymbol{d}_k$ 是下降方向。则 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$。
    
??? note "推导"
    **要证**：由 Wolfe 准则推出 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$，即线搜索自动提供曲率条件。
    
    **已知**：$\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k=\alpha_k\boldsymbol{d}_k$（$\alpha_k>0$）、$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$；Wolfe 准则 $\nabla f(\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k)^T\boldsymbol{d}_k\ge c_2\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k$（$c_2\in(0,1)$）；$\boldsymbol{d}_k$ 是下降方向，即 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k<0$。
    
    **第一步（把 Wolfe 不等式两端乘 $\alpha_k>0$，再把 $\boldsymbol{d}_k$ 换成 $\boldsymbol{s}_k$）**：乘正数不改变不等号方向；由 $\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k=\boldsymbol{x}_{k+1}$ 与 $\alpha_k\boldsymbol{d}_k=\boldsymbol{s}_k$，每个 $\boldsymbol{d}_k$ 都换成 $\boldsymbol{s}_k$，得 $\nabla f(\boldsymbol{x}_{k+1})^T\boldsymbol{s}_k\ge c_2\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k$。
    
    **第二步（两端同减 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k$，左端就是 $\boldsymbol{y}_k^T\boldsymbol{s}_k$）**：$\nabla f(\boldsymbol{x}_{k+1})^T\boldsymbol{s}_k-\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k=\big(\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)\big)^T\boldsymbol{s}_k=\boldsymbol{y}_k^T\boldsymbol{s}_k$，故
    
    $$\boldsymbol{y}_k^T\boldsymbol{s}_k\ge(c_2-1)\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k .$$
    
    **第三步（右端是两个负数之积）**：$c_2-1<0$，而 $\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k=\alpha_k\nabla f(\boldsymbol{x}_k)^T\boldsymbol{d}_k<0$（下降方向乘正数），故右端严格大于 $0$，即 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$。
    
    **结论**：$\boldsymbol{s}_k^T\boldsymbol{y}_k\ge(c_2-1)\nabla f(\boldsymbol{x}_k)^T\boldsymbol{s}_k>0$，配合正定的初始矩阵即可望保持拟牛顿矩阵正定。$\square$
    
## 3. 秩一修正与 BFGS 公式

最朴素的更新是秩一修正（SR1 公式）$\boldsymbol{B}_{k+1}=\boldsymbol{B}_k+a\boldsymbol{u}\boldsymbol{u}^T$：代入割线方程得 $a(\boldsymbol{u}^T\boldsymbol{s}_k)\boldsymbol{u}=\boldsymbol{y}_k-\boldsymbol{B}_k\boldsymbol{s}_k$，取 $\boldsymbol{u}=\boldsymbol{y}_k-\boldsymbol{B}_k\boldsymbol{s}_k$、$a=1/(\boldsymbol{u}^T\boldsymbol{s}_k)$ 即可。但 $\boldsymbol{u}^T\boldsymbol{s}_k$ 的符号无法控制，即使 $\boldsymbol{B}_k$ 正定、曲率条件成立，更新后的 $\boldsymbol{B}_{k+1}$ 仍可能不正定，故实际算法很少单独使用 SR1，主流做法是秩二修正。

!!! abstract "定义 3.1（BFGS 公式）"
    设曲率条件 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$ 成立。称
    
    $$\boldsymbol{B}_{k+1}=\boldsymbol{B}_k+\frac{\boldsymbol{y}_k\boldsymbol{y}_k^T}{\boldsymbol{y}_k^T\boldsymbol{s}_k}-\frac{\boldsymbol{B}_k\boldsymbol{s}_k\boldsymbol{s}_k^T\boldsymbol{B}_k}{\boldsymbol{s}_k^T\boldsymbol{B}_k\boldsymbol{s}_k}$$
    
    为 **BFGS 公式**（Broyden–Fletcher–Goldfarb–Shanno），它是对 $\boldsymbol{B}_k$ 的秩二修正；记 $\rho_k=1/(\boldsymbol{y}_k^T\boldsymbol{s}_k)$、$\boldsymbol{V}_k=\boldsymbol{I}-\rho_k\boldsymbol{s}_k\boldsymbol{y}_k^T$，由 Sherman–Morrison–Woodbury 公式可得逆矩阵形式
    
    $$\boldsymbol{H}_{k+1}=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^T+\rho_k\boldsymbol{s}_k\boldsymbol{s}_k^T .$$
    
    与之对偶的是 DFP 公式（对 $\boldsymbol{H}_k$ 作秩二修正）；Powell 在二次函数上的试验表明 DFP 所需迭代步数可比 BFGS 多数十倍，故实践中几乎总用 BFGS。
    
## 4. BFGS 保持正定

!!! abstract "命题 4.1"
    设 $\boldsymbol{B}_k$（等价地 $\boldsymbol{H}_k$）正定，且曲率条件 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$ 成立，则按 BFGS 公式更新得到的 $\boldsymbol{B}_{k+1}$ 与 $\boldsymbol{H}_{k+1}$ 都正定。
    
??? note "证明"
    **要证**：$\boldsymbol{H}_{k+1}=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^T+\rho_k\boldsymbol{s}_k\boldsymbol{s}_k^T$ 正定，从而 $\boldsymbol{B}_{k+1}$ 也正定。
    
    **已知**：$\boldsymbol{B}_k$（等价地 $\boldsymbol{H}_k$）正定、曲率条件 $\boldsymbol{s}_k^T\boldsymbol{y}_k>0$、定义 5.2 的 $\rho_k=1/(\boldsymbol{y}_k^T\boldsymbol{s}_k)$ 与 $\boldsymbol{V}_k=\boldsymbol{I}-\rho_k\boldsymbol{s}_k\boldsymbol{y}_k^T$，以及 Sherman–Morrison–Woodbury 给出的 $\boldsymbol{H}_{k+1}=\boldsymbol{B}_{k+1}^{-1}$。
    
    **第一步（$\rho_k>0$：曲率条件保证第二个二次型非负）**：由 $\boldsymbol{y}_k^T\boldsymbol{s}_k=\boldsymbol{s}_k^T\boldsymbol{y}_k>0$ 得 $\rho_k>0$，故 $\rho_k(\boldsymbol{s}_k^T\boldsymbol{w})^2\ge0$ 对任意 $\boldsymbol{w}$ 成立，这是第三步「两项都为零」推理的基础。
    
    **第二步（把二次型拆开，说明它非负）**：注意 $\boldsymbol{w}^T\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^T\boldsymbol{w}=(\boldsymbol{V}_k^T\boldsymbol{w})^T\boldsymbol{H}_k(\boldsymbol{V}_k^T\boldsymbol{w})$，故
    
    $$\boldsymbol{w}^T\boldsymbol{H}_{k+1}\boldsymbol{w}=(\boldsymbol{V}_k^T\boldsymbol{w})^T\boldsymbol{H}_k(\boldsymbol{V}_k^T\boldsymbol{w})+\rho_k(\boldsymbol{s}_k^T\boldsymbol{w})^2\ge0 .$$
    
    **第三步（若为零则两项为零，导出 $\boldsymbol{w}=\boldsymbol{0}$ 的矛盾）**：第二项为零给出 $\boldsymbol{s}_k^T\boldsymbol{w}=0$，于是 $\boldsymbol{V}_k^T\boldsymbol{w}=\boldsymbol{w}-\rho_k\boldsymbol{y}_k(\boldsymbol{s}_k^T\boldsymbol{w})=\boldsymbol{w}$，代回第一项得 $\boldsymbol{w}^T\boldsymbol{H}_k\boldsymbol{w}=0$；而 $\boldsymbol{H}_k$ 正定、$\boldsymbol{w}\ne\boldsymbol{0}$，矛盾。故 $\boldsymbol{H}_{k+1}\succ0$，其逆 $\boldsymbol{B}_{k+1}=\boldsymbol{H}_{k+1}^{-1}$ 亦正定。
    
由命题 2.1 与命题 4.1，BFGS 配 Wolfe 线搜索能始终保持拟牛顿矩阵正定，因而方向总是下降的——这正是它实用的原因。BFGS 还有一个变分解释：$\boldsymbol{H}_{k+1}$ 是问题 $\min_{\boldsymbol{H}}\|\boldsymbol{H}-\boldsymbol{H}_k\|_W$（约束 $\boldsymbol{H}=\boldsymbol{H}^T$、$\boldsymbol{H}\boldsymbol{y}_k=\boldsymbol{s}_k$）的解，其中 $\|\boldsymbol{H}\|_W=\|W^{1/2}HW^{1/2}\|_F$ 且 $W$ 满足 $W\boldsymbol{s}_k=\boldsymbol{y}_k$：在所有满足割线方程的对称矩阵中取离 $\boldsymbol{H}_k$ 最近的一个，加权范数的选择使该公式同样具有仿射不变性。

## 5. 收敛速率、L-BFGS 与三类方法的对比

拟牛顿法只用海瑟矩阵的近似，因此速度上低一档：它一般只能做到 Q-超线性。全局收敛与速率的结论如下。

!!! abstract "定理 5.1"
    设 $f$ 二阶连续可微，下水平集 $L=\{\boldsymbol{x}:f(\boldsymbol{x})\le f(\boldsymbol{x}_0)\}$ 凸，且存在 $m,M>0$ 使 $m\|\boldsymbol{z}\|^2\le\boldsymbol{z}^T\nabla^2f(\boldsymbol{x})\boldsymbol{z}\le M\|\boldsymbol{z}\|^2$ 对一切 $\boldsymbol{x}\in L$、$\boldsymbol{z}\in\mathbb{R}^n$ 成立。若初始矩阵 $\boldsymbol{B}_0$ 对称正定，则 BFGS 格式结合 Wolfe 线搜索的拟牛顿算法全局收敛到 $f$ 的极小点 $\boldsymbol{x}^*$。进一步，若点列 $\{\boldsymbol{x}_k\}$ 收敛到 $\boldsymbol{x}^*$ 且 $\nabla^2f(\boldsymbol{x}^*)$ 对称正定，则存在 $0\le c<1$ 与 $K$ 使 $f(\boldsymbol{x}_{k+1})-f(\boldsymbol{x}^*)\le c^{k-K+1}\big(f(\boldsymbol{x}_K)-f(\boldsymbol{x}^*)\big)$，即 Q-线性收敛；若再要求 $\nabla^2f$ 在 $\boldsymbol{x}^*$ 处 Lipschitz 连续，则 $\lim_{k\to\infty}\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^*\|/\|\boldsymbol{x}_k-\boldsymbol{x}^*\|=0$，即 Q-超线性收敛。
    
拟牛顿类算法只用了海瑟矩阵的近似，很难达到二阶收敛速度，最多是 Q-超线性；但更新近似矩阵的代价远小于计算海瑟矩阵，所以在大规模问题上总开销可能远小于牛顿法。BFGS 的主要瓶颈是存储 $n\times n$ 的矩阵，于是有了有限内存版本。

!!! abstract "定义 5.1（L-BFGS）"
    只保留最近 $m$ 组点差与梯度差。利用定义 3.1 的紧凑形式
    
    $$\boldsymbol{H}_{k+1}=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^T+\rho_k\boldsymbol{s}_k\boldsymbol{s}_k^T ,\qquad \rho_k=\frac{1}{\boldsymbol{y}_k^T\boldsymbol{s}_k},\quad \boldsymbol{V}_k=\boldsymbol{I}-\rho_k\boldsymbol{s}_k\boldsymbol{y}_k^T ,$$
    
    $\boldsymbol{H}_k$ 完全由 $\{ (\boldsymbol{s}_i,\boldsymbol{y}_i)\}_{i=k-m}^{k-1}$ 与一个初始矩阵 $\boldsymbol{H}^{(0)}$ 递推确定。不形成 $\boldsymbol{H}_k$、而用这 $m$ 组数据递推计算 $\boldsymbol{d}_k=-\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$（双循环递推，two-loop recursion）的算法称为 **L-BFGS**（limited-memory BFGS），存储量为 $\mathcal{O}(mn)$，每步计算量为 $\mathcal{O}(mn)$；每步之后删去最旧的 $(\boldsymbol{s}_{k-m},\boldsymbol{y}_{k-m})$、存入新的 $(\boldsymbol{s}_k,\boldsymbol{y}_k)$。

最后把三类方法放在一起对比。**梯度法**每步只需 $\mathcal{O}(n)$ 次运算、存储 $\mathcal{O}(n)$，但收敛是 Q-线性的，速率由条件数决定（[经典牛顿法](newton-classical.md) 的命题 1.1），病态问题上步数可达 $\mathcal{O}(\kappa)$ 量级。**经典牛顿法**每步要形成海瑟矩阵并解一个 $n$ 阶线性方程组，代价 $\mathcal{O}(n^3)$，换来局部 Q-二次收敛，迭代次数与条件数几乎无关，却要求初值足够近、海瑟矩阵正定。**BFGS / L-BFGS** 介于两者之间：每步 $\mathcal{O}(n^2)$（L-BFGS 为 $\mathcal{O}(mn)$），收敛 Q-超线性。一个算例很能说明问题：极小化 $c^T\boldsymbol{x}-\sum_{i=1}^{500}\ln(b_i-\boldsymbol{a}_i^T\boldsymbol{x})$（$n=100$）时，BFGS 的迭代次数多于牛顿法，但每步只需 $\mathcal{O}(n^2)$，故达到同样精度所需的总时间反而可能更少。

## 例题

!!! example "例 1（一次 BFGS 更新）"
    设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}$，$Q=\operatorname{diag}(1,2)$，$\boldsymbol{x}_0=(1,1)^T$，$\boldsymbol{B}_0=\boldsymbol{I}$，第一步用精确线搜索。求 $\boldsymbol{s}_0$、$\boldsymbol{y}_0$ 与更新后的 $\boldsymbol{B}_1$，并验证割线方程。
    
??? note "解答"
    $\nabla f(\boldsymbol{x}_0)=Q\boldsymbol{x}_0=(1,2)^T$，$\boldsymbol{d}_0=-\nabla f(\boldsymbol{x}_0)=-(1,2)^T$。精确线搜索步长为 $-\frac{\nabla f^T\boldsymbol{d}_0}{\boldsymbol{d}_0^TQ\boldsymbol{d}_0}=\frac{5}{9}$，故 $\boldsymbol{x}_1=\big(\frac49,-\frac19\big)^T$，从而
    
    $$\boldsymbol{s}_0=\boldsymbol{x}_1-\boldsymbol{x}_0=\Big(-\frac59,-\frac{10}9\Big)^T,\qquad \boldsymbol{y}_0=Q\boldsymbol{s}_0=\Big(-\frac59,-\frac{20}9\Big)^T .$$
    
    此时 $\boldsymbol{y}_0^T\boldsymbol{s}_0=\frac{25}9>0$、$\boldsymbol{s}_0^T\boldsymbol{B}_0\boldsymbol{s}_0=\frac{125}{81}$，代入定义 3.1 的公式得
    
    $$\boldsymbol{B}_1=\frac1{45}\begin{pmatrix}41&2\\2&89\end{pmatrix},\qquad \boldsymbol{B}_1\boldsymbol{s}_0=\frac1{45}\Big(-\frac{225}9,-\frac{900}9\Big)^T=\Big(-\frac59,-\frac{20}9\Big)^T=\boldsymbol{y}_0 ,$$
    
    割线方程成立；再用 $\boldsymbol{B}_1$ 作方向、精确线搜索走一步，即得 $\boldsymbol{x}_2=(0,0)^T$。对 $n$ 元正定二次函数，BFGS 配精确线搜索至多 $n$ 步终止，本例 $n=2$ 恰好两步。
    
## 习题

1. 证明：对一维问题，BFGS 公式退化为 $\boldsymbol{B}_{k+1}=y_k/s_k$（梯度差商）。
2. 说明这个一维近似在二次函数上一步即得精确的二阶导数。

??? note "习题答案"
    **1.** 一维时 $\boldsymbol{y}_k\boldsymbol{y}_k^T/(\boldsymbol{y}_k^T\boldsymbol{s}_k)=y_k^2/(s_ky_k)=y_k/s_k$，而 $\boldsymbol{B}_k\boldsymbol{s}_k\boldsymbol{s}_k^T\boldsymbol{B}_k/(\boldsymbol{s}_k^T\boldsymbol{B}_k\boldsymbol{s}_k)=B_k^2s_k^2/(B_ks_k^2)=B_k$，故 $B_{k+1}=B_k+y_k/s_k-B_k=y_k/s_k$。
    
    **2.** 对 $f(x)=\frac12ax^2+bx$ 有 $y_k=a(x_{k+1}-x_k)=as_k$，故 $B_1=a$，一步即得精确的二阶导数。
    
## 相关页面

- 概览：[牛顿法](newton.md)
- 同组：[经典牛顿法与局部二次收敛](newton-classical.md)、[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)
- 栏目索引：[最优化](index.md)
- 前置：[梯度下降法](gradient-descent.md)（Wolfe 准则与条件数）、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 应用：[随机优化算法](sgd.md)、[方差缩减与前沿](variance-reduction.md)
- 对照：[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)
