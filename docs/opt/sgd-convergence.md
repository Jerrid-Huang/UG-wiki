# 随机梯度的收敛性

随机梯度只是全梯度的无偏估计，噪声不随步数消失，因此收敛结论与确定性梯度法不同：误差分解为「几何衰减的初值项」与「由噪声决定、不随迭代消失的邻域」。本页给出这个分解的三条标准结论——强凸固定步长、强凸递减步长、凸问题加权平均——用它们比较随机与全梯度法的计算量，并反推学习率调度与批大小的做法。

!!! tip "前置与后续"
    前置：SGD 的格式与命题 1.1 的无偏性见[随机梯度与采样](sgd-sampling.md)；$\mu$-强凸、$L$-光滑与一阶判别见[凸函数](convex-functions.md)；双期望定理见[鞅过程](../math/probability/martingale.md)，「迭代格式加收敛速率」的分析套路见[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)。后续：本页的误差结构是[方差缩减与前沿](variance-reduction.md)的出发点，那里把方差项直接消掉；把方向换成动量或逐分量步长后要证明什么，见[动量与自适应步长](sgd-momentum-adaptive.md)。

## 1. 假设与误差分解

确定性梯度法的误差按 $(1-\alpha\mu)^{t}$ 整体几何衰减；随机梯度法做不到这一点，因为每一步都在梯度里注入新噪声，收敛到最后会停在某个邻域里。下面的假设把三件事写清楚：问题本身的凸性、梯度估计的无偏性与噪声的大小。

!!! abstract "假设 1.1（强凸、光滑与有界方差）"
    考虑 $\min_{\boldsymbol{x}}F(\boldsymbol{x})=\mathbb{E}[f(\boldsymbol{x};\xi)]$，设 $F$ 是 $\mu$-强凸且 $L$-光滑的；$\boldsymbol{g}(\boldsymbol{x}_t;\xi_t)$ 是给定 $\{\xi_0,\dots,\xi_{t-1}\}$ 时 $\nabla F(\boldsymbol{x}_t)$ 的无偏估计；并存在 $\sigma_g,c_g\ge0$，使对一切 $\boldsymbol{x}$

    $$\mathbb{E}\big[\|\boldsymbol{g}(\boldsymbol{x};\xi)\|_2^{2}\big]\le\sigma_g^{2}+c_g\|\nabla F(\boldsymbol{x})\|_2^{2}.$$

第二项 $c_g\|\nabla F\|_2^{2}$ 不是多余的：小批量或重要性采样下，梯度越大的位置噪声也越大，$c_g=0$ 对应噪声方差有全局上界 $\sigma_g^{2}$ 的强假设。三个定理的差别全在步长怎么取、以及是否需要加权平均。

## 2. 强凸问题的固定步长

!!! abstract "定理 2.1（强凸问题的固定步长收敛率）"
    在假设 1.1 下，若 $\eta_t\equiv\eta\le\frac{1}{Lc_g}$，则 SGD 的迭代序列满足

    $$\mathbb{E}[F(\boldsymbol{x}_t)-F(\boldsymbol{x}^{*})]\le\frac{\eta L\sigma_g^{2}}{2\mu}+(1-\eta\mu)^{t}\big[F(\boldsymbol{x}_0)-F(\boldsymbol{x}^{*})\big].$$

这个界在强凸情形下是标准结论（Bottou–Curtis–Nocedal，2018），本页不展开完整证明，只解释它的结构。第二项按 $1-\eta\mu$ 几何衰减，第一项与 $t$ 无关，是噪声造成的**不消失邻域**（neighborhood）：$\eta$ 越小邻域越小，但衰减因子越接近 $1$、进入邻域越慢。$\sigma_g=0$ 时退化为线性收敛。

这条「精度与速度此消彼长」的结论解释了实践中最常用的两级策略：先用固定步长跑到停滞，再把步长减半继续，反复几次就得到一条阶梯状的下降曲线。

## 3. 强凸问题的递减步长

固定步长只能收敛到邻域，而邻域不可能为零；把步长按 $1/t$ 递减就能让邻域随时间缩小。代价是几何衰减变成代数衰减。

!!! abstract "定理 3.1（强凸问题的递减步长收敛率）"
    设 $F$ 是 $\mu$-强凸的，假设 1.1 中 $c_g=0$（即 $\mathbb{E}[\|\boldsymbol{g}(\boldsymbol{x};\xi)\|_2^{2}]\le\sigma_g^{2}$）。取 $\eta_t=\frac{\theta}{t+1}$ 且 $\theta>\frac{1}{2\mu}$，则

    $$\mathbb{E}\big[\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}\big]\le\frac{c_\theta}{t+1},\qquad c_\theta=\max\Big\{\frac{2\theta^{2}\sigma_g^{2}}{2\mu\theta-1},\ \|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}\Big\}.$$

??? note "证明"
    **要证**：在 $\eta_t=\frac{\theta}{t+1}$、$\theta>\frac{1}{2\mu}$ 时，对一切 $t\ge0$ 有 $\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}\le\frac{c_\theta}{t+1}$。

    **已知**：$F$ 是 $\mu$-强凸的，$\boldsymbol{x}^{*}$ 为唯一最小值点，故 $\nabla F(\boldsymbol{x}^{*})=\boldsymbol{0}$；更新式 $\boldsymbol{x}_{t+1}=\boldsymbol{x}_t-\eta_t\boldsymbol{g}_t$；无偏性 $\mathbb{E}[\boldsymbol{g}_t\mid\boldsymbol{x}_t]=\nabla F(\boldsymbol{x}_t)$ 与方差界 $\mathbb{E}\|\boldsymbol{g}_t\|_2^{2}\le\sigma_g^{2}$ 都来自假设 1.1（后者取 $c_g=0$），其中无偏性之所以可以「以 $\boldsymbol{x}_t$ 为条件」，是因为 $\boldsymbol{x}_t$ 只依赖 $\xi_0,\dots,\xi_{t-1}$；记 $D_t=\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}$，$c_\theta=\max\big\{\frac{2\theta^{2}\sigma_g^{2}}{2\mu\theta-1},\ \|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}\big\}$。

    **第一步：展开平方，得到单步递推。** 这一步把相邻两步的距离平方联系起来；没有它，后面的归纳无从下手。由 $\boldsymbol{x}_{t+1}-\boldsymbol{x}^{*}=(\boldsymbol{x}_t-\boldsymbol{x}^{*})-\eta_t\boldsymbol{g}_t$ 展开：

    $$\|\boldsymbol{x}_{t+1}-\boldsymbol{x}^{*}\|_2^{2}=\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}-2\eta_t(\boldsymbol{x}_t-\boldsymbol{x}^{*})^{\top}\boldsymbol{g}_t+\eta_t^{2}\|\boldsymbol{g}_t\|_2^{2}.$$

    **第二步：逐项取期望，代入无偏性与强凸性。** 交叉项不能直接换成全梯度，需用双期望定理：先对 $\xi_t$ 取条件期望，此时 $\boldsymbol{x}_t-\boldsymbol{x}^{*}$ 可当作常数提出，得 $\mathbb{E}[(\boldsymbol{x}_t-\boldsymbol{x}^{*})^{\top}\boldsymbol{g}_t]=\mathbb{E}[(\boldsymbol{x}_t-\boldsymbol{x}^{*})^{\top}\nabla F(\boldsymbol{x}_t)]$；再用 $\mu$-强凸性 $(\boldsymbol{x}_t-\boldsymbol{x}^{*})^{\top}\nabla F(\boldsymbol{x}_t)\ge\mu\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}$ 与 $\mathbb{E}\|\boldsymbol{g}_t\|_2^{2}\le\sigma_g^{2}$，得到

    $$D_{t+1}\le(1-2\mu\eta_t)D_t+\eta_t^{2}\sigma_g^{2}.$$

    **第三步：对 $t$ 归纳，把递推积成 $O(1/t)$。** 归纳的实质是把因子 $1-2\mu\eta_t$ 乘到假设 $D_t\le\frac{c_\theta}{t+1}$ 上。$t=0$ 时由 $c_\theta$ 的定义 $D_0\le c_\theta$，成立；设 $t$ 时成立，代入 $\eta_t=\frac{\theta}{t+1}$ 并通分：

    $$D_{t+1}\le\frac{(t+1-2\mu\theta)c_\theta+\theta^{2}\sigma_g^{2}}{(t+1)^{2}}.$$

    **第四步：验证归纳所需的代数不等式。** 要上式不超过 $\frac{c_\theta}{t+2}$，等价于两边乘以正数 $(t+1)^{2}(t+2)$、再把含 $c_\theta$ 的项全部移到右边：

    $$(t+2)\theta^{2}\sigma_g^{2}\le c_\theta\big[(t+1)^{2}-(t+2)(t+1-2\mu\theta)\big]=c_\theta\big[2\mu\theta(t+2)-(t+1)\big],$$

    最后一步用了 $(t+1)^{2}-(t+2)(t+1)=-(t+1)$ 与 $(t+2)\cdot2\mu\theta=2\mu\theta(t+2)$。现在验证右端确实不小于左端：由 $\theta>\frac{1}{2\mu}$ 得 $2\mu\theta-1>0$，故括号 $2\mu\theta(t+2)-(t+1)$ 比 $(t+2)(2\mu\theta-1)$ 大 $1$，从而为正；又 $c_\theta\ge\frac{2\theta^{2}\sigma_g^{2}}{2\mu\theta-1}$，故右端不小于 $(t+2)\cdot2\theta^{2}\sigma_g^{2}>(t+2)\theta^{2}\sigma_g^{2}$，不等式成立，归纳完成。

    **结论**：$\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}\le\frac{c_\theta}{t+1}$，即步长取 $O(1/t)$ 时，$\boldsymbol{x}_t$ 到最优解的距离平方为 $O(1/t)$。$\square$

## 4. 凸问题的加权平均

失去强凸性后，只能保证函数值（而非范数）收敛，并且必须对迭代点取加权平均：迭代点本身会在最优解附近摆动，平均之后摆动互相抵消。

!!! abstract "定理 4.1（凸问题的加权平均收敛率）"
    设 $F$ 是凸函数（$F$ 不可微时把 $\nabla F$ 理解为次梯度），$\boldsymbol{g}(\boldsymbol{x};\xi)$ 是 $\nabla F$ 的无偏估计且 $\mathbb{E}\|\boldsymbol{g}(\boldsymbol{x};\xi)\|_2^{2}\le\sigma_g^{2}$。取加权平均 $\bar{\boldsymbol{x}}_t=\frac{\sum_{k=0}^{t}\eta_k\boldsymbol{x}_k}{\sum_{k=0}^{t}\eta_k}$，则

    $$\mathbb{E}\big[F(\bar{\boldsymbol{x}}_t)-F(\boldsymbol{x}^{*})\big]\le\frac{\frac{1}{2}\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}+\frac{1}{2}\sigma_g^{2}\sum_{k=0}^{t}\eta_k^{2}}{\sum_{k=0}^{t}\eta_k}.$$

??? note "证明"
    **要证**：加权平均点的次优间隙被「初值项加噪声项」除以 $\sum_{k=0}^{t}\eta_k$ 所控制，即命题中的不等式成立。

    **已知**：$F$ 凸（不可微时 $\nabla F$ 为次梯度）且 $\boldsymbol{0}\in\partial F(\boldsymbol{x}^{*})$，故 $F(y)\ge F(\boldsymbol{x}^{*})+\langle\nabla F(\boldsymbol{x}^{*}),y-\boldsymbol{x}^{*}\rangle$；更新式 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\eta_k\boldsymbol{g}_k$；无偏性 $\mathbb{E}[\boldsymbol{g}_k\mid\boldsymbol{x}_k]=\nabla F(\boldsymbol{x}_k)$ 与方差界 $\mathbb{E}\|\boldsymbol{g}_k\|_2^{2}\le\sigma_g^{2}$ 由命题陈述给出；$\bar{\boldsymbol{x}}_t=\sum_k\eta_k\boldsymbol{x}_k/\sum_k\eta_k$ 是权重 $v_k=\eta_k/\sum_j\eta_j$ 的凸组合。

    **第一步：用凸性把函数值换成一次内积。** 这一步把待估的 $F(\boldsymbol{x}_k)-F(\boldsymbol{x}^{*})$ 线性化；只有线性化之后，才能用第二步的范数恒等式去对接。由 $F$ 在 $\boldsymbol{x}^{*}$ 处的一阶下界（凸性）与 $\boldsymbol{x}^{*}$ 的最优性 $\nabla F(\boldsymbol{x}^{*})=\boldsymbol{0}$，对每个 $k$ 有

    $$F(\boldsymbol{x}_k)-F(\boldsymbol{x}^{*})\le\langle\nabla F(\boldsymbol{x}_k),\boldsymbol{x}_k-\boldsymbol{x}^{*}\rangle.$$

    **第二步：由更新式解出范数恒等式。** 这一步把交叉项 $\langle\boldsymbol{g}_k,\boldsymbol{x}_k-\boldsymbol{x}^{*}\rangle$ 表示成两段范数之差，是后面望远镜求和的伏笔。把 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\eta_k\boldsymbol{g}_k$ 代入 $\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^{*}\|_2^{2}$、展开平方后移项：

    $$2\eta_k\langle\boldsymbol{x}_k-\boldsymbol{x}^{*},\boldsymbol{g}_k\rangle=\|\boldsymbol{x}_k-\boldsymbol{x}^{*}\|_2^{2}-\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^{*}\|_2^{2}+\eta_k^{2}\|\boldsymbol{g}_k\|_2^{2}.$$

    **第三步：取期望并把 $\boldsymbol{g}_k$ 换成 $\nabla F(\boldsymbol{x}_k)$。** 第一步右端的内积与第二步左端只差一次无偏性代换：由双期望定理 $\mathbb{E}\langle\boldsymbol{x}_k-\boldsymbol{x}^{*},\boldsymbol{g}_k\rangle=\mathbb{E}\langle\boldsymbol{x}_k-\boldsymbol{x}^{*},\nabla F(\boldsymbol{x}_k)\rangle$，故两式可以合并；再用 $\mathbb{E}\|\boldsymbol{g}_k\|_2^{2}\le\sigma_g^{2}$：

    $$2\eta_k\mathbb{E}\big[F(\boldsymbol{x}_k)-F(\boldsymbol{x}^{*})\big]\le\mathbb{E}\|\boldsymbol{x}_k-\boldsymbol{x}^{*}\|_2^{2}-\mathbb{E}\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^{*}\|_2^{2}+\eta_k^{2}\sigma_g^{2}.$$

    **第四步：对 $k$ 求和，望远镜式抵消。** 这一步消掉全部中间项。把上式从 $k=0$ 加到 $k=t$：每个 $\mathbb{E}\|\boldsymbol{x}_{k}-\boldsymbol{x}^{*}\|^2$（$1\le k\le t$）既是第 $k$ 步的被减数、又是第 $k-1$ 步的减数，恰好抵消，只剩 $k=0$ 的被减数与 $k=t+1$ 的减数；后者 $\le0$，直接丢弃：

    $$\sum_{k=0}^{t}2\eta_k\mathbb{E}\big[F(\boldsymbol{x}_k)-F(\boldsymbol{x}^{*})\big]\le\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}+\sigma_g^{2}\sum_{k=0}^{t}\eta_k^{2}.$$

    **第五步：用权重 $v_k$ 把左端换成 $F(\bar{\boldsymbol{x}}_t)$。** $v_k=\frac{\eta_k}{\sum_j\eta_j}$ 满足 $v_k\ge0$、$\sum_k v_k=1$，由凸性 $F(\bar{\boldsymbol{x}}_t)=F\big(\sum_k v_k\boldsymbol{x}_k\big)\le\sum_k v_kF(\boldsymbol{x}_k)$，故左端 $=2\big(\sum_k\eta_k\big)\sum_k v_k\mathbb{E}[F(\boldsymbol{x}_k)-F(\boldsymbol{x}^{*})]\ge2\big(\sum_k\eta_k\big)\mathbb{E}[F(\bar{\boldsymbol{x}}_t)-F(\boldsymbol{x}^{*})]$；因为 $\eta_k>0$，因子 $2\sum_k\eta_k$ 为正，两边除以它就得到命题中的不等式。

    **结论**：$\mathbb{E}[F(\bar{\boldsymbol{x}}_t)-F(\boldsymbol{x}^{*})]\le\frac{\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}+\sigma_g^{2}\sum_k\eta_k^{2}}{2\sum_k\eta_k}$；取 $\eta_k\approx\frac{1}{\sqrt{k}}$ 时 $\sum_k\eta_k\approx2\sqrt{t}$、$\sum_k\eta_k^{2}\approx\ln t$，右端为 $O\big(\frac{\ln t}{\sqrt{t}}\big)$。$\square$

## 5. 计算量比较与学习率调度

把两个定理与全梯度法放在一起，以「达到精度 $\varepsilon$ 所需的梯度计算量」为口径：

| 问题类型 | 随机算法 | 普通算法 |
| :--- | :--- | :--- |
| $F$ 凸（次梯度） | $O(1/\varepsilon^{2})$ | $O(N/\varepsilon^{2})$ |
| $F$ 可微强凸 | $O(1/\varepsilon)$ | $O(N/\varepsilon)$ |
| $F$ 可微强凸且 $L$-光滑 | $O(1/\varepsilon)$ | $O(N\ln(1/\varepsilon))$ |

前两行 SGD 只赢在「每步只算一个样本」，阶数与梯度法相同；第三行全梯度法依赖 $\ln(1/\varepsilon)$，只有当求解精度不高、即 $1/\varepsilon<N\ln(1/\varepsilon)$ 时 SGD 才更快——而大数据场景下这个条件很容易满足。另一方面，强凸问题用含噪声的一阶信息、查询 $t$ 次，任何算法的精度都不可能优于 $1/t$（Nemirovski–Yudin，1983；Agarwal 等，2011），所以 $\eta_t\approx1/t$ 已是最优步长，定理 3.1 的界在阶上不可改进。

于是学习率调度只剩「怎么把理论上的 $1/t$ 变成有限步内好用的曲线」这件事。定理 2.1–3.1 说步长同时决定两件事：收敛的**速度**（因子 $1-\eta\mu$）与噪声决定的**精度**（邻域半径正比于 $\eta$）。实践在「先大步快跑、再小步收敛」之间折中：分段常数（每隔若干 epoch 乘以 $0.1$）、余弦退火，以及训练初期用 warmup 把步长从 $0$ 线性升到 $\alpha$。批大小与步长的配合（线性缩放规则）见[随机梯度与采样](sgd-sampling.md)第 4 节。

## 例题

!!! example "例 2.1（固定步长的邻域与速度）"
    某强凸光滑问题的 $\mu=1$、$L=4$、$c_g=1$、$\sigma_g^{2}=2$，初始间隙 $F(x_0)-F(x^{*})=10$。取 $\eta=\frac{1}{Lc_g}$ 与 $\eta=0.125$，用定理 2.1 估计不消失邻域与进入该邻域所需的步数。

??? note "解答"
    $\eta=0.25$ 时 $1-\eta\mu=0.75$，邻域半径 $\frac{\eta L\sigma_g^{2}}{2\mu}=\frac{0.25\times4\times2}{2}=1$，需 $0.75^{t}\times10\le1$，即 $t\ge\frac{\ln10}{\ln(4/3)}\approx8$ 步。

    步长减半到 $\eta=0.125$ 时邻域缩小到 $0.5$，但 $1-\eta\mu=0.875$，需 $t\ge\frac{\ln10}{\ln(8/7)}\approx17$ 步。精度与速度此消彼长，这正是用递减步长替代固定步长的动机。

!!! example "例 3.1（递减步长的 $O(1/t)$ 界）"
    设 $F$ 是 $1$-强凸的，$\sigma_g^{2}=2$，$\|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}=10$。取 $\theta=1$，求定理 3.1 的常数 $c_\theta$ 以及 $t=99$ 与 $t=999$ 时的误差界。

??? note "解答"
    $\theta=1>\frac{1}{2\mu}=\frac{1}{2}$ 满足条件。系数 $\frac{2\theta^{2}\sigma_g^{2}}{2\mu\theta-1}=\frac{2\times1\times2}{2\times1\times1-1}=4$，故 $c_\theta=\max\{4,10\}=10$：初值项占优，说明误差界的瓶颈在最开始的几步。

    于是 $\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}\le\frac{10}{t+1}$：$t=99$ 时为 $0.1$，$t=999$ 时为 $0.01$。误差每降一个数量级要十倍步数，与 $O(1/t)$ 的阶一致；而例 2.1 的固定步长无论如何都停在半径 $1$ 的邻域内。

## 习题

1. 设 $f(x_1,x_2)=\frac{1}{2}\big(x_1^{2}+100x_2^{2}\big)$，用步长 $\alpha=\frac{2}{L+\mu}$ 的梯度下降法，求 $x_2$ 方向的误差缩小到 $10^{-3}$ 所需的步数。
2. 用定理 2.1 与[随机梯度与采样](sgd-sampling.md)的命题 3.1 说明：把有放回采样的批量从 $B$ 扩大到 $64B$，噪声造成的不消失邻域变为原来的几分之几？为什么实践中不建议无限增大批大小？
3. 取 $N=10^{6}$、$\varepsilon=10^{-3}$，问题可微强凸且 $L$-光滑。用上表估算随机算法与全梯度法达到精度 $\varepsilon$ 各需多少个样本梯度，并解释差距的来源。

??? note "习题答案"
    **1.** 此处 $\mu=1$、$L=100$，$\alpha=\frac{2}{101}$，$x_2$ 方向的收缩因子为 $\lvert1-\alpha L\rvert=\frac{99}{101}\approx0.9802$，需 $\big(\frac{99}{101}\big)^{t}\le10^{-3}$，即 $t\ge\frac{\ln10^{-3}}{\ln(99/101)}\approx346$ 步。病态方向几乎不前进，需要动量方法或预条件才能加速。

    **2.** 由命题 3.1，均方噪声按 $1/B$ 衰减；代入定理 2.1 的邻域项 $\frac{\eta L\sigma_g^{2}}{2\mu B}$，邻域变为原来的 $\frac{1}{64}$。但每步代价正比于 $B$，且小批量噪声有助于逃离鞍点、改善泛化（大批量常伴随更大的测试误差），故批大小存在实际的最优区间，而不是越大越好。

    **3.** 随机算法需 $O(1/\varepsilon)=10^{3}$ 个样本梯度；全梯度法需 $O(N\ln(1/\varepsilon))=10^{6}\times6.9\approx7\times10^{6}$ 个，相差约 $7\times10^{3}$ 倍。差距来自 $\ln(1/\varepsilon)$ 与 $\varepsilon$ 的反比：精度每提高一个数量级，全梯度法要多算一趟数据，而随机算法只需十倍步数。

## 相关页面

- 前置：[随机梯度与采样](sgd-sampling.md)（无偏性与批大小方差）
- 对照：[梯度下降法](gradient-descent.md)（确定性情形的收敛率与线搜索）、[梯度类方法与加速](gradient-accelerated.md)
- 后续：[动量与自适应步长](sgd-momentum-adaptive.md)（改方向与逐分量步长后的结论）
- 后续：[方差缩减与前沿](variance-reduction.md)（把方差项消掉，恢复线性收敛）
- 工具：[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)、[鞅过程](../math/probability/martingale.md)
- 同栏目：[随机优化算法](sgd.md)、[最优化](index.md)

