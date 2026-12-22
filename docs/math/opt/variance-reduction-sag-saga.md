# 方差缩减：控制变量与 SAG/SAGA

随机梯度法每步只用一个样本估计梯度，估计里带的方差使步长不能放大，收敛最后停在 $O(1/k)$。本页先把方差项从一步递推里拆出来，再引入控制变量的语言，把 SAG 与 SAGA 解释成两种选参照量 $Y$ 的降方差办法，并给出它们的偏差结构与线性收敛率。

!!! tip "前置与后续"
    前置：SGD 的迭代格式、$L$-光滑与 $\mu$-强凸假设见[随机优化算法](sgd.md)，误差递推与不消失的邻域项见[随机梯度的收敛性](sgd-convergence.md)；期望、方差与条件期望见[概率论基础](../probability/foundations.md)，范数与利普希茨条件的记号见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。后续：本页的方差项正是[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)要消掉的对象，那一页不再存梯度表；非凸情形与自适应方向上的后续工作见[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)。

## 1. 方差从哪里来

设 $f(x)=\frac1N\sum_{i=1}^{N}f_i(x)$ 是有限和问题，$x^*$ 是最小值点，$\Delta_k=\|x_k-x^*\|$。梯度下降每步用全梯度 $\nabla f(x_k)$，随机梯度法用 $\nabla f_{s_k}(x_k)$，$s_k$ 在 $\{1,\dots,N\}$ 上均匀抽取。两者的差别只落在一项上。

!!! abstract "命题 1.1（随机梯度法的一步方差分解）"
    设每个 $f_i$ 是 $L$-光滑的，$f$ 是 $\mu$-强凸的，$x_{k+1}=x_k-\alpha\nabla f_{s_k}(x_k)$，且 $s_k$ 与历史独立。则
    
    $$\mathbb{E}[\Delta_{k+1}^{2}]\le(1-2\alpha\mu+\alpha^{2}L^{2})\,\mathbb{E}[\Delta_k^{2}]+\alpha^{2}\,\mathbb{E}\big\|\nabla f_{s_k}(x_k)-\nabla f(x_k)\big\|^{2}.$$
    
    右端第一项称为**收缩项** $A$，第二项称为**方差项** $B$；梯度下降没有 $B$ 项，这是两种算法唯一的本质差别。

??? note "推导"
    **目标**：把 $\mathbb{E}[\Delta_{k+1}^2]$ 化成收缩项 $A$ 与方差项 $B$ 之和，并定出方差项前的系数。
    
    **已知**：$f$ 是 $\mu$-强凸的，故 $\langle\nabla f(x),x-x^*\rangle\ge\mu\|x-x^*\|^2$（取 $y=x^*$ 并用 $\nabla f(x^*)=\mathbf{0}$）；$f$ 是 $L$-光滑的，故 $\|\nabla f(x)\|\le L\|x-x^*\|$；$s_k$ 均匀抽取且与历史独立，故 $\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$（sgd-sampling.md 命题 1.1）；记 $A=(1-2\alpha\mu+\alpha^2L^2)\,\mathbb{E}[\Delta_k^2]$、$B=\mathbb{E}\|\nabla f_{s_k}(x_k)-\nabla f(x_k)\|^2$。
    
    **第一步：展开平方，把随机性集中到两处。** 由 $x_{k+1}-x^*=(x_k-x^*)-\alpha\nabla f_{s_k}(x_k)$ 展开；这一步之后只剩一个交叉项与一个梯度平方项需要处理：
    
    $$\Delta_{k+1}^{2}=\Delta_k^{2}-2\alpha\langle\nabla f_{s_k}(x_k),x_k-x^*\rangle+\alpha^{2}\|\nabla f_{s_k}(x_k)\|^{2}.$$
    
    **第二步：取条件期望，用无偏性把随机梯度换成全梯度。** 给定 $x_k$ 时只有 $\nabla f_{s_k}(x_k)$ 是随机的，故交叉项的条件期望是 $-2\alpha\langle\nabla f(x_k),x_k-x^*\rangle$；再用强凸性把这个内积以 $\mu\Delta_k^{2}$ 为下界，得到
    
    $$\mathbb{E}[\Delta_{k+1}^2]\le(1-2\alpha\mu)\,\mathbb{E}[\Delta_k^2]+\alpha^2\,\mathbb{E}\|\nabla f_{s_k}(x_k)\|^2.$$
    
    **第三步：把梯度平方拆成「方差 + 全梯度平方」。** 记 $Z=\nabla f_{s_k}(x_k)$、$\xi=Z-\mathbb{E}Z=\nabla f_{s_k}(x_k)-\nabla f(x_k)$，则 $\xi$ 零均值，由方差分解 $\mathbb{E}\|Z\|^{2}=\mathbb{E}\|Z-\mathbb{E}Z\|^{2}+\mathbb{E}\|\mathbb{E}Z\|^{2}$ 得 $\mathbb{E}\|\nabla f_{s_k}(x_k)\|^{2}=B+\mathbb{E}\|\nabla f(x_k)\|^{2}$；又 $L$-光滑给出 $\|\nabla f(x_k)\|=\|\nabla f(x_k)-\nabla f(x^*)\|\le L\|x_k-x^*\|$，故
    
    $$\mathbb{E}\|\nabla f_{s_k}(x_k)\|^{2}\le B+L^{2}\,\mathbb{E}[\Delta_k^{2}].$$
    
    **第四步：合并成一个递推。** 把第三步的界代回第二步，方差项 $\alpha^{2}B$ 与收缩项 $(1-2\alpha\mu+\alpha^{2}L^{2})\mathbb{E}[\Delta_k^{2}]$ 就分开了：
    
    $$\mathbb{E}[\Delta_{k+1}^{2}]\le(1-2\alpha\mu+\alpha^{2}L^{2})\,\mathbb{E}[\Delta_k^{2}]+\alpha^{2}B.$$
    
    **结论**：$\mathbb{E}[\Delta_{k+1}^{2}]\le(1-2\alpha\mu+\alpha^{2}L^{2})\mathbb{E}[\Delta_k^{2}]+\alpha^{2}B$，方差项 $B$ 前的系数是 $\alpha^{2}$ 且不随迭代衰减；它正是两种算法唯一的本质差别。$\square$

取 $\alpha=\mu/L^2$ 时收缩因子为 $1-\mu^2/L^2<1$，梯度下降有线性收敛；而 $B$ 只与当前点有关，不随 $\Delta_k$ 变小，于是步长必须按 $\alpha_k\sim1/k$ 收缩，这正是随机梯度法只能到 $O(1/k)$ 的原因。许多机器学习任务前期 $B\ll A$，看上去像 Q-线性收敛，迭代久了方差占优便退回 $O(1/k)$。提高渐进速度的唯一出路是**减小方差项** $B$。

## 2. 控制变量

方差项 $B$ 度量的是「随机梯度与全梯度之差」的平方，减小它的系统做法叫控制变量（control variate）：取一个与 $X$ 高度相关、均值可以精确计算的 $Y$，把差分 $X-Y$ 留作主体，再用系数 $\gamma$ 在偏差与方差之间调位置。

!!! abstract "定义 2.1（控制变量估计器）"
    设 $X$ 是待估均值 $\mathbb{E}X$ 的样本，$Y$ 与 $X$ 相关且 $\mathbb{E}Y$ 可以精确计算。对 $\gamma\in[0,1]$，称
    
    $$\theta_\gamma=\gamma(X-Y)+\mathbb{E}Y$$
    
    为 $X$ 的**控制变量**（control variate）估计器。

!!! abstract "命题 2.2（控制变量的偏差与方差）"
    $\mathbb{E}\theta_\gamma=\gamma\mathbb{E}X+(1-\gamma)\mathbb{E}Y$，而
    
    $$\operatorname{Var}\theta_\gamma=\gamma^{2}\left[\operatorname{Var}X+\operatorname{Var}Y-2\operatorname{Cov}(X,Y)\right]=\gamma^{2}\operatorname{Var}(X-Y).$$
    
    故 $\gamma$ 从 $0$ 增到 $1$ 时方差按 $\gamma^2$ 变大，而与「以 $X$ 为基准」的偏差 $\mathbb{E}\theta_\gamma-\mathbb{E}X=(1-\gamma)(\mathbb{E}Y-\mathbb{E}X)$ 按 $(1-\gamma)$ 线性缩小（符号取决于 $\mathbb{E}Y-\mathbb{E}X$，看绝对值）。

??? note "推导"
    **目标**：写出 $\mathbb{E}\theta_\gamma$ 与 $\operatorname{Var}\theta_\gamma$，并指出偏差项 $(1-\gamma)(\mathbb{E}X-\mathbb{E}Y)$ 的来历。
    
    **已知**：定义 2.1 中 $\theta_\gamma=\gamma(X-Y)+\mathbb{E}Y$；期望的线性性；$\operatorname{Var}(aX+bY)=a^{2}\operatorname{Var}X+b^{2}\operatorname{Var}Y+2ab\operatorname{Cov}(X,Y)$，取 $a=1$、$b=-1$ 得 $\operatorname{Var}(X-Y)=\operatorname{Var}X+\operatorname{Var}Y-2\operatorname{Cov}(X,Y)$。
    
    **第一步：用线性性算期望。** 这是三项相加的直接代入：$\mathbb{E}Y$ 是常数，不被 $\gamma$ 缩放，故
    
    $$\mathbb{E}\theta_\gamma=\gamma(\mathbb{E}X-\mathbb{E}Y)+\mathbb{E}Y=\gamma\mathbb{E}X+(1-\gamma)\mathbb{E}Y.$$
    
    **第二步：算方差，常数列不贡献。** 加常数不改变方差，故只需算 $\gamma(X-Y)$ 的方差；再由 $\operatorname{Var}(cZ)=c^{2}\operatorname{Var}Z$ 与上面的展开式：
    
    $$\operatorname{Var}\theta_\gamma=\gamma^{2}\operatorname{Var}(X-Y)=\gamma^{2}\big[\operatorname{Var}X+\operatorname{Var}Y-2\operatorname{Cov}(X,Y)\big].$$
    
    这正是命题中两个方差表达式相等的原因：方括号里就是 $\operatorname{Var}(X-Y)$ 的展开。
    
    **第三步：与 $\mathbb{E}X$ 相减，读出偏差。** 偏差既取决于 $\gamma$，也取决于 $X$ 与 $Y$ 的均值之差；命题按绝对值叙述，故与下式的符号相反：
    
    $$\mathbb{E}\theta_\gamma-\mathbb{E}X=(1-\gamma)(\mathbb{E}Y-\mathbb{E}X).$$
    
    **结论**：$\mathbb{E}\theta_\gamma-\mathbb{E}X=(1-\gamma)(\mathbb{E}Y-\mathbb{E}X)$，$\operatorname{Var}\theta_\gamma=\gamma^2\operatorname{Var}(X-Y)$；即 $\gamma$ 从 $0$ 增到 $1$ 时方差按 $\gamma^{2}$ 变大、偏差按 $(1-\gamma)|\mathbb{E}X-\mathbb{E}Y|$ 变小。$\square$

随机梯度法相当于取 $\gamma=1$：$X=\nabla f_{s_k}(x_k)$ 是 $\nabla f(x_k)$ 的无偏估计，方差大。若把 $X$ 与一个高度相关、均值已知的 $Y$ 相减再乘一个小 $\gamma$，方差按 $\gamma^2$ 缩，代价是留下 $1-\gamma$ 倍的偏差。下面两节的 SAG 与 SAGA 就是在选不同的 $Y$ 与 $\gamma$，其中 $\gamma$ 被取成 $\frac1N$ 或 $1$；[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 则把 $Y$ 换成检查点处的全梯度。

## 3. SAG：梯度表

当迭代接近收敛时，**上一步的随机梯度**本身就是当前梯度的一个好估计，可以直接当控制变量里的 $Y$。SAG 与 SAGA 都按这个想法在内存里开一张梯度表。

!!! abstract "定义 3.1（SAG 的梯度表与迭代）"
    在内存中存放 $N$ 个梯度向量 $g_1^k,\dots,g_N^k$（标量问题里是 $N$ 个数），$g_i^k$ 记录与第 $i$ 个样本相关的最新随机梯度，初值可取 $\mathbf{0}$。第 $k$ 步抽取 $s_k$ 后按
    
    $$g_i^k=\begin{cases}\nabla f_{s_k}(x_k),&i=s_k,\\ g_i^{k-1},&i\ne s_k,\end{cases}\qquad x_{k+1}=x_k-\frac{\alpha_k}{N}\sum_{i=1}^{N}g_i^k$$
    
    更新，即用整张表的平均值作方向。这样的方法称为**随机平均梯度法**（stochastic average gradient，SAG）。

!!! abstract "命题 3.2（SAG 方向的偏差）"
    给定 $x_k$ 及之前的全部信息，$\mathbb{E}\big[\frac1N\sum_{i=1}^{N}g_i^k\big]=\frac1N\nabla f(x_k)+\left(1-\frac1N\right)\frac1N\sum_{i=1}^{N}g_i^{k-1}$。故 SAG 的方向一般**有偏**，偏差为 $-\left(1-\frac1N\right)\left[\nabla f(x_k)-\frac1N\sum_i g_i^{k-1}\right]$，只有整张表都等于当前梯度时才无偏。

??? note "推导"
    **目标**：求 $\frac1N\sum_{i=1}^{N}g_i^k$ 对 $s_k$ 的条件期望，把它与当前梯度 $\nabla f(x_k)$ 和历史均值 $\frac1N\sum_i g_i^{k-1}$ 对上，并读出偏差。
    
    **已知**：定义 3.1 的更新规则 $g_{s_k}^k=\nabla f_{s_k}(x_k)$、$g_i^k=g_i^{k-1}$（$i\ne s_k$）；$s_k$ 在 $\{1,\dots,N\}$ 上均匀抽取且与 $x_k$、整张表独立；$\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$（sgd-sampling.md 命题 1.1）。
    
    **第一步：按 $i=s_k$ 与 $i\ne s_k$ 拆开求和。** 这一步把「本轮的新信息」与「上一轮的旧表」分开：只有第 $s_k$ 行被改写，其余 $N-1$ 行原封不动，故
    
    $$\frac1N\sum_{i=1}^{N}g_i^k=\frac1N\Big(\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}\Big)+\frac1N\sum_{i=1}^{N}g_i^{k-1},$$
    
    即整张表的新均值等于旧均值加上一个差分项。
    
    **第二步：对 $s_k$ 取条件期望。** 给定 $x_k$ 与旧表时只有 $s_k$ 随机：新梯度一项由无偏性得 $\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$；旧的 $g_{s_k}^{k-1}$ 一项因旧表与 $s_k$ 独立、$s_k$ 均匀，得 $\mathbb{E}[g_{s_k}^{k-1}\mid x_k]=\frac1N\sum_{i=1}^{N}g_i^{k-1}$。
    
    **第三步：整理成「当前梯度 + 旧均值」并相减读出偏差。** 把第二步的两个期望代回第一步：
    
    $$\mathbb{E}\Big[\frac1N\sum_{i=1}^{N}g_i^k\Big]=\frac1N\nabla f(x_k)+\Big(1-\frac1N\Big)\frac1N\sum_{i=1}^{N}g_i^{k-1},$$
    
    再减去 $\nabla f(x_k)$ 得偏差 $-\big(1-\frac1N\big)\big[\nabla f(x_k)-\frac1N\sum_i g_i^{k-1}\big]$：它与「当前梯度与旧表均值之差」成正比，表越旧偏差越大。
    
    **结论**：$\mathbb{E}\big[\frac1N\sum_i g_i^k\big]=\frac1N\nabla f(x_k)+\big(1-\frac1N\big)\frac1N\sum_i g_i^{k-1}$，故 SAG 的方向一般**有偏**，只有整张表都等于当前梯度时才无偏。$\square$

!!! abstract "定理 3.3（SAG 的收敛性）"
    在强凸且 $L$-光滑的假设下，取固定步长 $\alpha_k=\frac{1}{16L}$、$g_i^0=\mathbf{0}$，则对任意 $k$ 有
    
    $$\mathbb{E}[f(x_k)]-f(x^*)\le\left[1-\min\left\{\frac{\mu}{16L},\frac{1}{8N}\right\}\right]^{k}C_0,$$
    
    其中 $C_0$ 是与 $k$ 无关的常数。

这是 Q-线性收敛：每步只算一个随机梯度，却拿到与全梯度法同类的速度。代价是内存——SAG 必须存 $N$ 个梯度向量，$N$ 很大时开销无法接受，所以它在实际中很少使用。

## 4. SAGA：差分修正

SAGA 与 SAG 共用同一张梯度表，区别只在方向怎么拼：SAG 用整张表的平均，SAGA 用单个样本的差分再加回表均值。

!!! abstract "定义 4.1（SAGA 的迭代）"
    表 $g_i^k$ 的更新与定义 3.1 相同，但每次取 $\gamma=1$，只用一个样本的差分去修正表均值：
    
    $$x_{k+1}=x_k-\alpha_k\left(\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_{i=1}^{N}g_i^{k-1}\right).$$
    
    这一格式称为 **SAGA**。

!!! abstract "命题 4.2（SAGA 方向的无偏性）"
    对任意 $x_k$ 与任意抽样 $s_k$，$\mathbb{E}\left[\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_i g_i^{k-1}\mid x_k\right]=\nabla f(x_k)$。

??? note "证明"
    **要证**：SAGA 的方向对 $s_k$ 的条件期望恰等于 $\nabla f(x_k)$。
    
    **已知**：定义 4.1 的方向 $\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_i g_i^{k-1}$；$s_k$ 均匀且与 $x_k$、旧表 $g_i^{k-1}$ 独立；$\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$（sgd-sampling.md 命题 1.1）。
    
    **第一步：算三项各自的条件期望。** 给定 $x_k$ 后旧表是常数表、$s_k$ 仍均匀，故 $\mathbb{E}[g_{s_k}^{k-1}\mid x_k]=\frac1N\sum_{i=1}^{N}g_i^{k-1}$；第三项 $\frac1N\sum_i g_i^{k-1}$ 与 $s_k$ 无关，条件期望就是它自己；第一项由无偏性得 $\nabla f(x_k)$。
    
    **第二步：相减，确认差分项恰好消失。** 第二、第三项的条件期望是同一个数，在期望里相互抵消，只留下第一项；这一步是 SAGA 与 SAG 的关键差别——它先把旧表按 $s_k$ 的分布对齐、再扣除，故不产生 $(1-\frac1N)$ 的偏置。
    
    **结论**：$\mathbb{E}\big[\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_i g_i^{k-1}\mid x_k\big]=\nabla f(x_k)$，SAGA 的方向对任意抽样都无偏。$\square$

!!! abstract "定理 4.3（SAGA 的收敛性）"
    在强凸假设下取 $\alpha_k=\frac{1}{2(\mu N+L)}$，记 $\Delta_k=\|x_k-x^*\|$，则对任意 $k\ge1$ 有
    
    $$\mathbb{E}[\Delta_k^2]\le\left(1-\frac{\mu}{2(\mu N+L)}\right)^{k}\left(\Delta_1^2+\frac{N\left(f(x_1)-f(x^*)\right)}{\mu N+L}\right).$$
    
    若强凸参数 $\mu$ 未知，取 $\alpha=\frac{1}{3L}$ 有同样的线性收敛结论。

两者相比：SAG 有偏、方差小，SAGA 无偏、方差更大；内存开销都是 $O(Nd)$，$d$ 是参数维度。SVRG 的动机正是去掉这张表。

## 例题

!!! example "例 1.1（控制变量的最优 γ）"
    设控制变量估计器中 $\mathbb{E}X-\mathbb{E}Y=1$、$\operatorname{Var}(X-Y)=0.25$，用均方误差 $\operatorname{MSE}(\gamma)=\left[(1-\gamma)(\mathbb{E}X-\mathbb{E}Y)\right]^2+\gamma^2\operatorname{Var}(X-Y)$ 衡量估计质量。求最优 $\gamma$，并与 $\gamma=0$、$\gamma=1$、$\gamma=\frac12$ 比较。

??? note "解答"
    $\operatorname{MSE}(\gamma)=(1-\gamma)^2+0.25\gamma^2$，求导得 $-2(1-\gamma)+0.5\gamma=0$，故 $\gamma^*=0.8$，最小值为 $\operatorname{MSE}(0.8)=0.04+0.16=0.2$。
    
    而 $\gamma=0$ 时 $\operatorname{MSE}=1$（纯偏差），$\gamma=1$ 时 $\operatorname{MSE}=0.25$（纯方差），$\gamma=\frac12$ 时 $\operatorname{MSE}=0.25+0.0625=0.3125$。最优 $\gamma$ 严格落在两个端点之间：牺牲一点偏差换来的方差下降更划算，这正是 SAG 取 $\gamma=\frac1N$ 的动机。$\square$

!!! example "例 1.2（SAG 与 SAGA 的第一步方向）"
    设 $N=2$，$f_1(x)=\frac12(x-1)^2$，$f_2(x)=\frac12(x+1)^2$，则 $f=\frac12(f_1+f_2)=\frac12x^2+\frac12$，$x^*=0$。初始点 $x_0=2$，梯度表 $g_1^0=g_2^0=0$，第一步抽到 $s_1=1$。求 SAG 与 SAGA 的更新方向及它们的条件期望。

??? note "解答"
    $\nabla f_1(2)=1$，$\nabla f_2(2)=3$，真实梯度 $\nabla f(2)=2$。SAG 的方向为 $\frac12(1-0)+0=0.5$，它对 $s_1$ 的条件期望是 $\frac12\nabla f(2)+\frac12\cdot0=1\ne2$，**有偏**，偏差来自表尚未更新。
    
    SAGA 的方向为 $1-0+0=1$，条件期望 $\frac12\cdot1+\frac12\cdot3=2=\nabla f(2)$，**无偏**。但同样一步里 SAGA 的方向随 $s_1$ 在 $1$ 与 $3$ 之间跳动（方差大），SAG 只在 $0.5$ 与 $1.5$ 之间跳动且整体偏小。$\square$

## 习题

1. 设 $\mathbb{E}X-\mathbb{E}Y=\delta$、$\operatorname{Var}(X-Y)=\sigma^2$。证明 $\operatorname{MSE}(\gamma)=(1-\gamma)^2\delta^2+\gamma^2\sigma^2$ 在 $\gamma^*=\frac{\delta^2}{\delta^2+\sigma^2}$ 处最小，并说明 $N$ 很大时 SAG 取 $\gamma=\frac1N$ 为什么一定带来明显偏差。
2. SAG 要存 $N$ 个 $d$ 维梯度。取 $N=10^6$、$d=10^3$、单精度（$4$ 字节），估算内存；若改用 SVRG，内存是多少？

??? note "习题答案"
    **1.** 由 $\operatorname{MSE}'(\gamma)=-2\delta^2(1-\gamma)+2\sigma^2\gamma=0$ 得 $\gamma^*=\frac{\delta^2}{\delta^2+\sigma^2}$，最小值 $\frac{\delta^2\sigma^2}{\delta^2+\sigma^2}$。SAG 的偏差因子是 $\frac1N$；当 $\delta$ 不是 $\sigma$ 的高阶小量时 $\frac1N$ 远小于 $\gamma^*$，偏差项 $(1-\frac1N)^2\delta^2$ 几乎不降。
    
    **2.** $10^6\times10^3\times4$ 字节 $=4\times10^{9}$ 字节，约 $4$ GB。改用 SVRG 只需保存一个 $d$ 维检查点与一个 $d$ 维全梯度，内存 $O(d)$，即 $4$ KB 量级。

## 相关页面

- 概览：[方差缩减与前沿](variance-reduction.md)
- 分页：[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)、[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)
- 先修：[随机优化算法](sgd.md)、[随机梯度的收敛性](sgd-convergence.md)
- 记号：[概率论基础](../probability/foundations.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)
- 同栏目：[最优化](index.md)、[鞅与停时](../probability/martingale.md)
