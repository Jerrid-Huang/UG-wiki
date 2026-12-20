# 二次型、合同变换与惯性定理

二次型是坐标的二次齐次函数 $Q(\boldsymbol x)=\boldsymbol x^TA\boldsymbol x$；换一组基时矩阵按 $A\mapsto P^TAP$ 变换，因此问题化为实对称矩阵在合同关系下的分类。本页从二次型与对称矩阵的对应出发，用配方法与合同变换得到标准形与规范形，证明 Sylvester 惯性定理，并用顺序主子式、特征值和合同于单位矩阵刻画正定性，最后讨论 Cholesky 分解、平方根及其在不等式与凸性中的应用。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[内积空间与谱定理](axler-inner-product.md)（实对称矩阵的正交对角化）、[张量积与双线性型](roman-tensor.md)（二次型、极化恒等式与合同变换的定义，本页不重复其证明）。后续：正定矩阵的数值分解见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)，二次函数的最小化与凸性见[凸函数](../../opt/convex-functions.md)，最小二乘中的法方程组见[最小二乘问题](../numerical-linear-algebra/least-squares.md)。

## 1. 二次型与对称矩阵

设 $F$ 是特征不等于 $2$ 的数域。二次型与对称双线性型的一一对应（极化恒等式）已在[张量积与双线性型](roman-tensor.md)中证明，本页直接使用它的坐标形式。

!!! abstract "定义 1.1（二次型与对称矩阵）"
    设 $\operatorname{char}F\ne2$。形如 $Q(\boldsymbol x)=\sum_{i\le j}a_{ij}x_ix_j$ 的 $n$ 元二次齐次函数称为**二次型**；存在唯一对称矩阵 $A\in F^{n\times n}$ 使 $Q(\boldsymbol x)=\boldsymbol x^TA\boldsymbol x$，$A$ 称为 $Q$ 的**矩阵**。若 $\boldsymbol x=P\boldsymbol y$ 且 $P$ 可逆，则 $Q(P\boldsymbol y)=\boldsymbol y^T(P^TAP)\boldsymbol y$，称 $A$ 与 $P^TAP$ **合同**；二次型的**秩**定义为 $\operatorname{rank}A$。

!!! abstract "定理 1.1（对称矩阵表示的唯一性）"
    设 $\operatorname{char}F\ne2$，$Q$ 是 $n$ 元二次型。则有且仅有一个 $n$ 阶对称矩阵 $A$ 使 $Q(\boldsymbol x)=\boldsymbol x^TA\boldsymbol x$ 对一切 $\boldsymbol x$ 成立。

??? note "证明"
    **要证**：满足要求的对称矩阵存在且唯一。

    **已知**：$Q$ 是二次齐次函数；$\operatorname{char}F\ne2$。

    **第一步（存在）**：写 $Q=\sum_i a_{ii}x_i^2+\sum_{i<j}b_{ij}x_ix_j$，令 $A=(a_{ij})$ 为对称矩阵，对角元取前式平方项的系数，$a_{ij}=a_{ji}=b_{ij}/2$（$i<j$）；则 $\boldsymbol x^TA\boldsymbol x$ 展开恰好为 $Q$。

    **第二步（唯一）**：设对称矩阵 $A,B$ 都满足条件，$C=A-B$ 对称且 $\boldsymbol x^TC\boldsymbol x=0$ 对一切 $\boldsymbol x$。对任意 $\boldsymbol x,\boldsymbol y$，$0=(\boldsymbol x+\boldsymbol y)^TC(\boldsymbol x+\boldsymbol y)=2\boldsymbol x^TC\boldsymbol y$，由 $\operatorname{char}F\ne2$ 得 $\boldsymbol x^TC\boldsymbol y=0$；取 $\boldsymbol x=\boldsymbol e_i,\boldsymbol y=\boldsymbol e_j$ 得 $C=O$，即 $A=B$。

    **结论**：表示存在且唯一。$\square$

合同关系是等价关系，保持对称性与秩；在本页余下部分，二次型、对称矩阵与合同变换三个语言将交替使用。

## 2. 配方法与合同变换

化二次型为平方项之和最直接的办法是配方；矩阵语言中，这相当于用合同变换逐步消去非对角元。下面的算法对任何特征不等于 $2$ 的域都有效。

!!! abstract "定理 2.1（配方法化对角形）"
    设 $\operatorname{char}F\ne2$，$A\in F^{n\times n}$ 对称，$r=\operatorname{rank}A$。则存在可逆 $P\in F^{n\times n}$ 使

    $$P^TAP=\operatorname{diag}(d_1,\dots,d_r,0,\dots,0),\qquad d_i\ne0.$$

??? note "证明"
    **要证**：用合同变换把对称矩阵化为对角形。

    **已知**：$\operatorname{char}F\ne2$；$A$ 对称；若 $A\ne O$，则某个对角元非零，或某个 $a_{ij}$（$i\ne j$）非零。

    **第一步（有非零对角元）**：若 $a_{11}\ne0$，作可逆坐标代换 $y_1=x_1+\sum_{j=2}^n\frac{a_{1j}}{a_{11}}x_j$、$y_j=x_j$（$j\ge2$），配方得 $Q=a_{11}y_1^2+Q_1(y_2,\dots,y_n)$；矩阵形式即 $P_1^TAP_1=\operatorname{diag}(a_{11},A_1)$，再对 $A_1$ 归纳。

    **第二步（对角元全为零）**：若所有 $a_{ii}=0$ 但 $a_{12}\ne0$，作 $x_1=y_1+y_2$、$x_2=y_1-y_2$，则含 $x_1x_2$ 的部分变为 $2a_{12}(y_1^2-y_2^2)$，出现非零平方项 $2a_{12}y_1^2$，于是化为第一步。

    **第三步（递归终止）**：每次分出一个非零一维平方块，剩余块仍对称且维数降低；合同变换保持秩，归纳至零块结束，得到所述对角形。

    **结论**：结论成立。$\square$

更一般地，若分块 $A=\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}$ 且 $A_{11}$ 可逆，则

$$P^TAP=\operatorname{diag}(A_{11},A_{22}-A_{21}A_{11}^{-1}A_{12}),\qquad P=\begin{pmatrix}I&-A_{11}^{-1}A_{12}\\O&I\end{pmatrix}.$$

右下的块 $A_{22}-A_{21}A_{11}^{-1}A_{12}$ 称为 $A$ 关于 $A_{11}$ 的 Schur 补；取 $A_{11}=a_{11}$ 正是配方法的一步。

## 3. 标准形与规范形

配方只保证对角元非零；在实数域上可以调整正负号，把对角元归一为 $\pm1$，得到只由正负惯性指数决定的规范形。

!!! abstract "定理 3.1（实二次型的规范形）"
    设 $Q$ 是 $\mathbb R^n$ 上的二次型，$A$ 为其对称矩阵，$\operatorname{rank}A=r$。则存在可逆实矩阵 $P$ 使

    $$P^TAP=\operatorname{diag}(I_p,-I_q,O_{n-p-q}),\qquad p+q=r.$$

    等价地，作坐标变换后 $Q=y_1^2+\cdots+y_p^2-y_{p+1}^2-\cdots-y_{p+q}^2$；$p,q$ 与规范形的选取无关（定理 4.1）。

??? note "证明"
    **要证**：由对角形得到 $\pm1$ 规范形。

    **已知**：定理 2.1 给出 $P_0^TAP_0=\operatorname{diag}(d_1,\dots,d_r,0,\dots,0)$，$d_i\ne0$。

    **第一步（归一化）**：令 $D=\operatorname{diag}(1/\sqrt{|d_1|},\dots,1/\sqrt{|d_r|},1,\dots,1)$，则 $D^T\operatorname{diag}(d_1,\dots,d_r,0,\dots,0)D=\operatorname{diag}(\operatorname{sgn}d_1,\dots,\operatorname{sgn}d_r,0,\dots,0)$。

    **第二步（重排）**：用交换两行两列的合同变换把 $+1$ 排在前、$-1$ 排在后，得到 $\operatorname{diag}(I_p,-I_q,O_{n-p-q})$，其中 $p,q$ 暂时由当前对角形给出。

    **结论**：存在性成立。$\square$

若进一步要求变换保持内积，取正交变换即可化为主轴形式：由[内积空间与谱定理](axler-inner-product.md)，存在正交矩阵 $Q$ 使 $Q^TAQ=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$，于是 $Q(\boldsymbol y)=\sum\lambda_i y_i^2$。一般合同变换不保持长度与角度，故合同分类与正交相似分类不同。

!!! abstract "定理 3.2（复二次型的规范形）"
    设 $A$ 为 $n$ 阶复对称矩阵，$\operatorname{rank}A=r$。则存在可逆复矩阵 $P$ 使

    $$P^TAP=\operatorname{diag}(I_r,O_{n-r}).$$

    因而复对称矩阵的合同类由秩完全确定。

??? note "证明"
    **要证**：复对称矩阵合同于 $\operatorname{diag}(I_r,O)$。

    **已知**：定理 2.1 与复数开平方。

    **第一步**：由定理 2.1 得对角形 $\operatorname{diag}(d_1,\dots,d_r,0,\dots,0)$，$d_i\in\mathbb C\setminus\{0\}$。

    **第二步**：取 $s_i\in\mathbb C$ 使 $s_i^2=d_i$，令 $D=\operatorname{diag}(1/s_1,\dots,1/s_r,1,\dots,1)$；则 $D^T\operatorname{diag}(d_1,\dots,d_r,0,\dots,0)D=\operatorname{diag}(I_r,O)$，取 $P=P_0D$ 即可。

    **结论**：秩是复对称矩阵合同类的全系不变量。$\square$

## 4. 惯性定理

标准形中的 $\pm1$ 个数会不会随合同变换改变？不会。证明的关键是把正、负惯性指数刻画成正定、负定子空间的最大维数。

!!! abstract "定义 4.1（惯性指数与符号差）"
    设 $Q$ 为实二次型，$A$ 为对称矩阵。在规范形 $Q=y_1^2+\cdots+y_p^2-y_{p+1}^2-\cdots-y_{p+q}^2$ 中，$p$ 称为**正惯性指数**，$q$ 称为**负惯性指数**，$p-q$ 称为**符号差**；$p+q=\operatorname{rank}A$。下面的定理保证 $p,q$ 与规范形的选取无关。

!!! abstract "定理 4.1（Sylvester 惯性定理）"
    设 $Q$ 为 $\mathbb R^n$ 上的二次型。则把 $Q$ 化为规范形的任意可逆坐标变换都给出相同的正、负惯性指数。进一步，两个实对称矩阵合同当且仅当它们有相同的秩与符号差。

??? note "证明"
    **要证**：规范形的 $p,q$ 与变换无关；合同类由秩与符号差决定。

    **已知**：规范形存在（定理 3.1）；若 $Q(\boldsymbol y)=\sum_{i=1}^p y_i^2-\sum_{j=1}^q y_{p+j}^2$，则 $Q$ 在子空间 $\{y_{p+1}=\cdots=y_n=0\}$ 上正定，在 $\{y_1=\cdots=y_p=0\}$ 上非正。

    **第一步（定义最大维数）**：对二次型 $Q$ 定义 $n_+(Q)=\max\{\dim W:W\le\mathbb R^n,\ Q(\boldsymbol w)>0\ \forall \boldsymbol w\in W\setminus\{0\}\}$，并类似定义 $n_-(Q)$（负定子空间的最大维数）。

    **第二步（规范形中计算）**：对上述规范形，$\{y_{p+1}=\cdots=y_n=0\}$ 是 $p$ 维正定子空间。任取正定子空间 $W$，它与 $\{y_1=\cdots=y_p=0\}$（维数 $n-p$，其上 $Q\le0$）只能交于 $0$，故 $\dim W\le p$，于是 $n_+(Q)=p$；同理取 $\{y_{p+1}=\cdots=y_{p+q}=0\}$（维数 $n-q$，其上 $Q\ge0$）得 $n_-(Q)=q$。

    **第三步（合同不变）**：若 $B=P^TAP$，则 $Q_B(\boldsymbol y)=Q_A(P\boldsymbol y)$，而 $\boldsymbol y\mapsto P\boldsymbol y$ 是线性同构，它把 $Q_B$ 的正定、负定子空间分别双射到 $Q_A$ 的相应子空间，故 $n_+,n_-$ 在合同下不变；因此任意规范形的 $p=n_+(Q)$、$q=n_-(Q)$。

    **第四步（合同分类）**：合同矩阵有相同的秩与 $n_\pm$；反之若秩与符号差相同，则 $p=(\operatorname{rank}+\text{符号差})/2$、$q=(\operatorname{rank}-\text{符号差})/2$，两者都合同于 $\operatorname{diag}(I_p,-I_q,O)$，由合同关系的传递性得它们合同。

    **结论**：惯性定理与合同分类成立。$\square$

几何上，$p$ 是二次型取正值的子空间的最大维数，$q$ 是取负值的子空间的最大维数；这两个数把不定号二次型的正、负部分完全分开。

## 5. 正定、半正定与判别法

正定性是惯性指数最直接的应用：$Q$ 正定当且仅当 $p=n$；但实际计算更常用特征值、顺序主子式与分解 $A=P^TP$ 三种判别。

!!! abstract "定义 5.1（正定与半正定）"
    设 $A$ 为 $n$ 阶实对称矩阵。若对一切非零 $\boldsymbol x\in\mathbb R^n$ 有 $\boldsymbol x^TA\boldsymbol x>0$，称 $A$ **正定**；若对一切 $\boldsymbol x$ 有 $\boldsymbol x^TA\boldsymbol x\ge0$，称 $A$ **半正定**。二次型正定或半正定指其矩阵正定或半正定。

!!! abstract "定理 5.1（正定性的等价刻画）"
    设 $A\in\mathbb R^{n\times n}$ 对称。下列等价：(1) $A$ 正定；(2) $A$ 的特征值全为正；(3) $A$ 的全部顺序主子式为正；(4) 存在可逆实矩阵 $P$ 使 $A=P^TP$；(5) $A$ 合同于单位矩阵 $I_n$。

??? note "证明"
    **要证**：五条等价。

    **已知**：惯性定理（定理 4.1）；实对称矩阵谱定理（[内积空间与谱定理](axler-inner-product.md)）；第 2 节的 Schur 补恒等式；顺序主子式 $\Delta_k=\det A_k$ 的定义。

    **第一步（(1)⇔(5) 与 (1)⇔(4)）**：由惯性定理 $A$ 合同于 $\operatorname{diag}(I_p,-I_q,O)$，二次型正定当且仅当 $p=n$（否则取负方向或零方向上的非零向量使 $Q\le0$），故 (1)⇔(5)。若 $A=P^TP$ 且 $P$ 可逆，则 $\boldsymbol x^TA\boldsymbol x=\|P\boldsymbol x\|^2>0$（$\boldsymbol x\ne0$），故 (4)⇒(1)；反之 (5) 给出 $A=P_0^TIP_0$，故 (1)⇒(4)。

    **第二步（(1)⇔(2)）**：谱定理给出正交 $Q$ 使 $A=Q\operatorname{diag}(\lambda_i)Q^T$；令 $\boldsymbol y=Q^T\boldsymbol x$，则 $\boldsymbol x^TA\boldsymbol x=\sum\lambda_i y_i^2$。所有 $\lambda_i>0$ 时正定；若某 $\lambda_j\le0$，取 $\boldsymbol x=Q\boldsymbol e_j$ 得 $\boldsymbol x^TA\boldsymbol x=\lambda_j\le0$，故不正定。

    **第三步（(1)⇔(3)）**：(1)⇒(3)：若 $A$ 正定，任一顺序主子矩阵 $A_k$ 也正定（把 $\boldsymbol x$ 的后 $n-k$ 个分量取零），由第二步对 $A_k$ 得 $\det A_k>0$。(3)⇒(1)：对 $n$ 归纳，写 $A=\begin{pmatrix}A_{n-1}&\boldsymbol b\\\boldsymbol b^T&a\end{pmatrix}$；前 $k<n$ 阶顺序主子式是 $A_{n-1}$ 的顺序主子式，由归纳假设 $A_{n-1}$ 正定。由 Schur 补恒等式，$A$ 合同于 $\operatorname{diag}(A_{n-1},s)$，其中 $s=a-\boldsymbol b^TA_{n-1}^{-1}\boldsymbol b=\Delta_n/\Delta_{n-1}>0$；故 $A$ 合同于正定分块对角矩阵，从而正定。

    **结论**：五条等价。$\square$

!!! abstract "定理 5.2（半正定的刻画）"
    设 $A\in\mathbb R^{n\times n}$ 对称。下列等价：(1) $A$ 半正定；(2) $A$ 的特征值均非负；(3) 存在实矩阵 $B$（不必可逆）使 $A=B^TB$；(4) $A$ 合同于 $\operatorname{diag}(I_r,O)$，$r=\operatorname{rank}A$。此外，$A$ 半正定当且仅当 $A$ 的所有主子式非负。

??? note "证明"
    **要证**：四条等价；半正定当且仅当全部主子式非负。

    **已知**：定理 4.1；谱定理；实对称矩阵的第 $k$ 个特征多项式系数是全部 $k$ 阶主子式之和（带符号）。

    **第一步（(1)⇔(2)）**：与定理 5.1 第二步相同的谱分解论证；某特征值为负时取对应特征向量得负值，所有特征值非负时 $Q=\sum\lambda_i y_i^2\ge0$。

    **第二步（(1)⇔(4)⇔(3)）**：惯性定理给出 $A$ 合同于 $\operatorname{diag}(I_p,-I_q,O)$，半正定当且仅当 $q=0$，即 (4)。若 $A=B^TB$，则 $\boldsymbol x^TA\boldsymbol x=\|B\boldsymbol x\|^2\ge0$；反之 (4) 给出 $A=P^T\operatorname{diag}(I_r,O)P=(\operatorname{diag}(I_r,O)P)^T(\operatorname{diag}(I_r,O)P)$，故 (3)。

    **第三步（全部主子式）**：若 $A$ 半正定，任一主子矩阵是限制在坐标子空间上的二次型的矩阵，仍半正定，故其行列式非负。反之设 $A$ 的全部主子式非负，则 $\varphi_A(\lambda)=\lambda^n-s_1\lambda^{n-1}+s_2\lambda^{n-2}-\cdots+(-1)^ns_n$ 中的 $s_k$ 是全部 $k$ 阶主子式之和，故 $s_k\ge0$；对 $\lambda<0$，有 $(-1)^n\varphi_A(\lambda)=|\lambda|^n+s_1|\lambda|^{n-1}+\cdots+s_n>0$，故 $A$ 没有负实特征值；$A$ 实对称，特征值全实，所以均非负，由 (2) 得半正定。注意只检查顺序主子式不够，例如 $\operatorname{diag}(0,-1)$ 的顺序主子式均非负但不半正定。

    **结论**：等价性与主子式判据成立。$\square$

## 6. 正定矩阵的分解与应用

正定矩阵可以作 Cholesky 分解、开平方，并把二次型的几何与最优化问题化为欧氏空间中的距离问题。

!!! abstract "定理 6.1（Cholesky 分解）"
    设 $A$ 为 $n$ 阶实对称正定矩阵。则存在唯一的对角元为正的下三角实矩阵 $L$ 使 $A=LL^T$。

??? note "证明"
    **要证**：存在唯一的 $L$。

    **已知**：定理 5.1 的顺序主子式判据；第 2 节的 Schur 补恒等式；归纳法。

    **第一步（存在）**：$n=1$ 时取 $L=(\sqrt{a_{11}})$。$n>1$ 时写 $A=\begin{pmatrix}A_{n-1}&\boldsymbol b\\\boldsymbol b^T&a\end{pmatrix}$；由定理 5.1，$A_{n-1}$ 正定，由归纳假设 $A_{n-1}=L_{n-1}L_{n-1}^T$。令 $\boldsymbol\ell=L_{n-1}^{-1}\boldsymbol b$，$s=a-\boldsymbol b^TA_{n-1}^{-1}\boldsymbol b$；由 Schur 补与 $\det A=\det A_{n-1}\,s$ 得 $s=\Delta_n/\Delta_{n-1}>0$。令 $L=\begin{pmatrix}L_{n-1}&0\\\boldsymbol\ell^T&\sqrt{s}\end{pmatrix}$，则直接相乘得 $LL^T=A$。

    **第二步（唯一）**：若 $A=LL^T=MM^T$，则 $Q=M^{-1}L$ 是下三角矩阵，对角元为正，且 $QQ^T=I$；正交的下三角矩阵必为对角矩阵且对角元为 $\pm1$，故 $Q=I$，即 $L=M$。

    **结论**：Cholesky 分解存在且唯一。$\square$

!!! abstract "定理 6.2（正定与半正定矩阵的平方根）"
    设 $A$ 为 $n$ 阶实对称半正定矩阵。则存在唯一的半正定对称矩阵 $B$ 使 $B^2=A$；若 $A$ 正定，则 $B$ 也正定。

??? note "证明"
    **要证**：存在唯一的半正定平方根。

    **已知**：谱定理 $A=Q\operatorname{diag}(\lambda_i)Q^T$，$Q$ 正交，$\lambda_i\ge0$（正定时 $\lambda_i>0$）。

    **第一步（存在）**：令 $B=Q\operatorname{diag}(\sqrt{\lambda_i})Q^T$；则 $B$ 实对称、半正定（正定时正定），且 $B^2=Q\operatorname{diag}(\lambda_i)Q^T=A$。

    **第二步（唯一）**：设对称半正定矩阵 $C$ 满足 $C^2=A$。由 $CA=C^3=AC$，$C$ 保持 $A$ 的特征空间：若 $A\boldsymbol v=\lambda\boldsymbol v$，则 $A(C\boldsymbol v)=C(A\boldsymbol v)=\lambda C\boldsymbol v$。在特征空间 $E_\lambda$ 上 $C^2=\lambda I$；$C$ 对称半正定，故其特征值非负，从而在 $\lambda>0$ 时只能取 $\sqrt{\lambda}$，在 $\lambda=0$ 时 $C^2=0$ 迫使 $C=0$。因此 $C=B$。

    **结论**：平方根存在且唯一。$\square$

!!! abstract "定理 6.3（正定二次函数的最小值）"
    设 $A$ 为 $n$ 阶正定对称矩阵，$\boldsymbol b\in\mathbb R^n$。则 $f(\boldsymbol x)=\boldsymbol x^TA\boldsymbol x+2\boldsymbol b^T\boldsymbol x$ 在 $\boldsymbol x=-A^{-1}\boldsymbol b$ 取得唯一最小值，最小值为 $-\boldsymbol b^TA^{-1}\boldsymbol b$。

??? note "证明"
    **要证**：最小值点与最小值如上。

    **已知**：$A$ 正定，故可逆；由定理 5.1，存在可逆 $P$ 使 $A=P^TP$。

    **第一步（配方）**：令 $\boldsymbol y=P\boldsymbol x$，则 $f(\boldsymbol x)=\boldsymbol x^TP^TP\boldsymbol x+2\boldsymbol b^T\boldsymbol x=\|P\boldsymbol x+P^{-T}\boldsymbol b\|^2-\|P^{-T}\boldsymbol b\|^2$。

    **第二步（取最小值）**：第一项非负，当且仅当 $P\boldsymbol x=-P^{-T}\boldsymbol b$ 即 $\boldsymbol x=-A^{-1}\boldsymbol b$ 时为零；此时最小值为 $-\|P^{-T}\boldsymbol b\|^2=-\boldsymbol b^TA^{-1}\boldsymbol b$，可逆的 $P$ 保证最小点唯一。

    **结论**：定理成立。$\square$

两个常用推论。其一，对正定 $A$ 与任意向量 $\boldsymbol u,\boldsymbol v$，有 $(\boldsymbol u^T\boldsymbol v)^2\le(\boldsymbol u^TA\boldsymbol u)(\boldsymbol v^TA^{-1}\boldsymbol v)$：在 $A$-内积 $\langle\boldsymbol x,\boldsymbol y\rangle_A=\boldsymbol x^TA\boldsymbol y$ 下，$\boldsymbol u^T\boldsymbol v=\langle\boldsymbol u,A^{-1}\boldsymbol v\rangle_A$，再用 Cauchy–Schwarz 不等式即可。其二，$F(\boldsymbol x)=\frac12\boldsymbol x^TA\boldsymbol x+\boldsymbol b^T\boldsymbol x$ 的 Hessian 为 $A$，故它在 $\mathbb R^n$ 上凸当且仅当 $A$ 半正定，严格凸当且仅当 $A$ 正定；二阶判据见[凸函数](../../opt/convex-functions.md)。此外，Cholesky 分解把正定方程组化为两个三角方程组求解，数值实现见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)；$\boldsymbol x^TA\boldsymbol x\le1$ 在 $\boldsymbol y=P\boldsymbol x$（$A=P^TP$）下化为单位球，其体积为 $\omega_n/\sqrt{\det A}$。

## 例题

!!! example "例 2.1（配方法与惯性指数）"
    设 $Q(x_1,x_2,x_3)=2x_1x_2+2x_1x_3+2x_2x_3$。求 $Q$ 的标准形、规范形与惯性指数。

??? note "解答"
    令 $x_1=y_1+y_2$、$x_2=y_1-y_2$、$x_3=y_3$，则 $Q=2y_1^2-2y_2^2+4y_1y_3$。再令 $z_1=y_1+y_3$、$z_2=y_2$、$z_3=y_3$，得 $Q=2z_1^2-2z_2^2-2z_3^2$。因此标准形为 $2z_1^2-2z_2^2-2z_3^2$，规范形为 $u_1^2-u_2^2-u_3^2$（$u_i=\sqrt2 z_i$），正惯性指数 $p=1$，负惯性指数 $q=2$，符号差为 $-1$。$\square$

!!! example "例 2.2（顺序主子式判正定）"
    设 $A=\begin{pmatrix}2&t\\t&3\end{pmatrix}$。求使 $A$ 正定的 $t$ 的范围。

??? note "解答"
    顺序主子式为 $\Delta_1=2>0$、$\Delta_2=6-t^2$。由定理 5.1，$A$ 正定当且仅当 $6-t^2>0$，即 $|t|<\sqrt6$。此时两个特征值也均为正。$\square$

!!! example "例 2.3（Cholesky 分解）"
    设 $A=\begin{pmatrix}4&2\\2&5\end{pmatrix}$。求 $A$ 的 Cholesky 分解，并用它说明 $Q(\boldsymbol x)=\boldsymbol x^TA\boldsymbol x$ 正定。

??? note "解答"
    $A$ 的顺序主子式 $\Delta_1=4>0$、$\Delta_2=16>0$，故 $A$ 正定。设 $L=\begin{pmatrix}l_{11}&0\\l_{21}&l_{22}\end{pmatrix}$，比较 $LL^T=A$ 得 $l_{11}^2=4$、$l_{11}l_{21}=2$、$l_{21}^2+l_{22}^2=5$；取正对角元得 $l_{11}=2$、$l_{21}=1$、$l_{22}=2$，即 $L=\begin{pmatrix}2&0\\1&2\end{pmatrix}$。于是 $Q(\boldsymbol x)=\|L^T\boldsymbol x\|^2$；$L$ 可逆，故 $\boldsymbol x\ne0$ 时 $L^T\boldsymbol x\ne0$，$Q(\boldsymbol x)>0$。$\square$

## 习题

1. 判断 $Q(x_1,x_2,x_3)=2x_1^2+2x_2^2+2x_3^2-2x_1x_2-2x_2x_3-2x_1x_3$ 是否正定或半正定，并求其惯性指数。
2. 证明：若 $A$ 为正定实对称矩阵，则 $A^{-1}$ 正定，且 $A$ 的任意主子矩阵正定。
3. 设 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$、$\boldsymbol b=(1,1)^T$，求 $f(\boldsymbol x)=\boldsymbol x^TA\boldsymbol x+2\boldsymbol b^T\boldsymbol x$ 的最小值与取得点。

??? note "习题答案"
    **1.** $Q=(x_1-x_2)^2+(x_2-x_3)^2+(x_3-x_1)^2\ge0$，故 $Q$ 半正定；当 $x_1=x_2=x_3\ne0$ 时 $Q=0$，故不正定。令 $y_1=x_1-x_2$、$y_2=x_2-x_3$、$y_3=x_3-x_1$，则 $y_1+y_2+y_3=0$，故 $Q$ 的秩为 $2$，正惯性指数 $p=2$、负惯性指数 $q=0$。

    **2.** 由定理 5.1，$A$ 正定蕴涵存在可逆 $P$ 使 $A=P^TP$；于是 $A^{-1}=P^{-1}P^{-T}=(P^{-1})^TP^{-1}$ 也合同于单位矩阵，故正定。对任意主子矩阵，取坐标子空间上的限制：若 $\boldsymbol x$ 只在前述坐标上非零，则 $\boldsymbol x^TA\boldsymbol x>0$，故该主子矩阵正定。

    **3.** $A$ 的顺序主子式为 $2,3$，均正，故 $A$ 正定。$A^{-1}=\frac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$，$A^{-1}\boldsymbol b=\frac13(1,1)^T$。由定理 6.3，最小值点为 $\boldsymbol x=-A^{-1}\boldsymbol b=(-\frac13,-\frac13)^T$，最小值为 $-\boldsymbol b^TA^{-1}\boldsymbol b=-\frac23$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)
- 先修：[内积空间与谱定理](axler-inner-product.md)、[张量积与双线性型](roman-tensor.md)
- 相关：[体积、可逆性与特征多项式](axler-determinant-volume.md)、[特征值与上三角化](axler-eigenvalues.md)
- 后续：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)
- 应用：[凸函数](../../opt/convex-functions.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)
- 术语：[术语表（中英对照）](../../appendix/glossary.md)
