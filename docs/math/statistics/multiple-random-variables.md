# 多维随机变量

一次试验往往同时记录好几个数：身高与体重、两枚骰子的点数、多个类别的计数。要描述它们如何一起取值，需要把单个随机变量推广为取值于 $\mathbb R^n$ 的随机向量。这一页围绕联合分布建立边缘、条件与独立三套语言，再处理变量变换、条件期望、协方差与多维分布，最后落到 Hölder 与 Jensen 两条不等式。

!!! tip "前置与后续"
    前置：随机变量、分布与期望见[概率论基础](../probability/foundations.md)，条件概率与独立事件见[随机变量与分布](../probability/foundations-random-variables.md)，矩母函数见[矩母函数与生成函数](../probability/generating-functions.md)。
    后续：条件期望与独立性是[大样本理论](asymptotic-theory.md)和[区间估计](interval-estimation.md)的基础；其余页面见[统计推断索引](index.md)。

## 1. 联合分布、边缘分布与条件分布

从一维到二维，最直接的变化是分布不再是一条线上的概率，而是平面上的概率质量或密度。给定联合分布，就能读出每个分量的分布，也能读出已知一个分量时另一个分量的分布。

!!! abstract "定义 1.1（联合分布与边缘分布）"
    设 $(X,Y)$ 为二维随机向量。离散时联合概率质量函数为 $f_{X,Y}(x,y)=P(X=x,Y=y)$；连续时联合概率密度 $f_{X,Y}$ 满足对任意 $A\subseteq\mathbb R^2$
    
    $$P((X,Y)\in A)=\iint_A f_{X,Y}(x,y)\,dx\,dy.$$
    
    任一分量的边缘分布由对另一分量求和或积分给出：
    
    $$f_X(x)=\sum_y f_{X,Y}(x,y)\quad\text{或}\quad f_X(x)=\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,dy,$$
    
    $f_Y(y)$ 同理。联合分布函数 $F(x,y)=P(X\le x,Y\le y)$ 在连续时满足 $\partial^2F/\partial x\partial y=f_{X,Y}$。边缘分布由联合分布唯一确定；反过来不成立——不同的联合分布可以具有相同的边缘。

!!! abstract "定义 1.2（条件分布）"
    设 $f_X(x)>0$。给定 $X=x$ 时 $Y$ 的条件概率质量或密度函数定义为
    
    $$f_{Y\mid X}(y\mid x)=\frac{f_{X,Y}(x,y)}{f_X(x)}.$$
    
    固定每个 $x$，它关于 $y$ 非负且求和（积分）为 $1$，因此仍是一条概率分布。由此可计算条件概率与条件期望
    
    $$\mathbb E[g(Y)\mid X=x]=\int g(y)f_{Y\mid X}(y\mid x)\,dy,$$
    
    离散情形把积分换成求和。条件分布族随 $x$ 改变的方式，正是 $X$ 提供关于 $Y$ 信息的方式：若 $f_{Y\mid X}(y\mid x)$ 不依赖 $x$，$X$ 的取值就对 $Y$ 毫无影响，这就是下一节的独立性。

## 2. 独立性与因子分解

独立性把联合分布拆成边缘之积，从而把多维计算降为一维计算的乘积。它也是处理独立随机变量和、积与矩母函数的出发点。

!!! abstract "定义 2.1（独立）"
    称 $X$ 与 $Y$ 独立，若对一切 $x,y$ 有 $f_{X,Y}(x,y)=f_X(x)f_Y(y)$。等价地，给定 $X=x$ 不改变 $Y$ 的条件分布；对任意集合 $A,B$ 也有 $P(X\in A,Y\in B)=P(X\in A)P(Y\in B)$。

!!! abstract "引理 2.1（因子分解判据）"
    $X$ 与 $Y$ 独立，当且仅当存在 $g(x)$ 与 $h(y)$ 使 $f_{X,Y}(x,y)=g(x)h(y)$ 对所有 $x,y$ 成立。

??? note "证明"
    **要证**：联合分布能拆成一个只含 $x$ 的因子与一个只含 $y$ 的因子之积，与 $X,Y$ 独立等价。
    
    **已知**：(1) $f_{X,Y}$ 非负且总和（积分）为 $1$；(2) 边缘为 $f_X(x)=\int f_{X,Y}(x,y)\,dy$，$f_Y(y)=\int f_{X,Y}(x,y)\,dx$，离散时改为求和。
    
    **第一步**（必要性）：若独立，取 $g=f_X,h=f_Y$，定义直接给出 $f_{X,Y}=gh$。
    
    **第二步**（常数分离）：若 $f_{X,Y}=g(x)h(y)$，记 $c=\int g$、$d=\int h$。归一化给出 $cd=\iint g(x)h(y)=1$，于是 $f_X(x)=g(x)d$、$f_Y(y)=h(y)c$。
    
    **第三步**（还原乘积）：$f_X(x)f_Y(y)=g(x)d\,h(y)c=g(x)h(y)cd=g(x)h(y)=f_{X,Y}(x,y)$。
    
    **结论**：归一化自动把两个因子变成边缘分布，故乘积形式与独立等价。$\square$

!!! abstract "定理 2.2（独立随机变量的期望可分离）"
    若 $X$ 与 $Y$ 独立，且 $g(X),h(Y)$ 的期望存在，则
    
    $$\mathbb E[g(X)h(Y)]=\mathbb E[g(X)]\,\mathbb E[h(Y)].$$

??? note "证明"
    **要证**：独立时乘积函数的期望等于期望之积。
    
    **已知**：(1) $X,Y$ 独立，故 $f_{X,Y}=f_Xf_Y$；(2) 连续情形按密度积分，离散情形按质量求和；(3) 积分（求和）的线性性与 Fubini 定理。
    
    **第一步**（写成二重积分）：$\mathbb E[g(X)h(Y)]=\iint g(x)h(y)f_X(x)f_Y(y)\,dx\,dy$。
    
    **第二步**（分离变量）：被积函数是 $x$ 的函数与 $y$ 的函数之积，积分拆为 $\left(\int g(x)f_X(x)\,dx\right)\left(\int h(y)f_Y(y)\,dy\right)$。
    
    **第三步**（读回期望）：两个因子分别是 $\mathbb E[g(X)]$ 与 $\mathbb E[h(Y)]$。
    
    **结论**：乘积形式给出期望的乘积公式。$\square$

!!! abstract "定理 2.3（独立和的矩母函数）"
    若 $X,Y$ 独立且矩母函数在 $0$ 附近存在，则 $M_{X+Y}(t)=M_X(t)M_Y(t)$。特别地，独立正态随机变量之和仍为正态，均值与方差分别相加。

## 3. 变量变换

对 $(X,Y)$ 做函数变换 $U=g_1(X,Y),V=g_2(X,Y)$，需要把新变量的密度用旧密度与雅可比行列式表示。若变换在支集上一对一，公式只有一个反函数分支；多对一时对所有分支求和。

!!! abstract "定理 3.1（二维变量变换公式）"
    设 $(X,Y)$ 的支集 $A=\{f_{X,Y}>0\}$，变换 $(x,y)\mapsto(g_1(x,y),g_2(x,y))$ 将 $A$ 一对一地映到 $B$，反函数为 $x=h_1(u,v)$、$y=h_2(u,v)$，雅可比行列式
    
    $$J(u,v)=\begin{vmatrix}\partial x/\partial u & \partial x/\partial v\\ \partial y/\partial u & \partial y/\partial v\end{vmatrix}.$$
    
    若 $J$ 在 $B$ 上不恒为零，则 $(U,V)$ 在 $B$ 上具有联合密度
    
    $$f_{U,V}(u,v)=f_{X,Y}\big(h_1(u,v),h_2(u,v)\big)\,|J(u,v)|,$$
    
    在 $B$ 外为零。若 $A$ 被分成 $k$ 个族 $A_1,\dots,A_k$，变换在各 $A_i$ 上都是一对一，则右端对 $i=1,\dots,k$ 求和。

!!! abstract "命题 3.2（独立泊松变量之和）"
    设 $X\sim\mathrm{Poisson}(\theta)$、$Y\sim\mathrm{Poisson}(\lambda)$ 独立，则 $X+Y\sim\mathrm{Poisson}(\theta+\lambda)$。

??? note "推导"
    **要证**：$f_{X+Y}(u)=e^{-(\theta+\lambda)}(\theta+\lambda)^u/u!$，$u=0,1,2,\dots$。
    
    **已知**：(1) $f_{X,Y}(x,y)=\frac{\theta^x e^{-\theta}}{x!}\frac{\lambda^y e^{-\lambda}}{y!}$；(2) $X,Y$ 取非负整数；(3) 对使 $x+y=u$ 的 $(x,y)$ 求和。
    
    **第一步**（固定和）：$f_{X+Y}(u)=\sum_{v=0}^u f_{X,Y}(u-v,v)=e^{-(\theta+\lambda)}\sum_{v=0}^u\frac{\theta^{u-v}}{(u-v)!}\frac{\lambda^v}{v!}$。
    
    **第二步**（补成二项式）：乘除 $u!$ 得 $\frac{e^{-(\theta+\lambda)}}{u!}\sum_{v=0}^u\binom{u}{v}\lambda^v\theta^{u-v}=\frac{e^{-(\theta+\lambda)}}{u!}(\theta+\lambda)^u$。
    
    **结论**：这正是参数 $\theta+\lambda$ 的泊松质量函数。$\square$

同一公式还给出：独立标准正态变量之和与差相互独立，二者各自服从 $\mathcal N(0,2)$；两个独立标准正态变量之比 $X/Y$ 服从柯西分布。

## 4. 条件期望、方差分解与混合分布

已知一个变量后，剩余变量的分布由条件分布刻画。把条件期望再对条件求平均，就把二维问题降回一维，这是混合模型的计算核心。

!!! abstract "定义 4.1（混合分布）"
    若随机变量 $X$ 的分布依赖于另一个随机变量 $Y$：给定 $Y=y$ 时 $X$ 服从分布 $P(\cdot\mid y)$，而 $Y$ 本身服从某分布，则称 $X$ 服从混合分布。等价地，$X$ 的无条件分布是条件分布的加权平均。

!!! abstract "定理 4.1（全期望公式）"
    设 $X,Y$ 的期望存在，则
    
    $$\mathbb E X=\mathbb E\big[\mathbb E(X\mid Y)\big].$$

??? note "证明"
    **要证**：无条件期望等于条件期望的期望。
    
    **已知**：(1) $\mathbb E X=\iint x f_{X,Y}(x,y)\,dx\,dy$；(2) $f_{X,Y}(x,y)=f_{X\mid Y}(x\mid y)f_Y(y)$；(3) 期望存在，可交换积分次序。
    
    **第一步**（按 $Y$ 分组）：$\mathbb E X=\int\left(\int x f_{X\mid Y}(x\mid y)\,dx\right)f_Y(y)\,dy$。
    
    **第二步**（识别内层）：括号内正是 $\mathbb E(X\mid Y=y)$，它只依赖 $y$。
    
    **第三步**（对 $Y$ 取平均）：右端成为 $\int\mathbb E(X\mid Y=y)f_Y(y)\,dy=\mathbb E[\mathbb E(X\mid Y)]$。
    
    **结论**：逐层取期望等于一次取全期望。$\square$

!!! abstract "定理 4.2（方差分解）"
    设 $X,Y$ 的方差存在，则
    
    $$\operatorname{Var}X=\mathbb E\big[\operatorname{Var}(X\mid Y)\big]+\operatorname{Var}\big(\mathbb E(X\mid Y)\big).$$

??? note "证明"
    **要证**：$X$ 的总方差等于条件方差的平均加条件期望的方差。
    
    **已知**：(1) $\operatorname{Var}X=\mathbb E(X-\mathbb E X)^2$；(2) 定理 4.1；(3) $\operatorname{Var}(X\mid Y)=\mathbb E[(X-\mathbb E(X\mid Y))^2\mid Y]$。
    
    **第一步**（插入条件均值）：$X-\mathbb E X=[X-\mathbb E(X\mid Y)]+[\mathbb E(X\mid Y)-\mathbb E X]$。
    
    **第二步**（交叉项为零）：交叉项的期望中内层条件期望为 $\mathbb E[X-\mathbb E(X\mid Y)\mid Y]=0$，故整项为零。
    
    **第三步**（分别识别）：第一项为 $\mathbb E[X-\mathbb E(X\mid Y)]^2=\mathbb E[\operatorname{Var}(X\mid Y)]$，第二项为 $\operatorname{Var}(\mathbb E(X\mid Y))$。
    
    **结论**：两项相加即得分解式。$\square$

## 5. 协方差、相关与二维正态

独立性回答有没有关系，协方差与相关进一步回答线性关系有多强。它们衡量偏离均值的乘积，因此只捕捉线性依赖，对非线性关系可能给出零。

!!! abstract "定义 5.1（协方差与相关系数）"
    设 $\mathbb E X=\mu_X$、$\mathbb E Y=\mu_Y$，方差为正且有限。协方差定义为 $\operatorname{Cov}(X,Y)=\mathbb E[(X-\mu_X)(Y-\mu_Y)]$，相关系数定义为 $\rho_{XY}=\operatorname{Cov}(X,Y)/(\sigma_X\sigma_Y)$，其中 $\sigma_X^2=\operatorname{Var}X$。

!!! abstract "定理 5.1（协方差的计算公式）"
    对任意随机变量，$\operatorname{Cov}(X,Y)=\mathbb E(XY)-\mu_X\mu_Y$；展开定义即得。若 $X,Y$ 独立，则 $\operatorname{Cov}(X,Y)=0$，但反过来不成立。

!!! abstract "定理 5.2（和的方差）"
    对任意常数 $a,b$，
    
    $$\operatorname{Var}(aX+bY)=a^2\operatorname{Var}X+b^2\operatorname{Var}Y+2ab\operatorname{Cov}(X,Y).$$
    
    若 $X,Y$ 独立，则交叉项消失。

!!! abstract "定理 5.3（相关系数的界）"
    $|\rho_{XY}|\le1$，且等号成立当且仅当存在 $a\ne0,b$ 使 $P(Y=aX+b)=1$；$\rho=1$ 时 $a>0$，$\rho=-1$ 时 $a<0$。

??? note "证明"
    **要证**：相关系数落在 $[-1,1]$，且端点对应线性关系。
    
    **已知**：$h(t)=\mathbb E[(X-\mu_X)t+(Y-\mu_Y)]^2=t^2\sigma_X^2+2t\operatorname{Cov}(X,Y)+\sigma_Y^2\ge0$。
    
    **第一步**（判别式非正）：$h$ 是 $t$ 的二次函数且处处非负，故判别式 $(2\operatorname{Cov})^2-4\sigma_X^2\sigma_Y^2\le0$，即 $|\operatorname{Cov}|\le\sigma_X\sigma_Y$。
    
    **第二步**（相除）：两端除以 $\sigma_X\sigma_Y>0$，得 $-1\le\rho_{XY}\le1$。
    
    **第三步**（取等条件）：判别式为零时 $h$ 有重根 $t$，此时 $\mathbb E[((X-\mu_X)t+(Y-\mu_Y))^2]=0$，故 $(X-\mu_X)t+(Y-\mu_Y)=0$ 几乎必然。写成 $Y=aX+b$，根 $t=-\operatorname{Cov}/\sigma_X^2$ 说明 $a=-t$ 与 $\rho$ 同号。
    
    **结论**：相关绝对值不超过 $1$，取等等价于线性关系。$\square$

二维正态分布由 $\mu_X,\mu_Y,\sigma_X^2,\sigma_Y^2,\rho$ 五个参数确定，密度为

$$f(x,y)=\frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}}\exp\left[-\frac{1}{2(1-\rho^2)}\left(\frac{(x-\mu_X)^2}{\sigma_X^2}-\frac{2\rho(x-\mu_X)(y-\mu_Y)}{\sigma_X\sigma_Y}+\frac{(y-\mu_Y)^2}{\sigma_Y^2}\right)\right].$$

它的两个边缘都是正态，相关系数为 $\rho$，给定 $X=x$ 时 $Y$ 的条件分布为 $\mathcal N\big(\mu_Y+\rho\frac{\sigma_Y}{\sigma_X}(x-\mu_X),\sigma_Y^2(1-\rho^2)\big)$。条件方差随 $|\rho|$ 增大而趋向零，这再次说明相关度量的是靠近直线的程度。

## 6. 多维分布与不等式

从二维推广到 $n$ 维，只需把二重求和、积分换成 $n$ 重；真正新的对象是多项分布，以及控制矩之间关系的不等式。

!!! abstract "定义 6.1（多项分布）"
    设 $m,n$ 为正整数，$p_1,\dots,p_n\ge0$ 且 $\sum_i p_i=1$。若 $(X_1,\dots,X_n)$ 的联合质量函数为
    
    $$f(x_1,\dots,x_n)=\frac{m!}{x_1!\cdots x_n!}p_1^{x_1}\cdots p_n^{x_n},\qquad \sum_{i=1}^n x_i=m,$$
    
    则称其服从 $m$ 次试验、元概率为 $p_1,\dots,p_n$ 的多项分布。边缘上 $X_i\sim\mathrm{Binomial}(m,p_i)$，且 $\operatorname{Cov}(X_i,X_j)=-mp_ip_j$（$i\ne j$）；条件于 $X_n=x_n$ 时，其余分量服从试验数 $m-x_n$、元概率 $p_i/(1-p_n)$ 的多项分布。

!!! abstract "定义 6.2（相互独立）"
    $X_1,\dots,X_n$ 相互独立，若联合密度（或质量）等于各自边缘之积。相互独立强于两两独立；若各分量相互独立，则每个分量的函数 $g_i(X_i)$ 仍相互独立，和的矩母函数为各矩母函数之积。

!!! abstract "定理 6.1（Hölder 与 Cauchy–Schwarz 不等式）"
    设 $p,q>1$ 且 $1/p+1/q=1$，则
    
    $$\mathbb E|XY|\le\big(\mathbb E|X|^p\big)^{1/p}\big(\mathbb E|Y|^q\big)^{1/q}.$$
    
    取 $p=q=2$ 得 Cauchy–Schwarz 不等式 $\mathbb E|XY|\le\sqrt{\mathbb E X^2\,\mathbb E Y^2}$；代入中心化变量即得 $|\operatorname{Cov}(X,Y)|\le\sigma_X\sigma_Y$。

!!! abstract "定理 6.2（Jensen 不等式）"
    若 $g$ 为凸函数且期望存在，则
    
    $$\mathbb E g(X)\ge g(\mathbb E X).$$
    
    取 $g(x)=x^2$ 得 $\mathbb E X^2\ge(\mathbb E X)^2$；取 $g(x)=-\log x$（$x>0$）得 $\mathbb E\log X\le\log\mathbb E X$。

??? note "证明"
    **要证**：凸函数的期望不小于期望处的函数值。
    
    **已知**：(1) $\mu=\mathbb E X$；(2) $g$ 凸，故在 $\mu$ 处切线 $l(x)=g(\mu)+g'(\mu)(x-\mu)$ 满足 $l(x)\le g(x)$；(3) 期望线性。
    
    **第一步**（切线在下）：对一切 $x$，$g(x)\ge l(x)$。
    
    **第二步**（取期望）：$\mathbb E g(X)\ge\mathbb E l(X)=g(\mu)+g'(\mu)\mathbb E(X-\mu)=g(\mu)$。
    
    **结论**：$\mathbb E g(X)\ge g(\mathbb E X)$。$\square$

## 例题

!!! example "例 1.1（独立正态的和与差）"
    设 $X,Y$ 独立同分布 $\mathcal N(0,1)$。证明 $U=X+Y$ 与 $V=X-Y$ 独立且都服从 $\mathcal N(0,2)$。

??? note "解答"
    联合密度 $f_{X,Y}(x,y)=\frac1{2\pi}e^{-(x^2+y^2)/2}$。逆变换 $x=(u+v)/2$、$y=(u-v)/2$ 的雅可比绝对值为 $1/2$，且 $x^2+y^2=(u^2+v^2)/2$，故
    
    $$f_{U,V}(u,v)=\frac1{2\pi}e^{-(u^2+v^2)/4}\cdot\frac12=\left(\frac1{\sqrt{4\pi}}e^{-u^2/4}\right)\left(\frac1{\sqrt{4\pi}}e^{-v^2/4}\right).$$
    
    这是两个 $\mathcal N(0,2)$ 密度之积，由引理 2.1 知 $U,V$ 独立。

!!! example "例 2.1（泊松-二项多层模型）"
    设 $X\mid Y\sim\mathrm{Binomial}(Y,p)$，$Y\sim\mathrm{Poisson}(\lambda)$。求 $X$ 的分布与方差。

??? note "解答"
    对 $y$ 求和，用 $\binom yx/y!=1/[x!(y-x)!]$ 并令 $t=y-x$，得
    
    $$P(X=x)=\sum_{y=x}^\infty\binom yx p^x(1-p)^{y-x}\frac{e^{-\lambda}\lambda^y}{y!}=\frac{(\lambda p)^x e^{-\lambda}}{x!}\sum_{t=0}^\infty\frac{[\lambda(1-p)]^t}{t!}=\frac{(\lambda p)^x e^{-\lambda p}}{x!},$$
    
    故 $X\sim\mathrm{Poisson}(\lambda p)$。由全期望与方差分解，$\mathbb E X=\mathbb E(pY)=p\lambda$，且
    
    $$\operatorname{Var}X=\mathbb E[pY(1-p)]+\operatorname{Var}(pY)=p(1-p)\lambda+p^2\lambda=\lambda p.$$

## 习题

1. 设 $X,Y$ 独立同分布 $U(0,1)$，求 $Z=X+Y$ 的密度，并计算 $\operatorname{Cov}(X,Z)$。
2. 设 $X,Y$ 独立，$\operatorname{Var}X=\operatorname{Var}Y=1$，求 $\rho_{X,X+Y}$。
3. 设 $X\mid\Lambda\sim\mathrm{Poisson}(\Lambda)$，$\Lambda\sim\mathrm{Gamma}(\alpha,\beta)$（均值 $\alpha\beta$、方差 $\alpha\beta^2$），求 $\mathbb E X$ 与 $\operatorname{Var}X$。

??? note "习题答案"
    **1.** 卷积得 $f_Z(z)=z$（$0<z<1$）、$f_Z(z)=2-z$（$1\le z<2$），其余为零。$\operatorname{Cov}(X,X+Y)=\operatorname{Var}X+\operatorname{Cov}(X,Y)=1/12$，因为独立使协方差为零。

    **2.** $\operatorname{Cov}(X,X+Y)=\operatorname{Var}X=1$，$\operatorname{Var}(X+Y)=2$，故 $\rho=1/(1\cdot\sqrt2)=1/\sqrt2$。

    **3.** $\mathbb E X=\mathbb E(\mathbb E[X\mid\Lambda])=\mathbb E\Lambda=\alpha\beta$。$\operatorname{Var}X=\mathbb E\Lambda+\operatorname{Var}\Lambda=\alpha\beta+\alpha\beta^2=\alpha\beta(1+\beta)$。

## 相关页面

- [概率论基础](../probability/foundations.md)：随机变量、期望、方差与常见分布。
- [随机变量与分布](../probability/foundations-random-variables.md)：条件概率、独立性与条件分布。
- [矩母函数与生成函数](../probability/generating-functions.md)：独立和的矩母函数与卷积。
- [大样本理论](asymptotic-theory.md)：依分布收敛、Slutsky 定理与 delta 方法。
- [区间估计](interval-estimation.md)：枢轴量与抽样分布的构造。
- [统计推断索引](index.md)：本子模块的全部页面。
