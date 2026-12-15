# 变换与期望

由 $X$ 的分布求 $g(X)$ 的分布、求 $g(X)$ 的均值，是建模中反复遇到的两件事。本页按五节展开：单调与分段单调变换的分布公式、期望的运算性质与均方最佳常数、矩与方差、矩母函数及其唯一性、交换积分与求导的条件。这些工具是后续估计下界与大样本理论的共同底座。

!!! tip "前置与后续"
    前置：分布函数与常见分布见[随机变量与常见分布](../probability/foundations-random-variables.md)，期望、方差与极限定理见[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)。
    后续：用矩母函数处理独立和与收敛见[母函数、特征函数与极限定理](../probability/generating-functions.md)，用得分函数求估计下界见[充分性与 Cramér–Rao 下界](sufficiency-crlb.md)。

## 1. 随机变量函数的分布

若 $Y=g(X)$，则 $Y$ 的分布由原像完全决定：对任意集合 $A$，$P(Y\in A)=P(X\in g^{-1}(A))$。因此只需把事件 $g(X)\le y$ 翻译成关于 $X$ 的事件，再查 $X$ 的分布函数。

$$P(Y\in A)=P\big(X\in g^{-1}(A)\big),\qquad g^{-1}(A)=\{x:g(x)\in A\}.$$

离散情形直接按 $y$ 的各个原像归类求和，连续情形则要看 $g$ 在支集上是否单调。

!!! abstract "定义 1.1（支集与原像）"
    设 $X$ 的密度（概率函数）为 $f_X$。称 $\mathcal X=\{x:f_X(x)>0\}$ 为 $X$ 的**支集**；对 $A\subseteq\mathbb R$，称 $g^{-1}(A)=\{x\in\mathcal X:g(x)\in A\}$ 为 $A$ 在 $g$ 下的**原像**。$Y=g(X)$ 的支集是 $\mathcal Y=g(\mathcal X)$。

离散情形的密度为 $f_Y(y)=\sum_{x\in g^{-1}(y)}f_X(x)$（$y\in\mathcal Y$，否则为 $0$）。单调的连续情形有更直接的公式。

!!! abstract "定理 1.1（单调变换的分布函数）"
    设 $X$ 的分布函数为 $F_X$，$Y=g(X)$。若 $g$ 在 $\mathcal X$ 上单调增，则对 $y\in\mathcal Y$ 有
    
    $$F_Y(y)=F_X\big(g^{-1}(y)\big).$$
    
    若 $g$ 在 $\mathcal X$ 上单调减且 $X$ 连续，则 $F_Y(y)=1-F_X\big(g^{-1}(y)\big)$。

??? note "证明"
    **要证**：增情形 $F_Y(y)=F_X(g^{-1}(y))$；减且 $X$ 连续时 $F_Y(y)=1-F_X(g^{-1}(y))$。
    
    **已知**：(i) $g$ 在支集 $\mathcal X$ 上单调，$g^{-1}$ 为单值反函数；(ii) $X$ 连续时没有点质量。
    
    **第一步**：增情形中 $g(x)\le y\iff x\le g^{-1}(y)$，故 $F_Y(y)=P(X\le g^{-1}(y))=F_X(g^{-1}(y))$。
    
    **第二步**：减情形中 $g(x)\le y\iff x\ge g^{-1}(y)$，故
    
    $$F_Y(y)=P\big(X\ge g^{-1}(y)\big)=1-P\big(X<g^{-1}(y)\big).$$
    
    **第三步**：由 (ii)，$P(X<g^{-1}(y))=F_X(g^{-1}(y))$，代回即得结论。
    
    **结论**：两种情形的公式成立。$\square$

!!! abstract "定理 1.2（单调变换的密度）"
    若定理 1.1 中的 $g$ 在 $\mathcal X$ 上单调，$f_X$ 在 $\mathcal X$ 上连续，且 $g^{-1}$ 在 $\mathcal Y$ 上有连续导数，则对 $y\in\mathcal Y$ 有
    
    $$f_Y(y)=f_X\big(g^{-1}(y)\big)\left|\frac{\mathrm d}{\mathrm dy}g^{-1}(y)\right|,$$
    
    而在 $y\notin\mathcal Y$ 处 $f_Y(y)=0$。

??? note "证明"
    **要证**：$f_Y(y)=f_X(g^{-1}(y))\,|(g^{-1})'(y)|$ 对 $y\in\mathcal Y$ 成立。
    
    **已知**：(i) 定理 1.1 的 $F_Y$；(ii) $f_X$ 连续、$g^{-1}$ 连续可导；(iii) 增时 $F_Y=F_X\circ g^{-1}$，减时 $F_Y=1-F_X\circ g^{-1}$。
    
    **第一步**：增时对 $F_X(g^{-1}(y))$ 用链式法则，得 $f_Y(y)=f_X(g^{-1}(y))(g^{-1})'(y)$，且 $(g^{-1})'>0$。
    
    **第二步**：减时对 $1-F_X(g^{-1}(y))$ 求导，得 $f_Y(y)=-f_X(g^{-1}(y))(g^{-1})'(y)$，且 $(g^{-1})'<0$。
    
    **第三步**：两种情形统一为乘 $|(g^{-1})'(y)|$；$y\notin\mathcal Y$ 时 $F_Y$ 在该处无密度贡献。
    
    **结论**：合并即得公式。$\square$

若 $g$ 只在若干区间上单调，就先把支集切成这些区间，再在每个区间上用定理 1.2，并把各支的贡献相加。

!!! abstract "定理 1.3（分段单调变换的密度）"
    设 $\mathcal X=A_0\cup A_1\cup\cdots\cup A_k$，$P(X\in A_0)=0$；在每个 $A_i$ 上 $g$ 单调、反函数 $g_i^{-1}$ 在 $\mathcal Y$ 上有连续导数，且各 $g(A_i)$ 都等于 $\mathcal Y$。若 $f_X$ 在这些 $A_i$ 上连续，则
    
    $$f_Y(y)=\sum_{i=1}^{k}f_X\big(g_i^{-1}(y)\big)\left|\frac{\mathrm d}{\mathrm dy}g_i^{-1}(y)\right|,\qquad y\in\mathcal Y.$$

取 $g(x)=x^2$ 时，$A_1=(-\infty,0)$、$A_2=(0,\infty)$，两支分别给出 $\pm\sqrt y$ 的贡献，这就是平方变换的密度公式。

最后一种常用变换不来自具体函数，而来自分布函数本身：把 $X$ 代入自己的 $F_X$，得到的就是均匀分布。

!!! abstract "定理 1.4（概率积分变换）"
    设 $X$ 有连续分布函数 $F_X$，令 $Y=F_X(X)$。则 $Y\sim\mathrm{Unif}(0,1)$，即 $F_Y(y)=y$（$0<y<1$）。

??? note "证明"
    **要证**：对 $0<y<1$，$P(F_X(X)\le y)=y$。
    
    **已知**：(i) $F_X$ 连续；(ii) 广义逆 $F_X^{-1}(y)=\inf\{x:F_X(x)\ge y\}$；(iii) 水平集 $\{x:F_X(x)=y\}$ 是区间且概率为 $0$。
    
    **第一步**：事件 $\{F_X(X)\le y\}$ 与 $\{X\le F_X^{-1}(y)\}$ 只在 $\{X>F_X^{-1}(y),F_X(X)=y\}$ 上不同，由 (iii) 该差集概率为 $0$，故 $P(Y\le y)=P(X\le F_X^{-1}(y))$。
    
    **第二步**：由 (i)(ii) 得 $F_X(F_X^{-1}(y))=y$，故 $P(X\le F_X^{-1}(y))=F_X(F_X^{-1}(y))=y$。
    
    **第三步**：$y\ge1$ 时概率为 $1$，$y\le0$ 时为 $0$；因此 $F_Y$ 正是 $(0,1)$ 上均匀分布的分布函数。
    
    **结论**：$F_X(X)\sim\mathrm{Unif}(0,1)$。$\square$

由此得到抽样方法：取 $U\sim\mathrm{Unif}(0,1)$，则 $X=F_X^{-1}(U)$ 具有分布函数 $F_X$。

## 2. 期望及其性质

期望是按分布加权的平均值。对 $X$ 的函数，可以先按 $X$ 的分布直接积分，也可以先求出 $Y=g(X)$ 的密度再积分；前者省掉分布计算，两者在绝对可积时给出同一结果。

!!! abstract "定义 2.1（随机变量函数的期望）"
    设 $X$ 的密度（概率函数）为 $f_X$，$g:\mathbb R\to\mathbb R$。当 $E|g(X)|<\infty$ 时，定义
    
    $$Eg(X)=\int_{-\infty}^{+\infty}g(x)f_X(x)\,\mathrm dx,$$
    
    离散情形把积分换成 $\sum_{x\in\mathcal X}g(x)P(X=x)$。若 $E|g(X)|=\infty$，则称 $Eg(X)$ 不存在。

!!! abstract "定理 2.1（期望的线性与单调性）"
    设 $E|g_1(X)|,E|g_2(X)|<\infty$，$a,b,c$ 为常数，则
    
    - (a) $E(ag_1(X)+bg_2(X)+c)=aEg_1(X)+bEg_2(X)+c$；
    - (b) $g_1\ge0$ 处处成立时 $Eg_1(X)\ge0$；
    - (c) $g_1\ge g_2$ 处处成立时 $Eg_1(X)\ge Eg_2(X)$；
    - (d) $a\le g_1(x)\le b$ 时 $a\le Eg_1(X)\le b$。

??? note "证明"
    **要证**：四条性质，其中线性性与单调性由积分（求和）的线性与保序性给出。
    
    **已知**：(i) $E|g_1(X)|,E|g_2(X)|<\infty$；(ii) $f_X\ge0$ 且 $\int f_X=1$；(iii) $a,b,c$ 为常数。
    
    **第一步**：连续情形展开
    
    $$E(ag_1+bg_2+c)=\int(ag_1+bg_2+c)f_X\,\mathrm dx=a\int g_1f_X\,\mathrm dx+b\int g_2f_X\,\mathrm dx+c\int f_X\,\mathrm dx.$$
    
    **第二步**：由 (ii) 得 $aEg_1+bEg_2+c$；离散情形把积分换为求和，论证相同。
    
    **第三步**：$g_1\ge0$ 时被积函数非负故 $Eg_1\ge0$；$g_1\ge g_2$ 等价于 $g_1-g_2\ge0$，用 (b) 得 (c)；夹逼同理得 (d)。
    
    **结论**：四条性质成立。$\square$

期望还有一个几何性质：把 $EX$ 看成对 $X$ 的点估计时，它使均方误差最小。

!!! abstract "定理 2.2（均方意义下的最佳常数）"
    若 $EX^2<\infty$，则对任意 $b\in\mathbb R$，
    
    $$E(X-b)^2=E(X-EX)^2+(EX-b)^2,$$
    
    故 $b=EX$ 使 $E(X-b)^2$ 取最小值 $\operatorname{Var}X$。

??? note "证明"
    **要证**：分解式成立且最小值点在 $b=EX$。
    
    **已知**：(i) $EX^2<\infty$；(ii) 期望的线性性（定理 2.1）。
    
    **第一步**：在 $X-b$ 中加减 $EX$，写成 $(X-EX)+(EX-b)$ 并展开平方，得
    
    $$E(X-b)^2=E(X-EX)^2+(EX-b)^2+2(EX-b)E(X-EX).$$
    
    **第二步**：由 $E(X-EX)=0$，交叉项为零，分解式成立。
    
    **第三步**：第一项与 $b$ 无关，第二项非负且仅在 $b=EX$ 时为 $0$。
    
    **结论**：$\min_bE(X-b)^2=E(X-EX)^2=\operatorname{Var}X$。$\square$

## 3. 矩与方差

期望只概括中心；方差刻画散布，更高阶矩记录偏斜与尾部。这些量都是 $g(x)=x^n$ 或 $(x-EX)^n$ 的期望，上一节的法则全部适用。

!!! abstract "定义 3.1（矩与中心矩）"
    对整数 $n\ge1$，称 $\mu_n'=EX^n$ 为 $X$ 的 **$n$ 阶原点矩**，称 $\mu_n=E(X-EX)^n$ 为**$n$ 阶中心矩**；若 $E|X|^n<\infty$ 则矩存在，约定 $\mu_0'=1$。

!!! abstract "定义 3.2（方差与标准差）"
    称二阶中心矩 $\operatorname{Var}X=E(X-EX)^2$ 为 $X$ 的**方差**，其正平方根 $\sigma_X=\sqrt{\operatorname{Var}X}$ 为**标准差**。若 $\operatorname{Var}X=0$，则 $P(X=EX)=1$。

!!! abstract "定理 3.1（方差对线性变换的响应）"
    设 $\operatorname{Var}X<\infty$，$a,b$ 为常数，则
    
    - (a) $\operatorname{Var}(aX+b)=a^2\operatorname{Var}X$；
    - (b) $\operatorname{Var}X=EX^2-(EX)^2$。

??? note "证明"
    **要证**：两条恒等式。
    
    **已知**：(i) $\operatorname{Var}X<\infty$；(ii) $E(aX+b)=aEX+b$（定理 2.1）；(iii) 期望的线性性。
    
    **第一步**：按定义
    
    $$\operatorname{Var}(aX+b)=E\big((aX+b)-(aEX+b)\big)^2=a^2E(X-EX)^2.$$
    
    **第二步**：展开 $(X-EX)^2=X^2-2X\,EX+(EX)^2$，取期望并用线性性得 $EX^2-(EX)^2$。
    
    **结论**：两条公式成立。$\square$

## 4. 矩母函数

矩母函数把整个分布压成一个关于 $t$ 的函数。它的导数读出一族矩；更重要的是，它在 $0$ 附近的值反过来唯一决定分布——这正是它的主要用途。

!!! abstract "定义 4.1（矩母函数）"
    若存在 $h>0$ 使 $Ee^{tX}<\infty$ 对一切 $|t|<h$ 成立，则称
    
    $$M_X(t)=Ee^{tX}$$
    
    为 $X$ 的**矩母函数**。若这样的 $h$ 不存在，则称矩母函数不存在。

!!! abstract "定理 4.1（由矩母函数求矩）"
    若 $M_X$ 在 $0$ 的邻域内存在，则 $M_X$ 在该邻域内任意阶可导，且
    
    $$EX^n=M_X^{(n)}(0)=\left.\frac{\mathrm d^n}{\mathrm dt^n}M_X(t)\right|_{t=0},\qquad n\ge1.$$

??? note "证明"
    **要证**：$M_X^{(n)}(0)=EX^n$。
    
    **已知**：(i) 存在 $h>0$ 使 $|t|<h$ 时 $Ee^{tX}<\infty$；(ii) 定理 5.3 及随后的导数界版本允许在积分号下求导。
    
    **第一步**：对 $e^{tX}$ 求 $n$ 阶导得 $X^ne^{tX}$；取 $|t|+\delta<h$，则 $|x|^ne^{|t||x|}$ 被某个可积函数 $Ce^{(|t|+\delta)|x|}$ 控制。
    
    **第二步**：由 (ii) 可逐次交换求导与期望，得 $M_X^{(n)}(t)=E(X^ne^{tX})$，令 $t=0$ 即得 $EX^n$。
    
    **结论**：矩由 $M_X$ 在 $0$ 处的导数读出。$\square$

!!! abstract "定理 4.2（矩母函数的唯一性）"
    若 $X,Y$ 的矩母函数都在 $0$ 的某一邻域内存在，且在该邻域内 $M_X(t)=M_Y(t)$，则 $X$ 与 $Y$ 有相同的分布。

!!! abstract "定理 4.3（线性变换的矩母函数）"
    对常数 $a,b$，在 $M_X(at)$ 有定义处有
    
    $$M_{aX+b}(t)=e^{bt}M_X(at).$$

??? note "证明"
    **要证**：$Ee^{t(aX+b)}=e^{bt}Ee^{(at)X}$。
    
    **已知**：(i) $M_X(at)$ 存在；(ii) $e^{bt}$ 与 $X$ 无关。
    
    **第一步**：由指数运算法则，$e^{t(aX+b)}=e^{bt}e^{atX}$。
    
    **第二步**：取期望并把常数 $e^{bt}$ 提出，得 $e^{bt}M_X(at)$。
    
    **结论**：$M_{aX+b}(t)=e^{bt}M_X(at)$。$\square$

!!! abstract "定理 4.4（矩母函数列的收敛）"
    设 $X_1,X_2,\dots$ 的矩母函数 $M_{X_i}$ 与某个矩母函数 $M_X$ 在 $0$ 的同一邻域内满足 $M_{X_i}(t)\to M_X(t)$，则 $X_i$ 依分布收敛于以 $M_X$ 为矩母函数的分布 $F_X$。

定理 4.4 把「函数的收敛」翻译成「分布的收敛」，是证明二项分布向 Poisson 分布逼近的标准工具。但要注意：矩序列本身远弱于矩母函数。即使全部矩相同，分布也可以不同。取

$$f_1(x)=\frac{1}{\sqrt{2\pi}\,x}\exp\!\Big(-\frac{(\log x)^2}{2}\Big),\qquad f_2(x)=f_1(x)\big[1+\sin(2\pi\log x)\big],\quad x>0.$$

若 $X_1\sim f_1$，则 $EX_1^r=e^{r^2/2}$；作替换 $y=\log x-r$ 可见 $EX_2^r$ 也是 $e^{r^2/2}$。两个密度不同而全部矩相同，故仅凭矩列不能唯一确定分布；支集有界时矩列唯一，而矩母函数存在时不论支集是否有界都唯一。

## 5. 积分号下求导与逐项求导

上一节把 $M_X'(t)$ 写成 $E(Xe^{tX})$，实质是交换了求导与积分。这类交换在求矩、求得分函数与证明极限定理时反复出现，却并非无条件成立。下面先给出极限与积分交换的控制收敛判据，再给出求导版本。

!!! abstract "定理 5.1（Leibniz 法则）"
    设 $f(x,\theta),a(\theta),b(\theta)$ 对 $\theta$ 可导，则
    
    $$\frac{\mathrm d}{\mathrm d\theta}\int_{a(\theta)}^{b(\theta)}f(x,\theta)\,\mathrm dx=f(b(\theta),\theta)b'(\theta)-f(a(\theta),\theta)a'(\theta)+\int_{a(\theta)}^{b(\theta)}\frac{\partial f}{\partial\theta}(x,\theta)\,\mathrm dx.$$

!!! abstract "定理 5.2（极限与积分交换的控制收敛）"
    设对每个 $x$，$h(x,y)$ 在 $y_0$ 处连续，且存在可积函数 $g$ 使 $|h(x,y)|\le g(x)$ 对一切 $x,y$ 成立、$\int_{-\infty}^{+\infty}g(x)\,\mathrm dx<\infty$。则
    
    $$\lim_{y\to y_0}\int_{-\infty}^{+\infty}h(x,y)\,\mathrm dx=\int_{-\infty}^{+\infty}\lim_{y\to y_0}h(x,y)\,\mathrm dx.$$

!!! abstract "定理 5.3（积分号下求导）"
    设 $f(x,\theta)$ 在 $\theta_0$ 处对 $\theta$ 可导，且存在 $g(x,\theta_0)$ 与 $\delta_0>0$ 使
    
    - (i) $\left|\dfrac{f(x,\theta_0+\delta)-f(x,\theta_0)}{\delta}\right|\le g(x,\theta_0)$ 对一切 $x$ 与 $|\delta|\le\delta_0$ 成立；
    - (ii) $\int_{-\infty}^{+\infty}g(x,\theta_0)\,\mathrm dx<\infty$。
    
    则
    
    $$\left.\frac{\mathrm d}{\mathrm d\theta}\int_{-\infty}^{+\infty}f(x,\theta)\,\mathrm dx\right|_{\theta=\theta_0}=\int_{-\infty}^{+\infty}\left.\frac{\partial f(x,\theta)}{\partial\theta}\right|_{\theta=\theta_0}\mathrm dx.$$

若 $f(x,\theta)$ 对整个参数区间可导，条件 (i) 可用较易验证的 $|\partial_\theta f(x,\theta')|\le g(x)$（$\theta'$ 在 $\theta$ 附近）替代，再由微分中值定理得到同一结论。对离散分布，求和与求导的交换由下面的一致收敛条件保证。

!!! abstract "定理 5.4（逐项求导）"
    设 $h(\theta,x)$ 与 $\partial_\theta h(\theta,x)$ 关于 $\theta$ 连续，$\sum_x\partial_\theta h(\theta,x)$ 在 $(a,b)$ 的每个闭有界子区间上一致收敛，且 $\sum_xh(\theta,x)$ 在 $(a,b)$ 内收敛。则
    
    $$\frac{\mathrm d}{\mathrm d\theta}\sum_xh(\theta,x)=\sum_x\frac{\partial}{\partial\theta}h(\theta,x).$$

同样的条件也允许逐项积分：$\int_a^b\sum_xh(\theta,x)\,\mathrm d\theta=\sum_x\int_a^bh(\theta,x)\,\mathrm d\theta$。

## 例题

!!! example "例 1.1（平方变换）"
    设 $X\sim\mathcal N(0,1)$，求 $Y=X^2$ 的密度。

??? note "解答"
    取 $A_1=(-\infty,0)$、$A_2=(0,\infty)$，各支反函数为 $g_1^{-1}(y)=-\sqrt y$、$g_2^{-1}(y)=\sqrt y$，$|(g_i^{-1})'|=1/(2\sqrt y)$。由定理 1.3，
    
    $$f_Y(y)=\frac{1}{\sqrt{2\pi}}e^{-y/2}\frac{1}{2\sqrt y}+\frac{1}{\sqrt{2\pi}}e^{-y/2}\frac{1}{2\sqrt y}=\frac{1}{\sqrt{2\pi y}}e^{-y/2},\qquad y>0.$$
    
    这是自由度为 $1$ 的 $\chi^2$ 分布密度。

!!! example "例 2.1（概率积分变换）"
    设 $X$ 服从参数为 $\lambda$ 的指数分布，求 $F_X(X)$ 的分布。

??? note "解答"
    指数分布的 $F_X(x)=1-e^{-x/\lambda}$（$x\ge0$）连续，故由定理 1.4，$F_X(X)\sim\mathrm{Unif}(0,1)$。也可直接验证：对 $0<u<1$，$1-e^{-X/\lambda}\le u\iff X\ge-\lambda\log(1-u)$，其概率为 $e^{-(-\lambda\log(1-u))/\lambda}=u$。

!!! example "例 3.1（二项到 Poisson 的极限）"
    设 $X_n\sim\mathrm{Bin}(n,\lambda/n)$，证明 $X_n$ 依分布收敛到 $\mathrm{Poisson}(\lambda)$。

??? note "解答"
    二项分布的矩母函数为 $M_{X_n}(t)=\big(1+\frac{\lambda}{n}(e^t-1)\big)^n$。由 $(1+a_n/n)^n\to e^a$，对每个固定 $t$ 有 $M_{X_n}(t)\to e^{\lambda(e^t-1)}$，右端是 $\mathrm{Poisson}(\lambda)$ 的矩母函数。由定理 4.4，$X_n$ 依分布收敛于 $\mathrm{Poisson}(\lambda)$。

## 习题

1. 设 $X\sim\mathrm{Unif}(0,1)$，$Y=-\log X$。求 $f_Y$ 与 $EY$。
2. 设 $X\sim\mathrm{Exp}(\lambda)$。利用矩母函数求 $EX$ 与 $\operatorname{Var}X$。
3. 设 $X$ 的密度为 $f_X(x)=\frac{1}{\pi(1+x^2)}$。证明 $EX$ 不存在，但柯西主值 $\lim_{M\to\infty}\int_{-M}^Mxf_X(x)\,\mathrm dx=0$。

??? note "习题答案"
    **1.** $g(x)=-\log x$ 在 $(0,1)$ 上单调减，$g^{-1}(y)=e^{-y}$，$|(g^{-1})'|=e^{-y}$，故 $f_Y(y)=e^{-y}$（$y>0$），即 $\mathrm{Exp}(1)$。于是 $EY=\int_0^\infty ye^{-y}\,\mathrm dy=1$。
    
    **2.** $M_X(t)=\frac{1}{1-\lambda t}$（$|t|<1/\lambda$），由定理 4.1 得 $EX=M_X'(0)=\lambda$、$EX^2=M_X''(0)=2\lambda^2$，再由定理 3.1 得 $\operatorname{Var}X=2\lambda^2-\lambda^2=\lambda^2$。
    
    **3.** $E|X|=\frac{2}{\pi}\int_0^\infty\frac{x}{1+x^2}\,\mathrm dx=\lim_{M\to\infty}\frac1\pi\log(1+M^2)=\infty$，故 $EX$ 不存在。另一方面 $xf_X(x)$ 是奇函数，对每个有限的 $M$ 积分值为 $0$，取极限仍为 $0$。这说明对称截断的「主值」不能代替绝对可积。

## 相关页面

- 先修：[概率论基础](../probability/foundations.md)、[随机变量与常见分布](../probability/foundations-random-variables.md)、[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)。
- 同组：[统计推断总览](index.md)、[点估计：矩估计与最大似然](estimation-mle.md)、[充分性与 Cramér–Rao 下界](sufficiency-crlb.md)。
- 工具：[母函数、特征函数与极限定理](../probability/generating-functions.md)、[大样本理论](asymptotic-theory.md)。
