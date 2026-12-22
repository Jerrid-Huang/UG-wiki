# 近似推断与配分函数

概率模型一旦引入多层隐变量，后验 $p(h\mid v)$ 就几乎无法精确算出，而最大似然、变分训练都要用到它。本页先把推断写成「在受限分布族中最大化下界」的优化问题，再给出变分推断、最大后验与期望最大化的统一视角，最后说明配分函数为什么是这条路线绕不开的障碍。

!!! tip "前置与后续"
    前置：条件期望、KL 散度与贝叶斯公式见[概率分布与推断](bishop-probabilistic.md)，隐变量模型与混合模型见[生成模型](bishop-generative.md)。
    后续：把下界落到深度生成模型上的做法见[生成模型](bishop-generative.md) 中的变分自编码器，训练时的随机梯度见[深度网络的训练：正则化、优化与归一化](deep-learning-training.md)；本区索引见[机器学习](index.md)。

## 1. 推断与精确推断的代价

给定观测后，后验分布通常高维且各分量相关，直接归一化要枚举所有隐变量配置；只有条件独立时求和才能分离。

!!! abstract "定义 1.1（推断与精确推断）"
    设观测变量 $v$、隐变量 $h=(h_1,\dots,h_n)$、参数 $\theta$，联合分布记为 $p(h,v;\theta)$。**推断**指计算后验以及由它导出的量：

    $$p(h\mid v;\theta)=\frac{p(h,v;\theta)}{\sum_{h'}p(h',v;\theta)},\qquad \mathbb{E}_{p(h\mid v;\theta)}[f(h)].$$

    若这些量能在关于 $n$ 的多项式时间内精确算出，称**精确推断**可行；否则只能给出 $q(h\mid v)\approx p(h\mid v;\theta)$ 并控制误差，称为**近似推断**。$h$ 连续时求和换成积分。

精确推断的核心障碍是分母 $Z(v)=\sum_h p(h,v;\theta)$ 要在全部隐变量配置上求和。

!!! abstract "命题 1.1（隐变量交互使精确推断指数化）"
    设每个 $h_i$ 取 $k$ 个值。若 $p(h\mid v;\theta)$ 不能分解为各分量的乘积，则归一化常数 $Z(v)$ 一般需枚举 $k^n$ 个配置，成本随 $n$ 指数增长。

??? note "证明"
    **要证**：存在隐变量交互时，$Z(v)$ 不能化为逐分量求和的乘积，精确计算一般需遍历 $k^n$ 个配置。

    **已知**：$p(h\mid v;\theta)=p(h,v;\theta)/Z(v)$；$p(h,v;\theta)$ 可写成若干因子之积，每个因子只涉及一部分隐变量。

    **第一步（无交互时求和可分离）**：若 $p(h,v;\theta)$ 可分解为 $\prod_i f_i(h_i,v)$，则 $\sum_h\prod_i f_i(h_i,v)=\prod_i\sum_{h_i}f_i(h_i,v)$，每个分量只需对 $k$ 个状态求和，总成本 $O(nk)$。

    **第二步（有交互时无法分离）**：一旦某个因子涉及 $c$ 个隐变量，$\sum_h$ 就不能写成逐分量乘积，消去这 $c$ 个变量时必须遍历它们的 $k^c$ 个联合状态；当 $c=n$ 时成本回到 $O(k^n)$。

    **结论**：精确推断的代价由隐变量的交互结构决定，最坏情形需遍历 $k^n$ 个配置。$\square$

所以近似推断不是技巧选择，而是模型结构决定的必要退让；下一节先看梯度层面同样的困难。

## 2. 对数似然梯度：正相与负相

无向模型（undirected model）由未归一化分布 $\tilde p(x;\theta)$ 与归一化常数 $Z(\theta)=\sum_x\tilde p(x;\theta)$ 定义：$p(x;\theta)=\tilde p(x;\theta)/Z(\theta)$，其中 $Z$ 也称**配分函数**（partition function）。$Z$ 依赖参数，于是对数似然的梯度多出一项，而这一项恰好是对模型自己样本的期望。

!!! abstract "定理 2.1（对数似然梯度的正相—负相分解）"
    设 $\tilde p(x;\theta)>0$、$Z(\theta)=\sum_x\tilde p(x;\theta)$；带隐变量时把 $x$ 写成 $(h,v)$。则

    $$\nabla_\theta\log p(v;\theta)=\mathbb{E}_{h\sim p(h\mid v;\theta)}\big[\nabla_\theta\log\tilde p(h,v;\theta)\big]-\mathbb{E}_{(h,v)\sim p(h,v;\theta)}\big[\nabla_\theta\log\tilde p(h,v;\theta)\big].$$

    第一项称**正相**，期望对给定观测的后验取；第二项称**负相**，期望对模型的联合分布取。

??? note "推导"
    **目标**：推出上述分解式，并分别认出正相与负相。

    **已知**：$p(v;\theta)=\sum_h\tilde p(h,v;\theta)/Z(\theta)$；$Z(\theta)=\sum_{h,v}\tilde p(h,v;\theta)$；$\tilde p>0$，故可写 $\tilde p=e^{\log\tilde p}$；求和与求导可交换。

    **第一步（正相）**：由归一化式，

    $$\nabla_\theta\log p(v;\theta)=\nabla_\theta\log\sum_h\tilde p(h,v;\theta)-\nabla_\theta\log Z(\theta),$$

    第一项等于 $\frac{\sum_h\nabla_\theta\tilde p(h,v)}{\sum_h\tilde p(h,v)}=\sum_h\frac{\tilde p(h,v)}{\sum_{h'}\tilde p(h',v)}\nabla_\theta\log\tilde p(h,v)$，即 $\mathbb{E}_{h\sim p(h\mid v;\theta)}[\nabla_\theta\log\tilde p(h,v;\theta)]$。

    **第二步（负相）**：对 $Z$ 求导并代入归一化形式，

    $$\nabla_\theta\log Z(\theta)=\frac{\nabla_\theta Z(\theta)}{Z(\theta)}=\sum_{h,v}\frac{\tilde p(h,v;\theta)}{Z(\theta)}\nabla_\theta\log\tilde p(h,v;\theta)=\mathbb{E}_{(h,v)\sim p(h,v;\theta)}\big[\nabla_\theta\log\tilde p(h,v;\theta)\big].$$

    **结论**：两式相减即得分解式；正相抬高数据点的未归一概率，负相压低模型样本上的未归一概率，两者之差才是似然的真实梯度。$\square$

正相通常有闭式或可用后验采样估计，负相则要从模型联合分布采样；这一不对称是无向模型训练的核心困难。

## 3. 变分推断与证据下界

后验算不出来时，不再要求准确的后验，而是在一个容易处理的分布族里找最接近的那个。写下来就是优化问题：最大化一个下界，它与对数似然的差正好是 $q$ 到后验的距离。

!!! abstract "定义 3.1（变分分布与证据下界）"
    取由参数 $\phi$ 控制的分布族 $q_\phi(h\mid v)$（典型取法是各分量独立的乘积分布）。**证据下界**（evidence lower bound，ELBO）定义为

    $$\mathcal{L}(v,\theta,q_\phi)=\mathbb{E}_{q_\phi}\Big[\log\frac{p(h,v;\theta)}{q_\phi(h\mid v)}\Big]=\mathbb{E}_{q_\phi}[\log p(h,v;\theta)]+H(q_\phi),$$

    其中 $H(q)=-\mathbb{E}_q[\log q]$ 是熵；$q$ 与后验的差距用 KL 散度（Kullback–Leibler divergence）$\mathrm{KL}(q\|p)=\mathbb{E}_q[\log(q/p)]$ 度量。**变分推断**（variational inference）指在族内求 $\max_\phi\mathcal{L}$，把得到的 $q_\phi$ 当作后验的近似。

$\mathcal{L}$ 的第一项是解释数据的期望，第二项是熵；熵阻止 $q$ 退化成点质量，从而保留一部分不确定度。

!!! abstract "定理 3.1（ELBO 是边缘似然的下界，间隙为 KL）"
    对任意分布 $q(h\mid v)$，

    $$\log p(v;\theta)=\mathcal{L}(v,\theta,q)+\mathrm{KL}\big(q(h\mid v)\,\|\,p(h\mid v;\theta)\big)\ \ge\ \mathcal{L}(v,\theta,q),$$

    等号当且仅当 $q(h\mid v)=p(h\mid v;\theta)$。故固定 $\theta$ 时 $q$ 的最优解就是真后验；族受限时只能近似，但下界仍有效。

??? note "推导"
    **目标**：推出 $\log p(v;\theta)-\mathcal{L}(v,\theta,q)=\mathrm{KL}(q\|p(h\mid v;\theta))$，从而 $\mathcal{L}\le\log p(v;\theta)$。

    **已知**：$p(h,v;\theta)=p(h\mid v;\theta)p(v;\theta)$；$q$ 归一；$\mathrm{KL}(q\|p)=\mathbb{E}_q[\log q-\log p]\ge0$，取等当且仅当 $q=p$。

    **第一步（拆联合分布）**：把 $p(h,v;\theta)=p(h\mid v;\theta)p(v;\theta)$ 代入 $\mathcal{L}$，得

    $$\mathcal{L}=\mathbb{E}_q[\log p(h\mid v;\theta)]+\log p(v;\theta)-\mathbb{E}_q[\log q]=\log p(v;\theta)-\mathbb{E}_q\big[\log q-\log p(h\mid v;\theta)\big].$$

    **第二步（认出 KL）**：末项正是 $\mathrm{KL}(q\|p(h\mid v;\theta))$，移项得分解式；由 KL 非负得 $\mathcal{L}\le\log p(v;\theta)$，取等当且仅当 $q$ 等于后验。

    **结论**：最大化 ELBO 与最小化「$q$ 到后验的 KL」是同一件事；这就是把推断写成优化的依据。$\square$

族越大、$q$ 越灵活，间隙越小；取乘积族（均场，mean field）时，间隙正好反映被舍弃的隐变量相关性。

## 4. 最大后验推断：把后验压成一点

很多场合只需要最可能的配置，不必知道归一化常数：$h^{*}=\arg\max_h p(h\mid v;\theta)=\arg\max_h p(h,v;\theta)$。但若把它当后验的替代，就只保留一个点，丢掉全部宽度。

!!! abstract "定义 4.1（MAP 推断）"
    **最大后验估计**（maximum a posteriori，MAP）求

    $$h^{*}=\arg\max_h p(h\mid v;\theta)=\arg\max_h p(h,v;\theta),$$

    右端相等是因为分母 $p(v;\theta)$ 与 $h$ 无关。配稀疏先验时 $h^{*}$ 就是稀疏编码（sparse coding）中的稀疏码。

MAP 只需要未归一化的联合分布，因此 $p(v;\theta)$ 不可算时仍可用于解码或特征提取；代价是没有不确定度。

!!! abstract "命题 4.1（MAP 是退化族上的 ELBO 最优解）"
    在只含点质量的族 $\mathcal{Q}_{\mathrm{pt}}=\{q:q(h\mid v)=\delta(h-h_0)\}$ 上，

    $$\max_{q\in\mathcal{Q}_{\mathrm{pt}}}\mathcal{L}(v,\theta,q)=\log p(h^{*},v;\theta),\qquad \log p(v;\theta)-\mathcal{L}=-\log p(h^{*}\mid v;\theta)\ \ge\ 0,$$

    最优的 $h_0$ 正是 $h^{*}$。

??? note "推导"
    **目标**：点质量族上 ELBO 的最大值等于 $\log p(h^{*},v;\theta)$，且间隙为 $-\log p(h^{*}\mid v;\theta)$。

    **已知**：点质量的熵为零；$\mathbb{E}_\delta[f(h)]=f(h_0)$；定理 3.1 的分解；$p(h,v)=p(h\mid v)p(v)$。

    **第一步（代入点质量）**：$q=\delta(h-h_0)$ 时 $H(q)=0$，故 $\mathcal{L}=\log p(h_0,v;\theta)$；对 $h_0$ 取最大得 $\log p(h^{*},v;\theta)$，正与 MAP 的目标一致。

    **第二步（读出间隙）**：由定理 3.1，间隙 $\mathrm{KL}(\delta(h-h^{*})\|p(h\mid v;\theta))=-\log p(h^{*}\mid v;\theta)$，后验越集中它越小。

    **结论**：MAP 相当于把 $q$ 限制在点质量上再最大化 ELBO；丢弃的是后验宽度，后验弥散时这个代价按 $-\log p(h^{*}\mid v)$ 增长。$\square$

所以 MAP 与变分推断只有变分族的差别：点质量族丢宽度，乘积族丢相关性。

## 5. 期望最大化的变分视角

若后验恰好可算，交替最大化 ELBO 就得到期望最大化（expectation–maximization，EM）：E 步把 $q$ 取成当前参数下的精确后验，M 步固定 $q$ 抬高 $\theta$。从变分角度看，EM 只是「$q$ 与 $\theta$ 上的坐标上升」。

!!! abstract "定理 5.1（EM 是 ELBO 上的坐标上升）"
    设第 $t$ 轮参数为 $\theta^{(t)}$，E 步取 $q_t(h\mid v)=p(h\mid v;\theta^{(t)})$，M 步取 $\theta^{(t+1)}=\arg\max_\theta\mathcal{L}(v,\theta,q_t)$，则

    $$\log p(v;\theta^{(t+1)})\ \ge\ \mathcal{L}(v,\theta^{(t+1)},q_t)\ \ge\ \mathcal{L}(v,\theta^{(t)},q_t)=\log p(v;\theta^{(t)}),$$

    即每轮都不降低对数似然。

??? note "证明"
    **要证**：每轮 E 步与 M 步之后 $\log p(v;\theta)$ 不降。

    **已知**：定理 3.1 的分解；E 步取当前参数下的后验；M 步在 $q$ 固定时最大化 $\theta$。

    **第一步（E 步让下界贴合）**：$q_t$ 等于后验时 KL 为零，故 $\mathcal{L}(v,\theta^{(t)},q_t)=\log p(v;\theta^{(t)})$。这一步要求精确后验，也就是要求精确推断——这正是变分推断要替换的地方。

    **第二步（M 步抬高下界）**：M 步使 $\mathcal{L}(v,\theta^{(t+1)},q_t)\ge\mathcal{L}(v,\theta^{(t)},q_t)$；再由定理 3.1，$\log p(v;\theta^{(t+1)})=\mathcal{L}(v,\theta^{(t+1)},q_t)+\mathrm{KL}(q_t\|p(h\mid v;\theta^{(t+1)}))\ge\mathcal{L}(v,\theta^{(t+1)},q_t)$。

    **结论**：EM 是坐标上升，单调不降但不保证全局最优；把 E 步换成「在受限族内最大化 $\mathcal{L}$」、M 步不变，就得到变分 EM，此时下界不再贴紧似然，间隙非零。$\square$

M 步的目标只是 $\sum_i\mathbb{E}_{q_i}[\log p(h,v^{(i)};\theta)]$，与熵项无关；熵只用来在 E 步选 $q$。

## 6. 配分函数：变分表示与近似困难

无向模型的归一化常数 $Z(\theta)=\sum_x\tilde p(x;\theta)$ 是整条路线的核心障碍：训练负相要从 $p(x;\theta)$ 采样，评估模型又要算 $\log p(x;\theta)$，两者都依赖 $Z$。它与 ELBO 同出一源：都是对 $\log$ 里的和式用 Jensen 不等式，只是作用对象从隐变量边缘化换成了变量归一化。

!!! abstract "定理 6.1（配分函数的变分表示）"
    设 $\tilde p(x;\theta)>0$、$Z(\theta)=\sum_x\tilde p(x;\theta)$。则

    $$\log Z(\theta)=\max_{q}\Big\{\mathbb{E}_{q(x)}\big[\log\tilde p(x;\theta)\big]+H(q)\Big\},$$

    上确界在 $q(x)=p(x;\theta)=\tilde p(x;\theta)/Z(\theta)$ 处取到；对任意 $q$，花括号内都是 $\log Z(\theta)$ 的下界。

??? note "推导"
    **目标**：对任意 $q$ 证明 $\mathbb{E}_q[\log\tilde p]+H(q)\le\log Z$，且 $q$ 取真分布时取等。

    **已知**：$Z=\sum_x\tilde p(x)$；$q$ 归一；$\log$ 是凹函数，故 $\log\mathbb{E}_q[g]\ge\mathbb{E}_q[\log g]$；$\mathrm{KL}(q\|p)\ge0$，取等当且仅当 $q=p$。

    **第一步（Jensen 给下界）**：把 $Z$ 写成对 $q$ 的期望，

    $$\log Z=\log\sum_x q(x)\frac{\tilde p(x)}{q(x)}\ \ge\ \sum_x q(x)\log\frac{\tilde p(x)}{q(x)}=\mathbb{E}_q[\log\tilde p(x)]+H(q).$$

    **第二步（等号条件）**：左边减右边恰为 $\mathrm{KL}(q\|p(x;\theta))$，由 KL 非负且 $q=p$ 时为零，故花括号的上确界为 $\log Z(\theta)$。

    **结论**：$\log Z$ 是一切下界（对可选的 $q$）的上确界；它与 ELBO 是同一不等式在不同层面的应用。$\square$

理论上很美，实用上有四重困难：

- **上确界不可达**：能用的只是受限族，得到的只是下界；间隙是 KL，乘积族还会系统低估隐变量相关性，层数一多就松得失去意义。
- **重要性采样（importance sampling）会失效**：取 $M$ 个样本 $x_m\sim q$，$\hat Z=\frac1M\sum_{m=1}^{M}\tilde p(x_m)/q(x_m)$ 本身无偏，但 $\log\hat Z$ 经 Jensen 系统性偏低，且相对方差随 $\mathrm{KL}(q\|p)$ 指数增长，高维下几乎所有样本都落在概率质量之外。
- **退火重要性采样只是缓解**：沿几何路径 $\tilde p_t\propto\tilde p^{\beta_t}q^{1-\beta_t}$（$\beta_t$ 由 0 增到 1）把方差摊到一串中间分布上，估出的是两个配分函数之比，拼出 $\log Z$ 仍是方差与偏差的折中。
- **正负相难度不对称**：给定观测后条件独立的部分让正相有闭式，负相却必须从模型联合分布采样；混合慢的模型上马尔可夫链蒙特卡罗（Markov chain Monte Carlo，MCMC）给不出可信的负相，只能改用有偏的短链近似。

还有一处容易混淆：定义 3.1 用的是已归一化的 $p(h,v;\theta)$，$\log Z(\theta)$ 已被吸收进目标，训练时不必显式估计它；一旦改用未归一形式 $\mathbb{E}_q[\log\tilde p(h,v)]+H(q)$ 去比较不同模型，就必须正面处理 $Z(\theta)$。这就是有些模型能与配分函数「擦肩而过」、有些模型必须与之面对的原因。

## 例题

!!! example "例 2.1（正相与负相的一次梯度）"
    一个可见单元 $v\in\{0,1\}$ 与一个隐单元 $h\in\{0,1\}$，未归一联合分布 $\tilde p(v,h)=e^{wvh}$，取 $w=1$、偏置全为零。求 $\nabla_w\log p(v=1)$ 的正相与负相。

??? note "解答"
    **求解**：$\nabla_w\log p(v=1)$ 的两项。

    $Z=1+1+1+e=3+e=5.7183$，故 $p(v=1)=(1+e)/Z=0.6502$。

    正相：给定 $v=1$ 时 $p(h=1\mid v=1)=e/(1+e)=0.7311$，即 $\mathbb{E}[vh\mid v=1]=0.7311$。

    负相：$\mathbb{E}_{p(v,h)}[vh]=p(v=1,h=1)=e/Z=0.4754$。

    故 $\nabla_w\log p(v=1)=0.7311-0.4754=0.2557$。正相只需条件分布，这里还有闭式；负相要求从模型联合分布取期望，一般只能采样。

!!! example "例 6.1（二值变量的精确后验、均场固定点与间隙）"
    取 $x=(h_1,h_2)$，其中 $h_1,h_2\in\{0,1\}$，未归一联合分布为 $\tilde p(x)=e^{\,h_1+2h_2+3h_1h_2}$。求精确归一化常数与各状态概率、均场假设 $q=q_1(h_1)q_2(h_2)$ 的固定点，并比较两种 $q$ 给出的 $\log Z$ 下界。

??? note "解答"
    **求解**：$Z$、各状态概率、均场固定点与两种 $q$ 的 $\log Z$ 下界。

    四个状态的未归一值是 $1,\ e,\ e^{2},\ e^{6}$，即 $1,\,2.7183,\,7.3891,\,403.4288$，故 $Z=414.536$、$\log Z=6.0272$。归一后 $p(h_1=1,h_2=1)=0.9732$，边缘为 $p(h_1=1)=0.9798$、$p(h_2=1)=0.9910$。

    均场下 $\mathbb{E}_q[\log\tilde p]=q_1+2q_2+3q_1q_2$，熵为两个二元熵之和；令偏导为零得固定点方程 $q_1=\sigma(1+3q_2)$、$q_2=\sigma(2+3q_1)$（$\sigma$ 为 logistic 函数），从 $0.5$ 出发迭代收敛到 $q_1=0.9816$、$q_2=0.9929$。此时 $\mathcal{L}=6.0252$，间隙 $\mathrm{KL}(q\|p)=0.0019$。

    若把 $q$ 换成点质量 $\delta(x-(1,1))$，则 $\mathcal{L}=\log\tilde p(1,1)=6$，间隙 $0.0272$，是均场间隙的十余倍。保留边缘而舍弃相关的代价，远小于彻底丢弃后验宽度。

## 习题

1. 在例 6.1 的模型上，先把 $q_2$ 固定在 $0.5$、只更新 $q_1$，得到的一步固定点方程是什么？该值与精确边缘 $p(h_1=1)=0.9798$ 相比偏高还是偏低？说明迭代到收敛后为何又会偏高。
2. 设 $\hat Z=\frac1M\sum_m\tilde p(x_m)/q(x_m)$ 为重要性采样估计，其中 $x_m\sim q$。证明 $\mathbb{E}[\hat Z]=Z$ 而 $\mathbb{E}[\log\hat Z]\le\log Z$，并说明这个偏差如何影响用配分函数比较两个模型。

??? note "习题答案"
    **1.** 一步方程是 $q_1=\sigma(1+3\cdot0.5)=\sigma(2.5)=0.9241$，低于 $0.9798$：此时 $q_2$ 还停在中点，交互项被低估。迭代收敛后 $q_1=0.9816$ 反而偏高，因为均场把 $\mathbb{E}[h_1h_2]$ 换成 $\mathbb{E}[h_1]\mathbb{E}[h_2]$，丢掉了正相关；而最小化 $\mathrm{KL}(q\|p)$ 又把 $q$ 推向众数、压低熵，边缘因此被推得更极端。

    **2.** 每个样本的期望为 $\sum_x q(x)\tilde p(x)/q(x)=Z$，故 $\mathbb{E}[\hat Z]=Z$。$\log$ 是凹函数，Jensen 给出 $\mathbb{E}[\log\hat Z]\le\log Z$，间隙随 $\hat Z$ 的相对方差增大。方差大时 $\log\hat Z$ 系统性偏低，而低估量随 $\mathrm{KL}(q\|p)$ 增长，于是模型比较会偏向「$q$ 与 $p$ 更接近」的那个模型，而不是对数似然真的更高的那个。

## 相关页面

- [概率分布与推断](bishop-probabilistic.md)：条件期望、KL 散度与贝叶斯公式；本页所有下界都建立在这些工具上。
- [生成模型](bishop-generative.md)：隐变量模型、EM 与变分自编码器；本页的 ELBO 与均场在那里落到具体模型。
- [深度网络的训练：正则化、优化与归一化](deep-learning-training.md)：随机梯度、正则化与训练调参；变分目标最终由这些优化器求解。
- [概率论基础](../../math/probability/foundations.md)：条件分布、期望与独立性的严格定义。
- [机器学习](index.md)：本区各页面的阅读顺序。
