# 线性方程组、消元与矩阵的相抵

线性方程组要回答何时有解、解集是什么形状、怎样求解。本页用初等行变换把增广矩阵化为行阶梯形，得到可解性与自由参数；再把行、列变换统一为相抵，用相抵标准形定义不变量秩，并给出齐次与非齐次解的结构。最后把同一套消元移到整数矩阵上，得到 Smith 标准形。

!!! tip "前置与后续"
    前置：[矩阵运算与行列式计算](matrix-operations-determinants.md)（初等矩阵与可逆矩阵）、[线性映射与矩阵](axler-linear-maps.md)（矩阵表示与秩）。后续：数值实现见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)，标准形的进一步分类见[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)；一般化见[模与代数结构](roman-modules.md)。

## 1. 消元法与行阶梯形

消元法用方程之间的线性组合消去同一未知数，直到只剩回代；操作只依赖系数，因此可以把方程组写成增广矩阵再操作。

!!! abstract "定义 1.1（增广矩阵与初等变换）"
    设 $A=(a_{ij})\in\mathbb{F}^{m\times n}$，$\boldsymbol x=(x_1,\dots,x_n)^{\mathrm T}$，$\boldsymbol\beta=(b_1,\dots,b_m)^{\mathrm T}$。方程组 $A\boldsymbol x=\boldsymbol\beta$ 中 $A$ 称为**系数矩阵**（coefficient matrix），$(A\ \ \boldsymbol\beta)$ 称为**增广矩阵**（augmented matrix）。以下三种操作称为**初等行变换**（elementary row operation）：(1) 交换两行；(2) 把某行乘以非零数 $\lambda$；(3) 把某行的 $\lambda$ 倍加到另一行。把「行」换成「列」得**初等列变换**，二者合称**初等变换**。

!!! abstract "定理 1.1（消元与行阶梯形）"
    任一 $m\times n$ 方程组 $A\boldsymbol x=\boldsymbol\beta$ 可经有限次初等行变换化为**行阶梯形**（row echelon form）：
    
    $$a'_{1p_1}x_{p_1}+\dots+a'_{1n}x_n=b'_1,\quad\dots,\quad a'_{rp_r}x_{p_r}+\dots+a'_{rn}x_n=b'_r,\quad 0=b'_{r+1},\quad\dots,\quad 0=b'_m,$$
    
    其中 $0\le r\le\min\{m,n\}$、$1\le p_1<\dots<p_r\le n$、$a'_{ip_i}\ne0$。原方程组有解当且仅当 $b'_{r+1}=\dots=b'_m=0$；有解时唯一解当且仅当 $r=n$，否则含 $n-r$ 个自由参数。

??? note "证明"
    **要证**：任一方程组可化为上述阶梯形，且可解性、唯一性与自由参数的判断成立。  
    **已知**：定义 1.1；交换、数乘与倍加行变换都有同类逆操作，故不改变方程组的解集。  
    **第一步（化为阶梯形）**：若所有系数为零，取 $r=0$；否则取最小的列下标 $p$ 使某行第 $p$ 个系数非零，把该行换到第 $1$ 行并用它消去其余行中 $x_p$ 的系数，再对剩余子矩阵重复，得所需阶梯形。
    
    **第二步（读出解集）**：最后 $m-r$ 行使 $0=b'_i$，故有解当且仅当 $b'_{r+1}=\dots=b'_m=0$；此时依次回代定出 $x_{p_r},\dots,x_{p_1}$，其余 $n-r$ 个变量可任取，因此 $r=n$ 时唯一，否则解含 $n-r$ 个自由参数。
    
    **结论**：阶梯形存在且判据成立。$\square$

## 2. 相抵标准形

初等列变换对应未知量的可逆代换；允许行、列两类变换后，矩阵可以化到最简形式，剩下的非零行数将成为矩阵本身的不变量。

!!! abstract "定义 2.1（初等矩阵与相抵）"
    对单位矩阵作一次初等行变换所得的矩阵称为**初等矩阵**（elementary matrix）：$S_{ij}$ 交换第 $i,j$ 行，$D_i(\lambda)$ 把第 $i$ 行乘以非零数 $\lambda$，$T_{ij}(\lambda)$ 把第 $j$ 行的 $\lambda$ 倍加到第 $i$ 行（$i\ne j$）。左乘初等矩阵实现相应的行变换，右乘实现相应的列变换。设 $A,B\in\mathbb{F}^{m\times n}$，若存在可逆矩阵 $P\in\mathbb{F}^{m\times m}$、$Q\in\mathbb{F}^{n\times n}$ 使 $PAQ=B$，则称 $A$ 与 $B$ **相抵**（equivalent）。

!!! abstract "定理 2.1（相抵标准形的存在性）"
    对任意 $A\in\mathbb{F}^{m\times n}$，存在可逆矩阵 $P,Q$ 与非负整数 $r\le\min\{m,n\}$ 使 $PAQ=\operatorname{diag}(I_r,O)$，其中 $I_r$ 为 $r$ 阶单位矩阵，$O$ 为适当大小的零矩阵。

??? note "证明"
    **要证**：任意矩阵都相抵于左上角为单位矩阵、其余为零的标准形。  
    **已知**：定义 2.1；$S_{ij}^{-1}=S_{ij}$、$D_i(\lambda)^{-1}=D_i(\lambda^{-1})$、$T_{ij}(\lambda)^{-1}=T_{ij}(-\lambda)$，故初等矩阵可逆。  
    **第一步（移主元并归一）**：若 $A=O$，取 $r=0$；否则取 $a_{pq}\ne0$，先交换第 $1,p$ 行再交换第 $1,q$ 列把它移到 $(1,1)$，左乘 $D_1(a_{pq}^{-1})$ 使左上角为 $1$。
    
    **第二步（清行清列并迭代）**：用第 $1$ 行消去第一列其余元素，再用第 $1$ 列消去第一行其余元素，得 $\operatorname{diag}(1,B)$；对 $B$ 重复第一步与第二步，直到余块全为零，得 $\operatorname{diag}(I_r,O)$。
    
    **结论**：每步都是乘初等矩阵，乘积给出可逆的 $P,Q$，标准形存在。$\square$

## 3. 矩阵的秩

标准形中的 $r$ 不应依赖变换的选择；用子式定义秩，再用子空间维数解释它，可以消除这层不确定性。

!!! abstract "定义 3.1（秩、行秩与列秩）"
    设 $A\in\mathbb{F}^{m\times n}$。$A$ 的所有子式（见[矩阵运算与行列式计算](matrix-operations-determinants.md)的定义 3.1）中非零者的最高阶数称为 $A$ 的**秩**（rank），记作 $\operatorname{rank}A$，全为零时规定为 $0$。行向量组张成子空间的维数称为**行秩**，列向量组张成子空间的维数称为**列秩**；张成与维数见[向量空间与基](axler-vector-spaces.md)。

!!! abstract "定理 3.1（秩的等价刻画）"
    设 $A\in\mathbb{F}^{m\times n}$。则：(1) 若 $A$ 相抵于 $\operatorname{diag}(I_r,O)$，则 $\operatorname{rank}A=r$；(2) $\operatorname{rank}A=\operatorname{rank}A^{\mathrm T}$；(3) 行秩 $=$ 列秩 $=\operatorname{rank}A$。

??? note "证明"
    **要证**：标准形中的 $r$、最高非零子式阶数、行秩与列秩四者相等。  
    **已知**：定理 2.1；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 4.1（Binet–Cauchy 公式）。  
    **第一步（子式不变）**：设 $PAQ=D=\operatorname{diag}(I_r,O)$，$P,Q$ 可逆。由 Binet–Cauchy 公式，$PAQ$ 的每个 $k$ 阶子式都是 $A$ 的 $k$ 阶子式的线性组合；对 $A=P^{-1}DQ^{-1}$ 用同一公式得反向，故 $A$ 与 $D$ 的最高非零子式阶数相同。$D$ 只有 $r$ 个非零行，$r+1$ 阶子式全为零，而左上角 $r$ 阶子式为 $1$，故 $\operatorname{rank}A=r$。
    
    **第二步（行秩与列秩）**：左乘 $P$ 时 $PA$ 的各行是 $A$ 各行的线性组合，而 $A=P^{-1}(PA)$，故两者行向量组张成同一子空间；右乘 $Q$ 同理保持列向量组张成的子空间。$D$ 的行秩、列秩均为 $r$，故 $A$ 的也为 $r$。
    
    **第三步（转置）**：转置把 $A$ 的 $k$ 阶子式与 $A^{\mathrm T}$ 的 $k$ 阶子式一一对应，故 $\operatorname{rank}A^{\mathrm T}=\operatorname{rank}A$。
    
    **结论**：四者相等，$r$ 不依赖相抵变换的选择。$\square$

由定理 2.1 与定理 3.1，两个同型矩阵相抵当且仅当它们的秩相等。

## 4. 解的结构

有了秩，解集可以用解空间的基与一个特解描述；这也给出相容性的秩判据。

!!! abstract "定义 4.1（解空间与基础解系）"
    常数项全为零的方程组 $A\boldsymbol x=\boldsymbol 0$ 称为**齐次方程组**；其解集称为**解空间**（solution space），解空间的一组基称为**基础解系**（fundamental system of solutions）。常数项不全为零时称为**非齐次方程组**。

!!! abstract "定理 4.1（齐次方程组的通解）"
    设 $A\in\mathbb{F}^{m\times n}$，$\operatorname{rank}A=r$。则齐次方程组 $A\boldsymbol x=\boldsymbol 0$ 的解空间维数为 $n-r$；若 $\boldsymbol\alpha_1,\dots,\boldsymbol\alpha_{n-r}$ 是基础解系，则通解为 $\boldsymbol x=c_1\boldsymbol\alpha_1+\dots+c_{n-r}\boldsymbol\alpha_{n-r}$，$c_i\in\mathbb{F}$。特别地，$r=n$ 时只有零解。

??? note "证明"
    **要证**：齐次解空间维数为 $n-r$，且任一解是基础解系的线性组合。  
    **已知**：定理 2.1、定理 3.1；$\boldsymbol e_1,\dots,\boldsymbol e_n$ 为 $\mathbb{F}^n$ 的标准基。  
    **第一步（化为标准形）**：取可逆 $P,Q$ 使 $PAQ=D=\operatorname{diag}(I_r,O)$，令 $\boldsymbol y=Q^{-1}\boldsymbol x$。则 $A\boldsymbol x=\boldsymbol 0$ 等价于 $D\boldsymbol y=\boldsymbol 0$，即 $y_1=\dots=y_r=0$，而 $y_{r+1},\dots,y_n$ 任意。
    
    **第二步（取基）**：依次取 $\boldsymbol y=\boldsymbol e_{r+1},\dots,\boldsymbol e_n$，得 $\boldsymbol\alpha_i=Q\boldsymbol e_{r+i}$。$Q$ 可逆，故这些 $\boldsymbol\alpha_i$ 线性无关；任一解 $\boldsymbol x=Q\boldsymbol y$ 都是它们的线性组合。
    
    **结论**：解空间维数为 $n-r$，通解形式成立。$\square$

!!! abstract "定理 4.2（非齐次方程组的相容性与通解）"
    设 $A\in\mathbb{F}^{m\times n}$，$\boldsymbol\beta\in\mathbb{F}^m$。则 $A\boldsymbol x=\boldsymbol\beta$ 有解当且仅当 $\operatorname{rank}(A\ \ \boldsymbol\beta)=\operatorname{rank}A$；有解时，若 $\boldsymbol x_0$ 是一个特解，则通解为 $\boldsymbol x=\boldsymbol x_0+\boldsymbol y$，其中 $\boldsymbol y$ 遍历 $A\boldsymbol y=\boldsymbol 0$ 的解空间。

??? note "证明"
    **要证**：有解判据，以及通解等于特解加齐次通解。  
    **已知**：定理 1.1、定理 3.1。  
    **第一步（判据）**：对增广矩阵作初等行变换；由定理 1.1，它有解当且仅当阶梯形中没有系数全为零而常数项非零的行。删去最后一列即得 $A$ 的阶梯形，故有解等价于增广矩阵与 $A$ 的非零行数相同；阶梯形再经列变换即得标准形，由定理 3.1 非零行数就是秩，故 $\operatorname{rank}(A\ \ \boldsymbol\beta)=\operatorname{rank}A$。
    
    **第二步（通解）**：若 $A\boldsymbol x_0=\boldsymbol\beta$，则 $A\boldsymbol x=\boldsymbol\beta$ 当且仅当 $A(\boldsymbol x-\boldsymbol x_0)=\boldsymbol 0$，即 $\boldsymbol y=\boldsymbol x-\boldsymbol x_0$ 遍历 $A\boldsymbol y=\boldsymbol 0$ 的解空间。
    
    **结论**：判据与通解公式成立。$\square$

以下为选读：Cramer 法则可由伴随矩阵给出，它不参与本页后续讨论。

!!! abstract "定理 4.3（Cramer 法则，选读）"
    设 $A$ 为 $n$ 阶方阵且 $\Delta=\det A\ne0$。则 $A\boldsymbol x=\boldsymbol\beta$ 有唯一解，且 $x_j=\Delta_j/\Delta$（$j=1,\dots,n$），其中 $\Delta_j$ 是把 $A$ 的第 $j$ 列换成 $\boldsymbol\beta$ 所得方阵的行列式。

??? note "证明"
    **要证**：解的第 $j$ 个分量等于 $\Delta_j/\Delta$。  
    **已知**：[矩阵运算与行列式计算](matrix-operations-determinants.md)的定义 5.1（伴随矩阵）与定理 5.2（逆矩阵公式）；$\Delta\ne0$ 时 $A$ 可逆。  
    **第一步**：由 $A\boldsymbol x=\boldsymbol\beta$ 得 $\boldsymbol x=A^{-1}\boldsymbol\beta=\Delta^{-1}A^*\boldsymbol\beta$（$A^*$ 为伴随矩阵）。$A^*$ 的第 $j$ 行由代数余子式 $C_{1j},\dots,C_{nj}$ 组成，故 $x_j=\Delta^{-1}\sum_i b_iC_{ij}$。
    
    **第二步**：$\Delta_j$ 按第 $j$ 列展开（[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 3.1）得 $\Delta_j=\sum_i b_iC_{ij}$，与第一步比较即得。
    
    **结论**：Cramer 法则成立。$\square$

## 5. 满秩分解

相抵标准形在基变换下的读法，是把线性映射的矩阵化为最简形，并给出矩阵的满秩分解。

!!! abstract "定理 5.1（线性映射矩阵的化简与满秩分解）"
    设 $T:\mathbb{F}^n\to\mathbb{F}^m$ 的矩阵为 $A$，$r=\operatorname{rank}A$。则 $T$ 在适当的基下矩阵为 $\operatorname{diag}(I_r,O)$；等价地，$A=BC$，其中 $B\in\mathbb{F}^{m\times r}$ 列满秩、$C\in\mathbb{F}^{r\times n}$ 行满秩（即 $\operatorname{rank}B=\operatorname{rank}C=r$）。

??? note "证明"
    **要证**：可通过基变换把 $T$ 的矩阵化为标准形，并得到 $A$ 的满秩分解。  
    **已知**：定理 2.1、定理 3.1；基变换规则见[线性映射与矩阵](axler-linear-maps.md)。  
    **第一步（基变换）**：取可逆 $P_0,Q_0$ 使 $P_0AQ_0=\operatorname{diag}(I_r,O)$；令 $P=P_0^{-1}$、$Q=Q_0$，则 $P^{-1}AQ=\operatorname{diag}(I_r,O)$。以 $Q,P$ 的列向量分别为定义域、余定义域的基，$T$ 的矩阵即为 $P^{-1}AQ$。
    
    **第二步（满秩分解）**：由上式得 $A=P\operatorname{diag}(I_r,O)Q^{-1}$（$O$ 补足零块）。分块 $P=(P_1\ \ P_2)$、$Q^{-1}=\begin{pmatrix}R_1\\R_2\end{pmatrix}$，则 $A=P_1R_1$；$P,Q$ 可逆故 $P_1$ 列满秩、$R_1$ 行满秩，取 $B=P_1$、$C=R_1$。
    
    **结论**：基变换给出标准形与满秩分解。$\square$

## 6. 整数矩阵的 Smith 标准形

域上可逆变换允许分式；整数矩阵只允许幺模变换，标准形因此留下更多不变量。

!!! abstract "定义 6.1（幺模矩阵与 Smith 标准形）"
    设 $P\in\mathbb{Z}^{n\times n}$。若 $P$ 可逆且 $P^{-1}\in\mathbb{Z}^{n\times n}$，则称 $P$ 为**幺模矩阵**（unimodular matrix）。设 $A,B\in\mathbb{Z}^{m\times n}$，若存在整数幺模矩阵 $P,Q$ 使 $PAQ=B$，则称 $A$ 与 $B$ 在 $\mathbb{Z}$ 上相抵。若 $A$ 在 $\mathbb{Z}$ 上相抵于 $\operatorname{diag}(d_1,\dots,d_r,0)$，其中 $d_1,\dots,d_r$ 为正整数且 $d_i\mid d_{i+1}$，则称该对角矩阵为 $A$ 的 **Smith 标准形**，$d_i$ 称为**不变因子**（invariant factor）。

整数初等变换（交换、乘 $-1$、加整数倍）对应乘幺模矩阵。

!!! abstract "定理 6.1（Smith 标准形的存在性与唯一性）"
    任意整数矩阵 $A\in\mathbb{Z}^{m\times n}$ 都有 Smith 标准形；其中 $r$ 是把 $A$ 视为 $\mathbb{Q}$ 上矩阵时的秩，且不变因子 $d_1,\dots,d_r$ 由 $A$ 唯一确定。

??? note "证明"
    **要证**：$A$ 可化为 $\operatorname{diag}(d_1,\dots,d_r,0)$（$d_i\mid d_{i+1}$），且这些 $d_i$ 唯一。  
    **已知**：定义 6.1；定理 3.1；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 4.1（Binet–Cauchy 公式）。  
    **第一步（存在性）**：若 $A=O$，取 $r=0$；否则取绝对值最小的非零元 $a$，经行列交换移到 $(1,1)$。若有元素 $b$ 不被 $a$ 整除，用辗转相除可把 $\gcd(a,b)$ 移到 $(1,1)$，与最小性矛盾；故 $a$ 整除所有元素。消去第一行与第一列除 $a$ 外的元素得 $\operatorname{diag}(a,A_1)$，对 $A_1$ 重复直到余块为零；整数初等变换在 $\mathbb{Q}$ 上可逆，故 $r=\operatorname{rank}A$。
    
    **第二步（整除链）**：整数初等变换保持元素间的整数倍关系，而 $A_1$ 的元素都被 $a$ 整除，故 $d_2,\dots,d_r$ 都是 $d_1=a$ 的倍数；对 $A_1$ 重复得 $d_i\mid d_{i+1}$。
    
    **第三步（唯一性）**：对 $1\le k\le r$，$d_1\cdots d_k$ 等于 $A$ 的 $k$ 阶子式的最大公因数：由 Binet–Cauchy 公式，$PAQ$ 与 $A$ 的 $k$ 阶子式互为整数线性组合；而 $\operatorname{diag}(d_1,\dots,d_r,0)$ 的相应最大公因数为 $d_1\cdots d_k$。故 $d_1\cdots d_k$ 由 $A$ 唯一确定，逐项作商得 $d_k$ 唯一。
    
    **结论**：Smith 标准形存在，不变因子唯一。$\square$

## 例题

!!! example "例 1.1"
    用消元法求解
    
    $$\begin{cases}x_1+x_2+x_3=6,\\2x_1-x_2+x_3=3,\\x_1+2x_2-x_3=2.\end{cases}$$

??? note "解答"
    对增广矩阵作行变换：
    
    $$\begin{pmatrix}1&1&1&6\\2&-1&1&3\\1&2&-1&2\end{pmatrix}\to\begin{pmatrix}1&1&1&6\\0&-3&-1&-9\\0&1&-2&-4\end{pmatrix}\to\begin{pmatrix}1&1&1&6\\0&1&-2&-4\\0&0&-7&-21\end{pmatrix}.$$
    
    先消去第 $1$ 列，再交换第 $2,3$ 行并把第 $2$ 行的 $3$ 倍加到第 $3$ 行；末行给出 $x_3=3$，回代得 $x_2=2$、$x_1=1$。系数矩阵的秩为 $3$，由定理 1.1 解唯一；相容性也可由定理 4.2 的 $\operatorname{rank}(A\ \ \boldsymbol\beta)=\operatorname{rank}A=3$ 检得。

!!! example "例 1.2"
    求齐次方程组 $x_1+x_2+x_3+x_4=0$，$x_1-x_2+x_3-x_4=0$ 的基础解系与通解。

??? note "解答"
    对系数矩阵作行变换：
    
    $$\begin{pmatrix}1&1&1&1\\1&-1&1&-1\end{pmatrix}\to\begin{pmatrix}1&1&1&1\\0&-2&0&-2\end{pmatrix}\to\begin{pmatrix}1&0&1&0\\0&1&0&1\end{pmatrix}.$$
    
    故 $\operatorname{rank}A=2$，$x_1=-x_3$、$x_2=-x_4$。取 $(x_3,x_4)=(1,0)$ 与 $(0,1)$，得基础解系 $\boldsymbol\alpha_1=(-1,0,1,0)^{\mathrm T}$、$\boldsymbol\alpha_2=(0,-1,0,1)^{\mathrm T}$，通解为 $\boldsymbol x=c_1\boldsymbol\alpha_1+c_2\boldsymbol\alpha_2$。

## 习题

1. 讨论 $\lambda$ 的取值，使方程组 $x_1+x_2+x_3=1$，$x_1+\lambda x_2+x_3=1$，$x_1+x_2+\lambda x_3=\lambda$ 有唯一解或无穷多解，并求全部解。
2. 求整数矩阵 $\begin{pmatrix}2&4\\6&8\end{pmatrix}$ 的 Smith 标准形与不变因子。

??? note "习题答案"
    **1.** 增广矩阵为 $\begin{pmatrix}1&1&1&1\\1&\lambda&1&1\\1&1&\lambda&\lambda\end{pmatrix}$。第 $2$、$3$ 行分别减第 $1$ 行得 $(0,\lambda-1,0,0)$、$(0,0,\lambda-1,\lambda-1)$。当 $\lambda\ne1$ 时 $x_2=0$、$x_3=1$、$x_1=0$，有唯一解 $(0,0,1)$；当 $\lambda=1$ 时矩阵只有第一行非零，通解为 $(1-s-t,s,t)$（$s,t\in\mathbb{F}$）。
    
    **2.** 所有元素的最大公因数为 $d_1=2$；行列式 $2\cdot8-4\cdot6=-8$，故 $d_1d_2=8$，$d_2=4$。Smith 标准形为 $\operatorname{diag}(2,4)$，不变因子为 $2,4$。

## 相关页面

- 先修：[矩阵运算与行列式计算](matrix-operations-determinants.md)
- 后续：[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)
- 数值实现：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)
