# 梯度下降的迭代格式与步长

梯度下降每一步都要回答两个问题：往哪个方向走、沿着这个方向走多远。
本页先给出迭代格式与下降方向的定义，再用局部二次模型说明步长必须与曲率匹配，最后把「选步长」化成精确线搜索、Armijo 回溯与 Wolfe/Goldstein 三类可计算的一维准则。
本页的主要结论是定理 2.1（二次目标上的最优常数步长）与命题 4.1（回溯法有限步终止）。

!!! tip "前置与后续"
    前置：多元微积分中的梯度，以及[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)中的谱范数与条件数。
    后续：步长确定后的收敛速率见[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)，强凸性放宽后的情形见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)。

## 1. 迭代格式与下降方向

设 $f:\mathbb{R}^n\to\mathbb{R}$ 连续可微，考虑无约束问题 $\min_{\boldsymbol{x}}f(\boldsymbol{x})$；若极小点存在，记作 $\boldsymbol{x}^*$，并记 $f^*=f(\boldsymbol{x}^*)$。
迭代法的一般格式是 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k+\alpha_k\boldsymbol{d}^k$：方向 $\boldsymbol{d}^k$ 决定往哪走，步长 $\alpha_k$ 决定走多远。
把算法设计拆成这个格式之后，只剩两件事：挑一个下降方向，再挑合适的 $\alpha_k$。

!!! abstract "定义 1.1（下降方向与梯度下降法）"
    设 $\boldsymbol{x}^k$ 为当前迭代点，$f$ 在 $\boldsymbol{x}^k$ 处可微。
    若向量 $\boldsymbol{d}^k$ 满足 $\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k<0$，则称它是 $\boldsymbol{x}^k$ 处的**下降方向**（descent direction）；正数 $\alpha_k$ 称为**步长**（step size）。
    取 $\boldsymbol{d}^k=-\nabla f(\boldsymbol{x}^k)$ 得到的
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)$$
    
    称为**梯度下降法**（gradient descent, GD）。

记 $\varphi(\alpha)=f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)$，它的一阶展开是 $\varphi(\alpha)=f(\boldsymbol{x}^k)+\alpha\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k+o(\alpha)$（$\alpha\to0$）。
由 Cauchy–Schwarz 不等式，$\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k\ge-\|\nabla f(\boldsymbol{x}^k)\|_2\|\boldsymbol{d}^k\|_2$，等号当且仅当 $\boldsymbol{d}^k$ 与 $-\nabla f(\boldsymbol{x}^k)$ 同向时取到（$\nabla f(\boldsymbol{x}^k)=\boldsymbol{0}$ 时两边恒为零）。
因此，在 $\|\boldsymbol{d}^k\|_2$ 固定的所有方向中，负梯度让一阶下降量最大。

## 2. 二次模型与最优常数步长

对二次目标，步长取常数时，误差的收缩因子只由曲率决定；为了看清「步长与曲率匹配」的含义，先把一步写成局部二次模型的极小点。

在 $f(\boldsymbol{x}^k)$ 的一阶近似上加 $\|\boldsymbol{x}-\boldsymbol{x}^k\|_2^2$ 来惩罚离当前点太远，模型的最小点恰好还是 $\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)$：

$$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x}^k)+\nabla f(\boldsymbol{x}^k)^{\top}(\boldsymbol{x}-\boldsymbol{x}^k)+\frac{1}{2\alpha_k}\|\boldsymbol{x}-\boldsymbol{x}^k\|_2^2\right\}=\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k).$$

系数 $1/(2\alpha_k)$ 像信任半径的倒数：$\alpha_k$ 越小，模型越相信线性部分；$\alpha_k$ 越大，越愿意沿一个方向走远。
这只说明步长要与曲率匹配，下面的定理把「匹配」定成具体的最优值。

!!! abstract "定理 2.1（二次目标上的最优常数步长）"
    设 $Q\in\mathbb{R}^{n\times n}$ 对称正定，$f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^{\top}Q(\boldsymbol{x}-\boldsymbol{x}^*)$，从而 $\nabla f(\boldsymbol{x})=Q(\boldsymbol{x}-\boldsymbol{x}^*)$。
    记 $Q$ 的最大、最小特征值为 $\lambda_1\ge\lambda_n>0$，$\kappa=\lambda_1/\lambda_n$；$I$ 为 $n$ 阶单位矩阵，$\|A\|_2$ 为由向量 2 范数诱导的矩阵范数（谱范数）。
    若取常数步长
    
    $$\alpha_k\equiv\eta=\frac{2}{\lambda_1+\lambda_n},$$
    
    则对一切 $k\ge0$ 有
    
    $$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\le\left(\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2=\left(\frac{\kappa-1}{\kappa+1}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2,$$
    
    并且 $\eta$ 在所有正步长中使最坏情形收缩因子 $\|I-\eta Q\|_2$ 最小。

??? note "证明"
    **要证**：在步长 $\eta=2/(\lambda_1+\lambda_n)$ 下，误差满足 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\le\bigl(\frac{\kappa-1}{\kappa+1}\bigr)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$，其中 $\kappa=\lambda_1/\lambda_n$；且 $\eta$ 使 $\|I-\eta Q\|_2$ 在所有正步长中最小。
    
    **已知**：$Q$ 对称正定，特征值 $\lambda_1\ge\cdots\ge\lambda_n>0$；$f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^{\top}Q(\boldsymbol{x}-\boldsymbol{x}^*)$，故 $\nabla f(\boldsymbol{x})=Q(\boldsymbol{x}-\boldsymbol{x}^*)$；步长取 $\eta=2/(\lambda_1+\lambda_n)$；对称矩阵的谱范数等于其特征值绝对值的最大者。
    
    **第一步（把迭代改写成误差的线性递推）**：要讨论收敛，先把「离最优点多远」单独记成一个向量。
    记 $\boldsymbol{e}^k=\boldsymbol{x}^k-\boldsymbol{x}^*$，代入 $\nabla f(\boldsymbol{x}^k)=Q(\boldsymbol{x}^k-\boldsymbol{x}^*)$ 并在等式两边减去 $\boldsymbol{x}^*$：
    
    $$\boldsymbol{e}^{k+1}=\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=(I-\eta Q)(\boldsymbol{x}^k-\boldsymbol{x}^*)=(I-\eta Q)\boldsymbol{e}^k.$$
    
    **第二步（把收缩率化为 $\|I-\eta Q\|_2$ 的计算）**：递推一旦写成齐次形式，收敛因子就由 $I-\eta Q$ 的谱范数决定。
    $I-\eta Q$ 对称，故其谱范数等于特征值绝对值的最大者；又 $1-\eta\lambda_i$ 是 $\lambda_i$ 的仿射函数，其绝对值是凸函数，故最大者必在区间端点 $\lambda_1$ 或 $\lambda_n$ 处取到：
    
    $$\|I-\eta Q\|_2=\max_{1\le i\le n}|1-\eta\lambda_i|=\max\bigl\{|1-\eta\lambda_1|,\,|1-\eta\lambda_n|\bigr\}.$$
    
    **第三步（选 $\eta$ 使两个端点等值，并算出收缩因子）**：记 $h(\eta)=\max\{|1-\eta\lambda_1|,|1-\eta\lambda_n|\}$ 与 $\eta_*=\frac{2}{\lambda_1+\lambda_n}$。
    对 $0<\eta\le\eta_*$，有 $\eta\le1/\lambda_n$ 与 $|1-\eta\lambda_1|\le1-\eta\lambda_n$，故 $h=1-\eta\lambda_n$ 在此段递减；对 $\eta\ge\eta_*$，有 $|1-\eta\lambda_1|=\eta\lambda_1-1\ge|1-\eta\lambda_n|$，故 $h=\eta\lambda_1-1$ 在此段递增。
    因此 $h$ 在 $\eta_*$ 处取最小值，而 $\eta_*$ 正是方程 $1-\eta\lambda_1=-(1-\eta\lambda_n)$ 的解。
    代入得 $1-\eta\lambda_1=-\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}$ 与 $1-\eta\lambda_n=\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}$，于是
    
    $$\|I-\eta Q\|_2=\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}=\frac{\kappa-1}{\kappa+1}<1.$$
    
    **结论**：把第一步的递推展开 $k$ 次，得 $\|\boldsymbol{e}^k\|_2\le\|I-\eta Q\|_2^{k}\|\boldsymbol{e}^0\|_2$，再代入第三步的值，就得到 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\le\bigl(\frac{\kappa-1}{\kappa+1}\bigr)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$；第三步同时说明 $\eta$ 使收缩因子最小。$\square$

定理 2.1 的最坏情形收缩因子只由条件数 $\kappa$ 决定：各方向曲率越均匀（$\kappa$ 越接近 $1$）收缩越快；这也与[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)中「条件数放大右端误差」是同一个量。
但它要求预知 $\lambda_1,\lambda_n$，实际计算中得不到，这正是线搜索的动机。

## 3. 精确线搜索

实际中 $Q$ 未知，取不到 $\eta=2/(\lambda_1+\lambda_n)$；固定当前下降方向、只沿这条线找最好的步长，就把选步长化成一维问题。

!!! abstract "定义 3.1（精确线搜索）"
    若 $\alpha_k=\arg\min_{\alpha>0}\varphi(\alpha)$，则称该步长规则为**精确线搜索**（exact line search）。
    对定理 2.1 的正定二次目标，$\varphi$ 是 $\alpha$ 的二次函数，可直接解出；记 $\boldsymbol{g}^k=Q(\boldsymbol{x}^k-\boldsymbol{x}^*)=\nabla f(\boldsymbol{x}^k)$，则
    
    $$\alpha_k=\frac{\|\boldsymbol{g}^k\|_2^2}{(\boldsymbol{g}^k)^{\top}Q\boldsymbol{g}^k}.$$

在这个二次目标上，精确线搜索还给出函数值缺口按

$$f(\boldsymbol{x}^k)-f^*\le\left(\frac{\kappa-1}{\kappa+1}\right)^{2k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr)$$

下降的速率，推导归结为 Kantorovich 不等式 $\frac{\|\boldsymbol{y}\|_2^4}{(\boldsymbol{y}^{\top}Q\boldsymbol{y})(\boldsymbol{y}^{\top}Q^{-1}\boldsymbol{y})}\ge\frac{4\lambda_1\lambda_n}{(\lambda_1+\lambda_n)^2}$（对一切 $\boldsymbol{y}\ne\boldsymbol{0}$）。
但精确线搜索每步要解一维极小化，对一般 $f$ 代价过高，实用算法都改用非精确准则。

## 4. Armijo 准则与回溯法

精确线搜索要求解一维极小化；退一步只要求函数值「充分下降」，就得到可廉价检验的 Armijo 准则与回溯法。

!!! abstract "定义 4.1（Armijo 准则与回溯法）"
    设 $\boldsymbol{d}^k$ 是 $\boldsymbol{x}^k$ 处的下降方向，$c_1\in(0,1)$。
    若
    
    $$f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k,$$
    
    则称 $\alpha$ 满足 **Armijo 准则**（Armijo condition）。
    给定初值 $\hat\alpha>0$ 与 $\gamma\in(0,1)$，**回溯法**（backtracking）取 $\alpha_k=\gamma^{j_0}\hat\alpha$，其中 $j_0$ 是使上式成立的最小非负整数。

Armijo 准则的几何含义是：点 $(\alpha,\varphi(\alpha))$ 落在直线 $l(\alpha)=\varphi(0)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k$ 的下方。
由于 $\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k<0$，只要 $\alpha$ 充分小它就成立，故 $c_1$ 常取 $10^{-3}$ 这类小常数。
但 $\alpha=0$ 平凡满足，单靠它既可能让迭代点不动，也可能只保证函数值单调下降却不保证收敛；因此还需要限制步长不能太小。

!!! abstract "命题 4.1（回溯法有限步终止）"
    设 $\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k<0$，$c_1\in(0,1)$，$\gamma\in(0,1)$，$\hat\alpha>0$。
    则回溯法在有限步内输出满足 Armijo 准则的步长。

??? note "证明"
    **要证**：存在有限整数 $j\ge0$ 使 $\alpha=\gamma^j\hat\alpha$ 满足 Armijo 准则，从而最小下标 $j_0$ 存在。
    
    **已知**：$\boldsymbol{d}^k$ 是 $\boldsymbol{x}^k$ 处的下降方向，故 $\varphi'(0)=\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k<0$，其中 $\varphi(\alpha)=f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)$；$0<c_1<1$，$0<\gamma<1$，$\hat\alpha>0$；$\varphi$ 在 $0$ 处可微。
    
    **第一步（比较两条斜率）**：因 $c_1<1$ 且 $\varphi'(0)<0$，有 $\varphi'(0)<c_1\varphi'(0)$。
    直接计算：$c_1\varphi'(0)-\varphi'(0)=(c_1-1)\varphi'(0)>0$。
    
    **第二步（用极限定义把严格不等式翻译成充分小 $\alpha$ 时的函数不等式）**：取 $\varepsilon=(c_1-1)\varphi'(0)>0$，由
    
    $$\lim_{\alpha\to0^+}\frac{\varphi(\alpha)-\varphi(0)}{\alpha}=\varphi'(0)$$
    
    知存在 $\bar\alpha>0$，使一切 $0<\alpha<\bar\alpha$ 满足 $\frac{\varphi(\alpha)-\varphi(0)}{\alpha}\le\varphi'(0)+\varepsilon=c_1\varphi'(0)$，即 $\varphi(\alpha)\le\varphi(0)+c_1\alpha\varphi'(0)$，这正是 Armijo 准则。
    
    **第三步（在几何序列上取到足够小的 $\alpha$）**：因 $0<\gamma<1$，有 $\gamma^j\hat\alpha\to0$，故必有某个 $j$ 使 $\gamma^j\hat\alpha<\bar\alpha$，该 $j$ 已使 Armijo 准则成立。
    
    **结论**：满足 Armijo 准则的步长至少有一个，定义 4.1 中的最小下标 $j_0$ 存在且有限，回溯法在有限步内终止。$\square$

## 5. Wolfe 与 Goldstein 准则

Armijo 准则只管「下降得够不够」，不管「步长是不是已经太小」；给 $\varphi$ 的斜率也加一条不等式，就把步长夹在一个区间里。

!!! abstract "定义 5.1（Goldstein 准则与 Wolfe 准则）"
    设 $\boldsymbol{d}^k$ 是下降方向。若常数 $c\in(0,\frac12)$ 使
    
    $$f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c\alpha\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k,\qquad f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\ge f(\boldsymbol{x}^k)+(1-c)\alpha\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k,$$
    
    则称 $\alpha$ 满足 **Goldstein 准则**；若 $0<c_1<c_2<1$ 使
    
    $$f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k,\qquad \nabla f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)^{\top}\boldsymbol{d}^k\ge c_2\nabla f(\boldsymbol{x}^k)^{\top}\boldsymbol{d}^k,$$
    
    则称 $\alpha$ 满足 **Wolfe 准则**（Wolfe conditions）。

Wolfe 的第二式要求 $\varphi'(\alpha)=\nabla f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)^{\top}\boldsymbol{d}^k$ 不小于 $c_2\varphi'(0)$，从而排除过小的步长。
若 $\varphi$ 在 $\alpha^*>0$ 处取极小值，则 $\varphi'(\alpha^*)=0>c_2\varphi'(0)$，所以只要 $c_1$ 足够小，精确线搜索的极小点就满足 Wolfe 准则。
Goldstein 准则的第二式给出函数值的下界，从而约束步长不要过大；两式合起来把平均斜率 $\frac{\varphi(\alpha)-\varphi(0)}{\alpha}$ 夹在 $(1-c)\varphi'(0)$ 与 $c\varphi'(0)$ 之间。

## 例题

!!! example "例 1（函数值单调下降不保证收敛）"
    考虑一维问题 $\min_x f(x)=x^2$，取 $x^0=1$，单位下降方向取 $-\operatorname{sign}(x^k)$，故迭代为 $x^{k+1}=x^k-\alpha_k\operatorname{sign}(x^k)$。
    只要求 $f(x^{k+1})<f(x^k)$，取 $\alpha_k=3^{-(k+1)}$ 或 $\alpha_k=1+2\cdot3^{-(k+1)}$，验证函数值单调下降，并分别讨论收敛性。

??? note "解答"
    对第一种步长可归纳证明 $x^k=\frac12(1+3^{-k})$：$x^0=1$ 时成立，且若 $x^k=\frac12(1+3^{-k})$，则 $x^{k+1}=\frac12(1+3^{-k})-\frac{1}{3^{k+1}}=\frac12(1+3^{-(k+1)})$。
    故 $x^k$ 严格递减并趋于 $\frac12$，函数值严格递减；极限点 $x=\frac12$ 满足 $f(1/2)=1/4>0=f(0)$，不是极小点。
    
    对第二种步长同样归纳可得 $x^k=\frac{(-1)^k}{2}(1+3^{-k})$，于是 $|x^k|=\frac12(1+3^{-k})$ 单调趋于 $\frac12$，而符号每步翻转，故 $\{x^k\}$ 没有极限。
    两个序列的函数值都单调下降，却一个收敛到非极小点、一个振荡不收敛，可见「函数值下降」远不足以保证收敛。
    第二种步长对充分大的 $k$ 还违反 Armijo 准则：一维情形 $\varphi(\alpha)=(|x|-\alpha)^2$，Armijo 化为 $\alpha\le2(1-c_1)|x|$，而 $\alpha_k\to1$ 且 $2(1-c_1)|x^k|\to1-c_1<1$。

!!! example "例 2（二次函数上的固定步长）"
    设 $f(x,y)=x^2+10y^2$，初始点 $(x^0,y^0)=(10,1)$，步长取常数。
    求使最坏情形误差收缩因子最小的常数步长，并估计取 $\alpha=0.085$ 迭代 $15$ 次后的误差。

??? note "解答"
    $Q=\operatorname{diag}(2,20)$，$\lambda_1=20$，$\lambda_n=2$，$\kappa=10$。
    最优步长 $\eta=2/22=1/11\approx0.091$，收缩因子 $(\kappa-1)/(\kappa+1)=9/11\approx0.818$。
    取 $\alpha=0.085$ 时
    
    $$I-\alpha Q=\operatorname{diag}(0.83,\,-0.70),\qquad \|I-\alpha Q\|_2=0.83,$$
    
    故 $\|\boldsymbol{x}^{15}-\boldsymbol{x}^*\|_2\le0.83^{15}\sqrt{101}\approx0.061\times10.05\approx0.61$。
    分坐标看：$y$ 方向每步乘 $-0.70$，$15$ 步后只剩 $1\times0.70^{15}\approx4.7\times10^{-3}$ 且符号交替；$x$ 方向每步只乘 $0.83$，残差仍有 $10\times0.83^{15}\approx0.61$。
    快方向早已收敛、慢方向主导误差，正是定理 2.1 中 $(\kappa-1)/(\kappa+1)$ 的含义。

## 习题

1. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}Q\boldsymbol{x}$，$Q=\operatorname{diag}(1,9)$，$\boldsymbol{x}^0=(1,1)^{\top}$，取 $\eta=2/(\lambda_1+\lambda_n)$。写出 $\boldsymbol{x}^k$，并验证定理 2.1 的界取等号。
2. 对 $f(x)=x^2$ 的固定步长梯度法，求使 $\{x^k\}$ 收敛的 $\alpha$ 的取值范围，并解释 $\alpha=\frac12$、$\alpha=1$、$\alpha=2$ 三种情形。
3. 对 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}Q\boldsymbol{x}$（$Q$ 对称正定）推导定义 3.1 中精确线搜索的步长公式，并说明它与定理 2.1 的常数步长 $\eta=2/(\lambda_1+\lambda_n)$ 何时相等。

??? note "习题答案"
    **1.** $Q$ 的特征值为 $9$ 与 $1$，故 $\eta=2/10=0.2$，$I-\eta Q=\operatorname{diag}(0.8,-0.8)$，谱范数为 $0.8=(9-1)/(9+1)$。
    于是 $\boldsymbol{x}^k=(0.8^k,(-0.8)^k)^{\top}$，$\|\boldsymbol{x}^k\|_2=0.8^k\sqrt2$，与定理 2.1 的界 $\bigl(\frac{9-1}{9+1}\bigr)^k\sqrt2$ 相等。
    
    **2.** $\nabla f(x)=2x$，故 $x^{k+1}=(1-2\alpha)x^k$，收敛当且仅当 $|1-2\alpha|<1$，即 $0<\alpha<1$。
    $\alpha=\frac12$ 时因子为 $0$，一步到 $0$；$\alpha=1$ 时因子为 $-1$，$x^k=(-1)^kx^0$ 振荡而不收敛；$\alpha=2$ 时因子为 $-3$，$|x^k|=3^k|x^0|$ 发散。
    
    **3.** 记 $\boldsymbol{g}=\nabla f(\boldsymbol{x}^k)=Q\boldsymbol{x}^k$，则 $\varphi(\alpha)=\frac12(\boldsymbol{x}^k-\alpha\boldsymbol{g})^{\top}Q(\boldsymbol{x}^k-\alpha\boldsymbol{g})$ 是 $\alpha$ 的二次函数，$\varphi'(\alpha)=\alpha\,\boldsymbol{g}^{\top}Q\boldsymbol{g}-\|\boldsymbol{g}\|_2^2$，令其为零得 $\alpha=\|\boldsymbol{g}\|_2^2/(\boldsymbol{g}^{\top}Q\boldsymbol{g})$。
    由 $\lambda_n\le(\boldsymbol{g}^{\top}Q\boldsymbol{g})/\|\boldsymbol{g}\|_2^2\le\lambda_1$ 知 $\alpha\in[1/\lambda_1,1/\lambda_n]$；而 $\eta=2/(\lambda_1+\lambda_n)$ 也落在该区间内，且当 $\lambda_1>\lambda_n$ 时严格位于内部。
    当 $\lambda_1>\lambda_n$ 时，取 $\boldsymbol{g}$ 为 $\lambda_1$ 或 $\lambda_n$ 的特征向量，精确线搜索给出区间端点，不等于 $\eta$；所以两条规则对一切 $\boldsymbol{g}$ 给出同一个值当且仅当 $\lambda_1=\lambda_n$，即 $Q=cI$，此时两者都等于 $1/c$。

## 相关页面

- 概览：[梯度下降法](gradient-descent.md)
- 同组：[光滑与强凸假设下的收敛率](gradient-descent-convergence.md)、[结构性条件与非凸收敛](gradient-descent-nonconvex.md)
- 栏目索引：[最优化](index.md)
- 前置：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[凸函数](convex-functions.md)
- 后续：[梯度类方法与加速](gradient-accelerated.md)、[牛顿法](newton.md)
- 对照：[古典迭代法](../numerical-linear-algebra/classical-iteration.md)
