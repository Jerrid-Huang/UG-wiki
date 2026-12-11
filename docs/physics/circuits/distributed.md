# 分布参数电路与传输线

集总电路把导线当成理想连接：只有在元件内部才有电压与电流的关系，元件之间的导线上电压处处相同。但电磁扰动沿线传播需要时间，一旦信号变化的特征时间与传播时间可比，同一根导线上的电压就不再是同一个数，导线本身成了既储存磁能、电能又耗散功率的分布元件。本页建立描述这种情形的传输线方程，讨论特性阻抗、反射与驻波、阻抗匹配，最后处理数字脉冲在失配线上的多次反射。

!!! tip "前置与后续"
    - 前置：[频率响应与谐振](frequency-resonance.md)（复阻抗与相量）、[二端口网络](two-port.md)（用 ABCD 参数描述一段线）、[麦克斯韦方程组与电磁波](../electromagnetism/maxwell-waves.md)（为什么 $v_p=1/\sqrt{\mu\varepsilon}$）
    - 后续：[波导与谐振腔](../electromagnetism/waveguides.md)（横向尺寸不再远小于波长时的传播）；器件层面的应用见[模拟电路](../../electronics/analog/index.md)

## 1. 从集总到分布：何时必须用传输线模型

集总近似有一个隐含前提：**同一时刻整条线上的电压相同**，也就是传播时间可以忽略。把判据换算成波长最方便——线上传播的是波，波长 $\lambda=v_p/f$，只要线长 $\ell$ 远小于 $\lambda$，沿线各点的相位差就可以忽略。数量级已经能说明问题：50 Hz 市电在架空线上的波长约 6000 km，几十米的母线当然可以按集总处理；1 GHz 的信号在印制板微带线上的波长只有 $20\ \mathrm{cm}$ 量级，几厘米的走线就必须按波处理。界线在哪里，由下面的定量分析给出。

!!! abstract "定义 1.1（分布参数与均匀传输线）"
    把导线的串联电阻、串联电感、并联电导、并联电容按单位长度摊开，记为

    $$R',\quad L',\quad G',\quad C'\qquad(\Omega/\mathrm{m},\ \mathrm{H/m},\ \mathrm{S/m},\ \mathrm{F/m}),$$

    长 $\Delta z$ 的一段线元的串联阻抗为 $Z'\Delta z$、并联导纳为 $Y'\Delta z$，其中 $Z'=R'+j\omega L'$、$Y'=G'+j\omega C'$。电压与电流这时是二元函数 $v(z,t)$、$i(z,t)$。参数与 $z$ 无关的线称为**均匀传输线**，本页只讨论均匀线。它们不是「额外的元件」，而是同一段导线在大尺度下的两种描述：$L'$ 来自磁场的储磁能，$C'$ 来自导体间电场的储电能，$R'$、$G'$ 来自导体与介质的损耗。

!!! abstract "定理 1.1（短线的集总等效与一阶修正）"
    设无损耗线特性阻抗为 $Z_0$、相位常数为 $\beta$、总长 $\ell$，端接 $Z_L$，记电气长度 $\theta=\beta\ell$。当 $\theta\ll1$ 时

    $$Z_{\mathrm{in}}=Z_0\frac{Z_L+jZ_0\tan\theta}{Z_0+jZ_L\tan\theta}=Z_L+j\theta\,\frac{Z_0^2-Z_L^2}{Z_0}+O(\theta^2).$$

    集总模型给出的只是零阶项，一阶修正的大小由失配程度 $|Z_0^2-Z_L^2|/Z_0$ 与 $\theta$ 共同决定：匹配时修正消失，$Z_{\mathrm{in}}=Z_0$ 对任何长度的线都成立；失配时修正正比于 $\theta$，线越长越不能用集总模型。

??? note "证明"
    **要证**：$\theta\ll1$ 时上式成立，且短路、开路、匹配三种负载分别给出集总感抗、集总容抗与恒定阻抗。

    **已知**：(1) 无损耗线的输入阻抗式 $Z_{\mathrm{in}}=Z_0\frac{Z_L+jZ_0\tan\beta d}{Z_0+jZ_L\tan\beta d}$（由第 2 节定理 2.2 的通解配合第 4 节定义 4.1 得到，取 $d=\ell$）；(2) $\tan\theta=\theta+O(\theta^3)$；(3) 无损耗线满足 $\beta Z_0=\omega L'$ 与 $\beta/Z_0=\omega C'$（定理 3.1）。

    **第一步**（展开一次项）：把 (2) 代入 (1)，并对分母用 $1/(1+x)\approx1-x$ 展开，得 $Z_{\mathrm{in}}\approx(Z_L+jZ_0\theta)(1-jZ_L\theta/Z_0)=Z_L+j\theta\,(Z_0^2-Z_L^2)/Z_0+O(\theta^2)$。

    **第二步**（短路端与开路端）：$Z_L=0$ 时 $Z_{\mathrm{in}}\approx j\theta Z_0$，由 (3) 的 $\beta Z_0=\omega L'$ 得 $j\beta\ell Z_0=j\omega L'\ell$，正是长 $\ell$ 的集总电感；$Z_L\to\infty$ 时把 (1) 的分子分母同除以 $Z_L$，得 $Z_{\mathrm{in}}\to Z_0/(j\tan\theta)\approx1/(j\theta/Z_0)$，由 (3) 的 $\beta/Z_0=\omega C'$ 得 $1/(j\omega C'\ell)$，正是长 $\ell$ 的集总电容。

    **第三步**（匹配端）：$Z_L=Z_0$ 时 (1) 的分子分母相同，$Z_{\mathrm{in}}=Z_0$ 严格成立而与 $\theta$ 无关。

    **结论**：集总模型没有「错」，只是丢掉了 $O(\theta)$ 的修正；何时必须改用分布模型，就看这一项是否可与 $Z_L$ 相比。$\square$

工程上的两个常用判据由此而来：线长不超过波长的十分之一（$\theta\le36^\circ$），或单程时延 $t_d=\ell/v_p$ 不超过信号上升时间 $t_r$ 的六分之一。它们都只是「一阶修正够小」的方便提法，真正的判据始终是定理 1.1 里的修正项。

## 2. 传输线方程（电报方程）与正弦稳态解

现在把线切成无穷多个线元。每个线元都既有串联阻抗又有并联导纳，于是电压因串联压降而沿线下降，电流因并联分流而沿线下降，两者互相耦合——这正是集总模型无法表达的部分。

!!! abstract "定理 2.1（传输线方程）"
    对均匀线，电压与电流满足

    $$\frac{\partial v}{\partial z}=-R'i-L'\frac{\partial i}{\partial t},\qquad\frac{\partial i}{\partial z}=-G'v-C'\frac{\partial v}{\partial t}.$$

    右端分别给出串联阻抗上的压降与并联导纳上的分流；由于每一式都含另一个变量，两式必须联立求解。这两个方程历史上来自电报工程，故又称**电报方程**。

??? note "推导"
    **要证**：上述两式由基尔霍夫定律用于线元得到。

    **已知**：(1) 单位长度参数的含义（定义 1.1）；(2) 线元可视为串联合并的集总元件；(3) $v$、$i$ 对 $z$ 与 $t$ 可微，$\Delta z\to0$ 时余项为 $o(\Delta z)$。

    **第一步**（KVL 与 KCL）：沿线的电压降等于串联元件上的压降，$v(z+\Delta z,t)-v(z,t)=-R'\Delta z\,i-L'\Delta z\,\partial_ti$；流出线元的电流减少量等于并联元件的分流，$i(z+\Delta z,t)-i(z,t)=-G'\Delta z\,v-C'\Delta z\,\partial_tv$。

    **第二步**（取极限）：两式同除以 $\Delta z$ 后令 $\Delta z\to0$，左端是差商；$v$ 在并联项中取 $z$ 还是 $z+\Delta z$ 在极限下无差别。

    **结论**：两式联立即传输线方程；它们对任意波形成立，正弦稳态只是其中一种求解路径。$\square$

在正弦稳态下记 $v(z,t)=\mathrm{Re}[\tilde V(z)e^{j\omega t}]$，$i$ 同理，方程化为相量形式 $\mathrm{d}V/\mathrm{d}z=-Z'I$、$\mathrm{d}I/\mathrm{d}z=-Y'V$，消去一个变量后得到二阶方程。

!!! abstract "定理 2.2（正弦稳态通解）"
    记 $\gamma=\sqrt{(R'+j\omega L')(G'+j\omega C')}=\alpha+j\beta$、$Z_0=\sqrt{(R'+j\omega L')/(G'+j\omega C')}$，则

    $$\frac{\mathrm{d}^2V}{\mathrm{d}z^2}=\gamma^2V,\qquad V(z)=V^+e^{-\gamma z}+V^-e^{+\gamma z},$$

    $$I(z)=\frac{V^+}{Z_0}e^{-\gamma z}-\frac{V^-}{Z_0}e^{+\gamma z}.$$

    两个指数项分别对应沿 $+z$ 传播的正向波与沿 $-z$ 传播的反向波；$\alpha$ 为衰减常数、$\beta$ 为相位常数，$V^\pm$ 由两个边界条件确定。

??? note "证明"
    **要证**：通解形如上式，且 $I$ 中反向波的符号为负。

    **已知**：(1) 相量形式的方程 $\mathrm{d}V/\mathrm{d}z=-Z'I$、$\mathrm{d}I/\mathrm{d}z=-Y'V$（定理 2.1 代入 $e^{j\omega t}$ 并约去）；(2) 二阶常系数线性齐次方程的通解为两个指数解之和；(3) $\gamma^2=Z'Y'$ 与 $\gamma/Z'=\sqrt{Y'/Z'}=1/Z_0$。

    **第一步**（化为一元二阶方程）：对 $\mathrm{d}V/\mathrm{d}z=-Z'I$ 求导并把第二式代入，得 $\mathrm{d}^2V/\mathrm{d}z^2=Z'Y'V=\gamma^2V$；特征根为 $\pm\gamma$，故通解为 $V=V^+e^{-\gamma z}+V^-e^{+\gamma z}$，$V^\pm$ 是任意常数。

    **第二步**（回代求 $I$）：由 $I=-\frac1{Z'}\frac{\mathrm{d}V}{\mathrm{d}z}=\frac{\gamma}{Z'}\left(V^+e^{-\gamma z}-V^-e^{+\gamma z}\right)$，再用 (3) 把 $\gamma/Z'$ 换成 $1/Z_0$ 即得要证形式。

    **结论**：通解把响应分解为两个方向相反的行波；负号表示反向波的电流方向与正向波相反。$\square$

## 3. 特性阻抗、传播常数、相速与波长

一条无限长的线没有反射，波被一路吃掉、永远不回来。它「看进去」的阻抗既不可能是零也不可能是无穷，而是一个只由截面几何与介质决定的数——这就是特性阻抗的直观来源：它衡量的不是电阻，而是波在线上推进时所遇到的电压与电流之比。

!!! abstract "定义 3.1（特性阻抗、传播常数、相速与波长）"
    沿同一方向传播的行波，其电压与电流之比称为**特性阻抗**

    $$Z_0=\sqrt{\frac{R'+j\omega L'}{G'+j\omega C'}},\qquad \frac{V^+}{I^+}=Z_0,\quad\frac{V^-}{I^-}=-Z_0;$$

    复传播常数 $\gamma=\alpha+j\beta$ 的实部 $\alpha$ 是衰减常数、虚部 $\beta$ 是相位常数，并由此定义

    $$v_p=\frac{\omega}{\beta},\qquad \lambda=\frac{2\pi}{\beta}=\frac{v_p}{f}.$$

    $Z_0$ 一般是复数，随频率变化，不能像电阻那样用万用表测量——它是行波的比值，不是静态的阻值。

!!! abstract "定理 3.1（无损耗线的参数）"
    当 $R'=G'=0$ 时

    $$Z_0=\sqrt{\frac{L'}{C'}}\in\mathbb R,\qquad\alpha=0,\qquad\beta=\omega\sqrt{L'C'},\qquad v_p=\frac{1}{\sqrt{L'C'}}.$$

    对同轴、平行双导线这类横电磁（TEM）结构，$L'C'=\mu\varepsilon$，故 $v_p=1/\sqrt{\mu\varepsilon}=c/\sqrt{\varepsilon_r\mu_r}$；特性阻抗化为 $Z_0=\frac{1}{2\pi}\sqrt{\frac{\mu}{\varepsilon}}\ln\frac{b}{a}$（$b/a$ 为外内导体半径比）。

??? note "证明"
    **要证**：四个参数式，以及 TEM 结构下 $v_p=1/\sqrt{\mu\varepsilon}$。

    **已知**：(1) 定义 3.1 的 $\gamma=\sqrt{Z'Y'}$、$Z_0=\sqrt{Z'/Y'}$、$v_p=\omega/\beta$；(2) 同轴线的单位长度参数 $L'=\frac{\mu}{2\pi}\ln\frac{b}{a}$、$C'=\frac{2\pi\varepsilon}{\ln(b/a)}$（分别由[静电场](../electromagnetism/electrostatics.md)的高斯定理与[稳恒电流与磁场](../electromagnetism/magnetostatics.md)的安培环路定理算出）；(3) 无损耗时 $Z'=j\omega L'$、$Y'=j\omega C'$。

    **第一步**（乘积与比值）：由 (3)，$Z'Y'=-\omega^2L'C'$，取主值平方根得 $\gamma=j\omega\sqrt{L'C'}$；同理 $Z_0=\sqrt{L'/C'}$ 为实数。

    **第二步**（读参数并代入几何）：$\alpha=\mathrm{Re}\,\gamma=0$、$\beta=\omega\sqrt{L'C'}$，故 $v_p=\omega/\beta=1/\sqrt{L'C'}$、$\lambda=v_p/f$；再由 (2) 的 $L'C'=\mu\varepsilon$ 得 $v_p=1/\sqrt{\mu\varepsilon}$ 与 $Z_0=\sqrt{L'/C'}=\frac{1}{2\pi}\sqrt{\frac{\mu}{\varepsilon}}\ln\frac{b}{a}$。

    **结论**：无损耗线上 $Z_0$ 是纯实数（可以像电阻一样匹配），$\alpha=0$（不衰减），$v_p$ 与频率无关（无色散）。$\square$

空气同轴线 $\varepsilon_r\approx1$，$Z_0\approx60\ln(b/a)$：$b/a=2.3$ 给出 $50\ \Omega$，$b/a=3.5$ 给出 $75\ \Omega$，这正是射频与视频电缆两种标准阻抗的几何来源。有损耗时 $\gamma$ 的实部不再为零，可用下面的近似直接读出损耗的分配。

!!! abstract "定理 3.2（低损耗近似）"
    若 $R'\ll\omega L'$、$G'\ll\omega C'$，则

    $$\alpha\approx\frac{R'}{2Z_0}+\frac{G'Z_0}{2},\qquad\beta\approx\omega\sqrt{L'C'}.$$

    两项损耗各自可加：$R'$ 的贡献随 $Z_0$ 增大而减小，$G'$ 的贡献随 $Z_0$ 增大而增大，故存在使衰减最小的特性阻抗 $Z_0=\sqrt{R'/G'}$。

??? note "证明"
    **要证**：$\gamma$ 的实部与虚部分别如上。

    **已知**：(1) $\gamma=\sqrt{(R'+j\omega L')(G'+j\omega C')}$；(2) 低损耗条件给 $|R'/(j\omega L')|\ll1$、$|G'/(j\omega C')|\ll1$；(3) $(1+x)^{1/2}=1+x/2+O(x^2)$。

    **第一步**（提公因子并一阶展开）：$\gamma=j\omega\sqrt{L'C'}\left(1+\frac{R'}{j\omega L'}\right)^{1/2}\left(1+\frac{G'}{j\omega C'}\right)^{1/2}$，用 (3) 保留一阶项得 $\gamma\approx j\omega\sqrt{L'C'}+\frac{R'}{2}\sqrt{\frac{C'}{L'}}+\frac{G'}{2}\sqrt{\frac{L'}{C'}}$。

    **第二步**（读实虚部）：由 $Z_0\approx\sqrt{L'/C'}$，实部为 $\frac{R'}{2Z_0}+\frac{G'Z_0}{2}$，虚部为 $\omega\sqrt{L'C'}$。

    **结论**：小损耗只改变衰减，几乎不改相速；$\alpha$ 关于 $Z_0$ 的两项此消彼长，故在 $Z_0=\sqrt{R'/G'}$ 处最小。$\square$

## 4. 反射系数、驻波比与阻抗匹配

负载不等于 $Z_0$ 时，一部分波在终端被反射，正反向波叠加成驻波：电压振幅沿线起伏，某些位置出现比入射波还高的电压。反射系数把这件事量化，驻波比把它压缩成一个数，而匹配就是让这两个量都趋于理想值——反射为零意味着入射功率全部进入负载。

!!! abstract "定义 4.1（反射系数、驻波比与输入阻抗）"
    以 $d$ 表示到负载的距离，终端反射系数与沿线反射系数为

    $$\Gamma_L=\frac{Z_L-Z_0}{Z_L+Z_0},\qquad \Gamma(d)=\Gamma_L e^{-2\gamma d},$$

    输入阻抗与反射系数一一对应：$Z(d)=Z_0\frac{1+\Gamma(d)}{1-\Gamma(d)}$。电压振幅的最大值与最小值之比称为**电压驻波比** $\rho$，无损耗时

    $$Z(d)=Z_0\frac{Z_L+jZ_0\tan\beta d}{Z_0+jZ_L\tan\beta d},\qquad \rho=\frac{1+|\Gamma_L|}{1-|\Gamma_L|}.$$

    $\Gamma=0$ 即 $\rho=1$，称为**匹配**；$\Gamma_L=\pm1$ 对应全反射（开路与短路），此时 $\rho\to\infty$。

!!! abstract "定理 4.1（无损耗线上的驻波）"
    无损耗线上 $|\Gamma(d)|=|\Gamma_L|$ 处处相同，电压振幅在 $|V^+|(1+|\Gamma_L|)$ 与 $|V^+|(1-|\Gamma_L|)$ 之间起伏，相邻极大点（或极小点）相距 $\lambda/2$；驻波比与反射系数互相唯一确定

    $$\rho=\frac{V_{\max}}{V_{\min}}=\frac{1+|\Gamma_L|}{1-|\Gamma_L|},\qquad |\Gamma_L|=\frac{\rho-1}{\rho+1},$$

    被反射的功率占比为 $|\Gamma_L|^2$，射入负载的功率占比为 $1-|\Gamma_L|^2$。

??? note "证明"
    **要证**：振幅极值、极值间距、$\rho$ 与 $|\Gamma_L|$ 的互化，以及功率比。

    **已知**：(1) $V(z)=V^+e^{-\gamma z}\left[1+\Gamma_Le^{-2\gamma(\ell-z)}\right]$（定理 2.2 与定义 4.1）；(2) 无损耗时 $\gamma=j\beta$，$|e^{-j2\beta d}|=1$；(3) $|1+re^{j\varphi}|$ 当 $\varphi=0$ 取最大值 $1+r$、当 $\varphi=\pi$ 取最小值 $1-r$（$0\le r<1$）。

    **第一步**（振幅与位置）：把 (1) 改写为 $|V(d)|=|V^+||1+\Gamma_Le^{-2j\beta d}|$，令 $\Gamma_L=|\Gamma_L|e^{j\theta_L}$，则相位 $\varphi=\theta_L-2\beta d$ 随 $d$ 变化，由 (3) 得极值 $|V^+|(1\pm|\Gamma_L|)$，极大点在 $\theta_L-2\beta d=2n\pi$ 处；$\varphi$ 改变 $2\pi$ 对应 $d$ 改变 $\lambda/2$，故相邻极大点相距 $\lambda/2$，极小点与极大点错开 $\lambda/4$。

    **第二步**（驻波比）：两极值相除得 $\rho=(1+|\Gamma_L|)/(1-|\Gamma_L|)$，反解即得 $|\Gamma_L|=(\rho-1)/(\rho+1)$，二者单调对应。

    **第三步**（功率）：反射波的功率为 $|V^+|^2|\Gamma_L|^2/(2Z_0)$，入射波为 $|V^+|^2/(2Z_0)$，两者之比即 $|\Gamma_L|^2$。

    **结论**：失配的全部后果由 $|\Gamma_L|$ 一个数刻画；$\rho$ 只是它的另一种写法。$\square$

!!! abstract "定理 4.2（四分之一波长变换与半波长复现）"
    无损耗线上，长度 $d=\lambda/4$ 的线段满足 $Z_{\mathrm{in}}=Z_0^2/Z_L$，长度 $d=\lambda/2$ 的线段满足 $Z_{\mathrm{in}}=Z_L$。因此特性阻抗为 $Z_1=\sqrt{Z_0Z_L}$ 的 $\lambda/4$ 线段可在其中心频率上把 $Z_L$ 匹配到 $Z_0$。

??? note "证明"
    **要证**：两个特殊长度的输入阻抗，以及 $\lambda/4$ 变换器的构造。

    **已知**：(1) 无损耗线输入阻抗 $Z_{\mathrm{in}}=Z_0\frac{Z_L+jZ_0\tan\beta d}{Z_0+jZ_L\tan\beta d}$（定义 4.1）；(2) $\tan(\pi/2)$ 发散、$\tan\pi=0$；(3) $\beta=2\pi/\lambda$。

    **第一步**（两个特殊长度）：$\lambda/4$ 时 $\beta d=\frac{2\pi}{\lambda}\cdot\frac{\lambda}{4}=\frac{\pi}{2}$，把 (1) 的分子分母同除以 $\tan\beta d$ 后取极限，得 $Z_{\mathrm{in}}=Z_0\cdot\frac{jZ_0}{jZ_L}=\frac{Z_0^2}{Z_L}$；$\lambda/2$ 时 $\beta d=\pi$、$\tan\beta d=0$，故 $Z_{\mathrm{in}}=Z_L$——半波线段对阻抗「透明」。

    **第二步**（变换器）：把特性阻抗 $Z_1$ 的 $\lambda/4$ 线段接在 $Z_L$ 之前，从 $Z_0$ 线看进去为 $Z_1^2/Z_L$；令它等于 $Z_0$ 得 $Z_1=\sqrt{Z_0Z_L}$，此时 $\Gamma=0$。

    **结论**：$\lambda/4$ 线段是阻抗倒置器，$\lambda/2$ 线段是恒等器；前者只在中心频率上严格匹配，这是它带宽窄的根源。$\square$

## 5. 无畸变传输与无损耗线

脉冲由许多频率成分叠加而成。若各成分的衰减不同（$\alpha$ 依赖 $\omega$）或推进的快慢不同（$v_p$ 依赖 $\omega$），它们到达时的幅度与相位就不再保持原来的比例，波形被抹平、展宽——这叫色散。理想情形是所有成分等衰减、等时延，波形只被整体平移和等比缩小。这种情形能否严格达到？答案是一个漂亮的比例条件。

!!! abstract "定理 5.1（无畸变条件）"
    对一切频率，衰减常数与频率无关且相位常数正比于频率（等价地：$v_p$ 与频率无关），当且仅当

    $$\frac{R'}{L'}=\frac{G'}{C'}.$$

    此时 $\alpha=\sqrt{R'G'}=\frac{R'}{Z_0}=G'Z_0$、$\beta=\omega\sqrt{L'C'}$、$Z_0=\sqrt{L'/C'}$ 均为与频率无关的实常数。

??? note "证明"
    **要证**：充要条件，以及满足条件时四个参数的值。

    **已知**：(1) $\gamma^2=(R'+j\omega L')(G'+j\omega C')$；(2) $\gamma=\alpha+j\beta$，故 $\gamma^2=\alpha^2-\beta^2+2j\alpha\beta$；(3) 对正数 $x,y$ 有 $x+y\ge2\sqrt{xy}$，等号当且仅当 $x=y$；(4) $Z_0=\sqrt{Z'/Y'}$。

    **第一步**（比较系数并取等）：设 $\alpha$ 与 $\omega$ 无关、$\beta=k\omega$，则 $\gamma^2=\alpha^2-k^2\omega^2+2jk\alpha\omega$；与 (1) 的 $R'G'-\omega^2L'C'+j\omega(R'C'+L'G')$ 逐次比较，$\omega^2$ 项给 $k^2=L'C'$、常项给 $\alpha^2=R'G'$、$\omega$ 项给 $R'C'+L'G'=2\alpha k=2\sqrt{R'G'}\sqrt{L'C'}$——这恰是 (3) 的等号情形，故 $R'C'=L'G'$，即 $R'/L'=G'/C'$，必要性得证。

    **第二步**（充分性与阻抗）：设 $R'/L'=G'/C'=k$，则 $Z'=L'(k+j\omega)$、$Y'=C'(k+j\omega)$，$\gamma=\sqrt{L'C'}(k+j\omega)$，故 $\alpha=k\sqrt{L'C'}=\frac{R'}{Z_0}=\sqrt{R'G'}$、$\beta=\omega\sqrt{L'C'}$ 都与 $\omega$ 无关，且此时 $Z_0=\sqrt{Z'/Y'}=\sqrt{L'/C'}$ 是实常数。

    **结论**：无畸变要求 $R'/L'=G'/C'$；不满足时不同频率的衰减与相速不同，脉冲必然展宽。$\square$

实际电缆以导体损耗为主，$R'/L'$ 远大于 $G'/C'$，因此早期长距离电话线故意加大 $L'$（加感线圈）来满足条件，代价是 $v_p$ 下降、通带变窄。理想的无损耗线则自动满足条件，而且根本不衰减。

!!! abstract "定理 5.2（无损耗线的无失真传播）"
    若 $R'=G'=0$ 且端接匹配，则任意波形 $f$ 都以不变形状传播：

    $$v(z,t)=f\left(t-\frac{z}{v_p}\right),\qquad i(z,t)=\frac{1}{Z_0}f\left(t-\frac{z}{v_p}\right),\qquad v_p=\frac{1}{\sqrt{L'C'}}.$$

??? note "证明"
    **要证**：这对 $v$、$i$ 满足电报方程，且其比值正是 $Z_0$。

    **已知**：(1) $R'=G'=0$ 时的电报方程 $\partial_zv=-L'\partial_ti$、$\partial_zi=-C'\partial_tv$（定理 2.1）；(2) 链式法则 $\partial_zf(t-z/v_p)=-\frac1{v_p}f'$、$\partial_tf(t-z/v_p)=f'$，$f'$ 表示对自身变量的导数；(3) $v_p=1/\sqrt{L'C'}$、$Z_0=\sqrt{L'/C'}$（定理 3.1）。

    **第一步**（代入两式）：第一式左端 $=-\frac1{v_p}f'$、右端 $=-L'\cdot\frac1{Z_0}f'=-\sqrt{L'C'}f'$，由 (3) 相等；第二式左端 $=-\frac1{v_pZ_0}f'=-C'f'$（因 $\frac1{v_pZ_0}=\sqrt{L'C'}\sqrt{C'/L'}=C'$）、右端 $=-C'f'$，同样相等。

    **结论**：无损耗线既不衰减也不畸变，波形只被平移 $z/v_p$；色散来自参数与频率的依赖，而不是「线太长」本身。$\square$

## 6. 矩形脉冲的多次反射

数字信号是脉冲而不是正弦波。脉冲的前沿到达负载时，若负载不匹配就反射回来；反射波回到源端，若源端内阻也不等于 $Z_0$，又被反射回负载。于是在两端之间来回弹射的波在示波器上表现为阶梯、过冲与振铃。这一节用一个阶跃把整个过程算到底。

!!! abstract "定义 6.1（两端反射系数与单程时延）"
    设源端内阻 $R_S$、负载 $Z_L$、线长 $\ell$、相速 $v_p$，定义

    $$\Gamma_L=\frac{Z_L-Z_0}{Z_L+Z_0},\qquad \Gamma_S=\frac{R_S-Z_0}{R_S+Z_0},\qquad T=\frac{\ell}{v_p},$$

    以及源端开路时的初始入射波 $V^+=V_S\frac{Z_0}{R_S+Z_0}$。$T$ 为单程时延，波在两端间往返一次用 $2T$。$\Gamma_S=-1$ 对应理想电压源（内阻为零），$\Gamma_S=+1$ 对应理想电流源（内阻无穷）。

!!! abstract "定理 6.1（多次反射的稳态）"
    对幅值 $V_S$ 的阶跃输入，负载电压只在 $t=T,3T,5T,\dots$ 时刻跳变，第 $n$ 次的增量为

    $$\Delta V_n=V^+(1+\Gamma_L)(\Gamma_S\Gamma_L)^{n-1},$$

    各次增量之和收敛到直流分压

    $$V_L=\frac{V^+(1+\Gamma_L)}{1-\Gamma_S\Gamma_L}=\frac{V_SZ_L}{R_S+Z_L};$$

    特别地 $R_S=Z_0$ 或 $Z_L=Z_0$ 时只有第一项，波形没有多次反射。

??? note "证明"
    **要证**：增量的等比形式、级数和，以及两个特例。

    **已知**：(1) 反射系数与初始入射波的定义（定义 6.1）；(2) 几何级数 $\sum_{n\ge1}q^{n-1}=\frac1{1-q}$，要求 $|q|<1$；(3) $|\Gamma_S\Gamma_L|<1$，因为 $R_S,Z_L,Z_0>0$ 时 $|\Gamma|<1$。

    **第一步**（反弹图）：波每次到达负载，透射进负载并形成电压的那部分是 $1+\Gamma_L$ 倍；每次往返，波被源端与终端各反射一次，故幅值乘以 $\Gamma_S\Gamma_L$。初始波到达负载的贡献是 $\Delta V_1=V^+(1+\Gamma_L)$，此后每次减少同样的比例，得等比数列。

    **第二步**（求和并化简分母）：由 (3) 级数收敛，$V_L=\Delta V_1\frac{1}{1-\Gamma_S\Gamma_L}$；而 $1-\Gamma_S\Gamma_L=\frac{(R_S+Z_0)(Z_L+Z_0)-(R_S-Z_0)(Z_L-Z_0)}{(R_S+Z_0)(Z_L+Z_0)}=\frac{2Z_0(R_S+Z_L)}{(R_S+Z_0)(Z_L+Z_0)}$。

    **第三步**（代入）：把 $V^+=V_S\frac{Z_0}{R_S+Z_0}$、$1+\Gamma_L=\frac{2Z_L}{Z_L+Z_0}$ 与第三步一起代入，$V_L=V_S\frac{2Z_LZ_0}{(R_S+Z_0)(Z_L+Z_0)}\cdot\frac{(R_S+Z_0)(Z_L+Z_0)}{2Z_0(R_S+Z_L)}=\frac{V_SZ_L}{R_S+Z_L}$。

    **第四步**（特例）：$\Gamma_S=0$ 时级数只剩 $\Delta V_1$，其值由第四步即等于直流分压；$\Gamma_L=0$ 时 $Z_L=Z_0$，$V^+=V_S/2$、$1+\Gamma_L=1$，同样只剩一项且等于 $\frac{V_SZ_0}{R_S+Z_0}$。

    **结论**：多次反射只是把直流分压「分期付款」地给出，稳态只由三个电阻决定，与线的长度和波速无关。$\square$

脉冲宽度 $\tau$ 与往返时间 $2T$ 的关系决定它看起来像什么：$\tau\ll2T$ 时各次到达的脉冲彼此分开，能看到一串脉冲；$\tau\gg2T$ 时它们叠在一起，表现为前沿的过冲与随后的振铃；若源端匹配（$R_S=Z_0$），则无论负载如何失配都不会有第二次入射。

## 例题

!!! example "例 1.1（走线何时必须按传输线处理）"
    $50\ \Omega$ 同轴线，$v_p=2.0\times10^8\ \mathrm{m/s}$，长 $\ell=10\ \mathrm{cm}$，终端短路。求 $f=500\ \mathrm{MHz}$ 与 $f=50\ \mathrm{MHz}$ 时的输入阻抗，并判断能否用集总模型。

??? note "解答"
    **第一步**（波长与电气长度）：$\lambda=v_p/f$，500 MHz 时 $\lambda=0.40\ \mathrm{m}$、$\beta\ell=2\pi\ell/\lambda=\pi/2$；50 MHz 时 $\lambda=4.0\ \mathrm{m}$、$\beta\ell=0.157$。

    **第二步**（两种频率）：500 MHz 时 $\beta\ell=\pi/2$，由定理 4.2 短路段等效为开路、$Z_{\mathrm{in}}\to\infty$，而集总感抗给出 $j\omega L'\ell=j2\pi\times5\times10^8\times2.5\times10^{-7}\times0.1=j78.5\ \Omega$，与真实值毫无关系；50 MHz 时 $Z_{\mathrm{in}}=jZ_0\tan(0.157)=j7.9\ \Omega$，集总值 $j\omega L'\ell=j7.85\ \Omega$，两者只差约 $1\%$。

    **第三步**（判据）：低频时 $\theta=0.157$，定理 1.1 的修正项只有约 $1\%$，集总模型可用；高频时 $\theta=\pi/2$，展开根本不收敛，必须按分布参数处理。$\square$

!!! example "例 1.2（反射系数、驻波比与 λ/4 变换）"
    $50\ \Omega$ 无损耗线接 $100\ \Omega$ 负载。求 $\Gamma_L$、驻波比、沿线电压振幅的范围、距负载 $\lambda/4$ 处的输入阻抗；若要把它匹配到 $50\ \Omega$，$\lambda/4$ 变换器的特性阻抗应为多少？

??? note "解答"
    **第一步**（反射系数）：$\Gamma_L=\frac{100-50}{100+50}=\frac13$，$|\Gamma_L|=\frac13$。

    **第二步**（驻波）：$\rho=\frac{1+1/3}{1-1/3}=2$；由定理 4.1，振幅在 $\frac43|V^+|$ 与 $\frac23|V^+|$ 之间起伏，相邻极大点相距 $\lambda/2$。

    **第三步**（$\lambda/4$ 处）：$Z_{\mathrm{in}}=Z_0^2/Z_L=\frac{2500}{100}=25\ \Omega$——沿线看进去的阻抗可以比负载和 $Z_0$ 都低。

    **第四步**（变换器）：$Z_1=\sqrt{Z_0Z_L}=\sqrt{50\times100}=70.7\ \Omega$；校核 $Z_1^2/Z_L=\frac{5000}{100}=50\ \Omega=Z_0$，中心频率上反射为零。$\square$

!!! example "例 1.3（阶跃信号的多次反射）"
    源为 $1\ \mathrm{V}$ 阶跃、内阻 $25\ \Omega$，接 $50\ \Omega$ 无损耗线与 $200\ \Omega$ 负载，单程时延 $T=1\ \mathrm{ns}$。求初始入射波、两端反射系数、负载电压随时间的变化，并与稳态值比较。

??? note "解答"
    **第一步**（入射波）：$V^+=V_S\frac{Z_0}{R_S+Z_0}=1\times\frac{50}{75}=0.667\ \mathrm{V}$。

    **第二步**（反射系数）：$\Gamma_L=\frac{200-50}{250}=0.6$，$\Gamma_S=\frac{25-50}{75}=-\frac13$，故 $\Gamma_S\Gamma_L=-0.2$。

    **第三步**（首次到达）：$t=T$ 时 $v_L=V^+(1+\Gamma_L)=0.667\times1.6=1.067\ \mathrm{V}$。

    **第四步**（后续各次）：按定理 6.1，增量为公比 $-0.2$ 的等比数列 $1.067,\ -0.213,\ +0.043,\ -0.009,\dots$，故 $v_L$ 依次为 $1.067$、$0.853$、$0.896$、$0.887\ \mathrm{V}$。

    **第五步**（稳态与解读）：极限 $1.067/(1+0.2)=0.889\ \mathrm{V}$，与直流分压 $200/225=0.889\ \mathrm{V}$ 一致。波形先过冲到稳态值的 $1.2$ 倍，再以公比 $-0.2$ 衰减振荡——这正是失配线上的振铃。$\square$

## 习题

1. 一同轴线 $L'=250\ \mathrm{nH/m}$、$C'=100\ \mathrm{pF/m}$。求特性阻抗、相速、相对电容率（设 $\mu_r=1$）与 $100\ \mathrm{MHz}$ 时的波长。

2. $50\ \Omega$ 无损耗线终端开路，$v_p=2.0\times10^8\ \mathrm{m/s}$，$f=500\ \mathrm{MHz}$。分别求线长 $15\ \mathrm{cm}$ 与 $12.5\ \mathrm{cm}$ 时的输入阻抗。

3. 某电缆 $R'=2\ \Omega/\mathrm{m}$、$L'=250\ \mathrm{nH/m}$、$C'=100\ \mathrm{pF/m}$。求无畸变传输所需的 $G'$、此时 $100\ \mathrm{MHz}$ 下的衰减常数与特性阻抗，以及信号经 $100\ \mathrm{m}$ 后衰减的分贝数。

??? note "习题答案"
    **1.** $Z_0=\sqrt{L'/C'}=\sqrt{2.5\times10^{-7}/1.0\times10^{-10}}=50\ \Omega$；$v_p=1/\sqrt{L'C'}=1/\sqrt{2.5\times10^{-17}}=2.0\times10^8\ \mathrm{m/s}$；$\varepsilon_r=(c/v_p)^2=1.5^2=2.25$；$\lambda=v_p/f=2.0\ \mathrm{m}$。

    **2.** $\lambda=0.40\ \mathrm{m}$。开路线的输入阻抗为 $Z_{\mathrm{in}}=-jZ_0\cot\beta\ell$：$15\ \mathrm{cm}$ 时 $\ell/\lambda=0.375$、$\beta\ell=135^\circ$，$\cot=-1$，故 $Z_{\mathrm{in}}=j50\ \Omega$（感性）；$12.5\ \mathrm{cm}$ 时 $\beta\ell=112.5^\circ$，$\cot=-0.414$，故 $Z_{\mathrm{in}}=j20.7\ \Omega$（仍为感性，感抗随长度在 $\lambda/4$ 与 $\lambda/2$ 之间由无穷降为零）。

    **3.** 无畸变条件要求 $G'=R'C'/L'=2\times1.0\times10^{-10}/2.5\times10^{-7}=8\times10^{-4}\ \mathrm{S/m}$；此时 $\alpha=\sqrt{R'G'}=\sqrt{1.6\times10^{-3}}=0.04\ \mathrm{Np/m}$，$Z_0=\sqrt{L'/C'}=50\ \Omega$。$100\ \mathrm{m}$ 后 $\alpha\ell=4\ \mathrm{Np}$，折合 $8.686\times4=34.7\ \mathrm{dB}$，幅度只剩 $e^{-4}=1.8\%$。

## 相关页面

- [二端口网络](two-port.md)：ABCD 参数与一段均匀线的矩阵描述。

- [频率响应与谐振](frequency-resonance.md)：复阻抗、Q 值与通频带。

- [麦克斯韦方程组与电磁波](../electromagnetism/maxwell-waves.md)：$v_p=1/\sqrt{\mu\varepsilon}$ 的场论来源。

- [波导与谐振腔](../electromagnetism/waveguides.md)：横向尺寸与波长可比时，传输线模型让位于场解。

