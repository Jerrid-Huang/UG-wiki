# 数学物理方程与定解问题

数学物理方程把物理规律翻译成偏微分方程：弦的振动、热的传导、静电场与电磁波，最终都归结为少数几类方程。本页给出偏微分方程的基本概念与三类典型二阶线性方程，讨论定解条件的提法、方程的分类与特征线，并介绍贯穿全课程的叠加原理与齐次化原理。

!!! tip "前置与后续"
    前置：多元函数微分学与向量分析（梯度、散度、Laplace 算子）。后续：[分离变量法](separation.md)与[积分变换方法与 Green 函数](integral-transform.md)给出两类主要解法；特殊函数出现于高维区域上的分离变量，见[特殊函数](special-functions.md)；积分变换的基础见[拉普拉斯变换](laplace-transform.md)。

## 1. 偏微分方程的基本概念

!!! abstract "定义 1.1（偏微分方程）"
    含有未知多元函数 $u(x_1,\dots,x_n)$ 及其偏导数的关系式称为**偏微分方程**（partial differential equation，PDE）。方程中出现的最高阶偏导数的阶数称为方程的**阶**（order）。若方程关于未知函数及其各阶偏导数都是一次的，则称为**线性方程**（linear equation），否则称为**非线性方程**（nonlinear equation）。
    
    只含两个自变量 $x,y$ 的二阶线性方程的一般形式是
    
    $$A u_{xx}+2B u_{xy}+C u_{yy}+D u_x+E u_y+F u=G,$$
    
    其中 $A,B,\dots,G$ 是 $x,y$ 的已知函数。当 $G\equiv0$ 时称方程**齐次**（homogeneous），否则称**非齐次**（nonhomogeneous）。

与常微分方程的通解含任意常数不同，一个二阶偏微分方程的解一般依赖于两个任意函数，一阶方程的解依赖于一个任意函数。因此方程本身不足以确定一个具体的物理过程，还必须补充描述初始状态与边界约束的条件，这正是定解条件的作用。

引入二阶线性微分算子 $L=\sum_{i,j=1}^{n}a_{ij}\dfrac{\partial^2}{\partial x_i\partial x_j}+\sum_{i=1}^{n}b_i\dfrac{\partial}{\partial x_i}+c$，方程可简写为 $Lu=f$。算子形式使叠加原理的表述非常简洁，也便于按主部系数 $a_{ij}$ 对变量更多的方程进行分类。

!!! abstract "定义 1.2（三类典型方程）"
    记 $\Delta=\sum_{i=1}^{n}\dfrac{\partial^2}{\partial x_i^2}$ 为 **Laplace 算子**（Laplace operator）。三类典型的二阶线性方程是
    
    - **波动方程**（wave equation）$u_{tt}=a^2\Delta u+f$，描述弦、膜、声波与电磁波等振动和传播过程；
    - **热传导方程**（heat equation）$u_t=a^2\Delta u+f$，描述温度、浓度等的扩散过程；
    - **拉普拉斯方程**（Laplace equation）$\Delta u=0$ 与**泊松方程**（Poisson equation）$\Delta u=f$，描述稳定场。
    
    其中 $a>0$ 为波速或扩散系数，$f$ 为外源项。波动方程与热传导方程含时间导数，称为**发展方程**（evolution equation）；拉普拉斯方程与泊松方程描述不随时间变化的稳态，称为**稳态方程**（steady-state equation）。

这三类方程之所以“典型”，不在于物理来源，而在于它们代表了二阶线性方程的三种基本结构：波动方程是双曲型，热传导方程是抛物型，拉普拉斯方程是椭圆型。物理对象千差万别，只要方程属于同一类型，定解问题的提法与解的性质就遵循相同的数学规律。

同一个方程可以描述不同的物理现象，因为方程只记录各物理量变化率之间的关系；物理内容的差异体现在系数、源项与定解条件上。例如 $a^2$ 在弦振动中是张力与线密度之比，在热传导中是热传导系数与比热、密度之比。

## 2. 方程的分类与特征线

!!! abstract "定义 2.1（二阶线性方程的分类）"
    设 $A,B,C$ 不全为零，称 $\Delta=B^2-AC$ 为方程 $A u_{xx}+2Bu_{xy}+Cu_{yy}+\cdots=0$ 的**判别式**（discriminant）。在 $A\ne0$ 的点处按 $\Delta$ 的符号把方程分为三类：
    
    - $\Delta>0$：**双曲型**（hyperbolic）；
    - $\Delta=0$：**抛物型**（parabolic）；
    - $\Delta<0$：**椭圆型**（elliptic）。
    
    当 $A=0$ 时可由 $B^2-AC$ 直接判断；分类在自变量的可逆光滑变换下保持不变。

例如 $u_{tt}-a^2u_{xx}=0$ 是双曲型，$u_t-a^2u_{xx}=0$ 是抛物型，$u_{xx}+u_{yy}=0$ 是椭圆型，这与第 1 节三类典型方程的命名一致。

分类决定了解的性质与适用的解法：双曲型方程具有有限传播速度与实特征线，抛物型方程具有无限传播速度与平滑效应，椭圆型方程的解由边界值整体决定。正因如此，后文才分别用行波法、分离变量法和积分变换法处理不同类型的问题。

!!! abstract "定理 2.1（特征线与标准型）"
    方程的特征方程为
    
    $$A\,\mathrm{d}y^2-2B\,\mathrm{d}x\,\mathrm{d}y+C\,\mathrm{d}x^2=0,$$
    
    其积分曲线称为**特征线**（characteristic curve）。当 $A\ne0$ 时，沿特征线有
    
    $$\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{B\pm\sqrt{B^2-AC}}{A}.$$
    
    取特征线为新的坐标曲线，可把方程的主部化为标准型：双曲型为 $u_{\xi\eta}=\cdots$（或 $u_{\xi\xi}-u_{\eta\eta}=\cdots$），抛物型为 $u_{\eta\eta}=\cdots$，椭圆型为 $u_{\xi\xi}+u_{\eta\eta}=\cdots$。

??? note "证明"
    **要证**：判别式 $B^2-AC$ 的符号在可逆坐标变换下不变；取特征线为坐标曲线时，双曲型的主部化为 $u_{\xi\eta}$、抛物型化为 $u_{\eta\eta}$、椭圆型化为 $u_{\xi\xi}+u_{\eta\eta}$。
    
    设作可逆变换 $\xi=\xi(x,y)$，$\eta=\eta(x,y)$。由链式法则，
    
    $$u_{xx}=u_{\xi\xi}\xi_x^2+2u_{\xi\eta}\xi_x\eta_x+u_{\eta\eta}\eta_x^2+\cdots,$$
    
    其余二阶导数有类似的表达式。代入原方程后，主部中 $u_{\xi\xi}$ 与 $u_{\eta\eta}$ 的系数分别为
    
    $$A'=A\xi_x^2+2B\xi_x\xi_y+C\xi_y^2,\qquad C'=A\eta_x^2+2B\eta_x\eta_y+C\eta_y^2.$$
    
    直接计算可得 $B'^2-A'C'=(B^2-AC)(\xi_x\eta_y-\xi_y\eta_x)^2$，故可逆变换不改变类型。要使 $A'=0$，只需 $\xi(x,y)=c$（$c$ 为常数）的曲线满足 $A\,\mathrm{d}y^2-2B\,\mathrm{d}x\,\mathrm{d}y+C\,\mathrm{d}x^2=0$。沿 $\xi(x,y)=c$ 有 $\mathrm{d}y/\mathrm{d}x=-\xi_x/\xi_y$，代入即得特征方程的两个斜率。双曲型有两个实特征族，取 $\xi,\eta$ 分别沿两族为常数，得 $A'=C'=0$，主部只剩 $u_{\xi\eta}$；抛物型只有一个实特征族，取 $\xi$ 沿它，再由判别式为零得 $B'=0$，主部只剩 $u_{\eta\eta}$；椭圆型没有实特征线，但特征方程给出共轭复值函数，取其实部与虚部作 $\xi,\eta$，得 $A'=C'$、$B'=0$，主部为 $u_{\xi\xi}+u_{\eta\eta}$。$\square$

## 3. 定解条件与定解问题

!!! abstract "定义 3.1（初始条件与边界条件）"
    描述整个物理过程的偏微分方程称为**泛定方程**（governing equation），为确定唯一解而补充的条件称为**定解条件**（auxiliary conditions）。常见定解条件有两类。
    
    **初始条件**（initial condition）给出未知函数及其对时间的各阶导数在初始时刻的值。波动方程关于 $t$ 是二阶的，需要两个初始条件 $u|_{t=0}=\varphi$、$u_t|_{t=0}=\psi$；热传导方程关于 $t$ 是一阶的，只需一个初始条件 $u|_{t=0}=\varphi$。
    
    **边界条件**（boundary condition）给出未知函数在区域边界 $\partial\Omega$ 上的约束，最一般的形式为
    
    $$\alpha u+\beta\frac{\partial u}{\partial n}\Big|_{\partial\Omega}=g.$$
    
    当 $\beta=0$ 时称为**第一类边界条件**（Dirichlet 条件），当 $\alpha=0$ 时称为**第二类边界条件**（Neumann 条件），当 $\alpha\beta\ne0$ 时称为**第三类边界条件**（Robin 条件）。右端 $g\equiv0$ 时边界条件是齐次的。

!!! abstract "定义 3.2（定解问题的提法与适定性）"
    只含初始条件的定解问题称为**初值问题**（initial value problem）或**柯西问题**（Cauchy problem）；只含边界条件的称为**边值问题**（boundary value problem）；同时含初始条件与边界条件的称为**混合问题**（mixed problem）。
    
    若定解问题的解存在、唯一，并且当定解条件作微小扰动时解的变化也微小（连续依赖），则称该问题在 **Hadamard 意义下适定**（well-posed）。存在性、唯一性与稳定性缺一不可。

边界条件有明确的物理含义：第一类条件固定边界上的函数值（固定端位移、给定表面温度），第二类条件给定法向导数（绝热、自由端），第三类条件描述边界与外界按比例交换（如 Newton 冷却）。只有边界条件提得恰当，定解问题才可能适定。

三类方程常见的定解问题提法如下：

- 波动方程：无界区域提柯西问题（两个初始条件），有界区域提混合问题（两个初始条件加边界条件）；
- 热传导方程：无界区域只需一个初始条件，有界区域提混合问题（一个初始条件加边界条件）；
- 拉普拉斯方程与泊松方程：不含时间，只提边值问题。

## 4. 叠加原理与齐次化原理

!!! abstract "定理 4.1（叠加原理）"
    设 $L$ 是线性偏微分算子，$L u_i=f_i$（$i=1,\dots,n$），则对任意常数 $c_i$ 有
    
    $$L\Bigl(\sum_{i=1}^{n}c_i u_i\Bigr)=\sum_{i=1}^{n}c_i f_i.$$
    
    若 $u_i$ 满足齐次方程 $L u_i=0$，则任意线性组合仍是齐次方程的解；若 $u$ 是非齐次方程的一个特解、$v$ 是齐次方程的解，则 $u+v$ 仍是非齐次方程的解。对一致收敛的级数与积分，只要允许微分与求和（积分）交换次序，结论同样成立。

!!! abstract "定理 4.2（齐次化原理）"
    设 $v(x,t;\tau)$ 对每个参数 $\tau$ 满足齐次方程与零初始条件
    
    $$v_{tt}=a^2\Delta v\quad(t>\tau),\qquad v(x,\tau;\tau)=0,\quad v_t(x,\tau;\tau)=f(x,\tau),$$
    
    则非齐次波动方程的零初始问题
    
    $$u_{tt}=a^2\Delta u+f(x,t),\qquad u(x,0)=0,\quad u_t(x,0)=0$$
    
    的解为
    
    $$u(x,t)=\int_0^t v(x,t;\tau)\,\mathrm{d}\tau.$$
    
    对热传导方程有类似结论：若 $v_t=a^2\Delta v$（$t>\tau$）、$v(x,\tau;\tau)=f(x,\tau)$，则 $u=\int_0^t v\,\mathrm{d}\tau$ 满足 $u_t=a^2\Delta u+f$ 且 $u(x,0)=0$。

齐次化原理与叠加原理把非齐次问题拆成点源或冲量问题，这一思想在[积分变换方法与 Green 函数](integral-transform.md)中发展为基本解方法：先求点源的响应，再对源分布积分。

??? note "证明"
    **要证**：$u(x,t)=\int_0^t v(x,t;\tau)\,\mathrm{d}\tau$ 满足 $u_{tt}=a^2\Delta u+f(x,t)$ 与零初始条件 $u(x,0)=u_t(x,0)=0$。
    
    记 $u(x,t)=\int_0^t v(x,t;\tau)\,\mathrm{d}\tau$。由含参变量积分的求导法则，
    
    $$u_t=v(x,t;t)+\int_0^t v_t(x,t;\tau)\,\mathrm{d}\tau=\int_0^t v_t(x,t;\tau)\,\mathrm{d}\tau,$$
    
    因为 $v(x,t;t)=v(x,\tau;\tau)\big|_{\tau=t}=0$。再求一次导数得
    
    $$u_{tt}=v_t(x,t;t)+\int_0^t v_{tt}(x,t;\tau)\,\mathrm{d}\tau=f(x,t)+a^2\Delta\int_0^t v\,\mathrm{d}\tau=f+a^2\Delta u.$$
    
    又 $u(x,0)=\int_0^0 v\,\mathrm{d}\tau=0$，$u_t(x,0)=\int_0^0 v_t\,\mathrm{d}\tau=0$，故 $u$ 确实是原非齐次问题的解。热传导情形同理，只是对 $t$ 的导数为一阶。$\square$

## 例题

!!! example "例 1.1（弦的横振动方程）"
    设一条均匀弦的线密度为 $\rho$，张力为 $T$，在平衡位置附近作微小横振动，受垂直于弦身的分布外力 $F(x,t)$。导出弦的位移 $u(x,t)$ 所满足的方程。

!!! abstract "命题 1.3（弦的横振动方程）"
    设均匀弦的线密度为 $\rho$、张力为 $T$（小振动下其大小保持不变），弦在平衡位置附近作微小横振动，受垂直于弦身、沿弦长线密度为 $F(x,t)$ 的外力，位移为 $u(x,t)$。则 $u$ 满足一维波动方程
    
    $$u_{tt}=a^2u_{xx}+f(x,t),\qquad a^2=\frac{T}{\rho},\quad f=\frac{F}{\rho}.$$

??? note "推导"
    **目标**：导出弦的位移 $u(x,t)$ 所满足的方程，即 $u_{tt}=a^2u_{xx}+f$，其中 $a^2=T/\rho$、$f=F/\rho$。
    
    取长为 $\Delta x$ 的小段，两端张力沿切线方向。小振动假设下弦几乎不伸长，张力大小 $T$ 为常数。两端张力的竖直分量之差为
    
    $$T\bigl(u_x(x+\Delta x,t)-u_x(x,t)\bigr)\approx T u_{xx}\,\Delta x.$$
    
    这段弦的质量为 $\rho\,\Delta x$，加速度为 $u_{tt}$，外力为 $F\,\Delta x$。由牛顿第二定律，
    
    $$\rho\,\Delta x\,u_{tt}=T u_{xx}\,\Delta x+F\,\Delta x.$$
    
    两边除以 $\rho\,\Delta x$，令 $a^2=T/\rho$，即得 $u_{tt}=a^2u_{xx}+f$，其中 $f=F/\rho$。$\square$

!!! example "例 1.2（判断类型并化标准型）"
    判断方程 $u_{xx}+4u_{xy}+3u_{yy}=0$ 的类型，并求其通解。

??? note "解答"
    这里 $A=1$，$B=2$，$C=3$，判别式 $\Delta=B^2-AC=4-3=1>0$，故方程为双曲型。特征方程为
    
    $$\mathrm{d}y^2-4\,\mathrm{d}x\,\mathrm{d}y+3\,\mathrm{d}x^2=0,$$
    
    即 $(\mathrm{d}y-3\,\mathrm{d}x)(\mathrm{d}y-\mathrm{d}x)=0$，特征线为 $y-3x=c_1$ 与 $y-x=c_2$。令 $\xi=y-3x$，$\eta=y-x$，计算得
    
    $$u_{xx}=9u_{\xi\xi}+6u_{\xi\eta}+u_{\eta\eta},\quad u_{xy}=-3u_{\xi\xi}-4u_{\xi\eta}-u_{\eta\eta},\quad u_{yy}=u_{\xi\xi}+2u_{\xi\eta}+u_{\eta\eta}.$$
    
    代入原方程得 $-4u_{\xi\eta}=0$，即 $u_{\xi\eta}=0$。积分两次得
    
    $$u=F(\xi)+G(\eta)=F(y-3x)+G(y-x),$$
    
    其中 $F,G$ 为任意二次可微函数。$\square$

!!! example "例 1.3（写出定解问题）"
    长为 $l$ 的均匀细杆，侧面绝热，初始温度为 $\varphi(x)$。杆的左端温度保持为 $u_0$，右端有热流 $q(t)$ 从外界流入。写出杆内温度 $u(x,t)$ 的定解问题。

??? note "解答"
    由一维热传导方程，$u_t=a^2u_{xx}$（$0<x<l$，$t>0$），其中 $a^2=k/(c\rho)$，$k$ 为热传导系数，$c$ 为比热，$\rho$ 为密度。
    
    初始条件为 $u(x,0)=\varphi(x)$。左端温度固定，是第一类边界条件 $u(0,t)=u_0$。右端有热量流入，按 Fourier 定律，流入方向为 $-x$ 方向，热流密度为 $k u_x(l,t)$，故 $k u_x(l,t)=q(t)$，这是第二类边界条件。于是定解问题为
    
    $$\begin{cases}u_t=a^2u_{xx},&0<x<l,\ t>0,\\ u(x,0)=\varphi(x),&0\le x\le l,\\ u(0,t)=u_0,\quad k u_x(l,t)=q(t),&t>0.\end{cases}$$
    
    这是混合问题。$\square$

!!! example "例 1.4（齐次化原理的应用）"
    求解无界弦的非齐次初值问题
    
    $$u_{tt}=a^2u_{xx}+\sin x,\qquad u(x,0)=0,\quad u_t(x,0)=0.$$

??? note "解答"
    对参数 $\tau$，先解齐次方程 $v_{tt}=a^2v_{xx}$，$v(x,\tau;\tau)=0$，$v_t(x,\tau;\tau)=\sin x$。由达朗贝尔公式，
    
    $$v(x,t;\tau)=\frac{1}{2a}\int_{x-a(t-\tau)}^{x+a(t-\tau)}\sin s\,\mathrm{d}s=\frac{\sin x}{a}\sin\bigl(a(t-\tau)\bigr).$$
    
    由齐次化原理，
    
    $$u(x,t)=\int_0^t\frac{\sin x}{a}\sin\bigl(a(t-\tau)\bigr)\,\mathrm{d}\tau=\frac{\sin x}{a^2}\bigl(1-\cos at\bigr).$$
    
    直接验证：$u_{tt}=\sin x\cos at$，$a^2u_{xx}=-\sin x(1-\cos at)$，二者之差 $u_{tt}-a^2u_{xx}=\sin x$，且初始条件满足。$\square$

## 习题

1. 判断方程 $u_{xx}+2u_{xy}+u_{yy}=0$ 的类型，并求其通解。
2. 写出长为 $l$ 的两端固定弦的自由振动混合问题；若初始位移为 $\varphi(x)$、初始速度为 $\psi(x)$，说明初始条件的个数为什么是两个。
3. 设 $u_1,u_2$ 分别满足 $L u_1=f_1$、$L u_2=f_2$，证明 $u_1+u_2$ 满足 $L u=f_1+f_2$。
4. 利用齐次化原理求解 $u_t=a^2u_{xx}+e^{-t}\sin x$（$0<x<\pi$），$u(0,t)=u(\pi,t)=0$，$u(x,0)=0$。

??? note "习题答案"
    **1.** $A=1$，$B=1$，$C=1$，$\Delta=1-1=0$，为抛物型。特征方程 $(\mathrm{d}y-\mathrm{d}x)^2=0$，只有一族特征线 $y-x=c$。令 $\xi=y-x$，$\eta=x$，则 $u_x=-u_{\xi}+u_{\eta}$，$u_{xx}=u_{\xi\xi}-2u_{\xi\eta}+u_{\eta\eta}$，$u_{xy}=-u_{\xi\xi}+u_{\xi\eta}$，$u_{yy}=u_{\xi\xi}$。代入得 $u_{\eta\eta}=0$，积分得 $u=F(\xi)+\eta G(\xi)=F(y-x)+xG(y-x)$。
    
    **2.** 定解问题为 $u_{tt}=a^2u_{xx}$（$0<x<l$），$u(0,t)=u(l,t)=0$，$u(x,0)=\varphi(x)$，$u_t(x,0)=\psi(x)$。因为波动方程关于 $t$ 是二阶的，确定二阶常微分方程的解需要两个初始条件，偏微分方程沿时间方向也是如此。
    
    **3.** 由 $L$ 的线性性，$L(u_1+u_2)=Lu_1+Lu_2=f_1+f_2$。
    
    **4.** 相应齐次问题的本征函数为 $\sin nx$，本征值为 $n^2$。设 $u=\sum T_n(t)\sin nx$，代入得 $T_n'+a^2n^2T_n=\delta_{n1}e^{-t}$，$T_n(0)=0$。解得 $T_1=\dfrac{e^{-t}-e^{-a^2t}}{a^2-1}$，其余 $T_n=0$，故 $u(x,t)=\dfrac{e^{-t}-e^{-a^2t}}{a^2-1}\sin x$（$a\ne1$）。

## 相关页面

- 先修：[拉普拉斯变换](laplace-transform.md)、[复积分与 Cauchy 定理](integration.md)
- 后续：[分离变量法](separation.md)、[特殊函数](special-functions.md)、[积分变换方法与 Green 函数](integral-transform.md)
- 数值视角：[常微分方程数值解](../numerical-analysis/ode.md)
- 物理应用：[薛定谔方程与一维定态问题](../../physics/quantum/schrodinger.md)

## 教材出处

教材：*数学物理方法*（严镇军），第 8 章“数学物理中的偏微分方程”，PDF p.203–232。
