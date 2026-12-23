# Brown 运动

Brown 运动（Brownian motion）是时间参数 $t\ge0$、状态空间为 $\mathbb{R}$ 的连续轨道随机过程，也是随机分析的基本对象。本页从独立正态增量出发给出公理化定义与 Gauss 刻画，讨论样本轨道、首达时间、Markov 性与鞅性，并介绍 Itô 积分与 Itô 公式的初步形式。

!!! tip "前置与后续"
    前置：独立增量、平稳增量与 Gauss 过程见[随机过程引论](basics.md)。
    后续：[鞅过程](martingale.md)；对照：[Poisson 过程](poisson.md)的计数轨道与[平稳过程](stationary.md)的相关函数。

## 1. 定义与 Gauss 刻画

!!! abstract "定义 1.1（标准 Brown 运动）"
    设 $\{W(t),t\ge0\}$ 是取值于 $\mathbb{R}$ 的随机过程。若

    (i) 初始条件 $W(0)=0$；

    (ii) 独立增量：对任意 $0\le t_0<t_1<\cdots<t_n$，增量 $W(t_1)-W(t_0),\dots,W(t_n)-W(t_{n-1})$ 相互独立；

    (iii) 正态增量：对任意 $0\le s<t$，$W(t)-W(s)\sim N(0,t-s)$；

    (iv) 样本轨道几乎处处连续，

    则称 $\{W(t),t\ge0\}$ 为**标准 Brown 运动**（standard Brownian motion）；把 (iii) 中 $t-s$ 换成 $c^2(t-s)$（$c>0$）所得过程称为 Brown 运动，其轨道除以 $c$ 即得标准 Brown 运动。以下只讨论标准情形。

由 (i)(iii) 得 $\mathbb{E}W(t)=0$、$\operatorname{Var}W(t)=t$；由 (ii)(iii) 与 $s\le t$ 得 $\operatorname{Cov}(W(s),W(t))=\operatorname{Var}W(s)=\min(s,t)$。条件 (ii) 与 (iii) 分别约束不同区间增量之间的关系与单个增量对区间长度的依赖，二者互不推出。

!!! abstract "定理 1.1（Gauss 刻画）"
    设 $\{W(t),t\ge0\}$ 是零均值 Gauss 过程（任意有限维分布均为多元正态，见[随机过程引论](basics.md)），协方差 $\operatorname{Cov}(W(s),W(t))=\min(s,t)$，且轨道几乎处处连续。则 $\{W(t)\}$ 是标准 Brown 运动；反之，任一标准 Brown 运动是零均值 Gauss 过程，协方差为 $\min(s,t)$。

??? note "证明"
    **要证**：所述 Gauss 过程满足定义 1.1 的 (i)–(iv)，且标准 Brown 运动是零均值、协方差 $\min(s,t)$ 的 Gauss 过程。

    **第一步**（推出定义 1.1）：由 $\operatorname{Cov}(W(0),W(0))=0$ 得 $W(0)=0$ 几乎必然。对 $0\le t_0<t_1<\cdots<t_n$ 令 $\Delta_i=W(t_i)-W(t_{i-1})$；各 $\Delta_i$ 联合正态，且当 $i<j$ 时

    $$\operatorname{Cov}(\Delta_i,\Delta_j)=\min(t_i,t_j)-\min(t_{i-1},t_j)-\min(t_i,t_{j-1})+\min(t_{i-1},t_{j-1})=0,$$

    故它们两两不相关、从而相互独立；又 $\mathbb{E}\Delta_i=0$、$\operatorname{Var}\Delta_i=t_i-t_{i-1}$，故 $\Delta_i\sim N(0,t_i-t_{i-1})$。结合轨道连续性即得 (i)–(iv)。

    **第二步**（必要性）：若 $W$ 是标准 Brown 运动，则 $(W(t_1),\dots,W(t_n))$ 是独立正态变量 $W(t_1)$ 与 $W(t_k)-W(t_{k-1})$（$k\ge2$）的线性变换，故为 Gauss 过程。对 $s\le t$，由 $W(t)=W(s)+[W(t)-W(s)]$ 及增量独立性，

    $$\operatorname{Cov}(W(s),W(t))=\operatorname{Var}W(s)=s=\min(s,t),$$

    且均值为零。$\square$

## 2. 样本轨道与有限维分布

**分工**：Gauss 过程与有限维分布的一般理论见[随机过程引论](basics.md)第 1–3 节；本节只讨论 Brown 运动的轨道性质与密度。

!!! abstract "命题 2.1（样本轨道的连续性与固定时刻不可微性）"
    标准 Brown 运动的样本轨道几乎处处连续。对固定 $t\ge0$ 与 $M>0$，

    $$\Pr\Big\{\Big|\frac{W(t+\Delta t)-W(t)}{\Delta t}\Big|\le M\Big\}\to0\qquad(\Delta t\downarrow0),$$

    即 $W$ 在固定时刻 $t$ 处存在有限导数的概率为 $0$；几乎每条轨道处处不可微的完整结论超出本页范围。

??? note "推导"
    **目标**：证明固定 $t$ 时差商绝对值不超过 $M$ 的概率趋于 $0$。

    **第一步**：由定义 1.1(iii)，$W(t+\Delta t)-W(t)\sim N(0,\Delta t)$，故差商服从 $N(0,1/\Delta t)$，标准差为 $1/\sqrt{\Delta t}\to\infty$。

    **第二步**：记 $Z\sim N(0,1)$，则

    $$\Pr\Big\{\Big|\frac{W(t+\Delta t)-W(t)}{\Delta t}\Big|\le M\Big\}=\Pr\{|Z|\le M\sqrt{\Delta t}\}\to0\qquad(\Delta t\downarrow0),$$

    因为 $M\sqrt{\Delta t}\to0$ 且 $N(0,1)$ 的分布连续。$\square$

时间步长 $\Delta t$ 内位移的标准差为 $\sqrt{\Delta t}$，远大于 $\Delta t$，所以轨道虽然连续却没有有限的瞬时速度。

!!! abstract "定理 2.1（有限维密度）"
    设 $0<t_1<\cdots<t_n$，记 $\varphi_t(x)=\frac{1}{\sqrt{2\pi t}}\mathrm{e}^{-x^2/(2t)}$，并以 $\Phi$ 表示标准正态分布函数。则标准 Brown 运动的 $(W(t_1),\dots,W(t_n))$ 有联合密度

    $$f(x_1,\dots,x_n)=\varphi_{t_1}(x_1)\varphi_{t_2-t_1}(x_2-x_1)\cdots\varphi_{t_n-t_{n-1}}(x_n-x_{n-1}).$$

??? note "证明"
    **要证**：$(W(t_1),\dots,W(t_n))$ 的联合密度为上式。

    **第一步**：对 $n$ 归纳。$n=1$ 时 $W(t_1)\sim N(0,t_1)$，结论成立。设结论对 $n$ 成立，记 $f_n$ 为 $(W(t_1),\dots,W(t_n))$ 的联合密度，令 $\Delta=W(t_{n+1})-W(t_n)$；它与 $(W(t_1),\dots,W(t_n))$ 独立且服从 $N(0,t_{n+1}-t_n)$，故二者的联合密度为 $f_n(x_1,\dots,x_n)\varphi_{t_{n+1}-t_n}(\delta)$。

    **第二步**：变换 $(x_1,\dots,x_n,\delta)\mapsto(x_1,\dots,x_n,x_n+\delta)$ 的 Jacobi 行列式为 $1$，故 $(W(t_1),\dots,W(t_{n+1}))$ 的密度为 $f_n(x_1,\dots,x_n)\varphi_{t_{n+1}-t_n}(x_{n+1}-x_n)$，由归纳假设即得。$\square$

## 3. 反射原理与首达时间

!!! abstract "定义 3.1（首达时间）"
    设 $\{W(t)\}$ 是标准 Brown 运动，$a>0$。称

    $$T_a=\inf\{t\ge0:W(t)=a\}$$

    为首次击中水平 $a$ 的**首达时间**（first hitting time）；若 $W$ 永不取到 $a$，约定 $T_a=\infty$。

由轨道连续性，$\{T_a\le t\}=\{\max_{0\le s\le t}W(s)\ge a\}$。

!!! abstract "定理 3.1（反射原理）"
    设 $\{W(t)\}$ 是标准 Brown 运动，$a>0$、$t>0$，$T_a$ 如定义 3.1。则

    $$\Pr\{T_a\le t\}=2\Pr\{W(t)\ge a\}=2\Big(1-\Phi\Big(\frac{a}{\sqrt t}\Big)\Big),$$

    且 $T_a$ 的密度为 $f_{T_a}(t)=\frac{a}{\sqrt{2\pi t^3}}\mathrm{e}^{-a^2/(2t)}$（$t>0$），$\mathbb{E}T_a=\infty$。

??? note "证明"
    **要证**：上述反射原理等式，以及由它得到的 $T_a$ 的密度与 $\mathbb{E}T_a=\infty$。

    **第一步**（反射保测）：把轨道在 $T_a$ 之后关于水平线 $a$ 反射，即令 $\widetilde W(s)=W(s)$（$s\le T_a$）、$\widetilde W(s)=2a-W(s)$（$s>T_a$）。增量独立且对称（$\Delta W$ 与 $-\Delta W$ 同分布），故该反射是 $[0,t]$ 上轨道空间的保测对合，并把 $\{T_a\le t,W(t)>a\}$ 一一对应到 $\{T_a\le t,W(t)<a\}$。

    **第二步**（事件分解）：由连续性 $\{W(t)\ge a\}\subset\{T_a\le t\}$，又 $\Pr\{W(t)=a\}=0$，故由第一步

    $$\Pr\{W(t)\ge a\}=\Pr\{T_a\le t,W(t)\ge a\}=\frac12\Pr\{T_a\le t\}.$$

    **第三步**（密度与期望）：对 $2(1-\Phi(a/\sqrt t))$ 关于 $t$ 求导得 $f_{T_a}(t)$。又 $\Pr\{T_a>t\}=2\Phi(a/\sqrt t)-1$；对 $0\le x\le1$ 有 $\Phi(x)-\frac12\ge\varphi_1(1)x$，取 $x=a/\sqrt t$，则 $t\ge a^2$ 时 $\Pr\{T_a>t\}\ge 2\varphi_1(1)a/\sqrt t$，故 $\mathbb{E}T_a=\int_0^\infty\Pr\{T_a>t\}\,\mathrm{d}t=\infty$。$\square$

因此 $\max_{0\le s\le t}W(s)$ 与 $|W(t)|$ 同分布：两者对 $a>0$ 的尾概率都等于 $2\Pr\{W(t)\ge a\}$。

## 4. Markov 性与鞅性

**分工**：鞅的一般定义、停时与可选抽样见[鞅过程](martingale.md)第 2–3 节；这里只给连续时间版本并验证 Brown 运动。

!!! abstract "定义 4.1（连续时间鞅）"
    设 $\{\mathcal{F}_t,t\ge0\}$ 是递增的 $\sigma$ 域族（信息流，filtration），$\{X(t),t\ge0\}$ 中每个 $X(t)$ 关于 $\mathcal{F}_t$ 可测（适应）且 $\mathbb{E}|X(t)|<\infty$。若对任意 $0\le s<t$，

    $$\mathbb{E}[X(t)\mid\mathcal{F}_s]=X(s)\qquad\text{几乎必然},$$

    则称 $\{X(t)\}$ 为**鞅**（martingale）；把等号换成 $\ge$ 或 $\le$ 分别称为下鞅、上鞅。

鞅刻画“公平游戏”：已知到时刻 $s$ 的信息后，$X(t)$ 的条件期望仍等于 $X(s)$；Brown 运动是最基本的连续时间鞅。

!!! abstract "定理 4.1（Brown 运动的 Markov 性与鞅性）"
    设 $\{W(t)\}$ 是标准 Brown 运动，$\mathcal{F}_t=\sigma(W(u),0\le u\le t)$。则对 $0\le s<t$：

    (i) $W(t)-W(s)$ 与 $\mathcal{F}_s$ 独立且服从 $N(0,t-s)$，故给定 $\mathcal{F}_s$ 时 $W(t)\sim N(W(s),t-s)$，只依赖 $W(s)$ 与 $t-s$；即 $\{W(t)\}$ 是关于 $\{\mathcal{F}_t\}$ 的齐次 Markov 过程；

    (ii) $W(t)$、$W^2(t)-t$ 与 $\mathrm{e}^{\theta W(t)-\theta^2t/2}$（$\theta\in\mathbb{R}$）都是关于 $\{\mathcal{F}_t\}$ 的鞅。

??? note "证明"
    **要证**：Markov 性以及 (ii) 中三个过程的鞅性。

    **第一步**（Markov 性）：由独立增量性，$W(t)-W(s)$ 与 $\mathcal{F}_s$ 独立且服从 $N(0,t-s)$，故 $W(t)=W(s)+[W(t)-W(s)]$ 给定 $\mathcal{F}_s$ 时服从 $N(W(s),t-s)$，只依赖 $W(s)$ 与 $t-s$，得齐次 Markov 性。

    **第二步**（$W$ 与 $W^2-t$）：第一步给出 $\mathbb{E}[W(t)\mid\mathcal{F}_s]=W(s)$。又 $W(t)-W(s)$ 与 $\mathcal{F}_s$ 独立，故

    $$\mathbb{E}[W^2(t)\mid\mathcal{F}_s]=W^2(s)+\mathbb{E}[(W(t)-W(s))^2\mid\mathcal{F}_s]=W^2(s)+(t-s),$$

    即 $\mathbb{E}[W^2(t)-t\mid\mathcal{F}_s]=W^2(s)-s$。

    **第三步**（指数鞅）：由增量独立且服从 $N(0,t-s)$，$\mathbb{E}\mathrm{e}^{\theta(W(t)-W(s))}=\mathrm{e}^{\theta^2(t-s)/2}$。利用

    $$\mathrm{e}^{\theta W(t)-\theta^2t/2}=\mathrm{e}^{\theta W(s)-\theta^2s/2}\cdot\mathrm{e}^{\theta(W(t)-W(s))-\theta^2(t-s)/2}$$

    及后一因子与 $\mathcal{F}_s$ 独立，得 $\mathbb{E}[\mathrm{e}^{\theta W(t)-\theta^2t/2}\mid\mathcal{F}_s]=\mathrm{e}^{\theta W(s)-\theta^2s/2}$。三个过程都适应且可积（正态分布各阶矩有限），故都是鞅。$\square$

## 5. 随机积分初步

!!! abstract "定义 5.1（Itô 积分）"
    设 $\{W(t)\}$ 是标准 Brown 运动，$\{\mathcal{F}_t\}$ 是定理 4.1 中的自然信息流，固定 $T>0$。对分点 $0=t_0<\cdots<t_n=T$ 与取常值 $h_i$ 的简单过程 $H(s)=h_i$（$t_{i-1}<s\le t_i$），其中 $h_i$ 关于 $\mathcal{F}_{t_{i-1}}$ 可测且平方可积，定义

    $$\int_0^tH(s)\,\mathrm{d}W(s)=\sum_{i=1}^{n}h_i\big(W(t_i\wedge t)-W(t_{i-1}\wedge t)\big),\qquad 0\le t\le T,$$

    其中 $u\wedge v=\min(u,v)$。对适应且满足 $\mathbb{E}\int_0^TH^2(s)\,\mathrm{d}s<\infty$ 的 $H$，取简单过程 $H_k$ 使 $\mathbb{E}\int_0^T|H-H_k|^2\,\mathrm{d}s\to0$，定义 $\int_0^tH\,\mathrm{d}W$ 为 $\int_0^tH_k\,\mathrm{d}W$ 的 $L^2$ 极限。

适应条件使 $h_i$ 只使用 $t_{i-1}$ 前的信息，从而与未来增量独立；$L^2$ 条件保证上述极限存在。这正是 Itô 积分与路径意义下普通积分的关键区别。

!!! abstract "命题 5.1（Itô 等距）"
    设 $H$ 如定义 5.1，且 $\mathbb{E}\int_0^TH^2(s)\,\mathrm{d}s<\infty$。则

    $$\mathbb{E}\Big(\int_0^TH(s)\,\mathrm{d}W(s)\Big)^2=\mathbb{E}\int_0^TH^2(s)\,\mathrm{d}s,$$

    且 $\mathbb{E}\int_0^TH(s)\,\mathrm{d}W(s)=0$。

??? note "证明"
    **要证**：上述等距关系与零均值。

    **第一步**（简单过程）：设 $H$ 在 $(t_{i-1},t_i]$ 上取 $h_i$，$\Delta W_i=W(t_i)-W(t_{i-1})$。由 $h_i$ 关于 $\mathcal{F}_{t_{i-1}}$ 可测，它与 $\Delta W_i$ 独立，故 $\mathbb{E}[h_i\Delta W_i\mid\mathcal{F}_{t_{i-1}}]=h_i\mathbb{E}\Delta W_i=0$。对 $i<j$，$h_i\Delta W_i$ 关于 $\mathcal{F}_{t_{j-1}}$ 可测，而 $\mathbb{E}[h_j\Delta W_j\mid\mathcal{F}_{t_{j-1}}]=0$，故交叉项期望为 $0$。于是

    $$\mathbb{E}\Big(\sum_ih_i\Delta W_i\Big)^2=\sum_i\mathbb{E}h_i^2\,\Delta t_i=\mathbb{E}\int_0^TH^2(s)\,\mathrm{d}s.$$

    **第二步**（一般 $H$）：取简单过程 $H_k$ 使 $\mathbb{E}\int_0^T|H-H_k|^2\,\mathrm{d}s\to0$。由第一步，每个 $\int_0^TH_k\,\mathrm{d}W$ 均值为 $0$ 且为 $L^2$ 柯西列；其极限即 $\int_0^TH\,\mathrm{d}W$，令 $k\to\infty$ 得等距关系，并由 $L^2$ 收敛推出均值为 $0$。$\square$

!!! abstract "定理 5.1（Itô 公式）"
    设 $\{W(t)\}$ 是标准 Brown 运动，$f(x,t)$ 关于 $x$ 二阶连续可微、关于 $t$ 一阶连续可微。则

    $$\mathrm{d}f(W(t),t)=f_x(W(t),t)\,\mathrm{d}W(t)+\Big(f_t(W(t),t)+\frac12f_{xx}(W(t),t)\Big)\mathrm{d}t,$$

    其中下标表示偏导数；等价地，

    $$f(W(t),t)-f(W(0),0)=\int_0^tf_x(W(s),s)\,\mathrm{d}W(s)+\int_0^t\Big(f_t+\frac12f_{xx}\Big)(W(s),s)\,\mathrm{d}s.$$

??? note "证明"
    **要证**：上述 Itô 公式。

    **第一步**（Taylor 展开）：取分割 $0=t_0<\cdots<t_n=t$，记 $\Delta W_i=W(t_i)-W(t_{i-1})$、$\Delta t_i=t_i-t_{i-1}$。对每个小区间展开并求和得

    $$f(W(t),t)-f(W(0),0)=\sum_i\Big[f_x(W(t_{i-1}),t_i)\Delta W_i+\tfrac12f_{xx}(W(t_{i-1}),t_i)(\Delta W_i)^2+f_t(W(t_{i-1}),t_{i-1})\Delta t_i\Big]+R_n,$$

    其中余项之和 $R_n\to0$。

    **第二步**（取极限）：由增量独立及 $\Delta W_i\sim N(0,\Delta t_i)$，$\sum_i(\Delta W_i)^2$ 的均值为 $t$、方差为 $2\sum_i(\Delta t_i)^2\to0$，故 $\sum_i(\Delta W_i)^2\to t$（均方）。结合 $f_{xx}$ 沿轨道的连续性与有界性，加权二次变差收敛到 $\int_0^tf_{xx}(W(s),s)\,\mathrm{d}s$；同理 $\sum_if_t\Delta t_i\to\int_0^tf_t\,\mathrm{d}s$，而 $\sum_if_x(W(t_{i-1}),t_i)\Delta W_i\to\int_0^tf_x\,\mathrm{d}W$。令分割加密即得结论。$\square$

多出的 $\frac12f_{xx}\,\mathrm{d}t$ 正是二次变差 $(\mathrm{d}W)^2=\mathrm{d}t$ 的贡献，普通链式法则中没有这一项。

## 例题

!!! example "例 6.1（首达时间的数值）"
    设 $\{W(t)\}$ 是标准 Brown 运动，$T_1=\inf\{t\ge0:W(t)=1\}$。求 $\Pr\{T_1\le1\}$、$T_1$ 的中位数，以及 $\Pr\{\max_{0\le s\le2}W(s)\ge1\}$。

??? note "解答"
    由定理 3.1，$\Pr\{T_1\le1\}=2(1-\Phi(1))\approx2\times0.15866=0.3173$。中位数 $m$ 满足 $2(1-\Phi(\sqrt m))=1/2$，即 $\Phi(\sqrt m)=3/4$，故 $\sqrt m\approx0.6745$，$m\approx0.4551$。

    又 $\Pr\{\max_{0\le s\le2}W(s)\ge1\}=\Pr\{T_1\le2\}=2(1-\Phi(1/\sqrt2))\approx2\times0.23975=0.4795$。

    尽管 $\mathbb{E}W(2)=0$，最大值超过 $1$ 的概率仍接近 $0.48$；$T_1$ 的中位数约 $0.455$，但尾部下降缓慢，故 $\mathbb{E}T_1=\infty$。$\square$

## 习题

1. 设 $\{W(t)\}$ 是标准 Brown 运动。求 $\Pr\{W(2)\le0\mid W(1)=1\}$ 与 $\operatorname{Var}(W(2)\mid W(1)=1)$。
2. 设 $T_1=\inf\{t\ge0:W(t)=1\}$。求 $\Pr\{T_1>1\}$ 与 $f_{T_1}(1)$，并解释为何 $\mathbb{E}T_1=\infty$。

??? note "习题答案"
    **1.** 给定 $W(1)=1$ 时，$W(2)=1+[W(2)-W(1)]$，而 $W(2)-W(1)\sim N(0,1)$ 与 $W(1)$ 独立，故 $W(2)\mid W(1)=1\sim N(1,1)$；于是 $\Pr\{W(2)\le0\mid W(1)=1\}=\Phi(-1)\approx0.1587$，条件方差为 $1$。

    **2.** $\Pr\{T_1>1\}=2\Phi(1)-1\approx0.6827$；$f_{T_1}(1)=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{-1/2}\approx0.2420$。由 $\Pr\{T_1>t\}=2\Phi(1/\sqrt t)-1$ 在 $t$ 大时约为 $2/\sqrt{2\pi t}$，其积分发散，故 $\mathbb{E}T_1=\infty$。

## 相关页面

- 先修：[随机过程引论](basics.md)
- 后续：[鞅过程](martingale.md)
- 对照：[Poisson 过程](poisson.md)、[平稳过程](stationary.md)、[连续时间 Markov 链与生灭过程](continuous-markov.md)
