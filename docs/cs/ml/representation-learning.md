# 表示学习

同一批数据换一个坐标系，就可能让原本非线性的问题变成线性的：以二维输入的和与差作为新坐标，常能把原本线性不可分的两类点分开。本页先给出好表示的判据与平滑性界，再讨论分布式表示的容量、逐层预训练、迁移与域适配，最后用深度的区域数与流形假设给出容量和低维结构的定量界。结论落在预训练、微调与逐层评估这些具体动作上。

!!! tip "前置与后续"
    前置：[概率论基础](../../math/probability/foundations.md) 的条件分布与独立性；[奇异值分解与低秩逼近](../../math/numerical-linear-algebra/svd.md) 与[特征值问题的数值方法](../../math/numerical-linear-algebra/eigenvalue.md) 的主方向与局部线性化；本区索引见[机器学习](index.md)。
    后续：[线性网络与多层感知机](d2l-linear-mlp.md) 把表示接到分类器；[深度网络的训练：正则化、优化与归一化](deep-learning-training.md) 给出预训练、初始化与正则化；[生成模型](bishop-generative.md) 把潜在因子写成生成目标。

## 1. 好的表示

判断表示好不好，最终要看它让下游任务变得多容易。表示学习的对象与目标正是围绕这种取舍定义的。

!!! abstract "定义 1.1（表示学习）"
    设 $N$ 个带标签样本 $(\boldsymbol x_i,y_i)$ 独立同分布地取自 $p_{\text{data}}$，输入维数为 $D$、表示维数为 $d$；参数化映射 $f_{\boldsymbol\theta}:\mathbb{R}^D\to\mathbb{R}^d$ 给出表示 $\boldsymbol h=f_{\boldsymbol\theta}(\boldsymbol x)$。**表示学习**（representation learning）学习 $f_{\boldsymbol\theta}$ 本身，使某个后续任务的简单模型在 $\boldsymbol h$ 上表现良好；下游取线性模型 $\boldsymbol w$ 时，目标为

    $$\min_{\boldsymbol\theta,\boldsymbol w}\ \mathbb{E}_{(\boldsymbol x,y)\sim p_{\text{data}}}\big[l\big(y,\ \boldsymbol w^{\top}\boldsymbol h(\boldsymbol x;\boldsymbol\theta)\big)\big],$$

    其中 $l$ 为单样本损失（目标对 $p_{\text{data}}$ 取期望，实践中用 $N$ 个样本的经验平均估计）；$d<D$ 时表示还必须丢弃与任务无关的方向。

这张目标式把表示学习拆成两件事：$f_{\boldsymbol\theta}$ 决定坐标，$\boldsymbol w$ 在该坐标里做简单决策。由此得到三条常用判据：

- **平滑**：$\boldsymbol x$ 的小改动只引起 $\boldsymbol h$ 与预测的小改动。
- **线性**：真正起作用的属性在表示中沿固定方向线性变化，于是可以相加、相减、内插。
- **多解释因子**：$\boldsymbol h$ 的少数坐标对应生成 $\boldsymbol x$ 的潜在因子（latent factor），而不是把若干因子搅在同一坐标里。

三条判据与「保留信息」经常冲突：把 $\boldsymbol h$ 压到零维最平滑、最简洁，却什么也预测不了。表示学习的实质权衡是：在保住判别信息的前提下，让 $\boldsymbol h$ 的分布尽量简单（低维、独立、有结构）。

建模时还可以再加结构假设：因子分层（笔画→字→词）、跨任务共享、相邻时刻或位置变化缓慢、任一时刻只有少数因子变化、因子之间的依赖比各自的边缘更简单。这些不是定理，采用一条就换来一部分样本效率，代价是数据真的违反它时出现系统偏差。

!!! abstract "定理 1.1（平滑性带来的局部标签共享）"
    设下游为线性分类器 $g(\boldsymbol h)=\boldsymbol w^{\top}\boldsymbol h$，编码器 $f_{\boldsymbol\theta}$ 为 $L$-利普希茨（Lipschitz）连续的，即 $\|f_{\boldsymbol\theta}(\boldsymbol x)-f_{\boldsymbol\theta}(\boldsymbol x')\|\le L\|\boldsymbol x-\boldsymbol x'\|$。若 $\boldsymbol x$ 处的判别间隔 $\gamma(\boldsymbol x)=|\boldsymbol w^{\top}f_{\boldsymbol\theta}(\boldsymbol x)|>0$，则所有满足 $\|\boldsymbol x'-\boldsymbol x\|<\gamma(\boldsymbol x)/(L\|\boldsymbol w\|)$ 的 $\boldsymbol x'$ 与 $\boldsymbol x$ 判为同一类。

??? note "证明"
    **要证**：只要 $\|\boldsymbol x'-\boldsymbol x\|<\gamma(\boldsymbol x)/(L\|\boldsymbol w\|)$，就有 $\operatorname{sign}\big(\boldsymbol w^\top f_{\boldsymbol\theta}(\boldsymbol x')\big)=\operatorname{sign}\big(\boldsymbol w^\top f_{\boldsymbol\theta}(\boldsymbol x)\big)$。

    **已知**：$f_{\boldsymbol\theta}$ 为 $L$-Lipschitz；$|\boldsymbol w^\top\boldsymbol h|\le\|\boldsymbol w\|\,\|\boldsymbol h\|$；$\gamma(\boldsymbol x)=|\boldsymbol w^\top f_{\boldsymbol\theta}(\boldsymbol x)|$。

    **第一步（把输入扰动换成表示扰动）**：由 Lipschitz 性得 $\|f_{\boldsymbol\theta}(\boldsymbol x')-f_{\boldsymbol\theta}(\boldsymbol x)\|\le L\|\boldsymbol x'-\boldsymbol x\|$。

    **第二步（把表示扰动换成输出分数扰动）**：由 $|\boldsymbol w^\top\boldsymbol h|\le\|\boldsymbol w\|\,\|\boldsymbol h\|$ 得 $|\boldsymbol w^\top f_{\boldsymbol\theta}(\boldsymbol x')-\boldsymbol w^\top f_{\boldsymbol\theta}(\boldsymbol x)|\le L\|\boldsymbol w\|\,\|\boldsymbol x'-\boldsymbol x\|$。

    **第三步（与间隔比较）**：若 $L\|\boldsymbol w\|\,\|\boldsymbol x'-\boldsymbol x\|<\gamma(\boldsymbol x)$，则输出分数扰动的绝对值小于原输出分数到 $0$ 的距离，符号不能翻转。

    **结论**：满足该半径的邻域与 $\boldsymbol x$ 共享标签；表示越平滑、间隔越大，一个标注能覆盖的区域越大。$\square$

这条界把训练里的约束翻译成可读的量：控制编码器的 Lipschitz 常数或增大判别间隔，都能扩大一个标注的保护半径；代价是过强的平滑会把类间差异也压平。注意它只保证输入邻域内不翻转，训练分布之外的点没有保证。

## 2. 分布式表示与容量

若每个概念都占一个专门单元，模型要为所有属性组合各存一份参数；若多个单元联合编码，参数只随属性数增长。表示学习最常利用的正是这种组合结构。

!!! abstract "定义 2.1（分布式表示与符号表示）"
    设输入由 $a$ 个属性刻画，每个属性有 $v$ 个取值，共 $v^a$ 种组合；本节用 $a,v$ 表示属性数与每属性取值数。**分布式表示**（distributed representation）让若干组单元共同编码，每组负责一个属性；**符号表示**（symbolic representation）为每种组合单设一个坐标（独热编码，one-hot）。

把 $v^a$ 种组合都用一个独立坐标表示要 $v^a$ 个单元；分布式编码让每个属性用 $\lceil\log_2 v\rceil$ 个二值单元，单元数随属性数 $a$ 线性增长。它的力量在组合性：当「性别」「是否戴眼镜」「朝向」各占一个方向时，向量加减可以合成未见组合——「戴眼镜的男人」减去「不戴眼镜的男人」，再加上「不戴眼镜的女人」，近似得到「戴眼镜的女人」。

!!! abstract "定理 2.1（分布式编码的容量）"
    二进制编码下，区分这 $v^a$ 种组合至少需要 $\lceil\log_2(v^a)\rceil$ 个二值单元；逐属性编码给每个属性 $\lceil\log_2 v\rceil$ 个二值单元，共 $a\lceil\log_2 v\rceil$ 个即可做到。若改用逐组合 one-hot 的符号表示，则需要 $v^a$ 个单元；若模型对每种组合独立存参数（查表式），还需 $\Theta(v^a)$ 个参数，并需至少 $v^a$ 个样本才能覆盖所有组合。

??? note "证明"
    **要证**：二进制编码区分 $v^a$ 种组合至少需 $\lceil\log_2(v^a)\rceil$ 个单元，按属性编码可用 $a\lceil\log_2 v\rceil$ 个；逐组合查表需 $\Theta(v^a)$ 个参数与至少 $v^a$ 个样本。

    **已知**：共 $a$ 个属性、每属性 $v$ 个取值，组合数为 $v^a$；$b$ 个二值单元最多给出 $2^b$ 个不同码字；查表式模型为每种组合各存一套参数。

    **第一步（码字下界）**：要区分全部组合，码字数 $2^b$ 至少为 $v^a$，故 $b\ge\lceil\log_2(v^a)\rceil$。

    **第二步（按属性构造）**：给每个属性分配 $\lceil\log_2 v\rceil$ 个二值单元做二进制编码，再拼接；不同属性取值得到不同码字，总单元数 $a\lceil\log_2 v\rceil$，与下界在同一常数倍以内。

    **第三步（查表下界）**：每种组合各存参数时，参数套数随组合数增长，为 $\Theta(v^a)$；若某种组合从未在训练中出现，它对应的参数没有数据可定，因此要让所有组合都被覆盖，样本数至少为 $v^a$。

    **结论**：分布式编码把单元数从 $v^a$ 降到 $O(a\log v)$，在组合数上是指数级节省；逐组合查表的两条下界只对查表式模型成立，参数共享模型可以利用因子结构外推。$\square$

训练上，这条计数要求参数按因子共享而不是按组合分配：同一组单元可以复用着表示多个属性取值，所以组合数随 $a$ 指数增长时，参数量仍可按 $a$ 增长，并能在未见组合上外推。查表式模型则只能在见过的组合上作答；把「已见组合」当能力边界，是判断一个表示是否真在利用结构的最直接读数。

## 3. 贪心逐层无监督预训练

深层网络的早期难以联合训练：目标非凸、梯度在深处衰减、标注又少。绕过办法是逐层来——先只用输入训练一个单层无监督模块，把它的输出当作下一层的输入，重复若干次，最后再做有监督微调（fine-tuning）。

!!! abstract "定义 3.1（贪心逐层无监督预训练）"
    设 $X$ 为无标签样本、$Y$ 为标签，共 $m$ 层。给定单层无监督特征学习算法 $\mathcal A$（输入样本，返回一个编码器）与可选的微调算法 $T$（输入复合编码器、$X$、$Y$，返回调整后的编码器），**贪心逐层无监督预训练**（greedy layerwise unsupervised pretraining）的过程为：
    1. $f\gets\mathrm{Id}$（恒等映射），$\tilde X\gets X$；
    2. 对 $k=1,\dots,m$：$g_k\gets\mathcal A(\tilde X)$，$f\gets g_k\circ f$，$\tilde X\gets g_k(\tilde X)$；
    3. 若有微调，令 $f\gets T(f,X,Y)$。

    输出 $f$ 是前 $m$ 层编码的复合。第 $k$ 层只看上一层给出的 $\tilde X$，故称**贪心**（greedy）；它并不优化 $m$ 层的联合目标。

预训练有用有两层原因。**优化上**，它把参数放进一个已理解数据形状的区域，微调不必从随机初值穿越高损失区；**统计上**，它给参数一个先于任务数据的先验（prior）约束，标注越少，这个约束越重要。两种用法要分清：只把预训练当初始化并自由微调，表示会继续漂移；冻结底层只训练顶层，则保住无监督学到的结构。

当网络结构本身已提供好的归纳偏置（inductive bias）或标注足够多时，逐层预训练的额外收益变小；但它代表的思路——先学可复用表示，再接到新任务——以大规模自监督（self-supervised）预训练加少量适配的形式延续下来。

!!! abstract "定理 3.1（预训练参数作为先验）"
    设预训练给出参数 $\boldsymbol\theta_0$，目标域有 $N$ 个标注样本 $(\boldsymbol x_i,y_i)$，微调目标为

    $$J(\boldsymbol\theta)=-\sum_{i=1}^{N}\ln p(y_i\mid\boldsymbol x_i,\boldsymbol\theta)+\frac{\lambda}{2}\|\boldsymbol\theta-\boldsymbol\theta_0\|^2,\qquad\lambda>0.$$

    若负对数似然在 $\boldsymbol\theta_0$ 处的二次近似为（略去常数）$\boldsymbol g^\top(\boldsymbol\theta-\boldsymbol\theta_0)+\frac{N}{2}(\boldsymbol\theta-\boldsymbol\theta_0)^\top H(\boldsymbol\theta-\boldsymbol\theta_0)$，其中 $\boldsymbol g$ 为负对数似然在 $\boldsymbol\theta_0$ 处的梯度、$H$ 为负对数似然的平均二阶导数矩阵（Hessian）且对称正定、特征值为 $\mu_j$，而 $\hat{\boldsymbol\theta}$ 是去掉正则项后该二次近似的极小点；记 $J$ 的极小点为 $\boldsymbol\theta^*$，则沿 $H$ 的第 $j$ 个特征方向，

    $$(\boldsymbol\theta^*-\boldsymbol\theta_0)_j=\frac{N\mu_j}{N\mu_j+\lambda}(\hat{\boldsymbol\theta}-\boldsymbol\theta_0)_j,$$

    即沿每个特征方向，$\boldsymbol\theta^*$ 是 $\boldsymbol\theta_0$ 与 $\hat{\boldsymbol\theta}$ 的加权平均，$\boldsymbol\theta_0$ 的权重为 $\lambda/(\lambda+N\mu_j)$。

??? note "推导"
    **目标**：在二次近似下比较带与不带先验项的两个极小点，读出沿每个特征方向的收缩比例。

    **已知**：记 $\boldsymbol d=\boldsymbol\theta-\boldsymbol\theta_0$，$\boldsymbol d^{\text{data}}=\hat{\boldsymbol\theta}-\boldsymbol\theta_0$；负对数似然的二次近似为 $\boldsymbol g^\top\boldsymbol d+\frac{N}{2}\boldsymbol d^\top H\boldsymbol d$，$H$ 对称正定、特征值 $\mu_j$；去掉正则项时驻点满足 $NH\boldsymbol d^{\text{data}}=-\boldsymbol g$。

    **第一步（写出带先验的驻点方程）**：$J$ 对 $\boldsymbol d$ 求梯度，得 $\boldsymbol g+NH\boldsymbol d+\lambda\boldsymbol d$；令其为零，即 $(NH+\lambda I)\boldsymbol d^*=-\boldsymbol g$。

    **第二步（投影到特征方向）**：在 $H$ 的第 $j$ 个特征向量上，两式分别给出 $(N\mu_j+\lambda)d^*_j=-g_j$ 与 $N\mu_jd^{\text{data}}_j=-g_j$；相除得 $d^*_j=\frac{N\mu_j}{N\mu_j+\lambda}d^{\text{data}}_j$。

    **第三步（换回参数并写成加权平均）**：由 $\boldsymbol d^*=\boldsymbol\theta^*-\boldsymbol\theta_0$ 与 $\boldsymbol d^{\text{data}}=\hat{\boldsymbol\theta}-\boldsymbol\theta_0$ 得位移关系；改写成沿该方向 $\boldsymbol\theta^*=\frac{\lambda}{N\mu_j+\lambda}\boldsymbol\theta_0+\frac{N\mu_j}{N\mu_j+\lambda}\hat{\boldsymbol\theta}$。

    **结论**：$N$ 小或 $\mu_j$ 小时解被拉回 $\boldsymbol\theta_0$，预训练起先验（正则化）作用；$N$ 大时数据项淹没 $\lambda$，它主要剩初始化作用。这与「小样本目标任务受益最大」的经验一致。$\square$

训练上，$N$ 小或某个方向 $\mu_j$ 小时，改动的自由度应留给顶层、底层保持预训练值；$N$ 大且 $N\mu_j\gg\lambda$ 时再放开整网微调。这只是局部二次近似的结论，但给出了「冻结多少层」的可算依据。

## 4. 迁移学习与域适配

标注昂贵，域还会漂移（光照、传感器、口径、语言）。若源域与目标域的输入由同一批潜在因子生成，为源域学到的表示对目标域多半也有用；共享底层、各自保留任务顶层，是迁移的常见做法。

!!! abstract "定义 4.1（迁移学习、域适配与多任务学习）"
    设源域分布为 $P_1$、目标域分布为 $P_2$。**迁移学习**（transfer learning）利用在 $P_1$ 上学到的表示或参数改善 $P_2$ 上的泛化；**域适配**（domain adaptation）是其特例，输入分布改变而条件分布 $p(y\mid\boldsymbol x)$ 基本不变；**多任务学习**（multi-task learning）让若干任务共享同一中间表示 $p(\boldsymbol h\mid\boldsymbol x)$、各自保留任务层。$P_2$ 无标注时称零样本迁移（zero-shot transfer）。

共享也可能有害：若两域的因子集合重叠很少，强行共享就把源域的特有结构当先验，出现负迁移（negative transfer）。稳妥的诊断是逐层看可迁移性：底层通常更通用，越往顶层越专用；固定某一层的表示、只在目标域训练一个线性分类器（线性探针，linear probe），其精度就是该层可迁移性的读数。逐层扫一遍，才知道该迁移到哪里为止。

!!! abstract "命题 4.1（共享因子的样本效率）"
    设两个任务共享 $r$ 个潜在因子，其余因子各自独立；用 $N$ 个样本估计单个共享因子方向的均方误差上界为 $C/N$（$C>0$）。若两域中该因子的参数相同，则把两域样本合并估计后，目标域的误差上界为 $C/(N_1+N_2)$；与只用目标域的 $C/N_2$ 相比，上界之比为 $N_2/(N_1+N_2)$，其中 $N_1,N_2$ 是源域与目标域的样本数。

??? note "证明"
    **要证**：在共享因子的假设下，用两域合并样本估计的目标域误差上界是只用目标域时的 $N_2/(N_1+N_2)$ 倍。

    **已知**：单个因子方向用 $N$ 个独立样本估计的误差上界为 $C/N$；源域、目标域各有 $N_1,N_2$ 个样本；共享因子在两域中参数相同。

    **第一步（不共享）**：只用目标域样本估计，误差上界为 $C/N_2$。

    **第二步（共享）**：同一方向的参数相同，合并样本不引入系统偏差，有效样本数为 $N_1+N_2$，误差上界为 $C/(N_1+N_2)$。

    **第三步（作比）**：$\frac{C/(N_1+N_2)}{C/N_2}=\frac{N_2}{N_1+N_2}<1$。

    **结论**：$N_1\gg N_2$ 时误差上界降到 $N_2/N_1$ 量级，说明共享因子把源域的数据用于目标域；若两域因子不共享，合并反而引入偏差，这个上界不成立。$\square$

这解释了无标签数据与预训练为何有用：共享因子相当于把源域样本并入目标域的估计；但前提是因子真相同，否则越共享越糟。诊断靠逐层线性探针：探针精度在哪层开始下降，就冻结到那层。

## 5. 深度的优势

深度带来两件事：表示复用与层级组合。若每层把输入空间切成若干线性块，则多层复合能产生指数多的块；而在参数上，每层只需描述少量线段。

!!! abstract "定理 5.1（逐段线性复合的区域数）"
    设一维分段线性（piecewise linear）函数 $f_1,\dots,f_m$ 分别有 $s_1,\dots,s_m$ 个线性段，复合 $F=f_m\circ\cdots\circ f_1$ 的段数不超过 $\prod_{k=1}^{m}s_k$；存在每层各 $s$ 段的三角波（triangular wave）使段数恰为 $s^m$。不含非线性层的线性模型在整个区间上只有 $1$ 段。

??? note "证明"
    **要证**：复合后的段数不超过各层段数之积，且 $s^m$ 可达到。

    **已知**：$f$ 有 $p$ 段、$u$ 有 $q$ 段且均分段线性；$u\circ f$ 的折点只能是 $f$ 的折点，或 $f(x)$ 取到 $u$ 的折点值；有界区间上连续分段线性函数的段数等于折点数加一。

    **第一步（一次复合）**：$f$ 的 $p-1$ 个折点至多贡献 $p-1$ 个新折点；在 $f$ 的每个线性段上，方程 $f(x)=c_j$（$c_j$ 为 $u$ 的 $q-1$ 个折点值）至多有一个解，故至多再贡献 $(q-1)p$ 个。总折点数不超过 $(p-1)+(q-1)p=pq-1$，即段数不超过 $pq$。

    **第二步（归纳到 $m$ 层）**：设 $F_{k-1}$ 至多 $\prod_{j<k}s_j$ 段，把它与 $f_k$ 视为一次复合，由第一步段数至多再乘 $s_k$，归纳得 $\prod_{k}s_k$ 上界。

    **第三步（可达性）**：取把 $[0,1]$ 映满 $[0,1]$、有 $s$ 段的三角波；它的每个线性段都取遍 $[0,1]$，故每复合一次精确乘 $s$，$m$ 次复合得 $s^m$ 段。

    **结论**：$m$ 层、每层 $s$ 段的网络可表达 $s^m$ 个线性区域，参数只按 $O(ms)$ 增长；单层要 $s^m$ 段则需 $O(s^m)$ 个参数。深度以线性参数换指数表达力。$\square$

这条界是「浅层也能表示，但需要多得多参数」的定量版本：单层要 $s^m$ 段需 $O(s^m)$ 个参数，$m$ 层只需 $O(ms)$。在神经网络（neural network）里，只有非线性层切分输入空间；插入纯线性层不增加折点，只做仿射重标度。代价是优化更难：深层的梯度可能衰减或爆炸，需要配合合适的初始化与训练技巧，这些属于训练方法而非表达能力问题。

## 6. 流形假设与解耦

真实数据几乎不填满 $\mathbb{R}^D$：图像、语音、文本的概率质量聚集在远低维的集合附近，离它稍远密度近乎为零。这既说明小的表示为何够用，也说明「沿数据分布的局部近似线性」为何有意义。

!!! abstract "定义 6.1（流形假设与解耦表示）"
    **流形假设**（manifold hypothesis）：观测 $\boldsymbol x\in\mathbb{R}^D$ 落在或紧邻一个紧的 $d$ 维光滑流形 $\mathcal M\subset\mathbb{R}^D$ 上，$d\ll D$；进一步设存在少数潜在因子 $\boldsymbol z\in\mathbb{R}^d$ 与光滑映射 $\boldsymbol\psi$，使 $\boldsymbol x=\boldsymbol\psi(\boldsymbol z)+\boldsymbol\varepsilon$，其中 $\boldsymbol\varepsilon$ 为噪声。若 $\boldsymbol z$ 的每个坐标只控制 $\boldsymbol x$ 的一个可独立变化的属性，则称该表示为**解耦**（disentangled）。

流形假设把「表示可以很小」变成几何事实：样本只需在 $d$ 维集合上被覆盖，而不必覆盖整个 $D$ 维空间；解耦则进一步要求坐标有语义，二者都能用局部性质检验。

!!! abstract "定理 6.1（流形上的覆盖数）"
    设 $\mathcal M$ 是直径 $R$、$d$ 维体积为 $\Theta(R^d)$ 的紧 $d$ 维光滑流形，且 $\varepsilon$ 不超过局部平坦尺度（半径 $\varepsilon$ 的球只截住它的一片 $d$ 维球冠）；用半径 $\varepsilon$ 的欧氏球覆盖它需 $\Theta\big((R/\varepsilon)^d\big)$ 个球；覆盖 $\mathbb{R}^D$ 中直径 $R$、$D$ 维体积为 $\Theta(R^D)$ 的区域需 $\Theta\big((R/\varepsilon)^D\big)$ 个。若每个局部区域都要放一个样本来读出标签，流形假设把样本需求从 $D$ 次幂降到 $d$ 次幂，两者覆盖数之比为 $(\varepsilon/R)^{D-d}$。

??? note "证明"
    **要证**：$d$ 维流形与 $D$ 维区域的覆盖数分别为 $\Theta\big((R/\varepsilon)^d\big)$ 与 $\Theta\big((R/\varepsilon)^D\big)$。

    **已知**：紧 $d$ 维流形 $\mathcal M$ 的 $d$ 维体积为 $\Theta(R^d)$；半径 $\varepsilon$ 的 $d$ 维球体积为 $c\varepsilon^d$；覆盖数是能把 $\mathcal M$ 中每点盖住（到某点的距离不超过 $\varepsilon$）的最小点数；$\varepsilon$ 不超过局部平坦尺度，每个半径 $\varepsilon$ 的球至多截住一片球冠。

    **第一步（下界）**：每个半径 $\varepsilon$ 的覆盖球与 $\mathcal M$ 相交的部分至多有 $c\varepsilon^d$ 的 $d$ 维体积，而 $\mathcal M$ 的体积为 $\Theta(R^d)$，故至少需要 $\Omega\big((R/\varepsilon)^d\big)$ 个球。

    **第二步（上界）**：在 $\mathcal M$ 上取两两距离至少 $\varepsilon/2$ 的极大点集，它同时是 $\varepsilon$ 网；以这些点为心、半径 $\varepsilon/4$ 的球两两不交，每个含体积 $c'(\varepsilon/4)^d$，故点数不超过 $O\big((R/\varepsilon)^d\big)$，覆盖数也不超过这个量级。

    **第三步（换维数）**：把 $d$ 换成 $D$、流形换成 $\mathbb{R}^D$ 中直径 $R$、$D$ 维体积为 $\Theta(R^D)$ 的区域，同一论证给出 $\Theta\big((R/\varepsilon)^D\big)$。

    **结论**：两种覆盖数之比为 $((R/\varepsilon)^d)/((R/\varepsilon)^D)=(\varepsilon/R)^{D-d}$，随维数差指数变小；数据若集中于 $d$ 维流形，覆盖所需样本就按 $d$ 次幂增长而不是 $D$ 次幂。$\square$

流形假设的用处很具体：对局部邻域做主成分分析（principal component analysis，PCA），主方向数给出切空间维数，从而估计数据的本征维数（intrinsic dimensionality）；若 $\boldsymbol x=\boldsymbol\psi(\boldsymbol z)$ 且 $\boldsymbol\psi$ 光滑，潜在空间里的直线映到数据空间是一条弯曲的低维路径，采样要沿这条路径走才落在高密度区。

解耦的代价在可验证性：真正的潜在因子往往不可观测，能检验的只是「改变一个坐标是否只改变一个属性」这类局部性质，因此解耦更像追求的方向，而不是能从数据直接读出的结论。半监督学习（semi-supervised learning）的一个依据也来自这里：若 $y$ 本身就是 $\boldsymbol x$ 的显著潜在因子，那么为 $p(\boldsymbol x)$ 学到的好表示同时也应有利于算 $p(y\mid\boldsymbol x)$。

流形假设还给第 5 节的逐段线性图景一个理由：光滑流形的小邻域近似平坦，切空间是局部线性坐标系。

## 例题

!!! example "例 2.1（数值）"
    设 $a=6$ 个属性、每个属性有 $v=10$ 个取值。组合总数是多少？用二进制分布式编码至少需要多少二值单元，用逐组合的符号表示又要多少？

??? note "解答"
    **求解**：组合总数、二进制分布式编码的单元数与逐组合符号表示的单元数。

    组合总数 $v^a=10^6$。由定理 2.1，二进制编码的下界为 $\lceil\log_2 10^6\rceil=20$ 个单元；按属性分别编码需 $6\lceil\log_2 10\rceil=6\times4=24$ 个单元，与下界只差 $4$ 个。逐组合 one-hot 表示要 $10^6$ 个坐标；若采用查表式模型，还需 $10^6$ 套参数，并且要让每种组合都被覆盖，需至少 $10^6$ 个样本。

    自检：$a=1$ 时按属性编码与下界都化为 $\lceil\log_2 v\rceil$，与公式一致。

!!! example "例 3.1（算法轨迹）"
    取 $m=2$，两层预训练都成功，且不做微调。按定义 3.1 写出最终的 $f$，并说明第二层是在什么数据上训练的。

??? note "解答"
    **求解**：最终编码器与第二层的训练数据。

    第一步：置 $f\gets\mathrm{Id}$、$\tilde X\gets X$；第一次预训练得到 $g_1=\mathcal A(X)$，于是 $f=g_1$、$\tilde X=g_1(X)$。

    第二步：第二次预训练在 $\tilde X=g_1(X)$ 上进行，得到 $g_2=\mathcal A(g_1(X))$；再令 $f=g_2\circ g_1$，即 $f(\boldsymbol x)=g_2(g_1(\boldsymbol x))$。第二层看到的是第一层的输出，而非原始输入。

    若接着微调，$T$ 以这个复合编码器为初值，在原始 $X$ 与 $Y$ 上整体更新；反向传播（backpropagation）要穿过两层。

## 习题

1. 设 $a=5$、每属性 $v=8$ 个取值。求组合总数、按属性二进制编码的单元数、逐组合符号表示的单元数，并说明「至少 $v^a$ 个样本」为什么只是查表式模型的下界。
2. 取 $L=2$、$\|\boldsymbol w\|=3$、某点的判别间隔 $\gamma=1.2$。用定理 1.1 求保证标签不翻转的扰动半径；若间隔翻倍到 $2.4$，半径变成多少，说明它与表示平滑性的关系。

??? note "习题答案"
    **1.** 组合数 $v^a=8^5=32768$ 种；每属性需 $\lceil\log_2 8\rceil=3$ 个二值单元，共 $5\times3=15$ 个；逐组合符号表示要 $32768$ 个单元。这个下界来自「每种组合一套参数、没见过的组合没有参数可用」，所以只约束查表式模型；参数共享的模型按因子外推，不需要遍历所有组合。

    **2.** 由定理 1.1，半径 $\gamma/(L\|\boldsymbol w\|)=1.2/(2\times3)=0.2$；间隔翻倍后半径为 $0.4$。$L$ 不变时间隔越大，同一表示能把越多邻域归到同一类；反过来，若把 $L$ 减半，半径也会翻倍，说明平滑性与间隔共同决定一个标注的保护范围。

## 相关页面

- 本区：[结构化概率模型](graphical-models.md)：用条件独立与图结构刻画第 1、4 节的因子结构。
- 先修：[潜变量与线性因子模型](latent-variable-models.md)：把「少数潜在因子」具体成线性因子模型，接住第 2、4 节的因子假设。
- 后续：[自编码器](autoencoders.md)：用重构目标把第 2 节的编码约束与第 6 节的潜变量（latent variable）接口落成网络。