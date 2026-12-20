# 交流电路与电力输送

直流电路里只有电阻在起作用；当电源随时间简谐变化时，电感和电容也参与电流、电压的分配，并带来相位差、谐振与功率因数等问题。本页先描述正弦交流电与三种理想元件，再建立复数阻抗法，随后讨论平均功率、谐振与交流电桥，最后回到变压器和高压输电的物理图像。

!!! tip "前置与后续"
    - 前置：[稳恒电流与磁场](magnetostatics.md)（电磁感应、自感与互感、磁场能量）与[静电场](electrostatics.md)（电容）
    - 后续：[麦克斯韦方程组与电磁波](maxwell-waves.md)（时变场与电磁波）、[模拟电路](../../electronics/analog/index.md)（器件模型与电路分析方法）

## 1. 交流电的产生与描述

同步发电机让线圈在匀强磁场中以角速度 $\omega$ 转动，每匝磁通为 $\Phi=BS\cos\omega t$；由法拉第定律，$N$ 匝线圈中的电动势为 $\mathcal E=NBS\omega\sin\omega t=\mathcal E_m\sin\omega t$。磁极对数为 $P$、转速为 $n$（转/分）时频率为 $f=Pn/60$，电力系统常用 50 Hz 或 60 Hz；实际波形还可能是矩形脉冲、锯齿波等非正弦周期波，但周期波形都可按傅里叶级数分解为一系列不同频率的简谐分量，因此研究正弦稳态足以处理一般周期信号。

只要电路尺寸满足似稳条件 $l\ll\lambda=cT=c/f$，同一时刻各处的电流、电压仍可用集总参数描述。50 Hz 时 $\lambda=3\times10^8/50=6\times10^6\,\mathrm{m}$，一般电子线路远小于它；此时欧姆定律与基尔霍夫定律照常适用，只是各量随时间作同步的简谐变化。

!!! abstract "定义 1.1（简谐交流电学量）"
    电动势、电压与电流随时间按余弦规律变化时，可统一写作 $A(t)=A_m\cos(\omega t+\varphi_A)$，其中 $A_m$ 为峰值（振幅），$\varphi_A$ 为初相位，$\omega=2\pi f=2\pi/T$ 为圆频率。相位 $\omega t+\varphi_A$ 决定该时刻的大小和变化趋势；本页用 $U,I$ 表示有效值，$U_m,I_m$ 表示峰值，瞬时值记作 $u(t),i(t)$。

!!! abstract "定理 1.1（交流电的有效值）"
    令交流电 $i(t)=I_m\cos(\omega t+\varphi_i)$ 与直流电 $I$ 分别通过同一电阻 $R$，若一周期内产生的热量相同，则

    $$I=\sqrt{\frac1T\int_0^T i^2\,dt}=\frac{I_m}{\sqrt2}\approx0.707I_m .$$

    电压同理有 $U=U_m/\sqrt2$；因此 220 V 市电的峰值为 $220\sqrt2\approx311\,\mathrm{V}$，交流电表的读数通常也指有效值。

??? note "推导"
    **要证**：$I=I_m/\sqrt2$。

    **已知**：(1) 有效值定义 $I^2RT=\int_0^T i^2R\,dt$；(2) $i=I_m\cos(\omega t+\varphi_i)$。

    **第一步**：由定义消去 $R,T$，得 $I^2=\frac1T\int_0^T I_m^2\cos^2(\omega t+\varphi_i)\,dt$。

    **第二步**：用 $\cos^2x=\frac12(1+\cos2x)$，被积函数为 $\frac{I_m^2}{2}[1+\cos(2\omega t+2\varphi_i)]$；余弦项在整周期上积分为零，只剩常数项，故 $I^2=\frac12I_m^2$。

    **结论**：$I=I_m/\sqrt2$，电压同理。$\square$

## 2. 交流元件与相量法

直流电路只有电阻一种基本元件；在交流电路中，电感因自感电动势而阻碍电流变化，电容因充放电而让电流超前电压，两者都使电压与电流不再同相。要描述一个元件，必须同时给出幅度比和相位差。

!!! abstract "定义 2.1（阻抗与相位差）"
    设元件两端电压与电流为 $u=U_m\cos(\omega t+\varphi_u)$、$i=I_m\cos(\omega t+\varphi_i)$。定义阻抗 $Z=U_m/I_m=U/I$ 与相位差 $\varphi=\varphi_u-\varphi_i$：$Z$ 描述幅度比，$\varphi$ 描述时间上的超前或落后。由于有相位差，瞬时值之比一般不是常数。

!!! abstract "定理 2.1（三种理想元件的阻抗与相位差）"
    对纯电阻、纯电容、纯电感，分别有

    $$Z_R=R,\ \varphi_R=0;\qquad Z_C=\frac1{\omega C},\ \varphi_C=-\frac\pi2;\qquad Z_L=\omega L,\ \varphi_L=\frac\pi2 .$$

    电容电压落后电流 $90^\circ$，电感电压超前电流 $90^\circ$；容抗与频率成反比，感抗与频率成正比，所以电容“通高频、阻低频”，电感“通低频、阻高频”。

??? note "推导"
    **要证**：上述三个元件的阻抗与相位差关系。

    **已知**：(1) 定义 2.1 中的 $Z$、$\varphi$；(2) 电阻 $u=Ri$；(3) 电容 $q=Cu$、$i=dq/dt$；(4) 电感 $u=L\,di/dt$。

    **第一步**（电阻）：$u=Ri$ 使电压与电流同相，故 $U_m=RI_m$、$\varphi_R=0$、$Z_R=R$。

    **第二步**（电容）：取 $i=I_m\cos(\omega t+\varphi_i)$，积分得 $q=\frac{I_m}{\omega}\sin(\omega t+\varphi_i)$，于是 $u=q/C=\frac{I_m}{\omega C}\cos(\omega t+\varphi_i-\frac\pi2)$，故 $Z_C=\frac1{\omega C}$、$\varphi_C=-\frac\pi2$。

    **第三步**（电感）：取 $i=I_m\cos(\omega t+\varphi_i)$，则 $u=L\frac{di}{dt}=\omega LI_m\cos(\omega t+\varphi_i+\frac\pi2)$，故 $Z_L=\omega L$、$\varphi_L=+\frac\pi2$。

    **结论**：三个元件的 $Z$ 与 $\varphi$ 如上。$\square$

实际元件往往三种性质并存：线绕电阻除电阻外还有匝间分布电容和绕线电感，频率升高时它们可能取代电阻成为主导。

两个同频率简谐量相加仍是同频率简谐量。把 $a_1=A_1\cos(\omega t+\varphi_1)$ 与 $a_2=A_2\cos(\omega t+\varphi_2)$ 展开合并（三角函数法），得合成振幅与相位

$$A=\sqrt{A_1^2+A_2^2+2A_1A_2\cos(\varphi_2-\varphi_1)},\qquad \tan\varphi=\frac{A_1\sin\varphi_1+A_2\sin\varphi_2}{A_1\cos\varphi_1+A_2\cos\varphi_2}.$$

这正是平面内的矢量合成：把简谐量用一个以角速度 $\omega$ 旋转的矢量表示，取其在实轴上的投影作为瞬时值，就得到相量（矢量图）法。取电流为基准，RC 串联有 $U=\sqrt{U_R^2+U_C^2}$，故 $Z=\sqrt{R^2+(\omega C)^{-2}}$、$\varphi=-\arctan[(\omega CR)^{-1}]$；RL 串联则 $Z=\sqrt{R^2+(\omega L)^2}$、$\varphi=\arctan(\omega L/R)$；RC 并联有 $Z=[R^{-2}+(\omega C)^2]^{-1/2}$、$\varphi=-\arctan(\omega CR)$。矢量图直观，但元件数目增多时，各矢量之间的相位关系很难逐一画准，下面用复数法把这类几何运算变成代数运算。

## 3. 复阻抗与交流电路的计算

既然同频率的简谐量可以相量相加，就能把它们统一写成复数；求导和积分在复数表示下只乘除 $\mathrm{j}\omega$，微分方程因此化为代数方程。

!!! abstract "定义 3.1（复数表示与复阻抗）"
    把简谐量写作 $\tilde A=A_m\mathrm{e}^{\mathrm{j}(\omega t+\varphi_A)}$，其瞬时值为 $\operatorname{Re}\tilde A$；于是 $\frac{d\tilde A}{dt}=\mathrm{j}\omega\tilde A$、$\int\tilde A\,dt=\tilde A/(\mathrm{j}\omega)$。复电压与复电流之比

    $$\frac{\tilde U}{\tilde I}=\frac{U_m}{I_m}\mathrm{e}^{\mathrm{j}(\varphi_u-\varphi_i)}=Z\mathrm{e}^{\mathrm{j}\varphi}=\tilde Z$$

    称为复阻抗，其模为阻抗 $Z=U/I$，辐角为相位差 $\varphi=\varphi_u-\varphi_i$。三种纯元件的复阻抗是 $\tilde Z_R=R$、$\tilde Z_C=(\mathrm{j}\omega C)^{-1}=-\mathrm{j}/(\omega C)$、$\tilde Z_L=\mathrm{j}\omega L$，故复数形式的欧姆定律为 $\tilde U=\tilde I\tilde Z$。

!!! abstract "定理 3.1（复数形式的电路方程）"
    串联时总复阻抗为 $\tilde Z=\tilde Z_1+\tilde Z_2$，并联时为 $\tilde Z^{-1}=\tilde Z_1^{-1}+\tilde Z_2^{-1}$，与直流电阻的串并联规则相同。在似稳条件下，节点与回路的复方程为

    $$\sum\tilde I=0,\qquad \sum\tilde I_n\tilde Z_n=\sum\tilde{\mathcal E}_k .$$

    它们与直流电路方程形式一致，区别只是电阻换成复阻抗、实数换成复数；若两个电感之间存在互感 $M$，在回路方程中再补上 $\mathrm{j}\omega M\tilde I$ 项即可。

## 4. 交流电的功率与功率因数

由于电压与电流间有相位差，瞬时功率可正可负；工程上更关心一个周期内的平均功率，它才是真正被负载消耗（或转化）的功率。

!!! abstract "定义 4.1（瞬时功率与平均功率）"
    交流电路的瞬时功率为 $P(t)=u(t)i(t)$：$P>0$ 表示元件从电源吸收能量，$P<0$ 表示元件把储存的能量送回电源。一个周期 $T$ 内的平均功率定义为 $\bar P=\frac1T\int_0^T P(t)\,dt$。

!!! abstract "定理 4.1（平均功率与功率因数）"
    设 $u=U_m\cos(\omega t+\varphi_u)$、$i=I_m\cos(\omega t+\varphi_i)$，则

    $$P(t)=\frac{U_mI_m}{2}\big[\cos(2\omega t+\varphi_u+\varphi_i)+\cos\varphi\big],\qquad \bar P=UI\cos\varphi,$$

    其中 $\varphi=\varphi_u-\varphi_i$。$\cos\varphi$ 称为功率因数。纯电阻 $\varphi=0$，$\bar P=UI=I^2R$；纯电感或纯电容 $\varphi=\pm\pi/2$，$\bar P=0$，它们只周期性地吸能、放能而不消耗平均功率。

??? note "推导"
    **要证**：$\bar P=UI\cos\varphi$。

    **已知**：(1) $P(t)=u(t)i(t)$，$\bar P=\frac1T\int_0^T P(t)\,dt$（定义 4.1）；(2) $u=U_m\cos(\omega t+\varphi_u)$、$i=I_m\cos(\omega t+\varphi_i)$；(3) $U=U_m/\sqrt2$、$I=I_m/\sqrt2$（定理 1.1）。

    **第一步**：用积化和差 $2\cos a\cos b=\cos(a-b)+\cos(a+b)$，得 $P(t)=\frac{U_mI_m}{2}[\cos(2\omega t+\varphi_u+\varphi_i)+\cos(\varphi_u-\varphi_i)]$。

    **第二步**：从 $0$ 到 $T$ 积分，第一项是 $2\omega$ 的整周期余弦，积分为零；第二项为常数 $\cos\varphi$，积分为 $T\cos\varphi$，除以 $T$ 得 $\bar P=\frac12U_mI_m\cos\varphi$。

    **结论**：代入有效值即得 $\bar P=UI\cos\varphi$。$\square$

!!! abstract "定义 4.2（视在功率、有功功率与无功功率）"
    称 $S=UI$ 为视在功率，$P=UI\cos\varphi$ 为有功功率，$Q=UI\sin\varphi$ 为无功功率，三者满足 $S^2=P^2+Q^2$，功率因数 $\cos\varphi=P/S$，单位依次为 $\mathrm{V\cdot A}$、$\mathrm{W}$、$\mathrm{var}$。若把复阻抗写成 $\tilde Z=r+\mathrm{j}x$，则 $r=Z\cos\varphi$、$x=Z\sin\varphi$，于是 $P=I^2r$、$Q=I^2x$：有功电阻反映能量消耗（不限于焦耳热），电抗反映能量的往复交换。

实际负载多为感性（$\varphi>0$），其无功电流在线路中往复流动却不做功。在负载两端并联电容，可提供超前的无功电流以抵消一部分感性无功，使总电流与线路损耗减小而负载有功功率不变；不能用串联电容提高功率因数，因为那会降低负载实际得到的电压。例如一台视在功率为 50 MV·A 的发电机，若 $\cos\varphi=0.6$ 只能输出 30 MW 有功，提高到 0.8 后能输出 40 MW，设备潜力得到更充分利用。

## 5. 谐振、品质因数与交流电桥

当感抗与容抗在某频率下大小相等而相消时，电路呈现纯电阻性，电流达到最大；这种谐振现象是无线电选频、滤波与许多振荡电路的基础。交流电桥则利用两个平衡方程同时测定未知阻抗的模与相位。

!!! abstract "定理 5.1（RLC 串联谐振）"
    RLC 串联电路的阻抗与相位差为

    $$Z=\sqrt{R^2+\Big(\omega L-\frac1{\omega C}\Big)^2},\qquad \varphi=\arctan\frac{\omega L-(\omega C)^{-1}}{R}.$$

    当 $\omega_0L=(\omega_0C)^{-1}$ 时，$Z$ 最小、电流最大、$\varphi=0$，电路出现串联谐振；谐振角频率与频率为 $\omega_0=1/\sqrt{LC}$、$f_0=1/(2\pi\sqrt{LC})$。

!!! abstract "定义 5.1（品质因数）"
    谐振电路的品质因数记作 $Q$，它定义为无功功率与有功功率之比；对 RLC 串联谐振电路，取特征电抗 $\omega_0L$（或 $(\omega_0C)^{-1}$），于是

    $$Q=\frac{\omega_0L}{R}=\frac1R\sqrt{\frac LC}=2\pi\frac{W_S}{W_R},$$

    其中 $W_S$ 是电路储存的电磁能，$W_R$ 是每周期电阻消耗的能量。谐振时 $U_L=U_C=QU$（$Q$ 为电压放大倍数）；$Q$ 越大，谐振峰越尖锐，通频带宽度 $\Delta f=f_0/Q$ 越窄，选频能力越强。并联谐振时总阻抗最大、总电流最小，支路电流可达总电流的 $Q$ 倍，此时 $Q$ 表现为电流放大倍数。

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

例如测量电容的桥路：待测臂 $\tilde Z_1=R_x-\mathrm{j}/(\omega C_x)$，第二臂为纯电容 $\tilde Z_2=-\mathrm{j}/(\omega C_2)$，第三臂为电阻 $\tilde Z_3=R_3$，第四臂为 $R_4$ 与 $C_4$ 并联。代入平衡条件并分别比较实部与虚部，得 $R_x=R_3C_4/C_2$、$C_x=C_2R_4/R_3$；同一组读数同时给出电容与其损耗电阻。电感桥同理，用已知电容作第三、四臂可测出电感量与损耗。

## 6. 变压器与电力输送

变压器靠铁芯中的交变磁通把能量从初级线圈传到次级线圈。它不改变频率，却能在近乎不损失功率的前提下改变电压、电流，并把负载阻抗按匝数比的平方变换；这三个作用使它成为电力输送与信号匹配的核心器件。

!!! abstract "定理 6.1（理想变压器的变压、变流与阻抗变换）"
    初级、次级匝数为 $N_1,N_2$，铁芯中公共磁通峰值为 $\Phi_m$。忽略漏磁通、绕组电阻与铁损时，由 $\mathcal E=-N\,d\Phi/dt$ 得有效值 $E=2\pi fN\Phi_m/\sqrt2\approx4.44fN\Phi_m$，因此

    $$\frac{U_1}{U_2}=\frac{E_1}{E_2}=\frac{N_1}{N_2}=K,\qquad \frac{I_1}{I_2}=\frac{N_2}{N_1}=\frac1K,\qquad |Z'|=K^2|Z|.$$

    前两式由电压比与能量守恒 $U_1I_1\approx U_2I_2$ 得到；$|Z'|=K^2|Z|$ 表示副边接负载 $Z$ 时，从原边看进去的等效阻抗被放大 $K^2$ 倍，可用于阻抗匹配。$K>1$ 为降压，$K<1$ 为升压。

??? note "推导"
    **要证**：$U_1/U_2=N_1/N_2=K$、$I_1/I_2=N_2/N_1$、$|Z'|=K^2|Z|$。

    **已知**：(1) 法拉第定律 $\mathcal E=-N\,d\Phi/dt$；(2) 理想条件：无漏磁、绕组电阻为零、铁芯损耗为零；(3) 能量守恒 $P_1=P_2$。

    **第一步**（电压比）：设 $\Phi=\Phi_m\cos\omega t$，则 $E=N\omega\Phi_m/\sqrt2=\sqrt2\pi fN\Phi_m\approx4.44fN\Phi_m$；由 $U_1\approx E_1$、$U_2\approx E_2$ 相比得 $U_1/U_2=N_1/N_2=K$。

    **第二步**（电流比）：理想变压器 $U_1I_1=U_2I_2$，结合电压比得 $I_1/I_2=U_2/U_1=N_2/N_1$。

    **第三步**（阻抗变换）：副边 $U_2/I_2=|Z|$，原边看到的等效阻抗 $|Z'|=U_1/I_1=(KU_2)/(I_2/K)=K^2|Z|$。

    **结论**：变压、变流与阻抗变换关系成立。$\square$

带负载后，初级电流随次级电流增大，绕组内部压降使 $U_2$ 略降；用电压变化率 $\Delta U\%=(U_{20}-U_2)/U_{20}\times100\%$ 描述稳压程度，供电变压器通常控制在 5% 左右。铜损来自绕组电阻，铁损来自磁滞与涡流（铁芯用相互绝缘的硅钢片叠成）；变压器效率 $\eta=P_2/P_1=P_2/(P_2+\Delta P_{\rm Cu}+\Delta P_{\rm Fe})$，大容量变压器可达 98%–99%。

!!! abstract "定理 6.2（三相输电的线路损耗）"
    三相对称输电时，线电压为 $U$、线电流为 $I$、每相负载功率因数为 $\cos\varphi$，输送功率 $P=\sqrt3UI\cos\varphi$。若每相线路电阻为 $R$，总损耗为 $3I^2R$；把 $I=P/(\sqrt3U\cos\varphi)$ 与 $R=\rho L/S$ 代入得

    $$\Delta P=3I^2R=\frac{\rho P^2L}{U^2S\cos^2\varphi},$$

    其中 $\rho$ 是导线电阻率、$L$ 是输电距离、$S$ 是导线截面积。$P,L,\rho,\cos\varphi$ 一定时，$\Delta P$ 随 $U^2$ 反比下降、随 $S$ 反比下降：升压既减小损耗，又可减小导线截面。

例如总电阻 $5\,\Omega$ 的线路输送 $4\,\mathrm{kW}$：以 $200\,\mathrm{V}$ 输电时电流为 $20\,\mathrm{A}$，损耗 $2000\,\mathrm{W}$；改用 $4000\,\mathrm{V}$ 时电流降到 $1\,\mathrm{A}$，损耗仅 $5\,\mathrm{W}$。但电压不能无限升高：绝缘、杆塔与变电站的造价随电压上升，要在降损与建设成本之间折中。工程上按距离选择电压等级，例如 200–300 km 采用 220 kV、约 100 km 采用 110 kV、约 50 km 采用 35 kV；直流输电在架空线超过约 600 km、电缆超过约 40 km 时更经济，且能毫秒级调节功率、连接不同步或不同频率的交流系统。

特斯拉线圈是一个共振变压器：市电经升压变压器给初级 $L_PC_P$ 回路充电，打火器触发放电，次级由电感 $L_S$ 的立式线圈和顶端电容 $C_t$（另有对地电容 $C_s$）构成另一回路。两回路频率分别为

$$f_P=\frac1{2\pi\sqrt{L_PC_P}},\qquad f_S=\frac1{2\pi\sqrt{L_S(C_s+C_t)}},$$

调节到 $L_PC_P=L_S(C_s+C_t)$ 时发生共振能量吸收，次级顶端电压为 $U_S=U_P\sqrt{\eta C_P/(C_s+C_t)}$（$\eta$ 为传输效率），可产生几十万伏的高频电压并击穿空气放电。这种用两个同频 LC 回路通过近场耦合交换能量的思路，也是无线输电的基本物理图像。

## 例题

!!! example "例 1.1（补偿分压器的频率无关条件）"
    一个分压器由两个 RC 并联臂串联而成：上臂 $R_1\parallel C_1$，下臂 $R_2\parallel C_2$，输入 $\tilde U$，从下臂取输出 $\tilde U_2$。要使 $\tilde U_2/\tilde U=R_2/(R_1+R_2)$ 与频率无关，$R_1,C_1,R_2,C_2$ 应满足什么条件？

??? note "解答"
    **第一步**：并联臂的复阻抗为 $\tilde Z_1=\frac{R_1}{1+\mathrm{j}\omega R_1C_1}$、$\tilde Z_2=\frac{R_2}{1+\mathrm{j}\omega R_2C_2}$。

    **第二步**：串联分压给出 $\frac{\tilde U_2}{\tilde U}=\frac{\tilde Z_2}{\tilde Z_1+\tilde Z_2}$；要求它恒等于 $\frac{R_2}{R_1+R_2}$，等价于 $\frac{\tilde Z_1}{\tilde Z_2}=\frac{R_1}{R_2}$。

    **第三步**：代入得 $\frac{\tilde Z_1}{\tilde Z_2}=\frac{R_1}{R_2}\cdot\frac{1+\mathrm{j}\omega R_2C_2}{1+\mathrm{j}\omega R_1C_1}$；要对所有 $\omega$ 等于 $R_1/R_2$，必须有 $1+\mathrm{j}\omega R_2C_2=1+\mathrm{j}\omega R_1C_1$，即 $R_1C_1=R_2C_2$。此时两个电容的补偿作用使分压比不随频率改变。$\square$

!!! example "例 1.2（RLC 串联电路的谐振与功率）"
    $R=10\,\Omega$、$L=0.2\,\mathrm{H}$、$C=500\,\mu\mathrm{F}$ 串联，接在有效值 $U=100\,\mathrm{V}$、$\omega=100\,\mathrm{rad/s}$ 的电源上。求阻抗、电流、相位差、有功功率、功率因数，以及 $U_L,U_C$、品质因数和通频带宽度。

??? note "解答"
    **第一步**：$\omega_0=1/\sqrt{LC}=1/\sqrt{0.2\times500\times10^{-6}}=100\,\mathrm{rad/s}$，恰等于电源角频率，故电路处于串联谐振；此时 $X_L=\omega L=20\,\Omega$、$X_C=1/(\omega C)=20\,\Omega$ 相消，$Z=R=10\,\Omega$。

    **第二步**：$I=U/Z=10\,\mathrm{A}$，$\varphi=0$；$P=UI\cos\varphi=1000\,\mathrm{W}$，视在功率 $S=UI=1000\,\mathrm{V\cdot A}$，功率因数 $\cos\varphi=1$。

    **第三步**：$U_L=IX_L=200\,\mathrm{V}$、$U_C=IX_C=200\,\mathrm{V}$，$Q=U_L/U=2$（也可由 $Q=(1/R)\sqrt{L/C}$ 核对）；$f_0=\omega_0/(2\pi)\approx15.9\,\mathrm{Hz}$，$\Delta f=f_0/Q\approx7.96\,\mathrm{Hz}$。$\square$

!!! example "例 1.3（升压变压器与线路损耗）"
    一台理想升压变压器初级 1000 匝、次级 20000 匝，把 $U_1=200\,\mathrm{V}$、$P=4\,\mathrm{kW}$ 的电功率升压后，经总电阻 $R=5\,\Omega$ 的线路输送。求次级电压、电流与线路损耗；若不升压、直接以 $200\,\mathrm{V}$ 输送，损耗为多少？

??? note "解答"
    **第一步**：变比 $K=N_1/N_2=1/20$，由电压比 $U_2=U_1/K=4000\,\mathrm{V}$；理想变压器 $P_1=P_2=4\,\mathrm{kW}$，故 $I_2=P/U_2=1\,\mathrm{A}$，原边 $I_1=P/U_1=20\,\mathrm{A}$。

    **第二步**：升压后线路损耗 $\Delta P=I_2^2R=5\,\mathrm{W}$；不升压直接输送时 $I=I_1=20\,\mathrm{A}$，损耗 $I^2R=2000\,\mathrm{W}$。

    **第三步**：电压提高 20 倍使电流降为原来的 $1/20$，损耗降到 $1/400$；这从 $P=UI$ 与 $\Delta P=I^2R$ 看得很清楚，也是远距离输电采用高压的原因。$\square$

## 习题

1. 已知某电阻两端的电压 $u=311\cos(314t+30^\circ)\,\mathrm{V}$，$R=100\,\Omega$。求峰值、有效值、频率、周期、电流有效值及电阻的平均功率。

2. $R=50\,\Omega$、$L=0.1\,\mathrm{H}$、$C=20\,\mu\mathrm{F}$ 串联，接在有效值 $220\,\mathrm{V}$、$\omega=1000\,\mathrm{rad/s}$ 的电源上。求复阻抗、电流、有功功率与功率因数。

3. 理想变压器 $N_1=1000$、$N_2=200$，原边接 $220\,\mathrm{V}$ 交流电源，副边接 $R=2\,\Omega$ 的电阻。求副边电压、原边电流与输入功率。

??? note "习题答案"
    **1.** $U_m=311\,\mathrm{V}$，$U=U_m/\sqrt2\approx220\,\mathrm{V}$；$\omega=314\,\mathrm{rad/s}$，$f=\omega/(2\pi)\approx50\,\mathrm{Hz}$，$T\approx0.02\,\mathrm{s}$；$I=U/R\approx2.2\,\mathrm{A}$，$P=UI\approx484\,\mathrm{W}$。

    **2.** $\tilde Z=R+\mathrm{j}(\omega L-1/\omega C)=50+\mathrm{j}(100-50)=50+\mathrm{j}50\,\Omega$，模 $Z=50\sqrt2\approx70.7\,\Omega$、辐角 $\varphi=45^\circ$；$I=U/Z\approx3.11\,\mathrm{A}$，$P=I^2R\approx484\,\mathrm{W}$，$\cos\varphi=\sqrt2/2\approx0.707$。

    **3.** 变比 $K=N_1/N_2=5$，故 $U_2=U_1/K=44\,\mathrm{V}$；$I_2=U_2/R=22\,\mathrm{A}$；由 $I_1/I_2=1/K$ 得 $I_1=4.4\,\mathrm{A}$；输入功率 $P=U_1I_1=968\,\mathrm{W}$（等效阻抗 $|Z'|=K^2R=50\,\Omega$）。

## 相关页面

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：电磁感应、自感互感与磁场能量。

- [静电场：库仑定律、高斯定理与电势](electrostatics.md)：电容器的定义与静电能。

- [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)：时变场与电磁波。

- [模拟电路](../../electronics/analog/index.md)：实际元件的模型与电路分析方法。
