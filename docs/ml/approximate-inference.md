# 近似推断与配分函数

概率模型一旦引入多层隐变量，后验 $p(h\mid v)$ 就几乎无法精确算出，而最大似然、EM 与变分训练都要用到它。本页把「算后验」改写成「最大化一个下界」的优化问题，由此得到变分推断、ELBO、MAP 推断与 EM 的统一视角，并说明归一化常数为什么是这条路线绕不开的障碍。

!!! tip "前置与后续"
    前置：条件期望、KL 散度与贝叶斯公式见[概率分布与推断](bishop-probabilistic.md)，隐变量模型与混合模型见[生成模型](bishop-generative.md)。后续：把下界用到深度生成模型上的做法见[生成模型](bishop-generative.md) 中的变分自编码器，训练时的随机梯度见[深度学习训练](deep-learning-training.md)，全站页面索引见[机器学习与深度学习](index.md)。

## 1. 推断的两种形态：精确与近似

**推断**指在给定观测 $v$ 与参数 $\theta$ 之后，计算隐变量 $h$ 的后验分布或关于它的期望。要求这个分布本身算得准确，称为**精确推断**；只要求出一个足够接近的 $q(h\mid v)$ 并知道误差量级，称为**近似推断**。

少数模型确实可解：只有一层隐变量、且给定观测后各隐变量条件独立时（受限玻尔兹曼机、概率 PCA 都属于这一类），求和可以逐因子分离，成本只有 $O(nk)$ 量级。多层模型一旦在隐变量之间加上直接连边，或让两个隐变量成为同一观测单元的共同父节点，这种分离就消失了。

!!! abstract "定义 1.1（推断与精确推断）"
    设观测变量 $v$、隐变量 $h=(h_1,\dots,h_n)$、参数 $\theta$，联合分布记为 $p(h,v;\theta)$。**推断**指计算后验以及由它导出的量：

    $$p(h\mid v;\theta)=\frac{p(h,v;\theta)}{\sum_{h'}p(h',v;\theta)},\qquad \mathbb{E}_{p(h\mid v;\theta)}[f(h)].$$

    若这些量能在关于 $n$ 的多项式时间内精确算出，称**精确推断**可行；否则只能做**近似推断**，即给出 $q(h\mid v)\approx p(h\mid v;\theta)$ 并控制其误差。（$h$ 连续时求和换成积分。）

!!! abstract "命题 1.2（隐变量交互使精确推断指数化）"
    设每个 $h_i$ 取 $k$ 个值。若 $h$ 的各分量在给定 $v$ 后不独立，则计算归一化常数 $\sum_h p(h,v;\theta)$ 一般需枚举 $k^{n}$ 个配置；用变量消去法时成本为 $O(nk^{w+1})$，其中 $w$ 为模型的树宽，而在多层模型中 $w$ 随层数增长。

??? note "推导（命题 1.2）"
    **要证**：隐变量之间存在交互时，归一化常数不能分解为逐因子的乘积，故精确计算的成本随 $n$ 指数增长。

    **已知**：(1) $p(h\mid v)=\tilde p(h,v)/Z(v)$，其中 $Z(v)=\sum_h\tilde p(h,v)$；(2) $\tilde p$ 可分解为若干因子之积，每个因子只涉及一个团内的变量。

    **第一步（无交互时求和可分离）**：若 $\tilde p(h,v)=\prod_i f_i(h_i,v)$，则 $\sum_h\prod_i f_i=\prod_i\sum_{h_i}f_i(h_i,v)$，每个因子只需对 $k$ 个状态求和，总成本 $O(nk)$。受限玻尔兹曼机可解正是这个原因：给定观测时它的隐层条件独立。

    **第二步（有交互时无法分离）**：一旦某个因子涉及 $c$ 个隐变量，$\sum_h$ 就不能再写成逐变量的乘积，消去这 $c$ 个变量时必须遍历它们的 $k^{c}$ 个联合状态；把多层结构与观测激活的路径一并计入，最坏情形下 $c$ 达到 $n$，成本回到 $O(k^{n})$。

    **结论**：精确推断的代价由隐变量的交互结构决定，而深层模型的交互几乎总是给出指数级的树宽。$\square$

## 2. 对数似然梯度：正相与负相

无向模型由未归一分布 $\tilde p(x;\theta)$ 加一个归一化常数定义：$p(x;\theta)=\tilde p(x;\theta)/Z(\theta)$。麻烦在于 $Z(\theta)$ 也依赖参数，于是对数似然的梯度多出一项，而这一项恰好是对模型自己样本的期望。

把两项分开看，就是在能量视角下「压低数据点的能量、抬高模型样本的能量」：前者让数据容易被解释，后者防止模型对一切状态都给出高概率。

!!! abstract "定理 2.1（对数似然梯度的正相—负相分解）"
    设 $\tilde p(x;\theta)>0$、$Z(\theta)=\sum_x\tilde p(x;\theta)$；带隐变量时把 $x$ 写成 $(h,v)$。则

    $$\nabla_\theta\log p(v;\theta)=\mathbb{E}_{h\sim p(h\mid v;\theta)}\big[\nabla_\theta\log\tilde p(h,v;\theta)\big]-\mathbb{E}_{(h,v)\sim p(h,v;\theta)}\big[\nabla_\theta\log\tilde p(h,v;\theta)\big].$$

    第一项称为**正相**，期望对给定观测的后验取；第二项称为**负相**，期望对模型的联合分布取。

??? note "证明（定理 2.1）"
    **要证**：上述分解式成立。

    **已知**：(1) $p(v;\theta)=\sum_h\tilde p(h,v;\theta)/Z(\theta)$；(2) $Z(\theta)=\sum_{h,v}\tilde p(h,v;\theta)$；(3) $\tilde p>0$，故可写 $\tilde p=e^{\log\tilde p}$；(4) 求和与求导可交换（$\tilde p$ 及其参数梯度有可积的界）。

    **第一步（正相是对数据后验的期望）**：由 (1)，

    $$\nabla_\theta\log p(v;\theta)=\nabla_\theta\log\sum_h\tilde p(h,v;\theta)-\nabla_\theta\log Z(\theta),$$

    其中第一项等于 $\dfrac{\sum_h\nabla_\theta\tilde p(h,v)}{\sum_h\tilde p(h,v)}=\sum_h\dfrac{\tilde p(h,v)}{\sum_{h'}\tilde p(h',v)}\nabla_\theta\log\tilde p(h,v)$，即 $\mathbb{E}_{h\sim p(h\mid v;\theta)}[\nabla_\theta\log\tilde p(h,v;\theta)]$。

    **第二步（负相是对模型样本的期望）**：对 $Z$ 用 (2)(3)，

    $$\nabla_\theta\log Z(\theta)=\frac{\nabla_\theta Z(\theta)}{Z(\theta)}=\sum_{h,v}\frac{\tilde p(h,v;\theta)}{Z(\theta)}\nabla_\theta\log\tilde p(h,v;\theta)=\mathbb{E}_{(h,v)\sim p(h,v;\theta)}\big[\nabla_\theta\log\tilde p(h,v;\theta)\big].$$

    **结论**：两式相减即得分解式；正相抬高数据上的未归一概率，负相压低模型样本上的未归一概率，两者之差才是似然的真实梯度。$\square$

## 3. 变分推断与证据下界

后验算不出来时，最自然的退让是「不再要求准确的后验，而是在一个容易处理的分布族里找最接近的那个」。这个想法一旦写下来就变成了优化问题：最大化一个下界，而该下界与对数似然的差正好是 $q$ 到后验的距离。

!!! abstract "定义 3.1（变分分布与证据下界）"
    取由参数 $\phi$ 控制的分布族 $q_\phi(h\mid v)$（典型取法是各分量独立的乘积分布）。**证据下界**（ELBO，又称变分自由能）定义为

    $$\mathcal{L}(v,\theta,q_\phi)=\mathbb{E}_{q_\phi}\Big[\log\frac{p(h,v;\theta)}{q_\phi(h\mid v)}\Big]=\mathbb{E}_{q_\phi}[\log p(h,v;\theta)]+H(q_\phi),$$

    其中 $H(q)=-\mathbb{E}_q[\log q]$ 是熵。**变分推断**指在族内求 $\max_\phi\mathcal{L}$，把得到的 $q_\phi$ 当作后验的近似。

!!! abstract "定理 3.2（ELBO 是边缘似然的下界，间隙为 KL）"
    对任意分布 $q(h\mid v)$，

    $$\log p(v;\theta)=\mathcal{L}(v,\theta,q)+\mathrm{KL}\big(q(h\mid v)\,\|\,p(h\mid v;\theta)\big)\ \ge\ \mathcal{L}(v,\theta,q),$$

    等号当且仅当 $q(h\mid v)=p(h\mid v;\theta)$。故固定 $\theta$ 时 $q$ 的最优解就是真后验；族受限制时只能近似，但下界仍然有效。

??? note "推导（定理 3.2）"
    **要证**：$\log p(v;\theta)-\mathcal{L}(v,\theta,q)=\mathrm{KL}\big(q\,\|\,p(h\mid v;\theta)\big)$，从而 $\mathcal{L}\le\log p(v;\theta)$。

    **已知**：(1) $p(h,v;\theta)=p(h\mid v;\theta)p(v;\theta)$；(2) $q$ 归一，$\sum_h q(h\mid v)=1$；(3) $\mathrm{KL}(q\|p)=\mathbb{E}_q[\log q-\log p]\ge0$，取等当且仅当 $q=p$。

    **第一步（把联合拆成后验乘似然）**：把 (1) 代入 $\mathcal{L}$，得

    $$\mathcal{L}=\mathbb{E}_q[\log p(h\mid v;\theta)]+\log p(v;\theta)-\mathbb{E}_q[\log q]=\log p(v;\theta)-\mathbb{E}_q\big[\log q-\log p(h\mid v;\theta)\big].$$

    **第二步（认出 KL 并取不等式）**：末项正是 $\mathrm{KL}\big(q\,\|\,p(h\mid v;\theta)\big)$，移项即得分解式；由 (3) 它非负，故 $\mathcal{L}\le\log p(v;\theta)$，取等当且仅当 $q$ 等于后验。

    **结论**：最大化 ELBO 与最小化「$q$ 到后验的 KL」是同一件事，这就是把推断写成优化的依据。$\square$

于是下界的紧度有一个明确的度量：族越大、$q$ 越灵活，间隙越小；取乘积族（均场）时，间隙正好反映被舍弃的隐变量相关性。熵项则起反作用——它阻止 $q$ 退化成点质量，从而保留了一部分不确定度。

## 4. MAP 推断：把后验压成一点

很多场合只需要最可能的那个配置，而不是整个分布：$h^{*}=\arg\max_h p(h\mid v)$。这本身是精确的「众数」计算，但若把它当成后验的替代品，它就是一个极端的近似——只保留一个点，丢掉全部宽度。

!!! abstract "定义 4.1（MAP 推断）"
    **最大后验推断**（MAP）求

    $$h^{*}=\arg\max_h p(h\mid v;\theta)=\arg\max_h p(h,v;\theta),$$

    右端的相等是因为分母 $p(v;\theta)$ 与 $h$ 无关。它给出唯一的最可能配置；配稀疏先验时得到的 $h^{*}$ 就是稀疏编码里的稀疏码，可用它代替后验样本参与后续学习。

!!! abstract "命题 4.2（MAP 是退化族上的 ELBO 最优解）"
    在只含点质量的族 $\mathcal{Q}_{\mathrm{pt}}=\{q:q(h\mid v)=\delta(h-h_0)\}$ 上，

    $$\max_{q\in\mathcal{Q}_{\mathrm{pt}}}\mathcal{L}(v,\theta,q)=\log p(h^{*},v;\theta),\qquad \log p(v;\theta)-\mathcal{L}=-\log p(h^{*}\mid v;\theta)\ \ge\ 0,$$

    最优的 $h_0$ 正是 $h^{*}$。

??? note "推导（命题 4.2）"
    **要证**：点质量族上 ELBO 的最大值等于 $\log p(h^{*},v;\theta)$，且间隙为 $-\log p(h^{*}\mid v;\theta)$。

    **已知**：(1) 点质量的熵为零；(2) $\mathbb{E}_\delta[f(h)]=f(h_0)$；(3) 定理 3.2 的分解；(4) $p(h,v)=p(h\mid v)p(v)$。

    **第一步（代入点质量）**：$q=\delta(h-h_0)$ 时 $H(q)=0$，故 $\mathcal{L}=\log p(h_0,v;\theta)$；对 $h_0$ 取最大即得 $\log p(h^{*},v;\theta)$，这恰好是 MAP 的目标函数。

    **第二步（读出间隙）**：由 (3)(4)，间隙等于 $\mathrm{KL}\big(\delta(h-h^{*})\,\|\,p(h\mid v;\theta)\big)=-\log p(h^{*}\mid v;\theta)$，后验越集中它越小。

    **结论**：MAP 相当于把 $q$ 限制在点质量上再最大化 ELBO，丢弃的是后验的宽度；后验弥散时这个近似的代价按 $-\log p(h^{*}\mid v)$ 增长。$\square$

## 5. EM 的变分视角

若后验恰好可算，那么交替最大化 ELBO 就给出一个经典算法：E 步把 $q$ 取成当前参数下的精确后验，M 步在 $q$ 固定时抬高 $\theta$。从变分角度看，EM 只是「$q$ 与 $\theta$ 上的坐标上升」，并没有引入新的目标。

!!! abstract "定理 5.1（EM 是 ELBO 上的坐标上升）"
    设第 $t$ 轮参数为 $\theta^{(t)}$，E 步取 $q_t(h\mid v)=p(h\mid v;\theta^{(t)})$，M 步取 $\theta^{(t+1)}=\arg\max_\theta\mathcal{L}(v,\theta,q_t)$，则

    $$\log p(v;\theta^{(t+1)})\ \ge\ \mathcal{L}(v,\theta^{(t+1)},q_t)\ \ge\ \mathcal{L}(v,\theta^{(t)},q_t)=\log p(v;\theta^{(t)}),$$

    即每轮都不降低对数似然。

??? note "证明（定理 5.1）"
    **要证**：每轮 E 步与 M 步之后 $\log p(v;\theta)$ 不降。

    **已知**：(1) 定理 3.2 的分解；(2) E 步把 $q$ 取成当前参数下的后验；(3) M 步在 $q$ 固定时最大化 $\theta$。

    **第一步（E 步让下界贴合）**：$q_t$ 等于后验时 KL 为零，故 $\mathcal{L}(v,\theta^{(t)},q_t)=\log p(v;\theta^{(t)})$。这一步要求精确后验，也就是要求精确推断——这正是变分推断要替换的地方。

    **第二步（M 步抬高下界，再用 KL 非负收尾）**：M 步使 $\mathcal{L}(v,\theta^{(t+1)},q_t)\ge\mathcal{L}(v,\theta^{(t)},q_t)$；又由 (1)，$\log p(v;\theta^{(t+1)})=\mathcal{L}(v,\theta^{(t+1)},q_t)+\mathrm{KL}\big(q_t\,\|\,p(h\mid v;\theta^{(t+1)})\big)\ge\mathcal{L}(v,\theta^{(t+1)},q_t)$。

    **结论**：EM 是坐标上升，单调不降但不保证全局最优；把 E 步换成「在受限族内最大化 $\mathcal{L}$」、M 步不变，就得到变分 EM，此时第一步的等号失效，下界不再贴紧似然。$\square$

## 6. 配分函数：近似及其困难

无向模型的归一化常数 $Z(\theta)=\sum_x\tilde p(x;\theta)$ 是整条路线上的核心障碍：训练时的负相要从 $p(x;\theta)$ 采样，评估模型时又要算 $\log p(x;\theta)$，两者都要求 $Z$。它与前面的 ELBO 同出一源——都是对 $\log$ 里的和式用 Jensen 不等式，只是作用的对象从「$h$ 的边缘化」换成了「$x$ 的归一化」。

!!! abstract "定理 6.1（配分函数的变分表示）"
    设 $\tilde p(x;\theta)>0$、$Z(\theta)=\sum_x\tilde p(x;\theta)$。则

    $$\log Z(\theta)=\max_{q}\Big\{\mathbb{E}_{q(x)}\big[\log\tilde p(x;\theta)\big]+H(q)\Big\},$$

    上确界在 $q(x)=p(x;\theta)=\tilde p(x;\theta)/Z(\theta)$ 处取到；对任意 $q$，花括号里的量都是 $\log Z(\theta)$ 的下界。

??? note "推导（定理 6.1）"
    **要证**：对任意 $q$ 有 $\mathbb{E}_q[\log\tilde p]+H(q)\le\log Z$，且 $q$ 取真分布时取等。

    **已知**：(1) $Z=\sum_x\tilde p(x)$；(2) $q$ 归一；(3) $\log$ 是凹函数，故 $\log\mathbb{E}_q[g]\ge\mathbb{E}_q[\log g]$；(4) $\mathrm{KL}(q\|p)\ge0$，取等当且仅当 $q=p$。

    **第一步（Jensen 给下界）**：把 $Z$ 写成对 $q$ 的期望，

    $$\log Z=\log\sum_x q(x)\frac{\tilde p(x)}{q(x)}\ \ge\ \sum_x q(x)\log\frac{\tilde p(x)}{q(x)}=\mathbb{E}_q[\log\tilde p(x)]+H(q).$$

    **第二步（等号条件给出上确界）**：上式左边减右边恰为 $\mathrm{KL}\big(q\,\|\,p(x;\theta)\big)$，由 (4) 非负，且 $q=p$ 时为零，故花括号的上确界就是 $\log Z(\theta)$。

    **结论**：$\log Z$ 是一切下界（对可选的 $q$）的上确界；它与 ELBO 是同一个不等式在不同层面的应用。$\square$

理论上很美，实用上有四重困难：

- **上确界不可达**：能用的只是受限族，得到的只是下界；间隙是 KL，均场族还会系统性地低估隐变量相关性，层数一多就松得失去意义。
- **重要性采样会失效**：$\hat Z=\frac1M\sum_m\tilde p(x_m)/q(x_m)$ 本身无偏，但 $\log\hat Z$ 经 Jensen 系统性偏低，且相对方差随 $\mathrm{KL}(q\|p)$ 指数增长，高维下几乎全部样本落在概率质量之外。
- **退火重要性采样只是缓解**：沿几何路径 $\tilde p_t\propto\tilde p^{\beta_t}q^{1-\beta_t}$ 把方差摊到一串中间分布上，估出的是两个配分函数之比，用它拼出 $\log Z$ 仍然是方差与偏差的折中。
- **正负相难度不对称**：给定观测后条件独立的部分（如受限玻尔兹曼机的隐层）让正相有闭式，负相却必须从模型联合分布采样；在混合很慢的模型上 MCMC 给不出可信的负相，于是只好用对比散度、持续采样等折中。

还有一处容易混淆：定义 3.1 用的是已归一化的 $p(h,v;\theta)$，$\log Z(\theta)$ 已被吸收进目标，训练时不必显式估计它；一旦改用未归一形式 $\mathbb{E}_q[\log\tilde p(h,v)]+H(q)$ 去比较不同模型，就必须正面处理 $Z(\theta)$。这就是有些模型能与配分函数「擦肩而过」、有些模型必须与之硬碰的原因。

## 例题

!!! example "例 1（二值变量的精确后验、均场固定点与间隙）"
    取两个二值变量 $h_1,h_2\in\{0,1\}$，未归一联合分布为 $\tilde p(h)=e^{\,h_1+2h_2+3h_1h_2}$，把它看作定理 6.1 里的 $x$。求精确归一化常数与各状态概率、均场假设 $q=q_1(h_1)q_2(h_2)$ 的固定点，并比较两种 $q$ 给出的 $\log Z$ 下界。

??? note "解答"
    四个状态的未归一值是 $1,\ e,\ e^{2},\ e^{6}$，即 $1,\,2.7183,\,7.3891,\,403.4288$，故 $Z=414.536$、$\log Z=6.0272$。归一后 $p(h_1=1,h_2=1)=0.9732$，边缘为 $p(h_1=1)=0.9798$、$p(h_2=1)=0.9910$。

    均场下 $\mathbb{E}_q[\log\tilde p]=q_1+2q_2+3q_1q_2$，熵为两个二元熵之和；令偏导为零得固定点方程 $q_1=\sigma(1+3q_2)$、$q_2=\sigma(2+3q_1)$（$\sigma$ 为 logistic 函数），从 $0.5$ 出发迭代收敛到 $q_1=0.9816$、$q_2=0.9929$。此时 $\mathcal{L}=6.0252$，间隙 $\mathrm{KL}(q\|p)=0.0019$。

    若把 $q$ 换成点质量 $\delta(h-(1,1))$，则 $\mathcal{L}=\log\tilde p(1,1)=6$，间隙 $0.0272$，是均场间隙的十余倍。同一个模型里，保留边缘而舍弃相关性的代价，远小于彻底丢弃后验的宽度。

!!! example "例 2（正相与负相的一次梯度）"
    一个可见单元 $v\in\{0,1\}$ 与一个隐单元 $h\in\{0,1\}$，未归一联合分布 $\tilde p(v,h)=e^{w v h}$，取 $w=1$、偏置全为零。求 $\nabla_w\log p(v=1)$ 的两项。

??? note "解答"
    $Z=1+1+1+e=3+e=5.7183$，故 $p(v=1)=(1+e)/Z=0.6502$。

    正相：给定 $v=1$ 时 $p(h=1\mid v=1)=e/(1+e)=0.7311$，即 $\mathbb{E}[vh\mid v=1]=0.7311$。

    负相：$\mathbb{E}_{p(v,h)}[vh]=p(v=1,h=1)=e/Z=0.4754$。

    故 $\nabla_w\log p(v=1)=0.7311-0.4754=0.2557$。正相只需一个条件分布，这里还有闭式；负相要求从模型自己的联合分布取期望，一般只能采样，这正是无向模型训练的困难所在。

## 习题

1. 说明为什么固定 $q$ 之后，$\mathcal{L}$ 中随 $\theta$ 变化的部分只有 $\mathbb{E}_q[\log p(h,v;\theta)]$，并据此写出 EM 的 M 步优化目标。

2. 在例 1 的模型上，先把 $q_2$ 固定在 $0.5$、只更新 $q_1$，得到的一步固定点方程是什么？该值与精确边缘 $p(h_1=1)=0.9798$ 相比偏高还是偏低？说明迭代到收敛后为何又会偏高。

3. 设 $\hat Z=\frac1M\sum_m\tilde p(x_m)/q(x_m)$ 为重要性采样估计。证明 $\mathbb{E}[\hat Z]=Z$ 而 $\mathbb{E}[\log\hat Z]\le\log Z$，并说明这个偏差如何影响「用配分函数比较两个模型」这件事。

??? note "习题答案"
    **1.** $\mathcal{L}=\mathbb{E}_q[\log p(h,v;\theta)]+H(q)$，熵项只依赖 $q$，故固定 $q$ 后被加数不含 $\theta$；M 步的目标就是 $\max_\theta\sum_i\mathbb{E}_{q_i}[\log p(h,v^{(i)};\theta)]$，即完全数据对数似然在后验下的期望。

    **2.** 一步方程是 $q_1=\sigma(1+3\cdot0.5)=\sigma(2.5)=0.9241$，低于 $0.9798$：此时 $q_2$ 还停在中点，相互作用项被低估。迭代收敛后 $q_1=0.9816$ 反而偏高，因为均场把 $\mathbb{E}[h_1h_2]$ 换成乘积 $\mathbb{E}[h_1]\mathbb{E}[h_2]$，丢掉了正相关；而最小化 $\mathrm{KL}(q\|p)$ 又把 $q$ 推向众数、压低熵，边缘因此被推得更极端。

    **3.** 每个样本的期望为 $\sum_x q(x)\tilde p(x)/q(x)=Z$，故 $\mathbb{E}[\hat Z]=Z$。$\log$ 是凹函数，Jensen 给出 $\mathbb{E}[\log\hat Z]\le\log Z$，间隙随 $\hat Z$ 的相对方差增大。方差大时 $\log\hat Z$ 系统性偏低，而低估量随 $\mathrm{KL}(q\|p)$ 增长，于是模型比较会偏向「$q$ 与 $p$ 更接近」的那个模型，而不是对数似然真的更高的那个。

## 相关页面

- [概率分布与推断](bishop-probabilistic.md)：条件期望、KL 散度与贝叶斯公式，本页所有下界都是这些工具的直接应用。
- [生成模型](bishop-generative.md)：隐变量模型、EM 与变分自编码器，本页的 ELBO 与均场在那里落到具体模型上。
- [深度学习训练](deep-learning-training.md)：随机梯度、正则化与训练调参，变分目标最终都由这些优化器求解。
- [概率论基础](../math/probability/basics.md)：条件分布、期望与独立性的严格定义。
- [机器学习与深度学习](index.md)：本区各页面的阅读顺序。
