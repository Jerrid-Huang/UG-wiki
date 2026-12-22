# Picard 定理与微分几何方法

非常数的整函数能取多少个值？全纯函数在孤立本性奇点附近的值分布有多丰富？Picard 的两个定理分别回答：非常数整函数至多遗漏一个值，本性奇点附近至多遗漏一个值。本页用微分几何方法处理这两个定理：在域上构造负曲率度量，借助 Ahlfors–Schwarz 引理把值分布问题化为度量比较，再用正规族与球面度量证明 Picard 大定理，并陈述 Schottky、Bloch 与 Landau 定理。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md) 与 [Riemann 映射定理与单值化](riemann-mapping.md)（正规族与 Montel 定理）。后续：[多复变函数浅引](several-complex-variables.md) 讨论高维情形，[调和函数与多复变](harmonic.md) 给出调和函数的边值观点。相关：[全纯开拓与整函数构造](continuation.md) 中的因子分解可继续研究整函数的值分布。

## 1. 度量、曲率与三个模型域

把 $\rho(z)|dz|$ 看作平面上的长度元素，就能用微分几何的语言描述全纯映射的伸缩性。曲率衡量度量弯曲的程度，而全纯映射拉回度量时曲率保持不变；这一点使 Schwarz 引理推广为曲率形式的 Ahlfors–Schwarz 引理。

!!! abstract "定义 1.1（度量与曲率）"
    设 $\Omega\subset\mathbb C$ 为域，$\rho\in C^2(\Omega)$ 且 $\rho>0$。称

    $$ds^2=\rho(z)^2|dz|^2$$

    为 $\Omega$ 上的度量，两点间距离为 $d(z_1,z_2)=\inf_\gamma\int_\gamma\rho(z)|dz|$，其中 $\gamma$ 取遍连接两点的曲线。定义曲率

    $$K(z,\rho)=-\frac{\Delta\log\rho(z)}{\rho(z)^2},\qquad \Delta=4\frac{\partial^2}{\partial z\partial\bar z}=\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}.$$

    这里的 $K$ 与微分几何中该度量的 Gauss 曲率一致。

!!! abstract "定理 1.1（三个模型度量）"
    在 $\mathbb C$、单位圆盘 $D=\{|z|<1\}$ 与 $\mathbb C^*$ 上分别取

    $$\rho_E(z)=1,\qquad \lambda(z)=\frac{2}{1-|z|^2},\qquad \sigma(z)=\frac{2}{1+|z|^2}.$$

    则相应的曲率为 $K(\cdot,\rho_E)=0$、$K(\cdot,\lambda)=-1$、$K(\cdot,\sigma)=+1$，分别称为抛物、双曲与球（椭圆）度量。

??? note "证明"
    **要证**：三个度量的曲率分别为 $0,-1,+1$。

    **已知**：$\Delta\log(1-|z|^2)=-4/(1-|z|^2)^2$，$\Delta\log(1+|z|^2)=4/(1+|z|^2)^2$，$\Delta\log1=0$。

    **第一步**：$\rho_E=1$，故 $\Delta\log\rho_E=0$，$K(z,\rho_E)=0$。

    **第二步**：$\log\lambda=\log2-\log(1-|z|^2)$，故 $\Delta\log\lambda=4/(1-|z|^2)^2$，而 $\lambda^2=4/(1-|z|^2)^2$，于是 $K(z,\lambda)=-1$。

    **第三步**：$\log\sigma=\log2-\log(1+|z|^2)$，故 $\Delta\log\sigma=-4/(1+|z|^2)^2$，而 $\sigma^2=4/(1+|z|^2)^2$，于是 $K(z,\sigma)=+1$。

    **结论**：三个度量的曲率分别为 $0,-1,+1$。$\square$

!!! abstract "定理 1.2（曲率在共形拉回下不变）"
    设 $f:\Omega_1\to\Omega_2$ 全纯且 $f'\ne0$，$\rho$ 为 $\Omega_2$ 上的度量。令 $f^*\rho(z)=\rho(f(z))|f'(z)|$，则 $f^*\rho$ 是 $\Omega_1$ 上的度量，且

    $$K(z,f^*\rho)=K(f(z),\rho).$$

??? note "证明"
    **要证**：$K(z,f^*\rho)=K(f(z),\rho)$。

    **已知**：$f'\ne0$，$\log|f'|$ 局部是调和函数的实部，故 $\Delta\log|f'|=0$；链式法则。

    **第一步**：设 $w=f(z)$，记 $\Delta_w$ 为 $w$ 平面上的 Laplace 算子。由链式法则，

    $$\Delta_z\log(\rho\circ f)=|f'(z)|^2(\Delta_w\log\rho)(f(z)).$$

    **第二步**：因 $\Delta_z\log|f'(z)|=0$，

    $$\Delta_z\log(f^*\rho)=\Delta_z\log(\rho\circ f)=|f'(z)|^2(\Delta_w\log\rho)(f(z)).$$

    **第三步**：又 $(f^*\rho)^2=|f'|^2(\rho\circ f)^2$，故

    $$K(z,f^*\rho)=-\frac{|f'|^2(\Delta_w\log\rho)\circ f}{|f'|^2(\rho\circ f)^2}=K(f(z),\rho).$$

    **结论**：曲率在共形拉回下不变。$\square$

## 2. Ahlfors–Schwarz 引理与推广的 Liouville 定理

经典的 Schwarz 引理断言把圆盘映入自身的全纯映射在 $0$ 处导数的模不超过 $1$；Schwarz–Pick 引理把它改写为双曲距离不增加。Ahlfors 将其推广到任意具有负曲率上界的度量：映射后的长度不超过定义域上 Poincaré 度量的长度。

!!! abstract "定理 2.1（Ahlfors–Schwarz 引理）"
    设 $0<\alpha<\infty$，$f:D(0,\alpha)\to U$ 全纯，$U$ 上度量 $\rho$ 满足 $K(w,\rho)\le-B<0$（$w\in U$），其中 $B>0$。则对一切 $z\in D(0,\alpha)$，

    $$f^*\rho(z)\le\frac{2\alpha}{\sqrt B\,(\alpha^2-|z|^2)},\qquad f^*\rho(z)=\rho(f(z))|f'(z)|.$$

??? note "证明"
    **要证**：不等式 $f^*\rho(z)\le2\alpha/(\sqrt B(\alpha^2-|z|^2))$ 在 $D(0,\alpha)$ 上成立。

    **已知**：$K(\cdot,\rho)\le-B$；对 $0<r<\alpha$，度量 $\mu_r(z)=\dfrac{2r}{\sqrt B(r^2-|z|^2)}$ 在 $D(0,r)$ 上的曲率为 $-B$（它是曲率为 $-1$ 的 Poincaré 度量乘以 $1/\sqrt B$）；定理 1.2（曲率在拉回下不变）。

    **第一步**：固定 $0<r<\alpha$。因 $f(\overline{D(0,r)})$ 是 $U$ 中的紧集，$f^*\rho$ 在 $\overline{D(0,r)}$ 上有界；而当 $|z|\to r$ 时 $\mu_r(z)\to\infty$。令 $v=f^*\rho/\mu_r$，则 $v$ 在 $\overline{D(0,r)}$ 上连续、非负、在边界上趋于 $0$，故在某个 $\tau\in D(0,r)$ 处取得最大值。若最大值为 $0$ 则结论已成立；否则 $f^*\rho(\tau)>0$，且最大值点处 $\Delta\log v(\tau)\le0$。

    **第二步**：由定理 1.2，$K(\tau,f^*\rho)=K(f(\tau),\rho)\le-B$。于是

    $$\Delta\log v(\tau)=\Delta\log(f^*\rho)(\tau)-\Delta\log\mu_r(\tau)= -K(\tau,f^*\rho)(f^*\rho(\tau))^2-B\mu_r(\tau)^2\ge B\big[(f^*\rho(\tau))^2-\mu_r(\tau)^2\big].$$

    左端非正，故 $f^*\rho(\tau)\le\mu_r(\tau)$，即 $v\le1$ 于 $D(0,r)$。

    **第三步**：因此对 $|z|<r$ 有 $f^*\rho(z)\le2r/(\sqrt B(r^2-|z|^2))$。令 $r\to\alpha$，即得所述不等式。

    **结论**：Ahlfors–Schwarz 引理成立。$\square$

!!! abstract "定理 2.2（推广的 Liouville 定理）"
    设整函数 $f:\mathbb C\to U$，且 $U$ 上存在度量 $\rho$ 与常数 $B>0$，使 $K(w,\rho)\le-B$ 对一切 $w\in U$ 成立。则 $f$ 为常数。

??? note "证明"
    **要证**：$f$ 为常数。

    **已知**：定理 2.1；$\rho>0$。

    **第一步**：任取 $\alpha>0$。$f$ 把 $D(0,\alpha)$ 映入 $U$，由定理 2.1，对 $|z|<\alpha$ 有

    $$f^*\rho(z)\le\frac{2\alpha}{\sqrt B(\alpha^2-|z|^2)}.$$

    固定 $z\in\mathbb C$，令 $\alpha\to\infty$，右端趋于 $0$，故 $f^*\rho(z)=0$。

    **第二步**：$f^*\rho(z)=\rho(f(z))|f'(z)|$，而 $\rho>0$，故 $f'(z)=0$ 对一切 $z$ 成立，$f$ 为常数。

    **结论**：定理成立。$\square$

特别地，取 $U=D$、$\rho=\lambda$（$B=1$），得到通常的 Liouville 定理：有界整函数必为常数；把 $f$ 乘以适当常数即可把有界整函数映入 $D$。

## 3. $\mathbb C\setminus\{0,1\}$ 上的双曲度量与 Picard 小定理

为证明整函数至多遗漏一个值，只需证明：若整函数取不到两个不同的值，则该函数为常数。平移、伸缩后可设遗漏值为 $0$ 与 $1$；于是需要在 $\mathbb C\setminus\{0,1\}$ 上构造曲率有负上界的度量。

!!! abstract "定理 3.1（$\mathbb C\setminus\{0,1\}$ 上的负曲率度量）"
    在 $\Omega_0=\mathbb C\setminus\{0,1\}$ 上令

    $$\mu(z)=|z|^{-5/6}|z-1|^{-5/6}\bigl(1+|z|^{1/3}\bigr)^{1/2}\bigl(1+|z-1|^{1/3}\bigr)^{1/2}.$$

    则存在常数 $B>0$，使 $K(z,\mu)\le-B$ 对一切 $z\in\Omega_0$ 成立。

??? note "证明"
    **要证**：存在 $B>0$，使 $K(z,\mu)\le-B$ 在 $\Omega_0$ 上成立。

    **已知**：直接求导得（记 $r=|z|$，$s=|z-1|$）

    $$\Delta\log\mu=\frac{1}{18}\left[\frac{r^{-5/3}}{(1+r^{1/3})^2}+\frac{s^{-5/3}}{(1+s^{1/3})^2}\right].$$

    **第一步**：由 $K=-\Delta\log\mu/\mu^2$ 及 $\mu^2=r^{-5/3}s^{-5/3}(1+r^{1/3})(1+s^{1/3})$ 得

    $$K(z,\mu)=-\frac{1}{18}\left[\frac{s^{5/3}}{(1+r^{1/3})^3(1+s^{1/3})}+\frac{r^{5/3}}{(1+r^{1/3})(1+s^{1/3})^3}\right]<0.$$

    **第二步**：计算三个边界处的极限。当 $z\to0$ 时 $r\to0$、$s\to1$，方括号中第一项趋于 $1/2$、第二项趋于 $0$，故 $K(z,\mu)\to-1/36$；同理 $z\to1$ 时 $K(z,\mu)\to-1/36$。当 $z\to\infty$ 时 $r,s\to\infty$ 且 $r/s\to1$，方括号两项均趋于 $+\infty$，故 $K(z,\mu)\to-\infty$。

    **第三步**：$K(z,\mu)$ 在 $\Omega_0$ 上连续且处处为负。由第二步，在 $0$、$1$、$\infty$ 的充分小邻域内 $K$ 有一个公共的负上界；在其余紧集上 $K$ 连续，最大值仍是负数。故存在 $B>0$ 使 $K\le-B$。

    **结论**：度量 $\mu$ 的曲率有严格负上界。$\square$

!!! abstract "定理 3.2（Picard 小定理）"
    若整函数 $f$ 不取两个不同的复值 $a\ne b$，则 $f$ 为常数。等价地，非常数整函数取遍 $\mathbb C$ 中的一切值，至多遗漏一个值。

??? note "证明"
    **要证**：若 $f$ 遗漏两个不同值，则 $f$ 为常数。

    **已知**：定理 3.1 给出 $\Omega_0=\mathbb C\setminus\{0,1\}$ 上曲率有上界 $-B<0$ 的度量 $\mu$；定理 2.2（推广的 Liouville 定理）。

    **第一步**：设 $f$ 遗漏 $a,b$（$a\ne b$）。令 $g(z)=\dfrac{f(z)-a}{b-a}$，则 $g$ 为整函数且 $g(\mathbb C)\subset\mathbb C\setminus\{0,1\}$。

    **第二步**：把定理 2.2 用于 $U=\Omega_0$ 与度量 $\mu$，得 $g$ 为常数，从而 $f=(b-a)g+a$ 也为常数。

    **结论**：非常数整函数至多遗漏一个值。$\square$

例如 $e^z$ 遗漏 $0$，$e^z+1$ 遗漏 $1$，而 $\cosh z$ 与 $\sinh z$ 取遍所有复值。

## 4. 正规族、Marty 判别法与 Picard 大定理

对孤立本性奇点，需要研究函数在去心圆盘上的值分布。把亚纯函数看作映入 Riemann 球面的映射，用球面距离代替欧氏距离，就能把正规族概念推广到亚纯函数族；Marty 判别法用球面导数刻画正规性，而两值省略的族是正规族，这正是不取两个值时 Picard 大定理的核心。

!!! abstract "定义 4.1（球面距离与亚纯正规族）"
    在 $\mathbb C^*=\mathbb C\cup\{\infty\}$ 上取球面度量 $\sigma(w)=\dfrac{2}{1+|w|^2}$，相应距离为

    $$d(z,w)=2\arctan\left|\frac{z-w}{1+\bar w z}\right|\qquad(z,w\in\mathbb C),$$

    含 $\infty$ 时取极限。设 $\mathcal F$ 是域 $\Omega$ 上的亚纯函数族。若 $\mathcal F$ 中任一序列都有子列在 $\Omega$ 的任意紧集上按球面距离一致收敛到 $\Omega$ 上的亚纯函数（极限可取恒为 $\infty$），则称 $\mathcal F$ 为**正规族**。

!!! abstract "定理 4.1（Marty 判别法）"
    域 $\Omega$ 上的亚纯函数族 $\mathcal F$ 为正规族，当且仅当对每个紧集 $K\subset\Omega$，存在常数 $M_K$，使

    $$\frac{2|f'(z)|}{1+|f(z)|^2}\le M_K\qquad(z\in K,\ f\in\mathcal F).$$

??? note "证明"
    **要证**：$\mathcal F$ 正规当且仅当球面导数 $f^*\sigma=2|f'|/(1+|f|^2)$ 在紧集上一致有界。

    **已知**：球面度量 $\sigma$；Arzelà–Ascoli 定理（见 [Riemann 映射定理与单值化](riemann-mapping.md)）；单变量 Weierstrass 定理。

    **第一步（必要性）**：假设 $\mathcal F$ 正规但球面导数在某个紧集 $E$ 上不一致有界。取子列 $f_n$ 使 $\max_E f_n^*\sigma$ 无界，再由正规性取子列在球面距离下内闭一致收敛于亚纯函数 $g$。$E$ 上每点有闭圆盘，在其中 $g$ 或 $1/g$ 全纯；由 Weierstrass 定理，在更小的圆盘上 $f_n^*\sigma$ 或 $(1/f_n)^*\sigma$ 一致收敛于连续函数，因而有界；注意 $(1/f_n)^*\sigma=f_n^*\sigma$。用有限覆盖得到 $f_n^*\sigma$ 在 $E$ 上有界，矛盾。

    **第二步（充分性）**：若 $f^*\sigma\le M_K$ 于紧集 $K$ 上，则对连接 $z_1,z_2\in K$ 的曲线 $\gamma$，

    $$d(f(z_1),f(z_2))\le\int_\gamma f^*\sigma\,|dz|\le M_K\cdot\operatorname{length}(\gamma),$$

    故 $\mathcal F$ 在 $K$ 上按球面距离等度连续；结合球面的紧性，由 Arzelà–Ascoli 定理及对角线法，任一序列有子列内闭一致收敛（球面距离）到亚纯函数，故 $\mathcal F$ 正规。

    **结论**：Marty 判别法成立。$\square$

!!! abstract "定理 4.2（Montel 两值省略定理）"
    设 $\mathcal F$ 是域 $\Omega$ 上的亚纯函数族。若存在三个不同的点 $P,Q,R\in\mathbb C^*$，使每个 $f\in\mathcal F$ 都不取 $P,Q,R$，则 $\mathcal F$ 为正规族。特别地，在 $\mathbb C$ 上取值且同时不取两个固定复数的全纯函数族是正规族。

??? note "证明"
    **要证**：不取三个不同点的亚纯函数族是正规族。

    **已知**：定理 3.1 的度量 $\mu$；定理 2.1；定理 4.1（Marty）；球面度量 $\sigma$。

    **第一步**：作分式线性变换把 $P,Q,R$ 分别送到 $0,1,\infty$。它把族中每个函数变为不取 $0,1,\infty$ 的函数，因而是全纯且不取 $0,1$ 的函数。分式线性变换是 $\mathbb C^*$ 的同胚，保持内闭一致收敛性，故只需证明取值于 $\mathbb C\setminus\{0,1\}$ 的全纯函数全纯族 $\mathcal G$ 正规。

    **第二步**：在 $\Omega_0=\mathbb C\setminus\{0,1\}$ 上取定理 3.1 的度量 $\mu$，并令 $\nu=\sqrt B\,\mu$，则 $K(\cdot,\nu)\le-1$。对 $g\in\mathcal G$ 与任一圆盘 $D(z_0,\alpha)\Subset\Omega$，由定理 2.1 得

    $$g^*\nu(z)\le\frac{2\alpha}{\alpha^2-|z-z_0|^2}\qquad(z\in D(z_0,\alpha)).$$

    **第三步**：在 $\Omega_0$ 上比较 $\sigma$ 与 $\nu$：当 $w\to0,1,\infty$ 时 $\sigma(w)/\nu(w)\to0$，且在 $\Omega_0$ 上连续，故存在常数 $M>0$ 使 $\sigma\le M\nu$。于是

    $$g^*\sigma(z)=\sigma(g(z))|g'(z)|\le M\nu(g(z))|g'(z)|=Mg^*\nu(z),$$

    它在 $\Omega$ 的每个紧集上一致有界（用有限个 $D(z_0,\alpha)$ 覆盖）。由 Marty 判别法，$\mathcal G$ 正规，从而 $\mathcal F$ 正规。

    **结论**：定理成立。$\square$

!!! abstract "定理 4.3（Picard 大定理）"
    设 $f$ 在去心圆盘 $D'(0,r)$ 上全纯，且 $0$ 是 $f$ 的本性奇点。则 $f$ 在 $0$ 的每个邻域中取 $\mathbb C$ 中每个值无穷多次，至多有一个例外值。

??? note "证明"
    **要证**：若 $f$ 在 $0$ 的某邻域中遗漏两个不同值，则 $0$ 不是本性奇点；并说明至多一个值不取无穷多次。

    **已知**：定理 4.2；正规族定义与球面收敛；最大模原理；原点处可去奇点与极点的刻画。

    **第一步**：反设 $f$ 在 $D'(0,r)$ 中不取两个不同值 $a,b$。经平移、伸缩可设 $a=0,b=1$，再缩放半径可设在 $D'(0,1)$ 上全纯且不取 $0,1$。令 $f_n(z)=f(z/n)$，则 $\{f_n\}$ 是 $D'(0,1)$ 上的全纯函数族，都不取 $0,1$，由定理 4.2 为正规族。取子列 $f_{n_k}$ 按球面距离在 $D'(0,1)$ 的紧集上一致收敛于亚纯函数 $g$（允许 $g\equiv\infty$）。

    **第二步**：若 $g\not\equiv\infty$，取 $\rho\in(0,1)$ 使圆 $|z|=\rho$ 不含 $g$ 的极点。在 $|z|=\rho$ 上 $f_{n_k}$ 按欧氏距离一致有界，设 $|f_{n_k}|\le M$；于是 $f$ 在圆 $|w|=\rho/n_k$ 上满足 $|f|\le M$。又 $f$ 在 $D'(0,1)$ 上全纯，在圆 $|w|=\rho$ 上有界；由最大模原理，$f$ 在圆环 $\rho/n_k<|w|<\rho$ 上有界，且界不依赖于 $k$。令 $n_k\to\infty$，得到 $f$ 在 $D'(0,\rho)$ 上有界，故 $0$ 是 $f$ 的可去奇点。

    **第三步**：若 $g\equiv\infty$，则在 $|z|=\rho$ 上 $f_{n_k}\to\infty$ 一致成立，从而 $1/f_{n_k}\to0$ 一致成立。同样由最大模原理，$1/f$ 在 $D'(0,\rho)$ 上有界且在边界圆上趋于 $0$，于是 $1/f$ 在 $0$ 处可全纯延拓且取值为 $0$，故 $f$ 在 $0$ 处有极点。两种情形都与 $0$ 是本性奇点矛盾，因此 $f$ 在一个邻域中至多遗漏一个值。

    **第四步**：若有两个不同值 $a,b$ 各自在 $0$ 的某个邻域中只被取有限多次，则缩小邻域可把这两个有限点列都避开，使 $a,b$ 同时被遗漏，与上面的结论矛盾。故至多有一个值不是在每个邻域中都取到无穷多次。

    **结论**：Picard 大定理成立。$\square$

## 5. Schottky、Bloch 与 Landau 定理

负曲率度量与正规族方法不只给出 Picard 定理，还对“遗漏两个值”的函数给出定量估计。下面的 Schottky 定理正是 Picard 小定理的定量形式；Bloch 与 Landau 定理则是其几何与单叶性方面的推论。

!!! abstract "定理 5.1（Schottky 定理）"
    设 $f(z)=\sum_{n=0}^{\infty}a_nz^n$ 在 $D(0,r)$ 内全纯且不取 $0,1$。则对每个 $0<\theta<1$，存在只依赖于 $a_0$ 与 $\theta$ 的常数 $M(a_0,\theta)$，使

    $$|f(z)|\le M(a_0,\theta)\qquad(|z|\le\theta r).$$

!!! abstract "定理 5.2（Bloch 定理）"
    若 $f$ 在单位圆盘 $D$ 上全纯且 $|f'(0)|=1$，则 $f(D)$ 包含一个半径不小于绝对常数 $B_0>0$ 的圆盘。

!!! abstract "定理 5.3（Landau 定理）"
    若 $f(z)=a_0+a_1z+\cdots$（$a_1\ne0$）在 $D(0,r)$ 上全纯且不取 $0,1$，则 $r\le R(a_0,a_1)$，其中 $R(a_0,a_1)$ 是只依赖于 $a_0,a_1$ 的常数。

这三个定理的证明可由本页的负曲率度量与正规族方法得到：在函数不取 $0,1$ 时，$f^*\mu$ 的内闭一致有界性给出 Schottky 型的界；对 $f'(0)$ 归一化并应用 Schwarz 引理型估计可推出 Bloch 定理；Bloch 定理再推出 Landau 定理。

## 例题

!!! example "例 6.1"
    验证 $\mathbb C$ 上的欧氏度量 $\rho_E=1$ 与 $\mathbb C^*$ 上的球面度量 $\sigma$ 的曲率分别为 $0$ 与 $+1$，并写出 $\mathbb C^*$ 中两点 $z,w$ 的球面距离。

??? note "解答"
    $\Delta\log1=0$，故 $K(z,\rho_E)=0$。对 $\sigma=2/(1+|z|^2)$，有 $\Delta\log\sigma=-4/(1+|z|^2)^2$，而 $\sigma^2=4/(1+|z|^2)^2$，故 $K=+1$。由球极投影，球面距离为

    $$d(z,w)=2\arctan\left|\frac{z-w}{1+\bar w z}\right|.$$

!!! example "例 6.2"
    求整函数 $e^z$、$e^z+1$ 的例外值，并说明 $\cosh z$ 与 $\sinh z$ 取遍所有复数值。

??? note "解答"
    由 Picard 小定理，非常数整函数至多有一个例外值。$e^z\ne0$ 对所有 $z$ 成立，所以 $0$ 是 $e^z$ 的唯一例外值；$e^z+1\ne1$，所以 $1$ 是 $e^z+1$ 的唯一例外值。对任意 $w\in\mathbb C$，方程 $\cosh z=w$ 等价于 $(e^z)^2-2we^z+1=0$，其解 $e^z=w\pm\sqrt{w^2-1}$ 满足乘积为 $1$，故不为 $0$；取对数即得 $z$。$\sinh z=w$ 等价于 $(e^z)^2-2we^z-1=0$，同样有非零解，故 $\cosh z$ 与 $\sinh z$ 都取遍所有复值。

!!! example "例 6.3"
    验证 Picard 大定理对 $f(z)=e^{1/z}$ 在 $z=0$ 处成立。

??? note "解答"
    $z=0$ 是 $e^{1/z}$ 的本性奇点。对任意 $w\ne0$，方程 $e^{1/z}=w$ 等价于 $1/z=\log w+2\pi i k$（$k\in\mathbb Z$），故

    $$z_k=\frac{1}{\log w+2\pi i k}\to0\qquad(k\to\pm\infty),$$

    所以每个 $w\ne0$ 都在 $0$ 的任意邻域内被取无穷多次；值 $0$ 永远取不到，正是唯一的例外值。

## 习题

1. 证明：$\cosh z$ 与 $\sinh z$ 能取所有的复数值。
2. 利用 Ahlfors–Schwarz 引理（定理 2.1），取 $\alpha=1$、$B=1$、$\rho=\lambda$，证明 Schwarz–Pick 不等式：若 $f:D\to D$ 全纯，则

    $$\frac{|f'(z)|}{1-|f(z)|^2}\le\frac{1}{1-|z|^2}\qquad(z\in D).$$

3. 用推广的 Liouville 定理证明 Picard 小定理：若整函数 $f$ 只取 $\mathbb C\setminus\{0,1\}$ 中的值，则 $f$ 为常数。

??? note "习题答案"
    **1.** 对任意 $w\in\mathbb C$，$\cosh z=w$ 等价于 $(e^z)^2-2we^z+1=0$，其根为 $w\pm\sqrt{w^2-1}$，两根乘积为 $1$，故均不为 $0$；取对数即可得 $z$。$\sinh z=w$ 等价于 $(e^z)^2-2we^z-1=0$，两根乘积为 $-1$，同样均不为 $0$，故也有解。

    **2.** 由定理 2.1，$f^*\lambda(z)=\lambda(f(z))|f'(z)|\le\lambda(z)$，即

    $$\frac{2|f'(z)|}{1-|f(z)|^2}\le\frac{2}{1-|z|^2},$$

    约去 $2$ 即得 Schwarz–Pick 不等式。

    **3.** 由定理 3.1，$\mathbb C\setminus\{0,1\}$ 上存在曲率有严格负上界的度量 $\mu$。$f$ 把 $\mathbb C$ 映入 $\mathbb C\setminus\{0,1\}$，由定理 2.2 得 $f$ 为常数。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[Riemann 映射定理与单值化](riemann-mapping.md)
- 后续：[多复变函数浅引](several-complex-variables.md)、[调和函数与多复变](harmonic.md)
- 相关：[全纯开拓与整函数构造](continuation.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)、[共形映射与 Riemann 映射定理](conformal.md)
- 返回：[复变函数目录](index.md)
