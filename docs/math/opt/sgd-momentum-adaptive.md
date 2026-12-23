# 动量与自适应步长

随机梯度的噪声与病态的海瑟矩阵（Hessian）让固定步长的随机梯度下降（stochastic gradient descent，SGD）又慢又晃：梯度在狭长的谷底来回振荡，统一的步长也无法兼顾变化剧烈与几乎平坦的方向。本页讲两类都不改方差的修法：动量法把历史梯度做指数加权，让方向一致的步骤自动加长、反复变号的成分相互抵消；AdaGrad、RMSProp、Adam 用历史梯度的平方构造逐分量的步长。两类方法能证什么、不能证什么，见[随机梯度的收敛性](sgd-convergence.md)中的误差分解。

!!! tip "前置与后续"
    前置：SGD 的迭代格式与单样本梯度的无偏性见[随机梯度与采样](sgd-sampling.md)；$L$-光滑、$\mu$-强凸与条件数 $L/\mu$ 见[凸函数](convex-functions.md)与[梯度下降法](gradient-descent.md)。
    后续：两类方法的收敛结论与误差口径见[随机梯度的收敛性](sgd-convergence.md)；把方差本身消掉的 SAG/SAGA/SVRG 与更省内存的 LION 见[方差缩减与前沿](variance-reduction.md)；确定性的重球法与 Nesterov 加速见[梯度类方法与加速](gradient-accelerated.md)。

## 1. 动量法

海瑟矩阵病态时，梯度法会在狭长的谷底来回振荡，随机梯度法同样如此。**动量**（momentum）让更新方向保留一部分历史信息：连续多步梯度方向相同时步长自动变大，方向反复变号时相互抵消；它相当于把确定性情形下的重球法（heavy ball）搬到随机情形。

!!! abstract "定义 1.1（动量法）"
    设 $f_s$ 为样本 $s$ 的损失，第 $k$ 步抽到样本 $s_k$ 并记 $\boldsymbol{g}_k=\nabla f_{s_k}(\boldsymbol{x}_k)$（$k\ge0$）；给定初始点 $\boldsymbol{x}_0$，取初值 $\boldsymbol{w}_0=\boldsymbol{0}$。给定 $\theta_k\in[0,1)$ 与步长 $\alpha_k>0$，按

    $$\boldsymbol{w}_{k+1}=\theta_k\boldsymbol{w}_k-\alpha_k\boldsymbol{g}_k,\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{w}_{k+1}$$

    迭代，称为**动量法**（momentum method）；$\boldsymbol{w}_k$ 称为**速度**（velocity），$\theta_k$ 称为**动量系数**（momentum coefficient）。$\theta_k=0$ 时退化为[随机梯度与采样](sgd-sampling.md)中的 SGD；常取 $\theta_k=0.9$，此时迭代点带较大惯性，每步只在原方向附近做小修正。

$\theta_k$ 越接近 $1$，历史梯度保留越久；动量只改更新方向，不改变随机梯度本身的方差。每步只多存一个速度向量，仍只算一次随机梯度。

$\theta$ 越大，速度对旧梯度的记忆越长，方向改变时也越慢跟上；$\theta$ 越小，越接近 SGD。

!!! abstract "命题 1.1（动量方向的指数加权展开）"
    设 $\theta_k\equiv\theta\in[0,1)$、$\boldsymbol{w}_0=\boldsymbol{0}$，$\alpha_i$ 与 $\boldsymbol{g}_i$ 取定义 1.1 中的值，则

    $$\boldsymbol{w}_{k+1}=-\sum_{i=0}^{k}\theta^{k-i}\alpha_i\nabla f_{s_i}(\boldsymbol{x}_i),$$

    即当前更新方向是历史随机梯度的指数加权和，权重 $\theta^{k-i}$ 随时间衰减。

??? note "推导"
    **目标**：消去速度的递推，把 $\boldsymbol{w}_{k+1}$ 写成 $\nabla f_{s_0},\dots,\nabla f_{s_k}$ 的显式线性组合。

    **已知**：定义 1.1 的递推 $\boldsymbol{w}_{k+1}=\theta\boldsymbol{w}_k-\alpha_k\boldsymbol{g}_k$（$\theta_k\equiv\theta$）、$\boldsymbol{g}_i=\nabla f_{s_i}(\boldsymbol{x}_i)$ 与初值 $\boldsymbol{w}_0=\boldsymbol{0}$。

    **第一步（逐层代入找系数）**：把 $\boldsymbol{w}_k=\theta\boldsymbol{w}_{k-1}-\alpha_{k-1}\boldsymbol{g}_{k-1}$ 代回递推并重复展开，得

    $$\boldsymbol{w}_{k+1}=-\alpha_k\boldsymbol{g}_k-\theta\alpha_{k-1}\boldsymbol{g}_{k-1}-\theta^{2}\alpha_{k-2}\boldsymbol{g}_{k-2}-\cdots$$

    第 $j$ 层代进来的项带 $j$ 个 $\theta$，故 $\boldsymbol{g}_{k-j}$ 的系数为 $\theta^{j}\alpha_{k-j}$。

    **第二步（归纳成等式）**：$k=0$ 时 $\boldsymbol{w}_1=-\alpha_0\boldsymbol{g}_0$，成立；设 $\boldsymbol{w}_k=-\sum_{i=0}^{k-1}\theta^{k-1-i}\alpha_i\boldsymbol{g}_i$，则

    $$\boldsymbol{w}_{k+1}=\theta\boldsymbol{w}_k-\alpha_k\boldsymbol{g}_k=-\sum_{i=0}^{k-1}\theta^{k-i}\alpha_i\boldsymbol{g}_i-\alpha_k\boldsymbol{g}_k=-\sum_{i=0}^{k}\theta^{k-i}\alpha_i\boldsymbol{g}_i.$$

    **结论**：$\boldsymbol{w}_{k+1}=-\sum_{i=0}^{k}\theta^{k-i}\alpha_i\nabla f_{s_i}(\boldsymbol{x}_i)$，指数权重使越早的梯度影响越小。$\square$

$\theta=0.9$ 时 $\theta^{10}\approx0.35$，约 $10$ 步以前的梯度权重已降到约三分之一，等效记忆长度约 $\frac{1}{1-\theta}=10$ 步。

## 2. Nesterov 加速

动量法在 $\boldsymbol{x}_k$ 处取梯度；Nesterov 先按动量外推一步，再在外推点取梯度，用同一组历史信息做一步校正。它以 $\boldsymbol{x}_0$ 与一次 SGD 步得到的 $\boldsymbol{x}_1$ 启动，动量系数 $\theta_k$ 随 $k$ 增大趋于 $1$。

!!! abstract "定义 2.1（Nesterov 加速的随机格式）"
    记 $\boldsymbol{g}_k=\nabla f_{s_k}(\boldsymbol{y}_{k+1})$，对 $k\ge1$ 取 $\theta_k=\frac{k-1}{k+2}$ 与步长 $\alpha_k>0$，按

    $$\boldsymbol{y}_{k+1}=\boldsymbol{x}_k+\theta_k(\boldsymbol{x}_k-\boldsymbol{x}_{k-1}),\qquad \boldsymbol{x}_{k+1}=\boldsymbol{y}_{k+1}-\alpha_k\boldsymbol{g}_k$$

    迭代，称为 **Nesterov 加速**的随机格式（randomized Nesterov acceleration）。$\theta_k\uparrow1$，这是加速方法共有的「动量越来越重」的选择；确定性版本见[梯度类方法与加速](gradient-accelerated.md)。

每步仍只算一次随机梯度，不需要解子问题；早期 $\theta_k$ 小，格式接近 SGD，后期 $\theta_k$ 接近 $1$、动量加重。

!!! abstract "命题 2.1（Nesterov 格式与动量法的等价改写）"
    对 $k\ge1$ 定义 $\boldsymbol{w}_k=\boldsymbol{x}_k-\boldsymbol{x}_{k-1}$，则定义 2.1 的格式等价于

    $$\boldsymbol{w}_{k+1}=\theta_k\boldsymbol{w}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\theta_k\boldsymbol{w}_k),\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{w}_{k+1}.$$

??? note "推导"
    **目标**：把 Nesterov 格式改写为关于 $\boldsymbol{x}_k$ 与 $\boldsymbol{w}_k$ 的两行迭代，并与定义 1.1 逐项比较。

    **已知**：定义 2.1 的两行格式与 $\boldsymbol{w}_k=\boldsymbol{x}_k-\boldsymbol{x}_{k-1}$。

    **第一步（换记号）**：第一行中的 $\boldsymbol{x}_k-\boldsymbol{x}_{k-1}$ 就是 $\boldsymbol{w}_k$，故 $\boldsymbol{y}_{k+1}=\boldsymbol{x}_k+\theta_k\boldsymbol{w}_k$。

    **第二步（代入第二行）**：把 $\boldsymbol{y}_{k+1}$ 代入第二行，得

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\theta_k\boldsymbol{w}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\theta_k\boldsymbol{w}_k).$$

    **第三步（读出速度）**：两边减去 $\boldsymbol{x}_k$ 并用 $\boldsymbol{w}_{k+1}=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$，即得第一式。

    **结论**：两式成立。与定义 1.1 相比，两者只在求梯度的位置上不同：动量法在 $\boldsymbol{x}_k$ 处求，Nesterov 在「先加动量」后的点 $\boldsymbol{x}_k+\theta_k\boldsymbol{w}_k$ 处求。$\square$

这一改写把两者的差别压缩成一句话：梯度在 $\boldsymbol{x}_k$ 还是在 $\boldsymbol{x}_k+\theta_k\boldsymbol{w}_k$ 处求；每步代价相同。

## 3. 逐分量自适应步长：AdaGrad

统一的步长无法兼顾所有方向：梯度大的分量说明该方向函数变化剧烈，应当用小步长；分量小则应大步长。AdaGrad 用历史梯度的平方和给出逐分量的步长，开方与除法都逐分量进行，各坐标互不影响。

!!! abstract "定义 3.1（AdaGrad）"
    记 $\boldsymbol{g}_k=\nabla f_{s_k}(\boldsymbol{x}_k)$，从 $\boldsymbol{G}_{-1}=\boldsymbol{0}$ 起令 $\boldsymbol{G}_k=\boldsymbol{G}_{k-1}+\boldsymbol{g}_k\odot\boldsymbol{g}_k$（$k\ge0$；$\odot$ 为逐分量乘积，$\mathbf{1}_n$ 为全 $1$ 向量）。给定 $\alpha>0$ 与 $\varepsilon>0$，按

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\boldsymbol{G}_k+\varepsilon\mathbf{1}_n}}\odot\boldsymbol{g}_k$$

    迭代，称为 **AdaGrad**（adaptive gradient）。$\alpha$ 控制初始步长尺度，$\varepsilon$ 防止除零。

梯度大的分量 $G$ 大、步长小；梯度长期为零的分量步长几乎不衰减。每步维护一个 $n$ 维累积向量 $\boldsymbol{G}_k$，只做逐分量开方、除法与加法，没有额外梯度评估。

$\varepsilon$ 只在某个分量几乎从未获得梯度时起作用：若取 $\varepsilon=0$，该分量的分母为零、更新无定义；实现中常取 $10^{-8}$ 或 $10^{-6}$。

!!! abstract "命题 3.1（AdaGrad 在常数梯度方向的累计位移）"
    设 $\varepsilon=0$，所考察分量每步的梯度恒为 $g\ne0$，其他分量不影响它，$\operatorname{sgn}(\cdot)$ 为符号函数。则 $K$ 步后该分量的累计位移为

    $$-\alpha\operatorname{sgn}(g)\sum_{i=1}^{K}\frac{1}{\sqrt{i}},$$

    其绝对值不超过 $2\alpha\sqrt{K}$，且与 $|g|$ 无关。

??? note "推导"
    **目标**：算出该分量 $K$ 步的累计位移，并证明其绝对值不超过 $2\alpha\sqrt{K}$ 且与 $|g|$ 无关。

    **已知**：定义 3.1 的 $\boldsymbol{G}_k=\boldsymbol{G}_{k-1}+\boldsymbol{g}_k\odot\boldsymbol{g}_k$（$\boldsymbol{G}_{-1}=\boldsymbol{0}$）与更新 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\boldsymbol{G}_k}}\odot\boldsymbol{g}_k$，取 $\varepsilon=0$；该分量每步梯度恒为 $g\ne0$，逐分量运算互不影响。

    **第一步（算分母）**：第 $k$ 步该分量的累积量为 $G_k=(k+1)g^{2}$，故 $\sqrt{G_k}=|g|\sqrt{k+1}$。

    **第二步（约去 $|g|$）**：

    $$-\frac{\alpha g}{\sqrt{G_k}}=-\frac{\alpha g}{|g|\sqrt{k+1}}=-\frac{\alpha\operatorname{sgn}(g)}{\sqrt{k+1}},$$

    梯度大小在代数中相消，而不是近似。

    **第三步（累加并估计）**：对 $k=0,\dots,K-1$ 求和并令 $i=k+1$，得 $-\alpha\operatorname{sgn}(g)\sum_{i=1}^{K}\frac{1}{\sqrt{i}}$；由 $i^{-1/2}$ 单调递减，$\sum_{i=1}^{K}\frac{1}{\sqrt{i}}\le1+\int_1^{K}x^{-1/2}\,dx=2\sqrt{K}-1<2\sqrt{K}$，故绝对位移不超过 $2\alpha\sqrt{K}$。

    **结论**：该分量累计位移为 $-\alpha\operatorname{sgn}(g)\sum_{i=1}^{K}\frac{1}{\sqrt{i}}$，量级 $\mathcal{O}(\sqrt{K})$ 且与 $|g|$ 无关；固定步长 SGD 的位移是 $\mathcal{O}(K)$，AdaGrad 的步长按 $1/\sqrt{k+1}$ 自动收缩。$\square$

AdaGrad 适合梯度稀疏的情形：很少更新的分量 $G$ 小，步长保持较大，一旦出现就接近初始步长。但 $\boldsymbol{G}_k$ 单调不减，步长单调递减，训练初期就可能把步长压得过小——这正是下面两个算法要修的地方。

命题 3.1 算的是固定常数梯度下的累计位移，不是收敛速率；它说明步长随步数按 $1/\sqrt{\cdot}$ 自动收缩，而非给出 $f(\boldsymbol{x}^K)-f^*$ 的界。

## 4. RMSProp 与 Adam

AdaGrad 的步长单调递减，深度网络训练初期就会压得过小。RMSProp 用指数滑动平均代替累加，把久远梯度的权重降下来；Adam 再叠上一阶矩与偏差修正。

!!! abstract "定义 4.1（RMSProp 与 Adam）"
    设衰减率 $\rho,\beta_1,\beta_2\in(0,1)$，步长 $\alpha>0$，$\varepsilon>0$。**RMSProp**（root mean square propagation）对 $k\ge0$ 从 $\boldsymbol{v}_{-1}=\boldsymbol{0}$ 起令

    $$\boldsymbol{v}_k=\rho\boldsymbol{v}_{k-1}+(1-\rho)\boldsymbol{g}_k\odot\boldsymbol{g}_k,\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\boldsymbol{v}_k+\varepsilon\mathbf{1}_n}}\odot\boldsymbol{g}_k.$$

    **Adam**（adaptive moment estimation）对 $k\ge0$ 从 $\boldsymbol{m}_{-1}=\boldsymbol{v}_{-1}=\boldsymbol{0}$ 起维护一阶矩与二阶矩，并在更新前做偏差修正：

    $$\boldsymbol{m}_k=\beta_1\boldsymbol{m}_{k-1}+(1-\beta_1)\boldsymbol{g}_k,\qquad \boldsymbol{v}_k=\beta_2\boldsymbol{v}_{k-1}+(1-\beta_2)\boldsymbol{g}_k\odot\boldsymbol{g}_k,$$

    $$\hat{\boldsymbol{m}}_k=\frac{\boldsymbol{m}_k}{1-\beta_1^{k+1}},\qquad \hat{\boldsymbol{v}}_k=\frac{\boldsymbol{v}_k}{1-\beta_2^{k+1}},\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\hat{\boldsymbol{v}}_k+\varepsilon\mathbf{1}_n}}\odot\hat{\boldsymbol{m}}_k.$$

    常取 $\rho=0.9$、$\beta_1=0.9$、$\beta_2=0.999$、$\alpha=10^{-3}$。

RMSProp 只维护二阶矩，方向仍是 $\boldsymbol{g}_k$；Adam 用一阶矩给方向、二阶矩给逐分量尺度。每步分别多存一个与两个 $n$ 维向量，运算仍与 SGD 同阶。

$\rho$ 的记忆长度同样是 $1/(1-\rho)$，可与动量的 $1/(1-\theta)$ 对照。

!!! abstract "命题 4.1（Adam 的偏差修正）"
    设 $\boldsymbol{g}_i\equiv\boldsymbol{g}$（$i\ge0$）、$\boldsymbol{g}\ne\boldsymbol{0}$、$\boldsymbol{m}_{-1}=\boldsymbol{v}_{-1}=\boldsymbol{0}$ 且 $\varepsilon=0$。则对 $k\ge0$，

    $$\boldsymbol{m}_k=(1-\beta_1^{k+1})\boldsymbol{g},\qquad \hat{\boldsymbol{m}}_k=\boldsymbol{g},\qquad \boldsymbol{v}_k=(1-\beta_2^{k+1})\boldsymbol{g}\odot\boldsymbol{g},\qquad \hat{\boldsymbol{v}}_k=\boldsymbol{g}\odot\boldsymbol{g},$$

    从而每步更新都是 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha\operatorname{sgn}(\boldsymbol{g})$。不做修正时 $\boldsymbol{m}_k$ 与 $\boldsymbol{v}_k$ 分别只有 $\boldsymbol{g}$ 的 $(1-\beta_1^{k+1})$ 倍与 $\boldsymbol{g}\odot\boldsymbol{g}$ 的 $(1-\beta_2^{k+1})$ 倍。

??? note "推导"
    **目标**：证明上面的矩表达式，推出每步更新为 $-\alpha\operatorname{sgn}(\boldsymbol{g})$，并说明不修正时的偏差。

    **已知**：定义 4.1 中 Adam 的两个递推与偏差修正；$\boldsymbol{g}_i\equiv\boldsymbol{g}$（$i\ge0$）、$\boldsymbol{g}\ne\boldsymbol{0}$、$\boldsymbol{m}_{-1}=\boldsymbol{v}_{-1}=\boldsymbol{0}$、$\varepsilon=0$。

    **第一步（归纳求 $\boldsymbol{m}_k$）**：$k=0$ 时 $\boldsymbol{m}_0=(1-\beta_1)\boldsymbol{g}=(1-\beta_1^{1})\boldsymbol{g}$，成立；设 $\boldsymbol{m}_{k-1}=(1-\beta_1^{k})\boldsymbol{g}$，代入递推得

    $$\boldsymbol{m}_k=\beta_1(1-\beta_1^{k})\boldsymbol{g}+(1-\beta_1)\boldsymbol{g}=(1-\beta_1^{k+1})\boldsymbol{g}.$$

    **第二步（除以修正因子）**：$\beta_1\in(0,1)$ 使 $1-\beta_1^{k+1}>0$，故 $\hat{\boldsymbol{m}}_k=\boldsymbol{m}_k/(1-\beta_1^{k+1})=\boldsymbol{g}$。二阶矩的递推同形，把 $\boldsymbol{g}$ 换成 $\boldsymbol{g}\odot\boldsymbol{g}$、$\beta_1$ 换成 $\beta_2$，得 $\boldsymbol{v}_k=(1-\beta_2^{k+1})\boldsymbol{g}\odot\boldsymbol{g}$、$\hat{\boldsymbol{v}}_k=\boldsymbol{g}\odot\boldsymbol{g}$。

    **第三步（读出更新）**：$\varepsilon=0$ 时 $\hat{\boldsymbol{v}}_k=\boldsymbol{g}\odot\boldsymbol{g}$，故 $\hat{\boldsymbol{m}}_k/\sqrt{\hat{\boldsymbol{v}}_k}=\boldsymbol{g}/\sqrt{\boldsymbol{g}\odot\boldsymbol{g}}=\operatorname{sgn}(\boldsymbol{g})$（逐分量），从而 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\alpha\operatorname{sgn}(\boldsymbol{g})$。若两个矩都不修正，首步（$k=0$）$\boldsymbol{m}_0=(1-\beta_1)\boldsymbol{g}$ 与 $\boldsymbol{v}_0=(1-\beta_2)\boldsymbol{g}\odot\boldsymbol{g}$ 同时偏小，二者相除把步长放大为 $\alpha\frac{1-\beta_1}{\sqrt{1-\beta_2}}\operatorname{sgn}(\boldsymbol{g})$。

    **结论**：修正后 $\hat{\boldsymbol{m}}_k=\boldsymbol{g}$、$\hat{\boldsymbol{v}}_k=\boldsymbol{g}\odot\boldsymbol{g}$，每步更新都是 $-\alpha\operatorname{sgn}(\boldsymbol{g})$；修正的作用是把 $(1-\beta_1^{k+1})$ 与 $(1-\beta_2^{k+1})$ 两个因子除回 $1$。$\square$

这些方法只改方向与步长，不改变随机梯度的方差；条件数 $\kappa=L/\mu$ 与噪声上界仍是分析收敛速率的基本量，具体界与误差口径见[随机梯度的收敛性](sgd-convergence.md)。

偏差修正在 $k$ 较小时最重要；$k$ 大时 $1-\beta_1^{k+1}$ 与 $1-\beta_2^{k+1}$ 都趋于 $1$，修正自动消失。

!!! warning "Adam 可能不收敛"
    Adam 在部分凸问题上不保证收敛；改进版 AMSGrad 通过让二阶矩的估计单调不减补上这一缺口。
    实际训练中它仍是常用的默认优化器，AdaFactor 则用低秩分解压缩二阶矩的内存。

## 例题

!!! example "例 1（动量如何抵消振荡方向）"
    设一维问题上的随机梯度在相邻两步交替取 $+g$ 与 $-g$（$g>0$），取 $\theta=0.9$、$\alpha=1$、$\boldsymbol{w}_0=0$。求 $\boldsymbol{w}_1,\boldsymbol{w}_2,\boldsymbol{w}_3$ 与三步的净位移，并与普通 SGD 比较。

??? note "解答"
    按定义 1.1 依次代入：$\boldsymbol{w}_1=0.9\times0-1\times g=-g$，$\boldsymbol{w}_2=0.9(-g)-1\times(-g)=0.1g$，$\boldsymbol{w}_3=0.9(0.1g)-1\times g=-0.91g$。三步的净位移为 $-g+0.1g-0.91g=-1.81g$。

    普通 SGD 的净位移是 $-g+g-g=-g$：两两抵消之后只剩一步的量。动量法的第二步位移只有 $0.1g$，振荡成分被压到十分之一；第三步的方向又回到与第一步相同，位移恢复到 $-0.91g$。这正是「同向累加、反向抵消」的两个侧面，也是定义 1.1 的动量递推在反号梯度下的直接表现。

!!! example "例 2（AdaGrad 的逐分量步长）"
    取 $\alpha=0.1$、$\varepsilon=0$。分量 $1$ 的随机梯度每步都等于 $4$；分量 $2$ 的随机梯度只在第 $10$ 步等于 $4$，其余步为 $0$。求第 $10$ 步更新时两分量的位移，并解释 AdaGrad 为何适合稀疏梯度。

??? note "解答"
    分量 $1$：到第 $10$ 步更新时累积了 $10$ 个梯度，$G=10\times16=160$，$\sqrt{G}=4\sqrt{10}$，位移为 $-\frac{0.1\times4}{4\sqrt{10}}\approx-0.0316$。分量 $2$：前九步梯度为零、第 $10$ 步梯度为 $4$，故 $G=16$，$\sqrt{G}=4$，位移为 $-\frac{0.1\times4}{4}=-0.1$。同样大小的梯度，稀疏分量的位移是稠密分量的 $\sqrt{10}\approx3.2$ 倍。

    一般地，第 $j$ 个分量在第 $k$ 步的位移是 $-\frac{\alpha g_{k,j}}{\sqrt{G_{k,j}}}$，其中 $g_{k,j}$ 与 $G_{k,j}$ 是该分量上的梯度与累积量：分母只累积该分量自己的梯度平方，因此长期为零的特征不会被其他分量的大梯度拖累，一旦出现就接近初始步长尺度。稀疏特征（如自然语言处理的词表）正需要这种行为，而固定步长的 SGD 只能靠全局调小 $\alpha$ 来兼顾两者；这正是定义 3.1 的逐分量累积量带来的效果。

## 习题

1. 设 $\theta_k\equiv\theta\in[0,1)$、$\alpha_k\equiv\alpha$、$\boldsymbol{w}_0=\boldsymbol{0}$，且所有随机梯度恒等于 $\boldsymbol{g}$。求 $\boldsymbol{w}_{k+1}$ 的极限，并解释 $\theta=0.9$ 时「等效记忆长度约 $10$ 步」的含义。
2. 设某分量首步梯度 $g=4$，取 $\alpha=0.1$、$\varepsilon=0$、$\rho=0.9$、$\beta_2=0.999$。分别求 RMSProp、Adam（一阶矩修正、二阶矩不修正）与 Adam（两个矩都修正）在该分量上的首步位移，并说明它们与偏差因子 $\frac{1}{\sqrt{1-\rho}}$、$\frac{1}{\sqrt{1-\beta_2}}$ 的关系。

??? note "习题答案"
    **1.** 由命题 1.1，$\boldsymbol{w}_{k+1}=-\alpha\boldsymbol{g}\sum_{i=0}^{k}\theta^{k-i}=-\alpha\boldsymbol{g}\frac{1-\theta^{k+1}}{1-\theta}\to-\frac{\alpha\boldsymbol{g}}{1-\theta}$；$\theta=0.9$ 时极限为 $-10\alpha\boldsymbol{g}$，且 $\theta^{10}\approx0.35$；权重按几何级数衰减，累计权重为 $\frac{1}{1-\theta}=10$，故有效记忆长度约为 $10$ 步（更早的梯度仍有权重，只是很小）。

    **2.** RMSProp：$v_0=(1-0.9)\times16=1.6$，位移 $-\frac{0.1\times4}{\sqrt{1.6}}\approx-0.316$。Adam（一阶矩修正、二阶矩不修正）：$\hat{m}_0=4$、$v_0=(1-0.999)\times16=0.016$，位移 $-\frac{0.1\times4}{\sqrt{0.016}}\approx-3.16$。两个矩都修正：$\hat{v}_0=16$，位移 $-\frac{0.1\times4}{4}=-0.1$。未修正的分母因子分别是 $\frac{1}{\sqrt{1-\rho}}\approx3.16$ 与 $\frac{1}{\sqrt{1-\beta_2}}\approx31.6$，偏差修正把因子除回 $1$。

## 相关页面

- 概览：[随机优化算法](sgd.md)
- 前置：[随机梯度与采样](sgd-sampling.md)、[凸函数](convex-functions.md)、[梯度下降法](gradient-descent.md)
- 后续：[随机梯度的收敛性](sgd-convergence.md)、[方差缩减与前沿](variance-reduction.md)
- 对照：[梯度类方法与加速](gradient-accelerated.md)
- 栏目索引：[最优化](index.md)
