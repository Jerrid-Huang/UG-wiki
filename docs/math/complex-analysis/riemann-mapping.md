# Riemann 映射定理与单值化

单连通域在全纯等价的意义下如何分类？复平面、单位圆盘与 Riemann 球面为什么是三个基本模型？本页从正规族与 Montel 定理出发证明 Riemann 映射定理，讨论 Jordan 边界对应、Painlevé 连续开拓与 Schwarz 对称原理，并介绍 Riemann 曲面与单值化定理，以理解单复变中“拓扑等价推出全纯等价”的根源。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md) 与 [全纯开拓与整函数构造](continuation.md)。后续：[Picard 定理与微分几何方法](picard-theorems.md) 用正规族与双曲度量讨论值分布，[多复变函数浅引](several-complex-variables.md) 将说明高维中 Riemann 映射定理的失效；[共形映射与 Riemann 映射定理](conformal.md) 侧重 Schwarz–Christoffel 公式。

!!! info "页面分工"
    本页与[共形映射与 Riemann 映射定理](conformal.md)共享正规族、Montel 定理与 Riemann 映射定理的核心内容。本页侧重单连通域分类、三个模型域的自同构群、单值化、Painlevé 连续开拓、Schwarz 对称原理与 Riemann 曲面；后者给出边界对应定理的完整证明与 Schwarz–Christoffel 公式。两页的定理 2.1–3.1 为平行证明，可按需要对照阅读。

## 1. 单连通域的分类与自同构群

从几何观点看，全纯函数 $f(z)$ 把 $z$ 平面上的域映为 $w$ 平面上的域；若 $f'(z)\ne0$，映射局部保持角的大小与方向，称为共形映射。两个域若能通过双方单值的共形映射互相转化，就视为同一个对象。

!!! abstract "定义 1.1（双全纯映射与全纯等价）"
    设 $U,V\subset\mathbb C$ 为域。若 $f:U\to V$ 全纯、单射且满射，并且 $f^{-1}$ 全纯，则称 $f$ 为**双全纯映射**（biholomorphism），称 $U$ 与 $V$ **全纯等价**。单叶全纯映射的逆自动全纯，故单叶全纯满射就是双全纯映射。

!!! abstract "定理 1.1（单值化定理）"
    任意单连通的 Riemann 曲面必一对一地全纯等价于下列三个区域之一：单位圆盘 $D=\{z:|z|<1\}$、复平面 $\mathbb C$、扩充复平面 $\mathbb C^*$。

在平面域中，$\mathbb C$ 与 $\mathbb C^*$ 是例外，其余单连通域（边界点多于一点）都与 $D$ 全纯等价；这正是下面的 Riemann 映射定理。

!!! abstract "定理 1.2（三个模型域的自同构群）"
    三个模型域的全纯自同构群分别为

    $$\operatorname{Aut}(D)=\left\{z\mapsto e^{i\theta}\frac{z-a}{1-\bar a z}:a\in D,\ \theta\in\mathbb R\right\},$$

    $$\operatorname{Aut}(\mathbb C)=\{z\mapsto az+b:a\in\mathbb C^*,\ b\in\mathbb C\},\qquad \operatorname{Aut}(\mathbb C^*)=\operatorname{PSL}(2,\mathbb C).$$

??? note "证明"
    **要证**：三个模型域的自同构群如定理所述。

    **已知**：Schwarz 引理及其等号成立条件；$\operatorname{Aut}(\mathbb C)$ 与 $\operatorname{Aut}(\mathbb C^*)$ 的结论已在 [Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md) 中证明。

    **第一步**：设 $f\in\operatorname{Aut}(D)$ 且 $f(a)=0$。令 $T_a(z)=(z-a)/(1-\bar a z)$，则 $T_a\in\operatorname{Aut}(D)$、$T_a(a)=0$，故 $g=f\circ T_a^{-1}$ 是 $D$ 上固定 $0$ 的自同构。由 Schwarz 引理 $|g'(0)|\le1$；再对 $g^{-1}$ 用 Schwarz 引理得 $|g'(0)|\ge1$，故 $|g'(0)|=1$。

    **第二步**：Schwarz 引理的等号情形成立，故 $g(w)=e^{i\theta}w$。于是 $f(z)=e^{i\theta}T_a(z)$，即第一式。反之，形如 $e^{i\theta}(z-a)/(1-\bar a z)$ 的映射显然是 $D$ 的自同构。

    **第三步**：后两式正是 [Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md) 中定理 1.2 的结论。

    **结论**：三个自同构群如定理所述。$\square$

## 2. 正规族与 Montel 定理

要在函数族中取出收敛子列并保持全纯性，需要紧性工具。正规族正是“任意序列都有内闭一致收敛子列”的函数族；Montel 定理把这一性质化归为最容易验证的内闭一致有界性。

!!! abstract "定义 2.1（正规族）"
    设 $\mathcal F$ 是域 $U$ 上的全纯函数族。若 $\mathcal F$ 中任一序列都有子列在 $U$ 的任意紧集上一致收敛于 $U$ 上的全纯函数，则称 $\mathcal F$ 为 $U$ 上的**正规族**（normal family）。

!!! abstract "定理 2.1（Arzelà–Ascoli）"
    设 $K\subset\mathbb C$ 紧，$\{f_n\}$ 在 $K$ 上一致有界且等度连续。则 $\{f_n\}$ 有子列在 $K$ 上一致收敛。

!!! abstract "定理 2.2（Montel 定理）"
    设 $\mathcal F$ 是域 $U$ 上的全纯函数族。则 $\mathcal F$ 是 $U$ 上的正规族当且仅当它在 $U$ 上内闭一致有界，即对任意紧集 $K\subset U$ 存在常数 $M_K$，使 $|f(z)|\le M_K$ 对一切 $f\in\mathcal F$、$z\in K$ 成立。

??? note "证明"
    **要证**：$\mathcal F$ 正规当且仅当 $\mathcal F$ 内闭一致有界。

    **已知**：定理 2.1；Cauchy 导数估计：若 $|f|\le M$ 于 $B(w,2r)$，则对 $z\in B(w,r)$ 有 $|f'(z)|\le M/r$。

    **第一步（必要性）**：若 $\mathcal F$ 正规但不内闭一致有界，则存在紧集 $K$ 与 $f_n\in\mathcal F$ 使 $\sup_K|f_n|>n$。取子列内闭一致收敛于全纯函数 $f$，则 $f$ 在 $K$ 上有界，充分大的子列项也应在 $K$ 上有界，矛盾。

    **第二步（充分性）**：任取紧集 $K$。对每点 $w\in K$ 取 $r_w>0$ 使 $B(w,2r_w)\subset U$；由内闭一致有界，存在 $M_w$ 使 $|f|\le M_w$ 于 $B(w,2r_w)$（对一切 $f\in\mathcal F$）。由 Cauchy 导数估计，在 $B(w,r_w)$ 上 $|f'|\le M_w/r_w$。取有限个 $B(w_j,r_j)$ 覆盖 $K$，令 $M=\max_j M_{w_j}/r_{w_j}$，则 $\{|f'(z)|:\ f\in\mathcal F,\ z\in K\}$ 有界，故 $\mathcal F$ 在 $K$ 上等度连续且一致有界。

    **第三步**：由定理 2.1，$\mathcal F$ 在 $K$ 上有收敛子列。对递增紧穷竭 $K_1\subset K_2\subset\cdots$ 用对角线法取子列，它在任意紧集上一致收敛；由 Weierstrass 定理其极限全纯，故 $\mathcal F$ 正规。

    **结论**：$\mathcal F$ 正规当且仅当它内闭一致有界。$\square$

## 3. Riemann 映射定理

Montel 定理把“是否存在极值映射”转化为紧性论证。证明的思路是：先把域单叶地映入有界域，再在所有满足归一化条件的单叶映射中取 $|f'(z_0)|$ 最大者，最后用平方根技巧说明它的像不能遗漏圆盘中的点。

!!! abstract "定理 3.1（Riemann 映射定理）"
    设 $U\subsetneq\mathbb C$ 是单连通域，$\partial U$ 在 $\mathbb C^*$ 中至少含两点，$z_0\in U$。则存在唯一的单叶全纯函数 $f:U\to D$，使 $f(U)=D$、$f(z_0)=0$、$f'(z_0)>0$。

??? note "证明"
    **要证**：满足条件的双全纯映射 $f:U\to D$ 存在且唯一。

    **已知**：定理 2.2（Montel）；Hurwitz 定理（见 [Taylor 展开、辐角原理与最大模](taylor.md)）；圆盘自同构群、Schwarz 引理与 Cauchy 估计；$U$ 单连通。

    **第一步（化为有界域）**：若 $U$ 无界，取有限点 $b\notin U$。因 $U$ 单连通且 $z-b$ 无零点，可取单值全纯分支 $g=\sqrt{z-b}$。若 $g(z_1)=g(z_2)$ 则 $z_1=z_2$；若 $g(z_1)=-g(z_2)$ 则平方得 $z_1=z_2$，从而 $g(z_1)=0$，矛盾。故 $g(U)$ 与 $-g(U)$ 不交。由开映射，取 $\delta>0$ 使 $B(g(z_0),\delta)\subset g(U)$，则 $B(-g(z_0),\delta)\subset\mathbb C\setminus g(U)$。令 $\pi(z)=1/(g(z)+g(z_0))$，则 $|\pi(z)|\le1/\delta$，且 $\pi$ 为 $U$ 到有界域的单叶全纯映射。因此在证明存在性时可设 $U$ 有界；一般情形把所得映射与 $\pi$ 复合，再乘一个模为 $1$ 的常数使导数在 $z_0$ 为正实数。

    **第二步（极值存在）**：设 $U\subset B(0,R)$。令

    $$\mathcal F=\{\sigma\in H(U):\sigma\ \text{单叶},\ \sigma(U)\subset D,\ \sigma(z_0)=0\}.$$

    $\sigma_0(z)=(z-z_0)/(2R)$ 属于 $\mathcal F$，故 $\mathcal F$ 非空。取 $r>0$ 使 $B(z_0,r)\subset U$，由 Cauchy 估计 $|\sigma'(z_0)|\le1/r$，故 $M=\sup_{\sigma\in\mathcal F}|\sigma'(z_0)|<\infty$。取 $\sigma_j$ 使 $|\sigma_j'(z_0)|\to M$。由 Montel 定理取子列内闭一致收敛于全纯函数 $\sigma_*$，则 $|\sigma_*'(z_0)|=M$；乘以模为 $1$ 的常数后可设 $\sigma_*'(z_0)=M$。对任意不同的 $Q,R\in U$，取 $0<s<|Q-R|$；$\sigma_j(z)-\sigma_j(Q)$ 在 $\overline{B(R,s)}$ 上无零点，由 Hurwitz 定理其极限 $\sigma_*(z)-\sigma_*(Q)$ 或恒为零或恒不为零。因 $\sigma_*'(z_0)=M>0$，不可能恒为零，故 $\sigma_*(R)\ne\sigma_*(Q)$，即 $\sigma_*$ 单叶。最大模原理又给出 $|\sigma_*|<1$，故 $\sigma_*\in\mathcal F$。

    **第三步（满射性）**：若 $\sigma_*(U)\ne D$，取 $\beta\in D\setminus\sigma_*(U)$。令 $\varphi_\beta(\zeta)=(\zeta-\beta)/(1-\bar\beta\zeta)$，则 $\varphi_\beta\circ\sigma_*$ 在单连通域 $U$ 上无零点，故有全纯平方根 $\mu$。令 $\tau=\mu(z_0)$，并令

    $$\nu(\zeta)=\frac{|\mu'(z_0)|}{\mu'(z_0)}\cdot\frac{\mu(\zeta)-\tau}{1-\bar\tau\mu(\zeta)}.$$

    则 $\nu$ 单叶且把 $U$ 映入 $D$，$\nu(z_0)=0$，故 $\nu\in\mathcal F$。由 $2\mu\mu'=\varphi_\beta'(\sigma_*)\sigma_*'$ 及 $|\mu(z_0)|^2=|\beta|$ 算得

    $$|\nu'(z_0)|=\frac{1+|\beta|}{2\sqrt{|\beta|}}M>M,$$

    与 $M$ 的极大性矛盾。故 $\sigma_*(U)=D$，$\sigma_*$ 即为所求。

    **第四步（唯一性）**：若 $f,g$ 都满足条件，则 $h=f\circ g^{-1}\in\operatorname{Aut}(D)$，$h(0)=0$，且 $h'(0)=f'(z_0)/g'(z_0)>0$。由定理 1.2，$h(w)=e^{i\theta}w$；由 $h'(0)>0$ 得 $e^{i\theta}=1$，故 $h=\mathrm{id}$，$f=g$。

    **结论**：存在唯一满足条件的双全纯映射。$\square$

由定理 3.1，任意两个边界点多于一点的单连通域都全纯等价：分别把二者映入 $D$，再复合相应的逆映射并适当旋转即可。$\mathbb C$ 与 $\mathbb C^*$ 则是另外的两个模型。

## 4. 边界对应与对称原理

Riemann 映射定理刻画的是域内部的全纯等价。若域由 Jordan 曲线围成，映射可连续延拓到边界；反过来，两个在半域上全纯且在公共边界曲线上连续相等的函数可以越过边界拼接，这就是对称原理的基础。

!!! abstract "定理 4.1（Jordan 边界对应定理）"
    设 $U$ 是由简单闭曲线 $\Gamma$ 围成的域，$f:U\to D$ 为双全纯映射。则 $f$ 可连续延拓到 $\overline U$，并将 $\Gamma$ 保持定向地一一映为 $\partial D$；逆映射也在闭域上连续。

边界对应定理的证明利用 $\operatorname{Aut}(D)$ 与最大模原理排除边界极限不唯一，完整论证见 [共形映射与 Riemann 映射定理](conformal.md)。下面给出越过边界的连续开拓原理。

!!! abstract "定理 4.2（Painlevé 连续开拓原理）"
    设 $U_1,U_2$ 为不相交的域，$\partial U_1\cap\partial U_2$ 含一段可求长曲线 $\gamma$（端点不在内）。若 $f_1,f_2$ 分别在 $U_1,U_2$ 上全纯，分别连续到 $U_1\cup\gamma$ 与 $U_2\cup\gamma$，且在 $\gamma$ 上 $f_1=f_2$，则拼接所得函数在 $U_1\cup U_2\cup\gamma$ 上全纯。

??? note "证明"
    **要证**：拼接后的 $f$ 在 $U_1\cup U_2\cup\gamma$ 上全纯。

    **已知**：$f_1,f_2$ 在各自域全纯、连续到 $\gamma$ 且相等；Cauchy 积分定理与 Morera 定理。

    **第一步**：$f$ 在 $U_1$、$U_2$ 内显然全纯，只需证 $f$ 在 $\gamma$ 上每点 $z_0$ 的邻域内全纯。取 $r>0$ 使 $B(z_0,r)\subset U_1\cup U_2\cup\gamma$。

    **第二步**：任取 $B(z_0,r)$ 内可求长简单闭曲线 $\Gamma$。若 $\Gamma$ 落在 $U_1\cup\gamma$ 中，则 $\oint_\Gamma f\,dz=\oint_\Gamma f_1\,dz=0$；落在 $U_2\cup\gamma$ 中同理。若 $\Gamma$ 同时经过两域，把落在 $U_1,U_2$ 的部分记为 $\Gamma_1,\Gamma_2$，把 $\gamma$ 落在 $\Gamma$ 内部的部分按相反方向记为 $\Gamma_0$ 与 $-\Gamma_0$，则

    $$\oint_\Gamma f\,dz=\oint_{\Gamma_1+\Gamma_0}f_1\,dz+\oint_{\Gamma_2-\Gamma_0}f_2\,dz=0.$$

    **第三步**：由 Morera 定理，$f$ 在 $B(z_0,r)$ 内全纯。$z_0$ 任意，故 $f$ 在 $U_1\cup U_2\cup\gamma$ 上全纯。

    **结论**：$f_1,f_2$ 越过 $\gamma$ 互为全纯开拓。$\square$

!!! abstract "定理 4.3（Schwarz 对称原理）"
    设域 $D$ 关于实轴对称，$f$ 在 $D\cap\{\operatorname{Im}z>0\}$ 上全纯，在 $D\cap\{\operatorname{Im}z\ge0\}$ 上连续，且 $f(D\cap\mathbb R)\subset\mathbb R$。则定义

    $$F(z)=\begin{cases}f(z),&\operatorname{Im}z>0,\\ \overline{f(\bar z)},&\operatorname{Im}z<0,\\ f(z),&z\in D\cap\mathbb R\end{cases}$$

    所得 $F$ 是 $f$ 在 $D$ 上的全纯开拓，且 $F(\bar z)=\overline{F(z)}$。

??? note "证明"
    **要证**：$F$ 在 $D$ 上全纯且满足对称关系。

    **已知**：$D$ 关于实轴对称；$f$ 在 $D\cap\{\operatorname{Im}z\ge0\}$ 连续、在上半域全纯、在实轴上取实值；定理 4.2。

    **第一步**：设 $z_0$ 满足 $\operatorname{Im}z_0<0$。则 $\bar z_0$ 在上半域，且

    $$\frac{F(z)-F(z_0)}{z-z_0}=\overline{\frac{f(\bar z)-f(\bar z_0)}{\bar z-\bar z_0}}\longrightarrow\overline{f'(\bar z_0)},$$

    故 $F$ 在下半域全纯。

    **第二步**：对 $x\in D\cap\mathbb R$，$f(x)\in\mathbb R$，故由下半域 $z\to x$ 时 $F(z)=\overline{f(\bar z)}\to\overline{f(x)}=f(x)$；上半域的极限也是 $f(x)$。因此 $F$ 在 $D$ 上连续。

    **第三步**：在 $x_0\in D\cap\mathbb R$ 的局部邻域中，$D\cap\mathbb R$ 是一段线段，对上半域与下半域应用定理 4.2，得 $F$ 在该邻域全纯。由对称定义立即有 $F(\bar z)=\overline{F(z)}$。

    **结论**：$F$ 是 $f$ 在 $D$ 上的全纯开拓。$\square$

把实轴换成任意直线或圆周，定理 4.3 仍成立：关于直线或圆周作对称即可。这一原理是把定义在单侧域上的函数开拓到另一侧的基本工具。

## 5. Riemann 曲面：叶、支点与反函数

像 $w=z^n$ 那样单值全纯的函数，其反函数一般是多值的；把若干张剪开的复平面按割线两侧粘合起来，就能使多值反函数在其上成为单值函数，这样的曲面就是 Riemann 曲面。

!!! abstract "定义 5.1（Riemann 曲面、叶与支点）"
    把若干张沿割线剪开的复平面（称为**叶**，sheet）按指定方式在割线两侧粘合起来，使一个多值函数在其上成为单值全纯函数，所得曲面称为该函数的 **Riemann 曲面**。若绕某点一周后在相邻叶间切换、绕 $h$ 周才回到原叶，则称该点为联系 $h$ 叶的**支点**（branch point），其**阶**为 $h-1$。

!!! abstract "命题 5.1（$w=z^n$ 的 Riemann 曲面）"
    设 $n\ge2$。$w=z^n$ 的 Riemann 曲面由 $n$ 张沿正实轴剪开的叶粘合而成：在角形域 $\frac{2\pi(k-1)}{n}<\arg z<\frac{2\pi k}{n}$ 上 $z^n$ 一一地映为剪开平面。把第 $k$ 张割线的下岸与第 $k+1$ 张的上岸粘合（下标按模 $n$），所得曲面与 $z$ 平面一一对应。$0$ 与 $\infty$ 是联系全部 $n$ 叶的支点，阶均为 $n-1$。

??? note "证明"
    **要证**：上述 $n$ 叶粘合给出 $w=z^n$ 的 Riemann 曲面，且 $0,\infty$ 是 $n-1$ 阶支点。

    **已知**：极坐标 $z=re^{i\phi}$ 下 $w=r^ne^{in\phi}$；角形域 $\frac{2\pi(k-1)}{n}<\phi<\frac{2\pi k}{n}$ 上 $z^n$ 是到 $\mathbb C\setminus[0,\infty)$ 的双全纯映射。

    **第一步**：第 $k$ 个角形域上 $\arg w=n\phi$ 落在 $(2\pi(k-1),2\pi k)$，故 $z^n$ 把该角形域一一映为沿正实轴剪开的 $w$ 平面，其逆分支的辐角满足 $\arg w\in(2\pi(k-1),2\pi k)$。$n$ 个分支连同割线两侧的对应点粘合，覆盖 $z$ 平面且每点恰对应一个 $w=z^n$，故所得曲面与 $z$ 平面一一对应。

    **第二步**：当 $w$ 绕过 $0$ 一周时 $\arg w$ 增加 $2\pi$，故 $\arg z$ 增加 $2\pi/n$，点从一个角形域进入相邻角形域，即从一叶进入相邻叶；绕 $n$ 周后 $\arg z$ 增加 $2\pi$，点才回到原来的一叶。因此 $0$ 联系全部 $n$ 叶，阶为 $n-1$。变换 $\zeta=1/z$ 可同样说明 $\infty$ 也是 $n-1$ 阶支点。

    **结论**：命题成立。$\square$

同理，$w=e^z$ 的 Riemann 曲面有无穷多叶：带域 $(k-1)2\pi<\operatorname{Im}z<2\pi k$ 各映为沿正实轴剪开的平面，无穷多叶相接；$w=0$ 不在曲面上。一般地，支点的阶衡量绕该点一周后需要换叶的次数，这也是区分多值函数分支结构的关键。

## 例题

!!! example "例 6.1"
    求把带形域 $S=\{z:0<\operatorname{Im}z<\pi\}$ 双全纯地映为单位圆盘 $D$ 的映射。

??? note "解答"
    $\zeta=e^z$ 把 $S$ 一一地映为上半平面 $\mathbb H$。而

    $$w=\frac{\zeta-i}{\zeta+i}$$

    把 $\mathbb H$ 双全纯地映为 $D$：当 $\operatorname{Im}\zeta>0$ 时 $|\zeta-i|<|\zeta+i|$，故 $|w|<1$；当 $\zeta$ 在实轴上时 $|w|=1$，且 $\zeta=\infty$ 对应 $w=1$。复合即得 $w=(e^z-i)/(e^z+i)$。

!!! example "例 6.2"
    求 $w=\sqrt{z^2-1}$ 的支点并描述其 Riemann 曲面。

??? note "解答"
    $z^2-1$ 以 $\pm1$ 为单零点，故 $\pm1$ 为支点；在 $\infty$ 处 $z^2-1$ 有二阶极点，绕充分大的圆周一周 $z^2-1$ 绕原点两周，平方根回到原分支，故 $\infty$ 不是支点。取割线 $[-1,1]$，在 $\mathbb C\setminus[-1,1]$ 上有两个互异的平方根分支（由 $z\to\infty$ 时的符号区分），它们给出两张叶；跨过割线时两支互换，故将两张叶沿 $[-1,1]$ 上下岸交叉粘合即得 Riemann 曲面。$\pm1$ 各联系两叶，均为一阶支点；$\infty$ 上方有两个不同的点，分别对应 $w\sim z$ 与 $w\sim-z$。

!!! example "例 6.3"
    求上半平面 $\mathbb H=\{z:\operatorname{Im}z>0\}$ 的全部全纯自同构。

??? note "解答"
    由例 6.1 中的 Cayley 变换 $T(z)=(z-i)/(z+i)$ 把 $\mathbb H$ 双全纯地映为 $D$，故 $\operatorname{Aut}(\mathbb H)=T^{-1}\operatorname{Aut}(D)T$。把 $w=e^{i\theta}(z-a)/(1-\bar a z)$ 代入 $z=T^{-1}(w)=i(1+w)/(1-w)$ 直接化简，可得 $\operatorname{Aut}(\mathbb H)$ 恰为

    $$\left\{z\mapsto\frac{\alpha z+\beta}{\gamma z+\delta}:\alpha,\beta,\gamma,\delta\in\mathbb R,\ \alpha\delta-\beta\gamma>0\right\}.$$

    反之，实系数且行列式为正的分式线性变换把实轴映为实轴、把上半平面保持在内，且其逆仍在其中，故确为 $\mathbb H$ 的自同构。

## 习题

1. 设 $U,V$ 是 $\mathbb C$ 中边界点多于一点的单连通域，$z_0\in U$，$w_0\in V$。证明存在唯一的双全纯映射 $f:U\to V$ 使 $f(z_0)=w_0$、$f'(z_0)>0$。
2. 设 $U$ 关于实轴对称，$z_0\in U\cap\mathbb R$，$f:U\to D$ 是满足定理 3.1 条件的 Riemann 映射。证明 $f(\bar z)=\overline{f(z)}$。
3. 描述 $w=z+\sqrt{z^2-1}$ 的 Riemann 曲面，并指出它在 $w$ 平面中的像。

??? note "习题答案"
    **1.** 由定理 3.1，取 $\varphi:U\to D$ 满足 $\varphi(z_0)=0$、$\varphi'(z_0)>0$，取 $\psi:V\to D$ 满足 $\psi(w_0)=0$、$\psi'(w_0)>0$。令 $f=\psi^{-1}\circ\varphi$，则 $f(z_0)=w_0$、$f'(z_0)=\varphi'(z_0)/\psi'(w_0)>0$。唯一性：若 $g$ 也满足条件，则 $f\circ g^{-1}$ 是 $V$ 的自同构且固定 $w_0$、导数为 $1$；用自同构群的两个结果或 Schwarz 引理的等号情形可得 $f\circ g^{-1}=\mathrm{id}$，故 $f=g$。

    **2.** 由于 $U$ 关于实轴对称，$\bar z\in U$。定义 $g(z)=\overline{f(\bar z)}$，则 $g$ 在 $U$ 上全纯，把 $U$ 映入 $D$。且 $g(z_0)=\overline{f(\bar z_0)}=\overline{f(z_0)}=0$。又 $g'(z_0)=\overline{f'(\bar z_0)}=\overline{f'(z_0)}=f'(z_0)>0$。由定理 3.1 的唯一性得 $g=f$，即 $f(\bar z)=\overline{f(z)}$。

    **3.** 令 $w=z+\sqrt{z^2-1}$，则 $\sqrt{z^2-1}=w-z$，平方得 $z^2-1=w^2-2wz+z^2$，即

    $$z=\frac{w+w^{-1}}{2}.$$

    反之，对任意 $w\in\mathbb C^*$，上式给出 $z$，且 $w=z+\sqrt{z^2-1}$ 的一个分支。于是该 Riemann 曲面与 $\mathbb C^*$ 双全纯等价：$w=1$、$w=-1$ 分别对应支点 $z=1$、$z=-1$（各联系两叶），而 $z=\infty$ 对应 $w=0$ 与 $w=\infty$ 两个不同的点。$w$ 平面中 $w\ne0,\infty$ 的像由 $z=(w+w^{-1})/2$ 给出，这是两叶曲面上单值化的反函数。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[全纯开拓与整函数构造](continuation.md)
- 后续：[Picard 定理与微分几何方法](picard-theorems.md)、[多复变函数浅引](several-complex-variables.md)
- 相关：[共形映射与 Riemann 映射定理](conformal.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)
- 返回：[复变函数目录](index.md)
