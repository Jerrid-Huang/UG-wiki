# 动量与自适应步长

随机梯度的噪声与病态的 Hessian 让固定步长的 SGD 又慢又晃：梯度在狭长的谷底来回振荡，统一的学习率也无法兼顾变化剧烈与几乎平坦的方向。本页讲两类都不改方差的修法：动量法把历史梯度做指数加权，让方向一致的步骤自动加长、反复变号的成分相互抵消；AdaGrad、RMSProp、Adam 用历史梯度的平方和给出逐分量的步长。

!!! tip "前置与后续"
    前置：SGD 的格式与单样本梯度的无偏性见[随机梯度与采样](sgd-sampling.md)；$L$-光滑、$\mu$-强凸与条件数 $L/\mu$ 见[凸函数](convex-functions.md)与[梯度下降法](gradient-descent.md)。后续：这两类方法能证明什么、不能证明什么，见[随机梯度的收敛性](sgd-convergence.md)；把方差本身消掉的 SAG/SAGA/SVRG 与更省内存的 LION 见[方差缩减与前沿](variance-reduction.md)；确定性情形下的重球法与 Nesterov 加速见[梯度类方法与加速](gradient-accelerated.md)。

## 1. 动量法

当 Hessian 病态时，梯度法会在狭长的谷底来回振荡，SGD 也有同样的问题。动量方法（momentum）让更新方向保留一部分历史信息：连续多步梯度方向相同时步长自动变大，方向反复变号时相互抵消；它相当于把确定性情形下的重球法（heavy ball）搬到随机情形。

!!! abstract "定义 1.1（动量法）"
    给定 $\mu_k\in[0,1)$ 与步长 $\alpha_k>0$，按

    $$\boldsymbol{v}_{k+1}=\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k),\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{v}_{k+1}$$

    迭代，$\boldsymbol{v}_k$ 称为**速度**（velocity），$\mu_k$ 称为**动量系数**（momentum coefficient）。$\mu_k=0$ 时退化为[随机梯度与采样](sgd-sampling.md)中定义 1.2 的 SGD；神经网络训练中常取 $\mu_k=0.9$，含义是迭代点带有较大惯性，每步只在原方向附近做小修正。

!!! abstract "命题 1.1（动量方向的指数加权展开）"
    设 $\mu_k\equiv\mu$ 且 $\boldsymbol{v}_0=\boldsymbol{0}$，则

    $$\boldsymbol{v}_{k+1}=-\sum_{i=0}^{k}\mu^{k-i}\alpha_i\nabla f_{s_i}(\boldsymbol{x}_i),$$

    即当前更新方向是历史随机梯度的指数加权和，权重 $\mu^{k-i}$ 随时间衰减。

??? note "推导"
    **目标**：消去速度的递归，把 $\boldsymbol{v}_{k+1}$ 写成 $\nabla f_{s_0},\dots,\nabla f_{s_k}$ 的显式线性组合。

    **已知**：定义 1.1 的递推 $\boldsymbol{v}_{k+1}=\mu\boldsymbol{v}_k-\alpha_k\boldsymbol{g}_k$（记 $\boldsymbol{g}_i=\nabla f_{s_i}(\boldsymbol{x}_i)$）、$\mu_k\equiv\mu$ 与初值 $\boldsymbol{v}_0=\boldsymbol{0}$。

    **第一步：逐层代入三层，先看出系数规律。** 把 $\boldsymbol{v}_k$ 用 $\boldsymbol{v}_{k-1}$ 表示再代入，重复三次（这一步只做代入，不做化简）：

    $$\boldsymbol{v}_{k+1}=-\alpha_k\boldsymbol{g}_k-\mu\alpha_{k-1}\boldsymbol{g}_{k-1}-\mu^{2}\alpha_{k-2}\boldsymbol{g}_{k-2}-\cdots$$

    第 $j$ 层代进来的项前面累计了 $j$ 个 $\mu$，故 $\boldsymbol{g}_{k-j}$ 的系数是 $\mu^{j}$；换回下标 $i=k-j$，系数就是 $\mu^{k-i}$——这一步只是换指标，不含任何估计。

    **第二步：用归纳法把规律写成等式。** 三层代入只观察到规律，要对 $k$ 归纳才能断言一般情形。$k=0$ 时 $\boldsymbol{v}_1=-\alpha_0\boldsymbol{g}_0=-\sum_{i=0}^{0}\mu^{0-i}\alpha_i\boldsymbol{g}_i$，成立；设 $k$ 时成立，则

    $$\boldsymbol{v}_{k+1}=\mu\boldsymbol{v}_k-\alpha_k\boldsymbol{g}_k=-\sum_{i=0}^{k-1}\mu^{k-i}\alpha_i\boldsymbol{g}_i-\alpha_k\boldsymbol{g}_k=-\sum_{i=0}^{k}\mu^{k-i}\alpha_i\boldsymbol{g}_i,$$

    其中第二个等号是把 $\mu$ 乘进求和号（指数由 $k-1-i$ 变成 $k-i$），第三个等号是把 $\boldsymbol{g}_k$ 一项并入求和（此时 $i=k$，系数 $\mu^{0}=1$）。

    **结论**：$\boldsymbol{v}_{k+1}=-\sum_{i=0}^{k}\mu^{k-i}\alpha_i\nabla f_{s_i}(\boldsymbol{x}_i)$，权重指数衰减；$\mu=0.9$ 时 $\mu^{10}\approx0.35$，第 $k-10$ 步以前的梯度影响已不足三分之一，等效「记忆长度」约 $\frac{1}{1-\mu}=10$ 步。$\square$

## 2. Nesterov 加速

Nesterov 把「先按动量走一步、再在新位置取梯度」写进同一框架。取 $\mu_k=\frac{k-1}{k+2}$，

$$\boldsymbol{y}_{k+1}=\boldsymbol{x}_k+\mu_k(\boldsymbol{x}_k-\boldsymbol{x}_{k-1}),\qquad \boldsymbol{x}_{k+1}=\boldsymbol{y}_{k+1}-\alpha_k\nabla f_{s_k}(\boldsymbol{y}_{k+1})$$

即 Nesterov 加速的随机版本：它与确定性 Nesterov 格式的唯一区别是把全梯度换成了随机梯度。$\mu_k=\frac{k-1}{k+2}$ 随 $k$ 增大趋于 $1$，这是加速方法共有的「动量越来越重」的选择。

!!! abstract "命题 2.1（Nesterov 格式与动量法的等价改写）"
    令 $\boldsymbol{v}_k=\boldsymbol{x}_k-\boldsymbol{x}_{k-1}$，则 Nesterov 随机格式等价于

    $$\boldsymbol{v}_{k+1}=\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k),\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{v}_{k+1}.$$

??? note "推导"
    **目标**：把 Nesterov 格式的两行迭代改写为关于 $\boldsymbol{x}_k$ 与 $\boldsymbol{v}_k$ 的两行迭代，以便与定义 1.1 逐项比较。

    **已知**：Nesterov 随机格式 $\boldsymbol{y}_{k+1}=\boldsymbol{x}_k+\mu_k(\boldsymbol{x}_k-\boldsymbol{x}_{k-1})$、$\boldsymbol{x}_{k+1}=\boldsymbol{y}_{k+1}-\alpha_k\nabla f_{s_k}(\boldsymbol{y}_{k+1})$；以及 $\boldsymbol{v}_k$ 按 $\boldsymbol{v}_k=\boldsymbol{x}_k-\boldsymbol{x}_{k-1}$ 定义。

    **第一步：用 $\boldsymbol{v}_k$ 重写第一行。** 第一行里的 $\boldsymbol{x}_k-\boldsymbol{x}_{k-1}$ 恰是 $\boldsymbol{v}_k$ 的定义，直接换记号得 $\boldsymbol{y}_{k+1}=\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k$；这一步不需要任何假设，只是把未知量从 $\boldsymbol{x}_{k-1}$ 换成 $\boldsymbol{v}_k$。

    **第二步：把 $\boldsymbol{y}_{k+1}$ 代入第二行。** 代换后得到关于 $\boldsymbol{x}_k,\boldsymbol{v}_k$ 的显式表达式：

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k).$$

    **第三步：两边减去 $\boldsymbol{x}_k$，读出 $\boldsymbol{v}_{k+1}$。** 按定义，$k+1$ 处的速度是 $\boldsymbol{v}_{k+1}=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k$，故上式左端减去 $\boldsymbol{x}_k$ 就得到 $\boldsymbol{v}_{k+1}$：

    $$\boldsymbol{v}_{k+1}=\boldsymbol{x}_{k+1}-\boldsymbol{x}_k=\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k).$$

    **结论**：$\boldsymbol{v}_{k+1}=\mu_k\boldsymbol{v}_k-\alpha_k\nabla f_{s_k}(\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k)$、$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k+\boldsymbol{v}_{k+1}$。与定义 1.1 相比，两者只在求梯度的位置上不同：动量法在 $\boldsymbol{x}_k$ 处求，Nesterov 在「先加动量」后的点 $\boldsymbol{x}_k+\mu_k\boldsymbol{v}_k$ 处求，相当于对标准动量做了一步校正。$\square$

## 3. 逐分量自适应步长：AdaGrad

统一的步长无法兼顾所有方向：梯度的某个分量大，说明该方向上函数变化剧烈，应当用小步长；分量小则应大步长。AdaGrad 用历史梯度的平方和给出逐分量的步长，开方与除法都逐分量进行，因此各个坐标互不影响。

!!! abstract "定义 3.1（AdaGrad）"
    记 $\boldsymbol{g}_k=\nabla f_{s_k}(\boldsymbol{x}_k)$，累积向量 $\boldsymbol{G}_k=\sum_{i=1}^{k}\boldsymbol{g}_i\odot\boldsymbol{g}_i$（$\odot$ 为逐分量乘积），按

    $$\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\boldsymbol{G}_k+\varepsilon\mathbf{1}_n}}\odot\boldsymbol{g}_k,\qquad \boldsymbol{G}_{k+1}=\boldsymbol{G}_k+\boldsymbol{g}_{k+1}\odot\boldsymbol{g}_{k+1}$$

    迭代，称为 **AdaGrad**（adaptive gradient）算法。开方与除法都逐分量进行，$\alpha$ 为初始步长，$\varepsilon$ 防止除零，常取 $10^{-8}$ 或 $10^{-6}$。

!!! abstract "命题 3.1（AdaGrad 在常数梯度方向的累计位移）"
    设某个分量上的梯度恒为 $g\ne0$（其他分量不影响它），$\varepsilon=0$，$\boldsymbol{G}_0=\boldsymbol{0}$。则 $K$ 步迭代后该分量的累计位移为 $-\alpha\operatorname{sgn}(g)\sum_{i=1}^{K}\frac{1}{\sqrt{i}}$，其绝对值不超过 $2\alpha\sqrt{K}$，且与 $|g|$ 无关。

??? note "推导"
    **目标**：算出 AdaGrad 在常数梯度方向上 $K$ 步的累计位移，并给出它与 $|g|$ 无关的阶。

    **已知**：定义 3.1 的累积量 $\boldsymbol{G}_k=\sum_{i=1}^{k}\boldsymbol{g}_i\odot\boldsymbol{g}_i$ 与更新 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\boldsymbol{G}_k}}\odot\boldsymbol{g}_k$；取 $\varepsilon=0$、$\boldsymbol{G}_0=\boldsymbol{0}$，所考察的分量上 $g_i\equiv g\ne0$，其余分量与该分量逐元运算互不影响。

    **第一步：算出第 $i$ 步的累积量与分母。** 逐元运算正是 AdaGrad 能「只看自己分量」的原因，所以这一步只对一个坐标做算术：常数梯度使 $\boldsymbol{G}$ 在该分量上是 $i$ 个 $g^{2}$ 之和，即 $G_i=ig^{2}$，故 $\sqrt{G_i}=|g|\sqrt{i}$。

    **第二步：把一步的位移化成与 $|g|$ 无关的形式。** 这一步要说清「梯度大小被约掉」是代数相消而不是近似：

    $$-\frac{\alpha g}{\sqrt{G_i}}=-\frac{\alpha g}{|g|\sqrt{i}}=-\frac{\alpha\operatorname{sgn}(g)}{\sqrt{i}}.$$

    **第三步：累加 $K$ 步并用矩形估计定阶。** 求和得累计位移 $-\alpha\operatorname{sgn}(g)\sum_{i=1}^{K}\frac{1}{\sqrt{i}}$；再由 $i^{-1/2}$ 单调递减（在 $[i-1,i]$ 上 $f(x)\ge f(i)$，故 $f(i)\le\int_{i-1}^{i}f(x)\,dx$）：$\sum_{i=1}^{K}\frac{1}{\sqrt{i}}\le1+\int_1^{K}x^{-1/2}\,dx=2\sqrt{K}-1<2\sqrt{K}$，故累计位移的绝对值不超过 $2\alpha\sqrt{K}$。

    **结论**：该分量的累计位移为 $-\alpha\operatorname{sgn}(g)\sum_{i=1}^{K}\frac{1}{\sqrt{i}}$，量级为 $O(\sqrt{K})$ 且与 $|g|$ 无关；固定步长 SGD 走同样的步数位移是 $O(K)$，而 AdaGrad 的步长按 $1/\sqrt{k}$ 自动收缩。$\square$

AdaGrad 的优点是适合梯度稀疏的情形：很少更新的分量 $G$ 小，步长保持较大，一旦出现就接近初始步长。缺点是 $\boldsymbol{G}_k$ 单调不减，步长单调递减，深度网络训练初期就会把步长压得过小，使训练过早停滞——这正是下面两个算法要修的地方。

## 4. RMSProp 与 Adam

!!! abstract "定义 4.1（RMSProp 与 Adam）"
    设衰减率 $\rho\in(0,1)$。RMSProp 用指数滑动平均代替累加，并取均方根的倒数作逐分量步长修正：

    $$\boldsymbol{M}_k=\rho\boldsymbol{M}_{k-1}+(1-\rho)\boldsymbol{g}_k\odot\boldsymbol{g}_k,\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\boldsymbol{M}_k+\varepsilon\mathbf{1}_n}}\odot\boldsymbol{g}_k,$$

    两个矩均从零初值启动：$\boldsymbol{S}_0=\boldsymbol{M}_0=\boldsymbol{0}$；常取 $\rho=0.9$、$\alpha=10^{-3}$。Adam 同时维护一阶矩与二阶矩，并在更新前做偏差修正：

    $$\boldsymbol{S}_k=\rho_1\boldsymbol{S}_{k-1}+(1-\rho_1)\boldsymbol{g}_k,\qquad \boldsymbol{M}_k=\rho_2\boldsymbol{M}_{k-1}+(1-\rho_2)\boldsymbol{g}_k\odot\boldsymbol{g}_k,$$

    $$\hat{\boldsymbol{S}}_k=\frac{\boldsymbol{S}_k}{1-\rho_1^{k}},\qquad \hat{\boldsymbol{M}}_k=\frac{\boldsymbol{M}_k}{1-\rho_2^{k}},\qquad \boldsymbol{x}_{k+1}=\boldsymbol{x}_k-\frac{\alpha}{\sqrt{\hat{\boldsymbol{M}}_k+\varepsilon\mathbf{1}_n}}\odot\hat{\boldsymbol{S}}_k.$$

!!! abstract "命题 4.1（Adam 偏差修正的作用）"
    设 $\boldsymbol{S}_0=\boldsymbol{0}$（相应地 $\boldsymbol{M}_0=\boldsymbol{0}$）且 $\boldsymbol{g}_i\equiv\boldsymbol{g}$，则 $\boldsymbol{S}_k=(1-\rho_1^{k})\boldsymbol{g}$，从而 $\hat{\boldsymbol{S}}_k=\boldsymbol{g}$。不做修正时第 $k$ 步的一阶矩只有真值的 $(1-\rho_1^{k})$ 倍，$\rho_1=0.9$ 时首步仅为 $0.1\boldsymbol{g}$。

??? note "推导"
    **目标**：验证 $\boldsymbol{S}_k=(1-\rho_1^{k})\boldsymbol{g}$，并说明不修正时首步的偏差有多大。

    **已知**：定义 4.1 的一阶矩递推 $\boldsymbol{S}_k=\rho_1\boldsymbol{S}_{k-1}+(1-\rho_1)\boldsymbol{g}_k$ 与修正 $\hat{\boldsymbol{S}}_k=\boldsymbol{S}_k/(1-\rho_1^{k})$、二阶矩递推 $\boldsymbol{M}_k=\rho_2\boldsymbol{M}_{k-1}+(1-\rho_2)\boldsymbol{g}_k\odot\boldsymbol{g}_k$ 与 $\hat{\boldsymbol{M}}_k=\boldsymbol{M}_k/(1-\rho_2^{k})$；$\rho_1,\rho_2\in(0,1)$；$\boldsymbol{g}_i\equiv\boldsymbol{g}$，且命题给出 $\boldsymbol{S}_0=\boldsymbol{0}$（二阶矩同取 $\boldsymbol{M}_0=\boldsymbol{0}$）。

    **第一步：归纳证明 $\boldsymbol{S}_k=(1-\rho_1^{k})\boldsymbol{g}$。** $k=0$ 时 $\boldsymbol{S}_0=\boldsymbol{0}=(1-\rho_1^{0})\boldsymbol{g}$；设 $\boldsymbol{S}_{k-1}=(1-\rho_1^{k-1})\boldsymbol{g}$，代入递推并把 $\boldsymbol{g}$ 提到括号外：

    $$\boldsymbol{S}_k=\rho_1(1-\rho_1^{k-1})\boldsymbol{g}+(1-\rho_1)\boldsymbol{g}=\big(\rho_1-\rho_1^{k}+1-\rho_1\big)\boldsymbol{g}=(1-\rho_1^{k})\boldsymbol{g}.$$

    **第二步：除以修正因子。** $\rho_1\in(0,1)$ 保证 $1-\rho_1^{k}>0$，故可除：$\hat{\boldsymbol{S}}_k=\frac{(1-\rho_1^{k})\boldsymbol{g}}{1-\rho_1^{k}}=\boldsymbol{g}$，与 $k$ 无关。

    **第三步：同一套计算照搬到二阶矩。** 二阶矩的递推与一阶矩同形，只是把 $\boldsymbol{g}$ 换成 $\boldsymbol{g}\odot\boldsymbol{g}$、把 $\rho_1$ 换成 $\rho_2$，故第一步与第二步的结论逐字迁移：$\boldsymbol{M}_k=(1-\rho_2^{k})\boldsymbol{g}\odot\boldsymbol{g}$、$\hat{\boldsymbol{M}}_k=\boldsymbol{g}\odot\boldsymbol{g}$。

    **第四步：读出首步更新与「不修正」的偏差。** 首步 $k=1$ 时 $\hat{\boldsymbol{S}}_1=\boldsymbol{g}$、$\hat{\boldsymbol{M}}_1=\boldsymbol{g}\odot\boldsymbol{g}$，逐元比值为 $\frac{g_j}{\sqrt{g_j^{2}}}=\operatorname{sgn}(g_j)$，故 $\boldsymbol{x}_1=\boldsymbol{x}_0-\alpha\operatorname{sgn}(\boldsymbol{g})$，与普通 SGD 的步长尺度一致。不修正时首步用的是 $(1-\rho_1)\boldsymbol{g}=0.1\boldsymbol{g}$（$\rho_1=0.9$），一阶矩偏小一个数量级，同时二阶矩取 $0.001\boldsymbol{g}\odot\boldsymbol{g}$（$\rho_2=0.999$），两者相除把补偿过度到 $3.16\alpha$。

    **结论**：$\hat{\boldsymbol{S}}_k=\boldsymbol{g}$、$\hat{\boldsymbol{M}}_k=\boldsymbol{g}\odot\boldsymbol{g}$，偏差修正让常数梯度下的首步更新回到 $\alpha$ 的量级，不再被 $\rho_1,\rho_2$ 压偏。$\square$

Adam 对某些凸问题并不收敛，AMSGrad 通过让二阶矩的估计单调不减补上了收敛保证；实际训练中 Adam 仍是最常用的默认优化器，AdaFactor 则用低秩分解压缩 $\boldsymbol{M}_k$ 的内存。

## 例题

!!! example "例 1.1（动量如何抵消振荡方向）"
    设某个一维问题上的随机梯度在相邻两步交替取 $+g$ 与 $-g$（$g>0$），取 $\mu=0.9$ 且 $\boldsymbol{v}_0=0$。求 $\boldsymbol{v}_1,\boldsymbol{v}_2,\boldsymbol{v}_3$ 与三步的净位移，并与普通 SGD 比较。

??? note "解答"
    按定义 1.1 依次代入，梯度依次取 $+g,-g,+g$：$\boldsymbol{v}_1=0.9\times0-\alpha g=-\alpha g$，$\boldsymbol{v}_2=0.9(-\alpha g)-\alpha(-g)=0.1\alpha g$，$\boldsymbol{v}_3=0.9(0.1\alpha g)-\alpha g=-0.91\alpha g$。三步的净位移为 $-\alpha g+0.1\alpha g-0.91\alpha g=-1.81\alpha g$。

    普通 SGD 的净位移是 $-\alpha g+\alpha g-\alpha g=-\alpha g$：两两抵消之后只剩一步的量。动量法的第二步位移只有 $0.1\alpha g$，振荡成分被压到十分之一；第 $3$ 步的方向又回到与第 $1$ 步相同，位移恢复到 $-0.91\alpha g$，几乎没有被打折。这正是「同向累加、反向抵消」的两个侧面。

!!! example "例 3.1（AdaGrad 的逐分量步长）"
    取 $\alpha=0.1$、$\varepsilon=0$。分量 $1$ 的随机梯度在每一步都等于 $4$；分量 $2$ 的随机梯度只在第 $10$ 步等于 $4$，其余步为 $0$。求第 $10$ 步两分量的位移，并解释 AdaGrad 为何适合稀疏梯度。

??? note "解答"
    分量 $1$：$G_{10,1}=10\times16=160$，$\sqrt{G_{10,1}}=4\sqrt{10}$，位移为 $-\frac{0.1\times4}{4\sqrt{10}}\approx-0.0316$。分量 $2$：$G_{10,2}=16$（前九步梯度为零），$\sqrt{G_{10,2}}=4$，位移为 $-\frac{0.1\times4}{4}=-0.1$。同样是大小为 $4$ 的梯度，稀疏分量的位移是稠密分量的 $\sqrt{10}\approx3.2$ 倍。

    一般地，分量 $j$ 在第 $k$ 步的位移是 $-\frac{\alpha g_{k,j}}{\sqrt{G_{k,j}}}$：分母只累积该分量自己的梯度平方，因此长期为零的特征不会被其他分量的大梯度拖累，一旦出现就接近初始步长 $\alpha$。稀疏特征（如自然语言处理的词表）正需要这种行为，而固定步长的 SGD 只能靠全局调小 $\alpha$ 来兼顾两者。

## 习题

1. 设动量系数 $\mu_k\equiv\mu$、步长 $\alpha_k\equiv\alpha$，且所有随机梯度恒等于 $\boldsymbol{g}$。求 $\boldsymbol{v}_{k+1}$ 的极限，并解释 $\mu=0.9$ 时「等效记忆长度约 $10$ 步」的含义。
2. 某分量在 $10$ 步中只有第 $1$ 步的梯度为 $3$、其余为 $0$，取 $\alpha=1$、$\varepsilon=0$。求该分量的累计位移，并说明 AdaGrad 的步长在后续步骤是否继续衰减。
3. 设某分量在首步的梯度为 $g=4$，$\alpha=0.1$。分别求 RMSProp（$\rho=0.9$）与 Adam（$\rho_2=0.999$，含与不含二阶矩偏差修正）在该分量上的首步位移，并说明为什么修正后二者都等于 $\alpha\operatorname{sgn}(g)$ 的量级。

??? note "习题答案"
    **1.** 由命题 1.1，$\boldsymbol{v}_{k+1}=-\alpha\boldsymbol{g}\sum_{i=0}^{k}\mu^{k-i}=-\alpha\boldsymbol{g}\frac{1-\mu^{k+1}}{1-\mu}\to-\frac{\alpha\boldsymbol{g}}{1-\mu}$；$\mu=0.9$ 时极限为 $-10\alpha\boldsymbol{g}$，且 $\mu^{10}\approx0.35$，故只有最近约 $\frac{1}{1-\mu}=10$ 步的梯度真正参与。

    **2.** 第 $1$ 步 $\boldsymbol{G}$ 在该分量上为 $9$，位移 $=-\frac{1\times3}{\sqrt{9}}=-1$；第 $2$ 步起梯度为 $0$，$\boldsymbol{G}$ 冻结在 $9$，位移为 $0$。累计位移为 $-1$，步长参数 $\frac{\alpha}{\sqrt{G}}=\frac{1}{3}$ 保持不变，不再衰减。

    **3.** RMSProp：$\boldsymbol{M}_1=(1-0.9)g^{2}=1.6$，$\sqrt{\boldsymbol{M}_1}\approx1.265$，位移 $-\frac{0.1\times4}{1.265}\approx-0.316$。Adam 不修正：$\boldsymbol{M}_1=0.001\times16=0.016$，$\sqrt{\boldsymbol{M}_1}\approx0.1265$，位移 $\approx-3.16$；修正后 $\hat{\boldsymbol{M}}_1=16$，位移 $-\frac{0.1\times4}{4}=-0.1=\alpha\operatorname{sgn}(g)$。三个数字相差的是同一个比值 $\frac{1}{\sqrt{1-\rho^{k}}}$ 在 $k=1$ 处的取值：$\rho=0.999$ 时为 $31.6$，$\rho=0.9$ 时为 $3.16$，乘上 $\alpha\operatorname{sgn}(g)$ 就是各自的位移；偏差修正的作用就是把这个比值除回 $1$。

## 相关页面

- 前置：[随机梯度与采样](sgd-sampling.md)（SGD 格式、无偏性与批大小）
- 后续：[随机梯度的收敛性](sgd-convergence.md)（误差分解与学习率调度）
- 后续：[方差缩减与前沿](variance-reduction.md)（SAG/SAGA/SVRG 与 LION）
- 对照：[梯度类方法与加速](gradient-accelerated.md)（确定性的重球法与 Nesterov 加速）
- 同栏目：[随机优化算法](sgd.md)、[最优化](index.md)

