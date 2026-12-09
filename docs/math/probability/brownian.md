# Brown 运动

Brown 运动（又称 Wiener 过程）是连续时间、连续状态的随机过程，也是随机分析的核心对象。本页给出它的公理化定义与 Gauss 刻画，讨论样本轨道的性质、反射原理与首达时间，并介绍其 Markov 性、鞅性与随机积分初步。

!!! tip "前置与后续"
    前置：[随机过程引论](basics.md)的独立增量与 Gauss 过程；[平稳过程](stationary.md)的相关函数与谱密度。后续：[鞅过程](martingale.md)以 Brown 运动为主要例子；[连续时间 Markov 链与生灭过程](continuous-markov.md)提供离散状态的对照。

## 1. 定义与基本性质

!!! abstract "定义 1.1（Brown 运动）"
    随机过程 $\{W(t),t\ge0\}$ 称为**Brown 运动**（Brownian motion），若
    
    (i) $W(0)=0$；
    
    (ii) 有平稳独立增量：对 $0\le t_1<\dots<t_n$，增量 $W(t_2)-W(t_1),\dots,W(t_n)-W(t_{n-1})$ 相互独立，且分布只依赖区间长度；
    
    (iii) 对每个 $t>0$，$W(t)\sim N(0,c^2t)$。
    
    当 $c=1$ 时称为**标准 Brown 运动**。对一般的 $c$，$\{W(t)/c\}$ 是标准 Brown 运动，故通常只讨论 $c=1$。

!!! abstract "定理 1.1（Gauss 刻画）"
    随机过程 $\{W(t),t\ge0\}$ 是标准 Brown 运动，当且仅当它是 Gauss 过程，且
    
    $$\mathbb{E}W(t)=0,\qquad \operatorname{Cov}(W(s),W(t))=\min(s,t).$$

??? note "证明"
    **要证**：$\{W(t)\}$ 是标准 Brown 运动当且仅当它是 Gauss 过程、$\mathbb{E}W(t)=0$ 且 $\operatorname{Cov}(W(s),W(t))=\min(s,t)$。
    
    必要性：由独立增量性，任意有限维向量 $(W(t_1),\dots,W(t_n))$ 是独立正态增量（加上 $W(t_1)$）的线性变换，故服从多元正态分布。对 $s\le t$，$W(t)=W(s)+[W(t)-W(s)]$，后一项与 $W(s)$ 独立、均值为 $0$，故 $\operatorname{Cov}(W(s),W(t))=\operatorname{Var}W(s)=s$。
    
    充分性：若 $W$ 是零均值 Gauss 过程且协方差为 $\min(s,t)$，则 $W(t)\sim N(0,t)$。对 $t_1<\dots<t_n$，增量 $\Delta_i=W(t_i)-W(t_{i-1})$ 是联合正态的；当 $i<j$ 时
    
    $$\operatorname{Cov}(\Delta_i,\Delta_j)=\min(t_i,t_j)-\min(t_{i-1},t_j)-\min(t_i,t_{j-1})+\min(t_{i-1},t_{j-1})=0,$$
    
    故各增量两两不相关。联合正态下不相关即独立，且 $\Delta_i\sim N(0,t_i-t_{i-1})$，分布只依赖区间长度，故 $W$ 为 Brown 运动。$\square$

Brown 运动有两条引人注目的轨道性质：几乎每条样本轨道连续，但几乎处处不可微。后者的直观理由是 $W(t+\Delta t)-W(t)\sim N(0,\Delta t)$，其差商的标准差为 $1/\sqrt{\Delta t}\to\infty$，因此不存在有限的瞬时速度。这一性质的定量形式如下。

!!! abstract "命题 1.1（样本轨道的不可微性）"
    设 $\{W(t),t\ge0\}$ 是标准 Brown 运动，$t\ge0$ 固定。则对任意 $M>0$，当 $\Delta t\downarrow0$ 时
    
    $$\Pr\Big\{\Big|\frac{W(t+\Delta t)-W(t)}{\Delta t}\Big|\le M\Big\}\to0,$$
    
    即 $W$ 在 $t$ 处存在有限导数的概率为 $0$；对每个固定时刻 $t$ 都如此，故样本轨道处处不可微。

??? note "推导（不可微性）"
    **目标**：证明 $\Delta t\downarrow0$ 时 $\Pr\big\{\big|\frac{W(t+\Delta t)-W(t)}{\Delta t}\big|\le M\big\}\to0$，从而 $W$ 在 $t$ 处没有有限导数。
    
    对任意 $M>0$，
    
    $$\Pr\Big\{\Big|\frac{W(t+\Delta t)-W(t)}{\Delta t}\Big|\le M\Big\}=\Pr\{|Z|\le M\sqrt{\Delta t}\}\to0\qquad(\Delta t\to0),$$
    
    其中 $Z\sim N(0,1)$。故差商在任一时刻有限的概率为 $0$，即轨道几乎处处没有导数。$\square$

## 2. 样本轨道与有限维分布

!!! abstract "定理 2.1（有限维密度）"
    设 $W$ 为标准 Brown 运动，$0<t_1<\dots<t_n$。记 $f_t(x)=\frac{1}{\sqrt{2\pi t}}e^{-x^2/(2t)}$，则 $(W(t_1),\dots,W(t_n))$ 的联合密度为
    
    $$f_{t_1,\dots,t_n}(x_1,\dots,x_n)=f_{t_1}(x_1)f_{t_2-t_1}(x_2-x_1)\cdots f_{t_n-t_{n-1}}(x_n-x_{n-1}).$$

??? note "证明"
    **要证**：$(W(t_1),\dots,W(t_n))$ 的联合密度为 $f_{t_1}(x_1)f_{t_2-t_1}(x_2-x_1)\cdots f_{t_n-t_{n-1}}(x_n-x_{n-1})$，其中 $f_t(x)=\frac{1}{\sqrt{2\pi t}}e^{-x^2/(2t)}$。
    
    对 $n$ 归纳。$n=2$ 时，给定 $W(t_1)=x_1$，由独立增量性 $W(t_2)-W(t_1)\sim N(0,t_2-t_1)$，故条件密度为 $f_{t_2-t_1}(x_2-x_1)$，乘以边缘密度 $f_{t_1}(x_1)$ 即得 $f_{t_1,t_2}(x_1,x_2)=f_{t_1}(x_1)f_{t_2-t_1}(x_2-x_1)$。
    
    设结论对 $n$ 成立。给定 $W(t_n)=x_n$ 后，$W(t_{n+1})-W(t_n)$ 与 $(W(t_1),\dots,W(t_n))$ 独立，条件密度仍为 $f_{t_{n+1}-t_n}(x_{n+1}-x_n)$。
    
    再乘以前 $n$ 维联合密度并归纳，即得 $f_{t_1,\dots,t_{n+1}}=f_{t_1}(x_1)\cdots f_{t_{n+1}-t_n}(x_{n+1}-x_n)$。$\square$

由定理 2.1 可求给定终点的条件分布。设 $s<t$，在 $W(t)=B$ 下，

$$W(s)\mid W(t)=B\sim N\Big(\frac stB,\ \frac{s(t-s)}{t}\Big).$$

条件均值是端点值的线性内插，条件方差只依赖 $s,t$ 而不依赖 $B$。若令 $s/t=\alpha$，则方差为 $\alpha(1-\alpha)t$，在中间时刻最大。

!!! abstract "定义 2.1（Brown 桥）"
    设 $\{W(t),0\le t\le1\}$ 为标准 Brown 运动，令
    
    $$B(t)=W(t)-tW(1),\qquad0\le t\le1,$$
    
    则称 $\{B(t)\}$ 为**Brown 桥**（Brownian bridge）。它满足 $B(0)=B(1)=0$，且 $\mathbb{E}B(t)=0$、$\operatorname{Cov}(B(s),B(t))=s(1-t)$（$s\le t$）。

Brown 桥就是“给定两端为零”的 Brown 运动，在统计中有重要应用：经验分布函数的极限过程正是 Brown 桥。它也是 Gauss 过程，因而由均值与协方差完全确定。

## 3. 反射原理与首次击中时间

!!! abstract "定义 3.1（首达时间）"
    设 $\{W(t),t\ge0\}$ 为标准 Brown 运动，$a\in\mathbb{R}$。称
    
    $$T_a=\inf\{t\ge0:W(t)=a\}$$
    
    为首次击中 $a$ 的**首达时间**（first hitting time），约定若集合为空则 $T_a=\infty$。

!!! abstract "定理 3.1（反射原理）"
    对 $a>0$ 与 $t>0$，
    
    $$\Pr\{T_a\le t\}=2\Pr\{W(t)\ge a\}=\sqrt{\frac{2}{\pi}}\int_{a/\sqrt t}^{\infty}e^{-y^2/2}\,dy.$$
    
    因而 $T_a$ 的密度为 $f_{T_a}(t)=\frac{a}{\sqrt{2\pi t^3}}e^{-a^2/(2t)}$，且 $\mathbb{E}T_a=\infty$。

??? note "证明"
    **要证**：$\Pr\{T_a\le t\}=2\Pr\{W(t)\ge a\}=\sqrt{\frac{2}{\pi}}\int_{a/\sqrt t}^{\infty}e^{-y^2/2}dy$，并由对 $t$ 求导得 $f_{T_a}(t)=\frac{a}{\sqrt{2\pi t^3}}e^{-a^2/(2t)}$。
    
    事件 $\{T_a\le t\}$ 表示在 $[0,t]$ 内某时刻首次到达 $a$。把轨道在 $T_a$ 之后关于水平线 $y=a$ 反射，得到一条新的 Brown 运动 $\widetilde W$：当 $t\ge T_a$ 时 $\widetilde W(t)=2a-W(t)$。由对称性，给定 $T_a\le t$ 时 $W(t)\ge a$ 与 $W(t)\le a$ 等可能，故
    
    $$\Pr\{W(t)\ge a\}=\Pr\{W(t)\ge a\mid T_a\le t\}\Pr\{T_a\le t\}+0=\frac12\Pr\{T_a\le t\}.$$
    
    即 $\Pr\{T_a\le t\}=2\Pr\{W(t)\ge a\}$。对 $t$ 求导得密度；再由 $\mathbb{E}T_a=\int_0^\infty\Pr\{T_a>t\}dt$ 及尾部估计可得 $\mathbb{E}T_a=\infty$。$\square$

由 $\{T_a\le t\}=\{\max_{0\le s\le t}W(s)\ge a\}$，反射原理立即给出最大值分布：

$$\Pr\Big\{\max_{0\le s\le t}W(s)\ge a\Big\}=2\Pr\{W(t)\ge a\}=\sqrt{\frac{2}{\pi}}\int_{a/\sqrt t}^{\infty}e^{-y^2/2}dy.$$

因此 $\max_{0\le s\le t}W(s)$ 与 $|W(t)|$ 同分布，其密度为 $\frac{2}{\sqrt{2\pi t}}e^{-a^2/(2t)}$（$a\ge0$）。

!!! example "例 3.1（首达时间的数值）"
    求标准 Brown 运动在 $1$ 个单位时间内到达水平 $1$ 的概率，以及 $T_1$ 的中位数。

??? note "解答"
    由定理 3.1，$\Pr\{T_1\le1\}=2\Pr\{W(1)\ge1\}=2(1-\Phi(1))\approx2\times0.1587=0.3174$。中位数 $m$ 满足 $2(1-\Phi(\sqrt m))=1/2$，即 $\Phi(\sqrt m)=3/4$，$\sqrt m\approx0.6745$，故 $m\approx0.455$。$\square$

## 4. 马氏性与鞅性

!!! abstract "定理 4.1（Markov 性与鞅性）"
    标准 Brown 运动 $\{W(t)\}$ 关于其自然信息流 $\mathcal{F}_t=\sigma(W(s),0\le s\le t)$ 是齐次 Markov 过程，且以下三个过程都是鞅：
    
    $$W(t),\qquad W^2(t)-t,\qquad e^{\theta W(t)-\theta^2t/2}\ (\theta\in\mathbb{R}).$$

??? note "证明"
    **要证**：$\{W(t)\}$ 关于 $\mathcal{F}_t=\sigma(W(s),0\le s\le t)$ 是齐次 Markov 过程，并且 $W(t)$、$W^2(t)-t$、$e^{\theta W(t)-\theta^2t/2}$（$\theta\in\mathbb{R}$）都是鞅。
    
    Markov 性由独立增量性直接得到：给定 $W(s)=x$ 后，$W(t+s)-W(s)$ 与 $\mathcal{F}_s$ 独立，故条件分布只依赖 $x$ 与 $t$。
    
    鞅性：对 $s<t$，$W(t)-W(s)$ 与 $\mathcal{F}_s$ 独立、均值为 $0$，故 $\mathbb{E}[W(t)\mid\mathcal{F}_s]=W(s)$。又
    
    $$\mathbb{E}[W^2(t)\mid\mathcal{F}_s]=\mathbb{E}[(W(s)+[W(t)-W(s)])^2\mid\mathcal{F}_s]=W^2(s)+(t-s),$$
    
    故 $\mathbb{E}[W^2(t)-t\mid\mathcal{F}_s]=W^2(s)-s$。指数鞅同理：由增量独立与正态矩母函数 $\mathbb{E}e^{\theta(W(t)-W(s))}=e^{\theta^2(t-s)/2}$，把 $e^{\theta W(t)}$ 分解为 $e^{\theta W(s)}\cdot e^{\theta(W(t)-W(s))}$，得 $\mathbb{E}[e^{\theta W(t)-\theta^2t/2}\mid\mathcal{F}_s]=e^{\theta W(s)-\theta^2s/2}$，故该过程是鞅。$\square$

鞅性给出了许多“公平性”结论：例如 $\mathbb{E}W^2(t)=t$ 说明 Brown 运动的方差随时间线性增长；$W^2(t)-t$ 是鞅则说明这一增长被“抵消”后没有系统漂移。这些性质是随机积分与金融数学的起点。

!!! example "例 4.1（条件二阶矩）"
    设 $0<s<t$，求 $\mathbb{E}[W^2(t)\mid\mathcal{F}_s]$ 与 $\operatorname{Var}[W(t)\mid\mathcal{F}_s]$。

??? note "解答"
    由定理 4.1 的证明，$\mathbb{E}[W^2(t)\mid\mathcal{F}_s]=W^2(s)+(t-s)$。又 $\mathbb{E}[W(t)\mid\mathcal{F}_s]=W(s)$，故
    
    $$\operatorname{Var}[W(t)\mid\mathcal{F}_s]=\mathbb{E}[W^2(t)\mid\mathcal{F}_s]-W^2(s)=t-s.$$
    
    条件方差只依赖时间差，与已观测的轨道无关。$\square$

## 5. 随机积分初步

对简单可料过程 $H(t)=\sum_{i=1}^{n}h_i\mathbf{1}_{(t_{i-1},t_i]}(t)$，定义 **Itô 积分**为

$$\int_0^tH(s)\,dW(s)=\sum_{i=1}^{n}h_i\big(W(t_i)-W(t_{i-1})\big).$$

当 $H$ 适应于 $\mathcal{F}_t$ 且 $\mathbb{E}\int_0^tH^2(s)ds<\infty$ 时，可用简单过程在 $L^2$ 中逼近，定义仍成立，并满足 **Itô 等距**：

$$\mathbb{E}\Big(\int_0^tH(s)dW(s)\Big)^2=\mathbb{E}\int_0^tH^2(s)\,ds.$$

Itô 积分与普通积分的关键差别在于二次变差：Brown 运动的 $(dW)^2$ 在均方意义下等于 $dt$，而普通可微函数的 $(dt)^2$ 是高阶小量。这一事实导致 Itô 公式中多出一个二阶修正项。

!!! abstract "定理 5.1（Itô 公式）"
    设 $f(x,t)$ 关于 $x$ 二阶连续可微、关于 $t$ 一阶连续可微，$\{W(t)\}$ 为标准 Brown 运动，则
    
    $$df(W(t),t)=\frac{\partial f}{\partial x}dW(t)+\Big(\frac{\partial f}{\partial t}+\frac12\frac{\partial^2f}{\partial x^2}\Big)dt.$$
    
    等价地，$f(W(t),t)-f(W(0),0)=\int_0^t f_x dW+\int_0^t(f_t+\frac12f_{xx})ds$。

??? note "证明"
    **要证**：$df(W(t),t)=f_x\,dW(t)+\big(f_t+\tfrac12f_{xx}\big)dt$，其中偏导数在 $(W(t),t)$ 处取值。
    
    由 Taylor 展开，
    
    $$\Delta f=f_x\Delta W+f_t\Delta t+\frac12f_{xx}(\Delta W)^2+f_{xt}\Delta W\Delta t+\frac12f_{tt}(\Delta t)^2+o(\Delta t).$$
    
    由二次变差，$(\Delta W)^2\to dt$（均方收敛）；而 $\Delta W\Delta t=o(\Delta t)$、$(\Delta t)^2=o(\Delta t)$。将 $\Delta W$ 写成 $dW$、把 $dt$ 的两个一阶项合并，并舍去所有 $o(\Delta t)$ 项，得 $df(W(t),t)=f_xdW(t)+\big(f_t+\frac12f_{xx}\big)dt$。$\square$

!!! example "例 5.1（两个基本微分）"
    求 $dW^2(t)$ 与 $d(e^{\sigma W(t)})$。

??? note "解答"
    取 $f(x)=x^2$，$f_x=2x$，$f_{xx}=2$，$f_t=0$，由 Itô 公式
    
    $$dW^2(t)=2W(t)dW(t)+dt.$$
    
    取 $f(x)=e^{\sigma x}$，$f_x=f_{xx}=\sigma e^{\sigma x}$，故
    
    $$d(e^{\sigma W(t)})=\sigma e^{\sigma W(t)}dW(t)+\frac{\sigma^2}{2}e^{\sigma W(t)}dt.$$
    
    后者说明 $e^{\sigma W(t)-\sigma^2t/2}$ 的微分为 $\sigma e^{\sigma W(t)-\sigma^2t/2}dW(t)$，即它是鞅。$\square$

## 例题

!!! example "例 6.1（Brown 桥的协方差）"
    设 $B(t)=W(t)-tW(1)$，$0\le t\le1$。求 $\operatorname{Cov}(B(s),B(t))$（$s\le t$）。

??? note "解答"
    展开并利用 $\operatorname{Cov}(W(u),W(v))=\min(u,v)$：
    
    $$\operatorname{Cov}(B(s),B(t))=\min(s,t)-t\min(s,1)-s\min(t,1)+st\min(1,1).$$
    
    当 $s\le t$ 时 $\min(s,t)=s$，$\min(s,1)=s$，$\min(t,1)=t$，故
    
    $$\operatorname{Cov}(B(s),B(t))=s-st-st+st=s(1-t).$$
    
    特别地 $B(s)$ 的方差为 $s(1-s)$，在 $s=1/2$ 处最大。$\square$

## 习题

1. 设 $W$ 为标准 Brown 运动。求 $\mathbb{E}[W(2)\mid W(1)=1]$ 与 $\operatorname{Var}[W(2)\mid W(1)=1]$。
2. 证明：对 $a>0$，$T_a$ 的分布满足 $\Pr\{T_a\le t\}=2\Pr\{W(t)\ge a\}$。
3. 利用 Itô 公式求 $\int_0^t s\,dW(s)$ 的表达式，并计算其方差。
4. 设 $X(t)=W(t)+ct$（带漂移的 Brown 运动）。判断 $X(t)$ 是否为鞅；若不是，求一个使 $X(t)-\lambda t$ 成为鞅的 $\lambda$。

??? note "习题答案"
    **1.** $\mathbb{E}[W(2)\mid W(1)=1]=1$；条件方差为 $2-1=1$（线性内插的条件分布为 $N(1,1)$）。
    
    **2.** 同定理 3.1 的反射论证：把到达 $a$ 后的轨道关于 $a$ 反射，得 $\Pr\{W(t)\ge a\}=\frac12\Pr\{T_a\le t\}$。
    
    **3.** 取 $f(x,t)=tx$，由 Itô 公式得 $d(tW(t))=W(t)dt+t\,dW(t)$，故 $\int_0^t s\,dW(s)=tW(t)-\int_0^tW(s)ds$。其方差由 Itô 等距为 $\int_0^ts^2ds=t^3/3$。
    
    **4.** $X(t)$ 有漂移，$\mathbb{E}[X(t)\mid\mathcal{F}_s]=X(s)+c(t-s)\ne X(s)$，故不是鞅；取 $\lambda=c$ 时 $X(t)-\lambda t=W(t)$ 是鞅，即减去漂移项后恢复鞅性。

## 相关页面

- 先修：[随机过程引论](basics.md)、[平稳过程](stationary.md)
- 后续：[鞅过程](martingale.md)
- 对照：[连续时间 Markov 链与生灭过程](continuous-markov.md)

## 教材出处

教材：*随机过程*（第三版），第 5 章“Brown 运动”，PDF p.120–156。
