# 梯度下降法

最朴素的极小化策略是“沿着下坡走”：每步取负梯度作方向，再决定沿着它走多远。本页先给出迭代格式与二次模型视角，再讨论步长的三种取法（固定步长、精确线搜索、Armijo 与 Goldstein/Wolfe 型非精确线搜索），在 $L$-光滑与 $m$-强凸假设下给出收敛率，最后用 PŁ 条件与规则性条件替换强凸性，并说明非凸问题只能保证下降到稳定点。

!!! tip "前置与后续"
    前置：多元微积分中的梯度与 Hessian，以及[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)中的谱范数与条件数。后续阅读：[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)中的 Newton 法（二阶收敛，可与本页的一阶方法对照）；[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)是第 4 节 PŁ 条件的标准实例。

## 1. 梯度下降与二次模型

设 $f:\mathbb{R}^n\to\mathbb{R}$ 连续可微，考虑无约束问题 $\min_{\boldsymbol{x}}f(\boldsymbol{x})$。迭代法的一般格式为 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k+\alpha_k\boldsymbol{d}^k$：方向决定往哪走，步长决定走多远。

!!! abstract "定义 1.1（下降方向与梯度下降法）"
    设 $\boldsymbol{x}^k$ 为当前迭代点。若向量 $\boldsymbol{d}^k$ 满足 $\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k<0$，则称它是 $\boldsymbol{x}^k$ 处的**下降方向**（descent direction）；正数 $\alpha_k$ 称为**步长**（step size）。取 $\boldsymbol{d}^k=-\nabla f(\boldsymbol{x}^k)$ 得到的
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)$$
    
    称为**梯度下降法**（gradient descent, GD）。

记 $\varphi(\alpha)=f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)$，其展开为 $\varphi(\alpha)=f(\boldsymbol{x}^k)+\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k+O(\alpha^2\|\boldsymbol{d}^k\|^2)$；由 Cauchy 不等式，在 $\|\boldsymbol{d}^k\|$ 固定时 $-\nabla f(\boldsymbol{x}^k)$ 使 $\varphi$ 下降最快。另一种等价看法是把每步看成求解一个局部二次模型，其解仍是同一个点：

$$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{x}}\left\{f(\boldsymbol{x}^k)+\nabla f(\boldsymbol{x}^k)^{\mathsf T}(\boldsymbol{x}-\boldsymbol{x}^k)+\frac{1}{2\alpha_k}\|\boldsymbol{x}-\boldsymbol{x}^k\|_2^2\right\}=\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k).$$

系数 $1/(2\alpha_k)$ 像“信任半径”的倒数：$\alpha_k$ 越小越相信线性模型，越大越相信二次修正，这已经预示步长必须与曲率匹配。

!!! abstract "定理 1.1（二次目标上的最优常数步长）"
    设 $Q\in\mathbb{R}^{n\times n}$ 对称正定，$f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^{\mathsf T}Q(\boldsymbol{x}-\boldsymbol{x}^*)$，从而 $\nabla f(\boldsymbol{x})=Q(\boldsymbol{x}-\boldsymbol{x}^*)$；记 $Q$ 的最大、最小特征值为 $\lambda_1\ge\lambda_n>0$。若取常数步长
    
    $$\alpha_k\equiv\eta=\frac{2}{\lambda_1+\lambda_n},$$
    
    则
    
    $$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\le\left(\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2=\left(\frac{\kappa-1}{\kappa+1}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2,\qquad \kappa=\frac{\lambda_1}{\lambda_n}.$$

??? note "证明"
    **要证**：在 $\eta=2/(\lambda_1+\lambda_n)$ 下误差的 $2$ 范数按 $(\lambda_1-\lambda_n)/(\lambda_1+\lambda_n)$ 等比收缩。
    
    把 $\nabla f(\boldsymbol{x}^k)=Q(\boldsymbol{x}^k-\boldsymbol{x}^*)$ 代入迭代格式并减去 $\boldsymbol{x}^*$，得
    
    $$\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=(I-\eta Q)(\boldsymbol{x}^k-\boldsymbol{x}^*).$$
    
    $I-\eta Q$ 对称，故其谱范数等于特征值绝对值的最大者；又 $1-\eta\lambda_i$ 关于 $\lambda_i$ 单调，最大值必在端点取到：
    
    $$\|I-\eta Q\|_2=\max_{1\le i\le n}|1-\eta\lambda_i|=\max\bigl\{|1-\eta\lambda_1|,\,|1-\eta\lambda_n|\bigr\}.$$
    
    取 $\eta=2/(\lambda_1+\lambda_n)$ 使两个端点相等：$1-\eta\lambda_1=-\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}$，$1-\eta\lambda_n=\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}$，于是 $\|I-\eta Q\|_2=\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}$。逐次代入即得结论。$\square$

定理 1.1 说明收敛只由条件数 $\kappa$ 决定：各方向曲率越均匀（$\kappa$ 越接近 $1$）收敛越快，这与[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)中“条件数放大右端误差”是同一个量。但它要求预知 $\lambda_1,\lambda_n$，实际计算中得不到，这正是线搜索的动机。

## 2. 线搜索准则

线搜索把“选步长”化为一维问题：固定下降方向 $\boldsymbol{d}^k$，令 $\varphi(\alpha)=f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)$，要求 $\varphi$ 充分下降，而寻找步长的计算量又不能太大。

!!! abstract "定义 2.1（精确线搜索）"
    若 $\alpha_k=\arg\min_{\alpha>0}\varphi(\alpha)$，则称该步长规则为**精确线搜索**（exact line search）。对定理 1.1 的正定二次目标，$\varphi$ 是 $\alpha$ 的二次函数，可直接解出，记 $\boldsymbol{g}^k=Q(\boldsymbol{x}^k-\boldsymbol{x}^*)=\nabla f(\boldsymbol{x}^k)$，则
    
    $$\alpha_k=\frac{\|\boldsymbol{g}^k\|_2^2}{(\boldsymbol{g}^k)^{\mathsf T}Q\boldsymbol{g}^k}.$$

!!! abstract "命题 2.1（二次目标上精确线搜索的速率）"
    设 $Q$ 对称正定，$f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^{\mathsf T}Q(\boldsymbol{x}-\boldsymbol{x}^*)$，$\lambda_1\ge\lambda_n>0$ 为 $Q$ 的特征值。若每步取精确线搜索，则
    
    $$f(\boldsymbol{x}^k)-f(\boldsymbol{x}^*)\le\left(\frac{\lambda_1-\lambda_n}{\lambda_1+\lambda_n}\right)^{2k}\bigl(f(\boldsymbol{x}^0)-f(\boldsymbol{x}^*)\bigr)=\left(\frac{\kappa-1}{\kappa+1}\right)^{2k}\bigl(f(\boldsymbol{x}^0)-f(\boldsymbol{x}^*)\bigr).$$

这个收敛因子与定理 1.1 完全相同（推导归结为 Kantorovich 不等式 $\frac{\|\boldsymbol{y}\|^4}{(\boldsymbol{y}^{\mathsf T}Q\boldsymbol{y})(\boldsymbol{y}^{\mathsf T}Q^{-1}\boldsymbol{y})}\ge\frac{4\lambda_1\lambda_n}{(\lambda_1+\lambda_n)^2}$），但精确线搜索每步要解一维极小化，对一般 $f$ 代价过高，实用算法都改用下面这类非精确准则。

!!! abstract "定义 2.2（Armijo 准则与回溯法）"
    设 $\boldsymbol{d}^k$ 是 $\boldsymbol{x}^k$ 处的下降方向，$c_1\in(0,1)$。若
    
    $$f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,$$
    
    则称 $\alpha$ 满足 **Armijo 准则**（Armijo condition）。给定初值 $\hat\alpha>0$ 与 $\gamma\in(0,1)$，**回溯法**（backtracking）取 $\alpha_k=\gamma^{j_0}\hat\alpha$，其中 $j_0$ 是使上式成立的最小非负整数。

Armijo 准则的几何含义是点 $(\alpha,\varphi(\alpha))$ 落在直线 $l(\alpha)=\varphi(0)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k$ 的下方；由于 $\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k<0$，只要 $\alpha$ 充分小它就成立，故 $c_1$ 常取 $10^{-3}$ 这类小常数。但 $\alpha=0$ 平凡满足，单靠它既可能让迭代点不动，也可能只保证函数值单调下降却不收敛（见例 1），因此还需要限制步长不能太小：

!!! abstract "定义 2.3（Goldstein 准则与 Wolfe 准则）"
    设 $\boldsymbol{d}^k$ 是下降方向。若常数 $c\in(0,\frac12)$ 使
    
    $$f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,\qquad f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\ge f(\boldsymbol{x}^k)+(1-c)\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,$$
    
    则称 $\alpha$ 满足 **Goldstein 准则**；若 $0<c_1<c_2<1$ 使
    
    $$f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)\le f(\boldsymbol{x}^k)+c_1\alpha\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,\qquad \nabla f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)^{\mathsf T}\boldsymbol{d}^k\ge c_2\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k,$$
    
    则称 $\alpha$ 满足 **Wolfe 准则**（Wolfe conditions）。

Wolfe 的第二式要求 $\varphi'(\alpha)=\nabla f(\boldsymbol{x}^k+\alpha\boldsymbol{d}^k)^{\mathsf T}\boldsymbol{d}^k$ 不小于 $c_2\varphi'(0)$，从而排除过小的步长；而 $\varphi$ 的极小点满足 $\varphi'(\alpha^*)=0>c_2\varphi'(0)$，所以只要 $c_1$ 足够小，Wolfe 准则通常包含精确线搜索的解。

!!! abstract "命题 2.2（回溯法有限步终止）"
    设 $\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k<0$，$c_1\in(0,1)$，$\gamma\in(0,1)$，$\hat\alpha>0$。则回溯法在有限步内输出满足 Armijo 准则的步长。

??? note "证明"
    **要证**：存在有限整数 $j\ge0$ 使 $\alpha=\gamma^j\hat\alpha$ 满足 Armijo 准则，从而 $j_0$ 有意义。
    
    由 $\varphi$ 在 $0$ 处可微且 $\boldsymbol{d}^k$ 是下降方向，$\varphi'(0)=\nabla f(\boldsymbol{x}^k)^{\mathsf T}\boldsymbol{d}^k<0$。又 $0<c_1<1$，故 $c_1\varphi'(0)$ 严格大于 $\varphi'(0)$：
    
    $$\lim_{\alpha\to0^+}\frac{\varphi(\alpha)-\varphi(0)}{\alpha}=\varphi'(0)<c_1\varphi'(0).$$
    
    按极限定义，存在 $\bar\alpha>0$ 使一切 $0<\alpha<\bar\alpha$ 满足 $\frac{\varphi(\alpha)-\varphi(0)}{\alpha}\le c_1\varphi'(0)$，即 $\varphi(\alpha)\le\varphi(0)+c_1\alpha\varphi'(0)$，这正是 Armijo 准则。取 $j$ 使 $\gamma^j\hat\alpha<\bar\alpha$ 即可。$\square$

讲义还证明了回溯步长的正下界：若 $f$ 为 $L$-光滑且取 $c_1=\frac12$，则 $\alpha_k\ge\alpha_{\min}=\min\{\hat\alpha,\gamma/L\}$，于是回溯法与固定步长同阶地满足 $O(1/k)$，也顺带给出了 $L$ 的估计（回溯法本身就可以当作 $L$ 的一个探测手段）。

## 3. $L$-光滑与 $m$-强凸下的收敛率

收敛率由 $f$ 的曲率控制：曲率的上界决定“一步能把函数值压低多少”，曲率的下界决定“梯度为零意味着离最优点多近”。

!!! abstract "定义 3.1（L-光滑）"
    若存在 $L>0$ 使对一切 $\boldsymbol{x},\boldsymbol{y}$ 有 $\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$，则称 $f$ 是**梯度 $L$-利普希茨连续**的，简称 **$L$-光滑**（$L$-smooth）。对二阶可微的 $f$，它等价于 $\nabla^2f(\boldsymbol{x})\preceq LI$。

!!! abstract "定义 3.2（m-强凸）"
    若存在 $m>0$ 使对一切 $\boldsymbol{x},\boldsymbol{y}$ 有
    
    $$f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{m}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2,$$
    
    则称 $f$ 是 **$m$-强凸**（$m$-strongly convex）的；对二阶可微的 $f$，它等价于 $\nabla^2f(\boldsymbol{x})\succeq mI$。两者合起来就是 $mI\preceq\nabla^2f(\boldsymbol{x})\preceq LI$，此时条件数 $\kappa=L/m$。

!!! abstract "引理 3.1（二次上界）"
    设 $f$ 在 $\mathbb{R}^n$ 上可微且 $L$-光滑，则对一切 $\boldsymbol{x},\boldsymbol{y}$ 有
    
    $$f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2.$$

??? note "证明"
    **要证**：对一切 $\boldsymbol{x},\boldsymbol{y}$，一阶 Taylor 展开的余项不超过 $\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|^2$。
    
    沿线段 $\boldsymbol{z}(t)=\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x})$ 用微积分基本定理把余项写成积分：
    
    $$f(\boldsymbol{y})-f(\boldsymbol{x})-\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})=\int_0^1\bigl(\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\bigr)^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})\,\mathrm{d}t.$$
    
    对右端用 Cauchy 不等式，再用 $L$-光滑与 $\|\boldsymbol{z}(t)-\boldsymbol{x}\|_2=t\|\boldsymbol{y}-\boldsymbol{x}\|_2$：
    
    $$\int_0^1\bigl(\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\bigr)^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})\,\mathrm{d}t\le\int_0^1Lt\|\boldsymbol{y}-\boldsymbol{x}\|_2^2\,\mathrm{d}t=\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2.$$
    
    移项即得二次上界。$\square$

!!! abstract "定理 3.1（凸且 L-光滑：目标值 O(1/k)）"
    设 $f$ 凸且 $L$-光滑，$f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$ 在 $\boldsymbol{x}^*$ 处取到，步长取常数 $0<\alpha<1/L$。则
    
    $$f(\boldsymbol{x}^k)-f^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k\alpha}\quad\left(\text{取 }\alpha=\frac1L\text{ 时为 }\frac{L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k}\right).$$

??? note "证明"
    **要证**：$f(\boldsymbol{x}^k)-f^*\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|^2/(2k\alpha)$。
    
    由引理 3.1 取 $\boldsymbol{y}=\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})$，并用 $0<\alpha<1/L$ 得到 $1-\frac{L\alpha}{2}>\frac12$：
    
    $$f\bigl(\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})\bigr)\le f(\boldsymbol{x})-\alpha\left(1-\frac{L\alpha}{2}\right)\|\nabla f(\boldsymbol{x})\|_2^2\le f(\boldsymbol{x})-\frac{\alpha}{2}\|\nabla f(\boldsymbol{x})\|_2^2.$$
    
    记 $\tilde{\boldsymbol{x}}=\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})$。由 $f$ 的凸性有 $f(\boldsymbol{x})\le f^*+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{x}-\boldsymbol{x}^*)$，把它代入上式并展开 $\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{x}-\boldsymbol{x}^*)-\frac{\alpha}{2}\|\nabla f(\boldsymbol{x})\|^2$：
    
    $$f(\tilde{\boldsymbol{x}})\le f^*+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{x}-\boldsymbol{x}^*)-\frac{\alpha}{2}\|\nabla f(\boldsymbol{x})\|_2^2=f^*+\frac{1}{2\alpha}\bigl(\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2-\|\tilde{\boldsymbol{x}}-\boldsymbol{x}^*\|_2^2\bigr).$$
    
    把 $\boldsymbol{x}=\boldsymbol{x}^{i-1}$、$\tilde{\boldsymbol{x}}=\boldsymbol{x}^i$ 代入并对 $i=1,\dots,k$ 求和，右端望远镜相消：
    
    $$\sum_{i=1}^{k}\bigl(f(\boldsymbol{x}^i)-f^*\bigr)\le\frac{1}{2\alpha}\bigl(\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\bigr)\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2\alpha}.$$
    
    每步函数值都下降，故 $f(\boldsymbol{x}^k)$ 不小于平均值 $f^*+\frac1k\sum_{i=1}^k(f(\boldsymbol{x}^i)-f^*)$ 中的最小值，即 $f(\boldsymbol{x}^k)-f^*\le\frac1k\sum_{i=1}^k(f(\boldsymbol{x}^i)-f^*)$，代入上式即得结论。$\square$

!!! abstract "定理 3.2（强凸且 L-光滑：Q-线性收敛）"
    设 $f$ 是 $m$-强凸且 $L$-光滑的，$f^*$ 在 $\boldsymbol{x}^*$ 处取到，步长取常数 $0<\alpha<\frac{2}{m+L}$。则
    
    $$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le c^k\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2,\qquad c=1-\frac{2\alpha mL}{m+L}\in(0,1);$$
    
    误差以固定比例收缩称为 **Q-线性收敛**（$Q$ 取自 quotient，即用相邻误差之比刻画）；特别地取 $\alpha=\frac{2}{m+L}$ 时 $c=\left(\frac{\kappa-1}{\kappa+1}\right)^2$，其中 $\kappa=L/m$。

??? note "证明"
    **要证**：误差平方按 $c=1-\frac{2\alpha mL}{m+L}$ 等比收缩，且 $c\in(0,1)$。
    
    先给出 $m$-强凸与 $L$-光滑的联合不等式。记 $g(\boldsymbol{x})=f(\boldsymbol{x})-\frac{m}{2}\|\boldsymbol{x}\|^2$，它由 $f$ 的 $m$-强凸性而凸、由 $f$ 的 $L$-光滑性而 $(L-m)$-光滑；凸的 $(L-m)$-光滑函数满足余强制性 $(\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y}))^{\mathsf T}(\boldsymbol{x}-\boldsymbol{y})\ge\frac{1}{L-m}\|\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y})\|_2^2$（在 $g(\boldsymbol{z})-\nabla g(\boldsymbol{x})^{\mathsf T}\boldsymbol{z}$ 的最小点处用引理 3.1 即得）。代入 $\nabla g(\boldsymbol{x})=\nabla f(\boldsymbol{x})-m\boldsymbol{x}$ 并整理，得
    
    $$(\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y}))^{\mathsf T}(\boldsymbol{x}-\boldsymbol{y})\ge\frac{mL}{m+L}\|\boldsymbol{x}-\boldsymbol{y}\|_2^2+\frac{1}{m+L}\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2^2.$$
    
    展开迭代格式，注意 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$，把上式以 $\boldsymbol{x}=\boldsymbol{x}^k$、$\boldsymbol{y}=\boldsymbol{x}^*$ 代入：
    
    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{2\alpha mL}{m+L}\right)\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2+\alpha\left(\alpha-\frac{2}{m+L}\right)\|\nabla f(\boldsymbol{x}^k)\|_2^2\le c\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2,$$
    
    最后一步用 $0<\alpha<2/(m+L)$ 丢掉非正项。又 $c\in(0,1)$ 等价于 $\alpha<\frac{m+L}{2mL}$，而 $\frac{2}{m+L}\le\frac{m+L}{2mL}$ 由 $(m+L)^2\ge4mL$ 给出，故收缩因子确实落在 $(0,1)$ 中，递推即得结论。$\square$

取 $\alpha=\frac{2}{m+L}$ 时的收缩因子与定理 1.1 在二次目标上得到的最优常数完全一致：两者都是 $\left(\frac{\kappa-1}{\kappa+1}\right)^2$，可见条件数 $\kappa=L/m$ 是强凸光滑问题收敛速度的唯一决定因素。

## 4. 局部结构性条件

强凸性要求全局的曲率下界，逻辑回归、过参数化回归这类常见问题都不满足（前者的 Hessian 在 $\|\boldsymbol{x}\|\to\infty$ 时趋于 $0$，只能说成 $0$-强凸）。讲义用三条更弱的结构条件替代它：局部强凸性、规则性条件与 PŁ 条件，三者都不要求 $f$ 凸。局部强凸的版本是：若 $mI\preceq\nabla^2f(\boldsymbol{x})\preceq LI$ 只在 $B_0=\{\boldsymbol{x}:\|\boldsymbol{x}-\boldsymbol{x}^*\|_2\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2\}$ 上成立，则由误差单调收缩可知迭代点不会离开 $B_0$，定理 3.2 的速率仍然成立。

!!! abstract "定义 4.1（PŁ 条件）"
    设 $f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$ 可达。若存在 $\mu>0$ 使对一切 $\boldsymbol{x}$ 有
    
    $$\|\nabla f(\boldsymbol{x})\|_2^2\ge2\mu\bigl(f(\boldsymbol{x})-f^*\bigr),$$
    
    则称 $f$ 满足 **Polyak–Łojasiewicz 条件**（PŁ 条件），$\mu$ 称为 PŁ 常数。它蕴含：梯度为零的点必是全局极小点，且所有局部极小点同值。

!!! abstract "定义 4.2（规则性条件）"
    设 $\boldsymbol{x}^*$ 是极小点。若存在 $\mu>0$ 使对一切 $\boldsymbol{x}\in\mathbb{R}^n$ 有
    
    $$\langle\nabla f(\boldsymbol{x}),\boldsymbol{x}-\boldsymbol{x}^*\rangle\ge\frac{\mu}{2}\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2+\frac{1}{2L}\|\nabla f(\boldsymbol{x})\|_2^2,$$
    
    则称 $f$ 满足**规则性条件**（regularity condition）。它是定理 3.2 证明中那个联合不等式的弱化形式：只保留步长 $\alpha_k\equiv1/L$ 恰好要用到的部分，且不要求 $f$ 凸。

!!! abstract "定理 4.1（PŁ 条件下的函数值线性收敛）"
    设 $f$ 满足 PŁ 条件且 $L$-光滑，步长 $\alpha_k\equiv1/L$。则
    
    $$f(\boldsymbol{x}^k)-f^*\le\left(1-\frac{\mu}{L}\right)^{k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr).$$

??? note "证明"
    **要证**：每步把 $f(\boldsymbol{x}^k)-f^*$ 至少乘上 $1-\mu/L$。
    
    引理 3.1 取 $\boldsymbol{y}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$，而 $\boldsymbol{x}^{k+1}$ 正是这个点，故
    
    $$f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)-\frac{1}{L}\|\nabla f(\boldsymbol{x}^k)\|_2^2+\frac{L}{2}\cdot\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2=f(\boldsymbol{x}^k)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^k)\|_2^2.$$
    
    代入 PŁ 条件 $\|\nabla f(\boldsymbol{x}^k)\|^2\ge2\mu\bigl(f(\boldsymbol{x}^k)-f^*\bigr)$：
    
    $$f(\boldsymbol{x}^{k+1})-f^*\le\bigl(f(\boldsymbol{x}^k)-f^*\bigr)-\frac{\mu}{L}\bigl(f(\boldsymbol{x}^k)-f^*\bigr)=\left(1-\frac{\mu}{L}\right)\bigl(f(\boldsymbol{x}^k)-f^*\bigr).$$
    
    逐次代入即得结论；当 $\mu<L$ 时右端严格收缩，故 $f(\boldsymbol{x}^k)\to f^*$。$\square$

!!! abstract "定理 4.2（规则性条件下的迭代点线性收敛）"
    设 $f$ 满足定义 4.2 的规则性条件，步长 $\alpha_k\equiv1/L$。则
    
    $$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{\mu}{L}\right)^{k}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2.$$

??? note "证明"
    **要证**：每步把 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|^2$ 至少乘上 $1-\mu/L$。
    
    按迭代格式展开，注意 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$：
    
    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2=\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\frac{2}{L}\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^k-\boldsymbol{x}^*\rangle+\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2.$$
    
    把规则性条件 $\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^k-\boldsymbol{x}^*\rangle\ge\frac{\mu}{2}\|\boldsymbol{x}^k-\boldsymbol{x}^*\|^2+\frac{1}{2L}\|\nabla f(\boldsymbol{x}^k)\|^2$ 代入交叉项：
    
    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\frac{\mu}{L}\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2+\frac{1}{L^2}\|\nabla f(\boldsymbol{x}^k)\|_2^2,$$
    
    后两项相消，剩下 $\left(1-\frac{\mu}{L}\right)\|\boldsymbol{x}^k-\boldsymbol{x}^*\|^2$，递推即得结论。$\square$

作为 PŁ 条件最常用的实例，考虑样本数少于特征数的过参数化线性回归：此时 Hessian $A^{\mathsf T}A$ 秩亏，问题不可能是强凸的，却仍然线性收敛。

!!! abstract "定理 4.3（过参数化线性回归：f* = 0 与 PŁ 条件）"
    设 $A\in\mathbb{R}^{m\times n}$ 行满秩且 $m<n$，$\boldsymbol{y}\in\mathbb{R}^m$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2$。则 $f^*=0$，$f$ 是 $\lambda_{\max}(AA^{\mathsf T})$-光滑的且满足 PŁ 条件，$\mu=\lambda_{\min}(AA^{\mathsf T})$；取 $\alpha_k\equiv1/\lambda_{\max}(AA^{\mathsf T})$ 时
    
    $$f(\boldsymbol{x}^k)-f^*\le\left(1-\frac{\lambda_{\min}(AA^{\mathsf T})}{\lambda_{\max}(AA^{\mathsf T})}\right)^{k}\bigl(f(\boldsymbol{x}^0)-f^*\bigr).$$

??? note "推导"
    **目标**：把 $\|\nabla f(\boldsymbol{x})\|^2$ 与 $f(\boldsymbol{x})$ 联系起来定出 PŁ 常数，并核对 $f^*=0$。
    
    $A$ 行满秩意味着 $A$ 满射，故存在 $\boldsymbol{x}$ 使 $A\boldsymbol{x}=\boldsymbol{y}$，即 $f^*=0$ 可达。又
    
    $$\nabla f(\boldsymbol{x})=A^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y}),\qquad \|\nabla f(\boldsymbol{x})\|_2^2=(A\boldsymbol{x}-\boldsymbol{y})^{\mathsf T}A A^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y}).$$
    
    $AA^{\mathsf T}$ 是 $m$ 阶对称正定矩阵，对上式用 Rayleigh 商的下界，并代入 $\|A\boldsymbol{x}-\boldsymbol{y}\|^2=2f(\boldsymbol{x})$：
    
    $$\|\nabla f(\boldsymbol{x})\|_2^2\ge\lambda_{\min}(AA^{\mathsf T})\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2=2\lambda_{\min}(AA^{\mathsf T})f(\boldsymbol{x})=2\lambda_{\min}(AA^{\mathsf T})\bigl(f(\boldsymbol{x})-f^*\bigr).$$
    
    **结论**：PŁ 条件成立且 $\mu=\lambda_{\min}(AA^{\mathsf T})$；又 $\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|\le\|A^{\mathsf T}A\|\,\|\boldsymbol{x}-\boldsymbol{y}\|=\lambda_{\max}(AA^{\mathsf T})\|\boldsymbol{x}-\boldsymbol{y}\|$，代入定理 4.1 即得上述线性收敛。$\square$

这个结论对 $\{\boldsymbol{a}_i\}$ 的要求很温和，对 $\{\boldsymbol{y}_i\}$ 则毫无要求。若初始点 $\boldsymbol{x}^0\in\operatorname{range}(A^{\mathsf T})$，由于 $\nabla f(\boldsymbol{x})=A^{\mathsf T}(A\boldsymbol{x}-\boldsymbol{y})$ 恒在 $\operatorname{range}(A^{\mathsf T})$ 中，整个迭代都停留在该子空间里；而 $\min\|\boldsymbol{x}\|_2^2$ 满足 $A\boldsymbol{x}=\boldsymbol{y}$ 的 KKT 条件恰为 $A\boldsymbol{x}=\boldsymbol{y}$ 与 $\boldsymbol{x}=A^{\mathsf T}\boldsymbol{\nu}$，故迭代收敛到零误差时必是最小范数解。这就是梯度法的**隐式正则**（implicit regularization）：不加任何正则项，它也自动挑出范数最小的解。

## 5. 非凸问题：下降到稳定点

低秩矩阵补全、盲反卷积、字典学习与深度网络的损失都可能非凸，优化路径上散布着局部极小与鞍点，一般没有算法能高效求得全局最优。可以期望的保证依次减弱：收敛到稳定点（$\nabla f=\boldsymbol{0}$）、收敛到局部极小、在合适初值下局部收敛到全局极小。

!!! abstract "定理 5.1（非凸 L-光滑：趋于稳定点）"
    设 $f$ 是 $L$-光滑的且下方有界，$f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$，步长 $\alpha_k\equiv1/L$。则
    
    $$\lim_{k\to\infty}\|\nabla f(\boldsymbol{x}^k)\|_2=0,\qquad\min_{0\le k\le T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le\frac{2L\bigl(f(\boldsymbol{x}^0)-f^*\bigr)}{T+1}.$$

??? note "证明"
    **要证**：梯度的平方和收敛，从而通项趋于 $0$，并给出前 $T$ 步中梯度最小的上界。
    
    对任意 $\boldsymbol{x}$，当 $\alpha\le1/L$ 时 $q_{\boldsymbol{x}}(\boldsymbol{y})=f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{1}{2\alpha}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$ 由引理 3.1 是 $f$ 的上界函数，而 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac1L\nabla f(\boldsymbol{x}^k)$ 恰是 $q_{\boldsymbol{x}^k}$ 的最小点，于是
    
    $$f(\boldsymbol{x}^{k+1})\le q_{\boldsymbol{x}^k}(\boldsymbol{x}^{k+1})=f(\boldsymbol{x}^k)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^k)\|_2^2.$$
    
    把上式对 $k=0,1,\dots,T$ 相加，左端望远镜相消，再用 $f(\boldsymbol{x}^{T+1})\ge f^*$：
    
    $$\frac{1}{2L}\sum_{k=0}^{T}\|\nabla f(\boldsymbol{x}^k)\|_2^2\le f(\boldsymbol{x}^0)-f(\boldsymbol{x}^{T+1})\le f(\boldsymbol{x}^0)-f^*.$$
    
    令 $T\to\infty$ 知级数收敛，故 $\|\nabla f(\boldsymbol{x}^k)\|^2\to0$；又最小值不超过平均值，两边除以 $T+1$ 即得第二个结论，故找到 $\varepsilon$-稳定点只需 $O(1/\varepsilon^2)$ 步。$\square$

要注意定理 5.1 只保证轨迹中出现近似稳定点，并不保证迭代序列本身收敛。鞍点处 $\nabla f=\boldsymbol{0}$，若初值恰是鞍点则梯度法停在原地；但随机初始化几乎不会遇到这种情形：

!!! abstract "命题 5.1（随机初始化几乎不会停在鞍点）"
    设 $\boldsymbol{u}_1,\boldsymbol{u}_2$ 是标准正交向量，$A=\boldsymbol{u}_1\boldsymbol{u}_1^{\mathsf T}-\boldsymbol{u}_2\boldsymbol{u}_2^{\mathsf T}$，$f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\mathsf T}A\boldsymbol{x}$。则 $\boldsymbol{0}$ 是 $f$ 的鞍点；若 $\boldsymbol{x}^0\sim N(\boldsymbol{0},I)$，步长 $\alpha_k\equiv\eta\in(0,1)$，则以概率 $1$ 有 $\|\boldsymbol{x}^k\|_2\to\infty$。

??? note "证明"
    **要证**：把 $\boldsymbol{x}^k=(I-\eta A)^k\boldsymbol{x}^0$ 写开，说明它在 $\boldsymbol{u}_2$ 方向的分量按 $(1+\eta)^k$ 放大。
    
    记 $I_\perp=I-\boldsymbol{u}_1\boldsymbol{u}_1^{\mathsf T}-\boldsymbol{u}_2\boldsymbol{u}_2^{\mathsf T}$。$A$ 在 $\boldsymbol{u}_1$、$\boldsymbol{u}_2$ 方向的特征值为 $1$ 与 $-1$，在 $I_\perp$ 取值的子空间上为 $0$，故 $\nabla f(\boldsymbol{0})=\boldsymbol{0}$ 而 $\boldsymbol{0}$ 附近既有上升方向又有下降方向，是鞍点。直接验证
    
    $$I-\eta A=I_\perp+(1-\eta)\boldsymbol{u}_1\boldsymbol{u}_1^{\mathsf T}+(1+\eta)\boldsymbol{u}_2\boldsymbol{u}_2^{\mathsf T},\quad (I-\eta A)^k=I_\perp+(1-\eta)^k\boldsymbol{u}_1\boldsymbol{u}_1^{\mathsf T}+(1+\eta)^k\boldsymbol{u}_2\boldsymbol{u}_2^{\mathsf T},$$
    
    于是
    
    $$\boldsymbol{x}^k=I_\perp\boldsymbol{x}^0+(1-\eta)^k(\boldsymbol{u}_1^{\mathsf T}\boldsymbol{x}^0)\,\boldsymbol{u}_1+(1+\eta)^k(\boldsymbol{u}_2^{\mathsf T}\boldsymbol{x}^0)\,\boldsymbol{u}_2.$$
    
    **结论**：$N(\boldsymbol{0},I)$ 给每个超平面零概率，故 $\boldsymbol{u}_2^{\mathsf T}\boldsymbol{x}^0\ne0$ 以概率 $1$ 成立，此时最后一项按 $(1+\eta)^k$ 增长，$\|\boldsymbol{x}^k\|\to\infty$；即随机初始化的梯度下降几乎不会被困在鞍点。$\square$

## 例题

!!! example "例 1（函数值单调下降不保证收敛）"
    考虑一维问题 $\min_x f(x)=x^2$，取 $x^0=1$，下降方向只有 $\pm1$，故迭代为 $x^{k+1}=x^k-\alpha_k\operatorname{sign}(x^k)$，并只要求 $f(x^{k+1})<f(x^k)$。取 $\alpha_k=3^{-(k+1)}$ 或 $\alpha_k=1+2\cdot3^{-(k+1)}$，分别讨论其收敛性。

??? note "解答"
    对第一种步长可归纳证明 $x^k=\frac12(1+3^{-k})$：$x^0=1$ 时成立，且若 $x^k=\frac12(1+3^{-k})$，则 $x^{k+1}=\frac12(1+3^{-k})-\frac{1}{3^{k+1}}=\frac12(1+3^{-(k+1)})$。故 $x^k\to\frac12$，而 $f(1/2)=1/4>0=f(0)$：极限点不是极小点。
    
    对第二种步长同样归纳可得 $x^k=\frac{(-1)^k}{2}(1+3^{-k})$，于是 $|x^k|=\frac12(1+3^{-k})$ 单调趋于 $\frac12$，而符号每步翻转，故 $\{x^k\}$ 没有极限。
    
    两个序列的函数值都单调下降，却分别收敛到非极小点与振荡发散，可见“函数值下降”远不足以保证收敛。第二种步长对充分大的 $k$ 还违反 Armijo 准则：一维情形 $\varphi(\alpha)=(|x|-\alpha)^2$，Armijo 化为 $\alpha\le2(1-c_1)|x|$，而 $\alpha_k\to1$ 且 $2(1-c_1)|x^k|\to1-c_1<1$。

!!! example "例 2（二次函数上的固定步长）"
    设 $f(x,y)=x^2+10y^2$，初始点 $(x^0,y^0)=(10,1)$，步长取常数。求使误差单调收缩的最优步长，并估计取 $\alpha=0.085$ 迭代 15 次后的误差。

??? note "解答"
    $Q=\operatorname{diag}(2,20)$，$\lambda_1=20$，$\lambda_n=2$，$\kappa=10$。最优步长 $\eta=2/22=1/11\approx0.091$，收敛因子 $(\kappa-1)/(\kappa+1)=9/11\approx0.818$。取 $\alpha=0.085$ 时
    
    $$I-\alpha Q=\operatorname{diag}(0.83,\,-0.70),\qquad \|I-\alpha Q\|_2=0.83,$$
    
    故 $\|\boldsymbol{x}^{15}-\boldsymbol{x}^*\|_2\le0.83^{15}\sqrt{101}\approx0.061\times10.05\approx0.61$。分坐标看：$y$ 方向每步乘 $-0.70$，$15$ 步后只剩 $1\times0.70^{15}\approx4.7\times10^{-3}$ 且符号交替；$x$ 方向每步只乘 $0.83$，残差仍有 $10\times0.83^{15}\approx0.61$。快方向早已收敛、慢方向主导误差，正是定理 1.1 中 $(\kappa-1)/(\kappa+1)$ 的含义。

!!! example "例 3（隐式正则：一步给出最小范数解）"
    设 $A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix}$，$\boldsymbol{y}=(1,1)^{\mathsf T}$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}-\boldsymbol{y}\|_2^2$，取 $\boldsymbol{x}^0=\boldsymbol{0}$ 与 $\alpha=1/\lambda_{\max}(AA^{\mathsf T})$。求 $\boldsymbol{x}^1$，并说明它的范数在全部最优点中最小。

??? note "解答"
    $AA^{\mathsf T}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ 的特征值为 $1$ 与 $3$，故 $\alpha=1/3$，
    
    $$\boldsymbol{x}^1=\boldsymbol{x}^0-\frac13 A^{\mathsf T}(A\boldsymbol{x}^0-\boldsymbol{y})=\frac13 A^{\mathsf T}\boldsymbol{y}=\left(\frac13,\frac13,\frac23\right)^{\mathsf T}.$$
    
    此时 $A\boldsymbol{x}^1=(1,1)^{\mathsf T}=\boldsymbol{y}$，$f(\boldsymbol{x}^1)=0$ 已取到最优，第二步不再移动。又 $\operatorname{rank}(A)=2<3$，解不唯一，最小 $2$ 范数解的 KKT 条件是 $A\boldsymbol{x}=\boldsymbol{y}$ 与 $\boldsymbol{x}=A^{\mathsf T}\boldsymbol{\nu}$，取 $\boldsymbol{\nu}=(\frac13,\frac13)$ 即得 $\boldsymbol{x}^1$，故 $\|\boldsymbol{x}^1\|_2=\sqrt6/3$ 在全部解中最小。这正是定理 4.3 之后的隐式正则现象：从 $\boldsymbol{x}^0=\boldsymbol{0}$（属于 $\operatorname{range}(A^{\mathsf T})$）出发，梯度下降自动选出最小范数解。

## 习题

1. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\mathsf T}Q\boldsymbol{x}$，$Q=\operatorname{diag}(1,9)$，$\boldsymbol{x}^0=(1,1)^{\mathsf T}$，取 $\eta=2/(\lambda_1+\lambda_n)$。写出 $\boldsymbol{x}^k$，并验证定理 1.1 的界取等号。
2. 设 $f$ 是 $L$-光滑的，证明 $f\bigl(\boldsymbol{x}^0-\frac1L\nabla f(\boldsymbol{x}^0)\bigr)\le f(\boldsymbol{x}^0)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^0)\|_2^2$。
3. 对 $f(x)=x^2$ 的固定步长梯度法，求使 $\{x^k\}$ 收敛的 $\alpha$ 的取值范围，并解释 $\alpha=\frac12$、$\alpha=1$、$\alpha=2$ 三种情形。
4. 举例说明 PŁ 条件不能保证极小点唯一。

??? note "习题答案"
    **1.** $\lambda_1=9$，$\lambda_n=1$，$\eta=0.2$，$I-\eta Q=\operatorname{diag}(0.8,-0.8)$，谱范数 $0.8=(9-1)/(9+1)$，故 $\boldsymbol{x}^k=(0.8^k,(-0.8)^k)^{\mathsf T}$，$\|\boldsymbol{x}^k\|_2=0.8^k\sqrt2$，与定理 1.1 的界相等。
    
    **2.** 在引理 3.1 中取 $\boldsymbol{y}=\boldsymbol{x}^0-\frac1L\nabla f(\boldsymbol{x}^0)$，右端为 $f(\boldsymbol{x}^0)-\frac1L\|\nabla f(\boldsymbol{x}^0)\|^2+\frac{L}{2L^2}\|\nabla f(\boldsymbol{x}^0)\|^2=f(\boldsymbol{x}^0)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^0)\|^2$。
    
    **3.** $\nabla f=2x$，故 $x^{k+1}=(1-2\alpha)x^k$，收敛当且仅当 $|1-2\alpha|<1$，即 $0<\alpha<1$。$\alpha=\frac12$ 时因子为 $0$，一步到 $0$；$\alpha=1$ 时因子为 $-1$，$x^k=(-1)^kx^0$ 振荡而不收敛；$\alpha=2$ 时因子为 $-3$，$|x^k|=3^k|x^0|$ 发散。
    
    **4.** 取 $A=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}$，$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}\|_2^2$。则 $\|\nabla f(\boldsymbol{x})\|^2=\|A^{\mathsf T}A\boldsymbol{x}\|^2\ge\lambda_{\min}(AA^{\mathsf T})\|A\boldsymbol{x}\|^2=2f(\boldsymbol{x})$，即 PŁ 条件对 $\mu=1$ 成立；但极小点集是 $\ker A=\{(0,0,t)\}$，并非单点。

## 相关页面

- 栏目索引：[最优化](index.md)
- 前置：[凸函数](convex-functions.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 后续：[梯度类方法与加速](gradient-accelerated.md)
- 对照：[非线性方程求根](../math/numerical-analysis/nonlinear-equations.md)、[古典迭代法](../math/numerical-linear-algebra/classical-iteration.md)
- 应用：[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)
- 相关：[特征值问题的数值方法](../math/numerical-linear-algebra/eigenvalue.md)

## 教材出处

教材：*优化理论基础*（陈景润，中国科学技术大学，2025 年秋季讲义），第 5 讲「无约束问题的梯度法」，PDF p.1–55。
