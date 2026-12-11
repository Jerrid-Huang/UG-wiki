# 光滑与强凸假设下的收敛率

上一页只解决了「一步走多远」，这一页回答「走 $k$ 步之后离最优值还有多远」。收敛率由 $f$ 的曲率完全控制：曲率的上界决定一步能压低多少函数值，曲率的下界决定梯度为零时离最优点多近。本页在 $L$-光滑与 $m$-强凸两条假设下，依次给出凸情形的 $O(1/k)$ 与强凸情形的 $Q$-线性收敛。

!!! tip "前置与后续"
    前置：[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)中的迭代格式、二次目标上的最优常数步长 $\eta=2/(\lambda_1+\lambda_n)$ 与 Armijo 回溯法，以及[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)中的谱范数。后续：把强凸性换成 PŁ 条件与规则性条件见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)；把 $O(1/k)$ 加速到 $O(1/k^2)$ 见[梯度类方法与加速](gradient-accelerated.md)。三页的总入口是栏目概览[梯度下降法](gradient-descent.md)。

## 1. $L$-光滑与 $m$-强凸

分析收敛率之前，必须先把「曲率有界」写成可操作的不等式。上界写成梯度的利普希茨条件，下界写成函数被一根二次函数从下方顶住。

!!! abstract "定义 1.1（$L$-光滑）"
    若存在 $L>0$ 使对一切 $\boldsymbol{x},\boldsymbol{y}$ 有 $\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$，则称 $f$ 是**梯度 $L$-利普希茨连续**的，简称 **$L$-光滑**（$L$-smooth）。对二阶可微的 $f$，它等价于 $\nabla^2f(\boldsymbol{x})\preceq LI$。

!!! abstract "定义 1.2（$m$-强凸）"
    若存在 $m>0$ 使对一切 $\boldsymbol{x},\boldsymbol{y}$ 有
    
    $$f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{m}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2,$$
    
    则称 $f$ 是 **$m$-强凸**（$m$-strongly convex）的；对二阶可微的 $f$，它等价于 $\nabla^2f(\boldsymbol{x})\succeq mI$。两者合起来就是 $mI\preceq\nabla^2f(\boldsymbol{x})\preceq LI$，此时条件数记作 $\kappa=L/m$。

两个定义各有用途：强凸性给出梯度范数的下界估计（梯度为零就意味着到了最优点附近），光滑性给出二次上界（一步能把函数值压下去多少）。把两条合起来，才能得到强凸情形的固定收缩比。

## 2. 二次上界

$L$-光滑说的不是「$f$ 是二次函数」，而是「$f$ 在每一点都被一个二次函数压住」。这条单侧估计是全篇所有下降量计算的来源。

!!! abstract "引理 2.1（二次上界）"
    设 $f$ 在 $\mathbb{R}^n$ 上可微且 $L$-光滑，则对一切 $\boldsymbol{x},\boldsymbol{y}$ 有
    
    $$f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2.$$

??? note "证明"
    **要证**：对一切 $\boldsymbol{x},\boldsymbol{y}$ 有 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$。
    
    **已知**：$f$ 在 $\mathbb{R}^n$ 上可微且 $L$-光滑，即对一切 $\boldsymbol{u},\boldsymbol{v}$ 有 $\|\nabla f(\boldsymbol{u})-\nabla f(\boldsymbol{v})\|_2\le L\|\boldsymbol{u}-\boldsymbol{v}\|_2$（定义 1.1）。
    
    **第一步：把一阶 Taylor 余项写成梯度沿线段积分。** 差 $f(\boldsymbol{y})-f(\boldsymbol{x})-\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})$ 无法直接估计，但积分化之后「余项有多大」就变成「梯度差有多大」。沿线段 $\boldsymbol{z}(t)=\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x})$（$t\in[0,1]$）用微积分基本定理：
    
    $$f(\boldsymbol{y})-f(\boldsymbol{x})-\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})=\int_0^1\bigl(\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\bigr)^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})\,\mathrm{d}t.$$
    
    **第二步：对每个 $t$ 用 Cauchy 不等式与 $L$-光滑压住被积函数。** 被积函数中只有梯度差依赖 $t$，故可逐点估计；由 $\|\boldsymbol{z}(t)-\boldsymbol{x}\|_2=t\|\boldsymbol{y}-\boldsymbol{x}\|_2$ 得
    
    $$\bigl(\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\bigr)^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})\le\|\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\|_2\|\boldsymbol{y}-\boldsymbol{x}\|_2\le Lt\|\boldsymbol{y}-\boldsymbol{x}\|_2^2.$$
    
    **第三步：对 $t$ 积分。** 上一步的界与 $t$ 成正比，而 $\int_0^1t\,\mathrm{d}t=\frac12$，于是
    
    $$\int_0^1\bigl(\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\bigr)^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})\,\mathrm{d}t\le\int_0^1Lt\|\boldsymbol{y}-\boldsymbol{x}\|_2^2\,\mathrm{d}t=\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2.$$
    
    **结论**：把第一步的等式代入第三步的界并移项，就得到二次上界 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$。$\square$

## 3. 凸情形：$O(1/k)$

!!! abstract "定理 3.1（凸且 $L$-光滑：目标值 $O(1/k)$）"
    设 $f$ 凸且 $L$-光滑，$f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$ 在 $\boldsymbol{x}^*$ 处取到，步长取常数 $0<\alpha<1/L$。则
    
    $$f(\boldsymbol{x}^k)-f^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k\alpha}\quad\left(\text{取 }\alpha=\frac1L\text{ 时为 }\frac{L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k}\right).$$

??? note "证明"
    **要证**：步长取常数 $0<\alpha<1/L$ 时 $f(\boldsymbol{x}^k)-f^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k\alpha}$。
    
    **已知**：$f$ 凸且 $L$-光滑，$f^*$ 在 $\boldsymbol{x}^*$ 处取到；步长取常数 $0<\alpha<1/L$，即 $\boldsymbol{x}^i=\boldsymbol{x}^{i-1}-\alpha\nabla f(\boldsymbol{x}^{i-1})$；引理 2.1（二次上界）；凸性的一阶刻画 $f(\boldsymbol{x})\le f^*+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{x}-\boldsymbol{x}^*)$。
    
    **第一步：用引理 2.1 得到每步的固定下降量。** 二次上界在 $\boldsymbol{y}=\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})$ 处给出「走一步能压低多少函数值」；代入并用 $\alpha<1/L$ 得 $1-\frac{L\alpha}{2}>\frac12$：
    
    $$f\bigl(\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})\bigr)\le f(\boldsymbol{x})-\alpha\left(1-\frac{L\alpha}{2}\right)\|\nabla f(\boldsymbol{x})\|_2^2\le f(\boldsymbol{x})-\frac{\alpha}{2}\|\nabla f(\boldsymbol{x})\|_2^2.$$
    
    **第二步：用凸性把线性项换成函数值，并把余式配成「距离平方之差」。** 记 $\tilde{\boldsymbol{x}}=\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})$，由 $\|\tilde{\boldsymbol{x}}-\boldsymbol{x}^*\|_2^2=\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2-2\alpha\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{x}-\boldsymbol{x}^*)+\alpha^2\|\nabla f(\boldsymbol{x})\|_2^2$ 移项得
    
    $$\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{x}-\boldsymbol{x}^*)-\frac{\alpha}{2}\|\nabla f(\boldsymbol{x})\|_2^2=\frac{1}{2\alpha}\bigl(\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2-\|\tilde{\boldsymbol{x}}-\boldsymbol{x}^*\|_2^2\bigr),$$
    
    把凸性 $f(\boldsymbol{x})\le f^*+\nabla f(\boldsymbol{x})^{\mathsf T}(\boldsymbol{x}-\boldsymbol{x}^*)$ 代入第一步右端的 $f(\boldsymbol{x})$，再用上式的恒等式，就得到
    
    $$f(\tilde{\boldsymbol{x}})-f^*\le\frac{1}{2\alpha}\bigl(\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2-\|\tilde{\boldsymbol{x}}-\boldsymbol{x}^*\|_2^2\bigr).$$
    
    **第三步：望远镜求和。** 把 $\boldsymbol{x}=\boldsymbol{x}^{i-1}$、$\tilde{\boldsymbol{x}}=\boldsymbol{x}^i$ 代入并对 $i=1,\dots,k$ 求和，相邻项相消，再丢掉非正的 $-\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2$：
    
    $$\sum_{i=1}^{k}\bigl(f(\boldsymbol{x}^i)-f^*\bigr)\le\frac{1}{2\alpha}\bigl(\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\bigr)\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2\alpha}.$$
    
    **第四步：用「最小值不超过平均值」收尾。** 第一步已给出函数值单调不增，故 $f(\boldsymbol{x}^k)$ 是 $f(\boldsymbol{x}^0),\dots,f(\boldsymbol{x}^k)$ 中的最小者，从而 $f(\boldsymbol{x}^k)-f^*\le\frac1k\sum_{i=1}^k\bigl(f(\boldsymbol{x}^i)-f^*\bigr)$，代入第三步的界。
    
    **结论**：$f(\boldsymbol{x}^k)-f^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k\alpha}$，即函数值缺口以 $O(1/k)$ 速率消失；取 $\alpha=1/L$ 得 $\frac{L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k}$。$\square$

定理 3.1 的假设里并没有 $m>0$，代价是速率退化为次线性：要把缺口压到 $\varepsilon$，大致需要 $O(1/\varepsilon)$ 步，而强凸情形只需要 $O(\log(1/\varepsilon))$ 步。

## 4. 强凸情形：$Q$-线性收敛

!!! abstract "定理 4.1（强凸且 $L$-光滑：$Q$-线性收敛）"
    设 $f$ 是 $m$-强凸且 $L$-光滑的，$f^*$ 在 $\boldsymbol{x}^*$ 处取到，步长取常数 $0<\alpha<\frac{2}{m+L}$。则
    
    $$\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le c^k\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2,\qquad c=1-\frac{2\alpha mL}{m+L}\in(0,1);$$
    
    误差以固定比例收缩称为 **$Q$-线性收敛**（$Q$ 取自 quotient，即用相邻误差之比刻画）；特别地取 $\alpha=\frac{2}{m+L}$ 时 $c=\left(\frac{\kappa-1}{\kappa+1}\right)^2$，其中 $\kappa=L/m$。

??? note "证明"
    **要证**：$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le c\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2$，其中 $c=1-\frac{2\alpha mL}{m+L}\in(0,1)$。
    
    **已知**：$f$ 是 $m$-强凸（定义 1.2）且 $L$-光滑（定义 1.1），等价地 $mI\preceq\nabla^2f\preceq LI$；$f^*$ 在 $\boldsymbol{x}^*$ 处取到，故 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$；步长 $0<\alpha<\frac{2}{m+L}$；引理 2.1（二次上界）。
    
    **第一步：造辅助函数 $g(\boldsymbol{x})=f(\boldsymbol{x})-\frac{m}{2}\|\boldsymbol{x}\|_2^2$。** 强凸性保证 $g$ 凸（$\nabla^2g=\nabla^2f-mI\succeq0$），光滑性保证 $g$ 是 $(L-m)$-光滑的（$\nabla^2g\preceq(L-m)I$）。对 $g$ 用余强制性，是为了把 $m$ 与 $L$ 这两条单侧估计合成一条双向的联合不等式——只用强凸或只用光滑都凑不出 $c$ 里的 $\frac{2mL}{m+L}$ 这一因子，这是本证明的技巧所在。
    
    **第二步：对凸的 $(L-m)$-光滑 $g$ 证明余强制性。** 要证的正是 $(\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y}))^{\mathsf T}(\boldsymbol{x}-\boldsymbol{y})\ge\frac{1}{L-m}\|\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y})\|_2^2$。令 $\psi(\boldsymbol{z})=g(\boldsymbol{z})-\nabla g(\boldsymbol{y})^{\mathsf T}\boldsymbol{z}$，它凸且 $(L-m)$-光滑，并在 $\boldsymbol{z}=\boldsymbol{y}$ 处取最小值；把引理 2.1 用于 $\psi$ 在 $\boldsymbol{x}$ 处的下降步 $\boldsymbol{x}-\frac{1}{L-m}\nabla\psi(\boldsymbol{x})$：
    
    $$\psi\Bigl(\boldsymbol{x}-\frac{1}{L-m}\nabla\psi(\boldsymbol{x})\Bigr)\le\psi(\boldsymbol{x})-\frac{1}{2(L-m)}\|\nabla\psi(\boldsymbol{x})\|_2^2,$$
    
    再用 $\psi(\boldsymbol{y})\le\psi(\cdot)$ 得 $\frac{1}{2(L-m)}\|\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y})\|_2^2\le g(\boldsymbol{x})-g(\boldsymbol{y})-\nabla g(\boldsymbol{y})^{\mathsf T}(\boldsymbol{x}-\boldsymbol{y})$；把 $\boldsymbol{x},\boldsymbol{y}$ 互换后再相加，就得到余强制性。
    
    **第三步：把余强制性整理成 $f$ 的联合不等式。** 记 $\boldsymbol{s}=\boldsymbol{x}-\boldsymbol{y}$、$\boldsymbol{a}=\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})$，则 $\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y})=\boldsymbol{a}-m\boldsymbol{s}$，第二步即 $(L-m)\bigl(\boldsymbol{a}^{\mathsf T}\boldsymbol{s}-m\|\boldsymbol{s}\|_2^2\bigr)\ge\|\boldsymbol{a}\|_2^2-2m\boldsymbol{a}^{\mathsf T}\boldsymbol{s}+m^2\|\boldsymbol{s}\|_2^2$；把含 $\boldsymbol{a}^{\mathsf T}\boldsymbol{s}$ 的项归并到左边得 $(L+m)\boldsymbol{a}^{\mathsf T}\boldsymbol{s}\ge\|\boldsymbol{a}\|_2^2+mL\|\boldsymbol{s}\|_2^2$，两边除以 $m+L$：
    
    $$(\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y}))^{\mathsf T}(\boldsymbol{x}-\boldsymbol{y})\ge\frac{mL}{m+L}\|\boldsymbol{x}-\boldsymbol{y}\|_2^2+\frac{1}{m+L}\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2^2.$$
    
    **第四步：取 $\boldsymbol{x}=\boldsymbol{x}^k$、$\boldsymbol{y}=\boldsymbol{x}^*$，展开一步迭代。** 由 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 得 $\boldsymbol{a}=\nabla f(\boldsymbol{x}^k)$；记 $\boldsymbol{s}=\boldsymbol{x}^k-\boldsymbol{x}^*$，则 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=\boldsymbol{s}-\alpha\boldsymbol{a}$，展开平方并用第三步的下界：
    
    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{2\alpha mL}{m+L}\right)\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2+\alpha\left(\alpha-\frac{2}{m+L}\right)\|\nabla f(\boldsymbol{x}^k)\|_2^2\le c\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2.$$
    
    **结论**：因 $\alpha(\alpha-\frac{2}{m+L})\le0$，末项可丢；又 $c>0$ 等价于 $\alpha<\frac{m+L}{2mL}$，而 $\frac{2}{m+L}\le\frac{m+L}{2mL}$ 由 $(m+L)^2\ge4mL$ 给出，故 $c\in(0,1)$，递推得所证的 $Q$-线性收敛。取 $\alpha=\frac{2}{m+L}$ 时 $c=\left(\frac{\kappa-1}{\kappa+1}\right)^2$，$\kappa=L/m$。$\square$

## 5. 条件数决定速率

取 $\alpha=\frac{2}{m+L}$ 时的收缩因子与[上一页](gradient-descent-stepsize.md)定理 2.1 在二次目标上得到的最优常数完全一致：两者都是 $\left(\frac{\kappa-1}{\kappa+1}\right)^2$。可见条件数 $\kappa=L/m$ 是强凸光滑问题收敛速度的唯一决定因素：$\kappa$ 接近 $1$ 时十几步就到机器精度，$\kappa=10^4$ 时收缩因子约为 $0.9996$，需要约三万步才能把误差降两个数量级。

两条速率也可以按精度换算：凸情形要 $f(\boldsymbol{x}^k)-f^*\le\varepsilon$ 需 $k\ge\frac{L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2\varepsilon}$ 步，强凸情形只需 $k\ge\frac{\ln\bigl((f(\boldsymbol{x}^0)-f^*)/\varepsilon\bigr)}{\mu/(2L)}$ 量级的步数，对 $\varepsilon$ 是**对数**依赖。这个差别正是「强凸性值钱」的地方，也是下一页要设法用更弱的条件换回来的东西。

实际计算还有两个障碍：$L$ 与 $m$ 一般未知，$L$ 可以用[回溯线搜索](gradient-descent-stepsize.md)边迭代边估，而 $m$ 没有可靠的廉价估计，强凸常数取小只会让理论步长偏小、收敛变慢。若问题根本不强凸（逻辑回归、过参数化回归），定理 4.1 就失效，只能退回到第 3 节的 $O(1/k)$，或者改用下一页的 PŁ 条件。

## 例题

!!! example "例 1（定理 4.1 的界可以取等）"
    设 $f(x,y)=x^2+4y^2$，初始点 $\boldsymbol{x}^0=(1,1)^{\mathsf T}$，步长取 $\alpha=\frac{2}{m+L}$。求 $m,L,\kappa$ 与收缩因子，算出 $\boldsymbol{x}^1$ 并检验定理 4.1 的界。

??? note "解答"
    $\nabla^2f=\operatorname{diag}(2,8)$，故 $m=2$、$L=8$、$\kappa=4$，步长 $\alpha=2/10=0.2$，收缩因子 $c=\left(\frac{4-1}{4+1}\right)^2=\frac{9}{25}=0.36$。
    
    $$\boldsymbol{x}^1=\boldsymbol{x}^0-0.2\,(2x^0,8y^0)^{\mathsf T}=(1,1)^{\mathsf T}-0.2(2,8)^{\mathsf T}=(0.6,-0.6)^{\mathsf T}.$$
    
    于是 $\|\boldsymbol{x}^1\|_2^2=0.36+0.36=0.72=c\|\boldsymbol{x}^0\|_2^2=c\cdot2$，定理 4.1 的界在这一步上恰好取等号。原因是 $1-\alpha\lambda$ 在 $\lambda=2$ 与 $\lambda=8$ 处分别等于 $0.6$ 与 $-0.6$，两个方向的收缩率绝对值相同，而初值在这两个方向上分量都不为零。

!!! example "例 2（正则化把 $m=0$ 变成 $m=\lambda$）"
    取 $A=(1,2)$（$1\times2$ 矩阵），$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}\|_2^2$。说明 $f$ 不强凸；再对 $g(\boldsymbol{x})=f(\boldsymbol{x})+\frac{\lambda}{2}\|\boldsymbol{x}\|_2^2$ 取 $\lambda=1$，求 $m,L,\kappa$ 与定理 4.1 的步长、收缩因子，并从 $\boldsymbol{x}^0=(1,1)^{\mathsf T}$ 走一步。

??? note "解答"
    $\nabla^2f=A^{\mathsf T}A=\begin{pmatrix}1&2\\2&4\end{pmatrix}$ 的行列式为 $0$、迹为 $5$，特征值是 $0$ 与 $5$，故 $m=0$、$L=5$：$f$ 只满足 $0$-强凸，定理 4.1 里的 $\kappa=L/m$ 无从谈起。
    
    $g$ 的 Hessian 是 $A^{\mathsf T}A+I=\begin{pmatrix}2&2\\2&5\end{pmatrix}$，迹为 $7$、行列式为 $6$，特征值为 $1$ 与 $6$，故 $m=1$、$L=6$、$\kappa=6$，步长 $\alpha=\frac{2}{7}$，收缩因子 $c=\left(\frac{5}{7}\right)^2=\frac{25}{49}$。从 $(1,1)^{\mathsf T}$ 出发，$\nabla g(\boldsymbol{x}^0)=\begin{pmatrix}2&2\\2&5\end{pmatrix}(1,1)^{\mathsf T}=(4,7)^{\mathsf T}$，
    
    $$\boldsymbol{x}^1=(1,1)^{\mathsf T}-\frac{2}{7}(4,7)^{\mathsf T}=\left(-\frac17,-1\right)^{\mathsf T},\qquad \|\boldsymbol{x}^1\|_2^2=\frac{1}{49}+1=\frac{50}{49}=\frac{25}{49}\cdot2,$$
    
    界同样取等。可见「加正则项」不只是为了改善问题的条件数，它还真的把不强凸的问题变成了强凸问题，从而把 $O(1/k)$ 换成线性收敛。

## 习题

1. 设 $f$ 是 $L$-光滑的，证明 $f\bigl(\boldsymbol{x}^0-\frac1L\nabla f(\boldsymbol{x}^0)\bigr)\le f(\boldsymbol{x}^0)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^0)\|_2^2$。
2. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\mathsf T}Q\boldsymbol{x}+\boldsymbol{b}^{\mathsf T}\boldsymbol{x}$，$Q=\begin{pmatrix}3&1\\1&3\end{pmatrix}$。求 $m$、$L$、$\kappa$，并分别给出 $\alpha=\frac{2}{m+L}$ 与 $\alpha=\frac1L$ 时的收缩因子 $c$。
3. 设 $f$ 凸且 $L$-光滑，$\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2=1$，$L=1$，步长取 $1/L$。用定理 3.1 估计把 $f(\boldsymbol{x}^k)-f^*$ 压到 $10^{-4}$ 所需的步数。

??? note "习题答案"
    **1.** 在引理 2.1 中取 $\boldsymbol{y}=\boldsymbol{x}^0-\frac1L\nabla f(\boldsymbol{x}^0)$，右端为 $f(\boldsymbol{x}^0)-\frac1L\|\nabla f(\boldsymbol{x}^0)\|_2^2+\frac{L}{2L^2}\|\nabla f(\boldsymbol{x}^0)\|_2^2=f(\boldsymbol{x}^0)-\frac{1}{2L}\|\nabla f(\boldsymbol{x}^0)\|_2^2$。
    
    **2.** $Q$ 的特征值是 $2$ 与 $4$，故 $m=2$、$L=4$、$\kappa=2$。取 $\alpha=\frac{2}{m+L}=\frac13$ 时 $c=\left(\frac{\kappa-1}{\kappa+1}\right)^2=\frac19$；取 $\alpha=\frac1L=\frac14$ 时 $c=1-\frac{2\alpha mL}{m+L}=1-\frac{2\cdot\frac14\cdot2\cdot4}{6}=1-\frac46=\frac13$。步长取到最优时速率快三倍。
    
    **3.** 取 $\alpha=1/L=1$，定理 3.1 给出 $f(\boldsymbol{x}^k)-f^*\le\frac{1}{2k}$，要它不超过 $10^{-4}$ 需 $k\ge5000$。这只是充分条件：具体问题的实际步数可能少得多，但 $O(1/\varepsilon)$ 的量级无法靠调步长改善——要更好的量级必须利用强凸性（定理 4.1）或加速（见[梯度类方法与加速](gradient-accelerated.md)）。

## 相关页面

- 概览：[梯度下降法](gradient-descent.md)
- 同组：[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)、[结构性条件与非凸收敛](gradient-descent-nonconvex.md)
- 栏目索引：[最优化](index.md)
- 前置：[凸函数](convex-functions.md)、[向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)
- 后续：[梯度类方法与加速](gradient-accelerated.md)（Nesterov 加速与非光滑）、[随机优化算法](sgd.md)（把 $L$-光滑用在随机梯度上）
- 对照：[牛顿法](newton.md)（二次收敛，用 Hessian 取代 $L$）
