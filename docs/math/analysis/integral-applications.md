# 定积分的应用

定积分把面积、体积、弧长、功等连续累积量统一为 Riemann 和的极限；公式能否成立，取决于连续性与细分时误差是否消失。本页从微元法与 Riemann 和出发给出几何、物理量的积分表示，再用积分估计和式（面积原理），最后推出 Wallis 与 Stirling 公式。

!!! tip "前置与后续"
    前置：Riemann 积分的定义与可积判据见 [Riemann 积分与重积分](riemann-integral.md)，定积分的换元、分部与 Newton–Leibniz 公式见 [一元函数积分学](../calculus/single-variable-integral.md)；后续：同一微元思想在重积分中的推广见 [重积分与场论公式](../calculus/multiple-integrals.md)，数值实现见 [数值积分与数值微分](../numerical-analysis/numerical-integration.md)。

## 1. 平面面积（直角、参数、极坐标）

面积只有一条原则：把区域切成细条，条高在细分下趋于常数，再求和取极限。直角坐标下取「上减下」，极坐标下取扇形，参数方程则把边界方向编码进微元。

!!! abstract "定理 1.1（直角坐标下的面积）"
    设 $f,g\in C[a,b]$ 且 $f(x)\ge g(x)$，则由 $x=a$、$x=b$ 与 $y=f(x)$、$y=g(x)$ 围成的区域面积为

    $$A=\int_a^b\bigl(f(x)-g(x)\bigr)\,\mathrm{d}x.$$

    若 $f,g$ 的大小关系改变，改用 $\int_a^b|f-g|\,\mathrm{d}x$；以 $y$ 为变量时交换 $x,y$ 的角色。

!!! abstract "定理 1.2（参数方程下的面积）"
    设 $\Gamma$ 是分段 $C^1$ 的简单闭曲线，按逆时针方向绕行一周，参数为 $x=x(t),y=y(t)$（$t\in[\alpha,\beta]$），则

    $$A=\frac12\int_\alpha^\beta\bigl(x(t)y'(t)-y(t)x'(t)\bigr)\,\mathrm{d}t=\int_\alpha^\beta x(t)y'(t)\,\mathrm{d}t.$$

    顺时针绕行时取相反数；有角点时按段相加。把区域拆成上、下两段函数图像，对每段用定理 1.1 再相加，即得此式。

!!! abstract "定理 1.3（极坐标下的面积）"
    设 $r\in C[\alpha,\beta]$ 且 $r(\theta)\ge0$，曲线 $r=r(\theta)$ 与射线 $\theta=\alpha$、$\theta=\beta$ 所围区域的面积为

    $$A=\frac12\int_\alpha^\beta r^2(\theta)\,\mathrm{d}\theta.$$

??? note "推导"
    **即证**：该区域面积等于 $\frac12\int_\alpha^\beta r^2(\theta)\,\mathrm d\theta$。

    **已知**：(i) 半径 $r$、圆心角 $\Delta\theta$ 的扇形面积为 $\frac12r^2\Delta\theta$；(ii) $r$ 在 $[\alpha,\beta]$ 上连续，故每个小区间上有最小值 $m_i$ 与最大值 $M_i$。

    **第一步**（分割并夹逼）：取分割 $\alpha=\theta_0<\cdots<\theta_n=\beta$，记 $\Delta\theta_i=\theta_i-\theta_{i-1}$。第 $i$ 段区域含于半径 $M_i$ 的扇形、又包含半径 $m_i$ 的扇形，故 $\frac12m_i^2\Delta\theta_i\le\Delta S_i\le\frac12M_i^2\Delta\theta_i$。

    **第二步**（求和取极限）：当 $\max_i\Delta\theta_i\to0$ 时，由 $r$ 连续，左右和的极限均为 $\frac12\int_\alpha^\beta r^2\,\mathrm d\theta$。

    **结论**：夹逼得面积公式。$\square$

## 2. 体积（截面法、旋转体）

体积用截面积计算：把立体夹在两个平行平面之间，每片薄片的体积近似为截面积乘厚度。旋转体的截面是圆盘或圆环，故截面积可直接写出。

!!! abstract "定理 2.1（截面法）"
    设立体 $\Omega$ 夹在平面 $x=a$ 与 $x=b$ 之间，平面 $X=x$ 截得的截面面积为 $g(x)$。若 $g\in C[a,b]$，则

    $$V(\Omega)=\int_a^b g(x)\,\mathrm d x.$$

    若只假设 $g$ 可积，则把右端积分定义为体积；它等于薄片体积的 Riemann 和的极限。

!!! abstract "定理 2.2（旋转体的体积）"
    设 $f\in C[a,b]$、$f(x)\ge0$，曲边梯形 $a\le x\le b$、$0\le y\le f(x)$ 绕 $x$ 轴旋转所得旋转体的体积为

    $$V_x=\pi\int_a^b f^2(x)\,\mathrm d x.$$

    若 $f\ge g\ge0$，两曲线之间的区域绕 $x$ 轴所得垫圈体体积为 $\pi\int_a^b(f^2-g^2)\,\mathrm d x$；若 $x'(t)\ge0$，参数曲线 $x=x(t),y=y(t)$ 绕 $x$ 轴所得体积为 $\pi\int_\alpha^\beta y^2(t)x'(t)\,\mathrm d t$。

由定理 2.1 取 $g(x)=\pi f^2(x)$ 即得第一式；圆环截面积 $\pi(f^2-g^2)$ 与参数形式的截面 $\pi y^2(t)$ 同理。若 $x(t)$ 不单调，须先按单调段拆分，不能直接套用最后的公式。

## 3. 弧长与旋转曲面面积

弧长是内接折线长的极限。中值定理把每个坐标差写成导数乘 $\Delta t$，但三个坐标给出的中间点未必相同；必须用一致连续性说明换回同一点的误差在细分下消失。旋转曲面面积要用圆台侧面积，不能用水平投影乘 $2\pi y$。

!!! abstract "定理 3.1（弧长公式）"
    设曲线 $\Gamma$ 的参数方程为 $\boldsymbol r(t)=(x(t),y(t),z(t))$，$t\in[\alpha,\beta]$，$x,y,z$ 在 $[\alpha,\beta]$ 上连续可导，则

    $$s(\Gamma)=\int_\alpha^\beta\sqrt{x'^2(t)+y'^2(t)+z'^2(t)}\,\mathrm d t.$$

    平面曲线去掉 $z$ 项；$y=f(x)$ 时为 $\int_a^b\sqrt{1+f'^2(x)}\,\mathrm d x$；极坐标 $r=r(\theta)$ 时为 $\int_\alpha^\beta\sqrt{r^2+r'^2}\,\mathrm d\theta$。

??? note "证明"
    **要证**：参数分割宽度 $\|\pi\|\to0$ 时，内接折线长之和趋于所列积分。

    **已知**：(i) 折线长之和 $L=\sum_{i=1}^n|A_{i-1}A_i|$，$A_i=\boldsymbol r(t_i)$；(ii) 中值定理给出 $x(t_i)-x(t_{i-1})=x'(\xi_i)\Delta t_i$，$y,z$ 分别用中间点 $\eta_i,\zeta_i$；(iii) $x',y',z'$ 在闭区间连续，因而一致连续；(iv) $\bigl|\|\boldsymbol a\|-\|\boldsymbol b\|\bigr|\le\|\boldsymbol a-\boldsymbol b\|$。

    **第一步**（写折线长）：每个小区间上 $|A_{i-1}A_i|=\sqrt{x'^2(\xi_i)+y'^2(\eta_i)+z'^2(\zeta_i)}\,\Delta t_i$，它与 Riemann 和 $\sum_i\sqrt{x'^2(\xi_i)+y'^2(\xi_i)+z'^2(\xi_i)}\,\Delta t_i$ 的差别仅在中间点不同。

    **第二步**（估计误差）：三角不等式给出

    $$\left|\sqrt{x'^2(\xi_i)+y'^2(\eta_i)+z'^2(\zeta_i)}-\sqrt{x'^2(\xi_i)+y'^2(\xi_i)+z'^2(\xi_i)}\right|\le|y'(\xi_i)-y'(\eta_i)|+|z'(\xi_i)-z'(\zeta_i)|.$$

    由一致连续性，任给 $\varepsilon>0$，细分割使每个差小于 $\varepsilon/(4(\beta-\alpha))$。

    **第三步**（求和）：该 Riemann 和与积分之差小于 $\varepsilon/2$，误差项之和不超过 $\sum_i\frac{\varepsilon}{2(\beta-\alpha)}\Delta t_i=\varepsilon/2$；总误差小于 $\varepsilon$。

    **结论**：极限为所列积分。$\square$

!!! abstract "定理 3.2（旋转曲面的面积）"
    设 $\Gamma:x=x(t),y=y(t)$（$t\in[\alpha,\beta]$）是上半平面内不自交的 $C^1$ 曲线，且 $y(t)\ge0$。它绕 $x$ 轴旋转一周所得曲面的面积为

    $$S=2\pi\int_\alpha^\beta y(t)\sqrt{x'^2(t)+y'^2(t)}\,\mathrm d t.$$

    当 $y=f(x)$ 时，$S=2\pi\int_a^b f(x)\sqrt{1+f'^2(x)}\,\mathrm d x$；$y$ 可取负值时半径用 $|y|$。

??? note "推导"
    **即证**：曲面面积等于所述积分。

    **已知**：(i) 弧长微元 $\mathrm ds=\sqrt{x'^2+y'^2}\,\mathrm dt$（定理 3.1）；(ii) 上下底半径为 $r_1,r_2$、母线长为 $\ell$ 的圆台侧面积为 $\pi(r_1+r_2)\ell$；(iii) $x',y',y$ 在 $[\alpha,\beta]$ 上连续，因而一致连续。

    **第一步**（用圆台替代）：分割 $[\alpha,\beta]$，第 $i$ 段弧以弦代，绕轴得圆台，侧面积 $\pi(y(t_{i-1})+y(t_i))\ell_i$，其中 $\ell_i=\sqrt{x'^2(\xi_i)+y'^2(\eta_i)}\,\Delta t_i$。

    **第二步**（控制误差）：由一致连续性，把 $y(t_{i-1}),y(t_i)$ 换为 $y(t_i)$、把两个中间点换回 $t_i$ 的误差为 $\varepsilon_i\Delta t_i$，且 $\max_i\varepsilon_i\to0$。

    **第三步**（求和取极限）：圆台侧面积之和与 $2\pi\sum_i y(t_i)\sqrt{x'^2(t_i)+y'^2(t_i)}\,\Delta t_i$ 之差为 $\sum_i\varepsilon_i\Delta t_i\to0$，后者是 Riemann 和，极限即上述积分。

    **结论**：曲面面积公式成立。$\square$

注意半径 $y(t)$ 随 $t$ 变化，不能提到积分号外；球面 $y=\sqrt{a^2-x^2}$ 时，根式中出现 $x$，化简后积分才成为常数型。

## 4. 物理应用

物理应用共用微元法：取一小段坐标微元，在其上把变化的量「冻结」为常量，写出微元，再按叠加原理积分。冻结合法的前提，是被积函数连续。

!!! abstract "定义 4.1（变力做功）"
    设物体沿 $x$ 轴从 $x=a$ 移到 $x=b$，所受的力沿 $x$ 轴、大小为 $F(x)$，$F\in C[a,b]$。该力做的功为

    $$W=\int_a^b F(x)\,\mathrm d x.$$

    位移与力同向时取正号，反向时 $F$ 本身取负值；力与位移不共线时取切向分量。

例如地球引力 $F(x)=GMm/x^2$ 从 $x=R$ 到 $+\infty$，克服它所需的功为 $GMm/R$；配合 $mg=GMm/R^2$ 得逃逸速度 $\sqrt{2gR}\approx11.2\,\mathrm{km/s}$。

!!! abstract "定理 4.1（竖直平板上的静水压力）"
    设液体密度为 $\rho$、重力加速度为 $g$。竖直平板浸在液面下，深度 $h$ 处水平条的长度为 $w(h)$，$w\in C[h_1,h_2]$。则平板一侧所受的总压力为

    $$P=\rho g\int_{h_1}^{h_2}h\,w(h)\,\mathrm d h.$$

    水深 $h$ 处压强为 $\rho gh$，条带面积约为 $w(h)\,\mathrm dh$，故微元为 $\mathrm dP=\rho gh\,w(h)\,\mathrm dh$。

!!! abstract "定理 4.2（共线细棒与质点的引力）"
    长为 $l$、质量为 $M$ 的均匀细棒位于 $x$ 轴的 $[a,a+l]$ 上，质量为 $m$ 的质点位于原点。棒与质点共线时引力大小为

    $$F=\frac{GmM}{l}\int_a^{a+l}\frac{\mathrm d x}{x^2}=\frac{GmM}{a(a+l)}.$$

    质点不在棒延长线上时须按分量投影后相加；垂直方向的对称抵消是常见简化。

!!! abstract "定理 4.3（平面区域的质心）"
    设区域 $D$ 为 $a\le x\le b$、$g(x)\le y\le f(x)$，$f\ge g$，面积为 $A$，面密度为常数。则质心（均匀薄片的形心）坐标为

    $$\bar x=\frac1A\int_a^b x\bigl(f(x)-g(x)\bigr)\,\mathrm d x,\qquad \bar y=\frac1{2A}\int_a^b\bigl(f^2(x)-g^2(x)\bigr)\,\mathrm d x.$$

    这是「矩除以面积」：$\bar x$ 的微元为 $x$ 乘条带面积，$\bar y$ 的微元为条带形心高 $(f+g)/2$ 乘条带面积。

## 5. 面积原理：用积分估计和式

把 $f(k)$ 换成 $\int_{k-1}^k f(x)\,\mathrm dx$，误差就是函数在小区间上的变化量。对单调函数，矩形面积把积分夹在中间，于是积分不仅能求面积，还能反过来控制离散和式的误差。

!!! abstract "定理 5.1（递增函数的和式估计）"
    设 $f$ 在 $[m,+\infty)$ 上非负递增（$m\in\mathbb N^*$）。则对任意 $\xi\ge m$，

    $$\left|\sum_{k=m}^{[\xi]}f(k)-\int_m^\xi f(x)\,\mathrm d x\right|\le f(\xi).$$

??? note "证明"
    **要证**：绝对值不等式成立。

    **已知**：(i) $f$ 非负递增；(ii) $n=[\xi]\ge m$；(iii) 对 $k=m+1,\dots,n$，$f(k-1)\le\int_{k-1}^k f(x)\,\mathrm dx\le f(k)$；(iv) 积分区间可加、保序。

    **第一步**（夹住 $\int_m^n$）：对 $k=m+1,\dots,n$ 求和得 $\sum_{k=m}^{n-1}f(k)\le\int_m^n f\le\sum_{k=m+1}^n f(k)$。

    **第二步**（加尾段）：由 $0\le\int_n^\xi f\le f(\xi)(\xi-n)\le f(\xi)$，得 $\sum_{k=m}^{n-1}f(k)\le\int_m^\xi f\le\sum_{k=m+1}^nf(k)+f(\xi)$。

    **第三步**（移项）：记 $S=\sum_{k=m}^nf(k)$、$I=\int_m^\xi f$，则 $S-f(n)\le I\le S-f(m)+f(\xi)$。于是 $S-I\le f(n)\le f(\xi)$，且 $S-I\ge f(m)-f(\xi)\ge-f(\xi)$。

    **结论**：$|S-I|\le f(\xi)$。$\square$

由这个估计可直接读出渐近式：取 $f(x)=x^\lambda$（$\lambda>0$），得 $\sum_{k=m}^{[\xi]}k^\lambda=\frac{\xi^{\lambda+1}-m^{\lambda+1}}{\lambda+1}+O(\xi^\lambda)$；取 $f(x)=\ln x$，得 $n\ln n-n+1-\ln n\le\ln n!\le n\ln n-n+1+\ln n$，即 $n^{n-1}e^{-n+1}\le n!\le n^{n+1}e^{-n+1}$。这是 $n!$ 的粗估计，下一节会精细到渐近公式。

对非负递减的 $f$，令 $g(n)=\sum_{k=m}^nf(k)-\int_m^nf(x)\,\mathrm dx$，则 $g(n+1)\le g(n)$、$g(n)\ge0$，故 $\alpha=\lim_{n\to\infty}g(n)$ 存在且 $0\le\alpha\le f(m)$；取 $f(x)=1/x,m=1$ 得 $\lim_{n\to\infty}(\sum_{k=1}^n\frac1k-\ln n)=\gamma$（Euler 常数）存在。

!!! abstract "定理 5.2（对数差的两侧估计）"
    设 $0<a<b$，则

    $$\frac{2}{a+b}<\frac{\ln b-\ln a}{b-a}<\frac12\left(\frac1a+\frac1b\right).$$

    取 $a=n$、$b=n+1$ 得 $\frac{1}{n+1/2}<\ln\bigl(1+\frac1n\bigr)<\frac12\bigl(\frac1n+\frac1{n+1}\bigr)$。

??? note "推导"
    **即证**：上述两个不等式。

    **已知**：(i) $\int_a^b\frac{\mathrm dx}{x}=\ln b-\ln a$；(ii) $1/x$ 在 $(0,+\infty)$ 上凸（$2/x^3>0$），故两点间的弦在曲线上方、切线在曲线下方。

    **第一步**（弦的面积较大）：连接 $(a,1/a)$ 与 $(b,1/b)$ 的弦下梯形面积为 $\frac{b-a}{2}(\frac1a+\frac1b)$，大于曲线下面积 $\ln b-\ln a$，除以 $b-a$ 得右不等式。

    **第二步**（切线的面积较小）：在 $x_0=(a+b)/2$ 处作切线，它与 $x=a,x=b$ 围成的梯形面积为 $(b-a)\cdot\frac1{x_0}=\frac{2(b-a)}{a+b}$，由凸性小于曲线下面积，除以 $b-a$ 得左不等式。

    **结论**：代入 $a=n,b=n+1$ 即得特殊形式。$\square$

## 6. Wallis 公式与 Stirling 公式

本节的两个极限都由积分与离散量的相互夹逼得到。$\sin x$ 的幂在 $(0,\pi/2)$ 上随指数增大而减小，积分后得 Wallis 公式；再把上一节的对数估计用在 $a_n=\frac{n!e^n}{n^{n+1/2}}$ 的相邻比上，便控制住 $n!$ 的渐近常数。

!!! abstract "定理 6.1（Wallis 公式）"
    对 $n\ge1$，

    $$\lim_{n\to\infty}\frac{1}{2n+1}\left(\frac{2\cdot4\cdots(2n)}{1\cdot3\cdots(2n-1)}\right)^2=\frac{\pi}{2},$$

    等价地，$\sqrt{\pi}=\lim_{n\to\infty}\frac{(n!)^2\,2^{2n}}{(2n)!\sqrt n}$。

??? note "证明"
    **要证**：两个极限等式。

    **已知**：(i) 在 $(0,\pi/2)$ 上 $0<\sin x<1$，故 $n\ge1$ 时 $\sin^{2n+1}x<\sin^{2n}x<\sin^{2n-1}x$；(ii) 分部积分递推给出 $\int_0^{\pi/2}\sin^{2n}x\,\mathrm dx=\frac{(2n-1)!!}{(2n)!!}\frac\pi2$、$\int_0^{\pi/2}\sin^{2n+1}x\,\mathrm dx=\frac{(2n)!!}{(2n+1)!!}$、$\int_0^{\pi/2}\sin^{2n-1}x\,\mathrm dx=\frac{(2n-2)!!}{(2n-1)!!}$；(iii) 夹逼原理。

    **第一步**（积分幂不等式）：得 $\frac{(2n)!!}{(2n+1)!!}<\frac{(2n-1)!!}{(2n)!!}\frac\pi2<\frac{(2n-2)!!}{(2n-1)!!}$。

    **第二步**（整理）：同除以 $\frac{(2n-1)!!}{(2n)!!}$，并用 $(2n+1)!!=(2n+1)(2n-1)!!$、$(2n)!!=2n(2n-2)!!$，得 $\frac{2n}{2n+1}\frac\pi2<\frac{((2n)!!)^2}{(2n+1)((2n-1)!!)^2}<\frac\pi2$。

    **第三步**（夹逼与化简）：左端趋于 $\pi/2$，故中间项趋于 $\pi/2$；代入 $(2n)!!=2^nn!$、$(2n-1)!!=\frac{(2n)!}{2^nn!}$ 并开方即得第二式。

    **结论**：Wallis 公式成立。$\square$

!!! abstract "定理 6.2（Stirling 公式）"
    当 $n\to\infty$ 时，

    $$n!\sim\sqrt{2\pi n}\left(\frac ne\right)^n.$$

??? note "证明"
    **要证**：上述渐近等价式。

    **已知**：(i) 定理 5.2 的特殊形式 $\frac1{n+1/2}<\ln(1+\frac1n)<\frac12(\frac1n+\frac1{n+1})$；(ii) 定理 6.1 的第二式；(iii) 单调有界数列收敛。

    **第一步**（比值）：令 $a_n=\frac{n!e^n}{n^{n+1/2}}$，则 $\frac{a_n}{a_{n+1}}=\frac1e(1+\frac1n)^{n+1/2}$；取对数，并将 (i) 乘 $n+\frac12$ 再减 1，得 $0<\ln\frac{a_n}{a_{n+1}}<\frac14(\frac1n-\frac1{n+1})$。

    **第二步**（极限存在）：于是 $1<\frac{a_n}{a_{n+1}}<e^{\frac14(\frac1n-\frac1{n+1})}$，故 $\{a_n\}$ 递减有下界，极限 $\alpha$ 存在；令 $b_n=a_ne^{-1/(4n)}$，右半边表明 $\{b_n\}$ 递增，且 $b_n\to\alpha$，故 $\alpha>0$。

    **第三步**（定出 $\alpha$）：由 $a_n\to\alpha$，$\alpha=\lim_{n\to\infty}\frac{a_n^2}{a_{2n}}=\lim_{n\to\infty}\frac{(n!)^2 2^{2n}\sqrt2}{(2n)!\sqrt n}=\sqrt{2\pi}$，末步用 (ii)。所以 $n!\sim\sqrt{2\pi}n^{n+1/2}e^{-n}=\sqrt{2\pi n}(n/e)^n$。

    **结论**：Stirling 公式成立。$\square$

证明中的单调性还给出更细的误差：$b_n<\alpha<a_n$，即 $1<\frac{n!}{(n/e)^n\sqrt{2\pi n}}<e^{1/(4n)}$。取 $\theta_n=4n\ln\frac{n!}{(n/e)^n\sqrt{2\pi n}}$，便有 $n!=(n/e)^n\sqrt{2\pi n}e^{\theta_n/(4n)}$，$0<\theta_n<1$。

## 例题

!!! example "例 1.1（心脏线的面积）"
    求心脏线 $r=a(1+\cos\theta)$（$a>0$）所围区域的面积。

??? note "解答"
    由定理 1.3，直接计算（被积函数是 $2\pi$ 周期的）：

    $$A=\frac12\int_0^{2\pi}a^2(1+\cos\theta)^2\,\mathrm d\theta=\frac{a^2}{2}\int_0^{2\pi}(1+2\cos\theta+\cos^2\theta)\,\mathrm d\theta.$$

    周期上 $\int_0^{2\pi}\cos\theta\,\mathrm d\theta=0$、$\int_0^{2\pi}\cos^2\theta\,\mathrm d\theta=\pi$，故 $A=\frac{a^2}{2}(2\pi+\pi)=\frac{3\pi a^2}{2}$。

!!! example "例 3.1（旋轮线的弧长与旋转曲面）"
    旋轮线 $x=a(t-\sin t)$、$y=a(1-\cos t)$（$0\le t\le2\pi$，$a>0$）的一拱绕 $x$ 轴旋转。求一拱的弧长与旋转曲面的面积。

??? note "解答"
    $x'=a(1-\cos t)$、$y'=a\sin t$，故 $\sqrt{x'^2+y'^2}=a\sqrt{2-2\cos t}=2a\sin\frac t2$（在 $[0,2\pi]$ 上 $\sin\frac t2\ge0$）。于是

    $$s=\int_0^{2\pi}2a\sin\frac t2\,\mathrm dt=8a.$$

    由定理 3.2，并用 $1-\cos t=2\sin^2\frac t2$，

    $$S=2\pi\int_0^{2\pi}a(1-\cos t)\cdot2a\sin\frac t2\,\mathrm dt=16\pi a^2\int_0^\pi\sin^3u\,\mathrm du=\frac{64\pi a^2}{3}.$$

!!! example "例 4.1（半圆形闸门上的水压力）"
    半径 $1\,\mathrm m$ 的半圆形竖直闸门，直径与水面齐平，半圆全部浸在水中，求一侧所受的水压力（水密度 $1000\,\mathrm{kg/m^3}$，$g=9.8\,\mathrm{m/s^2}$）。

??? note "解答"
    取水面为 $x=0$，$x$ 轴竖直向下，闸门为 $x^2+y^2\le1$、$x\ge0$。深度 $x$ 处水平条宽 $2\sqrt{1-x^2}$，面积 $2\sqrt{1-x^2}\,\mathrm dx$，压强 $\rho gx$。所以

    $$P=\rho g\int_0^1 2x\sqrt{1-x^2}\,\mathrm dx=\rho g\int_0^1\sqrt u\,\mathrm du=\frac{2\rho g}{3},$$

    其中令 $u=1-x^2$。代入数值，$P\approx 6.53\times10^3\,\mathrm N$。

## 习题

1. 求由抛物线 $y^2=2x$ 与直线 $x-y=4$ 围成区域的面积。
2. 用定理 5.1 证明 $\sum_{k=1}^n\sqrt k=\frac23n^{3/2}+O(\sqrt n)$。
3. 利用定理 6.2 求 $\lim_{n\to\infty}\bigl(1+\frac1n\bigr)^{n^2}\frac{n!}{n^n\sqrt n}$。

??? note "习题答案"
    1. 交点为 $(2,-2)$ 与 $(8,4)$。以 $y$ 为积分变量：$A=\int_{-2}^4\bigl(y+4-\frac{y^2}{2}\bigr)\,\mathrm dy=18$。
    2. 取 $f(x)=\sqrt x$、$m=1$、$\xi=n$。由定理 5.1，$|\sum_{k=1}^n\sqrt k-\int_1^n\sqrt x\,\mathrm dx|\le\sqrt n$，而 $\int_1^n\sqrt x\,\mathrm dx=\frac23(n^{3/2}-1)$，故结论成立。
    3. 由 Stirling 公式，原式等价于 $\sqrt{2\pi}\lim_{n\to\infty}\bigl((1+\frac1n)^n/e\bigr)^n$。取对数得 $n\bigl(n\ln(1+\frac1n)-1\bigr)\to-\frac12$，故所求为 $\sqrt{2\pi/e}$。

## 相关页面

- [Riemann 积分与重积分](riemann-integral.md)：可积判据与积分性质的严格版本。
- [一元函数积分学](../calculus/single-variable-integral.md)：换元、分部、反常积分，以及几何与物理应用概览。
- [重积分与场论公式](../calculus/multiple-integrals.md)：微元法在平面与空间上的推广。
- [数值积分与数值微分](../numerical-analysis/numerical-integration.md)：无法求原函数时的数值实现。
- [Riemann 积分（实分析）](../real-analysis/lebl-integral.md)：从 Darboux 和与积分中值定理重走一遍。
- [不定积分技巧](indefinite-integrals.md) 与 [反常积分](improper-integrals.md)：原函数计算与收敛判别的后续工具。
