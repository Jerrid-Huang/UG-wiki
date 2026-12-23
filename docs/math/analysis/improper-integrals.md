# 反常积分

当积分区间无界，或被积函数在积分区间端点附近无界时，Riemann 积分的定义不再直接适用，只能先截取有限区间、再令截点趋于端点或无穷。本页先建立无穷积分的 Cauchy 准则与非负函数判别法，再由第二积分中值定理得到 Dirichlet 与 Abel 判别，随后处理瑕积分与反常重积分，最后讨论 Cauchy 主值；判别法与数项级数平行，但积分多了一个新现象：收敛并不要求被积函数趋于零。

!!! tip "前置与后续"
    前置：[Riemann 积分与重积分](riemann-integral.md) 的可积性判据与累次积分；[实数理论](real-numbers.md) 的 Cauchy 准则与单调有界定理。后续：[一元函数积分学](../calculus/single-variable-integral.md) 的反常积分定义与计算；[含参量积分与 Gamma 函数](parameter-integrals.md) 的一致收敛判别。

## 1. 无穷积分的定义与 Cauchy 准则

区间无界时，唯一可行的办法是「先截断、后取极限」：把 $[a,+\infty)$ 切成 $[a,A]$，让 $A\to+\infty$。记 $F(A)=\int_a^A f$，它扮演部分和的角色，收敛就是 $F(A)$ 有有限极限；于是数项级数的 Cauchy 准则可以整体搬过来。

!!! abstract "定义 1.1（无穷积分）"
    设 $f$ 在每个 $[a,A]$（$A>a$）上可积。若 $\lim_{A\to+\infty}\int_a^A f(x)\,\mathrm{d}x$ 存在且有限，则称 $\int_a^{+\infty}f(x)\,\mathrm{d}x$ **收敛**，其值为该极限；否则称**发散**。类似地定义 $\int_{-\infty}^a f$。若 $\int_{-\infty}^a f$ 与 $\int_a^{+\infty}f$ 都收敛，则规定 $\int_{-\infty}^{+\infty}f=\int_{-\infty}^a f+\int_a^{+\infty}f$，该值与 $a$ 无关。

定义把收敛问题化为截断积分 $F(A)$ 在 $+\infty$ 处的有限极限；$F(A)$ 与级数的部分和对应，所以先给 Cauchy 准则。

!!! abstract "定理 1.1（Cauchy 收敛准则）"
    积分 $\int_a^{+\infty}f(x)\,\mathrm{d}x$ 收敛的充分必要条件是：对任意 $\varepsilon>0$，存在 $A_0>a$，使当 $A',A''>A_0$ 时，$\left|\int_{A'}^{A''}f(x)\,\mathrm{d}x\right|<\varepsilon$。

??? note "证明"
    **要证**：上述 $\varepsilon$ 条件与积分收敛等价。
    
    **已知**：定义 1.1；函数极限的 Cauchy 准则（见[连续性与收敛性](continuity-convergence.md)）。
    
    **第一步（必要性）**：设 $F(A)\to I$。对 $\varepsilon>0$ 取 $A_0$ 使 $A>A_0$ 时 $|F(A)-I|<\varepsilon/2$，于是 $A',A''>A_0$ 时 $|F(A')-F(A'')|\le|F(A')-I|+|F(A'')-I|<\varepsilon$。
    
    **第二步（充分性）**：设 $\varepsilon$ 条件成立。对任意 $\varepsilon>0$ 取对应 $A_0$，则 $A',A''>A_0$ 时 $|F(A')-F(A'')|<\varepsilon$；由函数极限的 Cauchy 准则，$F(A)$ 在 $+\infty$ 处有有限极限，即积分收敛。
    
    **结论**：条件等价。$\square$

!!! abstract "定义 1.2（绝对收敛与条件收敛）"
    若 $\int_a^{+\infty}|f|$ 收敛，称 $\int_a^{+\infty}f$ **绝对收敛**；若 $\int_a^{+\infty}f$ 收敛而 $\int_a^{+\infty}|f|$ 发散，称**条件收敛**。对瑕积分与反常重积分同样使用这两个词。

绝对收敛对 $|f|$ 提要求，与 $f$ 是否变号无关；条件收敛只在 $f$ 变号、积分靠振荡抵消时出现。

!!! abstract "定理 1.2（绝对收敛推出收敛）"
    若 $\int_a^{+\infty}|f(x)|\,\mathrm{d}x$ 收敛，则 $\int_a^{+\infty}f(x)\,\mathrm{d}x$ 也收敛。

??? note "证明"
    **要证**：$\int_a^{+\infty}f$ 满足定理 1.1 的条件。
    
    **已知**：定理 1.1；对任意 $A'<A''$ 有 $\left|\int_{A'}^{A''}f\right|\le\int_{A'}^{A''}|f|$。
    
    **第一步**：由 $\int_a^{+\infty}|f|$ 收敛与定理 1.1，对任意 $\varepsilon>0$ 存在 $A_0$，使 $A',A''>A_0$ 时 $\int_{A'}^{A''}|f(x)|\,\mathrm{d}x<\varepsilon$。
    
    **第二步**：于是 $\left|\int_{A'}^{A''}f(x)\,\mathrm{d}x\right|\le\int_{A'}^{A''}|f(x)|\,\mathrm{d}x<\varepsilon$，再由定理 1.1 得 $\int_a^{+\infty}f$ 收敛。
    
    **结论**：绝对收敛推出收敛。$\square$

标准标尺是 $p$ 积分 $\int_1^{+\infty}x^{-p}\,\mathrm{d}x$：$p>1$ 时收敛，$p\le1$ 时发散（$p=1$ 时原函数为 $\ln x$）。它由原函数直接算出，是下面比较判别法的基准。

## 2. 非负函数的比较判别与积分判别

当 $f\ge0$ 时，$F(A)=\int_a^A f$ 随 $A$ 单调不减，收敛退化为有界性，与正项级数的部分和有界判据平行（见[无穷级数与傅里叶展开](../calculus/series.md)）。下面把待判积分与 $p$ 积分比较。

!!! abstract "定理 2.1（非负函数的收敛判据）"
    设 $f$ 在 $[a,+\infty)$ 上非负且在每个 $[a,A]$ 上可积。则 $\int_a^{+\infty}f$ 收敛当且仅当 $\sup_{A\ge a}\int_a^A f(x)\,\mathrm{d}x<+\infty$。

??? note "证明"
    **要证**：上确界条件与积分收敛等价。
    
    **已知**：$f\ge0$，故 $F(A)=\int_a^A f$ 单调不减；单调有界定理。
    
    **第一步**：若 $\sup_{A\ge a}F(A)<+\infty$，则 $F$ 单调不减有上界，极限存在，积分收敛。
    
    **第二步**：若积分收敛，则 $F$ 有有限极限从而有界，故 $\sup_{A\ge a}F(A)<+\infty$。
    
    **结论**：等价。$\square$

!!! abstract "定理 2.2（比较判别法）"
    设 $f,g$ 在 $[a,+\infty)$ 上非负且在每个 $[a,A]$ 上可积，并存在 $x_0\ge a$ 使 $x\ge x_0$ 时 $0\le f(x)\le g(x)$。若 $\int_a^{+\infty}g$ 收敛，则 $\int_a^{+\infty}f$ 收敛；若 $\int_a^{+\infty}f$ 发散，则 $\int_a^{+\infty}g$ 发散。

??? note "证明"
    **要证**：比较关系下的三条结论。
    
    **已知**：定理 2.1；$f,g\ge0$，且 $x\ge x_0$ 时 $f\le g$。
    
    **第一步**：若 $\int g$ 收敛，则对 $A\ge x_0$ 有 $\int_a^A f\le\int_a^{x_0}f+\int_{x_0}^A g$，右端对 $A$ 有上界，故由定理 2.1 得 $\int f$ 收敛。
    
    **第二步**：若 $\int f$ 发散而 $\int g$ 收敛，则由第一步 $\int f$ 收敛，矛盾，故 $\int g$ 发散。
    
    **结论**：结论成立。$\square$

由定理 2.2 可得极限形式：设 $f,g\ge0$，$g(x)>0$ 对充分大的 $x$ 成立，且 $\lim_{x\to+\infty}f(x)/g(x)=l$。则 $0<l<+\infty$ 时两积分同敛散；$l=0$ 且 $\int g$ 收敛时 $\int f$ 收敛；$l=+\infty$ 且 $\int g$ 发散时 $\int f$ 发散。由于 $\ln^q x=o(x^\delta)$（$\delta>0$，$x\to+\infty$），$p\ne1$ 时对数因子不改变幂函数的敛散性；临界 $p=1$ 可看 $\int_2^{+\infty}\frac{\mathrm{d}x}{x(\ln x)^q}$，它当且仅当 $q>1$ 时收敛（令 $t=\ln x$）。

!!! abstract "定理 2.3（Cauchy 积分判别法）"
    设 $f$ 在 $[1,+\infty)$ 上非负递减。则级数 $\sum_{n=1}^{\infty}f(n)$ 收敛当且仅当 $\int_1^{+\infty}f(x)\,\mathrm{d}x$ 收敛。

??? note "证明"
    **要证**：级数与积分同敛散。
    
    **已知**：$f$ 非负递减，故对每个 $n\ge1$ 有 $f(n+1)\le\int_n^{n+1}f(x)\,\mathrm{d}x\le f(n)$；正项级数收敛当且仅当部分和有界；定理 2.1。
    
    **第一步**：对 $n=1,\dots,N-1$ 求和得 $\sum_{n=2}^{N}f(n)\le\int_1^N f(x)\,\mathrm{d}x\le\sum_{n=1}^{N-1}f(n)$。
    
    **第二步**：若积分收敛，由左半知 $\sum_{n=2}^{N}f(n)$ 有界，级数收敛；若级数收敛于 $S$，则 $\int_1^N f\le S$，由定理 2.1 得积分收敛。
    
    **结论**：两者同敛散。$\square$

积分与级数的关键差别：级数收敛必有通项 $f(n)\to0$，积分收敛却不要求 $f(x)\to0$。例如 $g(x)=\frac{x}{1+x^6\sin^2x}$ 满足 $\int_0^{+\infty}g(x)\,\mathrm{d}x$ 收敛，但 $g(n\pi)=n\pi$ 无界：在第 $n$ 段 $[n\pi,(n+1)\pi]$ 上积分不超过 $2\pi^2/n^2$，分段求和有界，由定理 2.1 收敛。

## 3. Dirichlet 与 Abel 判别

当 $f$ 变号时，比较判别法失效，但振荡可以产生抵消。处理抵消的核心工具是第二积分中值定理——分部求和的积分版本；它与[数项级数理论](series-of-numbers.md) 中的 Dirichlet、Abel 判别同源。

**工具（第二积分中值定理）**：设 $f$ 在 $[a,b]$ 上可积、$g$ 在 $[a,b]$ 上单调，则存在 $\xi\in[a,b]$ 使

$$\int_a^b f(x)g(x)\,\mathrm{d}x=g(a)\int_a^\xi f(x)\,\mathrm{d}x+g(b)\int_\xi^b f(x)\,\mathrm{d}x.$$

若 $g\ge0$ 且递减，右端可化为 $g(a)\int_a^\xi f$；若 $g\ge0$ 且递增，可化为 $g(b)\int_\xi^b f$。该定理由分割的 Abel 求和与 $F(t)=\int_a^t f$ 的连续性（介值定理）得到。

!!! abstract "定理 3.1（Dirichlet 判别法）"
    设 $f,g$ 在每个 $[a,A]$ 上可积。若 (a) $g$ 在 $[a,+\infty)$ 上单调且 $\lim_{x\to+\infty}g(x)=0$；(b) $F(A)=\int_a^A f(x)\,\mathrm{d}x$ 在 $[a,+\infty)$ 上有界，则 $\int_a^{+\infty}f(x)g(x)\,\mathrm{d}x$ 收敛。

??? note "证明"
    **要证**：$\int_a^{+\infty}fg$ 满足定理 1.1 的条件。
    
    **已知**：上方的第二积分中值定理；定理 1.1；条件 (a)(b)，记 $|F(A)|\le M$。
    
    **第一步（确定符号与单调方向）**：$g$ 单调且趋于 $0$，故 $g\ge0$ 递减或 $g\le0$ 递增；用 $\pm g$ 代替 $g$，不妨设 $g\ge0$ 递减。
    
    **第二步（应用第二积分中值定理）**：对 $A''>A'\ge a$，存在 $\xi\in[A',A'']$ 使 $\int_{A'}^{A''}fg=g(A')\int_{A'}^\xi f$，故 $\left|\int_{A'}^{A''}fg\right|\le2Mg(A')$。
    
    **第三步（用 $g\to0$ 得 Cauchy 条件）**：若 $M=0$，则 $F\equiv0$，Cauchy 条件自动成立；设 $M>0$。对任意 $\varepsilon>0$ 取 $A_0$，使 $A>A_0$ 时 $g(A)<\varepsilon/(2M)$，于是 $A''>A'>A_0$ 时 $\left|\int_{A'}^{A''}fg\right|<\varepsilon$。
    
    **结论**：由定理 1.1，积分收敛。$\square$

!!! abstract "定理 3.2（Abel 判别法）"
    若 (a) $g$ 在 $[a,+\infty)$ 上单调有界；(b) $\int_a^{+\infty}f$ 收敛，则 $\int_a^{+\infty}f(x)g(x)\,\mathrm{d}x$ 收敛。

??? note "证明"
    **要证**：$\int_a^{+\infty}fg$ 收敛。
    
    **已知**：定理 3.1；$g$ 单调有界，故 $l=\lim_{x\to+\infty}g(x)$ 存在；$\int_a^{+\infty}f$ 收敛。
    
    **第一步**：$g-l$ 单调且趋于 $0$，而 $\int_a^A f$ 有界，由定理 3.1，$\int_a^{+\infty}f(g-l)$ 收敛。
    
    **第二步**：$\int_a^{+\infty}fg=\int_a^{+\infty}f(g-l)+l\int_a^{+\infty}f$，右端为两个收敛积分之和（常数可提出），故收敛。
    
    **结论**：$\int_a^{+\infty}fg$ 收敛。$\square$

## 4. 瑕积分

瑕积分把「函数在端点无界」也写成截断极限。它与无穷积分并非两套理论：代换 $x=a+1/y$ 把瑕点送到无穷远，于是前面的判别法都可平移。

!!! abstract "定义 4.1（瑕积分）"
    设 $f$ 在 $(a,b]$ 上有定义，在 $a$ 的任意右邻域内无界（称 $a$ 为**瑕点**），且对每个 $\varepsilon>0$，$f$ 在 $[a+\varepsilon,b]$ 上可积。若 $\lim_{\varepsilon\to0^+}\int_{a+\varepsilon}^{b}f(x)\,\mathrm{d}x$ 存在且有限，则称 $\int_a^b f$ **收敛**，值为该极限；否则称**发散**。若 $a,b$ 都是瑕点，取 $c\in(a,b)$，规定 $\int_a^b f=\int_a^c f+\int_c^b f$，并要求右端两个瑕积分都收敛；瑕点在区间内部时同样分割。

定义把瑕点附近的截断变成 $\varepsilon\to0^+$ 的极限；下面的代换把它化回无穷积分。

!!! abstract "定理 4.1（化为无穷积分）"
    设 $a$ 为瑕点，$f$ 满足定义 4.1 的可积条件。作代换 $x=a+1/y$ 时 $\mathrm{d}x=-\mathrm{d}y/y^2$，$x\to a^+$ 对应 $y\to+\infty$，故
    
    $$\int_a^b f(x)\,\mathrm{d}x=\int_{1/(b-a)}^{+\infty}f\!\left(a+\frac1y\right)\frac{\mathrm{d}y}{y^2},$$
    
    两端同敛散；收敛时等式成立。

??? note "证明"
    **要证**：两端同敛散且收敛时相等。
    
    **已知**：$\mathrm{d}x=-\mathrm{d}y/y^2$，$x=a+1/y$。
    
    **第一步**：对 $0<\varepsilon<b-a$，$x$ 从 $a+\varepsilon$ 到 $b$ 时 $y$ 从 $1/\varepsilon$ 到 $1/(b-a)$，故 $\int_{a+\varepsilon}^b f(x)\,\mathrm{d}x=\int_{1/(b-a)}^{1/\varepsilon}f(a+1/y)\,\mathrm{d}y/y^2$。
    
    **第二步**：令 $\varepsilon\to0^+$，左端按定义 4.1 是瑕积分，右端是 $y$ 的无穷积分；故两端同敛散，收敛时相等。
    
    **结论**：无穷积分的判别法可逐条用于瑕积分。$\square$

标准标尺是 $\int_a^b(x-a)^{-p}\,\mathrm{d}x$：$p<1$ 收敛、$p\ge1$ 发散（由定理 4.1 化到无穷积分即得）。于是非负函数判据、比较判别与 Cauchy 准则都逐条平移；例如 $\int_0^1\frac{\sin(1/x)}{x^p}\,\mathrm{d}x$ 经代换后成为无穷积分。

## 5. 反常重积分

重积分本来要求区域有界、函数有界；去掉其一会得到反常重积分。与一元情形最深刻的差别是：按「截取方式无关」的定义，重积分的可积性与绝对可积性等价，条件收敛现象不再出现。

!!! abstract "定义 5.1（反常重积分）"
    设 $D\subset\mathbb{R}^2$。当 $D$ 无界时，设 $f$ 在 $D$ 的每个有界子区域上可积；取曲线 $\Gamma$ 从 $D$ 截出有界子区域 $D_\Gamma$，记 $d(\Gamma)=\inf\{\sqrt{x^2+y^2}:(x,y)\in\Gamma\}$。若 $\lim_{d(\Gamma)\to+\infty}\iint_{D_\Gamma}f(x,y)\,\mathrm{d}x\mathrm{d}y$ 存在、有限且与 $\Gamma$ 的取法无关，则称 $f$ 在 $D$ 上**反常可积**，极限为积分值。
    
    当 $D$ 有界而 $f$ 在点 $p_0\in D$ 的任意邻域内无界（称 $p_0$ 为**瑕点**）时，设 $f$ 在 $D\setminus\{p_0\}$ 上有定义且在其中的每个有界子区域上可积；取 $D$ 中包围 $p_0$ 的分段光滑闭曲线 $\Gamma$，内部记为 $\sigma$，$\rho(\Gamma)=\sup\{\|q-p_0\|:q\in\Gamma\}$。若 $\lim_{\rho(\Gamma)\to0}\iint_{D\setminus\sigma}f$ 存在、有限且与 $\Gamma$ 无关，则称积分收敛。若 $f$ 在 $D$ 内一条曲线附近无界，用该曲线的管状邻域代替 $\sigma$，作法相同。

定义要求极限与截取方式无关，而不是只沿一条截取序列收敛；这正是重积分没有条件收敛的原因。

非负函数的判据与比较判别法和一元完全平行：对 $D$ 上的非负函数，收敛等价于截取积分有上界；若 $0\le h\le g$，则 $\int_D g$ 收敛推出 $\int_D h$ 收敛。极坐标下面积元多出因子 $r$，故径向积分的临界指数由 $p=1$ 变为 $p=2$。设 $a>0$，则

$$\iint_{x^2+y^2\le a^2}(x^2+y^2)^{-p/2}\,\mathrm{d}x\mathrm{d}y=2\pi\int_0^a r^{1-p}\,\mathrm{d}r,$$

圆盘内当且仅当 $p<2$ 收敛，圆盘外当且仅当 $p>2$ 收敛。

!!! abstract "定理 5.1（可积与绝对可积等价）"
    设 $D$ 为 $\mathbb{R}^2$ 中的无界区域。则 $f$ 在 $D$ 上反常可积当且仅当 $|f|$ 在 $D$ 上反常可积。

??? note "证明"
    **要证**：定义 5.1 意义下，$f$ 反常可积当且仅当 $|f|$ 反常可积。
    
    **已知**：记 $f^+=\max\{f,0\}$、$f^-=\max\{-f,0\}$，故 $f=f^+-f^-$、$|f|=f^++f^-$；收敛值与截取方式无关。
    
    **第一步（远处小块上的积分估计）**：设 $\int_D f$ 收敛于 $L$。对 $\varepsilon>0$，由截取方式无关可取 $R$，使 $d(\Gamma)>R$ 时 $\left|\int_{D_\Gamma}f-L\right|<\varepsilon/2$。于是当 $d(\Gamma_1),d(\Gamma_2)>R$ 时 $\left|\int_{D_{\Gamma_1}}f-\int_{D_{\Gamma_2}}f\right|<\varepsilon$；若二者之差是 $R$ 外的一块 $E$，则 $\left|\int_E f\right|<\varepsilon$。
    
    **第二步（正负部分别收敛）**：对 $R$ 外的正部区域取上述 $E$，则 $\int_E f^+<\varepsilon$；令 $R\to+\infty$ 得 $\int_D f^+$ 收敛。同理 $\int_D f^-$ 收敛，故 $\int_D|f|$ 收敛。
    
    **第三步（反向）**：若 $\int_D|f|$ 收敛，则 $0\le f^\pm\le|f|$，由非负函数的比较判别法 $f^\pm$ 可积，故 $f=f^+-f^-$ 可积，且极限与截取方式无关。
    
    **结论**：等价。$\square$

累次积分不能随意交换：在 $D=[0,1]\times[0,+\infty)$ 上取 $f(x,y)=(2-xy)xy\mathrm{e}^{-xy}$，先对 $y$ 再对 $x$ 的累次积分为 $0$，先对 $x$ 再对 $y$ 的为 $1$；但 $\iint_D|f|$ 发散（固定 $x$ 对 $y$ 积分后出现因子 $1/x$，再对 $x$ 积分发散），故由定理 5.1 该反常重积分不存在。交换次序前必须先验证绝对可积（或非负性）。

## 6. Cauchy 主值

有些积分本身发散，但在对称截断下极限存在；Cauchy 主值记录的就是这种对称信息，不能代替收敛。

!!! abstract "定义 6.1（Cauchy 主值）"
    若 $\lim_{A\to+\infty}\int_{-A}^{A}f(x)\,\mathrm{d}x$ 存在，称其为 $\int_{-\infty}^{+\infty}f$ 的 **Cauchy 主值**，记 $\mathrm{P.V.}\int_{-\infty}^{+\infty}f$。若 $c$ 是 $[a,b]$ 内唯一的瑕点，定义 $\mathrm{P.V.}\int_a^b f=\lim_{\varepsilon\to0^+}\left(\int_a^{c-\varepsilon}f+\int_{c+\varepsilon}^b f\right)$。

由定义直接可见：若相应的反常积分收敛，则 Cauchy 主值存在且等于积分值；反之不成立。例如 $\int_{-1}^{1}x^{-1}\,\mathrm{d}x$ 发散而 $\mathrm{P.V.}=0$，$\int_{-\infty}^{+\infty}x\,\mathrm{d}x$ 发散而主值为 $0$。

主值依赖于对称截断：$\lim_{A\to+\infty}\int_{-A}^{A}f$ 存在不保证 $\lim_{A,A'\to+\infty}\int_{-A}^{A'}f$ 存在。计算主值时要写明截取方式，不能用它声明原积分收敛。

## 例题

!!! example "例 7.1（$\sin x/x$ 的条件收敛性）"
    证明 $\int_1^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x$ 收敛，但 $\int_1^{+\infty}\frac{|\sin x|}{x}\,\mathrm{d}x$ 发散。

??? note "解答"
    **解**：对任意 $A>1$，$\left|\int_1^A\sin x\,\mathrm{d}x\right|=|\cos1-\cos A|\le2$，且 $1/x$ 在 $[1,+\infty)$ 上单调递减趋于 $0$，故由定理 3.1 知原积分收敛。
    
    绝对发散性：$|\sin x|\ge\sin^2x=\frac{1-\cos2x}{2}$，所以 $\frac{|\sin x|}{x}\ge\frac{1}{2x}-\frac{\cos2x}{2x}$。由 Dirichlet 判别法 $\int_1^{+\infty}\frac{\cos2x}{x}\,\mathrm{d}x$ 收敛，而 $\int_1^{+\infty}\frac{\mathrm{d}x}{2x}$ 发散，故 $\int_1^{+\infty}\frac{|\sin x|}{x}\,\mathrm{d}x$ 发散，原积分条件收敛。

!!! example "例 7.2（瑕点处的振荡）"
    讨论 $\int_0^1\frac{\sin(1/x)}{x^p}\,\mathrm{d}x$（$p>0$）的绝对收敛性与条件收敛性。

??? note "解答"
    **解**：$x=0$ 是瑕点。令 $t=1/x$，则 $\mathrm{d}x=-\mathrm{d}t/t^2$，积分化为 $\int_1^{+\infty}\frac{\sin t}{t^{2-p}}\,\mathrm{d}t$。
    
    当 $0<p<1$ 时，$2-p>1$，且 $\left|\frac{\sin t}{t^{2-p}}\right|\le\frac{1}{t^{2-p}}$，故绝对收敛。
    
    当 $1\le p<2$ 时，$t^{p-2}$ 单调递减趋于 $0$，而 $\int_1^A\sin t\,\mathrm{d}t$ 有界，由 Dirichlet 判别法收敛；绝对积分发散可由 $\frac{|\sin t|}{t^{2-p}}\ge\frac{|\sin t|}{t}$ 与例 7.1 比较得到，故此时条件收敛。
    
    当 $p\ge2$ 时，在 $[2k\pi,(2k+1)\pi]$ 上 $\left|\int_{2k\pi}^{(2k+1)\pi}t^{p-2}\sin t\,\mathrm{d}t\right|\ge2(2k\pi)^{p-2}$，不趋于 $0$，由 Cauchy 准则积分发散。
    
    综上，$0<p<1$ 绝对收敛，$1\le p<2$ 条件收敛，$p\ge2$ 发散。

## 习题

1. 设 $f$ 在 $[a,+\infty)$ 上连续，$\int_a^{+\infty}f(x)\,\mathrm{d}x$ 收敛。若 $\lim_{x\to+\infty}f(x)$ 存在，证明它必为 $0$；并说明去掉「极限存在」后结论不再成立。
2. 讨论 $\int_0^1\frac{\ln x}{1-x^2}\,\mathrm{d}x$ 的敛散性，并求其值。

??? note "习题答案"
    **1.** 若 $b=\lim_{x\to+\infty}f(x)\ne0$，取 $A$ 使 $x\ge A$ 时 $f(x)$ 与 $b$ 同号且 $|f(x)|>|b|/2$，则对 $B>A$ 有 $\left|\int_A^B f(x)\,\mathrm{d}x\right|>\frac{|b|}{2}(B-A)$。取 $B-A>2\varepsilon/|b|$ 即违反定理 1.1 的 Cauchy 条件，故 $b=0$。若去掉「极限存在」，可取 $g(x)=\frac{x}{1+x^6\sin^2x}$：积分收敛但 $g(n\pi)=n\pi$ 无界。
    
    **2.** $x=0$ 是瑕点，$x=1$ 不是瑕点（$\lim_{x\to1}\frac{\ln x}{1-x^2}=-\frac12$）。在 $x=0$ 附近 $1-x^2\ge1/2$，故 $\left|\frac{\ln x}{1-x^2}\right|\le2|\ln x|$，而 $\int_0^1|\ln x|\,\mathrm{d}x$ 收敛，所以原积分收敛。由 $\frac{1}{1-x^2}=\sum_{n=0}^{\infty}x^{2n}$ 逐项积分及 $\int_0^1x^{2n}\ln x\,\mathrm{d}x=-\frac{1}{(2n+1)^2}$，得 $\int_0^1\frac{\ln x}{1-x^2}\,\mathrm{d}x=-\sum_{n=0}^{\infty}\frac{1}{(2n+1)^2}=-\frac{\pi^2}{8}$。

## 相关页面

- [本区索引](index.md)：本区页面分工、阅读顺序与记号约定。
- [测度与积分](../real-analysis/measure-integral.md)：该页把 Riemann 积分推广到 Lebesgue 积分，Fubini 定理给出交换次序的准确条件，可与本页定理 5.1 对照。
- [特殊函数](../math-physics/special-functions.md)：Bessel 与 Legendre 函数的正交性证明要用分部积分与积分估计，可与本页的积分工具对照。
