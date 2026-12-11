# 体积、可逆性与特征多项式

本页回答「行列式这个数到底在测什么」：先说明它给出可逆性判别（一个定性问题变成一个数是否为零），再说明它的绝对值是线性映射对体积的伸缩因子、其符号记录取向是否翻转，最后说明在复空间上它等于全部特征值之积，由此得到特征多项式。

!!! tip "前置与后续"
    前置：[行列式的定义与性质](axler-determinant-definition.md)（$\det T$ 的定义、置换公式、三角矩阵与乘性）、[多线性形式、交错形式与置换](axler-determinant-multilinear.md)（交错形式、推论 4.1）、[内积空间与谱定理](axler-inner-product.md)（正交特征基、正算子）、[特征值与上三角化](axler-eigenvalues.md)（特征值、上三角矩阵）。后续：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)给出体积因子的另一算法，[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)从特征多项式出发。

## 1. 可逆性判别

!!! abstract "定理 1.1（可逆当且仅当行列式非零）"
    设 $T\in\mathcal{L}(V)$。则 $T$ 可逆当且仅当 $\det T\neq0$；此时 $\det(T^{-1})=1/\det T$。对 $n\times n$ 方阵 $A$，$A$ 可逆当且仅当 $\det A\neq0$，且 $\det(A^{-1})=1/\det A$。

??? note "证明"
    **要证**：$T$ 可逆当且仅当 $\det T\neq0$，且可逆时 $\det(T^{-1})=1/\det T$。

    **已知**：定义 1.1（$\det$ 的定义，见[行列式的定义与性质](axler-determinant-definition.md)）与 $\det I=1$；[行列式的定义与性质](axler-determinant-definition.md)的定理 3.2（乘性）；[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 3.1（线性相关组上取零）与推论 4.1（非零交错形式识别基）。

    **第一步（必要性）**：若 $T$ 可逆，则 $TT^{-1}=I$，由乘性 $1=\det I=(\det T)(\det T^{-1})$，故 $\det T\neq0$。

    **第二步（充分性，先证单射）**：设 $\det T\neq0$ 且 $Tv=0$。若 $v\neq0$，把 $v$ 扩充成基 $v,e_2,\dots,e_n$，取非零 $\alpha\in V^{(n)}_{\mathrm{alt}}$，由推论 4.1 有 $\alpha(v,e_2,\dots,e_n)\neq0$。

    **第三步（比较两式得矛盾）**：由[行列式的定义与性质](axler-determinant-definition.md)的定义 1.1，$\alpha(Tv,Te_2,\dots,Te_n)=(\det T)\alpha(v,e_2,\dots,e_n)\neq0$；但 $Tv=0$ 使左边第一个位置为零向量，由多线性性 $\alpha(0,Te_2,\dots,Te_n)=0\cdot\alpha(e_1,Te_2,\dots,Te_n)=0$，矛盾。故 $\ker T=\{0\}$。

    **第四步（由单射得可逆与逆的行列式）**：有限维空间上的单射线性映射维数不变，故 $T$ 是双射、可逆；再由第一步的等式 $\det(T^{-1})=1/\det T$ 得逆的行列式。矩阵情形取标准基下对应的算子。

    **结论**：$T$ 可逆当且仅当 $\det T\neq0$。$\square$

定理 1.1 把「解 $Tx=0$ 是否只有零解」这种定性问题换成了「一个数是否为零」，这也是后面用秩、用消去法判定可逆性的出发点。注意它只说「非零」，没有说「等于 $1$」：$\det T$ 的具体数值与体积有关，见下面两节。

## 2. $\lvert\det T\rvert$ 与奇异值

!!! abstract "定理 2.1（$\lvert\det T\rvert$ 等于奇异值之积）"
    设 $V$ 是内积空间，$T\in\mathcal{L}(V)$，$s_1,\dots,s_n$ 是 $T$ 的奇异值（$T^*T$ 的特征值的非负平方根，计重数）。则 $\lvert\det T\rvert=\sqrt{\det(T^*T)}=s_1\cdots s_n$。

??? note "证明"
    **要证**：$\lvert\det T\rvert=\sqrt{\det(T^*T)}=s_1\cdots s_n$。

    **已知**：$\det(AB)=(\det A)(\det B)$（[行列式的定义与性质](axler-determinant-definition.md)的定理 3.2）；$\det(T^*)=\overline{\det T}$（取正交基，$T^*$ 的矩阵是 $T$ 的矩阵的共轭转置；把置换公式的和按置换的逆重排，符号不变，故转置不改变行列式）；$T^*T$ 是正算子，故有正交特征基，特征值为 $s_k^2$（谱定理，见[内积空间与谱定理](axler-inner-product.md)）。

    **第一步**：$\lvert\det T\rvert^2=(\det T)\overline{(\det T)}=(\det T)(\det T^*)=\det(T^*T)$。

    **第二步**：取 $T^*T$ 的正交特征基 $e_1,\dots,e_n$（特征值 $s_k^2$），由[行列式的定义与性质](axler-determinant-definition.md)的定义 1.1 与多线性性，$\alpha(T^*Te_1,\dots,T^*Te_n)=s_1^2\cdots s_n^2\,\alpha(e_1,\dots,e_n)$，故 $\det(T^*T)=s_1^2\cdots s_n^2$。

    **结论**：开方得 $\lvert\det T\rvert=\sqrt{\det(T^*T)}=s_1\cdots s_n$。$\square$

奇异值全是非负数，所以定理 2.1 立刻说明 $\lvert\det T\rvert\ge0$ 且「$\det T$ 为零 $\iff$ 某个奇异值为零 $\iff$ 不可逆」，与定理 1.1 一致。定理 2.1 还给出了算法：求 $T^*T$ 的特征值再开方，比直接算行列式稳得多。

## 3. 体积按 $\lvert\det T\rvert$ 伸缩

行列式的绝对值有一个不依赖坐标的解释：它是线性映射对体积的伸缩比。这既解释了多元微积分换元公式里为什么出现 $\lvert\det\rvert$，也解释了 $\det T$ 的符号——它记录取向是否被翻转。

二维的情形可以完全手算：$T$ 把单位正方形映成边长是 $T e_1$、$T e_2$ 的平行四边形，其面积按二阶展开式是 $\lvert\det T\rvert$；$n$ 维时把单位立方体切成许多小方体、让每个小方体足够小，$T$ 在其上近似线性，逐块求和并取极限就得到定理 3.1。

!!! abstract "定理 3.1（体积按 $\lvert\det T\rvert$ 伸缩）"
    设 $T\in\mathcal{L}(\mathbb{R}^n)$，$\Omega\subseteq\mathbb{R}^n$，则 $\operatorname{volume}T(\Omega)=\lvert\det T\rvert\cdot\operatorname{volume}\Omega$。

??? note "证明"
    **要证**：每个可测集的体积在 $T$ 下乘以 $\lvert\det T\rvert$。

    **已知**：奇异值分解 $T=U\Sigma V^*$，其中 $U,V$ 是正交算子、$\Sigma$ 关于标准基是对角矩阵 $\operatorname{diag}(s_1,\dots,s_n)$（见[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)）；定理 2.1。

    **第一步（正交变换保体积）**：正交算子保内积，把集合变成全等的集合，体积不变。故 $\operatorname{volume}T(\Omega)=\operatorname{volume}\Sigma(\Omega')$，其中 $\Omega'=V^*\Omega$。

    **第二步（对角算子按坐标拉伸）**：$\Sigma$ 把第 $k$ 个坐标乘以 $s_k$。对长方体这是各方向上的独立缩放，体积乘 $s_1\cdots s_n$；对一般可测集，用长方体覆盖并以极限或多元换元公式传递该结论。

    **结论**：由定理 2.1，$s_1\cdots s_n=\lvert\det T\rvert$，故 $\operatorname{volume}T(\Omega)=\lvert\det T\rvert\operatorname{volume}\Omega$。$\square$

定理 3.1 说的是「绝对值」；$\det T$ 的符号不含在体积里，它记录的是取向：$\det T>0$ 时基的取向被保持，$\det T<0$ 时被翻转，而 $\det T=0$ 时 $T(\Omega)$ 落在低维子空间里、体积为零。这也说明为什么换元公式里必须写 $\lvert\det\rvert$：雅可比行列式的符号只影响积分的取向，不影响面积的大小。

## 4. 特征值之积与特征多项式

!!! abstract "定理 4.1（复空间上行列式等于特征值之积）"
    设 $\mathbb{F}=\mathbb{C}$，$T\in\mathcal{L}(V)$。则 $\det T$ 等于 $T$ 的全部特征值之积，每个特征值按重数计。

??? note "证明"
    **要证**：$\det T=\lambda_1\cdots\lambda_n$（重数计），其中 $n=\dim V$。

    **已知**：复空间上存在基 $e_1,\dots,e_n$ 使 $T$ 的矩阵上三角，对角元恰为全部特征值（[特征值与上三角化](axler-eigenvalues.md)的定理 5.2）；[行列式的定义与性质](axler-determinant-definition.md)的定理 3.1（上三角行列式）与定义 1.1；[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的推论 4.1。

    **第一步**：在这组基下 $Te_k=\sum_{j\le k}b_{j,k}e_j$，其中 $b_{k,k}=\lambda_k$。由[行列式的定义与性质](axler-determinant-definition.md)的定义 1.1 有 $\alpha(Te_1,\dots,Te_n)=(\det T)\alpha(e_1,\dots,e_n)$。

    **第二步**：对 $Te_1,\dots,Te_n$ 用展开公式，只有对所有 $k$ 满足 $j_k\le k$ 的置换才有非零贡献；这样的置换只能是 $(1,\dots,n)$，贡献为 $\lambda_1\cdots\lambda_n\,\alpha(e_1,\dots,e_n)$。取非零 $\alpha$，由推论 4.1 有 $\alpha(e_1,\dots,e_n)\neq0$。

    **结论**：比较两式得 $\det T=\lambda_1\cdots\lambda_n$。$\square$

!!! abstract "定义 4.1（特征多项式）"
    设 $T\in\mathcal{L}(V)$。多项式 $z\mapsto\det(zI-T)$ 称为 $T$ 的**特征多项式**（characteristic polynomial）；$\lambda$ 是 $T$ 的特征值当且仅当 $\det(\lambda I-T)=0$。

在 $\mathbb{C}$ 上，对每个固定的 $z$ 把定理 4.1 用于算子 $zI-T$：它的特征值是 $z-\lambda_k$（重数 $d_k$ 照旧），故 $\det(zI-T)=\prod_k(z-\lambda_k)^{d_k}$，特征多项式是首一的 $\dim V$ 次多项式，其零点恰为特征值。展开时 $z^{\dim V}$ 的系数是 $1$，常数项是 $(-1)^{\dim V}\det T$，$z^{\dim V-1}$ 的系数是 $-\operatorname{trace}T$（见[特征值与上三角化](axler-eigenvalues.md)）。$\det$ 与迹还分别给出最低次与次低次系数（相差符号），这也是人们常用它们检查数值结果的缘故。

## 例题

!!! example "例 1（置换公式、符号与体积）"
    设 $A=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-1\end{pmatrix}$。求 $\det A$，并把 $A$ 看成 $\mathbb{R}^3$ 上的算子说明其几何意义。

??? note "解答"
    置换公式中的项 $A_{j_1,1}A_{j_2,2}A_{j_3,3}$ 只有每列都取到非零元才贡献：第 $1$ 列只有 $A_{2,1}=1$，第 $2$ 列只有 $A_{1,2}=1$，第 $3$ 列只有 $A_{3,3}=-1$，故唯一非零项对应 $(j_1,j_2,j_3)=(2,1,3)$，其符号为 $-1$（只有 $(1,2)$ 一对乱序）。于是 $\det A=(-1)\cdot1\cdot1\cdot(-1)=-1$。

    几何上 $A$ 交换前两个坐标、把第三个坐标反号，单位立方体仍被映成单位立方体：$\lvert\det A\rvert=1$ 对应体积不变（定理 3.1），$\det A<0$ 表示取向被翻转。若把 $A$ 换成 $\operatorname{diag}(2,3,4)$，则 $\det=24$，单位立方体的像体积为 $24$，与定理 3.1 一致。$\square$

## 习题

1. 设 $T\in\mathcal{L}(\mathbb{R}^2)$，$T(x,y)=(3x,2y)$，$\Omega$ 是单位圆盘。求 $\operatorname{volume}T(\Omega)$，并用两种方式核对答案。
2. 设 $A$ 是 $n\times n$ 矩阵，其第 $p$ 行与第 $q$ 行相同（$p\neq q$）。证明 $\det A=0$。
3. 设 $T\in\mathcal{L}(\mathbb{C}^3)$ 关于某组基的矩阵是上三角矩阵，对角元为 $2,-1,4$。求 $\det T$ 与 $\det(zI-T)$ 的常数项。

??? note "习题答案"
    **1.** $\mathcal{M}(T)=\operatorname{diag}(3,2)$，故 $\det T=6$，由定理 3.1 得 $\operatorname{volume}T(\Omega)=6\pi$。另一路线：$T^*T=\operatorname{diag}(9,4)$，奇异值为 $3,2$，其积 $6=\lvert\det T\rvert$（定理 2.1），两者一致。

    **2.** 由[行列式的定义与性质](axler-determinant-definition.md)的命题 4.1(a)，交换这两行得 $A'$ 且 $\det A'=-\det A$；但这两行相同，交换后矩阵不变，即 $A'=A$，故 $\det A=-\det A$，在 $\mathbb{R}$ 或 $\mathbb{C}$ 上得 $\det A=0$。等价地看列向量的行列式：把 $A$ 的行看成函数对列的作用，得到同一个结论，由[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 3.1，同样的两行使置换公式贡献两两相消。

    **3.** 由上三角矩阵的行列式（[行列式的定义与性质](axler-determinant-definition.md)的定理 3.1）与定理 4.1，$\det T=2\cdot(-1)\cdot4=-8$；特征多项式为 $(z-2)(z+1)(z-4)$，其常数项是 $z=0$ 处的值 $(-2)(1)(-4)=8$，它等于 $\det(-T)=(-1)^3\det T=8$。

## 相关页面

- 先修：[行列式的定义与性质](axler-determinant-definition.md)（定义、置换公式、三角矩阵与乘性）、[多线性形式、交错形式与置换](axler-determinant-multilinear.md)（交错形式与一维性）
- 先修：[内积空间与谱定理](axler-inner-product.md)（正交特征基、正算子）、[特征值与上三角化](axler-eigenvalues.md)（特征值、上三角矩阵）
- 计算：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)（体积因子与奇异值）、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)（特征多项式的求根路线）
- 应用：[图矩阵与图空间](../../graph/graph-matrix.md)（矩阵树定理中的行列式计数）
- 术语：[术语表（中英对照）](../../appendix/glossary.md)
