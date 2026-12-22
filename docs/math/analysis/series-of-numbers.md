# 数项级数理论

数项级数的收敛是部分和数列的极限，但仅凭这一等价关系很难判断具体的级数。本页按判别强度递进：先讨论收敛的结合律与正项级数的比较、比值、根值、积分判别法，再进入 Kummer、Raabe、Gauss 的精细比较，随后转向任意项级数的 Dirichlet/Abel 判别法、绝对收敛与 Riemann 重排，最后处理 Cauchy 乘积与无穷乘积。

!!! tip "前置与后续"
    前置：[实数理论](real-numbers.md) 中的实数完备性与 Cauchy 准则，[数列极限理论](sequence-limits.md) 中的子列与上极限，以及[连续性与收敛性](continuity-convergence.md) 中部分和与绝对收敛的初步讨论。后续：函数项级数的一致收敛见[函数列与函数项级数](function-series.md)，幂级数与 Fourier 展开见[幂级数与 Taylor 级数](power-series-functions.md) 与 [Fourier 分析](fourier-analysis.md)，计算版本见[无穷级数与傅里叶展开](../calculus/series.md)，复项级数见[解析函数的级数表示](../math-physics/series.md)。

## 1. 收敛、部分和与结合律

记 $S_n=\sum_{k=1}^{n}a_k$。级数的收敛等价于数列 $\{S_n\}$ 的收敛，线性性也由此直接继承；但结合律的逆命题并不自动成立。

!!! abstract "定理 1.1（Cauchy 收敛准则）"
    级数 $\sum a_n$ 收敛的充要条件是：对任意 $\varepsilon>0$ 存在 $N$，当 $n>N$ 时对一切正整数 $p$ 都有

    $$\left|\sum_{k=n+1}^{n+p}a_k\right|<\varepsilon.$$

    由此收敛级数必有 $a_n\to0$；逆命题不成立，$\sum 1/n$ 发散但 $1/n\to0$。

??? note "证明"
    **要证**：准则中的尾项和条件与部分和数列 $\{S_n\}$ 为 Cauchy 列等价。
    **已知**：级数收敛指 $S_n$ 收敛；$S_{n+p}-S_n=\sum_{k=n+1}^{n+p}a_k$；实数完备性说明数列收敛等价于它是 Cauchy 列。
    **第一步**：把尾项和写成 $S_{n+p}-S_n$，准则条件即对任意 $\varepsilon>0$ 存在 $N$，使 $n>N$ 时对一切 $p$ 有 $|S_{n+p}-S_n|<\varepsilon$。
    **第二步**：这正是 $\{S_n\}$ 的 Cauchy 条件；由实数完备性，它等价于 $\{S_n\}$ 收敛。
    **结论**：级数收敛当且仅当准则成立。 $\square$

!!! abstract "定理 1.2（结合律）"
    若 $\sum_{n=1}^{\infty}a_n$ 收敛，则保持项的顺序任意加括号所得的级数收敛到同一和；反之，若加括号级数收敛且每个括号内的项同号，则原级数也收敛到同一和。

??? note "证明"
    **要证**：加括号级数与原级数的关系，以及同号括号时的逆命题。
    **已知**：原级数的部分和为 $S_n$，加括号级数的第 $m$ 个部分和为 $S_{k_m}$，且 $k_m\to\infty$；括号内同号时，$S_k$ 在相邻两个 $S_{k_j}$ 之间单调变动。
    **第一步**：$\{S_{k_m}\}$ 是 $\{S_n\}$ 的子列，因此若 $S_n\to S$，则 $S_{k_m}\to S$，正向得证。
    **第二步**：逆向中设加括号级数收敛于 $A$。当 $k_{m-1}<k\le k_m$ 时，括号内同号给出 $\min(S_{k_{m-1}},S_{k_m})\le S_k\le\max(S_{k_{m-1}},S_{k_m})$。
    **第三步**：两端在 $m\to\infty$ 时都趋于 $A$，由夹逼得 $S_k\to A$。
    **结论**：结论成立。 $\square$

括号内同号的条件不能省：$(1-1)+(1-1)+\cdots=0$，而 $1-1+1-\cdots$ 发散。

!!! abstract "定理 1.3（线性性与有限项修改）"
    若 $\sum a_n$、$\sum b_n$ 都收敛，则 $\sum(\alpha a_n+\beta b_n)$ 收敛且和为 $\alpha\sum a_n+\beta\sum b_n$；删去或修改有限项不改变敛散性。

## 2. 正项级数的比较、比值、根值与积分判别

对正项级数，部分和单调不减，所以收敛等价于部分和有界；各种判别法都是找一个合适的对照级数。

!!! abstract "定理 2.1（比较判别法）"
    设 $a_n,b_n\ge0$ 且 $a_n\le b_n$ 对充分大的 $n$ 成立。若 $\sum b_n$ 收敛则 $\sum a_n$ 收敛；若 $\sum a_n$ 发散则 $\sum b_n$ 发散。若 $a_n/b_n\to\ell$，则 $0<\ell<+\infty$ 时二者同敛散，$\ell=0$ 时可由 $\sum b_n$ 收敛推出 $\sum a_n$ 收敛，$\ell=+\infty$ 时可由 $\sum b_n$ 发散推出 $\sum a_n$ 发散。

!!! abstract "定理 2.2（根值、比值判别法）"
    设 $a_n>0$。若 $\limsup a_n^{1/n}<1$ 收敛、$\limsup a_n^{1/n}>1$ 发散；若 $\limsup a_{n+1}/a_n<1$ 收敛、$\liminf a_{n+1}/a_n>1$ 发散。并且

    $$\liminf\frac{a_{n+1}}{a_n}\le\liminf\sqrt[n]{a_n}\le\limsup\sqrt[n]{a_n}\le\limsup\frac{a_{n+1}}{a_n}.$$

    极限为 $1$ 时失效，例如 $\sum1/n$ 与 $\sum1/n^2$ 的根值、比值极限都是 $1$。

链式不等式表明根值判别法不比比值判别法弱；例如 $a_{2n-1}=3^{-n}$、$a_{2n}=2^{-n}$ 的根值上极限为 $1/\sqrt2<1$，而比值上极限为 $+\infty$，根值判别法仍判定收敛，比值判别法则失效。

!!! abstract "定理 2.3（积分判别法）"
    设 $f$ 在 $[1,+\infty)$ 上非负、单调不增。则 $\sum_{n=1}^{\infty}f(n)$ 与 $\int_1^{+\infty}f(x)\,\mathrm{d}x$ 同敛散。

取 $f(x)=x^{-p}$ 得 $p$ 级数：$p>1$ 收敛、$p\le1$ 发散；取 $f(x)=1/[x(\ln x)^p]$ 得 $\sum_{n\ge2}1/[n(\ln n)^p]$：$p>1$ 收敛、$p\le1$ 发散。

## 3. 精细判别：Kummer、Raabe、Gauss 与 Bertrand

比值与根值判别法只能把级数与几何级数比较；像 $\sum1/[n(\ln n)^p]$ 的根值与比值极限都等于 $1$，必须改用更慢的对照级数 $\sum1/n^\alpha$。Kummer 判别法把所有此类比较统一成一项不等式。

!!! abstract "定理 3.1（Kummer 判别法）"
    设 $a_n>0$、$c_n>0$，记 $\rho_n=c_n\dfrac{a_n}{a_{n+1}}-c_{n+1}$。若 $\rho_n\ge r>0$ 对充分大的 $n$ 成立，则 $\sum a_n$ 收敛；若 $\rho_n\le0$ 对充分大的 $n$ 成立且 $\sum1/c_n$ 发散，则 $\sum a_n$ 发散。

??? note "证明"
    **要证**：$\rho_n$ 有正下界时收敛，$\rho_n\le0$ 且 $\sum1/c_n$ 发散时发散。
    **已知**：$a_n,c_n>0$；比较判别法（定理 2.1）。
    **第一步**：取 $r>0$ 及 $N$，使 $n\ge N$ 时 $\rho_n\ge r$，即 $c_na_n-c_{n+1}a_{n+1}\ge r a_{n+1}$。对 $n=N,\dots,M$ 求和得 $c_Na_N-c_{M+1}a_{M+1}\ge r\sum_{n=N+1}^{M+1}a_n$，左端不超过 $c_Na_N$，故部分和有界，级数收敛。
    **第二步**：若 $n\ge N$ 时 $\rho_n\le0$，则 $c_na_n\le c_{n+1}a_{n+1}$，故 $c_na_n\ge c_Na_N>0$，即 $a_n\ge c_Na_N/c_n$。由 $\sum1/c_n$ 发散及比较判别法得 $\sum a_n$ 发散。
    **结论**：判别法成立。 $\square$

在定理 3.1 中取 $c_n=n$，由 $\rho_n=n(a_n/a_{n+1}-1)-1$ 得 Raabe 判别法。

!!! abstract "定理 3.2（Raabe 判别法）"
    设 $a_n>0$。若存在 $r>1$ 使 $n(a_n/a_{n+1}-1)\ge r$ 对充分大的 $n$ 成立，则 $\sum a_n$ 收敛；若 $n(a_n/a_{n+1}-1)\le1$ 对充分大的 $n$ 成立，则 $\sum a_n$ 发散。极限形式为：极限 $>1$ 收敛、$<1$ 发散、$=1$ 无法判断。

例如 $a_n=1/[n(\ln n)^\alpha]$ 的 Raabe 极限恒为 $1$，而级数当且仅当 $\alpha>1$ 收敛；此时需要更精细的余项。

!!! abstract "定理 3.3（Gauss 判别法）"
    设 $a_n>0$，且存在 $\delta>0$ 使

    $$\frac{a_n}{a_{n+1}}=1+\frac{\mu}{n}+O\left(\frac{1}{n^{1+\delta}}\right).$$

    则 $\mu>1$ 时 $\sum a_n$ 收敛，$\mu\le1$ 时发散。

??? note "证明"
    **要证**：$\mu>1$ 时收敛、$\mu\le1$ 时发散。
    **已知**：上述展开式；Raabe 判别法（定理 3.2）；$\sum1/n^{1+\delta}$ 收敛。
    **第一步**：$\mu\ne1$ 时 $n(a_n/a_{n+1}-1)=\mu+O(n^{-\delta})\to\mu$，由 Raabe 判别法，$\mu>1$ 收敛、$\mu<1$ 发散。
    **第二步**：$\mu=1$ 时 $\frac{(n+1)a_{n+1}}{na_n}=\frac{1+1/n}{1+1/n+O(n^{-1-\delta})}=1+O(n^{-1-\delta})$；取对数并求和，由 $\sum n^{-1-\delta}$ 收敛知 $\ln(na_n)$ 有有限极限。
    **第三步**：故 $na_n\to C>0$，$a_n\sim C/n$，与调和级数比较得 $\sum a_n$ 发散。
    **结论**：Gauss 判别法成立。 $\square$

当 $\frac{a_n}{a_{n+1}}=1+\frac1n+\frac{\beta}{n\ln n}+o\left(\frac1{n\ln n}\right)$ 时，取 $c_n=n\ln n$ 便得 Bertrand 判别法：$\beta>1$ 收敛、$\beta<1$ 发散、$\beta=1$ 无法判断。

## 4. 任意项级数的 Dirichlet 与 Abel 判别法

通项变号时部分和不再单调，但正负项可以互相抵消。Abel 分部求和把这种抵消写成对部分和的估计；交错级数只是取 $a_k=(-1)^{k-1}$ 的特例。

!!! abstract "引理 4.1（Abel 分部求和）"
    记 $S_k=\sum_{l=1}^{k}a_l$。则

    $$\sum_{k=1}^{n}a_kb_k=\sum_{k=1}^{n-1}S_k(b_k-b_{k+1})+S_nb_n.$$

!!! abstract "定理 4.1（Dirichlet 判别法）"
    设 $\{b_n\}$ 单调趋于 $0$，且 $\sum_{k=1}^{n}a_k$ 的部分和有界。则 $\sum a_nb_n$ 收敛。

??? note "证明"
    **要证**：$\sum a_kb_k$ 满足 Cauchy 准则。
    **已知**：$|S_k|\le M$；$b_k$ 单调且 $b_k\to0$；引理 4.1 的分部求和公式。
    **第一步**：对 $m<n$，记 $B_k=\sum_{l=m+1}^{k}a_l$，则 $|B_k|\le2M$，对从 $m+1$ 到 $n$ 的一段用引理 4.1 得 $\sum_{k=m+1}^{n}a_kb_k=\sum_{k=m+1}^{n-1}B_k(b_k-b_{k+1})+B_nb_n$。
    **第二步**：由 $b_k$ 单调，$\sum_{k=m+1}^{n-1}|b_k-b_{k+1}|=|b_{m+1}-b_n|$，故左端绝对值不超过 $2M(|b_{m+1}-b_n|+|b_n|)\le2M(|b_{m+1}|+2|b_n|)$。
    **第三步**：$b_k\to0$，故 $m$ 充分大时上式小于任意 $\varepsilon$，由 Cauchy 准则得收敛。
    **结论**：判别法成立。 $\square$

!!! abstract "定理 4.2（Abel 判别法）"
    若 $\sum a_n$ 收敛，且 $\{b_n\}$ 单调有界，则 $\sum a_nb_n$ 收敛。

??? note "证明"
    **要证**：$\sum a_nb_n$ 收敛。
    **已知**：$\sum a_n$ 收敛，故其部分和有界；$\{b_n\}$ 单调有界，有极限 $b$；定理 4.1、定理 1.3。
    **第一步**：令 $c_n=b_n-b$，则 $\{c_n\}$ 单调趋于 $0$，由 Dirichlet 判别法（定理 4.1）知 $\sum a_nc_n$ 收敛。
    **第二步**：由 $\sum a_nb_n=\sum a_nc_n+b\sum a_n$ 及定理 1.3，右端两个收敛级数之和收敛。
    **结论**：Abel 判别法成立。 $\square$

取 $a_k=(-1)^{k-1}$ 时部分和不超过 $1$，即得 Leibniz 判别法；由于 $|\sum_{k=1}^{N}\cos kx|\le1/|\sin(x/2)|$，$\sum\cos(nx)/n$ 在 $x\notin2\pi\mathbb Z$ 时收敛。

## 5. 绝对收敛、条件收敛与 Riemann 重排定理

若正负项不能抵消得足够好，收敛就依赖次序。绝对收敛的级数对次序不敏感；条件收敛的级数则相反，甚至可以用重排把和推到任意值。

!!! abstract "定义 5.1（绝对收敛与条件收敛）"
    若 $\sum|a_n|$ 收敛，称 $\sum a_n$ 绝对收敛；若 $\sum a_n$ 收敛而 $\sum|a_n|$ 发散，称条件收敛。

!!! abstract "定理 5.1（绝对收敛与重排）"
    若 $\sum a_n$ 绝对收敛，则 $\sum a_n$ 收敛，且任意重排仍绝对收敛并保持和。

??? note "证明"
    **要证**：绝对收敛级数的任意重排仍绝对收敛且和不变。
    **已知**：$\sum|a_n|<+\infty$；记 $a_n^{+}=\max(a_n,0)$、$a_n^{-}=\max(-a_n,0)$；定理 2.1、定理 1.3。
    **第一步**：$0\le a_n^{\pm}\le|a_n|$，由比较判别法 $\sum a_n^{\pm}$ 都收敛；又 $a_n=a_n^{+}-a_n^{-}$，由线性性 $\sum a_n$ 收敛，且 $\sum|a_n|=\sum a_n^{+}+\sum a_n^{-}$。
    **第二步**：先证正项级数的重排不变性：若 $c_n\ge0$ 且 $\sum c_n<+\infty$，$d_n$ 是其重排，则对任意 $N$ 有 $\sum_{n\le N}d_n\le\sum c_n$，故 $\sum d_n$ 收敛且和不超过原和；交换 $c$ 与 $d$ 得反向不等式，故两和相等。
    **第三步**：对重排 $b_n=a_{\sigma(n)}$，$b_n^{\pm}$ 分别是 $a_n^{\pm}$ 的重排，由第二步 $\sum b_n^{\pm}=\sum a_n^{\pm}$。于是 $\sum b_n=\sum b_n^{+}-\sum b_n^{-}=\sum a_n$，且 $\sum|b_n|=\sum b_n^{+}+\sum b_n^{-}=\sum|a_n|$。
    **结论**：重排保持绝对收敛与和。 $\square$

条件收敛级数满足 $\sum a_n^{+}=\sum a_n^{-}=\infty$：若二者都收敛则绝对收敛，若只有一个收敛则由 $a_n=a_n^{+}-a_n^{-}$ 原级数发散。这正是重排得以改变和的机制。

!!! abstract "定理 5.2（Riemann 重排定理）"
    若 $\sum a_n$ 条件收敛，则对任意 $S\in\mathbb R$，存在重排使其收敛于 $S$；也存在重排使其发散到 $+\infty$ 或 $-\infty$。

??? note "证明"
    **要证**：条件收敛级数的重排可以收敛到任意给定实数，也可以发散到 $\pm\infty$。
    **已知**：$\sum a_n$ 收敛，$\sum|a_n|=\infty$，故正项和与负项绝对值之和都发散；由收敛得 $a_n\to0$。
    **第一步**：固定 $S$，按原次序取正项直至部分和超过 $S$，再按原次序取负项直至部分和小于 $S$，如此反复。每次取出的最后一项的绝对值记为 $p_m$（正项）或 $q_m$（负项），由 $a_n\to0$ 得 $p_m,q_m\to0$。
    **第二步**：设每次正项取完后的部分和为 $U_m$，负项取完后的部分和为 $V_m$，则 $0<U_m-S\le p_m$、$0<S-V_m\le q_m$，故 $U_m,V_m\to S$。每一小段内部分和单调地在两个相邻端点之间变动，故所有部分和都收敛于 $S$。
    **第三步**：若求发散到 $+\infty$，依次取足够多正项使部分和超过 $1,2,3,\dots$，并在每次之后插入一个尚未使用的负项；由于负项也趋于 $0$，这些插入不影响部分和趋于 $+\infty$。对 $-\infty$ 交换正负项即可。
    **结论**：Riemann 重排定理成立。 $\square$

## 6. 级数乘法与无穷乘积

有限和相乘时乘积项可以任意排序；无穷级数相乘时，必须指定求和方式。常用的按对角线相加给出 Cauchy 乘积。无穷乘积则通过对数转化为级数，因此它的判别法与正项级数紧密相连。

!!! abstract "定义 6.1（Cauchy 乘积）"
    设 $\sum_{n=1}^{\infty}a_n$、$\sum_{n=1}^{\infty}b_n$。称 $\sum c_n$ 为它们的 Cauchy 乘积，其中 $c_n=\sum_{i+j=n+1}a_ib_j=a_1b_n+\cdots+a_nb_1$。

!!! abstract "定理 6.1（Mertens 定理）"
    若 $\sum a_n=A$、$\sum b_n=B$ 都收敛且至少其中一个绝对收敛，则 Cauchy 乘积 $\sum c_n$ 收敛且等于 $AB$。

??? note "证明"
    **要证**：Cauchy 乘积的部分和 $C_n$ 收敛于 $AB$。
    **已知**：$\sum a_n=A$、$\sum b_n=B$ 收敛，不妨设 $\sum|a_n|<+\infty$；记 $A_n,B_n,C_n$ 为部分和，$\beta_n=B-B_n\to0$。
    **第一步**：交换求和次序得 $C_n=a_1B_n+a_2B_{n-1}+\cdots+a_nB_1=A_nB-\sum_{k=1}^{n}a_k\beta_{n+1-k}$。
    **第二步**：记 $\gamma_n=\sum_{k=1}^{n}a_k\beta_{n+1-k}$。任给 $\varepsilon>0$，取 $N$ 使 $k>N$ 时 $|\beta_k|<\varepsilon$。当 $n>N$ 时，$k\le n-N$ 的项满足 $n+1-k>N$，其和不超过 $\varepsilon\sum|a_k|$；余下 $N$ 项的和不超过 $\max_j|\beta_j|\sum_{k=n-N+1}^{n}|a_k|$。
    **第三步**：固定 $N$ 令 $n\to\infty$，尾部 $\sum_{k=n-N+1}^{n}|a_k|\to0$，故 $\limsup|\gamma_n|\le\varepsilon$；由 $\varepsilon$ 任意得 $\gamma_n\to0$，于是 $C_n=A_nB-\gamma_n\to AB$。
    **结论**：Mertens 定理成立。 $\square$

两个条件收敛级数的 Cauchy 乘积可能发散：$a_n=b_n=(-1)^{n-1}/\sqrt n$ 时 $|c_n|\ge1$。若乘积恰好收敛，则其和仍为 $AB$（Abel 定理）；两者都绝对收敛时任意求和方式都得 $AB$。

!!! abstract "定义 6.2（无穷乘积）"
    设 $p_n\ne0$，若部分乘积 $P_n=\prod_{k=1}^{n}p_k$ 收敛于非零数 $P$，称 $\prod_{n=1}^{\infty}p_n$ 收敛于 $P$；若极限不存在或为零，称其发散。收敛时必有 $p_n\to1$，故只有有限个负因子。

!!! abstract "定理 6.2（无穷乘积的判别）"
    记 $p_n=1+a_n$（$a_n>-1$）。
    （1）$\prod(1+a_n)$ 收敛当且仅当 $\sum\ln(1+a_n)$ 收敛，此时乘积为 $\exp(\sum\ln(1+a_n))$。
    （2）若 $a_n$ 最终同号，或若 $\sum a_n^2<+\infty$，则 $\prod(1+a_n)$ 与 $\sum a_n$ 同敛散。
    （3）若 $\sum a_n$ 收敛而 $\sum a_n^2=+\infty$，则 $\prod(1+a_n)$ 发散到 $0$。

!!! abstract "定义 6.3（无穷乘积的绝对收敛）"
    若 $\prod_{n=1}^{\infty}(1+|a_n|)$ 收敛，称 $\prod_{n=1}^{\infty}(1+a_n)$ 绝对收敛；若 $\prod(1+a_n)$ 收敛而 $\prod(1+|a_n|)$ 发散，称条件收敛。

!!! abstract "定理 6.3（绝对收敛乘积的重排）"
    绝对收敛的无穷乘积必收敛，且任意重排仍绝对收敛、值不变。

这些结论来自 $\ln(1+a_n)=a_n+O(a_n^2)$；例如 $\prod(1-1/n^2)=1/2$，而 $\prod(1+(-1)^{n-1}/n)$ 条件收敛。

## 例题

!!! example "例 3.1（Raabe 判别法的极限形式）"
    设 $\alpha>0$，证明 $\sum_{n=0}^{\infty}\left|\binom{\alpha}{n}\right|$ 收敛，其中 $\binom{\alpha}{n}=\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}$。

??? note "解答"
    当 $\alpha$ 为非负整数时，级数只有有限个非零项，结论显然。设 $\alpha$ 不是整数，令 $a_n=\left|\binom{\alpha}{n}\right|$。当 $n>\alpha$ 时

    $$\frac{a_n}{a_{n+1}}=\frac{n+1}{n-\alpha},$$

    所以 $n\left(\frac{a_n}{a_{n+1}}-1\right)=\frac{n(1+\alpha)}{n-\alpha}\to1+\alpha>1$。由定理 3.2 的 Raabe 判别法，级数收敛。

!!! example "例 5.1（Riemann 重排的具体和）"
    把 $1-\frac12+\frac13-\frac14+\cdots$ 的项重新排列：依次取 $p$ 个正项、$q$ 个负项，再取 $p$ 个正项、$q$ 个负项，如此重复。证明新级数收敛，并求其和。

??? note "解答"
    前 $m$ 轮的部分和为 $\sum_{k=1}^{mp}\frac{1}{2k-1}-\sum_{k=1}^{mq}\frac{1}{2k}$。利用 $\sum_{k=1}^{n}\frac1k=\ln n+\gamma+O(1/n)$，

    $$\sum_{k=1}^{mp}\frac1{2k-1}=\ln2+\frac12\ln(mp)+\frac\gamma2+O\left(\frac1m\right),\qquad \sum_{k=1}^{mq}\frac1{2k}=\frac12\ln(mq)+\frac\gamma2+O\left(\frac1m\right).$$

    两式相减得极限 $\ln2+\frac12\ln\frac pq$。块内每项绝对值不超过 $1/(2m)$，最多 $p+q$ 项，故块内和不超过 $(p+q)/(2m)\to0$，整个部分和列也收敛到同一极限。取 $p=2,q=1$ 得 $\frac32\ln2$；$p=q=1$ 还原为 $\ln2$。

!!! example "例 6.1（无穷乘积的边界）"
    讨论 $\prod_{n=1}^{\infty}\left(1+(-1)^{n-1}/n^\alpha\right)$（$\alpha>0$）的敛散性。

??? note "解答"
    记 $a_n=(-1)^{n-1}/n^\alpha$。由 Leibniz 判别法，$\sum a_n$ 收敛。而 $\sum a_n^2=\sum1/n^{2\alpha}$ 当且仅当 $\alpha>1/2$ 时收敛。由定理 6.2（2）（3），$\alpha>1/2$ 时乘积收敛，$\alpha\le1/2$ 时乘积发散到 $0$。又 $\prod(1+|a_n|)=\prod(1+1/n^\alpha)$ 当且仅当 $\alpha>1$ 收敛，故 $\alpha>1$ 时绝对收敛，$1/2<\alpha\le1$ 时条件收敛。

## 习题

1. 设 $p>0$，讨论级数 $\sum_{n=1}^{\infty}\left(\frac{(2n-1)!!}{(2n)!!}\right)^p$ 的敛散性。
2. 设 $\sum_{n=1}^{\infty}a_n$ 收敛。用 Abel 分部求和证明 $\lim_{n\to\infty}\frac{a_1+2a_2+\cdots+na_n}{n}=0$。
3. 设 $\sum a_n^2<+\infty$ 且 $\cos a_n\ne0$。证明无穷乘积 $\prod_{n=1}^{\infty}\cos a_n$ 收敛。

??? note "习题答案"
    **1.** 记 $a_n=\left(\frac{(2n-1)!!}{(2n)!!}\right)^p$，则 $\frac{a_n}{a_{n+1}}=\left(1+\frac1{2n+1}\right)^p=1+\frac{p}{2n+1}+O(n^{-2})$，故 $n\left(\frac{a_n}{a_{n+1}}-1\right)\to\frac p2$。由 Raabe 判别法，$p>2$ 时收敛，$p<2$ 时发散。$p=2$ 时 $\frac{a_n}{a_{n+1}}=1+\frac1n-\frac1{4n^2}+O(n^{-3})$，由 Gauss 判别法（$\mu=1$）发散。
    **2.** 记 $A_k=\sum_{j=1}^{k}a_j$。由 $a_k=A_k-A_{k-1}$ 及 Abel 分部求和，

    $$\sum_{k=1}^{n}ka_k=nA_n-\sum_{k=1}^{n-1}A_k.$$

    两边除以 $n$，并利用 $A_n\to A$ 与平均收敛 $\frac1n\sum_{k=1}^{n-1}A_k\to A$，即得极限为 $0$。
    **3.** 由 $\sum a_n^2<\infty$ 得 $a_n\to0$，故充分大时 $\cos a_n>0$ 且 $0<1-\cos a_n\le a_n^2/2$。令 $u_n=\cos a_n-1$，则 $\sum|u_n|<+\infty$，从而 $u_n\to0$ 且 $\sum u_n^2<+\infty$，于是 $\sum u_n$ 收敛；由定理 6.2（2），$\prod(1+u_n)=\prod\cos a_n$ 收敛。

## 相关页面

- [实数理论](real-numbers.md)：完备性与 Cauchy 准则，是所有级数判别的基础。
- [连续性与收敛性](continuity-convergence.md)：Cauchy 准则、绝对收敛重排与函数项级数一致收敛。
- [无穷级数与傅里叶展开](../calculus/series.md)：正项级数判别、幂级数与 Taylor、Fourier 展开的计算部分。
- [级数与收敛判别](../real-analysis/lebl-reals-sequences-series.md)：从另一条路线复习级数、比较判别与绝对收敛。
- [解析函数的级数表示](../math-physics/series.md)：复数项级数的绝对收敛与幂级数运算。
- [函数列与函数项级数](function-series.md) 与 [数列极限理论](sequence-limits.md)：级数判别在函数项与一致收敛中的延伸。
- [幂级数与 Taylor 级数](power-series-functions.md) 与 [Fourier 分析](fourier-analysis.md)：数项级数的判别法在幂级数与三角级数上的展开。
