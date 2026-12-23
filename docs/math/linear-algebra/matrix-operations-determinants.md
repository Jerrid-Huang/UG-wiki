# 矩阵运算与行列式计算

行列式已在[行列式的定义与性质](axler-determinant-definition.md)中作为线性算子的伸缩系数被公理化地定义；本页转向矩阵本身，把加法、乘法、分块与初等矩阵组织成可计算的代数，再把行列式化为按行展开、Laplace 展开与 Binet–Cauchy 公式。最终用伴随矩阵表示逆矩阵，并用分块消元得到 Schur 补与分块行列式公式，供方程组与标准形页面调用。以下固定 $\mathbb{F}=\mathbb{R}$ 或 $\mathbb{C}$，$\det A$ 表示方阵 $A$ 的行列式。

!!! tip "前置与后续"
    前置：[行列式的定义与性质](axler-determinant-definition.md)（置换公式与乘性）、[线性映射与矩阵](axler-linear-maps.md)（矩阵表示与复合）。后续：[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)（初等矩阵、相抵标准形与秩）、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)（消元实现）。

## 1. 矩阵的运算与分块

矩阵是线性映射的坐标表，矩阵乘法是映射复合的坐标表；运算律与分块规则是后文全部计算的依据。

!!! abstract "定义 1.1（矩阵运算与转置）"
    设 $A=(a_{ij}),B=(b_{ij})\in\mathbb{F}^{m\times n}$，$C=(c_{ij})\in\mathbb{F}^{n\times p}$，$D\in\mathbb{F}^{p\times q}$，$\lambda\in\mathbb{F}$。定义

    $$(A+B)_{ij}=a_{ij}+b_{ij},\quad (\lambda A)_{ij}=\lambda a_{ij},\quad (AC)_{ij}=\sum_{k=1}^{n}a_{ik}c_{kj},$$

    并把 $A^{\mathrm T}=(a_{ji})\in\mathbb{F}^{n\times m}$ 称为 $A$ 的**转置**（transpose）。当 $m=n$ 时称 $A$ 为**方阵**（square matrix）；$n$ 阶单位矩阵记作 $I_n$，零矩阵记作 $O$。

由定义逐项展开得结合律 $(AC)D=A(CD)$、分配律 $(A+B)C=AC+BC$、$AI_n=A=I_mA$ 与反序律 $(AC)^{\mathrm T}=C^{\mathrm T}A^{\mathrm T}$。把 $X\in\mathbb{F}^{m\times n}$ 的行按 $m=m_1+\dots+m_p$、列按 $n=n_1+\dots+n_q$ 分组，所得 $p\times q$ 个块构成 $X$ 的**分块矩阵**（block matrix）表示；若 $Y\in\mathbb{F}^{n\times r}$ 的行按同样的 $n_1,\dots,n_q$ 分组，则 $(XY)_{\alpha\gamma}=\sum_\beta X_{\alpha\beta}Y_{\beta\gamma}$，$(X^{\mathrm T})_{\alpha\beta}=X_{\beta\alpha}^{\mathrm T}$。

## 2. 初等矩阵与可逆矩阵

交换两行、把某行乘以非零数、把某行的倍数加到另一行，这三种操作称为**初等行变换**（elementary row operation）；它们都可以用只改动少数行的方阵左乘来实现，写成乘法后，可逆性就化为矩阵分解问题。

!!! abstract "定义 2.1（初等矩阵）"
    对单位矩阵作一次初等行变换所得的矩阵称为**初等矩阵**（elementary matrix）：$S_{ij}$ 交换第 $i,j$ 行；$D_i(\lambda)$ 把第 $i$ 行乘以非零数 $\lambda$；$T_{ij}(\lambda)$ 把第 $j$ 行的 $\lambda$ 倍加到第 $i$ 行（$i\ne j$）。

直接相乘得 $S_{ij}^{-1}=S_{ij}$、$D_i(\lambda)^{-1}=D_i(\lambda^{-1})$、$T_{ij}(\lambda)^{-1}=T_{ij}(-\lambda)$；左乘它们分别实现交换两行、把某行乘以 $\lambda$、把某行的 $\lambda$ 倍加到另一行，右乘则实现相应的列变换。

!!! abstract "定义 2.2（可逆矩阵）"
    设 $A\in\mathbb{F}^{n\times n}$。若存在 $B\in\mathbb{F}^{n\times n}$ 使 $AB=BA=I_n$，则称 $A$ 为**可逆矩阵**（invertible matrix），$B$ 称为 $A$ 的逆矩阵。

!!! abstract "定理 2.1（逆矩阵的唯一性与运算律）"
    若 $A$ 可逆，则其逆矩阵唯一，记作 $A^{-1}$。若同阶方阵 $A,B$ 可逆、$\lambda\ne0$，则 $AB$、$A^{\mathrm T}$、$\lambda A$ 均可逆，且 $(AB)^{-1}=B^{-1}A^{-1}$、$(A^{\mathrm T})^{-1}=(A^{-1})^{\mathrm T}$、$(\lambda A)^{-1}=\lambda^{-1}A^{-1}$。

??? note "证明"
    **要证**：逆矩阵唯一，且乘积、转置、数乘的逆公式成立。

    **已知**：定义 2.2；第 1 节矩阵乘法的结合律与转置反序律。

    **第一步（唯一性）**：若 $AB=BA=I_n$、$AC=CA=I_n$，则 $B=B(AC)=(BA)C=C$。

    **第二步（乘积）**：$(AB)(B^{-1}A^{-1})=A(BB^{-1})A^{-1}=AA^{-1}=I_n$，同理 $(B^{-1}A^{-1})(AB)=I_n$，故 $(AB)^{-1}=B^{-1}A^{-1}$。

    **第三步（转置与数乘）**：由 $AA^{-1}=I_n$ 取转置得 $(A^{-1})^{\mathrm T}A^{\mathrm T}=I_n$，同理得另一侧，故 $(A^{\mathrm T})^{-1}=(A^{-1})^{\mathrm T}$；又 $(\lambda A)(\lambda^{-1}A^{-1})=I_n$ 且反序同理，故 $(\lambda A)^{-1}=\lambda^{-1}A^{-1}$。

    **结论**：唯一性与三条公式成立。$\square$

## 3. 行列式的展开与计算

置换公式有 $n!$ 项，不能直接用于计算；按一行或若干行展开能把 $n$ 阶行列式化为低阶行列式之和，这是计算的基本路线。

!!! abstract "定义 3.1（子式、余子式与代数余子式）"
    设 $A\in\mathbb{F}^{m\times n}$，$1\le k\le\min\{m,n\}$。取 $k$ 行 $I$ 与 $k$ 列 $J$，记 $A[I,J]$ 为所得子矩阵，称 $\det A[I,J]$ 为 $A$ 的一个 $k$ 阶**子式**（minor）。当 $A=(a_{ij})$ 为 $n$ 阶方阵时，删去第 $i$ 行与第 $j$ 列所得的 $(n-1)$ 阶子式 $M_{ij}$ 称为 $a_{ij}$ 的**余子式**（minor of $a_{ij}$），$C_{ij}=(-1)^{i+j}M_{ij}$ 称为 $a_{ij}$ 的**代数余子式**（cofactor）。

代数余子式的符号只由位置 $(i,j)$ 决定；把它与元素相乘并按行求和，正是把 $n$ 阶行列式降为 $n-1$ 阶行列式的办法。

!!! abstract "定理 3.1（按一行或一列展开）"
    设 $A=(a_{ij})$ 为 $n$ 阶方阵，则 $\det A=\sum_{j=1}^{n}a_{ij}C_{ij}$（$1\le i\le n$），$\det A=\sum_{i=1}^{n}a_{ij}C_{ij}$（$1\le j\le n$）。

??? note "证明"
    **要证**：行列式可按任一行或任一列展开为元素与代数余子式之积的和。

    **已知**：[行列式的定义与性质](axler-determinant-definition.md)的定理 2.2（置换公式）；对置换求和作 $\sigma\mapsto\sigma^{-1}$ 得 $\det A^{\mathrm T}=\det A$。

    **第一步（第一行）**：在置换公式中令 $\sigma(1)=j$，则 $\sigma$ 在其余位置诱导 $\{1,\dots,n\}\setminus\{j\}$ 上的置换 $\tau$，且 $\operatorname{sign}(\sigma)=(-1)^{j-1}\operatorname{sign}(\tau)$；固定 $j$ 求和得 $\det A=\sum_j a_{1j}(-1)^{j-1}M_{1j}=\sum_j a_{1j}C_{1j}$。

    **第二步（一般行与列）**：对第 $i$ 行，用 $i-1$ 次相邻行交换把它移到第一行，得 $\det A=(-1)^{i-1}\sum_j a_{ij}(-1)^{1+j}M_{ij}=\sum_j a_{ij}C_{ij}$。列展开由 $\det A=\det A^{\mathrm T}$ 及转置对应余子式得到。

    **结论**：按行、按列的展开公式成立。$\square$

!!! abstract "定理 3.2（Laplace 展开）"
    设 $A$ 为 $n$ 阶方阵，$1\le k<n$，$I=\{i_1<\dots<i_k\}$，$J=\{j_1<\dots<j_k\}$，$I^c,J^c$ 为补集。则

    $$\det A=\sum_J(-1)^{i_1+\dots+i_k+j_1+\dots+j_k}\det A[I,J]\det A[I^c,J^c],$$

    其中求和遍历所有 $1\le j_1<\dots<j_k\le n$。

??? note "证明"
    **要证**：按指定的 $k$ 行作 Laplace 展开的公式。

    **已知**：[行列式的定义与性质](axler-determinant-definition.md)的定理 2.2（置换公式）与命题 4.1(a)（交换两行变号）。

    **第一步（前 $k$ 行）**：先设 $I=\{1,\dots,k\}$。对任一置换 $\sigma$ 令 $J=\sigma(I)=\{j_1<\dots<j_k\}$，则 $\operatorname{sign}(\sigma)=(-1)^{\sum_s(j_s-s)}\operatorname{sign}(\tau_1)\operatorname{sign}(\tau_2)$，其中 $\tau_1,\tau_2$ 是 $\sigma$ 在 $J$ 与 $J^c$ 上诱导的置换。固定 $J$ 对 $\tau_1,\tau_2$ 求和得 $(-1)^{\sum_s(j_s-s)}\det A[I,J]\det A[I^c,J^c]$。

    **第二步（一般行集）**：对一般 $I$，用相邻行交换把第 $i_1,\dots,i_k$ 行移到前 $k$ 行，共交换 $\sum_s(i_s-s)$ 次，每次变号；按第一步展开后再乘回该符号，两者指数相差 $k(k+1)$，为偶数，即得公式。

    **结论**：Laplace 展开公式成立。$\square$

计算时先用初等行变换化出零，再选零最多的行、列展开；每一步对行列式的作用见[行列式的定义与性质](axler-determinant-definition.md)的命题 4.1 与定理 3.1。

## 4. Binet–Cauchy 公式

方阵乘积的行列式等于行列式之积；两个非方阵相乘时，乘积的行列式变成最大阶子式的配对求和。

!!! abstract "定理 4.1（Binet–Cauchy 公式）"
    设 $A$ 为 $m\times n$ 矩阵，$B$ 为 $n\times m$ 矩阵。若 $m>n$，则 $\det(AB)=0$；若 $m\le n$，则

    $$\det(AB)=\sum_{1\le i_1<\dots<i_m\le n}\det A[\{1,\dots,m\},\{i_1,\dots,i_m\}]\det B[\{i_1,\dots,i_m\},\{1,\dots,m\}].$$

??? note "证明"
    **要证**：$m>n$ 时 $\det(AB)=0$，$m\le n$ 时 $AB$ 的 $m$ 阶行列式按 $A$、$B$ 的 $m$ 阶子式配对求和。

    **已知**：行列式的多重线性与交错性、置换公式与乘性（[行列式的定义与性质](axler-determinant-definition.md)的定理 2.1、定理 2.2、定理 3.2）。

    **第一步（$m>n$）**：在 $A$ 右边补 $m-n$ 个零列得 $m$ 阶方阵 $\widetilde A$，在 $B$ 下边补 $m-n$ 个零行得 $\widetilde B$，则 $\widetilde A\widetilde B=AB$；$\widetilde A$ 有零列，故 $\det(AB)=\det\widetilde A\det\widetilde B=0$。

    **第二步（按行展开）**：写出 $B$ 的第 $j$ 行为 $\boldsymbol\beta_j^{\mathrm T}$，则 $AB$ 的第 $r$ 行是 $\sum_{j=1}^{n}a_{rj}\boldsymbol\beta_j^{\mathrm T}$。由多重线性，

    $$\det(AB)=\sum_{1\le j_1,\dots,j_m\le n}a_{1j_1}\cdots a_{mj_m}\det(\boldsymbol\beta_{j_1},\dots,\boldsymbol\beta_{j_m}).$$

    **第三步（按列集分组）**：当 $j_1,\dots,j_m$ 中有重复时行列式为零；对其余项按集合 $I=\{i_1<\dots<i_m\}$ 分组，同组的排列给出 $\det A[\{1,\dots,m\},I]\det B[I,\{1,\dots,m\}]$，求和即得。

    **结论**：$m>n$ 时为 $0$，$m\le n$ 时公式成立。$\square$

当 $m=n$ 时，定理 4.1 退化为 $\det(AB)=\det A\det B$，即[行列式的定义与性质](axler-determinant-definition.md)的定理 3.2。

## 5. 伴随矩阵与逆矩阵

按一行展开的工具可以把所有余子式排成一个矩阵，从而用行列式表示逆矩阵。

!!! abstract "定义 5.1（伴随矩阵）"
    设 $A=(a_{ij})$ 为 $n$ 阶方阵，$C_{ij}$ 为 $a_{ij}$ 的代数余子式，记 $C=(C_{ij})\in\mathbb{F}^{n\times n}$。称 $A^*=C^{\mathrm T}$ 为 $A$ 的**伴随矩阵**（adjugate matrix），即 $A^*$ 的第 $(i,j)$ 元是 $C_{ji}$。

!!! abstract "定理 5.1（伴随矩阵与行列式）"
    对任意 $n$ 阶方阵 $A$，有 $AA^*=A^*A=(\det A)I_n$。

??? note "证明"
    **要证**：$A$ 与其伴随矩阵的乘积等于 $\det A$ 乘单位矩阵。

    **已知**：定理 3.1 的按行、按列展开；两行（列）相同的行列式为零（[行列式的定义与性质](axler-determinant-definition.md)的命题 4.1(a)）。

    **第一步（$AA^*$ 的元素）**：$(AA^*)_{ij}=\sum_{k=1}^{n}a_{ik}C_{jk}$。当 $i=j$ 时由定理 3.1 按第 $i$ 行展开得 $\det A$；当 $i\ne j$ 时，把 $A$ 的第 $j$ 行换成第 $i$ 行得 $\widetilde A$，它两行相同故 $\det\widetilde A=0$，而按第 $j$ 行展开正是该和，故为 $0$。

    **第二步（$A^*A$ 的元素）**：$(A^*A)_{ij}=\sum_k C_{ki}a_{kj}$。$i=j$ 时由按列展开得 $\det A$；$i\ne j$ 时把 $A$ 的第 $i$ 列换成第 $j$ 列，所得矩阵两列相同，按第 $i$ 列展开知该和为 $0$。

    **结论**：$AA^*=A^*A=(\det A)I_n$。$\square$

!!! abstract "定理 5.2（逆矩阵公式）"
    方阵 $A$ 可逆当且仅当 $\det A\ne0$；此时 $A^{-1}=\frac{1}{\det A}A^*$，且 $\det(A^{-1})=(\det A)^{-1}$。

??? note "证明"
    **要证**：$A$ 可逆当且仅当 $\det A\ne0$，且逆矩阵由伴随矩阵给出。

    **已知**：定理 5.1；定义 2.2；行列式的乘性 $\det(AB)=\det A\det B$ 与 $\det I_n=1$（[行列式的定义与性质](axler-determinant-definition.md)的定理 3.2、定义 1.1）。

    **第一步（$\det A\ne0$ 推出可逆）**：若 $\det A\ne0$，由定理 5.1，$A\big(\frac{1}{\det A}A^*\big)=\big(\frac{1}{\det A}A^*\big)A=I_n$，故 $A$ 可逆且 $A^{-1}=\frac{1}{\det A}A^*$。

    **第二步（可逆推出 $\det A\ne0$）**：若 $A$ 可逆、逆为 $B$，则 $\det A\det B=\det(AB)=\det I_n=1$，故 $\det A\ne0$，且 $\det(A^{-1})=(\det A)^{-1}$。

    **结论**：可逆性与行列式非零等价，逆矩阵公式成立。$\square$

由此，$n$ 元线性方程组的 Cramer 法则可由 $A^{-1}=\frac{1}{\det A}A^*$ 直接推出，见[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)的定理 4.3；本页不展开。

## 6. 分块行列式、Schur 补与迹

分块矩阵的逆不能总是由各块的逆直接拼成；用分块矩阵乘法把一个块化为零，代价就是 Schur 补。矩阵的迹则是另一条在分块与乘积中保持简单的性质。

!!! abstract "定义 6.1（矩阵的迹）"
    设 $A=(a_{ij})$ 为 $n$ 阶方阵，称 $\operatorname{tr}A=\sum_{i=1}^{n}a_{ii}$ 为 $A$ 的**迹**（trace）。

设 $A=(a_{ij})$、$B=(b_{ij})$ 为同阶方阵，$\lambda$ 为标量；直接展开得 $\operatorname{tr}(A+B)=\operatorname{tr}A+\operatorname{tr}B$、$\operatorname{tr}(\lambda A)=\lambda\operatorname{tr}A$、$\operatorname{tr}(A^{\mathrm T})=\operatorname{tr}A$，以及 $\operatorname{tr}(AB)=\operatorname{tr}(BA)$（交换 $\sum_i\sum_k a_{ik}b_{ki}$ 的求和次序）。

!!! abstract "定理 6.1（分块三角矩阵的行列式）"
    设 $A\in\mathbb{F}^{k\times k}$、$D\in\mathbb{F}^{l\times l}$、$B\in\mathbb{F}^{k\times l}$、$C\in\mathbb{F}^{l\times k}$，则

    $$\det\begin{pmatrix}A&B\\O&D\end{pmatrix}=\det\begin{pmatrix}A&O\\C&D\end{pmatrix}=\det A\det D.$$

??? note "证明"
    **要证**：分块三角矩阵的行列式等于对角块行列式之积。

    **已知**：定理 3.2 的 Laplace 展开；含零列的行列式为零（[行列式的定义与性质](axler-determinant-definition.md)的定理 2.2）。

    **第一步（按前 $k$ 行展开）**：对 $M=\begin{pmatrix}A&B\\O&D\end{pmatrix}$ 按前 $k$ 行作定理 3.2 的展开。取 $k$ 列的列集 $J\subseteq\{1,\dots,k+l\}$，得 $\det M=\sum_J(-1)^{\sum_{i=1}^k i+\sum_{j\in J}j}\det M[\{1,\dots,k\},J]\det M[\{k+1,\dots,k+l\},J^c]$。

    **第二步（排除 $J$）**：若 $J\ne\{1,\dots,k\}$，则 $J^c$ 含某个属于 $\{1,\dots,k\}$ 的列，下半块该列全为零，故对应行列式为零；只剩 $J=\{1,\dots,k\}$，符号为 $1$，两个子式分别为 $\det A$、$\det D$。

    **第三步（下三角）**：对下三角矩阵取转置化为上三角情形，对角块变为 $A^{\mathrm T},D^{\mathrm T}$；由方阵与其转置的行列式相等（对置换公式作 $\sigma\mapsto\sigma^{-1}$）与已证的上三角情形，其行列式为 $\det A^{\mathrm T}\det D^{\mathrm T}=\det A\det D$。

    **结论**：上、下分块三角矩阵的行列式均等于对角块行列式之积。$\square$

!!! abstract "定理 6.2（Schur 补与分块求逆）"
    设 $M=\begin{pmatrix}A&B\\C&D\end{pmatrix}$ 为 $k+l$ 阶方阵，其中 $A$ 为 $k$ 阶可逆方阵，$B\in\mathbb{F}^{k\times l}$、$C\in\mathbb{F}^{l\times k}$、$D\in\mathbb{F}^{l\times l}$，令 $S=D-CA^{-1}B$，称 $S$ 为 $A$ 的 **Schur 补**（Schur complement）。则

    $$M=\begin{pmatrix}I_k&O\\CA^{-1}&I_l\end{pmatrix}\begin{pmatrix}A&O\\O&S\end{pmatrix}\begin{pmatrix}I_k&A^{-1}B\\O&I_l\end{pmatrix},$$

    从而 $\det M=\det A\det S$，且 $M$ 可逆当且仅当 $S$ 可逆；此时

    $$M^{-1}=\begin{pmatrix}I_k&-A^{-1}B\\O&I_l\end{pmatrix}\begin{pmatrix}A^{-1}&O\\O&S^{-1}\end{pmatrix}\begin{pmatrix}I_k&O\\-CA^{-1}&I_l\end{pmatrix}.$$

??? note "证明"
    **要证**：分块分解式、行列式公式、可逆性判据与逆矩阵公式。

    **已知**：第 1 节分块乘法；定理 6.1、定理 5.2；行列式的乘性（[行列式的定义与性质](axler-determinant-definition.md)的定理 3.2）。

    **第一步（分解式）**：直接相乘，三个分块矩阵的乘积为 $M$；左右两个外侧矩阵的对角块为 $I_k,I_l$，由定理 6.1 其行列式均为 $1$。

    **第二步（行列式与可逆性）**：由第一步与行列式的乘性，$\det M=\det\begin{pmatrix}A&O\\O&S\end{pmatrix}=\det A\det S$，故由定理 5.2，$M$ 可逆当且仅当 $\det S\ne0$，即 $S$ 可逆。

    **第三步（逆矩阵）**：$S$ 可逆时，对分解式三个矩阵逐个取逆并按反序相乘；分块三角矩阵的逆只需把非对角块变号，即得 $M^{-1}$ 的公式。

    **结论**：Schur 补公式与分块求逆公式成立。$\square$

## 例题

!!! example "例 1.1"
    计算 $A=\begin{pmatrix}1&2&0&0\\3&1&2&0\\0&3&1&2\\0&0&3&1\end{pmatrix}$ 的行列式。

??? note "解答"
    第一列只有前两个元素非零，按第一列展开得 $\det A=1\cdot C_{11}+3\cdot C_{21}$。

    删去第 $1$ 行第 $1$ 列得 $M_{11}=\begin{vmatrix}1&2&0\\3&1&2\\0&3&1\end{vmatrix}=1(1-6)-2(3-0)=-11$，故 $C_{11}=-11$。删去第 $2$ 行第 $1$ 列得 $M_{21}=\begin{vmatrix}2&0&0\\3&1&2\\0&3&1\end{vmatrix}=2(1-6)=-10$，故 $C_{21}=-M_{21}=10$。于是 $\det A=1\cdot(-11)+3\cdot10=19$。

!!! example "例 1.2"
    设 $A=\begin{pmatrix}1&2&0\\0&1&1\end{pmatrix}$，$B=\begin{pmatrix}1&0\\2&1\\0&1\end{pmatrix}$。直接计算 $\det(AB)$，并用 Binet–Cauchy 公式验证。

??? note "解答"
    先算 $AB=\begin{pmatrix}5&2\\2&2\end{pmatrix}$，故 $\det(AB)=10-4=6$。另一方面，列集 $\{1,2\},\{1,3\},\{2,3\}$ 对应的 $A$ 的 $2$ 阶子式分别为 $1,1,2$，$B$ 的相应行子式也分别为 $1,1,2$，故三项之和为 $1\cdot1+1\cdot1+2\cdot2=6$，与直接计算一致。

## 习题

1. 计算 $\det\begin{pmatrix}2&1&0&0\\1&2&1&0\\0&1&2&1\\0&0&1&2\end{pmatrix}$。
2. 设 $A\in\mathbb{F}^{m\times n}$、$B\in\mathbb{F}^{n\times m}$，用分块行列式与 Schur 补证明 $\det(I_m+AB)=\det(I_n+BA)$。

??? note "习题答案"
    **1.** 按第一行展开：$\det A=2\det\begin{pmatrix}2&1&0\\1&2&1\\0&1&2\end{pmatrix}-\det\begin{pmatrix}1&1&0\\0&2&1\\0&1&2\end{pmatrix}$。第一个三阶行列式为 $2(4-1)-1(2-0)=4$，第二个为 $1(4-1)=3$，故原行列式为 $2\cdot4-3=5$。

    **2.** 令 $H=\begin{pmatrix}I_m&A\\-B&I_n\end{pmatrix}$。由定理 6.2 取 $S=I_n+BA$ 得 $\det H=\det I_m\cdot\det(I_n+BA)=\det(I_n+BA)$。交换 $H$ 的两个块行再交换两个块列得 $N=\begin{pmatrix}I_n&-B\\A&I_m\end{pmatrix}$，两处交换各使行列式乘以 $(-1)^{mn}$，合计为 $1$，故 $\det H=\det N$；对 $N$ 再用定理 6.2 得 $\det N=\det(I_m+AB)$。于是两式相等。

## 相关页面

- 先修：[行列式的定义与性质](axler-determinant-definition.md)、[线性映射与矩阵](axler-linear-maps.md)、[多项式与代数基础](polynomials-basics.md)
- 后续：[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)
- 数值实现：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)
