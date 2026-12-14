# 机器学习数学基础

本子模块 6 个页面，把《Mathematics for Machine Learning》（Deisenroth、Faisal、Ong）的六块内容整理成机器学习用得上的形式：线性代数与矩阵分解、解析几何、向量微积分、概率与分布、连续优化、从数据到模型。

它不替代[线性代数](../linear-algebra/index.md)、[概率与随机过程](../probability/index.md)、[最优化](../../opt/index.md)三个子模块：那三处讲数学本身，这里讲**机器学习怎么用这些数学**——每个结论都落到一个算法或一个建模选择上。

| 页面 | 主要内容 |
| :--- | :--- |
| [线性代数与矩阵分解](linear-algebra.md) | 向量空间与基变换、内积与正交投影、特征分解与谱定理、SVD 的几何意义、LU 与 Cholesky |
| [解析几何与几何变换](analytic-geometry.md) | 范数与距离、正交与旋转、仿射空间与仿射映射、行列式作为体积缩放 |
| [向量微积分与反向传播](vector-calculus.md) | 梯度、Jacobian、Hessian、链式法则的矩阵形式、Taylor 展开、矩阵求导恒等式、反向传播推导 |
| [概率、分布与推断](probability-distributions.md) | 常见分布与指数族、高斯分布的四条运算律、共轭先验、MLE 与 MAP、熵与 KL 散度 |
| [机器学习的连续优化](continuous-optimization.md) | 梯度下降与步长、动量与加速、凸性与 KKT、罚函数、随机梯度的方差 |
| [从数据到模型](models-from-data.md) | 经验风险与模型选择、线性回归与岭回归、PCA 的双重视角、GMM 与 EM、SVM 与核技巧 |

## 阅读顺序

[线性代数与矩阵分解](linear-algebra.md) → [解析几何与几何变换](analytic-geometry.md) → [向量微积分与反向传播](vector-calculus.md) → [概率、分布与推断](probability-distributions.md) → [机器学习的连续优化](continuous-optimization.md) → [从数据到模型](models-from-data.md)

前两页是语言（向量、矩阵、几何），第三、四页是两种不确定性视角（微分与概率），最后两页把它们用到模型上。若只想看懂深度学习里的反向传播，读第二、三页即可；想理解 PCA 与 EM，先读线性代数与概率两页。

数学工具本身的严格处理见[线性代数](../linear-algebra/index.md)与[实分析](../real-analysis/index.md)；工程实现与更多模型见[机器学习](../../ml/index.md)。
