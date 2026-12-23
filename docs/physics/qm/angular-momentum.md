# 角动量与对称性

角动量（angular momentum）在量子力学里首先不是动力学量，而是转动对称性的生成元。三维空间的转动群一旦确定，角动量的对易关系、本征谱与合成规则就随之确定，与具体系统的哈密顿量无关。本页是这条主线的总览：三张子页依次处理代数与本征谱、球坐标下的实现与转动对称性、以及两个角动量的合成。

三页都以转动生成元 $\boldsymbol J$ 为出发点，区别只在拿它做什么：算谱、写空间波函数，或把两个角动量拼起来。与之平行的波函数路线从[态、表象与测量](cohen-states.md)出发，经[角动量与自旋](cohen-spin.md)用波函数与自旋矩阵处理同一组对象；上一站的[对称性与守恒律](symmetry-conservation.md)已把连续对称性与守恒量的一般论证讲清，本页只把它落到转动群上。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 的算符、对易关系与谱分解；[对称性与守恒律](symmetry-conservation.md) 的对称变换与守恒量。
    
    后续：读完三页后进入[定态微扰与散射](perturbation-scattering.md)，那里用分波展开与自旋轨道耦合。

## 本页内容

三页共用同一套记号，统一方式见后文「记号约定」；按表格顺序阅读，正好完成「定谱—实现—合成」三步。

| 页面 | 回答什么问题 |
| :--- | :--- |
| [角动量代数与本征谱](angular-momentum-algebra.md) | 转动生成元为什么满足 $[J_i,J_j]=\mathrm{i}\hbar\epsilon_{ijk}J_k$；升降算符怎样由范数非负把 $J_3$ 的谱切成有限阶梯；$j,m$ 的取值与标准相位下的矩阵元 |
| [球谐函数与转动对称性](angular-momentum-spherical-harmonics.md) | 怎样把 $\boldsymbol J$ 实现为无量纲的 $\boldsymbol L=\boldsymbol r\times\boldsymbol p/\hbar$；球谐函数与整数 $l$ 来自波函数单值性；$2\pi$ 转动的符号、转动不变给出的守恒量与 $2j+1$ 重简并 |
| [角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md) | 两个独立角动量合成时总 $j$ 的取值范围与维数核对；CG 系数的正交归一与相位约定；升降算符给出的递推 |

## 一条主线

三页的共同枢纽是转动生成元 $\boldsymbol J=(J_1,J_2,J_3)$ 与由它给出的计数 $2j+1$。代数页把对易关系变成一条有限的 $m$ 阶梯，球谐页把同一组生成元实现成球面上的微分算符，耦合页把两个固定 $j$ 的空间作张量积后再按 $2j+1$ 重新分块。三页的谱都只由转动群决定，与系统细节无关。

第一张子页只用群与代数。转动群非阿贝尔，两个无穷小转动的交换子仍是无穷小转动，把它写成矩阵就是 $[J_i,J_j]=\mathrm{i}\hbar\epsilon_{ijk}J_k$。有了对易关系，$J_\pm$ 把 $J_3$ 的本征值逐级移动，而范数非负迫使阶梯在两端停住；于是 $j=0,\frac12,1,\dots$、$m=-j,\dots,j$，升降算符的矩阵元也在标准相位下唯一确定。这一页没有哈密顿量，结论是纯几何的。

第二张子页把代数实现到空间波函数上。取无量纲的 $\boldsymbol L=\boldsymbol r\times\boldsymbol p/\hbar$ 后，本征函数是球谐函数 $Y_{lm}$；最高权方程 $L_+Y_{ll}=0$ 给出 $Y_{ll}\propto(\sin\theta)^le^{\mathrm{i}l\varphi}$。波函数必须是空间点的单值函数，绕 $z$ 轴转 $2\pi$ 的不变性把半整数 $l$ 排除；代数允许的半整数谱在 $2\pi$ 转动下带符号 $(-1)^{2j}$，只有整数分支能在空间中实现。转动不变再把角动量守恒与能级的 $2j+1$ 重简并接起来。

第三张子页把两个独立角动量放进同一个张量积空间。乘积基有 $(2j_1+1)(2j_2+1)$ 个态；最高权态唯一、逐级降梯以及对 $m$ 简并度的计数，把总角动量夹成 $|j_1-j_2|\le j\le j_1+j_2$，每个 $j$ 出现一次。乘积基与总角动量基之间的变换矩阵是酉矩阵，其矩阵元就是 Clebsch–Gordan 系数（CG 系数）；对展开式两边施加 $J_\pm$ 并比较系数，得到相邻系数的递推，再配合归一化与相位约定，系数就完全确定。这一步的几何内容仍然是转动群的表示分解，与具体系统无关。

三页的推进是同一条推理链的三次实现：先写对称性给出的算符关系，再用升降算符与计数读出谱。把计数合在一起核对：

$$\sum_{j=|j_1-j_2|}^{j_1+j_2}(2j+1)=(2j_1+1)(2j_2+1).$$

左边是各总角动量块的维数之和，右边是乘积空间维数；取 $(j_1,j_2)=(\frac12,\frac12)$ 与 $(1,1)$ 分别得 $1+3=4$ 与 $1+3+5=9$，两个 $j=\frac12$ 的 $4$ 维空间与两个 $j=1$ 的 $9$ 维空间分别对得上。三页在整数 $j=l$ 处汇合：固定 $j=l$ 的代数阶梯有 $2l+1$ 个态，坐标表示是同样多个 $Y_{lm}$；取 $l=1$，阶梯、三个 $Y_{1m}$ 与 $(x,y,z)/r$ 的分量张成同一个三维空间，$2j+1=3$ 同时是代数里的阶梯级数、球谐的个数与两个 $j=1$ 角动量合成中的中间块。最后取 $j\gg1$ 的极限检查尺度：$j(j+1)/j^2=1+1/j\to1$，即 $J^2$ 的本征值趋于 $(j\hbar)^2$；相邻 $m$ 的间隔 $\hbar$ 相对于 $j\hbar$ 是 $1/j\to0$，离散阶梯在宏观极限下看起来连续。

## 记号约定

- 角动量：$\boldsymbol J=(J_1,J_2,J_3)$ 为三个厄米算符，量纲为 $\hbar$（约化普朗克常数），满足 $[J_i,J_j]=\mathrm{i}\hbar\epsilon_{ijk}J_k$，其中 $\epsilon_{ijk}$ 为 Levi–Civita 符号（$\epsilon_{123}=1$，全反对称，重复指标为零）；$J^2=J_1^2+J_2^2+J_3^2$，$J_\pm=J_1\pm\mathrm{i}J_2$，$J_\pm^\dagger=J_\mp$，单位算符记 $I$。
- 本征态与取值：$J^2|jm\rangle=\hbar^2j(j+1)|jm\rangle$，$J_3|jm\rangle=\hbar m|jm\rangle$；$j=0,\frac12,1,\dots$，$m=-j,-j+1,\dots,j$，对每个 $j$ 共 $2j+1$ 个态。本页统一记 $J_3$（即 $J_z$，与球坐标 $\varphi$ 对应）。
- 轨道角动量与球谐：球谐页取无量纲的 $\boldsymbol L=\boldsymbol r\times\boldsymbol p/\hbar$（$\boldsymbol r,\boldsymbol p$ 为位置、动量算符），在球坐标 $(\theta,\varphi)$ 中 $L_3=-\mathrm{i}\partial_\varphi$，$L_\pm=L_1\pm\mathrm{i}L_2$；球谐函数 $Y_{lm}(\theta,\varphi)=\langle\theta\varphi|lm\rangle$ 满足 $L^2Y_{lm}=l(l+1)Y_{lm}$、$L_3Y_{lm}=mY_{lm}$，$l=0,1,2,\dots$。若改用带 $\hbar$ 的 $\boldsymbol J=\hbar\boldsymbol L$，则 $j=l$，两式右端分别乘上 $\hbar^2$ 与 $\hbar$。
- 耦合：独立角动量 $\boldsymbol J_1,\boldsymbol J_2$ 的总角动量为 $\boldsymbol J=\boldsymbol J_1+\boldsymbol J_2$，$J_\pm=J_{1\pm}+J_{2\pm}$；乘积基 $|j_1m_1j_2m_2\rangle$ 与总角动量基 $|j_1j_2jm\rangle$ 由 Clebsch–Gordan 系数（CG 系数）$C^{jm}_{m_1m_2}=\langle j_1m_1j_2m_2|jm\rangle$ 相连，并满足 $\sum_{m_1m_2}(C^{jm}_{m_1m_2})^*C^{j'm'}_{m_1m_2}=\delta_{jj'}\delta_{mm'}$。
- 相位与量纲：三页统一取标准相位（Condon–Shortley 约定），使 $J_\pm$ 的矩阵元为非负实数，球谐最高权态 $Y_{ll}=c_l(\sin\theta)^le^{\mathrm{i}l\varphi}$ 中的归一化常数 $c_l$ 也按此约定取定符号；$j,m,l$ 与 CG 系数无量纲，$J_i$ 的量纲为 $\hbar$、$J^2$ 为 $\hbar^2$。

## 例题

!!! example "例 1（同一个 $j=1$ 的三页读法）"
    取一个 $j=1$ 的角动量，$J_3$ 的本征基按 $m=1,0,-1$ 记为 $\{|1,1\rangle,|1,0\rangle,|1,-1\rangle\}$，统一用标准相位。请分别从三张子页出发：(1) 写出 $J_\pm$、$J_1$、$J_2$ 的 $3\times3$ 矩阵，核对 $[J_1,J_2]=\mathrm{i}\hbar J_3$ 与 $J^2=2\hbar^2I$；(2) 归一化 $Y_{11}=c_1\sin\theta\,e^{\mathrm{i}\varphi}$，求出 $Y_{10}$、$Y_{1,-1}$，并说明三个球谐与 $(x,y,z)/r$ 的关系；(3) 把两个 $j=1$ 的角动量合成，构造总 $j=2$ 与 $j=1$ 的最高权态，核对维数 $9=5+3+1$。三问合起来说明三页描述的是同一个三维对象。

??? note "解答"
    **（1）代数页的读法。** 由[角动量代数与本征谱](angular-momentum-algebra.md)的定理 5.1，标准相位下 $J_\pm|1m\rangle=\hbar\sqrt{2-m(m\pm1)}\,|1,m\pm1\rangle$。按 $m=1,0,-1$ 的次序，
    
    $$J_+=\hbar\begin{pmatrix}0&\sqrt2&0\\0&0&\sqrt2\\0&0&0\end{pmatrix},\qquad J_-=\hbar\begin{pmatrix}0&0&0\\\sqrt2&0&0\\0&\sqrt2&0\end{pmatrix}.$$
    
    同页定理 4.1 给出 $J_3=\hbar\operatorname{diag}(1,0,-1)$ 与 $J^2=2\hbar^2I$；由 $J_1=(J_++J_-)/2$、$J_2=(J_+-J_-)/(2\mathrm{i})$，
    
    $$J_1=\frac{\hbar}{\sqrt2}\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix},\qquad J_2=\frac{\mathrm{i}\hbar}{\sqrt2}\begin{pmatrix}0&-1&0\\1&0&-1\\0&1&0\end{pmatrix}.$$
    
    直接相乘得
    
    $$J_1J_2-J_2J_1=\mathrm{i}\hbar^2\operatorname{diag}(1,0,-1)=\mathrm{i}\hbar J_3,\qquad J_1^2+J_2^2+J_3^2=2\hbar^2I,$$
    
    与定理 4.1 的 $j=1$ 一致；$J_+|1,1\rangle=J_-|1,-1\rangle=0$ 对应阶梯在两端停住。
    
    **（2）球谐页的读法。** 由[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md)的定理 2.1，最高权态为 $Y_{11}=c_1\sin\theta\,e^{\mathrm{i}\varphi}$。归一化条件
    
    $$\int|Y_{11}|^2\,\mathrm{d}\Omega=|c_1|^2\int_0^{2\pi}\mathrm{d}\varphi\int_0^\pi\sin^3\theta\,\mathrm{d}\theta=|c_1|^2\frac{8\pi}{3}=1,$$
    
    取标准相位 $c_1=-\sqrt{3/(8\pi)}$。用同一子页定义 1.1 的 $L_-$ 逐级下降，
    
    $$L_-Y_{11}=\sqrt2\,Y_{10}=\sqrt{\frac{3}{2\pi}}\cos\theta,\qquad L_-Y_{10}=\sqrt2\,Y_{1,-1}=\sqrt{\frac{3}{4\pi}}\sin\theta\,e^{-\mathrm{i}\varphi},$$
    
    得
    
    $$Y_{11}=-\sqrt{\frac{3}{8\pi}}\sin\theta\,e^{\mathrm{i}\varphi},\qquad Y_{10}=\sqrt{\frac{3}{4\pi}}\cos\theta,\qquad Y_{1,-1}=\sqrt{\frac{3}{8\pi}}\sin\theta\,e^{-\mathrm{i}\varphi}.$$
    
    由 $x\pm\mathrm{i}y=r\sin\theta\,e^{\pm\mathrm{i}\varphi}$、$z=r\cos\theta$，
    
    $$Y_{1,\pm1}=\mp\sqrt{\frac{3}{8\pi}}\frac{x\pm\mathrm{i}y}{r},\qquad Y_{10}=\sqrt{\frac{3}{4\pi}}\frac{z}{r}.$$
    
    三个 $Y_{1m}$ 与 $(x,y,z)/r$ 张成同一个三维空间；同页命题 3.1 的 $2\pi$ 转动符号 $(-1)^{2l}=1$ 与单值性一致。
    
    **（3）耦合页的读法。** 由[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)的定理 2.1，两个 $j=1$ 的角动量给出总 $j=0,1,2$，各出现一次：
    
    $$\sum_{j=0}^{2}(2j+1)=1+3+5=9=(2\cdot1+1)^2.$$
    
    记两个因子的本征态为 $|1,m\rangle_1$、$|1,m\rangle_2$，总角动量态记为 $|j,m\rangle$。最高权态唯一，$|2,2\rangle=|1,1\rangle_1|1,1\rangle_2$；用 $J_-=J_{1-}+J_{2-}$ 与同页命题 4.1 的递推（即代数页定理 5.1 的矩阵元），
    
    $$J_-|2,2\rangle=\hbar\sqrt2\big(|1,0\rangle_1|1,1\rangle_2+|1,1\rangle_1|1,0\rangle_2\big)=2\hbar|2,1\rangle,$$
    
    故
    
    $$|2,1\rangle=\frac{1}{\sqrt2}\big(|1,0\rangle_1|1,1\rangle_2+|1,1\rangle_1|1,0\rangle_2\big).$$
    
    在 $m=1$ 子空间与 $|2,1\rangle$ 正交的态是
    
    $$|1,1\rangle=\frac{1}{\sqrt2}\big(|1,0\rangle_1|1,1\rangle_2-|1,1\rangle_1|1,0\rangle_2\big),$$
    
    它满足 $J_+|1,1\rangle=0$，故是 $j=1$ 的最高权态。$j=2$ 与 $j=1$ 的块各给出 $5$ 与 $3$ 个态，加上 $j=0$ 的 $1$ 个态，维数 $5+3+1=9$ 与乘积空间 $(2\cdot1+1)^2=9$ 一致；系数 $1/\sqrt2$ 与命题 4.1 在 $j=2,m=1$ 的一行相符，即 $C^{2,1}_{1,0}=C^{2,1}_{0,1}=1/\sqrt2$。
    
    **核对。** 三问描述的是同一个 $j=1$ 的角动量空间：代数矩阵、三个 $Y_{1m}$ 与耦合分解中 $j=1$ 块的维数都是 $2j+1=3$。代数与耦合中的角动量矩阵元带 $\hbar$（$J^2$ 带 $\hbar^2$），球谐用无量纲的 $\boldsymbol L$；令 $\boldsymbol J=\hbar\boldsymbol L$ 后，$L^2$ 的 $2$ 变为 $2\hbar^2$，$L_3$ 的 $m=\pm1,0$ 变为 $\pm\hbar,0$，与[角动量代数与本征谱](angular-momentum-algebra.md)的定理 4.1 的谱对齐。取 $l=0$（$j=0$）时 $2j+1=1$，球谐只剩 $Y_{00}=1/\sqrt{4\pi}$，三页同时退化为标量情形。

## 相关页面

- 子页：[角动量代数与本征谱](angular-momentum-algebra.md)——转动群、升降算符与谱；[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md)——坐标实现、整数谱与多重态；[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)——张量积分解与 CG 系数。
- 平行路线：[态、表象与测量](cohen-states.md)——从波函数出发的平行主线入口；[角动量与自旋](cohen-spin.md)——同一主题的波函数与自旋矩阵讲法。
- 数学工具：[数学物理方法](../../math/math-physics/index.md)——球坐标、分离变量与特殊函数；[特殊函数](../../math/math-physics/special-functions.md)——球谐函数与 Legendre 多项式；[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)——张量积与酉矩阵。
- 入门图像：[氢原子与角动量](../quantum/hydrogen.md)——库仑势中 $l$ 与 $m$ 的物理实例；[自旋与泡利矩阵](../quantum/spin.md)——$j=\frac12$ 的最小非平凡表示。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
