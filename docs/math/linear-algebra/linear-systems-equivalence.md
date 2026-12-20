# 线性方程组、消元与矩阵的相抵

本页回答三个问题：线性方程组何时有解、有解时解集是什么形状、如何用统一的计算框架求出它们。做法是把方程组压缩成增广矩阵，用初等变换把矩阵化成最简单的相抵标准形 $\operatorname{diag}(I_r,O)$；标准形中的 $r$ 就是矩阵的秩，它同时控制可解性、解的自由度以及矩阵乘法的许多不等式。最后把同一套消元思想搬到整数矩阵上，得到 Smith 标准形。

!!! tip "前置与后续"
    前置：[矩阵运算与行列式计算](matrix-operations-determinants.md)（矩阵乘法、初等矩阵、行列式与逆矩阵）、[线性映射与矩阵](axler-linear-maps.md)（核、像与秩–零化度定理）。后续：数值实现与误差分析见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)；整数矩阵的主理想整环版本见[模与代数结构](roman-modules.md)。

## 1. 消元法与行阶梯形

消元法的直觉是：每次用一个方程消掉其余方程中的同一个未知数，未知数个数逐次减少，最后只剩回代。关键观察是，这些操作只涉及方程之间的线性组合，因此只记录系数就能完成全部计算，而且不会改变方程组的解集。

!!! abstract "定义 1.1（增广矩阵与初等变换）"
    设 $A=(a_{ij})\in\mathbb{F}^{m\times n}$，$\boldsymbol{x}=(x_1,\dots,x_n)^{\mathrm T}$，$\boldsymbol{\beta}=(b_1,\dots,b_m)^{\mathrm T}$。方程组 $A\boldsymbol{x}=\boldsymbol{\beta}$ 称为 $m$ 个方程 $n$ 个未知数的线性方程组，$A$ 称为**系数矩阵**，$(A\ \ \boldsymbol{\beta})$ 称为**增广矩阵**。方程组的以下三种操作称为**初等变换**：(1) 交换两个方程；(2) 把某个方程乘以非零数 $\lambda$；(3) 把某个方程的 $\lambda$ 倍加到另一个方程上。

!!! abstract "定理 1.1（消元与阶梯形）"
    任一线性方程组可通过有限次初等变换化为阶梯形：存在 $0\le r\le\min\{m,n\}$ 与 $1\le p_1<\dots<p_r\le n$，使方程组形如

    $$a_{1p_1}'x_{p_1}+\dots+a_{1n}'x_n=b_1',\quad\dots,\quad a_{rp_r}'x_{p_r}+\dots+a_{rn}'x_n=b_r',\quad 0=b_{r+1}',\quad\dots,\quad 0=b_m',$$

    其中 $a_{1p_1}'\cdots a_{rp_r}'\ne0$。原方程组有解当且仅当 $b_{r+1}'=\dots=b_m'=0$；有解时，唯一解当且仅当 $r=n$，否则解依赖 $n-r$ 个自由参数。

??? note "证明"
    **要证**：任一方程组都能化为所述阶梯形，并且有解、唯一解的判据成立。

    **已知**：定义 1.1 中的三类初等变换；初等变换是可逆操作，因而把每个方程替换为若干个方程的线性组合时，解集不变。

    **第一步**：对 $m$ 归纳。若所有 $a_{ij}=0$，令 $r=0$，结论已成立。否则取最小的列下标 $p$ 使某个 $a_{ip}\ne0$，交换第 $i$ 个与第 $1$ 个方程，再用第 $3$ 类变换消去其余方程中 $x_p$ 的系数。对剩下的 $m-1$ 个含 $x_{p+1},\dots,x_n$ 的方程应用归纳假设，添上第一个方程即得阶梯形。

    **第二步**：末 $m-r$ 个方程是 $0=b_i'$。它们有解的条件正好是 $b_{r+1}'=\dots=b_m'=0$；此时前 $r$ 个方程依次解出 $x_{p_1},\dots,x_{p_r}$，其余 $n-r$ 个变量自由取值。若 $r=n$ 则没有自由变量，解唯一；若 $r<n$ 则至少有一个自由变量，解不唯一。

    **结论**：阶梯形存在，有解和唯一解的判据成立。$\square$

## 2. 相抵标准形

阶梯形只用了行变换。若允许同时做列变换，就能把非零元集中到左上角，得到更简单的相抵标准形；这正是研究矩阵分类的起点。

!!! abstract "定义 2.1（初等矩阵与相抵）"
    对单位矩阵作一次初等行变换所得的矩阵称为**初等矩阵**：$S_{ij}$ 交换第 $i,j$ 行，$D_i(\lambda)$ 把第 $i$ 行乘以非零数 $\lambda$，$T_{ij}(\lambda)$ 把第 $j$ 行的 $\lambda$ 倍加到第 $i$ 行（$i\ne j$）。左乘初等矩阵实现相应的行变换，右乘实现相应的列变换。设 $A,B\in\mathbb{F}^{m\times n}$，若存在可逆矩阵 $P\in\mathbb{F}^{m\times m}$、$Q\in\mathbb{F}^{n\times n}$ 使 $PAQ=B$，则称 $A$ 与 $B$ **相抵**。

!!! abstract "定理 2.1（相抵标准形的存在性）"
    对任意 $A\in\mathbb{F}^{m\times n}$，存在可逆矩阵 $P,Q$ 和非负整数 $r\le\min\{m,n\}$，使

    $$PAQ=\begin{pmatrix}I_r&O\\O&O\end{pmatrix}.$$

??? note "证明"
    **要证**：任意 $m\times n$ 矩阵都相抵于左上角为单位矩阵、其余为零的标准形。

    **已知**：定义 2.1；初等矩阵可逆，且其逆仍是初等矩阵（$S_{ij}^{-1}=S_{ij}$，$D_i(\lambda)^{-1}=D_i(\lambda^{-1})$，$T_{ij}(\lambda)^{-1}=T_{ij}(-\lambda)$）。

    **第一步**：若 $A=O$，取 $r=0$ 即可。否则取 $a_{pq}\ne0$，交换第 $1$ 行与第 $p$ 行、第 $1$ 列与第 $q$ 列，再把第 $1$ 行乘以 $a_{pq}^{-1}$，于是左上角变为 $1$。

    **第二步**：用第 $1$ 行的倍数消去第一列其余元素，再用第 $1$ 列的倍数消去第一行其余元素，矩阵化为 $\operatorname{diag}(1,B)$。对 $B$ 重复上述步骤，直到右下块为零，得到 $\operatorname{diag}(I_r,O)$。

    **结论**：每一步都是左乘或右乘初等矩阵，乘积累积为可逆的 $P,Q$，故标准形存在。$\square$

## 3. 矩阵的秩

标准形中的 $r$ 是否依赖变换的选择？下面先用子式给出秩的定义，再证明它与标准形的 $r$ 一致，并证明行秩等于列秩。

!!! abstract "定义 3.1（秩、行秩与列秩）"
    矩阵 $A$ 的**秩** $\operatorname{rank}A$ 定义为 $A$ 的所有非零子式的最高阶数；若所有子式为零，规定秩为 $0$。矩阵 $A$ 的行向量组的秩称为**行秩**，列向量组的秩称为**列秩**。

!!! abstract "定理 3.1（秩的等价刻画）"
    设 $A\in\mathbb{F}^{m\times n}$。则：(1) $A$ 相抵于 $\operatorname{diag}(I_r,O)$ 时 $\operatorname{rank}A=r$；(2) $\operatorname{rank}A=\operatorname{rank}A^{\mathrm T}$；(3) 行秩 $=$ 列秩 $=\operatorname{rank}A$。

??? note "证明"
    **要证**：标准形中的 $r$、非零子式的最高阶数、行秩、列秩四者相等。

    **已知**：定理 2.1；[矩阵运算与行列式计算](matrix-operations-determinants.md)的 Binet–Cauchy 公式；初等矩阵可逆。

    **第一步**：设 $A=P\operatorname{diag}(I_r,O)Q$。标准形有一个非零的 $r$ 阶子式（左上角），且所有 $k>r$ 阶子式为零。由 Binet–Cauchy 公式，$A$ 的任一 $k$ 阶子式是 $P$、$\operatorname{diag}(I_r,O)$、$Q$ 的 $k$ 阶子式乘积之和；而 $\operatorname{diag}(I_r,O)$ 的 $k$ 阶子式在 $k>r$ 时全为零，故 $A$ 的 $k$ 阶子式也全为零。$A$ 的 $r$ 阶子式不全为零，于是 $\operatorname{rank}A=r$，这也说明 $r$ 与变换的选择无关。

    **第二步**：左乘可逆矩阵把行向量组换成等价的行向量组，不改变行秩；右乘可逆矩阵把列向量组换成等价的列向量组，不改变列秩。标准形 $\operatorname{diag}(I_r,O)$ 的行秩和列秩都等于 $r$，故 $A$ 的行秩与列秩都等于 $r$。

    **第三步**：子式转置后阶数不变、行列式不变，故 $\operatorname{rank}A^{\mathrm T}=\operatorname{rank}A$。

    **结论**：四个量相等。$\square$

!!! abstract "定理 3.2（秩的不等式）"
    设 $A,B$ 可相乘。则 $\operatorname{rank}(AB)\le\min\{\operatorname{rank}A,\operatorname{rank}B\}$，$\operatorname{rank}(A+B)\le\operatorname{rank}A+\operatorname{rank}B$。

??? note "证明"
    **要证**：乘积的秩不超过任一因子的秩，和的秩不超过秩之和。

    **已知**：定理 3.1；Binet–Cauchy 公式；行秩和列秩的定义。

    **第一步**：设 $\operatorname{rank}A=r$。由 Binet–Cauchy 公式，$AB$ 任一 $r+1$ 阶子式是 $A$ 与 $B$ 的 $r+1$ 阶子式乘积之和，而 $A$ 的 $r+1$ 阶子式全为零，故 $AB$ 的 $r+1$ 阶子式全为零，$\operatorname{rank}(AB)\le r$。对 $B$ 的秩 $s$ 同理，$\operatorname{rank}(AB)\le s$。

    **第二步**：$A+B$ 的每个列向量都是 $A$ 的列向量与 $B$ 的列向量的线性组合，故 $A+B$ 的列空间包含于 $A$ 的列空间与 $B$ 的列空间之和，其维数不超过 $\operatorname{rank}A+\operatorname{rank}B$。由列秩等于秩，得 $\operatorname{rank}(A+B)\le\operatorname{rank}A+\operatorname{rank}B$。

    **结论**：两条不等式成立。$\square$

## 4. 解的结构

有了秩的语言，方程组的解集可以用齐次方程组和特解描述。齐次方程组的解集是 $\mathbb F^n$ 的子空间，其维数就是自由变量的个数。

!!! abstract "定义 4.1（基础解系）"
    齐次方程组 $A\boldsymbol{x}=\boldsymbol0$ 的解集称为**解空间**；解空间的一组基称为该方程组的一个**基础解系**。

!!! abstract "定理 4.1（齐次方程组的通解）"
    设 $\operatorname{rank}A=r$。齐次方程组 $A\boldsymbol x=\boldsymbol0$ 的解空间维数为 $n-r$；取基础解系 $\boldsymbol\alpha_1,\dots,\boldsymbol\alpha_{n-r}$，则通解为 $\boldsymbol x=c_1\boldsymbol\alpha_1+\dots+c_{n-r}\boldsymbol\alpha_{n-r}$。当 $r=n$ 时只有零解。

??? note "证明"
    **要证**：齐次解空间的维数是 $n-r$，且任一解可由 $n-r$ 个线性无关的解线性表示。

    **已知**：定理 2.1 与定理 3.1；初等变换不改变解集。

    **第一步**：取可逆 $P,Q$ 使 $PAQ=\operatorname{diag}(I_r,O)$，令 $\boldsymbol y=Q^{-1}\boldsymbol x$。则 $A\boldsymbol x=\boldsymbol0$ 等价于 $\operatorname{diag}(I_r,O)\boldsymbol y=\boldsymbol0$，即 $y_1=\dots=y_r=0$，而 $y_{r+1},\dots,y_n$ 任意。

    **第二步**：令 $y_{r+i}$ 依次取 $1$、其余自由变量取 $0$，得到 $\boldsymbol y^{(i)}=\boldsymbol e_{r+i}$，对应 $\boldsymbol\alpha_i=Q^{-1}\boldsymbol e_{r+i}$。这 $n-r$ 个向量线性无关，且任一解 $\boldsymbol x=Q^{-1}\boldsymbol y$ 都是它们的线性组合。

    **结论**：解空间维数为 $n-r$，$\boldsymbol\alpha_1,\dots,\boldsymbol\alpha_{n-r}$ 是基础解系。$\square$

!!! abstract "定理 4.2（非齐次方程组的相容性与通解）"
    设 $A\in\mathbb F^{m\times n}$，$\boldsymbol\beta\in\mathbb F^m$。则 $A\boldsymbol x=\boldsymbol\beta$ 有解当且仅当 $\operatorname{rank}(A\ \ \boldsymbol\beta)=\operatorname{rank}A$。有解时，若 $\boldsymbol x_0$ 是一个特解，则通解为 $\boldsymbol x=\boldsymbol x_0+\boldsymbol y$，其中 $\boldsymbol y$ 遍历 $A\boldsymbol y=\boldsymbol0$ 的解集。

??? note "证明"
    **要证**：有解判据，以及非齐次通解等于特解加齐次通解。

    **已知**：定理 3.1、定理 4.1；解的定义。

    **第一步**：若 $A\boldsymbol x_0=\boldsymbol\beta$，则 $\boldsymbol\beta$ 是 $A$ 的列向量以 $\boldsymbol x_0$ 的分量为系数的线性组合，故它属于 $A$ 的列空间；添加一列不增加列空间的维数，故 $\operatorname{rank}(A\ \ \boldsymbol\beta)=\operatorname{rank}A$。反之，由列空间维数相同，$\boldsymbol\beta$ 是 $A$ 的列向量的线性组合，其系数即为一解。

    **第二步**：设 $A\boldsymbol x_0=\boldsymbol\beta$。若 $A\boldsymbol x=\boldsymbol\beta$，则 $A(\boldsymbol x-\boldsymbol x_0)=\boldsymbol0$，故 $\boldsymbol x-\boldsymbol x_0$ 是齐次解；反之，若 $A\boldsymbol y=\boldsymbol0$，则 $A(\boldsymbol x_0+\boldsymbol y)=\boldsymbol\beta$。

    **结论**：有解判据与通解公式成立。$\square$

!!! abstract "定理 4.3（Cramer 法则）"
    设 $A$ 为 $n$ 阶方阵且 $\Delta=\det A\ne0$。则方程组 $A\boldsymbol x=\boldsymbol\beta$ 有唯一解，且

    $$x_j=\frac{\Delta_j}{\Delta},\quad j=1,\dots,n,$$

    其中 $\Delta_j$ 是把 $A$ 的第 $j$ 列换成 $\boldsymbol\beta$ 所得的方阵的行列式。

??? note "证明"
    **要证**：解的第 $j$ 个分量等于 $\Delta_j/\Delta$。

    **已知**：$\Delta\ne0$ 时 $A$ 可逆；[矩阵运算与行列式计算](matrix-operations-determinants.md)的伴随矩阵公式与按列展开公式。

    **第一步**：由 $A\boldsymbol x=\boldsymbol\beta$ 得 $\boldsymbol x=A^{-1}\boldsymbol\beta=\Delta^{-1}A^*\boldsymbol\beta$，其中 $A^*$ 是 $A$ 的伴随矩阵（$A^*=(C_{ji})$，$C_{ij}$ 是 $a_{ij}$ 的代数余子式，记号见[矩阵运算与行列式计算](matrix-operations-determinants.md)的定义 5.1），故 $x_j=\Delta^{-1}\sum_i b_i C_{ij}$。

    **第二步**：把行列式 $\Delta_j$ 按第 $j$ 列展开，得 $\Delta_j=\sum_i b_i C_{ij}$，与第一步比较即得。

    **结论**：$x_j=\Delta_j/\Delta$。$\square$

## 5. 相抵标准形的应用

相抵标准形把线性映射的矩阵化简到只剩一个秩；同一个框架也给出求逆矩阵的行变换算法与矩阵的满秩分解。

!!! abstract "定理 5.1（线性映射矩阵的化简与满秩分解）"
    设 $T:\mathbb F^n\to\mathbb F^m$ 的矩阵为 $A$，$r=\operatorname{rank}A$。则存在 $\mathbb F^n$ 与 $\mathbb F^m$ 的基，使 $T$ 的矩阵为 $\operatorname{diag}(I_r,O)$。等价地，存在 $B\in\mathbb F^{m\times r}$ 与 $C\in\mathbb F^{r\times n}$，使 $A=BC$，其中 $B$ 列满秩、$C$ 行满秩。

??? note "证明"
    **要证**：线性映射的矩阵可经基变换化为标准形，且矩阵可分解为列满秩与行满秩矩阵之积。

    **已知**：定理 2.1 与定理 3.1；线性映射的矩阵随基变换的规则（见[线性映射与矩阵](axler-linear-maps.md)）。

    **第一步**：由定理 2.1，取可逆 $P,Q$ 使 $P^{-1}AQ=\operatorname{diag}(I_r,O)$（把定理 2.1 中的 $P,Q$ 分别换成 $P^{-1},Q^{-1}$ 即可）。以 $Q$ 的列向量为定义域的基、以 $P$ 的列向量为余定义域的基，则 $T$ 在这两组基下的矩阵为 $P^{-1}AQ=\operatorname{diag}(I_r,O)$。

    **第二步**：由 $P^{-1}AQ=\operatorname{diag}(I_r,O)$ 得 $A=P\operatorname{diag}(I_r,O)Q^{-1}$。把 $P$ 按前 $r$ 列分块为 $(P_1\ \ P_2)$，把 $Q^{-1}$ 按前 $r$ 行分块为 $\binom{R_1}{R_2}$，则 $A=P_1R_1$。由 $\operatorname{rank}A=r$，$P_1$ 的 $r$ 列线性无关（列满秩），$R_1$ 的 $r$ 行线性无关（行满秩）。

    **结论**：标准形与满秩分解都存在。$\square$

## 6. 整数矩阵的 Smith 标准形

在整数矩阵上，可逆矩阵必须要求逆矩阵也是整数矩阵，于是相抵标准形会失去任意非零倍数的自由度，留下真正的不变量。

!!! abstract "定义 6.1（整数模方阵与 Smith 标准形）"
    设 $P\in\mathbb Z^{n\times n}$。若 $P$ 可逆且 $P^{-1}\in\mathbb Z^{n\times n}$，则称 $P$ 为整数**模方阵**（幺模矩阵）。设 $A,B\in\mathbb Z^{m\times n}$，若存在整数模方阵 $P,Q$ 使 $PAQ=B$，则称 $A$ 与 $B$ **模相抵**。若 $A$ 模相抵于 $\operatorname{diag}(d_1,\dots,d_r,0)$，其中 $d_i$ 为正整数且 $d_i\mid d_{i+1}$，则称其为 $A$ 的 **Smith 标准形**。

!!! abstract "定理 6.1（Smith 标准形的存在性）"
    任意整数矩阵 $A\in\mathbb Z^{m\times n}$ 都存在 Smith 标准形；其中 $r=\operatorname{rank}A$，且 $d_1,\dots,d_r$ 由 $A$ 唯一确定。

??? note "证明"
    **要证**：经整数初等变换可把 $A$ 化为 $\operatorname{diag}(d_1,\dots,d_r,0)$ 且 $d_i\mid d_{i+1}$，并且这些 $d_i$ 唯一。

    **已知**：整数矩阵的初等变换包括交换两行（列）、把一行（列）乘以 $-1$、把一行（列）的整数倍加到另一行（列），它们对应左乘或右乘整数模方阵；定理 3.1 的秩不变性；Binet–Cauchy 公式。

    **第一步**：对 $m+n$ 归纳。若 $A=O$，取 $r=0$ 即可。否则用行列交换把绝对值最小的非零元移到左上角，记为 $a$。用带余除法以 $a$ 除第一列其余元素，再用初等变换把它们消去；对第一行同理。若某元素不被 $a$ 整除，则用辗转相除法把它与 $a$ 的最大公约数放到左上角，其绝对值严格小于 $a$，与 $a$ 的选取矛盾。

    **第二步**：于是 $a$ 整除第一行与第一列的所有元素，用初等变换把第一行、第一列其余元素化为零，矩阵化为 $\operatorname{diag}(a,B)$。对 $B$ 用归纳假设化为 $\operatorname{diag}(d_2,\dots,d_r,0)$。若 $a\nmid d_2$，对 $\operatorname{diag}(a,d_2)$ 使用第一步中的方法可把 $\gcd(a,d_2)$ 换到左上角，继续降值直到整除；对 $B$ 的所有对角元重复，得到 $d_1\mid d_2\mid\dots\mid d_r$。

    **第三步**：唯一性：$d_1\cdots d_k$ 等于 $A$ 的所有 $k$ 阶子式的最大公约数。事实上，模方阵及其逆都是整数矩阵，由 Binet–Cauchy 公式，$PAQ$ 的每个 $k$ 阶子式都是 $A$ 的若干 $k$ 阶子式的整数线性组合；反过来用 $P^{-1},Q^{-1}$ 也得 $A$ 的每个 $k$ 阶子式是 $PAQ$ 的若干 $k$ 阶子式的整数线性组合。因此 $A$ 与 $PAQ$ 的所有 $k$ 阶子式的最大公约数相同。而 $\operatorname{diag}(d_1,\dots,d_r,0)$ 的 $k$ 阶子式的最大公约数正是 $d_1\cdots d_k$（$k\le r$）。于是 $d_1\cdots d_k$ 由 $A$ 唯一确定，逐项作商即得每个 $d_k$ 唯一。

    **结论**：Smith 标准形存在且唯一。$\square$

这一分解是主理想整环上有限生成模结构定理的矩阵版本：不变因子 $d_i$ 对应循环模的直和项。一般主理想整环上的模结构见[模与代数结构](roman-modules.md)，多项式矩阵的版本见[多项式与代数基础](polynomials-basics.md)。

## 例题

!!! example "例 1.1"
    用消元法求解线性方程组

    $$\begin{cases}x_1+x_2+x_3=6,\\2x_1-x_2+x_3=3,\\x_1+2x_2-x_3=2.\end{cases}$$

??? note "解答"
    对增广矩阵作行变换：

    $$\begin{pmatrix}1&1&1&6\\2&-1&1&3\\1&2&-1&2\end{pmatrix}\to\begin{pmatrix}1&1&1&6\\0&-3&-1&-9\\0&1&-2&-4\end{pmatrix}\to\begin{pmatrix}1&1&1&6\\0&1&-2&-4\\0&0&-7&-21\end{pmatrix}.$$

    最后一行给出 $x_3=3$，回代得 $x_2=2$，再代入第一式得 $x_1=1$。系数矩阵的秩与增广矩阵的秩都等于 $3$，由定理 4.2 解唯一。

!!! example "例 1.2"
    求齐次方程组 $x_1+x_2+x_3+x_4=0$，$x_1-x_2+x_3-x_4=0$ 的基础解系与通解。

??? note "解答"
    系数矩阵为

    $$A=\begin{pmatrix}1&1&1&1\\1&-1&1&-1\end{pmatrix}\to\begin{pmatrix}1&1&1&1\\0&-2&0&-2\end{pmatrix}\to\begin{pmatrix}1&0&1&0\\0&1&0&1\end{pmatrix}.$$

    故 $\operatorname{rank}A=2$，自由变量为 $x_3,x_4$，方程为 $x_1=-x_3$、$x_2=-x_4$。取 $(x_3,x_4)=(1,0)$ 与 $(0,1)$，得基础解系 $\boldsymbol\alpha_1=(-1,0,1,0)^{\mathrm T}$、$\boldsymbol\alpha_2=(0,-1,0,1)^{\mathrm T}$，通解为 $\boldsymbol x=c_1\boldsymbol\alpha_1+c_2\boldsymbol\alpha_2$。

!!! example "例 1.3"
    求 $A=\operatorname{diag}(12,15,20)$ 的 Smith 标准形。

??? note "解答"
    对角矩阵的 $k$ 阶子式就是 $k$ 个对角元的乘积。$1$ 阶子式的最大公约数为 $d_1=\gcd(12,15,20)=1$；$2$ 阶子式有 $12\cdot15=180$、$12\cdot20=240$、$15\cdot20=300$，最大公约数为 $d_1d_2=60$；$3$ 阶子式为 $\det A=3600$，故 $d_1d_2d_3=3600$。于是 $d_2=60$、$d_3=60$，Smith 标准形为 $\operatorname{diag}(1,60,60)$。

## 习题

1. 讨论 $\lambda$ 的取值，使方程组 $x_1+x_2+x_3=1$，$x_1+\lambda x_2+x_3=1$，$x_1+x_2+\lambda x_3=\lambda$ 有唯一解或无穷多解，并求全部解。
2. 求 $A=\begin{pmatrix}1&2&1&-1\\2&4&2&-2\\1&1&0&1\end{pmatrix}$ 的秩，并求齐次方程组 $A\boldsymbol x=\boldsymbol0$ 的基础解系。
3. 求整数矩阵 $\begin{pmatrix}2&4\\6&8\end{pmatrix}$ 的 Smith 标准形与不变因子。

??? note "习题答案"
    1. 增广矩阵为 $\begin{pmatrix}1&1&1&1\\1&\lambda&1&1\\1&1&\lambda&\lambda\end{pmatrix}$。第 $2$ 行减第 $1$ 行得 $(\lambda-1)x_2=0$，第 $3$ 行减第 $1$ 行得 $(\lambda-1)x_3=\lambda-1$。当 $\lambda\ne1$ 时 $x_2=0$、$x_3=1$、$x_1=0$，有唯一解 $(0,0,1)$；当 $\lambda=1$ 时矩阵只有第一行非零，通解为 $(1-s-t,s,t)$，$s,t\in\mathbb F$ 任意，有无穷多解。
    2. 第一行与第二行成比例，第三行与第一行不成比例，故 $\operatorname{rank}A=2$。方程 $x_1+2x_2+x_3-x_4=0$、$x_1+x_2+x_4=0$ 给出 $x_3=-x_2+2x_4$、$x_1=-x_2-x_4$。取 $(x_2,x_4)=(1,0)$ 与 $(0,1)$，得基础解系 $(-1,1,-1,0)^{\mathrm T}$、$(-1,0,2,1)^{\mathrm T}$。
    3. 所有元素的最大公约数为 $d_1=2$；行列式为 $2\cdot8-4\cdot6=-8$，故 $d_1d_2=8$，$d_2=4$。Smith 标准形为 $\operatorname{diag}(2,4)$，不变因子为 $2,4$。

## 相关页面

- [矩阵运算与行列式计算](matrix-operations-determinants.md)
- [线性映射与矩阵](axler-linear-maps.md)
- [模与代数结构](roman-modules.md)
- [多项式与代数基础](polynomials-basics.md)
- [高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)
