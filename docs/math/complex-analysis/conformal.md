# 共形映射与 Riemann 映射定理

单连通域在全纯等价的意义下如何分类？除整个复平面外，它们是否都与单位圆盘等价？Riemann 映射定理对此给出肯定回答，把单连通域上的许多共形问题归结为圆盘上的问题。本页先建立正规族与 Montel 定理，再证明 Riemann 映射定理与边界对应定理，最后把多边形域的映射写成 Schwarz–Christoffel 积分。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md) 与 [全纯开拓与整函数构造](continuation.md)。后续：[调和函数与多复变](harmonic.md)；数学物理方法对照可参看[保形变换](../math-physics/conformal.md)与[解析函数](../math-physics/analytic.md)。

!!! info "页面分工"
    本页与[Riemann 映射定理与单值化](riemann-mapping.md)共享正规族、Montel 定理与 Riemann 映射定理。本页侧重边界对应定理的证明与 Schwarz–Christoffel 公式；后者侧重单连通域分类、三个模型域的自同构群、单值化、Painlevé 连续开拓、Schwarz 对称原理与 Riemann 曲面。两页的定理 2.1–3.1 为平行证明，可按需要对照阅读。

## 1. 全纯等价与分类问题

讨论域时最自然的等价关系来自全纯结构：若两个域之间存在全纯双射，且其逆也全纯，就视二者为同一对象。Riemann 发现，复平面上的单连通域按这一关系分成两个等价类。

!!! abstract "定义 1.1（双全纯映射与全纯等价）"
    设 $D_1,D_2\subset\mathbb C$ 为域。若 $f:D_1\to D_2$ 全纯、单叶且为满射，并且 $f^{-1}$ 也全纯，则称 $f$ 为**双全纯映射**（biholomorphism），并称 $D_1$ 与 $D_2$ **全纯等价**。逐点复合可见全纯等价是域上的等价关系；单叶全纯映射的逆自动全纯，故双全纯映射就是单叶全纯满射。

分类的答案是：$\mathbb C$ 自成一类；其余单连通域，如单位圆盘 $\mathbb D=\{z:|z|<1\}$ 与上半平面 $\mathbb H=\{z:\operatorname{Im}z>0\}$，属于同一类。证明的关键是先得到收敛子列的紧性工具，再解一个导数极值问题。

## 2. 正规族与 Montel 定理

要在函数族中取极限并保持全纯性，需要“任意函数列都有收敛子列”的紧性。正规族正是这样的概念，Montel 定理用最容易验证的内闭一致有界性刻画它。

!!! abstract "定义 2.1（正规族）"
    设 $\mathcal F$ 是域 $D$ 上的全纯函数族。若 $\mathcal F$ 中任意函数列 $\{f_n\}$ 都有子列 $\{f_{n_k}\}$ 在 $D$ 的任意紧集上一致收敛（内闭一致收敛）于 $D$ 上的全纯函数，则称 $\mathcal F$ 为 $D$ 上的**正规族**（normal family）。

!!! abstract "定义 2.2（内闭一致有界）"
    若对任意紧集 $K\subset D$，存在仅依赖于 $K$ 的常数 $M(K)$，使得 $|f(z)|\le M(K)$ 对一切 $f\in\mathcal F$ 与 $z\in K$ 成立，则称 $\mathcal F$ 在 $D$ 上**内闭一致有界**；显然一致有界蕴含内闭一致有界。

!!! abstract "定理 2.1（Arzelà–Ascoli）"
    设 $K\subset\mathbb C$ 是紧集，$\{f_n\}$ 是 $K$ 上一致有界且等度连续的函数列，即对任意 $\varepsilon>0$ 存在 $\delta>0$，当 $z_1,z_2\in K$、$|z_1-z_2|<\delta$ 时，对一切 $n$ 有 $|f_n(z_1)-f_n(z_2)|<\varepsilon$。则 $\{f_n\}$ 有子列在 $K$ 上一致收敛。

??? note "证明"
    **要证**：$\{f_n\}$ 有子列在 $K$ 上一致收敛。

    **已知**：$K$ 紧，$\{f_n\}$ 在 $K$ 上一致有界且等度连续。

    **第一步（对角线法）**：取 $K$ 的可数稠密子集 $\{x_j\}$。由一致有界性，对 $x_1$ 取收敛子列，再对 $x_2$ 取收敛子列，依次进行并取对角线子列；不妨仍记为 $\{f_n\}$，则对每个 $j$，$\{f_n(x_j)\}$ 收敛。

    **第二步（一致 Cauchy）**：任给 $\varepsilon>0$，取等度连续定义中的 $\delta>0$。取有限个点 $y_1,\dots,y_m\in\{x_j\}$ 使 $K\subset\bigcup_{i=1}^m B(y_i,\delta/2)$。因每个 $\{f_n(y_i)\}$ 收敛，取 $N$ 使 $n,l\ge N$ 时 $|f_n(y_i)-f_l(y_i)|<\varepsilon$ 对 $i=1,\dots,m$ 成立。对任意 $z\in K$，取 $i$ 使 $|z-y_i|<\delta/2$，由等度连续性与上述估计得 $|f_n(z)-f_l(z)|\le|f_n(z)-f_n(y_i)|+|f_n(y_i)-f_l(y_i)|+|f_l(y_i)-f_l(z)|<3\varepsilon$。故 $\{f_n\}$ 在 $K$ 上一致 Cauchy，从而一致收敛。

    **结论**：$\{f_n\}$ 有子列在 $K$ 上一致收敛。$\square$

!!! abstract "定理 2.2（Montel 定理）"
    设 $\mathcal F$ 是域 $D$ 上的全纯函数族。则 $\mathcal F$ 是 $D$ 上的正规族当且仅当 $\mathcal F$ 在 $D$ 上内闭一致有界。

??? note "证明"
    **要证**：$\mathcal F$ 正规当且仅当 $\mathcal F$ 在 $D$ 上内闭一致有界。

    **已知**：定义 2.1、定义 2.2、定理 2.1；Cauchy 导数估计：若 $|f|\le M$ 于 $B(a,2r)\subset D$，则 $z\in B(a,r)$ 时 $|f'(z)|\le M/r$；Weierstrass 定理（[Taylor 展开、辐角原理与最大模](taylor.md)）。

    **第一步（必要性）**：设 $\mathcal F$ 正规但不内闭一致有界。则存在紧集 $K\subset D$ 与 $f_n\in\mathcal F$，使 $\sup_{z\in K}|f_n(z)|>n$。取子列 $f_{n_k}$ 内闭一致收敛于 $D$ 上的全纯函数 $f$。$f$ 在 $K$ 上有界，设 $|f|\le M$，则对充分大的 $k$ 有 $n_k<\sup_K|f_{n_k}|\le M+1$，矛盾。

    **第二步（充分性）**：任取紧集 $K\subset D$。对每点 $w\in K$ 取 $r_w>0$ 使 $\overline{B(w,2r_w)}\subset D$；由内闭一致有界，存在 $M_w$ 使 $|f|\le M_w$ 于 $B(w,2r_w)$（对一切 $f\in\mathcal F$）。由 Cauchy 导数估计，在 $B(w,r_w)$ 上 $|f'|\le M_w/r_w$。取有限覆盖 $K\subset\bigcup_{j=1}^mB(w_j,r_j/2)$，令 $L=\max_j M_{w_j}/r_j$、$\delta=\frac12\min_j r_j$。若 $f\in\mathcal F$ 且 $z_1,z_2\in K$、$|z_1-z_2|<\delta$，取 $j$ 使 $z_2\in B(w_j,r_j/2)$，则 $z_1,z_2\in B(w_j,r_j)$，沿线段积分得 $|f(z_1)-f(z_2)|\le L|z_1-z_2|$。故 $\mathcal F$ 在 $K$ 上等度连续且一致有界。

    **第三步（对角线法）**：取递增紧穷竭 $K_j\uparrow D$。由定理 2.1 依次在 $K_1,K_2,\dots$ 上抽出收敛子列，再取对角线子列；它在任意紧集上一致收敛，由 Weierstrass 定理其极限全纯，故 $\mathcal F$ 正规。

    **结论**：$\mathcal F$ 正规当且仅当它内闭一致有界。$\square$

## 3. Riemann 映射定理

Montel 定理把“是否存在极值映射”转化为紧性论证。证明先构造一个非空的归一化单叶映射族，再取导数模的极大者，最后用平方根技巧说明其像不能遗漏圆盘中的点。

!!! abstract "定理 3.1（Riemann 映射定理）"
    设 $G\subset\mathbb C$ 是单连通域且 $G\ne\mathbb C$，$a\in G$。则存在唯一的双全纯映射 $f:G\to\mathbb D$，满足

    $$f(a)=0,\qquad f'(a)>0.$$

??? note "证明"
    **要证**：满足 $f(a)=0$、$f'(a)>0$ 的双全纯映射 $f:G\to\mathbb D$ 存在且唯一。

    **已知**：定理 2.2（Montel）、Rouché 定理、Schwarz 引理与 Weierstrass 定理（[Taylor 展开、辐角原理与最大模](taylor.md)），最大模原理与 Cauchy 估计；$G$ 单连通。

    **第一步（构造非空族）**：取 $b\notin G$。因 $G$ 单连通且 $z-b$ 在 $G$ 上无零点，可取 $g=\sqrt{z-b}$ 的单值全纯分支。若 $g(z_1)=\pm g(z_2)$，平方得 $z_1=z_2$；负号将给出 $g(z_1)=0$，与 $g$ 无零点矛盾。故 $g$ 单叶且 $g(G)\cap(-g(G))=\varnothing$。由开映射，取 $\delta>0$ 使 $B(g(a),\delta)\subset g(G)$，则 $B(-g(a),\delta)\subset\mathbb C\setminus g(G)$，从而 $z\in G$ 时 $|g(z)+g(a)|\ge\delta$。于是 $\varphi(z)=1/(g(z)+g(a))$ 是 $G$ 到有界域的双全纯映射。令

    $$\mathcal F=\{\sigma\in H(G):\sigma\ \text{单叶},\ \sigma(G)\subset\mathbb D,\ \sigma(a)=0\}.$$

    取 $R>0$ 使 $\varphi(G)\subset B(0,R)$，则 $\sigma_0(z)=(\varphi(z)-\varphi(a))/(2R)\in\mathcal F$，故 $\mathcal F$ 非空。

    **第二步（极值存在）**：取 $r>0$ 使 $\overline{B(a,r)}\subset G$，由 Cauchy 估计 $|\sigma'(a)|\le1/r$，故 $M=\sup_{\sigma\in\mathcal F}|\sigma'(a)|<\infty$，且由 $\sigma_0'(a)\ne0$ 知 $M>0$。取 $\sigma_n\in\mathcal F$ 使 $|\sigma_n'(a)|\to M$。由定理 2.2 取子列内闭一致收敛于 $\sigma_*\in H(G)$；由 Weierstrass 定理导数也收敛，故 $|\sigma_*'(a)|=M$。把该子列各项同乘模为 $1$ 的常数后，可设 $\sigma_*'(a)=M>0$。若 $\sigma_*(z_1)=\sigma_*(z_2)$ 对某个 $z_1\ne z_2$ 成立，取小圆周 $C$ 围住 $z_2$ 而不含 $z_1$，使 $h=\sigma_*-\sigma_*(z_1)$ 在 $C$ 上无零点。由内闭一致收敛，$n$ 充分大时 $|\sigma_n-\sigma_*-\sigma_n(z_1)+\sigma_*(z_1)|<|h|$ 于 $C$，故由 Rouché 定理 $\sigma_n-\sigma_n(z_1)$ 在 $C$ 内有零点；但 $\sigma_n$ 单叶且 $z_1$ 不在 $C$ 内，矛盾。故 $\sigma_*$ 单叶。由最大模原理 $|\sigma_*|<1$，故 $\sigma_*\in\mathcal F$。

    **第三步（满射性）**：若 $\sigma_*(G)\ne\mathbb D$，取 $\beta\in\mathbb D\setminus\sigma_*(G)$。令 $\psi_\beta(u)=(u-\beta)/(1-\bar\beta u)$，则 $\psi_\beta\circ\sigma_*$ 在单连通域 $G$ 上无零点，故有全纯平方根 $\mu$。令 $\tau=\mu(a)$，并令

    $$\nu(\zeta)=\frac{|\mu'(a)|}{\mu'(a)}\cdot\frac{\mu(\zeta)-\tau}{1-\bar\tau\mu(\zeta)}.$$

    则 $\nu\in\mathcal F$（单叶、映入 $\mathbb D$、$\nu(a)=0$）。由 $2\mu\mu'=\psi_\beta'(\sigma_*)\sigma_*'$ 与 $|\mu(a)|^2=|\beta|$ 算得

    $$|\nu'(a)|=\frac{1+|\beta|}{2\sqrt{|\beta|}}\,M>M,$$

    与 $M$ 的极大性矛盾。故 $\sigma_*(G)=\mathbb D$，且 $\sigma_*'(a)=M>0$。

    **第四步（唯一性）**：若 $g$ 也满足 $g(a)=0$、$g'(a)>0$，则 $h=\sigma_*\circ g^{-1}$ 是 $\mathbb D$ 的双全纯自映射且 $h(0)=0$，故 $h(w)=\mathrm e^{\mathrm i\theta}w$。由 $h'(0)=\sigma_*'(a)/g'(a)>0$ 得 $\mathrm e^{\mathrm i\theta}=1$，即 $\sigma_*=g$。

    **结论**：满足条件的映射存在且唯一。$\square$

由此，任意两个异于 $\mathbb C$ 的单连通域 $G,D$ 全纯等价：分别把它们映为 $\mathbb D$，再复合相应的逆映射。若指定 $z_0\in G$、$w_0\in D$，还可在像上复合圆盘自同构，使 $f(z_0)=w_0$、$f'(z_0)>0$；故单连通域的分类问题完全解决。多连通域则复杂得多，例如两个圆环全纯等价当且仅当其半径比相等。

## 4. 边界对应定理

Riemann 映射定理只断言内部的双全纯等价。若域 $G$ 的边界是一条简单闭曲线（Jordan 曲线），映射在边界上也有良好行为：它连续延拓到闭域并把边界保向同胚地映为单位圆周。

!!! abstract "定理 4.1（边界对应定理，Carathéodory）"
    设 $G$ 是由简单闭曲线 $\Gamma$ 围成的域，$f:G\to\mathbb D$ 双全纯。则 $f$ 可连续延拓为 $\overline G\to\overline{\mathbb D}$ 的同胚，且把 $\Gamma$ 保向一一地映为 $\partial\mathbb D$。

??? note "证明"
    **要证**：$f$ 在 $\overline G$ 上连续，且把 $\Gamma$ 保向一一地映为 $\partial\mathbb D$，逆映射也连续。

    **已知**：$f$ 双全纯，$\Gamma$ 为简单闭曲线；$f^{-1}:\mathbb D\to G$；圆盘自同构群、Schwarz 引理、最大模原理与 Jordan 曲线定理。

    **第一步（边界极限）**：先证 $f(z)\to\partial\mathbb D$（$z\to\zeta\in\Gamma$）。若某序列 $z_n\to\zeta$ 使 $|f(z_n)|\le r<1$，则 $f(z_n)$ 有子列趋于 $w\in\mathbb D$，由 $f^{-1}$ 在 $\mathbb D$ 内连续得 $z_n=f^{-1}(f(z_n))\to f^{-1}(w)\in G$，与 $\zeta\in\Gamma$ 矛盾。再证极限唯一：若 $z_n,z_n'\to\zeta$ 而 $f(z_n)\to a$、$f(z_n')\to b$，$a\ne b$，取圆盘自同构 $T$ 把 $a,b$ 移到 $\mathrm e^{\mathrm i\pi/4}$ 与 $\mathrm e^{\mathrm i5\pi/4}$。记 $g=T\circ f$，$\zeta_0=g^{-1}(0)\in G$。取充分小的 $\delta>0$ 使 $G_\delta=B(\zeta,\delta)\cap G$ 不含 $\zeta_0$。在 $\zeta$ 附近取两条对称弧，作对称开拓；把 $\zeta$ 移到原点后，由 Schwarz 引理与最大模原理得

    $$|\zeta_0-\zeta|^4\le M^3\delta,\qquad M=\sup_{z\in\partial G}|z-\zeta|.$$

    令 $\delta\to0$ 得 $\zeta_0=\zeta\in\Gamma$，与 $\zeta_0\in G$ 矛盾。故边界极限唯一。

    **第二步（连续延拓）**：记延拓后的边界值为 $f(\zeta)$。对 $\zeta,\eta\in\Gamma$ 相互接近时，取 $z\in G$ 同时接近二者，由 $|f(\zeta)-f(\eta)|\le|f(\zeta)-f(z)|+|f(z)-f(\eta)|\to0$ 得 $f$ 在 $\overline G$ 上连续。

    **第三步（边界双射）**：由第一步 $f(\Gamma)\subset\partial\mathbb D$。若 $\zeta\ne\eta\in\Gamma$ 而 $f(\zeta)=f(\eta)$，取互不相交的边界邻域，再用 $f$ 在 $G$ 内的单叶性与连续性即得矛盾，故 $f|_\Gamma$ 单射。又 $\overline G$ 紧，$f(\overline G)$ 紧且含 $\mathbb D$、含于 $\overline{\mathbb D}$，故 $f(\overline G)=\overline{\mathbb D}$、$f(\Gamma)=\partial\mathbb D$，且 $f:\overline G\to\overline{\mathbb D}$ 是紧集到 Hausdorff 空间的连续双射，逆映射连续。

    **第四步（保向）**：取 $z_0=f^{-1}(0)$。在 $\partial\mathbb D$ 上按正向取三点 $w_1,w_2,w_3$，从 $0$ 出发的半径的原像是 $G$ 内从 $z_0$ 出发、互不相交的三条弧，终点为 $\zeta_j=f^{-1}(w_j)\in\Gamma$。若 $\zeta_1,\zeta_2,\zeta_3$ 在 $\Gamma$ 上反序，则这三条弧必在 $G$ 内相交，与单叶性矛盾。故定向保持。

    **结论**：$f$ 连续延拓为 $\overline G\to\overline{\mathbb D}$ 的同胚，并把 $\Gamma$ 保向一一映为 $\partial\mathbb D$。$\square$

!!! abstract "定理 4.2（边界对应的逆定理）"
    设 $G,D$ 分别由可求长简单闭曲线 $\Gamma,\gamma$ 围成。若 $f\in H(G)\cap C(\overline G)$ 且把 $\Gamma$ 一一地映为 $\gamma$，则 $f$ 把 $G$ 双全纯地映为 $D$，并使 $\Gamma$ 关于 $G$ 的正向对应于 $\gamma$ 关于 $D$ 的正向。

??? note "证明"
    **要证**：$f:G\to D$ 是双全纯的，且保持边界定向。

    **已知**：$f\in H(G)\cap C(\overline G)$，$f|_\Gamma:\Gamma\to\gamma$ 为双射；辐角原理（[Taylor 展开、辐角原理与最大模](taylor.md)）。

    **第一步（零点计数）**：对 $\Gamma$ 内缩的简单闭曲线用辐角原理并令其趋于 $\Gamma$。任取 $w_0\in D$，$f(z)-w_0$ 在 $G$ 内的零点个数等于 $f(\Gamma)=\gamma$ 关于 $w_0$ 的绕数；该绕数为 $\pm1$ 而零点个数非负，故绕数只能是 $+1$、零点个数为 $1$，并且 $f$ 把 $\Gamma$ 的正向映为 $\gamma$ 的正向。

    **第二步（值域包含关系）**：若 $w_0\notin\overline D$，同样由绕数为 $0$ 知 $w_0$ 不是 $f$ 的值。若 $w_0\in\gamma$ 而 $f(z_0)=w_0$ 对某个 $z_0\in G$ 成立，由开映射 $f(G)$ 含有 $w_0$ 的邻域，其中必有 $D$ 外的点，与上一步矛盾。因此 $f(G)\subset D$。

    **第三步（双全纯）**：由第一步，$D$ 中每点恰有一个原像，故 $f$ 为满射；若有 $z_1\ne z_2$ 满足 $f(z_1)=f(z_2)\in D$，则零点不唯一，矛盾，故 $f$ 单射。于是 $f$ 是从 $G$ 到 $D$ 的双全纯映射。

    **结论**：$f$ 是 $G$ 到 $D$ 的双全纯映射并保持边界定向。$\square$

## 5. Schwarz–Christoffel 公式

Riemann 映射定理只保证映射存在，并不给出解析表达式。当 $G$ 是多角形域时，Schwarz–Christoffel 公式把映射写成积分形式：每个顶角只在被积函数中留下一个幂次因子。

!!! abstract "引理 5.1（多边形域到上半平面的映射）"
    设 $G$ 是以 $w_1,\dots,w_n$ 为顶点的有界多角形域。则存在双全纯映射 $f:\mathbb H\to G$，它在闭半平面上连续并把 $\mathbb R\cup\{\infty\}$ 一一地映为 $\partial G$。

??? note "证明"
    **要证**：存在把 $\mathbb H$ 双全纯地映为 $G$、连续到闭半平面并把 $\mathbb R\cup\{\infty\}$ 双射到 $\partial G$ 的 $f$。

    **已知**：定理 3.1（Riemann 映射定理）、定理 4.1（边界对应定理）；分式线性变换 $\xi=(z-a)/(z-\bar a)$（$a\in\mathbb H$）把 $\mathbb H$ 映为 $\mathbb D$ 并把 $\mathbb R\cup\{\infty\}$ 映为 $\partial\mathbb D$。

    **第一步**：取 $a\in\mathbb H$，用 $\xi=(z-a)/(z-\bar a)$ 把 $\mathbb H$ 双全纯地映为 $\mathbb D$，它把 $\mathbb R\cup\{\infty\}$ 连续双射到 $\partial\mathbb D$。

    **第二步**：由定理 3.1 取 $\theta:G\to\mathbb D$ 双全纯；由定理 4.1，$\psi=\theta^{-1}:\mathbb D\to G$ 连续延拓到 $\overline{\mathbb D}$，并把 $\partial\mathbb D$ 保向一一映为 $\partial G$。

    **第三步**：令 $f=\psi\circ\xi$，则 $f$ 在闭半平面上连续，并把 $\mathbb R\cup\{\infty\}$ 一一地映为 $\partial G$。

    **结论**：引理成立。$\square$

!!! abstract "引理 5.2（顶角处的局部形式）"
    设域 $\Omega$ 在 $w_0$ 处的边界由两条夹角为 $\alpha\pi$（$0<\alpha<2$）的直线段构成。若双全纯映射 $f:\mathbb H\to\Omega$ 连续到实轴且把 $x_0\in\mathbb R$ 映为 $w_0$，则 $x_0$ 附近有

    $$f(z)=w_0+(z-x_0)^\alpha\{c_0+c_1(z-x_0)+\cdots\},\qquad c_0\ne0.$$

??? note "证明"
    **要证**：上述局部展开式成立。

    **已知**：Schwarz 对称原理（[全纯开拓与整函数构造](continuation.md)）；边界对应定理（定理 4.1）；幂函数把角放大。

    **第一步**：在 $w_0$ 附近取单值全纯分支 $\eta(w)=(w-w_0)^{1/\alpha}$，它把两条边界线的夹角 $\alpha\pi$ 展成 $\pi$。于是 $\eta\circ f$ 把 $x_0$ 附近的上半圆盘映为某个半平面，并在相应的边界线段上取实值。

    **第二步**：由 Schwarz 对称原理，$\eta\circ f$ 可全纯延拓到 $x_0$ 的邻域，且 $(\eta\circ f)(x_0)=0$，故在 $x_0$ 附近

    $$\eta(f(z))=b_1(z-x_0)+b_2(z-x_0)^2+\cdots,\qquad b_1\ne0.$$

    **第三步**：取 $\alpha$ 次幂得 $f(z)=w_0+[\eta(f(z))]^\alpha=w_0+(z-x_0)^\alpha g(z)$，其中 $g(x_0)=b_1^\alpha\ne0$，把 $g$ 在 $x_0$ 处展开即得所要形式。

    **结论**：局部展开式成立。$\square$

!!! abstract "定理 5.1（Schwarz–Christoffel 公式）"
    设 $G$ 是有界多角形域，$f:\mathbb H\to G$ 双全纯并连续延拓到闭半平面，把 $\mathbb R\cup\{\infty\}$ 一一地映为 $\partial G$。若 $G$ 在顶点 $w_k$ 处的顶角为 $\alpha_k\pi$（$0<\alpha_k<2$），$a_k=f^{-1}(w_k)\in\mathbb R$，则

    $$f(z)=C\int_{z_0}^{z}\prod_{k=1}^{n}(\zeta-a_k)^{\alpha_k-1}\,d\zeta+C_1,$$

    其中 $z_0\in\mathbb H$，$C\ne0$ 与 $C_1$ 为常数，且 $\sum_{k=1}^n\alpha_k=n-2$。

??? note "证明"
    **要证**：$f$ 具有上述积分表达式。

    **已知**：引理 5.1、引理 5.2；Schwarz 对称原理（[全纯开拓与整函数构造](continuation.md)）；Liouville 定理（[全纯函数的积分表示](cauchy-integral.md)）。

    **第一步（对称开拓）**：$f$ 把每个区间 $(a_k,a_{k+1})$（下标按模 $n$ 理解，包含经过 $\infty$ 的区间）映为边 $w_kw_{k+1}$，由 Schwarz 对称原理可跨过该区间全纯开拓到下半平面，记为 $f_k$。$f_k$ 把下半平面映为 $G$ 关于边 $w_kw_{k+1}$ 的对称域。相邻的两个开拓由两次反射复合联系，存在常数 $\lambda_k$ 与 $\mu_k$ 使 $f_k=\lambda_k f_{k+1}+\mu_k$，且 $|\lambda_k|=1$。于是 $f_k''/f_k'=f_{k+1}''/f_{k+1}'$。

    **第二步（构造 $g=f''/f'$）**：这些比值在上下半平面拼接成 $\mathbb C\setminus\{a_1,\dots,a_n\}$ 上的亚纯函数 $g$。由引理 5.2，在 $a_k$ 附近 $f(z)=w_k+(z-a_k)^{\alpha_k}h_k(z)$（$h_k(a_k)\ne0$），求导得 $f'(z)=(z-a_k)^{\alpha_k-1}q_k(z)$（$q_k(a_k)\ne0$），故

    $$g(z)=\frac{f''(z)}{f'(z)}=\frac{\alpha_k-1}{z-a_k}+\text{全纯项},$$

    即 $a_k$ 是 $g$ 的一阶极点，残数为 $\alpha_k-1$。另一方面，由于 $a_k$ 都是有限实数，$\infty$ 对应边界上的非顶点；由 Schwarz 对称原理，$f$ 在 $\infty$ 处全纯且 $f(z)=b_0+b_m z^{-m}+\cdots$，从而 $g(z)\to0$（$z\to\infty$）。

    **第三步（确定 $g$）**：函数 $g(z)-\sum_{k=1}^{n}\frac{\alpha_k-1}{z-a_k}$ 在 $\mathbb C$ 上全纯且在 $\infty$ 处趋于 $0$，故由 Liouville 定理恒为零。于是

    $$\frac{f''(z)}{f'(z)}=\sum_{k=1}^{n}\frac{\alpha_k-1}{z-a_k}.$$

    **第四步（积分）**：在单连通的 $\mathbb H$ 上积分并取指数，得 $f'(z)=C\prod_{k=1}^{n}(z-a_k)^{\alpha_k-1}$，再沿从 $z_0$ 到 $z$ 的路径积分即得所求公式。角条件 $\sum\alpha_k=n-2$ 使被积函数在 $\infty$ 处为 $O(\zeta^{-2})$，故积分收敛。

    **结论**：公式成立。$\square$

**无穷远顶点。** 若某个顶点的原像 $a_n=\infty$，则公式中删去对应于该顶点的因子。若顶点 $w_k$ 位于无穷远处、两条边所在直线交于有限点且交角为 $\beta_k\pi$，则取 $\alpha_k=-\beta_k$（两直线平行时 $\beta_k=0$），公式中保留对应因子。

**计算步骤。** 具体计算时，可在实轴上先选定三个顶点的原像 $a_1<a_2<a_3$（分式线性变换可自由选取三个实点），再由顶点位置与顶角确定 $C,C_1$ 及其余 $a_k$。

## 例题

!!! example "例 6.1"
    求把上半平面 $\mathbb H$ 双全纯地映为单位圆盘 $\mathbb D$、并满足 $f(\mathrm i)=0$、$f'(\mathrm i)>0$ 的映射。

??? note "解答"
    由定理 3.1，满足条件的映射唯一。取分式线性函数

    $$f(z)=\mathrm i\,\frac{z-\mathrm i}{z+\mathrm i}.$$

    当 $z\in\mathbb H$ 时 $|z-\mathrm i|<|z+\mathrm i|$，故 $|f(z)|<1$；它把 $\mathbb H$ 一一地映为 $\mathbb D$，且 $f(\mathrm i)=0$。求导得 $f'(z)=-2/(z+\mathrm i)^2$，于是 $f'(\mathrm i)=-2/(2\mathrm i)^2=1/2>0$。故所求映射就是 $f$。

!!! example "例 6.2"
    利用 Schwarz–Christoffel 公式求把上半平面映为半带形 $G=\{w:|\operatorname{Re}w|<\pi/2,\ \operatorname{Im}w>0\}$ 的映射。

??? note "解答"
    $G$ 可看作顶点 $w_1=-\pi/2,w_2=\pi/2,w_3=\infty$ 的三角形，顶角分别为 $\alpha_1=\alpha_2=1/2$、$\alpha_3=0$（在无穷远处两腰平行）。取原像 $a_1=-1,a_2=1,a_3=\infty$，由定理 5.1 及无穷远顶点的约定

    $$f(z)=C\int_0^z(\zeta+1)^{-1/2}(\zeta-1)^{-1/2}\,d\zeta+C_1.$$

    被积函数为 $1/\sqrt{\zeta^2-1}$ 的一个分支，其一个原函数为 $-\mathrm i\arcsin\zeta$；由边界条件 $f(\pm1)=\pm\pi/2$ 得 $C=\mathrm i$、$C_1=0$，故 $f(z)=\arcsin z$（取使 $f(\mathbb H)=G$ 的分支）。

## 习题

1. 判断函数列 $f_n(z)=nz^n$ 在单位圆盘 $\mathbb D$ 上是否构成正规族，并求其内闭一致收敛的极限。
2. 设 $G$ 是由简单闭曲线 $\Gamma$ 围成的域。在 $\Gamma$ 上按正向取三点 $\zeta_1,\zeta_2,\zeta_3$，在 $\partial\mathbb D$ 上按正向取三点 $w_1,w_2,w_3$。证明存在唯一满足 $f(\zeta_k)=w_k$（$k=1,2,3$）的双全纯映射 $f:G\to\mathbb D$ 连续延拓到 $\overline G$。

??? note "习题答案"
    **1.** 在紧集 $K\subset\mathbb D$ 上 $|z|\le r<1$，有 $|nz^n|\le nr^n\to0$，故 $\{f_n\}$ 在 $K$ 上一致有界；因此 $\{f_n\}$ 内闭一致有界，由 Montel 定理它是正规族。又对任意紧集 $K$，$f_n\to0$ 一致，故其内闭一致极限为全纯函数 $0$。注意 $\{f_n\}$ 在 $\mathbb D$ 上并不一致有界，因为 $\sup_{|z|<1}|nz^n|=n$，这正说明 Montel 定理中“内闭”一词不可省略。

    **2.** 由定理 4.1，把 $G$ 双全纯地映为 $\mathbb D$ 并连续延拓到 $\overline G$ 的映射 $\varphi$ 把 $\Gamma$ 保向一一地映为 $\partial\mathbb D$。取 $u_k=\varphi(\zeta_k)$。圆盘分式线性自同构由它在 $\partial\mathbb D$ 上三个点的作用唯一确定，故存在唯一自同构 $T$ 使 $T(u_k)=w_k$；则 $f=T\circ\varphi$ 即为所求。唯一性来自两个这样的映射的左复合 $T$ 必固定三个边界点，从而只能为恒等映射。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[全纯开拓与整函数构造](continuation.md)
- 后续：[调和函数与多复变](harmonic.md)
- 对照：[保形变换](../math-physics/conformal.md)、[解析函数](../math-physics/analytic.md)
- 返回：[复变函数目录](index.md)
