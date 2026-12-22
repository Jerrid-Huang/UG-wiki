# 一维定态与能谱

形式体系只有落到具体势场才产生数字。定态是哈密顿量的本征态，边界条件把连续的能量挑成离散的谱，本征函数在位置表象下构成一组正交归一基。本页解两个可解模型——宽度为 $L$ 的无限深势阱与频率为 $\omega$ 的谐振子——并说明前者的本征函数为什么完备、后者的能谱为什么等间距。

!!! tip "前置与后续"
    前置：[态矢量与表象](cohen-states-vectors.md)中的位置表象与正交归一基；[测量与不确定关系](cohen-states-measurement.md)中的谱分解与测量假设。

    后续：[角动量与自旋](cohen-spin.md)用同一套本征值问题处理角动量；入门推导见[薛定谔方程与一维定态问题](../quantum/schrodinger.md)；矩阵形式的代数解法见[表象、绘景与矩阵力学](pictures.md)第 3 节。

## 1. 定态与本征值问题

测能量就是测哈密顿量 $H$，所以能量的可能取值就是 $H$ 的谱；解一维问题，就是解 $H$ 的本征值方程。

!!! abstract "定义 1.1（定态与能级）"
    若归一化态 $|\varphi_n\rangle$ 满足 $H|\varphi_n\rangle=E_n|\varphi_n\rangle$，称它为**定态**（stationary state），$E_n$ 称为**能级**（energy level）。由[测量与不确定关系](cohen-states-measurement.md)中的测量假设，对定态测量能量必得 $E_n$，概率为 $1$；在位置表象中它的波函数为 $\varphi_n(x)=\langle x|\varphi_n\rangle$。

束缚态的能量为什么离散？波函数要在两端衰减或为零，两个边界条件通常不能同时满足，只有特定的 $E$ 才能同时满足它们，这些 $E$ 就是能谱；没有衰减条件的自由粒子不受这层约束，谱是连续的。下面两个模型把这一点算清楚。

## 2. 一维无限深势阱

先看最干净的束缚态：无限高的墙把粒子关在长为 $L$ 的区间里，边界条件写在两端。

!!! abstract "定义 2.1（一维无限深势阱）"
    势能为

    $$V(x)=\begin{cases}0,&0<x<L,\\ +\infty,&\text{其他},\end{cases}$$

    的系统称为宽度为 $L$ 的**一维无限深势阱**（infinite square well）。在阱内波函数满足自由粒子方程，在 $x=0$ 与 $x=L$ 处必须为零。

!!! abstract "命题 2.1（无限深势阱的能级与波函数）"
    归一化定态为

    $$\varphi_n(x)=\sqrt{\frac{2}{L}}\sin\frac{n\pi x}{L},\qquad E_n=\frac{n^{2}\pi^{2}\hbar^{2}}{2mL^{2}},\qquad n=1,2,3,\dots$$

    每个能级非简并。

??? note "证明"
    **要证**：满足边界条件的归一化解为 $\varphi_n$，能级为 $E_n=n^2\pi^2\hbar^2/(2mL^2)$，且能级非简并。

    **已知**：阱内 $V=0$，定态方程为 $-\frac{\hbar^2}{2m}\varphi''=E\varphi$；边界条件 $\varphi(0)=\varphi(L)=0$；$E>0$（$E\le0$ 时解为指数函数或线性函数，无法同时满足两端为零）。

    **第一步（通解与第一个边界条件）**：记 $k=\sqrt{2mE}/\hbar$，通解为 $\varphi=A\sin kx+B\cos kx$。由 $\varphi(0)=0$ 得 $B=0$，故 $\varphi=A\sin kx$。

    **第二步（第二个边界条件给出量子化）**：由 $\varphi(L)=A\sin kL=0$ 且 $A\ne0$，得 $kL=n\pi$（$n=1,2,\dots$；$n=0$ 给出零波函数）。于是

    $$E_n=\frac{\hbar^{2}k^{2}}{2m}=\frac{n^{2}\pi^{2}\hbar^{2}}{2mL^{2}}.$$

    **第三步（归一化）**：$\int_0^L\sin^2(n\pi x/L)\,\mathrm{d}x=L/2$，故 $A=\sqrt{2/L}$。不同的 $n$ 给出不同的 $k$，因而能级非简并。

    **结论**：$\varphi_n$ 与 $E_n$ 如上，能谱离散且每个能级非简并。$\square$

## 3. 本征函数的正交归一性与完备性

命题 2.1 给出的 $\{\varphi_n\}$ 不只是若干特解：它们张成整个态空间，这才使「把任意态按能量本征态展开」成立。

!!! abstract "命题 3.1（本征函数的正交归一性与完备性）"
    $\{\varphi_n\}$ 满足 $\langle\varphi_m|\varphi_n\rangle=\delta_{mn}$，且任意 $\psi\in L^{2}(0,L)$ 可按它展开：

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

    **第三步（完备性与范数等式）**：把 $\psi$ 奇延拓到 $(-L,L)$，延拓后仍是 $L^{2}$ 函数，其傅里叶级数只含正弦项，即 $\psi=\sum_n c_n\varphi_n$（$L^{2}$ 意义下收敛），系数为 $c_n=\langle\varphi_n|\psi\rangle$。把展开式代入 $\int_0^{L}|\psi|^{2}\,\mathrm{d}x$ 并用第一步的正交性消去交叉项，得到 $\int_0^{L}|\psi|^{2}\,\mathrm{d}x=\sum_n|c_n|^{2}$；这正是封闭关系 $\sum_{n\ge1}|\varphi_n\rangle\langle\varphi_n|=I$ 在位置表象下的读法，与[态矢量与表象](cohen-states-vectors.md)中定义 3.2 的连续基版本一致。

    **结论**：$\{\varphi_n\}$ 是 $L^{2}(0,L)$ 的正交归一基，能量的本征展开与傅里叶正弦级数是同一件事。$\square$

## 4. 一维谐振子

把势能取成 $\frac{1}{2}m\omega^{2}X^{2}$ 就得到一维谐振子；它是最小的可解模型，也是小振动的通用近似。代数解法不写波函数，只用对易关系就得到整条能谱。

!!! abstract "定理 4.1（一维谐振子能谱）"
    哈密顿量 $H=\frac{P^{2}}{2m}+\frac{1}{2}m\omega^{2}X^{2}$ 的能谱为

    $$E_n=\Big(n+\frac{1}{2}\Big)\hbar\omega,\qquad n=0,1,2,\dots$$

    每个能级非简并，基态能量 $\frac{1}{2}\hbar\omega$ 称为**零点能**（zero-point energy）。

??? note "推导"
    **目标**：由 $[X,P]=\mathrm{i}\hbar$ 与 $H=\frac{P^{2}}{2m}+\frac{1}{2}m\omega^{2}X^{2}$ 推出 $E_n=(n+\frac12)\hbar\omega$。

    **已知**：定义无量纲算符

    $$a=\sqrt{\frac{m\omega}{2\hbar}}X+\frac{\mathrm{i}}{\sqrt{2m\hbar\omega}}P,\qquad a^{\dagger}=\sqrt{\frac{m\omega}{2\hbar}}X-\frac{\mathrm{i}}{\sqrt{2m\hbar\omega}}P,$$

    则 $[a,a^{\dagger}]=1$，且 $H=\hbar\omega(a^{\dagger}a+\frac12)$。

    **第一步（对易关系）**：由 $[a,a^{\dagger}]=1$ 得

    $$[H,a]=-\hbar\omega a,\qquad [H,a^{\dagger}]=\hbar\omega a^{\dagger}.$$

    **第二步（升降能级）**：若 $H|\varphi\rangle=E|\varphi\rangle$，则

    $$H(a|\varphi\rangle)=(E-\hbar\omega)(a|\varphi\rangle),\qquad H(a^{\dagger}|\varphi\rangle)=(E+\hbar\omega)(a^{\dagger}|\varphi\rangle).$$

    **第三步（能谱从零点能开始）**：对任意本征态，$\langle H\rangle=\hbar\omega(\|a|\varphi\rangle\|^{2}+\frac12)\ge\frac12\hbar\omega$。若 $E>\frac12\hbar\omega$，则 $a|\varphi\rangle\ne0$，且 $E-\hbar\omega$ 仍是本征值；反复下降不可能无限进行，因为能量有下界，故必有某个态满足 $a|\varphi_0\rangle=0$，此时 $E_0=\frac12\hbar\omega$。再由 $a^{\dagger}$ 逐次升高，得到 $E_n=(n+\frac12)\hbar\omega$。

    **结论**：一维谐振子的能谱为 $E_n=(n+\frac12)\hbar\omega$，能级等间距，基态零点能为 $\frac12\hbar\omega$。$\square$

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

    粒子在阱中来回振荡，频率由两个能级之差决定，这与经典粒子在阱中的往返运动相对应。

## 习题

1. 宽度为 $L$ 的无限深势阱中，粒子处于基态 $\varphi_1$。求 $\langle x\rangle$、$\langle x^{2}\rangle$ 与 $\Delta x$，并与经典粒子在阱中均匀分布时的宽度 $L/\sqrt{12}$ 比较。

2. 计算矩阵元 $\langle\varphi_1|x|\varphi_2\rangle=\int_0^{L}\varphi_1(x)\,x\,\varphi_2(x)\,\mathrm{d}x$，验证它等于 $-\frac{16L}{9\pi^{2}}$（例 1 用到）。

3. 证明 $\varphi_n$ 在开区间 $(0,L)$ 内恰有 $n-1$ 个零点，并由此说明为什么 $n$ 越大动能越大。

??? note "习题答案"
    **1.** $\langle x\rangle=L/2$；$\langle x^2\rangle=L^2\big(1/3-1/(2\pi^2)\big)$；故

    $$(\Delta x)^2=L^2\Big(\frac{1}{12}-\frac{1}{2\pi^2}\Big),\qquad \Delta x\approx 0.181L< \frac{L}{\sqrt{12}}\approx 0.289L.$$

    基态波函数在两端为零、中间隆起，比均匀分布更集中。

    **2.** 由积化和差，

    $$\int_0^{L}x\sin\frac{\pi x}{L}\sin\frac{2\pi x}{L}\,\mathrm{d}x=\frac{1}{2}\int_0^{L}x\cos\frac{\pi x}{L}\,\mathrm{d}x-\frac{1}{2}\int_0^{L}x\cos\frac{3\pi x}{L}\,\mathrm{d}x.$$

    分部积分给出 $\int_0^{L}x\cos\frac{k\pi x}{L}\,\mathrm{d}x=-\frac{L^{2}}{k^{2}\pi^{2}}\big(1-(-1)^{k}\big)$，故 $k=1$ 与 $k=3$ 两项分别为 $-\frac{2L^{2}}{\pi^{2}}$ 与 $-\frac{2L^{2}}{9\pi^{2}}$，其半差为 $-\frac{8L^{2}}{9\pi^{2}}$。再乘 $\varphi_1$ 与 $\varphi_2$ 前的因子 $\frac{2}{L}$，得 $-\frac{16L}{9\pi^{2}}$。

    **3.** $\sin(n\pi x/L)=0$ 等价于 $x=kL/n$（$k\in\mathbb{Z}$），落在开区间 $(0,L)$ 内的只有 $k=1,2,\dots,n-1$，故恰有 $n-1$ 个零点。动能方面，由命题 2.1 的 $E_n=n^{2}\pi^{2}\hbar^{2}/(2mL^{2})$，而 $E_n=\langle P^{2}\rangle/(2m)$，故 $n$ 越大动能越大；几何上节点越多，波函数在 $[0,L]$ 内振荡越密，二阶导数的典型尺度随之变大，与 $\langle P^{2}\rangle$ 的增长一致。

## 相关页面

- 概览：[态、表象与测量](cohen-states.md)——本页所属的三页总览。
- 前置：[测量与不确定关系](cohen-states-measurement.md)——能级为什么就是能量的读数分布。
- 前置：[态矢量与表象](cohen-states-vectors.md)——位置表象、基展开与封闭关系。
- 入门推导：[薛定谔方程与一维定态问题](../quantum/schrodinger.md)——同一批模型的微分方程解法。
- 进阶：[氢原子与角动量](../quantum/hydrogen.md)——球坐标下的分离变量与边界条件。
- 平行路线：[表象、绘景与矩阵力学](pictures.md)——谐振子的矩阵力学解法与传播子。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
