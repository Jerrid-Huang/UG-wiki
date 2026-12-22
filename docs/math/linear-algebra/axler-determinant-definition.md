# 行列式的定义与性质

本页回答「行列式究竟是什么、为什么它一定存在且唯一」：先用交错 $n$-线性形式空间的一维性把算子的行列式定义成唯一的伸缩系数，再把定义展开成置换求和公式，得到上三角矩阵与乘积两条最常用的性质，最后把性质落成一条用行变换实算的流程。

!!! tip "前置与后续"
    前置：[多线性形式、交错形式与置换](axler-determinant-multilinear.md)（交错形式、置换的符号、$\dim V^{(\dim V)}_{\mathrm{alt}}=1$）、[线性映射与矩阵](axler-linear-maps.md)（算子、矩阵表示）。后续：兄弟页[体积、可逆性与特征多项式](axler-determinant-volume.md)用本页的乘性做可逆性判别，并把 $\lvert\det\rvert$ 解释成体积因子；[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)用行变换实算行列式。

## 1. $\alpha T$ 与行列式的公理化定义

关键一步：$V^{(\dim V)}_{\mathrm{alt}}$ 只有一维，因此任何算子 $T$ 在这个空间上诱导的映射 $\alpha\mapsto\alpha T$ 只能是数乘。那个数就是行列式——定义里没有基、没有矩阵、没有展开式。

!!! abstract "定义 1.1（$\alpha T$ 与行列式）"
    设 $T\in\mathcal{L}(V)$，$m$ 为正整数，$\alpha\in V^{(m)}_{\mathrm{alt}}$。定义 $\alpha T(v_1,\dots,v_m)=\alpha(Tv_1,\dots,Tv_m)$，则 $\alpha T\in V^{(m)}_{\mathrm{alt}}$，且 $\alpha\mapsto\alpha T$ 是 $V^{(m)}_{\mathrm{alt}}$ 上的线性映射。当 $m=\dim V$ 时，由[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 4.2，一维空间上的线性映射 $\alpha\mapsto\alpha T$ 必是数乘，故存在唯一数 $\det T\in\mathbb{F}$ 使

    $$\alpha T=(\det T)\alpha\qquad\text{对一切 }\alpha\in V^{(\dim V)}_{\mathrm{alt}}\text{ 成立},$$

    称 $\det T$ 为 $T$ 的**行列式**（determinant）。对 $n\times n$ 矩阵 $A$，取 $\mathbb{F}^n$ 上以 $A$ 为标准基下矩阵的算子 $T$，定义 $\det A=\det T$。

注意 $\alpha T$ 确实是交错的：若 $v_j=v_k$，则 $Tv_j=Tv_k$，于是 $\alpha T(v_1,\dots,v_m)=0$。这个观察正是行列式乘性的全部来源。

「唯一」二字来自一维性：$\alpha T$ 与 $\alpha$ 只差一个标量，取任意一个非零 $\alpha$ 并比较系数即可定出这个标量，换一个 $\alpha$ 再算必然得到同一个数。定义本身不依赖基的选取，因为 $V^{(\dim V)}_{\mathrm{alt}}$ 与基无关。由定义还立刻得到 $\alpha I=\alpha$，故

$$\det I=1.$$

## 2. 列向量的行列式与置换公式

!!! abstract "定理 2.1（列向量的行列式是交错 $n$-线性形式）"
    设 $n$ 为正整数，则 $(v_1,\dots,v_n)\mapsto\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$ 是 $\mathbb{F}^n$ 上的交错 $n$-线性形式，且在标准基上取值 $1$。

??? note "证明"
    **要证**：把 $n$ 个列向量送进行列式得到的函数是交错 $n$-线性形式，且在标准基上等于 $1$。

    **已知**：定义 1.1；定义 3.2（交错形式的定义，见[多线性形式、交错形式与置换](axler-determinant-multilinear.md)）；[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 4.2 第二步构造了在标准基上取 $1$ 的交错 $n$-线性形式。

    **第一步**：设 $e$ 为标准基，$T\in\mathcal{L}(\mathbb{F}^n)$ 由 $Te_k=v_k$ 定义，则 $\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$ 是 $T$ 关于 $e$ 的矩阵，故 $\det(v_1\ \cdots\ v_n)=\det T$。

    **第二步**：取 $\alpha\in(\mathbb{F}^n)^{(n)}_{\mathrm{alt}}$ 使 $\alpha(e_1,\dots,e_n)=1$，则 $\det T=(\det T)\alpha(e_1,\dots,e_n)=\alpha(Te_1,\dots,Te_n)=\alpha(v_1,\dots,v_n)$。

    **结论**：该映射等于交错 $n$-线性形式 $\alpha$，它在标准基上取 $1$。$\square$

!!! abstract "定理 2.2（矩阵行列式的置换公式）"
    设 $A$ 为 $n\times n$ 矩阵，则

    $$\det A=\sum_{(j_1,\dots,j_n)\in\mathrm{perm}_n}\operatorname{sign}(j_1,\dots,j_n)\,A_{j_1,1}\cdots A_{j_n,n}.$$

??? note "证明"
    **要证**：$\det A$ 等于所有置换的带符号乘积之和。

    **已知**：定理 2.1；[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 4.1（展开公式）；$\det I=1$。

    **第一步**：在[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 4.1 中取 $V=\mathbb{F}^n$、$e$ 为标准基、$\alpha(v_1,\dots,v_n)=\det(v_1\ \cdots\ v_n)$，并令 $v_k$ 为 $A$ 的第 $k$ 列，则其中的系数 $b_{j,k}$ 就是 $A_{j,k}$。

    **第二步**：$\alpha(e_1,\dots,e_n)=\det I=1$，故定理 4.1 的公式就是本定理的公式。

    **结论**：公式成立；$2$ 阶时得 $A_{1,1}A_{2,2}-A_{1,2}A_{2,1}$，$3$ 阶时是六个带号项之和；求和共 $n!$ 项，$n$ 稍大就不能直接算。$\square$

## 3. 上三角行列式与乘性

!!! abstract "定理 3.1（上三角矩阵的行列式）"
    设 $A$ 为 $n\times n$ 矩阵。若 $A$ 是上三角矩阵（对角元下方全为零），则 $\det A=A_{1,1}A_{2,2}\cdots A_{n,n}$；若 $A$ 是下三角矩阵（对角元上方全为零），则同样有 $\det A=A_{1,1}A_{2,2}\cdots A_{n,n}$。

??? note "证明"
    **要证**：三角矩阵的行列式等于对角元之积。

    **已知**：定义 1.1（$\det A=\det T$，与基的选取无关）；定理 2.2；[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 4.1。

    **第一步（上三角）**：设 $e$ 为标准基，$T$ 是 $A$ 对应的算子，由定义 1.1 有 $\alpha(Te_1,\dots,Te_n)=(\det T)\alpha(e_1,\dots,e_n)$，而 $\det A=\det T$。把第 $k$ 列记作 $Te_k=\sum_jA_{j,k}e_j$ 代入定理 4.1：若某个 $j_k>k$，则 $A_{j_k,k}=0$，该项为零；而满足 $j_k\le k$ 对一切 $k\in\{1,\dots,n\}$ 成立的置换只能是恒等置换——$k=1$ 给 $j_1\le1$ 故 $j_1=1$，再逐个比较下去，用过的下标不能重复即迫使 $j_k=k$。故只有恒等置换有贡献，得 $\det A=A_{1,1}\cdots A_{n,n}$。

    **第二步（下三角）**：设 $A$ 是 $T$ 关于基 $e_1,\dots,e_n$ 的矩阵。改取基 $e_n,\dots,e_1$（顺序倒过来），$T$ 关于它的矩阵 $B$ 满足 $B_{j,k}=A_{n+1-j,n+1-k}$，即 $B$ 是 $A$ 上下翻转，故 $B$ 是上三角矩阵、对角元是 $A$ 的对角元的倒序排列。由第一步 $\det A=\det T=\det B=A_{1,1}\cdots A_{n,n}$。

    **结论**：上三角与下三角矩阵的行列式都等于对角元之积。$\square$

!!! abstract "定理 3.2（行列式的乘性）"
    对 $S,T\in\mathcal{L}(V)$ 有 $\det(ST)=(\det S)(\det T)$；对同阶方阵有 $\det(AB)=(\det A)(\det B)$。

??? note "证明"
    **要证**：$\det(ST)=(\det S)(\det T)$，矩阵情形由取标准基下的算子得到。

    **已知**：定义 1.1；$\det I=1$；$n=\dim V$。

    **第一步**：对 $\alpha\in V^{(n)}_{\mathrm{alt}}$ 与 $v_1,\dots,v_n$，把定义 1.1 用于算子 $ST$ 得 $\alpha(ST)(v)=\alpha(STv_1,\dots,STv_n)$。

    **第二步**：先把 $T$ 吸收进去：由定义 1.1 用于 $T$，$\alpha(Tv_1,\dots,Tv_n)=(\det T)\alpha(v_1,\dots,v_n)$；对 $S$ 同样代入定义 1.1，得 $\alpha(STv_1,\dots,STv_n)=(\det S)\alpha(Tv_1,\dots,Tv_n)$。

    **第三步**：两步串起来得 $\alpha(ST)=(\det S)(\det T)\alpha$ 对一切 $\alpha$ 成立；由定义 1.1 中那个数的唯一性，$\det(ST)=(\det S)(\det T)$。

    **结论**：乘性成立；对同阶方阵，取标准基下对应的算子，再由定义 1.1 转回矩阵情形，得 $\det(AB)=(\det A)(\det B)$。$\square$

## 4. 用行变换计算行列式

由三角矩阵的性质得到实算行列式的标准流程：用行变换把矩阵化成上三角，其中交换两行变号、某行乘 $c$ 则行列式乘 $c$、把一行的倍数加到另一行不变，最后取对角元之积。这些规则都来自「列向量行列式是交错多线性形式」这一条事实，而它们正是数值计算中 LU 分解能顺带给出行列式的原因。

!!! abstract "命题 4.1（三类行变换对行列式的作用）"
    设 $A$ 是 $n\times n$ 矩阵。(a) 交换 $A$ 的第 $p,q$ 两行得 $A'$，则 $\det A'=-\det A$。(b) 把 $A$ 的第 $p$ 行乘以 $c\in\mathbb{F}$ 得 $A'$，则 $\det A'=c\det A$。(c) 把 $A$ 的第 $p$ 行的 $c$ 倍加到第 $q$ 行得 $A'$（$p\neq q$），则 $\det A'=\det A$。

??? note "证明"
    **要证**：三类行变换分别把行列式乘以 $-1$、$c$、$1$。

    **已知**：定理 2.2（置换公式）、定理 3.1（三角矩阵的行列式）、定理 3.2（乘性）；行变换等于左乘初等矩阵，即 $A'=EA$。

    **第一步（行变换即左乘初等矩阵）**：交换第 $p,q$ 行相应于左乘置换矩阵 $P$：$P$ 满足 $P_{p,q}=P_{q,p}=1$、其余对角位置为 $1$、其余位置为 $0$。第 $p$ 行乘 $c$ 相应于左乘 $D=\operatorname{diag}(1,\dots,1,c,1,\dots,1)$（$c$ 在第 $p$ 位）。第 $p$ 行的 $c$ 倍加到第 $q$ 行相应于左乘 $S=I+cE_{q,p}$，其中 $E_{q,p}$ 只有第 $q$ 行第 $p$ 列为 $1$。

    **第二步（$\det P=-1$）**：在定理 2.2 的求和式里取 $A=P$。乘积 $P_{j_1,1}\cdots P_{j_n,n}$ 不为零要求 $j_k$ 是 $P$ 在第 $k$ 列中非零元的行号，这样的列表只有这次换位 $(p\ q)$ 本身，故求和只剩一项，$\det P=\operatorname{sign}(p\ q)$；由[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的引理 4.1(a)，交换一次改变符号，而恒等置换的符号为 $1$，故 $\det P=-1$。

    **第三步（$\det D=c$、$\det S=1$）**：$D$ 是对角矩阵，由定理 3.1 得 $\det D=c$。$S=I+cE_{q,p}$ 只有第 $q$ 行第 $p$ 列一个非对角非零元，其余位置与对角元同单位矩阵：若 $q>p$ 它是上三角矩阵，若 $q<p$ 它是下三角矩阵，两种情形都由定理 3.1 得 $\det S=1$。

    **结论**：由定理 3.2 的 $\det(EA)=(\det E)(\det A)$，三类行变换分别把行列式乘以 $-1$、$c$、$1$。$\square$

## 例题

!!! example "例 1（置换公式与上三角化简）"
    设 $A=\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix}$。用定理 2.2 算出 $\det A$，再用行变换把它化成上三角核对。

??? note "解答"
    置换公式的每一项从每一列各取一个不同行号的元素相乘。逐个置换算：
    
    - $(1,2,3)$ 符号 $+1$：$A_{1,1}A_{2,2}A_{3,3}=2\cdot3\cdot2=12$；
    - $(1,3,2)$ 符号 $-1$：$-A_{1,1}A_{3,2}A_{2,3}=-2\cdot1\cdot1=-2$；
    - $(2,1,3)$ 符号 $-1$：$-A_{2,1}A_{1,2}A_{3,3}=-1\cdot1\cdot2=-2$；
    - $(2,3,1)$、$(3,1,2)$、$(3,2,1)$ 分别含因子 $A_{1,3}=0$、$A_{3,1}=0$、$A_{3,1}=0$，都是 $0$。
    
    故 $\det A=12-2-2=8$。

    行变换核对：第 $2$ 行减去第 $1$ 行的 $1/2$ 倍得 $(0,5/2,1)$（由命题 4.1(c) 行列式不变），再把第 $2$ 行的 $2/5$ 倍从第 $3$ 行减去得 $(0,0,2-2/5)=(0,0,8/5)$，矩阵化为上三角，由定理 3.1 得 $\det A=2\cdot(5/2)\cdot(8/5)=8$，与置换公式一致。$\square$

## 习题

1. 用「$V^{(n)}_{\mathrm{alt}}$ 是一维的」证明 $\det A^{\mathrm T}=\det A$。
2. 设 $A$ 是 $n\times n$ 矩阵、$c\in\mathbb{F}$，证明 $\det(cA)=c^n\det A$。

??? note "习题答案"
    **1.** 令 $\alpha(v_1,\dots,v_n)=\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}^{\mathrm T}$。由定理 2.2 的求和式，$\alpha$ 对每个位置线性；若 $v_p=v_q$，则 $\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}^{\mathrm T}$ 有两行相同，它对任何方阵 $B$ 乘出的矩阵也有两行相同，故不等于 $I$，于是不可逆、行列式为 $0$（[体积、可逆性与特征多项式](axler-determinant-volume.md)的定理 1.1），即 $\alpha$ 交错。又 $\alpha(e_1,\dots,e_n)=\det I=1$，与定理 2.1 的列行列式同为在标准基上取 $1$ 的交错 $n$-线性形式，由[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 4.2，一维空间里两者成比例且都在标准基取 $1$，故两者相等，即 $\det A^{\mathrm T}=\det A$。

    **2.** 由定理 2.1，$(v_1,\dots,v_n)\mapsto\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$ 对每一个位置都是线性的；$cA$ 的第 $k$ 列是 $A$ 第 $k$ 列的 $c$ 倍，逐列把因子提出来得 $\det(cA)=c^n\det A$。

## 相关页面

- 主题入口：[多线性代数与行列式](axler-determinant.md)（内容表与阅读路线）
- 先修：[多线性形式、交错形式与置换](axler-determinant-multilinear.md)（交错形式、置换符号、一维性）、[线性映射与矩阵](axler-linear-maps.md)（算子与矩阵表示）
- 兄弟页：[体积、可逆性与特征多项式](axler-determinant-volume.md)（乘性 → 可逆性判别、体积因子、特征值之积）
- 计算：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)（行变换与消去过程）、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)（$\det Q=\pm1$）
- 推广：[张量积与双线性型](roman-tensor.md)（外幂与行列式的另一种讲法）
- 应用：[图矩阵与图空间](../graph/graph-matrix.md)（矩阵树定理中的行列式）
- 计算与矩阵：[矩阵运算与行列式计算](matrix-operations-determinants.md)
