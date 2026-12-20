# 含时微扰与量子跃迁

定态微扰论处理不随时间变化的小修正，回答能级如何移动；含时微扰论处理随时间变化的外场，回答体系从一个本征态跳到另一个本征态的概率。本页从含时薛定谔方程出发，在相互作用绘景中把态展开成概率振幅，推出一阶跃迁振幅、周期微扰的费米黄金规则，并由电偶极矩阵元导出选择定则，最后说明这些公式的适用边界。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的时间演化与本征基展开；[定态微扰：非简并与简并](perturbation-scattering-stationary.md) 中的矩阵元；[角动量与自旋](cohen-spin.md) 中的球谐函数。

    后续：[对称性与守恒律](symmetry-conservation.md) 从转动与宇称给出选择定则的对称性解释；[散射截面与分波分析](perturbation-scattering-cross-section.md) 把跃迁矩阵元用于连续谱；[密度泛函理论](density-functional-theory.md) 回到定态多体问题。

## 1. 含时微扰与相互作用绘景

含时微扰的出发点是：把哈密顿量分成可解的定态部分与随时间变化的小修正，再把态按未微扰定态展开。展开系数携带全部由微扰引起的变化，求解它比求解整个波函数更方便。

!!! abstract "定义 1.1（含时微扰的设置）"
    设

    $$H(t)=H_0+H'(t),\qquad H_0|n\rangle=E_n|n\rangle,$$

    其中 $H_0$ 不显含时间，$\{|n\rangle\}$ 是正交归一完备基，$H'(t)$ 在 $t_0$ 之后施加且远小于未微扰体系的能标。把态展开为

    $$|\psi(t)\rangle=\sum_n c_n(t)e^{-iE_nt/\hbar}|n\rangle.$$

    系数 $c_n(t)$ 是相互作用绘景中的概率振幅；没有微扰时 $c_n$ 为常数。设初态为 $|k\rangle$，即 $c_n(t_0)=\delta_{nk}$。

!!! abstract "命题 1.1（振幅方程）"
    在上述设置下，$c_m(t)$ 满足

    $$i\hbar\dot c_m(t)=\sum_n H'_{mn}(t)e^{i\omega_{mn}t}c_n(t),\qquad \omega_{mn}=\frac{E_m-E_n}{\hbar},$$

    其中 $H'_{mn}(t)=\langle m|H'(t)|n\rangle$。

??? note "推导"
    **要证**：从含时薛定谔方程与展开式出发，得到系数 $c_m(t)$ 的耦合方程。

    **已知**：$H(t)=H_0+H'(t)$；$H_0|n\rangle=E_n|n\rangle$；$\{|n\rangle\}$ 正交归一；$|\psi(t)\rangle=\sum_n c_n(t)e^{-iE_nt/\hbar}|n\rangle$。

    **第一步（代入方程）**：把展开式代入 $i\hbar\partial_t|\psi\rangle=(H_0+H')|\psi\rangle$。时间导数给出

    $$i\hbar\sum_n\dot c_n e^{-iE_nt/\hbar}|n\rangle+\sum_n E_nc_ne^{-iE_nt/\hbar}|n\rangle,$$

    右端的 $H_0$ 项给出同一个 $\sum_n E_nc_ne^{-iE_nt/\hbar}|n\rangle$，两端相消，只剩

    $$i\hbar\sum_n\dot c_n(t)e^{-iE_nt/\hbar}|n\rangle=\sum_n c_n(t)e^{-iE_nt/\hbar}H'(t)|n\rangle.$$

    **第二步（投影）**：左乘 $\langle m|$，用 $\langle m|n\rangle=\delta_{mn}$ 得

    $$i\hbar\dot c_m(t)e^{-iE_mt/\hbar}=\sum_n c_n(t)e^{-iE_nt/\hbar}H'_{mn}(t).$$

    **第三步（乘相位）**：两端乘 $e^{iE_mt/\hbar}$，用 $\omega_{mn}=(E_m-E_n)/\hbar$，即得命题中的方程。

    **结论**：在相互作用绘景中，含时微扰问题化成概率振幅之间的线性耦合方程。$\square$

## 2. 一阶跃迁振幅与跃迁概率

微扰很小时，不必解整个耦合方程组：在方程右端保留零阶的 $c_n=\delta_{nk}$，就能得到一阶修正。这相当于只允许从初态 $k$ 出发的一次跳转。

!!! abstract "定理 2.1（一阶跃迁振幅）"
    在 $H'$ 的一阶近似下，

    $$c_n(t)=\delta_{nk}+\frac{1}{i\hbar}\int_{t_0}^{t}H'_{nk}(t')e^{i\omega_{nk}t'}\,\mathrm dt'+O(H'^2).$$

    对 $n\ne k$，跃迁概率为

    $$P_{k\to n}(t)=|c_n(t)|^2=\frac{1}{\hbar^2}\left|\int_{t_0}^{t}H'_{nk}(t')e^{i\omega_{nk}t'}\,\mathrm dt'\right|^2.$$

??? note "推导"
    **要证**：把振幅方程迭代到 $H'$ 的一阶，得到上述 $c_n(t)$ 与 $P_{k\to n}(t)$。

    **已知**：命题 1.1 的振幅方程；初态条件 $c_n(t_0)=\delta_{nk}$；$H'$ 按一阶截断。

    **第一步（零阶与一阶）**：把 $c_n=\delta_{nk}+c_n^{(1)}+\cdots$ 代入振幅方程。零阶给出 $\dot c_n^{(0)}=0$，与初值一致；一阶方程的右端只保留零阶项，得

    $$i\hbar\dot c_m^{(1)}(t)=H'_{mk}(t)e^{i\omega_{mk}t}.$$

    **第二步（积分）**：从 $t_0$ 到 $t$ 积分，并用 $c_m^{(1)}(t_0)=0$（$m\ne k$），得 $c_m(t)=\frac{1}{i\hbar}\int_{t_0}^{t}H'_{mk}(t')e^{i\omega_{mk}t'}\,\mathrm dt'$；对 $n=k$，一阶修正也由同一个积分给出，合写时补上 $\delta_{nk}$。

    **第三步（概率）**：$n\ne k$ 时 $\delta_{nk}=0$，取模方即得 $P_{k\to n}(t)$。

    **结论**：一阶振幅是微扰矩阵元在振荡因子上的时间积分，跃迁概率是它的模方。$\square$

若在 $0<t<T$ 内施加不随时间变化的 $V$，取 $t_0=0$，则对 $n\ne k$

$$P_{k\to n}(T)=\frac{4|V_{nk}|^2}{\Delta^2}\sin^2\frac{\Delta T}{2\hbar},\qquad \Delta=E_n-E_k.$$

短时间 $T\ll\hbar/|\Delta|$ 时 $P\approx|V_{nk}|^2T^2/\hbar^2$；当 $|\Delta|T\sim\hbar$ 时概率达到第一个极大值。这说明短时跃迁概率按 $T^2$ 增长，而“能量守恒”只在 $|\Delta|T\gg\hbar$ 的长时极限才成为尖锐的约束。

## 3. 周期微扰与费米黄金规则

光场、微波场这类外场常近似为单一频率的简谐扰动。若只看长时间、末态成准连续谱的情形，跃迁概率除以作用时间趋于一个与时间无关的常数，这就是费米黄金规则。

!!! abstract "定理 3.1（周期微扰的跃迁速率）"
    设 $H'(t)=W\cos\omega t$，$W$ 不显含时间，$t_0=0$。在作用时间足够长、末态可看作准连续谱的条件下，从 $k$ 到 $k'$ 的跃迁速率为

    $$w_{k'k}=\frac{\pi}{2\hbar}|W_{k'k}|^2\delta(E_{k'}-E_k-\hbar\omega).$$

    若末态密度为 $\rho(E_{k'})$，则

    $$w_{k'k}=\frac{\pi}{2\hbar}|W_{k'k}|^2\rho(E_{k'})\Big|_{E_{k'}=E_k+\hbar\omega}.$$

??? note "推导"
    **要证**：由一阶振幅公式推出上述长时跃迁速率。

    **已知**：定理 2.1；$H'(t)=W\cos\omega t$；$t_0=0$；初态 $k$；$W$ 不显含时间。

    **第一步（展开余弦）**：$\cos\omega t=(e^{i\omega t}+e^{-i\omega t})/2$，故

    $$c_{k'}=\frac{W_{k'k}}{2i\hbar}\int_0^t e^{i\omega_{k'k}t'}(e^{i\omega t'}+e^{-i\omega t'})\,\mathrm dt'.$$

    **第二步（积分与近共振近似）**：积分得

    $$c_{k'}=-\frac{W_{k'k}}{2\hbar}\left[\frac{e^{i(\omega_{k'k}+\omega)t}-1}{\omega_{k'k}+\omega}+\frac{e^{i(\omega_{k'k}-\omega)t}-1}{\omega_{k'k}-\omega}\right].$$

    近共振时 $\omega\approx\omega_{k'k}$，第一项分母约为 $2\omega$，可略；保留共振项

    $$c_{k'}\approx-\frac{W_{k'k}}{2\hbar}\frac{e^{i\Delta t}-1}{\Delta},\qquad \Delta=\omega_{k'k}-\omega.$$

    **第三步（模方）**：$|e^{i\Delta t}-1|^2=4\sin^2(\Delta t/2)$，故

    $$P_{k'k}(t)=\frac{|W_{k'k}|^2}{\hbar^2}\frac{\sin^2(\Delta t/2)}{\Delta^2}.$$

    **第四步（长时极限）**：用 $\lim_{t\to\infty}\sin^2(\Delta t/2)/\Delta^2=(\pi t/2)\delta(\Delta)$，得

    $$P_{k'k}(t)=\frac{\pi t}{2\hbar^2}|W_{k'k}|^2\delta(\omega_{k'k}-\omega)=\frac{\pi t}{2\hbar}|W_{k'k}|^2\delta(E_{k'}-E_k-\hbar\omega).$$

    除以 $t$ 并换成能量变量，即得定理中的速率；再乘末态密度即得积分形式。

    **结论**：周期微扰的长时间速率由矩阵元模方、能量守恒 $\delta$ 函数与末态密度共同决定。$\square$

式中 $W_{k'k}$ 是扰动振幅 $W$（不是 $\cos$ 的系数 $W/2$）；若把扰动写成 $Ve^{-i\omega t}+V^\dagger e^{i\omega t}$，对应速率为 $2\pi/\hbar|V_{k'k}|^2\delta(\cdots)$，两者一致。$\delta$ 函数表示能量守恒：吸收光子时 $E_{k'}=E_k+\hbar\omega$；另一项给出受激发射，$E_{k'}=E_k-\hbar\omega$。

对孤立的二能级系统，概率并不随时间线性增长，而是在 $\sin^2$ 与饱和之间振荡（见例 2）；只有末态足够密集时，多个 $\operatorname{sinc}^2$ 峰才合成稳定的速率。有限持续时间 $T$ 的脉冲还给出能量宽度 $\Delta E\sim\hbar/T$，因此“严格共振”只在 $T\to\infty$ 时成立。

## 4. 电偶极跃迁与选择定则

原子在光场中主要感受电场；在原子尺度上光波长远大于原子尺寸，电场可视为空间均匀。保留最低阶的偶极作用，

$$H'(t)=-\boldsymbol D\cdot\boldsymbol E_0\cos\omega t,\qquad \boldsymbol D=-e\boldsymbol r,$$

于是速率正比于 $|\langle n'l'm'|\boldsymbol r|nlm\rangle|^2$。跃迁能否发生，归结为这个矢量矩阵元是否为零。

!!! abstract "定理 4.1（电偶极选择定则）"
    对中心力场中的单电子态 $|nlm\rangle$，电偶极跃迁 $|nlm\rangle\to|n'l'm'\rangle$ 的矩阵元非零的必要条件为

    $$\Delta l=l'-l=\pm1,\qquad \Delta m=m'-m=0,\pm1.$$

    $l=l'=0$ 的 $s\to s$ 跃迁被禁戒；自旋不参与电偶极作用，故 $\Delta s=0$。多电子原子的 $LS$ 耦合版本为 $\Delta L=0,\pm1$（$L=L'=0$ 禁戒）、$\Delta S=0$、$\Delta J=0,\pm1$（$J=J'=0$ 禁戒）。

??? note "推导"
    **要证**：从 $\boldsymbol r$ 的矩阵元导出 $\Delta l=\pm1$、$\Delta m=0,\pm1$ 的必要条件。

    **已知**：$\boldsymbol r=(x,y,z)$，$z=r\cos\theta$，$x\pm iy=r\sin\theta e^{\pm i\phi}$；球谐函数正交归一；递推关系

    $$\cos\theta Y_{lm}=a_{lm}Y_{l+1,m}+a_{l-1,m}Y_{l-1,m},\qquad a_{lm}=\sqrt{\frac{(l+1)^2-m^2}{(2l+1)(2l+3)}}.$$

    **第一步（$z$ 分量）**：$\langle n'l'm'|z|nlm\rangle$ 的角向部分是 $\int Y_{l'm'}^*\cos\theta Y_{lm}\,\mathrm d\Omega$。代入递推并利用正交性，只留下 $l'=l\pm1$ 且 $m'=m$ 的项。

    **第二步（$x,y$ 分量）**：$x\pm iy=r\sin\theta e^{\pm i\phi}$ 与 $Y_{lm}$ 的乘积展开为 $Y_{l\pm1,m\pm1}$ 的组合；同样由正交性得 $l'=l\pm1$、$m'=m\pm1$。两式合起来就是 $\Delta l=\pm1$、$\Delta m=0,\pm1$。

    **第三步（宇称核对）**：$\boldsymbol r$ 是奇算符，初末态宇称必须相反；宇称为 $(-1)^l$，故 $l+l'$ 为奇数。角动量相加又要求 $|l-l'|\le1$，于是只能 $l'=l\pm1$。这从对称性上独立验证了第一步与第二步。

    **结论**：电偶极矩阵元非零要求 $\Delta l=\pm1$、$\Delta m=0,\pm1$；这些是必要条件，径向积分仍可能在特定 $n,n'$ 下偶然为零，高阶（如电四极）跃迁则可放宽 $\Delta l$ 的限制。$\square$

线偏振沿 $z$ 的场只能驱动 $\Delta m=0$；圆偏振场对应 $q=\pm1$ 分量，驱动 $\Delta m=\pm1$。选择定则只约束矩阵元是否可能非零，不给出速率大小；具体数值还需计算径向积分。[对称性与守恒律](symmetry-conservation.md) 用转动群和宇称给出了同一结论的群论版本。

## 5. 适用边界与更高阶效应

一阶微扰的前提是跃迁概率远小于 $1$，即微扰在作用时间内没有把初态耗尽。对二能级系统，共振时一阶结果 $P=|W_{k'k}|^2t^2/(4\hbar^2)$ 随 $t$ 无界增长，而精确解是 $\sin^2(|W_{k'k}|t/(2\hbar))$，两者只在 $|W_{k'k}|t/\hbar\ll1$ 时一致。

由此可以划出几条边界。短脉冲或弱场下，一阶微扰可靠；长脉冲强共振时，必须处理 Rabi 振荡、饱和与高阶修正；连续谱中的不可逆衰减（如激发态自发辐射）需要把电磁场量子化并对末态积分，黄金规则只给出速率，不给出线宽与能级移动。有限作用时间 $T$ 还带来能量分辨率 $\Delta E\sim\hbar/T$：离共振越远，一阶概率越小，最大值为 $|W_{k'k}|^2/(\hbar^2\Delta^2)$。

反过来，若外场变化很慢，体系会几乎停留在瞬时本征态上，这是绝热近似；若开关突然，则按旧本征态展开，这是突然近似。两种极限与[近似方法：变分法、WKB 与绝热近似](approximation-methods.md) 中的绝热条件互补。

## 例题

!!! example "例 1（常微扰下的二能级跃迁）"
    二能级系统 $E_2>E_1$，$t=0$ 时处于 $|1\rangle$，$0<t<T$ 内受到 $H'=V$，其中 $V_{12}=V_{21}=v$、$V_{11}=V_{22}=0$。用一阶微扰求 $P_{1\to2}(T)$，讨论短时与小 $\Delta$ 极限，并指出一阶结果何时失效。

??? note "解答"
    由定理 2.1，$\Delta=E_2-E_1$，

    $$P_{1\to2}(T)=\frac{4v^2}{\Delta^2}\sin^2\frac{\Delta T}{2\hbar}.$$

    短时 $T\ll\hbar/\Delta$ 时 $P\approx v^2T^2/\hbar^2$。$\Delta\to0$ 时上式的极限为 $v^2T^2/\hbar^2$，也随 $T^2$ 增长。精确解为 $P=\sin^2(vT/\hbar)$（共振时）；展开到 $(vT/\hbar)^2$ 与一阶结果一致，当 $vT/\hbar\sim1$ 时一阶结果超过 $1$，必须改用精确解或高阶展开。

!!! example "例 2（共振周期微扰与 Rabi 振荡）"
    二能级系统受 $H'=W\cos\omega t$，$W_{12}=W_{21}=w$。取 $\omega=(E_2-E_1)/\hbar$，求短时一阶跃迁概率，并与精确 Rabi 解比较。

??? note "解答"
    共振时 $\Delta=\omega_{21}-\omega=0$。由定理 3.1 的推导，一阶振幅给出

    $$P_{1\to2}(t)=\frac{w^2t^2}{4\hbar^2}.$$

    在旋转波近似下，精确解为

    $$P_{1\to2}(t)=\sin^2\frac{wt}{2\hbar}.$$

    展开 $\sin x\simeq x$ 得 $w^2t^2/(4\hbar^2)$，与一阶一致。可见一阶公式只描述 Rabi 振荡的起始段；当 $wt/(2\hbar)\sim1$ 时概率接近饱和，黄金规则不再适用。

!!! example "例 3（一维无限深势阱的电偶极选择定则）"
    宽 $L$ 的一维无限深势阱中的电子受 $H'(t)=-qE_0x\cos\omega t$ 作用。证明电偶极跃迁只允许 $\Delta n$ 为奇数，并求 $n=1\to2$ 的共振频率与短时跃迁概率。

??? note "解答"
    势阱本征函数 $\varphi_n(x)=\sqrt{2/L}\sin(n\pi x/L)$ 关于阱中心 $x=L/2$ 的宇称为 $(-1)^{n+1}$。$x$ 关于阱中心是奇算符（常数平移不改变非对角矩阵元），故 $m\ne n$ 时 $\langle m|x|n\rangle$ 非零要求 $(-1)^{m+1}(-1)^{n+1}=-1$，即 $m+n$ 为奇数，也就是 $\Delta n$ 为奇数。

    已知 $\langle2|x|1\rangle=-16L/(9\pi^2)$，故共振频率

    $$\omega_{21}=\frac{E_2-E_1}{\hbar}=\frac{3\pi^2\hbar}{2mL^2}.$$

    扰动振幅 $W_{21}=-qE_0\langle2|x|1\rangle$，模方为 $q^2E_0^2(16L/(9\pi^2))^2$。共振时短时概率为

    $$P_{1\to2}(t)=\frac{|W_{21}|^2t^2}{4\hbar^2}=\frac{64q^2E_0^2L^2}{81\pi^4\hbar^2}t^2.$$

## 习题

1. 设 $H'=F\sin\omega t$，$F$ 不显含时间。重复定理 3.1 的推导，求近共振的跃迁速率，并与 $H'=W\cos\omega t$ 的结果比较。
2. 二能级系统受 $H'=V\cos\omega t$。证明 $\omega$ 远离共振（$|\Delta|\gg|V_{12}|/\hbar$）时一阶最大跃迁概率为 $|V_{12}|^2/(\hbar^2\Delta^2)$，并说明微扰论要求 $|V_{12}|\ll\hbar|\Delta|$。
3. 氢原子中判断 $2s\to1s$、$2p\to1s$、$3d\to1s$、$3p\to2s$ 是否允许单光子电偶极跃迁；对允许的 $2p(m=0)\to1s$ 计算角向矩阵元 $\langle Y_{1,0}|\cos\theta|Y_{0,0}\rangle$。

??? note "习题答案"
    **1.** $\sin\omega t=(e^{i\omega t}-e^{-i\omega t})/(2i)$，近共振时保留 $e^{-i\omega t}$ 项，其系数模为 $|F|/2$，与 $\cos$ 情形相同；故速率仍为 $w_{k'k}=\frac{\pi}{2\hbar}|F_{k'k}|^2\delta(E_{k'}-E_k-\hbar\omega)$。

    **2.** 由定理 3.1 的推导，$P(t)=\frac{|V_{12}|^2}{\hbar^2}\frac{\sin^2(\Delta t/2)}{\Delta^2}$。$\sin^2$ 最大值为 $1$，故 $P_{\max}=|V_{12}|^2/(\hbar^2\Delta^2)$。要使一阶概率保持远小于 $1$，必须有 $|V_{12}|\ll\hbar|\Delta|$；否则失谐不够大，微扰论失效。

    **3.** 电偶极选择定则要求 $\Delta l=\pm1$：$2s\to1s$ 的 $\Delta l=0$，禁戒；$2p\to1s$ 的 $\Delta l=-1$，允许；$3d\to1s$ 的 $\Delta l=-2$，禁戒；$3p\to2s$ 的 $\Delta l=-1$，允许。角向部分：$\cos\theta Y_{0,0}=\frac1{\sqrt3}Y_{1,0}$，故矩阵元为 $1/\sqrt3$。

## 相关页面

- 前置：[定态微扰：非简并与简并](perturbation-scattering-stationary.md)——不含时微扰的能级修正。
- 对称性解释：[对称性与守恒律](symmetry-conservation.md)——转动群与宇称给出的选择定则。
- 连续谱：[散射截面与分波分析](perturbation-scattering-cross-section.md)——把矩阵元用于散射态。
- 另一条极限：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)——缓慢变化外场下的绝热定理。
- 多体定态：[密度泛函理论](density-functional-theory.md)——用电子密度处理多电子基态。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
