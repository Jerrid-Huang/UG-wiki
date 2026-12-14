# 向量微积分与反向传播

训练一个模型，最后要算的常常只是一个标量损失对几十万个参数的导数。参数是向量或矩阵，中间层又是向量到向量的映射，所以「导数」必须升级成三种对象：梯度、Jacobian 与 Hessian。这一页按「方向 → 线性化 → 二阶信息 → 计算图」走一遍：先把梯度解释成最速上升方向，再把链式法则写成 Jacobian 的矩阵乘法，接着给出矩阵求导的恒等式表，用 Taylor 展开把 Hessian 与牛顿法接起来，最后在计算图上把同一套链式法则实现成反向传播。

!!! tip "前置与后续"
    前置：偏导、全微分、方向导数与多元链式法则见[多变量微分](../calculus/multivariable-differential.md)；内积、正定矩阵与特征分解见[线性代数](../linear-algebra/index.md)；一元 Taylor 公式见[一元 Taylor 展开](../calculus/single-variable-differential-taylor.md)。
    后续：把梯度用于迭代见[梯度下降](../../opt/gradient-descent.md)与[牛顿法](../../opt/newton.md)；反向传播在框架里的实现见[深度网络的训练](../../ml/deep-learning-training.md)；Jacobian 行列式作为换元因子见[随机变量与分布](../probability/foundations-random-variables.md)。

## 1. 梯度、方向导数与最速上升

偏导只回答坐标轴方向的变化率：固定其余坐标，让一个变量动。可微性保证存在同一个线性主部在所有方向上同时有效；把这个线性主部写成向量，就是梯度。接下来的定理说明，梯度的两个几何性质——最速上升与垂直于等值面——都由这一条线性性推出。

!!! abstract "定义 1.1（方向导数）"
    设 $f:\mathbb{R}^D\to\mathbb{R}$ 在 $\boldsymbol{x}_0$ 的某邻域内有定义，$\boldsymbol{u}$ 是单位向量。若极限

    $$D_{\boldsymbol{u}}f(\boldsymbol{x}_0)=\lim_{t\to0^{+}}\frac{f(\boldsymbol{x}_0+t\boldsymbol{u})-f(\boldsymbol{x}_0)}{t}$$

    存在，则称它为 $f$ 沿 $\boldsymbol{u}$ 的**方向导数**。这里必须取 $t\to0^{+}$：$\boldsymbol{u}$ 与 $-\boldsymbol{u}$ 是两个不同的方向，单侧极限才能区分它们。

!!! abstract "定义 1.2（梯度）"
    若 $f$ 在 $\boldsymbol{x}_0$ 的全部偏导存在，则把

    $$\nabla f(\boldsymbol{x}_0)=\big(\partial_1f(\boldsymbol{x}_0),\ \dots,\ \partial_Df(\boldsymbol{x}_0)\big)\in\mathbb{R}^{1\times D}$$

    称为 $f$ 在 $\boldsymbol{x}_0$ 的**梯度**。这里采用**分子布局**：梯度是行向量，于是链式法则可以写成矩阵乘法而不必来回转置；$\partial_i f$ 是 $f$ 对第 $i$ 个坐标的偏导。

!!! abstract "定理 1.1（方向导数公式与最速上升）"
    设 $f$ 在 $\boldsymbol{x}_0$ 可微。则对任意单位向量 $\boldsymbol{u}$，

    $$D_{\boldsymbol{u}}f(\boldsymbol{x}_0)=\nabla f(\boldsymbol{x}_0)\boldsymbol{u};$$

    且当 $\nabla f(\boldsymbol{x}_0)\ne\boldsymbol0$ 时，右端在 $\boldsymbol{u}=\nabla f(\boldsymbol{x}_0)^\top/\lVert\nabla f(\boldsymbol{x}_0)\rVert$ 处取最大值 $\lVert\nabla f(\boldsymbol{x}_0)\rVert$，在相反方向取最小值 $-\lVert\nabla f(\boldsymbol{x}_0)\rVert$；梯度还与过 $\boldsymbol{x}_0$ 的等值面正交。

??? note "证明"
    **要证**：对任意单位向量 $\boldsymbol{u}$ 有 $D_{\boldsymbol{u}}f(\boldsymbol{x}_0)=\nabla f(\boldsymbol{x}_0)\boldsymbol{u}$；当 $\nabla f(\boldsymbol{x}_0)\ne\boldsymbol0$ 时，该值在 $\boldsymbol{u}=\nabla f(\boldsymbol{x}_0)^\top/\lVert\nabla f(\boldsymbol{x}_0)\rVert$ 处最大。

    **已知**：$f$ 在 $\boldsymbol{x}_0$ 可微，即 $f(\boldsymbol{x}_0+t\boldsymbol{u})=f(\boldsymbol{x}_0)+t\nabla f(\boldsymbol{x}_0)\boldsymbol{u}+o(t)$（$t\to0$）；Cauchy–Schwarz 不等式 $\lvert\nabla f\boldsymbol{u}\rvert\le\lVert\nabla f\rVert\,\lVert\boldsymbol{u}\rVert$；$\lVert\boldsymbol{u}\rVert=1$。

    **第一步（沿射线展开）**：由可微定义，

    $$\frac{f(\boldsymbol{x}_0+t\boldsymbol{u})-f(\boldsymbol{x}_0)}{t}=\nabla f(\boldsymbol{x}_0)\boldsymbol{u}+o(1),$$

    令 $t\to0^{+}$ 即得方向导数的公式。

    **第二步（用 Cauchy–Schwarz 比较方向）**：$\nabla f\boldsymbol{u}\le\lVert\nabla f\rVert\,\lVert\boldsymbol{u}\rVert=\lVert\nabla f\rVert$，等号当且仅当 $\boldsymbol{u}$ 与 $\nabla f^\top$ 同向；取 $\boldsymbol{u}=-\nabla f^\top/\lVert\nabla f\rVert$ 得 $-\lVert\nabla f\rVert$。

    **第三步（等值面正交）**：设曲线 $\boldsymbol{\gamma}(t)$ 落在等值面 $f=f(\boldsymbol{x}_0)$ 上且 $\boldsymbol{\gamma}(0)=\boldsymbol{x}_0$，则

    $$0=\frac{\mathrm{d}}{\mathrm{d}t}f(\boldsymbol{\gamma}(t))\Big|_{t=0}=\nabla f(\boldsymbol{x}_0)\boldsymbol{\gamma}'(0),$$

    故等值面的切向量与 $\nabla f^\top$ 正交。

    **结论**：梯度方向是最速上升方向、负梯度是最速下降方向，模长就是该方向的方向导数；梯度因此同时编码了「往哪走」与「有多陡」。$\square$

## 2. Jacobian 与链式法则的矩阵形式

一层网络是 $\mathbb{R}^n\to\mathbb{R}^m$ 的映射，输入与输出都是向量。逐元素写偏导既冗长又容易错维；把全部偏导按「输出行、输入列」排成矩阵，就得到线性主部的完整表示。链式法则于是只是矩阵乘法。深度学习框架常把梯度存成与参数同形（分母布局），那正好是本页梯度的转置；读任何求导公式前先确认布局。

!!! abstract "定义 2.1（Jacobian）"
    设 $f:\mathbb{R}^n\to\mathbb{R}^m$，$f(\boldsymbol{x})=(f_1(\boldsymbol{x}),\dots,f_m(\boldsymbol{x}))^\top$。若全部一阶偏导存在，则

    $$J_f(\boldsymbol{x})=\frac{\partial f(\boldsymbol{x})}{\partial\boldsymbol{x}}=\begin{pmatrix}\partial f_1/\partial x_1&\cdots&\partial f_1/\partial x_n\\ \vdots & & \vdots \\ \partial f_m/\partial x_1&\cdots&\partial f_m/\partial x_n\end{pmatrix}\in\mathbb{R}^{m\times n}$$

    称为 $f$ 的 **Jacobian**，$J_f(i,j)=\partial f_i/\partial x_j$。仿射映射 $f(\boldsymbol{x})=A\boldsymbol{x}+\boldsymbol{b}$ 的 Jacobian 是 $A$；$m=1$ 时 Jacobian 退化为梯度行向量。当 $f$ 在 $\boldsymbol{x}_0$ 可微时，$J_f(\boldsymbol{x}_0)$ 是 $f$ 在该点的最佳线性逼近；方阵情形下 $\lvert\det J_f(\boldsymbol{x}_0)\rvert$ 是局部体积缩放因子。

!!! abstract "定理 2.1（链式法则的矩阵形式）"
    设 $g:\mathbb{R}^n\to\mathbb{R}^m$ 在 $\boldsymbol{x}$ 可微，$f:\mathbb{R}^m\to\mathbb{R}^p$ 在 $g(\boldsymbol{x})$ 可微，则 $f\circ g$ 在 $\boldsymbol{x}$ 可微，且

    $$J_{f\circ g}(\boldsymbol{x})=J_f(g(\boldsymbol{x}))\,J_g(\boldsymbol{x})\in\mathbb{R}^{p\times n}.$$

    特别地，若 $L:\mathbb{R}^m\to\mathbb{R}$ 是标量损失、$\boldsymbol{y}=g(\boldsymbol{x})$，则 $\nabla_{\boldsymbol{x}}L=\nabla_{\boldsymbol{y}}L\,J_g(\boldsymbol{x})$。

??? note "证明"
    **要证**：复合函数的 Jacobian 等于两个 Jacobian 的乘积。

    **已知**：$g(\boldsymbol{x}+\boldsymbol{h})=g(\boldsymbol{x})+J_g(\boldsymbol{x})\boldsymbol{h}+o(\lVert\boldsymbol{h}\rVert)$，$f(\boldsymbol{y}+\boldsymbol{k})=f(\boldsymbol{y})+J_f(\boldsymbol{y})\boldsymbol{k}+o(\lVert\boldsymbol{k}\rVert)$；$J_g\in\mathbb{R}^{m\times n}$、$J_f\in\mathbb{R}^{p\times m}$，乘积良定义。

    **第一步（代入）**：令 $\boldsymbol{y}=g(\boldsymbol{x})$、$\boldsymbol{k}=J_g\boldsymbol{h}+o(\lVert\boldsymbol{h}\rVert)$，则

    $$f(g(\boldsymbol{x}+\boldsymbol{h}))=f(\boldsymbol{y})+J_f\boldsymbol{k}+o(\lVert\boldsymbol{k}\rVert).$$

    **第二步（收集线性项）**：$J_f\boldsymbol{k}=J_fJ_g\boldsymbol{h}+J_f\,o(\lVert\boldsymbol{h}\rVert)$，而 $\lVert J_f\,o(\lVert\boldsymbol{h}\rVert)\rVert=o(\lVert\boldsymbol{h}\rVert)$；又 $\lVert\boldsymbol{k}\rVert\le\lVert J_g\rVert\,\lVert\boldsymbol{h}\rVert+o(\lVert\boldsymbol{h}\rVert)$ 使 $o(\lVert\boldsymbol{k}\rVert)=o(\lVert\boldsymbol{h}\rVert)$。

    **第三步（识别 Jacobian）**：复合函数的线性主部是 $J_fJ_g\boldsymbol{h}$，由线性主部的唯一性，其 Jacobian 就是 $J_fJ_g$。

    **结论**：链式法则在矩阵语言里就是「相邻维度的矩阵相乘」，$(p\times m)(m\times n)=p\times n$；标量损失时 $\nabla_{\boldsymbol{x}}L=\nabla_{\boldsymbol{y}}L\,J_g(\boldsymbol{x})$ 是一条行向量右乘回传。$\square$

## 3. 矩阵求导：标量对矩阵的导数

模型的参数常常就是矩阵：一层线性映射的权重 $W\in\mathbb{R}^{m\times n}$，损失却是标量。要把「损失对 $W$ 的导数」写成同形状的矩阵，最省力的办法是先写微分，再用迹把微分与梯度配对。

!!! abstract "定义 3.1（矩阵梯度与 Frobenius 内积）"
    设 $f:\mathbb{R}^{m\times n}\to\mathbb{R}$ 可微。$f$ 对 $X$ 的**梯度** $\nabla_Xf\in\mathbb{R}^{m\times n}$ 由

    $$\mathrm{d}f=\operatorname{tr}\big((\nabla_Xf)^\top\mathrm{d}X\big)=\langle\nabla_Xf,\mathrm{d}X\rangle_F,\qquad \langle A,B\rangle_F=\operatorname{tr}(A^\top B)$$

    唯一确定，即 $(\nabla_Xf)_{ij}=\partial f/\partial X_{ij}$。$\langle\cdot,\cdot\rangle_F$ 称为 **Frobenius 内积**，它把矩阵空间看成普通的欧氏空间。

!!! abstract "定理 3.1（二次型与最小二乘的梯度）"
    设公式中的乘法都有定义。则

    $$\nabla_{\boldsymbol{x}}(\boldsymbol{x}^\top A\boldsymbol{x})=\boldsymbol{x}^\top(A+A^\top),\qquad \nabla_X\lVert AX-B\rVert_F^2=2A^\top(AX-B).$$

??? note "证明"
    **要证**：两条梯度公式成立。

    **已知**：矩阵梯度的定义 $\mathrm{d}f=\operatorname{tr}\big((\nabla_Xf)^\top\mathrm{d}X\big)$；迹的循环性 $\operatorname{tr}(ABC)=\operatorname{tr}(BCA)$；$\mathrm{d}(\boldsymbol{x}^\top A\boldsymbol{x})=\mathrm{d}\boldsymbol{x}^\top A\boldsymbol{x}+\boldsymbol{x}^\top A\,\mathrm{d}\boldsymbol{x}$；$\mathrm{d}(AX-B)=A\,\mathrm{d}X$；$\lVert Y\rVert_F^2=\operatorname{tr}(Y^\top Y)$。

    **第一步（二次型）**：

    $$\mathrm{d}(\boldsymbol{x}^\top A\boldsymbol{x})=\mathrm{d}\boldsymbol{x}^\top A\boldsymbol{x}+\boldsymbol{x}^\top A\,\mathrm{d}\boldsymbol{x}=\boldsymbol{x}^\top(A^\top+A)\,\mathrm{d}\boldsymbol{x},$$

    故梯度行向量为 $\boldsymbol{x}^\top(A+A^\top)$。

    **第二步（最小二乘）**：记 $R=AX-B$，则

    $$\mathrm{d}\lVert R\rVert_F^2=2\operatorname{tr}(R^\top A\,\mathrm{d}X)=\operatorname{tr}\big([2A^\top R]^\top\mathrm{d}X\big),$$

    故 $\nabla_X\lVert AX-B\rVert_F^2=2A^\top(AX-B)$。

    **结论**：$\mathrm{d}\boldsymbol{x}^\top A\boldsymbol{x}$ 中的 $A$ 与 $A^\top$ 自动合并；最小二乘的梯度把残差经 $A^\top$ 投回参数空间。$\square$

| 函数 | 梯度（分子布局） | 条件 |
| :--- | :--- | :--- |
| $\boldsymbol{a}^\top\boldsymbol{x}$ | $\boldsymbol{a}^\top$ | 无 |
| $\boldsymbol{x}^\top B\boldsymbol{x}$ | $\boldsymbol{x}^\top(B+B^\top)$ | 无 |
| $\boldsymbol{a}^\top X\boldsymbol{b}$ | $\boldsymbol{a}\boldsymbol{b}^\top$ | 无 |
| $\operatorname{tr}(AX)$ | $A^\top$ | 无 |
| $\operatorname{tr}(X^\top AX)$ | $(A+A^\top)X$ | 无 |
| $\lVert X\rVert_F^2$ | $2X$ | 无 |
| $\lVert AX-B\rVert_F^2$ | $2A^\top(AX-B)$ | 无 |
| $\log\det X$ | $(X^{-1})^\top$ | $X$ 可逆 |

下表覆盖手算中最常遇到的情形，全部按分子布局且假设乘法维度相容。用法只有一句：先展开微分，把 $\mathrm{d}X$ 移到最右边，凑成 $\operatorname{tr}(G^\top\mathrm{d}X)$，$G$ 就是梯度。循环置换 $\operatorname{tr}(ABC)=\operatorname{tr}(BCA)$ 是唯一需要的技巧。

## 4. Hessian、Taylor 展开与牛顿法

梯度只给切平面，决定「往哪走」；Hessian 给曲率，决定「走多远、这一步是不是极小」。二阶 Taylor 展开把这两层信息装进一个二次函数，牛顿法就是每步跳到这个二次函数的极小点。

!!! abstract "定义 4.1（Hessian）"
    设 $f:\mathbb{R}^D\to\mathbb{R}$ 二阶可微。把二阶偏导排成

    $$H_f(\boldsymbol{x})=\nabla^2f(\boldsymbol{x})=\begin{pmatrix}\partial^2f/\partial x_1^2&\cdots&\partial^2f/\partial x_1\partial x_D\\ \vdots & & \vdots \\ \partial^2f/\partial x_D\partial x_1&\cdots&\partial^2f/\partial x_D^2\end{pmatrix}\in\mathbb{R}^{D\times D}$$

    称为 $f$ 的 **Hessian**。当 $f\in C^2$ 时混合偏导可换序，$H_f$ 对称，因而有实特征值与正交特征向量组；$\boldsymbol{\delta}^\top H_f\boldsymbol{\delta}$ 是沿 $\boldsymbol{\delta}$ 的二阶变化率，在驻点处，正定、负定、不定分别对应局部极小、局部极大与鞍点。

!!! abstract "定理 4.1（一阶与二阶 Taylor 展开）"
    设 $f:\mathbb{R}^D\to\mathbb{R}$ 在 $\boldsymbol{x}_0$ 二阶连续可微，$\boldsymbol{\delta}=\boldsymbol{x}-\boldsymbol{x}_0$。则

    $$f(\boldsymbol{x}_0+\boldsymbol{\delta})=f(\boldsymbol{x}_0)+\nabla f(\boldsymbol{x}_0)\boldsymbol{\delta}+o(\lVert\boldsymbol{\delta}\rVert),$$

    $$f(\boldsymbol{x}_0+\boldsymbol{\delta})=f(\boldsymbol{x}_0)+\nabla f(\boldsymbol{x}_0)\boldsymbol{\delta}+\tfrac12\boldsymbol{\delta}^\top H_f(\boldsymbol{x}_0)\boldsymbol{\delta}+o(\lVert\boldsymbol{\delta}\rVert^2).$$

??? note "证明"
    **要证**：两条展开式成立，余项分别为 $o(\lVert\boldsymbol{\delta}\rVert)$ 与 $o(\lVert\boldsymbol{\delta}\rVert^2)$。

    **已知**：一元 Taylor 公式带积分余项 $g(1)=g(0)+g'(0)+\int_0^1(1-t)g''(t)\,\mathrm{d}t$；$g(t)=f(\boldsymbol{x}_0+t\boldsymbol{\delta})$，$g'(t)=\nabla f(\boldsymbol{x}_0+t\boldsymbol{\delta})\boldsymbol{\delta}$，$g''(t)=\boldsymbol{\delta}^\top H_f(\boldsymbol{x}_0+t\boldsymbol{\delta})\boldsymbol{\delta}$；$H_f$ 在 $\boldsymbol{x}_0$ 连续。

    **第一步（化为一元）**：沿线段 $\boldsymbol{x}_0+t\boldsymbol{\delta}$ 定义 $g$，则 $f(\boldsymbol{x}_0+\boldsymbol{\delta})=g(1)$，问题变成一元展开。

    **第二步（二阶项）**：$g(0)=f(\boldsymbol{x}_0)$、$g'(0)=\nabla f(\boldsymbol{x}_0)\boldsymbol{\delta}$，且 $g''(t)=\boldsymbol{\delta}^\top H_f(\boldsymbol{x}_0)\boldsymbol{\delta}+\boldsymbol{\delta}^\top\big(H_f(\boldsymbol{x}_0+t\boldsymbol{\delta})-H_f(\boldsymbol{x}_0)\big)\boldsymbol{\delta}$。连续性使第二项为 $o(\lVert\boldsymbol{\delta}\rVert^2)$ 且对 $t$ 一致；而 $\int_0^1(1-t)\,\mathrm{d}t=\frac12$，故 $g(1)=g(0)+g'(0)+\tfrac12\boldsymbol{\delta}^\top H_f(\boldsymbol{x}_0)\boldsymbol{\delta}+o(\lVert\boldsymbol{\delta}\rVert^2)$。

    **第三步（一阶项）**：二阶式中的二次项是 $O(\lVert\boldsymbol{\delta}\rVert^2)=o(\lVert\boldsymbol{\delta}\rVert)$，删去它即得第一式，也说明一阶模型就是切平面。

    **结论**：一阶项是切平面，二阶项是 Hessian 定义的抛物面；两者之差决定局部是碗、鞍还是平坦。$\square$

!!! abstract "命题 4.1（牛顿步是二次模型的极小点）"
    设 $H_f(\boldsymbol{x}_k)$ 正定，二次模型

    $$m(\boldsymbol{x})=f(\boldsymbol{x}_k)+\nabla f(\boldsymbol{x}_k)(\boldsymbol{x}-\boldsymbol{x}_k)+\tfrac12(\boldsymbol{x}-\boldsymbol{x}_k)^\top H_f(\boldsymbol{x}_k)(\boldsymbol{x}-\boldsymbol{x}_k).$$

    则 $m$ 有唯一极小点 $\boldsymbol{x}_{k+1}=\boldsymbol{x}_k-H_f(\boldsymbol{x}_k)^{-1}\nabla f(\boldsymbol{x}_k)^\top$，即**牛顿步**。

??? note "证明"
    **要证**：二次模型的唯一极小点是牛顿步。

    **已知**：$H=H_f(\boldsymbol{x}_k)$ 对称正定；$\nabla m(\boldsymbol{x})=\nabla f(\boldsymbol{x}_k)+(\boldsymbol{x}-\boldsymbol{x}_k)^\top H$、$\nabla^2m=H$。

    **第一步（一阶条件）**：令 $\nabla m=\boldsymbol{0}$，转置得 $H(\boldsymbol{x}-\boldsymbol{x}_k)=-\nabla f(\boldsymbol{x}_k)^\top$，故 $\boldsymbol{x}=\boldsymbol{x}_k-H^{-1}\nabla f(\boldsymbol{x}_k)^\top$。

    **第二步（二阶条件）**：$\nabla^2m=H\succ0$，故该驻点是唯一全局极小点，且 $m$ 严格凸。

    **第三步（下降量）**：代回得

    $$m(\boldsymbol{x}_{k+1})=f(\boldsymbol{x}_k)-\tfrac12\nabla f(\boldsymbol{x}_k)H^{-1}\nabla f(\boldsymbol{x}_k)^\top<f(\boldsymbol{x}_k),$$

    只要梯度非零，模型值就严格下降。

    **结论**：牛顿法就是「每步用二阶 Taylor 模型替身，跳到替身的极小点」；$H$ 不正定时该点可能不是下降方向，实践中要加阻尼或线搜索。$\square$

牛顿法用 $H^{-1}$ 同时做两件事：把梯度旋转到主曲率方向，并按曲率大小缩放步长；曲率大的方向步子小，曲率小的方向步子大。代价是要解一个 $D\times D$ 线性系统（$O(D^3)$），且 $H$ 不正定时方向未必下降，所以实践里要加阻尼或线搜索。

## 5. 反向传播：计算图上的链式法则

深度网络是成百上千个基本函数的复合。把梯度按链式法则显式展开，表达式会指数膨胀；计算图把函数拆成节点与边，前向只算一次并保存中间值，反向再按拓扑逆序把 Jacobian 乘回去。这就是反向传播，也是自动微分的反向模式。

!!! abstract "定义 5.1（计算图与前向传播）"
    把函数复合拆成基本运算：输入变量 $x_1,\dots,x_d$，中间变量 $x_{d+1},\dots,x_{D-1}$，输出 $x_D$，每个变量写成

    $$x_i=g_i(x_{Pa(i)}),\qquad i=d+1,\dots,D,$$

    其中 $Pa(i)$ 是 $x_i$ 的父节点集合，$g_i$ 是加法、乘法、$\exp$、$\sigma$ 等基本函数。按拓扑序依次求值就是**前向传播**（forward pass），所有中间值都被保存下来供反向使用。

!!! abstract "定理 5.1（反向传播的递推）"
    设 $L=x_D$ 为标量输出，记 $\bar x_i=\partial L/\partial x_i\in\mathbb{R}^{1\times d_i}$。则 $\bar x_D=1$，且对 $i<D$，

    $$\bar x_i=\sum_{j:\,i\in Pa(j)}\bar x_j\,\frac{\partial g_j}{\partial x_i},$$

    其中 $\partial g_j/\partial x_i$ 是 $g_j$ 对其父节点 $x_i$ 的 Jacobian（$d_j\times d_i$）。反向按拓扑逆序计算，每个中间值只算一次。

??? note "证明"
    **要证**：输出初始化为 $1$，且每个中间变量的梯度满足上述求和递推。

    **已知**：$x_i=g_i(x_{Pa(i)})$、$L=x_D$；链式法则（定理 2.1）；$x_i$ 可能经多条路径影响 $L$。

    **第一步（输出）**：$\bar x_D=\partial x_D/\partial x_D=1$。

    **第二步（单条边）**：若 $x_i\in Pa(x_j)$，把 $L$ 看成 $x_j$ 的函数再经 $x_j$ 依赖 $x_i$，链式法则给出该路径的贡献 $\bar x_j\,\partial g_j/\partial x_i$。

    **第三步（多条路径相加）**：$x_i$ 的所有下游节点 $\{j:i\in Pa(j)\}$ 给出全部路径，总导数等于各路径贡献之和；前向已保存所有 $x_i$，局部 Jacobian 可在已知点求值，按拓扑逆序一遍算完。

    **结论**：反向传播就是在计算图上逆序执行矩阵形式的链式法则；标量输出时一次反向即可得到全部参数的梯度，代价与前向同阶。$\square$

反向模式对「多输入、单输出」最划算：一次反向就得到全部输入的梯度，代价约为前向的两倍；反过来，输入少、输出多时前向模式更省。神经网络恰好是输入维高、输出是一个标量损失，所以训练用反向模式；把 $K$ 层接起来就是同一条递推的重复，第 $l$ 层的误差由上一层误差右乘 $W_{l+1}$ 再逐元素乘激活导数得到。

!!! abstract "命题 5.1（两层网络的梯度）"
    设两层网络

    $$\boldsymbol{z}_1=W_1\boldsymbol{x}+\boldsymbol{b}_1,\qquad \boldsymbol{h}=\sigma(\boldsymbol{z}_1),\qquad \hat y=\boldsymbol{w}_2\boldsymbol{h}+b_2,\qquad L=\tfrac12(\hat y-y)^2,$$

    其中 $\sigma$ 逐元素作用，$\boldsymbol{w}_2$ 是行向量。记 $\delta_2=\hat y-y$ 与 $\boldsymbol{\delta}_1=(\delta_2\boldsymbol{w}_2)\odot\sigma'(\boldsymbol{z}_1)\in\mathbb{R}^{1\times D_h}$，则

    $$\frac{\partial L}{\partial\boldsymbol{w}_2}=\delta_2\boldsymbol{h}^\top,\qquad \frac{\partial L}{\partial b_2}=\delta_2,\qquad \frac{\partial L}{\partial W_1}=\boldsymbol{\delta}_1^\top\boldsymbol{x}^\top,\qquad \frac{\partial L}{\partial\boldsymbol{b}_1}=\boldsymbol{\delta}_1.$$

??? note "推导"
    **目标**：从标量损失 $L$ 出发，反向推出 $\boldsymbol{w}_2,b_2,W_1,\boldsymbol{b}_1$ 的四个梯度公式。

    **已知**：$\boldsymbol{z}_1=W_1\boldsymbol{x}+\boldsymbol{b}_1$、$\boldsymbol{h}=\sigma(\boldsymbol{z}_1)$、$\hat y=\boldsymbol{w}_2\boldsymbol{h}+b_2$、$L=\tfrac12(\hat y-y)^2$；链式法则（定理 2.1）与反向递推（定理 5.1）；$\sigma'$ 逐元素作用。

    **第一步（输出层）**：$\partial L/\partial\hat y=\hat y-y=\delta_2$，故

    $$\frac{\partial L}{\partial\boldsymbol{w}_2}=\delta_2\boldsymbol{h}^\top,\qquad \frac{\partial L}{\partial b_2}=\delta_2.$$

    **第二步（传到隐藏层）**：$\partial L/\partial\boldsymbol{h}=\delta_2\boldsymbol{w}_2$，再逐元素乘激活导数得

    $$\boldsymbol{\delta}_1=\frac{\partial L}{\partial\boldsymbol{z}_1}=\frac{\partial L}{\partial\boldsymbol{h}}\odot\sigma'(\boldsymbol{z}_1)=(\delta_2\boldsymbol{w}_2)\odot\sigma'(\boldsymbol{z}_1).$$

    **第三步（隐藏层参数）**：由 $\mathrm{d}\boldsymbol{z}_1=(\mathrm{d}W_1)\boldsymbol{x}$，链式法则给出 $\partial L/\partial W_1=\boldsymbol{\delta}_1^\top\boldsymbol{x}^\top$；又 $\partial\boldsymbol{z}_1/\partial\boldsymbol{b}_1=I$，故 $\partial L/\partial\boldsymbol{b}_1=\boldsymbol{\delta}_1$，即

    $$\frac{\partial L}{\partial W_1}=\boldsymbol{\delta}_1^\top\boldsymbol{x}^\top,\qquad \frac{\partial L}{\partial\boldsymbol{b}_1}=\boldsymbol{\delta}_1.$$

    **结论**：每层梯度都是「本层误差 × 本层输入」的外积；误差往输入方向传时，先乘下一层权重，再过本层激活导数。$\square$

## 例题

!!! example "例 3.1（标量对矩阵求导）"
    取 $A=\begin{pmatrix}1&2\\0&1\end{pmatrix}$、$B=\begin{pmatrix}1&0\\2&1\end{pmatrix}$、$X=\begin{pmatrix}1&-1\\0&2\end{pmatrix}$，令 $f(X)=\lVert AX-B\rVert_F^2+\lambda\lVert X\rVert_F^2$，$\lambda=0.5$。求 $\nabla_Xf$ 与 $f(X)$。

??? note "解答"
    $AX=\begin{pmatrix}1&3\\0&2\end{pmatrix}$，残差 $R=AX-B=\begin{pmatrix}0&3\\-2&1\end{pmatrix}$，故 $\lVert R\rVert_F^2=0+9+4+1=14$、$\lVert X\rVert_F^2=1+1+0+4=6$，$f=14+0.5\times6=17$。

    由定理 3.1，$\nabla_Xf=2A^\top R+2\lambda X$。而 $A^\top R=\begin{pmatrix}1&0\\2&1\end{pmatrix}\begin{pmatrix}0&3\\-2&1\end{pmatrix}=\begin{pmatrix}0&3\\-2&7\end{pmatrix}$，故

    $$\nabla_Xf=2\begin{pmatrix}0&3\\-2&7\end{pmatrix}+\begin{pmatrix}1&-1\\0&2\end{pmatrix}=\begin{pmatrix}1&5\\-4&16\end{pmatrix}.$$

    第一项把残差经 $A^\top$ 投回参数空间，第二项把 $X$ 拉向零：$\lambda$ 越大收缩越强。$\square$

!!! example "例 4.1（Hessian 的对称性）"
    设 $f(x,y)=x^3y^2-2xy^3$。求它在 $(1,2)$ 处的梯度与 Hessian，验证 Hessian 对称，并说明该点的局部几何。

??? note "解答"
    $f_x=3x^2y^2-2y^3$、$f_y=2x^3y-6xy^2$，在 $(1,2)$ 处 $f_x=12-16=-4$、$f_y=4-24=-20$。

    二阶偏导：$f_{xx}=6xy^2=24$、$f_{xy}=6x^2y-6y^2=12-24=-12$、$f_{yx}=6x^2y-6y^2=-12$、$f_{yy}=2x^3-12xy=2-24=-22$，于是

    $$H(1,2)=\begin{pmatrix}24&-12\\-12&-22\end{pmatrix},\qquad H=H^\top.$$

    混合偏导相等不是巧合：$f$ 是多项式，$C^2$ 条件成立，Schwarz 定理保证 $f_{xy}=f_{yx}$。$\det H=24\times(-22)-144=-672<0$，特征值一正一负，故 Hessian 不定；由于该点梯度非零，它本身不是驻点，但沿不同方向的局部弯曲方向相反，若在此处梯度为零就会是鞍点。$\square$

!!! example "例 5.1（两层网络梯度手算）"
    两层网络：$\boldsymbol{x}=(1,-1)^\top$，$W_1=\begin{pmatrix}2&1\\-1&1\end{pmatrix}$、$\boldsymbol{b}_1=(0,1)^\top$，$\sigma=\mathrm{ReLU}$，$\boldsymbol{w}_2=(1,-2)$（行向量）、$b_2=0.5$，目标 $y=2$，损失 $L=\tfrac12(\hat y-y)^2$。手工完成一次前向与反向，写出四个参数的梯度。

??? note "解答"
    前向：$\boldsymbol{z}_1=W_1\boldsymbol{x}+\boldsymbol{b}_1=(2-1,\,-1-1+1)^\top=(1,-1)^\top$，$\boldsymbol{h}=\sigma(\boldsymbol{z}_1)=(1,0)^\top$，$\hat y=\boldsymbol{w}_2\boldsymbol{h}+b_2=1+0.5=1.5$，故 $\delta_2=\hat y-y=-0.5$，$L=0.125$。

    输出层：$\partial L/\partial\boldsymbol{w}_2=\delta_2\boldsymbol{h}^\top=(-0.5,0)$，$\partial L/\partial b_2=-0.5$。

    传到隐藏层：$\partial L/\partial\boldsymbol{h}=\delta_2\boldsymbol{w}_2=(-0.5,1)$，逐元素乘 $\sigma'(\boldsymbol{z}_1)=(1,0)$ 得 $\boldsymbol{\delta}_1=(-0.5,0)$——第二个隐藏单元被 ReLU 关掉，梯度整列为零。

    隐藏层参数：$\partial L/\partial W_1=\boldsymbol{\delta}_1^\top\boldsymbol{x}^\top=\begin{pmatrix}-0.5\\0\end{pmatrix}(1,-1)=\begin{pmatrix}-0.5&0.5\\0&0\end{pmatrix}$，$\partial L/\partial\boldsymbol{b}_1=\boldsymbol{\delta}_1=(-0.5,0)$；梯度均为「本层误差 × 本层输入」的外积。$\square$

## 习题

1. 设 $f(\boldsymbol{x})=\lVert A\boldsymbol{x}-\boldsymbol{b}\rVert_2^2+\lVert\boldsymbol{x}\rVert_2^2$，其中 $A=\begin{pmatrix}2&0\\0&1\end{pmatrix}$、$\boldsymbol{b}=(2,1)^\top$。(a) 求 $\nabla f$ 与 $\nabla^2f$；(b) 从 $\boldsymbol{x}_0=(1,1)^\top$ 出发做一步牛顿法，并验证它落在精确极小点上。
2. 函数 $f(x,y)=(x+y)^2+\sin(xy)$。画出计算图，在 $(1,0)$ 处用反向传播求 $\partial f/\partial x$ 与 $\partial f/\partial y$；指出哪个变量有两条出边，并解释为什么它的贡献要相加。
3. 设 $f(\boldsymbol{x})=\tfrac12\boldsymbol{x}^\top A\boldsymbol{x}-\boldsymbol{b}^\top\boldsymbol{x}$，$A=\begin{pmatrix}4&1\\1&3\end{pmatrix}$、$\boldsymbol{b}=(1,2)^\top$。写出 $\boldsymbol{x}_0=\boldsymbol{0}$ 处的一阶、二阶 Taylor 模型，求牛顿步与精确极小点，并说明为什么牛顿法一步到位。

??? note "习题答案"
    **1.** 记 $M=A^\top A+I=\begin{pmatrix}5&0\\0&2\end{pmatrix}$，则 $\nabla f(\boldsymbol{x})=2A^\top(A\boldsymbol{x}-\boldsymbol{b})+2\boldsymbol{x}=2M\boldsymbol{x}-2A^\top\boldsymbol{b}$、$\nabla^2f=2M=\begin{pmatrix}10&0\\0&4\end{pmatrix}$。在 $\boldsymbol{x}_0=(1,1)^\top$：$\nabla f=2(5,2)^\top-2(4,1)^\top=(2,2)^\top$。牛顿步 $\boldsymbol{x}_1=\boldsymbol{x}_0-(\nabla^2f)^{-1}\nabla f=(1,1)^\top-(0.2,0.5)^\top=(0.8,0.5)^\top$。精确极小点满足 $M\boldsymbol{x}=A^\top\boldsymbol{b}=(4,1)^\top$，即 $(0.8,0.5)^\top$，与牛顿步相同：二次目标的二阶 Taylor 模型精确，故一步收敛。
    **2.** 计算图：$a=x+y$、$b=a^2$、$c=xy$、$d=\sin c$、$f=b+d$。在 $(1,0)$ 处 $a=1$、$b=1$、$c=0$、$d=0$、$f=1$。反向：$\partial f/\partial b=\partial f/\partial d=1$；$\partial f/\partial a=2a=2$；$\partial f/\partial c=\cos c=1$。$x$ 有两条出边（经 $a$ 与经 $c$），故 $\partial f/\partial x=2a\cdot1+\cos c\cdot y=2+0=2$；$y$ 同样有两条出边，$\partial f/\partial y=2a\cdot1+\cos c\cdot x=2+1=3$。两条路径的贡献必须相加，因为 $x$ 的微小变化同时改变 $a$ 与 $c$，$f$ 的总变化是两部分之和。
    **3.** $f(\boldsymbol{0})=0$、$\nabla f(\boldsymbol{0})=-\boldsymbol{b}^\top=(-1,-2)$、$H=A$。一阶模型 $m_1(\boldsymbol{x})=-x_1-2x_2$；二阶模型 $m_2(\boldsymbol{x})=-x_1-2x_2+2x_1^2+x_1x_2+\tfrac32x_2^2$。令 $\nabla m_2=A\boldsymbol{x}-\boldsymbol{b}=\boldsymbol{0}$ 得牛顿步 $\boldsymbol{x}_1=A^{-1}\boldsymbol{b}=\frac1{11}(1,7)^\top\approx(0.091,0.636)$；它也是精确极小点。原因是 $f$ 为二次函数，二阶 Taylor 余项为零，$m_2\equiv f$，所以模型的极小点就是 $f$ 的极小点。

## 相关页面

- [多变量微分](../calculus/multivariable-differential.md)：偏导、全微分、方向导数与 Hessian 的严格定义，本页只取机器学习用到的部分。
- [线性代数](../linear-algebra/index.md)：内积、正定矩阵与特征分解，Hessian 的谱性质与 Jacobian 的几何都依赖它们。
- [机器学习数学基础](index.md)：本子模块地图；同模块的[概率、分布与推断](probability-distributions.md)与[机器学习的连续优化](continuous-optimization.md)。
- [梯度下降](../../opt/gradient-descent.md)与[牛顿法](../../opt/newton.md)：把本页的梯度与 Hessian 变成迭代。
- [深度网络的训练](../../ml/deep-learning-training.md)：反向传播在真实网络与框架里的实现、初始化与归一化。
- [随机变量与分布](../probability/foundations-random-variables.md)：Jacobian 行列式作为换元因子。
