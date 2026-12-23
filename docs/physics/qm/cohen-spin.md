# 角动量与自旋

角动量（angular momentum）在量子力学里有两套实现：轨道角动量作用在波函数上，自旋（spin）$\boldsymbol S$ 没有经典对应，却服从同一组对易关系，而且它的态空间只有二维。本页从对易关系定出角动量的谱，在位置表象中写出球谐函数，再用 Pauli 矩阵描述自旋 $1/2$，最后解出静磁场中自旋的进动规律。

!!! tip "前置与后续"
    前置：[态矢量与表象](cohen-states-vectors.md)中的基展开与[测量与不确定关系](cohen-states-measurement.md)中的测量假设。

    后续：[相对论性电子方程与自旋](dirac-equation.md)；平行路线从[角动量与对称性](angular-momentum.md)出发。

## 1. 角动量算符与对易关系

轨道角动量与自旋的物理来源不同，但实验只测量分量与合成；只要对易关系相同，后面的谱与矩阵就一字不改地适用。

!!! abstract "定义 1.1（角动量算符）"
    设 $J_x,J_y,J_z$ 是三个厄米算符。若满足

    $$[J_i,J_j]=\mathrm{i}\hbar\,\varepsilon_{ijk}J_k,\qquad i,j,k\in\{x,y,z\},$$

    则称它们为一个**角动量**，其中 $\varepsilon_{ijk}$ 是 Levi–Civita 符号、重复指标求和。定义 $J^{2}=J_x^{2}+J_y^{2}+J_z^{2}$；轨道角动量 $\boldsymbol L=\boldsymbol r\times\boldsymbol p$（$\boldsymbol r,\boldsymbol p$ 为位置与动量算符）与自旋 $\boldsymbol S$ 都满足这组关系。

!!! abstract "定理 1.1（总角动量平方与各分量对易）"
    对任意角动量，$[J^{2},J_i]=0$（$i=x,y,z$），故 $J^{2}$ 与 $J_z$ 有共同本征基。

??? note "证明"
    **要证**：$[J^{2},J_z]=0$，其余分量由指标轮换同理。

    **已知**：$[J_x,J_y]=\mathrm{i}\hbar J_z$、$[J_y,J_z]=\mathrm{i}\hbar J_x$、$[J_z,J_x]=\mathrm{i}\hbar J_y$；$[A^{2},C]=A[A,C]+[A,C]A$。

    **第一步（$J_x^2$ 与 $J_y^2$ 的贡献相消）**：

    $$[J_x^{2},J_z]=J_x[J_x,J_z]+[J_x,J_z]J_x=-\mathrm{i}\hbar(J_xJ_y+J_yJ_x),$$

    $$[J_y^{2},J_z]=J_y[J_y,J_z]+[J_y,J_z]J_y=\mathrm{i}\hbar(J_yJ_x+J_xJ_y),$$

    两项相加为零；又 $[J_z^{2},J_z]=0$。

    **结论**：$[J^{2},J_z]=[J_x^{2},J_z]+[J_y^{2},J_z]+[J_z^{2},J_z]=0$，轮换指标即得 $[J^{2},J_i]=0$。$\square$

!!! abstract "定义 1.2（升降算符）"
    定义

    $$J_+=J_x+\mathrm{i}J_y,\qquad J_-=J_x-\mathrm{i}J_y,$$

    称为**升降算符**。它们互为厄米共轭，$J_\pm^{\dagger}=J_\mp$。由定义 1.1 与定理 1.1 直接验算得

    $$[J_z,J_\pm]=\pm\hbar J_\pm,\qquad [J_+,J_-]=2\hbar J_z,\qquad J_\mp J_\pm=J^{2}-J_z^{2}\mp\hbar J_z,\qquad [J^{2},J_\pm]=0.$$

## 2. 角动量的谱

对易关系不仅保证 $J^{2}$ 与 $J_z$ 有共同本征矢，还迫使本征值取一组离散值；推导只用升降算符与范数非负，不依赖具体的波函数。

!!! abstract "定理 2.1（角动量的谱）"
    在有限维态空间或 $J^{2}$ 的离散谱子空间内，$J^{2}$ 与 $J_z$ 有共同本征矢 $|j,m\rangle$：

    $$J^{2}|j,m\rangle=j(j+1)\hbar^{2}|j,m\rangle,\qquad J_z|j,m\rangle=m\hbar|j,m\rangle.$$

    则 $j$ 为非负整数或半整数；对固定 $j$，$m=-j,-j+1,\dots,j$，共 $2j+1$ 个值。

??? note "证明"
    **要证**：$j$ 为整数或半整数，且 $m=-j,-j+1,\dots,j$。

    **已知**：$[J_z,J_\pm]=\pm\hbar J_\pm$、$[J^{2},J_\pm]=0$、$J_\pm^\dagger=J_\mp$、$J_\mp J_\pm=J^{2}-J_z^{2}\mp\hbar J_z$；记 $J_z|m\rangle=\hbar m|m\rangle$、$J^{2}|m\rangle=\hbar^{2}\lambda|m\rangle$。

    **第一步（升降与范数）**：由对易关系，$J_\pm|m\rangle$ 仍是共同本征态且 $m$ 改变 $\pm1$；其范数为

    $$\|J_\pm|m\rangle\|^{2}=\langle m|J_\mp J_\pm|m\rangle=\hbar^{2}\big[\lambda-m(m\pm1)\big]\ge0.$$

    两式分别给出 $\lambda\ge m(m+1)$ 与 $\lambda\ge m(m-1)$，故 $m$ 有上下界。

    **第二步（阶梯终止）**：设上下端为 $m_+$、$m_-$，则 $J_+|m_+\rangle=0$、$J_-|m_-\rangle=0$，代入上式得

    $$\lambda=m_+(m_++1)=m_-(m_--1).$$

    两式相减得 $(m_++m_-)(m_+-m_-+1)=0$；因 $m_+\ge m_-$，故 $m_-=-m_+$，记 $j=m_+\ge0$。

    **第三步（量子化）**：从 $m_-$ 到 $m_+$ 每次加 $1$，步数 $2j$ 为非负整数，故 $j=0,\frac12,1,\dots$，$m=-j,\dots,j$ 共 $2j+1$ 个。

    **结论**：角动量谱由 $j$ 标记，$J_z$ 在多重态内取 $2j+1$ 个等间距值。$\square$

## 3. 轨道角动量与球谐函数

位置表象中 $\boldsymbol L=\boldsymbol r\times\boldsymbol p=-\mathrm{i}\hbar\,\boldsymbol r\times\nabla$；由 $[r_i,p_j]=\mathrm{i}\hbar\delta_{ij}$（$\delta_{ij}$ 为 Kronecker 符号）得 $[L_i,L_j]=\mathrm{i}\hbar\varepsilon_{ijk}L_k$，故第 2 节的谱理论适用，角动量量子数记作 $l$。$\boldsymbol L$ 的分量只作用在角度变量上，本征函数是球谐函数（spherical harmonic）；与自旋不同，波函数的单值性把 $l$ 限制为整数。

!!! abstract "定义 3.1（球谐函数）"
    位置表象中 $L_z=-\mathrm{i}\hbar\,\partial_\varphi$（$\theta,\varphi$ 为球坐标的极角与方位角）。若函数 $Y_{lm}(\theta,\varphi)$ 满足

    $$L^{2}Y_{lm}=l(l+1)\hbar^{2}Y_{lm},\qquad L_zY_{lm}=m\hbar Y_{lm},$$

    且在全立体角归一化 $\int_0^{2\pi}\int_0^{\pi}|Y_{lm}|^{2}\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi=1$，则称为**球谐函数**，其中 $l,m$ 为常数。按 Condon–Shortley 相位约定，$Y_{00}=1/\sqrt{4\pi}$，$Y_{10}=\sqrt{3/(4\pi)}\cos\theta$，$Y_{1,\pm1}=\mp\sqrt{3/(8\pi)}\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\varphi}$。

球坐标下的角动量与特殊函数见[氢原子与角动量](../quantum/hydrogen.md)。

!!! abstract "定理 3.1（轨道角动量的量子数为整数）"
    对轨道角动量，$l$ 与 $m$ 只能取整数；对固定 $l$，$m=-l,-l+1,\dots,l$。

??? note "证明"
    **要证**：$m\in\mathbb{Z}$、$l\in\mathbb{Z}$，且 $m=-l,-l+1,\dots,l$。

    **已知**：位置表象中 $L_z=-\mathrm{i}\hbar\,\partial_\varphi$；波函数在全空间单值，故 $Y(\theta,\varphi+2\pi)=Y(\theta,\varphi)$；$L_zY=m\hbar Y$；定理 2.1 的阶梯中 $l-m$ 是非负整数。

    **第一步（解 $L_z$ 的本征方程）**：$L_zY=m\hbar Y$ 即 $\partial_\varphi Y=\mathrm{i}mY$，故 $Y(\theta,\varphi)=F(\theta)\mathrm{e}^{\mathrm{i}m\varphi}$。

    **第二步（单值性给出 $m$ 为整数）**：令 $\varphi\to\varphi+2\pi$，

    $$F(\theta)\mathrm{e}^{\mathrm{i}m(\varphi+2\pi)}=F(\theta)\mathrm{e}^{\mathrm{i}m\varphi}\quad\Longrightarrow\quad \mathrm{e}^{2\pi\mathrm{i}m}=1,$$

    故 $m\in\mathbb{Z}$。

    **第三步（$l$ 随 $m$ 同为整数）**：定理 2.1 给出 $l-m$ 是非负整数；既然 $m$ 是整数，$l$ 也是整数。

    **结论**：轨道角动量的 $l,m$ 都是整数，$m$ 取 $2l+1$ 个值；自旋没有单值性约束，可以取半整数。$\square$

## 4. 自旋 1/2 与 Pauli 矩阵

斯特恩–盖拉赫实验把银原子束放入非均匀磁场，束流只分裂成两束，对应自旋沿磁场方向的两个取值 $\pm\hbar/2$。这说明自旋 $1/2$ 的态空间是二维的，没有经典对应，只能由 $2\times2$ 矩阵描述；直观讲法见[自旋与泡利矩阵](../quantum/spin.md)。

!!! abstract "定义 4.1（自旋算符与 Pauli 矩阵）"
    自旋 $1/2$ 的算符为 $\boldsymbol S=\frac{\hbar}{2}\boldsymbol\sigma$，其中 $\boldsymbol\sigma=(\sigma_x,\sigma_y,\sigma_z)$ 的三个**Pauli 矩阵**为

    $$\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad \sigma_y=\begin{pmatrix}0&-\mathrm{i}\\ \mathrm{i}&0\end{pmatrix},\qquad \sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.$$

    取基 $|+\rangle=(1,0)^{\mathsf T}$、$|-\rangle=(0,1)^{\mathsf T}$，则 $S_z|\pm\rangle=\pm\frac{\hbar}{2}|\pm\rangle$，$S^{2}|\pm\rangle=\frac{3}{4}\hbar^{2}|\pm\rangle$。

!!! abstract "定理 4.1（Pauli 矩阵的代数）"
    Pauli 矩阵满足（$I$ 为单位算符）

    $$\sigma_i^{2}=I,\qquad \sigma_i\sigma_j+\sigma_j\sigma_i=2\delta_{ij}I,\qquad \sigma_i\sigma_j=\mathrm{i}\varepsilon_{ijk}\sigma_k\ (i\ne j),$$

    每个 $\sigma_i$ 的本征值都是 $\pm1$，且 $\operatorname{Tr}\sigma_i=0$。

??? note "证明"
    **要证**：$\sigma_i^{2}=I$、$\{\sigma_i,\sigma_j\}=2\delta_{ij}I$、$\sigma_i\sigma_j=\mathrm{i}\varepsilon_{ijk}\sigma_k$（$i\ne j$），以及本征值为 $\pm1$、迹为零。

    **已知**：三个矩阵的显式形式（定义 4.1）；矩阵乘法与迹的定义。

    **第一步（平方与两两乘积）**：直接相乘得 $\sigma_x^{2}=\sigma_y^{2}=\sigma_z^{2}=I$；又

    $$\sigma_x\sigma_y=\begin{pmatrix}\mathrm{i}&0\\0&-\mathrm{i}\end{pmatrix}=\mathrm{i}\sigma_z,\qquad \sigma_y\sigma_x=-\mathrm{i}\sigma_z.$$

    轮换 $x\to y\to z$ 得 $\sigma_y\sigma_z=\mathrm{i}\sigma_x$、$\sigma_z\sigma_x=\mathrm{i}\sigma_y$，反向乘积取负号；于是 $i\ne j$ 时 $\sigma_i\sigma_j+\sigma_j\sigma_i=0$，结合第一步即得反对易关系与乘积公式。

    **第二步（本征值与迹）**：对任意单位矢量 $\boldsymbol u$，令 $A=\sum_i u_i\sigma_i$。由反对易关系，$i\ne j$ 的交叉项两两相消，故

    $$A^{2}=\sum_{i,j}u_iu_j\sigma_i\sigma_j=\sum_i u_i^{2}I=I.$$

    故 $A$ 的本征值 $\mu$ 满足 $\mu^2=1$，即 $\mu=\pm1$；取 $\boldsymbol u=\boldsymbol e_x,\boldsymbol e_y,\boldsymbol e_z$ 即知三个 $\sigma_i$ 的本征值都是 $\pm1$。显式形式的对角元之和都为零，故 $\operatorname{Tr}\sigma_i=0$。

    **结论**：Pauli 矩阵满足所述平方、反对易、乘积公式与本征值关系。$\square$

!!! abstract "定义 4.2（任意方向的自旋本征态）"
    设单位矢量 $\boldsymbol u=(\sin\theta\cos\varphi,\sin\theta\sin\varphi,\cos\theta)$，$S_u=\boldsymbol S\cdot\boldsymbol u$。本征值为 $+\frac{\hbar}{2}$ 的归一化本征态为

    $$|+u\rangle=\cos\frac{\theta}{2}\,\mathrm{e}^{-\mathrm{i}\varphi/2}|+\rangle+\sin\frac{\theta}{2}\,\mathrm{e}^{\mathrm{i}\varphi/2}|-\rangle,$$

    与之正交的本征态 $|-u\rangle$ 取本征值 $-\frac{\hbar}{2}$。特别地，$\boldsymbol u=\boldsymbol e_x$ 时 $|+u\rangle=|+_x\rangle$。

!!! abstract "命题 4.1（任意方向自旋态的极化）"
    设 $|+u\rangle$ 为定义 4.2 的 $S_u$ 本征态，则 $\langle\sigma_i\rangle=u_i$，即

    $$\langle\sigma_x\rangle=\sin\theta\cos\varphi,\qquad \langle\sigma_y\rangle=\sin\theta\sin\varphi,\qquad \langle\sigma_z\rangle=\cos\theta.$$

??? note "证明"
    **要证**：上述三个期望值。

    **已知**：$|+u\rangle$ 的展开式（定义 4.2）；定义 4.1 的 Pauli 矩阵与本征态 $|+\rangle,|-\rangle$。

    **第一步（两个系数）**：记 $c_+=\cos\frac{\theta}{2}\mathrm{e}^{-\mathrm{i}\varphi/2}$、$c_-=\sin\frac{\theta}{2}\mathrm{e}^{\mathrm{i}\varphi/2}$。则 $|c_+|^2=\cos^2\frac{\theta}{2}$、$|c_-|^2=\sin^2\frac{\theta}{2}$，且

    $$c_+^*c_-=\frac12\sin\theta\,\mathrm{e}^{\mathrm{i}\varphi}.$$

    **第二步（期望值）**：由定义 4.1，$\langle\sigma_x\rangle=2\operatorname{Re}(c_+^*c_-)$、$\langle\sigma_y\rangle=2\operatorname{Im}(c_+^*c_-)$、$\langle\sigma_z\rangle=|c_+|^2-|c_-|^2$；代入第一步即得上式。

    **结论**：自旋指向 $\boldsymbol u$，即 $\langle\sigma_i\rangle=u_i$。$\square$

自旋与多电子原子的交换对称性见[交换对称性与多电子原子](../quantum/many-electron.md)。

## 5. 磁场中的自旋与拉莫尔进动

自旋具有磁矩 $\boldsymbol\mu=\gamma\boldsymbol S$（$\gamma$ 为旋磁比），在静磁场中能量为 $-\boldsymbol\mu\cdot\boldsymbol B$。$S_z$ 与 $S_x,S_y$ 不对易，所以自旋不会停留在能量本征态上，而会绕磁场方向进动。

!!! abstract "定理 5.1（拉莫尔进动）"
    设磁场 $\boldsymbol B=B_0\boldsymbol e_z$，哈密顿量为 $H=-\gamma B_0S_z=\omega_0S_z$，其中 $\omega_0=-\gamma B_0$。若 $t=0$ 时自旋处于 $|+u(\theta,\varphi_0)\rangle$，则 $t\ge0$ 时

    $$|\psi(t)\rangle=|+u(\theta,\varphi_0+\omega_0t)\rangle,$$

    即极角 $\theta$ 不变、方位角以角速度 $\omega_0$ 匀速增加，且

    $$\langle S_x\rangle=\frac{\hbar}{2}\sin\theta\cos(\varphi_0+\omega_0t),\quad \langle S_y\rangle=\frac{\hbar}{2}\sin\theta\sin(\varphi_0+\omega_0t),\quad \langle S_z\rangle=\frac{\hbar}{2}\cos\theta.$$

??? note "推导"
    **要证**：上述态与期望值，即自旋绕 $\boldsymbol B$ 以角速度 $\omega_0$ 进动。

    **已知**：$|+\rangle,|-\rangle$ 是 $S_z$ 的本征态，$H$ 的本征值为 $E_\pm=\pm\frac{\hbar\omega_0}{2}$；$|+u\rangle$ 的表达式见定义 4.2；时间演化把每个能量本征分量乘上 $\mathrm{e}^{-\mathrm{i}E_\pm t/\hbar}$。

    **第一步（展开并加动力学相位）**：由 $E_+/\hbar=\omega_0/2$、$E_-/\hbar=-\omega_0/2$，

    $$|\psi(t)\rangle=\cos\frac{\theta}{2}\,\mathrm{e}^{-\mathrm{i}(\varphi_0+\omega_0t)/2}|+\rangle+\sin\frac{\theta}{2}\,\mathrm{e}^{\mathrm{i}(\varphi_0+\omega_0t)/2}|-\rangle.$$

    **第二步（与定义 4.2 对照）**：上式正是 $|+u(\theta,\varphi_0+\omega_0t)\rangle$，故 $\theta$ 不变而 $\varphi(t)=\varphi_0+\omega_0t$。

    **第三步（期望值）**：用命题 4.1 的 $\langle\sigma_i\rangle$，把 $\varphi$ 换成 $\varphi_0+\omega_0t$ 再乘 $\frac{\hbar}{2}$，即得上式。

    **结论**：自旋期望值绕 $\boldsymbol B$ 作圆锥运动，角速度 $\omega_0=-\gamma B_0$，称为**拉莫尔进动**（Larmor precession）。$\square$

上述推导把自旋当作孤立的二能级系统、取 $\gamma$ 为常数，忽略轨道–自旋耦合、相对论修正与辐射修正；这些效应不可忽略时需改用更完整的方程。对电子，$|\gamma|\simeq1.76\times10^{11}\ \mathrm{s^{-1}\,T^{-1}}$。再加一个同频旋转的横向场可实现共振翻转；自旋 $1/2$ 作为量子比特的完整处理见[二能级体系与量子信息](../quantum/qubit.md)。

## 例题

!!! example "例 1（电子在静磁场中的拉莫尔进动）"
    电子在 $B_0=1.0\ \mathrm{T}$ 的均匀磁场（沿 $+z$）中，$t=0$ 时自旋沿 $+x$ 方向，即处于 $|+_x\rangle$。已知电子的旋磁比 $\gamma=-1.76\times10^{11}\ \mathrm{s^{-1}\,T^{-1}}$。求：(1) 进动的角速度与频率；(2) 自旋第一次沿 $+y$ 方向的时刻；(3) 该时刻测量 $S_x$ 得 $+\frac{\hbar}{2}$ 的概率。

??? note "解答"
    **(1)** $\omega_0=-\gamma B_0=1.76\times10^{11}\ \mathrm{rad\,s^{-1}}$，$f=|\omega_0|/(2\pi)\simeq2.80\times10^{10}\ \mathrm{Hz}=28.0\ \mathrm{GHz}$。

    **(2)** 初态对应 $\theta=\frac{\pi}{2}$、$\varphi_0=0$。要自旋沿 $+y$，需 $\varphi(t)=\omega_0t=\frac{\pi}{2}$，故

    $$t=\frac{\pi}{2\omega_0}\simeq\frac{3.1416}{2\times1.76\times10^{11}}\ \mathrm{s}\simeq8.9\times10^{-12}\ \mathrm{s}.$$

    **(3)** 由 $|+_x\rangle$ 与 $|+u(\pi/2,\omega_0t)\rangle$ 的内积，测量 $S_x$ 得 $+\frac{\hbar}{2}$ 的概率为 $\cos^{2}(\omega_0t/2)$；代入 $\omega_0t=\frac{\pi}{2}$ 得 $\cos^{2}\frac{\pi}{4}=\frac{1}{2}$。

## 习题

1. 自旋 $1/2$ 粒子处于 $|+_y\rangle=\frac{1}{\sqrt2}(|+\rangle+\mathrm{i}|-\rangle)$。求测量 $S_z$ 得 $\pm\frac{\hbar}{2}$ 的概率，以及 $\langle S_x\rangle$、$\langle S_y\rangle$。
2. 证明：对任意归一化的自旋 $1/2$ 纯态，必有 $|\langle\boldsymbol S\rangle|=\frac{\hbar}{2}$。

??? note "习题答案"
    **1.** 展开系数的模平方各为 $\frac12$，故 $p(S_z=\pm\frac{\hbar}{2})=\frac12$；$\langle S_x\rangle=0$，$\langle S_y\rangle=\frac{\hbar}{2}$。

    **2.** 任一归一化态可写成 $c_+=\cos\frac{\theta}{2}\mathrm{e}^{-\mathrm{i}\varphi/2}$、$c_-=\sin\frac{\theta}{2}\mathrm{e}^{\mathrm{i}\varphi/2}$，即定义 4.2 的 $|+u(\theta,\varphi)\rangle$。由命题 4.1 的 $\langle\sigma_i\rangle$ 得 $\langle\sigma_x\rangle^{2}+\langle\sigma_y\rangle^{2}+\langle\sigma_z\rangle^{2}=1$，故 $|\langle\boldsymbol S\rangle|=\frac{\hbar}{2}\sqrt{1}=\frac{\hbar}{2}$。

## 相关页面

- 平行主题：[角动量代数与本征谱](angular-momentum-algebra.md)——转动生成元、升降算符与一般角动量谱（该页记 $J_3=J_z$）。
- 平行主题：[球谐函数与转动对称性](angular-momentum-spherical-harmonics.md)——轨道角动量、整数 $l$ 与 $2\pi$ 转动。
- 前置：[态、表象与测量](cohen-states.md)——态空间、测量假设与不确定关系的总览。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
