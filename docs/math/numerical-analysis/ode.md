# 常微分方程数值解

多数初值问题写不出初等解，数值方法把导数换成差商、把区间分成网格，从初值逐步向前推进。本页先从 Euler 与 Taylor 方法出发，给出 Runge–Kutta 方法与线性多步法，再用收敛性、稳定性和刚性判据回答“步长怎么取、方法能不能用”，最后把初值问题的工具用于边值问题的打靶法。

!!! tip "前置与后续"
    前置：微积分（Taylor 展开）、[误差分析与计算机算术](error-arithmetic.md)（截断误差与舍入）、[插值法](interpolation.md)（线性多步法的插值-积分构造）、[数值积分与数值微分](numerical-integration.md)（求积公式与步长控制）、[线性方程组直接解法](linear-systems-direct.md)（隐式方法每步解方程）。延伸：[解析函数](../math-physics/analytic.md)、[数学物理方程与定解问题](../math-physics/pde-modeling.md)。

## 1. Euler 方法与 Taylor 方法

考虑初值问题（initial value problem）

$$y'=f(t,y),\qquad y(t_0)=y_0 .$$

若 $f$ 在含解曲线的条形区域内连续，且对 $y$ 满足 Lipschitz 条件 $|f(t,y_1)-f(t,y_2)|\le L|y_1-y_2|$，则解存在唯一。把导数换成前向差商，得到 **Euler 方法**（Euler's method）：

$$y_{n+1}=y_n+hf(t_n,y_n),\qquad t_n=t_0+nh .$$

几何上它是沿当前点的切线方向走一小步。每一步的“局部”误差有多大？

!!! abstract "定义 1.1（局部截断误差与方法的阶，local truncation error and order）"
    设 $y(t)$ 为真解、$y_n$ 为数值解。**局部截断误差**（local truncation error）指假定 $y_n=y(t_n)$ 时一步产生的误差：

    $$T_{n+1}=y(t_{n+1})-y_{n+1},$$

    其中 $y_{n+1}$ 表示在 $y_n=y(t_n)$ 的前提下由该方法走一步得到的值。若 $T_{n+1}=\mathcal{O}(h^{p+1})$，且**全局误差**（global error）$e_n=y(t_n)-y_n=\mathcal{O}(h^p)$，称该方法为 **$p$ 阶方法**（method of order $p$）。

由 Taylor 展开，Euler 方法的局部截断误差为

$$T_{n+1}=\frac{h^2}{2}y''(\xi_n)=\frac{h^2}{2}\big(f_t+ff_y\big)\big|_{(\xi_n,y(\xi_n))}=\mathcal{O}(h^2),$$

故 Euler 方法是一阶方法。同理，保留 $p$ 阶 Taylor 项得到 **Taylor 方法**

$$y_{n+1}=y_n+hy'_n+\frac{h^2}{2!}y''_n+\cdots+\frac{h^p}{p!}y^{(p)}_n ,$$

它是 $p$ 阶方法，但需要用 $f$ 的偏导数写出 $y^{(k)}$，高阶时表达式迅速膨胀，实用价值有限。

!!! abstract "定理 1.2（Euler 方法的全局误差界）"
    设 $f$ 关于 $y$ 满足 Lipschitz 条件（常数 $L$），初值精确 $y_0=y(t_0)$，真解在 $[t_0,t_n]$ 上二阶连续可微且 $M=\max|y''|$。则 Euler 方法的全局误差满足

    $$|e_n|=|y(t_n)-y_n|\le\frac{hM}{2L}\big(\mathrm{e}^{L(t_n-t_0)}-1\big)=\mathcal{O}(h).$$

??? note "证明"
    **要证**：$|e_n|\le\dfrac{hM}{2L}\big(\mathrm{e}^{L(t_n-t_0)}-1\big)$，从而在固定区间上全局误差为 $\mathcal{O}(h)$。

    记 $e_n=y(t_n)-y_n$。由局部截断误差与 Lipschitz 条件，

    $$|e_{n+1}|\le|e_n|+h\big|f(t_n,y(t_n))-f(t_n,y_n)\big|+\frac{h^2M}{2}\le(1+hL)|e_n|+\frac{h^2M}{2}.$$

    由 $e_0=0$ 反复代入得

    $$|e_n|\le\frac{h^2M}{2}\sum_{k=0}^{n-1}(1+hL)^k=\frac{h^2M}{2}\cdot\frac{(1+hL)^n-1}{hL}=\frac{hM}{2L}\big[(1+hL)^n-1\big].$$

    再用 $1+x\le\mathrm{e}^x$ 得 $(1+hL)^n\le\mathrm{e}^{nhL}=\mathrm{e}^{L(t_n-t_0)}$，于是

    $$|e_n|\le\frac{hM}{2L}\big(\mathrm{e}^{L(t_n-t_0)}-1\big).$$

    对固定区间，右端与 $h$ 成正比，即一阶收敛。$\square$

Euler 方法的弱点是阶数太低：误差要减小 10 倍就得把步数增加 10 倍。

## 2. Runge–Kutta 方法

Euler 方法每步只算一次 $f$、精度一阶；Taylor 方法精度高却要算导数。**Runge–Kutta 方法**（Runge–Kutta methods）在一段区间内多次调用 $f$，用这些值的加权组合去匹配 Taylor 展开，从而在不求导的前提下提高阶数。

两阶段显式公式为

$$y_{n+1}=y_n+h(\alpha_1k_1+\alpha_2k_2),\quad k_1=f(t_n,y_n),\quad k_2=f(t_n+\beta_1h,\ y_n+\beta_2hk_1).$$

其中 $\alpha_1,\alpha_2,\beta_1,\beta_2$ 为待定系数，$k_1,k_2$ 是两次 $f$ 的求值。

!!! abstract "定理 2.1（两阶段 Runge–Kutta 方法的阶条件）"
    设 $f\in C^2$。若

    $$\alpha_1+\alpha_2=1,\qquad \alpha_2\beta_1=\frac12,\qquad \alpha_2\beta_2=\frac12 ,$$

    则上述两阶段公式是二阶方法：局部截断误差为 $\mathcal{O}(h^3)$，全局误差为 $\mathcal{O}(h^2)$。

??? note "证明"
    **要证**：在上述条件下，两阶段公式满足 $T_{n+1}=\mathcal{O}(h^3)$，从而全局误差为 $\mathcal{O}(h^2)$。

    **已知**：$k_1=f(t_n,y_n)$、$k_2=f(t_n+\beta_1h,y_n+\beta_2hk_1)$，$f\in C^2$。把 $k_2$ 在 $(t_n,y_n)$ 处作 Taylor 展开：

    $$k_2=f+h(\beta_1f_t+\beta_2ff_y)+\mathcal{O}(h^2),$$

    于是

    $$y_{n+1}=y_n+h(\alpha_1+\alpha_2)f+h^2\alpha_2(\beta_1f_t+\beta_2ff_y)+\mathcal{O}(h^3).$$

    真解的 Taylor 展开为

    $$y(t_{n+1})=y_n+hf+\frac{h^2}{2}(f_t+ff_y)+\mathcal{O}(h^3).$$

    逐项比较：$h$ 项给出 $\alpha_1+\alpha_2=1$，$h^2$ 项给出 $\alpha_2\beta_1=\alpha_2\beta_2=\frac12$；此时两者之差为 $\mathcal{O}(h^3)$。按定理 1.2 同样的递推放大估计，固定区间上共 $\mathcal{O}(1/h)$ 步，累积得全局误差 $\mathcal{O}(h^2)$。$\square$

满足条件的公式不唯一：取 $\alpha_2=1$、$\beta_1=\beta_2=\frac12$ 得中点法；取 $\alpha_1=\alpha_2=\frac12$、$\beta_1=\beta_2=1$ 得改进 Euler 法（Heun 方法）。

四阶段公式最著名的是**经典四阶 Runge–Kutta 方法**（RK4）：

$$k_1=f(t_n,y_n),\quad k_2=f\big(t_n+\tfrac h2,\ y_n+\tfrac h2k_1\big),\quad k_3=f\big(t_n+\tfrac h2,\ y_n+\tfrac h2k_2\big),\quad k_4=f\big(t_n+h,\ y_n+hk_3\big),$$

$$y_{n+1}=y_n+\frac h6\big(k_1+2k_2+2k_3+k_4\big).$$

把上述逐项比较做到 $h^4$ 项，共得 8 个独立的阶条件；经典系数满足它们，故 RK4 的局部截断误差为 $\mathcal{O}(h^5)$、全局误差为 $\mathcal{O}(h^4)$。

!!! example "例 2.1（一步法的误差与阶）"
    对 $y'=y$、$y(0)=1$，用 Euler 方法在 $t=1$ 处比较 $h=0.2$ 与 $h=0.1$，并用 $h=0.2$ 比较 Heun 与 RK4。

??? note "解答"
    **解**：$y'=y$ 时 Euler 迭代为 $y_{n+1}=(1+h)y_n$，Heun 为 $y_{n+1}=\big(1+h+\frac{h^2}{2}\big)y_n$，RK4 一步满足 $y_{n+1}=\big(1+h+\frac{h^2}{2}+\frac{h^3}{6}+\frac{h^4}{24}\big)y_n$。取相应的 $n=1/h$ 步，真值 $\mathrm{e}=2.71828183$：

    | 方法 | $h$ | $y(1)$ | 误差 | 误差比 |
    | :--- | :--- | :--- | :--- | :--- |
    | Euler | $0.2$ | $2.488320$ | $-2.30\times10^{-1}$ | — |
    | Euler | $0.1$ | $2.593742$ | $-1.25\times10^{-1}$ | $1.85$ |
    | Heun | $0.2$ | $2.702708$ | $-1.56\times10^{-2}$ | — |
    | RK4 | $0.2$ | $2.718251$ | $-3.07\times10^{-5}$ | — |

    Euler 步长减半时误差约减半（比 $1.85$，理论值 $2$），符合一阶结论；同样走 5 步，RK4 的误差比 Euler 小约 4 个数量级，代价是每步 4 次 $f$ 求值（共 20 次，Euler 为 5 次）。$\square$

## 3. 线性多步法

单步法（Euler、Runge–Kutta）只用前一步的信息。若保留前面若干步的导数信息，就可按插值-积分的思路构造高阶公式：在已算出的若干节点上对 $f$ 作插值多项式，再在 $[t_n,t_{n+1}]$ 上积分。记 $f_n=f(t_n,y_n)$。

**Adams–Bashforth 方法**（显式）用 $f_n,f_{n-1},\dots$ 作插值，最简单的是二步公式

$$y_{n+1}=y_n+\frac h2(3f_n-f_{n-1}),$$

其局部截断误差为 $\frac{5}{12}h^3y'''(\xi)$。**Adams–Moulton 方法**（隐式）把 $f_{n+1}$ 也纳入插值，二步公式即梯形公式

$$y_{n+1}=y_n+\frac h2(f_{n+1}+f_n),$$

局部截断误差为 $-\frac{1}{12}h^3y'''(\xi)$，误差常数远小于同阶显式公式。隐式公式每步需解方程，可用不动点迭代（如隐式 Euler 需 $hL<1$）或 Newton 法，也可用预测-校正：先用 Adams–Bashforth 预测，再用 Adams–Moulton 校正。

一般的 $k$ 步线性多步法写成

$$\sum_{j=0}^{k}\alpha_jy_{n+j}=h\sum_{j=0}^{k}\beta_jf_{n+j},\qquad\alpha_k=1,$$

其中 $f_{n+j}=f(t_{n+j},y_{n+j})$；它的性质由特征多项式

$$\rho(\zeta)=\sum_{j=0}^{k}\alpha_j\zeta^{j},\qquad\sigma(\zeta)=\sum_{j=0}^{k}\beta_j\zeta^{j}$$

刻画。

!!! abstract "定理 3.1（线性多步法的收敛性判据）"
    线性多步法收敛（$h\to0$ 时对任意初值扰动一致收敛到真解）当且仅当同时满足**相容性**（consistency）

    $$\rho(1)=0,\qquad \rho'(1)=\sigma(1)$$

    与**零稳定性**（zero-stability，又称根条件）：$\rho$ 的根全在单位闭圆盘内，且模为 $1$ 的根都是单根。

??? note "证明"
    **要证**：线性多步法收敛当且仅当相容性与零稳定性同时成立。

    **必要性**：取 $f\equiv0$，递推式退化为 $\sum_j\alpha_jy_{n+j}=0$，其解由 $\rho$ 的根 $\zeta$ 生成，形如 $y_n=\zeta^n$。若某根满足 $|\zeta|>1$，初值的微小扰动被指数放大，不可能收敛；若 $|\zeta|=1$ 为重根，则出现形如 $n\zeta^n$ 的解，线性增长同样破坏一致收敛，故根条件必要。把 $y$、$f$ 的 Taylor 展开代入递推式，常数项与 $h$ 的一次项分别给出 $\rho(1)=0$ 与 $\rho'(1)=\sigma(1)$，故相容性必要。

    **充分性**（Dahlquist）：设相容性与根条件成立。此时方法至少一阶，记其阶为 $p\ge1$，误差 $e_n=y(t_n)-y_n$ 满足与数值方法相同的递推式，右端多出局部截断项 $\mathcal{O}(h^{p+1})$。由根条件，齐次递推的解有界，且界只依赖步数 $k$、与 $h$ 无关；于是 $n$ 步累积的误差为 $n\cdot\mathcal{O}(h^{p+1})=\mathcal{O}(h^p)$，当 $h\to0$ 时一致趋于零。$\square$

这个判据说明多步法不能任意提高阶数：高阶公式的 $\rho$ 根更多，可能逃出单位圆而破坏根条件。Adams 族的 $\rho(\zeta)=\zeta^{k-1}(\zeta-1)$ 恒满足根条件，高阶时受限的是绝对稳定区域与误差常数，故实用阶数通常不超过 5–6。

## 4. 稳定性与刚性方程

阶数只刻画 $h\to0$ 的渐近行为；$h$ 有限时还必须保证每步误差不被放大。研究稳定性的标准做法是代入测试方程。

!!! abstract "定义 4.1（绝对稳定性与 A-稳定）"
    取**测试方程**（model problem）$y'=\lambda y$（$\lambda\in\mathbb{C}$，$\mathrm{Re}\,\lambda<0$）。数值方法作用于它可写成

    $$y_{n+1}=R(h\lambda)\,y_n,$$

    称 $R$ 为**稳定函数**（stability function），集合

    $$\mathcal{R}=\{z=h\lambda\in\mathbb{C}:|R(z)|<1\}$$

    为**绝对稳定区域**（region of absolute stability）。若 $\mathcal{R}$ 包含整个左半平面 $\mathrm{Re}\,z<0$，称该方法 **A-稳定**（A-stable）。

- Euler 方法：$R(z)=1+z$，稳定区域是以 $-1$ 为心、半径 $1$ 的圆盘，即 $|1+h\lambda|<1$（负实轴上为 $|h\lambda|<2$）；
- 隐式 Euler 方法 $y_{n+1}=y_n+hf(t_{n+1},y_{n+1})$：$R(z)=\frac{1}{1-z}$，稳定区域为 $|1-z|>1$，包含整个左半平面，是 A-稳定的；
- RK4：$R(z)=1+z+\frac{z^2}{2}+\frac{z^3}{6}+\frac{z^4}{24}$，稳定区域有界，沿负实轴约 $|z|\le2.785$。

稳定性与阶数存在尖锐冲突：**Dahlquist 第二障碍**指出，A-稳定的线性多步法阶数不超过 2，且二阶 A-稳定方法中梯形公式的误差常数最小。因此高阶隐式方法只能转向 Runge–Kutta（如 Radau IIA）或允许稳定区域略小于左半平面。

**刚性方程**（stiff equations）把这一冲突推到极致：方程组同时含衰减极快的分量（对应特征值 $\mathrm{Re}\,\lambda\ll-1$）与衰减极慢的分量，二者量级相差几个数量级。真解早已进入慢变阶段，显式方法的步长却被快分量的稳定性限制锁在 $h\approx2/|\lambda_{\max}|$ 上（$|\lambda_{\max}|$ 为特征值模的最大值），算到终点需要极多步。隐式方法（隐式 Euler、BDF、Radau）允许 $h|\lambda|\gg1$ 仍保持稳定，是处理刚性问题的标准路线。

## 5. 边值问题与打靶法

两点**边值问题**（boundary value problem）给出区间两端的条件：

$$y''=f(t,y,y'),\qquad y(a)=\alpha,\quad y(b)=\beta .$$

它不能像初值问题那样从一端推下去，因为缺少 $y'(a)$。**打靶法**（shooting method）把它变回初值问题：猜一个初始斜率 $s$，解

$$y''=f(t,y,y'),\quad y(a)=\alpha,\quad y'(a)=s,$$

得到右端值 $y(b;s)$，再求根

$$\phi(s)=y(b;s)-\beta=0 .$$

于是边值问题化为一元方程求根，可用割线法或 Newton 法。

!!! abstract "定理 5.1（线性边值问题的打靶法）"
    设边值问题线性：$y''=p(t)y'+q(t)y+r(t)$，$y(a)=\alpha$、$y(b)=\beta$。以 $y(a)=\alpha$、$y'(a)=s$ 求解所得右端值为

    $$y(b;s)=s\,u(b)+v(b),$$

    其中 $u$ 解齐次初值问题 $u''=p(t)u'+q(t)u$、$u(a)=0$、$u'(a)=1$，$v$ 解 $v''=p(t)v'+q(t)v+r(t)$、$v(a)=\alpha$、$v'(a)=0$。因此当 $u(b)\neq0$ 时

    $$s^{*}=\frac{\beta-v(b)}{u(b)},$$

    且两次初值问题求解即可定出 $s^*$。

??? note "证明"
    **要证**：以 $y(a)=\alpha$、$y'(a)=s$ 求解所得右端值满足 $y(b;s)=s\,u(b)+v(b)$，从而 $u(b)\neq0$ 时 $s^*=\dfrac{\beta-v(b)}{u(b)}$ 是唯一命中解。

    由线性方程解的叠加原理，$y_s=su+v$ 仍解同一非齐次方程（$u$ 解齐次方程，$r$ 已含在 $v$ 中）。检查初值：

    $$y_s(a)=s\,u(a)+v(a)=0+\alpha=\alpha,\qquad y_s'(a)=s\,u'(a)+v'(a)=s,$$

    故 $y_s$ 正是以 $s$ 为初始斜率的解，于是 $y(b;s)=su(b)+v(b)$。令 $su(b)+v(b)=\beta$ 即得 $s^*$；当 $u(b)\neq0$ 时解唯一，而 $u(b)=0$ 时边值问题可能无解或解不唯一，打靶法失效，需改用有限差分法。$\square$

对非线性边值问题，$\phi$ 一般非线性，需迭代求解；每步都要求解一次初值问题，计算量较大，且解对初值敏感时打靶会“脱靶”。工程上更常用**有限差分法**：用中心差商离散 $y''$，得到关于节点值的三对角方程组，用追赶法求解，见 [线性方程组直接解法](linear-systems-direct.md)。

## 例题

!!! example "例 6.1（打靶法求解线性边值问题）"
    用打靶法解 $y''=y$、$y(0)=0$、$y(1)=1$。

??? note "解答"
    **解**：取 $y(0)=0$、$y'(0)=s$。方程 $y''=y$ 的通解为 $A\mathrm{e}^t+B\mathrm{e}^{-t}$；由 $y(0)=0$ 得 $B=-A$，由 $y'(0)=A-B=2A=s$ 得

    $$y(t;s)=\frac{s}{2}\big(\mathrm{e}^t-\mathrm{e}^{-t}\big)=s\sinh t .$$

    于是 $y(1;s)=s\sinh1$，令其等于 $1$ 得

    $$s^*=\frac{1}{\sinh1}=\frac{2}{\mathrm{e}-\mathrm{e}^{-1}}\approx0.850918 .$$

    真解为 $y=\sinh t/\sinh1$。这里 $u(t)=\sinh t$、$v\equiv0$，且 $u(1)=\sinh1\neq0$，与定理 5.1 一致；若用割线法，因 $\phi$ 是精确线性的，两次初值求解即可定出 $s^*$。$\square$

## 习题

1. 设 $f$ 关于 $y$ 满足 Lipschitz 条件（常数 $L$）。证明隐式 Euler 每步方程 $y_{n+1}=y_n+hf(t_{n+1},y_{n+1})$ 在 $hL<1$ 时有唯一解。
2. 对边值问题 $y''=-y$、$y(0)=0$、$y(\pi/2)=1$，用打靶法求初始斜率 $s$，并写出真解。

??? note "习题答案"
    **1.** 令 $g(y)=y_n+hf(t_{n+1},y)$，则

    $$|g(y_1)-g(y_2)|=h|f(t_{n+1},y_1)-f(t_{n+1},y_2)|\le hL|y_1-y_2| .$$

    当 $hL<1$ 时 $g$ 是压缩映射；由压缩映射原理（见 [非线性方程求根](nonlinear-equations.md)），$g$ 有唯一不动点，即每步方程有唯一解。实际求解可用不动点迭代或 Newton 法。

    **2.** 通解 $y=A\cos t+B\sin t$，由 $y(0)=0$ 得 $A=0$，故 $y'(0)=B=s$、$y=s\sin t$。令 $y(\pi/2)=s=1$ 得 $s^*=1$，真解 $y=\sin t$；此时 $u(t)=\sin t$、$u(\pi/2)=1\neq0$。

## 相关页面

- 先修：[误差分析与计算机算术](error-arithmetic.md)、[插值法](interpolation.md)、[数值积分与数值微分](numerical-integration.md)、[线性方程组直接解法](linear-systems-direct.md)
- 对照：[非线性方程求根](nonlinear-equations.md)、[函数逼近与最小二乘拟合](approximation.md)
- 背景：[解析函数](../math-physics/analytic.md)、[数学物理方程与定解问题](../math-physics/pde-modeling.md)
