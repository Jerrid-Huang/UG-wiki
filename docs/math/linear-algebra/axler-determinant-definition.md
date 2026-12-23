# 行列式的定义与性质

本页回答「行列式究竟是什么、为什么它一定存在且唯一」：先用交错 $n$-线性形式空间的一维性，把算子 $T$ 的行列式定义成唯一的伸缩系数，再把定义展开成置换求和公式，得到三角矩阵与乘性两条最常用的性质，最后把性质落成用行变换实算的流程。

!!! tip "前置与后续"
    前置：[多线性形式、交错形式与置换](axler-determinant-multilinear.md)（交错形式、置换的符号、$\dim V^{(\dim V)}_{\mathrm{alt}}=1$）、[线性映射与矩阵](axler-linear-maps.md)（算子、矩阵表示）。后续：[体积、可逆性与特征多项式](axler-determinant-volume.md)（乘性 → 可逆性判别、体积因子）、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)（行变换实算）。

## 1. $\alpha T$ 与行列式的公理化定义

关键一步：$V^{(\dim V)}_{\mathrm{alt}}$ 只有一维，所以线性映射 $\alpha\mapsto\alpha T$ 只能是数乘，那个数就是行列式；定义里没有基、矩阵或展开式。

!!! abstract "定义 1.1（$\alpha T$ 与行列式）"
    设 $\mathbb{F}$ 为 $\mathbb{R}$ 或 $\mathbb{C}$，$V$ 是 $\mathbb{F}$ 上的有限维向量空间，$T\in\mathcal{L}(V)$，$m$ 为正整数，$\alpha\in V^{(m)}_{\mathrm{alt}}$。定义

    $$\alpha T(v_1,\dots,v_m)=\alpha(Tv_1,\dots,Tv_m).$$

    由 $T$ 的线性与 $\alpha$ 的多线性，$\alpha T\in V^{(m)}$；若 $v_j=v_k$，则 $Tv_j=Tv_k$，故 $\alpha T$ 仍交错；且 $\alpha\mapsto\alpha T$ 是 $V^{(m)}_{\mathrm{alt}}$ 上的线性映射。当 $m=\dim V$ 时，由[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 4.2，$V^{(\dim V)}_{\mathrm{alt}}$ 是一维的，因此该映射是数乘：存在唯一数 $\det T\in\mathbb{F}$ 使

    $$\alpha T=(\det T)\alpha\qquad\text{对一切 }\alpha\in V^{(\dim V)}_{\mathrm{alt}}\text{ 成立},$$

    称 $\det T$ 为 $T$ 的**行列式**（determinant）。对 $n\times n$ 矩阵 $A$，取 $\mathbb{F}^n$ 上以 $A$ 为标准基下矩阵的算子 $T$，定义 $\det A=\det T$；由定义立即得到 $\det I=1$，且 $\det T$ 与基的选取无关。

## 2. 列向量的行列式与置换公式

!!! abstract "定理 2.1（列向量的行列式是交错 $n$-线性形式）"
    设 $n$ 为正整数，则 $(v_1,\dots,v_n)\mapsto\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$ 是 $\mathbb{F}^n$ 上的交错 $n$-线性形式，且在标准基上取值 $1$。

??? note "证明"
    **要证**：把 $n$ 个列向量送进行列式所得的函数是交错 $n$-线性形式，且在标准基上等于 $1$。

    **已知**：定义 1.1；[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定义 3.2、定理 4.2 与推论 4.1。

    **第一步**：设 $e_1,\dots,e_n$ 为标准基，$T\in\mathcal{L}(\mathbb{F}^n)$ 由 $Te_k=v_k$ 定义，则 $A=\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$ 是 $T$ 关于标准基的矩阵，故 $\det A=\det T$。

    **第二步**：由定理 4.2 取非零 $\alpha\in(\mathbb{F}^n)^{(n)}_{\mathrm{alt}}$；因 $e_1,\dots,e_n$ 是基，由推论 4.1 有 $\alpha(e_1,\dots,e_n)\ne0$，用这个值伸缩 $\alpha$ 后可设 $\alpha(e_1,\dots,e_n)=1$。再由定义 1.1，

    $$\alpha(v_1,\dots,v_n)=(\alpha T)(e_1,\dots,e_n)=(\det T)\alpha(e_1,\dots,e_n)=\det T=\det A.$$

    **结论**：该函数等于交错 $n$-线性形式 $\alpha$，且 $\alpha(e_1,\dots,e_n)=1$。$\square$

!!! abstract "定理 2.2（矩阵行列式的置换公式）"
    设 $A$ 为 $n\times n$ 矩阵，则

    $$\det A=\sum_{(j_1,\dots,j_n)\in\mathrm{perm}_n}\operatorname{sign}(j_1,\dots,j_n)\,A_{j_1,1}\cdots A_{j_n,n}.$$

??? note "证明"
    **要证**：$\det A$ 等于所有置换的带符号乘积之和。

    **已知**：定理 2.1；[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 4.1；$\det I=1$。

    **第一步**：对 $A=\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$，由定理 2.1 取 $\alpha(v_1,\dots,v_n)=\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$，则 $\alpha$ 交错 $n$-线性且 $\alpha(e_1,\dots,e_n)=\det I=1$。把 $v_k=\sum_jA_{j,k}e_j$ 代入定理 4.1，其中的系数 $b_{j,k}$ 就是 $A_{j,k}$。

    **第二步**：由 $\alpha(e_1,\dots,e_n)=1$，定理 4.1 的右端就是上式右端。$n=2$ 时是 $A_{1,1}A_{2,2}-A_{1,2}A_{2,1}$；求和有 $n!$ 项，阶数稍大就不宜直接计算。

    **结论**：置换公式成立。$\square$

## 3. 上三角行列式与乘性

!!! abstract "定理 3.1（上三角矩阵的行列式）"
    设 $A$ 为 $n\times n$ 矩阵。若 $A$ 是上三角矩阵（对角元下方全为零），则 $\det A=A_{1,1}A_{2,2}\cdots A_{n,n}$；若 $A$ 是下三角矩阵（对角元上方全为零），则同样有 $\det A=A_{1,1}A_{2,2}\cdots A_{n,n}$。

??? note "证明"
    **要证**：三角矩阵的行列式等于对角元之积。

    **已知**：定义 1.1、定理 2.2。

    **第一步（上三角）**：按定理 2.2 展开。若某项的置换在某个位置满足 $j_k>k$，则因子 $A_{j_k,k}=0$，该项为零。故非零项满足 $j_k\le k$ 对一切 $k$ 成立；由 $k=1$ 得 $j_1=1$，再逐个比较即迫使 $j_k=k$，只剩恒等置换。其符号为 $1$，故 $\det A=A_{1,1}\cdots A_{n,n}$。

    **第二步（下三角）**：设 $T$ 是标准基 $e_1,\dots,e_n$ 下矩阵为 $A$ 的算子，改取基 $e_n,\dots,e_1$，则 $T$ 关于它的矩阵 $B$ 满足 $B_{j,k}=A_{n+1-j,n+1-k}$，故 $B$ 是上三角矩阵、对角元为 $A_{1,1},\dots,A_{n,n}$ 的倒序。由第一步与定义 1.1，$\det A=\det T=\det B=A_{1,1}\cdots A_{n,n}$。

    **结论**：上三角与下三角矩阵的行列式都等于对角元之积。$\square$

!!! abstract "定理 3.2（行列式的乘性）"
    对 $S,T\in\mathcal{L}(V)$ 有 $\det(ST)=(\det S)(\det T)$；对同阶方阵有 $\det(AB)=(\det A)(\det B)$。

??? note "证明"
    **要证**：$\det(ST)=(\det S)(\det T)$，矩阵情形由取标准基下的算子得到。

    **已知**：定义 1.1；$n=\dim V$。

    **第一步**：对任意 $\alpha\in V^{(n)}_{\mathrm{alt}}$ 与 $v_1,\dots,v_n$，由定义 1.1 两次，

    $$\alpha(STv_1,\dots,STv_n)=(\det S)\alpha(Tv_1,\dots,Tv_n)=(\det S)(\det T)\alpha(v_1,\dots,v_n).$$

    **第二步**：另一方面由定义 1.1 用于 $ST$，左边等于 $(\det(ST))\alpha(v_1,\dots,v_n)$。因此 $\alpha(ST)=(\det S)(\det T)\alpha$ 对一切 $\alpha$ 成立；由定义 1.1 中数的唯一性，$\det(ST)=(\det S)(\det T)$。

    **结论**：对同阶方阵，取标准基下分别以 $A,B$ 为矩阵的算子 $S,T$，则 $AB$ 是 $ST$ 的矩阵；由定义 1.1 得 $\det(AB)=\det(ST)=\det A\det B$。$\square$

## 4. 用行变换计算行列式

由三角矩阵的性质得到实算行列式的流程：用行变换把矩阵化成上三角，其中交换两行变号、某行乘 $c$ 则行列式乘 $c$、把一行的倍数加到另一行不变，最后取对角元之积。这些规则都来自列向量行列式的交错多线性，也正是 LU 分解能顺带给出行列式的原因。

!!! abstract "命题 4.1（三类行变换对行列式的作用）"
    设 $A$ 是 $n\times n$ 矩阵。(a) 交换 $A$ 的第 $p,q$ 两行得 $A'$（$p\ne q$），则 $\det A'=-\det A$。(b) 把 $A$ 的第 $p$ 行乘以 $c\in\mathbb{F}$ 得 $A'$，则 $\det A'=c\det A$。(c) 把 $A$ 的第 $p$ 行的 $c$ 倍加到第 $q$ 行得 $A'$（$p\ne q$），则 $\det A'=\det A$。

??? note "证明"
    **要证**：三类行变换分别把行列式乘以 $-1$、$c$、$1$。

    **已知**：定理 2.2、定理 3.1、定理 3.2；[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的引理 4.1(a)。

    **第一步（初等矩阵）**：交换第 $p,q$ 行对应左乘 $P$，其中 $P_{p,q}=P_{q,p}=1$、$P_{k,k}=1$（$k\ne p,q$）、其余为 $0$；第 $p$ 行乘 $c$ 对应左乘 $D=\operatorname{diag}(1,\dots,c,\dots,1)$；第 $p$ 行的 $c$ 倍加到第 $q$ 行对应左乘 $S=I+cE_{q,p}$，其中 $E_{q,p}$ 只有第 $q$ 行第 $p$ 列为 $1$。直接按矩阵乘法核对，三类变换都给出 $A'=EA$。

    **第二步（初等矩阵的行列式）**：$P$ 的每列恰有一个 $1$，按定理 2.2 只有换位 $(p\ q)$ 对应的项非零，故 $\det P=\operatorname{sign}(p\ q)=-1$；$D$ 是对角矩阵，$S$ 是上三角或下三角矩阵且对角元均为 $1$，由定理 3.1 得 $\det D=c$、$\det S=1$。

    **第三步**：由定理 3.2，$\det A'=\det(EA)=\det E\det A$，代入第二步的 $\det E$ 即得 (a)(b)(c)。

    **结论**：三类行变换分别把行列式乘以 $-1$、$c$、$1$。$\square$

## 例题

!!! example "例 1（置换公式与行变换核对）"
    设 $A=\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix}$。用定理 2.2 求 $\det A$，再用行变换化成上三角核对。

??? note "解答"
    定理 2.2 中只有不含零因子的置换有贡献：$(1,2,3)$ 给 $2\cdot3\cdot2=12$，$(1,3,2)$ 给 $-2\cdot1\cdot1=-2$，$(2,1,3)$ 给 $-1\cdot1\cdot2=-2$，故 $\det A=12-2-2=8$。

    行变换：第 $2$ 行减去第 $1$ 行的 $1/2$ 倍，再把第 $2$ 行的 $2/5$ 倍从第 $3$ 行减去，得

    $$A\to\begin{pmatrix}2&1&0\\0&5/2&1\\0&0&8/5\end{pmatrix}.$$

    由命题 4.1(c) 行列式不变，由定理 3.1 得 $\det A=2\cdot(5/2)\cdot(8/5)=8$，与置换公式一致。$\square$

!!! example "例 2（三角矩阵、缩放与乘性）"
    设 $A=\begin{pmatrix}2&1&0\\0&3&2\\0&0&-1\end{pmatrix}$，$B$ 是把 $A$ 的第 $2$ 行乘以 $5$ 得到的矩阵。求 $\det A$、$\det B$ 与 $\det(AB)$。

??? note "解答"
    由定理 3.1，$\det A=2\cdot3\cdot(-1)=-6$；由命题 4.1(b)，$\det B=5\det A=-30$；由定理 3.2，$\det(AB)=\det A\det B=180$。乘性把 $AB$ 的行列式化成了两个三角矩阵的行列式，不必先算出 $AB$。

## 习题

1. 用「$V^{(n)}_{\mathrm{alt}}$ 是一维的」证明 $\det A^{\mathrm T}=\det A$。
2. 设 $A$ 是 $n\times n$ 矩阵、$c\in\mathbb{F}$，证明 $\det(cA)=c^n\det A$。

??? note "习题答案"
    **1.** 令 $\alpha(v_1,\dots,v_n)=\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}^{\mathrm T}$。由定理 2.2 的求和式，$\alpha$ 对每个位置线性；若 $v_p=v_q$，则转置后的矩阵有两行相同，由命题 4.1(a)（交换这两行矩阵不变）其行列式为 $0$，故 $\alpha$ 交错。又 $\alpha(e_1,\dots,e_n)=\det I=1$；与定理 2.1 的列向量行列式 $\beta(v_1,\dots,v_n)=\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$ 同为在标准基上取 $1$ 的交错 $n$-线性形式，由[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 4.2，$V^{(n)}_{\mathrm{alt}}$ 是一维的，两者成比例，在标准基处取值相同迫使比例因子为 $1$，故 $\alpha=\beta$，即 $\det A^{\mathrm T}=\det A$。

    **2.** 由定理 2.1，$(v_1,\dots,v_n)\mapsto\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$ 对每个位置线性；$cA$ 的第 $k$ 列是 $A$ 第 $k$ 列的 $c$ 倍，逐列把因子提出得 $\det(cA)=c^n\det A$。

## 相关页面

- 主题入口与先修：[多线性代数与行列式](axler-determinant.md)（内容表与阅读路线）、[多线性形式、交错形式与置换](axler-determinant-multilinear.md)（交错形式、置换符号、一维性）、[线性映射与矩阵](axler-linear-maps.md)（算子与矩阵表示）
- 后续与计算：[体积、可逆性与特征多项式](axler-determinant-volume.md)（乘性 → 可逆性判别、体积因子、特征值之积）、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)（行变换与消去过程）、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)（$\det Q=\pm1$）、[矩阵运算与行列式计算](matrix-operations-determinants.md)（按行展开与 Binet–Cauchy）
- 推广与应用：[张量积与双线性型](roman-tensor.md)（外幂与行列式）、[图矩阵与图空间](../graph/graph-matrix.md)（矩阵树定理中的行列式）
