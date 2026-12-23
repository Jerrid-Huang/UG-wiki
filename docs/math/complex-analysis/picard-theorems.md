# Picard 定理与微分几何方法

非常数的整函数能取多少个值？全纯函数在孤立本性奇点附近的值分布有多丰富？Picard 的两个定理分别回答：非常数整函数至多遗漏一个值，本性奇点附近至多遗漏一个值。本页用微分几何方法处理它们：在域上构造负曲率度量，借 Ahlfors–Schwarz 引理把值分布化为度量比较，再以正规族与球面度量证明 Picard 大定理，并陈述 Schottky、Bloch 与 Landau 定理。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md) 与 [Riemann 映射定理与单值化](riemann-mapping.md)，以及紧集、内闭一致收敛与最大模原理等预备工具。后续：[多复变函数浅引](several-complex-variables.md)、[调和函数与多复变](harmonic.md)。

!!! info "页面分工"
    本页与[Riemann 映射定理与单值化](riemann-mapping.md)、[共形映射与 Riemann 映射定理](conformal.md)共享正规族与紧性论证。本页把正规族推广到球面度量下的亚纯函数族，用 Marty 判别法与两值省略定理处理值分布；后两页用 Montel 定理证明 Riemann 映射定理与边界对应。

## 1. 度量、曲率与三个模型域

把 $\rho(z)|dz|$ 看作平面上的长度元素，就能用微分几何语言描述全纯映射的伸缩性。本节建立度量与曲率，并计算 $\mathbb C$、$\mathbb D$、$\mathbb C_\infty$ 上三个模型度量的曲率。

!!! abstract "定义 1.1（度量与曲率）"
    设 $\Omega\subset\mathbb C$ 为域，$\rho\in C^2(\Omega)$ 且 $\rho>0$。称

    $$ds^2=\rho(z)^2|dz|^2$$

    为 $\Omega$ 上的**度量**，其**曲率**定义为

    $$K(z,\rho)=-\frac{\Delta\log\rho(z)}{\rho(z)^2},\qquad \Delta=4\frac{\partial^2}{\partial z\partial\bar z}=\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}.$$

    两点间距离为 $d_\rho(z_1,z_2)=\inf_\gamma\int_\gamma\rho(z)|dz|$，其中 $\gamma$ 取遍连接两点的曲线；这里的 $K$ 与该度量的 Gauss 曲率一致。

!!! abstract "定理 1.1（三个模型度量）"
    在 $\mathbb C$、单位圆盘 $\mathbb D=\{|z|<1\}$ 与扩充复平面 $\mathbb C_\infty=\mathbb C\cup\{\infty\}$ 上分别取

    $$\rho_E(z)=1,\qquad \lambda(z)=\frac{2}{1-|z|^2},\qquad \sigma(z)=\frac{2}{1+|z|^2}.$$

    则 $K(\cdot,\rho_E)=0$、$K(\cdot,\lambda)=-1$、$K(\cdot,\sigma)=+1$，分别称相应度量为**抛物**、**双曲**与**球（椭圆）**度量。

??? note "证明"
    **要证**：三个度量的曲率分别为 $0,-1,+1$。

    **已知**：$\Delta\log(1-|z|^2)=-4/(1-|z|^2)^2$，$\Delta\log(1+|z|^2)=4/(1+|z|^2)^2$，$\Delta\log1=0$。

    **第一步**：$\rho_E=1$，故 $\Delta\log\rho_E=0$，$K(z,\rho_E)=0$。

    **第二步**：$\log\lambda=\log2-\log(1-|z|^2)$，故 $\Delta\log\lambda=4/(1-|z|^2)^2=\lambda^2$，于是 $K(z,\lambda)=-1$。

    **第三步**：$\log\sigma=\log2-\log(1+|z|^2)$，故 $\Delta\log\sigma=-4/(1+|z|^2)^2=-\sigma^2$，于是 $K(z,\sigma)=+1$。

    **结论**：三个度量的曲率分别为 $0,-1,+1$。$\square$

!!! abstract "定理 1.2（曲率在共形拉回下不变）"
    设 $\Omega_1,\Omega_2\subset\mathbb C$ 为域，$f:\Omega_1\to\Omega_2$ 全纯且 $f'\ne0$，$\rho$ 为 $\Omega_2$ 上的度量。令 $f^*\rho(z)=\rho(f(z))|f'(z)|$，则 $f^*\rho$ 是 $\Omega_1$ 上的度量，且

    $$K(z,f^*\rho)=K(f(z),\rho).$$

??? note "证明"
    **要证**：$K(z,f^*\rho)=K(f(z),\rho)$。

    **已知**：$f'\ne0$，故 $\log|f'|$ 局部调和，$\Delta\log|f'|=0$；链式法则。

    **第一步**：设 $w=f(z)$，记 $\Delta_w$ 为 $w$ 平面上的 Laplace 算子。由链式法则，

    $$\Delta_z\log(\rho\circ f)=|f'(z)|^2(\Delta_w\log\rho)(f(z)).$$

    **第二步**：因 $\Delta_z\log|f'(z)|=0$，

    $$\Delta_z\log(f^*\rho)=\Delta_z\log(\rho\circ f)=|f'(z)|^2(\Delta_w\log\rho)(f(z)).$$

    **第三步**：又 $(f^*\rho)^2=|f'|^2(\rho\circ f)^2$，故

    $$K(z,f^*\rho)=-\frac{|f'|^2(\Delta_w\log\rho)\circ f}{|f'|^2(\rho\circ f)^2}=K(f(z),\rho).$$

    **结论**：曲率在共形拉回下不变。$\square$

## 2. Ahlfors–Schwarz 引理与推广的 Liouville 定理

曲率有负上界的度量上，全纯映射的伸缩受 Schwarz 型估计控制。Ahlfors–Schwarz 引理给出这一估计；把它用于整函数便得到推广的 Liouville 定理。

!!! abstract "定理 2.1（Ahlfors–Schwarz 引理）"
    设 $\alpha>0$，$U\subset\mathbb C$ 为域，$f:B(0,\alpha)\to U$ 全纯，$U$ 上度量 $\rho$ 满足 $K(w,\rho)\le-\beta<0$（$w\in U$），其中 $\beta>0$。则对一切 $z\in B(0,\alpha)$，

    $$f^*\rho(z)\le\frac{2\alpha}{\sqrt\beta\,(\alpha^2-|z|^2)},\qquad f^*\rho(z)=\rho(f(z))|f'(z)|.$$

??? note "证明"
    **要证**：不等式在 $B(0,\alpha)$ 上成立。

    **已知**：$K(\cdot,\rho)\le-\beta$；对 $0<r<\alpha$，直接代入定义 1.1 可验度量 $\mu_r(z)=\dfrac{2r}{\sqrt\beta(r^2-|z|^2)}$ 在 $B(0,r)$ 上的曲率为 $-\beta$；定理 1.2（拉回下曲率不变）。

    **第一步**：固定 $0<r<\alpha$。因 $f(\overline{B(0,r)})$ 是 $U$ 中的紧集，$f^*\rho$ 在 $\overline{B(0,r)}$ 上有界；当 $|z|\to r$ 时 $\mu_r(z)\to\infty$。令 $v=f^*\rho/\mu_r$，则 $v$ 在 $\overline{B(0,r)}$ 上连续、非负、在边界上趋于 $0$，故在某个 $\tau\in B(0,r)$ 处取得最大值。若最大值为 $0$ 则结论已成立；否则 $f^*\rho(\tau)>0$（从而 $f'(\tau)\ne0$）且 $\Delta\log v(\tau)\le0$。

    **第二步**：由定理 1.2，$K(\tau,f^*\rho)=K(f(\tau),\rho)\le-\beta$。于是

    $$\Delta\log v(\tau)=\Delta\log(f^*\rho)(\tau)-\Delta\log\mu_r(\tau)\ge\beta\big[(f^*\rho(\tau))^2-\mu_r(\tau)^2\big].$$

    左端非正，故 $f^*\rho(\tau)\le\mu_r(\tau)$，即 $v\le1$ 于 $B(0,r)$。

    **第三步**：因此对 $|z|<r$ 有 $f^*\rho(z)\le 2r/(\sqrt\beta(r^2-|z|^2))$。令 $r\to\alpha$，即得所述不等式。

    **结论**：Ahlfors–Schwarz 引理成立。$\square$

!!! abstract "定理 2.2（推广的 Liouville 定理）"
    设 $U\subset\mathbb C$ 为域，$\rho$ 为 $U$ 上的度量，$\beta>0$，且 $K(w,\rho)\le-\beta$ 对一切 $w\in U$ 成立。则任一整函数 $f:\mathbb C\to U$ 为常数。

??? note "证明"
    **要证**：$f$ 为常数。

    **已知**：定理 2.1；$\rho>0$。

    **第一步**：任取 $\alpha>0$。$f$ 把 $B(0,\alpha)$ 映入 $U$，由定理 2.1，对 $|z|<\alpha$ 有

    $$f^*\rho(z)\le\frac{2\alpha}{\sqrt\beta(\alpha^2-|z|^2)}.$$

    固定 $z\in\mathbb C$，令 $\alpha\to\infty$（$\alpha>|z|$），右端趋于 $0$，故 $f^*\rho(z)=0$。

    **第二步**：$f^*\rho(z)=\rho(f(z))|f'(z)|$，而 $\rho>0$，故 $f'(z)=0$ 对一切 $z$ 成立，$f$ 为常数。

    **结论**：定理成立。$\square$

特别地，取 $U=\mathbb D$、$\rho=\lambda$（此时 $\beta=1$），得到通常的 Liouville 定理：有界整函数必为常数；把有界整函数除以充分大的常数即可映入 $\mathbb D$。

## 3. $\mathbb C\setminus\{0,1\}$ 上的负曲率度量与 Picard 小定理

为证明整函数至多遗漏一个值，只需证明：若整函数取不到两个不同的值，则它为常数。平移、伸缩后可设遗漏值为 $0$ 与 $1$；于是需要在 $\mathbb C\setminus\{0,1\}$ 上构造曲率有负上界的度量。

!!! abstract "定理 3.1（$\mathbb C\setminus\{0,1\}$ 上的负曲率度量）"
    在 $\Omega_0=\mathbb C\setminus\{0,1\}$ 上令

    $$\mu(z)=|z|^{-5/6}|z-1|^{-5/6}\bigl(1+|z|^{1/3}\bigr)^{1/2}\bigl(1+|z-1|^{1/3}\bigr)^{1/2}.$$

    则存在常数 $\beta>0$，使 $K(z,\mu)\le-\beta$ 对一切 $z\in\Omega_0$ 成立。

??? note "证明"
    **要证**：存在 $\beta>0$，使 $K(z,\mu)\le-\beta$ 在 $\Omega_0$ 上成立。

    **已知**：记 $r=|z|$、$s=|z-1|$，由定义 1.1 直接求导得

    $$\Delta\log\mu=\frac{1}{18}\left[\frac{r^{-5/3}}{(1+r^{1/3})^2}+\frac{s^{-5/3}}{(1+s^{1/3})^2}\right].$$

    **第一步**：由 $K=-\Delta\log\mu/\mu^2$ 及 $\mu^2=r^{-5/3}s^{-5/3}(1+r^{1/3})(1+s^{1/3})$ 得

    $$K(z,\mu)=-\frac{1}{18}\left[\frac{s^{5/3}}{(1+r^{1/3})^3(1+s^{1/3})}+\frac{r^{5/3}}{(1+r^{1/3})(1+s^{1/3})^3}\right]<0.$$

    **第二步**：当 $z\to0$ 时 $r\to0$、$s\to1$，括号中第一项趋于 $1/2$、第二项趋于 $0$，故 $K(z,\mu)\to-1/36$；同理 $z\to1$ 时 $K(z,\mu)\to-1/36$。当 $z\to\infty$ 时 $r,s\to\infty$ 且 $r/s\to1$，括号两项均趋于 $+\infty$，故 $K(z,\mu)\to-\infty$。

    **第三步**：$K(z,\mu)$ 在 $\Omega_0$ 上连续且处处为负。由第二步，在 $0$、$1$ 的充分小邻域与 $|z|$ 充分大处 $K$ 有公共负上界；在其余紧集上 $K$ 连续，最大值仍为负数。故存在 $\beta>0$ 使 $K\le-\beta$。

    **结论**：度量 $\mu$ 的曲率有严格负上界。$\square$

!!! abstract "定理 3.2（Picard 小定理）"
    若整函数 $f$ 不取两个不同的复值 $a\ne b$，则 $f$ 为常数。等价地，非常数整函数取遍 $\mathbb C$ 中的一切值，至多遗漏一个值。

??? note "证明"
    **要证**：若 $f$ 遗漏两个不同值，则 $f$ 为常数。

    **已知**：定理 3.1 给出 $\Omega_0$ 上曲率有上界 $-\beta<0$ 的度量 $\mu$；定理 2.2（推广的 Liouville 定理）。

    **第一步**：设 $f$ 遗漏 $a,b\in\mathbb C$（$a\ne b$）。令 $g(z)=\dfrac{f(z)-a}{b-a}$，则 $g$ 为整函数且 $g(\mathbb C)\subset\Omega_0$。

    **第二步**：把定理 2.2 用于 $U=\Omega_0$ 与度量 $\mu$，得 $g$ 为常数，从而 $f=(b-a)g+a$ 也为常数。

    **结论**：非常数整函数至多遗漏一个值。$\square$

例如 $\mathrm e^z$ 遗漏 $0$，$\mathrm e^z+1$ 遗漏 $1$，而 $\cosh z$ 与 $\sinh z$ 取遍所有复值。

## 4. 正规族、Marty 判别法与 Picard 大定理

对孤立本性奇点，需要研究函数在去心圆盘上的值分布。把亚纯函数视为 $\mathbb C_\infty$ 上的映射并用球面距离，可把正规族概念推广到亚纯函数族；Marty 判别法用球面导数刻画正规性，而两值省略的族是正规族，这正是不取两个值时 Picard 大定理的核心。

!!! abstract "定义 4.1（球面距离与亚纯正规族）"
    在扩充复平面 $\mathbb C_\infty$ 上取定理 1.1 的球面度量 $\sigma$，相应距离为

    $$d(z,w)=2\arctan\left|\frac{z-w}{1+\bar w z}\right|\qquad(z,w\in\mathbb C),$$

    含 $\infty$ 时取极限。设 $\mathcal F$ 是域 $\Omega$ 上的亚纯函数族。若 $\mathcal F$ 中任一序列都有子列在 $\Omega$ 的任意紧集上按球面距离一致收敛到 $\Omega$ 上的亚纯函数（极限可取恒为 $\infty$），则称 $\mathcal F$ 为**正规族**。

!!! abstract "定理 4.1（Marty 判别法）"
    域 $\Omega$ 上的亚纯函数族 $\mathcal F$ 为正规族，当且仅当对每个紧集 $E\subset\Omega$，存在常数 $M_E$，使

    $$\frac{2|f'(z)|}{1+|f(z)|^2}\le M_E\qquad(z\in E,\ f\in\mathcal F),$$

    其中左端即球面导数 $f^*\sigma$，且在极点处按极限理解。

??? note "证明"
    **要证**：$\mathcal F$ 正规当且仅当球面导数 $f^*\sigma=2|f'|/(1+|f|^2)$ 在每个紧集上一致有界。

    **已知**：球面度量 $\sigma$；Arzelà–Ascoli 定理（这里直接引用，见 [Riemann 映射定理与单值化](riemann-mapping.md)）；Weierstrass 定理。

    **第一步（必要性）**：反设 $\mathcal F$ 正规但球面导数在某个紧集 $E$ 上不一致有界。取子列 $f_n$ 使 $\max_E f_n^*\sigma$ 无界，再由正规性取子列在球面距离下内闭一致收敛于亚纯函数 $g$。对每点 $z\in E$，取圆盘 $B(z,\delta)$ 使 $\overline{B(z,\delta)}\subset\Omega$，且 $g$ 或 $1/g$ 在 $B(z,\delta)$ 上全纯；缩小 $\delta$ 并可取 $n$ 充分大，使相应的 $f_n$ 在更小的圆盘上无极点（或 $1/f_n$ 无极点）。若 $g$ 全纯，由 Weierstrass 定理（内闭一致收敛蕴含各阶导数内闭一致收敛）$f_n^*\sigma$ 一致收敛；若 $g$ 有极点，则 $1/g$ 全纯且 $f_n$ 最终无零点，$(1/f_n)^*\sigma$ 一致收敛，而 $f_n^*\sigma$ 在 $f_n$ 的非极点处等于它、在极点处为 $0$，故同样有界。用有限覆盖得到 $f_n^*\sigma$ 在 $E$ 上有界，矛盾。

    **第二步（充分性）**：若球面导数在每个紧集上一致有界，对紧集 $E$ 取紧集 $K$ 含 $E$ 的邻域，设 $f^*\sigma\le M_K$ 于 $K$。对连接 $z_1,z_2\in E$ 且落在 $K$ 中的曲线 $\gamma$，

    $$d(f(z_1),f(z_2))\le\int_\gamma f^*\sigma\,|dz|\le M_K\cdot\operatorname{length}(\gamma),$$

    故 $\mathcal F$ 在 $E$ 上按球面距离等度连续；结合球面的紧性，由 Arzelà–Ascoli 定理及对角线法，任一序列有子列内闭一致收敛（球面距离）到亚纯函数，故 $\mathcal F$ 正规。

    **结论**：Marty 判别法成立。$\square$

!!! abstract "定理 4.2（Montel 两值省略定理）"
    设 $\mathcal F$ 是域 $\Omega$ 上的亚纯函数族。若存在三个不同的点 $P,Q,R\in\mathbb C_\infty$，使每个 $f\in\mathcal F$ 都不取 $P,Q,R$，则 $\mathcal F$ 为正规族。特别地，取值于 $\mathbb C$ 且同时不取两个固定复数的全纯函数族是正规族。

??? note "证明"
    **要证**：不取三个不同点的亚纯函数族是正规族。

    **已知**：定理 3.1 的度量 $\mu$ 与常数 $\beta$；定理 2.1；定理 4.1（Marty）；球面度量 $\sigma$。

    **第一步**：作分式线性变换把 $P,Q,R$ 分别送到 $0,1,\infty$。它把族中每个函数变为不取 $0,1,\infty$ 的函数，因而是全纯且不取 $0,1$ 的函数。分式线性变换是 $\mathbb C_\infty$ 的同胚，保持内闭一致收敛性，故只需证明取值于 $\Omega_0$ 的全纯函数族 $\mathcal G$ 正规。

    **第二步**：在 $\Omega_0$ 上取定理 3.1 的度量 $\mu$，并令 $\nu=\sqrt\beta\,\mu$，则 $K(\cdot,\nu)\le-1$。对 $g\in\mathcal G$ 与任一满足 $\overline{B(z_0,\alpha)}\subset\Omega$ 的圆盘 $B(z_0,\alpha)$，由定理 2.1 得

    $$g^*\nu(z)\le\frac{2\alpha}{\alpha^2-|z-z_0|^2}\qquad(z\in B(z_0,\alpha)).$$

    **第三步**：在 $\Omega_0$ 上比较 $\sigma$ 与 $\nu$：当 $w\to0,1,\infty$ 时 $\sigma(w)/\nu(w)\to0$，且 $\sigma/\nu$ 连续延拓到 $\mathbb C_\infty$ 并在 $0,1,\infty$ 取值 $0$，故存在常数 $M>0$ 使 $\sigma\le M\nu$。于是

    $$g^*\sigma(z)=\sigma(g(z))|g'(z)|\le M\nu(g(z))|g'(z)|=Mg^*\nu(z),$$

    它在 $\Omega$ 的每个紧集上一致有界：用有限个圆盘 $B(z_0,\alpha/2)$ 覆盖紧集，在每个圆盘上 $g^*\nu\le 8/(3\alpha)$，故 $g^*\sigma\le 8M/(3\alpha)$ 与 $g$ 无关。由定理 4.1，$\mathcal G$ 正规，从而 $\mathcal F$ 正规。

    **结论**：定理成立。$\square$

!!! abstract "定理 4.3（Picard 大定理）"
    设 $f$ 在去心圆盘 $B'(0,r)=\{z:0<|z|<r\}$ 上全纯，且 $0$ 是 $f$ 的本性奇点。则 $f$ 在 $0$ 的每个邻域中取 $\mathbb C$ 中每个值无穷多次，至多有一个例外值。

??? note "证明"
    **要证**：若 $f$ 在 $0$ 的某邻域中遗漏两个不同值，则 $0$ 不是本性奇点；并说明至多有一个值不取无穷多次。

    **已知**：定理 4.2；正规族定义与球面收敛；最大模原理；原点处可去奇点与极点的刻画。

    **第一步**：反设 $f$ 在 $B'(0,r)$ 中不取两个不同值 $a,b\in\mathbb C$。令 $h(z)=\dfrac{f(rz)-a}{b-a}$，则 $h$ 在 $B'(0,1)$ 上全纯且不取 $0,1$。令 $f_n(z)=h(z/n)$，则 $\{f_n\}$ 是 $B'(0,1)$ 上的全纯函数族，都不取 $0,1$，由定理 4.2 为正规族。取子列 $f_{n_k}$ 按球面距离在 $B'(0,1)$ 的紧集上一致收敛于亚纯函数 $g$（允许 $g\equiv\infty$）。

    **第二步**：若 $g\not\equiv\infty$，取 $\delta\in(0,1)$ 使圆 $|z|=\delta$ 不含 $g$ 的极点。在 $|z|=\delta$ 上 $g$ 无极点，故由球面收敛得 $f_{n_k}$ 按欧氏距离一致有界，设 $|f_{n_k}|\le M$；于是 $h$ 在圆 $|w|=\delta/n_k$ 上满足 $|h|\le M$。又 $h$ 在 $B'(0,1)$ 上全纯，在圆 $|w|=\delta$ 上有界，由最大模原理，$h$ 在圆环 $\delta/n_k<|w|<\delta$ 上有界，且界不依赖于 $k$。令 $n_k\to\infty$，得到 $h$ 在 $B'(0,\delta)$ 上有界，故 $0$ 是 $h$ 的可去奇点。

    **第三步**：若 $g\equiv\infty$，则在 $|z|=\delta$ 上 $f_{n_k}\to\infty$ 一致成立，从而 $1/f_{n_k}\to0$ 一致成立。因 $h$ 不取 $0$，$1/h$ 在 $B'(0,1)$ 上全纯；由最大模原理，$1/h$ 在圆环 $\delta/n_k<|w|<\delta$ 上一致有界。令 $n_k\to\infty$ 得 $1/h$ 在 $B'(0,\delta)$ 上有界，故在 $0$ 处可全纯延拓；再用最大模原理与 $|w|=\delta/n_k$ 上 $1/h\to0$，延拓值为 $0$，于是 $h$ 在 $0$ 处有极点。

    **第四步**：若有两个不同值 $a,b\in\mathbb C$ 各自在 $0$ 的某个邻域中只被取有限多次，则缩小邻域可把这两个有限点列都避开，使 $a,b$ 同时被遗漏，与上面的结论矛盾。故至多有一个值不是在每个邻域中都取到无穷多次。

    **结论**：Picard 大定理成立。$\square$

## 5. Schottky、Bloch 与 Landau 定理

负曲率度量与正规族方法还给出“遗漏两个值”的定量与几何结论。以下只陈述，不证明。

- **Schottky 定理**：设 $f(z)=\sum_{n=0}^{\infty}a_nz^n$ 在 $B(0,r)$ 内全纯且不取 $0,1$。则对每个 $0<\theta<1$，存在只依赖于 $a_0$ 与 $\theta$ 的常数 $M(a_0,\theta)$，使 $|f(z)|\le M(a_0,\theta)$ 对 $|z|\le\theta r$ 成立。
- **Bloch 定理**：若 $f$ 在单位圆盘 $\mathbb D$ 上全纯且 $|f'(0)|=1$，则 $f(\mathbb D)$ 包含半径不小于绝对常数 $B_0>0$ 的圆盘。
- **Landau 定理**：若 $f(z)=a_0+a_1z+\cdots$（$a_1\ne0$）在 $B(0,r)$ 上全纯且不取 $0,1$，则 $r\le R(a_0,a_1)$，其中 $R(a_0,a_1)$ 只依赖于 $a_0,a_1$。

## 例题

!!! example "例 6.1"
    设 $f$ 在 $a$ 处有 $m$ 阶极点。利用 Laurent 展开证明定理 4.1（Marty 判别法）中的球面导数 $\dfrac{2|f'(z)|}{1+|f(z)|^2}$ 在 $z\to a$ 时趋于 $0$。

??? note "解答"
    由 Laurent 展开，$f(z)=c_{-m}(z-a)^{-m}+\cdots$（$c_{-m}\ne0$），故 $|f(z)|\sim|c_{-m}||z-a|^{-m}$、$f'(z)=-mc_{-m}(z-a)^{-m-1}+\cdots$。于是当 $z\to a$ 时，

    $$\frac{2|f'(z)|}{1+|f(z)|^2}\sim\frac{2m|c_{-m}||z-a|^{-m-1}}{|c_{-m}|^2|z-a|^{-2m}}=\frac{2m}{|c_{-m}|}|z-a|^{m-1}\to0.$$

!!! example "例 6.2"
    验证 Picard 大定理（定理 4.3）对 $f(z)=\mathrm e^{1/z}$ 在 $z=0$ 处成立。

??? note "解答"
    $z=0$ 是 $\mathrm e^{1/z}$ 的本性奇点。对任意 $w\ne0$，方程 $\mathrm e^{1/z}=w$ 等价于 $1/z=\log w+2\pi\mathrm i k$（$k\in\mathbb Z$），故

    $$z_k=\frac{1}{\log w+2\pi\mathrm i k}\to0\qquad(k\to\pm\infty),$$

    所以每个 $w\ne0$ 都在 $0$ 的任意邻域内被取无穷多次；值 $0$ 永远取不到，正是唯一的例外值。

## 习题

1. 利用 Ahlfors–Schwarz 引理（定理 2.1），取 $\alpha=1$、$\beta=1$、$\rho=\lambda$，证明 Schwarz–Pick 不等式：若 $f:\mathbb D\to\mathbb D$ 全纯，则

    $$\frac{|f'(z)|}{1-|f(z)|^2}\le\frac{1}{1-|z|^2}\qquad(z\in\mathbb D).$$

2. 证明函数族 $\{\mathrm e^{nz}:n=1,2,\dots\}$ 在 $\mathbb D$ 上不是正规族。

??? note "习题答案"
    **1.** 由定理 2.1，$f^*\lambda(z)=\lambda(f(z))|f'(z)|\le\lambda(z)$，即

    $$\frac{2|f'(z)|}{1-|f(z)|^2}\le\frac{2}{1-|z|^2},$$

    约去 $2$ 即得 Schwarz–Pick 不等式。

    **2.** 取紧集 $E=\{0\}$。对 $f_n(z)=\mathrm e^{nz}$，球面导数为

    $$\frac{2|f_n'(0)|}{1+|f_n(0)|^2}=\frac{2n}{1+1}=n,$$

    它随 $n\to\infty$ 无界。由定理 4.1（Marty 判别法），$\{f_n\}$ 在 $\mathbb D$ 上不是正规族。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[Riemann 映射定理与单值化](riemann-mapping.md)
- 后续：[多复变函数浅引](several-complex-variables.md)、[调和函数与多复变](harmonic.md)
- 相关：[全纯开拓与整函数构造](continuation.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)、[共形映射与 Riemann 映射定理](conformal.md)
- 返回：[复变函数目录](index.md)
