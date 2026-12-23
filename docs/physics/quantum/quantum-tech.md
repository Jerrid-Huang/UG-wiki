# 量子技术：通信、计算与测量

把叠加、测量与纠缠当作信息资源，量子技术得到经典技术无法实现的能力：物理定律保证的密钥分发、未知态的远程传送，以及部分搜索与分解问题的超多项式加速。本页先给出 BB84 与量子隐形传态的协议与正确性分析，再介绍量子门与 Deutsch、Grover、Shor 算法，最后讨论标准量子极限与 Heisenberg 极限。它是量子物理部分的技术收束，前面建立的量子比特、Bell 态、测量假设与纠缠都在这里直接使用。

!!! tip "前置与后续"
    前置：[二能级体系与量子信息](qubit.md) 中的量子比特、Bell 基、不可克隆定理与纠缠，[自旋与泡利矩阵](spin.md) 中的泡利矩阵与测量。
    后续：本页是量子物理部分的收尾，[原子物理](atomic-physics.md) 以综合复习收束全课程。

## 1. 量子密钥分发

一次一密要求双方预先共享与明文等长的随机密钥，公钥密码则把安全性建立在计算困难性上。量子密钥分发（quantum key distribution, QKD）改用物理定律保证安全：对未知量子态的测量会扰动它，窃听者无法既提取信息又不留下痕迹。

!!! abstract "定义 1.1（BB84 协议）"
    Alice 与 Bob 约定两组互为**共轭基**（conjugate basis）的偏振基 $\{|H\rangle,|V\rangle\}$ 与 $\{|+\rangle,|-\rangle\}$，其中 $|\pm\rangle=(|H\rangle\pm|V\rangle)/\sqrt2$，一组基的任一基矢在另一组基上的投影模方均为 $1/2$。约定 $|H\rangle,|+\rangle$ 编码比特 $0$，$|V\rangle,|-\rangle$ 编码比特 $1$。协议步骤：

    1. Alice 对每个比特随机选一组基，制备对应偏振态并发送；
    2. Bob 对收到的光子随机选一组基测量；
    3. 双方经公开信道公布各自所用的基（不公布结果），保留基相同的比特，得到**筛选密钥**；
    4. 抽取一部分筛选比特公开比对以估计误码率；误码率低于阈值时，剩余比特经保密放大成为最终密钥，否则放弃。

    用错基测量时 $|\langle H|\pm\rangle|^2=|\langle V|\pm\rangle|^2=1/2$，结果完全随机，不能提取 Alice 的比特。

!!! abstract "定理 1.1（截获–重发必被察觉）"
    若窃听者 Eve 截获光子、随机选基测量后按结果重发给 Bob，则在双方基相同的筛选比特中，每一比特出现误码的概率为 $1/4$；$N$ 个筛选比特全部未出错的概率为 $(3/4)^N$，随 $N$ 指数衰减。

??? note "证明"
    **要证**：Eve 选对基时不引入误码，选错基时以 $1/2$ 的概率引入误码，故单比特误码率为 $1/4$，且 $N$ 个筛选比特全未出错的概率为 $(3/4)^N$。

    Eve 选对基的概率为 $1/2$，此时测量不改变态，Bob 得到正确结果；选错基的概率为 $1/2$，此时她测得的结果随机，重发的态在 Alice 所用基下以 $1/2$ 的概率与原态不同。

    因此单比特误码率为

    $$P_{\text{err}}=\frac12\cdot0+\frac12\cdot\frac12=\frac14,$$

    不出错的概率为 $3/4$，故 $N$ 个筛选比特均未出错（即 Eve 完全未被察觉）的概率为 $(3/4)^N$。

    **结论**：$N\to\infty$ 时该概率趋于零，截获–重发必然暴露。 $\square$

实际信道有损耗与探测器暗计数，所以安全性判定必须结合设备模型与误码率统计：常用诱骗态（decoy state）估计单光子比例，再用保密放大（privacy amplification）压缩 Eve 可能获得的信息；误码率超过阈值时放弃该批密钥。B92 方案只用两个非正交态，实现更简单但筛选效率更低；E91 方案基于纠缠，安全性可由 Bell 不等式（见[二能级体系与量子信息](qubit.md)）论证。

## 2. 量子通信

隐形传态把未知态从一个粒子转移到另一个粒子，纠缠交换把纠缠在粒子间转移，密集编码则用预共享的纠缠提高经典信息的传输率。三者都不违反不可克隆定理（见[二能级体系与量子信息](qubit.md)），也不能超光速传递信息。

!!! abstract "定义 2.1（量子隐形传态协议）"
    Alice 与 Bob 预先共享一个 Bell 态（1 ebit，即一个纠缠比特）

    $$|\Phi^{+}\rangle_{23}=\frac{|00\rangle+|11\rangle}{\sqrt2},$$

    下标 $2,3$ 分别属于 Alice 与 Bob；约定 $|\Phi^{\pm}\rangle=(|00\rangle\pm|11\rangle)/\sqrt2$、$|\Psi^{\pm}\rangle=(|01\rangle\pm|10\rangle)/\sqrt2$ 为四个 Bell 态，它们构成两比特空间的一组正交完备基，称为 Bell 基。Alice 另有一个待传态 $|\psi\rangle_1=a|0\rangle+b|1\rangle$，$|a|^2+|b|^2=1$。以 $X=\sigma_x$、$Y=\sigma_y$、$Z=\sigma_z$ 记泡利矩阵，$I$ 为单位矩阵。协议分三步：

    1. Alice 对粒子 $1,2$ 做 Bell 基测量；
    2. Alice 把 $2$ 比特测量结果经经典信道告诉 Bob；
    3. Bob 对粒子 $3$ 施加相应的 $I,Z,X,Y$ 之一，恢复 $|\psi\rangle$。

!!! abstract "定理 2.1（隐形传态的正确性）"
    对任意待传态 $|\psi\rangle$，四种 Bell 测量结果等概率出现，Bob 按结果施加 $I,Z,X,Y$ 后都得到 $|\psi\rangle$。

??? note "推导"
    **目标**：把 $|\psi\rangle_1|\Phi^{+}\rangle_{23}$ 按粒子 $1,2$ 的 Bell 基展开，说明每种测量结果都对应粒子 $3$ 上的一个确定态与一个幺正修正。

    三粒子初态按粒子 $1,2$ 的 Bell 基展开为

    $$|\psi\rangle_1|\Phi^{+}\rangle_{23}=\frac12\Big[|\Phi^{+}\rangle_{12}(a|0\rangle+b|1\rangle)_3+|\Phi^{-}\rangle_{12}(a|0\rangle-b|1\rangle)_3+|\Psi^{+}\rangle_{12}(b|0\rangle+a|1\rangle)_3+|\Psi^{-}\rangle_{12}(a|1\rangle-b|0\rangle)_3\Big].$$

    四种测量结果等概率出现。测得 $|\Phi^{+}\rangle_{12}$ 时 Bob 的粒子已是 $a|0\rangle+b|1\rangle$，施加 $I$；测得 $|\Phi^{-}\rangle_{12}$ 时，施加 $Z$ 把相对相位改回来；测得 $|\Psi^{+}\rangle_{12}$ 时粒子处于 $b|0\rangle+a|1\rangle$，施加 $X$；测得 $|\Psi^{-}\rangle_{12}$ 时粒子处于 $a|1\rangle-b|0\rangle$，施加 $Y=\sigma_y$ 后变为 $-i(a|0\rangle+b|1\rangle)$，差一整体相位。

    **结论**：Bob 对相应结果施加 $I,Z,X,Y$ 后恢复 $|\psi\rangle$，且四种结果等概率。 $\square$

传送完成后 Alice 的原态已被破坏，Bob 必须等经典信息到达才能恢复，故不构成克隆也不能超光速传信；整个过程消耗 $1$ ebit 与 $2$ 个经典比特传送 $1$ 个量子比特。实现隐形传态的关键是异地纠缠的建立与 Bell 基测量，前者需要纠缠纯化与量子中继（quantum repeater）。

若两对粒子分别处于 $|\Phi^{+}\rangle_{12}$ 与 $|\Phi^{+}\rangle_{34}$，对粒子 $2,3$ 做 Bell 基测量，则粒子 $1,4$ 会被投影到某个 Bell 态，原本独立的纠缠被**纠缠交换**（entanglement swapping）转移到 $1,4$ 上，这是构建量子中继的基本操作。

**量子密集编码**（dense coding）则利用预共享的 $|\Phi^{+}\rangle$：Alice 对自己的一粒施加 $I,Z,X,Y$ 之一，把整体态变为四个 Bell 态之一，再寄给 Bob，Bob 做 Bell 基测量即可读出 $2$ 个经典比特。没有预共享纠缠时，一个量子比特最多传递一个经典比特（Holevo 界）；密集编码的增益来自事先分配的纠缠。

## 3. 量子计算基础与 Deutsch 算法

量子计算把信息处理写成量子门序列；量子门是可逆的幺正变换，测量是不可逆的读出。Deutsch 算法用一次查询判断二比特函数的整体性质，展示量子并行能做什么、不能做什么。

!!! abstract "定义 3.1（量子门与通用门集）"
    $n$ 个量子比特上的**量子门**（quantum gate）是 $2^n\times2^n$ 的幺正矩阵。记泡利门 $X=\sigma_x$、$Y=\sigma_y$、$Z=\sigma_z$，Hadamard 门 $H=\frac1{\sqrt2}(\sigma_x+\sigma_z)$，受控非门

    $$|x\rangle|y\rangle\xrightarrow{\mathrm{CNOT}}|x\rangle|x\oplus y\rangle,$$

    其中 $\oplus$ 为模 $2$ 加法。单比特门与 CNOT 构成**通用门集**（universal gate set）：任意多比特幺正变换都可用它们以任意精度复合实现。$H|0\rangle=\frac{1}{\sqrt2}(|0\rangle+|1\rangle)$、$H|1\rangle=\frac{1}{\sqrt2}(|0\rangle-|1\rangle)$。

对 $n$ 个比特各作用 $H$ 得

$$H^{\otimes n}|0\rangle^{\otimes n}=\frac{1}{\sqrt{2^n}}\sum_{i=0}^{2^n-1}|i\rangle.$$

再对 $f:\{0,1\}^n\to\{0,1\}$ 作用 $U_f:|x\rangle|y\rangle\to|x\rangle|y\oplus f(x)\rangle$，一次操作就把所有 $f(x)$ 的值写入叠加态，称为**量子并行**（quantum parallelism）。但测量一次只能得到一个 $x$ 的随机结果，不能同时读出全部函数值；算法必须让待求的全局性质以相对相位或振幅形式影响少数可测比特。

!!! abstract "定义 3.2（Deutsch 算法）"
    设 $f:\{0,1\}\to\{0,1\}$，判定 $f$ 是常数（$f(0)=f(1)$）还是平衡（$f(0)\neq f(1)$）。算法只查询一次 $U_f$：

    1. 制备 $|0\rangle|1\rangle$，对两个比特各作用 $H$；
    2. 作用 $U_f$；
    3. 再对第一个比特作用 $H$；
    4. 测量第一个比特：得 $0$ 判为常数，得 $1$ 判为平衡。

!!! abstract "定理 3.1（Deutsch 算法的正确性）"
    对任意 $f:\{0,1\}\to\{0,1\}$，定义 3.2 的算法以概率 $1$ 判定 $f$ 是常数还是平衡。

??? note "推导"
    **目标**：写出 $H$、$U_f$ 与再次 $H$ 作用后的态，说明 $f(0)\oplus f(1)$ 被写入第一个比特的相对相位，因此一次测量即可区分常数与平衡函数。

    制备 $|0\rangle|1\rangle$，两比特各过 $H$ 得 $\frac12(|0\rangle+|1\rangle)(|0\rangle-|1\rangle)$。作用 $U_f$，利用 $|0\oplus f\rangle-|1\oplus f\rangle=(-1)^f(|0\rangle-|1\rangle)$，得

    $$\frac12\left[|0\rangle(-1)^{f(0)}+|1\rangle(-1)^{f(1)}\right](|0\rangle-|1\rangle)=\frac{1}{\sqrt2}(-1)^{f(0)}\left[|0\rangle+(-1)^{f(0)\oplus f(1)}|1\rangle\right]\frac{|0\rangle-|1\rangle}{\sqrt2}.$$

    信息已写入第一个比特的相对相位，这一机制称为**相位回传**（phase kickback）。再对第一个比特作用 $H$：若 $f(0)=f(1)$，括号内为 $|0\rangle+|1\rangle$，测量得 $|0\rangle$；若 $f(0)\neq f(1)$，括号内为 $|0\rangle-|1\rangle$，测量得 $|1\rangle$。

    **结论**：相位回传把 $f(0)\oplus f(1)$ 写入第一个比特，一次测量即可区分常数与平衡函数。 $\square$

作为对照，经典确定性算法需查询 $f(0)$ 与 $f(1)$ 共 $2$ 次；把上述构造推广到 $n$ 比特输入的 Deutsch–Jozsa 问题（$f$ 为常数或恰有一半输入取 $1$）时，经典确定性算法最坏需 $2^{n-1}+1$ 次查询，量子算法仍只需 $1$ 次，论证仍依赖相位回传。

量子计算机还可直接模拟量子体系：局域哈密顿量的演化可用量子计算机高效模拟，超冷原子与超导电路是主要实验平台。

## 4. Grover 搜索算法

在 $N$ 个未排序条目中查找唯一目标，经典平均需 $N/2$ 次查询；Grover 算法用两个反射的复合把目标振幅逐步放大，只需 $\mathcal O(\sqrt N)$ 次查询。它是无结构搜索的标准量子加速。

!!! abstract "定义 4.1（Grover 算法）"
    记目标态为 $|x\rangle$，初态为等权叠加 $|S\rangle=\frac1{\sqrt N}\sum_{i=0}^{N-1}|i\rangle$。定义

    $$U_x=I-2|x\rangle\langle x|,\qquad U_S=2|S\rangle\langle S|-I,$$

    一次 Grover 迭代为 $G=U_SU_x$：$U_x$ 把目标分量变号，$U_S$ 关于 $|S\rangle$ 反射。重复 $k$ 次得到 $G^k|S\rangle$，再测量输出。

!!! abstract "定理 4.1（Grover 迭代的成功概率）"
    记 $|x_\perp\rangle$ 为与 $|x\rangle$ 正交、且在 $|S\rangle$ 与 $|x\rangle$ 张成平面内的单位态，$\sin\theta=1/\sqrt N$。$k$ 次迭代后测得 $|x\rangle$ 的概率为 $\sin^2[(2k+1)\theta]$；取 $k\approx\frac{\pi}{4}\sqrt N$ 可使概率接近 $1$。

??? note "证明"
    **要证**：在 $\{|x\rangle,|x_\perp\rangle\}$ 张成的二维平面内，$U_SU_x$ 是转角 $2\theta$ 的转动，$k$ 次迭代后目标振幅为 $\sin[(2k+1)\theta]$。

    记 $|S\rangle=\sin\theta|x\rangle+\cos\theta|x_\perp\rangle$，其中 $\sin\theta=1/\sqrt N$。在基 $\{|x\rangle,|x_\perp\rangle\}$ 下

    $$U_x=\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad U_S=\begin{pmatrix}-\cos2\theta&\sin2\theta\\\sin2\theta&\cos2\theta\end{pmatrix},$$

    故

    $$U_SU_x=\begin{pmatrix}\cos2\theta&\sin2\theta\\-\sin2\theta&\cos2\theta\end{pmatrix}$$

    是转角 $2\theta$ 的转动。$k$ 次迭代后状态为 $\sin[(2k+1)\theta]|x\rangle+\cos[(2k+1)\theta]|x_\perp\rangle$。令 $(2k+1)\theta\approx\pi/2$，在 $N\gg1$ 时由 $\sin\theta=1/\sqrt N$ 得 $\theta\approx N^{-1/2}$，故 $k\approx\frac\pi4\sqrt N-\frac12\approx\frac\pi4\sqrt N$。

    **结论**：$U_SU_x$ 在二维平面内旋转 $2\theta$，取 $k\approx\frac\pi4\sqrt N$ 时测得目标的概率接近 $1$。 $\square$

每次迭代把目标振幅由 $\sin\theta$ 增至 $\sin[(2k+1)\theta]$，称为**振幅放大**（amplitude amplification）；算法是概率性的，但成功概率可接近 $1$。在查询模型下，任意量子算法至少需要 $\Omega(\sqrt N)$ 次查询，平方加速不能突破；对 $N=2^n$ 的数据库，查询次数为 $\sqrt N=2^{n/2}$，指数减半。

## 5. Shor 算法

RSA 等公钥体系的安全性建立在分解大整数的计算困难性上。Shor 算法把分解化为求模幂序列的周期，再用**量子傅里叶变换**（quantum Fourier transform, QFT）从周期叠加中读出周期，从而在多项式时间内分解大数。

!!! abstract "定义 5.1（Shor 算法）"
    设 $N$ 为奇合数。算法要输出 $N$ 的一个非平凡因子：

    1. 随机取 $1<g<N$，若 $\gcd(g,N)>1$ 则直接输出该因子；
    2. 否则 $g$ 与 $N$ 互质，用量子周期查找求 $F(a)=g^a\bmod N$ 的最小正周期 $r$；
    3. 若 $r$ 为奇数，或 $r$ 为偶数且 $g^{r/2}\equiv\pm1\pmod N$，返回步骤 1 重选 $g$；
    4. 否则输出 $\gcd(g^{r/2}-1,N)$ 与 $\gcd(g^{r/2}+1,N)$。

!!! abstract "定理 5.1（Shor 算法的正确性）"
    设 $N$ 为奇合数、$g$ 与 $N$ 互质，$r$ 为 $F(a)=g^a\bmod N$ 的最小正周期。若 $r$ 为偶数且 $x=g^{r/2}\bmod N$ 满足 $x\not\equiv\pm1\pmod N$，则

    $$\gcd(x-1,N),\qquad\gcd(x+1,N)$$

    是 $N$ 的两个非平凡因子；QFT 周期查找可从第一寄存器的叠加中提取 $r$。

??? note "推导"
    **目标**：由 $g^r\equiv1\pmod N$ 推出 $\gcd(x-1,N)$ 与 $\gcd(x+1,N)$ 给出非平凡因子，并说明 QFT 如何从第一寄存器的叠加中读出 $r$。

    若 $r$ 为偶数，令 $x=g^{r/2}$，则 $x^2=g^r\equiv1\pmod N$，即 $(x-1)(x+1)\equiv0\pmod N$。因 $x\not\equiv\pm1\pmod N$，$N$ 不整除 $x-1$ 也不整除 $x+1$，却整除其乘积，故两个最大公因数都是 $N$ 的非平凡因子（否则会推出 $x\equiv\pm1\pmod N$）。

    求周期部分：取 $q$ 为 $2$ 的幂且 $q>N^2$，制备 $\frac1{\sqrt q}\sum_{a=0}^{q-1}|a\rangle|0\rangle$，用 $U_F|a\rangle|0\rangle=|a\rangle|F(a)\rangle$ 存入函数值并测量第二寄存器。第一寄存器塌缩为等间隔 $r$ 的叠加 $\frac1{\sqrt m}\sum_j|a_0+jr\rangle$，其中 $a_0$ 为某一满足测量结果的起点、$m$ 为该叠加的项数；对其做 QFT，测量结果集中在 $kq/r$（$k$ 为整数）附近，由此解出 $r$。

    **结论**：两个最大公因数给出 $N$ 的非平凡因子，QFT 读数给出周期 $r$。 $\square$

失败情形（$r$ 为奇数或 $x\equiv\pm1$）可通过重选 $g$ 处理；整体门复杂度为 $\mathcal O((\log N)^3)$ 量级，是概率多项式时间算法。例如 $N=21$、$g=11$：序列 $11,16,8,4,2,1$，周期 $r=6$；$x=11^3\bmod21=8$，$\gcd(7,21)=7$、$\gcd(9,21)=3$，得 $21=3\times7$。

QFT 需要大量受控相位门（controlled-phase gate）与足够长的相干时间，容错量子计算机仍是工程目标；经典最好的分解算法（数域筛法，number field sieve）为亚指数复杂度，故 Shor 算法在多项式时间内完成，是超多项式加速。

## 6. 量子精密测量

量子精密测量用原子、光子等量子体系作探针；资源为粒子数 $N$ 时，独立重复测量的误差按 $1/\sqrt N$ 下降，而合适的纠缠态可把误差压到 $1/N$ 量级，压缩态通常只带来常数因子改进。

!!! abstract "定理 6.1（标准量子极限与 Heisenberg 极限）"
    设单次相位读数的标准差为 $\sigma$，相位 $\varphi$ 的估计不确定度记为 $\delta\varphi$。用 $N$ 次独立测量估计同一相位，则 $\delta\varphi\sim\sigma/\sqrt N$，称为**标准量子极限**（standard quantum limit, SQL）；若制备 $N$ 粒子的纠缠态，使相位在集体变量上累积 $N$ 倍而读出噪声仍为 $\sigma$，则 $\delta\varphi\sim\sigma/N$，称为 **Heisenberg 极限**（Heisenberg limit）。

??? note "推导"
    **目标**：对 $N$ 次独立测量取平均得 $\mathrm{Var}(\bar X)=\sigma^2/N$，即 SQL；再用 NOON 态的相位累积说明 Heisenberg 极限。

    设第 $i$ 次读数为 $X_i$，独立同分布、方差为 $\sigma^2$。平均读数 $\bar X=\frac1N\sum_i X_i$ 的方差为

    $$\mathrm{Var}(\bar X)=\frac1{N^2}\sum_{i=1}^N\mathrm{Var}(X_i)=\frac{\sigma^2}{N},$$

    故标准差为 $\sigma/\sqrt N$。要突破 $1/\sqrt N$，必须打破独立性。令 $N$ 个粒子处于两模 NOON 态 $\frac1{\sqrt2}(|N,0\rangle+|0,N\rangle)$，其中 $|N,0\rangle$ 表示 $N$ 个粒子全在模 $1$、模 $2$ 为空。相位差 $\varphi$ 使两分支的相对相位变为 $N\varphi$；若读出这个相对相位的噪声仍为 $\sigma$，则 $\delta(N\varphi)\sim\sigma$，即 $\delta\varphi\sim\sigma/N$。

    **结论**：独立测量的误差按 $\sigma/\sqrt N$ 下降，NOON 态把误差压到 $\sigma/N$。 $\square$

基于光晶格锶原子钟的时间基准，相对不确定度可达 $10^{-18}$ 量级；冷原子干涉仪可做量子加速度计与陀螺仪，用于不依赖卫星导航的自主导航；原子磁力计与金刚石氮–空位（nitrogen-vacancy, NV）色心用于极弱磁场成像；量子重力梯度仪用于地下资源与考古探测。

突破 SQL 的代价是态更脆弱、对损耗更敏感：纠缠态在传输中容易退相干，实际系统常改用压缩态（squeezed state）获得部分增益。灵敏度与鲁棒性的折中，是量子计量走向工程应用的核心问题。

## 例题

!!! example "例 7.1（BB84 的筛选密钥与窃听误码）"
    Alice 依次发送 $|H\rangle,|-\rangle,|+\rangle,|V\rangle,|H\rangle,|-\rangle,|V\rangle,|+\rangle$，对应比特 $0,1,0,1,0,1,1,0$，所用基依次为 $(+,\times,\times,+,+,\times,+,\times)$（$+$ 为 $\{|H\rangle,|V\rangle\}$ 基，$\times$ 为 $\{|+\rangle,|-\rangle\}$ 基）。Bob 依次选用基 $(+,\times,\times,\times,+,+,+,\times)$。求筛选密钥；若 Bob 在第 $5$ 位读到 $|V\rangle$，说明什么？

??? note "解答"
    **解**：逐位比较基，第 $1,2,3,5,7,8$ 位相同，第 $4,6$ 位不同应丢弃。保留的第 $1,2,3,5,7,8$ 位比特为 $0,1,0,0,1,0$，故筛选密钥为 $010010$（共 $6$ 比特）。

    第 $5$ 位 Alice 发 $|H\rangle$（比特 $0$），双方基均为 $+$，正常应测得 $|H\rangle$。Bob 读到 $|V\rangle$ 说明该位误码；由定理 1.1，截获–重发在筛选比特上的误码率为 $1/4$，若统计误码率显著高于信道噪声本底，即可判定存在窃听并放弃该批密钥。

!!! example "例 7.2（SQL 与 Heisenberg 极限的数值比较）"
    用 $N=10^4$ 个粒子估计相位，单次读数标准差 $\sigma=0.1\ \mathrm{rad}$。若粒子彼此独立，SQL 是多少？若改用 $N$ 粒子 NOON 态，Heisenberg 极限是多少？两者相差多少倍？

??? note "解答"
    **解**：由定理 6.1，独立测量时

    $$\delta\varphi_{\mathrm{SQL}}=\frac{\sigma}{\sqrt N}=\frac{0.1\ \mathrm{rad}}{100}=1.0\times10^{-3}\ \mathrm{rad}.$$

    NOON 态把相位累积放大 $N$ 倍，读出噪声仍为 $\sigma$，故

    $$\delta\varphi_{\mathrm{H}}=\frac{\sigma}{N}=\frac{0.1\ \mathrm{rad}}{10^4}=1.0\times10^{-5}\ \mathrm{rad}.$$

    二者之比为 $\sqrt N=100$。量纲上 $\sigma$ 为 $\mathrm{rad}$、$N$ 无量纲，故结果仍为 $\mathrm{rad}$；实际损耗与退相干会把增益拉低。

## 习题

1. Grover 算法在 $N=4$ 时需迭代几次？此时找到目标的概率是多少？
2. BB84 中若 Eve 只截留光子而不重发，Alice 与 Bob 会观察到什么？这与不可克隆定理有什么关系？

??? note "习题答案"
    **1.** $\sin\theta=1/\sqrt4=1/2$，$\theta=30^\circ$。由定理 4.1，$(2k+1)\theta=\pi/2$ 时成功概率为 $1$；取 $k=1$ 得 $(2k+1)\theta=90^\circ$，故需迭代 $1$ 次，成功概率 $\sin^2 90^\circ=1$。

    **2.** Bob 收不到光子，计数率下降；双方会判定信道异常并放弃该批密钥。更根本地，Eve 要由截留的光子既获取信息又精确重发未知态，就必须克隆未知的单份量子态，而不可克隆定理（见[二能级体系与量子信息](qubit.md)）禁止这种精确复制；这正是 QKD 安全性的物理基础。

## 相关页面

- 本区目录：[量子物理](index.md)：本课程 11 个知识点页的入口。
- 先修：[二能级体系与量子信息](qubit.md)：量子比特、Bell 基、不可克隆定理与纠缠；[自旋与泡利矩阵](spin.md)：泡利矩阵与测量。
- 后续：[原子物理](atomic-physics.md)：以「单电子 → 多电子 → 外场 → 分子」综合复习全课程。
- 延伸：[交换对称性与多电子原子](many-electron.md)：多电子原子的交换对称性与壳层填充；[氢原子与角动量](hydrogen.md)：氢原子能级与角动量；[特殊函数](../../math/math-physics/special-functions.md)：球谐函数与角动量理论中的特殊函数。
