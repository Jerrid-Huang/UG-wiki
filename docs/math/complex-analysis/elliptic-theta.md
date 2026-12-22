# 椭圆函数与 Theta 函数

椭圆函数是复平面上的双周期亚纯函数，它的存在性由 Weierstrass $\wp$ 函数给出，而所有椭圆函数都是 $\wp$ 与 $\wp'$ 的有理函数。另一方面，Jacobi theta 函数作为 $z$ 的函数是拟双周期的，作为 $\tau$ 的函数具有模变换律；它的乘积公式与模性把椭圆函数、分拆、平方和定理联系在一起。本页先建立椭圆函数的基本结构，再证明 theta 乘积公式、模变换律以及二平方与四平方定理。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Laurent 展开与残数定理](laurent-residue.md)、[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)、[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)。后续：本页是当前阅读顺序的终点，模变换与 theta 恒等式可与 [Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)中的 Poisson 求和、[Zeta 函数的零点与素数定理](prime-number-theorem.md)对照；也可在[复变函数目录](index.md)中按另一条路线复习。

## 1. 双周期函数与残数定理

多项式的周期性在复平面上的推广是双周期亚纯函数。紧致基本域上的残数守恒与零点—极点计数，是这类函数最基本的结构性约束。

!!! abstract "定义 1.1（双周期函数、格与基本平行四边形）"
    若 $f$ 在 $\mathbb C$ 上亚纯，且存在在 $\mathbb R$ 上线性无关的 $\omega_1,\omega_2\ne0$ 使 $f(z+\omega_j)=f(z)$（$j=1,2$），则称 $f$ 为**双周期函数**。经伸缩可设周期为 $1$ 与 $\tau$（$\operatorname{Im}\tau>0$），并记格 $\Lambda=\mathbb Z+\tau\mathbb Z$ 与基本平行四边形 $P_0=\{a+b\tau:0\le a,b<1\}$。双周期亚纯函数称为**椭圆函数**；它在 $P_0$ 内极点个数（计重数）称为它的**阶**。

!!! abstract "定理 1.1（双周期整函数必为常数）"
    若 $f$ 是整函数且有周期 $1$ 与 $\tau$（$\operatorname{Im}\tau>0$），则 $f$ 为常数。

??? note "证明"
    **要证**：$f$ 为常数。
    **已知**：$f$ 整且 $f(z+n+m\tau)=f(z)$；$\overline{P_0}$ 是紧集；Liouville 定理。
    **第一步**：每个 $z\in\mathbb C$ 都等于某个 $w\in P_0$ 加上格点，故 $f$ 的值由 $f|_{\overline{P_0}}$ 决定；由连续性，$|f|$ 在 $\overline{P_0}$ 上有界，于是 $f$ 在整个 $\mathbb C$ 上有界。
    **第二步**：由 Liouville 定理，有界整函数必为常数。
    **结论**：$f$ 为常数。$\square$

!!! abstract "定理 1.2（残数守恒、极点下界与零点计数）"
    设 $f$ 为椭圆函数，其基本平行四边形边界不经过 $f$ 的极点或零点（否则平移 $P_0$ 使其避开）。则 $f$ 在 $P_0$ 内所有极点的残数之和为 $0$；$f$ 的阶至少为 $2$；$f$ 在 $P_0$ 内的零点个数（计重数）等于它的阶。

??? note "证明"
    **要证**：残数和为零、阶至少 $2$、零点数等于阶。
    **已知**：残数公式与辐角原理；$f(z+1)=f(z)=f(z+\tau)$；$f$ 在 $P_0$ 内只有有限个极点（否则有聚点）。
    **第一步**：沿 $\partial P_0$ 的积分中，两对对边上的积分因周期性与反向而相消，故 $\int_{\partial P_0}f\,dz=0$。由残数公式，$\int_{\partial P_0}f\,dz=2\pi i\sum\operatorname{Res}f$，故残数和为零。若只有一个一阶极点，其残数非零，矛盾；因此极点个数至少为 $2$。
    **第二步**：同理 $\int_{\partial P_0}f'/f\,dz=0$，因为 $f'/f$ 也是双周期函数；由辐角原理，$\frac1{2\pi i}\int_{\partial P_0}f'/f\,dz=N_{\rm zero}-N_{\rm pole}$，故 $N_{\rm zero}=N_{\rm pole}$。
    **结论**：三条结论成立。$\square$

## 2. Weierstrass $\wp$ 函数

为了构造一个阶为 $2$ 的椭圆函数，模仿余切函数的对称求和，把 $\sum_{\omega\in\Lambda}(z+\omega)^{-2}$ 中的非绝对收敛部分减去：

!!! abstract "定义 2.1（Weierstrass $\wp$ 函数）"
    记 $\Lambda^*=\Lambda\setminus\{0\}$，定义

    $$\wp(z)=\frac{1}{z^2}+\sum_{\omega\in\Lambda^*}\left[\frac{1}{(z+\omega)^2}-\frac{1}{\omega^2}\right].$$

    由于被求和项在 $|\omega|\to\infty$ 时为 $O(|\omega|^{-3})$，而 $\sum_{\omega\in\Lambda^*}|\omega|^{-r}$ 在 $r>2$ 时收敛，这个级数在 $\Lambda$ 外的紧集上一致收敛，定义 $\mathbb C\setminus\Lambda$ 上的亚纯函数，并在每个格点处有二阶极点。

!!! abstract "定理 2.1（$\wp$ 的椭圆性）"
    $\wp$ 是以 $1$ 和 $\tau$ 为周期的椭圆函数，在格点处有且仅有二阶极点，阶为 $2$。

??? note "证明"
    **要证**：$\wp$ 双周期且其极点全为格点处的二阶极点。
    **已知**：定义 2.1 的级数收敛性；$\Lambda$ 对称。
    **第一步**：逐项求导得 $\wp'(z)=-2\sum_{\omega\in\Lambda}(z+\omega)^{-3}$，该级数在 $\Lambda$ 外的紧集上绝对一致收敛，故可逐项求导；由求和变量平移可知 $\wp'$ 具有周期 $1$ 与 $\tau$。于是 $\wp(z+1)-\wp(z)$ 与 $\wp(z+\tau)-\wp(z)$ 为常数 $a,b$。
    **第二步**：把定义中的求和指标 $\omega$ 换成 $-\omega$ 可知 $\wp$ 是偶函数。于是 $a=\wp(-1/2+1)-\wp(-1/2)=\wp(1/2)-\wp(-1/2)=0$，同理 $b=\wp(-\tau/2+\tau)-\wp(-\tau/2)=0$。故 $\wp$ 以 $1,\tau$ 为周期。
    **第三步**：由定义，$\wp(z)-z^{-2}$ 在 $z=0$ 附近全纯；由双周期性，其余格点也都是二阶极点；除格点外级数局部一致收敛给出全纯性。所以阶为 $2$。
    **结论**：定理成立。$\square$

!!! abstract "定理 2.2（半周期值与三次方程）"
    令 $e_1=\wp(1/2)$、$e_2=\wp(\tau/2)$、$e_3=\wp((1+\tau)/2)$。则 $e_1,e_2,e_3$ 两两不同，且

    $$\wp'(z)^2=4(\wp(z)-e_1)(\wp(z)-e_2)(\wp(z)-e_3).$$

??? note "证明"
    **要证**：三值互异且上述恒等式成立。
    **已知**：$\wp$ 偶、$\wp'$ 奇且均为椭圆函数；$\wp'$ 的阶为 $3$。
    **第一步**：由 $\wp$ 偶与 $\wp'$ 奇、$\wp'$ 的周期性，$\wp'(1/2)=-\wp'(-1/2)=-\wp'(-1/2+1)=-\wp'(1/2)$，故 $\wp'(1/2)=0$；同理 $\wp'(\tau/2)=\wp'((1+\tau)/2)=0$。$\wp'$ 在 $P_0$ 内极点总阶为 $3$，故这三个简单零点就是全部。若 $e_1=e_2$，则 $\wp-e_1$ 在 $1/2$ 与 $\tau/2$ 各有二重零点，总数超过阶 $2$，矛盾；其余同理。
    **第二步**：记 $F(z)=(\wp(z)-e_1)(\wp(z)-e_2)(\wp(z)-e_3)$。$\wp'^2$ 与 $F$ 都在半周期处有二重零点，在格点处有六阶极点，故 $\wp'^2/F$ 全纯且双周期，由定理 1.1 为常数。比较 $z=0$ 附近的首项系数即得该常数为 $4$。
    **结论**：定理成立。$\square$

!!! abstract "定理 2.3（椭圆函数的代数结构）"
    每个以 $1,\tau$ 为周期的椭圆函数都可写成 $\wp(z)$ 与 $\wp'(z)$ 的有理函数。

??? note "证明"
    **要证**：每个椭圆函数 $f$ 属于 $\mathbb C(\wp,\wp')$。
    **已知**：$\wp$ 偶、$\wp'$ 奇；$\wp(z)-\wp(a)$ 在半周期处有二重零点，否则在 $a$ 与 $-a$ 各有一个单零点。
    **第一步**：先设 $F$ 为偶椭圆函数。把 $F$ 的零点与极点按 $a,-a$ 成对分组（半周期点单独成对并具有偶数重数）。对每组构造因子 $\wp(z)-\wp(a)$，得到与 $F$ 有相同零点、极点的有理函数 $G(\wp(z))$；商 $F/G$ 全纯且双周期，故为常数，于是 $F$ 是 $\wp$ 的有理函数。
    **第二步**：对一般 $f$，写 $f=f_{\rm even}+f_{\rm odd}$，其中 $f_{\rm even}=\frac{f(z)+f(-z)}2$、$f_{\rm odd}=\frac{f(z)-f(-z)}2$。$f_{\rm even}$ 是偶椭圆函数，$f_{\rm odd}/\wp'$ 也是偶椭圆函数；由第一步二者都是 $\wp$ 的有理函数，故 $f$ 是 $\wp,\wp'$ 的有理函数。
    **结论**：定理成立。$\square$

## 3. Eisenstein 级数与除数和

$\wp$ 的 Laurent 系数与一个自然出现的级数——Eisenstein 级数——直接相关；后者的模变换律与 Fourier 展开也把椭圆函数与数论中的除数和联系起来。

!!! abstract "定义 3.1（Eisenstein 级数）"
    对 $k\ge3$ 与 $\tau\in\mathbb H=\{\operatorname{Im}\tau>0\}$，定义

    $$E_k(\tau)=\sum_{(n,m)\ne(0,0)}\frac{1}{(n+m\tau)^k}.$$

!!! abstract "定理 3.1（收敛性与模变换律）"
    $E_k$ 在 $\mathbb H$ 上全纯；$k$ 为奇数时 $E_k\equiv0$；且

    $$E_k(\tau+1)=E_k(\tau),\qquad E_k(-1/\tau)=\tau^kE_k(\tau).$$

??? note "证明"
    **要证**：三条性质。
    **已知**：$\sum_{(n,m)\ne0}|n+m\tau|^{-r}$ 在 $r>2$ 时于 $\operatorname{Im}\tau\ge\delta>0$ 上一致收敛。
    **第一步**：$k\ge3>2$ 时级数在 $\operatorname{Im}\tau\ge\delta$ 上绝对一致收敛，故 $E_k$ 在 $\mathbb H$ 上全纯。
    **第二步**：$(n,m)\mapsto(-n,-m)$ 把项变为 $(-1)^{-k}=(-1)^k$ 倍，故奇数 $k$ 时 $E_k=-E_k$，从而 $E_k=0$。
    **第三步**：$\tau\mapsto\tau+1$ 时 $n+m(\tau+1)=(n+m)+m\tau$，重排指标得第一式；$\tau\mapsto-1/\tau$ 时 $n+m(-1/\tau)=\tau^{-1}(n\tau-m)$，重排指标得第二式。
    **结论**：定理成立。$\square$

!!! abstract "定理 3.2（$\wp$ 的 Laurent 展开与 $g_2,g_3$）"
    在 $z=0$ 附近，

    $$\wp(z)=\frac{1}{z^2}+\sum_{k=1}^{\infty}(2k+1)E_{2k+2}z^{2k}.$$

    若 $g_2=60E_4$、$g_3=140E_6$，则

    $$\wp'(z)^2=4\wp(z)^3-g_2\wp(z)-g_3.$$

??? note "证明"
    **要证**：Laurent 展开与方程。
    **已知**：定义 2.1；定理 3.1；定理 1.1。
    **第一步**：由 $\wp$ 偶，把 $\wp(z)$ 中的 $\omega$ 换成 $-\omega$，并对 $(z-\omega)^{-2}$ 用 $(1-w)^{-2}=\sum_{l\ge0}(l+1)w^l$ 展开，得 $\wp(z)=z^{-2}+\sum_{l\ge1}(l+1)E_{l+2}z^l$；奇数 $E$ 为零故只剩偶数 $l=2k$。
    **第二步**：由上述展开计算 $\wp'^2$、$\wp^3$ 的 Laurent 展开，可见 $D(z)=\wp'(z)^2-4\wp(z)^3+60E_4\wp(z)+140E_6$ 在 $0$ 附近无负幂项且 $D(0)=0$。由双周期性，$D$ 在全平面解析（格点处由周期性），由定理 1.1 为常数；因 $D(0)=0$，$D\equiv0$。
    **结论**：展开与方程成立。$\square$

!!! abstract "定理 3.3（Eisenstein 级数的 Fourier 展开）"
    设 $k\ge4$ 为偶数，$\sigma_\ell(r)=\sum_{d\mid r}d^\ell$。则

    $$E_k(\tau)=2\zeta(k)+\frac{2(-1)^{k/2}(2\pi)^k}{(k-1)!}\sum_{r=1}^{\infty}\sigma_{k-1}(r)e^{2\pi i\tau r}.$$

??? note "证明"
    **要证**：上述 Fourier 展开。
    **已知**：对 $k\ge2$ 与 $\operatorname{Im}\tau>0$，Poisson 求和给出 $\sum_{n\in\mathbb Z}(n+\tau)^{-k}=\frac{(-2\pi i)^k}{(k-1)!}\sum_{r=1}^{\infty}r^{k-1}e^{2\pi i\tau r}$。
    **第一步**：$k$ 为偶数时由 $(n,m)\mapsto(-n,-m)$ 知 $E_k=2\sum_{n\ne0}n^{-k}+2\sum_{m\ge1}\sum_{n\in\mathbb Z}(n+m\tau)^{-k}=2\zeta(k)+2\sum_{m\ge1}\sum_{n\in\mathbb Z}(n+m\tau)^{-k}$。
    **第二步**：对每个 $m\ge1$ 用已知恒等式（把 $\tau$ 换成 $m\tau$），得

    $$E_k=2\zeta(k)+\frac{2(-2\pi i)^k}{(k-1)!}\sum_{m\ge1}\sum_{r\ge1}r^{k-1}e^{2\pi i\tau mr}.$$

    把 $r$ 重名为 $r$、乘积 $mr$ 记为 $N$，内层和成为 $\sum_{N\ge1}\sigma_{k-1}(N)e^{2\pi i\tau N}$。
    **第三步**：$k$ 为偶数时 $(-2\pi i)^k=(-1)^{k/2}(2\pi)^k$，代入即得定理中的公式。
    **结论**：展开式成立。$\square$

## 4. Jacobi Theta 函数与乘积公式

Theta 函数在 $z$ 方向是拟双周期的，在 $\tau$ 方向则与模群作用相容。它的无穷乘积形式是研究零点与模变换的关键。

!!! abstract "定义 4.1（Theta 函数与三重乘积）"
    对 $z\in\mathbb C$、$\tau\in\mathbb H$，令 $q=e^{\pi i\tau}$，定义

    $$\Theta(z|\tau)=\sum_{n=-\infty}^{\infty}e^{\pi i n^2\tau}e^{2\pi inz},\qquad \Pi(z|\tau)=\prod_{n=1}^{\infty}(1-q^{2n})(1+q^{2n-1}e^{2\pi iz})(1+q^{2n-1}e^{-2\pi iz}).$$

    又令 $\theta(\tau)=\Theta(0|\tau)=\sum_{n\in\mathbb Z}e^{\pi in^2\tau}$。

!!! abstract "定理 4.1（Theta 乘积公式）"
    对一切 $z\in\mathbb C$ 与 $\tau\in\mathbb H$，有 $\Theta(z|\tau)=\Pi(z|\tau)$。

??? note "证明"
    **要证**：$\Theta=\Pi$。
    **已知**：$|q|<1$ 时两个函数在 $z$ 上整、在 $\tau$ 上全纯，且都满足：以 $1$ 为周期、$\Theta(z+\tau|\tau)=e^{-\pi i\tau}e^{-2\pi iz}\Theta(z|\tau)$，零点为 $z=1/2+\tau/2+n+m\tau$（$\Pi$ 的零点均为单零点）。
    **第一步**：商 $F(z)=\Theta(z|\tau)/\Pi(z|\tau)$ 在 $z$ 上整且以 $1,\tau$ 为周期；由定理 1.1，$F(z)=c(\tau)$ 与 $z$ 无关。
    **第二步**：在 $\Theta=c\Pi$ 中分别令 $z=1/2$ 与 $z=1/4$，比较所得表达式可得 $c(\tau)=c(4\tau)$；迭代得 $c(\tau)=c(4^m\tau)$。令 $m\to\infty$，此时 $q^{4^m}=e^{\pi i4^m\tau}\to0$，由两个级数/乘积的极限都趋于 $1$，得 $c(\tau)=1$。
    **结论**：乘积公式成立。$\square$

!!! abstract "推论 4.1（$\theta$ 无零点与乘积）"
    $\theta(\tau)=\prod_{n=1}^{\infty}(1-q^{2n})(1+q^{2n-1})^2$；特别地，$\theta(\tau)\ne0$ 对所有 $\tau\in\mathbb H$ 成立。

令 $z=0$ 代入定理 4.1 即得乘积公式；每个因子均非零（$|q|<1$），故 $\theta$ 在 $\mathbb H$ 上无零点。

## 5. Theta 变换律与平方和定理

Theta 函数在 $\tau\mapsto-1/\tau$ 下的变换律是整页的枢纽：它等价于 Fourier 分析中的 theta 恒等式，并且与同余条件 $1\bmod 4$ 的除数和一起给出平方和公式。

!!! abstract "定理 5.1（Theta 的模变换律）"
    若 $\tau\in\mathbb H$，则对一切 $z\in\mathbb C$，

    $$\Theta\!\left(z\,\middle|\,-\frac1\tau\right)=\sqrt{\frac{\tau}{i}}\,e^{\pi i\tau z^2}\Theta(z\tau\mid\tau),$$

    其中平方根取在 $\tau=it$（$t>0$）时为正的支。特别地，$\theta(-1/\tau)=\sqrt{\tau/i}\,\theta(\tau)$。

??? note "证明"
    **要证**：上述变换律。
    **已知**：Fourier 变换页推论 2.1：对 $t>0,a\in\mathbb R$，$\sum_{n\in\mathbb Z}e^{-\pi t(n+a)^2}=t^{-1/2}\sum_{n\in\mathbb Z}e^{-\pi n^2/t}e^{2\pi ina}$；全纯开拓的唯一性。
    **第一步**：先设 $z=x\in\mathbb R$、$\tau=it$（$t>0$）。左端为 $\Theta(x|i/t)=\sum e^{-\pi n^2/t}e^{2\pi inx}$。在上述恒等式中取 $a=x$，并把左端按 $e^{-\pi t(n+x)^2}=e^{-\pi tx^2}e^{-\pi tn^2}e^{-2\pi ntx}$ 展开，得 $\sum e^{-\pi n^2/t}e^{2\pi inx}=\sqrt t\,e^{-\pi tx^2}\sum e^{-\pi tn^2}e^{-2\pi ntx}$，即 $\Theta(x|-1/\tau)=\sqrt{\tau/i}\,e^{\pi i\tau x^2}\Theta(x\tau|\tau)$。
    **第二步**：固定 $\tau$ 时两边关于 $z$ 整，固定 $z$ 时两边关于 $\tau$ 在 $\mathbb H$ 上全纯；它们在实轴（$z$ 方向）与虚轴（$\tau$ 方向）上一致，由全纯开拓的唯一性，等式对整个 $\mathbb C\times\mathbb H$ 成立。
    **结论**：变换律成立；令 $z=0$ 得 $\theta$ 的变换律。$\square$

!!! abstract "引理 5.2（模不变量引理）"
    设 $f$ 在 $\mathbb H$ 上全纯，满足 $f(\tau+2)=f(\tau)$、$f(-1/\tau)=f(\tau)$，且 $f$ 有界。则 $f$ 为常数。

??? note "证明"
    **要证**：$f$ 为常数。
    **已知**：$f$ 在 $\mathbb H$ 上全纯且 $f(\tau+2)=f(\tau)$、$f(-1/\tau)=f(\tau)$；$f$ 有界。
    **第一步**：令 $g(z)=f(\tau)$，其中 $z=e^{\pi i\tau}$。因 $f$ 周期为 $2$，$g$ 在去心单位圆盘全纯；由 $f$ 有界，$0$ 是可去奇点，故 $\lim_{\operatorname{Im}\tau\to\infty}f(\tau)$ 存在，且不超过 $\sup_{\mathcal F}|f|$，其中 $\mathcal F=\{\tau\in\mathbb H:|\operatorname{Re}\tau|\le1,|\tau|\ge1\}$。
    **第二步**：对尖点 $1$ 同样考虑 $F(\tau)=f(1-1/\tau)$；由 $f$ 在 $\tau\mapsto\tau+2$ 与 $\tau\mapsto-1/\tau$ 下不变，$F$ 以 $1$ 为周期且有界，故 $F$ 在 $0$ 处可去，$\lim_{\operatorname{Im}\tau\to\infty}F(\tau)$ 存在并不超过 $\sup_{\mathcal F}|f|$。
    **第三步**：由 $S$ 与 $T_2$ 的变换，任意 $\tau\in\mathbb H$ 可映到 $\mathcal F$；若 $f$ 非常数，$|f|$ 的最大值只能在 $\mathcal F$ 内部取得（边界由 $S$ 或 $T_2$ 识别，尖点为有限极限且不是最大），这与最大模原理矛盾。
    **结论**：$f$ 为常数。$\square$

!!! abstract "定理 5.3（二平方定理）"
    记 $r_2(n)$ 为把 $n$ 写成两个整数平方和的表示数，$d_1(n)$ 与 $d_3(n)$ 分别为 $n$ 的等于 $1\bmod4$ 与 $3\bmod4$ 的正因数个数。则 $r_2(n)=4(d_1(n)-d_3(n))$。

??? note "证明"
    **要证**：$r_2(n)=4(d_1(n)-d_3(n))$。
    **已知**：$\theta(\tau)^2=\sum_{n\ge0}r_2(n)q^n$（$q=e^{\pi i\tau}$）；引理 5.2；定理 5.1 与推论 4.1。
    **第一步**：令 $C(\tau)=2\sum_{n\in\mathbb Z}(q^n+q^{-n})^{-1}$。由 $\theta(\tau)$ 的定义，$\theta(\tau)^2=\sum r_2(n)q^n$；展开 $C$ 得

    $$C(\tau)=1+4\sum_{n=1}^{\infty}\frac{q^n}{1+q^{2n}}=1+4\sum_{k=1}^{\infty}(d_1(k)-d_3(k))q^k.$$

    **第二步**：由定理 5.1，$\theta(\tau)^2$ 与 $C(\tau)$ 都满足 $F(\tau+2)=F(\tau)$ 与 $F(\tau)=(i/\tau)F(-1/\tau)$，且当 $\operatorname{Im}\tau\to\infty$ 时都趋于 $1$；在尖点 $\tau=\pm1$ 附近，由变换律可验比值有界并趋于相同值。故 $f=C/\theta^2$ 在 $\mathbb H$ 上全纯（推论 4.1 保证分母不为零）、有界且满足引理 5.2 的变换不变性。
    **第三步**：由引理 5.2，$f$ 为常数；令 $\operatorname{Im}\tau\to\infty$ 得 $f\to1$，故 $f\equiv1$，于是 $\theta^2=C$。比较 $q^k$ 的系数得 $r_2(k)=4(d_1(k)-d_3(k))$。
    **结论**：二平方定理成立。$\square$

!!! abstract "定理 5.4（四平方定理）"
    每个正整数都可写成四个整数平方之和；记 $r_4(n)$ 为表示数，$\sigma_1^*(n)$ 为 $n$ 的不被 $4$ 整除的正因数之和，则 $r_4(n)=8\sigma_1^*(n)$。

??? note "证明"
    **要证**：$r_4(n)=8\sigma_1^*(n)$。
    **已知**：$\theta(\tau)^4=\sum r_4(n)q^n$；引理 5.2；禁用的二阶 Eisenstein 级数 $F(\tau)=\sum_m\sum_n(m\tau+n)^{-2}$（约定先对 $n$ 求和）与 $E_2^*(\tau)=F(\tau/2)-4F(2\tau)$。
    **第一步**：把 $F$ 的 Fourier 展开代入 $E_2^*$，可得

    $$E_2^*(\tau)=-\pi^2-8\pi^2\sum_{k=1}^{\infty}\sigma_1^*(k)e^{\pi i k\tau},$$

    故 $\theta^4=-E_2^*/\pi^2$ 等价于 $r_4(k)=8\sigma_1^*(k)$。
    **第二步**：验证 $E_2^*$ 满足 $E_2^*(\tau+2)=E_2^*(\tau)$、$E_2^*(\tau)=-\tau^{-2}E_2^*(-1/\tau)$，且 $E_2^*(\tau)\to-\pi^2$（$\operatorname{Im}\tau\to\infty$）；$-\pi^2\theta^4$ 具有相同的变换律与尖点行为。于是 $E_2^*/\theta^4$ 在 $\mathbb H$ 上全纯、有界并满足引理 5.2，故为常数；比较 $\operatorname{Im}\tau\to\infty$ 的极限得该常数为 $-\pi^2$。
    **结论**：$\theta^4=-E_2^*/\pi^2$，比较系数即得四平方公式。$\square$

## 例题

!!! example "例 6.1"
    由乘积公式写出 $\theta(\tau)$ 的无穷乘积，并说明 $\theta$ 在 $\mathbb H$ 上无零点。

??? note "解答"
    在 $\Theta(z|\tau)=\Pi(z|\tau)$ 中令 $z=0$，得

    $$\theta(\tau)=\prod_{n=1}^{\infty}(1-q^{2n})(1+q^{2n-1})^2,\qquad q=e^{\pi i\tau}.$$

    因 $|q|<1$，每个因子 $1-q^{2n}$ 与 $1+q^{2n-1}$ 都不为零，且乘积收敛，所以 $\theta(\tau)\ne0$。

!!! example "例 6.2"
    用二平方定理计算 $r_2(25)$ 与 $r_2(10)$。

??? note "解答"
    $25$ 的正因数为 $1,5,25$，都等于 $1\bmod4$，故 $d_1(25)=3$、$d_3(25)=0$，$r_2(25)=4\cdot3=12$（对应 $(\pm5,0),(0,\pm5),(\pm3,\pm4),(\pm4,\pm3)$ 共 $4+8=12$ 对）。
    $10$ 的正因数为 $1,2,5,10$，其中 $1,5\equiv1\bmod4$、$2,10\equiv2\bmod4$，故 $d_1=2$、$d_3=0$，$r_2(10)=8$。

## 习题

1. 设 $f$ 为椭圆函数，零点为 $a_1,\dots,a_m$、极点为 $b_1,\dots,b_m$（均在 $P_0$ 内计重数）。证明 $a_1+\cdots+a_m-b_1-\cdots-b_m\in\Lambda$。
2. 用二平方与四平方公式计算 $r_2(13)$ 与 $r_4(3)$。
3. 用 $\Theta$ 的模变换律证明 $\theta(-1/\tau)=\sqrt{\tau/i}\,\theta(\tau)$，并说明它等价于 $\vartheta(t)=t^{-1/2}\vartheta(1/t)$（$\vartheta(t)=\sum e^{-\pi n^2t}$）。

??? note "习题答案"
    **1.** 考虑 $\int_{\partial P_0} z f'(z)/f(z)\,dz$。由残数公式（$f'/f$ 在零点、极点处的残数为零点、极点的阶）该积分等于 $2\pi i(\sum a_i-\sum b_i)$。另一方面，利用 $f'/f$ 的周期性合并相对边：横向一对边给出 $-\tau\int_0^1 f'/f\,dx$，纵向一对边给出 $\int_0^\tau f'/f\,dz$，两者都是 $2\pi i$ 的整数倍乘 $1$ 或 $\tau$。故差落在 $\Lambda$ 中。
    **2.** $13$ 的正因数 $1,13$ 均 $1\bmod4$，故 $d_1=2,d_3=0,r_2(13)=8$。$3$ 的正因数 $1,3$ 分别 $1,3\bmod4$，故 $d_1=d_3=1,r_2=0$；$3$ 的不被 $4$ 整除的因数为 $1,3$，$\sigma_1^*(3)=4$，$r_4(3)=32$。
    **3.** 在定理 5.1 中令 $z=0$ 得 $\theta(-1/\tau)=\sqrt{\tau/i}\,\theta(\tau)$。取 $\tau=it$（$t>0$），则 $-1/\tau=i/t$，且 $\theta(it)=\vartheta(t)$、$\theta(i/t)=\vartheta(1/t)$；代入得 $\vartheta(1/t)=\sqrt t\,\vartheta(t)$，即 $\vartheta(t)=t^{-1/2}\vartheta(1/t)$。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Laurent 展开与残数定理](laurent-residue.md)、[整函数的增长、Jensen 公式与 Hadamard 分解](entire-growth.md)
- 回顾：[Gamma 函数与 Riemann Zeta 函数](gamma-zeta.md)、[Zeta 函数的零点与素数定理](prime-number-theorem.md)、[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)
- 对照：[共形映射与 Riemann 映射定理](conformal.md)、[调和函数与多复变](harmonic.md)
- 目录：[复变函数目录](index.md)
