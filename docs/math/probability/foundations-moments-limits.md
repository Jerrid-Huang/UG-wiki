# 矩、大数律与中心极限定理

分布包含随机变量的全部信息，但通常只需要几个数概括「中心在哪」与「散得多开」。这一页用期望、方差与协方差建立矩的语言，用 Chebyshev 不等式证明弱大数律，最后用中心极限定理说明标准化和的极限形状。

!!! tip "前置与后续"
    前置：随机变量、分布函数与常见分布（[随机变量与常见分布](foundations-random-variables.md)）；级数收敛与积分（[无穷级数与傅里叶展开](../calculus/series.md)）。
    后续：特征函数与完整极限理论见[母函数、特征函数与极限定理](generating-functions.md)；区间估计与检验见[统计推断](../statistics/statistical-inference.md)。
    概览：本组三页的结构、易错点与速查见[概率论基础](foundations.md)。

## 1. 期望与 LOTUS

**动机**：分布完整但不便于比较，期望把它压成一个数，回答「平均落在哪里」。

!!! abstract "定义 1.1（期望）"
    设 $X$ 为离散型或连续型随机变量。若 $X$ 取可列个值 $x_k$、概率 $p_k=P(X=x_k)$，定义 $\mathbb{E}X=\sum_kx_kp_k$；若 $X$ 有密度 $f_X$，定义 $\mathbb{E}X=\int_{-\infty}^{\infty}xf_X(x)\,\mathrm{d}x$。两种情形都要求 $\mathbb{E}|X|<\infty$，称这个数为**期望**（expectation）；否则称期望不存在。

$\mathbb{E}|X|<\infty$ 保证和式或积分绝对收敛，因此期望不依赖求和次序；它就是按概率加权的平均。

!!! abstract "定理 1.1（线性性与 LOTUS）"
    设 $\mathbb{E}|X|,\mathbb{E}|Y|<\infty$，$a,b\in\mathbb{R}$，则 $\mathbb{E}(aX+bY)=a\mathbb{E}X+b\mathbb{E}Y$，且不需要 $X,Y$ 独立；又若函数 $g$ 满足 $\mathbb{E}|g(X)|<\infty$，则 $\mathbb{E}g(X)=\sum_kg(x_k)p_k$（连续型换成 $\int g(x)f_X(x)\,\mathrm{d}x$），称为 **LOTUS**（law of the unconscious statistician）。

??? note "证明"
    **要证**：线性性与 LOTUS；证明按离散型写出，连续型把求和换为积分。
    
    **已知**：定义 1.1；联合分布列 $p_{ij}=P(X=x_i,Y=y_j)$，边缘 $p_i=\sum_jp_{ij}$、$q_j=\sum_ip_{ij}$；绝对收敛级数可重排。
    
    **第一步**（线性性）：由 $\mathbb{E}|X|,\mathbb{E}|Y|<\infty$，二重级数 $\sum_{i,j}|x_i|p_{ij}$ 与 $\sum_{i,j}|y_j|p_{ij}$ 都收敛，故可拆项。于是 $\mathbb{E}(aX+bY)=\sum_{i,j}(ax_i+by_j)p_{ij}=a\sum_ix_ip_i+b\sum_jy_jq_j=a\mathbb{E}X+b\mathbb{E}Y$。
    
    **第二步**（LOTUS）：当 $\mathbb{E}|g(X)|<\infty$ 时 $\sum_k|g(x_k)|p_k<\infty$。按 $X$ 的取值把样本点分组，$g(X)$ 在 $\{X=x_k\}$ 上取常值 $g(x_k)$，由定义 1.1 把函数值相同的项合并即得 $\mathbb{E}g(X)=\sum_kg(x_k)p_k$。
    
    **结论**：线性性对不必独立的 $X,Y$ 也成立，LOTUS 则把 $g(X)$ 的期望化为对 $X$ 的分布求和。$\square$

线性性把期望的计算拆成对边缘分布的求和，LOTUS 则允许直接对 $X$ 的分布处理 $g(X)$。

!!! example "例 1.1（用 LOTUS 求平方的期望）"
    设 $X\sim U(0,2)$，求 $\mathbb{E}[X^2]$ 与 $\mathbb{E}[(X-1)^2]$。

??? note "解答"
    $X$ 的密度为 $f_X(x)=\frac12$（$0<x<2$）。由定理 1.1 的 LOTUS，
    
    $$\mathbb{E}[X^2]=\int_0^2x^2\cdot\frac12\,\mathrm{d}x=\frac43,\qquad \mathbb{E}[(X-1)^2]=\int_0^2(x-1)^2\cdot\frac12\,\mathrm{d}x=\frac13.$$
    
    不必先求 $X^2$ 或 $(X-1)^2$ 的分布，这正是 LOTUS 的作用。

## 2. 方差、矩与协方差

期望给位置，方差给散布；需要更高阶的信息时，就用矩或整条矩母函数。

!!! abstract "定义 2.1（方差、矩与矩母函数）"
    设 $\mathbb{E}X^2<\infty$。$\operatorname{Var}X=\mathbb{E}[(X-\mathbb{E}X)^2]=\mathbb{E}[X^2]-(\mathbb{E}X)^2$ 称**方差**（variance），其算术平方根 $\sigma_X=\sqrt{\operatorname{Var}X}$ 称**标准差**（standard deviation）；当 $\mathbb{E}|X|^k<\infty$ 时，$\mathbb{E}[X^k]$ 与 $\mathbb{E}[(X-\mathbb{E}X)^k]$ 分别为 $k$ 阶原点矩与中心矩；$M_X(t)=\mathbb{E}\mathrm{e}^{tX}$ 称**矩母函数**（moment generating function），若它在 $0$ 的某邻域内有限，则 $\mathbb{E}X^k=M_X^{(k)}(0)$。

$\sigma_X$ 与 $X$ 同量纲，用来比较散布；矩母函数把各阶矩打包，求导即可读出。

!!! abstract "定义 2.2（协方差与相关系数）"
    设 $\mathbb{E}X^2,\mathbb{E}Y^2<\infty$。$\operatorname{Cov}(X,Y)=\mathbb{E}[(X-\mathbb{E}X)(Y-\mathbb{E}Y)]=\mathbb{E}(XY)-\mathbb{E}X\,\mathbb{E}Y$ 称**协方差**（covariance），度量 $X,Y$ 的线性关联；当 $\sigma_X,\sigma_Y>0$ 时，$\rho_{XY}=\operatorname{Cov}(X,Y)/(\sigma_X\sigma_Y)$ 称**相关系数**（correlation coefficient）。

协方差有量纲，相关系数无量纲，并消除了平移与尺度的影响。

!!! abstract "定理 2.1（方差的性质与独立乘积）"
    设 $\mathbb{E}X^2,\mathbb{E}Y^2<\infty$。则
    (i) 对常数 $a,b$，$\operatorname{Var}(aX+b)=a^2\operatorname{Var}X$；
    (ii) $\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y+2\operatorname{Cov}(X,Y)$；
    (iii) 若 $X,Y$ 独立，则 $\mathbb{E}(XY)=\mathbb{E}X\,\mathbb{E}Y$，且 $\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y$。

??? note "证明"
    **要证**：三个结论；证明按离散型写出，连续型把求和换为积分。
    
    **已知**：定义 1.1、2.1、2.2；定理 1.1；联合分布列 $p_{ij}$ 及边缘 $p_i,q_j$，独立时 $p_{ij}=p_iq_j$。
    
    **第一步**（独立乘积）：由 $p_{ij}=p_iq_j$ 与 $\mathbb{E}|X|,\mathbb{E}|Y|<\infty$，$\sum_{i,j}|x_i||y_j|p_{ij}=\mathbb{E}|X|\,\mathbb{E}|Y|<\infty$，故二重级数绝对收敛，可以拆项：$\mathbb{E}(XY)=\sum_{i,j}x_iy_jp_iq_j=\big(\sum_ix_ip_i\big)\big(\sum_jy_jq_j\big)=\mathbb{E}X\,\mathbb{E}Y$。
    
    **第二步**（仿射）：$\mathbb{E}(aX+b)=a\mathbb{E}X+b$，故 $aX+b-\mathbb{E}(aX+b)=a(X-\mathbb{E}X)$，平方取期望得 $\operatorname{Var}(aX+b)=a^2\operatorname{Var}X$。
    
    **第三步**（和与独立）：记 $\tilde X=X-\mathbb{E}X$、$\tilde Y=Y-\mathbb{E}Y$，则 $\operatorname{Var}(X+Y)=\mathbb{E}(\tilde X+\tilde Y)^2=\mathbb{E}\tilde X^2+\mathbb{E}\tilde Y^2+2\mathbb{E}\tilde X\tilde Y$，而 $\mathbb{E}\tilde X\tilde Y=\operatorname{Cov}(X,Y)$。若 $X,Y$ 独立，则由第一步 $\operatorname{Cov}(X,Y)=\mathbb{E}(XY)-\mathbb{E}X\,\mathbb{E}Y=0$，故方差可加。
    
    **结论**：三个结论成立；方差可加的实质是交叉项为零。$\square$

方差的可加性只需协方差为零，独立只是保证这一点的充分条件。

## 3. 相关系数的界

相关系数无量纲，它的取值范围与取到端点时的含义需要单独说明。

!!! abstract "定义 3.1（不相关）"
    若 $\operatorname{Cov}(X,Y)=0$，则称 $X,Y$ **不相关**（uncorrelated）；当 $\sigma_X,\sigma_Y>0$ 时，这等价于 $\rho_{XY}=0$。

不相关仅表示线性关联为零，即协方差为零。

!!! abstract "定理 3.1（相关系数的界）"
    设 $\mathbb{E}X^2,\mathbb{E}Y^2<\infty$ 且 $\sigma_X,\sigma_Y>0$。则 $\lvert\rho_{XY}\rvert\le1$；且 $\lvert\rho_{XY}\rvert=1$ 当且仅当存在常数 $a\ne0,b$ 使 $P(Y=aX+b)=1$。

??? note "证明"
    **要证**：$\lvert\rho_{XY}\rvert\le1$，以及等号与线性关系的等价性。
    
    **已知**：定义 2.1、2.2 与定理 2.1；若 $Z\ge0$ 且 $\mathbb{E}Z=0$，则 $P(Z>0)=0$：对每个 $n$，由定义 1.1 的逐项比较得 $\mathbb{E}Z\ge n^{-1}P(Z\ge1/n)$，故 $P(Z\ge1/n)=0$，再由概率对单调列的连续性得 $P(Z>0)=\lim_nP(Z\ge1/n)=0$；概率的连续性见[概率空间与条件概率](foundations-axioms.md)第 2 节。
    
    **第一步**（造二次函数）：对任意实数 $t$，$0\le\operatorname{Var}(Y-tX)=\sigma_Y^2-2t\operatorname{Cov}(X,Y)+t^2\sigma_X^2$。右端是 $t$ 的非负二次式，判别式 $4\operatorname{Cov}(X,Y)^2-4\sigma_X^2\sigma_Y^2\le0$，即 $\rho_{XY}^2\le1$。
    
    **第二步**（等号给出线性关系）：若 $\rho_{XY}^2=1$，则 $\operatorname{Cov}(X,Y)^2=\sigma_X^2\sigma_Y^2>0$，故 $a=\operatorname{Cov}(X,Y)/\sigma_X^2\ne0$；二次式在 $t=a$ 处取零，即 $\operatorname{Var}(Y-aX)=0$。令 $b=\mathbb{E}(Y-aX)$，则 $\mathbb{E}[(Y-aX-b)^2]=\operatorname{Var}(Y-aX)=0$，由已知结论得 $P(Y=aX+b)=1$。
    
    **第三步**（线性关系给出等号）：反之若 $P(Y=aX+b)=1$ 且 $a\ne0$，则由定义 1.1，零概率集合不影响期望与协方差，直接计算得 $\operatorname{Cov}(X,Y)=a\sigma_X^2$、$\sigma_Y^2=a^2\sigma_X^2$，故 $\rho_{XY}^2=1$。
    
    **结论**：$\lvert\rho_{XY}\rvert\le1$，且等号严格对应仿射关系。$\square$

所以 $\lvert\rho_{XY}\rvert$ 度量线性关联的强弱，$\lvert\rho_{XY}\rvert=1$ 当且仅当两者互为仿射函数。

!!! example "例 3.1（不相关不等于独立）"
    设 $X\sim U(-1,1)$、$Y=X^2$。验证 $\rho_{XY}=0$，并证明 $X,Y$ 不独立。

??? note "解答"
    $X$ 的密度为 $\frac12$（$-1<x<1$）。$\mathbb{E}X=0$、$\mathbb{E}X^2=\frac13$，故 $\mathbb{E}Y=\frac13$；又 $\mathbb{E}(XY)=\mathbb{E}X^3=0$，所以 $\operatorname{Cov}(X,Y)=0$，$\rho_{XY}=0$。
    
    若 $X,Y$ 独立，应有 $P(|X|\le\frac12\mid Y\le\frac14)=P(|X|\le\frac12)$。但 $P(Y\le\frac14)=\frac12>0$，且 $Y\le\frac14$ 等价于 $|X|\le\frac12$，左端为 $1$，右端为 $\frac12$，矛盾。故不独立。
    
    相关系数只捕捉线性关联；$Y=X^2$ 这种对称的曲线依赖无法由它刻画。

## 4. Chebyshev 不等式

只要二阶矩有限，就能控制「偏离期望很远」的概率，这是弱大数律的入口。

!!! abstract "定义 4.1（示性函数）"
    对事件 $A$，令 $\mathbf{1}_A(\omega)=1$（$\omega\in A$）、$\mathbf{1}_A(\omega)=0$（$\omega\notin A$），称 $\mathbf{1}_A$ 为 $A$ 的**示性函数**（indicator function）。它是只取 $0,1$ 的随机变量，且 $\mathbb{E}\mathbf{1}_A=P(A)$。

示性函数把事件概率写成期望，下面的证明正是先逐点放缩再取期望。

!!! abstract "定理 4.1（Chebyshev 不等式）"
    设 $\mathbb{E}X^2<\infty$，$\mu=\mathbb{E}X$，$\sigma^2=\operatorname{Var}X$。则对任意 $\varepsilon>0$ 有
    
    $$P(\lvert X-\mu\rvert\ge\varepsilon)\le\frac{\sigma^2}{\varepsilon^2}.$$

??? note "证明"
    **要证**：$P(\lvert X-\mu\rvert\ge\varepsilon)\le\sigma^2/\varepsilon^2$。
    
    **已知**：定义 2.1、4.1；期望的保序性：若 $0\le U\le V$，则 $\mathbb{E}U\le\mathbb{E}V$（由定义 1.1 逐项比较）。
    
    **第一步**（逐点放大）：在事件 $E=\{\lvert X-\mu\rvert\ge\varepsilon\}$ 上 $(X-\mu)^2\ge\varepsilon^2$，在 $E$ 外 $(X-\mu)^2\ge0$，故处处有 $(X-\mu)^2\ge\varepsilon^2\mathbf{1}_E$。
    
    **第二步**（取期望）：由期望的保序性与 $\mathbb{E}\mathbf{1}_E=P(E)$，得 $\sigma^2\ge\varepsilon^2P(E)$；因 $\varepsilon>0$，除以 $\varepsilon^2$ 即得。
    
    **结论**：不等式成立。$\square$

它只用到二阶矩，因此只给出上界且必然保守：上界永远不低于真实概率，通常明显偏松；当 $\varepsilon\le\sigma$ 时右端 $\ge1$，不含信息。

!!! example "例 4.1（Chebyshev 上界的保守性）"
    设 $X\sim\mathrm{Exp}(1)$。比较 $P(\lvert X-1\rvert\ge2)$ 的精确值与 Chebyshev 上界，并解释差距。

??? note "解答"
    这里 $\mu=\sigma^2=1$，由定理 4.1 得 $P(\lvert X-1\rvert\ge2)\le1/4=0.25$。又 $X\ge0$，故 $\lvert X-1\rvert\ge2$ 等价于 $X\ge3$，精确值为 $P(X\ge3)=\mathrm{e}^{-3}\approx0.0498$。
    
    上界约为精确值的 $5$ 倍；Chebyshev 只利用二阶矩，不利用指数分布的具体形状，因此必然保守。

## 5. 弱大数律

Chebyshev 不等式把方差压成尾概率上界，取平均后便得到频率稳定与弱大数律。

!!! abstract "定义 5.1（依概率收敛与几乎必然收敛）"
    设 $X,X_1,X_2,\dots$ 为随机变量。若对每个 $\varepsilon>0$ 有 $P(\lvert X_n-X\rvert>\varepsilon)\to0$，则称 $X_n$ **依概率收敛**于 $X$；若 $P\big(\{\lim_{n\to\infty}X_n=X\}\big)=1$，则称 $X_n$ **几乎必然收敛**（a.s.）于 $X$。把定义中的 $>$ 换成 $\ge$ 不改变收敛性。

几乎必然收敛是更强的收敛方式；它与依概率收敛及另两种收敛的关系见[母函数、特征函数与极限定理](generating-functions.md)第 4 节。

!!! abstract "定理 5.1（弱大数律）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mu=\mathbb{E}X_1$、$\sigma^2=\operatorname{Var}X_1<\infty$，记 $S_n=\sum_{i=1}^{n}X_i$、$\bar X_n=S_n/n$。则对任意 $\varepsilon>0$ 有 $P(\lvert\bar X_n-\mu\rvert\ge\varepsilon)\le\frac{\sigma^2}{n\varepsilon^2}\to0$，即 $\bar X_n$ 依概率收敛于 $\mu$。

??? note "证明"
    **要证**：$P(\lvert\bar X_n-\mu\rvert\ge\varepsilon)\le\sigma^2/(n\varepsilon^2)$，并由定义 5.1 得依概率收敛。
    
    **已知**：定理 4.1；定理 1.1 的线性性给出 $\mathbb{E}\bar X_n=\mu$；定理 2.1 给出 $\operatorname{Var}\bar X_n=\operatorname{Var}S_n/n^2=n\sigma^2/n^2=\sigma^2/n$。
    
    **第一步**（算中心与方差）：$\bar X_n$ 的均值仍是 $\mu$，方差是 $\sigma^2/n$：平均不改变中心，但把散布按 $1/n$ 压小。
    
    **第二步**（套 Chebyshev）：对 $\bar X_n$ 用定理 4.1，得 $P(\lvert\bar X_n-\mu\rvert\ge\varepsilon)\le(\sigma^2/n)/\varepsilon^2$。
    
    **结论**：右端随 $n\to\infty$ 趋于 $0$，故 $P(\lvert\bar X_n-\mu\rvert>\varepsilon)\le P(\lvert\bar X_n-\mu\rvert\ge\varepsilon)\to0$，即 $\bar X_n$ 依概率收敛于 $\mu$。$\square$

平均不改变中心却把方差按 $1/n$ 压小，故样本均值依概率贴近总体均值；取 $X_i$ 为第 $i$ 次独立重复试验中事件 $A$ 发生与否的示性函数时，这就是频率稳定于概率。

本页只证弱大数律。作为对照，**强大数律**（strong law of large numbers）断言 $\bar X_n\to\mu$ 几乎必然成立；在 $X_i$ 独立同分布且 $\mathbb{E}X_1^4<\infty$ 时成立，证明见[母函数、特征函数与极限定理](generating-functions.md)第 4 节。弱大数律的结论是依概率收敛，弱于几乎必然收敛。

## 6. 中心极限定理

Chebyshev 只说明涨落随 $n$ 增大而消失；中心极限定理进一步给出涨落 $\sqrt n(\bar X_n-\mu)$ 的极限形状。

!!! abstract "定义 6.1（依分布收敛）"
    设 $X,X_1,X_2,\dots$ 为随机变量，$F_X$ 为 $X$ 的分布函数。若对 $F_X$ 的每个连续点 $x$ 有 $F_{X_n}(x)\to F_X(x)$，则称 $X_n$ **依分布收敛**于 $X$，记 $X_n\Rightarrow X$。

依分布收敛只比较分布函数，不要求同一概率空间；它比依概率收敛弱，四者的关系见[母函数、特征函数与极限定理](generating-functions.md)第 4 节。

!!! abstract "定理 6.1（中心极限定理，独立同分布情形）"
    设 $X_1,X_2,\dots$ 独立同分布，$\mu=\mathbb{E}X_1$、$\sigma^2=\operatorname{Var}X_1\in(0,\infty)$，记 $\Phi$ 为 $N(0,1)$ 的分布函数。令
    
    $$Z_n=\frac{\sum_{i=1}^{n}X_i-n\mu}{\sigma\sqrt n}.$$
    
    则对每个 $x\in\mathbb{R}$ 有 $P(Z_n\le x)\to\Phi(x)$，即 $Z_n\Rightarrow N(0,1)$。

??? note "证明"
    **要证**：$P(Z_n\le x)\to\Phi(x)$ 对每个 $x$ 成立。
    
    **已知**：记 $Y_i=(X_i-\mu)/\sigma$，则 $Y_i$ 独立同分布、均值 $0$、方差 $1$，$Z_n=n^{-1/2}\sum_iY_i$。若 $\varphi_Y(u)=\mathbb{E}\mathrm{e}^{iuY}$，则独立性给出 $\varphi_{\sum_iY_i}=\varphi_Y^n$（由 Fubini，因被积函数模为 $1$）；有限二阶矩给出 $\varphi_Y(u)=1-\frac{u^2}{2}+o(u^2)$；连续性定理指出特征函数逐点收敛到在 $0$ 连续的函数时依分布收敛（定义 6.1），而 $\mathrm{e}^{-t^2/2}$ 是 $N(0,1)$ 的特征函数。这些结论见[母函数、特征函数与极限定理](generating-functions.md)第 2 节。
    
    **第一步**（相乘）：由 $Y_i$ 独立，$\varphi_{Z_n}(t)=\big[\varphi_Y(t/\sqrt n)\big]^n$。
    
    **第二步**（展开取极限）：对固定 $t$，记 $\delta_n=\varphi_Y(t/\sqrt n)-1$，则 $n\delta_n\to-t^2/2$；对充分大的 $n$ 有 $|\delta_n|<1/2$，由 $\ln(1+\delta)=\delta+O(\delta^2)$ 得 $n\ln(1+\delta_n)=n\delta_n+O(n\delta_n^2)\to-t^2/2$，故 $\varphi_{Z_n}(t)\to\mathrm{e}^{-t^2/2}$。
    
    **第三步**（识别极限）：由连续性定理得 $Z_n\Rightarrow N(0,1)$；因为 $\Phi$ 处处连续，定义 6.1 中的收敛对每个 $x$ 成立。
    
    **结论**：无论 $X_i$ 原来服从什么分布，只要方差有限，标准化和的分布都趋于正态。$\square$

无论 $X_i$ 原来服从什么分布，只要均值与方差有限，标准化和的分布都趋于正态；这是正态分布普适性的来源。

## 例题

!!! example "例 7.1（Chebyshev 与 CLT 给出的样本量）"
    投掷一枚均匀硬币 $n$ 次，$f_n$ 为正面频率。要求 $P(\lvert f_n-1/2\rvert\le0.01)\ge0.95$：(1) 用 Chebyshev 不等式给出 $n$ 的充分条件；(2) 用中心极限定理估计实际所需的 $n$，并解释两者差距。

??? note "解答"
    设 $S_n$ 为 $n$ 次投掷中的正面次数，则 $\mathbb{E}f_n=1/2$、$\operatorname{Var}f_n=\frac{1}{4n}$（由定理 2.1，$f_n=S_n/n$ 且 $\operatorname{Var}S_n=n/4$）。
    
    (1) 由定理 4.1，$P(\lvert f_n-\tfrac12\rvert\ge\varepsilon)\le\frac{1}{4n\varepsilon^2}$；取 $\varepsilon=0.01$ 并要求右端 $\le0.05$，得 $n\ge\frac{1}{4\times10^{-4}\times0.05}=50000$。
    
    (2) 由定理 6.1，$f_n$ 近似正态、标准差 $1/(2\sqrt n)$，要求 $1.96/(2\sqrt n)\le0.01$，得 $n\ge(1.96/0.02)^2\approx9604$。Chebyshev 只用二阶矩、不依赖分布形状，故只给上界、必然保守，两式相差五倍多。

## 习题

1. 设 $X\sim\mathrm{Exp}(\lambda)$，矩母函数 $M(t)=\lambda/(\lambda-t)$（$t<\lambda$）。用 $\mathbb{E}X^k=M^{(k)}(0)$ 求 $\mathbb{E}X$、$\mathbb{E}X^2$、$\operatorname{Var}X$，再求 $\mathbb{E}(2X+3)$ 与 $\operatorname{Var}(2X+3)$。
2. 证明 $\operatorname{Var}(X-Y)=\operatorname{Var}X+\operatorname{Var}Y-2\operatorname{Cov}(X,Y)$；并说明 $X,Y$ 独立时它化为 $\operatorname{Var}X+\operatorname{Var}Y$。

??? note "习题答案"
    1. $M'(t)=\lambda/(\lambda-t)^2$，故 $\mathbb{E}X=M'(0)=1/\lambda$；$M''(t)=2\lambda/(\lambda-t)^3$，故 $\mathbb{E}X^2=M''(0)=2/\lambda^2$，于是 $\operatorname{Var}X=2/\lambda^2-1/\lambda^2=1/\lambda^2$。再由定理 1.1 与定理 2.1，$\mathbb{E}(2X+3)=2/\lambda+3$、$\operatorname{Var}(2X+3)=4/\lambda^2$。
    2. 由 $X-Y=X+(-Y)$ 与定理 2.1，$\operatorname{Var}(X-Y)=\operatorname{Var}X+\operatorname{Var}(-Y)+2\operatorname{Cov}(X,-Y)$；而 $\operatorname{Var}(-Y)=\operatorname{Var}Y$、$\operatorname{Cov}(X,-Y)=-\operatorname{Cov}(X,Y)$，代回即得结论。独立时由定理 2.1 第三步得 $\mathbb{E}(XY)=\mathbb{E}X\,\mathbb{E}Y$，故 $\operatorname{Cov}(X,Y)=0$，只剩两项。

## 相关页面

- 先修：[概率空间与条件概率](foundations-axioms.md)：概率公理、条件概率与独立性。
- 后续：[母函数、特征函数与极限定理](generating-functions.md)：特征函数、四种收敛与极限定理的完整证明。
- 对照：[概率论基础](foundations.md)：本组三页的概览与易错点速查。
