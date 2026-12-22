# 变换与期望

由 $X$ 的分布求 $g(X)$ 的分布、求 $g(X)$ 的均值，是建模与推断中反复出现的两个问题：前者靠原像，后者靠积分（求和）。本页先讲单调与分段单调变换及概率积分变换，再讲期望、矩与方差，最后讲积分号下求导与矩母函数；这些工具是后续抽样分布、估计下界与大样本理论的共同底座。

!!! tip "前置与后续"
    前置：[概率论回顾](probability-review.md)给出分布函数、概率质量函数与密度；[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)给出矩与极限工具。
    后续：[常见分布族](distribution-families.md)与[多维随机变量](multiple-random-variables.md)把分布变换推广到分布族与随机向量。

## 1. 随机变量函数的分布

若 $Y=g(X)$，则 $Y$ 的分布由事件 $\{g(X)\le y\}$ 的概率完全决定。离散情形逐个取值归类求和，连续情形把该事件解成关于 $X$ 的事件再求分布函数，$g$ 在 $X$ 的取值范围内严格单调时对分布函数求导即得密度。

!!! abstract "定义 1.1（支撑与原像）"
    设 $X$ 的分布函数为 $F_X(x)=P(X\le x)$，其概率质量函数（离散时）或密度（连续时）记为 $f_X$。称 $\mathcal X=\{x:f_X(x)>0\}$ 为 $X$ 的**支撑**（support）；对 $A\subseteq\mathbb R$ 与 $g:\mathbb R\to\mathbb R$，称 $g^{-1}(A)=\{x\in\mathcal X:g(x)\in A\}$ 为 $A$ 在 $g$ 下的**原像**（preimage），并记 $\mathcal Y=g(\mathcal X)$。定义不要求 $g$ 单调、连续或可导。

!!! abstract "定理 1.1（单调变换的分布与密度）"
    设 $X$ 为连续型随机变量，密度 $f_X$ 在 $\mathcal X$ 上连续，$Y=g(X)$，$g$ 在 $\mathcal X$ 上严格单调且反函数 $g^{-1}$ 在 $\mathcal Y$ 上连续可导。则对 $y\in\mathcal Y$，

    $$F_Y(y)=F_X\big(g^{-1}(y)\big)\ \ (\text{$g$ 增}),\qquad F_Y(y)=1-F_X\big(g^{-1}(y)\big)\ \ (\text{$g$ 减}),$$

    且

    $$f_Y(y)=f_X\big(g^{-1}(y)\big)\left|\frac{\mathrm d}{\mathrm dy}g^{-1}(y)\right|,$$

    而在 $y\notin\mathcal Y$ 处 $f_Y(y)=0$。

??? note "证明"
    **要证**：两条分布函数公式与密度公式。

    **已知**：(i) 定义 1.1 的记号；(ii) $g$ 严格单调，$g^{-1}$ 连续可导；(iii) $f_X$ 连续。

    **第一步**（增情形）：$g(x)\le y\iff x\le g^{-1}(y)$，故 $F_Y(y)=F_X(g^{-1}(y))$；求导得 $f_Y(y)=f_X(g^{-1}(y))(g^{-1})'(y)$，且 $(g^{-1})'(y)>0$。

    **第二步**（减情形）：$g(x)\le y\iff x\ge g^{-1}(y)$，由 $X$ 连续得 $F_Y(y)=P(X\ge g^{-1}(y))=1-F_X(g^{-1}(y))$；求导得 $f_Y(y)=-f_X(g^{-1}(y))(g^{-1})'(y)$，此时 $(g^{-1})'(y)<0$。

    **结论**：两种情形统一写成乘 $|(g^{-1})'(y)|$，即得定理结论。$\square$

定理 1.1 的公式只对连续型随机变量和严格单调的 $g$ 成立；离散情形不用求导，直接按原像求和：对 $y\in\mathcal Y$，$f_Y(y)=\sum_{x\in g^{-1}(y)}f_X(x)$，其余为 $0$。

!!! abstract "定理 1.2（分段单调变换的密度）"
    设 $A_0,A_1,\dots,A_k$ 是 $\mathcal X$ 的不交划分，$P(X\in A_0)=0$；在每个 $A_i$（$i\ge1$）上 $g$ 严格单调，反函数 $g_i^{-1}$ 在 $\mathcal Y$ 上连续可导，且 $g(A_i)=\mathcal Y$，$f_X$ 在 $A_i$ 上连续。则对 $y\in\mathcal Y$，

    $$f_Y(y)=\sum_{i=1}^{k}f_X\big(g_i^{-1}(y)\big)\left|\frac{\mathrm d}{\mathrm dy}g_i^{-1}(y)\right|.$$

??? note "证明"
    **要证**：各支密度相加等于 $f_Y(y)$。

    **已知**：(i) 定理 1.1 在每支 $A_i$ 上的结论；(ii) $A_0,A_1,\dots,A_k$ 不交，$P(X\in A_0)=0$；(iii) 各支的像都是 $\mathcal Y$。

    **第一步**：$\{Y\le y\}$ 与 $A_0$ 的交概率为 $0$，其余部分是不交并 $\bigcup_{i=1}^{k}\{X\in A_i,\,g(X)\le y\}$，故 $F_Y(y)=\sum_{i=1}^{k}P(X\in A_i,\,g(X)\le y)$。

    **第二步**：在 $A_i$ 上把 $g$ 限制到该支并用定理 1.1，该支对密度的贡献为 $f_X(g_i^{-1}(y))|(g_i^{-1})'(y)|$；对 $i$ 求和即得结论。

    **结论**：分段单调变换的密度公式成立。$\square$

平方变换 $Y=X^2$ 正是定理 1.2 的特例：$A_1=(-\infty,0)$、$A_2=(0,\infty)$ 两支都映到 $\mathcal Y=(0,\infty)$，故 $f_Y(y)=\frac{1}{2\sqrt y}\big[f_X(\sqrt y)+f_X(-\sqrt y)\big]$。若 $g$ 在支撑上不单调且无法分成这样的分支，就必须回到定义用 $F_Y(y)=P(g(X)\le y)$ 直接计算。

## 2. 概率积分变换

概率积分变换把连续分布函数本身当作变换：把 $X$ 代入自己的分布函数，得到的变量服从均匀分布。它的另一端是逆变换抽样：从均匀随机数出发，反解分布函数即可生成目标分布的样本。

!!! abstract "定义 2.1（广义逆与概率积分变换）"
    设 $X$ 的分布函数为 $F_X$。对 $0<u<1$，称

    $$F_X^{-1}(u)=\inf\{x\in\mathbb R:F_X(x)\ge u\}$$

    为 $F_X$ 的**广义逆**（分位数函数）。当 $F_X$ 连续时，称 $U=F_X(X)$ 为**概率积分变换**（probability integral transform）；对 $V\sim U(0,1)$（$(0,1)$ 上的均匀分布），称用 $X'=F_X^{-1}(V)$ 生成样本的方法为**逆变换抽样**（inverse transform sampling）。定义不要求 $F_X$ 严格增或存在通常意义下的反函数。

!!! abstract "定理 2.1（概率积分变换）"
    设 $X$ 的分布函数 $F_X$ 连续，$U=F_X(X)$。则 $U\sim U(0,1)$，即对 $0<u<1$，

    $$P(U\le u)=u.$$

??? note "证明"
    **要证**：对 $0<u<1$，$P(F_X(X)\le u)=u$。

    **已知**：(i) $F_X$ 连续；(ii) 定义 2.1 的 $q=F_X^{-1}(u)$；(iii) $F_X(q)=u$，且水平集 $\{x:F_X(x)=u\}$ 的 $X$-概率为 $0$。

    **第一步**：$\{X\le q\}\subseteq\{F_X(X)\le u\}$；若 $F_X(X)\le u$ 且 $X>q$，由 $F_X$ 不减与 $F_X(q)=u$ 得 $F_X(X)=u$。故两事件之差含于 $\{F_X(X)=u\}$，从而 $P(F_X(X)\le u)=P(X\le q)$。

    **第二步**：$P(X\le q)=F_X(q)=u$；$u\le0$ 与 $u\ge1$ 时分布函数分别为 $0$ 与 $1$。

    **结论**：$F_X(X)\sim U(0,1)$。$\square$

若 $V\sim U(0,1)$，则 $F_X^{-1}(V)$ 的分布函数为 $F_X$，这给出逆变换抽样；该构造对任意分布函数成立，而 $F_X(X)\sim U(0,1)$ 只在 $F_X$ 连续时成立。$F_X$ 不连续时 $F_X(X)$ 会在跳跃点留下非均匀质量，不能直接当作均匀随机数。

## 3. 期望及其性质

期望是按分布加权的平均值；对 $X$ 的函数，可以按 $X$ 的分布直接积分（求和），也可以先求 $g(X)$ 的密度再积分，前者省掉分布计算。本节先给出定义与线性、单调性，再说明为什么用随机变量的均值作常数预测时均方误差最小。

!!! abstract "定义 3.1（随机变量函数的期望）"
    设 $X$ 的密度（概率质量函数）为 $f_X$，$g:\mathbb R\to\mathbb R$。当 $\int_{-\infty}^{\infty}|g(x)|f_X(x)\,\mathrm dx<\infty$（离散时把积分换成 $\sum_{x\in\mathcal X}$）时，定义

    $$\mathbb E g(X)=\int_{-\infty}^{\infty}g(x)f_X(x)\,\mathrm dx,$$

    否则称 $\mathbb E g(X)$ 不存在。特别地，取 $g(x)=x$ 时记 $\mathbb E X$ 为 $X$ 的**期望**（均值）。定义不要求 $g$ 连续或单调。

!!! abstract "定理 3.1（期望的线性与单调性）"
    设 $\mathbb E|g_1(X)|,\mathbb E|g_2(X)|<\infty$，$a,b,c\in\mathbb R$。则

    $$\mathbb E\big(ag_1(X)+bg_2(X)+c\big)=a\mathbb E g_1(X)+b\mathbb E g_2(X)+c,$$

    且当 $g_1(x)\le g_2(x)$ 对一切 $x\in\mathcal X$ 成立时，$\mathbb E g_1(X)\le\mathbb E g_2(X)$。

??? note "证明"
    **要证**：线性性与单调性。

    **已知**：(i) $\mathbb E|g_1(X)|,\mathbb E|g_2(X)|<\infty$；(ii) $f_X\ge0$ 且 $\int f_X\,\mathrm dx=1$（离散时为和）；(iii) 积分（求和）的线性与保序性。

    **第一步**：连续情形展开积分，$\int(ag_1+bg_2+c)f_X\,\mathrm dx=a\int g_1f_X\,\mathrm dx+b\int g_2f_X\,\mathrm dx+c\int f_X\,\mathrm dx$，离散情形逐项同理。

    **第二步**：由 (ii) 得 $a\mathbb E g_1+b\mathbb E g_2+c$；若 $g_1\le g_2$，则 $(g_2-g_1)f_X\ge0$，积分保号推出单调性。

    **结论**：两条性质成立。$\square$

期望的线性性以各项绝对可积为前提：若 $\mathbb E|g(X)|=\infty$，则 $\int g f_X$ 的正负部分都可能发散，不能靠截断积分求得有限值。

!!! abstract "定理 3.2（均方意义下的最佳常数）"
    设 $\mathbb E X^2<\infty$。对任意 $b\in\mathbb R$，

    $$\mathbb E(X-b)^2=\mathbb E(X-\mathbb E X)^2+(\mathbb E X-b)^2,$$

    故 $b=\mathbb E X$ 时 $\mathbb E(X-b)^2$ 取最小值 $\mathbb E(X-\mathbb E X)^2$。

??? note "证明"
    **要证**：分解式成立且最小值点为 $b=\mathbb E X$。

    **已知**：(i) $\mathbb E X^2<\infty$；(ii) 定理 3.1 的线性性。

    **第一步**：写 $X-b=(X-\mathbb E X)+(\mathbb E X-b)$，平方后取期望，交叉项 $2(\mathbb E X-b)\mathbb E(X-\mathbb E X)=0$。

    **第二步**：第一项为 $\mathbb E(X-\mathbb E X)^2$，与 $b$ 无关；第二项非负，且仅在 $b=\mathbb E X$ 时为 $0$。

    **结论**：分解式成立，$\min_b\mathbb E(X-b)^2=\mathbb E(X-\mathbb E X)^2$。$\square$

定理 3.2 只说明常数预测的最佳值是 $\mathbb E X$；若 $\mathbb E X^2=\infty$，均方误差为无穷大，比较失去意义。

## 4. 矩与方差

期望只概括中心，方差刻画散布，更高阶矩记录偏斜与尾部。这些量都是 $g(x)=x^n$ 或 $(x-\mathbb E X)^n$ 的期望，上一节的线性性全部适用。

!!! abstract "定义 4.1（矩与中心矩）"
    对整数 $n\ge1$，若 $\mathbb E|X|^n<\infty$，称

    $$\mu_n'=\mathbb E X^n,\qquad \mu_n=\mathbb E(X-\mathbb E X)^n$$

    为 $X$ 的 **$n$ 阶原点矩**与 **$n$ 阶中心矩**，并约定 $\mu_0'=1$。若 $\mathbb E|X|^n=\infty$，则相应矩不存在。定义不要求更高阶矩存在。

!!! abstract "定义 4.2（方差与标准差）"
    称二阶中心矩 $\operatorname{Var}X=\mathbb E(X-\mathbb E X)^2$ 为 $X$ 的**方差**，其正平方根 $\sigma_X=\sqrt{\operatorname{Var}X}$ 为**标准差**。定义要求 $\mathbb E X^2<\infty$，否则方差不存在。

!!! abstract "定理 4.1（方差对线性变换的响应）"
    设 $\operatorname{Var}X<\infty$，$a,b\in\mathbb R$。则

    $$\operatorname{Var}(aX+b)=a^2\operatorname{Var}X,\qquad \operatorname{Var}X=\mathbb E X^2-(\mathbb E X)^2.$$

??? note "证明"
    **要证**：两条恒等式。

    **已知**：(i) $\operatorname{Var}X<\infty$；(ii) 定理 3.1 的线性性与单调性。

    **第一步**：由 $\mathbb E(aX+b)=a\mathbb E X+b$ 得 $\operatorname{Var}(aX+b)=\mathbb E\big((aX+b)-(a\mathbb E X+b)\big)^2=a^2\mathbb E(X-\mathbb E X)^2$。

    **第二步**：展开 $(X-\mathbb E X)^2=X^2-2X\mathbb E X+(\mathbb E X)^2$，取期望并用线性性即得第二条。

    **结论**：两条公式成立。$\square$

方差对平移不变、对尺度平方缩放；公式 $\operatorname{Var}X=\mathbb E X^2-(\mathbb E X)^2$ 要求 $\mathbb E X^2<\infty$，否则右边是 $\infty-\infty$。方差只在二阶意义下概括散布：$\mathcal N(0,1)$ 与 $U(-\sqrt3,\sqrt3)$ 的均值都是 $0$、方差都是 $1$，但它们不是同一个分布。

## 5. 积分号下求导与逐项求导

求导与积分（求和）交换是统计中反复出现的隐藏前提：求矩、求得分函数、证明极限定理都要用，却并非无条件成立。本节给出一个可直接验证的控制条件，并说明离散情形下的逐项求导版本。

!!! abstract "定义 5.1（控制函数）"
    设 $f(x,\theta)$ 定义在 $\mathbb R\times\Theta$ 上，其中 $\Theta$ 为参数集，$\theta_0\in\Theta$。若存在非负函数 $g$ 使 $\int_{-\infty}^{\infty}g(x)\,\mathrm dx<\infty$（离散情形把积分换成 $\sum_x$，要求 $\sum_x g(x)<\infty$）且 $|f(x,\theta)|\le g(x)$ 对一切 $x$ 与 $\theta$ 在 $\theta_0$ 的某邻域内成立，则称 $g$ 为 $f$ 的一个**控制函数**（dominating function）。定义不要求 $f$ 对 $\theta$ 可导，也不要求它关于 $x$ 连续。

!!! abstract "定理 5.1（积分号下求导）"
    设 $f(x,\theta)$ 对每个 $x$ 在 $\theta_0$ 处对 $\theta$ 可导，$\int_{-\infty}^{\infty}|f(x,\theta_0)|\,\mathrm dx<\infty$，且存在 $\delta_0>0$ 与可积函数 $g$ 使

    $$\left|\frac{f(x,\theta_0+\delta)-f(x,\theta_0)}{\delta}\right|\le g(x),\qquad 0<|\delta|\le\delta_0,\ x\in\mathbb R.$$

    则

    $$\left.\frac{\mathrm d}{\mathrm d\theta}\int_{-\infty}^{\infty}f(x,\theta)\,\mathrm dx\right|_{\theta=\theta_0}=\int_{-\infty}^{\infty}\left.\frac{\partial f(x,\theta)}{\partial\theta}\right|_{\theta=\theta_0}\mathrm dx.$$

??? note "证明"
    **要证**：求导与积分可交换，即上式。

    **已知**：(i) 对每个 $x$，$f(x,\theta)$ 在 $\theta_0$ 处可导；(ii) $\int_{-\infty}^{\infty}|f(x,\theta_0)|\,\mathrm dx<\infty$；(iii) 差商由可积的 $g$ 控制。

    **第一步**：对 $0<|\delta|\le\delta_0$，令 $q_\delta(x)=\big(f(x,\theta_0+\delta)-f(x,\theta_0)\big)/\delta$。由 $|f(x,\theta_0+\delta)|\le|f(x,\theta_0)|+\delta_0g(x)$ 知 $f(\cdot,\theta_0+\delta)$ 可积，且 $\frac{1}{\delta}\big(\int f(x,\theta_0+\delta)\,\mathrm dx-\int f(x,\theta_0)\,\mathrm dx\big)=\int q_\delta(x)\,\mathrm dx$。

    **第二步**：$\delta\to0$ 时 $q_\delta(x)\to\partial_\theta f(x,\theta_0)$ 对每个 $x$ 成立，且 $|q_\delta|\le g$、$\int g\,\mathrm dx<\infty$；由控制收敛定理得 $\lim_{\delta\to0}\int q_\delta\,\mathrm dx=\int\partial_\theta f(x,\theta_0)\,\mathrm dx$，即要证等式。

    **结论**：积分号下求导公式成立。$\square$

离散情形把积分换成求和，同一控制收敛论证给出**逐项求导**：若差商对一切 $x$ 与 $|\delta|\le\delta_0$ 被可和函数 $g$ 控制，则

$$\frac{\mathrm d}{\mathrm d\theta}\sum_{x\in\mathcal X}f(x,\theta)=\sum_{x\in\mathcal X}\frac{\partial f(x,\theta)}{\partial\theta}.$$

只有逐项可导与级数收敛并不足以保证交换；控制条件失效时，极限与求和可能不能交换。

## 6. 矩母函数

矩母函数把整个分布压成一个关于实参数 $t$ 的函数。它在 $t=0$ 附近求导读出一族矩，在 $t=0$ 的邻域内相等则反过来唯一决定分布；上一节的积分号下求导条件保证了“求导读矩”的合法性。

!!! abstract "定义 6.1（矩母函数）"
    若存在 $h>0$ 使 $\mathbb E\mathrm e^{tX}<\infty$ 对一切 $|t|<h$ 成立，则称

    $$M_X(t)=\mathbb E\mathrm e^{tX}$$

    为 $X$ 的**矩母函数**（moment generating function）；若这样的 $h$ 不存在，则称 $M_X$ 不存在。定义不要求 $X$ 有界，也不要求 $t$ 取到所有实数。

!!! abstract "定理 6.1（由矩母函数求矩）"
    若 $M_X$ 在 $0$ 的邻域 $|t|<h$ 内存在，则 $M_X$ 在该邻域内任意阶可导，且对 $n\ge1$，

    $$\mathbb E X^n=M_X^{(n)}(0)=\left.\frac{\mathrm d^n}{\mathrm dt^n}M_X(t)\right|_{t=0}.$$

??? note "证明"
    **要证**：各阶导数存在，且 $M_X^{(n)}(0)=\mathbb E X^n$。

    **已知**：(i) $|t|<h$ 时 $\mathbb E\mathrm e^{tX}<\infty$；(ii) 定理 5.1（积分号下求导）；(iii) 定义 6.1 中 $M_X(t)=\int_{-\infty}^{\infty}\mathrm e^{tx}f_X(x)\,\mathrm dx$（离散时换为和）。

    **第一步**：取 $|t|<a<h$。对任意 $n$，存在常数 $C_n$ 使 $|x|^n\mathrm e^{sx}\le C_n\mathrm e^{a|x|}$ 对一切 $|s|\le|t|$ 与 $x$ 成立；而 $\mathbb E\mathrm e^{a|X|}\le M_X(a)+M_X(-a)<\infty$，故可逐次使用定理 5.1 的控制条件。

    **第二步**：对 $n$ 归纳应用定理 5.1，得 $M_X^{(n)}(t)=\mathbb E(X^n\mathrm e^{tX})$；令 $t=0$ 即得 $\mathbb E X^n$。

    **结论**：矩由 $M_X$ 在 $0$ 处的导数读出。$\square$

矩母函数在 $0$ 的同一邻域内存在且相等时，两个分布相同；唯一性的证明归到特征函数，见[母函数、特征函数与极限定理](../probability/generating-functions.md)。仅知道各阶矩相等则不够：下面两个 $x>0$ 上的密度

$$f_1(x)=\frac{1}{\sqrt{2\pi}\,x}\exp\!\left(-\frac{(\log x)^2}{2}\right),\qquad f_2(x)=f_1(x)\big[1+\sin(2\pi\log x)\big]$$

满足对每个整数 $n\ge1$ 都有 $\int_0^\infty x^n f_1(x)\,\mathrm dx=\int_0^\infty x^n f_2(x)\,\mathrm dx=\mathrm e^{n^2/2}$，但 $f_1\ne f_2$。

!!! abstract "定理 6.2（线性变换的矩母函数）"
    对常数 $a,b$，在 $M_X(at)$ 有定义处，

    $$M_{aX+b}(t)=\mathrm e^{bt}M_X(at).$$

??? note "证明"
    **要证**：$\mathbb E\mathrm e^{t(aX+b)}=\mathrm e^{bt}\mathbb E\mathrm e^{(at)X}$。

    **已知**：(i) $M_X(at)<\infty$；(ii) $\mathrm e^{bt}$ 与 $X$ 无关。

    **第一步**：由指数运算法则，$\mathrm e^{t(aX+b)}=\mathrm e^{bt}\mathrm e^{(at)X}$。

    **第二步**：取期望并把常数 $\mathrm e^{bt}$ 提出（定理 3.1 的线性性）。

    **结论**：$M_{aX+b}(t)=\mathrm e^{bt}M_X(at)$。$\square$

线性变换公式要求 $M_X(at)$ 有定义；若 $M_X(at)$ 发散，则 $M_{aX+b}(t)$ 也不存在，不能把上式当作恒等式使用。

## 例题

!!! example "例 1.1（平方变换）"
    设 $X\sim\mathcal N(0,1)$，求 $Y=X^2$ 的密度，并指出它属于哪个分布族。

??? note "解答"
    **分支**：取 $A_1=(-\infty,0)$、$A_2=(0,\infty)$（$A_0=\{0\}$ 为零概率集），两支反函数为 $g_1^{-1}(y)=-\sqrt y$、$g_2^{-1}(y)=\sqrt y$，且 $|(g_i^{-1})'(y)|=1/(2\sqrt y)$。

    **密度**：由定理 1.2，$f_Y(y)=\frac{1}{\sqrt{2\pi}}\mathrm e^{-y/2}\cdot\frac{2}{2\sqrt y}=\frac{1}{\sqrt{2\pi y}}\mathrm e^{-y/2}$（$y>0$）。

    这就是自由度为 $1$ 的 $\chi^2$ 分布密度。$\square$

!!! example "例 2.1（指数分布的概率积分变换）"
    设 $X\sim\mathrm{Exp}(2)$（密度 $2\mathrm e^{-2x}$，$x>0$），求 $F_X(X)$ 的分布，并写出用 $V\sim U(0,1)$ 生成 $\mathrm{Exp}(2)$ 样本的变换。

??? note "解答"
    **分布**：$F_X(x)=1-\mathrm e^{-2x}$（$x\ge0$）连续，由定理 2.1 得 $F_X(X)\sim U(0,1)$。

    **逆变换**：由 $u=1-\mathrm e^{-2x}$ 解得 $F_X^{-1}(u)=-\frac12\log(1-u)$，故 $X'=F_X^{-1}(V)=-\frac12\log(1-V)\sim\mathrm{Exp}(2)$。

    **核验**：对 $0<u<1$，$P(F_X(X)\le u)=P\big(X\le-\frac12\log(1-u)\big)=1-\mathrm e^{-2\cdot[-\frac12\log(1-u)]}=u$。$\square$

## 习题

1. 设 $X\sim U(0,1)$，$Y=-\log X$。求 $f_Y$ 与 $\mathbb E Y$。
2. 设 $X\sim\mathrm{Exp}(\lambda)$（$\lambda>0$，密度 $\lambda\mathrm e^{-\lambda x}$，$x>0$），用矩母函数求 $\mathbb E X$ 与 $\operatorname{Var}X$。

??? note "习题答案"
    **1.** $g(x)=-\log x$ 在 $(0,1)$ 上严格单调减，$g^{-1}(y)=\mathrm e^{-y}$，$|(g^{-1})'(y)|=\mathrm e^{-y}$。由定理 1.1，$f_Y(y)=f_X(\mathrm e^{-y})\mathrm e^{-y}=\mathrm e^{-y}$（$y>0$），即 $Y\sim\mathrm{Exp}(1)$；$\mathbb E Y=\int_0^\infty y\mathrm e^{-y}\,\mathrm dy=1$。

    **2.** $M_X(t)=\int_0^\infty\mathrm e^{tx}\lambda\mathrm e^{-\lambda x}\,\mathrm dx=\frac{\lambda}{\lambda-t}=(1-t/\lambda)^{-1}$，$|t|<\lambda$。由定理 6.1，$\mathbb E X=M_X'(0)=1/\lambda$、$\mathbb E X^2=M_X''(0)=2/\lambda^2$，再由定理 4.1 得 $\operatorname{Var}X=2/\lambda^2-1/\lambda^2=1/\lambda^2$。

## 相关页面

- 先修：[概率论基础](../probability/foundations.md)、[概率论回顾](probability-review.md)、[随机变量与常见分布](../probability/foundations-random-variables.md)、[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)。
- 后续：[常见分布族](distribution-families.md)、[多维随机变量](multiple-random-variables.md)、[随机样本的性质](random-sample.md)。
- 工具：[母函数、特征函数与极限定理](../probability/generating-functions.md)、[大样本理论](asymptotic-theory.md)。
- 延伸：[点估计](estimation-mle.md)、[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)、[数理统计](index.md)。
