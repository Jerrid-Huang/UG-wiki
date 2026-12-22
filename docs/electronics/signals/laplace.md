# 拉普拉斯变换

傅里叶变换只在虚轴上考察信号，对指数增长的信号可能不存在；把复频率 $s=\sigma+\mathrm{j}\omega$ 从 $\mathrm{j}\omega$ 推广到整个 $s$ 平面，就得到拉普拉斯变换（Laplace transform）。它相当于先给信号乘上实指数 $\mathrm{e}^{-\sigma t}$ 再看傅里叶变换，因而能处理更广的一类信号，并把卷积、微分与系统运算化成 $s$ 域代数运算。本页依次讨论双边（two-sided）变换与收敛域、性质、反变换、零极点几何求值、系统函数与因果/稳定判据、单边变换与初值问题；离散时间对应与数学侧留数计算见文末链接。

!!! tip "前置与后续"
    前置：[信号与系统基本概念](basic-concepts.md)中的基本信号、[LTI 系统与卷积](lti-convolution.md)中的卷积与单位冲激响应、[连续时间傅里叶变换](ctft.md)中的反演与频率响应。后续：[z 变换](z-transform.md)与[线性反馈系统与状态空间](feedback.md)；电路中的 s 域建模见[动态电路的 s 域分析](../circuits/s-domain.md)，数学侧的复积分与留数视角见[拉普拉斯变换（数学物理）](../../math/math-physics/laplace-transform.md)。

## 1. 双边拉普拉斯变换与收敛域

指数增长信号的傅里叶积分发散，但乘上衰减因子 $\mathrm{e}^{-\sigma t}$ 后可能收敛。把 $s=\sigma+\mathrm{j}\omega$ 允许为任意复数，相当于先作实指数加权再看傅里叶变换；下面先定义双边变换与收敛域，并说明收敛域为什么必为竖带。

!!! abstract "定义 1.1（双边拉普拉斯变换与收敛域）"
    连续时间信号 $x(t)$ 的双边（two-sided）拉普拉斯变换（Laplace transform）定义为

    $$X(s)=\int_{-\infty}^{\infty}x(t)\mathrm{e}^{-st}\,\mathrm{d}t,\qquad s=\sigma+\mathrm{j}\omega,$$

    其中 $\mathrm{j}$ 为虚数单位。使积分绝对收敛的 $s$ 的集合称为**收敛域**（region of convergence，ROC）。当 $s=\sigma+\mathrm{j}\omega$ 时，

    $$X(\sigma+\mathrm{j}\omega)=\int_{-\infty}^{\infty}\left[x(t)\mathrm{e}^{-\sigma t}\right]\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t,$$

    即 $x(t)\mathrm{e}^{-\sigma t}$ 的傅里叶变换；若整条虚轴 $\operatorname{Re}s=0$ 位于 ROC 内，则 $X(\mathrm{j}\omega)$ 就是 $x(t)$ 的傅里叶变换。

!!! abstract "定理 1.1（ROC 的竖带结构）"
    若 $X(s)$ 在 $s_0=\sigma_0+\mathrm{j}\omega_0$ 处绝对收敛，则整条竖线 $\operatorname{Re}s=\sigma_0$ 都在 ROC 内；若 $\sigma_1<\sigma_2$ 对应的两条竖线都在 ROC 内，则其间所有竖线也在 ROC 内。因此 ROC 是平行于虚轴的一条竖带（可退化为半平面、全平面或空集），只取决于 $\operatorname{Re}s$。

??? note "证明"
    **要证**：ROC 在竖直方向不变，且其对应的实部集合是区间，因而是一条竖带。

    **已知**：$X(s)$ 在 ROC 内绝对收敛，即 $\int_{-\infty}^{\infty}|x(t)|\mathrm{e}^{-\sigma t}\,\mathrm{d}t<\infty$；ROC 为使该积分有限的 $s=\sigma+\mathrm{j}\omega$ 的集合。

    **第一步（比较被积函数的绝对值）**：对固定的 $\sigma_0$ 与任意 $\omega$，

    $$|x(t)\mathrm{e}^{-(\sigma_0+\mathrm{j}\omega)t}|=|x(t)|\mathrm{e}^{-\sigma_0 t},$$

    右端与 $\omega$ 无关。由 $s_0$ 在 ROC 内可知 $\int |x(t)|\mathrm{e}^{-\sigma_0 t}\,\mathrm{d}t<\infty$，故整条竖线 $\operatorname{Re}s=\sigma_0$ 在 ROC 内。

    **第二步（对中间实部作分段估计）**：若 $\sigma_1<\sigma<\sigma_2$ 且 $\sigma_1,\sigma_2$ 都在 ROC 内，则对 $t\ge0$ 有 $\mathrm{e}^{-\sigma t}\le\mathrm{e}^{-\sigma_1 t}$，对 $t<0$ 有 $\mathrm{e}^{-\sigma t}\le\mathrm{e}^{-\sigma_2 t}$，于是

    $$\int_{-\infty}^{\infty}|x(t)|\mathrm{e}^{-\sigma t}\,\mathrm{d}t\le\int_{-\infty}^{0}|x(t)|\mathrm{e}^{-\sigma_2 t}\,\mathrm{d}t+\int_{0}^{\infty}|x(t)|\mathrm{e}^{-\sigma_1 t}\,\mathrm{d}t<\infty.$$

    **结论**：ROC 中实部集合为区间，且对每个实部包含整条竖线，故 ROC 为一条竖带。 $\square$

!!! abstract "基本变换对与 ROC"
    常用基本变换对如下（$a$ 为实常数；$u(t)$ 为单位阶跃）：
    - $u(t)\leftrightarrow1/s$，$\operatorname{Re}s>0$；
    - $\mathrm{e}^{-at}u(t)\leftrightarrow1/(s+a)$，$\operatorname{Re}s>-a$；
    - $-\mathrm{e}^{-at}u(-t)\leftrightarrow1/(s+a)$，$\operatorname{Re}s<-a$；
    - $\frac{t^{k-1}}{(k-1)!}\mathrm{e}^{-at}u(t)\leftrightarrow1/(s+a)^k$，$\operatorname{Re}s>-a$，$k=1,2,\dots$。

例如 $\mathrm{e}^{-at}u(t)$ 与 $-\mathrm{e}^{-at}u(-t)$ 的代数式同为 $1/(s+a)$，ROC 却分别为 $\operatorname{Re}s>-a$ 与 $\operatorname{Re}s<-a$，因此有理变换必须同时给出零极点图（pole-zero plot）与 ROC 才能唯一确定信号。对有理 $X(s)=P(s)/Q(s)$（$P,Q$ 为多项式，先约去公因子），$Q$ 的根为极点（pole）、$P$ 的根为零点（zero）；ROC 不含极点，边界由极点或无穷远决定。对有有限极点的有理变换，右边信号（$t<T$ 时为零）的 ROC 为最右极点右侧的右半平面，左边信号（$t>T$ 时为零）的 ROC 为最左极点左侧的左半平面，双边信号的 ROC 为夹在相邻极点之间的竖带；无有限极点时 ROC 为整个平面。若 ROC 包含虚轴，则傅里叶变换存在；否则 $X(\mathrm{j}\omega)$ 只是代数延拓值。

## 2. 拉普拉斯变换的性质

拉普拉斯变换把时域运算化为代数运算；每条性质同时说明 ROC 如何变化。以下用 $R$ 表示 $x(t)\leftrightarrow X(s)$ 的 ROC、$R_k$ 表示 $x_k(t)\leftrightarrow X_k(s)$ 的 ROC；条目中的“包含”允许零极点相消使 ROC 扩大。

!!! abstract "性质（基本运算与 ROC 变化）"
    设 $x_k(t)\leftrightarrow X_k(s)$，ROC 为 $R_k$，则对实常数 $a_1,a_2$、实常数 $t_0$、复常数 $s_0$ 与非零实常数 $\alpha$：
    - 线性：$a_1x_1+a_2x_2\leftrightarrow a_1X_1+a_2X_2$，ROC 包含 $R_1\cap R_2$；
    - 时移：$x(t-t_0)\leftrightarrow \mathrm{e}^{-st_0}X(s)$，ROC 为 $R$；
    - $s$ 域平移：$\mathrm{e}^{s_0t}x(t)\leftrightarrow X(s-s_0)$，ROC 为 $R+\operatorname{Re}s_0$；
    - 尺度变换：$x(\alpha t)\leftrightarrow\frac{1}{|\alpha|}X(s/\alpha)$，ROC 为 $\{s:s/\alpha\in R\}$；
    - 卷积：$x_1*x_2\leftrightarrow X_1X_2$，ROC 包含 $R_1\cap R_2$。

!!! abstract "性质（微分、积分与初值定理）"
    设 $x(t)\leftrightarrow X(s)$，ROC 为 $R$。则：
    - 时域微分：$x'(t)\leftrightarrow sX(s)$，ROC 至少为 $R$（$s=0$ 处极点可被抵消而扩大）；
    - 时域积分：$\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau\leftrightarrow X(s)/s$，ROC 至少为 $R\cap\{\operatorname{Re}s>0\}$；
    - $s$ 域微分：$-tx(t)\leftrightarrow\frac{\mathrm{d}X(s)}{\mathrm{d}s}$，一般 $t^nx(t)\leftrightarrow(-1)^n\frac{\mathrm{d}^nX(s)}{\mathrm{d}s^n}$，ROC 为 $R$；
    - 初值定理：若 $x(t)=0$（$t<0$）且 $t=0$ 处不含冲激及其导数，则（当极限存在时）$x(0^+)=\lim_{s\to\infty}sX(s)$；
    - 终值定理：若 $x(t)=0$（$t<0$）、终值存在且 $sX(s)$ 的全部极点都在开左半平面，则 $\lim_{t\to\infty}x(t)=\lim_{s\to0}sX(s)$。

## 3. 反变换与选边规则

给定 $X(s)$ 与 ROC 后，反变换在理论上是一条平行于虚轴的围线积分；对有理函数，实际做法是部分分式展开并让 ROC 决定每一项取左向还是右向。先给出一般反演公式，再列出部分分式的选边规则。

!!! abstract "定理 3.1（反演公式）"
    若 $\sigma$ 位于 $X(s)$ 的 ROC 内，则

    $$x(t)=\frac{1}{2\pi \mathrm{j}}\int_{\sigma-\mathrm{j}\infty}^{\sigma+\mathrm{j}\infty}X(s)\mathrm{e}^{st}\,\mathrm{d}s,$$

    积分沿竖线 $\operatorname{Re}s=\sigma$ 从下到上，且积分线可在 ROC 内平移而不改变结果。

??? note "证明"
    **要证**：上述围线积分等于 $x(t)$。

    **已知**：(1) $X(\sigma+\mathrm{j}\omega)$ 是 $g(t)=x(t)\mathrm{e}^{-\sigma t}$ 的傅里叶变换；(2) $\sigma$ 在 ROC 内；(3) 傅里叶反演公式。

    **第一步（识别傅里叶反演）**：由 (1)(3)，

    $$g(t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}X(\sigma+\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega.$$

    **第二步（换元回 $s$）**：两边乘 $\mathrm{e}^{\sigma t}$，合并指数得 $\mathrm{e}^{(\sigma+\mathrm{j}\omega)t}=\mathrm{e}^{st}$，再令 $s=\sigma+\mathrm{j}\omega$、$\mathrm{d}s=\mathrm{j}\,\mathrm{d}\omega$，即得

    $$x(t)=\frac{1}{2\pi\mathrm{j}}\int_{\sigma-\mathrm{j}\infty}^{\sigma+\mathrm{j}\infty}X(s)\mathrm{e}^{st}\,\mathrm{d}s.$$

    **结论**：沿 ROC 内任一条竖线积分都能恢复 $x(t)$，移动积分线不改变结果。 $\square$

!!! abstract "部分分式与选边规则"
    设 $X(s)=P(s)/Q(s)$ 为有理真分式，分母在 $s=-a_i$ 处有互异一阶极点，则

    $$X(s)=\sum_i\frac{A_i}{s+a_i},\qquad A_i=\left.(s+a_i)X(s)\right|_{s=-a_i}.$$

    选边规则：ROC 位于极点 $-a_i$ 右侧（$\operatorname{Re}s>-a_i$）时，该项取右向 $A_i\mathrm{e}^{-a_it}u(t)$；ROC 位于其左侧时取左向 $-A_i\mathrm{e}^{-a_it}u(-t)$。若 ROC 为竖带，则位于竖带左侧（实部小于下边界）的极点取右向项、位于右侧（实部大于上边界）的极点取左向项，反变换为双边信号。重极点项 $A/(s+a)^k$ 在右向 ROC 下对应 $A\frac{t^{k-1}}{(k-1)!}\mathrm{e}^{-at}u(t)$，左向时取负号的对应左向信号 $-A\frac{t^{k-1}}{(k-1)!}\mathrm{e}^{-at}u(-t)$。若分子次数不低于分母次数，先作多项式除法，多项式部分对应 $t=0$ 处的冲激及其导数。

## 4. 零极点几何求值

有理变换可以因式分解为零极点因子的乘积。把 $s$ 取在虚轴上，每个因子就是一个从零点或极点指向 $\mathrm{j}\omega$ 的向量；向量长度之商与辐角之差给出 $|X(\mathrm{j}\omega)|$ 与相位，适合判断通带、峰值和衰减趋势。

!!! abstract "零极点图的几何求值"
    设 $X(s)=M\frac{\prod_i(s-\beta_i)}{\prod_j(s-a_j)}$，其中 $M$ 为常数，$\beta_i$ 为零点、$a_j$ 为极点，重零极点按重数重复计入。则在 $s=s_1$ 处

    $$|X(s_1)|=|M|\frac{\prod_i|s_1-\beta_i|}{\prod_j|s_1-a_j|},\qquad \arg X(s_1)=\arg M+\sum_i\arg(s_1-\beta_i)-\sum_j\arg(s_1-a_j),$$

    其中 $\arg$ 表示辐角；$s_1-\beta_i$ 是从零点 $\beta_i$ 指向 $s_1$ 的向量，$s_1-a_j$ 是从极点 $a_j$ 指向 $s_1$ 的向量。取 $s_1=\mathrm{j}\omega$ 时，若 ROC 包含虚轴，所得 $X(\mathrm{j}\omega)$ 就是 $x(t)$ 的傅里叶变换；若 ROC 不含虚轴，它只是代数延拓值。

    几何上，极点越靠近虚轴，$|X(\mathrm{j}\omega)|$ 在该极点对应的频率附近越尖锐；零点越靠近虚轴则压低附近响应。一阶 $X(s)=1/(s\tau+1)$（时间常数 $\tau>0$）在 $\omega=1/\tau$ 处降到低频值的 $1/\sqrt2$；二阶 $X(s)=\omega_n^2/(s^2+2\zeta\omega_n s+\omega_n^2)$（阻尼比 $\zeta$、自然频率 $\omega_n>0$）在 $0<\zeta<1/\sqrt2$ 时于 $\omega_n\sqrt{1-2\zeta^2}$ 处出现峰值；$X(s)=(s-a)/(s+a)$（$a>0$）满足 $|X(\mathrm{j}\omega)|=1$，只改变相位。

## 5. 系统函数、因果性与稳定性

卷积性质把时域卷积化为 $s$ 域乘法，于是线性时不变（LTI）系统可以用系统函数表示；$H(s)$ 的零极点与 ROC 共同编码输入输出关系、因果性和稳定性。频率响应、因果性与 BIBO 稳定性的判据各有前提，不能相互替代。

!!! abstract "定义 5.1（系统函数）"
    对单位冲激响应（impulse response）为 $h(t)$ 的 LTI 系统，其系统函数（system function）定义为

    $$H(s)=\int_{-\infty}^{\infty}h(t)\mathrm{e}^{-st}\,\mathrm{d}t,$$

    即 $h(t)$ 的双边拉普拉斯变换，其 ROC 为上式绝对收敛的 $s$ 的集合。若输入 $x(t)$、输出 $y(t)$ 的双边变换分别为 $X(s)$、$Y(s)$，则 $Y(s)=H(s)X(s)$，其 ROC 至少包含 $H$ 与 $X$ 的 ROC 的交集。若 $s$ 在 ROC 内，$\mathrm{e}^{st}$ 是系统的特征函数，输入 $\mathrm{e}^{st}$ 时输出为 $H(s)\mathrm{e}^{st}$；若 ROC 包含虚轴，则 $H(\mathrm{j}\omega)$ 为频率响应（frequency response）。

!!! abstract "由微分方程求系统函数"
    设系统输入为 $x(t)$、输出为 $y(t)$，常系数微分方程为

    $$\sum_{k=0}^{N}a_k\frac{\mathrm{d}^k y(t)}{\mathrm{d}t^k}=\sum_{k=0}^{M}b_k\frac{\mathrm{d}^k x(t)}{\mathrm{d}t^k},$$

    其中 $a_k,b_k$ 为实常数，$N,M$ 为非负整数。在线性时不变系统的初始松弛（initial rest，即零状态）条件下，

    $$H(s)=\frac{\sum_{k=0}^{M}b_ks^k}{\sum_{k=0}^{N}a_ks^k}.$$

    分母的根为极点、分子的根为零点；微分方程本身不能确定 ROC，必须由因果性、稳定性等信息选定。

!!! abstract "因果性判据"
    LTI 系统因果（causal）当且仅当 $h(t)=0$（$t<0$）。对有理系统函数 $H(s)$（分子分母先约去公因子），因果性等价于 ROC 位于最右极点右侧（无有限极点时为整个平面），反因果等价于 ROC 位于最左极点左侧。仅由“ROC 是某个右半平面”只能断定 $h$ 为右边信号，不能断定它在 $t<0$ 为零：$H(s)=\mathrm{e}^s/(s+1)$ 取 ROC $\operatorname{Re}s>-1$ 时 $h(t)=\mathrm{e}^{-(t+1)}u(t+1)$，在 $-1<t<0$ 非零。

!!! abstract "稳定性判据"
    LTI 系统有界输入有界输出（bounded-input bounded-output，BIBO）稳定，当且仅当 $h(t)$ 绝对可积；这等价于 $H(s)$ 的 ROC 包含 $\mathrm{j}\omega$ 轴。对有理系统函数且因果的系统，上述条件等价于全部极点位于开左半平面 $\operatorname{Re}s<0$。

注意两个判据的前提不能混用：“ROC 包含虚轴”的稳定性判据不需要因果性；“极点全在左半平面”只有在先确认因果且 $H$ 为有理后才等价于 BIBO 稳定。例如 $H(s)=1/(s-1)$ 取 ROC $\operatorname{Re}s<1$ 时极点在右半平面，系统却 BIBO 稳定；$H(s)=1/(s+1)$ 取 ROC $\operatorname{Re}s<-1$ 时极点在左半平面，系统却不稳定。极点落在虚轴上（如 $1/s$ 在 $s=0$ 处）时 ROC 不含虚轴，因果积分器不是 BIBO 稳定，因为 $h(t)=u(t)$ 不绝对可积。

## 6. 单边拉普拉斯变换与初值问题

双边变换需要信号在所有时刻的历史，而分析在 $t=0^-$ 带非零初始条件的因果系统时，只用到 $t\ge0$ 的信息。单边变换正是为此设计；它与双边变换的差别集中体现在微分性质多出的初始值项上。

!!! abstract "定义 6.1（单边拉普拉斯变换）"
    连续时间信号 $x(t)$ 的单边（unilateral）拉普拉斯变换定义为

    $$\mathcal{X}(s)=\mathcal{L}_+\{x(t)\}=\int_{0^-}^{\infty}x(t)\mathrm{e}^{-st}\,\mathrm{d}t,$$

    其中下限取 $0^-$ 以包含 $t=0$ 处可能的冲激。它等于 $x(t)u(t)$ 的双边变换，因此 ROC 为右半平面（有限持续期时为整个平面）；若 $x(t)=0$（$t<0$），单边与双边变换一致。

!!! abstract "定理 6.1（单边微分性质）"
    设 $x(t)$ 在 $[0,\infty)$ 上分段连续可微、$x'(t)$ 分段连续，且 $s$ 位于 $\mathcal{X}(s)$ 的 ROC 内并满足 $\mathrm{e}^{-st}x(t)\to0$（$t\to\infty$）。则

    $$\mathcal{L}_+\{x'(t)\}=s\mathcal{X}(s)-x(0^-),$$

    $$\mathcal{L}_+\{x''(t)\}=s^2\mathcal{X}(s)-sx(0^-)-x'(0^-),$$

    一般地，$\mathcal{L}_+\{x^{(n)}(t)\}=s^n\mathcal{X}(s)-\sum_{k=0}^{n-1}s^{n-1-k}x^{(k)}(0^-)$。

??? note "证明"
    **要证**：$\mathcal{L}_+\{x'(t)\}=s\mathcal{X}(s)-x(0^-)$。

    **已知**：(1) $\mathcal{X}(s)=\int_{0^-}^{\infty}x(t)\mathrm{e}^{-st}\,\mathrm{d}t$；(2) $x$ 在 $[0,\infty)$ 上分段连续可微，$x'$ 分段连续；(3) $s$ 位于 ROC 内且 $\mathrm{e}^{-st}x(t)\to0$（$t\to\infty$）。

    **第一步（分部积分）**：对导数积分作分部积分，把导数从 $x'$ 移到指数上：

    $$\int_{0^-}^{\infty}x'(t)\mathrm{e}^{-st}\,\mathrm{d}t=\left[x(t)\mathrm{e}^{-st}\right]_{0^-}^{\infty}+s\int_{0^-}^{\infty}x(t)\mathrm{e}^{-st}\,\mathrm{d}t.$$

    **第二步（代入边界条件）**：由 (3) 上边界项为零，下边界项为 $-x(0^-)$；后一积分为 $\mathcal{X}(s)$。重复应用即得高阶公式。

    **结论**：$\mathcal{L}_+\{x'(t)\}=s\mathcal{X}(s)-x(0^-)$。 $\square$

!!! abstract "用单边变换解初值问题"
    对因果的常系数线性系统，将微分方程取单边变换并把 $y^{(k)}(0^-)$ 作为已知量代入，得到关于 $\mathcal{Y}(s)=\mathcal{L}_+\{y(t)\}$ 的代数方程。设输入 $x(t)$ 在 $t<0$ 时为零，则

    $$\mathcal{Y}(s)=\mathcal{Y}_{\mathrm{zi}}(s)+\mathcal{Y}_{\mathrm{zs}}(s),$$

    其中零输入响应（zero-input response）$\mathcal{Y}_{\mathrm{zi}}$ 由初始条件产生（令输入为零），零状态响应（zero-state response）$\mathcal{Y}_{\mathrm{zs}}(s)=H(s)X(s)$ 由输入产生（令初始条件为零）。总响应为两者之和，最后按因果系统的 ROC 取右向反变换。

## 例题

!!! example "例 7.1（双边信号的变换与收敛域）"
    求 $x(t)=\mathrm{e}^{-t}u(t)+\mathrm{e}^{2t}u(-t)$ 的双边拉普拉斯变换及其 ROC，并判断其傅里叶变换是否存在。

??? note "解答"
    **求解**：右边项 $\mathrm{e}^{-t}u(t)\leftrightarrow\frac{1}{s+1}$，ROC 为 $\operatorname{Re}s>-1$。左边项利用 $-\mathrm{e}^{-at}u(-t)\leftrightarrow\frac{1}{s+a}$（$\operatorname{Re}s<-a$），取 $a=-2$ 得

    $$\mathrm{e}^{2t}u(-t)\leftrightarrow-\frac{1}{s-2},\qquad \operatorname{Re}s<2.$$

    两项 ROC 的交为 $-1<\operatorname{Re}s<2$，故

    $$X(s)=\frac{1}{s+1}-\frac{1}{s-2}=\frac{-3}{(s+1)(s-2)},\qquad -1<\operatorname{Re}s<2.$$

    该竖带包含虚轴，所以 $x(t)$ 的傅里叶变换存在。

!!! example "例 7.2（零极点、因果性与稳定性）"
    某 LTI 系统的系统函数为 $H(s)=\frac{s-1}{(s+1)(s-2)}$。讨论所有可能 ROC 对应的因果性与稳定性，并给出各 ROC 下的 $h(t)$。

??? note "解答"
    **求解**：极点为 $s=-1,2$，零点为 $s=1$。部分分式展开为

    $$H(s)=\frac{2/3}{s+1}+\frac{1/3}{s-2}.$$

    三种可能的 ROC 如下：
    - $\operatorname{Re}s>2$：两项均取右向，$h(t)=\left(\frac{2}{3}\mathrm{e}^{-t}+\frac{1}{3}\mathrm{e}^{2t}\right)u(t)$，因果但不稳定；
    - $-1<\operatorname{Re}s<2$：极点 $-1$ 取右向、极点 $2$ 取左向，$h(t)=\frac{2}{3}\mathrm{e}^{-t}u(t)-\frac{1}{3}\mathrm{e}^{2t}u(-t)$，非因果但 BIBO 稳定；
    - $\operatorname{Re}s<-1$：两项均取左向，$h(t)=-\left(\frac{2}{3}\mathrm{e}^{-t}+\frac{1}{3}\mathrm{e}^{2t}\right)u(-t)$，反因果且不稳定。

    只有中间 ROC 包含虚轴，故只有它稳定；极点 $s=2$ 在右半平面，说明不存在同时因果且稳定的 ROC。

## 习题

1. 对 $X(s)=\frac{1}{(s+1)(s+2)}$，分别求 ROC 为 (a) $\operatorname{Re}s>-1$、(b) $-2<\operatorname{Re}s<-1$、(c) $\operatorname{Re}s<-2$ 时的反变换。
2. 求解初值问题 $y''(t)+3y'(t)+2y(t)=0$，$y(0^-)=1$，$y'(0^-)=-1$，并指出零输入响应。

??? note "习题答案"
    **1.** 部分分式：$X(s)=\frac{1}{s+1}-\frac{1}{s+2}$。

    (a) ROC $\operatorname{Re}s>-1$：两项均取右向，$x(t)=(\mathrm{e}^{-t}-\mathrm{e}^{-2t})u(t)$；

    (b) $-2<\operatorname{Re}s<-1$：极点 $-1$ 取左向、极点 $-2$ 取右向，$x(t)=-\mathrm{e}^{-t}u(-t)-\mathrm{e}^{-2t}u(t)$；

    (c) $\operatorname{Re}s<-2$：两项均取左向，$x(t)=(-\mathrm{e}^{-t}+\mathrm{e}^{-2t})u(-t)$。

    **2.** 记 $\mathcal{Y}(s)=\mathcal{L}_+\{y(t)\}$，对方程取单边变换并用 $y(0^-)=1$、$y'(0^-)=-1$：

    $$\left[s^2\mathcal{Y}(s)-s+1\right]+3\left[s\mathcal{Y}(s)-1\right]+2\mathcal{Y}(s)=0,$$

    整理得 $(s^2+3s+2)\mathcal{Y}(s)=s+2$，即

    $$\mathcal{Y}(s)=\frac{s+2}{(s+1)(s+2)}=\frac{1}{s+1}.$$

    所以 $y(t)=\mathrm{e}^{-t}u(t)$。方程输入为零，故全部是零输入响应。

## 相关页面

- [连续时间傅里叶变换](ctft.md)：本页在虚轴上的特例；ROC 是否包含虚轴决定傅里叶变换是否存在。
- [z 变换](z-transform.md)：离散时间对应，ROC 由竖带变为圆环。
- [系统函数与频率响应](../analog/system-functions.md)：s 域零极点与频率响应在模拟电路系统中的应用。
