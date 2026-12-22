# 蒙特卡罗方法与马尔可夫链采样

精确的求和与积分在很多模型里算不出来：无向模型的配分函数、隐变量模型的边缘似然，都是指数多项和。确定性求积的点数随维数指数增长，蒙特卡罗方法则把误差压到与维数基本无关的量级。本页先给出样本均值估计及其方差，再处理「采样不了怎么办」——用重要性采样换分布、用马尔可夫链造样本，最后讨论混合诊断与配分函数的估计。

!!! tip "前置与后续"
    前置：条件期望、方差分解与弱大数定律见[概率论基础](../../math/probability/foundations.md)，转移矩阵的谱见[特征值问题的数值方法](../../math/numerical-linear-algebra/eigenvalue.md)。后续：把这些估计量放进无向图模型就是[生成模型](bishop-generative.md)里的采样与训练，采样开销与训练循环的配合见[深度网络的训练：正则化、优化与归一化](deep-learning-training.md)。

## 1. 蒙特卡罗估计与方差

把待求的和写成某个分布下的期望，再用若干独立样本的函数值取平均。这一改写不损失信息，只是把「算所有项」换成「平均少数项」，代价是结果带随机误差，必须同时报出误差量级。

!!! abstract "定义 1.1（蒙特卡罗估计量与标准误）"
    设 $p$ 是分布（或密度），待估量为

    $$s=\sum_x p(x)f(x)=\mathbb{E}_p[f(x)],\qquad\text{或}\qquad s=\int p(x)f(x)\,\mathrm{d}x.$$

    若 $x^{(1)},\dots,x^{(n)}$ 独立同分布于 $p$，则**蒙特卡罗估计量**与**标准误**为

    $$\hat s_n=\frac1n\sum_{i=1}^{n}f\big(x^{(i)}\big),\qquad \mathrm{se}=\hat\sigma/\sqrt n .$$

!!! abstract "定理 1.1（无偏性与方差按 $1/n$ 衰减）"
    若 $\mathrm{Var}_p[f(x)]<\infty$，则 $\mathbb{E}[\hat s_n]=s$、$\mathrm{Var}[\hat s_n]=\mathrm{Var}_p[f(x)]/n$，且 $\hat s_n\to s$ 几乎必然。

??? note "证明"
    **要证**：估计量无偏、方差等于 $\mathrm{Var}_p[f]/n$、样本均值几乎必然收敛到 $s$。

    **已知**：$x^{(i)}$ 独立同分布于 $p$；$\mathbb{E}_p[f]=s$ 且 $\mathrm{Var}_p[f]=M<\infty$；独立变量之和的方差等于各自方差之和。

    **第一步（无偏）**：由期望的线性性，$\mathbb{E}[\hat s_n]=\frac1n\sum_{i=1}^{n}\mathbb{E}[f(x^{(i)})]=\frac1n\cdot ns=s$。

    **第二步（方差）**：独立性使所有协方差项为零，于是

    $$\mathrm{Var}[\hat s_n]=\frac{1}{n^2}\sum_{i=1}^{n}\mathrm{Var}[f(x^{(i)})]=\frac{M}{n}.$$

    **第三步（收敛）**：切比雪夫不等式给 $\mathbb{P}(|\hat s_n-s|\ge\varepsilon)\le M/(n\varepsilon^2)\to0$；沿 $n=2^k$ 用 Borel–Cantelli 得几乎必然收敛，中心极限定理再给 $\sqrt n(\hat s_n-s)\Rightarrow\mathcal{N}(0,M)$，据此用 $\pm1.96\,\mathrm{se}$ 造置信区间。

    **结论**：误差按 $1/\sqrt n$ 缩小，与状态维数无关（维数只通过 $M$ 起作用），误差减半需要四倍样本。$\square$

这解释了蒙特卡罗在高维推断中占主导的原因：求积的网格点数随维数指数爆炸，而此处只有方差在起作用。相对误差取 $\varepsilon$ 时所需样本量约为 $\sigma^2/(\varepsilon^2s^2)$；方差本身还能在不引入偏差的前提下继续压低。

!!! abstract "定理 1.2（Rao–Blackwell 化不增方差）"
    设 $x=(u,v)$，令 $g(u)=\mathbb{E}[f(x)\mid u]$，则 $\mathbb{E}[g(u)]=s$ 且 $\mathrm{Var}[g(u)]\le\mathrm{Var}[f(x)]$。

??? note "推导"
    **要证**：条件期望 $g(u)$ 既无偏，又不比原估计量方差大。

    **已知**：重期望公式 $\mathbb{E}\big[\mathbb{E}[f\mid u]\big]=\mathbb{E}[f]$；全方差公式 $\mathrm{Var}[f]=\mathrm{Var}\big(\mathbb{E}[f\mid u]\big)+\mathbb{E}\big[\mathrm{Var}(f\mid u)\big]$。

    **第一步（无偏）**：$g(u)$ 是条件期望，重期望公式直接给出 $\mathbb{E}[g]=s$。

    **第二步（方差）**：全方差公式右端第二项是条件方差的期望，非负，故 $\mathrm{Var}[f]-\mathrm{Var}[g]\ge0$。

    **结论**：能算的条件期望就用来替换原始样本（部分求积）；控制变量、对偶变量是同一思路的另两种写法。$\square$

## 2. 重要性采样

若 $p$ 难以直接采样，或贡献集中在 $f$ 取值很大的小区域，可以把同一个积分改写成另一个分布的期望：$p(x)f(x)=q(x)\cdot\frac{p(x)f(x)}{q(x)}$。分解不唯一，选哪个 $q$ 直接决定方差。

!!! abstract "定义 2.1（重要性采样估计量）"
    取提议分布 $q$（在 $pf\ne0$ 处 $q>0$），权 $w=p/q$，则

    $$\hat s_q=\frac1n\sum_{i=1}^{n}w(x^{(i)})f(x^{(i)}),\qquad x^{(i)}\sim q .$$

    若只有未归一化形式 $\tilde p,\tilde q$，改用**自归一化**版本 $\hat s_{\mathrm{SNIS}}=\sum_i\tilde w_if(x^{(i)})\big/\sum_i\tilde w_i$，其中 $\tilde w_i=\tilde p(x^{(i)})/\tilde q(x^{(i)})$。

!!! abstract "定理 2.1（最优提议分布与方差）"
    对任意合法的 $q$，$\mathbb{E}_q[\hat s_q]=s$、$\mathrm{Var}_q[\hat s_q]=\mathrm{Var}_q\big[pf/q\big]/n$；方差在 $q^*(x)\propto p(x)|f(x)|$ 处最小，且 $f$ 不变号时 $q^*$ 使方差降为零。

??? note "推导"
    **要证**：$q$ 下估计量无偏、方差取上述形式，并求出最小方差分布 $q^*$。

    **已知**：$q>0$ 于 $p|f|$ 的支撑且 $\int q=1$；Cauchy–Schwarz 不等式；记 $Z=\mathbb{E}_p[|f|]=\int p|f|$。

    **第一步（无偏）**：$\mathbb{E}_q[\hat s_q]=\int q\cdot\frac{pf}{q}\,\mathrm{d}x=\int pf=s$。

    **第二步（方差）**：$\mathrm{Var}_q[\hat s_q]=\frac1n\big(\int\frac{p^2f^2}{q}\,\mathrm{d}x-s^2\big)$，故只需极小化 $\int p^2f^2/q$。

    **第三步（Cauchy–Schwarz 定界）**：$\big(\int p|f|\big)^2=\big(\int\frac{p|f|}{\sqrt q}\sqrt q\big)^2\le\int\frac{p^2f^2}{q}$，等号当 $\frac{p|f|}{\sqrt q}\propto\sqrt q$，即 $q\propto p|f|$。

    **结论**：最小方差为 $(Z^2-s^2)/n$，$f\ge0$ 时 $Z=s$ 且方差为零，一个样本就够；但 $q^*$ 含未知常数，只能当作挑选 $q$ 的指南。$\square$

$q$ 选坏的后果是权重的动态范围失控：$q$ 在 $p|f|$ 大的地方偏小，少数样本就拿到巨大权重，估计要么上偏、要么方差大到不可用；高维时联合概率的跨度极大，这种失衡几乎必然出现。自归一化消掉了未知的 $Z$，代价是 $O(1/n)$ 的偏差，即渐近无偏。

## 3. 马尔可夫链与平稳分布

无向模型里存着一个鸡生蛋问题：要采 $a$ 需要 $p(a\mid b)$，要采 $b$ 又需要 $p(b\mid a)$，两者都不能先下手。马尔可夫链绕开它：从任意状态出发反复按转移核更新，状态分布最终逼近 $p$。

!!! abstract "定义 3.1（转移核与平稳分布）"
    状态 $x$、转移核 $T(y\mid x)$。可数状态时取 $A_{ij}=T(y=i\mid x=j)$、$v^{(t)}_i=\mathbb{P}(x^{(t)}=i)$，则

    $$v^{(t)}=Av^{(t-1)}=A^{t}v^{(0)},\qquad v=Av .$$

    满足 $v=Av$ 的 $v$ 称**平稳分布**，它对应 $A$ 的特征值 $1$。

!!! abstract "定理 3.1（细致平衡蕴含平稳）"
    若 $\pi(x)T(y\mid x)=\pi(y)T(x\mid y)$ 对一切 $x,y$ 成立，则 $\pi$ 是 $T$ 的平稳分布。

??? note "证明"
    **要证**：$\sum_x\pi(x)T(y\mid x)=\pi(y)$。

    **已知**：细致平衡方程；对固定起点的归一性 $\sum_y T(y\mid x)=1$。

    **第一步（对 $x$ 求和）**：左端是下一时刻落在 $y$ 的概率，由细致平衡可改写为 $\sum_x\pi(y)T(x\mid y)$。

    **第二步（提出常数）**：$\pi(y)$ 与求和指标无关，提出后剩下 $\pi(y)\sum_xT(x\mid y)=\pi(y)$。

    **结论**：细致平衡比平稳更强，却容易构造：先设计满足它的转移核，平稳性自动成立。$\square$

转移矩阵的谱决定收敛速度：若某个幂 $A^{t}$ 全为正（不可约且非周期），Perron–Frobenius 定理保证特征值 $1$ 唯一且为最大，其余模小于 $1$，于是 $v^{(t)}=V\mathrm{diag}(\lambda)^{t}V^{-1}v^{(0)}$ 中除平稳分量外全部指数衰减，速率由 $|\lambda_2|$ 决定。

!!! abstract "定理 3.2（Metropolis–Hastings 接受率）"
    从 $x$ 依提议核 $q(y\mid x)$ 抽 $y$，以

    $$A(y\mid x)=\min\Big(1,\ \frac{\tilde p(y)q(x\mid y)}{\tilde p(x)q(y\mid x)}\Big)$$

    接受，否则停在 $x$。所得链以 $p=\tilde p/Z$ 为平稳分布，因此只需未归一化的 $\tilde p$。

??? note "证明"
    **要证**：$T(y\mid x)=q(y\mid x)A(y\mid x)$ 关于 $p$ 满足细致平衡。

    **已知**：$\tilde p=Zp$；$A$ 定义中的 $\min$；$y\ne x$ 时转移只经提议核发生。

    **第一步（写出乘积）**：由 $A=\min(1,\cdot)$，有 $\tilde p(x)q(y\mid x)A(y\mid x)=\min\big(\tilde p(x)q(y\mid x),\ \tilde p(y)q(x\mid y)\big)$。

    **第二步（对称性）**：右端交换 $x,y$ 后不变，故 $\tilde p(x)T(y\mid x)=\tilde p(y)T(x\mid y)$，两边同除 $Z$ 即得 $p$ 的细致平衡。

    **结论**：MH 只用 $\tilde p$ 的比值，可直接用于 $p\propto e^{-E(x)}$；提议核对称时接受率退化为 $\min\big(1,\tilde p(y)/\tilde p(x)\big)$。$\square$

实践中先有**预烧期**：从初值跑到接近平衡的样本要丢弃。平衡后的样本服从同一分布但并不独立，相邻样本相关很强，通常每隔若干步取一个（抽稀），或并行跑多条链（常用百条左右）换取独立性。理论只保证收敛，不保证收敛得快。

## 4. Gibbs 采样

把 MH 的提议核设计成「固定其余坐标、只更新一个坐标」，接受率会恒等于 $1$，链的每一步都真的换状态。

!!! abstract "定义 4.1（Gibbs 采样）"
    第 $t$ 轮对 $i=1,\dots,d$ 依次抽

    $$x_i^{(t)}\sim p\big(x_i\mid x_{1:i-1}^{(t)},x_{i+1:d}^{(t-1)}\big).$$

    在给定其余坐标下条件独立的一组坐标可整块同抽，称**块 Gibbs 采样**；隐变量模型交替抽 $p(h\mid x)$ 与 $p(x\mid h)$ 是它的典型形式。

!!! abstract "定理 4.1（Gibbs 是接受率恒为 1 的 MH）"
    以 $q(y\mid x)=p(y_i\mid x_{-i})$、其余坐标不动为提议核，MH 的接受率恒为 $1$。

??? note "证明"
    **要证**：对只在第 $i$ 坐标上不同的 $x,y$，接受率比值等于 $1$。

    **已知**：$y_{-i}=x_{-i}$；$p(x)=p(x_i\mid x_{-i})p(x_{-i})$；提议核 $q(y\mid x)=p(y_i\mid x_{-i})$。

    **第一步（反向提议核）**：因 $y_{-i}=x_{-i}$，有 $q(x\mid y)=p(x_i\mid y_{-i})=p(x_i\mid x_{-i})$。

    **第二步（约分）**：把 $p(y)=p(y_i\mid x_{-i})p(x_{-i})$ 与 $p(x)$ 的同类展开代入比值，四个因子两两相消，比值恒为 $1$。

    **结论**：Gibbs 从不拒绝，但每步只动一个坐标，坐标强相关时移动极小。$\square$

两个二值变量、能量 $E(a,b)=-wab$ 是这个弱点的原型：$P(b=1\mid a=1)=\sigma(w)$，$w$ 大时 $\sigma(w)\approx1$，一旦两个变量同号就几乎不再翻转；而真实边缘上 $a=\pm1$ 各占一半，链却长期停在一个模态里。

## 5. 混合、温度与收敛诊断

MCMC 的样本不是独立样本：链在状态空间里游走，遇到低概率的走廊就慢下来，遇到彼此隔绝的高概率模态可能整段都不出来。这类现象统称**混合慢**，它决定有限步采样能有多可信。

!!! abstract "定义 5.1（混合时间与有效样本量）"
    混合时间 $t_{\mathrm{mix}}$ 是从任意初始分布出发使 $v^{(t)}$ 与 $p$ 的总变差距离降到 $\varepsilon$ 的步数，由谱展开得 $t_{\mathrm{mix}}\approx\ln(1/\varepsilon)\big/\ln(1/|\lambda_2|)$；相关样本的有效样本量为 $n_{\mathrm{eff}}=n\big/\big(1+2\sum_{k\ge1}\rho_k\big)$，$\rho_k$ 是间隔 $k$ 步的自相关。

!!! abstract "定义 5.2（温度与退火）"
    给能量模型加逆温度参数：$p_\beta(x)\propto e^{-\beta E(x)}$，$\beta=1$ 是模型本身，$\beta<1$ 把分布压平（离散状态在 $\beta\to0$ 时趋于均匀），$\beta\to\infty$ 时趋于确定分布。

势垒高度决定跨模态的概率：从一个模态跳到另一个要经过低概率走廊，代价约为 $e^{-\Delta E}$，于是 $\Delta E$ 稍大就实际跳不过去。回火转移先在高温度下漫游再逐步降温；并行回火同时维护多个温度的副本并随机交换状态，让高温副本找到的模态传进低温副本。另一个经验观察是深度有帮助：把 $x$ 编码成 $h$ 后，$h$ 空间的边缘分布往往更均匀、更接近单峰，模态之间的间隔变小。

诊断只能靠启发式：看轨迹图是否还有漂移，算相邻样本的相关与 $n_{\mathrm{eff}}$，用差异很大的初值跑多条链比较链间与链内方差（Gelman–Rubin 思路），检查可验证量的估计是否随链长稳定。理论保证收敛，却不告诉你此刻是否已经收敛。

## 6. 配分函数的估计

无向模型的似然含一个不可算的归一化常数 $Z(\theta)=\sum_x e^{-E(x;\theta)}$。它的麻烦可以绕开：似然梯度里只出现 $\ln Z$ 的导数，而那个导数恰好是模型下的期望。

!!! abstract "定义 6.1（配分函数与对数配分函数）"
    对无向模型，归一化常数与对数似然写成

    $$Z(\theta)=\sum_x e^{-E(x;\theta)},\qquad \ln p(x;\theta)=-E(x;\theta)-\ln Z(\theta).$$

    $\ln Z$ 称**对数配分函数**（负自由能），估计它比估计 $Z$ 本身稳定得多。

!!! abstract "定理 6.1（对数配分函数的梯度只依赖模型样本）"
    $\nabla_\theta\ln Z(\theta)=\mathbb{E}_{p(x;\theta)}\big[-\nabla_\theta E(x;\theta)\big]$。

??? note "推导"
    **要证**：$\ln Z$ 的梯度等于模型分布下负能量梯度的期望。

    **已知**：$Z=\sum_x e^{-E}$ 是有限和，求导可与求和交换；$p(x)=e^{-E}/Z$。

    **第一步（对 $Z$ 求导）**：$\nabla_\theta Z=\sum_x e^{-E}(-\nabla_\theta E)$。

    **第二步（除以 $Z$ 认出期望）**：$\nabla_\theta\ln Z=\frac{\nabla_\theta Z}{Z}=\sum_x p(x)\big(-\nabla_\theta E\big)=\mathbb{E}_p[-\nabla_\theta E]$。

    **结论**：最大似然的梯度是「数据项减模型项」，模型项只需从 $p$ 采样即可估计，这是无向模型训练离不开 MCMC 的原因。$\square$

!!! abstract "定理 6.2（配分函数之比的桥接估计）"
    取两个未归一化分布 $\tilde p_0,\tilde p_1$（如 $\beta=0$ 与 $\beta=1$），设 $\tilde p_0>0$ 于 $\tilde p_1$ 的支撑，$x^{(i)}\sim p_0=\tilde p_0/Z_0$，则

    $$\widehat{\frac{Z_1}{Z_0}}=\frac1n\sum_{i=1}^{n}\frac{\tilde p_1(x^{(i)})}{\tilde p_0(x^{(i)})}$$

    是 $Z_1/Z_0$ 的无偏估计。

??? note "推导"
    **要证**：上述平均的期望等于 $Z_1/Z_0$。

    **已知**：$Z_k=\sum_x\tilde p_k(x)$；$p_0=\tilde p_0/Z_0$；$\tilde p_0>0$ 于 $p_1$ 的支撑。

    **第一步（改写期望）**：$\mathbb{E}_{p_0}\big[\tilde p_1/\tilde p_0\big]=\sum_x\frac{\tilde p_0(x)}{Z_0}\cdot\frac{\tilde p_1(x)}{\tilde p_0(x)}=\frac1{Z_0}\sum_x\tilde p_1(x)$。

    **第二步（认出 $Z_1$）**：右端即 $Z_1/Z_0$，故估计量无偏；但 $\tilde p_1/\tilde p_0$ 的跨度越大，单段估计的方差越大。

    **结论**：两分布相距太远时，沿温度链分段累加 $\ln(Z_1/Z_0)=\sum_k\ln\mathbb{E}_{p_{\beta_k}}\big[\tilde p_{\beta_{k+1}}/\tilde p_{\beta_k}\big]$（退火重要性采样），每段比值接近 $1$，方差才可控；对每段用 Jensen 不等式还得到一个下界。$\square$

直接单样本估 $\ln Z$ 的方差通常大到不可用：$Z$ 是巨量项之和，对数又对尾部极敏感。可行做法是让相邻温度足够接近、每段用 MCMC 采少量样本，再在对数域上累加。

## 例题

!!! example "例 1（样本量与标准误）"
    用 $x\sim U(0,1)$ 的样本估计 $s=\int_0^1x^2\,\mathrm{d}x$。取 $99\%$ 置信区间，半宽不超过 $0.005$ 需要多少样本？

??? note "解答"
    $f(x)=x^2$ 给 $\mathbb{E}[f]=1/3$、$\mathbb{E}[f^2]=1/5$，故

    $$\sigma^2=\frac15-\frac19=\frac4{45}\approx0.0889,\qquad\sigma\approx0.298 .$$

    由定理 1.1，$\mathrm{se}=\sigma/\sqrt n$，半宽 $2.576\,\mathrm{se}\le0.005$ 要求 $\sqrt n\ge2.576\times0.298/0.005\approx153.6$，即 $n\ge2.4\times10^{4}$。半宽再减半需要 $9.6\times10^{4}$ 个样本，这就是 $1/\sqrt n$ 的代价。$\square$

!!! example "例 2（重要性采样的权重与偏差）"
    目标 $p=\mathcal{N}(0,1)$ 下 $s=\mathbb{E}_p[x^2]=1$，但只能从 $q=\mathcal{N}(1,1)$ 采样。取 $x=-0.5,\,0.5,\,1.5$，比较原始估计与自归一化估计。

??? note "解答"
    权 $w(x)=p(x)/q(x)=e^{\,x-1/2}$，故 $w(-0.5)=e^{-1}\approx0.368$、$w(0.5)=1$、$w(1.5)=e\approx2.718$，而 $f(-0.5)=f(0.5)=0.25$、$f(1.5)=2.25$。

    $$\hat s_q=\frac13\big(0.092+0.25+6.116\big)\approx2.15,\qquad \hat s_{\mathrm{SNIS}}=\frac{6.458}{0.368+1+2.718}\approx1.58 .$$

    两者都偏高：$q$ 把样本堆在 $x\approx1$ 附近，而 $w$ 在右尾急剧增大，少数大权重样本主导了平均。自归一化把权重的总波动吸收进分母，缓和了偏差；若真能取 $q^*\propto p\,x^2$，方差会降到零，但 $q^*$ 本身不可采。$\square$

!!! example "例 3（强相关二值模型上的 Gibbs 混合）"
    能量模型 $E(a,b)=-wab$，取 $w=5$、$a,b\in\{\pm1\}$。问：从 $(1,1)$ 出发，Gibbs 采样要多久才可能离开「同号」模态？边缘上 $a=1$ 的概率又是多少？

??? note "解答"
    固定 $a=1$，$b$ 的条件概率由能量差决定：

    $$P(b=1\mid a=1)=\sigma(5)=\frac{1}{1+e^{-5}}\approx0.9933,\qquad P(b=-1\mid a=1)\approx0.0067 .$$

    同理 $P(a=-1\mid b=1)\approx0.0067$。离开该模态要求两个坐标都翻号，单轮概率约 $0.0067^2\approx4.5\times10^{-5}$，即约 $2\times10^{4}$ 轮才发生一次。而精确边缘为 $P(a=1)=\frac{e^{5}+e^{-5}}{2e^{5}+2e^{-5}}=\frac12$：分布本身对称，链在有限时间内却只访问一个模态。可见「边缘正确」与「有限步采样正确」是两件事。$\square$

## 习题

1. 目标 $p(0)=p(1)=0.5$、$f(x)=x$，提议 $q(0)=0.9$、$q(1)=0.1$。样本为 $\{0,0,1\}$，求 $\hat s_q$ 与 $\hat s_{\mathrm{SNIS}}$，并与 $s=0.5$ 比较。

2. 证明：提议核对称即 $q(y\mid x)=q(x\mid y)$ 时，MH 接受率化为 $\min\big(1,\tilde p(y)/\tilde p(x)\big)$；并说明为何此时只需未归一化密度。

3. 在 $\{1,2,3,4\}$ 上取 $\tilde p_0\equiv1$、$\tilde p_1=(1,2,4,1)$。用 $p_0$ 的样本 $\{2,3,3\}$ 估计 $Z_1/Z_0$，与精确值比较并解释偏差来源。

??? note "习题答案"
    **1.** $w(0)=0.556$、$w(1)=5$，故 $\hat s_q=\frac13(0+0+5)\approx1.667$、$\hat s_{\mathrm{SNIS}}=\frac{5}{0.556+0.556+5}\approx0.818$。真值 $0.5$，两者都偏高：三个样本里唯一的高权重样本被放大，说明 $q$ 与 $p|f|$ 失配时小样本极不可靠，自归一化只能部分缓和。

    **2.** 由定理 3.2 的比值，对称提议核给 $q(x\mid y)/q(y\mid x)=1$，比值只剩 $\tilde p(y)/\tilde p(x)$，取 $\min(1,\cdot)$ 即得；$Z$ 在比值中约掉，故不必知道归一化常数。

    **3.** 精确值 $Z_1/Z_0=(1+2+4+1)/4=2$；样本给出 $\frac13(2+4+4)\approx3.33$。偏差源于抽样不覆盖：$x=1$ 没被采到、$x=3$ 被采到两次，而桥接估计的方差由 $\tilde p_1/\tilde p_0$ 的跨度决定，改用中间温度的分布采样可把这个跨度压下去。

## 相关页面

- [概率论基础](../../math/probability/foundations.md)：条件期望、方差分解与极限定理是本页全部误差分析的起点。
- [特征值问题的数值方法](../../math/numerical-linear-algebra/eigenvalue.md)：转移矩阵的谱决定混合速度，Perron–Frobenius 是其理论依据。
- [生成模型](bishop-generative.md)：隐变量模型的边缘似然、无向模型的配分函数都要用本页的估计量。
- [深度网络的训练：正则化、优化与归一化](deep-learning-training.md)：小批量训练把批内样本当作蒙特卡罗样本使用。
- [机器学习与深度学习](index.md)：本区全部页面的阅读顺序。
