# 拟牛顿条件、BFGS 与 L-BFGS

经典牛顿法每步要形成海瑟矩阵（Hessian）并解一个 $n$ 阶方程组，代价 $\mathcal{O}(n^3)$；拟牛顿法只维护一个由梯度差累积出来的近似矩阵，把每步代价降到 $\mathcal{O}(n^2)$，截断历史后还可降到 $\mathcal{O}(mn)$。本页先给出所有拟牛顿法共同的割线方程，说明曲率条件怎样由 Wolfe 线搜索保证，再推导 BFGS 公式、证明其正定性与二次函数上的有限终止，最后给出 L-BFGS 并把它与梯度法、牛顿法对比。

!!! tip "前置与后续"
    前置：牛顿方程与局部二次收敛见[经典牛顿法与局部二次收敛](newton-classical.md)，牛顿方向何时下降见[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md) 的命题 2.1。
    后续：大规模数据上的一阶替代见[随机优化算法](sgd.md) 与[方差缩减与前沿](variance-reduction.md)；三页的总入口是[牛顿法](newton.md)。
    
## 1. 拟牛顿框架与割线方程

把 $\nabla^2 f(\boldsymbol{x}_k)$ 换成只由梯度信息构造的近似矩阵，方向就不再需要解线性方程组。要让这个近似矩阵沿着新走出的方向与真实海瑟矩阵一致，需要先写下一个共同的方程。

!!! abstract "定义 1.1（拟牛顿法）"
    设 $f$ 二阶连续可微，$\boldsymbol{B}_k\in\mathbb{R}^{n\times n}$ 对称正定，$\boldsymbol{H}_k=\boldsymbol{B}_k^{-1}$。取方向 $\boldsymbol{d}_k=-\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$，由线搜索确定 $\alpha_k>0$，并按
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k$$
    
    迭代，再用 $\boldsymbol{x}_{k+1}$ 处的梯度修正 $\boldsymbol{B}_k$ 或 $\boldsymbol{H}_k$，所得迭代称为**拟牛顿法**（quasi-Newton method）。$\boldsymbol{H}_k$ 正定保证方向下降：$\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{d}_k=-\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)<0$。
    
记 $\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$ 为**点差**，$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$ 为**梯度差**。下面把「近似矩阵沿 $\boldsymbol{s}_k$ 与海瑟矩阵一致」翻译成方程。

!!! abstract "命题 1.2（割线方程）"
    设 $f$ 二阶连续可微，$\boldsymbol{s}_k$、$\boldsymbol{y}_k$ 如正文所定义。若要求近似海瑟矩阵 $\boldsymbol{B}_{k+1}$ 沿 $\boldsymbol{s}_k$ 与 $\nabla^2 f$ 的一阶行为一致（略去 $\mathcal{O}(\|\boldsymbol{s}_k\|_2^2)$ 的余项），则它应满足
    
    $$\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k ,$$
    
    等价地，若 $\boldsymbol{B}_{k+1}$ 可逆，其逆 $\boldsymbol{H}_{k+1}=\boldsymbol{B}_{k+1}^{-1}$ 满足 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$。两个方程都称为**割线方程**（secant equation）。
    
??? note "推导"
    **要证**：从 $\nabla f$ 在 $\boldsymbol{x}_{k+1}$ 处的一阶 Taylor 展开推出 $\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k$ 与 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$。
    
    **已知**：$f$ 二阶连续可微；$\boldsymbol{s}_k=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$、$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$；$\boldsymbol{B}_{k+1}$ 在 $\boldsymbol{s}_k$ 上截断二阶余项。
    
    **第一步（在 $\boldsymbol{x}_{k+1}$ 处展开梯度）**：$\nabla f(\boldsymbol{x})=\nabla f(\boldsymbol{x}_{k+1})+\nabla^2 f(\boldsymbol{x}_{k+1})(\boldsymbol{x}-\boldsymbol{x}_{k+1})+\mathcal{O}(\|\boldsymbol{x}-\boldsymbol{x}_{k+1}\|_2^2)$。
    
    **第二步（代 $\boldsymbol{x}=\boldsymbol{x}_k$ 并移项）**：注意 $\boldsymbol{x}_k-\boldsymbol{x}_{k+1}=-\boldsymbol{s}_k$，代入得
    
    $$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)=\nabla^2 f(\boldsymbol{x}_{k+1})\boldsymbol{s}_k+\mathcal{O}(\|\boldsymbol{s}_k\|_2^2).$$
    
    **第三步（截断余项并要求 $\boldsymbol{B}_{k+1}$ 沿 $\boldsymbol{s}_k$ 复现左端）**：截去 $\mathcal{O}(\|\boldsymbol{s}_k\|_2^2)$ 得 $\boldsymbol{B}_{k+1}\boldsymbol{s}_k=\boldsymbol{y}_k$；若 $\boldsymbol{B}_{k+1}$ 可逆，左乘 $\boldsymbol{H}_{k+1}$ 得 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$。
    
    **结论**：割线方程是「近似矩阵 $\boldsymbol{B}_{k+1}$ 沿新方向 $\boldsymbol{s}_k$ 与海瑟矩阵作用一致」的代数表达，所有拟牛顿公式都从满足它的矩阵中挑选。$\square$
    
割线方程只给了 $\boldsymbol{B}_{k+1}$ 在一个方向上的约束；如何选矩阵由对称性、正定性与低秩要求决定，这正是后面 BFGS 公式的出发点。

## 2. 曲率条件与 Wolfe 线搜索

割线方程只约束 $\boldsymbol{B}_{k+1}$ 在一个方向上的作用，剩下的自由度要靠额外要求消耗。最要紧的要求是正定：只有近似矩阵正定，$\boldsymbol{d}_k$ 才必为下降方向。正定性首先要求沿 $\boldsymbol{s}_k$ 的二次型为正。

!!! abstract "定义 2.1（曲率条件）"
    若 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k>0$ 对一切 $k$ 成立，则称迭代满足**曲率条件**（curvature condition）。由割线方程 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k=\boldsymbol{s}_k^{\top}\boldsymbol{B}_{k+1}\boldsymbol{s}_k$，$\boldsymbol{B}_{k+1}$ 正定时该式自动成立，故曲率条件是正定的必要条件。
    
!!! abstract "命题 2.2（Wolfe 线搜索保证曲率条件）"
    设 $\boldsymbol{d}_k$ 是下降方向，$\alpha_k>0$ 满足[梯度下降的迭代格式与步长](gradient-descent-stepsize.md) 的定义 5.1 中 Wolfe 准则的第二式：$\nabla f(\boldsymbol{x}_k+\alpha_k\boldsymbol{d}_k)^{\top}\boldsymbol{d}_k\ge c_2\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{d}_k$，其中 $c_2\in(0,1)$。则 $\boldsymbol{s}_k=\alpha_k\boldsymbol{d}_k$ 与 $\boldsymbol{y}_k$ 满足 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k>0$。
    
??? note "推导"
    **要证**：由 Wolfe 准则的第二式推出 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k>0$。
    
    **已知**：$\boldsymbol{s}_k=\alpha_k\boldsymbol{d}_k$（$\alpha_k>0$）、$\boldsymbol{y}_k=\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)$；Wolfe 第二式 $\nabla f(\boldsymbol{x}_{k+1})^{\top}\boldsymbol{d}_k\ge c_2\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{d}_k$；$\boldsymbol{d}_k$ 下降，即 $\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{d}_k<0$。
    
    **第一步（乘 $\alpha_k$ 并把 $\boldsymbol{d}_k$ 换成 $\boldsymbol{s}_k$）**：乘正数 $\alpha_k$ 不改变不等号方向，且 $\alpha_k\boldsymbol{d}_k=\boldsymbol{s}_k$，故 $\nabla f(\boldsymbol{x}_{k+1})^{\top}\boldsymbol{s}_k\ge c_2\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{s}_k$。
    
    **第二步（两端同减 $\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{s}_k$）**：左端之差就是 $\boldsymbol{y}_k^{\top}\boldsymbol{s}_k$，故
    
    $$\boldsymbol{y}_k^{\top}\boldsymbol{s}_k\ge(c_2-1)\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{s}_k .$$
    
    **第三步（右端是两个负数之积）**：$c_2-1<0$，而 $\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{s}_k=\alpha_k\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{d}_k<0$，故 $(c_2-1)\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{s}_k>0$。
    
    **结论**：$\boldsymbol{s}_k^{\top}\boldsymbol{y}_k\ge(c_2-1)\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{s}_k>0$，Wolfe 第二式自动提供曲率条件。$\square$
    
于是只要线搜索采用 Wolfe 第二式，更新公式中的分母就在每一步为正；这正是下一节 BFGS 更新能反复保持正定的入口。

## 3. 秩一修正与 BFGS 公式

曲率条件已经保证 $\boldsymbol{y}_k^{\top}\boldsymbol{s}_k>0$；接下来的问题是在所有满足割线方程的对称矩阵中挑一个。最省事的候选是秩一修正，但它不保正定，于是主流采用秩二修正的 BFGS 公式。

先看秩一修正：取 $\boldsymbol{B}_{k+1}=\boldsymbol{B}_k+a\boldsymbol{u}\boldsymbol{u}^{\top}$，代入割线方程得 $a(\boldsymbol{u}^{\top}\boldsymbol{s}_k)\boldsymbol{u}=\boldsymbol{y}_k-\boldsymbol{B}_k\boldsymbol{s}_k$。取 $\boldsymbol{u}=\boldsymbol{y}_k-\boldsymbol{B}_k\boldsymbol{s}_k$、$a=1/(\boldsymbol{u}^{\top}\boldsymbol{s}_k)$ 即得 **SR1 公式**（symmetric rank-one update）。分母 $\boldsymbol{u}^{\top}\boldsymbol{s}_k$ 的符号不受曲率条件控制，即使 $\boldsymbol{B}_k$ 正定、$\boldsymbol{s}_k^{\top}\boldsymbol{y}_k>0$，更新后的 $\boldsymbol{B}_{k+1}$ 仍可能不正定，故 SR1 只作对照，不作默认选择。

!!! abstract "定义 3.1（BFGS 公式）"
    设 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k>0$。称
    
    $$\boldsymbol{B}_{k+1}=\boldsymbol{B}_k+\frac{\boldsymbol{y}_k\boldsymbol{y}_k^{\top}}{\boldsymbol{y}_k^{\top}\boldsymbol{s}_k}-\frac{\boldsymbol{B}_k\boldsymbol{s}_k\boldsymbol{s}_k^{\top}\boldsymbol{B}_k}{\boldsymbol{s}_k^{\top}\boldsymbol{B}_k\boldsymbol{s}_k}$$
    
    为 **BFGS 公式**（Broyden–Fletcher–Goldfarb–Shanno），它是对 $\boldsymbol{B}_k$ 的秩二修正。记 $\rho_k=1/(\boldsymbol{y}_k^{\top}\boldsymbol{s}_k)$、$\boldsymbol{V}_k=\boldsymbol{I}-\rho_k\boldsymbol{s}_k\boldsymbol{y}_k^{\top}$，由 Sherman–Morrison–Woodbury 公式得逆矩阵形式
    
    $$\boldsymbol{H}_{k+1}=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^{\top}+\rho_k\boldsymbol{s}_k\boldsymbol{s}_k^{\top}.$$
    
    与它对偶的是对 $\boldsymbol{H}_k$ 作秩二修正的 DFP 公式（Davidon–Fletcher–Powell）；实践中 BFGS 更常用。
    
这里的区别只在把更新放在 $\boldsymbol{B}_k$ 还是 $\boldsymbol{H}_k$ 上；下一节证明 BFGS 更新只要曲率条件成立就保持正定。

## 4. BFGS 保持正定

BFGS 能否实际使用，取决于它是否保持 $\boldsymbol{B}_k$（等价地 $\boldsymbol{H}_k$）正定；一旦失去正定性，$\boldsymbol{d}_k=-\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$ 就不再保证下降。

!!! abstract "命题 4.1（BFGS 保持正定）"
    设 $\boldsymbol{B}_k$ 对称正定（等价地 $\boldsymbol{H}_k=\boldsymbol{B}_k^{-1}$ 对称正定），且 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k>0$。则按定义 3.1 更新的 $\boldsymbol{H}_{k+1}$ 与 $\boldsymbol{B}_{k+1}$ 都对称正定。
    
??? note "证明"
    **要证**：由 $\boldsymbol{H}_k$ 对称正定与 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k>0$ 推出 $\boldsymbol{H}_{k+1}$ 对称正定，从而 $\boldsymbol{B}_{k+1}=\boldsymbol{H}_{k+1}^{-1}$ 也正定。
    
    **已知**：$\boldsymbol{H}_k$ 对称正定；$\rho_k=1/(\boldsymbol{y}_k^{\top}\boldsymbol{s}_k)>0$；$\boldsymbol{V}_k=\boldsymbol{I}-\rho_k\boldsymbol{s}_k\boldsymbol{y}_k^{\top}$；定义 3.1 的 $\boldsymbol{H}_{k+1}=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^{\top}+\rho_k\boldsymbol{s}_k\boldsymbol{s}_k^{\top}$。
    
    **第一步（拆二次型：两项都非负）**：对任意 $\boldsymbol{w}\in\mathbb{R}^n$，由 $\boldsymbol{w}^{\top}\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^{\top}\boldsymbol{w}=(\boldsymbol{V}_k^{\top}\boldsymbol{w})^{\top}\boldsymbol{H}_k(\boldsymbol{V}_k^{\top}\boldsymbol{w})$ 得
    
    $$\boldsymbol{w}^{\top}\boldsymbol{H}_{k+1}\boldsymbol{w}=(\boldsymbol{V}_k^{\top}\boldsymbol{w})^{\top}\boldsymbol{H}_k(\boldsymbol{V}_k^{\top}\boldsymbol{w})+\rho_k(\boldsymbol{s}_k^{\top}\boldsymbol{w})^2\ge0 .$$
    
    **第二步（若二次型为零，则两项都为零）**：第二项为零给出 $\boldsymbol{s}_k^{\top}\boldsymbol{w}=0$；于是 $\boldsymbol{V}_k^{\top}\boldsymbol{w}=\boldsymbol{w}-\rho_k\boldsymbol{y}_k(\boldsymbol{s}_k^{\top}\boldsymbol{w})=\boldsymbol{w}$，代回第一项得 $\boldsymbol{w}^{\top}\boldsymbol{H}_k\boldsymbol{w}=0$。若 $\boldsymbol{w}\ne\boldsymbol{0}$，这与 $\boldsymbol{H}_k$ 正定矛盾。
    
    **结论**：故 $\boldsymbol{H}_{k+1}\succ0$，对称性由定义直接可见，于是 $\boldsymbol{B}_{k+1}=\boldsymbol{H}_{k+1}^{-1}$ 也正定。$\square$
    
结合命题 2.2，BFGS 配 Wolfe 线搜索、从正定初始矩阵出发，每一步都保持正定，方向始终下降。

## 5. 二次函数上的有限终止

正定性保证 BFGS 能一直迭代；二次函数上还可以证明更强的结论：它会在有限步内精确到达极小点。这说明它累积的曲率信息足以在 $n$ 个独立方向上复现 $Q$，与共轭梯度法同理。

!!! abstract "定理 5.1（二次函数上的有限终止）"
    设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}Q\boldsymbol{x}+\boldsymbol{b}^{\top}\boldsymbol{x}$，$Q$ 对称正定。取任意对称正定 $\boldsymbol{B}_0$，用 BFGS 配精确线搜索，从任意 $\boldsymbol{x}_0$ 出发，至多 $n$ 步到达唯一极小点 $\boldsymbol{x}^*=-Q^{-1}\boldsymbol{b}$。
    
??? note "证明"
    **要证**：BFGS 配精确线搜索在二次函数上至多 $n$ 步终止。
    
    **已知**：$Q$ 对称正定、$f$ 是二次函数，故 $\nabla f(\boldsymbol{x})=Q\boldsymbol{x}+\boldsymbol{b}$、$\boldsymbol{y}_k=Q\boldsymbol{s}_k$；BFGS 更新（定义 3.1）与精确线搜索 $\alpha_k\boldsymbol{d}_k=\boldsymbol{s}_k$，后者给出 $\nabla f(\boldsymbol{x}_{k+1})^{\top}\boldsymbol{s}_k=0$；曲率条件 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k=\boldsymbol{s}_k^{\top}Q\boldsymbol{s}_k>0$（当 $\boldsymbol{s}_k\ne\boldsymbol{0}$），故由命题 4.1，从正定 $\boldsymbol{B}_0$ 出发各 $\boldsymbol{B}_k,\boldsymbol{H}_k$ 正定。
    
    下面用归纳法证明三条不变量：① $\boldsymbol{H}_k\boldsymbol{y}_i=\boldsymbol{s}_i$（$0\le i<k$）；② $\boldsymbol{s}_i^{\top}Q\boldsymbol{s}_j=0$（$i\ne j$，$i,j<k$）；③ $\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{s}_i=0$（$i<k$）。
    
    **第一步（基例）**：$k=1$ 时，由割线方程（命题 1.2）$\boldsymbol{H}_1\boldsymbol{y}_0=\boldsymbol{s}_0$；由精确线搜索 $\nabla f(\boldsymbol{x}_1)^{\top}\boldsymbol{s}_0=0$，故 ①③ 对 $k=1$ 成立，② 在只有一个方向时为空。
    
    **第二步（归纳：新方向与旧方向 $Q$-共轭）**：设 $k$ 时 ①②③ 成立。对 $i<k$，由 $\boldsymbol{s}_k=\alpha_k\boldsymbol{d}_k=-\alpha_k\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$ 得
    
    $$\boldsymbol{s}_k^{\top}Q\boldsymbol{s}_i=-\alpha_k\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{H}_k\boldsymbol{y}_i=-\alpha_k\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{s}_i=0,$$
    
    其中依次用了 $\boldsymbol{y}_i=Q\boldsymbol{s}_i$、①、③。故 ② 对 $k+1$ 成立。
    
    **第三步（新梯度与所有旧方向正交）**：精确线搜索给出 $\nabla f(\boldsymbol{x}_{k+1})^{\top}\boldsymbol{s}_k=0$；对 $i<k$，由 $\nabla f(\boldsymbol{x}_{k+1})-\nabla f(\boldsymbol{x}_k)=\boldsymbol{y}_k=Q\boldsymbol{s}_k$ 得
    
    $$\nabla f(\boldsymbol{x}_{k+1})^{\top}\boldsymbol{s}_i=\boldsymbol{y}_k^{\top}\boldsymbol{s}_i+\nabla f(\boldsymbol{x}_k)^{\top}\boldsymbol{s}_i=\boldsymbol{s}_k^{\top}Q\boldsymbol{s}_i=0,$$
    
    其中用了 ③ 与第二步。故 ③ 对 $k+1$ 成立。
    
    **第四步（更新仍保留全部旧割线方程）**：只需证 $\boldsymbol{H}_{k+1}\boldsymbol{y}_i=\boldsymbol{s}_i$（$i<k$），$i=k$ 由 $\boldsymbol{H}_{k+1}\boldsymbol{y}_k=\boldsymbol{s}_k$ 直接成立。对 $i<k$，第二步给出 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_i=0$ 与 $\boldsymbol{y}_k^{\top}\boldsymbol{s}_i=0$，故 $\boldsymbol{V}_k^{\top}\boldsymbol{y}_i=\boldsymbol{y}_i$、$\boldsymbol{V}_k\boldsymbol{s}_i=\boldsymbol{s}_i$；于是
    
    $$\boldsymbol{H}_{k+1}\boldsymbol{y}_i=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{V}_k^{\top}\boldsymbol{y}_i+\rho_k\boldsymbol{s}_k(\boldsymbol{s}_k^{\top}\boldsymbol{y}_i)=\boldsymbol{V}_k\boldsymbol{H}_k\boldsymbol{y}_i=\boldsymbol{V}_k\boldsymbol{s}_i=\boldsymbol{s}_i,$$
    
    其中用了 ①。故 ① 对 $k+1$ 成立。归纳完成。
    
    **第五步（终止）**：若中途 $\nabla f(\boldsymbol{x}_k)=\boldsymbol{0}$ 已终止。否则 $\boldsymbol{s}_0,\dots,\boldsymbol{s}_{n-1}$ 均非零（下降方向乘以正步长）；由 ② 它们两两 $Q$-共轭，从而是 $\mathbb{R}^n$ 中 $n$ 个线性无关向量。由 ③，$\nabla f(\boldsymbol{x}_n)$ 与它们都正交，只能为零，故 $\boldsymbol{x}_n$ 是驻点；$Q$ 正定使驻点为唯一极小点 $\boldsymbol{x}^*$。
    
    **结论**：至多 $n$ 步到达 $\boldsymbol{x}^*$。$\square$
    
定理 5.1 说明 BFGS 在二次函数上不只是收敛，而是有限步精确终止；对一般函数，同样的曲率累积只给出渐近的 $Q$-超线性，见下面的注。

!!! note "一般非线性函数上的收敛性"
    对一般非线性函数，BFGS 的保证比二次函数弱：下面给出常用的一组假设与结论。设 $f$ 为 $m$-强凸且 $L$-光滑（定义见[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 第 1 节），$\boldsymbol{B}_0$ 对称正定，BFGS 配 Wolfe 线搜索全局收敛到极小点 $\boldsymbol{x}^*$；若 $\nabla^2 f$ 在 $\boldsymbol{x}^*$ 附近 Lipschitz 连续，则 $\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^*\|_2/\|\boldsymbol{x}_k-\boldsymbol{x}^*\|_2\to0$，即迭代距离 $Q$-超线性收敛。本页不展开该结论的证明，只用定理 5.1 说明曲率信息沿迭代累积的机制。
    
## 6. L-BFGS 与三类方法的代价

BFGS 的存储与每步代价都是 $\mathcal{O}(n^2)$，$n$ 很大时仍可能成为瓶颈。L-BFGS 只保留最近 $m$ 组点差与梯度差，用它们隐式地作用 $\boldsymbol{H}_k$。

!!! abstract "定义 6.1（L-BFGS）"
    固定记忆长度 $m\ge1$，设所保留各对满足 $\boldsymbol{s}_i^{\top}\boldsymbol{y}_i>0$。只保留最近 $m$ 组 $(\boldsymbol{s}_i,\boldsymbol{y}_i)$ 与一个对称正定初始矩阵 $\boldsymbol{H}^{(0)}$，利用定义 3.1 的逆更新式把 $\boldsymbol{H}_k$ 写成 $\boldsymbol{H}^{(0)}$ 被这 $m$ 组数据依次修正的形式，但不显式形成 $\boldsymbol{H}_k$；实际只递推计算 $\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$，再取 $\boldsymbol{d}_k=-\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$。每步加入新的 $(\boldsymbol{s}_k,\boldsymbol{y}_k)$，记忆已满时删去最旧的 $(\boldsymbol{s}_{k-m},\boldsymbol{y}_{k-m})$；该算法称为 **L-BFGS**（limited-memory BFGS），计算 $\boldsymbol{H}_k\nabla f(\boldsymbol{x}_k)$ 的递推称为双循环递推（two-loop recursion），存储量与每步计算量都是 $\mathcal{O}(mn)$。
    
把 BFGS、L-BFGS 放回二阶方法的谱系，与梯度法、经典牛顿法对照：

| 方法 | 每步代价 | 存储 | 收敛性 | 主要前提 |
| :--- | :--- | :--- | :--- | :--- |
| 梯度法 | $\mathcal{O}(n)$ | $\mathcal{O}(n)$ | $Q$-线性，因子由 $\kappa$ 决定 | $f$ 强凸且光滑 |
| 经典牛顿法 | $\mathcal{O}(n^3)$ | $\mathcal{O}(n^2)$ | 局部 $Q$-二次 | 初值近、$\nabla^2f$ 正定 |
| BFGS | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ | 二次函数上至多 $n$ 步终止，渐近 $Q$-超线性 | 曲率条件、Wolfe 线搜索 |
| L-BFGS | $\mathcal{O}(mn)$ | $\mathcal{O}(mn)$ | 同 BFGS | 同 BFGS |

小规模问题用 BFGS，大规模用 L-BFGS；两者收敛阶相同，差别只在每步代价与存储。梯度法的代价最低但速率受条件数限制，经典牛顿法最快但每步最贵，BFGS 与 L-BFGS 是这两端之间的折中。

## 例题

!!! example "例 1（一次 BFGS 更新）"
    设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}Q\boldsymbol{x}$，$Q=\operatorname{diag}(1,2)$，$\boldsymbol{x}_0=(1,1)^{\top}$，$\boldsymbol{B}_0=\boldsymbol{I}$，第一步用精确线搜索。求 $\boldsymbol{s}_0$、$\boldsymbol{y}_0$ 与更新后的 $\boldsymbol{B}_1$，并验证割线方程。
    
??? note "解答"
    $\nabla f(\boldsymbol{x}_0)=Q\boldsymbol{x}_0=(1,2)^{\top}$，$\boldsymbol{d}_0=-\nabla f(\boldsymbol{x}_0)=-(1,2)^{\top}$。精确线搜索步长为 $-\frac{\nabla f^{\top}\boldsymbol{d}_0}{\boldsymbol{d}_0^{\top}Q\boldsymbol{d}_0}=\frac{5}{9}$，故 $\boldsymbol{x}_1=(\frac49,-\frac19)^{\top}$，从而
    
    $$\boldsymbol{s}_0=\boldsymbol{x}_1-\boldsymbol{x}_0=\Big(-\frac59,-\frac{10}9\Big)^{\top},\qquad \boldsymbol{y}_0=Q\boldsymbol{s}_0=\Big(-\frac59,-\frac{20}9\Big)^{\top} .$$
    
    此时 $\boldsymbol{y}_0^{\top}\boldsymbol{s}_0=\frac{25}9>0$、$\boldsymbol{s}_0^{\top}\boldsymbol{B}_0\boldsymbol{s}_0=\frac{125}{81}$，代入定义 3.1 的公式得
    
    $$\boldsymbol{B}_1=\frac1{45}\begin{pmatrix}41&2\\2&89\end{pmatrix},\qquad \boldsymbol{B}_1\boldsymbol{s}_0=\frac1{45}\Big(-\frac{225}9,-\frac{900}9\Big)^{\top}=\Big(-\frac59,-\frac{20}9\Big)^{\top}=\boldsymbol{y}_0 ,$$
    
    割线方程成立；再用 $\boldsymbol{B}_1$ 作方向、精确线搜索走一步，即得 $\boldsymbol{x}_2=(0,0)^{\top}$。对 $n$ 元正定二次函数，BFGS 配精确线搜索至多 $n$ 步终止（定理 5.1），本例 $n=2$ 恰好两步。
    
!!! example "例 2（违反 Wolfe 第二式时曲率条件失效）"
    设 $f(x)=x^3$，$x_0=-1$，取下降方向 $d_0=-\nabla f(x_0)=-3$、步长 $\alpha_0=\frac13$，于是 $x_1=-2$。求 $s_0,y_0$ 与 $s_0y_0$；再按定义 3.1 取 $B_0=1$ 计算 $B_1$，说明曲率条件为何不能省。
    
??? note "解答"
    $\nabla f(x)=3x^2$，故 $g_0=3$、$g_1=12$，$s_0=x_1-x_0=-1$，$y_0=g_1-g_0=9$，$s_0y_0=-9<0$。这一步不满足 Wolfe 第二式：$g_1d_0=-36<c_2(-9)$ 对一切 $c_2\in(0,1)$ 都成立（右端大于 $-9$，而左端为 $-36$）。
    
    $B_0=1$ 时定义 3.1 给出 $B_1=1+\frac{9^2}{-9}-\frac{1^2(-1)^2}{(-1)^2\cdot1}=1-9-1=-9<0$，更新后的矩阵不正定，下一步方向不再保证下降。这说明 $\boldsymbol{s}_k^{\top}\boldsymbol{y}_k>0$ 是命题 4.1 不可去掉的假设；Wolfe 第二式正是保证它的方式。
    
## 习题

1. 证明：对一维问题，BFGS 公式退化为 $B_{k+1}=y_k/s_k$（梯度差商）。
2. 说明这个一维近似在二次函数上一步即得精确的二阶导数。

??? note "习题答案"
    **1.** 一维时 $B_k$ 是标量，$\boldsymbol{y}_k\boldsymbol{y}_k^{\top}/(\boldsymbol{y}_k^{\top}\boldsymbol{s}_k)=y_k^2/(s_ky_k)=y_k/s_k$，而 $\boldsymbol{B}_k\boldsymbol{s}_k\boldsymbol{s}_k^{\top}\boldsymbol{B}_k/(\boldsymbol{s}_k^{\top}\boldsymbol{B}_k\boldsymbol{s}_k)=B_k^2s_k^2/(B_ks_k^2)=B_k$，故 $B_{k+1}=B_k+y_k/s_k-B_k=y_k/s_k$。
    
    **2.** 对 $f(x)=\frac12ax^2+bx$ 有 $y_k=a(x_{k+1}-x_k)=as_k$，故 $B_1=a$，一步即得精确的二阶导数。
    
## 相关页面

- 概览：[牛顿法](newton.md)；栏目索引：[最优化](index.md)
- 同组：[经典牛顿法与局部二次收敛](newton-classical.md)、[阻尼、线搜索与非精确牛顿法](newton-damped-inexact.md)
- 前置：[梯度下降法](gradient-descent.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)；应用：[随机优化算法](sgd.md)、[方差缩减与前沿](variance-reduction.md)；对照：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)
