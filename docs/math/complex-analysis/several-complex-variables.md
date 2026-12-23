# 多复变函数浅引

单复变中的 Cauchy 积分公式、最大模原理与 Riemann 映射定理构成了一套完整的理论。进入 $\mathbb C^n$（$n\ge2$）后，一部分结论仍可平行推广，另一部分却出现本质差异：单位球与双圆柱不全纯等价，某些域上的全纯函数会自动开拓到更大的域。本页以 $\mathbb C^2$ 为框架，介绍双圆柱上的 Cauchy 积分公式与 Taylor 展开、Cartan 定理、单位球与双圆柱的自同构群、Poincaré 定理，最后给出 Reinhardt 域上的 Laurent 展开与 Hartogs 开拓定理。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md) 与[全纯函数的积分表示](cauchy-integral.md)，以及单变量 Cauchy 积分公式、Taylor 展开与圆盘自同构群；后续：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md) 回到单复变分析主线。

!!! info "页面分工"
    本页与[调和函数与多复变](harmonic.md)共享多复变内容。本页以 $\mathbb C^2$ 为框架，给出多圆柱上的 Cauchy 公式、Cartan 定理、自同构群、Poincaré 定理与 Hartogs 现象的详细证明和例题；[调和函数与多复变](harmonic.md)第 4–6 节给出对应的 $\mathbb C^n$ 一般表述，并与调和函数、Dirichlet 问题衔接。两页的相关结论为平行表述，编号各自独立。

## 1. 多复变全纯函数与 Cauchy 积分公式

在 $\mathbb C^2$ 中，多圆柱代替圆盘成为最基本的域；全纯性既可以按每个变量分别定义，也可以由此证明高维的 Cauchy 积分公式与 Taylor 展开。

!!! abstract "定义 1.1（多圆柱与全纯函数）"
    设 $w=(w_1,w_2)\in\mathbb C^2$，$r>0$。称

    $$D^2(w,r)=\{z=(z_1,z_2)\in\mathbb C^2:|z_1-w_1|<r,\ |z_2-w_2|<r\}$$

    为以 $w$ 为中心、半径 $r$ 的**多圆柱**（双圆柱），其**特征边界**为 $\partial_0D^2(w,r)=\{z:|z_1-w_1|=r,\ |z_2-w_2|=r\}$。若 $f$ 在域 $\Omega\subset\mathbb C^2$ 上每点 $u\in\Omega$ 的某邻域内有收敛的多重幂级数表示 $f(z)=\sum_{j,k\ge0}a_{jk}(z_1-u_1)^j(z_2-u_2)^k$，则称 $f$ 在 $\Omega$ 上**全纯**，记 $H(\Omega)$ 为其全体；若 $F=(f_1,f_2)$ 的两分量都全纯，则称 $F$ 为**全纯映射**，并记 $J_F=(\partial f_j/\partial z_k)_{j,k=1}^2$ 为 $F$ 的复 Jacobian 矩阵。

!!! abstract "定理 1.1（双圆柱上的 Cauchy 积分公式）"
    设 $f$ 在 $\overline{D^2(w,r)}$ 的邻域上全纯。则对任意 $z\in D^2(w,r)$，

    $$f(z)=\frac{1}{(2\pi\mathrm i)^2}\int_{|\zeta_1-w_1|=r}\int_{|\zeta_2-w_2|=r}\frac{f(\zeta_1,\zeta_2)}{(\zeta_1-z_1)(\zeta_2-z_2)}\,d\zeta_1d\zeta_2.$$

    积分沿特征边界 $\partial_0D^2(w,r)$ 进行。

??? note "证明"
    **要证**：双变量 Cauchy 积分公式对一切 $z\in D^2(w,r)$ 成立。

    **已知**：单变量 Cauchy 积分公式；$f$ 在 $\overline{D^2(w,r)}$ 的邻域上全纯。

    **第一步**：固定 $|\zeta_2-w_2|=r$。函数 $\zeta_1\mapsto f(\zeta_1,\zeta_2)$ 在 $|z_1-w_1|\le r$ 附近全纯，故由单变量 Cauchy 公式，

    $$f(z_1,\zeta_2)=\frac{1}{2\pi\mathrm i}\int_{|\zeta_1-w_1|=r}\frac{f(\zeta_1,\zeta_2)}{\zeta_1-z_1}\,d\zeta_1.$$

    **第二步**：对 $z_2\mapsto f(z_1,z_2)$ 再用单变量 Cauchy 公式，得

    $$f(z_1,z_2)=\frac{1}{2\pi\mathrm i}\int_{|\zeta_2-w_2|=r}\frac{f(z_1,\zeta_2)}{\zeta_2-z_2}\,d\zeta_2.$$

    把第一步代入；被积函数在紧集上连续，由 Fubini 定理可交换积分次序。

    **结论**：积分区域正是特征边界，故公式成立。$\square$

!!! abstract "定理 1.2（Taylor 展开与 Cauchy 不等式）"
    设 $f$ 在 $\overline{D^2(w,r)}$ 的邻域上全纯，$M=\max_{\partial_0D^2(w,r)}|f|$。则 $f$ 在 $D^2(w,r)$ 内有 Taylor 展开

    $$f(z)=\sum_{j,k\ge0}a_{jk}(z_1-w_1)^j(z_2-w_2)^k,\qquad a_{jk}=\frac{1}{j!k!}\frac{\partial^{j+k}f}{\partial z_1^j\partial z_2^k}(w),$$

    且 $|a_{jk}|\le M/r^{j+k}$；该级数在 $\overline{D^2(w,r)}$ 上绝对一致收敛。

??? note "证明"
    **要证**：Taylor 展开、系数公式与 Cauchy 不等式成立，且级数在 $\overline{D^2(w,r)}$ 上绝对一致收敛。

    **已知**：定理 1.1；几何级数展开 $\frac{1}{\zeta-z}=\sum_{j\ge0}\frac{(z-w)^j}{(\zeta-w)^{j+1}}$。

    **第一步**：取 $0<r'<r$。当 $z\in D^2(w,r')$ 时，对定理 1.1 的两个核分别用几何级数展开；由展开式在 $|\zeta_i-w_i|=r$ 上一致收敛，可逐项积分，得

    $$f(z)=\sum_{j,k\ge0}a_{jk}(z_1-w_1)^j(z_2-w_2)^k,\qquad a_{jk}=\frac{1}{(2\pi\mathrm i)^2}\int_{\partial_0D^2(w,r)}\frac{f(\zeta_1,\zeta_2)}{(\zeta_1-w_1)^{j+1}(\zeta_2-w_2)^{k+1}}\,d\zeta_1d\zeta_2.$$

    **第二步**：由 $|f|\le M$ 与每条圆周长为 $2\pi r$，

    $$|a_{jk}|\le\frac{1}{(2\pi)^2}M\frac{(2\pi r)^2}{r^{j+k+2}}=\frac{M}{r^{j+k}}.$$

    在 $w$ 处逐项求导即得系数公式。

    **第三步**：取 $R>r$ 使 $f$ 在 $\overline{D^2(w,R)}$ 上全纯，记 $M_R=\max_{\partial_0D^2(w,R)}|f|$。把第二步中的 $r$ 换成 $R$，得 $|a_{jk}|r^{j+k}\le M_R(r/R)^{j+k}$；由 $\sum_{j,k\ge0}(r/R)^{j+k}<\infty$，级数在 $\overline{D^2(w,r)}$ 上绝对一致收敛。

    **结论**：定理成立。$\square$

由定理 1.1 与 1.2 还可得到多复变的基本性质：全纯函数有任意阶偏导数，满足 Cauchy–Riemann 方程 $\partial f/\partial\bar z_j=0$；若全纯函数在域的非空开集上为零，则它在整个域上恒为零（唯一性定理）；全纯函数列内闭一致收敛的极限全纯且任意阶偏导数也内闭一致收敛（Weierstrass 定理）；内闭一致有界的全纯函数族必为正规族，即任意序列都有内闭一致收敛于全纯函数的子列（Montel 定理）。这些结论都可由固定变量、逐次应用单变量结论得到。

记 $\operatorname{Aut}(\Omega)$ 为域 $\Omega$ 的全纯自同构群。

## 2. Cartan 定理

单变量 Schwarz 引理说：把圆盘映入自身且固定原点的全纯映射在原点导数的模不超过 $1$，等号仅在旋转时成立。高维中这一结论推广为 Cartan 的两条定理：有界域上固定点且复 Jacobian 为单位阵的自映射必为恒等映射，而固定原点的有界圆型域的双全纯自映射必为线性映射。

!!! abstract "定理 2.1（Cartan 唯一性定理）"
    设 $U\subset\mathbb C^2$ 为有界域，$P\in U$，$f:U\to U$ 全纯，且 $f(P)=P$、$J_f(P)=I_2$（$I_2$ 为二阶单位阵）。则 $f(z)\equiv z$。

??? note "证明"
    **要证**：在所述条件下 $f$ 恒等于恒等映射。

    **已知**：$U$ 有界；$f(U)\subset U$；$f(P)=P$、$J_f(P)=I_2$；第 1 节的 Montel 定理与 Weierstrass 定理。

    **第一步**：平移坐标可设 $P=0$。由 $f(0)=0$、$J_f(0)=I_2$，在 $0$ 处展开

    $$f(z)=z+A_m(z)+O(|z|^{m+1})\qquad(z\to0),$$

    其中 $A_m=(A_m^{(1)},A_m^{(2)})$ 是第一项不恒为零的 $m$ 次齐次多项式，$m\ge2$；若不存在这样的项，则对 $f(z)-z$ 用第 1 节的唯一性定理得 $f\equiv z$。记 $f^1=f$、$f^{j+1}=f\circ f^j$，比较 Taylor 展开得

    $$f^j(z)=z+jA_m(z)+O(|z|^{m+1})\qquad(j\ge1,\ z\to0).$$

    **第二步**：由 $U$ 有界，$f^j(U)\subset U$，故 $\{f^j\}$ 在 $U$ 上内闭一致有界，由 Montel 定理为正规族；取子列 $f^{j_l}$ 内闭一致收敛于全纯函数 $F$。

    **第三步**：由 Weierstrass 定理，$f^{j_l}$ 在 $0$ 处的 $m$ 阶偏导数趋于 $F$ 在 $0$ 处的 $m$ 阶偏导数。但由第一步，$f^{j_l}$ 的 $m$ 次齐次部分是 $j_lA_m$，其系数当 $j_l\to\infty$ 时无界（除非 $A_m\equiv0$），而 $F$ 的 $m$ 阶偏导数在 $0$ 处有限，矛盾。

    **结论**：$A_m\equiv0$ 对一切 $m\ge2$，故 $f(z)=z$。$\square$

!!! abstract "定理 2.2（Cartan 线性化定理）"
    设 $U\subset\mathbb C^2$ 为有界圆型域（$0\in U$，且 $z\in U$、$\theta\in\mathbb R$ 蕴含 $e^{\mathrm i\theta}z\in U$）。若 $f:U\to U$ 为双全纯映射且 $f(0)=0$，则 $f(z)=Az$，其中 $A$ 为 $2\times2$ 常矩阵。

??? note "证明"
    **要证**：满足条件的双全纯映射 $f$ 必为线性。

    **已知**：$U$ 有界圆型；$f\in\operatorname{Aut}(U)$、$f(0)=0$；定理 2.1。

    **第一步**：对任意 $\theta\in\mathbb R$，令 $\rho_\theta(z)=e^{\mathrm i\theta}z$。由圆型性，$\rho_\theta\in\operatorname{Aut}(U)$。令

    $$g=\rho_{-\theta}\circ f^{-1}\circ\rho_\theta\circ f.$$

    则 $g(U)=U$、$g(0)=0$，且 $J_g(0)=e^{-\mathrm i\theta}J_{f^{-1}}(0)e^{\mathrm i\theta}J_f(0)=I_2$。由定理 2.1，$g=\mathrm{id}$，即 $f\circ\rho_\theta=\rho_\theta\circ f$。

    **第二步**：把 $f$ 在 $0$ 附近展开为齐次多项式之和 $f(z)=\sum_{m\ge0}F_m(z)$。由 $f(\rho_\theta z)=\rho_\theta f(z)$，比较 $m$ 次项得 $e^{\mathrm im\theta}F_m(z)=e^{\mathrm i\theta}F_m(z)$ 对一切 $\theta$ 成立；若 $m\ne1$，则 $F_m\equiv0$，故 $f(z)=F_1(z)=J_f(0)z$ 在 $0$ 的某邻域内成立。

    **第三步**：$f(z)-J_f(0)z$ 在 $U$ 上全纯，且在一个非空开集（$0$ 的邻域）上为零。由第 1 节的唯一性定理，它在 $U$ 上恒为零。

    **结论**：$f$ 是线性映射。$\square$

## 3. 单位球与双圆柱的自同构群

记单位圆盘 $\mathbb D=\{z\in\mathbb C:|z|<1\}$，单位双圆柱 $D^2=D^2(0,1)=\mathbb D^2$，球 $B^2(a,r)=\{z\in\mathbb C^2:|z-a|<r\}$ 与单位球 $B^2=B^2(0,1)$。单位双圆柱与单位球是有界圆型域中最基本的两个模型；其全纯自同构群分别由坐标圆盘的自同构与酉变换生成。

!!! abstract "定理 3.1（双圆柱的自同构群）"
    $\operatorname{Aut}(D^2)$ 恰由下列两类映射组成：

    $$(z_1,z_2)\mapsto\left(e^{\mathrm i\theta_1}\frac{z_1-a_1}{1-\bar a_1z_1},\ e^{\mathrm i\theta_2}\frac{z_2-a_2}{1-\bar a_2z_2}\right),$$

    $$(z_1,z_2)\mapsto\left(e^{\mathrm i\theta_1}\frac{z_2-a_1}{1-\bar a_1z_2},\ e^{\mathrm i\theta_2}\frac{z_1-a_2}{1-\bar a_2z_1}\right),$$

    其中 $a_1,a_2\in\mathbb D$，$\theta_1,\theta_2\in\mathbb R$。

??? note "证明"
    **要证**：$\operatorname{Aut}(D^2)$ 恰由上述两类映射组成。

    **已知**：定理 2.2；单变量圆盘的自同构 $z\mapsto e^{\mathrm i\theta}(z-a)/(1-\bar az)$。

    **第一步**：上述两类映射的每个坐标都是单变量圆盘自同构（第二类还交换两个坐标），故都是 $D^2$ 的双全纯自同构。反之，设 $\varphi\in\operatorname{Aut}(D^2)$，记 $\alpha=\varphi(0)=(\alpha_1,\alpha_2)$，令

    $$\psi(z)=\left(\frac{z_1-\alpha_1}{1-\bar\alpha_1z_1},\ \frac{z_2-\alpha_2}{1-\bar\alpha_2z_2}\right),$$

    则 $\psi\in\operatorname{Aut}(D^2)$，且 $g=\psi\circ\varphi$ 固定 $0$。由定理 2.2，$g(z)=Az$，$A$ 为 $2\times2$ 常矩阵。

    **第二步**：记 $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$。$g$ 把 $D^2$ 双射为自身，故 $az_1+bz_2$ 在 $D^2$ 上的像必须是 $\mathbb D$，而它又是半径 $|a|+|b|$ 的开圆盘，故 $|a|+|b|=1$；同理 $|c|+|d|=1$。对 $A^{-1}=\frac{1}{\Delta}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$（$\Delta=ad-bc$）作同样论证，得

    $$|\Delta|=|b|+|d|,\qquad |\Delta|=|a|+|c|.$$

    结合 $|a|+|b|=|c|+|d|=1$，两式相加得 $|\Delta|=1$。又 $1=|\Delta|\le|a||d|+|b||c|\le(|a|+|b|)(|c|+|d|)=1$，等号处处成立，故 $(|a|,|d|)=(1,1)$、$b=c=0$，或 $(|a|,|d|)=(0,0)$、$|b|=|c|=1$。

    **第三步**：于是 $A$ 或为对角酉矩阵 $\operatorname{diag}(e^{\mathrm i\theta_1},e^{\mathrm i\theta_2})$，或为反对角酉矩阵 $\begin{pmatrix}0&e^{\mathrm i\theta_1}\\e^{\mathrm i\theta_2}&0\end{pmatrix}$。由 $\varphi=\psi^{-1}\circ g$ 反解，分别得到定理中的两类形式。

    **结论**：$\operatorname{Aut}(D^2)$ 恰为定理所述的两类映射。$\square$

!!! abstract "定理 3.2（单位球的自同构群）"
    对 $a\in\mathbb D$ 定义

    $$\varphi_a(z_1,z_2)=\left(\frac{z_1-a}{1-\bar az_1},\ \frac{\sqrt{1-|a|^2}\,z_2}{1-\bar az_1}\right).$$

    则 $\varphi_a\in\operatorname{Aut}(B^2)$、$\varphi_a(a,0)=0$、$\varphi_a^{-1}=\varphi_{-a}$。记 $U(2)$ 为二阶酉群，$U(z)=Uz$（$U\in U(2)$）。若 $g\in\operatorname{Aut}(B^2)$ 且 $g(0)=0$，则 $g\in U(2)$；一般地，每个 $f\in\operatorname{Aut}(B^2)$ 都可写成

    $$f=U_1\circ\varphi_a\circ U_2,\qquad U_1,U_2\in U(2),\ a\in\mathbb D.$$

??? note "证明"
    **要证**：$\varphi_a$ 是 $B^2$ 的自同构；固定原点的自同构是酉变换；一般自同构可分解为两个酉变换与一个 $\varphi_a$ 的复合。

    **已知**：定理 2.2；直接计算。

    **第一步**：对 $z\in B^2$ 直接计算：

    $$|1-\bar az_1|^2-\left(|z_1-a|^2+(1-|a|^2)|z_2|^2\right)=(1-|a|^2)(1-|z_1|^2-|z_2|^2)>0,$$

    故 $\varphi_a$ 把 $B^2$ 映入自身；直接验证 $\varphi_{-a}\circ\varphi_a=\varphi_a\circ\varphi_{-a}=\mathrm{id}$，故 $\varphi_a\in\operatorname{Aut}(B^2)$ 且 $\varphi_a^{-1}=\varphi_{-a}$。

    **第二步**：设 $g\in\operatorname{Aut}(B^2)$ 且 $g(0)=0$。$B^2$ 是有界圆型域，由定理 2.2，$g(z)=Az$ 为线性映射。又 $g$ 把 $B^2$ 双射为自身，故 $A$ 把单位球面映到单位球面，即 $|Az|^2=|z|^2$ 对一切 $z$ 成立（由齐次性从球面推广）；因此 $A^*A=I_2$（$A^*$ 为共轭转置），$A\in U(2)$。

    **第三步**：设 $f\in\operatorname{Aut}(B^2)$，$\alpha=f(0)$。取 $U\in U(2)$ 使 $U\alpha=(|\alpha|,0)$，并令 $g=\varphi_{|\alpha|}\circ U\circ f$。则 $g(0)=0$，由第二步 $g=V\in U(2)$。于是

    $$f=U^{-1}\circ\varphi_{|\alpha|}^{-1}\circ V=U^{-1}\circ\varphi_{-|\alpha|}\circ V,$$

    是两个酉变换与一个 $\varphi$ 的复合（取 $U_1=U^{-1}$、$U_2=V$、$a=-|\alpha|$）。

    **结论**：定理成立。$\square$

## 4. Poincaré 定理

单复变中任意两个边界点多于一点的单连通域都全纯等价。进入 $\mathbb C^2$ 后这一结论不再成立；最著名的反例是单位双圆柱与单位球。

!!! abstract "定理 4.1（Poincaré 定理）"
    不存在把单位双圆柱 $D^2$ 双全纯地映为单位球 $B^2$ 的映射。

??? note "证明"
    **要证**：不存在双全纯映射 $\Phi:D^2\to B^2$。

    **已知**：定理 3.1、定理 3.2；$U(2)$ 连通；自同构群取紧集上一致收敛拓扑。

    **第一步**：反设存在双全纯映射 $\Phi:D^2\to B^2$。则 $h\mapsto\Phi\circ h\circ\Phi^{-1}$ 是拓扑群同构 $\operatorname{Aut}(D^2)\to\operatorname{Aut}(B^2)$，故保持连通性。

    **第二步**：由定理 3.1，$\operatorname{Aut}(D^2)$ 由两类映射组成：第一类保持两个坐标轴，第二类交换它们；坐标轴是否交换在紧集上一致收敛下不变，故两类都是闭集且互不相交，从而 $\operatorname{Aut}(D^2)$ 不连通。

    **第三步**：由定理 3.2，$\operatorname{Aut}(B^2)$ 是连通空间 $U(2)\times\mathbb D\times U(2)$ 在连续映射 $(U_1,a,U_2)\mapsto U_1\circ\varphi_a\circ U_2$ 下的像；$U(2)$ 与 $\mathbb D$ 都连通，故 $\operatorname{Aut}(B^2)$ 连通。

    **结论**：这与第一步的拓扑群同构矛盾，故不存在这样的双全纯映射。$\square$

$D^2$ 与 $B^2$ 作为实四维域是拓扑同胚的，但 Poincaré 定理说明拓扑等价不能推出全纯等价；单复变的 Riemann 映射定理是特殊现象，高维中域的全纯分类远比拓扑分类精细。

## 5. Hartogs 现象与 Hartogs 开拓定理

单复变中，若 $a$ 是域 $\Omega$ 的边界点，则 $1/(z-a)$ 在 $\Omega$ 上全纯且不能越过 $a$ 全纯开拓。多复变中这一事实失效：某些域上的每个全纯函数都能自动开拓到更大的域，这种现象称为 **Hartogs 现象**。

!!! abstract "定义 5.1（Reinhardt 域）"
    若域 $R\subset\mathbb C^2$ 满足：$(z_1,z_2)\in R$ 且 $\theta_1,\theta_2\in\mathbb R$ 蕴含 $(e^{\mathrm i\theta_1}z_1,e^{\mathrm i\theta_2}z_2)\in R$，则称 $R$ 为 **Reinhardt 域**。

!!! abstract "定理 5.1（Reinhardt 域上的 Laurent 展开）"
    设 $R\subset\mathbb C^2$ 为 Reinhardt 域，$f\in H(R)$。则 $f$ 在 $R$ 上有唯一 Laurent 展开

    $$f(z)=\sum_{j,k\in\mathbb Z}a_{jk}z_1^jz_2^k,$$

    且该级数在 $R$ 的任一紧集上一致收敛。

??? note "证明"
    **要证**：Laurent 展开存在、唯一且内闭一致收敛。

    **已知**：单变量 Laurent 定理；$R$ 为 Reinhardt 域；Laurent 系数唯一性。

    **第一步**：任取 $w=(w_1,w_2)\in R$，由 $R$ 的开放性与 Reinhardt 性，取 $\varepsilon>0$ 使

    $$\Omega(w,\varepsilon)=\{z:|w_1|-\varepsilon<|z_1|<|w_1|+\varepsilon,\ |w_2|-\varepsilon<|z_2|<|w_2|+\varepsilon\}\subset R$$

    （当 $|w_i|<\varepsilon$ 时把相应左端理解为 $0$，即在含 $0$ 的变量上用 Taylor 展开）。在 $\Omega(w,\varepsilon)$ 上先后对两个变量应用单变量 Laurent 定理，得 $f(z)=\sum_{j,k\in\mathbb Z}a_{jk}(w)z_1^jz_2^k$，内闭一致收敛。

    **第二步**：若 $w'\in\Omega(w,\varepsilon)$，由 Laurent 系数唯一性（在 $w_1,w_2\ne0$ 时用圆周积分）得 $a_{jk}(w')=a_{jk}(w)$。于是 $a_{jk}$ 在 $R$ 上局部常值；由 $R$ 连通，$a_{jk}$ 是与 $w$ 无关的常数。

    **第三步**：因此展开在每点的某个乘积圆环上内闭一致收敛；系数与点无关，故在 $R$ 的任一紧集上一致收敛到 $f$。

    **结论**：定理成立。$\square$

!!! abstract "定理 5.2（Reinhardt 域上的 Hartogs 开拓定理）"
    设 $R\subset\mathbb C^2$ 为 Reinhardt 域，且 $R$ 既含有满足 $z_1=0$ 的点，又含有满足 $z_2=0$ 的点。则任意 $f\in H(R)$ 有 Taylor 展开

    $$f(z)=\sum_{j,k\ge0}a_{jk}z_1^jz_2^k,$$

    并且可全纯开拓到

    $$R'=\{(\rho_1z_1,\rho_2z_2):(z_1,z_2)\in R,\ 0\le\rho_1,\rho_2\le1\}.$$

??? note "证明"
    **要证**：$f$ 的 Laurent 展开不含负次幂，且所得 Taylor 级数给出到 $R'$ 的全纯开拓。

    **已知**：定理 5.1；$R$ 为 Reinhardt 域且含有 $z_1=0$ 的点与 $z_2=0$ 的点。

    **第一步**：由定理 5.1，$f(z)=\sum_{j,k\in\mathbb Z}a_{jk}z_1^jz_2^k$。$R$ 含有点 $(0,z_2^0)$（由 $R$ 为开集可取 $z_2^0\ne0$）。固定 $z_2=z_2^0$，函数 $z_1\mapsto f(z_1,z_2^0)$ 在 $z_1=0$ 的邻域全纯，故其 Laurent 展开不含负次幂；对 $z_2$ 在 $z_2^0$ 附近重复这一论证，由系数唯一性得 $j<0$ 时 $a_{jk}=0$ 对一切 $k$ 成立。同理 $k<0$ 时 $a_{jk}=0$。于是 $f(z)=\sum_{j,k\ge0}a_{jk}z_1^jz_2^k$。

    **第二步**：任取 $z\in R$ 与 $0\le\rho_1,\rho_2\le1$，令 $w=(\rho_1z_1,\rho_2z_2)$。取 $z'\in R$ 使 $|z'_j|>|z_j|$，再取 $W\in R$ 使 $|W_j|>|z'_j|$（$R$ 为开集）。Taylor 级数在 $W$ 处收敛，由比较判别法（与 $W$ 处比较）在 $z'$ 处绝对收敛。对 $w$ 的充分小邻域内的 $w'$，有 $|w'_j|\le|z'_j|$，于是

    $$\sum_{j,k\ge0}|a_{jk}|\,|w'_1|^j|w'_2|^k\le\sum_{j,k\ge0}|a_{jk}|\,|z'_1|^j|z'_2|^k<\infty.$$

    因此该级数在 $w$ 的邻域内绝对一致收敛，其和 $F$ 全纯，且当 $w\in R$ 时 $F(w)=f(w)$（定理 5.1）。

    **结论**：$f$ 全纯开拓到 $R'$。$\square$

**一般 Hartogs 开拓定理（这里直接引用，不在本页证明）。** 设 $\Omega\subset\mathbb C^n$（$n\ge2$）为域，$K\subset\Omega$ 为紧集且 $\Omega\setminus K$ 连通。若 $f$ 在 $\Omega\setminus K$ 上全纯，则存在在 $\Omega$ 上全纯的函数 $F$，使 $F=f$ 于 $\Omega\setminus K$。定理 5.2 是它在 Reinhardt 域中的特殊情形。

!!! abstract "定义 5.2（全纯域）"
    若域 $\Omega$ 不存在更大的域 $\Omega'\supsetneq\Omega$，使 $\Omega$ 上每个全纯函数都能全纯开拓到 $\Omega'$，则称 $\Omega$ 为**全纯域**（domain of holomorphy）。

$\mathbb C$ 中每个域都是全纯域（边界点 $a$ 处的 $1/(z-a)$ 不能越过 $a$ 开拓）；而 $\mathbb C^n$（$n\ge2$）中存在非全纯域：例如在 $\mathbb C^2$ 中，球壳 $B_r=\{z:r<|z_1|^2+|z_2|^2<1\}$ 是 Reinhardt 域且每个坐标可取零，由定理 5.2 其上的全纯函数都开拓到 $B^2$。
这里 $B_r$ 对应的 $R'$ 恰为 $B^2$：$w=0$ 取 $\rho_1=\rho_2=0$，$w\ne0$ 时先把 $w$ 按正比例放大到 $B_r$ 再缩放回来，故 $B_r$ 不是全纯域。

## 例题

!!! example "例 6.1"
    设 $f(z_1,z_2)=z_1z_2^2$ 在单位双圆柱 $D^2=D^2(0,1)$ 上。写出它在 $0$ 处的 Taylor 系数，并用 Cauchy 不等式验证。

??? note "解答"
    $f$ 的 Taylor 展开只有 $a_{1,2}=1$ 一项，其余系数为零。对 $0<r<1$，在 $\partial_0D^2(0,r)$ 上 $|f|=r^3$，由定理 1.2 的 Cauchy 不等式 $|a_{j,k}|\le r^3/r^{j+k}$；取 $(j,k)=(1,2)$ 时右端为 $1$，与 $a_{1,2}=1$ 相符。由定理 1.1 的积分公式，

    $$a_{j,k}=\frac{1}{(2\pi\mathrm i)^2}\int_{\partial_0D^2(0,r)}\frac{\zeta_1\zeta_2^2}{\zeta_1^{j+1}\zeta_2^{k+1}}\,d\zeta_1d\zeta_2,$$

    只有当 $j=1$、$k=2$ 时积分非零，值为 $1$。

!!! example "例 6.2"
    证明：球壳 $B_r=\{z\in\mathbb C^2:r<|z_1|^2+|z_2|^2<1\}$（$0<r<1$）上的每个全纯函数都可全纯开拓到单位球 $B^2$。

??? note "解答"
    $B_r$ 是 Reinhardt 域：同时旋转两个坐标不改变 $|z_1|^2+|z_2|^2$。它含有 $z_1=0$ 的点（取 $|z_2|^2\in(r,1)$）及 $z_2=0$ 的点。由定理 5.2，$H(B_r)$ 中每个函数都可开拓到对应的 $R'$。对任意 $w\in B^2$：若 $w=0$，取任意 $z\in B_r$、$\rho_1=\rho_2=0$；若 $w\ne0$，取 $\lambda>1$ 使 $r<\lambda^2|w|^2<1$，令 $z=\lambda w\in B_r$、$\rho_1=\rho_2=1/\lambda$。故 $R'=B^2$，从而每个 $f\in H(B_r)$ 都可开拓到 $B^2$。

## 习题

1. 证明：$\mathbb C^2$ 上的有界全纯函数必为常数。
2. 证明：若 $\Omega\subset\mathbb C^2$ 为域，$f\in H(\Omega)$ 不恒为零，则 $f$ 的每个零点都不是孤立零点。

??? note "习题答案"
    **1.** 设 $|f|\le M$ 于 $\mathbb C^2$。固定 $z_2$，函数 $z_1\mapsto f(z_1,z_2)$ 是有界整函数，由单变量 Liouville 定理为常数 $g(z_2)$。于是 $g$ 在 $\mathbb C$ 上有界且整，故 $g$ 为常数，即 $f$ 为常数。

    **2.** 反设 $a$ 是 $f$ 的孤立零点，取 $r>0$ 使 $f$ 在 $B^2(a,r)\setminus\{a\}$ 上无零点。平移令 $a=0$。则 $1/f$ 在 $B^2(0,r)\setminus\{0\}$ 上全纯。该去心球是 Reinhardt 域，且分别含有 $z_1=0$ 与 $z_2=0$ 的点；由定理 5.2（其 $R'$ 为 $B^2(0,r)$），$1/f$ 可全纯开拓到 $B^2(0,r)$。设其开拓为 $F$。则在 $B^2(0,r)\setminus\{0\}$ 上 $fF=1$；两端在 $0$ 处连续（$f(0)=0$），令 $z\to0$ 得 $0=1$，矛盾。故 $a$ 不是孤立零点。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Riemann 映射定理与单值化](riemann-mapping.md)
- 后续：[Fourier 变换与 Paley–Wiener 定理](fourier-transform.md)
- 相关：[调和函数与多复变](harmonic.md)、[Picard 定理与微分几何方法](picard-theorems.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)
- 返回：[复变函数目录](index.md)
