# 内点法

内点法把不等式约束"藏进"目标函数：用一个在可行域边界趋于无穷的障碍函数把所有迭代点挡在可行域内部，再让障碍的权重逐步增大，使解沿着一条称为**中心路径**的曲线逼近原问题的最优点。Boyd 与 Vandenberghe 的第 11 章把这条思路写成了可实现的算法，并给出多项式复杂度的证明。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md)（内点、相对内点）、[凸函数](convex-functions.md)（Newton 法所需的二阶条件）、[对偶理论](duality.md)（弱对偶与互补松弛）、[牛顿法](newton.md)（每次外层迭代要求的无约束子问题）。后续：[交替方向乘子法](admm.md) 与[增广拉格朗日函数法](alm.md) 是另一条处理约束的路线。

## 1. 障碍函数与中心路径

!!! abstract "定义 1.1（对数障碍与障碍问题）"
    设凸问题只有不等式约束 $f_i(\boldsymbol{x})\le 0\ (i=1,\dots,m)$，且存在严格内点。**对数障碍**定义为

    $$\phi(\boldsymbol{x})=-\sum_{i=1}^{m}\log\bigl(-f_i(\boldsymbol{x})\bigr),\qquad \operatorname{dom}\phi=\{\boldsymbol{x}:f_i(\boldsymbol{x})<0,\ i=1,\dots,m\}.$$

    对参数 $t>0$，**障碍问题**是

    $$\minimize\quad t f_0(\boldsymbol{x})+\phi(\boldsymbol{x}),$$

    其唯一最优解记作 $\boldsymbol{x}^*(t)$；所有 $\boldsymbol{x}^*(t)$ 构成的集合称为**中心路径**。

$t$ 的角色是"用多大的力把解从边界推回来"：$t$ 小的时候障碍项占主导，解停在可行域中央（解析中心）；$t\to\infty$ 时障碍项相对变弱，$\boldsymbol{x}^*(t)$ 沿中心路径趋向原问题的最优点。下面的定理把这一点量化成对偶间隙。

!!! abstract "定理 1.1（中心路径上的对偶间隙）"
    设 $\boldsymbol{x}^*(t)$ 是障碍问题的最优解，定义

    $$\lambda_i^*(t)=-\frac{1}{t\,f_i(\boldsymbol{x}^*(t))}>0,\qquad \nu^*(t)=\frac{1}{t}\nabla f_0(\boldsymbol{x}^*(t)),$$

    则 $(\lambda^*(t),\nu^*(t))$ 是原问题的对偶可行点，且对偶间隙恰为

    $$f_0(\boldsymbol{x}^*(t))-g(\lambda^*(t),\nu^*(t))=\frac{m}{t}.$$

??? note "证明"
    **要证**：$(\lambda^*(t),\nu^*(t))$ 对偶可行，且间隙等于 $m/t$。

    **已知**：障碍问题最优性条件（对 $\boldsymbol{x}^*(t)$ 求梯度为零）

    $$t\nabla f_0(\boldsymbol{x}^*(t))-\sum_{i=1}^{m}\frac{\nabla f_i(\boldsymbol{x}^*(t))}{f_i(\boldsymbol{x}^*(t))}=\boldsymbol{0};$$

    以及 Lagrange 对偶函数 $g(\lambda,\nu)=\inf_{\boldsymbol{x}}\bigl[f_0(\boldsymbol{x})+\sum_i\lambda_if_i(\boldsymbol{x})+\nu^\top(A\boldsymbol{x}-\boldsymbol{b})\bigr]$。

    **第一步（把最优性条件改写成乘子形式）**：把上式除以 $t$，并令 $\lambda_i^*=-1/(t f_i(\boldsymbol{x}^*(t)))$，即得
    
    $$\nabla f_0(\boldsymbol{x}^*(t))+\sum_{i=1}^{m}\lambda_i^*(t)\nabla f_i(\boldsymbol{x}^*(t))+\nu^*(t)=\boldsymbol{0}.$$
    
    这说明 $\boldsymbol{x}^*(t)$ 是 Lagrange 函数在 $(\lambda^*(t),\nu^*(t))$ 处的驻点。

    **第二步（对偶可行性）**：由 $f_i(\boldsymbol{x}^*(t))<0$ 与 $t>0$，有 $\lambda_i^*(t)>0$；等式约束乘子 $\nu^*(t)$ 无符号要求；故 $(\lambda^*,\nu^*)$ 对偶可行，$g(\lambda^*,\nu^*)$ 有限。

    **第三步（用驻点把间隙算出来）**：在驻点处 Lagrange 函数取到该乘子下的下确界（凸问题一阶条件充分），于是
    
    $$g(\lambda^*,\nu^*)=f_0(\boldsymbol{x}^*(t))+\sum_{i=1}^{m}\lambda_i^*(t)f_i(\boldsymbol{x}^*(t)).$$
    
    代入 $\lambda_i^*f_i(\boldsymbol{x}^*(t))=-1/t$，右端和式为 $-m/t$，故
    
    $$f_0(\boldsymbol{x}^*(t))-g(\lambda^*,\nu^*)=\frac{m}{t}.\quad\square$$

**结论**：$t=m/\varepsilon$ 时中心路径上已有一个对偶间隙不超过 $\varepsilon$ 的点——这就是障碍法"外层加 $t$、内层解无约束问题"的全部依据。

## 2. 用 Newton 法求解障碍问题

障碍问题本身就是无约束（在 $\operatorname{dom}\phi$ 内）凸问题，因此在每个外层迭代里用 Newton 法即可。收敛性由 **Newton 减量**控制。

!!! abstract "定义 2.1（Newton 减量）"
    设 $f$ 二阶可微、$\nabla^2f(\boldsymbol{x})\succ0$，Newton 方向 $\Delta\boldsymbol{x}_{\mathrm{nt}}=-\nabla^2f(\boldsymbol{x})^{-1}\nabla f(\boldsymbol{x})$，**Newton 减量**定义为

    $$\lambda(\boldsymbol{x})^2=\nabla f(\boldsymbol{x})^{\top}\nabla^2f(\boldsymbol{x})^{-1}\nabla f(\boldsymbol{x}).$$

!!! abstract "定理 2.1（减量作为次优性的界）"
    若 $f$ 是自和谐（self-concordant）函数，则 $f(\boldsymbol{x})-\inf f\ \le\ \lambda(\boldsymbol{x})^2/2$；当 $\lambda(\boldsymbol{x})^2/2\le\varepsilon$ 时迭代停止即可保证 $\varepsilon$-次优。

??? note "证明"
    **要证**：$\lambda(\boldsymbol{x})^2/2$ 是 $f(\boldsymbol{x})$ 与最优值之差的上界。

    **已知**：Newton 方向使二次模型 $\hat f(\boldsymbol{x}+\boldsymbol{v})=f+\nabla f^\top\boldsymbol{v}+\tfrac12\boldsymbol{v}^\top\nabla^2f\,\boldsymbol{v}$ 取到最小值 $f-\lambda^2/2$；自和谐函数的性质：对任意 $\boldsymbol{v}$，$f(\boldsymbol{x}+\boldsymbol{v})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^\top\boldsymbol{v}+\frac{\|\boldsymbol{v}\|_{\nabla^2f}^2}{1+\|\boldsymbol{v}\|_{\nabla^2f}}$。

    **第一步（二次模型的极小值）**：令 $\nabla\hat f=0$ 得 $\boldsymbol{v}=\Delta\boldsymbol{x}_{\mathrm{nt}}$，代回得 $\hat f_{\min}=f(\boldsymbol{x})-\tfrac12\lambda(\boldsymbol{x})^2$。

    **第二步（自和谐的全局下界）**：取 $\|\boldsymbol{v}\|_{\nabla^2f}=\lambda(\boldsymbol{x})$，上式给出 $f(\boldsymbol{x}+\boldsymbol{v})\ge f(\boldsymbol{x})-\lambda^2+\lambda^2/(1+\lambda)$；对所有 $\boldsymbol{v}$ 取下确界，即得 $f(\boldsymbol{x})-\inf f\le\tfrac12\lambda^2$。$\square$

实务中并不严格依赖自和谐：外层只要把障碍问题解到中等精度（减量小于某个阈值），总复杂度仍是 $\mathcal{O}(\sqrt{m}\log(1/\varepsilon))$ 量级。

## 3. 障碍法（外层迭代）

!!! abstract "命题 3.1（障碍法的迭代格式）"
    取初始严格可行点 $\boldsymbol{x}^{(0)}$、初始参数 $t_0>0$、放大因子 $\mu>1$。外层循环：

    1. 以 $\boldsymbol{x}^{(k-1)}$ 为初值，用 Newton 法解 $\min\ tf_0+\phi$，直到减量小于阈值；
    2. 令 $\boldsymbol{x}^{(k)}=\boldsymbol{x}^*(t_k)$，$t_{k+1}=\mu t_k$。

    当对偶间隙 $m/t_k\le\varepsilon$ 时停止。

??? note "推导"
    **目标**：说明为什么"内层只解到中等精度"不破坏外层收敛。

    **已知**：定理 1.1 给出间隙 $m/t$；Newton 减量给出次优性的界（定理 2.1）。

    **第一步（间隙的作用）**：外层每轮 $t_k$ 增大 $\mu$ 倍，间隙按 $1/\mu$ 缩小，故达到 $\varepsilon$ 需要 $\log_\mu(m/(\varepsilon t_0))$ 轮。

    **第二步（内层的"热启动"）**：$\boldsymbol{x}^*(t_{k+1})$ 与 $\boldsymbol{x}^*(t_k)$ 的距离在自和谐度量下有界，故内层从上一轮的解出发只需常数次 Newton 步；把内层精度固定为某个小常数，总步数就是 $\mathcal{O}(\sqrt{m}\log(1/\varepsilon))$。

    **第三步（$\mu$ 的取舍）**：$\mu$ 接近 $1$ 时每轮容易、但轮数多；$\mu$ 取 $10$–$20$ 时实践最优。$\square$

## 4. 原始–对偶内点法

障碍法只更新原始变量，最后才从 $\lambda^*(t)$ 读出对偶变量。**原始–对偶内点法**把两者同时更新：把互补松弛 $\lambda_if_i(\boldsymbol{x})=0$ 松弛为 $\lambda_i f_i(\boldsymbol{x})=-1/t$（中心路径的代数刻画），再对扰动后的 KKT 系统做一步 Newton。

!!! abstract "定义 4.1（扰动 KKT 系统）"
    对 $t>0$，**扰动 KKT 系统**为

    $$\nabla f_0(\boldsymbol{x})+\sum_i\lambda_i\nabla f_i(\boldsymbol{x})+A^{\top}\nu=\boldsymbol{0},\qquad \lambda_i f_i(\boldsymbol{x})=-\frac{1}{t},\qquad f_i(\boldsymbol{x})\le 0,\ \lambda_i\ge 0 .$$

    其解正是中心路径上的点 $(\boldsymbol{x}^*(t),\lambda^*(t),\nu^*(t))$。

??? note "推导"
    **目标**：说明原始–对偶 Newton 步与障碍法 Newton 步等价。

    **已知**：中心路径的代数刻画（上式）；障碍法的驻点条件（定理 1.1 第一步）。

    **第一步（消去 $\lambda$）**：由 $\lambda_i=-1/(t f_i(\boldsymbol{x}))$，第三式自动满足；把 $\lambda$ 代回第一式，得到与障碍问题完全相同的驻点方程。

    **第二步（Newton 步的差别）**：原始–对偶法对三组变量 $(\boldsymbol{x},\lambda,\nu)$ 一起线性化，得到的是 KKT 系统的 Newton 步；障碍法只对 $\boldsymbol{x}$ 线性化。二者在中心路径上给出相同的搜索方向。

    **第三步（好处）**：原始–对偶法可以直接处理不可行初值（用残差范数作 merit），并能在每步读出对偶间隙 $m/t$ 的当前值。$\square$

## 例题

!!! example "例 1（一维问题的中心路径）"
    求 $\min x^2$ s.t. $x\ge 1$（写成 $1-x\le0$），给出中心路径与对偶间隙。

??? note "解答"
    障碍 $\phi(x)=-\log(x-1)$，$t x^2-\log(x-1)$ 求导得 $2tx-\frac{1}{x-1}=0$，即 $2t x^2-2t x-1=0$，取大于 $1$ 的根
    
    $$x^*(t)=\frac{1+\sqrt{1+2/t}}{2}.$$
    
    当 $t\to\infty$ 时 $x^*\to1$。对偶间隙 $m/t=1/t$，$t=10^3$ 时约 $10^{-3}$。$\square$

!!! example "例 2（LP 的障碍法一步）"
    对 $\min -x_1-x_2$ s.t. $x_1\le1,\ x_2\le1$，写出 $t=1$ 时的障碍问题并求解。

??? note "解答"
    $\phi=-\log(1-x_1)-\log(1-x_2)$，目标 $-x_1-x_2-\log(1-x_1)-\log(1-x_2)$。两个偏导分别为 $-1+\frac{1}{1-x_1}=0$，故 $x_1=x_2=0$；这是 $t=1$ 的中心点，对偶间隙 $m/t=2$。$\square$

## 习题

1. 对 $\min x$ s.t. $x\ge 1$，验证定理 1.1 的间隙公式 $m/t$。
2. 证明：障碍问题的最优解满足 $\nabla f_0(\boldsymbol{x}^*(t))^{\top}(\boldsymbol{x}-\boldsymbol{x}^*(t))\ge 0$ 对一切可行 $\boldsymbol{x}$ 成立（即 $\boldsymbol{x}^*(t)$ 是"近似最优点"）。
3. 说明为什么 $\mu$ 取 $10$–$20$ 在实践中最优，而理论上 $\mu$ 接近 $1$ 时复杂度界最好。

??? note "习题答案"
    **1.** 障碍 $-\log(x-1)+tx$ 的驻点 $x^*=1+1/t$；对偶变量 $\lambda^*=-1/(t f)=1$，对偶函数值 $=1$，原值 $=1+1/t$，间隙 $1/t$ ✓。
    
    **2.** 由凸性 $f_0(\boldsymbol{x})\ge f_0(\boldsymbol{x}^*(t))+\nabla f_0^\top(\boldsymbol{x}-\boldsymbol{x}^*(t))$；而 $m/t$ 的间隙说明 $\boldsymbol{x}^*(t)$ 已经 $\varepsilon$-最优，内积非负即"没有下降方向"。
    
    **3.** 理论界随 $\mu\to1$ 变好，但每轮需要的内层 Newton 步数按 $1/(\mu-1)$ 增长，乘积在 $\mu\approx10$ 附近最优。$\square$

## 相关页面

- 前置：[凸集](convex-sets.md)、[凸函数](convex-functions.md)、[对偶理论](duality.md)
- 同栏目：[凸优化建模](boyd-modeling.md)、[几何规划与凸松弛](boyd-gp-relaxation.md)、[牛顿法](newton.md)
- 对照：[增广拉格朗日函数法](alm.md)、[交替方向乘子法](admm.md)

## 教材出处

教材：*Convex Optimization*（Boyd & Vandenberghe, 2004），第 11 章「Interior-point methods」，PDF p.561–643；障碍函数与中心路径见 §11.1–11.3，原始–对偶内点法见 §11.7。
