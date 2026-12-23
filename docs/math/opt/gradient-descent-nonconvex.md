# 结构性条件与非凸收敛

强凸性要求全局的曲率下界，逻辑回归、过参数化回归等常见问题都不满足；非凸问题则连全局极小都难以求得。本页把强凸性换成局部强凸性、规则性条件与 PŁ 条件，保留线性收敛（不要求 $f$ 凸），再说明非凸情形下梯度法只能保证轨迹中出现近似稳定点。以下沿用[梯度下降法](gradient-descent.md)的记号：$\boldsymbol{x}^0$ 是初始点，$\boldsymbol{x}^k$ 是第 $k$ 个迭代点，$\alpha_k$ 是步长，$\boldsymbol{x}^*$ 是一个极小点；$L$-光滑指 $\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$ 对一切 $\boldsymbol{x},\boldsymbol{y}$ 成立。

!!! tip "前置与后续"
    前置：二次上界引理与强凸情形的 $Q$-线性收敛见[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)，无约束一阶条件见[最优性条件](optimality.md)。
    后续：非凸与随机梯度的结合见[随机优化算法](sgd.md)，加速与非光滑见[梯度类方法与加速](gradient-accelerated.md)。

## 1. 换掉强凸性：三个更弱的结构条件

强凸性要求**全局**曲率下界 $\nabla^2f(\boldsymbol{x})\succeq mI$；逻辑回归的海瑟矩阵在 $\|\boldsymbol{x}\|\to\infty$ 时趋于 $0$，过参数化回归的矩阵秩亏，都只能算 $0$-强凸。下面三条条件都不要求 $f$ 全局凸。

!!! abstract "定义 1.1（局部强凸性）"
    设 $\boldsymbol{x}^*$ 是极小点，$B_0=\{\boldsymbol{x}:\|\boldsymbol{x}-\boldsymbol{x}^*\|_2\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2\}$，且 $f$ 在 $B_0$ 上二阶连续可微。若存在 $0<m\le L$ 使对一切 $\boldsymbol{x}\in B_0$ 有 $mI\preceq\nabla^2f(\boldsymbol{x})\preceq LI$，则称 $f$ 在 $B_0$ 上**局部强凸**。

迭代从 $\boldsymbol{x}^0$ 出发，误差单调收缩保证它不离开 $B_0$，于是[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 的定理 4.1 的速率仍然成立；下面两条进一步用梯度不等式替代曲率下界。

!!! abstract "定义 1.2（PŁ 条件）"
    设 $f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$ 可达。若存在 $\mu>0$ 使对一切 $\boldsymbol{x}$ 有

    $$\|\nabla f(\boldsymbol{x})\|_2^2\ge2\mu\bigl(f(\boldsymbol{x})-f^*\bigr),$$

    则称 $f$ 满足 **Polyak–Łojasiewicz 条件**（PŁ 条件），$\mu$ 称为 PŁ 常数。

PŁ 条件把梯度大小与函数值缺口绑在一起：它的一个直接推论是，梯度为零的点必是全局极小点，且所有局部极小点同值。

!!! abstract "定义 1.3（规则性条件）"
    设 $\boldsymbol{x}^*$ 是极小点。若存在 $\mu>0$ 使对一切 $\boldsymbol{x}$ 有

    $$\langle\nabla f(\boldsymbol{x}),\boldsymbol{x}-\boldsymbol{x}^*\rangle\ge\frac{\mu}{2}\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2+\frac{1}{2L}\|\nabla f(\boldsymbol{x})\|_2^2,$$

    则称 $f$ 满足**规则性条件**（regularity condition）。

它是[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 定理 4.1 的证明中那个联合不等式的弱化形式：只保留了步长 $\alpha_k\equiv1/L$ 恰好用到的部分，且不要求 $f$ 凸。

## 2. PŁ 条件下的函数值线性收敛

PŁ 条件把梯度的大小与离最优值多远直接挂钩，于是不必知道曲率下界，也能把每步下降量换算成函数值缺口的一个固定比例。

!!! abstract "定理 2.1（PŁ 条件下的函数值线性收敛）"
    设 $f$ 满足 PŁ 条件（常数 $0<\mu\le L$）且 $L$-光滑，取 $\alpha_k\equiv1/L$。则

    $$f(\boldsymbol{x}^k)-f^*\le\left(1-\frac{\mu}{L}\right)^{k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr).$$

??? note "证明"
    **要证**：每步把 $f(\boldsymbol{x}^k)-f^*$ 至少乘上 $1-\frac{\mu}{L}$，再递推 $k$ 次。

    **已知**：
    - PŁ 条件 $\|\nabla f(\boldsymbol{x})\|_2^2\ge2\mu\bigl(f(\boldsymbol{x})-f^*\bigr)$（定义 1.2）；
    - 二次上界 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$（[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 的引理 2.1）；
    - 迭代格式 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$。

    **第一步（把一步下降量写成梯度的函数）**：在二次上界中取 $\boldsymbol{y}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)=\boldsymbol{x}^{k+1}$，得

    $$f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)-\frac{1}{L}\|\nabla f(\boldsymbol{x}^k)\|_2^2+\frac{L}{2}\cdot\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2=f(\boldsymbol{x}^k)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^k)\|_2^2.$$

    **第二步（用 PŁ 条件换成函数值缺口）**：两边同减 $f^*$，再由 PŁ 条件乘 $-\frac{1}{2L}$（不等号反向），得

    $$f(\boldsymbol{x}^{k+1})-f^*\le\bigl(f(\boldsymbol{x}^k)-f^*\bigr)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\left(1-\frac{\mu}{L}\right)\bigl(f(\boldsymbol{x}^k)-f^*\bigr).$$

    **第三步（递推）**：上式对每个 $k\ge0$ 成立，逐次代入即得 $f(\boldsymbol{x}^k)-f^*\le\left(1-\frac{\mu}{L}\right)^{k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr)$。

    **结论**：当 $0<\mu\le L$ 时收缩因子落在 $[0,1)$ 内，故 $f(\boldsymbol{x}^k)\to f^*$。$\square$

这个结论只关于**函数值**：PŁ 条件不保证极小点唯一，也不保证 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\to0$。

## 3. 规则性条件下的迭代点线性收敛

要控制迭代点本身，就得控制 $\boldsymbol{x}^k-\boldsymbol{x}^*$ 而不是 $f(\boldsymbol{x}^k)-f^*$，这正是规则性条件做的事。

!!! abstract "定理 3.1（规则性条件下的迭代点线性收敛）"
    设 $f$ 满足定义 1.3 的规则性条件（参数 $0<\mu\le L$），取 $\alpha_k\equiv1/L$。则

    $$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{\mu}{L}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2.$$

??? note "证明"
    **要证**：$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{\mu}{L}\right)\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2$，再递推 $k$ 次。

    **已知**：
    - 规则性条件（定义 1.3）对一切 $\boldsymbol{x}$ 成立；
    - $\boldsymbol{x}^*$ 是极小点；
    - 迭代格式 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$。

    **第一步（展开一步的误差平方）**：记 $\boldsymbol{s}=\boldsymbol{x}^k-\boldsymbol{x}^*$、$\boldsymbol{g}=\nabla f(\boldsymbol{x}^k)$，把 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=\boldsymbol{s}-\frac1L\boldsymbol{g}$ 代入平方得

    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2=\|\boldsymbol{s}\|_2^2-\frac{2}{L}\langle\boldsymbol{g},\boldsymbol{s}\rangle+\frac{1}{L^2}\|\boldsymbol{g}\|_2^2.$$

    **第二步（用规则性条件压住交叉项）**：规则性条件给出 $\langle\boldsymbol{g},\boldsymbol{s}\rangle$ 的下界，乘 $-\frac{2}{L}$ 后不等号反向，且 $\frac{2}{L}\cdot\frac{1}{2L}\|\boldsymbol{g}\|_2^2$ 与末项相消，得

    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\|\boldsymbol{s}\|_2^2-\frac{\mu}{L}\|\boldsymbol{s}\|_2^2-\frac{1}{L^2}\|\boldsymbol{g}\|_2^2+\frac{1}{L^2}\|\boldsymbol{g}\|_2^2=\left(1-\frac{\mu}{L}\right)\|\boldsymbol{s}\|_2^2.$$

    **第三步（递推）**：逐次代入即得 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{\mu}{L}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$。

    **结论**：当 $0<\mu\le L$ 时迭代点以线性速率收敛到 $\boldsymbol{x}^*$。$\square$

与定理 2.1 相比，这条定理把对函数值的控制加强成对迭代点的控制，代价是要假设存在极小点并满足更强的规则性条件。

## 4. 过参数化线性回归与隐式正则

作为 PŁ 条件最常用的实例，考虑样本数少于特征数的过参数化线性回归：$A^{\mathsf T}A$ 秩亏，问题不可能强凸，却仍然线性收敛。

!!! abstract "定理 4.1（过参数化线性回归：$f^*=0$ 与 PŁ 条件）"
    设 $A\in\mathbb{R}^{m\times n}$ 行满秩且 $m<n$，$\boldsymbol{y}\in\mathbb{R}^m$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2$。则 $f^*=0$，$f$ 是 $L=\lambda_{\max}(AA^{\mathsf T})$-光滑的且满足 PŁ 条件，$\mu=\lambda_{\min}(AA^{\mathsf T})$；取 $\alpha_k\equiv1/L$ 时

    $$f(\boldsymbol{x}^k)-f^*\le\left(1-\frac{\lambda_{\min}(AA^{\mathsf T})}{\lambda_{\max}(AA^{\mathsf T})}\right)^{k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr).$$

??? note "推导"
    **要证**：$f^*=0$ 且可达；$f$ 是 $L=\lambda_{\max}(AA^{\mathsf T})$-光滑的；$f$ 满足 PŁ 条件，常数可取 $\mu=\lambda_{\min}(AA^{\mathsf T})$。

    **已知**：
    - $A$ 行满秩使 $AA^{\mathsf T}$ 对称正定，故对一切 $\boldsymbol{z}$ 有 $\boldsymbol{z}^{\mathsf T}AA^{\mathsf T}\boldsymbol{z}\ge\lambda_{\min}(AA^{\mathsf T})\|\boldsymbol{z}\|_2^2$；
    - $\nabla f(\boldsymbol{x})=A^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y})$；
    - 本页定理 2.1。

    **第一步（核对 $f^*=0$）**：$A$ 行满秩意味着 $A$ 是满射，方程 $A\boldsymbol{x}=\boldsymbol{y}$ 有解，故 $f^*=0$ 且极小点集为 $\{\boldsymbol{x}:A\boldsymbol{x}=\boldsymbol{y}\}$。

    **第二步（定出 PŁ 常数）**：由 $\nabla f=A^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y})$ 与 Rayleigh 商下界，

    $$\|\nabla f(\boldsymbol{x})\|_2^2=(A\boldsymbol{x}-\boldsymbol{y})^{\mathsf T}AA^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y})\ge\lambda_{\min}(AA^{\mathsf T})\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2=2\lambda_{\min}(AA^{\mathsf T})f(\boldsymbol{x}).$$

    **第三步（核对光滑常数）**：$\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})=A^{\mathsf T}A(\boldsymbol{x}-\boldsymbol{y})$，且 $A^{\mathsf T}A$ 与 $AA^{\mathsf T}$ 的非零特征值相同，故 $\|A^{\mathsf T}A\|_2=\lambda_{\max}(AA^{\mathsf T})$，从而 $\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le\lambda_{\max}(AA^{\mathsf T})\|\boldsymbol{x}-\boldsymbol{y}\|_2$。

    **结论**：把 $\mu=\lambda_{\min}(AA^{\mathsf T})$、$L=\lambda_{\max}(AA^{\mathsf T})$ 代入定理 2.1，即得所给速率。$\square$

这里对 $\{\boldsymbol{a}_i\}$ 的要求只是行满秩，对 $\{\boldsymbol{y}_i\}$ 毫无要求。

若初始点 $\boldsymbol{x}^0\in\operatorname{range}(A^{\mathsf T})$，由于梯度恒在 $\operatorname{range}(A^{\mathsf T})$ 中，迭代始终留在该子空间。

最小范数解满足 $A\boldsymbol{x}=\boldsymbol{y}$ 与 $\boldsymbol{x}=A^{\mathsf T}\boldsymbol{\nu}$，故迭代收敛时必是它。这就是梯度法的**隐式正则**（implicit regularization）：不加正则项，也自动挑出范数最小的解。

## 5. 非凸问题：下降到稳定点

低秩矩阵补全、盲反卷积、字典学习与深度网络的损失都可能非凸，优化路径上散布着局部极小与鞍点，一般没有算法能高效求得全局最优。能期望的保证依次减弱：收敛到稳定点（$\nabla f=\boldsymbol{0}$）、收敛到局部极小、在合适初值下局部收敛到全局极小；梯度法只能保证第一条。

!!! abstract "定理 5.1（非凸 $L$-光滑：趋于稳定点）"
    设 $f$ 是 $L$-光滑的且下方有界，$f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$，取 $\alpha_k\equiv1/L$。则

    $$\lim_{k\to\infty}\|\nabla f(\boldsymbol{x}^k)\|_2=0,\qquad\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{2L\bigl(f(\boldsymbol{x}^0)-f^*\bigr)}{T+1}.$$

??? note "证明"
    **要证**：$\lim_{k\to\infty}\|\nabla f(\boldsymbol{x}^k)\|_2=0$，且上述最小值估计对一切 $T\ge0$ 成立。

    **已知**：
    - $f$ 是 $L$-光滑的且下方有界，即对一切 $\boldsymbol{x}$ 有 $f(\boldsymbol{x})\ge f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$；
    - 迭代格式 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$；
    - 二次上界 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$（[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 的引理 2.1）。

    **第一步（把一步看成最小化二次模型）**：对 $\alpha\le1/L$，$q_{\boldsymbol{x}}(\boldsymbol{y})=f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{1}{2\alpha}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$ 由二次上界是 $f$ 的上界函数，而 $\nabla q_{\boldsymbol{x}}(\boldsymbol{y})=\nabla f(\boldsymbol{x})+\frac1\alpha(\boldsymbol{y}-\boldsymbol{x})=\boldsymbol{0}$ 的唯一解是 $\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})$；取 $\alpha=1/L$ 时它就是 $\boldsymbol{x}^{k+1}$，故

    $$f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^k)\|_2^2.$$

    **第二步（求和并望远镜相消）**：对 $k=0,1,\dots,T$ 相加，再用 $f(\boldsymbol{x}^{T+1})\ge f^*$，得

    $$\frac{1}{2L}\sum_{k=0}^{T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le f(\boldsymbol{x}^0)-f(\boldsymbol{x}^{T+1})\le f(\boldsymbol{x}^0)-f^*.$$

    **第三步（取极限并估步数）**：上式对一切 $T$ 成立，故级数 $\sum_k\|\nabla f(\boldsymbol{x}^k)\|_2^2$ 收敛、通项趋于 $0$；又最小值不超过平均值，于是 $\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{2L(f(\boldsymbol{x}^0)-f^*)}{T+1}$，即找 $\varepsilon$-稳定点需 $O(1/\varepsilon^2)$ 步。

    **结论**：梯度范数趋于零，故非凸情形下梯度法只保证轨迹中出现（近似）稳定点，不保证迭代序列本身收敛。$\square$

鞍点处 $\nabla f=\boldsymbol{0}$，若恰好从鞍点出发梯度法就停在原地；但随机初始化几乎不会遇到这种情形。

## 例题

!!! example "例 1（隐式正则：一步给出最小范数解）"
    设 $A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}$，$\boldsymbol{y}=(1,1)^{\mathsf T}$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2$，取 $\boldsymbol{x}^0=\boldsymbol{0}$ 与 $\alpha=1/\lambda_{\max}(AA^{\mathsf T})$。求 $\boldsymbol{x}^1$，并说明它的范数在全部最优点中最小。

??? note "解答"
    $AA^{\mathsf T}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ 的特征值为 $1$ 与 $3$，故 $\alpha=1/3$，

    $$\boldsymbol{x}^1=\frac13 A^{\mathsf T}\boldsymbol{y}=\left(\frac13,\frac13,\frac23\right)^{\mathsf T}.$$

    此时 $A\boldsymbol{x}^1=\boldsymbol{y}$，$f(\boldsymbol{x}^1)=0$ 已达最优。又 $\operatorname{rank}(A)=2<3$，解不唯一；最小范数解满足 $A\boldsymbol{x}=\boldsymbol{y}$ 与 $\boldsymbol{x}=A^{\mathsf T}\boldsymbol{\nu}$，取 $\boldsymbol{\nu}=(\frac13,\frac13)$ 恰好得到 $\boldsymbol{x}^1$，故 $\|\boldsymbol{x}^1\|_2=\sqrt6/3$ 在全部解中最小。这正是定理 4.1 之后的隐式正则现象：从 $\boldsymbol{x}^0=\boldsymbol{0}$ 出发，梯度下降自动选出最小范数解。

!!! example "例 2（鞍点与下方有界假设）"
    设 $f(\boldsymbol{x})=\frac12(x_1^2-x_2^2)$，从标准正态分布 $\boldsymbol{x}^0\sim N(\boldsymbol{0},I)$ 出发，取 $\alpha_k\equiv\eta\in(0,1)$。说明 $\boldsymbol{0}$ 是鞍点，并判断梯度法的轨迹。

??? note "解答"
    $\nabla f(\boldsymbol{x})=(x_1,-x_2)$，故 $\nabla f(\boldsymbol{0})=\boldsymbol{0}$；$\nabla^2f=\operatorname{diag}(1,-1)$ 不定，故 $\boldsymbol{0}$ 是鞍点。迭代为

    $$\boldsymbol{x}^{k+1}=\bigl((1-\eta)x_1^k,\ (1+\eta)x_2^k\bigr)^{\mathsf T},\qquad \boldsymbol{x}^k=\bigl((1-\eta)^k x_1^0,\ (1+\eta)^k x_2^0\bigr)^{\mathsf T}.$$

    以概率 $1$ 有 $x_2^0\ne0$，故 $|x_2^k|\to\infty$，即随机初始化不会停在鞍点。这里 $f$ 沿 $x_2$ 方向无下界，不满足定理 5.1 的「下方有界」，所以轨迹发散并不与定理 5.1 矛盾：正是下方有界保证望远镜求和中的 $f(\boldsymbol{x}^{T+1})\ge f^*$ 成立。

## 习题

1. 举例说明 PŁ 条件不能保证极小点唯一。
2. 设 $A=(1,2)$，$\boldsymbol{y}=3$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2$，$\boldsymbol{x}^0=\boldsymbol{0}$。求定理 4.1 中的 $L$ 与 $\mu$，算一步迭代，并验证 $\boldsymbol{x}^1$ 是最小范数解。
3. 设 $f$ 非凸但 $L$-光滑且下方有界，要把 $\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2$ 压到 $\varepsilon$，用定理 5.1 给出 $T$ 的下界估计。

??? note "习题答案"
    **1.** 取 $A=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}\|_2^2$。则 $\|\nabla f(\boldsymbol{x})\|_2^2=\|A^{\mathsf T}A\boldsymbol{x}\|_2^2\ge\lambda_{\min}(AA^{\mathsf T})\|A\boldsymbol{x}\|_2^2=2f(\boldsymbol{x})$，即 PŁ 条件对 $\mu=1$ 成立；但极小点集是 $\ker A=\{(0,0,t):t\in\mathbb{R}\}$，并非单点。

    **2.** $AA^{\mathsf T}=5$ 只有一个特征值，故 $L=\mu=5$，步长 $\alpha=1/5$。第一步 $\boldsymbol{x}^1=\frac15 A^{\mathsf T}\boldsymbol{y}=\frac35(1,2)^{\mathsf T}=(\frac35,\frac65)^{\mathsf T}$，且 $A\boldsymbol{x}^1=3$，$f(\boldsymbol{x}^1)=0$ 已达最优。又 $\boldsymbol{x}^1=A^{\mathsf T}\boldsymbol{\nu}$ 取 $\boldsymbol{\nu}=\frac35$，满足解集 $A\boldsymbol{x}=\boldsymbol{y}$ 上最小范数解的 KKT 条件，故它是最小范数解；定理 4.1 的收缩因子为 $1-\mu/L=0$，与「一步收敛」一致。

    **3.** 定理 5.1 给出 $\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{2L(f(\boldsymbol{x}^0)-f^*)}{T+1}$，要它不超过 $\varepsilon$ 只需 $T+1\ge\frac{2L(f(\boldsymbol{x}^0)-f^*)}{\varepsilon}$，即 $T\ge\frac{2L(f(\boldsymbol{x}^0)-f^*)}{\varepsilon}-1$。这就是常说的 $O(1/\varepsilon^2)$ 步找到 $\varepsilon$-稳定点（按梯度范数平方计）。

## 相关页面

- 概览：[梯度下降法](gradient-descent.md)
- 同组：[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)
- 前置：[凸函数](convex-functions.md)
- 应用与对照：[最小二乘问题](../numerical-linear-algebra/least-squares.md)（过参数化与最小范数解的来源）、[牛顿法](newton.md)
- 栏目索引：[最优化](index.md)
