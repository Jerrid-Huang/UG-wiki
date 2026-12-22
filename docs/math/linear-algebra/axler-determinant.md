# 多线性代数与行列式

行列式通常以「按第一行展开」的公式登场，那样入门只能记住算法，记不住性质。本页走另一条路线：先讲双线性形式与多线性形式，再用置换的符号把交错形式「交换变量变号」的规律压成一条公式，证明交错 $n$-线性形式空间是一维的，然后用这一维性把算子的行列式定义为「唯一使 $\alpha T=(\det T)\alpha$ 的数」。这样定义出的行列式自带 $\det(ST)=(\det S)(\det T)$ 与「可逆 $\iff$ 行列式非零」，最后回到可逆性、几何与谱：$\lvert\det T\rvert$ 是体积的伸缩因子，在复空间上 $\det T$ 还等于特征值之积。

本页是「行列式」主题的入口：三张子页依次回答「多线性形式与交错形式的结构是什么、行列式怎么定义并计算、这个数在可逆性、几何与谱里测什么」；三张子页是一条单线（一维性 → 定义 → 可逆性/体积/谱），本页只保留主线、阅读顺序与一张内容表。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、线性相关引理）、[线性映射与矩阵](axler-linear-maps.md)（算子、矩阵表示、可逆性）、[特征值与上三角化](axler-eigenvalues.md)（特征值、上三角矩阵）、[内积空间与谱定理](axler-inner-product.md)（正交特征基、正算子）。后续：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)用行变换实际计算行列式；[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)给出体积因子的另一算法；[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)从特征多项式出发。

## 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [多线性形式、交错形式与置换](axler-determinant-multilinear.md) | 双线性形式与矩阵、对称双线性形式的对角化、$m$-线性与交错形式、置换的符号、交错 $n$-线性形式的一维性 |
| [行列式的定义与性质](axler-determinant-definition.md) | $\alpha T$ 与 $\det T$ 的公理化定义、列向量行列式、置换公式、三角矩阵与乘性、行变换计算流程 |
| [体积、可逆性与特征多项式](axler-determinant-volume.md) | 可逆当且仅当行列式非零、$\lvert\det\rvert$ 与奇异值、体积伸缩因子、特征值之积与特征多项式 |

## 该读哪一页

- 想知道「为什么行列式一定有定义、且定义唯一」，从[多线性形式、交错形式与置换](axler-determinant-multilinear.md)读到定理 4.2 的一维性，再进[行列式的定义与性质](axler-determinant-definition.md)的定义 1.1。
- 只想算一个具体矩阵的行列式，直接看[行列式的定义与性质](axler-determinant-definition.md)的置换公式（定理 2.2）与行变换流程（命题 4.1）。
- 要判定可逆性、要算体积、要用特征多项式，看[体积、可逆性与特征多项式](axler-determinant-volume.md)的定理 1.1、定理 3.1、定理 4.1 与定义 4.1。

## 计算与判定的路线

拿到一个行列式问题，按下面的顺序挑工具，命中一条即可停止：

1. 矩阵是三角矩阵？由[行列式的定义与性质](axler-determinant-definition.md)的定理 3.1 直接取对角元之积。
2. 能拆成已知行列式的乘积、或者本身就是某个算子的幂？用同一页的定理 3.2（乘性）。
3. 行变换能化成三角？用同一页的命题 4.1 记录每次交换的符号与每次缩放的因子，最后取对角元之积。
4. 阶数很小（$2$ 或 $3$）又想看清结构？用同一页的定理 2.2 的置换公式逐项写出来，符号就是置换的符号。
5. 只关心可逆性、体积或特征值？直接跳到[体积、可逆性与特征多项式](axler-determinant-volume.md)，那里不需要展开行列式。

前三步覆盖绝大多数计算，第四步用来核对小例子，第五步提醒：行列式的值往往不是目的，它测的量才是。

## 例题

!!! example "例 1（一题串起三张子页）"
    设 $A$ 是 $3\times 3$ 矩阵且 $\det A=2$。(1) 交换 $A$ 的前两列得到 $B$，求 $\det B$；(2) 求 $\det(A^2)$、$\det(2A)$、$\det(A^{-1})$，并说明各步用到哪张子页的哪条结论。

??? note "解答"
    (1) 由[行列式的定义与性质](axler-determinant-definition.md)的定理 2.1，列向量行列式是交错 $n$-线性形式；再由[多线性形式、交错形式与置换](axler-determinant-multilinear.md)的定理 3.2（交换两个位置变号），得 $\det B=-\det A=-2$。

    (2) 由[行列式的定义与性质](axler-determinant-definition.md)的定理 3.2 与定理 2.1，$\det(A^2)=(\det A)^2=4$、$\det(2A)=2^3\det A=16$（定理 2.1：三列各提出因子 $2$）；由[体积、可逆性与特征多项式](axler-determinant-volume.md)的定理 1.1，$\det(A^{-1})=1/2$。

## 小结

- 行列式是「交错 $n$-线性形式空间是一维的」的直接推论：它是使 $\alpha T=(\det T)\alpha$ 的唯一数乘系数；定义没有基、矩阵或展开式，矩阵版本要经标准基下的算子转译。
- 计算先用三角矩阵（定理 3.1）、乘性（定理 3.2）与行变换（命题 4.1），小例子才用置换公式（定理 2.2）逐项核对。
- 可逆性、体积与特征多项式看[体积、可逆性与特征多项式](axler-determinant-volume.md)：$\lvert\det T\rvert$ 是体积伸缩因子，复空间上 $\det T$ 等于特征值之积。

## 相关页面

- 子页：[多线性形式、交错形式与置换](axler-determinant-multilinear.md)（双线性形式、对称形式、交错形式、置换符号、一维性）
- 子页：[行列式的定义与性质](axler-determinant-definition.md)（定义、列向量行列式、置换公式、三角与乘性、行变换）
- 子页：[体积、可逆性与特征多项式](axler-determinant-volume.md)（可逆性判别、奇异值与体积、特征值之积、特征多项式）
- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[特征值与上三角化](axler-eigenvalues.md)、[内积空间与谱定理](axler-inner-product.md)
- 计算：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)（$\det Q=\pm1$）、[矩阵运算与行列式计算](matrix-operations-determinants.md)
- 推广与应用：[张量积与双线性型](roman-tensor.md)、[图矩阵与图空间](../graph/graph-matrix.md)（矩阵树定理）
