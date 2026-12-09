# 数值线性代数

本区共 8 个知识点页面，内容取自相关教材并经统一改写与重组，按认知顺序排列。

## 阅读顺序

前四页是**直接法主线**（范数 → 消去 → 正交化 → 最小二乘），后四页是**迭代与谱主线**（古典迭代 → Krylov → 特征值 → SVD）。若只想解决 $Ax=b$，读到最小二乘即可。

[向量范数与矩阵范数](norms.md) → [高斯消去、LU 分解与灵敏度分析](gauss-lu.md) → [正交变换与 QR 分解](orthogonal-qr.md) → [最小二乘问题](least-squares.md) → [古典迭代法](classical-iteration.md) → [Krylov 子空间方法与共轭梯度法](krylov-cg.md) → [特征值问题的数值方法](eigenvalue.md) → [奇异值分解与低秩逼近](svd.md)

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [向量范数与矩阵范数](norms.md) | 向量 p 范数与等价性；矩阵算子范数的定义与常见公式（1、2、∞、F 范数）；谱半径与范数的关系；条件数与误差放大 |
| [高斯消去、LU 分解与灵敏度分析](gauss-lu.md) | Gauss 变换与消元；LU/Cholesky 分解；列主元与舍入误差；线性方程组敏度分析、条件数 |
| [正交变换与 QR 分解](orthogonal-qr.md) | Householder 变换、Givens 变换、Gram-Schmidt 正交化；QR 分解的存在唯一性；数值稳定性比较 |
| [最小二乘问题](least-squares.md) | 最小二乘的几何解释；正规方程；QR 解法；秩亏与 SVD/正则化；摄动分析 |
| [古典迭代法](classical-iteration.md) | Jacobi、Gauss-Seidel、SOR；收敛的充要条件与充分条件；迭代矩阵谱半径；收敛速度与最佳松弛因子 |
| [Krylov 子空间方法与共轭梯度法](krylov-cg.md) | 最速下降法；共轭梯度法推导与收敛性；预处理；Krylov 子空间的一般框架 |
| [特征值问题的数值方法](eigenvalue.md) | 幂法与反幂法；Jacobi 方法；Hessenberg 化与 QR 算法；特征值扰动与敏感性 |
| [奇异值分解与低秩逼近](svd.md) | SVD 存在性证明；几何意义；伪逆与最小二乘；Eckart–Young 低秩逼近；数值算法 |

## 教材来源

数值线性代数.pdf（261 页，PDF 无文本层；结构见 _src/num-linalg/outline.md 与 front_ocr.txt）
