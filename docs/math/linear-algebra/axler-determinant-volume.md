# 体积、可逆性与特征多项式

本页回答「行列式这个数在测什么」：先把它接到可逆性判别，再解释 $\lvert\det T\rvert$ 是体积伸缩因子、符号记录取向。最后在复空间上把 $\det T$ 写成全部特征值之积，由此引出特征多项式。

!!! tip "前置与后续"
    前置：[行列式的定义与性质](axler-determinant-definition.md)（$\det T$ 的定义、置换公式、上三角矩阵与乘性）、[多线性形式、交错形式与置换](axler-determinant-multilinear.md)（交错形式、推论 4.1）。后续：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)（体积因子与奇异值）、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)（特征多项式的求根路线）。

## 1. 可逆性判别

!!! abstract "定理 1.1（可逆当且仅当行列式非零）"
    设 $V$ 是有限维向量空间，$T\in\mathcal{L}(V)$。则 $T$ 可逆当且仅当 $\det T\neq0$；此时 $\det(T^{-1})=1/\det T$。对 $n\times n$ 方阵 $A$，$A$ 可逆当且仅当 $\det A\neq0$，且 $\det(A^{-1})=1/\det A$。

??? note "证明"
    **要证**：$T$ 可逆当且仅当 $\det T\neq0$，且此时 $\det(T^{-1})=1/\det T$。

    **已知**：$\det$ 的定义与 $\det I=1$（[行列式的定义与性质](axler-determinant-definition.md)的定义 1.1）；乘性（同页定理 3.2）；[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 3.1 与推论 4.1。

    **第一步（必要性）**：若 $T$ 可逆，则 $TT^{-1}=I$，由乘性 $1=\det I=(\det T)(\det T^{-1})$，故 $\det T\neq0$。

    **第二步（充分性）**：设 $\det T\neq0$ 且 $Tv=0$。若 $v\neq0$，记 $n=\dim V$，把 $v$ 扩充成基 $v,e_2,\dots,e_n$，取非零 $\alpha\in V^{(n)}_{\mathrm{alt}}$；由推论 4.1 有 $\alpha(v,e_2,\dots,e_n)\neq0$。由定义 1.1，$\alpha(Tv,Te_2,\dots,Te_n)=(\det T)\alpha(v,e_2,\dots,e_n)\neq0$；但 $Tv=0$ 使左边为零，矛盾。故 $v=0$，即 $T$ 单射。

    **第三步（可逆与逆的行列式）**：有限维空间上的单射线性映射是双射，故 $T$ 可逆；再由第一步的等式得 $\det(T^{-1})=1/\det T$。矩阵情形取标准基下的算子。

    **结论**：$T$ 可逆当且仅当 $\det T\neq0$。$\square$

定理 1.1 把「$Tx=0$ 是否只有零解」这个定性问题换成了「一个数是否为零」；它只回答非零与否，数值大小是下一节的体积因子。

## 2. $\lvert\det T\rvert$ 与奇异值

!!! abstract "定理 2.1（$\lvert\det T\rvert$ 等于奇异值之积）"
    设 $V$ 是有限维内积空间，$T\in\mathcal{L}(V)$，$T^*$ 是 $T$ 的伴随（[内积空间与谱定理](axler-inner-product.md)的定义 4.1），$s_1,\dots,s_n$ 是 $T$ 的奇异值（singular value，即 $T^*T$ 的特征值的非负平方根，计重数，$n=\dim V$）。则 $\lvert\det T\rvert=\sqrt{\det(T^*T)}=s_1\cdots s_n$。

??? note "证明"
    **要证**：$\lvert\det T\rvert=\sqrt{\det(T^*T)}=s_1\cdots s_n$。

    **已知**：乘性（[行列式的定义与性质](axler-determinant-definition.md)的定理 3.2）；置换公式与上三角矩阵的行列式（同页定理 2.2、定理 3.1）；谱定理（[内积空间与谱定理](axler-inner-product.md)的定理 4.1）。

    **第一步（把模平方写成行列式）**：取标准正交基，$T^*$ 的矩阵是 $T$ 的共轭转置；由置换公式得 $\det(T^*)=\overline{\det T}$。于是 $\lvert\det T\rvert^2=(\det T)\overline{(\det T)}=(\det T)(\det T^*)=\det(T^*T)$。

    **第二步（用正交特征基算行列式）**：$T^*T$ 自伴，由谱定理取标准正交特征基 $e_1,\dots,e_n$，特征值为 $s_1^2,\dots,s_n^2$。在这组基下 $T^*T$ 的矩阵为 $\operatorname{diag}(s_1^2,\dots,s_n^2)$，由上三角矩阵的行列式得 $\det(T^*T)=s_1^2\cdots s_n^2$。

    **结论**：开方得 $\lvert\det T\rvert=\sqrt{\det(T^*T)}=s_1\cdots s_n$。$\square$

奇异值全为非负，因此定理 2.1 也说明了「$\det T=0$ 当且仅当某个奇异值为零」。计算上先求 $T^*T$ 的特征值再开方，比直接展开行列式稳定。

## 3. 体积按 $\lvert\det T\rvert$ 伸缩

行列式绝对值的坐标无关意义是体积伸缩比；下面用奇异值分解把 $T$ 拆成「正交—对角缩放—正交」。

!!! abstract "定理 3.1（体积按 $\lvert\det T\rvert$ 伸缩）"
    设 $T\in\mathcal{L}(\mathbb{R}^n)$，$\Omega\subseteq\mathbb{R}^n$ 为可测集，则 $\operatorname{volume}T(\Omega)=\lvert\det T\rvert\cdot\operatorname{volume}\Omega$。

??? note "证明"
    **要证**：对一切可测集 $\Omega$ 有 $\operatorname{volume}T(\Omega)=\lvert\det T\rvert\cdot\operatorname{volume}\Omega$。

    **已知**：奇异值分解（[内积空间与谱定理](axler-inner-product.md)的定理 6.1）给出 $T=U\Sigma V^{\mathrm T}$，其中 $U,V$ 是正交算子、$\Sigma$ 关于标准基是对角矩阵 $\operatorname{diag}(s_1,\dots,s_n)$；定理 2.1。

    **第一步（正交变换保体积）**：正交算子保内积，把集合变成全等集合，故不改变体积。于是 $\operatorname{volume}T(\Omega)=\operatorname{volume}\Sigma(\Omega')$，其中 $\Omega'=V^{\mathrm T}\Omega$ 是可测集。

    **第二步（对角算子按坐标缩放）**：$\Sigma$ 把第 $k$ 个坐标乘以 $s_k$。长方体在此缩放下体积乘 $s_1\cdots s_n$；一般可测集由长方体覆盖取极限，得到同一结论。

    **结论**：由定理 2.1，$s_1\cdots s_n=\lvert\det T\rvert$，故 $\operatorname{volume}T(\Omega)=\lvert\det T\rvert\cdot\operatorname{volume}\Omega$。$\square$

定理 3.1 只含绝对值；符号记录取向：$\det T>0$ 保持取向，$\det T<0$ 翻转，$\det T=0$ 时像落在低维子空间、体积为零。这正是多元换元公式里写 $\lvert\det\rvert$ 的原因。

## 4. 特征值之积与特征多项式

!!! abstract "定理 4.1（复空间上行列式等于特征值之积）"
    设 $V$ 是有限维复向量空间，$T\in\mathcal{L}(V)$。则 $\det T$ 等于 $T$ 的全部特征值之积，每个特征值按重数计。

??? note "证明"
    **要证**：$\det T=\lambda_1\cdots\lambda_n$，其中 $\lambda_1,\dots,\lambda_n$ 是 $T$ 的全部特征值（计重数），$n=\dim V$。

    **已知**：复向量空间上的算子可上三角化（[特征值与上三角化](axler-eigenvalues.md)的推论 5.1）；上三角矩阵的行列式等于对角元之积（[行列式的定义与性质](axler-determinant-definition.md)的定理 3.1）；上三角矩阵的对角元恰为全部特征值（[特征值与上三角化](axler-eigenvalues.md)的定理 5.2）。

    **第一步（取上三角基）**：由推论 5.1，取基使 $T$ 的矩阵 $B$ 为上三角，对角元记为 $\lambda_1,\dots,\lambda_n$。

    **第二步（计算行列式）**：由定理 5.2，这 $n$ 个数就是 $T$ 的全部特征值（计重数）；由定理 3.1，$\det T=\det B=\lambda_1\cdots\lambda_n$。

    **结论**：$\det T$ 等于全部特征值之积。$\square$

!!! abstract "定义 4.1（特征多项式）"
    设 $V$ 是有限维向量空间，$T\in\mathcal{L}(V)$。多项式 $z\mapsto\det(zI-T)$ 称为 $T$ 的**特征多项式**（characteristic polynomial）；$\lambda$ 是 $T$ 的特征值当且仅当 $\det(\lambda I-T)=0$。

在 $\mathbb{C}$ 上把定理 4.1 用于 $zI-T$：它的特征值是 $z-\lambda_k$，故 $\det(zI-T)=\prod_k(z-\lambda_k)^{d_k}$，其中 $d_k$ 是重数。这是首一的 $\dim V$ 次多项式，常数项为 $(-1)^{\dim V}\det T$，$z^{\dim V-1}$ 的系数为 $-\operatorname{trace}T$（迹见[矩阵运算与行列式计算](matrix-operations-determinants.md)的定义 6.1）。

## 例题

!!! example "例 1（置换公式、符号与体积）"
    设 $A=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-1\end{pmatrix}$。求 $\det A$，并把 $A$ 看成 $\mathbb{R}^3$ 上的算子说明其几何意义。

??? note "解答"
    置换公式中的非零项形如 $A_{j_1,1}A_{j_2,2}A_{j_3,3}$，要求每列都取到非零元：第 1、2、3 列的唯一非零元分别在行 2、1、3，故唯一非零项对应 $(j_1,j_2,j_3)=(2,1,3)$，其符号为 $-1$（只有 $(1,2)$ 一对乱序）。于是 $\det A=(-1)\cdot1\cdot1\cdot(-1)=1$。

    几何上 $A$ 交换前两个坐标并把第三个坐标反号，是绕直线 $x=y,z=0$ 的 $180^\circ$ 旋转。单位立方体仍被映成单位立方体：$\lvert\det A\rvert=1$ 对应体积不变（定理 3.1），$\det A>0$ 表示取向保持。

!!! example "例 2（体积因子的两条算法）"
    设 $T\in\mathcal{L}(\mathbb{R}^2)$，$T(x,y)=(3x,2y)$，$\Omega$ 是单位圆盘。求 $\operatorname{volume}T(\Omega)$，并用两种方式核对。

??? note "解答"
    在标准基下 $T$ 的矩阵为 $\operatorname{diag}(3,2)$，故 $\det T=6$；由定理 3.1，$\operatorname{volume}T(\Omega)=6\pi$。另一路线：$T^*T=\operatorname{diag}(9,4)$，奇异值为 $3,2$，其积 $6=\lvert\det T\rvert$（定理 2.1），与上面一致。

## 习题

1. 设 $A$ 是 $n\times n$ 矩阵，其第 $p$ 行与第 $q$ 行相同（$p\neq q$）。证明 $\det A=0$。
2. 设 $T\in\mathcal{L}(\mathbb{C}^3)$ 关于某组基的矩阵是上三角矩阵，对角元为 $2,-1,4$。求 $\det T$ 与 $\det(zI-T)$ 的常数项。

??? note "习题答案"
    **1.** 由[行列式的定义与性质](axler-determinant-definition.md)的命题 4.1(a)，交换这两行得 $A'$ 且 $\det A'=-\det A$；但这两行相同，交换后矩阵不变，即 $A'=A$，故 $\det A=-\det A$，从而 $\det A=0$。

    **2.** 由[行列式的定义与性质](axler-determinant-definition.md)的定理 3.1 与定理 4.1，$\det T=2\cdot(-1)\cdot4=-8$。$zI-T$ 仍是上三角矩阵，对角元为 $z-2,z+1,z-4$，故 $\det(zI-T)=(z-2)(z+1)(z-4)$，常数项为 $(-2)\cdot1\cdot(-4)=8$；它也等于 $\det(-T)=(-1)^3\det T=8$。

## 相关页面

- 主题入口：[多线性代数与行列式](axler-determinant.md)
- 先修：[行列式的定义与性质](axler-determinant-definition.md)、[多线性形式、交错形式与置换](axler-determinant-multilinear.md)、[内积空间与谱定理](axler-inner-product.md)、[特征值与上三角化](axler-eigenvalues.md)
- 计算、应用与术语：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)、[图矩阵与图空间](../graph/graph-matrix.md)、[术语表（中英对照）](../../appendix/glossary.md)
