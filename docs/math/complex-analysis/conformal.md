# 共形映射与 Riemann 映射定理

单连通域在全纯等价的意义下如何分类？除整个复平面外，它们是否都与单位圆盘等价？Riemann 映射定理对此给出肯定而明确的回答，从而把单连通域上的许多共形问题归结为圆盘上的问题。本页围绕这一中心定理，依次讨论证明所需的正规族理论、边界对应定理，以及多边形域上具体写出映射的 Schwarz–Christoffel 公式。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)与[Taylor 展开、辐角原理与最大模](taylor.md)。后续：[调和函数与多复变](harmonic.md)；数学物理方法对照可参看[保形变换](../math-physics/conformal.md)与[解析函数](../math-physics/analytic.md)。

!!! info "页面分工"
    本页与[Riemann 映射定理与单值化](riemann-mapping.md)共享正规族、Montel 定理与 Riemann 映射定理的核心内容。本页侧重 Carathéodory 边界对应定理及 Schwarz–Christoffel 显式公式；后者侧重三个模型域及其自同构群、单值化、Painlevé 连续开拓、Schwarz 对称原理与 Riemann 曲面。两页的定理 2.1–3.1 为平行证明，可按需要对照阅读。

## 1. 全纯等价与分类问题

讨论域时最自然的等价关系来自解析结构本身：若两个域之间存在全纯的双射，且其逆也全纯，就视二者为同构。Riemann 首先发现，复平面上的单连通域按这一关系只有两个等价类。

!!! abstract "定义 1.1（双全纯映射与全纯等价）"
    设 $D_1,D_2\subseteq\mathbb{C}$ 为域。若 $f:D_1\to D_2$ 全纯、单叶且为满射，并且 $f^{-1}$ 也全纯，则称 $f$ 为**双全纯映射**（biholomorphism），并称 $D_1$ 与 $D_2$ **全纯等价**。逐点复合可见全纯等价是域上的等价关系。

分类的答案是：$\mathbb{C}$ 自成一类；其余所有单连通域，如单位圆盘 $\mathbb{D}=\{z:|z|<1\}$ 与上半平面 $\mathbb{H}=\{z:\operatorname{Im}z>0\}$，属于同一类。证明的关键是先得到收敛子列的紧性工具，再解一个导数极值问题。

## 2. 正规族与 Montel 定理

要在函数族中取极限并保持全纯性，需要一种“任意函数列都有收敛子列”的紧性。正规族正是这样的概念，而 Montel 定理用最容易验证的内闭一致有界性刻画它。

!!! abstract "定义 2.1（正规族）"
    设 $\mathcal{F}$ 是域 $D$ 上的全纯函数族。若 $\mathcal{F}$ 中任意函数列 $\{f_n\}$ 都有子列 $\{f_{n_k}\}$ 在 $D$ 的任意紧集上一致收敛（内闭一致收敛）于 $D$ 上的全纯函数，则称 $\mathcal{F}$ 为 $D$ 上的**正规族**（normal family）。

!!! abstract "定义 2.2（内闭一致有界）"
    若对任意紧集 $K\subset D$，存在仅依赖于 $K$ 的常数 $M(K)$，使得 $|f(z)|\le M(K)$ 对一切 $f\in\mathcal{F}$ 与 $z\in K$ 成立，则称 $\mathcal{F}$ 在 $D$ 上**内闭一致有界**。显然一致有界蕴含内闭一致有界。

!!! abstract "定理 2.1（Arzelà–Ascoli）"
    设 $K\subset\mathbb{C}$ 是紧集，$\{f_n\}$ 是 $K$ 上一致有界且等度连续的函数列，即对任意 $\varepsilon>0$ 存在 $\delta>0$，当 $z_1,z_2\in K$、$|z_1-z_2|<\delta$ 时，对一切 $n$ 有 $|f_n(z_1)-f_n(z_2)|<\varepsilon$。则 $\{f_n\}$ 有子列在 $K$ 上一致收敛。

!!! abstract "定理 2.2（Montel）"
    设 $\mathcal{F}$ 是域 $D$ 上的全纯函数族。则 $\mathcal{F}$ 是 $D$ 上的正规族当且仅当 $\mathcal{F}$ 在 $D$ 上内闭一致有界。

??? note "证明"
    **要证**：$\mathcal{F}$ 正规当且仅当 $\mathcal{F}$ 在 $D$ 上内闭一致有界。

    **已知**：定义 2.1、定义 2.2、定理 2.1，以及 Cauchy 导数估计：闭圆盘 $\overline{B(a,r)}\subset D$ 上 $|f'|\le \frac{1}{r}\sup_{\partial B(a,r)}|f|$。

    **第一步（必要性）**：设 $\mathcal{F}$ 正规但不内闭一致有界。则存在紧集 $K\subset D$ 与 $f_n\in\mathcal{F}$，使 $\sup_{z\in K}|f_n(z)|>n$。取子列 $f_{n_k}$ 内闭一致收敛于 $D$ 上的全纯函数 $f$。$f$ 在 $K$ 上有界，设 $|f|\le M$，则对充分大的 $k$ 有 $n_k<\sup_K|f_{n_k}|\le M+1$，矛盾。

    **第二步（充分性）**：任取紧集 $K\subset D$。由内闭一致有界，可取有限个闭圆盘覆盖 $K$，使每个圆盘连同与它同心的二倍半径圆盘都含于 $D$，且 $\{f_n\}$ 在二倍圆盘上一致有界。对每个覆盖圆盘用 Cauchy 估计，$\{f_n'\}$ 在该圆盘上一致有界；取这些界中的最大者记为 $M$。于是当 $z_1,z_2$ 在同一个覆盖圆盘内时，沿线段积分得 $|f_n(z_1)-f_n(z_2)|\le M|z_1-z_2|$，故 $\{f_n\}$ 在 $K$ 上等度连续且一致有界。

    **第三步（对角线法）**：对递增紧穷竭 $K_j\uparrow D$，由定理 2.1 依次在 $K_1,K_2,\dots$ 上抽出收敛子列，再取对角线子列。该子列在任意紧集上一致收敛，由 Weierstrass 定理其极限全纯，故 $\mathcal{F}$ 正规。

    **结论**：$\mathcal{F}$ 正规当且仅当它内闭一致有界。 $\square$

## 3. Riemann 映射定理

Montel 定理把“是否存在极值映射”转化为紧性论证。证明的思路是：先把域单叶地映入一个有界域，再在所有归一化单叶映射中取 $f'(a)$ 最大者，最后说明它的像必为整个单位圆盘。

!!! abstract "定理 3.1（Riemann 映射定理）"
    设 $G\subset\mathbb{C}$ 是单连通域且 $G\ne\mathbb{C}$，$a\in G$。则存在唯一的双全纯映射 $f:G\to\mathbb{D}$，满足

    $$f(a)=0,\qquad f'(a)>0.$$

??? note "证明"
    **要证**：满足 $f(a)=0$、$f'(a)>0$ 的双全纯映射 $f:G\to\mathbb{D}$ 存在且唯一。

    **已知**：定理 2.2（Montel）；$G$ 单连通；$b\notin G$ 时 $\sqrt{z-b}$ 在 $G$ 上有单值全纯分支；Cauchy 估计；圆盘的自同构及 Schwarz 引理。

    **第一步（化为有界域）**：取 $b\notin G$。因 $G$ 单连通且 $z-b$ 在 $G$ 上无零点，可取 $g(z)=\sqrt{z-b}$ 的单值全纯分支。若 $g(z_1)=-g(z_2)$，两边平方得 $z_1=z_2$，于是 $g(z_2)^2=0$，与 $g$ 无零点矛盾，故 $g(G)$ 与 $-g(G)$ 不相交。由开映射，$B(g(a),\delta)\subset g(G)$，从而 $B(-g(a),\delta)\subset\mathbb{C}\setminus g(G)$。令 $\varphi(z)=1/(g(z)+g(a))$，则当 $z\in G$ 时 $|g(z)+g(a)|\ge\delta$，故 $\varphi$ 单叶全纯且 $|\varphi(z)|\le 1/\delta$，像域有界。

    **第二步（极值存在）**：经复合 $\varphi$ 并乘以适当的单位复数，不妨设 $G$ 有界且 $G\subset B(0,R)$。此时 $f_0(z)=(z-a)/(2R)$ 属于

    $$\mathcal{F}=\{f\in H(G): f\ \text{单叶},\ f(a)=0,\ f'(a)>0,\ f(G)\subset\mathbb{D}\}.$$

    取 $r>0$ 使 $B(a,r)\subset G$，由 Cauchy 估计 $f'(a)\le 1/r$，故 $M=\sup_{f\in\mathcal{F}}f'(a)<\infty$。取 $f_n\in\mathcal{F}$ 使 $f_n'(a)\to M$。$\mathcal{F}$ 在 $\mathbb{D}$ 中取值，故内闭一致有界；由定理 2.2 取子列内闭一致收敛于全纯函数 $f_*$。由 Weierstrass 定理 $f_*'(a)=M>0$，又 $f_*$ 非常值且为单叶函数的一致极限，由 Hurwitz 定理它仍单叶；最大模原理给出 $|f_*|<1$，故 $f_*\in\mathcal{F}$。

    **第三步（满射性）**：若 $f_*(G)\ne\mathbb{D}$，取 $u_0\in\mathbb{D}\setminus f_*(G)$。令 $v=\psi_{u_0}(u)=(u-u_0)/(1-\bar u_0u)$，它在 $f_*(G)$ 上无零点；因 $f_*(G)$ 单连通，可取 $s=\sqrt{v}$ 的单值全纯分支。再把 $s$ 经圆盘自同构送回原点并适当旋转，与 $f_*$ 复合得到 $\tilde f\in\mathcal{F}$，其导数满足

    $$\tilde f'(a)=\frac{1+|u_0|}{2\sqrt{|u_0|}}\,M>M,$$

    与 $M$ 的极大性矛盾。故 $f_*(G)=\mathbb{D}$。

    **第四步（唯一性）**：若 $g$ 也满足条件，则 $h=f_*\circ g^{-1}$ 是 $\mathbb{D}$ 的双全纯自映射且 $h(0)=0$，故 $h(w)=\mathrm{e}^{\mathrm{i}\theta}w$。由 $h'(0)=f_*'(a)/g'(a)>0$ 得 $\mathrm{e}^{\mathrm{i}\theta}=1$，从而 $h=\mathrm{id}$，即 $f_*=g$。

    **结论**：满足条件的映射存在且唯一。 $\square$

!!! abstract "推论 3.1（一般形式的 Riemann 映射定理）"
    设 $G,D\subset\mathbb{C}$ 是两个异于 $\mathbb{C}$ 的单连通域，$z_0\in G$，$w_0\in D$。则存在唯一的双全纯映射 $f:G\to D$，满足 $f(z_0)=w_0$ 且 $f'(z_0)>0$。

推论把任意两个异于 $\mathbb{C}$ 的单连通域等同起来；但多连通域并无如此简单的分类，例如两个圆环全纯等价当且仅当其半径比相等。

## 4. 边界对应定理

Riemann 映射定理只断言内部的双全纯等价。若域 $G$ 的边界是一条简单闭曲线（Jordan 曲线），映射在边界上也有良好行为：它连续延拓到闭域并把边界同胚地映为单位圆周。

!!! abstract "定理 4.1（边界对应定理，Carathéodory）"
    设 $G$ 是由简单闭曲线 $\Gamma$ 围成的域，$f:G\to\mathbb{D}$ 双全纯。则 $f$ 可连续延拓到 $\overline{G}$，延拓后的 $f$ 把 $\Gamma$ 一一地映为 $\partial\mathbb{D}$，且 $\Gamma$ 关于 $G$ 的正向对应于 $\partial\mathbb{D}$ 关于 $\mathbb{D}$ 的正向。

??? note "证明"
    **要证**：$f$ 在 $\overline{G}$ 上连续，且把 $\Gamma$ 保向一一地映为 $\partial\mathbb{D}$。

    **已知**：$f$ 双全纯，$\Gamma$ 为简单闭曲线；$f^{-1}:\mathbb{D}\to G$；圆盘自同构群与最大模原理。

    **第一步（边界极限存在）**：设 $\zeta\in\Gamma$，$z_n,z_n'\in G$ 均趋于 $\zeta$。若 $f(z_n)\to a$，则 $a\in\partial\mathbb{D}$；否则由 $f^{-1}$ 在 $\mathbb{D}$ 内连续可得 $z_n=f^{-1}(f(z_n))\to f^{-1}(a)\in G$，与 $\zeta\in\Gamma$ 矛盾。若沿两条路径极限为不同的 $a,b\in\partial\mathbb{D}$，取圆盘自同构 $T$ 把 $a,b$ 移到 $\mathrm{e}^{\mathrm{i}\pi/4}$ 与 $\mathrm{e}^{\mathrm{i}5\pi/4}$。记 $g=T\circ f$，$\zeta_0=g^{-1}(0)\in G$。取充分小的 $\delta>0$ 使 $G_\delta=B(\zeta,\delta)\cap G$ 不含 $\zeta_0$，利用对称弧段构造对称域上的全纯函数，由最大模原理在原点处得 $|\zeta_0-\zeta|^4\le M^3\delta$，其中 $M=\sup_{z\in\partial G}|z-\zeta|$。令 $\delta\to0$ 得 $\zeta_0=\zeta\in\Gamma$，矛盾。故极限唯一。

    **第二步（连续延拓）**：对 $\zeta,\eta\in\Gamma$ 相互接近时，取 $z\in G$ 同时接近二者，由 $|f(\zeta)-f(\eta)|\le|f(\zeta)-f(z)|+|f(z)-f(\eta)|\to0$ 得延拓后的 $f$ 在 $\overline{G}$ 上连续。

    **第三步（边界双射）**：由第一步 $f(\Gamma)\subset\partial\mathbb{D}$。若 $\zeta\ne\eta\in\Gamma$ 而 $f(\zeta)=f(\eta)$，取互不相交的邻域，再用 $f$ 在 $G$ 内的单叶性与连续性即得矛盾，故 $f|_{\Gamma}$ 单射。又 $\overline{G}$ 紧，$f(\overline{G})$ 紧且含 $\mathbb{D}$、含于 $\overline{\mathbb{D}}$，故 $f(\Gamma)=\partial\mathbb{D}$，且逆映射连续。

    **第四步（保向）**：取 $z_0=f^{-1}(0)$。在 $\partial\mathbb{D}$ 上按正向取三点 $w_1,w_2,w_3$，从 $0$ 出发的半径的原像是 $G$ 内从 $z_0$ 出发、互不相交的三条弧，终点为 $\zeta_j=f^{-1}(w_j)\in\Gamma$。若 $\zeta_1,\zeta_2,\zeta_3$ 在 $\Gamma$ 上反序，则这三条弧必在 $G$ 内相交，与单叶性矛盾。故定向保持。

    **结论**：$f$ 连续延拓为 $\overline{G}\to\overline{\mathbb{D}}$ 的同胚，并把 $\Gamma$ 保向一一映为 $\partial\mathbb{D}$。 $\square$

!!! abstract "定理 4.2（边界对应的逆定理）"
    设 $G,D$ 分别由可求长简单闭曲线 $\Gamma,\gamma$ 围成。若 $f\in H(G)\cap C(\overline{G})$ 且把 $\Gamma$ 一一地映为 $\gamma$，则 $f$ 把 $G$ 双全纯地映为 $D$，并使 $\Gamma$ 关于 $G$ 的正向对应于 $\gamma$ 关于 $D$ 的正向。

??? note "证明"
    **要证**：$f:G\to D$ 是双全纯的，且保持边界定向。

    **已知**：$f\in H(G)\cap C(\overline{G})$，$f|_{\Gamma}:\Gamma\to\gamma$ 为双射；辐角原理。

    **第一步（零点计数）**：对 $\Gamma$ 内缩的简单闭曲线用辐角原理并令其趋于 $\Gamma$。任取 $w_0\in D$，$f(z)-w_0$ 在 $G$ 内的零点个数等于 $f(\Gamma)=\gamma$ 关于 $w_0$ 的绕数；该绕数为 $\pm1$ 而零点个数非负，故绕数只能是 $+1$、零点个数为 $1$，并且 $f$ 把 $\Gamma$ 的正向映为 $\gamma$ 的正向。

    **第二步（值域包含关系）**：若 $w_0\notin\overline{D}$，同样由绕数为 $0$ 知 $w_0$ 不是 $f$ 的值。若 $w_0\in\gamma$ 而 $f(z_0)=w_0$ 对某个 $z_0\in G$ 成立，由开映射 $f(G)$ 含有 $w_0$ 的邻域，其中必有 $D$ 外的点，与上一步矛盾。因此 $f(G)\subset D$。

    **第三步（双全纯）**：由第一步，$D$ 中每点恰有一个原像，故 $f$ 为满射；若有 $z_1\ne z_2$ 满足 $f(z_1)=f(z_2)\in D$，则零点不唯一，矛盾，故 $f$ 单射。于是 $f$ 是从 $G$ 到 $D$ 的双全纯映射。

    **结论**：$f$ 是 $G$ 到 $D$ 的双全纯映射并保持边界定向。 $\square$

由定理 4.1，若在 $\Gamma$ 上按正向取三点 $\zeta_1,\zeta_2,\zeta_3$，在 $\partial\mathbb{D}$ 上按正向取三点 $w_1,w_2,w_3$，则存在唯一的双全纯映射 $f:G\to\mathbb{D}$ 连续延拓到 $\overline{G}$ 并满足 $f(\zeta_k)=w_k$（$k=1,2,3$）。

## 5. Schwarz–Christoffel 公式

Riemann 映射定理只保证映射存在，并不给出解析表达式。当 $G$ 是多角形域时，Schwarz–Christoffel 公式把映射写成积分形式：每个顶角只在被积函数中留下一个幂次因子。

!!! abstract "引理 5.1（多边形域到上半平面的映射）"
    设 $G$ 是以 $w_1,\dots,w_n$ 为顶点的多角形域。则存在双全纯映射 $f:\mathbb{H}\to G$，它在闭半平面上连续并把 $\mathbb{R}\cup\{\infty\}$ 一一地映为 $\partial G$。

??? note "证明"
    **要证**：存在把 $\mathbb{H}$ 双全纯地映为 $G$、连续到闭半平面并把 $\mathbb{R}\cup\{\infty\}$ 双射到 $\partial G$ 的 $f$。

    **已知**：定理 3.1（Riemann 映射定理）、定理 4.1（边界对应定理）；分式线性变换 $\xi=(z-a)/(z-\bar a)$（$a\in\mathbb{H}$）把 $\mathbb{H}$ 映为 $\mathbb{D}$ 并把 $\mathbb{R}$ 映为 $\partial\mathbb{D}$。

    **第一步**：取 $a\in\mathbb{H}$，用 $\xi=(z-a)/(z-\bar a)$ 把 $\mathbb{H}$ 双全纯地映为 $\mathbb{D}$，它把 $\mathbb{R}\cup\{\infty\}$ 连续双射到 $\partial\mathbb{D}$。

    **第二步**：$G$ 的边界是简单闭折线，由定理 4.1，存在 $\psi:\mathbb{D}\to G$ 双全纯且连续延拓到 $\overline{\mathbb{D}}$，并把 $\partial\mathbb{D}$ 保向一一映为 $\partial G$。

    **第三步**：令 $f=\psi\circ\xi$，则 $f$ 在闭半平面上连续，并把 $\mathbb{R}\cup\{\infty\}$ 一一地映为 $\partial G$。

    **结论**：引理成立。 $\square$

!!! abstract "引理 5.2（顶角处的局部形式）"
    设域 $\Omega$ 在 $w_0$ 处的边界由两条夹角为 $\alpha\pi$（$0<\alpha<2$）的直线段构成。若双全纯映射 $f:\mathbb{H}\to\Omega$ 连续到实轴且把 $x_0\in\mathbb{R}$ 映为 $w_0$，则 $x_0$ 附近有

    $$f(z)=w_0+(z-x_0)^\alpha\{c_0+c_1(z-x_0)+\cdots\},\qquad c_0\ne0.$$

??? note "证明"
    **要证**：上述局部展开式成立。

    **已知**：Schwarz 对称原理；边界对应定理；幂函数把角放大。

    **第一步**：在 $w_0$ 附近取单值全纯分支 $\eta=(w-w_0)^{1/\alpha}$，它把两条边界线的夹角 $\alpha\pi$ 展成 $\pi$。于是 $\eta\circ f$ 把 $x_0$ 附近的上半圆盘映为半平面，并在相应的边界线段上取实值。

    **第二步**：由 Schwarz 对称原理，$\eta\circ f$ 可全纯延拓到 $x_0$ 的邻域，且 $(\eta\circ f)(x_0)=0$，故在 $x_0$ 附近

    $$\eta(f(z))=b_1(z-x_0)+b_2(z-x_0)^2+\cdots,\qquad b_1\ne0.$$

    **第三步**：取 $\alpha$ 次幂得 $f(z)=w_0+[\eta(f(z))]^\alpha=w_0+(z-x_0)^\alpha g(z)$，其中 $g(x_0)=b_1^\alpha\ne0$，把 $g$ 在 $x_0$ 处展开即得所要形式。

    **结论**：局部展开式成立。 $\square$

!!! abstract "定理 5.1（Schwarz–Christoffel 公式）"
    设 $G$ 是有界多角形域，$f:\mathbb{H}\to G$ 双全纯并连续延拓到闭半平面，把 $\mathbb{R}\cup\{\infty\}$ 一一地映为 $\partial G$。若 $G$ 在顶点 $w_k$ 处的顶角为 $\alpha_k\pi$（$0<\alpha_k<2$），$a_k=f^{-1}(w_k)\in\mathbb{R}$，则

    $$f(z)=C\int_{z_0}^{z}\prod_{k=1}^{n}(\zeta-a_k)^{\alpha_k-1}\,d\zeta+C_1,$$

    其中 $z_0\in\mathbb{H}$，$C\ne0$ 与 $C_1$ 为常数，且 $\sum_{k=1}^n\alpha_k=n-2$。

??? note "证明"
    **要证**：$f$ 具有上述积分表达式。

    **已知**：引理 5.1、引理 5.2；Schwarz 对称原理；整函数的 Liouville 定理。

    **第一步（对称开拓）**：$f$ 把每个区间 $(a_k,a_{k+1})$（下标按模 $n$ 理解，包含经过 $\infty$ 的区间）映为边 $w_kw_{k+1}$，由 Schwarz 对称原理可跨过该区间全纯开拓到下半平面，记为 $f_k$。$f_k$ 把下半平面映为 $G$ 关于边 $w_kw_{k+1}$ 的对称域。相邻的两个开拓由反射复合联系，存在常数 $\lambda_k$ 与 $\mu_k$ 使 $f_k=\lambda_k f_{k+1}+\mu_k$，且 $|\lambda_k|=1$。于是 $f_k''/f_k'=f_{k+1}''/f_{k+1}'$。

    **第二步（构造 $g=f''/f'$）**：这些比值在上下半平面拼接成 $\mathbb{C}\setminus\{a_1,\dots,a_n\}$ 上的亚纯函数 $g$。由引理 5.2，在 $a_k$ 附近 $f(z)=w_k+(z-a_k)^{\alpha_k}h_k(z)$（$h_k(a_k)\ne0$），求导得 $f'(z)=(z-a_k)^{\alpha_k-1}q_k(z)$（$q_k(a_k)\ne0$），故

    $$g(z)=\frac{f''(z)}{f'(z)}=\frac{\alpha_k-1}{z-a_k}+\text{全纯项},$$

    即 $a_k$ 是 $g$ 的一阶极点，残数为 $\alpha_k-1$。另一方面，$\infty$ 对应边界上的非顶点，$f$ 在 $\infty$ 处全纯且 $f(z)=b_0+b_m z^{-m}+\cdots$，从而 $g(z)\to0$（$z\to\infty$）。

    **第三步（确定 $g$）**：函数 $g(z)-\sum_{k=1}^{n}\frac{\alpha_k-1}{z-a_k}$ 在 $\mathbb{C}$ 上全纯且在 $\infty$ 处趋于 $0$，故恒为零。于是

    $$\frac{f''(z)}{f'(z)}=\sum_{k=1}^{n}\frac{\alpha_k-1}{z-a_k}.$$

    **第四步（积分）**：在单连通的 $\mathbb{H}$ 上积分并取指数，得 $f'(z)=C\prod_{k=1}^{n}(z-a_k)^{\alpha_k-1}$，再沿从 $z_0$ 到 $z$ 的路径积分即得所求公式。角条件 $\sum\alpha_k=n-2$ 保证 $f$ 在无穷远处有有限极限。

    **结论**：公式成立。 $\square$

!!! abstract "定理 5.2（无穷远顶点）"
    若某个顶点的原像 $a_n=\infty$，则公式中删去对应于该顶点的因子。若顶点 $w_k$ 位于无穷远处而 $a_k$ 有限，则顶角规定为两条边所在直线在有限点处交角的相反数，即 $\alpha_k=-\beta_k$（两直线平行时 $\beta_k=0$），公式中保留对应因子。

有了这两个引理与公式，具体计算时可在实轴上先选定三个顶点 $a_1<a_2<a_3$ 的原像（分式线性变换可自由选取三个实点），再由顶点位置与顶角确定 $C,C_1$ 及其余 $a_k$。

## 例题

!!! example "例 6.1"
    求把上半平面 $\mathbb{H}$ 双全纯地映为单位圆盘 $\mathbb{D}$、并满足 $f(\mathrm{i})=0$、$f'(\mathrm{i})>0$ 的映射。

??? note "解答"
    由 Riemann 映射定理，满足条件的映射唯一。取分式线性函数

    $$f(z)=\mathrm{i}\,\frac{z-\mathrm{i}}{z+\mathrm{i}}.$$

    当 $z\in\mathbb{H}$ 时 $|z-\mathrm{i}|<|z+\mathrm{i}|$，故 $|f(z)|<1$；它把 $\mathbb{H}$ 一一地映为 $\mathbb{D}$，且 $f(\mathrm{i})=0$。求导得 $f'(z)=-2/(z+\mathrm{i})^2$，于是 $f'(\mathrm{i})=-2/(2\mathrm{i})^2=1/2>0$。故所求映射就是 $f$。

!!! example "例 6.2"
    说明 $w=z^2$ 把圆盘 $|z-1/2|<1/2$ 一一地映为什么域。

??? note "解答"
    圆盘的边界是以极坐标 $z=r\mathrm{e}^{\mathrm{i}\theta}$ 表示的圆 $r=\cos\theta$（$-\pi/2<\theta<\pi/2$）。令 $w=\rho\mathrm{e}^{\mathrm{i}\varphi}$，由 $w=z^2$ 得 $\rho=r^2$、$\varphi=2\theta$，故边界像满足 $\rho=(1+\cos\varphi)/2$，这是一条心脏线。由于圆盘位于右半平面，若 $z_1^2=z_2^2$ 且 $z_1,z_2$ 在圆盘内，则 $z_1=z_2$（$z_1=-z_2$ 不可能），故 $z^2$ 单叶。由定理 4.2，它把该圆盘一一映为心脏线的内部。

!!! example "例 6.3"
    利用 Schwarz–Christoffel 公式求把上半平面映为半带形 $G=\{w:|\operatorname{Re}w|<\pi/2,\ \operatorname{Im}w>0\}$ 的映射。

??? note "解答"
    $G$ 可看作顶点 $w_1=-\pi/2,w_2=\pi/2,w_3=\infty$ 的三角形，顶角分别为 $\alpha_1=\alpha_2=1/2$、$\alpha_3=0$。取原像 $a_1=-1,a_2=1,a_3=\infty$，由定理 5.1 与 5.2

    $$f(z)=C\int_0^z(\zeta+1)^{-1/2}(\zeta-1)^{-1/2}\,d\zeta+C_1.$$

    被积函数为 $1/\sqrt{\zeta^2-1}$ 的一个分支，其一个原函数为 $-\mathrm{i}\arcsin\zeta$；由边界条件 $f(\pm1)=\pm\pi/2$ 得 $C=\mathrm{i}$、$C_1=0$，故 $f(z)=\arcsin z$。

## 习题

1. 设 $G,D$ 是异于 $\mathbb{C}$ 的单连通域，$z_0\in G$，$w_0\in D$。证明存在唯一的双全纯映射 $f:G\to D$ 满足 $f(z_0)=w_0$、$f'(z_0)>0$。
2. 判断函数列 $f_n(z)=nz^n$ 在单位圆盘 $\mathbb{D}$ 上是否构成正规族，并求其内闭一致收敛的极限。
3. 设 $G$ 是由简单闭曲线 $\Gamma$ 围成的域。在 $\Gamma$ 上按正向取三点 $\zeta_1,\zeta_2,\zeta_3$，在 $\partial\mathbb{D}$ 上按正向取三点 $w_1,w_2,w_3$。证明存在唯一满足 $f(\zeta_k)=w_k$（$k=1,2,3$）的双全纯映射 $f:G\to\mathbb{D}$ 连续延拓到 $\overline{G}$。

??? note "习题答案"
    **1.** 由定理 3.1，取把 $G$ 映为 $\mathbb{D}$ 且 $\varphi(z_0)=0$、$\varphi'(z_0)>0$ 的双全纯映射 $\varphi$，再取把 $D$ 映为 $\mathbb{D}$ 且 $\psi(w_0)=0$、$\psi'(w_0)>0$ 的双全纯映射 $\psi$。令 $f=\psi^{-1}\circ\varphi$，则 $f(z_0)=w_0$ 且 $f'(z_0)=\varphi'(z_0)/\psi'(w_0)>0$。唯一性：若 $g$ 也满足条件，则 $h=f\circ g^{-1}$ 是 $D$ 的自同构，固定 $w_0$ 且 $h'(w_0)=1$；用圆盘自同构把 $w_0$ 送到 $0$ 后，固定 $0$ 的自同构只有 $\mathrm{e}^{\mathrm{i}\alpha}w$，而导数条件迫使 $\alpha=0$，故 $h=\mathrm{id}$、$f=g$。

    **2.** 在紧集 $K\subset\mathbb{D}$ 上，$|z|\le r<1$，有 $|nz^n|\le nr^n\to0$，故 $\{f_n\}$ 在 $K$ 上一致有界；因此 $\{f_n\}$ 内闭一致有界，由 Montel 定理它是正规族。又对任意紧集 $K$，$f_n\to0$ 一致，故其内闭一致极限为全纯函数 $0$。注意 $\{f_n\}$ 在 $\mathbb{D}$ 上并不一致有界，因为 $\sup_{|z|<1}|nz^n|=n$，这正说明 Montel 定理中“内闭”一词不可省略。

    **3.** 由定理 4.1，把 $G$ 双全纯地映为 $\mathbb{D}$ 并连续延拓到 $\overline{G}$ 的映射 $\varphi$ 把 $\Gamma$ 保向一一地映为 $\partial\mathbb{D}$。取 $\varphi(\zeta_k)=u_k$。由圆盘分式线性自同构对三个边界点的确定作用，存在唯一自同构 $T$ 使 $T(u_k)=w_k$；则 $f=T\circ\varphi$ 即为所求。唯一性来自两个这样的映射的左复合 $T$ 必固定三个边界点，从而只能为恒等映射。

## 相关页面

- 先修：[复变函数目录](index.md)、[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)
- 相关：[全纯开拓与整函数构造](continuation.md)、[调和函数与多复变](harmonic.md)
- 数学物理方法对照：[保形变换](../math-physics/conformal.md)、[解析函数](../math-physics/analytic.md)
- 返回：[复变函数目录](index.md)
