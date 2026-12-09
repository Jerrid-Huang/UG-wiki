# 方差缩减与前沿

随机梯度法每步只用一个样本估计梯度，估计里带的方差使步长不能放大，收敛最后停在 $O(1/k)$。本页先把这个方差项从一步递推里拆出来，再讲用历史梯度（SAG、SAGA）或检查点处的全梯度（SVRG）与它相减把它消掉的办法，最后介绍非凸光滑问题上的 SARAH、优化器与泛化性的关系，以及由程序搜索得到的优化器 LION。

!!! tip "前置与后续"
    前置：SGD 的迭代格式、$L$-光滑与 $\mu$-强凸假设见[随机优化算法](sgd.md)；期望、方差与条件期望见[概率论基础](../math/probability/basics.md)，范数与利普希茨条件的记号见[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)。后续：把降方差方法与对偶框架、邻近算子结合时，接[对偶算法](dual-algorithms.md)。

## 1. 方差从哪里来

设 $f(x)=\frac1N\sum_{i=1}^{N}f_i(x)$ 是有限和问题，$x^*$ 是最小值点，$\Delta_k=\|x_k-x^*\|$。梯度下降每步用全梯度 $\nabla f(x_k)$，随机梯度法用 $\nabla f_{s_k}(x_k)$，$s_k$ 在 $\{1,\dots,N\}$ 上均匀抽取。两者的差别只落在一项上。

!!! abstract "命题 1.1（随机梯度法的一步方差分解）"
    设每个 $f_i$ 是 $L$-光滑的，$f$ 是 $\mu$-强凸的，$x_{k+1}=x_k-\alpha\nabla f_{s_k}(x_k)$，且 $s_k$ 与历史独立。则
    
    $$\mathbb{E}[\Delta_{k+1}^{2}]\le(1-2\alpha\mu+\alpha^{2}L^{2})\,\mathbb{E}[\Delta_k^{2}]+\alpha^{2}\,\mathbb{E}\big\|\nabla f_{s_k}(x_k)-\nabla f(x_k)\big\|^{2}.$$
    
    右端第一项称为**收缩项** $A$，第二项称为**方差项** $B$；梯度下降没有 $B$ 项，这是两种算法唯一的本质差别。

??? note "推导"
    **目标**：把 $\mathbb{E}[\Delta_{k+1}^2]$ 化成收缩项 $A$ 与方差项 $B$，并定出 $B$ 前的系数。
    
    展开平方并取期望，用 $\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$ 把交叉项化为 $-2\alpha\mathbb{E}\langle\nabla f(x_k),x_k-x^*\rangle$，再由 $\mu$-强凸性 $\langle\nabla f(x),x-x^*\rangle\ge\mu\|x-x^*\|^2$ 得
    
    $$\mathbb{E}[\Delta_{k+1}^2]\le(1-2\alpha\mu)\,\mathbb{E}[\Delta_k^2]+\alpha^2\,\mathbb{E}\|\nabla f_{s_k}(x_k)\|^2.$$
    
    最后一项写成 $\|\nabla f_{s_k}-\nabla f(x_k)+\nabla f(x_k)\|^2$，用 $\mathbb{E}\|\xi\|^2=\mathbb{E}\|\xi-\mathbb{E}\xi\|^2+\|\mathbb{E}\xi\|^2$ 与 $\|\nabla f(x_k)\|\le L\|x_k-x^*\|$（因为 $\nabla f(x^*)=\mathbf{0}$），得 $\mathbb{E}\|\nabla f_{s_k}(x_k)\|^2\le B+L^2\mathbb{E}[\Delta_k^2]$。
    
    **结论**：合并两项即得 $\mathbb{E}[\Delta_{k+1}^2]\le(1-2\alpha\mu+\alpha^2L^2)\mathbb{E}[\Delta_k^2]+\alpha^2B$，$B$ 前的系数是 $\alpha^2$ 且不随迭代衰减。$\square$

取 $\alpha=\mu/L^2$ 时收缩因子为 $1-\mu^2/L^2<1$，梯度下降有线性收敛；而 $B$ 只与当前点有关，不随 $\Delta_k$ 变小，于是步长必须按 $\alpha_k\sim1/k$ 收缩，这正是随机梯度法只能到 $O(1/k)$ 的原因。许多机器学习任务前期 $B\ll A$，看上去像 Q-线性收敛，迭代久了方差占优便退回 $O(1/k)$。提高渐进速度的唯一出路是**减小方差项** $B$。

!!! abstract "定义 1.1（控制变量估计器）"
    设 $X$ 是待估均值 $\mathbb{E}X$ 的样本，$Y$ 与 $X$ 相关且 $\mathbb{E}Y$ 可以精确计算。对 $\gamma\in[0,1]$，称
    
    $$\theta_\gamma=\gamma(X-Y)+\mathbb{E}Y$$
    
    为 $X$ 的**控制变量**（control variate）估计器。

!!! abstract "命题 1.2（控制变量的偏差与方差）"
    $\mathbb{E}\theta_\gamma=\gamma\mathbb{E}X+(1-\gamma)\mathbb{E}Y$，而
    
    $$\operatorname{Var}\theta_\gamma=\gamma^{2}\left[\operatorname{Var}X+\operatorname{Var}Y-2\operatorname{Cov}(X,Y)\right]=\gamma^{2}\operatorname{Var}(X-Y).$$
    
    故 $\gamma$ 从 $0$ 增到 $1$ 时方差按 $\gamma^2$ 变大，偏差按 $(1-\gamma)(\mathbb{E}X-\mathbb{E}Y)$ 变小。

??? note "推导"
    **目标**：写出 $\mathbb{E}\theta_\gamma$ 与 $\operatorname{Var}\theta_\gamma$，并指出偏差项 $(1-\gamma)(\mathbb{E}X-\mathbb{E}Y)$ 的来历。
    
    期望由线性性得到。$\mathbb{E}Y$ 是常数，由 $\operatorname{Var}(aX+bY)=a^2\operatorname{Var}X+b^2\operatorname{Var}Y+2ab\operatorname{Cov}(X,Y)$ 得 $\operatorname{Var}\theta_\gamma=\gamma^2\operatorname{Var}(X-Y)$。
    
    **结论**：$\mathbb{E}\theta_\gamma-\mathbb{E}X=(1-\gamma)(\mathbb{E}Y-\mathbb{E}X)$，$\operatorname{Var}\theta_\gamma=\gamma^2\operatorname{Var}(X-Y)$。$\square$

随机梯度法相当于取 $\gamma=1$：$X=\nabla f_{s_k}(x_k)$ 是 $\nabla f(x_k)$ 的无偏估计，方差大。若把 $X$ 与一个高度相关、均值已知的 $Y$ 相减再乘一个小 $\gamma$，方差按 $\gamma^2$ 缩，代价是留下 $1-\gamma$ 倍的偏差。下面三种算法就是在选不同的 $Y$ 与 $\gamma$。

## 2. SAG 与 SAGA

当迭代接近收敛时，**上一步的随机梯度**本身就是当前梯度的一个好估计，可以直接当控制变量里的 $Y$。SAG 与 SAGA 都按这个想法在内存里开一张梯度表。

!!! abstract "定义 2.1（SAG 的梯度表与迭代）"
    在内存中存放 $N$ 个梯度向量 $g_1^k,\dots,g_N^k$（标量问题里是 $N$ 个数），$g_i^k$ 记录与第 $i$ 个样本相关的最新随机梯度，初值可取 $\mathbf{0}$。第 $k$ 步抽取 $s_k$ 后按
    
    $$g_i^k=\begin{cases}\nabla f_{s_k}(x_k),&i=s_k,\\ g_i^{k-1},&i\ne s_k,\end{cases}\qquad x_{k+1}=x_k-\frac{\alpha_k}{N}\sum_{i=1}^{N}g_i^k$$
    
    更新，即用整张表的平均值作方向。这样的方法称为**随机平均梯度法**（stochastic average gradient，SAG）。

!!! abstract "命题 2.1（SAG 方向的偏差）"
    给定 $x_k$ 及之前的全部信息，$\mathbb{E}\big[\frac1N\sum_{i=1}^{N}g_i^k\big]=\frac1N\nabla f(x_k)+\left(1-\frac1N\right)\frac1N\sum_{i=1}^{N}g_i^{k-1}$。故 SAG 的方向一般**有偏**，偏差为 $-\left(1-\frac1N\right)\left[\nabla f(x_k)-\frac1N\sum_i g_i^{k-1}\right]$，只有整张表都等于当前梯度时才无偏。

??? note "推导"
    **目标**：从 $\frac1N\sum_i g_i^k$ 的条件期望中分离出当前梯度 $\nabla f(x_k)$ 与历史均值 $\frac1N\sum_i g_i^{k-1}$，并读出偏差项。
    
    把方向按 $s_k$ 是否为 $i$ 拆开，得
    
    $$\frac1N\sum_{i=1}^{N}g_i^k=\frac1N\left(\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}\right)+\frac1N\sum_{i=1}^{N}g_i^{k-1}.$$
    
    对 $s_k$ 取条件期望：$\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$，$\mathbb{E}[g_{s_k}^{k-1}\mid x_k]=\frac1N\sum_i g_i^{k-1}$。
    
    **结论**：$\mathbb{E}\big[\frac1N\sum_i g_i^k\big]=\frac1N\nabla f(x_k)+\left(1-\frac1N\right)\frac1N\sum_i g_i^{k-1}$，偏差为 $-\left(1-\frac1N\right)\left[\nabla f(x_k)-\frac1N\sum_i g_i^{k-1}\right]$，随表的更新趋于零。$\square$

!!! abstract "定理 2.1（SAG 的收敛性）"
    在强凸且 $L$-光滑的假设下，取固定步长 $\alpha_k=\frac{1}{16L}$、$g_i^0=\mathbf{0}$，则对任意 $k$ 有
    
    $$\mathbb{E}[f(x_k)]-f(x^*)\le\left[1-\min\left\{\frac{\mu}{16L},\frac{1}{8N}\right\}\right]^{k}C_0,$$
    
    其中 $C_0$ 是与 $k$ 无关的常数。

这是 Q-线性收敛：每步只算一个随机梯度，却拿到与全梯度法同类的速度。代价是内存——SAG 必须存 $N$ 个梯度向量，$N$ 很大时开销无法接受，所以它在实际中很少使用。

!!! abstract "定义 2.2（SAGA 的迭代）"
    表 $g_i^k$ 的更新与定义 2.1 相同，但每次取 $\gamma=1$，只用一个样本的差分去修正表均值：
    
    $$x_{k+1}=x_k-\alpha_k\left(\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_{i=1}^{N}g_i^{k-1}\right).$$
    
    这一格式称为 **SAGA**。

!!! abstract "命题 2.2（SAGA 方向的无偏性）"
    对任意 $x_k$ 与任意抽样 $s_k$，$\mathbb{E}\left[\nabla f_{s_k}(x_k)-g_{s_k}^{k-1}+\frac1N\sum_i g_i^{k-1}\mid x_k\right]=\nabla f(x_k)$。

??? note "证明"
    **要证**：SAGA 的方向对 $s_k$ 的条件期望恰等于 $\nabla f(x_k)$。
    
    给定 $x_k$ 后表 $g_i^{k-1}$ 是确定的，故 $\mathbb{E}[g_{s_k}^{k-1}\mid x_k]=\frac1N\sum_i g_i^{k-1}$；又 $s_k$ 与 $x_k$ 独立且 $\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$。两式相减，差分项的条件期望为零，只留下 $\nabla f(x_k)$，故结论成立。$\square$

!!! abstract "定理 2.2（SAGA 的收敛性）"
    在强凸假设下取 $\alpha_k=\frac{1}{2(\mu N+L)}$，记 $\Delta_k=\|x_k-x^*\|$，则对任意 $k\ge1$ 有
    
    $$\mathbb{E}[\Delta_k^2]\le\left(1-\frac{\mu}{2(\mu N+L)}\right)^{k}\left(\Delta_1^2+\frac{N\left(f(x_1)-f(x^*)\right)}{\mu N+L}\right).$$
    
    若强凸参数 $\mu$ 未知，取 $\alpha=\frac{1}{3L}$ 有同样的线性收敛结论。

两者相比：SAG 有偏、方差小，SAGA 无偏、方差更大；内存开销都是 $O(Nd)$，$d$ 是参数维度。SVRG 的动机正是去掉这张表。

## 3. SVRG：把检查点处的全梯度当控制变量

**随机方差缩减梯度法**（stochastic variance reduced gradient，SVRG）不存梯度表，而是周期性地算一次全梯度，把它当作控制变量里的 $\mathbb{E}Y$。

!!! abstract "定义 3.1（检查点与 SVRG 更新方向）"
    每经过 $m$ 步迭代设一个**检查点** $\tilde x_j$，计算全梯度 $\nabla f(\tilde x_j)=\frac1N\sum_{i=1}^{N}\nabla f_i(\tilde x_j)$；随后 $m$ 步用
    
    $$v_k=\nabla f_{s_k}(x_k)-\left(\nabla f_{s_k}(\tilde x_j)-\nabla f(\tilde x_j)\right),\qquad x_{k+1}=x_k-\alpha v_k$$
    
    作更新方向。含 $m$ 步内循环的一轮称为一个 **epoch**，每个 epoch 共需计算 $2m+N$ 个小梯度。

!!! abstract "命题 3.1（SVRG 方向的无偏性）"
    设 $s_k$ 均匀抽取且与历史独立，则 $\mathbb{E}[v_k\mid s_1,\dots,s_{k-1}]=\nabla f(x_k)$。

??? note "证明"
    **要证**：给定前 $k-1$ 次抽样后，$v_k$ 对 $s_k$ 的条件期望等于 $\nabla f(x_k)$。
    
    给定 $s_1,\dots,s_{k-1}$ 时 $x_k$ 与 $\tilde x_j$ 都是确定的常数，故 $\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$，而 $\tilde x_j$ 固定时 $\mathbb{E}[\nabla f_{s_k}(\tilde x_j)-\nabla f(\tilde x_j)]=0$。于是条件期望为 $\nabla f(x_k)-0=\nabla f(x_k)$，结论成立。$\square$

!!! abstract "命题 3.2（SVRG 的方差界）"
    设每个 $f_i$ 的梯度 $L$-利普希茨连续，即 $\|\nabla f_i(x)-\nabla f_i(y)\|\le L\|x-y\|$，记 $\Delta_k=\|x_k-x^*\|$、$y=\tilde x_j$，则
    
    $$\mathbb{E}\|v_k\|^2\le2L^2\,\mathbb{E}[\Delta_k^2]+2L^2\,\mathbb{E}\|y-x^*\|^2.$$
    
    即梯度估计的方差被“当前点到最优点”与“检查点到最优点”的距离同时控制。

??? note "推导"
    **目标**：证明 $\mathbb{E}\|v_k\|^2\le2L^2\mathbb{E}[\Delta_k^2]+2L^2\mathbb{E}\|\tilde x_j-x^*\|^2$，即方差在最优点附近趋于零。
    
    加减 $\nabla f_{s_k}(x^*)$ 并用 $\|a+b\|^2\le2\|a\|^2+2\|b\|^2$，
    
    $$\mathbb{E}\|v_k\|^2\le2\mathbb{E}\|\nabla f_{s_k}(x_k)-\nabla f_{s_k}(x^*)\|^2+2\mathbb{E}\|\nabla f_{s_k}(y)-\nabla f(y)-\nabla f_{s_k}(x^*)\|^2.$$
    
    第一项由 $L$-光滑性不超过 $2L^2\mathbb{E}[\Delta_k^2]$。第二项记 $\xi=\nabla f_{s_k}(y)-\nabla f_{s_k}(x^*)$，用 $\mathbb{E}\|\xi-\mathbb{E}\xi\|^2\le\mathbb{E}\|\xi\|^2$ 去掉中心化后再用光滑性，不超过 $2L^2\mathbb{E}\|y-x^*\|^2$。
    
    **结论**：$\mathbb{E}\|v_k\|^2\le2L^2\mathbb{E}[\Delta_k^2]+2L^2\mathbb{E}\|\tilde x_j-x^*\|^2$，两项都随到最优点的距离平方衰减。$\square$

!!! abstract "定理 3.1（SVRG 的线性收敛）"
    设每个 $f_i$ 可微、梯度 $L$-利普希茨连续，$f$ 为 $\mu$-强凸。取步长 $\alpha\in(0,\frac{1}{2L}]$，并取 $m$ 充分大使得
    
    $$\rho=\frac{1}{\mu\alpha(1-2L\alpha)m}+\frac{2L\alpha}{1-2L\alpha}<1,$$
    
    则对参考点序列 $\{\tilde x_j\}$ 有 $\mathbb{E}f(\tilde x_j)-f(x^*)\le\rho\,\mathbb{E}\left[f(\tilde x_{j-1})-f(x^*)\right]$。

若 $m\gtrsim\kappa=L/\mu$ 且取 $\alpha=O(1/L)$，则 $\rho<1/2$，把函数值精度做到 $\epsilon$ 需要 $O((\kappa+N)\log\frac1\epsilon)$ 的计算量；全梯度法要 $O(N\kappa\log\frac1\epsilon)$，$N$ 很大时 SVRG 明显占优。它也不必存表，这是相对 SAG、SAGA 的第二个优势。

## 4. 非凸光滑问题的降方差方法

深度学习的目标一般非凸，收敛指标换成**$\epsilon$-稳定点**：找到 $x$ 使 $\|\nabla F(x)\|\le\epsilon$。此时每步算 $N$ 个梯度太贵，而 SVRG 的线性收敛依赖强凸性。**SARAH**（stochastic recursive gradient）改用递归更新的梯度估计来处理这一情形。

!!! abstract "定义 4.1（SARAH 的递归梯度估计）"
    在每个周期开头以已有迭代点为 $x_0$、计算全梯度 $g_0=\nabla F(x_0)$，然后对 $t=1,2,\dots,m$ 均匀抽取 $i_t$ 并递推
    
    $$g_t=\nabla f_{i_t}(x_t)-\nabla f_{i_t}(x_{t-1})+g_{t-1},\qquad x_{t+1}=x_t-\eta g_t.$$
    
    每步要算 $2$ 个随机梯度；每 $m$ 步用一次全梯度重置 $g_t$，以免估计偏离真实梯度。

!!! abstract "命题 4.1（SARAH 的偏差结构）"
    记 $\mathcal{F}_t$ 为到 $x_t$ 为止的全部信息，则
    
    $$\mathbb{E}[g_t\mid\mathcal{F}_t]=\nabla F(x_t)-\nabla F(x_{t-1})+g_{t-1},$$
    
    但 $\mathbb{E}[g_t]=\mathbb{E}[\nabla F(x_t)]$：$g_t$ 逐点**有偏**，对所有随机性取期望后无偏。

??? note "推导"
    **目标**：说明 $g_t$ 不是 $\nabla F(x_t)$ 的无偏估计，但它的无条件期望等于 $\mathbb{E}[\nabla F(x_t)]$。
    
    条件期望用 $\mathbb{E}[\nabla f_{i_t}(x_t)-\nabla f_{i_t}(x_{t-1})\mid\mathcal{F}_t]=\nabla F(x_t)-\nabla F(x_{t-1})$ 得到第一式，它与 $\nabla F(x_t)$ 相差偏差 $g_{t-1}-\nabla F(x_{t-1})$。再对 $t$ 归纳：$t=0$ 时 $g_0=\nabla F(x_0)$ 是确定量；若 $\mathbb{E}[g_{t-1}]=\mathbb{E}[\nabla F(x_{t-1})]$，则
    
    $$\mathbb{E}[g_t]=\mathbb{E}[\nabla F(x_t)]-\mathbb{E}[\nabla F(x_{t-1})]+\mathbb{E}[g_{t-1}]=\mathbb{E}[\nabla F(x_t)].$$
    
    **结论**：$\mathbb{E}[g_t]=\mathbb{E}[\nabla F(x_t)]$，但逐点条件期望带偏差 $g_{t-1}-\nabla F(x_{t-1})$；偏差随迭代累积，故必须周期性重置。$\square$

!!! abstract "定理 4.1（SARAH 的非凸收敛）"
    设每个 $f_i$ 是 $L$-光滑的。若 $\eta\le\frac{1}{L\sqrt{m}}$，则 SARAH 满足
    
    $$\frac{1}{(m+1)S}\sum_{s=1}^{S}\sum_{t=0}^{m}\mathbb{E}\left[\|\nabla F(x_t^s)\|^2\right]\le\frac{2\left[F(x_0^0)-F(x^*)\right]}{\eta(m+1)S},$$
    
    其中 $S$ 为周期数。取 $m\approx N$、$\eta\approx\frac{1}{L\sqrt{m}}$ 时，达到 $\epsilon$-稳定点需 $O\left(N+\frac{L\sqrt{N}}{\epsilon^2}\right)$ 次梯度计算。

这个量级在有限和形式的非凸情形下是最优的。作为对照：随机梯度法要 $O(\frac{1}{\epsilon^4})$、全梯度法要 $O(\frac{N}{\epsilon^2})$、SVRG 要 $O(N+\frac{N^{2/3}}{\epsilon^2})$，而 SARAH 的 $O(N+\frac{\sqrt N}{\epsilon^2})$ 把两种极端折中起来；Spider 与 SpiderBoost 给出同类结论。SARAH 与 SVRG 的区别在于参考点是上一次迭代点而非固定检查点；与 SAG、SAGA 的区别在于它不存梯度表，偏差只在平均掉全部随机性后才消失。

## 5. 优化器与泛化性

前面的指标都是收敛速度，但训练损失收敛到哪个极小点决定了测试表现：同样低的训练损失，有的极小点周围损失上升很快（**尖锐**），有的很平缓（**平坦**）。经验规律是平坦极小点的泛化更好，因为它对参数扰动与分布漂移不敏感。

!!! abstract "定义 5.1（锐度与 SAM）"
    设 $\rho>0$，称 $x$ 处的量 $\max_{\|\epsilon\|\le\rho}\left[f(x+\epsilon)-f(x)\right]$ 为**锐度**（sharpness），$\rho$ 是允许的扰动半径。**锐度感知最小化**（sharpness-aware minimization，SAM）求解
    
    $$\min_x\ \max_{\|\epsilon\|\le\rho}f(x+\epsilon),$$
    
    即要求在 $x$ 附近**最坏**的扰动点上损失都小，而不只是 $x$ 一点上损失小。

!!! abstract "命题 5.1（球约束下扰动的线性化最优解）"
    设 $\nabla f(x)\ne\mathbf{0}$，则 $\max_{\|\epsilon\|\le\rho}\epsilon^{\top}\nabla f(x)=\rho\|\nabla f(x)\|$，最大值在 $\hat\epsilon=\rho\frac{\nabla f(x)}{\|\nabla f(x)\|}$ 处取到。

??? note "推导"
    **目标**：证明 $\max_{\|\epsilon\|\le\rho}\epsilon^{\top}\nabla f(x)=\rho\|\nabla f(x)\|$，并说明取到最大值的扰动方向是梯度方向。
    
    由 Cauchy–Schwarz 不等式，$\epsilon^{\top}\nabla f(x)\le\|\epsilon\|\,\|\nabla f(x)\|\le\rho\|\nabla f(x)\|$；取 $\epsilon=\hat\epsilon$ 时 $\|\hat\epsilon\|=\rho$ 且 $\hat\epsilon^{\top}\nabla f(x)=\rho\|\nabla f(x)\|$，等号可以取到。
    
    **结论**：$f(x+\hat\epsilon)\approx f(x)+\rho\|\nabla f(x)\|$，故 SAM 可以先用一步沿梯度方向的扰动估计最坏点、再在该点求梯度做下降。$\square$

讲义只给出“锐度高则泛化差”这一判断；把锐度写成上式、再用球约束下的一阶扰动估计最坏点，就得到 SAM 的两步更新：先算 $\hat\epsilon$、把参数推到 $x+\hat\epsilon$，在该点求随机梯度后回到原参数更新。它不改变每步的渐近代价（仍是常数个随机梯度），代价是显存里多存一份参数。

## 6. 人工智能搜索优化器

更前沿的想法是把“设计优化器”本身当成搜索问题：在既无限又稀疏的程序空间里，用进化算法配合热启动与重启，自动找出比 Adam 等手工优化器更好的更新规则。搜出来的代表是 **LION**（evolved sign momentum，演化符号动量）。

!!! abstract "定义 6.1（符号动量更新）"
    维护动量 $m_k=\beta m_{k-1}+(1-\beta)g_k\in\mathbb{R}^d$，用它的符号作更新方向：
    
    $$x_{k+1}=x_k-\alpha_k\operatorname{sgn}(m_k),$$
    
    各坐标的更新幅度同为 $\alpha_k$，与自适应方法按 $m_k/\sqrt{v_k}$ 逐坐标缩放的做法不同。

!!! abstract "命题 6.1（符号动量与 Adam 的状态内存）"
    参数维度为 $d$ 时，Adam 每步要保存一阶矩与二阶矩两组 $d$ 维向量（$2d$ 个浮点数）；LION 只保存动量 $m_k$（$d$ 个浮点数），$\operatorname{sgn}(m_k)$ 每步即时计算、无需存储。故状态内存由 $2d$ 降到 $d$，约为原来的一半。

??? note "推导"
    **目标**：清点两种优化器每步必须跨迭代保存的张量，得到 $d$ 与 $2d$ 之比。
    
    讲义只给出“主要跟踪动量，因此比 Adam 更省内存”的定性说法，下面把它清点成张量个数。Adam 的更新依赖 $m_k=\beta_1m_{k-1}+(1-\beta_1)g_k$ 与 $v_k=\beta_2v_{k-1}+(1-\beta_2)g_k^2$，两项都必须保存，共 $2d$ 个浮点数。LION 的更新只依赖 $m_k$，没有 $v_k$，只保存 $m_k$ 共 $d$ 个浮点数；$\operatorname{sgn}(m_k)$ 的每个分量只取 $\pm1$，即使显式存储也只占 $d$ 个比特。
    
    **结论**：状态内存之比为 $d:2d$，LION 每步的额外内存约为 Adam 的一半。$\square$

讲义给出的实验结论：LION 在图像分类、扩散模型与语言建模上表现更好，视觉任务（如 ImageNet 分类）准确率提高约 $2\%$，某些情形下训练计算量减少到原来的 $1/5$。只跟踪动量并用符号运算，使它在所有维度上给出一致的更新幅度，这是省内存与抗数值噪声的来源。

## 例题

!!! example "例 1.1（控制变量的最优 γ）"
    设控制变量估计器中 $\mathbb{E}X-\mathbb{E}Y=1$、$\operatorname{Var}(X-Y)=0.25$，用均方误差 $\operatorname{MSE}(\gamma)=\left[(1-\gamma)(\mathbb{E}X-\mathbb{E}Y)\right]^2+\gamma^2\operatorname{Var}(X-Y)$ 衡量估计质量。求最优 $\gamma$，并与 $\gamma=0$、$\gamma=1$、$\gamma=\frac12$ 比较。

??? note "解答"
    $\operatorname{MSE}(\gamma)=(1-\gamma)^2+0.25\gamma^2$，求导得 $-2(1-\gamma)+0.5\gamma=0$，故 $\gamma^*=0.8$，最小值为 $\operatorname{MSE}(0.8)=0.04+0.16=0.2$。
    
    而 $\gamma=0$ 时 $\operatorname{MSE}=1$（纯偏差），$\gamma=1$ 时 $\operatorname{MSE}=0.25$（纯方差），$\gamma=\frac12$ 时 $\operatorname{MSE}=0.25+0.0625=0.3125$。最优 $\gamma$ 严格落在两个端点之间：牺牲一点偏差换来的方差下降更划算，这正是 SAG 取 $\gamma=\frac1N$ 的动机。$\square$

!!! example "例 2.1（SAG 与 SAGA 的第一步方向）"
    设 $N=2$，$f_1(x)=\frac12(x-1)^2$，$f_2(x)=\frac12(x+1)^2$，则 $f=\frac12(f_1+f_2)=\frac12x^2+\frac12$，$x^*=0$。初始点 $x_0=2$，梯度表 $g_1^0=g_2^0=0$，第一步抽到 $s_1=1$。求 SAG 与 SAGA 的更新方向及它们的条件期望。

??? note "解答"
    $\nabla f_1(2)=1$，$\nabla f_2(2)=3$，真实梯度 $\nabla f(2)=2$。SAG 的方向为 $\frac12(1-0)+0=0.5$，它对 $s_1$ 的条件期望是 $\frac12\nabla f(2)+\frac12\cdot0=1\ne2$，**有偏**，偏差来自表尚未更新。
    
    SAGA 的方向为 $1-0+0=1$，条件期望 $\frac12\cdot1+\frac12\cdot3=2=\nabla f(2)$，**无偏**。但同样一步里 SAGA 的方向随 $s_1$ 在 $1$ 与 $3$ 之间跳动（方差大），SAG 只在 $0.5$ 与 $1.5$ 之间跳动且整体偏小。$\square$

!!! example "例 3.1（SVRG 在二次函数上方差消失）"
    设 $f_i(x)=\frac12(x-a_i)^2$，$a=(0,2,4)$，$N=3$。取检查点 $\tilde x=2$、当前点 $x_k=2.1$，求 SVRG 的方向 $v_k$ 与它的方差，并与 SGD 比较。

??? note "解答"
    此时 $f(x)=\frac16\sum_i(x-a_i)^2$，$\nabla f(x)=x-2$，故 $x^*=2$、$\nabla f(2.1)=0.1$。对任意样本 $s$，
    
    $$v_k=\nabla f_s(2.1)-\left(\nabla f_s(2)-\nabla f(2)\right)=(2.1-a_s)-(2-a_s)+0=0.1,$$
    
    它与 $s$ 无关，方差为零，且恰等于 $\nabla f(2.1)$。原因是二次函数的差分 $\nabla f_s(x)-\nabla f_s(y)$ 与 $s$ 无关，命题 3.2 的上界也因此可以取到 $0$。相比之下，SGD 的方向 $\nabla f_s(2.1)$ 在 $2.1,0.1,-1.9$ 之间跳动，方差很大。$\square$

## 习题

1. 设 $\mathbb{E}X-\mathbb{E}Y=\delta$、$\operatorname{Var}(X-Y)=\sigma^2$。证明 $\operatorname{MSE}(\gamma)=(1-\gamma)^2\delta^2+\gamma^2\sigma^2$ 在 $\gamma^*=\frac{\delta^2}{\delta^2+\sigma^2}$ 处最小，并说明 $N$ 很大时 SAG 取 $\gamma=\frac1N$ 为什么一定带来明显偏差。
2. 设 $f_i(x)=\frac12(x-a_i)^2$，$N=4$，$a=(-1,0,2,3)$。取 $\tilde x=x^*$ 与任意 $x_k$，写出 SVRG 的方向 $v_k$，并证明它与样本无关。
3. 取 $N=10^6$、$\kappa=L/\mu=10^4$、$\epsilon=10^{-6}$（函数值精度），估算全梯度法与 SVRG 的梯度计算量，并把随机梯度法的 $O(1/\epsilon^2)$ 一并比较量级。
4. SAG 要存 $N$ 个 $d$ 维梯度。取 $N=10^6$、$d=10^3$、单精度（$4$ 字节），估算内存；若改用 SVRG，内存是多少？

??? note "习题答案"
    **1.** 由 $\operatorname{MSE}'(\gamma)=-2\delta^2(1-\gamma)+2\sigma^2\gamma=0$ 得 $\gamma^*=\frac{\delta^2}{\delta^2+\sigma^2}$，最小值 $\frac{\delta^2\sigma^2}{\delta^2+\sigma^2}$。SAG 的偏差因子是 $\frac1N$；当 $\delta$ 不是 $\sigma$ 的高阶小量时 $\frac1N$ 远小于 $\gamma^*$，偏差项 $(1-\frac1N)^2\delta^2$ 几乎不降。
    
    **2.** $\nabla f(x)=\frac14\sum_i(x-a_i)=x-1$，故 $x^*=1$；此时 $\nabla f(\tilde x)=0$，$v_k=(x_k-a_s)-(1-a_s)+0=x_k-1$，与 $s$ 无关，方差为零。
    
    **3.** $\ln(1/\epsilon)\approx13.8$：全梯度法约 $N\kappa\ln\frac1\epsilon\approx1.4\times10^{11}$ 个小梯度，SVRG 约 $(\kappa+N)\ln\frac1\epsilon\approx1.4\times10^{7}$，相差四个数量级；随机梯度法的 $O(1/\epsilon^2)=10^{12}$ 比 SVRG 差五个数量级。
    
    **4.** $10^6\times10^3\times4$ 字节 $=4\times10^{9}$ 字节，约 $4$ GB。改用 SVRG 只需保存一个 $d$ 维检查点与一个 $d$ 维全梯度，内存 $O(d)$，即 $4$ KB 量级。

## 相关页面

- 前置：[随机优化算法](sgd.md)、[概率论基础](../math/probability/basics.md)
- 前置：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 相关：[鞅与停时](../math/probability/martingale.md)（条件期望的一般性质）
- 相关：[算法的渐近分析](../algo/asymptotics.md)（复杂度记号与数量级比较）
- 后续：[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)
- 索引：[最优化](index.md)

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 11 讲「随机优化算法」（后半），PDF p.54–81。
