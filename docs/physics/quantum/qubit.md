# 二能级体系与量子信息

只有两个线性无关定态的系统是最简单的量子体系，其叠加与测量已经包含量子信息的基本特征。本页把这类系统抽象为量子比特，用 Bloch 球给出态的几何图像，并证明不可克隆定理、引入密度算符、讨论纠缠与 Bell 不等式。这些概念是课程从原子结构走向量子技术的桥梁。

!!! tip "前置与后续"
    前置：[自旋与泡利矩阵](spin.md) 中的泡利矩阵与自旋演化，[物理量的测量与算符](measurement.md) 中的测量假设与期望值。
    后续：[量子技术：通信、计算与测量](quantum-tech.md) 的量子密钥分发、隐形传态与量子算法都以本页的二能级、密度算符和纠缠为基础。

## 1. 二能级体系与 Bloch 球

本节先取正交归一基记任意二能级态，再把归一态矢量映射到单位球面。

### 1.1 二能级体系与量子比特

!!! abstract "定义 1.1（二能级体系与量子比特）"
    若量子体系只有两个线性无关的定态，则可取正交归一基 $|0\rangle,|1\rangle$ 张成其态空间，这类体系称为**二能级体系**（two-level system）。任意归一态矢量可写成

    $$|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,\qquad |\alpha|^2+|\beta|^2=1,$$

    它称为**量子比特**（qubit）。在 $\{|0\rangle,|1\rangle\}$ 基上测量，得到 $0$ 与 $1$ 的概率分别为 $|\alpha|^2$ 与 $|\beta|^2$。

与只能取 $0$ 或 $1$ 的经典比特不同，量子比特由两个连续复振幅刻画，测量会使其投影到所选基的某个态并丢失原有的相对相位信息。整体相位不影响测量统计，但态叠加中的相对相位决定干涉。

### 1.2 Bloch 球

!!! abstract "定义 1.2（Bloch 球与 Bloch 矢量）"
    忽略整体相位后，任意归一态 $|\psi\rangle$ 可写成

    $$|\psi\rangle=\cos\frac{\theta}{2}|0\rangle+\sin\frac{\theta}{2}e^{i\phi}|1\rangle,\qquad 0\le\theta\le\pi,\ 0\le\phi<2\pi.$$

    **Bloch 矢量**（Bloch vector）定义为 $\boldsymbol n=(\langle\sigma_x\rangle,\langle\sigma_y\rangle,\langle\sigma_z\rangle)$，其中 $\sigma_x,\sigma_y,\sigma_z$ 为泡利矩阵，$\boldsymbol\sigma=(\sigma_x,\sigma_y,\sigma_z)$：

    $$\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad \sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\qquad \sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},$$

    $I$ 为二维单位矩阵。态 $|\psi\rangle$ 对应球坐标 $(\theta,\phi)$ 的单位球面上的点，该单位球称为 **Bloch 球**（Bloch sphere），$\boldsymbol n$ 为其位置矢量；下面验证 $|\boldsymbol n|=1$。

??? note "推导"
    **目标**：由定义 1.2 的 $(\theta,\phi)$ 表示算出 $|\psi\rangle\langle\psi|=\frac12(I+\boldsymbol n\cdot\boldsymbol\sigma)$，并验证 $\boldsymbol n=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)$ 满足 $|\boldsymbol n|=1$。

    将 $|\psi\rangle$ 的分量代入 $|\psi\rangle\langle\psi|$，利用半角公式 $\cos^2\frac\theta2=\frac{1+\cos\theta}{2}$、$2\sin\frac\theta2\cos\frac\theta2=\sin\theta$，得

    $$|\psi\rangle\langle\psi|=\frac12\begin{pmatrix}1+\cos\theta&\sin\theta\,e^{-i\phi}\\ \sin\theta\,e^{i\phi}&1-\cos\theta\end{pmatrix}=\frac12(I+\boldsymbol n\cdot\boldsymbol\sigma),$$

    其中 $\boldsymbol n=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)$。由 $\langle\sigma_i\rangle=\langle\psi|\sigma_i|\psi\rangle$ 直接计算，得 $\langle\sigma_x\rangle=\sin\theta\cos\phi$、$\langle\sigma_y\rangle=\sin\theta\sin\phi$、$\langle\sigma_z\rangle=\cos\theta$，与上式一致，故 $|\boldsymbol n|=1$。

    **结论**：归一态矢量对应 Bloch 球面上的点，$|\boldsymbol n|=1$。 $\square$

整体相位不进入 Bloch 矢量，$\theta$ 为极角、$\phi$ 为方位角。

## 2. 不可克隆定理

若窃听者能先复制未知量子态再转发，就能在不干扰原态的情况下获取信息；下面的定理说明这种通用复制不可能。

!!! abstract "定理 2.1（量子不可克隆定理）"
    不存在与待克隆态无关的幺正演化 $U$ 及固定辅助态 $|0\rangle_B$，使任意未知归一态 $|\psi\rangle$ 都满足

    $$U|\psi\rangle_A|0\rangle_B=|\psi\rangle_A|\psi\rangle_B.$$

    即任意未知的单份量子态不能被精确复制。

??? note "证明"
    **要证**：若存在这样的 $U$，则取两个非正交态会由幺正性保内积导出矛盾，因此只能克隆正交态或同一态。

    取两个线性无关的归一态 $|\psi\rangle,|\phi\rangle$，设 $0<|\langle\phi|\psi\rangle|<1$。由定理条件，

    $$U|\psi\rangle|0\rangle=|\psi\rangle|\psi\rangle,\qquad U|\phi\rangle|0\rangle=|\phi\rangle|\phi\rangle.$$

    幺正变换保持内积，对两式取内积，左端为 $\langle\phi|\psi\rangle\langle0|0\rangle=\langle\phi|\psi\rangle$，右端为 $\langle\phi|\psi\rangle^2$，故 $\langle\phi|\psi\rangle=\langle\phi|\psi\rangle^2$，即 $|\langle\phi|\psi\rangle|=0$ 或 $1$，与假设矛盾。

    **结论**：$U$ 至多能克隆一组正交态，不能克隆未知的任意叠加态。 $\square$

由此可知，未知的单份量子态不能像经典信息那样被读取或复制；未知的非正交态也不能被确定性地区分。任何窃听量子信道的行为都必须测量并重发，而重发无法精确复制原态，会留下可观测扰动；量子密钥分发（QKD）的安全性就建立在这一原理上（协议细节见 [量子技术：通信、计算与测量](quantum-tech.md)）。

定理的前提是态未知、只有一份且要求精确克隆；若待克隆态来自已知的正交集、允许非精确克隆，或已有大量同态拷贝可先测出参数再制备，则相应意义下的复制可行。

## 3. 纯态、混合态与密度算符

前两节用单个态矢量描述量子比特；若制备过程本身带有经典不确定性，就需要把量子叠加与经典混合区分开。

!!! abstract "定义 3.1（纯态、混合态与密度算符）"
    若体系确定地处于某个归一态矢量 $|\psi\rangle$，称其为**纯态**（pure state）；若体系以经典概率 $p_i$ 处于 $|\psi_i\rangle$ 之一（$\sum_i p_i=1$）而不知道究竟是哪一个，则称其为**混合态**（mixed state）。统一描述二者的**密度算符**（density operator）定义为

    $$\hat\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|,$$

    纯态对应秩为 $1$ 的投影算符 $\hat\rho=|\psi\rangle\langle\psi|$；$\mathrm{Tr}$ 表示对算符求迹。

!!! abstract "定理 3.1（密度算符的性质）"
    对由定义 3.1 给出的密度算符 $\hat\rho$ 与任意归一态 $|\chi\rangle$：(1) $\hat\rho^\dagger=\hat\rho$；(2) $\langle\chi|\hat\rho|\chi\rangle\ge0$；(3) $\mathrm{Tr}\hat\rho=1$；(4) 任意可观测量 $\hat A$ 的期望值为 $\langle\hat A\rangle=\mathrm{Tr}(\hat\rho\hat A)$；(5) 纯态满足 $\mathrm{Tr}\hat\rho^2=1$，混合态满足 $\mathrm{Tr}\hat\rho^2<1$。

??? note "证明"
    **要证**：逐条验证定义 3.1 给出的 $\hat\rho$ 满足五条性质；其中 (5) 的关键是纯态与混合态的谱结构不同。

    (1)–(3)：$\hat\rho^\dagger=\sum_i p_i|\psi_i\rangle\langle\psi_i|=\hat\rho$；$\langle\chi|\hat\rho|\chi\rangle=\sum_i p_i|\langle\chi|\psi_i\rangle|^2\ge0$；$\mathrm{Tr}\hat\rho=\sum_i p_i=1$。

    (4)：插入完备性关系 $I=\sum_n|n\rangle\langle n|$，得

    $$\langle\hat A\rangle=\sum_i p_i\langle\psi_i|\hat A|\psi_i\rangle=\sum_{i,n}p_i\langle\psi_i|n\rangle\langle n|\hat A|\psi_i\rangle=\sum_n\langle n|\hat\rho\hat A|n\rangle=\mathrm{Tr}(\hat\rho\hat A).$$

    (5)：纯态 $\hat\rho=|\psi\rangle\langle\psi|$ 满足 $\hat\rho^2=\hat\rho$，故 $\mathrm{Tr}\hat\rho^2=1$。混合态可在本征基下对角化为 $\hat\rho=\sum_k\lambda_k|k\rangle\langle k|$，其中 $\lambda_k$ 为本征值，至少两个 $\lambda_k>0$ 且 $\sum_k\lambda_k=1$，于是 $\mathrm{Tr}\hat\rho^2=\sum_k\lambda_k^2<\sum_k\lambda_k=1$。

    **结论**：五条性质成立；$\mathrm{Tr}\hat\rho^2=1$ 当且仅当纯态。 $\square$

!!! abstract "命题 3.1（密度算符的运动方程）"
    若态矢量满足薛定谔方程 $i\hbar\partial_t|\psi\rangle=\hat H|\psi\rangle$，则由定义 3.1 得到的密度算符满足

    $$i\hbar\frac{\partial\hat\rho}{\partial t}=[\hat H,\hat\rho],$$

    其中 $\hat H$ 为哈密顿算符，$[\hat H,\hat\rho]=\hat H\hat\rho-\hat\rho\hat H$。

??? note "推导"
    **目标**：对纯态证明 $i\hbar\partial_t\hat\rho=[\hat H,\hat\rho]$，再由线性性推广到混合态。

    对 $\hat\rho=|\psi\rangle\langle\psi|$ 求导，利用 $i\hbar\partial_t|\psi\rangle=\hat H|\psi\rangle$ 及其厄密共轭 $-i\hbar\partial_t\langle\psi|=\langle\psi|\hat H$，得

    $$i\hbar\frac{\partial\hat\rho}{\partial t}=\hat H|\psi\rangle\langle\psi|-|\psi\rangle\langle\psi|\hat H=[\hat H,\hat\rho].$$

    对 $\hat\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|$ 逐项求和，线性组合仍满足同一方程。

    **结论**：纯态与混合态的密度算符都满足同一线性运动方程。 $\square$

命题 3.1 即 von Neumann 方程；它保持 $\hat\rho$ 的厄密性与迹，因而在描述系综与子系统时比单一态矢量更方便。

对二能级体系，任意密度算符都可写成

$$\hat\rho=\frac12(I+\boldsymbol n\cdot\boldsymbol\sigma),\qquad |\boldsymbol n|\le1,$$

其中 $n_i=\mathrm{Tr}(\hat\rho\sigma_i)$。纯态位于 Bloch 球面，混合态位于球内，最大混合态 $\hat\rho=\frac12I$ 位于球心；密度算符的非对角元描述两基态间的相干性，环境使非对角元衰减时，Bloch 矢量长度缩短。

## 4. 纠缠与 Bell 不等式

两比特体系即使整体处于纯态，也可能无法分解为各自态的直积；这种整体关联不能用任何一方的局域性质单独描述。

!!! abstract "定义 4.1（纠缠态、可分态与 Bell 基）"
    对两比特复合系统（$\otimes$ 表示张量积，$|ij\rangle=|i\rangle_A\otimes|j\rangle_B$），若纯态不能写成 $|\psi\rangle=|\phi\rangle_A\otimes|\chi\rangle_B$，则称为**纠缠态**（entangled state）；若混合态的密度算符不能写成 $\hat\rho=\sum_i p_i\hat\rho_i^A\otimes\hat\rho_i^B$，则称为纠缠态，能写成该形式的称为**可分态**（separable state）。两比特的四个正交归一纠缠态

    $$|\Phi^{\pm}\rangle=\frac{|00\rangle\pm|11\rangle}{\sqrt2},\qquad |\Psi^{\pm}\rangle=\frac{|01\rangle\pm|10\rangle}{\sqrt2}$$

    称为 **Bell 基**（Bell basis），构成两比特空间的一组正交完备基。

对复合系统的子系统 $B$ 求偏迹（partial trace）得约化密度算符（reduced density operator）$\hat\rho_A=\mathrm{Tr}_B\hat\rho_{AB}$。对 $|\Phi^+\rangle$ 有 $\hat\rho_A=\frac12I$：整体是纯态，单看任一方却是最大混合态；此类态称为最大纠缠态。测量一方的结果会确定另一方在对应基下的测量结果，但任一方的局域结果分布都是均匀随机的，不能用来传递信息。常用纠缠熵（entanglement entropy）$S_A=-\mathrm{Tr}(\hat\rho_A\ln\hat\rho_A)$ 定量化纠缠程度；对两比特纯态，可分态有 $S_A=0$，四个 Bell 态有 $S_A=\ln2$。

!!! abstract "定理 4.1（CHSH 不等式）"
    设 Alice 与 Bob 各自独立选择测量方向，测量结果为 $a,a',b,b'\in\{+1,-1\}$。若每个结果在测量前已由局域隐变量确定，则 CHSH 组合

    $$\mathcal S=(a+a')b-(a-a')b'$$

    满足 $|\langle\mathcal S\rangle|\le2$。而在量子力学中，取 Bell 态 $|\Phi^+\rangle$ 与适当测量方向可达 $\langle\mathcal S\rangle=2\sqrt2$，违背该界；这种关联称为**非局域关联**（nonlocal correlation）。

??? note "证明"
    **要证**：局域隐变量下 $|\langle\mathcal S\rangle|\le2$；而 $|\Phi^+\rangle$ 上取 $\hat A=\sigma_x$、$\hat A'=\sigma_z$、$\hat B=(\sigma_x+\sigma_z)/\sqrt2$、$\hat B'=(\sigma_z-\sigma_x)/\sqrt2$ 时 $\langle\mathcal S\rangle=2\sqrt2$。

    **经典界**：固定隐变量赋值 $a,a'\in\{\pm1\}$。若 $a=a'$，则 $a+a'=\pm2$、$a-a'=0$，故 $\mathcal S=\pm2b=\pm2$；若 $a=-a'$，则 $a+a'=0$、$a-a'=\pm2$，故 $\mathcal S=\mp2b'=\pm2$。因此对任意分布取平均都有 $|\langle\mathcal S\rangle|\le2$。

    **量子值**：对 $|\Phi^+\rangle$ 有 $\langle\sigma_x\otimes\sigma_x\rangle=\langle\sigma_z\otimes\sigma_z\rangle=1$、$\langle\sigma_x\otimes\sigma_z\rangle=\langle\sigma_z\otimes\sigma_x\rangle=0$。于是

    $$\langle\hat A\otimes\hat B\rangle=\langle\hat A'\otimes\hat B\rangle=\langle\hat A'\otimes\hat B'\rangle=\frac{1}{\sqrt2},\qquad \langle\hat A\otimes\hat B'\rangle=-\frac{1}{\sqrt2},$$

    代入 $\mathcal S$ 的表达式得 $\langle\mathcal S\rangle=\frac{1}{\sqrt2}+\frac{1}{\sqrt2}-\left(-\frac{1}{\sqrt2}\right)+\frac{1}{\sqrt2}=2\sqrt2\approx2.83>2$。

    **结论**：局域隐变量不能达到该值，CHSH 不等式被量子关联违背。 $\square$

任何量子态都满足 Tsirelson 界 $|\langle\mathcal S\rangle|\le2\sqrt2$，而 $2$ 与 $2\sqrt2$ 的差距来自测量前结果并非同时确定，并不表示存在超光速传递信息；这一违背已在 Aspect 等人的纠缠光子实验中被观测到。

## 5. 量子门与物理平台

Bloch 球上的旋转对应单比特幺正门；把门写成旋转轴与转角，才能比较不同物理平台的操控。

任意 $2\times2$ 厄密矩阵都可展开为 $\hat H=\alpha I+\beta\sigma_x+\gamma\sigma_y+\delta\sigma_z$；去掉常数项 $\alpha I$ 后，二能级体系的哈密顿量等价于一个自旋 $1/2$ 在有效磁场中的能量，演化算符就是绕轴的转动。忽略整体相位，任意单比特门可写成

$$U(\alpha,\boldsymbol m)=\exp\left(-\frac{i\alpha}{2}\boldsymbol\sigma\cdot\boldsymbol m\right)=\cos\frac\alpha2I-i\sin\frac\alpha2\boldsymbol\sigma\cdot\boldsymbol m,$$

其中 $\boldsymbol m$ 为单位矢量，$\alpha$ 为转角。要把初始 $|0\rangle$ 制备成定义 1.2 中的态，可按以下步骤施加旋转：

1. 从 $|0\rangle$ 出发；
2. 绕 $y$ 轴转 $\theta$，得到 $\cos\frac\theta2|0\rangle+\sin\frac\theta2|1\rangle$；
3. 绕 $z$ 轴转 $\phi$，补上相对相位（差一整体相位）。

!!! abstract "定义 5.1（常用单比特门）"
    在 $\{|0\rangle,|1\rangle\}$ 基下定义

    $$X=\sigma_x,\qquad Y=\sigma_y,\qquad Z=\sigma_z,\qquad H=\frac{1}{\sqrt2}(\sigma_x+\sigma_z),\qquad S=|0\rangle\langle0|+i|1\rangle\langle1|.$$

    $X,Y,Z$ 分别对应绕 $x,y,z$ 轴转 $\pi$，$H$ 对应绕 $(1,0,1)/\sqrt2$ 转 $\pi$，$S$ 对应绕 $z$ 轴转 $\pi/2$（均忽略整体相位）。

作为量子比特的物理载体，体系需能制备确定初态、实现任意单比特幺正变换并在一组正交基上测量；自旋、原子能级、光子偏振与超导相位比特都满足这些条件，差别在于相干时间、操控速度与读出保真度。环境耦合使密度算符的非对角元衰减，这一**退相干**（decoherence）过程把纯态变成混合态；因此足够长的相干时间是实现多比特量子信息处理的前提。

## 例题

!!! example "例 6.1（Hadamard 门与旋转实现）"
    Hadamard 门 $H=\frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ 写成泡利矩阵的组合。若用恒定有效哈密顿量在 $\tau=1.0\ \mathrm{ns}$ 内实现它（忽略整体相位），求该哈密顿量的能标，取 $\hbar=1.054571817\times10^{-34}\ \mathrm{J\,s}$。

??? note "解答"
    **解**：由定义 5.1，$H=\frac{1}{\sqrt2}(\sigma_x+\sigma_z)=\boldsymbol\sigma\cdot\boldsymbol m$，其中 $\boldsymbol m=(1,0,1)/\sqrt2$。与 $U(\alpha,\boldsymbol m)$ 比较，取 $\alpha=\pi$ 得 $U(\pi,\boldsymbol m)=-iH$，即演化算符与 $H$ 差整体相位 $-i$，物理等价。于是 $\hat H_{\mathrm{eff}}=E\boldsymbol\sigma\cdot\boldsymbol m$，且 $E=\pi\hbar/(2\tau)$。代入

    $$E=\frac{\pi\hbar}{2\tau}\approx\frac{\pi\times1.054571817\times10^{-34}\ \mathrm{J\,s}}{2\times1.0\times10^{-9}\ \mathrm{s}}\approx1.66\times10^{-25}\ \mathrm{J}\approx1.03\times10^{-6}\ \mathrm{eV}.$$

    量纲检查：$\hbar/\tau$ 的单位为 $\mathrm{J\,s}/\mathrm{s}=\mathrm{J}$；$\hat H_{\mathrm{eff}}$ 的能量本征值为 $\pm E$，其中 $E\approx1.03\ \mu\mathrm{eV}$。

!!! example "例 6.2（区分叠加与混合）"
    记 $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$。判断 $\hat\rho_1=\frac12I$ 与 $\hat\rho_2=\frac12(|+\rangle\langle+|+|-\rangle\langle-|)$ 是否表示同一状态；若是，说明它是纯态还是混合态，并求其 Bloch 矢量。

??? note "解答"
    **解**：在 $\{|+\rangle,|-\rangle\}$ 基下，

    $$\hat\rho_2=\frac12\begin{pmatrix}1&0\\0&1\end{pmatrix}=\frac12I=\hat\rho_1.$$

    故二者是同一密度算符。由定理 3.1，$\mathrm{Tr}\hat\rho_1^2=\frac12<1$，所以它是混合态；其 Bloch 矢量为 $\boldsymbol n=(0,0,0)$，位于 Bloch 球心，是最大混合态。它不携带任何偏振方向的信息，与纯态 $|+\rangle$ 的密度算符 $\frac12(I+\sigma_x)$ 可在测量统计上区分。

## 习题

1. 设 $\hat\rho=p|0\rangle\langle0|+(1-p)|1\rangle\langle1|$，求 $\mathrm{Tr}\hat\rho^2$ 及其 Bloch 矢量，并指出 $p$ 取何值时混合度最大。
2. 对 $|\Phi^+\rangle=\frac1{\sqrt2}(|00\rangle+|11\rangle)$，Alice 沿 $z$ 方向测得 $+1$ 后，Bob 沿 $z$ 方向测量得到什么？若 Bob 改测 $x$ 方向，结果的概率分布如何？为什么这种关联不能用来传递信息？

??? note "习题答案"
    **1.** $\hat\rho$ 在 $\{|0\rangle,|1\rangle\}$ 基下为 $\operatorname{diag}(p,1-p)$，故 $\mathrm{Tr}\hat\rho^2=p^2+(1-p)^2=1-2p(1-p)$，在 $p=1/2$ 时取最小值 $1/2$。写成 $\hat\rho=\frac12[I+(2p-1)\sigma_z]$，得 Bloch 矢量 $\boldsymbol n=(0,0,2p-1)$；$p=1/2$ 时 $\boldsymbol n=0$，即最大混合态。

    **2.** $|\Phi^+\rangle$ 在 $z$ 方向完全关联；Alice 得 $+1$ 后 Bob 必得 $+1$。若 Bob 改测 $x$，由于 $\langle\sigma_z\otimes\sigma_x\rangle=0$，Bob 得 $+1$ 与 $-1$ 的概率各为 $1/2$。Alice 的测量不能改变 Bob 一方的边缘概率分布，也不能以可控方式编码信息，故这种关联不能传递信息。

## 相关页面

- 本区目录：[量子物理](index.md)
- 先修：[自旋与泡利矩阵](spin.md) 中的泡利矩阵与自旋演化，[物理量的测量与算符](measurement.md) 中的测量假设与期望值。
- 后续：[量子技术：通信、计算与测量](quantum-tech.md)：量子密钥分发、隐形传态与量子算法。
- 相关：[交换对称性与多电子原子](many-electron.md)：单态与三重态就是两比特最大纠缠态，可与第 4 节对照。
