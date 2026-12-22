# 线性代数

本区 19 个页面分三条线：本科算子线以算子为纲，从向量空间与线性映射讲到内积空间与谱定理，并以交错多线性形式定义行列式；矩阵理论线从多项式与消元出发，覆盖矩阵行列式计算、相抵标准形、Jordan 标准形、正交矩阵、二次型、欧氏/酉空间与双线性函数；研究生线处理模与张量积，二者分别是 Jordan 标准形和二次型/双线性型的代数预备。

| 页面 | 主要内容 |
| :--- | :--- |
| [向量空间与基](axler-vector-spaces.md) | 向量空间、子空间、线性无关、基与维数 |
| [线性映射与矩阵](axler-linear-maps.md) | 线性映射、核与像、矩阵表示、可逆性、秩 |
| [特征值与上三角化](axler-eigenvalues.md) | 特征值、特征向量、上三角矩阵、极小多项式 |
| [内积空间与谱定理](axler-inner-product.md) | 内积、正交基、Gram–Schmidt、谱定理、正算子 |
| [多线性代数与行列式](axler-determinant.md) | 主题入口：多线性形式 → 行列式 → 体积与谱，附内容表与阅读路线 |
| [多线性形式、交错形式与置换](axler-determinant-multilinear.md) | 双线性形式与矩阵、对称双线性形式、交错形式、置换符号、一维性 |
| [行列式的定义与性质](axler-determinant-definition.md) | $\det T$ 的公理化定义、列向量行列式、置换公式、三角矩阵与乘性、行变换计算 |
| [体积、可逆性与特征多项式](axler-determinant-volume.md) | 可逆当且仅当行列式非零、$\lvert\det\rvert$ 与奇异值、体积伸缩、特征值之积 |
| [多项式与代数基础](polynomials-basics.md) | 数域、带余除法、最大公因式、唯一析因、不可约判别、对称多项式 |
| [矩阵运算与行列式计算](matrix-operations-determinants.md) | 矩阵代数与分块、Laplace 展开、Binet–Cauchy、伴随矩阵与逆、Schur 补 |
| [线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md) | 消元与阶梯形、相抵标准形、秩、解的结构、Cramer 法则、整数 Smith 标准形 |
| [线性变换、基变换与对偶空间](linear-transformations-matrix.md) | 基变换与坐标、矩阵表示、对偶空间、不变子空间、商空间 |
| [λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md) | Cayley–Hamilton、最小多项式、Smith 标准形、根子空间与 Jordan 标准形 |
| [正交矩阵与 QR 分解](orthogonal-matrix-qr.md) | 正交矩阵、Gram–Schmidt、QR、实对称谱定理、正交相抵、实 Schur 形式 |
| [二次型、合同变换与惯性定理](quadratic-forms-inertia.md) | 配方法与合同、规范形、惯性定理、正定判别、Cholesky 与平方根 |
| [欧氏空间与酉空间](euclidean-unitary-space.md) | 内积、伴随、正规算子、酉矩阵、复 Schur、Hermite 型与奇异值分解 |
| [双线性函数、辛形式与 Hermite 型](bilinear-forms.md) | 双线性型与矩阵、非退化与对偶、斜对称型与辛基、Hermite 型 |
| [模与代数结构](roman-modules.md) | 模、子模、商模、自由模、正合列、主理想整环上有限生成模的结构定理 |
| [张量积与双线性型](roman-tensor.md) | 张量积、对称幂与外幂、双线性型与二次型、对偶与伴随 |

## 阅读顺序

算子线：[向量空间与基](axler-vector-spaces.md) → [线性映射与矩阵](axler-linear-maps.md) → [特征值与上三角化](axler-eigenvalues.md) → [内积空间与谱定理](axler-inner-product.md) → [多线性代数与行列式](axler-determinant.md)（内部顺序：[多线性形式、交错形式与置换](axler-determinant-multilinear.md) → [行列式的定义与性质](axler-determinant-definition.md) → [体积、可逆性与特征多项式](axler-determinant-volume.md)）。

矩阵与空间线：[多项式与代数基础](polynomials-basics.md) → [矩阵运算与行列式计算](matrix-operations-determinants.md) → [线性方程组、消元与矩阵的相抵](linear-systems-equivalence.md) → [线性变换、基变换与对偶空间](linear-transformations-matrix.md) → [模与代数结构](roman-modules.md) → [λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md) → [正交矩阵与 QR 分解](orthogonal-matrix-qr.md) → [张量积与双线性型](roman-tensor.md) → [二次型、合同变换与惯性定理](quadratic-forms-inertia.md) → [欧氏空间与酉空间](euclidean-unitary-space.md) → [双线性函数、辛形式与 Hermite 型](bilinear-forms.md)。

[模与代数结构](roman-modules.md)与[张量积与双线性型](roman-tensor.md)虽列为研究生线，但前者是 Jordan 标准形循环分解的代数预备，后者是二次型与双线性型的定义来源，故已按上述位置插入矩阵线。数值算法视角见[数值线性代数](../numerical-linear-algebra/index.md)；最优化中的二次型与正定性见[凸函数](../opt/convex-functions.md)。
