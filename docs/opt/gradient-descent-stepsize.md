# 梯度下降的迭代格式与步长

梯度下降每一步都要回答两个问题：往哪个方向走、沿着这个方向走多远。本页先给出迭代格式与下降方向的严格定义，再用局部二次模型说明步长必须与曲率匹配，最后把「选步长」化成三个能真算的一维准则：精确线搜索、Armijo 回溯与 Wolfe/Goldstein 条件。

!!! tip "前置与后续"
    前置：多元微积分中的梯度与 Hessian，以及[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)中的谱范数与条件数。后续：本页只负责「一步走多远」，走得快不快见[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)；把强凸性换成更弱的结构条件、以及没有全局最优保证的非凸情形，见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)。三页的总入口是栏目概览[梯度下降法](gradient-descent.md)。

## 1. 迭代格式与下降方向

设 $f:\mathbb{R}^n\to\mathbb{R}$ 连续可微，考虑无约束问题 $\min_{\boldsymbol{x}}f(\boldsymbol{x})$。迭代法的一般格式为 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k+\alpha_k\boldsymbol{d}^k$：方向决定往哪走，步长决定走多远。写成这个形式之后，算法设计就只剩两件事——挑一个下降方向，再挑一个合适的 $\alpha_k$。

!!! abstract "定义 1.1（下降方向与梯度下降法）"
    设 $\boldsymbol{x}^k$ 为当前迭代点。若向量 $\boldsymbol{d}^k$ 满足 $\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k<0$，则称它是 $\boldsymbol{x}^k$ 处的**下降方向**（descent direction）；正数 $\alpha_k$ 称为**步长**（step size）。取 $\boldsymbol{d}^k=-\nabla f(\boldsymbol{x}^k)$ 得到的
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)$$
    
    称为**梯度下降法**（gradient descent, GD）。

记 $\varphi(\alpha)=f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)$，其一阶展开为 $\varphi(\alpha)=f(\boldsymbol{x}^k)+\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k+O(\alpha^2\|\boldsymbol{d}^k\|_2^2)$。由 Cauchy 不等式有 $\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k\ge-\|\nabla f(\boldsymbol{x}^k)\|_2\|\boldsymbol{d}^k\|_2$，等号在 $\boldsymbol{d}^k=-\nabla f(\boldsymbol{x}^k)$ 处取到：在 $\|\boldsymbol{d}^k\|_2$ 固定的所有方向里，负梯度让一阶下降量最大。

## 2. 二次模型与最优常数步长

梯度下降的一步还可以看成求解一个局部二次模型：在 $f(\boldsymbol{x}^k)$ 的一阶近似上加一项 $\|\boldsymbol{x}-\boldsymbol{x}^k\|_2^2$ 来惩罚「离当前点太远」，模型的最小点恰好还是 $\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)$，即

$$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x}^k)+\nabla f(\boldsymbol{x}^k)^{\mathsf T}(\boldsymbol{x}-\boldsymbol{x}^k)+\frac{1}{2\alpha_k}\|\boldsymbol{x}-\boldsymbol{x}^k\|_2^2\right\}=\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k).$$

系数 $1/(2\alpha_k)$ 像「信任半径」的倒数：$\alpha_k$ 越小，模型越相信线性部分；$\alpha_k$ 越大，越愿意沿一个方向走远。这只说明步长要与曲率匹配，下面的定理把「匹配」定成了具体的最优值。

!!! abstract "定理 2.1（二次目标上的最优常数步长）"
    设 $Q\in\mathbb{R}^{n\times n}$ 对称正定，$f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^{\mathsf T}Q(\boldsymbol{x}-\boldsymbol{x}^*)$，从而 $\nabla f(\boldsymbol{x})=Q(\boldsymbol{x}-\boldsymbol{x}^*)$；记 $Q$ 的最大、最小特征值为 $\lambda_1\ge\lambda_n>0$。若取常数步长
    
    $$\alpha_k\equiv\eta=\frac{2}{\lambda_1+\lambda_n},$$
    
    则
    
    $$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\le\left(\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2=\left(\frac{\kappa-1}{\kappa+1}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2,\qquad \kappa=\frac{\lambda_1}{\lambda_n}.$$

??? note "证明"
    **要证**：在步长 $\eta=2/(\lambda_1+\lambda_n)$ 下，误差满足 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\le\left(\frac{\kappa-1}{\kappa+1}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$，其中 $\kappa=\lambda_1/\lambda_n$。
    
    **已知**：$Q$ 对称正定，特征值 $\lambda_1\ge\cdots\ge\lambda_n>0$；$f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^{\mathsf T}Q(\boldsymbol{x}-\boldsymbol{x}^*)$，故 $\nabla f(\boldsymbol{x})=Q(\boldsymbol{x}-\boldsymbol{x}^*)$；步长取 $\eta=2/(\lambda_1+\lambda_n)$；对称矩阵的谱范数等于其特征值绝对值的最大者。
    
    **第一步：把迭代改写成误差的线性递推。** 只有把「离最优点多远」单独记成一个向量，收敛问题才化成一个矩阵乘幂的范数估计。记 $\boldsymbol{e}^k=\boldsymbol{x}^k-\boldsymbol{x}^*$，代入 $\nabla f(\boldsymbol{x}^k)=Q(\boldsymbol{x}^k-\boldsymbol{x}^*)$ 并在等式两边减去 $\boldsymbol{x}^*$：
    
    $$\boldsymbol{e}^{k+1}=\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=(I-\eta Q)(\boldsymbol{x}^k-\boldsymbol{x}^*)=(I-\eta Q)\boldsymbol{e}^k.$$
    
    **第二步：把收缩率化为 $\|I-\eta Q\|_2$ 的计算。** 递推一旦写成齐次形式，收敛因子就完全由 $I-\eta Q$ 的谱范数决定。$I-\eta Q$ 对称，故其谱范数等于特征值绝对值的最大者；又 $1-\eta\lambda_i$ 关于 $\lambda_i$ 单调（$\eta>0$），绝对值最大者必在区间端点 $\lambda_1$ 或 $\lambda_n$ 处取到：
    
    $$\|I-\eta Q\|_2=\max_{1\le i\le n}|1-\eta\lambda_i|=\max\bigl\{|1-\eta\lambda_1|,\,|1-\eta\lambda_n|\bigr\}.$$
    
    **第三步：选 $\eta$ 使两个端点等值，得到最小的收缩因子。** 取 $\eta=2/(\lambda_1+\lambda_n)$ 的全部理由就是让上一步两个端点的绝对值相等；直接代入算得 $1-\eta\lambda_1=\frac{\lambda_1+\lambda_n-2\lambda_1}{\lambda_1+\lambda_n}=-\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}$ 与 $1-\eta\lambda_n=\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}$，于是
    
    $$\|I-\eta Q\|_2=\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}=\frac{\kappa-1}{\kappa+1}<1.$$
    
    **结论**：把第一步的递推展开 $k$ 次，得 $\|\boldsymbol{e}^k\|_2\le\|I-\eta Q\|_2^{k}\|\boldsymbol{e}^0\|_2$，再代入第三步的值，就得到 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\le\left(\frac{\kappa-1}{\kappa+1}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$。$\square$

定理 2.1 说明收敛只由条件数 $\kappa$ 决定：各方向曲率越均匀（$\kappa$ 越接近 $1$）收敛越快，这与[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)中「条件数放大右端误差」是同一个量。但它要求预知 $\lambda_1,\lambda_n$，实际计算中得不到，这正是线搜索的动机。

## 3. 精确线搜索

线搜索把「选步长」化为一维问题：固定下降方向 $\boldsymbol{d}^k$，令 $\varphi(\alpha)=f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)$，要求 $\varphi$ 充分下降，而寻找步长的计算量又不能太大。

!!! abstract "定义 3.1（精确线搜索）"
    若 $\alpha_k=\arg\min_{\alpha>0}\varphi(\alpha)$，则称该步长规则为**精确线搜索**（exact line search）。对定理 2.1 的正定二次目标，$\varphi$ 是 $\alpha$ 的二次函数，可直接解出；记 $\boldsymbol{g}^k=Q(\boldsymbol{x}^k-\boldsymbol{x}^*)=\nabla f(\boldsymbol{x}^k)$，则
    
    $$\alpha_k=\frac{\|\boldsymbol{g}^k\|_2^2}{(\boldsymbol{g}^k)^{\mathsf T}Q\boldsymbol{g}^k}.$$

!!! abstract "命题 3.1（二次目标上精确线搜索的速率）"
    设 $Q$ 对称正定，$f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^{\mathsf T}Q(\boldsymbol{x}-\boldsymbol{x}^*)$，$\lambda_1\ge\lambda_n>0$ 为 $Q$ 的特征值。若每步取精确线搜索，则
    
    $$f(\boldsymbol{x}^k)-f(\boldsymbol{x}^*)\le\left(\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}\right)^{2k}\bigl(f(\boldsymbol{x}^0)-f(\boldsymbol{x}^*)\bigr)=\left(\frac{\kappa-1}{\kappa+1}\right)^{2k}\bigl(f(\boldsymbol{x}^0)-f(\boldsymbol{x}^*)\bigr).$$

这个收敛因子与定理 2.1 完全相同（推导归结为 Kantorovich 不等式 $\frac{\|\boldsymbol{y}\|^4}{(\boldsymbol{y}^{\mathsf T}Q\boldsymbol{y})(\boldsymbol{y}^{\mathsf T}Q^{-1}\boldsymbol{y})}\ge\frac{4\lambda_1\lambda_n}{(\lambda_1+\lambda_n)^2}$），但精确线搜索每步要解一维极小化，对一般 $f$ 代价过高，实用算法都改用下面这类非精确准则。

## 4. Armijo 准则与回溯法

!!! abstract "定义 4.1（Armijo 准则与回溯法）"
    设 $\boldsymbol{d}^k$ 是 $\boldsymbol{x}^k$ 处的下降方向，$c_1\in(0,1)$。若
    
    $$f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,$$
    
    则称 $\alpha$ 满足 **Armijo 准则**（Armijo condition）。给定初值 $\hat\alpha>0$ 与 $\gamma\in(0,1)$，**回溯法**（backtracking）取 $\alpha_k=\gamma^{j_0}\hat\alpha$，其中 $j_0$ 是使上式成立的最小非负整数。

Armijo 准则的几何含义是点 $(\alpha,\varphi(\alpha))$ 落在直线 $l(\alpha)=\varphi(0)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k$ 的下方；由于 $\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k<0$，只要 $\alpha$ 充分小它就成立，故 $c_1$ 常取 $10^{-3}$ 这类小常数。但 $\alpha=0$ 平凡满足，单靠它既可能让迭代点不动，也可能只保证函数值单调下降却不收敛（见本页例 1），因此还需要限制步长不能太小。

!!! abstract "命题 4.1（回溯法有限步终止）"
    设 $\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k<0$，$c_1\in(0,1)$，$\gamma\in(0,1)$，$\hat\alpha>0$。则回溯法在有限步内输出满足 Armijo 准则的步长。

??? note "证明"
    **要证**：存在有限整数 $j\ge0$ 使 $\alpha=\gamma^j\hat\alpha$ 满足 Armijo 准则（定义 4.1），从而最小下标 $j_0$ 存在。
    
    **已知**：$\boldsymbol{d}^k$ 是 $\boldsymbol{x}^k$ 处的下降方向，故 $\varphi'(0)=\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k<0$，其中 $\varphi(\alpha)=f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)$；$0<c_1<1$，$0<\gamma<1$，$\hat\alpha>0$；$\varphi$ 在 $0$ 处可微。
    
    **第一步：证明 $\varphi'(0)<c_1\varphi'(0)$，即目标斜率比 Armijo 直线更陡。** 这是全证明的枢纽：正因为 $c_1\varphi'(0)$ 严格大于 $\varphi'(0)$，差商的极限才落在 $c_1\varphi'(0)$ 之下。写出差商的极限并用下降性：
    
    $$\lim_{\alpha\to0^+}\frac{\varphi(\alpha)-\varphi(0)}{\alpha}=\varphi'(0)=\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k<0,$$
    
    又 $c_1\varphi'(0)-\varphi'(0)=(c_1-1)\varphi'(0)>0$：两个数都是负数，乘上 $c_1-1<0$ 后变正，这正是「严格」二字的来源。
    
    **第二步：用极限定义把严格不等式翻译成 $\alpha$ 充分小时的函数不等式。** 取 $\varepsilon=(c_1-1)\varphi'(0)>0$，按极限定义存在 $\bar\alpha>0$，使一切 $0<\alpha<\bar\alpha$ 满足 $\frac{\varphi(\alpha)-\varphi(0)}{\alpha}\le\varphi'(0)+\varepsilon=c_1\varphi'(0)$，即 $\varphi(\alpha)\le\varphi(0)+c_1\alpha\varphi'(0)$，这正是 Armijo 准则。
    
    **第三步：在几何序列 $\gamma^j\hat\alpha$ 上取到足够小的 $\alpha$。** 因 $0<\gamma<1$，有 $\gamma^j\hat\alpha\to0$，故必有某个 $j$ 使 $\gamma^j\hat\alpha<\bar\alpha$，该 $j$ 已使 Armijo 准则成立。
    
    **结论**：满足 Armijo 准则的步长至少有一个，定义 4.1 中的最小下标 $j_0$ 存在且有限，回溯法在有限步内终止。$\square$

还可以证明回溯步长的正下界：若 $f$ 为 $L$-光滑（定义见[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)第 1 节）且取 $c_1=\frac12$，则 $\alpha_k\ge\alpha_{\min}=\min\{\hat\alpha,\gamma/L\}$，于是回溯法与固定步长同阶地满足 $O(1/k)$，也顺带给出了 $L$ 的估计（回溯法本身就可以当作 $L$ 的一个探测手段）。

## 5. Wolfe 与 Goldstein 准则

Armijo 准则只管「下降得够不够」，不管「步长是不是已经太小」。另一种约束方向是给 $\varphi$ 的斜率也加一条不等式，从而把步长夹在一个区间里。

!!! abstract "定义 5.1（Goldstein 准则与 Wolfe 准则）"
    设 $\boldsymbol{d}^k$ 是下降方向。若常数 $c\in(0,\frac12)$ 使
    
    $$f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,\qquad f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\ge f(\boldsymbol{x}^k)+(1-c)\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,$$
    
    则称 $\alpha$ 满足 **Goldstein 准则**；若 $0<c_1<c_2<1$ 使
    
    $$f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,\qquad \nabla f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)^{\mathsf T}\boldsymbol{d}^k\ge c_2\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,$$
    
    则称 $\alpha$ 满足 **Wolfe 准则**（Wolfe conditions）。

Wolfe 的第二式要求 $\varphi'(\alpha)=\nabla f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)^{\mathsf T}\boldsymbol{d}^k$ 不小于 $c_2\varphi'(0)$，从而排除过小的步长；而 $\varphi$ 的极小点满足 $\varphi'(\alpha^*)=0>c_2\varphi'(0)$，所以只要 $c_1$ 足够小，Wolfe 准则通常包含精确线搜索的解。Goldstein 准则的第二式则给出 $\varphi$ 在步长方向的曲率信息，同时把两侧的斜率都管住。

## 例题

!!! example "例 1（函数值单调下降不保证收敛）"
    考虑一维问题 $\min_x f(x)=x^2$，取 $x^0=1$，下降方向只有 $\pm1$，故迭代为 $x^{k+1}=x^k-\alpha_k\operatorname{sign}(x^k)$，并只要求 $f(x^{k+1})<f(x^k)$。取 $\alpha_k=3^{-(k+1)}$ 或 $\alpha_k=1+2\cdot3^{-(k+1)}$，分别讨论其收敛性。

??? note "解答"
    对第一种步长可归纳证明 $x^k=\frac12(1+3^{-k})$：$x^0=1$ 时成立，且若 $x^k=\frac12(1+3^{-k})$，则 $x^{k+1}=\frac12(1+3^{-k})-\frac{1}{3^{k+1}}=\frac12(1+3^{-(k+1)})$。故 $x^k\to\frac12$，而 $f(1/2)=1/4>0=f(0)$：极限点不是极小点。
    
    对第二种步长同样归纳可得 $x^k=\frac{(-1)^k}{2}(1+3^{-k})$，于是 $|x^k|=\frac12(1+3^{-k})$ 单调趋于 $\frac12$，而符号每步翻转，故 $\{x^k\}$ 没有极限。
    
    两个序列的函数值都单调下降，却分别收敛到非极小点与振荡发散，可见「函数值下降」远不足以保证收敛。第二种步长对充分大的 $k$ 还违反 Armijo 准则：一维情形 $\varphi(\alpha)=(|x|-\alpha)^2$，Armijo 化为 $\alpha\le2(1-c_1)|x|$，而 $\alpha_k\to1$ 且 $2(1-c_1)|x^k|\to1-c_1<1$。

!!! example "例 2（二次函数上的固定步长）"
    设 $f(x,y)=x^2+10y^2$，初始点 $(x^0,y^0)=(10,1)$，步长取常数。求使误差单调收缩的最优步长，并估计取 $\alpha=0.085$ 迭代 $15$ 次后的误差。

??? note "解答"
    $Q=\operatorname{diag}(2,20)$，$\lambda_1=20$，$\lambda_n=2$，$\kappa=10$。最优步长 $\eta=2/22=1/11\approx0.091$，收敛因子 $(\kappa-1)/(\kappa+1)=9/11\approx0.818$。取 $\alpha=0.085$ 时
    
    $$I-\alpha Q=\operatorname{diag}(0.83,\,-0.70),\qquad \|I-\alpha Q\|_2=0.83,$$
    
    故 $\|\boldsymbol{x}^{15}-\boldsymbol{x}^*\|_2\le0.83^{15}\sqrt{101}\approx0.061\times10.05\approx0.61$。分坐标看：$y$ 方向每步乘 $-0.70$，$15$ 步后只剩 $1\times0.70^{15}\approx4.7\times10^{-3}$ 且符号交替；$x$ 方向每步只乘 $0.83$，残差仍有 $10\times0.83^{15}\approx0.61$。快方向早已收敛、慢方向主导误差，正是定理 2.1 中 $(\kappa-1)/(\kappa+1)$ 的含义。

## 习题

1. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\mathsf T}Q\boldsymbol{x}$，$Q=\operatorname{diag}(1,9)$，$\boldsymbol{x}^0=(1,1)^{\mathsf T}$，取 $\eta=2/(\lambda_1+\lambda_n)$。写出 $\boldsymbol{x}^k$，并验证定理 2.1 的界取等号。
2. 对 $f(x)=x^2$ 的固定步长梯度法，求使 $\{x^k\}$ 收敛的 $\alpha$ 的取值范围，并解释 $\alpha=\frac12$、$\alpha=1$、$\alpha=2$ 三种情形。
3. 对 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\mathsf T}Q\boldsymbol{x}$（$Q$ 对称正定）推导定义 3.1 中精确线搜索的步长公式，并说明它与定理 2.1 的常数步长 $\eta=2/(\lambda_1+\lambda_n)$ 何时相等。

??? note "习题答案"
    **1.** $\lambda_1=9$，$\lambda_n=1$，$\eta=0.2$，$I-\eta Q=\operatorname{diag}(0.8,-0.8)$，谱范数 $0.8=(9-1)/(9+1)$，故 $\boldsymbol{x}^k=(0.8^k,(-0.8)^k)^{\mathsf T}$，$\|\boldsymbol{x}^k\|_2=0.8^k\sqrt2$，与定理 2.1 的界相等。
    
    **2.** $\nabla f=2x$，故 $x^{k+1}=(1-2\alpha)x^k$，收敛当且仅当 $|1-2\alpha|<1$，即 $0<\alpha<1$。$\alpha=\frac12$ 时因子为 $0$，一步到 $0$；$\alpha=1$ 时因子为 $-1$，$x^k=(-1)^kx^0$ 振荡而不收敛；$\alpha=2$ 时因子为 $-3$，$|x^k|=3^k|x^0|$ 发散。
    
    **3.** 记 $\boldsymbol{g}=\nabla f(\boldsymbol{x}^k)=Q\boldsymbol{x}^k$，则 $\varphi(\alpha)=\frac12(\boldsymbol{x}^k-\alpha\boldsymbol{g})^{\mathsf T}Q(\boldsymbol{x}^k-\alpha\boldsymbol{g})$ 是 $\alpha$ 的二次函数，$\varphi'(\alpha)=\alpha\,\boldsymbol{g}^{\mathsf T}Q\boldsymbol{g}-\|\boldsymbol{g}\|_2^2$，令其为零得 $\alpha=\|\boldsymbol{g}\|_2^2/(\boldsymbol{g}^{\mathsf T}Q\boldsymbol{g})$。由 Rayleigh 商 $\lambda_n\le(\boldsymbol{g}^{\mathsf T}Q\boldsymbol{g})/\|\boldsymbol{g}\|_2^2\le\lambda_1$ 知 $\alpha\in[1/\lambda_1,1/\lambda_n]$；而 $\eta=2/(\lambda_1+\lambda_n)$ 恰是 $1/\lambda_1$ 与 $1/\lambda_n$ 的调和平均，所以两条步长规则对一切 $\boldsymbol{g}$ 给出同一个值时必有 $\lambda_1=\lambda_n$，即 $Q=cI$（$\kappa=1$），此时两者都等于 $1/c$。

## 相关页面

- 概览：[梯度下降法](gradient-descent.md)
- 同组：[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)、[结构性条件与非凸收敛](gradient-descent-nonconvex.md)
- 栏目索引：[最优化](index.md)
- 前置：[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)、[凸函数](convex-functions.md)
- 后续：[梯度类方法与加速](gradient-accelerated.md)（非光滑与加速）、[牛顿法](newton.md)（用二阶信息取代线搜索）
- 对照：[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)
