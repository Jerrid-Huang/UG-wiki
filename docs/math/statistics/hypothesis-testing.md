# 假设检验

点估计回答「参数是多少」，假设检验回答「数据是否支持关于参数的某个断言」。它把参数空间分成互补的原假设与备择假设，先用拒绝域作出判决，再用功效函数、水平与无偏性评价判决；Neyman–Pearson 引理与单调似然比刻画最优检验，似然比检验、并-交与交-并检验给出构造，$p$ 值与损失则把二元判决转成证据尺度与可比较的代价。

!!! tip "前置与后续"
    前置：[随机样本的性质](random-sample.md)给出检验统计量的抽样分布，[点估计](estimation-mle.md)给出似然函数与极大似然估计。
    后续：[区间估计](interval-estimation.md)讨论检验与置信集的对偶，[大样本理论](asymptotic-theory.md)给出检验统计量的渐近分布。

## 1. 假设、拒绝域与两类错误

点估计给出参数的数值，却不判定数据是否与某个参数值相容。假设检验把参数空间切成互补的两部分，并规定哪些样本导致拒绝；后续的最优性、水平与 $p$ 值都建立在这个判决框架上。

!!! abstract "定义 1.1（原假设与备择假设）"
    设样本 $X_1,\dots,X_n$ 的联合分布由 $\theta\in\Theta$ 决定，$f(x\mid\theta)$ 为密度或概率质量函数。把 $\Theta$ 分成互补的两部分 $\Theta_0$ 与 $\Theta_0^c$，称 $H_0:\theta\in\Theta_0$ 为**原假设**（null hypothesis），$H_1:\theta\in\Theta_0^c$ 为**备择假设**（alternative hypothesis）。若 $\Theta_0$ 为单点集，称 $H_0$ 为**简单假设**（simple hypothesis），否则为**复合假设**（composite hypothesis）；对 $H_1$ 同样区分。定义不要求 $H_0$ 为真，也不要求 $\Theta_0$ 只含一个点。

!!! abstract "定义 1.2（检验、拒绝域与检验函数）"
    一个**假设检验**（test）是样本空间上的判决规则。记使检验拒绝 $H_0$ 的样本值集合为**拒绝域**（rejection region）$R$；若 $R=\{x:W(x)\in B\}$（$B$ 为实数集），称样本函数 $W(X)$ 为**检验统计量**（test statistic）。拒绝域的示性函数 $\varphi(x)=\mathbf{1}_{R}(x)$ 称为**检验函数**（test function）；允许 $\varphi(x)\in[0,1]$ 并以概率 $\varphi(x)$ 拒绝 $H_0$，即随机化检验。定义不要求 $R$ 由单个统计量的阈值给出，也不要求 $\varphi$ 只取 $0$、$1$。

!!! abstract "定理 1.1（检验函数与两类错误）"
    设 $\varphi$ 为检验函数，定义 $\beta(\theta)=\mathbb E_\theta\varphi(X)$。则 $\theta\in\Theta_0$ 时 $\beta(\theta)$ 是犯第一类错误的概率，$\theta\in\Theta_0^c$ 时 $1-\beta(\theta)$ 是犯第二类错误的概率。

??? note "证明"
    **要证**：$\beta(\theta)=\mathbb E_\theta\varphi(X)$ 在上述两个参数区域分别表示第一、第二类错误的概率。
    
    **已知**：检验函数满足 $0\le\varphi(x)\le1$；随机化检验在样本 $x$ 处以概率 $\varphi(x)$ 拒绝 $H_0$。
    
    **第一步**（非随机化情形）：若 $\varphi=\mathbf{1}_R$，则 $\mathbb E_\theta\varphi(X)=P_\theta(X\in R)$，即拒绝 $H_0$ 的概率。当 $\theta\in\Theta_0$ 时它是第一类错误概率；当 $\theta\in\Theta_0^c$ 时 $P_\theta(X\notin R)=1-\beta(\theta)$ 是第二类错误概率。
    
    **第二步**（随机化情形）：一般 $\varphi$ 下，给定 $X=x$ 后以概率 $\varphi(x)$ 拒绝，故由全期望公式 $\beta(\theta)=\mathbb E_\theta[\varphi(X)]$；两类错误的解释与第一步相同。
    
    **结论**：$\beta(\theta)$ 统一表示拒绝概率，两类错误是它在 $\Theta_0$ 与 $\Theta_0^c$ 上的互补解读。$\square$

连续分布下通常无需随机化，离散分布则可能只有通过随机化才能把真实水平精确调到给定的 $\alpha$；随机化检验的 $\varphi$ 取值在 $(0,1)$ 时表示“部分拒绝”，是研究者事先约定的判决策略，而不是数据本身的性质。

## 2. 真实水平、水平与无偏性

同一检验在不同参数值处的拒绝概率形成一条功效函数：在原假设范围内它是犯第一类错误的概率，在备择范围内它是检出能力。把这条函数压在同一条水平线之下，才能比较不同检验；进一步要求备择处不劣于原假设处，就是无偏性。

!!! abstract "定义 2.1（真实水平与水平）"
    设检验的功效函数为 $\beta(\theta)$。若 $\sup_{\theta\in\Theta_0}\beta(\theta)=\alpha$，称检验具有**真实水平**（size）$\alpha$；若 $\sup_{\theta\in\Theta_0}\beta(\theta)\le\alpha$，称其为**水平**（level）$\alpha$ 的检验。真实水平为 $\alpha$ 的检验必是水平 $\alpha$ 的检验；对复合原假设或离散分布，上确界不一定取到。定义不要求上确界由某个 $\theta\in\Theta_0$ 达到。

!!! abstract "定义 2.2（无偏检验）"
    若对每个 $\theta'\in\Theta_0^c$ 与每个 $\theta\in\Theta_0$ 都有 $\beta(\theta')\ge\beta(\theta)$，则称该检验是**无偏的**（unbiased）。也就是说，备择下的功效从不低于原假设下的功效；定义只比较功效，不要求 $\beta$ 连续。

!!! abstract "定理 2.1（离散情形下的水平随机化）"
    设 $H_0:\theta=\theta_0$ 为简单原假设，检验统计量 $W$ 在 $\theta_0$ 下的分布至多可数，$0\le\alpha\le1$。若对某个 $c$ 有 $P_{\theta_0}(W>c)\le\alpha\le P_{\theta_0}(W\ge c)$，且 $P_{\theta_0}(W=c)>0$，则存在真实水平为 $\alpha$ 的随机化检验。

??? note "证明"
    **要证**：存在检验函数 $\varphi$ 使 $\mathbb E_{\theta_0}\varphi(X)=\alpha$。
    
    **已知**：$P_{\theta_0}(W>c)\le\alpha\le P_{\theta_0}(W\ge c)$，$q=P_{\theta_0}(W=c)>0$。
    
    **第一步**（取随机化概率）：令 $p=P_{\theta_0}(W>c)$，定义 $\gamma=(\alpha-p)/q$。由已知夹逼 $0\le\alpha-p\le q$，故 $0\le\gamma\le1$。
    
    **第二步**（计算期望）：取 $\varphi(x)=\mathbf{1}_{\{W(x)>c\}}+\gamma\mathbf{1}_{\{W(x)=c\}}$，于是
    
    $$\mathbb E_{\theta_0}\varphi(X)=p+\gamma q=\alpha.$$
    
    **结论**：该检验在原假设下的拒绝概率恰为 $\alpha$，真实水平为 $\alpha$。$\square$

当 $W$ 连续时临界值可把概率精确调到 $\alpha$，无须随机化；当 $W$ 离散时，非随机化检验只能取到尾概率的跳跃值，随机化正是在跳点 $W=c$ 处补足 $\alpha$ 的唯一办法。若原假设为复合假设，$\sup_{\theta\in\Theta_0}\beta(\theta)$ 还可能在边界点取到，判断真实水平必须检查上确界是否达到。显著性水平 $\alpha$ 是事先给定的水平阈值，控制它只约束第一类错误，并不自动使功效变大。

## 3. Neyman–Pearson 引理

水平 $\alpha$ 的检验有无穷多个，如何在其中挑出最好的一个？在简单原假设对简单备择假设时，Neyman–Pearson 引理给出了答案：最优势检验就是似然比的阈值检验。它也是下一节把结论推广到复合假设的起点。

!!! abstract "定义 3.1（一致最优势检验）"
    设 $\mathcal C$ 是关于 $H_0:\theta\in\Theta_0$ 对 $H_1:\theta\in\Theta_0^c$ 的检验族，记 $\beta_\varphi$ 为检验函数 $\varphi$ 的功效函数。若 $\varphi\in\mathcal C$ 对每个 $\theta\in\Theta_0^c$ 与每个 $\psi\in\mathcal C$ 都有 $\beta_\varphi(\theta)\ge\beta_\psi(\theta)$，则称 $\varphi$ 是 $\mathcal C$ 中的**一致最优势检验**（uniformly most powerful test，UMP）。当 $\mathcal C$ 取全体水平 $\alpha$ 检验时，就称 $\varphi$ 为水平 $\alpha$ 的 UMP 检验；定义要求在整个备择集上同时占优，而不是只在某一点占优。

!!! abstract "定理 3.1（Neyman–Pearson 引理）"
    考虑 $H_0:\theta=\theta_0$ 对 $H_1:\theta=\theta_1$，记 $f_i(x)=f(x\mid\theta_i)$，$i=0,1$。若存在 $k\ge0$ 与检验函数 $\varphi$ 满足：$f_1(x)>kf_0(x)$ 时 $\varphi(x)=1$，$f_1(x)<kf_0(x)$ 时 $\varphi(x)=0$，且 $\mathbb E_{\theta_0}\varphi(X)=\alpha$，则 $\varphi$ 是水平 $\alpha$ 的 UMP 检验。若 $k>0$，则每个水平 $\alpha$ 的 UMP 检验 $\psi$ 都满足 $\mathbb E_{\theta_0}\psi(X)=\alpha$，并在 $\{f_1\ne kf_0\}$ 上与 $\varphi$ 几乎处处相同。

??? note "证明"
    **要证**：任意水平 $\alpha$ 的检验 $\psi$ 在 $\theta_1$ 处的功效不超过 $\varphi$。
    
    **已知**：(1) 在 $f_1>kf_0$ 处 $\varphi=1$，在 $f_1<kf_0$ 处 $\varphi=0$；(2) $\mathbb E_{\theta_0}\varphi=\alpha$；(3) $0\le\psi\le1$ 且 $\mathbb E_{\theta_0}\psi\le\alpha$；(4) $k\ge0$；记 $\mu$ 为同时控制 $P_{\theta_0}$ 与 $P_{\theta_1}$ 的测度。
    
    **第一步**（逐点比较）：按 $f_1-kf_0$ 的符号分三块。在 $f_1>kf_0$ 上 $(\varphi-\psi)(f_1-kf_0)=(1-\psi)(f_1-kf_0)\ge0$；在 $f_1<kf_0$ 上 $(\varphi-\psi)(f_1-kf_0)=-\psi(f_1-kf_0)\ge0$；在 $f_1=kf_0$ 上乘积为 $0$。故
    
    $$\int(\varphi-\psi)(f_1-kf_0)\,\mathrm{d}\mu\ge0.$$
    
    **第二步**（展开成期望）：上式左边等于 $\mathbb E_{\theta_1}\varphi-\mathbb E_{\theta_1}\psi-k(\mathbb E_{\theta_0}\varphi-\mathbb E_{\theta_0}\psi)$。由于 $\mathbb E_{\theta_0}\varphi=\alpha\ge\mathbb E_{\theta_0}\psi$ 且 $k\ge0$，移项即得 $\mathbb E_{\theta_1}\varphi\ge\mathbb E_{\theta_1}\psi$。
    
    **结论**：$\varphi$ 是水平 $\alpha$ 的 UMP 检验；若 $\psi$ 也达到同样功效且 $k>0$，则两步中的不等式都取等，迫使 $\mathbb E_{\theta_0}\psi=\alpha$，且 $\psi$ 与 $\varphi$ 在 $f_1\ne kf_0$ 上几乎处处一致。$\square$

上式的积分在 $\mu$ 下理解，离散情形就是求和；当 $f_0$ 与 $f_1$ 的支撑不同时，$f_0=0$ 的点上阈值不等式要按扩展实数解释，并检查是否需要在阈值边界随机化。引理只处理简单对简单；双侧复合问题通常不存在 UMP，下一节把单侧复合问题交给单调似然比。

## 4. 单调似然比与 Karlin–Rubin 定理

Neyman–Pearson 引理只比较两个参数点。若分布族具有单调似然比，似然比阈值会随参数单调移动，单侧问题的最优势检验就能统一选为统计量的尾部检验。本节把这一结构写成 MLR，并给出 Karlin–Rubin 定理。

!!! abstract "定义 4.1（单调似然比）"
    设 $\Theta$ 为实数区间，统计量 $T$ 的分布族为 $\{g(t\mid\theta):\theta\in\Theta\}$，$g$ 为密度或概率质量函数。若对每个 $\theta_2>\theta_1$，比值 $g(t\mid\theta_2)/g(t\mid\theta_1)$ 在 $\{t:g(t\mid\theta_1)>0$ 或 $g(t\mid\theta_2)>0\}$ 上是 $t$ 的非降函数（约定 $c/0=\infty$，$c>0$），则称该族关于 $\theta$ 具有**单调似然比**（monotone likelihood ratio，MLR）。指数族 $g(t\mid\theta)=h(t)c(\theta)\mathrm e^{w(\theta)t}$ 中只要 $w(\theta)$ 非降便有 MLR；正态均值（方差已知）、泊松与二项分布都属于这种情形。定义不要求支撑不随 $\theta$ 变化，但支撑移动时要按扩展实数解释比值。

!!! abstract "定理 4.1（Karlin–Rubin 定理）"
    考虑 $H_0:\theta\le\theta_0$ 对 $H_1:\theta>\theta_0$，$\Theta$ 为实数区间。设 $T$ 是关于 $\theta$ 的充分统计量，各 $g(\cdot\mid\theta)$ 的支撑相同，且其分布族 $\{g(t\mid\theta)\}$ 具有 MLR。则对任意 $t_0$，检验「$T>t_0$ 时拒绝 $H_0$」是水平 $\alpha=P_{\theta_0}(T>t_0)$ 的 UMP 检验。对称地，若问题为 $H_0:\theta\ge\theta_0$ 对 $H_1:\theta<\theta_0$，则「$T<t_0$ 时拒绝」是水平 $\alpha=P_{\theta_0}(T<t_0)$ 的 UMP 检验。

??? note "证明"
    **要证**：对任意 $\theta'>\theta_0$ 与任意水平 $\alpha$ 的检验 $\psi$，有 $P_{\theta'}(T>t_0)\ge\mathbb E_{\theta'}\psi(X)$。
    
    **已知**：(1) $T$ 充分，故 $f(x\mid\theta)=g(T(x)\mid\theta)h(x)$；(2) 族 $\{g(t\mid\theta)\}$ 具有 MLR，支撑不随 $\theta$ 变化；(3) $\alpha=P_{\theta_0}(T>t_0)$；(4) 记 $\mu$ 为支撑上的计数或勒贝格测度，$t_0$ 在支撑内（阈值在支撑外时尾概率为 $0$ 或 $1$，结论直接成立）。
    
    **第一步**（尾概率随 $\theta$ 非降）：固定 $\theta_2>\theta_1$，令 $r(t)=g(t\mid\theta_2)/g(t\mid\theta_1)$，它关于 $t$ 非降。若 $r(t_0)\ge1$，则 $t>t_0$ 时 $r(t)\ge1$，故 $\int_{t>t_0}(r-1)g(t\mid\theta_1)\,\mathrm{d}\mu(t)\ge0$；若 $r(t_0)\le1$，则 $t\le t_0$ 时 $r(t)\le1$，结合 $\int(r-1)g(t\mid\theta_1)\,\mathrm{d}\mu(t)=0$ 得同一不等式。于是 $P_{\theta_2}(T>t_0)\ge P_{\theta_1}(T>t_0)$。
    
    **第二步**（套用 Neyman–Pearson 引理）：固定 $\theta'>\theta_0$。由因子分解，$f(x\mid\theta')/f(x\mid\theta_0)=g(T(x)\mid\theta')/g(T(x)\mid\theta_0)$，$h(x)$ 约去；MLR 说明该比值在 $T$ 上非降，故存在 $k'$ 使 $\{f(x\mid\theta')>k'f(x\mid\theta_0)\}$ 与 $\{T>t_0\}$ 至多在 $T=t_0$ 处不同。由定理 3.1，检验「$T>t_0$ 时拒绝，边界随机化」是水平 $\alpha$ 的 UMP 检验。由第一步，$\sup_{\theta\le\theta_0}P_\theta(T>t_0)=P_{\theta_0}(T>t_0)=\alpha$；$\theta'$ 任意，故一致最优。
    
    **结论**：$T>t_0$ 检验是水平 $\alpha$ 的 UMP 检验；$T<t_0$ 一侧令 $T\mapsto-T$、$\theta\mapsto-\theta$ 同理。$\square$

这里的充分性保证似然比只通过 $T$ 依赖样本；若 $T$ 的分布族具有 MLR 但 $T$ 不充分，单凭 $g$ 的尾部检验不一定是原样本空间上的 UMP。双侧 $H_0:\theta=\theta_0$ 对 $H_1:\theta\ne\theta_0$ 一般没有 UMP：低尾检验在 $\theta_1<\theta_0$ 处最佳，取 $\theta_2>\theta_0$ 时高尾检验又严格优于它；把检验族限制到无偏检验后，方差已知的正态均值检验 $\{|\bar X-\theta_0|>z_{1-\alpha/2}\sigma/\sqrt n\}$ 才是水平 $\alpha$ 的 UMP 无偏检验。

## 5. 似然比检验与并-交、交-并检验

复合假设往往没有现成的充分统计量，也未必存在 UMP 检验。似然比检验用无约束与受约束的极大似然之比构造拒绝域；并-交与交-并把一个复杂的原假设拆成若干简单原假设，再组合各自的拒绝域。

!!! abstract "定义 5.1（似然比检验）"
    设 $L(\theta\mid x)=\prod_{i=1}^n f(x_i\mid\theta)$，$\Theta_0\subset\Theta$。检验 $H_0:\theta\in\Theta_0$ 对 $H_1:\theta\in\Theta_0^c$ 的**似然比统计量**（likelihood ratio statistic）为
    
    $$\lambda(x)=\frac{\sup_{\theta\in\Theta_0}L(\theta\mid x)}{\sup_{\theta\in\Theta}L(\theta\mid x)}.$$
    
    记 $\hat\theta$、$\hat\theta_0$ 分别为 $\Theta$ 与 $\Theta_0$ 上的极大似然估计；当二者存在时 $\lambda(x)=L(\hat\theta_0\mid x)/L(\hat\theta\mid x)$。因 $\Theta_0\subset\Theta$，有 $0\le\lambda(x)\le1$；拒绝域形如 $\{x:\lambda(x)\le c\}$ 的检验称为**似然比检验**（likelihood ratio test，LRT）。定义不要求它们闭式可求，边界极大值也可能落在 $\Theta_0$ 的边界上。

!!! abstract "定理 5.1（充分统计量下的 LRT 不变性）"
    设 $T(X)$ 是关于 $\theta$ 的充分统计量，其密度或概率质量函数为 $g(t\mid\theta)$。令 $\lambda^*(t)$ 为以 $g$ 为似然构造的似然比统计量，则对样本空间中的每个 $x$ 有 $\lambda^*(T(x))=\lambda(x)$。

??? note "证明"
    **要证**：基于 $T$ 与基于 $X$ 的似然比统计量逐点相等。
    
    **已知**：因子分解定理给出 $f(x\mid\theta)=g(T(x)\mid\theta)h(x)$，其中 $h(x)\ge0$ 不依赖 $\theta$；$\lambda^*$ 按定义 5.1 用 $g$ 构造。
    
    **第一步**（代入并约去）：把 $L(\theta\mid x)=g(T(x)\mid\theta)h(x)$ 代入 $\lambda(x)$。分子分母同乘 $h(x)$，约去后
    
    $$\lambda(x)=\frac{\sup_{\theta\in\Theta_0}g(T(x)\mid\theta)}{\sup_{\theta\in\Theta}g(T(x)\mid\theta)}.$$
    
    **第二步**（识别为 $\lambda^*$）：右边正是以 $g$ 为似然、在 $T(x)$ 处的定义式，即 $\lambda^*(T(x))$。
    
    **结论**：$\lambda(x)=\lambda^*(T(x))$，故 LRT 的拒绝域可只通过 $T(x)$ 表示。$\square$

!!! abstract "定义 5.2（并-交检验与交-并检验）"
    设 $\Gamma$ 为指标集。若 $H_0:\theta\in\Theta_0$ 可写成 $\Theta_0=\bigcup_{\gamma\in\Gamma}\Theta_\gamma$，且对每个 $H_{0\gamma}:\theta\in\Theta_\gamma$ 有拒绝域 $R_\gamma$，则**并-交检验**（intersection-union test，IUT）的拒绝域为 $\bigcap_{\gamma\in\Gamma}R_\gamma$：只有所有 $H_{0\gamma}$ 都被拒绝才拒绝 $H_0$。若 $\Theta_0=\bigcap_{\gamma\in\Gamma}\Theta_\gamma$，则**交-并检验**（union-intersection test，UIT）的拒绝域为 $\bigcup_{\gamma\in\Gamma}R_\gamma$：只要有一个 $H_{0\gamma}$ 被拒绝就拒绝 $H_0$。当各 $R_\gamma=\{x:T_\gamma(x)\ge c\}$（$T_\gamma$ 为相应检验统计量）用同一临界值时，并-交检验的统计量为 $\inf_\gamma T_\gamma(x)$；当 $R_\gamma=\{x:T_\gamma(x)>c\}$ 时，交-并检验的统计量为 $\sup_\gamma T_\gamma(x)$。

!!! abstract "定理 5.2（并-交检验的水平上界）"
    设 $H_0:\theta\in\Theta_0=\bigcup_{\gamma\in\Gamma}\Theta_\gamma$，$R_\gamma$ 是 $H_{0\gamma}:\theta\in\Theta_\gamma$ 的拒绝域，且对每个 $\theta\in\Theta_\gamma$ 有 $P_\theta(X\in R_\gamma)\le\alpha_\gamma$。则并-交检验 $R=\bigcap_{\gamma\in\Gamma}R_\gamma$ 满足
    
    $$\sup_{\theta\in\Theta_0}P_\theta(X\in R)\le\sup_{\gamma\in\Gamma}\alpha_\gamma.$$

??? note "证明"
    **要证**：任取 $\theta\in\Theta_0$，有 $P_\theta(X\in R)\le\sup_{\gamma\in\Gamma}\alpha_\gamma$。
    
    **已知**：(1) $\Theta_0=\bigcup_\gamma\Theta_\gamma$；(2) 对每个 $\gamma$ 与 $\theta\in\Theta_\gamma$，$P_\theta(X\in R_\gamma)\le\alpha_\gamma$；(3) $R=\bigcap_\gamma R_\gamma$。
    
    **第一步**（落在一个分量里）：任取 $\theta\in\Theta_0$，存在 $\gamma_0$ 使 $\theta\in\Theta_{\gamma_0}$。
    
    **第二步**（用交集包含于分量）：$R\subset R_{\gamma_0}$，故 $P_\theta(X\in R)\le P_\theta(X\in R_{\gamma_0})\le\alpha_{\gamma_0}\le\sup_\gamma\alpha_\gamma$。对 $\theta$ 取上确界即得结论。$\square$

组合检验的真实水平不等于各分量的水平：若各 $R_\gamma$ 为水平 $\alpha$，并-交检验的 $\sup_{\theta\in\Theta_0}\beta(\theta)\le\alpha$ 已由定理 5.2 给出；交-并检验由并的界只给 $\beta(\theta)\le\sum_\gamma\alpha_\gamma$，要水平 $\alpha$ 通常需把有限个分量取为 $\alpha/|\Gamma|$。两者都可能严格保守；当 $\Gamma$ 有限时，并-交检验的真实水平要等于 $\alpha$，还需存在某个 $\Theta_{\gamma_0}$ 内的序列使 $P_\theta(X\in R_{\gamma_0})\to\alpha$ 而其余分量的拒绝概率趋于 $1$，再用 Bonferroni 不等式下界。LRT 的临界值同样要由 $\lambda$ 的零分布确定；大样本近似见[大样本理论](asymptotic-theory.md)。

## 6. $p$ 值与损失函数

固定水平 $\alpha$ 的判决只给出「拒绝/不拒绝」的二元回答；$p$ 值把观测数据在原假设下的尾部概率报告为证据尺度。与之互补的是损失函数：它把两类错误的非对称代价纳入评价，使一条拒绝域可以与另一条按风险比较。

!!! abstract "定义 6.1（$p$ 值）"
    **$p$ 值**（$p$-value）$p(X)$ 是取值于 $[0,1]$ 的检验统计量，其小值支持 $H_1$。称 $p(X)$ 是**有效的**（valid），若对每个 $\theta\in\Theta_0$ 与每个 $0\le\alpha\le1$ 有 $P_\theta(p(X)\le\alpha)\le\alpha$；于是「当且仅当 $p(X)\le\alpha$ 时拒绝 $H_0$」是水平 $\alpha$ 的检验。定义不要求 $p$ 在 $H_0$ 下服从均匀分布，也不要求它是某个固定拒绝域的尾概率。

!!! abstract "定理 6.1（由尾概率构造有效 $p$ 值）"
    设 $W(X)$ 是检验统计量且其大值支持 $H_1$。对每个样本点 $x$ 定义 $p(x)=\sup_{\theta\in\Theta_0}P_\theta(W(X)\ge W(x))$，则 $p(X)$ 是有效的 $p$ 值。

??? note "证明"
    **要证**：对每个 $\theta\in\Theta_0$ 与 $\alpha\in[0,1]$，$P_\theta(p(X)\le\alpha)\le\alpha$。
    
    **已知**：对固定 $\theta$，记 $p_\theta(x)=P_\theta(W(X)\ge W(x))$，则 $p(x)=\sup_{\theta'\in\Theta_0}p_{\theta'}(x)\ge p_\theta(x)$。
    
    **第一步**（把 $p_\theta$ 写成分布函数）：设 $F_\theta$ 为 $-W(X)$ 的分布函数，则 $p_\theta(x)=F_\theta(-W(x))$，故 $p_\theta(X)=F_\theta(-W(X))$；由概率积分变换，$P_\theta(p_\theta(X)\le\alpha)\le\alpha$。
    
    **第二步**（从 $p_\theta$ 到 $p$）：由 $\{p(X)\le\alpha\}\subset\{p_\theta(X)\le\alpha\}$，
    
    $$P_\theta(p(X)\le\alpha)\le P_\theta(p_\theta(X)\le\alpha)\le\alpha.$$
    
    **结论**：$p(X)$ 是有效的 $p$ 值。$\square$

不要把 $p$ 值与显著性水平、真实水平、功效混为一谈：$p$ 值是样本的函数，$\alpha$ 由研究者事先选定，真实水平是 $\sup_{\theta\in\Theta_0}\beta(\theta)$，功效是 $\beta(\theta)$ 在具体备择点的值。

!!! abstract "定义 6.2（0-1 损失与广义 0-1 损失）"
    检验只有两个行动：不拒绝 $H_0$ 记作 $a_0$，拒绝 $H_0$ 记作 $a_1$。**0-1 损失**定义为 $L(\theta,a_0)=1$ 当 $\theta\in\Theta_0^c$ 否则为 $0$，$L(\theta,a_1)=1$ 当 $\theta\in\Theta_0$ 否则为 $0$。**广义 0-1 损失**对两类错误赋不同代价：
    
    $$L(\theta,a_0)=\begin{cases}0,&\theta\in\Theta_0,\\ c_2,&\theta\in\Theta_0^c,\end{cases}\qquad L(\theta,a_1)=\begin{cases}c_1,&\theta\in\Theta_0,\\ 0,&\theta\in\Theta_0^c,\end{cases}$$
    
    其中 $c_1>0$ 是错误拒绝 $H_0$ 的代价，$c_2>0$ 是错误不拒绝 $H_0$ 的代价；比较检验时起作用的是比值 $c_2/c_1$，取 $c_1=c_2$ 就还原为 0-1 损失。

!!! abstract "命题 6.1（风险函数与功效函数）"
    设检验 $\delta$ 的功效函数为 $\beta(\theta)$，风险函数定义为 $R(\theta,\delta)=\mathbb E_\theta L(\theta,\delta(X))$。在 0-1 损失或广义 0-1 损失下，$R(\theta,\delta)$ 为
    
    $$R(\theta,\delta)=\begin{cases}c_1\beta(\theta),&\theta\in\Theta_0,\\ c_2(1-\beta(\theta)),&\theta\in\Theta_0^c,\end{cases}$$
    
    而对一般损失函数 $L(\theta,a_0),L(\theta,a_1)$，有 $R(\theta,\delta)=L(\theta,a_0)(1-\beta(\theta))+L(\theta,a_1)\beta(\theta)$。

??? note "证明"
    **要证**：上述两个风险公式。
    
    **已知**：$\beta(\theta)=P_\theta(\delta(X)=a_1)$，故 $P_\theta(\delta(X)=a_0)=1-\beta(\theta)$。
    
    **第一步**（按 $\theta$ 所在区域取损失）：若 $\theta\in\Theta_0$，只有 $\delta(X)=a_1$ 时有损失 $c_1$，故 $R(\theta,\delta)=c_1\beta(\theta)$；若 $\theta\in\Theta_0^c$，只有 $\delta(X)=a_0$ 时有损失 $c_2$，故 $R(\theta,\delta)=c_2(1-\beta(\theta))$。
    
    **第二步**（一般情形）：按 $a_0$、$a_1$ 的取值概率加权，即得 $R(\theta,\delta)=L(\theta,a_0)(1-\beta(\theta))+L(\theta,a_1)\beta(\theta)$。
    
    **结论**：风险由功效函数与损失决定；$c_1\ne c_2$ 时，在 $\Theta_0$ 与 $\Theta_0^c$ 的分界处风险可能发生跳变。$\square$

损失也可以按偏离方向加权：检验 $H_0:\theta\ge\theta_0$ 对 $H_1:\theta<\theta_0$ 时，可让犯第二类错误的代价随 $|\theta-\theta_0|$ 增大；这类风险仍写成 $L(\theta,a_0)(1-\beta)+L(\theta,a_1)\beta$。给定损失后可以比较不同检验的风险，或按极小极大原则控制最坏风险；这正是仅报告「拒绝/不拒绝」不够、还应同时报告功效或 $p$ 值的决策论理由。

## 例题

!!! example "例 2.1（二项检验的真实水平与功效）"
    设 $X\sim\mathrm{Binomial}(5,\theta)$，检验 $H_0:\theta\le1/2$ 对 $H_1:\theta>1/2$。比较两个拒绝域：检验一在 $X=5$ 时拒绝，检验二在 $X\ge3$ 时拒绝。求各自的真实水平与 $\theta=0.8$ 处的功效。

??? note "解答"
    **检验一**：$\beta_1(\theta)=P_\theta(X=5)=\theta^5$。它在 $\theta\le1/2$ 上递增，故真实水平为 $\sup_{\theta\le1/2}\theta^5=(1/2)^5\approx0.0312$，功效为 $\beta_1(0.8)=0.8^5\approx0.328$。
    
    **检验二**：$\beta_2(\theta)=\sum_{x=3}^5\binom{5}{x}\theta^x(1-\theta)^{5-x}$，同样在 $\theta\le1/2$ 上递增，真实水平 $\beta_2(0.5)=P_{0.5}(X\ge3)=(10+5+1)/32=0.5$，功效 $\beta_2(0.8)\approx0.942$。由单调似然比，单侧问题的最优势检验也应在 $X$ 大时拒绝，而这两个拒绝域只是同一尾部的不同截断。
    
    检验一的水平低但功效也低；检验二功效高却把第一类错误概率推到 $0.5$。选择哪一个取决于研究者能容忍哪种错误结构；若要同时控制水平又提高功效，应增大样本量。$\square$

!!! example "例 6.1（双侧 $t$ 检验的 $p$ 值）"
    设总体为 $\mathcal N(\mu,\sigma^2)$，取 $n=16$；样本给出 $\bar x=10.6$、样本标准差 $s=1.2$。检验 $H_0:\mu=10$ 对 $H_1:\mu\ne10$。求检验统计量、$p$ 值与 $\alpha=0.05$ 下的结论。

??? note "解答"
    **统计量与零分布**：方差未知时，$\mu$ 的 LRT 在 $|\bar x-\mu_0|/(s/\sqrt n)$ 过大时拒绝，其中 $\mu_0=10$；在 $H_0$ 下该统计量服从 $t_{n-1}$。代入得
    
    $$t=\frac{10.6-10}{1.2/4}=2.00,\qquad p=2P(T_{15}\ge2.00)\approx0.064.$$
    
    **结论**：因为 $p\approx0.064>0.05$，在 $\alpha=0.05$ 下不拒绝 $H_0$；若取 $\alpha=0.10$ 则拒绝。$p$ 值把结论报告成证据尺度，读者可自行选择显著性水平。$\square$

## 习题

1. 设 $X\sim\mathrm{Poisson}(\lambda)$，检验 $H_0:\lambda\le1$ 对 $H_1:\lambda>1$。观测到 $X=3$，求 $p$ 值，并据此在 $\alpha=0.05$ 下作结论。
2. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal N(0,\sigma^2)$，检验 $H_0:\sigma=\sigma_0$ 对 $H_1:\sigma=\sigma_1$，其中 $\sigma_0<\sigma_1$。求水平 $\alpha$ 的最大功效检验的拒绝域。

??? note "习题答案"
    **1.** 对 $H_0$ 取最不利的 $\lambda=1$（$P_\lambda(X\ge3)$ 在 $\lambda\le1$ 上随 $\lambda$ 增大而增大），
    
    $$p=P_{\lambda=1}(X\ge3)=1-\mathrm e^{-1}\Big(1+1+\frac12\Big)\approx0.0803.$$
    
    因 $0.0803>0.05$，不拒绝 $H_0$。
    
    **2.** 密度之比为 $f_{\sigma_1}/f_{\sigma_0}=(\sigma_0/\sigma_1)^n\exp\big[\frac12(1/\sigma_0^2-1/\sigma_1^2)\sum x_i^2\big]$，因 $\sigma_1>\sigma_0$，它关于 $\sum x_i^2$ 递增，故由 Neyman–Pearson 引理，最优势检验在 $\sum X_i^2$ 过大时拒绝。在 $H_0$ 下 $\sum X_i^2/\sigma_0^2\sim\chi^2_n$，取 $c=\sigma_0^2\chi^2_{n,1-\alpha}$，拒绝域为 $\{\sum X_i^2>c\}$。

## 相关页面

- 先修：[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)（因子分解定理与充分统计量）。
- 先修：[概率论基础](../probability/foundations.md)（分布、条件概率与尾部概率）。
- 后续：[统计推断](statistical-inference.md)（点估计、区间估计与假设检验的复习速览）。
- 工具：[蒙特卡罗方法与马尔可夫链采样](../../cs/ml/monte-carlo.md)（用重抽样估计 $p$ 值与功效）。
- 延伸：[母函数、特征函数与极限定理](../probability/generating-functions.md)（中心极限定理与渐近分布）。
