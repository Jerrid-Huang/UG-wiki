# 紧算子与谱

有限维矩阵的谱由特征值组成，且可以化为 Jordan 标准形；无穷维中有界算子的谱还会出现连续谱与剩余谱，算子方程不可解的原因也不止一种。本页先把预解集与谱三分，再引入紧算子并证明 Fredholm 二择一与 Riesz–Schauder 谱定理，最后在 Hilbert 空间上对自伴紧算子证明 Hilbert–Schmidt 对角化定理。

!!! tip "前置与后续"
    前置：[赋范线性空间与 Banach 空间](banach-spaces.md) 的算子范数与 Riesz 引理，[Banach 空间三大定理](banach-theorems.md) 的开映射定理、闭图像定理与 Hahn–Banach 定理，[Hilbert 空间](hilbert.md) 的伴随算子与正交投影。后续：紧算子的弱收敛刻画见 [共轭空间、弱收敛与自反空间](weak-convergence.md)。

## 1. 预解集、谱与谱的分类

把 $(\lambda I-A)^{-1}$ 看作矩阵逆在无穷维中的推广，首先遇到的是「逆不存在」的三种不同原因：不是单射、值域不稠密、或值域稠密但不等于全空间。谱论按这三种失败方式把谱分解。

!!! abstract "定义 1.1（预解集与谱）"
    设 $X$ 是复 Banach 空间，$A:D(A)\subset X\to X$ 是闭线性算子，$D(A)$ 为定义域。称

    $$\rho(A)=\{\lambda\in\mathbb C:(\lambda I-A)^{-1}\in\mathcal B(X)\}$$

    为 $A$ 的**预解集**，补集 $\sigma(A)=\mathbb C\setminus\rho(A)$ 称为**谱**。进一步：
    (i) $\sigma_p(A)=\{\lambda:\lambda I-A\ \text{不是单射}\}$ 称为**点谱**，其元素称为**特征值**；
    (ii) $\sigma_c(A)=\{\lambda:\lambda I-A\ \text{单射，值域稠密但不等于 }X\}$ 称为**连续谱**；
    (iii) $\sigma_r(A)=\{\lambda:\lambda I-A\ \text{单射，值域不稠密}\}$ 称为**剩余谱**。

    于是 $\sigma(A)=\sigma_p(A)\cup\sigma_c(A)\cup\sigma_r(A)$，三者互不相交；由于 $A$ 闭且 $X$ 完备，$\lambda I-A$ 单射且满射时其逆自动有界（闭图像定理）。以下记 $N(T)$、$R(T)$ 为线性算子 $T$ 的零空间与值域。

有限维时 $\sigma_c(A)=\sigma_r(A)=\varnothing$，$\sigma(A)=\sigma_p(A)$；无穷维时后两类可以出现。

!!! abstract "定理 1.1（Gelfand 谱半径公式）"
    设 $X$ 是复 Banach 空间，$A\in\mathcal B(X)$。则 $\sigma(A)$ 是非空紧集，且

    $$r_\sigma(A)=\sup_{\lambda\in\sigma(A)}|\lambda|=\lim_{n\to\infty}\|A^n\|^{1/n}.$$

    数 $r_\sigma(A)$ 称为**谱半径**。

??? note "证明（要点）"
    **要证**：$\sigma(A)$ 非空紧，且 $r_\sigma(A)=\lim\limits_{n\to\infty}\|A^n\|^{1/n}$。

    **已知**：Neumann 级数；算子值解析函数的 Liouville 定理。

    **第一步（圆盘外的预解式）**：当 $|\lambda|>\|A\|$ 时 $(\lambda I-A)^{-1}=\sum_{k\ge0}A^k/\lambda^{k+1}$，故 $\rho(A)$ 含外部区域；由可逆性的局部保持，$\rho(A)$ 开，故 $\sigma(A)$ 有界且闭。

    **第二步（非空与半径）**：若 $\sigma(A)=\varnothing$，预解式是整函数且 $|\lambda|\to\infty$ 时趋于 $0$，由 Liouville 定理只能恒为 $0$，与 $(\lambda I-A)(\lambda I-A)^{-1}=I$ 矛盾。再由 Neumann 级数的收敛半径得 $r_\sigma(A)=\limsup_{n\to\infty}\|A^n\|^{1/n}$；又 $\|A^{m+n}\|\le\|A^m\|\|A^n\|$，故该上极限等于极限，即得谱半径公式。

    **结论**：$\sigma(A)$ 非空紧，谱半径公式成立。$\square$

有限维时 $\sigma(A)$ 就是特征值集合；无穷维中谱可以不含特征值，谱半径公式仍成立。

!!! example "例 1.1（乘法算子的谱）"
    在 $C[0,1]$ 上取 $(Au)(t)=tu(t)$，在 $L^2[0,1]$ 上取同样的乘法算子。分别求谱。

??? note "解答"
    在 $C[0,1]$ 中：若 $\lambda\notin[0,1]$，则 $(u/(\lambda-t))$ 是有界乘法算子，故 $\lambda\in\rho(A)$。若 $\lambda\in[0,1]$，则 $\lambda I-A$ 单射，而值域中的函数 $v$ 满足 $v(\lambda)=0$，值域不稠密，故 $\lambda\in\sigma_r(A)$。于是 $\sigma(A)=\sigma_r(A)=[0,1]$。

    在 $L^2[0,1]$ 中：若 $\lambda\notin[0,1]$，则 $1/(\lambda-t)$ 有界，故 $\lambda\in\rho(A)$；若 $\lambda\in[0,1]$，则 $\lambda I-A$ 仍单射，值域包含支撑避开 $\lambda$ 的函数，故稠密；但 $v\equiv1$ 不在值域中（$1/(\lambda-t)\notin L^2$），故 $\lambda\in\sigma_c(A)$。于是 $\sigma(A)=\sigma_c(A)=[0,1]$。$\square$

## 2. 紧算子的定义与基本性质

单位球在无穷维中不列紧，紧算子把有界集映成相对紧集，保留了矩阵的紧性；它与有界算子的复合、极限都仍紧，这使紧算子的谱理论可行。

!!! abstract "定义 2.1（紧算子）"
    设 $X,Y$ 是 Banach 空间，$A\in\mathcal B(X,Y)$。若单位球 $B_X=\{x\in X:\|x\|\le1\}$ 的像 $A(B_X)$ 在 $Y$ 中列紧（等价于相对紧，即闭包紧），称 $A$ 为**紧算子**；紧算子全体记作 $\mathcal K(X,Y)$，$X=Y$ 时记 $\mathcal K(X)$。等价地，$X$ 中每个有界点列 $\{x_n\}$ 的像列 $\{Ax_n\}$ 都有收敛子列。

!!! abstract "命题 2.1（紧算子的基本性质）"
    (i) $\mathcal K(X,Y)$ 是 $\mathcal B(X,Y)$ 的闭线性子空间；
    (ii) 若 $A\in\mathcal B(X,Y)$、$B\in\mathcal K(Y,Z)$，或 $A\in\mathcal K(X,Y)$、$B\in\mathcal B(Y,Z)$，则 $BA\in\mathcal K(X,Z)$；
    (iii) 紧算子的值域可分。

??? note "证明"
    **要证**：$\mathcal K(X,Y)$ 是闭的线性子空间，与有界算子的复合仍紧，值域可分。

    **已知**：相对紧集有有限 $\varepsilon$-网；连续线性算子把相对紧集映成相对紧集；$Y$ 完备。

    **第一步（闭性与线性）**：设 $A_n\in\mathcal K(X,Y)$、$A_n\to A$。给 $\varepsilon>0$，取 $n$ 使 $\|A-A_n\|<\varepsilon$；$A_n(B_X)$ 的相对紧性给出有限 $\varepsilon$-网，故 $A(B_X)$ 有有限 $2\varepsilon$-网，从而相对紧。$A(B_X)$、$B(B_X)$ 的相对紧性保证 $(\alpha A+\beta B)(B_X)$ 相对紧。

    **第二步（复合）**：若 $A$ 紧、$B$ 有界，则 $B(A(B_X))$ 是相对紧集的连续像；若 $A$ 有界、$B$ 紧，则 $B(B_X)$ 有界，$A$ 将其映成相对紧集。两种情形都给出 $BA\in\mathcal K(X,Z)$。

    **第三步（可分性）**：$A(X)=\bigcup_{n\ge1}A(nB_X)$，每个 $A(nB_X)$ 的闭包相对紧因而可分，可数个可分集的并仍可分。

    **结论**：命题成立。$\square$

## 3. Riesz–Fredholm 理论：Fredholm 二择一

矩阵方程 $Tx=y$ 的可解性只有两种结局：要么对每个 $y$ 都有唯一解，要么齐次方程有非零解且右端须与伴随齐次方程的解正交。对 $T=I-A$（$A$ 紧），只要 $X$ 完备，这一格局完全保留。

以下对 $T\in\mathcal B(X)$，记 $T^*\in\mathcal B(X^*)$ 为由 $(T^*f)(x)=f(Tx)$ 定义的伴随算子；$N(T^*)^\perp=\{y\in X:f(y)=0\ \forall f\in N(T^*)\}$。

!!! abstract "定理 3.1（Riesz–Fredholm，Fredholm 二择一）"
    设 $X$ 是 Banach 空间，$A\in\mathcal K(X)$，$T=I-A$。则
    (i) $R(T)$ 闭，$\dim N(T)=\dim N(T^*)<\infty$，且 $R(T)=N(T^*)^\perp$；
    (ii) 恰有下列两种情形之一：
    (a) $N(T)=\{0\}$，此时 $R(T)=X$，$T^{-1}\in\mathcal B(X)$，方程 $Tx=y$ 对每个 $y\in X$ 有唯一解；
    (b) $\dim N(T)=\dim N(T^*)=n>0$，此时 $Tx=y$ 有解当且仅当 $y\in N(T^*)^\perp$，即 $f(y)=0$ 对一切 $f\in N(T^*)$ 成立。

??? note "证明（要点）"
    **要证**：$R(T)$ 闭，$\dim N(T)=\dim N(T^*)<\infty$，$R(T)=N(T^*)^\perp$，以及二择一。

    **已知**：$A$ 紧；Riesz 引理；Hahn–Banach 定理；Arzelà–Ascoli 定理；开映射定理。

    **第一步（核有限维）**：若 $x\in N(T)$，则 $x=Ax$，故 $N(T)$ 的单位球含于相对紧集 $A(B_X)$，是紧集；由 Riesz 引理，$\dim N(T)<\infty$。

    **第二步（值域闭）**：取 $N(T)$ 的闭补空间 $M$，则 $T|_M$ 单射。若存在 $x_n\in M$、$\|x_n\|=1$、$Tx_n\to0$，则 $x_n=Ax_n+Tx_n$ 的右端有收敛子列，极限 $x\in M$ 满足 $Tx=0$，与 $N(T)\cap M=\{0\}$、$\|x\|=1$ 矛盾。故 $T|_M$ 有下界，$R(T)=T(M)$ 闭。

    **第三步（伴随核与值域刻画）**：$f\in N(T^*)$ 当且仅当 $f(Tx)=0$ 对一切 $x$ 成立，即 $N(T^*)=R(T)^\perp$；由 Hahn–Banach 定理与 $R(T)$ 闭得 $R(T)=N(T^*)^\perp$。又 $f\in N(T^*)$ 时 $f=f\circ A$，且 $\|f\|=\sup_{y\in K}|f(y)|$（$K=\overline{A(B_X)}$）；在紧集 $K$ 上，$N(T^*)$ 的单位球一致有界且等度连续，由 Arzelà–Ascoli 定理其单位球相对紧，故 $\dim N(T^*)<\infty$。

    **第四步（指标为零）**：记 $\operatorname{codim}R(T)=\dim(X/R(T))$，$\operatorname{ind}T=\dim N(T)-\operatorname{codim}R(T)$。对 $0\le t\le1$，$tA$ 紧，前三步给出 $T_t=I-tA$ 有有限维核、闭值域与有限余维；指标沿连续族不变（这是开映射定理的标准推论），$T_0=I$ 的指标为 $0$，故 $\operatorname{ind}T=0$。由 $N(T^*)=R(T)^\perp$ 得 $\operatorname{codim}R(T)=\dim N(T^*)$，于是 $\dim N(T)=\dim N(T^*)$。

    **结论**：若 $N(T)=\{0\}$，由第四步 $N(T^*)=\{0\}$，故 $R(T)=X$，开映射定理给出 $T^{-1}\in\mathcal B(X)$；若 $N(T)\ne\{0\}$，由 $R(T)=N(T^*)^\perp$ 得另一种情形。$\square$

## 4. 紧算子的谱结构

非零谱点的隔离性与有限维特征子空间是紧算子的标志：Fredholm 二择一保证单射的非零 $\lambda I-A$ 自动可逆，而单位球的非列紧性迫使无穷多个特征值只能向 $0$ 堆积。

!!! abstract "定理 4.1（Riesz–Schauder 谱定理）"
    设 $X$ 是无穷维复 Banach 空间，$A\in\mathcal K(X)$。则
    (i) $0\in\sigma(A)$；
    (ii) $\sigma(A)\setminus\{0\}=\sigma_p(A)\setminus\{0\}$；
    (iii) $\sigma_p(A)$ 只以 $0$ 为可能聚点，且每个非零特征值的特征子空间有限维。

??? note "证明"
    **要证**：$0\in\sigma(A)$，$\sigma(A)\setminus\{0\}=\sigma_p(A)\setminus\{0\}$，非零特征值只以 $0$ 为聚点且特征子空间有限维。

    **已知**：定理 3.1；Riesz 引理；$A$ 紧；$X$ 无穷维。

    **第一步（非零谱点是特征值）**：设 $\lambda\ne0$，$A/\lambda$ 紧。若 $\lambda\notin\sigma_p(A)$，则 $I-A/\lambda$ 单射；由定理 3.1 的情形 (a) 它可逆，故 $\lambda I-A=\lambda(I-A/\lambda)$ 可逆，$\lambda\in\rho(A)$。反向由特征值的定义。

    **第二步（$0\in\sigma(A)$）**：若 $0\notin\sigma(A)$，则 $A^{-1}\in\mathcal B(X)$，于是 $I=A^{-1}A\in\mathcal K(X)$（命题 2.1）；单位球 $B_X$ 相对紧，与 $X$ 无穷维及 Riesz 引理矛盾。

    **第三步（聚点与重数）**：若互异特征值 $\lambda_n\to\lambda\ne0$，取对应特征向量 $x_n$，令 $E_n=\operatorname{span}\{x_1,\dots,x_n\}$，由 Riesz 引理取 $y_n\in E_n$，$\|y_n\|=1$，$\operatorname{dist}(y_n,E_{n-1})\ge1/2$。对 $n>m$，

    $$Ay_n-Ay_m=\lambda_n y_n-\big((\lambda_n I-A)y_n+Ay_m\big),$$

    方括号内元素属于 $E_{n-1}$，故 $\|Ay_n-Ay_m\|\ge|\lambda_n|/2\ge\delta/2$（$n$ 充分大时 $\delta>0$），与 $A$ 紧矛盾。特征子空间上 $A=\lambda I$，其单位球列紧，故该特征子空间有限维。

    **结论**：三条结论均成立。$\square$

## 5. 自伴紧算子与 Hilbert–Schmidt 定理

实对称矩阵可以用正交变换对角化；Hilbert 空间上的自伴紧算子有完全平行的结论：存在由特征向量组成的正交规范基，算子在这组基下是对角算子。以下先记录自伴算子的基本性质，再由二次型的极大值逐次取出特征向量。

!!! abstract "定义 5.1（自伴算子）"
    设 $H$ 是 Hilbert 空间，$A\in\mathcal B(H)$，$A^*$ 为由 $(Ax,y)=(x,A^*y)$ 确定的伴随算子。若 $A^*=A$，即 $(Ax,y)=(x,Ay)$（$x,y\in H$），称 $A$ 为**自伴算子**。

!!! abstract "命题 5.1（自伴算子的基本性质）"
    设 $A\in\mathcal B(H)$ 自伴。则
    (i) $(Ax,x)\in\mathbb R$；
    (ii) $\|A\|=\sup_{\|x\|=1}|(Ax,x)|$；
    (iii) 不同特征值的特征向量互相正交；
    (iv) $\sigma(A)\subset\mathbb R$，且 $\sigma_r(A)=\varnothing$。

??? note "证明（要点）"
    **要证**：上述四条性质。

    **已知**：内积对第二变元共轭线性；伴随的定义。

    (i) $(Ax,x)=\overline{(x,Ax)}=\overline{(Ax,x)}$，故为实数。

    (ii) 取相位使 $(Ax,e^{i\theta}y)$ 为实数，由极化恒等式与 $|(Au,u)|\le M\|u\|^2$（$M=\sup_{\|u\|=1}|(Au,u)|$）得 $|(Ax,y)|\le M$，故 $\|A\|\le M$；反向由定义得。

    (iii) 若 $Ax=\lambda x$、$Ay=\mu y$，则 $\lambda(x,y)=(Ax,y)=(x,Ay)=\bar\mu(x,y)$；由 (i) 特征值为实数且 $\lambda\ne\mu$，故 $(x,y)=0$。

    (iv) 若 $\lambda=a+ib$、$b\ne0$，由 (i) 对 $u=(A-aI)x$ 有 $(u,x)\in\mathbb R$，故

    $$\|(\lambda I-A)x\|^2=\|(A-aI)x\|^2+b^2\|x\|^2\ge b^2\|x\|^2,$$

    即 $\lambda I-A$ 与其伴随 $\bar\lambda I-A$ 都单射，于是值域闭且稠密，$\lambda\in\rho(A)$。若 $\lambda\in\sigma_r(A)$，则 $\bar\lambda\in\sigma_p(A)$，由特征值为实数得 $\lambda=\bar\lambda$，与 $\lambda I-A$ 单射矛盾。

    **结论**：四条性质均成立。$\square$

!!! abstract "定理 5.1（极大二次型给出特征向量）"
    设 $A\ne0$ 是 Hilbert 空间 $H$ 上的自伴紧算子。则存在单位向量 $x_0$ 与实数 $\lambda$，使

    $$Ax_0=\lambda x_0,\qquad |\lambda|=\|A\|.$$

??? note "证明"
    **要证**：二次型 $(Ax,x)$ 在单位球面上的极大值点给出特征向量，且特征值的模为 $\|A\|$。

    **已知**：命题 5.1(ii)；$A$ 紧且自伴。

    **第一步（取极大化序列）**：令 $M=\|A\|>0$；必要时用 $-A$ 代替 $A$，可设 $\lambda=\sup_{\|x\|=1}(Ax,x)=M$。取 $x_n$，$\|x_n\|=1$，$(Ax_n,x_n)\to\lambda$。

    **第二步（$Ax_n-\lambda x_n\to0$）**：由自伴性与 $\|Ax_n\|\le\lambda$，

    $$\|Ax_n-\lambda x_n\|^2=\|Ax_n\|^2-2\lambda(Ax_n,x_n)+\lambda^2\le2\lambda^2-2\lambda(Ax_n,x_n)\to0.$$

    **第三步（紧性取极限）**：$A$ 紧给出子列 $Ax_{n_k}\to y$；由第二步 $\lambda x_{n_k}\to y$，令 $x_0=y/\lambda$，则 $\|x_0\|=1$，且令 $k\to\infty$ 得 $Ax_0=\lambda x_0$。这里 $|\lambda|=\|A\|$。

    **结论**：$x_0$ 是单位特征向量，对应特征值 $\lambda$，且 $|\lambda|=\|A\|$。$\square$

!!! abstract "定理 5.2（Hilbert–Schmidt 定理）"
    设 $A$ 是 Hilbert 空间 $H$ 上的自伴紧算子。则存在由 $A$ 的特征向量组成的正交规范基 $\{e_i\}$，对应特征值 $\lambda_i\in\mathbb R$，使

    $$Ax=\sum_i\lambda_i(x,e_i)e_i\qquad(x\in H),$$

    且非零特征值至多可数、只以 $0$ 为聚点。

??? note "证明"
    **要证**：特征向量张成 $H$，且 $A$ 在这组正交规范基下展开为上述级数。

    **已知**：定理 5.1；自伴性与紧性在正交补上的限制仍成立。

    **第一步（极大正交特征向量族）**：由定理 5.1，$A$ 有特征向量；考虑由 $A$ 的特征向量组成的正交规范集，按包含关系排序，全序子集之并仍是这样的集，由 Zorn 引理取极大元 $\{e_i\}$。

    **第二步（正交补为零）**：令 $M=\overline{\operatorname{span}}\{e_i\}$。自伴性给出 $A(M)\subset M$ 与 $A(M^\perp)\subset M^\perp$，故 $A|_{M^\perp}$ 是 $M^\perp$ 上的自伴紧算子。若 $M^\perp\ne\{0\}$，则当 $A|_{M^\perp}\ne0$ 时定理 5.1 给出 $M^\perp$ 中的单位特征向量，当 $A|_{M^\perp}=0$ 时 $M^\perp$ 中任意单位向量都是 $0$-特征向量；两种情形都与 $\{e_i\}$ 的极大性矛盾。故 $M=H$。

    **第三步（展开与谱的聚点）**：对 $x\in H$，$x=\sum_i(x,e_i)e_i$；由 $A$ 连续得 $Ax=\sum_i\lambda_i(x,e_i)e_i$（级数由 $\sum_i|(x,e_i)|^2\le\|x\|^2$ 与 $|\lambda_i|\le\|A\|$ 收敛）。若有无穷多个 $|\lambda_i|\ge\varepsilon>0$，则由正交性 $\|Ae_i-Ae_j\|^2=|\lambda_i|^2+|\lambda_j|^2\ge2\varepsilon^2$，与 $A$ 紧矛盾；故非零特征值至多可数且只以 $0$ 为聚点。

    **结论**：$\{e_i\}$ 是正交规范基，展开式成立。$\square$

## 例题

!!! example "例 6.1（Volterra 算子的谱）"
    在 $C[0,1]$（一致范数）上取 $(Tu)(t)=\int_0^t u(s)\,ds$。证明 $T$ 是紧算子，且 $\sigma(T)=\{0\}$。

??? note "解答"
    紧性：$\|Tu\|_\infty\le\|u\|_\infty$，且 $|Tu(t)-Tu(t')|\le|t-t'|\|u\|_\infty$，故 $T$ 把单位球映成一致有界且等度连续的集；由 Arzelà–Ascoli 定理，$T$ 紧。

    谱：若 $\lambda\ne0$ 是特征值，则 $Tu=\lambda u$，求导得 $u'=\lambda^{-1}u$，故 $u(t)=Ce^{t/\lambda}$；由 $u(0)=0$ 得 $C=0$，故无特征值。由定理 4.1，$\sigma(T)\setminus\{0\}=\varnothing$；又 $T$ 紧且 $C[0,1]$ 无穷维，故 $0\in\sigma(T)$。于是 $\sigma(T)=\{0\}$。$\square$

!!! example "例 6.2（Fredholm 二择一的具体形式）"
    设 $K\in C([0,1]^2)$，在 $C[0,1]$ 上定义

    $$(Au)(t)=\int_0^1K(t,s)u(s)\,ds.$$

    证明 $A$ 紧，并写出 $Tu=y$（$T=I-A$）的 Fredholm 二择一。

??? note "解答"
    令 $M=\max|K|$。则 $\|Au\|_\infty\le M\|u\|_\infty$；又

    $$|(Au)(t)-(Au)(t')|\le\max_{s\in[0,1]}|K(t,s)-K(t',s)|\,\|u\|_\infty,$$

    由 $K$ 在 $[0,1]^2$ 上一致连续，右端对 $\|u\|_\infty\le1$ 一致地随 $|t-t'|\to0$ 趋于 $0$，故 $A$ 把单位球映成等度连续集；由 Arzelà–Ascoli 定理，$A$ 紧。

    由定理 3.1，恰有一种情形：或者 $u-\int_0^1K(t,s)u(s)\,ds=0$ 只有零解，此时对每个 $y\in C[0,1]$ 方程 $Tu=y$ 有唯一连续解；或者齐次方程有 $n$ 个线性无关解，此时 $Tu=y$ 有解当且仅当

    $$\int_0^1f(t)y(t)\,dt=0$$

    对共轭齐次方程 $f(t)-\int_0^1K(s,t)f(s)\,ds=0$ 的每个解 $f$ 成立。$\square$

## 习题

1. 设 $X$ 是无穷维 Banach 空间，$A\in\mathcal K(X)$。证明 $A$ 没有有界逆。
2. 设 $A$ 是闭线性算子，$\lambda_1,\dots,\lambda_n$ 是 $A$ 的互异特征值，$x_i$ 是对应特征向量。证明 $\{x_1,\dots,x_n\}$ 线性无关。
3. 设 $X$ 是 Banach 空间，$A\in\mathcal K(X)$ 且存在 $a>0$ 使 $\|Ax\|\ge a\|x\|$（$x\in X$）。证明 $\dim X<\infty$。

??? note "习题答案"
    **1.** 若 $A^{-1}\in\mathcal B(X)$，则 $I=A^{-1}A$ 是紧算子（命题 2.1）。但无穷维空间中单位球不列紧：由 Riesz 引理可取 $x_n$，$\|x_n\|=1$，$\operatorname{dist}(x_n,\operatorname{span}\{x_1,\dots,x_{n-1}\})\ge1/2$，它没有收敛子列，矛盾。

    **2.** 对 $n$ 归纳。设 $\sum_{i=1}^n c_ix_i=0$，用 $A$ 作用得 $\sum_i c_i\lambda_ix_i=0$；减去 $\lambda_n$ 倍原式得 $\sum_{i<n}c_i(\lambda_i-\lambda_n)x_i=0$。由归纳假设 $c_i=0$（$i<n$），再得 $c_nx_n=0$，故 $c_n=0$。

    **3.** 由 $\|Ax\|\ge a\|x\|$ 知 $A$ 是单射且 $R(A)$ 闭：若 $Ax_n\to y$，则 $\|x_n-x_m\|\le a^{-1}\|Ax_n-Ax_m\|$，故 $x_n\to x$ 且 $y=Ax$。于是 $A^{-1}:R(A)\to X$ 有界。若 $\dim X=\infty$，则 $A(B_X)$ 的相对紧性推出 $B_X=A^{-1}(A(B_X))$ 相对紧，与 Riesz 引理矛盾（同第 1 题），故 $\dim X<\infty$。

## 相关页面

- 先修：[赋范线性空间与 Banach 空间](banach-spaces.md)——算子范数、Riesz 引理与 $C(\Omega)$、$L^p$ 等函数空间例子。
- 先修：[Banach 空间三大定理](banach-theorems.md)——开映射定理、闭图像定理与 Hahn–Banach 定理是 Fredholm 理论的工具。
- 先修：[Hilbert 空间](hilbert.md)——自伴算子、伴随算子与正交投影是 Hilbert–Schmidt 定理的语言。
- 先修：[度量空间与完备化](metric-complete.md)——积分算子的紧性由 Arzelà–Ascoli 定理判定。
- 延伸：[共轭空间、弱收敛与自反空间](weak-convergence.md)——紧算子把弱收敛列映成强收敛列，谱理论由此展开。
- 上级：[数学](../index.md)。
