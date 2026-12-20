# 密度泛函理论

多电子体系的波函数依赖 $3N$ 个空间坐标（再加 $N$ 个自旋变量），直接求解薛定谔方程很快会遇到维数灾难。密度泛函理论（DFT）指出：基态的所有性质都由三维电子密度 $\rho(\boldsymbol r)$ 唯一决定；Kohn–Sham 构造再用一个无相互作用电子的 Slater 行列式近似动能，把问题化成自洽的单电子方程。本页从 Thomas–Fermi 模型出发，证明 Hohenberg–Kohn 定理，推出 Kohn–Sham 方程，并说明局域密度近似与交换相关能。

!!! tip "前置与后续"
    前置：[变分法](perturbation-scattering-variational.md) 的能量泛函与约束极小化；[全同粒子与交换对称](identical-particles.md) 的 Slater 行列式与交换能；[态矢量与表象](cohen-states-vectors.md) 的基展开。

    后续：[交换对称性与多电子原子](../quantum/many-electron.md) 的电子壳层与周期表；[近似方法：变分法、WKB 与绝热近似](approximation-methods.md) 的半经典与绝热近似；[含时微扰与量子跃迁](time-dependent-perturbation.md) 处理激发与跃迁。

## 1. 多体问题与电子密度

固定原子核（Born–Oppenheimer 近似）后，$N$ 个电子的哈密顿量在原子单位（$\hbar=m_e=e=4\pi\varepsilon_0=1$）下为

$$H=\sum_{i=1}^N\left(-\frac12\nabla_i^2+v(\boldsymbol r_i)\right)+\sum_{i<j}\frac{1}{|\boldsymbol r_i-\boldsymbol r_j|}+V_{nn},$$

其中 $v(\boldsymbol r)=-\sum_A Z_A/|\boldsymbol r-\boldsymbol R_A|$ 是原子核吸引势，$V_{nn}=\sum_{A<B}Z_AZ_B/|\boldsymbol R_A-\boldsymbol R_B|$ 是核间排斥。多体波函数 $\Psi(\boldsymbol r_1s_1,\dots,\boldsymbol r_Ns_N)$ 是 $3N$（再加自旋）个坐标的函数；$N=100$ 时自变量已有 300 个，直接做数值网格不现实。可观测的电子密度却只有三个自变量：

$$\rho(\boldsymbol r)=N\sum_{s_1,\dots,s_N}\int|\Psi(\boldsymbol r s_1,\boldsymbol r_2s_2,\dots,\boldsymbol r_Ns_N)|^2\,\mathrm d^3r_2\cdots\mathrm d^3r_N,\qquad \int\rho\,\mathrm d^3r=N.$$

于是核心问题是：能否只用一个三维函数 $\rho(\boldsymbol r)$ 而不是 $3N$ 维的 $\Psi$ 来决定基态及其能量？

## 2. Thomas–Fermi 模型

最早把密度当作基本变量的尝试来自均匀电子气。Thomas 与 Fermi 把电子看成均匀分布的无相互作用气体，再把这个图像的动能逐点搬到非均匀体系。

!!! abstract "定义 2.1（均匀电子气）"
    $N$ 个无相互作用电子均匀分布在体积 $V$ 中，数密度 $\rho_0=N/V$。计入自旋二重性，动量空间中被占据的状态填到费米球 $p\le p_F$；由相空间每 $h^3$ 容纳两个电子，

    $$p_F=\hbar(3\pi^2\rho_0)^{1/3},\qquad E_F=\frac{p_F^2}{2m}.$$

!!! abstract "定义 2.2（Thomas–Fermi 能量泛函）"
    把均匀电子气的动能密度逐点用于非均匀体系，得到

    $$E_{TF}[\rho]=C_K\int\rho^{5/3}\,\mathrm d^3r+\int v\rho\,\mathrm d^3r+\frac12\int\!\!\int\frac{\rho(\boldsymbol r)\rho(\boldsymbol r')}{|\boldsymbol r-\boldsymbol r'|}\,\mathrm d^3r\,\mathrm d^3r',$$

    其中 $C_K=\frac{3\hbar^2}{10m}(3\pi^2)^{2/3}$。第二项是外势能，第三项是 Hartree 能。

!!! abstract "命题 2.1（Thomas–Fermi 方程）"
    在约束 $\int\rho\,\mathrm d^3r=N$ 下极小化 $E_{TF}[\rho]$，得到

    $$\mu=v(\boldsymbol r)+v_H(\boldsymbol r)+\frac{\hbar^2}{2m}\big(3\pi^2\rho(\boldsymbol r)\big)^{2/3},\qquad v_H(\boldsymbol r)=\int\frac{\rho(\boldsymbol r')}{|\boldsymbol r-\boldsymbol r'|}\,\mathrm d^3r'.$$

    括号内非负时，解出

    $$\rho(\boldsymbol r)=\frac{1}{3\pi^2\hbar^3}\Big[2m\big(\mu-v-v_H\big)\Big]^{3/2}.$$

??? note "推导"
    **要证**：在粒子数约束下变分 $E_{TF}$，得到 Thomas–Fermi 方程及密度的表达式。

    **已知**：$E_{TF}$ 如定义 2.2；$\int\rho\,\mathrm d^3r=N$；拉格朗日乘子 $\mu$；变分 $\delta[E_{TF}-\mu(\int\rho-N)]=0$。

    **第一步（列出变分）**：对 $\rho$ 作任意变分，三项分别给出

    $$\frac{\delta T_{TF}}{\delta\rho}=\frac53C_K\rho^{2/3}=\frac{\hbar^2}{2m}(3\pi^2\rho)^{2/3},\qquad \frac{\delta\int v\rho}{\delta\rho}=v,\qquad \frac{\delta E_H}{\delta\rho}=v_H.$$

    **第二步（令总变分为零）**：把三项相加并减去拉格朗日乘子，得 $\mu=v+v_H+\frac{\hbar^2}{2m}(3\pi^2\rho)^{2/3}$。

    **第三步（解出密度）**：移项得 $(3\pi^2\rho)^{2/3}=\frac{2m(\mu-v-v_H)}{\hbar^2}$；两端取 $3/2$ 次方并除以 $3\pi^2$，即得上式。

    **结论**：Thomas–Fermi 方程把多体问题化成一个单标量场方程，其解由 $\mu-v-v_H$ 决定。$\square$

Thomas–Fermi 模型把多自由度问题化成了单一密度，但没有交换相关，也不能描述原子壳层；它在真实原子分子上定量效果不好，却示范了“密度作为基本变量”的可行性。

## 3. Hohenberg–Kohn 定理

Thomas–Fermi 的密度泛函是近似的。1964 年 Hohenberg 与 Kohn 证明：对真实的相互作用电子体系，基态密度确实可以唯一决定外势与基态能量，问题只是这个泛函的形式未知。

把只依赖电子坐标的部分记为 $F[\rho]=\langle\Psi_\rho|T+W|\Psi_\rho\rangle$，其中 $\Psi_\rho$ 是密度为 $\rho$ 的基态；总能量为 $E_v[\rho]=F[\rho]+\int v\rho\,\mathrm d^3r$。

!!! abstract "定理 3.1（Hohenberg–Kohn 第一定理）"
    设外势 $v(\boldsymbol r)$ 下的 $N$ 电子基态非简并，密度为 $\rho(\boldsymbol r)$。则 $\rho$ 唯一决定 $v(\boldsymbol r)$（可相差一个常数）；基态的一切性质都是 $\rho$ 的唯一泛函。

??? note "证明"
    **要证**：若两个外势 $v$、$v'$ 之差不是常数，则它们非简并基态的密度不可能相同。

    **已知**：$H=T+W+\sum_i v(\boldsymbol r_i)$，$H'=T+W+\sum_i v'(\boldsymbol r_i)$；基态 $\Psi,\Psi'$ 分别有能量 $E,E'$；假设两者密度同为 $\rho$；$v-v'$ 非常数时 $\Psi\ne\Psi'$，由变分原理得严格不等式。

    **第一步（第一组变分不等式）**：$\Psi'$ 不是 $H$ 的基态，故

    $$E<\langle\Psi'|H|\Psi'\rangle=\langle\Psi'|H'|\Psi'\rangle+\int(v-v')\rho\,\mathrm d^3r=E'+\int(v-v')\rho\,\mathrm d^3r.$$

    **第二步（对称的另一组）**：同理 $\Psi$ 不是 $H'$ 的基态，

    $$E'<\langle\Psi|H'|\Psi\rangle=\langle\Psi|H|\Psi\rangle-\int(v-v')\rho\,\mathrm d^3r=E-\int(v-v')\rho\,\mathrm d^3r.$$

    **第三步（矛盾）**：把两式相加得 $E+E'<E+E'$，矛盾。

    **结论**：$v$ 与 $v'$ 至多相差常数，故 $v$ 由 $\rho$ 唯一决定（差常数只改变总能量一个常数）；外势确定后非简并基态确定，一切可观测性质都是 $\rho$ 的泛函。$\square$

!!! abstract "定理 3.2（Hohenberg–Kohn 第二定理）"
    设 $F[\rho]$ 如上面的定义，$v$ 给定，$E_v[\rho]=F[\rho]+\int v\rho\,\mathrm d^3r$。对任意由某个外势实现的 $N$ 电子密度 $\tilde\rho$，

    $$E_v[\tilde\rho]\ge E_v[\rho]=E_0,$$

    等号当且仅当 $\tilde\rho$ 是外势 $v$ 下的基态密度。

??? note "证明"
    **要证**：$E_v[\tilde\rho]\ge E_0$，且等号条件如上。

    **已知**：$\tilde\rho$ 是某个外势 $\tilde v$ 下基态 $\tilde\Psi$ 的密度；由定理 3.1，$\tilde\rho$ 唯一决定 $\tilde v$（至多差常数）；变分原理。

    **第一步（改写 $E_v[\tilde\rho]$）**：

    $$E_v[\tilde\rho]=F[\tilde\rho]+\int v\tilde\rho\,\mathrm d^3r=\langle\tilde\Psi|T+W|\tilde\Psi\rangle+\int v\tilde\rho\,\mathrm d^3r=\langle\tilde\Psi|H|\tilde\Psi\rangle.$$

    **第二步（变分原理）**：$E_0$ 是 $H$ 的最低本征值，故 $E_0\le\langle\tilde\Psi|H|\tilde\Psi\rangle=E_v[\tilde\rho]$。

    **第三步（等号条件）**：等号成立当且仅当 $\tilde\Psi$ 是 $H$ 的基态；非简并时其密度就是 $\rho$，故 $\tilde\rho=\rho$。反过来 $\tilde\rho=\rho$ 时显然取等号。

    **结论**：$E_v[\rho]$ 对密度的极小值就是基态能量，这给出了用密度代替波函数做变分的理论依据。$\square$

定理 3.2 说明：若能写出 $F[\rho]$ 的显式形式，就能像 Thomas–Fermi 那样对 $\rho$ 极小化。困难在于 $F[\rho]$ 含有多体动能与相互作用，没有简单闭式；Kohn–Sham 正是通过一个可计算的参考动能把它近似地表示出来。另外，定理中的“可实现密度”限制在可由某外势基态产生的密度上；Levy 约束搜索把定义推广到所有 $N$ 可表示密度。

## 4. 交换相关能与局域密度近似

Kohn–Sham 分解把总能写成

$$E_v[\rho]=T_s[\rho]+\int v\rho\,\mathrm d^3r+E_H[\rho]+E_{xc}[\rho],$$

$$E_H[\rho]=\frac12\int\!\!\int\frac{\rho(\boldsymbol r)\rho(\boldsymbol r')}{|\boldsymbol r-\boldsymbol r'|}\,\mathrm d^3r\,\mathrm d^3r',\qquad E_{xc}[\rho]=T[\rho]-T_s[\rho]+W[\rho]-E_H[\rho].$$

其中 $T_s$ 是无相互作用参考体系的动能，$E_H$ 是 Hartree 能，$E_{xc}$ 称为**交换相关能**（exchange-correlation energy）：它包含费米子反对称性导致的交换能与电子间库仑关联导致的关联能。Hartree 能按独立电子的密度计算，高估了同自旋电子靠近的概率，交换项修正的正是这一点。

均匀电子气中，交换能体积密度与交换势（原子单位）为

$$e_x^{LDA}=-\frac34\left(\frac3\pi\right)^{1/3}\rho^{4/3},\qquad v_x^{LDA}=-\left(\frac3\pi\right)^{1/3}\rho^{1/3}.$$

用 Wigner–Seitz 半径 $r_s=\big(3/(4\pi\rho)\big)^{1/3}$ 表示，每个电子的交换能 $\epsilon_x=-0.458/r_s$ Hartree，交换势 $v_x=(4/3)\epsilon_x=-0.611/r_s$ Hartree。

**局域密度近似**（LDA）把交换相关能写成

$$E_{xc}^{LDA}[\rho]=\int\rho(\boldsymbol r)\varepsilon_{xc}(\rho(\boldsymbol r))\,\mathrm d^3r,$$

其中 $\varepsilon_{xc}(\rho)$ 是均匀电子气每个粒子的交换相关能，通常由量子蒙特卡洛数据参数化；相应势为

$$v_{xc}^{LDA}=\frac{\delta E_{xc}^{LDA}}{\delta\rho}=\varepsilon_{xc}+\rho\frac{\partial\varepsilon_{xc}}{\partial\rho}.$$

## 5. Kohn–Sham 方程

Kohn 与 Sham 放弃了 Thomas–Fermi 的近似动能，改用一个无相互作用电子体系的精确动能 $T_s$，并把其余复杂部分都放进 $E_{xc}$。参考体系由 Slater 行列式描述，密度由占据轨道给出。

!!! abstract "定义 5.1（Kohn–Sham 参考体系）"
    取一个无相互作用电子体系，其基态由 $N$ 个正交归一单粒子自旋轨道 $\phi_i$ 构成的 Slater 行列式 $\Phi_s$ 描述，密度 $\rho(\boldsymbol r)=\sum_{i=1}^N|\phi_i(\boldsymbol r)|^2$。定义

    $$T_s[\rho]=\langle\Phi_s|\sum_i\left(-\frac12\nabla_i^2\right)|\Phi_s\rangle.$$

!!! abstract "定理 5.1（Kohn–Sham 方程）"
    在约束 $\int\rho\,\mathrm d^3r=N$ 下极小化 $E_v[\rho]=T_s[\rho]+\int v\rho\,\mathrm d^3r+E_H[\rho]+E_{xc}[\rho]$，得到单粒子方程

    $$\left[-\frac12\nabla^2+v_{eff}(\boldsymbol r)\right]\phi_i(\boldsymbol r)=\varepsilon_i\phi_i(\boldsymbol r),$$

    $$v_{eff}=v+v_H+v_{xc},\qquad v_H(\boldsymbol r)=\int\frac{\rho(\boldsymbol r')}{|\boldsymbol r-\boldsymbol r'|}\,\mathrm d^3r',\qquad v_{xc}=\frac{\delta E_{xc}}{\delta\rho}.$$

??? note "推导"
    **要证**：从约束极小化推出 Kohn–Sham 方程与有效势。

    **已知**：$E_v=T_s+\int v\rho+E_H+E_{xc}$；$\rho=\sum_i|\phi_i|^2$；轨道正交归一；拉格朗日乘子 $\varepsilon_i$；$\delta E_H/\delta\rho=v_H$，$\delta E_{xc}/\delta\rho=v_{xc}$。

    **第一步（列出变分）**：令

    $$\delta\left[E_v-\sum_i\varepsilon_i\Big(\int|\phi_i|^2\,\mathrm d^3r-1\Big)\right]=0,$$

    对 $\phi_i^*$ 作变分。

    **第二步（逐项变分）**：动能项给出 $-\frac12\nabla^2\phi_i$；外势项给出 $v\phi_i$；Hartree 与交换相关项分别给出 $v_H\phi_i$ 与 $v_{xc}\phi_i$；归一化约束给出 $\varepsilon_i\phi_i$。

    **第三步（合并）**：把所有项相加，得 $\left[-\frac12\nabla^2+v+v_H+v_{xc}\right]\phi_i=\varepsilon_i\phi_i$，即 Kohn–Sham 方程。

    **结论**：多体基态被映射到一个自洽的单电子本征值问题；$T_s$ 与 $E_{xc}$ 的具体形式决定近似的好坏。$\square$

Kohn–Sham 方程虽然写成单电子形式，但 $v_{eff}$ 通过 $\rho$ 依赖 $\phi_i$，因此必须自洽求解：猜一个初始密度，构造 $v_H$ 与 $v_{xc}$，解 KS 方程，占据最低 $N$ 个轨道，再由新轨道构造新密度，混合后重复，直到密度收敛。总能量由

$$E=\sum_i\varepsilon_i-E_H[\rho]+E_{xc}[\rho]-\int v_{xc}\rho\,\mathrm d^3r$$

给出；$\varepsilon_i$ 只是拉格朗日乘子，不能直接当作电离能或带隙。

## 6. 近似层级与应用

LDA 只用局域密度，适用于密度缓慢变化的体系，但通常会高估结合能、低估带隙。在 LDA 基础上加入密度梯度得到 GGA；再加入动能密度得到 meta-GGA；混合一部分精确交换得到杂化泛函；强关联体系还需要 DFT+U 或动力学平均场等扩展。交换相关泛函没有精确闭式，必须靠已知极限与数值数据构造，这是 DFT 近似性的主要来源。

DFT 的计算量随体系大小大致按 $O(N^3)$ 增长，远小于直接处理多体波函数的指数代价；由总能量对核坐标求导可得原子受力，进而做第一性原理分子动力学，模拟有限温度下的结构演化。它广泛用于分子结构、振动谱、固体能带与表面反应，但不能可靠处理强关联、范德瓦尔斯作用、电荷转移激发与准粒子带隙；这些需要泛函之外的修正或含时/多体方法。

## 例题

!!! example "例 1（均匀电子气的 Thomas–Fermi 动能）"
    取 $r_s=2a_0$ 的均匀电子气（原子单位 $r_s=2$），求电子密度、费米波矢、费米能与每个电子的 Thomas–Fermi 动能。

??? note "解答"
    均匀电子气中 $\rho=3/(4\pi r_s^3)$。$r_s=2$ 时

    $$\rho=\frac{3}{32\pi}\simeq0.02984\ a_0^{-3}.$$

    费米波矢与费米能（原子单位）：

    $$k_F=(3\pi^2\rho)^{1/3}=(9\pi/32)^{1/3}\simeq0.960\ a_0^{-1},\qquad E_F=\frac{k_F^2}{2}\simeq0.461\ \text{Hartree}\simeq12.5\ \text{eV}.$$

    每个电子的平均动能是 $(3/5)E_F$，故 $T/N\simeq0.276\ \text{Hartree}\simeq7.5\ \text{eV}$。系数 $C_K=(3/10)(3\pi^2)^{2/3}\simeq2.87$；这里用到 $1\ \text{Hartree}\simeq27.2\ \text{eV}$。

!!! example "例 2（$r_s=2$ 的 LDA 交换能）"
    计算 $r_s=2$ 时均匀电子气的每个电子交换能 $\epsilon_x$、交换能密度 $e_x$ 与交换势 $v_x$，并验证 $v_x=(4/3)\epsilon_x$。

??? note "解答"
    由 $\epsilon_x=-0.458/r_s$ 得 $\epsilon_x=-0.229\ \text{Hartree}=-6.23\ \text{eV}$。交换能体积密度 $e_x=\rho\epsilon_x$；用 $r_s=2$ 的 $\rho\simeq0.02984\ a_0^{-3}$ 得 $e_x\simeq-0.00683\ \text{Hartree}/a_0^3$。由 $v_x=-0.611/r_s$ 得 $v_x=-0.3055\ \text{Hartree}=-8.31\ \text{eV}$。因 $\epsilon_x\propto-\rho^{1/3}$，$v_x=(4/3)\epsilon_x=-0.3055$ Hartree，数值一致。

!!! example "例 3（单电子体系的自相互作用抵消）"
    对单电子体系，证明精确的 Kohn–Sham 理论中 $E_{xc}=-E_H$、$v_{xc}=-v_H$，从而 KS 势回到外势。

??? note "解答"
    单电子体系没有电子–电子相互作用，$W[\rho]=0$；参考体系只有一个电子，精确动能 $T[\rho]=T_s[\rho]$。按定义 $E_{xc}=T-T_s+W-E_H=-E_H$。因 $E_H=\frac12\int\rho v_H\,\mathrm d^3r$ 对 $\rho$ 的变分给出 $v_H$，故 $v_{xc}=\delta E_{xc}/\delta\rho=-v_H$。于是 $v_{eff}=v+v_H+v_{xc}=v$，KS 方程退化为精确的单电子薛定谔方程。这说明精确交换相关能必须完全抵消一个电子与自身 Hartree 势的相互作用；近似泛函若做不到，就出现自相互作用误差。

## 习题

1. 设外势整体平移一个常数 $v'(\boldsymbol r)=v(\boldsymbol r)+C$。证明基态波函数与密度不变、能量平移 $CN$，并说明这与定理 3.1 中“$v$ 可相差常数”一致。
2. 由 Kohn–Sham 方程证明总能量公式 $E=\sum_i\varepsilon_i-E_H[\rho]+E_{xc}[\rho]-\int v_{xc}\rho\,\mathrm d^3r$。
3. 从 $e_x^{LDA}=-\frac34(3/\pi)^{1/3}\rho^{4/3}$ 证明 $v_x^{LDA}=-(3/\pi)^{1/3}\rho^{1/3}$，并用 $r_s$ 写出 $\epsilon_x$ 与 $v_x$。

??? note "习题答案"
    **1.** $H'=H+\sum_i C=H+CN$。加上常数 $CN$ 不改变本征矢，只把能量平移 $CN$；密度由波函数模方计算，故不变。定理 3.1 只能把 $v$ 确定到常数，因为常数平移不改变电子密度，只给出能量零点移动。

    **2.** 用 $\phi_i^*$ 乘 KS 方程，积分并对占据轨道求和：$\sum_i\varepsilon_i=T_s+\int v\rho+\int v_H\rho+\int v_{xc}\rho=T_s+\int v\rho+2E_H+\int v_{xc}\rho$，其中用了 $\int v_H\rho=2E_H$。与 $E=T_s+\int v\rho+E_H+E_{xc}$ 相减，得 $E=\sum_i\varepsilon_i-E_H+E_{xc}-\int v_{xc}\rho$。

    **3.** $E_x=\int e_x\,\mathrm d^3r=-\frac34(3/\pi)^{1/3}\int\rho^{4/3}\,\mathrm d^3r$，故 $v_x=\delta E_x/\delta\rho=-\frac34(3/\pi)^{1/3}\cdot\frac43\rho^{1/3}=-(3/\pi)^{1/3}\rho^{1/3}$。代入 $r_s=(3/(4\pi\rho))^{1/3}$，得 $\epsilon_x=e_x/\rho=-0.458/r_s$、$v_x=-0.611/r_s$（Hartree）。

## 相关页面

- 前置：[变分法](perturbation-scattering-variational.md)——能量泛函、约束极小化与 Ritz 方法。
- 前置：[全同粒子与交换对称](identical-particles.md)——Slater 行列式、交换能、泡利原理。
- 入门图像：[交换对称性与多电子原子](../quantum/many-electron.md)——电子壳层与元素周期表。
- 近似方法：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)——绝热近似与半经典处理。
- 动力学：[含时微扰与量子跃迁](time-dependent-perturbation.md)——激发、跃迁与选择定则。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
