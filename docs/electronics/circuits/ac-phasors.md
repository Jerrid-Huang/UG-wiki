# 正弦稳态与相量法

电阻电路只需欧姆定律；一旦接进电容、电感，KCL 与 KVL 就变成微分方程，阶数随元件数上升。但在同频正弦激励下，线性时不变电路的稳态响应仍是同频正弦，频率不变、只有幅度与相位在变。本页把这个事实翻译成复数运算——相量、阻抗与导纳、KCL/KVL 的复数形式，再推广到交流功率、三相电路与含互感的网络。

!!! tip "前置与后续"
    - 前置：[电阻电路与网络定理](resistive-networks.md)（KCL/KVL 与网络定理）、[一阶与二阶电路的暂态分析](transient-analysis.md)（RLC 暂态），复数的极坐标运算见[复数与平面点集](../../math/math-physics/complex.md)，电感与电容的场论来源见[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](../../physics/electromagnetism/magnetostatics.md)。
    - 后续：[动态电路的 s 域分析](s-domain.md) 把 $\mathrm{j}\omega$ 换成 $s$；[频率响应与谐振](frequency-resonance.md) 研究 $Z(\mathrm{j}\omega)$ 随频率的变化；[二端口网络](two-port.md) 把阻抗推广到双口。

## 1. 正弦量的三要素、有效值与相位差

只研究正弦不是偷懒：线性时不变电路对 $\cos\omega t$ 的稳态响应仍是同频正弦；周期信号可展成正弦级数，叠加原理允许逐频求解再相加；工频电网本身就是正弦。于是解正弦稳态成为电路分析的中心任务。

!!! abstract "定义 1.1（三要素、有效值与相位差）"
    电压、电流取余弦参考形式

    $$u(t)=U_m\cos(\omega t+\varphi_u),\qquad i(t)=I_m\cos(\omega t+\varphi_i),$$

    其中 $U_m>0$ 为**振幅**（amplitude），$\omega=2\pi f=2\pi/T$ 为角频率，$\varphi_u$ 为**初相**（initial phase）。周期量的**有效值**（effective value, rms）为 $U=\sqrt{\frac1T\int_0^Tu^2\,\mathrm{d}t}$，其含义是与多大直流电压在同一电阻上产生相同的热量；**整流平均值** $\bar U=\frac1T\int_0^T|u|\,\mathrm{d}t$。只有**同频率**的两个正弦量才谈**相位差** $\varphi=\varphi_u-\varphi_i\in(-180^\circ,180^\circ]$：$\varphi>0$ 称 $u$ 超前（lead）$i$，$\varphi=0$ 同相，$\varphi=\pm180^\circ$ 反相。

!!! abstract "定理 1.1（有效值与整流平均值）"
    正弦量满足 $U=U_m/\sqrt2\approx0.707U_m$，整流平均值满足 $\bar U=2U_m/\pi\approx0.637U_m$。

??? note "证明"
    **要证**：$U=U_m/\sqrt2$ 与 $\bar U=2U_m/\pi$。

    **已知**：(1) 定义 1.1 中的 $U$ 与 $\bar U$；(2) 降幂公式 $\cos^2\theta=(1+\cos2\theta)/2$；(3) 整数倍频率的余弦在一个基周期上积分为零。

    **第一步（降幂）**：

    $$u^2=\frac{U_m^2}{2}\big[1+\cos(2\omega t+2\varphi_u)\big]$$

    第二项角频率为 $2\omega$，在 $T$ 内恰好走两个整周期，由 (3) 积分为零，故 $U=U_m/\sqrt2$。

    **第二步（整流平均值）**：$\bar U$ 与初相无关，不妨取 $\varphi_u=0$，则 $|u|$ 的周期为 $T/2$，取零点对称区间，$\bar U=\frac2T\int_{-T/4}^{T/4}U_m\cos\omega t\,\mathrm{d}t=\frac{2U_m}{T}\cdot\frac2\omega=\frac{2U_m}{\pi}$。

    **结论**：有效值只由振幅决定、与初相无关；$\frac1{\sqrt2}>\frac2\pi$。$\square$

相位差换成时间是 $\Delta t=|\varphi|T/360^\circ$，这是示波器读相位、把相位误差折成延迟的依据。

## 2. 相量、阻抗与导纳

解微分方程的省事办法来自一个观察：$\mathrm{d}/\mathrm{d}t$ 作用在 $\mathrm{e}^{\mathrm{j}\omega t}$ 上只是乘 $\mathrm{j}\omega$，$\mathrm{e}^{\mathrm{j}\omega t}$ 是微分的**特征函数**（eigenfunction）。既然全电路同频，公共因子 $\mathrm{e}^{\mathrm{j}\omega t}$ 就能约掉，微分方程随之变成代数方程。

!!! abstract "定义 2.1（相量与相量变换）"
    设 $u(t)=\sqrt2U\cos(\omega t+\varphi_u)$，定义**相量**（phasor）$\dot U=U\mathrm{e}^{\mathrm{j}\varphi_u}=U\angle\varphi_u$，使

    $$u(t)=\operatorname{Re}\big[\sqrt2\,\dot U\mathrm{e}^{\mathrm{j}\omega t}\big].$$

    模取有效值而非振幅，这样功率公式里不再出现 $\frac12$ 因子。相量只保留幅度与初相，$\omega$ 被隐去，因此不同频率的相量既不能相加，也不能画在同一张相量图上。

!!! abstract "定义 2.2（阻抗与导纳）"
    无源一端口的端口相量为 $\dot U,\dot I$ 时，**阻抗**（impedance）$Z=\dfrac{\dot U}{\dot I}=|Z|\angle\varphi_Z=R+\mathrm{j}X$，其中 $\varphi_Z=\varphi_u-\varphi_i$ 为阻抗角，$X$ 称**电抗**（reactance）；**导纳**（admittance）$Y=1/Z=G+\mathrm{j}B$，$G$ 为电导、$B$ 为电纳。

!!! abstract "定理 2.1（相量形式的微积分法则与基本定律）"
    设 $u\leftrightarrow\dot U$，则：(i) $\dfrac{\mathrm{d}u}{\mathrm{d}t}\leftrightarrow\mathrm{j}\omega\dot U$，$\displaystyle\int u\,\mathrm{d}t\leftrightarrow\frac{\dot U}{\mathrm{j}\omega}$；(ii) 正弦稳态下 $\dot U=Z\dot I$，对任一节点 $\sum_k\dot I_k=0$，对任一回路 $\sum_k\dot U_k=0$。

??? note "证明"
    **要证**：上述微积分映射、欧姆定律与 KCL/KVL 的相量形式。

    **已知**：(1) 定义 2.1 的 $u(t)=\operatorname{Re}[\sqrt2\dot U\mathrm{e}^{\mathrm{j}\omega t}]$；(2) 取实部与对实变量求导可交换；(3) 时域 $\sum_k i_k(t)=0$ 与 $\sum_k u_k(t)=0$ 对一切 $t$ 成立，$\operatorname{Re}$ 为线性算子；(4) 若 $\operatorname{Re}[\sqrt2\dot A\mathrm{e}^{\mathrm{j}\omega t}]\equiv0$，则令 $\omega t=0,\pi/2$ 分别得 $\dot A$ 的实部、虚部为零，故 $\dot A=0$。

    **第一步（求导与积分）**：$\dfrac{\mathrm{d}u}{\mathrm{d}t}=\operatorname{Re}[\sqrt2(\mathrm{j}\omega\dot U)\mathrm{e}^{\mathrm{j}\omega t}]$，故导数相量为 $\mathrm{j}\omega\dot U$。记 $v=\int u\,\mathrm{d}t$，则 $\mathrm{d}v/\mathrm{d}t=u$，故 $\mathrm{j}\omega\dot V=\dot U$，即 $\dot V=\dot U/(\mathrm{j}\omega)$（稳态不含直流分量）。

    **第二步（迁移 KCL/KVL）**：由 (3)(4)，$\sum_k i_k=\operatorname{Re}[\sqrt2(\sum_k\dot I_k)\mathrm{e}^{\mathrm{j}\omega t}]=0$ 得 $\sum_k\dot I_k=0$；同一论证用于回路电压和得 $\sum_k\dot U_k=0$。

    **第三步（元件方程）**：$u=Ri$ 得 $\dot U=R\dot I$；$u=L\,\mathrm{d}i/\mathrm{d}t$ 得 $\dot U=\mathrm{j}\omega L\dot I$；$i=C\,\mathrm{d}u/\mathrm{d}t$ 得 $\dot U=\dot I/(\mathrm{j}\omega C)$。合并即 $\dot U=Z\dot I$。

    **结论**：相量域方程与原电路拓扑一一对应，分压、分流、串并联公式照旧。$\square$

由此三元件阻抗为 $Z_R=R$、$Z_L=\mathrm{j}\omega L$、$Z_C=1/(\mathrm{j}\omega C)$，故 $X_L=\omega L>0$ 随频率增大，$X_C=-1/(\omega C)<0$ 随频率增大而趋于零：直流时电感短路、电容开路，高频时相反。相量图上 KCL 是电流相量首尾相接的闭合多边形，KVL 是电压相量闭合回路；用几何代替解方程是交流速算的常用手段。

## 3. 交流功率

电阻上 $p=ui\ge0$，电能单向变成热。接入电感、电容后 $p(t)$ 有正有负：半个周期储能元件吸收能量，另半个周期送回电源，来回吞吐的部分并不做功。若不分开两种成分，就解释不了一根只接电容的导线为何电流很大、平均功率却为零。

!!! abstract "定义 3.1（瞬时功率、有功与视在功率）"
    取关联参考方向，$u=\sqrt2U\cos(\omega t+\varphi_u)$、$i=\sqrt2I\cos(\omega t+\varphi_i)$。瞬时功率 $p=ui$；一个周期上的平均值称**有功功率**（active power）$P=\frac1T\int_0^Tp\,\mathrm{d}t$；$S=UI$ 称**视在功率**（apparent power）；$\lambda=\cos\varphi$（$\varphi=\varphi_u-\varphi_i$）称**功率因数**（power factor）。三者单位依次为 W、VA 与无量纲。

!!! abstract "定理 3.1（功率分解与复功率）"
    记 $\varphi=\varphi_u-\varphi_i$，则 $p(t)=UI\cos\varphi+UI\cos(2\omega t+\varphi)$，$P=UI\cos\varphi$，$Q=UI\sin\varphi$，且 $S=\sqrt{P^2+Q^2}$；**无功功率**（reactive power，单位 var）$Q$ 在感性负载（$\varphi>0$）时取正。又定义**复功率**（complex power）$\tilde S=\dot U\dot I^*=P+\mathrm{j}Q$。

??? note "证明"
    **要证**：$p(t)$ 的分解式、$P=UI\cos\varphi$、$S^2=P^2+Q^2$ 及 $\dot U\dot I^*=P+\mathrm{j}Q$。

    **已知**：(1) 定义 2.1 的相量；(2) $2\cos A\cos B=\cos(A-B)+\cos(A+B)$；(3) 余弦在整周期上均值为零。

    **第一步（相乘）**：$p=2UI\cos(\omega t+\varphi_u)\cos(\omega t+\varphi_i)=UI\cos\varphi+UI\cos(2\omega t+\varphi_u+\varphi_i)$。

    **第二步（取平均）**：交变项角频率为 $2\omega$，在 $T$ 内走两个整周期，由 (3) 平均为零，故 $P=UI\cos\varphi$；又 $UI\cos(2\omega t+\varphi)=UI\cos\varphi\cos2\omega t-UI\sin\varphi\sin2\omega t$，后一项代表只在电源与电抗间往返的能量，定义其振幅 $Q=UI\sin\varphi$。

    **第三步（合成与复功率）**：$P^2+Q^2=U^2I^2(\cos^2\varphi+\sin^2\varphi)=S^2$；$\dot U\dot I^*=U\mathrm{e}^{\mathrm{j}\varphi_u}\cdot I\mathrm{e}^{-\mathrm{j}\varphi_i}=UI\mathrm{e}^{\mathrm{j}\varphi}=P+\mathrm{j}Q$。

    **结论**：$P$ 与 $Q$ 是 $S$ 的正交分量，$\lambda=P/S=\cos\varphi$ 度量送出电流中真正做功的比例。$\square$

单个元件有 $P=I^2R$、$Q=I^2X$：只有电阻消耗有功，电抗只吞吐无功。$\lambda<1$ 时同样的 $P$ 要拉更大的电流，线路损耗随电流平方上升，因此供电部门要求工厂就地并联电容提高 $\lambda$。

## 4. 三相电路：星形与三角形接法

单相输电有两个缺陷：瞬时功率以 $2\omega$ 脉动（对电动机就是转矩抖动），且两根线只送一路功率。把三组绕组的相电压互相差 $120^\circ$，三路功率的脉动部分恰好互相抵消；对称时三根线电流之和为零，中线还可以省掉。相量法在这里最顺手：三相电压就是三个等模、夹角 $120^\circ$ 的相量。

!!! abstract "定义 4.1（对称三相电源与两种接法）"
    三个有效值相同、相位互差 $120^\circ$ 的电压源称**对称三相电源**，取 $\dot U_A=U_p\angle0^\circ$、$\dot U_B=U_p\angle{-120^\circ}$、$\dot U_C=U_p\angle120^\circ$，$U_p$ 为相电压、$I_p$ 为相电流，$A\to B\to C$ 依次滞后的相序称**正序**（positive sequence）。**星形**（Y）接法把三个绕组的一端接在公共中性点 $N$ 上，端线之间的电压称线电压 $U_l$、端线中的电流称线电流 $I_l$；**三角形**（$\Delta$）接法把三相首尾相接，线电压即相电压。三相阻抗完全相同的负载称对称负载。

!!! abstract "定理 4.1（三相的封闭性、恒功率与线量关系）"
    对称三相电压的相量和为零。对称负载下：(i) 三相瞬时功率之和恒为 $3U_pI_p\cos\varphi$，中线电流为零；(ii) Y 接时 $U_l=\sqrt3U_p$、线电压超前对应相电压 $30^\circ$、$I_l=I_p$；(iii) $\Delta$ 接时 $U_l=U_p$、$I_l=\sqrt3I_p$、线电流滞后对应相电流 $30^\circ$。

??? note "证明"
    **要证**：相量和为零，以及 (i)(ii)(iii)。

    **已知**：(1) 定义 4.1；(2) $\alpha=\mathrm{e}^{\mathrm{j}120^\circ}$ 满足 $1+\alpha+\alpha^2=0$；(3) 定理 3.1 的单相功率分解；(4) 对称负载的三相电流为等间隔 $120^\circ$ 的相量组。

    **第一步（封闭性）**：$\dot U_A+\dot U_B+\dot U_C=U_p(1+\alpha^2+\alpha)=0$，故线电压也闭合；同理 $\dot I_A+\dot I_B+\dot I_C=0$，中线电流为零。

    **第二步（恒功率）**：第 $k$ 相 $p_k=U_pI_p\cos\varphi+U_pI_p\cos(2\omega t+\varphi+2\theta_k)$，$\theta_k=0^\circ,-120^\circ,120^\circ$。交变项的相位 $2\theta_k$ 模 $360^\circ$ 后仍是等间隔 $120^\circ$ 的三相组，由第一步其和为零，只剩常数项 $3U_pI_p\cos\varphi$。

    **第三步（Y 接）**：$\dot U_{AB}=\dot U_A-\dot U_B=U_p(1-\mathrm{e}^{-\mathrm{j}120^\circ})=U_p\big(\frac32+\mathrm{j}\frac{\sqrt3}{2}\big)=\sqrt3U_p\angle30^\circ$；每条端线只串一相，故 $I_l=I_p$。

    **第四步（$\Delta$ 接）**：$\dot I_A=\dot I_{AB}-\dot I_{CA}$，对称时 $\dot I_{CA}=\dot I_{AB}\mathrm{e}^{\mathrm{j}120^\circ}$，故 $\dot I_A=\dot I_{AB}\big(\frac32-\mathrm{j}\frac{\sqrt3}{2}\big)=\sqrt3\dot I_{AB}\mathrm{e}^{-\mathrm{j}30^\circ}$，且 $U_l=U_p$。

    **结论**：两种接法的功率一致，$P=3U_pI_p\cos\varphi=\sqrt3U_lI_l\cos\varphi$，同理 $Q=\sqrt3U_lI_l\sin\varphi$、$S=\sqrt3U_lI_l$，其中 $\varphi$ 为每相阻抗角。$\square$

## 5. 含互感与理想变压器的电路

前面默认每个元件只与自己的电流打交道。真实线圈的磁通会穿过邻近线圈，第一个线圈的电流变化就在第二个线圈上感应出电压，这就是**互感**（mutual inductance）。相量法几乎不用改：时域多一项 $M\mathrm{d}i_2/\mathrm{d}t$，相量域就多一项 $\mathrm{j}\omega M\dot I_2$，方程组仍是线性的。理想变压器是把互感做到极致（全耦合、无漏磁、磁导率趋于无穷）的器件。

!!! abstract "定义 5.1（互感、同名端与耦合系数）"
    自感 $L_1,L_2$、互感 $M\ge0$ 的两线圈，若电流都从**同名端**（dotted terminal）流入，两者磁通互相加强，此时

    $$u_1=L_1\frac{\mathrm{d}i_1}{\mathrm{d}t}+M\frac{\mathrm{d}i_2}{\mathrm{d}t},\qquad u_2=M\frac{\mathrm{d}i_1}{\mathrm{d}t}+L_2\frac{\mathrm{d}i_2}{\mathrm{d}t},$$

    相量形式只需把 $\mathrm{d}/\mathrm{d}t$ 换成 $\mathrm{j}\omega$；若有一个电流从异名端流入，$M$ 项取负号。**耦合系数**（coupling coefficient）$k=M/\sqrt{L_1L_2}$，$k=1$ 称全耦合；两线圈顺串时 $L=L_1+L_2+2M$，反串时 $L=L_1+L_2-2M$。

!!! abstract "定理 5.1（耦合系数的界）"
    任何两个实际线圈都满足 $M^2\le L_1L_2$，即 $0\le k\le1$。

??? note "证明"
    **要证**：$M^2\le L_1L_2$。

    **已知**：(1) 同名端接法下的磁场储能 $W=\frac12L_1i_1^2+\frac12L_2i_2^2+Mi_1i_2$；(2) 无源电路对任意电流的储能非负。

    **第一步（写成二次型）**：记 $\mathbf{i}=(i_1,i_2)^{\top}$，则

    $$W=\frac12\,\mathbf{i}^{\top}\mathbf{L}\mathbf{i},\qquad \mathbf{L}=\begin{bmatrix}L_1&M\\M&L_2\end{bmatrix},$$

    其中 $\mathbf{L}$ 对称且 $L_1,L_2>0$。

    **第二步（非负定判据）**：$\mathbf{L}$ 非负定（即对任意 $i_1,i_2$ 有 $W\ge0$）等价于 $L_1>0$、$L_2>0$ 且 $\det\mathbf{L}=L_1L_2-M^2\ge0$，故 $M^2\le L_1L_2$，即 $0\le k\le1$。

    **结论**：$k$ 越接近 $1$ 漏磁越少，$k=1$ 时两线圈完全耦合。$\square$

!!! abstract "定义 5.2（理想变压器）"
    **理想变压器**（ideal transformer）是 $k=1$、$L_1,L_2\to\infty$ 而无损耗、变比 $n=N_1/N_2=\sqrt{L_1/L_2}$（匝数 $N_1,N_2$）保持有限的元件，两侧满足 $\dot U_1=n\dot U_2$、$\dot I_1=-\dot I_2/n$、$u_1i_1+u_2i_2=0$。末式说明它不储能也不耗能，只把功率从一侧搬到另一侧；两侧参考方向都取电流流入同名端，故电流比带负号。

!!! abstract "定理 5.2（阻抗变换）"
    副边接阻抗 $Z_L$ 时，原边看进去的输入阻抗为 $Z_{\mathrm{in}}=n^2Z_L$。

??? note "证明"
    **要证**：$Z_{\mathrm{in}}=\dot U_1/\dot I_1=n^2Z_L$。

    **已知**：(1) 定义 5.2 的 $\dot U_1=n\dot U_2$、$\dot I_1=-\dot I_2/n$；(2) $\dot I_2$ 从同名端流入变压器，故流入负载的电流是 $-\dot I_2$，负载上 $\dot U_2=Z_L(-\dot I_2)$。

    **第一步（副边关系）**：$\dot U_2=-Z_L\dot I_2$。

    **第二步（搬到原边）**：$\dot U_1=n\dot U_2=-nZ_L\dot I_2$。

    **第三步（取比值）**：由 $\dot I_2=-n\dot I_1$ 得 $\dot U_1=-nZ_L(-n\dot I_1)=n^2Z_L\dot I_1$，故 $Z_{\mathrm{in}}=n^2Z_L$。

    **结论**：$n>1$ 时阻抗按 $n^2$ 放大，取 $n=\sqrt{Z_{\mathrm{in}}/Z_L}$ 可实现阻抗匹配。$\square$

## 例题

!!! example "例 6.1（RLC 串联的完整求解）"
    $R=30\ \Omega$、$L=160\ \mathrm{mH}$、$C=50\ \mu\mathrm{F}$ 串联接在 $u(t)=100\sqrt2\cos(500t)\ \mathrm{V}$ 上。求电流 $i(t)$、各元件电压、有功、无功、视在功率与功率因数。

??? note "解答"
    **第一步（阻抗）**：$X_L=\omega L=500\times0.16=80\ \Omega$，$X_C=1/(\omega C)=1/(500\times50\times10^{-6})=40\ \Omega$，故 $Z=30+\mathrm{j}(80-40)=30+\mathrm{j}40=50\angle53.13^\circ\ \Omega$。

    **第二步（电流）**：$\dot I=100\angle0^\circ/(50\angle53.13^\circ)=2\angle{-53.13^\circ}\ \mathrm{A}$，即 $i(t)=2\sqrt2\cos(500t-53.13^\circ)\ \mathrm{A}$，电流滞后电压 $53.13^\circ$，电路呈感性。

    **第三步（元件电压）**：$U_R=RI=60\ \mathrm{V}$、$U_L=X_LI=160\ \mathrm{V}$、$U_C=X_CI=80\ \mathrm{V}$；校核 $\sqrt{U_R^2+(U_L-U_C)^2}=\sqrt{60^2+80^2}=100\ \mathrm{V}=U$，注意 $U_L$ 与 $U_C$ 反相、不能直接相加。

    **第四步（功率）**：$P=I^2R=4\times30=120\ \mathrm{W}$、$Q=I^2X=4\times40=160\ \mathrm{var}$、$S=UI=200\ \mathrm{VA}$；校核 $\sqrt{120^2+160^2}=200\ \mathrm{VA}=S$，$\lambda=P/S=0.6$，且 $U_RI=60\times2=120\ \mathrm{W}$ 与 $P$ 一致。$\square$

!!! example "例 6.2（串联谐振：把功率因数调到 1）"
    在例 6.1 的电路中换用电容 $C'$，使 $\lambda=1$。求电容值、电流与有功功率，并说明电抗元件上的电压为何会超过电源电压。

??? note "解答"
    **第一步（谐振条件）**：$\lambda=1$ 要求 $\varphi=0$，即 $X_L+X_C=0$，故所需容抗的模为 $|X_C|=X_L=80\ \Omega$，$C'=\dfrac{1}{500\times80}\ \mathrm{F}=25\ \mu\mathrm{F}$。

    **第二步（电流）**：此时 $Z=R=30\ \Omega$，$I=100/30\approx3.33\ \mathrm{A}$，$i(t)=3.33\sqrt2\cos500t\ \mathrm{A}$，与电源同相。

    **第三步（功率）**：$P=UI=100\times3.33\approx333\ \mathrm{W}$，$Q=0$，$S=P$；校核 $I^2R=3.33^2\times30\approx333\ \mathrm{W}$，且 $U_R=IR=100\ \mathrm{V}$ 等于电源电压。

    **第四步（过电压）**：$U_L=IX_L=3.33\times80\approx267\ \mathrm{V}$，是电源电压的 $2.67$ 倍，比值为 $\omega L/R=80/30$；$U_L$ 与 $U_C$ 等大反相、彼此抵消，电源只需提供 $U_R$。$\square$

## 习题

1. 对称三相 Y 接负载接在线电压 $380\ \mathrm{V}$ 的电源上，每相阻抗 $Z=8+\mathrm{j}6\ \Omega$。求相电压、相电流、线电流及三相有功与视在功率。
2. 理想变压器变比 $n=10$，副边接 $8\ \Omega$ 电阻。求原边输入阻抗；若原边加 $100\ \mathrm{V}$，求副边电压、副边电流与原边电流。

??? note "习题答案"
    **1.** 相电压 $U_p=380/\sqrt3\approx220\ \mathrm{V}$；$|Z|=10\ \Omega$，故 $I_p=I_l=22\ \mathrm{A}$，$\cos\varphi=8/10=0.8$；$P=3U_pI_p\cos\varphi=3\times220\times22\times0.8\approx11.6\ \mathrm{kW}$，$S=\sqrt3U_lI_l=\sqrt3\times380\times22\approx14.5\ \mathrm{kVA}$。

    **2.** $Z_{\mathrm{in}}=n^2Z_L=100\times8=800\ \Omega$；$I_1=100/800=0.125\ \mathrm{A}$，$U_2=U_1/n=10\ \mathrm{V}$，$I_2=nI_1=1.25\ \mathrm{A}$；校核 $U_2/I_2=10/1.25=8\ \Omega=Z_L$，两侧功率同为 $12.5\ \mathrm{W}$。

## 相关页面

- [频率响应与谐振](frequency-resonance.md)：由 $Z(\mathrm{j}\omega)$ 随频率的变化看通频带、品质因数与串并联谐振。
- [动态电路的 s 域分析](s-domain.md)：把 $\mathrm{j}\omega$ 换成 $s$，同一套阻抗法处理暂态与网络函数。
- [电路分析](index.md)：本课程 7 页的目录与阅读顺序。
