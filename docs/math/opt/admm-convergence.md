# ADMM 的收敛性

ADMM 每步只精确极小化一块，整体增广拉格朗日函数（augmented Lagrangian function）的单调性论证不能照搬，因此需要直接度量迭代点离 KKT 条件有多远。本页先把单步偏差浓缩成原始残差与对偶残差，再构造一个 Lyapunov 函数（Lyapunov function）并证明它每步至少下降一个平方，由此得到收敛定理、残差速率与实用的停止准则。收敛定理在第 2 节，残差速率在第 3 节，第 4 节把残差写成可计算的停止准则，并直接服务于 [ADMM 的应用与变体](admm-applications.md) 的自适应罚因子。

!!! tip "前置与后续"
    前置：[ADMM 的推导与迭代格式](admm-derivation.md) 的三步格式与记号，[最优性条件](optimality.md) 的 KKT 条件，[对偶理论](duality.md) 的 Slater 条件。
    后续：[ADMM 的应用与变体](admm-applications.md) 的线性化子问题与自适应罚因子。

## 1. 残差与单步最优性

ADMM 不再整体极小增广拉格朗日函数，因此先用两个可计算的残差度量单步迭代离 KKT 条件有多远。

本页讨论两块可分问题

$$\min_{x_1,x_2}\ f_1(x_1)+f_2(x_2)\quad\text{s.t.}\quad A_1x_1+A_2x_2=b.$$

其中 $f_i:\mathbb{R}^{n_i}\to\mathbb{R}\cup\{+\infty\}$ 是闭凸恰当函数（proper），$A_i\in\mathbb{R}^{m\times n_i}$，$b\in\mathbb{R}^m$，$x_i\in\mathbb{R}^{n_i}$；$\rho>0$ 为罚因子，$y\in\mathbb{R}^m$ 为等式乘子，$\tau>0$ 为步长，$\partial f_i$ 为次微分（subdifferential；定义见[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的定义 1.1）。记增广拉格朗日函数 $L_\rho(x_1,x_2,y)=f_1(x_1)+f_2(x_2)+y^\top(A_1x_1+A_2x_2-b)+\frac{\rho}{2}\|A_1x_1+A_2x_2-b\|_2^2$。给定初始点 $x_2^0$ 与乘子 $y^0$，三步迭代为

$$x_1^{k+1}=\arg\min_{x_1}L_\rho(x_1,x_2^k,y^k),\quad x_2^{k+1}=\arg\min_{x_2}L_\rho(x_1^{k+1},x_2,y^k),\quad y^{k+1}=y^k+\tau\rho\,(A_1x_1^{k+1}+A_2x_2^{k+1}-b). \tag{1}$$

!!! abstract "定义 1.1（原始残差与对偶残差）"
    对 $k\ge1$，定义**原始残差**（primal residual）与**对偶残差**（dual residual）
    
    $$r^k=A_1x_1^k+A_2x_2^k-b,\qquad s^k=A_1^\top A_2\,(x_2^{k-1}-x_2^k). \tag{2}$$
    
    $r^k$ 度量约束被违反多少，$s^k$ 度量 $x_2$ 子问题解与真实 KKT 条件的差。

下面的命题把单步迭代的偏差全部归到这两个量上。

!!! abstract "命题 1.1（单步迭代的近似 KKT 条件）"
    设 $\tau=1$，且两个子问题均被精确求解。则对每个 $k\ge1$，ADMM 的迭代点满足
    
    $$0\in\partial f_2(x_2^k)+A_2^\top y^k,\qquad 0\in\partial f_1(x_1^k)+A_1^\top\big(y^k+\rho A_2(x_2^{k-1}-x_2^k)\big).$$

??? note "证明"
    **要证**：对每个 $k\ge1$，$x_2^k$ 精确满足 $0\in\partial f_2(x_2^k)+A_2^\top y^k$，而 $x_1^k$ 只差一项 $\rho A_1^\top A_2(x_2^{k-1}-x_2^k)$：$0\in\partial f_1(x_1^k)+A_1^\top\big(y^k+\rho A_2(x_2^{k-1}-x_2^k)\big)$。
    
    **已知**：$\tau=1$；$x_1^k$ 极小化 $L_\rho(\cdot,x_2^{k-1},y^{k-1})$，$x_2^k$ 极小化 $L_\rho(x_1^k,\cdot,y^{k-1})$；由 (1)，$y^k=y^{k-1}+\rho(A_1x_1^k+A_2x_2^k-b)$。
    
    **第一步（$x_2$ 块的条件正好是 KKT 的样子）**：$x_2^k$ 的一阶条件是
    
    $$0\in\partial f_2(x_2^k)+A_2^\top\big[y^{k-1}+\rho(A_1x_1^k+A_2x_2^k-b)\big].$$
    
    由 (1)（$\tau=1$），方括号里恰是 $y^k$，第一个包含式成立。这一步用到交替的细节：$x_2^k$ 的子问题里放的是刚算出的 $x_1^k$，不是上一轮留下的旧值。
    
    **第二步（$x_1$ 块：把旧乘子换成新乘子）**：$x_1^k$ 的一阶条件是
    
    $$0\in\partial f_1(x_1^k)+A_1^\top\big[y^{k-1}+\rho(A_1x_1^k+A_2x_2^{k-1}-b)\big].$$
    
    它含的是旧乘子 $y^{k-1}$ 与旧点 $x_2^{k-1}$，与第一步不同形，必须显式换算。
    
    **第三步（相减消去 $y^{k-1}$）**：由 (1) 移项得 $y^{k-1}=y^k-\rho(A_1x_1^k+A_2x_2^k-b)$，代入第二步的方括号：
    
    $$y^k-\rho(A_1x_1^k+A_2x_2^k-b)+\rho(A_1x_1^k+A_2x_2^{k-1}-b)=y^k+\rho A_2(x_2^{k-1}-x_2^k),$$
    
    其中 $A_1x_1^k-b$ 两项相消，于是第二个包含式成立。
    
    **结论**：$x_2$ 块的条件精确成立，$x_1$ 块只差 $\rho A_1^\top A_2(x_2^{k-1}-x_2^k)=\rho s^k$；对照 KKT 条件，只需检测 $r^k$ 与 $s^k$ 是否同时趋于零。$\square$

因此 $\tau=1$ 时两个残差正好覆盖了单步的全部偏差；下面把它们装进 Lyapunov 函数。

## 2. 收敛假设与收敛定理

命题 1.1 只描述单步，要把 $r^k$ 与 $s^k$ 的趋于零升级为整条轨道的收敛，需要以下假设。

!!! abstract "假设 2.1（ADMM 的基本假设）"
    (i) $f_1,f_2$ 为闭凸恰当函数，每个 ADMM 子问题存在唯一解；(ii) 原问题的原始解集非空；(iii) Slater 条件成立，因而 KKT 条件是原问题最优性的充要条件。

原问题只有线性等式约束，Slater 条件在可行时自动成立，真正起作用的是 (i) 的唯一性与下面的列满秩条件。

!!! abstract "定理 2.1（ADMM 的收敛性）"
    在假设 2.1 下，进一步设 $A_1,A_2$ 列满秩。若步长 $\tau\in(0,(1+\sqrt5)/2)$，则由 (1) 生成的迭代点列 $\{(x_1^k,x_2^k,y^k)\}_{k\ge1}$ 收敛到原问题的一个 KKT 对 $(x_1^*,x_2^*,y^*)$。

??? note "证明"
    **要证**：在假设 2.1、$A_1,A_2$ 列满秩与 $\tau\in(0,(1+\sqrt5)/2)$ 下，迭代点列收敛到原问题的一个 KKT 对。
    
    **已知**：假设 2.1，故可取一个 KKT 对 $(x_1^*,x_2^*,y^*)$；$A_1,A_2$ 列满秩，记 $\sigma_i=\sigma_{\min}(A_i)>0$；迭代 (1)；由凸函数的次微分单调性（次梯度不等式相加），$u\in\partial f_i(x)$、$u'\in\partial f_i(x')$ 时 $(u-u')^\top(x-x')\ge0$。
    
    **第一步（取定 KKT 对，构造要单调下降的量）**：对 $k\ge1$ 记
    
    $$e_1^k=x_1^k-x_1^*,\qquad e_2^k=x_2^k-x_2^*,\qquad e_y^k=y^k-y^*,\qquad a^k=A_1e_1^k+A_2e_2^k=r^k,$$
    
    并令
    
    $$\Phi_k=\frac{1}{\tau\rho}\|e_y^k\|_2^2+\rho\|A_2e_2^k\|_2^2+\max(1-\tau,1-\tau^{-1})\,\rho\,\|a^k\|_2^2. \tag{3}$$
    
    它由乘子误差、第二块误差与原始残差三块加权平方组成；$e_1$ 只能通过 $a^k$ 间接出现，这是 $\Phi$ 不含 $\|e_1^k\|^2$ 的原因。
    
    **第二步（由子问题的一阶条件取次梯度）**：$x_1^k$ 极小化 $L_\rho(\cdot,x_2^{k-1},y^{k-1})$、$x_2^k$ 极小化 $L_\rho(x_1^k,\cdot,y^{k-1})$，故
    
    $$u^k=-A_1^\top\Big[y^k+(1-\tau)\rho\,a^k+\rho A_2(x_2^{k-1}-x_2^k)\Big]\in\partial f_1(x_1^k),\qquad v^k=-A_2^\top\big[y^k+(1-\tau)\rho\,a^k\big]\in\partial f_2(x_2^k).$$
    
    这里用了 $y^{k-1}=y^k-\tau\rho a^k$ 与 $A_1x_1^k+A_2x_2^{k-1}-b=a^k+A_2(x_2^{k-1}-x_2^k)$；$\tau=1$ 时两式退化为命题 1.1。
    
    **第三步（次微分单调性给出标量不等式）**：由 KKT 条件，$u^*=-A_1^\top y^*\in\partial f_1(x_1^*)$、$v^*=-A_2^\top y^*\in\partial f_2(x_2^*)$。把 $(u^k,v^k)$ 与 $(u^*,v^*)$ 作差并用单调性，得
    
    $$(e_y^k)^\top A_1e_1^k+(1-\tau)\rho\,(a^k)^\top A_1e_1^k+\rho\big(A_2(x_2^{k-1}-x_2^k)\big)^\top A_1e_1^k\le0,\qquad (e_y^k)^\top A_2e_2^k+(1-\tau)\rho\,(a^k)^\top A_2e_2^k\le0.$$
    
    两式相加并用 $\|a^k\|_2^2=(a^k)^\top A_1e_1^k+(a^k)^\top A_2e_2^k$，得
    
    $$(e_y^k)^\top a^k+(1-\tau)\rho\|a^k\|_2^2+\rho\big(A_2(x_2^{k-1}-x_2^k)\big)^\top A_1e_1^k\le0.$$
    
    另由 (1) 与原约束 $A_1x_1^*+A_2x_2^*=b$ 相减，误差满足
    
    $$e_y^{k+1}=e_y^k+\tau\rho\,a^{k+1}.$$
    
    **第四步（把 $\Phi_k-\Phi_{k+1}$ 整理成下降量）**：由递推 $\|e_y^k\|_2^2-\|e_y^{k+1}\|_2^2=-2\tau\rho\,(e_y^k)^\top a^{k+1}-\tau^2\rho^2\|a^{k+1}\|_2^2$，把第三步得到的标量不等式对指标 $k$ 与 $k+1$ 各用一次，连同 $\|A_2e_2^k\|_2^2-\|A_2e_2^{k+1}\|_2^2$ 代入 $\Phi_k-\Phi_{k+1}$，交叉项用 $2\xi^\top\eta\ge-\|\xi\|_2^2-\|\eta\|_2^2$ 吸收，整理得
    
    $$\Phi_k-\Phi_{k+1}\ \ge\ \min(\tau,1+\tau-\tau^2)\,\rho\,\|A_2(x_2^k-x_2^{k+1})\|_2^2+\min(1,1+\tau^{-1}-\tau)\,\rho\,\|a^{k+1}\|_2^2. \tag{4}$$
    
    **第五步（$\tau$ 的范围使右端非负）**：$1+\tau-\tau^2>0\iff\tau<(1+\sqrt5)/2$，而 $1+\tau^{-1}-\tau>0$ 两边乘 $\tau>0$ 后是同一个不等式。故 $\tau\in(0,(1+\sqrt5)/2)$ 时 (4) 右端非负，$\Phi_k$ 单调不增且 $\Phi_k\ge0$，于是 $\Phi_k\to\Phi_\infty$；沿 $k\ge1$ 累加 (4) 又得
    
    $$\sum_{k\ge1}\Big[\|A_2(x_2^k-x_2^{k+1})\|_2^2+\|a^{k+1}\|_2^2\Big]<+\infty. \tag{5}$$
    
    **第六步（残差趋于零，迭代点有界）**：非负项级数收敛，故通项趋于零：$A_2(x_2^k-x_2^{k+1})\to0$、$a^{k+1}\to0$。由 $\|A_2v\|_2\ge\sigma_2\|v\|_2$ 得 $x_2^k-x_2^{k+1}\to0$，且 $a^k=r^k\to0$。再由 $\Phi_k\le\Phi_1$ 得 $\|e_y^k\|_2$ 与 $\|A_2e_2^k\|_2$ 有界，从而 $e_2^k$ 有界；由 $a^k\to0$ 得 $A_1e_1^k=a^k-A_2e_2^k$ 有界，再用 $\|A_1v\|_2\ge\sigma_1\|v\|_2$ 得 $e_1^k$ 有界。
    
    **第七步（任一聚点都是 KKT 对）**：由第六步，迭代点列有界，取收敛子列 $(x_1^{k_j},x_2^{k_j},y^{k_j})\to(\hat x_1,\hat x_2,\hat y)$。在第二步的次梯度关系中令 $j\to\infty$：$a^{k_j}\to0$、$x_2^{k_j-1}-x_2^{k_j}\to0$，而次微分的图闭，故
    
    $$0\in\partial f_1(\hat x_1)+A_1^\top\hat y,\qquad 0\in\partial f_2(\hat x_2)+A_2^\top\hat y,$$
    
    再由 $r^{k_j}\to0$ 得 $A_1\hat x_1+A_2\hat x_2=b$。故每个聚点都是 KKT 对。
    
    **第八步（从聚点回到整序列）**：由第六步已有 $x_2^k-x_2^{k+1}\to0$ 与 $e_y^{k+1}-e_y^k=\tau\rho a^{k+1}\to0$，再由 $a^{k+1}-a^k\to0$ 与 $A_1,A_2$ 列满秩得 $x_1^k-x_1^{k+1}\to0$。于是迭代点列有界、相邻差趋于零、每个聚点是 KKT 对，且 $\Phi_k\to\Phi_\infty$；以标准的单调下降收尾即得整条序列收敛到原问题的一个 KKT 对。
    
    **结论**：迭代点列收敛到原问题的一个 KKT 对，且由 (2) 定义的残差满足 $r^k\to0$、$s^k\to0$。$\square$

这条定理把单步偏差升级为整条序列的收敛，代价是列满秩与步长上限，且不直接给出速率。

特别地 $r^k\to0$、$s^k\to0$，这正是第 4 节停止准则的合法性来源；多块情形不能照搬，见下面的警告。

!!! warning "多块情形没有收敛保证"
    把两块问题推广到 $N\ge3$ 块、逐块更新（多块 ADMM）时，上面的 Lyapunov 论证失效，且存在反例表明迭代可以发散；三块以上必须改用其他分裂或对偶化技巧，这是 ADMM 与增广拉格朗日函数法的关键差别。

## 3. 收敛率

一般凸问题下 ADMM 只有遍历意义下的 $\mathcal{O}(1/k)$ 速率：$k$ 步平均的原始残差、对偶残差与目标值间隙都是 $\mathcal{O}(1/k)$；若一块强凸、另一块梯度 Lipschitz，则可证线性收敛。

定理 2.1 的证明还给出一个更细的单步结论。

!!! abstract "命题 3.1（残差的 $\mathcal{O}(k^{-1/2})$ 速率）"
    在定理 2.1 的假设下，沿用其证明中的 $\Phi_1$，记 $c_2=\min(1,1+\tau^{-1}-\tau)$。则 $c_2>0$，且对任意 $K\ge2$，
    
    $$\min_{1\le j\le K}\|r^j\|_2\le\sqrt{\frac{\|r^1\|_2^2+\Phi_1/(\rho c_2)}{K}}=\mathcal{O}(K^{-1/2}).$$

??? note "证明"
    **要证**：$c_2>0$，且对任意 $K\ge2$ 有上式。
    
    **已知**：$\tau\in(0,(1+\sqrt5)/2)$ 故 $c_2>0$；$a^{k+1}=r^{k+1}$；$\Phi_k\ge0$；(4)。
    
    **第一步（沿 $k$ 累加 (4)）**：对 $k=1,\dots,K-1$ 求和，只保留 (4) 右端的第二项，得
    
    $$\Phi_1-\Phi_K\ge c_2\rho\sum_{j=2}^K\|r^j\|_2^2,$$
    
    故 $\sum_{j=2}^K\|r^j\|_2^2\le\Phi_1/(\rho c_2)$。加上 $j=1$ 的一项，得 $\sum_{j=1}^K\|r^j\|_2^2\le\|r^1\|_2^2+\Phi_1/(\rho c_2)$。
    
    **第二步（取平均）**：$\min_{1\le j\le K}\|r^j\|_2^2\le\frac1K\sum_{j=1}^K\|r^j\|_2^2\le\frac{\|r^1\|_2^2+\Phi_1/(\rho c_2)}{K}$，开方即得。
    
    **结论**：最好的那一步按 $\mathcal{O}(K^{-1/2})$ 趋于零。$\square$

平均把偶尔的大残差也摊平，代价是不对任何单步作保证；实用中不追究率，改用下一节的停止准则。

## 4. 停止准则

定理 2.1 保证残差趋零，但计算只能跑有限步，需要第 $k$ 步就能计算的停止准则。

!!! abstract "定义 4.1（残差停止准则）"
    取绝对阈值 $\epsilon^{\mathrm{abs}}>0$ 与相对阈值 $\epsilon^{\mathrm{rel}}>0$，定义
    
    $$\epsilon^{\mathrm{pri}}=\sqrt{m}\,\epsilon^{\mathrm{abs}}+\epsilon^{\mathrm{rel}}\max\{\|A_1x_1^k\|_2,\|A_2x_2^k\|_2,\|b\|_2\},$$
    
    $$\epsilon^{\mathrm{dual}}=\sqrt{n_1}\,\epsilon^{\mathrm{abs}}+\epsilon^{\mathrm{rel}}\|A_1^\top y^k\|_2.$$
    
    当
    
    $$\|r^k\|_2\le\epsilon^{\mathrm{pri}},\qquad \|s^k\|_2\le\epsilon^{\mathrm{dual}} \tag{6}$$
    
    同时成立时停机。

两个残差必须**同时**检查：只查 $r^k$ 会忽略对偶残差，只查 $s^k$ 会忽略原始残差。实用中还配合最小迭代次数（如 $k\ge10$）与最大迭代次数。

## 例题

!!! example "例题 1.1（为什么两个残差都要检查）"
    某次迭代得到 $\|r^k\|_2=0.354$、$s^k=(0,0)^\top$，且原始变量尚未到达最优解。取 $\epsilon^{\mathrm{pri}}=\epsilon^{\mathrm{dual}}=10^{-3}$，判断能否停机。

??? note "解答"
    由 (6)，$\|r^k\|_2=0.354\gg10^{-3}$，原始可行性不满足，不能停机；而 $s^k=0$ 已满足对偶判据。
    
    问题出在 (2)：$s^k$ 只度量 $x_2$ 的变化量。若 $x_2$ 连续两步没有变化（起始阶段的初值就可能如此），$s^k$ 暂时为零，但这并不表示乘子已经收敛。
    
    只查 $s^k$ 就会在这里误停；两个判据分别对应原始可行性与乘子的平稳性，缺一不可。

!!! example "例题 1.2（一步迭代的残差）"
    取 $A_1=A_2=1$、$b=0$、$f_1(x_1)=\frac12(x_1-1)^2$、$f_2(x_2)=\frac12x_2^2$、$\rho=1$、$\tau=1$，初值 $x_2^0=0$、$y^0=0$。求前两步的 $r^k$ 与 $s^k$，并说明迭代趋向最优解。

??? note "解答"
    最优性条件给 $x_1^*=0.5$、$x_2^*=-0.5$、$y^*=0.5$。由一阶条件，$x_1^{k+1}=(1-y^k-\rho(x_2^k-b))/(1+\rho)$、$x_2^{k+1}=(-y^k-\rho(x_1^{k+1}-b))/(1+\rho)$。
    
    $k=1$：$x_1^1=0.5$、$x_2^1=-0.25$，$r^1=x_1^1+x_2^1=0.25$，$y^1=0+0.25=0.25$，$s^1=x_2^0-x_2^1=0.25$。
    
    $k=2$：$x_1^2=0.5$、$x_2^2=-0.375$，$r^2=0.125$，$y^2=0.375$，$s^2=x_2^1-x_2^2=0.125$。
    
    两个残差都按 $1/2$ 缩小，$x_2^k\to-0.5$、$y^k\to0.5$，与定理 2.1 的收敛一致。本例中 $r^k=s^k$，但一般情形二者尺度不同，必须同时检查。

## 习题

1. 取 $\tau=1$，验证 (4) 的两个系数都等于 $1$，并沿 $k\ge1$ 累加证明

$$\sum_{k\ge1}\Big[\|A_2(x_2^k-x_2^{k+1})\|_2^2+\|r^{k+1}\|_2^2\Big]\le\frac{\Phi_1}{\rho}.$$

2. 说明当 $\tau\ge(1+\sqrt5)/2$ 时 (4) 右端的系数 $\min(\tau,1+\tau-\tau^2)$ 可能为负，从而第五步的单调性论证失效；取 $\tau=2$ 算出该系数。

??? note "习题答案"
    **1.** $\tau=1$ 时 $1+\tau-\tau^2=1$、$1+\tau^{-1}-\tau=1$，故两个系数都等于 $1$；又 $a^{k+1}=r^{k+1}$，代回 (4) 得 $\Phi_k-\Phi_{k+1}\ge\rho\|A_2(x_2^k-x_2^{k+1})\|_2^2+\rho\|r^{k+1}\|_2^2$。对 $k=1,\dots,K$ 求和，左端望远镜化为 $\Phi_1-\Phi_{K+1}\le\Phi_1$，右端每项非负，令 $K\to\infty$ 即得所证。
    
    **2.** $1+\tau-\tau^2>0\iff\tau<(1+\sqrt5)/2$。取 $\tau=2$，它满足 $\tau\ge(1+\sqrt5)/2\approx1.618$，且 $1+\tau-\tau^2=1+2-4=-1$，于是 $\min(\tau,-1)=-1<0$；右端可能为负，不能再由 (4) 推出 $\Phi_k$ 单调不增。

## 相关页面

- 本组：[交替方向乘子法](admm.md)（概览）、[ADMM 的推导与迭代格式](admm-derivation.md)、[ADMM 的应用与变体](admm-applications.md)
- 先修：[最优性条件](optimality.md)、[对偶理论](duality.md)、[凸函数](convex-functions.md)
- 对照：[增广拉格朗日函数法](alm.md) 的整体极小、[梯度类方法与加速](gradient-accelerated.md) 的收敛率
- 对偶视角：[对偶算法](dual-algorithms.md)
