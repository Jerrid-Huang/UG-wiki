# 矩阵运算与行列式计算

行列式已在[行列式的定义与性质](axler-determinant-definition.md)中作为线性算子的伸缩系数被公理化地定义；本页转向矩阵本身，把加法、乘法、分块、初等矩阵与逆矩阵组织成一套可计算的代数，并把行列式化为按行展开、Laplace 展开与 Binet–Cauchy 公式，使高阶行列式和逆矩阵都能实际算出来。记 $\det A$ 为方阵 $A$ 的行列式，$\det T$ 仍表示线性算子 $T$ 的行列式，二者在矩阵表示下一致。

!!! tip "前置与后续"
    前置：[行列式的定义与性质](axler-determinant-definition.md)（$\det T$ 的公理化定义、置换公式与乘性）、[线性映射与矩阵](axler-linear-maps.md)（矩阵表示与复合）。后续：[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)把初等矩阵与逆矩阵用于方程组和相抵标准形；数值计算见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)与[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)。

## 1. 矩阵的代数运算与分块

矩阵是线性映射的系数表，矩阵乘法就是映射复合的系数表。把加法、数乘、乘法与转置的运算律一次记清，后面所有公式都只是这些运算律的展开。

!!! abstract "定义 1.1（矩阵的线性运算、乘法与转置）"
    设 $A=(a_{ij})\in\mathbb F^{m\times n}$，$B=(b_{ij})\in\mathbb F^{m\times n}$，$C=(c_{ij})\in\mathbb F^{n\times p}$，$\lambda\in\mathbb F$。定义

    $$(A+B)_{ij}=a_{ij}+b_{ij},\quad (\lambda A)_{ij}=\lambda a_{ij},\quad (AC)_{ij}=\sum_{k=1}^n a_{ik}c_{kj},$$

    并把 $A^{\mathrm T}=(a_{ji})\in\mathbb F^{n\times m}$ 称为 $A$ 的**转置**。当 $m=n$ 时称 $A$ 为方阵。

!!! abstract "定理 1.1（矩阵乘法的基本性质）"
    只要各式中的乘法有意义，就有 $(AB)C=A(BC)$，$(A+B)C=AC+BC$，$A(B+C)=AB+AC$，$AI_n=A=I_mA$，以及 $(AB)^{\mathrm T}=B^{\mathrm T}A^{\mathrm T}$。

??? note "证明"
    **要证**：乘法满足结合律与分配律，单位矩阵是乘法的单位元，乘积的转置等于转置的反序乘积。

    **已知**：定义 1.1；数域中加法的交换律、结合律与乘法对加法的分配律。

    **第一步**：记 $A=(a_{ij})$、$B=(b_{kl})$、$C=(c_{pq})$，由定义 1.1，$((AB)C)_{ij}=\sum_l(\sum_k a_{ik}b_{kl})c_{lj}=\sum_k a_{ik}(\sum_l b_{kl}c_{lj})=(A(BC))_{ij}$，交换有限和的次序即得结合律；分配律与单位元由逐项相加和 $\sum_k a_{ik}\delta_{kj}=a_{ij}$ 直接验证。

    **第二步**：$(AB)^{\mathrm T}_{ij}=(AB)_{ji}=\sum_k a_{jk}b_{ki}=\sum_k (B^{\mathrm T})_{ik}(A^{\mathrm T})_{kj}=(B^{\mathrm T}A^{\mathrm T})_{ij}$。

    **结论**：五条运算律全部成立。$\square$

!!! abstract "定义 1.2（分块矩阵）"
    设 $m=m_1+\dots+m_p$，$n=n_1+\dots+n_q$。把 $A$ 的行按 $m_1,\dots,m_p$ 分组、列按 $n_1,\dots,n_q$ 分组，得到 $p\times q$ 个块 $A_{\alpha\beta}$，称 $\begin{pmatrix}A_{11}&\cdots&A_{1q}\\ \vdots&&\vdots\\A_{p1}&\cdots&A_{pq}\end{pmatrix}$ 为**分块矩阵**。若 $A=(A_{\alpha\beta})$、$B=(B_{\beta\gamma})$ 的分块相容，则 $(AB)_{\alpha\gamma}=\sum_{\beta}A_{\alpha\beta}B_{\beta\gamma}$，且 $(A^{\mathrm T})_{\alpha\beta}=A_{\beta\alpha}^{\mathrm T}$；分块运算只是按块重新分组，这一观察在 Schur 补和分块行列式中反复使用。

## 2. 初等矩阵与可逆矩阵

对矩阵作初等行变换相当于在左边乘一个只改动少数元素的方阵；把这些方阵单独拿出来，就能把“变换”变成“乘法”，从而把可逆性也变成乘法分解问题。

!!! abstract "定义 2.1（初等矩阵）"
    对单位矩阵作一次初等行变换所得的矩阵称为**初等矩阵**：$S_{ij}$ 交换第 $i,j$ 行；$D_i(\lambda)$ 把第 $i$ 行乘以非零数 $\lambda$；$T_{ij}(\lambda)$ 把第 $j$ 行的 $\lambda$ 倍加到第 $i$ 行（$i\ne j$）。

!!! abstract "定理 2.1（初等矩阵的性质）"
    三类初等矩阵都可逆，且 $S_{ij}^{-1}=S_{ij}$，$D_i(\lambda)^{-1}=D_i(\lambda^{-1})$，$T_{ij}(\lambda)^{-1}=T_{ij}(-\lambda)$。左乘 $S_{ij}$、$D_i(\lambda)$、$T_{ij}(\lambda)$ 分别实现交换两行、把某行乘以 $\lambda$、把某行的 $\lambda$ 倍加到另一行；右乘则实现相应的列变换。

??? note "证明"
    **要证**：三类初等矩阵的逆矩阵公式，以及左乘、右乘与初等变换的对应。

    **已知**：定义 1.1 与定义 2.1。

    **第一步**：按定义直接相乘：$S_{ij}S_{ij}=I$，$D_i(\lambda)D_i(\lambda^{-1})=I$，$T_{ij}(\lambda)T_{ij}(-\lambda)=T_{ij}(0)=I$。

    **第二步**：设 $A$ 的第 $i$ 行为 $\boldsymbol r_i^{\mathrm T}$。$S_{ij}A$ 的第 $i,j$ 行分别是 $\boldsymbol r_j^{\mathrm T},\boldsymbol r_i^{\mathrm T}$；$D_i(\lambda)A$ 的第 $i$ 行是 $\lambda\boldsymbol r_i^{\mathrm T}$；$T_{ij}(\lambda)A$ 的第 $i$ 行是 $\boldsymbol r_i^{\mathrm T}+\lambda\boldsymbol r_j^{\mathrm T}$。右乘由转置 $(A P)^{\mathrm T}=P^{\mathrm T}A^{\mathrm T}$ 及 $S_{ij}^{\mathrm T}=S_{ij}$、$D_i(\lambda)^{\mathrm T}=D_i(\lambda)$、$T_{ij}(\lambda)^{\mathrm T}=T_{ji}(\lambda)$ 得到相同结论。

    **结论**：逆矩阵公式与行、列变换的乘法表示都成立。$\square$

!!! abstract "定义 2.2（可逆矩阵）"
    设 $A\in\mathbb F^{m\times n}$，$B\in\mathbb F^{n\times m}$。若 $AB=I_m$，称 $A$ 是 $B$ 的左逆；若 $A$ 同时有右逆 $B$ 与左逆 $C$，则 $C=C(AB)=(CA)B=B$，此时称 $A$ 为**可逆矩阵**，并记唯一的逆矩阵为 $A^{-1}$。

!!! abstract "定理 2.2（逆矩阵的运算律）"
    若 $A,B$ 为同阶可逆矩阵，$\lambda\ne0$，则 $AB$ 可逆且 $(AB)^{-1}=B^{-1}A^{-1}$；$A^{\mathrm T}$ 可逆且 $(A^{\mathrm T})^{-1}=(A^{-1})^{\mathrm T}$；$\lambda A$ 可逆且 $(\lambda A)^{-1}=\lambda^{-1}A^{-1}$。

??? note "证明"
    **要证**：乘积、转置与数乘的逆矩阵公式。

    **已知**：定义 2.2；矩阵乘法的结合律与转置反序律（定理 1.1）。

    **第一步**：$(AB)(B^{-1}A^{-1})=A(BB^{-1})A^{-1}=AA^{-1}=I$，同理 $(B^{-1}A^{-1})(AB)=I$，故 $(AB)^{-1}=B^{-1}A^{-1}$。

    **第二步**：由 $AA^{-1}=I$ 取转置得 $(A^{-1})^{\mathrm T}A^{\mathrm T}=I$，同理 $A^{\mathrm T}(A^{-1})^{\mathrm T}=I$，故 $(A^{\mathrm T})^{-1}=(A^{-1})^{\mathrm T}$。数乘的情形由 $(\lambda A)(\lambda^{-1}A^{-1})=AA^{-1}=I$ 直接得到。

    **结论**：三条公式成立。$\square$

## 3. 行列式的展开与计算

置换公式含有 $n!$ 项，不能直接用于计算；按一行或若干行展开能把 $n$ 阶行列式化为 $n-1$ 阶或更低阶行列式的组合，这是计算行列式的基本路线。

!!! abstract "定义 3.1（子式与代数余子式）"
    设 $A=(a_{ij})$ 为 $n$ 阶方阵。删去 $A$ 的第 $i$ 行与第 $j$ 列所得的 $n-1$ 阶行列式 $M_{ij}$ 称为 $a_{ij}$ 的**余子式**，$C_{ij}=(-1)^{i+j}M_{ij}$ 称为 $a_{ij}$ 的**代数余子式**。$A$ 的子矩阵的行列式简称**子式**。

!!! abstract "定理 3.1（按一行或一列展开）"
    设 $A=(a_{ij})$ 为 $n$ 阶方阵，则 $\det A=\sum_{j=1}^n a_{ij}C_{ij}$（$1\le i\le n$），$\det A=\sum_{i=1}^n a_{ij}C_{ij}$（$1\le j\le n$）。

??? note "证明"
    **要证**：行列式可按任一行或任一列展开为元素与代数余子式之积的和。

    **已知**：[行列式的定义与性质](axler-determinant-definition.md)的置换公式 $\det A=\sum_{\sigma}\operatorname{sgn}(\sigma)\prod_{k=1}^n a_{k,\sigma(k)}$；行列式与转置的行列式相等。

    **第一步**：先按第一行展开。在置换求和中令 $\sigma(1)=j$；去掉第一个位置后，$\sigma$ 在 $\{2,\dots,n\}$ 上诱导集合 $\{1,\dots,n\}\setminus\{j\}$ 的一个置换 $\tau$。把 $j$ 移到首位需 $j-1$ 次相邻对换，故 $\operatorname{sgn}(\sigma)=(-1)^{j-1}\operatorname{sgn}(\tau)$。对固定 $j$ 求和，$\tau$ 遍历删去第 $1$ 行第 $j$ 列的子阵的全部置换，所得正是 $(-1)^{j-1}M_{1j}$，于是 $\det A=\sum_j a_{1j}C_{1j}$。

    **第二步**：对第 $i$ 行，连续 $i-1$ 次交换相邻两行把第 $i$ 行移到第一行，每次变号，得 $\det A=(-1)^{i-1}\sum_j(-1)^{1+j}a_{ij}M_{ij}=\sum_j(-1)^{i+j}a_{ij}M_{ij}=\sum_j a_{ij}C_{ij}$。列展开由 $\det A=\det A^{\mathrm T}$ 及转置保持余子式得到。

    **结论**：按行、按列的展开公式成立。$\square$

!!! abstract "定理 3.2（Laplace 展开）"
    设 $A$ 为 $n$ 阶方阵，$1\le k<n$，$I=\{i_1<\dots<i_k\}$，记 $A[I,J]$ 为 $A$ 取行 $I$、列 $J$ 所得的子矩阵。则

    $$\det A=\sum_{1\le j_1<\dots<j_k\le n}(-1)^{i_1+\dots+i_k+j_1+\dots+j_k}\det A[I,J]\det A[I^c,J^c],$$

    其中 $J=\{j_1,\dots,j_k\}$，$I^c,J^c$ 表示相应的补集。

??? note "证明"
    **要证**：按指定的 $k$ 行作 Laplace 展开的公式。

    **已知**：置换公式；定理 3.1；交换两行或两列使行列式变号。

    **第一步**：先设 $I=\{1,\dots,k\}$。对任一置换 $\sigma$，令 $J=\sigma(I)$ 并按升序写为 $j_1<\dots<j_k$。$\sigma$ 的符号可分解为 $(-1)^{j_1+\dots+j_k-k(k+1)/2}\operatorname{sgn}(\tau_1)\operatorname{sgn}(\tau_2)$，其中 $\tau_1,\tau_2$ 分别是 $\sigma$ 在 $J$ 与 $J^c$ 上诱导的置换。固定 $J$ 对 $\tau_1,\tau_2$ 求和，即得 $(-1)^{j_1+\dots+j_k-k(k+1)/2}\det A[I,J]\det A[I^c,J^c]$；由于 $k(k+1)/2$ 与 $i_1+\dots+i_k$ 同奇偶，符号可写成 $(-1)^{i_1+\dots+i_k+j_1+\dots+j_k}$。

    **第二步**：对一般 $I$，用相邻两行的交换把第 $i_1,\dots,i_k$ 行移到前 $k$ 行，共交换 $\sum_{s=1}^k(i_s-s)$ 次，每次使行列式变号；移动后的矩阵按第一步展开，再把符号乘回去并化简，得到定理中的一般公式。

    **结论**：Laplace 展开公式成立。$\square$

实际计算时通常把定理 3.2 与行列式的基本性质合用：交换两行（列）变号；某行（列）乘以 $\lambda$ 使行列式乘以 $\lambda$；某行（列）的 $\lambda$ 倍加到另一行（列）不改变行列式；上三角与下三角矩阵的行列式等于对角元之积。先用初等变换化出大量零，再选零最多的行、列展开，相关性质见[行列式的定义与性质](axler-determinant-definition.md)。

## 4. Binet–Cauchy 公式及其推论

方阵的乘积行列式等于行列式之积；当两个矩阵不是方阵时，乘积的行列式不再是一个简单的乘积，而是所有最大阶子式的配对求和，这就是 Binet–Cauchy 公式。

!!! abstract "定理 4.1（Binet–Cauchy 公式）"
    设 $A$ 为 $m\times n$ 矩阵，$B$ 为 $n\times m$ 矩阵。若 $m>n$，则 $\det(AB)=0$；若 $m\le n$，则

    $$\det(AB)=\sum_{1\le i_1<\dots<i_m\le n}\det A[\{1,\dots,m\},\{i_1,\dots,i_m\}]\det B[\{i_1,\dots,i_m\},\{1,\dots,m\}].$$

??? note "证明"
    **要证**：$AB$ 的 $m$ 阶行列式按 $A$、$B$ 的 $m$ 阶子式配对的求和公式。

    **已知**：行列式的多重线性与交错性（[行列式的定义与性质](axler-determinant-definition.md)）；定理 3.2。

    **第一步**：当 $m>n$ 时，在 $A$ 的右边补 $m-n$ 个零列得到 $m$ 阶方阵 $\widetilde A$，在 $B$ 的下边补 $m-n$ 个零行得到 $m$ 阶方阵 $\widetilde B$，则 $\widetilde A\widetilde B=AB$，故 $\det(AB)=\det\widetilde A\det\widetilde B=0$。

    **第二步**：设 $m\le n$，$B$ 的第 $j$ 行为 $\boldsymbol\beta_j^{\mathrm T}$。$AB$ 的第 $r$ 行是 $\sum_{j=1}^n a_{rj}\boldsymbol\beta_j^{\mathrm T}$。把行列式按行展开为多重线性形式：

    $$\det(AB)=\sum_{1\le j_1,\dots,j_m\le n}a_{1j_1}\cdots a_{mj_m}\det(\boldsymbol\beta_{j_1},\dots,\boldsymbol\beta_{j_m}).$$

    当 $j_1,\dots,j_m$ 中有重复时行列式为零；去掉这些项后，把同一集合 $\{i_1<\dots<i_m\}$ 的所有排列归为一组，每一组给出 $\det A[\{1,\dots,m\},I]$ 乘以 $\det B[I,\{1,\dots,m\}]$，合并即得公式。

    **结论**：$m>n$ 时为 $0$，$m\le n$ 时公式成立。$\square$

当 $m=n$ 时，定理 4.1 退化为 $\det(AB)=\det A\det B$，这正是[行列式的定义与性质](axler-determinant-definition.md)中的乘性；因此 Binet–Cauchy 公式是方阵乘性到长方阵的推广。

!!! abstract "定理 4.2（Vandermonde 行列式）"
    设 $V_n=(x_i^{j-1})_{1\le i,j\le n}$，则 $\det V_n=\prod_{1\le i<j\le n}(x_j-x_i)$。

??? note "证明"
    **要证**：$n$ 阶 Vandermonde 行列式等于所有差 $x_j-x_i$（$i<j$）之积。

    **已知**：定理 3.1；行列式对列的初等变换规则。

    **第一步**：对 $n$ 归纳。$n=1$ 时 $\det V_1=1$。对 $n\ge2$，依次作列变换 $C_j\leftarrow C_j-x_1C_{j-1}$（$j=n,n-1,\dots,2$），第一行变为 $(1,0,\dots,0)$，第 $i$ 行（$i\ge2$）的第 $j$ 列变为 $x_i^{j-2}(x_i-x_1)$。

    **第二步**：按第一行展开，得

    $$\det V_n=\prod_{i=2}^n(x_i-x_1)\cdot\det(x_i^{j-2})_{2\le i\le n,\,2\le j\le n}.$$

    右端行列式是 $x_2,\dots,x_n$ 的 $n-1$ 阶 Vandermonde 行列式，由归纳假设等于 $\prod_{2\le i<j\le n}(x_j-x_i)$，乘上前面的因子即为结论。

    **结论**：$\det V_n=\prod_{1\le i<j\le n}(x_j-x_i)$。$\square$

!!! abstract "定理 4.3（Cauchy 行列式）"
    设 $C=(c_{ij})$ 为 $n$ 阶方阵，$c_{ij}=(s_i-t_j)^{-1}$，且所有 $s_i-t_j\ne0$。则

    $$\det C=\frac{\prod_{1\le i<j\le n}(s_j-s_i)(t_i-t_j)}{\prod_{i,j=1}^n(s_i-t_j)}.$$

??? note "证明"
    **要证**：Cauchy 行列式公式。

    **已知**：定理 4.2 的 Vandermonde 公式；$p(x)=\prod_{j=1}^n(x-t_j)$，$q_j(x)=p(x)/(x-t_j)$，故 $(s_i-t_j)^{-1}=q_j(s_i)/p(s_i)$。

    **第一步**：把 $C$ 写成 $\operatorname{diag}(p(s_i)^{-1})V(s)A$，其中 $V(s)=(s_i^{k-1})$，$A=(a_{kj})$ 是 $q_j(x)=\sum_k a_{kj}x^{k-1}$ 的系数矩阵；由 $V(t)A=\operatorname{diag}(q_j(t_j))$ 得 $A=V(t)^{-1}\operatorname{diag}(q_j(t_j))$。

    **第二步**：取行列式，用定理 4.2 与 $\prod_j q_j(t_j)=\prod_{i<k}(t_i-t_k)(t_k-t_i)$ 化简，即得公式；插值解释见[多项式与代数基础](polynomials-basics.md)。

    **结论**：Cauchy 行列式公式成立。$\square$

## 5. 伴随矩阵与逆矩阵

按一行展开提供了“用余子式表示行列式”的工具；把所有余子式按转置的位置排成矩阵，就把行列式与逆矩阵联系起来。

!!! abstract "定义 5.1（伴随矩阵）"
    设 $A=(a_{ij})$ 为 $n$ 阶方阵，$C_{ij}$ 为 $a_{ij}$ 的代数余子式。称

    $$A^*=\begin{pmatrix}C_{11}&C_{21}&\cdots&C_{n1}\\C_{12}&C_{22}&\cdots&C_{n2}\\\vdots&\vdots&&\vdots\\C_{1n}&C_{2n}&\cdots&C_{nn}\end{pmatrix}$$

    为 $A$ 的**伴随矩阵**。

!!! abstract "定理 5.1（伴随矩阵与行列式）"
    对任意 $n$ 阶方阵 $A$，有 $AA^*=A^*A=(\det A)I_n$。

??? note "证明"
    **要证**：$A$ 与其伴随矩阵的乘积等于 $\det A$ 乘单位矩阵。

    **已知**：定理 3.1 的按行、按列展开公式；两行相同（或两列相同）的行列式为零。

    **第一步**：计算 $(AA^*)_{ij}=\sum_{k=1}^n a_{ik}C_{jk}$。当 $i=j$ 时，由定理 3.1 按第 $i$ 行展开，它等于 $\det A$。当 $i\ne j$ 时，把 $A$ 的第 $j$ 行换成第 $i$ 行得到矩阵 $\widetilde A$；$\widetilde A$ 的两行相同，故 $\det\widetilde A=0$，而按 $\widetilde A$ 的第 $j$ 行展开恰好得到 $\sum_k a_{ik}C_{jk}$，故该和为 $0$。

    **第二步**：$(A^*A)_{ij}=\sum_k C_{ki}a_{kj}$。当 $i=j$ 时同样由按列展开得 $\det A$；当 $i\ne j$ 时，把 $A$ 的第 $i$ 列换成第 $j$ 列，所得矩阵两列相同，行列式为零，按第 $i$ 列展开即为该和。

    **结论**：$AA^*=A^*A=(\det A)I_n$。$\square$

!!! abstract "定理 5.2（逆矩阵公式）"
    方阵 $A$ 可逆当且仅当 $\det A\ne0$；此时 $A^{-1}=\frac1{\det A}A^*$，且 $\det(A^{-1})=(\det A)^{-1}$。

??? note "证明"
    **要证**：$A$ 可逆的充要条件是行列式非零，且逆矩阵由伴随矩阵给出。

    **已知**：定理 5.1；行列式的乘性 $\det(AB)=\det A\det B$；定义 2.2。

    **第一步**：若 $\det A\ne0$，则由定理 5.1，$A\big(\frac1{\det A}A^*\big)=I_n$，同理 $\big(\frac1{\det A}A^*\big)A=I_n$，故 $A$ 可逆且 $A^{-1}=\frac1{\det A}A^*$。

    **第二步**：若 $A$ 可逆、逆为 $B$，则 $\det A\det B=\det(AB)=\det I_n=1$，故 $\det A\ne0$，且 $\det(A^{-1})=(\det A)^{-1}$。

    **结论**：可逆性与行列式非零等价，逆矩阵公式成立。$\square$

由此，$n$ 元线性方程组的 Cramer 法则也可由 $A^{-1}=\Delta^{-1}A^*$ 直接推出，详见[线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)的定理 4.3。

## 6. 分块行列式、Schur 补与迹

分块矩阵的逆矩阵不能简单地把各块的逆拼起来，但用分块初等矩阵（即对整块作行变换）可以把一个块化成零，代价正好是 Schur 补。矩阵的迹则是另一条在分块与乘积中保持简单的性质。

!!! abstract "定义 6.1（矩阵的迹）"
    设 $A=(a_{ij})$ 为 $n$ 阶方阵，称 $\operatorname{tr}A=\sum_{i=1}^n a_{ii}$ 为 $A$ 的**迹**。

!!! abstract "定理 6.1（分块三角矩阵的行列式）"
    设 $A\in\mathbb F^{k\times k}$、$D\in\mathbb F^{l\times l}$、$B\in\mathbb F^{k\times l}$，则

    $$\det\begin{pmatrix}A&B\\O&D\end{pmatrix}=\det A\det D.$$

??? note "证明"
    **要证**：分块三角矩阵的行列式等于对角块行列式之积。

    **已知**：定理 3.2 的 Laplace 展开；行列式中有零行或零列的矩阵行列式为零。

    **第一步**：对 $M=\begin{pmatrix}A&B\\O&D\end{pmatrix}$ 按前 $k$ 行作 Laplace 展开，取列集 $J\subseteq\{1,\dots,k+l\}$、$|J|=k$，得 $\det M=\sum_J(-1)^{\sum_{i=1}^k i+\sum_{j\in J}j}\det M[\{1,\dots,k\},J]\det M[\{k+1,\dots,k+l\},J^c]$。

    **第二步**：若 $J$ 不等于 $\{1,\dots,k\}$，则 $J^c$ 含有某个属于 $\{1,\dots,k\}$ 的列；此时 $M[\{k+1,\dots,k+l\},J^c]$ 的该列全为零，故对应行列式为零。只剩 $J=\{1,\dots,k\}$，符号为 $1$，两个子式分别是 $\det A$ 与 $\det D$。

    **结论**：$\det M=\det A\det D$。$\square$

!!! abstract "定理 6.2（Schur 补与分块求逆）"
    设 $M=\begin{pmatrix}A&B\\C&D\end{pmatrix}$，其中 $A$ 为 $k$ 阶可逆方阵，令 $S=D-CA^{-1}B$。则

    $$M=\begin{pmatrix}I_k&O\\CA^{-1}&I_l\end{pmatrix}\begin{pmatrix}A&O\\O&S\end{pmatrix}\begin{pmatrix}I_k&A^{-1}B\\O&I_l\end{pmatrix},$$

    从而 $\det M=\det A\det S$，且 $M$ 可逆当且仅当 $S$ 可逆；此时

    $$M^{-1}=\begin{pmatrix}I_k&-A^{-1}B\\O&I_l\end{pmatrix}\begin{pmatrix}A^{-1}&O\\O&S^{-1}\end{pmatrix}\begin{pmatrix}I_k&O\\-CA^{-1}&I_l\end{pmatrix}.$$

??? note "证明"
    **要证**：分块分解式、行列式公式、可逆性判据与逆矩阵公式。

    **已知**：分块矩阵乘法（定义 1.2）；定理 6.1；由 $M$ 为可逆方阵当且仅当 $\det M\ne0$。

    **第一步**：直接相乘，得三个分块矩阵的乘积恰为 $M$；两个外侧矩阵都是对角块为单位矩阵的三角矩阵，其行列式为 $1$。

    **第二步**：由定理 6.1，$\det M=\det\begin{pmatrix}A&O\\O&S\end{pmatrix}=\det A\det S$，故 $M$ 可逆当且仅当 $\det S\ne0$，即 $S$ 可逆。当 $S$ 可逆时，逐个取逆并反序相乘（三角矩阵的逆只需把非对角块变号），即得 $M^{-1}$ 的公式。

    **结论**：Schur 补公式与分块求逆公式成立。$\square$

!!! abstract "定理 6.3（迹的性质）"
    对同阶方阵 $A,B$ 与 $\lambda\in\mathbb F$，有 $\operatorname{tr}(A+B)=\operatorname{tr}A+\operatorname{tr}B$，$\operatorname{tr}(\lambda A)=\lambda\operatorname{tr}A$，$\operatorname{tr}(AB)=\operatorname{tr}(BA)$，$\operatorname{tr}(A^{\mathrm T})=\operatorname{tr}A$。

??? note "证明"
    **要证**：迹的线性性、乘积交换性与转置不变性。

    **已知**：定义 6.1 与定义 1.1。

    **第一步**：线性性由对角元的线性性直接得到；$\operatorname{tr}(A^{\mathrm T})=\sum_i a_{ii}=\operatorname{tr}A$。

    **第二步**：$\operatorname{tr}(AB)=\sum_i(AB)_{ii}=\sum_i\sum_k a_{ik}b_{ki}=\sum_k\sum_i b_{ki}a_{ik}=\sum_k(BA)_{kk}=\operatorname{tr}(BA)$。

    **结论**：四条性质成立。$\square$

## 例题

!!! example "例 1.1"
    计算 $A=\begin{pmatrix}1&2&0&0\\3&1&2&0\\0&3&1&2\\0&0&3&1\end{pmatrix}$ 的行列式。

??? note "解答"
    第一列只有前两个元素非零，按第一列展开得 $\det A=1\cdot C_{11}+3\cdot C_{21}$。

    删去第 $1$ 行第 $1$ 列得 $M_{11}=\begin{vmatrix}1&2&0\\3&1&2\\0&3&1\end{vmatrix}=1(1-6)-2(3-0)=-11$，故 $C_{11}=-11$。删去第 $2$ 行第 $1$ 列得 $M_{21}=\begin{vmatrix}2&0&0\\3&1&2\\0&3&1\end{vmatrix}=2(1-6)=-10$，故 $C_{21}=-M_{21}=10$。于是 $\det A=1\cdot(-11)+3\cdot10=19$。

!!! example "例 1.2"
    设 $A=\begin{pmatrix}1&2&0\\0&1&1\end{pmatrix}$，$B=\begin{pmatrix}1&0\\2&1\\0&1\end{pmatrix}$。直接计算 $\det(AB)$，并用 Binet–Cauchy 公式验证。

??? note "解答"
    先算 $AB=\begin{pmatrix}5&2\\2&2\end{pmatrix}$，故 $\det(AB)=10-4=6$。另一方面，列对 $\{1,2\},\{1,3\},\{2,3\}$ 对应的 $A$ 的 $2$ 阶子式分别为 $1,1,2$，$B$ 的相应行子式也分别为 $1,1,2$，故三项之和为 $1\cdot1+1\cdot1+2\cdot2=6$，与直接计算一致。

!!! example "例 1.3"
    用伴随矩阵求 $A=\begin{pmatrix}2&1&0\\1&2&1\\0&1&2\end{pmatrix}$ 的逆矩阵。

??? note "解答"
    按第一行展开得 $\det A=2(4-1)-1(2-0)=4$。各代数余子式为 $C_{11}=3$、$C_{12}=-2$、$C_{13}=1$、$C_{21}=-2$、$C_{22}=4$、$C_{23}=-2$、$C_{31}=1$、$C_{32}=-2$、$C_{33}=3$。于是

    $$A^*=\begin{pmatrix}3&-2&1\\-2&4&-2\\1&-2&3\end{pmatrix},\qquad A^{-1}=\frac14\begin{pmatrix}3&-2&1\\-2&4&-2\\1&-2&3\end{pmatrix}.$$

## 习题

1. 计算 $\det\begin{pmatrix}2&1&0&0\\1&2&1&0\\0&1&2&1\\0&0&1&2\end{pmatrix}$。
2. 设 $A$ 为 $2\times3$ 实矩阵，用 Binet–Cauchy 公式证明 $\det(AA^{\mathrm T})=\sum_{1\le i<j\le3}(a_{1i}a_{2j}-a_{1j}a_{2i})^2\ge0$。
3. 设 $A\in\mathbb F^{m\times n}$、$B\in\mathbb F^{n\times m}$，用分块行列式与 Schur 补证明 $\det(I_m+AB)=\det(I_n+BA)$。

??? note "习题答案"
    1. 按第一行展开：$2\det\begin{pmatrix}2&1&0\\1&2&1\\0&1&2\end{pmatrix}-\det\begin{pmatrix}1&1&0\\0&2&1\\0&1&2\end{pmatrix}$。第一个三阶行列式为 $2(4-1)-1(2-0)=4$，第二个为 $1(4-1)=3$，故原行列式为 $2\cdot4-3=5$。
    2. 由 Binet–Cauchy 公式，$\det(AA^{\mathrm T})$ 等于 $A$ 的 $2$ 阶子式与 $(A^{\mathrm T})$ 的 $2$ 阶子式的配对和；而 $(A^{\mathrm T})$ 的相应 $2$ 阶子式就是 $A$ 的该 $2$ 阶子式，故 $\det(AA^{\mathrm T})=\sum_{1\le i<j\le3}\det A[\{1,2\},\{i,j\}]^2$，即所给平方和，显然不小于 $0$。
    3. 考虑分块矩阵 $H=\begin{pmatrix}I_m&A\\-B&I_n\end{pmatrix}$。对 $H$ 用定理 6.2（取左上块 $I_m$）得 $\det H=\det(I_n+BA)$；对 $H$ 转置后用同样公式（或取右下块 $I_n$）得 $\det H=\det(I_m+AB)$。两者相等。

## 相关页面

- [行列式的定义与性质](axler-determinant-definition.md)
- [线性映射与矩阵](axler-linear-maps.md)
- [线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md)
- [高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)
