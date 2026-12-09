# 常微分方程数值解

绝大多数微分方程没有初等解，所以数值方法成为主力：把导数换成差商，把区间分成网格，从初值一步步推下去。本页按阶数递增介绍 Euler 与 Taylor 方法、Runge–Kutta 方法、线性多步法（Adams 族），再讨论收敛与稳定性这一对真正决定“能不能用”的性质、刚性方程的特殊困难，最后把初值问题的工具用到边值问题的打靶法上。

!!! tip "前置与后续"
    前置：微积分（Taylor 展开）与 [误差分析与计算机算术](error-arithmetic.md)（截断误差与舍入）。后续：[数值积分与数值微分](numerical-integration.md) 中的求积与 Richardson 外推直接用于构造 Runge–Kutta 与步长控制；[线性方程组直接解法](linear-systems-direct.md) 是隐式方法每步要解的方程。复变与偏微分方程背景参见 [解析函数](../math-physics/analytic.md) 与 [数学物理方程与定解问题](../math-physics/pde-modeling.md)。
    
## 1. Euler 方法与 Taylor 方法

考虑初值问题（initial value problem）

$$y'=f(t,y),\qquad y(t_0)=y_0 .$$

若 $f$ 在条形区域内连续并对 $y$ 满足 Lipschitz 条件 $|f(t,y_1)-f(t,y_2)|\le L|y_1-y_2|$，则解存在唯一。

最直接的做法是把导数换成前向差商：

$$y_{n+1}=y_n+hf(t_n,y_n),\qquad t_n=t_0+nh .$$

这就是 **Euler 方法**（Euler's method）：几何上是沿当前点的切线方向前进一小步。它在每一步的“局部”误差是多少？

!!! abstract "定义 1.1（局部截断误差与方法的阶）"
    设 $y(t)$ 为真解，$y_n$ 为数值解。**局部截断误差**（local truncation error）指假定 $y_n=y(t_n)$ 时一步产生的误差：
    
    $$T_{n+1}=y(t_{n+1})-y_{n+1},$$
    
    其中 $y_{n+1}$ 表示以 $y_n=y(t_n)$ 为起点、由该方法走一步得到的值。
    
    若 $T_{n+1}=\mathcal{O}(h^{p+1})$，且全局误差 $y(t_n)-y_n=\mathcal{O}(h^{p})$，称该方法为 **$p$ 阶方法**（method of order $p$）。
    
由 Taylor 展开，Euler 方法的局部截断误差为

$$T_{n+1}=\frac{h^{2}}{2}y''(\xi_n)=\frac{h^{2}}{2}\Big(f_t+ff_y\Big)\Big|_{(t_n,\xi_n)}=\mathcal{O}(h^{2}),$$

故 Euler 方法是一阶方法。同理，保留 $p$ 阶 Taylor 项就得到 **Taylor 方法**

$$y_{n+1}=y_n+hy'_n+\frac{h^{2}}{2!}y''_n+\cdots+\frac{h^{p}}{p!}y^{(p)}_n$$

它是 $p$ 阶方法，代价是用 $f$ 的偏导数写出 $y^{(k)}$，高阶时表达式迅速膨胀，实用价值有限。

!!! abstract "定理 1.2（Euler 方法的全局误差界）"
    设 $f$ 关于 $y$ 满足 Lipschitz 条件（常数 $L$），真解二阶连续可微且 $M=\max_{[t_0,t_n]}|y''|$。则 Euler 方法的全局误差满足
    
    $$|y(t_n)-y_n|\le\frac{hM}{2L}\big(\mathrm{e}^{L(t_n-t_0)}-1\big)=\mathcal{O}(h).$$
    
??? note "证明"
    **要证**：$|e_n|=|y(t_n)-y_n|\le\dfrac{hM}{2L}\big(\mathrm{e}^{L(t_n-t_0)}-1\big)$，从而在固定区间上全局误差为 $\mathcal{O}(h)$。
    
    记 $e_n=y(t_n)-y_n$。由局部截断误差的定义与 Lipschitz 条件，
    
    $$|e_{n+1}|\le|e_n|+h\big|f(t_n,y(t_n))-f(t_n,y_n)\big|+\frac{h^{2}M}{2}\le(1+hL)|e_n|+\frac{h^{2}M}{2}.$$
    
    设 $e_0=0$。反复代入（或对 $n$ 归纳）得
    
    $$|e_n|\le\frac{h^{2}M}{2}\sum_{k=0}^{n-1}(1+hL)^{k}=\frac{h^{2}M}{2}\cdot\frac{(1+hL)^{n}-1}{hL}=\frac{hM}{2L}\big[(1+hL)^{n}-1\big].$$
    
    再用 $1+x\le\mathrm{e}^{x}$ 得 $(1+hL)^{n}\le\mathrm{e}^{nhL}=\mathrm{e}^{L(t_n-t_0)}$，故
    
    $$|e_n|\le\frac{hM}{2L}\big(\mathrm{e}^{L(t_n-t_0)}-1\big),$$
    
    对固定区间 $[t_0,t_n]$，右端与 $h$ 成正比，即一阶收敛。$\square$
    
Euler 方法的致命弱点是阶数太低：要把误差减小 10 倍就得把步数增加 10 倍。

!!! example "例 1.1（Euler 方法的误差与阶）"
    对 $y'=y$、$y(0)=1$，用 Euler 方法在 $t=1$ 处比较 $h=0.2$ 与 $h=0.1$ 的结果。
    
??? note "解答"
    $y'=y$ 的 Euler 迭代即 $y_{n+1}=(1+h)y_n$，故 $y_n=(1+h)^{n}$，在 $t=1$ 处 $n=1/h$：
    
    $$h=0.2:\ y=(1.2)^{5}=2.48832,\qquad h=0.1:\ y=(1.1)^{10}=2.59374 .$$
    
    真值 $\mathrm{e}=2.71828$，误差分别为 $-0.22996$ 与 $-0.12454$。步长减半，误差约减半（比 $1.85$），符合定理 1.2 的一阶结论。$\square$
    
## 2. Runge–Kutta 方法

Euler 方法只用一次 $f$ 的求值，精度一阶；Taylor 方法精度高但需要导数。**Runge–Kutta 方法**（Runge–Kutta methods）两者的优点兼取：在一段区间内多次调用 $f$，用这些值的加权组合去匹配 Taylor 展开，从而在不求导的情况下得到高阶精度。

二阶（两个阶段）的一般形式为

$$y_{n+1}=y_n+h(\alpha_1k_1+\alpha_2k_2),\quad k_1=f(t_n,y_n),\quad k_2=f(t_n+\beta_1h,\ y_n+\beta_2hk_1).$$

把 $k_2$ 在 $(t_n,y_n)$ 处展开并与真解的 Taylor 展开

$$y(t_{n+1})=y+hf+\frac{h^{2}}{2}(f_t+ff_y)+\mathcal{O}(h^{3})$$

逐项比对，得**阶条件** $\alpha_1+\alpha_2=1$、$\alpha_2\beta_1=\frac12$、$\alpha_2\beta_2=\frac12$。取 $\alpha_2=1,\beta_1=\beta_2=\frac12$ 得中点法；取 $\alpha_1=\alpha_2=\frac12,\beta_1=\beta_2=1$ 得改进 Euler 法（Heun 方法）。

四阶段最著名的是**经典四阶 Runge–Kutta 方法**（RK4）：

$$k_1=f(t_n,y_n),\quad k_2=f\Big(t_n+\frac h2,\ y_n+\frac h2k_1\Big),\quad k_3=f\Big(t_n+\frac h2,\ y_n+\frac h2k_2\Big),\quad k_4=f\big(t_n+h,\ y_n+hk_3\big),$$

$$y_{n+1}=y_n+\frac h6\big(k_1+2k_2+2k_3+k_4\big).$$

!!! abstract "定理 2.1（RK4 的阶）"
    若 $f\in C^{4}$，则经典四阶 Runge–Kutta 方法是四阶方法，即局部截断误差为 $\mathcal{O}(h^{5})$、全局误差为 $\mathcal{O}(h^{4})$。其系数满足 Butcher 阶条件
    
    $$\sum_{i}b_i=1,\quad\sum_{i}b_ic_i=\frac12,\quad\sum_{i}b_ic_i^{2}=\frac13,\quad\sum_{i,j}b_ia_{ij}c_j=\frac16,$$
    
    其中 $c_i=\sum_j a_{ij}$、$b_i$ 即权重，且更高阶条件自动满足到 $h^{5}$ 项。
    
??? note "证明"
    **要证**：经典四阶 RK 公式的局部截断误差为 $\mathcal{O}(h^{5})$、全局误差为 $\mathcal{O}(h^{4})$。完整的四阶验证要用 Butcher 有根树理论数清 8 个独立阶条件，这里先把二阶（两阶段）情形完整证一遍，看清“系数配 Taylor 项”的机制。
    
    完整证明需用 Butcher 的有根树理论。这里证二阶情形以见机制：把 $k_2=f(t_n+\beta_1h,y_n+\beta_2hk_1)$ 在 $(t_n,y_n)$ 处作二元 Taylor 展开，
    
    $$k_2=f+h(\beta_1f_t+\beta_2ff_y)+\mathcal{O}(h^{2}),$$
    
    于是
    
    $$y_{n+1}=y+h(\alpha_1+\alpha_2)f+h^{2}\alpha_2(\beta_1f_t+\beta_2ff_y)+\mathcal{O}(h^{3}).$$
    
    与真解的 $y+hf+\frac{h^{2}}{2}(f_t+ff_y)$ 逐项相等，要求
    
    $$\alpha_1+\alpha_2=1,\qquad \alpha_2\beta_1=\tfrac12,\qquad \alpha_2\beta_2=\tfrac12 .$$
    
    满足这些条件的公式局部误差为 $\mathcal{O}(h^{3})$，即二阶。RK4 的证明把 $k_1,\dots,k_4$ 展到 $h^{4}$，再与真解的 Taylor 展开逐项比较，得到 8 个独立的阶条件，验证经典系数 $a_{ij},b_i,c_i$ 满足它们即可；条件组由方程数少于未知数可知有多组解，故四阶 RK 公式不唯一。$\square$
    
!!! example "例 2.1（三种方法的误差对比）"
    对 $y'=y$、$y(0)=1$，取 $h=0.2$ 用 Euler、Heun 与 RK4 计算 $y(1)$，比较误差。
    
??? note "解答"
    结果如下（真值 $\mathrm{e}=2.71828183$）：
    
    | 方法 | $y(1)$ | 误差 |
    | :--- | :--- | :--- |
    | Euler（一阶） | $2.488320$ | $-2.30\times10^{-1}$ |
    | Heun（二阶） | $2.702708$ | $-1.56\times10^{-2}$ |
    | RK4（四阶） | $2.71825114$ | $-3.07\times10^{-5}$ |
    
    同样 5 步，RK4 的误差比 Euler 小 4 个数量级。用 $f$ 求值次数衡量：Euler 5 次、Heun 10 次、RK4 20 次，但精度提升了 $10^{4}$ 倍，性价比极高。这就是 RK4 成为“默认方法”的原因。$\square$
    
## 3. 线性多步法

单步法（Euler、RK）只用前一步信息。若保留前面若干步的导数信息，就能用**插值-积分**的思路构造高阶公式：在 $k+1$ 个点上对 $f$ 作插值多项式，再在 $[t_n,t_{n+1}]$ 上积分。

**Adams–Bashforth 方法**（Adams–Bashforth，显式）用 $f_n,f_{n-1},\dots,f_{n-k+1}$ 作插值，最简单的是二步公式

$$y_{n+1}=y_n+\frac h2\big(3f_n-f_{n-1}\big),$$

局部截断误差为 $\frac{5}{12}h^{3}y'''(\xi)$，即二阶。

**Adams–Moulton 方法**（Adams–Moulton，隐式）把 $f_{n+1}$ 也纳入插值，二步公式（即梯形公式）

$$y_{n+1}=y_n+\frac h2\big(f_{n+1}+f_n\big),$$

局部截断误差为 $-\frac{1}{12}h^{3}y'''(\xi)$，误差常数比同阶显式公式小得多。隐式公式每步需解方程（可用预测-校正：先用 AB 预测，再用 AM 校正）。

一般的 $k$ 步线性多步法可写成

$$\sum_{j=0}^{k}\alpha_jy_{n+j}=h\sum_{j=0}^{k}\beta_jf_{n+j},\qquad\alpha_k=1 .$$

它的阶数、收敛性都可由两个特征多项式刻画：

$$\rho(\zeta)=\sum_{j=0}^{k}\alpha_j\zeta^{j},\qquad\sigma(\zeta)=\sum_{j=0}^{k}\beta_j\zeta^{j}.$$

!!! abstract "定理 3.1（线性多步法的收敛性判据）"
    线性多步法收敛（对任意初值扰动，当 $h\to0$ 时数值解一致收敛到真解）的充要条件是：
    **相容性**（consistency）
    
    $$\rho(1)=0,\qquad\rho'(1)=\sigma(1);$$
    
    **零稳定性**（zero-stability，又称根条件）
    $\rho$ 的根都在单位闭圆盘内，且模为 $1$ 的根都是单根。
    
??? note "证明"
    **要证**：线性多步法收敛（$h\to0$ 时数值解一致收敛到真解，对任意初值扰动）当且仅当相容性 $\rho(1)=0$、$\rho'(1)=\sigma(1)$ 与零稳定性（$\rho$ 的根全部满足 $|\zeta|\le1$，且 $|\zeta|=1$ 的根都是单根）同时成立。
    
    先证必要性。取 $f\equiv0$，递推式退化为 $\sum_j\alpha_jy_{n+j}=0$，其解由 $\rho$ 的根 $\zeta$ 生成，形如 $y_n=\zeta^{n}$。
    
    若某根满足 $|\zeta|>1$，则初值的微小扰动被 $\zeta^{n}$ 指数放大，数值解不可能收敛；若 $|\zeta|=1$ 且为二重根，对应解形如 $n\zeta^{n}$，虽不指数增长却线性增长，同样破坏一致收敛。故根条件必要。相容性则来自“当 $h\to0$ 时必须还原为原方程”的要求：把 $y$ 与 $f$ 的 Taylor 展开代入，常数项给出 $\rho(1)=0$，$h$ 的一次项给出 $\rho'(1)=\sigma(1)$。
    
    充分性（Dahlquist）：设根条件与相容性成立。误差 $e_n=y(t_n)-y_n$ 满足与数值方法同样的递推式，右端增加局部截断项 $\mathcal{O}(h^{p+1})$；由根条件，齐次递推的解按 $n$ 的多项式增长（最多 $n$ 的幂），于是 $n$ 步累积的误差为 $n\cdot\mathcal{O}(h^{p+1})=\mathcal{O}(h^{p})$，且乘子只依赖 $k$，与 $h$ 无关，故一致收敛。$\square$
    
把显式与隐式公式配对使用，就得到**预测-校正**（predictor–corrector）格式：先用 Adams–Bashforth 二步公式预测 $\hat y_{n+1}=y_n+\frac h2(3f_n-f_{n-1})$（局部误差 $\frac{5}{12}h^{3}y'''$），再用 Adams–Moulton 二步公式（即梯形公式）把 $f_{n+1}$ 算出来校正一次。每步仍只增加一次 $f$ 求值，而两者之差 $\frac{1}{15}(y_{n+1}-\hat y_{n+1})$ 恰好给出可用的误差估计，供步长控制使用——这是早期 ODE 求解器的标准结构。

这个判据说明：多步法不能任意提高阶数。阶数越高，$\rho$ 的根越多、越可能逃出单位圆——像 Milne–Simpson 这类公式在高阶时确实会破坏根条件而失去零稳定性。Adams 族则是另一回事：它的 $\rho(\zeta)=\zeta^{k-1}(\zeta-1)$，根恒为 $1$ 与 $k-1$ 重零根，任意阶都满足根条件；高阶 Adams–Bashforth 退化的是绝对稳定区域与误差常数，所以实用阶数通常不超过 5–6。

## 4. 稳定性与刚性方程

阶数只描述 $h\to0$ 的渐近行为，实际计算中 $h$ 有限，还必须保证误差不被放大。研究稳定性的标准做法是用测试方程。

!!! abstract "定义 4.1（绝对稳定性与 A-稳定）"
    取**测试方程**（model problem）$y'=\lambda y$（$\lambda\in\mathbb{C}$，$\mathrm{Re}\lambda<0$）。数值方法作用其上必可写成
    
    $$y_{n+1}=R(h\lambda)\,y_n ,$$
    
    称 $R$ 为**稳定函数**（stability function）。集合
    
    $$\mathcal{R}=\{z=h\lambda\in\mathbb{C}:|R(z)|<1\}$$
    
    称为**绝对稳定区域**（region of absolute stability）。若 $\mathcal{R}$ 包含整个左半平面 $\mathrm{Re}z<0$，称该方法 **A-稳定**（A-stable）。
    
- Euler 方法：$R(z)=1+z$，稳定区域是以 $-1$ 为心、半径 $1$ 的圆盘，故 $|h\lambda|<2$ 才稳定；
- 后退 Euler 方法 $y_{n+1}=y_n+hf(t_{n+1},y_{n+1})$：$R(z)=\frac{1}{1-z}$，稳定区域是 $|1-z|>1$，即左半平面全含于其中，是 **A-稳定**的；
- RK4：$R(z)=1+z+\frac{z^{2}}{2}+\frac{z^{3}}{6}+\frac{z^{4}}{24}$，稳定区域有界（沿负实轴约 $|z|\le2.785$）。

稳定性与阶数存在尖锐冲突：一个著名结论（**Dahlquist 第二障碍**）指出，$A$-稳定的线性多步法阶数不超过 $2$，而二阶 $A$-稳定方法中梯形公式的误差常数最小。因此高阶隐式方法只能转向 Runge–Kutta（如 Radau IIA）或允许稳定区域略小于左半平面。

**刚性方程**（stiff equations）把这一冲突推到极致：方程组含衰减极快的分量（$\mathrm{Re}\lambda\ll-1$）与衰减极慢的分量，二者量级相差几个数量级。真解早已进入慢变阶段，但显式方法的步长被快分量的稳定性限制锁死在 $h\approx2/|\lambda_{\max}|$ 上，算到终点需要天文数字的步数。刚性问题的标准解法是隐式方法（后退 Euler、BDF、Radau），因为它们允许 $h|\lambda|\gg1$ 仍保持稳定。

!!! example "例 4.1（刚性方程上的显式与隐式）"
    对 $y'=-100y$、$y(0)=1$（真解 $\mathrm{e}^{-100t}$），比较 $h=0.1$ 时显式与隐式 Euler 的表现。
    
??? note "解答"
    显式 Euler：$y_{n+1}=y_n-100h\,y_n=(1-10)y_n=-9y_n$，故 $y_n=(-9)^{n}$。第一步就变成 $-9$，绝对值不断放大，解完全失真（$h>\frac{2}{100}=0.02$ 已越出稳定区域）。
    
    隐式 Euler：$y_{n+1}=y_n-100h\,y_{n+1}$，解出 $y_{n+1}=\frac{y_n}{1+100h}=\frac{y_n}{11}$，故 $y_n=11^{-n}$。数值解单调衰减、永不振荡，虽在 $t=0.1$ 处给出 $0.0909$（真值 $4.54\times10^{-5}$，因步长太大而精度不足），但**定性行为正确**且不爆炸。
    
    若把显式 Euler 的步长压到 $h=0.01$ 才勉强稳定，而求解区间若长到 $t=100$，代价是 $10^{4}$ 步；隐式方法用大步长只需少量步。这就是刚性问题必须用隐式方法的理由。$\square$
    
## 5. 边值问题与打靶法

两点**边值问题**（boundary value problem）给定区间两端的条件：

$$y''=f(t,y,y'),\qquad y(a)=\alpha,\quad y(b)=\beta .$$

它不能像初值问题那样“从一端推下去”，因为缺少 $y'(a)$。

**打靶法**（shooting method）的思路是把它变回初值问题：猜一个初始斜率 $s$，解初值问题

$$y''=f(t,y,y'),\quad y(a)=\alpha,\quad y'(a)=s,$$

得到右端值 $y(b;s)$，再令

$$\phi(s)=y(b;s)-\beta=0 .$$

于是边值问题化为一元方程求根，可用割线法或 Newton 法（$\phi'(s)$ 可由变分方程求得）。

!!! abstract "定理 5.1（线性边值问题的打靶法）"
    设边值问题线性：$y''=p(t)y'+q(t)y+r(t)$，$y(a)=\alpha$、$y(b)=\beta$。则 $y(b;s)$ 是 $s$ 的一次函数
    
    $$y(b;s)=s\,u(b)+v(b),$$
    
    其中 $u$ 是齐次初值问题（$u(a)=0$、$u'(a)=1$、$r\equiv0$）的解，$v$ 是（$v(a)=\alpha$、$v'(a)=0$）的解。因此只需两次初值问题求解即可定出
    
    $$s^{*}=\frac{\beta-v(b)}{u(b)}\qquad(u(b)\neq0).$$
    
??? note "证明"
    **要证**：以 $y(a)=\alpha$、$y'(a)=s$ 打靶得到的右端值 $y(b;s)$ 关于 $s$ 是一次函数 $y(b;s)=s\,u(b)+v(b)$，从而 $u(b)\neq0$ 时 $s^{*}=\dfrac{\beta-v(b)}{u(b)}$ 是唯一的命中解。
    
    由线性微分方程解的叠加原理：若 $u$ 与 $v$ 分别解同一线性方程的两个初值问题，则对任意常数 $s$，$y_s=su+v$ 仍是该方程的解（齐次项线性、非齐次项 $r$ 已包含在 $v$ 中，$u$ 满足齐次方程）。
    
    检查初值：$y_s(a)=s\,u(a)+v(a)=0+\alpha=\alpha$ ✓，$y_s'(a)=s\,u'(a)+v'(a)=s$ ✓。故 $y_s$ 正是以 $s$ 为初始斜率的解，于是 $y(b;s)=su(b)+v(b)$ 关于 $s$ 是一次函数。
    
    令 $su(b)+v(b)=\beta$ 即得 $s^{*}$；当 $u(b)\neq0$ 时解唯一。若 $u(b)=0$，说明边值问题或解不唯一、或无解，此时打靶法失效，需要改用有限差分法。$\square$
    
对非线性边值问题，$\phi(s)$ 一般非线性，需迭代求解；每步都要求解一次初值问题，计算量较大，且当解对初值敏感（打靶“脱靶”）时数值不稳定。工程上更常用**有限差分法**：用中心差商离散 $y''$，得到关于节点值的三对角方程组，用追赶法求解——这正是 [线性方程组直接解法](linear-systems-direct.md) 中 $O(n)$ 算法的用武之地。

## 例题

!!! example "例 6.1（打靶法求解线性边值问题）"
    用打靶法解 $y''=y$、$y(0)=0$、$y(1)=1$。
    
??? note "解答"
    以 $y(0)=0$、$y'(0)=s$ 解初值问题。方程 $y''=y$ 的通解为 $A\mathrm{e}^{t}+B\mathrm{e}^{-t}$，代入 $y(0)=0$ 得 $B=-A$，$y'(0)=A-B=2A=s$，故
    
    $$y(t;s)=\frac{s}{2}\big(\mathrm{e}^{t}-\mathrm{e}^{-t}\big)=s\sinh t .$$
    
    于是 $y(1;s)=s\sinh1$，令 $s\sinh1=1$ 得
    
    $$s^{*}=\frac{1}{\sinh1}=\frac{2}{\mathrm{e}-\mathrm{e}^{-1}}\approx0.850918 .$$
    
    真解为 $y=\frac{\sinh t}{\sinh1}$，与定理 5.1 的一次函数结构完全一致。若用割线法只需两次初值求解即可收敛，因为 $\phi$ 是精确线性的。$\square$
    
## 习题

1. 对 $y'=\lambda y$，写出显式与隐式 Euler 方法的稳定函数，并求各自的绝对稳定区域。
2. 证明 Heun 方法 $y_{n+1}=y_n+\frac h2\big(f_n+f(t_n+h,y_n+hf_n)\big)$ 是二阶方法。
3. 设 $y'=f(t,y)$，$f$ 满足 Lipschitz 条件。证明隐式 Euler 方法每步的方程 $y_{n+1}=y_n+hf(t_{n+1},y_{n+1})$ 当 $hL<1$ 时有唯一解。
4. 对边值问题 $y''=-y$、$y(0)=0$、$y(\pi/2)=1$，用打靶法求初始斜率 $s$，并写出真解。

??? note "习题答案"
    **1.** 显式 Euler：$y_{n+1}=(1+h\lambda)y_n$，$R(z)=1+z$，稳定区域为 $|1+z|<1$（心在 $-1$、半径 $1$ 的圆盘）。隐式 Euler：$y_{n+1}=y_n+h\lambda y_{n+1}$ 得 $R(z)=\frac{1}{1-z}$，条件 $|1-z|>1$ 即圆盘外部，包含整个左半平面，故 A-稳定。
    
    **2.** 把 $f(t_n+h,y_n+hf_n)$ 在 $(t_n,y_n)$ 展开：$f+h(f_t+ff_y)+\frac{h^{2}}{2}(f_{tt}+2ff_{ty}+f^{2}f_{yy})+\mathcal{O}(h^{3})$。于是 $y_{n+1}$ 的 $h^{3}$ 项系数为 $\frac14\big[f_{tt}+2ff_{ty}+f^{2}f_{yy}\big]$；而真解展开的 $h^{3}$ 项系数为 $\frac16\big[f_{tt}+2ff_{ty}+f^{2}f_{yy}+f_y(f_t+ff_y)\big]$，两者一般不等，故 $y_{n+1}$ 与 $y(t_{n+1})$ 之差为 $\mathcal{O}(h^{3})$，即局部误差三阶、整体二阶。
    
    **3.** 定义 $g(y)=y_n+hf(t_{n+1},y)$，则 $|g(y_1)-g(y_2)|=h|f(t_{n+1},y_1)-f(t_{n+1},y_2)|\le hL|y_1-y_2|$，即 $g$ 是压缩映射（当 $hL<1$）。由压缩映射原理（见 [非线性方程求根](nonlinear-equations.md) 定理 2.1），$g$ 有唯一不动点，即每步方程有唯一解；实际求解可用不动点迭代或 Newton 法。
    
    **4.** 通解 $y=A\cos t+B\sin t$，$y(0)=0$ 得 $A=0$，$y'(0)=B=s$，故 $y=s\sin t$。令 $y(\pi/2)=s=1$，得 $s^{*}=1$，真解 $y=\sin t$。此处 $u(t)=\sin t$、$v\equiv0$，$u(\pi/2)=1\neq0$，符合定理 5.1。
    
## 相关页面

- 先修：[误差分析与计算机算术](error-arithmetic.md)、[插值法](interpolation.md)
- 后续：[数值积分与数值微分](numerical-integration.md)（Richardson 外推与步长控制）、[线性方程组直接解法](linear-systems-direct.md)（隐式方法每步解方程）
- 同区：[非线性方程求根](nonlinear-equations.md)（隐式步的不动点迭代与打靶法的求根）、[函数逼近与最小二乘拟合](approximation.md)
- 理论背景：[解析函数](../math-physics/analytic.md)、[数学物理方程与定解问题](../math-physics/pde-modeling.md)

## 教材出处

教材：*数值分析*（Kincaid–Cheney，中文版），第 8 章“常微分方程数值解”（解的存在性与唯一性、泰勒级数方法与欧拉法、龙格–库塔方法、亚当斯–巴什福斯与亚当斯–莫尔顿公式、线性多步法的分析、局部误差与整体误差及稳定性、刚性方程与绝对稳定性区域、边值问题与打靶法、有限差分法）。扫描版无文本层，只标注章号。