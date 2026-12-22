# 区间估计

点估计只给出一个数，无法说明它离真值可能有多远；区间估计把答案换成一个范围，并用重复抽样下覆盖真值的频率来标定可信程度。本页从覆盖概率与置信系数出发，先讲检验反转与枢轴量这两条构造路线，再处理枢轴化分布函数、离散分布与贝叶斯可信集，最后用单峰最短区间、一致最精确与 Pratt 公式评价区间的优劣。

!!! tip "前置与后续"
    前置：样本与统计量见[随机样本的性质](random-sample.md)与[统计推断](statistical-inference.md)，无偏性与抽样分布见[点估计](estimation-mle.md)，接受域、功效与 UMP 检验见[假设检验](hypothesis-testing.md)，正态、$t$、$\chi^2$、$F$ 与分位数见[概率论基础](../probability/foundations.md)。
    后续：样本量趋于无穷时的近似区间见[大样本理论](asymptotic-theory.md)；全部内容的复习见[统计推断](statistical-inference.md)。

## 1. 区间估计与置信系数

点估计给出一个数，但几乎不可能正好等于参数；更诚实的问题是「这个估计能准到什么程度」。区间估计把答案写成两个统计量夹出的范围，并用概率保证：反复抽样、每次按同一规则造区间，则有规定比例的区间盖住真值。

!!! abstract "定义 1.1（区间估计量）"
    设样本 $X=(X_1,\dots,X_n)$ 的分布由未知参数 $\theta$ 决定。若对每个样本点 $x$，函数 $L(x)\le U(x)$，则随机区间 $[L(X),U(X)]$ 称为 $\theta$ 的**区间估计量**；观测到 $X=x$ 后断言 $L(x)\le\theta\le U(x)$。允许 $L=-\infty$ 或 $U=+\infty$，得到单侧区间。

!!! abstract "定义 1.2（覆盖概率与置信系数）"
    区间估计量 $[L(X),U(X)]$ 的**覆盖概率**是 $P_\theta(\theta\in[L(X),U(X)])=P_\theta(L(X)\le\theta\le U(X))$，其下确界 $\inf_\theta P_\theta(\theta\in[L(X),U(X)])$ 称为**置信系数**。覆盖概率对一切 $\theta$ 至少为 $1-\alpha$ 的集合估计称为 $1-\alpha$ 置信集；若它是区间，就称为 $1-\alpha$ 置信区间。

置信区间的概率针对的是「造区间」的抽样程序，而不是已算出的那一个数：参数 $\theta$ 固定时，$[2.1,3.4]$ 盖住 $\theta$ 的概率只能是 $0$ 或 $1$。也正因为如此，必须取所有 $\theta$ 的下确界；若覆盖概率随 $\theta$ 变化，只看某一点处的值会造成误导。例如 $X_1,\dots,X_n$ 独立同分布服从 $U(0,\theta)$，$Y=\max X_i$，则 $[aY,bY]$（$1\le a<b$）的覆盖概率为 $P_\theta(1/b\le Y/\theta\le1/a)=(1/a)^n-(1/b)^n$，与 $\theta$ 无关；而 $[Y+c,Y+d]$ 的覆盖概率为 $(1-c/\theta)^n-(1-d/\theta)^n$，随 $\theta\to\infty$ 趋于 $0$，置信系数是 $0$。

上面讨论的是覆盖参数 $\theta$ 的置信区间；若把覆盖对象换成新观测 $X_{n+1}$ 或总体的给定比例，就分别得到预测区间与容忍区间，三者的形式相近但概率保证不同。

## 2. 反转检验：置信集与检验的对偶

同一个问题有两种问法：「哪些参数值与数据相容」和「哪些原假设不会被拒绝」。把一族检验的接受域收集起来，恰好就是置信集；这条对应不是类比，而是定义层面的等价，因此可以先构造容易的检验，再反解出区间。

!!! abstract "定理 2.1（检验与置信集的对偶）"
    对每个 $\theta_0\in\Theta$，设 $A(\theta_0)$ 是检验 $H_0:\theta=\theta_0$ 的水平 $\alpha$ 接受域，即 $P_{\theta_0}(X\in A(\theta_0))\ge1-\alpha$。定义

    $$C(x)=\{\theta_0:\,x\in A(\theta_0)\}.$$

    则 $C(X)$ 是置信系数至少 $1-\alpha$ 的置信集。反之，若 $C(x)$ 是 $1-\alpha$ 置信集，令 $A(\theta_0)=\{x:\theta_0\in C(x)\}$，则 $A(\theta_0)$ 是水平 $\alpha$ 检验的接受域。

??? note "证明"
    **要证**：由接受域反解出的 $C(X)$ 覆盖概率至少为 $1-\alpha$；由置信集反解出的检验第一类错误概率至多为 $\alpha$。

    **已知**：(1) 对每个 $\theta_0$，$P_{\theta_0}(X\in A(\theta_0))\ge1-\alpha$；(2) $C(x)=\{\theta_0:x\in A(\theta_0)\}$。

    **第一步**（方向一）：固定 $\theta$。由定义，$\theta\in C(X)$ 当且仅当 $X\in A(\theta)$，故 $P_\theta(\theta\in C(X))=P_\theta(X\in A(\theta))\ge1-\alpha$。

    **第二步**（方向二）：在 $A(\theta_0)=\{x:\theta_0\in C(x)\}$ 下，检验拒绝 $H_0$ 的事件是 $\{X\notin A(\theta_0)\}=\{\theta_0\notin C(X)\}$，其概率为 $P_{\theta_0}(\theta_0\notin C(X))\le\alpha$。

    **结论**：参数空间中的置信集与样本空间中的接受域互为切片。$\square$

反转法的用处在于接受域通常更好构造。双侧检验给出双侧区间，单侧检验给出单侧区间；但奇怪的接受域可能给出非区间的置信集。似然比检验的接受域 $\{x:L(\theta_0\mid x)/L(\hat\theta\mid x)\ge k(\theta_0)\}$ 反解后得到 $\{\theta:L(\theta\mid x)\ge k'(x,\theta)\}$，在正态、伽马等情形 $k'$ 不依赖 $\theta$，区域即由似然最高的一批参数值组成。二项分布由于离散，反转单侧 UMP 检验得到的是由阶梯函数 $k(p_0)$ 隐式定义的区间 $(k^{-1}(T),1]$。

## 3. 枢轴量

要直接控制覆盖概率，先找一个分布完全已知的量：它的分位数是常数，把它夹在两个分位数之间再对参数反解，就得到区间。这类量称为枢轴量，位置问题取差、尺度问题取比是最常见的做法。

!!! abstract "定义 3.1（枢轴量）"
    设 $Q(X,\theta)$ 是样本与参数的函数。若 $Q$ 的分布不依赖于 $\theta$（也不含其他未知参数），称 $Q$ 为**枢轴量**。等价地，对任意集合 $B$，$P_\theta(Q(X,\theta)\in B)$ 与 $\theta$ 无关。

!!! abstract "命题 3.2（枢轴量法）"
    设 $Q(X,\theta)$ 是枢轴量，常数 $a<b$ 使 $P(a\le Q(X,\theta)\le b)=1-\alpha$。若对每个样本点 $x$，集合

    $$C(x)=\{\theta:\,a\le Q(x,\theta)\le b\}$$

    都是区间，则 $C(X)$ 是置信系数 $1-\alpha$ 的置信区间；若 $Q$ 关于 $\theta$ 单调，则 $C(x)$ 必为区间，且 $Q$ 减时端点顺序相反。

??? note "证明"
    **要证**：$C(X)$ 的覆盖概率恒为 $1-\alpha$，且在单调情形下 $C(x)$ 是区间。

    **已知**：(1) $Q(X,\theta)$ 的分布不依赖 $\theta$；(2) $P(a\le Q(X,\theta)\le b)=1-\alpha$；(3) 每个 $C(x)$ 是区间。

    **第一步**（事件等价）：固定 $\theta$。由 $C$ 的定义，$\theta\in C(X)$ 当且仅当 $a\le Q(X,\theta)\le b$。

    **第二步**（取概率）：于是 $P_\theta(\theta\in C(X))=P(a\le Q(X,\theta)\le b)=1-\alpha$；若 $Q(x,\cdot)$ 单调，不等式 $a\le Q(x,\theta)\le b$ 的解集是端点互换的一个区间。

    **结论**：$C(X)$ 是 $1-\alpha$ 置信区间。$\square$

位置族 $f(x-\mu)$ 的枢轴是 $\bar X-\mu$，尺度族 $f(x/\sigma)/\sigma$ 的是 $\bar X/\sigma$，位置-尺度族 $f((x-\mu)/\sigma)/\sigma$ 的是 $(\bar X-\mu)/S$；更一般地，若 $f_T(t\mid\theta)=g(Q(t,\theta))\,|\partial Q(t,\theta)/\partial t|$ 且 $Q$ 关于 $t$ 单调，则 $Q(T,\theta)$ 是枢轴量。指数样本的 $T=\sum X_i\sim\mathrm{Gamma}(n,\lambda)$ 给出 $Q=2T/\lambda\sim\chi^2_{2n}$，反解即得 $[2T/b,2T/a]$ 形式的区间；正态样本中 $Z=(\bar X-\mu)/(\sigma/\sqrt n)$、$T=(\bar X-\mu)/(S/\sqrt n)$ 与 $(n-1)S^2/\sigma^2$ 分别是正态、$t_{n-1}$ 与 $\chi^2_{n-1}$ 枢轴。

约定 $z_p,t_{\nu,p},\chi^2_{\nu,p},F_{\nu_1,\nu_2,p}$ 表示相应分布满足 $P(Y\le y_p)=p$ 的 $p$ 分位数。记 $S^2=\frac1{n-1}\sum_i(X_i-\bar X)^2$，由此读出的正态区间为：$\sigma$ 已知时 $\bar X\pm z_{1-\alpha/2}\sigma/\sqrt n$；$\sigma$ 未知时 $\bar X\pm t_{n-1,1-\alpha/2}S/\sqrt n$；方差 $\sigma^2$ 的区间为

$$\left[\frac{(n-1)S^2}{\chi^2_{n-1,1-\alpha/2}},\ \frac{(n-1)S^2}{\chi^2_{n-1,\alpha/2}}\right].$$

等尾取法对 $z$ 与 $t$ 是最优的，但 $\chi^2$ 分布偏斜，等尾并不是最短区间；这一点在评价一节会定量说明。

单侧区间只需留出单侧概率：$\sigma$ 已知时 $\mu$ 的 $1-\alpha$ 置信下界是 $[\bar X-z_{1-\alpha}\sigma/\sqrt n,\infty)$，上界是 $(-\infty,\bar X+z_{1-\alpha}\sigma/\sqrt n]$；$\sigma$ 未知时把 $z_{1-\alpha}$ 换成 $t_{n-1,1-\alpha}$。两独立正态样本 $X_i\sim \mathcal N(\mu_X,\sigma_X^2)$、$Y_j\sim \mathcal N(\mu_Y,\sigma_Y^2)$ 的方差比给出 $F$ 区间：$(S_X^2/S_Y^2)/(\sigma_X^2/\sigma_Y^2)\sim F_{m-1,n-1}$，故 $\sigma_X^2/\sigma_Y^2$ 的 $1-\alpha$ 区间为

$$\left[\frac{S_X^2/S_Y^2}{F_{m-1,n-1,1-\alpha/2}},\ \frac{S_X^2/S_Y^2}{F_{m-1,n-1,\alpha/2}}\right].$$

枢轴量还可处理均值比。对来自二元正态的样本 $(X_i,Y_i)$，令 $Z_i(\theta)=Y_i-\theta X_i$、$\bar Z_\theta=\bar Y-\theta\bar X$，记 $\hat V_\theta$ 为 $\bar Z_\theta$ 的方差估计（由 $Z_i(\theta)$ 的样本方差除以 $n$ 得到），则 $\bar Z_\theta/\sqrt{\hat V_\theta}\sim t_{n-1}$（Fieller 定理）。于是 $\{\theta:\bar Z_\theta^2/\hat V_\theta\le t_{n-1,1-\alpha/2}^2\}$ 是均值比 $\mu_Y/\mu_X$ 的 $1-\alpha$ 置信集；它关于 $\theta$ 是二次不等式，可能是区间、区间的补集或整个实轴。

## 4. 枢轴化分布函数与离散区间

当参数既不是位置也不是尺度时，仍有一个几乎通用的枢轴：概率积分变换。只要 $F_T(t\mid\theta)$ 关于 $t$ 连续、关于 $\theta$ 单调，$F_T(T\mid\theta)$ 就是枢轴量；把它夹在两个分位数之间再解出 $\theta$，便得到区间。离散分布没有连续枢轴量，改用尾概率并把区间取成保守的。

!!! abstract "定理 4.1（连续型枢轴化分布函数）"
    设 $T$ 是连续型统计量，分布函数为 $F_T(t\mid\theta)$，取 $\alpha_1+\alpha_2=\alpha$、$0<\alpha<1$。若对每个 $t$，$F_T(t\mid\theta)$ 是 $\theta$ 的减函数，则由

    $$F_T(t\mid\theta_U(t))=\alpha_1,\qquad F_T(t\mid\theta_L(t))=1-\alpha_2$$

    定义 $\theta_L(t)<\theta_U(t)$；若 $F_T(t\mid\theta)$ 是 $\theta$ 的增函数，则由 $F_T(t\mid\theta_U(t))=1-\alpha_2$、$F_T(t\mid\theta_L(t))=\alpha_1$ 定义。则 $[\theta_L(T),\theta_U(T)]$ 是 $\theta$ 的 $1-\alpha$ 置信区间。

??? note "证明"
    **要证**：上述随机区间的覆盖概率为 $1-\alpha$。

    **已知**：(1) $F_T(t\mid\theta)$ 关于 $\theta$ 严格单调；(2) $\alpha_1+\alpha_2=\alpha$；(3) $\theta_U(t),\theta_L(t)$ 由端点方程定义。

    **第一步**（集合等价）：对减的情形，$\{t:\alpha_1\le F_T(t\mid\theta_0)\le1-\alpha_2\}$ 是水平 $\alpha$ 检验的接受域，因为由概率积分变换其概率为 $1-\alpha$。又因 $F_T$ 减，$F_T(t\mid\theta)<\alpha_1\iff\theta>\theta_U(t)$，$F_T(t\mid\theta)>1-\alpha_2\iff\theta<\theta_L(t)$，故把接受域反解为参数集合就是 $\{\theta:\theta_L(t)\le\theta\le\theta_U(t)\}$。

    **第二步**（用对偶）：由定理 2.1，该集合的覆盖概率为 $1-\alpha$；增的情形完全对称。

    **结论**：$[\theta_L(T),\theta_U(T)]$ 是 $1-\alpha$ 置信区间。$\square$

!!! abstract "定理 4.2（离散型枢轴化分布函数）"
    设 $T$ 为离散型统计量。在 $F_T(t\mid\theta)$ 关于 $\theta$ 减的情形，若 $\theta_U(t),\theta_L(t)$ 由

    $$P(T\le t\mid\theta_U(t))=\alpha_1,\qquad P(T\ge t\mid\theta_L(t))=\alpha_2$$

    定义；若 $F_T(t\mid\theta)$ 关于 $\theta$ 增，则由 $P(T\ge t\mid\theta_U(t))=\alpha_2$、$P(T\le t\mid\theta_L(t))=\alpha_1$ 定义。则 $[\theta_L(T),\theta_U(T)]$ 是 $1-\alpha$ 置信区间。

??? note "证明"
    **要证**：离散情形下该区间的覆盖概率至少为 $1-\alpha$。

    **已知**：(1) $F_T(T\mid\theta)$ 与 $\bar F_T(T\mid\theta)$（其中 $\bar F_T(t\mid\theta)=P(T\ge t\mid\theta)$）都随机地不小于均匀分布；(2) $\alpha_1+\alpha_2=\alpha$。

    **第一步**（两个尾事件）：由随机占优，$P_\theta(F_T(T\mid\theta)\ge\alpha_1)\ge1-\alpha_1$，$P_\theta(\bar F_T(T\mid\theta)\ge\alpha_2)\ge1-\alpha_2$。

    **第二步**（取交）：用 Bonferroni 不等式，两事件之交的概率至少为 $1-\alpha_1-\alpha_2=1-\alpha$；在 $F_T$ 对 $\theta$ 减时，这个交恰好是 $\{\theta:\theta_L(T)\le\theta\le\theta_U(T)\}$。

    **结论**：离散情形覆盖概率至少为 $1-\alpha$，区间是保守的。$\square$

离散区间并不因此变成连续：$F_T(T\mid\theta)$ 的分布只在跳跃点变化，覆盖概率是参数的一条锯齿函数，通常略高于 $1-\alpha$。Poisson 分布 $Y=\sum X_i\sim\mathrm{Poisson}(n\lambda)$ 取 $\alpha_1=\alpha_2=\alpha/2$，利用恒等式 $P(Y\le y\mid\lambda)=P(\chi^2_{2(y+1)}>2n\lambda)$ 与 $P(Y\ge y\mid\lambda)=P(\chi^2_{2y}<2n\lambda)$，解得 Garwood 区间

$$\left[\frac{\chi^2_{2Y,\alpha/2}}{2n},\ \frac{\chi^2_{2(Y+1),1-\alpha/2}}{2n}\right],$$

约定 $Y=0$ 时左端点为 $0$。二项分布 $X\sim\mathrm{Binomial}(n,p)$ 取 $T=X$，得到 Clopper–Pearson 精确区间：$x=0$ 时下端为 $0$，$x=n$ 时上端为 $1$，其余由 $P_{p_L}(X\ge x)=\alpha/2$ 与 $P_{p_U}(X\le x)=\alpha/2$ 决定；端点也可写成 Beta 分位数。

需要注意，反转「最短接受域」未必给出区间。Sterne 对 $X\sim\mathrm{Binomial}(3,p)$ 按概率从大到小排序构造接受域，当 $1-\alpha=0.442$ 时，$x=0$ 对应的置信集是 $[0,0.305)\cup(0.362,0.366)$，不是区间。它说明离散情形不能照搬连续情形的排序直觉，也让 Clopper–Pearson 这种保守但形状正确的构造更有价值。

精确区间保守且端点要解方程；样本量大时可改用 Wald 区间：二项为 $\hat p\pm z_{1-\alpha/2}\sqrt{\hat p(1-\hat p)/n}$，Poisson 为 $\hat\lambda\pm z_{1-\alpha/2}\sqrt{\hat\lambda/n}$（$\hat\lambda=\bar X$）。它们来自中心极限定理，但在 $np$ 较小或 $\hat p$ 接近 $0,1$ 时覆盖不足；Agresti–Coull 区间先令 $\tilde p=(x+z^2/2)/(n+z^2)$，再用 $\tilde p\pm z\sqrt{\tilde p(1-\tilde p)/(n+z^2)}$，小样本表现更好。

## 5. 贝叶斯可信区间与 bootstrap 区间

经典区间把 $\theta$ 看作固定参数，只让区间随机；贝叶斯模型则给 $\theta$ 一个先验，把 $\theta$ 也看作随机变量，于是可以直接说「给定数据，$\theta$ 以多大概率落在某个集合里」。这两种概率的解释不同，构造也因此不同。

!!! abstract "定义 5.1（可信集）"
    设 $\pi(\theta\mid x)$ 是给定 $X=x$ 时 $\theta$ 的后验分布。若集合 $A\subset\Theta$ 满足 $P(\theta\in A\mid x)=\int_A\pi(\theta\mid x)\,d\theta\ge1-\alpha$（离散时把积分换成求和），则称 $A$ 为 $1-\alpha$ **可信集**；若 $A$ 是区间，称为**可信区间**。

Poisson 伽马模型给出显式可信区间：取先验 $\lambda\sim\mathrm{Gamma}(a,b)$（形状 $a$、尺度 $b$，$a$ 为整数），观测 $X_1,\dots,X_n$ 后验为 $\mathrm{Gamma}(a+\sum x_i,[n+1/b]^{-1})$，于是 $2(nb+1)\lambda/b\sim\chi^2_{2(a+\sum x_i)}$，等尾可信区间为

$$\left[\frac{b}{2(nb+1)}\chi^2_{2(a+\sum x_i),\alpha/2},\ \frac{b}{2(nb+1)}\chi^2_{2(a+\sum x_i),1-\alpha/2}\right].$$

正态模型同样直接：$X_i\sim \mathcal N(\theta,\sigma^2)$ 且先验 $\theta\sim \mathcal N(\mu,\tau^2)$ 时，后验 $\theta\mid x\sim \mathcal N(\delta^B(\bar x),v)$，其中

$$\delta^B(\bar x)=\frac{\sigma^2\mu+n\tau^2\bar x}{\sigma^2+n\tau^2},\qquad v=\frac{\sigma^2\tau^2}{\sigma^2+n\tau^2},$$

可信区间是 $\delta^B(\bar x)\pm z_{1-\alpha/2}\sqrt v$。

可信区间不自动具有名义覆盖概率。Poisson 例中 $\lambda\to\infty$ 时可信区间的覆盖概率趋于 $0$；反过来，置信区间的后验可信概率在 $\sum x_i\to\infty$ 时也趋于 $0$，除非先验尺度满足 $b=1/n$。正态例中也能选参数的极端配置使可信集的覆盖概率趋于 $0$，同时置信集的后验可信概率可以小到接近 $0$。所以两类区间回答的是不同问题：前者关于后验，后者关于重复抽样。

不假定精确模型时可用 bootstrap：以经验分布代替真实分布，从观测样本中有放回抽取 $B$ 个容量为 $n$ 的样本，计算统计量 $\hat\theta^{*1},\dots,\hat\theta^{*B}$。设 $\hat q^*_p$ 是这 $B$ 个值的 $p$ 分位数，$\hat\theta$ 是原样本估计。

!!! abstract "定义 5.2（bootstrap 区间）"
    若取上下分位数 $\hat q^*_{\alpha/2}$ 与 $\hat q^*_{1-\alpha/2}$，则 $[\hat q^*_{\alpha/2},\hat q^*_{1-\alpha/2}]$ 称为**分位数 bootstrap 区间**；若按 $\hat\theta$ 的偏差修正，则可取 $[2\hat\theta-\hat q^*_{1-\alpha/2},\ 2\hat\theta-\hat q^*_{\alpha/2}]$，称为**基本 bootstrap 区间**。

bootstrap 区间只近似名义覆盖，其精度取决于 $\hat\theta$ 的抽样分布能否被重抽样分布逼近；样本小或统计量对极端值敏感时，两者可能相差很大。

## 6. 区间估计的评价与最优性

覆盖概率达到要求只是及格线：同样 $1-\alpha$ 的区间可以很宽，也可以在别的参数值附近覆盖过多。评价区间的基本量是尺寸（区间的长度或体积）与假值覆盖概率；这一节给出最短区间、一致最精确、无偏与最高后验密度几条最优性准则。

!!! abstract "定理 6.1（单峰密度下的最短区间）"
    设概率密度 $f$ 单峰，众数为 $x^*$。若区间 $[a,b]$ 满足 (i) $\int_a^b f(x)\,dx=1-\alpha$；(ii) $f(a)=f(b)>0$；(iii) $a\le x^*\le b$，则 $[a,b]$ 是所有满足 (i) 的区间中最短的。

??? note "证明"
    **要证**：对任何 $b'-a'<b-a$ 的区间 $[a',b']$，都有 $\int_{a'}^{b'}f<1-\alpha$。

    **已知**：(1) $f$ 在 $x^*$ 左侧不减、右侧不增；(2) $[a,b]$ 满足条件 (i)–(iii)。

    **第一步**（不跨众数）：不妨设 $a'\le a$（否则对称处理）。若 $b'\le a$，由单峰性，$[a',b']$ 上 $f\le f(b')\le f(a)$，故 $\int_{a'}^{b'}f\le f(a)(b'-a')<f(a)(b-a)\le\int_a^b f=1-\alpha$。

    **第二步**（跨过 $a$）：若 $a'\le a<b'<b$，则 $\int_{a'}^{b'}f-\int_a^b f=\int_{a'}^a f-\int_{b'}^b f\le f(a)(a-a')-f(b)(b-b')=f(a)[(b'-a')-(b-a)]<0$；其余位置关系对称。

    **结论**：$[a,b]$ 最短；等尾区间（$f(a)=f(b)$）因此是单峰密度下的最优结构。$\square$

对对称单峰密度（如 $z$、$t$），等尾就是最短；对 $\chi^2$ 这类偏斜密度，最短区间要求 $f(a)=f(b)$，并不等尾。伽马尺度参数的例子更提醒长度要按正确的尺度算：$X\sim\mathrm{Gamma}(k,\beta)$、$Y=X/\beta$ 时区间 $\{\beta:x/b\le\beta\le x/a\}$ 的长度与 $1/a-1/b$ 成比例，最优条件不是 $f_Y(a)=f_Y(b)$，而是 $f_Y(b)b^2=f_Y(a)a^2$。对期望长度准则也可用同一定理：$t$ 区间 $\bar X\pm t_{n-1,1-\alpha/2}S/\sqrt n$ 在固定 $1-\alpha$ 下已使期望长度最小。

!!! abstract "定义 6.2（假值覆盖与一致最精确）"
    对区间 $C(X)=[L(X),U(X)]$ 及 $\theta'\ne\theta$，假值覆盖概率是 $P_\theta(\theta'\in C(X))$；单侧时按方向限制 $\theta'$。若 $C^*$ 在所有 $1-\alpha$ 置信集中对每个 $\theta'\ne\theta$ 都极小化这个概率，称 $C^*$ 为**一致最精确**（UMA）置信集。

!!! abstract "定理 6.3（UMP 检验反转给出 UMA 区间）"
    设 $A^*(\theta_0)$ 是 $H_0:\theta=\theta_0$ 对 $H_1:\theta>\theta_0$ 的 UMP 水平 $\alpha$ 接受域，$C^*$ 为其反转。则对任何 $1-\alpha$ 置信集 $C$ 和一切 $\theta'<\theta$，有 $P_\theta(\theta'\in C^*(X))\le P_\theta(\theta'\in C(X))$。

??? note "证明"
    **要证**：对一切 $\theta'<\theta$，反转 UMP 检验所得区间的假值覆盖概率最小。

    **已知**：(1) $A^*(\theta')$ 是 $H_0:\theta=\theta'$ 对 $H_1:\theta>\theta'$ 的 UMP 水平 $\alpha$ 检验的接受域；(2) $C$ 是任意 $1-\alpha$ 置信集，$A$ 是其反转检验的接受域，对应检验水平至多为 $\alpha$。

    **第一步**（反转事件）：$\{\theta'\in C^*(X)\}=\{X\in A^*(\theta')\}$，$\{\theta'\in C(X)\}=\{X\in A(\theta')\}$。

    **第二步**（比功效）：因 $\theta>\theta'$，UMP 检验在 $\theta$ 的功效不小于 $A$ 的功效，即 $P_\theta(X\notin A^*)\ge P_\theta(X\notin A)$，取补即得 $P_\theta(X\in A^*)\le P_\theta(X\in A)$。

    **结论**：$C^*$ 是 UMA 置信下界；$H_1:\theta<\theta_0$ 的反转给出 UMA 置信上界。$\square$

单侧 UMP 检验一般存在，所以单侧 UMA 区间也一般存在；双侧问题通常没有 UMP 检验，因此没有 UMA 区间。双侧区间改用无偏性：

!!! abstract "定义 6.4（无偏置信集）"
    若 $1-\alpha$ 置信集 $C$ 满足 $P_\theta(\theta'\in C(X))\le1-\alpha$ 对一切 $\theta'\ne\theta$，称 $C$ 为**无偏**置信集。反转无偏检验 $H_0:\theta=\theta_0$ 对 $H_1:\theta\ne\theta_0$ 得到无偏置信集；正态均值与 $t$ 的双侧区间都是无偏的。

!!! abstract "定理 6.5（Pratt 长度公式）"
    设 $C(x)=[L(x),U(x)]$ 是置信区间，$L(x),U(x)$ 都关于 $x$ 增。则对任意 $\theta^*$，

    $$\mathbb{E}_{\theta^*}\big[\mathrm{Length}(C(X))\big]=\int_{\theta\ne\theta^*}P_{\theta^*}\big(\theta\in C(X)\big)\,d\theta.$$

??? note "证明"
    **要证**：区间的期望长度等于它在各假值处的覆盖概率之积分。

    **已知**：(1) $C(x)=[L(x),U(x)]$ 是置信区间；(2) $L,U$ 关于 $x$ 增。

    **第一步**（长度写成积分）：$\mathrm{Length}(C(x))=\int_{L(x)}^{U(x)}d\theta$，故 $\mathbb{E}_{\theta^*}[\mathrm{Length}(C(X))]=\int_{\mathcal X}\int_{L(x)}^{U(x)}f(x\mid\theta^*)\,d\theta\,dx$。

    **第二步**（反转并交换积分）：因 $L,U$ 关于 $x$ 增，$\theta\in C(x)\iff U^{-1}(\theta)\le x\le L^{-1}(\theta)$；由 Fubini 定理交换积分次序得 $\int_\Theta\int_{U^{-1}(\theta)}^{L^{-1}(\theta)}f(x\mid\theta^*)\,dx\,d\theta=\int_\Theta P_{\theta^*}(\theta\in C(X))\,d\theta$，单点 $\theta=\theta^*$ 不影响积分，故积分域可写成 $\theta\ne\theta^*$。

    **结论**：期望长度等于假值覆盖概率的总和；在双侧情形，极小化假值覆盖概率（Neyman 最短）也压低了期望长度。$\square$

!!! abstract "推论 6.6（HPD 区域）"
    若后验密度 $\pi(\theta\mid x)$ 单峰，则最短的可信区间由

    $$\big\{\theta:\pi(\theta\mid x)\ge k\big\},\qquad \int_{\{\theta:\pi(\theta\mid x)\ge k\}}\pi(\theta\mid x)\,d\theta=1-\alpha$$

    给出；该集合称为**最高后验密度**（HPD）区域。

后验单峰时 HPD 的两个端点密度相等，正是定理 6.1 的最优结构；后验偏斜时 HPD 也不对称，这与等尾可信区间不同。
尺寸与覆盖的权衡还可以放进损失函数 $L(\theta,C)=b\,\mathrm{Length}(C)-I_C(\theta)$（$I_C$ 为示性函数），其风险为 $R=b\mathbb{E}_\theta[\mathrm{Length}(C(X))]-P_\theta(\theta\in C(X))$；对 $X\sim \mathcal N(\mu,\sigma^2)$ 与 $C(x)=[x-c\sigma,x+c\sigma]$，$R=2bc\sigma-[2\Phi(c)-1]$。当 $b\sigma>1/\sqrt{2\pi}$ 时最优退化为点估计 $c=0$；当 $b\sigma<1/\sqrt{2\pi}$ 时最优 $c=\sqrt{-2\log(b\sigma\sqrt{2\pi})}$。

## 例题

!!! example "例 1.1（覆盖概率的两种命运）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $U(0,\theta)$，$Y=\max X_i$。对 $1\le a<b$ 求 $[aY,bY]$ 的覆盖概率；对 $0\le c<d$ 求 $[Y+c,Y+d]$ 在 $\theta\ge d$ 时的覆盖概率，并说明它的置信系数。

??? note "解答"
    令 $T=Y/\theta$，其密度为 $f_T(t)=nt^{n-1}$（$0\le t\le1$）。于是

    $$P_\theta(\theta\in[aY,bY])=P_\theta(1/b\le T\le1/a)=\int_{1/b}^{1/a}nt^{n-1}\,dt=\left(\frac1a\right)^n-\left(\frac1b\right)^n,$$

    与 $\theta$ 无关。对第二个区间，$T\in[1-d/\theta,1-c/\theta]$，故

    $$P_\theta(\theta\in[Y+c,Y+d])=\left(1-\frac c\theta\right)^n-\left(1-\frac d\theta\right)^n,$$

    它随 $\theta\to\infty$ 趋于 $0$，故置信系数为 $0$。这说明覆盖概率取常数时才能直接由公式读出置信系数，否则必须对 $\theta$ 取下确界。

!!! example "例 2.1（反转单侧 t 检验）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal N(\mu,\sigma^2)$，$\sigma^2$ 未知。反转 $H_0:\mu=\mu_0$ 对 $H_1:\mu<\mu_0$ 的水平 $\alpha$ 检验，求 $\mu$ 的 $1-\alpha$ 置信上界。

??? note "解答"
    拒绝域为 $\{(\bar x-\mu_0)/(s/\sqrt n)<-t_{n-1,1-\alpha}\}$，故接受域是 $\mu_0\le\bar x+t_{n-1,1-\alpha}s/\sqrt n$。由定理 2.1，$C(x)=(-\infty,\bar x+t_{n-1,1-\alpha}s/\sqrt n]$ 是 $1-\alpha$ 置信集。单侧检验把全部 $\alpha$ 的失误放在左侧尾部，所以用 $t_{n-1,1-\alpha}$ 而不是双侧的 $t_{n-1,1-\alpha/2}$；它只提供上界，但在该方向上比双侧区间的上端更紧。

!!! example "例 3.1（Poisson 的精确区间与可信区间）"
    设 $n=10$，观测到 $Y=\sum X_i=6$，取 $1-\alpha=0.90$。已知 $\chi^2_{12,0.05}\approx5.23$、$\chi^2_{14,0.05}\approx6.571$、$\chi^2_{14,0.95}\approx23.685$。求 $\lambda$ 的 Garwood 精确区间与取 $\mathrm{Gamma}(1,1)$ 先验的等尾可信区间，并比较二者。

??? note "解答"
    精确区间由定理 4.2：

    $$\left[\frac{\chi^2_{12,0.05}}{20},\frac{\chi^2_{14,0.95}}{20}\right]=[0.262,1.184].$$

    取 $a=b=1$ 时后验满足 $2(10+1)\lambda\sim\chi^2_{2(6+1)}$，等尾可信区间为

    $$\left[\frac{\chi^2_{14,0.05}}{22},\frac{\chi^2_{14,0.95}}{22}\right]=[0.299,1.077].$$

    可信区间更短，两个端点都向区间内部收缩；数值差异反映先验提供的信息，但它的频率覆盖概率并不对所有 $\lambda$ 等于 $0.90$，不能按置信区间的意义解读。

## 习题

1. 设 $X\sim\mathrm{Binomial}(10,p)$，观测 $x=1$。写出 Clopper–Pearson 的 95% 置信区间端点方程，解出下端并求上端的数值（提示：下端用 $P_p(X\ge1)=1-(1-p)^{10}$）。
2. 设 $X\sim\mathrm{Exp}(1)$。求覆盖概率 95% 的最短区间，并与等尾区间比较长度。
3. 设 $X\sim \mathcal N(\mu,1)$、$n=1$。用 UMP 检验反转写出 $\mu$ 的 95% 置信下界，说明为什么它是 UMA 的，并解释双侧 95% 区间为什么不是 UMA 的。

??? note "习题答案"
    **1.** 下端满足 $P_{p_L}(X\ge1)=1-(1-p_L)^{10}=0.025$，故 $p_L=1-0.975^{1/10}\approx0.0025$；上端满足 $P_{p_U}(X\le1)=(1-p_U)^{10}+10p_U(1-p_U)^9=0.025$，数值解为 $p_U\approx0.445$。因为 $X$ 只取整数，覆盖概率在 $p$ 上呈锯齿形，这个区间处处至少覆盖 95%，通常略高于 95%。

    **2.** 指数密度在 $[0,\infty)$ 上严格递减；固定长度 $c$ 时 $\int_a^{a+c}e^{-x}\,dx=e^{-a}(1-e^{-c})$ 随 $a$ 递减，故最短区间从 $0$ 开始：$\int_0^b e^{-x}\,dx=0.95$ 给出 $b=-\log0.05\approx2.996$。等尾区间为 $[-\log0.975,\,-\log0.025]\approx[0.025,3.689]$，长度约 $3.664$，比最短区间长约 $22\%$。

    **3.** $H_0:\mu=\mu_0$ 对 $H_1:\mu>\mu_0$ 的 UMP 检验在 $x-\mu_0>1.645$ 时拒绝，反转得 $C(x)=[x-1.645,\infty)$。由定理 6.3，它极小化一切 $\mu'<\mu$ 的假值覆盖概率，故为 UMA。双侧 $H_1:\mu\ne\mu_0$ 没有 UMP 检验，故双侧区间没有 UMA；它只能做到无偏，其假值覆盖概率不超过 $1-\alpha$。

## 相关页面

- [统计推断](statistical-inference.md)：点估计、区间估计与假设检验的全景。
- [点估计](estimation-mle.md)：区间中心与似然比检验的来源。
- [数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)：区间估计可以只依赖充分统计量。
- [假设检验](hypothesis-testing.md)：接受域、功效与 UMP 检验，反转即得置信集。
- [大样本理论](asymptotic-theory.md)：样本量增大时的渐近区间与中心极限定理。
- [概率论基础](../probability/foundations.md)：正态、$t$、$\chi^2$、$F$ 分布与分位数。
- [数理统计](index.md)：本模块的页面索引与阅读顺序。
