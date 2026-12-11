# 角动量与自旋

角动量在量子力学里有双重身份：作为轨道角动量 $\boldsymbol{L}=\boldsymbol{R}\times\boldsymbol{P}$ 它有具体的波函数实现，作为自旋 $\boldsymbol{S}$ 它连“空间运动”都不需要。两者共享同一组对易关系，因而共享同一份谱——$j(j+1)\hbar^{2}$ 与 $m\hbar$。本页从对易关系出发推出这份谱，再落到 $l$ 为整数的球谐函数、自旋 $1/2$ 的 Pauli 矩阵，最后解出静磁场中自旋的拉莫尔进动。

!!! tip "前置与后续"
    前置：[态、表象与测量](cohen-states.md)中的态空间、测量假设与不确定关系；[氢原子与角动量](../quantum/hydrogen.md)中的球坐标与球谐函数。
    
    后续：[自旋与泡利矩阵](../quantum/spin.md)给出 Stern–Gerlach 实验的入门图像；[二能级体系与量子信息](../quantum/qubit.md)把自旋 $1/2$ 当作量子比特；[交换对称性与多电子原子](../quantum/many-electron.md)讨论自旋与全同粒子。

## 1. 角动量算符与对易关系

角动量的全部代数结构都压在一组对易关系里。轨道角动量与自旋的物理来源不同，但只要对易关系相同，后面的谱理论就一字不改地适用。

!!! abstract "定义 1.1（角动量算符）"
    三个厄米算符 $J_x,J_y,J_z$ 若满足
    
    $$[J_i,J_j]=\mathrm{i}\hbar\,\varepsilon_{ijk}J_k,\qquad i,j,k\in\{x,y,z\},$$
    
    则称它们为一个**角动量**（angular momentum），其中 $\varepsilon_{ijk}$ 是 Levi-Civita 符号、重复指标求和。定义 $J^{2}=J_x^{2}+J_y^{2}+J_z^{2}$。轨道角动量 $\boldsymbol{L}=\boldsymbol{R}\times\boldsymbol{P}$ 与自旋 $\boldsymbol{S}$ 都满足这组关系。

!!! abstract "命题 1.1（总角动量的平方与各分量对易）"
    对任意角动量，$[J^{2},J_i]=0$（$i=x,y,z$）。

??? note "证明"
    **要证**：$[J^{2},J_z]=0$，其余分量由指标的轮换对称同理。
    
    **已知**：$[J_x,J_y]=\mathrm{i}\hbar J_z$、$[J_y,J_z]=\mathrm{i}\hbar J_x$、$[J_z,J_x]=\mathrm{i}\hbar J_y$；对易子满足 $[AB,C]=A[B,C]+[A,C]B$，故 $[A^{2},C]=A[A,C]+[A,C]A$。
    
    **第一步（$J_x^{2}$ 的贡献）**：令 $A=J_x$、$C=J_z$：
    
    $$[J_x^{2},J_z]=J_x[J_x,J_z]+[J_x,J_z]J_x=J_x(-\mathrm{i}\hbar J_y)+(-\mathrm{i}\hbar J_y)J_x=-\mathrm{i}\hbar(J_xJ_y+J_yJ_x).$$
    
    **第二步（$J_y^{2}$ 的贡献与之相消）**：同理
    
    $$[J_y^{2},J_z]=J_y[J_y,J_z]+[J_y,J_z]J_y=J_y(\mathrm{i}\hbar J_x)+(\mathrm{i}\hbar J_x)J_y=\mathrm{i}\hbar(J_yJ_x+J_xJ_y),$$
    
    两项相加为零；又 $[J_z^{2},J_z]=0$。
    
    **结论**：$[J^{2},J_z]=[J_x^{2},J_z]+[J_y^{2},J_z]+[J_z^{2},J_z]=0$，轮换指标得 $[J^{2},J_i]=0$，故 $J^{2}$ 与任一分量可同时对角化。$\square$

!!! abstract "定义 1.2（升降算符）"
    定义
    
    $$J_+=J_x+\mathrm{i}J_y,\qquad J_-=J_x-\mathrm{i}J_y,$$
    
    分别称为**升算符**与**降算符**。它们互为厄米共轭：$J_\pm^{\dagger}=J_\mp$。由定义 1.1 可推出
    
    $$[J_z,J_\pm]=\pm\hbar J_\pm,\qquad [J_+,J_-]=2\hbar J_z,\qquad J^{2}=J_z^{2}+\hbar J_z+J_-J_+=J_z^{2}-\hbar J_z+J_+J_-,$$
    
    并且 $[J^{2},J_\pm]=0$。

## 2. 角动量的谱

对易关系不仅保证 $J^{2}$ 与 $J_z$ 有共同本征矢，还强迫它们的本征值取一组离散的值。推导只用升降算符与矢量范数非负这两件事，不依赖任何具体的波函数。

!!! abstract "定理 2.1（角动量的谱）"
    设 $J$ 是角动量，$|j,m\rangle$ 是 $J^{2}$ 与 $J_z$ 的共同本征矢：
    
    $$J^{2}|j,m\rangle=j(j+1)\hbar^{2}|j,m\rangle,\qquad J_z|j,m\rangle=m\hbar|j,m\rangle.$$
    
    则 $j\in\{0,\frac12,1,\frac32,2,\dots\}$；对固定的 $j$，$m$ 只能取 $-j,-j+1,\dots,j$，共 $2j+1$ 个值。

??? note "证明"
    **要证**：$j$ 是整数或半整数，且对固定 $j$ 有 $m=-j,-j+1,\dots,j$。
    
    **已知**：$[J^{2},J_\pm]=0$、$[J_z,J_\pm]=\pm\hbar J_\pm$；由定义 1.2 的恒等式得
    
    $$\|J_+|j,m\rangle\|^{2}=\langle j,m|J_-J_+|j,m\rangle=\hbar^{2}\big[j(j+1)-m(m+1)\big],$$
    
    $$\|J_-|j,m\rangle\|^{2}=\langle j,m|J_+J_-|j,m\rangle=\hbar^{2}\big[j(j+1)-m(m-1)\big].$$
    
    **第一步（$m$ 有界）**：两个范数都非负，故 $j(j+1)-m(m+1)\ge0$ 且 $j(j+1)-m(m-1)\ge0$。前者给出 $(m-j)(m+j+1)\le0$，后者给出 $(m+j)(m-j-1)\le0$，合起来即 $-j\le m\le j$。
    
    **第二步（向上走必须停在 $m=j$）**：从 $|j,m\rangle$ 出发反复作用 $J_+$。每作用一次，$J_z$ 的本征值增加 $\hbar$ 而 $J^{2}$ 的本征值不变（因为 $[J^{2},J_+]=0$），所以得到 $|j,m+1\rangle,|j,m+2\rangle,\dots$。这些态仍满足第一步的界 $m\le j$，故序列不能无限延长，必在某个 $m'$ 处终止，即 $J_+|j,m'\rangle=0$。由范数公式，终止等价于 $j(j+1)=m'(m'+1)$，其根为 $m'=j$ 或 $m'=-j-1$；后者违反 $m'\ge-j$，故 $m'=j$。于是所需步数 $p=j-m$ 是非负整数。
    
    **第三步（向下走得 $m=-j$，并定出 $j$）**：对 $J_-$ 重复同样论证，序列在 $m=-j$ 处终止，步数 $q=j+m$ 也是非负整数。于是
    
    $$2j=p+q\in\mathbb{Z},$$
    
    故 $j$ 只能是整数或半整数；又 $j(j+1)\hbar^{2}\ge0$，取非负根即 $j\ge0$，所以 $j=0,\frac12,1,\frac32,\dots$。对固定 $j$，$m=j-p$ 而 $p=0,1,\dots,2j$，即 $m$ 取 $-j$ 到 $j$ 的全部 $2j+1$ 个值。
    
    **结论**：角动量的谱由单个量子数 $j$ 标记，$J_z$ 在多重态内取 $2j+1$ 个等间距值。$\square$

## 3. 轨道角动量与球谐函数

轨道角动量是角动量理论在位置表象中的实现。由 $[R_i,P_j]=\mathrm{i}\hbar\delta_{ij}$ 直接计算可得 $[L_i,L_j]=\mathrm{i}\hbar\varepsilon_{ijk}L_k$，故第 2 节的谱理论适用。它的分量作用在角度变量上，本征函数就是球谐函数；与自旋不同，波函数的单值性把 $l$ 限制为整数。

在球坐标中，$\boldsymbol{L}=-\mathrm{i}\hbar\,\boldsymbol{r}\times\nabla$ 的分量为

$$L_z=-\mathrm{i}\hbar\frac{\partial}{\partial\varphi},\qquad L^{2}=-\hbar^{2}\left[\frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial}{\partial\theta}\right)+\frac{1}{\sin^{2}\theta}\frac{\partial^{2}}{\partial\varphi^{2}}\right].$$

!!! abstract "定义 3.1（球谐函数）"
    同时满足
    
    $$L^{2}Y_l^m=l(l+1)\hbar^{2}Y_l^m,\qquad L_zY_l^m=m\hbar Y_l^m$$
    
    且在全立体角上归一化 $\int_0^{2\pi}\int_0^{\pi}|Y_l^m|^{2}\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi=1$ 的函数 $Y_l^m(\theta,\varphi)$ 称为**球谐函数**（spherical harmonic）。按 Condon–Shortley 相位约定，$l=0,1$ 的显式为
    
    $$Y_0^0=\frac{1}{\sqrt{4\pi}},\qquad Y_1^0=\sqrt{\frac{3}{4\pi}}\cos\theta,\qquad Y_1^{\pm1}=\mp\sqrt{\frac{3}{8\pi}}\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\varphi}.$$
    
    一般地 $Y_l^m\propto P_l^m(\cos\theta)\mathrm{e}^{\mathrm{i}m\varphi}$，其中 $P_l^m$ 是连带 Legendre 多项式。

!!! abstract "定理 3.1（轨道角动量的量子数为整数）"
    对轨道角动量，$l$ 与 $m$ 都只能取整数；对固定 $l$，$m=-l,-l+1,\dots,l$。

??? note "证明"
    **要证**：$m\in\mathbb{Z}$、$l\in\mathbb{Z}$，且 $m=-l,-l+1,\dots,l$。
    
    **已知**：位置表象中 $L_z=-\mathrm{i}\hbar\,\partial_\varphi$；波函数在全空间单值，故 $Y(\theta,\varphi+2\pi)=Y(\theta,\varphi)$；$L_zY=m\hbar Y$；一般理论给出 $l-m$ 是非负整数。
    
    **第一步（解 $L_z$ 的本征方程）**：$L_zY=m\hbar Y$ 即 $\partial_\varphi Y=\mathrm{i}mY$，其解为 $Y(\theta,\varphi)=F(\theta)\mathrm{e}^{\mathrm{i}m\varphi}$。
    
    **第二步（单值性给出 $m$ 为整数）**：令 $\varphi\to\varphi+2\pi$，
    
    $$F(\theta)\mathrm{e}^{\mathrm{i}m(\varphi+2\pi)}=F(\theta)\mathrm{e}^{\mathrm{i}m\varphi}\quad\Longrightarrow\quad \mathrm{e}^{2\pi\mathrm{i}m}=1,$$
    
    故 $m\in\mathbb{Z}$。
    
    **第三步（$l$ 随 $m$ 同为整数）**：由升降算符，$l-m$ 是整数；既然 $m$ 是整数，$l$ 也是整数。
    
    **结论**：轨道角动量的 $l,m$ 都是整数，$m$ 取 $2l+1$ 个值；自旋没有单值性约束，故可以取半整数。$\square$

球谐函数的宇称由 $l$ 决定：$Y_l^m(\pi-\theta,\varphi+\pi)=(-1)^{l}Y_l^m(\theta,\varphi)$，所以 $s$、$p$、$d$ 态（$l=0,1,2$）的宇称依次为偶、奇、偶。另一条常用推论是把[态、表象与测量](cohen-states.md)中的广义不确定关系用于 $L_x,L_y$：$\Delta L_x\,\Delta L_y\ge\frac{\hbar}{2}|\langle L_z\rangle|$，三个分量一般不能同时确定；只有 $l=0$ 时三者都为零。

## 4. 自旋 1/2 与 Pauli 矩阵

Stern–Gerlach 实验把银原子束放进非均匀磁场，束流只分裂成两束，对应自旋沿磁场方向的两个取值 $\pm\hbar/2$。这说明自旋空间是二维的，且 $j=1/2$；它没有经典对应，只能由一组 $2\times2$ 矩阵描述。

!!! abstract "定义 4.1（自旋算符与 Pauli 矩阵）"
    自旋 $1/2$ 的算符为 $\boldsymbol{S}=\frac{\hbar}{2}\boldsymbol{\sigma}$，其中 $\boldsymbol{\sigma}=(\sigma_x,\sigma_y,\sigma_z)$ 的三个**Pauli 矩阵**为
    
    $$\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad \sigma_y=\begin{pmatrix}0&-\mathrm{i}\\ \mathrm{i}&0\end{pmatrix},\qquad \sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.$$
    
    取基 $|+\rangle=\begin{pmatrix}1\\0\end{pmatrix}$、$|-\rangle=\begin{pmatrix}0\\1\end{pmatrix}$，则 $S_z|\pm\rangle=\pm\frac{\hbar}{2}|\pm\rangle$，$S^{2}|\pm\rangle=\frac{3}{4}\hbar^{2}|\pm\rangle$。

!!! abstract "定理 4.1（Pauli 矩阵的代数）"
    Pauli 矩阵满足
    
    $$\sigma_i^{2}=I,\qquad \sigma_i\sigma_j+\sigma_j\sigma_i=2\delta_{ij}I,\qquad \sigma_i\sigma_j=\mathrm{i}\varepsilon_{ijk}\sigma_k\ (i\ne j),$$
    
    每个 $\sigma_i$ 的本征值都是 $\pm1$，迹为零。

??? note "证明"
    **要证**：$\sigma_i^{2}=I$、反对易关系 $\{\sigma_i,\sigma_j\}=2\delta_{ij}I$、乘积公式 $\sigma_i\sigma_j=\mathrm{i}\varepsilon_{ijk}\sigma_k$（$i\ne j$），以及本征值为 $\pm1$。
    
    **已知**：三个矩阵的显式形式（定义 4.1）；矩阵乘法与迹的定义。
    
    **第一步（平方）**：直接相乘得
    
    $$\sigma_x^{2}=\sigma_y^{2}=\sigma_z^{2}=I.$$
    
    **第二步（两两乘积）**：计算 $\sigma_x\sigma_y$ 与 $\sigma_y\sigma_x$：
    
    $$\sigma_x\sigma_y=\begin{pmatrix}\mathrm{i}&0\\0&-\mathrm{i}\end{pmatrix}=\mathrm{i}\sigma_z,\qquad \sigma_y\sigma_x=-\mathrm{i}\sigma_z=-\sigma_x\sigma_y.$$
    
    轮换 $x\to y\to z$ 得 $\sigma_y\sigma_z=\mathrm{i}\sigma_x$、$\sigma_z\sigma_x=\mathrm{i}\sigma_y$，且反向乘积取负号。于是 $i\ne j$ 时 $\sigma_i\sigma_j+\sigma_j\sigma_i=0$，结合第一步即得 $\{\sigma_i,\sigma_j\}=2\delta_{ij}I$ 与 $\sigma_i\sigma_j=\mathrm{i}\varepsilon_{ijk}\sigma_k$。
    
    **第三步（本征值）**：对任意单位矢量 $\boldsymbol{u}$，令 $A=\boldsymbol{\sigma}\cdot\boldsymbol{u}=\sum_i u_i\sigma_i$。由第二步，交叉项因 $u_iu_j$ 对称、$\varepsilon_{ijk}$ 反对称而相消，
    
    $$A^{2}=\sum_{i,j}u_iu_j\sigma_i\sigma_j=\sum_i u_i^{2}I=I.$$
    
    故 $A$ 的本征值 $\lambda$ 满足 $\lambda^{2}=1$，即 $\lambda=\pm1$；取 $\boldsymbol{u}=\boldsymbol{e}_x,\boldsymbol{e}_y,\boldsymbol{e}_z$ 即知三个 $\sigma_i$ 的本征值都是 $\pm1$。由显式形式，三个矩阵的对角元之和都为零，故迹为零。
    
    **结论**：Pauli 矩阵的平方、反对易关系、乘积公式与本征值都如命题所述。$\square$

!!! abstract "定义 4.2（任意方向的自旋本征态）"
    设单位矢量 $\boldsymbol{u}=(\sin\theta\cos\varphi,\sin\theta\sin\varphi,\cos\theta)$，$S_u=\boldsymbol{S}\cdot\boldsymbol{u}$。它的本征值为 $+\frac{\hbar}{2}$ 的归一化本征态为
    
    $$|+u\rangle=\cos\frac{\theta}{2}\,\mathrm{e}^{-\mathrm{i}\varphi/2}|+\rangle+\sin\frac{\theta}{2}\,\mathrm{e}^{\mathrm{i}\varphi/2}|-\rangle,$$
    
    正交的本征态 $|-u\rangle$（本征值 $-\frac{\hbar}{2}$）由 $|+u\rangle$ 中 $\cos\frac{\theta}{2}\to-\sin\frac{\theta}{2}$、$\sin\frac{\theta}{2}\to\cos\frac{\theta}{2}$ 得到。由此可读出极化方向：
    
    $$\langle\sigma_x\rangle=\sin\theta\cos\varphi,\qquad \langle\sigma_y\rangle=\sin\theta\sin\varphi,\qquad \langle\sigma_z\rangle=\cos\theta.$$

## 5. 磁场中的自旋与拉莫尔进动

自旋带磁矩 $\boldsymbol{\mu}=\gamma\boldsymbol{S}$，放进静磁场后能量为 $-\boldsymbol{\mu}\cdot\boldsymbol{B}$。由于 $S_z$ 与 $S_x,S_y$ 不对易，自旋不会停在能量本征态上，而是绕磁场方向转动。

!!! abstract "定理 5.1（拉莫尔进动）"
    设磁场 $\boldsymbol{B}=B_0\boldsymbol{e}_z$，哈密顿量为 $H=-\gamma B_0S_z=\omega_0S_z$，其中 $\omega_0=-\gamma B_0$。若 $t=0$ 时自旋处于 $|+u(\theta,\varphi_0)\rangle$，则 $t\ge0$ 时
    
    $$|\psi(t)\rangle=|+u(\theta,\varphi_0+\omega_0t)\rangle,$$
    
    即极角 $\theta$ 不变、方位角以角速度 $\omega_0$ 匀速增加；等价地
    
    $$\langle S_x\rangle=\frac{\hbar}{2}\sin\theta\cos(\varphi_0+\omega_0t),\quad \langle S_y\rangle=\frac{\hbar}{2}\sin\theta\sin(\varphi_0+\omega_0t),\quad \langle S_z\rangle=\frac{\hbar}{2}\cos\theta.$$

??? note "推导"
    **目标**：求 $|\psi(t)\rangle$ 与 $\langle S_x\rangle,\langle S_y\rangle,\langle S_z\rangle$，证明自旋绕 $\boldsymbol{B}$ 以角速度 $\omega_0$ 进动。
    
    **已知**：$|+\rangle,|-\rangle$ 是 $S_z$ 的本征态，$H$ 的本征值为 $E_\pm=\pm\frac{\hbar\omega_0}{2}$；$|+u\rangle$ 的表达式见定义 4.2；时间演化把每个能量本征分量乘上 $\mathrm{e}^{-\mathrm{i}E_\pm t/\hbar}$。
    
    **第一步（展开并加上动力学相位）**：由 $E_+/\hbar=\omega_0/2$、$E_-/\hbar=-\omega_0/2$，
    
    $$|\psi(t)\rangle=\cos\frac{\theta}{2}\,\mathrm{e}^{-\mathrm{i}(\varphi_0+\omega_0t)/2}|+\rangle+\sin\frac{\theta}{2}\,\mathrm{e}^{\mathrm{i}(\varphi_0+\omega_0t)/2}|-\rangle.$$
    
    **第二步（与 $|+u\rangle$ 对照）**：把上式与定义 4.2 中的 $|+u(\theta,\varphi)\rangle$ 比较，看出 $\theta$ 不变而 $\varphi(t)=\varphi_0+\omega_0t$，故 $|\psi(t)\rangle=|+u(\theta,\varphi_0+\omega_0t)\rangle$。
    
    **第三步（计算期望值）**：用定义 4.2 中 $\langle\sigma_i\rangle$ 的公式，把 $\varphi$ 换成 $\varphi_0+\omega_0t$，再乘 $\frac{\hbar}{2}$：
    
    $$\langle S_x\rangle=\frac{\hbar}{2}\sin\theta\cos(\varphi_0+\omega_0t),\qquad \langle S_y\rangle=\frac{\hbar}{2}\sin\theta\sin(\varphi_0+\omega_0t),\qquad \langle S_z\rangle=\frac{\hbar}{2}\cos\theta.$$
    
    **结论**：自旋期望值绕 $\boldsymbol{B}$ 作圆锥运动，角速度 $\omega_0=-\gamma B_0$，称为**拉莫尔进动**（Larmor precession）；$|\omega_0|$ 称为拉莫尔频率，与磁场大小成正比。$\square$

进动的量子来源是 $S_z$ 与 $S_x,S_y$ 不对易：$S_z$ 是守恒量，$\langle S_z\rangle$ 不随时间变；而 $S_x,S_y$ 的期望值以频率 $|\omega_0|$ 振荡。若在静磁场之外再加一个以相同频率旋转的横向场，就能实现共振翻转，这正是核磁共振与磁共振成像的量子基础（见第 IV 章 Complement F_IV）。

## 例题

!!! example "例 1（自旋态的测量）"
    自旋 $1/2$ 粒子处于 $|\psi\rangle=\frac{1}{\sqrt{5}}\big(|+\rangle+2|-\rangle\big)$。求：(1) 测量 $S_z$ 得 $\pm\frac{\hbar}{2}$ 的概率；(2) $\langle S_x\rangle,\langle S_y\rangle,\langle S_z\rangle$ 与 $|\langle\boldsymbol{S}\rangle|$；(3) 测量 $S_x$ 得 $+\frac{\hbar}{2}$ 的概率。

??? note "解答"
    **(1)** 展开系数为 $c_+=\frac{1}{\sqrt5}$、$c_-=\frac{2}{\sqrt5}$，故 $p(S_z=+\frac{\hbar}{2})=\frac15$，$p(S_z=-\frac{\hbar}{2})=\frac45$。
    
    **(2)** 由 $S_z=\frac{\hbar}{2}\sigma_z$，
    
    $$\langle S_z\rangle=\frac{\hbar}{2}\Big(\frac15-\frac45\Big)=-\frac{3\hbar}{10},\qquad \langle S_x\rangle=\frac{\hbar}{2}\cdot 2\operatorname{Re}(c_+^{*}c_-)=\frac{\hbar}{2}\cdot\frac45=\frac{2\hbar}{5},\qquad \langle S_y\rangle=0.$$
    
    故 $|\langle\boldsymbol{S}\rangle|=\frac{\hbar}{2}\sqrt{(4/5)^2+(3/5)^2}=\frac{\hbar}{2}$，即纯态的极化矢量长度取最大值。
    
    **(3)** $S_x$ 只有 $\pm\frac{\hbar}{2}$ 两个结果，$p_+=\frac{1+\langle\sigma_x\rangle}{2}=\frac{1+4/5}{2}=\frac{9}{10}$。

!!! example "例 2（电子的拉莫尔进动）"
    电子在 $B_0=1.0\ \mathrm{T}$ 的均匀磁场（沿 $+z$）中，$t=0$ 时自旋沿 $+x$ 方向。已知电子的旋磁比 $\gamma=-1.76\times10^{11}\ \mathrm{s^{-1}\,T^{-1}}$。求：(1) 拉莫尔角速度与频率；(2) 自旋第一次沿 $+y$ 方向的时刻；(3) 该时刻测量 $S_x$ 得 $+\frac{\hbar}{2}$ 的概率。

??? note "解答"
    **(1)** $\omega_0=-\gamma B_0=1.76\times10^{11}\ \mathrm{rad\,s^{-1}}$，$f=|\omega_0|/(2\pi)\approx2.80\times10^{10}\ \mathrm{Hz}=28.0\ \mathrm{GHz}$。
    
    **(2)** 初态对应 $\theta=\frac{\pi}{2}$、$\varphi_0=0$。要使自旋沿 $+y$，需 $\varphi(t)=\omega_0t=\frac{\pi}{2}$，故
    
    $$t=\frac{\pi}{2\omega_0}\approx\frac{3.1416}{2\times1.76\times10^{11}}\ \mathrm{s}\approx8.9\times10^{-12}\ \mathrm{s}.$$
    
    **(3)** 沿 $+x$ 的概率为 $\cos^{2}(\omega_0t/2)$；代入 $\omega_0t=\frac{\pi}{2}$ 得 $\cos^{2}\frac{\pi}{4}=\frac12$。

!!! example "例 3（横向磁场中的自旋振荡）"
    自旋 $1/2$ 粒子处于 $H=\frac{\hbar\Omega}{2}\sigma_x$ 的磁场中，$t=0$ 时处于 $|+\rangle$。求 $|\psi(t)\rangle$、测量 $S_z$ 得 $-\frac{\hbar}{2}$ 的概率，以及 $\langle S_z\rangle(t)$。

??? note "解答"
    由 $\sigma_x^{2}=I$ 得 $U(t)=\mathrm{e}^{-\mathrm{i}Ht/\hbar}=\cos\frac{\Omega t}{2}I-\mathrm{i}\sin\frac{\Omega t}{2}\sigma_x$，于是
    
    $$|\psi(t)\rangle=\cos\frac{\Omega t}{2}|+\rangle-\mathrm{i}\sin\frac{\Omega t}{2}|-\rangle,\qquad p\Big(S_z=-\frac{\hbar}{2}\Big)=\sin^{2}\frac{\Omega t}{2},\qquad \langle S_z\rangle(t)=\frac{\hbar}{2}\cos(\Omega t).$$
    
    自旋在两个 $S_z$ 本征态之间往复振荡，振荡频率由横向场强度决定；这正是量子比特的 Rabi 振荡原型。

## 习题

1. 对 $j=1$，在 $\{|1,1\rangle,|1,0\rangle,|1,-1\rangle\}$ 基下写出 $J_z$ 与 $J_x$ 的矩阵，并求 $J_x$ 的本征值与本征矢。
2. 自旋 $1/2$ 粒子处于 $|+y\rangle=\frac{1}{\sqrt2}(|+\rangle+\mathrm{i}|-\rangle)$。求测量 $S_z$ 得 $\pm\frac{\hbar}{2}$ 的概率，以及 $\langle S_x\rangle$、$\langle S_y\rangle$。
3. 证明：对任意归一化的自旋 $1/2$ 纯态，必有 $|\langle\boldsymbol{S}\rangle|=\frac{\hbar}{2}$。

??? note "习题答案"
    **1.** $J_z=\hbar\begin{pmatrix}1&0&0\\0&0&0\\0&0&-1\end{pmatrix}$，$J_x=\frac{\hbar}{\sqrt2}\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix}$。$J_x$ 的本征值为 $\hbar,0,-\hbar$，对应本征矢分别为 $\frac12(1,\sqrt2,1)^{T}$、$\frac{1}{\sqrt2}(1,0,-1)^{T}$、$\frac12(1,-\sqrt2,1)^{T}$。
    
    **2.** $p(S_z=+\frac{\hbar}{2})=p(S_z=-\frac{\hbar}{2})=\frac12$；$\langle S_x\rangle=0$，$\langle S_y\rangle=\frac{\hbar}{2}$。
    
    **3.** 任何归一化态可写成 $c_+=\cos\frac{\theta}{2}\mathrm{e}^{-\mathrm{i}\varphi/2}$、$c_-=\sin\frac{\theta}{2}\mathrm{e}^{\mathrm{i}\varphi/2}$。代入 $\langle\sigma_x\rangle=2\operatorname{Re}(c_+^{*}c_-)$、$\langle\sigma_y\rangle=2\operatorname{Im}(c_+^{*}c_-)$、$\langle\sigma_z\rangle=|c_+|^2-|c_-|^2$，得 $\langle\sigma_x\rangle=\sin\theta\cos\varphi$、$\langle\sigma_y\rangle=\sin\theta\sin\varphi$、$\langle\sigma_z\rangle=\cos\theta$，三者平方和为 $1$，故 $|\langle\boldsymbol{S}\rangle|=\frac{\hbar}{2}$。

## 相关页面

- 前置：[态、表象与测量](cohen-states.md)——态空间、测量假设与不确定关系。
- 相关：[自旋与泡利矩阵](../quantum/spin.md)——Stern–Gerlach 实验与自旋的入门图像。
- 相关：[氢原子与角动量](../quantum/hydrogen.md)——球谐函数与中心势中的角动量。
- 相关：[角动量与对称性](angular-momentum.md)——Gottfried 教材的转动生成元与角动量代数。
- 后续：[二能级体系与量子信息](../quantum/qubit.md)——把自旋 $1/2$ 当作量子比特。
- 后续：[交换对称性与多电子原子](../quantum/many-electron.md)——自旋与全同粒子的交换对称性。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。

## 教材出处

教材：*Quantum Mechanics, Vol. 1*（Cohen-Tannoudji, Diu, Laloë，第二版，Wiley-VCH），第 IV 章，PDF p.417–520；第 VI 章，PDF p.691–826。Pauli 矩阵的完整讨论见第 IV 章 Complement A_IV，PDF p.449–452；拉莫尔进动见第 IV 章 § B-3，PDF p.433–435。
