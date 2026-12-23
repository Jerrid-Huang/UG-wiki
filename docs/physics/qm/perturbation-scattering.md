# 定态微扰与散射

精确可解的量子力学问题很少：束缚态通常只能逐阶逼近，连续谱问题则要把「入射—相互作用—出射」翻译成截面。本页是这条主线的总览：三张子页依次处理离散谱的微扰展开、离散谱的变分上界，以及连续谱的分波展开与 Born 近似。

三页共用同一套语言：把哈密顿量拆成可解部分与修正，用矩阵元组织能级与相空间上的求和。上一站[角动量与对称性](angular-momentum.md)给出了本征态与球谐函数；后续的[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)把变分与半经典展开放到更一般的框架，含时问题则由[含时微扰与量子跃迁](time-dependent-perturbation.md)处理。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md)的本征值问题、正交归一基与谱分解；[角动量与对称性](angular-momentum.md)的球谐函数与多重态。

    后续：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)中的 WKB 与绝热近似；[含时微扰与量子跃迁](time-dependent-perturbation.md)中的跃迁速率与费米黄金规则。

## 本页内容

三页共用一套记号，统一约定见后文「记号约定」：$H_0$ 为未微扰哈密顿量，$H_1$ 记微扰、$\lambda$ 为展开小参数；$|n\rangle$ 与 $E_n^{(0)}$ 记 $H_0$ 的本征态与能级，$\eta_l$ 记第 $l$ 分波的出射振幅，$f(k,\theta)$ 记散射振幅（$k$ 为入射波数、$\theta$ 为散射角）。按表格顺序阅读，正好完成「离散展开—变分上界—连续散射」三步。

| 页面 | 回答什么问题 |
| :--- | :--- |
| [定态微扰：非简并与简并](perturbation-scattering-stationary.md) | 一阶与二阶公式；简并子空间对角化；有效矩阵与久期方程 |
| [变分法](perturbation-scattering-variational.md) | 能量泛函与上界；驻值条件；标度变分与 Ritz 法 |
| [散射截面与分波分析](perturbation-scattering-cross-section.md) | 散射振幅与截面；分波与相移；光学定理与 Born 近似 |

## 两条主线

前两张子页都在离散谱上工作，第三张子页换到连续谱。三页的共同枢纽是矩阵元：微扰页用未微扰能级差作分母，散射页在连续谱上把同一个矩阵元积成振幅；变分页则绕开分母，只问「任意试探态的能量不低于基态」。微扰的展开参数是矩阵元与能级差的比值，变分的误差来自试探态与真实基态的范数距离，散射的展开参数是势在相互作用区造成的波函数扭曲。

第一张子页先把能级按非简并处理。若无量纲比值

$$\eta=\max_{m\ne n}\frac{|\lambda\langle m|H_1|n\rangle|}{|E_n^{(0)}-E_m^{(0)}|}$$

足够小，一阶修正是 $H_1$ 在未微扰态上的期望值，二阶修正是一阶态以外各态耦合模方的加权求和：

$$E_n^{(1)}=\langle n|H_1|n\rangle,\qquad E_n^{(2)}=\sum_{m\ne n}\frac{|\langle m|H_1|n\rangle|^2}{E_n^{(0)}-E_m^{(0)}}.$$

基态的所有分母都为负，所以 $E_0^{(2)}\le0$、二阶修正只会把基态推低；若 $H_0$ 有 $d$ 重简并，分母会出现零，必须先在 $d$ 维子空间 $\mathcal D$ 内对角化 $PH_1P$，由本征值读出的一阶分裂解除简并。若 $PH_1P=0$，一阶分裂为零，简并要到二阶才由外部耦合生成的有效矩阵 $W$ 解除。

第二张子页不要求小参数。设基态能量为 $E_0$，对任意非零试探态，Rayleigh 商满足

$$E[\phi]=\frac{\langle\phi|H|\phi\rangle}{\langle\phi|\phi\rangle}\ge E_0,$$

等号当且仅当试探态属于基态本征子空间 $\mathcal G_0$。把极小放宽为驻值，条件 $(H-E[\phi])|\phi\rangle=0$ 说明定态方程就是变分方程；态误差为一阶时能量误差只有二阶，

$$E[\phi]-E_0=\frac{\langle\delta|H-E_0|\delta\rangle}{1+\langle\delta|\delta\rangle}=O\bigl(\|\delta\|^2\bigr),$$

所以变分给出的能量往往比波函数本身可靠。把试探态限制为 $M$ 个基函数的线性组合，驻值条件化为广义本征方程 $Hc=ESc$，其最小本征值就是基态上界（$S$ 为基函数的重叠矩阵，$c$ 为系数列向量）；标度变分则用一个尺寸参数优化库仑型势的试探函数。

第三张子页把离散求和换成连续谱的渐近形式。中心势下每个分波各自独立，散射振幅只用一串分波出射振幅 $\eta_l$ 就能完全表示：

$$f(k,\theta)=\frac{1}{2\mathrm ik}\sum_{l=0}^{\infty}(2l+1)(\eta_l-1)P_l(\cos\theta).$$

总截面把弹性与非弹性部分加起来，用前向振幅的虚部就能读出（光学定理）：

$$\sigma_{\mathrm{tot}}=\frac{4\pi}{k}\operatorname{Im}f(k,0).$$

式中 $P_l$ 为 Legendre 多项式；纯弹性时 $\eta_l=e^{2\mathrm i\delta_l}$ 由相移 $\delta_l$ 给出，弹性截面是 $|\eta_l-1|^2$ 的加权和；低能 $ka\ll1$ 时只需保留 $l=0$ 的 $s$ 波，高能时参与的分波增多、求和变慢，此时更适合用 Born 近似：把散射态换成一阶修正的平面波。

Born 近似把势的一阶迭代当作散射振幅 $f_B$：

$$f_B(\boldsymbol k',\boldsymbol k)=-\frac{m}{2\pi\hbar^2}\int e^{\mathrm i(\boldsymbol k-\boldsymbol k')\cdot\boldsymbol r}V(\boldsymbol r)\,\mathrm d^3r.$$

它正是势的傅里叶变换，中心势下只依赖动量转移的大小 $q=|\boldsymbol k-\boldsymbol k'|=2k\sin(\theta/2)$；适用条件是相互作用足够弱，低能判据要求 $\left|\frac{2m}{\hbar^2}\int_0^\infty rV(r)\,\mathrm dr\right|\ll1$，高能时 $1/k$ 因子与振荡使近似通常变好，但强短程排斥芯会使傅里叶变换失效。微扰与散射在这里接上：同一个矩阵元在离散谱里是 $E_n^{(1)}$ 中的期望值，在连续谱里是 $f_B$ 中的傅里叶积分。

三页各自给出一种把无穷维问题截成有限维的手段：微扰在简并子空间内对 $d\times d$ 矩阵对角化，变分在 $M$ 维基组内解 $Hc=ESc$，分波在 $ka\ll1$ 时只保留 $l=0$ 一项（权重 $2l+1=1$）。三种截断分别用同一个问题检查：微扰看 $\eta\ll1$，变分看试探族是否包含精确基态，分波与 Born 看 $ka$ 与判据。在各自的极限上三页都回到无需近似的结论：$\lambda\to0$ 回到 $E_n^{(0)}$，试探族含精确基态时 $E[\phi]=E_0$，$ka\ll1$ 时散射只剩 $s$ 波、总截面满足光学定理对前向振幅的约束。

## 记号约定

- 微扰：$H=H_0+\lambda H_1$，$H_0|n\rangle=E_n^{(0)}|n\rangle$；$E_n^{(k)}$ 与 $|n^{(k)}\rangle$ 按 $\lambda$ 的幂编号（$k\ge1$），中间归一化取 $\langle n|n^{(k)}\rangle=0$；$\lambda$ 是形式小参数，判据为上面的无量纲比值 $\eta$。
- 简并与有效矩阵：$\mathcal D$ 为 $d$ 维简并（或近简并）子空间，$P$ 为到 $\mathcal D$ 的投影算子，$Q=I-P$，$\Delta E=E-E_D$，$E_D$ 为相应的未微扰参考能级；$W$ 是 $\mathcal D$ 上的有效矩阵，二阶项分母为 $E_D-E_\mu$。
- 变分：$E[\phi]$ 为能量泛函（Rayleigh 商），$\mathcal G_0$ 为基态本征子空间；$S_{ij}=\langle\chi_i|\chi_j\rangle$、$H_{ij}=\langle\chi_i|H|\chi_j\rangle$，试探态 $|\phi\rangle=\sum_i c_i|\chi_i\rangle$，$c$ 为系数列向量。
- 散射：$k$ 为入射波数，$\theta$ 为散射角，$\boldsymbol k'=k\hat{\boldsymbol r}$ 为出射波矢（$\hat{\boldsymbol r}$ 为出射方向单位矢量），$\boldsymbol q=\boldsymbol k-\boldsymbol k'$；$f(k,\theta)$ 为散射振幅，$\mathrm d\sigma/\mathrm d\Omega=|f|^2$，$\sigma_{\mathrm{el}}$ 与 $\sigma_{\mathrm{tot}}$ 为弹性与总截面。
- 相移与量纲：纯弹性时 $\eta_l=e^{2\mathrm i\delta_l}$，$\delta_l$ 为第 $l$ 分波相移，有非弹性过程时只要求 $|\eta_l|\le1$；$E_n^{(k)}$ 与 $W$ 为能量，$f$ 为长度，截面为面积，$\eta_l$、$\delta_l$ 与 $ka$ 无量纲；全页用 SI 并显式保留 $\hbar$。

## 例题

!!! example "例 1（同一个高斯势的三种读法）"
    设三维各向同性谐振子 $H_0=\frac{\boldsymbol p^2}{2m}+\frac12m\omega^2r^2$ 的基态非简并，$r=|\boldsymbol r|$；取短程势 $V_{\mathrm G}(r)=V_0e^{-r^2/a^2}$（$V_0>0$），记 $\alpha=m\omega/\hbar$。(1) 把 $\lambda V_{\mathrm G}$ 当作微扰 $H_1$，用一阶公式求基态能量移动；(2) 以未微扰基态为试探态，说明它给出精确基态能量的上界，并用二阶修正的符号核对偏差的阶；(3) 把 $V_{\mathrm G}$ 单独作为自由粒子的散射势，求第一 Born 振幅与总截面，核对 $ka\ll1$ 时退化为 $s$ 波结果。

??? note "解答"
    **（1）** 由[定态微扰：非简并与简并](perturbation-scattering-stationary.md)的定理 1.1，$E_0^{(1)}=\langle0|V_{\mathrm G}|0\rangle$。三维谐振子基态的波函数与概率密度为

    $$\psi_0(\boldsymbol r)=\left(\frac{\alpha}{\pi}\right)^{3/4}e^{-\alpha r^2/2},\qquad |\psi_0(\boldsymbol r)|^2=\left(\frac{\alpha}{\pi}\right)^{3/2}e^{-\alpha r^2}.$$

    代入高斯积分，

    $$E_0^{(1)}=V_0\int|\psi_0(\boldsymbol r)|^2e^{-r^2/a^2}\,\mathrm d^3r=V_0\left(1+\frac{\hbar}{m\omega a^2}\right)^{-3/2},$$

    故 $E_0\simeq E_0^{(0)}+\lambda V_0\left(1+\frac{\hbar}{m\omega a^2}\right)^{-3/2}$（误差 $O(\lambda^2)$），其中 $\hbar/(m\omega a^2)$ 无量纲。

    **（2）** 由[变分法](perturbation-scattering-variational.md)的定理 1.1，归一化的 $\psi_0$ 满足 $E[\psi_0]=E_0^{(0)}+\lambda E_0^{(1)}$，而精确基态能量 $E_{\mathrm{exact}}$ 由微扰的定理 1.1 给出：

    $$E_{\mathrm{exact}}=E_0^{(0)}+\lambda E_0^{(1)}+\lambda^2E_0^{(2)}+O(\lambda^3),\qquad E_0^{(2)}=\sum_{m\ne0}\frac{|\langle m|V_{\mathrm G}|0\rangle|^2}{E_0^{(0)}-E_m^{(0)}}\le0,$$

    所以

    $$E[\psi_0]-E_{\mathrm{exact}}=-\lambda^2E_0^{(2)}+O(\lambda^3)\ge0,$$

    上界方向与定理 1.1 一致。试探态与精确基态的差为 $O(\lambda)$，由[变分法](perturbation-scattering-variational.md)的命题 3.1，能量差从 $O(\lambda^2)$ 开始。

    **（3）** 由[散射截面与分波分析](perturbation-scattering-cross-section.md)的定理 4.1，取 $\boldsymbol q=\boldsymbol k-\boldsymbol k'$、$q=2k\sin(\theta/2)$，

    $$f_B(\theta)=-\frac{m}{2\pi\hbar^2}\int e^{\mathrm i\boldsymbol q\cdot\boldsymbol r}V_{\mathrm G}(r)\,\mathrm d^3r.$$

    高斯积分给出 $\int e^{\mathrm i\boldsymbol q\cdot\boldsymbol r}e^{-r^2/a^2}\,\mathrm d^3r=\pi^{3/2}a^3e^{-q^2a^2/4}$，故

    $$f_B(\theta)=-\frac{mV_0\sqrt{\pi}\,a^3}{2\hbar^2}e^{-q^2a^2/4},\qquad \frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{m^2V_0^2\pi a^6}{4\hbar^4}e^{-q^2a^2/2}.$$

    由该页定义 1.1 的 $\sigma=\int|f|^2\,\mathrm d\Omega$ 及 $q^2=2k^2(1-\cos\theta)$，

    $$\sigma=\frac{m^2V_0^2\pi a^6}{4\hbar^4}\cdot\frac{2\pi}{k^2a^2}\left(1-e^{-2k^2a^2}\right)=\frac{\pi^2m^2V_0^2a^4}{2\hbar^4k^2}\left(1-e^{-2k^2a^2}\right).$$

    当 $ka\ll1$ 时由该页定理 2.1 的分波展开与第 5 节的低能讨论只剩 $l=0$ 的 $s$ 波，上式给出

    $$\sigma\to\frac{\pi^2m^2V_0^2a^6}{\hbar^4}=4\pi|f_B(0)|^2,$$

    与 $s$ 波结果一致。Born 近似在这里要求 $mV_0a^2/\hbar^2\ll1$（该页第 5 节低能判据）；若 $mV_0a^2/\hbar^2$ 不再是小量，这一阶估计失效。

## 相关页面

- 子页：[定态微扰：非简并与简并](perturbation-scattering-stationary.md)——微扰展开、简并子空间与有效矩阵；[变分法](perturbation-scattering-variational.md)——能量泛函、变分原理与 Ritz 法；[散射截面与分波分析](perturbation-scattering-cross-section.md)——散射振幅、分波、光学定理与 Born 近似。
- 后续：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)——变分、WKB 与绝热的系统处理；[含时微扰与量子跃迁](time-dependent-perturbation.md)——时间依赖的跃迁与费米黄金规则。
- 数学工具：[数学物理方法](../../math/math-physics/index.md)——分离变量、积分方程与 Green 函数。
- 入门图像：[氢原子与角动量](../quantum/hydrogen.md)——库仑束缚态中的微扰与变分应用；[薛定谔方程与一维定态问题](../quantum/schrodinger.md)——入门级的势垒散射。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
