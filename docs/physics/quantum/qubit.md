# 二能级体系与量子信息

只有两个能级的量子系统是最简单的量子体系，也是量子比特（qubit）的物理载体：自旋、原子的两个能级、超导电路的两个态都可以映射到同一个二维 Hilbert 空间。本页用 Bloch 球给出二能级态的几何图像，证明不可克隆定理，引入密度算符描述混合态，最后用纠缠与 Bell 不等式说明量子关联为何无法用局域隐变量解释。

!!! tip "前置与后续"
    前置：[自旋与泡利矩阵](spin.md) 中的泡利矩阵与自旋演化，[物理量的测量与算符](measurement.md) 中的测量假设与期望值。后续：[量子技术：通信、计算与测量](quantum-tech.md) 把这些概念用于密钥分发、隐形传态与量子算法；[交换对称性与多电子原子](many-electron.md) 中的单态与三重态就是两比特最大纠缠态。

## 1. 二能级体系与 Bloch 球

### 1.1 二能级体系与量子比特

!!! abstract "定义 1.1（二能级体系与量子比特）"
    只有两个线性无关定态 $|0\rangle,|1\rangle$ 的量子体系称为**二能级体系**（two-level system）。任意态可写成
    
    $$|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,\qquad |\alpha|^{2}+|\beta|^{2}=1,$$
    
    它称为**量子比特**（qubit）。在 $\{|0\rangle,|1\rangle\}$ 基上测量，得 $0$ 与 $1$ 的概率分别为 $|\alpha|^{2}$ 与 $|\beta|^{2}$。

与只能取 $0$ 或 $1$ 的经典比特不同，量子比特由两个连续复参数刻画，可以处于叠加态。任何 $2\times2$ 厄密矩阵都可展开为 $H=AI+B\sigma_x+C\sigma_y+D\sigma_z$，去掉常数项后写作 $E\,\boldsymbol{\sigma}\cdot\boldsymbol{m}$，其中 $E=\sqrt{B^{2}+C^{2}+D^{2}}$、$\boldsymbol{m}=(B,C,D)/E$ 为单位矢量。因此所有二能级体系的哈密顿量在数学上都等价于一个自旋 $1/2$ 在有效磁场中的能量，演化算符就是绕 $\boldsymbol{m}$ 的转动。

量子比特与经典比特的差别不只是取值连续：经典比特可以被随意读取而不改变，量子比特一旦被测量就塌缩到测量基的某个态，原有叠加信息丢失；经典比特可以被复制（如复印文件），量子比特不能（见 §2）。正是这两条差别使得量子信息的处理方式与经典信息根本不同。

作为量子比特的物理载体，需要满足三条基本要求：能制备到确定的初态（如 $|0\rangle$）；能通过幺正变换把任一态变成任一态；能在一组正交基上测量。自旋、原子能级、光子偏振、超导相位比特都满足这些要求，差别在于相干时间与操控速度。

### 1.2 Bloch 球

!!! abstract "定义 1.2（Bloch 球）"
    忽略整体相位后，任意量子比特态可以写成
    
    $$|\psi\rangle=\cos\frac{\theta}{2}|0\rangle+\sin\frac{\theta}{2}e^{i\phi}|1\rangle,\qquad 0\le\theta\le\pi,\ 0\le\phi<2\pi,$$
    
    它以球坐标 $(\theta,\phi)$ 对应单位球面上的点，该球称为 **Bloch 球**（Bloch sphere）。**Bloch 矢量**定义为 $\boldsymbol{n}=(\langle\sigma_x\rangle,\langle\sigma_y\rangle,\langle\sigma_z\rangle)$，满足 $|\boldsymbol{n}|\le1$：纯态位于球面，混合态位于球内，球心 $\boldsymbol{n}=0$ 对应最大混合态。

??? note "推导"
    **目标**：把 $|\psi\rangle=\cos\frac\theta2|0\rangle+\sin\frac\theta2e^{i\phi}|1\rangle$ 代入 $|\psi\rangle\langle\psi|$，算出 $\frac{1}{2}(I+\boldsymbol{\sigma}\cdot\boldsymbol{n})$，从而得到 $\langle\sigma_i\rangle=n_i$ 与 $|\boldsymbol{n}|=1$。
    
    把 $|\psi\rangle$ 的分量代入 $|\psi\rangle\langle\psi|$，利用半角公式 $\cos^{2}\frac{\theta}{2}=\frac{1+\cos\theta}{2}$、$2\sin\frac{\theta}{2}\cos\frac{\theta}{2}=\sin\theta$，得
    
    $$|\psi\rangle\langle\psi|=\frac{1}{2}\begin{pmatrix}1+\cos\theta&\sin\theta\,e^{-i\phi}\\ \sin\theta\,e^{i\phi}&1-\cos\theta\end{pmatrix}=\frac{1}{2}\left(I+\boldsymbol{\sigma}\cdot\boldsymbol{n}\right),$$
    
    其中 $\boldsymbol{n}=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)$。由此 $\langle\sigma_x\rangle=n_x$ 等，故 $|\boldsymbol{n}|=1$；$|\psi\rangle\langle\psi|$ 的行列式为零又给出 $|\boldsymbol{n}|^{2}=1$，两种算法一致。$\square$

Bloch 球把幺正操作变成旋转：任意单比特门 $\exp\left(-\frac{i\alpha}{2}\boldsymbol{\sigma}\cdot\boldsymbol{m}\right)$ 都是绕轴 $\boldsymbol{m}$ 转角度 $\alpha$ 的旋转。例如绕 $x$ 轴转 $\alpha$，初态 $|0\rangle$ 变为 $\cos\frac{\alpha}{2}|0\rangle-i\sin\frac{\alpha}{2}|1\rangle$，当 $\alpha=\pi$ 时两分量交换并附加相位。

常用单比特门都是这一旋转的特例：

$$X=\sigma_x,\qquad Y=\sigma_y,\qquad Z=\sigma_z,\qquad H=\frac{1}{\sqrt{2}}(\sigma_x+\sigma_z),\qquad S=|0\rangle\langle0|+i|1\rangle\langle1|.$$

在 Bloch 球上，$X,Y,Z$ 分别对应绕 $x,y,z$ 轴旋转 $\pi$，$H$ 对应绕 $(1,0,1)/\sqrt{2}$ 旋转 $\pi$，相位门 $S$ 对应绕 $z$ 轴旋转 $\pi/2$。因此“设计量子门”在几何上就是“设计旋转轴与转角”。

## 2. 不可克隆定理

!!! abstract "定理 2.1（量子不可克隆定理）"
    不存在一个与待克隆态无关的幺正演化 $U$，使得对任意未知的归一化态 $|\psi\rangle$ 都有
    
    $$U\left(|\psi\rangle_A|0\rangle_B\right)=|\psi\rangle_A|\psi\rangle_B.$$
    
    即任意未知的单量子态不能被精确复制。

??? note "证明"
    **要证**：若 $U$ 能克隆两个线性无关的态，则幺正性保持内积会导出 $|\langle e|f\rangle|=1/|\langle\psi|\phi\rangle|>1$ 的矛盾，故只能克隆正交态或同一态，叠加态不可克隆。
    
    设 $U$ 能克隆两个线性无关的态 $|\psi\rangle$ 与 $|\phi\rangle$，并带有辅助态 $|e\rangle,|f\rangle$：
    
    $$U|\psi\rangle|0\rangle|0\rangle=|\psi\rangle|\psi\rangle|e\rangle,\qquad U|\phi\rangle|0\rangle|0\rangle=|\phi\rangle|\phi\rangle|f\rangle.$$
    
    幺正变换保持内积。对两式取内积，左端为 $\langle\psi|\phi\rangle$，右端为 $\langle\psi|\phi\rangle^{2}\langle e|f\rangle$，故
    
    $$\langle\psi|\phi\rangle=\langle\psi|\phi\rangle^{2}\langle e|f\rangle.$$
    
    若 $0<|\langle\psi|\phi\rangle|<1$，则要求 $|\langle e|f\rangle|=1/|\langle\psi|\phi\rangle|>1$，与内积模长不超过 $1$ 矛盾。故只能 $\langle\psi|\phi\rangle=0$（正交）或 $|\langle\psi|\phi\rangle|=1$（同一态）。也就是说，能克隆的只是某一组正交态，而它们的叠加态无法被克隆。$\square$

由此立即得到**推论**：未知的非正交量子态不能被准确识别。例如 Alice 发送的光子可能处于 $|H\rangle$，也可能处于 $|+\rangle=(|H\rangle+|V\rangle)/\sqrt{2}$，Bob 无论选哪组正交基测量，总有一个态会以各半的概率投影到两个基矢上，因而无法确定收到的是哪一个。不可克隆定理正是不正交态不可识别、以及量子密钥分发安全性的根源。

不可克隆定理的实用意义在于：任何试图窃听量子信道的行为都必须读取并重发量子态，而重发无法精确复制原态，必然引入可观测的扰动。量子密钥分发的安全性就建立在这一条上（见 [量子技术：通信、计算与测量](quantum-tech.md)）。

与不可克隆定理对偶的是**量子态不可删除定理**：若把整个宇宙视为封闭系统、演化幺正，则任意给定量子态的信息不能被彻底抹去。理由同样是幺正演化保持内积：信息只能从一个载体转移到另一个载体，总可以通过逆演化恢复。这一结论对量子引力的信息守恒讨论有重要意义。

需要注意定理的前提：态是未知的且只有一份。若已知态只可能取有限几种，或允许非精确克隆，则近似的复制是可能的；若拥有无穷多份拷贝，也可以先做量子态层析再复制。

## 3. 叠加态、混合态与密度算符

### 3.1 纯态与混合态

若系统确定地处于某个态矢量 $|\psi\rangle$，称其为**纯态**（pure state）。但很多情况下制备者只以经典概率 $p_i$ 制备 $|\psi_i\rangle$ 中的一个，接收者不知道究竟是哪一个，这种状态称为**混合态**（mixed state）。叠加与混合的区别是物理的：相干叠加保留相位信息，经典混合不保留。

例如 Alice 发送一个光子，情形 (a) 是确定制备 45° 线偏振 $|+\rangle=(|H\rangle+|V\rangle)/\sqrt{2}$；情形 (b) 是以各半概率随机制备 $|H\rangle$ 或 $|V\rangle$。若在检偏器前放一块光轴与水平成 $22.5^{\circ}$ 的半波片，情形 (a) 的光子全部从 $0^{\circ}$ 端口出射，情形 (b) 的光子则在两个端口各有一半概率，两者可以区分。

从密度算符看，纯态与混合态的差别体现在非对角元：相干叠加 $\frac{1}{\sqrt{2}}(|0\rangle+|1\rangle)$ 的密度矩阵含非零的 $\rho_{01}=\frac{1}{2}$，而 $|0\rangle,|1\rangle$ 的等概率混合满足 $\rho_{01}=0$。退相干过程正是非对角元被环境抹去、纯态逐渐变成混合态的过程。

### 3.2 密度算符

!!! abstract "定义 3.1（密度算符）"
    对以概率 $p_i$ 处于 $|\psi_i\rangle$ 的系综，定义**密度算符**（density operator）
    
    $$\hat{\rho}=\sum_i p_i|\psi_i\rangle\langle\psi_i|,\qquad \sum_i p_i=1,$$
    
    它同时包含经典概率 $p_i$ 与量子态 $|\psi_i\rangle$ 的信息。纯态对应 $\hat{\rho}=|\psi\rangle\langle\psi|$，即秩为 $1$ 的投影算符。

!!! abstract "定理 3.1（密度算符的性质）"
    (1) $\hat{\rho}$ 是厄密算符：$\hat{\rho}^{\dagger}=\hat{\rho}$；(2) $\hat{\rho}$ 半正定：$\langle\chi|\hat{\rho}|\chi\rangle\ge0$；(3) $\mathrm{Tr}\,\hat{\rho}=1$；(4) 任意算符的期望值为 $\langle\hat{A}\rangle=\mathrm{Tr}(\hat{\rho}\hat{A})$；(5) 纯态满足 $\mathrm{Tr}\,\hat{\rho}^{2}=1$，混合态满足 $\mathrm{Tr}\,\hat{\rho}^{2}<1$。

??? note "证明"
    **要证**：逐条验证定理 3.1 的五条性质，关键是插入完备性关系得到 $\langle\hat{A}\rangle=\mathrm{Tr}(\hat{\rho}\hat{A})$，并证明 $\mathrm{Tr}\,\hat{\rho}^{2}=1$ 当且仅当纯态。
    
    前三条由定义直接得到，例如 $\langle\chi|\hat{\rho}|\chi\rangle=\sum_ip_i|\langle\chi|\psi_i\rangle|^{2}\ge0$，$\mathrm{Tr}\,\hat{\rho}=\sum_ip_i\mathrm{Tr}|\psi_i\rangle\langle\psi_i|=\sum_ip_i=1$。
    
    对第 (4) 条，插入完备性关系 $I=\sum_n|n\rangle\langle n|$：
    
    $$\langle\hat{A}\rangle=\sum_ip_i\langle\psi_i|\hat{A}|\psi_i\rangle=\sum_{i,n}p_i\langle\psi_i|n\rangle\langle n|\hat{A}|\psi_i\rangle=\sum_n\langle n|\hat{\rho}\hat{A}|n\rangle=\mathrm{Tr}(\hat{\rho}\hat{A}).$$
    
    对第 (5) 条，纯态时 $\hat{\rho}^{2}=\hat{\rho}$，故 $\mathrm{Tr}\,\hat{\rho}^{2}=1$；混合态可对角化为 $\hat{\rho}=\sum_k\lambda_k|k\rangle\langle k|$，至少有两个非零本征值 $\lambda_k\ge0$，由 $\sum_k\lambda_k=1$ 得 $\mathrm{Tr}\,\hat{\rho}^{2}=\sum_k\lambda_k^{2}<1$。$\square$

!!! abstract "命题 3.1（密度算符的运动方程）"
    若 $|\psi\rangle$ 满足薛定谔方程 $i\hbar\partial_t|\psi\rangle=\hat{H}|\psi\rangle$，则系综的密度算符（定义 3.1）满足 **von Neumann 方程**
    
    $$i\hbar\frac{\partial\hat{\rho}}{\partial t}=[\hat{H},\hat{\rho}],$$
    
    其中 $\hat{H}$ 为系统的哈密顿算符，$[\hat{H},\hat{\rho}]=\hat{H}\hat{\rho}-\hat{\rho}\hat{H}$。

??? note "推导"
    **目标**：对纯态 $\hat{\rho}=|\psi\rangle\langle\psi|$ 用薛定谔方程求 $\partial_t\hat{\rho}$，得到 $i\hbar\partial_t\hat{\rho}=[\hat{H},\hat{\rho}]$，再由线性性推广到混合态。
    
    对纯态 $\hat{\rho}=|\psi\rangle\langle\psi|$ 求导，利用薛定谔方程 $i\hbar\partial_t|\psi\rangle=\hat{H}|\psi\rangle$ 及其共轭 $-i\hbar\partial_t\langle\psi|=\langle\psi|\hat{H}$，得
    
    $$i\hbar\frac{\partial\hat{\rho}}{\partial t}=i\hbar\left(\partial_t|\psi\rangle\right)\langle\psi|+i\hbar|\psi\rangle\left(\partial_t\langle\psi|\right)=\hat{H}|\psi\rangle\langle\psi|-|\psi\rangle\langle\psi|\hat{H}=[\hat{H},\hat{\rho}].$$
    
    对混合态 $\hat{\rho}=\sum_ip_i|\psi_i\rangle\langle\psi_i|$ 逐项求和，因方程对 $\hat{\rho}$ 线性，结论同样成立。$\square$

由命题 3.1，密度算符按 **von Neumann 方程** 演化，这在处理耗散与子系统演化时比波函数方便。对二能级体系，$\hat{\rho}=\frac{1}{2}\left(I+\boldsymbol{n}\cdot\boldsymbol{\sigma}\right)$，其中 $|\boldsymbol{n}|\le1$：纯态在 Bloch 球面，最大混合态 $\hat{\rho}=\frac{1}{2}I$ 在球心。

常用 **von Neumann 熵** $S=-\mathrm{Tr}(\hat{\rho}\ln\hat{\rho})$ 度量混合程度：纯态 $S=0$，最大混合态 $S=\ln2$。它与 $\mathrm{Tr}\,\hat{\rho}^{2}$ 一样只依赖密度算符的本征值，因此对基的选择不变。

## 4. 纠缠与 Bell 不等式

### 4.1 纠缠态

!!! abstract "定义 4.1（纠缠态与 Bell 基）"
    复合系统的纯态若不能写成子系统态的直积 $|\psi\rangle=|\phi\rangle_A\otimes|\varphi\rangle_B$，则称为**纠缠态**（entangled state）。对混合态，不能写成 $\hat{\rho}=\sum_ip_i\,\hat{\rho}_i^{A}\otimes\hat{\rho}_i^{B}$ 的态为纠缠态，能写成的称为**可分态**（separable state）。两比特的四个最大纠缠态
    
    $$|\Phi^{\pm}\rangle=\frac{|00\rangle\pm|11\rangle}{\sqrt{2}},\qquad |\Psi^{\pm}\rangle=\frac{|01\rangle\pm|10\rangle}{\sqrt{2}}$$
    
    称为 **Bell 基**（Bell basis），构成两比特空间的一组正交完备基。

对复合系统的一个子系统求偏迹可得到**约化密度算符** $\hat{\rho}_A=\mathrm{Tr}_B\,\hat{\rho}_{AB}$。对最大纠缠态 $|\Phi^{+}\rangle$，$\hat{\rho}_A=\frac{1}{2}I$，即单看任何一方都是最大混合态，尽管整体是纯态。这种“整体纯、局部混”的现象是纠缠的判据之一，也说明纠缠不能用任何一方的局域性质描述。

对两比特纯态，纠缠程度可以用**纠缠熵** $S_A=-\mathrm{Tr}(\hat{\rho}_A\ln\hat{\rho}_A)$ 定量刻画：四个 Bell 态都有 $S_A=\ln2$（最大纠缠），可分态有 $S_A=0$，中间的态介于两者之间。

纠缠的典型表现是强关联：对 $|\Phi^{+}\rangle$，若双方都沿 $z$ 方向测量，结果必为 $\{00\}$ 或 $\{11\}$；若都改测 $\pm45^{\circ}$ 方向，结果同样完全关联。测量一方会使另一方瞬时“塌缩”，但由于测量结果本身是随机的，无法用来传递信息，因此不违背信号不超光速。

多体纠缠可以提供更直接的判据。三比特 GHZ 态

$$|\mathrm{GHZ}\rangle=\frac{1}{\sqrt{2}}\left(|000\rangle+|111\rangle\right)$$

对 $|\mathrm{GHZ}\rangle$ 有 $\langle\sigma_x\otimes\sigma_y\otimes\sigma_y\rangle=\langle\sigma_y\otimes\sigma_x\otimes\sigma_y\rangle=\langle\sigma_y\otimes\sigma_y\otimes\sigma_x\rangle=-1$，而 $\langle\sigma_x\otimes\sigma_x\otimes\sigma_x\rangle=1$。若每个粒子沿各方向的测量值在测量前就已确定，把前三个等式的本征值相乘会得到 $\sigma_x\sigma_x\sigma_x=-1$，与第四个等式（$+1$）直接矛盾。只用一个 GHZ 态、一次测量就能排除局域隐变量，比两体情形更简洁。

### 4.2 Bell 不等式

!!! abstract "定理 4.1（CHSH 不等式）"
    设 Alice 与 Bob 各自独立选择测量方向并得到结果 $a,a',b,b'\in\{+1,-1\}$。若存在局域隐变量，使得每个测量结果在测量前就已确定，则
    
    $$S=(a+a')b-(a-a')b',\qquad |\langle S\rangle|\le2.$$
    
    而量子力学中，对 $|\Phi^{+}\rangle$ 选取适当方向可使 $\langle S\rangle=2\sqrt{2}>2$。这一违背已在实验上被证实，称为**非局域关联**（nonlocal correlation）。

??? note "证明（经典界）"
    **要证**：对任意隐变量赋值 $a,a'\in\{\pm1\}$ 都有 $S=\pm2$，故对任意分布平均后 $|\langle S\rangle|\le2$。
    
    由于 $a,a'\in\{\pm1\}$：若 $a=a'$，则 $a+a'=\pm2$、$a-a'=0$，于是 $S=\pm2b=\pm2$；若 $a=-a'$，则 $a+a'=0$、$a-a'=\pm2$，于是 $S=\mp2b'=\pm2$。两种情况都有 $S=\pm2$，故对任何隐变量分布平均后 $|\langle S\rangle|\le2$。$\square$

??? note "推导（量子值）"
    **目标**：取 $|\Phi^{+}\rangle$ 与题设方向的测量算符，算出 $\langle S\rangle=\frac{1}{\sqrt{2}}+\frac{1}{\sqrt{2}}-\left(-\frac{1}{\sqrt{2}}\right)+\frac{1}{\sqrt{2}}=2\sqrt{2}>2$，即量子力学违背 CHSH 不等式。
    
    取 $|\Phi^{+}\rangle$，测量算符为 $\hat{A}=\sigma_x$、$\hat{A}'=\sigma_z$、$\hat{B}=(\sigma_x+\sigma_z)/\sqrt{2}$、$\hat{B}'=(\sigma_z-\sigma_x)/\sqrt{2}$。对 $|\Phi^{+}\rangle$ 有 $\langle\sigma_x\otimes\sigma_x\rangle=\langle\sigma_z\otimes\sigma_z\rangle=1$，而 $\langle\sigma_x\otimes\sigma_z\rangle=\langle\sigma_z\otimes\sigma_x\rangle=0$。
    
    于是 $\langle\hat{A}\otimes\hat{B}\rangle=\langle\hat{A}'\otimes\hat{B}\rangle=\langle\hat{A}'\otimes\hat{B}'\rangle=1/\sqrt{2}$，$\langle\hat{A}\otimes\hat{B}'\rangle=-1/\sqrt{2}$，代入得
    
    $$\langle S\rangle=\frac{1}{\sqrt{2}}+\frac{1}{\sqrt{2}}-\left(-\frac{1}{\sqrt{2}}\right)+\frac{1}{\sqrt{2}}=2\sqrt{2}\approx2.83>2.$$
    
    量子力学因此违背 CHSH 不等式。$\square$

Bell 1964 年的原始版本更简单：让双方在 $xz$ 平面内取三个相隔 $120^{\circ}$ 的方向测量，对单态有 $P_{\text{same}}(1,2)+P_{\text{same}}(1,3)+P_{\text{same}}(2,3)\ge1$ 的隐变量界，而量子力学给出 $3/4<1$，同样被违背。CHSH 形式便于实验实现，因此成为检验的标准形式。

量子力学的最大值并非无限：由 Tsirelson 界，任何量子态都满足 $|\langle S\rangle|\le2\sqrt{2}$，而 $2\sqrt{2}$ 恰是上面 $|\Phi^{+}\rangle$ 达到的值。因此“量子违背经典界”与“量子不违背相对论”可以同时成立，$2$ 与 $2\sqrt{2}$ 之间的窗口正是量子关联的领地。

1982 年 Aspect 等人的实验首次明确观测到这种违背，2022 年 Nobel 物理学奖授予 Aspect、Clauser 与 Zeilinger，以表彰对纠缠光子实验与 Bell 不等式检验的贡献。Bell 不等式之所以被违背，根本原因在于它假设了“测量前结果已确定”，而量子力学对不相容可观测量不保证这一点。

## 例题

!!! example "例 1（Hadamard 门的泡利分解）"
    单比特 Hadamard 门 $H=\frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ 写成泡利矩阵的组合，并求能生成它的有效哈密顿量。

??? note "解答"
    直接分解得 $H=\frac{1}{\sqrt{2}}(\sigma_z+\sigma_x)=\frac{1}{\sqrt{2}}\boldsymbol{\sigma}\cdot(1,0,1)$。由 $\exp\left(-\frac{i\alpha}{2}\boldsymbol{\sigma}\cdot\boldsymbol{m}\right)=\cos\frac{\alpha}{2}I-i\sin\frac{\alpha}{2}\boldsymbol{\sigma}\cdot\boldsymbol{m}$，取 $\alpha=\pi$、$\boldsymbol{m}=(1,0,1)/\sqrt{2}$ 得 $\cos\frac{\pi}{2}I-i\sin\frac{\pi}{2}\boldsymbol{\sigma}\cdot\boldsymbol{m}=-iH$，与 $H$ 只差整体相位。故只要在时间 $t$ 内施加有效哈密顿量 $\hat{H}_{\mathrm{eff}}=\frac{\pi\hbar}{2t}\,\frac{\sigma_x+\sigma_z}{\sqrt{2}}$，演化算符 $\exp(-i\hat{H}_{\mathrm{eff}}t/\hbar)=-iH$ 就实现 Hadamard 门。$\square$

!!! example "例 2（区分叠加与混合）"
    证明 $\hat{\rho}_1=\frac{1}{2}I$ 与 $\hat{\rho}_2=\frac{1}{2}(|+\rangle\langle+|+|-\rangle\langle-|)$ 是同一个密度算符，并说明它对应自然光而不是某个偏振纯态。

??? note "解答"
    在 $\{|+\rangle,|-\rangle\}$ 基下 $\hat{\rho}_2=\frac{1}{2}\begin{pmatrix}1&0\\0&1\end{pmatrix}=\frac{1}{2}I$。对任意正交基 $\{|u\rangle,|v\rangle\}$，等概率混合都得 $\frac{1}{2}I$，故分解方式不唯一，也说明该态不含任何偏振方向的信息。
    
    由定理 3.1 的判据 $\mathrm{Tr}\,\hat{\rho}^{2}=\frac{1}{2}<1$，它是混合态；Bloch 矢量 $\boldsymbol{n}=0$ 位于球心。自然光正是这种最大混合态，而 45° 线偏振的纯态 $|+\rangle$ 的密度算符为 $\frac{1}{2}(I+\sigma_x)$，两者在测量统计上可被半波片实验区分。$\square$

!!! example "例 3（$|\Psi^{-}\rangle$ 上的自旋关联）"
    对 $|\Psi^{-}\rangle=\frac{1}{\sqrt{2}}(|01\rangle-|10\rangle)$，求 $\langle\sigma_x\otimes\sigma_x\rangle$、$\langle\sigma_y\otimes\sigma_y\rangle$、$\langle\sigma_z\otimes\sigma_z\rangle$。

??? note "解答"
    直接用 $\sigma_z|0\rangle=|0\rangle$、$\sigma_z|1\rangle=-|1\rangle$：$\sigma_z\otimes\sigma_z|01\rangle=-|01\rangle$，$\sigma_z\otimes\sigma_z|10\rangle=-|10\rangle$，故 $\langle\sigma_z\otimes\sigma_z\rangle=-1$。
    
    对 $\sigma_x$：$\sigma_x|0\rangle=|1\rangle$、$\sigma_x|1\rangle=|0\rangle$，故 $\sigma_x\otimes\sigma_x|01\rangle=|10\rangle$、$\sigma_x\otimes\sigma_x|10\rangle=|01\rangle$，交叉项给出 $\langle\sigma_x\otimes\sigma_x\rangle=-1$。同理由 $\sigma_y|0\rangle=i|1\rangle$、$\sigma_y|1\rangle=-i|0\rangle$ 得 $\sigma_y\otimes\sigma_y|01\rangle=|10\rangle$、$\sigma_y\otimes\sigma_y|10\rangle=|01\rangle$，于是 $\sigma_y\otimes\sigma_y|\Psi^{-}\rangle=-|\Psi^{-}\rangle$，同样得 $\langle\sigma_y\otimes\sigma_y\rangle=-1$。三个关联都等于 $-1$，这是单态在各方向上都反关联的体现。$\square$

## 习题

1. 证明 Bloch 球上纯态的 $|\boldsymbol{n}|=1$，并用 $\mathrm{Tr}\,\hat{\rho}^{2}$ 说明混合态必在球内。
2. 用不可克隆定理论证：未知的非正交态 $|0\rangle$ 与 $(|0\rangle+|1\rangle)/\sqrt{2}$ 不能被确定性地区分。
3. 设 $\hat{\rho}=p|0\rangle\langle0|+(1-p)|1\rangle\langle1|$，求 $\mathrm{Tr}\,\hat{\rho}^{2}$，并指出 $p$ 取何值时混合度最大。
4. 对 $|\Phi^{+}\rangle$，若 Alice 测 $\sigma_z$ 得 $+1$，Bob 测得 $\sigma_z$ 的结果是什么？若 Bob 改测 $\sigma_x$，结果是否确定？

??? note "习题答案"
    **1.** 由定义 1.2 的推导，$|\psi\rangle\langle\psi|=\frac{1}{2}(I+\boldsymbol{n}\cdot\boldsymbol{\sigma})$ 且行列式为零，故 $|\boldsymbol{n}|^{2}=1$。混合态写成 $\hat{\rho}=\sum_ip_i|\psi_i\rangle\langle\psi_i|$ 后 $\mathrm{Tr}\,\hat{\rho}^{2}=\sum_{ij}p_ip_j|\langle\psi_i|\psi_j\rangle|^{2}\le\sum_{ij}p_ip_j=1$，等号仅当只有一个 $p_i$ 非零时成立，故混合态 $|\boldsymbol{n}|<1$。
    
    **2.** 若存在确定性区分方案，则对每个态都能给出唯一标签，等价于把两个非正交态分别克隆到正交的标签态上，与定理 2.1 矛盾。实际测量只能以一定概率成功，失败时无法判断。
    
    **3.** $\hat{\rho}$ 在 $\{|0\rangle,|1\rangle\}$ 基下对角，$\mathrm{Tr}\,\hat{\rho}^{2}=p^{2}+(1-p)^{2}=1-2p(1-p)$。当 $p=1/2$ 时取最小值 $1/2$，即最大混合态 $\frac{1}{2}I$。
    
    **4.** $|\Phi^{+}\rangle$ 中 $\sigma_z$ 完全关联，Alice 得 $+1$ 则 Bob 必得 $+1$。若 Bob 改测 $\sigma_x$，由于 $\langle\sigma_z\otimes\sigma_x\rangle=0$，Bob 的结果完全随机，两个结果各占一半。

## 相关页面

- 先修：[自旋与泡利矩阵](spin.md)、[物理量的测量与算符](measurement.md)
- 后续：[量子技术：通信、计算与测量](quantum-tech.md)
- 相关：[交换对称性与多电子原子](many-electron.md) 中的单态与三重态

## 教材出处

教材：*量子物理*（讲义 2025 修订版），第 6 章“量子比特与密度矩阵”与第 7 章 §7.2，PDF p.180–215。
