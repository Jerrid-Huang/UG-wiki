# Weierstrass 因子分解与 Mittag–Leffler 定理

整函数可以看作无穷次多项式：多项式由零点与首项系数完全确定，整函数能否也用零点与重数写成无穷乘积？亚纯函数又能否由各极点的主部拼出？本页在复平面上证明 Weierstrass 因子分解定理、Mittag–Leffler 定理与插值定理，并定出复平面与 Riemann 球面的全纯自同构群，给出整函数与亚纯函数的规范表示。

!!! tip "前置与后续"
    前置：[全纯函数](holomorphic.md)、[Taylor 展开](taylor.md) 与 [Laurent 展开与残数](laurent-residue.md)，特别是 Liouville 定理与 Weierstrass 收敛定理。后续：[全纯开拓与整函数构造](continuation.md) 讨论一般域上的构造定理，[Riemann 映射定理与单值化](riemann-mapping.md) 与 [Picard 定理与微分几何方法](picard-theorems.md) 会再次使用整函数的表示。

## 1. 整函数、亚纯函数与自同构群

多项式与有理函数是最简单的整函数与亚纯函数。先刻画它们，再定出复平面和扩充复平面上的全部全纯自同构；这两件事都依赖无穷远点处的奇点类型。

!!! abstract "定义 1.1（整函数与亚纯函数）"
    设 $f$ 在 $\mathbb C$ 上全纯，则称 $f$ 为**整函数**（entire function）；若 $f$ 在 $\mathbb C$ 上除极点外全纯，则称 $f$ 为**亚纯函数**（meromorphic function）。整函数在 $\infty$ 处只有三种可能：可去奇点（此时为常数）、极点（此时为多项式）或本性奇点（此时称为超越整函数）。

!!! abstract "定理 1.1（亚纯函数为有理函数的判别法）"
    设 $f$ 为 $\mathbb C$ 上的亚纯函数，且 $\infty$ 是 $f$ 的可去奇点或极点，则 $f$ 是有理函数。

??? note "证明"
    **要证**：$f$ 是两个多项式之商。

    **已知**：$f$ 在 $\mathbb C$ 上除极点外全纯；$\infty$ 是 $f$ 的可去奇点或极点；Liouville 定理。

    **第一步**：取 $R>0$ 使 $f$ 在 $|z|>R$ 上全纯。设 $f$ 在 $\infty$ 处 Laurent 展开的主要部分为 $p(z)$：$\infty$ 为可去奇点时 $p\equiv0$，为极点时 $p$ 是多项式。在 $|z|\le R$ 内，$f$ 的极点只能有有限个，否则极点列的聚点将成为非孤立奇点。记这些极点为 $z_1,\dots,z_k$，相应主要部分为 $\varphi_j(z)$。

    **第二步**：令 $F(z)=f(z)-p(z)-\sum_{j=1}^k\varphi_j(z)$。在 $z_j$ 附近，$f-\varphi_j$ 有有限极限，而其余项全纯，故 $z_j$ 是 $F$ 的可去奇点；在 $\infty$ 附近，$f-p$ 有有限极限，而各 $\varphi_j(z)\to0$，故 $\infty$ 也是 $F$ 的可去奇点。于是 $F$ 为整函数且在 $\infty$ 处有有限极限，因而有界；由 Liouville 定理 $F\equiv c$。

    **第三步**：于是 $f(z)=c+p(z)+\sum_{j=1}^k\varphi_j(z)$。通分后它是两个多项式之商。

    **结论**：$f$ 是有理函数。$\square$

!!! abstract "定理 1.2（复平面与 Riemann 球面的全纯自同构群）"
    记 $\operatorname{Aut}(\mathbb C)$ 为 $\mathbb C$ 的全纯自同构群，$\operatorname{Aut}(\mathbb C^*)$ 为扩充复平面 $\mathbb C^*=\mathbb C\cup\{\infty\}$ 的亚纯自同构群。则

    $$\operatorname{Aut}(\mathbb C)=\{az+b:a,b\in\mathbb C,\ a\ne0\},\qquad \operatorname{Aut}(\mathbb C^*)=\left\{z\mapsto\frac{az+b}{cz+d}:a,b,c,d\in\mathbb C,\ ad-bc\ne0\right\}.$$

    后一个群与 $\mathrm{SL}(2,\mathbb C)$ 相差一个非零数量因子同构，由平移、伸缩与反演 $z\mapsto1/z$ 生成。

??? note "证明"
    **要证**：两个自同构群分别由一次多项式与分式线性变换组成。

    **已知**：定理 1.1；$\mathbb C$ 上全纯自同构的逆映射连续。

    **第一步**：设 $\alpha\in\operatorname{Aut}(\mathbb C)$。因 $\alpha^{-1}$ 连续，紧集 $K$ 在 $\alpha$ 下的原像 $\alpha^{-1}(K)$ 紧；故当 $|z_n|\to\infty$ 时不可能有 $\alpha(z_n)$ 有界，否则由 $z_n=\alpha^{-1}(\alpha(z_n))$ 得到 $|z_n|$ 有界，矛盾。于是 $|z|\to\infty$ 时 $|\alpha(z)|\to\infty$，$\infty$ 是 $\alpha$ 的极点，$\alpha$ 是多项式；单射性迫使其次数为 $1$，故 $\alpha(z)=az+b$，$a\ne0$。

    **第二步**：设 $\alpha\in\operatorname{Aut}(\mathbb C^*)$。若 $\alpha(\infty)=\infty$，则 $\alpha|_{\mathbb C}$ 是 $\mathbb C$ 的自同构，由第一步为 $cz+d$。若 $\alpha(\infty)\ne\infty$，则 $\beta(z)=1/(\alpha(z)-\alpha(\infty))$ 是 $\mathbb C^*$ 的亚纯自同构且 $\beta(\infty)=\infty$，于是 $\beta(z)=cz+d$。解出 $\alpha$ 得 $\alpha(z)=\dfrac{az+b}{cz+d}$，其中 $ad-bc\ne0$。

    **结论**：两个自同构群如定理所述。$\square$

## 2. 无穷乘积与 Weierstrass 因子分解定理

若整函数 $f$ 的零点为 $a_n$，把因子 $(1-z/a_n)$ 直接相乘会因 $\sum|z/a_n|$ 发散而不收敛。Weierstrass 的办法是在每个零点因子旁乘上一个指数因子，把对数主部抵消到 $n$ 次以上，使乘积内闭一致收敛。

!!! abstract "定义 2.1（无穷乘积与绝对收敛）"
    设 $1+u_n\ne0$。若部分积 $p_n=\prod_{k=1}^n(1+u_k)$ 收敛到有限非零极限 $p$，则称无穷乘积 $\prod_{n=1}^{\infty}(1+u_n)$ 收敛于 $p$。若 $\sum_{n=1}^{\infty}|u_n|<\infty$，则称该乘积**绝对收敛**；此时乘积收敛且与因子次序无关。

!!! abstract "引理 2.1（收敛因子的对数估计）"
    令 $E_n(w)=(1-w)\exp\left(\sum_{k=1}^{n-1}\frac{w^k}{k}\right)$（$n\ge1$，空和为 $0$）。当 $|w|\le\frac12$ 时，取满足 $\log E_n(0)=0$ 的对数分支，有

    $$\left|\log E_n(w)\right|\le2|w|^n.$$

??? note "证明"
    **要证**：$|w|\le1/2$ 时 $|\log E_n(w)|\le2|w|^n$。

    **已知**：$|w|<1$ 时 $\log(1-w)=-\sum_{k=1}^{\infty}w^k/k$；$|w|\le1/2$。

    **第一步**：由 $E_n(0)=1$，取 $\log E_n(w)=\log(1-w)+\sum_{k=1}^{n-1}w^k/k$，代入 $\log(1-w)$ 的幂级数得

    $$\log E_n(w)=-\sum_{k=n}^{\infty}\frac{w^k}{k}.$$

    **第二步**：当 $|w|\le1/2$ 时

    $$\left|\log E_n(w)\right|\le|w|^n\sum_{j=0}^{\infty}\frac{|w|^j}{n+j}\le|w|^n\sum_{j=0}^{\infty}2^{-j}=2|w|^n.$$

    **结论**：估计成立。$\square$

!!! abstract "定理 2.1（Weierstrass 因子分解定理）"
    设 $f$ 为不恒为零的整函数，$0$ 是 $f$ 的 $m$ 阶零点（$m\ge0$），其余零点为

    $$0<|a_1|\le|a_2|\le\cdots,\qquad \lim_{n\to\infty}|a_n|=\infty,$$

    重零点按重数重复列出。则存在整函数 $h$，使

    $$f(z)=z^m e^{h(z)}\prod_{n=1}^{\infty}E_n\!\left(\frac{z}{a_n}\right).$$

??? note "证明"
    **要证**：存在整函数 $h$ 使 $f(z)=z^m e^{h(z)}\prod_{n=1}^{\infty}E_n(z/a_n)$。

    **已知**：引理 2.1；$\lim_{n\to\infty}|a_n|=\infty$；$\mathbb C$ 单连通，无零点的整函数可写为 $e^{\text{整函数}}$。

    **第一步**：令 $g(z)=\prod_{n=1}^{\infty}E_n(z/a_n)$。任取 $R>0$，取 $N$ 使 $n\ge N$ 时 $|a_n|>2R$。当 $|z|\le R$、$n\ge N$ 时 $|z/a_n|\le1/2$，由引理 2.1 得

    $$\sum_{n=N}^{\infty}\left|\log E_n\!\left(\frac{z}{a_n}\right)\right|\le2\sum_{n=N}^{\infty}\left(\frac{R}{|a_n|}\right)^n\le2\sum_{n=N}^{\infty}2^{-n}<\infty.$$

    故 $\sum_{n=N}^{\infty}\log E_n(z/a_n)$ 在 $|z|\le R$ 上一致收敛，从而乘积在 $|z|\le R$ 上去掉有限项后一致收敛于非零全纯函数；去掉有限项不改变内闭一致收敛性，故 $g$ 为整函数。每个 $E_n(w)$ 仅以 $w=1$ 为单零点，而尾部因子无零点，故 $g$ 的零点恰为 $a_n$，重数等于其在序列中出现的次数。

    **第二步**：令 $H(z)=\dfrac{f(z)}{z^m g(z)}$。$z^m$ 与 $g$ 的零点及其重数恰与 $f$ 相同，故 $H$ 在 $0$ 及各 $a_n$ 处有可去奇点，延拓后为无零点整函数。

    **第三步**：$H'/H$ 是整函数且有原函数 $\Phi$。于是 $(He^{-\Phi})'\equiv0$，即 $H=Ce^{\Phi}$，把常数 $C\ne0$ 并入 $h=\Phi+\log C$ 得 $H=e^h$。

    **结论**：$f$ 具有定理所述的因子分解。$\square$

## 3. Mittag–Leffler 定理与亚纯函数的表示

与零点问题对偶的是极点问题：已知极点位置及每个极点处的主部，能否拼出一个亚纯函数？在 $\mathbb C$ 上，用多项式逐项抵消主部在紧集上的奇性即可。

!!! abstract "定理 3.1（Mittag–Leffler 定理）"
    设 $\{a_n\}$ 是 $\mathbb C$ 中互异且无聚点的点列，$\varphi_n(z)=\sum_{k=1}^{p_n}\frac{c_{n,k}}{(z-a_n)^k}$ 为给定主部。则存在 $\mathbb C$ 上的亚纯函数 $f$，其极点集恰为 $\{a_n\}$，且在 $a_n$ 处的主部恰为 $\varphi_n$。

??? note "证明"
    **要证**：存在亚纯函数 $f$，其极点集为 $\{a_n\}$ 且各极点主部为 $\varphi_n$。

    **已知**：$\{a_n\}$ 无聚点；每个 $\varphi_n$ 在 $a_n$ 外全纯；Weierstrass 一致收敛定理。

    **第一步**：取 $\varepsilon_n>0$ 使 $\sum_{n=1}^{\infty}\varepsilon_n<\infty$。若 $0$ 是某个 $a_{n_0}$，把对应项 $\varphi_{n_0}$ 单独保留；对其余 $a_n\ne0$，$\varphi_n$ 在 $|z|<|a_n|$ 内全纯，取其 Taylor 展开的足够多阶部分和 $P_n$，使

    $$\left|\varphi_n(z)-P_n(z)\right|<\varepsilon_n\qquad\left(|z|\le\frac{|a_n|}{2}\right).$$

    **第二步**：令

    $$g(z)=\varphi_{n_0}(z)+\sum_{n\ne n_0}\big(\varphi_n(z)-P_n(z)\big)$$

    （若 $0$ 不是极点则去掉第一项）。对任意 $R>0$，当 $n$ 充分大时 $|a_n|>2R$，于是在 $|z|\le R$ 上 $|\varphi_n-P_n|\le\varepsilon_n$，且 $P_n$ 全纯，故级数在 $|z|<R$ 上除有限个极点外内闭一致收敛。由 Weierstrass 定理，$g$ 在 $\{a_n\}$ 外全纯，且在 $a_n$ 附近 $g-\varphi_n$ 全纯。

    **第三步**：于是 $g$ 在每个 $a_n$ 处有主部 $\varphi_n$；若 $z\notin\{a_n\}$，取 $R>|z|$ 即知 $g$ 在 $z$ 附近全纯，故 $g$ 的极点集恰为 $\{a_n\}$。

    **结论**：$f=g$ 即为所求亚纯函数。$\square$

!!! abstract "定理 3.2（亚纯函数表为整函数之商）"
    $\mathbb C$ 上的每个亚纯函数 $f$ 都可写成 $f=g/h$，其中 $g,h$ 为整函数且 $h\not\equiv0$。

??? note "证明"
    **要证**：存在整函数 $g,h$，$h\not\equiv0$，使 $f=g/h$。

    **已知**：定理 2.1（Weierstrass 因子分解定理）。

    **第一步**：把 $f$ 的极点按重数排成无聚点的序列 $\{a_n\}$。由定理 2.1，取整函数 $h$，使 $h$ 的零点恰为这些 $a_n$，且零点重数等于极点阶数；若 $0$ 不是极点则令 $h(0)\ne0$。

    **第二步**：令 $g(z)=f(z)h(z)$。在极点 $a_n$ 附近，$f$ 的主部是有限和，而 $h$ 有相应阶零点，故 $g$ 在 $a_n$ 处有有限极限；在其余点 $g$ 全纯。因此 $g$ 可延拓为整函数，且 $f=g/h$。

    **结论**：亚纯函数是两整函数之商。$\square$

## 4. 插值定理

给定离散点集及每点处 Taylor 展开的前若干项，能否找到整条整函数实现这些数据？与因子分解类似，先用 Weierstrass 乘积造出在这些点具有高阶零点的函数，再用一维 $\bar\partial$ 方程修正截断误差。

!!! abstract "事实 4.1（一维 $\bar\partial$ 方程的可解性）"
    设 $D\subset\mathbb C$ 为区域，$u\in C^\infty(D)$。则存在 $v\in C^\infty(D)$，使 $\partial v/\partial\bar z=u$ 在 $D$ 上成立。

!!! abstract "定理 4.1（插值定理）"
    设 $\{z_j\}$ 为 $\mathbb C$ 中无聚点的点集，$n_j\ge1$，$a_{j,k}\in\mathbb C$（$0\le k\le n_j-1$）。则存在整函数 $g$，使

    $$g^{(k)}(z_j)=k!\,a_{j,k}\qquad(j\ge1,\ 0\le k\le n_j-1).$$

??? note "证明"
    **要证**：存在整函数 $g$，它在每个 $z_j$ 处的 Taylor 展开前 $n_j$ 项等于 $P_j(z)=\sum_{k=0}^{n_j-1}a_{j,k}(z-z_j)^k$。

    **已知**：定理 2.1（Weierstrass 因子分解）；事实 4.1；$\{z_j\}$ 无聚点。

    **第一步**：由定理 2.1 取整函数 $f$，使 $f$ 在 $z_j$ 处恰有 $n_j$ 阶零点。因 $\{z_j\}$ 离散，可取 $\varepsilon_j>0$ 使圆盘 $D(z_j,2\varepsilon_j)$ 两两不交。取 $\varphi_j\in C_c^\infty(D(z_j,2\varepsilon_j))$，使 $\varphi_j\equiv1$ 于 $\overline{D(z_j,\varepsilon_j)}$。令

    $$u(z)=\sum_{j\ge1}P_j(z)\varphi_j(z).$$

    因支集两两不交，该和在每点附近只有有限项非零，且 $u\in C^\infty(\mathbb C)$。

    **第二步**：令 $h(z)=\sum_{j\ge1}P_j(z)\,\partial\varphi_j/\partial\bar z$。在 $\overline{D(z_j,\varepsilon_j)}$ 上 $\varphi_j\equiv1$，故 $h\equiv0$；于是按 $0$ 延拓 $h/f$ 于各 $z_j$ 后得到 $C^\infty(\mathbb C)$ 函数（$f$ 的 $n_j$ 阶零点抵消 $h$ 的奇性）。由事实 4.1，取 $v\in C^\infty(\mathbb C)$ 解 $\partial v/\partial\bar z=h/f$。

    **第三步**：令 $g=u-fv$。则

    $$\frac{\partial g}{\partial\bar z}=\frac{\partial u}{\partial\bar z}-\frac{\partial(fv)}{\partial\bar z}=h-f\cdot\frac{h}{f}=0,$$

    故 $g$ 为整函数。在 $D(z_j,\varepsilon_j)$ 上 $\varphi_j\equiv1$，故 $u=P_j$，且 $h/f=0$ 导出 $v$ 全纯；于是 $g=P_j-fv$，而 $fv$ 由于 $f$ 的 $n_j$ 阶零点其 Taylor 展开从 $n_j$ 次项开始。故 $g$ 与 $P_j$ 在 $z_j$ 处的前 $n_j$ 项相同。

    **结论**：$g^{(k)}(z_j)=k!a_{j,k}$（$0\le k<n_j$），插值定理成立。$\square$

## 例题

!!! example "例 1.1"
    构造以全体正整数平方 $n^2$ 为单零点的整函数。

??? note "解答"
    取

    $$f(z)=\prod_{n=1}^{\infty}\left(1-\frac{z}{n^2}\right).$$

    由于 $\sum_{n=1}^{\infty}1/n^2<\infty$，对任意紧集 $K$，当 $n$ 充分大时 $|z/n^2|\le1/2$ 一致成立，且 $\sum|z/n^2|$ 在 $K$ 上一致收敛，故乘积在 $K$ 上一致收敛于整函数。每个因子仅以 $z=n^2$ 为零点且为单零点，各 $n^2$ 互异，故 $f$ 的零点恰为全体正整数平方，均为单零点。

!!! example "例 1.2"
    用 Mittag–Leffler 定理构造以全体整数为二阶极点、在每个 $n\in\mathbb Z$ 处主部为 $1/(z-n)^2$ 的亚纯函数。

??? note "解答"
    取

    $$f(z)=\sum_{n\in\mathbb Z}\frac{1}{(z-n)^2}.$$

    对任意不包含整数的紧集 $K$，取 $R$ 使 $K\subset\{|z|<R\}$。当 $|n|>2R$ 时，$z\in K$ 满足 $|z-n|\ge|n|/2$，故通项绝对值不超过 $4/n^2$；由 $\sum_{|n|>2R}1/n^2<\infty$ 及 Weierstrass 定理，级数在 $K$ 上一致收敛于全纯函数。在 $n$ 附近，除第 $n$ 项外各项全纯，故 $f$ 在 $n$ 处的主部恰为 $1/(z-n)^2$，无其他极点。

!!! example "例 1.3"
    求一个整函数 $g$，使它在 $0$ 处满足 $g(0)=1$、$g'(0)=0$，在 $1$ 处满足 $g(1)=0$、$g'(1)=-1$。

??? note "解答"
    由插值定理（定理 4.1），取 $z_1=0$、$n_1=2$，$a_{1,0}=1$、$a_{1,1}=0$；取 $z_2=1$、$n_2=2$，$a_{2,0}=0$、$a_{2,1}=-1$，即知这样的整函数存在。直接验证多项式

    $$g(z)=z^3-2z^2+1$$

    满足 $g(0)=1$、$g'(0)=0$、$g(1)=0$、$g'(1)=3-4=-1$，故它就是一个解。

## 习题

1. 证明：无零点的整函数必可写成 $e^{h(z)}$，其中 $h$ 为整函数。
2. 构造以 $\{n!:n\ge1\}$ 为单零点的整函数，并说明乘积的收敛性。
3. 利用插值定理证明存在整函数 $g$，使 $g(n)=(-1)^n$、$g'(n)=0$ 对一切 $n\in\mathbb N$ 成立；并写出一个这样的 $g$。

??? note "习题答案"
    **1.** 因 $f$ 无零点，$h=f'/f$ 是整函数。由 $\mathbb C$ 单连通，$h$ 有原函数 $H$。则 $(fe^{-H})'=e^{-H}(f'-H'f)=0$，故 $fe^{-H}\equiv C\ne0$。取 $c$ 使 $e^c=C$，令 $h=H+c$，即得 $f=e^h$。

    **2.** 取

    $$f(z)=\prod_{n=1}^{\infty}\left(1-\frac{z}{n!}\right).$$

    由 $\sum_{n=1}^{\infty}1/n!<\infty$，对任意紧集 $K$，当 $n$ 充分大时 $|z/n!|\le1/2$，且 $\sum_{n}|z/n!|$ 在 $K$ 上一致收敛；故由无穷乘积判别法与 Weierstrass 定理，该乘积内闭一致收敛于整函数，零点恰为各 $n!$，且均为单零点。

    **3.** 取点列 $z_j=j$、$n_j=2$、$a_{j,0}=(-1)^j$、$a_{j,1}=0$，由定理 4.1 即得存在这样的整函数。一个显式解是

    $$g(z)=\cos(\pi z),$$

    因为 $g(n)=(-1)^n$ 且 $g'(z)=-\pi\sin(\pi z)$，故 $g'(n)=0$。

## 相关页面

- 先修：[复数与复变函数](complex-numbers.md)、[全纯函数](holomorphic.md)、[Taylor 展开](taylor.md)、[Laurent 展开与残数](laurent-residue.md)
- 后续：[全纯开拓与整函数构造](continuation.md)、[Riemann 映射定理与单值化](riemann-mapping.md)、[Picard 定理与微分几何方法](picard-theorems.md)
- 返回：[复变函数目录](index.md)
