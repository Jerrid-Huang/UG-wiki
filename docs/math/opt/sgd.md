# 随机优化算法

机器学习把训练写成大量样本上的平均损失，样本数常达百万量级，每步都遍历全部数据的全梯度法在计算上不可行。随机梯度下降（stochastic gradient descent，SGD）只算一小批样本的梯度，把每步代价降到批大小量级，代价是引入不随步数消失的噪声。本页是这组三页的入口：下面统一问题与记号，给出三页的分工、三条收敛结论的对照与一条串起三页的读法。

!!! tip "前置与后续"
    前置：强凸与光滑的定义见[凸函数](convex-functions.md)，条件期望与双期望定理见[鞅过程](../probability/martingale.md)，「迭代格式加收敛速率」的分析套路见[古典迭代法](../numerical-linear-algebra/classical-iteration.md)。
    后续：把方差项消掉的办法见[方差缩减与前沿](variance-reduction.md)，随机算法的概率背景见[概率分析与随机化算法](../../cs/algo/probabilistic.md)。

## 1. 问题与记号

设样本数为 $N$、第 $i$ 个样本的损失为 $f_i$、参数为 $\boldsymbol{x}\in\mathbb{R}^{n}$，第 $t$ 步从 $\{1,\dots,N\}$ 中抽取大小为 $B$ 的下标集 $I_t$ 并取步长 $\eta_t>0$。监督学习把训练写成有限和（finite-sum form），而实际计算用每步只抽 $B$ 个样本的小批量格式：

$$f(\boldsymbol{x})=\frac{1}{N}\sum_{i=1}^{N}f_i(\boldsymbol{x}),\qquad \boldsymbol{x}_{t+1}=\boldsymbol{x}_t-\frac{\eta_t}{B}\sum_{s\in I_t}\nabla f_s(\boldsymbol{x}_t).$$

第一式是全梯度法的最小化对象，第二式是小批量随机梯度下降（mini-batch SGD）；把目标写成期望 $F(\boldsymbol{x})=\mathbb{E}[f(\boldsymbol{x};\xi)]$（$\xi$ 为随机样本）时，[随机梯度的收敛性](sgd-convergence.md) 使用同一种平均损失，只是样本由分布生成。

全梯度 $\nabla f(\boldsymbol{x})=\frac{1}{N}\sum_{i}\nabla f_i(\boldsymbol{x})$ 每步要算 $N$ 个样本梯度，第二式每步只算 $B$ 个。记小批量梯度 $\boldsymbol{g}_t=\frac{1}{B}\sum_{s\in I_t}\nabla f_s(\boldsymbol{x}_t)$，则 $\mathbb{E}[\boldsymbol{g}_t\mid\boldsymbol{x}_t]=\nabla f(\boldsymbol{x}_t)$；[随机梯度与采样](sgd-sampling.md) 的命题 1.1 给出这条无偏性，命题 3.1 给出无放回采样相对有放回的方差折扣。

三页共用下表记号。采样页的迭代点与步长记作 $\boldsymbol{x}_k$、$\alpha_k$，与这里的 $\boldsymbol{x}_t$、$\eta_t$ 是同一个量；收敛页用 $F$ 记期望目标，本页引用其结论时保留这个记号。各页的编号结论互不沿用，引用时写全目标页。

| 记号 | 含义 |
| :--- | :--- |
| $N$，$f_i$ | 样本数与第 $i$ 个样本的损失；$f=\frac{1}{N}\sum_{i=1}^{N}f_i$ 是有限和目标 |
| $\boldsymbol{x}_t$，$\eta_t$ | 第 $t$ 个迭代点与步长 |
| $B$，$I_t$ | 批大小与第 $t$ 步的下标集，$I_t\subset\{1,\dots,N\}$ |
| $\boldsymbol{g}_t$ | 小批量梯度 $\frac{1}{B}\sum_{s\in I_t}\nabla f_s(\boldsymbol{x}_t)$ |
| $\mu$，$L$，$\kappa$ | 强凸参数、光滑常数与条件数 $\kappa=L/\mu$ |
| $F$ | 期望目标 $F(\boldsymbol{x})=\mathbb{E}[f(\boldsymbol{x};\xi)]$（$\xi$ 为随机样本），与有限和 $f$ 是同一类平均损失 |
| $\sigma^{2}$ | 固定 $\boldsymbol{x}$ 后单样本梯度的均方偏差 $\frac{1}{N}\sum_{i=1}^{N}\|\nabla f_i(\boldsymbol{x})-\nabla f(\boldsymbol{x})\|_2^{2}$ |
| $\sigma_g^{2}$，$c_g$ | 二阶矩界 $\mathbb{E}\|\boldsymbol{g}\|_2^{2}\le\sigma_g^{2}+c_g\|\nabla F(\boldsymbol{x})\|_2^{2}$ 中的常数 |
| $\boldsymbol{x}^{*}$ | 最小值点，$\nabla F(\boldsymbol{x}^{*})=\boldsymbol{0}$ |
| $\bar{\boldsymbol{x}}_t$ | 加权平均 $\frac{\sum_{k=0}^{t}\eta_k\boldsymbol{x}_k}{\sum_{k=0}^{t}\eta_k}$ |
| $\theta$，$c_\theta$ | 递减步长 $\eta_t=\frac{\theta}{t+1}$ 的参数 $\theta>\frac{1}{2\mu}$；[随机梯度的收敛性](sgd-convergence.md) 定理 3.1 的常数 $c_\theta=\max\{\frac{2\theta^{2}\sigma_g^{2}}{2\mu\theta-1},\|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}\}$ |

## 2. 本页内容

三页分别回答估计、方向与极限三个问题。下表同时标出各页的编号结论，便于按需跳读。

| 页面 | 主要内容 |
| :--- | :--- |
| [随机梯度与采样](sgd-sampling.md) | 有限和形式（定义 1.1）、SGD 与小批量格式（定义 1.2、定义 2.1）、单样本梯度的无偏性（命题 1.1）、无放回采样的方差折扣（命题 3.1）、批大小、线性缩放与泛化 |
| [动量与自适应步长](sgd-momentum-adaptive.md) | 动量法（momentum method）与指数加权展开（定义 1.1、命题 1.1）、Nesterov 加速（randomized Nesterov acceleration）格式的等价改写（定义 2.1、命题 2.1）、AdaGrad（adaptive gradient）的逐分量步长（定义 3.1、命题 3.1）、RMSProp（root mean square propagation）与 Adam（adaptive moment estimation）的偏差修正（定义 4.1、命题 4.1） |
| [随机梯度的收敛性](sgd-convergence.md) | 假设 1.1（强凸、光滑、无偏与二阶矩界）、强凸固定步长（定理 2.1）、强凸递减步长（定理 3.1）、凸问题的加权平均（定理 4.1）、计算量比较与学习率调度 |

三条主线：

- **估计**：随机梯度是什么样的估计、噪声有多大、批大小怎么影响它。见[随机梯度与采样](sgd-sampling.md)。
- **方向**：方差不变时怎样让每一步走得更聪明——动量、Nesterov 校正与逐分量步长。见[动量与自适应步长](sgd-momentum-adaptive.md)。
- **极限**：噪声不消失时还能保证什么收敛率、步长该怎么取、下界在哪里。见[随机梯度的收敛性](sgd-convergence.md)。

三页的依赖是单向的：采样页给出无偏性与方差，方向页在不改方差的前提下改更新方向，收敛页把这两者合成误差界，再反推步长与批大小怎么取。三页的假设强弱不同：采样页只用无偏性，方向页的结论不依赖收敛假设，收敛页在凸性或强凸性之外还要二阶矩界，强凸的两行还要光滑性，其中定理 3.1 额外要求 $c_g=0$。

## 3. 误差结构与三条收敛结论

确定性全梯度法的误差按几何级数衰减到 $0$（见[梯度下降法](gradient-descent.md)的结论表）；随机梯度每步注入新噪声，固定步长只能停在误差量级与步长同阶的邻域。把步长按 $1/t$ 递减可以把邻域压到 $0$，代价是几何衰减变成 $O(1/t)$ 的代数衰减；失去强凸性后，只能对加权平均迭代点给函数值误差。下表把三条结论并排，三行都引用[随机梯度的收敛性](sgd-convergence.md) 的编号结论。

| 情形或方法 | 假设 | 速率 | 步长或每步代价 |
| :--- | :--- | :--- | :--- |
| 强凸、固定步长 | 假设 1.1：$F$ 是 $\mu$-强凸且 $L$-光滑，$\boldsymbol{g}$ 无偏，$\mathbb{E}\|\boldsymbol{g}\|_2^{2}\le\sigma_g^{2}+c_g\|\nabla F\|_2^{2}$ | $\mathbb{E}[F(\boldsymbol{x}_t)-F(\boldsymbol{x}^{*})]\le\frac{\eta L\sigma_g^{2}}{2\mu}+(1-\eta\mu)^{t}[F(\boldsymbol{x}_0)-F(\boldsymbol{x}^{*})]$ | 固定步长 $\eta$，范围见定理 2.1；每步 $B$ 个样本梯度 |
| 强凸、递减步长 | 假设 1.1 取 $c_g=0$，$\eta_t=\frac{\theta}{t+1}$ 且 $\theta>\frac{1}{2\mu}$ | $\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}\le\frac{c_\theta}{t+1}$ | 每步 $B$ 个样本梯度 |
| 凸、加权平均 | $F$ 凸，不可微时 $\nabla F$ 取次梯度（subgradient）；$\boldsymbol{g}$ 无偏且 $\mathbb{E}\|\boldsymbol{g}\|_2^{2}\le\sigma_g^{2}$ | $\mathbb{E}[F(\bar{\boldsymbol{x}}_t)-F(\boldsymbol{x}^{*})]\le\frac{\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}+\sigma_g^{2}\sum_{k=0}^{t}\eta_k^{2}}{2\sum_{k=0}^{t}\eta_k}$ | $\eta_k\approx\frac{1}{\sqrt{k}}$；每步 $B$ 个样本梯度 |
| 全梯度下降（对照） | $F$ 是 $\mu$-强凸且 $L$-光滑 | 线性（$Q$-线性），因子 $\bigl(\frac{\kappa-1}{\kappa+1}\bigr)^2$ | 步长 $\alpha=\frac{2}{L+\mu}$；每步 $N$ 个样本梯度 |

表中三行对应收敛页的定理 2.1、定理 3.1 与定理 4.1；最后一行是确定性情形的对照，见[梯度下降法](gradient-descent.md)的结论表。第一行的第一项 $\frac{\eta L\sigma_g^{2}}{2\mu}$ 与 $t$ 无关，是噪声造成的**不消失邻域**（neighborhood）：$\eta$ 越小邻域越小，但因子 $1-\eta\mu$ 越接近 $1$、进入邻域越慢。第二行用递减步长把邻域换成 $O(1/t)$；第三行取 $\eta_k=1/\sqrt{k}$ 时右端为 $O(\frac{\ln t}{\sqrt{t}})$。

三条误差口径不同：第一行是函数值差，第二行是迭代距离的平方，第三行是加权平均点的函数值差；跨行比较时不能混用。三种手段也因此互不替代：改估计（无放回采样、增大批、方差缩减（variance reduction））压噪声本身，改方向（动量、逐分量步长）让同样的噪声走得更有用，调步长（分段常数、余弦退火）在速度与精度之间换位置。

更细的结论与出处：

| 结论 | 内容 | 出处 |
| :--- | :--- | :--- |
| 单样本梯度的条件期望 | 给定当前迭代点，单样本梯度的条件期望等于全梯度 | [随机梯度与采样](sgd-sampling.md) 命题 1.1 |
| 无放回采样的方差 | 均方误差 $\frac{\sigma^{2}}{B}\cdot\frac{N-B}{N-1}$，因子在 $B\ge2$ 时严格小于 $1$ | 同页 命题 3.1 |
| 批大小的作用 | 均方噪声按 $1/B$、标准差按 $1/\sqrt{B}$ 缩小；噪声与信号之比与步长无关 | 同页 第 4 节 |
| 线性缩放规则 | $B$ 与步长同乘一个因子时精度不变，几何衰减更快 | 同页 第 4 节 |
| 动量方向的展开 | 当前更新方向是历史随机梯度的指数加权和 | [动量与自适应步长](sgd-momentum-adaptive.md) 命题 1.1 |
| Nesterov 格式 | 与动量法只在取梯度的点相差一个动量步 | 同页 命题 2.1 |
| AdaGrad 的累计位移 | 常数梯度方向上迭代 $K$ 步的累计位移为 $O(\sqrt{K})$，与梯度大小无关 | 同页 命题 3.1 |
| Adam 的偏差修正 | 两个矩除以各自的偏差因子后还原为梯度与梯度平方 | 同页 命题 4.1 |
| 不消失邻域 | 固定步长的误差停在 $\frac{\eta L\sigma_g^{2}}{2\mu}$ 量级的邻域 | [随机梯度的收敛性](sgd-convergence.md) 定理 2.1 |

!!! note "注（三个易错点）"
    - **固定步长不会收敛到最优**：定理 2.1 的界中与 $t$ 无关的第一项就是邻域，迭代后误差停在它里面；要把邻域压到零须用递减步长或消方差。
    - **$c_g=0$ 是额外假设**：它要求 $\mathbb{E}\|\boldsymbol{g}\|_2^2$ 有与 $\boldsymbol{x}$ 无关的全局上界 $\sigma_g^2$；定理 3.1 的 $O(1/t)$ 用了这条。
    - **方向方法不改方差**：动量、Nesterov、AdaGrad 与 Adam 的结论针对更新方向或逐分量步长，不能把表中的三条收敛定理直接外推给它们。

## 4. 代价：样本梯度计算量

速率之外，收敛页还以「达到给定精度 $\varepsilon>0$ 所需的样本梯度计算量」为口径比较随机算法与全梯度法：

| 问题类型 | 随机算法（SGD） | 全梯度法 |
| :--- | :--- | :--- |
| $F$ 凸（次梯度） | $O(1/\varepsilon^{2})$ | $O(N/\varepsilon^{2})$ |
| $F$ 可微强凸 | $O(1/\varepsilon)$ | $O(N/\varepsilon)$ |
| $F$ 可微强凸且 $L$-光滑 | $O(1/\varepsilon)$ | $O(N\ln(1/\varepsilon))$ |

前两行 SGD 只赢在每步只算一个样本梯度，关于 $\varepsilon$ 的阶与全梯度法相同；第三行全梯度法依赖 $\ln(1/\varepsilon)$，只有精度要求不高、即 $1/\varepsilon<N\ln(1/\varepsilon)$ 时 SGD 才更快，而大数据场景下这个条件容易满足。

## 5. 阅读路线

三页按「估计 → 方向 → 极限」的顺序读最省力，前一页的结论就是后一页的输入：

1. 先读[随机梯度与采样](sgd-sampling.md)。它给出有限和形式与无偏性（命题 1.1）、小批量与随机洗牌（random shuffling）的格式（定义 2.1），以及无放回采样的方差折扣（命题 3.1）；「批大小：噪声、代价与泛化」一节把批大小、噪声与每步代价放在一起，并给出线性缩放规则（linear scaling rule）。
2. 再读[动量与自适应步长](sgd-momentum-adaptive.md)。它给出两种不改方差的修法：动量与 Nesterov 改更新方向（定义 1.1、定义 2.1），AdaGrad、RMSProp 与 Adam 改逐分量步长（定义 3.1、定义 4.1）。
3. 最后读[随机梯度的收敛性](sgd-convergence.md)。先看假设 1.1 的误差分解，再读定理 2.1、定理 3.1 与定理 4.1；「计算量比较与学习率调度」一节用「达到给定精度的梯度计算量」把随机算法与全梯度法放在一起比较。

跳读入口：

- 只想要结论：看第 3 节的速率表，再按表内的定理号查[随机梯度的收敛性](sgd-convergence.md)的证明。
- 只关心自适应步长：直接读[动量与自适应步长](sgd-momentum-adaptive.md)的第 3–4 节。
- 只关心批大小与学习率怎么定：读[随机梯度与采样](sgd-sampling.md)与[随机梯度的收敛性](sgd-convergence.md)。
- 想读懂收敛性证明：按三页顺序读，重点是收敛页定理 3.1 与定理 4.1 的折叠证明。
- 想从 SGD 往更省内存、更快的方法走：读完前两页直接接[方差缩减与前沿](variance-reduction.md)。

## 6. 一个入口例题

!!! example "例 1（噪声、固定步长与动量的分工）"
    设 $N=4$、$f_i(x)=\frac{1}{2}(x-a_i)^2$、$a=(0,2,4,6)$，有限和 $f(x)=\frac{1}{2}(x-3)^2+\frac{5}{2}$（也记作 $F$），$x_0=0$。取 $B=2$ 的批，回答：
    1. 有放回时 $x_0$ 处小批量梯度相对全梯度的均方误差是多少？改用无放回时折扣因子是多少？
    2. 取固定步长 $\eta=\frac{1}{2}$，用[随机梯度的收敛性](sgd-convergence.md)的定理 2.1 估计 $\mathbb{E}[F(x_t)-F(x^{*})]$。
    3. 若随机梯度在相邻两步依次为 $3$ 与 $-3$，取步长 $\frac12$、动量系数 $0.9$，求前两步的速度并与普通 SGD 比较。

??? note "解答"
    先算基本量：$\nabla f_i(x)=x-a_i$、$\nabla f(x)=x-3$，故 $\mu=L=1$、$x^{*}=3$，且 $\sigma^{2}=\frac{1}{4}\sum_i(3-a_i)^2=\frac{9+1+1+9}{4}=5$。

    **1.** 由[随机梯度与采样](sgd-sampling.md)的命题 3.1，有放回时均方误差为 $\frac{\sigma^{2}}{B}=\frac{5}{2}$；无放回的折扣因子为 $\frac{N-B}{N-1}=\frac{4-2}{4-1}=\frac{2}{3}$，均方误差降为 $\frac{5}{2}\cdot\frac{2}{3}=\frac{5}{3}$。

    **2.** 批梯度的方差恒为 $\sigma^{2}/B=\frac{5}{2}$（因为 $\nabla f_i(x)-\nabla f(x)=3-a_i$ 与 $x$ 无关），故 $\mathbb{E}\|\boldsymbol{g}_t\|_2^{2}=\|\nabla F(x_t)\|_2^{2}+\frac{5}{2}$，即 $\sigma_g^{2}=\frac{5}{2}$、$c_g=1$。步长 $\eta=\frac12\le\frac{1}{Lc_g}=1$ 满足定理 2.1 的条件，代入得 $\mathbb{E}[F(x_t)-F(x^{*})]\le\frac{\eta L\sigma_g^{2}}{2\mu}+(1-\eta\mu)^{t}[F(x_0)-F(x^{*})]=\frac{5}{8}+(\frac12)^{t}\cdot\frac92$：初值项按几何级数衰减，误差最终停在量级 $\frac58$ 的邻域。这里 $c_g=1\ne0$，定理 3.1 的 $c_g=0$ 条件不满足（定义在全直线上的平方损失梯度无界）。对照全梯度下降：同样取 $\alpha=\frac12$，其误差每步缩小为原来的 $\frac14$，第 $k$ 步为 $\frac92(\frac14)^k$，按几何级数趋于 $0$。

    **3.** 由[动量与自适应步长](sgd-momentum-adaptive.md)的定义 1.1，记速度为 $v_k$、初值 $v_0=0$，取步长 $\frac12$ 得 $v_1=0.9\cdot0-\frac12\cdot3=-\frac32$，$v_2=0.9\cdot(-\frac32)-\frac12\cdot(-3)=\frac{3}{20}$。普通 SGD 两步位移为 $-\frac32$ 与 $\frac32$，方向交替；动量把第二步的反向位移从 $\frac32$ 压到 $\frac{3}{20}$，同向历史保留、反向成分抵消。

    三问依次用到采样页命题 3.1、收敛页定理 2.1 与方向页定义 1.1：批大小决定噪声 $\sigma^{2}/B$，固定步长决定邻域的大小与进入速度，动量系数只改变噪声如何累积。

## 7. 小结

- 三页分工：采样页给有限和、无偏性与方差，方向页在不改方差的前提下改方向与逐分量步长，收敛页把两者合成误差界。
- 随机梯度的均方噪声按 $1/B$ 下降，但不随迭代步数消失；固定步长只到邻域，递减步长给 $O(1/t)$，凸问题加权平均给 $O(\frac{\ln t}{\sqrt t})$。
- 批大小与步长可按线性缩放规则同比例放大：批噪声按 $1/B$ 缩小，步长同比例放大，邻域项不变而几何衰减更快（采样页「批大小：噪声、代价与泛化」一节）。
- 动量、Nesterov、AdaGrad、RMSProp 与 Adam 只改更新方向或逐分量步长；要消掉方差项本身，见[方差缩减与前沿](variance-reduction.md)。
- 比较速率前先看误差口径：函数值差、迭代距离平方与加权平均点的函数值差不是同一件事。

## 8. 术语速查

| 术语 | 英文 | 所在页 |
| :--- | :--- | :--- |
| 有限和形式 | finite-sum form | [随机梯度与采样](sgd-sampling.md) 定义 1.1 |
| 随机梯度下降 | stochastic gradient descent，SGD | 同页 定义 1.2 |
| 小批量随机梯度法 | mini-batch SGD | 同页 定义 2.1 |
| 随机洗牌 | random shuffling | 同页 定义 2.1 |
| 线性缩放规则 | linear scaling rule | 同页 第 4 节 |
| 动量法 | momentum method | [动量与自适应步长](sgd-momentum-adaptive.md) 定义 1.1 |
| Nesterov 加速 | randomized Nesterov acceleration | 同页 定义 2.1 |
| AdaGrad | adaptive gradient | 同页 定义 3.1 |
| RMSProp | root mean square propagation | 同页 定义 4.1 |
| Adam | adaptive moment estimation | 同页 定义 4.1 |
| 方差缩减 | variance reduction | [方差缩减与前沿](variance-reduction.md) |
| 不消失邻域 | neighborhood | [随机梯度的收敛性](sgd-convergence.md) 第 2 节 |

## 9. 相关页面

- 子页：[随机梯度与采样](sgd-sampling.md)、[动量与自适应步长](sgd-momentum-adaptive.md)、[随机梯度的收敛性](sgd-convergence.md)
- 先修：[凸函数](convex-functions.md)、[鞅过程](../probability/martingale.md)、[古典迭代法](../numerical-linear-algebra/classical-iteration.md)
- 后续：[方差缩减与前沿](variance-reduction.md)
- 对照与工具：[梯度下降法](gradient-descent.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[概率分析与随机化算法](../../cs/algo/probabilistic.md)
- 栏目索引：[最优化](index.md)
