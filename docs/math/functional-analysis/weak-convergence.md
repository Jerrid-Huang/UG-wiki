# 共轭空间、弱收敛与自反空间

范数拓扑在无穷维空间里太强：单位球不再列紧，有界列可以跑散到没有收敛子列。把「收敛」放宽成「每个连续线性泛函都收敛」，就能从有界性重新挤出紧性，代价是极限只对泛函有意义。本页先整理 $L^p$ 与 $C(M)$ 的对偶，再经自然嵌入引入自反性，最后证明 Banach–Alaoglu 定理与自反空间单位球的弱列紧性。

!!! tip "前置与后续"

## 1. 共轭空间：两类可以算出来的对偶

$X^*$ 的元素是「观测器」：每个 $f$ 把 $x$ 读成一个数。Hilbert 空间的观测器全体与 $X$ 等距同构，一般赋范空间没有这么整齐；但 $L^p$ 与 $C(M)$ 的对偶可以完全算出来。对偶空间的一般定义与完备性见 [赋范线性空间与 Banach 空间](banach-spaces.md)，这里只重述记号并集中计算这两个模型。

!!! abstract "定义 1.1（共轭空间）"
    设 $X$ 是赋范线性空间。$X$ 上全体连续线性泛函按

    $$\|f\|=\sup_{\|x\|=1}|f(x)|$$

    构成的 Banach 空间称为 $X$ 的**共轭空间**（对偶空间），记 $X^*$。由 Hahn–Banach 定理，$\|x\|=\max_{\|f\|=1}|f(x)|$，故 $X^*$ 能分辨 $X$ 中的点。

!!! abstract "定理 1.1（$L^p$ 的对偶）"
    设 $1\le p<\infty$，$q$ 由 $\frac1p+\frac1q=1$ 定出（$p=1$ 时 $q=\infty$）。则每个 $F\in(L^p[0,1])^*$ 有唯一的 $g\in L^q[0,1]$，使

    $$F(f)=\int_0^1f(x)g(x)\,d\mu\qquad(f\in L^p[0,1]),$$

    且 $\|F\|=\|g\|_q$；反之每个 $g\in L^q$ 都按此式给出一个范数为 $\|g\|_q$ 的泛函。

??? note "证明（要点）"
    **要证**：$F$ 由唯一的 $g\in L^q$ 按 $F(f)=\int fg\,d\mu$ 表示，且 $\|F\|=\|g\|_q$。

    **已知**：Hölder 不等式；简单函数在 $L^p$ 中稠密；Radon–Nikodym 定理。

    **第一步（造密度）**：令 $\nu(E)=F(\chi_E)$；由 $|F(\chi_E)|\le\|F\|\mu(E)^{1/p}$ 知 $\nu$ 可数可加且 $\nu\ll\mu$，故有 $g\in L^1$ 使 $\nu(E)=\int_Eg\,d\mu$。对简单函数求和，再用控制收敛，得 $F(f)=\int fg\,d\mu$ 对有界可测的 $f$ 成立。

    **第二步（范数估计）**：$1<p<\infty$ 时，对截断 $g_N=g\chi_{\{|g|\le N\}}$ 与 $E_t=\{t<|g|\le N\}$ 取 $f=\chi_{E_t}|g|^{q-2}\overline{g}$，得

    $$\int_{E_t}|g|^q\,d\mu=F(f)\le\|F\|\Big(\int_{E_t}|g|^q\,d\mu\Big)^{1/p},$$

    先令 $N\to\infty$ 再令 $t\to0$，由单调收敛得 $\|g\|_q\le\|F\|$。$p=1$ 时，令 $A=\{|g|>\|F\|+\varepsilon\}$、$E_t=\{t<|g|\}$，取 $f=\chi_{E_t\cap A}\overline{\operatorname{sign}g}$，得 $(\|F\|+\varepsilon)\mu(E_t\cap A)\le\|F\|\mu(E_t\cap A)$；取 $t<\|F\|+\varepsilon$ 得 $\mu(A)=0$，故 $\|g\|_\infty\le\|F\|$。

    **第三步（等号与唯一）**：由 Hölder 与稠密性，$F(f)=\int fg\,d\mu$ 对一切 $f\in L^p$ 成立，且 $\|F\|\le\|g\|_q$，故等号成立。若 $g,h$ 表示同一泛函，则 $\int f(g-h)=0$ 对一切 $f\in L^p$ 成立；取 $f=\overline{\operatorname{sign}(g-h)}$ 得 $g=h$。

    **结论**：$g\mapsto F_g$ 是 $L^q\to(L^p)^*$ 的等距同构。$\square$

作为对照，紧 Hausdorff 空间 $M$ 上的 Riesz 表示定理给出 $C(M)^*$：每个 $F\in C(M)^*$ 由唯一的有限正则 Borel 测度 $\mu$ 表示，$F(\varphi)=\int_M\varphi\,d\mu$、$\|F\|=|\mu|(M)$；$M=[0,1]$ 时也可写成有界变差函数的 Riemann–Stieltjes 积分。这两个对偶划出自反性的边界：$1<p<\infty$ 时 $(L^p)^*=L^q$ 且 $(L^q)^*=L^p$，而 $(L^1)^*=L^\infty$，后者的对偶严格大于 $L^1$。

## 2. 第二共轭空间与自然嵌入

$X^*$ 本身是 Banach 空间，可以再取对偶。$X$ 的每个点 $x$ 都给出 $X^*$ 上的一个泛函 $f\mapsto f(x)$：点在这里的作用是「求值」，这是把 $X$ 嵌入 $X^{**}$ 的通道。

!!! abstract "定义 2.1（第二共轭空间与自然映射）"
    称 $X^{**}=(X^*)^*$ 为 $X$ 的**第二共轭空间**。对 $x\in X$ 令 $\hat x(f)=f(x)$（$f\in X^*$），称 $T:x\mapsto\hat x$ 为**自然映射**。

!!! abstract "定理 2.1（自然嵌入是等距的）"
    设 $X$ 是赋范线性空间，则 $T:X\to X^{**}$ 是线性等距映射，即 $\|\hat x\|=\|x\|$，故 $T$ 是单射；若 $X$ 完备，则 $T(X)$ 是 $X^{**}$ 的闭子空间。

??? note "证明"
    **要证**：$\|\hat x\|=\|x\|$；$X$ 完备时 $T(X)$ 闭。

    **已知**：Hahn–Banach 的范数公式 $\|x\|=\max_{\|f\|=1}|f(x)|$。

    **第一步（上界）**：$|\hat x(f)|=|f(x)|\le\|x\|\|f\|$，取上确界得 $\|\hat x\|\le\|x\|$。

    **第二步（下界）**：$x\ne0$ 时取 $\|f\|=1$、$f(x)=\|x\|$，则 $\|\hat x\|\ge|\hat x(f)|=\|x\|$；$x=0$ 时显然。

    **第三步（闭性）**：$T$ 保距，把 $X$ 中的基本列映入 $T(X)$ 中的基本列；$X$ 完备时 $T(X)$ 完备，从而是闭的。

    **结论**：$T$ 是到 $T(X)$ 上的等距同构，故可写 $X\subset X^{**}$。$\square$

!!! abstract "定义 2.2（自反空间）"
    若自然映射 $T:X\to X^{**}$ 是满射，称 $X$ **自反**，并记 $X=X^{**}$（在等距同构意义下）。

Hilbert 空间自反；$1<p<\infty$ 时 $L^p$ 自反（定理 1.1）。$L^1$、$L^\infty$、$C[0,1]$ 不自反；一个具体反例是 $c_0$（收敛于 $0$ 的数列空间）：$c_0^*=\ell^1$、$(\ell^1)^*=\ell^\infty$，而常数列 $(1,1,\dots)\in\ell^\infty$ 不对应 $c_0$ 中的点，故 $c_0^{**}\ne c_0$。

!!! abstract "定理 2.2（Pettis）"
    设 $X$ 自反，$X_0$ 是 $X$ 的闭线性子空间，则 $X_0$ 自反。

??? note "证明"
    **要证**：$X_0$ 的自然映射满射，即每个 $z\in X_0^{**}$ 都在 $X_0$ 中有代表。

    **已知**：$X^{**}=X$；限制映射 $R:X^*\to X_0^*$，$Rf=f|_{X_0}$，及其共轭 $R^*:X_0^{**}\to X^{**}$；Hahn–Banach 的间隙形式。

    **第一步（移到 $X^{**}$）**：取 $z\in X_0^{**}$。由 $X$ 自反，存在 $x\in X$ 使 $R^*z=\hat x$，即 $z(f|_{X_0})=f(x)$ 对一切 $f\in X^*$ 成立。

    **第二步（$x$ 落在 $X_0$ 内）**：若 $x\notin X_0$，由 Hahn–Banach 的间隙形式存在 $f\in X^*$ 使 $f|_{X_0}=0$、$f(x)\ne0$；代入第一步得 $z(0)=f(x)\ne0$，而 $z$ 线性故 $z(0)=0$，矛盾。

    **第三步（满射）**：任取 $g\in X_0^*$ 及其保范延拓 $f\in X^*$，则 $z(g)=z(f|_{X_0})=f(x)=g(x)$。

    **结论**：$z$ 就是 $x$ 对应的泛函，$X_0$ 的自然映射满射，故 $X_0$ 自反。$\square$

Pettis 定理说明自反性对闭子空间遗传；反例 $c_0$ 则说明 $X\subset X^{**}$ 可以是真包含。

## 3. 弱收敛：用泛函来测试

在 $\ell^2$ 中，标准基 $e_n$ 两两距离 $\sqrt2$，单位球不列紧；但每个坐标泛函看 $e_n$ 都趋于 $0$。把「靠近」定义为「所有观测器上的值都靠近」，$e_n$ 就收敛了，只是极限不再是范数意义下的。

!!! abstract "定义 3.1（弱收敛）"
    设 $X$ 是赋范空间，$x_n,x\in X$。若对每个 $f\in X^*$ 有 $f(x_n)\to f(x)$，称 $x_n$ **弱收敛**到 $x$，记 $x_n\rightharpoonup x$。为区别，范数收敛称为**强收敛**。

!!! abstract "命题 3.1（基本性质）"
    设 $X$ 是赋范空间，$x_n,x,y\in X$。则 (i) 若 $x_n\to x$（强收敛），则 $x_n\rightharpoonup x$；(ii) 弱极限唯一；(iii) 若 $x_n\rightharpoonup x$，则

    $$\|x\|\le\liminf_n\|x_n\|.$$

??? note "证明"
    **要证**：三条性质。

    **已知**：$|f(x)|\le\|f\|\|x\|$；Hahn–Banach 的范数公式与分离性。

    **第一步（(i)）**：$|f(x_n)-f(x)|\le\|f\|\|x_n-x\|\to0$。

    **第二步（(ii)）**：若 $x_n\rightharpoonup x$ 且 $x_n\rightharpoonup y$，则 $f(x)=f(y)$ 对一切 $f\in X^*$ 成立；Hahn–Banach 定理保证 $X^*$ 能分离不同的点，故 $x=y$。

    **第三步（(iii)）**：取 $\|f\|=1$ 使 $f(x)=\|x\|$，则 $\|x\|=\lim_n|f(x_n)|\le\liminf_n\|x_n\|$。

    **结论**：三条成立。$\square$

!!! abstract "定理 3.1（弱收敛的判据）"
    设 $X$ 是 Banach 空间，$x_n,x\in X$，$M^*$ 是 $X^*$ 的稠密子集。则 $x_n\rightharpoonup x$ 当且仅当 (i) $\|x_n\|$ 有界；(ii) 对每个 $f\in M^*$ 有 $f(x_n)\to f(x)$。

??? note "证明"
    **要证**：有界加上稠密子集上的收敛等价于弱收敛。

    **已知**：Banach–Steinhaus 定理；$M^*$ 在 $X^*$ 中稠密。

    **第一步（必要性）**：若 $x_n\rightharpoonup x$，则 $\hat x_n(f)=f(x_n)\to f(x)$ 对每个 $f\in X^*$ 成立，故 $\{\hat x_n\}$ 逐点有界；由 Banach–Steinhaus 得 $\|x_n\|=\|\hat x_n\|$ 有界。

    **第二步（充分性）**：设 $C=\sup_n\|x_n\|<\infty$，且 (ii) 成立。$C=0$ 时由 (ii) 与稠密性得 $x=0$，结论显然；以下设 $C>0$。对 $f\in X^*$ 与 $\varepsilon>0$，取 $g\in M^*$ 使 $\|f-g\|<\varepsilon/(3(C+\|x\|))$，则

    $$|f(x_n)-f(x)|\le\|f-g\|(\|x_n\|+\|x\|)+|g(x_n)-g(x)|<\varepsilon$$

    对充分大的 $n$ 成立。故 $f(x_n)\to f(x)$。

    **结论**：$x_n\rightharpoonup x$。$\square$

有限维中弱收敛与强收敛等价；命题 3.1 只给出强收敛推出弱收敛，反向在无穷维中一般不成立，根源是单位球不列紧。

## 4. 弱\*收敛与 Banach–Alaoglu 定理

在 $X^*$ 上，弱收敛要用整个 $X^{**}$ 来测试，而 $X^{**}$ 可能远大于 $X$。只让 $X$ 中的点来测试，得到的是**弱\*收敛**：测试族变小，收敛变容易，紧性随之出现。

!!! abstract "定义 4.1（弱\*收敛）"
    设 $X$ 是赋范空间，$f_n,f\in X^*$。若对每个 $x\in X$ 有 $f_n(x)\to f(x)$，称 $f_n$ **弱\*收敛**到 $f$，记 $f_n\xrightarrow{w^*}f$。

!!! abstract "命题 4.1（三种收敛的关系）"
    在 $X^*$ 中，强收敛 $\Rightarrow$ 弱收敛 $\Rightarrow$ 弱\*收敛；当 $X$ 自反时，弱收敛与弱\*收敛等价。

??? note "证明"
    **要证**：蕴含关系，以及自反时的等价。

    **已知**：自然嵌入给出 $X\subset X^{**}$；自反即 $X=X^{**}$。

    **第一步（强 $\Rightarrow$ 弱）**：对 $z\in X^{**}$，$|z(f_n)-z(f)|\le\|z\|\|f_n-f\|\to0$。

    **第二步（弱 $\Rightarrow$ 弱\*）**：每个 $x\in X$ 对应 $\hat x\in X^{**}$，故 $f_n(x)=\hat x(f_n)\to\hat x(f)=f(x)$。

    **第三步（自反时反向）**：此时每个 $z\in X^{**}$ 都是某个 $\hat x$，由弱\*收敛得 $z(f_n)=f_n(x)\to f(x)=z(f)$。

    **结论**：三种收敛按上述方向蕴含，自反时弱与弱\*一致。$\square$

!!! abstract "定理 4.1（Banach–Alaoglu）"
    设 $X$ 是赋范空间，则单位闭球 $B^*=\{f\in X^*:\|f\|\le1\}$ 在弱\*拓扑下紧。

??? note "证明"
    **要证**：$B^*$ 在逐点收敛拓扑下紧。

    **已知**：Tychonoff 定理，即任意紧空间的积紧；弱\*拓扑就是逐点收敛拓扑。

    **第一步（嵌入积空间）**：令 $\Phi(f)=(f(x))_{x\in X}$，则 $\Phi$ 把 $B^*$ 同胚地映入

    $$P=\prod_{x\in X}\{\lambda\in\mathbb C:|\lambda|\le\|x\|\},$$

    而 $P$ 是紧空间的积。

    **第二步（像是闭集）**：$\Phi(B^*)$ 由线性条件 $\ell(x+y)=\ell(x)+\ell(y)$、$\ell(\alpha x)=\alpha\ell(x)$ 刻画，这些条件在逐点收敛下保持，故 $\Phi(B^*)$ 是闭集。

    **第三步（紧）**：紧空间的闭子集紧，故 $B^*$ 紧。

    **结论**：$B^*$ 弱\*紧。$\square$

紧性是拓扑语言；要得到「有界列抽子列」，需要把弱\*拓扑限制在可分的 $X$ 上。

!!! abstract "定理 4.2（可分情形的弱\*列紧性）"
    设 $X$ 是可分 Banach 空间，则 $X^*$ 中每个有界列都有弱\*收敛的子列。

??? note "证明"
    **要证**：有界列 $\{f_n\}\subset X^*$ 有弱\*收敛的子列。

    **已知**：$X$ 有可数稠密子集 $\{x_m\}$；对角线法；$\|f_n\|\le C$。

    **第一步（对角线）**：对每个 $m$，数列 $\{f_n(x_m)\}$ 有界，故可依次抽取子列使其在 $x_1,\dots,x_m$ 上收敛；取对角线子列 $\{g_n\}$，使 $\{g_n(x_m)\}$ 对每个 $m$ 收敛。

    **第二步（造极限）**：在 $\operatorname{span}\{x_m\}$ 上令 $F(x)=\lim_ng_n(x)$；由 $|g_n(x)|\le C\|x\|$ 得 $|F(x)|\le C\|x\|$，故 $F$ 连续线性地延拓为某个 $f\in X^*$。

    **第三步（稠密性）**：对 $x\in X$ 与 $\varepsilon>0$，取 $m$ 使 $\|x-x_m\|<\varepsilon/(3C)$，则

    $$|g_n(x)-f(x)|\le2C\|x-x_m\|+|g_n(x_m)-f(x_m)|<\varepsilon$$

    对充分大的 $n$ 成立。

    **结论**：$f_n\xrightarrow{w^*}f$ 沿该子列成立。$\square$

当 $X$ 可分时，$B^*$ 上的弱\*拓扑可度量化，紧与列紧一致；不可分时定理 4.1 只保证紧，不保证每个序列都有收敛子列。

## 5. 自反性与弱列紧性

Hilbert 空间与 $L^p$（$1<p<\infty$）的共同点是 $X=X^{**}$。这个代数条件恰好对应一个拓扑条件：单位球在弱拓扑下足够紧。

!!! abstract "定理 5.1（Eberlein–Šmulian）"
    设 $X$ 是自反 Banach 空间，则单位闭球 $B_X$ 弱自列紧：$B_X$ 中每个序列都有弱收敛的子列，且弱极限仍在 $B_X$ 中。

??? note "证明"
    **要证**：$\|x_n\|\le1$ 有子列弱收敛到某 $x_0\in B_X$。

    **已知**：定理 2.2（Pettis）；定理 4.2；Banach 的可分性定理（$Y^*$ 可分则 $Y$ 可分）。

    **第一步（缩小到可分空间）**：令 $X_0=\overline{\operatorname{span}}\{x_n\}$。由 $X$ 自反与定理 2.2，$X_0$ 自反且可分；对 $Y=X_0^*$ 用可分性定理（$Y^*=X_0^{**}=X_0$ 可分）得 $X_0^*$ 可分。

    **第二步（用定理 4.2）**：把 $x_n$ 看作 $(X_0^*)^*=X_0^{**}$ 中的有界列。由定理 4.2，存在子列 $x_{n_k}$ 与 $g\in X_0^{**}$，使 $f(x_{n_k})\to g(f)$ 对一切 $f\in X_0^*$ 成立。

    **第三步（自反性还原 $g$）**：$X_0$ 自反，故 $g=\hat x_0$ 对应某个 $x_0\in X_0$。任意 $f\in X^*$ 的限制 $f|_{X_0}$ 属于 $X_0^*$，故 $f(x_{n_k})\to f(x_0)$，即 $x_{n_k}\rightharpoonup x_0$ 于 $X$。

    **第四步（极限在球内）**：取 $\|f\|=1$ 使 $f(x_0)=\|x_0\|$，则

    $$\|x_0\|=f(x_0)=\lim_kf(x_{n_k})\le\liminf_k\|x_{n_k}\|\le1.$$

    **结论**：$B_X$ 弱自列紧。$\square$

于是，自反空间中集合弱列紧当且仅当它有界：由定理 5.1，有界集有弱收敛子列；反之，若集合无界，取 $\|x_n\|\ge n$，其任何子列若有弱极限，则弱收敛列应有界，矛盾。$L^1$ 的单位球有界，却不是弱列紧的。

## 例题

!!! example "例 6.1（$L^2$ 中弱收敛而不强收敛）"
    在 $L^2[0,1]$ 中令 $x_n(t)=\sin n\pi t$。证明 $x_n\rightharpoonup0$，但 $x_n$ 不强收敛到 $0$。

??? note "解答"
    由 Riesz 表示定理与 Riemann–Lebesgue 引理，对每个 $f\in L^2[0,1]$，

    $$\int_0^1f(t)\sin n\pi t\,dt\to0,$$

    故 $x_n\rightharpoonup0$。另一方面

    $$\|x_n\|_2^2=\int_0^1\sin^2n\pi t\,dt=\frac12,$$

    故 $\|x_n\|_2=1/\sqrt2\not\to0$，不强收敛。此处 $\|0\|=0<\liminf\|x_n\|=1/\sqrt2$，与命题 3.1(iii) 一致。$\square$

!!! example "例 6.2（$\ell^2$ 上的右推移：弱收敛而不强收敛）"
    在实 $\ell^2$ 上定义 $S_nx=(0,\dots,0,x_1,x_2,\dots)$（前 $n$ 位为零）。证明对每个 $x\in\ell^2$ 有 $S_nx\rightharpoonup0$，但 $S_nx$ 不强收敛到 $0$。

??? note "解答"
    固定 $x\in\ell^2$，则 $\|S_nx\|=\|x\|$。对 $y=(y_k)\in\ell^2$，由 Cauchy–Schwarz 不等式

    $$|(y,S_nx)|=\Big|\sum_{k>n}y_kx_{k-n}\Big|\le\Big(\sum_{k>n}|y_k|^2\Big)^{1/2}\|x\|\to0,$$

    故 $S_nx\rightharpoonup0$。但 $x\ne0$ 时 $\|S_nx\|=\|x\|\not\to0$，故不强收敛。$\square$

## 习题

1. 证明有限维赋范空间必是自反的。
2. 证明 Banach 空间 $X$ 自反当且仅当 $X^*$ 自反。

??? note "习题答案"
    **1.** 设 $\dim X=n<\infty$，取基 $e_1,\dots,e_n$。泛函由它在基上的值决定，故 $X^*$ 也是 $n$ 维，$X^{**}$ 亦然。自然映射 $T:X\to X^{**}$ 是单射线性映射，$n$ 维空间到 $n$ 维空间的单射必为满射，故 $X$ 自反。

    **2.** 设 $X$ 自反。对 $g\in X^{***}$ 令 $f(x)=g(\hat x)$（$x\in X$），则 $f\in X^*$；对每个 $z\in X^{**}$ 有 $z=\hat x$（$X$ 自反），于是 $g(z)=g(\hat x)=f(x)=z(f)$，即 $g$ 是 $f$ 的自然像，故 $X^*$ 自反。反之设 $X^*$ 自反，则 $X^{**}=(X^*)^*$ 自反；$X$ 是 $X^{**}$ 的闭子空间，由定理 2.2 得 $X$ 自反。

## 相关页面

- 先修：[度量空间与完备化](metric-complete.md)——列紧、完备与赋范空间的距离结构。
- 先修：[赋范线性空间与 Banach 空间](banach-spaces.md)——对偶空间、算子范数与算子空间的完备性。
- 先修：[Hilbert 空间](hilbert.md)——Riesz 表示定理与正交分解给出自反性最具体的模型。
- 先修：[Banach 空间三大定理](banach-theorems.md)——Hahn–Banach 保证对偶足够大，Banach–Steinhaus 把稠密子集上的收敛升级为弱收敛。
- 先修：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)——$L^p$ 对偶与 Riemann–Lebesgue 引理是本页两个标准例子。
- 延伸：[紧算子与谱](spectral.md)——紧算子把弱收敛列映成强收敛列，谱理论由此展开。
- 上级：[数学](../index.md)。
