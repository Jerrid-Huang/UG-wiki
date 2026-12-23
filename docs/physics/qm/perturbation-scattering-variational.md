# 变分法

微扰论要求有一个可解的部分和一个小参数，遇到强耦合或没有小参数的问题便不能使用。变分法只用一条不等式：任何允许的试探态上能量的期望值都不低于基态能量，因此对试探态极小化就得到基态能量的上界。本页从能量泛函与变分原理出发，说明试探函数的选取、驻值条件与误差量级，并把参数族推广为基组线性组合的 Ritz 法。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的谱分解与期望值；[定态微扰：非简并与简并](perturbation-scattering-stationary.md) 中的展开条件与矩阵元。

    后续：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md) 中的标度变分与氦原子；[散射截面与分波分析](perturbation-scattering-cross-section.md) 中的连续谱近似。

## 1. 能量泛函与变分原理

变分法的对象是态到能量的映射。给定哈密顿量 $H$，每个非零试探态 $|\phi\rangle$ 给出一个能量期望值；把这个对应写成泛函，求基态能量就变成求泛函的极小值。

!!! abstract "定义 1.1（能量泛函）"
    设 $H$ 为厄米算符、有下界，$|\phi\rangle$ 为 $H$ 的定义域 $\mathcal D(H)$ 内任一非零态。定义**能量泛函**（energy functional）

    $$E[\phi]=\frac{\langle\phi|H|\phi\rangle}{\langle\phi|\phi\rangle}.$$

    右端称为 **Rayleigh 商**（Rayleigh quotient）；把 $|\phi\rangle$ 换成 $c|\phi\rangle$（$c\ne0$）时分子分母同乘 $|c|^2$，故 $E[\phi]$ 与归一化无关，$|\phi\rangle$ 不必预先归一化。

$E[\phi]$ 就是 $H$ 在归一化后的试探态上的期望值。下面这条 **变分原理**（variational principle）把期望值用到尚未解出的基态上，并给出误差方向。

!!! abstract "定理 1.1（变分原理）"
    设 $H$ 厄米、有下界，谱离散，基态能量为 $E_0$，基态本征子空间为 $\mathcal G_0$。则对一切非零 $|\phi\rangle\in\mathcal D(H)$，

    $$E[\phi]\ge E_0,$$

    等号成立当且仅当 $|\phi\rangle\in\mathcal G_0$。

??? note "证明"
    **要证**：$E[\phi]\ge E_0$，且等号成立当且仅当 $|\phi\rangle$ 属于基态本征子空间 $\mathcal G_0$。

    **已知**：$H|n\rangle=E_n|n\rangle$，$\{|n\rangle\}$ 为完备正交归一基，$E_0\le E_1\le\cdots$；$|\phi\rangle=\sum_n c_n|n\rangle$，$c_n=\langle n|\phi\rangle$。

    **第一步（按本征基展开）**：分子与分母分别化为

    $$E[\phi]=\frac{\sum_nE_n|c_n|^2}{\sum_n|c_n|^2}.$$

    这是以 $|c_n|^2$ 为权重的 $E_n$ 加权平均，减去最小值 $E_0$ 后

    $$E[\phi]-E_0=\frac{\sum_n(E_n-E_0)|c_n|^2}{\sum_n|c_n|^2}\ge0.$$

    **第二步（识别等号条件）**：上式每一项非负，和为零当且仅当每个满足 $E_n>E_0$ 的 $n$ 都有 $c_n=0$，即 $|\phi\rangle$ 只含基态分量，$|\phi\rangle\in\mathcal G_0$。

    **第三步（反向验证）**：若 $|\phi\rangle\in\mathcal G_0$，则分子为 $E_0\sum_n|c_n|^2$、分母为 $\sum_n|c_n|^2$，泛函值恰为 $E_0$；结合第一步即得充要性。

    **结论**：任何试探态的能量都是基态能量的上界，且只有基态本身取到等号。$\square$

不等式方向是变分法的核心：算出的能量只能高于基态能量，若低于则应检查试探态是否满足边界条件或计算是否出错。使用定理 1.1 时，**试探函数**（trial function）必须属于 $H$ 的定义域：平方可积、满足问题给定的边界条件（无限深势阱两端为零、束缚态在无穷远衰减），并与目标态有相同的对称性；归一化可由泛函本身约去，通常把试探函数归一化后再代入，使其读作期望值。

## 2. 试探函数的选取与标度变分

实用计算先要选一个含参数的试探函数族。好的试探函数应满足边界与对称性，具有正确的节点数，并在势的特殊点附近保留真实波函数的特征：高斯型 $e^{-ar^2}$（$a>0$ 为宽度参数）适合囚禁势的无节点基态，指数型 $e^{-r/a}$ 适合库仑势，因为后者保留了 $r=0$ 的尖点与 $r\to\infty$ 的指数尾。

设质量为 $m$ 的单粒子 $H=T+V$（$T$ 为动能算符），$|\phi\rangle$ 归一化，记 $T[\phi]=\langle\phi|T|\phi\rangle$、$V[\phi]=\langle\phi|V|\phi\rangle$，则 $E[\phi]=T[\phi]+V[\phi]$。对于库仑型势，尺寸可以单独优化，这就是标度变分。

!!! abstract "定理 2.1（标度变分）"
    设 $|\phi\rangle$ 为归一化试探态，三维波函数为 $\phi(\boldsymbol r)$。对 $\lambda>0$ 定义标度族

    $$\phi_\lambda(\boldsymbol r)=\lambda^{3/2}\phi(\lambda\boldsymbol r).$$

    若 $V(\boldsymbol r)=-C/r$（$C>0$）且 $T[\phi]>0$，则 $\phi_\lambda$ 仍归一化，且

    $$E[\phi_\lambda]=\lambda^2T[\phi]+\lambda V[\phi],\qquad \min_{\lambda>0}E[\phi_\lambda]=-\frac{V[\phi]^2}{4T[\phi]},$$

    极小点为 $\lambda_*=-V[\phi]/(2T[\phi])$。

??? note "推导"
    **要证**：标度变换使动能期望值乘 $\lambda^2$、库仑势期望值乘 $\lambda$，再对 $\lambda$ 求极小。

    **已知**：$\phi$ 归一化；$\phi_\lambda$ 的定义如上；$H=T-C/r$，$C>0$；$T[\phi]$、$V[\phi]$ 为 $|\phi\rangle$ 上的期望值。

    **第一步（归一化与动能）**：换元 $\boldsymbol u=\lambda\boldsymbol r$ 得

    $$\int|\phi_\lambda|^2\,\mathrm{d}^3r=\lambda^3\int|\phi(\lambda\boldsymbol r)|^2\,\mathrm{d}^3r=\int|\phi(\boldsymbol u)|^2\,\mathrm{d}^3u=1.$$

    又 $\nabla\phi_\lambda=\lambda^{5/2}(\nabla\phi)(\lambda\boldsymbol r)$，故

    $$T[\phi_\lambda]=\frac{\hbar^2}{2m}\lambda^5\int|(\nabla\phi)(\lambda\boldsymbol r)|^2\,\mathrm{d}^3r=\lambda^2T[\phi].$$

    **第二步（势能与泛函）**：同样换元，$1/r=\lambda/u$，故

    $$V[\phi_\lambda]=\int\lambda^3|\phi(\lambda\boldsymbol r)|^2\Big(-\frac{C}{r}\Big)\mathrm{d}^3r=\lambda\int|\phi(\boldsymbol u)|^2\Big(-\frac{C}{u}\Big)\mathrm{d}^3u=\lambda V[\phi].$$

    由归一化，$E[\phi_\lambda]=\lambda^2T[\phi]+\lambda V[\phi]$。

    **第三步（极小化）**：$V[\phi]<0$，令 $\mathrm{d}E/\mathrm{d}\lambda=2\lambda T[\phi]+V[\phi]=0$ 得 $\lambda_*=-V[\phi]/(2T[\phi])$；二阶导数 $2T[\phi]>0$，故为极小点。代回

    $$\min_{\lambda>0}E[\phi_\lambda]=\lambda_*^2T[\phi]+\lambda_*V[\phi]=-\frac{V[\phi]^2}{4T[\phi]}.$$

    **结论**：标度变分把尺寸优化化为一个显式极小值，能量仍不低于真实基态能量。$\square$

标度变分只优化尺寸，不改变形状：它无法弥补试探函数在尖点、节点或渐近尾上的错误。若试探函数取成与氢原子基态同形状的指数函数，标度后能量等于精确基态能量；高斯函数缺少尖点与指数尾，最优标度下仍给出偏高的上界。

## 3. 驻值条件与误差量级

变分原理只刻画极小值。把极小放宽为驻值，泛函的驻点覆盖全部本征态；这既说明定态方程是变分方程，也给出能量误差的阶。

!!! abstract "定理 3.1（驻值条件）"
    设 $H$ 厄米，$E[\phi]$ 为定义 1.1 的能量泛函。则 $E[\phi]$ 在非零 $|\phi\rangle$ 处对一切变分 $|\delta\phi\rangle$ 取驻值，当且仅当

    $$\big(H-E[\phi]\big)|\phi\rangle=0,$$

    即 $|\phi\rangle$ 是 $H$ 的本征态，驻值就是对应的本征值。

??? note "证明"
    **要证**：一阶变分对一切 $|\delta\phi\rangle$ 为零，当且仅当 $\big(H-E[\phi]\big)|\phi\rangle=0$。

    **已知**：$H$ 厄米；$E[\phi]=N/D$，其中 $N=\langle\phi|H|\phi\rangle$、$D=\langle\phi|\phi\rangle>0$；$E[\phi]$ 为实数。

    **第一步（分子分母的一阶变分）**：令 $|\phi\rangle\to|\phi\rangle+|\delta\phi\rangle$，保留一阶项，

    $$\delta N=\langle\delta\phi|H|\phi\rangle+\langle\phi|H|\delta\phi\rangle,\qquad \delta D=\langle\delta\phi|\phi\rangle+\langle\phi|\delta\phi\rangle.$$

    **第二步（商法则与厄米性）**：由 $\delta E=(\delta N-E[\phi]\delta D)/D$ 及 $H$ 的厄米性，

    $$\delta E=\frac{\langle\delta\phi|(H-E[\phi])|\phi\rangle+\langle\phi|(H-E[\phi])|\delta\phi\rangle}{D}=\frac{2\operatorname{Re}\langle\delta\phi|(H-E[\phi])|\phi\rangle}{D}.$$

    **第三步（读出驻值条件）**：上式对任意 $|\delta\phi\rangle$ 为零，当且仅当 $\big(H-E[\phi]\big)|\phi\rangle=0$；反之，本征态满足此式，故一阶变分必为零。

    **结论**：能量泛函的驻点正是 $H$ 的本征态，驻值就是相应本征值。$\square$

只有基态是极小点，其余本征态只是驻点；因此要把变分用于激发态，必须约束试探态与低能态正交，否则极小化会落回基态。

!!! abstract "命题 3.1（能量误差的二阶性）"
    设 $|0\rangle$ 为归一化非简并基态，$H|0\rangle=E_0|0\rangle$。取 $|\phi\rangle=|0\rangle+|\delta\rangle$，其中 $\langle0|\delta\rangle=0$。则（$\|\delta\|^2=\langle\delta|\delta\rangle$）

    $$E[\phi]-E_0=\frac{\langle\delta|H-E_0|\delta\rangle}{1+\langle\delta|\delta\rangle}=O\big(\|\delta\|^2\big),$$

    即波函数误差为一阶时，能量误差为二阶。

??? note "证明"
    **要证**：$E[\phi]-E_0$ 的分子只含 $|\delta\rangle$ 的二阶项，分母为 $1+\langle\delta|\delta\rangle$。

    **已知**：$H|0\rangle=E_0|0\rangle$、$\langle0|\delta\rangle=0$；$H$ 厄米；$|\phi\rangle$ 未归一化，能量仍由 Rayleigh 商给出。

    **第一步（展开分子）**：交叉项因 $\langle0|\delta\rangle=0$ 消失，

    $$\langle\phi|H|\phi\rangle=E_0+\langle\delta|H|\delta\rangle.$$

    **第二步（减去基态能量）**：分母 $\langle\phi|\phi\rangle=1+\langle\delta|\delta\rangle$，故

    $$E[\phi]-E_0=\frac{E_0+\langle\delta|H|\delta\rangle}{1+\langle\delta|\delta\rangle}-E_0=\frac{\langle\delta|(H-E_0)|\delta\rangle}{1+\langle\delta|\delta\rangle}.$$

    **第三步（判断阶数）**：分子是 $\|\delta\|$ 的二阶量，分母趋于 $1$，故能量误差为 $O(\|\delta\|^2)$。

    **结论**：能量对波函数误差不敏感；一阶态误差只造成二阶能量误差。$\square$

能量接近真值不保证波函数处处接近真值；求跃迁矩阵元等一阶量时，不能只用能量误差判断波函数的精度。

## 4. 线性 Ritz 法与基组

参数变分只调少数参数；更系统的 **Ritz 法**（Ritz method）把试探态限制在一个有限维基底子空间（基组，basis set）里。设 $\{\chi_i\}_{i=1}^M$ 为线性无关基函数，它们不必正交，但必须属于 $H$ 的定义域。记

$$S_{ij}=\langle\chi_i|\chi_j\rangle,\qquad H_{ij}=\langle\chi_i|H|\chi_j\rangle,$$

并令 $|\phi\rangle=\sum_{i=1}^M c_i|\chi_i\rangle$，$c=(c_1,\dots,c_M)^{\mathsf T}\ne0$。

!!! abstract "定理 4.1（线性 Ritz 方程）"
    在上述记号下，若基函数线性无关，则 $S$ 正定，且 $E[\phi]$ 的驻值由广义本征方程

    $$Hc=ESc$$

    给出。该问题有 $M$ 个实本征值，最小本征值不小于基态能量 $E_0$。

??? note "推导"
    **要证**：把 $|\phi\rangle=\sum_ic_i|\chi_i\rangle$ 代入 $E[\phi]$，由驻值条件得到 $Hc=ESc$，并说明本征值的实性与上界。

    **已知**：$S_{ij}=\langle\chi_i|\chi_j\rangle$、$H_{ij}=\langle\chi_i|H|\chi_j\rangle$；$\{\chi_i\}$ 线性无关使 $S$ 正定；$c\ne0$；$H$ 厄米。

    **第一步（写成矩阵）**：分子 $\langle\phi|H|\phi\rangle=c^\dagger Hc$，分母 $\langle\phi|\phi\rangle=c^\dagger Sc$，故

    $$E[\phi]=\frac{c^\dagger Hc}{c^\dagger Sc}.$$

    **第二步（对系数变分）**：令 $c\to c+\delta c$，驻值条件等价于

    $$\delta c^\dagger(Hc-ESc)+(Hc-ESc)^\dagger\delta c=0.$$

    由于左端是实数，它对任意 $\delta c^\dagger$ 为零当且仅当 $Hc=ESc$。

    **第三步（实性与上界）**：$S$ 正定，令 $d=S^{1/2}c$，方程化为

    $$\big(S^{-1/2}HS^{-1/2}\big)d=Ed.$$

    中间矩阵厄米，故本征值全为实数；每个本征向量对应一个合法试探态，由定理 1.1 其能量不小于 $E_0$，所以最小本征值也不小于 $E_0$。

    **结论**：线性变分归结为广义本征值问题；基组越大，最小本征值越接近 $E_0$。$\square$

当基组逐次扩大（保留旧基函数）时，Ritz 最小本征值单调不增且以 $E_0$ 为下界；若基组在 $H$ 的定义域内完备，最小本征值收敛到 $E_0$。若参数族或基组包含精确基态，则极小值就是 $E_0$。常用基组有原子轨道、高斯函数与平面波；代价是矩阵维数与计算量随 $M$ 增长。激发态应在与低能态正交的子空间内做 Ritz，否则单个试探态只能保证基态上界。

## 5. 适用边界与近似分工

变分法没有小参数，因此不存在按小参数展开的阶数；它的近似来自试探空间的限制。精度由试探态与真实基态的距离决定：能量误差二阶于波函数误差（命题 3.1），基组不完备或试探函数缺少尖点、节点、指数尾时，误差没有统一的阶数估计。

适用条件是 $H$ 厄米、有下界，试探函数属于 $H$ 的定义域并满足边界条件，Ritz 基函数线性无关（$S$ 正定）。若试探函数破坏边界条件或对称性，泛函可能不再是基态能量的上界；若 $H$ 没有下界，则基态不存在，上界命题失去意义。激发态若不做正交约束，得到的仍只是基态上界。

与微扰论的分工可以这样核对：设 $H=H_0+\lambda H_1$（$|\lambda|$ 为小参数），$H_0|0\rangle=E_0^{(0)}|0\rangle$，$|0\rangle$ 归一化；取 $|0\rangle$ 为试探态，得 $E[|0\rangle]=E_0^{(0)}+\lambda\langle0|H_1|0\rangle$，正是微扰的一阶能量，而 $\lambda^2$ 阶修正 $E_0^{(2)}\le0$ 保证其位于精确基态能量上方，差值从 $O(\lambda^2)$ 开始。微扰需要小参数、本身没有误差方向；变分不需要小参数、给出可靠上界，但依赖试探函数的选择。

## 例题

!!! example "例 1（无限深势阱的三角试探函数）"
    宽为 $L$ 的一维无限深势阱中粒子质量为 $m$，精确基态能量 $E_1=\frac{\pi^2\hbar^2}{2mL^2}$。取试探函数 $\phi(x)=x(L-x)$（$0<x<L$，势阱外取零），求 $E[\phi]$ 并估计误差。

??? note "解答"
    试探函数在两端为零，满足边界条件；它未归一化，但 Rayleigh 商会约去归一化因子。分部积分没有边界项，故

    $$E[\phi]=\frac{\hbar^2}{2m}\frac{\int_0^L|\phi'(x)|^2\,\mathrm{d}x}{\int_0^L|\phi(x)|^2\,\mathrm{d}x}.$$

    $\phi'(x)=L-2x$，两个积分都是多项式积分：

    $$\int_0^L(L-2x)^2\,\mathrm{d}x=\frac{L^3}{3},\qquad \int_0^Lx^2(L-x)^2\,\mathrm{d}x=\frac{L^5}{30}.$$

    代回得

    $$E[\phi]=\frac{\hbar^2}{2m}\cdot\frac{L^3/3}{L^5/30}=\frac{5\hbar^2}{mL^2}=\frac{10}{\pi^2}E_1\simeq1.013E_1.$$

    上界只比精确值高约 $1.3\%$，与定理 1.1 的方向一致。

!!! example "例 2（高斯试探函数估计氢原子基态）"
    氢原子中电子质量为 $m_e$，势能 $V(r)=-\frac{e^2}{4\pi\varepsilon_0r}$，$a_0=\frac{4\pi\varepsilon_0\hbar^2}{m_ee^2}$。取未归一化试探波函数 $\psi(\boldsymbol r)=e^{-\lambda r^2}$（$\lambda>0$），求基态能量的变分上界并对 $\lambda$ 极小化。

??? note "解答"
    归一化积分

    $$\int|\psi|^2\,\mathrm{d}^3r=4\pi\int_0^\infty r^2e^{-2\lambda r^2}\,\mathrm{d}r=\left(\frac{\pi}{2\lambda}\right)^{3/2}.$$

    归一化后，$\psi$ 是三个一维高斯的乘积，每个方向 $\langle p_i^2\rangle=\hbar^2\lambda$，故 $\langle T\rangle=3\hbar^2\lambda/(2m_e)$。又 $\int_0^\infty re^{-2\lambda r^2}\,\mathrm{d}r=1/(4\lambda)$，故

    $$\langle1/r\rangle=\frac{4\pi}{\langle\psi|\psi\rangle}\cdot\frac{1}{4\lambda}=2\sqrt{\frac{2\lambda}{\pi}},\qquad \langle V\rangle=-\frac{e^2}{4\pi\varepsilon_0}\,2\sqrt{\frac{2\lambda}{\pi}}.$$

    于是

    $$E(\lambda)=\frac{3\hbar^2\lambda}{2m_e}-\frac{e^2}{4\pi\varepsilon_0}\,2\sqrt{\frac{2\lambda}{\pi}}.$$

    令 $\mathrm{d}E/\mathrm{d}\lambda=0$，得

    $$\lambda_*=\frac{8}{9\pi a_0^2},\qquad E_{\min}=-\frac{4}{3\pi}\frac{e^2}{4\pi\varepsilon_0a_0}\simeq-11.55\ \mathrm{eV}.$$

    精确基态能量为 $-\frac{e^2}{8\pi\varepsilon_0a_0}\simeq-13.6\ \mathrm{eV}$，变分上界高约 $15\%$。误差来自高斯函数在 $r=0$ 缺少尖点、在 $r\to\infty$ 衰减过快；标度变分能确定最优尺度，却不能修正这个形状误差。

## 习题

1. 取试探函数 $\phi_a(x)=\left(\frac{2a}{\pi}\right)^{1/4}e^{-ax^2}$ 估计一维谐振子 $H=\frac{p^2}{2m}+\frac12m\omega^2x^2$ 的基态能量；对 $a$ 极小化并说明结果。
2. 设 $H=H_0+\lambda H_1$，$|0\rangle$ 是 $H_0$ 的归一化非简并基态，$H_0|0\rangle=E_0^{(0)}|0\rangle$。把 $|0\rangle$ 当作试探态，求 $E[|0\rangle]$；再用二阶微扰修正 $E_0^{(2)}\le0$ 说明它与精确基态能量之差为 $O(\lambda^2)$ 且方向正确。

??? note "习题答案"
    **1.** 对 $\phi_a$ 计算 $\langle p^2\rangle=\hbar^2a$、$\langle x^2\rangle=1/(4a)$，得

    $$E(a)=\frac{\hbar^2a}{2m}+\frac{m\omega^2}{8a}.$$

    令 $\mathrm{d}E/\mathrm{d}a=0$ 得 $a_*=m\omega/(2\hbar)$，代回得 $E_{\min}=\frac12\hbar\omega$，恰为精确基态能量，因为该高斯族包含谐振子基态。

    **2.** 由归一化与 $H_0|0\rangle=E_0^{(0)}|0\rangle$，

    $$E[|0\rangle]=\langle0|H_0+\lambda H_1|0\rangle=E_0^{(0)}+\lambda E_0^{(1)},\qquad E_0^{(1)}=\langle0|H_1|0\rangle.$$

    精确能量为 $E_0\simeq E_0^{(0)}+\lambda E_0^{(1)}+\lambda^2E_0^{(2)}$（误差 $O(\lambda^3)$），其中

    $$E_0^{(2)}=\sum_{m\ne0}\frac{|\langle m|H_1|0\rangle|^2}{E_0^{(0)}-E_m^{(0)}}\le0,$$

    故 $E[|0\rangle]-E_0\simeq-\lambda^2E_0^{(2)}\ge0$（误差 $O(\lambda^3)$）：试探态给出上界，差值从 $O(\lambda^2)$ 开始。

## 相关页面

- 概览：[定态微扰与散射](perturbation-scattering.md)——本页所属三页的总览。
- 下一个主题：[散射截面与分波分析](perturbation-scattering-cross-section.md)——连续谱的近似。
- 同一主题扩展：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)——标度变分、氦原子与 WKB。
- 前置：[形式体系与态矢量](formalism.md)——谱分解与期望值。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
