# 结构性条件与非凸收敛

强凸性要求全局的曲率下界，逻辑回归、过参数化回归这类常见问题都不满足它；而非凸问题连全局极小都难以求得。本页做两件事：先用局部强凸性、规则性条件与 PŁ 条件替换强凸性，把线性收敛保留下来（不要求 $f$ 凸）；再说明非凸情形下梯度法能保证的极限——迭代轨迹中出现（近似）稳定点。

!!! tip "前置与后续"
    前置：[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)中的二次上界引理与 $Q$-线性收敛定理，[凸函数](convex-functions.md)的一阶最优性条件与[最优性条件](optimality.md)中的无约束条件。后续：非凸与随机梯度结合见[随机优化算法](sgd.md)，加速与非光滑见[梯度类方法与加速](gradient-accelerated.md)。三页的总入口是栏目概览[梯度下降法](gradient-descent.md)。

## 1. 换掉强凸性：三个更弱的结构条件

强凸性要求的是**全局**曲率下界：对一切 $\boldsymbol{x}$ 都有 $\nabla^2f(\boldsymbol{x})\succeq mI$。逻辑回归、过参数化回归都不满足它（前者的 Hessian 在 $\|\boldsymbol{x}\|\to\infty$ 时趋于 $0$，只能说成 $0$-强凸）。下面三条条件逐条放松它，三者都不要求 $f$ 凸。

第一条是**局部强凸性**：若 $mI\preceq\nabla^2f(\boldsymbol{x})\preceq LI$ 只在球 $B_0=\{\boldsymbol{x}:\|\boldsymbol{x}-\boldsymbol{x}^*\|_2\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2\}$ 上成立，则由误差单调收缩可知迭代点不会离开 $B_0$，[上一页](gradient-descent-convergence.md)定理 4.1 的速率仍然成立。剩下的两条直接把「曲率下界」换成「梯度与函数值缺口的关系」。

!!! abstract "定义 1.1（PŁ 条件）"
    设 $f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$ 可达。若存在 $\mu>0$ 使对一切 $\boldsymbol{x}$ 有
    
    $$\|\nabla f(\boldsymbol{x})\|_2^2\ge2\mu\bigl(f(\boldsymbol{x})-f^*\bigr),$$
    
    则称 $f$ 满足 **Polyak–Łojasiewicz 条件**（PŁ 条件），$\mu$ 称为 PŁ 常数。它蕴含：梯度为零的点必是全局极小点，且所有局部极小点同值。

!!! abstract "定义 1.2（规则性条件）"
    设 $\boldsymbol{x}^*$ 是极小点。若存在 $\mu>0$ 使对一切 $\boldsymbol{x}\in\mathbb{R}^n$ 有
    
    $$\langle\nabla f(\boldsymbol{x}),\boldsymbol{x}-\boldsymbol{x}^*\rangle\ge\frac{\mu}{2}\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2+\frac{1}{2L}\|\nabla f(\boldsymbol{x})\|_2^2,$$
    
    则称 $f$ 满足**规则性条件**（regularity condition）。它是[上一页](gradient-descent-convergence.md)定理 4.1 证明中那个联合不等式的弱化形式：只保留步长 $\alpha_k\equiv1/L$ 恰好要用到的部分，且不要求 $f$ 凸。

## 2. PŁ 条件下的函数值线性收敛

PŁ 条件把「梯度的大小」与「离最优值多远」直接挂钩，于是不必知道曲率下界，也能把每步的下降量换算成缺口的一个固定比例。

!!! abstract "定理 2.1（PŁ 条件下的函数值线性收敛）"
    设 $f$ 满足 PŁ 条件且 $L$-光滑，步长 $\alpha_k\equiv1/L$。则
    
    $$f(\boldsymbol{x}^k)-f^*\le\left(1-\frac{\mu}{L}\right)^{k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr).$$

??? note "证明"
    **要证**：每步把 $f(\boldsymbol{x}^k)-f^*$ 至少乘上 $1-\frac{\mu}{L}$，再递推 $k$ 次。
    
    **已知**：$f$ 满足 PŁ 条件 $\|\nabla f(\boldsymbol{x})\|_2^2\ge2\mu\bigl(f(\boldsymbol{x})-f^*\bigr)$（定义 1.1）；$f$ 是 $L$-光滑的，故对一切 $\boldsymbol{x},\boldsymbol{y}$ 有二次上界 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$（见[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)引理 2.1）；步长 $\alpha_k\equiv1/L$，即 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$。
    
    **第一步：把「走一步降多少」算成梯度的函数。** PŁ 条件把梯度大小与函数值缺口联系起来，所以先要把一步的下降量写成 $\|\nabla f\|_2^2$ 的倍数。在二次上界中取 $\boldsymbol{y}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$，而 $\boldsymbol{x}^{k+1}$ 正是这个点：
    
    $$f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)-\frac{1}{L}\|\nabla f(\boldsymbol{x}^k)\|_2^2+\frac{L}{2}\cdot\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2=f(\boldsymbol{x}^k)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^k)\|_2^2.$$
    
    **第二步：代入 PŁ 条件，把梯度换成函数值缺口。** 两边同减 $f^*$ 后，由 PŁ 条件乘 $-\frac{1}{2L}$（不等号反向）得 $-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le-\frac{\mu}{L}\bigl(f(\boldsymbol{x}^k)-f^*\bigr)$，于是
    
    $$f(\boldsymbol{x}^{k+1})-f^*\le\bigl(f(\boldsymbol{x}^k)-f^*\bigr)-\frac{\mu}{L}\bigl(f(\boldsymbol{x}^k)-f^*\bigr)=\left(1-\frac{\mu}{L}\right)\bigl(f(\boldsymbol{x}^k)-f^*\bigr).$$
    
    **第三步：逐次递推。** 上式对每个 $k\ge0$ 都成立，把 $k$ 依次换成 $k-1,\dots,0$ 相乘，就得到 $f(\boldsymbol{x}^k)-f^*\le\left(1-\frac{\mu}{L}\right)^{k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr)$。
    
    **结论**：当 $\mu<L$ 时收缩因子落在 $(0,1)$ 内，故 $f(\boldsymbol{x}^k)\to f^*$，且函数值缺口以线性速率消失。$\square$

注意定理 2.1 的结论只关于**函数值**：PŁ 条件不保证极小点唯一，也不保证 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\to0$（见习题 1）。

## 3. 规则性条件下的迭代点线性收敛

要得到迭代点本身的收敛，就得管住 $\boldsymbol{x}^k-\boldsymbol{x}^*$ 而不是 $f(\boldsymbol{x}^k)-f^*$，这正是规则性条件做的事。

!!! abstract "定理 3.1（规则性条件下的迭代点线性收敛）"
    设 $f$ 满足定义 1.2 的规则性条件（参数 $0<\mu\le L$），步长 $\alpha_k\equiv1/L$。则
    
    $$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{\mu}{L}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2.$$

??? note "证明"
    **要证**：$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{\mu}{L}\right)\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2$，再递推 $k$ 次。
    
    **已知**：规则性条件 $\langle\nabla f(\boldsymbol{x}),\boldsymbol{x}-\boldsymbol{x}^*\rangle\ge\frac{\mu}{2}\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2+\frac{1}{2L}\|\nabla f(\boldsymbol{x})\|_2^2$ 对一切 $\boldsymbol{x}$ 成立（定义 1.2）；$\boldsymbol{x}^*$ 是极小点；步长 $\alpha_k\equiv1/L$，即 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$。
    
    **第一步：把一步迭代的误差平方展开成三项。** 只有把 $\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2$ 写成 $\|\boldsymbol{s}-\frac1L\boldsymbol{g}\|_2^2$（$\boldsymbol{s}=\boldsymbol{x}^k-\boldsymbol{x}^*$，$\boldsymbol{g}=\nabla f(\boldsymbol{x}^k)$）再展开，才能看清哪一项由规则性条件控制、哪一项能与末项相消：
    
    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2=\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\frac{2}{L}\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^k-\boldsymbol{x}^*\rangle+\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2.$$
    
    **第二步：代入规则性条件压住交叉项。** 规则性条件给出交叉项的下界，乘以 $-\frac{2}{L}<0$ 后不等号反向，再注意 $\frac{2}{L}\cdot\frac{1}{2L}\|\nabla f\|_2^2=\frac{1}{L^2}\|\nabla f\|_2^2$ 与末项恰好相消：
    
    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\frac{\mu}{L}\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2+\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2=\left(1-\frac{\mu}{L}\right)\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2.$$
    
    **第三步：递推。** 上式对每个 $k\ge0$ 成立，逐次代入就得到 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{\mu}{L}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$。
    
    **结论**：当 $0<\mu\le L$ 时收缩因子 $1-\frac{\mu}{L}\in[0,1)$，故规则性条件下迭代点以线性速率收敛到 $\boldsymbol{x}^*$。$\square$

## 4. 过参数化线性回归与隐式正则

作为 PŁ 条件最常用的实例，考虑样本数少于特征数的过参数化线性回归：此时 $A^{\mathsf T}A$ 秩亏，问题不可能是强凸的，却仍然线性收敛。

!!! abstract "定理 4.1（过参数化线性回归：$f^*=0$ 与 PŁ 条件）"
    设 $A\in\mathbb{R}^{m\times n}$ 行满秩且 $m<n$，$\boldsymbol{y}\in\mathbb{R}^m$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2$。则 $f^*=0$，$f$ 是 $\lambda_{\max}(AA^{\mathsf T})$-光滑的且满足 PŁ 条件，$\mu=\lambda_{\min}(AA^{\mathsf T})$；取 $\alpha_k\equiv1/\lambda_{\max}(AA^{\mathsf T})$ 时
    
    $$f(\boldsymbol{x}^k)-f^*\le\left(1-\frac{\lambda_{\min}(AA^{\mathsf T})}{\lambda_{\max}(AA^{\mathsf T})}\right)^{k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr).$$

??? note "推导"
    **要证**：$f^*=0$ 且可达；$f$ 是 $L=\lambda_{\max}(AA^{\mathsf T})$-光滑的；$f$ 满足 PŁ 条件，常数可取 $\mu=\lambda_{\min}(AA^{\mathsf T})$。
    
    **已知**：$A\in\mathbb{R}^{m\times n}$ 行满秩且 $m<n$，$\boldsymbol{y}\in\mathbb{R}^m$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2$，故 $\nabla f(\boldsymbol{x})=A^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y})$；$A$ 行满秩使 $AA^{\mathsf T}$ 为 $m$ 阶对称正定矩阵，故对一切 $\boldsymbol{z}$ 有 $\boldsymbol{z}^{\mathsf T}AA^{\mathsf T}\boldsymbol{z}\ge\lambda_{\min}(AA^{\mathsf T})\|\boldsymbol{z}\|_2^2$（Rayleigh 商下界）；本页定理 2.1（PŁ 条件加 $L$-光滑推出函数值线性收敛）。
    
    **第一步：核对 $f^*=0$。** $A$ 行满秩意味着 $A:\mathbb{R}^n\to\mathbb{R}^m$ 是满射，故方程 $A\boldsymbol{x}=\boldsymbol{y}$ 有解，取一解即 $f(\boldsymbol{x})=0$；又 $f\ge0$，故 $f^*=0$ 且可达，极小点集恰是 $\{\boldsymbol{x}:A\boldsymbol{x}=\boldsymbol{y}\}$。
    
    **第二步：把 $\|\nabla f\|_2^2$ 压到 $f$ 的下方，定出 PŁ 常数。** 梯度范数的平方天然含有矩阵 $AA^{\mathsf T}$，正好可以对其用 Rayleigh 商下界：
    
    $$\nabla f(\boldsymbol{x})=A^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y}),\qquad \|\nabla f(\boldsymbol{x})\|_2^2=(A\boldsymbol{x}-\boldsymbol{y})^{\mathsf T}AA^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y})\ge\lambda_{\min}(AA^{\mathsf T})\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2,$$
    
    再用 $\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2=2f(\boldsymbol{x})=2\bigl(f(\boldsymbol{x})-f^*\bigr)$，得到 $\|\nabla f(\boldsymbol{x})\|_2^2\ge2\lambda_{\min}(AA^{\mathsf T})\bigl(f(\boldsymbol{x})-f^*\bigr)$，故 PŁ 条件成立且常数可取 $\mu=\lambda_{\min}(AA^{\mathsf T})$。
    
    **第三步：核对光滑常数。** 由 $\nabla f=A^{\mathsf T}A\boldsymbol{x}-A^{\mathsf T}\boldsymbol{y}$ 得 $\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})=A^{\mathsf T}A(\boldsymbol{x}-\boldsymbol{y})$，而 $\|A^{\mathsf T}A\|_2=\lambda_{\max}(A^{\mathsf T}A)=\sigma_{\max}(A)^2=\lambda_{\max}(AA^{\mathsf T})$（$A^{\mathsf T}A$ 与 $AA^{\mathsf T}$ 的非零特征值相同，都是 $A$ 的奇异值平方），故
    
    $$\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le\lambda_{\max}(AA^{\mathsf T})\|\boldsymbol{x}-\boldsymbol{y}\|_2.$$
    
    **结论**：把上述 PŁ 常数与光滑常数代入定理 2.1（步长 $1/L=1/\lambda_{\max}(AA^{\mathsf T})$），就得到 $f(\boldsymbol{x}^k)-f^*\le\left(1-\frac{\lambda_{\min}(AA^{\mathsf T})}{\lambda_{\max}(AA^{\mathsf T})}\right)^{k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr)$。$\square$

这个结论对 $\{\boldsymbol{a}_i\}$ 的要求很温和，对 $\{\boldsymbol{y}_i\}$ 则毫无要求。若初始点 $\boldsymbol{x}^0\in\operatorname{range}(A^{\mathsf T})$，由于 $\nabla f(\boldsymbol{x})=A^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y})$ 恒在 $\operatorname{range}(A^{\mathsf T})$ 中，整个迭代都停留在该子空间里；而 $\min\|\boldsymbol{x}\|_2^2$ 满足 $A\boldsymbol{x}=\boldsymbol{y}$ 的 KKT 条件恰为 $A\boldsymbol{x}=\boldsymbol{y}$ 与 $\boldsymbol{x}=A^{\mathsf T}\boldsymbol{\nu}$，故迭代收敛到零误差时必是最小范数解。这就是梯度法的**隐式正则**（implicit regularization）：不加任何正则项，它也自动挑出范数最小的解。

## 5. 非凸问题：下降到稳定点

低秩矩阵补全、盲反卷积、字典学习与深度网络的损失都可能非凸，优化路径上散布着局部极小与鞍点，一般没有算法能高效求得全局最优。可以期望的保证依次减弱：收敛到稳定点（$\nabla f=\boldsymbol{0}$）、收敛到局部极小、在合适初值下局部收敛到全局极小。

!!! abstract "定理 5.1（非凸 $L$-光滑：趋于稳定点）"
    设 $f$ 是 $L$-光滑的且下方有界，$f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$，步长 $\alpha_k\equiv1/L$。则
    
    $$\lim_{k\to\infty}\|\nabla f(\boldsymbol{x}^k)\|_2=0,\qquad\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{2L\bigl(f(\boldsymbol{x}^0)-f^*\bigr)}{T+1}.$$

??? note "证明"
    **要证**：$\lim_{k\to\infty}\|\nabla f(\boldsymbol{x}^k)\|_2=0$，且 $\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{2L\bigl(f(\boldsymbol{x}^0)-f^*\bigr)}{T+1}$。
    
    **已知**：$f$ 是 $L$-光滑的且下方有界，即对一切 $\boldsymbol{x}$ 有 $f(\boldsymbol{x})\ge f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$；步长 $\alpha_k\equiv1/L$，即 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$；二次上界 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$（见[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)引理 2.1；当 $\alpha\le1/L$ 时其中 $\frac{L}{2}$ 可换成 $\frac{1}{2\alpha}$）。
    
    **第一步：把「走一步」看成最小化一个二次模型。** 对 $\alpha\le1/L$，$q_{\boldsymbol{x}}(\boldsymbol{y})=f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{1}{2\alpha}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$ 由二次上界是 $f$ 的上界函数；而 $\nabla q_{\boldsymbol{x}}(\boldsymbol{y})=\nabla f(\boldsymbol{x})+\frac1\alpha(\boldsymbol{y}-\boldsymbol{x})=\boldsymbol{0}$ 的唯一解 $\boldsymbol{y}=\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})$ 正是 $\boldsymbol{x}^{k+1}$，故
    
    $$f(\boldsymbol{x}^{k+1})\le q_{\boldsymbol{x}^k}(\boldsymbol{x}^{k+1})=f(\boldsymbol{x}^k)-\frac{1}{L}\|\nabla f(\boldsymbol{x}^k)\|_2^2+\frac{L}{2}\cdot\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2=f(\boldsymbol{x}^k)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^k)\|_2^2.$$
    
    **第二步：对 $k$ 求和，望远镜相消。** 把上式对 $k=0,1,\dots,T$ 相加时，每个 $f(\boldsymbol{x}^{k+1})$ 与下一项的被减数相消，只剩首尾；再用下方有界性 $f(\boldsymbol{x}^{T+1})\ge f^*$ 丢掉未知的末项：
    
    $$\frac{1}{2L}\sum_{k=0}^{T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le f(\boldsymbol{x}^0)-f(\boldsymbol{x}^{T+1})\le f(\boldsymbol{x}^0)-f^*.$$
    
    **第三步：令 $T\to\infty$ 得梯度趋于零，并估计步数。** 上式对一切 $T$ 成立，故部分和单调有界、级数 $\sum_k\|\nabla f(\boldsymbol{x}^k)\|_2^2$ 收敛，通项必趋于 $0$；另一方面最小值不超过平均值，于是 $\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{1}{T+1}\sum_{k=0}^T\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{2L\bigl(f(\boldsymbol{x}^0)-f^*\bigr)}{T+1}$，即找到 $\varepsilon$-稳定点只需 $O(1/\varepsilon^2)$ 步。
    
    **结论**：梯度范数趋于零，故在非凸情形下梯度法只能保证轨迹中出现（近似）稳定点，而不能保证迭代序列本身收敛。$\square$

定理 5.1 只保证轨迹中出现近似稳定点，并不保证迭代序列本身收敛。鞍点处 $\nabla f=\boldsymbol{0}$，若初值恰是鞍点则梯度法停在原地；但随机初始化几乎不会遇到这种情形：

!!! abstract "命题 5.1（随机初始化几乎不会停在鞍点）"
    设 $\boldsymbol{u}_1,\boldsymbol{u}_2$ 是标准正交向量，$A=\boldsymbol{u}_1\boldsymbol{u}_1^{\mathsf T}-\boldsymbol{u}_2\boldsymbol{u}_2^{\mathsf T}$，$f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\mathsf T}A\boldsymbol{x}$。则 $\boldsymbol{0}$ 是 $f$ 的鞍点；若 $\boldsymbol{x}^0\sim N(\boldsymbol{0},I)$，步长 $\alpha_k\equiv\eta\in(0,1)$，则以概率 $1$ 有 $\|\boldsymbol{x}^k\|_2\to\infty$。

??? note "证明"
    **要证**：$\boldsymbol{0}$ 是 $f$ 的鞍点；若 $\boldsymbol{x}^0\sim N(\boldsymbol{0},I)$、步长 $\alpha_k\equiv\eta\in(0,1)$，则以概率 $1$ 有 $\|\boldsymbol{x}^k\|_2\to\infty$。
    
    **已知**：$\boldsymbol{u}_1,\boldsymbol{u}_2$ 是标准正交向量，$A=\boldsymbol{u}_1\boldsymbol{u}_1^{\mathsf T}-\boldsymbol{u}_2\boldsymbol{u}_2^{\mathsf T}$，$f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\mathsf T}A\boldsymbol{x}$，故 $\nabla f(\boldsymbol{x})=A\boldsymbol{x}$ 且迭代为 $\boldsymbol{x}^{k+1}=(I-\eta A)\boldsymbol{x}^k$；$N(\boldsymbol{0},I)$ 的密度有界，故任一过原点的真子空间都是零测集。
    
    **第一步：写出 $A$ 的谱分解，判定 $\boldsymbol{0}$ 的类型。** 记 $I_\perp=I-\boldsymbol{u}_1\boldsymbol{u}_1^{\mathsf T}-\boldsymbol{u}_2\boldsymbol{u}_2^{\mathsf T}$，它是 $\operatorname{span}\{\boldsymbol{u}_1,\boldsymbol{u}_2\}$ 的正交补上的投影。$A$ 在 $\boldsymbol{u}_1$、$\boldsymbol{u}_2$ 上的特征值分别是 $1$ 与 $-1$，在 $I_\perp$ 的值域上为 $0$；于是 $\nabla f(\boldsymbol{0})=\boldsymbol{0}$，而 $f$ 沿 $\boldsymbol{u}_1$ 增大、沿 $\boldsymbol{u}_2$ 减小，故 $\boldsymbol{0}$ 是鞍点。
    
    **第二步：算出一步算子的幂。** 三个投影两两正交，$I-\eta A$ 在它们上分别等于 $1-\eta$、$1+\eta$、$1$ 倍，因此可以逐项求幂：
    
    $$I-\eta A=I_\perp+(1-\eta)\boldsymbol{u}_1\boldsymbol{u}_1^{\mathsf T}+(1+\eta)\boldsymbol{u}_2\boldsymbol{u}_2^{\mathsf T},\qquad (I-\eta A)^k=I_\perp+(1-\eta)^k\boldsymbol{u}_1\boldsymbol{u}_1^{\mathsf T}+(1+\eta)^k\boldsymbol{u}_2\boldsymbol{u}_2^{\mathsf T}.$$
    
    **第三步：写出 $\boldsymbol{x}^k$ 的三项分解，读出增长方向。** 把幂算子作用在 $\boldsymbol{x}^0$ 上，投影之间的交叉项全为零，只剩三个分量，其中 $\boldsymbol{u}_2$ 方向的系数是 $(1+\eta)^k>1$：
    
    $$\boldsymbol{x}^k=I_\perp\boldsymbol{x}^0+(1-\eta)^k(\boldsymbol{u}_1^{\mathsf T}\boldsymbol{x}^0)\,\boldsymbol{u}_1+(1+\eta)^k(\boldsymbol{u}_2^{\mathsf T}\boldsymbol{x}^0)\,\boldsymbol{u}_2.$$
    
    **结论**：$\{\boldsymbol{u}_2^{\mathsf T}\boldsymbol{x}^0=0\}$ 是过原点的超平面，$N(\boldsymbol{0},I)$ 给它的概率为 $0$，故以概率 $1$ 有 $\boldsymbol{u}_2^{\mathsf T}\boldsymbol{x}^0\ne0$；此时第三步右端三项两两正交、$\boldsymbol{u}_2$ 分量的模按 $(1+\eta)^k$ 增长，故 $\|\boldsymbol{x}^k\|_2\to\infty$，即随机初始化的梯度下降几乎不会被困在鞍点。$\square$

## 例题

!!! example "例 1（隐式正则：一步给出最小范数解）"
    设 $A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}$，$\boldsymbol{y}=(1,1)^{\mathsf T}$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2$，取 $\boldsymbol{x}^0=\boldsymbol{0}$ 与 $\alpha=1/\lambda_{\max}(AA^{\mathsf T})$。求 $\boldsymbol{x}^1$，并说明它的范数在全部最优点中最小。

??? note "解答"
    $AA^{\mathsf T}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ 的特征值为 $1$ 与 $3$，故 $\alpha=1/3$，
    
    $$\boldsymbol{x}^1=\boldsymbol{x}^0-\frac13 A^{\mathsf T}(A\boldsymbol{x}^0-\boldsymbol{y})=\frac13 A^{\mathsf T}\boldsymbol{y}=\left(\frac13,\frac13,\frac23\right)^{\mathsf T}.$$
    
    此时 $A\boldsymbol{x}^1=(1,1)^{\mathsf T}=\boldsymbol{y}$，$f(\boldsymbol{x}^1)=0$ 已取到最优，第二步不再移动。又 $\operatorname{rank}(A)=2<3$，解不唯一，最小 $2$ 范数解的 KKT 条件是 $A\boldsymbol{x}=\boldsymbol{y}$ 与 $\boldsymbol{x}=A^{\mathsf T}\boldsymbol{\nu}$，取 $\boldsymbol{\nu}=(\frac13,\frac13)$ 恰好得到 $\boldsymbol{x}^1$，故 $\|\boldsymbol{x}^1\|_2=\sqrt6/3$ 在全部解中最小。这正是定理 4.1 之后的隐式正则现象：从 $\boldsymbol{x}^0=\boldsymbol{0}$（属于 $\operatorname{range}(A^{\mathsf T})$）出发，梯度下降自动选出最小范数解。

## 习题

1. 举例说明 PŁ 条件不能保证极小点唯一。
2. 设 $A=(1,2)$，$\boldsymbol{y}=3$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2$，$\boldsymbol{x}^0=\boldsymbol{0}$。求定理 4.1 中的 $L$ 与 $\mu$，算一步迭代，并验证 $\boldsymbol{x}^1$ 是最小范数解。
3. 设 $f$ 非凸但 $L$-光滑且下方有界，要把 $\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2$ 压到 $\varepsilon$，用定理 5.1 给出 $T$ 的下界估计。

??? note "习题答案"
    **1.** 取 $A=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}\|_2^2$。则 $\|\nabla f(\boldsymbol{x})\|_2^2=\|A^{\mathsf T}A\boldsymbol{x}\|_2^2\ge\lambda_{\min}(AA^{\mathsf T})\|A\boldsymbol{x}\|_2^2=1\cdot2f(\boldsymbol{x})$，即 PŁ 条件对 $\mu=1$ 成立；但极小点集是 $\ker A=\{(0,0,t):t\in\mathbb{R}\}$，并非单点。
    
    **2.** $AA^{\mathsf T}=5$ 只有一个特征值，故 $L=\mu=5$，步长 $\alpha=1/5$。第一步 $\boldsymbol{x}^1=\boldsymbol{0}-\frac15 A^{\mathsf T}(0-3)=\frac35(1,2)^{\mathsf T}=(\frac35,\frac65)^{\mathsf T}$，且 $A\boldsymbol{x}^1=\frac35+\frac{12}{5}=3$，$f(\boldsymbol{x}^1)=0$ 已达最优。又 $\boldsymbol{x}^1=A^{\mathsf T}\boldsymbol{\nu}$ 取 $\boldsymbol{\nu}=\frac35$，满足解集 $A\boldsymbol{x}=\boldsymbol{y}$ 上最小范数解的 KKT 条件，故它是最小范数解；定理 4.1 的收缩因子为 $1-\mu/L=0$，与「一步收敛」一致。
    
    **3.** 定理 5.1 给出 $\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{2L(f(\boldsymbol{x}^0)-f^*)}{T+1}$，要它不超过 $\varepsilon$ 只需 $T+1\ge\frac{2L(f(\boldsymbol{x}^0)-f^*)}{\varepsilon}$，即 $T\ge\frac{2L(f(\boldsymbol{x}^0)-f^*)}{\varepsilon}-1$。这就是常说的 $O(1/\varepsilon^2)$ 步找到 $\varepsilon$-稳定点（按梯度范数平方计）。

## 相关页面

- 概览：[梯度下降法](gradient-descent.md)
- 同组：[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)、[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)
- 栏目索引：[最优化](index.md)
- 前置：[凸函数](convex-functions.md)、[最优性条件](optimality.md)
- 应用：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)（过参数化与最小范数解的来源）、[随机优化算法](sgd.md)（非凸随机的稳定点保证）
- 对照：[梯度类方法与加速](gradient-accelerated.md)、[牛顿法](newton.md)
