# 态矢量与表象

量子力学不追问「粒子此刻在哪」，而是给出一个态矢量：它在某个正交归一基上的分量就是波函数，分量的模方给出测量结果的概率。本页把波函数抽象成 ket，说明基展开与封闭关系怎样组织这些分量、基变换为什么只是换一组坐标，最后写出坐标表象与动量表象之间的傅里叶变换。

!!! tip "前置与后续"
    前置：线性代数中的内积空间与酉矩阵，见[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)；傅里叶变换见[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)。

    后续：[测量与不确定关系](cohen-states-measurement.md)把算符的本征值变成实验读数；[一维定态与能谱](cohen-states-stationary.md)在位置基上展开能量的本征函数。

## 1. 波函数与概率密度

经典力学用轨道 $\boldsymbol{r}(t)$ 描述粒子，量子力学改用波函数：位置不再是确定的，而是以概率密度的形式出现。波函数是概率幅而非概率，这正是干涉现象的来源——双缝实验中两条路径的幅相加，$\psi=\psi_1+\psi_2$，而概率 $|\psi_1+\psi_2|^2$ 一般不等于 $|\psi_1|^2+|\psi_2|^2$。

!!! abstract "定义 1.1（波函数与概率密度）"
    设一维粒子在时刻 $t$ 的状态由复值函数 $\psi(x,t)$ 描述，且 $\psi(\cdot,t)$ 平方可积。在区间 $[x,x+\mathrm{d}x]$ 内找到粒子的概率为

    $$\mathrm{d}P(x,t)=|\psi(x,t)|^{2}\,\mathrm{d}x,$$

    故 $\psi$ 称为**波函数**（wave function），$|\psi|^{2}$ 称为**概率密度**。物理态要求**归一化**：

    $$\int_{-\infty}^{+\infty}|\psi(x,t)|^{2}\,\mathrm{d}x=1,$$

    三维情形把 $\mathrm{d}x$ 换成 $\mathrm{d}^{3}r$。整体相位 $\mathrm{e}^{\mathrm{i}\alpha}$（$\alpha\in\mathbb{R}$）不改变任何概率，故 $\psi$ 与 $\mathrm{e}^{\mathrm{i}\alpha}\psi$ 描述同一物理态。

波函数可以看作一个抽象矢量在“位置基”上的坐标。把坐标这一层剥掉，剩下的就是态矢量；第 3 节把它写成 ket。这样做的收益是：测量、演化与表象变换都能用线性代数统一处理，而坐标表象只是其中一种方便的展开。

## 2. 叠加原理与相对相位

态空间是复向量空间，所以允许的态可以线性叠加：若 $\varphi_1,\varphi_2$ 都是允许的态，则 $c_1\varphi_1+c_2\varphi_2$（$c_1,c_2\in\mathbb{C}$）也是。概率却不随之相加，把模方展开得

$$|c_1\varphi_1+c_2\varphi_2|^{2}=|c_1\varphi_1|^{2}+|c_2\varphi_2|^{2}+2\operatorname{Re}\big(c_1^{*}c_2\,\varphi_1^{*}\varphi_2\big),$$

前两项是各自的概率密度，第三项是**干涉项**，它只依赖两个系数的**相对相位** $\arg(c_1^{*}c_2)$。整体相位 $c_k\mapsto\mathrm{e}^{\mathrm{i}\alpha}c_k$ 使 $c_1^{*}c_2$ 乘以 $\mathrm{e}^{-\mathrm{i}\alpha}\mathrm{e}^{\mathrm{i}\alpha}=1$，故整体相位不可观测、相对相位可观测；双缝实验中两条路径的幅相加，正是这一项在起作用。叠加原理作为公设的陈述见[形式体系与态矢量](formalism.md)第 1 节。

## 3. 态空间与 Dirac 记号

!!! abstract "定义 3.1（态空间、ket 与 bra）"
    量子系统的**态空间**（state space）$\mathcal{E}$ 是复向量空间（更准确地说，是完备的内积空间，即 Hilbert 空间），配备内积 $\langle\varphi|\psi\rangle$：它对右变元线性、对左变元反线性，且 $\langle\psi|\varphi\rangle=\langle\varphi|\psi\rangle^{*}$、$\langle\psi|\psi\rangle\ge0$、等号仅当 $|\psi\rangle=0$。$\mathcal{E}$ 中的元素记作 $|\psi\rangle$，称为 **ket**；每个 ket 对应一个 **bra** $\langle\psi|$，它是线性泛函 $|\varphi\rangle\mapsto\langle\psi|\varphi\rangle$。范数为 $\||\psi\rangle\|=\sqrt{\langle\psi|\psi\rangle}$，范数为 $1$ 的 ket 称为**归一化**的。

Dirac 记号的好处是把“态”与“对偶态”分开：ket 是矢量，bra 是作用在 ket 上给出复数的线性泛函，二者的配对就是内积。有限维时 bra 就是行向量、ket 就是列向量；无限维时仍需区分，因为并非每个 bra 都对应一个平方可积的 ket。

!!! abstract "定义 3.2（正交归一基与封闭关系）"
    离散集合 $\{|u_n\rangle\}$ 若满足 $\langle u_m|u_n\rangle=\delta_{mn}$，且任意 $|\psi\rangle\in\mathcal{E}$ 都可写成

    $$|\psi\rangle=\sum_n c_n|u_n\rangle,\qquad c_n=\langle u_n|\psi\rangle,$$

    则称它为一组**正交归一基**（orthonormal basis），$c_n$ 称为 $|\psi\rangle$ 在该基下的**分量**。上述展开等价于**封闭关系**（closure relation）

    $$\sum_n|u_n\rangle\langle u_n|=I.$$

    连续基（例如位置基 $\{|x\rangle\}$）把求和换成积分：$\langle x|x'\rangle=\delta(x-x')$，$\int|x\rangle\langle x|\,\mathrm{d}x=I$，而 $\psi(x)=\langle x|\psi\rangle$。

!!! abstract "命题 3.1（内积与范数的分量表示）"
    设 $\{|u_n\rangle\}$ 是正交归一基，$|\varphi\rangle=\sum_n a_n|u_n\rangle$，$|\psi\rangle=\sum_n b_n|u_n\rangle$，则

    $$\langle\varphi|\psi\rangle=\sum_n a_n^{*}b_n,\qquad \||\psi\rangle\|^{2}=\sum_n|b_n|^{2}.$$

??? note "证明"
    **要证**：在正交归一基下，内积等于分量对应乘积之和，范数平方等于分量模方之和。

    **已知**：$|u_n\rangle$ 满足 $\langle u_m|u_n\rangle=\delta_{mn}$；$a_n=\langle u_n|\varphi\rangle$、$b_n=\langle u_n|\psi\rangle$；内积对右变元线性、对左变元反线性。

    **第一步（插入封闭关系）**：把 $|\psi\rangle$ 用基展开，利用 $\sum_n|u_n\rangle\langle u_n|=I$：

    $$\langle\varphi|\psi\rangle=\sum_n\langle\varphi|u_n\rangle\langle u_n|\psi\rangle=\sum_n a_n^{*}b_n.$$

    **第二步（取 $\varphi=\psi$）**：令 $a_n=b_n$，得 $\langle\psi|\psi\rangle=\sum_n b_n^{*}b_n=\sum_n|b_n|^{2}$。

    **结论**：内积与范数都只依赖分量，因此换一组正交归一基时保持内积不变。$\square$

## 4. 表象与基变换

同一个态可以用不同基展开，坐标不同而物理不变。把“选哪组基”这件事明确说出来，就是表象。

!!! abstract "定义 4.1（表象）"
    选定态空间的一组正交归一基 $\{|u_n\rangle\}$ 后，分量 $c_n=\langle u_n|\psi\rangle$ 的全体称为 $|\psi\rangle$ 在该基下的**表象**（representation）；算符 $A$ 的矩阵元 $A_{mn}=\langle u_m|A|u_n\rangle$ 的全体称为 $A$ 在同一表象下的矩阵表示。位置表象与动量表象是最常用的两组。

!!! abstract "定理 4.1（基变换由酉矩阵实现）"
    设 $\{|u_i\rangle\}$ 与 $\{|v_k\rangle\}$ 都是正交归一基，定义 $U_{ki}=\langle v_k|u_i\rangle$。则 $U$ 是酉矩阵（$U^{\dagger}U=UU^{\dagger}=I$），分量按

    $$c'_k=\sum_i U_{ki}c_i$$

    变换；算符矩阵按 $A'=UAU^{\dagger}$ 变换，其中 $c_i=\langle u_i|\psi\rangle$、$c'_k=\langle v_k|\psi\rangle$、$A_{ij}=\langle u_i|A|u_j\rangle$、$A'_{kl}=\langle v_k|A|v_l\rangle$。

??? note "证明"
    **要证**：$U^{\dagger}U=I$，且分量变换为 $c'=Uc$、矩阵变换为 $A'=UAU^{\dagger}$。

    **已知**：两组基都正交归一；$U_{ki}=\langle v_k|u_i\rangle$；封闭关系为 $\sum_k|v_k\rangle\langle v_k|=I$ 与 $\sum_i|u_i\rangle\langle u_i|=I$；$(U^{\dagger})_{ik}=U_{ki}^{*}$。

    **第一步（验酉性）**：计算 $U^{\dagger}U$ 的矩阵元：

    $$(U^{\dagger}U)_{ij}=\sum_k U_{ki}^{*}U_{kj}=\sum_k\langle u_i|v_k\rangle\langle v_k|u_j\rangle=\langle u_i|u_j\rangle=\delta_{ij},$$

    倒数第二步用了 $\{|v_k\rangle\}$ 的封闭关系，最后一步用了 $\{|u_i\rangle\}$ 的正交归一性。

    **第二步（分量的变换）**：在 $|u_i\rangle$ 的展开里插入 $|v_k\rangle$ 的封闭关系，或直接用 $U$ 的定义：

    $$c'_k=\langle v_k|\psi\rangle=\sum_i\langle v_k|u_i\rangle\langle u_i|\psi\rangle=\sum_i U_{ki}c_i.$$

    **第三步（算符矩阵的变换）**：同样插入两组封闭关系：

    $$A'_{kl}=\langle v_k|A|v_l\rangle=\sum_{i,j}\langle v_k|u_i\rangle\langle u_i|A|u_j\rangle\langle u_j|v_l\rangle=\sum_{i,j}U_{ki}A_{ij}(U^{\dagger})_{jl}=(UAU^{\dagger})_{kl}.$$

    **结论**：两组正交归一基之间的坐标变换由同一个酉矩阵 $U$ 完成，$c'=Uc$，$A'=UAU^{\dagger}$。$\square$

## 5. 坐标表象与动量表象

坐标表象与动量表象是最常用的两组连续基，二者的波函数由傅里叶变换联系。

!!! abstract "定义 5.1（坐标表象与动量表象）"
    位置算符 $X$ 的本征矢满足 $X|x\rangle=x|x\rangle$，$\{|x\rangle\}$ 构成连续正交归一基；$\psi(x)=\langle x|\psi\rangle$ 就是坐标表象中的波函数。动量算符 $P$ 的本征矢满足 $P|p\rangle=p|p\rangle$，动量表象中的波函数为

    $$\tilde{\psi}(p)=\langle p|\psi\rangle=\frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{+\infty}\mathrm{e}^{-\mathrm{i}px/\hbar}\psi(x)\,\mathrm{d}x,$$

    逆变换的核为 $\mathrm{e}^{+\mathrm{i}px/\hbar}$。三维情形把因子换成 $(2\pi\hbar)^{-3/2}$、指数换成 $\mathrm{e}^{-\mathrm{i}\boldsymbol{p}\cdot\boldsymbol{r}/\hbar}$。

坐标表象与动量表象由傅里叶变换联系，Plancherel 定理保证 $\int|\psi|^2\,\mathrm{d}x=\int|\tilde\psi|^2\,\mathrm{d}p$，这正是命题 3.1 的范数公式在连续基上的版本。变换核 $\langle x|p\rangle=(2\pi\hbar)^{-1/2}\mathrm{e}^{\mathrm{i}px/\hbar}$ 可以看作“位置基到动量基的酉矩阵元”。

## 例题

!!! example "例 1（同一态在两组基下的分量）"
    二维态空间中 $\{|u_1\rangle,|u_2\rangle\}$ 是正交归一基，另一组基为

    $$|v_1\rangle=\frac{1}{\sqrt{2}}\big(|u_1\rangle+|u_2\rangle\big),\qquad |v_2\rangle=\frac{1}{\sqrt{2}}\big(|u_1\rangle-|u_2\rangle\big).$$

    设 $|\psi\rangle=\cos\theta\,|u_1\rangle+\sin\theta\,|u_2\rangle$。(1) 写出变换矩阵 $U_{ki}=\langle v_k|u_i\rangle$ 并验证它是酉矩阵；(2) 求 $|\psi\rangle$ 在 $\{|v_k\rangle\}$ 下的分量；(3) 验证两个分量的模方之和为 $1$。

??? note "解答"
    **(1) 变换矩阵**：由 $U_{ki}=\langle v_k|u_i\rangle$ 逐项读出

    $$U=\frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad U^{\dagger}U=\frac{1}{2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}\begin{pmatrix}1&1\\1&-1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}=I.$$

    矩阵元为实数且矩阵对称，故 $U^{\dagger}=U$。$U$ 是自身的逆，因而是酉矩阵。

    **(2) 分量**：由定理 4.1 的 $c'=Uc$，其中 $c=(\cos\theta,\sin\theta)^{\mathsf{T}}$，得

    $$c'_1=\frac{\cos\theta+\sin\theta}{\sqrt{2}}=\cos\Big(\theta-\frac{\pi}{4}\Big),\qquad c'_2=\frac{\cos\theta-\sin\theta}{\sqrt{2}}=\cos\Big(\theta+\frac{\pi}{4}\Big).$$

    **(3) 范数**：两个分量的模方之和为

    $$\frac{(\cos\theta+\sin\theta)^{2}}{2}+\frac{(\cos\theta-\sin\theta)^{2}}{2}=\frac{2\cos^{2}\theta+2\sin^{2}\theta}{2}=1,$$

    与命题 3.1 的范数公式一致：换基不改变范数。

## 习题

1. 设 $\{|u_n\rangle\}$ 是正交归一基。证明：封闭关系 $\sum_n|u_n\rangle\langle u_n|=I$ 与「任意 $|\psi\rangle$ 可写成 $|\psi\rangle=\sum_n\langle u_n|\psi\rangle|u_n\rangle$」互为等价。

2. 二维态空间中的两组基由角度 $\alpha$ 联系：$|v_1\rangle=\cos\alpha\,|u_1\rangle+\sin\alpha\,|u_2\rangle$，$|v_2\rangle=-\sin\alpha\,|u_1\rangle+\cos\alpha\,|u_2\rangle$。求 $U_{ki}=\langle v_k|u_i\rangle$，验证 $U$ 是酉矩阵，并说明为什么 $\sum_k|c'_k|^{2}=\sum_i|c_i|^{2}$。

3. 算符 $A$ 在正交归一基下的矩阵元为 $A_{ij}=\langle u_i|A|u_j\rangle$。证明：$A$ 是厄米算符当且仅当 $A_{ij}=A_{ji}^{*}$ 对所有 $i,j$ 成立。

??? note "习题答案"
    **1.** 设封闭关系成立，把它作用在 $|\psi\rangle$ 上得 $|\psi\rangle=\sum_n|u_n\rangle\langle u_n|\psi\rangle=\sum_n c_n|u_n\rangle$，其中 $c_n=\langle u_n|\psi\rangle$。反之，设任意 $|\psi\rangle$ 都可这样展开，则对任意 $|\varphi\rangle$ 有

    $$\langle\varphi|\psi\rangle=\sum_n\langle\varphi|u_n\rangle\langle u_n|\psi\rangle=\Big\langle\varphi\Big|\Big(\sum_n|u_n\rangle\langle u_n|\Big)\psi\Big\rangle,$$

    这个等式对所有 $|\varphi\rangle,|\psi\rangle$ 成立，故算符 $\sum_n|u_n\rangle\langle u_n|$ 与 $I$ 的矩阵元处处相同，二者相等。

    **2.** 由 $U_{ki}=\langle v_k|u_i\rangle$ 读出

    $$U=\begin{pmatrix}\cos\alpha&\sin\alpha\\-\sin\alpha&\cos\alpha\end{pmatrix},\qquad U^{\dagger}U=\begin{pmatrix}\cos^{2}\alpha+\sin^{2}\alpha&0\\0&\cos^{2}\alpha+\sin^{2}\alpha\end{pmatrix}=I,$$

    即 $U$ 是正交矩阵，转置即逆。于是 $\sum_k|c'_k|^{2}=\|c'\|^{2}=\|Uc\|^{2}=c^{\dagger}U^{\dagger}Uc=c^{\dagger}c=\sum_i|c_i|^{2}$，这正是命题 3.1 的范数公式。

    **3.** 由定义 3.1 的对偶关系，$(A^{\dagger})_{ij}=\langle u_i|A^{\dagger}|u_j\rangle=\langle u_j|A|u_i\rangle^{*}=A_{ji}^{*}$，故 $A=A^{\dagger}$ 与「$A_{ij}=A_{ji}^{*}$ 对所有 $i,j$ 成立」是同一组等式。

## 相关页面

- 概览：[态、表象与测量](cohen-states.md)——本页所属的三页总览。
- 平行路线：[形式体系与态矢量](formalism.md)——从态矢量出发的公设式讲法。
- 下一个主题：[测量与不确定关系](cohen-states-measurement.md)——本页的 ket 与分量怎样变成实验读数。
- 位置基的应用：[一维定态与能谱](cohen-states-stationary.md)——三角函数形式的正交归一基与完备性。
- 数学工具：[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)——内积空间、正交基与酉变换。
- 入门图像：[波粒二象性与不确定关系](../quantum/wave-particle.md)——波函数统计诠释的物理来源。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
