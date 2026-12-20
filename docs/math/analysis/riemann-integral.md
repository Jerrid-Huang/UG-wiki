# Riemann 积分与重积分

一元积分的定义域是区间，分割后每小段的长度一目了然；一旦定义域换成平面或空间里的区域，「每一小块有多大」本身就成了需要证明的问题。重积分的严格理论因此必须先在集合上建立面积（Jordan 测度），再对函数建立 Darboux 和与可积判据，最后才谈得上把重积分算出来。

本页按「面积 → 积分 → 可积函数类 → 积分性质 → 累次积分 → 换元」的顺序展开：用内、外面积定义 Jordan 可测并给出边界判据；用 Darboux 和定义 Riemann 积分，证明振幅判别与 Lebesgue 判据；重温 Newton–Leibniz 公式；最后证明 Fubini 定理与换元公式，把面积与体积的计算落到累次积分与 Jacobi 行列式上。

!!! tip "前置与后续"
    前置：[实数理论](real-numbers.md) 中的确界原理与紧致性，[连续性与收敛性](continuity-convergence.md) 中的一致连续，[度量空间上的连续函数](metric-spaces.md) 中紧集上连续函数的整体性质，以及[多元函数微分学](../calculus/multivariable-differential.md) 中的偏导数、全微分与 Jacobi 矩阵。后续：本页的公式在[重积分与场论公式](../calculus/multiple-integrals.md) 中用于 Green、Gauss、Stokes 三公式；振幅判别则是[测度与积分](../real-analysis/measure-integral.md) 中 Lebesgue 积分理论的出发点。

## 1. 从区间长度到 Jordan 测度

面积不是公理，而是一个极限：用完全落在集合内部的矩形给出下界，用与集合相交的矩形给出上界，两个界相等才叫面积。这样定义的测度只满足有限可加性，这既是它的局限，也恰好是它能与 Riemann 积分严丝合缝对接的原因。

!!! abstract "定义 1.1（分割、内面积和与外面积和）"
    设 $R=[a,b]\times[c,d]$，分点 $a=x_0<x_1<\cdots<x_m=b$ 与 $c=y_0<y_1<\cdots<y_n=d$ 给出 $R$ 的一个**分割** $T$，其矩形为 $I_{kj}=[x_{k-1},x_k]\times[y_{j-1},y_j]$，并记 $\|T\|=\max_{k,j}\operatorname{diam}I_{kj}$。若 $T'$ 的每个矩形都是 $T$ 中某些矩形的并，称 $T'$ 是 $T$ 的**加细**。对 $D\subset R$ 令

    $$\underline\sigma_T(D)=\sum_{I_{kj}\subset D}|I_{kj}|,\qquad \overline\sigma_T(D)=\sum_{I_{kj}\cap D\neq\varnothing}|I_{kj}|,$$

    两个和都只取 $T$ 的矩形：前者是落在 $D$ 内者的面积和，后者是与 $D$ 有交者的面积和。

!!! abstract "定义 1.2（Jordan 可测与测度）"
    称 $\underline c(D)=\sup_T\underline\sigma_T(D)$ 为 $D$ 的**内面积**，$\overline c(D)=\inf_T\overline\sigma_T(D)$ 为**外面积**。若二者相等，称 $D$ 是 **Jordan 可测集**（可求面积集），公共值 $|D|$ 称为 $D$ 的**面积**或 Jordan 测度；$|D|=0$ 的集合称为**零面积集**。

加细只会抬高内面积和、压低外面积和：$T'$ 加细 $T$ 时 $\underline\sigma_T\le\underline\sigma_{T'}\le\overline\sigma_{T'}\le\overline\sigma_T$。把两个分割的分点合起来得到公共加细，即知 $\underline c(D)\le\overline c(D)$ 恒成立；于是 $D$ 可测当且仅当存在分割列 $\{T^{(m)}\}$ 使 $\overline\sigma_{T^{(m)}}(D)-\underline\sigma_{T^{(m)}}(D)\to0$。

!!! abstract "定理 1.1（可测的边界判据）"
    有界集 $D$ 是 Jordan 可测集，当且仅当它的边界 $\partial D$ 是零面积集。

??? note "证明"
    **要证**：$\underline c(D)=\overline c(D)$，当且仅当 $\overline c(\partial D)=0$。

    **已知**：定义 1.1、定义 1.2 与上面的加细单调性；矩形是连通的，故与 $D$ 和 $D^{c}$ 都相交的矩形必与 $\partial D$ 相交。

    **第一步（差和就是边界上的和）**：含于 $D$ 的矩形对内、外两个和的贡献相同，与 $D$ 不交的矩形对两者都不贡献，所以 $\Delta_T(D)=\overline\sigma_T(D)-\underline\sigma_T(D)$ 恰是与 $D$ 及 $D^{c}$ 都相交的矩形面积之和，从而 $\Delta_T(D)\le\overline\sigma_T(\partial D)$。

    **第二步（边界零面积推出可测）**：设 $\overline c(\partial D)=0$，取 $T$ 使 $\overline\sigma_T(\partial D)<\varepsilon$，再把 $T$ 加密成足够细的 $T'$，使每个与 $\partial D$ 相交的 $T'$ 矩形都落在某个与 $\partial D$ 相交的 $T$ 矩形之内（只需 $\|T'\|$ 小于这些矩形与割线的正距离）。于是 $\Delta_{T'}(D)\le\overline\sigma_{T'}(\partial D)<\varepsilon$，即 $\overline c(D)=\underline c(D)$。

    **第三步（可测推出边界零面积）**：设 $\Delta_T(D)<\varepsilon$。与 $\partial D$ 相交的 $T$ 矩形分三类：含于 $D$、含于 $D^{c}$、与二者都相交；第三类正是第一步那批，面积和 $<\varepsilon$。前两类矩形与 $\partial D$ 的交点只能落在矩形自身的边界上（否则该点是 $D$ 的内点或外点），沿各边向内收缩一小段即可使它们与 $\partial D$ 分离；用这些缩小后的矩形拼成新分割 $T''$，则与 $\partial D$ 相交的 $T''$ 矩形全在第三类矩形内，故 $\overline\sigma_{T''}(\partial D)<2\varepsilon$。

    **结论**：$D$ 可测与 $\overline c(\partial D)=0$ 等价。$\square$

!!! abstract "性质 1.1（测度的基本性质）"
    设 $D_1,D_2$ 有界。(1) 若 $D_1\subset D_2$ 且 $D_2$ 可测，则 $|D_1|\le|D_2|$；(2) 若 $D_1,D_2$ 可测，则 $D_1\cup D_2$ 可测，且 $|D_1\cup D_2|\le|D_1|+|D_2|$，当二者内部不交时取等号；(3) 有限个零面积集之并仍是零面积集。

Jordan 测度只有有限可加性，这条局限要记住：单位正方形内全体有理点构成的集合没有内点，内面积是 $0$；而有理点在正方形中稠密，每个矩形都与它相交，外面积是 $1$。这个集合可数却不可测，可见「可数点集零测」只对 Lebesgue 测度成立。

## 2. Riemann 积分：Darboux 和与可积判据

面积就位后，「分割—求和—取极限」可以整体搬到函数上。关键技巧是用每一小块上的上确界与下确界代替函数值：任何 Riemann 和都被上、下和夹在中间，于是极限是否存在只取决于这两个和能否靠拢。

!!! abstract "定义 2.1（Darboux 和、上积分与下积分）"
    设 $f$ 在 $\mathbb{R}^2$ 上有界且在大矩形之外为零，$T$ 为分割，$M_{kj}=\sup_{I_{kj}}f$、$m_{kj}=\inf_{I_{kj}}f$。称

    $$S_T(f)=\sum M_{kj}|I_{kj}|,\qquad s_T(f)=\sum m_{kj}|I_{kj}|$$

    为 $f$ 关于 $T$ 的**达布上和**与**达布下和**；再令 $\overline S(f)=\inf_T S_T(f)$、$\underline S(f)=\sup_T s_T(f)$，分别称为**上积分**与**下积分**。若 $\overline S(f)=\underline S(f)$，称 $f$ **Riemann 可积**，公共值记作 $\iint f\,\mathrm{d}x\mathrm{d}y$。

!!! abstract "定理 2.1（Darboux 判据）"
    设有界 $f$ 的支集紧致。则 $f$ 可积当且仅当对任意 $\varepsilon>0$ 存在分割 $T$ 使 $S_T(f)-s_T(f)<\varepsilon$；此时当 $\|T\|\to0$ 时，上和、下和与任意 Riemann 和都收敛于 $\iint f$。

??? note "证明"
    **要证**：$\overline S(f)=\underline S(f)$ 等价于上述 $\varepsilon$ 条件，且三种和的极限相同。

    **已知**：定义 2.1；加细使上和不增、下和不减；$|f|\le M$。

    **第一步（判据）**：由定义有 $\underline S\le\overline S\le S_T$ 与 $s_T\le\underline S$。若 $\varepsilon$ 条件成立，则 $\overline S-\underline S\le S_T-s_T<\varepsilon$，由 $\varepsilon$ 任意得可积。反之设 $\overline S=\underline S=A$，取 $T_1,T_2$ 使 $S_{T_1}<A+\varepsilon$、$s_{T_2}>A-\varepsilon$，其公共加细 $T$ 满足 $S_T-s_T<2\varepsilon$。

    **第二步（细分与固定割线）**：取定 $T_0$。当 $\|T\|$ 很小时，$T$ 中只有与 $T_0$ 的割线相交的矩形可能跨越两个 $T_0$ 矩形，这些矩形含于割线的 $2\|T\|$-邻域内，面积和趋于 $0$；由加细单调性 $0\le S_T-S_{T\wedge T_0}\le2M\cdot(\text{该面积和})\to0$，故 $\lim_{\|T\|\to0}S_T=\inf_TS_T=\overline S$，同理 $\lim_{\|T\|\to0}s_T=\underline S$。

    **第三步（Riemann 和）**：对任意带点集 $\{\xi_{kj}\}$ 成立 $s_T\le\sum f(\xi_{kj})|I_{kj}|\le S_T$，夹逼即得任意 Riemann 和收敛到同一值。

    **结论**：判据成立，积分是达布和与 Riemann 和的共同极限。$\square$

## 3. 可积函数类：振幅与连续性

判据里的 $S_T-s_T=\sum(M_I-m_I)|I|$ 说明：决定可积性的不是函数值本身，而是$\sup$ 与 $\inf$ 之差（振幅）在哪些点上大、这些点占多大面积。把这句话精确化，就得到一个既好验证又接近 Lebesgue 积分的判别法。

!!! abstract "定义 3.1（振幅与振幅集）"
    设 $f$ 定义在 $D$ 上，$P\in D$、$r>0$，令 $\omega_f(P,r)=\sup\{|f(Q)-f(Q')|:Q,Q'\in D\cap B_r(P)\}$，称 $\omega_f(P)=\lim_{r\to0^+}\omega_f(P,r)$ 为 $f$ 在 $P$ 的**振幅**；对 $\delta>0$ 记 $D_\delta=\{P\in D:\omega_f(P)\ge\delta\}$。$f$ 在 $P$ 连续当且仅当 $\omega_f(P)=0$。

!!! abstract "定理 3.1（振幅判别）"
    设 $D$ 是紧致 Jordan 可测集，$f$ 在 $D$ 上有界。则 $f$ 在 $D$ 上可积，当且仅当对任意 $\delta>0$，$D_\delta$ 是零面积集。

??? note "证明"
    **要证**：可积等价于每个 $D_\delta$ 都满足 $|D_\delta|=0$。

    **已知**：定义 3.1、定义 2.1 与定理 2.1 的判据；$|f|\le M$；$D$ 紧致且可测。

    **第一步（可积推出振幅集零面积）**：若 $P\in D_\delta$ 落在某个含于 $D$ 的矩形 $I$ 内，则 $I$ 中存在两点函数值相差超过 $\delta/2$，故 $M_I-m_I\ge\delta/2$。取 $T$ 使 $S_T-s_T<\frac{\delta}{2}\varepsilon$，则

    $$\sum_{I\cap D_\delta\neq\varnothing}|I|\le\frac{2}{\delta}\sum_{I\cap D_\delta\neq\varnothing}(M_I-m_I)|I|\le\frac{2}{\delta}(S_T-s_T)<\varepsilon.$$

    **第二步（振幅集零面积推出局部小振幅）**：设 $D_\delta$ 零面积。取分割使 $\overline\sigma_T(D_\delta)<\varepsilon$，把其中与 $D_\delta$ 相交的矩形各边略微放大，得到一个覆盖 $D_\delta$、总面积小于 $2\varepsilon$ 的开集 $U$；在紧集 $D\setminus U$ 上处处有 $\omega_f<\delta$。

    **第三步（紧致性把逐点估计升级为一致估计）**：由 $D\setminus U$ 紧致，存在 $\rho>0$，使其中距离小于 $\rho$ 的两点函数值相差小于 $\delta$（否则取两列距离趋于 $0$ 的点，由紧性导出某点振幅 $\ge\delta$）。取分割 $T'$，令与 $D_\delta$ 相交的矩形全含于 $U$ 且 $\|T'\|<\rho$，则 $S_{T'}-s_{T'}\le\delta|D|+4M\varepsilon$，由 $\delta,\varepsilon$ 任意可得可积。

    **结论**：可积性与所有 $D_\delta$ 零面积等价。$\square$

!!! abstract "推论 3.2（连续函数与 Lebesgue 判据）"
    若 $f$ 在紧致可测集 $D$ 上连续，则 $\omega_f\equiv0$，故 $f$ 可积；一般地，$D$ 上的有界函数可积当且仅当其不连续点集 $D(f)=\bigcup_{n\ge1}D_{1/n}$ 是 Lebesgue 零测集，即对任意 $\varepsilon>0$ 可被一列矩形覆盖而面积和小于 $\varepsilon$。

可积函数族因此包含连续函数、只有零面积间断集的函数（例如只在一条线段上间断），以及一维的单调函数（其间断点至多可数）。注意 Jordan 零面积弱于 Lebesgue 零测：「可数集为零面积集」并不成立，所以稠密可数集上的函数仍可能不可积，这正是例题 1.3 的情形。

## 4. 积分的基本性质与 Newton–Leibniz 公式

可积性一旦用 Darboux 判据刻画，运算封闭性就不再需要重做分割，只需估计 $S_T-s_T$。一元时这些性质最著名的产物是 Newton–Leibniz 公式，它把积分从求和的极限变成原函数的差。

!!! abstract "性质 4.1（积分的基本运算）"
    设 $f,g$ 在可测集 $D$ 上可积。(1) $\alpha f+\beta g$ 可积且积分是线性的；(2) $fg$ 可积，$|f|$ 可积且 $\bigl|\int_Df\bigr|\le\int_D|f|$；(3) $f\le g$ 时 $\int_Df\le\int_Dg$；(4) $D=D_1\cup D_2$ 且二者内部不交时 $\int_Df=\int_{D_1}f+\int_{D_2}f$；(5) 若 $D$ 是零面积集则 $\int_Df=0$。

其中 (2) 的乘法封闭性依赖逐块估计 $M_{fg}-m_{fg}\le\|f\|_\infty(M_g-m_g)+\|g\|_\infty(M_f-m_f)$：(3) 与 (4) 直接对 Darboux 和比较；(5) 来自 $S_T(|f|\chi_D)\le M\overline\sigma_T(D)\to0$，即零面积集上的函数无论取值如何都不影响积分。

!!! abstract "定理 4.1（Newton–Leibniz 公式）"
    设 $f\in C[a,b]$，$F(x)=\int_a^xf(t)\,\mathrm{d}t$，则 $F$ 处处可微且 $F'=f$；从而对 $f$ 的任一原函数 $G$ 有 $\int_a^bf(x)\,\mathrm{d}x=G(b)-G(a)$。

??? note "证明"
    **要证**：$\lim_{h\to0}\frac{F(x+h)-F(x)}{h}=f(x)$，且任意两个原函数相差常数。

    **已知**：$f$ 在 $[a,b]$ 上连续（故一致连续且有界），$F$ 的定义，微分中值定理。

    **第一步（把增量写成积分）**：当 $x$ 与 $x+h$ 都在 $[a,b]$ 内时 $F(x+h)-F(x)=\int_x^{x+h}f(t)\,\mathrm{d}t$，于是

    $$\Bigl|\frac{F(x+h)-F(x)}{h}-f(x)\Bigr|\le\frac{1}{|h|}\Bigl|\int_x^{x+h}|f(t)-f(x)|\,\mathrm{d}t\Bigr|\le\sup_{|t-x|\le|h|}|f(t)-f(x)|.$$

    **第二步（上确界随 $h\to0$ 消失）**：由 $f$ 的连续性，上式右端当 $h\to0$ 时趋于 $0$，故 $F'(x)=f(x)$，在端点处取单侧导数即可。

    **第三步（任意原函数）**：若 $G'=f=F'$，则 $(G-F)'=0$，由中值定理 $G-F$ 为常数，故 $\int_a^bf=G(b)-G(a)$。

    **结论**：公式成立，积分由此化为原函数之差。$\square$

一元公式在此打住：多维区域上没有「原函数」这种对象，重积分只能化归为更低维的积分。下一节的 Fubini 定理与再下一节的换元公式，就是两条化归路线。

## 5. Fubini 定理：重积分化为累次积分

重积分唯一可操作的算法是把它降维：先用平行于坐标轴的直线把区域切成细条，每条上先积一次，再把结果按条宽积一次。这件事不是想当然的——它要求被积函数足够好，区域也足够简单。

设 $\varphi_1,\varphi_2\in C[a,b]$ 且 $\varphi_1\le\varphi_2$，称 $D=\{(x,y):a\le x\le b,\ \varphi_1(x)\le y\le\varphi_2(x)\}$ 为 **$x$-型区域**。它的边界由两段连续函数图与两条竖直线段组成，而连续函数的图是零面积集，故由定理 1.1，$D$ 可测且 $|D|=\int_a^b(\varphi_2-\varphi_1)$；把 $x$ 与 $y$ 互换即得 **$y$-型区域**。

!!! abstract "定理 5.1（Fubini 定理）"
    设 $D$ 是 $x$-型区域，$f$ 在 $D$ 上连续。则 $F(x)=\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\mathrm{d}y$ 在 $[a,b]$ 上连续，$f$ 在 $D$ 上可积，且

    $$\iint_Df(x,y)\,\mathrm{d}x\mathrm{d}y=\int_a^b\mathrm{d}x\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\mathrm{d}y.$$

??? note "证明"
    **要证**：$F$ 连续，且二重积分等于 $F$ 在 $[a,b]$ 上的积分。

    **已知**：$f$ 在紧致集 $\overline D$ 上连续，因而一致连续且有界；$\varphi_1,\varphi_2$ 连续；定理 1.1（$\partial D$ 零面积）与定理 2.1。

    **第一步（$F$ 连续）**：若 $|x-x'|<\rho$，则对使两点都落在 $D$ 中的 $y$ 有一致估计 $|f(x,y)-f(x',y)|<\varepsilon$；两个竖直截段的公共部分之外只多出长度 $|\varphi_i(x)-\varphi_i(x')|$ 的部分，故

    $$|F(x)-F(x')|\le\varepsilon(b-a)+\|f\|_\infty\bigl(|\varphi_1(x)-\varphi_1(x')|+|\varphi_2(x)-\varphi_2(x')|\bigr),$$

    右端随 $x'\to x$ 趋于 $0$，所以 $F$ 连续。

    **第二步（用分割把两个积分夹住）**：对 $[a,b]$ 的分割 $a=x_0<\cdots<x_m=b$，记 $D_k=D\cap\{x_{k-1}\le x\le x_k\}$，$m_k=\inf_{D_k}f$、$M_k=\sup_{D_k}f$，则 $m_k|D_k|\le\int_{x_{k-1}}^{x_k}F\le M_k|D_k|$。把每个 $D_k$ 包进一条矩形后，多出的面积随 $\|T\|\to0$ 消失，于是二重积分的上、下和也被 $\sum M_k|D_k|$ 与 $\sum m_k|D_k|$ 夹住到任意精度。

    **第三步（取极限）**：第二步的两对夹逼同时收敛，极限相同，故 $\iint_Df=\int_a^bF$。

    **结论**：累次积分公式成立；矩形与 $y$-型区域同理，两种积分次序可以交换。$\square$

连续性不能省。若只假定 $f$ 有界，内层积分可能根本不存在：取 $f(x,y)=1$（$x$ 为有理数）、$=0$（其余），则 $x$ 为有理时 $y\mapsto f(x,y)$ 是 Dirichlet 函数，内层积分不存在（例题 1.3）。

## 6. 重积分的换元公式

极坐标、球坐标之所以能算积分，是因为换元把区域和被积函数一起改写，而体积的放大率由 Jacobi 行列式给出。理解这一点要先看清线性情形：可逆线性变换把每个矩形变成平行多面体，放大率正是行列式的绝对值。

于是对可逆线性 $\Phi$ 与可测集 $D$ 有 $|\Phi(D)|=|\det\Phi|\cdot|D|$：矩形在 $\Phi$ 下的像是平行多面体，其体积等于行列式的绝对值，对分割求和再取上、下确界即得一般可测集的情形。对 $C^1$ 映射，把每点附近近似成它的微分，就得到一般的换元公式。

!!! abstract "定理 6.1（重积分换元公式）"
    设 $\Omega\subset\mathbb{R}^n$ 是开集，$\Phi:\Omega\to\mathbb{R}^n$ 是 $C^1$ 单射且 $\det d\Phi(u)\neq0$，$D\subset\Omega$ 是紧致可测集，$f$ 在 $\Phi(D)$ 上连续，则

    $$\int_{\Phi(D)}f(v)\,\mathrm{d}v=\int_Df(\Phi(u))\,|\det d\Phi(u)|\,\mathrm{d}u.$$

??? note "推导"
    **要证**：像区域的体积元被 $|\det d\Phi|$ 放大，且积分在换元下保持不变。

    **已知**：线性情形的放大率 $|\Phi(D)|=|\det\Phi||D|$；可微性 $\Phi(u_0+h)=\Phi(u_0)+d\Phi(u_0)h+o(|h|)$；$\Phi$ 单射、$d\Phi$ 处处可逆且连续（故 $\det d\Phi$ 不变号）。

    **第一步（局部线性化）**：以 $u_0$ 为中心、边长 $s$ 的小立方体 $Q$，其像 $\Phi(Q)$ 与平行多面体 $d\Phi(u_0)(Q)$ 的偏差是 $o(s)$，故 $|\Phi(Q)|=(1+o(1))|\det d\Phi(u_0)|\,|Q|$，且 $o(1)$ 在紧集 $D$ 上一致（$d\Phi$ 一致连续）。

    **第二步（分块求和）**：用边长 $s$ 的网格覆盖 $D$，每格 $Q_j$ 取 $u_j\in Q_j$。$\Phi$ 单射使各 $\Phi(Q_j)$ 的内部互不相交、多余部分只出现在边界（面积随 $s\to0$ 消失），$f$ 连续使以 $f(\Phi(u_j))$ 代替其上的函数值只差 $O(s)$，于是两个积分之差被 $O(s)+o(1)$ 控制。

    **第三步（取极限）**：代入第一步，并用 $d\Phi$ 的一致连续性把 $|\det d\Phi(u_j)|$ 换成格内各点的 $|\det d\Phi(u)|$，和式收敛于 $\int_Df(\Phi(u))|\det d\Phi(u)|\,\mathrm{d}u$。

    **结论**：换元公式成立；$n=1$ 时即 $\int_{\Phi(a)}^{\Phi(b)}f=\int_a^bf(\Phi(u))|\Phi'(u)|\,\mathrm{d}u$。$\square$

极坐标 $\Phi(r,\theta)=(r\cos\theta,r\sin\theta)$ 的 Jacobi 行列式是 $r$，球坐标的行列式是 $\rho^2\sin\theta$；这些因子都来自换元，而不是来自被积函数。反过来说，若换元不是单射（例如 $\theta$ 取了整个 $[0,2\pi]$ 而复盖边界），只要被覆盖的部分是零面积集，公式仍然成立。

## 例题

!!! example "例 1.1（可测性与累次积分一次算完）"
    设 $D=\{(x,y):0\le x\le1,\ 0\le y\le x^2\}$。证明 $D$ 可求面积，求 $|D|$，并计算 $\iint_Dy\,\mathrm{d}x\mathrm{d}y$。

??? note "解答"
    **解**：$D$ 是 $x$-型区域（$\varphi_1=0$，$\varphi_2=x^2$ 连续），边界由函数图与两条竖直线段组成，是零面积集，由定理 1.1 可测。再由定理 5.1，

    $$|D|=\int_0^1x^2\,\mathrm{d}x=\frac13,\qquad \iint_Dy\,\mathrm{d}x\mathrm{d}y=\int_0^1\mathrm{d}x\int_0^{x^2}y\,\mathrm{d}y=\int_0^1\frac{x^4}{2}\,\mathrm{d}x=\frac1{10}.$$

    整个过程没有回到分割的定义：可测性由边界判据给出，数值由累次积分给出。

!!! example "例 1.2（极坐标换元）"
    设 $B_R=\{(x,y):x^2+y^2\le R^2\}$，用极坐标计算 $\iint_{B_R}(x^2+y^2)\,\mathrm{d}x\mathrm{d}y$。

??? note "解答"
    **解**：取 $\Phi(r,\theta)=(r\cos\theta,r\sin\theta)$，它是 $C^1$ 的，$d\Phi=\begin{pmatrix}\cos\theta&-r\sin\theta\\ \sin\theta&r\cos\theta\end{pmatrix}$，故 $|\det d\Phi|=r$。在 $D=[0,R]\times[0,2\pi]$ 上 $\Phi$ 的像恰为 $B_R$，只有边界被重复覆盖，不影响积分。由定理 6.1，

    $$\iint_{B_R}(x^2+y^2)\,\mathrm{d}x\mathrm{d}y=\int_0^{2\pi}\!\!\int_0^Rr^2\cdot r\,\mathrm{d}r\,\mathrm{d}\theta=2\pi\cdot\frac{R^4}{4}=\frac{\pi R^4}{2}.$$

    注意多出来的那个 $r$ 来自 Jacobi 行列式，不是被积函数的平方中的 $r$。

!!! example "例 1.3（稠密可数集上的函数不可积）"
    设 $S$ 是 $[0,1]^2$ 中两个坐标都是有理数的点集，$f=\chi_S$。证明 $f$ 不可积，并说明 Fubini 定理中的连续性条件不能去掉。

??? note "解答"
    **解**：有理点在 $[0,1]^2$ 中稠密，故任一邻域内既含 $S$ 的点又含非 $S$ 的点，$f$ 在每点的振幅都是 $1$；取 $\delta=1/2$ 得 $D_\delta=[0,1]^2$，面积为 $1$，由定理 3.1，$f$ 不可积。也可直接看 Darboux 和：任何分割都满足 $s_T=0$、$S_T=1$，故上积分 $1$ 不等于下积分 $0$。

    再看累次积分：$x$ 为无理数时 $f(x,\cdot)\equiv0$，内层积分为 $0$；$x$ 为有理数时 $f(x,\cdot)$ 是 $[0,1]$ 上的 Dirichlet 函数，内层积分不存在。所以定理 5.1 假定 $f$ 连续不是多余的技术条件。

## 习题

!!! question "习题 1"
    设 $S$ 是 $[0,1]^2$ 中全体有理点。证明 $S$ 不是 Jordan 可测集，并解释这与「可数集是零测集」是否矛盾。

!!! question "习题 2"
    设 $f$ 在 $[0,1]^2$ 上有界，且不连续点全都落在对角线 $y=x$ 上。证明 $f$ 可积。

!!! question "习题 3"
    用 Fubini 定理与一维积分求三维球 $B_R=\{x^2+y^2+z^2\le R^2\}$ 的体积。

??? note "习题答案"
    **1**：$S$ 不含任何矩形，故任何分割都有 $\underline\sigma_T(S)=0$；有理点稠密，每个矩形都与 $S$ 相交，故 $\overline\sigma_T(S)=1$。于是 $\underline c(S)=0\ne1=\overline c(S)$，不可测。$S$ 确实可数，但 Jordan 测度只有有限可加性，不满足「可数可加」；换成 Lebesgue 测度它才是零测集——这正是两种测度的分界。

    **2**：对任意 $\delta>0$，$D_\delta$ 含于对角线 $\{(x,x):0\le x\le1\}$。这条线段可被宽 $\varepsilon$ 的窄条覆盖（面积 $\sqrt2\varepsilon$ 可任意小），故 $\overline c(D_\delta)=0$；由定理 3.1，$f$ 可积。

    **3**：对每个固定的 $z$，截面是圆盘 $x^2+y^2\le R^2-z^2$，面积为 $\pi(R^2-z^2)$；由 Fubini 定理沿 $z$ 切片，

    $$|B_R|=\int_{-R}^{R}\pi(R^2-z^2)\,\mathrm{d}z=2\pi\Bigl(R^3-\frac{R^3}{3}\Bigr)=\frac43\pi R^3.$$

    这一步把三重积分化为「先算截面上的二重积分、再对 $z$ 积一次」，正是定理 5.1 的用法。

## 相关页面

- [实数理论](real-numbers.md)：确界原理、紧致性与区间套，本页的内、外面积取确界与定理 1.1 都建立在这上面。
- [连续性与收敛性](continuity-convergence.md)：一致连续与闭区间上连续函数的整体性质，定理 3.1、定理 5.1 的 $\varepsilon$ 估计都从这里借来。
- [度量空间上的连续函数](metric-spaces.md)：紧集上连续必一致连续、开覆盖的有限性，是振幅判别第三步的关键。
- [重积分与场论公式](../calculus/multiple-integrals.md)：二重、三重积分与 Green、Gauss、Stokes 公式，是本页公式的计算版本。
- [测度与积分](../real-analysis/measure-integral.md)：把 Jordan 测度换成 Lebesgue 测度之后的理论，振幅判别（定理 3.1）正是 Lebesgue 判据的原型。
- [不定积分技巧](indefinite-integrals.md)、[定积分的应用](integral-applications.md)、[反常积分](improper-integrals.md)、[含参量积分与 Gamma 函数](parameter-integrals.md)：本页积分理论在一元原函数、几何物理应用、收敛判别与含参量积分中的展开。
