# Riemann 积分与重积分

一元积分的定义域是区间，每小段的长度一目了然；换成平面或空间区域后，「每一小块有多大」本身需要证明。本页先用 Jordan 测度定义面积，再用 Darboux 和建立可积判据，最后用 Newton–Leibniz、Fubini 与换元公式计算重积分。

!!! tip "前置与后续"
    前置：[实数理论](real-numbers.md) 的紧性与确界，[连续性与收敛性](continuity-convergence.md) 的一致连续，[度量空间上的连续函数](metric-spaces.md) 的紧集性质，[映射的微分](multivariable-derivative.md) 的 Jacobi 矩阵。后续：[重积分与场论公式](../calculus/multiple-integrals.md) 的 Green、Gauss、Stokes 公式，[测度与积分](../real-analysis/measure-integral.md) 的 Lebesgue 积分。

## 1. 从区间长度到 Jordan 测度

面积由矩形从内、外逼近定义。这样得到的 Jordan 测度只有有限可加性，这既是它的局限，也是它与 Riemann 积分对接的原因。

!!! abstract "定义 1.1（分割与内、外面积和）"
    设 $R=[a,b]\times[c,d]$。分点 $a=x_0<x_1<\cdots<x_m=b$ 与 $c=y_0<y_1<\cdots<y_n=d$ 给出 $R$ 的一个**分割** $T$，其子矩形为 $I_{kj}=[x_{k-1},x_k]\times[y_{j-1},y_j]$，并记 $\|T\|=\max_{k,j}\operatorname{diam}I_{kj}$。若 $T'$ 的每个子矩形都是 $T$ 中某些子矩形的并，称 $T'$ 是 $T$ 的**加细**。对 $D\subset R$ 令

    $$\underline\sigma_T(D)=\sum_{I_{kj}\subset D}|I_{kj}|,\qquad \overline\sigma_T(D)=\sum_{I_{kj}\cap D\neq\varnothing}|I_{kj}|.$$

加细抬高内面积和、压低外面积和：当 $T'$ 加细 $T$ 时 $\underline\sigma_T\le\underline\sigma_{T'}\le\overline\sigma_{T'}\le\overline\sigma_T$。

!!! abstract "定义 1.2（Jordan 可测与测度）"
    称 $\underline c(D)=\sup_T\underline\sigma_T(D)$ 为 $D$ 的**内面积**，$\overline c(D)=\inf_T\overline\sigma_T(D)$ 为**外面积**。若二者相等，称 $D$ 是 **Jordan 可测集**（可求面积集），公共值 $|D|$ 称为 $D$ 的**面积**或 Jordan 测度；$|D|=0$ 的集合称为**零面积集**。

公共加细给出 $\underline c(D)\le\overline c(D)$；$D$ 可测等价于存在分割列 $\{T^{(m)}\}$ 使 $\overline\sigma_{T^{(m)}}(D)-\underline\sigma_{T^{(m)}}(D)\to0$。

!!! abstract "定理 1.1（可测的边界判据）"
    有界集 $D$ 是 Jordan 可测集，当且仅当它的边界 $\partial D$ 是零面积集。

??? note "证明"
    **要证**：$\underline c(D)=\overline c(D)$ 当且仅当 $\overline c(\partial D)=0$。

    **已知**：定义 1.1、定义 1.2，记 $\Delta_T(D)=\overline\sigma_T(D)-\underline\sigma_T(D)$；既交 $D$ 又交 $R\setminus D$ 的矩形必与 $\partial D$ 相交。

    **第一步（可测推出边界零面积）**：设 $\Delta_T(D)<\varepsilon$。不在分割线上的 $\partial D$ 点落在某个既交 $D$ 又交 $R\setminus D$ 的矩形内部，故 $\partial D$ 含于这些矩形与分割线的并；前者面积和为 $\Delta_T(D)<\varepsilon$，分割线面积为零。于是 $\overline c(\partial D)<\varepsilon$，故 $\overline c(\partial D)=0$。

    **第二步（边界零面积推出可测）**：设 $\overline c(\partial D)=0$，取 $T$ 使 $\overline\sigma_T(\partial D)<\varepsilon$，加细为 $T'$ 使与 $\partial D$ 相交的 $T'$ 矩形都含于某个与 $\partial D$ 相交的 $T$ 矩形。含于 $D$ 或与 $D$ 不交的矩形对 $\Delta_{T'}(D)$ 的贡献相消，故 $\Delta_{T'}(D)\le\overline\sigma_{T'}(\partial D)<\varepsilon$。

    **结论**：$D$ 可测与 $\overline c(\partial D)=0$ 等价。$\square$

!!! abstract "性质 1.1（测度的基本性质）"
    设 $D_1,D_2$ 有界且可测。(1) 若 $D_1\subset D_2$，则 $|D_1|\le|D_2|$；(2) $D_1\cup D_2$ 可测，且 $|D_1\cup D_2|\le|D_1|+|D_2|$，当二者内部不交时取等号；(3) 有限个零面积集之并仍是零面积集。

Jordan 测度只有有限可加性，这是它与 Lebesgue 测度的根本差别。

## 2. Riemann 积分：Darboux 和与可积判据

面积就位后，「分割—求和—取极限」搬到函数上：上、下和夹住 Riemann 和，极限只取决于两者能否靠拢。

!!! abstract "定义 2.1（Darboux 和、上积分与下积分）"
    取定矩形 $R=[a,b]\times[c,d]$，设 $f$ 在 $\mathbb R^2$ 上有界且 $R$ 外为零。对 $R$ 的分割 $T$，记 $M_I=\sup_{I}f$、$m_I=\inf_{I}f$。每块取一点 $\xi_I\in I$，称

    $$S_T(f)=\sum_I M_I|I|,\qquad s_T(f)=\sum_I m_I|I|,\qquad \sum_I f(\xi_I)|I|$$

    分别为 $f$ 关于 $T$ 的**达布上和**、**达布下和**与一个 **Riemann 和**；再令 $\overline S(f)=\inf_T S_T(f)$、$\underline S(f)=\sup_T s_T(f)$，分别称为**上积分**与**下积分**。若 $\overline S(f)=\underline S(f)$，称 $f$ **Riemann 可积**，公共值记作 $\iint f$。

记 $\|f\|_\infty=\sup_R|f|$；$S_T-s_T=\sum_I(M_I-m_I)|I|$ 把可积性归结到每块上的振幅。

!!! abstract "定义 2.2（Jordan 可测集上的积分）"
    设 $D$ 是 Jordan 可测集，$f$ 在 $D$ 上有界。取矩形 $R\supset D$，在 $D$ 外把 $f$ 取 $0$；若零延拓在 $R$ 上可积，称 $f$ 在 $D$ 上可积，记 $\iint_Df=\iint_Rf\chi_D$（$\chi_D$ 为示性函数）。

值与 $R$ 的取法无关，由分块可加性即得。

!!! abstract "定理 2.1（Darboux 判据）"
    设有界 $f$ 在矩形 $R$ 外为零。则 $f$ 可积当且仅当对任意 $\varepsilon>0$ 存在 $R$ 的分割 $T$ 使 $S_T(f)-s_T(f)<\varepsilon$；此时当 $\|T\|\to0$ 时，上和、下和与任意 Riemann 和都收敛于 $\iint f$。

??? note "证明"
    **要证**：$\overline S(f)=\underline S(f)$ 等价于上述 $\varepsilon$ 条件，且三种和的极限相同。

    **已知**：定义 2.1；加细使上和不增、下和不减；$|f|\le M$。

    **第一步（判据）**：由定义有 $\underline S\le\overline S\le S_T$、$s_T\le\underline S$。若 $\varepsilon$ 条件成立，则 $\overline S-\underline S\le S_T-s_T<\varepsilon$，故可积。反之设 $\overline S=\underline S=A$，取 $T_1,T_2$ 使 $S_{T_1}<A+\varepsilon$、$s_{T_2}>A-\varepsilon$，其公共加细 $T$ 满足 $S_T-s_T<2\varepsilon$。

    **第二步（极限）**：取定 $T_0$。$\|T\|$ 很小时，只有与 $T_0$ 分割线相交的 $T$ 矩形可能跨越 $T_0$ 的两个子矩形，其面积和趋于 $0$。设 $T'$ 为公共加细，则 $S_{T'}\le S_{T_0}$ 且 $0\le S_T-S_{T'}\le2M\cdot(\text{该面积和})\to0$，故 $S_T\to\overline S$；下和同理。再由 $s_T\le\sum f(\xi_I)|I|\le S_T$ 夹逼，任意 Riemann 和收敛到同一值。

    **结论**：判据成立，积分是达布和与 Riemann 和的共同极限。$\square$

## 3. 可积函数类：振幅与连续性

可积性由振幅的大小与分布决定；精确化即得接近 Lebesgue 积分的判别法。

!!! abstract "定义 3.1（振幅与振幅集）"
    设 $f$ 定义在 $D$ 上，$P\in D$、$r>0$。记 $B_r(P)=\{Q\in\mathbb R^2:\|Q-P\|<r\}$，令 $\omega_f(P,r)=\sup\{|f(Q)-f(Q')|:Q,Q'\in D\cap B_r(P)\}$，称 $\omega_f(P)=\lim_{r\to0^+}\omega_f(P,r)$ 为 $f$ 在 $P$ 的**振幅**；对 $\delta>0$ 记 $D_\delta=\{P\in D:\omega_f(P)\ge\delta\}$。$f$ 在 $P$ 连续当且仅当 $\omega_f(P)=0$。

$\omega_f(P,r)$ 关于 $r$ 单调，故极限存在。

!!! abstract "定理 3.1（振幅判别）"
    设 $D\subset\mathbb R^2$ 是紧的 Jordan 可测集，$f$ 在 $D$ 上有界。则 $f$ 在 $D$ 上可积，当且仅当对任意 $\delta>0$，$D_\delta$ 是零面积集。

??? note "证明"
    **要证**：可积等价于每个 $D_\delta$ 都满足 $|D_\delta|=0$。

    **已知**：定义 3.1、定义 2.2、定理 1.1 与定理 2.1 的判据；$|f|\le M$；$D$ 紧且可测。

    **第一步（可积推出振幅集零面积）**：取 $T$ 使 $S_T-s_T<\frac{\delta}{2}\varepsilon$，并加细使与 $\partial D$ 相交的子矩形面积和 $<\varepsilon$。$D_\delta$ 中不在分割线上的点要么落在与 $\partial D$ 相交的矩形内，要么落在含于 $D$ 的子矩形内部，后者满足 $M_I-m_I\ge\delta/2$。于是

    $$\overline c(D_\delta)\le\sum_{\substack{I^\circ\cap D_\delta\neq\varnothing\\ I\cap\partial D=\varnothing}}|I|+\varepsilon\le\frac{2}{\delta}(S_T-s_T)+\varepsilon<2\varepsilon.$$

    **第二步（振幅集零面积推出局部小振幅）**：设 $D_\delta$ 零面积。取分割使 $\overline\sigma_T(D_\delta)<\varepsilon$，把与 $D_\delta$ 相交的矩形各边略微放大，得覆盖 $D_\delta$、总面积小于 $2\varepsilon$ 的开集 $U$；在紧集 $D\setminus U$ 上处处有 $\omega_f<\delta$。

    **第三步（紧性升级为一致估计）**：由 $D\setminus U$ 紧，存在 $\rho>0$，使其中距离小于 $\rho$ 的两点函数值相差小于 $\delta$。取分割 $T'$，令与 $D_\delta$ 相交的矩形全含于 $U$ 且 $\|T'\|<\rho$，则 $S_{T'}-s_{T'}\le\delta|D|+4M\varepsilon$，故可积。

    **结论**：可积性与所有 $D_\delta$ 零面积等价。$\square$

!!! abstract "推论 3.1（连续函数与 Lebesgue 判据）"
    若 $f$ 在紧的 Jordan 可测集 $D$ 上连续，则 $\omega_f\equiv0$，故 $f$ 可积；一般地，$D$ 上的有界函数可积，当且仅当其不连续点集 $D(f)=\bigcup_{n\ge1}D_{1/n}$ 是 Lebesgue 零测集，即对任意 $\varepsilon>0$ 可被一列矩形覆盖而面积和小于 $\varepsilon$。

紧集上 Lebesgue 零测与 Jordan 零面积一致，故这就是定理 3.1。可积函数族还包含一维单调函数（每个 $\delta$ 的 $D_\delta$ 有限）。注意 Jordan 零面积弱于 Lebesgue 零测：「可数集为零面积集」不成立。

## 4. 积分的基本性质与 Newton–Leibniz 公式

用 Darboux 判据刻画可积性后，运算封闭性只需估计 $S_T-s_T$；Newton–Leibniz 公式则把一元积分化为原函数之差。

!!! abstract "性质 4.1（积分的基本运算）"
    设 $D$ 是 Jordan 可测集，$f,g$ 在 $D$ 上可积。(1) $\alpha f+\beta g$ 可积且 $\int_D(\alpha f+\beta g)=\alpha\int_D f+\beta\int_D g$；(2) $fg$ 与 $|f|$ 可积，且 $\bigl|\int_Df\bigr|\le\int_D|f|$；(3) $f\le g$ 时 $\int_Df\le\int_Dg$；(4) 若 $D=D_1\cup D_2$，$D_1,D_2$ 可测且内部不交，则 $\int_Df=\int_{D_1}f+\int_{D_2}f$；(5) 若 $|D|=0$，则 $\int_Df=0$。

其中 (2) 用逐块估计 $M_{fg}-m_{fg}\le\|f\|_\infty(M_g-m_g)+\|g\|_\infty(M_f-m_f)$；(3)(4) 比较 Darboux 和；(5) 由 $S_T(|f|\chi_D)\le M\overline\sigma_T(D)\to0$ 得到。

!!! abstract "定理 4.1（Newton–Leibniz 公式）"
    设 $f\in C[a,b]$，$F(x)=\int_a^xf(t)\,\mathrm{d}t$，则 $F$ 在 $[a,b]$ 上可微且 $F'=f$（端点单侧）；从而对 $f$ 的任一原函数 $G$ 有 $\int_a^bf(x)\,\mathrm{d}x=G(b)-G(a)$。

??? note "证明"
    **要证**：$\lim_{h\to0}\frac{F(x+h)-F(x)}{h}=f(x)$，且任意两个原函数相差常数。

    **已知**：$f\in C[a,b]$，$F$ 的定义，微分中值定理。

    **第一步（把增量写成积分）**：当 $x$ 与 $x+h$ 都在 $[a,b]$ 内时 $F(x+h)-F(x)=\int_x^{x+h}f(t)\,\mathrm{d}t$，于是

    $$\Bigl|\frac{F(x+h)-F(x)}{h}-f(x)\Bigr|\le\frac{1}{|h|}\Bigl|\int_x^{x+h}|f(t)-f(x)|\,\mathrm{d}t\Bigr|\le\sup_{|t-x|\le|h|}|f(t)-f(x)|.$$

    **第二步（上确界随 $h\to0$ 消失）**：由连续性，右端趋于 $0$，故 $F'(x)=f(x)$。

    **第三步（任意原函数）**：若 $G'=f=F'$，则 $(G-F)'=0$，由中值定理 $G-F$ 为常数，故 $\int_a^bf=G(b)-G(a)$。

    **结论**：公式成立，积分由此化为原函数之差。$\square$

## 5. Fubini 定理：重积分化为累次积分

重积分靠降维计算：把区域切成细条，先按条积分，再按条宽积分；这要求函数与区域足够简单。

!!! abstract "定义 5.1（$x$-型区域与 $y$-型区域）"
    设 $\varphi_1,\varphi_2\in C[a,b]$ 且 $\varphi_1\le\varphi_2$。称

    $$D=\{(x,y):a\le x\le b,\ \varphi_1(x)\le y\le\varphi_2(x)\}$$

    为 **$x$-型区域**；把 $x$ 与 $y$ 互换即得 **$y$-型区域**。

其边界由连续函数图与竖直线段组成，是零面积集，故由定理 1.1 可测。

!!! abstract "定理 5.1（Fubini 定理）"
    设 $D$ 是 $x$-型区域，$f$ 在 $D$ 上连续。则 $F(x)=\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\mathrm{d}y$ 在 $[a,b]$ 上连续，$f$ 在 $D$ 上可积，且

    $$\iint_Df(x,y)\,\mathrm{d}x\mathrm{d}y=\int_a^b\mathrm{d}x\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\mathrm{d}y.$$

    矩形与 $y$-型区域同理，两种积分次序可以交换。

??? note "证明"
    **要证**：$F$ 连续，且二重积分等于 $F$ 在 $[a,b]$ 上的积分。

    **已知**：$f$ 在紧集 $\overline D$ 上连续，因而一致连续且有界；$\varphi_1,\varphi_2$ 连续；定理 1.1（$\partial D$ 零面积）与定理 2.1。

    **第一步（$F$ 连续）**：若 $|x-x'|<\rho$，则对 $y$ 有一致估计 $|f(x,y)-f(x',y)|<\varepsilon$；两截段公共部分之外只多出长度 $|\varphi_i(x)-\varphi_i(x')|$，故

    $$|F(x)-F(x')|\le\varepsilon(b-a)+\|f\|_\infty\bigl(|\varphi_1(x)-\varphi_1(x')|+|\varphi_2(x)-\varphi_2(x')|\bigr),$$

    右端随 $x'\to x$ 趋于 $0$，故 $F$ 连续。

    **第二步（分割夹逼并取极限）**：对 $[a,b]$ 的分割 $a=x_0<\cdots<x_m=b$，记 $D_k=D\cap\{x_{k-1}\le x\le x_k\}$，$m_k=\inf_{D_k}f$、$M_k=\sup_{D_k}f$，则 $m_k|D_k|\le\int_{x_{k-1}}^{x_k}F\le M_k|D_k|$。把 $D_k$ 包进矩形后多出的面积随 $\|T\|\to0$ 消失，故 $\iint_Df$ 的上、下和被这两组和夹住；取极限得 $\iint_Df=\int_a^bF$。

    **结论**：累次积分公式成立。$\square$

连续性不能省：取 $f(x,y)=1$（$x$、$y$ 都有理）与 $=0$（其余），则 $x$ 有理时 $y\mapsto f(x,y)$ 是 Dirichlet 函数，内层积分不存在。

## 6. 重积分的换元公式

体积放大率由 Jacobi 行列式给出。由[体积、可逆性与特征多项式](../linear-algebra/axler-determinant-volume.md) 中体积按 $|\det|$ 伸缩的结论，可逆线性 $\Phi:\mathbb R^n\to\mathbb R^n$ 与 Jordan 可测集 $D$ 满足 $|\Phi(D)|=|\det\Phi|\,|D|$；以下在 $\mathbb R^n$ 中沿用这些定义。

!!! abstract "定理 6.1（重积分换元公式）"
    设 $\Omega\subset\mathbb R^n$ 是开集，$\Phi:\Omega\to\mathbb R^n$ 是 $C^1$ 单射且 $\det d\Phi(u)\neq0$，$D\subset\Omega$ 是紧的 Jordan 可测集，$f$ 在 $\Phi(D)$ 上连续。则

    $$\int_{\Phi(D)}f(v)\,\mathrm{d}v=\int_Df(\Phi(u))\,|\det d\Phi(u)|\,\mathrm{d}u.$$

??? note "证明"
    **要证**：像区域的体积元被 $|\det d\Phi|$ 放大，且积分在换元下保持不变。

    **已知**：线性情形 $|\Phi(D)|=|\det\Phi|\,|D|$；可微性 $\Phi(u_0+h)=\Phi(u_0)+d\Phi(u_0)h+o(|h|)$；$\Phi$ 单射且 $d\Phi$ 可逆连续。

    **第一步（局部线性化）**：以 $u_0$ 为中心、边长 $s$ 的小立方体 $Q$，其像 $\Phi(Q)$ 与平行多面体 $d\Phi(u_0)(Q)$ 的偏差是 $o(s)$，故 $|\Phi(Q)|=(1+o(1))|\det d\Phi(u_0)|\,|Q|$，且 $o(1)$ 在紧集 $D$ 上一致。

    **第二步（分块求和）**：用边长 $s$ 的网格覆盖 $D$，每格 $Q_j$ 取 $u_j\in Q_j$。$\Phi$ 单射使各像的内部互不相交，多余部分只在边界，面积随 $s\to0$ 消失；$f$ 连续使以 $f(\Phi(u_j))$ 代换只差 $O(s)$，于是两个积分之差被 $O(s)+o(1)$ 控制。

    **第三步（取极限）**：代入第一步，并用 $d\Phi$ 的一致连续性把 $|\det d\Phi(u_j)|$ 换成格内点的值，和式收敛于 $\int_Df(\Phi(u))|\det d\Phi(u)|\,\mathrm{d}u$。

    **结论**：换元公式成立。$\square$

极坐标的 Jacobi 行列式是 $r$，球坐标的是 $\rho^2\sin\theta$。若只在零面积集上失去单射（如 $\theta$ 取遍 $[0,2\pi]$ 时边界被重复覆盖），且重复覆盖部分的像是零面积集，公式仍成立。

## 例题

!!! example "例 1.1（可测性与累次积分一次算完）"
    设 $D=\{(x,y):0\le x\le1,\ 0\le y\le x^2\}$。证明 $D$ 可求面积，求 $|D|$，并计算 $\iint_Dy\,\mathrm{d}x\mathrm{d}y$。

??? note "解答"
    **解**：$D$ 是 $x$-型区域（$\varphi_1=0$，$\varphi_2=x^2$ 连续），边界由连续函数图与竖直线段组成，是零面积集，由定理 1.1 可测。再由定理 5.1，

    $$|D|=\int_0^1x^2\,\mathrm{d}x=\frac13,\qquad \iint_Dy\,\mathrm{d}x\mathrm{d}y=\int_0^1\mathrm{d}x\int_0^{x^2}y\,\mathrm{d}y=\int_0^1\frac{x^4}{2}\,\mathrm{d}x=\frac1{10}.$$

!!! example "例 1.2（极坐标换元）"
    设 $B_R=\{(x,y):x^2+y^2\le R^2\}$，用极坐标计算 $\iint_{B_R}(x^2+y^2)\,\mathrm{d}x\mathrm{d}y$。

??? note "解答"
    **解**：取 $\Phi(r,\theta)=(r\cos\theta,r\sin\theta)$，它是 $C^1$ 的，$d\Phi=\begin{pmatrix}\cos\theta&-r\sin\theta\\ \sin\theta&r\cos\theta\end{pmatrix}$，故 $|\det d\Phi|=r$。在 $D=[0,R]\times[0,2\pi]$ 上 $\Phi$ 的像恰为 $B_R$，只有边界被重复覆盖，不影响积分。由定理 6.1，

    $$\iint_{B_R}(x^2+y^2)\,\mathrm{d}x\mathrm{d}y=\int_0^{2\pi}\!\!\int_0^Rr^2\cdot r\,\mathrm{d}r\,\mathrm{d}\theta=2\pi\cdot\frac{R^4}{4}=\frac{\pi R^4}{2}.$$

!!! example "例 1.3（稠密可数集上的函数不可积）"
    设 $S$ 是 $[0,1]^2$ 中有理点集，$f=\chi_S$。证明 $f$ 不可积，并说明 Fubini 定理中的连续性条件不能去掉。

??? note "解答"
    **解**：有理点在 $[0,1]^2$ 中稠密，故任一邻域内既含 $S$ 的点又含非 $S$ 的点，$f$ 在每点的振幅都是 $1$；取 $\delta=1/2$ 得 $D_\delta=[0,1]^2$，面积为 $1$，由定理 3.1，$f$ 不可积。

    再看累次积分：$x$ 为无理数时 $f(x,\cdot)\equiv0$，内层积分为 $0$；$x$ 为有理数时 $f(x,\cdot)$ 是 $[0,1]$ 上的 Dirichlet 函数，内层积分不存在。所以定理 5.1 假定 $f$ 连续不是多余的技术条件。

## 习题

!!! question "习题 1"
    设 $S$ 是 $[0,1]^2$ 中全体有理点。证明 $S$ 不是 Jordan 可测集，并解释这与「可数集是零测集」是否矛盾。

!!! question "习题 2"
    设 $f$ 在 $[0,1]^2$ 上有界，且不连续点全都落在对角线 $y=x$ 上。证明 $f$ 可积。

!!! question "习题 3"
    用 Fubini 定理与一维积分求三维球 $B_R=\{x^2+y^2+z^2\le R^2\}$ 的体积。

??? note "习题答案"
    **1.** $S$ 不含任何矩形，故任何分割都有 $\underline\sigma_T(S)=0$；有理点稠密，每个矩形都与 $S$ 相交，故 $\overline\sigma_T(S)=1$。于是 $\underline c(S)=0\ne1=\overline c(S)$，不可测。$S$ 确实可数，但 Jordan 测度只有有限可加性；换成 Lebesgue 测度它才是零测集。

    **2.** 对任意 $\delta>0$，$D_\delta$ 含于对角线 $\{(x,x):0\le x\le1\}$。线段可被任意小面积的窄条覆盖，故 $\overline c(D_\delta)=0$；由定理 3.1，$f$ 可积。

    **3.** 对每个固定的 $z$，截面是圆盘 $x^2+y^2\le R^2-z^2$，面积为 $\pi(R^2-z^2)$；由 Fubini 定理沿 $z$ 切片，

    $$|B_R|=\int_{-R}^{R}\pi(R^2-z^2)\,\mathrm{d}z=2\pi\Bigl(R^3-\frac{R^3}{3}\Bigr)=\frac43\pi R^3.$$

## 相关页面

- [重积分与场论公式](../calculus/multiple-integrals.md)：二重、三重积分与 Green、Gauss、Stokes 公式，本页公式的计算版本。
- [测度与积分](../real-analysis/measure-integral.md)：该页把 Jordan 测度换成 Lebesgue 测度，定理 3.1 是其判据原型。
- [不定积分技巧](indefinite-integrals.md)：原函数计算与分部，Newton–Leibniz 公式的一元工具。
- [定积分的应用](integral-applications.md)：面积、体积与弧长，定理 5.1、6.1 的几何用法。
- [反常积分](improper-integrals.md)：无界区间与瑕点，可积判据的极限推广。
- [含参量积分与 Gamma 函数](parameter-integrals.md)：一致收敛与积分号下求导，Fubini 定理的进一步展开。
- [本区索引](index.md)：本区页面与阅读顺序。
