# 态矢量与表象

量子力学用波函数（wave function）编码量子态，而不是用确定的位置和动量；波函数在不同基下的分量以及不同表象之间的换算，是形式体系的入口。本页把波函数抽象成不依赖具体坐标的态矢量（state vector），建立 Dirac 记号与基展开的规则，并说明表象（representation）变换只是换一组基；坐标表象与动量表象之间的傅里叶变换是这一框架的第一个应用。

!!! tip "前置与后续"
    前置：线性代数中的内积空间与酉矩阵，见[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)；傅里叶变换见[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)。

    后续：[测量与不确定关系](cohen-states-measurement.md)把基展开的模方变成实验读数；[一维定态与能谱](cohen-states-stationary.md)在位置基上展开能量本征函数。

## 1. 波函数与概率幅

经典轨道给出确定的位置与速度；量子力学改用波函数，位置只以概率的形式出现。波函数本身是概率幅而非概率，这正是干涉现象的来源：双缝实验中两条路径的概率幅相加，$\psi=\psi_1+\psi_2$，而概率 $|\psi_1+\psi_2|^2$ 一般不等于 $|\psi_1|^2+|\psi_2|^2$。

!!! abstract "定义 1.1（波函数与概率密度）"
    设一维粒子在时刻 $t$ 的态由复值函数 $\psi(x,t)$ 描述，且 $\psi(\cdot,t)$ 平方可积。在区间 $[x,x+\mathrm{d}x]$ 内找到粒子的概率为

    $$\mathrm{d}P(x,t)=|\psi(x,t)|^{2}\,\mathrm{d}x,$$

    故 $\psi$ 称为**波函数**，$|\psi|^{2}$ 称为**概率密度**（probability density）。物理态要求**归一化**（normalization）：

    $$\int_{-\infty}^{+\infty}|\psi(x,t)|^{2}\,\mathrm{d}x=1,$$

    三维情形把 $\mathrm{d}x$ 换成 $\mathrm{d}^{3}r$。整体相位 $\mathrm{e}^{\mathrm{i}\alpha}$（$\alpha\in\mathbb{R}$）不改变任何概率，故 $\psi$ 与 $\mathrm{e}^{\mathrm{i}\alpha}\psi$ 描述同一物理态。

归一化的含义是总概率为 $1$；只有平方可积的 $\psi$ 才能按上式作概率解释。

波函数仍带着坐标 $x$；把“在哪个基上展开”这一层剥离，剩下的抽象对象就是态矢量。以下用 Dirac 记号写出这个结构，使叠加、内积与换基都不再依赖具体坐标。

## 2. 叠加原理与相对相位

允许的态构成复向量空间，所以可以线性叠加；但概率是模方，叠加后的概率含交叉项，交叉项由相对相位决定。整体相位不改变任何概率，因而没有物理意义。

!!! abstract "定义 2.1（叠加与相对相位）"
    设 $\varphi_1(x,t)$、$\varphi_2(x,t)$ 是两个允许的波函数，$c_1,c_2\in\mathbb{C}$。则 $c_1\varphi_1+c_2\varphi_2$ 也是允许的态，这条规则称为**叠加原理**（superposition principle）。叠加态的模方为

    $$|c_1\varphi_1+c_2\varphi_2|^{2}=|c_1\varphi_1|^{2}+|c_2\varphi_2|^{2}+2\operatorname{Re}\big(c_1^{*}c_2\,\varphi_1^{*}\varphi_2\big),$$

    第三项称为**干涉项**（interference term），只依赖两个系数的**相对相位** $\arg(c_1^{*}c_2)$。

把两个系数同时乘以 $\mathrm{e}^{\mathrm{i}\alpha}$，$c_1^{*}c_2$ 不变，故整体相位不可观测；只改变其中一个系数时相对相位改变，干涉项的符号与大小随之改变，故相对相位可观测。

双缝实验的条纹正是这一项的空间分布；若两束波包在空间上不重叠，交叉项逐点为零，概率才按两项相加。叠加原理作为公设的陈述见[形式体系与态矢量](formalism.md)。

## 3. 态空间与 Dirac 记号

波函数带着坐标 $x$，但态本身不必依附于某个坐标。把 $x$ 这一层剥掉，态变成一个抽象的复矢量，对偶结构则由内积给出。

!!! abstract "定义 3.1（态空间、ket 与 bra）"
    量子系统的**态空间**（state space）是复希尔伯特空间 $\mathcal{H}$，配备内积 $\langle\varphi|\psi\rangle$：它对右变元线性、对左变元反线性，且 $\langle\psi|\varphi\rangle=\langle\varphi|\psi\rangle^{*}$、$\langle\psi|\psi\rangle\ge0$，等号仅当 $|\psi\rangle=0$。$\mathcal{H}$ 中的元素记作 $|\psi\rangle$，称为 **ket**（态矢量）；每个 ket 对应一个 **bra**（左矢）$\langle\psi|$，它是线性泛函 $|\varphi\rangle\mapsto\langle\psi|\varphi\rangle$。范数为 $\||\psi\rangle\|=\sqrt{\langle\psi|\psi\rangle}$，范数为 $1$ 的 ket 称为**归一化**的。

有限维时 ket 是列向量、bra 是行向量，二者的配对就是内积；无限维时仍要区分，因为并非每个线性泛函都由平方可积的 ket 给出。

态空间是复向量空间，因此叠加就是向量的线性组合；相差整体相位的两个 ket 描述同一物理态，这一点已由定义 1.1 对波函数的说明给出。

!!! abstract "定义 3.2（正交归一基与封闭关系）"
    离散集合 $\{|u_n\rangle\}$ 若满足 $\langle u_m|u_n\rangle=\delta_{mn}$，且任意 $|\psi\rangle$ 可写成

    $$|\psi\rangle=\sum_n c_n|u_n\rangle,\qquad c_n=\langle u_n|\psi\rangle,$$

    则称它为一组**正交归一基**（orthonormal basis），$c_n$ 称为 $|\psi\rangle$ 在该基下的**分量**。上述展开等价于**封闭关系**（closure relation）

    $$\sum_n|u_n\rangle\langle u_n|=I,$$

    其中 $I$ 为单位算符（即 $I|\psi\rangle=|\psi\rangle$）。

!!! abstract "命题 3.1（内积与范数的分量表示）"
    设 $\{|u_n\rangle\}$ 是正交归一基，$|\varphi\rangle=\sum_n a_n|u_n\rangle$、$|\psi\rangle=\sum_n b_n|u_n\rangle$，其中 $a_n=\langle u_n|\varphi\rangle$、$b_n=\langle u_n|\psi\rangle$。则

    $$\langle\varphi|\psi\rangle=\sum_n a_n^{*}b_n,\qquad \||\psi\rangle\|^{2}=\sum_n|b_n|^{2}.$$

??? note "证明"
    **要证**：在正交归一基下，内积等于分量对应乘积之和，范数平方等于分量模方之和。

    **已知**：$\{|u_n\rangle\}$ 满足 $\langle u_m|u_n\rangle=\delta_{mn}$ 与封闭关系 $\sum_n|u_n\rangle\langle u_n|=I$；$a_n=\langle u_n|\varphi\rangle$、$b_n=\langle u_n|\psi\rangle$；内积对右变元线性、对左变元反线性。

    **第一步（插入封闭关系）**：在 $\langle\varphi|\psi\rangle$ 中插入 $\sum_n|u_n\rangle\langle u_n|=I$：

    $$\langle\varphi|\psi\rangle=\sum_n\langle\varphi|u_n\rangle\langle u_n|\psi\rangle=\sum_n a_n^{*}b_n.$$

    **第二步（取 $\varphi=\psi$）**：令 $a_n=b_n$，得 $\langle\psi|\psi\rangle=\sum_n b_n^{*}b_n=\sum_n|b_n|^{2}$。

    **结论**：内积与范数都只依赖分量，故可由分量直接计算。$\square$

对归一化态，分量满足 $\sum_n|b_n|^{2}=1$；若基是离散无限的，上式求和需按范数收敛理解。

分量给出态在所选基下的全部信息；坐标只是一个标签，态本身不依赖它。

## 4. 表象与基变换

同一个态可用不同基展开，坐标不同而物理不变。把“选哪组基”明确说出来，就是表象；换基由酉矩阵完成，分量与矩阵元都按同一个酉矩阵变换。

!!! abstract "定义 4.1（表象与矩阵表示）"
    设 $A$ 为态空间上的线性算符，即满足 $A(z_1|\varphi\rangle+z_2|\psi\rangle)=z_1A|\varphi\rangle+z_2A|\psi\rangle$（$z_1,z_2\in\mathbb{C}$）的映射。选定正交归一基 $\{|u_n\rangle\}$ 后，分量 $c_n=\langle u_n|\psi\rangle$ 的全体称为 $|\psi\rangle$ 在该基下的**表象**；矩阵元 $A_{mn}=\langle u_m|A|u_n\rangle$ 的全体称为 $A$ 在该表象下的矩阵表示。

!!! abstract "定理 4.1（基变换由酉矩阵实现）"
    设 $\{|u_i\rangle\}$ 与 $\{|v_k\rangle\}$ 是两组离散正交归一基，定义 $U_{ki}=\langle v_k|u_i\rangle$。则 $U$ 是酉矩阵（$U^{\dagger}U=UU^{\dagger}=I$），且

    $$c'_k=\sum_i U_{ki}c_i,\qquad A'_{kl}=\sum_{i,j}U_{ki}A_{ij}(U^{\dagger})_{jl}=(UAU^{\dagger})_{kl},$$

    其中 $c_i=\langle u_i|\psi\rangle$、$c'_k=\langle v_k|\psi\rangle$、$A_{ij}=\langle u_i|A|u_j\rangle$、$A'_{kl}=\langle v_k|A|v_l\rangle$。

??? note "证明"
    **要证**：$U^{\dagger}U=UU^{\dagger}=I$，且分量按 $c'=Uc$、矩阵按 $A'=UAU^{\dagger}$ 变换。

    **已知**：两组基都正交归一；$U_{ki}=\langle v_k|u_i\rangle$；封闭关系 $\sum_i|u_i\rangle\langle u_i|=I$ 与 $\sum_k|v_k\rangle\langle v_k|=I$；$(U^{\dagger})_{ik}=U_{ki}^{*}$。

    **第一步（验酉性）**：计算 $U^{\dagger}U$ 的矩阵元：

    $$(U^{\dagger}U)_{ij}=\sum_k U_{ki}^{*}U_{kj}=\sum_k\langle u_i|v_k\rangle\langle v_k|u_j\rangle=\langle u_i|u_j\rangle=\delta_{ij},$$

    这里依次用了 $(U^{\dagger})_{ik}=U_{ki}^{*}$、$\langle v_k|u_i\rangle^{*}=\langle u_i|v_k\rangle$、$\{|v_k\rangle\}$ 的封闭关系与 $\{|u_i\rangle\}$ 的正交归一性。用 $\{|u_i\rangle\}$ 的封闭关系同理得 $(UU^{\dagger})_{kl}=\sum_i\langle v_k|u_i\rangle\langle u_i|v_l\rangle=\langle v_k|v_l\rangle=\delta_{kl}$。

    **第二步（分量的变换）**：把 $|\psi\rangle$ 按 $\{|u_i\rangle\}$ 的封闭关系展开，再左乘 $\langle v_k|$：

    $$c'_k=\langle v_k|\psi\rangle=\sum_i\langle v_k|u_i\rangle\langle u_i|\psi\rangle=\sum_i U_{ki}c_i.$$

    **第三步（算符矩阵的变换）**：同样插入两组封闭关系：

    $$A'_{kl}=\langle v_k|A|v_l\rangle=\sum_{i,j}\langle v_k|u_i\rangle\langle u_i|A|u_j\rangle\langle u_j|v_l\rangle=\sum_{i,j}U_{ki}A_{ij}(U^{\dagger})_{jl}=(UAU^{\dagger})_{kl}.$$

    **结论**：两组正交归一基之间的坐标变换由酉矩阵 $U$ 完成，$c'=Uc$，$A'=UAU^{\dagger}$。$\square$

换基本质上是同一个矢量的坐标重写：分量按 $c'=Uc$ 变，矩阵按 $A'=UAU^{\dagger}$ 变。由命题 3.1，范数 $\sum_i|c_i|^2$ 与 $\sum_k|c'_k|^2$ 都等于 $\langle\psi|\psi\rangle$，故换基不改变物理结果。

当 $U$ 为实矩阵时，酉条件退化为正交条件 $U^{\mathsf T}U=I$，基变换就是实坐标的正交转动。

## 5. 坐标表象与动量表象

坐标表象与动量表象是最常用的两组连续基：前者的分量就是通常的波函数，后者的分量是它的傅里叶变换。两组基之间的变换核 $\langle x|p\rangle$ 是连续版本的酉矩阵元。

!!! abstract "定义 5.1（坐标表象与动量表象）"
    记位置算符为 $X$、动量算符为 $P$，它们的本征矢分别满足

    $$X|x\rangle=x|x\rangle,\qquad P|p\rangle=p|p\rangle,$$

    并构成连续正交归一基：

    $$\langle x|x'\rangle=\delta(x-x'),\qquad \langle p|p'\rangle=\delta(p-p').$$

    连续基的封闭关系为 $\int_{-\infty}^{+\infty}|x\rangle\langle x|\,\mathrm{d}x=I$ 与 $\int_{-\infty}^{+\infty}|p\rangle\langle p|\,\mathrm{d}p=I$。坐标表象的分量是 $\psi(x)=\langle x|\psi\rangle$，动量表象的分量是 $\tilde{\psi}(p)=\langle p|\psi\rangle$，二者由

    $$\tilde{\psi}(p)=\frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{+\infty}\mathrm{e}^{-\mathrm{i}px/\hbar}\psi(x)\,\mathrm{d}x$$

    联系，逆变换把核换成 $\mathrm{e}^{+\mathrm{i}px/\hbar}$、系数仍为 $(2\pi\hbar)^{-1/2}$。

严格说，$\{|x\rangle\}$、$\{|p\rangle\}$ 的 $\delta$ 归一化本征矢不可归一化，不属于希尔伯特空间；它们是用来展开平方可积态的广义本征矢，物理态仍由 $\psi$、$\tilde{\psi}$ 描述。

变换核 $\langle x|p\rangle=(2\pi\hbar)^{-1/2}\mathrm{e}^{\mathrm{i}px/\hbar}$ 把定理 4.1 的酉矩阵元推广到连续基。

!!! abstract "命题 5.1（动量表象保持范数）"
    设 $\psi(x)=\langle x|\psi\rangle$、$\tilde{\psi}(p)=\langle p|\psi\rangle$ 由定义 5.1 的傅里叶变换联系，且 $|\psi\rangle$ 归一化。则

    $$\int_{-\infty}^{+\infty}|\tilde{\psi}(p)|^{2}\,\mathrm{d}p=\int_{-\infty}^{+\infty}|\psi(x)|^{2}\,\mathrm{d}x=1.$$

??? note "证明"
    **要证**：坐标表象与动量表象给出的范数相等，且都等于 $1$。

    **已知**：$\psi(x)=\langle x|\psi\rangle$、$\tilde{\psi}(p)=\langle p|\psi\rangle$；连续基的封闭关系 $\int_{-\infty}^{+\infty}|x\rangle\langle x|\,\mathrm{d}x=I$、$\int_{-\infty}^{+\infty}|p\rangle\langle p|\,\mathrm{d}p=I$；$\langle\psi|\psi\rangle=1$。

    **第一步（插入动量基）**：由 $\tilde{\psi}(p)=\langle p|\psi\rangle$ 与 $|\psi\rangle$ 归一化，

    $$\int_{-\infty}^{+\infty}|\tilde{\psi}(p)|^{2}\,\mathrm{d}p=\int_{-\infty}^{+\infty}\langle\psi|p\rangle\langle p|\psi\rangle\,\mathrm{d}p=\langle\psi|\Big(\int_{-\infty}^{+\infty}|p\rangle\langle p|\,\mathrm{d}p\Big)|\psi\rangle=1.$$

    **第二步（插入位置基）**：同理

    $$\int_{-\infty}^{+\infty}|\psi(x)|^{2}\,\mathrm{d}x=\int_{-\infty}^{+\infty}\langle\psi|x\rangle\langle x|\psi\rangle\,\mathrm{d}x=\langle\psi|\Big(\int_{-\infty}^{+\infty}|x\rangle\langle x|\,\mathrm{d}x\Big)|\psi\rangle=1.$$

    **结论**：两种表象的模方积分相等，傅里叶变换保持范数。$\square$

这一步只用了连续基的封闭关系与态的归一化；对不可归一化的平面波，两侧积分都发散，必须按 $\delta$ 函数归一化处理。

三维情形把因子 $(2\pi\hbar)^{-1/2}$ 换成 $(2\pi\hbar)^{-3/2}$、$px$ 换成 $\boldsymbol{p}\cdot\boldsymbol{r}$（$\boldsymbol{p}$ 为动量矢量、$\boldsymbol{r}$ 为位置矢量）。

## 例题

!!! example "例 1（同一态在两组基下的分量）"
    二维态空间中 $\{|u_1\rangle,|u_2\rangle\}$ 是正交归一基，另一组基为

    $$|v_1\rangle=\frac{1}{\sqrt{2}}\big(|u_1\rangle+|u_2\rangle\big),\qquad |v_2\rangle=\frac{1}{\sqrt{2}}\big(|u_1\rangle-|u_2\rangle\big).$$

    设 $|\psi\rangle=\cos\theta\,|u_1\rangle+\sin\theta\,|u_2\rangle$（$\theta\in\mathbb{R}$）。(1) 写出变换矩阵 $U_{ki}=\langle v_k|u_i\rangle$ 并验证它是酉矩阵；(2) 求 $|\psi\rangle$ 在 $\{|v_k\rangle\}$ 下的分量；(3) 验证两个分量的模方之和为 $1$。

??? note "解答"
    **(1) 变换矩阵**：由 $U_{ki}=\langle v_k|u_i\rangle$ 逐项读出

    $$U=\frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad U^{\dagger}U=\frac{1}{2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}=I.$$

    矩阵元为实数且矩阵对称，故 $U^{\dagger}=U$；$U$ 是自身的逆，因而是酉矩阵。

    **(2) 分量**：由定理 4.1 的 $c'=Uc$，其中 $c=(\cos\theta,\sin\theta)^{\mathsf{T}}$，得

    $$c'_1=\frac{\cos\theta+\sin\theta}{\sqrt{2}}=\cos\Big(\theta-\frac{\pi}{4}\Big),\qquad c'_2=\frac{\cos\theta-\sin\theta}{\sqrt{2}}=\cos\Big(\theta+\frac{\pi}{4}\Big).$$

    **(3) 范数**：两个分量的模方之和为

    $$\frac{(\cos\theta+\sin\theta)^{2}}{2}+\frac{(\cos\theta-\sin\theta)^{2}}{2}=\frac{2\cos^{2}\theta+2\sin^{2}\theta}{2}=1,$$

    与命题 3.1 的范数公式一致：换基不改变范数。

## 习题

1. 设 $\{|u_n\rangle\}$ 是正交归一基。证明：封闭关系 $\sum_n|u_n\rangle\langle u_n|=I$ 与“任意 $|\psi\rangle$ 可写成 $|\psi\rangle=\sum_n\langle u_n|\psi\rangle|u_n\rangle$”互为等价。

2. 二维态空间中的两组基由角度 $\beta\in\mathbb{R}$ 联系：$|v_1\rangle=\cos\beta\,|u_1\rangle+\sin\beta\,|u_2\rangle$，$|v_2\rangle=-\sin\beta\,|u_1\rangle+\cos\beta\,|u_2\rangle$。求 $U_{ki}=\langle v_k|u_i\rangle$，验证 $U$ 是酉矩阵，并说明为什么 $\sum_k|c'_k|^{2}=\sum_i|c_i|^{2}$。

??? note "习题答案"
    **1.** 设封闭关系成立，把它作用在 $|\psi\rangle$ 上得 $|\psi\rangle=\sum_n|u_n\rangle\langle u_n|\psi\rangle=\sum_n c_n|u_n\rangle$，其中 $c_n=\langle u_n|\psi\rangle$。反之，设任意 $|\psi\rangle$ 都可这样展开，则对任意 $|\varphi\rangle$ 有

    $$\langle\varphi|\psi\rangle=\sum_n\langle\varphi|u_n\rangle\langle u_n|\psi\rangle=\Big\langle\varphi\Big|\Big(\sum_n|u_n\rangle\langle u_n|\Big)\psi\Big\rangle,$$

    这个等式对所有 $|\varphi\rangle,|\psi\rangle$ 成立，故算符 $\sum_n|u_n\rangle\langle u_n|$ 与 $I$ 的矩阵元处处相同，二者相等。

    **2.** 由 $U_{ki}=\langle v_k|u_i\rangle$ 读出

    $$U=\begin{pmatrix}\cos\beta&\sin\beta\\-\sin\beta&\cos\beta\end{pmatrix},\qquad U^{\dagger}U=\begin{pmatrix}\cos^{2}\beta+\sin^{2}\beta&0\\0&\cos^{2}\beta+\sin^{2}\beta\end{pmatrix}=I,$$

    即 $U$ 是正交矩阵，转置即逆。于是 $\sum_k|c'_k|^{2}=\|c'\|^{2}=\|Uc\|^{2}=c^{\dagger}U^{\dagger}Uc=c^{\dagger}c=\sum_i|c_i|^{2}$，这正是命题 3.1 的范数公式。

## 相关页面

- 概览：[态、表象与测量](cohen-states.md)——本页所属的三页总览。
- 平行路线：[形式体系与态矢量](formalism.md)——从态矢量出发的公设式讲法。
- 入门图像：[波粒二象性与不确定关系](../quantum/wave-particle.md)——波函数统计诠释的物理来源。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
