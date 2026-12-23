# 椭圆函数与 Theta 函数

椭圆函数是复平面上的双周期亚纯函数，Weierstrass $\wp$ 函数与 Eisenstein 级数给出其基本构造与模变换行为；Jacobi theta 函数作为 $z$ 的函数是拟双周期的，其乘积公式与模变换律把椭圆函数与平方和定理联系起来。本页先建立双周期函数的结构约束并构造 $\wp$，再引入 Eisenstein 级数与 theta 乘积，最后证明 theta 的模变换律以及二平方、四平方定理。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Laurent 展开与残数定理](laurent-residue.md)、[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)。后续：本页是复变函数主线的收束页，theta 变换律与 [Fourier 变换与 Paley–Wiener 定理](fourier-transform.md) 中的 Poisson 求和、[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md) 中的 theta 积分表示相呼应。

## 1. 双周期函数与残数定理

紧致基本域上的残数守恒与零点—极点计数是椭圆函数最基本的约束；先由它们排除非平凡双周期整函数。

!!! abstract "定义 1.1（双周期函数、格与基本平行四边形）"
    设 $f$ 在 $\mathbb C$ 上亚纯，且存在在 $\mathbb R$ 上线性无关的 $\omega_1,\omega_2\ne0$ 使 $f(z+\omega_j)=f(z)$（$j=1,2$），则称 $f$ 为**双周期函数**。伸缩后可设周期为 $1$ 与 $\tau$（$\operatorname{Im}\tau>0$）；记格 $\Lambda=\mathbb Z+\tau\mathbb Z$ 与基本平行四边形 $P_0=\{a+b\tau:0\le a,b<1\}$。双周期亚纯函数称为**椭圆函数**，它在 $P_0$ 内极点的个数（计重数）称为**阶**。

!!! abstract "定理 1.1（双周期整函数必为常数）"
    若整函数 $f$ 以 $1$ 与 $\tau$（$\operatorname{Im}\tau>0$）为周期，则 $f$ 为常数。

??? note "证明"
    **要证**：$f$ 为常数。
    **已知**：$\overline{P_0}$ 是紧集，$f$ 在 $\mathbb C$ 上连续，Liouville 定理。
    **第一步**：每个 $z\in\mathbb C$ 都可写成 $w+n+m\tau$（$w\in P_0$），故 $|f(z)|$ 由 $f$ 在紧集 $\overline{P_0}$ 上的值控制，$f$ 有界。
    **结论**：由 Liouville 定理，$f$ 为常数。$\square$

!!! abstract "定理 1.2（残数守恒与零点计数）"
    设 $f$ 为椭圆函数，平移 $P_0$ 使 $\partial P_0$ 不经过 $f$ 的零点或极点。则 $f$ 在 $P_0$ 内所有极点的残数之和为 $0$，$f$ 的阶至少为 $2$，且 $f$ 在 $P_0$ 内的零点个数（计重数）等于它的阶。

??? note "证明"
    **要证**：残数和为 $0$，阶至少为 $2$，零点数等于阶。
    **已知**：残数定理、辐角原理、$f$ 的双周期性。
    **第一步**：相对边上的积分因周期性与方向相反而相消，故 $\int_{\partial P_0}f\,dz=0$；由残数定理，$f$ 在 $P_0$ 内的残数和为 $0$。
    **第二步**：若阶为 $1$，则 $P_0$ 内只有一个一阶极点，其残数非零，与第一步矛盾，故阶至少为 $2$。
    **第三步**：同理 $\int_{\partial P_0} f'/f\,dz=0$，因为 $f'/f$ 也是双周期函数；由辐角原理，$0=\frac1{2\pi\mathrm i}\int_{\partial P_0}f'/f\,dz=N_0-N_\infty$，故零点数等于阶。
    **结论**：三条结论成立。$\square$

## 2. Weierstrass $\wp$ 函数

为了得到阶为 $2$ 的椭圆函数，Weierstrass 模仿 $\sum_{\omega}(z-\omega)^{-2}$ 的对称求和，并减去使级数收敛的常数项。

!!! abstract "定义 2.1（Weierstrass $\wp$ 函数）"
    记 $\Lambda^*=\Lambda\setminus\{0\}$，定义

    $$\wp(z)=\frac1{z^2}+\sum_{\omega\in\Lambda^*}\left[\frac1{(z+\omega)^2}-\frac1{\omega^2}\right].$$

    被求和项在 $z$ 于紧集上时为 $O(|\omega|^{-3})$，故级数在 $\mathbb C\setminus\Lambda$ 的紧集上绝对一致收敛；$\wp$ 为亚纯函数，格点处有二阶极点。

!!! abstract "定理 2.1（$\wp$ 的椭圆性）"
    $\wp$ 以 $1$ 与 $\tau$ 为周期，在格点处有且仅有二阶极点，因而是阶为 $2$ 的椭圆函数。

??? note "证明"
    **要证**：$\wp$ 双周期，且极点全为格点处的二阶极点。
    **已知**：定义 2.1 的收敛性，$\Lambda$ 关于原点对称。
    **第一步**：逐项求导得 $\wp'(z)=-2\sum_{\omega\in\Lambda}(z+\omega)^{-3}$，该级数内闭一致收敛；于是 $\wp(z+1)-\wp(z)$ 与 $\wp(z+\tau)-\wp(z)$ 为常数 $a,b$。
    **第二步**：由 $\omega\mapsto-\omega$ 知 $\wp$ 为偶函数，故 $a=\wp(1/2)-\wp(-1/2)=0$、$b=\wp(\tau/2)-\wp(-\tau/2)=0$，即 $\wp$ 双周期。
    **第三步**：在 $z=0$ 附近 $\wp(z)=z^{-2}+$全纯项；由双周期性，每个格点都是二阶极点，其余点全纯，故阶为 $2$。
    **结论**：$\wp$ 为椭圆函数。$\square$

!!! abstract "定理 2.2（半周期值与 Weierstrass 方程）"
    令 $e_1=\wp(1/2)$、$e_2=\wp(\tau/2)$、$e_3=\wp((1+\tau)/2)$。则 $e_1,e_2,e_3$ 两两不同，且

    $$\wp'(z)^2=4(\wp(z)-e_1)(\wp(z)-e_2)(\wp(z)-e_3).$$

??? note "证明"
    **要证**：三值互异且上式成立。
    **已知**：$\wp$ 偶、$\wp'$ 奇且均为椭圆函数；$\wp'$ 在格点有三阶极点，故阶为 $3$，零点数也为 $3$（定理 1.2）。
    **第一步**：由奇偶性与周期性，$\wp'(1/2)=-\wp'(-1/2)=-\wp'(1/2)$，故 $\wp'(1/2)=0$；同理 $\wp'(\tau/2)=\wp'((1+\tau)/2)=0$。这三个零点计重数共 $3$ 个，故就是 $\wp'$ 的全部零点，且均为单零点。
    **第二步**：若 $e_1=e_2$，则 $\wp-e_1$ 在 $1/2$ 与 $\tau/2$ 各有至少二阶零点，总数超过阶 $2$，与定理 1.2 矛盾；其余同理，故三值互异。
    **第三步**：$F=(\wp-e_1)(\wp-e_2)(\wp-e_3)$ 与 $\wp'^2$ 在半周期处均为二阶零点、在格点处均为六阶极点，故 $\wp'^2/F$ 为双周期整函数；由定理 1.1 它是常数，比较 $z=0$ 处首项系数得该常数为 $4$。
    **结论**：定理成立。$\square$

## 3. Eisenstein 级数、模变换与除数和

Eisenstein 级数是 $\wp$ 展开中自然出现的双周期和；它的模变换律是 theta 变换律的原型，其 Fourier 展开则把系数写成除数和。

!!! abstract "定义 3.1（Eisenstein 级数）"
    记 $\mathbb H=\{\tau\in\mathbb C:\operatorname{Im}\tau>0\}$。对 $k\ge3$ 与 $\tau\in\mathbb H$，定义

    $$E_k(\tau)=\sum_{(n,m)\ne(0,0)}\frac1{(n+m\tau)^k}.$$

!!! abstract "定理 3.1（收敛性与模变换律）"
    对 $k\ge3$，$E_k$ 在 $\mathbb H$ 上全纯；$k$ 为奇数时 $E_k\equiv0$；且

    $$E_k(\tau+1)=E_k(\tau),\qquad E_k(-1/\tau)=\tau^kE_k(\tau).$$

??? note "证明"
    **要证**：三条性质。
    **已知**：当 $\operatorname{Im}\tau\ge\delta>0$ 时，$\sum_{(n,m)\ne0}|n+m\tau|^{-r}$ 对 $r>2$ 一致收敛。
    **第一步**：因 $k\ge3$，故 $k>2$，级数在 $\operatorname{Im}\tau\ge\delta$ 上绝对一致收敛，$E_k$ 在 $\mathbb H$ 上全纯。
    **第二步**：$(n,m)\mapsto(-n,-m)$ 使每项乘以 $(-1)^k$，故奇数 $k$ 时 $E_k=-E_k$，即 $E_k\equiv0$。
    **第三步**：$\tau\mapsto\tau+1$ 时 $n+m(\tau+1)=(n+m)+m\tau$，重排指标得第一式；$\tau\mapsto-1/\tau$ 时 $n+m(-1/\tau)=\tau^{-1}(n\tau-m)$，重排指标得第二式。
    **结论**：定理成立。$\square$

!!! abstract "定理 3.2（$\wp$ 的 Laurent 展开与 Weierstrass 方程）"
    在 $z=0$ 附近，

    $$\wp(z)=\frac1{z^2}+\sum_{k\ge1}(2k+1)E_{2k+2}z^{2k}.$$

    若 $g_2=60E_4$、$g_3=140E_6$，则 $\wp'^2=4\wp^3-g_2\wp-g_3$。

??? note "证明"
    **要证**：上述展开与方程。
    **已知**：定义 2.1、定理 3.1、定理 1.1。
    **第一步**：把定义 2.1 中的 $\omega$ 换成 $-\omega$，用 $(1-w)^{-2}=\sum_{l\ge0}(l+1)w^l$ 展开，得 $\wp(z)=z^{-2}+\sum_{l\ge1}(l+1)E_{l+2}z^l$；奇数 $E_{l+2}$ 为零，故只剩 $l=2k$。
    **第二步**：由该展开可见 $D=\wp'^2-4\wp^3+g_2\wp+g_3$ 在 $0$ 附近无负幂项且 $D(0)=0$；双周期性使 $D$ 为整函数，由定理 1.1 得 $D$ 为常数，故 $D\equiv0$。
    **结论**：展开与方程成立。$\square$

!!! abstract "定理 3.3（Eisenstein 级数的 Fourier 展开）"
    设 $k\ge4$ 为偶数，$\sigma_\ell(r)=\sum_{d\mid r}d^\ell$，$\zeta(k)=\sum_{n\ge1}n^{-k}$。则

    $$E_k(\tau)=2\zeta(k)+\frac{2(-1)^{k/2}(2\pi)^k}{(k-1)!}\sum_{r\ge1}\sigma_{k-1}(r)e^{2\pi\mathrm i\tau r}.$$

??? note "证明"
    **要证**：上述 Fourier 展开。
    **已知**：对 $k\ge2$ 与 $\operatorname{Im}\tau>0$，$\sum_{n\in\mathbb Z}(n+\tau)^{-k}=\frac{(-2\pi\mathrm i)^k}{(k-1)!}\sum_{r\ge1}r^{k-1}e^{2\pi\mathrm i\tau r}$（复 Poisson 求和，这里直接引用）。
    **第一步**：$k$ 为偶数时由 $(n,m)\mapsto(-n,-m)$ 得 $E_k=2\zeta(k)+2\sum_{m\ge1}\sum_{n\in\mathbb Z}(n+m\tau)^{-k}$。
    **第二步**：对每个 $m\ge1$ 用已知恒等式（把 $\tau$ 换成 $m\tau$），得 $E_k=2\zeta(k)+\frac{2(-2\pi\mathrm i)^k}{(k-1)!}\sum_{m,r\ge1}r^{k-1}e^{2\pi\mathrm i\tau mr}$；令 $N=mr$，内层和为 $\sum_{N\ge1}\sigma_{k-1}(N)e^{2\pi\mathrm i\tau N}$。
    **第三步**：$k$ 为偶数时 $(-2\pi\mathrm i)^k=(-1)^{k/2}(2\pi)^k$，代入即得。
    **结论**：展开式成立。$\square$

## 4. Theta 函数与乘积公式

Theta 函数在 $z$ 方向是拟双周期的，其无穷乘积形式与模变换律是下一节平方和定理的关键。

!!! abstract "定义 4.1（Jacobi Theta 函数与三重乘积）"
    对 $z\in\mathbb C$、$\tau\in\mathbb H$，令 $q=e^{\pi\mathrm i\tau}$，定义

    $$\Theta(z|\tau)=\sum_{n\in\mathbb Z}e^{\pi\mathrm i n^2\tau}e^{2\pi\mathrm i n z},\qquad \Pi(z|\tau)=\prod_{n\ge1}(1-q^{2n})(1+q^{2n-1}e^{2\pi\mathrm i z})(1+q^{2n-1}e^{-2\pi\mathrm i z}),$$

    并记 $\theta(\tau)=\Theta(0|\tau)$。

!!! abstract "定理 4.1（Theta 乘积公式）"
    对一切 $z\in\mathbb C$ 与 $\tau\in\mathbb H$，有 $\Theta(z|\tau)=\Pi(z|\tau)$。特别地，令 $q=e^{\pi\mathrm i\tau}$，则

    $$\theta(\tau)=\prod_{n\ge1}(1-q^{2n})(1+q^{2n-1})^2\ne0.$$

??? note "证明"
    **要证**：$\Theta=\Pi$，以及 $z=0$ 时的乘积与无零点。
    **已知**：两函数在 $z$ 上整，且都满足 $f(z+1)=f(z)$、$f(z+\tau)=e^{-\pi\mathrm i\tau}e^{-2\pi\mathrm i z}f(z)$；两者的零点集都是 $\frac{1+\tau}{2}+\Lambda$ 且为单零点（由定义与因子配对直接验证）。
    **第一步**：$F(z)=\Theta(z|\tau)/\Pi(z|\tau)$ 在 $z$ 上整且双周期，由定理 1.1 得 $F(z)=c(\tau)$。
    **第二步**：在 $\Theta=c\Pi$ 中取 $z=1/2$ 与 $z=1/4$ 并比较，得 $c(\tau)=c(4\tau)$；迭代 $c(\tau)=c(4^m\tau)$，令 $m\to\infty$，由 $|q^{4^m}|=e^{-\pi 4^m\operatorname{Im}\tau}\to0$ 及两函数在 $q=0$ 处取值 $1$，得 $c(\tau)=1$。
    **结论**：$\Theta=\Pi$；令 $z=0$ 得 $\theta$ 的乘积，各因子非零，故 $\theta$ 在 $\mathbb H$ 上无零点。$\square$

## 5. Theta 变换律与平方和定理

Theta 函数在 $\tau\mapsto-1/\tau$ 下的变换律是整页的枢纽；它给出模不变量判别，并足以确定二平方与四平方的生成函数。

!!! abstract "定理 5.1（Theta 的模变换律）"
    若 $\tau\in\mathbb H$，则对一切 $z\in\mathbb C$，

    $$\Theta\!\left(z\,\middle|\,-\frac1\tau\right)=\sqrt{\frac{\tau}{\mathrm i}}\,e^{\pi\mathrm i\tau z^2}\Theta(z\tau\mid\tau),$$

    其中平方根取 $\tau=\mathrm it$（$t>0$）时为正的支。特别地，$\theta(-1/\tau)=\sqrt{\tau/\mathrm i}\,\theta(\tau)$。

??? note "推导"
    **要证**：上述变换律。
    **已知**：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)中推论 2.1：对 $t>0$、$a\in\mathbb R$，$\sum_{n\in\mathbb Z}e^{-\pi t(n+a)^2}=t^{-1/2}\sum_{n\in\mathbb Z}e^{-\pi n^2/t}e^{2\pi\mathrm i n a}$；全纯开拓的唯一性定理。
    **第一步**：先设 $z=x\in\mathbb R$、$\tau=\mathrm it$（$t>0$）。左端为 $\Theta(x|\mathrm i/t)$；在推论 2.1 中取 $a=x$，并把左端按 $e^{-\pi t(n+x)^2}=e^{-\pi tx^2}e^{-\pi tn^2}e^{-2\pi ntx}$ 展开，得 $\Theta(x|\mathrm i/t)=\sqrt t\,e^{-\pi tx^2}\Theta(x\tau|\tau)=\sqrt{\tau/\mathrm i}\,e^{\pi\mathrm i\tau x^2}\Theta(x\tau|\tau)$。
    **第二步**：固定 $\tau$ 时两边关于 $z$ 整，固定 $z$ 时两边关于 $\tau$ 在 $\mathbb H$ 上全纯；它们在实轴（$z$ 方向）与虚轴（$\tau$ 方向）上一致，由全纯开拓的唯一性，等式对整个 $\mathbb C\times\mathbb H$ 成立。
    **结论**：变换律成立；令 $z=0$ 得 $\theta$ 的变换律。$\square$

!!! abstract "引理 5.1（模不变量引理）"
    设 $f$ 在 $\mathbb H$ 上全纯，满足 $f(\tau+2)=f(\tau)$、$f(-1/\tau)=f(\tau)$，且 $f$ 有界。则 $f$ 为常数。

??? note "证明"
    **要证**：$f$ 为常数。
    **已知**：$f$ 的变换律与有界性；最大模原理。
    **第一步**：$\tau\mapsto\tau+2$ 与 $\tau\mapsto-1/\tau$ 生成的作用使 $\mathbb H$ 的基本域为 $\mathcal F=\{|\operatorname{Re}\tau|\le1,\ |\tau|\ge1\}$；其边界由这两个变换识别，各尖点处由有界性可得有限极限。
    **第二步**：于是 $f$ 延拓为紧致化基本域上的全纯函数；由最大模原理（紧致化基本域上的全纯函数为常数），$f$ 为常数。
    **结论**：$f$ 为常数。$\square$

!!! abstract "定理 5.2（二平方定理）"
    记 $r_2(n)$ 为把 $n$ 写成两个整数平方和的表示数，$d_1(n)$ 与 $d_3(n)$ 分别为 $n$ 的正因数中模 $4$ 余 $1$ 与余 $3$ 的个数。则 $r_2(n)=4(d_1(n)-d_3(n))$。

??? note "证明"
    **要证**：$r_2(n)=4(d_1(n)-d_3(n))$。
    **已知**：$q=e^{\pi\mathrm i\tau}$，$\theta(\tau)^2=1+\sum_{n\ge1}r_2(n)q^n$；引理 5.1、定理 5.1 与定理 4.1 的无零点结论。
    **第一步**：令 $C(\tau)=2\sum_{n\in\mathbb Z}(q^n+q^{-n})^{-1}$。展开得

    $$C(\tau)=1+4\sum_{n\ge1}\frac{q^n}{1+q^{2n}}=1+4\sum_{k\ge1}(d_1(k)-d_3(k))q^k,$$

    其中第二步按 $q^n/(1+q^{2n})=\sum_{j\ge0}(-1)^j q^{(2j+1)n}$ 合并同类项。
    **第二步**：由定理 5.1，$\theta^2$ 满足 $F(\tau+2)=F(\tau)$、$F(\tau)=(\mathrm i/\tau)F(-1/\tau)$；$C$ 的同一变换律可由 Poisson 求和直接验证。两者在 $\operatorname{Im}\tau\to\infty$ 时都趋于 $1$，在尖点处有界，故 $f=C/\theta^2$ 在 $\mathbb H$ 上全纯、有界并满足引理 5.1。
    **第三步**：由引理 5.1，$f$ 为常数；令 $\operatorname{Im}\tau\to\infty$ 得 $f\equiv1$，故 $\theta^2=C$。比较 $q^k$ 的系数得 $r_2(k)=4(d_1(k)-d_3(k))$。
    **结论**：二平方定理成立。$\square$

!!! abstract "定理 5.3（四平方定理）"
    每个正整数都可写成四个整数平方之和；记 $r_4(n)$ 为表示数，$\sigma_1^*(n)$ 为 $n$ 的不被 $4$ 整除的正因数之和，则 $r_4(n)=8\sigma_1^*(n)$。

??? note "证明"
    **要证**：$r_4(n)=8\sigma_1^*(n)$。
    **已知**：$\theta(\tau)^4=1+\sum_{n\ge1}r_4(n)q^n$；引理 5.1；条件收敛的权 $2$ Eisenstein 级数 $F(\tau)=\sum_{m}\sum_{n}(m\tau+n)^{-2}$（先对 $n$ 求和）与 $E_2^*(\tau)=F(\tau/2)-4F(2\tau)$。
    **第一步**：把 $F$ 的 Fourier 展开代入 $E_2^*$，得

    $$E_2^*(\tau)=-\pi^2-8\pi^2\sum_{k\ge1}\sigma_1^*(k)e^{\pi\mathrm i k\tau},$$

    故 $\theta^4=-E_2^*/\pi^2$ 等价于 $r_4(k)=8\sigma_1^*(k)$。
    **第二步**：验证 $E_2^*$ 满足 $E_2^*(\tau+2)=E_2^*(\tau)$、$E_2^*(\tau)=-\tau^{-2}E_2^*(-1/\tau)$，且 $E_2^*(\tau)\to-\pi^2$（$\operatorname{Im}\tau\to\infty$）；$-\pi^2\theta^4$ 具有相同的变换律与尖点行为。于是 $E_2^*/\theta^4$ 在 $\mathbb H$ 上全纯、有界并满足引理 5.1，故为常数；比较 $\operatorname{Im}\tau\to\infty$ 的极限得该常数为 $-\pi^2$。
    **结论**：$\theta^4=-E_2^*/\pi^2$，比较系数即得四平方公式。$\square$

## 例题

!!! example "例 6.1"
    证明 Weierstrass 半周期值满足 $e_1+e_2+e_3=0$。

??? note "解答"
    由定理 3.2，$\wp'^2=4\wp^3-g_2\wp-g_3$；在半周期处 $\wp'=0$，故 $e_1,e_2,e_3$ 是三次多项式 $4x^3-g_2x-g_3$ 的根。由定理 2.2，它们两两不同，故为全部根；该多项式 $x^2$ 项系数为 $0$，由根与系数的关系得 $e_1+e_2+e_3=0$。

!!! example "例 6.2"
    用二平方定理计算 $r_2(25)$ 与 $r_2(10)$。

??? note "解答"
    $25$ 的正因数为 $1,5,25$，都模 $4$ 余 $1$，故 $d_1(25)=3$、$d_3(25)=0$，$r_2(25)=4\cdot3=12$（对应 $(\pm5,0),(0,\pm5),(\pm3,\pm4),(\pm4,\pm3)$ 共 $4+8=12$ 对）。
    $10$ 的正因数为 $1,2,5,10$，其中 $1,5\equiv1\bmod4$、$2,10\equiv2\bmod4$，故 $d_1(10)=2$、$d_3(10)=0$，$r_2(10)=8$。

## 习题

1. 设 $f$ 为椭圆函数，零点为 $a_1,\dots,a_m$、极点为 $b_1,\dots,b_m$（均在 $P_0$ 内计重数）。证明 $a_1+\cdots+a_m-b_1-\cdots-b_m\in\Lambda$。
2. 用二平方与四平方公式计算 $r_2(13)$ 与 $r_4(3)$。

??? note "习题答案"
    **1.** 考虑 $\int_{\partial P_0} zf'(z)/f(z)\,dz$。由残数定理（$f'/f$ 在零点、极点处的残数为零点、极点的阶）该积分等于 $2\pi\mathrm i(\sum a_i-\sum b_i)$。另一方面，利用 $f'/f$ 的周期性合并相对边：横向一对边给出 $-\tau\int_0^1 f'/f\,dx$，纵向一对边给出 $\int_0^\tau f'/f\,dz$，两者都是 $2\pi\mathrm i$ 的整数倍乘 $1$ 或 $\tau$。故差落在 $\Lambda$ 中。

    **2.** $13$ 的正因数 $1,13$ 均模 $4$ 余 $1$，故 $d_1=2,d_3=0,r_2(13)=8$。$3$ 的正因数 $1,3$ 分别模 $4$ 余 $1,3$；不被 $4$ 整除的因数为 $1,3$，$\sigma_1^*(3)=4$，故 $r_4(3)=32$。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Laurent 展开与残数定理](laurent-residue.md)、[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)
- 后续：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)、[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)、[Zeta 函数的零点与素数定理](prime-number-theorem.md)
- 对照：[共形映射与 Riemann 映射定理](conformal.md)、[调和函数与多复变](harmonic.md)、[留数及其应用](../math-physics/residue.md)
- 返回：[复变函数目录](index.md)

