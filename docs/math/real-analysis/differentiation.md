# 微分与积分

微积分基本定理说导数与积分互逆，但在 Lebesgue 框架下有两个问题：不定积分的导数何时等于被积函数，以及一个函数何时能写成不定积分。本页先用极大函数证明 Lebesgue 微分定理，再用有界变差、Jordan 分解与绝对连续刻画「能写成不定积分」的函数，最后用 Lebesgue 分解把一般有界变差函数拆成绝对连续、跳跃与奇异连续三部分。本页与[测度与积分](measure-integral.md) 使用同一批测度论工具，但只在微分侧展开；Riemann 框架的对照见 [Riemann 积分与重积分](../analysis/riemann-integral.md)。

!!! tip "前置与后续"
    - 前置：[测度与积分](measure-integral.md) 的积分、定理 3.1（单调收敛）、推论 3.1（Fatou）与定理 4.1（控制收敛），[连续与导数](lebl-continuity-derivative.md) 的导数定义与中值定理。
    - 后续：[L^p 空间与 Fourier 变换](lp-fourier.md) 的恒同逼近与 Fourier 反演；Riemann 框架下的对照见 [Riemann 积分与重积分](../analysis/riemann-integral.md)。
    
## 1. 极大函数与 Lebesgue 微分定理

设 $f\in L^1[a,b]$，$F(x)=\int_a^x f(y)\,dy$。差商 $(F(x+h)-F(x))/h$ 是 $f$ 在小区间上的平均值，所以 $F'=f$ 等价于「小尺度平均回到函数值」。逐点盯住这个极限很困难；先把所有尺度上的平均一起压住，得到极大函数，再用覆盖估计控制例外的点集。

!!! abstract "定义 1.1（Lebesgue 极大函数）"
    记 $m$ 为 $\mathbb R$ 上的 Lebesgue 测度，$\|f\|_1=\int_{\mathbb R}|f(y)|\,dy$，$L^1_{\mathrm{loc}}(\mathbb R)$ 表示在每个有界区间上可积的函数类。设 $f\in L^1_{\mathrm{loc}}(\mathbb R)$。对 $x\in\mathbb R$ 令
    
    $$(Mf)(x)=\sup_{I\ni x}\frac{1}{m(I)}\int_I|f(y)|\,dy,$$
    
    其中上确界对一切包含 $x$ 的非退化有限区间 $I$ 取。称 $Mf$ 为 $f$ 的 **Lebesgue 极大函数**（Lebesgue maximal function）；它只依赖 $|f|$。
    
!!! abstract "定理 1.1（极大函数的弱型估计）"
    设 $f\in L^1(\mathbb R)$。则对每个 $\alpha>0$，
    
    $$m\big(\{x\in\mathbb R:(Mf)(x)>\alpha\}\big)\le\frac{3}{\alpha}\|f\|_1,$$
    
    且 $m(\{x:(Mf)(x)=\infty\})=0$；从而 $Mf$ 几乎处处有限、可测。
    
??? note "证明"
    **要证**：弱型不等式与几乎处处有限。
    
    **已知**：定义 1.1；$f$ 的局部可积性；Lebesgue 测度的内正则性。
    
    **第一步（开性）**：若 $(Mf)(x)>\alpha$，取 $I\ni x$ 使 $\frac{1}{m(I)}\int_I|f(y)|\,dy>\alpha$。若 $x$ 是 $I$ 的内点，则 $I$ 内每点都有 $Mf>\alpha$；若 $x$ 是端点，把 $I$ 向 $x$ 的外侧稍作延伸，由局部可积性新增部分的积分趋于 $0$，故 $x$ 仍有邻域使 $Mf>\alpha$。因此 $\{Mf>\alpha\}$ 是开集，$Mf$ 下半连续因而可测。
    
    **第二步（紧集上的覆盖）**：取紧集 $K\subset\{Mf>\alpha\}$。对每个 $x\in K$ 取区间 $I_x\ni x$ 使 $\alpha m(I_x)<\int_{I_x}|f(y)|\,dy$；由紧性取有限子覆盖 $I_1,\dots,I_N$。按长度从大到小贪心选出两两不交的 $J_1,\dots,J_k$：每次取剩余区间中最长者，删去与它相交的所有区间。任一被删的 $I_j$ 与某个选中 $J_i$ 相交且 $m(I_j)\le m(J_i)$，故 $I_j\subset3J_i$（与 $J_i$ 同心、长度为 $3m(J_i)$ 的区间）。于是 $K\subset\bigcup_i3J_i$，且
    
    $$m(K)\le3\sum_{i=1}^k m(J_i)<\frac{3}{\alpha}\sum_{i=1}^k\int_{J_i}|f(y)|\,dy\le\frac{3}{\alpha}\|f\|_1.$$
    
    **第三步（取上确界）**：由内正则性，$m(\{Mf>\alpha\})=\sup_Km(K)\le\frac{3}{\alpha}\|f\|_1$。又 $\{Mf=\infty\}\subset\{Mf>n\}$ 对一切 $n$ 成立，令 $n\to\infty$ 得 $m(\{Mf=\infty\})=0$。
    
    **结论**：弱型估计成立，$Mf$ 几乎处处有限。$\square$
    
!!! abstract "定理 1.2（Lebesgue 微分定理）"
    设 $f\in L^1_{\mathrm{loc}}(\mathbb R)$。则对几乎每个 $x\in\mathbb R$，当含 $x$ 的区间 $I$ 满足 $m(I)\to0$ 时，
    
    $$\frac{1}{m(I)}\int_If(y)\,dy\to f(x).$$
    
    特别地，若 $F(x)=\int_a^xf(y)\,dy$，则 $F'(x)=f(x)$ 对几乎每个 $x\in(a,b)$ 成立。
    
??? note "证明"
    **要证**：使平均与 $f(x)$ 的差有正极限的点集测度为 $0$。
    
    **已知**：定理 1.1；紧支连续函数在 $L^1(\mathbb R)$ 中稠密；Chebyshev 不等式 $m(\{|g|>\alpha\})\le\|g\|_1/\alpha$。先设 $f\in L^1(\mathbb R)$；局部情形在给定紧区间上把 $f$ 截断即可。
    
    **第一步（连续情形）**：若 $g$ 有紧支且连续，则 $g$ 一致连续：对 $\varepsilon>0$ 取 $\delta>0$ 使 $|y-x|<\delta$ 时 $|g(y)-g(x)|<\varepsilon$。于是当 $I\ni x$ 且 $m(I)<\delta$ 时，$\big|\frac{1}{m(I)}\int_I g(y)\,dy-g(x)\big|\le\varepsilon$。
    
    **第二步（分解并用极大函数）**：取这样的 $g$ 使 $\|f-g\|_1<\varepsilon$，记 $h=f-g$。当 $I\ni x$ 且 $m(I)<\delta$ 时，
    
    $$\Big|\frac{1}{m(I)}\int_I f(y)\,dy-f(x)\Big|\le\frac{1}{m(I)}\int_I|h(y)|\,dy+|h(x)|+\varepsilon\le(Mh)(x)+|h(x)|+\varepsilon.$$
    
    **第三步（坏集估计）**：对 $\alpha>0$，若某点使上式左端的上极限大于 $2\alpha$，则 $(Mh)(x)>\alpha$ 或 $|h(x)|>\alpha$（取 $\varepsilon<\alpha$）。由定理 1.1 与 Chebyshev 不等式，这两个集合的测度分别至多为 $3\varepsilon/\alpha$ 与 $\varepsilon/\alpha$，故坏集测度不超过 $4\varepsilon/\alpha$。
    
    **第四步（令 $\varepsilon\to0$）**：$\varepsilon$ 任意，故对每个 $\alpha>0$ 坏集测度为 $0$。再对 $\alpha=1/n$ 取并，得平均的上极限与下极限几乎处处相等且等于 $f(x)$。对 $F$ 取 $h\to0^{\pm}$ 的区间即得 $F'=f$ a.e.。
    
    **结论**：Lebesgue 微分定理成立，从而不定积分的导数几乎处处等于被积函数。$\square$
    
把定理 1.2 用于示性函数 $\mathbf{1}_E$（$E\subset\mathbb R$ 可测）得：几乎每个 $x\in E$ 满足 $m(E\cap I)/m(I)\to1$，几乎每个 $x\notin E$ 满足 $m(E\cap I)/m(I)\to0$；前者称为 $E$ 的**密度点**（density point）。

## 2. 单调函数与有界变差函数

有界变差是「单调」的线性化，也是曲线可求长与求导问题的分析条件。单调函数几乎处处可微，而 Jordan 分解把有界变差函数写成两个单调函数之差；证明可微性的关键是把「导数大于某个数」的点集用区间覆盖，再利用单调性控制这些区间上的增量之和。

!!! abstract "定义 2.1（全变差与有界变差）"
    设 $F:[a,b]\to\mathbb R$，$\Delta:a=t_0<t_1<\cdots<t_N=b$ 是分割。称
    
    $$V_\Delta(F)=\sum_{j=1}^N|F(t_j)-F(t_{j-1})|$$
    
    为 $\Delta$ 上的变差和。令 $T_F(a,x)=\sup_\Delta V_\Delta(F)$（分割取 $[a,x]$ 的），称为 $F$ 在 $[a,x]$ 上的**全变差**（total variation）；若 $T_F(a,b)<\infty$，则称 $F$ **有界变差**（bounded variation），记作 $F\in BV[a,b]$。对实值 $F$，把正、负增量分别取上确界，得**正变差** $P_F(a,x)$ 与**负变差** $N_F(a,x)$。
    
!!! abstract "定理 2.1（Jordan 分解）"
    设 $F:[a,b]\to\mathbb R$。则 $F\in BV[a,b]$ 当且仅当 $F$ 是两个递增函数之差；更精确地，令 $F_1(x)=F(a)+P_F(a,x)$、$F_2(x)=N_F(a,x)$，则 $F_1,F_2$ 递增，且对每个 $x\in[a,b]$，
    
    $$F(x)-F(a)=P_F(a,x)-N_F(a,x),\qquad T_F(a,x)=P_F(a,x)+N_F(a,x).$$
    
??? note "证明"
    **要证**：两个恒等式，以及「两个递增函数之差必有界变差」。
    
    **已知**：定义 2.1；分割加细时变差和、正变差与负变差都不减；对任一分割，$\Delta_jF=F(t_j)-F(t_{j-1})$ 满足 $\sum_j|\Delta_jF|=P_\Delta+N_\Delta$ 与 $F(x)-F(a)=P_\Delta-N_\Delta$。
    
    **第一步（充分性）**：若 $F=F_1-F_2$ 且 $F_1,F_2$ 递增，则对 $[a,x]$ 的任一分割，
    
    $$\sum_j|\Delta_jF|\le\sum_j|\Delta_jF_1|+\sum_j|\Delta_jF_2|=F_1(x)-F_1(a)+F_2(x)-F_2(a),$$
    
    右端与分割无关，故 $F\in BV[a,x]$，特别 $F\in BV[a,b]$。
    
    **第二步（取上确界）**：以下设 $F\in BV[a,b]$，于是 $P_\Delta,N_\Delta\le V_\Delta\le T_F<\infty$。设 $P_\Delta=\sum_{\Delta_jF\ge0}\Delta_jF$、$N_\Delta=-\sum_{\Delta_jF<0}\Delta_jF$。则 $V_\Delta=P_\Delta+N_\Delta$ 且 $F(x)-F(a)=P_\Delta-N_\Delta$。对 $\varepsilon>0$ 取公共加细使 $P_\Delta>P_F-\varepsilon$、$N_\Delta>N_F-\varepsilon$，令 $\varepsilon\to0$ 得 $T_F(a,x)=P_F(a,x)+N_F(a,x)$ 与 $F(x)-F(a)=P_F(a,x)-N_F(a,x)$。
    
    **第三步（递增性与有界性）**：对 $y<x$，把 $[a,x]$ 的分割在 $y$ 处切开，正、负变差都按两段相加且非负，故 $P_F(a,\cdot)$、$N_F(a,\cdot)$ 递增。又 $0\le P_F,N_F\le T_F(a,b)<\infty$，于是 $F_1,F_2$ 递增有界，$F=F_1-F_2$。
    
    **结论**：Jordan 分解成立。$\square$
    
!!! abstract "引理 2.1（Vitali 覆盖引理）"
    设 $E\subset\mathbb R$ 可测有界，且对每个 $x\in E$ 与每个 $\eta>0$，存在含 $x$ 的区间 $I$ 满足 $0<m(I)<\eta$。则对每个 $\varepsilon>0$，存在有限个两两不交的这样的区间 $I_1,\dots,I_N$，使
    
    $$m\Big(E\setminus\bigcup_{k=1}^NI_k\Big)<\varepsilon.$$
    
??? note "证明"
    **要证**：从细覆盖中抽出有限个不交区间，覆盖 $E$ 至多差 $\varepsilon$。
    
    **已知**：Lebesgue 测度的外正则性与可数可加性；$E$ 有界。对区间 $J$，记 $5J$ 为与 $J$ 同心、长度为 $5|J|$ 的区间。
    
    **第一步（选开集与贪心）**：取开集 $U\supset E$ 使 $m(U)<m(E)+\varepsilon$，并要求所选区间都含于 $U$（由细性可做到）。递归地从覆盖中选取两两不交的闭区间 $I_1,I_2,\dots$，使
    
    $$|I_{k+1}|>\frac12\sup\{|I|:I\subset U,\ I\cap(I_1\cup\cdots\cup I_k)=\varnothing\}.$$
    
    若某步后余下的上确界为 $0$，则过程停止；否则因 $I_k$ 两两不交且含于 $U$，有 $\sum|I_k|\le m(U)<\infty$，故余下上确界趋于 $0$。
    
    **第二步（余集估计）**：若 $x\in E\setminus\bigcup_{k\le n}I_k$，则 $x$ 与有限并 $I_1\cup\cdots\cup I_n$ 有正距离，细覆盖中存在与这些区间不交的区间。这样的区间若不与任何 $I_k$ 相交，就会在每一步都是候选而长度趋于 $0$，与细性矛盾；故它与某个 $I_k$（$k>n$）相交。取首个这样的 $k$，则在 $I_k$ 被选前该区间是候选，长度不超过 $2|I_k|$，于是含于 $5I_k$。因此
    
    $$E\setminus\bigcup_{k\le n}I_k\subset\bigcup_{k>n}5I_k,\qquad m\Big(E\setminus\bigcup_{k\le n}I_k\Big)\le5\sum_{k>n}|I_k|\to0.$$
    
    取 $n$ 使尾和小于 $\varepsilon/5$，即得结论。
    
    **结论**：细覆盖中存在有限个不交区间覆盖 $E$ 至多差 $\varepsilon$。$\square$
    
!!! abstract "定理 2.2（单调函数的可微性）"
    设 $F:[a,b]\to\mathbb R$ 递增。则 $F'(x)$ 对几乎每个 $x\in(a,b)$ 存在且有限，$F'\ge0$ 可测，且
    
    $$\int_a^bF'(x)\,dx\le F(b)-F(a).$$
    
??? note "证明"
    **要证**：四个 Dini 导数几乎处处相等且有限，以及积分不等式。
    
    **已知**：引理 2.1；Fatou 引理（[测度与积分](measure-integral.md) 的推论 3.1）；单调性；Dini 导数是差商列的上、下极限，故可测。记
    
    $$D^+F(x)=\limsup_{h\downarrow0}\frac{F(x+h)-F(x)}h,\quad D_+F(x)=\liminf_{h\downarrow0}\frac{F(x+h)-F(x)}h,$$
    
    $$D^-F(x)=\limsup_{h\downarrow0}\frac{F(x)-F(x-h)}h,\quad D_-F(x)=\liminf_{h\downarrow0}\frac{F(x)-F(x-h)}h.$$
    
    **第一步（$D^+F\le D_-F$ a.e.）**：取有理数 $r>s>0$，令 $E=\{x\in(a,b):D^+F(x)>r>s>D_-F(x)\}$。对 $\varepsilon>0$ 取开集 $U\supset E$ 使 $m(U)<m(E)+\varepsilon$。由 $D_-F<s$，对每个 $x\in E$ 有任意小的 $h>0$ 使 $[x-h,x]\subset U$、$F(x)-F(x-h)<sh$。由引理 2.1 抽出有限个不交区间 $I_1,\dots,I_N$，它们覆盖 $E$ 中一个子集 $A$ 且 $m(E\setminus A)<\varepsilon$；不妨设 $A$ 含于这些区间的内部。于是
    
    $$\sum_{n=1}^N\big(F(b_n)-F(a_n)\big)<s\sum_{n=1}^N(b_n-a_n)<s\,m(U)<s(m(E)+\varepsilon).$$
    
    对每个 $y\in A$，由 $D^+F(y)>r$ 取小区间 $[y,y+k]\subset I_n$ 使 $F(y+k)-F(y)>rk$。再用引理 2.1 抽出有限个不交的 $J_1,\dots,J_M$ 覆盖 $A$ 中一个子集 $B$ 且 $m(A\setminus B)<\varepsilon$。由 $F$ 递增与 $J_m\subset I_n$，
    
    $$r\sum_{m=1}^M|J_m|<\sum_{m=1}^M\big(F(y_m+k_m)-F(y_m)\big)\le\sum_{n=1}^N\big(F(b_n)-F(a_n)\big)<s(m(E)+\varepsilon).$$
    
    又 $m(B)\le\sum|J_m|$ 且 $m(B)>m(E)-2\varepsilon$，故 $r(m(E)-2\varepsilon)<s(m(E)+\varepsilon)$；令 $\varepsilon\to0$ 得 $rm(E)\le sm(E)$，由 $r>s$ 得 $m(E)=0$。
    
    **第二步（四个 Dini 导数相等且有限）**：把第一步用于递增函数 $x\mapsto-F(-x)$（定义在 $[-b,-a]$ 上），得 $D^-F\le D_+F$ a.e.。结合 $D_+F\le D^+F$、$D_-F\le D^-F$ 与第一步的 $D^+F\le D_-F$，四个 Dini 导数几乎处处相等。为证有限，对 $\gamma>0$ 用同样的覆盖估计于 $\{D^+F>\gamma\}$：取右区间使增量 $>\gamma h$，得 $m(\{D^+F>\gamma\})\le(F(b)-F(a))/\gamma$，令 $\gamma\to\infty$ 得 $D^+F<\infty$ a.e.。故 $F'$ 几乎处处存在且有限，$F'\ge0$。
    
    **第三步（积分不等式）**：把 $F$ 延拓为 $F(x)=F(b)$（$x\ge b$），令 $G_n(x)=n\big(F(x+1/n)-F(x)\big)\ge0$。由第二步 $G_n\to F'$ a.e.，Fatou 引理给出
    
    $$\int_a^bF'(x)\,dx\le\liminf_{n\to\infty}\int_a^bG_n(x)\,dx.$$
    
    而
    
    $$\int_a^bG_n(x)\,dx=n\int_b^{b+1/n}F(y)\,dy-n\int_a^{a+1/n}F(y)\,dy\le F(b)-F(a).$$
    
    **结论**：$F'$ 几乎处处存在、有限、非负，且 $\int_a^bF'(x)\,dx\le F(b)-F(a)$。$\square$
    
对有界变差 $F$，把定理 2.1 的 Jordan 分解代入定理 2.2，得 $F'$ 几乎处处存在、$F'\in L^1[a,b]$ 且 $\int_a^b|F'(x)|\,dx\le T_F(a,b)$；这个不等式一般严格（例 1）。

## 3. 绝对连续与微积分基本定理

定理 2.2 只给出 $\int_a^bF'(x)\,dx\le F(b)-F(a)$，等号未必成立：Cantor 函数连续递增、导数几乎处处为零，增量却为 $1$。要让增量完全由导数的积分决定，需要排除增量集中在零测集上的情形；这正是绝对连续。

!!! abstract "定义 3.1（绝对连续）"
    设 $F:[a,b]\to\mathbb R$。若对每个 $\varepsilon>0$ 存在 $\delta>0$，使得对 $[a,b]$ 中任意有限个两两不交的区间 $(a_k,b_k)$（$k=1,\dots,N$），只要
    
    $$\sum_{k=1}^N(b_k-a_k)<\delta,$$
    
    就有
    
    $$\sum_{k=1}^N|F(b_k)-F(a_k)|<\varepsilon,$$
    
    则称 $F$ 在 $[a,b]$ 上**绝对连续**（absolutely continuous）。
    
!!! abstract "定理 3.1（绝对连续函数的性质）"
    设 $F$ 在 $[a,b]$ 上绝对连续。则 $F$ 一致连续、属于 $BV[a,b]$，且 $F'$ 几乎处处存在、$F'\in L^1[a,b]$。
    
??? note "证明"
    **要证**：一致连续、有界变差，以及导数可积。
    
    **已知**：定义 3.1；定理 2.1、定理 2.2 及其后的注；Jordan 分解。
    
    **第一步（一致连续）**：对 $\varepsilon>0$ 取定义 3.1 中的 $\delta$；单个区间给出一致连续性。
    
    **第二步（有界变差）**：取 $\varepsilon=1$ 对应的 $\delta$，选 $N$ 使 $(b-a)/N<\delta$，把 $[a,b]$ 等分为 $N$ 段。每段上任意分割的区间总长小于 $\delta$，故该段上的变差和小于 $1$；于是 $T_F(a,b)\le N<\infty$。
    
    **第三步（导数可积）**：由定理 2.1 写 $F=F_1-F_2$，$F_1,F_2$ 递增；由定理 2.2 后的注，$F'$ 几乎处处存在且 $\int_a^b|F'(x)|\,dx\le T_F(a,b)<\infty$。
    
    **结论**：绝对连续蕴含一致连续与有界变差，其导数属于 $L^1$。$\square$
    
!!! abstract "定理 3.2（Lebesgue 微积分基本定理）"
    设 $f\in L^1[a,b]$，$F(x)=\int_a^xf(y)\,dy$。则 $F$ 绝对连续，且 $F'(x)=f(x)$ 对几乎每个 $x\in(a,b)$ 成立。反之，若 $F$ 在 $[a,b]$ 上绝对连续，则 $F'\in L^1[a,b]$，且
    
    $$F(x)-F(a)=\int_a^xF'(y)\,dy\qquad(a\le x\le b).$$
    
??? note "证明"
    **要证**：两个方向：积分函数的绝对连续性与求导，以及绝对连续函数的积分表示。
    
    **已知**：定义 3.1；定理 1.2；定理 3.1；引理 2.1；积分关于测度的绝对连续性（由 [测度与积分](measure-integral.md) 的定理 4.1 的控制收敛定理得到）。
    
    **第一步（积分函数绝对连续）**：对 $\varepsilon>0$，取 $\delta>0$ 使 $m(E)<\delta$ 时 $\int_E|f(x)|\,dx<\varepsilon$。若 $(a_k,b_k)$ 两两不交且 $\sum(b_k-a_k)<\delta$，令 $E=\bigcup_k(a_k,b_k)$，则
    
    $$\sum_k|F(b_k)-F(a_k)|\le\sum_k\int_{(a_k,b_k)}|f(x)|\,dx=\int_E|f(x)|\,dx<\varepsilon.$$
    
    故 $F$ 绝对连续。
    
    **第二步（求导）**：对 $h>0$，$(F(x+h)-F(x))/h$ 是 $f$ 在 $[x,x+h]$ 上的平均；对 $h<0$ 同理。由定理 1.2，当 $h\to0$ 时该平均几乎处处趋于 $f(x)$，故 $F'=f$ a.e.。
    
    **第三步（剥去积分部分）**：设 $F$ 绝对连续。由定理 3.1，$F'$ 几乎处处存在且 $F'\in L^1$。令 $G(x)=\int_a^xF'(y)\,dy$。由第一步，$G$ 绝对连续且 $G'=F'$ a.e.。则 $H=F-G$ 绝对连续且 $H'=0$ a.e.。下面证 $H$ 为常数。
    
    固定 $c\in(a,b]$ 与 $\varepsilon>0$，取定义 3.1 中的 $\delta$。令 $E=\{x\in(a,c):H'(x)=0\}$，则 $m((a,c)\setminus E)=0$。对每个 $x\in E$ 取以 $x$ 为中心的小区间 $I\ni x$ 使 $|H(y)-H(x)|\le\varepsilon|y-x|$ 对 $y\in I$ 成立；由引理 2.1 得有限个不交区间 $I_1,\dots,I_N$ 覆盖 $E$ 至多差一个测度小于 $\delta$ 的集合。由于 $m(E)=c-a$，这些区间的补集总长小于 $\delta$。在每个 $I_k$ 上，$|H(v_k)-H(u_k)|\le\varepsilon|I_k|$；在补集上，由绝对连续的定义，变差之和小于 $\varepsilon$。于是
    
    $$|H(c)-H(a)|\le\varepsilon(c-a)+\varepsilon.$$
    
    令 $\varepsilon\to0$ 得 $H(c)=H(a)$；由 $c$ 任意，$H$ 为常数。因此 $F(x)-F(a)=G(x)=\int_a^xF'(y)\,dy$。
    
    **结论**：两个方向的结论都成立；特别地，$F$ 绝对连续当且仅当存在 $f\in L^1[a,b]$ 使 $F(x)=F(a)+\int_a^x f(y)\,dy$。$\square$
    
绝对连续函数一定连续且有界变差（定理 3.1）；反之，Cantor 函数连续且有界变差但不绝对连续，$x\sin(1/x)$ 连续但不有界变差。单调函数是特殊的有界变差函数，但可以有跳跃。

## 4. 奇异部分与 Lebesgue 分解

定理 3.2 中的绝对连续条件不能减弱：Cantor–Lebesgue 函数连续递增、导数几乎处处为零，却有 $F(1)-F(0)=1$；它的增量集中在 Cantor 零测集上，这就是奇异。对递增 $F$，记 $dF$ 为满足 $dF((s,t])=F(t)-F(s)$ 的 Lebesgue–Stieltjes 测度。一般的有界变差函数恰好由绝对连续部分、跳跃部分与连续奇异部分组成。

!!! abstract "定义 4.1（相互奇异与绝对连续测度）"
    设 $\mu$ 为 $\mathbb R$ 上的有限 Borel 测度。若存在 Borel 集 $A$ 使 $m(A)=0$ 且 $\mu(A^c)=0$，则称 $\mu$ 关于 $m$ **奇异**，记作 $\mu\perp m$；若对每个 Borel 集 $E$，$m(E)=0$ 蕴含 $\mu(E)=0$，则称 $\mu$ 关于 $m$ **绝对连续**，记作 $\mu\ll m$。
    
!!! abstract "定理 4.1（Lebesgue 分解）"
    设 $F:[a,b]\to\mathbb R$ 递增。则
    
    $$F(x)=F(a)+F_{ac}(x)+F_{sc}(x)+F_j(x),\qquad a\le x\le b,$$
    
    其中：$F_{ac}(x)=\int_a^xF'(y)\,dy$ 绝对连续；记 $F(x^\pm)$ 为左右极限；$F_j$ 是跳跃函数，跳跃点集 $D=\{x_n\}$ 至多可数，跃度 $a_n=F(x_n^+)-F(x_n^-)\ge0$，$F_j(x)=\sum_{x_n\le x}a_n$；$F_{sc}$ 连续递增且 $F_{sc}'=0$ a.e.。分解唯一，并且
    
    $$dF_{ac}=F'\,dx\ll m,\qquad dF_{sc}+dF_j\perp m.$$
    
??? note "证明"
    **要证**：存在性与唯一性。
    
    **已知**：定理 2.2 及 Jordan 分解；定理 3.2；定理 3.2 证明第三步中「绝对连续且导数几乎处处为零的函数为常数」；递增函数的不连续点至多可数。
    
    **第一步（去掉绝对连续部分）**：令 $F_{ac}(x)=\int_a^xF'(y)\,dy$。由定理 3.2，$F_{ac}$ 绝对连续且 $F_{ac}'=F'$ a.e.。令 $H=F-F_{ac}-F(a)$，则 $H$ 递增（对 $y>x$，由定理 2.2 用于 $[x,y]$ 得 $\int_x^yF'(t)\,dt\le F(y)-F(x)$），$H(a)=0$，且 $H'=F'-F'=0$ a.e.。
    
    **第二步（取出跳跃部分）**：$H$ 的不连续点集 $D$ 至多可数，记为 $\{x_n\}$；因 $F_{ac}$ 连续，$H$ 与 $F$ 的跳跃相同。令 $a_n=H(x_n^+)-H(x_n^-)\ge0$，$F_j(x)=\sum_{x_n\le x}a_n$。因为 $\sum a_n\le H(b)-H(a)<\infty$，$F_j$ 递增且一致收敛；它在 $D$ 上以跃度 $a_n$ 跳跃、在 $D^c$ 上连续，且 $F_j'=0$ a.e.。于是 $F_{sc}=H-F_j$ 连续递增（$F_j$ 取走了 $H$ 的全部跳跃）且 $F_{sc}'=0$ a.e.。
    
    **第三步（奇异部分）**：对 $F_{sc}$ 的 Stieltjes 测度 $dF_{sc}$，由测度形式的 Lebesgue 微分定理（标准结果：有限 Borel 测度的密度几乎处处存在），$F_{sc}'=0$ a.e. 给出 $dF_{sc}\perp m$。$F_j$ 的跳跃点为可数集 $D$，$m(D)=0$ 且 $dF_j$ 是 $D$ 上的点质量之和，故 $dF_j\perp m$。又 $F_{ac}'=F'$ 给出 $dF_{ac}=F'\,dx\ll m$。
    
    **第四步（唯一性）**：$F_{ac}$ 由 $F'$ 唯一决定；$F_{ac}$ 与 $F_{sc}$ 连续，故 $F$ 的跳跃全在 $F_j$ 中，$F_j$ 由 $F$ 唯一决定；余项即 $F_{sc}$。分解唯一。
    
    **结论**：递增函数的增量按绝对连续、连续奇异、跳跃三块分配，$F'$ 只看见绝对连续部分。$\square$
    
对一般 $F\in BV$，把定理 4.1 用于 Jordan 分解的两项再相减，得 $dF=dF_{ac}+dF_s$，其中 $dF_{ac}=F'\,dx\ll m$、$dF_s\perp m$。

## 例题

!!! example "例 1（Cantor–Lebesgue 函数：导数几乎处处为零，全变差为 1）"
    设 $F$ 是 Cantor–Lebesgue 函数：$F$ 在 $[0,1]$ 上连续递增，$F(0)=0$、$F(1)=1$，且在构造中每次去掉的三等分开区间上为常数。求 $T_F(0,1)$ 与 $\int_0^1F'(x)\,dx$，并判断 $F$ 是否绝对连续。
    
??? note "解答"
    **目标**：计算全变差与导数积分，判断绝对连续性。
    
    **第一步（变差）**：$F$ 递增，故 $T_F(0,1)=F(1)-F(0)=1$。
    
    **第二步（导数）**：Cantor 集测度为 $0$，它的补集是这些去掉的开区间之并；$F$ 在每个构成区间上为常数，故 $F'=0$ a.e.，从而 $\int_0^1F'(x)\,dx=0$。
    
    **第三步（比较）**：若 $F$ 绝对连续，定理 3.2 会给出 $F(1)-F(0)=\int_0^1F'(x)\,dx$，即 $1=0$，矛盾，故 $F$ 不绝对连续。同时 $1=T_F(0,1)>\int_0^1F'(x)\,dx=0$，说明定理 2.2 的不等号可以严格。
    
    **结论**：$T_F(0,1)=1$、$\int_0^1F'(x)\,dx=0$，$F$ 不绝对连续；在定理 4.1 中 $F_{ac}=0$，全部增量属于奇异部分。$\square$
    
!!! example "例 2（导数无界但有界变差）"
    设 $F(0)=0$，$F(x)=x^{3/2}\sin(1/x)$（$0<x\le1$）。证明 $F$ 绝对连续，并说明 $F'$ 无界不违背有界变差。
    
??? note "解答"
    **目标**：验证绝对连续性与有界变差，并观察导数无界。
    
    **第一步（导数可积）**：在 $(0,1]$ 上
    
    $$F'(x)=\frac32x^{1/2}\sin\frac1x-x^{-1/2}\cos\frac1x,$$
    
    故 $|F'|\le\frac32x^{1/2}+x^{-1/2}\in L^1[0,1]$（因为 $\int_0^1x^{-1/2}\,dx=2$）。又 $|F(x)|\le x^{3/2}\to0$，故 $F$ 在 $0$ 连续。
    
    **第二步（绝对连续）**：对 $0<\eta<x$，$F(x)-F(\eta)=\int_\eta^xF'(t)\,dt$；令 $\eta\downarrow0$，由控制收敛（$|F'|$ 可积）得 $F(x)=\int_0^xF'(t)\,dt$。由定理 3.2，$F$ 绝对连续。
    
    **第三步（有界变差与无界导数）**：由定理 3.1，$F\in BV[0,1]$；但 $\cos(1/x)=1$ 的点附近 $|F'|\sim x^{-1/2}\to\infty$，故 $F'$ 无界。有界变差只要求 $T_F(0,1)<\infty$，不要求 $F'$ 有界。
    
    **结论**：$F$ 绝对连续、有界变差，但 $F'$ 无界。$\square$
    
## 习题

1. 设 $f=\mathbf{1}_{[0,1]}$。证明对 $x\ge1$ 有 $(Mf)(x)\ge\frac{1}{2x}$，从而 $Mf\notin L^1(\mathbb R)$，并说明这与定理 1.1 不矛盾。
2. 证明 $F(x)=x\sin(1/x)$（$0<x\le1$，$F(0)=0$）连续但不是有界变差，而 $G(x)=x^2\sin(1/x)$（$G(0)=0$）是有界变差的。

??? note "习题答案"
    **1.** 区间 $(0,2x)$ 含 $x$ 且 $\int_{(0,2x)}f(y)\,dy=1$，故 $(Mf)(x)\ge\frac{1}{2x}$，于是 $\int_{\mathbb R}Mf(x)\,dx\ge\int_1^\infty\frac{dx}{2x}=\infty$。定理 1.1 只控制分布函数 $m(\{Mf>\alpha\})\le\frac3\alpha$，不控制积分；$Mf$ 可以在 $\alpha\to0$ 的层上很胖，弱型估计并不排除它不可积。
    
    **2.** 取 $x_k=1/(\pi/2+2k\pi)$ 与 $y_k=1/(3\pi/2+2k\pi)$，则 $F(x_k)=x_k$、$F(y_k)=-y_k$，故 $F(x_k)-F(y_k)=x_k+y_k\sim\frac{1}{\pi k}$，其和发散，变差无穷。对 $G$，在 $(0,1]$ 上 $|G'(x)|=|2x\sin(1/x)-\cos(1/x)|\le2x+1\le3$，由中值定理与 $G$ 在 $0$ 的连续性，$\sum_j|G(t_j)-G(t_{j-1})|\le3$，故 $T_G(0,1)\le3$。
    
## 相关页面

- [测度与积分](measure-integral.md)：本页用该页的定理 3.1（单调收敛）、推论 3.1（Fatou）与定理 4.1（控制收敛）；测度论的完整路线在该页。
- [连续与导数](lebl-continuity-derivative.md)：连续、可微与中值定理的 $\varepsilon$-$\delta$ 语言；本页把「处处可微」放宽为「几乎处处可微」。
- [L^p 空间与 Fourier 变换](lp-fourier.md)：用本页的 Lebesgue 点与平均收敛证明恒同逼近与 Fourier 反演。
- [Riemann 积分](lebl-integral.md)：Riemann 框架下的 Darboux 和、可积性与微积分基本定理；本页说明 Lebesgue 框架下的基本定理需要绝对连续。
- [Riemann 积分与重积分](../analysis/riemann-integral.md)：多元 Riemann 积分、Jordan 测度与 Fubini 定理的对照；本页的测度论路线多出了可数覆盖与零测集。
