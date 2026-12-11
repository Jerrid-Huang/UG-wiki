# 随机优化算法

机器学习把训练归结为极小化 $N$ 个样本上的平均损失，而 $N$ 常常是百万量级，每一步都计算全梯度的做法在计算上不可行。随机梯度下降（stochastic gradient descent, SGD）只用一个样本或一小批样本的梯度代替全梯度，把每步代价从 $O(N)$ 降到 $O(B)$，代价是引入不消失的噪声。本页是这个主题的入口：下面三页分别回答估计、方向与极限三个问题。

!!! tip "前置与后续"
    前置：凸函数与 $\mu$-强凸、$L$-光滑性的定义（见[凸函数](convex-functions.md)），条件期望与双期望定理（见[鞅过程](../math/probability/martingale.md)），以及[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)中「迭代格式加收敛速率」的分析套路。后续：用 SAG、SAGA、SVRG 降低方差的技术见[方差缩减与前沿](variance-reduction.md)；随机算法的概率方法背景见[概率分析与随机化算法](../algo/probabilistic.md)。

## 起点：一个有限和问题

监督学习把训练写成有限和：

$$\min_{\boldsymbol{x}\in\mathbb{R}^{n}} f(\boldsymbol{x})=\frac{1}{N}\sum_{i=1}^{N}f_i(\boldsymbol{x}),\qquad \nabla f(\boldsymbol{x})=\frac{1}{N}\sum_{i=1}^{N}\nabla f_i(\boldsymbol{x}).$$

全梯度每步要算 $N$ 个样本梯度；随机梯度每步只算 $B$ 个，用 $\frac{1}{B}\sum_{s\in I_k}\nabla f_s(\boldsymbol{x}_k)$ 代替 $\nabla f$。无偏性 $\mathbb{E}\big[\frac{1}{B}\sum_{s\in I_k}\nabla f_s(\boldsymbol{x})\big]=\nabla f(\boldsymbol{x})$ 保证了方向不偏，剩下的全部问题都落在噪声上：均方噪声是 $\frac{\sigma^{2}}{B}\cdot\frac{N-B}{N-1}$，它只随 $B$ 缩小，随迭代步数不缩小。

## 三条主线

一页拆成三页，是因为三个问题各自独立：

- **估计**：随机梯度是什么样的估计、噪声有多大、批大小怎么影响它。[随机梯度与采样](sgd-sampling.md) 从有限和形式讲到无偏性、无放回采样与批大小。
- **方向**：方差不变时怎样让每一步走得更聪明——动量、Nesterov 校正、逐分量步长。[动量与自适应步长](sgd-momentum-adaptive.md) 讲这两类技巧。
- **极限**：噪声不消失时还能保证什么收敛率、步长该怎么取、下界在哪里。[随机梯度的收敛性](sgd-convergence.md) 给出三个定理与一张计算量对照表。

三者的结论互相引用：方向那页的加速要拿收敛率那页的界去衡量，收敛率那页的邻域项又直接决定估计那页的批大小怎么取。

## 噪声为什么是主要矛盾

确定性梯度法每步都精确下降，误差按 $(1-\alpha\mu)^{t}$ 几何衰减到 $0$；随机梯度法每步还在梯度里注入新噪声，于是精度停在半径正比于步长的邻域上（见[随机梯度的收敛性](sgd-convergence.md)定理 2.1），步长越小邻域越小、进入邻域越慢。

三种手段因此互不替代：改估计（无放回采样、增大批、方差缩减）压的是噪声本身；改方向（动量、逐分量步长）让同样的噪声走得更有用；调步长（warmup、余弦退火）在速度与精度之间换位置。

## 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [随机梯度与采样](sgd-sampling.md) | 有限和形式、SGD 格式与无偏性、小批量与随机洗牌、无放回采样降方差、批大小与线性缩放 |
| [动量与自适应步长](sgd-momentum-adaptive.md) | 动量法与指数加权展开、Nesterov 格式的等价改写、AdaGrad、RMSProp、Adam 与偏差修正 |
| [随机梯度的收敛性](sgd-convergence.md) | 强凸固定步长与递减步长的收敛率、凸问题的加权平均、计算量比较、学习率调度 |

按上表顺序读最省力：先弄清估计与噪声，再看不改方差的两种修法，最后读收敛率，才知道每页的技巧各自换来了什么。

## 推荐路线

- 只想知道训练时批大小与学习率怎么定：读[随机梯度与采样](sgd-sampling.md)与[动量与自适应步长](sgd-momentum-adaptive.md)，收敛率那页只看第 2 节的邻域公式。
- 要读懂收敛性证明、或比较不同算法的理论保证：三页按顺序读，重点是[随机梯度的收敛性](sgd-convergence.md)中定理 3.1 与定理 4.1 的证明。
- 想从 SGD 往更省内存、更快的方法走：读完前两页直接接[方差缩减与前沿](variance-reduction.md)。

## 记号

三页共用一套记号，只有一处位置差异：步长在迭代格式里记作 $\alpha_k$，在收敛率定理里记作 $\eta_t$ 或 $\eta$，指的是同一个量；批大小记作 $B$，单样本梯度的均方偏差记作 $\sigma^{2}$，强凸问题里的噪声上界记作 $\sigma_g^{2}$；$\boldsymbol{x}^{*}$ 一律指最小值点，$\mu$ 与 $L$ 指强凸参数与光滑常数。

## 例题

!!! example "例（一步小批量的噪声有多大）"
    设 $N=10^{6}$，单样本梯度的均方偏差 $\sigma^{2}=4$，批大小 $B=100$，采样有放回。求小批量平均梯度的标准差与每步的计算代价，并说明为什么不能靠调小步长来压噪声。

??? note "解答"
    均方误差为 $\frac{\sigma^{2}}{B}=\frac{4}{100}=0.04$，标准差为 $\sqrt{0.04}=0.2$；每步只算 $100$ 个样本梯度，代价是全梯度的 $10^{-4}$，而全梯度一步的噪声为零——这就是「用噪声换速度」的准确含义。

    噪声与信号的比值是 $\frac{\alpha\sigma/\sqrt{B}}{\alpha\|\nabla f(\boldsymbol{x})\|_2}=\frac{\sigma}{\sqrt{B}\,\|\nabla f(\boldsymbol{x})\|_2}$，其中步长 $\alpha$ 被消掉：调小 $\alpha$ 会把信号位移与噪声位移同时压小，比值不变，只是收敛更慢。要真正压低这个比值，只能增大 $B$，或者换用[动量与自适应步长](sgd-momentum-adaptive.md)与[方差缩减与前沿](variance-reduction.md)里的办法。

    若改用无放回采样，折扣因子为 $\frac{10^{6}-100}{10^{6}-1}$，与 $1$ 相差不到 $10^{-4}$，所以这个规模下两种采样的差别看不出来；批大小占 $N$ 的比例大起来时（见[随机梯度与采样](sgd-sampling.md)命题 3.1）折扣才会明显。

## 相关页面

- 分页：[随机梯度与采样](sgd-sampling.md)、[动量与自适应步长](sgd-momentum-adaptive.md)、[随机梯度的收敛性](sgd-convergence.md)
- 先修：[凸函数](convex-functions.md)、[鞅过程](../math/probability/martingale.md)、[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)
- 后续：[方差缩减与前沿](variance-reduction.md)
- 同栏目：[最优化](./index.md)
- 相关：[概率分析与随机化算法](../algo/probabilistic.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)

