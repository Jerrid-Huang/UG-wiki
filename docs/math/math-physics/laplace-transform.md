# 拉普拉斯变换

Laplace 变换（Laplace transform）把定义在 $t\ge0$ 上的函数 $f(t)$ 映为复变量 $s$ 的函数 $F(s)=\int_0^{+\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t$；它把求导化为乘以 $s$、把积分化为除以 $s$，从而把常微分方程的初值问题化为代数方程。本页从定义与收敛域出发，先给运算性质，再讲反演与卷积，最后以初值问题为例。反演公式接续留数计算，微分定理与卷积定理则为后续积分变换方法提供工具。

!!! tip "前置与后续"
    前置：[复积分与 Cauchy 定理](integration.md)中的围道积分与[留数及其应用](residue.md)中的留数计算。后续：[数学物理方程与定解问题](pde-modeling.md)给出相应的定解条件，[积分变换方法与 Green 函数](integral-transform.md)把 Laplace 变换用于半无界区域的偏微分方程。本区目录是[数学物理方法](index.md)。

## 1. 定义与存在条件

先明确 $s$ 的取值区域与积分存在条件；后面的性质与反演都在这一收敛域内进行。

!!! abstract "定义 1.1（Laplace 变换）"
    设 $f(t)$ 在 $t\ge0$ 上有定义，且在任意有限区间 $[0,T]$ 上分段连续。若积分

    $$F(s)=\int_0^{+\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t$$

    在某个复数 $s$ 处收敛，则称 $F(s)$ 为 $f(t)$ 的 **Laplace 变换**（Laplace transform），记作 $F(s)=\mathcal{L}[f](s)$；$f(t)$ 称为**原函数**（original function，时域函数），$F(s)$ 称为**像函数**（image function），使积分收敛的 $s$ 的集合称为**收敛域**（region of convergence）。

    若存在常数 $M>0$ 与实数 $\sigma_0$，使 $|f(t)|\le M\mathrm{e}^{\sigma_0 t}$ 对一切 $t\ge0$ 成立，则称 $f$ 为**指数级增长**的（exponential order），$\sigma_0$ 称为**增长指数**。

!!! abstract "定理 1.1（存在定理）"
    设 $f(t)$ 在 $t\ge0$ 上分段连续且指数级增长，增长指数为 $\sigma_0$。则 $F(s)=\mathcal{L}[f](s)$ 在 $\operatorname{Re}s>\sigma_0$ 内绝对收敛且解析，并且当 $\operatorname{Re}s\to+\infty$ 时 $F(s)\to0$。

??? note "证明"
    **要证**：当 $\operatorname{Re}s=\sigma>\sigma_0$ 时积分绝对收敛；$F$ 在 $\operatorname{Re}s>\sigma_0$ 内解析；且 $\operatorname{Re}s\to+\infty$ 时 $F(s)\to0$。

    **已知**：$f$ 分段连续，且 $|f(t)|\le M\mathrm{e}^{\sigma_0t}$。

    **第一步（估计积分）**：对 $\sigma>\sigma_0$，

    $$\int_0^{+\infty}|\mathrm{e}^{-st}f(t)|\,\mathrm{d}t\le M\int_0^{+\infty}\mathrm{e}^{-(\sigma-\sigma_0)t}\,\mathrm{d}t=\frac{M}{\sigma-\sigma_0}<+\infty,$$

    故积分绝对收敛。

    **第二步（解析性）**：在紧集 $K\subset\{\operatorname{Re}s>\sigma_0\}$ 上取 $\sigma_K=\min_{s\in K}\operatorname{Re}s>\sigma_0$。被积函数关于 $s$ 解析，且 $|\mathrm{e}^{-st}f(t)|\le M\mathrm{e}^{-(\sigma_K-\sigma_0)t}$，故积分在 $K$ 上一致收敛，从而 $F$ 在 $\operatorname{Re}s>\sigma_0$ 内解析。

    **第三步（极限）**：令 $\sigma=\operatorname{Re}s$，由第一步的估计，

    $$|F(s)|\le\int_0^{+\infty}\mathrm{e}^{-\sigma t}|f(t)|\,\mathrm{d}t\le\frac{M}{\sigma-\sigma_0}\to0\qquad(\sigma\to+\infty).$$

    **结论**：三条结论均成立。$\square$

## 2. 基本性质

本节把线性组合、位移、求导与积分运算化为像函数的代数运算；其中微分定理给出初值进入代数方程的机制。

!!! abstract "定理 2.1（基本性质）"
    设 $f,g$ 满足定理 1.1 的条件，增长指数分别为 $\sigma_f,\sigma_g$，$F(s)=\mathcal{L}[f](s)$、$G(s)=\mathcal{L}[g](s)$。下列等式在两边均有意义的区域内成立：
    - **线性性**：$\mathcal{L}[af+bg]=aF(s)+bG(s)$；
    - **第一位移定理**：对常数 $a$，$\mathcal{L}[\mathrm{e}^{at}f(t)]=F(s-a)$（当 $s-a$ 在 $F$ 的收敛域内）；
    - **微分定理**：若 $f$ 在 $t\ge0$ 上连续，$f',\dots,f^{(n)}$ 分段连续且均指数级增长，则 $\mathcal{L}[f^{(n)}]=s^nF(s)-s^{n-1}f(0)-\cdots-f^{(n-1)}(0)$；特别地 $\mathcal{L}[f']=sF(s)-f(0)$；
    - **积分定理**：$\mathcal{L}\left[\int_0^t f(\tau)\,\mathrm{d}\tau\right]=\dfrac{F(s)}{s}$；
    - **乘 $t$ 定理**：$\mathcal{L}[tf(t)]=-F'(s)$，更一般地 $\mathcal{L}[t^nf(t)]=(-1)^nF^{(n)}(s)$。

??? note "证明"
    **要证**：线性性 $\mathcal{L}[af+bg]=aF(s)+bG(s)$、第一位移定理 $\mathcal{L}[\mathrm{e}^{at}f(t)]=F(s-a)$、微分定理 $\mathcal{L}[f^{(n)}]=s^nF(s)-s^{n-1}f(0)-\cdots-f^{(n-1)}(0)$、积分定理 $\mathcal{L}\left[\int_0^t f(\tau)\,\mathrm{d}\tau\right]=F(s)/s$ 与乘 $t$ 定理 $\mathcal{L}[tf(t)]=-F'(s)$。

    **已知**：$f,g$ 分段连续且指数级增长，增长指数为 $\sigma_f,\sigma_g$；$F=\mathcal{L}[f]$ 与 $G=\mathcal{L}[g]$ 由定理 1.1 给出。

    **第一步（线性与位移）**：由积分的线性性，

    $$\mathcal{L}[af+bg]=\int_0^{+\infty}\mathrm{e}^{-st}\bigl(af(t)+bg(t)\bigr)\,\mathrm{d}t=aF(s)+bG(s).$$

    位移由合并指数得到：$\mathcal{L}[\mathrm{e}^{at}f(t)]=\int_0^{+\infty}\mathrm{e}^{-(s-a)t}f(t)\,\mathrm{d}t=F(s-a)$。

    **第二步（微分与积分）**：在微分定理的条件下，由分部积分与 $\mathrm{e}^{-st}f(t)\to0$（$t\to+\infty$，由 $\operatorname{Re}s>\sigma_f$ 保证），

    $$\mathcal{L}[f']=\int_0^{+\infty}\mathrm{e}^{-st}f'(t)\,\mathrm{d}t=\bigl[\mathrm{e}^{-st}f(t)\bigr]_0^{+\infty}+s\int_0^{+\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t=sF(s)-f(0).$$

    反复使用即得 $n$ 阶公式。对 $h(t)=\int_0^t f(\tau)\,\mathrm{d}\tau$ 用此式：$h'=f$、$h(0)=0$，故 $\mathcal{L}[h]=F(s)/s$。

    **第三步（乘 $t$）**：由定理 1.1，$F$ 在收敛域内解析。令 $\sigma=\operatorname{Re}s>\sigma_f$，则 $\int_0^{+\infty}t\mathrm{e}^{-(\sigma-\sigma_f)t}\,\mathrm{d}t<+\infty$，故可在积分号下对 $s$ 求导：

    $$F'(s)=\int_0^{+\infty}(-t)\mathrm{e}^{-st}f(t)\,\mathrm{d}t=-\mathcal{L}[tf(t)].$$

    逐次求导即得 $t^n$ 的公式。

    **结论**：五项性质均在所述条件下成立。$\square$

由定义直接算得（$a,\omega$ 为实常数）：

$$\mathcal{L}[1]=\frac1s,\quad \mathcal{L}[t]=\frac1{s^2},\quad \mathcal{L}[\mathrm{e}^{at}]=\frac1{s-a},\quad \mathcal{L}[\sin\omega t]=\frac{\omega}{s^2+\omega^2},\quad \mathcal{L}[\cos\omega t]=\frac{s}{s^2+\omega^2}.$$

其中除指数式要求 $\operatorname{Re}s>a$ 外，其余要求 $\operatorname{Re}s>0$；正弦与余弦式由 Euler 公式与线性性得到。

## 3. 反演公式

前两节由 $f$ 求 $F$；解方程的最后一步要从 $F$ 恢复 $f$，记 $\mathcal{L}^{-1}[F]=f$，这一过程称为**反演**（inversion）。一般反演是复平面上的 Bromwich 积分（Bromwich integral），有理像函数可用留数求和计算。

!!! abstract "反演公式（Bromwich 积分）"
    设 $f(t)$ 在 $t\ge0$ 上连续、分段光滑且指数级增长，增长指数为 $\sigma_0$，$F(s)=\mathcal{L}[f](s)$。则对 $t>0$ 与任意 $c>\sigma_0$，

    $$f(t)=\frac{1}{2\pi\mathrm{i}}\int_{c-\mathrm{i}\infty}^{c+\mathrm{i}\infty}\mathrm{e}^{st}F(s)\,\mathrm{d}s,$$

    右端积分沿直线 $\operatorname{Re}s=c$ 取主值（principal value）。本课程直接采用一般情形；下面证明有理像函数的留数形式。

!!! abstract "定理 3.1（有理像函数的反演）"
    设 $f$ 如上面的反演公式所示，$F(s)=\mathcal{L}[f](s)=P(s)/Q(s)$ 为有理函数，$P,Q$ 为多项式，$\deg Q>\deg P$，$Q$ 的不同零点为 $a_1,\dots,a_m$。则对 $t>0$ 与任意 $c>\max\{\sigma_0,\operatorname{Re}a_1,\dots,\operatorname{Re}a_m\}$，

    $$f(t)=\mathcal{L}^{-1}[F](t)=\sum_{k=1}^{m}\operatorname{Res}\bigl[\mathrm{e}^{st}F(s),a_k\bigr],$$

??? note "证明"
    **要证**：$t>0$ 时，$f(t)$ 等于 $\sum_{k=1}^{m}\operatorname{Res}[\mathrm{e}^{st}F(s),a_k]$。

    **已知**：$f$ 连续、分段光滑且指数级增长，$F=\mathcal{L}[f]=P/Q$，$\deg Q>\deg P$；$Q$ 的零点 $a_1,\dots,a_m$ 均满足 $\operatorname{Re}a_k<c$；反演公式见本节开头。

    **第一步（补围道）**：取 $R$ 充分大，使所有 $a_k$ 都在下述逆时针闭围道内部：竖直线段从 $c-\mathrm{i}R$ 到 $c+\mathrm{i}R$，再沿左半平面大圆弧从 $c+\mathrm{i}R$ 到 $c-\mathrm{i}R$；记该圆弧为 $C_R$。由留数定理，

    $$\int_{c-\mathrm{i}R}^{c+\mathrm{i}R}\mathrm{e}^{st}F(s)\,\mathrm{d}s+\int_{C_R}\mathrm{e}^{st}F(s)\,\mathrm{d}s=2\pi\mathrm{i}\sum_{k=1}^{m}\operatorname{Res}[\mathrm{e}^{st}F(s),a_k].$$

    **第二步（弧积分趋于零）**：因 $\deg Q>\deg P$，当 $|s|\to\infty$ 时 $F(s)\to0$。对 $t>0$，作旋转 $s=\mathrm{i}w$ 后左半平面大圆弧化为上半平面大圆弧，由 Jordan 引理（见[留数及其应用](residue.md)）得 $\int_{C_R}\mathrm{e}^{st}F(s)\,\mathrm{d}s\to0$。

    **第三步（取极限）**：令 $R\to+\infty$，竖直线段上的积分趋于反演公式右端的积分，故

    $$f(t)=\frac{1}{2\pi\mathrm{i}}\cdot2\pi\mathrm{i}\sum_{k=1}^{m}\operatorname{Res}[\mathrm{e}^{st}F(s),a_k]=\sum_{k=1}^{m}\operatorname{Res}[\mathrm{e}^{st}F(s),a_k].$$

    **结论**：有理像函数的反演化为诸极点处留数之和。$\square$

!!! example "例 3.1（部分分式与留数反演）"
    求 $\mathcal{L}^{-1}\left[\dfrac{1}{s(s+1)}\right]$ 与 $\mathcal{L}^{-1}\left[\dfrac{1}{s^2+1}\right]$。

??? note "解答"
    对第一式作部分分式分解（partial fraction decomposition）：

    $$\frac{1}{s(s+1)}=\frac1s-\frac{1}{s+1}.$$

    由常用变换 $\mathcal{L}[1]=1/s$、$\mathcal{L}[\mathrm{e}^{-t}]=1/(s+1)$ 与线性性，得 $f(t)=1-\mathrm{e}^{-t}$（$t\ge0$）。

    对第二式，$F(s)=1/(s^2+1)$ 的极点为 $s=\pm\mathrm{i}$，取 $c>0$ 则均在直线 $\operatorname{Re}s=c$ 的左侧。由定理 3.1，

    $$g(t)=\operatorname{Res}\left[\frac{\mathrm{e}^{st}}{s^2+1},\mathrm{i}\right]+\operatorname{Res}\left[\frac{\mathrm{e}^{st}}{s^2+1},-\mathrm{i}\right]=\frac{\mathrm{e}^{\mathrm{i}t}}{2\mathrm{i}}-\frac{\mathrm{e}^{-\mathrm{i}t}}{2\mathrm{i}}=\sin t.$$

    两式在 $t\ge0$ 上成立，并与第 2 节的常用变换一致。$\square$

## 4. 卷积定理

卷积把两个时域函数组合成一个函数；它把像函数的乘积反演为时域卷积，是处理乘积型像函数的工具。

!!! abstract "定义 4.1（卷积）"
    设 $f,g$ 在 $t\ge0$ 上分段连续。对 $t\ge0$，称

    $$(f*g)(t)=\int_0^t f(\tau)g(t-\tau)\,\mathrm{d}\tau$$

    为 $f$ 与 $g$ 的**卷积**（convolution）。

!!! abstract "定理 4.1（卷积定理）"
    设 $f,g$ 在 $t\ge0$ 上分段连续且指数级增长，增长指数分别为 $\sigma_f,\sigma_g$，$F=\mathcal{L}[f]$、$G=\mathcal{L}[g]$。则在 $\operatorname{Re}s>\max\{\sigma_f,\sigma_g\}$ 内，

    $$\mathcal{L}[f*g]=F(s)G(s).$$

??? note "证明"
    **要证**：在 $\operatorname{Re}s>\max\{\sigma_f,\sigma_g\}$ 内，$\mathcal{L}[f*g]=F(s)G(s)$。

    **已知**：$f,g$ 分段连续且 $|f(t)|\le M_f\mathrm{e}^{\sigma_f t}$、$|g(t)|\le M_g\mathrm{e}^{\sigma_g t}$。

    **第一步（写出二重积分）**：

    $$\mathcal{L}[f*g]=\int_0^{+\infty}\mathrm{e}^{-st}\left(\int_0^t f(\tau)g(t-\tau)\,\mathrm{d}\tau\right)\mathrm{d}t.$$

    **第二步（交换积分次序）**：令 $\sigma=\operatorname{Re}s>\max\{\sigma_f,\sigma_g\}$。因 $|f(\tau)g(t-\tau)|\le M_fM_g\mathrm{e}^{\max\{\sigma_f,\sigma_g\}t}$，

    $$\int_0^{+\infty}\mathrm{e}^{-\sigma t}\int_0^t|f(\tau)g(t-\tau)|\,\mathrm{d}\tau\,\mathrm{d}t\le M_fM_g\int_0^{+\infty}t\mathrm{e}^{-(\sigma-\max\{\sigma_f,\sigma_g\})t}\,\mathrm{d}t<+\infty,$$

    故二重积分绝对收敛，可交换积分次序，积分区域为 $0\le\tau<+\infty$、$\tau\le t<+\infty$：

    $$\mathcal{L}[f*g]=\int_0^{+\infty}f(\tau)\left(\int_\tau^{+\infty}\mathrm{e}^{-st}g(t-\tau)\,\mathrm{d}t\right)\mathrm{d}\tau.$$

    **第三步（内层代换）**：令 $u=t-\tau$，内层积分为

    $$\int_0^{+\infty}\mathrm{e}^{-s(u+\tau)}g(u)\,\mathrm{d}u=\mathrm{e}^{-s\tau}G(s).$$

    于是 $\mathcal{L}[f*g]=G(s)\int_0^{+\infty}\mathrm{e}^{-s\tau}f(\tau)\,\mathrm{d}\tau=F(s)G(s)$。

    **结论**：乘积 $F(s)G(s)$ 是卷积 $f*g$ 的 Laplace 变换。$\square$

因此，若 $F(s)=\mathcal{L}[f]$、$G(s)=\mathcal{L}[g]$，则 $F(s)G(s)$ 的反演可由卷积 $(f*g)(t)$ 求得。

## 5. 解初值问题

第 2 节的微分定理把初值带入像函数方程。本节把这一过程写成固定步骤，并用 RC 电路说明；对二阶方程，两个初始条件 $y(0)$、$y'(0)$ 会通过 $\mathcal{L}[y'']=s^2Y(s)-sy(0)-y'(0)$ 自动进入代数方程。

对常微分方程初值问题，步骤如下：

1. 对方程两边取 Laplace 变换，设 $Y(s)=\mathcal{L}[y](s)$，用定理 2.1 把 $y^{(k)}$ 换成含初值的代数式；
2. 代入初始条件，解出 $Y(s)$；
3. 用部分分式或定理 3.1 的留数公式反演，得到 $y(t)$，再代回方程与初值验证。

!!! example "例 5.1（RC 电路）"
    电阻 $R$ 与电容 $C$ 串联的 RC 电路在 $t=0$ 接入恒定电压 $E_0$，初始电荷 $q(0)=0$。由基尔霍夫电压定律（Kirchhoff's voltage law），$R q'(t)+\dfrac{q(t)}{C}=E_0$（$t\ge0$），求电荷 $q(t)$ 与电流 $i(t)=q'(t)$。

??? note "解答"
    令 $Q(s)=\mathcal{L}[q](s)$。由 $q(0)=0$ 与微分定理，$\mathcal{L}[q']=sQ(s)$。对方程取变换得

    $$R sQ(s)+\frac{Q(s)}{C}=\frac{E_0}{s},$$

    故

    $$Q(s)=\frac{E_0}{s(Rs+1/C)}=CE_0\left(\frac1s-\frac{1}{s+1/(RC)}\right).$$

    由常用变换与线性性，

    $$q(t)=CE_0\left(1-\mathrm{e}^{-t/(RC)}\right),\qquad i(t)=q'(t)=\frac{E_0}{R}\mathrm{e}^{-t/(RC)}\qquad(t\ge0).$$

    代回方程：$R\cdot\dfrac{E_0}{R}\mathrm{e}^{-t/(RC)}+\dfrac{CE_0}{C}\left(1-\mathrm{e}^{-t/(RC)}\right)=E_0$，且 $q(0)=0$。当 $t\to\infty$ 时 $q\to CE_0$、$i\to0$，电容充满，符合物理预期。$\square$

## 习题

1. 求 $\mathcal{L}[\sinh at]$、$\mathcal{L}[\cosh at]$（$a$ 为实常数）与 $\mathcal{L}^{-1}\left[\dfrac{1}{(s+1)(s+2)}\right]$。
2. 用 Laplace 变换解初值问题 $y''+y=0$，$y(0)=1$，$y'(0)=0$，并说明两个初始条件如何进入变换后的方程。

??? note "习题答案"
    **1.** $\sinh at=\dfrac{\mathrm{e}^{at}-\mathrm{e}^{-at}}{2}$，故 $\mathcal{L}[\sinh at]=\dfrac{a}{s^2-a^2}$（$\operatorname{Re}s>|a|$）；同理 $\mathcal{L}[\cosh at]=\dfrac{s}{s^2-a^2}$。又 $\dfrac{1}{(s+1)(s+2)}=\dfrac{1}{s+1}-\dfrac{1}{s+2}$，故逆变换为 $\mathrm{e}^{-t}-\mathrm{e}^{-2t}$（$t\ge0$）。

    **2.** 设 $Y(s)=\mathcal{L}[y](s)$，则 $\mathcal{L}[y'']=s^2Y(s)-sy(0)-y'(0)=s^2Y(s)-s$。代入方程得 $(s^2+1)Y(s)=s$，即 $Y(s)=\dfrac{s}{s^2+1}$，反演得 $y(t)=\cos t$（$t\ge0$）。两个初始条件由微分公式中的 $-sy(0)-y'(0)$ 自动进入，无需另行确定常数。

## 相关页面

- 先修：[复积分与 Cauchy 定理](integration.md)与[留数及其应用](residue.md)：围道积分与留数计算为反演公式提供工具。
- 后续：[积分变换方法与 Green 函数](integral-transform.md)与[数学物理方程与定解问题](pde-modeling.md)：把 Laplace 变换用于半无界区域的初边值问题。
- 对照：[分离变量法](separation.md)与[特殊函数](special-functions.md)：有界区域用本征函数展开，无界区域用积分变换。
