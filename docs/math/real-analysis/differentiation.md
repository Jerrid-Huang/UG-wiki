# 微分与积分

微积分基本定理说导数与积分互逆，但在 Lebesgue 框架下这句话有两个漏洞：连续函数可以无处可微，而一个函数即使处处可微，导数也未必可积。本页先用极大函数证明 Lebesgue 微分定理（不定积分几乎处处可微、导数等于被积函数），再用有界变差与绝对连续刻画「能写成不定积分」的函数，最后把一般的有界变差函数拆成绝对连续、跳跃与奇异三块，看清等式 $F(x)-F(a)=\int_a^xF'$ 究竟要求什么。

!!! tip "前置与后续"
    - 前置：[测度与积分](measure-integral.md) 中的 Lebesgue 积分、单调收敛与控制收敛定理，[导数与连续](lebl-continuity-derivative.md) 中的连续、可微与中值定理。
    - 后续：[$L^p$ 空间与 Fourier 变换](lp-fourier.md) 把本页的平均问题换成卷积形式（恒同逼近）；同一结论在 Riemann 框架下的版本见 [Riemann 积分](../analysis/riemann-integral.md)。

## 1. 极大函数与 Lebesgue 微分定理

第一个问题：设 $f\in L^1[a,b]$，$F(x)=\int_a^xf$，是否有 $F'=f$？差商恰好是 $f$ 在区间上的平均值与 $f(x)$ 之差：

$$\frac{F(x+h)-F(x)}{h}=\frac{1}{h}\int_x^{x+h}f(y)\,dy,$$

所以「$F'=f$」的意思是「小尺度上的平均值回到函数值」。逐点盯着这个极限无从下手；把它在所有尺度上一次性压住，就能用测度估计控制例外的点集，这正是极大函数的作用。

!!! abstract "定义 1.1（Lebesgue 极大函数）"
    设 $f\in L^1_{\mathrm{loc}}(\mathbb{R}^d)$。对 $x\in\mathbb{R}^d$ 定义

    $$(Mf)(x)=\sup_{B\ni x}\frac{1}{m(B)}\int_B|f(y)|\,dy,$$

    上确界对一切包含 $x$ 的开球 $B$ 取，称 $Mf$ 为 $f$ 的**极大函数**。它只依赖 $|f|$；把球换成方体等「正则收缩」的集族，本节结论同样成立。

!!! abstract "引理 1.1（Vitali 型覆盖引理）"
    设 $B_1,\dots,B_N$ 是 $\mathbb{R}^d$ 中的有限个开球，则存在两两不交的子族 $B_{i_1},\dots,B_{i_k}$ 使

    $$m\Big(\bigcup_{j=1}^{N}B_j\Big)\le3^d\sum_{j=1}^{k}m(B_{i_j}).$$

??? note "证明"
    **要证**：用不交子族的体积和去控制整个球族的并。

    **已知**：球 $B$ 的测度 $m(B)=\omega_dr^d$ 与半径的 $d$ 次方成正比，故与 $B$ 同心、半径放大 $3$ 倍的球 $3B$ 满足 $m(3B)=3^dm(B)$。

    **第一步（贪心挑选）**：取半径最大的球，删去所有与它相交的球；在剩下的球中重复，直到取尽，得到不交的 $B_{i_1},\dots,B_{i_k}$，且每个被删的球半径不超过删除它的那个选中球。

    **第二步（相交即被三倍球吞没）**：若半径 $r'\le r$ 的球 $B'$ 与半径 $r$ 的球 $B$ 相交，则圆心距 $<r+r'\le2r$，故 $B'$ 中任一点到 $B$ 的圆心距离小于 $2r+r'\le3r$，即 $B'\subset3B$。

    **第三步（取测度）**：每个 $B_j$ 或被选中，或因与某个 $B_{i}$ 相交而被删，由第二步 $B_j\subset3B_{i}$；于是 $\bigcup_jB_j\subset\bigcup_i3B_{i}$，取测度得 $m(\bigcup_jB_j)\le\sum_im(3B_{i})=3^d\sum_im(B_{i})$。

    **结论**：不交子族至少承担总体积的 $3^{-d}$，常数只与维数有关。$\square$

!!! abstract "定理 1.1（极大函数的弱型估计）"
    设 $f\in L^1(\mathbb{R}^d)$。则 (i) $Mf$ 下半连续，因而可测；(ii) $(Mf)(x)<\infty$ 对几乎每个 $x$ 成立；(iii) 对每个 $\alpha>0$，

    $$m\big(\{x\in\mathbb{R}^d:(Mf)(x)>\alpha\}\big)\le\frac{3^d}{\alpha}\|f\|_{L^1},$$

    右端常数与 $f$、$\alpha$ 均无关。

??? note "证明"
    **要证**：可测性、几乎处处有限，以及上述弱型不等式。

    **已知**：定义 1.1；引理 1.1；Lebesgue 测度的内正则性（可测集可由紧集从内部逼近）。

    **第一步（可测性）**：若某个球 $B\ni x$ 使 $\frac{1}{m(B)}\int_B|f|>\alpha$，则 $B$ 内每一点也满足同一不等式，故 $\{Mf>\alpha\}$ 是开集；$Mf$ 因而下半连续、可测。

    **第二步（对紧子集用覆盖引理）**：对 $x\in\{Mf>\alpha\}$ 取球 $B_x\ni x$，则 $\alpha m(B_x)<\int_{B_x}|f|$。取紧集 $K\subset\{Mf>\alpha\}$，它被有限个 $B_x$ 覆盖，由引理 1.1 抽出不交的 $B_{x_1},\dots,B_{x_k}$，得 $m(K)\le3^d\sum_jm(B_{x_j})<\frac{3^d}{\alpha}\int|f|$。

    **第三步（取上确界）**：对一切这样的 $K$ 取上确界，由内正则性得 (iii)；又 $\{Mf=\infty\}\subset\{Mf>\alpha\}$ 对每个 $\alpha$ 成立，令 $\alpha\to\infty$ 得 $m(\{Mf=\infty\})=0$，即 (ii)。

    **结论**：(iii) 只控制分布函数而不控制积分，故称**弱型**；$Mf$ 一般不可积（见习题 1），所以这是能得到的最好结论。$\square$

!!! abstract "定理 1.2（Lebesgue 微分定理）"
    设 $f\in L^1_{\mathrm{loc}}(\mathbb{R}^d)$。则对几乎每个 $x\in\mathbb{R}^d$，当包含 $x$ 的开球 $B$ 的体积 $m(B)\to0$ 时，$\frac{1}{m(B)}\int_Bf(y)\,dy\to f(x)$。

??? note "证明"
    **要证**：使上述极限不存在或不等于 $f(x)$ 的点集测度为 $0$。

    **已知**：定理 1.1（弱型估计）；紧支连续函数在 $L^1$ 中稠密；Chebyshev 不等式 $m(\{|g|>\alpha\})\le\|g\|_{L^1}/\alpha$；极限只涉及 $x$ 附近的取值，故可先设 $f$ 有紧支。

    **第一步（连续情形）**：若 $g$ 连续，给定 $\varepsilon>0$ 取 $\delta>0$ 使 $|y-x|<\delta$ 时 $|g(y)-g(x)|<\varepsilon$；于是当 $B\ni x$ 且其直径 $<\delta$ 时，$\big|\frac{1}{m(B)}\int_Bg-g(x)\big|\le\varepsilon$。

    **第二步（分解并用极大函数）**：取紧支连续 $g$ 使 $\|f-g\|_{L^1}<\varepsilon$，记 $h=f-g$。由第一步，当 $B\ni x$ 且直径 $<\delta$ 时

    $$\Big|\frac{1}{m(B)}\int_Bf-f(x)\Big|\le\frac{1}{m(B)}\int_B|h|+|h(x)|+\varepsilon\le(Mh)(x)+|h(x)|+\varepsilon .$$

    **第三步（坏集的测度）**：由定理 1.1 与 Chebyshev 不等式，$m(\{Mh>\alpha/2\})\le2\cdot3^d\varepsilon/\alpha$、$m(\{|h|>\alpha/2\})\le2\varepsilon/\alpha$；于是使 $\limsup_{m(B)\to0}\big|\frac{1}{m(B)}\int_Bf-f(x)\big|>2\alpha$ 的点必使 $Mh>\alpha/2$ 或 $|h|>\alpha/2$，该集合的测度不超过 $2(3^d+1)\varepsilon/\alpha$。

    **第四步（$\varepsilon\to0$）**：$\varepsilon$ 任意，故该集合测度为 $0$；对一切正有理数 $\alpha$ 取并仍是零测集，补集上极限存在且等于 $f(x)$。

    **结论**：不定积分几乎处处可微，且 $F'=f$ 几乎处处成立。$\square$

把定理 1.2 用于 $|f|$ 得 $(Mf)(x)\ge|f(x)|$ 几乎处处；把 $f$ 换成 $|f-f(x)|$ 就得 **Lebesgue 点**的版本：几乎每个 $x$ 满足 $\frac{1}{m(B)}\int_B|f(y)-f(x)|\,dy\to0$，并且球可以换成任何包含 $x$、直径趋于 $0$、体积与某个半径可比的开球同阶的集族（例如方体）。

!!! abstract "推论 1.1（密度点）"
    设 $E\subset\mathbb{R}^d$ 可测。则几乎每个 $x\in E$ 满足 $m(E\cap B)/m(B)\to1$（称 $x$ 为 $E$ 的**密度点**），几乎每个 $x\notin E$ 满足 $m(E\cap B)/m(B)\to0$；把定理 1.2 用于 $\mathbf{1}_E\in L^1_{\mathrm{loc}}$ 即得。

## 2. 单调函数与有界变差函数

第二个问题：$F$ 要满足什么条件才有 $F(x)-F(a)=\int_a^xF'$？先看导数是否存在。单调函数最容易控制，它几乎处处可微；有界变差则是「单调」的线性化，也是曲线可求长的分析条件。

!!! abstract "定义 2.1（全变差与有界变差）"
    设 $F:[a,b]\to\mathbb{C}$，$\Delta:a=t_0<t_1<\cdots<t_N=b$ 是分割，称 $V_\Delta(F)=\sum_{j=1}^{N}|F(t_j)-F(t_{j-1})|$ 为该分割上的变差和。令 $T_F(a,x)=\sup_\Delta V_\Delta(F)$（分割取 $[a,x]$ 的），称 $T_F(a,b)$ 为 $F$ 的**全变差**；$T_F(a,b)<\infty$ 时称 $F$ **有界变差**，记 $F\in BV[a,b]$。对实值 $F$，再把变差和按上升项、下降项分别取上确界，得**正变差** $P_F(a,x)$ 与**负变差** $N_F(a,x)$。

!!! abstract "定理 2.1（Jordan 分解）"
    实值 $F$ 在 $[a,b]$ 上有界变差，当且仅当 $F$ 是两个递增有界函数之差。更精确地，取 $F_1(x)=F(a)+P_F(a,x)$、$F_2(x)=N_F(a,x)$，则 $F_1,F_2$ 递增有界，且

    $$F(x)-F(a)=P_F(a,x)-N_F(a,x),\qquad T_F(a,x)=P_F(a,x)+N_F(a,x).$$

    复值有界变差函数是四个递增有界函数的复线性组合。

??? note "证明"
    **要证**：两个恒等式，以及「两个递增函数之差必为有界变差」。

    **已知**：定义 2.1；分割加细后变差和不减；把 $[a,x]$ 的分割在 $y$ 处切开，变差和按 $[a,y]$ 与 $[y,x]$ 的变差和相加。

    **第一步（充分性）**：若 $F=F_1-F_2$ 且 $F_1,F_2$ 递增，则对任何分割 $\sum_j|F(t_j)-F(t_{j-1})|\le\sum_j|F_1(t_j)-F_1(t_{j-1})|+\sum_j|F_2(t_j)-F_2(t_{j-1})|=F_1(b)-F_1(a)+F_2(b)-F_2(a)$，与分割无关。

    **第二步（逐分割的代数恒等式）**：记 $\Delta_jF=F(t_j)-F(t_{j-1})$，令 $P=\sum_{\Delta_jF\ge0}\Delta_jF$、$N=-\sum_{\Delta_jF<0}\Delta_jF$，则 $\sum_j|\Delta_jF|=P+N$ 且 $F(x)-F(a)=P-N$。

    **第三步（取上确界）**：上两式的左端对分割取上确界分别给出 $T_F$、$F(x)-F(a)$；对 $\varepsilon>0$ 取公共加细使 $P>P_F-\varepsilon$、$N>N_F-\varepsilon$，代入 $P+N\le T_F$ 与 $P-N=F(x)-F(a)$，令 $\varepsilon\to0$ 即得两个恒等式；又 $0\le F_1,F_2\le|F(a)|+T_F(a,b)<\infty$，故有界。

    **结论**：全变差等于正、负变差之和，Jordan 分解成立。$\square$

!!! abstract "定理 2.2（有界变差函数几乎处处可微）"
    设 $F\in BV[a,b]$，则 $F'(x)$ 对几乎每个 $x\in(a,b)$ 存在且有限。

??? note "证明"
    **要证**：四个 Dini 数几乎处处相等且有限。

    **已知**：定理 2.1（可先设 $F$ 递增，最后再作差）；上升日引理：若 $G$ 在 $[a,b]$ 上连续，则 $(a,b)$ 中满足「存在 $h>0$ 使 $G(x+h)>G(x)$」的点集是互不相交的有限开区间之并 $\bigcup_k(a_k,b_k)$，且每个区间满足 $G(b_k)=G(a_k)$；$D^\pm G,D_\pm G\ge0$ 为右侧差商的上、下极限。

    **第一步（上 Dini 数有限）**：对 $\gamma>0$ 把上升日引理用于 $G(x)-\gamma x$，得 $\{D^+G>\gamma\}=\bigcup_k(a_k,b_k)$ 且 $G(b_k)-G(a_k)=\gamma(b_k-a_k)$；区间不交、$G$ 递增，故 $m(\{D^+G>\gamma\})=\sum_k(b_k-a_k)=\frac{1}{\gamma}\sum_k\big(G(b_k)-G(a_k)\big)\le\frac{G(b)-G(a)}{\gamma}$，令 $\gamma\to\infty$ 得 $D^+G<\infty$ a.e.。

    **第二步（上、下 Dini 数相等）**：设 $s>r>0$，$E=\{D^+G>s>r>D_+G\}$。先用上升日引理于 $G-sx$ 得覆盖 $E$ 的不交区间族，其总长为 $\frac{1}{s}\sum(G(b_k)-G(a_k))$；再在每段内用同一引理于 $rx-G(x)$，得覆盖 $E$ 的区间族，总长不超过上一轮的 $\frac{s}{r}$ 倍。重复 $n$ 轮得 $m(E)\le\big(\frac{r}{s}\big)^{n}(b-a)\to0$，故 $m(E)=0$。

    **第三步（合并）**：对一切有理数 $s>r>0$ 取并得 $D^+G=D_+G$ a.e.；把 $G$ 换成 $-G(-x)$ 得另外两个 Dini 数，故四个 Dini 数 a.e. 相等且有限，$G'$ 几乎处处存在。

    **结论**：递增情形成立；$F\in BV$ 时由定理 2.1 写成两个递增函数之差，而跳跃点至多可数（定理 4.1 的第二步），故一般情形的导数也几乎处处存在。$\square$

!!! abstract "推论 2.1（导数积分不超过增量）"
    设 $F$ 在 $[a,b]$ 上递增连续，则 $F'$ 几乎处处存在、非负可测，且 $\int_a^bF'(x)\,dx\le F(b)-F(a)$；若 $F$ 有界变差，则 $F'\in L^1[a,b]$ 且 $\int_a^b|F'|\le T_F(a,b)$。

??? note "证明"
    **要证**：不等式 $\int_a^bF'\le F(b)-F(a)$。

    **已知**：定理 2.2；Fatou 引理；$F$ 连续，故可连续延拓到 $b$ 之外。

    **第一步（差商列与 Fatou）**：令 $G_n(x)=n\big(F(x+1/n)-F(x)\big)\ge0$，则 $G_n\to F'$ 几乎处处，故 $\int_a^bF'\le\liminf_n\int_a^bG_n$。

    **第二步（算积分）**：$\int_a^bG_n=n\int_b^{b+1/n}F-n\int_a^{a+1/n}F$，由 $F$ 的连续性这两项分别趋于 $F(b)$ 与 $F(a)$。

    **结论**：不等式成立，等号一般不能取到（见下节）。$\square$

## 3. 绝对连续与微积分基本定理

推论 2.1 的不等号何时成为等号，是第二个问题的核心。有界变差只保证 $F'$ 存在，却管不住「增量的集中」：Cantor 函数把全部增量堆在一个零测集上。排除这种情形的条件正是绝对连续——它要求 $F$ 在总长度很小的任意区间族上的增量也很小。

!!! abstract "定义 3.1（绝对连续）"
    设 $F:[a,b]\to\mathbb{C}$。若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $[a,b]$ 中任意有限个两两不交的区间 $(a_i,b_i)$ 只要满足 $\sum_i(b_i-a_i)<\delta$ 就有 $\sum_i|F(b_i)-F(a_i)|<\varepsilon$，则称 $F$ 在 $[a,b]$ 上**绝对连续**。该条件对单个区间也成立，故绝对连续函数一致连续。

!!! abstract "定理 3.1（绝对连续函数的结构）"
    设 $F$ 在 $[a,b]$ 上绝对连续，则 $F$ 有界变差，$T_F(a,\cdot)$ 也绝对连续，且 $F$ 是两个递增绝对连续函数之差（复值情形为有限个的线性组合）。

??? note "证明"
    **要证**：有界变差、全变差的绝对连续性，以及 Jordan 分解中各函数的绝对连续性。

    **已知**：定义 3.1；定理 2.1（$2P_F=T_F+\big(F-F(a)\big)$、$2N_F=T_F-\big(F-F(a)\big)$）；绝对连续函数之和、差仍绝对连续。

    **第一步（有界变差）**：取 $\varepsilon=1$ 对应的 $\delta$，把 $[a,b]$ 的分割点依次归组，使每组相邻点的间距之和 $<\delta$（累计将超过 $\delta$ 时另起一组）；每组内变差和 $<1$，组数不超过 $1+(b-a)/\delta$，故 $T_F(a,b)\le1+(b-a)/\delta<\infty$。

    **第二步（变差与分解）**：同一估计用于任一子区间 $[c,d]$ 得 $T_F(c,d)\le1+(d-c)/\delta$，配合变差可加性即得 $T_F$ 绝对连续；再由定理 2.1，$P_F,N_F$ 由 $T_F$ 与 $F-F(a)$ 加减得到，故递增且绝对连续。

    **结论**：绝对连续是比有界变差更强的条件，并且对 Jordan 分解封闭。$\square$

!!! abstract "定理 3.2（不定积分绝对连续且导数等于被积函数）"
    设 $f\in L^1[a,b]$，$F(x)=\int_a^xf(y)\,dy$。则 $F$ 在 $[a,b]$ 上绝对连续，且 $F'(x)=f(x)$ 对几乎每个 $x\in(a,b)$ 成立。

??? note "证明"
    **要证**：绝对连续性与几乎处处求导。

    **已知**：定理 1.2；积分的绝对连续性：对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $m(E)<\delta$ 时 $\int_E|f|<\varepsilon$（由控制收敛定理得到）。

    **第一步（几乎处处求导）**：在 $[a,b]$ 外补 $0$ 后对 $f$ 用定理 1.2，并对 $h>0$ 与 $h<0$ 各用一次，得 $\frac{F(x+h)-F(x)}{h}=\frac{1}{h}\int_x^{x+h}f\to f(x)$ 对几乎每个 $x$ 成立。

    **第二步（绝对连续）**：取上面的 $\delta$，设不交区间 $(a_i,b_i)$ 满足 $\sum_i(b_i-a_i)<\delta$，令 $E=\bigcup_i(a_i,b_i)$，则 $\sum_i|F(b_i)-F(a_i)|\le\int_E|f|<\varepsilon$。

    **结论**：$F$ 绝对连续且 $F'=f$ a.e.，故每个 $L^1$ 函数都是某个绝对连续函数的导数。$\square$

!!! abstract "定理 3.3（微积分基本定理，Lebesgue 版本）"
    设 $F$ 在 $[a,b]$ 上绝对连续。则 $F'$ 几乎处处存在、$F'\in L^1[a,b]$，且对一切 $x\in[a,b]$，

    $$F(x)-F(a)=\int_a^xF'(y)\,dy .$$

??? note "证明"
    **要证**：上式对每个 $x$ 成立。

    **已知**：定理 3.1（绝对连续必有界变差，故由定理 2.2 $F'$ 几乎处处存在）；推论 2.1（$\int_a^b|F'|\le T_F(a,b)<\infty$）；定理 3.2（$G(x)=\int_a^xF'$ 绝对连续且 $G'=F'$ a.e.）；引理 1.1 的区间版本（有限个区间中有不交子族，覆盖原并集测度的三分之一）。

    **第一步（相减）**：$H=F-G$ 绝对连续，且 $H'=F'-G'=0$ a.e.。

    **第二步（导数为零则常数）**：设 $H$ 绝对连续、$H'=0$ a.e.，取 $[\alpha,\beta]\subset[a,b]$ 与 $\varepsilon>0$，并取定义 3.1 中与之对应的 $\delta$。对每个 $x\in E=\{\alpha<x<\beta:H'(x)=0\}$ 取区间 $I_x\ni x$（含于 $(\alpha,\beta)$）使 $|H(I_x)|<\varepsilon|I_x|$；由区间版覆盖引理可取有限个不交的 $I_j$ 使 $\sum_j|I_j|>(\beta-\alpha)-\delta$，于是它们的补集总长 $<\delta$。

    **第三步（估计）**：$|H(\beta)-H(\alpha)|\le\sum_j|H(I_j)|+\text{补集上的变差}\le\varepsilon(\beta-\alpha)+\varepsilon$，对一切 $\varepsilon>0$ 成立，故 $H(\beta)=H(\alpha)$。

    **结论**：$H$ 为常数，在 $x=a$ 处取值 $F(a)-0$，于是 $F(x)-F(a)=G(x)=\int_a^xF'$。$\square$

!!! abstract "推论 3.1（绝对连续的刻画与弧长）"
    $F$ 在 $[a,b]$ 上绝对连续，当且仅当存在 $f\in L^1[a,b]$ 使 $F(x)=F(a)+\int_a^xf$（此时 $f=F'$ a.e.）；并且此时 $T_F(a,b)=\int_a^b|F'(y)|\,dy$。

最后一条给出长度公式：若平面曲线的坐标函数 $x(t),y(t)$ 绝对连续，则其长度（即 $x+iy$ 的全变差）等于 $\int\big(|x'|^{2}+|y'|^{2}\big)^{1/2}dt$。

## 4. 奇异部分与 Lebesgue 分解

绝对连续这条假设不能减弱：Cantor–Lebesgue 函数（例 1.1）递增连续、$F'=0$ a.e.，却有 $F(1)-F(0)=1$。它的增量集中在一个 Lebesgue 零测集上——写成测度就是「与 Lebesgue 测度相互奇异」。一般的有界变差函数恰好是三块互不重叠的行为之和。

!!! abstract "定义 4.1（相互奇异与绝对连续测度）"
    设 $\mu$ 为 $\mathbb{R}$ 上的有限测度。若存在 Borel 集 $A$ 使 $m(A)=0$ 且 $\mu(A^{c})=0$，则称 $\mu$ 关于 $m$ **奇异**，记 $\mu\perp m$；若 $m(E)=0$ 蕴含 $\mu(E)=0$，则称 $\mu$ 关于 $m$ **绝对连续**，记 $\mu\ll m$。

!!! abstract "定理 4.1（有界变差函数的 Lebesgue 分解）"
    设 $F$ 在 $[a,b]$ 上递增，则对 $a\le x\le b$ 有

    $$F(x)=F(a)+F_{ac}(x)+F_{sc}(x)+F_j(x),$$

    其中 $F_{ac}(x)=\int_a^xF'(y)\,dy$ 绝对连续；$F_j(x)=\sum_na_nj_n(x)$ 是跳跃函数（$j_n$ 为 $x_n$ 处的单位跳跃，$a_n=F(x_n^{+})-F(x_n^{-})$，$D=\{x_n\}$ 至多可数），$F_j'=0$ a.e.；$F_{sc}$ 连续递增且 $F_{sc}'=0$ a.e.。分解是唯一的，且 $F'=F_{ac}'$ a.e.，$dF_{ac}=F'dx\ll m$、$dF_{sc}+dF_j\perp m$。

??? note "证明"
    **要证**：分解的存在性与唯一性。

    **已知**：推论 2.1（$F'$ 可积且 $\int_a^xF'\le F(x)-F(a)$）；定理 3.2（$G(x)=\int_a^xF'$ 绝对连续、$G'=F'$ a.e.）；定理 3.3 的第二步（导数为零的绝对连续函数为常数）；递增函数的不连续点至多可数。

    **第一步（去掉绝对连续部分）**：$F-G$ 递增，且 $(F-G)'=F'-F'=0$ a.e.。

    **第二步（取出跳跃部分）**：$F-G$ 的跳跃点集 $D$ 至多可数（每个跳跃点对应开区间 $\big((F-G)(x^{-}),(F-G)(x^{+})\big)$ 中的一个有理数，这些开区间互不相交），跃度 $a_n\ge0$ 满足 $\sum_na_n\le(F-G)(b)-(F-G)(a)$。故 $F_j=\sum_na_nj_n$ 递增、一致收敛，在 $D$ 上以同跃度跳跃、在 $D^{c}$ 上连续；每个 $j_n$ 只在 $x_n$ 处不连续、别处导数为 $0$，故 $F_j'=0$ a.e.。

    **第三步（余下部分奇异）**：$F_{sc}=(F-G)-F_j$ 连续递增且 $F_{sc}'=0$ a.e.；对 $\varepsilon>0$ 与每个满足 $F_{sc}'(x)=0$ 的点用小区间覆盖（同定理 3.3 第二步的论证），得 $F_{sc}$ 的全部增量集中在零测集上，即 $dF_{sc}\perp m$。

    **第四步（唯一性）**：若有两种分解，其差既绝对连续又奇异，且导数几乎处处为 $0$；由定理 3.3 的第二步它是常数，故分解唯一。

    **结论**：$F$ 的增量按绝对连续、奇异连续、跳跃三块互不重叠地分配，$F'$ 只看见绝对连续部分。$\square$

对一般的 $F\in BV$，把定理 4.1 用于 $P_F$ 与 $N_F$ 再相减，就得到测度层面的 Lebesgue 分解 $dF=dF_{ac}+dF_{sc}+dF_j$，即 $\mu=\mu_{ac}+\mu_s$，其中 $\mu_{ac}=F'dx\ll m$、$\mu_s=\mu_{sc}+\mu_j\perp m$；反过来，$\mu_{ac}\ll m$ 正是绝对连续，$\mu_s\perp m$ 正是奇异，所以「导数」只与 $\mu_{ac}$ 有关。

## 例题

!!! example "例 1.1（Cantor–Lebesgue 函数：导数几乎处处为零，全变差却为 1）"
    设 $F$ 是 Cantor–Lebesgue 函数：$F$ 连续递增，$F(0)=0$、$F(1)=1$，在构造中每个被去掉的三等分区间上为常数。求 $T_F(0,1)$ 与 $\int_0^1F'$，并判断 $F$ 是否绝对连续。

??? note "解答"
    **第一步（变差）**：$F$ 递增，故 $T_F(0,1)=F(1)-F(0)=1$。

    **第二步（导数）**：Cantor 集的补集是测度为 $1$ 的开集，$F$ 在其每个构成区间上为常数，故 $F'=0$ a.e.。

    **第三步（比较）**：$\int_0^1F'=0\ne1=F(1)-F(0)$，推论 2.1 的不等号可以严格；若 $F$ 绝对连续，定理 3.3 会给出 $1=\int_0^1F'$，矛盾，故 $F$ 不绝对连续。

    **第四步（结构）**：在定理 4.1 的分解中 $F_{ac}=0$、$F_{sc}=F$，且 $dF\perp m$。$\square$

!!! example "例 1.2（导数无界但有界变差）"
    设 $F(0)=0$，$F(x)=x^{3/2}\sin(1/x)$（$0<x\le1$）。证明 $F$ 绝对连续，求 $T_F(0,1)$，并说明「$F'$ 有界」不是有界变差的必要条件。

??? note "解答"
    **第一步（导数可积）**：在 $(0,1]$ 上 $F'=\frac32x^{1/2}\sin\frac1x-x^{-1/2}\cos\frac1x$，故 $|F'|\le\frac32x^{1/2}+x^{-1/2}\in L^1[0,1]$（因为 $\int_0^1x^{-1/2}dx=2$）。

    **第二步（绝对连续）**：对 $\eta>0$ 有 $F(x)-F(\eta)=\int_\eta^xF'$，令 $\eta\to0$ 并用控制收敛定理得 $F(x)=\int_0^xF'$；由定理 3.2，$F$ 绝对连续且 $F'$ 就是被积函数。

    **第三步（变差）**：由推论 3.1，$T_F(0,1)=\int_0^1|F'|<\infty$，故 $F\in BV[0,1]$。

    **第四步（无界性）**：在 $\cos(1/x)=1$ 的点附近 $|F'|\sim x^{-1/2}\to\infty$，故 $F'$ 无界；但有界变差只要求变差有限。$\square$

## 习题

1. 设 $f=\mathbf{1}_{[0,1]}$。证明 $x\ge1$ 时 $(Mf)(x)\ge\frac{1}{2x}$，从而 $Mf\notin L^1(\mathbb{R})$，并说明这不违反定理 1.1。
2. 证明 $F(x)=x\sin(1/x)$（$0<x\le1$，$F(0)=0$）连续但不是有界变差；再说明 $G(x)=x^{2}\sin(1/x)$ 是有界变差的。
3. 设 $E$ 是 Cantor 集。求 $\mathbf{1}_E$ 在 $[0,1]$ 上的 Lebesgue 点集的测度，并说明它与推论 1.1 的关系。

??? note "习题答案"
    **1.** 球 $(0,2x)$ 含 $x$ 且 $\int_{(0,2x)}f=1$，故 $(Mf)(x)\ge\frac{1}{2x}$，于是 $\int_{\mathbb{R}}Mf\ge\int_1^{\infty}\frac{dx}{2x}=\infty$。定理 1.1 只给出分布函数的界 $m(\{Mf>\alpha\})\le\frac{3}{\alpha}$，它不控制积分；$Mf$ 在层 $\alpha\to0$ 处「太胖」，所以弱型估计并不排除不可积。

    **2.** 取 $x_k=1/\big(\pi/2+2k\pi\big)$（此时 $\sin(1/x_k)=1$）与 $y_k=1/\big(3\pi/2+2k\pi\big)$（$\sin=-1$），则 $|F(x_k)-F(y_k)|=x_k+y_k\sim\frac{1}{\pi k}$，其和发散如调和级数，故变差无穷。对 $G$，$|G'|=|2x\sin\frac1x-\cos\frac1x|\le2x+1\le3$，由中值定理 $\sum_j|G(t_j)-G(t_{j-1})|\le3(b-a)$，故 $G\in BV[0,1]$。

    **3.** 因为 $m(E)=0$、$m(E^{c})=1$，由推论 1.1 几乎每个 $x$ 都满足 $m(E\cap B)/m(B)\to0$，即 $\mathbf{1}_E$ 在 $[0,1]$ 上的 Lebesgue 点集测度为 $1$。这说明 Lebesgue 点不需要落在函数连续的点上：$\mathbf{1}_E$ 在 $E$ 的每一点都不连续，却几乎处处是 Lebesgue 点。

## 相关页面

- [测度与积分](measure-integral.md)：Lebesgue 积分与三大收敛定理，本页的极大函数估计与 $\int f$ 都建立在它上面。
- [导数与连续](lebl-continuity-derivative.md)：连续、可微与中值定理的 $\varepsilon$-$\delta$ 语言，本页把「可微」放宽成「几乎处处可微」。
- [Riemann 积分](lebl-integral.md)：Riemann 框架下的不定积分与基本定理，本页指出它在 Lebesgue 框架下需要绝对连续才成立。
- [$L^p$ 空间与 Fourier 变换](lp-fourier.md)：恒同逼近（好的核）把本页的平均问题搬到卷积上，Lebesgue 点在 Fourier 反演中再次出场。
