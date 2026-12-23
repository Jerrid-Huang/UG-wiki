# 随机梯度的收敛性

随机梯度只是全梯度的无偏估计，噪声不随步数消失，因此误差会分成「按几何因子衰减的初值项」与「由噪声决定、不随迭代缩小的邻域」。本页给出这个分解的三条标准结论——强凸固定步长、强凸递减步长、凸问题加权平均——并用它们比较随机与全梯度法的计算量。

!!! tip "前置与后续"
    前置：随机梯度下降（stochastic gradient descent, SGD）的迭代格式与无偏性见[随机梯度与采样](sgd-sampling.md)；$\mu$-强凸、$L$-光滑与一阶判别见[凸函数](convex-functions.md)。后续：本页的邻域项是[方差缩减与前沿](variance-reduction.md)的出发点；改变方向与逐分量步长后的结论见[动量与自适应步长](sgd-momentum-adaptive.md)。

## 1. 假设与误差结构

确定性梯度法的误差整体按几何级数衰减；随机梯度每一步都在方向里注入新噪声，所以最后的误差分成「按几何因子衰减的初值项」与「不随迭代缩小的噪声邻域」。下面先把问题、梯度估计与迭代格式写成一套共用的假设。

!!! abstract "假设 1.1（强凸、光滑与有界方差）"
    考虑 $\min_{\boldsymbol{x}\in\mathbb{R}^n}F(\boldsymbol{x})=\mathbb{E}[f(\boldsymbol{x};\xi)]$，设 $F$ 是 $\mu$-强凸且 $L$-光滑的，其唯一最小值点与最小值记作 $\boldsymbol{x}^*$、$F^*$。给定初值 $\boldsymbol{x}_0$，按

    $$\boldsymbol{x}_{t+1}=\boldsymbol{x}_t-\eta_t\boldsymbol{g}_t,\qquad \boldsymbol{g}_t=\boldsymbol{g}(\boldsymbol{x}_t;\xi_t),\quad \eta_t>0$$

    迭代。设 $\boldsymbol{g}(\boldsymbol{x};\xi)$ 是 $\nabla F(\boldsymbol{x})$ 的无偏估计，即对一切 $\boldsymbol{x}$ 有 $\mathbb{E}_\xi[\boldsymbol{g}(\boldsymbol{x};\xi)]=\nabla F(\boldsymbol{x})$，且 $\xi_t$ 与 $\{\xi_0,\dots,\xi_{t-1}\}$ 独立；存在 $\sigma_g^2,c_g\ge0$ 使对一切 $\boldsymbol{x}$

    $$\mathbb{E}\big[\|\boldsymbol{g}(\boldsymbol{x};\xi)\|_2^2\big]\le\sigma_g^2+c_g\|\nabla F(\boldsymbol{x})\|_2^2.$$

读法：独立性保证以 $\boldsymbol{x}_t$ 为条件时 $\mathbb{E}[\boldsymbol{g}_t\mid\boldsymbol{x}_t]=\nabla F(\boldsymbol{x}_t)$，于是可以先对 $\xi_t$ 取条件期望、再对 $\boldsymbol{x}_t$ 取全期望；后面所有证明都只用这一条与二阶矩界。$c_g=0$ 时二阶矩由 $\sigma_g^2$ 全局控制（即 $\mathbb{E}\|\boldsymbol{g}\|_2^2\le\sigma_g^2$），后面讨论递减步长时需要这个更强的假设；$c_g>0$ 时噪声允许随梯度一起增长。

## 2. 强凸问题的固定步长

固定步长下，收敛界由两项相加：初值项按几何因子衰减，噪声项不随 $t$ 衰减。下面先把这条界证出来，下一节再说明如何用递减步长消掉噪声项。

!!! abstract "定理 2.1（强凸问题的固定步长收敛率）"
    设假设 1.1 成立，取 $\eta_t\equiv\eta$，其中 $0<\eta\le\min\big\{\frac{1}{Lc_g},\frac{1}{2\mu}\big\}$（$c_g=0$ 时视 $\frac{1}{Lc_g}=+\infty$）。则对一切 $t\ge0$

    $$\mathbb{E}\big[F(\boldsymbol{x}_t)-F^*\big]\le(1-\eta\mu)^t\big[F(\boldsymbol{x}_0)-F^*\big]+\frac{\eta L\sigma_g^2}{2\mu}.$$

??? note "证明"
    **要证**：在假设 1.1 与上述步长条件下，对一切 $t\ge0$ 有

    $$\mathbb{E}[F(\boldsymbol{x}_t)-F^*]\le(1-\eta\mu)^t[F(\boldsymbol{x}_0)-F^*]+\frac{\eta L\sigma_g^2}{2\mu}.$$

    **已知**：假设 1.1；$L$-光滑的二次上界

    $$F(\boldsymbol{y})\le F(\boldsymbol{x})+\langle\nabla F(\boldsymbol{x}),\boldsymbol{y}-\boldsymbol{x}\rangle+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2,$$

    $\mu$-强凸性给出 $\langle\nabla F(\boldsymbol{x}),\boldsymbol{x}-\boldsymbol{x}^*\rangle\ge\mu\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2$ 与 $\|\nabla F(\boldsymbol{x})\|_2^2\ge2\mu(F(\boldsymbol{x})-F^*)$；步长满足 $\eta\le\frac{1}{Lc_g}$ 与 $\eta\le\frac{1}{2\mu}$。

    **第一步（把二次上界与无偏性代进去）**：把 $\boldsymbol{x}=\boldsymbol{x}_t$、$\boldsymbol{y}=\boldsymbol{x}_{t+1}$ 代入二次上界，并对 $\xi_t$ 取条件期望；交叉项利用 $\mathbb{E}[\boldsymbol{g}_t\mid\boldsymbol{x}_t]=\nabla F(\boldsymbol{x}_t)$，二次项利用二阶矩界，得

    $$\mathbb{E}[F(\boldsymbol{x}_{t+1})\mid\boldsymbol{x}_t]\le F(\boldsymbol{x}_t)-\eta\|\nabla F(\boldsymbol{x}_t)\|_2^2+\frac{L\eta^2}{2}\big(\sigma_g^2+c_g\|\nabla F(\boldsymbol{x}_t)\|_2^2\big).$$

    **第二步（用强凸性把梯度范数换成函数值）**：由 $\|\nabla F(\boldsymbol{x}_t)\|_2^2\ge2\mu(F(\boldsymbol{x}_t)-F^*)$，上式右端减去 $F^*$ 后为

    $$\mathbb{E}[F(\boldsymbol{x}_{t+1})\mid\boldsymbol{x}_t]-F^*\le\Big[1-2\mu\eta\Big(1-\frac{L\eta c_g}{2}\Big)\Big]\big(F(\boldsymbol{x}_t)-F^*\big)+\frac{L\eta^2\sigma_g^2}{2}.$$

    **第三步（把系数压到 $1-\eta\mu$ 并求和）**：由 $\eta\le\frac{1}{Lc_g}$ 得 $1-\frac{L\eta c_g}{2}\ge\frac12$，故 $1-2\mu\eta(1-\frac{L\eta c_g}{2})\le1-\mu\eta$；再由 $\eta\le\frac{1}{2\mu}$ 得 $0<1-\eta\mu<1$。对 $\boldsymbol{x}_t$ 取全期望，记 $\Delta_t=\mathbb{E}[F(\boldsymbol{x}_t)-F^*]$，得

    $$\Delta_{t+1}\le(1-\eta\mu)\Delta_t+\frac{L\eta^2\sigma_g^2}{2}.$$

    展开递推得

    $$\Delta_t\le(1-\eta\mu)^t\Delta_0+\frac{L\eta^2\sigma_g^2}{2}\sum_{j=0}^{t-1}(1-\eta\mu)^j,$$

    再用 $\sum_{j=0}^{t-1}(1-\eta\mu)^j\le\frac{1}{\eta\mu}$，得

    $$\Delta_t\le(1-\eta\mu)^t\Delta_0+\frac{\eta L\sigma_g^2}{2\mu}.$$

    **结论**：$\mathbb{E}[F(\boldsymbol{x}_t)-F^*]\le(1-\eta\mu)^t[F(\boldsymbol{x}_0)-F^*]+\frac{\eta L\sigma_g^2}{2\mu}$，即初值项几何衰减、噪声项停在邻域 $\frac{\eta L\sigma_g^2}{2\mu}$。$\square$

第二项是**不消失邻域**（neighborhood）：$\eta$ 越小邻域越小，但因子 $1-\eta\mu$ 越接近 $1$，进入邻域越慢；若 $\sigma_g=0$，第二项消失，界退化为 $(1-\eta\mu)^t$ 的几何衰减。

步长上界中的 $\frac{1}{Lc_g}$ 正是 $c_g$ 进入结论的方式：$c_g$ 越大，允许的步长越小；$c_g=0$ 时这一条自动成立。

## 3. 强凸问题的递减步长

固定步长的邻域不可能为零；把步长按 $1/t$ 递减能消掉噪声项，代价是几何衰减变成代数衰减。

!!! abstract "定理 3.1（强凸问题的递减步长收敛率）"
    设假设 1.1 成立且 $c_g=0$。取 $\eta_t=\frac{1}{\mu(t+2)}$，则对一切 $t\ge0$

    $$\mathbb{E}\big[\|\boldsymbol{x}_t-\boldsymbol{x}^*\|_2^2\big]\le\frac{c}{t+1},\qquad c=\max\Big\{\|\boldsymbol{x}_0-\boldsymbol{x}^*\|_2^2,\ \frac{\sigma_g^2}{\mu^2}\Big\}.$$

??? note "证明"
    **要证**：在 $c_g=0$、$\eta_t=\frac{1}{\mu(t+2)}$ 时，对一切 $t\ge0$ 有 $\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^*\|_2^2\le\frac{c}{t+1}$。

    **已知**：假设 1.1 且 $c_g=0$，故 $\mathbb{E}\|\boldsymbol{g}_t\|_2^2\le\sigma_g^2$；更新式；无偏性 $\mathbb{E}[\boldsymbol{g}_t\mid\boldsymbol{x}_t]=\nabla F(\boldsymbol{x}_t)$；$\mu$-强凸性给出 $\langle\boldsymbol{x}_t-\boldsymbol{x}^*,\nabla F(\boldsymbol{x}_t)\rangle\ge\mu\|\boldsymbol{x}_t-\boldsymbol{x}^*\|_2^2$；记 $D_t=\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^*\|_2^2$、$c=\max\{D_0,\sigma_g^2/\mu^2\}$。

    **第一步（展开距离平方并取期望）**：由 $\boldsymbol{x}_{t+1}-\boldsymbol{x}^*=(\boldsymbol{x}_t-\boldsymbol{x}^*)-\eta_t\boldsymbol{g}_t$ 展开

    $$\|\boldsymbol{x}_{t+1}-\boldsymbol{x}^*\|_2^2=\|\boldsymbol{x}_t-\boldsymbol{x}^*\|_2^2-2\eta_t\langle\boldsymbol{x}_t-\boldsymbol{x}^*,\boldsymbol{g}_t\rangle+\eta_t^2\|\boldsymbol{g}_t\|_2^2.$$

    先对 $\xi_t$ 取条件期望，用无偏性、二阶矩界与强凸性，得

    $$\mathbb{E}[\|\boldsymbol{x}_{t+1}-\boldsymbol{x}^*\|_2^2\mid\boldsymbol{x}_t]\le(1-2\mu\eta_t)\|\boldsymbol{x}_t-\boldsymbol{x}^*\|_2^2+\eta_t^2\sigma_g^2,$$

    再对 $\boldsymbol{x}_t$ 取全期望，得

    $$D_{t+1}\le(1-2\mu\eta_t)D_t+\eta_t^2\sigma_g^2.$$

    **第二步（代入步长并用归纳）**：$\eta_t=\frac{1}{\mu(t+2)}$ 给出 $1-2\mu\eta_t=\frac{t}{t+2}$。$t=0$ 时 $D_0\le c$ 由 $c$ 的定义成立；设 $D_t\le\frac{c}{t+1}$，则

    $$D_{t+1}\le\frac{t}{t+2}\cdot\frac{c}{t+1}+\frac{\sigma_g^2}{\mu^2(t+2)^2}\le\frac{t}{t+2}\cdot\frac{c}{t+1}+\frac{c}{(t+2)^2}=\frac{c\,[t(t+2)+(t+1)]}{(t+1)(t+2)^2}.$$

    由 $t(t+2)+(t+1)=t^2+3t+1<(t+1)(t+2)=t^2+3t+2$ 得 $D_{t+1}\le\frac{c}{t+2}$，归纳完成。

    **结论**：$D_t\le\frac{c}{t+1}$，即距离平方为 $\mathcal{O}(1/t)$。$\square$

再用 $L$-光滑给出的 $F(\boldsymbol{x}_t)-F^*\le\frac L2\|\boldsymbol{x}_t-\boldsymbol{x}^*\|_2^2$，这个距离界也给出函数值的 $\mathcal{O}(1/t)$ 界，后面的计算量比较据此统计样本复杂度。与定理 2.1 相比，定理 3.1 把 $c_g$ 限制为 $0$：证明直接用了 $\mathbb{E}\|\boldsymbol{g}_t\|_2^2\le\sigma_g^2$ 的逐点上界，此时 $\sigma_g^2$ 也控制着梯度的二阶矩。

## 4. 凸问题的加权平均

去掉强凸性后，梯度范数不再控制函数值，迭代点本身也可能不收敛；对迭代点取加权平均后，摆动相互抵消，仍能得到函数值的次线性收敛。

!!! abstract "定理 4.1（凸问题的加权平均收敛率）"
    设 $F$ 是凸函数，$\boldsymbol{x}^*$ 是它的一个极小点，$F^*=F(\boldsymbol{x}^*)$；若 $F$ 可微，取 $\boldsymbol{s}_i=\nabla F(\boldsymbol{x}_i)$，否则取 $\boldsymbol{s}_i\in\partial F(\boldsymbol{x}_i)$，其中 $\partial F$ 为**次微分**（subdifferential），$\boldsymbol{s}_i$ 为**次梯度**（subgradient）。按 $\boldsymbol{x}_{i+1}=\boldsymbol{x}_i-\eta_i\boldsymbol{g}_i$ 迭代，设 $\mathbb{E}[\boldsymbol{g}_i\mid\boldsymbol{x}_i]=\boldsymbol{s}_i$、$\mathbb{E}\|\boldsymbol{g}_i\|_2^2\le\sigma_g^2$，取 $\eta_i>0$ 与

    $$\bar{\boldsymbol{x}}_t=\frac{\sum_{i=0}^t\eta_i\boldsymbol{x}_i}{\sum_{i=0}^t\eta_i}.$$

    则对一切 $t\ge0$

    $$\mathbb{E}\big[F(\bar{\boldsymbol{x}}_t)-F^*\big]\le\frac{\frac12\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^*\|_2^2+\frac12\sigma_g^2\sum_{i=0}^t\eta_i^2}{\sum_{i=0}^t\eta_i}.$$

??? note "证明"
    **要证**：对一切 $t\ge0$ 有定理 4.1 中的不等式。

    **已知**：$F$ 凸，$\boldsymbol{x}^*$ 为极小点；$\boldsymbol{s}_i\in\partial F(\boldsymbol{x}_i)$、$\mathbb{E}[\boldsymbol{g}_i\mid\boldsymbol{x}_i]=\boldsymbol{s}_i$；$\mathbb{E}\|\boldsymbol{g}_i\|_2^2\le\sigma_g^2$；更新式 $\boldsymbol{x}_{i+1}=\boldsymbol{x}_i-\eta_i\boldsymbol{g}_i$；$\bar{\boldsymbol{x}}_t$ 的定义；记 $D_i=\mathbb{E}\|\boldsymbol{x}_i-\boldsymbol{x}^*\|_2^2$。

    **第一步（凸性把函数值换成内积）**：由凸性的一阶条件，对每个 $i$

    $$F(\boldsymbol{x}_i)-F^*\le\langle\boldsymbol{s}_i,\boldsymbol{x}_i-\boldsymbol{x}^*\rangle.$$

    **第二步（展开更新式）**：展开 $\|\boldsymbol{x}_{i+1}-\boldsymbol{x}^*\|_2^2$ 并移项，得

    $$2\eta_i\langle\boldsymbol{x}_i-\boldsymbol{x}^*,\boldsymbol{g}_i\rangle=\|\boldsymbol{x}_i-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}_{i+1}-\boldsymbol{x}^*\|_2^2+\eta_i^2\|\boldsymbol{g}_i\|_2^2.$$

    **第三步（取期望，合并两式）**：由无偏性 $\mathbb{E}[\boldsymbol{g}_i\mid\boldsymbol{x}_i]=\boldsymbol{s}_i$，有 $\mathbb{E}\langle\boldsymbol{x}_i-\boldsymbol{x}^*,\boldsymbol{g}_i\rangle=\mathbb{E}\langle\boldsymbol{x}_i-\boldsymbol{x}^*,\boldsymbol{s}_i\rangle$；结合第一步与二阶矩界，得

    $$2\eta_i\mathbb{E}[F(\boldsymbol{x}_i)-F^*]\le D_i-D_{i+1}+\eta_i^2\sigma_g^2.$$

    **第四步（求和与望远镜抵消）**：把上式从 $i=0$ 加到 $t$，中间项相消并丢弃 $-\mathbb{E}\|\boldsymbol{x}_{t+1}-\boldsymbol{x}^*\|_2^2\le0$：

    $$2\sum_{i=0}^t\eta_i\mathbb{E}[F(\boldsymbol{x}_i)-F^*]\le\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^*\|_2^2+\sigma_g^2\sum_{i=0}^t\eta_i^2.$$

    **第五步（加权平均与 Jensen 不等式）**：令 $v_i=\eta_i/\sum_{j=0}^t\eta_j$，则 $v_i\ge0$、$\sum_iv_i=1$，由 $F$ 的凸性

    $$F(\bar{\boldsymbol{x}}_t)\le\sum_{i=0}^t v_iF(\boldsymbol{x}_i).$$

    故第四步不等式左端不小于 $2(\sum_i\eta_i)\mathbb{E}[F(\bar{\boldsymbol{x}}_t)-F^*]$，从而该量不超过第四步的右端；两边除以 $2\sum_i\eta_i$ 即得定理中的不等式。

    **结论**：$\mathbb{E}[F(\bar{\boldsymbol{x}}_t)-F^*]\le\frac{\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^*\|_2^2+\sigma_g^2\sum_i\eta_i^2}{2\sum_i\eta_i}$，凸问题的平均点因此有次线性收敛。$\square$

取 $\eta_i=\frac{1}{\sqrt{i+1}}$ 时，$\sum_{i=0}^t\eta_i$ 约为 $2\sqrt t$、$\sum_{i=0}^t\eta_i^2$ 约为 $\ln t$，右端为 $\mathcal{O}\big(\frac{\ln t}{\sqrt t}\big)$；取不随 $i$ 变化的步长 $\eta$ 并令 $\eta$ 与 $t^{-1/2}$ 同阶，则得 $\mathcal{O}(t^{-1/2})$。这就是强凸与只凸的分界：强凸且光滑时距离平方可按 $1/t$ 收缩，只假设凸性时，只能让加权平均的函数值按 $1/\sqrt t$ 量级下降，且步长必须随 $t$ 调整。

若 $\eta_i$ 恒为常数，$\bar{\boldsymbol{x}}_t$ 就是前 $t+1$ 个迭代点的简单平均；若 $\eta_i$ 递减，早期迭代点的权重更大。

## 5. 计算量比较与学习率调度

三条结论的假设、步长与误差口径并排如下：

| 结论 | 额外假设 | 步长 | 误差口径与速率 |
| :--- | :--- | :--- | :--- |
| 定理 2.1 | 假设 1.1 | 固定 $\eta$ | $\mathbb{E}[F(\boldsymbol{x}_t)-F^*]$：几何衰减加不消失邻域 |
| 定理 3.1 | $c_g=0$ | $\eta_t=\frac{1}{\mu(t+2)}$ | $\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^*\|_2^2=\mathcal{O}(1/t)$ |
| 定理 4.1 | $F$ 凸（不可微时用次梯度） | 加权平均，$\eta_i=\frac{1}{\sqrt{i+1}}$ | $\mathbb{E}[F(\bar{\boldsymbol{x}}_t)-F^*]=\mathcal{O}(\ln t/\sqrt t)$ |

把阶换算成达到精度 $\varepsilon$ 所需的样本梯度数。记 $N$ 为样本总数，$\varepsilon>0$ 为目标精度（$F(\boldsymbol{x})-F^*\le\varepsilon$）；全梯度法每步用 $N$ 个样本梯度，随机梯度法每步用 $B$ 个，表中取 $B=1$ 并把噪声统一取为 $c_g=0$。

| 问题类型 | 随机梯度法 | 全梯度法 |
| :--- | :---: | :---: |
| $F$ 凸（次梯度） | $\mathcal{O}(1/\varepsilon^2)$ | $\mathcal{O}(N/\varepsilon^2)$ |
| $F$ 可微且强凸 | $\mathcal{O}(1/\varepsilon)$ | $\mathcal{O}(N/\varepsilon)$ |
| $F$ 可微、强凸且 $L$-光滑 | $\mathcal{O}(1/\varepsilon)$ | $\mathcal{O}(N\ln(1/\varepsilon))$ |

前两行随机法只赢在每步只用一个样本，阶数与全梯度法相同；第三行的全梯度法用每步 $N$ 个样本梯度换来了 $\mathcal{O}(\ln(1/\varepsilon))$ 的迭代次数，而随机法每步只用一个样本、却需要 $\mathcal{O}(1/\varepsilon)$ 步。因此第三行中随机法在 $1/\varepsilon<N\ln(1/\varepsilon)$ 时更快，大数据下这个条件通常成立。

强凸且 $L$-光滑的问题在标准有界方差模型下还有一个匹配的下界：任何只用含噪一阶信息的算法，查询 $t$ 次后的函数值精度都不可能优于某个 $C/t$（$C>0$ 为常数），所以定理 3.1 的 $\mathcal{O}(1/t)$ 在阶上不可改进。

若每步用 $B$ 个样本，记单样本梯度的均方偏差为 $\sigma^2$；[随机梯度与采样](sgd-sampling.md) 的命题 4.1 给出有放回时小批量梯度的均方偏差 $\sigma^2/B$，于是 $\mathbb{E}\|\boldsymbol{g}\|_2^2\le\|\nabla F\|_2^2+\sigma^2/B$：定理 2.1 中可取 $c_g=1$、$\sigma_g^2=\sigma^2/B$，邻域项成为 $\frac{\eta L\sigma^2}{2\mu B}$。增大 $B$ 或减小 $\eta$ 都能压噪声，但每步代价随 $B$ 线性增长，且 $\eta$ 太小时因子 $1-\eta\mu$ 接近 $1$。

邻域只通过比值 $\eta/B$ 依赖这两个量，这正是[随机梯度与采样](sgd-sampling.md) 中线性缩放规则（linear scaling rule）的定量来源。

定理 2.1 与定理 3.1 还给出步长的两种用法：固定步长同时决定收敛速度（因子 $1-\eta\mu$）与噪声精度（邻域半径正比于 $\eta$）；按 $1/t$ 量级递减则把噪声项压到零。实践中的分段常数步长、余弦退火与预热（warmup）都是在「先大步快跑、再小步收敛」之间折中；批大小与步长的配合见[随机梯度与采样](sgd-sampling.md)。

## 例题

!!! example "例 1（固定步长的邻域与速度）"
    某强凸光滑问题满足 $\mu=1$、$L=4$、$c_g=1$、$\sigma_g^2=2$，初始间隙 $F(\boldsymbol{x}_0)-F^*=10$。取 $\eta=\frac{1}{Lc_g}$ 与 $\eta=0.125$，用定理 2.1 估计不消失邻域与进入该邻域所需的步数。

??? note "解答"
    $\eta=\frac{1}{Lc_g}=0.25$ 时 $1-\eta\mu=0.75$，邻域半径 $\frac{\eta L\sigma_g^2}{2\mu}=1$。把「进入邻域」理解为初值项 $10(1-\eta\mu)^t$ 降到噪声项 $1$ 以下，则需 $10\times0.75^t\le1$，即 $t\ge\lceil\ln10/\ln(4/3)\rceil=9$ 步。

    步长减半到 $\eta=0.125$ 时邻域缩小到 $0.5$，但 $1-\eta\mu=0.875$；同理需 $10\times0.875^t\le0.5$，即 $t\ge\lceil\ln20/\ln(8/7)\rceil=23$ 步。精度与速度此消彼长，这正是用递减步长替代固定步长的动机。

!!! example "例 2（递减步长的 $\mathcal{O}(1/t)$ 界）"
    设 $F$ 满足假设 1.1 且 $c_g=0$，$\mu=1$、$\sigma_g^2=2$，$\|\boldsymbol{x}_0-\boldsymbol{x}^*\|_2^2=10$。取 $\eta_t=\frac{1}{t+2}$，求定理 3.1 的常数 $c$ 以及 $t=99$ 与 $t=999$ 时的误差界。

??? note "解答"
    $\mu=1$，故 $c=\max\{10,2\}=10$：初值项占优。由定理 3.1，$\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^*\|_2^2\le\frac{10}{t+1}$；$t=99$ 时为 $0.1$，$t=999$ 时为 $0.01$。误差每降一个数量级需要十倍步数，与 $\mathcal{O}(1/t)$ 的阶一致；而例 1 的固定步长无论迭代多久，界里都保留不消失的噪声项。

## 习题

1. 用积分比较证明：在定理 4.1 中取 $\eta_i=\frac{1}{\sqrt{i+1}}$ 时，右端为 $\mathcal{O}\big(\frac{\ln t}{\sqrt t}\big)$。
2. 设单样本梯度的均方偏差为 $\sigma^2$，采样有放回。把批量从 $B$ 扩大到 $64B$，噪声造成的不消失邻域（由定理 2.1 给出）变为原来的几分之几？为什么实践中不建议无限增大批大小？
3. 取 $N=10^{6}$、$\varepsilon=10^{-3}$，问题可微、强凸且 $L$-光滑。用上文的计算量表估算随机梯度法与全梯度法达到精度 $\varepsilon$ 各需多少个样本梯度，并解释差距的来源。

??? note "习题答案"
    **1.** 记 $n=t+1$。由积分比较，$\sum_{j=1}^{n}\frac1{\sqrt j}\ge\int_1^{n+1}\frac{dx}{\sqrt x}=2(\sqrt{n+1}-1)$，且 $\sum_{j=1}^{n}\frac1j\le1+\ln n$。代入定理 4.1，分子为 $\mathcal{O}(1+\ln(t+1))$，而分母至少为 $2(\sqrt{t+2}-1)$，故右端为 $\mathcal{O}(\ln t/\sqrt t)$。

    **2.** 由[随机梯度与采样](sgd-sampling.md) 的命题 4.1，有放回时均方噪声为 $\sigma^2/B$；把定理 2.1 中的 $\sigma_g^2$ 换成 $\sigma^2/B$（同时取 $c_g=1$），邻域项为 $\frac{\eta L\sigma^2}{2\mu B}$，故批量从 $B$ 变为 $64B$ 时邻域变为原来的 $\frac{1}{64}$。每步代价正比于 $B$，且经验上大批量训练的测试误差往往更大，故批大小存在实际的最优区间。

    **3.** 随机梯度法需 $\mathcal{O}(1/\varepsilon)=10^{3}$ 个样本梯度；全梯度法需 $\mathcal{O}(N\ln(1/\varepsilon))=10^{6}\times\ln(10^{3})\approx6.9\times10^{6}$ 个，约为随机法的 $7\times10^{3}$ 倍。差距来自每步代价：随机法每步只算一个样本，全梯度法每步要遍历全部 $N$ 个样本，即使迭代次数只有 $\mathcal{O}(\ln(1/\varepsilon))$，样本梯度总数仍远大于随机法。

## 相关页面

- 栏目索引：[随机优化算法](sgd.md)、[最优化](index.md)
- 前置：[鞅过程](../probability/martingale.md)（双期望定理）、[古典迭代法](../numerical-linear-algebra/classical-iteration.md)（迭代格式加收敛速率的分析套路）
- 对照：[梯度下降法](gradient-descent.md)（确定性情形的收敛率与线搜索）、[梯度类方法与加速](gradient-accelerated.md)
- 后续：[方差缩减与前沿](variance-reduction.md)、[动量与自适应步长](sgd-momentum-adaptive.md)
