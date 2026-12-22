# 分布参数电路与传输线

集总电路把导线当成理想连接，同一根线上各点的电压相同；但电磁扰动沿线传播需要时间，当信号变化的特征时间与传播时间可比，导线本身就成了既储能又耗能的分布元件。本页从集总近似的失效判据出发，建立传输线方程与行波解，讨论特性阻抗、反射与驻波、阻抗匹配和无畸变条件，最后处理数字脉冲在失配线上的多次反射。

!!! tip "前置与后续"
    - 前置：[频率响应与谐振](frequency-resonance.md)（相量与复阻抗）、[二端口网络](two-port.md)（用 ABCD 参数描述一段线）、[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](../../physics/electromagnetism/maxwell-waves.md)（为什么 $v_p=1/\sqrt{\mu\varepsilon}$）
    - 后续：[波导与谐振腔](../../physics/electromagnetism/waveguides.md)（横向尺寸不再远小于波长时的传播）、[模拟电子技术](../analog/index.md)（器件层面的高频应用）

## 1. 从集总到分布：分布参数与集总近似判据

集总假设的失效条件是线长可与工作波长相比；记线上相速为 $v_p$、工作波长为 $\lambda=v_p/f$、线长为 $\ell$，这一节把导线的分布参数写出来，并给出工程上常用的判断界线。

!!! abstract "定义 1.1（分布参数与均匀传输线）"
    把导线的串联电阻、串联电感、并联电导、并联电容按单位长度摊开，记为

    $$R',\quad L',\quad G',\quad C'\qquad(\Omega/\mathrm{m},\ \mathrm{H/m},\ \mathrm{S/m},\ \mathrm{F/m}),$$

    长 $\Delta z$ 的线元具有串联阻抗 $Z'\Delta z$、并联导纳 $Y'\Delta z$，其中 $Z'=R'+\mathrm{j}\omega L'$、$Y'=G'+\mathrm{j}\omega C'$，$\omega=2\pi f$ 为角频率。电压与电流此时是二元函数 $v(z,t)$、$i(z,t)$；参数与 $z$ 无关的线称为**均匀传输线**（uniform transmission line），本页只讨论均匀线。$L'$ 与 $C'$ 分别来自导线的储磁能与导体间的储电能，$R'$、$G'$ 来自导体与介质的损耗。

工程上常用两个判据：线长不超过工作波长的十分之一，即 $\ell\le\lambda/10$；或单程时延 $t_d=\ell/v_p$ 不超过信号上升时间 $t_r$ 的六分之一，即 $t_d\le t_r/6$。它们都是「沿线相位变化足够小」的工程判据，不是精确定理；$\ell\le\lambda/10$ 意味着沿线相位差不超过约 $36^\circ$。$50\ \mathrm{Hz}$ 市电在架空线上的波长约 $6000\ \mathrm{km}$，几十米的母线当然可按集总处理；$1\ \mathrm{GHz}$ 信号在印制板微带线上的波长只有约 $20\ \mathrm{cm}$，几厘米的走线就必须按波处理。

## 2. 传输线方程与正弦稳态解

把线切成无穷多个线元：每个线元既有串联阻抗又有并联导纳，于是电压因串联压降而沿线下降、电流因并联分流而沿线下降，两者互相耦合。这正是集总模型无法表达的部分。

!!! abstract "定理 2.1（传输线方程）"
    对均匀传输线，电压与电流满足

    $$\frac{\partial v}{\partial z}=-R'i-L'\frac{\partial i}{\partial t},\qquad \frac{\partial i}{\partial z}=-G'v-C'\frac{\partial v}{\partial t},$$

    右端分别是串联阻抗上的压降与并联导纳上的分流；两式各含另一个变量，必须联立求解。它们历史上来自电报工程，故又称**电报方程**（telegrapher's equations）。

??? note "推导"
    **目标**：由基尔霍夫定律用于线元得到上述两式。

    **已知**：(1) 单位长度参数与线元模型（定义 1.1）；(2) $v,i$ 对 $z,t$ 可微，$\Delta z\to0$ 时余项为 $o(\Delta z)$。

    **第一步（KVL 与 KCL）**：取长 $\Delta z$ 的线元，电压降等于串联阻抗上的压降，$v(z+\Delta z,t)-v(z,t)=-R'\Delta z\,i-L'\Delta z\,\partial_t i$；电流减少量等于并联导纳上的分流，$i(z+\Delta z,t)-i(z,t)=-G'\Delta z\,v-C'\Delta z\,\partial_t v$。

    **第二步（取极限）**：两式同除以 $\Delta z$ 后令 $\Delta z\to0$，左端为差商，得两式；并联项中 $v$ 取 $z$ 还是 $z+\Delta z$ 在极限下无差别。

    **结论**：两式联立即传输线方程，对任意波形成立；正弦稳态只是其中一条求解路径。$\square$

在正弦稳态下取有效值相量（下同），记 $v(z,t)=\operatorname{Re}[\sqrt2\,\dot V(z)\mathrm{e}^{\mathrm{j}\omega t}]$、$i$ 同理；定理 2.1 化为 $\mathrm{d}\dot V/\mathrm{d}z=-Z'\dot I$、$\mathrm{d}\dot I/\mathrm{d}z=-Y'\dot V$，消去一个变量即得二阶方程。

!!! abstract "定理 2.2（正弦稳态通解）"
    定义复传播常数与特性阻抗

    $$\gamma=\sqrt{(R'+\mathrm{j}\omega L')(G'+\mathrm{j}\omega C')}=\alpha+\mathrm{j}\beta,\qquad Z_0=\sqrt{\frac{R'+\mathrm{j}\omega L'}{G'+\mathrm{j}\omega C'}},$$

    其中 $\alpha$ 为**衰减常数**、$\beta$ 为**相位常数**，相速与波长由 $v_p=\omega/\beta$、$\lambda=2\pi/\beta$ 给出。电压与电流相量满足

    $$\frac{\mathrm{d}^2\dot V}{\mathrm{d}z^2}=\gamma^2\dot V,\qquad \dot V(z)=\dot V^+e^{-\gamma z}+\dot V^-e^{+\gamma z},$$

    $$\dot I(z)=\frac{\dot V^+}{Z_0}e^{-\gamma z}-\frac{\dot V^-}{Z_0}e^{+\gamma z}.$$

    两个指数项分别对应沿 $+z$ 与 $-z$ 传播的行波，$\dot V^\pm$ 由边界条件确定。

??? note "证明"
    **要证**：通解形如上式，且 $\dot I$ 中反向波的符号为负。

    **已知**：(1) 相量方程 $\mathrm{d}\dot V/\mathrm{d}z=-Z'\dot I$、$\mathrm{d}\dot I/\mathrm{d}z=-Y'\dot V$（定理 2.1）；(2) $\gamma^2=Z'Y'$、$\gamma/Z'=1/Z_0$（上式定义）；(3) 二阶常系数线性齐次方程的通解为两个指数解之和。

    **第一步（化为一元二阶方程）**：对第一式求导并代入第二式，得 $\mathrm{d}^2\dot V/\mathrm{d}z^2=Z'Y'\dot V=\gamma^2\dot V$，特征根为 $\pm\gamma$，故 $\dot V=\dot V^+e^{-\gamma z}+\dot V^-e^{+\gamma z}$。

    **第二步（回代求电流）**：由 $\dot I=-\frac{1}{Z'}\frac{\mathrm{d}\dot V}{\mathrm{d}z}=\frac{\gamma}{Z'}\left(\dot V^+e^{-\gamma z}-\dot V^-e^{+\gamma z}\right)$，再用 (2) 即得要证形式。

    **结论**：通解分解为两个方向相反的行波；负号表示反向波的电流方向与正向波相反。$\square$

## 3. 无损耗线、低损耗近似与无畸变条件

上一节的 $\gamma$ 与 $Z_0$ 一般随频率变化。工程上最常用的是先声明 $R'=G'=0$ 的无损耗近似，或声明 $R'\ll\omega L'$、$G'\ll\omega C'$ 的低损耗近似；无畸变条件则回答脉冲能否保持波形。

!!! abstract "定理 3.1（无损耗线的参数）"
    设 $R'=G'=0$（无损耗），则

    $$Z_0=\sqrt{\frac{L'}{C'}}\in\mathbb R,\qquad \alpha=0,\qquad \beta=\omega\sqrt{L'C'},\qquad v_p=\frac{1}{\sqrt{L'C'}}.$$

    对同轴、平行双导线这类横电磁（TEM）结构，$L'C'=\mu\varepsilon$，故 $v_p=1/\sqrt{\mu\varepsilon}=c/\sqrt{\varepsilon_r\mu_r}$（$\mu$、$\varepsilon$ 为介质的磁导率与电容率，$\varepsilon_r$、$\mu_r$ 为其相对值，$c$ 为真空光速）；同轴线的特性阻抗为 $Z_0=\frac{1}{2\pi}\sqrt{\frac{\mu}{\varepsilon}}\ln\frac{b}{a}$，$b/a$ 为外内导体半径比。

??? note "证明"
    **要证**：无损耗时四个参数式以及 TEM 结构下的 $v_p=1/\sqrt{\mu\varepsilon}$。

    **已知**：(1) 定理 2.2 的 $\gamma=\sqrt{Z'Y'}$、$Z_0=\sqrt{Z'/Y'}$；(2) 无损耗时 $Z'=\mathrm{j}\omega L'$、$Y'=\mathrm{j}\omega C'$；(3) 同轴线的单位长度参数 $L'=\frac{\mu}{2\pi}\ln\frac{b}{a}$、$C'=\frac{2\pi\varepsilon}{\ln(b/a)}$（由[静电场：库仑定律、高斯定理与电势](../../physics/electromagnetism/electrostatics.md)的高斯定理与[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](../../physics/electromagnetism/magnetostatics.md)的安培环路定理算出）。

    **第一步（乘积与比值）**：$Z'Y'=-\omega^2L'C'$，取主值平方根得 $\gamma=\mathrm{j}\omega\sqrt{L'C'}$；$Z_0=\sqrt{L'/C'}$ 为实数。

    **第二步（读参数并代入几何）**：$\alpha=\mathrm{Re}\,\gamma=0$、$\beta=\omega\sqrt{L'C'}$，故 $v_p=\omega/\beta=1/\sqrt{L'C'}$、$\lambda=v_p/f$；再由 (3) 的 $L'C'=\mu\varepsilon$ 得 $v_p=1/\sqrt{\mu\varepsilon}$ 及 $Z_0=\sqrt{L'/C'}=\frac{1}{2\pi}\sqrt{\frac{\mu}{\varepsilon}}\ln\frac{b}{a}$。

    **结论**：无损耗时 $Z_0$ 是纯实数，$\alpha=0$（不衰减），$v_p$ 与频率无关（无色散）。$\square$

空气同轴线（$\varepsilon_r\approx1$）中 $Z_0\approx60\ln(b/a)\ \Omega$：$b/a=2.3$ 给出 $50\ \Omega$，$b/a=3.5$ 给出 $75\ \Omega$，这是射频与视频电缆两种标准阻抗的几何来源。

!!! abstract "定理 3.2（低损耗近似）"
    设 $R'\ll\omega L'$、$G'\ll\omega C'$（低损耗），则

    $$\alpha\approx\frac{R'}{2Z_0}+\frac{G'Z_0}{2},\qquad \beta\approx\omega\sqrt{L'C'}.$$

    两项损耗各自可加：$R'$ 的贡献随 $Z_0$ 增大而减小，$G'$ 的贡献随 $Z_0$ 增大而增大，故存在使衰减最小的特性阻抗 $Z_0=\sqrt{R'/G'}$。

??? note "证明"
    **要证**：$\gamma$ 的实部与虚部分别如上。

    **已知**：(1) $\gamma=\sqrt{(R'+\mathrm{j}\omega L')(G'+\mathrm{j}\omega C')}$；(2) 低损耗条件给 $|R'/(\mathrm{j}\omega L')|\ll1$、$|G'/(\mathrm{j}\omega C')|\ll1$；(3) $(1+x)^{1/2}=1+x/2+O(x^2)$。

    **第一步（提公因子并展开）**：$\gamma=\mathrm{j}\omega\sqrt{L'C'}\left(1+\frac{R'}{\mathrm{j}\omega L'}\right)^{1/2}\left(1+\frac{G'}{\mathrm{j}\omega C'}\right)^{1/2}$；用 (3) 保留一阶项得 $\gamma\approx\mathrm{j}\omega\sqrt{L'C'}+\frac{R'}{2}\sqrt{\frac{C'}{L'}}+\frac{G'}{2}\sqrt{\frac{L'}{C'}}$。

    **第二步（读实虚部）**：低损耗条件给出 $Z_0\approx\sqrt{L'/C'}$，故实部为 $\frac{R'}{2Z_0}+\frac{G'Z_0}{2}$，虚部为 $\omega\sqrt{L'C'}$。

    **结论**：小损耗几乎不改变相速，只引入与频率弱相关的衰减；$\alpha$ 的两项随 $Z_0$ 此消彼长，在 $Z_0=\sqrt{R'/G'}$ 处最小。$\square$

!!! abstract "定理 3.3（无畸变条件）"
    对一切频率，衰减常数与频率无关且相位常数正比于频率（等价地 $v_p$ 与频率无关），当且仅当

    $$\frac{R'}{L'}=\frac{G'}{C'}.$$

    此时 $\alpha=\sqrt{R'G'}=\frac{R'}{Z_0}=G'Z_0$、$\beta=\omega\sqrt{L'C'}$、$Z_0=\sqrt{L'/C'}$ 均为与频率无关的实常数；满足该条件的线称为**无畸变线**（distortionless line）。

??? note "证明"
    **要证**：上述充要条件，以及满足条件时各参数的值。

    **已知**：(1) $\gamma^2=(R'+\mathrm{j}\omega L')(G'+\mathrm{j}\omega C')$；(2) $\gamma=\alpha+\mathrm{j}\beta$，故 $\gamma^2=\alpha^2-\beta^2+2\mathrm{j}\alpha\beta$；(3) 正数 $x,y$ 满足 $x+y\ge2\sqrt{xy}$，等号当且仅当 $x=y$。

    **第一步（比较系数）**：设 $\alpha$ 与 $\omega$ 无关、$\beta=k\omega$，则 $\gamma^2=\alpha^2-k^2\omega^2+2\mathrm{j}k\alpha\omega$；与 (1) 展开后的 $R'G'-\omega^2L'C'+\mathrm{j}\omega(R'C'+L'G')$ 比较，$\omega^2$ 项给 $k^2=L'C'$、常项给 $\alpha^2=R'G'$、$\omega$ 项给 $R'C'+L'G'=2\alpha k=2\sqrt{R'G'}\sqrt{L'C'}$，这恰是 (3) 的等号情形，故 $R'C'=L'G'$，即 $R'/L'=G'/C'$。

    **第二步（充分性）**：设 $R'/L'=G'/C'=\kappa$，则 $Z'=L'(\kappa+\mathrm{j}\omega)$、$Y'=C'(\kappa+\mathrm{j}\omega)$，$\gamma=\sqrt{L'C'}(\kappa+\mathrm{j}\omega)$，故 $\alpha=\kappa\sqrt{L'C'}=\sqrt{R'G'}=\frac{R'}{Z_0}$、$\beta=\omega\sqrt{L'C'}$ 均与频率无关，且 $Z_0=\sqrt{L'/C'}$ 为实常数。

    **结论**：无畸变要求 $R'/L'=G'/C'$；不满足时不同频率的衰减与相速不同，脉冲必然展宽。$\square$

实际电缆以导体损耗为主，$R'/L'\gg G'/C'$；早期长距离电话线故意加大 $L'$（加感线圈）来逼近条件，代价是 $v_p$ 下降、通带变窄。理想的无损耗线自动满足 $R'/L'=G'/C'$ 且 $\alpha=0$，在匹配端接下任意波形只被整体平移、不衰减，不发生畸变。

## 4. 反射系数、驻波比与阻抗匹配

负载不等于 $Z_0$ 时，一部分波在终端被反射，正反向波叠加成驻波：电压振幅沿线起伏，某些位置出现比入射波还高的电压。反射系数把这件事量化，驻波比把它压缩成一个数，匹配则让反射为零。

!!! abstract "定义 4.1（反射系数、输入阻抗与驻波比）"
    以 $d$ 表示到负载的距离、$Z_L$ 为负载阻抗，终端反射系数与沿线反射系数为

    $$\Gamma_L=\frac{Z_L-Z_0}{Z_L+Z_0},\qquad \Gamma(d)=\Gamma_L\mathrm{e}^{-2\gamma d},$$

    其中 $\Gamma_L$ 也是负载处反向波与正向波之比（由负载条件 $Z_L=\dot V(\ell)/\dot I(\ell)$ 与定理 2.2 得到）。距负载 $d$ 处向负载看去的**输入阻抗**（input impedance）与反射系数一一对应：

    $$Z(d)=Z_0\frac{1+\Gamma(d)}{1-\Gamma(d)},$$

    线段输入端（$d=\ell$）的值简记为 $Z_{\mathrm{in}}$。沿线电压相量的模的最大值 $V_{\max}$ 与最小值 $V_{\min}$ 之比称为**电压驻波比**（VSWR，记 $\rho$）。$\Gamma_L=0$ 即 $\rho=1$，称为**匹配**（matching）；$\Gamma_L=\pm1$ 对应全反射（开路与短路），此时 $\rho\to\infty$。

!!! abstract "定理 4.1（无损耗线上的驻波与输入阻抗）"
    设线无损耗、$R'=G'=0$，则 $|\Gamma(d)|=|\Gamma_L|$ 处处相同，输入阻抗化为

    $$Z(d)=Z_0\frac{Z_L+\mathrm{j}Z_0\tan\beta d}{Z_0+\mathrm{j}Z_L\tan\beta d},$$

    电压相量的模在 $|\dot V^+|(1+|\Gamma_L|)$ 与 $|\dot V^+|(1-|\Gamma_L|)$ 之间起伏，相邻极大点（或极小点）相距 $\lambda/2$；驻波比与反射系数互相唯一确定

    $$\rho=\frac{V_{\max}}{V_{\min}}=\frac{1+|\Gamma_L|}{1-|\Gamma_L|},\qquad |\Gamma_L|=\frac{\rho-1}{\rho+1},$$

    被反射的功率占比为 $|\Gamma_L|^2$，进入负载的功率占比为 $1-|\Gamma_L|^2$。

??? note "证明"
    **要证**：无损耗时的输入阻抗式、振幅极值与间距、$\rho$ 与 $|\Gamma_L|$ 的互化以及功率比。

    **已知**：(1) 由定理 2.2 的通解与定义 4.1 的负载处波比得 $\dot V(z)=\dot V^+e^{-\gamma z}\left[1+\Gamma_L\mathrm{e}^{-2\gamma(\ell-z)}\right]$；(2) 无损耗时 $\gamma=\mathrm{j}\beta$，$|e^{-2\mathrm{j}\beta d}|=1$；(3) $|1+re^{\mathrm{j}\varphi}|$ 在 $\varphi=0$ 取最大值 $1+r$、在 $\varphi=\pi$ 取最小值 $1-r$（$0\le r<1$）；(4) 定义 4.1 的 $Z(d)=Z_0\frac{1+\Gamma(d)}{1-\Gamma(d)}$。

    **第一步（振幅与位置）**：用 $d=\ell-z$ 把 (1) 写成 $|\dot V(d)|=|\dot V^+||1+\Gamma_L\mathrm{e}^{-2\mathrm{j}\beta d}|$；令 $\Gamma_L=|\Gamma_L|\mathrm{e}^{\mathrm{j}\theta_L}$，则相位 $\varphi=\theta_L-2\beta d$ 随 $d$ 变化，由 (3) 得极值 $|\dot V^+|(1\pm|\Gamma_L|)$，极大点在 $\theta_L-2\beta d=2n\pi$ 处（$n$ 为整数）；$\varphi$ 改变 $2\pi$ 对应 $d$ 改变 $\lambda/2$，故相邻极大点相距 $\lambda/2$，极小点与极大点错开 $\lambda/4$。

    **第二步（输入阻抗式）**：把 $\Gamma(d)=\Gamma_L\mathrm{e}^{-2\mathrm{j}\beta d}$ 与 $\Gamma_L=(Z_L-Z_0)/(Z_L+Z_0)$ 代入 (4)，分子分母同乘 $(Z_L+Z_0)\mathrm{e}^{2\mathrm{j}\beta d}$，得 $Z(d)=Z_0\frac{Z_L(\mathrm{e}^{2\mathrm{j}\beta d}+1)+Z_0(\mathrm{e}^{2\mathrm{j}\beta d}-1)}{Z_L(\mathrm{e}^{2\mathrm{j}\beta d}-1)+Z_0(\mathrm{e}^{2\mathrm{j}\beta d}+1)}=Z_0\frac{Z_L+\mathrm{j}Z_0\tan\beta d}{Z_0+\mathrm{j}Z_L\tan\beta d}$。

    **第三步（驻波比与功率）**：两极值相除得 $\rho=(1+|\Gamma_L|)/(1-|\Gamma_L|)$，反解得 $|\Gamma_L|=(\rho-1)/(\rho+1)$；反射波功率为 $|\dot V^+|^2|\Gamma_L|^2/Z_0$，入射波为 $|\dot V^+|^2/Z_0$，比值为 $|\Gamma_L|^2$。

    **结论**：失配的全部后果由 $|\Gamma_L|$ 一个数刻画，$\rho$ 只是它的另一种写法；输入阻抗式则是反射系数在无损耗线上的具体化。$\square$

!!! abstract "定理 4.2（四分之一波长变换与半波长复现）"
    设线无损耗、$R'=G'=0$。长度为 $d=\lambda/4$ 的线段满足 $Z_{\mathrm{in}}=Z_0^2/Z_L$，长度为 $d=\lambda/2$ 的线段满足 $Z_{\mathrm{in}}=Z_L$。因此特性阻抗为 $Z_1=\sqrt{Z_0Z_L}$ 的 $\lambda/4$ 线段可在其中心频率上把 $Z_L$ 匹配到 $Z_0$。

??? note "证明"
    **要证**：两个特殊长度的输入阻抗，以及 $\lambda/4$ 变换器的构造。

    **已知**：(1) 无损耗线输入阻抗 $Z_{\mathrm{in}}=Z_0\frac{Z_L+\mathrm{j}Z_0\tan\beta d}{Z_0+\mathrm{j}Z_L\tan\beta d}$（定理 4.1）；(2) $\beta=2\pi/\lambda$，$\tan(\pi/2)$ 发散、$\tan\pi=0$。

    **第一步（两个特殊长度）**：$\lambda/4$ 时 $\beta d=\pi/2$，把 (1) 的分子分母同除以 $\tan\beta d$ 后取极限得 $Z_{\mathrm{in}}=Z_0\cdot\frac{\mathrm{j}Z_0}{\mathrm{j}Z_L}=Z_0^2/Z_L$；$\lambda/2$ 时 $\beta d=\pi$、$\tan\beta d=0$，故 $Z_{\mathrm{in}}=Z_L$。

    **第二步（变换器）**：把特性阻抗 $Z_1$ 的 $\lambda/4$ 线段接在 $Z_L$ 之前，从 $Z_0$ 线看进去为 $Z_1^2/Z_L$；令其等于 $Z_0$ 得 $Z_1=\sqrt{Z_0Z_L}$，此时反射系数为零。

    **结论**：$\lambda/4$ 线段是阻抗倒置器，$\lambda/2$ 线段对阻抗透明；前者只在中心频率上严格匹配，这是它带宽窄的根源。$\square$

## 5. 矩形脉冲的多次反射

数字信号是脉冲而不是正弦波。脉冲前沿到达负载时，若负载不匹配就反射回来；反射波回到源端，若源端内阻也不等于 $Z_0$，又被反射回负载。两端之间来回弹射的波在示波器上表现为阶梯、过冲与振铃。

!!! abstract "定义 5.1（两端反射系数与单程时延）"
    设源为幅值 $V_S$ 的阶跃、内阻 $R_S$，纯阻负载 $Z_L$，线无损耗且特性阻抗 $Z_0$ 为实数，线长 $\ell$、相速 $v_p$。负载端反射系数 $\Gamma_L$ 由定义 4.1 给出，源端反射系数与单程时延定义为

    $$\Gamma_S=\frac{R_S-Z_0}{R_S+Z_0},\qquad T=\frac{\ell}{v_p},$$

    初始入射波为 $V^+=V_S\frac{Z_0}{R_S+Z_0}$。$T$ 为单程时延，波往返一次用 $2T$；$\Gamma_S=-1$ 对应理想电压源（内阻为零），$\Gamma_S=+1$ 对应理想电流源（内阻无穷）。

!!! abstract "定理 5.1（多次反射的稳态）"
    对幅值 $V_S$ 的阶跃输入，负载电压只在 $t=T,3T,5T,\dots$ 时刻跳变，第 $n$ 次的增量为

    $$\Delta V_n=V^+(1+\Gamma_L)(\Gamma_S\Gamma_L)^{n-1},$$

    各次增量之和收敛到直流分压

    $$V_L=\frac{V^+(1+\Gamma_L)}{1-\Gamma_S\Gamma_L}=\frac{V_SZ_L}{R_S+Z_L};$$

    特别地，$R_S=Z_0$ 或 $Z_L=Z_0$ 时只有第一项，波形没有多次反射。

??? note "证明"
    **要证**：增量的等比形式、级数和，以及两个特例。

    **已知**：(1) 反射系数、初始入射波与单程时延的定义（定义 5.1）；(2) 几何级数 $\sum_{n\ge1}q^{n-1}=\frac{1}{1-q}$（$|q|<1$）；(3) $R_S,Z_L,Z_0>0$ 时 $|\Gamma_S\Gamma_L|<1$。

    **第一步（反弹图）**：波每次到达负载，透射进负载的部分是入射波的 $1+\Gamma_L$ 倍；每次往返，波被源端与终端各反射一次，幅值乘以 $\Gamma_S\Gamma_L$。故 $\Delta V_1=V^+(1+\Gamma_L)$，此后按公比 $\Gamma_S\Gamma_L$ 递减。

    **第二步（求和并化简分母）**：由 (3) 级数收敛，$V_L=\Delta V_1/(1-\Gamma_S\Gamma_L)$；而 $1-\Gamma_S\Gamma_L=\frac{(R_S+Z_0)(Z_L+Z_0)-(R_S-Z_0)(Z_L-Z_0)}{(R_S+Z_0)(Z_L+Z_0)}=\frac{2Z_0(R_S+Z_L)}{(R_S+Z_0)(Z_L+Z_0)}$。

    **第三步（代入与特例）**：把 $V^+$、$1+\Gamma_L=\frac{2Z_L}{Z_L+Z_0}$ 与第二步结果代入，得 $V_L=V_S\frac{2Z_LZ_0}{(R_S+Z_0)(Z_L+Z_0)}\cdot\frac{(R_S+Z_0)(Z_L+Z_0)}{2Z_0(R_S+Z_L)}=\frac{V_SZ_L}{R_S+Z_L}$。$\Gamma_S=0$ 或 $\Gamma_L=0$ 时级数只剩第一项，其值即直流分压。

    **结论**：多次反射只是把直流分压「分期付款」地给出，稳态只由 $R_S$、$Z_L$、$Z_0$ 决定，与线长和波速无关。$\square$

脉冲宽度 $\tau$ 与往返时间 $2T$ 的关系决定它看起来像什么：$\tau\ll2T$ 时各次到达的脉冲彼此分开，能看到一串脉冲；$\tau\gg2T$ 时它们叠在一起，表现为前沿过冲与随后的振铃；若源端匹配（$R_S=Z_0$），则无论负载如何失配都不会有第二次入射。

## 例题

!!! example "例 6.1（传输线判据：终端短路线的输入阻抗）"
    $50\ \Omega$ 无损耗线，$v_p=2.0\times10^8\ \mathrm{m/s}$，长 $\ell=10\ \mathrm{cm}$，终端短路。求 $f=500\ \mathrm{MHz}$ 与 $f=50\ \mathrm{MHz}$ 时的输入阻抗，并判断能否用集总模型。

??? note "解答"
    **第一步（波长与电气长度）**：由 $v_p=1/\sqrt{L'C'}$、$Z_0=\sqrt{L'/C'}$ 得 $L'=Z_0/v_p=2.5\times10^{-7}\ \mathrm{H/m}$。$\lambda=v_p/f$，$500\ \mathrm{MHz}$ 时 $\lambda=0.40\ \mathrm{m}$、$\beta\ell=2\pi\ell/\lambda=\pi/2$；$50\ \mathrm{MHz}$ 时 $\lambda=4.0\ \mathrm{m}$、$\beta\ell=0.157$。

    **第二步（两种频率）**：$500\ \mathrm{MHz}$ 时 $\beta\ell=\pi/2$，由定理 4.2，终端短路时 $\beta\ell=\pi/2$ 的线段等效为开路、$Z_{\mathrm{in}}\to\infty$；集总感抗给出 $\mathrm{j}\omega L'\ell=\mathrm{j}2\pi\times5\times10^8\times2.5\times10^{-7}\times0.1=\mathrm{j}78.5\ \Omega$，与真实值相差悬殊。$50\ \mathrm{MHz}$ 时 $Z_{\mathrm{in}}=\mathrm{j}Z_0\tan(0.157)=\mathrm{j}7.9\ \Omega$，集总感抗为 $\mathrm{j}\omega L'\ell=\mathrm{j}7.85\ \Omega$，两者只差约 $1\%$。

    **第三步（判据）**：$500\ \mathrm{MHz}$ 时 $\ell=\lambda/4>\lambda/10$、$\beta\ell=\pi/2$，远超判据，必须按分布参数处理；$50\ \mathrm{MHz}$ 时 $\ell=\lambda/40\le\lambda/10$，$\beta\ell=0.157$ 使沿线相位差很小，集总近似只产生约 $1\%$ 的误差，集总模型可用。$\square$

!!! example "例 6.2（多次反射：阶跃信号在失配线上的响应）"
    源为 $1\ \mathrm{V}$ 阶跃、内阻 $25\ \Omega$，接 $50\ \Omega$ 无损耗线与 $200\ \Omega$ 负载，单程时延 $T=1\ \mathrm{ns}$。求初始入射波、两端反射系数、负载电压随时间的变化，并与稳态值比较。

??? note "解答"
    **第一步（入射波）**：$V^+=V_S\frac{Z_0}{R_S+Z_0}=1\times\frac{50}{75}=0.667\ \mathrm{V}$。

    **第二步（反射系数）**：$\Gamma_L=\frac{200-50}{250}=0.6$，$\Gamma_S=\frac{25-50}{75}=-\frac{1}{3}$，故 $\Gamma_S\Gamma_L=-0.2$。

    **第三步（首次到达）**：$t=T$ 时 $v_L=V^+(1+\Gamma_L)=0.667\times1.6=1.067\ \mathrm{V}$。

    **第四步（后续各次）**：按定理 5.1，增量为公比 $-0.2$ 的等比数列 $1.067,\ -0.213,\ +0.043,\ -0.009,\dots$，故 $v_L$ 依次为 $1.067$、$0.853$、$0.896$、$0.887\ \mathrm{V}$。

    **第五步（稳态与解读）**：极限 $1.067/(1+0.2)=0.889\ \mathrm{V}$，与直流分压 $200/225=0.889\ \mathrm{V}$ 一致。波形先过冲到稳态值的 $1.2$ 倍，再以公比 $-0.2$ 衰减振荡——这正是失配线上的振铃。$\square$

## 习题

1. $50\ \Omega$ 无损耗线接 $100\ \Omega$ 纯阻负载。求 $\Gamma_L$、电压驻波比 $\rho$、距负载 $\lambda/4$ 处的输入阻抗；若要用 $\lambda/4$ 变换器把负载匹配到 $50\ \Omega$，变换器的特性阻抗应为多少？

2. 某电缆 $R'=2\ \Omega/\mathrm{m}$、$L'=250\ \mathrm{nH/m}$、$C'=100\ \mathrm{pF/m}$。求无畸变传输所需的 $G'$、此时 $100\ \mathrm{MHz}$ 下的衰减常数与特性阻抗，以及信号经 $100\ \mathrm{m}$ 后的衰减分贝数。

??? note "习题答案"
    **1.** $\Gamma_L=(100-50)/(100+50)=1/3$，$\rho=(1+1/3)/(1-1/3)=2$；距负载 $\lambda/4$ 处由定理 4.2 得 $Z_{\mathrm{in}}=Z_0^2/Z_L=2500/100=25\ \Omega$；变换器特性阻抗 $Z_1=\sqrt{Z_0Z_L}=\sqrt{50\times100}=70.7\ \Omega$，校核 $Z_1^2/Z_L=50\ \Omega$。

    **2.** 无畸变条件要求 $G'=R'C'/L'=2\times1.0\times10^{-10}/2.5\times10^{-7}=8\times10^{-4}\ \mathrm{S/m}$；此时 $\alpha=\sqrt{R'G'}=\sqrt{1.6\times10^{-3}}=0.04\ \mathrm{Np/m}$，$Z_0=\sqrt{L'/C'}=50\ \Omega$。$100\ \mathrm{m}$ 后 $\alpha\ell=4\ \mathrm{Np}$，折合 $8.686\times4=34.7\ \mathrm{dB}$，幅度只剩 $e^{-4}=1.8\%$。

## 相关页面

- [二端口网络](two-port.md)：一段均匀线的 ABCD 参数与端接输入阻抗，本页的行波结果在端口语言下的形式。

- [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](../../physics/electromagnetism/maxwell-waves.md)：$v_p=1/\sqrt{\mu\varepsilon}$ 的场论来源。

- [波导与谐振腔](../../physics/electromagnetism/waveguides.md)：横向尺寸与波长可比时，传输线模型让位于场解。

- [电路分析](index.md)：本课程的目录与阅读顺序。
