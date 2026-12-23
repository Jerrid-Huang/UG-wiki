# Riemann 积分

积分把函数值按区间长度加权求和。要定义它，须先解决「每个小区间上取哪个函数值」的问题：Darboux 的做法是同时取下确界与上确界造两个和，以两者之差控制可积性。本页先定义分割与 Darboux 和、证明 $\varepsilon$ 判据以及连续函数、单调函数的可积性，再建立积分的基本性质与微积分基本定理（fundamental theorem of calculus），最后用换元与分部积分回到计算。

!!! tip "前置与后续"
    - 前置：[实数、绝对值与上确界](lebl-reals-sequences-supremum.md) 的确界原理与 $\varepsilon$ 判据；[连续与导数](lebl-continuity-derivative.md) 的定理 2.2（最值定理）、定理 2.3（介值定理）、定理 3.1（闭区间上连续即一致连续）与定理 4.2（中值定理）。
    - 后续：[测度与积分](measure-integral.md) 用本页的可积性判据过渡到 Lebesgue 积分；[数值积分与数值微分](../numerical-analysis/numerical-integration.md) 把 Darboux 和换成求积公式与误差估计。

本页总设 $a<b$，只在闭区间上的有界函数上定义积分，约定 $\int_u^u f=0$，$u>v$ 时 $\int_u^v f=-\int_v^u f$。

## 1. 分割、Darboux 和与可积性

要把函数值按长度加权求和，先把区间切成有限段；每段上函数值不唯一，于是用下确界与上确界各造一个和，分别从下方与上方逼近面积。

!!! abstract "定义 1.1（分割与 Darboux 和）"
    设 $[a,b]$ 为闭区间。有限点集 $P=\{x_0,x_1,\dots,x_n\}$ 若满足 $a=x_0<x_1<\cdots<x_n=b$，称 $P$ 为 $[a,b]$ 的**分割**（partition），记 $\Delta x_i=x_i-x_{i-1}$。对 $[a,b]$ 上的有界函数 $f$，令
    
    $$m_i=\inf\{f(x):x\in[x_{i-1},x_i]\},\qquad M_i=\sup\{f(x):x\in[x_{i-1},x_i]\},$$
    
    并称 $L(P,f)=\sum_{i=1}^{n}m_i\Delta x_i$ 为**下 Darboux 和**（lower Darboux sum），$U(P,f)=\sum_{i=1}^{n}M_i\Delta x_i$ 为**上 Darboux 和**（upper Darboux sum）。若分割 $\tilde P$ 满足 $P\subset\tilde P$，称 $\tilde P$ 为 $P$ 的**加细**（refinement）。

!!! abstract "定义 1.2（上、下积分与 Riemann 可积）"
    对 $[a,b]$ 上的有界函数 $f$，定义**下积分**与**上积分**
    
    $$\underline{\int_a^b f}=\sup\{L(P,f):P\text{ 是 }[a,b]\text{ 的分割}\},\qquad \overline{\int_a^b f}=\inf\{U(P,f):P\text{ 是 }[a,b]\text{ 的分割}\}.$$
    
    若两者相等，称 $f$ 在 $[a,b]$ 上 **Riemann 可积**（Riemann integrable），公共值记作 $\int_a^b f$；可积函数的全体记作 $\mathcal{R}[a,b]$。

!!! abstract "命题 1.1（Darboux 和的基本性质）"
    设 $f$ 在 $[a,b]$ 上有界。(i) 若 $\tilde P$ 是 $P$ 的加细，则 $L(P,f)\le L(\tilde P,f)$ 且 $U(\tilde P,f)\le U(P,f)$。(ii) 对任意两个分割 $P_1,P_2$，有 $L(P_1,f)\le U(P_2,f)$，从而 $\underline{\int_a^b f}\le\overline{\int_a^b f}$。

??? note "证明"
    **要证**：加细使下和不降、上和不升；任意下和不超过任意上和，且下积分不超过上积分。
    
    **已知**：定义 1.1、1.2；下确界与上确界的大小关系。
    
    **第一步（插入一个点）**：设 $P$ 在第 $i$ 段 $[x_{i-1},x_i]$ 中插入 $y$ 得 $\tilde P$。该段的下和由 $m_i(x_i-x_{i-1})$ 变为 $m'(y-x_{i-1})+m''(x_i-y)$，其中 $m',m''$ 是两个子区间上的下确界。子区间含于原区间，故 $m',m''\ge m_i$，新下和不小于旧下和；上确界方向相反，故新上和不大于旧上和。
    
    **第二步（一般加细）**：任何加细都由逐次插入有限个点得到，反复用第一步即得 $L(P,f)\le L(\tilde P,f)$ 与 $U(\tilde P,f)\le U(P,f)$。
    
    **第三步（共同加细）**：对任意 $P_1,P_2$，令 $\tilde P=P_1\cup P_2$，则 $L(P_1,f)\le L(\tilde P,f)\le U(\tilde P,f)\le U(P_2,f)$，其中中间一步由同一分割上 $m_i\le M_i$ 得到。固定 $P_2$ 对 $P_1$ 取上确界，再对 $P_2$ 取下确界，得 $\underline{\int_a^b f}\le\overline{\int_a^b f}$。
    
    **结论**：两条性质均成立。$\square$

最著名的反例是 **Dirichlet 函数**：$f(x)=1$（$x\in\mathbb{Q}$）、$f(x)=0$（$x\notin\mathbb{Q}$）。任何非退化小区间都同时含有理数与无理数，故一切分割上 $m_i=0$、$M_i=1$，从而 $L(P,f)=0$、$U(P,f)=b-a$，上、下积分不等。有界远不足以保证可积。

## 2. 可积判据与可积函数类

直接比较上、下积分要同时控制两个确界；更方便的判据只要求造出一个分割，使上和与下和之差任意小。它是下面所有可积性证明的入口。

!!! abstract "定理 2.1（可积的 $\varepsilon$ 判据）"
    设 $f$ 在 $[a,b]$ 上有界。则 $f\in\mathcal{R}[a,b]$ 当且仅当对每个 $\varepsilon>0$ 存在 $[a,b]$ 的分割 $P$ 使 $U(P,f)-L(P,f)<\varepsilon$。

??? note "证明"
    **要证**：两个方向的等价性。
    
    **已知**：定义 1.2，命题 1.1(ii)。
    
    **第一步（充分性）**：若对每个 $\varepsilon>0$ 都有这样的 $P$，则由命题 1.1(ii)
    
    $$0\le\overline{\int_a^b f}-\underline{\int_a^b f}\le U(P,f)-L(P,f)<\varepsilon,$$
    
    对一切 $\varepsilon>0$ 成立，故上、下积分相等。
    
    **第二步（必要性）**：设 $f\in\mathcal{R}[a,b]$，公共值为 $I$。由下积分是上确界，存在 $P_1$ 使 $L(P_1,f)>I-\varepsilon/2$；由上积分是下确界，存在 $P_2$ 使 $U(P_2,f)<I+\varepsilon/2$。
    
    **第三步（公共加细）**：令 $P=P_1\cup P_2$。由命题 1.1(i)，$L(P,f)\ge L(P_1,f)>I-\varepsilon/2$ 且 $U(P,f)\le U(P_2,f)<I+\varepsilon/2$，故 $U(P,f)-L(P,f)<\varepsilon$。
    
    **结论**：判据成立，它把两个确界的比较化归为一次分割上的估计。$\square$

!!! abstract "定理 2.2（连续函数可积）"
    若 $f:[a,b]\to\mathbb{R}$ 连续，则 $f\in\mathcal{R}[a,b]$。

??? note "证明"
    **要证**：对任意 $\varepsilon>0$ 存在分割使 $U(P,f)-L(P,f)<\varepsilon$。
    
    **已知**：[连续与导数](lebl-continuity-derivative.md) 的定理 2.2（最值定理）与定理 3.1（闭区间上连续即一致连续）；定理 2.1。
    
    **第一步（一致连续给出 $\delta$）**：任给 $\varepsilon>0$，由一致连续取 $\delta>0$，使 $|x-y|<\delta$ 时 $|f(x)-f(y)|<\varepsilon/(b-a)$。
    
    **第二步（均匀分割）**：取 $n$ 使 $(b-a)/n<\delta$，令 $x_i=a+i(b-a)/n$，得分割 $P$。
    
    **第三步（逐段估计）**：由最值定理，$m_i,M_i$ 分别在两点取到，这两点距离不超过 $\Delta x_i<\delta$，故 $M_i-m_i<\varepsilon/(b-a)$，于是
    
    $$U(P,f)-L(P,f)=\sum_{i=1}^{n}(M_i-m_i)\Delta x_i<\frac{\varepsilon}{b-a}(b-a)=\varepsilon.$$
    
    **结论**：由定理 2.1，$f\in\mathcal{R}[a,b]$。$\square$

!!! abstract "命题 2.1（单调函数可积）"
    若 $f:[a,b]\to\mathbb{R}$ **单调**（monotone，即 $x<y$ 时恒有 $f(x)\le f(y)$，或恒有 $f(x)\ge f(y)$），则 $f\in\mathcal{R}[a,b]$。

??? note "证明"
    **要证**：对任意 $\varepsilon>0$ 存在分割使 $U(P,f)-L(P,f)<\varepsilon$。
    
    **已知**：定义 1.1，定理 2.1。
    
    **第一步（不减情形）**：设 $f$ 单调不减。若 $f(a)=f(b)$，则 $f$ 为常数，任一分割都有 $U-L=0$。否则任给 $\varepsilon>0$，取 $n$ 使 $\frac{(b-a)(f(b)-f(a))}{n}<\varepsilon$，令 $x_i=a+i(b-a)/n$。此时 $m_i=f(x_{i-1})$、$M_i=f(x_i)$，故
    
    $$U(P,f)-L(P,f)=\frac{b-a}{n}\sum_{i=1}^{n}\big(f(x_i)-f(x_{i-1})\big)=\frac{(b-a)(f(b)-f(a))}{n}<\varepsilon.$$
    
    **第二步（不增情形）**：若 $f$ 单调不增，则 $-f$ 单调不减，且 $\sup(-f)=-\inf f$、$\inf(-f)=-\sup f$，故 $U(P,f)-L(P,f)=U(P,-f)-L(P,-f)$；对 $-f$ 用第一步即得同样的估计。
    
    **结论**：由定理 2.1，$f\in\mathcal{R}[a,b]$。$\square$

## 3. 积分的基本性质

积分上限函数要成为可导函数，证明中必须用到积分的区间可加性、界估计与常数平移；这些性质并不包含在定义 1.2 中，须由 Darboux 和直接验证。

!!! abstract "命题 3.1（子区间、可加性、界估计与常数平移）"
    设 $f\in\mathcal{R}[a,b]$。(i) 对任意 $a\le c<d\le b$，有 $f\in\mathcal{R}[c,d]$；(ii) 对 $c\in(a,b)$，有 $\int_a^b f=\int_a^c f+\int_c^b f$；(iii) 若 $|f|\le M$，则 $|\int_a^b f|\le M(b-a)$；(iv) 对任意 $\lambda\in\mathbb{R}$，$f-\lambda\in\mathcal{R}[a,b]$ 且 $\int_a^b(f-\lambda)=\int_a^b f-\lambda(b-a)$。

??? note "证明"
    **要证**：四条性质。
    
    **已知**：定义 1.2，命题 1.1(i)，定理 2.1。
    
    **第一步（子区间）**：任给 $\varepsilon>0$，取 $[a,b]$ 的分割 $P$ 使 $U(P,f)-L(P,f)<\varepsilon$，再加细使其含 $c,d$。限制到 $[c,d]$ 后，其上、下和之差是加细后全区间上、下和之差的一部分，故小于 $\varepsilon$；由定理 2.1 得 $f\in\mathcal{R}[c,d]$。
    
    **第二步（可加性）**：由第一步，$f$ 在 $[a,c]$ 与 $[c,b]$ 上可积。任给 $\varepsilon>0$，取这两段的分割 $P_1,P_2$，使各自 $U-L<\varepsilon$；合并得 $[a,b]$ 的分割 $P$，满足 $U(P,f)-L(P,f)<2\varepsilon$，且 $L(P_1,f)+L(P_2,f)\le\int_a^b f\le U(P_1,f)+U(P_2,f)$。两个子区间的积分和也夹在同一区间内，故它与 $\int_a^b f$ 之差小于 $2\varepsilon$；由 $\varepsilon$ 任意，得 $\int_a^b f=\int_a^c f+\int_c^b f$。
    
    **第三步（界）**：对任意分割 $P$，由 $m_i\ge -M$、$M_i\le M$ 得 $-M(b-a)\le L(P,f)\le U(P,f)\le M(b-a)$。由定义 1.2，$L(P,f)\le\int_a^b f\le U(P,f)$，故 $|\int_a^b f|\le M(b-a)$。又对 $f-\lambda$，每段的上、下确界分别是 $M_i-\lambda$、$m_i-\lambda$，故 $U(P,f-\lambda)=U(P,f)-\lambda(b-a)$、$L(P,f-\lambda)=L(P,f)-\lambda(b-a)$；由定义 1.2 得 (iv)。
    
    **结论**：四条性质成立。$\square$

## 4. 微积分基本定理与积分中值定理

微积分基本定理把「积分」与「求导」接上：第一形式用原函数计算积分，第二形式说明积分上限函数在 $f$ 的连续点可导且导数为 $f$。积分中值定理（mean value theorem for integrals）再由介值定理把平均值实现为某点的函数值；有了这些，计算积分才从「按定义求极限」变成「找原函数」。

!!! abstract "定理 4.1（微积分基本定理，第一形式）"
    设 $F:[a,b]\to\mathbb{R}$ 在 $[a,b]$ 上连续、在 $(a,b)$ 上可导，$f\in\mathcal{R}[a,b]$ 且 $f(x)=F'(x)$ 对一切 $x\in(a,b)$ 成立。则
    
    $$\int_a^b f=F(b)-F(a).$$

??? note "证明"
    **要证**：积分等于原函数在端点的增量。
    
    **已知**：命题 1.1(ii)，定义 1.2；[连续与导数](lebl-continuity-derivative.md) 的定理 4.2（中值定理）。
    
    **第一步（逐段用中值定理）**：取分割 $P=\{x_0,\dots,x_n\}$。在第 $i$ 段上对 $F$ 用中值定理，得 $c_i\in(x_{i-1},x_i)$ 使
    
    $$f(c_i)\Delta x_i=F'(c_i)(x_i-x_{i-1})=F(x_i)-F(x_{i-1}).$$
    
    **第二步（望远镜求和）**：对 $i$ 求和，右端等于 $F(b)-F(a)$；又 $m_i\le f(c_i)\le M_i$，故 $L(P,f)\le F(b)-F(a)\le U(P,f)$ 对一切分割 $P$ 成立。
    
    **第三步（取确界）**：由命题 1.1(ii) 与定义 1.2，$F(b)-F(a)$ 夹在下积分与上积分之间；$f$ 可积使两端都等于 $\int_a^b f$，故结论成立。
    
    **结论**：$\int_a^b f=F(b)-F(a)$。$\square$

!!! abstract "定理 4.2（微积分基本定理，第二形式）"
    设 $f\in\mathcal{R}[a,b]$，令 $F(x)=\int_a^x f$。则 $F$ 在 $[a,b]$ 上连续；若 $f$ 在 $c\in(a,b)$ 连续，则 $F$ 在 $c$ 可导且 $F'(c)=f(c)$。

??? note "证明"
    **要证**：$F$ 连续，且在 $f$ 的连续点处 $F'(c)=f(c)$。
    
    **已知**：定义 1.2，命题 3.1。设 $|f|\le M$。
    
    **第一步（界估计）**：对 $a\le y<x\le b$，由区间可加性得 $F(x)-F(y)=\int_y^x f$，再由命题 3.1(i)(iii) 得 $|F(x)-F(y)|\le M(x-y)$；交换 $x,y$ 同理，故 $F$ 在 $[a,b]$ 上连续。
    
    **第二步（差商与 $f(c)$ 之差）**：对 $h\ne0$ 且 $c+h\in[a,b]$，由区间可加性与命题 3.1(iv)（取 $\lambda=f(c)$）得
    
    $$\frac{F(c+h)-F(c)}{h}-f(c)=\frac{1}{h}\int_c^{c+h}\big(f(t)-f(c)\big)\,dt.$$
    
    **第三步（用连续性估计）**：任给 $\varepsilon>0$，取 $\delta>0$ 使 $|t-c|<\delta$ 时 $|f(t)-f(c)|<\varepsilon$。当 $0<|h|<\delta$ 且 $c+h\in[a,b]$ 时，$g=f-f(c)$ 在 $c$ 与 $c+h$ 之间可积（命题 3.1(i)(iv)），且 $|g|<\varepsilon$，由命题 3.1(iii)（对 $g$）并结合积分的方向约定，上式绝对值不超过 $\varepsilon$，故 $F'(c)=f(c)$。
    
    **结论**：$F$ 连续，且在 $f$ 的连续点处 $F'=f$。$\square$

!!! abstract "命题 4.1（积分中值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，则存在 $c\in[a,b]$ 使 $\int_a^b f=f(c)(b-a)$。

??? note "证明"
    **要证**：函数在区间上的平均值被某点的函数值取到。
    
    **已知**：定义 1.2，定理 2.2；[连续与导数](lebl-continuity-derivative.md) 的定理 2.2（最值定理）与定理 2.3（介值定理）。
    
    **第一步（夹住平均值）**：设 $m,M$ 是 $f$ 在 $[a,b]$ 上的最小值与最大值。对任意分割，$m(b-a)\le L(P,f)\le U(P,f)\le M(b-a)$，由定义 1.2 得 $m\le\frac{1}{b-a}\int_a^b f\le M$。
    
    **第二步（用介值定理）**：由介值定理，$f$ 在 $[a,b]$ 上取遍 $m$ 与 $M$ 之间的每个值，故存在 $c\in[a,b]$ 使 $f(c)=\frac{1}{b-a}\int_a^b f$。
    
    **结论**：$\int_a^b f=f(c)(b-a)$。$\square$

## 5. 换元与分部积分

**换元公式**（change of variables）与**分部积分**（integration by parts）分别是链式法则与乘积法则的积分版；有了定理 4.1，公式不必逐段从和式出发，只需对原函数求导并代端点。

!!! abstract "定理 5.1（换元公式）"
    设 $g:[a,b]\to\mathbb{R}$ 连续可导（$g'$ 存在且连续），$g([a,b])\subset(c,d)$，$f:[c,d]\to\mathbb{R}$ 连续。则
    
    $$\int_a^b f(g(x))g'(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du.$$

??? note "证明"
    **要证**：两个积分相等。
    
    **已知**：定理 4.1、4.2，定理 2.2；链式法则（[导数与中值定理](../calculus/single-variable-differential-derivative.md) 的定理 2.1）。
    
    **第一步（造原函数）**：令 $F(y)=\int_c^y f(u)\,du$，$y\in[c,d]$。由定理 4.2，$F$ 在 $(c,d)$ 上可导且 $F'=f$。
    
    **第二步（复合求导）**：由链式法则，$(F\circ g)'(x)=f(g(x))g'(x)$；右端连续，故属于 $\mathcal{R}[a,b]$（定理 2.2）。
    
    **第三步（用第一形式）**：
    
    $$\int_a^b f(g(x))g'(x)\,dx=F(g(b))-F(g(a))=\int_{g(a)}^{g(b)}f(u)\,du.$$
    
    **结论**：换元公式成立。$\square$

!!! abstract "命题 5.1（分部积分）"
    设 $F,G:[a,b]\to\mathbb{R}$ 连续可导。则
    
    $$\int_a^b F(x)G'(x)\,dx=F(b)G(b)-F(a)G(a)-\int_a^b F'(x)G(x)\,dx.$$

??? note "证明"
    **要证**：乘积法则的积分形式。
    
    **已知**：乘积求导公式（[导数与中值定理](../calculus/single-variable-differential-derivative.md) 的定理 2.2）；定理 2.2、4.1、4.2。
    
    **第一步（造原函数）**：令 $H(x)=F(x)G(x)-\int_a^x F'(t)G(t)\,dt$。$F'G$ 连续，故可积，由定理 4.2 得 $H$ 连续且 $H'(x)=F'(x)G(x)+F(x)G'(x)-F'(x)G(x)=F(x)G'(x)$。
    
    **第二步（用第一形式）**：由定理 4.1，$\int_a^b F(x)G'(x)\,dx=H(b)-H(a)$。
    
    **第三步（代入端点）**：$H(b)-H(a)=F(b)G(b)-F(a)G(a)-\int_a^b F'(x)G(x)\,dx$。
    
    **结论**：分部积分公式成立。$\square$

## 例题

!!! example "例 1（按定义计算 $\int_0^1 x\,dx$）"
    证明 $f(x)=x$ 在 $[0,1]$ 上可积，并求 $\int_0^1x\,dx$。

??? note "解答"
    **目标**：取均匀分割，算出 $L$、$U$ 的闭式，再令分割变细。
    
    **第一步（计算两个和）**：取 $x_i=i/n$。$f$ 递增，故 $m_i=(i-1)/n$、$M_i=i/n$，且
    
    $$U(P,f)-L(P,f)=\sum_{i=1}^{n}\frac{1}{n}\cdot\frac{1}{n}=\frac{1}{n}.$$
    
    **第二步（判据）**：任给 $\varepsilon>0$ 取 $n>1/\varepsilon$，即得 $U-L<\varepsilon$，由定理 2.1 可积。
    
    **第三步（求值）**：$L(P,f)=\sum_{i=1}^{n}\frac{i-1}{n^2}=\frac{n-1}{2n}\to\frac12$，又 $U=L+\frac1n\to\frac12$，故由定义 1.2，$\int_0^1x\,dx=\frac12$。$\square$

!!! example "例 2（条件边界：积分中值定理的连续性假设）"
    设 $f(x)=0$（$0\le x\le\frac12$）、$f(x)=1$（$\frac12<x\le1$）。证明 $f$ 在 $[0,1]$ 上可积，求 $\int_0^1f$，并说明不存在 $c\in[0,1]$ 使 $\int_0^1f=f(c)$。

??? note "解答"
    **目标**：计算积分并检验命题 4.1 的连续性条件不能去掉。
    
    **第一步（可积性）**：$f$ 单调不减，由命题 2.1，$f\in\mathcal{R}[0,1]$。
    
    **第二步（求值）**：由命题 3.1(ii)，$\int_0^1f=\int_0^{\frac12}f+\int_{\frac12}^1f$。在 $[0,\frac12]$ 上 $f\equiv0$，该段积分为 $0$；在 $(\frac12,1]$ 上 $f\equiv1$，取 $F(x)=x$，由定理 4.1 得 $\int_{\frac12}^1f=\frac12$。故 $\int_0^1f=\frac12$。
    
    **第三步（结论）**：对任意 $c\in[0,1]$，$f(c)$ 只能是 $0$ 或 $1$，均不等于 $\frac12$，故不存在这样的 $c$；连续性假设不能去掉。$\square$

## 习题

1. 用定理 4.1 计算 $\int_0^1 x^2\,dx$，用定理 5.1 计算 $\int_0^{\pi/2}\sin x\cos x\,dx$，用命题 5.1 计算 $\int_0^1 xe^x\,dx$。
2. 证明 Dirichlet 函数在 $[0,1]$ 上不可积，并说明定理 2.1 的判据为何不成立。

??? note "习题答案"
    **1.** $x^2$ 的原函数是 $x^3/3$，由定理 4.1 得 $\int_0^1x^2\,dx=\frac13$。令 $u=\sin x$，则 $du=\cos x\,dx$，$x$ 从 $0$ 到 $\pi/2$ 时 $u$ 从 $0$ 到 $1$，由定理 5.1 得 $\int_0^{\pi/2}\sin x\cos x\,dx=\int_0^1u\,du=\frac12$。取 $F(x)=x$、$G(x)=e^x$，由命题 5.1 得 $\int_0^1xe^x\,dx=e-(e-1)=1$。
    
    **2.** 任何非退化小区间都同时含有理数与无理数，故对一切分割 $m_i=0$、$M_i=1$，$L(P,f)=0$、$U(P,f)=1$。于是不存在使 $U-L<\varepsilon$ 的分割，定理 2.1 的判据不成立；等价地，下积分为 $0$、上积分为 $1$。

## 相关页面

- [连续与导数](lebl-continuity-derivative.md)：一致连续、最值定理、介值定理与中值定理是本页定理 2.2、定理 4.1 与命题 4.1 的依据。
- [测度与积分](measure-integral.md)：把 Darboux 和与区间长度换成 Lebesgue 测度，本页的 Riemann 积分是它的前置。
- [复积分与 Cauchy 定理](../math-physics/integration.md)：把区间上的积分推广到复平面路径，可与本页的积分定义、积分估计和基本定理对照。