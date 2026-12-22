# 角动量与对称性

角动量（angular momentum）在量子力学里首先不是动力学量，而是转动对称性的生成元。只要三维空间的转动群确定，角动量的对易关系、本征谱与合成规则就全部确定，与具体系统无关。本页是这条主线的总览：三张子页依次处理代数与本征谱、球坐标下的实现与转动对称性、以及两个角动量的合成。

三页都以转动生成元 $\boldsymbol J$ 为出发点，区别只在拿它做什么：算谱、写空间波函数，或把两个角动量拼起来。与之平行的波函数路线从[态、表象与测量](cohen-states.md) 出发，经[角动量与自旋](cohen-spin.md) 用波函数与自旋矩阵处理同一组对象；上一站的[对称性与守恒律](symmetry-conservation.md) 已把连续对称性与守恒量的一般论证讲清，本页只把它落到转动群上。

!!! tip "前置与后续"
    前置：[对称性与守恒律](symmetry-conservation.md) 中的对称变换与守恒量；算符、对易关系与谱分解见[形式体系与态矢量](formalism.md)；球坐标与特殊函数见[数学物理方法](../../math/math-physics/index.md)。

    后续：读完三页后进入[定态微扰与散射](perturbation-scattering.md)，那里用分波展开与自旋轨道耦合；$j=\frac12$ 的最小实现见[自旋与泡利矩阵](../quantum/spin.md)，$l$ 取整数的实例见[氢原子与角动量](../quantum/hydrogen.md)。

## 本页内容

三页共用同一套记号，统一方式见后文「记号约定」；按表格顺序阅读，正好完成「定谱—实现—合成」三步。

| 页面 | 回答什么问题 |
| :--- | :--- |
| [角动量代数与本征谱](angular-momentum-algebra.md) | 转动生成元为什么满足 $[J_i,J_j]=\mathrm{i}\hbar\epsilon_{ijk}J_k$；升降算符怎样由范数非负把 $J_3$ 的谱切成有限阶梯；$j$、$m$ 的取值与标准相位下的矩阵元 |
| [球谐函数与转动对称性](angular-momentum-spherical-harmonics.md) | 怎样把 $\boldsymbol J$ 实现为 $\boldsymbol L=\boldsymbol r\times\boldsymbol p/\hbar$；球谐函数与整数 $l$ 来自波函数单值性；$2\pi$ 转动的符号、转动不变给出的守恒量与 $2j+1$ 重简并 |
| [角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md) | 两个独立角动量合成时总 $j$ 的取值范围与维数核对；CG 系数的正交归一与相位约定；升降算符给出的递推 |

## 一条主线

三页的共同枢纽是转动生成元 $\boldsymbol J$ 与由它给出的计数 $2j+1$。代数页把对易关系变成一条有限的 $m$ 阶梯，球谐页把同一组生成元实现成球面上的微分算符，耦合页则把两个不可约块张量积后再按 $2j+1$ 重新切块。三页的谱都只由转动群决定，与系统细节无关。

第一页只用群与代数。转动群非阿贝尔，两个无穷小转动的交换子仍是无穷小转动，把它写成矩阵就是 $[J_i,J_j]=\mathrm{i}\hbar\epsilon_{ijk}J_k$。有了对易关系，$J_\pm$ 把 $J_3$ 的本征值逐级移动，而范数非负迫使阶梯在两端停住；于是 $j=0,\frac12,1,\dots$、$m=-j,\dots,j$，升降算符的矩阵元也在标准相位下唯一确定。这一页没有哈密顿量，结论是纯几何的。

第二页把代数实现到空间波函数上。取 $\boldsymbol L=\boldsymbol r\times\boldsymbol p/\hbar$ 后，本征函数是球谐函数 $Y_{lm}$；最高权方程 $L_+Y_{ll}=0$ 给出 $Y_{ll}\propto(\sin\theta)^le^{il\varphi}$。波函数必须是空间点的单值函数，绕 $z$ 轴转 $2\pi$ 的不变性把半整数 $l$ 排除；代数允许的半整数谱由 $D_z(2\pi)=(-1)^{2j}$ 标记，其中只有整数分支能在空间中实现。转动不变再把角动量守恒与能级的 $2j+1$ 重简并接起来。

第三页把两个独立角动量放进同一个张量积空间。乘积基有 $(2j_1+1)(2j_2+1)$ 个态；最高权态唯一、逐级降梯以及对 $m$ 简并度的计数，把总角动量夹成 $|j_1-j_2|\le j\le j_1+j_2$，每个 $j$ 出现一次。CG 系数是乘积基与总角动量基之间的酉矩阵；对展开式两边施加 $J_\pm$ 并比较系数，得到相邻系数的递推，再配合归一化与相位约定，系数就完全确定。这一步的几何内容仍然是转动群的表示分解，与具体系统无关。

三页的推进是同一条推理链的三次实现：先写对称性给出的算符关系，再用升降算符与计数读出谱。把计数合在一起核对：

$$\begin{aligned}
\sum_{j=|j_1-j_2|}^{j_1+j_2}(2j+1)&=(2j_1+1)(2j_2+1),\\
2\otimes2&=3\oplus1,\\
1\otimes1&=5\oplus3\oplus1.
\end{aligned}$$

每个等式的左边是各总角动量块的维数之和，右边是乘积空间维数；两个自旋 $\frac12$ 的 $4$ 维空间与两个 $j=1$ 的 $9$ 维空间分别对得上。三页在 $j$ 为整数处汇合：$j=l$ 时，代数阶梯、球谐函数与矢量表示描述同一个三维空间，$2j+1=3$ 在代数里是阶梯级数，在球谐里是三个 $Y_{1m}$，在耦合里是 $1\otimes1$ 分解中的那一块。最后取 $j\gg1$ 的极限检查尺度：$j(j+1)/j^2=1+1/j\to1$，即 $J^2$ 的本征值趋于 $(j\hbar)^2$；相邻 $m$ 的间隔 $\hbar$ 相对于 $j\hbar$ 是 $1/j\to0$，离散阶梯在宏观极限下看起来连续。

## 记号约定

- 角动量：$\boldsymbol J=(J_1,J_2,J_3)$ 厄米，$[J_i,J_j]=\mathrm{i}\hbar\epsilon_{ijk}J_k$，$J^2=J_1^2+J_2^2+J_3^2$；升降算符 $J_\pm=J_1\pm\mathrm{i}J_2$，$J_\pm^\dagger=J_\mp$。
- 本征态与取值：$J^2|jm\rangle=\hbar^2j(j+1)|jm\rangle$，$J_3|jm\rangle=\hbar m|jm\rangle$，$j=0,\frac12,1,\dots$，$m=-j,-j+1,\dots,j$，共 $2j+1$ 个；本页统一用 $J_3$（与球坐标 $\varphi$ 对应，$J_3=J_z$）。
- 轨道角动量与球谐：球谐页取无量纲的 $\boldsymbol L=\boldsymbol r\times\boldsymbol p/\hbar$，$L_3=-\mathrm{i}\partial_\varphi$，$Y_{lm}(\theta,\varphi)=\langle\theta\varphi|lm\rangle$ 满足 $L^2Y_{lm}=l(l+1)Y_{lm}$、$L_3Y_{lm}=mY_{lm}$，$l=0,1,2,\dots$；若改写为带 $\hbar$ 的 $\boldsymbol J=\hbar\boldsymbol L$，则取 $j=l$，两式右端相应乘上 $\hbar^2$ 与 $\hbar$。
- 耦合：独立角动量 $\boldsymbol J_1,\boldsymbol J_2$ 的乘积基 $|j_1m_1j_2m_2\rangle$ 与总角动量基 $|j_1j_2jm\rangle$ 由 Clebsch–Gordan 系数（CG coefficient）$C^{jm}_{m_1m_2}=\langle j_1m_1j_2m_2|jm\rangle$ 相连，并满足 $\sum_{m_1m_2}(C^{jm}_{m_1m_2})^*C^{j'm'}_{m_1m_2}=\delta_{jj'}\delta_{mm'}$。
- 相位与量纲：三页统一取标准相位（Condon–Shortley），使 $J_\pm$ 的矩阵元为非负实数，球谐最高权态 $Y_{ll}=c_l(\sin\theta)^le^{il\varphi}$ 的归一化常数符号也按此约定固定；$j,m,l$ 与 CG 系数无量纲，$J_i$ 的量纲为 $\hbar$、$J^2$ 为 $\hbar^2$。

## 例题

!!! example "例 1（同一个 $j=1$ 的三种读法）"
    取一个 $j=1$ 的角动量，$J_3$ 的本征基按 $m=1,0,-1$ 记为 $\{|1,1\rangle,|1,0\rangle,|1,-1\rangle\}$，并统一用标准相位。
    请分别从三张子页出发：(1) 写出 $J_\pm$、$J_1$、$J_2$ 的 $3\times3$ 矩阵，核对 $[J_1,J_2]=\mathrm{i}\hbar J_3$ 与 $J^2=2\hbar^2I$；(2) 归一化 $Y_{11}=c_1\sin\theta\,e^{\mathrm{i}\varphi}$，求出 $Y_{10}$、$Y_{1,-1}$，并说明三个球谐与 $(x,y,z)/r$ 的关系；(3) 把 $1\otimes1$ 分解为总角动量块，构造 $j=2$ 与 $j=1$ 的最高权态并核对维数 $9=5+3+1$。
    三问合起来说明三页描述的是同一个三维对象。

??? note "解答"
    **（1）代数页的读法。** 由[角动量代数与本征谱](angular-momentum-algebra.md)的定理 5.1，在标准相位下 $J_\pm|1m\rangle=\hbar\sqrt{2-m(m\pm1)}\,|1,m\pm1\rangle$，于是按 $m=1,0,-1$ 的次序

    $$J_+=\hbar\begin{pmatrix}0&\sqrt2&0\\0&0&\sqrt2\\0&0&0\end{pmatrix},\qquad J_-=\hbar\begin{pmatrix}0&0&0\\\sqrt2&0&0\\0&\sqrt2&0\end{pmatrix}.$$

    由同页定理 4.1，$J_3=\hbar\operatorname{diag}(1,0,-1)$、$J^2=2\hbar^2I$。相加与相减得

    $$J_1=\frac{J_++J_-}{2}=\frac{\hbar}{\sqrt2}\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix},\qquad J_2=\frac{J_+-J_-}{2\mathrm{i}}=\frac{\mathrm{i}\hbar}{\sqrt2}\begin{pmatrix}0&-1&0\\1&0&-1\\0&1&0\end{pmatrix}.$$

    为核对 $[J_1,J_2]=\mathrm{i}\hbar J_3$，先算两个乘积：

    $$J_1J_2=\frac{\mathrm{i}\hbar^2}{2}\begin{pmatrix}1&0&-1\\0&0&0\\1&0&-1\end{pmatrix},\qquad J_2J_1=\frac{\mathrm{i}\hbar^2}{2}\begin{pmatrix}-1&0&-1\\0&0&0\\1&0&1\end{pmatrix}.$$

    相减得

    $$J_1J_2-J_2J_1=\mathrm{i}\hbar^2\begin{pmatrix}1&0&0\\0&0&0\\0&0&-1\end{pmatrix}=\mathrm{i}\hbar J_3.$$

    为核对 $J^2=2\hbar^2I$，再算平方：

    $$J_1^2=\frac{\hbar^2}{2}\begin{pmatrix}1&0&1\\0&2&0\\1&0&1\end{pmatrix},\qquad J_2^2=\frac{\hbar^2}{2}\begin{pmatrix}1&0&-1\\0&2&0\\-1&0&1\end{pmatrix}.$$

    相加再加 $J_3^2=\hbar^2\operatorname{diag}(1,0,1)$，得 $J_1^2+J_2^2+J_3^2=2\hbar^2I=J^2$，与定理 4.1 的 $j=1$ 一致；同时 $J_+|1,1\rangle=0$、$J_-|1,-1\rangle=0$ 也符合阶梯在两端停住。

    **（2）球谐页的读法。** 由[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md)的定理 2.1，最高权态为 $Y_{11}=c_1\sin\theta\,e^{\mathrm{i}\varphi}$；令 $Y_{11}=f(\theta)e^{\mathrm{i}\varphi}$ 并代入 $L_+Y_{11}=0$，得 $f'(\theta)-(\cot\theta)f(\theta)=0$，其解正是 $f=c_1\sin\theta$。归一化给出

    $$\int |Y_{11}|^2\,\mathrm{d}\Omega=|c_1|^2\int_0^{2\pi}\mathrm{d}\varphi\int_0^\pi\sin^3\theta\,\mathrm{d}\theta=|c_1|^2\frac{8\pi}{3}=1,$$

    故 $|c_1|=\sqrt{3/(8\pi)}$；标准相位取 $c_1=-\sqrt{3/(8\pi)}$。用 $L_-=-e^{-\mathrm{i}\varphi}(\partial_\theta-\mathrm{i}\cot\theta\,\partial_\varphi)$ 逐级下降：

    $$L_-Y_{11}=\sqrt2\,Y_{10}=\sqrt{\frac{3}{2\pi}}\cos\theta,\qquad L_-Y_{10}=\sqrt2\,Y_{1,-1}=\sqrt{\frac{3}{4\pi}}\sin\theta\,e^{-\mathrm{i}\varphi}.$$

    于是

    $$Y_{11}=-\sqrt{\frac{3}{8\pi}}\sin\theta\,e^{\mathrm{i}\varphi},\qquad Y_{10}=\sqrt{\frac{3}{4\pi}}\cos\theta,\qquad Y_{1,-1}=\sqrt{\frac{3}{8\pi}}\sin\theta\,e^{-\mathrm{i}\varphi}.$$

    它们正交归一：$\int Y_{1m}^*Y_{1m'}\,\mathrm{d}\Omega=\delta_{mm'}$。用 $x\pm\mathrm{i}y=r\sin\theta\,e^{\pm\mathrm{i}\varphi}$ 与 $z=r\cos\theta$ 改写：

    $$Y_{1,\pm1}=\mp\sqrt{\frac{3}{8\pi}}\,\frac{x\pm\mathrm{i}y}{r},\qquad Y_{10}=\sqrt{\frac{3}{4\pi}}\,\frac{z}{r}.$$

    由 $L_3=-\mathrm{i}\partial_\varphi$ 直接得 $L_3Y_{1m}=mY_{1m}$；又 $L_+Y_{11}=0$、$L_-Y_{11}=\sqrt2\,Y_{10}$，与 $L^2=L_-L_++L_3^2+L_3$ 给出 $L^2Y_{11}=(0+1+1)Y_{11}=2Y_{11}$，对另外两个 $Y_{1m}$ 同理。绕 $z$ 轴转 $2\pi$ 时 $e^{\mathrm{i}m\varphi}$ 乘上 $e^{2\pi\mathrm{i}m}=1$，与同页命题 3.1 的 $D_z(2\pi)Y_{1m}=(-1)^{2l}Y_{1m}=Y_{1m}$ 一致。三个 $Y_{1m}$ 张成的空间与 $(x,y,z)/r$ 张成的空间相同，正是 $j=1$ 的三维表示。

    **（3）耦合页的读法。** 由[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)的定理 2.1，$1\otimes1$ 分解为 $j=0,1,2$，每个 $j$ 出现一次：

    $$\sum_{j=0}^{2}(2j+1)=1+3+5=9=(2\cdot1+1)^2.$$

    最高权态唯一，$|2,2\rangle=|1,1\rangle_1|1,1\rangle_2$。用 $J_-=J_{1-}+J_{2-}$ 与同页命题 4.1 的递推（等价于代数页定理 5.1 的矩阵元），

    $$J_-|2,2\rangle=\hbar\sqrt2\big(|1,0\rangle_1|1,1\rangle_2+|1,1\rangle_1|1,0\rangle_2\big)=2\hbar|2,1\rangle,$$

    故

    $$|2,1\rangle=\frac{1}{\sqrt2}\big(|1,0\rangle_1|1,1\rangle_2+|1,1\rangle_1|1,0\rangle_2\big).$$

    继续下降得到 $j=2$ 的其余态：

    $$|2,0\rangle=\frac{1}{\sqrt6}\big(|1,1\rangle_1|1,-1\rangle_2+2|1,0\rangle_1|1,0\rangle_2+|1,-1\rangle_1|1,1\rangle_2\big),$$

    $$|2,-1\rangle=\frac{1}{\sqrt2}\big(|1,0\rangle_1|1,-1\rangle_2+|1,-1\rangle_1|1,0\rangle_2\big),\qquad |2,-2\rangle=|1,-1\rangle_1|1,-1\rangle_2.$$

    在 $M=1$ 子空间与 $|2,1\rangle$ 正交的态是

    $$|1,1\rangle=\frac{1}{\sqrt2}\big(|1,0\rangle_1|1,1\rangle_2-|1,1\rangle_1|1,0\rangle_2\big),$$

    代入 $J_+=J_{1+}+J_{2+}$ 得 $J_+|1,1\rangle=0$，故它确实是 $j=1$ 的最高权态；这也给出 $C^{2,1}_{1,0}=C^{2,1}_{0,1}=1/\sqrt2$，与命题 4.1 在 $j=2,m=1$ 的一行一致。再次下降并取与 $|2,0\rangle$ 正交的组合，得

    $$|1,0\rangle=\frac{1}{\sqrt2}\big(|1,-1\rangle_1|1,1\rangle_2-|1,1\rangle_1|1,-1\rangle_2\big),\qquad |1,-1\rangle=\frac{1}{\sqrt2}\big(|1,-1\rangle_1|1,0\rangle_2-|1,0\rangle_1|1,-1\rangle_2\big),$$

    而 $j=0$ 的单态为

    $$|0,0\rangle=\frac{1}{\sqrt3}\big(|1,1\rangle_1|1,-1\rangle_2-|1,0\rangle_1|1,0\rangle_2+|1,-1\rangle_1|1,1\rangle_2\big).$$

    其中 $|0,0\rangle$ 的系数平方和为 $3\times\frac13=1$，且与 $|2,0\rangle$ 的内积为 $(1+1-2)/\sqrt{18}=0$。连同 $j=2$ 的五个态，共 $5+3+1=9$ 个正交归一的态，正好构成 $3\times3$ 乘积空间的完整基。

    **核对。** 三问描述的是同一个 $j=1$ 不可约表示：代数矩阵的维数是 $2j+1=3$，球谐的维数是 $2l+1=3$，耦合分解中 $j=1$ 块的维数也是 $3$。量纲上，代数与耦合的矩阵元带 $\hbar$（$J^2$ 带 $\hbar^2$），球谐用无量纲的 $\boldsymbol L$；令 $\boldsymbol J=\hbar\boldsymbol L$ 后，$L^2$ 的 $2$ 变为 $2\hbar^2$，$L_3$ 的 $m=\pm1,0$ 变为 $\pm\hbar,0$，与定理 4.1 的谱完全对齐。最高权态的相位取定后，递推得到的所有系数与以上结果一致。最后取 $l=0$（$j=0$）的特例：$2j+1=1$，球谐只剩 $Y_{00}=1/\sqrt{4\pi}$，$0\otimes0$ 也只有一维，三页同时退化为标量情形。

## 相关页面

- 子页：[角动量代数与本征谱](angular-momentum-algebra.md)——转动群、升降算符、谱与矩阵元，三页的代数基础。
- 子页：[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md)——同一组生成元在球坐标下的实现、整数谱与多重态。
- 子页：[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)——张量积分解、CG 系数的正交性与递推。
- 平行路线：[态、表象与测量](cohen-states.md)——从波函数出发的平行主线入口。
- 平行路线：[角动量与自旋](cohen-spin.md)——同一主题的波函数与自旋矩阵讲法。
- 数学工具：[特殊函数](../../math/math-physics/special-functions.md)——球谐函数、Legendre 多项式与相关函数的性质。
- 数学工具：[数学物理方法](../../math/math-physics/index.md)——球坐标、分离变量与特殊函数。
- 数学工具：[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)——张量积、酉矩阵与谱定理。
- 入门图像：[氢原子与角动量](../quantum/hydrogen.md)——库仑问题中的 $l$ 与 $m$，球谐的物理实例。
- 入门图像：[自旋与泡利矩阵](../quantum/spin.md)——$j=\frac12$ 的最小非平凡表示。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
