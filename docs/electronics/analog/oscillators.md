# 信号产生电路

振荡器不需要输入，自己就能把直流电源的能量变成周期信号：文氏桥产生低频正弦，LC 回路产生射频正弦，石英晶体提供极高稳定的时钟，迟滞比较器加 RC 产生方波与三角波。本页给出正弦波振荡的平衡条件与起振条件，讨论三类正弦振荡器与方波、三角波发生器，并说明如何把一种波形整形成另一种。

!!! tip "前置与后续"
    前置：[反馈放大电路](feedback.md) 的正反馈与自激条件、[运算放大电路](opamp.md) 的运放线性电路与滞回比较器。后续：振荡器是[数模与模数转换](../digital/adc-dac.md) 的时钟源，也是通信系统的载波源；波形整形则把模拟世界与数字逻辑连接起来。

## 1. 正弦波振荡的条件

### 1.1 自激与平衡条件

!!! abstract "定义 1.1（正弦波振荡器）"
    不需要外加输入信号，靠电路自身的**正反馈**把直流电源的能量转换成持续的、频率确定的正弦交流输出，这样的电路称为**正弦波振荡器**（oscillator）。它由放大电路、正反馈网络与**选频网络**（frequency-selective network）三部分组成。

与放大器不同，振荡器的输入是“噪声与扰动”，输出却是确定的正弦波。之所以能从扰动中挑出一个频率并把它放大到稳定幅度，是因为选频网络只让 $f_0$ 附近的频率满足相位条件，而幅度条件由放大器的非线性自动收敛。

!!! abstract "定理 1.1（振荡的平衡条件与起振条件）"
    设环路增益 $\dot A\dot F=|\dot A\dot F|e^{j\varphi_{AF}}$。振荡的**平衡条件**为

    $$\dot A\dot F=1\quad\Longleftrightarrow\quad|AF|=1,\ \ \varphi_{AF}=2n\pi\ (n=0,\pm1,\pm2,\dots),$$

    前者称为**幅度平衡条件**，后者称为**相位平衡条件**。**起振条件**要求 $|AF|>1$（相位条件不变）；振幅增大后放大器进入非线性使增益下降，最终自动稳定在 $|AF|=1$，这就是**稳幅**（amplitude stabilization）。

??? note "证明"
    **要证**：平衡条件 $\dot A\dot F=1$（即 $|AF|=1$、$\varphi_{AF}=2n\pi$），起振条件 $|AF|>1$，且稳幅后自动落回 $|AF|=1$。
    
    正反馈时闭环增益为

    $$\dot A_f=\frac{\dot A}{1-\dot A\dot F}.$$

    当 $\dot A\dot F=1$ 时分母为零，$A_f\to\infty$：即使输入为零也能有有限输出，即电路自激。

    从零状态起振时环路增益若小于 $1$，每绕环路一周扰动就被削弱，最终消失；若大于 $1$，扰动被逐周放大，故起振必须 $|AF|>1$。幅度增大后管子或运放进入饱和/截止，实际增益随幅度下降，于是增益恰好落到 $|AF|=1$ 处，振荡幅度稳定。$\square$

### 1.2 相位条件的判别

判断一个电路能否振荡，只需沿反馈环路走一圈看总相移：放大环节的相移 $\varphi_A$ 与反馈网络的相移 $\varphi_F$ 之和必须是 $360^\circ$ 的整数倍。工程上用**瞬时极性法**：设某一瞬时输入端为正，经放大与反馈后回到输入端的信号若也是正（同相），则满足相位条件。

频率由相位条件唯一确定：$\varphi_{AF}(f)=2n\pi$ 的解就是可能振荡的频率。若电路在多个频率上同时满足相位条件，则会出现多频振荡，必须靠选频网络（$Q$ 值足够高）抑制旁频。

## 2. RC 桥式振荡器

### 2.1 文氏桥选频网络

!!! abstract "定理 2.1（文氏桥的选频特性）"
    串并联 $RC$ 网络（串联臂 $R$ 与 $C$，并联臂 $R$ 与 $C$）的传输系数为

    $$\dot F=\frac{1}{3+j\left(\dfrac{f}{f_0}-\dfrac{f_0}{f}\right)},\qquad f_0=\frac{1}{2\pi RC}.$$

    在 $f=f_0$ 时 $\dot F=1/3$、相移为 $0$；偏离 $f_0$ 时相移迅速趋向 $\pm90^\circ$，幅值迅速减小——这就是选频。

??? note "证明"
    **要证**：文氏桥的传输系数 $\dot F=\dfrac{1}{3+j\left(f/f_0-f_0/f\right)}$，且 $f=f_0$ 时 $\dot F=1/3$、相移为零。
    
    串臂阻抗 $Z_1=R+\dfrac{1}{j\omega C}$，并臂阻抗 $Z_2=R\parallel\dfrac{1}{j\omega C}=\dfrac{R}{1+j\omega RC}$，则

    $$\dot F=\frac{Z_2}{Z_1+Z_2}=\frac{1}{1+\dfrac{Z_1}{Z_2}}=\frac{1}{1+\dfrac{(R+1/(j\omega C))(1+j\omega RC)}{R}}.$$

    展开分子：$(R+\dfrac{1}{j\omega C})(1+j\omega RC)=R+j\omega R^2C+\dfrac{1}{j\omega C}+R=2R+j\left(\omega R^2C-\dfrac{1}{\omega C}\right)$。除以 $R$ 得 $2+j\left(\omega RC-\dfrac{1}{\omega RC}\right)$，故

    $$\dot F=\frac{1}{3+j\left(\omega RC-\dfrac{1}{\omega RC}\right)}=\frac{1}{3+j\left(\dfrac{f}{f_0}-\dfrac{f_0}{f}\right)}.$$

    令 $f=f_0=\dfrac{1}{2\pi RC}$，虚部为零，$\dot F=1/3$ 且相移为 $0$。$\square$

### 2.2 振荡频率与起振条件

把文氏桥接在同相比例放大器的反馈支路中：放大器输出经 $RC$ 网络反馈到同相端，构成正反馈；同时用 $R_1$、$R_f$ 构成负反馈支路设定增益。

!!! abstract "定理 2.2（RC 桥式振荡器的频率与增益）"
    振荡频率为

    $$f_0=\frac{1}{2\pi RC},$$

    起振要求同相放大器增益 $A_u=1+R_f/R_1>3$，即 $R_f>2R_1$；稳定振荡时 $A_u=3$。

??? note "证明"
    **要证**：振荡频率 $f_0=\dfrac{1}{2\pi RC}$，起振条件 $A_u=1+\dfrac{R_f}{R_1}>3$（即 $R_f>2R_1$），稳定振荡时 $A_u=3$。
    
    由定理 2.1，在 $f=f_0$ 处反馈网络相移为零、$F=1/3$。放大器为同相放大，相移在音频段可视为零，故环路总相移为零，相位条件满足。

    幅度条件要求 $|AF|>1$，即 $A_u/3>1$，得 $A_u>3$，也就是 $1+R_f/R_1>3$，即 $R_f>2R_1$。稳幅后增益恰好为 $3$，故 $R_f=2R_1$ 是稳定振荡的平衡点。$\square$

实际电路必须让 $R_f$ 略大于 $2R_1$ 才能可靠起振，再用非线性元件实现稳幅：把 $R_f$ 换成负温度系数的热敏电阻（幅度增大时温度升高、阻值下降，增益回落），或并联两只反向二极管（大信号时导通使等效阻值下降）。

!!! example "例 2.1（文氏桥参数设计）"
    要求振荡频率 $f_0=1\,\mathrm{kHz}$，电容取 $C=0.01\,\mathrm{\mu F}$。求电阻 $R$ 与起振所需的增益，并给出一组实用参数。

??? note "解答"
    由定理 2.2，

    $$R=\frac{1}{2\pi f_0C}=\frac{1}{2\pi\times10^3\times10^{-8}}\approx1.59\times10^4\,\mathrm{\Omega}\approx15.9\,\mathrm{k\Omega}.$$

    起振要求 $A_u>3$，即 $R_f>2R_1$。取 $R_1=10\,\mathrm{k\Omega}$，则 $R_f$ 至少 $20\,\mathrm{k\Omega}$；为可靠起振取 $22\,\mathrm{k\Omega}$（$A_u=3.2$），再由热敏电阻或二极管稳幅使稳态增益回到 $3$。$\square$

## 3. LC 振荡器与石英晶体振荡器

### 3.1 LC 并联谐振回路

!!! abstract "定理 3.1（LC 回路的谐振频率与品质因数）"
    理想 $LC$ 并联回路的谐振频率为

    $$f_0=\frac{1}{2\pi\sqrt{LC}}.$$

    计入电感与电容的损耗电阻 $R$ 后，回路的**品质因数**（quality factor）为 $Q=\dfrac{1}{R}\sqrt{\dfrac{L}{C}}$，谐振时阻抗呈纯电阻且达到最大值 $R_p=\dfrac{L}{RC}=Q^2R$。$Q$ 越高，选频越尖锐，频率稳定度越好。

??? note "证明（谐振频率）"
    **要证**：谐振频率 $f_0=\dfrac{1}{2\pi\sqrt{LC}}$，且谐振时回路阻抗为纯电阻 $R_p\approx\dfrac{L}{RC}=Q^2R$。
    
    并联回路的总导纳为

    $$Y=j\omega C+\frac{1}{R+j\omega L}=j\omega C+\frac{R-j\omega L}{R^2+\omega^2L^2}.$$

    谐振时 $Y$ 为纯实数，虚部为零：

    $$\omega C=\frac{\omega L}{R^2+\omega^2L^2}\ \Longrightarrow\ \omega^2=\frac{1}{LC}-\frac{R^2}{L^2}.$$

    当 $R$ 很小时 $\omega^2\approx1/(LC)$，即 $f_0\approx\dfrac{1}{2\pi\sqrt{LC}}$；此时实部 $R/(R^2+\omega^2L^2)\approx RC/L$，故 $R_p\approx L/(RC)$。$\square$

### 3.2 变压器反馈式与三点式振荡器

**变压器反馈式**振荡器用副边绕组把输出反馈到输入，靠同名端保证相位条件，频率由并联回路决定。它的耦合松、易起振，但绕组分布电容限制频率上限。

**三点式**振荡器把回路三个端点分别接到晶体管的三个电极上，按接法分为**电感三点式**（Hartley）与**电容三点式**（Colpitts）：

电感三点式的振荡频率为

$$f_0=\frac{1}{2\pi\sqrt{(L_1+L_2+2M)C}},$$

电容三点式的振荡频率为

$$f_0=\frac{1}{2\pi\sqrt{L\dfrac{C_1C_2}{C_1+C_2}}}.$$

三点式电路能否振荡，有一个便于记忆的判据：**与发射极相连的两个电抗元件必须同性质，与基极（或栅极）相连的两个电抗元件必须异性质**。满足这一条，环路相移自然为 $360^\circ$；否则不论参数怎么选都不振荡。电容三点式的反馈系数由 $C_1/C_2$ 决定，且极间电容与回路电容并联，故频率稳定度优于电感三点式。

### 3.3 石英晶体振荡器

!!! abstract "定义 3.1（石英晶体的电抗特性）"
    石英晶体（quartz crystal）的等效电路为 $L_q$、$C_q$、$R_q$ 串联后再并联静态电容 $C_0$。它有两个极近的谐振频率：**串联谐振频率** $f_s$ 与**并联谐振频率** $f_p$，两者的表达式见命题 3.2。在 $f_s<f<f_p$ 的极窄区间内晶体呈**感性**，可等效为一个大电感，区间之外呈容性。
    
    由于 $C_q\ll C_0$，两频率只差千分之几；石英的 $Q$ 值可达 $10^5\sim10^6$，故频率稳定度可达 $10^{-6}\sim10^{-9}$，是电子系统中最稳定的时钟源。

!!! abstract "命题 3.2（石英晶体的谐振频率）"
    设石英晶体等效电路中的动态电感为 $L_q$、动态电容为 $C_q$、静态电容为 $C_0$，则串联谐振频率与并联谐振频率分别为
    
    $$f_s=\frac{1}{2\pi\sqrt{L_qC_q}},\qquad f_p=f_s\sqrt{1+\frac{C_q}{C_0}}.$$

??? note "证明（并联谐振频率）"
    **要证**：晶体的串联谐振频率 $f_s=\dfrac{1}{2\pi\sqrt{L_qC_q}}$，并联谐振频率 $f_p=f_s\sqrt{1+\dfrac{C_q}{C_0}}$。
    
    晶体阻抗为串联支路与 $C_0$ 的并联：

    $$Z=\frac{\left(j\omega L_q+\dfrac{1}{j\omega C_q}\right)\cdot\dfrac{1}{j\omega C_0}}{j\omega L_q+\dfrac{1}{j\omega C_q}+\dfrac{1}{j\omega C_0}}.$$

    分子为零给出串联谐振 $\omega_s=1/\sqrt{L_qC_q}$；分母为零给出并联谐振

    $$\omega_p L_q=\frac{1}{\omega_p}\left(\frac{1}{C_q}+\frac{1}{C_0}\right)\ \Longrightarrow\ \omega_p=\frac{1}{\sqrt{L_qC_q}}\sqrt{1+\frac{C_q}{C_0}}=\omega_s\sqrt{1+\frac{C_q}{C_0}}.$$

    故 $f_p\approx f_s\left(1+\dfrac{C_q}{2C_0}\right)$，两者仅相差 $C_q/(2C_0)$，如 $C_q=0.02\,\mathrm{pF}$、$C_0=5\,\mathrm{pF}$ 时只差 $0.2\%$。$\square$

## 4. 方波与三角波发生器

### 4.1 方波发生器

把**滞回比较器**的输出经 $R$ 对电容充放电，电容电压又送回比较器的输入端，就得到**方波发生器**：电容在 $+U_T$ 与 $-U_T$ 两条阈值之间往复充放电，输出在 $\pm U_{om}$ 之间翻转。

!!! abstract "定理 4.1（方波发生器的振荡频率）"
    设比较器输出饱和电压为 $\pm U_{om}$，同相端由 $R_1$（接输出）与 $R_2$（接地）分压，则阈值为 $\pm U_T=\pm\dfrac{R_2}{R_1+R_2}U_{om}$，振荡频率为

    $$f=\frac{1}{2RC\ln\left(1+\dfrac{2R_2}{R_1}\right)}.$$

??? note "证明"
    **要证**：方波发生器的振荡频率 $f=\dfrac{1}{2RC\ln\left(1+\dfrac{2R_2}{R_1}\right)}$。
    
    设 $v_o=+U_{om}$，电容由 $-U_T$ 向 $+U_{om}$ 充电，一阶响应为

    $$v_C(t)=U_{om}-(U_{om}+U_T)e^{-t/(RC)}.$$

    当 $v_C$ 上升到 $+U_T$ 时输出翻转，解出所需时间

    $$e^{t/(RC)}=\frac{U_{om}+U_T}{U_{om}-U_T}\ \Longrightarrow\ t=RC\ln\frac{1+k}{1-k},\qquad k=\frac{U_T}{U_{om}}=\frac{R_2}{R_1+R_2}.$$

    而 $\dfrac{1+k}{1-k}=\dfrac{(R_1+R_2)+R_2}{(R_1+R_2)-R_2}=1+\dfrac{2R_2}{R_1}$。下半周过程完全对称，周期为 $2t$，故 $f=\dfrac{1}{2t}=\dfrac{1}{2RC\ln\left(1+\dfrac{2R_2}{R_1}\right)}$。$\square$

!!! example "例 4.1（方波发生器参数）"
    某方波发生器 $R=10\,\mathrm{k\Omega}$、$C=0.01\,\mathrm{\mu F}$、$R_1=R_2=10\,\mathrm{k\Omega}$，运放输出饱和电压 $\pm10\,\mathrm{V}$。求阈值、频率与输出波形要点。

??? note "解答"
    阈值 $U_T=\dfrac{10}{20}\times10=5\,\mathrm{V}$，即电容在 $\pm5\,\mathrm{V}$ 之间摆动。由定理 4.1，

    $$f=\frac{1}{2\times10^4\times10^{-8}\times\ln\left(1+\dfrac{2\times10}{10}\right)}=\frac{1}{2\times10^{-4}\times\ln3}\approx4.55\times10^3\,\mathrm{Hz}.$$

    输出为 $\pm10\,\mathrm{V}$ 的对称方波，电容电压为指数充放电的“准三角波”，频率约 $4.55\,\mathrm{kHz}$；占空比由充放电时间常数是否对称决定，本例为 $50\%$。$\square$

### 4.2 三角波与锯齿波

在方波发生器后接一级**积分器**，方波就变成三角波：积分器的时间常数固定，输入方波幅度恒定，输出便是斜率恒定的斜坡。若把积分器输出再送回比较器构成闭环，则三角波的幅度由比较器阈值决定，频率与方波发生器相同。

若让电容充电与放电走不同的电阻支路（用两只二极管分别引导电流），上升与下降的斜率就不相等，三角波变成**锯齿波**，占空比可调。示波器扫描电路与 PWM 调制器都使用这种波形。

### 4.3 波形整形

实际系统中常需要把一种波形变成另一种，常见手段有三类：

- **施密特触发器整形**：把缓慢变化、带噪声的正弦或三角波整形成边沿陡峭的方波。滞回特性使其对噪声不敏感，是数字输入接口的标准电路；
- **微分与积分变换**：方波经 $RC$ 微分得尖脉冲，经积分得三角波；三角波经微分回到方波；
- **单稳态触发器**：把宽度不规则的脉冲整形成固定宽度的脉冲，用于定时与延时；数字系统中常用 $555$ 定时器或石英振荡加分频器得到精确时钟。

## 例题

!!! example "例 5.1（电容三点式振荡器）"
    某电容三点式振荡器 $L=100\,\mathrm{\mu H}$、$C_1=100\,\mathrm{pF}$、$C_2=1000\,\mathrm{pF}$。求振荡频率；若把 $C_2$ 增大到 $2000\,\mathrm{pF}$，频率如何变化？

??? note "解答"
    回路等效电容为两电容串联：

    $$C=\frac{C_1C_2}{C_1+C_2}=\frac{100\times1000}{1100}\approx90.9\,\mathrm{pF},$$

    $$f_0=\frac{1}{2\pi\sqrt{LC}}=\frac{1}{2\pi\sqrt{100\times10^{-6}\times90.9\times10^{-12}}}\approx1.67\times10^6\,\mathrm{Hz}.$$

    若 $C_2=2000\,\mathrm{pF}$，则 $C\approx95.2\,\mathrm{pF}$，$f_0\approx1.63\,\mathrm{MHz}$。可见改变 $C_2$ 主要影响反馈系数而非频率，这正是电容三点式频率稳定度高的原因。$\square$

!!! example "例 5.2（三角波发生器）"
    三角波发生器由方波发生器与积分器闭环构成：比较器输出 $\pm10\,\mathrm{V}$，阈值 $\pm U_T$，积分器 $R=10\,\mathrm{k\Omega}$、$C=0.05\,\mathrm{\mu F}$。若要求三角波峰峰值 $4\,\mathrm{V}$，求 $U_T$ 与振荡频率。

??? note "解答"
    三角波由 $-U_T$ 线性上升到 $+U_T$，故峰峰值 $2U_T=4\,\mathrm{V}$，即 $U_T=2\,\mathrm{V}$。斜坡斜率为

    $$\frac{\mathrm{d}v_o}{\mathrm{d}t}=\frac{U_{om}}{RC}=\frac{10}{10^4\times5\times10^{-8}}=2\times10^4\,\mathrm{V/s},$$

    从 $-2\,\mathrm{V}$ 升到 $+2\,\mathrm{V}$ 需 $\Delta t=\dfrac{4}{2\times10^4}=2\times10^{-4}\,\mathrm{s}$，故周期 $4\times10^{-4}\,\mathrm{s}$，频率 $f=2.5\,\mathrm{kHz}$。$\square$

## 习题

1. 用瞬时极性法判断：某变压器反馈式振荡器的反馈绕组接反（同名端反接）时能否振荡？为什么？
2. 文氏桥振荡器要求 $f_0=2\,\mathrm{kHz}$，取 $C=0.02\,\mathrm{\mu F}$，求 $R$；取 $R_1=10\,\mathrm{k\Omega}$，求起振所需的 $R_f$ 范围。
3. 石英晶体的 $f_s=1\,\mathrm{MHz}$、$C_q=0.02\,\mathrm{pF}$、$C_0=5\,\mathrm{pF}$，求 $f_p$；并说明为什么晶体的频率稳定度远高于 $LC$ 回路。
4. 方波发生器 $R_1=20\,\mathrm{k\Omega}$、$R_2=10\,\mathrm{k\Omega}$、$R=20\,\mathrm{k\Omega}$、$C=0.05\,\mathrm{\mu F}$，输出饱和电压 $\pm12\,\mathrm{V}$。求阈值与频率。

??? note "习题答案"
    **1.** 不能振荡。反馈绕组反接使反馈信号与输入反相，环路总相移变成 $180^\circ$ 而非 $360^\circ$，相位条件不满足；此时电路成为负反馈放大器，只会稳定放大扰动而不会起振。

    **2.** $R=\dfrac{1}{2\pi f_0C}=\dfrac{1}{2\pi\times2000\times2\times10^{-8}}\approx3.98\,\mathrm{k\Omega}$。起振要求 $A_u>3$，即 $R_f>2R_1=20\,\mathrm{k\Omega}$；稳态平衡时 $R_f=20\,\mathrm{k\Omega}$，实用取 $22\,\mathrm{k\Omega}$ 并由稳幅元件自动回落。

    **3.** $f_p=f_s\sqrt{1+C_q/C_0}=10^6\times\sqrt{1+0.004}\approx1.002\times10^6\,\mathrm{Hz}$。晶体等效 $Q$ 值达 $10^5\sim10^6$，且工作频率由晶片的机械谐振决定，受温度与电路参数影响极小；$LC$ 回路的 $Q$ 通常只有几十到几百，故稳定度低 $3\sim4$ 个数量级。

    **4.** $U_T=\dfrac{R_2}{R_1+R_2}U_{om}=\dfrac{10}{30}\times12=4\,\mathrm{V}$，阈值 $\pm4\,\mathrm{V}$。

    $$f=\frac{1}{2RC\ln(1+2R_2/R_1)}=\frac{1}{2\times2\times10^4\times5\times10^{-8}\times\ln2}\approx721\,\mathrm{Hz}.$$

## 相关页面

- 先修：[反馈放大电路](feedback.md)（正反馈与自激）、[运算放大电路](opamp.md)（滞回比较器、积分器）
- 后续：[数模与模数转换](../digital/adc-dac.md)（采样时钟与量化）、[时序逻辑电路分析与设计](../digital/sequential.md)（时钟源与同步）
- 关联主题：[频率响应与多级放大](frequency-response.md)（选频网络的带宽与 $Q$）、[功率放大与直流稳压电源](power-supply.md)（电源纹波对相位噪声的影响）
- 器件基础：[双极型晶体管](bjt.md)、[场效应管](mosfet.md)（振荡器中的放大管）
