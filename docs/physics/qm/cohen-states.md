# 态、表象与测量

量子力学不再追问「粒子此刻在哪」，而是给出一个态矢量：它在某个正交归一基上的分量就是波函数，分量的模方给出测量结果的概率。本页沿一条主线展开——波函数怎样编码态、态空间与 Dirac 记号怎样组织这些分量、表象变换为什么只是换一组坐标、测量假设怎样把算符的本征值变成实验数字，以及不确定性原理如何从对易关系长出来。最后用一维无限深势阱与谐振子演示这套语言怎样算出能谱。

!!! tip "前置与后续"
    前置：线性代数中的内积空间、酉矩阵与特征值，以及[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)中的傅里叶变换；物理图像见[波粒二象性与不确定关系](../quantum/wave-particle.md)。
    
    后续：[角动量与自旋](cohen-spin.md)把同一套语言用到角动量上；[氢原子与角动量](../quantum/hydrogen.md)给出球坐标下的应用；入门版的测量讨论见[物理量的测量与算符](../quantum/measurement.md)。

## 1. 波函数与态矢量

经典力学用轨道 $\boldsymbol{r}(t)$ 描述粒子，量子力学改用波函数：位置不再是确定的，而是以概率密度的形式出现。波函数是概率幅而非概率，这正是干涉现象的来源——双缝实验中两条路径的幅相加，$\psi=\psi_1+\psi_2$，而概率 $|\psi_1+\psi_2|^2$ 一般不等于 $|\psi_1|^2+|\psi_2|^2$。

!!! abstract "定义 1.1（波函数与概率密度）"
    设一维粒子在时刻 $t$ 的状态由复值函数 $\psi(x,t)$ 描述，且 $\psi(\cdot,t)$ 平方可积。在区间 $[x,x+\mathrm{d}x]$ 内找到粒子的概率为
    
    $$\mathrm{d}P(x,t)=|\psi(x,t)|^{2}\,\mathrm{d}x,$$
    
    故 $\psi$ 称为**波函数**（wave function），$|\psi|^{2}$ 称为**概率密度**。物理态要求**归一化**：
    
    $$\int_{-\infty}^{+\infty}|\psi(x,t)|^{2}\,\mathrm{d}x=1,$$
    
    三维情形把 $\mathrm{d}x$ 换成 $\mathrm{d}^{3}r$。整体相位 $\mathrm{e}^{\mathrm{i}\alpha}$（$\alpha\in\mathbb{R}$）不改变任何概率，故 $\psi$ 与 $\mathrm{e}^{\mathrm{i}\alpha}\psi$ 描述同一物理态。

波函数可以看作一个抽象矢量在“位置基”上的坐标。把坐标这一层剥掉，剩下的就是态矢量；第 2 节把它写成 ket。这样做的收益是：测量、演化与表象变换都能用线性代数统一处理，而坐标表象只是其中一种方便的展开。

## 2. 态空间与 Dirac 记号

!!! abstract "定义 2.1（态空间、ket 与 bra）"
    量子系统的**态空间**（state space）$\mathcal{E}$ 是复向量空间（更准确地说，是完备的内积空间，即 Hilbert 空间），配备内积 $\langle\varphi|\psi\rangle$：它对右变元线性、对左变元反线性，且 $\langle\psi|\varphi\rangle=\langle\varphi|\psi\rangle^{*}$、$\langle\psi|\psi\rangle\ge0$、等号仅当 $|\psi\rangle=0$。$\mathcal{E}$ 中的元素记作 $|\psi\rangle$，称为 **ket**；每个 ket 对应一个 **bra** $\langle\psi|$，它是线性泛函 $|\varphi\rangle\mapsto\langle\psi|\varphi\rangle$。范数为 $\||\psi\rangle\|=\sqrt{\langle\psi|\psi\rangle}$，范数为 $1$ 的 ket 称为**归一化**的。

Dirac 记号的好处是把“态”与“对偶态”分开：ket 是矢量，bra 是作用在 ket 上给出复数的线性泛函，二者的配对就是内积。有限维时 bra 就是行向量、ket 就是列向量；无限维时仍需区分，因为并非每个 bra 都对应一个平方可积的 ket。

!!! abstract "定义 2.2（正交归一基与封闭关系）"
    离散集合 $\{|u_n\rangle\}$ 若满足 $\langle u_m|u_n\rangle=\delta_{mn}$，且任意 $|\psi\rangle\in\mathcal{E}$ 都可写成
    
    $$|\psi\rangle=\sum_n c_n|u_n\rangle,\qquad c_n=\langle u_n|\psi\rangle,$$
    
    则称它为一组**正交归一基**（orthonormal basis），$c_n$ 称为 $|\psi\rangle$ 在该基下的**分量**。上述展开等价于**封闭关系**（closure relation）
    
    $$\sum_n|u_n\rangle\langle u_n|=I.$$
    
    连续基（例如位置基 $\{|x\rangle\}$）把求和换成积分：$\langle x|x'\rangle=\delta(x-x')$，$\int|x\rangle\langle x|\,\mathrm{d}x=I$，而 $\psi(x)=\langle x|\psi\rangle$。

!!! abstract "命题 2.1（内积与范数的分量表示）"
    设 $\{|u_n\rangle\}$ 是正交归一基，$|\varphi\rangle=\sum_n a_n|u_n\rangle$，$|\psi\rangle=\sum_n b_n|u_n\rangle$，则
    
    $$\langle\varphi|\psi\rangle=\sum_n a_n^{*}b_n,\qquad \||\psi\rangle\|^{2}=\sum_n|b_n|^{2}.$$

??? note "证明"
    **要证**：在正交归一基下，内积等于分量对应乘积之和，范数平方等于分量模方之和。
    
    **已知**：$|u_n\rangle$ 满足 $\langle u_m|u_n\rangle=\delta_{mn}$；$a_n=\langle u_n|\varphi\rangle$、$b_n=\langle u_n|\psi\rangle$；内积对右变元线性、对左变元反线性。
    
    **第一步（插入封闭关系）**：把 $|\psi\rangle$ 用基展开，利用 $\sum_n|u_n\rangle\langle u_n|=I$：
    
    $$\langle\varphi|\psi\rangle=\sum_n\langle\varphi|u_n\rangle\langle u_n|\psi\rangle=\sum_n a_n^{*}b_n.$$
    
    **第二步（取 $\varphi=\psi$）**：令 $a_n=b_n$，得 $\langle\psi|\psi\rangle=\sum_n b_n^{*}b_n=\sum_n|b_n|^{2}$。
    
    **结论**：内积与范数都只依赖分量，因此换一组正交归一基时保持内积不变。$\square$

## 3. 表象与表象变换

同一个态可以用不同基展开，坐标不同而物理不变。把“选哪组基”这件事明确说出来，就是表象。

!!! abstract "定义 3.1（表象）"
    选定态空间的一组正交归一基 $\{|u_n\rangle\}$ 后，分量 $c_n=\langle u_n|\psi\rangle$ 的全体称为 $|\psi\rangle$ 在该基下的**表象**（representation）；算符 $A$ 的矩阵元 $A_{mn}=\langle u_m|A|u_n\rangle$ 的全体称为 $A$ 在同一表象下的矩阵表示。位置表象与动量表象是最常用的两组。

!!! abstract "定理 3.1（基变换由酉矩阵实现）"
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

!!! abstract "定义 3.2（坐标表象与动量表象）"
    位置算符 $X$ 的本征矢满足 $X|x\rangle=x|x\rangle$，$\{|x\rangle\}$ 构成连续正交归一基；$\psi(x)=\langle x|\psi\rangle$ 就是坐标表象中的波函数。动量算符 $P$ 的本征矢满足 $P|p\rangle=p|p\rangle$，动量表象中的波函数为
    
    $$\tilde{\psi}(p)=\langle p|\psi\rangle=\frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{+\infty}\mathrm{e}^{-\mathrm{i}px/\hbar}\psi(x)\,\mathrm{d}x,$$
    
    逆变换的核为 $\mathrm{e}^{+\mathrm{i}px/\hbar}$。三维情形把因子换成 $(2\pi\hbar)^{-3/2}$、指数换成 $\mathrm{e}^{-\mathrm{i}\boldsymbol{p}\cdot\boldsymbol{r}/\hbar}$。

坐标表象与动量表象由傅里叶变换联系，Plancherel 定理保证 $\int|\psi|^2\,\mathrm{d}x=\int|\tilde\psi|^2\,\mathrm{d}p$，这正是命题 2.1 的范数公式在连续基上的版本。变换核 $\langle x|p\rangle=(2\pi\hbar)^{-1/2}\mathrm{e}^{\mathrm{i}px/\hbar}$ 可以看作“位置基到动量基的酉矩阵元”。

## 4. 可观测量与测量假设

物理量在量子力学里不是数，而是算符；它的本征值才是测量可能得到的数。要求本征值为实数，就要求算符厄米。

!!! abstract "定义 4.1（可观测量与谱分解）"
    若算符 $A$ 满足 $A^{\dagger}=A$，称 $A$ 为**厄米算符**（Hermitian operator）；能代表可观测物理量的厄米算符称为**可观测量**（observable）。设 $A$ 的谱为离散的 $\{a_n\}$，$P_n$ 为到本征值 $a_n$ 的本征子空间的投影算符，则
    
    $$A=\sum_n a_n P_n,\qquad P_mP_n=\delta_{mn}P_n,\qquad \sum_n P_n=I,$$
    
    称为 $A$ 的**谱分解**（spectral decomposition）。

!!! abstract "假设 4.1（测量假设）"
    对归一化态 $|\psi\rangle$ 测量可观测量 $A$，单次测量结果必为某个本征值 $a_n$，其概率为
    
    $$p_n=\langle\psi|P_n|\psi\rangle.$$
    
    若 $a_n$ 非简并、对应本征矢 $|u_n\rangle$，则 $p_n=|\langle u_n|\psi\rangle|^2$。测量得到 $a_n$ 后，系统状态立即变为归一化的投影
    
    $$|\psi'\rangle=\frac{P_n|\psi\rangle}{\sqrt{p_n}}\qquad(p_n>0).$$
    
    连续谱情形把概率换成概率密度：在 $[a,a+\mathrm{d}a]$ 内找到结果 $a$ 的概率为 $|\langle a|\psi\rangle|^2\,\mathrm{d}a$。

坍缩规则是测量假设中最不“线性”的一条：测量前态可以是多个本征态的叠加，测量后却只剩与读数对应的那一支。它解释了为什么紧接着重测同一物理量必得同一结果——第二次测量前系统已处于与读数对应的本征态（简并时为本征子空间中的投影）。注意只有整体相位无物理意义，展开系数的**相对相位**决定干涉，因此不能被忽略。

!!! abstract "命题 4.1（期望值公式）"
    在上述离散谱情形，测量结果的期望值为
    
    $$\langle A\rangle=\sum_n a_n p_n=\langle\psi|A|\psi\rangle.$$

??? note "证明"
    **要证**：$\sum_n a_n p_n=\langle\psi|A|\psi\rangle$。
    
    **已知**：$p_n=\langle\psi|P_n|\psi\rangle$；谱分解 $A=\sum_n a_nP_n$；投影算符满足 $\sum_nP_n=I$；内积对右变元线性。
    
    **第一步（代入概率）**：把 $p_n$ 的定义代入加权和：
    
    $$\sum_n a_n p_n=\sum_n a_n\langle\psi|P_n|\psi\rangle=\langle\psi|\Big(\sum_n a_nP_n\Big)|\psi\rangle.$$
    
    **第二步（识别算符）**：括号里的和正是 $A$ 的谱分解，于是 $\sum_n a_np_n=\langle\psi|A|\psi\rangle$。
    
    **结论**：期望值等于 $A$ 在态 $|\psi\rangle$ 上的矩阵元。$\square$

!!! abstract "推论 4.1（方差公式）"
    对可观测量 $A$ 与归一化态 $|\psi\rangle$，有 $(\Delta A)^2=\langle A^2\rangle-\langle A\rangle^2$；并且 $\Delta A=0$ 当且仅当 $|\psi\rangle$ 是 $A$ 的本征矢。

## 5. 不确定性与相容性

测量假设只给出单次测量的概率；要谈“同时知道两个量到什么程度”，需要不确定度。

!!! abstract "定义 5.1（不确定度）"
    对可观测量 $A$ 与归一化态 $|\psi\rangle$，定义**不确定度**（root mean square deviation）
    
    $$\Delta A=\sqrt{\langle(A-\langle A\rangle I)^{2}\rangle}=\sqrt{\langle A^{2}\rangle-\langle A\rangle^{2}}.$$
    
    $\Delta A$ 是测量结果在期望值附近的均方根宽度，量纲与 $A$ 相同。本页统一用“不确定度”，教材中的“方均根偏差”是同义词。

!!! abstract "定理 5.1（广义不确定关系）"
    设 $A,B$ 是厄米算符，$|\psi\rangle$ 是任一归一化态，则
    
    $$\Delta A\,\Delta B\ge\frac{1}{2}\big|\langle[A,B]\rangle\big|,$$
    
    其中 $[A,B]=AB-BA$，$\langle[A,B]\rangle=\langle\psi|[A,B]|\psi\rangle$。

??? note "证明"
    **要证**：对任意归一化态，$\Delta A\,\Delta B\ge\frac{1}{2}|\langle[A,B]\rangle|$。
    
    **已知**：$A,B$ 厄米，故 $\langle A\rangle,\langle B\rangle$ 为实数；记 $\delta A=A-\langle A\rangle I$、$\delta B=B-\langle B\rangle I$，则 $\delta A,\delta B$ 仍厄米且 $[\delta A,\delta B]=[A,B]$；$\Delta A=\|\delta A|\psi\rangle\|$、$\Delta B=\|\delta B|\psi\rangle\|$；Schwarz 不等式 $\|u\|\|v\|\ge|\langle u|v\rangle|$。
    
    **第一步（把不确定度写成范数）**：由 $\delta A$ 厄米，
    
    $$(\Delta A)^{2}=\langle\psi|\delta A^{2}|\psi\rangle=\|\delta A|\psi\rangle\|^{2},$$
    
    对 $B$ 同理。于是 Schwarz 不等式给出
    
    $$\Delta A\,\Delta B\ge\big|\langle\psi|\delta A\,\delta B|\psi\rangle\big|.$$
    
    **第二步（把乘积拆成对称与反对称部分）**：任何两个算符的乘积都可写成
    
    $$\delta A\,\delta B=\frac{1}{2}\{\delta A,\delta B\}+\frac{1}{2}[\delta A,\delta B],$$
    
    其中 $\{\delta A,\delta B\}=\delta A\delta B+\delta B\delta A$ 是厄米的，其期望值为实数；$[\delta A,\delta B]=[A,B]$ 是反厄米的，其期望值为纯虚数。
    
    **第三步（取虚部）**：对任意复数 $z$ 有 $|z|\ge|\operatorname{Im}z|$，故
    
    $$\big|\langle\psi|\delta A\,\delta B|\psi\rangle\big|\ge\big|\operatorname{Im}\langle\psi|\delta A\,\delta B|\psi\rangle\big|=\frac{1}{2}\big|\langle[A,B]\rangle\big|.$$
    
    **结论**：合并第一步与第三步即得 $\Delta A\,\Delta B\ge\frac{1}{2}|\langle[A,B]\rangle|$。$\square$

!!! abstract "推论 5.1（位置—动量不确定关系）"
    由 $[X,P]=\mathrm{i}\hbar$ 得
    
    $$\Delta x\,\Delta p\ge\frac{\hbar}{2}.$$
    
对 $X,P$，等号当且仅当 $|\psi\rangle$ 满足 $\delta B|\psi\rangle=\mathrm{i}\lambda\,\delta A|\psi\rangle$（$\lambda\in\mathbb{R}$）；高斯波包是等号成立的最小不确定态（见例 1）。

!!! abstract "定理 5.2（对易可观测量有共同本征基）"
    设 $A$ 是谱离散、简并度有限的可观测量，$B$ 是厄米算符且 $[A,B]=0$。则存在一组正交归一基，其中每个矢量同时是 $A$ 与 $B$ 的本征矢；此时称 $A$ 与 $B$ **相容**（compatible），二者可以同时测量。

??? note "证明"
    **要证**：$[A,B]=0$ 时存在由 $A,B$ 共同本征矢组成的正交归一基。
    
    **已知**：$A$ 的谱分解 $A=\sum_a aP_a$，$P_a$ 是到本征子空间 $\mathcal{E}_a$ 的投影；$B$ 厄米；$[A,B]=0$；每个 $\mathcal{E}_a$ 有限维。
    
    **第一步（每个本征子空间在 $B$ 下不变）**：取 $|\varphi\rangle\in\mathcal{E}_a$，即 $A|\varphi\rangle=a|\varphi\rangle$。由 $[A,B]=0$，
    
    $$A(B|\varphi\rangle)=BA|\varphi\rangle=a(B|\varphi\rangle),$$
    
    故 $B|\varphi\rangle\in\mathcal{E}_a$。于是 $B$ 限制在 $\mathcal{E}_a$ 上是 $\mathcal{E}_a$ 上的厄米算符。
    
    **第二步（在子空间内对角化）**：在有限维的 $\mathcal{E}_a$ 上，厄米算符 $B$ 有正交归一本征基 $\{|a,\beta\rangle\}$。这些矢量同时满足 $A|a,\beta\rangle=a|a,\beta\rangle$ 与 $B|a,\beta\rangle=b_\beta|a,\beta\rangle$。
    
    **第三步（拼成整个空间的基）**：对各本征值 $a$ 取并，得到 $\{|a,\beta\rangle\}$；不同 $\mathcal{E}_a$ 互相正交（$A$ 的不同本征值对应本征子空间正交），同一 $\mathcal{E}_a$ 内的基已正交归一，故并集是 $\mathcal{E}$ 的正交归一基。
    
    **结论**：$A$ 与 $B$ 可同时对角化。反之，若存在共同本征基，则 $[A,B]$ 作用在每个基矢上为零，故 $[A,B]=0$ 是必要条件；$[A,B]\ne0$ 时两个量不能同时取确定值。$\square$

## 6. 一维问题

形式体系只有落到具体势场才产生数字。边界条件把微分方程的本征值挑成离散谱，这是“量子化”最朴素的样子。

!!! abstract "定义 6.1（一维无限深势阱）"
    势能为
    
    $$V(x)=\begin{cases}0,&0<x<L,\\ +\infty,&\text{其他},\end{cases}$$
    
    的系统称为宽度为 $L$ 的**一维无限深势阱**（infinite square well）。在阱内波函数满足自由粒子方程，在 $x=0$ 与 $x=L$ 处必须为零。

!!! abstract "命题 6.1（无限深势阱的能级与波函数）"
    归一化定态为
    
    $$\varphi_n(x)=\sqrt{\frac{2}{L}}\sin\frac{n\pi x}{L},\qquad E_n=\frac{n^{2}\pi^{2}\hbar^{2}}{2mL^{2}},\qquad n=1,2,3,\dots$$
    
    每个能级非简并。

??? note "证明"
    **要证**：满足边界条件的归一化解为 $\varphi_n$，能级为 $E_n=n^2\pi^2\hbar^2/(2mL^2)$，且能级非简并。
    
    **已知**：阱内 $V=0$，定态方程为 $-\frac{\hbar^2}{2m}\varphi''=E\varphi$；边界条件 $\varphi(0)=\varphi(L)=0$；$E>0$（$E\le0$ 时解为指数函数或线性函数，无法同时满足两端为零）。
    
    **第一步（通解与第一个边界条件）**：记 $k=\sqrt{2mE}/\hbar$，通解为 $\varphi=A\sin kx+B\cos kx$。由 $\varphi(0)=0$ 得 $B=0$，故 $\varphi=A\sin kx$。
    
    **第二步（第二个边界条件给出量子化）**：由 $\varphi(L)=A\sin kL=0$ 且 $A\ne0$，得 $kL=n\pi$（$n=1,2,\dots$；$n=0$ 给出零波函数）。于是
    
    $$E_n=\frac{\hbar^{2}k^{2}}{2m}=\frac{n^{2}\pi^{2}\hbar^{2}}{2mL^{2}}.$$
    
    **第三步（归一化）**：$\int_0^L\sin^2(n\pi x/L)\,\mathrm{d}x=L/2$，故 $A=\sqrt{2/L}$。不同的 $n$ 给出不同的 $k$，因而能级非简并。
    
    **结论**：$\varphi_n$ 与 $E_n$ 如上，能谱离散且每个能级非简并。$\square$

!!! abstract "定理 6.1（一维谐振子能谱）"
    哈密顿量 $H=\frac{P^{2}}{2m}+\frac{1}{2}m\omega^{2}X^{2}$ 的能谱为
    
    $$E_n=\Big(n+\frac{1}{2}\Big)\hbar\omega,\qquad n=0,1,2,\dots$$
    
    每个能级非简并，基态能量 $\frac{1}{2}\hbar\omega$ 称为**零点能**（zero-point energy）。

??? note "推导"
    **目标**：由 $[X,P]=\mathrm{i}\hbar$ 与 $H=\frac{P^{2}}{2m}+\frac{1}{2}m\omega^{2}X^{2}$ 推出 $E_n=(n+\frac12)\hbar\omega$。
    
    **已知**：定义无量纲算符
    
    $$a=\sqrt{\frac{m\omega}{2\hbar}}X+\frac{\mathrm{i}}{\sqrt{2m\hbar\omega}}P,\qquad a^{\dagger}=\sqrt{\frac{m\omega}{2\hbar}}X-\frac{\mathrm{i}}{\sqrt{2m\hbar\omega}}P,$$
    
    则 $[a,a^{\dagger}]=1$，且 $H=\hbar\omega(a^{\dagger}a+\frac12)$。
    
    **第一步（对易关系）**：由 $[a,a^{\dagger}]=1$ 得
    
    $$[H,a]=-\hbar\omega a,\qquad [H,a^{\dagger}]=\hbar\omega a^{\dagger}.$$
    
    **第二步（升降能级）**：若 $H|\varphi\rangle=E|\varphi\rangle$，则
    
    $$H(a|\varphi\rangle)=(E-\hbar\omega)(a|\varphi\rangle),\qquad H(a^{\dagger}|\varphi\rangle)=(E+\hbar\omega)(a^{\dagger}|\varphi\rangle).$$
    
    **第三步（能谱从零点能开始）**：对任意本征态，$\langle H\rangle=\hbar\omega(\|a|\varphi\rangle\|^{2}+\frac12)\ge\frac12\hbar\omega$。若 $E>\frac12\hbar\omega$，则 $a|\varphi\rangle\ne0$，且 $E-\hbar\omega$ 仍是本征值；反复下降不可能无限进行，因为能量有下界，故必有某个态满足 $a|\varphi_0\rangle=0$，此时 $E_0=\frac12\hbar\omega$。再由 $a^{\dagger}$ 逐次升高，得到 $E_n=(n+\frac12)\hbar\omega$。
    
    **结论**：一维谐振子的能谱为 $E_n=(n+\frac12)\hbar\omega$，能级等间距，基态零点能为 $\frac12\hbar\omega$。$\square$

## 例题

!!! example "例 1（高斯波包达到不确定度下界）"
    设 $t=0$ 时一维粒子的波函数为 $\psi(x)=N\mathrm{e}^{-x^{2}/(2a^{2})}$，$a>0$。求归一化常数、$\Delta x$、动量表象波函数与 $\Delta p$，并验证不确定关系取等号。

??? note "解答"
    **归一化**：由 $\int\mathrm{e}^{-x^{2}/a^{2}}\mathrm{d}x=a\sqrt{\pi}$ 得 $N=(\pi a^{2})^{-1/4}$。
    
    **位置宽度**：$\langle x\rangle=0$，且
    
    $$\langle x^{2}\rangle=N^{2}\int x^{2}\mathrm{e}^{-x^{2}/a^{2}}\mathrm{d}x=\frac{1}{a\sqrt{\pi}}\cdot\frac{a^{3}\sqrt{\pi}}{2}=\frac{a^{2}}{2},$$
    
    故 $\Delta x=a/\sqrt{2}$。
    
    **动量表象**：由定义 3.2 做高斯积分，
    
    $$\tilde{\psi}(p)=\frac{N}{\sqrt{2\pi\hbar}}\int\mathrm{e}^{-\mathrm{i}px/\hbar}\mathrm{e}^{-x^{2}/(2a^{2})}\mathrm{d}x=\frac{Na}{\sqrt{\hbar}}\mathrm{e}^{-a^{2}p^{2}/(2\hbar^{2})},$$
    
    故 $\langle p\rangle=0$、$\Delta p=\hbar/(\sqrt{2}a)$。
    
    **验证**：$\Delta x\,\Delta p=\frac{a}{\sqrt{2}}\cdot\frac{\hbar}{\sqrt{2}a}=\frac{\hbar}{2}$，达到推论 5.1 的下界。高斯波包是最小不确定态。

!!! example "例 2（无限深势阱中的叠加态）"
    宽度为 $L$ 的无限深势阱中，$t=0$ 时粒子处于
    
    $$\psi(x,0)=\frac{1}{\sqrt{2}}\big(\varphi_1(x)+\varphi_2(x)\big).$$
    
    (1) 测量能量可能得到哪些值、概率各是多少？(2) 求 $\langle E\rangle$。(3) 求 $\langle x\rangle(t)$ 并说明其振荡频率。

??? note "解答"
    **(1)** 定态是能量的本征态，$E_n=n^2E_1$，其中 $E_1=\pi^2\hbar^2/(2mL^2)$。展开系数为 $1/\sqrt2$ 与 $1/\sqrt2$，故 $p(E_1)=p(E_2)=\frac12$，且 $E_2=4E_1$。
    
    **(2)** $\langle E\rangle=\frac12E_1+\frac12E_2=\frac{5}{2}E_1=\frac{5\pi^{2}\hbar^{2}}{4mL^{2}}$。
    
    **(3)** 只有交叉项随时间变化。$\langle x\rangle(t)$ 中的干涉项以角频率 $\omega_{21}=(E_2-E_1)/\hbar=3\pi^{2}\hbar/(2mL^{2})$ 振荡，且
    
    $$\langle\varphi_1|x|\varphi_2\rangle=-\frac{16L}{9\pi^{2}},$$
    
    故
    
    $$\langle x\rangle(t)=\frac{L}{2}-\frac{16L}{9\pi^{2}}\cos(\omega_{21}t).$$
    
    粒子在阱中来回振荡，频率由两个能级之差决定，这与经典粒子在阱中的往返运动相对应。

## 习题

1. 设 $A$ 是厄米算符。证明 $\langle A\rangle$ 为实数，并证明 $\Delta A=0$ 当且仅当 $|\psi\rangle$ 是 $A$ 的本征矢。
2. 宽度为 $L$ 的无限深势阱中，粒子处于基态 $\varphi_1$。求 $\langle x\rangle$、$\langle x^2\rangle$ 与 $\Delta x$，并与经典粒子在阱中均匀分布时的宽度 $L/\sqrt{12}$ 比较。
3. 设 $A|u_n\rangle=a_n|u_n\rangle$（$a_1\ne a_2$），系统处于 $|\psi\rangle=\frac{1}{\sqrt2}(|u_1\rangle+\mathrm{i}|u_2\rangle)$。求测量 $A$ 得 $a_1$ 的概率、$\langle A\rangle$、$\Delta A$，以及测得 $a_1$ 后的状态。

??? note "习题答案"
    **1.** 由 $A^{\dagger}=A$，$\langle A\rangle^{*}=\langle\psi|A|\psi\rangle^{*}=\langle\psi|A^{\dagger}|\psi\rangle=\langle A\rangle$，故为实数。又 $(\Delta A)^2=\langle(A-\langle A\rangle I)^2\rangle=\|(A-\langle A\rangle I)\psi\|^2$，故 $\Delta A=0$ 等价于 $(A-\langle A\rangle I)\psi=0$，即 $A\psi=\langle A\rangle\psi$。
    
    **2.** $\langle x\rangle=L/2$；$\langle x^2\rangle=L^2(1/3-1/(2\pi^2))$；故
    
    $$(\Delta x)^2=L^2\Big(\frac{1}{12}-\frac{1}{2\pi^2}\Big),\qquad \Delta x\approx 0.181L< \frac{L}{\sqrt{12}}\approx 0.289L.$$
    
    基态波函数在两端为零、中间隆起，比均匀分布更集中。
    
    **3.** $p(a_1)=\frac12$；$\langle A\rangle=\frac{a_1+a_2}{2}$；
    
    $$(\Delta A)^2=\frac{a_1^2+a_2^2}{2}-\Big(\frac{a_1+a_2}{2}\Big)^2=\frac{(a_1-a_2)^2}{4},$$
    
    故 $\Delta A=|a_1-a_2|/2$。测得 $a_1$ 后态坍缩为 $|u_1\rangle$。

## 相关页面

- 先修：[波粒二象性与不确定关系](../quantum/wave-particle.md)——波函数的统计诠释与不确定关系的物理来源。
- 后续：[角动量与自旋](cohen-spin.md)——把态空间与测量假设用到二维自旋空间。
- 相关：[薛定谔方程与一维定态问题](../quantum/schrodinger.md)——本页第 6 节两个模型的入门推导。
- 平行路线：[形式体系与态矢量](formalism.md)——Gottfried 教材从态矢量与算符出发处理同一组主题。
- 相关：[物理量的测量与算符](../quantum/measurement.md)——测量假设的物理图像版。
- 数学工具：[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)——傅里叶变换与 Plancherel 定理。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。

## 教材出处

教材：*Quantum Mechanics, Vol. 1*（Cohen-Tannoudji, Diu, Laloë，第二版，Wiley-VCH），第 I 章，PDF p.25–110；第 II 章，PDF p.111–236；第 III 章，PDF p.237–416；第 V 章，PDF p.521–690。无限深势阱的显式解见第 I 章 Complement H_I，PDF p.87–98；不确定关系的严格形式见第 III 章 Complement C_III，PDF p.313–316。
