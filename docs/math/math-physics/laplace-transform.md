# 拉普拉斯变换

拉普拉斯变换把定义在 $t\ge0$ 上的函数 $f(t)$ 映为复变量 $s$ 的函数 $F(s)=\int_0^{\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t$。它把微分运算变成乘以 $s$、把积分运算变成除以 $s$，从而把常微分方程的初值问题化为代数方程。本页介绍变换的定义与存在条件、基本运算法则、反演公式与卷积定理，并以 ODE 与电路为例展示其应用。

!!! tip "前置与后续"
    前置：[复积分与 Cauchy 定理](integration.md)、[留数及其应用](residue.md)中的留数计算与反演思想。后续：[积分变换方法与 Green 函数](integral-transform.md)、[数学物理方程与定解问题](pde-modeling.md)；与 Fourier 变换的关系见[分离变量法](separation.md)。

## 1. 定义与存在性

!!! abstract "定义 1.1（Laplace 变换）"
    设 $f(t)$ 在 $t\ge0$ 上有定义且在每个有限区间上分段连续。若积分
    
    $$F(s)=\int_0^{+\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t$$
    
    对某个复数 $s$ 收敛，则称 $F(s)$ 为 $f(t)$ 的**拉普拉斯变换**（Laplace transform），记作 $F(s)=\mathcal{L}[f](s)$，$f(t)$ 称为**原函数**（original function），$F(s)$ 称为**像函数**（image function）。

若存在常数 $M>0$ 与 $\sigma_0$，使对一切 $t\ge0$ 有 $|f(t)|\le M\mathrm{e}^{\sigma_0 t}$，则称 $f$ 是**指数级增长**的（exponential order $\sigma_0$）。工程中常见的函数都满足这一条件。

!!! abstract "定理 1.1（存在定理）"
    若 $f(t)$ 在 $t\ge0$ 上分段连续且是指数级增长的，增长阶为 $\sigma_0$，则它的 Laplace 变换 $F(s)$ 在右半平面 $\operatorname{Re}s>\sigma_0$ 内存在且解析；并且当 $\operatorname{Re}s\to+\infty$ 时 $F(s)\to0$。

??? note "证明"
    **要证**：当 $\operatorname{Re}s=\sigma>\sigma_0$ 时积分 $\int_0^{+\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t$ 绝对收敛，$F$ 在 $\operatorname{Re}s>\sigma_0$ 内解析，且 $\operatorname{Re}s\to+\infty$ 时 $F(s)\to0$。
    
    对 $\operatorname{Re}s=\sigma>\sigma_0$，有
    
    $$\int_0^{+\infty}|\mathrm{e}^{-st}f(t)|\,\mathrm{d}t\le M\int_0^{+\infty}\mathrm{e}^{-(\sigma-\sigma_0)t}\,\mathrm{d}t=\frac{M}{\sigma-\sigma_0}<+\infty,$$
    
    故积分绝对收敛。解析性可由含参变量积分的解析性定理得到：对 $s$ 在紧集上一致收敛，且被积函数关于 $s$ 解析，故 $F$ 在 $\operatorname{Re}s>\sigma_0$ 内解析。当 $\sigma\to+\infty$ 时，上述估计给出 $|F(s)|\le M/(\sigma-\sigma_0)\to0$。$\square$

!!! example "例 1.1"
    求 $\mathcal{L}[1]$、$\mathcal{L}[t]$、$\mathcal{L}[\mathrm{e}^{at}]$、$\mathcal{L}[\sin\omega t]$ 与 $\mathcal{L}[\cos\omega t]$。

??? note "解答"
    直接积分：
    
    $$\mathcal{L}[1]=\int_0^{+\infty}\mathrm{e}^{-st}\,\mathrm{d}t=\frac1s\qquad(\operatorname{Re}s>0),$$
    
    $$\mathcal{L}[t]=\int_0^{+\infty}t\mathrm{e}^{-st}\,\mathrm{d}t=\frac{1}{s^2}\qquad(\operatorname{Re}s>0),$$
    
    $$\mathcal{L}[\mathrm{e}^{at}]=\int_0^{+\infty}\mathrm{e}^{-(s-a)t}\,\mathrm{d}t=\frac{1}{s-a}\qquad(\operatorname{Re}s>\operatorname{Re}a).$$
    
    由 Euler 公式 $\sin\omega t=\dfrac{\mathrm{e}^{\mathrm{i}\omega t}-\mathrm{e}^{-\mathrm{i}\omega t}}{2\mathrm{i}}$，利用上式和线性性得
    
    $$\mathcal{L}[\sin\omega t]=\frac{\omega}{s^2+\omega^2},\qquad \mathcal{L}[\cos\omega t]=\frac{s}{s^2+\omega^2}\qquad(\operatorname{Re}s>0).$$

## 2. 基本运算法则

!!! abstract "定理 2.1（线性、相似与位移）"
    设 $\mathcal{L}[f]=F(s)$，$\mathcal{L}[g]=G(s)$，则：
    - **线性性**：$\mathcal{L}[af+bg]=aF(s)+bG(s)$；
    - **相似性**：对 $a>0$，$\mathcal{L}[f(at)]=\dfrac1aF\left(\dfrac{s}{a}\right)$；
    - **第一位移定理**：$\mathcal{L}[\mathrm{e}^{at}f(t)]=F(s-a)$；
    - **第二位移定理**：$\mathcal{L}[f(t-t_0)H(t-t_0)]=\mathrm{e}^{-st_0}F(s)$，其中 $H$ 为 Heaviside 阶跃函数。

??? note "证明"
    **要证**：四条等式同时成立——线性性 $\mathcal{L}[af+bg]=aF(s)+bG(s)$、相似性 $\mathcal{L}[f(at)]=\frac1aF\left(\frac{s}{a}\right)$（$a>0$）、第一位移定理 $\mathcal{L}[\mathrm{e}^{at}f(t)]=F(s-a)$、第二位移定理 $\mathcal{L}[f(t-t_0)H(t-t_0)]=\mathrm{e}^{-st_0}F(s)$。
    
    线性性由积分的线性性直接得到。相似性作代换 $\tau=at$：
    
    $$\mathcal{L}[f(at)]=\int_0^{+\infty}\mathrm{e}^{-st}f(at)\,\mathrm{d}t=\frac1a\int_0^{+\infty}\mathrm{e}^{-(s/a)\tau}f(\tau)\,\mathrm{d}\tau=\frac1aF\left(\frac{s}{a}\right).$$
    
    第一位移定理只需把 $\mathrm{e}^{-st}\mathrm{e}^{at}$ 合并为 $\mathrm{e}^{-(s-a)t}$。第二位移定理作代换 $\tau=t-t_0$，并注意 $t<t_0$ 时被积函数为零：
    
    $$\int_{t_0}^{+\infty}\mathrm{e}^{-st}f(t-t_0)\,\mathrm{d}t=\int_0^{+\infty}\mathrm{e}^{-s(\tau+t_0)}f(\tau)\,\mathrm{d}\tau=\mathrm{e}^{-st_0}F(s).$$
    
    $\square$

!!! abstract "定理 2.2（微分与积分性质）"
    设 $\mathcal{L}[f]=F(s)$，且 $f$ 满足存在定理的条件，则：
    - **微分定理**：$\mathcal{L}[f']=sF(s)-f(0)$；一般地，$\mathcal{L}[f^{(n)}]=s^nF(s)-s^{n-1}f(0)-\cdots-f^{(n-1)}(0)$；
    - **积分定理**：$\mathcal{L}\left[\int_0^t f(\tau)\,\mathrm{d}\tau\right]=\dfrac{F(s)}{s}$；
    - **乘 $t$ 定理**：$\mathcal{L}[tf(t)]=-F'(s)$；一般地 $\mathcal{L}[t^nf(t)]=(-1)^nF^{(n)}(s)$；
    - **除 $t$ 定理**：$\mathcal{L}\left[\dfrac{f(t)}{t}\right]=\int_s^{+\infty}F(\sigma)\,\mathrm{d}\sigma$（需右端积分收敛）。

??? note "证明"
    **要证**：微分定理 $\mathcal{L}[f']=sF(s)-f(0)$（高阶公式由反复使用得到）、积分定理 $\mathcal{L}\left[\int_0^t f(\tau)\,\mathrm{d}\tau\right]=\dfrac{F(s)}{s}$、乘 $t$ 定理 $\mathcal{L}[tf(t)]=-F'(s)$（及 $\mathcal{L}[t^nf(t)]=(-1)^nF^{(n)}(s)$）、除 $t$ 定理 $\mathcal{L}\left[\dfrac{f(t)}{t}\right]=\int_s^{+\infty}F(\sigma)\,\mathrm{d}\sigma$。
    
    微分定理由分部积分得到：
    
    $$\mathcal{L}[f']=\int_0^{+\infty}\mathrm{e}^{-st}f'(t)\,\mathrm{d}t=\left[\mathrm{e}^{-st}f(t)\right]_0^{+\infty}+s\int_0^{+\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t=sF(s)-f(0),$$
    
    其中 $\mathrm{e}^{-st}f(t)\to0$（$t\to+\infty$）由指数级增长条件保证。对 $f^{(n)}$ 反复使用这一公式，即得 $\mathcal{L}[f^{(n)}]=s^nF(s)-s^{n-1}f(0)-\cdots-f^{(n-1)}(0)$。
    
    积分定理可对 $g(t)=\int_0^t f(\tau)\,\mathrm{d}\tau$ 应用微分定理：$\mathcal{L}[g']=s\mathcal{L}[g]-g(0)$，而 $g'=f$、$g(0)=0$，故 $\mathcal{L}[g]=F(s)/s$。
    
    乘 $t$ 定理来自在积分号下对 $s$ 求导：
    
    $$F'(s)=\frac{\mathrm{d}}{\mathrm{d}s}\int_0^{+\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t=\int_0^{+\infty}(-t)\mathrm{e}^{-st}f(t)\,\mathrm{d}t=-\mathcal{L}[tf(t)].$$
    
    除 $t$ 定理可对 $\int_s^{+\infty}F(\sigma)\,\mathrm{d}\sigma$ 求导后交换积分次序验证：其导数等于 $-F(s)$，再由 $f(t)/t$ 的变换在 $s\to+\infty$ 时趋于零确定常数。$\square$

!!! example "例 2.1"
    利用基本性质求 $\mathcal{L}[t^2]$、$\mathcal{L}[\mathrm{e}^{-2t}\cos3t]$ 与 $\mathcal{L}[t\sin t]$。

??? note "解答"
    由 $\mathcal{L}[t]=1/s^2$ 与乘 $t$ 定理，$\mathcal{L}[t^2]=(-1)^2\dfrac{\mathrm{d}^2}{\mathrm{d}s^2}\dfrac1s=\dfrac{2}{s^3}$。
    
    由 $\mathcal{L}[\cos3t]=\dfrac{s}{s^2+9}$ 与第一位移定理，$\mathcal{L}[\mathrm{e}^{-2t}\cos3t]=\dfrac{s+2}{(s+2)^2+9}$。
    
    由 $\mathcal{L}[\sin t]=\dfrac{1}{s^2+1}$ 与乘 $t$ 定理，
    
    $$\mathcal{L}[t\sin t]=-\frac{\mathrm{d}}{\mathrm{d}s}\frac{1}{s^2+1}=\frac{2s}{(s^2+1)^2}.$$

## 3. 反演公式

!!! abstract "定理 3.1（Laplace 反演公式）"
    设 $F(s)$ 在 $\operatorname{Re}s>\sigma_0$ 内解析，且 $\lim_{\operatorname{Re}s\to+\infty}F(s)=0$。若 $f(t)$ 连续、分段光滑且是指数级增长的，$\mathcal{L}[f]=F$，则对 $t>0$ 有
    
    $$f(t)=\frac{1}{2\pi\mathrm{i}}\int_{c-\mathrm{i}\infty}^{c+\mathrm{i}\infty}\mathrm{e}^{st}F(s)\,\mathrm{d}s,$$
    
    其中 $c>\sigma_0$ 是任意实数，积分沿竖直直线 $\operatorname{Re}s=c$ 取主值。

??? note "推导"
    **目标**：由像函数 $F(s)$ 反演原函数，得到 $f(t)=\dfrac{1}{2\pi\mathrm{i}}\int_{c-\mathrm{i}\infty}^{c+\mathrm{i}\infty}\mathrm{e}^{st}F(s)\,\mathrm{d}s$（$c>\sigma_0$）。
    
    令 $s=c+\mathrm{i}\omega$，则
    
    $$f(t)=\frac{1}{2\pi\mathrm{i}}\int_{-\infty}^{+\infty}\mathrm{e}^{(c+\mathrm{i}\omega)t}F(c+\mathrm{i}\omega)\,\mathrm{i}\,\mathrm{d}\omega=\mathrm{e}^{ct}\cdot\frac{1}{2\pi}\int_{-\infty}^{+\infty}\mathrm{e}^{\mathrm{i}\omega t}F(c+\mathrm{i}\omega)\,\mathrm{d}\omega.$$
    
    记 $G(\omega)=F(c+\mathrm{i}\omega)$，则 $\mathrm{e}^{ct}f(t)$ 是 $G(\omega)$ 的 Fourier 逆变换。由 Fourier 积分定理，
    
    $$f(t)=\mathrm{e}^{ct}\cdot\frac{1}{2\pi}\int_{-\infty}^{+\infty}G(\omega)\mathrm{e}^{\mathrm{i}\omega t}\,\mathrm{d}\omega=\frac{1}{2\pi\mathrm{i}}\int_{c-\mathrm{i}\infty}^{c+\mathrm{i}\infty}\mathrm{e}^{st}F(s)\,\mathrm{d}s,$$
    
    即反演公式成立。$\square$

反演公式的积分通常不易直接计算，但若 $F(s)$ 是有理函数或只有有限个极点，可以用留数定理计算：对 $t>0$，把积分路径向右补成大圆弧，则

$$f(t)=\sum_{k}\operatorname{Res}\left[\mathrm{e}^{st}F(s),a_k\right],$$

其中 $a_k$ 是 $F$ 的全部有限极点，求和按各极点的留数计算。这与[留数及其应用](residue.md)中的方法完全一致。

!!! example "例 3.1"
    求 $F(s)=\dfrac{1}{s(s+1)}$ 与 $G(s)=\dfrac{1}{s^2+1}$ 的逆变换。

??? note "解答"
    对 $F(s)$ 作部分分式分解：$\dfrac{1}{s(s+1)}=\dfrac1s-\dfrac1{s+1}$。由 $\mathcal{L}[1]=1/s$ 与 $\mathcal{L}[\mathrm{e}^{-t}]=1/(s+1)$，得 $f(t)=1-\mathrm{e}^{-t}$。
    
    对 $G(s)$，由例 1.1 的公式直接得 $g(t)=\sin t$。若用留数法：$G$ 的极点为 $s=\pm\mathrm{i}$，
    
    $$g(t)=\operatorname{Res}\left[\frac{\mathrm{e}^{st}}{s^2+1},\mathrm{i}\right]+\operatorname{Res}\left[\frac{\mathrm{e}^{st}}{s^2+1},-\mathrm{i}\right]=\frac{\mathrm{e}^{\mathrm{i}t}}{2\mathrm{i}}-\frac{\mathrm{e}^{-\mathrm{i}t}}{2\mathrm{i}}=\sin t.$$

## 4. 卷积定理

!!! abstract "定义 4.1（卷积）"
    设 $f,g$ 在 $t\ge0$ 上有定义，称
    
    $$(f*g)(t)=\int_0^t f(\tau)g(t-\tau)\,\mathrm{d}\tau$$
    
    为 $f$ 与 $g$ 的**卷积**（convolution）。卷积满足交换律、结合律与对加法的分配律。

!!! abstract "定理 4.2（卷积定理）"
    设 $\mathcal{L}[f]=F(s)$，$\mathcal{L}[g]=G(s)$，则
    
    $$\mathcal{L}[f*g]=F(s)G(s).$$
    
    反之，$\mathcal{L}^{-1}[F(s)G(s)]=(f*g)(t)$。

??? note "证明"
    **要证**：$\mathcal{L}[f*g]=F(s)G(s)$，从而反演给出 $\mathcal{L}^{-1}[F(s)G(s)]=(f*g)(t)$。
    
    按定义写出
    
    $$\mathcal{L}[f*g]=\int_0^{+\infty}\mathrm{e}^{-st}\left(\int_0^t f(\tau)g(t-\tau)\,\mathrm{d}\tau\right)\mathrm{d}t.$$
    
    交换积分次序（绝对收敛保证），把 $t$ 的积分区间写成 $0\le\tau<+\infty$、$\tau\le t<+\infty$：
    
    $$\mathcal{L}[f*g]=\int_0^{+\infty}f(\tau)\left(\int_\tau^{+\infty}\mathrm{e}^{-st}g(t-\tau)\,\mathrm{d}t\right)\mathrm{d}\tau.$$
    
    对内层积分作代换 $u=t-\tau$，得
    
    $$\int_0^{+\infty}\mathrm{e}^{-s(u+\tau)}g(u)\,\mathrm{d}u=\mathrm{e}^{-s\tau}G(s).$$
    
    于是 $\mathcal{L}[f*g]=G(s)\int_0^{+\infty}\mathrm{e}^{-s\tau}f(\tau)\,\mathrm{d}\tau=F(s)G(s)$。$\square$

!!! example "例 4.1"
    利用卷积定理求 $\mathcal{L}^{-1}\left[\dfrac{1}{s(s^2+1)}\right]$。

??? note "解答"
    把像函数写成 $\dfrac1s\cdot\dfrac{1}{s^2+1}$，前者是 $1$ 的变换，后者是 $\sin t$ 的变换。由卷积定理，
    
    $$\mathcal{L}^{-1}\left[\frac{1}{s(s^2+1)}\right]=1*\sin t=\int_0^t\sin\tau\,\mathrm{d}\tau=1-\cos t.$$
    
    这一结果也可由部分分式 $\dfrac1{s(s^2+1)}=\dfrac1s-\dfrac{s}{s^2+1}$ 得到，两种方法一致。

## 5. 在 ODE 与电路中的应用

用 Laplace 变换解常微分方程初值问题的步骤是：对方程两边取变换，利用微分定理把导数换成 $s$ 的代数式，初始条件自动进入方程；解出像函数 $Y(s)$；再作反演得到 $y(t)$。

考虑二阶方程

$$y''+y=0,\qquad y(0)=1,\ y'(0)=0.$$

两边取 Laplace 变换，设 $\mathcal{L}[y]=Y(s)$，由微分定理

$$s^2Y(s)-sy(0)-y'(0)+Y(s)=0,$$

代入初值得 $(s^2+1)Y(s)=s$，即 $Y(s)=\dfrac{s}{s^2+1}$。由例 1.1 的反演，$y(t)=\cos t$。两个初始条件在取变换时已自动进入方程，无需像待定系数法那样另行确定常数。

对 **RC 电路**，设电容电荷为 $q(t)$，电阻为 $R$，电容为 $C$，外加电压为常数 $E_0$。基尔霍夫电压定律给出

$$Rq'(t)+\frac{1}{C}q(t)=E_0,\qquad q(0)=0.$$

取变换得 $\left(Rs+\dfrac1C\right)Q(s)=\dfrac{E_0}{s}$，故

$$Q(s)=\frac{E_0}{s(Rs+1/C)}=CE_0\left(\frac1s-\frac{1}{s+1/(RC)}\right),$$

反演得 $q(t)=CE_0\left(1-\mathrm{e}^{-t/(RC)}\right)$，电流 $i(t)=q'(t)=\dfrac{E_0}{R}\mathrm{e}^{-t/(RC)}$。结果与直接求解一阶线性方程一致，但变换法把微分方程变成了代数运算。

## 习题

1. 求 $\mathcal{L}[\sinh at]$ 与 $\mathcal{L}[\cosh at]$。
2. 利用乘 $t$ 定理求 $\mathcal{L}[t\mathrm{e}^{at}]$。
3. 求 $\mathcal{L}^{-1}\left[\dfrac{1}{(s+1)(s+2)}\right]$。
4. 用 Laplace 变换解初值问题 $y'+2y=\mathrm{e}^{-t}$，$y(0)=1$。

??? note "习题答案"
    **1.** $\sinh at=\dfrac{\mathrm{e}^{at}-\mathrm{e}^{-at}}{2}$，故 $\mathcal{L}[\sinh at]=\dfrac12\left(\dfrac{1}{s-a}-\dfrac{1}{s+a}\right)=\dfrac{a}{s^2-a^2}$；同理 $\mathcal{L}[\cosh at]=\dfrac{s}{s^2-a^2}$。
    
    **2.** $\mathcal{L}[t\mathrm{e}^{at}]=-\dfrac{\mathrm{d}}{\mathrm{d}s}\dfrac{1}{s-a}=\dfrac{1}{(s-a)^2}$。
    
    **3.** $\dfrac{1}{(s+1)(s+2)}=\dfrac{1}{s+1}-\dfrac{1}{s+2}$，故逆变换为 $\mathrm{e}^{-t}-\mathrm{e}^{-2t}$。
    
    **4.** 取变换得 $sY(s)-y(0)+2Y(s)=\dfrac{1}{s+1}$，即 $(s+2)Y(s)=1+\dfrac{1}{s+1}=\dfrac{s+2}{s+1}$，故 $Y(s)=\dfrac{1}{s+1}$，$y(t)=\mathrm{e}^{-t}$。

## 相关页面

- 先修：[复积分与 Cauchy 定理](integration.md)、[留数及其应用](residue.md)
- 后续：[积分变换方法与 Green 函数](integral-transform.md)、[数学物理方程与定解问题](pde-modeling.md)
- 应用：[分离变量法](separation.md)、[特殊函数](special-functions.md)

## 教材出处

教材：*数学物理方法*（严镇军，中国科学技术大学出版社），第 7 章“拉普拉斯变换”，PDF p.241–280。