# 多复变函数浅引

单复变中的 Cauchy 积分公式、最大模原理与 Riemann 映射定理构成了一套完整的理论；进入 $\mathbb C^n$（$n\ge2$）后，一部分结论可以平行推广，另一部分却出现本质差异：单位球与双圆柱不全纯等价，且存在 Hartogs 现象。本页介绍多复变全纯函数的基本工具：双圆柱上的 Cauchy 公式、Cartan 定理、单位球与双圆柱的自同构群、Poincaré 定理及 Reinhardt 域上的 Hartogs 开拓定理。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md) 与 [Riemann 映射定理与单值化](riemann-mapping.md)。相关：[调和函数与多复变](harmonic.md) 给出 $\mathbb C^n$ 的一般表述，[Picard 定理与微分几何方法](picard-theorems.md) 展示度量与正规族方法，单复变的完整构造见 [Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)；后续：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md) 回到单复变的分析主线。

!!! info "页面分工"
    本页是课程的多复变专题详页，以 $\mathbb C^2$ 为框架给出 Cauchy 公式、Cartan 定理、自同构群、Poincaré 定理与 Hartogs 现象的详细证明和例题；[调和函数与多复变](harmonic.md)第 4–6 节给出对应的 $\mathbb C^n$ 简述，并与调和函数、Dirichlet 问题衔接。两页内容有重叠，初读可先看本页，再回[调和函数与多复变](harmonic.md)看一般维数表述。

## 1. 多复变全纯函数与 Cauchy 积分公式

在 $\mathbb C^2$ 中，多圆柱代替圆盘成为最基本的域；全纯性既可以按每个变量分别定义，也可以用它来证明高维的 Cauchy 积分公式与 Taylor 展开。

!!! abstract "定义 1.1（多圆柱与全纯函数）"
    设 $w=(w_1,w_2)\in\mathbb C^2$，$r>0$。称

    $$D^2(w,r)=\{z=(z_1,z_2):|z_1-w_1|<r,\ |z_2-w_2|<r\}$$

    为以 $w$ 为中心、半径 $r$ 的**双圆柱**（多圆柱），其**特征边界**为 $\partial_0D^2(w,r)=\{z:|z_1-w_1|=r,\ |z_2-w_2|=r\}$。称 $f$ 在域 $\Omega\subset\mathbb C^2$ 上**全纯**，若每点邻域内存在收敛的多重幂级数表示 $f(z)=\sum_{j,k\ge0}a_{jk}(z_1-w_1)^j(z_2-w_2)^k$；若 $F=(f_1,f_2)$ 的两个分量都全纯，则称 $F$ 为**全纯映射**。固定其余变量时，全纯函数对每个变量分别全纯；反过来在多复变中分别全纯也是全纯（Hartogs 定理）。

!!! abstract "定理 1.1（双圆柱上的 Cauchy 积分公式）"
    设 $f$ 在 $\overline{D^2(w,r)}$ 的邻域上全纯，则对任意 $z\in D^2(w,r)$，

    $$f(z)=\frac{1}{(2\pi i)^2}\int_{|\zeta_1-w_1|=r}\int_{|\zeta_2-w_2|=r}\frac{f(\zeta_1,\zeta_2)}{(\zeta_1-z_1)(\zeta_2-z_2)}\,d\zeta_1d\zeta_2.$$

    积分沿特征边界 $\partial_0D^2(w,r)$ 进行。

??? note "证明"
    **要证**：双变量 Cauchy 积分公式对一切 $z\in D^2(w,r)$ 成立。

    **已知**：单变量 Cauchy 积分公式；$f$ 在闭双圆柱的邻域全纯。

    **第一步**：固定 $|\zeta_2-w_2|=r$。函数 $\zeta_1\mapsto f(\zeta_1,\zeta_2)$ 在 $|z_1-w_1|<r$ 附近全纯，故由单变量 Cauchy 公式，

    $$f(z_1,\zeta_2)=\frac{1}{2\pi i}\int_{|\zeta_1-w_1|=r}\frac{f(\zeta_1,\zeta_2)}{\zeta_1-z_1}\,d\zeta_1.$$

    **第二步**：固定 $z_1$，对 $z_2\mapsto f(z_1,z_2)$ 再用单变量 Cauchy 公式：

    $$f(z_1,z_2)=\frac{1}{2\pi i}\int_{|\zeta_2-w_2|=r}\frac{f(z_1,\zeta_2)}{\zeta_2-z_2}\,d\zeta_2.$$

    把第一步代入并交换积分次序（被积函数在紧集上连续，由 Fubini 定理允许）即得所求二重积分。

    **第三步**：积分区域正是特征边界 $\partial_0D^2(w,r)$，故公式成立。

    **结论**：双圆柱上的 Cauchy 积分公式成立。$\square$

!!! abstract "定理 1.2（Taylor 展开与 Cauchy 不等式）"
    设 $f$ 在 $\overline{D^2(w,r)}$ 的邻域上全纯，$M=\max_{\partial_0D^2(w,r)}|f|$。则 $f$ 在 $D^2(w,r)$ 内有 Taylor 展开

    $$f(z)=\sum_{j,k=0}^{\infty}a_{jk}(z_1-w_1)^j(z_2-w_2)^k,\qquad a_{jk}=\frac{1}{j!k!}\frac{\partial^{j+k}f}{\partial z_1^j\partial z_2^k}(w),$$

    且 $|a_{jk}|\le M/r^{j+k}$；这个级数在 $\overline{D^2(w,r)}$ 上绝对一致收敛。

??? note "证明"
    **要证**：Taylor 展开式、系数公式及 Cauchy 不等式成立，级数内闭绝对一致收敛。

    **已知**：定理 1.1；几何级数展开 $\dfrac{1}{\zeta-z}=\sum_{j\ge0}\dfrac{(z-w)^j}{(\zeta-w)^{j+1}}$。

    **第一步**：取 $0<r'<r$。当 $z\in D^2(w,r')$ 时，由几何级数展开并对两个核分别展开：

    $$\frac{1}{(\zeta_1-z_1)(\zeta_2-z_2)}=\sum_{j,k\ge0}\frac{(z_1-w_1)^j(z_2-w_2)^k}{(\zeta_1-w_1)^{j+1}(\zeta_2-w_2)^{k+1}}.$$

    代入定理 1.1 的积分。由于 $|\zeta_i-w_i|=r$ 上展开式一致收敛，可逐项积分，得到 $f(z)=\sum_{j,k}a_{jk}(z_1-w_1)^j(z_2-w_2)^k$，其中

    $$a_{jk}=\frac{1}{(2\pi i)^2}\int_{\partial_0D^2(w,r)}\frac{f(\zeta_1,\zeta_2)}{(\zeta_1-w_1)^{j+1}(\zeta_2-w_2)^{k+1}}\,d\zeta_1d\zeta_2.$$

    **第二步**：对上式取绝对值，利用 $|f|\le M$ 与圆周长度 $2\pi r$：

    $$|a_{jk}|\le\frac{1}{(2\pi)^2}\cdot M\cdot\frac{(2\pi r)^2}{r^{j+k+2}}=\frac{M}{r^{j+k}}.$$

    在 $w$ 处逐项求导即得系数公式 $a_{jk}=\partial_1^j\partial_2^kf(w)/(j!k!)$。

    **第三步**：由于 $f$ 在 $\overline{D^2(w,r)}$ 的某个邻域上全纯，存在 $R>r$ 使 $f$ 在 $\overline{D^2(w,R)}$ 上全纯。把第一步与第二步中的 $r$ 换成 $R$，得 $|a_{jk}|\le M_R/R^{j+k}$，于是在 $\overline{D^2(w,r)}$ 上 $|a_{jk}|r^{j+k}\le M_R(r/R)^{j+k}$。由 $\sum_{j,k}(r/R)^{j+k}<\infty$，级数在 $\overline{D^2(w,r)}$ 上绝对一致收敛。

    **结论**：定理成立。$\square$

由定理 1.1 与 1.2 还可得到多复变的基本性质：全纯函数有任意阶偏导数，满足 Cauchy–Riemann 方程 $\partial f/\partial\bar z_j=0$；若全纯函数在域的非空开集上为零则恒为零；最大模原理、Weierstrass 定理（全纯函数列内闭一致收敛的极限全纯且偏导数也内闭一致收敛）及 Montel 定理（内闭一致有界族正规）都可由固定变量、逐次应用单变量结论得到。

## 2. Cartan 定理

单变量 Schwarz 引理说：把圆盘映入自身且固定原点的全纯映射在原点导数的模不超过 $1$，等号仅在旋转时成立。在高维中，这一结论推广为 Cartan 的两条定理：固定点且 Jacobi 矩阵为单位阵的自映射必为恒等映射，而固定原点的圆型域双全纯自映射必为线性映射。

!!! abstract "定理 2.1（Cartan 唯一性定理）"
    设 $U\subset\mathbb C^2$ 为有界域，$P\in U$，$f:U\to U$ 全纯，且 $f(P)=P$、$J_f(P)=I_2$。则 $f(z)\equiv z$。

??? note "证明"
    **要证**：在所述条件下 $f$ 恒等于恒等映射。

    **已知**：$U$ 有界；$f(U)\subset U$；$f(P)=P$、$J_f(P)=I_2$；$\mathbb C^2$ 中的 Montel 定理与 Weierstrass 定理（见本页第 1 节）。

    **第一步**：平移坐标可设 $P=0$。在 $0$ 处展开 $f(z)=z+A_m(z)+O(|z|^{m+1})$，其中 $A_m=(A_m^{(1)},A_m^{(2)})$ 是第一项不恒为零的 $m$ 次齐次多项式，$m\ge2$；若不存在这样的项则 $f\equiv z$。记 $f^1=f$、$f^{j+1}=f\circ f^j$，比较 Taylor 展开得

    $$f^j(z)=z+jA_m(z)+O(|z|^{m+1})\qquad(j\ge1).$$

    **第二步**：由 $U$ 有界，$f^j(U)\subset U$，故 $\{f^j\}$ 在 $U$ 上内闭一致有界，由 Montel 定理为正规族；取子列 $f^{j_l}$ 内闭一致收敛于全纯函数 $F$。

    **第三步**：由 Weierstrass 定理，$f^{j_l}$ 在 $0$ 处的 $m$ 阶偏导数趋于 $F$ 在 $0$ 处的 $m$ 阶偏导数。但由第一步，$f^{j_l}$ 的 $m$ 次齐次部分是 $j_lA_m$，其系数当 $j_l\to\infty$ 时无界（除非 $A_m\equiv0$），而 $F$ 的 $m$ 阶偏导数在 $0$ 处有限，矛盾。故 $A_m\equiv0$ 对一切 $m\ge2$ 成立，从而 $f(z)=z$。

    **结论**：$f$ 为恒等映射。$\square$

!!! abstract "定理 2.2（Cartan 线性化定理）"
    设 $U\subset\mathbb C^2$ 为有界圆型域（$0\in U$，且 $z\in U$、$|\lambda|<1$ 蕴含 $\lambda z\in U$）。若 $f:U\to U$ 为双全纯映射且 $f(0)=0$，则 $f$ 是线性映射 $f(z)=Az$，其中 $A$ 为常矩阵。

??? note "证明"
    **要证**：满足条件的双全纯映射 $f$ 必为线性。

    **已知**：$U$ 有界圆型；$f\in\operatorname{Aut}(U)$、$f(0)=0$；定理 2.1。

    **第一步**：对任意 $\theta\in\mathbb R$，令 $\rho_\theta(z)=e^{i\theta}z$。由圆型性，$\rho_\theta\in\operatorname{Aut}(U)$。令

    $$g=\rho_{-\theta}\circ f^{-1}\circ\rho_\theta\circ f.$$

    则 $g(U)=U$、$g(0)=0$，且在 $0$ 处 $J_g(0)=e^{-i\theta}I\cdot J_{f^{-1}}(0)\cdot e^{i\theta}I\cdot J_f(0)=I_2$。由定理 2.1，$g=\mathrm{id}$，即 $f\circ\rho_\theta=\rho_\theta\circ f$。

    **第二步**：把 $f$ 在 $0$ 附近展开为齐次多项式之和 $f(z)=\sum_{m\ge0}F_m(z)$。由 $f(e^{i\theta}z)=e^{i\theta}f(z)$，比较 $m$ 次项得 $e^{im\theta}F_m(z)=e^{i\theta}F_m(z)$ 对一切 $\theta$ 成立。若 $m\ne1$，这迫使 $F_m\equiv0$，故 $f(z)=F_1(z)=J_f(0)z$ 在 $0$ 的某邻域内成立。

    **第三步**：$f(z)-J_f(0)z$ 在 $U$ 上全纯，且在一个非空开集（$0$ 的邻域）上为零；由全纯函数的唯一性定理，它在 $U$ 上恒为零。

    **结论**：$f$ 是线性映射。$\square$

## 3. 单位球与双圆柱的自同构群

记单位双圆柱为 $D^2=\{z:|z_1|<1,\ |z_2|<1\}$，单位球为 $B^2=\{z:|z_1|^2+|z_2|^2<1\}$。它们是 $\mathbb C^2$ 中最基本的两个有界圆型域，其全纯自同构群分别由坐标圆盘的自同构与酉变换生成。

!!! abstract "定理 3.1（双圆柱的自同构群）"
    $\operatorname{Aut}(D^2)$ 由下列两类映射的全部组成：

    $$(z_1,z_2)\mapsto\left(e^{i\theta_1}\frac{z_1-a_1}{1-\bar a_1z_1},\ e^{i\theta_2}\frac{z_2-a_2}{1-\bar a_2z_2}\right),$$

    $$(z_1,z_2)\mapsto\left(e^{i\theta_1}\frac{z_2-a_1}{1-\bar a_1z_2},\ e^{i\theta_2}\frac{z_1-a_2}{1-\bar a_2z_1}\right),$$

    其中 $a_1,a_2\in D=\{|z|<1\}$，$\theta_1,\theta_2\in\mathbb R$。

??? note "证明"
    **要证**：$\operatorname{Aut}(D^2)$ 恰由上述两类映射组成。

    **已知**：定理 2.2；单变量圆盘的自同构群；线性映射把 $D^2$ 映到自身的条件。

    **第一步**：上述映射的每个坐标都是单变量圆盘自同构或坐标交换，显然是 $D^2$ 的双全纯自同构。反之，设 $\varphi\in\operatorname{Aut}(D^2)$，记 $\alpha=\varphi(0)=(\alpha_1,\alpha_2)$，令

    $$\psi(z)=\left(\frac{z_1-\alpha_1}{1-\bar\alpha_1z_1},\ \frac{z_2-\alpha_2}{1-\bar\alpha_2z_2}\right),$$

    则 $\psi\in\operatorname{Aut}(D^2)$，且 $g=\psi\circ\varphi$ 是 $D^2$ 上固定 $0$ 的自同构。由定理 2.2，$g(z)=Az$，其中 $A$ 为 $2\times2$ 常矩阵。

    **第二步**：记 $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$。由于 $g$ 与 $g^{-1}$ 都把 $D^2$ 双射到自身，坐标线性函数 $az_1+bz_2$ 在 $D^2$ 上的像必须是单位圆盘 $D$，而它在 $D^2$ 上的像是以 $|a|+|b|$ 为半径的圆盘，故 $|a|+|b|=1$；同理 $|c|+|d|=1$。对 $A^{-1}=\frac{1}{\Delta}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$（$\Delta=ad-bc$）用同样论证，得其两行的 $\ell^1$ 和也为 $1$，即

    $$|\Delta|=|b|+|d|,\qquad |\Delta|=|a|+|c|.$$

    两式相加得 $|\Delta|=1$。又 $1=|\Delta|\le|a||d|+|b||c|\le(|a|+|b|)(|c|+|d|)=1$，故等号处处成立；由此只能有 $(|a|,|d|)=(1,1)$、$b=c=0$，或 $(|a|,|d|)=(0,0)$、$|b|=|c|=1$。

    **第三步**：于是 $A$ 或为对角酉矩阵 $\operatorname{diag}(e^{i\theta_1},e^{i\theta_2})$，或为反对角酉矩阵 $\begin{pmatrix}0&e^{i\theta_1}\\ e^{i\theta_2}&0\end{pmatrix}$。由 $\varphi=\psi^{-1}\circ g$ 直接解出 $\varphi$ 的两类形式：对角情形给出第一类，反对角情形给出第二类（其中 $a_j$ 与 $\alpha_j$、$\theta_j$ 的对应由单变量圆盘自同构反解得到）。

    **结论**：$\operatorname{Aut}(D^2)$ 恰为定理所述的两类映射。$\square$

!!! abstract "定理 3.2（单位球的自同构群）"
    对 $a\in D$ 定义

    $$\varphi_a(z_1,z_2)=\left(\frac{z_1-a}{1-\bar az_1},\ \frac{\sqrt{1-|a|^2}\,z_2}{1-\bar az_1}\right).$$

    则 $\varphi_a\in\operatorname{Aut}(B^2)$、$\varphi_a(a,0)=0$、$\varphi_a^{-1}=\varphi_{-a}$。记 $U(2)$ 为二阶酉群，$U(z)=Uz$。若 $g\in\operatorname{Aut}(B^2)$ 且 $g(0)=0$，则 $g\in U(2)$；一般地，每个 $f\in\operatorname{Aut}(B^2)$ 都可写成

    $$f=U_1\circ\varphi_a\circ U_2,\qquad U_1,U_2\in U(2),\ a\in D.$$

??? note "证明"
    **要证**：$\varphi_a$ 是 $B^2$ 的自同构；固定原点的自同构是酉变换；一般自同构可分解为两个酉变换与一个 $\varphi_a$ 的复合。

    **已知**：定理 2.2（Cartan 线性化）；直接计算。

    **第一步**：对 $z\in B^2$ 直接计算：

    $$|1-\bar az_1|^2-\left(|z_1-a|^2+(1-|a|^2)|z_2|^2\right)=(1-|a|^2)(1-|z_1|^2-|z_2|^2)>0,$$

    故 $\varphi_a$ 把 $B^2$ 映入自身；同理 $\varphi_{-a}\circ\varphi_a=\mathrm{id}$，且 $\varphi_a$ 全纯，故 $\varphi_a\in\operatorname{Aut}(B^2)$。

    **第二步**：设 $g\in\operatorname{Aut}(B^2)$ 且 $g(0)=0$。$B^2$ 是有界圆型域，由定理 2.2，$g(z)=Az$ 为线性映射。又 $g$ 把 $B^2$ 双射到自身，故 $A$ 把单位球面映到单位球面，即 $|Az|^2=|z|^2$ 对一切 $z$ 成立（齐次性即可从球面推广到全空间），因此 $A^*A=I_2$，$A\in U(2)$。

    **第三步**：设 $f\in\operatorname{Aut}(B^2)$，$\alpha=f(0)$。取酉变换 $U$ 使 $U\alpha=(|\alpha|,0)$，并令 $g=\varphi_{|\alpha|}\circ U\circ f$。则 $g(0)=\varphi_{|\alpha|}(|\alpha|,0)=0$，由第二步 $g=V\in U(2)$。于是

    $$f=U^{-1}\circ\varphi_{|\alpha|}^{-1}\circ V=U^{-1}\circ\varphi_{-|\alpha|}\circ V,$$

    正是两个酉变换与一个 $\varphi$ 的复合。

    **结论**：定理成立。$\square$

结合定理 3.1、3.2 可得固定原点的自同构群：$\operatorname{Aut}_0(D^2)=\{(e^{i\theta_1}z_1,e^{i\theta_2}z_2)\}$（交换群），而 $\operatorname{Aut}_0(B^2)=U(2)$（非交换群）。

## 4. Poincaré 定理

单复变中任意两个边界点多于一点的单连通域都全纯等价。进入 $\mathbb C^2$ 后，这一结论不再成立；最著名的反例是单位双圆柱与单位球。

!!! abstract "定理 4.1（Poincaré 定理）"
    不存在把单位双圆柱 $D^2$ 双全纯地映为单位球 $B^2$ 的映射。

??? note "证明"
    **要证**：不存在双全纯映射 $\Phi:D^2\to B^2$。

    **已知**：定理 3.1、定理 3.2；$\operatorname{Aut}_0(D^2)$ 与 $\operatorname{Aut}_0(B^2)$ 的结构；双全纯映射诱导自同构群的同构。

    **第一步**：反设存在双全纯映射 $\Phi:D^2\to B^2$。$B^2$ 的自同构群可迁：任给 $\alpha\in B^2$，取酉变换 $U$ 使 $U\alpha=(|\alpha|,0)$，则 $\varphi_{|\alpha|}\circ U\in\operatorname{Aut}(B^2)$ 把 $\alpha$ 送到 $0$。故可取 $\Psi\in\operatorname{Aut}(B^2)$ 使 $\Psi(\Phi(0))=0$；以 $\Psi\circ\Phi$ 代替 $\Phi$，可设 $\Phi(0)=0$。

    **第二步**：映射 $h\mapsto\Phi\circ h\circ\Phi^{-1}$ 给出群同构 $\operatorname{Aut}(D^2)\to\operatorname{Aut}(B^2)$，并把固定原点的子群同构到固定原点的子群：$\operatorname{Aut}_0(D^2)\cong\operatorname{Aut}_0(B^2)$。

    **第三步**：由定理 3.1，$\operatorname{Aut}_0(D^2)$ 只含坐标乘子 $(e^{i\theta_1}z_1,e^{i\theta_2}z_2)$，两个这样的映射复合可交换，故为交换群；由定理 3.2，$\operatorname{Aut}_0(B^2)=U(2)$，而 $U(2)$ 非交换（例如 $\operatorname{diag}(1,-1)$ 与交换两坐标的矩阵不交换）。这与群同构矛盾。

    **结论**：不存在这样的双全纯映射。$\square$

$D^2$ 与 $B^2$ 作为实四维域是拓扑同胚的，但 Poincaré 定理说明拓扑等价不能推出全纯等价。这也说明单复变中的 Riemann 映射定理是特殊现象；在高维中，域的全纯分类远比拓扑分类精细。

## 5. Hartogs 现象与 Hartogs 定理

单复变中，若 $a$ 是域 $\Omega$ 的边界点，则 $1/(z-a)$ 在 $\Omega$ 上全纯且不能越过 $a$ 全纯开拓。多复变中这一事实失效：某些域上的每个全纯函数都能自动开拓到更大的域，这种现象称为 Hartogs 现象。

!!! abstract "定义 5.1（Reinhardt 域）"
    若域 $R\subset\mathbb C^2$ 满足：$(z_1,z_2)\in R$ 且 $\theta_1,\theta_2\in\mathbb R$ 蕴含 $(e^{i\theta_1}z_1,e^{i\theta_2}z_2)\in R$，则称 $R$ 为 **Reinhardt 域**。

!!! abstract "定理 5.1（Reinhardt 域上的 Laurent 展开）"
    设 $R\subset\mathbb C^2$ 为 Reinhardt 域，$f\in H(R)$。则 $f$ 在 $R$ 上有唯一 Laurent 展开

    $$f(z)=\sum_{j,k\in\mathbb Z}a_{jk}z_1^jz_2^k,$$

    且该级数在 $R$ 的任一紧集上一致收敛。

??? note "证明"
    **要证**：Laurent 展开存在、唯一且内闭一致收敛。

    **已知**：单变量 Laurent 定理；$R$ 为 Reinhardt 域。

    **第一步**：任取 $w=(w_1,w_2)\in R$，取 $\varepsilon>0$ 使

    $$\Omega(w,\varepsilon)=\{z:|w_1|-\varepsilon<|z_1|<|w_1|+\varepsilon,\ |w_2|-\varepsilon<|z_2|<|w_2|+\varepsilon\}\subset R$$

    （当 $|w_i|<\varepsilon$ 时把相应的左端理解为 $0$，即在含 $0$ 的变量上用 Taylor 展开）。在 $\Omega(w,\varepsilon)$ 上先后对两个变量应用单变量 Laurent 定理，得 $f(z)=\sum_{j,k\in\mathbb Z}a_{jk}(w)z_1^jz_2^k$ 内闭一致收敛。

    **第二步**：若 $w'\in\Omega(w,\varepsilon)$，由 Laurent 系数唯一性（在 $w_1,w_2\ne0$ 时用圆周积分）得 $a_{jk}(w')=a_{jk}(w)$。于是 $a_{jk}$ 在 $R$ 上局部常值；由 $R$ 连通，$a_{jk}$ 是与 $w$ 无关的常数。

    **第三步**：因此展开在 $R$ 的每点邻域内一致收敛，从而在任一紧集上一致收敛到 $f$。系数的唯一性由在固定圆周上的 Fourier 积分得到。

    **结论**：定理成立。$\square$

!!! abstract "定理 5.2（Reinhardt 域上的 Hartogs 开拓定理）"
    设 $R\subset\mathbb C^2$ 为 Reinhardt 域，且 $R$ 既含有满足 $z_1=0$ 的点，又含有满足 $z_2=0$ 的点。则任意 $f\in H(R)$ 有 Taylor 展开

    $$f(z)=\sum_{j,k\ge0}a_{jk}z_1^jz_2^k,$$

    并且可全纯开拓到

    $$R'=\{(\rho_1z_1,\rho_2z_2):(z_1,z_2)\in R,\ 0\le\rho_1,\rho_2\le1\}.$$

??? note "证明"
    **要证**：$f$ 的 Laurent 展开不含负次幂，且由所得的 Taylor 级数给出到 $R'$ 的全纯开拓。

    **已知**：定理 5.1；$R$ 为 Reinhardt 域且含有 $z_1=0$ 的点与 $z_2=0$ 的点。

    **第一步**：由定理 5.1，$f(z)=\sum_{j,k\in\mathbb Z}a_{jk}z_1^jz_2^k$。由于 $R$ 含有点 $(0,z_2^0)$（由 $R$ 为开集可取 $z_2^0\ne0$），若某个 $j<0$ 有 $a_{jk}\ne0$，则当 $z_1\to0$ 时通项含 $|z_1|^j$ 而发散，不可能在 $(0,z_2^0)$ 的邻域内一致收敛。故 $j<0$ 时 $a_{jk}=0$；同理 $k<0$ 时 $a_{jk}=0$。于是 $f$ 的展开只含非负次幂。

    **第二步**：任取 $z\in R$ 与 $0\le\rho_1,\rho_2\le1$，令 $w=(\rho_1z_1,\rho_2z_2)$。取 $z'\in R$ 充分接近 $z$，使 $|z'_j|>|z_j|$（$R$ 为开集，可以做到）。由于 Taylor 级数在 $z'$ 处绝对收敛，且对 $w'$ 落在 $w$ 的充分小邻域内有 $|w'_j|\le|z'_j|$，故

    $$\sum_{j,k\ge0}|a_{jk}|\,|w'_1|^j|w'_2|^k\le\sum_{j,k\ge0}|a_{jk}|\,|z'_1|^j|z'_2|^k<\infty.$$

    因此该级数在 $w$ 的邻域内绝对一致收敛，其和 $F(w)$ 全纯，且当 $w\in R$ 时 $F(w)=f(w)$。

    **结论**：$f$ 全纯开拓到 $R'$。$\square$

!!! abstract "定理 5.3（一般 Hartogs 开拓定理）"
    设 $\Omega\subset\mathbb C^n$（$n\ge2$）为域，$K\subset\Omega$ 为紧集且 $\Omega\setminus K$ 连通。若 $f$ 在 $\Omega\setminus K$ 上全纯，则存在 $F\in H(\Omega)$，使 $F$ 在 $\Omega\setminus K$ 上等于 $f$。

定理 5.2 是 Hartogs 定理在 Reinhardt 域中的特殊情形。由一般定理，球壳 $B_r=\{r<|z_1|^2+|z_2|^2<1\}$（$0<r<1$）上的每个全纯函数都可开拓到 $B^2$，而 $\mathbb C^2\setminus\{0\}$ 上的每个全纯函数都可开拓到 $\mathbb C^2$。

由此引入**全纯域**（domain of holomorphy）的概念：若域 $\Omega$ 不存在更大的域 $\Omega'\supsetneq\Omega$ 使 $H(\Omega)$ 中每个函数都能全纯开拓到 $\Omega'$，则称 $\Omega$ 为全纯域。$\mathbb C$ 中每个域都是全纯域；在 $\mathbb C^n$（$n\ge2$）中则存在非全纯域。另一个差别是：$n\ge2$ 时非零全纯函数的零点不能是孤立点——若 $a$ 是孤立零点，则 $1/f$ 在 $B^2(a,r)\setminus\{a\}$ 上全纯，由 Hartogs 开拓得到它在 $a$ 处也可全纯延拓，与 $f(a)=0$ 矛盾。

## 例题

!!! example "例 6.1"
    设 $f(z_1,z_2)=z_1z_2^2$ 在单位双圆柱 $D^2(0,1)$ 上。用 Cauchy 积分公式写出其在 $0$ 处的 Taylor 系数，并验证 Cauchy 不等式。

??? note "解答"
    $f$ 的 Taylor 展开只有 $a_{1,2}=1$ 一项，其余系数为零。由定理 1.2，取 $r<1$，$M=\max_{\partial_0D^2(0,r)}|z_1z_2^2|=r^3$，Cauchy 不等式给出 $|a_{j,k}|\le r^3/r^{j+k}$；对 $(j,k)=(1,2)$ 右端为 $1$，与 $a_{1,2}=1$ 相符。积分公式直接给出

    $$a_{j,k}=\frac{1}{(2\pi i)^2}\int_{\partial_0D^2(0,r)}\frac{\zeta_1\zeta_2^2}{\zeta_1^{j+1}\zeta_2^{k+1}}\,d\zeta_1d\zeta_2,$$

    只有当 $j=1$、$k=2$ 时积分非零，值为 $1$。

!!! example "例 6.2"
    证明：球壳 $B_r=\{z\in\mathbb C^2:r<|z_1|^2+|z_2|^2<1\}$（$0<r<1$）上的每个全纯函数都可全纯开拓到单位球 $B^2$。

??? note "解答"
    $B_r$ 是 Reinhardt 域：对每个坐标同时旋转不改变 $|z_1|^2+|z_2|^2$。它含有 $z_1=0$ 的点（取 $|z_2|^2\in(r,1)$）以及 $z_2=0$ 的点；并且由定理 5.2，对应的 $R'$ 恰为 $B^2$（因为对任意 $w\in B^2$，若 $w\ne0$ 取 $z=w$、$\rho_1=\rho_2=1$；若 $w=0$ 取任意 $z\in B_r$、$\rho_1=\rho_2=0$）。故每个 $f\in H(B_r)$ 都可开拓到 $B^2$。

!!! example "例 6.3"
    证明：若 $f$ 在 $\mathbb C^2\setminus\{0\}$ 上全纯，则 $f$ 可全纯开拓到 $\mathbb C^2$。

??? note "解答"
    $\mathbb C^2\setminus\{0\}$ 是 Reinhardt 域，且含有 $z_1=0$、$z_2\ne0$ 的点与 $z_2=0$、$z_1\ne0$ 的点。由定理 5.2，$f$ 有 Taylor 展开 $f(z)=\sum_{j,k\ge0}a_{jk}z_1^jz_2^k$，并可开拓到

    $$R'=\{(\rho_1z_1,\rho_2z_2):z\ne0,\ 0\le\rho_1,\rho_2\le1\}=\mathbb C^2,$$

    因为原点可取 $\rho_1=\rho_2=0$，其余点取 $\rho_1=\rho_2=1$。

## 习题

1. 证明：$\mathbb C^2$ 上的有界全纯函数必为常数。
2. 证明定理 3.2 中的 $\varphi_a$ 是 $B^2$ 的自同构，且 $\varphi_a^{-1}=\varphi_{-a}$。
3. 证明：若 $\Omega\subset\mathbb C^2$ 为域，$f\in H(\Omega)$ 不恒为零，则 $f$ 的每个零点都不是孤立零点。

??? note "习题答案"
    **1.** 设 $|f|\le M$ 于 $\mathbb C^2$。固定 $z_2$，函数 $z_1\mapsto f(z_1,z_2)$ 是有界整函数，由单变量 Liouville 定理为常数 $g(z_2)$。于是 $g$ 在 $\mathbb C$ 上有界且整，故 $g$ 为常数，即 $f$ 为常数。

    **2.** 记 $\varphi_a(z)=(w_1,w_2)$。直接验证 $\varphi_{-a}(\varphi_a(z))=z$，且由定理 3.2 证明第一步中的恒等式知 $\varphi_a(B^2)\subset B^2$；同理 $\varphi_{-a}(B^2)\subset B^2$。故 $\varphi_a$ 是双射且全纯，逆映射为全纯的 $\varphi_{-a}$，即为自同构。

    **3.** 反设 $a$ 是 $f$ 的孤立零点，取 $r>0$ 使 $f$ 在 $B^2(a,r)\setminus\{a\}$ 上无零点。平移令 $a=0$。则 $1/f$ 在 $B^2(0,r)\setminus\{0\}$ 上全纯。该去心球是 Reinhardt 域且含有两个坐标为零的点，由定理 5.2，$1/f$ 可全纯开拓到 $B^2(0,r)$。设其开拓为 $F$。则在 $B^2(0,r)\setminus\{0\}$ 上 $fF=1$；两端在 $0$ 处连续（$f(0)=0$），令 $z\to0$ 得 $0=1$，矛盾。故 $a$ 不是孤立零点。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Riemann 映射定理与单值化](riemann-mapping.md)
- 后续：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)
- 相关：[调和函数与多复变](harmonic.md)、[Picard 定理与微分几何方法](picard-theorems.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)
- 返回：[复变函数目录](index.md)
