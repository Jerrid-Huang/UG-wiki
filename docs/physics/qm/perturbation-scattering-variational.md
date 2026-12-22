# 变分法

微扰论要求有一个可解的小参数展开，变分法不要求。它只用一条不等式：任意试探态上的能量期望值都不会低于基态能量。于是把含参数的试探函数代进去，对参数极小化，就得到基态能量的上界；参数越多，上界通常越紧。本页给出这条不等式的证明、它的驻值形式，以及参数化试探函数的用法。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的厄米算符、谱分解与期望值；[定态微扰：非简并与简并](perturbation-scattering-stationary.md) 中的矩阵元与能级差。

    后续：参数化试探函数在原子与分子上的系统用法见[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)；连续谱的近似见[散射截面与分波分析](perturbation-scattering-cross-section.md)。

## 1. 能量泛函

变分法的对象不是方程而是数的集合：每个试探态对应一个数，这个数一定不小于基态能量。把这个对应写成一个泛函，问题就变成求泛函的极小值。

!!! abstract "定义 1.1（能量泛函）"
    对任意非零试探态 $|\phi\rangle$，定义**能量泛函**

    $$E[\phi]=\frac{\langle\phi|H|\phi\rangle}{\langle\phi|\phi\rangle}.$$

    右端称为 Rayleigh 商。$|\phi\rangle$ 换成 $c|\phi\rangle$（$c\ne0$）时分子分母同乘 $|c|^2$，故 $E[\phi]$ 与试探态的归一化无关，试探态不必预先归一化。

$E[\phi]$ 就是 $H$ 在归一化后的试探态上的期望值。变分法的全部内容，就是把「期望值」这个可算的量用到还没解出的本征态上。

## 2. 变分原理

!!! abstract "定理 2.1（变分原理）"
    设 $H$ 厄米、有下界，基态能量为 $E_0$，基态本征子空间为 $\mathcal G_0$。则对一切非零 $|\phi\rangle$ 有 $E[\phi]\ge E_0$，等号成立当且仅当 $|\phi\rangle\in\mathcal G_0$。

??? note "证明"
    **要证**：$E[\phi]\ge E_0$，且等号成立当且仅当 $|\phi\rangle\in\mathcal G_0$。

    **已知**：$H|n\rangle=E_n|n\rangle$，$\{|n\rangle\}$ 为完备正交归一基，$E_0\le E_1\le\cdots$；$|\phi\rangle=\sum_n c_n|n\rangle$，$c_n=\langle n|\phi\rangle$。

    **第一步（展开能量泛函）**：把 $|\phi\rangle$ 按本征基展开，分子分母都化成对 $|c_n|^2$ 求和：

    $$E[\phi]=\frac{\sum_n E_n|c_n|^2}{\sum_n|c_n|^2}.$$

    这是以 $|c_n|^2$ 为权重的 $E_n$ 加权平均，故必不小于最小值 $E_0$：

    $$E[\phi]-E_0=\frac{\sum_n(E_n-E_0)|c_n|^2}{\sum_n|c_n|^2}\ge0.$$

    **第二步（等号条件）**：右端每一项非负，和为零当且仅当对每个满足 $E_n>E_0$ 的 $n$ 都有 $c_n=0$，即 $|\phi\rangle$ 只含基态分量，$|\phi\rangle\in\mathcal G_0$；反过来，$|\phi\rangle\in\mathcal G_0$ 时分子分母同为 $E_0\sum_n|c_n|^2$，等号成立。

    **结论**：对任何试探态，能量期望值都是基态能量的上界，且只有基态本身取到等号。$\square$

这条不等式的方向值得记住：变分给的是**上界**。算出来的数比真值大是正常的，比真值小则说明试探态或计算有错。

## 3. 驻值条件与定态方程

定理 2.1 只说极小值对应基态，没有说别的本征态在泛函上是什么样。把「求极小」放宽成「求驻值」，得到的就是整个定态薛定谔方程。

!!! abstract "定理 3.1（驻值条件）"
    设 $H$ 厄米，$E[\phi]$ 如定义 1.1。则 $E[\phi]$ 在 $|\phi\rangle$ 处对一切变分 $|\delta\phi\rangle$ 取驻值，当且仅当 $(H-E[\phi])|\phi\rangle=0$，即 $|\phi\rangle$ 是 $H$ 的本征态，此时驻值就是对应的本征值。

??? note "证明"
    **要证**：$\delta E=0$ 对一切 $|\delta\phi\rangle$ 成立当且仅当 $(H-E[\phi])|\phi\rangle=0$。

    **已知**：$H$ 厄米，$E[\phi]=N/D$，其中 $N=\langle\phi|H|\phi\rangle$、$D=\langle\phi|\phi\rangle$；$E[\phi]$ 是实数。

    **第一步（把变分拆成分子与分母）**：令 $|\phi\rangle\to|\phi\rangle+|\delta\phi\rangle$，保持到一阶，

    $$N\to N+\langle\delta\phi|H|\phi\rangle+\langle\phi|H|\delta\phi\rangle,\qquad D\to D+\langle\delta\phi|\phi\rangle+\langle\phi|\delta\phi\rangle.$$

    由商法则，

    $$\delta E=\frac{\delta N\cdot D-N\cdot\delta D}{D^2}=\frac{\langle\delta\phi|(H-E[\phi])|\phi\rangle+\langle\phi|(H-E[\phi])|\delta\phi\rangle}{\langle\phi|\phi\rangle}.$$

    **第二步（用厄米性合并两项）**：由 $H$ 厄米且 $E[\phi]$ 为实数，

    $$\langle\phi|(H-E[\phi])|\delta\phi\rangle=\langle\delta\phi|(H-E[\phi])|\phi\rangle^{*},$$

    代入上式得

    $$\delta E=\frac{2\operatorname{Re}\langle\delta\phi|(H-E[\phi])|\phi\rangle}{\langle\phi|\phi\rangle}.$$

    **第三步（读出驻值条件）**：右端对任意 $|\delta\phi\rangle$ 都为零，当且仅当算符 $H-E[\phi]$ 作用在 $|\phi\rangle$ 上给出零矢量，即 $(H-E[\phi])|\phi\rangle=0$。此时 $E[\phi]$ 是该本征态的本征值，故 $H$ 的每个本征态都是驻点。

    **结论**：变分的驻值条件就是定态薛定谔方程；极小值只对应基态，其余本征态是驻点而不是极小点。$\square$

## 4. 参数化试探函数与极小化

实用形式只有一步：在一个含参数的族 $\phi(\alpha_1,\dots,\alpha_n)$ 里取试探态，把 $E(\alpha)$ 算出来，令 $\partial E/\partial\alpha_i=0$ 求驻点，再把参数代回。因为定理 2.1 对族里每一个成员都成立，对参数取极小只会让上界更紧，不会破坏不等式。

族越大，最小值越不会变大：若 $\{\phi(\alpha)\}$ 含于 $\{\phi(\alpha,\beta)\}$，则后者的极小值不高于前者。因此参数越多，上界通常越紧，代价是计算量上升。反过来，若族里恰好含有精确基态，极小值就等于精确基态能量，等号成立。

把试探态限制在一个有限维子空间里做极小化（取一组线性组合系数当参数），极小值就是这个子空间上 $H$ 的最小本征值；子空间越大，这个最小本征值越接近真基态能量。这是数值求解定态问题的出发点，也是定理 2.1 在有限维上的版本。

与微扰的分工可以这样说：微扰需要小参数，给出的是近似值，本身没有误差方向的保证；变分不需要小参数，给出的是可靠的上界，但必须先猜一个试探函数。两者的交集是：把未微扰基态当作试探态，变分立刻给出微扰的一阶能量，见习题 3。

## 5. 线性 Ritz 法与基组

参数变分只调少数参数；更系统的做法是把试探态限制在一个有限维基底子空间里。把

$$|\phi\rangle=\sum_{i=1}^M c_i|\chi_i\rangle$$

代入能量泛函，$E[\phi]$ 变成系数 $c$ 的函数；对 $c_i$ 取驻值就得到矩阵本征值问题。基函数不必正交，因而同时出现哈密顿矩阵 $H$ 与重叠矩阵 $S$。

!!! abstract "定理 5.1（线性 Ritz 方程）"
    设 $S_{ij}=\langle\chi_i|\chi_j\rangle$，$H_{ij}=\langle\chi_i|H|\chi_j\rangle$，$c$ 为非零列向量。则

    $$E[\phi]=\frac{c^\dagger Hc}{c^\dagger Sc},$$

    其驻值由广义本征方程

    $$Hc=ESc$$

    给出。当 $\{\chi_i\}$ 线性无关时 $S$ 正定，广义本征值全为实数，且最小本征值不小于基态能量 $E_0$。

??? note "推导"
    **要证**：把 $|\phi\rangle=\sum_i c_i|\chi_i\rangle$ 代入 $E[\phi]$，由驻值条件得到 $Hc=ESc$。

    **已知**：$S_{ij}=\langle\chi_i|\chi_j\rangle$，$H_{ij}=\langle\chi_i|H|\chi_j\rangle$；$S$ 正定；$c\ne0$。

    **第一步（写成矩阵）**：分子 $\langle\phi|H|\phi\rangle=c^\dagger Hc$，分母 $\langle\phi|\phi\rangle=c^\dagger Sc$，故 $E=c^\dagger Hc/c^\dagger Sc$。

    **第二步（变分）**：对 $c^\dagger$ 作变分并令 $\delta E=0$，等价于

    $$\delta\big(c^\dagger Hc-E\,c^\dagger Sc\big)=\delta c^\dagger(Hc-ESc)=0.$$

    对任意 $\delta c^\dagger$ 成立，故 $Hc=ESc$。

    **第三步（实性与上界）**：$S$ 正定，令 $d=S^{1/2}c$，方程化为 $(S^{-1/2}HS^{-1/2})d=Ed$；中间矩阵厄米，本征值全为实数。任一 $|\phi\rangle$ 都是合法试探态，由定理 2.1 得 $E[\phi]\ge E_0$，故最小本征值也不小于 $E_0$。

    **结论**：线性变分归结为广义矩阵本征值问题；基底越大，最小本征值越接近 $E_0$。$\square$

在量子化学与固体计算中，常用原子轨道、高斯函数或平面波作基组；基组越大，变分上界越紧，但计算量也越大。激发态的处理要更小心：把试探态限制在与已知低能态正交的子空间里，才能对第一激发态给出上界；若只对能量取驻值而不约束正交性，变分结果可能落到基态。这正是 Ritz 法主要用于基态、激发态需额外正交化的原因。

## 例题

!!! example "例 1（无限深势阱的三角试探函数）"
    宽为 $L$ 的一维无限深势阱（$0<x<L$ 内 $V=0$，两端势无穷），精确基态能量为 $E_1=\frac{\pi^2\hbar^2}{2mL^2}\simeq4.93\frac{\hbar^2}{mL^2}$。取试探函数 $\phi(x)=x(L-x)$，求 $E[\phi]$ 并与精确值比较。

??? note "解答"
    端点为 $0$ 使分部积分没有边界项，动能期望值只含导数：

    $$E[\phi]=\frac{\hbar^2}{2m}\frac{\displaystyle\int_0^L|\phi'(x)|^2\,dx}{\displaystyle\int_0^L|\phi(x)|^2\,dx}.$$

    $\phi'(x)=L-2x$，两个积分都是多项式积分：

    $$\int_0^L(L-2x)^2\,dx=\frac{L^3}{3},\qquad \int_0^Lx^2(L-x)^2\,dx=\frac{L^5}{30}.$$

    代回得

    $$E[\phi]=\frac{\hbar^2}{2m}\cdot\frac{L^3/3}{L^5/30}=\frac{5\hbar^2}{mL^2}.$$

    它与精确值之比为 $5/(\pi^2/2)=10/\pi^2\simeq1.013$：上界只比真值高约 $1.3\%$，与定理 2.1 的方向一致。

!!! example "例 2（高斯试探函数估计氢原子基态能量）"
    取氢原子试探波函数 $\psi(r)=e^{-\lambda r^2}$（$\lambda>0$，未归一化），求基态能量上界并对 $\lambda$ 极小化。精确基态能量为 $-e^2/(2a_0)$，其中 $a_0=\hbar^2/(me^2)$。

??? note "解答"
    归一化积分

    $$\int|\psi|^2\,\mathrm d^3r=4\pi\int_0^\infty r^2e^{-2\lambda r^2}\,\mathrm dr=\left(\frac{\pi}{2\lambda}\right)^{3/2}.$$

    动能：$\psi$ 是三个一维高斯的乘积，$\langle p^2\rangle=3\hbar^2\lambda$，故 $\langle T\rangle=3\hbar^2\lambda/(2m)$；也可直接算 $\int|\nabla\psi|^2$ 得到同一结果。

    势能：由 $\int_0^\infty r e^{-2\lambda r^2}\,\mathrm dr=1/(4\lambda)$，

    $$\langle1/r\rangle=\frac{4\pi}{\langle\psi|\psi\rangle}\int_0^\infty r e^{-2\lambda r^2}\,\mathrm dr=2\sqrt{\frac{2\lambda}{\pi}},$$

    故 $\langle V\rangle=-e^2\langle1/r\rangle=-2e^2\sqrt{2\lambda/\pi}$。于是

    $$E(\lambda)=\frac{3\hbar^2\lambda}{2m}-2e^2\sqrt{\frac{2\lambda}{\pi}}.$$

    令 $dE/d\lambda=0$，得

    $$\lambda_*=\frac{8}{9\pi a_0^2},\qquad E_{\min}=-\frac{4e^2}{3\pi a_0}\simeq-0.4244\frac{e^2}{a_0}.$$

    精确值为 $-0.5e^2/a_0$，变分上界高约 $15\%$；误差来自高斯函数在 $r\to\infty$ 衰减过快，缺少精确基态的指数尾巴。

## 习题

1. 取试探函数 $\phi_a(x)=\left(\frac{2a}{\pi}\right)^{1/4}e^{-ax^2}$ 估计一维谐振子 $H=\frac{p^2}{2m}+\frac12m\omega^2x^2$ 的基态能量；对 $a$ 极小化并说明结果。

2. 设 $H$ 厄米、有下界，基态能量为 $E_0$。证明定理 2.1 的不等式等价于：对一切 $|\phi\rangle$ 有 $\langle\phi|(H-E_0)|\phi\rangle\ge0$，即算符 $H-E_0$ 半正定。

3. 设 $H=H_0+\lambda H_1$，$|0\rangle$ 是 $H_0$ 的归一化基态。把 $|0\rangle$ 当作试探态，求 $E[|0\rangle]$ 并与一阶微扰能量比较；再用基态二阶修正 $E_0^{(2)}\le0$ 验证它确实是上界。

??? note "习题答案"
    **1.** 对 $\phi_a$ 计算 $\langle p^2\rangle=\hbar^2a$ 与 $\langle x^2\rangle=1/(4a)$，得

    $$E(a)=\frac{\hbar^2a}{2m}+\frac{m\omega^2}{8a}.$$

    极小化 $dE/da=0$ 给出 $a=\frac{m\omega}{2\hbar}$，代回得 $E_{\min}=\frac12\hbar\omega$，恰好等于精确基态能量，因为 Gaussian 试探函数包含了谐振子基态。

    **2.** 由 $E[\phi]=\langle\phi|H|\phi\rangle/\langle\phi|\phi\rangle$ 与 $\langle\phi|\phi\rangle>0$，

    $$E[\phi]\ge E_0\iff\langle\phi|H|\phi\rangle\ge E_0\langle\phi|\phi\rangle\iff\langle\phi|(H-E_0)|\phi\rangle\ge0.$$

    三个不等式互相等价，故半正定与「$E_0$ 是谱的下确界」是同一件事。

    **3.** $|0\rangle$ 已归一化，且 $H_0|0\rangle=E_0^{(0)}|0\rangle$，故

    $$E[|0\rangle]=\langle0|H_0+\lambda H_1|0\rangle=E_0^{(0)}+\lambda\langle0|H_1|0\rangle=E_0^{(0)}+\lambda E_0^{(1)},$$

    正好是微扰论的一阶能量。精确基态为 $E_0=E_0^{(0)}+\lambda E_0^{(1)}+\lambda^2E_0^{(2)}+\cdots$，其中

    $$E_0^{(2)}=\sum_{m\ne0}\frac{|\langle m|H_1|0\rangle|^2}{E_0^{(0)}-E_m^{(0)}}\le0,$$

    因此 $E[|0\rangle]-E_0=-\lambda^2E_0^{(2)}+O(\lambda^3)\ge0$，与定理 2.1 的结论一致。

## 相关页面

- 概览：[定态微扰与散射](perturbation-scattering.md)——本页所属三页的总览。
- 上一个主题：[定态微扰：非简并与简并](perturbation-scattering-stationary.md)——需要小参数的另一条路。
- 下一个主题：[散射截面与分波分析](perturbation-scattering-cross-section.md)——连续谱的近似。
- 同一主题的展开：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)——标度变分、氦原子、WKB 与绝热近似。
- 语言基础：[形式体系与态矢量](formalism.md)——厄米算符、谱分解与期望值。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
