# 光滑与强凸假设下的收敛率

上一页[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)只解决了「一步走多远」，这一页回答「走 $k$ 步之后离最优值还有多远」。收敛率由 $f$ 的曲率控制：曲率的上界决定一步能压低多少函数值，曲率的下界决定梯度为零时离最优点多近。本页在 $L$-光滑与 $m$-强凸两条假设下，依次给出凸情形的 $\mathcal{O}(1/k)$ 与强凸情形的 $Q$-线性收敛。

!!! tip "前置与后续"
    前置：[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)中的迭代格式与常数步长，以及[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)中的谱范数与条件数。
    后续：把强凸性换成更弱的结构条件见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)，把 $\mathcal{O}(1/k)$ 加速到 $\mathcal{O}(1/k^2)$ 见[梯度类方法与加速](gradient-accelerated.md)。三页的总入口是[梯度下降法](gradient-descent.md)。

## 1. 曲率的两条单侧界

以下设 $f:\mathbb{R}^n\to\mathbb{R}$ 可微。分析收敛率之前，必须先把「曲率有界」写成可操作的不等式：上界写成梯度的利普希茨条件，下界写成函数被一根二次函数从下方顶住。

!!! abstract "定义 1.1（$L$-光滑）"
    若存在 $L>0$ 使对一切 $\boldsymbol{x},\boldsymbol{y}$ 有 $\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$，则称 $f$ 是**梯度 $L$-利普希茨连续**的，简称 **$L$-光滑**（$L$-smooth）。对二阶连续可微的 $f$，它等价于海瑟矩阵（Hessian）$\nabla^2f(\boldsymbol{x})$ 的谱范数满足 $\|\nabla^2f(\boldsymbol{x})\|_2\le L$。

!!! abstract "定义 1.2（$m$-强凸）"
    若存在 $m>0$ 使对一切 $\boldsymbol{x},\boldsymbol{y}$ 有

    $$f(\boldsymbol{y})\ge f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})+\frac{m}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2,$$

    则称 $f$ 是 **$m$-强凸**（$m$-strongly convex）的；对二阶连续可微的 $f$，它等价于 $\nabla^2f(\boldsymbol{x})\succeq mI$，其中 $I$ 为单位矩阵。

从图像上看，$L$-光滑给出一条曲率不超过 $L$ 的抛物线上界，$m$-强凸给出一条曲率至少 $m$ 的抛物线下界；两条界之间的相对宽度由下面的条件数控制。

两个定义各有用途：强凸性给出梯度差的下界估计，光滑性给出二次上界（一步能把函数值压下去多少）。

对二阶连续可微的 $f$，两个定义合起来就是下面的双向曲率界，条件数 $\kappa$ 也由此定义：

$$mI\preceq\nabla^2f(\boldsymbol{x})\preceq LI,\qquad \kappa=\frac{L}{m}.$$

$\kappa$ 越接近 $1$，两个方向的曲率越均匀；条件数只在 $m>0$ 时有定义，不假设强凸时没有 $m$，速率的讨论见第 3 节。

## 2. 二次上界

$L$-光滑说的不是「$f$ 是二次函数」，而是「$f$ 在每一点都被一个二次函数从上方压住」。这条单侧估计是全页所有下降量计算的来源。

!!! abstract "引理 2.1（二次上界）"
    设 $f$ 在 $\mathbb{R}^n$ 上可微且 $L$-光滑，则对一切 $\boldsymbol{x},\boldsymbol{y}$ 有

    $$f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2.$$

??? note "证明"
    **要证**：对一切 $\boldsymbol{x},\boldsymbol{y}$ 有 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$。

    **已知**：$f$ 在 $\mathbb{R}^n$ 上可微且 $L$-光滑，即对一切 $\boldsymbol{u},\boldsymbol{v}$ 有 $\|\nabla f(\boldsymbol{u})-\nabla f(\boldsymbol{v})\|_2\le L\|\boldsymbol{u}-\boldsymbol{v}\|_2$（定义 1.1）。

    **第一步（把一阶 Taylor 余项写成梯度沿线段积分）**：差 $f(\boldsymbol{y})-f(\boldsymbol{x})-\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})$ 无法直接估计，但积分化之后「余项有多大」就变成「梯度差有多大」。

    沿线段 $\boldsymbol{z}(t)=\boldsymbol{x}+t(\boldsymbol{y}-\boldsymbol{x})$（$t\in[0,1]$）用微积分基本定理：

    $$f(\boldsymbol{y})-f(\boldsymbol{x})-\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})=\int_0^1\bigl(\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\bigr)^{\top}(\boldsymbol{y}-\boldsymbol{x})\,\mathrm{d}t.$$

    **第二步（对每个 $t$ 用 Cauchy–Schwarz 与 $L$-光滑压住被积函数）**：被积函数中只有梯度差依赖 $t$，故可逐点估计。

    由 $\|\boldsymbol{z}(t)-\boldsymbol{x}\|_2=t\|\boldsymbol{y}-\boldsymbol{x}\|_2$ 得

    $$\bigl(\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\bigr)^{\top}(\boldsymbol{y}-\boldsymbol{x})\le\|\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\|_2\|\boldsymbol{y}-\boldsymbol{x}\|_2\le Lt\|\boldsymbol{y}-\boldsymbol{x}\|_2^2.$$

    **第三步（对 $t$ 积分）**：上一步的界与 $t$ 成正比，而 $\int_0^1t\,\mathrm{d}t=\frac12$，于是

    $$\int_0^1\bigl(\nabla f(\boldsymbol{z}(t))-\nabla f(\boldsymbol{x})\bigr)^{\top}(\boldsymbol{y}-\boldsymbol{x})\,\mathrm{d}t\le\int_0^1Lt\|\boldsymbol{y}-\boldsymbol{x}\|_2^2\,\mathrm{d}t=\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2.$$

    **结论**：把第一步的等式代入第三步的界并移项，就得到二次上界 $f(\boldsymbol{y})\le f(\boldsymbol{x})+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{y}-\boldsymbol{x})+\frac{L}{2}\|\boldsymbol{y}-\boldsymbol{x}\|_2^2$。$\square$

把 $\boldsymbol{y}=\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})$ 代入引理 2.1，右端就是 $f(\boldsymbol{x})-\alpha\bigl(1-\frac{L\alpha}{2}\bigr)\|\nabla f(\boldsymbol{x})\|_2^2$：这一步拿走的是光滑性，剩下的缺口要靠凸性来补。

!!! note "注（$L$ 的取法）"
    对二阶连续可微的 $f$，定义 1.1 中的 $L$ 可以取 $\nabla^2f(\boldsymbol{x})$ 谱范数的上界；对凸二次函数，$L$ 等于海瑟矩阵的最大特征值，此时引理 2.1 在对应的特征方向上取等。

## 3. 凸情形：$\mathcal{O}(1/k)$

有了二次上界，先看最弱的假设：只要求 $f$ 凸。给定初始点 $\boldsymbol{x}^0$，以下固定梯度下降迭代 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha\nabla f(\boldsymbol{x}^k)$，步长取常数 $\alpha>0$；记 $f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$，并设它在 $\boldsymbol{x}^*$ 处取到。

!!! abstract "定理 3.1（凸且 $L$-光滑：目标值 $\mathcal{O}(1/k)$）"
    设 $f$ 凸且 $L$-光滑，$f^*$ 在 $\boldsymbol{x}^*$ 处取到，步长取常数 $0<\alpha\le1/L$。则对一切 $k\ge1$ 有

    $$f(\boldsymbol{x}^k)-f^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k\alpha}.$$

??? note "证明"
    **要证**：步长取常数 $0<\alpha\le1/L$ 时，对一切 $k\ge1$ 有 $f(\boldsymbol{x}^k)-f^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k\alpha}$。

    **已知**：$f$ 凸且 $L$-光滑，$f^*$ 在 $\boldsymbol{x}^*$ 处取到；步长取常数 $0<\alpha\le1/L$，即 $\boldsymbol{x}^i=\boldsymbol{x}^{i-1}-\alpha\nabla f(\boldsymbol{x}^{i-1})$（$i\ge1$）；引理 2.1（二次上界）；凸性的一阶刻画 $f(\boldsymbol{x})\le f^*+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{x}-\boldsymbol{x}^*)$。

    **第一步（用引理 2.1 得到每步的固定下降量）**：二次上界在 $\boldsymbol{y}=\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})$ 处给出「走一步能压低多少函数值」。

    代入并用 $\alpha\le1/L$ 得 $1-\frac{L\alpha}{2}\ge\frac12$：

    $$f\bigl(\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})\bigr)\le f(\boldsymbol{x})-\alpha\left(1-\frac{L\alpha}{2}\right)\|\nabla f(\boldsymbol{x})\|_2^2\le f(\boldsymbol{x})-\frac{\alpha}{2}\|\nabla f(\boldsymbol{x})\|_2^2.$$

    **第二步（用凸性把线性项换成函数值，并把余式配成距离平方之差）**：记 $\tilde{\boldsymbol{x}}=\boldsymbol{x}-\alpha\nabla f(\boldsymbol{x})$。

    由 $\|\tilde{\boldsymbol{x}}-\boldsymbol{x}^*\|_2^2=\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2-2\alpha\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{x}-\boldsymbol{x}^*)+\alpha^2\|\nabla f(\boldsymbol{x})\|_2^2$ 移项得

    $$\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{x}-\boldsymbol{x}^*)-\frac{\alpha}{2}\|\nabla f(\boldsymbol{x})\|_2^2=\frac{1}{2\alpha}\bigl(\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2-\|\tilde{\boldsymbol{x}}-\boldsymbol{x}^*\|_2^2\bigr).$$

    把凸性 $f(\boldsymbol{x})\le f^*+\nabla f(\boldsymbol{x})^{\top}(\boldsymbol{x}-\boldsymbol{x}^*)$ 代入第一步右端的 $f(\boldsymbol{x})$，再用上式的恒等式，就得到

    $$f(\tilde{\boldsymbol{x}})-f^*\le\frac{1}{2\alpha}\bigl(\|\boldsymbol{x}-\boldsymbol{x}^*\|_2^2-\|\tilde{\boldsymbol{x}}-\boldsymbol{x}^*\|_2^2\bigr).$$

    **第三步（望远镜求和）**：把 $\boldsymbol{x}=\boldsymbol{x}^{i-1}$、$\tilde{\boldsymbol{x}}=\boldsymbol{x}^i$ 代入并对 $i=1,\dots,k$ 求和，相邻项相消，再丢掉非正的 $-\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2$：

    $$\sum_{i=1}^{k}\bigl(f(\boldsymbol{x}^i)-f^*\bigr)\le\frac{1}{2\alpha}\bigl(\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\bigr)\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2\alpha}.$$

    **第四步（用「最小值不超过平均值」收尾）**：第一步已给出函数值单调不增，故 $f(\boldsymbol{x}^k)$ 是 $f(\boldsymbol{x}^0),\dots,f(\boldsymbol{x}^k)$ 中的最小者，从而 $f(\boldsymbol{x}^k)-f^*\le\frac1k\sum_{i=1}^k\bigl(f(\boldsymbol{x}^i)-f^*\bigr)$，代入第三步的界。

    **结论**：$f(\boldsymbol{x}^k)-f^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k\alpha}$，即函数值缺口以 $\mathcal{O}(1/k)$ 的速率消失。$\square$

定理 3.1 的假设里没有 $m>0$，代价是速率退化为次线性：要把缺口压到 $\varepsilon$，大致需要 $\mathcal{O}(1/\varepsilon)$ 步。

而第 4 节将看到，强凸情形只需 $\mathcal{O}(\log(1/\varepsilon))$ 步。

## 4. 强凸情形：$Q$-线性收敛

若再知道曲率有正的下界，误差就会每一步按固定比例收缩，速率从次线性变成线性。下面证明的核心是一个把强凸与光滑合成起来的联合不等式。

!!! abstract "定理 4.1（强凸且 $L$-光滑：$Q$-线性收敛）"
    设 $f$ 二阶连续可微、$m$-强凸且 $L$-光滑（$0<m<L$），$f^*$ 在 $\boldsymbol{x}^*$ 处取到，步长取常数 $0<\alpha<\frac{2}{m+L}$。则对一切 $k\ge0$ 有

    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le c\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2,\qquad c=1-\frac{2\alpha mL}{m+L}\in(0,1),$$

    从而 $\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2\le\sqrt{c}\,\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2$。误差以固定比例收缩称为 **$Q$-线性收敛**（$Q$-linear convergence）。

??? note "证明"
    **要证**：$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le c\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2$，其中 $c=1-\frac{2\alpha mL}{m+L}\in(0,1)$，再递推得 $c^k$ 的界。

    **已知**：$f$ 二阶连续可微且 $m$-强凸（定义 1.2）、$L$-光滑（定义 1.1），故 $mI\preceq\nabla^2f\preceq LI$；$f^*$ 在 $\boldsymbol{x}^*$ 处取到，故 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$；步长 $0<\alpha<\frac{2}{m+L}$；引理 2.1（二次上界）。

    **第一步（造辅助函数 $g$，把两条单侧界合成一条）**：令 $g(\boldsymbol{x})=f(\boldsymbol{x})-\frac{m}{2}\|\boldsymbol{x}\|_2^2$。

    由 $mI\preceq\nabla^2f\preceq LI$ 得

    $$0\preceq\nabla^2g(\boldsymbol{x})=\nabla^2f(\boldsymbol{x})-mI\preceq(L-m)I,$$

    故 $g$ 凸且 $(L-m)$-光滑。对 $g$ 用余强制性，是因为只用强凸或只用光滑都凑不出 $c$ 里的 $\frac{2mL}{m+L}$ 这一因子。

    **第二步（对凸的 $(L-m)$-光滑 $g$ 证明余强制性）**：要证 $(\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y}))^{\top}(\boldsymbol{x}-\boldsymbol{y})\ge\frac{1}{L-m}\|\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y})\|_2^2$。令 $\psi(\boldsymbol{z})=g(\boldsymbol{z})-\nabla g(\boldsymbol{y})^{\top}\boldsymbol{z}$，它凸且 $(L-m)$-光滑，并在 $\boldsymbol{z}=\boldsymbol{y}$ 处取最小值。

    把引理 2.1 用于 $\psi$ 在 $\boldsymbol{x}$ 处的下降步 $\boldsymbol{x}-\frac{1}{L-m}\nabla\psi(\boldsymbol{x})$：

    $$\psi\Bigl(\boldsymbol{x}-\frac{1}{L-m}\nabla\psi(\boldsymbol{x})\Bigr)\le\psi(\boldsymbol{x})-\frac{1}{2(L-m)}\|\nabla\psi(\boldsymbol{x})\|_2^2.$$

    再用 $\psi(\boldsymbol{y})\le\psi(\cdot)$ 得 $\frac{1}{2(L-m)}\|\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y})\|_2^2\le g(\boldsymbol{x})-g(\boldsymbol{y})-\nabla g(\boldsymbol{y})^{\top}(\boldsymbol{x}-\boldsymbol{y})$；把 $\boldsymbol{x},\boldsymbol{y}$ 互换后再相加，就得到余强制性。

    **第三步（把余强制性整理成 $f$ 的联合不等式）**：记 $\boldsymbol{s}=\boldsymbol{x}-\boldsymbol{y}$、$\boldsymbol{a}=\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})$，则 $\nabla g(\boldsymbol{x})-\nabla g(\boldsymbol{y})=\boldsymbol{a}-m\boldsymbol{s}$，第二步即

    $$(L-m)\bigl(\boldsymbol{a}^{\top}\boldsymbol{s}-m\|\boldsymbol{s}\|_2^2\bigr)\ge\|\boldsymbol{a}\|_2^2-2m\boldsymbol{a}^{\top}\boldsymbol{s}+m^2\|\boldsymbol{s}\|_2^2.$$

    把含 $\boldsymbol{a}^{\top}\boldsymbol{s}$ 的项归并到左边得 $(L+m)\boldsymbol{a}^{\top}\boldsymbol{s}\ge\|\boldsymbol{a}\|_2^2+mL\|\boldsymbol{s}\|_2^2$，两边除以 $m+L$：

    $$(\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y}))^{\top}(\boldsymbol{x}-\boldsymbol{y})\ge\frac{mL}{m+L}\|\boldsymbol{x}-\boldsymbol{y}\|_2^2+\frac{1}{m+L}\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2^2.$$

    **第四步（取 $\boldsymbol{x}=\boldsymbol{x}^k$、$\boldsymbol{y}=\boldsymbol{x}^*$，展开一步迭代）**：由 $\nabla f(\boldsymbol{x}^*)=\boldsymbol{0}$ 得 $\boldsymbol{a}=\nabla f(\boldsymbol{x}^k)$；记 $\boldsymbol{s}=\boldsymbol{x}^k-\boldsymbol{x}^*$，则 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=\boldsymbol{s}-\alpha\boldsymbol{a}$，展开平方：

    $$\|\boldsymbol{s}-\alpha\boldsymbol{a}\|_2^2=\|\boldsymbol{s}\|_2^2-2\alpha\boldsymbol{a}^{\top}\boldsymbol{s}+\alpha^2\|\boldsymbol{a}\|_2^2.$$

    代入第三步的下界并整理：

    $$\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\left(1-\frac{2\alpha mL}{m+L}\right)\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2+\alpha\left(\alpha-\frac{2}{m+L}\right)\|\nabla f(\boldsymbol{x}^k)\|_2^2\le c\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2.$$

    **结论**：因 $\alpha\bigl(\alpha-\frac{2}{m+L}\bigr)\le0$，末项可丢；又 $c>0$ 等价于 $\alpha<\frac{m+L}{2mL}$，而 $\frac{2}{m+L}\le\frac{m+L}{2mL}$ 由 $(m+L)^2\ge4mL$ 给出，故 $c\in(0,1)$，递推得所证的 $Q$-线性收敛。$\square$

证明中得到的联合不等式把强凸与光滑放在同一条式子里；它在非凸与局部结论的推广中还会出现（见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)）。

!!! note "注（两个定理的误差口径）"
    定理 3.1 控制函数值缺口 $f(\boldsymbol{x}^k)-f^*$，定理 4.1 控制迭代距离平方 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2$。在定理 4.1 的假设下，有
    
    $$\frac{m}{2}\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2\le f(\boldsymbol{x}^k)-f^*\le\frac{L}{2}\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2,$$
    
    两种口径只差一个由 $\kappa=L/m$ 控制的常数因子，因此比较速率前要先对齐误差口径。

## 5. 条件数决定速率

取 $\alpha=\frac{2}{m+L}$ 时，定理 4.1 的收缩因子与[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)的定理 2.1 在二次目标上得到的最优常数完全一致：两者都是 $\left(\frac{\kappa-1}{\kappa+1}\right)^2$。可见条件数 $\kappa=L/m$ 是强凸光滑问题收敛速度的唯一决定因素：$\kappa$ 越接近 $1$，收缩越快；$\kappa=10^4$ 时 $c\approx0.9996$，迭代距离降两个数量级约需 $2.3\times10^4$ 步。

最优步长 $2/(m+L)$ 是 $1/m$ 与 $1/L$ 的调和平均：$m=L$ 时退化为 $1/m$，一步到达最优；$m\ll L$ 时约为 $2/L$，步长由最大曲率 $L$ 决定，而收敛快慢由最小曲率 $m$ 决定。

由定理 3.1 取 $\alpha=1/L$，要把函数值缺口 $f(\boldsymbol{x}^k)-f^*$ 压到 $\varepsilon$ 需 $k\ge\frac{L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2\varepsilon}$ 步；由定理 4.1，强凸情形只需 $k=\mathcal{O}\bigl(\frac{L}{m}\log\frac1\varepsilon\bigr)$ 步。

这个对 $\varepsilon$ 的对数依赖正是强凸性值钱之处。

实际计算中 $L$ 可以用[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)中的回溯线搜索边迭代边估，而 $m$ 一般没有可靠的廉价估计；常用更保守的步长 $\alpha=1/L$，代价是收缩因子比最优值差。若问题根本不强凸（如无正则的逻辑回归或过参数化回归），定理 4.1 失效，只能退回第 3 节的 $\mathcal{O}(1/k)$，或改用更弱的结构条件（见[结构性条件与非凸收敛](gradient-descent-nonconvex.md)）。

## 例题

!!! example "例 1（定理 4.1 的界可以取等）"
    设 $f(x,y)=x^2+4y^2$，初始点 $\boldsymbol{x}^0=(1,1)^{\top}$，步长取 $\alpha=\frac{2}{m+L}$。求 $m,L,\kappa$ 与收缩因子，算出 $\boldsymbol{x}^1$ 并检验定理 4.1 的界。

??? note "解答"
    $\nabla^2f=\operatorname{diag}(2,8)$，故 $m=2$、$L=8$、$\kappa=4$，步长 $\alpha=2/10=0.2$，收缩因子 $c=\left(\frac{4-1}{4+1}\right)^2=\frac{9}{25}=0.36$。

    $$\boldsymbol{x}^1=\boldsymbol{x}^0-0.2\nabla f(\boldsymbol{x}^0)=(1,1)^{\top}-0.2(2,8)^{\top}=(0.6,-0.6)^{\top}.$$

    于是 $\|\boldsymbol{x}^1\|_2^2=0.36+0.36=0.72=c\|\boldsymbol{x}^0\|_2^2=c\cdot2$，定理 4.1 的界在这一步上恰好取等号。原因是两个特征方向上的单步乘子 $1-0.2\cdot2$ 与 $1-0.2\cdot8$ 分别为 $0.6$ 与 $-0.6$，绝对值相同，而初值在这两个方向上分量都不为零。

!!! example "例 2（正则化把 $m=0$ 变成 $m=\lambda$）"
    取 $A=(1,2)$（$1\times2$ 矩阵），$f(\boldsymbol{x})=\frac12\|A\boldsymbol{x}\|_2^2$。说明 $f$ 不强凸；再对 $g(\boldsymbol{x})=f(\boldsymbol{x})+\frac{\lambda}{2}\|\boldsymbol{x}\|_2^2$ 取 $\lambda=1$，求 $m,L,\kappa$ 与定理 4.1 的步长、收缩因子，并从 $\boldsymbol{x}^0=(1,1)^{\top}$ 走一步。

??? note "解答"
    $\nabla^2f=A^{\top}A=\begin{pmatrix}1&2\\2&4\end{pmatrix}$ 的行列式为 $0$、迹为 $5$，特征值是 $0$ 与 $5$，故 $L=5$，而 $f$ 的最小曲率为 $0$，不是强凸的；定理 4.1 里的 $\kappa=L/m$ 无从谈起。

    $g$ 的海瑟矩阵是 $A^{\top}A+I=\begin{pmatrix}2&2\\2&5\end{pmatrix}$，迹为 $7$、行列式为 $6$，特征值为 $1$ 与 $6$，故 $m=1$、$L=6$、$\kappa=6$，步长 $\alpha=\frac{2}{7}$，收缩因子 $c=\left(\frac{5}{7}\right)^2=\frac{25}{49}$。从 $(1,1)^{\top}$ 出发，$\nabla g(\boldsymbol{x}^0)=\begin{pmatrix}2&2\\2&5\end{pmatrix}(1,1)^{\top}=(4,7)^{\top}$，

    $$\boldsymbol{x}^1=(1,1)^{\top}-\frac{2}{7}(4,7)^{\top}=\left(-\frac17,-1\right)^{\top},\qquad \|\boldsymbol{x}^1\|_2^2=\frac{1}{49}+1=\frac{50}{49}=\frac{25}{49}\cdot2,$$

    界同样取等。可见加正则项不只是为了改善条件数，它还真的把不强凸的问题变成了强凸问题，从而把 $\mathcal{O}(1/k)$ 换成线性收敛。

## 习题

1. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}Q\boldsymbol{x}+\boldsymbol{b}^{\top}\boldsymbol{x}$，$Q=\begin{pmatrix}3&1\\1&3\end{pmatrix}$。求 $m$、$L$、$\kappa$，并分别给出 $\alpha=\frac{2}{m+L}$ 与 $\alpha=\frac1L$ 时的收缩因子 $c$。
2. 设 $f$ 凸且 $L$-光滑，$\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2=1$，$L=1$，步长取 $1/L$。用定理 3.1 估计把 $f(\boldsymbol{x}^k)-f^*$ 压到 $10^{-4}$ 所需的步数。

??? note "习题答案"
    **1.** $Q$ 的特征值是 $2$ 与 $4$，故 $m=2$、$L=4$、$\kappa=2$。取 $\alpha=\frac{2}{m+L}=\frac13$ 时 $c=\left(\frac{\kappa-1}{\kappa+1}\right)^2=\frac19$；取 $\alpha=\frac1L=\frac14$ 时 $c=1-\frac{2\alpha mL}{m+L}=1-\frac{2\cdot\frac14\cdot2\cdot4}{6}=1-\frac46=\frac13$。最优步长把每步收缩因子从 $\frac13$ 降到 $\frac19$，达到同样精度所需步数约减半。

    **2.** 定理 3.1 取 $\alpha=1/L=1$ 得 $f(\boldsymbol{x}^k)-f^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2k\alpha}=\frac{1}{2k}$，要它不超过 $10^{-4}$ 需 $k\ge5000$。这只是充分条件：具体问题的实际步数可能少得多，但 $\mathcal{O}(1/\varepsilon)$ 的量级无法靠调步长改善——要更好的量级必须利用强凸性（定理 4.1）或加速（见[梯度类方法与加速](gradient-accelerated.md)）。

## 相关页面

- 概览：[梯度下降法](gradient-descent.md)、[最优化](index.md)
- 同组：[梯度下降的迭代格式与步长](gradient-descent-stepsize.md)、[结构性条件与非凸收敛](gradient-descent-nonconvex.md)
- 前置、后续与对照：[凸函数](convex-functions.md)、[梯度类方法与加速](gradient-accelerated.md)、[随机优化算法](sgd.md)、[牛顿法](newton.md)
