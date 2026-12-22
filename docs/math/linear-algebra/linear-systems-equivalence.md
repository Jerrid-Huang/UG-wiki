# 线性方程组、消元与矩阵的相抵

线性方程组要回答三个问题：何时有解、解集是什么形状、怎样求解。本页用初等行变换把增广矩阵化为行阶梯形，再允许列变换得到相抵标准形；其中 $r$ 就是矩阵的秩，控制可解性、解的自由度与秩的运算。最后把同一套消元移到整数矩阵上，得到 Smith 标准形。

!!! tip "前置与后续"
    前置：[矩阵运算与行列式计算](matrix-operations-determinants.md)、[线性映射与矩阵](axler-linear-maps.md)。后续：数值实现见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)。

## 1. 消元法与行阶梯形

消元法的直觉是每次用一个方程消掉其余方程中的同一个未知数，直到只剩回代。这些操作只涉及方程之间的线性组合，因此只记录系数就够了。

!!! abstract "定义 1.1（增广矩阵与初等变换）"
    设 $A=(a_{ij})\in\mathbb{F}^{m\times n}$，$\boldsymbol x=(x_1,\dots,x_n)^{\mathrm T}$，$\boldsymbol\beta=(b_1,\dots,b_m)^{\mathrm T}$。方程组 $A\boldsymbol x=\boldsymbol\beta$ 中 $A$ 称为**系数矩阵**，$(A\ \ \boldsymbol\beta)$ 称为**增广矩阵**。矩阵的以下三种操作称为**初等行变换**：(1) 交换两行；(2) 把某行乘以非零数 $\lambda$；(3) 把某行的 $\lambda$ 倍加到另一行。把「行」换成「列」得到**初等列变换**，两者合称**初等变换**。

!!! abstract "定理 1.1（消元与行阶梯形）"
    任一 $m\times n$ 线性方程组 $A\boldsymbol x=\boldsymbol\beta$ 可经有限次初等行变换化为行阶梯形：

    $$a'_{1p_1}x_{p_1}+\dots+a'_{1n}x_n=b'_1,\quad\dots,\quad a'_{rp_r}x_{p_r}+\dots+a'_{rn}x_n=b'_r,\quad 0=b'_{r+1},\quad\dots,\quad 0=b'_m,$$

    其中 $0\le r\le\min\{m,n\}$，$1\le p_1<\dots<p_r\le n$，$a'_{1p_1}\cdots a'_{rp_r}\ne0$。原方程组有解当且仅当 $b'_{r+1}=\dots=b'_m=0$；有解时，唯一解当且仅当 $r=n$，否则含 $n-r$ 个自由参数。

??? note "证明"
    **要证**：任一方程组可化为上述行阶梯形，且判据成立。

    **已知**：定义 1.1；初等行变换可逆，不改变解集。

    **第一步**：若所有系数为零，取 $r=0$；否则取最小列下标 $p$ 使某行第 $p$ 个系数非零，把该行换到第 $1$ 行并消去其余行中 $x_p$ 的系数；对剩余子矩阵重复，得行阶梯形。

    **第二步**：末 $m-r$ 行是 $0=b'_i$，故有解当且仅当 $b'_{r+1}=\dots=b'_m=0$；此时依次回代解出 $x_{p_r},\dots,x_{p_1}$，其余 $n-r$ 个变量任取，故 $r=n$ 时唯一，否则不唯一。

    **结论**：行阶梯形存在，判据成立。$\square$

## 2. 相抵标准形

允许列变换后，主元可移到左上角并消去其余非零元，得到只由非零元个数决定的标准形。

!!! abstract "定义 2.1（初等矩阵与相抵）"
    对单位矩阵作一次初等行变换所得的矩阵称为**初等矩阵**：$S_{ij}$ 交换第 $i,j$ 行，$D_i(\lambda)$ 把第 $i$ 行乘以非零数 $\lambda$，$T_{ij}(\lambda)$ 把第 $j$ 行的 $\lambda$ 倍加到第 $i$ 行（$i\ne j$）。左乘初等矩阵实现相应的行变换，右乘实现相应的列变换。设 $A,B\in\mathbb{F}^{m\times n}$，若存在可逆矩阵 $P\in\mathbb{F}^{m\times m}$、$Q\in\mathbb{F}^{n\times n}$ 使 $PAQ=B$，则称 $A$ 与 $B$ **相抵**（equivalent）。

!!! abstract "定理 2.1（相抵标准形的存在性）"
    对任意 $A\in\mathbb{F}^{m\times n}$，存在可逆矩阵 $P,Q$ 与非负整数 $r\le\min\{m,n\}$，使

    $$PAQ=\operatorname{diag}(I_r,O),$$

    其中 $I_r$ 为 $r$ 阶单位矩阵，$O$ 为零矩阵。

??? note "证明"
    **要证**：任意矩阵都相抵于左上角为单位矩阵、其余为零的标准形。

    **已知**：定义 2.1；初等矩阵可逆。

    **第一步**：若 $A=O$，取 $r=0$；否则取 $a_{pq}\ne0$，交换第 $1,p$ 行与第 $1,q$ 列把它移到 $(1,1)$，再把第 $1$ 行乘以 $a_{pq}^{-1}$，使左上角为 $1$。

    **第二步**：用第 $1$ 行消去第一列其余元素，再用第 $1$ 列消去第一行其余元素，得 $\operatorname{diag}(1,B)$；对 $B$ 重复，直到余块为零，得到 $\operatorname{diag}(I_r,O)$。

    **结论**：每步都是左乘或右乘初等矩阵，乘积给出可逆的 $P,Q$。$\square$

## 3. 矩阵的秩

行阶梯形的非零行数等于标准形中的 $r$；要判断 $r$ 是否依赖变换的选择，需要用子式定义秩。

!!! abstract "定义 3.1（秩、行秩与列秩）"
    设 $A\in\mathbb{F}^{m\times n}$。$A$ 的**秩**（rank）$\operatorname{rank}A$ 定义为 $A$ 的所有非零子式的最高阶数（全为零时规定为 $0$）。行向量组张成的子空间维数称为**行秩**，列向量组张成的子空间维数称为**列秩**；维数与张成见[向量空间与基](axler-vector-spaces.md)。

!!! abstract "定理 3.1（秩的等价刻画）"
    设 $A\in\mathbb{F}^{m\times n}$。则：
    (1) 若 $A$ 相抵于 $\operatorname{diag}(I_r,O)$，则 $\operatorname{rank}A=r$；
    (2) $\operatorname{rank}A=\operatorname{rank}A^{\mathrm T}$；
    (3) 行秩 $=$ 列秩 $=\operatorname{rank}A$。

??? note "证明"
    **要证**：标准形中的 $r$、非零子式的最高阶数、行秩与列秩四者相等。

    **已知**：定理 2.1；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 4.1。

    **第一步**：设 $PAQ=D=\operatorname{diag}(I_r,O)$。由 Binet–Cauchy 公式，$A$ 与 $D$ 的 $k$ 阶子式互为线性组合，故最高非零子式阶数相同；$D$ 的为 $r$，故 $\operatorname{rank}A=r$。

    **第二步**：左乘或右乘可逆矩阵都是可逆变换，不改变行秩与列秩；$D$ 的行秩与列秩均为 $r$，故 $A$ 的也为 $r$。

    **第三步**：转置不改变 $k$ 阶子式的值，故 $\operatorname{rank}A^{\mathrm T}=\operatorname{rank}A$。

    **结论**：四者相等。$\square$

!!! abstract "定理 3.2（秩的不等式）"
    设 $A\in\mathbb{F}^{m\times n}$、$B\in\mathbb{F}^{n\times p}$，则 $\operatorname{rank}(AB)\le\min\{\operatorname{rank}A,\operatorname{rank}B\}$；若 $A+B$ 有意义，则 $\operatorname{rank}(A+B)\le\operatorname{rank}A+\operatorname{rank}B$。

??? note "证明"
    **要证**：乘积的秩不超过任一因子的秩，和的秩不超过秩之和。

    **已知**：定理 3.1；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 4.1。

    **第一步**：设 $\operatorname{rank}A=r$。由 Binet–Cauchy 公式，$AB$ 的任一 $r+1$ 阶子式是 $A,B$ 的 $r+1$ 阶子式乘积之和，而 $A$ 的 $r+1$ 阶子式全为零，故 $\operatorname{rank}(AB)\le r$；同理 $\operatorname{rank}(AB)\le\operatorname{rank}B$。

    **第二步**：$A+B$ 的列空间含于 $A,B$ 的列空间之和，其维数不超过 $\operatorname{rank}A+\operatorname{rank}B$，由定理 3.1 得第二条。

    **结论**：两式成立。$\square$

## 4. 解的结构

有了秩，方程组的解集可用齐次解空间与特解描述。

!!! abstract "定义 4.1（解空间与基础解系）"
    齐次方程组 $A\boldsymbol x=\boldsymbol 0$ 的解集称为**解空间**，解空间的一组基称为一个**基础解系**。

!!! abstract "定理 4.1（齐次方程组的通解）"
    设 $A\in\mathbb{F}^{m\times n}$，$\operatorname{rank}A=r$。则齐次方程组 $A\boldsymbol x=\boldsymbol 0$ 的解空间维数为 $n-r$；若 $\boldsymbol\alpha_1,\dots,\boldsymbol\alpha_{n-r}$ 是基础解系，则通解为 $\boldsymbol x=c_1\boldsymbol\alpha_1+\dots+c_{n-r}\boldsymbol\alpha_{n-r}$，$c_i\in\mathbb{F}$。特别地，$r=n$ 时只有零解。

??? note "证明"
    **要证**：齐次解空间维数为 $n-r$，基础解系正是它的一组基。

    **已知**：定理 2.1、定理 3.1；初等变换不改变解集；$\boldsymbol e_j$ 为第 $j$ 个标准单位向量。

    **第一步**：取可逆 $P,Q$ 使 $PAQ=\operatorname{diag}(I_r,O)=D$，令 $\boldsymbol y=Q^{-1}\boldsymbol x$。则 $A\boldsymbol x=\boldsymbol 0$ 等价于 $D\boldsymbol y=\boldsymbol 0$，即 $y_1=\dots=y_r=0$，而 $y_{r+1},\dots,y_n$ 任意。

    **第二步**：令自由分量 $(y_{r+1},\dots,y_n)$ 依次取标准单位向量，得解 $\boldsymbol\alpha_i=Q\boldsymbol e_{r+i}$；$Q$ 可逆故它们线性无关，且任一解 $\boldsymbol x=Q\boldsymbol y$ 都是这些 $\boldsymbol\alpha_i$ 的线性组合。

    **结论**：解空间维数为 $n-r$，通解形式成立。$\square$

!!! abstract "定理 4.2（非齐次方程组的相容性与通解）"
    设 $A\in\mathbb{F}^{m\times n}$，$\boldsymbol\beta\in\mathbb{F}^m$。则 $A\boldsymbol x=\boldsymbol\beta$ 有解当且仅当 $\operatorname{rank}(A\ \ \boldsymbol\beta)=\operatorname{rank}A$；有解时，若 $\boldsymbol x_0$ 是一个特解，则通解为 $\boldsymbol x=\boldsymbol x_0+\boldsymbol y$，其中 $\boldsymbol y$ 遍历 $A\boldsymbol y=\boldsymbol 0$ 的解空间。

??? note "证明"
    **要证**：有解判据，以及通解等于特解加齐次通解。

    **已知**：定理 3.1；定理 4.1。

    **第一步**：若 $A\boldsymbol x_0=\boldsymbol\beta$，则 $\boldsymbol\beta$ 属于 $A$ 的列空间，故 $\operatorname{rank}(A\ \ \boldsymbol\beta)=\operatorname{rank}A$。反之若两秩相等，则两列空间维数相等，再由 $A$ 的列空间含于 $(A\ \ \boldsymbol\beta)$ 的列空间得二者相等，故 $\boldsymbol\beta$ 属于 $A$ 的列空间。

    **第二步**：设 $A\boldsymbol x_0=\boldsymbol\beta$。若 $A\boldsymbol x=\boldsymbol\beta$，则 $A(\boldsymbol x-\boldsymbol x_0)=\boldsymbol 0$；反之若 $A\boldsymbol y=\boldsymbol 0$，则 $A(\boldsymbol x_0+\boldsymbol y)=\boldsymbol\beta$。

    **结论**：有解判据与通解公式成立。$\square$

!!! abstract "定理 4.3（Cramer 法则）"
    设 $A$ 为 $n$ 阶方阵且 $\Delta=\det A\ne0$。则方程组 $A\boldsymbol x=\boldsymbol\beta$ 有唯一解，且

    $$x_j=\frac{\Delta_j}{\Delta},\quad j=1,\dots,n,$$

    其中 $\Delta_j$ 是把 $A$ 的第 $j$ 列换成 $\boldsymbol\beta$ 所得的方阵的行列式。

??? note "证明"
    **要证**：解的第 $j$ 个分量等于 $\Delta_j/\Delta$。

    **已知**：$\Delta\ne0$ 时 $A$ 可逆；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定义 5.1 与定理 5.2。

    **第一步**：由 $A\boldsymbol x=\boldsymbol\beta$ 得 $\boldsymbol x=\Delta^{-1}A^*\boldsymbol\beta$，其中 $A^*$ 是伴随矩阵，故 $x_j=\Delta^{-1}\sum_i b_iC_{ij}$。

    **第二步**：$\Delta_j$ 按第 $j$ 列展开得 $\Delta_j=\sum_i b_iC_{ij}$，与第一步比较即得。

    **结论**：Cramer 法则成立。$\square$

## 5. 相抵标准形的应用

!!! abstract "定理 5.1（线性映射矩阵的化简与满秩分解）"
    设 $T:\mathbb{F}^n\to\mathbb{F}^m$ 的矩阵为 $A$，$r=\operatorname{rank}A$。则 $T$ 在适当的基下矩阵为 $\operatorname{diag}(I_r,O)$；等价地，$A=BC$，其中 $B\in\mathbb{F}^{m\times r}$ 列满秩、$C\in\mathbb{F}^{r\times n}$ 行满秩。

??? note "证明"
    **要证**：可通过基变换把 $T$ 的矩阵化为标准形，并得到 $A$ 的满秩分解。

    **已知**：定理 2.1、定理 3.1；基变换规则见[线性映射与矩阵](axler-linear-maps.md)。

    **第一步**：取可逆 $P_0,Q_0$ 使 $P_0AQ_0=\operatorname{diag}(I_r,O)$；令 $P=P_0^{-1}$、$Q=Q_0$，则 $P^{-1}AQ=\operatorname{diag}(I_r,O)$。以 $Q,P$ 的列向量分别为定义域、余定义域的基，$T$ 的矩阵即为 $P^{-1}AQ$。

    **第二步**：由上式得 $A=P\operatorname{diag}(I_r,O)Q^{-1}$。分块 $P=(P_1\ \ P_2)$、$Q^{-1}=\begin{pmatrix}R_1\\R_2\end{pmatrix}$，则 $A=P_1R_1$；$P,Q$ 可逆故 $P_1$ 列满秩、$R_1$ 行满秩。

    **结论**：基变换给出标准形与满秩分解。$\square$

## 6. 整数矩阵的 Smith 标准形

域上标准形只剩一个秩；整数矩阵上可逆变换必须保持整数，标准形会留下更多不变量。

!!! abstract "定义 6.1（幺模矩阵与 Smith 标准形）"
    设 $P\in\mathbb{Z}^{n\times n}$。若 $P$ 可逆且 $P^{-1}\in\mathbb{Z}^{n\times n}$，则称 $P$ 为**幺模矩阵**。设 $A,B\in\mathbb{Z}^{m\times n}$，若存在整数幺模矩阵 $P,Q$ 使 $PAQ=B$，则称 $A$ 与 $B$ 在 $\mathbb{Z}$ 上**相抵**。若 $A$ 在 $\mathbb{Z}$ 上相抵于

    $$\operatorname{diag}(d_1,\dots,d_r,0),$$

    其中 $d_1,\dots,d_r$ 为正整数且 $d_i\mid d_{i+1}$，则称该对角矩阵为 $A$ 的 **Smith 标准形**，$d_i$ 称为**不变因子**。

整数初等变换（交换、乘 $-1$、加整数倍）对应乘幺模矩阵。

!!! abstract "定理 6.1（Smith 标准形的存在性与唯一性）"
    任意整数矩阵 $A\in\mathbb{Z}^{m\times n}$ 都有 Smith 标准形；其中 $r=\operatorname{rank}A$，且不变因子 $d_1,\dots,d_r$ 由 $A$ 唯一确定。

??? note "证明"
    **要证**：$A$ 可化为 $\operatorname{diag}(d_1,\dots,d_r,0)$（$d_i\mid d_{i+1}$），且这些 $d_i$ 唯一。

    **已知**：定义 6.1；定理 3.1；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 4.1。

    **第一步**：若 $A=O$，取 $r=0$；否则取绝对值最小的非零元 $a$，经行列交换移到 $(1,1)$。若某元素 $b$ 不被 $a$ 整除，用辗转相除可把 $\gcd(a,b)$ 移到 $(1,1)$，与最小性矛盾；故 $a$ 整除所有元素。消去第一行与第一列除 $a$ 外的元素得 $\operatorname{diag}(a,A_1)$，对 $A_1$ 重复直到余块为零，得 $\operatorname{diag}(d_1,\dots,d_r,0)$；整数初等变换在 $\mathbb{Q}$ 上可逆，故 $r=\operatorname{rank}A$。

    **第二步**：$A_1$ 的元素都被 $a$ 整除，而整数初等变换保持倍数关系，故 $d_2,\dots,d_r$ 都是 $a$ 的倍数，即 $d_1\mid d_2,\dots,d_1\mid d_r$；对 $A_1$ 重复得 $d_2\mid d_3,\dots$。

    **第三步**：对 $1\le k\le r$，$d_1\cdots d_k$ 等于 $A$ 的 $k$ 阶子式的最大公约数（由 Binet–Cauchy 公式，$PAQ$ 与 $A$ 的 $k$ 阶子式互为整数线性组合）；而 $\operatorname{diag}(d_1,\dots,d_r,0)$ 的相应最大公约数为 $d_1\cdots d_k$。故 $d_1\cdots d_k$ 由 $A$ 唯一确定，逐项作商即得 $d_k$ 唯一。

    **结论**：Smith 标准形存在，不变因子唯一。$\square$

一般版本见[模与代数结构](roman-modules.md)，多项式矩阵版本见[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)。

## 例题

!!! example "例 1.1"
    用消元法求解

    $$\begin{cases}x_1+x_2+x_3=6,\\2x_1-x_2+x_3=3,\\x_1+2x_2-x_3=2.\end{cases}$$

??? note "解答"
    对增广矩阵作行变换：

    $$\begin{pmatrix}1&1&1&6\\2&-1&1&3\\1&2&-1&2\end{pmatrix}\to\begin{pmatrix}1&1&1&6\\0&-3&-1&-9\\0&1&-2&-4\end{pmatrix}\to\begin{pmatrix}1&1&1&6\\0&1&-2&-4\\0&0&-7&-21\end{pmatrix}.$$

    先消去第 $1$ 列，再交换第 $2,3$ 行并把第 $2$ 行的 $3$ 倍加到第 $3$ 行；末行给出 $x_3=3$，回代得 $x_2=2$、$x_1=1$。秩均为 $3$，由定理 4.2 与定理 4.1 知解唯一。

!!! example "例 1.2"
    求齐次方程组 $x_1+x_2+x_3+x_4=0$，$x_1-x_2+x_3-x_4=0$ 的基础解系与通解。

??? note "解答"
    对系数矩阵作行变换：

    $$\begin{pmatrix}1&1&1&1\\1&-1&1&-1\end{pmatrix}\to\begin{pmatrix}1&1&1&1\\0&-2&0&-2\end{pmatrix}\to\begin{pmatrix}1&0&1&0\\0&1&0&1\end{pmatrix}.$$

    故 $\operatorname{rank}A=2$，$x_1=-x_3$、$x_2=-x_4$。取 $(x_3,x_4)=(1,0)$ 与 $(0,1)$，得基础解系 $\boldsymbol\alpha_1=(-1,0,1,0)^{\mathrm T}$、$\boldsymbol\alpha_2=(0,-1,0,1)^{\mathrm T}$，通解为 $\boldsymbol x=c_1\boldsymbol\alpha_1+c_2\boldsymbol\alpha_2$。

!!! example "例 1.3"
    求 $A=\operatorname{diag}(12,15,20)$ 的 Smith 标准形。

??? note "解答"
    对角矩阵的 $k$ 阶子式即 $k$ 个对角元之积。$1$ 阶子式的最大公约数 $d_1=\gcd(12,15,20)=1$；$2$ 阶子式的最大公约数 $d_1d_2=\gcd(180,240,300)=60$；$3$ 阶子式为 $\det A=3600$，故 $d_1d_2d_3=3600$。于是 $d_2=60$、$d_3=60$，Smith 标准形为 $\operatorname{diag}(1,60,60)$。

## 习题

1. 讨论 $\lambda$ 的取值，使方程组 $x_1+x_2+x_3=1$，$x_1+\lambda x_2+x_3=1$，$x_1+x_2+\lambda x_3=\lambda$ 有唯一解或无穷多解，并求全部解。
2. 求 $A=\begin{pmatrix}1&2&1&-1\\2&4&2&-2\\1&1&0&1\end{pmatrix}$ 的秩与齐次方程组 $A\boldsymbol x=\boldsymbol 0$ 的基础解系。
3. 求整数矩阵 $\begin{pmatrix}2&4\\6&8\end{pmatrix}$ 的 Smith 标准形与不变因子。

??? note "习题答案"
    **1.** 增广矩阵为 $\begin{pmatrix}1&1&1&1\\1&\lambda&1&1\\1&1&\lambda&\lambda\end{pmatrix}$。第 $2$、$3$ 行分别减第 $1$ 行得 $(0,\lambda-1,0,0)$、$(0,0,\lambda-1,\lambda-1)$。当 $\lambda\ne1$ 时 $x_2=0$、$x_3=1$、$x_1=0$，有唯一解 $(0,0,1)$；当 $\lambda=1$ 时矩阵只有第一行非零，通解为 $(1-s-t,s,t)$（$s,t\in\mathbb{F}$）。

    **2.** 第一行与第二行成比例，第三行与第一行不成比例，故 $\operatorname{rank}A=2$。方程 $x_1+2x_2+x_3-x_4=0$ 与 $x_1+x_2+x_4=0$ 给出 $x_3=-x_2+2x_4$、$x_1=-x_2-x_4$。取 $(x_2,x_4)=(1,0)$ 与 $(0,1)$，得基础解系 $(-1,1,-1,0)^{\mathrm T}$、$(-1,0,2,1)^{\mathrm T}$。

    **3.** 所有元素的最大公约数为 $d_1=2$；行列式 $2\cdot8-4\cdot6=-8$，故 $d_1d_2=8$，$d_2=4$。Smith 标准形为 $\operatorname{diag}(2,4)$，不变因子为 $2,4$。

## 相关页面

- 先修：[矩阵运算与行列式计算](matrix-operations-determinants.md)、[多项式与代数基础](polynomials-basics.md)
- 后续：[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)、[模与代数结构](roman-modules.md)
- 数值实现：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)
