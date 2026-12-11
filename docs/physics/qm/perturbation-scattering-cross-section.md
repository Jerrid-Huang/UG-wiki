# 散射截面与分波分析

散射实验测量的是粒子飞向各个方向的通量。把入射平面波与出射球面波在无穷远处的渐近形式写出来，截面的全部信息就集中在**散射振幅** $f(\theta)$ 上；分波分析再把 $f$ 按角动量拆开，使每个分波只贡献一个复数参数。若相互作用足够弱，还可以把散射态换成一阶修正的平面波，这就是 Born 近似。

!!! tip "前置与后续"
    前置：[角动量与对称性](angular-momentum.md) 中的角动量本征态、球谐函数与 Legendre 多项式；[形式体系与态矢量](formalism.md) 中的 Green 函数与 Lippmann–Schwinger 方程。

    后续：含时散射、S 矩阵与共振是下一层主题，高能情形还要用程函近似。入门级的方势垒散射见[薛定谔方程与一维定态问题](../quantum/schrodinger.md)；离散谱的近似见[定态微扰：非简并与简并](perturbation-scattering-stationary.md) 与[变分法](perturbation-scattering-variational.md)。

## 1. 散射振幅与截面

!!! abstract "定义 1.1（散射振幅与截面）"
    设入射波为 $e^{ikz}$，在 $r\to\infty$ 时总波函数为

    $$\psi_k(\mathbf r)\sim e^{ikz}+f(k,\theta)\frac{e^{ikr}}{r}.$$

    则**微分截面**与**总截面**为

    $$\frac{d\sigma}{d\Omega}=|f(k,\theta)|^2,\qquad \sigma=\int |f(k,\theta)|^2\,d\Omega.$$

    $f$ 的量纲是长度；$\theta$ 是散射角，方位角对称情形下 $f$ 只依赖 $\theta$。

出射波带 $1/r$ 是因为球面波的通量按 $1/r^2$ 衰减，$|f|^2$ 度量的是「进入单位立体角的通量」与「入射通量」之比。

## 2. 分波展开与相移

中心势下角动量是守恒量，每个 $l$ 分波独立演化，径向解在渐近区只差一个复数系数。这使一个含两个变量的振幅 $f(k,\theta)$ 化成一串只含 $l$ 的参数。

!!! abstract "定理 2.1（分波展开与弹性截面）"
    对中心势，散射振幅可按 Legendre 多项式展开：

    $$f(k,\theta)=\frac{1}{2ik}\sum_{l=0}^{\infty}(2l+1)(\eta_l-1)P_l(\cos\theta),$$

    弹性截面为

    $$\sigma_{\rm el}=\frac{\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)|\eta_l-1|^2,$$

    其中 $\eta_l$ 是第 $l$ 分波的出射振幅，概率守恒要求 $|\eta_l|\le1$。若只有弹性散射，$\eta_l=e^{2i\delta_l}$，$\delta_l$ 为**相移**（phase shift），此时

    $$\sigma_{\rm el}=\frac{4\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)\sin^2\delta_l.$$

??? note "推导"
    **要证**：从平面波的分波展开与径向渐近形式，导出 $f$ 的分波表示与 $\sigma_{\rm el}$ 的求和公式。

    **已知**：$e^{ikz}=\sum_l(2l+1)i^lj_l(kr)P_l(\cos\theta)$；$j_l(kr)\sim\sin(kr-l\pi/2)/(kr)$；中心势下每个分波独立，径向解在 $r\to\infty$ 时可写成自由解与一个复系数 $\eta_l$ 的乘积。

    **第一步（写出渐近径向函数）**：对第 $l$ 分波，纯弹性情形

    $$R_l(k;r)\sim\frac{1}{kr}\sin\left(kr-\frac{l\pi}{2}+\delta_l\right),$$

    把它写成出射波与入射波之和，出射波相对自由情形多出因子 $e^{2i\delta_l}=\eta_l$；有非弹性过程时只保留 $|\eta_l|\le1$。

    **第二步（提取散射波）**：从总波函数中减去入射平面波，利用 $i^le^{-il\pi/2}=1$，得到

    $$\psi_k-e^{ikz}\sim\frac{e^{ikr}}{r}\frac{1}{2ik}\sum_l(2l+1)(\eta_l-1)P_l(\cos\theta).$$

    把上式与定义 1.1 的渐近形式对照：$e^{ikr}/r$ 的系数就是 $f$，逐项读出便得到 $f$ 的分波展开。

    **第三步（对立体角积分）**：由 Legendre 多项式的正交性

    $$\int P_l(\cos\theta)P_{l'}(\cos\theta)\,d\Omega=\frac{4\pi}{2l+1}\delta_{ll'},$$

    逐项积分 $|f|^2$，交叉项消失，

    $$\sigma_{\rm el}=\frac{\pi}{k^2}\sum_l(2l+1)|\eta_l-1|^2.$$

    纯弹性时 $\eta_l=e^{2i\delta_l}$，于是 $|\eta_l-1|^2=(e^{2i\delta_l}-1)(e^{-2i\delta_l}-1)=4\sin^2\delta_l$，代入上式就得到相移公式。

    **结论**：每个分波独立贡献一个复数出射振幅，截面是各分波贡献之和。$\square$

## 3. 光学定理与总截面

总截面是所有分波的弹性截面与非弹性截面之和。把求和整理后，它只依赖于一个方向的振幅：前向。

!!! abstract "定理 3.1（光学定理与总截面）"
    对中心势散射，前向振幅的虚部与总截面满足**光学定理**（optical theorem）

    $$\sigma_{\rm tot}=\frac{4\pi}{k}\operatorname{Im}f(k,0),$$

    且

    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)(1-\operatorname{Re}\eta_l).$$

??? note "证明"
    **要证**：$\sigma_{\rm tot}=4\pi\operatorname{Im}f(k,0)/k$，并导出总截面的分波求和。

    **已知**：定理 2.1 的分波展开；概率守恒 $|\eta_l|\le1$；每个分波的弹性截面为 $\frac{\pi}{k^2}(2l+1)|\eta_l-1|^2$，非弹性截面为 $\frac{\pi}{k^2}(2l+1)(1-|\eta_l|^2)$。

    **第一步（前向振幅的虚部）**：在 $\theta=0$ 处 $P_l(1)=1$，且 $1/(2ik)=-i/(2k)$，故

    $$\operatorname{Im}f(k,0)=\frac{1}{2k}\sum_l(2l+1)(1-\operatorname{Re}\eta_l).$$

    **第二步（总截面）**：弹性与非弹性截面相加，

    $$\sigma_{\rm tot}=\frac{\pi}{k^2}\sum_l(2l+1)\Big(|\eta_l-1|^2+1-|\eta_l|^2\Big).$$

    展开 $|\eta_l-1|^2=|\eta_l|^2-2\operatorname{Re}\eta_l+1$，括号内化为 $2(1-\operatorname{Re}\eta_l)$，故

    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\sum_l(2l+1)(1-\operatorname{Re}\eta_l).$$

    **第三步（与虚部比较）**：把第一步的 $\operatorname{Im}f(k,0)$ 乘以 $4\pi/k$，正好得到第二步的求和，故光学定理成立。

    **结论**：总截面由前向散射振幅的虚部决定；这是概率守恒在散射理论中的直接后果。$\square$

## 4. Born 近似

如果相互作用足够弱，入射波只被轻微扭曲，那么散射态可以用未微扰平面波代替。这样散射振幅就化成势的傅里叶变换；它给出截面的一阶估计，也清楚显示了「高能看细节、低能看整体」的物理图像。

!!! abstract "定理 4.1（第一 Born 近似）"
    设 $V(\mathbf r)$ 为定域势，$\mathbf k$ 为入射波矢，$\mathbf k'$ 为出射波矢，动量转移 $\mathbf q=\mathbf k-\mathbf k'$。第一 Born 近似的散射振幅为

    $$f_B(\mathbf k',\mathbf k)=-\frac{m}{2\pi\hbar^2}\int e^{i\mathbf q\cdot\mathbf r}V(\mathbf r)\,d^3r.$$

    对中心势 $V(r)$，

    $$f_B(\theta)=-\frac{2m}{\hbar^2q}\int_0^{\infty}rV(r)\sin(qr)\,dr,\qquad q=2k\sin\frac{\theta}{2}.$$

??? note "推导"
    **要证**：从 Lippmann–Schwinger 方程的一阶迭代导出 $f_B$ 的傅里叶表示与中心势公式。

    **已知**：$|\psi_k^{(+)}\rangle=|\mathbf k\rangle+G_0(E+i0)V|\psi_k^{(+)}\rangle$，$G_0(E+i0)$ 的坐标表示为 $-\frac{m}{2\pi\hbar^2}\frac{e^{ik|\mathbf r-\mathbf r'|}}{|\mathbf r-\mathbf r'|}$；$E=\hbar^2k^2/(2m)$；$r\to\infty$ 时 $|\mathbf r-\mathbf r'|\simeq r-\hat{\mathbf r}\cdot\mathbf r'$。

    **第一步（一阶迭代）**：把 $|\psi_k^{(+)}\rangle$ 换成 $|\mathbf k\rangle$，

    $$\psi_k(\mathbf r)\simeq e^{i\mathbf k\cdot\mathbf r}-\frac{m}{2\pi\hbar^2}\int d^3r'\,\frac{e^{ik|\mathbf r-\mathbf r'|}}{|\mathbf r-\mathbf r'|}V(\mathbf r')e^{i\mathbf k\cdot\mathbf r'}.$$

    **第二步（取渐近形式）**：用 $|\mathbf r-\mathbf r'|\simeq r-\hat{\mathbf r}\cdot\mathbf r'$，

    $$\psi_k(\mathbf r)\sim e^{i\mathbf k\cdot\mathbf r}-\frac{m}{2\pi\hbar^2}\frac{e^{ikr}}{r}\int d^3r'\,e^{i(\mathbf k-\mathbf k')\cdot\mathbf r'}V(\mathbf r'),$$

    其中 $\mathbf k'=k\hat{\mathbf r}$。把上式与定义 1.1 的渐近形式对照，$e^{ikr}/r$ 的系数就是 $f_B$。

    **第三步（中心势的角积分）**：对 $V(r)$，令 $\mathbf q$ 沿 $z$ 轴，

    $$\int d\Omega_{\mathbf r'}e^{i\mathbf q\cdot\mathbf r'}=2\pi\int_{-1}^{1}e^{iqr'\cos\theta'}d(\cos\theta')=\frac{4\pi\sin(qr')}{qr'},$$

    故 $f_B=-\frac{m}{2\pi\hbar^2}\cdot\frac{4\pi}{q}\int_0^\infty r'V(r')\sin(qr')dr'$，即定理中的中心势公式。

    **结论**：Born 振幅是势的傅里叶变换；中心势下只依赖动量转移的大小。$\square$

## 5. 判据与适用范围

Born 近似是否可靠，要看波函数在相互作用区内的扭曲是否足够小。常用的判据是 $|C(k)|\ll1$，其中

$$C(k)=\frac{1}{k}\int_0^{\infty}e^{ikr}\sin(kr)\,U(r)\,dr,\qquad U(r)=\frac{2m}{\hbar^2}V(r).$$

低能极限 $k\to0$ 时 $\sin(kr)\simeq kr$，判据化为 $\left|\frac{2m}{\hbar^2}\int_0^\infty rV(r)dr\right|\ll1$：势必须弱到不足以束缚一个态。高能时 $1/k$ 因子与振荡使 $|C(k)|$ 减小，Born 近似通常变好；但若势在短距离上极强（例如原子间的排斥芯），傅里叶变换可能根本不存在，Born 近似从一开始就失效。

分波分析的低能行为与它互补：若 $ka\ll1$（$a$ 为相互作用程），只有 $l\lesssim ka$ 的分波被显著散射，通常只需保留 $s$ 波；高能时参与的分波增多，分波求和变慢，此时更适合用 Born 近似或程函近似。

## 例题

!!! example "例 1（Yukawa 势的 Born 截面）"
    设 $V(r)=V_0e^{-\alpha r}/r$。求 Born 近似的微分截面，并计算 $k=\alpha$ 时前向（$\theta=0$）与 $90^\circ$ 的截面之比。

??? note "解答"
    $\tilde V(q)=\int e^{i\mathbf q\cdot\mathbf r}V(r)d^3r=4\pi V_0/(q^2+\alpha^2)$，故

    $$f_B(\theta)=-\frac{2mV_0}{\hbar^2(q^2+\alpha^2)},\qquad \frac{d\sigma}{d\Omega}=\frac{4m^2V_0^2}{\hbar^4(q^2+\alpha^2)^2},$$

    其中 $q=2k\sin(\theta/2)$。当 $k=\alpha$ 时，前向 $q=0$，$90^\circ$ 时 $q^2=2\alpha^2$，故

    $$\frac{(d\sigma/d\Omega)_{\theta=0}}{(d\sigma/d\Omega)_{\theta=\pi/2}}=\left(\frac{2\alpha^2+\alpha^2}{\alpha^2}\right)^2=9.$$

    低能时 $q\ll\alpha$，截面近似各向同性；高能时 $q$ 增大，截面强烈前倾，并出现 $1/q^4$ 型的行为。

## 习题

1. 设某中心势只有 $s$ 波与 $p$ 波贡献，$\eta_0=\frac12$、$\eta_1=1$。求 $\sigma_{\rm el}$、$\sigma_{\rm tot}$ 与 $\sigma_{\rm inel}$（用 $k$ 表示）。

2. 验证纯弹性时定理 3.1 的总截面公式与定理 2.1 的相移公式给出同一个结果。

3. 用 Born 近似求半径为 $R$ 的均匀球势（$r<R$ 时 $V=V_0$，$r>R$ 时 $V=0$）在低能极限 $kR\ll1$ 下的总截面。

??? note "习题答案"
    **1.** 由定理 2.1，

    $$\sigma_{\rm el}=\frac{\pi}{k^2}\Big[|\eta_0-1|^2+3|\eta_1-1|^2\Big]=\frac{\pi}{k^2}\cdot\frac14=\frac{\pi}{4k^2}.$$

    又由定理 3.1，

    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\Big[(1-\operatorname{Re}\eta_0)+3(1-\operatorname{Re}\eta_1)\Big]=\frac{\pi}{k^2}.$$

    故 $\sigma_{\rm inel}=\sigma_{\rm tot}-\sigma_{\rm el}=\frac{3\pi}{4k^2}$。

    **2.** 纯弹性时 $\eta_l=e^{2i\delta_l}$，于是 $\operatorname{Re}\eta_l=\cos2\delta_l$，定理 3.1 的求和化为

    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\sum_l(2l+1)(1-\cos2\delta_l)=\frac{4\pi}{k^2}\sum_l(2l+1)\sin^2\delta_l,$$

    最后一步用了 $1-\cos2\delta_l=2\sin^2\delta_l$。右端正是定理 2.1 的相移公式，故纯弹性时 $\sigma_{\rm tot}=\sigma_{\rm el}$，两个公式一致。

    **3.** 由定理 4.1 的中心势公式，$f_B(q)=-\frac{2mV_0}{\hbar^2q}\int_0^Rr\sin(qr)\,dr$，分部积分得

    $$f_B(q)=-\frac{2mV_0}{\hbar^2q^3}\big(\sin qR-qR\cos qR\big).$$

    $qR\ll1$ 时 $\sin qR\simeq qR-(qR)^3/6$、$qR\cos qR\simeq qR-(qR)^3/2$，括号内为 $(qR)^3/3$，故 $f_B\simeq-\frac{2mV_0R^3}{3\hbar^2}$ 与角度无关。于是

    $$\sigma=4\pi|f_B|^2=\frac{16\pi m^2V_0^2R^6}{9\hbar^4}.$$

## 相关页面

- 概览：[定态微扰与散射](perturbation-scattering.md)——本页所属三页的总览。
- 上一个主题：[定态微扰：非简并与简并](perturbation-scattering-stationary.md)——同一类矩阵元在离散谱上的用法。
- 上一个主题：[变分法](perturbation-scattering-variational.md)——不依赖小参数的能级上界。
- 角动量基础：[角动量与对称性](angular-momentum.md)——球谐函数与 Legendre 多项式是分波展开的工具。
- 数学工具：[特殊函数](../../math/math-physics/special-functions.md)——Legendre 多项式、球谐函数与 Bessel 函数。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
