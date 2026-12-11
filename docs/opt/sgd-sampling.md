# 随机梯度与采样

机器学习把训练归结为极小化 $N$ 个样本上的平均损失，而 $N$ 常常是百万量级，每步都计算全梯度的做法在计算上不可行。本页回答三个问题：随机梯度为什么是全梯度的无偏估计；小批量与随机洗牌把方差压到多少；批大小在噪声、每步代价与泛化之间怎么取舍。

!!! tip "前置与后续"
    前置：期望、方差与条件期望见[概率论基础](../math/probability/basics.md)，条件期望的一般性质（双期望定理）见[鞅过程](../math/probability/martingale.md)。后续：本页给出的无偏性与方差是收敛率分析的全部输入，见[随机梯度的收敛性](sgd-convergence.md)；不改方差而改方向与逐分量步长的两类技巧见[动量与自适应步长](sgd-momentum-adaptive.md)；把方差项本身消掉的办法见[方差缩减与前沿](variance-reduction.md)。

## 1. 有限和问题与随机梯度下降

### 1.1 有限和形式

监督学习假定样本 $(a_i,y_i)$ 取自未知分布，希望参数化预测函数 $\phi(\cdot;\boldsymbol{x})$ 的期望风险 $R(\phi)=\Pr(\phi(a)\ne y)$ 尽量小。实际只有 $N$ 个样本，于是改为极小化经验风险；为了让目标可微，再把 $0$–$1$ 损失换成光滑的损失函数 $L$，得到下面的有限和问题。

!!! abstract "定义 1.1（有限和形式）"
    设 $\boldsymbol{x}\in\mathbb{R}^{n}$，$f_i(\boldsymbol{x})=L(\phi(a_i;\boldsymbol{x}),y_i)$，称

    $$\min_{\boldsymbol{x}\in\mathbb{R}^{n}}\ f(\boldsymbol{x})=\frac{1}{N}\sum_{i=1}^{N}f_i(\boldsymbol{x})$$

    为随机优化问题的**有限和形式**（finite-sum form），$f_i$ 称为第 $i$ 个样本的**损失**（loss）。

全梯度 $\nabla f(\boldsymbol{x})=\frac{1}{N}\sum_{i=1}^{N}\nabla f_i(\boldsymbol{x})$ 需要遍历全部数据，代价是单个样本的 $N$ 倍。当数据量与模型参数量同时增长时，全梯度法在单机上不可行——这正是随机方法存在的理由。

### 1.2 随机梯度下降的格式

!!! abstract "定义 1.2（随机梯度下降）"
    在第 $k$ 步从 $\{1,2,\dots,N\}$ 中等概率抽取样本 $s_k$，按

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k)$$

    更新，称为**随机梯度下降**（stochastic gradient descent, SGD）；$\alpha_k>0$ 称为**步长**（step size），在机器学习中也叫**学习率**（learning rate）。

定义 1.2 中不显含系数 $1/N$：单个样本的梯度本身就是全梯度的无偏估计，而 $\frac{1}{N}\sum_{i}\nabla f_i$ 已经是平均。下面的命题说明「无偏」的确切含义。

### 1.3 无偏性

!!! abstract "命题 1.1（随机梯度的条件期望）"
    设 $\boldsymbol{x}_k$ 只依赖 $\{s_0,\dots,s_{k-1}\}$，则

    $$\mathbb{E}\big[\nabla f_{s_k}(\boldsymbol{x}_k)\mid\boldsymbol{x}_k\big]=\nabla f(\boldsymbol{x}_k).$$

??? note "证明"
    **要证**：以 $\boldsymbol{x}_k$ 为条件时，单样本梯度的条件期望恰为全梯度 $\nabla f(\boldsymbol{x}_k)$。

    **已知**：定义 1.2 中 $s_k$ 在 $\{1,\dots,N\}$ 上等概率抽取；定义 1.1 中 $f=\frac{1}{N}\sum_{i=1}^{N}f_i$，故 $\nabla f=\frac{1}{N}\sum_{i=1}^{N}\nabla f_i$；$\boldsymbol{x}_k$ 只依赖 $s_0,\dots,s_{k-1}$，与 $s_k$ 独立。

    **第一步：把条件期望写成 $N$ 项平均。** $\boldsymbol{x}_k$ 固定为 $\boldsymbol{x}$ 后，$s_k$ 的条件分布仍是 $\{1,\dots,N\}$ 上的等概率分布，条件期望就是按概率加权平均；这一步只用到「等概率抽取」，与本页任何光滑性假设无关：

    $$\mathbb{E}\big[\nabla f_{s_k}(\boldsymbol{x})\mid\boldsymbol{x}\big]=\frac{1}{N}\sum_{i=1}^{N}\nabla f_i(\boldsymbol{x}).$$

    **第二步：把右端认成 $\nabla f(\boldsymbol{x})$。** 右端正是定义 1.1 中 $f$ 的梯度公式本身（$\frac{1}{N}$ 可以提到梯度号外），故逐点有 $\mathbb{E}[\nabla f_{s_k}(\boldsymbol{x})\mid\boldsymbol{x}]=\nabla f(\boldsymbol{x})$。

    **第三步：把逐点等式升级为随机变量等式。** 条件期望是随机变量，要说明它在 $\boldsymbol{x}_k$ 的每个实现上都等于 $\nabla f(\boldsymbol{x}_k)$；这正是「$\boldsymbol{x}_k$ 与 $s_k$ 独立」的作用：$\boldsymbol{x}_k$ 取什么值都不改变 $s_k$ 的分布，故第二步的等式对每个实现都可用。

    **结论**：$\mathbb{E}\big[\nabla f_{s_k}(\boldsymbol{x}_k)\mid\boldsymbol{x}_k\big]=\nabla f(\boldsymbol{x}_k)$，即单样本梯度是全梯度的无偏估计。$\square$

## 2. 小批量与随机洗牌

每步只用一个样本的方差太大，实际做法是每步抽取 $B$ 个样本组成小批量（mini-batch），用平均梯度更新，$B$ 称为**批量大小**（batch size）。另一个常被忽略的细节是采样方式：实践中普遍采用无放回采样，即随机洗牌。

!!! abstract "定义 2.1（小批量与随机洗牌）"
    取大小为 $B$ 的下标集 $I_k\subset\{1,\dots,N\}$，令

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha_k}{B}\sum_{s\in I_k}\nabla f_s(\boldsymbol{x}_k),$$

    称为**小批量随机梯度法**（mini-batch SGD）；系数 $1/B$ 保证 $\frac{1}{B}\sum_{s\in I_k}\nabla f_s$ 仍是 $\nabla f$ 的无偏估计。若先把下标随机排列为 $\sigma_1,\dots,\sigma_N$，再依次取长度为 $B$ 的连续时段，则称采样为**随机洗牌**（random shuffling）；访问完 $N$ 个样本称为一个 **epoch**。

系数 $1/B$ 不能省：省掉它，平均梯度就变成全梯度的 $B$ 倍，无偏性随之丧失。洗牌的另一个好处是一个 epoch 内每个样本恰好被访问一次，既不重复也不遗漏，实现上比每步独立抽取更省事。

## 3. 无放回采样降低方差

无放回比有放回「更准」不只是经验，它在方差上成立。对固定的 $\boldsymbol{x}$，记单样本梯度偏差平方的均值 $\sigma^{2}=\frac{1}{N}\sum_{i}\|\nabla f_i(\boldsymbol{x})-\nabla f(\boldsymbol{x})\|_2^{2}$。

!!! abstract "命题 3.1（无放回采样降低梯度方差）"
    对固定的 $\boldsymbol{x}$ 与大小为 $B$ 的批 $I$，小批量平均梯度的均方误差满足

    $$\mathbb{E}\Big\|\frac{1}{B}\sum_{s\in I}\nabla f_s(\boldsymbol{x})-\nabla f(\boldsymbol{x})\Big\|_2^{2}=\begin{cases}\dfrac{\sigma^{2}}{B}, & \text{有放回},\\\dfrac{\sigma^{2}}{B}\cdot\dfrac{N-B}{N-1}, & \text{无放回}.\end{cases}$$

??? note "证明"
    **要证**：有放回时均方误差为 $\sigma^{2}/B$，无放回时为 $\frac{\sigma^{2}}{B}\cdot\frac{N-B}{N-1}$。

    **已知**：记中心化梯度 $\boldsymbol{h}_i=\nabla f_i(\boldsymbol{x})-\nabla f(\boldsymbol{x})$，则 $\frac{1}{N}\sum_{i}\boldsymbol{h}_i=\boldsymbol{0}$（由命题 1.1 的等概率平均）且 $\frac{1}{N}\sum_{i}\|\boldsymbol{h}_i\|_2^{2}=\sigma^{2}$；有放回时 $B$ 个下标相互独立，无放回时它们相互不重复，但两种方式下单个下标的边缘分布都均匀。

    **第一步：把误差写成 $B$ 个 $\boldsymbol{h}_s$ 的平均。** 这一步把确定量 $\nabla f(\boldsymbol{x})$ 从式中消掉，只留下均值为零的 $\boldsymbol{h}_s$，后面的期望才算得动。对任意批 $I$，

    $$\frac{1}{B}\sum_{s\in I}\nabla f_s(\boldsymbol{x})-\nabla f(\boldsymbol{x})=\frac{1}{B}\sum_{s\in I}\boldsymbol{h}_s,$$

    故只需算 $\mathbb{E}\|\frac{1}{B}\sum_{s\in I}\boldsymbol{h}_s\|_2^{2}$。把它的 $B^{2}$ 个内积按 $s=t$ 与 $s\ne t$ 分两组（纯代数）：

    $$\mathbb{E}\Big\|\frac{1}{B}\sum_{s\in I}\boldsymbol{h}_s\Big\|_2^{2}=\frac{1}{B^{2}}\Big(\sum_{s\in I}\mathbb{E}\|\boldsymbol{h}_s\|_2^{2}+\sum_{s\ne t\in I}\mathbb{E}\big[\boldsymbol{h}_s^{\top}\boldsymbol{h}_t\big]\Big).$$

    **第二步：算对角项。** 单个下标边缘均匀，故 $\mathbb{E}\|\boldsymbol{h}_s\|_2^{2}=\frac{1}{N}\sum_{i}\|\boldsymbol{h}_i\|_2^{2}=\sigma^{2}$（两种采样方式在这一项上没有区别），$B$ 项合计 $B\sigma^{2}$。

    **第三步：算交叉项。** 有放回时 $s\ne t$ 的两个下标独立，$\mathbb{E}[\boldsymbol{h}_s^{\top}\boldsymbol{h}_t]$ 由独立性分解成 $\langle\mathbb{E}\boldsymbol{h}_s,\mathbb{E}\boldsymbol{h}_t\rangle=\boldsymbol{0}$——这里用的正是中心化 $\frac{1}{N}\sum_i\boldsymbol{h}_i=\boldsymbol{0}$。无放回时有序对 $(s,t)$（$s\ne t$）在全部 $N(N-1)$ 个有序对上均匀，故每对的期望相同；用 $\|\sum_{i}\boldsymbol{h}_i\|_2^{2}=\sum_{i}\|\boldsymbol{h}_i\|_2^{2}+\sum_{i\ne j}\boldsymbol{h}_i^{\top}\boldsymbol{h}_j$ 反解出这个公共值：

    $$\frac{1}{N(N-1)}\sum_{i\ne j}\boldsymbol{h}_i^{\top}\boldsymbol{h}_j=\frac{1}{N(N-1)}\Big(\Big\|\sum_{i}\boldsymbol{h}_i\Big\|_2^{2}-\sum_{i}\|\boldsymbol{h}_i\|_2^{2}\Big)=\frac{0-N\sigma^{2}}{N(N-1)}=-\frac{\sigma^{2}}{N-1}.$$

    这样的有序对有 $B(B-1)$ 个，故交叉项合计 $-B(B-1)\frac{\sigma^{2}}{N-1}$。

    **第四步：代回并整理。** 把第二步、第三步的结果代回第一步的展开式，并通分：

    $$\frac{1}{B^{2}}\Big(B\sigma^{2}-B(B-1)\frac{\sigma^{2}}{N-1}\Big)=\frac{\sigma^{2}}{B}\Big(1-\frac{B-1}{N-1}\Big)=\frac{\sigma^{2}}{B}\cdot\frac{N-B}{N-1}.$$

    **结论**：有放回为 $\frac{\sigma^{2}}{B}$，无放回为 $\frac{\sigma^{2}}{B}\cdot\frac{N-B}{N-1}$；因子 $\frac{N-B}{N-1}\le1$ 在 $B\ge2$ 时严格小于 $1$，故同一批量下无放回采样的方差更小，批越大差距越明显。$\square$

## 4. 批大小：噪声、代价与泛化

由命题 3.1 可以读出批大小的全部作用：均方噪声按 $1/B$ 衰减，标准差按 $1/\sqrt{B}$ 衰减；每步代价正比于 $B$；并行度到一定程度就饱和。因此在**每 epoch 总计算量**固定的前提下，「小批量多步」与「大批量少步」花的是同一笔预算，差别落在噪声结构上。

噪声相对信号的大小，等于一步之内噪声位移与信号位移之比：

$$\frac{\text{噪声幅度}}{\text{信号幅度}}=\frac{\alpha\sigma/\sqrt{B}}{\alpha\|\nabla f(\boldsymbol{x})\|_2}=\frac{\sigma}{\sqrt{B}\,\|\nabla f(\boldsymbol{x})\|_2}.$$

这个比值与步长 $\alpha$ 无关，只随 $B$ 按 $1/\sqrt{B}$ 下降——这就是「批越大方向越准」的定量版本，也说明单靠调小 $\alpha$ 压不住噪声。

批大小的第三条约束来自泛化：实测批量越大测试误差越大，小批量的噪声有助于逃离鞍点与尖锐（泛化较差）的局部极小。于是大批量训练的标准做法是同时放大步长——把 $B$ 乘以 $k$ 时把 $\alpha$ 也乘以 $k$，称为**线性缩放规则**（linear scaling rule）。它有定量依据：收敛率里的邻域项是 $\frac{\eta L\sigma_g^{2}}{2\mu B}$（见[随机梯度的收敛性](sgd-convergence.md)定理 2.1），只依赖比值 $\eta/B$，故 $(\eta,B)\to(k\eta,kB)$ 保持精度不变，而几何衰减因子 $1-\eta\mu$ 变小、迭代更快。再往上就要用 LARS、LAMB 这类逐层自适应步长 $\eta=\gamma\frac{\|\boldsymbol{w}\|}{\|\nabla L(\boldsymbol{w})\|}$。

## 例题

!!! example "例 1.1（单步 SGD 的期望与方差）"
    设 $N=4$，$f_i(x)=\frac{1}{2}(x-a_i)^{2}$，$a=(0,2,4,6)$，取 $x_0=0$、$\alpha=0.5$。求 $x_1$ 的全部可能取值、$\mathbb{E}x_1$ 与 $\operatorname{Var}x_1$，并与一步全梯度下降比较。

??? note "解答"
    这里 $\nabla f(x)=\frac{1}{4}\sum_i(x-a_i)=x-3$，故一步全梯度下降给出 $0-0.5\times(-3)=1.5$。单样本一步为 $x_1=0-0.5(0-a_s)=0.5a_s$，取值 $0,1,2,3$ 各以 $\frac{1}{4}$ 概率出现，于是 $\mathbb{E}x_1=1.5$，与全梯度下降相同——这正是命题 1.1 的结论。

    又 $\mathbb{E}x_1^{2}=\frac{0+1+4+9}{4}=3.5$，故 $\operatorname{Var}x_1=3.5-1.5^{2}=1.25$；而单样本梯度的均方偏差为 $\sigma^{2}=\frac{3^{2}+1^{2}+1^{2}+3^{2}}{4}=5$，且 $\alpha^{2}\sigma^{2}=0.25\times5=1.25$，与命题 3.1 中 $B=1$ 时的 $\sigma^{2}/B$ 一致。

!!! example "例 3.1（无放回的方差折扣）"
    设 $N=1000$、$\sigma^{2}=4$，取 $B=100$。分别求有放回与无放回时小批量平均梯度的均方误差与标准差，并算出方差折扣因子。

??? note "解答"
    有放回时均方误差为 $\frac{\sigma^{2}}{B}=\frac{4}{100}=0.04$，标准差 $\sqrt{0.04}=0.2$。无放回时折扣因子为 $\frac{N-B}{N-1}=\frac{900}{999}\approx0.901$，均方误差 $\approx0.0360$，标准差 $\approx0.19$。

    折扣因子随 $B$ 变大而变小：$B=500$ 时为 $\frac{500}{999}\approx0.50$，$B=N$ 时恰好为 $0$（批就是全体，平均梯度恒等于全梯度）。这也解释了为什么批越大，无放回与有放回的差别越不能被忽略。

## 习题

1. 给定 $N$，求使无放回采样的方差降为有放回一半的批大小 $B$；再说明 $B=N$ 时方差为什么恰好为 $0$。
2. 设 $\sigma^{2}=25$，采样子为有放回，要求小批量平均梯度的标准差不超过 $0.1$，批大小至少取多少？若改用无放回、$N=10^{4}$，所需批量会更大还是更小？
3. 设 $N=4$、$f_i(x)=\frac{1}{2}(x-a_i)^{2}$、$a=(0,2,4,6)$，取 $B=2$ 的无放回批。求该批平均梯度的方差，并与 $\sigma^{2}/B$ 比较。

??? note "习题答案"
    **1.** 令 $\frac{N-B}{N-1}=\frac{1}{2}$，得 $B=\frac{N+1}{2}$。$B=N$ 时批 $I$ 就是全体下标，$\frac{1}{B}\sum_{s\in I}\nabla f_s(\boldsymbol{x})=\nabla f(\boldsymbol{x})$ 恒成立，误差为 $0$，与因子 $\frac{N-N}{N-1}=0$ 一致。

    **2.** 标准差为 $\frac{\sigma}{\sqrt{B}}=\frac{5}{\sqrt{B}}\le0.1$，故 $B\ge2500$。改用无放回时方差还要乘 $\frac{N-B}{N-1}<1$，同样的 $B$ 已经达标，故所需批量可以更小（$N=10^{4}$、$B=2500$ 时因子为 $\frac{7500}{9999}\approx0.75$，标准差约为原来的 $0.87$ 倍）。

    **3.** 由例 1.1，$\sigma^{2}=5$，有放回时为 $\frac{5}{2}=2.5$；无放回时乘因子 $\frac{4-2}{4-1}=\frac{2}{3}$，得 $\frac{5}{3}\approx1.67$，即降为原来的 $\frac{2}{3}$。

## 相关页面

- 后续：[随机梯度的收敛性](sgd-convergence.md)（无偏性与方差如何变成收敛率）
- 后续：[动量与自适应步长](sgd-momentum-adaptive.md)（不动方差，改方向与逐分量步长）
- 后续：[方差缩减与前沿](variance-reduction.md)（把方差项本身消掉）
- 先修：[概率论基础](../math/probability/basics.md)、[鞅过程](../math/probability/martingale.md)
- 同栏目：[随机优化算法](sgd.md)（本主题的概览页）、[最优化](index.md)

