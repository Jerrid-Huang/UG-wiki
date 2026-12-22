# 多维随机变量

一次试验常同时记录多个量：两枚骰子的点数、身高与体重、多个类别的计数。要用一个概率模型描述这些分量的共同取值，就需要取值于 $\mathbb R^n$ 的随机向量。本页先建立联合、边缘与条件分布，再讲独立性与变量变换，随后处理条件期望、协方差和多项分布，最后给出 Hölder 与 Jensen 两条矩不等式。

!!! tip "前置与后续"
    前置：[概率论基础](../probability/foundations.md)给出随机变量、期望与方差；[随机变量与常见分布](../probability/foundations-random-variables.md)给出条件概率与常见分布。
    后续：[随机样本的性质](random-sample.md)把联合分布与独立性用到 iid 样本上；[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)在联合模型上压缩数据。

## 1. 联合分布、边缘分布与条件分布

从一维到二维，分布不再是直线上的概率，而是平面上的概率质量或密度。给定联合分布就能读出每个分量的分布和已知一个分量时另一个分量的条件分布；反过来，联合分布不能由边缘恢复。

!!! abstract "定义 1.1（联合分布、边缘分布与条件分布）"
    设 $(X,Y)$ 为二维随机向量。离散时联合概率质量函数为 $f_{X,Y}(x,y)=P(X=x,Y=y)$；连续时联合密度 $f_{X,Y}$ 满足对 $A\subseteq\mathbb R^2$

    $$P((X,Y)\in A)=\iint_A f_{X,Y}(x,y)\,\mathrm dx\,\mathrm dy.$$

    任一分量的边缘分布为

    $$f_X(x)=\sum_y f_{X,Y}(x,y)\quad\text{或}\quad f_X(x)=\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,\mathrm dy,$$

    $f_Y$ 同理；联合分布函数为 $F(x,y)=P(X\le x,Y\le y)$。当 $f_X(x)>0$ 时，给定 $X=x$ 的条件概率质量函数或密度定义为

    $$f_{Y\mid X}(y\mid x)=\frac{f_{X,Y}(x,y)}{f_X(x)}.$$

    交换 $X,Y$ 的角色同样定义 $f_{X\mid Y}(x\mid y)$。定义要求 $f_X(x)>0$ 才定义条件分布；条件分布族随 $x$ 的变化刻画 $X$ 传递给 $Y$ 的信息。

!!! abstract "定理 1.1（条件密度的 Bayes 公式）"
    设 $f_X(x)>0$、$f_Y(y)>0$，则

    $$f_{X\mid Y}(x\mid y)=\frac{f_{Y\mid X}(y\mid x)f_X(x)}{f_Y(y)}.$$

??? note "证明"
    **要证**：条件密度换向的公式。

    **已知**：定义 1.1 给出 $f_{Y\mid X}(y\mid x)=f_{X,Y}(x,y)/f_X(x)$，且对称地 $f_{X\mid Y}(x\mid y)=f_{X,Y}(x,y)/f_Y(y)$。

    **第一步**（还原联合密度）：$f_{Y\mid X}(y\mid x)f_X(x)=f_{X,Y}(x,y)$。

    **第二步**（除以边缘）：两端除以 $f_Y(y)>0$，右端即为 $f_{X\mid Y}(x\mid y)$。

    **结论**：公式成立。$\square$

公式要求 $f_X(x)>0$、$f_Y(y)>0$；在 $f_X(x)=0$ 的点条件分布不唯一，本页只考虑 $f_X(x)>0$ 的点。连续情形 $f_{Y\mid X}(\cdot\mid x)$ 只在几乎处处意义下唯一，个别零概率集上的取值不影响积分。

## 2. 独立性与因子分解

独立性把联合分布拆成边缘之积，使多维计算降为一维计算的乘积。它也是独立和的矩母函数、卷积以及后面 iid 样本模型的基础。

!!! abstract "定义 2.1（相互独立）"
    若 $X_1,\dots,X_n$ 的联合概率质量函数或密度等于各边缘之积，即

    $$f(x_1,\dots,x_n)=\prod_{i=1}^n f_{X_i}(x_i),$$

    则称 $X_1,\dots,X_n$ **相互独立**；$n=2$ 时称 $X$ 与 $Y$ 独立。等价地，对任意集合 $A_1,\dots,A_n$ 有 $P(X_1\in A_1,\dots,X_n\in A_n)=\prod_{i=1}^nP(X_i\in A_i)$。两两独立只要求任意两个分量的联合分布为边缘之积，弱于相互独立；定义不要求各分量同分布。

!!! abstract "定理 2.1（因子分解与期望分解）"
    设 $X,Y$ 为随机变量。(i) $X$ 与 $Y$ 独立当且仅当存在函数 $a(x)$ 与 $b(y)$ 使 $f_{X,Y}(x,y)=a(x)b(y)$ 对一切 $x,y$ 成立。(ii) 若 $X$ 与 $Y$ 独立，$g,h:\mathbb R\to\mathbb R$ 且 $\mathbb E|g(X)h(Y)|<\infty$，则

    $$\mathbb E[g(X)h(Y)]=\mathbb E g(X)\,\mathbb E h(Y).$$

??? note "证明"
    **要证**：因子分解判据 (i) 与期望分解公式 (ii)。

    **已知**：定义 1.1 的边缘公式与定义 2.1；$f_X(x)=\int f_{X,Y}(x,y)\,\mathrm dy$、$f_Y(y)=\int f_{X,Y}(x,y)\,\mathrm dx$（离散时换为求和）；(ii) 中期望存在。

    **第一步**（必要性）：若 $X$ 与 $Y$ 独立，取 $a=f_X$、$b=f_Y$ 即得 $f_{X,Y}(x,y)=a(x)b(y)$。

    **第二步**（充分性）：若 $f_{X,Y}=a(x)b(y)$，记 $c=\int a$、$d=\int b$，归一化给出 $cd=1$，故 $f_X=ad$、$f_Y=bc$，相乘得 $f_Xf_Y=ab\,cd=f_{X,Y}$。

    **第三步**（期望分解）：由独立性，$\mathbb E[g(X)h(Y)]=\iint g(x)h(y)f_X(x)f_Y(y)\,\mathrm dx\,\mathrm dy$，交换积分次序后拆成 $\left(\int g(x)f_X(x)\,\mathrm dx\right)\left(\int h(y)f_Y(y)\,\mathrm dy\right)$，即 $\mathbb E g(X)\,\mathbb E h(Y)$。

    **结论**：两条结论成立。$\square$

因子分解中 $a,b$ 不必是概率密度；归一化会自动使 $cd=1$。期望分解要求乘积绝对值可积，否则不能使用。对独立和，取 $g(x)=\mathrm e^{tx}$、$h(y)=\mathrm e^{ty}$ 即得矩母函数相乘（要求各矩母函数在 $t$ 处存在），卷积公式见[母函数、特征函数与极限定理](../probability/generating-functions.md)。

## 3. 变量变换

对 $(X,Y)$ 施加函数变换 $U=g_1(X,Y)$、$V=g_2(X,Y)$ 时，要把新变量的密度用旧密度与雅可比表示。关键前提是变换在支撑上可逆，否则只能逐支处理或落到低维集合。

!!! abstract "定义 3.1（一一变换与雅可比）"
    设 $(X,Y)$ 的支撑 $A=\{(x,y):f_{X,Y}(x,y)>0\}$，记变换 $T:(x,y)\mapsto(g_1(x,y),g_2(x,y))$，它将 $A$ 一对一映到 $B$，反函数记为 $x=h_1(u,v)$、$y=h_2(u,v)$。雅可比行列式为

    $$J(u,v)=\begin{vmatrix}\partial x/\partial u & \partial x/\partial v\\ \partial y/\partial u & \partial y/\partial v\end{vmatrix}.$$

    定义只在支撑 $A$ 上要求一一对应，不要求变换在整个 $\mathbb R^2$ 上可逆。

!!! abstract "定理 3.1（二维变量变换公式）"
    在定义 3.1 的条件下，若 $J(u,v)\ne0$ 在 $B$ 上几乎处处成立，则 $(U,V)$ 在 $B$ 上具有联合密度

    $$f_{U,V}(u,v)=f_{X,Y}\big(h_1(u,v),h_2(u,v)\big)|J(u,v)|,$$

    在 $B$ 外为零。

??? note "证明"
    **要证**：$f_{U,V}$ 是 $(U,V)$ 的联合密度。

    **已知**：(i) 定义 3.1 的 $A,B$ 与 $h_1,h_2,J$；(ii) 二重积分换元公式；(iii) $J$ 只在零测集上为零。

    **第一步**（事件对应）：对 $C\subseteq B$，$(U,V)\in C$ 当且仅当 $(X,Y)\in T^{-1}(C)$，故

    $$P((U,V)\in C)=\iint_{T^{-1}(C)}f_{X,Y}(x,y)\,\mathrm dx\,\mathrm dy.$$

    **第二步**（换元）：令 $x=h_1(u,v)$、$y=h_2(u,v)$，面积元变为 $|J(u,v)|\,\mathrm du\,\mathrm dv$，区域变为 $C$，于是

    $$P((U,V)\in C)=\iint_C f_{X,Y}\big(h_1(u,v),h_2(u,v)\big)|J(u,v)|\,\mathrm du\,\mathrm dv.$$

    **结论**：$C$ 任意，被积函数即联合密度；$J=0$ 的零测集不影响分布。$\square$

若变换不是整体一对一的，把支撑分成若干支，在每支上应用定理 3.1 并把各支的右端相加；若 $J$ 在 $B$ 上处处为零，$(U,V)$ 可能集中在曲线或点上，不再有联合密度，必须回到分布函数 $P(U\le u,V\le v)$ 计算。例 3.1 用公式验证正态变量的和与差独立。

## 4. 条件期望、全期望与方差分解

知道一个变量后，剩余变量的分布由条件分布刻画；把条件期望再对条件取平均就回到无条件期望。这一节的两个公式是混合模型与方差分析的计算核心。

!!! abstract "定义 4.1（条件期望与混合分布）"
    设 $f_X(x)>0$。对使积分存在的函数 $g$，给定 $X=x$ 时 $Y$ 的条件期望与条件方差为

    $$\mathbb E[g(Y)\mid X=x]=\int_{-\infty}^{\infty}g(y)f_{Y\mid X}(y\mid x)\,\mathrm dy,$$

    $$\operatorname{Var}(Y\mid X=x)=\int_{-\infty}^{\infty}\big(y-\mathbb E(Y\mid X=x)\big)^2f_{Y\mid X}(y\mid x)\,\mathrm dy$$

    （离散时把积分换成求和；取 $g(y)=y$ 即得 $\mathbb E(Y\mid X=x)$）。若随机变量 $Y$ 有分布 $f_Y$，且给定 $Y=y$ 时 $X$ 的条件分布为 $P(\cdot\mid y)$，则 $X$ 的无条件分布 $P_X(A)=\int P(A\mid y)f_Y(y)\,\mathrm dy$ 称为**混合分布**。给定 $Y=y$ 时 $X$ 的条件期望由同一公式定义，作为 $Y$ 的函数记 $\mathbb E(X\mid Y)$。定义要求条件期望存在；对 $f_X(x)=0$ 的点不作要求。

!!! abstract "定理 4.1（全期望公式与方差分解）"
    设 $\mathbb E X^2<\infty$，则 (i) $\mathbb E X=\mathbb E[\mathbb E(X\mid Y)]$；(ii)

    $$\operatorname{Var}X=\mathbb E\big[\operatorname{Var}(X\mid Y)\big]+\operatorname{Var}\big(\mathbb E(X\mid Y)\big).$$

??? note "证明"
    **要证**：全期望公式 (i) 与方差分解 (ii)。

    **已知**：(i) $f_{X,Y}(x,y)=f_{X\mid Y}(x\mid y)f_Y(y)$（定义 1.1）；(ii) $\mathbb E X=\iint xf_{X,Y}(x,y)\,\mathrm dx\,\mathrm dy$，且期望存在，Fubini 定理允许交换积分次序；(iii) 定义 4.1 的条件方差。

    **第一步**（全期望）：$\mathbb E X=\int\left(\int xf_{X\mid Y}(x\mid y)\,\mathrm dx\right)f_Y(y)\,\mathrm dy=\int\mathbb E(X\mid Y=y)f_Y(y)\,\mathrm dy=\mathbb E[\mathbb E(X\mid Y)]$。

    **第二步**（插入条件均值）：$X-\mathbb E X=[X-\mathbb E(X\mid Y)]+[\mathbb E(X\mid Y)-\mathbb E X]$。

    **第三步**（交叉项为零）：交叉项期望中内层条件期望 $\mathbb E[X-\mathbb E(X\mid Y)\mid Y]=0$，故整项为零；第一项期望为 $\mathbb E[\operatorname{Var}(X\mid Y)]$，第二项为 $\operatorname{Var}(\mathbb E(X\mid Y))$，相加即得 (ii)。

    **结论**：两个公式成立。$\square$

条件期望 $\mathbb E(X\mid Y)$ 是 $Y$ 的函数，因此仍是随机变量；对 $f_Y(y)=0$ 的点可任意取值而不影响期望。方差分解中两项都非负，故 $\operatorname{Var}(\mathbb E(X\mid Y))\le\operatorname{Var}X$，等号成立当且仅当条件方差几乎处处为零。若二阶矩不存在，方差分解失去意义。

## 5. 协方差、相关与二维正态

独立性回答有没有关系，协方差与相关进一步回答线性关系有多强。它们只捕捉偏离均值的乘积，因此对非线性依赖可能为零。

!!! abstract "定义 5.1（协方差与相关系数）"
    设 $\mathbb E X^2,\mathbb E Y^2<\infty$，记 $\mu_X=\mathbb E X$、$\mu_Y=\mathbb E Y$、$\sigma_X^2=\operatorname{Var}X>0$、$\sigma_Y^2=\operatorname{Var}Y>0$。协方差与相关系数定义为

    $$\operatorname{Cov}(X,Y)=\mathbb E[(X-\mu_X)(Y-\mu_Y)],\qquad \rho_{XY}=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}.$$

    定义要求二阶矩有限；$\sigma_X=0$ 或 $\sigma_Y=0$ 时相关系数无定义。

!!! abstract "定理 5.1（协方差的计算公式与相关系数的界）"
    (i) $\operatorname{Cov}(X,Y)=\mathbb E(XY)-\mu_X\mu_Y$，且对常数 $a,b,c,d$，

    $$\operatorname{Cov}(aX+b,cY+d)=ac\operatorname{Cov}(X,Y),\qquad \operatorname{Var}(aX+bY)=a^2\operatorname{Var}X+b^2\operatorname{Var}Y+2ab\operatorname{Cov}(X,Y).$$

    (ii) $|\rho_{XY}|\le1$，且 $|\rho_{XY}|=1$ 当且仅当存在 $a\ne0,b$ 使 $P(Y=aX+b)=1$；$\rho_{XY}=1$ 时 $a>0$，$\rho_{XY}=-1$ 时 $a<0$。

??? note "证明"
    **要证**：(i) 协方差公式与双线性，(ii) 相关系数的范围与取等条件。

    **已知**：定义 5.1；期望的线性性；$\operatorname{Var}(X)=\mathbb E(X-\mu_X)^2$。

    **第一步**（协方差公式）：展开得 $\operatorname{Cov}(X,Y)=\mathbb E(XY)-\mu_X\mathbb E Y-\mu_Y\mathbb E X+\mu_X\mu_Y=\mathbb E(XY)-\mu_X\mu_Y$。

    **第二步**（双线性与和的方差）：$aX+b-\mathbb E(aX+b)=a(X-\mu_X)$，故 $\operatorname{Cov}(aX+b,cY+d)=ac\operatorname{Cov}(X,Y)$；由对称性与双线性展开 $\operatorname{Var}(X+Y)=\operatorname{Cov}(X+Y,X+Y)$ 即得和的方差公式。

    **第三步**（相关系数的界）：令 $h(t)=\mathbb E\big[((X-\mu_X)t+(Y-\mu_Y))^2\big]=t^2\sigma_X^2+2t\operatorname{Cov}(X,Y)+\sigma_Y^2\ge0$。判别式非正给出 $|\operatorname{Cov}(X,Y)|\le\sigma_X\sigma_Y$，除以 $\sigma_X\sigma_Y>0$ 得 $|\rho_{XY}|\le1$。

    **第四步**（取等条件）：判别式为零时 $h$ 有重根 $t$，此时 $h(t)=\mathbb E\big[((X-\mu_X)t+(Y-\mu_Y))^2\big]=0$，故 $(X-\mu_X)t+(Y-\mu_Y)=0$ 几乎必然；写成 $Y=aX+b$，且 $a=-t$ 与 $\rho_{XY}$ 同号，于是 $\rho_{XY}=1$ 时 $a>0$，$\rho_{XY}=-1$ 时 $a<0$。

    **结论**：两条结论成立。$\square$

协方差为零只表示没有线性相关，不保证独立：$X\sim\mathcal N(0,1)$、$Y=X^2$ 时 $\operatorname{Cov}(X,Y)=\mathbb E X^3-\mathbb E X\,\mathbb E X^2=0$，但 $Y$ 由 $X$ 完全决定。若 $(X,Y)$ 服从二维正态，则联合分布由 $\mu_X,\mu_Y,\sigma_X^2,\sigma_Y^2,\rho_{XY}$ 确定，两个边缘都是正态，$\rho_{XY}=0$ 当且仅当独立；对给定 $X=x$，$Y\mid X=x\sim\mathcal N\big(\mu_Y+\rho_{XY}\frac{\sigma_Y}{\sigma_X}(x-\mu_X),\sigma_Y^2(1-\rho_{XY}^2)\big)$。

## 6. 多项分布与矩不等式

从二维推广到 $n$ 维只需把求和、积分换成多重形式；新的具体分布是多项分布，新的通用工具是控制矩的 Hölder 与 Jensen 不等式。

!!! abstract "定义 6.1（多项分布）"
    设 $m,n$ 为正整数，$p_1,\dots,p_n\ge0$ 且 $\sum_{i=1}^n p_i=1$。若 $(X_1,\dots,X_n)$ 的联合概率质量函数为

    $$f(x_1,\dots,x_n)=\frac{m!}{x_1!\cdots x_n!}p_1^{x_1}\cdots p_n^{x_n},\qquad x_i\ge0,\ \sum_{i=1}^n x_i=m,$$

    则称它服从 $m$ 次试验、元概率为 $p_1,\dots,p_n$ 的多项分布。定义不要求 $p_i>0$，但支撑为所有满足 $x_i\ge0$、$\sum_i x_i=m$ 的整点。

!!! abstract "定理 6.1（Jensen 不等式）"
    设 $g:\mathbb R\to\mathbb R$ 为凸函数，$X$ 满足 $\mathbb E|X|<\infty$、$\mathbb E g(X)<\infty$。则

    $$\mathbb E g(X)\ge g(\mathbb E X).$$

??? note "证明"
    **要证**：$\mathbb E g(X)\ge g(\mathbb E X)$。

    **已知**：(i) $\mu=\mathbb E X$；(ii) $g$ 凸，故存在次梯度 $c$ 使 $g(x)\ge g(\mu)+c(x-\mu)$ 对一切 $x$ 成立；(iii) 期望存在且线性。

    **第一步**（支撑线在下）：由 (ii)，$g(X)\ge g(\mu)+c(X-\mu)$ 几乎必然成立。

    **第二步**（取期望）：$\mathbb E g(X)\ge g(\mu)+c\mathbb E(X-\mu)=g(\mu)$。

    **结论**：Jensen 不等式成立。$\square$

取 $g(x)=x^2$ 得 $\operatorname{Var}X\ge0$，取 $g(x)=-\log x$（$x>0$）得 $\mathbb E\log X\le\log\mathbb E X$；等号成立当且仅当 $X$ 几乎必然落在某条支撑线上。多项分布中 $X_i\sim\mathrm{Binomial}(m,p_i)$，且 $\operatorname{Cov}(X_i,X_j)=-mp_ip_j$（$i\ne j$），由定义 6.1 直接求和可得。Hölder 不等式是另一条常用矩不等式：对 $p,q>1$、$1/p+1/q=1$，

$$\mathbb E|XY|\le\big(\mathbb E|X|^p\big)^{1/p}\big(\mathbb E|Y|^q\big)^{1/q};$$

取 $p=q=2$ 得 Cauchy–Schwarz 不等式 $\mathbb E|XY|\le\sqrt{\mathbb E X^2\,\mathbb E Y^2}$，对中心化变量使用即得 $|\operatorname{Cov}(X,Y)|\le\sigma_X\sigma_Y$。Jensen 与 Hölder 都要求相应矩存在；若 $\mathbb E g(X)=\infty$，不等式要么平凡要么无意义。

## 例题

!!! example "例 3.1（独立正态的和与差）"
    设 $X,Y$ 独立同分布 $\mathcal N(0,1)$。证明 $U=X+Y$ 与 $V=X-Y$ 独立且都服从 $\mathcal N(0,2)$。

??? note "解答"
    **联合密度**：$f_{X,Y}(x,y)=\frac1{2\pi}\mathrm e^{-(x^2+y^2)/2}$。

    **逆变换与雅可比**：$x=(u+v)/2$、$y=(u-v)/2$，雅可比行列式的绝对值为 $1/2$，且 $x^2+y^2=(u^2+v^2)/2$。

    **代入定理 3.1**：

    $$f_{U,V}(u,v)=\frac1{2\pi}\mathrm e^{-(u^2+v^2)/4}\cdot\frac12=\left(\frac1{\sqrt{4\pi}}\mathrm e^{-u^2/4}\right)\left(\frac1{\sqrt{4\pi}}\mathrm e^{-v^2/4}\right).$$

    这是两个 $\mathcal N(0,2)$ 密度之积，由定理 2.1 (i) 知 $U$ 与 $V$ 独立。$\square$

!!! example "例 4.1（泊松-二项多层模型）"
    设 $X\mid Y\sim\mathrm{Binomial}(Y,p)$，$Y\sim\mathrm{Poisson}(\lambda)$。求 $X$ 的分布与方差。

??? note "解答"
    **分布**：对 $y$ 求和，并令 $t=y-x$，

    $$\begin{aligned}P(X=x)&=\sum_{y=x}^{\infty}\binom{y}{x}p^x(1-p)^{y-x}\frac{\mathrm e^{-\lambda}\lambda^y}{y!}\\&=\frac{(\lambda p)^x\mathrm e^{-\lambda}}{x!}\sum_{t=0}^{\infty}\frac{[\lambda(1-p)]^t}{t!}=\frac{(\lambda p)^x\mathrm e^{-\lambda p}}{x!},\end{aligned}$$

    故 $X\sim\mathrm{Poisson}(\lambda p)$。

    **矩**：由定理 4.1 (i)，$\mathbb E X=\mathbb E(pY)=p\lambda$；由定理 4.1 (ii)，

    $$\operatorname{Var}X=\mathbb E[pY(1-p)]+\operatorname{Var}(pY)=p(1-p)\lambda+p^2\lambda=\lambda p.$$

    $\square$

## 习题

1. 设 $X,Y$ 独立同分布 $U(0,1)$，求 $Z=X+Y$ 的密度，并计算 $\operatorname{Cov}(X,Z)$。
2. 设 $X\mid\Lambda\sim\mathrm{Poisson}(\Lambda)$，$\Lambda\sim\mathrm{Gamma}(\alpha,\beta)$（均值 $\alpha\beta$、方差 $\alpha\beta^2$），求 $\mathbb E X$ 与 $\operatorname{Var}X$。

??? note "习题答案"
    **1.** 由卷积，$f_Z(z)=\int_0^1f_X(x)f_Y(z-x)\,\mathrm dx$，得 $f_Z(z)=z$（$0<z<1$）、$f_Z(z)=2-z$（$1\le z<2$），其余为零。$\operatorname{Cov}(X,X+Y)=\operatorname{Var}X+\operatorname{Cov}(X,Y)=1/12+0=1/12$。

    **2.** 由定理 4.1 (i)，$\mathbb E X=\mathbb E(\mathbb E[X\mid\Lambda])=\mathbb E\Lambda=\alpha\beta$。由定理 4.1 (ii)，$\operatorname{Var}X=\mathbb E\Lambda+\operatorname{Var}\Lambda=\alpha\beta+\alpha\beta^2=\alpha\beta(1+\beta)$。

## 相关页面

- 先修：[概率论回顾](probability-review.md)、[变换与期望](transformations-expectations.md)给出分布函数、变换与期望的完整讲述。
- 后续：[随机样本的性质](random-sample.md)建立 iid 样本模型；[点估计](estimation-mle.md)与[区间估计](interval-estimation.md)使用本页的联合与条件分布。
- 工具：[母函数、特征函数与极限定理](../probability/generating-functions.md)给出独立和的矩母函数与卷积；[大样本理论](asymptotic-theory.md)使用条件期望与独立性。
- 延伸：[数理统计](index.md)是本子模块的页面地图。
