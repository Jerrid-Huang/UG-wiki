# 区间估计

点估计只给出一个数，却说不清它与真值可能相差多远；区间估计把答案换成随机范围，并用反复抽样下覆盖真值的概率标定可靠程度。本页先明确覆盖概率与置信系数，再讲检验反转与枢轴量两条构造路线，随后处理枢轴化分布函数、贝叶斯可信区间与 bootstrap 区间，最后用最短区间与一致最精确准则评价好坏。

!!! tip "前置与后续"
    前置：[点估计](estimation-mle.md)给出无偏性、抽样分布与 Bayes 后验；[假设检验](hypothesis-testing.md)给出接受域、功效与似然比检验。
    后续：[大样本理论](asymptotic-theory.md)讨论观测数增大时的渐近区间；[统计推断](statistical-inference.md)把三种推断工具收成一页速览。

## 1. 置信系数：随机区间覆盖真值的概率

点估计回答「参数大约是多少」，一个数值却无法说明它与真值可能相差多远；更诚实的问题是「哪些参数值与这组数据相容」。区间估计用两个统计量夹出随机范围，用反复抽样时覆盖参数的比例衡量可靠程度。本节先分清固定参数与随机区间，再解释置信系数为何要取下确界。

!!! abstract "定义 1.1（区间估计量与置信系数）"
    设 $X_1,\dots,X_n$ 独立同分布，概率密度或概率质量函数为 $f(x\mid\theta)$，$\theta\in\Theta$，记 $X=(X_1,\dots,X_n)$。若统计量 $L(X),U(X)$ 满足 $L(X)\le U(X)$，称随机区间 $[L(X),U(X)]$ 为 $\theta$ 的**区间估计量**（interval estimator）；观测到 $X=x$ 后断言 $L(x)\le\theta\le U(x)$。它的**覆盖概率**（coverage probability）是 $P_\theta(\theta\in[L(X),U(X)])$，下确界 $\inf_{\theta\in\Theta}P_\theta(\theta\in[L(X),U(X)])$ 称为**置信系数**（confidence coefficient）；给定 $0<\alpha<1$，若覆盖概率对一切 $\theta$ 至少为 $1-\alpha$，则称该集合为 $1-\alpha$ **置信集**，它是区间时称为 $1-\alpha$ **置信区间**。定义不要求覆盖概率对所有 $\theta$ 都等于 $1-\alpha$，也允许 $L=-\infty$ 或 $U=+\infty$ 得到单侧区间。

!!! abstract "命题 1.1（均匀尺度族的覆盖概率）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $U(0,\theta)$，支撑 $S_\theta=(0,\theta)$ 随 $\theta$ 移动，$Y=\max_i X_i$。对 $1\le a<b$，区间 $[aY,bY]$ 的覆盖概率为
    
    $$P_\theta(\theta\in[aY,bY])=\left(\frac1a\right)^n-\left(\frac1b\right)^n,$$
    
    与 $\theta$ 无关，故置信系数就是该值；$a=1$ 时区间退化为 $[Y,bY]$。

??? note "证明"
    **要证**：$P_\theta(\theta\in[aY,bY])=(1/a)^n-(1/b)^n$，且与 $\theta$ 无关。
    
    **已知**：$X_1,\dots,X_n$ 独立同分布服从 $U(0,\theta)$，$Y=\max_i X_i$。
    
    **第一步**（标准化）：令 $T=Y/\theta$。对 $0\le t\le1$，$F_T(t)=P_\theta(Y\le\theta t)=t^n$，故 $T$ 的密度为 $nt^{n-1}$。
    
    **第二步**（事件与积分）：$\theta\in[aY,bY]\iff1/b\le T\le1/a$，于是
    
    $$P_\theta(\theta\in[aY,bY])=\int_{1/b}^{1/a}nt^{n-1}\,\mathrm{d}t=\left(\frac1a\right)^n-\left(\frac1b\right)^n.$$
    
    **结论**：覆盖概率不依赖 $\theta$，故它就是置信系数。$\square$

覆盖概率随 $\theta$ 变化时不能只看某一点：对 $[Y+c,Y+d]$（$0\le c<d$，$\theta\ge d$），同样的标准化给出覆盖概率 $(1-c/\theta)^n-(1-d/\theta)^n$，它在 $\theta\to\infty$ 时趋于 $0$，所以置信系数是 $0$，尽管对每个固定 $\theta$ 区间仍有正概率覆盖真值。另一方面，参数 $\theta$ 在观测到 $X=x$ 后是固定的，$[L(x),U(x)]$ 是否覆盖它已不是随机事件；覆盖概率只描述反复造区间这一过程的成功比例。

## 2. 检验反转：接受域与置信集的截面

同一个问题可以问「哪些参数值与数据相容」，也可以问「哪些原假设不会被拒绝」。把每个参数点的水平 $\alpha$ 接受域收集起来，恰好就是置信集；这条对应不是类比，而是定义层面的等价。因此可以先构造检验，再反解出区间或置信集；本节同时说明反转法为什么不保证结果是区间。

!!! abstract "定义 2.1（接受域与反转）"
    设样本 $X$ 的分布由 $\theta\in\Theta$ 决定。对每个 $\theta_0\in\Theta$，检验 $H_0:\theta=\theta_0$ 的水平 $\alpha$ 接受域是满足 $P_{\theta_0}(X\in A(\theta_0))\ge1-\alpha$ 的集合 $A(\theta_0)$。给定观测 $x$，把该族接受域反转得
    
    $$C(x)=\{\theta_0:\,x\in A(\theta_0)\}.$$
    
    定义只要求每个 $A(\theta_0)$ 是水平 $\alpha$ 接受域；$C(x)$ 未必是区间，也未必只有一个连通分支。

!!! abstract "定理 2.1（检验与置信集的对偶）"
    若对每个 $\theta_0\in\Theta$，$A(\theta_0)$ 是 $H_0:\theta=\theta_0$ 的水平 $\alpha$ 接受域，则定义 2.1 的 $C(X)$ 是置信系数至少 $1-\alpha$ 的置信集。反之，若 $C(X)$ 是 $1-\alpha$ 置信集，令 $A(\theta_0)=\{x:\theta_0\in C(x)\}$，则 $A(\theta_0)$ 是水平 $\alpha$ 检验的接受域。

??? note "证明"
    **要证**：由接受域反转出的置信集覆盖概率至少 $1-\alpha$；由置信集反转出的检验第一类错误概率至多 $\alpha$。
    
    **已知**：(1) $P_{\theta_0}(X\in A(\theta_0))\ge1-\alpha$ 对每个 $\theta_0$ 成立；(2) $C(x)=\{\theta_0:x\in A(\theta_0)\}$。
    
    **第一步**（由检验到区间）：固定 $\theta$。由定义，$\theta\in C(X)\iff X\in A(\theta)$，故 $P_\theta(\theta\in C(X))=P_\theta(X\in A(\theta))\ge1-\alpha$。
    
    **第二步**（由区间到检验）：在 $A(\theta_0)=\{x:\theta_0\in C(x)\}$ 下，检验拒绝 $H_0$ 的事件是 $\{X\notin A(\theta_0)\}=\{\theta_0\notin C(X)\}$，其概率至多 $\alpha$。
    
    **结论**：参数空间中的置信集与样本空间中的接受域互为截面。$\square$

双侧检验给出双侧区间，单侧检验给出单侧区间；似然比检验的接受域反转后得到似然函数较高的一批参数值。离散分布会带来麻烦：$X\sim\mathrm{Binomial}(3,p)$ 时按概率从大到小构造接受域（Sterne），在 $1-\alpha=0.442$ 下 $x=0$ 的反转结果是 $[0,0.305)\cup(0.362,0.366)$，不是区间；这说明反转法只保证置信集，要得到区间还需单调性或其他结构。

## 3. 枢轴量：从已知分布反解区间

要直接控制覆盖概率，先找一个分布完全已知的量：它的分位数是常数，把它夹在两个分位数之间，再对参数反解，便得到区间。位置问题取差、尺度问题取比是最常见的构造；当参数既不是位置也不是尺度时，概率积分变换仍能给出一个通用枢轴，只是反解要借助分布函数关于参数的单调性。

!!! abstract "定义 3.1（枢轴量）"
    设样本分布由 $\theta\in\Theta$ 决定。若函数 $Q(X,\theta)$ 的分布不依赖 $\theta$（也不含其他未知参数），即对任意集合 $B$，$P_\theta(Q(X,\theta)\in B)$ 与 $\theta$ 无关，则称 $Q$ 为**枢轴量**（pivotal quantity）。枢轴量的分位数是常数；定义不要求 $Q(X,\theta)$ 关于 $\theta$ 单调，单调性是保证反解结果为区间的额外条件。

!!! abstract "定理 3.1（枢轴量法）"
    设 $Q(X,\theta)$ 是枢轴量，$a<b$ 使 $P_\theta(a\le Q(X,\theta)\le b)=1-\alpha$。若对每个观测 $x$，集合
    
    $$C(x)=\{\theta:\,a\le Q(x,\theta)\le b\}$$
    
    都是区间，则 $C(X)$ 是置信系数 $1-\alpha$ 的置信区间；若 $Q(x,\cdot)$ 关于 $\theta$ 单调，则 $C(x)$ 必为区间，且 $Q$ 关于 $\theta$ 递减时两端点顺序相反。

??? note "证明"
    **要证**：$C(X)$ 的覆盖概率恒为 $1-\alpha$；当 $Q(x,\cdot)$ 单调时 $C(x)$ 是区间。
    
    **已知**：(1) $Q(X,\theta)$ 的分布不依赖 $\theta$；(2) $P_\theta(a\le Q(X,\theta)\le b)=1-\alpha$。
    
    **第一步**（事件等价）：固定 $\theta$。由 $C$ 的定义，
    
    $$\{\theta\in C(X)\}=\{a\le Q(X,\theta)\le b\}.$$
    
    **第二步**（取概率与单调性）：两边取 $P_\theta$ 得 $P_\theta(\theta\in C(X))=1-\alpha$；若 $Q(x,\cdot)$ 单调，不等式 $a\le Q(x,\theta)\le b$ 的解集是端点互换的一个区间。
    
    **结论**：$C(X)$ 是 $1-\alpha$ 置信区间。$\square$

约定 $z_p$、$t_{\nu,p}$、$\chi^2_{\nu,p}$、$F_{\nu_1,\nu_2,p}$ 分别表示标准正态、自由度 $\nu$ 的 $t$ 与 $\chi^2$、自由度 $(\nu_1,\nu_2)$ 的 $F$ 分布的 $p$ 分位数（即 $P(Y\le y_p)=p$），并记 $S^2=\frac1{n-1}\sum_{i=1}^n(X_i-\bar X)^2$。设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal N(\mu,\sigma^2)$，则

$$\frac{\bar X-\mu}{\sigma/\sqrt n}\sim\mathcal N(0,1),\qquad \frac{\bar X-\mu}{S/\sqrt n}\sim t_{n-1},\qquad \frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1},$$

反解得到 $\sigma$ 已知时 $\bar X\pm z_{1-\alpha/2}\sigma/\sqrt n$、$\sigma$ 未知时 $\bar X\pm t_{n-1,1-\alpha/2}S/\sqrt n$，以及方差区间

$$\left[\frac{(n-1)S^2}{\chi^2_{n-1,1-\alpha/2}},\ \frac{(n-1)S^2}{\chi^2_{n-1,\alpha/2}}\right].$$

两独立正态样本 $X_1,\dots,X_m$ 与 $Y_1,\dots,Y_n$ 的方差分别为 $\sigma_X^2,\sigma_Y^2$，样本方差记为 $S_X^2,S_Y^2$，则 $(S_X^2/S_Y^2)/(\sigma_X^2/\sigma_Y^2)\sim F_{m-1,n-1}$，$\sigma_X^2/\sigma_Y^2$ 的 $1-\alpha$ 区间为

$$\left[\frac{S_X^2/S_Y^2}{F_{m-1,n-1,1-\alpha/2}},\ \frac{S_X^2/S_Y^2}{F_{m-1,n-1,\alpha/2}}\right].$$

单侧区间只保留对应一侧尾概率，例如均值的单侧界改用 $z_{1-\alpha}$ 或 $t_{n-1,1-\alpha}$；等尾取法对 $z$ 与 $t$ 最优，但 $\chi^2$ 分布偏斜，等尾的方差区间未必最短。

## 4. 枢轴化分布函数：连续与离散的分界

当参数既不是位置也不是尺度时，仍有一个几乎通用的枢轴：概率积分变换。只要 $F_T(t\mid\theta)$ 关于 $t$ 连续、关于 $\theta$ 单调，$F_T(T\mid\theta)$ 的分布就与 $\theta$ 无关；把它夹在两个分位数之间再解出参数，便得到区间。离散分布没有连续枢轴，只能改用尾概率并接受保守性。

!!! abstract "定义 4.1（枢轴化分布函数）"
    设 $T$ 是连续型统计量，分布函数 $F_T(t\mid\theta)$ 关于 $t$ 连续。以 $T$ 代入分布函数得到的 $F_T(T\mid\theta)$ 称为**枢轴化分布函数**；当它不依赖 $\theta$ 时（连续情形由概率积分变换自动成立，$F_T(T\mid\theta)\sim U(0,1)$），它就是枢轴量。离散情形记 $\bar F_T(t\mid\theta)=P(T\ge t\mid\theta)$，只用 $F_T(T\mid\theta)$ 与 $\bar F_T(T\mid\theta)$ 作保守构造；定义不要求这两个量服从均匀分布。

!!! abstract "定理 4.1（连续型枢轴化分布函数）"
    设 $T$ 为连续型统计量，$F_T(t\mid\theta)$ 关于 $t$ 连续且关于 $\theta$ 严格单调，取 $\alpha_1,\alpha_2>0$、$\alpha_1+\alpha_2=\alpha<1$。若 $F_T(t\mid\theta)$ 关于 $\theta$ 递减，由 $F_T(t\mid\theta_U(t))=\alpha_1$、$F_T(t\mid\theta_L(t))=1-\alpha_2$ 定义端点；若关于 $\theta$ 递增，则由 $F_T(t\mid\theta_L(t))=\alpha_1$、$F_T(t\mid\theta_U(t))=1-\alpha_2$ 定义。则 $[\theta_L(T),\theta_U(T)]$ 是 $\theta$ 的 $1-\alpha$ 置信区间。

??? note "证明"
    **要证**：由上述端点定义的区间覆盖概率为 $1-\alpha$。
    
    **已知**：(1) $F_T(t\mid\theta)$ 关于 $t$ 连续、关于 $\theta$ 严格单调；(2) $\alpha_1+\alpha_2=\alpha$；(3) 端点由框内方程定义。
    
    **第一步**（构造接受域）：固定 $\theta_0$。由概率积分变换，$F_T(T\mid\theta_0)\sim U(0,1)$，故 $\{t:\alpha_1\le F_T(t\mid\theta_0)\le1-\alpha_2\}$ 的概率为 $1-\alpha$，它是水平 $\alpha$ 检验的接受域。
    
    **第二步**（反转接受域）：以递减情形为例。因 $F_T(t\mid\theta)$ 关于 $\theta$ 递减，$F_T(t\mid\theta_0)\ge\alpha_1\iff\theta_0\le\theta_U(t)$，$F_T(t\mid\theta_0)\le1-\alpha_2\iff\theta_0\ge\theta_L(t)$；所以该接受域反转后正是 $\{\theta_0:\theta_L(t)\le\theta_0\le\theta_U(t)\}$。由定理 2.1，其覆盖概率为 $1-\alpha$；递增情形对称。
    
    **结论**：$[\theta_L(T),\theta_U(T)]$ 是 $1-\alpha$ 置信区间。$\square$

离散情形没有均匀枢轴，需用两个尾概率并接受保守性：$F_T(t\mid\theta)$ 关于 $\theta$ 递减时，由 $P(T\le t\mid\theta_U(t))=\alpha_1$、$P(T\ge t\mid\theta_L(t))=\alpha_2$ 定义端点。对离散分布，$F_T(T\mid\theta)$ 与 $\bar F_T(T\mid\theta)$ 的分布都随机大于均匀分布，即对 $0\le u\le1$ 有 $P_\theta(F_T(T\mid\theta)\ge u)\ge1-u$ 与 $P_\theta(\bar F_T(T\mid\theta)\ge u)\ge1-u$；取 $u=\alpha_1,\alpha_2$ 并用 Bonferroni 不等式，两事件之交正是 $\{\theta_L(T)\le\theta\le\theta_U(T)\}$，故覆盖概率至少 $1-\alpha_1-\alpha_2=1-\alpha$。

Poisson 样本 $Y=\sum_i X_i\sim\mathrm{Poisson}(n\lambda)$ 给出 Garwood 区间

$$\left[\frac{\chi^2_{2Y,\alpha/2}}{2n},\ \frac{\chi^2_{2(Y+1),1-\alpha/2}}{2n}\right],$$

$Y=0$ 时左端点为 $0$；二项样本 $X\sim\mathrm{Binomial}(n,p)$ 给出 Clopper–Pearson 区间，端点由 $P_{p_L}(X\ge x)=\alpha/2$、$P_{p_U}(X\le x)=\alpha/2$ 决定（$x=0$ 时下端为 $0$，$x=n$ 时上端为 $1$）。精确区间保守且端点要解方程；样本大时可改用 Wald 区间 $\hat p\pm z_{1-\alpha/2}\sqrt{\hat p(1-\hat p)/n}$（$\hat p=x/n$）与 $\hat\lambda\pm z_{1-\alpha/2}\sqrt{\hat\lambda/n}$（$\hat\lambda=\bar X$），但 $np$ 小或 $\hat p$ 接近 $0,1$ 时覆盖不足。

## 5. 贝叶斯可信区间与 bootstrap：两种概率

频率派区间只对反复抽样的程序给出保证；若给 $\theta$ 指定先验，便可以直接说给定数据后 $\theta$ 落在某集合的后验概率。这两种概率的解释不同，不能互换；当模型不确定时，bootstrap 用经验分布替代总体，给出不依赖精确模型的近似区间，同样只保证近似覆盖。

!!! abstract "定义 5.1（可信集）"
    设先验密度为 $\pi(\theta)$，给定 $X=x$ 后后验密度为 $\pi(\theta\mid x)\propto f(x\mid\theta)\pi(\theta)$（离散参数时把积分换成求和）。若 $C\subset\Theta$ 满足 $P(\theta\in C\mid x)=\int_C\pi(\theta\mid x)\,\mathrm{d}\theta\ge1-\alpha$，称 $C$ 为 $1-\alpha$ **可信集**（credible set）；若 $C$ 是区间，称**可信区间**。定义中的概率是给定数据后的后验概率，不涉及重复抽样。

!!! abstract "定义 5.2（bootstrap 区间）"
    以观测样本的经验分布 $\hat F_n$（每个观测值权重 $1/n$）代替真实分布，从观测样本中有放回抽取 $B$ 个容量为 $n$ 的样本，计算统计量得 $\hat\theta^{*1},\dots,\hat\theta^{*B}$。记 $\hat q_p^*$ 为这 $B$ 个值的 $p$ 分位数，$\hat\theta$ 为原样本估计。取 $[\hat q_{\alpha/2}^*,\hat q_{1-\alpha/2}^*]$ 为**分位数 bootstrap 区间**，取 $[2\hat\theta-\hat q_{1-\alpha/2}^*,\,2\hat\theta-\hat q_{\alpha/2}^*]$ 为**基本 bootstrap 区间**。定义不要求 $\hat F_n$ 等于真实分布，也不保证覆盖概率恰为 $1-\alpha$。

!!! abstract "定理 5.1（Poisson–Gamma 后验的可信区间）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $\mathrm{Poisson}(\lambda)$，先验 $\lambda\sim\mathrm{Gamma}(a,b)$（形状 $a$、尺度 $b$）。给定观测 $x=(x_1,\dots,x_n)$，后验为 $\mathrm{Gamma}\big(a+\sum_i x_i,\,b/(nb+1)\big)$，在后验下 $2(nb+1)\lambda/b\sim\chi^2_{2(a+\sum_i x_i)}$，等尾可信区间为
    
    $$\left[\frac{b}{2(nb+1)}\chi^2_{2(a+\sum_i x_i),\alpha/2},\ \frac{b}{2(nb+1)}\chi^2_{2(a+\sum_i x_i),1-\alpha/2}\right].$$

??? note "推导"
    **要证**：后验是 $\mathrm{Gamma}\big(a+\sum_i x_i,b/(nb+1)\big)$，且框内区间在给定观测下的后验概率为 $1-\alpha$。
    
    **已知**：(1) 样本 $\mathrm{Poisson}(\lambda)$、先验 $\mathrm{Gamma}(a,b)$（形状 $a$、尺度 $b$）；(2) 若 $\lambda\sim\mathrm{Gamma}(k,\beta)$，则 $2\lambda/\beta\sim\chi^2_{2k}$。
    
    **第一步**（后验）：似然与先验分别为 $\prod_i\lambda^{x_i}\mathrm e^{-n\lambda}/x_i!$ 与 $\lambda^{a-1}\mathrm e^{-\lambda/b}/(b^a\Gamma(a))$，忽略与 $\lambda$ 无关的因子得
    
    $$\pi(\lambda\mid x)\propto\lambda^{a+\sum_i x_i-1}\mathrm e^{-\lambda(n+1/b)},$$
    
    故后验为 $\mathrm{Gamma}\big(a+\sum_i x_i,b/(nb+1)\big)$。
    
    **第二步**（等尾区间）：于是 $2(nb+1)\lambda/b\sim\chi^2_{2(a+\sum_i x_i)}$；取 $[\chi^2_{k,\alpha/2},\chi^2_{k,1-\alpha/2}]$（$k=2(a+\sum_i x_i)$）夹住该枢轴量再对 $\lambda$ 反解，即得框内公式。
    
    **结论**：后验是所示伽马分布，所给区间是等尾可信区间。$\square$

可信区间不自动具有名义覆盖概率：在 Poisson 例中，固定先验下当真值 $\lambda$ 增大时等尾可信区间会系统偏离真值，其频率覆盖概率趋于 $0$；反过来，置信区间的后验可信概率在先验与数据冲突时也可以很小。正态模型 $X_i\sim\mathcal N(\theta,\sigma^2)$（$\sigma^2$ 已知）、先验 $\theta\sim\mathcal N(\mu,\tau^2)$ 时后验为 $\mathcal N(\delta^B(\bar x),v)$，其中

$$\delta^B(\bar x)=\frac{\sigma^2\mu+n\tau^2\bar x}{\sigma^2+n\tau^2},\qquad v=\frac{\sigma^2\tau^2}{\sigma^2+n\tau^2},$$

可信区间为 $\delta^B(\bar x)\pm z_{1-\alpha/2}\sqrt v$。bootstrap 区间只近似名义覆盖，精度取决于 $\hat\theta$ 的抽样分布能否被重抽样分布逼近；样本小或统计量对极端值敏感时偏差可能很大。

## 6. 最优区间：最短长度与一致最精确

覆盖概率达到要求只是及格线：同样 $1-\alpha$ 的区间可以很宽，也可以在别的参数值附近覆盖过多。评价区间的基本量是长度（或体积）与假值覆盖概率；本节先给单峰密度下的最短区间，再说明一致最优势检验（uniformly most powerful test，UMP）的反转如何产生一致最精确（uniformly most accurate，UMA）区间，最后讨论双侧情形的无偏性与贝叶斯版本。

!!! abstract "定义 6.1（长度、假值覆盖与 UMA）"
    对置信集 $C(X)$，当它是区间时记 $C(X)=[L(X),U(X)]$，$\mathrm{Length}(C(X))=U(X)-L(X)$。对 $\theta'\ne\theta$，**假值覆盖概率**是 $P_\theta(\theta'\in C(X))$；单侧时只比较相应一侧的 $\theta'$。若 $C^*$ 在所有 $1-\alpha$ 置信集中对每个 $\theta'\ne\theta$ 都极小化该概率，称 $C^*$ 为**一致最精确**置信集；若 $P_\theta(\theta'\in C(X))\le1-\alpha$ 对一切 $\theta'\ne\theta$ 成立，称 $C$ 为**无偏**置信集。定义不要求 UMA 区间在所有准则下最优。

!!! abstract "定理 6.1（单峰密度下的最短区间）"
    设概率密度 $f$ 单峰，众数为 $x^*$。若区间 $[a,b]$ 满足 (i) $\int_a^b f(x)\,\mathrm{d}x=1-\alpha$；(ii) $f(a)=f(b)>0$；(iii) $a\le x^*\le b$，则 $[a,b]$ 是所有满足 (i) 的区间中最短的。

??? note "证明"
    **要证**：若 $b'-a'<b-a$，则 $\int_{a'}^{b'}f<1-\alpha$；等价地，任何满足 (i) 的区间都不比 $[a,b]$ 短。
    
    **已知**：(1) $f$ 在 $x^*$ 左侧不减、右侧不增；(2) $[a,b]$ 满足条件 (i)–(iii)；(3) 由 (ii)(iii) 与单峰性，在 $[a,b]$ 上 $f\ge k$，在 $(-\infty,a]\cup[b,\infty)$ 上 $f\le k$，其中 $k=f(a)=f(b)>0$。
    
    **第一步**（真子区间）：若 $a\le a'$ 且 $b'\le b$，则 $[a',b']$ 是 $[a,b]$ 的真子区间，由 $f\ge k>0$ 得 $\int_{a'}^{b'}f<\int_a^b f=1-\alpha$。
    
    **第二步**（向左移）：若 $a'<a$，由长度条件得 $b'<b$。若 $b'\le a$，则 $f\le k$ 给出 $\int_{a'}^{b'}f\le k(b'-a')<k(b-a)\le\int_a^b f=1-\alpha$。若 $b'>a$，由长度条件得 $a-a'<b-b'$，故
    
    $$\int_{a'}^{b'}f=\int_a^b f+\int_{a'}^a f-\int_{b'}^b f\le1-\alpha+k(a-a')-k(b-b')<1-\alpha.$$
    
    **第三步**（向右移）：若 $b'>b$，则 $a'>a$。若 $a'\ge b$，则 $f\le k$ 给出 $\int_{a'}^{b'}f\le k(b'-a')<k(b-a)\le1-\alpha$。若 $a'<b$，由长度条件得 $b'-b<a'-a$，故
    
    $$\int_{a'}^{b'}f=\int_a^b f-\int_a^{a'}f+\int_b^{b'}f\le1-\alpha-k(a'-a)+k(b'-b)<1-\alpha.$$
    
    **结论**：$[a,b]$ 最短；最短区间的两端点等高（$f(a)=f(b)$），对对称单峰密度（如正态与 $t$）这就是等尾区间。$\square$

定理 6.1 的条件 (ii)–(iii) 说明最短区间的两端点等高并夹住众数；对 $\chi^2$ 这类偏斜密度，等尾区间的两端密度不等高，因而未必最短。

!!! abstract "定理 6.2（UMP 检验反转给出 UMA 区间）"
    设 $A^*(\theta_0)$ 是 $H_0:\theta=\theta_0$ 对 $H_1:\theta>\theta_0$ 的 UMP 水平 $\alpha$ 接受域，$C^*$ 为其反转。则对任何 $1-\alpha$ 置信集 $C$ 和一切 $\theta'<\theta$，
    
    $$P_\theta(\theta'\in C^*(X))\le P_\theta(\theta'\in C(X)).$$

??? note "证明"
    **要证**：对一切 $\theta'<\theta$，反转 UMP 检验所得区间的假值覆盖概率最小。
    
    **已知**：(1) $A^*(\theta')$ 是 $H_0:\theta=\theta'$ 对 $H_1:\theta>\theta'$ 的 UMP 水平 $\alpha$ 检验的接受域；(2) $C$ 是任意 $1-\alpha$ 置信集，$A$ 是其反转检验的接受域，由定理 2.1 该检验水平至多为 $\alpha$。
    
    **第一步**（反转事件）：$\{\theta'\in C^*(X)\}=\{X\in A^*(\theta')\}$，$\{\theta'\in C(X)\}=\{X\in A(\theta')\}$。
    
    **第二步**（比功效）：因 $\theta>\theta'$，UMP 检验在 $\theta$ 的功效不小于 $A$ 的功效，即 $P_\theta(X\notin A^*)\ge P_\theta(X\notin A)$，取补即得 $P_\theta(X\in A^*)\le P_\theta(X\in A)$。
    
    **结论**：$C^*$ 是 UMA 置信下界；$H_1:\theta<\theta_0$ 的反转给出 UMA 置信上界。$\square$

单侧 UMP 检验一般存在，故单侧 UMA 区间也一般存在；双侧问题通常没有 UMP 检验，因而没有 UMA 区间，只能退而要求无偏，例如正态均值的 $t$ 双侧区间。后验密度 $\pi(\theta\mid x)$ 单峰时，最短可信区间由 $\{\theta:\pi(\theta\mid x)\ge k\}$ 给出，其中 $k$ 满足 $\int_{\{\pi(\theta\mid x)\ge k\}}\pi(\theta\mid x)\,\mathrm{d}\theta=1-\alpha$，称为最高后验密度（highest posterior density，HPD）区域；它的两个端点后验密度相等，正是定理 6.1 的结构，但在偏斜后验下一般不等尾。

## 例题

!!! example "例 2.1（反转单侧检验）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal N(\mu,\sigma^2)$，$\sigma=2$ 已知，$n=16$，观测 $\bar x=10.2$。检验 $H_0:\mu=\mu_0$ 对 $H_1:\mu<\mu_0$，水平 $\alpha=0.05$，求 $\mu$ 的 $1-\alpha$ 置信上界，并与双侧 $95\%$ 区间比较端点。

??? note "解答"
    **拒绝域**：水平 $0.05$ 的单侧检验在 $(\bar x-\mu_0)/(\sigma/\sqrt n)<-1.645$ 时拒绝，故接受域是 $\mu_0\le\bar x+1.645\sigma/\sqrt n$。
    
    **反解**：由定理 2.1，$C(x)=(-\infty,\bar x+1.645\sigma/\sqrt n]$ 是 $1-\alpha$ 置信集。代入 $\bar x=10.2$、$\sigma/\sqrt n=0.5$ 得上界 $10.2+1.645\times0.5\approx11.02$，即 $(-\infty,11.02]$。
    
    **比较**：双侧 $95\%$ 区间为 $\bar x\pm1.96\times0.5=10.2\pm0.98$，上端 $11.18$；单侧上界把全部 $\alpha$ 放在左尾，上端比双侧区间收紧约 $0.16$。这种单侧反转只提供上界，但在该方向上比双侧区间的对应端点更紧。$\square$

!!! example "例 4.1（Poisson 精确区间与可信区间）"
    设 $n=10$，观测 $Y=\sum_i X_i=6$，取 $1-\alpha=0.90$。已知 $\chi^2_{12,0.05}\approx5.23$、$\chi^2_{14,0.05}\approx6.571$、$\chi^2_{14,0.95}\approx23.685$。求 $\lambda$ 的 Garwood 精确区间与取 $\mathrm{Gamma}(1,1)$ 先验的等尾可信区间，并比较二者。

??? note "解答"
    **精确区间**：$Y\sim\mathrm{Poisson}(10\lambda)$，由离散枢轴化构造，
    
    $$\left[\frac{\chi^2_{12,0.05}}{20},\ \frac{\chi^2_{14,0.95}}{20}\right]\approx[0.262,1.184].$$
    
    **可信区间**：先验 $\lambda\sim\mathrm{Gamma}(1,1)$ 时后验为 $\mathrm{Gamma}(7,1/11)$，故 $22\lambda\sim\chi^2_{14}$，等尾可信区间为
    
    $$\left[\frac{\chi^2_{14,0.05}}{22},\ \frac{\chi^2_{14,0.95}}{22}\right]\approx[0.299,1.077].$$
    
    可信区间更短，两个端点都向区间内部收缩；差异来自先验提供的信息，但其覆盖概率并不对所有 $\lambda$ 等于 $0.90$。$\square$

## 习题

1. 设 $X\sim\mathrm{Binomial}(10,p)$，观测 $x=1$。写出 Clopper–Pearson 的 $95\%$ 置信区间端点方程，求下端数值并给出上端的数值解。
2. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathrm{Exp}(\lambda)$，$n=1$，观测 $x=1$。以 $Y=\lambda X\sim\mathrm{Exp}(1)$ 为枢轴，求 $\lambda$ 的 $95\%$ 最短置信区间与等尾置信区间，并比较长度。

??? note "习题答案"
    **1.** 下端满足 $P_{p_L}(X\ge1)=1-(1-p_L)^{10}=0.025$，故 $p_L=1-0.975^{1/10}\approx0.00253$；上端满足 $P_{p_U}(X\le1)=(1-p_U)^{10}+10p_U(1-p_U)^9=0.025$，数值解为 $p_U\approx0.445$。由于 $X$ 只取整数，覆盖概率在 $p$ 上呈锯齿形，这个区间处处至少覆盖 $95\%$，通常略高于 $95\%$。
    
    **2.** 在枢轴量 $Y$ 上取 $[0,b]$，由 $1-\mathrm e^{-b}=0.95$ 得 $b=-\log0.05\approx2.996$；因观测 $x=1$，$\lambda$ 的最短区间为 $[0,2.996]$。等尾区间满足 $1-\mathrm e^{-a}=0.025$、$\mathrm e^{-b}=0.025$，即 $[0.0253,3.689]$，长度 $3.664$，比最短区间长约 $22\%$。下降密度下最短区间从 $0$ 出发，因而是单侧的。

## 相关页面

- 先修：[随机样本的性质](random-sample.md)（正态样本的 $t$、$\chi^2$、$F$ 抽样分布）。
- 后续：[大样本理论](asymptotic-theory.md)（观测数增大时的渐近区间与 bootstrap 的渐近依据）。
- 工具：[概率论基础](../probability/foundations.md)（正态、$t$、$\chi^2$、$F$ 分布与分位数）。
- 延伸：[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)（置信区间可以只依赖充分统计量）。
- 延伸：[数理统计](index.md)（本模块的页面索引与阅读顺序）。