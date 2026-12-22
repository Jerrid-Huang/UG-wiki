# 数学物理方程与定解问题

数学物理方程把弦振动、热传导与稳定场等物理规律写成偏微分方程（partial differential equation，PDE）。本页从物理模型与三类典型方程出发，先给出定解条件与适定性，再讨论方程分类、特征线以及叠加与齐次化原理，为分离变量法和积分变换法提供接口。

!!! tip "前置与后续"
    前置：多元函数微分学与向量分析中的梯度、散度与 Laplace 算子。后续：[分离变量法](separation.md)与[积分变换方法与 Green 函数](integral-transform.md)给出主要解法；高维区域的分离变量见[特殊函数](special-functions.md)，积分变换基础见[拉普拉斯变换](laplace-transform.md)；本区目录是[数学物理方法](index.md)。

## 1. 物理模型与三类典型方程

偏微分方程把物理量的局部守恒关系写成方程。本节先定义一般概念与线性算子，再从弦的微元模型得到波动方程，并归纳三类典型方程。

!!! abstract "定义 1.1（偏微分方程与线性性）"
    含有未知多元函数 $u(x_1,\dots,x_n)$ 及其偏导数的关系式称为**偏微分方程**（partial differential equation，PDE）；方程中最高阶偏导数的阶数称为**阶**（order）。若方程关于 $u$ 及其各阶偏导数都是一次的，则称为**线性方程**（linear equation），否则称为**非线性方程**（nonlinear equation）。只含两个自变量 $x,y$ 的二阶线性方程的一般形式为

    $$A u_{xx}+2Bu_{xy}+Cu_{yy}+Du_x+Eu_y+Fu=G,$$

    其中 $A,B,\dots,G$ 为 $x,y$ 的已知函数；$G\equiv0$ 时称为**齐次**（homogeneous），否则称为**非齐次**（nonhomogeneous）。对一般的 $n$ 元情形，记

    $$Lu=\sum_{i,j=1}^{n}a_{ij}\frac{\partial^2u}{\partial x_i\partial x_j}+\sum_{i=1}^{n}b_i\frac{\partial u}{\partial x_i}+c_0u,$$

    其中 $a_{ij},b_i,c_0$ 为已知函数，则方程可简写为 $Lu=f$，$L$ 称为线性偏微分算子。

!!! abstract "定义 1.2（三类典型方程）"
    记 $\Delta=\sum_{i=1}^{n}\dfrac{\partial^2}{\partial x_i^2}$ 为 **Laplace 算子**（Laplace operator）。三类典型的二阶线性方程是

    - **波动方程**（wave equation）$u_{tt}=a^2\Delta u+f$，描述弦、膜、声波与电磁波的振动和传播；
    - **热传导方程**（heat equation）$u_t=a^2\Delta u+f$，描述温度、浓度等的扩散；
    - **拉普拉斯方程**（Laplace equation）$\Delta u=0$ 与**泊松方程**（Poisson equation）$\Delta u=f$，描述稳定场。

    其中 $a>0$ 为波速或扩散系数，$f$ 为外源项。含时间导数的前两类称为**发展方程**（evolution equation），不含时间的拉普拉斯方程与泊松方程称为**稳态方程**（steady-state equation）。

物理建模的固定顺序是：先写均匀、小振动、绝热、线性等假设，再取微元并应用 Newton 定律或 Fourier 定律，最后写出方程并定义参数。弦振动中 $a^2=T/\rho$；一维热传导中 $a^2=k/(c\rho)$，其中 $k$ 为热传导系数、$c$ 为比热、$\rho$ 为密度。

同一个方程可以描述不同的物理现象：方程只记录各物理量变化率之间的关系，物理差异体现在系数、源项与定解条件上。

与常微分方程的通解含任意常数不同，二阶偏微分方程的通解一般含任意函数；因此方程本身不足以确定具体物理过程，还需补充定解条件。

!!! example "例 1.1（弦的横振动方程）"
    设一条均匀弦的线密度为 $\rho$、张力为 $T$，在平衡位置附近作微小横振动，受垂直于弦身的分布外力 $F(x,t)$。导出横向位移 $u(x,t)$ 满足的方程。

??? note "解答"
    **求解**：取长为 $\Delta x$ 的小段。小振动假设下弦几乎不伸长，张力大小 $T$ 为常数，两端张力沿弦的切线方向。两端张力的竖直分量之差为

    $$T\bigl(u_x(x+\Delta x,t)-u_x(x,t)\bigr)\approx T u_{xx}\,\Delta x.$$

    这段弦的质量为 $\rho\,\Delta x$，加速度为 $u_{tt}$，所受分布外力为 $F\,\Delta x$（$F$ 为按弦长计的单位长度分布力）。由牛顿第二定律，

    $$\rho\,\Delta x\,u_{tt}=T u_{xx}\,\Delta x+F\,\Delta x.$$

    两边除以 $\rho\,\Delta x$，令 $a^2=T/\rho$、$f=F/\rho$，得

    $$u_{tt}=a^2u_{xx}+f(x,t).$$

    $\square$

## 2. 定解条件与适定性

方程只给出变化率之间的局部关系；确定具体物理过程还需初始状态与边界约束。本节定义定解条件、三类定解问题与适定性。

!!! abstract "定义 2.1（初始条件与边界条件）"
    描述整个物理过程的偏微分方程称为**泛定方程**（governing equation），为确定唯一解而补充的条件称为**定解条件**（auxiliary conditions）。**初始条件**（initial condition）给出未知函数及其对时间的各阶导数在初始时刻的值：波动方程关于 $t$ 是二阶的，需要 $u|_{t=0}=\varphi$、$u_t|_{t=0}=\psi$；热传导方程关于 $t$ 是一阶的，只需 $u|_{t=0}=\varphi$。

    设空间区域为 $\Omega$。**边界条件**（boundary condition）给出边界 $\partial\Omega$ 上的约束，最一般的形式为

    $$\alpha u+\beta\frac{\partial u}{\partial n}\Big|_{\partial\Omega}=g,$$

    其中 $\frac{\partial u}{\partial n}$ 为外法向导数，$\alpha,\beta,g$ 为边界上的已知函数。$\beta=0$ 时称为**第一类边界条件**（Dirichlet 条件），$\alpha=0$ 时称为**第二类边界条件**（Neumann 条件），$\alpha\beta\ne0$ 时称为**第三类边界条件**（Robin 条件）；$g\equiv0$ 时边界条件齐次。

第一类边界条件固定边界上的函数值（固定端位移、给定表面温度），第二类条件给定外法向导数（绝热、自由端），第三类条件描述边界与外界按比例交换（如 Newton 冷却）。

边界条件必须与泛定方程、初始条件相容且提法恰当；否则定解问题可能不适定。

!!! abstract "定义 2.2（定解问题的提法与适定性）"
    泛定方程连同定解条件合称为**定解问题**。只含初始条件的定解问题称为**初值问题**（initial value problem）或 **Cauchy 问题**（Cauchy problem）；只含边界条件的称为**边值问题**（boundary value problem）；同时含初始条件与边界条件的称为**混合问题**（mixed problem）。若定解问题的解存在、唯一，且定解条件作微小扰动时解的变化也微小（连续依赖），则称该问题在 **Hadamard 意义下适定**（well-posed），这一性质称为**适定性**（well-posedness）；存在性、唯一性与稳定性缺一不可。

三类方程常见的提法是：

- 波动方程：无界区域提 Cauchy 问题（两个初始条件），有界区域提混合问题；
- 热传导方程：无界区域提 Cauchy 问题（一个初始条件），有界区域提混合问题；
- 拉普拉斯方程与泊松方程：不含时间，只提边值问题。

## 3. 方程分类与特征线

三类典型方程的结构差异由判别式刻画，而坐标变换可以把方程化为标准型。本节定义二阶线性方程的分类，并说明特征线在化标准型中的作用。

!!! abstract "定义 3.1（二阶线性方程的分类）"
    对第 1 节的一般方程 $Au_{xx}+2Bu_{xy}+Cu_{yy}+Du_x+Eu_y+Fu=G$，设 $A,B,C$ 不全为零。称 $B^2-AC$ 为**判别式**（discriminant），并按它的符号分类：

    - $B^2-AC>0$：**双曲型**（hyperbolic）；
    - $B^2-AC=0$：**抛物型**（parabolic）；
    - $B^2-AC<0$：**椭圆型**（elliptic）。

若 $A=0$，仍可由 $B^2-AC$ 的符号判断；当系数随 $x,y$ 变化时，判别式符号可在不同区域改变，方程的类型按区域分别判定。

按此判别式，第 1 节的波动方程、热传导方程与拉普拉斯方程分别对应双曲型、抛物型与椭圆型。


!!! abstract "定理 3.1（特征线与标准型）"
    设 $A,B,C$ 是 $x,y$ 的光滑函数且 $A\ne0$。方程的特征方程为

    $$A\,\mathrm{d}y^2-2B\,\mathrm{d}x\,\mathrm{d}y+C\,\mathrm{d}x^2=0,$$

    其积分曲线称为**特征线**（characteristic curve），沿特征线有

    $$\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{B\pm\sqrt{B^2-AC}}{A}.$$

    可逆光滑坐标变换保持 $B^2-AC$ 的符号；取特征线为新的坐标曲线，方程的主部可化为：双曲型 $u_{\xi\eta}=\cdots$（或 $u_{\xi\xi}-u_{\eta\eta}=\cdots$），抛物型 $u_{\eta\eta}=\cdots$，椭圆型 $u_{\xi\xi}+u_{\eta\eta}=\cdots$。

??? note "证明"
    **要证**：$B^2-AC$ 的符号在可逆光滑坐标变换下不变；取特征线为坐标曲线时，双曲型、抛物型、椭圆型的主部分别化为 $u_{\xi\eta}$、$u_{\eta\eta}$、$u_{\xi\xi}+u_{\eta\eta}$。

    **第一步（变换主部系数）**：设 $\xi=\xi(x,y)$、$\eta=\eta(x,y)$ 可逆光滑，记雅可比行列式 $J=\xi_x\eta_y-\xi_y\eta_x\ne0$。由链式法则，变换后的主部系数满足

    $$A'=A\xi_x^2+2B\xi_x\xi_y+C\xi_y^2,\qquad C'=A\eta_x^2+2B\eta_x\eta_y+C\eta_y^2,$$

    $$B'=A\xi_x\eta_x+B(\xi_x\eta_y+\xi_y\eta_x)+C\xi_y\eta_y,$$

    直接展开得 $B'^2-A'C'=(B^2-AC)J^2$，故符号不变。

    **第二步（双曲与抛物情形）**：沿 $\xi(x,y)=c$ 有 $\mathrm{d}y/\mathrm{d}x=-\xi_x/\xi_y$，代入 $A'=0$ 的充要条件即得特征方程及斜率公式。双曲型有两个实特征族，取 $\xi,\eta$ 分别沿两族为常数，得 $A'=C'=0$，主部只剩 $2B'u_{\xi\eta}$；抛物型只有一个实特征族，取 $\xi$ 沿它，由 $A'=0$ 与判别式为零得 $B'=0$，主部只剩 $C'u_{\eta\eta}$。

    **第三步（椭圆情形）**：椭圆型没有实特征线，特征方程给出共轭复值解；取其实部、虚部作为 $\xi,\eta$，得 $B'=0$、$A'=C'$，主部为 $A'(u_{\xi\xi}+u_{\eta\eta})$。

    **结论**：判别式的符号不变，三类方程的主部如上；双曲型经缩放 $\xi$ 或 $\eta$ 还可消去 $2B'$，得到标准型 $u_{\xi\eta}=\cdots$。$\square$

分类决定解的性质：双曲型具有有限传播速度与实特征线，抛物型具有平滑效应，椭圆型由边界值整体决定；因此三类方程适用不同的解法。

## 4. 叠加原理与齐次化原理

线性方程的另一个基本工具是叠加：把简单源项或初值的解组合成复杂问题的解。本节给出叠加原理与齐次化原理，它们是把非齐次问题化为点源问题的接口。

!!! abstract "定理 4.1（叠加原理）"
    设 $L$ 是线性偏微分算子，$Lu_i=f_i$（$i=1,2$），$c_1,c_2$ 为常数，则

    $$L(c_1u_1+c_2u_2)=c_1f_1+c_2f_2.$$

    特别地，$Lu_i=0$ 时任意线性组合仍是齐次方程的解；$u_1$ 为非齐次方程 $Lu=f$ 的特解、$u_2$ 为齐次方程的解时，$u_1+u_2$ 仍为非齐次方程的解。对一致收敛的级数与积分，在允许逐项求导（交换积分次序）时结论同样成立。

??? note "证明"
    **要证**：$L(c_1u_1+c_2u_2)=c_1f_1+c_2f_2$，以及齐次线性组合与非齐次特解的两个特例。

    **第一步（用线性性）**：由定义 1.1 中 $L$ 的线性性，各阶偏导与乘法对线性组合可交换，得

    $$L(c_1u_1+c_2u_2)=c_1Lu_1+c_2Lu_2.$$

    **第二步（代入已知）**：代入 $Lu_1=f_1$、$Lu_2=f_2$，即得 $c_1f_1+c_2f_2$。取 $f_1=f$、$f_2=0$、$c_1=c_2=1$ 得 $L(u_1+u_2)=f$；取 $f_i=0$ 得齐次情形。

    **第三步（级数与积分）**：对一致收敛的级数与积分，在逐项求导或交换积分次序合法的条件下，对每一项（每一被积函数）重复前两步即可。$\square$

!!! abstract "定理 4.2（齐次化原理）"
    设 $\boldsymbol{x}$ 为空间变量，$v(\boldsymbol{x},t;\tau)$ 对每个参数 $\tau$ 满足齐次波动方程与零初始数据

    $$v_{tt}=a^2\Delta v\quad(t>\tau),\qquad v(\boldsymbol{x},\tau;\tau)=0,\quad v_t(\boldsymbol{x},\tau;\tau)=f(\boldsymbol{x},\tau).$$

    则非齐次波动方程的零初始值问题

    $$u_{tt}=a^2\Delta u+f(\boldsymbol{x},t),\qquad u(\boldsymbol{x},0)=u_t(\boldsymbol{x},0)=0$$

    的解为 $u(\boldsymbol{x},t)=\int_0^t v(\boldsymbol{x},t;\tau)\,\mathrm{d}\tau$。对热传导方程有类似结论：若 $v_t=a^2\Delta v$（$t>\tau$）、$v(\boldsymbol{x},\tau;\tau)=f(\boldsymbol{x},\tau)$，则 $u=\int_0^t v\,\mathrm{d}\tau$ 满足 $u_t=a^2\Delta u+f$ 且 $u(\boldsymbol{x},0)=0$。

??? note "证明"
    **要证**：$u(\boldsymbol{x},t)=\int_0^t v(\boldsymbol{x},t;\tau)\,\mathrm{d}\tau$ 满足 $u_{tt}=a^2\Delta u+f(\boldsymbol{x},t)$ 与 $u(\boldsymbol{x},0)=u_t(\boldsymbol{x},0)=0$；热传导情形类似。

    **第一步（求 $u_t$）**：由含参变量积分的求导法则，

    $$u_t=v(\boldsymbol{x},t;t)+\int_0^t v_t\,\mathrm{d}\tau=\int_0^t v_t\,\mathrm{d}\tau,$$

    其中 $v(\boldsymbol{x},t;t)=v(\boldsymbol{x},\tau;\tau)\big|_{\tau=t}=0$。

    **第二步（求 $u_{tt}$）**：再求一次导数，

    $$u_{tt}=v_t(\boldsymbol{x},t;t)+\int_0^t v_{tt}\,\mathrm{d}\tau=f(\boldsymbol{x},t)+a^2\Delta\int_0^t v\,\mathrm{d}\tau=f+a^2\Delta u.$$

    **第三步（初始条件与热传导情形）**：$u(\boldsymbol{x},0)=\int_0^0v\,\mathrm{d}\tau=0$，$u_t(\boldsymbol{x},0)=\int_0^0v_t\,\mathrm{d}\tau=0$。热传导情形对 $t$ 只求一次导数，同样得 $u_t=v(\boldsymbol{x},t;t)+\int_0^t v_t\,\mathrm{d}\tau=f+a^2\Delta u$，且 $u(\boldsymbol{x},0)=0$。$\square$

齐次化原理又称 Duhamel 原理（Duhamel's principle）；它把连续源项视为冲量的叠加。

齐次化原理与叠加原理把非齐次问题拆成点源或冲量问题；这一思想在[积分变换方法与 Green 函数](integral-transform.md)中发展为基本解方法。

## 例题

!!! example "例 5.1（判断类型并化标准型）"
    判断方程 $u_{xx}+4u_{xy}+3u_{yy}=0$ 的类型并求其通解。

??? note "解答"
    **求解**：这里 $A=1$，$B=2$，$C=3$，$B^2-AC=4-3=1>0$，故方程为双曲型。特征方程为

    $$\mathrm{d}y^2-4\,\mathrm{d}x\,\mathrm{d}y+3\,\mathrm{d}x^2=0,$$

    即 $(\mathrm{d}y-3\,\mathrm{d}x)(\mathrm{d}y-\mathrm{d}x)=0$，特征线为 $y-3x=c_1$ 与 $y-x=c_2$。令 $\xi=y-3x$、$\eta=y-x$，则

    $$u_{xx}=9u_{\xi\xi}+6u_{\xi\eta}+u_{\eta\eta},\quad u_{xy}=-3u_{\xi\xi}-4u_{\xi\eta}-u_{\eta\eta},\quad u_{yy}=u_{\xi\xi}+2u_{\xi\eta}+u_{\eta\eta}.$$

    代入原方程得 $-4u_{\xi\eta}=0$，即 $u_{\xi\eta}=0$；积分两次得

    $$u=F(\xi)+G(\eta)=F(y-3x)+G(y-x),$$

    其中 $F,G$ 为任意二阶可微函数。$\square$

## 习题

1. 判断方程 $u_{xx}+2u_{xy}+u_{yy}=0$ 的类型，并求其通解。
2. 写出长为 $l$、两端固定的弦自由振动的混合问题；说明初始条件的个数为什么是两个。

??? note "习题答案"
    **1.** $A=1$，$B=1$，$C=1$，$B^2-AC=0$，为抛物型。特征方程为 $(\mathrm{d}y-\mathrm{d}x)^2=0$，只有一族特征线 $y-x=c$。令 $\xi=y-x$、$\eta=x$，则 $u_x=-u_\xi+u_\eta$，$u_{xx}=u_{\xi\xi}-2u_{\xi\eta}+u_{\eta\eta}$，$u_{xy}=-u_{\xi\xi}+u_{\xi\eta}$，$u_{yy}=u_{\xi\xi}$。代入得 $u_{\eta\eta}=0$，积分得 $u=F(y-x)+xG(y-x)$，其中 $F,G$ 为任意二阶可微函数。

    **2.** 定解问题为 $u_{tt}=a^2u_{xx}$（$0<x<l$），$u(0,t)=u(l,t)=0$，$u(x,0)=\varphi(x)$，$u_t(x,0)=\psi(x)$。波动方程关于 $t$ 是二阶的，确定二阶常微分方程的解需要两个初始条件；偏微分方程沿时间方向也是如此，物理上对应初始位移与初始速度。

## 相关页面

- 先修：[拉普拉斯变换](laplace-transform.md)提供变换工具，[复积分与 Cauchy 定理](integration.md)提供留数反演基础。
- 后续：[分离变量法](separation.md)解有界区域混合问题，[特殊函数](special-functions.md)处理高维分离变量，[积分变换方法与 Green 函数](integral-transform.md)处理无界区域与点源问题。
- 数值视角与物理应用：[常微分方程数值解](../numerical-analysis/ode.md)给出时间离散思路，[薛定谔方程与一维定态问题](../../physics/quantum/schrodinger.md)使用分离变量处理定态问题。
