# 一般约束与收敛性

上一页的**增广拉格朗日函数法**（augmented Lagrangian method，ALM）只在等式约束上工作。本页把格式推广到一般约束：先用**松弛变量**（slack variable）$s_i\ge0$ 把 $c_i(x)\le0$ 写成等式，再把松弛变量精确消去，得到只含 $\max$ 的乘子更新与纯不等式问题的紧凑形式；随后给出可以检查的不精确子问题条件，并在 Slater 条件下说明收敛性。

!!! tip "前置与后续"
    前置：[二次罚函数与乘子更新](alm-penalty-multiplier.md) 的等式约束格式与乘子一致性条件、[最优性条件](optimality.md) 的 KKT 条件与互补松弛、[对偶理论](duality.md) 的 Slater 条件。本页属于[增广拉格朗日函数法](alm.md) 这一组。
    后续：[基追踪与对偶视角](alm-basis-pursuit-dual.md) 用本页的紧凑形式与收敛性分析基追踪，[交替方向乘子法](admm.md) 把这里的乘子更新与变量分裂拼成分块迭代。

## 1. 一般约束的增广拉格朗日函数

等式约束的格式不能直接处理 $c_i(x)\le0$；补一个非负松弛变量 $s_i$，把不等式改写成等式，就能沿用上一页的构造。含一般约束的问题写成

$$\min_{x,s}\ f(x)\quad\text{s.t.}\quad c_i(x)=0,\ i\in E;\qquad c_i(x)+s_i=0,\ s_i\ge0,\ i\in I,$$

其中 $E$ 与 $I$ 是等式与不等式约束的下标集，$m=|I|$，$f$ 与 $c_i$ 至少连续可微，罚因子 $\sigma>0$。

!!! abstract "定义 1.1（一般约束问题的增广拉格朗日函数）"
    记 $p(x,s)=\sum_{i\in E}c_i^2(x)+\sum_{i\in I}(c_i(x)+s_i)^2$，$\lambda$ 对应等式约束，$\mu$ 对应不等式约束且 $\mu_i\ge0$。称

    $$L_\sigma(x,s,\lambda,\mu)=f(x)+\sum_{i\in E}\lambda_ic_i(x)+\sum_{i\in I}\mu_i(c_i(x)+s_i)+\frac{\sigma}{2}p(x,s),\qquad s_i\ge0,\ i\in I$$

    为一般约束问题的**增广拉格朗日函数**（augmented Lagrangian function）。

!!! note "注（乘子的符号）"
    等式乘子 $\lambda_i$ 无符号限制，不等式乘子 $\mu_i\ge0$，后者在乘子更新中被投影到非负半轴。当 $I=\varnothing$ 时，定义 1.1 就是[二次罚函数与乘子更新](alm-penalty-multiplier.md) 的等式格式。

松弛变量只出现在不等式约束的项里，且各分量可分；因此固定 $x,\sigma,\mu$ 后，对 $s$ 的极小可以逐分量求解。

## 2. 消去松弛变量

$s$ 的闭式极小点可以直接解出，代回后就得到只含 $x$ 的函数与乘子更新。先固定 $x,\sigma,\mu$，把内层问题降到一维。

!!! abstract "引理 2.1（关于松弛变量的闭式极小点）"
    固定 $x,\sigma>0,\mu$，内层问题 $\min_{s\ge0}\sum_{i\in I}\big[\mu_i(c_i(x)+s_i)+\frac{\sigma}{2}(c_i(x)+s_i)^2\big]$ 的唯一极小点为

    $$s_i=\max\Big\{-\frac{\mu_i}{\sigma}-c_i(x),\ 0\Big\},\qquad i\in I.$$

??? note "推导"
    **目标**：对每个 $i\in I$ 求使 $\mu_i(c_i(x)+s_i)+\frac{\sigma}{2}(c_i(x)+s_i)^2$ 最小且 $s_i\ge0$ 的 $s_i$，并说明它唯一。

    **已知**：$x,\sigma,\mu$ 固定、$\sigma>0$；定义 1.1 的内层问题关于 $i\in I$ 可分；每个被加项是关于 $s_i$ 的严格凸二次函数。

    **第一步（换元，把约束搬到变量上）。** 求和可分离，故各分量各自独立，下面只处理单个 $i$。

    令 $t_i=c_i(x)+s_i$，则 $s_i\ge0$ 等价于 $t_i\ge c_i(x)$，被加项变成 $g_i(t)=\mu_it+\frac{\sigma}{2}t^2$。严格凸保证极小点唯一，剩下只需判断无约束极小点是否落在可行区间 $[c_i(x),+\infty)$ 内。

    **第二步（无约束极小点在区间内就直接取）。** $g_i'(t)=\mu_i+\sigma t$，无约束极小点为 $t_i^\ast=-\mu_i/\sigma$。

    若 $t_i^\ast\ge c_i(x)$，它属于可行区间，且 $g_i$ 在它左侧递减、右侧递增，故它就是极小点。

    **第三步（落在区间外则取端点）。** 若 $t_i^\ast<c_i(x)$，即 $\mu_i+\sigma c_i(x)>0$，则对一切 $t\ge c_i(x)$ 有 $g_i'(t)=\mu_i+\sigma t\ge\mu_i+\sigma c_i(x)>0$。

    于是 $g_i$ 在可行区间上严格递增，极小点取左端点 $t_i=c_i(x)$。

    **第四步（合写并减回 $c_i(x)$）。** 两种情形合起来是 $t_i=\max\{c_i(x),-\mu_i/\sigma\}$，减去 $c_i(x)$ 得 $s_i=\max\{-\mu_i/\sigma-c_i(x),0\}$。由这个表达式还读出 $s_i>0\iff\mu_i+\sigma c_i(x)<0$，这条等价关系下面要用。

    **结论**：$s_i=\max\{-\mu_i/\sigma-c_i(x),0\}$，且 $s_i>0$ 当且仅当 $\mu_i+\sigma c_i(x)<0$，故 $s_i$ 与 $\mu_i+\sigma c_i(x)$ 不能同时为正。$\square$

它等于 $-c_i(x)-\mu_i/\sigma$ 的正部：$s_i>0$ 当且仅当 $-c_i(x)>\mu_i/\sigma$。

记上标 $k$ 为外层迭代，$\sigma_k>0$ 为第 $k$ 步的罚因子，$x^{k+1}$ 是第 $k$ 步子问题的近似极小点；设 $x^\ast$ 为原问题的最优解，$\lambda^\ast,\mu^\ast$ 为其乘子。把 $s^{k+1}$ 代回并对照 KKT 条件，乘子更新就出来了。

!!! abstract "命题 2.1（消元后的乘子更新）"
    把引理 2.1 的 $s^{k+1}$ 代回，乘子的更新格式为

    $$\lambda_i^{k+1}=\lambda_i^k+\sigma_kc_i(x^{k+1})\ (i\in E),\qquad \mu_i^{k+1}=\max\{\mu_i^k+\sigma_kc_i(x^{k+1}),0\}\ (i\in I).$$

??? note "推导"
    **目标**：由消去 $s$ 后子问题关于 $x$ 的最优性条件，读出 $\lambda^{k+1}$、$\mu^{k+1}$ 的更新式，并验证互补松弛。

    **已知**：引理 2.1 的 $s^{k+1}$ 及其等价关系 $s_i^{k+1}>0\iff\mu_i^k+\sigma_kc_i(x^{k+1})<0$；定义 1.1 的增广拉格朗日函数；原问题的 KKT 稳定性条件与互补松弛。

    **第一步（写出消元后子问题的稳定性条件）。** 消去 $s$ 后对 $x$ 求稳定点，所得条件与 KKT 的稳定性条件同形，这是后面能把两边的系数对上的原因：

    $$0=\nabla f(x^{k+1})+\sum_{i\in E}\big(\lambda_i^k+\sigma_kc_i(x^{k+1})\big)\nabla c_i(x^{k+1})+\sum_{i\in I}\big(\mu_i^k+\sigma_k(c_i(x^{k+1})+s_i^{k+1})\big)\nabla c_i(x^{k+1}).$$

    **第二步（与 KKT 对照，读出等式乘子）。** 原问题的 KKT 稳定性条件是 $0=\nabla f(x^\ast)+\sum_{i\in E}\lambda_i^\ast\nabla c_i(x^\ast)+\sum_{i\in I}\mu_i^\ast\nabla c_i(x^\ast)$，与上式逐项对得上。

    ALM 的做法就是把上式里每个约束自带的系数认作新乘子，于是 $\lambda_i^{k+1}=\lambda_i^k+\sigma_kc_i(x^{k+1})$（$i\in E$），$\mu_i^{k+1}=\mu_i^k+\sigma_k\big(c_i(x^{k+1})+s_i^{k+1}\big)$（$i\in I$）。

    **第三步（不等式乘子分两种情形，$\max$ 的来源）。** 关键是把 $\mu^{k+1}$ 化成只含 $c_i(x^{k+1})$ 的形式。

    若 $s_i^{k+1}>0$，则由引理 2.1 有 $\mu_i^k+\sigma_kc_i(x^{k+1})<0$ 且 $\sigma_k\big(c_i(x^{k+1})+s_i^{k+1}\big)=-\mu_i^k$，故 $\mu_i^{k+1}=0$，恰等于 $\max\{\mu_i^k+\sigma_kc_i(x^{k+1}),0\}$；若 $s_i^{k+1}=0$，则 $\mu_i^{k+1}=\mu_i^k+\sigma_kc_i(x^{k+1})\ge0$，也等于同一个 $\max$。两种情形覆盖一切可能。

    **第四步（互补松弛）。** 第一种情形有 $s_i^{k+1}>0$ 而 $\mu_i^{k+1}=0$，第二种有 $s_i^{k+1}=0$；两种都给出 $\mu_i^{k+1}s_i^{k+1}=0$。

    **结论**：$\lambda_i^{k+1}=\lambda_i^k+\sigma_kc_i(x^{k+1})$、$\mu_i^{k+1}=\max\{\mu_i^k+\sigma_kc_i(x^{k+1}),0\}$，且互补松弛自动成立。$\square$

式中的 $\max$ 就是引理 2.1 的截断：违反度 $c_i(x^{k+1})>0$ 时乘子被抬高，违反度足够负时乘子停在零。

## 3. 纯不等式情形的紧凑形式

通常只关心不等式约束（$E=\varnothing$）。记 $c(x)=(c_1(x),\dots,c_m(x))^\top$；把引理 2.1 的 $s$ 代回定义 1.1，内层极小值可以写成投影形式，$L_\sigma$ 变成只含 $x$ 的光滑函数。

!!! abstract "定义 3.1（凸不等式约束问题的增广拉格朗日函数）"
    对凸问题 $\min f(x)$ s.t. $c_i(x)\le0$，$i=1,\dots,m$，定义

    $$L_\sigma(x,\mu)=f(x)+\frac{\sigma}{2}\sum_{i=1}^m\Big(\Big(\max\Big\{\frac{\mu_i}{\sigma}+c_i(x),0\Big\}\Big)^2-\frac{\mu_i^2}{\sigma^2}\Big),$$

    迭代格式为 $x^{k+1}\approx\arg\min_xL_{\sigma_k}(x,\mu^k)$ 与 $\mu^{k+1}=\max\{0,\mu^k+\sigma_kc(x^{k+1})\}$。

!!! abstract "命题 3.2（紧凑形式来自消去松弛变量）"
    设 $E=\varnothing$（定义 1.1 中 $\lambda$ 的求和为空），固定 $x,\sigma>0,\mu$，则

    $$\min_{s\ge0}L_\sigma(x,s,\lambda,\mu)=f(x)+\frac{\sigma}{2}\sum_{i=1}^m\Big(\Big(\max\Big\{\frac{\mu_i}{\sigma}+c_i(x),0\Big\}\Big)^2-\frac{\mu_i^2}{\sigma^2}\Big),$$

    右端就是定义 3.1 的 $L_\sigma(x,\mu)$。

??? note "推导"
    **目标**：把引理 2.1 的 $s_i=\max\{-\mu_i/\sigma-c_i(x),0\}$ 代回定义 1.1，对每个 $i$ 验证被加项等于定义 3.1 的被加项。

    **已知**：引理 2.1 的闭式解及等价关系 $s_i>0\iff\mu_i+\sigma c_i(x)<0$；定义 1.1 的每个内层项 $\mu_i(c_i+s_i)+\frac{\sigma}{2}(c_i+s_i)^2$；$E=\varnothing$。

    **第一步（$s_i>0$ 的分支）。** 此时 $c_i+s_i=-\mu_i/\sigma$，内层项为 $-\mu_i^2/(2\sigma)$；而 $\mu_i/\sigma+c_i<0$ 使定义 3.1 的被加项为 $\frac{\sigma}{2}\big(0-\mu_i^2/\sigma^2\big)=-\mu_i^2/(2\sigma)$，两者相等。

    **第二步（$s_i=0$ 的分支）。** 此时 $c_i+s_i=c_i$，内层项为 $\mu_ic_i+\frac{\sigma}{2}c_i^2$；而 $\mu_i/\sigma+c_i\ge0$ 使定义 3.1 的被加项为 $\frac{\sigma}{2}\big((\mu_i/\sigma+c_i)^2-\mu_i^2/\sigma^2\big)=\mu_ic_i+\frac{\sigma}{2}c_i^2$，两者相等。

    **结论**：两种分支覆盖一切可能，逐项相等即得命题；紧凑形式因此只含 $\max$ 与 $c_i$，不再含 $s$。$\square$

于是 $\sigma$ 固定时紧凑形式仍是光滑函数，子问题可以交给梯度法或牛顿法。

## 4. 可检查的不精确条件

实践中子问题只能近似求解，需要把「解到什么精度」写成一个可检查的条件。下面的定义用目标函数间隙，但它含未知的 $\inf\phi_k$；命题 4.1 在强凸时把它换成到次微分的距离。

!!! abstract "定义 4.1（不精确条件）"
    记 $\phi_k(x)=L_{\sigma_k}(x,\mu^k)$。若近似解 $x^{k+1}$ 满足

    $$\phi_k(x^{k+1})-\inf\phi_k\le\frac{\varepsilon_k^2}{2\sigma_k},\qquad \varepsilon_k\ge0,\qquad\sum_{k=1}^\infty\varepsilon_k<+\infty,$$

    则称 $x^{k+1}$ 满足**不精确条件**（inexact condition）。其中 $\inf\phi_k$ 未知，因此这个条件不能直接验证。

要求 $\sum_k\varepsilon_k<+\infty$ 而不只是 $\varepsilon_k\to0$，是为了让总间隙 $\sum_k\varepsilon_k^2/(2\sigma_k)$ 有界。

!!! abstract "命题 4.1（强凸情形下可验证的不精确条件）"
    若 $\phi_k$ 是 $\alpha$-强凸的（见[凸函数的定义与一二阶判据](convex-functions-basics.md)），则对任意 $x$ 与 $g\in\partial\phi_k(x)$ 有

    $$\phi_k(x)-\inf\phi_k\le\frac{1}{2\alpha}\operatorname{dist}^2(0,\partial\phi_k(x)),$$

    其中 $\partial\phi_k(x)$ 是**次微分**（subdifferential，见[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)），$\operatorname{dist}(0,\partial\phi_k(x))=\inf\{\|g\|_2:g\in\partial\phi_k(x)\}$。特别地，只要 $\operatorname{dist}(0,\partial\phi_k(x^{k+1}))\le\sqrt{\alpha/\sigma_k}\,\varepsilon_k$，$x^{k+1}$ 就满足定义 4.1 的不精确条件。

??? note "证明"
    **要证**：$\phi_k$ 为 $\alpha$-强凸时，对任意 $x$ 与 $g\in\partial\phi_k(x)$ 有 $\phi_k(x)-\inf\phi_k\le\frac{1}{2\alpha}\|g\|_2^2$；对 $g$ 取下确界得距离形式，再代入 $\operatorname{dist}\le\sqrt{\alpha/\sigma_k}\,\varepsilon_k$ 得定义 4.1 的条件。

    **已知**：$\phi_k=L_{\sigma_k}(\cdot,\mu^k)$ 为 $\alpha$-强凸，即对一切 $y$ 与 $g\in\partial\phi_k(x)$ 有 $\phi_k(y)\ge\phi_k(x)+g^\top(y-x)+\frac{\alpha}{2}\|y-x\|_2^2$；定义 4.1 的不精确条件。

    **第一步（对 $y$ 求极小）。** $y$ 自由，取它能使下界最紧；而 $x$ 与 $g$ 给定，化成 $g$ 的表达式后才能再对 $g$ 优化。

    右端关于 $y$ 的凸二次函数梯度为 $g+\alpha(y-x)$，在 $y=x-g/\alpha$ 处取最小，代入得 $\phi_k(x)-g^\top g/\alpha+\frac{\alpha}{2}\cdot\frac{\|g\|_2^2}{\alpha^2}=\phi_k(x)-\frac{1}{2\alpha}\|g\|_2^2$。故对一切 $y$ 有 $\phi_k(y)\ge\phi_k(x)-\frac{1}{2\alpha}\|g\|_2^2$，左边取下确界得 $\inf\phi_k\ge\phi_k(x)-\frac{1}{2\alpha}\|g\|_2^2$。

    **第二步（对 $g$ 取下确界）。** 上式即 $\phi_k(x)-\inf\phi_k\le\frac{1}{2\alpha}\|g\|_2^2$，对每个 $g\in\partial\phi_k(x)$ 成立；右边对 $g$ 取最小，就是把 $\|g\|_2$ 换成 $\operatorname{dist}(0,\partial\phi_k(x))$。

    **第三步（代入可验证的判据）。** 取 $x=x^{k+1}$ 并设 $\operatorname{dist}(0,\partial\phi_k(x^{k+1}))\le\sqrt{\alpha/\sigma_k}\,\varepsilon_k$，则 $\phi_k(x^{k+1})-\inf\phi_k\le\frac{1}{2\alpha}\cdot\frac{\alpha}{\sigma_k}\varepsilon_k^2=\varepsilon_k^2/(2\sigma_k)$，正是定义 4.1 要求的那条。

    **结论**：强凸性把不可验证的「到最优值的间隙」换成可计算的「到次微分的距离」，于是定义 4.1 可以用一个停机准则来检查。$\square$

这个判据把停机阈值取为 $\sqrt{\alpha/\sigma_k}\,\varepsilon_k$：$\alpha$ 越大、$\sigma_k$ 越小，允许的次微分距离越松。

## 5. 收敛性与速率

有了不精确条件，就可以陈述 ALM 的收敛性。下面这条结论只保证聚点性质，不给出速率。

!!! abstract "定理（Slater 条件下的收敛性）"
    设 $\{x^k\}$、$\{\mu^k\}$ 由定义 3.1 的迭代格式（$\sigma_k\uparrow\sigma_\infty$）生成，$x^{k+1}$ 满足定义 4.1 的不精确条件。若问题满足 Slater 约束品性，则 $\{\mu^k\}$ 有界且收敛到对偶问题的一个最优解 $\mu^\ast$。若还存在 $\gamma$ 使下水平集 $\{x\in\mathbb{R}^n:f(x)\le\gamma\}$ 非空有界，则 $\{x^k\}$ 也有界，并且它的所有聚点都是原问题的最优解。

定理要求 $\sigma_k\uparrow\sigma_\infty$，即罚因子有有限上界；可行性由乘子承担，不需要像二次罚函数法那样把 $\sigma$ 推向无穷。

Slater 条件保证强对偶，下水平集有界保证原始序列有界；两者合起来把乘子的有界性与原始聚点的最优性接上。定理只保证聚点性质，没有给出收敛速率：乘子更新本质上只看对偶一阶信息，乘子序列通常只有线性收敛。若对偶函数光滑且乘子已足够准确，子问题解得更精、$\sigma$ 不再增大时，才可能观察到超线性。

!!! note "注（Slater 条件是充分而非必要条件）"
    Slater 条件只是强对偶的充分条件，不是必要条件；若它失效，对偶间隙可能为正，乘子序列未必有界，本页的收敛结论不能使用。

## 例题

!!! example "例 1（不等式约束下的线性收敛）"
    用 ALM 解 $\min\frac12(x-3)^2$ s.t. $x\le1$，取 $\sigma=1$、$\mu^0=0$，写出 $x^k$、$\mu^k$ 的通项，并说明松弛变量一直是零。

??? note "解答"
    **求解**：记 $c(x)=x-1$。原问题的 KKT 条件 $x-3+\mu=0$、$\mu(x-1)=0$、$\mu\ge0$ 给出 $x^\ast=1$、$\mu^\ast=2$。设 $\mu+\sigma c>0$（下面会看到它在解处自动成立），梯度条件 $(x-3)+\mu+\sigma(x-1)=0$ 给出 $x=\frac{3+\sigma-\mu}{1+\sigma}$；$\sigma=1$ 时 $x^{k+1}=\frac{4-\mu^k}{2}$，违反度 $c(x^{k+1})=\frac{2-\mu^k}{2}>0$，故 $\mu^{k+1}=\max\{0,\mu^k+c(x^{k+1})\}=\frac{\mu^k+2}{2}$。

    与不动点 $\mu^\ast=2$ 相减得 $\mu^{k+1}-2=\frac{\mu^k-2}{2}$，故 $\mu^k=2-2^{1-k}$、$x^k=1+2^{-(k-1)}$、$c(x^k)=2^{-(k-1)}$。罚因子一直是 $1$，违反度按 $1/2$ 的比例趋于零。

    再由引理 2.1，第 $k$ 步的松弛变量是 $s^k=\max\{-\mu^{k-1}/\sigma-c(x^k),0\}$，而 $\mu^{k-1}+c(x^k)=\frac{\mu^{k-1}+2}{2}>0$，故 $s^k=0$ 对一切 $k$ 成立，全部违反度都由乘子承担。

    **结论**：$x^k\to1$、$\mu^k\to2$，线性收敛比为 $1/2$，且 $(x^\ast,\mu^\ast)=(1,2)$ 正是原问题的最优解与乘子。$\square$

!!! example "例 2（把不可验证的间隙换成可算的判据）"
    某一步的子问题是 $\phi_k(x)=4(x-1)^2$，罚因子 $\sigma_k=2$，容差 $\varepsilon_k=0.1$。判断 $x=1.02$ 与 $x=1.03$ 是否满足定义 4.1 的不精确条件，并用命题 4.1 的判据复核。

??? note "解答"
    **求解**：定义 4.1 要求 $\phi_k(x)-\inf\phi_k\le\varepsilon_k^2/(2\sigma_k)=0.01/4=0.0025$，而 $\inf\phi_k=0$、$\phi_k(x)=4(x-1)^2$。$x=1.02$ 的间隙为 $4\cdot0.0004=0.0016\le0.0025$，满足；$x=1.03$ 的间隙为 $4\cdot0.0009=0.0036>0.0025$，不满足。

    用命题 4.1 复核：$\phi_k$ 是 $\alpha=8$ 强凸的，判据为 $\operatorname{dist}(0,\partial\phi_k(x))=8\lvert x-1\rvert\le\sqrt{8/2}\cdot0.1=0.2$，即 $\lvert x-1\rvert\le0.025$。$x=1.02$ 给出 $0.16\le0.2$，通过；$x=1.03$ 给出 $0.24>0.2$，被拒。

    **结论**：$1.02$ 满足、$1.03$ 不满足，两个判据结论一致；而且这个界在二次函数上是紧的，$\frac{1}{2\alpha}(8\lvert x-1\rvert)^2$ 在 $x=1.02$ 处恰好等于 $0.0016$。$\square$

## 习题

1. 某个不等式约束满足 $\mu_i^k=0$、$c_i(x^{k+1})=-2$、$\sigma_k=1$，用命题 2.1 求 $\mu_i^{k+1}$ 与 $s_i^{k+1}$，并验证互补松弛。
2. 说明乘子恒取零时定义 3.1 退化为不等式约束的二次罚函数 $\frac{\sigma}{2}\sum_i\big(\max\{c_i(x),0\}\big)^2$，并据此解释为什么「罚因子必须趋于无穷」的困难对不等式约束同样存在。

??? note "习题答案"
    **1.** $\mu_i^{k+1}=\max\{0+1\cdot(-2),0\}=0$；$s_i^{k+1}=\max\{-0/1-(-2),0\}=2$。于是 $\mu_i^{k+1}s_i^{k+1}=0$，约束不活跃、乘子仍为零，与互补松弛一致。

    **2.** 取 $\mu_i=0$ 时 $\frac{\sigma}{2}\big[(\max\{c_i,0\})^2-0\big]=\frac{\sigma}{2}(c_i^+)^2$，正是把 $c_i^+$ 当作等式约束的二次罚项，其中 $c_i^+=\max\{c_i(x),0\}$。于是约束活跃时违反度只能按 $1/\sigma_k$ 衰减，只有 $\sigma_k\to+\infty$ 才能压到零，困难与等式情形相同。

## 相关页面

- 概览：[增广拉格朗日函数法](alm.md)
- 同组：[二次罚函数与乘子更新](alm-penalty-multiplier.md)、[基追踪与对偶视角](alm-basis-pursuit-dual.md)
- 先修：[最优性条件](optimality.md)、[对偶理论](duality.md)
- 后续：[对偶算法](dual-algorithms.md)、[交替方向乘子法](admm.md)
- 求解子问题：[梯度类方法与加速](gradient-accelerated.md)、[牛顿法](newton.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)
