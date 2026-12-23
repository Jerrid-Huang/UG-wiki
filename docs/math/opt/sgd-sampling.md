# 随机梯度与采样

机器学习把训练归结为极小化 $N$ 个样本上的平均损失，而 $N$ 常达百万量级，每步都计算全梯度的做法在计算上不可行。本页回答三个问题：随机梯度为什么是全梯度的无偏估计；小批量与随机洗牌把方差压到多少；批大小在噪声、每步代价与泛化之间怎样取舍。本页只建立这些估计量的均值与方差，为后续的收敛率分析提供输入。

!!! tip "前置与后续"
    前置：期望、方差与条件期望见[概率论基础](../probability/foundations.md)，双期望定理见[鞅过程](../probability/martingale.md)。
    后续：无偏性与方差如何进入收敛率见[随机梯度的收敛性](sgd-convergence.md)；不改方差、只改方向与逐分量步长的技巧见[动量与自适应步长](sgd-momentum-adaptive.md)；把方差项本身消掉的方法见[方差缩减与前沿](variance-reduction.md)。

## 1. 有限和问题与随机梯度下降

监督学习只拿到有限个样本时，训练目标通常写成这些样本损失的平均；为了让目标可微，用光滑损失代替 $0$–$1$ 损失。这样的目标有有限和结构，因而能用单样本梯度估计全梯度。

!!! abstract "定义 1.1（有限和形式）"
    设 $\boldsymbol{x}\in\mathbb{R}^{n}$，$f_i:\mathbb{R}^{n}\to\mathbb{R}$ 是第 $i$ 个样本的**损失函数**（loss），$i=1,\dots,N$。称

    $$\min_{\boldsymbol{x}\in\mathbb{R}^{n}}\ f(\boldsymbol{x})=\frac{1}{N}\sum_{i=1}^{N}f_i(\boldsymbol{x})$$

    为**有限和形式**（finite-sum form）。

全梯度 $\nabla f(\boldsymbol{x})=\frac{1}{N}\sum_{i=1}^{N}\nabla f_i(\boldsymbol{x})$ 需要遍历全部数据，代价是单个样本的 $N$ 倍。随机方法用少量样本的梯度代替它。

!!! abstract "定义 1.2（随机梯度下降）"
    给定初始点 $\boldsymbol{x}_0$。在第 $k$ 步独立地从 $\{1,2,\dots,N\}$ 中等概率抽取下标 $s_k$，按

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k)$$

    更新，称为**随机梯度下降**（stochastic gradient descent，SGD）；$\alpha_k>0$ 称为**步长**（step size），机器学习中也叫**学习率**（learning rate）。

定义 1.2 不显含系数 $1/N$：单个样本的梯度本身就是全梯度的无偏估计，而 $\nabla f$ 已经是平均。

## 2. 随机梯度的无偏性

要分析噪声，先确定随机梯度的均值；均值与全梯度重合，是后面计算方差的出发点。

!!! abstract "命题 2.1（随机梯度的条件期望）"
    设 $\boldsymbol{x}_0$ 给定，$\boldsymbol{x}_k$ 只依赖 $\{\boldsymbol{x}_0,s_0,\dots,s_{k-1}\}$。则

    $$\mathbb{E}\big[\nabla f_{s_k}(\boldsymbol{x}_k)\mid\boldsymbol{x}_k\big]=\nabla f(\boldsymbol{x}_k).$$

??? note "证明"
    **要证**：以 $\boldsymbol{x}_k$ 为条件时，单样本梯度的条件期望恰为全梯度 $\nabla f(\boldsymbol{x}_k)$。

    **已知**：定义 1.2 中 $s_k$ 在 $\{1,\dots,N\}$ 上等概率抽取，且与 $(\boldsymbol{x}_0,s_0,\dots,s_{k-1})$ 独立；定义 1.1 中 $f=\frac{1}{N}\sum_{i=1}^{N}f_i$，故 $\nabla f=\frac{1}{N}\sum_{i=1}^{N}\nabla f_i$。

    **第一步（把条件期望写成 $N$ 项平均）**：固定 $\boldsymbol{x}_k=\boldsymbol{x}$ 后，$s_k$ 的条件分布仍是 $\{1,\dots,N\}$ 上的等概率分布，条件期望就是按概率加权平均：

    $$\mathbb{E}\big[\nabla f_{s_k}(\boldsymbol{x})\mid\boldsymbol{x}\big]=\frac{1}{N}\sum_{i=1}^{N}\nabla f_i(\boldsymbol{x}).$$

    **第二步（把右端认成 $\nabla f(\boldsymbol{x})$）**：右端正是定义 1.1 中 $f$ 的梯度，故逐点有 $\mathbb{E}[\nabla f_{s_k}(\boldsymbol{x})\mid\boldsymbol{x}]=\nabla f(\boldsymbol{x})$。

    **第三步（升级为随机变量等式）**：条件期望是随机变量。由于 $s_k$ 与 $\boldsymbol{x}_k$ 独立，$\boldsymbol{x}_k$ 取任何值时第二步的等式都成立，故在随机变量意义下有 $\mathbb{E}[\nabla f_{s_k}(\boldsymbol{x}_k)\mid\boldsymbol{x}_k]=\nabla f(\boldsymbol{x}_k)$。

    **结论**：单样本梯度是全梯度的无偏估计。$\square$

无偏性只用到等概率抽取，不需要凸性或光滑性；方差则取决于批大小与采样方式。

## 3. 小批量与随机洗牌

每步只用一个样本的方差太大。实际做法是每步抽取 $B$ 个样本组成小批量，用平均梯度更新；采样是否放回会影响批内梯度之间的相关性。

!!! abstract "定义 3.1（小批量与随机洗牌）"
    取大小为 $B$ 的批次 $I_k$（有放回时由 $B$ 次独立等概率抽取得到，无放回时是 $B$ 元子集），且其抽取与 $\boldsymbol{x}_k$ 独立，令

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha_k}{B}\sum_{s\in I_k}\nabla f_s(\boldsymbol{x}_k),$$

    称为**小批量随机梯度法**（mini-batch SGD）。系数 $1/B$ 保证平均梯度仍是 $\nabla f$ 的无偏估计。若先把下标随机排列为 $\sigma_1,\dots,\sigma_N$，再依次取连续的长度 $B$ 时段，则称采样为**随机洗牌**（random shuffling）；访问完 $N$ 个样本称为一个 **epoch**。

系数 $1/B$ 不能省：省掉它，平均梯度就变成全梯度的 $B$ 倍，无偏性随之丧失。洗牌的好处是一个 epoch 内每个样本恰好被访问一次，既不重复也不遗漏。

## 4. 无放回采样降低方差

无放回比有放回「更准」不只是经验，它在方差上成立。对固定的 $\boldsymbol{x}$，记单样本梯度的均方偏差

$$\sigma^{2}=\frac{1}{N}\sum_{i=1}^{N}\big\|\nabla f_i(\boldsymbol{x})-\nabla f(\boldsymbol{x})\big\|_2^{2}.$$

!!! abstract "命题 4.1（无放回采样降低梯度方差）"
    设 $N\ge2$、$1\le B\le N$。对固定的 $\boldsymbol{x}$ 与大小为 $B$ 的批 $I$，小批量平均梯度的均方误差满足

    $$\mathbb{E}\Big\|\frac{1}{B}\sum_{s\in I}\nabla f_s(\boldsymbol{x})-\nabla f(\boldsymbol{x})\Big\|_2^{2}=\begin{cases}\dfrac{\sigma^{2}}{B}, & \text{有放回},\\\dfrac{\sigma^{2}}{B}\cdot\dfrac{N-B}{N-1}, & \text{无放回}.\end{cases}$$

??? note "证明"
    **要证**：有放回时均方误差为 $\sigma^{2}/B$，无放回时为 $\frac{\sigma^{2}}{B}\cdot\frac{N-B}{N-1}$。

    **已知**：记中心化梯度 $\boldsymbol{h}_i=\nabla f_i(\boldsymbol{x})-\nabla f(\boldsymbol{x})$，则 $\frac{1}{N}\sum_{i}\boldsymbol{h}_i=\boldsymbol{0}$、$\frac{1}{N}\sum_{i}\|\boldsymbol{h}_i\|_2^{2}=\sigma^{2}$；有放回时 $B$ 个下标相互独立，无放回时互不重复，两种方式下单下标边缘分布都均匀。

    **第一步（把误差写成 $B$ 个 $\boldsymbol{h}_s$ 的平均）**：对任意批 $I$，

    $$\frac{1}{B}\sum_{s\in I}\nabla f_s(\boldsymbol{x})-\nabla f(\boldsymbol{x})=\frac{1}{B}\sum_{s\in I}\boldsymbol{h}_s,$$

    故只需算 $\mathbb{E}\|\frac{1}{B}\sum_{s\in I}\boldsymbol{h}_s\|_2^{2}$。把它的 $B^{2}$ 个内积按 $s=t$ 与 $s\ne t$ 分组：

    $$\mathbb{E}\Big\|\frac{1}{B}\sum_{s\in I}\boldsymbol{h}_s\Big\|_2^{2}=\frac{1}{B^{2}}\Big(\sum_{s\in I}\mathbb{E}\|\boldsymbol{h}_s\|_2^{2}+\sum_{s\ne t\in I}\mathbb{E}\big[\boldsymbol{h}_s^{\top}\boldsymbol{h}_t\big]\Big).$$

    **第二步（算对角项）**：单个下标边缘均匀，故 $\mathbb{E}\|\boldsymbol{h}_s\|_2^{2}=\sigma^{2}$，$B$ 项合计 $B\sigma^{2}$。

    **第三步（算交叉项）**：有放回时 $s\ne t$ 的两个下标独立，$\mathbb{E}[\boldsymbol{h}_s^{\top}\boldsymbol{h}_t]=0$。无放回时有序对 $(s,t)$ 在全部 $N(N-1)$ 个有序对上均匀，由 $\|\sum_{i}\boldsymbol{h}_i\|_2^{2}=\sum_{i}\|\boldsymbol{h}_i\|_2^{2}+\sum_{i\ne j}\boldsymbol{h}_i^{\top}\boldsymbol{h}_j$ 得

    $$\frac{1}{N(N-1)}\sum_{i\ne j}\boldsymbol{h}_i^{\top}\boldsymbol{h}_j=\frac{0-N\sigma^{2}}{N(N-1)}=-\frac{\sigma^{2}}{N-1}.$$

    这样的有序对有 $B(B-1)$ 个，故交叉项合计 $-B(B-1)\frac{\sigma^{2}}{N-1}$。

    **第四步（代回并整理）**：

    $$\frac{1}{B^{2}}\Big(B\sigma^{2}-B(B-1)\frac{\sigma^{2}}{N-1}\Big)=\frac{\sigma^{2}}{B}\Big(1-\frac{B-1}{N-1}\Big)=\frac{\sigma^{2}}{B}\cdot\frac{N-B}{N-1}.$$

    **结论**：有放回为 $\frac{\sigma^{2}}{B}$，无放回为 $\frac{\sigma^{2}}{B}\cdot\frac{N-B}{N-1}$；因子 $\frac{N-B}{N-1}$ 在 $2\le B\le N$ 时小于 $1$，故同一批量下无放回采样的方差更小，批越大差距越明显。$\square$

当 $B\ll N$ 时因子接近 $1$，无放回的收益可以忽略；只有批大小与 $N$ 可比时，洗牌才在方差上明显优于有放回。

## 5. 批大小：噪声、代价与泛化

由命题 4.1，均方噪声按 $1/B$ 衰减，标准差按 $1/\sqrt{B}$ 衰减；而每步代价正比于 $B$。因此在每个 epoch 总计算量固定的前提下，「小批量多步」与「大批量少步」花的是同一笔预算，差别落在噪声结构上。

以有放回采样为例，一步之内噪声位移与信号位移之比为

$$\frac{\text{噪声幅度}}{\text{信号幅度}}=\frac{\alpha_k\sigma/\sqrt{B}}{\alpha_k\|\nabla f(\boldsymbol{x})\|_2}=\frac{\sigma}{\sqrt{B}\,\|\nabla f(\boldsymbol{x})\|_2}.$$

这个比值与步长 $\alpha_k$ 无关，只随 $B$ 按 $1/\sqrt{B}$ 下降——这正是「批越大方向越准」的定量版本，也说明单靠调小 $\alpha_k$ 压不住噪声。

批大小还受泛化制约：经验上大批量训练的测试误差偏大，小批量的噪声有助于逃离尖锐的局部极小。因此大批量训练常同时放大步长：把 $B$ 乘以 $k$ 时把步长也乘以 $k$，称为**线性缩放规则**（linear scaling rule）。它有一个定量依据：在强凸光滑问题中，[随机梯度的收敛性](sgd-convergence.md) 的定理 2.1（该页把常值步长记为 $\eta$，即本页的 $\alpha_k$）给出固定步长的误差界；把方差上界换成命题 4.1 的 $\sigma^{2}/B$ 后，由噪声决定的不消失邻域只依赖比值 $\eta/B$。于是同步缩放保持邻域不变；只要放大后的步长仍在稳定范围内，达到同一精度所需的步数就会减少。

## 例题

!!! example "例 1（单步随机梯度的期望与方差）"
    设 $N=4$，$f_i(x)=\frac{1}{2}(x-a_i)^{2}$，$a=(0,2,4,6)$，取 $x_0=0$、$\alpha=0.5$。求 $x_1$ 的全部可能取值、$\mathbb{E}x_1$ 与 $\operatorname{Var}x_1$，并与一步全梯度下降比较。

??? note "解答"
    这里 $\nabla f(x)=\frac{1}{4}\sum_i(x-a_i)=x-3$，故一步全梯度下降给出 $0-0.5\times(-3)=1.5$。单样本一步为 $x_1=0-0.5(0-a_s)=0.5a_s$，取值 $0,1,2,3$ 各以 $\frac{1}{4}$ 的概率出现，于是 $\mathbb{E}x_1=1.5$，与全梯度下降相同——这正是命题 2.1 的结论。

    又 $\mathbb{E}x_1^{2}=\frac{0+1+4+9}{4}=3.5$，故 $\operatorname{Var}x_1=3.5-1.5^{2}=1.25$；而在 $x_0=0$ 处，单样本梯度的均方偏差为 $\sigma^{2}=\frac{3^{2}+1^{2}+1^{2}+3^{2}}{4}=5$，且 $\alpha^{2}\sigma^{2}=0.25\times5=1.25$，与命题 4.1 中 $B=1$ 时的 $\sigma^{2}/B$ 一致。

!!! example "例 2（无放回的方差折扣）"
    设 $N=1000$、$\sigma^{2}=4$，取 $B=100$。分别求有放回与无放回时小批量平均梯度的均方误差与标准差，并算出方差折扣因子。

??? note "解答"
    有放回时均方误差为 $\frac{\sigma^{2}}{B}=\frac{4}{100}=0.04$，标准差为 $\sqrt{0.04}=0.2$。无放回时折扣因子为 $\frac{N-B}{N-1}=\frac{900}{999}\approx0.901$，均方误差约为 $0.0360$，标准差约为 $0.19$。

    折扣因子随 $B$ 变大而变小：$B=500$ 时为 $\frac{500}{999}\approx0.50$，$B=N$ 时恰好为 $0$（批就是全体，平均梯度恒等于全梯度）。这也解释了为什么批越大，无放回与有放回的差别越不能被忽略。

## 习题

1. 给定 $N$，求使无放回采样的方差降为有放回一半的批大小 $B$；再说明 $B=N$ 时方差为什么恰好为 $0$。
2. 设 $\sigma^{2}=25$，采样为有放回，要求小批量平均梯度的标准差不超过 $0.1$，批大小至少取多少？若改用无放回、$N=10^{4}$，所需批量会更大还是更小？
3. 设 $N=4$、$f_i(x)=\frac{1}{2}(x-a_i)^{2}$、$a=(0,2,4,6)$，取 $B=2$ 的无放回批。求该批平均梯度的方差，并与 $\sigma^{2}/B$ 比较。

??? note "习题答案"
    **1.** 令 $\frac{N-B}{N-1}=\frac{1}{2}$，得 $B=\frac{N+1}{2}$。$B=N$ 时批 $I$ 就是全体下标，$\frac{1}{B}\sum_{s\in I}\nabla f_s(\boldsymbol{x})=\nabla f(\boldsymbol{x})$ 恒成立，误差为 $0$，与因子 $\frac{N-N}{N-1}=0$ 一致。

    **2.** 标准差为 $\frac{\sigma}{\sqrt{B}}=\frac{5}{\sqrt{B}}\le0.1$，故 $B\ge2500$。改用无放回时方差还要乘 $\frac{N-B}{N-1}<1$，同样的 $B$ 已经达标，故所需批量可以更小（$N=10^{4}$、$B=2500$ 时因子为 $\frac{7500}{9999}\approx0.75$，标准差约为原来的 $0.87$ 倍）。

    **3.** 由例 1，$\sigma^{2}=5$，有放回时为 $\frac{5}{2}=2.5$；无放回时乘因子 $\frac{4-2}{4-1}=\frac{2}{3}$，得 $\frac{5}{3}\approx1.67$，即降为原来的 $\frac{2}{3}$。

## 相关页面

- 概览：[随机优化算法](sgd.md)
- 后续：[随机梯度的收敛性](sgd-convergence.md)、[动量与自适应步长](sgd-momentum-adaptive.md)、[方差缩减与前沿](variance-reduction.md)
- 先修：[概率论基础](../probability/foundations.md)、[鞅过程](../probability/martingale.md)
- 同栏目：[最优化](index.md)
