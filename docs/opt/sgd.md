# 随机优化算法

机器学习把训练归结为极小化 $N$ 个样本上的平均损失，而 $N$ 常常是百万量级，每一步都计算全梯度的做法在计算上不可行。随机梯度下降（stochastic gradient descent, SGD）只用一个样本或一小批样本的梯度代替全梯度，把每步代价从 $O(N)$ 降到 $O(1)$，代价是引入不消失的噪声。本页给出有限和形式与 SGD 的基本格式、无放回采样、动量方法、强凸与一般凸问题的收敛率，以及 AdaGrad、RMSProp、Adam 等自适应步长方法，最后讨论学习率与批大小的选择。

!!! tip "前置与后续"
    前置：凸函数与 $\mu$-强凸、$L$-光滑性的定义，条件期望与双期望定理（见[鞅过程](../math/probability/martingale.md)），以及[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)中“迭代格式加收敛速率”的分析套路。后续：用 SAG、SAGA、SVRG 降低方差的技术见[方差缩减与前沿](variance-reduction.md)；随机算法的概率方法背景见[概率分析与随机化算法](../algo/probabilistic.md)。
    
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
    
定义 1.2 中不显含系数 $1/N$：单个样本的梯度本身就是全梯度的无偏估计，而 $\frac{1}{N}\sum_{i}\nabla f_i$ 已经是平均。下面的命题说明“无偏”的确切含义。

!!! abstract "命题 1.1（随机梯度的条件期望）"
    设 $\boldsymbol{x}_k$ 只依赖 $\{s_0,\dots,s_{k-1}\}$，则
    
    $$\mathbb{E}\big[\nabla f_{s_k}(\boldsymbol{x}_k)\mid\boldsymbol{x}_k\big]=\nabla f(\boldsymbol{x}_k).$$
    
??? note "证明"
    **要证**：以 $\boldsymbol{x}_k$ 为条件时，单样本梯度的条件期望恰为全梯度 $\nabla f(\boldsymbol{x}_k)$。
    
    固定 $\boldsymbol{x}_k=\boldsymbol{x}$ 后 $s_k$ 在 $\{1,\dots,N\}$ 上均匀分布，故条件期望是对 $N$ 个取值求平均：
    
    $$\mathbb{E}\big[\nabla f_{s_k}(\boldsymbol{x})\mid\boldsymbol{x}\big]=\frac{1}{N}\sum_{i=1}^{N}\nabla f_i(\boldsymbol{x})=\nabla f(\boldsymbol{x}).$$
    
    又 $\boldsymbol{x}_k$ 由 $s_0,\dots,s_{k-1}$ 决定，与 $s_k$ 独立，故上式对 $\boldsymbol{x}_k$ 的每个取值都成立，条件期望逐点等于全梯度。$\square$
    
### 1.3 小批量与无放回采样

每步只用一个样本的方差太大，实际做法是每步抽取 $B$ 个样本组成小批量（mini-batch），用平均梯度更新，$B$ 称为**批量大小**（batch size）。另一个常被忽略的细节是采样方式：实践中普遍采用无放回采样，即随机洗牌。

!!! abstract "定义 1.3（小批量与随机洗牌）"
    取大小为 $B$ 的下标集 $I_k\subset\{1,\dots,N\}$，令
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha_k}{B}\sum_{s\in I_k}\nabla f_s(\boldsymbol{x}_k),$$
    
    称为**小批量随机梯度法**（mini-batch SGD）；系数 $1/B$ 保证 $\frac{1}{B}\sum_{s\in I_k}\nabla f_s$ 仍是 $\nabla f$ 的无偏估计。若先把下标随机排列为 $\sigma_1,\dots,\sigma_N$，再依次取长度为 $B$ 的连续时段，则称采样为**随机洗牌**（random shuffling）；访问完 $N$ 个样本称为一个 **epoch**。
    
无放回比有放回“更好”不只是经验，它在方差上成立。对固定的 $\boldsymbol{x}$，记单样本梯度偏差平方的均值 $\sigma^{2}=\frac{1}{N}\sum_{i}\|\nabla f_i(\boldsymbol{x})-\nabla f(\boldsymbol{x})\|_2^{2}$。

!!! abstract "命题 1.2（无放回采样降低梯度方差）"
    对固定的 $\boldsymbol{x}$ 与大小为 $B$ 的批 $I$，小批量平均梯度的均方误差满足
    
    $$\mathbb{E}\Big\|\frac{1}{B}\sum_{s\in I}\nabla f_s(\boldsymbol{x})-\nabla f(\boldsymbol{x})\Big\|_2^{2}=\begin{cases}\dfrac{\sigma^{2}}{B}, & \text{有放回},\\\dfrac{\sigma^{2}}{B}\cdot\dfrac{N-B}{N-1}, & \text{无放回}.\end{cases}$$
    
??? note "证明"
    **要证**：有放回时均方误差为 $\sigma^{2}/B$，无放回时多出一个因子 $\frac{N-B}{N-1}$。
    
    记 $\boldsymbol{h}_i=\nabla f_i(\boldsymbol{x})-\nabla f(\boldsymbol{x})$，则 $\frac{1}{N}\sum_{i}\boldsymbol{h}_i=\boldsymbol{0}$ 且 $\frac{1}{N}\sum_{i}\|\boldsymbol{h}_i\|_2^{2}=\sigma^{2}$。对任意批 $I$，
    
    $$\mathbb{E}\Big\|\frac{1}{B}\sum_{s\in I}\boldsymbol{h}_s\Big\|_2^{2}=\frac{1}{B^{2}}\Big(\sum_{s\in I}\mathbb{E}\|\boldsymbol{h}_s\|_2^{2}+\sum_{s\ne t\in I}\mathbb{E}\big[\boldsymbol{h}_s^{\top}\boldsymbol{h}_t\big]\Big).$$
    
    第一项等于 $B\sigma^{2}$。有放回时 $\boldsymbol{h}_s$ 与 $\boldsymbol{h}_t$ 独立，交叉项为 $0$，得 $\sigma^{2}/B$。无放回时有序对 $(s,t)$ 均匀分布，每对的期望为
    
    $$\frac{1}{N(N-1)}\sum_{i\ne j}\boldsymbol{h}_i^{\top}\boldsymbol{h}_j=\frac{1}{N(N-1)}\Big(\Big\|\sum_{i}\boldsymbol{h}_i\Big\|_2^{2}-\sum_{i}\|\boldsymbol{h}_i\|_2^{2}\Big)=-\frac{\sigma^{2}}{N-1},$$
    
    共 $B(B-1)$ 对，代入并整理得
    
    $$\frac{1}{B^{2}}\Big(B\sigma^{2}-B(B-1)\frac{\sigma^{2}}{N-1}\Big)=\frac{\sigma^{2}}{B}\cdot\frac{N-B}{N-1}.$$
    
    **结论**：因子 $\frac{N-B}{N-1}\le1$ 在 $B\ge2$ 时严格小于 $1$，故同一批量下无放回采样的方差更小，批越大差距越明显。$\square$
    
## 2. 动量方法

当 Hessian 病态时，梯度法会在狭长的谷底来回振荡，SGD 也有同样的问题。动量方法（momentum）让更新方向保留一部分历史信息：连续多步梯度方向相同时步长自动变大，方向反复变号时相互抵消。它相当于把重球法（heavy ball）搬到随机情形。

!!! abstract "定义 2.1（动量法）"
    给定 $\mu_k\in[0,1)$ 与步长 $\alpha_k>0$，按
    
    $$\boldsymbol{v}_{k+1}=\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k),\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{v}_{k+1}$$
    
    迭代，$\boldsymbol{v}_k$ 称为**速度**（velocity），$\mu_k$ 称为**动量系数**（momentum coefficient）。$\mu_k=0$ 时退化为定义 1.2 的 SGD；神经网络训练中常取 $\mu_k=0.9$，含义是迭代点带有较大惯性，每步只在原方向附近做小修正。
    
!!! abstract "命题 2.1（动量方向的指数加权展开）"
    设 $\mu_k\equiv\mu$ 且 $\boldsymbol{v}_0=\boldsymbol{0}$，则
    
    $$\boldsymbol{v}_{k+1}=-\sum_{i=0}^{k}\mu^{k-i}\alpha_i\nabla f_{s_i}(\boldsymbol{x}_i),$$
    
    即当前更新方向是历史随机梯度的指数加权和，权重 $\mu^{k-i}$ 随时间衰减。
    
??? note "推导"
    **目标**：消去速度的递归，把 $\boldsymbol{v}_{k+1}$ 写成 $\nabla f_{s_0},\dots,\nabla f_{s_k}$ 的显式线性组合。
    
    记 $\boldsymbol{g}_i=\nabla f_{s_i}(\boldsymbol{x}_i)$，由 $\boldsymbol{v}_{k+1}=\mu\boldsymbol{v}_k-\alpha_k\boldsymbol{g}_k$ 逐层代入：
    
    $$\boldsymbol{v}_{k+1}=-\alpha_k\boldsymbol{g}_k-\mu\alpha_{k-1}\boldsymbol{g}_{k-1}-\mu^{2}\alpha_{k-2}\boldsymbol{g}_{k-2}-\cdots$$
    
    第 $i$ 项的系数是 $\mu^{k-i}$，展开到 $i=0$ 时用到 $\boldsymbol{v}_0=\boldsymbol{0}$，累加即得 $\boldsymbol{v}_{k+1}=-\sum_{i=0}^{k}\mu^{k-i}\alpha_i\boldsymbol{g}_i$。
    
    **结论**：$\boldsymbol{v}_{k+1}=-\sum_{i=0}^{k}\mu^{k-i}\alpha_i\nabla f_{s_i}(\boldsymbol{x}_i)$，权重指数衰减；$\mu=0.9$ 时 $\mu^{10}\approx0.35$，第 $k-10$ 步以前的梯度影响已不足三分之一，等效“记忆长度”约 $\frac{1}{1-\mu}=10$ 步。$\square$
    
Nesterov 加速把“先走一步再看梯度”的想法放进同一框架。取 $\mu_k=\frac{k-1}{k+2}$，

$$\boldsymbol{y}_{k+1}=\boldsymbol{x}_k+\mu_k(\boldsymbol{x}_k-\boldsymbol{x}_{k-1}),\qquad \boldsymbol{x}_{k+1}=\boldsymbol{y}_{k+1}-\alpha_k\nabla f_{s_k}(\boldsymbol{y}_{k+1})$$

即 Nesterov 加速的随机版本：它与确定性 Nesterov 格式的唯一区别是把全梯度换成了随机梯度。

!!! abstract "命题 2.2（Nesterov 格式与动量法的等价改写）"
    令 $\boldsymbol{v}_k=\boldsymbol{x}_k-\boldsymbol{x}_{k-1}$，则 Nesterov 随机格式等价于
    
    $$\boldsymbol{v}_{k+1}=\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k),\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{v}_{k+1}.$$
    
??? note "推导"
    **目标**：把 Nesterov 格式的两行迭代改写为关于 $\boldsymbol{x}_k$ 与 $\boldsymbol{v}_k$ 的两行迭代，以便与定义 2.1 逐项比较。
    
    由 $\boldsymbol{y}_{k+1}=\boldsymbol{x}_k+\mu_k(\boldsymbol{x}_k-\boldsymbol{x}_{k-1})=\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k$，第二行给出
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k),$$
    
    两边减去 $\boldsymbol{x}_k$ 即得 $\boldsymbol{v}_{k+1}=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k=\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k)$。
    
    **结论**：$\boldsymbol{v}_{k+1}=\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k)$、$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{v}_{k+1}$。与定义 2.1 相比，两者只在求梯度的位置上不同：动量法在 $\boldsymbol{x}_k$ 处求，Nesterov 在“先加动量”后的点 $\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k$ 处求，相当于对标准动量做了一步校正。$\square$
    
## 3. 收敛性分析

随机梯度只是全梯度的无偏估计，噪声不随步数消失，因此结论与确定性梯度法不同：误差通常分解为“几何衰减的初值项”与“由噪声决定、不随 $t$ 消失的邻域”。

!!! abstract "假设 3.1（强凸、光滑与有界方差）"
    考虑 $\min_{\boldsymbol{x}}F(\boldsymbol{x})=\mathbb{E}[f(\boldsymbol{x};\xi)]$，设 $F$ 是 $\mu$-强凸且 $L$-光滑的；$\boldsymbol{g}(\boldsymbol{x}_t;\xi_t)$ 是给定 $\{\xi_0,\dots,\xi_{t-1}\}$ 时 $\nabla F(\boldsymbol{x}_t)$ 的无偏估计；并存在 $\sigma_g,c_g\ge0$，使对一切 $\boldsymbol{x}$
    
    $$\mathbb{E}\big[\|\boldsymbol{g}(\boldsymbol{x};\xi)\|_2^{2}\big]\le\sigma_g^{2}+c_g\|\nabla F(\boldsymbol{x})\|_2^{2}.$$
    
!!! abstract "定理 3.1（强凸问题的固定步长收敛率）"
    在假设 3.1 下，若 $\eta_t\equiv\eta\le\frac{1}{Lc_g}$，则 SGD 的迭代序列满足
    
    $$\mathbb{E}[F(\boldsymbol{x}_t)-F(\boldsymbol{x}^{*})]\le\frac{\eta L\sigma_g^{2}}{2\mu}+(1-\eta\mu)^{t}\big[F(\boldsymbol{x}_0)-F(\boldsymbol{x}^{*})\big].$$
    
教材只引用 Bottou–Curtis–Nocedal（2018，定理 4.6）的证明，本页不再展开。结论的结构值得记住：第二项按 $1-\eta\mu$ 几何衰减，第一项与 $t$ 无关，是噪声造成的**不消失邻域**（neighborhood）。$\sigma_g=0$ 时退化为一阶方法的线性收敛；步长越小邻域越小，但衰减越慢。这解释了实践中最常用的策略：先用固定步长跑到停滞，再把步长减半继续。

!!! abstract "定理 3.2（强凸问题的递减步长收敛率）"
    设 $F$ 是 $\mu$-强凸的，假设 3.1 中 $c_g=0$（即 $\mathbb{E}[\|\boldsymbol{g}(\boldsymbol{x};\xi)\|_2^{2}]\le\sigma_g^{2}$）。取 $\eta_t=\frac{\theta}{t+1}$ 且 $\theta>\frac{1}{2\mu}$，则
    
    $$\mathbb{E}\big[\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}\big]\le\frac{c_\theta}{t+1},\qquad c_\theta=\max\Big\{\frac{2\theta^{2}\sigma_g^{2}}{2\mu\theta-1},\ \|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}\Big\}.$$
    
??? note "证明"
    **要证**：在 $\eta_t=\frac{\theta}{t+1}$、$\theta>\frac{1}{2\mu}$ 时，对一切 $t\ge0$ 有 $\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}\le\frac{c_\theta}{t+1}$。
    
    记 $\boldsymbol{x}^{*}$ 为唯一最小值点，故 $\nabla F(\boldsymbol{x}^{*})=\boldsymbol{0}$。把更新式代入并展开平方，得
    
    $$\|\boldsymbol{x}_{t+1}-\boldsymbol{x}^{*}\|_2^{2}=\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}-2\eta_t(\boldsymbol{x}_t-\boldsymbol{x}^{*})^{\top}\boldsymbol{g}_t+\eta_t^{2}\|\boldsymbol{g}_t\|_2^{2}.$$
    
    $\boldsymbol{x}_t$ 只依赖 $\xi_0,\dots,\xi_{t-1}$，与 $\xi_t$ 独立，由双期望定理 $\mathbb{E}[(\boldsymbol{x}_t-\boldsymbol{x}^{*})^{\top}\boldsymbol{g}_t]=\mathbb{E}[(\boldsymbol{x}_t-\boldsymbol{x}^{*})^{\top}\nabla F(\boldsymbol{x}_t)]$；再由 $\mu$-强凸性 $(\boldsymbol{x}_t-\boldsymbol{x}^{*})^{\top}\nabla F(\boldsymbol{x}_t)\ge\mu\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}$ 与 $\mathbb{E}\|\boldsymbol{g}_t\|_2^{2}\le\sigma_g^{2}$，取期望得递推
    
    $$\mathbb{E}\|\boldsymbol{x}_{t+1}-\boldsymbol{x}^{*}\|_2^{2}\le(1-2\mu\eta_t)\,\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}+\eta_t^{2}\sigma_g^{2}.$$
    
    下面归纳。$t=0$ 时由 $c_\theta$ 的定义直接成立；设 $t$ 时成立，代入 $\eta_t=\frac{\theta}{t+1}$ 得
    
    $$\mathbb{E}\|\boldsymbol{x}_{t+1}-\boldsymbol{x}^{*}\|_2^{2}\le\frac{(t+1-2\mu\theta)c_\theta+\theta^{2}\sigma_g^{2}}{(t+1)^{2}},$$
    
    要它不超过 $\frac{c_\theta}{t+2}$，等价于（两边乘以 $(t+1)^{2}(t+2)$）
    
    $$(t+2)\theta^{2}\sigma_g^{2}\le c_\theta\big[2\mu\theta(t+2)-(t+1)\big].$$
    
    由 $\theta>\frac{1}{2\mu}$ 得 $2\mu\theta-1>0$，故右端括号不小于 $(t+2)(2\mu\theta-1)$；又 $c_\theta\ge\frac{2\theta^{2}\sigma_g^{2}}{2\mu\theta-1}$，故右端不小于 $(t+2)\cdot2\theta^{2}\sigma_g^{2}>(t+2)\theta^{2}\sigma_g^{2}$，不等式成立，归纳完成。
    
    **结论**：$\mathbb{E}\|\boldsymbol{x}_t-\boldsymbol{x}^{*}\|_2^{2}\le\frac{c_\theta}{t+1}$，即步长取 $O(1/t)$ 时，$\boldsymbol{x}_t$ 到最优解的距离平方为 $O(1/t)$。$\square$
    
失去强凸性后，只能保证函数值（而非范数）收敛，并且必须对迭代点取加权平均。

!!! abstract "定理 3.3（凸问题的加权平均收敛率）"
    设 $F$ 是凸函数（$F$ 不可微时把 $\nabla F$ 理解为次梯度），$\boldsymbol{g}(\boldsymbol{x};\xi)$ 是 $\nabla F$ 的无偏估计且 $\mathbb{E}\|\boldsymbol{g}(\boldsymbol{x};\xi)\|_2^{2}\le\sigma_g^{2}$。取加权平均 $\bar{\boldsymbol{x}}_t=\frac{\sum_{k=0}^{t}\eta_k\boldsymbol{x}_k}{\sum_{k=0}^{t}\eta_k}$，则
    
    $$\mathbb{E}\big[F(\bar{\boldsymbol{x}}_t)-F(\boldsymbol{x}^{*})\big]\le\frac{\frac{1}{2}\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}+\frac{1}{2}\sigma_g^{2}\sum_{k=0}^{t}\eta_k^{2}}{\sum_{k=0}^{t}\eta_k}.$$
    
??? note "证明"
    **要证**：加权平均点的次优间隙被“初值项加噪声项”除以 $\sum_{k=0}^{t}\eta_k$ 所控制，即上式成立。
    
    由 $F$ 的凸性与 $\nabla F(\boldsymbol{x}^{*})=\boldsymbol{0}$，对每个 $k$ 有 $F(\boldsymbol{x}_k)-F(\boldsymbol{x}^{*})\le(\boldsymbol{x}_k-\boldsymbol{x}^{*})^{\top}\nabla F(\boldsymbol{x}_k)$；又由更新式平方展开得到恒等式
    
    $$2\eta_k(\boldsymbol{x}_k-\boldsymbol{x}^{*})^{\top}\boldsymbol{g}_k=\|\boldsymbol{x}_k-\boldsymbol{x}^{*}\|_2^{2}-\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^{*}\|_2^{2}+\eta_k^{2}\|\boldsymbol{g}_k\|_2^{2}.$$
    
    两式合并，取期望并用无偏性与 $\mathbb{E}\|\boldsymbol{g}_k\|_2^{2}\le\sigma_g^{2}$，得
    
    $$2\eta_k\mathbb{E}\big[F(\boldsymbol{x}_k)-F(\boldsymbol{x}^{*})\big]\le\mathbb{E}\|\boldsymbol{x}_k-\boldsymbol{x}^{*}\|_2^{2}-\mathbb{E}\|\boldsymbol{x}_{k+1}-\boldsymbol{x}^{*}\|_2^{2}+\eta_k^{2}\sigma_g^{2}.$$
    
    对 $k=0,\dots,t$ 求和，右端的范数项望远镜式抵消，只剩首项与末项，末项被丢弃：
    
    $$\sum_{k=0}^{t}2\eta_k\mathbb{E}\big[F(\boldsymbol{x}_k)-F(\boldsymbol{x}^{*})\big]\le\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}+\sigma_g^{2}\sum_{k=0}^{t}\eta_k^{2}.$$
    
    令 $v_k=\frac{\eta_k}{\sum_{j=0}^{t}\eta_j}$，则 $v_k\ge0$ 且 $\sum_k v_k=1$，由凸性 $F(\bar{\boldsymbol{x}}_t)\le\sum_k v_kF(\boldsymbol{x}_k)$，把上式两边除以 $2\sum_k\eta_k$ 即得所证不等式。
    
    **结论**：$\mathbb{E}[F(\bar{\boldsymbol{x}}_t)-F(\boldsymbol{x}^{*})]\le\frac{\mathbb{E}\|\boldsymbol{x}_0-\boldsymbol{x}^{*}\|_2^{2}+\sigma_g^{2}\sum_k\eta_k^{2}}{2\sum_k\eta_k}$；取 $\eta_k\approx\frac{1}{\sqrt{k}}$ 时 $\sum_k\eta_k\approx2\sqrt{t}$、$\sum_k\eta_k^{2}\approx\ln t$，右端为 $O\big(\frac{\ln t}{\sqrt{t}}\big)$。$\square$
    
把两个定理与全梯度法放在一起，以“达到精度 $\varepsilon$ 所需的梯度计算量”为口径：

| 问题类型 | 随机算法 | 普通算法 |
| :--- | :--- | :--- |
| $F$ 凸（次梯度） | $O(1/\varepsilon^{2})$ | $O(N/\varepsilon^{2})$ |
| $F$ 可微强凸 | $O(1/\varepsilon)$ | $O(N/\varepsilon)$ |
| $F$ 可微强凸且 $L$-光滑 | $O(1/\varepsilon)$ | $O(N\ln(1/\varepsilon))$ |

前两行 SGD 只赢在“每步只算一个样本”，阶数与梯度法相同；第三行全梯度法依赖 $\ln(1/\varepsilon)$，只有当求解精度不高、即 $1/\varepsilon<N\ln(1/\varepsilon)$ 时 SGD 才更快——而大数据场景下这个条件很容易满足。另一方面，强凸问题用含噪声的一阶信息、查询 $t$ 次，任何算法的精度都不可能优于 $1/t$（Nemirovski–Yudin，1983；Agarwal 等，2011），所以 $\eta_t\approx1/t$ 已是最优步长。

## 4. 自适应步长

统一的步长无法兼顾所有方向：梯度的某个分量大，说明该方向上函数变化剧烈，应当用小步长；分量小则应大步长。AdaGrad、RMSProp、Adam 用历史梯度的平方和给出逐分量的步长。

!!! abstract "定义 4.1（AdaGrad）"
    记 $\boldsymbol{g}_k=\nabla f_{s_k}(\boldsymbol{x}_k)$，累积向量 $\boldsymbol{G}_k=\sum_{i=1}^{k}\boldsymbol{g}_i\odot\boldsymbol{g}_i$（$\odot$ 为逐分量乘积），按
    
    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\boldsymbol{G}_k+\varepsilon\mathbf{1}_n}}\odot\boldsymbol{g}_k,\qquad \boldsymbol{G}_{k+1}=\boldsymbol{G}_k+\boldsymbol{g}_{k+1}\odot\boldsymbol{g}_{k+1}$$
    
    迭代，称为 **AdaGrad**（adaptive gradient）算法。开方与除法都逐分量进行，$\alpha$ 为初始步长，$\varepsilon$ 防止除零，常取 $10^{-8}$ 或 $10^{-6}$。
    
!!! abstract "命题 4.1（AdaGrad 在常数梯度方向的累计位移）"
    设某个分量上的梯度恒为 $g\ne0$（其他分量不影响它），$\varepsilon=0$，$\boldsymbol{G}_0=\boldsymbol{0}$。则 $K$ 步迭代后该分量的累计位移为 $-\alpha\operatorname{sgn}(g)\sum_{i=1}^{K}\frac{1}{\sqrt{i}}$，其绝对值不超过 $2\alpha\sqrt{K}$，且与 $|g|$ 无关。
    
??? note "推导"
    **目标**：算出 AdaGrad 在常数梯度方向上 $K$ 步的累计位移，并给出它的阶。
    
    第 $i$ 步时该分量的 $\boldsymbol{G}_i$ 等于 $ig^{2}$，故 $\sqrt{G_i}=|g|\sqrt{i}$，该步的位移为 $-\frac{\alpha g}{|g|\sqrt{i}}=-\frac{\alpha\operatorname{sgn}(g)}{\sqrt{i}}$；累加得 $K$ 步的累计位移
    
    $$-\alpha\operatorname{sgn}(g)\sum_{i=1}^{K}\frac{1}{\sqrt{i}}.$$
    
    又 $\sum_{i=1}^{K}\frac{1}{\sqrt{i}}\le1+\int_1^{K}x^{-1/2}\,dx=2\sqrt{K}-1<2\sqrt{K}$，故累计位移的绝对值不超过 $2\alpha\sqrt{K}$。
    
    **结论**：该分量的累计位移为 $-\alpha\operatorname{sgn}(g)\sum_{i=1}^{K}\frac{1}{\sqrt{i}}$，量级为 $O(\sqrt{K})$，且与 $|g|$ 无关；固定步长 SGD 在同一方向上要走 $O(K)$，而 AdaGrad 的步长按 $1/\sqrt{k}$ 自动收缩。$\square$
    
AdaGrad 的优点是适合梯度稀疏的情形：很少更新的分量 $G$ 小，步长保持较大。缺点是 $G_k$ 单调不减，步长单调递减，深度网络训练初期就会把步长压得过小，使训练过早停滞。

!!! abstract "定义 4.2（RMSProp 与 Adam）"
    设衰减率 $\rho\in(0,1)$。RMSProp 用指数滑动平均代替累加，并取均方根的倒数作逐分量步长修正：
    
    $$\boldsymbol{M}_{k+1}=\rho\boldsymbol{M}_k+(1-\rho)\boldsymbol{g}_{k+1}\odot\boldsymbol{g}_{k+1},\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\boldsymbol{M}_k+\varepsilon\mathbf{1}_n}}\odot\boldsymbol{g}_k,$$
    
    常取 $\rho=0.9$、$\alpha=10^{-3}$。Adam 同时维护一阶矩与二阶矩，并在更新前做偏差修正：
    
    $$\boldsymbol{S}_k=\rho_1\boldsymbol{S}_{k-1}+(1-\rho_1)\boldsymbol{g}_k,\qquad \boldsymbol{M}_k=\rho_2\boldsymbol{M}_{k-1}+(1-\rho_2)\boldsymbol{g}_k\odot\boldsymbol{g}_k,$$
    
    $$\hat{\boldsymbol{S}}_k=\frac{\boldsymbol{S}_k}{1-\rho_1^{k}},\qquad \hat{\boldsymbol{M}}_k=\frac{\boldsymbol{M}_k}{1-\rho_2^{k}},\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\hat{\boldsymbol{M}}_k+\varepsilon\mathbf{1}_n}}\odot\hat{\boldsymbol{S}}_k.$$
    
!!! abstract "命题 4.2（Adam 偏差修正的作用）"
    设 $\boldsymbol{S}_0=\boldsymbol{0}$ 且 $\boldsymbol{g}_i\equiv\boldsymbol{g}$，则 $\boldsymbol{S}_k=(1-\rho_1^{k})\boldsymbol{g}$，从而 $\hat{\boldsymbol{S}}_k=\boldsymbol{g}$。不做修正时第 $k$ 步的一阶矩只有真值的 $(1-\rho_1^{k})$ 倍，$\rho_1=0.9$ 时首步仅为 $0.1\boldsymbol{g}$。
    
??? note "推导"
    **目标**：验证 $\boldsymbol{S}_k=(1-\rho_1^{k})\boldsymbol{g}$，并说明不修正时首步的偏差有多大。
    
    对 $k$ 归纳。$k=0$ 时 $\boldsymbol{S}_0=\boldsymbol{0}$；设 $\boldsymbol{S}_{k-1}=(1-\rho_1^{k-1})\boldsymbol{g}$，则
    
    $$\boldsymbol{S}_k=\rho_1(1-\rho_1^{k-1})\boldsymbol{g}+(1-\rho_1)\boldsymbol{g}=(1-\rho_1^{k})\boldsymbol{g}.$$
    
    除以 $1-\rho_1^{k}$ 得 $\hat{\boldsymbol{S}}_k=\boldsymbol{g}$；同理 $\hat{\boldsymbol{M}}_k=\boldsymbol{g}\odot\boldsymbol{g}$，故首步更新为 $\boldsymbol{x}_1=\boldsymbol{x}_0-\alpha\operatorname{sgn}(\boldsymbol{g})$，与普通 SGD 的步长尺度一致。不修正时首步用的是 $0.1\boldsymbol{g}$，偏小一个数量级。
    
    **结论**：$\hat{\boldsymbol{S}}_k=\boldsymbol{g}$、$\hat{\boldsymbol{M}}_k=\boldsymbol{g}\odot\boldsymbol{g}$，偏差修正让常数梯度下的首步更新回到 $\alpha$ 的量级，不再依赖 $\rho_1,\rho_2$。$\square$
    
Adam 对某些凸问题并不收敛，AMSGrad 通过让二阶矩的估计单调不减补上了收敛保证；实际训练中 Adam 仍是最常用的默认优化器，AdaFactor 则用低秩分解压缩 $\boldsymbol{M}_k$ 的内存。

## 5. 学习率与批大小的选择

### 5.1 学习率

自适应步长缓解了调参，但没有消除步长的影响。由定理 3.1–3.3，步长同时决定两件事：收敛的**速度**（因子 $1-\eta\mu$）与噪声决定的**精度**（邻域半径正比于 $\eta$）。理论上 $\eta_t\approx1/t$ 已不可改进（见第 3 节的查询复杂度下界），实践中则在“先大步快跑、再小步收敛”之间折中：分段常数（每隔若干 epoch 乘以 $0.1$）、余弦退火，以及训练初期用 warmup 把步长从 $0$ 线性升到 $\alpha$。

### 5.2 批大小

!!! abstract "命题 5.1（小批量梯度的方差）"
    设 $B$ 个下标有放回地均匀抽取，$\sigma^{2}=\frac{1}{N}\sum_{i=1}^{N}\|\nabla f_i(\boldsymbol{x})-\nabla f(\boldsymbol{x})\|_2^{2}$ 为单样本梯度的均方偏差，则小批量平均梯度 $\bar{\boldsymbol{g}}_B=\frac{1}{B}\sum_{s\in I}\nabla f_s(\boldsymbol{x})$ 满足
    
    $$\mathbb{E}\|\bar{\boldsymbol{g}}_B-\nabla f(\boldsymbol{x})\|_2^{2}=\frac{\sigma^{2}}{B}.$$
    
??? note "推导"
    **目标**：证明小批量平均梯度的均方误差随批大小 $B$ 按 $1/B$ 衰减。
    
    有放回采样使 $B$ 个样本独立同分布，且 $\mathbb{E}\bar{\boldsymbol{g}}_B=\nabla f(\boldsymbol{x})$，故
    
    $$\mathbb{E}\|\bar{\boldsymbol{g}}_B-\nabla f(\boldsymbol{x})\|_2^{2}=\frac{1}{B^{2}}\sum_{s\in I}\mathbb{E}\|\nabla f_s(\boldsymbol{x})-\nabla f(\boldsymbol{x})\|_2^{2}=\frac{1}{B^{2}}\cdot B\sigma^{2}=\frac{\sigma^{2}}{B}.$$
    
    **结论**：$\mathbb{E}\|\bar{\boldsymbol{g}}_B-\nabla f(\boldsymbol{x})\|_2^{2}=\frac{\sigma^{2}}{B}$；代入定理 3.1 的邻域项，噪声决定的邻域为 $\frac{\eta L\sigma^{2}}{2\mu B}$，批量扩大 $k$ 倍可让它缩小 $k$ 倍。$\square$
    
批大小同时改变三件事：每步代价（正比于 $B$）、噪声（标准差按 $1/\sqrt{B}$ 衰减，与命题 5.1 一致）与并行度（批大到一定程度就撞上计算资源的并行瓶颈）。实测还显示批量越大测试误差越大：小批量的噪声有助于逃离鞍点与尖锐（泛化较差）的局部极小。因此大批量训练的标准做法是同时放大步长——把 $B$ 乘以 $k$ 时把 $\alpha$ 也乘以 $k$（**线性缩放规则**），以此保持每轮的有效步长；再往上就要用 LARS、LAMB 这类逐层自适应步长 $\eta=\gamma\frac{\|\boldsymbol{w}\|}{\|\nabla L(\boldsymbol{w})\|}$。

## 例题

!!! example "例 1（单步 SGD 的期望与方差）"
    设 $N=4$，$f_i(x)=\frac{1}{2}(x-a_i)^{2}$，$a=(0,2,4,6)$，取 $x_0=0$、$\alpha=0.5$。求 $x_1$ 的全部可能取值、$\mathbb{E}x_1$ 与 $\operatorname{Var}x_1$，并与一步全梯度下降比较。
    
??? note "解答"
    这里 $\nabla f(x)=\frac{1}{4}\sum_i(x-a_i)=x-3$，故一步全梯度下降给出 $0-0.5\times(-3)=1.5$。单样本一步为 $x_1=0-0.5(0-a_s)=0.5a_s$，取值 $0,1,2,3$ 各以 $\frac{1}{4}$ 概率出现，于是 $\mathbb{E}x_1=1.5$，与全梯度下降相同——这正是命题 1.1 的结论。
    
    又 $\mathbb{E}x_1^{2}=\frac{0+1+4+9}{4}=3.5$，故 $\operatorname{Var}x_1=3.5-1.5^{2}=1.25$；而单样本梯度的均方偏差为 $\sigma^{2}=\frac{3^{2}+1^{2}+1^{2}+3^{2}}{4}=5$，且 $\alpha^{2}\sigma^{2}=0.25\times5=1.25$，与命题 1.2 中 $B=1$ 的 $\sigma^{2}/B$ 一致。
    
!!! example "例 2（固定步长的邻域与速度）"
    某强凸光滑问题的 $\mu=1$、$L=4$、$c_g=1$、$\sigma_g^{2}=2$，初始间隙 $F(x_0)-F(x^{*})=10$。取 $\eta=\frac{1}{Lc_g}$ 与 $\eta=0.125$，用定理 3.1 估计不消失邻域与进入该邻域所需的步数。
    
??? note "解答"
    $\eta=0.25$ 时 $1-\eta\mu=0.75$，邻域半径 $\frac{\eta L\sigma_g^{2}}{2\mu}=\frac{0.25\times4\times2}{2}=1$，需 $0.75^{t}\times10\le1$，即 $t\ge\frac{\ln10}{\ln(4/3)}\approx8$ 步。
    
    步长减半到 $\eta=0.125$ 时邻域缩小到 $0.5$，但 $1-\eta\mu=0.875$，需 $t\ge\frac{\ln10}{\ln(8/7)}\approx17$ 步。精度与速度此消彼长，这正是用递减步长替代固定步长的动机。
    
!!! example "例 3（AdaGrad 的逐分量步长）"
    取 $\alpha=0.1$、$\varepsilon=0$。分量 $1$ 的随机梯度在每一步都等于 $4$；分量 $2$ 的随机梯度只在第 $10$ 步等于 $4$，其余步为 $0$。求第 $10$ 步两分量的位移，并解释 AdaGrad 为何适合稀疏梯度。
    
??? note "解答"
    分量 $1$：$G_{10,1}=10\times16=160$，$\sqrt{G_{10,1}}=4\sqrt{10}$，位移为 $-\frac{0.1\times4}{4\sqrt{10}}\approx-0.0316$。分量 $2$：$G_{10,2}=16$（前九步梯度为零），$\sqrt{G_{10,2}}=4$，位移为 $-\frac{0.1\times4}{4}=-0.1$。同样是大小为 $4$ 的梯度，稀疏分量的位移是稠密分量的 $\sqrt{10}\approx3.2$ 倍。
    
    一般地，分量 $j$ 在第 $k$ 步的位移是 $\frac{\alpha g_{k,j}}{\sqrt{G_{k,j}}}$：分母只累积该分量自己的梯度平方，因此长期为零的特征不会被其他分量的大梯度拖累，一旦出现就接近初始步长 $\alpha$。稀疏特征（如自然语言处理的词表）正需要这种行为，而固定步长的 SGD 只能靠全局调小 $\alpha$ 来兼顾两者。
    
## 习题

1. 设动量系数 $\mu_k\equiv\mu$、步长 $\alpha_k\equiv\alpha$，且所有随机梯度恒等于 $\boldsymbol{g}$。求 $\boldsymbol{v}_{k+1}$ 的极限，并解释 $\mu=0.9$ 时“等效记忆长度约 $10$ 步”的含义。
2. 设 $f(x_1,x_2)=\frac{1}{2}\big(x_1^{2}+100x_2^{2}\big)$，用步长 $\alpha=\frac{2}{L+\mu}$ 的梯度下降法，求 $x_2$ 方向的误差缩小到 $10^{-3}$ 所需的步数。
3. 某分量在 $10$ 步中只有第 $1$ 步的梯度为 $3$、其余为 $0$，取 $\alpha=1$、$\varepsilon=0$。求该分量的累计位移，并说明 AdaGrad 的步长在后续步骤是否继续衰减。
4. 用定理 3.1 与命题 5.1 说明：把有放回采样的批量从 $B$ 扩大到 $64B$，噪声造成的不消失邻域变为原来的几分之几？为什么实践中不建议无限增大批大小？

??? note "习题答案"
    **1.** 由命题 2.1，$\boldsymbol{v}_{k+1}=-\alpha\boldsymbol{g}\sum_{i=0}^{k}\mu^{k-i}=-\alpha\boldsymbol{g}\frac{1-\mu^{k+1}}{1-\mu}\to-\frac{\alpha\boldsymbol{g}}{1-\mu}$；$\mu=0.9$ 时极限为 $-10\alpha\boldsymbol{g}$，且 $\mu^{10}\approx0.35$，故只有最近约 $\frac{1}{1-\mu}=10$ 步的梯度真正参与。
    
    **2.** 此处 $\mu=1$、$L=100$，$\alpha=\frac{2}{101}$，$x_2$ 方向的收缩因子为 $|1-\alpha L|=\frac{99}{101}\approx0.9802$，需 $\big(\frac{99}{101}\big)^{t}\le10^{-3}$，即 $t\ge\frac{\ln10^{-3}}{\ln(99/101)}\approx346$ 步。病态方向几乎不前进，需要动量方法或预条件才能加速。
    
    **3.** 第 $1$ 步 $\boldsymbol{G}$ 在该分量上为 $9$，位移 $=-\frac{1\times3}{\sqrt{9}}=-1$；第 $2$ 步起梯度为 $0$，$\boldsymbol{G}$ 冻结在 $9$，位移为 $0$。累计位移为 $-1$，步长参数 $\frac{\alpha}{\sqrt{G}}=\frac{1}{3}$ 保持不变，不再衰减。
    
    **4.** 由命题 5.1，均方噪声按 $1/B$ 衰减；代入定理 3.1 的邻域项 $\frac{\eta L\sigma_g^{2}}{2\mu B}$，邻域变为原来的 $\frac{1}{64}$。但每步代价正比于 $B$，且小批量噪声有助于逃离鞍点、改善泛化（大批量常伴随更大的测试误差），故批大小存在实际的最优区间。
    
## 相关页面

- 先修：[鞅过程](../math/probability/martingale.md)、[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)
- 后续：[方差缩减与前沿](variance-reduction.md)
- 同栏目：[最优化](./index.md)
- 相关：[概率分析与随机化算法](../algo/probabilistic.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 11 讲「随机优化算法」（前半），PDF p.3–53。

