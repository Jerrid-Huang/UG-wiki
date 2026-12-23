# 密度泛函理论

多电子体系的波函数依赖 $3N$ 个空间坐标与 $N$ 个自旋变量，直接数值求解薛定谔方程会遇到维数灾难。**密度泛函理论**（density functional theory，DFT）把基本变量换成三维电子密度 $\rho(\boldsymbol r)$，并用 Kohn–Sham 构造把相互作用基态映射为无相互作用辅助体系的自洽单电子方程。本页从 Thomas–Fermi 模型出发，证明 Hohenberg–Kohn 定理，得到 Kohn–Sham 方程，并讨论近似泛函的适用边界。

!!! tip "前置与后续"
    前置：[变分法](perturbation-scattering-variational.md) 的能量泛函与约束极小化。

    后续：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md) 的变分与半经典工具；[含时微扰与量子跃迁](time-dependent-perturbation.md) 的激发与跃迁。

## 1. 多电子问题与电子密度

固定原子核（Born–Oppenheimer 近似）后，$N$ 个电子体系的哈密顿量在原子单位（$\hbar=m_e=e=4\pi\varepsilon_0=1$，长度单位为 Bohr 半径 $a_0$，能量单位为 Hartree，$1\ \mathrm{Hartree}=27.21\ \mathrm{eV}$）下为

$$H=\hat T+\hat W+\sum_{i=1}^N v(\boldsymbol r_i)+V_{nn},$$

$$v(\boldsymbol r)=-\sum_A\frac{Z_A}{|\boldsymbol r-\boldsymbol R_A|},\qquad V_{nn}=\sum_{A<B}\frac{Z_AZ_B}{|\boldsymbol R_A-\boldsymbol R_B|},$$

其中 $\hat T=-\frac12\sum_{i=1}^N\nabla_i^2$ 为电子动能，$\hat W=\sum_{i<j}1/|\boldsymbol r_i-\boldsymbol r_j|$ 为电子–电子排斥，$i,j$ 标记电子，$A,B$ 标记原子核，$Z_A$ 与 $\boldsymbol R_A$ 为第 $A$ 个原子核的电荷数与位置。固定核构型后 $V_{nn}$ 为常数，以下能量泛函只计电子部分。多体波函数 $\Psi(\boldsymbol r_1,s_1,\dots,\boldsymbol r_N,s_N)$ 依赖 $3N$ 个空间坐标与自旋坐标 $s_i$；电子密度却只依赖三个空间坐标。

!!! abstract "定义 1.1（电子密度）"
    设 $\Psi(\boldsymbol r_1,s_1,\dots,\boldsymbol r_N,s_N)$ 是归一化的 $N$ 电子基态波函数，定义

    $$\rho(\boldsymbol r)=N\sum_{s_1,\dots,s_N}\int |\Psi(\boldsymbol r,s_1,\boldsymbol r_2,s_2,\dots,\boldsymbol r_N,s_N)|^2\,\mathrm d^3r_2\cdots\mathrm d^3r_N,$$

    归一化条件为 $\int\rho(\boldsymbol r)\,\mathrm d^3r=N$。

核心问题：能否只由三维函数 $\rho(\boldsymbol r)$ 决定基态及其能量，而不显式处理 $3N$ 维的 $\Psi$？

## 2. Thomas–Fermi 模型与密度变分

Thomas–Fermi 模型最早把密度当作基本变量：它假定电子可局域看成均匀的无相互作用电子气，并把均匀电子气的动能密度逐点用于非均匀体系。

!!! abstract "定义 2.1（Thomas–Fermi 能量泛函）"
    在原子单位下，对电子密度 $\rho(\boldsymbol r)$ 定义

    $$E_{TF}[\rho]=C_K\int\rho^{5/3}\,\mathrm d^3r+\int v\rho\,\mathrm d^3r+\frac12\int\!\!\int\frac{\rho(\boldsymbol r)\rho(\boldsymbol r')}{|\boldsymbol r-\boldsymbol r'|}\,\mathrm d^3r\,\mathrm d^3r',$$

    其中 $C_K=\frac{3}{10}(3\pi^2)^{2/3}$，第二项为外势能，第三项为 Hartree 能 $E_H[\rho]$。

!!! abstract "命题 2.1（Thomas–Fermi 方程）"
    在约束 $\int\rho\,\mathrm d^3r=N$ 下极小化 $E_{TF}[\rho]$，得

    $$\mu=v(\boldsymbol r)+v_H(\boldsymbol r)+\frac12\big(3\pi^2\rho(\boldsymbol r)\big)^{2/3},\qquad v_H(\boldsymbol r)=\int\frac{\rho(\boldsymbol r')}{|\boldsymbol r-\boldsymbol r'|}\,\mathrm d^3r',$$

    当 $\mu-v-v_H\ge0$ 时

    $$\rho(\boldsymbol r)=\frac{1}{3\pi^2}\Big[2\big(\mu-v(\boldsymbol r)-v_H(\boldsymbol r)\big)\Big]^{3/2},$$

    其中 $\mu$ 为粒子数约束的拉格朗日乘子。

??? note "推导"
    **要证**：约束极小化 $E_{TF}$ 给出上述 Thomas–Fermi 方程与密度表达式。

    **已知**：定义 2.1；$\int\rho\,\mathrm d^3r=N$；拉格朗日乘子 $\mu$；变分 $\delta[E_{TF}-\mu(\int\rho-N)]=0$。

    **第一步（变分三项）**：对 $\rho$ 作变分，得

    $$\frac{\delta E_{TF}}{\delta\rho}=\frac53C_K\rho^{2/3}+v+v_H=\frac12(3\pi^2\rho)^{2/3}+v+v_H.$$

    **第二步（令总变分为零）**：减去拉格朗日乘子，得 $\mu=v+v_H+\frac12(3\pi^2\rho)^{2/3}$。

    **第三步（解出密度）**：移项得 $(3\pi^2\rho)^{2/3}=2(\mu-v-v_H)$，两边取 $3/2$ 次方并除以 $3\pi^2$，即得上述密度。

    **结论**：Thomas–Fermi 方程把多体问题化为单标量场方程，其解由 $\mu-v-v_H$ 决定。$\square$

Thomas–Fermi 模型没有交换相关，不能描述原子壳层，定量效果也不理想；但它说明只用密度做变分是可行的。

## 3. Hohenberg–Kohn 定理

Thomas–Fermi 泛函只是近似。Hohenberg 与 Kohn 对真实的相互作用电子体系证明：非简并基态的密度唯一决定外势，从而决定基态的性质，问题只在于这个普适泛函的具体形式未知。

!!! abstract "定理 3.1（Hohenberg–Kohn 第一定理）"
    设外势 $v(\boldsymbol r)$ 下 $N$ 电子体系的基态非简并，密度为 $\rho(\boldsymbol r)$。则 $v(\boldsymbol r)$ 由 $\rho(\boldsymbol r)$ 唯一决定到相差一个常数；基态的所有物理性质（除整体能量零点外）都是 $\rho$ 的唯一泛函。

??? note "证明"
    **要证**：若外势 $v$ 与 $v'$ 之差不是常数，则它们非简并基态的密度不可能相同。

    **已知**：固定核构型，$V_{nn}$ 为常数；取电子哈密顿量 $H=\hat T+\hat W+\sum_i v(\boldsymbol r_i)$，$H'=\hat T+\hat W+\sum_i v'(\boldsymbol r_i)$；基态 $\Psi$、$\Psi'$ 的能量分别为 $E$、$E'$；假设两者密度同为 $\rho$；变分原理。

    **第一步（第一组不等式）**：若 $\Psi'$ 是 $H$ 的基态，由非简并性它与 $\Psi$ 成比例，于是 $H\Psi'=E\Psi'$；再由 $H'\Psi'=E'\Psi'$ 得 $(v-v')\Psi'=(E-E')\Psi'$，故 $v-v'$ 为常数，矛盾。因此 $\Psi'$ 不是 $H$ 的基态，变分原理给出严格不等式

    $$E<\langle\Psi'|H|\Psi'\rangle=E'+\int(v-v')\rho\,\mathrm d^3r.$$

    **第二步（对称的一组）**：同理 $\Psi$ 不是 $H'$ 的基态，

    $$E'<\langle\Psi|H'|\Psi\rangle=E-\int(v-v')\rho\,\mathrm d^3r.$$

    **第三步（相加取矛盾）**：两式相加得 $E+E'<E+E'$，矛盾。

    **结论**：$v$ 与 $v'$ 至多相差常数；外势确定后非简并基态确定，所以基态性质都是密度的泛函。$\square$

对可实现密度（即由某个外势的基态产生的密度），取相应的 $N$ 电子基态 $\Psi_\rho$，并定义只依赖 $\rho$ 的普适泛函与总能量泛函：

$$F[\rho]=\langle\Psi_\rho|\hat T+\hat W|\Psi_\rho\rangle,\qquad E_v[\rho]=F[\rho]+\int v\rho\,\mathrm d^3r.$$

!!! abstract "定理 3.2（Hohenberg–Kohn 第二定理）"
    设 $v$ 给定，$\rho$ 是外势 $v$ 下的基态密度，$E_0$ 为基态能量。对任意可实现密度 $\tilde\rho$，

    $$E_v[\tilde\rho]=F[\tilde\rho]+\int v\tilde\rho\,\mathrm d^3r\ge E_v[\rho]=E_0,$$

    等号当且仅当 $\tilde\rho$ 是外势 $v$ 下的基态密度。

??? note "证明"
    **要证**：上述不等式成立，且等号条件如上。

    **已知**：$\tilde\rho$ 是某个外势 $\tilde v$ 下基态 $\tilde\Psi$ 的密度；按 $F$ 的定义 $F[\tilde\rho]=\langle\tilde\Psi|\hat T+\hat W|\tilde\Psi\rangle$；$E_0$ 是 $H$ 的最低本征值；变分原理。

    **第一步（改写能量）**：

    $$E_v[\tilde\rho]=F[\tilde\rho]+\int v\tilde\rho\,\mathrm d^3r=\langle\tilde\Psi|H|\tilde\Psi\rangle.$$

    **第二步（变分原理）**：由 $E_0\le\langle\tilde\Psi|H|\tilde\Psi\rangle$ 得 $E_v[\tilde\rho]\ge E_0$。

    **第三步（等号条件）**：等号当且仅当 $\tilde\Psi$ 是 $H$ 的基态，即 $\tilde\rho$ 是外势 $v$ 下的基态密度；反过来，若 $\tilde\rho$ 是 $v$ 下的基态密度，则按 $F$ 的定义取等号。

    **结论**：基态能量是 $E_v[\rho]$ 的极小值，这为用密度代替波函数做变分提供了依据。$\square$

定理 3.2 把问题化为求 $F[\rho]$ 的显式形式。$F[\rho]$ 含多体动能与电子–电子相互作用，没有简单的闭式；Kohn–Sham 构造正是通过一个可计算的无相互作用参考动能将其分离出来。

## 4. Kohn–Sham 构造

Kohn–Sham 构造用无相互作用电子体系的精确动能代替 Thomas–Fermi 的局域动能，并把其余多体效应都放进**交换相关能**（exchange-correlation energy）。参考体系仅用于表示密度与动能，它的轨道不是多体波函数。

!!! abstract "定义 4.1（Kohn–Sham 参考体系）"
    设一个无相互作用 $N$ 电子体系的基态由 $N$ 个正交归一单粒子轨道 $\phi_i(\boldsymbol r)$（自旋指标并入编号 $i$）构成的 Slater 行列式（Slater determinant）$\Phi_s$ 描述。其密度为

    $$\rho(\boldsymbol r)=\sum_{i=1}^N|\phi_i(\boldsymbol r)|^2,$$

    动能定义为

    $$T_s[\rho]=\langle\Phi_s|\hat T|\Phi_s\rangle=\sum_{i=1}^N\langle\phi_i|-\frac12\nabla^2|\phi_i\rangle.$$

!!! abstract "定义 4.2（交换相关能）"
    将可实现密度 $\rho$ 的总能量分解为

    $$E_v[\rho]=T_s[\rho]+\int v\rho\,\mathrm d^3r+E_H[\rho]+E_{xc}[\rho],$$

    其中 $E_H[\rho]$ 是定义 2.1 中的 Hartree 能，交换相关能定义为

    $$E_{xc}[\rho]=T[\rho]-T_s[\rho]+W[\rho]-E_H[\rho],$$

    $T[\rho]$ 与 $W[\rho]$ 分别是真实相互作用基态 $\Psi_\rho$ 的动能与电子–电子排斥能的期望值。

$E_{xc}$ 包含费米子反对称性导致的交换能与库仑关联导致的关联能。按独立电子密度计算的 Hartree 能没有考虑同自旋电子的费米关联，高估了同自旋电子靠近的概率，交换项正是修正这一点的。$E_{xc}$ 的具体形式未知，需要由近似泛函给出。

## 5. Kohn–Sham 方程与自洽求解

在交换相关能给定后，对上述能量泛函在粒子数约束下作极小化，就可得到单电子本征值方程。

!!! abstract "定理 5.1（Kohn–Sham 方程）"
    在约束 $\int\rho\,\mathrm d^3r=N$ 下，对 $N$ 个正交归一轨道极小化 $E_v[\rho]=T_s[\rho]+\int v\rho\,\mathrm d^3r+E_H[\rho]+E_{xc}[\rho]$，得

    $$\left[-\frac12\nabla^2+v_{eff}(\boldsymbol r)\right]\phi_i(\boldsymbol r)=\varepsilon_i\phi_i(\boldsymbol r),$$

    $$v_{eff}(\boldsymbol r)=v(\boldsymbol r)+v_H(\boldsymbol r)+v_{xc}(\boldsymbol r),\qquad v_{xc}(\boldsymbol r)=\frac{\delta E_{xc}}{\delta\rho(\boldsymbol r)},$$

    其中 $\varepsilon_i$ 为轨道归一化约束的拉格朗日乘子。

??? note "推导"
    **要证**：约束极小化给出上述 Kohn–Sham 方程与有效势。

    **已知**：定义 4.1 与 4.2；$\rho=\sum_i|\phi_i|^2$；轨道正交归一；拉格朗日乘子 $\varepsilon_i$；$\delta E_H/\delta\rho=v_H$，$\delta E_{xc}/\delta\rho=v_{xc}$。

    **第一步（写出变分）**：

    $$\delta\left[E_v-\sum_i\varepsilon_i\Big(\int|\phi_i|^2\,\mathrm d^3r-1\Big)\right]=0,$$

    对 $\phi_i^*$ 作变分。

    **第二步（逐项变分）**：动能项给出 $-\frac12\nabla^2\phi_i$；外势项给出 $v\phi_i$；Hartree 与交换相关项分别给出 $v_H\phi_i$ 与 $v_{xc}\phi_i$；归一化约束给出 $\varepsilon_i\phi_i$。

    **第三步（合并）**：相加得 $\left[-\frac12\nabla^2+v+v_H+v_{xc}\right]\phi_i=\varepsilon_i\phi_i$，即 Kohn–Sham 方程。

    **结论**：相互作用基态的密度被映射到无相互作用辅助体系的自洽本征值问题；$T_s$ 与 $E_{xc}$ 的近似形式决定结果的好坏。$\square$

由于 $v_{eff}$ 通过 $\rho$ 依赖 $\phi_i$，Kohn–Sham 方程必须自洽求解：猜一个初始密度，构造 $v_H$ 与 $v_{xc}$，解方程，占据最低 $N$ 个轨道，由新轨道得到新密度，混合后重复到密度收敛。收敛后的总能由

$$E=\sum_{i=1}^N\varepsilon_i-E_H[\rho]+E_{xc}[\rho]-\int v_{xc}\rho\,\mathrm d^3r$$

给出，而 $\varepsilon_i$ 只是拉格朗日乘子，不能直接当作电离能或带隙。

## 6. 近似泛函与适用边界

**局域密度近似**（local density approximation，LDA）是最常用的交换相关泛函：它把 $\varepsilon_{xc}$ 取为均匀电子气中每个粒子的交换相关能，因此只依赖局域密度。

!!! abstract "定义 6.1（局域密度近似）"
    设 $\varepsilon_{xc}^{hom}(\rho)$ 是均匀电子气中每个粒子的交换相关能，定义

    $$E_{xc}^{LDA}[\rho]=\int\rho(\boldsymbol r)\varepsilon_{xc}^{hom}(\rho(\boldsymbol r))\,\mathrm d^3r,$$

    相应的交换相关势为

    $$v_{xc}^{LDA}(\boldsymbol r)=\frac{\delta E_{xc}^{LDA}}{\delta\rho(\boldsymbol r)}=\varepsilon_{xc}^{hom}+\rho\frac{\partial\varepsilon_{xc}^{hom}}{\partial\rho}.$$

对均匀电子气，交换能密度与交换势在原子单位下为

$$e_x^{LDA}=-\frac34\left(\frac3\pi\right)^{1/3}\rho^{4/3},\qquad v_x^{LDA}=-\left(\frac3\pi\right)^{1/3}\rho^{1/3}.$$

用 Wigner–Seitz 半径 $r_s=\big(3/(4\pi\rho)\big)^{1/3}$ 表示，每个电子的交换能 $\epsilon_x=-0.458/r_s$ Hartree，交换势 $v_x=(4/3)\epsilon_x=-0.611/r_s$ Hartree。在均匀电子气极限（密度梯度为零）下，LDA 的交换部分是精确的；密度变化缓慢时较可靠，梯度大时需要用梯度修正，且通常高估结合能、低估带隙。精确的 $E_{xc}$ 必须完全抵消单电子与自身 Hartree 势的相互作用；LDA 等近似无法做到这一点，会产生自相互作用误差，需在泛函中专门修正。

在 LDA 基础上加入密度梯度得到**广义梯度近似**（generalized gradient approximation，GGA），加入动能密度得到 meta-GGA，混合一部分精确交换得到**杂化泛函**（hybrid functional），强关联体系还需 DFT+U 或动力学平均场（dynamical mean-field theory）等扩展。这些近似泛函的精度取决于已知极限与数值数据，是 DFT 近似性的主要来源。DFT 的计算量随体系大小约按 $O(N^3)$ 增长，可用于分子结构、振动谱、固体能带与表面反应，但处理强关联、范德瓦尔斯作用、电荷转移激发和准粒子带隙时需要泛函之外的修正。

## 例题

!!! example "例 1（均匀电子气的 Thomas–Fermi 动能）"
    取原子单位下 $r_s=2$ 的均匀电子气，求电子密度、费米波矢、费米能与每个电子的 Thomas–Fermi 动能。

??? note "解答"
    均匀电子气中 $\rho=3/(4\pi r_s^3)$。$r_s=2$ 时

    $$\rho=\frac{3}{32\pi}\simeq0.02984\ a_0^{-3}.$$

    费米波矢与费米能（原子单位）为

    $$k_F=(3\pi^2\rho)^{1/3}=(9\pi/32)^{1/3}\simeq0.960\ a_0^{-1},\qquad E_F=\frac{k_F^2}{2}\simeq0.461\ \mathrm{Hartree}\simeq12.5\ \mathrm{eV}.$$

    每个电子的平均动能为 $(3/5)E_F\simeq0.276\ \mathrm{Hartree}\simeq7.5\ \mathrm{eV}$。这里用了 $1\ \mathrm{Hartree}=27.21\ \mathrm{eV}$。

!!! example "例 2（$r_s=2$ 的 LDA 交换能）"
    计算 $r_s=2$ 时均匀电子气的每个电子的交换能 $\epsilon_x$、交换能密度 $e_x$ 与交换势 $v_x$，并验证 $v_x=(4/3)\epsilon_x$。

??? note "解答"
    由 $\epsilon_x=-0.458/r_s$ 得 $\epsilon_x=-0.229\ \mathrm{Hartree}=-6.23\ \mathrm{eV}$。由交换能密度 $e_x=\rho\epsilon_x$ 与 $\rho\simeq0.02984\ a_0^{-3}$ 得

    $$e_x\simeq-0.00683\ \mathrm{Hartree}\,a_0^{-3}.$$

    由 $v_x=-0.611/r_s$ 得 $v_x=-0.3055\ \mathrm{Hartree}=-8.31\ \mathrm{eV}$。因为 $\epsilon_x\propto-\rho^{1/3}$，所以 $v_x=(4/3)\epsilon_x=-0.3055\ \mathrm{Hartree}$，与上式一致。

## 习题

1. 设外势整体平移为 $v'(\boldsymbol r)=v(\boldsymbol r)+C$。证明基态波函数与密度不变、能量平移 $CN$，并说明这与定理 3.1 中“$v$ 可相差常数”一致。

2. 由 Kohn–Sham 方程证明总能量公式 $E=\sum_{i=1}^N\varepsilon_i-E_H[\rho]+E_{xc}[\rho]-\int v_{xc}\rho\,\mathrm d^3r$。

??? note "习题答案"
    **1.** $H'=H+CN$。加上常数不改变本征矢，只把能量平移 $CN$；密度由波函数模方计算，因此不变。定理 3.1 只能把 $v$ 确定到相差常数，因为常数平移不改变电子密度，只改变能量零点。

    **2.** 用 $\phi_i^*$ 乘 Kohn–Sham 方程，积分并对占据轨道求和，利用 $\int v_H\rho\,\mathrm d^3r=2E_H[\rho]$，得 $\sum_i\varepsilon_i=T_s+\int v\rho+2E_H+\int v_{xc}\rho$。与 $E=T_s+\int v\rho+E_H+E_{xc}$ 相减，得 $E=\sum_i\varepsilon_i-E_H+E_{xc}-\int v_{xc}\rho\,\mathrm d^3r$。

## 相关页面

- 前置：[全同粒子与交换对称](identical-particles.md)——Slater 行列式、交换能与泡利原理。
- 前置：[态矢量与表象](cohen-states-vectors.md)——基展开与多体态矢量的构造。
- 入门图像：[交换对称性与多电子原子](../quantum/many-electron.md)——电子壳层与元素周期表。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
