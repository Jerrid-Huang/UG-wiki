# 反常积分

当积分区间无界，或被积函数在积分区间端点附近无界时，Riemann 积分的定义不再直接适用，只能先截取有限区间、再令截点趋于端点或无穷。本页把这两类极限统一到收敛理论下：先建立无穷积分的 Cauchy 准则与非负函数判别法，再用第二积分中值定理得到 Dirichlet 与 Abel 判别，随后处理瑕积分与反常重积分，最后讨论 Cauchy 主值。判别法与数项级数的对应理论平行，但积分多了一个新现象：收敛并不要求被积函数趋于零。

!!! tip "前置与后续"
    前置：[Riemann 积分与重积分](riemann-integral.md) 的可积性判据与累次积分，[实数理论](real-numbers.md) 的 Cauchy 准则与确界原理，[连续性与收敛性](continuity-convergence.md) 的极限与一致收敛，以及[无穷级数与傅里叶展开](../calculus/series.md) 的比较、Dirichlet 与 Abel 判别。后续：[一元函数积分学](../calculus/single-variable-integral.md) 给出定义与直接计算，[测度与积分](../real-analysis/measure-integral.md) 把可积与累次积分理论系统化，[特殊函数](../math-physics/special-functions.md) 中的 Beta、Gamma 等积分都依赖本页的收敛判别。

## 1. 无穷积分的定义与 Cauchy 准则

区间无界时，唯一可行的办法是「先截断、后取极限」：把无穷区间切成 $[a,A]$，让 $A\to+\infty$。记 $F(A)=\int_a^A f$，它扮演部分和的角色，收敛就是 $F(A)$ 有有限极限；于是极限与级数的对应关系可以直接搬来解释判别法。

!!! abstract "定义 1.1（无穷积分）"
    设 $f$ 在每个 $[a,A]$（$A>a$）上可积。若 $\lim_{A\to+\infty}\int_a^A f(x)\,\mathrm{d}x$ 存在且有限，则称 $\int_a^{+\infty}f(x)\,\mathrm{d}x$ **收敛**，其值为该极限；否则称**发散**。类似地定义 $\int_{-\infty}^a f$。若 $\int_{-\infty}^a f$ 与 $\int_a^{+\infty}f$ 都收敛，则规定 $\int_{-\infty}^{+\infty}f=\int_{-\infty}^a f+\int_a^{+\infty}f$，该值与 $a$ 无关。

!!! abstract "定理 1.1（Cauchy 收敛准则）"
    积分 $\int_a^{+\infty}f(x)\,\mathrm{d}x$ 收敛的充分必要条件是：对任意 $\varepsilon>0$，存在 $A_0>a$，使当 $A',A''>A_0$ 时，$\left|\int_{A'}^{A''}f(x)\,\mathrm{d}x\right|<\varepsilon$。

??? note "证明"
    **要证**：积分收敛当且仅当上述 $\varepsilon$ 条件成立。

    **已知**：(i) 定义 1.1 把积分收敛等同于 $F(A)=\int_a^A f$ 在 $A\to+\infty$ 时有有限极限；(ii) 函数极限的 Cauchy 收敛准则。

    **第一步（必要性）**：设 $F(A)\to I$。对 $\varepsilon>0$ 取 $A_0$，使 $A>A_0$ 时 $|F(A)-I|<\varepsilon/2$；于是 $A',A''>A_0$ 时 $|F(A')-F(A'')|\le|F(A')-I|+|F(A'')-I|<\varepsilon$。

    **第二步（充分性）**：设 $\varepsilon$ 条件成立。对任意 $\varepsilon>0$ 取对应 $A_0$，则 $A',A''>A_0$ 时 $|F(A')-F(A'')|<\varepsilon$；由函数极限的 Cauchy 准则，$F(A)$ 在 $+\infty$ 处有有限极限，即积分收敛。

    **结论**：两个条件等价。$\square$

!!! abstract "定理 1.2（绝对收敛推出收敛）"
    若 $\int_a^{+\infty}|f(x)|\,\mathrm{d}x$ 收敛，则 $\int_a^{+\infty}f(x)\,\mathrm{d}x$ 也收敛。

??? note "证明"
    **要证**：$\int_a^{+\infty}f$ 满足定理 1.1 的条件。

    **已知**：(i) 定理 1.1；(ii) 对任意 $A'<A''$ 有 $\left|\int_{A'}^{A''}f\right|\le\int_{A'}^{A''}|f|$。

    **第一步**：由 $\int_a^{+\infty}|f|$ 收敛与定理 1.1，对任意 $\varepsilon>0$ 存在 $A_0$，使 $A',A''>A_0$ 时 $\int_{A'}^{A''}|f(x)|\,\mathrm{d}x<\varepsilon$。

    **第二步**：于是 $\left|\int_{A'}^{A''}f(x)\,\mathrm{d}x\right|\le\int_{A'}^{A''}|f(x)|\,\mathrm{d}x<\varepsilon$，再由定理 1.1 得 $\int_a^{+\infty}f$ 收敛。

    **结论**：绝对收敛推出收敛。$\square$

!!! abstract "定义 1.2（绝对收敛与条件收敛）"
    若 $\int_a^{+\infty}|f|$ 收敛，称 $\int_a^{+\infty}f$ **绝对收敛**；若 $\int_a^{+\infty}f$ 收敛而 $\int_a^{+\infty}|f|$ 发散，称**条件收敛**。对瑕积分与反常重积分同样使用这两个词。

!!! abstract "定理 1.3（$p$ 积分的敛散性）"
    设 $a>0$。则 $\int_a^{+\infty}x^{-p}\,\mathrm{d}x$ 当 $p>1$ 时收敛、当 $p\le1$ 时发散；$\int_0^a x^{-p}\,\mathrm{d}x$ 当 $p<1$ 时收敛、当 $p\ge1$ 时发散。

这两个结论由原函数直接算出；$p$ 积分因此成为后面所有比较判别法的标尺。

## 2. 非负函数的比较判别与积分判别

当 $f\ge0$ 时，$F(A)=\int_a^A f$ 随 $A$ 单调不减，收敛问题退化为「是否有界」；这与正项级数的部分和有界判据完全平行。下面所有判别法都是把待判积分与标准 $p$ 积分作比较。

!!! abstract "定理 2.1（非负函数的收敛判据）"
    设 $f$ 在 $[a,+\infty)$ 上非负且在每个 $[a,A]$ 上可积。则 $\int_a^{+\infty}f$ 收敛当且仅当 $\sup_{A\ge a}\int_a^A f(x)\,\mathrm{d}x<+\infty$。

由单调有界定理即得；这个定理也解释了为什么非负函数只需估计上界。

!!! abstract "定理 2.2（比较判别法）"
    设对充分大的 $x$ 有 $0\le f(x)\le g(x)$。若 $\int_a^{+\infty}g$ 收敛，则 $\int_a^{+\infty}f$ 收敛；若 $\int_a^{+\infty}f$ 发散，则 $\int_a^{+\infty}g$ 发散。

!!! abstract "定理 2.3（极限形式）"
    设 $f,g\ge0$，且 $\lim_{x\to+\infty}f(x)/g(x)=l$。则：(1) $0<l<+\infty$ 时两积分同敛散；(2) $l=0$ 且 $\int g$ 收敛时 $\int f$ 收敛；(3) $l=+\infty$ 且 $\int g$ 发散时 $\int f$ 发散。

常用 $g(x)=x^{-p}$。由于 $\ln^q x=o(x^\delta)$（$\delta>0$），当 $p\ne1$ 时 $\ln x$ 这类慢因子不影响判别结果：$p>1$ 收敛、$p<1$ 发散；临界情形 $p=1$ 则要看 $q$，$\int_1^{+\infty}\frac{(\ln x)^q}{x}\,\mathrm{d}x$ 当且仅当 $q<-1$ 时收敛。

!!! abstract "定理 2.4（Cauchy 积分判别法）"
    设 $f$ 在 $[1,+\infty)$ 上非负递减。则级数 $\sum_{n=1}^{\infty}f(n)$ 收敛当且仅当 $\int_1^{+\infty}f(x)\,\mathrm{d}x$ 收敛。

??? note "证明"
    **要证**：级数与积分同敛散。

    **已知**：(i) $f$ 非负递减，故对每个 $n\ge1$ 有 $f(n+1)\le\int_n^{n+1}f(x)\,\mathrm{d}x\le f(n)$；(ii) 正项级数收敛的充要条件是部分和有界；定理 2.1。

    **第一步**：对 $n=1,\dots,N-1$ 求和得 $\sum_{n=2}^{N}f(n)\le\int_1^N f(x)\,\mathrm{d}x\le\sum_{n=1}^{N-1}f(n)$。

    **第二步**：若积分收敛，则 $\int_1^N f$ 有界，由第一步左半得 $\sum_{n=2}^{N}f(n)$ 有界，再由 (ii) 知级数收敛；反之若级数收敛于 $S$，则 $\int_1^N f\le S$ 对一切 $N$ 成立，由定理 2.1 积分收敛。

    **结论**：两者同敛散。$\square$

与级数的关键差别：级数收敛必有通项 $f(n)\to0$，积分收敛却不要求 $f(x)\to0$。例如 $\int_0^{+\infty}\frac{x\,\mathrm{d}x}{1+x^6\sin^2x}$ 收敛，但 $f(n\pi)=n\pi$ 无界；按 $[n\pi,(n+1)\pi]$ 分段，第 $n$ 段积分不超过 $2\pi^2/n^2$，故由定理 2.1 收敛。

## 3. Dirichlet 与 Abel 判别（第二积分中值定理）

当 $f$ 变号时，比较判别法失效，但振荡可以产生抵消。处理抵消的核心工具是第二积分中值定理——分部求和的积分版本；它把 $\int fg$ 的估计化为 $\int f$ 的界与 $g$ 的单调性。

!!! abstract "定理 3.1（第二积分中值定理）"
    设 $f$ 在 $[a,b]$ 上可积，$g$ 在 $[a,b]$ 上单调。则存在 $\xi\in[a,b]$，使

    $$\int_a^b f(x)g(x)\,\mathrm{d}x=g(a)\int_a^\xi f(x)\,\mathrm{d}x+g(b)\int_\xi^b f(x)\,\mathrm{d}x.$$

    若 $g\ge0$ 且递减，还可取某个 $\xi$ 使右端化简为 $g(a)\int_a^\xi f$；若 $g\ge0$ 且递增，则可化简为 $g(b)\int_\xi^b f$。

证明用分割与 Abel 分部求和，把 $g(x)$ 换成左端点值，再用 $F(t)=\int_a^t f$ 的连续性和介值定理；这里直接引用结论。

!!! abstract "定理 3.2（Abel 引理）"
    设 $f$ 在 $[a,b]$ 上可积，$g$ 在 $[a,b]$ 上单调，且对一切 $A\in[a,b]$ 有 $\left|\int_a^A f\right|\le M$。则 $\left|\int_a^b f(x)g(x)\,\mathrm{d}x\right|\le M(|g(a)|+2|g(b)|)$。

!!! abstract "定理 3.3（Dirichlet 判别法）"
    设 $f,g$ 在每个 $[a,A]$ 上可积。若 (a) $g$ 在 $[a,+\infty)$ 上单调且 $\lim_{x\to+\infty}g(x)=0$；(b) $F(A)=\int_a^A f$ 在 $[a,+\infty)$ 上有界，则 $\int_a^{+\infty}f(x)g(x)\,\mathrm{d}x$ 收敛。

??? note "证明"
    **要证**：$\int_a^{+\infty}fg$ 满足定理 1.1 的 Cauchy 条件。

    **已知**：(i) 定理 3.2；(ii) 定理 1.1；(iii) 条件 (a)(b)，记 $|F(A)|\le M$。

    **第一步**：对 $A''>A'\ge a$，有 $\left|\int_{A'}^{A''}f\right|=|F(A'')-F(A')|\le2M$；在 $[A',A'']$ 上对 $f,g$ 用定理 3.2，得 $\left|\int_{A'}^{A''}fg\right|\le2M(|g(A')|+2|g(A'')|)$。

    **第二步**：若 $M=0$，由定理 3.2 便有 $\left|\int_{A'}^{A''}fg\right|=0$；设 $M>0$。由 $g(x)\to0$，对任意 $\varepsilon>0$ 取 $A_0$，使 $A>A_0$ 时 $|g(A)|<\varepsilon/(8M)$；于是 $A''>A'>A_0$ 时 $\left|\int_{A'}^{A''}fg\right|\le2M\cdot\frac{3\varepsilon}{8M}<\varepsilon$。

    **结论**：由定理 1.1，积分收敛。$\square$

!!! abstract "定理 3.4（Abel 判别法）"
    若 (a) $g$ 在 $[a,+\infty)$ 上单调有界；(b) $\int_a^{+\infty}f$ 收敛，则 $\int_a^{+\infty}f(x)g(x)\,\mathrm{d}x$ 收敛。

??? note "证明"
    **要证**：$\int_a^{+\infty}fg$ 收敛。

    **已知**：(i) 定理 3.3；(ii) $g$ 单调有界，故 $l=\lim_{x\to+\infty}g(x)$ 存在；(iii) $\int_a^{+\infty}f$ 收敛。

    **第一步**：$g-l$ 单调且 $\lim_{x\to+\infty}(g-l)=0$；由定理 3.3，$\int_a^{+\infty}f(g-l)$ 收敛。

    **第二步**：$\int_a^{+\infty}fg=\int_a^{+\infty}f(g-l)+l\int_a^{+\infty}f$，右端为两个收敛积分之和（常数可提出），故收敛。

    **结论**：$\int_a^{+\infty}fg$ 收敛。$\square$

积分 $\int_1^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x$ 是条件收敛的典型：$1/x$ 单调趋于零，$\int_1^A\sin x\,\mathrm{d}x$ 有界，故由 Dirichlet 判别法收敛；但绝对值积分发散（例 7.1）。

## 4. 瑕积分

瑕积分把「函数在端点无界」写成截断极限。它与无穷积分并非两套独立的理论：代换 $x=a+1/y$ 把瑕点送到无穷远，于是比较判别、Cauchy 准则、Dirichlet 与 Abel 判别都可平移过来。

!!! abstract "定义 4.1（瑕积分）"
    设 $f$ 在 $(a,b]$ 上有定义，在 $a$ 的任意右邻域内无界（称 $a$ 为**瑕点**），且对每个 $\varepsilon>0$，$f$ 在 $[a+\varepsilon,b]$ 上可积。若 $\lim_{\varepsilon\to0^+}\int_{a+\varepsilon}^{b}f(x)\,\mathrm{d}x$ 存在且有限，称 $\int_a^b f$ **收敛**，值为该极限；否则称**发散**。若 $a,b$ 都是瑕点，取 $c\in(a,b)$，定义 $\int_a^b f=\int_a^c f+\int_c^b f$ 并要求右端两个瑕积分都收敛；若瑕点在区间内部，也按同样方式分割。

!!! abstract "定理 4.1（化为无穷积分）"
    设 $a$ 为瑕点。作代换 $x=a+1/y$ 时 $\mathrm{d}x=-\mathrm{d}y/y^2$，$x\to a^+$ 对应 $y\to+\infty$，故

    $$\int_a^b f(x)\,\mathrm{d}x=\int_{1/(b-a)}^{+\infty}f\!\left(a+\frac1y\right)\frac{\mathrm{d}y}{y^2},$$

    只要一端收敛，另一端也收敛且等式成立；于是无穷积分的判别法可逐条用于瑕积分。

!!! abstract "定理 4.2（瑕积分的 Cauchy 准则）"
    积分 $\int_a^b f$ 收敛的充分必要条件是：对任意 $\varepsilon>0$ 存在 $\delta>0$，使当 $0<\eta,\eta'<\delta$ 时 $\left|\int_{a+\eta}^{a+\eta'}f(x)\,\mathrm{d}x\right|<\varepsilon$。

!!! abstract "定理 4.3（瑕积分的比较判别法）"
    设 $0\le f\le g$ 且两者在 $[a+\varepsilon,b]$ 上可积。若 $\int_a^b g$ 收敛，则 $\int_a^b f$ 收敛；若 $\int_a^b f$ 发散，则 $\int_a^b g$ 发散。

!!! abstract "定理 4.4（瑕积分的绝对收敛）"
    若 $\int_a^b|f|$ 收敛，则 $\int_a^b f$ 收敛；逆命题不成立，反例见例 7.2 的 $p=1$ 情形。

标准标尺是 $\int_a^b(x-a)^{-p}\,\mathrm{d}x$：$p<1$ 时收敛，$p\ge1$ 时发散（由定理 4.1 与定理 1.3 即得）。瑕积分同样有 Dirichlet 与 Abel 判别，通常先作定理 4.1 的代换化到无穷积分；例如 $\int_0^1\frac{\sin(1/x)}{x^p}\,\mathrm{d}x$ 化为 $\int_1^{+\infty}\frac{\sin t}{t^{2-p}}\,\mathrm{d}t$（例 7.2）。

## 5. 反常重积分

重积分的定义要求区域有界、函数有界；去掉其一会得到两类反常重积分。与一元情形最深刻的差别是：按「截取方式无关」的定义，重积分的可积性与绝对可积性等价，条件收敛现象不再出现。另一方面，累次积分的交换需要额外条件。

!!! abstract "定义 5.1（无界区域上的反常重积分）"
    设 $D\subset\mathbb{R}^2$ 无界，$f$ 在 $D$ 的每个有界子区域上可积。取一条面积为零的曲线 $\Gamma$ 从 $D$ 中截出有界子区域 $D_\Gamma$，记 $d(\Gamma)=\inf\{\sqrt{x^2+y^2}:(x,y)\in\Gamma\}$。若 $\lim_{d(\Gamma)\to+\infty}\iint_{D_\Gamma}f(x,y)\,\mathrm{d}x\mathrm{d}y$ 存在、有限且与 $\Gamma$ 的取法无关，则称 $f$ 在 $D$ 上**反常可积**，值为该极限。例如 $\Gamma=\{x^2+y^2=R^2\}$ 在 $D$ 内的部分对应 $D_\Gamma=D\cap\{x^2+y^2\le R^2\}$。

!!! abstract "定理 5.1（非负函数的判据）"
    设 $f\ge0$ 且在 $D$ 的每个有界子区域上可积，取一列由曲线 $\Gamma_n$ 截出的 $D_n$，满足 $D_1\subset D_2\subset\cdots$ 且 $d(\Gamma_n)\to+\infty$。则 $\iint_D f$ 收敛当且仅当 $\sup_n\iint_{D_n}f<+\infty$；收敛时其值为该上确界。

!!! abstract "定理 5.2（比较判别法）"
    若在 $D$ 上 $0\le f\le g$，则 $\iint_D g$ 收敛推出 $\iint_D f$ 收敛；$\iint_D f$ 发散推出 $\iint_D g$ 发散。

!!! abstract "定理 5.3（可积与绝对可积等价）"
    设 $D$ 是 $\mathbb{R}^2$ 中的无界区域。则 $f$ 在 $D$ 上反常可积当且仅当 $|f|$ 在 $D$ 上反常可积。

证明依靠 $f=f^+-f^-$、比较判别法以及定理 5.1；若 $|f|$ 不可积，则正部或负部不可积，可在不断增大的截取区域上使积分值偏离任何极限。这一等价性与一元情形不同（定理 1.2 的逆命题不成立），是重积分理论的关键点。

!!! abstract "定义 5.2（无界函数的反常重积分）"
    设 $D$ 有界，$p_0\in D$ 是 $f$ 的瑕点（$f$ 在 $D\setminus\{p_0\}$ 上有定义而在 $p_0$ 附近无界）。取 $D$ 中一条分段光滑闭曲线 $\Gamma$ 包围 $p_0$，记其内部为 $\sigma$，$\rho(\Gamma)=\sup\{\|\boldsymbol p-\boldsymbol p_0\|:\boldsymbol p\in\Gamma\}$。若 $\lim_{\rho(\Gamma)\to0}\iint_{D\setminus\sigma}f$ 存在、有限且与 $\Gamma$ 无关，则称该反常重积分收敛，值为该极限。瑕曲线的情形类似，用管状邻域代替 $\sigma$。

!!! abstract "定理 5.4（径向 $p$ 型积分）"
    设 $a>0$。则 $\iint_{x^2+y^2\le a^2}(x^2+y^2)^{-p/2}\,\mathrm{d}x\mathrm{d}y$ 当 $p<2$ 时收敛、当 $p\ge2$ 时发散；$\iint_{x^2+y^2\ge a^2}(x^2+y^2)^{-p/2}\,\mathrm{d}x\mathrm{d}y$ 当 $p>2$ 时收敛、当 $p\le2$ 时发散。

换元是计算反常重积分的主要工具；极坐标下 $\mathrm{d}x\mathrm{d}y=r\,\mathrm{d}r\,\mathrm{d}\theta$，定理 5.4 的阈值 $p=2$ 就是由因子 $r$ 造成的。另一方面，累次积分不能随意交换：在 $D=[0,1]\times[0,+\infty)$ 上取 $f(x,y)=(2-xy)xy\mathrm{e}^{-xy}$，两个累次积分分别为 $0$ 与 $1$；这里 $\iint_D|f|$ 发散（固定 $x$ 对 $y$ 积分后出现因子 $1/x$，再对 $x$ 积分发散），故由定理 5.3 该反常重积分本身不存在。这说明交换积分次序不能只看两个累次积分各自收敛，而要先验证绝对可积（或非负性）。

## 6. Cauchy 主值与典型例子

有些积分本身发散，但在对称截断下极限存在；Cauchy 主值记录的就是这种对称信息，不能代替收敛。

!!! abstract "定义 6.1（Cauchy 主值）"
    若 $\lim_{A\to+\infty}\int_{-A}^{A}f(x)\,\mathrm{d}x$ 存在，称其为 $\int_{-\infty}^{+\infty}f$ 的 **Cauchy 主值**，记 $\mathrm{P.V.}\int_{-\infty}^{+\infty}f$。若 $c$ 是 $[a,b]$ 内唯一的瑕点，定义 $\mathrm{P.V.}\int_a^b f=\lim_{\varepsilon\to0^+}\left(\int_a^{c-\varepsilon}f+\int_{c+\varepsilon}^b f\right)$。

!!! abstract "定理 6.1（收敛蕴含主值存在）"
    若无穷积分或瑕积分收敛，则其 Cauchy 主值存在且等于积分值；逆命题不成立。例如 $\int_{-\infty}^{+\infty}x\,\mathrm{d}x$ 发散而 $\mathrm{P.V.}\int_{-\infty}^{+\infty}x\,\mathrm{d}x=0$，$\int_{-1}^{1}x^{-1}\,\mathrm{d}x$ 发散而 $\mathrm{P.V.}\int_{-1}^{1}x^{-1}\,\mathrm{d}x=0$。

主值依赖于对称截断：$\lim_{A\to+\infty}\int_{-A}^{A}f$ 存在不保证 $\lim_{A,A'\to+\infty}\int_{-A}^{A'}f$ 存在。因此在计算主值时要明确写出对称的截取方式，不能用它来声明原积分收敛。

把常见标尺放在一起：一维无穷积分 $\int_1^{+\infty}x^{-p}\,\mathrm{d}x$ 的阈值是 $p>1$，一维瑕积分 $\int_0^1x^{-p}\,\mathrm{d}x$ 的阈值是 $p<1$，二维径向积分在圆盘内的阈值是 $p<2$、在圆盘外的阈值是 $p>2$；带振荡的 $\int_1^{+\infty}x^{-\alpha}\sin x\,\mathrm{d}x$ 对每个 $\alpha>0$ 收敛，但只在 $\alpha>1$ 时绝对收敛。

## 例题

!!! example "例 7.1（$\sin x/x$ 的条件收敛性）"
    证明 $\int_1^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x$ 收敛，但 $\int_1^{+\infty}\frac{|\sin x|}{x}\,\mathrm{d}x$ 发散。

??? note "解答"
    **解**：对任意 $A>1$，有 $\left|\int_1^A\sin x\,\mathrm{d}x\right|=|\cos1-\cos A|\le2$，且 $1/x$ 在 $[1,+\infty)$ 上单调递减趋于 0，故由定理 3.3 知原积分收敛。

    绝对发散性：$|\sin x|\ge\sin^2x=\frac{1-\cos2x}{2}$，所以 $\frac{|\sin x|}{x}\ge\frac{1}{2x}-\frac{\cos2x}{2x}$。由 Dirichlet 判别法 $\int_1^{+\infty}\frac{\cos2x}{x}\,\mathrm{d}x$ 收敛，而 $\int_1^{+\infty}\frac{\mathrm{d}x}{2x}$ 发散，故 $\int_1^{+\infty}\frac{|\sin x|}{x}\,\mathrm{d}x$ 发散，原积分条件收敛。

!!! example "例 7.2（瑕点处的振荡）"
    讨论 $\int_0^1\frac{\sin(1/x)}{x^p}\,\mathrm{d}x$（$p>0$）的绝对收敛性与条件收敛性。

??? note "解答"
    **解**：$x=0$ 是瑕点。令 $t=1/x$，则 $\mathrm{d}x=-\mathrm{d}t/t^2$，积分化为 $\int_1^{+\infty}\frac{\sin t}{t^{2-p}}\,\mathrm{d}t$。

    当 $0<p<1$ 时，$2-p>1$，且 $\left|\frac{\sin t}{t^{2-p}}\right|\le\frac{1}{t^{2-p}}$，故绝对收敛。

    当 $1\le p<2$ 时，$t^{p-2}$ 单调递减趋于 0，而 $\int_1^A\sin t\,\mathrm{d}t$ 有界，由 Dirichlet 判别法收敛；绝对积分发散可由 $\frac{|\sin t|}{t^{2-p}}\ge\frac{|\sin t|}{t}$ 与例 7.1 的比较得到，故此时条件收敛。

    当 $p\ge2$ 时，在区间 $[2k\pi,(2k+1)\pi]$ 上 $\left|\int_{2k\pi}^{(2k+1)\pi}t^{p-2}\sin t\,\mathrm{d}t\right|\ge2(2k\pi)^{p-2}$，不趋于 0，由 Cauchy 准则积分发散。

    综上，$0<p<1$ 绝对收敛，$1\le p<2$ 条件收敛，$p\ge2$ 发散。

!!! example "例 7.3（二维径向积分的阈值）"
    用极坐标讨论 $\iint_{x^2+y^2\le a^2}\frac{\mathrm{d}x\mathrm{d}y}{(x^2+y^2)^{p/2}}$ 与 $\iint_{x^2+y^2\ge a^2}\frac{\mathrm{d}x\mathrm{d}y}{(x^2+y^2)^{p/2}}$（$a>0$）的敛散性。

??? note "解答"
    **解**：极坐标下 $\mathrm{d}x\mathrm{d}y=r\,\mathrm{d}r\,\mathrm{d}\theta$。对圆盘，截去 $r<\varepsilon$ 后 $\iint_{\varepsilon\le r\le a}r^{-p}\,\mathrm{d}x\mathrm{d}y=2\pi\int_\varepsilon^a r^{1-p}\,\mathrm{d}r$，故当且仅当 $p<2$ 时极限有限（$p=2$ 时为 $2\pi\ln(a/\varepsilon)$）。

    对外部区域 $r\ge a$，$\iint_{a\le r\le R}r^{-p}\,\mathrm{d}x\mathrm{d}y=2\pi\int_a^R r^{1-p}\,\mathrm{d}r$，故当且仅当 $p>2$ 时收敛。阈值由一维的 $p=1$ 变为 $p=2$，原因是面积元多出因子 $r$。

## 习题

!!! question "习题 1"
    设 $f$ 在 $[a,+\infty)$ 上连续，$\int_a^{+\infty}f(x)\,\mathrm{d}x$ 收敛。若 $\lim_{x\to+\infty}f(x)$ 存在，证明它必为 0。

!!! question "习题 2"
    讨论 $\int_0^1\frac{\ln x}{1-x^2}\,\mathrm{d}x$ 的敛散性，并求其值。

!!! question "习题 3"
    用极坐标讨论 $\iint_{x^2+y^2\le1}\frac{\mathrm{d}x\mathrm{d}y}{(1-x^2-y^2)^p}$ 的敛散性；当它收敛时求其值。

??? note "习题答案"
    **1**：若 $b=\lim_{x\to+\infty}f(x)\ne0$，取 $A$ 使 $x\ge A$ 时 $|f(x)|>|b|/2$，则 $\left|\int_A^B f(x)\,\mathrm{d}x\right|>\frac{|b|}{2}(B-A)$。由定理 1.1，只要选 $B-A>2\varepsilon/|b|$ 就违反 Cauchy 条件，故 $b=0$。

    **2**：$x=0$ 是瑕点，$x=1$ 不是瑕点（$\lim_{x\to1}\frac{\ln x}{1-x^2}=-\frac12$）。在 $x=0$ 附近，$1-x^2\ge1/2$，故 $\left|\frac{\ln x}{1-x^2}\right|\le2|\ln x|$，而 $\int_0^1|\ln x|\,\mathrm{d}x$ 收敛，所以原积分收敛。由 $\frac{1}{1-x^2}=\sum_{n=0}^{\infty}x^{2n}$ 及 $\int_0^1x^{2n}\ln x\,\mathrm{d}x=-\frac{1}{(2n+1)^2}$，得 $\int_0^1\frac{\ln x}{1-x^2}\,\mathrm{d}x=-\sum_{n=0}^{\infty}\frac{1}{(2n+1)^2}=-\frac{\pi^2}{8}$。

    **3**：极坐标下该积分等于 $2\pi\int_0^1\frac{r\,\mathrm{d}r}{(1-r^2)^p}$。令 $u=1-r^2$，得 $\pi\int_0^1u^{-p}\,\mathrm{d}u$，故当且仅当 $p<1$ 时收敛，此时值为 $\frac{\pi}{1-p}$。

## 相关页面

- [Riemann 积分与重积分](riemann-integral.md)：可积性判据、累次积分与换元公式，反常重积分的定义正是以此为基础。
- [实数理论](real-numbers.md)：Cauchy 收敛准则与确界原理，是定理 1.1 与单调有界判据的来源。
- [连续性与收敛性](continuity-convergence.md)：函数极限、一致收敛与函数项级数，对应本页的截断极限与判别法。
- [一元函数积分学](../calculus/single-variable-integral.md)：反常积分的定义与直接计算、$p$ 积分等基本例子。
- [无穷级数与傅里叶展开](../calculus/series.md)：正项级数比较、Dirichlet 与 Abel 判别，是本页判别法的平行版本。
- [测度与积分](../real-analysis/measure-integral.md)：把可积与累次积分理论系统化，可对照本页的定理 5.3 与交换次序的注意事项。
- [含参量积分与 Gamma 函数](parameter-integrals.md) 与 [数项级数理论](series-of-numbers.md)：积分判别法与一致收敛判别在这里互相呼应。
