# 母函数、特征函数与极限定理

分布是无穷维的信息，逐项比较几乎不可能；母函数与特征函数把它「打包」成一个函数，使独立和变成乘积、首达时间与灭绝问题变成函数方程。本页建立这两类变换的运算规则与反转定理，用它们解更新方程，并据此证明大数律与中心极限定理。前置是级数、Fourier 变换与独立性的基本性质。

!!! tip "前置与后续"
    - 前置：[随机过程引论](basics.md)的分布函数与独立增量；[随机游走与分支过程](random-walk.md)已用母函数求首达时间与灭绝概率。
    - 后续：[Poisson 过程](poisson.md)是唯一无记忆的更新过程；[平稳过程](stationary.md)的特征函数就是谱密度；[Markov 链](markov-chain.md)的极限定理与[鞅过程](martingale.md)的收敛定理都以本页为工具。

## 1. 概率母函数

!!! abstract "定义 1.1（母函数与概率母函数）"
    设 $a=(a_0,a_1,\dots)$ 为实数列，称 $G_a(s)=\sum_{n\ge0}a_ns^n$（在其收敛处）为它的**母函数**（generating function）。若 $X$ 取值于非负整数、$p_k=\Pr\{X=k\}$，则
    
    $$G_X(s)=\mathbb{E}s^X=\sum_{k\ge0}p_ks^k,\qquad 0\le s\le1,$$
    
    称为 $X$ 的**概率母函数**（probability generating function）。

母函数之所以好用，是因为「独立随机变量相加」在它这里变成「函数相乘」，而卷积在计算上是出名的麻烦。

!!! abstract "定理 1.1（唯一性、矩与卷积）"
    设 $G=G_X$、$\mathbb{E}X^2<\infty$。则 (i) $p_k=G^{(k)}(0)/k!$，故 $G$ 与分布一一对应；(ii) $G(1)=1$、$\lim_{s\uparrow1}G'(s)=\mathbb{E}X$、$\lim_{s\uparrow1}G''(s)=\mathbb{E}[X(X-1)]$，故 $\operatorname{Var}X=G''(1)+G'(1)-[G'(1)]^2$；(iii) 若 $X,Y$ 独立，则 $G_{X+Y}=G_XG_Y$。

??? note "证明"
    **要证**：(i)(ii)(iii) 三条。
    
    **已知**：幂级数在收敛半径内可逐项求导；各项非负，故 $s\uparrow1$ 时求和与取极限可交换（单调收敛定理）。
    
    **第一步（系数由导数决定）**：逐项求导 $k$ 次得 $G^{(k)}(s)=\sum_{j\ge k}j(j-1)\cdots(j-k+1)p_js^{j-k}$，令 $s=0$ 只剩 $j=k$ 一项，即 $G^{(k)}(0)=k!p_k$，故分布由 $G$ 唯一确定。
    
    **第二步（矩）**：$G'(s)=\sum_jjp_js^{j-1}\uparrow\sum_jjp_j=\mathbb{E}X$，$G''(1^-)=\mathbb{E}[X(X-1)]$，再由 $\operatorname{Var}X=\mathbb{E}X^2-(\mathbb{E}X)^2$ 与 $\mathbb{E}X^2=G''(1)+G'(1)$ 即得。
    
    **第三步（卷积）**：由独立性 $\mathbb{E}s^{X+Y}=\mathbb{E}s^X\cdot\mathbb{E}s^Y$；写成系数即 $\sum_n\bigl(\sum_{k=0}^np_kq_{n-k}\bigr)s^n=G_X(s)G_Y(s)$。$\square$

## 2. 特征函数与反转公式

!!! abstract "定义 2.1（特征函数）"
    对随机变量 $X$，称
    
    $$\varphi_X(t)=\mathbb{E}\mathrm{e}^{itX}=\mathbb{E}\cos(tX)+i\,\mathbb{E}\sin(tX),\qquad t\in\mathbb{R}$$
    
    为 $X$ 的**特征函数**（characteristic function）。它是分布的 Fourier 变换：对非负整值变量，它就是母函数在 $s=\mathrm{e}^{it}$ 处的取值；对一般变量它仍然有定义，且 $|\varphi_X(t)|\le1$。

!!! abstract "定理 2.1（特征函数的性质）"
    (i) $\varphi(0)=1$，且 $\varphi$ 在 $\mathbb{R}$ 上一致连续；(ii) 若 $X,Y$ 独立，则 $\varphi_{X+Y}=\varphi_X\varphi_Y$；(iii) 若 $\mathbb{E}X^2<\infty$，则当 $t\to0$ 时
    
    $$\varphi(t)=1+it\,\mathbb{E}X-\frac{t^2}{2}\mathbb{E}X^2+o(t^2).$$

??? note "证明"
    **要证**：(i)(ii)(iii)。
    
    **已知**：控制收敛定理；在积分号下求导的条件（$\mathbb{E}X^2<\infty$）；Taylor 展开 $\mathrm{e}^{iu}=1+iu-\frac{u^2}{2}+R(u)$，其中 $|R(u)|\le Cu^2$ 且 $R(u)/u^2\to0$。
    
    **第一步（一致连续）**：$|\varphi(t+h)-\varphi(t)|\le\mathbb{E}|\mathrm{e}^{i(t+h)X}-\mathrm{e}^{itX}|=\mathbb{E}|\mathrm{e}^{ihX}-1|$。右端与 $t$ 无关，且 $h\to0$ 时被积函数逐点趋于 $0$、又被常数 $2$ 控制，故由控制收敛定理趋于 $0$，这正是「对 $t$ 一致」。
    
    **第二步（独立和）**：$\mathbb{E}\mathrm{e}^{it(X+Y)}=\mathbb{E}[\mathrm{e}^{itX}\mathrm{e}^{itY}]=\varphi_X(t)\varphi_Y(t)$，末一步用独立性。
    
    **第三步（二阶展开）**：由 Taylor 展开，$\varphi(t)=\mathbb{E}\bigl[1+itX-\frac{t^2X^2}{2}+R(tX)\bigr]$；因 $|R(tX)|\le Ct^2X^2$ 且 $R(tX)/t^2\to0$，由控制收敛定理 $\mathbb{E}R(tX)=o(t^2)$，代入即得。$\square$

!!! abstract "定理 2.2（反转公式与唯一性）"
    设 $X$ 的分布函数为 $F$、特征函数为 $\varphi$。若 $a<b$ 都是 $F$ 的连续点，则
    
    $$F(b)-F(a)=\lim_{N\to\infty}\frac{1}{2\pi}\int_{-N}^{N}\frac{\mathrm{e}^{-ita}-\mathrm{e}^{-itb}}{it}\,\varphi(t)\,\mathrm{d}t ;$$
    
    因此 $\varphi$ 唯一决定分布。若还有 $\int_{\mathbb{R}}|\varphi(t)|\mathrm{d}t<\infty$，则 $X$ 有连续密度 $f(x)=\frac{1}{2\pi}\int_{\mathbb{R}}\mathrm{e}^{-itx}\varphi(t)\mathrm{d}t$。

??? note "证明"
    **要证**：反转公式、唯一性与密度公式。
    
    **已知**：$\frac{\mathrm{e}^{-ita}-\mathrm{e}^{-itb}}{it}=\int_a^b\mathrm{e}^{-itx}\mathrm{d}x$；Fubini 定理；Dirichlet 积分 $\frac1\pi\int_0^\infty\frac{\sin u}{u}\mathrm{d}u=\frac12$，且 $\frac1\pi\int_0^N\frac{\sin u}{u}\mathrm{d}u$ 对 $N$ 与自变量一致有界。
    
    **第一步（化为核的积分）**：由已知并交换积分次序，
    
    $$\frac{1}{2\pi}\int_{-N}^{N}\frac{\mathrm{e}^{-ita}-\mathrm{e}^{-itb}}{it}\varphi(t)\mathrm{d}t=\int_{\mathbb{R}}K_N(x)\,\mathrm{d}F(x),\quad K_N(x)=\frac1\pi\int_a^b\frac{\sin N(x-y)}{x-y}\mathrm{d}y .$$
    
    **第二步（核的极限与一致有界）**：作替换 $u=N(x-y)$，由 Dirichlet 积分得 $K_N(x)\to\mathbf 1_{(a,b)}(x)+\frac12\mathbf 1_{\{a,b\}}(x)$；又 $|K_N(x)|\le\frac1\pi\int_{\mathbb{R}}\bigl|\frac{\sin u}{u}\bigr|\mathrm{d}u=:C$，与 $N,x$ 无关。
    
    **第三步（控制收敛）**：由第二步与 $a,b$ 的连续性，$\int K_N\mathrm{d}F\to F(b)-F(a)$，反转公式得证。它对每对连续点成立，故 $F$ 被 $\varphi$ 唯一决定。
    
    **第四步（密度）**：若 $\int|\varphi|<\infty$，则 $f(x)=\frac{1}{2\pi}\int\mathrm{e}^{-itx}\varphi(t)\mathrm{d}t$ 由控制收敛定理连续，且 $\int_a^bf=F(b)-F(a)$ 对一切 $a<b$ 成立，故 $f$ 就是 $X$ 的密度。$\square$

!!! abstract "定理 2.3（连续性定理）"
    设 $X_n,X$ 的分布函数为 $F_n,F$、特征函数为 $\varphi_n,\varphi$。(a) 若 $F_n\Rightarrow F$（在 $F$ 的连续点收敛），则 $\varphi_n(t)\to\varphi(t)$ 对每个 $t$ 成立；(b) 若 $\varphi_n(t)\to\varphi(t)$ 对每个 $t$ 成立且 $\varphi$ 在 $0$ 处连续，则 $\varphi$ 是某分布的特征函数，且 $F_n\Rightarrow F$。

??? note "证明"
    **要证**：(a) 与 (b)。
    
    **已知**：定理 2.2（唯一性）；不等式 $\Pr\{|X|\ge2/u\}\le\frac1u\int_{-u}^{u}\bigl(1-\operatorname{Re}\varphi_X(t)\bigr)\mathrm{d}t$，其证明为：当 $|X|\ge2/u$ 时 $\frac1u\int_{-u}^{u}(1-\cos tX)\mathrm{d}t=2-\frac{2\sin(uX)}{uX}\ge1$，取期望即得；分布函数列有弱收敛子列（Helly 选择定理）。
    
    **第一步（(a)）**：把 $\mathrm{e}^{itx}$ 按 $|x|\le M$ 与 $|x|>M$ 分段，取 $\pm M$ 为 $F$ 的连续点。则第一段由 $F_n\Rightarrow F$ 给出 $\varphi_n\to\varphi$ 中的主项，第二段被 $2\Pr\{|X_n|>M\}+2\Pr\{|X|>M\}$ 控制，由弱收敛它随 $M\to\infty$ 一致趋于 $0$。故 $\varphi_n(t)\to\varphi(t)$。
    
    **第二步（紧性）**：先固定 $u$，由 $\varphi_n\to\varphi$ 逐点与控制收敛定理得 $\frac1u\int_{-u}^{u}(1-\operatorname{Re}\varphi_n)\to\frac1u\int_{-u}^{u}(1-\operatorname{Re}\varphi)$；再缩小 $u$（对有限个剩余的 $n$ 用同样办法）。由 $\varphi$ 在 $0$ 连续得 $u$ 足够小时 $\sup_n\frac1u\int_{-u}^{u}(1-\operatorname{Re}\varphi_n)\to0$，于是由已知不等式得 $\sup_n\Pr\{|X_n|\ge2/u\}\to0$：$\{F_n\}$ 是紧的。
    
    **第三步（子列极限唯一）**：任取子列，由 Helly 选择定理有进一步子列 $F_{n_k}\Rightarrow G$；由第一步 $\varphi_{n_k}\to\varphi_G$，而假设给出 $\varphi_{n_k}\to\varphi$，故 $\varphi_G=\varphi$；由定理 2.2 的唯一性，$G$ 与子列的选取无关。
    
    **第四步（整体收敛）**：若 $F_n$ 不弱收敛，则存在连续点 $x$、$\varepsilon>0$ 与子列使 $|F_{n_k}(x)-F(x)|\ge\varepsilon$；但该子列有进一步子列弱收敛到 $F$，与连续性矛盾。故 $F_n\Rightarrow F$。$\square$

## 3. 更新过程

!!! abstract "定义 3.1（更新过程与更新函数）"
    设 $X_1,X_2,\dots$ 独立同分布、$\Pr\{X_i>0\}=1$，记 $\mu=\mathbb{E}X_1$、$T_0=0$、$T_n=X_1+\cdots+X_n$。称
    
    $$N(t)=\max\{n\ge0:T_n\le t\}=\sum_{n\ge1}\mathbf 1_{\{T_n\le t\}}$$
    
    为**更新过程**（renewal process），$X_n$ 为间隔时间、$T_n$ 为第 $n$ 次到达时刻；$m(t)=\mathbb{E}N(t)$ 称为**更新函数**（renewal function）。

灯泡依次更换、计数器依次记录，都是更新过程：它与 Poisson 过程的唯一区别是间隔分布不再是指数分布。

!!! abstract "定理 3.1（更新方程）"
    记 $F$ 为 $X_1$ 的分布函数，$F_n$ 为 $T_n$ 的分布函数（$F_1=F$，$F_{n+1}=F_n*F$）。则
    
    $$m(t)=\sum_{n\ge1}F_n(t)=F(t)+\int_0^tm(t-x)\,\mathrm{d}F(x).$$

??? note "证明"
    **要证**：两个表达式相等。
    
    **已知**：$N(t)=\sum_{n\ge1}\mathbf 1_{\{T_n\le t\}}$；Tonelli 定理；$F_n*F$ 是 $T_n+X_{n+1}$ 的分布函数。
    
    **第一步（求和形式）**：取期望并用 Tonelli 定理逐项相加，$m(t)=\sum_{n\ge1}\Pr\{T_n\le t\}=\sum_{n\ge1}F_n(t)$。
    
    **第二步（卷积递推）**：$F_{n+1}(t)=\int_0^tF_n(t-x)\mathrm{d}F(x)$；对 $n\ge1$ 求和，左端为 $m(t)-F(t)$，右端为 $\int_0^tm(t-x)\mathrm{d}F(x)$，移项即得更新方程。$\square$

!!! abstract "引理 3.1（关键更新定理）"
    设 $X_1$ 的分布非算术（不集中在某个格点上）、$\mu<\infty$。若 $g:[0,\infty)\to[0,\infty)$ 单调不增且 $\int_0^\infty g<\infty$，则
    
    $$\int_0^tg(t-x)\,\mathrm{d}m(x)\to\frac{1}{\mu}\int_0^\infty g(x)\,\mathrm{d}x\qquad(t\to\infty).$$

它的证明要把更新方程的解写成核的叠加再取极限，与连续性定理同属一类分析，本页直接引用。下面用它导出全部结论。

!!! abstract "定理 3.2（更新定理与余寿）"
    设 $0<\mu<\infty$。则 (i) $N(t)/t\to1/\mu$ 几乎必然；(ii) $m(t)/t\to1/\mu$；(iii) 若分布非算术，记 $E(t)=T_{N(t)+1}-t$ 为时刻 $t$ 的**余寿**（excess life），则
    
    $$\Pr\{E(t)\le y\}\to\frac1\mu\int_0^y[1-F(x)]\,\mathrm{d}x,\qquad \mathbb{E}E(t)\to\frac{\mathbb{E}X_1^2}{2\mu}.$$

??? note "证明"
    **要证**：(i)(ii)(iii)。
    
    **已知**：强大数律 $T_n/n\to\mu$ a.s.（第 4 节）；Wald 等式 $\mathbb{E}T_{N(t)+1}=\mu\,\mathbb{E}[N(t)+1]$，因 $\{N(t)+1=n\}$ 只依赖 $X_1,\dots,X_n$（见[鞅过程](martingale.md)）；引理 3.1；$\int_0^\infty[1-F(u)]\mathrm{d}u=\mu$ 与 $\int_0^\infty u[1-F(u)]\mathrm{d}u=\mathbb{E}X_1^2/2$。
    
    **第一步（(i)）**：由定义 $T_{N(t)}\le t<T_{N(t)+1}$，除以 $N(t)$ 得
    
    $$\frac{T_{N(t)}}{N(t)}\le\frac{t}{N(t)}\le\frac{T_{N(t)+1}}{N(t)+1}\cdot\frac{N(t)+1}{N(t)} .$$
    
    $X_i>0$ 使 $N(t)\to\infty$ a.s.，故两端都由强大数律趋于 $\mu$，于是 $t/N(t)\to\mu$，即 $N(t)/t\to1/\mu$。
    
    **第二步（(iii) 的分布）**：按最后一次到达时刻分解（$T_0=0$ 的项单独取出），
    
    $$\Pr\{E(t)>y\}=[1-F(t+y)]+\int_0^t[1-F(t+y-x)]\,\mathrm{d}m(x).$$
    
    对固定的 $y$，取 $g(u)=1-F(u+y)$，它单调不增且 $\int_0^\infty g<\infty$，由引理 3.1 第二项趋于 $\frac1\mu\int_y^\infty[1-F(u)]\mathrm{d}u$，第一项趋于 $0$；再用 $\int_0^\infty[1-F]=\mu$ 即得。
    
    **第三步（(iii) 的均值与 (ii)）**：对 $\mathbb{E}E(t)=\int_0^\infty\Pr\{E(t)>y\}\mathrm{d}y$ 用第二步的公式并交换积分次序，得 $\mathbb{E}E(t)=\int_t^\infty[1-F(u)]\,\mathrm{d}u+\int_0^tg(t-x)\,\mathrm{d}m(x)$，其中 $g(u)=\int_u^\infty[1-F(v)]\mathrm{d}v$ 单调不增、$\int_0^\infty g=\mathbb{E}X_1^2/2$。由引理 3.1 第二项收敛，第一项趋于 $0$，故 $\mathbb{E}E(t)\to\mathbb{E}X_1^2/(2\mu)$。另一方面 Wald 等式与 $T_{N(t)+1}=t+E(t)$ 给出 $\mu[m(t)+1]=t+\mathbb{E}E(t)$，两边除以 $t$ 得 $m(t)/t\to1/\mu$。$\square$

(iii) 的极限分布称为**平衡分布**，其均值 $\frac{\mathbb{E}X_1^2}{2\mu}=\frac\mu2\bigl(1+\frac{\sigma^2}{\mu^2}\bigr)$ 严格大于 $\mu/2$（除非间隔非随机）。这就是**检验悖论**（inspection paradox）：随机到访一个时刻，更可能落在长间隔内部，于是「等下一班车」的平均时间比平均间隔的一半更长。

## 4. 大数律

!!! abstract "定义 4.1（四种收敛）"
    设 $X,X_1,X_2,\dots$ 为随机变量。称 $X_n\to X$ **几乎必然**（a.s.）若 $\Pr\{\lim_nX_n=X\}=1$；**依概率**若 $\Pr\{|X_n-X|>\varepsilon\}\to0$ 对每个 $\varepsilon>0$；**$L^r$ 收敛**若 $\mathbb{E}|X_n-X|^r\to0$；**依分布**（记 $X_n\Rightarrow X$）若 $F_{X_n}(x)\to F_X(x)$ 在 $F_X$ 的每个连续点成立。

!!! abstract "定理 4.1（收敛的强弱关系）"
    $L^r$ 收敛蕴含依概率收敛，依概率收敛蕴含依分布收敛；几乎必然收敛蕴含依概率收敛。若极限是非随机常数 $c$，则依分布收敛也蕴含依概率收敛。

??? note "证明"
    **要证**：上述四条蕴含。
    
    **已知**：Markov 不等式 $\Pr\{|Y|>\varepsilon\}\le\varepsilon^{-1}\mathbb{E}|Y|$（$L^r$ 情形用于 $|Y|^r$）；$\sup_{k\ge n}|X_k-X|$ 关于 $n$ 单调下降。
    
    **第一步（$L^r$ 与几乎必然）**：$\Pr\{|X_n-X|>\varepsilon\}\le\varepsilon^{-r}\mathbb{E}|X_n-X|^r\to0$。若 $X_n\to X$ a.s.，则 $\sup_{k\ge n}|X_k-X|\downarrow0$，故 $\Pr\{|X_n-X|>\varepsilon\}\le\Pr\{\sup_{k\ge n}|X_k-X|>\varepsilon\}\to0$。
    
    **第二步（依概率到依分布）**：设 $x$ 是 $F_X$ 的连续点、$\varepsilon>0$。由 $\{X_n\le x\}\subseteq\{X\le x+\varepsilon\}\cup\{|X_n-X|>\varepsilon\}$ 得 $F_{X_n}(x)\le F_X(x+\varepsilon)+o(1)$；对称地 $F_{X_n}(x)\ge F_X(x-\varepsilon)-o(1)$。先令 $n\to\infty$、再令 $\varepsilon\downarrow0$，由 $F_X$ 在 $x$ 连续即得。
    
    **第三步（常数极限的反向）**：若 $X_n\Rightarrow c$，取 $c\pm\delta$ 为 $F_c$ 的连续点，则 $\Pr\{|X_n-c|>\varepsilon\}\le\bigl[1-F_{X_n}(c+\delta)\bigr]+F_{X_n}(c-\delta)\to0$。$\square$

!!! abstract "定理 4.2（弱大数律）"
    设 $X_1,X_2,\dots$ 独立同分布、$\mu=\mathbb{E}X_1$ 有限，$S_n=X_1+\cdots+X_n$。则 $S_n/n\to\mu$ 依概率。

??? note "证明"
    **要证**：$S_n/n$ 依概率收敛到 $\mu$。
    
    **已知**：定理 2.1(iii) 的展开 $\varphi(u)=1+iu\mu+o(u)$；定理 2.3(b)（连续性定理）；定理 4.1 的常数情形；$(1+w_n/n)^n\to\mathrm{e}^w$ 当 $nw_n\to w$。
    
    **第一步（特征函数）**：由独立性，$\varphi_{S_n/n}(t)=\bigl[\varphi(t/n)\bigr]^n$。
    
    **第二步（取极限）**：由展开式，$n\bigl[\varphi(t/n)-1\bigr]\to it\mu$，故 $\bigl[\varphi(t/n)\bigr]^n\to\mathrm{e}^{it\mu}$，而 $\mathrm{e}^{it\mu}$ 是常值 $\mu$ 的特征函数。
    
    **第三步（转回分布）**：常值的特征函数在 $0$ 连续，由定理 2.3(b) 得 $S_n/n\Rightarrow\mu$；再由定理 4.1 的常数情形得依概率收敛。$\square$

!!! abstract "定理 4.3（强大数律，四阶矩情形）"
    设 $X_1,X_2,\dots$ 独立同分布、$\mathbb{E}X_1^4<\infty$、$\mu=\mathbb{E}X_1$，则 $S_n/n\to\mu$ 几乎必然。

??? note "证明"
    **要证**：$S_n/n\to\mu$ a.s.
    
    **已知**：展开 $(\sum_{i=1}^nY_i)^4$ 时只有 $\mathbb{E}Y_i^4$ 与 $\mathbb{E}Y_i^2Y_j^2$（$i\ne j$）两类项非零；Borel–Cantelli 引理（$\sum_n\Pr\{A_n\}<\infty$ 则 $\Pr\{A_n\ \text{i.o.}\}=0$）；Markov 不等式。
    
    **第一步（四阶矩的量级）**：令 $Y_i=X_i-\mu$，展开并合并同类项，
    
    $$\mathbb{E}\Bigl(\sum_{i=1}^nY_i\Bigr)^4=n\,\mathbb{E}Y_1^4+3n(n-1)\bigl(\mathbb{E}Y_1^2\bigr)^2\le Cn^2 ,$$
    
    其中 $C$ 只依赖分布。
    
    **第二步（Chebyshev 与可和性）**：$\Pr\{|S_n-n\mu|>\varepsilon n\}\le\varepsilon^{-4}n^{-4}\,\mathbb{E}(S_n-n\mu)^4\le C\varepsilon^{-4}n^{-2}$，故对每个 $\varepsilon>0$，$\sum_n\Pr\{|S_n/n-\mu|>\varepsilon\}<\infty$。
    
    **第三步（Borel–Cantelli）**：由第二步，$\{|S_n/n-\mu|>\varepsilon\ \text{i.o.}\}$ 是零概率事件；对 $\varepsilon=1/k$ 取并仍是零概率，故 $S_n/n\to\mu$ a.s.。$\square$

四阶矩的条件可放宽到 $\mathbb{E}|X_1|<\infty$：把 $X_i$ 截断为 $X_i\mathbf 1\{|X_i|\le n\}$、按 $n_k=k^2$ 分块，再对块用上面的 Chebyshev 与 Borel–Cantelli 论证，即可把证明降到一阶矩，结论不变。

## 5. 中心极限定理

!!! abstract "定理 5.1（独立同分布的中心极限定理）"
    设 $X_1,X_2,\dots$ 独立同分布、$\mu=\mathbb{E}X_1$、$0<\sigma^2=\operatorname{Var}X_1<\infty$。则
    
    $$\frac{S_n-n\mu}{\sigma\sqrt n}\Rightarrow N(0,1)\qquad(n\to\infty).$$

??? note "证明"
    **要证**：标准化和依分布收敛到标准正态。
    
    **已知**：定理 2.1(iii) 的二阶展开；定理 2.3(b)（连续性定理）；$\mathrm{e}^{-t^2/2}$ 是 $N(0,1)$ 的特征函数。
    
    **第一步（标准化）**：令 $Y_i=(X_i-\mu)/\sigma$（零均值、单位方差）与 $U_n=\frac{1}{\sqrt n}\sum_{i=1}^nY_i$，由定理 2.1(ii) 得 $\varphi_{U_n}(t)=\bigl[\varphi_Y(t/\sqrt n)\bigr]^n$。
    
    **第二步（展开取极限）**：由定理 2.1(iii)，$\varphi_Y(u)=1-\frac{u^2}{2}+o(u^2)$，故 $n\bigl[\varphi_Y(t/\sqrt n)-1\bigr]\to-\frac{t^2}{2}$，于是 $\varphi_{U_n}(t)\to\mathrm{e}^{-t^2/2}$。
    
    **第三步（转回分布）**：$\mathrm{e}^{-t^2/2}$ 在 $0$ 处连续，由定理 2.3(b) 得 $U_n\Rightarrow N(0,1)$。$\square$

大数律与中心极限定理给出不同量级的结论：前者说 $S_n$ 的主项是 $n\mu$，相对误差 $o(1)$；后者说涨落恰是 $\sqrt n\sigma$ 量级，形状与分布无关，只有前两阶矩进入极限。方差不存在时结论可以完全失效——Cauchy 分布的 $S_n/n$ 仍服从 Cauchy 分布，不退化（例 6.2）。对格点分布，把反转公式再用一次还能得到局部极限定理 $\Pr\{S_n=k\}\sim\frac{1}{\sigma\sqrt{2\pi n}}\mathrm{e}^{-(k-n\mu)^2/(2n\sigma^2)}$，但它要求额外的光滑性，可见「依分布收敛」并不自动给出概率质量的逐点收敛。

## 例题

!!! example "例 6.1（Poisson 变量之和）"
    设 $X\sim$ Poisson$(\lambda)$、$Y\sim$ Poisson$(\mu)$ 且独立。用母函数证明 $X+Y\sim$ Poisson$(\lambda+\mu)$，并求 $\operatorname{Var}X$。

??? note "解答"
    Poisson 分布的母函数为 $G_X(s)=\mathrm{e}^{\lambda(s-1)}$（由 $\sum_k\frac{\lambda^k}{k!}\mathrm{e}^{-\lambda}s^k=\mathrm{e}^{\lambda(s-1)}$）。由定理 1.1(iii)，
    
    $$G_{X+Y}(s)=\mathrm{e}^{\lambda(s-1)}\mathrm{e}^{\mu(s-1)}=\mathrm{e}^{(\lambda+\mu)(s-1)},$$
    
    它正是 Poisson$(\lambda+\mu)$ 的母函数，由定理 1.1(i) 的唯一性即得结论。又 $G'(1)=\lambda$、$G''(1)=\lambda^2$，故 $\operatorname{Var}X=\lambda^2+\lambda-\lambda^2=\lambda$。$\square$

!!! example "例 6.2（反转公式与 Cauchy 分布）"
    设 $\varphi(t)=\mathrm{e}^{-|t|}$。证明它是标准 Cauchy 分布的特征函数，即对应的密度为 $f(x)=\frac{1}{\pi(1+x^2)}$。

??? note "解答"
    因 $\int_{\mathbb{R}}|\varphi|=2<\infty$，可用定理 2.2 的密度公式：
    
    $$f(x)=\frac{1}{2\pi}\int_{\mathbb{R}}\mathrm{e}^{-itx}\mathrm{e}^{-|t|}\mathrm{d}t=\frac1\pi\int_0^\infty\cos(tx)\,\mathrm{e}^{-t}\mathrm{d}t=\frac{1}{\pi(1+x^2)},$$
    
    其中用到余弦为偶函数，以及 $\int_0^\infty\mathrm{e}^{-t}\cos(tx)\mathrm{d}t=\frac{1}{1+x^2}$。故 $\varphi$ 确实是该密度的特征函数。Cauchy 分布的均值不存在（$\int|x|f=\infty$），这正是定理 5.1 中 $\sigma^2<\infty$ 不可省的原因。$\square$

!!! example "例 6.3（二项分布的正态近似）"
    掷 $100$ 次均匀硬币，近似计算正面次数 $S$ 落在 $40$ 到 $60$ 之间的概率。

??? note "解答"
    $S\sim\operatorname{Bin}(100,\frac12)$，故 $\mu=50$、$\sigma=5$。由定理 5.1，$S$ 近似服从 $N(50,25)$；用连续性修正把 $40\le S\le60$ 换成 $39.5$ 到 $60.5$，得
    
    $$\Pr\{40\le S\le60\}\approx\Phi\Bigl(\frac{60.5-50}{5}\Bigr)-\Phi\Bigl(\frac{39.5-50}{5}\Bigr)=\Phi(2.1)-\Phi(-2.1)\approx0.9643,$$
    
    与精确值 $0.9648$ 相差不到 $0.001$。修正之所以必要，是因为 $S$ 取整值而正态分布连续：把每个整点扩展为长度 $1$ 的区间，恰好对上正态累积函数。$\square$

## 习题

1. 设 $X$ 服从参数为 $p$ 的几何分布（$\Pr\{X=k\}=pq^{k-1}$，$k\ge1$）。求母函数、$\mathbb{E}X$、$\operatorname{Var}X$ 与 $\Pr\{X\le n\}$。
2. 设 $X_n\sim\operatorname{Bin}(n,\lambda/n)$。用母函数证明 $X_n$ 依分布收敛到 Poisson$(\lambda)$。
3. 设更新过程的间隔 $X_i$ 独立且服从 $(0,1)$ 上的均匀分布。求余寿的极限分布与 $\lim_{t\to\infty}\mathbb{E}E(t)$，并说明它与 $\mu/2$ 的大小关系。

??? note "习题答案"
    **1.** $G(s)=\sum_{k\ge1}pq^{k-1}s^k=\frac{ps}{1-qs}$，故 $G'(s)=\frac{p}{(1-qs)^2}$、$G''(s)=\frac{2pq}{(1-qs)^3}$，于是 $\mathbb{E}X=\frac1p$、$\operatorname{Var}X=\frac{2q}{p^2}+\frac1p-\frac{1}{p^2}=\frac{q}{p^2}$。又 $\Pr\{X\le n\}=1-\Pr\{X>n\}=1-q^n$。
    
    **2.** $G_n(s)=\bigl(1-\frac\lambda n+\frac{\lambda s}{n}\bigr)^n=\bigl(1+\frac{\lambda(s-1)}{n}\bigr)^n\to\mathrm{e}^{\lambda(s-1)}$，即 Poisson$(\lambda)$ 的母函数。把 $s$ 换成 $\mathrm{e}^{it}$ 得特征函数的逐点收敛，由定理 2.3(b) 得依分布收敛。
    
    **3.** $F(x)=x$（$0<x<1$），故 $\mu=\frac12$、$\mathbb{E}X^2=\frac13$。由定理 3.2(iii)，极限密度为 $2[1-x]$（$0<x<1$），即 $H(y)=2y-y^2$（$0\le y\le1$）、$H(y)=1$（$y\ge1$）；又 $\mathbb{E}E(t)\to\frac{\mathbb{E}X^2}{2\mu}=\frac13$，而 $\frac\mu2=\frac14$，多出的部分正是检验悖论：长间隔被更频繁地「撞上」。

## 相关页面

- [随机游走与分支过程](random-walk.md)：母函数在那里直接给出返回概率、首达时间与灭绝概率。
- [Poisson 过程](poisson.md)：间隔服从指数分布，是唯一无记忆的更新过程，也是更新理论的基准情形。
- [平稳过程](stationary.md)：特征函数与谱密度是同一套 Fourier 语言，遍历定理给出时间平均的收敛。
- [Markov 链](markov-chain.md)：极限分布与平稳分布是依分布收敛的另一种来源，可用连续性定理讨论。
- [概率与随机过程](index.md)：本区目录与阅读顺序。
