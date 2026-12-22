# 向量微积分与反向传播

训练一个模型，最后要算的常常只是一个标量损失对几十万个参数的导数。参数是向量或矩阵，中间层又是向量到向量的映射，所以导数必须升级成梯度（gradient）、Jacobian 与 Hessian 三种对象。这一页按「方向 → 线性化 → 二阶信息 → 计算图」走一遍：先把梯度解释成最速上升方向，再把链式法则（chain rule）写成 Jacobian 的矩阵乘法，用 Taylor 展开把 Hessian 与牛顿法接起来，最后在计算图（computational graph）上实现反向传播（backpropagation）；它给后面的优化与训练提供求导工具，这里只保留机器学习用到的形式，严格处理见[多元函数微分学](../calculus/multivariable-differential.md)。

!!! tip "前置与后续"
    前置：偏导、全微分与链式法则见[多元函数微分学](../calculus/multivariable-differential.md)；内积、正定矩阵与特征分解见[线性代数](../linear-algebra/index.md)；一元 Taylor 公式见[Taylor 展开与极值](../calculus/single-variable-differential-taylor.md)；本子模块的地图见[机器学习数学基础](index.md)。
    后续：把梯度用于迭代见[梯度下降法](../opt/gradient-descent.md)与[牛顿法](../opt/newton.md)；反向传播在框架里的实现见[深度网络的训练：正则化、优化与归一化](../../cs/ml/deep-learning-training.md)；Jacobian 行列式作为换元因子见[随机变量与常见分布](../probability/foundations-random-variables.md)。

## 1. 梯度、方向导数与最速上升

偏导只回答坐标轴方向的变化率；可微性保证存在一个对所有方向同时有效的线性主部，把它写成向量就是梯度。下面的定理把方向导数与梯度联系起来，并给出最速上升方向。

!!! abstract "定义 1.1（方向导数与梯度）"
    设 $f:\mathbb{R}^D\to\mathbb{R}$，$\boldsymbol{x}_0\in\mathbb{R}^D$，$\boldsymbol{u}$ 是单位向量。若极限

    $$D_{\boldsymbol{u}}f(\boldsymbol{x}_0)=\lim_{t\to0^{+}}\frac{f(\boldsymbol{x}_0+t\boldsymbol{u})-f(\boldsymbol{x}_0)}{t}$$

    存在，则称它为 $f$ 沿 $\boldsymbol{u}$ 的**方向导数**（directional derivative）。若 $f$ 在 $\boldsymbol{x}_0$ 的全部偏导存在，则把行向量

    $$\nabla f(\boldsymbol{x}_0)=\big(\partial_1f(\boldsymbol{x}_0),\dots,\partial_Df(\boldsymbol{x}_0)\big)\in\mathbb{R}^{1\times D}$$

    称为 $f$ 在该点的**梯度**，其中 $\partial_i f$ 是对第 $i$ 个坐标的偏导，$\lVert\cdot\rVert$ 为欧氏范数。这里约定**分子布局**（numerator layout）：$\nabla f$ 是行向量，链式法则因此写成矩阵乘法；向量参数迭代时取 $\nabla f^\top$ 成列向量。

!!! abstract "定理 1.1（方向导数公式与最速上升）"
    设 $f$ 在 $\boldsymbol{x}_0$ 可微。则对任意单位向量 $\boldsymbol{u}$，

    $$D_{\boldsymbol{u}}f(\boldsymbol{x}_0)=\nabla f(\boldsymbol{x}_0)\boldsymbol{u};$$

    且当 $\nabla f(\boldsymbol{x}_0)\ne\boldsymbol{0}$ 时，右端在 $\boldsymbol{u}=\nabla f(\boldsymbol{x}_0)^\top/\lVert\nabla f(\boldsymbol{x}_0)\rVert$ 处取最大值 $\lVert\nabla f(\boldsymbol{x}_0)\rVert$，在相反方向取最小值 $-\lVert\nabla f(\boldsymbol{x}_0)\rVert$。

??? note "证明"
    **要证**：对任意单位向量 $\boldsymbol{u}$ 有 $D_{\boldsymbol{u}}f(\boldsymbol{x}_0)=\nabla f(\boldsymbol{x}_0)\boldsymbol{u}$；当 $\nabla f(\boldsymbol{x}_0)\ne\boldsymbol{0}$ 时，该值在 $\boldsymbol{u}=\nabla f(\boldsymbol{x}_0)^\top/\lVert\nabla f(\boldsymbol{x}_0)\rVert$ 处最大。

    **已知**：$f$ 在 $\boldsymbol{x}_0$ 可微，即 $f(\boldsymbol{x}_0+t\boldsymbol{u})=f(\boldsymbol{x}_0)+t\nabla f(\boldsymbol{x}_0)\boldsymbol{u}+o(t)$；$\lVert\boldsymbol{u}\rVert=1$；Cauchy–Schwarz 不等式 $\lvert\nabla f(\boldsymbol{x}_0)\boldsymbol{u}\rvert\le\lVert\nabla f(\boldsymbol{x}_0)\rVert\,\lVert\boldsymbol{u}\rVert$。

    **第一步（沿射线展开）**：把可微定义中的增量取为 $t\boldsymbol{u}$（$t>0$），除以 $t$ 得 $\frac{f(\boldsymbol{x}_0+t\boldsymbol{u})-f(\boldsymbol{x}_0)}{t}=\nabla f(\boldsymbol{x}_0)\boldsymbol{u}+o(1)$，令 $t\to0^{+}$ 即得方向导数公式。

    **第二步（比较方向）**：由 Cauchy–Schwarz，$\nabla f(\boldsymbol{x}_0)\boldsymbol{u}\le\lVert\nabla f(\boldsymbol{x}_0)\rVert$，等号当且仅当 $\boldsymbol{u}$ 与 $\nabla f(\boldsymbol{x}_0)^\top$ 同向；代入该方向取到最大值，代入相反方向取到 $-\lVert\nabla f(\boldsymbol{x}_0)\rVert$。

    **结论**：梯度方向是最速上升方向，负梯度方向是最速下降方向，且梯度模长就是最大方向导数。$\square$

梯度把「往哪走」与「有多陡」压进同一个向量：负梯度给下降方向、模长给变化率，这正是[机器学习的连续优化](continuous-optimization.md)中梯度下降的出发点。

## 2. Jacobian 与链式法则的矩阵形式

一层网络是 $\mathbb{R}^n\to\mathbb{R}^m$ 的映射，逐元素写偏导既冗长又容易错维；把全部偏导按「输出行、输入列」排成矩阵，就得到线性主部的完整表示。链式法则于是只是矩阵乘法。

!!! abstract "定义 2.1（Jacobian）"
    设 $f:\mathbb{R}^n\to\mathbb{R}^m$，$f(\boldsymbol{x})=(f_1(\boldsymbol{x}),\dots,f_m(\boldsymbol{x}))^\top$，且全部一阶偏导存在。则

    $$J_f(\boldsymbol{x})=\frac{\partial f(\boldsymbol{x})}{\partial\boldsymbol{x}}=\begin{pmatrix}\partial f_1/\partial x_1&\cdots&\partial f_1/\partial x_n\\ \vdots&&\vdots\\ \partial f_m/\partial x_1&\cdots&\partial f_m/\partial x_n\end{pmatrix}\in\mathbb{R}^{m\times n}$$

    称为 $f$ 的 **Jacobian**，$J_f(i,j)=\partial f_i/\partial x_j$。仿射映射（affine map）$f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$ 的 Jacobian 是 $A$；$m=1$ 时 $J_f$ 就是梯度行向量。当 $f$ 在 $\boldsymbol{x}_0$ 可微时，$J_f(\boldsymbol{x}_0)$ 是 $f$ 在该点的最佳线性逼近；方阵情形下 $\lvert\det J_f(\boldsymbol{x}_0)\rvert$ 是局部体积缩放因子。

!!! abstract "定理 2.1（链式法则的矩阵形式）"
    设 $g:\mathbb{R}^n\to\mathbb{R}^m$ 在 $\boldsymbol{x}$ 可微，$f:\mathbb{R}^m\to\mathbb{R}^p$ 在 $g(\boldsymbol{x})$ 可微，则 $f\circ g$ 在 $\boldsymbol{x}$ 可微，且

    $$J_{f\circ g}(\boldsymbol{x})=J_f(g(\boldsymbol{x}))\,J_g(\boldsymbol{x})\in\mathbb{R}^{p\times n}.$$

    特别地，若 $L:\mathbb{R}^m\to\mathbb{R}$ 是标量损失、$\boldsymbol{y}=g(\boldsymbol{x})$，则 $\nabla_{\boldsymbol{x}}L=\nabla_{\boldsymbol{y}}L\,J_g(\boldsymbol{x})$。

??? note "证明"
    **要证**：$J_{f\circ g}(\boldsymbol{x})=J_f(g(\boldsymbol{x}))J_g(\boldsymbol{x})$，且标量损失时 $\nabla_{\boldsymbol{x}}L=\nabla_{\boldsymbol{y}}L\,J_g(\boldsymbol{x})$。

    **已知**：$g(\boldsymbol{x}+\boldsymbol{h})=g(\boldsymbol{x})+J_g(\boldsymbol{x})\boldsymbol{h}+o(\lVert\boldsymbol{h}\rVert)$，$f(\boldsymbol{y}+\boldsymbol{k})=f(\boldsymbol{y})+J_f(\boldsymbol{y})\boldsymbol{k}+o(\lVert\boldsymbol{k}\rVert)$；$J_g\in\mathbb{R}^{m\times n}$、$J_f\in\mathbb{R}^{p\times m}$。

    **第一步（代入）**：令 $\boldsymbol{y}=g(\boldsymbol{x})$、$\boldsymbol{k}=J_g(\boldsymbol{x})\boldsymbol{h}+o(\lVert\boldsymbol{h}\rVert)$，则 $f(g(\boldsymbol{x}+\boldsymbol{h}))=f(\boldsymbol{y})+J_f(\boldsymbol{y})\boldsymbol{k}+o(\lVert\boldsymbol{k}\rVert)$。

    **第二步（收集线性项）**：$J_f\boldsymbol{k}=J_fJ_g\boldsymbol{h}+o(\lVert\boldsymbol{h}\rVert)$，且 $\lVert\boldsymbol{k}\rVert=O(\lVert\boldsymbol{h}\rVert)$ 使 $o(\lVert\boldsymbol{k}\rVert)=o(\lVert\boldsymbol{h}\rVert)$，故复合函数的线性主部是 $J_fJ_g\boldsymbol{h}$。

    **结论**：线性主部唯一，故 $J_{f\circ g}=J_fJ_g$；$p=1$ 时 $J_f$ 是行向量 $\nabla_{\boldsymbol{y}}L$，于是 $\nabla_{\boldsymbol{x}}L=\nabla_{\boldsymbol{y}}L\,J_g(\boldsymbol{x})$。$\square$

链式法则在矩阵语言里就是「相邻维度的矩阵相乘」，$(p\times m)(m\times n)=p\times n$；反向传播正是按拓扑逆序重复这条乘法，$\nabla_{\boldsymbol{x}}L=\nabla_{\boldsymbol{y}}L\,J_g(\boldsymbol{x})$ 是每个训练框架回传式的原型。

## 3. 矩阵求导：标量对矩阵的导数

模型的参数常常就是矩阵：一层线性映射的权重 $W\in\mathbb{R}^{m\times n}$，损失却是标量。要把「损失对 $W$ 的导数」写成同形状的矩阵，最省力的办法是先写微分，再用迹把它与梯度配对。

!!! abstract "定义 3.1（矩阵梯度与 Frobenius 内积）"
    设 $f:\mathbb{R}^{m\times n}\to\mathbb{R}$ 可微，$X\in\mathbb{R}^{m\times n}$。$f$ 对 $X$ 的**梯度** $\nabla_Xf\in\mathbb{R}^{m\times n}$ 由

    $$\mathrm{d}f=\operatorname{tr}\big((\nabla_Xf)^\top\mathrm{d}X\big)=\langle\nabla_Xf,\mathrm{d}X\rangle_F,\qquad \langle A,B\rangle_F=\operatorname{tr}(A^\top B)$$

    唯一确定，即 $(\nabla_Xf)_{ij}=\partial f/\partial X_{ij}$，其中 $\operatorname{tr}$ 是矩阵的迹。这里 $\langle\cdot,\cdot\rangle_F$ 称为 **Frobenius 内积**（Frobenius inner product），$\lVert X\rVert_F=\langle X,X\rangle_F^{1/2}$ 为 **Frobenius 范数**（Frobenius norm）；它把矩阵空间看成欧氏空间。矩阵梯度与 $X$ 同形；当 $X$ 退化为列向量时，它与第 1 节的行向量梯度互为转置。

!!! abstract "定理 3.1（二次型与最小二乘的梯度）"
    设公式中的乘法维度相容。则

    $$\nabla_{\boldsymbol{x}}(\boldsymbol{x}^\top A\boldsymbol{x})=\boldsymbol{x}^\top(A+A^\top),\qquad \nabla_X\lVert AX-B\rVert_F^2=2A^\top(AX-B).$$

??? note "证明"
    **要证**：两条梯度公式成立。

    **已知**：矩阵梯度的定义 $\mathrm{d}f=\operatorname{tr}\big((\nabla_Xf)^\top\mathrm{d}X\big)$；迹的循环性 $\operatorname{tr}(ABC)=\operatorname{tr}(BCA)$；$\mathrm{d}(\boldsymbol{x}^\top A\boldsymbol{x})=\mathrm{d}\boldsymbol{x}^\top A\boldsymbol{x}+\boldsymbol{x}^\top A\,\mathrm{d}\boldsymbol{x}$；$\mathrm{d}(AX-B)=A\,\mathrm{d}X$；$\lVert Y\rVert_F^2=\operatorname{tr}(Y^\top Y)$。

    **第一步（二次型）**：$\mathrm{d}(\boldsymbol{x}^\top A\boldsymbol{x})=\mathrm{d}\boldsymbol{x}^\top A\boldsymbol{x}+\boldsymbol{x}^\top A\,\mathrm{d}\boldsymbol{x}=\boldsymbol{x}^\top(A^\top+A)\,\mathrm{d}\boldsymbol{x}$，故行向量梯度为 $\boldsymbol{x}^\top(A+A^\top)$。

    **第二步（最小二乘）**：记 $R=AX-B$，则 $\mathrm{d}\lVert R\rVert_F^2=2\operatorname{tr}(R^\top A\,\mathrm{d}X)=\operatorname{tr}\big([2A^\top R]^\top\mathrm{d}X\big)$，故 $\nabla_X\lVert AX-B\rVert_F^2=2A^\top(AX-B)$。

    **结论**：两条公式都可由「先展开微分、再凑成 $\operatorname{tr}(G^\top\mathrm{d}X)$」得到，$G$ 即梯度；它们分别支撑二次型损失与最小二乘的梯度计算。$\square$

手算中最常用的是下面几条，全部按本页约定（向量梯度为行向量、矩阵梯度与参数同形）：

| 函数 | 梯度 | 条件 |
| :--- | :--- | :--- |
| $\boldsymbol{a}^\top\boldsymbol{x}$ | $\boldsymbol{a}^\top$ | 无 |
| $\boldsymbol{x}^\top B\boldsymbol{x}$ | $\boldsymbol{x}^\top(B+B^\top)$ | 无 |
| $\operatorname{tr}(X^\top AX)$ | $(A+A^\top)X$ | 无 |
| $\lVert X\rVert_F^2$ | $2X$ | 无 |
| $\lVert AX-B\rVert_F^2$ | $2A^\top(AX-B)$ | 无 |
| $\log\det X$ | $(X^{-1})^\top$ | $X$ 可逆 |

用法只有一句：先展开微分，把 $\mathrm{d}X$ 移到最右边，凑成 $\operatorname{tr}(G^\top\mathrm{d}X)$，则 $G$ 就是梯度；循环置换 $\operatorname{tr}(ABC)=\operatorname{tr}(BCA)$ 是唯一需要的技巧。最小二乘与岭回归的梯度都由这张表直接得到，是训练线性模型时最高频的公式。

## 4. Hessian、Taylor 展开与牛顿法

梯度只给切平面，决定「往哪走」；Hessian 给曲率，决定「走多远、这一步是不是极小」。二阶 Taylor 展开把两层信息装进一个二次模型，牛顿法每步跳到这个模型的最小点。

!!! abstract "定义 4.1（Hessian）"
    设 $f:\mathbb{R}^D\to\mathbb{R}$ 二阶可微。把

    $$H_f(\boldsymbol{x})=\nabla^2f(\boldsymbol{x})=\begin{pmatrix}\partial^2f/\partial x_1^2&\cdots&\partial^2f/\partial x_1\partial x_D\\ \vdots&&\vdots\\ \partial^2f/\partial x_D\partial x_1&\cdots&\partial^2f/\partial x_D^2\end{pmatrix}\in\mathbb{R}^{D\times D}$$

    称为 $f$ 的 **Hessian**。当 $f$ 二阶连续可微时混合偏导可换序，$H_f$ 对称，因而有实特征值与正交特征向量组；在驻点处，$H_f$ 正定、负定、不定分别对应局部极小、局部极大与鞍点。

!!! abstract "定理 4.1（一阶与二阶 Taylor 展开）"
    设 $f:\mathbb{R}^D\to\mathbb{R}$ 在 $\boldsymbol{x}_0$ 二阶连续可微，$\boldsymbol{\delta}=\boldsymbol{x}-\boldsymbol{x}_0$。则

    $$f(\boldsymbol{x}_0+\boldsymbol{\delta})=f(\boldsymbol{x}_0)+\nabla f(\boldsymbol{x}_0)\boldsymbol{\delta}+o(\lVert\boldsymbol{\delta}\rVert),$$

    $$f(\boldsymbol{x}_0+\boldsymbol{\delta})=f(\boldsymbol{x}_0)+\nabla f(\boldsymbol{x}_0)\boldsymbol{\delta}+\tfrac12\boldsymbol{\delta}^\top H_f(\boldsymbol{x}_0)\boldsymbol{\delta}+o(\lVert\boldsymbol{\delta}\rVert^2).$$

??? note "证明"
    **要证**：两条展开式成立，余项分别为 $o(\lVert\boldsymbol{\delta}\rVert)$ 与 $o(\lVert\boldsymbol{\delta}\rVert^2)$。

    **已知**：一元 Taylor 公式 $g(1)=g(0)+g'(0)+\int_0^1(1-t)g''(t)\,\mathrm{d}t$；令 $g(t)=f(\boldsymbol{x}_0+t\boldsymbol{\delta})$，则 $g'(t)=\nabla f(\boldsymbol{x}_0+t\boldsymbol{\delta})\boldsymbol{\delta}$、$g''(t)=\boldsymbol{\delta}^\top H_f(\boldsymbol{x}_0+t\boldsymbol{\delta})\boldsymbol{\delta}$；$H_f$ 在 $\boldsymbol{x}_0$ 连续。

    **第一步（化为一元）**：沿线段定义 $g$，则 $f(\boldsymbol{x}_0+\boldsymbol{\delta})=g(1)$，问题化为一元展开。

    **第二步（二阶项）**：$g(0)=f(\boldsymbol{x}_0)$、$g'(0)=\nabla f(\boldsymbol{x}_0)\boldsymbol{\delta}$，且 $g''(t)=\boldsymbol{\delta}^\top H_f(\boldsymbol{x}_0)\boldsymbol{\delta}+o(\lVert\boldsymbol{\delta}\rVert^2)$ 对 $t\in[0,1]$ 一致；又 $\int_0^1(1-t)\,\mathrm{d}t=\tfrac12$，故 $g(1)=g(0)+g'(0)+\tfrac12\boldsymbol{\delta}^\top H_f(\boldsymbol{x}_0)\boldsymbol{\delta}+o(\lVert\boldsymbol{\delta}\rVert^2)$。

    **第三步（一阶项）**：二次项是 $O(\lVert\boldsymbol{\delta}\rVert^2)=o(\lVert\boldsymbol{\delta}\rVert)$，删去它即得第一式。

    **结论**：一阶项是切平面，二阶项是 Hessian 定义的抛物面；两者之差决定局部是碗、鞍还是平坦。$\square$

!!! abstract "命题 4.1（牛顿步是二次模型的极小点）"
    设 $\boldsymbol{x}_k$ 为当前迭代点，$H=H_f(\boldsymbol{x}_k)$ 正定，二次模型

    $$m(\boldsymbol{x})=f(\boldsymbol{x}_k)+\nabla f(\boldsymbol{x}_k)(\boldsymbol{x}-\boldsymbol{x}_k)+\tfrac12(\boldsymbol{x}-\boldsymbol{x}_k)^\top H(\boldsymbol{x}-\boldsymbol{x}_k).$$

    则 $m$ 的唯一极小点是 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-H^{-1}\nabla f(\boldsymbol{x}_k)^\top$，即**牛顿步**。

??? note "证明"
    **要证**：二次模型 $m$ 的唯一极小点是 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-H^{-1}\nabla f(\boldsymbol{x}_k)^\top$。

    **已知**：$H$ 对称正定；$\nabla m(\boldsymbol{x})=\nabla f(\boldsymbol{x}_k)+(\boldsymbol{x}-\boldsymbol{x}_k)^\top H$，$\nabla^2m=H$。

    **第一步（一阶条件）**：令 $\nabla m(\boldsymbol{x})=\boldsymbol{0}$ 并转置，得 $H(\boldsymbol{x}-\boldsymbol{x}_k)=-\nabla f(\boldsymbol{x}_k)^\top$，故驻点为 $\boldsymbol{x}_k-H^{-1}\nabla f(\boldsymbol{x}_k)^\top$。

    **第二步（二阶条件与下降）**：$H$ 正定，故 $m$ 严格凸、该驻点是唯一全局极小点；代回得 $m(\boldsymbol{x}_{k+1})=f(\boldsymbol{x}_k)-\tfrac12\nabla f(\boldsymbol{x}_k)H^{-1}\nabla f(\boldsymbol{x}_k)^\top<f(\boldsymbol{x}_k)$（梯度非零时）。$\square$

牛顿法用 $H^{-1}$ 同时做两件事：把梯度旋转到主曲率方向，并按曲率缩放步长；代价是解一个 $D\times D$ 线性系统（$O(D^3)$），且 $H$ 不正定时方向未必下降，实践中要加阻尼或线搜索。这与[机器学习的连续优化](continuous-optimization.md)中的梯度下降构成二阶与一阶两种选择。

## 5. 反向传播：计算图上的链式法则

深度网络是成百上千个基本函数的复合，按链式法则显式展开会指数膨胀。计算图把函数拆成节点与边，前向只算一次并保存中间值，反向按拓扑逆序把 Jacobian 乘回去；这就是反向传播，也是自动微分（automatic differentiation）的反向模式。

!!! abstract "定义 5.1（计算图与前向传播）"
    把函数复合拆成基本运算：输入变量 $x_1,\dots,x_d$，中间变量 $x_{d+1},\dots,x_{D-1}$，输出 $x_D$，每个非输入变量写成

    $$x_i=g_i(x_{Pa(i)}),\qquad i=d+1,\dots,D,$$

    其中 $Pa(i)$ 是 $x_i$ 的父节点集合，$g_i$ 是加法、乘法、$\exp$、$\tanh$ 等基本函数；矩阵变量按元素拉直为向量处理。按拓扑序依次求值就是**前向传播**（forward pass），中间值被保存下来供反向使用。

!!! abstract "定理 5.1（反向传播的递推）"
    设 $L=x_D$ 为标量输出，$x_i$ 的维数为 $d_i$，记 $\bar x_i=\partial L/\partial x_i\in\mathbb{R}^{1\times d_i}$。则 $\bar x_D=1$，且对 $i<D$，

    $$\bar x_i=\sum_{j:\,i\in Pa(j)}\bar x_j\,\frac{\partial g_j}{\partial x_i},$$

    其中 $\partial g_j/\partial x_i$ 是 $g_j$ 对其父节点 $x_i$ 的 Jacobian（$d_j\times d_i$）；反向按拓扑逆序计算，每个中间值只算一次。

??? note "证明"
    **要证**：$\bar x_D=1$，且每个中间变量的梯度满足 $\bar x_i=\sum_{j:i\in Pa(j)}\bar x_j\,\partial g_j/\partial x_i$。

    **已知**：$x_i=g_i(x_{Pa(i)})$、$L=x_D$；链式法则见定理 2.1；$x_i$ 可能经多条路径影响 $L$。

    **第一步（输出）**：$\bar x_D=\partial x_D/\partial x_D=1$。

    **第二步（单条边）**：若 $x_i\in Pa(j)$，把 $L$ 沿 $x_j$ 依赖 $x_i$ 的路径用定理 2.1 展开，该路径贡献 $\bar x_j\,\partial g_j/\partial x_i$。

    **第三步（多条路径相加）**：$x_i$ 的全部下游节点 $\{j:i\in Pa(j)\}$ 给出全部路径，总导数等于各路径贡献之和；前向已保存所有 $x_i$，局部 Jacobian 可在已知点求值，按拓扑逆序一遍算完。

    **结论**：反向传播就是计算图上逆序执行的矩阵形式链式法则；标量输出时一次反向得到全部参数梯度，代价与前向同阶。$\square$

反向模式对「多输入、单输出」最划算：一次反向就得到全部输入的梯度，代价约为前向的两倍；神经网络输入维高、输出是一个标量损失，所以训练用反向模式，多层时逐层重复同一递推。

!!! abstract "命题 5.1（两层网络的梯度）"
    设网络

    $$\boldsymbol{z}_1=W_1\boldsymbol{x}+\boldsymbol{b}_1,\qquad \boldsymbol{h}=\sigma(\boldsymbol{z}_1),\qquad \hat y=\boldsymbol{w}_2\boldsymbol{h}+b_2,\qquad L=\tfrac12(\hat y-y)^2,$$

    其中 $\sigma$ 逐元素作用，$\odot$ 表示逐元素乘积，$\boldsymbol{w}_2$ 是行向量，$D_h$ 是隐藏层维数；向量梯度取行向量，矩阵梯度与参数同形（定义 3.1）。记 $\delta_2=\hat y-y$、$\boldsymbol{\delta}_1=(\delta_2\boldsymbol{w}_2)\odot\sigma'(\boldsymbol{z}_1)\in\mathbb{R}^{1\times D_h}$，则

    $$\frac{\partial L}{\partial\boldsymbol{w}_2}=\delta_2\boldsymbol{h}^\top,\quad \frac{\partial L}{\partial b_2}=\delta_2,\quad \frac{\partial L}{\partial W_1}=\boldsymbol{\delta}_1^\top\boldsymbol{x}^\top,\quad \frac{\partial L}{\partial\boldsymbol{b}_1}=\boldsymbol{\delta}_1.$$

??? note "推导"
    **目标**：从标量损失 $L$ 出发，反向推出 $\boldsymbol{w}_2,b_2,W_1,\boldsymbol{b}_1$ 的四个梯度。

    **已知**：$\boldsymbol{z}_1=W_1\boldsymbol{x}+\boldsymbol{b}_1$、$\boldsymbol{h}=\sigma(\boldsymbol{z}_1)$、$\hat y=\boldsymbol{w}_2\boldsymbol{h}+b_2$、$L=\tfrac12(\hat y-y)^2$；定理 2.1 的链式法则与定理 5.1 的递推；向量梯度取行向量、矩阵梯度取与参数同形（定义 3.1）。

    **第一步（输出层）**：$\partial L/\partial\hat y=\hat y-y=\delta_2$，故 $\partial L/\partial\boldsymbol{w}_2=\delta_2\boldsymbol{h}^\top$、$\partial L/\partial b_2=\delta_2$。

    **第二步（传到隐藏层）**：$\partial L/\partial\boldsymbol{h}=\delta_2\boldsymbol{w}_2$，逐元素乘激活导数得 $\boldsymbol{\delta}_1=\partial L/\partial\boldsymbol{z}_1=(\delta_2\boldsymbol{w}_2)\odot\sigma'(\boldsymbol{z}_1)$。

    **第三步（隐藏层参数）**：由 $\mathrm{d}\boldsymbol{z}_1=(\mathrm{d}W_1)\boldsymbol{x}+\mathrm{d}\boldsymbol{b}_1$ 及链式法则（定理 2.1）得 $\partial L/\partial W_1=\boldsymbol{\delta}_1^\top\boldsymbol{x}^\top$、$\partial L/\partial\boldsymbol{b}_1=\boldsymbol{\delta}_1$。

    **结论**：权重梯度是「本层误差 × 本层输入」的外积；误差往输入方向传时，先乘下一层权重，再过本层激活导数。$\square$

## 例题

!!! example "例 3.1（标量对矩阵求导）"
    取 $A=\begin{pmatrix}1&2\\0&1\end{pmatrix}$、$B=\begin{pmatrix}1&0\\2&1\end{pmatrix}$、$X=\begin{pmatrix}1&-1\\0&2\end{pmatrix}$，令 $f(X)=\lVert AX-B\rVert_F^2+\lambda\lVert X\rVert_F^2$，$\lambda=0.5$。求 $\nabla_Xf$ 与 $f(X)$。

??? note "解答"
    $AX=\begin{pmatrix}1&3\\0&2\end{pmatrix}$，残差 $R=AX-B=\begin{pmatrix}0&3\\-2&1\end{pmatrix}$，故 $\lVert R\rVert_F^2=0+9+4+1=14$、$\lVert X\rVert_F^2=1+1+0+4=6$，$f=14+0.5\times6=17$。

    由定理 3.1 与本节恒等式表，$\nabla_Xf=2A^\top R+2\lambda X$。而 $A^\top R=\begin{pmatrix}1&0\\2&1\end{pmatrix}\begin{pmatrix}0&3\\-2&1\end{pmatrix}=\begin{pmatrix}0&3\\-2&7\end{pmatrix}$，故

    $$\nabla_Xf=2\begin{pmatrix}0&3\\-2&7\end{pmatrix}+\begin{pmatrix}1&-1\\0&2\end{pmatrix}=\begin{pmatrix}1&5\\-4&16\end{pmatrix}.$$

    第一项把残差经 $A^\top$ 投回参数空间，第二项把 $X$ 拉向零：$\lambda$ 越大收缩越强。$\square$

!!! example "例 5.1（两层网络梯度手算）"
    两层网络：$\boldsymbol{x}=(1,-1)^\top$，$W_1=\begin{pmatrix}2&1\\-1&1\end{pmatrix}$、$\boldsymbol{b}_1=(0,1)^\top$，$\sigma=\mathrm{ReLU}$（修正线性单元），$\boldsymbol{w}_2=(1,-2)$（行向量）、$b_2=0.5$，目标 $y=2$，损失 $L=\tfrac12(\hat y-y)^2$。手工完成一次前向与反向，写出四个参数的梯度。

??? note "解答"
    前向：$\boldsymbol{z}_1=W_1\boldsymbol{x}+\boldsymbol{b}_1=(1,-1)^\top$，$\boldsymbol{h}=\sigma(\boldsymbol{z}_1)=(1,0)^\top$，$\hat y=\boldsymbol{w}_2\boldsymbol{h}+b_2=1.5$，故 $\delta_2=\hat y-y=-0.5$，$L=0.125$。

    输出层：$\partial L/\partial\boldsymbol{w}_2=\delta_2\boldsymbol{h}^\top=(-0.5,0)$，$\partial L/\partial b_2=-0.5$。

    传到隐藏层：$\partial L/\partial\boldsymbol{h}=\delta_2\boldsymbol{w}_2=(-0.5,1)$，逐元素乘 $\sigma'(\boldsymbol{z}_1)=(1,0)$ 得 $\boldsymbol{\delta}_1=(-0.5,0)$——第二个隐藏单元被 ReLU 关掉，梯度分量全为零。

    隐藏层参数：$\partial L/\partial W_1=\boldsymbol{\delta}_1^\top\boldsymbol{x}^\top=\begin{pmatrix}-0.5\\0\end{pmatrix}(1,-1)=\begin{pmatrix}-0.5&0.5\\0&0\end{pmatrix}$，$\partial L/\partial\boldsymbol{b}_1=\boldsymbol{\delta}_1=(-0.5,0)$；权重梯度均为「本层误差 × 本层输入」的外积。

## 习题

1. 函数 $f(x,y)=(x+y)^2+\sin(xy)$。把计算图写成 $a=x+y$、$b=a^2$、$c=xy$、$d=\sin c$、$f=b+d$，在 $(1,0)$ 处用反向传播求 $\partial f/\partial x$ 与 $\partial f/\partial y$；指出哪些变量有两条出边，并解释为什么它们的贡献要相加。
2. 设 $f(\boldsymbol{x})=\tfrac12\boldsymbol{x}^\top A\boldsymbol{x}-\boldsymbol{b}^\top\boldsymbol{x}$，$A=\begin{pmatrix}4&1\\1&3\end{pmatrix}$、$\boldsymbol{b}=(1,2)^\top$。写出 $\boldsymbol{x}_0=\boldsymbol{0}$ 处的一阶、二阶 Taylor 模型，求牛顿步与精确极小点，并说明为什么牛顿法一步到位。

??? note "习题答案"
    **1.** 在 $(1,0)$ 处 $a=1$、$b=1$、$c=0$、$d=0$、$f=1$。反向：$\partial f/\partial b=\partial f/\partial d=1$，$\partial f/\partial a=2a=2$，$\partial f/\partial c=\cos c=1$。$x$ 有两条出边（经 $a$ 与经 $c$），故 $\partial f/\partial x=2a\cdot1+\cos c\cdot y=2$；$y$ 同样有两条出边，$\partial f/\partial y=2a\cdot1+\cos c\cdot x=2+1=3$。两条路径的贡献必须相加，因为 $x$ 的微小变化同时改变 $a$ 与 $c$，$f$ 的总变化是两部分之和。

    **2.** $f(\boldsymbol{0})=0$、$\nabla f(\boldsymbol{0})=-\boldsymbol{b}^\top=(-1,-2)$、$H=A$。一阶模型 $m_1(\boldsymbol{x})=-x_1-2x_2$；二阶模型 $m_2(\boldsymbol{x})=-x_1-2x_2+2x_1^2+x_1x_2+\tfrac32x_2^2$。令 $\nabla m_2=\boldsymbol{x}^\top A-\boldsymbol{b}^\top=\boldsymbol{0}$，转置得 $A\boldsymbol{x}=\boldsymbol{b}$，故牛顿步 $\boldsymbol{x}_1=A^{-1}\boldsymbol{b}=\tfrac1{11}(1,7)^\top\approx(0.0909,0.6364)$；它也是精确极小点，因为 $f$ 为二次函数，二阶 Taylor 余项为零，$m_2\equiv f$，所以模型的极小点就是 $f$ 的极小点。

## 相关页面

- 同模块：[机器学习数学基础](index.md)、[概率、分布与推断](probability-distributions.md)与[机器学习的连续优化](continuous-optimization.md)：本子模块地图；协方差的谱分解与列向量梯度迭代分别在两页展开（第 4 节）。
- 先修：[多元函数微分学](../calculus/multivariable-differential.md)与[线性代数](../linear-algebra/index.md)：方向导数、全微分与正定矩阵、特征分解的严格版本（第 1、4 节）。
- 后续/应用：[梯度下降法](../opt/gradient-descent.md)、[牛顿法](../opt/newton.md)与[深度网络的训练：正则化、优化与归一化](../../cs/ml/deep-learning-training.md)：把本页的梯度与 Hessian 变成迭代、把反向传播落到训练实现（第 4、5 节）。
