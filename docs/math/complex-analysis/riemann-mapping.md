# Riemann 映射定理与单值化

单连通域在全纯等价的意义下如何分类？复平面、单位圆盘与扩充复平面为什么是三个基本模型？本页先建立双全纯语言与模型域的自同构群，再由正规族与 Montel 定理证明 Riemann 映射定理，随后讨论 Jordan 边界对应、Painlevé 连续开拓与 Schwarz 对称原理，最后引入 Riemann 曲面与单值化定理。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)，以及 Cauchy 估计与内闭一致收敛。后续：[Picard 定理与微分几何方法](picard-theorems.md) 用正规族与双曲度量讨论值分布，[多复变函数浅引](several-complex-variables.md) 说明高维中 Riemann 映射定理失效。

!!! info "页面分工"
    本页与[共形映射与 Riemann 映射定理](conformal.md)共享正规族、Montel 定理与 Riemann 映射定理。本页侧重三个模型域、单值化、Painlevé 连续开拓、Schwarz 对称原理与 Riemann 曲面；后者给出边界对应的完整证明与 Schwarz–Christoffel 公式。两页的 Montel 定理与 Riemann 映射定理为平行证明，可按需对照。

## 1. 双全纯等价与模型域的自同构群

记 $\mathbb D=\{z:|z|<1\}$ 为单位圆盘，$\mathbb C_\infty=\mathbb C\cup\{\infty\}$ 为扩充复平面（Riemann 球面）。全纯等价是两个域在复分析中“相同”的判据；下面先定义双全纯映射，再给出三个模型域的全纯自同构群。

!!! abstract "定义 1.1（双全纯映射与全纯等价）"
    设 $U,V\subset\mathbb C$ 为域。若 $f:U\to V$ 全纯、单射且满射，并且 $f^{-1}$ 全纯，则称 $f$ 为**双全纯映射**（biholomorphism），称 $U$ 与 $V$ **全纯等价**。全纯单射映射称为**单叶**（univalent）映射；由反函数定理，单叶全纯映射的逆自动全纯，故单叶满射就是双全纯映射。

!!! abstract "定理 1.1（三个模型域的自同构群）"
    三个模型域 $\mathbb D$、$\mathbb C$、$\mathbb C_\infty$ 的全纯自同构群分别为

    $$\operatorname{Aut}(\mathbb D)=\left\{z\mapsto \mathrm e^{\mathrm i\theta}\frac{z-a}{1-\bar a z}:a\in\mathbb D,\ \theta\in\mathbb R\right\},$$

    $$\operatorname{Aut}(\mathbb C)=\{z\mapsto az+b:a\in\mathbb C\setminus\{0\},\ b\in\mathbb C\},\qquad \operatorname{Aut}(\mathbb C_\infty)=\left\{z\mapsto\frac{az+b}{cz+d}:a,b,c,d\in\mathbb C,\ ad-bc\ne0\right\}.$$

??? note "证明"
    **要证**：三式给出的恰为 $\operatorname{Aut}(\mathbb D)$、$\operatorname{Aut}(\mathbb C)$、$\operatorname{Aut}(\mathbb C_\infty)$。

    **已知**：Schwarz 引理及等号成立条件（见 [Taylor 展开、辐角原理与最大模](taylor.md)）；$\operatorname{Aut}(\mathbb C)$ 与 $\operatorname{Aut}(\mathbb C_\infty)$ 的结论已在 [Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md) 中证明。

    **第一步**（圆盘上的自同构）：设 $f\in\operatorname{Aut}(\mathbb D)$ 且 $f(a)=0$，令 $T_a(z)=(z-a)/(1-\bar a z)$。则 $T_a\in\operatorname{Aut}(\mathbb D)$、$T_a(a)=0$，故 $g=f\circ T_a^{-1}$ 是 $\mathbb D$ 上固定 $0$ 的自同构。由 Schwarz 引理 $|g'(0)|\le1$；对 $g^{-1}$ 再用 Schwarz 引理得 $|g'(0)|\ge1$，故 $|g'(0)|=1$。

    **第二步**（等号情形）：Schwarz 引理的等号情形成立，故 $g(w)=\mathrm e^{\mathrm i\theta}w$，即 $f(z)=\mathrm e^{\mathrm i\theta}(z-a)/(1-\bar a z)$。反之，形如 $\mathrm e^{\mathrm i\theta}T_a$ 的映射显然是 $\mathbb D$ 的自同构。

    **第三步**（其余两个模型）：后两式正是 [Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md) 中定理 1.2 的结论。

    **结论**：三个自同构群如定理所述。$\square$

## 2. 正规族与 Montel 定理

要在函数族中取出保持全纯性的收敛子列，需要用紧性工具。正规族正是“任意序列都有内闭一致收敛子列”的函数族；Montel 定理把它化归为最容易验证的内闭一致有界性。

!!! abstract "定义 2.1（正规族）"
    设 $\mathcal F$ 是域 $U$ 上的全纯函数族。若 $\mathcal F$ 中任一序列都有子列在 $U$ 的任意紧集上一致收敛于 $U$ 上的全纯函数，则称 $\mathcal F$ 为 $U$ 上的**正规族**（normal family）。

!!! abstract "事实 2.1（Arzelà–Ascoli）"
    设 $K\subset\mathbb C$ 紧，$\{f_n\}$ 在 $K$ 上一致有界且等度连续。则 $\{f_n\}$ 有子列在 $K$ 上一致收敛。这里直接引用。

!!! abstract "定理 2.1（Montel 定理）"
    设 $\mathcal F$ 是域 $U$ 上的全纯函数族。则 $\mathcal F$ 是 $U$ 上的正规族当且仅当它在 $U$ 上内闭一致有界，即对任意紧集 $K\subset U$ 存在常数 $M_K$，使 $|f(z)|\le M_K$ 对一切 $f\in\mathcal F$、$z\in K$ 成立。

??? note "证明"
    **要证**：$\mathcal F$ 正规当且仅当它内闭一致有界。

    **已知**：事实 2.1；Cauchy 导数估计：若 $|f|\le M$ 于 $B(w,2r)$，则对 $z\in B(w,r)$ 有 $|f'(z)|\le M/r$。

    **第一步**（必要性）：若 $\mathcal F$ 正规但不内闭一致有界，则存在紧集 $K$ 与 $f_n\in\mathcal F$ 使 $\sup_K|f_n|>n$。取子列内闭一致收敛于全纯函数 $f$，则 $f$ 在 $K$ 上有界，充分大的子列项也应在 $K$ 上有界，矛盾。

    **第二步**（充分性）：任取紧集 $K$。对每点 $w\in K$ 取 $r_w>0$ 使 $\overline{B(w,2r_w)}\subset U$；由内闭一致有界，存在 $M_w$ 使 $|f|\le M_w$ 于 $\overline{B(w,2r_w)}$（对一切 $f\in\mathcal F$）。由 Cauchy 导数估计，在 $B(w,r_w)$ 上 $|f'|\le M_w/r_w$。取有限个 $B(w_j,r_j)$ 覆盖 $K$，令 $M=\max_j M_{w_j}/r_{w_j}$，则 $\mathcal F$ 在 $K$ 上一致有界且等度连续。

    **第三步**：对递增紧穷竭 $K_1\subset K_2\subset\cdots$ 用对角线法取子列，它在任意紧集上一致收敛；由 Weierstrass 一致收敛定理其极限全纯，故 $\mathcal F$ 正规。

    **结论**：$\mathcal F$ 正规当且仅当它内闭一致有界。$\square$

## 3. Riemann 映射定理

Montel 定理把“是否存在极值映射”转化为紧性论证。证明的思路是：先把域单叶地映入有界域，再在归一化映射中取 $|f'(z_0)|$ 最大者，最后用平方根技巧说明它的像不能遗漏圆盘中的点。

!!! abstract "定理 3.1（Riemann 映射定理）"
    设 $U\subsetneq\mathbb C$ 是单连通域，$\partial U$ 在 $\mathbb C_\infty$ 中至少含两点，$z_0\in U$。则存在唯一的单叶全纯函数 $f:U\to\mathbb D$，使 $f(U)=\mathbb D$、$f(z_0)=0$、$f'(z_0)>0$。

??? note "证明"
    **要证**：满足条件的双全纯映射 $f:U\to\mathbb D$ 存在且唯一。

    **已知**：定理 2.1（Montel）；Rouché 定理与 Schwarz 引理（见 [Taylor 展开、辐角原理与最大模](taylor.md)）；圆盘自同构群、Weierstrass 一致收敛定理与 Cauchy 估计；$U$ 单连通。

    **第一步**（化为有界域）：若 $U$ 无界，取有限点 $b\notin U$。因 $U$ 单连通且 $z-b$ 无零点，可取单值全纯分支 $g=\sqrt{z-b}$。若 $g(z_1)=g(z_2)$ 则 $z_1=z_2$；若 $g(z_1)=-g(z_2)$ 则平方得 $z_1=z_2$，从而 $g(z_1)=0$，矛盾。故 $g(U)$ 与 $-g(U)$ 不交。由开映射定理，取 $\delta>0$ 使 $B(g(z_0),\delta)\subset g(U)$，则 $B(-g(z_0),\delta)\subset\mathbb C\setminus g(U)$。令 $\pi(z)=1/(g(z)+g(z_0))$，则 $|\pi(z)|\le1/\delta$，且 $\pi$ 为 $U$ 到有界域的单叶全纯映射。因此在证明存在性时可设 $U$ 有界；一般情形把所得映射与 $\pi$ 复合，再乘一个模为 $1$ 的常数使导数在 $z_0$ 为正实数。

    **第二步**（极值存在）：设 $U\subset B(0,R)$。令

    $$\mathcal F=\{\sigma:\sigma\ \text{在 } U \text{ 上全纯},\ \sigma\ \text{单叶},\ \sigma(U)\subset\mathbb D,\ \sigma(z_0)=0\}.$$

    $\sigma_0(z)=(z-z_0)/(2R)$ 属于 $\mathcal F$，故 $\mathcal F$ 非空。取 $r>0$ 使 $B(z_0,r)\subset U$，由 Cauchy 估计 $|\sigma'(z_0)|\le1/r$，故 $0<M=\sup_{\sigma\in\mathcal F}|\sigma'(z_0)|<\infty$。取 $\sigma_j$ 使 $|\sigma_j'(z_0)|\to M$。由 Montel 定理取子列内闭一致收敛于全纯函数 $\sigma_*$，由 Weierstrass 一致收敛定理得 $|\sigma_*'(z_0)|=M$；对整个子列乘以同一模为 $1$ 的常数后可设 $\sigma_*'(z_0)=M$。若 $\sigma_*(z_1)=\sigma_*(z_2)$ 对某个 $z_1\ne z_2$ 成立，取小圆周 $C$ 围住 $z_2$ 而不含 $z_1$，使 $h=\sigma_*-\sigma_*(z_1)$ 在 $C$ 上无零点。由内闭一致收敛，$j$ 充分大时 $|\sigma_j-\sigma_*-\sigma_j(z_1)+\sigma_*(z_1)|<|h|$ 于 $C$，故由 Rouché 定理 $\sigma_j-\sigma_j(z_1)$ 在 $C$ 内有零点；但 $\sigma_j$ 单叶且 $z_1$ 不在 $C$ 内，矛盾。故 $\sigma_*$ 单叶。最大模原理又给出 $|\sigma_*|<1$，故 $\sigma_*\in\mathcal F$。

    **第三步**（满射性）：若 $\sigma_*(U)\ne\mathbb D$，取 $\beta\in\mathbb D\setminus\sigma_*(U)$。令 $\varphi_\beta(\zeta)=(\zeta-\beta)/(1-\bar\beta\zeta)$，则 $\varphi_\beta\circ\sigma_*$ 在单连通域 $U$ 上无零点，故有全纯平方根 $\mu$。令 $\tau=\mu(z_0)$，并令

    $$\nu(\zeta)=\frac{|\mu'(z_0)|}{\mu'(z_0)}\cdot\frac{\mu(\zeta)-\tau}{1-\bar\tau\mu(\zeta)}.$$

    由 $\mu^2=\varphi_\beta\circ\sigma_*$ 及 $\sigma_*$、$\varphi_\beta$ 的单叶性知 $\nu$ 单叶；又 $|\mu|^2=|\varphi_\beta\circ\sigma_*|<1$，故 $\nu(U)\subset\mathbb D$、$\nu(z_0)=0$，从而 $\nu\in\mathcal F$。由 $2\mu\mu'=\varphi_\beta'(\sigma_*)\sigma_*'$ 及 $|\mu(z_0)|^2=|\beta|$ 算得

    $$|\nu'(z_0)|=\frac{1+|\beta|}{2\sqrt{|\beta|}}M>M,$$

    与 $M$ 的极大性矛盾。故 $\sigma_*(U)=\mathbb D$，$\sigma_*$ 即为所求。

    **第四步**（唯一性）：若 $f,g$ 都满足条件，则 $h=f\circ g^{-1}\in\operatorname{Aut}(\mathbb D)$，$h(0)=0$，且 $h'(0)=f'(z_0)/g'(z_0)>0$。由定理 1.1 及 $h(0)=0$，$h(w)=\mathrm e^{\mathrm i\theta}w$；由 $h'(0)>0$ 得 $\mathrm e^{\mathrm i\theta}=1$，故 $h=\mathrm{id}$，$f=g$。

    **结论**：存在唯一满足条件的双全纯映射。$\square$

由定理 3.1，任意两个边界点多于一点的单连通域都全纯等价：分别取定理 3.1 给出的映射，再复合相应的逆映射即可。$\mathbb C$ 与 $\mathbb C_\infty$ 则是另外的两个模型。

## 4. 边界对应、连续开拓与对称原理

Riemann 映射定理刻画域内部的全纯等价。若域由简单闭曲线围成，映射可连续延拓到边界；若两个域沿公共弧上的全纯函数在弧上连续相等，则可越过边界拼接，这给出对称原理的基础。

!!! abstract "事实 4.1（Jordan 边界对应定理）"
    设 $U$ 是由简单闭曲线 $\Gamma$ 围成的域，$f:U\to\mathbb D$ 为双全纯映射。则 $f$ 可连续延拓到 $\overline U$，并将 $\Gamma$ 保持定向地一一映为 $\partial\mathbb D$；逆映射也在闭域上连续。这里直接引用；完整证明见 [共形映射与 Riemann 映射定理](conformal.md)。

!!! abstract "定理 4.1（Painlevé 连续开拓原理）"
    设 $U_1,U_2$ 为不相交的域，$\gamma$ 是二者公共边界的一段可求长弧，且 $U_1\cup U_2\cup\gamma$ 在 $\gamma$ 的每个内点处包含一个圆盘邻域。若 $f_1,f_2$ 分别在 $U_1,U_2$ 上全纯、连续到 $U_1\cup\gamma$ 与 $U_2\cup\gamma$，且在 $\gamma$ 上 $f_1=f_2$，则拼接所得函数在 $U_1\cup U_2\cup\gamma$ 上全纯。

??? note "证明"
    **要证**：拼接后的函数 $f$ 在 $U_1\cup U_2\cup\gamma$ 上全纯。

    **已知**：$f_1,f_2$ 在各自域全纯、连续到 $\gamma$ 且在其上相等；Cauchy 积分定理与 Morera 定理。

    **第一步**：$f$ 在 $U_1$、$U_2$ 内全纯，只需证 $f$ 在 $\gamma$ 的每个内点 $z_0$ 的邻域内全纯。取 $r>0$ 使 $B(z_0,r)\subset U_1\cup U_2\cup\gamma$。

    **第二步**：任取 $B(z_0,r)$ 内可求长简单闭曲线 $\Gamma$。若 $\Gamma$ 落在 $U_1\cup\gamma$ 中，则 $\oint_\Gamma f\,dz=\oint_\Gamma f_1\,dz=0$；落在 $U_2\cup\gamma$ 中同理。若 $\Gamma$ 同时经过两域，把落在 $U_1,U_2$ 的部分记为 $\Gamma_1,\Gamma_2$，把 $\gamma$ 落在 $\Gamma$ 内部的部分按相反方向记为 $\Gamma_0$ 与 $-\Gamma_0$，则

    $$\oint_\Gamma f\,dz=\oint_{\Gamma_1+\Gamma_0}f_1\,dz+\oint_{\Gamma_2-\Gamma_0}f_2\,dz=0.$$

    **第三步**：由 Morera 定理，$f$ 在 $B(z_0,r)$ 内全纯。$z_0$ 任意，故 $f$ 在 $U_1\cup U_2\cup\gamma$ 上全纯。

    **结论**：$f_1,f_2$ 越过 $\gamma$ 互为全纯开拓。$\square$

!!! abstract "定理 4.2（Schwarz 对称原理）"
    设域 $\Omega$ 关于实轴对称，$f$ 在 $\Omega\cap\{\operatorname{Im}z>0\}$ 上全纯、在 $\Omega\cap\{\operatorname{Im}z\ge0\}$ 上连续，且 $f(\Omega\cap\mathbb R)\subset\mathbb R$。定义

    $$F(z)=\begin{cases}f(z),&\operatorname{Im}z>0,\\ \overline{f(\bar z)},&\operatorname{Im}z<0,\\ f(z),&z\in\Omega\cap\mathbb R.\end{cases}$$

    则 $F$ 是 $f$ 在 $\Omega$ 上的全纯开拓，且 $F(\bar z)=\overline{F(z)}$。

??? note "证明"
    **要证**：$F$ 在 $\Omega$ 上全纯且满足对称关系。

    **已知**：$\Omega$ 关于实轴对称；$f$ 在 $\Omega\cap\{\operatorname{Im}z\ge0\}$ 连续、在上半域全纯、在实轴上取实值；定理 4.1。

    **第一步**：对 $\operatorname{Im}z_0<0$，$\bar z_0$ 在上半域，且

    $$\frac{F(z)-F(z_0)}{z-z_0}=\overline{\frac{f(\bar z)-f(\bar z_0)}{\bar z-\bar z_0}}\longrightarrow\overline{f'(\bar z_0)},$$

    故 $F$ 在下半域全纯。

    **第二步**：对 $x\in\Omega\cap\mathbb R$，$f(x)\in\mathbb R$。由下半域 $z\to x$ 时 $F(z)=\overline{f(\bar z)}\to\overline{f(x)}=f(x)$；由上半域连续到实轴，极限也是 $f(x)$。因此 $F$ 在 $\Omega\cap\mathbb R$ 上连续，从而在 $\Omega$ 上连续。

    **第三步**：在 $\Omega\cap\mathbb R$ 的每个连通分支上，$F$ 在两侧全纯、连续到该分支且两侧极限相等。对每段子弧应用定理 4.1，得 $F$ 在 $\Omega$ 上全纯。由 $F$ 的定义立即有 $F(\bar z)=\overline{F(z)}$。

    **结论**：$F$ 是 $f$ 在 $\Omega$ 上的全纯开拓。$\square$

把实轴换成任意直线或圆周，定理 4.2 仍成立：关于直线或圆周作对称即可。

## 5. Riemann 曲面与单值化

像 $w=z^n$ 那样单值全纯的函数，其反函数一般是多值的；把若干张剪开的复平面按割线两侧粘合起来，就能使多值反函数在其上成为单值函数。这样的曲面就是 Riemann 曲面。

!!! abstract "定义 5.1（Riemann 曲面、叶与支点）"
    把若干张沿割线剪开的复平面（称为**叶**，sheet）按指定方式在割线两侧粘合起来，使一个多值函数在其上成为单值全纯函数，所得曲面称为该函数的 **Riemann 曲面**。若绕某点一周后在相邻叶间切换、绕 $h$ 周才回到原叶，则称该点为联系 $h$ 叶的**支点**（branch point），其**阶**为 $h-1$。

!!! abstract "命题 5.1（$w=z^n$ 的 Riemann 曲面）"
    设 $n\ge2$，$k=1,\dots,n$。$w=z^n$ 的 Riemann 曲面由 $n$ 张沿正实轴剪开的叶粘合而成：在角形域 $S_k=\{r\mathrm e^{\mathrm i\phi}:r>0,\ \frac{2\pi(k-1)}{n}<\phi<\frac{2\pi k}{n}\}$ 上 $z^n$ 一一地映为剪开平面。把第 $k$ 张割线的下岸与第 $k+1$ 张的上岸粘合（下标按模 $n$），所得曲面与 $z$ 平面一一对应。$0$ 与 $\infty$ 是联系全部 $n$ 叶的支点，阶均为 $n-1$。

??? note "证明"
    **要证**：上述 $n$ 叶粘合给出 $w=z^n$ 的 Riemann 曲面，且 $0,\infty$ 是 $n-1$ 阶支点。

    **已知**：极坐标 $z=r\mathrm e^{\mathrm i\phi}$ 下 $w=r^n\mathrm e^{\mathrm i n\phi}$；在角形域 $S_k$ 上 $z^n$ 是到 $\mathbb C\setminus[0,\infty)$ 的双全纯映射。

    **第一步**：在 $S_k$ 上 $n\phi\in(2\pi(k-1),2\pi k)$，故 $z^n$ 把 $S_k$ 一一映为沿正实轴剪开的 $w$ 平面，其逆分支由 $S_k$ 唯一确定。$n$ 个分支连同割线两侧的对应点粘合，覆盖 $z$ 平面且每点恰对应一个 $w=z^n$，故所得曲面与 $z$ 平面一一对应。

    **第二步**：当 $w$ 绕过 $0$ 一周时其辐角增加 $2\pi$，故 $\phi$ 增加 $2\pi/n$，$z$ 从 $S_k$ 进入相邻角形域，即从一叶进入相邻叶；绕 $n$ 周后 $\phi$ 增加 $2\pi$，$z$ 才回到原来的一叶。因此 $0$ 联系全部 $n$ 叶，阶为 $n-1$。变换 $\zeta=1/z$ 可同样说明 $\infty$ 也是 $n-1$ 阶支点。

    **结论**：命题成立。$\square$

!!! abstract "事实 5.1（单值化定理）"
    任意单连通的 Riemann 曲面必双全纯等价于 $\mathbb D$、$\mathbb C$、$\mathbb C_\infty$ 三者之一。这里直接引用。

$w=\mathrm e^z$ 的 Riemann 曲面有无穷多叶：带域 $(k-1)2\pi<\operatorname{Im}z<2\pi k$（$k\in\mathbb Z$）各映为沿正实轴剪开的平面，无穷多叶相接；$w=0$ 不在曲面上。

## 例题

!!! example "例 6.1"
    求把带形域 $S=\{z:0<\operatorname{Im}z<\pi\}$ 双全纯地映为单位圆盘 $\mathbb D$ 的映射。

??? note "解答"
    $\zeta=\mathrm e^z$ 把 $S$ 一一地映为上半平面 $\mathbb H=\{z:\operatorname{Im}z>0\}$。而

    $$w=\frac{\zeta-\mathrm i}{\zeta+\mathrm i}$$

    把 $\mathbb H$ 双全纯地映为 $\mathbb D$：当 $\operatorname{Im}\zeta>0$ 时 $|\zeta-\mathrm i|<|\zeta+\mathrm i|$，故 $|w|<1$；当 $\zeta$ 在实轴上时 $|w|=1$，且 $\zeta=\infty$ 对应 $w=1$。复合即得 $w=(\mathrm e^z-\mathrm i)/(\mathrm e^z+\mathrm i)$。

!!! example "例 6.2"
    求 $w=\sqrt{z^2-1}$ 的支点并描述其 Riemann 曲面。

??? note "解答"
    $z^2-1$ 以 $\pm1$ 为单零点，故 $\pm1$ 为支点；在 $\infty$ 处 $z^2-1$ 有二阶极点，绕充分大的圆周一周 $z^2-1$ 绕原点两周，平方根回到原分支，故 $\infty$ 不是支点。取割线 $[-1,1]$，在 $\mathbb C\setminus[-1,1]$ 上有两个互异的平方根分支（由 $z\to\infty$ 时的符号区分），它们给出两张叶；跨过割线时两支互换，故将两张叶沿 $[-1,1]$ 上下岸交叉粘合即得 Riemann 曲面。$\pm1$ 各联系两叶，为一阶支点；$\infty$ 上方有两个不同的点，分别对应 $w\sim z$ 与 $w\sim-z$。

## 习题

1. 设 $U,V$ 是 $\mathbb C$ 中边界点多于一点的单连通域，$z_0\in U$，$w_0\in V$。证明存在唯一的双全纯映射 $f:U\to V$ 使 $f(z_0)=w_0$、$f'(z_0)>0$。
2. 设 $U$ 关于实轴对称，$z_0\in U\cap\mathbb R$，$f:U\to\mathbb D$ 是满足定理 3.1 条件的 Riemann 映射。证明 $f(\bar z)=\overline{f(z)}$。

??? note "习题答案"
    **1.** 由定理 3.1，取 $\varphi:U\to\mathbb D$ 满足 $\varphi(z_0)=0$、$\varphi'(z_0)>0$，取 $\psi:V\to\mathbb D$ 满足 $\psi(w_0)=0$、$\psi'(w_0)>0$。令 $f=\psi^{-1}\circ\varphi$，则 $f(z_0)=w_0$、$f'(z_0)=\varphi'(z_0)/\psi'(w_0)>0$。唯一性：若 $g$ 也满足条件，则 $\psi\circ g$ 是 $U\to\mathbb D$ 的满足定理 3.1 条件的映射，故 $\psi\circ g=\varphi$，即 $g=\psi^{-1}\circ\varphi=f$。

    **2.** 由于 $U$ 关于实轴对称，$\bar z\in U$。定义 $g(z)=\overline{f(\bar z)}$，则 $g$ 在 $U$ 上全纯、把 $U$ 映入 $\mathbb D$，且 $g(z_0)=\overline{f(\bar z_0)}=\overline{f(z_0)}=0$。又 $g'(z_0)=\overline{f'(\bar z_0)}=\overline{f'(z_0)}=f'(z_0)>0$。由定理 3.1 的唯一性得 $g=f$，即 $f(\bar z)=\overline{f(z)}$。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[全纯函数的积分表示](cauchy-integral.md)、[Taylor 展开、辐角原理与最大模](taylor.md)、[全纯开拓与整函数构造](continuation.md)、[Weierstrass 因子分解与 Mittag–Leffler 定理](weierstrass-factorization.md)
- 后续：[Picard 定理与微分几何方法](picard-theorems.md)、[多复变函数浅引](several-complex-variables.md)
- 对照：[共形映射与 Riemann 映射定理](conformal.md)
- 返回：[复变函数目录](index.md)
