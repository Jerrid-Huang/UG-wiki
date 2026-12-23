# 二次型、合同变换与惯性定理

二次型是坐标的二次齐次函数；换一组坐标时矩阵作合同变换，因此问题化为实对称矩阵在合同关系下的分类。本页用配方法化出标准形与规范形，证明 Sylvester 惯性定理，并用特征值、顺序主子式与合同关系刻画正定矩阵。最后给出 Cholesky 分解与平方根，把正定二次型化为欧氏范数。

!!! tip "前置与后续"
    前置：[张量积与双线性型](roman-tensor.md)（二次型与极化恒等式）、[内积空间与谱定理](axler-inner-product.md)（实对称矩阵的正交对角化）。后续：数值实现见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)，凸性应用见[凸函数](../opt/convex-functions.md)。

## 1. 二次型与对称矩阵

设 $F$ 是特征不等于 $2$ 的数域，$\boldsymbol x=(x_1,\dots,x_n)^{\mathrm T}\in F^n$；本页记 $I$ 为单位矩阵、$O$ 为零矩阵。二次型与对称双线性型的一一对应（极化恒等式）见[张量积与双线性型](roman-tensor.md)；本页使用其坐标形式。

!!! abstract "定义 1.1（二次型）"
    设 $\operatorname{char}F\ne2$。形如 $Q(\boldsymbol x)=\sum_{1\le i\le j\le n}a_{ij}x_ix_j$ 的 $n$ 元二次齐次函数称为**二次型**（quadratic form），$a_{ij}\in F$。

!!! abstract "定理 1.1（对称矩阵表示的唯一性）"
    设 $\operatorname{char}F\ne2$，$Q$ 是 $F^n$ 上的二次型。则存在唯一的对称矩阵 $A\in F^{n\times n}$ 使

    $$Q(\boldsymbol x)=\boldsymbol x^{\mathrm T}A\boldsymbol x\qquad(\forall\boldsymbol x\in F^n).$$

??? note "证明"
    **要证**：满足条件的对称矩阵存在且唯一。

    **已知**：$Q$ 是二次齐次函数，$\operatorname{char}F\ne2$。

    **第一步（存在）**：写 $Q=\sum_i a_{ii}x_i^2+\sum_{i<j}b_{ij}x_ix_j$，令 $A$ 的对角元为 $a_{ii}$、非对角元 $a_{ij}=a_{ji}=b_{ij}/2$；则 $\boldsymbol x^{\mathrm T}A\boldsymbol x=Q(\boldsymbol x)$。

    **第二步（唯一）**：若对称矩阵 $A,B$ 都满足条件，令 $C=A-B$，则 $\boldsymbol x^{\mathrm T}C\boldsymbol x=0$ 对一切 $\boldsymbol x$ 成立。对任意 $\boldsymbol x,\boldsymbol y$，

    $$0=(\boldsymbol x+\boldsymbol y)^{\mathrm T}C(\boldsymbol x+\boldsymbol y)=2\boldsymbol x^{\mathrm T}C\boldsymbol y,$$

    由 $\operatorname{char}F\ne2$ 得 $\boldsymbol x^{\mathrm T}C\boldsymbol y=0$；取 $\boldsymbol x,\boldsymbol y$ 为第 $i,j$ 个标准单位向量得 $c_{ij}=0$，故 $C=O$，$A=B$。

    **结论**：表示存在且唯一。$\square$

以下称定理 1.1 中的 $A$ 为 $Q$ 的**矩阵**，$\operatorname{rank}A$ 为 $Q$ 的**秩**。若存在可逆矩阵 $P$ 使 $B=P^{\mathrm T}AP$，则称 $A$ 与 $B$ **合同**（congruence）；$\boldsymbol x=P\boldsymbol y$（$\boldsymbol y\in F^n$）称为**坐标变换**。合同变换保持对称性与秩，且 $Q(P\boldsymbol y)=\boldsymbol y^{\mathrm T}(P^{\mathrm T}AP)\boldsymbol y$。

合同关系是等价关系：自反性、对称性与传递性分别由 $P=I$、$P^{-1}$ 与矩阵乘积给出。

## 2. 配方法、标准形与规范形

化二次型为平方项之和最直接的办法是配方；在矩阵语言中，这相当于用合同变换逐个消去非对角元。下面的结果对任何特征不等于 $2$ 的域都成立。

!!! abstract "定理 2.1（配方法化对角形）"
    设 $\operatorname{char}F\ne2$，$A\in F^{n\times n}$ 对称，$r=\operatorname{rank}A$。则存在可逆矩阵 $P$ 使

    $$P^{\mathrm T}AP=\operatorname{diag}(d_1,\dots,d_r,0,\dots,0),\qquad d_i\in F\setminus\{0\}.$$

??? note "证明"
    **要证**：用合同变换把 $A$ 化为上述对角形。

    **已知**：$\operatorname{char}F\ne2$；$A$ 对称；合同变换保持秩；若 $A=O$ 则取 $P=I$ 即可，以下设 $A\ne O$。

    **第一步（有非零对角元）**：若某 $a_{ii}\ne0$，交换第 $1,i$ 行与第 $1,i$ 列使 $a_{11}\ne0$。作坐标变换

    $$x_1=y_1-\sum_{j=2}^n\frac{a_{1j}}{a_{11}}y_j,\qquad x_j=y_j\ (j\ge2),$$

    则二次型化为 $a_{11}y_1^2+Q_1(y_2,\dots,y_n)$，即存在可逆 $P_1$ 使 $P_1^{\mathrm T}AP_1=\operatorname{diag}(a_{11},A_1)$，其中 $A_1$ 对称；再对 $A_1$ 归纳。

    **第二步（对角元全为零）**：若所有 $a_{ii}=0$ 但 $A\ne O$，则某 $a_{ij}\ne0$（$i\ne j$）；交换行列使 $a_{12}\ne0$。令 $x_1=y_1+y_2$、$x_2=y_1-y_2$、$x_j=y_j$（$j\ge3$），则交叉项 $2a_{12}x_1x_2$ 变为 $2a_{12}(y_1^2-y_2^2)$，出现非零平方项。因 $\operatorname{char}F\ne2$，该变换可逆，化为第一步。

    **第三步（归纳终止）**：每次分出一个非零一维块，剩余块仍对称且阶数降低；合同变换保持秩，归纳至零块结束，得到所述对角形。

    **结论**：存在可逆 $P$ 使 $P^{\mathrm T}AP$ 为所述对角形。$\square$

称合同得到的对角矩阵为 $Q$ 的**标准形**（standard form），实数域上非零元为 $\pm1$ 的标准形为**规范形**（normal form）。

若分块对称矩阵 $A=\begin{pmatrix}A_{11}&A_{12}\\A_{12}^{\mathrm T}&A_{22}\end{pmatrix}$ 且 $A_{11}$ 可逆，则 $A$ 合同于 $\operatorname{diag}(A_{11},S)$，其中 $S=A_{22}-A_{12}^{\mathrm T}A_{11}^{-1}A_{12}$ 称为 **Schur 补**，且 $\det A=\det A_{11}\det S$（[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 6.2）；取 $A_{11}=a_{11}$ 正是配方法的一步。

!!! abstract "定理 2.2（实二次型的规范形）"
    设 $Q$ 是 $\mathbb R^n$ 上的二次型，$A$ 为其矩阵，$r=\operatorname{rank}A$。则存在非负整数 $p,q$ 与可逆实矩阵 $P$ 使

    $$P^{\mathrm T}AP=\operatorname{diag}(I_p,-I_q,O_{n-p-q}),\qquad p+q=r.$$

??? note "证明"
    **要证**：由对角形得到 $\pm1$ 规范形。

    **已知**：定理 2.1 给出 $P_0^{\mathrm T}AP_0=\operatorname{diag}(d_1,\dots,d_r,0,\dots,0)$，$d_i\ne0$。

    **第一步（归一化）**：令 $D=\operatorname{diag}(1/\sqrt{|d_1|},\dots,1/\sqrt{|d_r|},1,\dots,1)$，则 $D^{\mathrm T}\operatorname{diag}(d_1,\dots,d_r,0,\dots,0)D=\operatorname{diag}(d_1/|d_1|,\dots,d_r/|d_r|,0,\dots,0)$。

    **第二步（重排）**：用交换两行两列的合同变换把 $+1$ 排在前、$-1$ 排在后，得到 $\operatorname{diag}(I_p,-I_q,O_{n-p-q})$，其中 $p,q$ 是当前对角形中正、负元的个数；合同保持秩，故 $p+q=r$。

    **结论**：规范形存在。$\square$

若进一步要求坐标变换保持内积，则由[内积空间与谱定理](axler-inner-product.md)，存在正交矩阵 $U$ 使 $U^{\mathrm T}AU=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$；作 $\boldsymbol x=U\boldsymbol y$ 后 $Q(\boldsymbol y)=\sum_i\lambda_i y_i^2$，其中 $\lambda_i$ 是 $A$ 的特征值。一般合同变换不保持长度与角度，故合同分类与正交相似分类不同。

## 3. 惯性定理

标准形中的 $\pm1$ 个数会不会随合同变换改变？不会；证明的关键是把它刻画成使二次型恒正或恒负的子空间的最大维数。

!!! abstract "定义 3.1（惯性指数与符号差）"
    设 $Q$ 为 $\mathbb R^n$ 上的二次型，$A$ 为其矩阵。由定理 2.2，$Q$ 经坐标变换可化为

    $$Q(\boldsymbol y)=y_1^2+\cdots+y_p^2-y_{p+1}^2-\cdots-y_{p+q}^2,$$

    其中 $p,q$ 是与某个规范形对应的非负整数。$p$ 称为 $Q$ 的**正惯性指数**（positive index），$q$ 称为**负惯性指数**（negative index），$p-q$ 称为**符号差**（signature）；且 $p+q=\operatorname{rank}A$。

!!! abstract "定理 3.1（Sylvester 惯性定理）"
    设 $Q$ 为 $\mathbb R^n$ 上的二次型。则把 $Q$ 化为规范形的任意可逆坐标变换都给出相同的正、负惯性指数。进一步，两个实对称矩阵合同当且仅当它们有相同的秩与符号差。

??? note "证明"
    **要证**：正、负惯性指数与规范形的选取无关；实对称矩阵的合同类由秩与符号差决定。

    **已知**：规范形存在（定理 2.2）；合同变换保持秩（第 1 节）。

    **第一步（定义最大维数）**：令 $n_+(Q)$ 为满足 $Q(\boldsymbol w)>0$ 对一切非零 $\boldsymbol w\in W$ 成立的子空间 $W\le\mathbb R^n$ 的最大维数；类似地，令 $n_-(Q)$ 为满足 $Q(\boldsymbol w)<0$ 对一切非零 $\boldsymbol w\in W$ 成立的子空间的最大维数。

    **第二步（在规范形中计算）**：设 $Q$ 在坐标 $\boldsymbol y$ 下为 $y_1^2+\cdots+y_p^2-y_{p+1}^2-\cdots-y_{p+q}^2$。子空间 $\{y_{p+1}=\cdots=y_n=0\}$ 的维数为 $p$，其上非零向量使 $Q>0$，故 $n_+(Q)\ge p$。而 $U=\{y_1=\cdots=y_p=0\}$ 的维数为 $n-p$，其上 $Q\le0$；任一使 $Q>0$ 的子空间 $W$ 与 $U$ 只能交于 $0$，故 $\dim W\le n-\dim U=p$，于是 $n_+(Q)=p$。同理，取 $\{y_{p+1}=\cdots=y_{p+q}=0\}$（维数 $n-q$，其上 $Q\ge0$）得 $n_-(Q)=q$。

    **第三步（合同不变）**：若 $B=P^{\mathrm T}AP$，则 $B$ 对应的二次型 $Q_B(\boldsymbol y)=\boldsymbol y^{\mathrm T}B\boldsymbol y$ 满足 $Q_B(\boldsymbol y)=Q(P\boldsymbol y)$（其中 $Q(\boldsymbol x)=\boldsymbol x^{\mathrm T}A\boldsymbol x$）。由于 $\boldsymbol y\mapsto P\boldsymbol y$ 是线性同构，它把 $Q_B$ 恒正的子空间与 $Q$ 恒正的子空间一一对应，维数不变，故 $n_+,n_-$ 在合同下不变。于是任意规范形中的 $p=n_+(Q)$、$q=n_-(Q)$。

    **第四步（合同分类）**：若 $A,B$ 有相同的秩 $r$ 与符号差 $s$，则 $p=(r+s)/2$、$q=(r-s)/2$ 都由 $r,s$ 决定；由定理 2.2，$A,B$ 都合同于 $\operatorname{diag}(I_p,-I_q,O_{n-r})$，由合同关系的传递性得 $A$ 与 $B$ 合同。

    **结论**：惯性指数与规范形无关，合同类由秩与符号差决定。$\square$

几何上，$p$ 是使二次型恒正的子空间的最大维数，$q$ 是使二次型恒负的子空间的最大维数；这两个数把不定号二次型的正、负部分分开。

## 4. 正定与顺序主子式判别

正定性是惯性指数最直接的应用：二次型正定当且仅当 $p=n$；实际计算更常用特征值、顺序主子式与合同关系判别。

!!! abstract "定义 4.1（正定与半正定）"
    设 $A\in\mathbb R^{n\times n}$ 对称。若对一切非零 $\boldsymbol x\in\mathbb R^n$ 有 $\boldsymbol x^{\mathrm T}A\boldsymbol x>0$，称 $A$ **正定**（positive definite）；若对一切 $\boldsymbol x$ 有 $\boldsymbol x^{\mathrm T}A\boldsymbol x\ge0$，称 $A$ **半正定**（positive semidefinite）。二次型正定或半正定指其矩阵正定或半正定。

对 $A$ 的左上角 $k$ 阶子矩阵 $A_k$，称 $\Delta_k=\det A_k$ 为 $A$ 的第 $k$ 个**顺序主子式**（leading principal minor）。

!!! abstract "定理 4.1（正定性的等价刻画）"
    设 $A\in\mathbb R^{n\times n}$ 对称。下列等价：(1) $A$ 正定；(2) $A$ 的特征值全为正；(3) $A$ 的全部顺序主子式为正；(4) 存在可逆实矩阵 $P$ 使 $A=P^{\mathrm T}P$；(5) $A$ 合同于单位矩阵 $I_n$。

??? note "证明"
    **要证**：五条等价。

    **已知**：定理 3.1；实对称矩阵谱定理（[内积空间与谱定理](axler-inner-product.md)）；行列式等于特征值之积（[体积、可逆性与特征多项式](axler-determinant-volume.md)的定理 4.1）；第 2 节 Schur 补恒等式。

    **第一步（(1)⇔(5) 与 (1)⇔(4)）**：由定理 2.2 与定理 3.1，$A$ 合同于 $\operatorname{diag}(I_p,-I_q,O)$；二次型正定当且仅当 $p=n$（若 $q>0$ 或 $p+q<n$，取规范形中负坐标或零坐标方向的非零向量，均有 $Q\le0$），故 (1)⇔(5)。若 $A=P^{\mathrm T}P$ 且 $P$ 可逆，则 $\boldsymbol x^{\mathrm T}A\boldsymbol x=(P\boldsymbol x)^{\mathrm T}(P\boldsymbol x)>0$（$\boldsymbol x\ne0$），故 (4)⇒(1)；反之由 (5) 得 $A=P_0^{\mathrm T}IP_0=P_0^{\mathrm T}P_0$，故 (1)⇒(4)。

    **第二步（(1)⇔(2)）**：谱定理给出正交矩阵 $U$ 使 $A=U\operatorname{diag}(\lambda_1,\dots,\lambda_n)U^{\mathrm T}$，其中 $\lambda_i$ 是 $A$ 的特征值。令 $\boldsymbol y=U^{\mathrm T}\boldsymbol x$，则 $\boldsymbol x^{\mathrm T}A\boldsymbol x=\sum_i\lambda_i y_i^2$。若所有 $\lambda_i>0$，则 $\boldsymbol x\ne0$ 时 $\boldsymbol y\ne0$，故 $Q(\boldsymbol x)>0$；若某 $\lambda_j\le0$，取 $\lambda_j$ 对应的单位特征向量 $\boldsymbol v$，则 $Q(\boldsymbol v)=\lambda_j\le0$，故不正定。

    **第三步（(1)⇔(3)）**：(1)⇒(3)：若 $A$ 正定，则任一顺序主子矩阵 $A_k$ 正定（把 $\boldsymbol x$ 的后 $n-k$ 个分量取零），由第二步得 $A_k$ 的特征值全为正，故由行列式等于特征值之积得 $\Delta_k>0$。

    (3)⇒(1)：对 $n$ 归纳。$n=1$ 时 $\Delta_1=a_{11}>0$，结论成立。设 $n>1$，写 $A=\begin{pmatrix}A_{n-1}&\boldsymbol b\\\boldsymbol b^{\mathrm T}&a\end{pmatrix}$；由假设，$A_{n-1}$ 的前 $k$ 阶顺序主子式（$k<n$）就是 $A$ 的前 $k$ 阶顺序主子式，均为正，故由归纳假设 $A_{n-1}$ 正定。由第 2 节 Schur 补恒等式，$A$ 合同于 $\operatorname{diag}(A_{n-1},s)$，其中 $s=a-\boldsymbol b^{\mathrm T}A_{n-1}^{-1}\boldsymbol b$；由分块行列式公式，$\det A=\det A_{n-1}s$，故 $s=\Delta_n/\Delta_{n-1}>0$。由归纳假设与已证的 (1)⇒(5)，$A_{n-1}$ 合同于 $I_{n-1}$；又 $s>0$，故 $\operatorname{diag}(A_{n-1},s)$ 合同于 $I_n$，于是 $A$ 合同于 $I_n$，由 (1)⇔(5) 得 $A$ 正定。

    **结论**：五条等价。$\square$

由定理 3.1，$A$ 半正定当且仅当 $q=0$，即 $A$ 合同于 $\operatorname{diag}(I_r,O)$（$r=\operatorname{rank}A$）；由谱定理，这也等价于 $A$ 的特征值均非负。半正定不能只用顺序主子式判断：$\operatorname{diag}(0,-1)$ 的顺序主子式均非负，但它不半正定。

## 5. Cholesky 分解与平方根

正定矩阵可以作 Cholesky 分解与平方根；前者把正定方程组化为三角方程组，后者把正定二次型写成欧氏范数。

!!! abstract "定理 5.1（Cholesky 分解）"
    设 $A$ 为 $n$ 阶实对称正定矩阵。则存在唯一的对角元为正的下三角实矩阵 $L$ 使 $A=LL^{\mathrm T}$。

??? note "证明"
    **要证**：正定矩阵 $A$ 有唯一分解 $A=LL^{\mathrm T}$，$L$ 下三角且对角元为正。

    **已知**：定理 4.1 的顺序主子式判据；第 2 节 Schur 补恒等式；归纳法。

    **第一步（存在）**：$n=1$ 时取 $L=(\sqrt{a_{11}})$。设 $n>1$，写 $A=\begin{pmatrix}A_{n-1}&\boldsymbol b\\\boldsymbol b^{\mathrm T}&a\end{pmatrix}$。由定理 4.1，$A_{n-1}$ 正定，故由归纳假设 $A_{n-1}=L_{n-1}L_{n-1}^{\mathrm T}$。令 $\boldsymbol\ell=L_{n-1}^{-1}\boldsymbol b$、$s=a-\boldsymbol b^{\mathrm T}A_{n-1}^{-1}\boldsymbol b$；由 Schur 补公式，$s=\Delta_n/\Delta_{n-1}>0$。令

    $$L=\begin{pmatrix}L_{n-1}&O\\\boldsymbol\ell^{\mathrm T}&\sqrt{s}\end{pmatrix},$$

    则直接相乘得 $LL^{\mathrm T}=A$。

    **第二步（唯一）**：若 $A=LL^{\mathrm T}=MM^{\mathrm T}$ 都满足条件，则 $N=M^{-1}L$ 是下三角矩阵，对角元为正，且 $NN^{\mathrm T}=I$。下三角的正交矩阵必为对角矩阵且对角元为 $\pm1$，故 $N=I$，即 $L=M$。

    **结论**：Cholesky 分解存在且唯一。$\square$

!!! abstract "定理 5.2（平方根）"
    设 $A$ 为 $n$ 阶实对称半正定矩阵。则存在唯一的半正定对称矩阵 $B$ 使 $B^2=A$；若 $A$ 正定，则 $B$ 也正定。

??? note "证明"
    **要证**：存在唯一的半正定平方根。

    **已知**：谱定理 $A=U\operatorname{diag}(\lambda_i)U^{\mathrm T}$，$U$ 正交，$\lambda_i\ge0$（正定时 $\lambda_i>0$）。

    **第一步（存在）**：令 $B=U\operatorname{diag}(\sqrt{\lambda_i})U^{\mathrm T}$；则 $B$ 实对称，且对 $\boldsymbol x\ne0$，$\boldsymbol x^{\mathrm T}B\boldsymbol x=\sum_i\sqrt{\lambda_i}(U^{\mathrm T}\boldsymbol x)_i^2\ge0$（正定时 $>0$），故 $B$ 半正定（正定时正定），且 $B^2=U\operatorname{diag}(\lambda_i)U^{\mathrm T}=A$。

    **第二步（唯一）**：设 $C$ 是半正定对称矩阵且 $C^2=A$。由 $CA=C^3=AC$，$C$ 保持 $A$ 的特征空间 $E_\lambda=\{\boldsymbol v:A\boldsymbol v=\lambda\boldsymbol v\}$：若 $A\boldsymbol v=\lambda\boldsymbol v$，则 $A(C\boldsymbol v)=C(A\boldsymbol v)=\lambda C\boldsymbol v$。在 $E_\lambda$ 上 $C^2=\lambda I$；$C$ 对称半正定，故在该空间上其特征值非负，只能取 $\sqrt{\lambda}$（$\lambda>0$），而 $\lambda=0$ 时 $C$ 对称且 $C^2=0$ 迫使 $C=0$。因此 $C$ 与 $B$ 在每个 $A$ 的特征空间上相等，$C=B$。

    **结论**：平方根存在且唯一。$\square$

由定理 4.1，正定 $A$ 合同于 $I_n$，故可逆。设 $\boldsymbol b\in\mathbb R^n$，则 $f(\boldsymbol x)=\frac12\boldsymbol x^{\mathrm T}A\boldsymbol x+\boldsymbol b^{\mathrm T}\boldsymbol x$ 的 Hessian 矩阵（二阶偏导数矩阵）为 $A$，其凸性判据见[凸函数](../opt/convex-functions.md)；Cholesky 分解把 $A\boldsymbol x=\boldsymbol b$ 化为两个三角方程组，数值实现见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)。

## 例题

!!! example "例 1.1（配方法与惯性指数）"
    设 $Q(x_1,x_2,x_3)=2x_1x_2+2x_1x_3+2x_2x_3$。求 $Q$ 的标准形、规范形与惯性指数。

??? note "解答"
    令 $x_1=y_1+y_2$、$x_2=y_1-y_2$、$x_3=y_3$，则 $Q=2y_1^2-2y_2^2+4y_1y_3$。再令 $z_1=y_1+y_3$、$z_2=y_2$、$z_3=y_3$，得 $Q=2z_1^2-2z_2^2-2z_3^2$，两次代换均可逆。故标准形为 $2z_1^2-2z_2^2-2z_3^2$；令 $u_i=\sqrt2 z_i$ 得规范形 $u_1^2-u_2^2-u_3^2$，正惯性指数 $p=1$，负惯性指数 $q=2$，符号差 $p-q=-1$。

!!! example "例 1.2（正定判定与 Cholesky 分解）"
    设 $A=\begin{pmatrix}2&t\\t&3\end{pmatrix}$。求使 $A$ 正定的 $t$ 的范围；当 $t=1$ 时求 $A$ 的 Cholesky 分解。

??? note "解答"
    $A$ 的顺序主子式为 $\Delta_1=2>0$、$\Delta_2=6-t^2$；由定理 4.1，$A$ 正定当且仅当 $6-t^2>0$，即 $|t|<\sqrt6$。当 $t=1$ 时 $A=\begin{pmatrix}2&1\\1&3\end{pmatrix}$。设 $L=\begin{pmatrix}l_{11}&0\\l_{21}&l_{22}\end{pmatrix}$，比较 $LL^{\mathrm T}=A$ 得 $l_{11}^2=2$、$l_{11}l_{21}=1$、$l_{21}^2+l_{22}^2=3$；取正对角元得 $l_{11}=\sqrt2$、$l_{21}=1/\sqrt2$、$l_{22}=\sqrt{5/2}$，故 $L=\begin{pmatrix}\sqrt2&0\\1/\sqrt2&\sqrt{5/2}\end{pmatrix}$，直接验算 $LL^{\mathrm T}=A$。

## 习题

1. 判断 $Q(x_1,x_2,x_3)=2x_1^2+2x_2^2+2x_3^2-2x_1x_2-2x_2x_3-2x_1x_3$ 是否正定或半正定，并求其惯性指数。
2. 设 $A=(a_{ij})\in\mathbb R^{n\times n}$ 正定对称。证明：$A^{-1}$ 正定；对任意非空指标集 $I\subseteq\{1,\dots,n\}$，子矩阵 $B=(a_{ij})_{i,j\in I}$ 正定。

??? note "习题答案"
    **1.** $Q=(x_1-x_2)^2+(x_2-x_3)^2+(x_3-x_1)^2\ge0$，且 $x_1=x_2=x_3\ne0$ 时 $Q=0$，故 $Q$ 半正定但不正定。令 $y_1=x_1-x_2$、$y_2=x_2-x_3$，则 $y_3=x_3-x_1=-(y_1+y_2)$，于是 $Q=y_1^2+y_2^2+(y_1+y_2)^2=2(y_1^2+y_1y_2+y_2^2)$；其矩阵 $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ 的顺序主子式为 $2,3$，故正定，所以 $Q$ 的秩为 $2$，正惯性指数 $p=2$、负惯性指数 $q=0$。

    **2.** 由定理 4.1，$A$ 正定蕴涵 $A=P^{\mathrm T}P$（$P$ 可逆）。于是 $A^{-1}=P^{-1}(P^{-1})^{\mathrm T}$；令 $R=(P^{-1})^{\mathrm T}$，则 $A^{-1}=R^{\mathrm T}R$，由定理 4.1 的 (4)⇒(1) 知 $A^{-1}$ 正定。对任意 $\boldsymbol y\in\mathbb R^{|I|}\setminus\{0\}$，把 $\boldsymbol y$ 的坐标按指标 $I$ 放回得 $\boldsymbol x\in\mathbb R^n\setminus\{0\}$，则 $\boldsymbol y^{\mathrm T}B\boldsymbol y=\boldsymbol x^{\mathrm T}A\boldsymbol x>0$，故 $B$ 正定。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[内积空间与谱定理](axler-inner-product.md)、[张量积与双线性型](roman-tensor.md)
- 后续：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[凸函数](../opt/convex-functions.md)
- 对照：[体积、可逆性与特征多项式](axler-determinant-volume.md)、[特征值与上三角化](axler-eigenvalues.md)；术语见[术语表（中英对照）](../../appendix/glossary.md)
