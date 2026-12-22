# 乘积测度与重积分

一元积分把「面积」变成「原函数之差」，多元积分则要先把一维的测度乘成高维的测度。乘积测度的构造只有一种自然选择：矩体的体积必须满足 $|I\times J|=|I|\cdot|J|$，其余由 Carathéodory 扩张决定。真正的问题是换序：重积分能不能拆成两次一元积分？Tonelli 定理对非负函数无条件给出肯定答案，Fubini 定理把它推广到可积函数，而截面测度公式不过是 Tonelli 定理取 $f=\mathbf{1}_E$ 的特例。

!!! tip "前置与后续"
    - 前置：[测度的构造：从外测度到可测集](measure-construction.md) 的 Carathéodory 扩张与零测集、[积分收敛定理：把极限搬进积分号](convergence-theorems.md) 的 Levi 引理与控制收敛，是本页全部证明的工具。
    - 后续：[L^p 空间与 Fourier 变换](lp-fourier.md) 用本页的换序定理证明卷积不等式与 Plancherel 定理；[多元积分](../calculus/multiple-integrals.md) 的 Riemann 重积分是本页结论在连续函数上的特例。

## 1. 乘积空间与乘积测度

把 $\mathbb{R}^n$ 写成 $\mathbb{R}^p\times\mathbb{R}^q$，$n=p+q$，点记作 $(x,y)$。矩体 $I\times J$ 的体积只能是 $|I|\cdot|J|$：把 $I$ 分成 $m$ 份、$J$ 分成 $k$ 份，小矩体个数是 $mk$，体积相加正好给出乘积。这条乘法规则决定了整个乘积测度。

!!! abstract "定义 1.1（乘积 $\sigma$-代数）"
    设 $\mathcal{B}_p$、$\mathcal{B}_q$ 分别是 $\mathbb{R}^p$、$\mathbb{R}^q$ 的 Borel $\sigma$-代数。称 $\mathcal{B}_p\otimes\mathcal{B}_q=\sigma\big(\{E\times F:\ E\in\mathcal{B}_p,\ F\in\mathcal{B}_q\}\big)$ 为乘积 $\sigma$-代数；它与 $\mathbb{R}^{p+q}$ 的 Borel $\sigma$-代数 $\mathcal{B}_{p+q}$ 相等。

!!! abstract "定义 1.2（乘积测度）"
    在矩形 $I\times J$ 上令 $\mu(I\times J)=|I|\cdot|J|$。矩形全体对有限交封闭、对差可分解成有限个不交矩形之并（构成半环），$\mu$ 在其上可数可加；按 Carathéodory 扩张，得到 $\mathcal{B}_p\otimes\mathcal{B}_q$ 上的测度，记 $m_p\times m_q$，并补上零测集使其完备。

!!! abstract "定理 1.1（乘积测度的存在唯一性）"
    存在唯一的测度 $m$ 定义在 $\mathcal{B}_p\otimes\mathcal{B}_q$ 上，使 $m(I\times J)=|I|\cdot|J|$ 对一切矩体成立；这样的测度是 $\sigma$-有限的，且由它在矩形上的值唯一决定。

??? note "证明"
    **要证**：矩形上的 $\mu$ 可数可加，且扩张唯一。

    **第一步（有限可加）**：把一个矩形用超平面网细分，各小矩形体积相加等于原体积，故 $\mu$ 在半环上有限可加。

    **第二步（可数可加）**：设 $R=\bigcup_k R_k$ 是矩形的可数不交分解。对每个 $K$，$\sum_{k\le K}\mu(R_k)\le\mu(R)$；反向不等式用紧性把可数覆盖化为有限覆盖，尾部用 $\varepsilon$ 控制，令 $\varepsilon\to0$ 即得 $\sum_k\mu(R_k)=\mu(R)$。

    **第三步（扩张）**：半环上的可数可加预测度按 $\mu^*(E)=\inf\sum_k\mu(R_k)$ 扩张，由 Carathéodory 定理得 $\sigma(\text{半环})$ 上的测度。

    **第四步（唯一）**：矩形族是生成 $\mathcal{B}_p\otimes\mathcal{B}_q$ 的 $\pi$-系统，两个 $\sigma$-有限测度若在其上相等则处处相等。$\square$

## 2. Tonelli 定理：非负函数可以无条件换序

对非负可测函数，重积分与累次积分相等，不需要任何可积性假设——两边都可能等于 $+\infty$。证明的办法是把函数从示性函数一路「爬」到非负可测函数：矩形上直接算，开集上用不交矩形分解，可测集上用递减开集逼近，简单函数用线性性，最后用 Levi 定理取单调极限。

!!! abstract "定理 2.1（Tonelli 定理）"
    设 $f(x,y)$ 是 $\mathbb{R}^p\times\mathbb{R}^q$ 上的非负可测函数。则 (A) 对几乎处处的 $x$，$f(x,\cdot)$ 是 $\mathbb{R}^q$ 上的非负可测函数；(B) $F_f(x)=\int_{\mathbb{R}^q}f(x,y)\,dy$ 是 $\mathbb{R}^p$ 上的非负可测函数；(C)

    $$\int_{\mathbb{R}^p}F_f(x)\,dx=\int_{\mathbb{R}^p}\!dx\!\int_{\mathbb{R}^q}f(x,y)\,dy=\int_{\mathbb{R}^{p+q}}f\,dxdy=\int_{\mathbb{R}^q}\!dy\!\int_{\mathbb{R}^p}f(x,y)\,dx.$$

??? note "证明"
    **要证**：满足 (A)(B)(C) 的非负可测函数全体包含一切非负可测函数。

    **第一步（示性函数）**：$f=\mathbf{1}_{I\times J}$ 时，$F_f=|J|\mathbf{1}_I$，(A)(B)(C) 直接验证；由线性性，非负简单函数也满足。

    **第二步（开集与可测集）**：开集是半开闭矩体的可数不交并，用 Levi 定理过渡；一般可测集用递减开集逼近，差的测度趋于零。

    **第三步（简单函数到一般函数）**：非负可测函数是简单函数渐升列的极限，对 $F_{f_k}$ 用 Levi 定理，两次单调极限保持 (C) 中的等式。$\square$

换序对 Riemann 积分并不成立：在 $[0,1]^2$ 中取一个稠密集 $E$，使任一平行于坐标轴的直线至多与 $E$ 交于一点，令 $f=\mathbf{1}_E$。则 $f$ 不是 Riemann 可积的，但两个累次 Riemann 积分都等于 $0$。这说明 Tonelli 定理用的是 Lebesgue 积分的可数可加性，而不是连续性。

## 3. Fubini 定理：可积函数的换序

非负性一旦失去，换序就需要可积性作保。办法是拆成正部与负部：$f=f^{+}-f^{-}$，对两个非负函数分别用 Tonelli 定理，再把有限的两个积分相减。

!!! abstract "定理 3.1（Fubini 定理）"
    设 $f\in L(\mathbb{R}^{p+q})$。则 (A) 对几乎处处的 $x$，$f(x,\cdot)\in L(\mathbb{R}^q)$；(B) $x\mapsto\int_{\mathbb{R}^q}f(x,y)\,dy$ 属于 $L(\mathbb{R}^p)$；(C)

    $$\int_{\mathbb{R}^{p+q}}f\,dxdy=\int_{\mathbb{R}^p}\!dx\!\int_{\mathbb{R}^q}f(x,y)\,dy=\int_{\mathbb{R}^q}\!dy\!\int_{\mathbb{R}^p}f(x,y)\,dx.$$

??? note "证明"
    **要证**：三个积分相等且中间量可积。

    **第一步（拆正负部）**：$f^{+},f^{-}\ge0$ 且都可积，对它们分别用 Tonelli 定理。

    **第二步（相减）**：Tonelli 给出 $\int f^{\pm}dxdy=\int dx\int f^{\pm}dy$，且 $F_{f^{\pm}}$ 几乎处处有限（因其积分有限）。

    **第三步（得结论）**：$f=f^{+}-f^{-}$，在几乎处处的 $x$ 上 $f(x,\cdot)$ 可积，且 $\int f\,dxdy=\int F_{f^{+}}dx-\int F_{f^{-}}dx=\int dx\int f\,dy$；另一顺序对称。$\square$

注意：两个累次积分存在且相等，并不能保证 $f$ 可积——Fubini 定理的 (B) 恰恰是在断言两个累次积分的绝对值可积。实际计算时若被积函数变号且不知可积性，应先用 $|f|$ 做 Tonelli 判断。

有了 Tonelli 定理，乘积集的测度公式立刻可得。

!!! abstract "定理 3.2（可测乘积集的测度相乘）"
    设 $E\subset\mathbb{R}^p$、$F\subset\mathbb{R}^q$ 可测。则 $E\times F$ 是 $\mathbb{R}^{p+q}$ 中的可测集，且

    $$m(E\times F)=m(E)\cdot m(F).$$

??? note "证明"
    **要证**：可测性与测度公式。

    **第一步（可测性）**：把 $E,F$ 写成可数个有界闭集之并与零测集之并（外开内闭逼近）。有界闭集之积是闭集，可数个这样的积取并仍可测；$E\times F$ 与其余部分的差落在零测集之积中，后者被总测度任意小的矩形覆盖，仍零测。

    **第二步（测度）**：$\mathbf{1}_{E\times F}(x,y)=\mathbf{1}_E(x)\mathbf{1}_F(y)$，对非负可测函数 $\mathbf{1}_E(x)\mathbf{1}_F(y)$ 用 Tonelli 定理，得

    $$m(E\times F)=\int_{\mathbb{R}^p}\mathbf{1}_E(x)\,dx\int_{\mathbb{R}^q}\mathbf{1}_F(y)\,dy=m(E)m(F).$$

    **第三步（无穷情形）**：若 $m(E)$ 或 $m(F)$ 为无穷，先取有界截断再用 Levi 定理取极限。$\square$

## 4. 截面测度与积分的几何意义

Tonelli 定理取 $f=\mathbf{1}_E$，就把「重积分」翻译成「截面的测度积分」。这条截面公式是理解重积分几何意义的钥匙：积分的值就是下方图形的测度。

!!! abstract "定义 4.1（截面）"
    设 $E\subset\mathbb{R}^{p+q}$。对 $x\in\mathbb{R}^p$，称 $E(x)=\{y\in\mathbb{R}^q:(x,y)\in E\}$ 为 $E$ 在 $x$ 处的截面；对函数 $f$，称 $f_x(y)=f(x,y)$ 为 $f$ 在 $x$ 处的截函数。

!!! abstract "定理 4.1（截面测度公式）"
    设 $E$ 是 $\mathbb{R}^{p+q}$ 中的可测集。则对几乎处处的 $x$，$E(x)$ 是 $\mathbb{R}^q$ 中的可测集，$x\mapsto m(E(x))$ 是 $\mathbb{R}^p$ 上的可测函数，且

    $$m(E)=\int_{\mathbb{R}^p}m\big(E(x)\big)\,dx.$$

??? note "证明"
    **要证**：截面可测且积分公式成立。

    **第一步（用 Tonelli）**：在 Tonelli 定理中取 $f=\mathbf{1}_E$，则 $F_f(x)=\int\mathbf{1}_E(x,y)dy=m(E(x))$。

    **第二步（结论）**：由定理 2.1 的 (A)(B)(C) 得 $E(x)$ 几乎处处可测、$m(E(x))$ 可测，且 $m(E)=\int F_f(x)dx=\int m(E(x))dx$。$\square$

推论：$m(E)=0$ 当且仅当对几乎处处的 $x$，$m(E(x))=0$。同样地，对函数 $f$ 有 $\int f\,dxdy=\int dx\int f(x,y)dy$（在 Tonelli 或 Fubini 的条件下）。

!!! abstract "定理 4.2（图形的测度为零）"
    设 $f$ 是 $E\subset\mathbb{R}^n$ 上的非负可测函数，$G_f=\{(x,f(x)):x\in E\}\subset\mathbb{R}^{n+1}$。则 $m(G_f)=0$。

??? note "证明"
    **要证**：图形可被总测度任意小的集合盖住。

    **第一步（分层）**：对 $\varepsilon>0$，令 $E_k=\{x\in E:k\varepsilon\le f(x)<(k+1)\varepsilon\}$，则 $G_f\subset\bigcup_k E_k\times[k\varepsilon,(k+1)\varepsilon]$。

    **第二步（估计）**：由定理 3.2，$m(E_k\times[k\varepsilon,(k+1)\varepsilon])=\varepsilon\,m(E_k)$，故 $m^*(G_f)\le\varepsilon\sum_k m(E_k)=\varepsilon\,m(E)$。

    **第三步（令 ε 趋于零）**：$\varepsilon$ 任意，得 $m(G_f)=0$。$\square$

下方的图形 $\{(x,y):x\in E,\ 0\le y\le f(x)\}$ 等于柱体 $E\times[0,\infty)$ 减去上方区域 $\{(x,y):x\in E,\ y>f(x)\}$；后者由 $f$ 可测可知可测，故图形可测，再由截面公式，其测度等于 $\int_E f(x)dx$。这就是「积分是曲边梯形面积」在 Lebesgue 理论中的精确版本：面积不靠分割求和，靠截面测度积分。

## 5. 卷积与分布函数

重积分的两个标准应用是卷积与分布函数。卷积把两个一元函数「混合」成一个，$L^1$ 范数不超过范数之积；分布函数把函数的「高度」换成集合的测度，$L^p$ 范数可以写成分布函数的加权积分。两者的证明都只用到 Tonelli 定理。

!!! abstract "定理 5.1（卷积的 $L^1$ 估计）"
    设 $f,g\in L(\mathbb{R}^n)$。则对几乎处处的 $x$，$(f*g)(x)=\int_{\mathbb{R}^n}f(x-y)g(y)\,dy$ 存在且有限，$f*g\in L(\mathbb{R}^n)$，且 $\|f*g\|_1\le\|f\|_1\|g\|_1$。

??? note "证明"
    **要证**：卷积几乎处处存在且范数受控。

    **第一步（非负情形）**：设 $f,g\ge0$。对 $\mathbb{R}^n\times\mathbb{R}^n$ 上的非负可测函数 $f(x-y)g(y)$ 用 Tonelli 定理，先对 $y$ 后对 $x$ 积分得

    $$\int_{\mathbb{R}^n}(f*g)(x)\,dx=\int_{\mathbb{R}^n}g(y)\,dy\int_{\mathbb{R}^n}f(x-y)\,dx=\|f\|_1\|g\|_1<\infty.$$

    故 $(f*g)(x)$ 几乎处处有限。

    **第二步（一般情形）**：$|f*g|\le|f|*|g|$，用第一步于 $|f|,|g|$ 即得 $\|f*g\|_1\le\||f|*|g|\|_1=\|f\|_1\|g\|_1$。$\square$

!!! abstract "定理 5.2（分布函数与 $L^p$ 范数）"
    设 $f$ 在 $E$ 上可测，$f_*(\lambda)=m(\{x\in E:|f(x)|>\lambda\})$。则对 $1\le p<\infty$，

    $$\int_E|f(x)|^p\,dx=p\int_0^{\infty}\lambda^{p-1}f_*(\lambda)\,d\lambda.$$

??? note "证明"
    **要证**：将 $|f|^p$ 写成分布函数的积分。

    **第一步（用 Tonelli）**：对 $E\times(0,\infty)$ 上的非负可测函数 $F(x,\lambda)=p\lambda^{p-1}\mathbf{1}_{\{|f(x)|>\lambda\}}$ 用 Tonelli 定理，先对 $x$ 积分得 $\int_EF(x,\lambda)dx=p\lambda^{p-1}f_*(\lambda)$。

    **第二步（交换）**：$\int_0^{\infty}p\lambda^{p-1}f_*(\lambda)d\lambda=\int_E dx\int_0^{|f(x)|}p\lambda^{p-1}d\lambda$。

    **第三步（内层积分）**：内层等于 $|f(x)|^p$，故等式成立。$\square$

## 6. $L^p$ 空间：Hölder、Minkowski 与广义 Minkowski

把重积分用于范数，可以得到 $L^p$ 空间的三条基本不等式。前两条是有限维 $p$ 范数不等式的积分版本；第三条「广义 Minkowski」是 Fubini 型不等式，它把「先积分再取范数」与「先取范数再积分」比较，证明只用 Tonelli 定理与 Hölder 不等式。

!!! abstract "定义 6.1（$L^p$ 范数）"
    设 $1\le p<\infty$，$f$ 在 $E$ 上可测，记 $\|f\|_p=\big(\int_E|f(x)|^p dx\big)^{1/p}$；$L^p(E)$ 为 $\|f\|_p<\infty$ 的函数全体。$p=\infty$ 时取本性上确界。

!!! abstract "定理 6.1（Hölder 不等式）"
    设 $1\le p\le\infty$，$p'$ 为共轭指标（$1/p+1/p'=1$）。若 $f\in L^p(E)$、$g\in L^{p'}(E)$，则 $\|fg\|_1\le\|f\|_p\|g\|_{p'}$。

!!! abstract "定理 6.2（Minkowski 不等式）"
    设 $1\le p\le\infty$，$f,g\in L^p(E)$。则 $\|f+g\|_p\le\|f\|_p+\|g\|_p$。

两条不等式的证明都归结为 Young 不等式 $ab\le a^p/p+b^{p'}/p'$（对 $p'=\infty$ 直接估计），本页不重复。真正体现重积分作用的是下面的积分形式。

!!! abstract "定理 6.3（广义 Minkowski 不等式）"
    设 $f(x,y)$ 在 $\mathbb{R}^p\times\mathbb{R}^q$ 上可测，对几乎处处的 $y$ 有 $f(\cdot,y)\in L^p(\mathbb{R}^p)$，$1\le p<\infty$，且

    $$\int_{\mathbb{R}^q}\Big(\int_{\mathbb{R}^p}|f(x,y)|^p\,dx\Big)^{1/p}dy=M<\infty.$$

    则

    $$\Big(\int_{\mathbb{R}^p}\Big|\int_{\mathbb{R}^q}f(x,y)\,dy\Big|^p dx\Big)^{1/p}\le M.$$

??? note "证明"
    **要证**：先对 $y$ 积分再取 $p$ 范数，不超过先取范数再对 $y$ 积分。

    **第一步（对偶刻画）**：由 Hölder 不等式，$\|H\|_p=\sup\big\{\int H\varphi:\ \|\varphi\|_{p'}\le1\big\}$，其中 $H(x)=\int f(x,y)dy$。

    **第二步（Tonelli 换序）**：对 $\varphi\ge0$ 简单可积，$\int H(x)\varphi(x)dx=\int dy\int f(x,y)\varphi(x)dx$。

    **第三步（对 $x$ 用 Hölder）**：对每个 $y$，$\int f(x,y)\varphi(x)dx\le\|f(\cdot,y)\|_p\|\varphi\|_{p'}$，故

    $$\int H\varphi\,dx\le\|\varphi\|_{p'}\int_{\mathbb{R}^q}\|f(\cdot,y)\|_p\,dy=M\|\varphi\|_{p'}.$$

    **第四步（取上确界）**：对一切 $\|\varphi\|_{p'}\le1$ 取上确界，得 $\|H\|_p\le M$。$\square$

推论（Hardy 不等式）：取 $p>1$，$f\in L^p((0,\infty))$，令 $F(x)=\frac1x\int_0^x f(t)dt$，则 $\|F\|_p\le\frac{p}{p-1}\|f\|_p$。把 $F$ 写成 $F(x)=\int_0^1f(xu)\,du$，套用定理 6.3 便得 $\|F\|_p\le\int_0^1u^{-1/p}\|f\|_p\,du=\frac{p}{p-1}\|f\|_p$。

## 例题

!!! example "例 3.1（用 Tonelli 算一个二重积分）"
    计算 $\displaystyle\int_0^{\infty}\!\!\int_0^{\infty}y\,e^{-(1+x^2)y^2}\,dy\,dx$。

??? note "解答"
    **第一步（非负性）**：被积函数非负可测，Tonelli 定理允许任意换序。

    **第二步（先对 y 积分）**：$\int_0^{\infty}ye^{-(1+x^2)y^2}dy=\dfrac{1}{2(1+x^2)}$，故原积分为 $\dfrac12\int_0^{\infty}\dfrac{dx}{1+x^2}=\dfrac{\pi}{4}$。

    **第三步（换序核对）**：先对 $x$ 积分得 $\int_0^{\infty}ye^{-y^2}\cdot\dfrac{\sqrt{\pi}}{2y}dy=\dfrac{\sqrt{\pi}}{2}\cdot\dfrac{\sqrt{\pi}}{2}=\dfrac{\pi}{4}$，与第二步一致。$\square$

!!! example "例 3.2（锥体的体积）"
    设 $E\subset\mathbb{R}^{n-1}$ 可测，$h>0$，$A=\{(az,ah):z\in E,\ 0\le a\le1\}\subset\mathbb{R}^n$ 是以 $E$ 为底、高为 $h$、顶点在原点的锥。证明 $m(A)=\dfrac{h}{n}m(E)$。

??? note "解答"
    **第一步（截面）**：高度 $t=ah$ 处的截面是 $A_t=(t/h)E$，故 $m(A_t)=(t/h)^{n-1}m(E)$。

    **第二步（截面公式）**：$m(A)=\int_0^h m(A_t)dt=m(E)\int_0^h(t/h)^{n-1}dt$。

    **第三步（算积分）**：$\int_0^h(t/h)^{n-1}dt=h/n$，故 $m(A)=\dfrac{h}{n}m(E)$。$\square$

!!! example "例 6.1（有限测度集上 $L^p$ 的嵌入）"
    设 $m(E)<\infty$，$0<p_1<p_2\le\infty$。证明 $L^{p_2}(E)\subset L^{p_1}(E)$，且 $\|f\|_{p_1}\le m(E)^{1/p_1-1/p_2}\|f\|_{p_2}$。

??? note "解答"
    **第一步（Hölder）**：设 $p_2<\infty$，令 $r=p_2/p_1>1$，则 $\int_E|f|^{p_1}=\int_E|f|^{p_1}\cdot1$，对 $|f|^{p_1}$ 与 $1$ 用 Hölder 不等式，共轭指标为 $r$ 与 $r'$，得

    $$\int_E|f|^{p_1}\le\Big(\int_E|f|^{p_2}\Big)^{p_1/p_2}\big(m(E)\big)^{1-p_1/p_2}.$$

    **第二步（开 $p_1$ 次方）**：两端取 $1/p_1$ 次方即得 $\|f\|_{p_1}\le m(E)^{1/p_1-1/p_2}\|f\|_{p_2}$。

    **第三步（$p_2=\infty$）**：$\|f\|_{p_1}^{p_1}\le\|f\|_\infty^{p_1}m(E)$，同样成立。$\square$

## 习题

1. 设 $f_1(y,z)$、$f_2(x,z)$、$f_3(x,y)$ 是 $\mathbb{R}^2$ 上的非负可测函数，记 $I_1=\iint f_1\,dydz$、$I_2=\iint f_2\,dxdz$、$I_3=\iint f_3\,dxdy$。证明

    $$\int_{\mathbb{R}^3}f_1(y,z)f_2(x,z)f_3(x,y)\,dxdydz=I_1I_2I_3.$$

2. 设 $A,B\subset\mathbb{R}^n$ 可测。证明 $\displaystyle\int_{\mathbb{R}^n}m\big((A-\{x\})\cap B\big)\,dx=m(A)m(B)$。
3. 设 $1<p<\infty$，$\|f_k-f\|_p\to0$、$\|g_k-g\|_p\to0$，且 $\|f_k\|_p\le M$。证明 $\|f_kg_k-fg\|_1\to0$。

??? note "习题答案"
    **1.** 三次使用 Tonelli 定理：先对 $z$ 积分，$I_1$ 与 $I_2$ 的乘积写成 $\iint f_1(y,z)f_2(x,z)\,dxdydz$；再对 $y$ 积分，把 $f_3$ 乘进去，得到 $\int_{\mathbb{R}^3}F\,dxdydz$。每一步被积函数都非负，换序合法，故等式成立。

    **2.** 注意 $m((A-\{x\})\cap B)=\int_{\mathbb{R}^n}\mathbf{1}_A(x+z)\mathbf{1}_B(z)\,dz$。对 $x$ 积分并用 Tonelli 定理换序得 $\int_{\mathbb{R}^n}\mathbf{1}_B(z)\,dz\int_{\mathbb{R}^n}\mathbf{1}_A(x+z)\,dx=m(B)m(A)$。

    **3.** 拆成

    $$\|f_kg_k-fg\|_1\le\|f_k(g_k-g)\|_1+\|(f_k-f)g\|_1\le M\|g_k-g\|_p+\|f_k-f\|_p\|g\|_{p'},$$

    两项分别由 Hölder 不等式控制，均趋于零。

## 相关页面

- [测度的构造：从外测度到可测集](measure-construction.md)：乘积测度是 Carathéodory 扩张的第二个例子，那里建立了扩张定理与零测集。
- [积分收敛定理：把极限搬进积分号](convergence-theorems.md)：Tonelli 定理的证明靠 Levi 引理，Fubini 定理的换序使控制收敛可以逐层使用。
- [L^p 空间与 Fourier 变换](lp-fourier.md)：本页第 6 节只给出 Hölder、Minkowski 不等式的陈述，那里的第 2 节给出 Young 不等式与完整证明，并把它们用于 Riesz–Fischer 定理与 Plancherel 定理。
- [多元积分](../calculus/multiple-integrals.md)：Riemann 重积分的换序与 Fubini 定理的连续函数特例。
- [Riemann 积分](../analysis/riemann-integral.md)：对照阅读可看清「可数覆盖」比「分割求和」多出了什么。
