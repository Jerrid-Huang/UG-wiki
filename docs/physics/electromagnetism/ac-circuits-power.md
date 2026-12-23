# 交流电路与电力输送

直流电路中只有电阻保持电压与电流同相；当电源随时间作简谐变化时，电感与电容也参与电压、电流的分配，并带来相位差、谐振与功率因数问题。本页用相量与复阻抗建立正弦稳态电路的计算方法，再讨论平均功率、谐振、交流电桥、变压器和高压输电的物理图像。

!!! tip "前置与后续"
    - 前置：[电磁感应与暂态过程](induction-transients.md)（法拉第定律、自感与互感、RL 与 RLC 暂态）、[稳恒电流与电路](steady-current-circuits.md)（基尔霍夫定律与 RC 暂态）与[静电场：库仑定律、高斯定理与电势](electrostatics.md)（电容）
    - 后续：[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（时变场与电磁波）、[模拟电子技术](../../electronics/analog/index.md)（器件模型与电路分析方法）

## 1. 交流电的产生与描述

同步发电机让线圈在匀强磁场中以角速度 $\omega$ 匀速转动，每匝磁通按 $\Phi=\Phi_m\cos\omega t$ 变化；由法拉第电磁感应定律，$N$ 匝线圈中的电动势为 $\mathcal E(t)=N\omega\Phi_m\sin\omega t=\mathcal E_m\sin\omega t$。磁极对数 $P$ 与转速 $n$（$\mathrm{r/min}$）决定频率 $f=Pn/60$，电力系统常用 $50\ \mathrm{Hz}$ 或 $60\ \mathrm{Hz}$；非正弦周期波可分解为不同频率的简谐分量，因此只需研究正弦稳态。

在似稳条件（quasi-steady condition）$l\ll\lambda$ 下（$l$ 为电路尺寸，$\lambda$ 为工作波长），同一时刻各处的电流、电压可用集总参数描述；$50\ \mathrm{Hz}$ 时 $\lambda\approx6.0\times10^6\ \mathrm{m}$，一般电子线路远小于它。此时欧姆定律与基尔霍夫定律照常适用，只是各量随时间作同步简谐变化。

!!! abstract "定义 1.1（简谐交流电学量）"
    电动势、电压与电流随时间按余弦规律变化时，可统一写成 $A(t)=A_m\cos(\omega t+\varphi_A)$，其中 $A_m$ 为峰值，$\varphi_A$ 为初相位，$\omega=2\pi f=2\pi/T$ 为圆频率（$T$ 为周期）；瞬时值记作 $u(t),i(t)$。

!!! abstract "定理 1.1（交流电的有效值）"
    把有效值（root-mean-square value, rms）$I$ 定义为与交流电流 $i(t)=I_m\cos(\omega t+\varphi_i)$ 在同一电阻 $R$ 上一周期内产生相同焦耳热的直流电流，则

    $$I=\sqrt{\frac1T\int_0^T i^2\,dt}=\frac{I_m}{\sqrt2}\approx0.707I_m .$$

    电压同理有 $U=U_m/\sqrt2$；因此 $220\ \mathrm{V}$ 市电的峰值为 $220\sqrt2\approx311\ \mathrm{V}$，交流电表读数通常指有效值。

??? note "推导"
    **要证**：$I=I_m/\sqrt2$。

    **已知**：(1) 有效值定义 $I^2RT=\int_0^T i^2R\,dt$；(2) $i=I_m\cos(\omega t+\varphi_i)$。

    **第一步**：消去 $R,T$，得 $I^2=\frac1T\int_0^T I_m^2\cos^2(\omega t+\varphi_i)\,dt$。

    **第二步**：用 $\cos^2x=\frac12(1+\cos2x)$，被积函数为 $\frac{I_m^2}{2}[1+\cos(2\omega t+2\varphi_i)]$；余弦项在整周期上积分为零，故 $I^2=\frac12I_m^2$。

    **结论**：$I=I_m/\sqrt2$，电压同理。$\square$

## 2. 交流元件与相量法

设电阻、电感、电容值分别为 $R,L,C$。直流电路中只有电阻一种基本元件；在交流电路中，电感因自感电动势而阻碍电流变化，电容因充放电使电流超前电压，两者都使电压与电流不再同相。描述一个元件必须同时给出幅度比和相位差。

!!! abstract "定义 2.1（阻抗与相位差）"
    设元件两端电压与电流为 $u=U_m\cos(\omega t+\varphi_u)$、$i=I_m\cos(\omega t+\varphi_i)$。定义阻抗（impedance）$Z=U_m/I_m=U/I$ 与相位差（phase difference）$\varphi=\varphi_u-\varphi_i$：$Z$ 描述幅度比，$\varphi$ 描述电压超前电流的相位角。

!!! abstract "定理 2.1（三种理想元件的阻抗与相位差）"
    对纯电阻、纯电容、纯电感，分别有

    $$Z_R=R,\ \varphi_R=0;\qquad Z_C=\frac1{\omega C},\ \varphi_C=-\frac\pi2;\qquad Z_L=\omega L,\ \varphi_L=\frac\pi2 .$$

    电容电压落后电流 $90^\circ$，电感电压超前电流 $90^\circ$；其中 $X_L=\omega L$ 为感抗、$X_C=(\omega C)^{-1}$ 为容抗，它们分别与频率成正比、反比，故电感通低频阻高频、电容通高频阻低频。

??? note "推导"
    **要证**：上述三个元件的阻抗与相位差关系。

    **已知**：(1) 定义 2.1 中的 $Z$、$\varphi$；(2) 电阻 $u=Ri$；(3) 电容 $q=Cu$、$i=dq/dt$；(4) 电感 $u=L\,di/dt$。

    **第一步**（电阻）：$u=Ri$ 使电压与电流同相，故 $U_m=RI_m$、$\varphi_R=0$、$Z_R=R$。

    **第二步**（电容）：取 $i=I_m\cos(\omega t+\varphi_i)$，积分得 $q=\frac{I_m}{\omega}\sin(\omega t+\varphi_i)$，于是 $u=q/C=\frac{I_m}{\omega C}\cos(\omega t+\varphi_i-\frac\pi2)$，故 $Z_C=\frac1{\omega C}$、$\varphi_C=-\frac\pi2$。

    **第三步**（电感）：取 $i=I_m\cos(\omega t+\varphi_i)$，则 $u=L\frac{di}{dt}=\omega LI_m\cos(\omega t+\varphi_i+\frac\pi2)$，故 $Z_L=\omega L$、$\varphi_L=+\frac\pi2$。

    **结论**：三个元件的 $Z$ 与 $\varphi$ 如上。$\square$

两个同频率简谐量相加仍是同频率简谐量；把简谐量用以角速度 $\omega$ 旋转的矢量表示、取其在基准轴上的投影作为瞬时值，就得到相量（phasor）法。取电流为基准，RC 串联有 $Z=\sqrt{R^2+(\omega C)^{-2}}$、$\varphi=-\arctan[(\omega CR)^{-1}]$，RL 串联则 $Z=\sqrt{R^2+(\omega L)^2}$、$\varphi=\arctan(\omega L/R)$。矢量图直观，但元件增多时相位关系难以画准，下面改用复数把几何运算化为代数运算。

## 3. 复阻抗与交流电路的计算

既然同频率简谐量可以相量相加，就能把它们统一写成复数；引入虚数单位 $\mathrm{j}$ 后，求导与积分只乘除 $\mathrm{j}\omega$，微分方程化为代数方程。

!!! abstract "定义 3.1（复数表示与复阻抗）"
    把简谐量写作 $\tilde A=A_m\mathrm{e}^{\mathrm{j}(\omega t+\varphi_A)}$，其中 $\mathrm{j}$ 为虚数单位，瞬时值为 $\operatorname{Re}\tilde A$；于是 $\frac{d\tilde A}{dt}=\mathrm{j}\omega\tilde A$、$\int\tilde A\,dt=\tilde A/(\mathrm{j}\omega)$。复电压与复电流之比

    $$\frac{\tilde U}{\tilde I}=\frac{U_m}{I_m}\mathrm{e}^{\mathrm{j}(\varphi_u-\varphi_i)}=Z\mathrm{e}^{\mathrm{j}\varphi}=\tilde Z$$

    称为复阻抗（complex impedance），其模为阻抗 $Z=U/I$，辐角为相位差 $\varphi=\varphi_u-\varphi_i$。三种纯元件的复阻抗是 $\tilde Z_R=R$、$\tilde Z_C=(\mathrm{j}\omega C)^{-1}=-\mathrm{j}/(\omega C)$、$\tilde Z_L=\mathrm{j}\omega L$，故复数形式的欧姆定律为 $\tilde U=\tilde I\tilde Z$。

!!! abstract "定理 3.1（复数形式的电路方程）"
    在似稳条件下，串联时总复阻抗为 $\tilde Z=\tilde Z_1+\tilde Z_2$，并联时为 $\tilde Z^{-1}=\tilde Z_1^{-1}+\tilde Z_2^{-1}$，与直流电阻的串并联规则相同；节点与回路的复方程为

    $$\sum\tilde I=0,\qquad \sum\tilde I_n\tilde Z_n=\sum\tilde{\mathcal E}_k .$$

    其中 $\tilde I_n,\tilde Z_n$ 为第 $n$ 个元件的复电流与复阻抗，$\tilde{\mathcal E}_k$ 为第 $k$ 个电源电动势的复数表示。这与直流电路方程形式一致，区别只是电阻换成复阻抗、实数换成复数；若两个电感之间存在互感 $M$，回路方程再补上 $\mathrm{j}\omega M\tilde I$ 项。

??? note "推导"
    **要证**：复阻抗的串并联规则与复数形式的基尔霍夫方程成立。

    **已知**：(1) 定义 3.1 的 $\tilde U=\tilde I\tilde Z$；(2) 似稳条件下瞬时基尔霍夫定律与元件电压电流关系逐项成立。

    **第一步**（串联）：串联电流相同，$\tilde U=\tilde U_1+\tilde U_2=\tilde I(\tilde Z_1+\tilde Z_2)$，故 $\tilde Z=\tilde Z_1+\tilde Z_2$。

    **第二步**（并联）：并联电压相同，$\tilde I=\tilde I_1+\tilde I_2=\tilde U(\tilde Z_1^{-1}+\tilde Z_2^{-1})$，故 $\tilde Z^{-1}=\tilde Z_1^{-1}+\tilde Z_2^{-1}$。

    **第三步**（节点与回路）：各节点电流和、各回路电压降代数和在每一时刻为零，逐项替换为复数表示即得 $\sum\tilde I=0$、$\sum\tilde I_n\tilde Z_n=\sum\tilde{\mathcal E}_k$。

    **结论**：复数电路方程与直流形式一致。$\square$

## 4. 交流电的功率与功率因数

电压与电流间有相位差时，瞬时功率可正可负；工程上更关心一周期内的平均功率，它才是被负载消耗或转化的功率。

!!! abstract "定义 4.1（瞬时功率与平均功率）"
    交流电路的瞬时功率（instantaneous power）为 $P(t)=u(t)i(t)$：$P>0$ 表示元件从电源吸收能量，$P<0$ 表示元件把储存的能量送回电源。一个周期 $T$ 内的平均功率（average power）定义为 $\bar P=\frac1T\int_0^T P(t)\,dt$。

!!! abstract "定理 4.1（平均功率与功率因数）"
    设 $u=U_m\cos(\omega t+\varphi_u)$、$i=I_m\cos(\omega t+\varphi_i)$，则

    $$P(t)=\frac{U_mI_m}{2}\big[\cos(2\omega t+\varphi_u+\varphi_i)+\cos\varphi\big],\qquad \bar P=UI\cos\varphi,$$

    其中 $\varphi=\varphi_u-\varphi_i$。$\cos\varphi$ 称为功率因数（power factor）。纯电阻 $\varphi=0$，$\bar P=UI=I^2R$；纯电感或纯电容 $\varphi=\pm\pi/2$，$\bar P=0$，它们只周期性地吸能、放能而不消耗平均功率。

??? note "推导"
    **要证**：$\bar P=UI\cos\varphi$。

    **已知**：(1) $P(t)=u(t)i(t)$，$\bar P=\frac1T\int_0^T P(t)\,dt$（定义 4.1）；(2) $u=U_m\cos(\omega t+\varphi_u)$、$i=I_m\cos(\omega t+\varphi_i)$；(3) $U=U_m/\sqrt2$、$I=I_m/\sqrt2$（定理 1.1）。

    **第一步**：用积化和差 $2\cos a\cos b=\cos(a-b)+\cos(a+b)$，得 $P(t)=\frac{U_mI_m}{2}[\cos(2\omega t+\varphi_u+\varphi_i)+\cos(\varphi_u-\varphi_i)]$。

    **第二步**：从 $0$ 到 $T$ 积分，第一项是 $2\omega$ 的整周期余弦，积分为零；第二项为常数 $\cos\varphi$，积分为 $T\cos\varphi$，除以 $T$ 得 $\bar P=\frac12U_mI_m\cos\varphi$。

    **结论**：代入有效值即得 $\bar P=UI\cos\varphi$。$\square$

!!! abstract "定义 4.2（视在功率、有功功率与无功功率）"
    称 $S=UI$ 为视在功率（apparent power），$P=UI\cos\varphi$ 为有功功率（active power），$Q=UI\sin\varphi$ 为无功功率（reactive power），三者满足 $S^2=P^2+Q^2$，功率因数 $\cos\varphi=P/S$，单位依次为 $\mathrm{V\cdot A}$、$\mathrm{W}$、$\mathrm{var}$。若把复阻抗写成 $\tilde Z=r+\mathrm{j}x$，则 $r=Z\cos\varphi$、$x=Z\sin\varphi$，于是 $P=I^2r$、$Q=I^2x$：电阻分量反映能量消耗（不限于焦耳热），电抗分量反映能量的往复交换。

实际负载多为感性（$\varphi>0$），其无功电流在线路中往复流动却不做功。在负载两端并联电容可提供超前的无功电流，抵消一部分感性无功，使总电流与线路损耗减小而负载有功功率不变；不能用串联电容提高功率因数，因为那会降低负载实际得到的电压。例如一台视在功率为 $50\ \mathrm{MV\cdot A}$ 的发电机，若 $\cos\varphi=0.6$ 只能输出 $30\ \mathrm{MW}$ 有功，提高到 $0.8$ 后能输出 $40\ \mathrm{MW}$。

## 5. 谐振、品质因数与交流电桥

当感抗与容抗在某频率下大小相等而相消时，电路呈纯电阻性，电流达到最大；这种谐振（resonance）是无线电选频、滤波与振荡电路的基础。交流电桥（AC bridge）则利用平衡方程同时测定未知阻抗的模与相位。

!!! abstract "定理 5.1（RLC 串联谐振）"
    RLC 串联电路的阻抗与相位差为

    $$Z=\sqrt{R^2+\Big(\omega L-\frac1{\omega C}\Big)^2},\qquad \varphi=\arctan\frac{\omega L-(\omega C)^{-1}}{R}.$$

    当 $\omega L=(\omega C)^{-1}$ 时，$Z$ 最小、电流最大、$\varphi=0$，电路出现串联谐振；谐振角频率与频率为 $\omega_0=1/\sqrt{LC}$、$f_0=1/(2\pi\sqrt{LC})$。

??? note "推导"
    **要证**：$Z$ 在 $\omega_0=1/\sqrt{LC}$ 处取最小值且 $\varphi=0$。

    **已知**：(1) 定理 3.1 的串联复阻抗 $\tilde Z=R+\mathrm{j}[\omega L-(\omega C)^{-1}]$；(2) 定义 3.1 中 $\tilde Z_R=R$、$\tilde Z_L=\mathrm{j}\omega L$、$\tilde Z_C=(\mathrm{j}\omega C)^{-1}$。

    **第一步**：由 $\tilde Z=\tilde Z_R+\tilde Z_L+\tilde Z_C$ 得 $Z=\sqrt{R^2+X^2}$、$\varphi=\arctan(X/R)$，其中 $X=\omega L-(\omega C)^{-1}$。

    **第二步**：$Z$ 最小等价于 $X=0$，即 $\omega_0^2=1/(LC)$；此时 $\varphi=\arctan0=0$，$Z=R$ 为最小值。

    **结论**：谐振频率 $\omega_0=1/\sqrt{LC}$、$f_0=\omega_0/(2\pi)$，结论成立。$\square$

!!! abstract "定义 5.1（品质因数）"
    谐振电路的品质因数（quality factor）记作 $Q$，定义为无功功率与有功功率之比；对 RLC 串联谐振电路，取特征电抗 $\omega_0L$（或 $(\omega_0C)^{-1}$），于是

    $$Q=\frac{\omega_0L}{R}=\frac1R\sqrt{\frac LC}=2\pi\frac{W_S}{W_R},$$

    其中 $W_S$ 是电路储存的电磁能，$W_R$ 是每周期电阻消耗的能量。谐振时电感与电容上的电压有效值满足 $U_L=U_C=QU$（$Q$ 为电压放大倍数）；通频带宽度 $\Delta f=f_0/Q$，$Q$ 越大谐振峰越尖锐、选频能力越强。

并联谐振时总阻抗最大、总电流最小，支路电流可达总电流的 $Q$ 倍，此时 $Q$ 表现为电流放大倍数。

!!! abstract "定理 5.2（交流电桥的平衡条件）"
    四臂复阻抗为 $\tilde Z_1,\tilde Z_2,\tilde Z_3,\tilde Z_4$ 的交流电桥，桥支路电流为零时达到平衡，平衡条件为

    $$\tilde Z_1\tilde Z_4=\tilde Z_2\tilde Z_3,$$

    等价于模 $Z_1Z_4=Z_2Z_3$ 与辐角 $\varphi_1+\varphi_4=\varphi_2+\varphi_3$ 两个方程。两个方程可同时确定两个未知量，因此电容桥或电感桥一次测量就能同时给出待测元件的电容（或电感）与损耗电阻。

??? note "推导"
    **要证**：平衡条件 $\tilde Z_1\tilde Z_4=\tilde Z_2\tilde Z_3$。

    **已知**：(1) 平衡时桥支路电流为零，故 $\tilde I_1=\tilde I_3$、$\tilde I_2=\tilde I_4$；(2) 电桥两对节点等势，故 $\tilde U_1=\tilde U_2$、$\tilde U_3=\tilde U_4$；(3) $\tilde U_k=\tilde I_k\tilde Z_k$。

    **第一步**：由 $\tilde U_1=\tilde U_2$ 得 $\tilde I_1\tilde Z_1=\tilde I_2\tilde Z_2$；由 $\tilde U_3=\tilde U_4$ 得 $\tilde I_1\tilde Z_3=\tilde I_2\tilde Z_4$。

    **第二步**：两式相除消去电流，得 $\tilde Z_1/\tilde Z_3=\tilde Z_2/\tilde Z_4$，整理即 $\tilde Z_1\tilde Z_4=\tilde Z_2\tilde Z_3$；取模与辐角即得两个实数条件。

    **结论**：平衡方程成立。$\square$

电容桥取待测臂 $\tilde Z_1=R_x-\mathrm{j}/(\omega C_x)$、第二臂为纯电容 $\tilde Z_2=-\mathrm{j}/(\omega C_2)$、第三臂为电阻 $\tilde Z_3=R_3$、第四臂为 $R_4$ 与 $C_4$ 并联；代入平衡条件并分别比较实部与虚部，得 $R_x=R_3C_4/C_2$、$C_x=C_2R_4/R_3$，同一组读数即可同时给出电容与其损耗电阻。

## 6. 变压器与电力输送

变压器（transformer）靠铁芯中的交变磁通把能量从初级线圈传到次级线圈。它不改变频率，却能在近乎不损失功率的前提下改变电压、电流，并把负载阻抗按匝数比的平方变换；这三个作用使它成为电力输送与信号匹配的核心器件。

!!! abstract "定理 6.1（理想变压器的变压、变流与阻抗变换）"
    初级、次级匝数为 $N_1,N_2$，铁芯中公共磁通峰值为 $\Phi_m$，初、次级电压、电动势与电流有效值分别为 $U_1,U_2$、$\mathcal E_1,\mathcal E_2$ 与 $I_1,I_2$；副边负载阻抗为 $Z$，从原边看进去的等效阻抗为 $Z'$。忽略漏磁通、绕组电阻与铁损时，由法拉第电磁感应定律得有效值 $\mathcal E=2\pi fN\Phi_m/\sqrt2\approx4.44fN\Phi_m$，因此

    $$\frac{U_1}{U_2}=\frac{\mathcal E_1}{\mathcal E_2}=\frac{N_1}{N_2}=K,\qquad \frac{I_1}{I_2}=\frac{N_2}{N_1}=\frac1K,\qquad |Z'|=K^2|Z|.$$

    其中 $K=N_1/N_2$ 为匝数比。电压比由法拉第定律与匝数比得到，电流比由两侧功率相等 $U_1I_1\approx U_2I_2$ 得到；$|Z'|=K^2|Z|$ 表示副边接负载 $Z$ 时，从原边看进去的等效阻抗被放大 $K^2$ 倍，可用于阻抗匹配；$K>1$ 为降压，$K<1$ 为升压。

??? note "推导"
    **要证**：$U_1/U_2=N_1/N_2=K$、$I_1/I_2=N_2/N_1$、$|Z'|=K^2|Z|$。

    **已知**：(1) 法拉第电磁感应定律 $\mathcal E(t)=-N\,d\Phi/dt$；(2) 理想条件：无漏磁、绕组电阻为零、铁芯损耗为零；(3) 能量守恒 $P_1=P_2$（$P_1,P_2$ 为输入、输出功率）。

    **第一步**（电压比）：设 $\Phi=\Phi_m\cos\omega t$，则电动势有效值 $\mathcal E=N\omega\Phi_m/\sqrt2=\sqrt2\pi fN\Phi_m\approx4.44fN\Phi_m$；忽略绕组压降时有 $U_1\approx\mathcal E_1$、$U_2\approx\mathcal E_2$，相比得 $U_1/U_2=N_1/N_2=K$。

    **第二步**（电流比）：理想变压器 $U_1I_1=U_2I_2$，结合电压比得 $I_1/I_2=U_2/U_1=N_2/N_1$。

    **第三步**（阻抗变换）：副边 $U_2/I_2=|Z|$，原边看到的等效阻抗 $|Z'|=U_1/I_1=(KU_2)/(I_2/K)=K^2|Z|$。

    **结论**：变压、变流与阻抗变换关系成立。$\square$

带负载后，初级电流随次级电流增大，绕组内部压降使 $U_2$ 略降；用电压变化率 $\Delta U\%=(U_{20}-U_2)/U_{20}\times100\%$ 描述稳压程度（$U_{20}$ 为空载次级电压）。铜损来自绕组电阻，铁损来自磁滞与涡流（铁芯用相互绝缘的硅钢片叠成）；变压器效率 $\eta=P_2/P_1=P_2/(P_2+\Delta P_{\mathrm{Cu}}+\Delta P_{\mathrm{Fe}})$（$P_1,P_2$ 为输入、输出功率，$\Delta P_{\mathrm{Cu}},\Delta P_{\mathrm{Fe}}$ 分别为铜损与铁损），大容量变压器可达 $98\%$–$99\%$。

三相（three-phase）对称输电时，线电压为 $U$、线电流为 $I$、每相功率因数为 $\cos\varphi$，输送功率 $P=\sqrt3UI\cos\varphi$。若每相线路电阻为 $R$，总损耗 $\Delta P=3I^2R$；代入 $I=P/(\sqrt3U\cos\varphi)$ 与 $R=\rho_ed/A_{\mathrm{c}}$ 得

$$\Delta P=3I^2R=\frac{\rho_e P^2d}{U^2A_{\mathrm{c}}\cos^2\varphi},$$

其中 $\rho_e$ 是导线电阻率、$d$ 是输电距离、$A_{\mathrm{c}}$ 是导线截面积。$P,d,\rho_e,\cos\varphi$ 一定时，升压减小 $\Delta P$ 并减小所需导线截面；但电压不能无限升高，绝缘、杆塔与变电站造价随电压上升，需在降损与建设成本之间折中。

## 例题

!!! example "例 1.1（RLC 串联谐振与功率）"
    $R=10\,\Omega$、$L=0.2\,\mathrm{H}$、$C=500\,\mu\mathrm{F}$ 串联，接在有效值 $U=100\,\mathrm{V}$、$\omega=100\,\mathrm{rad/s}$ 的电源上。求阻抗、电流、相位差、有功功率、功率因数，以及 $U_L,U_C$、品质因数和通频带宽度。

??? note "解答"
    **第一步**（建模）：先求 $\omega_0=1/\sqrt{LC}=1/\sqrt{0.2\times500\times10^{-6}}=100\,\mathrm{rad/s}$，恰等于电源角频率，电路处于串联谐振；此时 $X_L=\omega L=20\,\Omega$、$X_C=1/(\omega C)=20\,\Omega$ 相消，$Z=R=10\,\Omega$。

    **第二步**（用定理）：$I=U/Z=10\,\mathrm{A}$，$\varphi=0$，$P=UI\cos\varphi=1000\,\mathrm{W}$，$S=UI=1000\,\mathrm{V\cdot A}$，$\cos\varphi=1$。

    **第三步**（计算）：$U_L=IX_L=200\,\mathrm{V}$、$U_C=IX_C=200\,\mathrm{V}$，$Q=U_L/U=2$；$f_0=\omega_0/(2\pi)\approx15.9\,\mathrm{Hz}$，$\Delta f=f_0/Q\approx7.96\,\mathrm{Hz}$。

    **第四步**（核对）：由 $Q=(1/R)\sqrt{L/C}$ 得 $\sqrt{0.2/(500\times10^{-6})}/10=2$，与 $U_L/U$ 一致；$Q$ 的定义 5.1 与步骤三相符。$\square$

!!! example "例 1.2（升压变压器与线路损耗）"
    一台理想升压变压器初级 $1000$ 匝、次级 $20000$ 匝，把 $U_1=200\,\mathrm{V}$、$P=4\,\mathrm{kW}$ 的电功率升压后，经总电阻 $R=5\,\Omega$ 的线路输送。求次级电压、电流与线路损耗；若不升压、直接以 $200\,\mathrm{V}$ 输送，损耗为多少？

??? note "解答"
    **第一步**（建模）：变比 $K=N_1/N_2=1/20$，由定理 6.1 的电压比 $U_2=U_1/K=4000\,\mathrm{V}$；理想变压器 $P=U_1I_1=U_2I_2=4\,\mathrm{kW}$，故 $I_2=P/U_2=1\,\mathrm{A}$，$I_1=P/U_1=20\,\mathrm{A}$。

    **第二步**（计算）：升压后线路损耗 $\Delta P=I_2^2R=5\,\mathrm{W}$；不升压直接输送时 $I=I_1=20\,\mathrm{A}$，损耗 $I^2R=2000\,\mathrm{W}$。

    **第三步**（核对）：电压提高 $20$ 倍使电流降为原来的 $1/20$，损耗降到 $1/400$；这由 $P=UI$ 与 $\Delta P=I^2R$ 即可解释，也是远距离输电采用高压的原因。$\square$

## 习题

1. 已知某电阻两端的电压 $u=311\cos(314t+30^\circ)\,\mathrm{V}$，$R=100\,\Omega$。求峰值、有效值、频率、周期、电流有效值及电阻的平均功率。
2. $R=50\,\Omega$、$L=0.1\,\mathrm{H}$、$C=20\,\mu\mathrm{F}$ 串联，接在有效值 $220\,\mathrm{V}$、$\omega=1000\,\mathrm{rad/s}$ 的电源上。求复阻抗、电流、有功功率与功率因数。

??? note "习题答案"
    **1.** $U_m=311\,\mathrm{V}$，$U=U_m/\sqrt2\approx220\,\mathrm{V}$；$\omega=314\,\mathrm{rad/s}$，$f=\omega/(2\pi)\approx50\,\mathrm{Hz}$，$T\approx0.020\,\mathrm{s}$；$I=U/R\approx2.2\,\mathrm{A}$，$P=UI\approx484\,\mathrm{W}$。

    **2.** $\tilde Z=R+\mathrm{j}(\omega L-1/(\omega C))=50+\mathrm{j}(100-50)=50+\mathrm{j}50\,\Omega$，模 $Z=50\sqrt2\approx70.7\,\Omega$、辐角 $\varphi=45^\circ$；$I=U/Z\approx3.11\,\mathrm{A}$，$P=I^2R\approx484\,\mathrm{W}$，$\cos\varphi=\sqrt2/2\approx0.707$。

## 相关页面

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：电磁感应、自感互感与磁场能量。
- [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)：时变场与电磁波。
- [模拟电子技术](../../electronics/analog/index.md)：实际元件的模型与电路分析方法。
