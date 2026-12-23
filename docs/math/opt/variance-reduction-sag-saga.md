# 方差缩减：控制变量与 SAG/SAGA

随机梯度法每步只用一个样本估计梯度，估计里带的方差使步长不能放大，收敛最后停在 $O(1/k)$。本页先从一步递推里分离出不随迭代自动衰减的方差项，再用控制变量把随机梯度写成「随机量减参照量」，并把 SAG 与 SAGA 解释成两种选参照量 $Y$ 与系数 $\gamma$ 的降方差办法，给出它们的偏差结构与固定步长下的线性收敛率。

!!! tip "前置与后续"
    前置：随机梯度下降（stochastic gradient descent，SGD）的迭代格式与无偏性见[随机梯度与采样](sgd-sampling.md)，误差递推与不消失的邻域项见[随机梯度的收敛性](sgd-convergence.md)。后续：本页的方差项正是[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)要消掉的对象，那一页不再存梯度表；非凸情形与自适应方向上的后续工作见[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)。

## 1. 一步递推里的方差项

梯度下降每步用全梯度 $\nabla f(x_k)$，随机梯度法用 $\nabla f_{s_k}(x_k)$，$s_k$ 在 $\{1,\dots,N\}$ 上均匀抽取。两者的差别只落在一项上；要看清它为何不随迭代消失，先写出有限和问题与更新格式。

!!! abstract "定义 1.1（有限和问题与随机梯度迭代）"
    设 $f(x)=\frac{1}{N}\sum_{i=1}^{N}f_i(x)$ 定义在 $\mathbb{R}^{d}$ 上，$x^*$ 是 $f$ 的最小值点，记 $f^*=f(x^*)$。第 $k$ 步抽取 $s_k$ 后以步长 $\alpha>0$ 按
    
    $$x_{k+1}=x_k-\alpha\nabla f_{s_k}(x_k)$$
    
    更新，记 $\Delta_k=\|x_k-x^*\|_2$；梯度下降把 $\nabla f_{s_k}(x_k)$ 换成全梯度 $\nabla f(x_k)$。

两种迭代只差一个梯度估计，因此一步递推的差别也能单独归到估计误差上。

!!! abstract "命题 1.2（随机梯度法的一步方差分解）"
    设每个 $f_i$ 是 $L$-光滑的，$f$ 是 $\mu$-强凸的，$s_k$ 均匀抽取且与 $x_k$ 独立。记
    
    $$A=(1-2\alpha\mu+\alpha^{2}L^{2})\,\mathbb{E}[\Delta_k^{2}],\qquad B=\mathbb{E}\big\|\nabla f_{s_k}(x_k)-\nabla f(x_k)\big\|_2^{2},$$
    
    则
    
    $$\mathbb{E}[\Delta_{k+1}^{2}]\le(1-2\alpha\mu+\alpha^{2}L^{2})\,\mathbb{E}[\Delta_k^{2}]+\alpha^{2}B.$$
    
    右端第一项 $A$ 称为**收缩项**，第二项 $\alpha^{2}B$ 中的 $B$ 称为**方差项**；梯度下降没有 $B$ 项，这是两种算法唯一的本质差别。

??? note "推导"
    **目标**：把 $\mathbb{E}[\Delta_{k+1}^2]$ 化成收缩项 $A$ 与方差项 $B$ 之和，并定出方差项前的系数。
    
    **已知**：$f$ 的 $\mu$-强凸性给出 $\langle\nabla f(x),x-x^*\rangle\ge\mu\|x-x^*\|_2^{2}$（取 $y=x^*$，并用 $\nabla f(x^*)=\mathbf 0$）；由每个 $f_i$ 的 $L$-光滑性，$f$ 也 $L$-光滑，故 $\|\nabla f(x)\|_2\le L\|x-x^*\|_2$；$s_k$ 均匀且与 $x_k$ 独立，故 $\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$（[随机梯度与采样](sgd-sampling.md) 的命题 1.1）。
    
    **第一步（展开平方）**：由 $x_{k+1}-x^*=(x_k-x^*)-\alpha\nabla f_{s_k}(x_k)$ 展开，把随机性集中到交叉项与梯度平方项：
    
    $$\Delta_{k+1}^{2}=\Delta_k^{2}-2\alpha\langle\nabla f_{s_k}(x_k),x_k-x^*\rangle+\alpha^{2}\|\nabla f_{s_k}(x_k)\|_2^{2}.$$
    
    **第二步（取条件期望，用无偏性与强凸性）**：给定 $x_k$ 时只有 $\nabla f_{s_k}(x_k)$ 随机，故交叉项的条件期望是 $-2\alpha\langle\nabla f(x_k),x_k-x^*\rangle$；再用强凸性把它压到 $-2\alpha\mu\Delta_k^{2}$ 以下，得到
    
    $$\mathbb{E}[\Delta_{k+1}^2]\le(1-2\alpha\mu)\,\mathbb{E}[\Delta_k^2]+\alpha^2\,\mathbb{E}\|\nabla f_{s_k}(x_k)\|_2^2.$$
    
    **第三步（把梯度平方拆成方差与全梯度平方）**：记 $Z=\nabla f_{s_k}(x_k)$、$\xi=Z-\mathbb{E}Z=\nabla f_{s_k}(x_k)-\nabla f(x_k)$，则 $\xi$ 零均值，由方差分解 $\mathbb{E}\|Z\|_2^{2}=\mathbb{E}\|Z-\mathbb{E}Z\|_2^{2}+\mathbb{E}\|\mathbb{E}Z\|_2^{2}$ 得 $\mathbb{E}\|\nabla f_{s_k}(x_k)\|_2^{2}=B+\mathbb{E}\|\nabla f(x_k)\|_2^{2}$；又由 $L$-光滑性，
    
    $$\mathbb{E}\|\nabla f_{s_k}(x_k)\|_2^{2}\le B+L^{2}\,\mathbb{E}[\Delta_k^{2}].$$
    
    **第四步（合并成一个递推）**：把第三步的界代回第二步，方差项与收缩项就分开了：
    
    $$\mathbb{E}[\Delta_{k+1}^{2}]\le(1-2\alpha\mu+\alpha^{2}L^{2})\,\mathbb{E}[\Delta_k^{2}]+\alpha^{2}B.$$
    
    **结论**：$\mathbb{E}[\Delta_{k+1}^{2}]\le(1-2\alpha\mu+\alpha^{2}L^{2})\,\mathbb{E}[\Delta_k^{2}]+\alpha^{2}B$，方差项 $B$ 前的系数是 $\alpha^{2}$ 且不随迭代衰减；它正是两种算法唯一的本质差别。$\square$

取 $\alpha=\mu/L^{2}$ 时收缩因子为 $1-\mu^{2}/L^{2}<1$，固定步长下梯度下降有线性收敛；方差项 $B$ 只由当前点处的采样方差决定，不必随 $\Delta_k$ 衰减，只要它不趋于零，固定步长就会留下 $\alpha^{2}B$ 的常项。要让这一项随迭代消失，步长必须按 $\alpha_k\sim1/k$ 缩小，这正是随机梯度法只能到 $O(1/k)$ 的原因（见[随机梯度的收敛性](sgd-convergence.md)）；许多任务前期 $B\ll A$，看上去像 $Q$-线性收敛，迭代久了方差占优便退回 $O(1/k)$。提高渐进速度的直接出路是减小 $B$。

注意这里的 $B$ 是当前步的采样方差，不是初值误差；它不会随 $\Delta_k$ 的几何衰减自动消失，所以比较两种算法时要同时看收缩因子与方差系数。

## 2. 控制变量：用已知均值的参照量抵消方差

方差项 $B$ 度量的是随机梯度与全梯度之差的均方，减小它的系统做法叫**控制变量**（control variate）：取一个与 $X$ 高度相关、均值可以精确计算的 $Y$，把差分 $X-Y$ 留作主体，再用系数 $\gamma$ 在偏差与方差之间换位置。

!!! abstract "定义 2.1（控制变量估计器）"
    设 $X$ 是待估均值 $\mathbb{E}X$ 的随机量，$Y$ 与 $X$ 相关且 $\mathbb{E}Y$ 可以精确计算。对 $\gamma\in[0,1]$，称
    
    $$\theta_\gamma=\gamma(X-Y)+\mathbb{E}Y$$
    
    为 $X$ 的**控制变量**（control variate）估计器。

$\gamma=1$ 时 $\theta_1=X$，$\gamma=0$ 时 $\theta_0=\mathbb{E}Y$；前者无偏、方差为 $\operatorname{Var}X$，后者方差为零、偏差为 $\mathbb{E}Y-\mathbb{E}X$。

!!! abstract "命题 2.2（控制变量的偏差与方差）"
    在定义 2.1 的设定下，$\mathbb{E}\theta_\gamma=\gamma\mathbb{E}X+(1-\gamma)\mathbb{E}Y$，而
    
    $$\operatorname{Var}\theta_\gamma=\gamma^{2}\operatorname{Var}(X-Y)=\gamma^{2}\big[\operatorname{Var}X+\operatorname{Var}Y-2\operatorname{Cov}(X,Y)\big].$$
    
    故 $\gamma$ 从 $0$ 增到 $1$ 时方差按 $\gamma^{2}$ 变大，偏差 $\mathbb{E}\theta_\gamma-\mathbb{E}X=(1-\gamma)(\mathbb{E}Y-\mathbb{E}X)$ 按 $(1-\gamma)$ 线性缩小。

??? note "推导"
    **目标**：写出 $\mathbb{E}\theta_\gamma$ 与 $\operatorname{Var}\theta_\gamma$，并读出偏差对 $\gamma$ 的依赖。
    
    **已知**：定义 2.1 的 $\theta_\gamma=\gamma(X-Y)+\mathbb{E}Y$；期望的线性性；$\operatorname{Var}(aX+bY)=a^{2}\operatorname{Var}X+b^{2}\operatorname{Var}Y+2ab\operatorname{Cov}(X,Y)$。
    
    **第一步（用线性性算期望）**：$\mathbb{E}Y$ 是常数，不被 $\gamma$ 缩放，故
    
    $$\mathbb{E}\theta_\gamma=\gamma(\mathbb{E}X-\mathbb{E}Y)+\mathbb{E}Y=\gamma\mathbb{E}X+(1-\gamma)\mathbb{E}Y.$$
    
    **第二步（算方差，常数列不贡献）**：加常数不改变方差，故只需算 $\gamma(X-Y)$ 的方差；再由 $\operatorname{Var}(cZ)=c^{2}\operatorname{Var}Z$，
    
    $$\operatorname{Var}\theta_\gamma=\gamma^{2}\operatorname{Var}(X-Y)=\gamma^{2}\big[\operatorname{Var}X+\operatorname{Var}Y-2\operatorname{Cov}(X,Y)\big].$$
    
    **第三步（与 $\mathbb{E}X$ 相减，读出偏差）**：
    
    $$\mathbb{E}\theta_\gamma-\mathbb{E}X=(1-\gamma)(\mathbb{E}Y-\mathbb{E}X).$$
    
    **结论**：$\mathbb{E}\theta_\gamma-\mathbb{E}X=(1-\gamma)(\mathbb{E}Y-\mathbb{E}X)$，$\operatorname{Var}\theta_\gamma=\gamma^{2}\operatorname{Var}(X-Y)$；即 $\gamma$ 从 $0$ 增到 $1$ 时方差按 $\gamma^{2}$ 变大，偏差按 $(1-\gamma)|\mathbb{E}X-\mathbb{E}Y|$ 变小。$\square$

随机梯度法相当于取 $\gamma=1$：$X=\nabla f_{s_k}(x_k)$ 是 $\nabla f(x_k)$ 的无偏估计，方差大。若把 $X$ 与一个高度相关、均值已知的 $Y$ 相减再取 $\gamma<1$，方差按 $\gamma^{2}$ 缩，代价是留下 $(1-\gamma)$ 倍偏差。SAG 与 SAGA 都从下一节起把 $Y$ 取为梯度表里的旧梯度，区别只在 $\gamma$ 的取法；[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 则把 $Y$ 换成检查点处的全梯度。

## 3. SAG：用梯度表的平均作方向

迭代接近收敛时，上一步的随机梯度本身就是当前梯度的好估计，可以直接当控制变量里的 $Y$。SAG 与 SAGA 都按这个想法在内存里存一张梯度表。

!!! abstract "定义 3.1（SAG 的梯度表与迭代）"
    在内存中存放 $N$ 个梯度向量 $g_1^k,\dots,g_N^k$（标量问题里是 $N$ 个数），$g_i^k$ 记录与第 $i$ 个样本相关的最新随机梯度，初值可取 $\mathbf 0$。第 $k$ 步抽取 $s_k$ 后以第 $k$ 步步长 $\alpha_k>0$ 按
    
    $$g_i^k=\begin{cases}\nabla f_{s_k}(x_k),&i=s_k,\\ g_i^{k-1},&i\ne s_k,\end{cases}\qquad x_{k+1}=x_k-\frac{\alpha_k}{N}\sum_{i=1}^{N}g_i^k$$
    
    更新；用整张表的平均值作方向的这种更新称为**随机平均梯度法**（stochastic average gradient，SAG）。

整张表的均值可以写成旧表均值加上一个差分项，这正是以 $\gamma=\frac1N$ 使用控制变量；下面的命题把这一偏差算出来。

!!! abstract "命题 3.2（SAG 方向的偏差）"
    在定义 3.1 的设定下，给定 $x_k$ 与旧表 $g_i^{k-1}$，
    
    $$\mathbb{E}\Big[\frac1N\sum_{i=1}^{N}g_i^k\Big]=\frac1N\nabla f(x_k)+\Big(1-\frac1N\Big)\frac1N\sum_{i=1}^{N}g_i^{k-1}.$$
    
    故 SAG 的方向一般**有偏**，偏差为 $-\big(1-\frac1N\big)\big[\nabla f(x_k)-\frac1N\sum_i g_i^{k-1}\big]$；只有整张表都等于当前梯度时才无偏。

??? note "推导"
    **目标**：求 $\frac1N\sum_{i=1}^{N}g_i^k$ 对 $s_k$ 的条件期望，把它与当前梯度 $\nabla f(x_k)$ 和历史均值 $\frac1N\sum_i g_i^{k-1}$ 对上，并读出偏差。
    
    **已知**：定义 3.1 的更新规则 $g_{s_k}^k=\nabla f_{s_k}(x_k)$、$g_i^k=g_i^{k-1}$（$i\ne s_k$）；$s_k$ 在 $\{1,\dots,N\}$ 上均匀抽取且与 $x_k$、整张表独立；$\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$（[随机梯度与采样](sgd-sampling.md) 的命题 1.1）。
    
    **第一步（按 $i=s_k$ 与 $i\ne s_k$ 拆开求和）**：只有第 $s_k$ 行被改写，其余 $N-1$ 行原封不动，故
    
    $$\frac1N\sum_{i=1}^{N}g_i^k=\frac1N\Big(\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}\Big)+\frac1N\sum_{i=1}^{N}g_i^{k-1},$$
    
    **第二步（对 $s_k$ 取条件期望）**：给定 $x_k$ 与旧表时只有 $s_k$ 随机：新梯度一项由无偏性得 $\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$；旧的 $g_{s_k}^{k-1}$ 一项因旧表与 $s_k$ 独立、$s_k$ 均匀，得 $\mathbb{E}[g_{s_k}^{k-1}\mid x_k]=\frac1N\sum_{i=1}^{N}g_i^{k-1}$。
    
    **第三步（整理并相减读出偏差）**：把第二步的两个期望代回第一步：
    
    $$\mathbb{E}\Big[\frac1N\sum_{i=1}^{N}g_i^k\Big]=\frac1N\nabla f(x_k)+\Big(1-\frac1N\Big)\frac1N\sum_{i=1}^{N}g_i^{k-1},$$
    
    再减去 $\nabla f(x_k)$ 得偏差 $-\big(1-\frac1N\big)\big[\nabla f(x_k)-\frac1N\sum_i g_i^{k-1}\big]$：它与「当前梯度与旧表均值之差」成正比，表越旧偏差越大。
    
    **结论**：$\mathbb{E}\big[\frac1N\sum_i g_i^k\big]=\frac1N\nabla f(x_k)+\big(1-\frac1N\big)\frac1N\sum_i g_i^{k-1}$，故 SAG 的方向一般**有偏**，只有整张表都等于当前梯度时才无偏。$\square$

在 $f$ 为 $\mu$-强凸、每个 $f_i$ 凸且 $L$-光滑时，SAG 取固定步长 $\alpha_k=\frac{1}{16L}$、$g_i^0=\mathbf 0$，则对任意 $k$ 有

$$\mathbb{E}[f(x_k)]-f^*\le\Big(1-\min\Big\{\frac{\mu}{16L},\frac1{8N}\Big\}\Big)^{k}C_0,$$

其中 $C_0$ 与 $k$ 无关。这是 $Q$-线性收敛：每步只算一个随机梯度，却拿到与全梯度法同类的速度。代价是存 $N$ 个梯度向量，内存 $O(Nd)$，$d$ 是参数维度；$N$ 很大时开销无法接受。

速率中的 $\min\{\mu/(16L),1/(8N)\}$ 点出瓶颈：条件数大时由 $\mu/(16L)$ 控制，$N$ 大时由 $1/(8N)$ 控制；后者说明表本身就会拖慢收敛。

## 4. SAGA：差分修正去掉偏置

SAGA 与 SAG 共用同一张梯度表，区别只在方向怎么拼：SAG 直接用整张表的平均，SAGA 用单个样本的差分再把表均值加回；这个改动会把 $(1-\frac1N)$ 的偏置消掉。

!!! abstract "定义 4.1（SAGA 的迭代）"
    梯度表的更新与定义 3.1 相同，但每次取 $\gamma=1$，只用一个样本的差分去修正表均值：
    
    $$x_{k+1}=x_k-\alpha_k\left(\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_{i=1}^{N}g_i^{k-1}\right).$$
    
    这一格式称为 **SAGA**。

与 SAG 相比，这里把「平均整张表」换成了「两个旧表量之差」；方向对抽样的条件期望将恰好等于 $\nabla f(x_k)$。

!!! abstract "命题 4.2（SAGA 方向的无偏性）"
    在定义 4.1 的设定下，给定 $x_k$ 与旧表 $g_1^{k-1},\dots,g_N^{k-1}$，对 $s_k$ 取期望得
    
    $$\mathbb{E}\left[\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_{i=1}^{N}g_i^{k-1}\right]=\nabla f(x_k).$$
    

??? note "证明"
    **要证**：SAGA 的方向对 $s_k$ 的条件期望恰等于 $\nabla f(x_k)$。
    
    **已知**：定义 4.1 的方向 $\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_i g_i^{k-1}$；$s_k$ 均匀且与 $x_k$、旧表 $g_i^{k-1}$ 独立；$\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$（[随机梯度与采样](sgd-sampling.md) 的命题 1.1）。
    
    **第一步（算三项各自的条件期望）**：给定 $x_k$ 与旧表后 $s_k$ 仍均匀，故 $\mathbb{E}[g_{s_k}^{k-1}\mid x_k]=\frac1N\sum_{i=1}^{N}g_i^{k-1}$；第三项 $\frac1N\sum_i g_i^{k-1}$ 与 $s_k$ 无关，条件期望就是它自己；第一项由无偏性得 $\nabla f(x_k)$。
    
    **第二步（相减，确认差分项消失）**：第二、第三项的条件期望是同一个数，在期望里相互抵消，只留下第一项；这一步是 SAGA 与 SAG 的关键差别——它先把旧表按 $s_k$ 的分布对齐、再扣除，故不产生 $(1-\frac1N)$ 的偏置。
    
    **结论**：给定 $x_k$ 与旧表，$\mathbb{E}\big[\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_i g_i^{k-1}\big]=\nabla f(x_k)$，SAGA 的方向对任意抽样都无偏。$\square$

同一假设下，SAGA 取 $\alpha_k=\frac{1}{2(\mu N+L)}$ 时，记 $\Delta_k=\|x_k-x^*\|_2$，对任意 $k\ge1$ 有

$$\mathbb{E}[\Delta_k^2]\le\left(1-\frac{\mu}{2(\mu N+L)}\right)^{k}\left(\Delta_1^2+\frac{N\big(f(x_1)-f(x^*)\big)}{\mu N+L}\right).$$

若 $\mu$ 未知，取 $\alpha=\frac{1}{3L}$ 有同样的线性收敛结论。两者相比：SAGA 的方向无偏但单步方差更大，SAG 的方向有偏但方差更小；内存开销都是 $O(Nd)$，[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md) 的动机正是去掉这张表。

无偏性只保证方向不偏，单步方差与步长仍决定速率；SAGA 靠更大的单步方差换来无偏，SAG 则相反，这也是两者都要一张梯度表的原因。

## 例题

!!! example "例 1（控制变量的最优系数）"
    设 $\mathbb{E}X-\mathbb{E}Y=1$、$\operatorname{Var}(X-Y)=0.25$，用均方误差 $\operatorname{MSE}(\gamma)=[(1-\gamma)(\mathbb{E}X-\mathbb{E}Y)]^2+\operatorname{Var}\theta_\gamma$ 衡量估计质量，其中 $\operatorname{Var}\theta_\gamma$ 由命题 2.2 给出。求最优 $\gamma$，并与 $\gamma=0,1,\frac12$ 比较。

??? note "解答"
    由命题 2.2，$\operatorname{Var}\theta_\gamma=0.25\gamma^2$，故 $\operatorname{MSE}(\gamma)=(1-\gamma)^2+0.25\gamma^2$。求导得 $-2(1-\gamma)+0.5\gamma=0$，故 $\gamma^*=0.8$，最小值为 $\operatorname{MSE}(0.8)=0.04+0.16=0.2$。
    
    而 $\gamma=0$ 时 $\operatorname{MSE}=1$（纯偏差），$\gamma=1$ 时 $\operatorname{MSE}=0.25$（纯方差），$\gamma=\frac12$ 时 $\operatorname{MSE}=0.25+0.0625=0.3125$。最优 $\gamma$ 严格落在两个端点之间：偏差与方差之间确实存在可换的中间位置。$\square$

!!! example "例 2（SAG 与 SAGA 的第一步方向）"
    设 $N=2$，$f_1(x)=\frac12(x-1)^2$，$f_2(x)=\frac12(x+1)^2$，则 $f=\frac12(f_1+f_2)=\frac12x^2+\frac12$，$x^*=0$。初始点 $x_0=2$，梯度表 $g_1^0=g_2^0=0$，第一步抽到 $s_1=1$。求 SAG 与 SAGA 的更新方向及它们的条件期望。

??? note "解答"
    $\nabla f_1(2)=1$，$\nabla f_2(2)=3$，真实梯度 $\nabla f(2)=2$。SAG 的方向为 $\frac12(1-0)+0=0.5$，它对 $s_1$ 的条件期望是 $\frac12\nabla f(2)+\frac12\cdot0=1\ne2$，**有偏**，偏差来自表尚未更新。
    
    SAGA 的方向为 $1-0+0=1$，条件期望 $\frac12\cdot1+\frac12\cdot3=2=\nabla f(2)$，**无偏**。但同样一步里 SAGA 的方向随 $s_1$ 在 $1$ 与 $3$ 之间跳动（方差大），SAG 只在 $0.5$ 与 $1.5$ 之间跳动且整体偏小。$\square$

## 习题

1. 设 $\mathbb{E}X-\mathbb{E}Y=\delta$、$\operatorname{Var}(X-Y)=\sigma^2$。证明 $\operatorname{MSE}(\gamma)=(1-\gamma)^2\delta^2+\gamma^2\sigma^2$ 在 $\gamma^*=\frac{\delta^2}{\delta^2+\sigma^2}$ 处最小，并说明当 $\delta$ 与 $\sigma$ 同量级时，SAG 相当于取 $\gamma=\frac1N$，其偏差因子 $(1-\frac1N)$ 为何几乎不降。
2. SAG 要存 $N$ 个 $d$ 维梯度。取 $N=10^6$、$d=10^3$、单精度（$4$ 字节），估算内存；若改用 SVRG，内存是多少？

??? note "习题答案"
    **1.** 由 $\operatorname{MSE}'(\gamma)=-2\delta^2(1-\gamma)+2\sigma^2\gamma=0$ 得 $\gamma^*=\frac{\delta^2}{\delta^2+\sigma^2}$，最小值 $\frac{\delta^2\sigma^2}{\delta^2+\sigma^2}$。SAG 的偏差因子是 $1-\frac1N$；当 $\delta$ 与 $\sigma$ 同量级时，$\frac1N$ 远小于 $\gamma^*$，偏差项 $(1-\frac1N)^2\delta^2$ 几乎不降。
    
    **2.** $10^6\times10^3\times4$ 字节 $=4\times10^{9}$ 字节，约 $4$ GB。SVRG 只需保存一个 $d$ 维检查点与一个 $d$ 维全梯度，内存 $O(d)$，按两个向量计约 $8$ KB。

## 相关页面

- 概览与同组：[方差缩减与前沿](variance-reduction.md)、[SVRG：检查点与全梯度控制变量](variance-reduction-svrg.md)、[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)
- 先修：[随机梯度与采样](sgd-sampling.md)、[随机优化算法](sgd.md)、[随机梯度的收敛性](sgd-convergence.md)
- 后续：[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)
- 记号与同栏目：[最优化](index.md)、[鞅过程](../probability/martingale.md)、[概率论基础](../probability/foundations.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
