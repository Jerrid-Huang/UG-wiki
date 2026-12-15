# 假设检验

点估计回答「参数是多少」，假设检验回答「数据是否支持关于参数的某个断言」。它把关于总体的断言分成互补的原假设与备择假设，先用拒绝域作出判决，再用功效函数、水平与无偏性评价这个判决，并以似然比、Bayes 后验、并-交与交-并等办法构造检验；Neyman–Pearson 引理与单调似然比给出最优性的边界，$p$ 值与损失函数则把二元判决转成连续证据和可比较的代价。

!!! tip "前置与后续"
    前置：样本、统计量与抽样分布见[统计推断](../probability/statistical-inference.md)，似然函数与最大似然估计见[点估计：矩估计与最大似然](estimation-mle.md)，充分统计量与因子分解定理见[充分统计量与 Cramér–Rao 下界](sufficiency-crlb.md)。
    后续：检验与置信集的对偶、区间估计见[区间估计](interval-estimation.md)；大样本下统计量的分布见[大样本理论](asymptotic-theory.md)；用重抽样估计 $p$ 值与功效见[蒙特卡罗方法](../../ml/monte-carlo.md)。

## 1. 假设、检验与拒绝域

点估计只给出参数大约是多少，并不作对错裁决；假设检验则把关于总体的陈述分成两个互补的假设，并指定在哪些样本下拒绝哪一个。判据可以写成拒绝域，也可以写成只取 $0$、$1$ 的检验函数，后续所有构造与评价都在这个框架内进行。

!!! abstract "定义 1.1（原假设与备择假设）"
    设总体的分布由参数 $\theta\in\Theta$ 决定。关于 $\theta$ 的陈述称为**假设**（hypothesis）。把 $\Theta$ 分成互补的两部分 $\Theta_0$ 与 $\Theta_0^c$，称 $H_0:\theta\in\Theta_0$ 为**原假设**（null hypothesis），$H_1:\theta\in\Theta_0^c$ 为**备择假设**（alternative hypothesis）。若 $\Theta_0$ 只含一个点，称 $H_0$ 为**简单假设**（simple hypothesis），否则称为**复合假设**（composite hypothesis）；对 $H_1$ 同样区分。

!!! abstract "定义 1.2（检验、拒绝域与检验统计量）"
    一个**假设检验**（test）是规定哪些样本值拒绝 $H_0$ 的法则。使检验拒绝 $H_0$ 的样本值集合 $R$ 称为**拒绝域**（rejection region），其补集 $R^c$ 称为**接受域**（acceptance region）。试验者常先取样本函数 $W(X)$ 作为**检验统计量**（test statistic），再令 $R=\{x:W(x)\in B\}$；拒绝域的示性函数 $\varphi(x)=\mathbf{1}_{R}(x)$ 称为**检验函数**（test function），允许 $\varphi$ 在边界取 $0$ 与 $1$ 之间的值即允许随机化检验。

两类错误与此相关：真值在 $\Theta_0$ 却拒绝 $H_0$ 是第一类错误，真值在 $\Theta_0^c$ 却不拒绝 $H_0$ 是第二类错误。把希望数据支持的断言放在 $H_1$（研究假设），再用小水平限制错误拒绝它的概率，是实践中最常见的安排。

## 2. 检验的构造：似然比、Bayes 与并-交

给定假设之后，第一步是造出检验统计量并把拒绝域写成可计算的形式。似然比比较无约束与受约束的最大似然，Bayes 方法比较两个后验概率，并-交与交-并方法把复杂假设拆成若干简单假设再组合。它们只给出检验的形式，其中的常数还要在评价阶段按水平选定。

!!! abstract "定义 2.1（似然比检验）"
    设 $X_1,\dots,X_n$ 的联合密度或概率质量函数为 $L(\theta\mid x)=\prod_{i=1}^n f(x_i\mid\theta)$，$\Theta_0\subset\Theta$。检验 $H_0:\theta\in\Theta_0$ 对 $H_1:\theta\in\Theta_0^c$ 的**似然比统计量**（likelihood ratio statistic）为
    
    $$\lambda(x)=\frac{\sup_{\theta\in\Theta_0}L(\theta\mid x)}{\sup_{\theta\in\Theta}L(\theta\mid x)}.$$
    
    因 $\Theta_0\subset\Theta$，有 $0\le\lambda(x)\le1$；当无约束与受约束极大似然估计 $\hat\theta$、$\hat\theta_0$ 存在时，$\lambda(x)=L(\hat\theta_0\mid x)/L(\hat\theta\mid x)$。拒绝域形如 $\{x:\lambda(x)\le c\}$ 的检验称为**似然比检验**（likelihood ratio test，LRT），其中 $0\le c\le1$。

似然比小，说明备择一侧存在比所有原假设参数都更能解释样本的参数值；离散时分子是原假设下样本出现的最大概率，分母是全参数空间上的最大概率。下面的定理说明，若存在充分统计量，LRT 可以只在充分统计量上构造。

!!! abstract "定理 2.2（充分统计量下的 LRT 不变性）"
    设 $T(X)$ 是关于 $\theta$ 的充分统计量，其密度或概率质量函数为 $g(t\mid\theta)$。令 $\lambda^*(t)$ 为基于 $g$ 的 LRT 统计量，则对样本空间中的每个 $x$ 有 $\lambda^*(T(x))=\lambda(x)$。

??? note "证明"
    **要证**：基于 $T$ 与基于 $X$ 的似然比统计量逐点相等。
    
    **已知**：(1) 因子分解定理给出 $f(x\mid\theta)=g(T(x)\mid\theta)h(x)$，其中 $h(x)\ge0$ 不依赖 $\theta$；(2) $\lambda^*$ 由 $g$ 按定义 2.1 构造。
    
    **第一步**（代入并约去）：把 $L(\theta\mid x)=f(x\mid\theta)=g(T(x)\mid\theta)h(x)$ 代入 $\lambda(x)$。分子分母都有公共因子 $h(x)$，约去后得到
    
    $$\lambda(x)=\frac{\sup_{\theta\in\Theta_0}g(T(x)\mid\theta)}{\sup_{\theta\in\Theta}g(T(x)\mid\theta)}.$$
    
    **第二步**（识别为 $\lambda^*$）：右边正是以 $g$ 为似然、在点 $T(x)$ 处的定义式，即 $\lambda^*(T(x))$。
    
    **结论**：$\lambda(x)=\lambda^*(T(x))$，故 LRT 的拒绝域可只通过 $T(x)$ 表示。$\square$

Bayes 检验从先验 $\pi(\theta)$ 与后验 $\pi(\theta\mid x)$ 出发：当 $P(\theta\in\Theta_0\mid x)\ge P(\theta\in\Theta_0^c\mid x)$ 时接受 $H_0$，等价地拒绝域为 $\{x:P(\theta\in\Theta_0^c\mid x)>1/2\}$；若想更严格地防止错误拒绝，可把阈值提高到 $0.99$ 等。经典学派把 $\theta$ 看作固定值，后验概率对其不是频率意义上的错误概率。正态先验 $\mathcal{N}(\mu,\tau^2)$ 配合正态样本 $\mathcal{N}(\theta,\sigma^2)$ 时，接受 $H_0:\theta\le\theta_0$ 当且仅当后验均值不超过 $\theta_0$，即 $\bar x\le\theta_0+\sigma^2(\theta_0-\mu)/(n\tau^2)$。

!!! abstract "定义 2.3（并-交检验与交-并检验）"
    若 $H_0:\theta\in\Theta_0$ 可写成 $\Theta_0=\bigcap_{\gamma\in\Gamma}\Theta_\gamma$，且对每个 $H_{0\gamma}:\theta\in\Theta_\gamma$ 有拒绝域 $R_\gamma$，则**并-交检验**（union-intersection test，UIT）的拒绝域为 $\bigcup_{\gamma\in\Gamma}R_\gamma$：只要任何一个 $H_{0\gamma}$ 被拒绝就拒绝 $H_0$。若 $\Theta_0=\bigcup_{\gamma\in\Gamma}\Theta_\gamma$，则**交-并检验**（intersection-union test，IUT）的拒绝域为 $\bigcap_{\gamma\in\Gamma}R_\gamma$：只有所有 $H_{0\gamma}$ 都被拒绝才拒绝 $H_0$。当各 $R_\gamma=\{x:T_\gamma(x)>c\}$ 用同一临界值时，UIT 的统计量为 $\sup_\gamma T_\gamma(x)$；当 $R_\gamma=\{x:T_\gamma(x)\ge c\}$ 时，IUT 的统计量为 $\inf_\gamma T_\gamma(x)$。

冗余参数（nuisance parameter）出现在模型中却不直接是兴趣所在。检验正态均值而 $\sigma^2$ 未知时，LRT 仍可按定义计算：把 $\sigma^2$ 在 $\mu\le\mu_0$ 与全空间分别最大化后，所得检验等价于 $t$ 检验。LRT 的普适性正在于它不需要先消去冗余参数。

## 3. 功效函数、水平与无偏性

构造出检验的形式后，需要评价它在真值取不同位置时的表现。对一个拒绝域 $R$，关键是概率 $P_\theta(X\in R)$ 如何随 $\theta$ 变化：它在原假设范围内是犯第一类错误的概率，在备择范围内是功效。把这条函数压在一个水平之下，就得到可供比较的检验类。

!!! abstract "定义 3.1（功效函数、两类错误与功效）"
    拒绝域为 $R$ 的检验的**功效函数**（power function）为 $\beta(\theta)=P_\theta(X\in R)$。当 $\theta\in\Theta_0$ 时，$\beta(\theta)$ 是犯第一类错误的概率；当 $\theta\in\Theta_0^c$ 时，$1-\beta(\theta)$ 是犯第二类错误的概率，而 $\beta(\theta)$ 称为该点的**功效**（power）。

!!! abstract "定义 3.2（真实水平与水平）"
    设 $0\le\alpha\le1$。若 $\sup_{\theta\in\Theta_0}\beta(\theta)=\alpha$，称该检验为**真实水平 $\alpha$**（size $\alpha$）的检验；若 $\sup_{\theta\in\Theta_0}\beta(\theta)\le\alpha$，称其为**水平 $\alpha$**（level $\alpha$）的检验。真实水平为 $\alpha$ 的检验必是水平 $\alpha$ 的检验，反过来不一定成立；对离散分布或复合假设，常只能得到水平 $\alpha$ 而达不到真实水平 $\alpha$。

!!! abstract "定义 3.3（无偏检验）"
    若对每个 $\theta'\in\Theta_0^c$ 和每个 $\theta''\in\Theta_0$ 都有 $\beta(\theta')\ge\beta(\theta'')$，则称该检验是**无偏的**（unbiased）。也就是说，备择下的功效从不低于原假设下的功效。

固定样本量时，一般不能让两类错误同时任意小；常见做法是先把检验限制在水平 $\alpha$ 的类里，再在其中让备择处的 $\beta$ 尽可能大。试验者常取 $\alpha=0.01$、$0.05$、$0.10$：控制犯第一类错误的概率只保护原假设，若希望数据支持某个断言，应把它放在 $H_1$ 并用小 $\alpha$ 防止错误地支持它。另一些评价标准关注无偏性：若 $\beta$ 在 $\Theta_0$ 上不高于 $\Theta_0^c$，检验不会在备择处反而更不愿拒绝。

## 4. 最大功效检验：Neyman–Pearson、MLR 与 Karlin–Rubin

在水平 $\alpha$ 的检验类中，最理想的检验应在每个备择参数处都达到最大功效。Neyman–Pearson 引理先在简单假设对简单假设时给出这种检验的似然比形状；再借助充分统计量与单调似然比，把结论推广到单侧复合假设，得到 Karlin–Rubin 定理。

!!! abstract "定义 4.1（一致最优势检验）"
    设 $\mathcal{C}$ 是关于 $H_0:\theta\in\Theta_0$ 对 $H_1:\theta\in\Theta_0^c$ 的检验类。若 $\varphi\in\mathcal{C}$ 满足：对每个 $\theta\in\Theta_0^c$ 和每个 $\psi\in\mathcal{C}$ 都有 $\beta_\varphi(\theta)\ge\beta_\psi(\theta)$，则称 $\varphi$ 是 $\mathcal{C}$ 中的**一致最优势检验**（uniformly most powerful test，UMP）。当 $\mathcal{C}$ 取全体水平 $\alpha$ 检验时，就称其为水平 $\alpha$ 的 UMP 检验。

!!! abstract "定理 4.2（Neyman–Pearson 引理）"
    考虑 $H_0:\theta=\theta_0$ 对 $H_1:\theta=\theta_1$，相应的密度或概率质量函数为 $f(x\mid\theta_i)$，$i=0,1$。若存在 $k\ge0$ 与检验函数 $\varphi$ 满足：$f(x\mid\theta_1)>kf(x\mid\theta_0)$ 时 $\varphi(x)=1$，$f(x\mid\theta_1)<kf(x\mid\theta_0)$ 时 $\varphi(x)=0$，且 $\mathbb{E}_{\theta_0}\varphi(X)=\alpha$，则 $\varphi$ 是水平 $\alpha$ 的 UMP 检验。若 $k>0$，则每个水平 $\alpha$ 的 UMP 检验都必有 $\mathbb{E}_{\theta_0}\varphi(X)=\alpha$，并在 $\{f(\cdot\mid\theta_1)\ne kf(\cdot\mid\theta_0)\}$ 上几乎处处取相同形状。

??? note "证明"
    **要证**：任意水平 $\alpha$ 的检验 $\psi$ 在 $\theta_1$ 处的功效不超过 $\varphi$。
    
    **已知**：(1) 在 $f_1>kf_0$ 处 $\varphi=1$，在 $f_1<kf_0$ 处 $\varphi=0$；(2) $\mathbb{E}_{\theta_0}\varphi=\alpha$；(3) $0\le\psi\le1$ 且 $\mathbb{E}_{\theta_0}\psi\le\alpha$；(4) $k\ge0$。
    
    **第一步**（逐点比较）：按 $f_1-kf_0$ 的符号分三块。在 $f_1>kf_0$ 上 $(\varphi-\psi)(f_1-kf_0)=(1-\psi)(f_1-kf_0)\ge0$；在 $f_1<kf_0$ 上 $(\varphi-\psi)(f_1-kf_0)=-\psi(f_1-kf_0)\ge0$；在 $f_1=kf_0$ 上乘积为 $0$。故
    
    $$\int(\varphi-\psi)(f_1-kf_0)\,\mathrm{d}\mu\ge0.$$
    
    **第二步**（展开成期望）：上式左边等于 $\mathbb{E}_{\theta_1}\varphi-\mathbb{E}_{\theta_1}\psi-k(\mathbb{E}_{\theta_0}\varphi-\mathbb{E}_{\theta_0}\psi)$。由于 $\mathbb{E}_{\theta_0}\varphi=\alpha\ge\mathbb{E}_{\theta_0}\psi$ 且 $k\ge0$，移项即得 $\mathbb{E}_{\theta_1}\varphi\ge\mathbb{E}_{\theta_1}\psi$。
    
    **结论**：$\varphi$ 最优势；若 $\psi$ 也达到同样功效且 $k>0$，则两步中的不等式都取等，迫使 $\mathbb{E}_{\theta_0}\psi=\alpha$，且 $\psi$ 与 $\varphi$ 在 $f_1\ne kf_0$ 上几乎处处一致。$\square$

!!! abstract "推论 4.3（充分统计量版本的 NP 检验）"
    若 $T$ 关于 $\theta$ 充分，$g(t\mid\theta_i)$ 是 $T$ 的密度，且基于 $T$ 的拒绝域 $S$ 满足 $g(t\mid\theta_1)>kg(t\mid\theta_0)$ 时 $t\in S$、$g(t\mid\theta_1)<kg(t\mid\theta_0)$ 时 $t\in S^c$ 以及 $\Pr_{\theta_0}(T\in S)=\alpha$，则 $S$ 给出水平 $\alpha$ 的 UMP 检验。

??? note "证明"
    **要证**：基于 $T$ 的检验在原样本空间上满足定理 4.2 的条件。
    
    **已知**：因子分解 $f(x\mid\theta_i)=g(T(x)\mid\theta_i)h(x)$，$h(x)\ge0$；关于 $g$ 的条件如题设。
    
    **第一步**（乘非负因子）：在 $g(T(x)\mid\theta_1)>kg(T(x)\mid\theta_0)$ 的点，两边乘以 $h(x)\ge0$ 得 $f(x\mid\theta_1)>kf(x\mid\theta_0)$，故 $x$ 落入 $R=\{x:T(x)\in S\}$；小于号同理。
    
    **第二步**（核对水平）：$\Pr_{\theta_0}(X\in R)=\Pr_{\theta_0}(T(X)\in S)=\alpha$。
    
    **结论**：$R$ 满足定理 4.2，故检验为水平 $\alpha$ 的 UMP。$\square$

!!! abstract "定义 4.4（单调似然比）"
    设 $T$ 的分布族为 $\{g(t\mid\theta):\theta\in\Theta\}$。若对每个 $\theta_2>\theta_1$，比值 $g(t\mid\theta_2)/g(t\mid\theta_1)$ 在 $\{t:g(t\mid\theta_1)>0\text{ 或 }g(t\mid\theta_2)>0\}$ 上是 $t$ 的非降函数（约定 $c/0=\infty$，$c>0$），则称该族**关于 $\theta$ 具有单调似然比**（monotone likelihood ratio，MLR）。指数族 $g(t\mid\theta)=h(t)c(\theta)\mathrm{e}^{w(\theta)t}$ 中只要 $w(\theta)$ 非降就具有 MLR；正态均值（方差已知）、泊松、二项分布都属于这种情形。

!!! abstract "定理 4.5（Karlin–Rubin 定理）"
    考虑 $H_0:\theta\le\theta_0$ 对 $H_1:\theta>\theta_0$。设 $T$ 是关于 $\theta$ 的充分统计量且 $\{g(t\mid\theta)\}$ 关于 $\theta$ 具有 MLR。对任意 $t_0$，检验「$T>t_0$ 时拒绝 $H_0$」是水平 $\alpha=\Pr_{\theta_0}(T>t_0)$ 的 UMP 检验。对称地，若检验问题为 $H_0:\theta\ge\theta_0$ 对 $H_1:\theta<\theta_0$，则「$T<t_0$ 时拒绝」是水平 $\alpha=\Pr_{\theta_0}(T<t_0)$ 的 UMP 检验。

??? note "证明"
    **要证**：对任意 $\theta'>\theta_0$ 和任意水平 $\alpha$ 的检验 $\psi$，有 $\beta(\theta')\ge\beta_\psi(\theta')$，其中 $\beta(\theta)=\Pr_\theta(T>t_0)$。
    
    **已知**：(1) 族具有 MLR，故对 $\theta_2>\theta_1$ 有 $g(t\mid\theta_2)/g(t\mid\theta_1)$ 关于 $t$ 非降；(2) 由 MLR，$\beta(\theta)$ 关于 $\theta$ 非降；(3) 任取 $\theta'>\theta_0$。
    
    **第一步**（定水平）：由 $\beta$ 非降，$\sup_{\theta\le\theta_0}\beta(\theta)=\beta(\theta_0)=\Pr_{\theta_0}(T>t_0)=\alpha$。
    
    **第二步**（套用充分统计量 NP）：对简单问题 $H_0':\theta=\theta_0$ 对 $H_1':\theta=\theta'$，MLR 说明 $g(t\mid\theta')/g(t\mid\theta_0)$ 非降，故某个常数 $k'$ 使 $T>t_0$ 等价于 $g(t\mid\theta')>k'g(t\mid\theta_0)$（重合点按随机化处理）。由推论 4.3，该检验是水平 $\alpha$ 的 UMP。而水平 $\alpha$ 的 $\psi$ 满足 $\beta_\psi(\theta_0)\le\alpha$，故 $\beta(\theta')\ge\beta_\psi(\theta')$。
    
    **结论**：$\theta'$ 任意，故检验为水平 $\alpha$ 的 UMP；$T<t_0$ 的一侧把 $\theta$ 变为 $-\theta$ 同理。$\square$

双侧问题通常没有 UMP。以方差已知的正态均值为例，$H_0:\theta=\theta_0$ 对 $H_1:\theta\ne\theta_0$。对任意给定的 $\theta_1<\theta_0$，低尾检验 $\bar X<\theta_0-z_\alpha\sigma/\sqrt n$ 在该点达到最高功效；若 UMP 存在，它必须就是这个低尾检验。但取 $\theta_2>\theta_0$，高尾检验在该点的功效严格高于低尾检验，矛盾。把检验类缩小到无偏检验后，双侧 $t$ 检验（拒绝域 $|T|>t_{n-1,1-\alpha/2}$）是 UMP 无偏的。

## 5. 并-交与交-并检验的真实水平、$p$ 值

UIT 与 IUT 的构造虽然直接，但它们的真实水平并不自动等于各个构件检验的水平。下面的定理给出 UIT 与 IUT 的水平上界，并说明 IUT 何时恰好达到上界。随后 $p$ 值把一个固定水平下的二元判决换成连续的证据尺度。

!!! abstract "定理 5.1（UIT 的真实水平上界）"
    设 $H_0:\theta\in\Theta_0=\bigcap_{\gamma\in\Gamma}\Theta_\gamma$，$\lambda_\gamma$ 是对 $H_{0\gamma}$ 的 LRT 统计量，$\lambda$ 是对 $H_0$ 的 LRT 统计量，并令 $T=\inf_{\gamma\in\Gamma}\lambda_\gamma$。则由 $\{T<c\}=\bigcup_\gamma\{\lambda_\gamma<c\}$ 定义的 UIT 满足：(a) $T(x)\ge\lambda(x)$；(b) 对每个 $\theta$，$\beta_T(\theta)\le\beta_\lambda(\theta)$；(c) 若全面 LRT 是水平 $\alpha$ 的检验，则 UIT 也是水平 $\alpha$ 的检验。

??? note "证明"
    **要证**：$T\ge\lambda$，从而 UIT 的功效不超过 LRT，水平也不超过 LRT。
    
    **已知**：对每个 $\gamma$ 有 $\Theta_0\subset\Theta_\gamma$；$\lambda_\gamma$ 与 $\lambda$ 按定义 2.1 取同分母 $\sup_\Theta L$。
    
    **第一步**（比较分子）：由 $\Theta_0\subset\Theta_\gamma$，$\sup_{\Theta_\gamma}L\ge\sup_{\Theta_0}L$，同除以 $\sup_\Theta L$ 得 $\lambda_\gamma(x)\ge\lambda(x)$。对所有 $\gamma$ 取下确界得 $T(x)\ge\lambda(x)$。
    
    **第二步**（传递到功效与水平）：于是 $\{x:T(x)<c\}\subset\{x:\lambda(x)<c\}$，取概率得 $\beta_T(\theta)\le\beta_\lambda(\theta)$；对 $\theta\in\Theta_0$ 取上确界得 $\sup_{\Theta_0}\beta_T\le\sup_{\Theta_0}\beta_\lambda\le\alpha$。
    
    **结论**：(a)(b)(c) 都成立。$\square$

!!! abstract "定理 5.2（IUT 的水平上界）"
    设 $H_0:\theta\in\Theta_0=\bigcup_{\gamma\in\Gamma}\Theta_\gamma$，$R_\gamma$ 是检验 $H_{0\gamma}:\theta\in\Theta_\gamma$ 的真实水平为 $\alpha_\gamma$ 的拒绝域。则拒绝域 $R=\bigcap_{\gamma\in\Gamma}R_\gamma$ 的 IUT 是水平 $\alpha=\sup_{\gamma\in\Gamma}\alpha_\gamma$ 的检验。

??? note "证明"
    **要证**：$\sup_{\theta\in\Theta_0}\Pr_\theta(X\in R)\le\alpha$。
    
    **已知**：(1) $\Theta_0=\bigcup_\gamma\Theta_\gamma$；(2) 对每个 $\gamma$，$\theta\in\Theta_\gamma$ 时 $\Pr_\theta(X\in R_\gamma)\le\alpha_\gamma$。
    
    **第一步**（落在一个分量里）：任取 $\theta\in\Theta_0$，则存在 $\gamma_0$ 使 $\theta\in\Theta_{\gamma_0}$。
    
    **第二步**（用交集包含于分量）：$\Pr_\theta(X\in R)\le\Pr_\theta(X\in R_{\gamma_0})\le\alpha_{\gamma_0}\le\alpha$。对 $\theta\in\Theta_0$ 取上确界即得结论。$\square$

!!! abstract "定理 5.3（IUT 真实水平恰为 $\alpha$ 的条件）"
    设 $H_0:\theta\in\Theta_0=\bigcup_{j=1}^k\Theta_j$，$R_j$ 是 $H_{0j}:\theta\in\Theta_j$ 的水平 $\alpha$ 检验的拒绝域。若对某个 $i$，存在序列 $\theta_l\in\Theta_i$ 使 $\lim_{l\to\infty}\Pr_{\theta_l}(X\in R_i)=\alpha$，且对每个 $j\ne i$ 有 $\lim_{l\to\infty}\Pr_{\theta_l}(X\in R_j)=1$，则 $R=\bigcap_{j=1}^k R_j$ 的 IUT 的真实水平等于 $\alpha$。

??? note "证明"
    **要证**：既 $\sup_{\Theta_0}\Pr_\theta(X\in R)\le\alpha$，又该上确界 $\ge\alpha$。
    
    **已知**：定理 5.2 已给上半；序列 $\theta_l\in\Theta_i\subset\Theta_0$ 的极限行为如题设。
    
    **第一步**（下界）：由 Bonferroni 不等式，$\Pr_{\theta_l}(X\in R)\ge\sum_{j=1}^k\Pr_{\theta_l}(X\in R_j)-(k-1)$。令 $l\to\infty$，右边趋向 $\alpha+(k-1)-(k-1)=\alpha$，故 $\sup_{\Theta_0}\Pr_\theta(X\in R)\ge\alpha$。
    
    **第二步**（合并）：与定理 5.2 的 $\le\alpha$ 合并，恰为 $\alpha$。
    
    **结论**：IUT 的尺寸为 $\alpha$，不是保守上界。$\square$

!!! abstract "定义 5.4（$p$ 值）"
    **$p$ 值**（$p$-value）$p(X)$ 是取值于 $[0,1]$ 的检验统计量，其小值支持 $H_1$。称 $p(X)$ 是**有效的**（valid），若对每个 $\theta\in\Theta_0$ 与每个 $0\le\alpha\le1$ 有 $\Pr_\theta(p(X)\le\alpha)\le\alpha$。于是「当且仅当 $p(X)\le\alpha$ 时拒绝 $H_0$」就是水平 $\alpha$ 的检验。

!!! abstract "定理 5.5（由尾概率构造有效 $p$ 值）"
    设 $W(X)$ 是检验统计量且其大值支持 $H_1$。对每个样本点 $x$ 定义 $p(x)=\sup_{\theta\in\Theta_0}\Pr_\theta(W(X)\ge W(x))$，则 $p(X)$ 是有效 $p$ 值。

??? note "证明"
    **要证**：对每个 $\theta\in\Theta_0$ 与 $\alpha\in[0,1]$，$\Pr_\theta(p(X)\le\alpha)\le\alpha$。
    
    **已知**：对固定 $\theta$，记 $p_\theta(x)=\Pr_\theta(W(X)\ge W(x))$，则 $p(x)=\sup_{\theta'\in\Theta_0}p_{\theta'}(x)\ge p_\theta(x)$。
    
    **第一步**（把 $p_\theta$ 写成分布函数）：设 $F_\theta$ 为 $-W(X)$ 的分布函数，则 $p_\theta(x)=F_\theta(-W(x))$，故 $p_\theta(X)=F_\theta(-W(X))$。概率积分变换说明 $F_\theta(-W(X))$ 的分布随机大于均匀分布，于是 $\Pr_\theta(p_\theta(X)\le\alpha)\le\alpha$。
    
    **第二步**（从 $p_\theta$ 到 $p$）：由 $\{p(X)\le\alpha\}\subset\{p_\theta(X)\le\alpha\}$，
    
    $$\Pr_\theta(p(X)\le\alpha)\le\Pr_\theta(p_\theta(X)\le\alpha)\le\alpha.$$
    
    **结论**：$p(X)$ 有效。$\square$

双侧 $t$ 检验取 $W=|\bar X-\mu_0|/(S/\sqrt n)$；由于 $H_0$ 下 $W$ 的分布不依赖冗余参数 $\sigma$，$p=2\Pr(T_{n-1}\ge W(x))$。单侧 $t$ 检验取 $W>0$ 的一侧，上确界在边界 $\mu=\mu_0$ 处达到，$p=\Pr(T_{n-1}\ge W(x))$；若 $W$ 的小值反而支持 $H_1$，把不等号反向。复合原假设下计算上确界可能困难，替代做法是在给定原假设下充分统计量 $S$ 的条件下计算条件概率 $p(x)=\Pr(W(X)\ge W(x)\mid S=S(x))$，它对离散模型尤其有用：两二项总体比较 $p_1>p_2$ 时，$S=S_1+S_2$ 在 $p_1=p_2$ 下充分，给定 $S=s$ 后 $S_1$ 服从超几何分布，由此得到 Fisher 精确检验。

## 6. 损失函数与风险

功效函数只看两类错误的概率，不看它们的代价是否相同。若错误拒绝的代价与错误接受的代价相差很大，用 0-1 损失衡量对错就不够；决策分析给每个错误赋一个损失，并用风险函数比较检验，功效函数仍会在其中扮演核心角色。

!!! abstract "定义 6.1（0-1 损失与广义 0-1 损失）"
    检验问题只有两个行动：接受 $H_0$ 记作 $a_0$，拒绝 $H_0$ 记作 $a_1$。**0-1 损失**定义为 $L(\theta,a_0)=1$ 当 $\theta\in\Theta_0^c$ 否则为 $0$，$L(\theta,a_1)=1$ 当 $\theta\in\Theta_0$ 否则为 $0$。**广义 0-1 损失**对两类错误赋不同代价：
    
    $$L(\theta,a_0)=\begin{cases}0,&\theta\in\Theta_0,\\ c_2,&\theta\in\Theta_0^c,\end{cases}\qquad L(\theta,a_1)=\begin{cases}c_1,&\theta\in\Theta_0,\\ 0,&\theta\in\Theta_0^c,\end{cases}$$
    
    其中 $c_1>0$ 是错误拒绝 $H_0$ 的代价，$c_2>0$ 是错误接受 $H_0$ 的代价；比较检验时起作用的是比值 $c_2/c_1$，取 $c_1=c_2$ 就还原为 0-1 损失。

!!! abstract "命题 6.2（风险函数与功效函数）"
    设检验 $\delta$ 的拒绝域为 $R$、功效函数为 $\beta(\theta)$。在 0-1 损失或广义 0-1 损失下，风险函数为
    
    $$R(\theta,\delta)=\begin{cases}c_1\beta(\theta),&\theta\in\Theta_0,\\ c_2(1-\beta(\theta)),&\theta\in\Theta_0^c,\end{cases}$$
    
    而对一般损失函数 $L(\theta,a_0),L(\theta,a_1)$，有 $R(\theta,\delta)=L(\theta,a_0)(1-\beta(\theta))+L(\theta,a_1)\beta(\theta)$。

??? note "证明"
    **要证**：上述风险公式。
    
    **已知**：$\beta(\theta)=\Pr_\theta(\delta(X)=a_1)$，故 $\Pr_\theta(\delta(X)=a_0)=1-\beta(\theta)$。
    
    **第一步**（按 $\theta$ 所在区域取损失）：若 $\theta\in\Theta_0$，只有 $\delta(X)=a_1$ 时有损失 $c_1$，故 $R=c_1\beta(\theta)$；若 $\theta\in\Theta_0^c$，只有 $\delta(X)=a_0$ 时有损失 $c_2$，故 $R=c_2(1-\beta(\theta))$。
    
    **第二步**（一般情形）：对 $L(\theta,a_0)$ 与 $L(\theta,a_1)$ 加权求和，即得 $R=L(\theta,a_0)(1-\beta)+L(\theta,a_1)\beta$。
    
    **结论**：功效函数决定风险；在 $\Theta_0$ 与 $\Theta_0^c$ 的分界处两类损失切换，$c_1\ne c_2$ 时风险可以在这点发生跳变。$\square$

损失函数也可以按偏离方向加权：检验 $H_0:\theta\ge\theta_0$ 对 $H_1:\theta<\theta_0$ 时，让错误拒绝 $H_1$ 的代价随 $\theta-\theta_0$ 增大，可设 $L(\theta,a_1)=c(\theta-\theta_0)^2$；这类风险仍可写成 $L(\theta,a_0)(1-\beta)+L(\theta,a_1)\beta$。在给定损失后，可比较不同检验的风险，或像极小极大原则那样控制风险的最大值；这也从决策角度说明为什么仅报告「拒绝/不拒绝」不够，应同时报告功效或 $p$ 值。

## 例题

!!! example "例 1.1（正态均值的似然比检验）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal{N}(\theta,1)$，检验 $H_0:\theta=\theta_0$ 对 $H_1:\theta\ne\theta_0$。求 LRT 统计量与水平 $\alpha$ 的拒绝域。

??? note "解答"
    $\theta$ 的无约束 MLE 是 $\bar X$，受约束 MLE 是 $\theta_0$。于是
    
    $$\lambda(x)=\frac{L(\theta_0\mid x)}{L(\bar x\mid x)}=\exp\Big[-\frac{n(\bar x-\theta_0)^2}{2}\Big].$$
    
    $\lambda(x)$ 关于 $(\bar x-\theta_0)^2$ 递减，故拒绝域 $\lambda(x)\le c$ 等价于 $|\bar x-\theta_0|\ge\sqrt{-2\log c/n}$。在 $H_0$ 下 $\sqrt n(\bar X-\theta_0)\sim\mathcal{N}(0,1)$，取临界值 $z_{1-\alpha/2}$ 使 $P(|Z|\ge z_{1-\alpha/2})=\alpha$，得到拒绝域
    
    $$\Big|\frac{\bar x-\theta_0}{1/\sqrt n}\Big|\ge z_{1-\alpha/2}.$$
    
    这就是水平 $\alpha$ 的双侧 $z$ 检验，其真实水平恰为 $\alpha$。$\square$

!!! example "例 2.1（二项分布的功效与检验的选择）"
    设 $X\sim\mathrm{Binomial}(5,\theta)$，检验 $H_0:\theta\le1/2$ 对 $H_1:\theta>1/2$。比较两个检验：检验一在 $X=5$ 时拒绝；检验二在 $X\ge3$ 时拒绝。求各自的真实水平与 $\theta=0.8$ 处的功效。

??? note "解答"
    检验一：$\beta_1(\theta)=\Pr_\theta(X=5)=\theta^5$，故真实水平 $\sup_{\theta\le0.5}\theta^5=(1/2)^5\approx0.0312$，功效 $\beta_1(0.8)=0.8^5\approx0.328$。
    
    检验二：$\beta_2(\theta)=\sum_{x=3}^5\binom{5}{x}\theta^x(1-\theta)^{5-x}$，在 $\theta\le0.5$ 上递增，故真实水平 $\beta_2(0.5)$。计算得 $P_{0.5}(X\ge3)=(10+5+1)/32=0.5$，功效 $\beta_2(0.8)=0.942$。
    
    检验一水平低但功效也低，检验二功效高却把第一类错误概率推到 $0.5$。选择哪一个取决于研究者能接受哪种错误结构；若要同时控制水平又提高功效，应增大样本量。$\square$

!!! example "例 3.1（双侧 $t$ 检验的 $p$ 值）"
    正态总体取 $n=16$，样本给出 $\bar x=10.6$、$s=1.2$。检验 $H_0:\mu=10$ 对 $H_1:\mu\ne10$。求检验统计量、$p$ 值与 $\alpha=0.05$ 下的结论。

??? note "解答"
    方差未知时 $\mu$ 的 LRT 拒绝域为 $|\bar x-\mu_0|/(s/\sqrt n)$ 过大；在 $H_0$ 下该统计量服从 $t_{n-1}$。这里
    
    $$t=\frac{10.6-10}{1.2/4}=2.00,\qquad p=2\Pr(T_{15}\ge2.00)\approx0.064.$$
    
    因为 $p\approx0.064>0.05$，所以在 $\alpha=0.05$ 下不拒绝 $H_0$；若取 $\alpha=0.10$ 则拒绝。$p$ 值把结论写成连续尺度，读者可自己选择显著性水平。$\square$

## 习题

1. 设 $X\sim\mathrm{Poisson}(\lambda)$，检验 $H_0:\lambda\le1$ 对 $H_1:\lambda>1$。观测到 $X=3$，求 $p$ 值，并据此在 $\alpha=0.05$ 下作结论。
2. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal{N}(0,\sigma^2)$，检验 $H_0:\sigma=\sigma_0$ 对 $H_1:\sigma=\sigma_1$，其中 $\sigma_0<\sigma_1$。求水平 $\alpha$ 的最大功效检验的拒绝域。
3. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal{N}(\theta,\sigma^2)$，$\sigma^2$ 已知，先验 $\theta\sim\mathcal{N}(\mu,\tau^2)$，检验 $H_0:\theta\le\theta_0$ 对 $H_1:\theta>\theta_0$。按「$P(\theta\in\Theta_0\mid x)\ge P(\theta\in\Theta_0^c\mid x)$ 时接受 $H_0$」的法则导出其拒绝域。

??? note "习题答案"
    **1.** 对 $H_0$ 取最不利的 $\lambda=1$（尾概率在 $\lambda\le1$ 上随 $\lambda$ 增大而增大），$p=\Pr_{\lambda=1}(X\ge3)=1-e^{-1}(1+1+1/2)\approx1-0.9197=0.0803$。因 $0.0803>0.05$，不拒绝 $H_0$。
    
    **2.** 密度之比为 $f_{\sigma_1}/f_{\sigma_0}=(\sigma_0/\sigma_1)^n\exp\big[\frac12(1/\sigma_0^2-1/\sigma_1^2)\sum x_i^2\big]$，因 $\sigma_1>\sigma_0$，它关于 $\sum x_i^2$ 递增，故由 Neyman–Pearson 引理，最优势检验在 $\sum X_i^2$ 过大时拒绝。在 $H_0$ 下 $\sum X_i^2/\sigma_0^2\sim\chi^2_n$，取 $c=\sigma_0^2\chi^2_{n,1-\alpha}$，拒绝域为 $\{\sum X_i^2>c\}$。
    
    **3.** 后验分布为 $\pi(\theta\mid\bar x)=\mathcal{N}\big((n\tau^2\bar x+\sigma^2\mu)/(n\tau^2+\sigma^2),\ \tau^2\sigma^2/(n\tau^2+\sigma^2)\big)$。后验对称，故 $P(\theta\le\theta_0\mid\bar x)\ge1/2$ 当且仅当后验均值 $\le\theta_0$，即 $n\tau^2\bar x+\sigma^2\mu\le\theta_0(n\tau^2+\sigma^2)$，整理得 $\bar x\le\theta_0+\sigma^2(\theta_0-\mu)/(n\tau^2)$；拒绝域为 $\bar x>\theta_0+\sigma^2(\theta_0-\mu)/(n\tau^2)$。

## 相关页面

- [统计推断](../probability/statistical-inference.md)：样本、统计量与统计推断全景。
- [点估计：矩估计与最大似然](estimation-mle.md)：似然函数、MLE 与渐近正态性。
- [充分统计量与 Cramér–Rao 下界](sufficiency-crlb.md)：因子分解定理与 Fisher 信息。
- [区间估计](interval-estimation.md)：置信集与检验的对偶、枢轴量法。
- [大样本理论](asymptotic-theory.md)：收敛方式与渐近分布背景。
- [概率论基础](../probability/foundations.md)：分布、条件分布与期望。
- [母函数、特征函数与极限定理](../probability/generating-functions.md)：中心极限定理。
- [蒙特卡罗方法](../../ml/monte-carlo.md)：用重抽样估计 $p$ 值与功效。