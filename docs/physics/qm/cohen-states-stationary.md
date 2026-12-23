# 一维定态与能谱

形式体系只有落到具体势场才产生数字。定态是哈密顿量的本征态，边界条件把连续的能量挑成离散的谱，本征函数在位置表象下构成一组正交归一基。本页解两个可解模型——宽度为 $L$ 的无限深势阱与频率为 $\omega$ 的谐振子——并说明前者的本征函数为什么完备、后者的能谱为什么等间距。

!!! tip "前置与后续"
    前置：[态矢量与表象](cohen-states-vectors.md)的位置表象与正交归一基；[测量与不确定关系](cohen-states-measurement.md)的谱分解与测量假设。
    
    后续：[角动量与自旋](cohen-spin.md)把同一套本征值问题用于角动量；[表象、绘景与矩阵力学](pictures.md)给出谐振子的矩阵力学解法。

## 1. 定态与边界条件

测能量就是测哈密顿量 $H$，所以能量的可能取值就是 $H$ 的谱；解一维问题，就是解 $H$ 的本征值方程。

粒子若被势能限制在有限区域、在无穷远处衰减为零，称为**束缚态**（bound state）。束缚态的能量被两端的边界条件夹逼成离散值，形成**能谱**；没有衰减条件的自由粒子不受这层约束，谱是连续的。下面两个模型把这一点算清楚。

!!! abstract "定义 1.1（定态与能级）"
    若归一化态 $|\varphi_n\rangle$ 满足 $H|\varphi_n\rangle=E_n|\varphi_n\rangle$，称它为**定态**（stationary state），$E_n$ 称为**能级**（energy level）。由[测量与不确定关系](cohen-states-measurement.md)的测量假设，在定态上测量能量必得 $E_n$ 的概率为 $1$；在位置表象中它的波函数为 $\varphi_n(x)=\langle x|\varphi_n\rangle$。

这里 $n$ 只是本征态的编号，不一定对应离散谱；在下面两个束缚模型中，它确实枚举离散能级。定态在时间演化下只乘一个整体相位：

$$\Phi_n(x,t)=\varphi_n(x)e^{-\mathrm{i}E_nt/\hbar},$$

其位置概率密度 $|\Phi_n(x,t)|^{2}=|\varphi_n(x)|^{2}$ 不随时间变化，“定态”由此得名。

在位置表象中，一维定态方程写成

$$-\frac{\hbar^{2}}{2m}\varphi''(x)+V(x)\varphi(x)=E\varphi(x),$$

其中 $m$ 为粒子质量，$V(x)$ 为实势能，$E$ 为能量本征值，$\varphi(x)$ 为对应的定态波函数。束缚态还须满足在无限高壁处为零或无穷远处衰减的边界条件。

!!! abstract "命题 1.1（一维束缚态的非简并性）"
    设 $\varphi_1,\varphi_2$ 是同一能量 $E$ 的两个归一化一维束缚态，则它们线性相关；因此一维束缚态能级非简并（同一能级只有一个线性无关的本征函数）。

??? note "证明"
    **要证**：同一能量 $E$ 的两个一维束缚态线性相关，故束缚态能级非简并。

    **已知**：两者满足同一个定态方程；定义朗斯基行列式（Wronskian）$W(x)=\varphi_1(x)\varphi_2'(x)-\varphi_2(x)\varphi_1'(x)$；束缚态在边界处的波函数为零，或当 $|x|\to\infty$ 时衰减为零；二阶线性方程的两个解若在一点 $W=0$，则线性相关。

    **第一步（$W$ 为常数）**：由定态方程，

    $$W'=\varphi_1\varphi_2''-\varphi_2\varphi_1''=\frac{2m}{\hbar^{2}}(V-E)(\varphi_1\varphi_2-\varphi_2\varphi_1)=0,$$

    故 $W(x)$ 为常数。

    **第二步（边界使常数为零）**：在无限高壁处两函数同时为零；在无穷远处两者及其导数都趋于零。代入 $W$ 的定义，两种情形都给出 $W=0$。

    **第三步（线性相关）**：$W$ 恒为零，按已知判据，$\varphi_1$ 与 $\varphi_2$ 线性相关；归一化后只差一个模为 $1$ 的常数因子。

    **结论**：一维束缚态同一能量只有一个线性无关的本征函数，能级非简并。$\square$

命题 1.1 只约束束缚态；连续谱中同一能量的解可以有两个线性无关的方向，所以离散能级才独占一个态。

## 2. 一维无限深势阱

先看最干净的束缚态：无限高的墙把粒子关在长为 $L$ 的区间里，边界条件写在两端。

!!! abstract "定义 2.1（一维无限深势阱）"
    势能为
    
    $$V(x)=\begin{cases}0,&0<x<L,\\ +\infty,&\text{其他},\end{cases}$$
    
    的系统称为宽度为 $L$ 的**一维无限深势阱**（infinite square well）。在阱内波函数满足自由粒子方程，在 $x=0$ 与 $x=L$ 处必须为零。

势阱把粒子限制在 $(0,L)$，两端边界条件 $\varphi(0)=\varphi(L)=0$ 是求解本征值问题的全部额外输入。

!!! abstract "命题 2.1（无限深势阱的能级与波函数）"
    在定义 2.1 中，归一化定态为
    
    $$\varphi_n(x)=\sqrt{\frac{2}{L}}\sin\frac{n\pi x}{L},\qquad E_n=\frac{n^{2}\pi^{2}\hbar^{2}}{2mL^{2}},\qquad n=1,2,3,\dots$$
    
    每个能级非简并。

??? note "证明"
    **要证**：满足边界条件的归一化解为 $\varphi_n$，能级为 $E_n=n^2\pi^2\hbar^2/(2mL^2)$，且每个能级只对应一个线性无关的本征函数。

    **已知**：阱内 $V=0$，定态方程为 $-\frac{\hbar^2}{2m}\varphi''=E\varphi$；边界条件 $\varphi(0)=\varphi(L)=0$；$E>0$（$E\le0$ 时解为指数函数或线性函数，无法同时满足两端为零）。

    **第一步（通解与第一个边界条件）**：记 $k=\sqrt{2mE}/\hbar$，通解为 $\varphi=A\sin kx+B\cos kx$。由 $\varphi(0)=0$ 得 $B=0$，故 $\varphi=A\sin kx$。

    **第二步（第二个边界条件给出量子化）**：由 $\varphi(L)=A\sin kL=0$ 且 $A\ne0$，得 $kL=n\pi$（$n=1,2,\dots$；$n=0$ 给出零波函数）。于是

    $$E_n=\frac{\hbar^{2}k^{2}}{2m}=\frac{n^{2}\pi^{2}\hbar^{2}}{2mL^{2}}.$$

    **第三步（归一化与非简并）**：$\int_0^L\sin^2(n\pi x/L)\,\mathrm{d}x=L/2$，故 $A=\sqrt{2/L}$。$E_n\propto n^2$，不同的 $n$ 给出不同的能量；同一能级的非简并性由命题 1.1 保证。

    **结论**：$\varphi_n$ 与 $E_n$ 如上，能谱离散且每个能级非简并。$\square$

能级按 $n^2$ 增长，能级间隔越往上越大，这与谐振子的等间距谱形成对照；基态能量 $E_1>0$，是粒子被限制在有限区间内的代价。$\varphi_n$ 在开区间 $(0,L)$ 内有 $n-1$ 个节点，即波函数在开区间内的零点；$n$ 越大波函数振荡越密。

## 3. 本征函数的正交归一性与完备性

命题 2.1 给出的 $\{\varphi_n\}$ 不只是若干特解：它们张成整个态空间，这才使「把任意态按能量本征态展开」成立。

!!! abstract "命题 3.1（本征函数的正交归一性与完备性）"
    $\{\varphi_n\}$ 满足 $\langle\varphi_m|\varphi_n\rangle=\delta_{mn}$（$\delta_{mn}$ 为 Kronecker 符号），且任意平方可积函数 $\psi\in L^{2}(0,L)$ 可按它展开：
    
    $$|\psi\rangle=\sum_{n\ge1}c_n|\varphi_n\rangle,\qquad c_n=\langle\varphi_n|\psi\rangle=\int_0^{L}\varphi_n^{*}(x)\psi(x)\,\mathrm{d}x,$$
    
    并有封闭关系 $\sum_{n\ge1}|\varphi_n\rangle\langle\varphi_n|=I$ 与范数等式 $\int_0^{L}|\psi|^{2}\,\mathrm{d}x=\sum_n|c_n|^{2}$。

??? note "证明"
    **要证**：$\langle\varphi_m|\varphi_n\rangle=\delta_{mn}$，且任意 $\psi\in L^{2}(0,L)$ 可按 $\{\varphi_n\}$ 展开并满足范数等式。

    **已知**：$\varphi_n(x)=\sqrt{2/L}\sin(n\pi x/L)$；积化和差 $\sin u\sin v=\frac{1}{2}\big[\cos(u-v)-\cos(u+v)\big]$；$\int_0^{L}\cos(j\pi x/L)\,\mathrm{d}x=\frac{L}{j\pi}\sin j\pi=0$ 对非零整数 $j$ 成立；正弦级数的完备性：$(-L,L)$ 上的奇函数可由 $\{\sin(n\pi x/L)\}$ 在 $L^{2}$ 意义下逼近。

    **第一步（归一化）**：由 $\sin^{2}u=\frac{1}{2}(1-\cos 2u)$，

    $$\int_0^{L}\sin^{2}\frac{n\pi x}{L}\,\mathrm{d}x=\frac{L}{2}-\frac{L}{4n\pi}\sin 2n\pi=\frac{L}{2},$$

    故 $\langle\varphi_n|\varphi_n\rangle=\frac{2}{L}\cdot\frac{L}{2}=1$。

    **第二步（正交性）**：$m\ne n$ 时由积化和差，

    $$\langle\varphi_m|\varphi_n\rangle=\frac{2}{L}\cdot\frac{1}{2}\Big[\int_0^{L}\cos\frac{(m-n)\pi x}{L}\,\mathrm{d}x-\int_0^{L}\cos\frac{(m+n)\pi x}{L}\,\mathrm{d}x\Big]=0,$$

    因为 $m-n$ 与 $m+n$ 都是非零整数，两个余弦积分都为零。

    **第三步（完备性与范数等式）**：把 $\psi$ 奇延拓到 $(-L,L)$，延拓后仍是 $L^{2}$ 函数，其傅里叶级数只含正弦项，即 $\psi=\sum_n c_n\varphi_n$（$L^{2}$ 意义下收敛），系数为 $c_n=\langle\varphi_n|\psi\rangle$。把展开式代入 $\int_0^{L}|\psi|^{2}\,\mathrm{d}x$ 并用第一步的正交性消去交叉项，得到 $\int_0^{L}|\psi|^{2}\,\mathrm{d}x=\sum_n|c_n|^{2}$；这正是封闭关系 $\sum_{n\ge1}|\varphi_n\rangle\langle\varphi_n|=I$ 在位置表象下的读法，与[态矢量与表象](cohen-states-vectors.md)的定义 3.2 一致。

    **结论**：$\{\varphi_n\}$ 是 $L^{2}(0,L)$ 的正交归一基，能量的本征展开与傅里叶正弦级数是同一件事。$\square$

展开系数 $c_n$ 是概率幅，$|c_n|^2$ 是测得 $E_n$ 的概率；正交归一性让不同能级的概率互不干扰，完备性保证展开不丢信息。

## 4. 一维谐振子

把势能取成 $\frac{1}{2}m\omega^{2}x^{2}$ 就得到一维谐振子；它是最小的可解模型，也是小振动的通用近似。代数解法不写波函数，只用对易关系就得到整条能谱。

!!! abstract "定义 4.1（一维谐振子）"
    质量为 $m$、角频率为 $\omega>0$ 的粒子在势能
    
    $$V(x)=\frac{1}{2}m\omega^{2}x^{2}$$
    
    中的一维系统称为**一维谐振子**（harmonic oscillator），哈密顿量为 $H=\frac{P^{2}}{2m}+\frac{1}{2}m\omega^{2}X^{2}$，其中 $X,P$ 分别为位置与动量算符，$[X,P]=\mathrm{i}\hbar$。

势能在 $x=0$ 取极小值，曲率为 $V''(0)=m\omega^{2}$，故 $\omega$ 就是小振动的角频率。

!!! abstract "定理 4.1（一维谐振子能谱）"
    $H$ 的能谱为
    
    $$E_n=\Big(n+\frac{1}{2}\Big)\hbar\omega,\qquad n=0,1,2,\dots$$
    
    每个能级非简并，基态能量 $\frac{1}{2}\hbar\omega$ 称为**零点能**（zero-point energy）。

??? note "推导"
    **要证**：由 $[X,P]=\mathrm{i}\hbar$ 与 $H=\frac{P^{2}}{2m}+\frac{1}{2}m\omega^{2}X^{2}$ 推出 $E_n=(n+\frac12)\hbar\omega$，且能级非简并。

    **已知**：定义无量纲算符

    $$a=\sqrt{\frac{m\omega}{2\hbar}}X+\frac{\mathrm{i}}{\sqrt{2m\hbar\omega}}P,\qquad a^{\dagger}=\sqrt{\frac{m\omega}{2\hbar}}X-\frac{\mathrm{i}}{\sqrt{2m\hbar\omega}}P,$$

    则 $[a,a^{\dagger}]=1$，且 $H=\hbar\omega(a^{\dagger}a+\frac12)$。

    **第一步（对易关系）**：由 $[a,a^{\dagger}]=1$ 得

    $$[H,a]=-\hbar\omega a,\qquad [H,a^{\dagger}]=\hbar\omega a^{\dagger}.$$

    **第二步（升降能级）**：若 $H|\varphi\rangle=E|\varphi\rangle$，则

    $$H(a|\varphi\rangle)=(E-\hbar\omega)(a|\varphi\rangle),\qquad H(a^{\dagger}|\varphi\rangle)=(E+\hbar\omega)(a^{\dagger}|\varphi\rangle).$$

    **第三步（基态与能谱）**：由 $H=\hbar\omega(a^{\dagger}a+\frac12)$，任意归一化本征态满足 $\langle H\rangle=\hbar\omega(\|a|\varphi\rangle\|^{2}+\frac12)\ge\frac12\hbar\omega$，故能量有下界。$a|\varphi_0\rangle=0$ 在位置表象中给出归一化解

    $$\varphi_0(x)=\Big(\frac{m\omega}{\pi\hbar}\Big)^{1/4}\exp\Big(-\frac{m\omega x^{2}}{2\hbar}\Big),$$

    因此 $E_0=\frac12\hbar\omega$ 是能级。若 $E>\frac12\hbar\omega$，则 $a|\varphi\rangle\ne0$ 且 $E-\hbar\omega$ 仍是本征值；逐次下降必在有限步到达 $E_0$，故所有本征值都是 $E_n=(n+\frac12)\hbar\omega$。再由 $a^{\dagger}$ 逐次升高，得到每个 $n$ 的能级。

    **第四步（非简并）**：一维束缚态能级的非简并由命题 1.1 给出。

    **结论**：一维谐振子的能谱为 $E_n=(n+\frac12)\hbar\omega$，能级等间距，基态零点能为 $\frac12\hbar\omega$。$\square$

能谱等间距、每个能级只容纳一个态，这一结构与无限深势阱的 $n^2$ 能谱形成对照；基态波函数在 $x=0$ 处取最大值，激发态有 $n$ 个节点。

## 5. 尺度、极限与模型适用性

两个模型都是理想化的精确可解模型，但它们在不同极限下成为真实系统的近似。谐振子模型来自势阱底部的二阶展开：若 $V(x)=V(0)+\frac{1}{2}V''(0)x^{2}+\frac{1}{6}V'''(0)x^{3}+\cdots$，取长度尺度 $x_{\rm nl}=V''(0)/|V'''(0)|$（$V'''(0)\ne0$），当振幅 $A\ll x_{\rm nl}$ 时三次及以上项相对二次项为 $O(A/x_{\rm nl})$，可以忽略；此时取 $\omega=\sqrt{V''(0)/m}$ 即可使用本页能谱。振幅增大到 $A\sim x_{\rm nl}$ 时非谐项使能级移动、破坏等间距，本页结果失效。

高量子数下量子结果趋近经典描述：谐振子的相邻能级相对间隔 $(E_{n+1}-E_n)/E_n=2/(2n+1)\to0$，无限深势阱的 $(E_{n+1}-E_n)/E_n=(2n+1)/n^2\simeq2/n\to0$；但单个能量本征态的概率密度并不等于经典分布，需要把邻近能级叠加成波包，才能恢复经典粒子的往返运动。

两个模型的基态能量都不为零，量级由限制或势曲率决定：无限深势阱 $E_1=\pi^2\hbar^2/(2mL^2)$ 随 $L$ 减小而增大；谐振子 $E_0=\hbar\omega/2$ 随 $\omega$ 增大而增大。这是不确定关系在束缚系统中的体现，并非计算误差。

以电子在 $L=1\ \mathrm{nm}$ 的无限深势阱中为例，取 $m=9.11\times10^{-31}\ \mathrm{kg}$、$\hbar=1.055\times10^{-34}\ \mathrm{J\,s}$，$E_1=\pi^{2}\hbar^{2}/(2mL^{2})\simeq0.376\ \mathrm{eV}$，说明纳米尺度限域会产生电子伏特量级的能级间隔。

## 例题

!!! example "例 1（无限深势阱中的叠加态）"
    宽度为 $L$ 的无限深势阱中，$t=0$ 时粒子处于
    
    $$\psi(x,0)=\frac{1}{\sqrt{2}}\big(\varphi_1(x)+\varphi_2(x)\big).$$
    
    (1) 测量能量可能得到哪些值、概率各是多少？(2) 求 $\langle E\rangle$。(3) 求 $\langle x\rangle(t)$ 并说明其振荡频率。

??? note "解答"
    **(1)** 定态是能量的本征态，$E_n=n^2E_1$，其中 $E_1=\pi^2\hbar^2/(2mL^2)$。展开系数为 $1/\sqrt2$ 与 $1/\sqrt2$，故 $p(E_1)=p(E_2)=\frac12$，且 $E_2=4E_1$。

    **(2)** $\langle E\rangle=\frac12E_1+\frac12E_2=\frac{5}{2}E_1=\frac{5\pi^{2}\hbar^{2}}{4mL^{2}}$。

    **(3)** 只有交叉项随时间变化。$\langle x\rangle(t)$ 中的干涉项以角频率 $\omega_{21}=(E_2-E_1)/\hbar=3\pi^{2}\hbar/(2mL^{2})$ 振荡，且

    $$\langle\varphi_1|x|\varphi_2\rangle=-\frac{16L}{9\pi^{2}},$$

    故

    $$\langle x\rangle(t)=\frac{L}{2}-\frac{16L}{9\pi^{2}}\cos(\omega_{21}t).$$

    粒子在阱中来回振荡，角频率由两个能级之差决定，这与经典粒子在阱中的往返运动相对应；$t=0$ 时 $\langle x\rangle\simeq0.320L$，处于阱内。

## 习题

1. 宽度为 $L$ 的无限深势阱中，粒子处于基态 $\varphi_1$。求 $\langle x\rangle$、$\langle x^{2}\rangle$ 与 $\Delta x$，并与经典粒子在阱中均匀分布的宽度 $L/\sqrt{12}$ 比较。

2. 证明 $\varphi_n$ 在开区间 $(0,L)$ 内恰有 $n-1$ 个零点，并由此说明为什么 $n$ 越大动能越大。

??? note "习题答案"
    **1.** $\langle x\rangle=L/2$；$\langle x^2\rangle=L^2\big(1/3-1/(2\pi^2)\big)$；故

    $$(\Delta x)^2=L^2\Big(\frac{1}{12}-\frac{1}{2\pi^2}\Big),\qquad \Delta x\approx0.181L<\frac{L}{\sqrt{12}}\approx0.289L.$$

    基态波函数在两端为零、中间隆起，比均匀分布更集中。

    **2.** $\sin(n\pi x/L)=0$ 等价于 $x=kL/n$（$k\in\mathbb{Z}$），落在开区间 $(0,L)$ 内的只有 $k=1,2,\dots,n-1$，故恰有 $n-1$ 个节点。动能方面，由命题 2.1 的 $E_n=n^{2}\pi^{2}\hbar^{2}/(2mL^{2})$，而 $E_n=\langle P^{2}\rangle/(2m)$，故 $n$ 越大动能越大；几何上节点越多，波函数在 $[0,L]$ 内振荡越密，二阶导数的典型尺度随之变大，与 $\langle P^{2}\rangle$ 的增长一致。

## 相关页面

- 概览：[态、表象与测量](cohen-states.md)——本页所属的三页总览。
- 入门图像：[薛定谔方程与一维定态问题](../quantum/schrodinger.md)——同一批模型的微分方程解法。
- 进阶：[氢原子与角动量](../quantum/hydrogen.md)——球坐标下的分离变量与边界条件。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
