# 基追踪与对偶视角

本组前两页给出增广拉格朗日函数法（augmented Lagrangian method，ALM）的格式与收敛性，本页看它的两个结构化出口。基追踪问题上，固定罚因子就够，子问题精确极小化时甚至有限步终止；复合凸问题上，ALM 的一步恰好是对偶目标上的一步近似点迭代，这既解释了子问题为何可以粗略求解，也给出了对偶加速的入口。

!!! tip "前置与后续"
    前置：[二次罚函数与乘子更新](alm-penalty-multiplier.md) 中的等式约束格式、[一般约束与收敛性](alm-general-constraints.md) 中的收敛性、[对偶理论](duality.md) 中的对偶函数、[共轭函数与凸性推广](convex-functions-conjugate-quasiconvex.md) 中的共轭函数、[梯度类方法与加速](gradient-accelerated.md) 中的邻近算子（proximal operator）。本页属于[增广拉格朗日函数法](alm.md) 这一组；后续：[对偶算法](dual-algorithms.md) 中的近似点方法、[交替方向乘子法](admm.md) 的变量分裂，$\ell_1$ 范数与软阈值（soft thresholding）的背景见[最小二乘问题](../numerical-linear-algebra/least-squares.md)。

## 1. 基追踪问题及其对偶

带线性等式约束的 $\ell_1$ 极小化是稀疏恢复的基本模型；它同时是 ALM 与对偶视角的交汇点：原始目标只在零点不可微，对偶的可行域则是一个盒。

!!! abstract "定义 1.1（基追踪问题及其对偶）"
    设 $A\in\mathbb{R}^{m\times n}$（$m\le n$）、$b\in\mathbb{R}^m$。**基追踪问题**（basis pursuit）为
    
    $$\min_{x\in\mathbb{R}^n}\ \|x\|_1\quad\text{s.t.}\quad Ax=b.$$
    
    它的对偶问题（写成最小化形式）是
    
    $$\min_{y\in\mathbb{R}^m}\ b^\top y\quad\text{s.t.}\quad \|A^\top y\|_\infty\le1.$$
    
    引入 $s\in\mathbb{R}^n$ 后也可写成 $\min\ b^\top y$ s.t. $A^\top y-s=0$、$\|s\|_\infty\le1$。

对偶约束把 $A^\top y$ 的每个分量限制在 $[-1,1]$，对偶目标则是线性的 $b^\top y$；下面先在原问题上写 ALM，再把这一结构放到一般复合问题中。

## 2. 增广拉格朗日函数与迭代格式

把等式约束放进增广拉格朗日函数后，子问题变为 $\ell_1$ 正则的二次极小化；保留 $\ell_1$ 项的不可微性，是用次微分读出乘子的关键。

!!! abstract "定义 2.1（基追踪问题的增广拉格朗日函数与迭代格式）"
    设罚因子 $\sigma>0$，称
    
    $$L_\sigma(x,\lambda)=\|x\|_1+\lambda^\top(Ax-b)+\frac{\sigma}{2}\|Ax-b\|_2^2,\qquad \lambda\in\mathbb{R}^m,$$
    
    为基追踪问题的**增广拉格朗日函数**（augmented Lagrangian function）。固定 $\sigma$，第 $k$ 步的更新为
    
    $$x^{k+1}=\arg\min_x\left\{\|x\|_1+\frac{\sigma}{2}\left\|Ax-b+\frac{\lambda^k}{\sigma}\right\|_2^2\right\},\qquad \lambda^{k+1}=\lambda^k+\sigma(Ax^{k+1}-b).$$
    
    这里 $x^{k+1}$ 取子问题的全局极小点，$\lambda^{k+1}$ 用约束违反度 $Ax^{k+1}-b$ 更新。

子问题仍含不可微的 $\|x\|_1$，不能只写梯度；一般情形下它是 $\ell_1$ 正则的最小二乘问题，可用[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 求解。第 2 节的格式取固定 $\sigma$，这是基追踪问题的特殊之处；一般约束下的收敛性见[一般约束与收敛性](alm-general-constraints.md)。

## 3. 乘子的次梯度刻画

第 2 节的子问题不可微，其一阶条件不再是等式，而是**次微分**（subdifferential）的包含关系；把乘子更新式代入这个包含，就得到乘子与解的次微分之间的关系。

!!! abstract "命题 3.1（乘子的次梯度刻画）"
    设 $\sigma>0$，$x^{k+1}$ 是 $L_\sigma(\cdot,\lambda^k)$ 的全局极小点，$\lambda^{k+1}=\lambda^k+\sigma(Ax^{k+1}-b)$。记 $\partial$ 为次微分，则
    
    $$-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1.$$

??? note "推导"
    **目标**：由子问题的全局极小性条件推出 $-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$，即 $\lambda^{k+1}$ 落在 $\|x^{k+1}\|_1$ 的次微分的负像上。
    
    **已知**：定义 2.1 的增广拉格朗日函数与更新式；$x^{k+1}$ 是 $L_\sigma(\cdot,\lambda^k)$ 的全局极小点；$\sigma>0$；$\|x\|_1$ 与二次项都是恰当闭凸函数。
    
    **第一步（把极小性写成次微分条件）**：$\|x\|_1$ 不可微，而 $\frac{\sigma}{2}\|Ax-b+\lambda^k/\sigma\|_2^2$ 可微，故极小点满足
    
    $$0\in\partial\|x^{k+1}\|_1+\sigma A^\top\left(Ax^{k+1}-b+\frac{\lambda^k}{\sigma}\right).$$
    
    **第二步（代入乘子更新式）**：由 $\lambda^{k+1}=\lambda^k+\sigma(Ax^{k+1}-b)$ 得 $Ax^{k+1}-b+\lambda^k/\sigma=\lambda^{k+1}/\sigma$，代入第一步并乘 $\sigma>0$，得 $0\in\partial\|x^{k+1}\|_1+A^\top\lambda^{k+1}$。
    
    **第三步（移项）**：上式即 $-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$。在 $x_i^{k+1}\ne0$ 的坐标上 $\partial|x_i|=\{\operatorname{sign}(x_i)\}$，故包含退化为等式 $(-A^\top\lambda^{k+1})_i=\operatorname{sign}(x_i^{k+1})$。
    
    **结论**：$-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$；乘子在非零分量上恰好记录解的符号。$\square$

在 $x_i^{k+1}=0$ 的坐标上只能得到 $|(A^\top\lambda^{k+1})_i|\le1$，这就是第 1 节对偶约束在乘子上的体现。

## 4. 固定罚因子与有限步终止

一般 ALM 的收敛理论允许罚因子变化；基追踪问题的结构更强：固定罚因子时，若某步原始可行，该步就自动最优，而且精确极小化时迭代有限步终止。

!!! abstract "引理 4.1（可行迭代点即最优）"
    对 $k\ge1$，设 $\sigma>0$，$x^k$ 与 $\lambda^k$ 由定义 2.1 的格式生成。若 $Ax^k=b$，则 $x^k$ 是基追踪问题的最优解。

??? note "证明"
    **要证**：对每个满足 $Ax=b$ 的 $x$，有 $\|x\|_1\ge\|x^k\|_1$。
    
    **已知**：命题 3.1 给出 $-A^\top\lambda^k\in\partial\|x^k\|_1$；$Ax=b$ 且 $Ax^k=b$。
    
    **第一步（用次梯度写凸性不等式）**：取 $s=-A^\top\lambda^k\in\partial\|x^k\|_1$，由凸性对任意 $x$ 有
    
    $$\|x\|_1\ge\|x^k\|_1+\langle s,x-x^k\rangle=\|x^k\|_1-\langle\lambda^k,A(x-x^k)\rangle.$$
    
    **第二步（用可行性消去线性项）**：$A(x-x^k)=Ax-Ax^k=b-b=0$，故 $\|x\|_1\ge\|x^k\|_1$。
    
    **结论**：$x^k$ 的目标值不超过任一可行点，因而最优。$\square$

固定 $\sigma>0$，设基追踪问题的可行域非空。按定义 2.1 的格式，若每个子问题都精确求解且从 $x^0=\lambda^0=0$ 出发，则还有一个更强的**有限步终止**事实：存在正整数 $K$，使一切 $k\ge K$ 的 $x^k$ 都是基追踪问题的最优解。这一结论的证明较长，本页不展开。

数值实验也支持固定罚因子：在 $m=512$、$n=1024$ 的随机矩阵上，对非零元比例为 $0.1$ 与 $0.2$ 的稀疏 $x_0$（令 $b=Ax_0$），固定 $\sigma=1$ 时约束违反度与到最优解的距离都能降到 $10^{-8}$ 以下。

## 5. 复合凸问题与对偶近似点算法

基追踪只是复合问题 $f(x)+h(Ax)$ 的特例。把复合项拆开，可以看到 ALM 与对偶目标上的近似点算法（proximal point algorithm，PPA）是同一件事。

!!! abstract "定义 5.1（复合凸问题及其对偶目标）"
    设 $f,h$ 是**恰当闭凸函数**（proper closed convex function），$A\in\mathbb{R}^{m\times n}$，考虑
    
    $$\min_x\ f(x)+h(Ax).$$
    
    引入 $w$ 写成 $\min_{x,w}\{f(x)+h(w):\ Ax-w=0\}$，对约束 $Ax-w=0$ 引入乘子 $y\in\mathbb{R}^m$，Lagrange 函数为
    
    $$L(x,w,y)=f(x)+h(w)+y^\top(Ax-w).$$
    
    对偶函数与对偶目标（写成最小化形式）为
    
    $$\psi(y)=\inf_{x,w}L(x,w,y)=-f^*(-A^\top y)-h^*(y),\qquad \varphi(y):=-\psi(y)=f^*(-A^\top y)+h^*(y),$$
    
    其中 $f^*,h^*$ 为**共轭函数**（conjugate function），$q^*(v)=\sup_{u}\{v^\top u-q(u)\}$；$\delta_C$ 是集合 $C$ 的**示性函数**（indicator function），在 $C$ 上取 $0$、在 $C$ 外取 $+\infty$。取 $h=\delta_{\{b\}}$ 时问题化为 $\min_x f(x)$ s.t. $Ax=b$；再取 $f=\|x\|_1$ 就回到定义 1.1，此时 $\varphi(y)=b^\top y+\delta_{[-1,1]^n}(A^\top y)$。

!!! abstract "定理 5.1（ALM 的一步是对偶目标的近似点步）"
    设 $f,h$ 是定义 5.1 中的恰当闭凸函数，$t>0$、$y\in\mathbb{R}^m$；若 $(\hat x,\hat w)$ 是
    
    $$f(x)+h(w)+y^\top(Ax-w)+\frac{t}{2}\|Ax-w\|_2^2$$
    
    的全局极小点，则
    
    $$y+t(A\hat x-\hat w)=\arg\min_u\left\{f^*(-A^\top u)+h^*(u)+\frac{1}{2t}\|u-y\|_2^2\right\}.$$
    
    右端的目标函数是恰当闭凸函数加一个强凸二次项，故极小点唯一。把 $y$ 取为 $\lambda^k$、$t$ 取为 $\sigma$，取 $f=\|\cdot\|_1$ 与 $h=\delta_{\{b\}}$（此时 $\hat w=b$），左端就是 $\lambda^{k+1}=\lambda^k+\sigma(Ax^{k+1}-b)$：原问题的 ALM 一步正是对偶目标 $\varphi$ 上的一步近似点迭代。

??? note "证明"
    **要证**：$u=y+t(A\hat x-\hat w)$ 使 $\varphi(u)+\frac{1}{2t}\|u-y\|_2^2$ 取到极小。
    
    **已知**：$f,h$ 是恰当闭凸函数；$(\hat x,\hat w)$ 是题设增广拉格朗日函数的全局极小点；$t>0$；对恰当闭凸函数 $q$ 有次微分逆关系 $v\in\partial q(x)\iff x\in\partial q^*(v)$。
    
    **第一步（把无约束极小改写成带线性约束的极小）**：由配方
    
    $$f(x)+h(w)+y^\top(Ax-w)+\frac{t}{2}\|Ax-w\|_2^2=f(x)+h(w)+\frac{t}{2}\left\|Ax-w+\frac{y}{t}\right\|_2^2-\frac{\|y\|_2^2}{2t},$$
    
    引入残差 $r$，两个问题相差常数，极小点相同：
    
    $$\min_{x,w,r}\ f(x)+h(w)+\frac{t}{2}\|r\|_2^2\quad\text{s.t.}\quad Ax-w+\frac{y}{t}=r.$$
    
    **第二步（写出一阶条件）**：对约束乘上 $u$ 得 $f(x)+h(w)+\frac{t}{2}\|r\|_2^2+u^\top(Ax-w+y/t-r)$，最优性条件为
    
    $$A\hat x-\hat w+\frac{y}{t}=\hat r,\qquad -A^\top u\in\partial f(\hat x),\qquad u\in\partial h(\hat w),\qquad t\hat r=u.$$
    
    **第三步（用共轭的次微分逆关系改写）**：由第二、三式，$-A^\top u\in\partial f(\hat x)\iff \hat x\in\partial f^*(-A^\top u)$，$u\in\partial h(\hat w)\iff \hat w\in\partial h^*(u)$；再由第一、四式得 $A\hat x-\hat w=(u-y)/t$。
    
    **第四步（拼成右端问题的次微分条件）**：记 $\Phi(u)=f^*(-A^\top u)+h^*(u)+\frac{1}{2t}\|u-y\|_2^2$。链式法则给出 $\partial\Phi(u)=-A\partial f^*(-A^\top u)+\partial h^*(u)+(u-y)/t$。由 $\hat x\in\partial f^*(-A^\top u)$、$\hat w\in\partial h^*(u)$ 与 $(u-y)/t=A\hat x-\hat w$，有
    
    $$-A\hat x+\hat w+\frac{u-y}{t}=-A\hat x+\hat w+(A\hat x-\hat w)=0,$$
    
    故 $0\in\partial\Phi(u)$。$\Phi$ 是恰当闭凸函数，次微分条件既必要又充分，故 $u$ 是它的全局极小点。
    
    **结论**：$y+t(A\hat x-\hat w)$ 正是右端的极小点，即 ALM 的“极小化增广拉格朗日函数 + 更新乘子”一步等于对偶目标 $\varphi$ 上的一步近似点迭代。$\square$

因此，子问题只求到近似极小点时，其误差对应对偶变量的一个扰动；这也为“用近似点算法加速对偶”“允许子问题解得粗糙”提供了统一解释。

## 6. 对偶问题上的 ALM：盒投影与软阈值

第 5 节把 ALM 解释为对偶上的 PPA；反过来，也可以直接把 ALM 用在第 1 节的对偶问题上。此时约束 $A^\top y-s=0$ 的乘子记为 $\nu\in\mathbb{R}^n$，与第 2 节原问题的乘子 $\lambda\in\mathbb{R}^m$ 区分。

记第 $k$ 步的罚因子为 $\sigma_k>0$、乘子为 $\nu^k$，对偶问题的增广拉格朗日函数为

$$L_{\sigma_k}(y,s,\nu^k)=b^\top y+\nu^{k\top}(A^\top y-s)+\frac{\sigma_k}{2}\|A^\top y-s\|_2^2,\qquad \|s\|_\infty\le1.$$

其中 $s\in\mathbb{R}^n$ 是第 1 节的盒变量。固定 $y$，关于 $s$ 的极小点是盒投影：记 $z=A^\top y+\nu^k/\sigma_k$，则

$$s(y)=\Pi_{[-1,1]^n}(z),\qquad \Pi_{[-1,1]^n}(z)_i=\max\{\min\{z_i,1\},-1\}.$$

记 $\mathcal{T}(z)=\operatorname{sign}(z)\max\{|z|-1,0\}$ 为 $\ell_1$ 范数的邻近算子；把 $s(y)$ 代回，$y$ 子问题（略去与 $y$ 无关的常数）为

$$\min_y\left\{b^\top y+\frac{\sigma_k}{2}\left\|\mathcal{T}\left(A^\top y+\frac{\nu^k}{\sigma_k}\right)\right\|_2^2\right\}.$$

它的极小点记为 $y^{k+1}$（一般用内层迭代求得），随后

$$\nu^{k+1}=\nu^k+\sigma_k(A^\top y^{k+1}-s(y^{k+1}))=\sigma_k\mathcal{T}\left(A^\top y^{k+1}+\frac{\nu^k}{\sigma_k}\right).$$

投影把超出盒的分量压回 $[-1,1]$，软阈值只留下被压回的分量：对 $z=A^\top y^{k+1}+\nu^k/\sigma_k$，$\mathcal{T}(z)$ 的非零位置正好是 $|z_i|>1$ 的位置。两个闭式算子使 $s$ 与 $\nu$ 的更新很便宜，剩下的 $y$ 子问题一般没有闭式解，这正是下面例题只固定 $A^\top y^{k+1}$ 的原因。

内层子问题中的线性方程与非线性方程求解可参考[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md) 与[非线性方程求根](../numerical-analysis/nonlinear-equations.md)。

## 例题

!!! example "例 1.1（投影与软阈值的一步）"
    设 $\sigma_k=2$、$\nu^k=0$、$A^\top y^{k+1}=(0.4,-1.5,2.2,-0.3)^\top$，按对偶问题的 ALM 求 $s^{k+1}$ 与 $\nu^{k+1}$。

??? note "解答"
    记 $z=A^\top y^{k+1}+\nu^k/\sigma_k=(0.4,-1.5,2.2,-0.3)^\top$。逐分量投影得
    
    $$s^{k+1}=\Pi_{[-1,1]^4}(z)=(0.4,-1,1,-0.3)^\top.$$
    
    代入乘子更新式：
    
    $$\nu^{k+1}=\nu^k+\sigma_k(A^\top y^{k+1}-s^{k+1})=2(0,-0.5,1.2,0)^\top=(0,-1,2.4,0)^\top.$$
    
    只有被压回盒内的两个分量产生了非零乘子，它们正好是 $|z_i|>1$ 的分量，也即 $\mathcal{T}(z)$ 的非零分量。
    
    **结论**：$\nu^{k+1}=(0,-1,2.4,0)^\top=\sigma_k\mathcal{T}(z)$，$\|s^{k+1}\|_\infty=1$。$\square$

!!! example "例 1.2（定理 5.1 的两端各算一遍）"
    取 $A=I$、$b=(1,2)^\top$、$f(x)=\frac12\|x\|_2^2$、$h=\delta_{\{b\}}$、$t=2$、$y=(1,-1)^\top$，验证定理 5.1 的两端给出同一个 $u$。

??? note "解答"
    $h=\delta_{\{b\}}$ 强制 $\hat w=b=(1,2)^\top$。增广拉格朗日函数关于 $x$ 的一阶条件为 $x+y+t(x-b)=0$，故
    
    $$\hat x=\frac{tb-y}{t+1}=\frac{(2,4)-(1,-1)}{3}=\left(\frac13,\frac53\right)^\top.$$
    
    左端：$y+t(A\hat x-\hat w)=(1,-1)+2\left(\left(\frac13,\frac53\right)-(1,2)\right)=\left(-\frac13,-\frac53\right)^\top$。
    
    右端：$f^*(v)=\frac12\|v\|_2^2$，故 $f^*(-u)=\frac12\|u\|_2^2$，$h^*(u)=u^\top b$；目标为 $\frac12\|u\|_2^2+u^\top b+\frac14\|u-y\|_2^2$，梯度条件 $u+b+\frac12(u-y)=0$ 给出 $u=(y-2b)/3=\left(-\frac13,-\frac53\right)^\top$，与左端相同。
    
    **结论**：两端都是 $\left(-\frac13,-\frac53\right)^\top$，它满足 $\varphi$ 的近似点条件 $u+b+\frac12(u-y)=0$。$\square$

## 习题

1. 用命题 3.1 证明 $\|A^\top\lambda^{k+1}\|_\infty\le1$，并说明 $x_i^{k+1}\ne0$ 时必有 $|(A^\top\lambda^{k+1})_i|=1$；再举例说明反过来不成立。
2. 设 $A=I$、$h=\delta_{\{b\}}$、$f(x)=\frac12\|x\|_2^2$。由定理 5.1 推出 $u=(y-tb)/(t+1)$，并从 $y^0=0$ 出发说明迭代 $y^{k+1}=(y^k-tb)/(t+1)$ 按比 $\frac{1}{t+1}$ 收敛到对偶最优解 $-b$。
3. 证明 $\mathcal{T}(z)=\operatorname{sign}(z)\max\{|z|-1,0\}$ 是 $\|\cdot\|_1$ 的邻近算子，即 $\mathcal{T}(z)=\arg\min_u\{\frac12(u-z)^2+|u|\}$。

??? note "习题答案"
    **1.** 由命题 3.1 有 $-A^\top\lambda^{k+1}\in\partial\|x^{k+1}\|_1$，而 $\partial\|x\|_1$ 是各分量次微分的直积、每个 $\partial|x_i|\subseteq[-1,1]$，其中 $x_i\ne0$ 时 $\partial|x_i|=\{\operatorname{sign}(x_i)\}$、$x_i=0$ 时 $\partial|0|=[-1,1]$。故 $\|A^\top\lambda^{k+1}\|_\infty\le1$，且 $x_i^{k+1}\ne0$ 给出 $|(A^\top\lambda^{k+1})_i|=1$。反过来不成立：取 $A^\top\lambda^{k+1}=(1,-1)^\top$、$x^{k+1}=(0,1)^\top$，则 $-A^\top\lambda^{k+1}=(-1,1)^\top\in\partial\|x^{k+1}\|_1$（第一个分量落在 $\partial|0|=[-1,1]$ 里），此时 $|(A^\top\lambda^{k+1})_1|=1$ 而 $x_1^{k+1}=0$。

    **2.** $h=\delta_{\{b\}}$ 给出 $\hat w=b$，一阶条件 $x+y+t(x-b)=0$ 解出 $\hat x=(tb-y)/(t+1)$，故 $u=y+t(\hat x-b)=(y-tb)/(t+1)$。于是迭代为 $y^{k+1}=(y^k-tb)/(t+1)$，与不动点 $-b$ 相减得 $y^{k+1}+b=(y^k+b)/(t+1)$，即按比 $\frac{1}{t+1}$ 收敛到 $-b$；而对偶目标 $\varphi(y)=\frac12\|y\|_2^2+y^\top b$ 的梯度条件 $y+b=0$ 也给出最优解 $-b$。

    **3.** 记 $F(u)=\frac12(u-z)^2+|u|$。$u>0$ 时 $F'(u)=u-z+1=0$ 给出 $u=z-1$（要求 $z>1$）；$u<0$ 时给出 $u=z+1$（要求 $z<-1$）；$u=0$ 处 $0\in\partial F(0)=\{-z\}+[-1,1]$ 等价于 $|z|\le1$。合起来正是 $\mathcal{T}(z)$。

## 相关页面

- 概览：[增广拉格朗日函数法](alm.md)
- 同组：[二次罚函数与乘子更新](alm-penalty-multiplier.md)、[一般约束与收敛性](alm-general-constraints.md)
- 后续：[对偶算法](dual-algorithms.md)、[交替方向乘子法](admm.md)
