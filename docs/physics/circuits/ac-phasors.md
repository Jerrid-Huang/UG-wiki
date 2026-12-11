# 正弦稳态与相量法

电阻电路只要欧姆定律；一旦接进电容、电感，KCL 与 KVL 就变成微分方程，阶数随元件数上升。但在正弦激励下，线性时不变电路的稳态响应仍是同频正弦：频率不变，只有幅度与相位在变。本页把这个事实翻译成复数运算——相量、阻抗与导纳、KCL/KVL 的复数形式，再推广到交流功率、三相电路与含互感的网络。

!!! tip "前置与后续"
    - 前置：复数的极坐标形式与运算见[复变函数](../../math/math-physics/complex.md)；电感的楞次定律与电容的电荷—电压关系见[稳恒电流与磁场](../electromagnetism/magnetostatics.md)。
    - 后续：[动态电路的 s 域分析](s-domain.md) 把 $j\omega$ 换成 $s$；[频率响应与谐振](frequency-resonance.md) 研究 $Z(j\omega)$ 随频率的变化；[二端口网络](two-port.md) 把阻抗推广到双口。

## 1. 正弦量的三要素、有效值、相位差

只研究正弦不是偷懒。其一，线性时不变电路的输入若是 $\cos\omega t$，稳态解也必是 $\cos\omega t$——求导不过是同一函数族内乘上 $j\omega$；其二，任何周期信号都能展成正弦级数，叠加原理允许逐频求解再相加；其三，工频电网本身就是正弦。所以“解正弦稳态”成了电路分析的中心任务。

!!! abstract "定义 1.1（三要素、有效值与相位差）"
    电压、电流统一写成余弦参考形式
    
    $$u(t)=U_m\cos(\omega t+\varphi_u),\qquad i(t)=I_m\cos(\omega t+\varphi_i),$$
    
    其中 $U_m>0$ 为**振幅**（amplitude），$\omega=2\pi f=2\pi/T$ 为角频率，$\varphi_u$ 为**初相**（initial phase），三者合称正弦量的**三要素**。周期量的**有效值**（effective value，均方根值）为 $U=\sqrt{\frac1T\int_0^Tu^2\,dt}$，含义是它与多大直流电压在同一电阻上产生相同的热量。只有**同频率**的两个正弦量才谈**相位差** $\varphi=\varphi_u-\varphi_i\in(-180^\circ,180^\circ]$：$\varphi>0$ 称 $u$ 超前（lead）$i$，$\varphi=0$ 同相，$\varphi=\pm180^\circ$ 反相，$\varphi=\pm90^\circ$ 正交。

!!! abstract "定理 1.1（有效值与整流平均值）"
    正弦量满足 $U=\dfrac{U_m}{\sqrt2}\approx0.707U_m$，整流平均值 $\bar U=\dfrac1T\int_0^T|u|\,dt=\dfrac2\pi U_m\approx0.637U_m$。

??? note "证明"
    **要证**：$U=U_m/\sqrt2$ 与 $\bar U=2U_m/\pi$。
    
    **已知**：(1) 有效值与 $\bar U$ 的定义（定义 1.1）；(2) 降幂公式 $\cos^2\theta=\frac{1+\cos2\theta}{2}$；(3) 整数倍频率的余弦在一个基周期上积分为零。
    
    **第一步**（降幂）：$u^2=\frac{U_m^2}{2}\big[1+\cos(2\omega t+2\varphi_u)\big]$，第二项的角频率是 $2\omega$，在 $T$ 内恰好走两个整周期。
    
    **第二步**（积分）：由 (3) 第二项积分为零，故 $\frac1T\int_0^Tu^2dt=\frac{U_m^2}{2}$，开方得 $U=\frac{U_m}{\sqrt2}$。
    
    **第三步**（整流平均值）：$|u|$ 的周期是 $T/2$，取零点对称的区间，$\bar U=\frac2T\int_{-T/4}^{T/4}U_m\cos\omega t\,dt=\frac{2U_m}{T}\cdot\frac2\omega=\frac{2U_m}{\pi}$。
    
    **结论**：有效值只由振幅决定、与初相无关；$\frac1{\sqrt2}>\frac2\pi$，即有效值总不小于整流平均值，因为平方把大数放大了。$\square$

相位差换成时间是 $\Delta t=\dfrac{|\varphi|}{360^\circ}T$，这是示波器上读相位、也是工程上把相位误差折成延迟的依据。

## 2. 相量、阻抗与导纳；KCL/KVL 的相量形式

解微分方程的省事办法来自一个观察：$\frac{d}{dt}$ 作用在 $e^{j\omega t}$ 上只是乘 $j\omega$，$e^{j\omega t}$ 是微分的**特征函数**（eigenfunction）。既然全电路同频，公共因子 $e^{j\omega t}$ 就能约掉，剩下的只是一个复数，微分方程随之变成代数方程。

!!! abstract "定义 2.1（相量与相量变换）"
    设 $u(t)=\sqrt2U\cos(\omega t+\varphi_u)$，定义**相量**（phasor）$\dot U=Ue^{j\varphi_u}=U\angle\varphi_u$，使
    
    $$u(t)=\operatorname{Re}\big[\sqrt2\,\dot Ue^{j\omega t}\big].$$
    
    模取有效值而非振幅是工程约定，这样功率公式里不再出现 $\frac12$ 因子。相量只保留幅度与初相，$\omega$ 被隐去，因此不同频率的相量既不能相加，也不能画在同一张相量图上。

!!! abstract "定理 2.1（相量形式的微积分法则）"
    若 $u\leftrightarrow\dot U$，则 $\dfrac{du}{dt}\leftrightarrow j\omega\dot U$，并且 $\displaystyle\int u\,dt\leftrightarrow\frac{\dot U}{j\omega}$。

??? note "证明"
    **要证**：导数的相量为 $j\omega\dot U$，积分的相量为 $\dot U/(j\omega)$。
    
    **已知**：(1) 相量定义 $u(t)=\operatorname{Re}[\sqrt2\dot Ue^{j\omega t}]$（定义 2.1）；(2) 取实部与对实变量求导可交换次序；(3) $\frac{d}{dt}e^{j\omega t}=j\omega e^{j\omega t}$。
    
    **第一步**（求导）：$\frac{du}{dt}=\operatorname{Re}\big[\sqrt2\dot U\cdot j\omega e^{j\omega t}\big]=\operatorname{Re}\big[\sqrt2\,(j\omega\dot U)e^{j\omega t}\big]$。
    
    **第二步**（读出相量）：右端正是“相量为 $j\omega\dot U$ 的正弦量”的定义式，故 $\frac{du}{dt}\leftrightarrow j\omega\dot U$。
    
    **第三步**（积分）：记 $v=\int u\,dt$，则 $\frac{dv}{dt}=u$，由第一步得 $j\omega\dot V=\dot U$，即 $\dot V=\dot U/(j\omega)$；不定积分相差的常数在正弦稳态下为零，因为稳态解不含直流分量。
    
    **结论**：微分、积分都变成乘除 $j\omega$，微分方程化为复数代数方程。$\square$

!!! abstract "定义 2.2（阻抗与导纳）"
    无源一端口的端口相量为 $\dot U,\dot I$ 时，**阻抗**（impedance）$Z=\dfrac{\dot U}{\dot I}=|Z|\angle\varphi_Z=R+jX$，$\varphi_Z=\varphi_u-\varphi_i$ 称阻抗角，$X$ 称**电抗**（reactance）；**导纳**（admittance）$Y=1/Z=G+jB$，$G$ 为电导、$B$ 为电纳。三个基本元件的阻抗是 $Z_R=R$、$Z_L=j\omega L$、$Z_C=\dfrac1{j\omega C}=-\dfrac{j}{\omega C}$，故 $X_L=\omega L>0$ 随频率增大、$X_C=-\frac1{\omega C}<0$ 随频率增大而趋于零：直流时电感短路、电容开路，高频时恰好相反。

!!! abstract "定理 2.2（相量形式的欧姆定律与 KCL、KVL）"
    正弦稳态下 $\dot U=Z\dot I$；对任一节点 $\sum_k\dot I_k=0$；对任一回路 $\sum_k\dot U_k=0$。于是交流电路的分析规则与电阻电路逐条相同，只是数从实数换成复数。

??? note "证明"
    **要证**：上述三式。
    
    **已知**：(1) 时域的 $\sum_k i_k(t)=0$ 与 $\sum_k u_k(t)=0$ 对一切 $t$ 成立；(2) $\operatorname{Re}$ 是线性算子；(3) 若对某复数 $\dot A$ 有 $\operatorname{Re}[\sqrt2\dot Ae^{j\omega t}]=0$ 恒成立，则 $\dot A=0$。
    
    **第一步**（迁移 KCL）：$\sum_k i_k=\operatorname{Re}\big[\sqrt2\big(\sum_k\dot I_k\big)e^{j\omega t}\big]=0$ 恒成立，由 (3) 得 $\sum_k\dot I_k=0$。
    
    **第二步**（补证 (3)）：写 $\dot A=a+jb$，实部为 $\sqrt2(a\cos\omega t-b\sin\omega t)$；令 $\omega t=0$ 得 $a=0$，令 $\omega t=\pi/2$ 得 $b=0$。
    
    **第三步**（迁移 KVL 与欧姆定律）：同一论证用于回路电压和；又 $u=Ri$ 由线性得 $\dot U=R\dot I$，$u=L\frac{di}{dt}$ 由定理 2.1 得 $\dot U=j\omega L\dot I$，$i=C\frac{du}{dt}$ 同理得 $\dot U=\dfrac{\dot I}{j\omega C}$。
    
    **结论**：相量域的方程组与原电路拓扑一一对应，分压、分流、串并联公式全部照旧。$\square$

相量图上 KCL 表现为电流相量首尾相接的闭合多边形，KVL 表现为电压相量闭合回路；用几何图形代替解方程，是交流电路最常用的速算手段。

## 3. 交流功率：有功、无功、视在功率、功率因数

电阻上 $p=ui\ge0$，电能单向变成热，“功率”没有歧义。接入电感、电容后 $p(t)$ 有正有负：半个周期储能元件吸收能量，另半个周期又送回电源，来回吞吐的部分并不做功。若不把两种成分分开，就解释不了一根只接电容的导线为何电流很大、会发热，平均功率却为零。于是功率必须拆成三个量。

!!! abstract "定义 3.1（瞬时功率、有功与视在功率）"
    取关联参考方向，$u=\sqrt2U\cos(\omega t+\varphi_u)$、$i=\sqrt2I\cos(\omega t+\varphi_i)$。瞬时功率 $p=ui$；一个周期上的平均值称**有功功率**（active power）$P=\frac1T\int_0^Tp\,dt$；$S=UI$ 称**视在功率**（apparent power）；$\lambda=\cos\varphi$（$\varphi=\varphi_u-\varphi_i$）称**功率因数**（power factor）。三者单位依次为 W、VA 与无量纲。

!!! abstract "定理 3.1（功率分解）"
    记 $\varphi=\varphi_u-\varphi_i$，则
    
    $$p(t)=UI\cos\varphi+UI\cos(2\omega t+\varphi),\qquad P=UI\cos\varphi,\qquad Q=UI\sin\varphi,$$
    
    且 $S=\sqrt{P^2+Q^2}$。$Q$ 称**无功功率**（reactive power，单位 var），感性负载（$\varphi>0$）取正号。

??? note "证明"
    **要证**：$p(t)$ 的分解式、$P=UI\cos\varphi$ 以及 $S^2=P^2+Q^2$。
    
    **已知**：(1) 相量定义 2.1；(2) 积化和差 $2\cos A\cos B=\cos(A-B)+\cos(A+B)$；(3) 余弦在整周期上均值为零。
    
    **第一步**（相乘）：$p=2UI\cos(\omega t+\varphi_u)\cos(\omega t+\varphi_i)=UI\cos\varphi+UI\cos(2\omega t+\varphi_u+\varphi_i)$。
    
    **第二步**（取平均）：交变项角频率为 $2\omega$，在 $T$ 内走两个整周期，由 (3) 平均为零，故 $P=UI\cos\varphi$。
    
    **第三步**（拆交变项）：$UI\cos(2\omega t+\varphi)=UI\cos\varphi\cos2\omega t-UI\sin\varphi\sin2\omega t$，后一个分量代表只在电源与电抗之间往返的能量、整周期净功为零，其振幅即定义为 $Q=UI\sin\varphi$。
    
    **第四步**（合成）：$P^2+Q^2=U^2I^2(\cos^2\varphi+\sin^2\varphi)=S^2$。
    
    **结论**：$P$ 与 $Q$ 是 $S$ 的两个正交分量，$\lambda=P/S=\cos\varphi$ 度量送出去的电流里有多大比例真正做功。$\square$

对单个元件有 $P=I^2R$、$Q=I^2X$：只有电阻消耗有功，电抗只吞吐无功。$\lambda<1$ 意味着同样的 $P$ 要拉更大的电流，线路损耗按 $I^2r$ 上升——这正是供电部门要求工厂就地并联电容、把 $\lambda$ 提到 $0.9$ 以上的原因。

!!! abstract "定理 3.2（复功率与功率守恒）"
    定义**复功率**（complex power）$\tilde S=\dot U\dot I^*=P+jQ$。任意电路中对任一闭合面有 $\sum_k\tilde S_k=0$，即有有功与无功各自守恒。

??? note "证明"
    **要证**：$\tilde S=P+jQ$，以及闭合面上的 $\sum_k\tilde S_k=0$。
    
    **已知**：(1) 相量定义 2.1；(2) 定理 3.1 的 $P=UI\cos\varphi$、$Q=UI\sin\varphi$；(3) 支路电压等于两端节点电压之差，且 KCL 的相量形式成立（定理 2.2）。
    
    **第一步**（化出 $P+jQ$）：$\dot U\dot I^*=Ue^{j\varphi_u}\cdot Ie^{-j\varphi_i}=UIe^{j\varphi}=UI\cos\varphi+jUI\sin\varphi=P+jQ$。
    
    **第二步**（节点电压差）：第 $k$ 条支路 $\dot U_k=\dot V_a-\dot V_b$，$\dot V$ 为节点电压相量，参考节点取零。
    
    **第三步**（求和换序）：记 $\mathcal B(n)$ 为端接在节点 $n$ 上的支路集合，则 $\sum_k\tilde S_k=\sum_n\dot V_n\sum_{k\in\mathcal B(n)}\dot I_k^*$——每条支路的 $+\dot I_k^*$ 记在 $a$ 端、$-\dot I_k^*$ 记在 $b$ 端，每个节点恰好收齐接在该节点上的全部支路电流的共轭。
    
    **第四步**（用 KCL）：闭合面内每个节点的电流相量和为零，故每个括号为零；取实部、虚部即得 $\sum P_k=0$、$\sum Q_k=0$。
    
    **结论**：功率可以从电源端算到负载端，中间不必逐点平衡。$\square$

## 4. 三相电路：星形与三角形接法

单相输电有两个缺陷：瞬时功率以 $2\omega$ 脉动（对电动机就是转矩抖动），且两根线只送一路功率。把三组绕组装在同一机座上、相电压互差 $120^\circ$，三路功率的脉动部分恰好互相抵消；对称时三根线的电流之和为零，中线还可以省掉。相量法在这里最顺手：三相电压就是三个等模、夹角 $120^\circ$ 的相量。

!!! abstract "定义 4.1（对称三相电源与两种接法）"
    三个有效值相同、相位互差 $120^\circ$ 的电压源称**对称三相电源**，取
    
    $$\dot U_A=U_p\angle0^\circ,\qquad \dot U_B=U_p\angle{-120^\circ},\qquad \dot U_C=U_p\angle120^\circ,$$
    
    $U_p$ 为相电压，$A\to B\to C$ 依次滞后的相序称**正序**（positive sequence）。**星形**（Y）接法把三个绕组的一端接在公共的中性点 $N$ 上，端线之间的电压称线电压 $U_l$、端线中的电流称线电流 $I_l$；**三角形**（$\Delta$）接法把三相首尾相接，线电压即相电压。三相阻抗完全相同的负载称对称负载。

!!! abstract "定理 4.1（三相的封闭性与恒功率）"
    对称三相电压的相量和为零；对称负载下三相瞬时功率之和恒为 $3U_pI_p\cos\varphi$，与时间无关，中线电流为零。

??? note "证明"
    **要证**：$\dot U_A+\dot U_B+\dot U_C=0$，且总瞬时功率为常数。
    
    **已知**：(1) 定义 4.1；(2) $\alpha=e^{j120^\circ}$ 满足 $\alpha^3=1$ 且 $\alpha\ne1$，故 $1+\alpha+\alpha^2=\frac{\alpha^3-1}{\alpha-1}=0$；(3) 定理 3.1 的单相功率分解。
    
    **第一步**（提公因子）：由 $\dot U_B=U_p\alpha^2$、$\dot U_C=U_p\alpha$ 得 $\dot U_A+\dot U_B+\dot U_C=U_p(1+\alpha+\alpha^2)=0$，故线电压也闭合：$\dot U_{AB}+\dot U_{BC}+\dot U_{CA}=0$。
    
    **第二步**（单相功率）：第 $k$ 相 $p_k=U_pI_p\cos\varphi+U_pI_p\cos(2\omega t+\varphi+2\theta_k)$，其中 $\theta_k=0^\circ,-120^\circ,120^\circ$。
    
    **第三步**（三相相加）：交变项的相位为 $2\theta_k=0^\circ,-240^\circ,240^\circ$，模 $360^\circ$ 后是 $0^\circ,120^\circ,-120^\circ$，仍是等间隔 $120^\circ$ 的三相组，由第一步的同一结论，其和为零，只剩常数项 $3U_pI_p\cos\varphi$。
    
    **结论**：对称三相的瞬时功率恒定，转矩平稳；对称负载的三相电流也是等间隔 $120^\circ$ 的相量组，由第一步同样的结论得中线电流 $\dot I_N=-(\dot I_A+\dot I_B+\dot I_C)=0$。$\square$

!!! abstract "定理 4.2（Y 与 Δ 的线量关系）"
    Y 接：$U_l=\sqrt3U_p$，线电压超前对应相电压 $30^\circ$，且 $I_l=I_p$。$\Delta$ 接：$U_l=U_p$，$I_l=\sqrt3I_p$，线电流滞后对应相电流 $30^\circ$。

??? note "证明"
    **要证**：$\dot U_{AB}=\sqrt3\dot U_Ae^{j30^\circ}$（Y）与 $\dot I_A=\sqrt3\dot I_{AB}e^{-j30^\circ}$（$\Delta$，对称负载）。
    
    **已知**：(1) 定义 4.1 的三个相量；(2) $\frac32+j\frac{\sqrt3}{2}=\sqrt3e^{j30^\circ}$、$\frac32-j\frac{\sqrt3}{2}=\sqrt3e^{-j30^\circ}$；(3) 对称负载的三相电流也是等间隔 $120^\circ$。
    
    **第一步**（Y 的线电压）：$\dot U_{AB}=\dot U_A-\dot U_B=U_p(1-e^{-j120^\circ})=U_p\big(\frac32+j\frac{\sqrt3}{2}\big)=\sqrt3U_p\angle30^\circ$。
    
    **第二步**（标量关系）：三个线电压的模同为 $\sqrt3U_p$，故 $U_l=\sqrt3U_p$；Y 接时每条端线只串一相，故 $I_l=I_p$。
    
    **第三步**（$\Delta$ 的线电流）：$\dot I_A=\dot I_{AB}-\dot I_{CA}$，对称时 $\dot I_{CA}=\dot I_{AB}e^{j120^\circ}$，故 $\dot I_A=\dot I_{AB}\big(\frac32-j\frac{\sqrt3}{2}\big)=\sqrt3\dot I_{AB}e^{-j30^\circ}$。
    
    **结论**：$\sqrt3$ 与 $30^\circ$ 来自同一个复数，两种接法互为对偶：换接法时电压、电流的倍数关系互换。$\square$

两种接法算出的功率必然一致：$P=3U_pI_p\cos\varphi=\sqrt3U_lI_l\cos\varphi$，同理 $Q=\sqrt3U_lI_l\sin\varphi$、$S=\sqrt3U_lI_l$，其中 $\varphi$ 是每相阻抗角。$3$ 与 $\sqrt3$ 的差别被线量、相量的倍数关系吸收掉了。

## 5. 含互感与理想变压器的电路

前面默认每个元件只与自己的电流打交道。真实线圈的磁通会穿过邻近线圈，第一个线圈的电流变化就在第二个线圈上感应出电压，这就是**互感**（mutual inductance）。相量法几乎不用改：时域多一项 $M\frac{di_2}{dt}$，相量域就多一项 $j\omega M\dot I_2$，方程组仍是线性的。理想变压器是把互感做到极致（全耦合、无漏磁、磁导率趋于无穷）的器件。

!!! abstract "定义 5.1（互感、同名端与耦合系数）"
    自感 $L_1,L_2$、互感 $M\ge0$ 的两线圈，若电流都从**同名端**（dotted terminal，圆点标记）流入，两者的磁通互相加强，此时
    
    $$u_1=L_1\frac{di_1}{dt}+M\frac{di_2}{dt},\qquad u_2=M\frac{di_1}{dt}+L_2\frac{di_2}{dt},$$
    
    相量形式只需把 $\frac{d}{dt}$ 换成 $j\omega$；若有一个电流从异名端流入，$M$ 项取负号。**耦合系数**（coupling coefficient）$k=\dfrac{M}{\sqrt{L_1L_2}}$，$k=1$ 称全耦合。两线圈顺串时 $L=L_1+L_2+2M$，反串时 $L=L_1+L_2-2M$。

!!! abstract "定理 5.1（耦合系数的界）"
    任何两个实际线圈都满足 $M^2\le L_1L_2$，即 $0\le k\le1$。

??? note "证明"
    **要证**：$M^2\le L_1L_2$。
    
    **已知**：(1) 同名端接法下的磁场储能 $W=\frac12L_1i_1^2+\frac12L_2i_2^2+Mi_1i_2$；(2) 无源被动电路对任意电流的储能非负。
    
    **第一步**（写成二次型）：记 $\boldsymbol i=(i_1,i_2)^{\top}$，储能可写成
    
    $$W=\frac12\,\boldsymbol i^{\top}\mathbf L\boldsymbol i,\qquad \mathbf L=\begin{bmatrix}L_1&M\\M&L_2\end{bmatrix},$$
    
    其中 $\mathbf L$ 对称且 $L_1,L_2>0$。
    
    **第二步**（非负定判据）：对称矩阵非负定等价于各阶顺序主子式非负，即 $L_1>0$ 与 $L_1L_2-M^2\ge0$。
    
    **第三步**（反证）：若 $M^2>L_1L_2$，取 $i_1=\sqrt{L_2}$、$i_2=-\sqrt{L_1}$ 得 $W=L_1L_2-M\sqrt{L_1L_2}<0$，与 (2) 矛盾。
    
    **结论**：$0\le k\le1$；$k$ 越接近 $1$ 漏磁越少，$k=1$ 时两线圈完全耦合。$\square$

!!! abstract "定义 5.2（理想变压器）"
    **理想变压器**（ideal transformer）是 $k=1$、$L_1,L_2\to\infty$ 而无损耗、变比 $n=\dfrac{N_1}{N_2}=\sqrt{\dfrac{L_1}{L_2}}$ 保持有限的元件，两侧满足
    
    $$\dot U_1=n\dot U_2,\qquad \dot I_1=-\frac{\dot I_2}{n},\qquad u_1i_1+u_2i_2=0,$$
    
    末式说明它不储能也不耗能，只把功率从一侧搬到另一侧；两侧的参考方向都取电流流入同名端，故电流比带负号。

!!! abstract "定理 5.2（阻抗变换）"
    副边接阻抗 $Z_L$ 时，原边看进去的输入阻抗为 $Z_{in}=n^2Z_L$。

??? note "证明"
    **要证**：$Z_{in}=\dfrac{\dot U_1}{\dot I_1}=n^2Z_L$。
    
    **已知**：(1) $\dot U_1=n\dot U_2$、$\dot I_1=-\dot I_2/n$（定义 5.2）；(2) $\dot I_2$ 从同名端流入变压器，故流入负载的电流是 $-\dot I_2$，负载上 $\dot U_2=Z_L(-\dot I_2)$。
    
    **第一步**（副边关系）：$\dot U_2=-Z_L\dot I_2$。
    
    **第二步**（搬到原边）：$\dot U_1=n\dot U_2=-nZ_L\dot I_2$。
    
    **第三步**（代电流比）：由 $\dot I_2=-n\dot I_1$ 得 $\dot U_1=-nZ_L(-n\dot I_1)=n^2Z_L\dot I_1$。
    
    **第四步**（相除）：$Z_{in}=n^2Z_L$ 是 $Z_L$ 的正实倍数，故原边看到的仍是无源阻抗，只是被缩放了 $n^2$ 倍。
    
    **结论**：$n>1$ 时阻抗按 $n^2$ 放大，取 $n=\sqrt{Z_{in}/Z_L}$ 即可实现阻抗匹配。$\square$

## 6. 例题：RLC 串联的正弦稳态

!!! example "例 6.1（RLC 串联的完整求解）"
    $R=30\ \Omega$、$L=160\ \mathrm{mH}$、$C=50\ \mu\mathrm{F}$ 串联接在 $u(t)=100\sqrt2\cos(500t)\ \mathrm{V}$ 上。求电流 $i(t)$、各元件电压、有功、无功、视在功率与功率因数。

??? note "解答"
    **第一步**（阻抗）：$X_L=\omega L=500\times0.16=80\ \Omega$，$X_C=\dfrac1{\omega C}=\dfrac1{500\times50\times10^{-6}}=40\ \Omega$，故 $Z=30+j(80-40)=30+j40=50\angle53.13^\circ\ \Omega$。
    
    **第二步**（电流）：$\dot I=\dfrac{100\angle0^\circ}{50\angle53.13^\circ}=2\angle{-53.13^\circ}\ \mathrm{A}$，即 $i(t)=2\sqrt2\cos(500t-53.13^\circ)\ \mathrm{A}$，电流滞后电压 $53.13^\circ$，电路呈感性。
    
    **第三步**（元件电压）：$U_R=RI=60\ \mathrm{V}$、$U_L=X_LI=160\ \mathrm{V}$、$U_C=X_CI=80\ \mathrm{V}$；校核 $\sqrt{U_R^2+(U_L-U_C)^2}=\sqrt{60^2+80^2}=100\ \mathrm{V}=U$，注意 $U_L$ 与 $U_C$ 反相，不能直接代数相加。
    
    **第四步**（功率）：$P=I^2R=4\times30=120\ \mathrm{W}$、$Q=I^2X=4\times40=160\ \mathrm{var}$、$S=UI=200\ \mathrm{VA}$；校核 $\sqrt{120^2+160^2}=200=S$，$\lambda=P/S=0.6$；另由 $U_RI=60\times2=120\ \mathrm{W}$ 独立验证有功。$\square$

!!! example "例 6.2（串联谐振：把功率因数调到 1）"
    在例 6.1 的电路中换一个电容，使 $\lambda=1$。求电容值、电流与有功功率，并说明电抗元件上的电压为何会超过电源电压。

??? note "解答"
    **第一步**（谐振条件）：$\lambda=1$ 要求 $\varphi=0$，即 $X_L+X_C=0$，故 $X_C'=X_L=80\ \Omega$，$C'=\dfrac1{\omega X_C'}=\dfrac1{500\times80}=25\ \mu\mathrm{F}$。
    
    **第二步**（电流）：此时 $Z=R=30\ \Omega$，$I=100/30\approx3.33\ \mathrm{A}$，$i(t)=3.33\sqrt2\cos500t\ \mathrm{A}$，与电源同相。
    
    **第三步**（功率）：$P=UI=100\times3.33\approx333\ \mathrm{W}$，$Q=0$，$S=P$；校核 $I^2R=3.33^2\times30\approx333\ \mathrm{W}$，且 $U_R=IR=100\ \mathrm{V}$ 恰等于电源电压。
    
    **第四步**（过电压）：$U_L=IX_L=3.33\times80\approx267\ \mathrm{V}$，是电源电压的 $2.67$ 倍，比值正是 $\dfrac{\omega L}{R}=\dfrac{80}{30}$；$U_L$ 与 $U_C$ 大小相等、相位相反，彼此抵消，电源只需提供 $U_R$。$\square$

## 习题

1. 已知 $u(t)=311\cos(314t)\ \mathrm{V}$、$i(t)=5\cos(314t-60^\circ)\ \mathrm{A}$（振幅形式）。求有效值、相位差与三种功率。

2. 对称三相 Y 接负载接在线电压 $380\ \mathrm{V}$ 的电源上，每相阻抗 $Z=8+j6\ \Omega$。求相电压、相电流、线电流、三相有功与视在功率。

3. 理想变压器变比 $n=10$，副边接 $8\ \Omega$ 电阻。求原边输入阻抗；若原边加 $100\ \mathrm{V}$，求副边电压、副边电流与原边电流。

??? note "习题答案"
    **1.** $U=311/\sqrt2\approx220\ \mathrm{V}$，$I=5/\sqrt2\approx3.54\ \mathrm{A}$，电压超前电流 $60^\circ$；$S=UI\approx778\ \mathrm{VA}$，$P=S\cos60^\circ\approx389\ \mathrm{W}$，$Q=S\sin60^\circ\approx674\ \mathrm{var}$，$\lambda=0.5$。校核 $\sqrt{389^2+674^2}\approx778$。
    
    **2.** 相电压 $U_p=380/\sqrt3\approx220\ \mathrm{V}$；$|Z|=10\ \Omega$，故 $I_p=I_l=22\ \mathrm{A}$，$\cos\varphi=8/10=0.8$；$P=3U_pI_p\cos\varphi=3\times220\times22\times0.8\approx11.6\ \mathrm{kW}$，$S=\sqrt3U_lI_l=\sqrt3\times380\times22\approx14.5\ \mathrm{kVA}$。
    
    **3.** $Z_{in}=n^2Z_L=100\times8=800\ \Omega$；$I_1=100/800=0.125\ \mathrm{A}$，$U_2=U_1/n=10\ \mathrm{V}$，$I_2=nI_1=1.25\ \mathrm{A}$；校核 $U_2/I_2=10/1.25=8\ \Omega=Z_L$，两侧功率同为 $12.5\ \mathrm{W}$。

## 相关页面

- [频率响应与谐振](frequency-resonance.md)：由 $Z(j\omega)$ 随频率的变化看通频带、品质因数与串并联谐振。

- [动态电路的 s 域分析](s-domain.md)：把 $j\omega$ 换成 $s$，同一套阻抗法处理暂态与网络函数。

- [二端口网络](two-port.md)：把本页的阻抗概念推广到双口的 $Z$、$Y$、$H$、$ABCD$ 参数。

- [电路理论](index.md)：本组 5 页的目录与阅读顺序。
