# 蒙特卡罗方法与马尔可夫链采样

精确的求和与积分在高维概率模型中通常算不出来：归一化常数、边缘似然都是指数多项和，确定性求积的点数随维数指数增长。本页先把待求量写成期望并用独立样本估计，再处理「不能直接从目标分布采样」的两种办法——重要性采样（importance sampling）换分布、马尔可夫链蒙特卡罗（Markov chain Monte Carlo，MCMC）造样本，最后把估计量接到模型归一化常数与对数似然梯度的估计上。这些估计量直接对应模型期望怎么估、采样预算怎么分、混合诊断该看什么。

!!! tip "前置与后续"
    前置：条件期望、方差分解与大数定律见[概率论基础](../../math/probability/foundations.md)，转移矩阵的谱见[特征值问题的数值方法](../../math/numerical-linear-algebra/eigenvalue.md)；本区索引见[机器学习](index.md)。
    后续：把估计量用于概率模型的采样与训练见[生成模型](bishop-generative.md)，采样与随机梯度的配合见[深度网络的训练：正则化、优化与归一化](deep-learning-training.md)。

## 1. 蒙特卡罗估计与误差

把待求量改写成某个分布下的期望，再用独立样本的函数值平均，这就是蒙特卡罗（Monte Carlo）估计。改写不损失信息，只是把「算所有项」换成「平均少数项」，代价是结果带随机误差，必须同时报告误差量级。

!!! abstract "定义 1.1（蒙特卡罗估计量与标准误）"
    设 $p$ 为状态空间上的分布（或密度），待估量为

    $$s=\mathbb{E}_p[f(x)]=\sum_x p(x)f(x)\quad\text{或}\quad s=\int p(x)f(x)\,\mathrm{d}x .$$

    取 $x^{(1)},\dots,x^{(N)}$ 独立同分布于 $p$，**蒙特卡罗估计量**与**标准误**（standard error）为

    $$\hat s_N=\frac1N\sum_{i=1}^{N}f(x^{(i)}),\qquad \mathrm{se}=\frac{\hat\sigma}{\sqrt N},$$

    其中 $\hat\sigma^2=\frac{1}{N-1}\sum_{i=1}^{N}\big(f(x^{(i)})-\hat s_N\big)^2$ 是样本方差。

这里 $N$ 是独立样本数，$s$ 是待估标量，$\hat\sigma$ 是样本标准差。误差尺度由 $\hat\sigma/\sqrt N$ 决定：样本量翻四倍，标准误才减半。

!!! abstract "定理 1.1（无偏性与方差按 $1/N$ 衰减）"
    设 $\mathrm{Var}_p[f(x)]=M<\infty$。则 $\mathbb{E}[\hat s_N]=s$、$\mathrm{Var}[\hat s_N]=M/N$，且 $\hat s_N\to s$ 几乎必然。

??? note "证明"
    **要证**：$\hat s_N$ 无偏、方差为 $M/N$，且几乎必然收敛到 $s$。

    **已知**：$x^{(i)}$ 独立同分布于 $p$；$\mathbb{E}_p[f]=s$、$\mathrm{Var}_p[f]=M<\infty$；独立变量之和的方差等于各自方差之和。

    **第一步（无偏）**：由期望的线性性，$\mathbb{E}[\hat s_N]=\frac1N\sum_{i=1}^{N}\mathbb{E}[f(x^{(i)})]=\frac1N\cdot Ns=s$。

    **第二步（方差）**：独立性使协方差项为零，于是 $\mathrm{Var}[\hat s_N]=\frac{1}{N^2}\sum_{i=1}^{N}\mathrm{Var}[f(x^{(i)})]=\frac{M}{N}$。

    **第三步（几乎必然收敛）**：由强大数定律，$\hat s_N\to s$ 几乎必然；中心极限定理进一步给出 $\sqrt N(\hat s_N-s)\Rightarrow\mathcal{N}(0,M)$。

    **结论**：误差按 $1/\sqrt N$ 缩小，与状态维数无关（维数只通过 $M$ 起作用）；高维时求积点数指数增长，而蒙特卡罗仍可用。$\square$

相对误差取 $\varepsilon$ 时所需样本量约为 $M/(\varepsilon^2 s^2)$；因此报告估计必须同时给出 $\mathrm{se}$ 或置信区间。

## 2. 重要性采样

若 $p$ 难以直接采样，或 $f$ 的贡献集中在很窄的区域，可以把同一个积分改写成另一个分布的期望：$p(x)f(x)=q(x)\cdot\frac{p(x)f(x)}{q(x)}$。分解不唯一，选哪个提议分布 $q$（proposal distribution）直接决定方差。

!!! abstract "定义 2.1（重要性采样估计量）"
    取提议分布 $q$（在 $p(x)f(x)\ne0$ 处 $q(x)>0$），令权 $w(x)=p(x)/q(x)$，取独立同分布的 $x^{(1)},\dots,x^{(N)}\sim q$，则

    $$\hat s_q=\frac1N\sum_{i=1}^{N}w(x^{(i)})f(x^{(i)}).$$

    若只有未归一化形式（$p\propto\tilde p$、$q\propto\tilde q$），用**自归一化重要性采样**（self-normalized importance sampling，SNIS）

    $$\hat s_{\mathrm{SNIS}}=\frac{\sum_{i=1}^{N}\tilde w_i f(x^{(i)})}{\sum_{i=1}^{N}\tilde w_i},\qquad \tilde w_i=\frac{\tilde p(x^{(i)})}{\tilde q(x^{(i)})}.$$

!!! abstract "定理 2.1（无偏性与最优提议分布）"
    对任意合法 $q$，$\mathbb{E}_q[\hat s_q]=s$、$\mathrm{Var}_q[\hat s_q]=\mathrm{Var}_q[p(x)f(x)/q(x)]/N$；方差在 $q(x)\propto p(x)|f(x)|$ 处最小，且若 $f$ 不变号，最小方差为零。

??? note "推导"
    **目标**：验证 $\hat s_q$ 无偏、写出方差，并求出使方差最小的 $q$。

    **已知**：$x^{(i)}$ 独立同分布于 $q$；在 $p|f|>0$ 处 $q>0$，$\int q=1$；Cauchy–Schwarz 不等式。

    **第一步（无偏）**：$\mathbb{E}_q[\hat s_q]=\int q\cdot\frac{pf}{q}\,\mathrm{d}x=\int pf\,\mathrm{d}x=s$。

    **第二步（方差）**：$\mathrm{Var}_q[\hat s_q]=\frac1N\big(\int\frac{p^2f^2}{q}\,\mathrm{d}x-s^2\big)$，故只需极小化 $\int p^2f^2/q$。

    **第三步（Cauchy–Schwarz 定界）**：记 $C=\mathbb{E}_p[|f|]$，则

    $$C^2=\Big(\int\frac{p|f|}{\sqrt q}\sqrt q\,\mathrm{d}x\Big)^2\le\int\frac{p^2f^2}{q}\,\mathrm{d}x,$$

    等号当 $\frac{p|f|}{\sqrt q}\propto\sqrt q$，即 $q\propto p|f|$。

    **结论**：最小方差为 $(C^2-s^2)/N$，$f$ 不变号时 $C=|s|$ 且方差为零；但 $q^*=p|f|/C$ 含未知常数，只能当作挑选 $q$ 的指南。$\square$

选坏 $q$ 的后果是权重的动态范围失控：$q$ 在 $p|f|$ 大的地方偏小，少数样本就拿到巨大权重；高维时联合概率的跨度极大，这种失衡几乎必然出现。自归一化消掉了未知的归一化常数，代价是 $O(1/N)$ 的偏差，即渐近无偏。

## 3. 马尔可夫链与 Metropolis–Hastings

很多模型中，目标分布只以未归一化形式 $p(x)\propto\tilde p(x)$ 给出，不能直接独立采样。马尔可夫链绕开它：以下用可数状态的求和记号（连续状态把求和换成积分），从任意状态出发反复按转移核更新，状态分布逼近 $p$。

!!! abstract "定义 3.1（转移核与平稳分布）"
    设状态 $x$ 的转移核（transition kernel）$T(y\mid x)$ 给出从 $x$ 一步到 $y$ 的概率。可数状态时令 $A_{ij}=T(y=i\mid x=j)$、$v^{(t)}_i=\mathbb{P}(x^{(t)}=i)$，则

    $$v^{(t)}=Av^{(t-1)}=A^tv^{(0)},\qquad v=Av .$$

    满足 $v=Av$ 的 $v$ 称**平稳分布**（stationary distribution），它对应 $A$ 的特征值 $1$。

!!! abstract "定理 3.1（细致平衡蕴含平稳）"
    若分布 $\pi$ 满足细致平衡（detailed balance）$\pi(x)T(y\mid x)=\pi(y)T(x\mid y)$ 对一切 $x,y$ 成立，则 $\pi$ 是 $T$ 的平稳分布。

??? note "证明"
    **要证**：$\sum_x\pi(x)T(y\mid x)=\pi(y)$。

    **已知**：细致平衡方程；对每个起点 $\sum_yT(y\mid x)=1$。

    **第一步（改写左端）**：左端是下一时刻落在 $y$ 的概率；由细致平衡，$\sum_x\pi(x)T(y\mid x)=\sum_x\pi(y)T(x\mid y)$。

    **第二步（提出常数）**：$\pi(y)$ 与求和指标 $x$ 无关，提出后剩下 $\pi(y)\sum_xT(x\mid y)=\pi(y)$。

    **结论**：细致平衡比平稳更强，却容易构造：先设计满足它的转移核，平稳性自动成立。$\square$

转移矩阵的谱决定收敛速度：若某个幂 $A^t$ 全为正（链不可约且非周期），Perron–Frobenius 定理保证特征值 $1$ 唯一且模最大，其余特征值模小于 $1$。记除 $1$ 外模最大的特征值为 $\lambda_2$，则除平稳分量外的偏差按 $|\lambda_2|^t$ 衰减。

!!! abstract "定理 3.2（Metropolis–Hastings 接受率）"
    从 $x$ 依提议核 $q(y\mid x)>0$ 抽 $y$，以

    $$A(y\mid x)=\min\Big(1,\ \frac{\tilde p(y)q(x\mid y)}{\tilde p(x)q(y\mid x)}\Big)$$

    接受，否则停在 $x$。所得链以 $p=\tilde p/Z$ 为平稳分布，其中 $Z=\sum_x\tilde p(x)$；因此只需未归一化的 $\tilde p$。

??? note "证明"
    **要证**：$T(y\mid x)=q(y\mid x)A(y\mid x)$ 关于 $p$ 满足细致平衡。

    **已知**：$\tilde p=Zp$，$Z=\sum_x\tilde p(x)$；$A$ 的定义；$y\ne x$ 时转移只经提议核发生，$y=x$ 时细致平衡两边相等。

    **第一步（写出乘积）**：由 $A=\min(1,\cdot)$，有 $\tilde p(x)q(y\mid x)A(y\mid x)=\min\big(\tilde p(x)q(y\mid x),\ \tilde p(y)q(x\mid y)\big)$。

    **第二步（对称性）**：右端交换 $x,y$ 后不变，故 $\tilde p(x)T(y\mid x)=\tilde p(y)T(x\mid y)$；两边同除 $Z$ 即得 $p$ 的细致平衡。

    **结论**：Metropolis–Hastings（MH）只用 $\tilde p$ 的比值，可直接用于 $p(x)\propto e^{-E(x)}$ 的能量分布（$E$ 为能量函数）；提议核对称时接受率退化为 $\min\big(1,\tilde p(y)/\tilde p(x)\big)$。$\square$

实践中先有预烧期（burn-in）：从初值跑到接近平衡的样本要丢弃；平衡后的样本服从同一分布但不独立，相邻样本相关很强，通常每隔若干步取一个（抽稀，thinning），或并行跑多条链。理论只保证收敛，不保证收敛得快。

## 4. Gibbs 采样

把 MH 的提议核设计成「固定其余坐标、只更新一个坐标」，接受率会恒等于 $1$，链的每一步都真的换状态。对条件分布容易抽的模型，这比反复调接受率方便得多。

!!! abstract "定义 4.1（Gibbs 采样）"
    设状态 $x=(x_1,\dots,x_d)$ 有 $d$ 个坐标，$x_{-i}$ 记除第 $i$ 个坐标外的其余坐标。第 $t$ 轮对 $i=1,\dots,d$ 依次抽

    $$x_i^{(t)}\sim p\big(x_i\mid x_{1:i-1}^{(t)},x_{i+1:d}^{(t-1)}\big).$$

    在给定其余坐标后条件独立的一组坐标可整块同抽，称**块 Gibbs 采样**（blocked Gibbs sampling）。

!!! abstract "定理 4.1（Gibbs 是接受率恒为 $1$ 的 Metropolis–Hastings）"
    以 $q(y\mid x)=p(y_i\mid x_{-i})$、其余坐标不动为提议核，MH 的接受率恒为 $1$。

??? note "证明"
    **要证**：对只在第 $i$ 个坐标上不同的 $x,y$，接受率比值等于 $1$。

    **已知**：定理 3.2 的接受率；$y_{-i}=x_{-i}$；$p(x)=p(x_i\mid x_{-i})p(x_{-i})$；提议核 $q(y\mid x)=p(y_i\mid x_{-i})$。

    **第一步（反向提议核）**：因 $y_{-i}=x_{-i}$，有 $q(x\mid y)=p(x_i\mid y_{-i})=p(x_i\mid x_{-i})$。

    **第二步（约分）**：把 $p(y)=p(y_i\mid x_{-i})p(x_{-i})$ 与 $p(x)$ 的同类展开代入比值 $\frac{p(y)q(x\mid y)}{p(x)q(y\mid x)}$，四个因子两两相消，比值恒为 $1$。

    **结论**：Gibbs 从不拒绝，但每步只动一个坐标；坐标强相关时移动极小。$\square$

两个二值变量的能量模型（energy-based model）$p(a,b)\propto e^{-E(a,b)}$、$E(a,b)=-Jab$ 是这一弱点的原型：给定 $b=1$，$a=-1$ 的条件概率是 $1/(1+e^{2J})$；$J$ 大时它很小，链一旦进入同号状态（$a=b$）就几乎不再翻号，而真实边缘上 $a$ 取两值的概率各为 $1/2$。

## 5. 混合、温度与收敛诊断

MCMC 的样本不是独立样本：链在状态空间里游走，遇到低概率的走廊就慢，遇到彼此隔绝的高概率模态可能整段都不出来。这类现象统称**混合慢**，它决定有限步采样能有多可信。

!!! abstract "定义 5.1（混合时间与有效样本量）"
    设链的长度为 $N$，样本为 $f(x^{(0)}),\dots,f(x^{(N-1)})$，$\rho_k$ 是间隔 $k$ 步的自相关（autocorrelation）。混合时间（mixing time）$t_{\mathrm{mix}}$ 是从任意初始分布出发使 $v^{(t)}$ 与目标 $p$ 的总变差距离（total variation distance，两分布概率之差的绝对值总和的一半）降到 $\varepsilon$ 所需步数；当 $|\lambda_2|$ 接近 $1$ 时，

    $$t_{\mathrm{mix}}\approx\frac{\ln(1/\varepsilon)}{\ln(1/|\lambda_2|)} .$$

    相关样本的有效样本量（effective sample size）为

    $$N_{\mathrm{eff}}=\frac{N}{1+2\sum_{k\ge1}\rho_k}.$$

!!! abstract "定义 5.2（温度与退火）"
    给能量模型加逆温度（inverse temperature）参数 $\beta$：$\tilde p_\beta(x)=e^{-\beta E(x)}$，$p_\beta(x)\propto\tilde p_\beta(x)$。$\beta=1$ 是模型本身，$\beta<1$ 把分布压平（离散状态在 $\beta\to0$ 时趋于均匀），$\beta\to\infty$ 时集中在能量最低状态。

势垒高度 $\Delta E$ 决定跨模态的概率：从一个模态跳到另一个要经过低概率走廊，代价约为 $e^{-\Delta E}$，于是 $\Delta E$ 稍大就跳不过去。退火转移先在高温下漫游再逐步降温；并行回火（parallel tempering）同时维护多个温度的副本并随机交换状态，让高温副本找到的模态传进低温副本。

诊断只能靠启发式：看轨迹是否还有漂移；算相邻样本的相关与 $N_{\mathrm{eff}}$；用差异很大的初值跑多条链，比较链间与链内方差（Gelman–Rubin 思路）；检查可验证量的估计是否随链长稳定。理论保证收敛，却不告诉你此刻是否已经收敛。

## 6. 配分函数估计与对数似然梯度

无向模型（undirected model）用带参数 $\theta$ 的能量函数 $E(x;\theta)$ 定义；其归一化常数通常是算不出的高维和。麻烦可以绕开：似然梯度里只出现对数归一化常数的导数，而它恰好是模型下的期望。

!!! abstract "定义 6.1（配分函数与对数配分函数）"
    对无向模型，取 $\tilde p(x;\theta)=e^{-E(x;\theta)}$，记 $p(x;\theta)=\tilde p(x;\theta)/Z(\theta)$。归一化常数与对数似然为

    $$Z(\theta)=\sum_x e^{-E(x;\theta)},\qquad \ln p(x;\theta)=-E(x;\theta)-\ln Z(\theta).$$

    其中 $Z(\theta)$ 称**配分函数**（partition function），$\ln Z(\theta)$ 称**对数配分函数**（log partition function）；估计 $\ln Z$ 比估计 $Z$ 稳定。

!!! abstract "定理 6.1（对数配分函数的梯度是模型期望）"
    设 $p(x;\theta)=e^{-E(x;\theta)}/Z(\theta)$，则 $\nabla_\theta\ln Z(\theta)=\mathbb{E}_{p(x;\theta)}\big[-\nabla_\theta E(x;\theta)\big]$。

??? note "推导"
    **目标**：推出 $\ln Z$ 的梯度等于模型分布下负能量梯度的期望。

    **已知**：$Z=\sum_xe^{-E}$ 是有限和，求导可与求和交换；$p=\tilde p/Z$。

    **第一步（对 $Z$ 求导）**：$\nabla_\theta Z=\sum_xe^{-E(x;\theta)}\big(-\nabla_\theta E(x;\theta)\big)$。

    **第二步（除以 $Z$ 认出期望）**：$\nabla_\theta\ln Z=\frac{\nabla_\theta Z}{Z}=\sum_xp(x;\theta)\big(-\nabla_\theta E(x;\theta)\big)=\mathbb{E}_{p(x;\theta)}\big[-\nabla_\theta E(x;\theta)\big]$。

    **结论**：对观测 $x$，$\nabla_\theta\ln p(x;\theta)=-\nabla_\theta E(x;\theta)-\mathbb{E}_{p}[-\nabla_\theta E(x;\theta)]$，即数据项减模型项；模型项由从 $p(x;\theta)$ 采样估计，这是无向模型训练离不开 MCMC 的原因。$\square$

!!! abstract "定理 6.2（配分函数之比的估计）"
    取两个未归一化分布 $\tilde p_0,\tilde p_1$（如 $\tilde p_\beta$ 在 $\beta=0$ 与 $\beta=1$ 的取值），设 $\tilde p_0>0$ 于 $\tilde p_1$ 的支撑，$x^{(i)}$ 独立同分布于 $p_0=\tilde p_0/Z_0$，记 $Z_k=\sum_x\tilde p_k(x)$。则

    $$\widehat{\frac{Z_1}{Z_0}}=\frac1N\sum_{i=1}^{N}\frac{\tilde p_1(x^{(i)})}{\tilde p_0(x^{(i)})}$$

    是 $Z_1/Z_0$ 的无偏估计。

??? note "推导"
    **目标**：验证上述平均的期望等于 $Z_1/Z_0$。

    **已知**：$Z_k=\sum_x\tilde p_k(x)$；$p_0=\tilde p_0/Z_0$；$\tilde p_0>0$ 于 $\tilde p_1$ 的支撑。

    **第一步（改写期望）**：$\mathbb{E}_{p_0}\big[\tilde p_1/\tilde p_0\big]=\sum_x\frac{\tilde p_0(x)}{Z_0}\cdot\frac{\tilde p_1(x)}{\tilde p_0(x)}=\frac1{Z_0}\sum_x\tilde p_1(x)$。

    **第二步（认出 $Z_1$）**：右端即 $Z_1/Z_0$，故估计量无偏；但 $\tilde p_1/\tilde p_0$ 的跨度越大，单段估计的方差越大。

    **结论**：两分布相距太远时，可沿温度链分段累加，让每段 $\tilde p_{\beta_{k+1}}/\tilde p_{\beta_k}$ 的比值接近 $1$，再把对数比值求和（退火重要性采样，annealed importance sampling，AIS）；否则单段方差难以控制。$\square$

直接单样本估计 $\ln Z$ 的方差通常大到不可用：$Z$ 是巨量项之和，对数又对尾部极敏感。可行做法是让相邻温度足够接近、每段用 MCMC 采少量样本估计比值，再在对数域上累加。

## 例题

!!! example "例 1.1（样本量与标准误）"
    用 $x\sim U(0,1)$（连续均匀分布）的样本估计 $s=\int_0^1x^2\,\mathrm{d}x$。按定理 1.1 的正态近似取 99% 置信区间，要求半宽不超过 0.005，需要多少样本？

??? note "解答"
    **求解**：满足半宽要求的 $N$。

    记 $\sigma^2=\mathrm{Var}_p[f(x)]$。对 $f(x)=x^2$，$\mathbb{E}_p[f]=1/3$、$\mathbb{E}_p[f^2]=1/5$，故

    $$\sigma^2=\frac15-\frac19=\frac4{45}\approx0.0889,\qquad \sigma\approx0.298 .$$

    由定理 1.1，$\mathrm{se}=\sigma/\sqrt N$；99% 正态分位数 $z_{0.995}\approx2.576$，故半宽条件为 $2.576\,\sigma/\sqrt N\le0.005$，即 $\sqrt N\ge2.576\times0.298/0.005\approx153.6$，$N\ge2.4\times10^4$。半宽减半需要 $9.6\times10^4$ 个样本，这正是 $1/\sqrt N$ 的代价。$\square$

!!! example "例 4.1（强相关二值模型上的 Gibbs 混合）"
    对 $a,b\in\{\pm1\}$ 取能量模型 $E(a,b)=-Jab$、$J=5$（即 $p(a,b)\propto e^{Jab}$）。从 $(1,1)$ 出发，按定义 4.1 的顺序更新 $a$ 再更新 $b$。求单坐标翻转的条件概率、一轮后仍停在 $(1,1)$ 的概率，并说明链为何长时间困在同号模态；$a$ 的精确边缘是多少？

??? note "解答"
    **求解**：条件翻转概率、一轮后仍在 $(1,1)$ 的概率、同号模态的驻留时间量级与精确边缘。

    记 $\delta=\mathbb{P}(a=-1\mid b=1)$。由 $p(a,b)\propto e^{Jab}$，

    $$\delta=\frac{e^{-J}}{e^{J}+e^{-J}}=\frac1{1+e^{2J}}\approx4.54\times10^{-5}.$$

    对 $b$ 同理。一轮更新后仍停在 $(1,1)$ 的概率为 $(1-\delta)^2\approx0.99991$；落到不同号状态的概率约为 $\delta$，且从 $(1,1)$ 直接转到 $(-1,-1)$ 的概率约为 $\delta(1-\delta)\approx4.5\times10^{-5}$。因此离开同号模态的量级是 $1/\delta\approx2.2\times10^4$ 轮。

    但分布本身对称：$p(a,b)=p(-a,-b)$，所以 $\mathbb{P}(a=1)=1/2$。精确边缘正确，并不代表有限步链已经访问两个模态。$\square$

## 习题

1. 目标 $p(0)=p(1)=0.5$、$f(x)=x$，提议分布 $q(0)=0.9$、$q(1)=0.1$。从 $q$ 抽到样本 $\{0,0,1\}$，求 $\hat s_q$ 与 $\hat s_{\mathrm{SNIS}}$，并与 $s=0.5$ 比较。

2. (a) 设提议核对称，即 $q(y\mid x)=q(x\mid y)$。证明定理 3.2 的接受率化为 $\min\big(1,\tilde p(y)/\tilde p(x)\big)$，并说明为何只需未归一化密度。(b) 在状态 $\{1,2,3,4\}$ 上取 $\tilde p_0\equiv1$、$\tilde p_1=(1,2,4,1)$，用 $p_0$ 的样本 $\{2,3,3\}$ 估计 $Z_1/Z_0$，与精确值比较并解释误差来源。

??? note "习题答案"
    **1.** 权 $w(x)=p(x)/q(x)$ 给出 $w(0)=0.556$、$w(1)=5$，故 $\hat s_q=\frac13(0+0+5)\approx1.667$、$\hat s_{\mathrm{SNIS}}=\frac{5}{0.556+0.556+5}\approx0.818$。真值 $0.5$，两者都偏高；唯一的高权样本被放大，说明 $q$ 与 $p|f|$ 失配时小样本很不可靠，自归一化只能部分缓和。

    **2.** (a) 对称提议核使 $q(x\mid y)/q(y\mid x)=1$，定理 3.2 的比值只剩 $\tilde p(y)/\tilde p(x)$，取 $\min(1,\cdot)$ 即得；$Z$ 在比值中约掉，故不必知道归一化常数。(b) 精确值 $Z_1/Z_0=(1+2+4+1)/4=2$，样本给出 $\frac13(2+4+4)\approx3.33$。这是抽样波动而非系统性偏差：$x=1$ 没有被采到、$x=3$ 重复出现；该估计量的方差由 $\tilde p_1/\tilde p_0$ 的跨度决定。

## 相关页面

- 先修：[概率论基础](../../math/probability/foundations.md)：条件期望、方差分解与大数定律是本页误差分析的基础。
- 后续：[生成模型](bishop-generative.md)：潜变量（latent variable）模型的边缘似然与无向模型训练都要用本页的估计量。
- 对照：[近似推断与配分函数](approximate-inference.md)：第 6 节的配分函数与采样困难，在那页从另一条路线处理。
