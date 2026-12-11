# Riemann 积分

积分是「把函数值按长度加权求和」的极限；难点在于每个小区间上该取哪个函数值。Darboux 的办法是同时用最小值与最大值各算一次，把可积性定义为上、下积分相等。本页先定义分割与 Darboux 和，给出可积的 $\varepsilon$ 判据与连续函数的可积性，再证明微积分基本定理与积分中值定理，最后用换元、分部积分回到计算。

!!! tip "前置与后续"
    前置：[连续与导数](lebl-continuity-derivative.md) 中的最值定理、一致连续与中值定理，以及[实数、序列与级数](lebl-reals-sequences.md) 中的上、下确界。后续：数值实现见[数值积分与数值微分](../numerical-analysis/numerical-integration.md)，复积分见[复积分与 Cauchy 定理](../math-physics/integration.md)，积分方程视角见[常微分方程](../ode/index.md)。

## 1. 分割与 Darboux 和

要按长度加权求和，就得先把区间切成有限段；每段上 $f$ 的值不唯一，于是用下确界与上确界各造一个和，两者分别从下方和上方逼近「面积」。

!!! abstract "定义 1.1（分割与 Darboux 和）"
    设 $[a,b]$ 为闭区间。有限点集 $P=\{x_0,x_1,\dots,x_n\}$ 若满足 $a=x_0<x_1<\cdots<x_n=b$，称 $P$ 为 $[a,b]$ 的**分割**（partition），记 $\Delta x_i=x_i-x_{i-1}$。对 $[a,b]$ 上的有界函数 $f$，令
    
    $$m_i=\inf\{f(x):x\in[x_{i-1},x_i]\},\qquad M_i=\sup\{f(x):x\in[x_{i-1},x_i]\},$$
    
    并称 $L(P,f)=\sum_{i=1}^{n}m_i\Delta x_i$ 为**下 Darboux 和**，$U(P,f)=\sum_{i=1}^{n}M_i\Delta x_i$ 为**上 Darboux 和**。

!!! abstract "定义 1.2（上、下积分与 Riemann 可积）"
    对 $[a,b]$ 上的有界函数 $f$，定义**下积分**与**上积分**
    
    $$\underline{\int_a^b f}=\sup\{L(P,f):P\text{ 是 }[a,b]\text{ 的分割}\},\qquad \overline{\int_a^b f}=\inf\{U(P,f):P\text{ 是 }[a,b]\text{ 的分割}\}.$$
    
    若两者相等，称 $f$ 在 $[a,b]$ 上 **Riemann 可积**，公共值记作 $\int_a^b f$；可积函数的全体记作 $\mathcal{R}[a,b]$。

!!! abstract "命题 1.1（加细的单调性）"
    设 $P$ 是 $[a,b]$ 的分割，$\tilde P$ 是 $P$ 的加细（即 $P\subset\tilde P$），则 $L(P,f)\le L(\tilde P,f)$ 且 $U(\tilde P,f)\le U(P,f)$。

??? note "证明"
    **要证**：加细之后下和不降、上和不升。
    
    **已知**：定义 1.1；下确界的单调性——若 $A\subset B$，则 $\inf A\ge\inf B$。
    
    **第一步（只插入一个点）**：设 $\tilde P$ 由 $P$ 在第 $i$ 段 $[x_{i-1},x_i]$ 中插入 $y$ 得到。该段的下和从 $m_i(x_i-x_{i-1})$ 变为 $m'(y-x_{i-1})+m''(x_i-y)$，其中 $m'$、$m''$ 是两个子区间的下确界；由于子区间含于原区间，$m'\ge m_i$、$m''\ge m_i$，故新的下和不小于旧的。
    
    **第二步（一般加细）**：任何加细都可由逐次插入有限个点得到，每一步下和都不降，故 $L(P,f)\le L(\tilde P,f)$。
    
    **第三步（上和的对应结论）**：同样地，子区间上的上确界不大于原区间的上确界，故每插入一点上和不升。
    
    **结论**：$L(P,f)\le L(\tilde P,f)$ 且 $U(\tilde P,f)\le U(P,f)$。$\square$

!!! abstract "命题 1.2（下和总不超过上和）"
    设 $f$ 在 $[a,b]$ 上有界。对 $[a,b]$ 的任意两个分割 $P_1,P_2$ 有 $L(P_1,f)\le U(P_2,f)$；从而下积分不超过上积分。

??? note "证明"
    **要证**：任意下和不超过任意上和，且 $\underline{\int_a^b f}\le\overline{\int_a^b f}$。
    
    **已知**：命题 1.1（加细）；同分割上 $m_i\le M_i$ 故 $L(P,f)\le U(P,f)$；上确界是最小上界、下确界是最大下界。
    
    **第一步（取公共加细）**：令 $\tilde P=P_1\cup P_2$，它同时是 $P_1$ 与 $P_2$ 的加细，故由命题 1.1 得 $L(P_1,f)\le L(\tilde P,f)\le U(\tilde P,f)\le U(P_2,f)$。
    
    **第二步（对下和取上确界）**：固定 $P_2$，上式对一切 $P_1$ 成立，故 $\sup_{P_1}L(P_1,f)\le U(P_2,f)$，即 $\underline{\int_a^b f}\le U(P_2,f)$。
    
    **第三步（对上和取下确界）**：再对一切 $P_2$ 取下确界，得 $\underline{\int_a^b f}\le\overline{\int_a^b f}$。
    
    **结论**：下和永不超过上和，且下积分不超过上积分。$\square$

最重要的一类反例是**Dirichlet 函数**：$f(x)=1$（$x\in\mathbb{Q}$）、$f(x)=0$（$x\notin\mathbb{Q}$）。任何小区间都同时含有理数与无理数，故对一切分割 $m_i=0$、$M_i=1$，于是 $L(P,f)=0$、$U(P,f)=b-a$，上、下积分不等，$f$ 不可积。有界远不足以保证可积。

## 2. 可积判据与可积函数类

把「上、下积分相等」直接当成判据不便验证，因为要比较两个确界。下面的判据只要求造出一个分割，使上和与下和之差任意小——这是全部可积性证明的入口。

!!! abstract "定理 2.1（可积的 $\varepsilon$ 判据）"
    设 $f$ 在 $[a,b]$ 上有界。则 $f\in\mathcal{R}[a,b]$ 当且仅当对每个 $\varepsilon>0$ 存在 $[a,b]$ 的分割 $P$ 使 $U(P,f)-L(P,f)<\varepsilon$。

??? note "证明"
    **要证**：两个方向的等价性。
    
    **已知**：定义 1.2；命题 1.2；下积分是 $\{L(P,f)\}$ 的上确界、上积分是 $\{U(P,f)\}$ 的下确界。
    
    **第一步（充分性）**：若每个 $\varepsilon>0$ 都有这样的 $P$，则由命题 1.2 得
    
    $$0\le\overline{\int_a^b f}-\underline{\int_a^b f}\le U(P,f)-L(P,f)<\varepsilon,$$
    
    对一切 $\varepsilon$ 成立，故上、下积分相等。
    
    **第二步（必要性，从上方逼近）**：设 $f$ 可积、公共值为 $I$。由下积分的定义，存在 $P_1$ 使 $L(P_1,f)>I-\varepsilon/2$；由上积分的定义，存在 $P_2$ 使 $U(P_2,f)<I+\varepsilon/2$。
    
    **第三步（公共加细）**：令 $P=P_1\cup P_2$，由命题 1.1 得 $L(P,f)\ge L(P_1,f)>I-\varepsilon/2$ 与 $U(P,f)\le U(P_2,f)<I+\varepsilon/2$，故 $U(P,f)-L(P,f)<\varepsilon$。
    
    **结论**：判据成立，它把两个确界的比较化归为一次分割上的估计。$\square$

!!! abstract "定理 2.2（连续函数可积）"
    若 $f:[a,b]\to\mathbb{R}$ 连续，则 $f\in\mathcal{R}[a,b]$。

??? note "证明"
    **要证**：存在分割使 $U(P,f)-L(P,f)<\varepsilon$。
    
    **已知**：$[a,b]$ 上的连续函数一致连续（第 2 页定理 3.1）；最值定理（第 2 页定理 2.2）。
    
    **第一步（一致连续给出 $\delta$）**：任给 $\varepsilon>0$，取 $\delta>0$ 使 $|x-y|<\delta$ 时 $|f(x)-f(y)|<\varepsilon/(b-a)$。
    
    **第二步（均匀分割）**：取 $n$ 使 $(b-a)/n<\delta$，令 $x_i=a+i(b-a)/n$，得分割 $P$，每段长 $\Delta x_i=(b-a)/n$。
    
    **第三步（逐段估计）**：由最值定理，$m_i$、$M_i$ 在某两点取到，而这两点距离不超过 $\Delta x_i<\delta$，故 $M_i-m_i<\varepsilon/(b-a)$，于是
    
    $$U(P,f)-L(P,f)=\sum_{i=1}^{n}(M_i-m_i)\Delta x_i<\frac{\varepsilon}{b-a}(b-a)=\varepsilon.$$
    
    **结论**：由定理 2.1，$f$ 在 $[a,b]$ 上可积。$\square$

!!! abstract "命题 2.1（更多可积函数类）"
    设 $f$ 在 $[a,b]$ 上有界。(i) 若 $f$ 只有有限个不连续点，则 $f\in\mathcal{R}[a,b]$；(ii) 若 $f$ 单调，则 $f\in\mathcal{R}[a,b]$。
    
    证明思路：(i) 把每个不连续点的邻域留成很短的区间，这些区间上 $U-L$ 用 $2M$ 乘总长度控制；其余部分上 $f$ 一致连续，照定理 2.2 的办法处理。(ii) 取均匀分割，单调性使 $U(P,f)-L(P,f)=\frac{(f(b)-f(a))(b-a)}{n}$，取 $n$ 充分大即可。两者都归结为定理 2.1。

## 3. 微积分基本定理

微积分基本定理把「积分」与「求导」这两件看似无关的事接上：第一形式说积分可以用原函数算，第二形式说积分上限函数就是原函数。有了它，计算积分才从「按定义求极限」变成「找原函数」。

!!! abstract "定理 3.1（微积分基本定理，第一形式）"
    设 $F:[a,b]\to\mathbb{R}$ 连续、在 $(a,b)$ 上可导，$f\in\mathcal{R}[a,b]$ 且 $f(x)=F'(x)$ 对一切 $x\in(a,b)$ 成立，则
    
    $$\int_a^b f=F(b)-F(a).$$

??? note "证明"
    **要证**：积分等于原函数在端点的增量。
    
    **已知**：中值定理（第 2 页定理 4.2）；定义 1.1、1.2；$f$ 可积。
    
    **第一步（每段用中值定理）**：取分割 $P=\{x_0,\dots,x_n\}$，在第 $i$ 段上对 $F$ 用中值定理，得 $c_i\in(x_{i-1},x_i)$ 使
    
    $$f(c_i)\Delta x_i=F'(c_i)(x_i-x_{i-1})=F(x_i)-F(x_{i-1}).$$
    
    **第二步（望远镜求和）**：对 $i$ 求和，右端只剩 $F(b)-F(a)$；又 $m_i\le f(c_i)\le M_i$，故 $L(P,f)\le F(b)-F(a)\le U(P,f)$ 对一切分割 $P$ 成立。
    
    **第三步（取确界）**：对一切 $P$ 取上确界与下确界，得 $\underline{\int_a^b f}\le F(b)-F(a)\le\overline{\int_a^b f}$；$f$ 可积使两端都等于 $\int_a^b f$。
    
    **结论**：$\int_a^b f=F(b)-F(a)$，这正是用原函数计算积分的依据。$\square$

!!! abstract "定理 3.2（微积分基本定理，第二形式）"
    设 $f\in\mathcal{R}[a,b]$，令 $F(x)=\int_a^x f$。则 $F$ 在 $[a,b]$ 上连续；若 $f$ 在 $c\in[a,b]$ 连续，则 $F$ 在 $c$ 可导且 $F'(c)=f(c)$。

??? note "证明"
    **要证**：$F$ 连续，且在 $f$ 的连续点处 $F'(c)=f(c)$。
    
    **已知**：定义 1.2；$f$ 有界，设 $|f|\le M$；积分的区间可加性与估计 $|\int_y^x f|\le M|x-y|$；$f$ 在 $c$ 连续。
    
    **第一步（Lipschitz 连续）**：对 $y<x$ 有 $F(x)-F(y)=\int_y^x f$，故 $|F(x)-F(y)|\le M(x-y)$；$x<y$ 时同理，故 $F$ 一致连续。
    
    **第二步（写成差商与 $f(c)$ 之差）**：对 $h\ne0$，由 $f(c)$ 是常数得
    
    $$\frac{F(c+h)-F(c)}{h}-f(c)=\frac{1}{h}\int_c^{c+h}\big(f(t)-f(c)\big)\,dt.$$
    
    **第三步（用连续性估计）**：任给 $\varepsilon>0$，取 $\delta>0$ 使 $|t-c|<\delta$ 时 $|f(t)-f(c)|<\varepsilon$；则 $0<|h|<\delta$ 时上式绝对值不超过 $\varepsilon$。
    
    **结论**：$F'(c)=f(c)$，即积分上限函数是 $f$ 的一个原函数。$\square$

!!! abstract "命题 3.1（积分中值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，则存在 $c\in[a,b]$ 使 $\int_a^b f=f(c)(b-a)$。

??? note "证明"
    **要证**：平均值被某点的函数值取到。
    
    **已知**：最值定理（第 2 页定理 2.2）；介值定理（第 2 页定理 2.3）；$m(b-a)\le\int_a^b f\le M(b-a)$。
    
    **第一步（夹住平均值）**：设 $m$、$M$ 是 $f$ 在 $[a,b]$ 上的最小值与最大值，则 $m\le\frac{1}{b-a}\int_a^b f\le M$。
    
    **第二步（介值定理）**：取 $x_m,x_M$ 使 $f(x_m)=m$、$f(x_M)=M$。若 $m=M$，$f$ 为常数，任取 $c$；否则平均值严格介于 $m$ 与 $M$ 之间，对 $f$ 在 $x_m$ 与 $x_M$ 之间用介值定理，得 $c$ 使 $f(c)=\frac{1}{b-a}\int_a^b f$。
    
    **结论**：$\int_a^b f=f(c)(b-a)$，所以积分可以读成「某点的函数值乘以区间长度」。$\square$

## 4. 换元与分部积分

换元与分部积分是基本定理的两个推论：前者是链式法则的积分版，后者是乘积法则的积分版。

!!! abstract "定理 4.1（换元公式）"
    设 $g:[a,b]\to\mathbb{R}$ 连续可导，$f:[c,d]\to\mathbb{R}$ 连续且 $g([a,b])\subset[c,d]$，则
    
    $$\int_a^b f(g(x))g'(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du.$$

??? note "证明"
    **要证**：两个积分相等。
    
    **已知**：定理 3.2（积分上限函数的导数是 $f$）；链式法则；定理 3.1（第一形式）；连续函数可积（定理 2.2）。
    
    **第一步（造原函数）**：令 $F(y)=\int_{g(a)}^{y}f(u)\,du$，由定理 3.2 得 $F'(y)=f(y)$。
    
    **第二步（复合求导）**：由链式法则，$(F\circ g)'(x)=F'(g(x))g'(x)=f(g(x))g'(x)$。
    
    **第三步（第一形式）**：
    
    $$\int_a^b f(g(x))g'(x)\,dx=F(g(b))-F(g(a))=\int_{g(a)}^{g(b)}f(u)\,du.$$
    
    **结论**：换元公式成立，其中 $g'$ 连续保证被积函数可积。$\square$

!!! abstract "命题 4.1（分部积分）"
    设 $F$、$G$ 在 $[a,b]$ 上连续可导，则
    
    $$\int_a^b F(x)G'(x)\,dx=F(b)G(b)-F(a)G(a)-\int_a^b F'(x)G(x)\,dx.$$

??? note "证明"
    **要证**：乘积法则的积分形式。
    
    **已知**：乘积法则 $(FG)'=F'G+FG'$；定理 3.1（第一形式）；$F'G$ 与 $FG'$ 连续故可积。
    
    **第一步（对乘积用第一形式）**：$\int_a^b (FG)'(x)\,dx=F(b)G(b)-F(a)G(a)$。
    
    **第二步（拆开左边）**：由乘积法则，左边等于 $\int_a^b F'(x)G(x)\,dx+\int_a^b F(x)G'(x)\,dx$。
    
    **第三步（移项）**：把第一项移到右边即得所求等式。
    
    **结论**：分部积分公式成立，它是把「难积的 $FG'$」换成「易积的 $F'G$」的工具。$\square$

## 例题

!!! example "例 1（用 Darboux 和直接算 $\int_0^1 x\,dx$）"
    证明 $f(x)=x$ 在 $[0,1]$ 上可积，并求 $\int_0^1 x\,dx$。

??? note "解答"
    **目标**：取均匀分割，算出 $L$、$U$ 的闭式再取极限。
    
    取 $x_i=i/n$，则 $m_i=x_{i-1}$、$M_i=x_i$，且 $U-L=\sum_{i=1}^n(x_i-x_{i-1})\frac{1}{n}=\frac{1}{n}\to0$，由定理 2.1 可积。又 $L=\sum_{i=1}^n\frac{i-1}{n^2}=\frac{n-1}{2n}\to\frac12$，$U=L+\frac1n\to\frac12$，故 $\int_0^1 x\,dx=\frac12$。$\square$

!!! example "例 2（用基本定理解积分）"
    计算 $\int_1^4\frac{1}{\sqrt x}\,dx$ 与 $\int_0^1 x^2\,dx$。

??? note "解答"
    **目标**：找出原函数再用定理 3.1。
    
    $\frac{1}{\sqrt x}$ 的原函数是 $2\sqrt x$，故 $\int_1^4\frac{1}{\sqrt x}\,dx=2\sqrt4-2\sqrt1=2$。$x^2$ 的原函数是 $x^3/3$，故 $\int_0^1 x^2\,dx=\frac13-0=\frac13$。两个结果都与例 1 的「按定义求」形成对照：基本定理把极限运算换成了代值。$\square$

!!! example "例 3（换元与分部各一例）"
    计算 $\int_0^1 xe^{x^2}\,dx$，再用分部积分计算 $\int_0^1 xe^x\,dx$。

??? note "解答"
    **目标**：第一式用定理 4.1，第二式用命题 4.1。
    
    **换元**：令 $u=x^2$，则 $du=2x\,dx$，$x$ 从 $0$ 到 $1$ 时 $u$ 从 $0$ 到 $1$，故 $\int_0^1 xe^{x^2}\,dx=\frac12\int_0^1 e^u\,du=\frac{e-1}{2}$。
    
    **分部**：取 $F(x)=x$、$G(x)=e^x$，则 $\int_0^1 xe^x\,dx=[xe^x]_0^1-\int_0^1 e^x\,dx=e-(e-1)=1$。$\square$

## 习题

1. 证明 Dirichlet 函数在 $[0,1]$ 上不可积，并说明是哪一条判据失效。
2. 用 $\varepsilon$ 判据证明 $f(x)=x^2$ 在 $[0,1]$ 上可积。
3. 用换元法计算 $\int_0^{\pi/2}\sin x\cos x\,dx$，并说明它与 $\int_0^1 u\,du$ 的关系。

??? note "习题答案"
    **1.** 任何小区间都同时含有理数与无理数，故对一切分割 $m_i=0$、$M_i=1$，于是 $L(P,f)=0$、$U(P,f)=1$，上和与下和之差恒为 $1$，定理 2.1 的 $\varepsilon$ 判据不成立；等价地，下积分为 $0$、上积分为 $1$。
    
    **2.** 取均匀分割 $x_i=i/n$。$f$ 递增，故 $m_i=x_{i-1}^2$、$M_i=x_i^2$，于是 $U-L=\sum_{i=1}^n(x_i^2-x_{i-1}^2)\frac1n=\frac1n(1-0)=\frac1n$。任给 $\varepsilon>0$ 取 $n>1/\varepsilon$ 即得 $U-L<\varepsilon$，由定理 2.1 可积（事实上 $\int_0^1 x^2\,dx=\frac13$）。
    
    **3.** 令 $u=\sin x$，则 $du=\cos x\,dx$，$x$ 从 $0$ 到 $\pi/2$ 时 $u$ 从 $0$ 到 $1$，故原式 $=\int_0^1 u\,du=\frac12$。这正是换元公式把被积表达式化成了 $u$ 的简单积分。

## 相关页面

- [连续与导数](lebl-continuity-derivative.md)：一致连续给出可积性，中值定理给出基本定理的证明。
- [实数、序列与级数](lebl-reals-sequences.md)：Darboux 和的上、下确界与 $\varepsilon$ 判据都在那里建立。
- [数值积分与数值微分](../numerical-analysis/numerical-integration.md)：把 Darboux 和换成可计算的求积公式与误差估计。
- [复积分与 Cauchy 定理](../math-physics/integration.md)：实积分在复平面上的对应物，基本定理变成 Cauchy 积分公式。
- [常微分方程](../ode/index.md)：基本定理把 $F'=f$ 的解写成积分，是一阶方程解的存在性入口。

## 教材出处

教材：*Basic Analysis I: Introduction to Real Analysis, Volume I*（Jiří Lebl，version 6.3，CC BY-NC-SA），第 5 章“The Riemann Integral”§5.1–5.3，PDF p.181–206。