# 散射截面与分波分析

散射实验测量粒子飞向各个方向的通量，截面的全部信息集中在渐近区的**散射振幅**（scattering amplitude）$f(k,\theta)$ 中。中心势下角动量守恒，把 $f$ 按分波展开后每个 $l$ 只贡献一个出射振幅 $\eta_l$；势足够弱时，第一 Born 近似进一步把 $f$ 化成势的傅里叶变换。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的格林函数与 Lippmann–Schwinger 方程；[角动量与对称性](angular-momentum.md) 中的角动量本征态与球谐函数。离散谱的近似方法见[定态微扰：非简并与简并](perturbation-scattering-stationary.md) 与[变分法](perturbation-scattering-variational.md)，可与本页对照；入门级的方势垒散射见[薛定谔方程与一维定态问题](../quantum/schrodinger.md)。

    后续：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md) 中的 WKB 与高能近似；[含时微扰与量子跃迁](time-dependent-perturbation.md) 中的含时散射与 S 矩阵。

## 1. 散射振幅与截面

平面波 $e^{\mathrm{i}kz}$ 代表从 $z=-\infty$ 入射的粒子束。粒子经中心势作用后，远处除透射的平面波外还出现向外传播的球面波；概率流守恒使球面波振幅按 $1/r$ 衰减，其角分布编码了势的信息。

!!! abstract "定义 1.1（散射振幅与截面）"
    设粒子质量为 $m$，入射波为沿 $z$ 方向的平面波 $e^{\mathrm{i}kz}$，$k$ 为入射波数。对中心势 $V(r)$，只考虑弹性散射时，波函数在 $r\to\infty$ 时有渐近形式

    $$\psi_{\boldsymbol k}(\boldsymbol r)\sim e^{\mathrm{i}kz}+f(k,\theta)\frac{e^{\mathrm{i}kr}}{r},$$

    其中 $\theta$ 是入射方向与出射方向 $\hat{\boldsymbol r}$ 的夹角，$r=|\boldsymbol r|$。**散射振幅**与**微分截面**、**弹性截面**定义为

    $$\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega}=|f(k,\theta)|^2,\qquad \sigma_{\rm el}=\int |f(k,\theta)|^2\,\mathrm{d}\Omega.$$

    中心势下旋转不变性使 $f$ 不依赖方位角，$\mathrm{d}\Omega=2\pi\sin\theta\,\mathrm{d}\theta$。$f$ 的量纲是长度，$\mathrm{d}\sigma/\mathrm{d}\Omega$ 与 $\sigma_{\rm el}$ 的量纲是面积；纯弹性散射时它就是总截面。

出射球面波前的 $1/r$ 与径向概率流 $j_r\propto1/r^2$ 相消，$|f|^2$ 是单位时间进入单位立体角的粒子数与入射通量之比。$e^{\mathrm{i}kz}$ 前的归一化因子同时从分子分母约去，不影响截面。

## 2. 分波展开与相移

中心势下角动量 $\boldsymbol L$ 与哈密顿量对易，不同 $l$ 的分波不混合。每个分波的径向解只在无穷远处留下入射与出射两个自由度；入射振幅由平面波固定，相互作用只改变出射振幅与相对相位。

!!! abstract "定义 2.1（分波出射振幅与相移）"
    把散射态按 Legendre 多项式展开为

    $$\psi_{\boldsymbol k}(\boldsymbol r)=\sum_{l=0}^{\infty}(2l+1)\mathrm{i}^lR_l(k;r)P_l(\cos\theta),$$

    第 $l$ 分波的径向函数在 $r\to\infty$ 时表示为

    $$R_l(k;r)\sim\frac{1}{2\mathrm{i}kr}\Big[\eta_l e^{\mathrm{i}(kr-l\pi/2)}-e^{-\mathrm{i}(kr-l\pi/2)}\Big],$$

    其中 $\eta_l$ 为第 $l$ 分波的**出射振幅**：自由粒子 $\eta_l=1$，概率守恒要求 $|\eta_l|\le1$。只有弹性散射时 $\eta_l=e^{2\mathrm{i}\delta_l}$，实参数 $\delta_l$ 称为**相移**（phase shift）。

$R_l$ 的归一化取成自由情形 $\eta_l=1$ 与球 Bessel 函数 $j_l(kr)$ 的渐近式一致；整体相位不影响 $|\eta_l|$。非弹性过程使 $|\eta_l|<1$，$\eta_l$ 不再能写成模为 1 的相位因子。

!!! abstract "定理 2.1（分波展开与弹性截面）"
    在中心势 $V(r)$ 中，散射振幅与弹性截面分别为

    $$f(k,\theta)=\frac{1}{2\mathrm{i}k}\sum_{l=0}^{\infty}(2l+1)(\eta_l-1)P_l(\cos\theta),$$

    $$\sigma_{\rm el}=\frac{\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)|\eta_l-1|^2.$$

    若只有弹性散射，$\eta_l=e^{2\mathrm{i}\delta_l}$，则

    $$\sigma_{\rm el}=\frac{4\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)\sin^2\delta_l.$$

??? note "推导"
    **要证**：由定义 2.1 的渐近形式导出 $f$ 的分波展开，再积分得到 $\sigma_{\rm el}$ 的求和公式与相移形式。

    **已知**：定义 1.1 的渐近形式与截面定义；定义 2.1 的分波展开与 $R_l$ 的渐近式；$P_l$ 的正交性 $\int P_l(\cos\theta)P_{l'}(\cos\theta)\,\mathrm{d}\Omega=\frac{4\pi}{2l+1}\delta_{ll'}$。

    **第一步（分出出射波）**：由 $l$ 为整数时 $\mathrm{i}^l e^{-\mathrm{i}l\pi/2}=1$，定义 2.1 中第 $l$ 分波的出射部分为

    $$\frac{1}{2\mathrm{i}kr}\eta_l e^{\mathrm{i}kr},$$

    入射部分与 $\eta_l$ 无关。总波函数的出射部分是 $\sum_l(2l+1)\eta_le^{\mathrm{i}kr}/(2\mathrm{i}kr)P_l$，而平面波的出射部分对应 $\eta_l=1$；两者之差即 $fe^{\mathrm{i}kr}/r$，逐项比较得

    $$f(k,\theta)=\frac{1}{2\mathrm{i}k}\sum_{l=0}^{\infty}(2l+1)(\eta_l-1)P_l(\cos\theta).$$

    **第二步（平方积分）**：对 $|f|^2$ 积分，由正交性交叉项消失，

    $$\sigma_{\rm el}=\frac{1}{4k^2}\sum_l(2l+1)^2|\eta_l-1|^2\frac{4\pi}{2l+1}=\frac{\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)|\eta_l-1|^2.$$

    **第三步（纯弹性情形）**：$\eta_l=e^{2\mathrm{i}\delta_l}$ 时

    $$|\eta_l-1|^2=\big(e^{2\mathrm{i}\delta_l}-1\big)\big(e^{-2\mathrm{i}\delta_l}-1\big)=4\sin^2\delta_l,$$

    代入第二步的求和即得相移公式。

    **结论**：每个分波独立贡献一个复数出射振幅，弹性截面是各分波贡献之和。$\square$

分波求和中的 $(2l+1)$ 来自角动量本征子空间的维数；$\eta_l=1$ 的分波完全不被散射。低能时通常只有少数分波显著，高能时参与求和的 $l$ 增多。

## 3. 光学定理与总截面

非弹性过程（吸收或进入其他通道）把概率流从弹性通道带走，此时 $|\eta_l|<1$。把弹性截面与非弹性截面相加，总截面可整理成只含前向振幅的形式，这是概率守恒在散射理论中的直接后果。

!!! abstract "定理 3.1（光学定理与总截面）"
    设中心势散射中除弹性通道外还有非弹性过程，各分波满足 $|\eta_l|\le1$，总截面为弹性与非弹性截面之和。则总截面满足**光学定理**（optical theorem）

    $$\sigma_{\rm tot}=\frac{4\pi}{k}\operatorname{Im}f(k,0),$$

    且其分波表示为

    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)(1-\operatorname{Re}\eta_l),$$

    其中第 $l$ 分波的非弹性截面为 $\frac{\pi}{k^2}(2l+1)(1-|\eta_l|^2)$，对 $l$ 求和即得 $\sigma_{\rm inel}$。

??? note "证明"
    **要证**：$\sigma_{\rm tot}=4\pi\operatorname{Im}f(k,0)/k$，并导出总截面的分波求和。

    **已知**：定理 2.1 的分波展开；定义 2.1 的 $|\eta_l|\le1$；每个分波的弹性截面为 $\frac{\pi}{k^2}(2l+1)|\eta_l-1|^2$，非弹性截面如定理 3.1 所述；$P_l(1)=1$。

    **第一步（前向振幅的虚部）**：在 $\theta=0$ 处 $P_l(1)=1$，且 $1/(2\mathrm{i}k)=-\mathrm{i}/(2k)$，分离实虚部得

    $$\operatorname{Im}f(k,0)=\frac{1}{2k}\sum_{l=0}^{\infty}(2l+1)(1-\operatorname{Re}\eta_l).$$

    **第二步（弹性与非弹性相加）**：

    $$\sigma_{\rm tot}=\frac{\pi}{k^2}\sum_l(2l+1)\Big(|\eta_l-1|^2+1-|\eta_l|^2\Big).$$

    展开 $|\eta_l-1|^2=|\eta_l|^2-2\operatorname{Re}\eta_l+1$，括号内的量为 $2(1-\operatorname{Re}\eta_l)$，故

    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)(1-\operatorname{Re}\eta_l).$$

    **第三步（与虚部比较）**：把第一步的 $\operatorname{Im}f(k,0)$ 乘以 $4\pi/k$ 正好得到第二步的求和，故光学定理成立。

    **结论**：总截面由前向散射振幅的虚部决定，吸收越强虚部越大；这是概率守恒的体现。$\square$

光学定理的前提是中心势、前向极限 $\theta=0$ 以及总截面计及全部通道。若没有非弹性过程，则 $|\eta_l|=1$，$\sigma_{\rm tot}=\sigma_{\rm el}$。

## 4. Born 近似

若势足够弱，散射态在势的作用区内只相对平面波有小的扭曲。在第一 Born 近似（first Born approximation）下，Lippmann–Schwinger 方程右端的未知散射态可换成入射平面波，得到一阶迭代；散射振幅随之化为势的傅里叶变换。

含出射边界条件的 Lippmann–Schwinger 方程为

$$\psi_{\boldsymbol k}^{(+)}(\boldsymbol r)=e^{\mathrm{i}\boldsymbol k\cdot\boldsymbol r}-\frac{m}{2\pi\hbar^2}\int\frac{e^{\mathrm{i}k|\boldsymbol r-\boldsymbol r'|}}{|\boldsymbol r-\boldsymbol r'|}V(\boldsymbol r')\psi_{\boldsymbol k}^{(+)}(\boldsymbol r')\,\mathrm{d}^3r',$$

其中 $\boldsymbol k$ 沿 $z$ 方向、$|\boldsymbol k|=k$，$V(\boldsymbol r)$ 为定域势。

!!! abstract "定理 4.1（第一 Born 近似）"
    设 $\psi_{\boldsymbol k}^{(+)}$ 满足上述方程，记 $\boldsymbol k'=k\hat{\boldsymbol r}$、$\boldsymbol q=\boldsymbol k-\boldsymbol k'$。保留 $V$ 的一阶时，散射振幅为

    $$f_B(\boldsymbol k',\boldsymbol k)=-\frac{m}{2\pi\hbar^2}\int e^{\mathrm{i}\boldsymbol q\cdot\boldsymbol r}V(\boldsymbol r)\,\mathrm{d}^3r.$$

    对中心势 $V(r)$，令 $q=|\boldsymbol q|=2k\sin(\theta/2)$，则

    $$f_B(\theta)=-\frac{2m}{\hbar^2q}\int_0^{\infty}rV(r)\sin(qr)\,\mathrm{d}r.$$

??? note "推导"
    **要证**：把 Lippmann–Schwinger 方程迭代到一阶并取 $r\to\infty$ 的渐近形式，得到 $f_B$ 的傅里叶表示与中心势公式。

    **已知**：上述 Lippmann–Schwinger 方程；$r\to\infty$ 时 $|\boldsymbol r-\boldsymbol r'|\simeq r-\hat{\boldsymbol r}\cdot\boldsymbol r'$；散射振幅由定义 1.1 的 $e^{\mathrm{i}kr}/r$ 系数给出。

    **第一步（一阶迭代）**：把积分中的 $\psi_{\boldsymbol k}^{(+)}(\boldsymbol r')$ 换成 $e^{\mathrm{i}\boldsymbol k\cdot\boldsymbol r'}$，

    $$\psi_{\boldsymbol k}(\boldsymbol r)\simeq e^{\mathrm{i}\boldsymbol k\cdot\boldsymbol r}-\frac{m}{2\pi\hbar^2}\int\frac{e^{\mathrm{i}k|\boldsymbol r-\boldsymbol r'|}}{|\boldsymbol r-\boldsymbol r'|}V(\boldsymbol r')e^{\mathrm{i}\boldsymbol k\cdot\boldsymbol r'}\,\mathrm{d}^3r'.$$

    **第二步（取渐近形式）**：用 $|\boldsymbol r-\boldsymbol r'|\simeq r-\hat{\boldsymbol r}\cdot\boldsymbol r'$，

    $$\psi_{\boldsymbol k}(\boldsymbol r)\sim e^{\mathrm{i}\boldsymbol k\cdot\boldsymbol r}-\frac{m}{2\pi\hbar^2}\frac{e^{\mathrm{i}kr}}{r}\int e^{-\mathrm{i}\boldsymbol k'\cdot\boldsymbol r'}V(\boldsymbol r')e^{\mathrm{i}\boldsymbol k\cdot\boldsymbol r'}\,\mathrm{d}^3r',$$

    其中 $\boldsymbol k'=k\hat{\boldsymbol r}$。与定义 1.1 对照，$e^{\mathrm{i}kr}/r$ 的系数就是 $f_B$，指数合并为 $\boldsymbol q=\boldsymbol k-\boldsymbol k'$。

    **第三步（中心势的角积分）**：取 $V=V(r)$，令 $\boldsymbol q$ 沿 $z$ 轴，则

    $$\int e^{\mathrm{i}\boldsymbol q\cdot\boldsymbol r}V(r)\,\mathrm{d}^3r=2\pi\int_0^\infty r^2V(r)\,\mathrm{d}r\int_{-1}^{1}e^{\mathrm{i}qru}\,\mathrm{d}u=\frac{4\pi}{q}\int_0^\infty rV(r)\sin(qr)\,\mathrm{d}r.$$

    代入第二步得到的 $f_B$ 的傅里叶表示，并利用 $q=|\boldsymbol k-\boldsymbol k'|=2k\sin(\theta/2)$，即得中心势公式。

    **结论**：Born 振幅是势的傅里叶变换，中心势下只依赖动量转移的大小。$\square$

Born 近似用 $\hbar\boldsymbol q$ 标记传给粒子的动量转移：$q$ 小（低能或小角度）探测势的整体积分，$q$ 大（高能或大角度）探测短距离细节。对实势 $f_B$ 是实数，第一阶内没有虚部，因此光学定理要到更高阶才成立；把 $f_B$ 代入 $\mathrm{d}\sigma/\mathrm{d}\Omega=|f_B|^2$ 给出的只是截面的最低阶估计。

## 5. 判据、极限与适用范围

第一 Born 近似的展开参数是势在作用区内的强度；要求一阶修正的波函数相对入射波足够小。对中心势，常用的定量判据是 $|C(k)|\ll1$，其中

$$C(k)=\frac{1}{k}\int_0^{\infty}e^{\mathrm{i}kr}\sin(kr)U(r)\,\mathrm{d}r,\qquad U(r)=\frac{2m}{\hbar^2}V(r).$$

低能极限 $k\to0$ 时 $\sin(kr)\simeq kr$、$e^{\mathrm{i}kr}\simeq1$，判据化为 $\left|\frac{2m}{\hbar^2}\int_0^\infty rV(r)\,\mathrm{d}r\right|\ll1$：势必须弱到不足以束缚一个态。高能时 $1/k$ 因子与振荡使 $|C(k)|$ 通常减小，Born 近似变好；但若势在短距离上极强（如原子间的排斥芯），其傅里叶变换可能不存在，Born 近似从一开始就失效。判据中的小参数是 $|C(k)|$；保留到 $V$ 的一次幂即第一 Born 近似，误差从 $V$ 的二阶开始。

分波分析的低能行为与 Born 近似互补：设 $a$ 为势的作用程，当 $ka\ll1$ 时，只有 $l\lesssim ka$ 的分波被显著散射，通常只需保留 $s$ 波，$\sigma_{\rm el}\simeq\frac{4\pi}{k^2}\sin^2\delta_0$；高能时参与的分波增多，分波求和收敛变慢，此时 Born 近似或 WKB、程函近似更合适。判据失效时，应回到分波分析或采用更高阶近似。

## 例题

!!! example "例 1（Yukawa 势的 Born 截面）"
    设中心势 $V(r)=V_0e^{-\alpha r}/r$，作用程为 $1/\alpha$，入射波数为 $k$。(1) 求第一 Born 近似的散射振幅与微分截面。(2) 取 $k=\alpha$，计算前向（$\theta=0$）与 $90^\circ$ 的微分截面之比。(3) 讨论 $q\ll\alpha$ 与 $q\gg\alpha$ 的角分布并核对 $f_B$ 的量纲。

??? note "解答"
    **(1)** 先算傅里叶变换。取 $\boldsymbol q$ 沿 $z$ 轴，

    $$\int e^{\mathrm{i}\boldsymbol q\cdot\boldsymbol r}V(r)\,\mathrm{d}^3r=\frac{4\pi V_0}{q}\int_0^\infty e^{-\alpha r}\sin(qr)\,\mathrm{d}r=\frac{4\pi V_0}{q^2+\alpha^2},$$

    故由定理 4.1

    $$f_B(\theta)=-\frac{2mV_0}{\hbar^2(q^2+\alpha^2)},\qquad \frac{\mathrm{d}\sigma}{\mathrm{d}\Omega}=\frac{4m^2V_0^2}{\hbar^4(q^2+\alpha^2)^2},$$

    其中 $q=2k\sin(\theta/2)$。

    **(2)** 当 $k=\alpha$ 时，前向 $q=0$，$90^\circ$ 时 $q^2=2\alpha^2$，故

    $$\frac{(\mathrm{d}\sigma/\mathrm{d}\Omega)_{\theta=0}}{(\mathrm{d}\sigma/\mathrm{d}\Omega)_{\theta=\pi/2}}=\left(\frac{2\alpha^2+\alpha^2}{\alpha^2}\right)^2=9.$$

    **(3)** $q\ll\alpha$ 时 $q^2+\alpha^2\simeq\alpha^2$，截面各向同性，等于 $4m^2V_0^2/(\hbar^4\alpha^4)$；$q\gg\alpha$ 时近似为 $4m^2V_0^2/(\hbar^4q^4)\propto\sin^{-4}(\theta/2)$，强烈前倾。$V_0$ 的量纲是能量乘长度，故 $mV_0/(\hbar^2q^2)$ 的量纲为长度，与 $f_B$ 一致。

## 习题

1. 设某中心势只有 $s$ 波与 $p$ 波贡献，$\eta_0=\frac12$、$\eta_1=1$。求 $\sigma_{\rm el}$、$\sigma_{\rm tot}$ 与 $\sigma_{\rm inel}$（用 $k$ 表示）。
2. 用 Born 近似求半径为 $R$ 的均匀球势（$r<R$ 时 $V=V_0$，$r>R$ 时 $V=0$）在低能极限 $kR\ll1$ 下的弹性截面，并说明 $f_B$ 为何与角度无关。

??? note "习题答案"
    **1.** 由定理 2.1，

    $$\sigma_{\rm el}=\frac{\pi}{k^2}\Big[|\eta_0-1|^2+3|\eta_1-1|^2\Big]=\frac{\pi}{4k^2}.$$

    由定理 3.1 及 $|\eta_0|^2=\frac14$、$|\eta_1|^2=1$，

    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\Big[(1-\operatorname{Re}\eta_0)+3(1-\operatorname{Re}\eta_1)\Big]=\frac{\pi}{k^2},\qquad \sigma_{\rm inel}=\frac{\pi}{k^2}\Big[(1-\tfrac14)+3(1-1)\Big]=\frac{3\pi}{4k^2}.$$

    三者满足 $\sigma_{\rm tot}=\sigma_{\rm el}+\sigma_{\rm inel}$。

    **2.** 由定理 4.1，$f_B(q)=-\frac{2mV_0}{\hbar^2q}\int_0^Rr\sin(qr)\,\mathrm{d}r$，分部积分得

    $$f_B(q)=-\frac{2mV_0}{\hbar^2q^3}\big(\sin qR-qR\cos qR\big).$$

    $qR\ll1$ 时 $\sin qR\simeq qR-(qR)^3/6$、$qR\cos qR\simeq qR-(qR)^3/2$，括号内为 $(qR)^3/3$，故 $f_B\simeq-\frac{2mV_0R^3}{3\hbar^2}$ 与角度无关，弹性截面为

    $$\sigma_{\rm el}=4\pi|f_B|^2=\frac{16\pi m^2V_0^2R^6}{9\hbar^4}.$$

    注意第一 Born 振幅为实数，这里给出的是弹性截面的最低阶估计。

## 相关页面

- 概览：[定态微扰与散射](perturbation-scattering.md)——本页所属三页的总览与共用记号。
- 数学工具：[特殊函数](../../math/math-physics/special-functions.md)——Legendre 多项式、球谐函数与 Bessel 函数。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
