# 电磁感应与暂态过程

前几页把电场与磁场当作稳恒场处理；静止导体中为什么也会出现电动势（electromotive force）$\mathcal E$？穿过回路的磁通量（magnetic flux）随时间变化或导体运动提供非静电力，本页先用磁通量与磁链给出法拉第电磁感应定律（Faraday's law of electromagnetic induction）与楞次定律（Lenz's law），再分动生与感生两种来源，随后讨论涡电流、互感与自感，最后在似稳条件下建立 RL 与 RLC 电路的暂态方程。

!!! tip "前置与后续"
    - 前置：[静电场：库仑定律、高斯定理与电势](electrostatics.md)（电动势、电势与静电场环路定理）；[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)（磁通量、安培环路定理与磁场能量）。
    - 后续：[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)（涡旋电场与位移电流）；[狭义相对论电动力学](relativistic-ed.md)（电磁场的严格参考系变换）。

## 1. 法拉第电磁感应定律与楞次定律

**动机.** 磁铁插入线圈、线圈进出磁场或相邻线圈电流通断，都会在回路中出现瞬时电流；共同点是穿过回路的磁通量随时间变化。要写出带负号的定律，必须先用右手螺旋关系约定回路与曲面的正方向。

!!! abstract "定义 1.1（磁通量与磁链）"
    取回路 $L$ 的正方向，并按右手螺旋关系规定它所围曲面 $S$ 的法向；穿过 $S$ 的磁通量为 $\Phi=\int_S\boldsymbol B\cdot\mathrm{d}\boldsymbol S$，单位是韦伯（$\mathrm{Wb}=\mathrm{T\cdot m^2}$）。对 $N$ 匝线圈，把各匝磁通相加得磁链（flux linkage）$\Psi=\sum_{i=1}^{N}\Phi_i$；各匝磁通相同时 $\Psi=N\Phi$。

!!! abstract "定理 1.1（法拉第电磁感应定律）"
    穿过回路的磁通量随时间变化时，回路中出现感应电动势：

    $$\mathcal E=-\frac{\mathrm{d}\Phi}{\mathrm{d}t}\quad(\text{单匝}),\qquad \mathcal E=-\frac{\mathrm{d}\Psi}{\mathrm{d}t}\quad(N\text{ 匝}).$$

    负号与定义 1.1 规定的正方向绑定：$\mathcal E>0$ 时电动势沿所选回路正方向，$\mathcal E<0$ 时沿反方向。电动势只由磁通量的变化率决定，与磁通量原本的大小无关；回路不闭合时没有电流，电动势仍存在。

??? note "推导"
    **要证**：对面积为 $S$、法向与匀强磁场 $\boldsymbol B$ 成角 $\theta$ 的平面线圈，$\mathcal E=-S\cos\theta\,\dot B-B\cos\theta\,\dot S+BS\sin\theta\,\dot\theta$。

    **已知**：(1) 定义 1.1 的 $\Phi=BS\cos\theta$；(2) 定理 1.1 的 $\mathcal E=-\mathrm{d}\Phi/\mathrm{d}t$。

    **第一步**（求导）：$\dot\Phi=\dot B\,S\cos\theta+B\,\dot S\cos\theta-BS\sin\theta\,\dot\theta$。

    **第二步**（辨认来源）：第一项来自 $\dot B$，后两项来自面积与转角的变化。

    **结论**：只要 $\dot B$、$\dot S$、$\dot\theta$ 不全为零，回路中就有电动势；线圈完全进入匀强磁场后 $\dot S=\dot\theta=0$，故 $\mathcal E=0$。$\square$

!!! abstract "定理 1.2（楞次定律）"
    感应电流产生的磁通量总是阻碍原磁通量的变化：磁通量增加时感应电流的磁场与原磁场反向，减少时同向。等价地，导体在磁场中运动而出现感应电流时，感应电流所受的安培力阻碍导体的运动。

??? note "证明"
    **要证**：感应电流的效果总是阻碍产生它的磁通量变化。

    **已知**：(1) 能量守恒；(2) 定义 1.1 的正方向与定理 1.1 的 $\mathcal E=-\mathrm{d}\Phi/\mathrm{d}t$。

    **第一步**（反设）：若感应电流助长原磁通量变化，则无需外界做功即可维持电流、受电磁力并放出焦耳热，违反能量守恒。

    **第二步**（定方向）：$\dot\Phi>0$ 时 $\mathcal E<0$，感应电流沿回路负方向，其磁场沿负法向，与原磁场反向；$\dot\Phi<0$ 时同向。

    **结论**：感应电流总是阻碍磁通量变化，外界克服阻碍做的功转化为焦耳热。$\square$

线圈在匀强磁场中绕垂直于磁场的轴以角速度 $\omega$ 匀速转动时，$\Phi=NBS\cos\omega t$、$\mathcal E=NBS\omega\sin\omega t$，这是交流发电机的原型。

## 2. 动生与感生电动势

磁场不随时间变化时静止导体中没有感应电动势；但导体在磁场中运动时，导体内的电荷随导体一起运动而受到洛伦兹力。以下分别给出动生电动势与感生电动势，再说明二者只在参考系分解上不同。

!!! abstract "定理 2.1（动生电动势）"
    以速度 $\boldsymbol v$ 运动的导体回路 $C$ 在稳恒磁场中产生的电动势为 $\mathcal E=\oint_C(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l$，其中 $\mathrm{d}\boldsymbol l$ 是回路 $C$ 的线元。对从 $a$ 到 $b$ 的一段导体，$\mathcal E=\int_a^b(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l$；长为 $l$ 的直棒在匀强磁场中平动且 $\boldsymbol v$、$\boldsymbol B$、棒三者两两垂直时 $|\mathcal E|=Blv$，端点中正电荷受 $\boldsymbol v\times\boldsymbol B$ 推动的一端电势较高。非静电力是单位电荷所受的洛伦兹力 $\boldsymbol v\times\boldsymbol B$。

??? note "证明"
    **要证**：$\mathcal E=\oint_C(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l$。

    **已知**：(1) 磁场无源性 $\oint\boldsymbol B\cdot\mathrm{d}\boldsymbol S=0$；(2) 定理 1.1；(3) 回路在 $\Delta t$ 内整体平移 $\boldsymbol v\Delta t$。

    **第一步**（扫出闭合面）：把 $t$ 时刻回路 $C$ 张成的曲面 $S$ 平移到 $S'$，用母线 $\boldsymbol v\Delta t$ 连接两条边界组成侧面，三者构成闭合曲面，总磁通量为零。

    **第二步**（侧面磁通）：侧面上由 $\mathrm{d}\boldsymbol l$ 与 $\boldsymbol v\Delta t$ 张成的面元为 $\mathrm{d}\boldsymbol l\times\boldsymbol v\Delta t$，故 $\Phi_{\text{侧}}=\int\boldsymbol B\cdot(\mathrm{d}\boldsymbol l\times\boldsymbol v\Delta t)=\Delta t\oint_C(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l$。

    **第三步**（接回法拉第定律）：$\Phi'-\Phi+\Phi_{\text{侧}}=0$，故 $\mathcal E=-\Delta\Phi/\Delta t=\Phi_{\text{侧}}/\Delta t$。

    **结论**：动生电动势等于 $\boldsymbol v\times\boldsymbol B$ 沿回路的环流；非静电力来自洛伦兹力。$\square$

这个非静电力只是洛伦兹力的一个分力：导体中有电流时，电荷还有相对导体的漂移速度，另一分力阻碍导体运动。总洛伦兹力不做功，维持感应电流的能量来自外界推动导体做的机械功。

长为 $l$ 的导体棒绕一端以角速度 $\omega$ 匀速转动、转轴平行于匀强磁场 $\boldsymbol B$ 时，$\mathcal E=\int_0^lB\omega r\,\mathrm{d}r=\frac12B\omega l^2$；若角速度矢量 $\boldsymbol\omega$ 与 $\boldsymbol B$ 平行，外端电势高于中心，实心圆盘同理。

!!! abstract "定义 2.1（感生电动势与涡旋电场）"
    固定回路中由磁场随时间变化产生的电动势称为感生电动势：$\mathcal E=-\mathrm{d}\Phi/\mathrm{d}t=-\int_S\frac{\partial\boldsymbol B}{\partial t}\cdot\mathrm{d}\boldsymbol S$，其中 $S$ 以回路 $L$ 为边界、法向按右手螺旋关系选取。激发它的电场 $\boldsymbol E_{\text{旋}}$ 称为涡旋电场（vortex electric field）：它的电力线闭合，不是有势场，$\oint_L\boldsymbol E_{\text{旋}}\cdot\mathrm{d}\boldsymbol l\neq0$。有电荷时总电场为 $\boldsymbol E=\boldsymbol E_{\text{静}}+\boldsymbol E_{\text{旋}}$。

!!! abstract "定理 2.2（涡旋电场与变化磁场）"
    对任意闭合回路 $L$ 及以它为边界的曲面 $S$，取正方向使法向与回路成右手螺旋关系，则

    $$\oint_L\boldsymbol E_{\text{旋}}\cdot\mathrm{d}\boldsymbol l=-\int_S\frac{\partial\boldsymbol B}{\partial t}\cdot\mathrm{d}\boldsymbol S,\qquad \nabla\times\boldsymbol E_{\text{旋}}=-\frac{\partial\boldsymbol B}{\partial t}.$$

    涡旋电场是否存在与导体无关；变化磁场在每一点都激发局部的涡旋电场。

??? note "推导"
    **要证**：$\oint_L\boldsymbol E_{\text{旋}}\cdot\mathrm{d}\boldsymbol l=-\int_S\frac{\partial\boldsymbol B}{\partial t}\cdot\mathrm{d}\boldsymbol S$ 与 $\nabla\times\boldsymbol E_{\text{旋}}=-\frac{\partial\boldsymbol B}{\partial t}$。

    **已知**：定理 1.1、定义 2.1、Stokes 定理；回路固定，曲面不随时间变化。

    **第一步**（对磁通量求导）：$\mathcal E=-\frac{\mathrm{d}}{\mathrm{d}t}\int_S\boldsymbol B\cdot\mathrm{d}\boldsymbol S=-\int_S\frac{\partial\boldsymbol B}{\partial t}\cdot\mathrm{d}\boldsymbol S$。

    **第二步**（化为环流）：感生电动势等于涡旋电场的环流 $\oint_L\boldsymbol E_{\text{旋}}\cdot\mathrm{d}\boldsymbol l$，得积分形式；由 Stokes 定理把环流写成 $\int_S(\nabla\times\boldsymbol E_{\text{旋}})\cdot\mathrm{d}\boldsymbol S$，对任意曲面成立即得微分形式。

    **结论**：两式成立，涡旋电场不是有势场。$\square$

!!! abstract "推论 2.1（轴对称变化磁场的涡旋电场）"
    半径 $R$ 的无限长圆柱区域内磁场均匀且以恒定速率 $k=\dot B$ 变化时，半径 $r$ 处

    $$E_{\text{旋}}(r)=\begin{cases}\dfrac{rk}{2},&r<R,\\[4pt]\dfrac{R^2k}{2r},&r>R.\end{cases}$$

    方向由楞次定律确定：若 $\boldsymbol B$ 沿 $+z$ 且增强，迎着 $\boldsymbol B$ 看涡旋电场顺时针；半径 $r$ 的圆周上电动势大小为 $\pi r^2k$（$r<R$）或 $\pi R^2k$（$r>R$）。

??? note "推导"
    **要证**：$r<R$ 时 $E_{\text{旋}}=rk/2$，$r>R$ 时 $E_{\text{旋}}=R^2k/(2r)$。

    **已知**：定理 2.2；轴对称性使 $\boldsymbol E_{\text{旋}}$ 沿圆周切向、大小只依赖 $r$；$r<R$ 内磁通量为 $\pi r^2B$，$r>R$ 时回路包围 $\pi R^2B$，且 $\dot B=k$。

    **第一步**（取半径 $r$ 的圆）：$\oint\boldsymbol E_{\text{旋}}\cdot\mathrm{d}\boldsymbol l=2\pi rE_{\text{旋}}$。

    **第二步**（分别代入磁通量）：$r<R$ 时 $2\pi rE_{\text{旋}}=\pi r^2k$，得 $E_{\text{旋}}=rk/2$；$r>R$ 时 $2\pi rE_{\text{旋}}=\pi R^2k$，得 $E_{\text{旋}}=R^2k/(2r)$。

    **结论**：内部线性增长、外部按 $1/r$ 衰减，$r=R$ 处连续。$\square$

低速 $v\ll c$（$c\approx2.998\times10^8\,\mathrm{m/s}$）下，以速度 $\boldsymbol v$ 运动的参考系中电场与磁场近似为 $\boldsymbol E'=\boldsymbol E+\boldsymbol v\times\boldsymbol B$、$\boldsymbol B'=\boldsymbol B-\frac1{c^2}\boldsymbol v\times\boldsymbol E$。因此同一相对运动，固定在磁铁上的观察者归因于动生，固定在线圈上的观察者归因于感生；一般情形两者同时存在：

$$\mathcal E=-\int_S\frac{\partial\boldsymbol B}{\partial t}\cdot\mathrm{d}\boldsymbol S+\oint_L(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l.$$

动生与感生的划分依赖参考系，但感应电动势是客观事实；严格的场变换见[狭义相对论电动力学](relativistic-ed.md)。

## 3. 涡电流与趋肤效应

大块导体处在变化磁场中时，涡旋电场会驱动内部闭合电流；交变电流通过导线时，同样的感应过程使电流向表面集中。

!!! abstract "定义 3.1（涡电流）"
    大块导体在变化磁场中或相对磁场运动时，内部由涡旋电场驱动的闭合感应电流称为涡电流（eddy current）。涡电流产生焦耳热并受安培力作用，表现为电磁阻尼；选用高电阻率材料（如硅钢）并把铁芯做成相互绝缘的薄片可切断大电流回路、减小涡流损耗。感应加热与电磁阻尼是涡电流的应用。

!!! abstract "性质 3.1（趋肤效应）"
    交变电流通过导体时，电流密度从表面向内部按 $j(d)=j_0\mathrm{e}^{-d/\delta}$ 衰减，其中 $d$ 是离表面的深度、$j_0$ 是表面处的电流密度，

    $$\delta=\sqrt{\frac{2}{\omega\mu_0\mu_r\sigma}}$$

    称为趋肤深度（skin depth），$\mu_0=4\pi\times10^{-7}\,\mathrm{H/m}$ 为真空磁导率、$\mu_r$ 为相对磁导率、$\sigma$ 为电导率。频率越高、磁导率与电导率越大，$\delta$ 越小，电流越集中在表面、有效截面减小而电阻增大。对铜（$\sigma=5.9\times10^7\,\mathrm{S/m}$、$\mu_r=1$），$1\,\mathrm{kHz}$ 时 $\delta\approx0.21\,\mathrm{cm}$，$100\,\mathrm{kHz}$ 时 $\delta\approx0.021\,\mathrm{cm}$；高频电缆用细丝多股结构，高频淬火利用表面集中加热。

## 4. 互感与自感

线圈中的电流变化不仅在自己回路中产生电动势，也会通过磁场在邻近线圈中产生电动势。把磁链与电流的比例系数提炼出来，就得到互感与自感；它们只由几何形状、相对位置和介质决定，是集中参数电路中的 $M$ 与 $L$。

!!! abstract "定义 4.1（互感系数）"
    线圈 1 中电流 $I_1$ 在线圈 2 中产生的磁链为 $\Psi_{21}=M_{21}I_1$，线圈 2 中电流 $I_2$ 在线圈 1 中产生的磁链为 $\Psi_{12}=M_{12}I_2$。$I_1$ 变化时线圈 2 中的互感电动势为 $\mathcal E_2=-M\mathrm{d}I_1/\mathrm{d}t$。互感系数（mutual inductance）$M$ 的单位是亨利（$\mathrm{H}=\mathrm{Wb/A}=\mathrm{V\cdot s/A}$），正负取决于两线圈电流正方向的选取。

!!! abstract "定理 4.1（互感的对称性）"
    对两个细导线回路，在真空中

    $$M_{12}=M_{21}=\frac{\mu_0}{4\pi}\oint_{L_1}\oint_{L_2}\frac{\mathrm{d}\boldsymbol l_1\cdot\mathrm{d}\boldsymbol l_2}{r},$$

    其中 $\mathrm{d}\boldsymbol l_1,\mathrm{d}\boldsymbol l_2$ 是两回路的线元、$r$ 是两线元之间的距离。因此互感只有一个独立系数。

??? note "证明"
    **要证**：$M_{12}=M_{21}$。

    **已知**：(1) 定义 4.1；(2) 线电流的磁矢势 $\boldsymbol A_1(\boldsymbol r_2)=\frac{\mu_0I_1}{4\pi}\oint_{L_1}\frac{\mathrm{d}\boldsymbol l_1}{r}$，$r=|\boldsymbol r_2-\boldsymbol r_1|$；(3) 由 $\boldsymbol B_1=\nabla\times\boldsymbol A_1$ 与 Stokes 定理，$\Psi_{21}=\oint_{L_2}\boldsymbol A_1\cdot\mathrm{d}\boldsymbol l_2$。

    **第一步**（写成双重积分）：$\Psi_{21}=\frac{\mu_0I_1}{4\pi}\oint_{L_2}\oint_{L_1}\frac{\mathrm{d}\boldsymbol l_1\cdot\mathrm{d}\boldsymbol l_2}{r}$。

    **第二步**（交换标记）：$\Psi_{12}=\frac{\mu_0I_2}{4\pi}\oint_{L_1}\oint_{L_2}\frac{\mathrm{d}\boldsymbol l_2\cdot\mathrm{d}\boldsymbol l_1}{r}$；点积对称且积分次序可交换，故两个双重积分相等。

    **结论**：$M_{12}=M_{21}$，互感只有一个独立系数。$\square$

!!! abstract "定义 4.2（自感系数）"
    线圈自身电流 $I$ 所激发的磁场穿过自身的磁链为 $\Psi=LI$，自感电动势为 $\mathcal E_L=-L\mathrm{d}I/\mathrm{d}t$。自感系数（self-inductance）$L$ 恒为正，单位同为亨利；理想长螺线管的自感为 $L=\mu_0n^2V$，其中 $n$ 为单位长度匝数、$V$ 为体积。粗导线或各匝磁通不相等时，按实际交链的磁通 $\Psi=\sum_{i=1}^{N}\Phi_i$ 计算，只与部分电流交链的磁通还要乘交链比例 $I'/I$。

!!! abstract "性质 4.1（耦合系数）"
    一般情形 $M=k\sqrt{L_1L_2}$（$0\le k\le1$），$k$ 为耦合系数。$k=0$ 表示无磁交链，$k=1$ 表示无漏磁的理想耦合，此时 $M=\sqrt{L_1L_2}$；漏磁使 $k<1$，故 $M\le\sqrt{L_1L_2}$。

!!! abstract "定理 4.2（耦合电感的串并联）"
    两个线圈串联、电流从同名端流入使磁场加强时，总电感为 $L=L_1+L_2+2M$；磁通相互抵消时 $L=L_1+L_2-2M$，两者之差给出 $M=(L_{\text{顺}}-L_{\text{反}})/4$。同名端并联与异名端并联分别为

    $$L_{\text{同}}=\frac{L_1L_2-M^2}{L_1+L_2-2M},\qquad L_{\text{异}}=\frac{L_1L_2-M^2}{L_1+L_2+2M}.$$

    若两线圈无耦合（$M=0$），串联为 $L_1+L_2$，并联为 $L_1L_2/(L_1+L_2)$。使用耦合公式前须按同名端判断互感项的正负。

??? note "推导"
    **要证**：串联与并联总电感的上述公式。

    **已知**：定义 4.1、定义 4.2；两线圈的磁链为 $\Psi_1=L_1I\pm MI$、$\Psi_2=L_2I\pm MI$。

    **第一步**（串联）：两线圈电流相同，总磁链相加，顺接取 $+M$、反接取 $-M$，除以 $I$ 得 $L=L_1+L_2\pm2M$。

    **第二步**（并联）：两线圈端电压相同而总电流相加，由 $\mathcal E=-L_1\dot I_1\pm M\dot I_2=-L_2\dot I_2\pm M\dot I_1$ 与 $\dot I=\dot I_1+\dot I_2$ 联立消去电流即得两式。

    **结论**：串并联公式成立，互感项的符号由同名端决定。$\square$

耦合电感在正弦稳态下的相量处理见[正弦稳态与相量法](../../electronics/circuits/ac-phasors.md)，变压器与交流稳态见[交流电路与电力输送](ac-circuits-power.md)。

## 5. 似稳电路与暂态过程

只要频率不太高、电路尺寸远小于电磁波波长，每一时刻的电磁场都近似等于同一时刻电流分布产生的稳恒场。这个似稳近似允许继续使用基尔霍夫定律与元件概念，把电磁感应写成一阶、二阶微分方程；求解需要[一阶方程](../../math/ode/ode-first-order.md)与[高阶线性方程](../../math/ode/ode-higher-order.md)。

!!! abstract "定义 5.1（似稳条件与似稳电路）"
    设电磁扰动在电路两点间传播所需的时间差为 $\Delta t$，电流变化周期为 $T$。若 $\Delta t\ll T$，则任一时刻的场源与场分布近似为稳恒情形，这样的电流称为似稳电流，对应的电路称为似稳电路（集中参数电路）。在似稳条件下，无分支导线上各截面的电流相等，基尔霍夫定律对瞬时值仍然成立；只要导线细、变化慢，趋肤效应也可忽略。频率升高、电路尺寸可与波长相比时，必须改用[分布参数电路与传输线](../../electronics/circuits/distributed.md)或完整的场方程。

!!! abstract "定理 5.1（RL 电路的暂态）"
    电阻 $R$ 与电感 $L$ 串联，$t=0$ 时接到恒定电动势 $\mathcal E$ 上，初电流为零，则

    $$I(t)=\frac{\mathcal E}{R}\left(1-\mathrm{e}^{-t/\tau}\right),\qquad \tau=\frac{L}{R}.$$

    时间常数（time constant）$\tau$ 是电流上升到最终值 $I_0=\mathcal E/R$ 的 $(1-\mathrm{e}^{-1})\approx63\%$ 所需时间；此后撤去电源并用电阻闭合，电流按 $I=I_0\mathrm{e}^{-t/\tau}$ 衰减，$t=\tau$ 时降为 $I_0/\mathrm{e}\approx37\%$。电感电流不能跃变。

??? note "推导"
    **要证**：$I(t)=\frac{\mathcal E}{R}(1-\mathrm{e}^{-t/\tau})$，$\tau=L/R$。

    **已知**：回路电压方程 $\mathcal E=RI+L\frac{\mathrm{d}I}{\mathrm{d}t}$；初始条件 $I(0)=0$。

    **第一步**（分离变量）：令 $I_0=\mathcal E/R$，方程化为 $\frac{\mathrm{d}I}{I_0-I}=\frac{R}{L}\mathrm{d}t$，积分得 $I=I_0-A\mathrm{e}^{-Rt/L}$。

    **第二步**（代入初值）：$I(0)=0$ 给出 $A=I_0$；令 $\tau=L/R$ 即得。

    **结论**：$I(t)=\frac{\mathcal E}{R}(1-\mathrm{e}^{-t/\tau})$，$t\to\infty$ 时 $I\to\mathcal E/R$。$\square$

!!! abstract "定理 5.2（RLC 串联电路的三种阻尼）"
    电容 $C$ 初始不带电、电感电流为零，$t=0$ 时接入直流电动势 $\mathcal E$，电荷 $q$ 满足

    $$L\frac{\mathrm{d}^2q}{\mathrm{d}t^2}+R\frac{\mathrm{d}q}{\mathrm{d}t}+\frac{q}{C}=\mathcal E.$$

    令 $\beta=R/(2L)$、$\omega_0=1/\sqrt{LC}$、$q_0=C\mathcal E$，齐次方程的特征根 $\lambda=-\beta\pm\sqrt{\beta^2-\omega_0^2}$。$\beta<\omega_0$ 为欠阻尼，$q$ 以角频率 $\omega=\sqrt{\omega_0^2-\beta^2}$ 绕 $q_0$ 振荡并按 $\mathrm{e}^{-\beta t}$ 衰减；$\beta>\omega_0$ 为过阻尼、$\beta=\omega_0$ 为临界阻尼，两者 $q$ 单调趋于 $q_0$。

??? note "推导"
    **要证**：特征根与三种阻尼分类。

    **已知**：回路方程 $L\ddot q+R\dot q+q/C=\mathcal E$；初始条件 $q(0)=0$、$\dot q(0)=0$。

    **第一步**（齐次方程）：特解为 $q_0=C\mathcal E$，齐次方程的特征方程为 $L\lambda^2+R\lambda+1/C=0$，解得 $\lambda=-\beta\pm\sqrt{\beta^2-\omega_0^2}$。

    **第二步**（分类）：判别式 $\beta^2-\omega_0^2$ 的正负分别给出两个不等负实根、重根与共轭复根，对应过阻尼、临界阻尼与欠阻尼。

    **结论**：三种阻尼由 $\beta$ 与 $\omega_0$ 的大小决定。$\square$

欠阻尼时完整的电荷解为 $q=q_0-q_0\mathrm{e}^{-\beta t}\left(\cos\omega t+\frac{\beta}{\omega}\sin\omega t\right)$；令 $R=0$ 得无阻尼 LC 振荡 $q=q_0(1-\cos\omega_0t)$，能量在电容与电感之间周期交换。RC 一阶响应、换路定则与三要素法见[一阶与二阶电路的暂态分析](../../electronics/circuits/transient-analysis.md)，此处不再重复。

## 例题

!!! example "例 1.1（冲击电流计测磁感应强度）"
    把 $N=2000$ 匝、直径 $d=2.5\,\mathrm{cm}$ 的小线圈放在螺线管内部，并与 $R=1.0\,\mathrm{k\Omega}$ 的冲击电流计串联。用换向开关使螺线管电流反向，测得通过电流计的电荷量 $\Delta q=2.5\times10^{-7}\,\mathrm{C}$。设小线圈的磁通均匀且反向前后大小相同，求待测处的磁感应强度。

??? note "解答"
    **第一步**（磁链变化）：小线圈面积 $S=\pi(d/2)^2$，磁链 $\Psi=NBS$；电流反向时 $B$ 由 $+B$ 变为 $-B$，磁链变化量的大小为 $2NBS$。

    **第二步**（电荷量与磁通变化）：$i=\mathcal E/R=-\frac1R\frac{\mathrm{d}\Psi}{\mathrm{d}t}$，故 $\mathrm{d}q=i\,\mathrm{d}t=-\mathrm{d}\Psi/R$；对整个过程积分并取大小得 $\Delta q=2NBS/R$。

    **第三步**（代入数据）：$S=\pi(1.25\times10^{-2}\,\mathrm{m})^2\approx4.91\times10^{-4}\,\mathrm{m^2}$，$B=\frac{R\Delta q}{2NS}\approx\frac{1.0\times10^3\times2.5\times10^{-7}}{2\times2000\times4.91\times10^{-4}}\approx1.3\times10^{-4}\,\mathrm{T}$。

    **结论**：待测处 $B\approx1.3\times10^{-4}\,\mathrm{T}$。测量只依赖电荷量而不依赖电流波形。$\square$

## 习题

1. 长螺线管截面积 $S=4.0\,\mathrm{cm^2}$、长 $l=0.50\,\mathrm{m}$，上面重叠绕有 $N_1=500$ 匝与 $N_2=1000$ 匝两组线圈。求两组线圈的自感 $L_1,L_2$ 与互感 $M$；若 $N_1$ 组通以 $I=2.0\,\mathrm{A}$，求 $N_2$ 组中的磁链与耦合系数 $k$。

2. 串联 RLC 电路中 $L=10\,\mathrm{mH}$、$C=1.0\,\mathrm{\mu F}$、$R=20\,\Omega$，$t=0$ 时接入直流电动势 $\mathcal E$，电容初始不带电。(1) 判断阻尼类型；(2) 求振荡角频率 $\omega$ 与衰减时间常数 $1/\beta$；(3) 求使电路处于临界阻尼的电阻值。

??? note "习题答案"
    **1.** $n_1=N_1/l=1000\,\mathrm{m^{-1}}$、$n_2=2000\,\mathrm{m^{-1}}$，$V=Sl=4.0\times10^{-4}\times0.50=2.0\times10^{-4}\,\mathrm{m^3}$。$L_1=\mu_0n_1^2V\approx2.51\times10^{-4}\,\mathrm{H}$，$L_2=\mu_0n_2^2V\approx1.01\times10^{-3}\,\mathrm{H}$。两组完全重叠，视为理想耦合，$M=\mu_0n_1n_2V\approx5.03\times10^{-4}\,\mathrm{H}$；$\Psi_{21}=MI\approx1.01\times10^{-3}\,\mathrm{Wb}$，$k=M/\sqrt{L_1L_2}=1$。

    **2.** (1) $\omega_0=1/\sqrt{LC}=1.0\times10^4\,\mathrm{s^{-1}}$，$\beta=R/(2L)=1.0\times10^3\,\mathrm{s^{-1}}$，$\beta<\omega_0$，欠阻尼。(2) $\omega=\sqrt{\omega_0^2-\beta^2}\approx9.95\times10^3\,\mathrm{s^{-1}}$，衰减时间 $1/\beta\approx1.0\times10^{-3}\,\mathrm{s}$。(3) 临界阻尼要求 $\beta=\omega_0$，故 $R=2L\omega_0=2\sqrt{L/C}=200\,\Omega$。

## 相关页面

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：磁通量、互感与自感、磁场能量。
- [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)：涡旋电场、位移电流与完整时变场方程。
- [一阶与二阶电路的暂态分析](../../electronics/circuits/transient-analysis.md)：换路定则、三要素法与 RLC 二阶响应。
