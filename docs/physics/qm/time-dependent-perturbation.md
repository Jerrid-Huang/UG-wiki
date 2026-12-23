# 含时微扰与量子跃迁

定态微扰只回答能级如何移动；外场随时间变化时，体系会在本征态之间跃迁，光谱中的吸收与发射就来自这类过程。本页在相互作用绘景中按未微扰本征基展开态矢量，给出一阶跃迁振幅、常微扰与周期微扰的结果、费米黄金规则和电偶极选择定则，并交代这些近似失效的边界。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的时间演化与本征基展开；[定态微扰：非简并与简并](perturbation-scattering-stationary.md) 的矩阵元与能级修正。

    后续：[散射截面与分波分析](perturbation-scattering-cross-section.md) 把跃迁矩阵元推广到连续谱；[密度泛函理论](density-functional-theory.md) 回到多体定态问题。

## 1. 相互作用绘景与概率幅方程

设未微扰哈密顿量 $H_0$ 不显含时间且本征值已知，本征基为 $\{|n\rangle\}$。外场在 $t_0$ 后以 $H'(t)$ 作用于体系；把态按这组定态展开，全部由外场引起的变化都收进展开系数。展开式中的相位 $e^{-\mathrm{i}E_nt/\hbar}$ 已取出 $H_0$ 的自由演化，系数就是相互作用绘景（interaction picture）中的概率幅。

!!! abstract "定义 1.1（含时微扰的设置）"
    设

    $$H(t)=H_0+H'(t),\qquad H_0|n\rangle=E_n|n\rangle,$$

    其中 $H_0$ 不显含时间，$\{|n\rangle\}$ 是 $H_0$ 的正交归一完备本征基，$H'(t)$ 在 $t_0$ 之后施加。把态展开为

    $$|\psi(t)\rangle=\sum_nc_n(t)e^{-\mathrm{i}E_nt/\hbar}|n\rangle,$$

    并取初态 $|\psi(t_0)\rangle=|k\rangle$，即 $c_n(t_0)=\delta_{nk}$。对弱微扰，$H'$ 的矩阵元远小于未微扰体系的能标。

系数 $c_n$ 的模方给出测得 $E_n$ 的概率；无微扰时 $c_n$ 为常数，归一化由 $\{|n\rangle\}$ 的正交归一性保证。下文从这些系数的耦合方程解出一阶跃迁振幅。

!!! abstract "命题 1.1（概率幅的耦合方程）"
    在定义 1.1 的设置下，$c_m(t)$ 满足

    $$\mathrm{i}\hbar\dot c_m(t)=\sum_nH'_{mn}(t)e^{\mathrm{i}\omega_{mn}t}c_n(t),\qquad \omega_{mn}=\frac{E_m-E_n}{\hbar},\quad H'_{mn}(t)=\langle m|H'(t)|n\rangle.$$

??? note "推导"
    **要证**：从含时薛定谔方程与展开式出发，得到 $c_m$ 的耦合方程。

    **已知**：定义 1.1 的 $H=H_0+H'$、正交归一基 $\{|n\rangle\}$ 与展开式。

    **第一步（代入方程）**：把展开式代入 $\mathrm{i}\hbar\partial_t|\psi\rangle=(H_0+H')|\psi\rangle$。时间导数产生 $\mathrm{i}\hbar\sum_n\dot c_ne^{-\mathrm{i}E_nt/\hbar}|n\rangle$ 与 $\sum_nE_nc_ne^{-\mathrm{i}E_nt/\hbar}|n\rangle$ 两项，后一项与右端的 $H_0$ 项相消，只剩

    $$\mathrm{i}\hbar\sum_n\dot c_n(t)e^{-\mathrm{i}E_nt/\hbar}|n\rangle=\sum_nc_n(t)e^{-\mathrm{i}E_nt/\hbar}H'(t)|n\rangle.$$

    **第二步（投影）**：左乘 $\langle m|$，用 $\langle m|n\rangle=\delta_{mn}$ 得

    $$\mathrm{i}\hbar\dot c_m(t)e^{-\mathrm{i}E_mt/\hbar}=\sum_nc_n(t)e^{-\mathrm{i}E_nt/\hbar}H'_{mn}(t).$$

    **第三步（乘相位）**：两端乘 $e^{\mathrm{i}E_mt/\hbar}$，再用 $\omega_{mn}=(E_m-E_n)/\hbar$ 即得命题中的方程。

    **结论**：在相互作用绘景中，含时微扰化为概率幅之间的线性耦合方程组。$\square$

耦合方程把所有 $c_n$ 线性耦合在一起；若 $H'=0$，右端为零，$c_n$ 保持初值，与自由演化一致。

## 2. 一阶跃迁振幅与常微扰

微扰较弱时不必解整个耦合方程组：把右端的 $c_n$ 换成零阶值 $\delta_{nk}$，只需一次积分就得到一阶振幅；这相当于只允许从初态 $k$ 到末态 $n$ 的一次跳转。

!!! abstract "定理 2.1（一阶跃迁振幅与跃迁概率）"
    在 $H'$ 的一阶近似下，

    $$c_n(t)\simeq\delta_{nk}+\frac{1}{\mathrm{i}\hbar}\int_{t_0}^{t}H'_{nk}(t')e^{\mathrm{i}\omega_{nk}t'}\,\mathrm{d}t',$$

    截断误差为 $O(H'^2)$。对 $n\ne k$，跃迁概率为

    $$P_{k\to n}(t)=|c_n(t)|^2\simeq\frac{1}{\hbar^2}\left|\int_{t_0}^{t}H'_{nk}(t')e^{\mathrm{i}\omega_{nk}t'}\,\mathrm{d}t'\right|^2,$$

    一般情况下误差为 $O(H'^3)$。

??? note "推导"
    **要证**：把命题 1.1 的耦合方程迭代到 $H'$ 的一阶，得到上述 $c_n(t)$ 与 $P_{k\to n}(t)$。

    **已知**：命题 1.1；初态条件 $c_n(t_0)=\delta_{nk}$；只保留 $H'$ 的一阶项。

    **第一步（按阶展开）**：令 $c_n=c_n^{(0)}+c_n^{(1)}+\cdots$，$c_n^{(0)}=\delta_{nk}$，代入耦合方程。零阶给出 $\dot c_n^{(0)}=0$，与初值一致；一阶方程右端只留零阶项，得

    $$\mathrm{i}\hbar\dot c_m^{(1)}(t)=H'_{mk}(t)e^{\mathrm{i}\omega_{mk}t}.$$

    **第二步（积分）**：用 $c_m^{(1)}(t_0)=0$ 从 $t_0$ 积分到 $t$，得

    $$c_m^{(1)}(t)=\frac{1}{\mathrm{i}\hbar}\int_{t_0}^{t}H'_{mk}(t')e^{\mathrm{i}\omega_{mk}t'}\,\mathrm{d}t'\qquad(m\ne k).$$

    对 $n=k$ 补上 $\delta_{nk}$，即合写为定理中的第一式；误差来自被丢掉的 $O(H'^2)$ 项。

    **第三步（取模方）**：$n\ne k$ 时 $\delta_{nk}=0$，取模方即得定理中的 $P_{k\to n}(t)$。

    **结论**：一阶振幅是微扰矩阵元在振荡因子下的时间积分，跃迁概率是它的模方。$\square$

若在 $0<t<T$ 内施加不随时间变化的厄米算符 $V$ 并取 $t_0=0$，对 $n\ne k$ 积分得（保留到 $O(V^2)$）

$$P_{k\to n}(T)\simeq\frac{4|V_{nk}|^2}{\Delta^2}\sin^2\frac{\Delta T}{2\hbar},\qquad \Delta=E_n-E_k.$$

短时 $T\ll\hbar/|\Delta|$ 时 $P_{k\to n}\simeq|V_{nk}|^2T^2/\hbar^2$；当 $|\Delta|T\sim\hbar$ 时概率达到第一个极大值。因此短时跃迁概率按 $T^2$ 增长，能量守恒只在 $|\Delta|T\gg\hbar$ 的长时极限才表现为尖锐约束。

## 3. 周期微扰与费米黄金规则

光场、微波场常近似为单一频率的简谐扰动。与常微扰不同，周期外场持续向同一末态注入振幅；当末态足够密集时，跃迁概率与作用时间成正比，比例系数就是费米黄金规则（Fermi golden rule）给出的跃迁速率。

!!! abstract "定理 3.1（费米黄金规则）"
    设 $H'(t)=W\cos\omega t$，$W$ 不显含时间，$t_0=0$，初态为 $|k\rangle$，并记 $W_{k'k}=\langle k'|W|k\rangle$。在 $W$ 的一阶近似下（速率保留到 $O(W^2)$）、作用时间足够长且末态可看作准连续谱的条件下，跃迁速率为

    $$w_{k'k}\simeq\frac{\pi}{2\hbar}|W_{k'k}|^2\left[\delta(E_{k'}-E_k-\hbar\omega)+\delta(E_{k'}-E_k+\hbar\omega)\right].$$

    设能量为 $E$ 的末态密度（density of states）为 $\rho(E)$，则吸收支（$E_{k'}=E_k+\hbar\omega$）的速率为

    $$w_{k'k}\simeq\frac{\pi}{2\hbar}|W_{k'k}|^2\rho(E_{k'})\Big|_{E_{k'}=E_k+\hbar\omega}.$$

??? note "推导"
    **要证**：由定理 2.1 的一阶振幅推出定理 3.1 的速率。

    **已知**：定理 2.1；$H'=W\cos\omega t$，$t_0=0$，初态 $|k\rangle$；$W$ 不显含时间；末态为准连续谱并取长时极限。

    **第一步（展开余弦）**：由 $\cos\omega t=(e^{\mathrm{i}\omega t}+e^{-\mathrm{i}\omega t})/2$，

    $$c_{k'}(t)=\frac{W_{k'k}}{2\mathrm{i}\hbar}\int_0^te^{\mathrm{i}\omega_{k'k}t'}(e^{\mathrm{i}\omega t'}+e^{-\mathrm{i}\omega t'})\,\mathrm{d}t'.$$

    **第二步（积分与共振项）**：完成积分：

    $$c_{k'}(t)=-\frac{W_{k'k}}{2\hbar}\left[\frac{e^{\mathrm{i}(\omega_{k'k}+\omega)t}-1}{\omega_{k'k}+\omega}+\frac{e^{\mathrm{i}(\omega_{k'k}-\omega)t}-1}{\omega_{k'k}-\omega}\right].$$

    在 $\omega\approx\omega_{k'k}>0$ 时，保留分母 $\omega_{k'k}-\omega$ 的共振项（旋转波近似，rotating-wave approximation）；令 $\Delta\omega=\omega_{k'k}-\omega$，该项在 $t\to\infty$ 时给出线性增长，于是

    $$c_{k'}(t)\simeq-\frac{W_{k'k}}{2\hbar}\frac{e^{\mathrm{i}\Delta\omega\,t}-1}{\Delta\omega}.$$

    **第三步（模方）**：用 $|e^{\mathrm{i}\Delta\omega t}-1|^2=4\sin^2(\Delta\omega t/2)$，

    $$P_{k'k}(t)\simeq\frac{|W_{k'k}|^2}{\hbar^2}\frac{\sin^2(\Delta\omega t/2)}{\Delta\omega^2}.$$

    **第四步（长时极限）**：用 $\lim_{t\to\infty}\sin^2(\Delta\omega t/2)/\Delta\omega^2=(\pi t/2)\delta(\Delta\omega)$，得

    $$P_{k'k}(t)\simeq\frac{\pi t}{2\hbar^2}|W_{k'k}|^2\delta(\omega_{k'k}-\omega)=\frac{\pi t}{2\hbar}|W_{k'k}|^2\delta(E_{k'}-E_k-\hbar\omega).$$

    除以 $t$ 得吸收支速率；另一支 $\omega_{k'k}\approx-\omega$ 同理给出 $E_{k'}=E_k-\hbar\omega$ 的项。末态准连续时按 $\rho(E_{k'})\,\mathrm{d}E_{k'}$ 积分，即得定理中的态密度形式。

    **结论**：长时间周期微扰的跃迁速率由 $|W_{k'k}|^2$、能量守恒与末态密度共同决定。$\square$

$W_{k'k}$ 是扰动振幅 $W$ 的矩阵元，不是 $\cos$ 的系数 $W/2$；若把扰动写成 $Ve^{-\mathrm{i}\omega t}+V^\dagger e^{\mathrm{i}\omega t}$，对应速率为 $2\pi/\hbar|V_{k'k}|^2\delta(\cdots)$，两者在 $V=W/2$ 时一致。$\delta$ 函数表示能量守恒：吸收光子时 $E_{k'}=E_k+\hbar\omega$，受激发射时 $E_{k'}=E_k-\hbar\omega$。

准连续谱条件不可省：对孤立的二能级系统，末态只有一个，跃迁概率不会随时间线性增长，而是在 Rabi 振荡中往复；只有许多末态叠加后，尖峰才合成稳定的速率。

## 4. 电偶极跃迁与选择定则

原子在光场中主要感受电场；在原子尺度上光波长远大于原子尺寸，电场可视为空间均匀，这就是偶极近似。中心力场中的单电子定态记作 $|nlm\rangle$，角向部分为球谐函数（spherical harmonic），记作 $Y_{lm}(\theta,\phi)$。取电子电荷 $q=-e$（$e>0$），最低阶相互作用为

$$H'(t)=-\boldsymbol D\cdot\boldsymbol E_0\cos\omega t,\qquad \boldsymbol D=q\boldsymbol r=-e\boldsymbol r,$$

其中 $\boldsymbol D$ 是电偶极矩，$\boldsymbol E_0$ 是电场振幅。跃迁速率正比于 $|\langle n'l'm'|\boldsymbol D|nlm\rangle|^2$，因此电偶极跃迁（electric dipole transition）能否发生，归结为矩阵元 $\langle n'l'm'|\boldsymbol r|nlm\rangle$ 是否为零。

!!! abstract "定理 4.1（电偶极选择定则）"
    对中心力场中的单电子态 $|nlm\rangle$，电偶极跃迁 $|nlm\rangle\to|n'l'm'\rangle$ 的矩阵元非零的必要条件为

    $$\Delta l=l'-l=\pm1,\qquad \Delta m=m'-m=0,\pm1.$$

    $l=l'=0$（$s\to s$）被禁戒；电偶极算符与自旋无关。

??? note "推导"
    **要证**：从 $\boldsymbol r$ 的矩阵元导出 $\Delta l=\pm1$、$\Delta m=0,\pm1$ 的必要条件。

    **已知**：用球坐标 $(r,\theta,\phi)$，$\mathrm{d}\Omega$ 是立体角元；$\boldsymbol r=(x,y,z)$，$z=r\cos\theta$，$x\pm\mathrm{i}y=r\sin\theta e^{\pm\mathrm{i}\phi}$；$Y_{lm}$ 正交归一；中心力场中宇称为 $(-1)^l$，$\boldsymbol r$ 是奇算符，且

    $$\cos\theta\,Y_{lm}=a_{lm}Y_{l+1,m}+a_{l-1,m}Y_{l-1,m},\qquad a_{lm}=\sqrt{\frac{(l+1)^2-m^2}{(2l+1)(2l+3)}}.$$

    **第一步（$z$ 分量）**：$\langle n'l'm'|z|nlm\rangle$ 的角向部分是 $\int Y_{l'm'}^*\cos\theta\,Y_{lm}\,\mathrm{d}\Omega$。代入递推关系并利用正交性，只剩 $l'=l\pm1$、$m'=m$ 的项。

    **第二步（$x,y$ 分量）**：$x\pm\mathrm{i}y=r\sin\theta e^{\pm\mathrm{i}\phi}$ 与 $Y_{lm}$ 的乘积是 $Y_{l\pm1,m\pm1}$ 的组合；同理由正交性得 $l'=l\pm1$、$m'=m\pm1$。两步合起来即 $\Delta l=\pm1$、$\Delta m=0,\pm1$。

    **第三步（宇称核对）**：$\boldsymbol r$ 是奇算符，矩阵元非零要求初末态宇称相反；中心力场中宇称为 $(-1)^l$，故 $l$ 与 $l'$ 奇偶相反。这与 $l'=l\pm1$ 相容，并直接排除 $l=l'=0$。

    **结论**：电偶极矩阵元非零的必要条件是 $\Delta l=\pm1$、$\Delta m=0,\pm1$；径向积分在特定 $n,n'$ 下仍可能偶然为零，电四极等更高阶跃迁可放宽 $\Delta l$ 的限制。$\square$

线偏振沿 $z$ 的场只能驱动 $\Delta m=0$，圆偏振场驱动 $\Delta m=\pm1$。选择定则（selection rule）只回答矩阵元是否可能非零，速率大小还需计算径向积分；多电子原子在 $LS$ 耦合（先合成总轨道角动量 $\boldsymbol L$ 与总自旋 $\boldsymbol S$，再合成总角动量 $\boldsymbol J$）下，电偶极算符只作用于轨道部分，选择定则变为 $\Delta L=0,\pm1$（$L=L'=0$ 禁戒）、$\Delta S=0$、$\Delta J=0,\pm1$（$J=J'=0$ 禁戒）。[对称性与守恒律](symmetry-conservation.md) 用转动与宇称给出了同一结论的群论版本。

## 5. 适用边界与更高阶效应

**展开参数与阶数**：以上公式都按 $H'$ 的幂次截断，定理 2.1 保留一阶振幅（概率为二阶小量），定理 3.1 进一步取长时间极限。真正的小参数是矩阵元与能级间隔或失谐之比：常微扰的非简并情形要求 $|V_{nk}|\ll|E_n-E_k|$，周期微扰远失谐时要求 $|W_{k'k}|\ll\hbar|\Delta\omega|$。此外一阶概率本身必须远小于 $1$；对共振周期驱动，这个条件就是 $|W_{k'k}|t/(2\hbar)\ll1$。

**长时极限与准连续谱**：费米黄金规则中的 $\delta$ 函数来自 $t\to\infty$；有限持续时间 $T$ 的脉冲只能给出能量宽度 $\Delta E\sim\hbar/T$，严格共振要到 $T\to\infty$ 才成立。对孤立的二能级系统，一阶结果与精确 Rabi 解只在短时一致：共振时 $P_{k'k}\simeq|W_{k'k}|^2t^2/(4\hbar^2)$，而精确解为 $\sin^2(|W_{k'k}|t/(2\hbar))$（旋转波近似），两者按 $t^2$ 项吻合。

**更高阶过程与量级**：超出最低阶后，二阶过程给出能级移动；自发辐射不能用给定的经典外场描述，需要把电磁场量子化并对末态积分，黄金规则只给最低阶速率。取能量单位为 eV（$1\,\mathrm{eV}=1.602\times10^{-19}\,\mathrm{J}$），$\hbar=6.582\times10^{-16}\,\mathrm{eV\cdot s}$：若共振跃迁的 $\hbar\omega=2\,\mathrm{eV}$、$|W_{k'k}|=10^{-3}\,\mathrm{eV}$，则弱场条件 $|W_{k'k}|\ll\hbar\omega$ 成立，而一阶结果的可信时间窗为 $t\ll2\hbar/|W_{k'k}|\simeq1.3\times10^{-12}\,\mathrm{s}$。

**慢变与突变极限**：设 $|n(t)\rangle$ 是能量为 $E_n(t)$ 的瞬时本征态。若外场变化足够慢，且绝热条件 $\hbar|\langle m(t)|\partial_tn(t)\rangle|\ll|E_m(t)-E_n(t)|$（$m\ne n$）成立，体系会留在对应的瞬时本征态上，这是绝热近似（adiabatic approximation）；若外场突然开关，则按旧本征态展开，这是突然近似。两种极限与[近似方法：变分法、WKB 与绝热近似](approximation-methods.md) 的绝热条件互补。

## 例题

!!! example "例 1（常微扰下的二能级跃迁）"
    二能级系统 $E_2>E_1$，$t=0$ 时处于 $|1\rangle$；$0<t<T$ 内受到 $H'=V$，其中 $V_{12}=V_{21}=v$、$V_{11}=V_{22}=0$。用一阶微扰求 $P_{1\to2}(T)$，讨论短时与 $\Delta\to0$ 极限，并指出一阶结果何时失效。

??? note "解答"
    由定理 2.1，保留到 $O(v^2)$（$\Delta=E_2-E_1$），

    $$P_{1\to2}(T)\simeq\frac{4v^2}{\Delta^2}\sin^2\frac{\Delta T}{2\hbar}.$$

    短时 $T\ll\hbar/\Delta$ 时 $P_{1\to2}\simeq v^2T^2/\hbar^2$；$\Delta\to0$ 时 $\sin x\simeq x$ 给出同一极限。对恒定耦合，共振精确解为 $P_{1\to2}=\sin^2(vT/\hbar)$，展开到 $(vT/\hbar)^2$ 与一阶结果一致；当 $vT/\hbar\sim1$ 时一阶结果达到 $1$，此后不再可信，必须用精确解或更高阶展开。

!!! example "例 2（一维无限深势阱的电偶极跃迁）"
    宽 $L$、位于 $0<x<L$ 的一维无限深势阱中的电子受 $H'(t)=-qE_0x\cos\omega t$（$q=-e$，$e>0$）作用。说明电偶极跃迁只允许 $\Delta n$ 为奇数，并求 $n=1\to2$ 的共振频率与共振短时跃迁概率。

??? note "解答"
    势阱本征函数 $\varphi_n(x)=\sqrt{2/L}\sin(n\pi x/L)$ 关于 $x=L/2$ 的宇称为 $(-1)^{n+1}$。$x$ 关于阱中心是奇算符（常数平移不改变 $m\ne n$ 的矩阵元），故 $m\ne n$ 时 $\langle m|x|n\rangle$ 非零要求 $(-1)^{m+1}(-1)^{n+1}=-1$，即 $m+n$ 为奇数，也就是 $\Delta n$ 为奇数。

    已知 $\langle2|x|1\rangle=-16L/(9\pi^2)$，故共振频率

    $$\omega_{21}=\frac{E_2-E_1}{\hbar}=\frac{3\pi^2\hbar}{2mL^2}.$$

    扰动振幅 $W_{21}=-qE_0\langle2|x|1\rangle$，模方为 $q^2E_0^2(16L/(9\pi^2))^2$。在旋转波近似下（$\omega_{21}\gg|W_{21}|/\hbar$）且 $t\ll\hbar/|W_{21}|$ 时，共振短时概率（保留到 $O(W^2)$）为

    $$P_{1\to2}(t)\simeq\frac{|W_{21}|^2t^2}{4\hbar^2}=\frac{64q^2E_0^2L^2}{81\pi^4\hbar^2}t^2.$$

## 习题

1. 二能级系统受 $H'=W\cos\omega t$，$W_{12}=W_{21}=v$，初态 $|1\rangle$。记 $\Delta\omega=\omega_{21}-\omega$。在旋转波近似下，求一阶跃迁概率的最大值，并说明微扰论成立所需的失谐条件。
2. 氢原子中判断 $2s\to1s$、$2p\to1s$、$3d\to1s$、$3p\to2s$ 是否允许单光子电偶极跃迁；对允许的 $2p(m=0)\to1s$ 计算角向矩阵元 $\langle Y_{10}|\cos\theta|Y_{00}\rangle$。

??? note "习题答案"
    **1.** 由定理 3.1 推导中的近共振公式，

    $$P_{1\to2}(t)\simeq\frac{|v|^2}{\hbar^2}\frac{\sin^2(\Delta\omega t/2)}{\Delta\omega^2}.$$

    $\sin^2$ 的最大值为 $1$，故 $P_{\max}\simeq|v|^2/(\hbar^2\Delta\omega^2)$。一阶概率必须远小于 $1$，因此需要 $|v|\ll\hbar|\Delta\omega|$；否则失谐不够大，微扰展开失效。

    **2.** 由定理 4.1，$\Delta l=\pm1$：$2s\to1s$ 的 $\Delta l=0$，禁戒；$2p\to1s$ 的 $\Delta l=-1$，允许；$3d\to1s$ 的 $\Delta l=-2$，禁戒；$3p\to2s$ 的 $\Delta l=-1$，允许。角向部分利用 $\cos\theta\,Y_{00}=Y_{10}/\sqrt3$，矩阵元为 $1/\sqrt3$。

## 相关页面

- 前置：[定态微扰：非简并与简并](perturbation-scattering-stationary.md)——不含时微扰的能级修正与矩阵元。
- 前置：[角动量与自旋](cohen-spin.md)——轨道角动量、球谐函数与自旋的记号。
- 对称性解释：[对称性与守恒律](symmetry-conservation.md)——用转动群与宇称给出选择定则。
- 另一条极限：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)——缓慢变化外场下的绝热近似。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
