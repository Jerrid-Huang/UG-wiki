# 电磁感应与暂态过程

前几页把电场与磁场当作稳恒场处理，场由同一时刻的电荷与电流决定，环路中的电场环流为零。一旦磁通量随时间变化，静止导体中也会出现电动势，其非静电力来自变化磁场激发的涡旋电场；导体运动时，洛伦兹力同样充当非静电力。本页先分清这两种电动势的来源与方向，再用磁链建立互感、自感和耦合电感的计算，最后在似稳条件下把它们落成 RL 与 RLC 电路的暂态方程。

!!! tip "前置与后续"
    前置：电动势、电势与环路定理见[静电场](electrostatics.md)；磁通量、安培环路定理与磁场能量见[稳恒电流与磁场](magnetostatics.md)；求解暂态微分方程需要[一阶方程](../../math/ode/ode-first-order.md)与[二阶方程](../../math/ode/ode-higher-order.md)。
    后续：涡旋电场与位移电流合起来给出完整的场方程，见[麦克斯韦方程组与电磁波](maxwell-waves.md)；集中参数电路的暂态与稳态分别见[一阶与二阶暂态分析](../circuits/transient-analysis.md)和[正弦稳态与相量法](../circuits/ac-phasors.md)。场的严格参考系变换见[相对论电动力学](relativistic-ed.md)。

## 1. 法拉第电磁感应定律与楞次定律

**动机.** 实验上，磁铁插入线圈、线圈从磁场中进出、相邻线圈中电流通断，都会在线圈中产生瞬时电流。共同点是穿过回路的磁通随时间变化。要把它写成本构的定律，必须先把“选哪个方向为正”说明白，否则负号没有意义。

!!! abstract "定义 1.1（磁通量与磁链）"
    取回路 $L$ 的正方向，并按右手螺旋关系规定它所围曲面 $S$ 的法向；穿过该曲面的磁通量为 $\Phi=\int_S\boldsymbol B\cdot\mathrm{d}\boldsymbol S$。对 $N$ 匝线圈，把各匝磁通相加得磁链 $\Psi=\sum_{i=1}^{N}\Phi_i$；若各匝磁通相同，则 $\Psi=N\Phi$。磁通量的单位是韦伯，$\mathrm{Wb}=\mathrm{T\cdot m^2}$。

!!! abstract "定理 1.1（法拉第电磁感应定律）"
    穿过回路的磁通量或磁链随时间变化时，回路中出现感应电动势：

    $$\mathcal E=-\frac{\mathrm{d}\Phi}{\mathrm{d}t}\quad(\text{单匝}),\qquad \mathcal E=-\frac{\mathrm{d}\Psi}{\mathrm{d}t}\quad(N\text{ 匝}).$$

    若各匝磁通同为 $\Phi$，则 $\Psi=N\Phi$，$\mathcal E=-N\,\mathrm{d}\Phi/\mathrm{d}t$。负号与正方向的规定绑定：若 $\mathcal E>0$，感应电动势沿所选回路正方向；若 $\mathcal E<0$，则沿反方向。电动势只由磁通量的变化率决定，与磁通量原本有多大无关；即使回路不闭合、没有感应电流，电动势仍然存在。

??? note "推导"
    **要证**：对面积为 $S$、法向与匀强磁场 $\boldsymbol B$ 成角 $\theta$ 的平面线圈，$\mathcal E=-S\cos\theta\,\dot B-B\cos\theta\,\dot S+BS\sin\theta\,\dot\theta$。

    **已知**：(1) $\Phi=BS\cos\theta$；(2) 定理 1.1 的 $\mathcal E=-\mathrm{d}\Phi/\mathrm{d}t$。

    **第一步**（求导）：$\dot\Phi=\dot B\,S\cos\theta+B\,\dot S\cos\theta-BS\sin\theta\,\dot\theta$，代入定理 1.1 即得。

    **第二步**（辨认来源）：第一项来自磁场随时间变化，是感生电动势；第二、三项来自面积改变与线圈转动，是动生电动势，后文将分别求其非静电力。

    **结论**：只要 $\dot B$、$\dot S$、$\dot\theta$ 不全为零，回路中就有电动势；一个矩形线圈完全进入匀强磁场后，虽然仍在“切割”磁感线，但总面积不变，$\mathcal E=0$，正是此式的结果。$\square$

线圈在匀强磁场中绕垂直磁场的轴匀速转动时，$\Phi=NBS\cos\omega t$、$\mathcal E=NBS\omega\sin\omega t$，这是交流发电机的原型。

!!! abstract "定理 1.2（楞次定律）"
    感应电流的效果总是阻碍产生它的磁通量变化：磁通增加时，感应电流的磁通与原磁通反向；磁通减少时两者同向。等价地，导体在磁场中运动而出现感应电流时，感应电流所受的安培力阻碍导体的运动。

楞次定律的“阻碍”并非附加假设，而是能量守恒的要求。若感应电流助长原磁通变化，则无需外界做功就能让电流持续、导体不断受电磁力，这等于凭空产生焦耳热；反过来，阻碍变化意味着外界必须做功，所做的功正好转化为焦耳热。用符号判断时，只需按定义 1.1 定正方向：$\dot\Phi>0$ 得 $\mathcal E<0$，感应电流沿负方向，它产生的磁通沿负法向，因而与原磁通反向。

## 2. 动生电动势

**动机.** 磁场不随时间变化时，静止导体中不会有感应电动势；但若导体在磁场中运动，导体内的电荷随导体一起运动，受到洛伦兹力。这个力沿导体的分量把电荷推向一端，形成动生电动势。它与感生电动势的区别不在结果，而在非静电力的来源。

!!! abstract "定理 2.1（动生电动势）"
    以速度 $\boldsymbol v$ 运动的导体回路 $C$ 在稳恒磁场中产生的电动势为 $\mathcal E=\oint_C(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l$。

    对一段从 $a$ 到 $b$ 的导体，$\mathcal E=\int_a^b(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l$。长为 $l$ 的直棒在匀强磁场中平动且 $\boldsymbol v$、$\boldsymbol B$、棒三者两两垂直时，$|\mathcal E|=Blv$，端点中正电荷受 $\boldsymbol v\times\boldsymbol B$ 推动的一端电势较高。非静电力就是单位电荷所受的洛伦兹力 $\boldsymbol v\times\boldsymbol B$。

??? note "证明"
    **要证**：$\mathcal E=\oint_C(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l$。

    **已知**：(1) 磁场无源性，即对任意闭合曲面 $\oint\boldsymbol B\cdot\mathrm{d}\boldsymbol S=0$；(2) 法拉第定律（定理 1.1）；(3) 回路在 $\Delta t$ 内整体平移 $\boldsymbol v\Delta t$。

    **第一步**（扫出闭合面）：把 $t$ 时刻回路 $C$ 张成的曲面 $S$ 平移成 $t+\Delta t$ 的 $S'$，再用母线 $\boldsymbol v\Delta t$ 把两条边界连成侧面，三者组成闭合曲面。由无源性，穿过三个面的总磁通为零。

    **第二步**（取侧面磁通）：侧面上由 $\mathrm{d}\boldsymbol l$ 与 $\boldsymbol v\Delta t$ 张成的面元为 $\mathrm{d}\boldsymbol S_{\text{侧}}=\mathrm{d}\boldsymbol l\times\boldsymbol v\Delta t$，故 $\Phi_{\text{侧}}=\int\boldsymbol B\cdot(\mathrm{d}\boldsymbol l\times\boldsymbol v\Delta t)=\Delta t\oint_C(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l$。

    **第三步**（接回法拉第定律）：闭合面的法向一致时 $\Phi'-\Phi+\Phi_{\text{侧}}=0$，于是 $\mathcal E=-\Delta\Phi/\Delta t=\Phi_{\text{侧}}/\Delta t$。

    **结论**：$\mathcal E=\oint_C(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l$。$\square$

需要注意的是，这个非静电力是洛伦兹力的一个分力：当导体中有电流时，电荷既有随导体的速度 $\boldsymbol v$，又有相对导体的漂移速度 $\boldsymbol u$，总洛伦兹力 $q(\boldsymbol v+\boldsymbol u)\times\boldsymbol B$ 的两个分力分别沿导体和垂直导体。前者驱动电流做正功，后者阻碍导体运动做负功，两者功率之和为零。所以洛伦兹力不提供能量，只把外力克服阻力做的功转交给电流的能量；维持感应电流所需的能量，必由外界推动导体做的机械功补偿。

!!! abstract "推论 2.1（转动棒、辐条与圆盘）"
    长为 $l$ 的导体棒绕一端以角速度 $\omega$ 匀速转动，磁场 $\boldsymbol B$ 与转轴平行，则 $\mathcal E=\int_0^l B\omega r\,\mathrm{d}r=\frac12 B\omega l^2$。

    若 $\boldsymbol\omega$ 与 $\boldsymbol B$ 同向，$\boldsymbol v\times\boldsymbol B$ 沿棒向外，外端电势高于中心；反向时极性相反。装在同一轮上的多根辐条各自产生同样大小的电动势并并联，对外电压与单根辐条相同；半径为 $l$ 的实心圆盘可看作辐条的连续极限，中心与边缘之间的电压同样是 $\frac12B\omega l^2$。


## 3. 感生电动势、涡旋电场与相对性

**动机.** 不移动导体，只让磁场随时间变化，回路中同样出现电动势。法拉第定律并不要求导体存在，这迫使人们承认一种不由电荷产生的电场：变化的磁场在空间中激发涡旋电场。

!!! abstract "定义 3.1（感生电动势与涡旋电场）"
    由磁场随时间变化在固定回路中产生的电动势称为感生电动势：$\mathcal E=-\frac{\mathrm{d}\Phi}{\mathrm{d}t}=-\int_S\frac{\partial\boldsymbol B}{\partial t}\cdot\mathrm{d}\boldsymbol S$。

    激发它的电场 $\boldsymbol E_{\text{旋}}$ 称为涡旋电场：它的电力线闭合，不是有势场，$\oint_L\boldsymbol E_{\text{旋}}\cdot\mathrm{d}\boldsymbol l\neq0$。若空间中同时有电荷产生的静电场与涡旋电场，总电场为 $\boldsymbol E=\boldsymbol E_{\text{静}}+\boldsymbol E_{\text{旋}}$。

!!! abstract "定理 3.1（涡旋电场与变化磁场）"
    对任意闭合回路 $L$ 及以它为边界的曲面 $S$，取正方向使法向与回路成右手螺旋关系，则

    $$\oint_L\boldsymbol E_{\text{旋}}\cdot\mathrm{d}\boldsymbol l=-\int_S\frac{\partial\boldsymbol B}{\partial t}\cdot\mathrm{d}\boldsymbol S,\qquad \nabla\times\boldsymbol E_{\text{旋}}=-\frac{\partial\boldsymbol B}{\partial t}.$$

    涡旋电场与导体是否存在无关；右侧是对局部磁场变化率的面积分，故变化的磁场在每一点都激发局部的涡旋电场。


!!! abstract "推论 3.1（轴对称变化磁场的涡旋电场）"
    在半径 $R$ 的无限长圆柱区域内，磁场均匀且以恒定速率 $k=\dot B$ 变化，则半径 $r$ 处的涡旋电场大小为

    $$E_{\text{旋}}(r)=\begin{cases}\dfrac{rk}{2},&r<R,\\[4pt]\dfrac{R^2k}{2r},&r>R.\end{cases}$$

    方向由楞次定律确定：若 $\boldsymbol B$ 沿 $+z$ 且增强，则在 $xy$ 平面内从 $+z$ 轴向下看（迎着 $\boldsymbol B$），电场顺时针。半径 $r$ 的圆周上电动势大小为 $\pi r^2k$（$r<R$）或 $\pi R^2k$（$r>R$）。

??? note "推导"
    **要证**：$r<R$ 时 $E_{\text{旋}}=rk/2$，$r>R$ 时 $E_{\text{旋}}=R^2k/(2r)$（取大小）。

    **已知**：(1) 定理 3.1；(2) 磁场的轴对称性使涡旋电场沿圆周切向、大小只依赖 $r$；(3) $r<R$ 内磁通为 $\pi r^2 B$，$r>R$ 时回路包围的磁通为 $\pi R^2B$，且 $\dot B=k$。

    **第一步**（取半径为 $r$ 的圆）：$\oint\boldsymbol E\cdot\mathrm{d}\boldsymbol l=2\pi rE$。

    **第二步**（分别代入磁通）：$r<R$ 时 $2\pi rE=\pi r^2k$，得 $E=rk/2$；$r>R$ 时 $2\pi rE=\pi R^2k$，得 $E=R^2k/(2r)$。

    **结论**：内部场强随 $r$ 线性增长，外部按 $1/r$ 衰减，$r=R$ 处连续。$\square$

!!! abstract "性质 3.1（动生与感生电动势的相对性）"
    在低速 $v\ll c$ 下，静止系与以速度 $\boldsymbol v$ 运动的参考系之间，电场与磁场的近似变换为 $\boldsymbol E'=\boldsymbol E+\boldsymbol v\times\boldsymbol B$、$\boldsymbol B'=\boldsymbol B-\frac1{c^2}\boldsymbol v\times\boldsymbol E$。

    因此，对同一相对运动，固定在磁铁上的观察者把线圈中的电动势归因于动生（线圈在磁场中运动），固定在线圈上的观察者归因于感生（磁场随磁铁运动而变化）；两种描述在 $v\ll c$ 下给出同一电动势。一般地，运动的回路中两者可同时出现：

    $$\mathcal E=-\int_S\frac{\partial\boldsymbol B}{\partial t}\cdot\mathrm{d}\boldsymbol S+\oint_L(\boldsymbol v\times\boldsymbol B)\cdot\mathrm{d}\boldsymbol l .$$

可见动生与感生的划分依赖观察者的参考系，但感应电动势是客观的物理事实。严格的场变换与相对论处理见[相对论电动力学](relativistic-ed.md)。

## 4. 涡电流、趋肤效应与感应加速器

**动机.** 把导体块放在变化磁场中，涡旋电场会驱动大块金属内部的闭合电流；交变电流通过导线时，同样的感应过程使电流向表面集中；而工程设计又反过来利用涡旋电场来加速电子。

!!! abstract "定义 4.1（涡电流）"
    大块导体处在变化磁场中，或相对磁场运动时，内部由涡旋电场驱动的闭合感应电流称为涡电流（涡流）。涡流在导体中产生焦耳热，并受安培力作用而表现出电磁阻尼。减少涡流损耗的办法是选用高电阻率材料（如硅钢）并把铁芯做成相互绝缘的薄片，以切断大的电流回路；另一方面，感应加热与电磁阻尼正是利用涡流的典型应用。

!!! abstract "性质 4.1（趋肤效应）"
    交变电流通过导体时，电流密度从表面向内部按 $j(d)=j_0\mathrm{e}^{-d/\delta}$ 衰减，$\delta=\sqrt{2/(\omega\mu_0\mu_r\sigma)}$ 称趋肤深度，$d$ 是离表面的深度。频率越高、磁导率与电导率越大，$\delta$ 越小，电流越集中在表面，导体的有效截面减小、电阻增大。对铜（$\sigma=5.9\times10^7\,\mathrm{S/m}$，$\mu_r=1$），$1\,\mathrm{kHz}$ 时 $\delta\approx0.21\,\mathrm{cm}$，$100\,\mathrm{kHz}$ 时 $\delta\approx0.021\,\mathrm{cm}$；因此高频电缆常用细丝多股结构，高频淬火则利用表面集中加热。

!!! abstract "定理 4.1（电子感应加速器的轨道条件）"
    电子在轴对称变化磁场中沿半径 $R$ 的固定圆轨道运动，轨道上的磁感应强度 $B_R$ 与轨道所围面积上的平均磁感应强度 $\bar B$ 必须满足 $B_R=\frac12\bar B$。

??? note "推导"
    **要证**：$B_R=\bar B/2$。

    **已知**：(1) 电子以速率 $v$ 沿半径 $R$ 的圆轨道运动，洛伦兹力提供向心力；(2) 轨道涡旋电场由推论 3.1 的积分形式给出，$E_{\text{旋}}=\dfrac{1}{2\pi R}\dfrac{\mathrm{d}\Phi}{\mathrm{d}t}$；(3) 初速度为零，等式取满足加速条件的大小。

    **第一步**（径向力平衡）：$evB_R=\dfrac{mv^2}{R}$，得 $mv=eRB_R$。

    **第二步**（切向加速）：$eE_{\text{旋}}=\dfrac{\mathrm{d}(mv)}{\mathrm{d}t}$。把 $E_{\text{旋}}$ 代入并对时间积分，利用 $\Phi=\pi R^2\bar B$，得 $mv=\frac{e}{2\pi R}\Phi=\frac{eR}{2}\bar B$。

    **第三步**（比较两式）：$eRB_R=eR\bar B/2$。

    **结论**：$B_R=\bar B/2$，即轨道上的场必须是轨道内平均场的一半。$\square$

电子每绕行一周，涡旋电场做的功等于电荷量乘以该周穿过的磁通变化量。励磁磁场按正弦变化时，感应电场与轨道处洛伦兹力的方向都随相位改变；只有在磁场增强且洛伦兹力指向圆心的那段时间内，电子才能同时被加速并束缚在固定轨道上。对正弦励磁，这对应第一个四分之一周期，故电子必须在磁场反转前引出。

## 5. 互感与自感

**动机.** 线圈中电流的变化不仅在自己回路里产生电动势，也会通过磁场在邻近线圈里产生电动势。把磁链与电流之间的比例系数提炼出来，就得到互感与自感；它们只由几何形状、相对位置和介质决定，是集中参数电路中的 $L$ 与 $M$。

!!! abstract "定义 5.1（互感系数）"
    线圈 1 中电流 $I_1$ 在线圈 2 中产生的磁链为 $\Psi_{21}$，定义 $\Psi_{21}=M_{21}I_1$、$\Psi_{12}=M_{12}I_2$。

    当 $I_1$ 变化时，线圈 2 中的互感电动势为 $\mathcal E_2=-\mathrm{d}\Psi_{21}/\mathrm{d}t=-M\,\mathrm{d}I_1/\mathrm{d}t$。互感系数 $M$ 的单位是亨利（$\mathrm H=\mathrm{Wb/A}=\mathrm{V\cdot s/A}$），下标在只有两个线圈时可省略；$M$ 的正负取决于两线圈电流正方向的选取。

!!! abstract "定理 5.1（互感的对称性）"
    对两个细导线回路，在真空中

    $$M_{12}=M_{21}=\frac{\mu_0}{4\pi}\oint_{L_1}\oint_{L_2}\frac{\mathrm{d}\boldsymbol l_1\cdot\mathrm{d}\boldsymbol l_2}{r},$$

    其中 $r$ 是两线元之间的距离。因此互感只有一个独立系数。

??? note "证明"
    **要证**：$M_{12}=M_{21}$。

    **已知**：(1) 定义 5.1 的 $\Psi_{21}=M_{21}I_1$、$\Psi_{12}=M_{12}I_2$；(2) 线电流的磁矢势 $\boldsymbol A_1(\boldsymbol r_2)=\dfrac{\mu_0I_1}{4\pi}\oint_{L_1}\dfrac{\mathrm{d}\boldsymbol l_1}{r}$；(3) 由 $\boldsymbol B_1=\nabla\times\boldsymbol A_1$ 与斯托克斯定理，穿过 $S_2$ 的磁通为 $\oint_{L_2}\boldsymbol A_1\cdot\mathrm{d}\boldsymbol l_2$。

    **第一步**（把磁链写成双重积分）：$\Psi_{21}=\oint_{L_2}\boldsymbol A_1\cdot\mathrm{d}\boldsymbol l_2=\dfrac{\mu_0I_1}{4\pi}\oint_{L_2}\oint_{L_1}\dfrac{\mathrm{d}\boldsymbol l_1\cdot\mathrm{d}\boldsymbol l_2}{r}$。

    **第二步**（交换标记）：同理 $\Psi_{12}=\dfrac{\mu_0I_2}{4\pi}\oint_{L_1}\oint_{L_2}\dfrac{\mathrm{d}\boldsymbol l_2\cdot\mathrm{d}\boldsymbol l_1}{r}$；因 $\mathrm{d}\boldsymbol l_1\cdot\mathrm{d}\boldsymbol l_2=\mathrm{d}\boldsymbol l_2\cdot\mathrm{d}\boldsymbol l_1$，两个双重积分相等。

    **结论**：$M_{12}=M_{21}=\dfrac{\mu_0}{4\pi}\oint\oint\dfrac{\mathrm{d}\boldsymbol l_1\cdot\mathrm{d}\boldsymbol l_2}{r}$。$\square$

!!! abstract "定义 5.2（自感系数）"
    线圈自身的电流 $I$ 所激发的磁场穿过自身的磁链为 $\Psi$，定义 $\Psi=LI$、$\mathcal E_L=-L\frac{\mathrm{d}I}{\mathrm{d}t}$。

    自感系数 $L$ 恒为正，单位同样是亨利；理想长螺线管的自感为 $L=\mu_0n^2V$，$n$ 为单位长度匝数、$V$ 为体积。对粗导线或各匝磁通不相等的线圈，$L$ 应按实际交链的磁通计算：$\Psi=\sum_i n_i\Phi_i$，导线内部只与部分电流交链的磁通还要乘交链电流的比例 $I'/I$。

!!! abstract "性质 5.1（耦合系数与自感、互感的关系）"
    一般情形下 $M=k\sqrt{L_1L_2}$（$0\le k\le1$），其中 $k$ 为耦合系数。$k=0$ 表示两线圈之间没有磁交链，$k=1$ 表示无漏磁的理想耦合，此时 $M=\sqrt{L_1L_2}$；变压器主、副线圈的 $k$ 可接近 $1$。漏磁使 $k<1$，因此 $M$ 总不超过 $\sqrt{L_1L_2}$。

!!! abstract "定理 5.2（耦合电感的串并联）"
    两个线圈串联、电流从同名端流入使磁场加强时，总电感为 $L=L_1+L_2+2M$；若磁通相互抵消，则 $L=L_1+L_2-2M$。两者之差给出 $M=(L_{\text{顺}}-L_{\text{反}})/4$。并联时，同名端并联与异名端并联分别为

    $$L_{\text{同}}=\frac{L_1L_2-M^2}{L_1+L_2-2M},\qquad L_{\text{异}}=\frac{L_1L_2-M^2}{L_1+L_2+2M}.$$

    若两线圈无耦合（$M=0$），串联为 $L_1+L_2$，并联为 $L_1L_2/(L_1+L_2)$；并联总电感的倒数等于各电感倒数之和。使用耦合公式时必须先按同名端判断互感项的加减，不能把两种接线的公式混用。

## 6. 似稳电路与暂态过程

**动机.** 只要频率不太高、电路尺寸远小于电磁波波长，每一时刻的电磁场都近似等于同一时刻电流分布产生的稳恒场。这个似稳近似允许继续使用基尔霍夫定律与元件概念，把电磁感应写成一阶、二阶微分方程，从而研究开关动作后的暂态。

!!! abstract "定义 6.1（似稳条件与似稳电路）"
    设电磁扰动在电路两点间传播所需的时间差为 $\Delta t$，电流变化周期为 $T$。若 $\Delta t\ll T$，则任一时刻的场源与场分布近似为稳恒情形，这样激励的电流称为似稳电流，对应的电路称为似稳电路（集中参数电路）。在似稳条件下，无分支导线上各截面的电流相等，基尔霍夫定律与毕奥-萨伐尔定律对瞬时值仍然成立；只要导线细、变化慢，趋肤效应也可以忽略。频率升高、电路尺寸可与波长相比时，必须改用[传输线](../circuits/distributed.md)或完整的场方程。

!!! abstract "定理 6.1（RL 电路的暂态）"
    电阻 $R$ 与电感 $L$ 串联，$t=0$ 时接到恒定电动势 $\mathcal E$ 上，初电流为零，则 $I(t)=\frac{\mathcal E}{R}\left(1-\mathrm{e}^{-t/\tau}\right)$，$\tau=L/R$。

    时间常数 $\tau$ 是电流上升到最终值 $I_0=\mathcal E/R$ 的 $(1-\mathrm e^{-1})\approx63\%$ 所需时间。若此后撤去电源并用电阻 $R$ 闭合，电流按 $I=I_0\mathrm e^{-t/\tau}$ 衰减，$t=\tau$ 时降为 $I_0/e\approx37\%$。电感电流不能跃变，正是 $L$ 上有自感电动势、阻碍电流突变的缘故。

??? note "推导"
    **要证**：接通电源后的电流为 $I(t)=\dfrac{\mathcal E}{R}(1-\mathrm e^{-t/\tau})$，$\tau=L/R$。

    **已知**：(1) 回路绕行一周的电压方程为 $\mathcal E=RI+L\dfrac{\mathrm{d}I}{\mathrm{d}t}$；(2) 初始条件 $I(0)=0$，且 $R,L$ 为常数。

    **第一步**（分离变量）：令 $I_0=\mathcal E/R$，方程化为 $\dfrac{\mathrm{d}I}{I_0-I}=\dfrac{R}{L}\mathrm{d}t$；积分得 $I=I_0-A\mathrm e^{-Rt/L}$。

    **第二步**（代入初值）：$I(0)=0$ 给出 $A=I_0$；令 $\tau=L/R$，得 $I=I_0(1-\mathrm e^{-t/\tau})$。

    **结论**：$I(t)=\dfrac{\mathcal E}{R}(1-\mathrm e^{-t/\tau})$，$I\to \mathcal E/R$（$t\to\infty$）。$\square$

!!! abstract "定理 6.2（RLC 串联电路的三种阻尼）"
    电容 $C$ 初始不带电、电感电流为零，$t=0$ 时接入直流电动势 $\mathcal E$，电荷 $q$ 满足

    $$L\frac{\mathrm{d}^2q}{\mathrm{d}t^2}+R\frac{\mathrm{d}q}{\mathrm{d}t}+\frac qC=\mathcal E .$$

    令 $\beta=R/(2L)$、$\omega_0=1/\sqrt{LC}$、$q_0=C\mathcal E$，则 $\frac{\mathrm{d}^2q}{\mathrm{d}t^2}+2\beta\frac{\mathrm{d}q}{\mathrm{d}t}+\omega_0^2q=\omega_0^2q_0$。按 $\beta$ 与 $\omega_0$ 的大小分为三种。欠阻尼（$\beta<\omega_0$）：

    $$q=q_0-q_0\mathrm e^{-\beta t}\left(\cos\omega t+\frac{\beta}{\omega}\sin\omega t\right),\qquad \omega=\sqrt{\omega_0^2-\beta^2}.$$

    过阻尼（$\beta>\omega_0$）：

    $$q=q_0-\frac{q_0}{2\gamma}\mathrm e^{-\beta t}\left[(\beta+\gamma)\mathrm e^{\gamma t}-(\beta-\gamma)\mathrm e^{-\gamma t}\right],\qquad \gamma=\sqrt{\beta^2-\omega_0^2}.$$

    临界阻尼（$\beta=\omega_0$）：

    $$q=q_0\left[1-(1+\beta t)\mathrm e^{-\beta t}\right].$$

    三种情形下 $q\to q_0$、$I\to0$；欠阻尼以角频率 $\omega$ 围绕 $q_0$ 振荡并按 $\mathrm e^{-\beta t}$ 衰减，过阻尼与临界阻尼单调趋于 $q_0$，其中临界阻尼是非振荡与振荡的分界。

令 $R=0$（$\beta=0$）得无阻尼 LC 振荡，$q=q_0(1-\cos\omega_0t)$，能量在电容与电感之间周期交换；电阻的耗散使振幅按 $\mathrm e^{-\beta t}$ 减小。RC 一阶响应、换路定则与三要素法已在[一阶与二阶暂态分析](../circuits/transient-analysis.md)中给出，此处不再重复。

## 例题

!!! example "例 1.1（冲击电流计测磁感应强度）"
    把一个 $N=2000$ 匝、直径 $d=2.5\,\mathrm{cm}$ 的小线圈放在螺线管内部，并与电阻 $R=1.0\,\mathrm{k\Omega}$ 的冲击电流计串联。用换向开关使螺线管中电流反向，测得通过电流计的电荷量 $\Delta q=2.5\times10^{-7}\,\mathrm C$。设小线圈的磁通均匀且反向前后大小相同，求螺线管内待测处的磁感应强度。

??? note "解答"
    **第一步**（写感应电动势）：小线圈面积 $S=\pi(d/2)^2$，磁链 $\Psi=NBS$。电流反向时 $B$ 由 $+B$ 变为 $-B$，故磁链变化量的大小为 $2NBS$。

    **第二步**（把电荷量与磁通变化联系起来）：回路中 $i=\mathcal E/R=-\dfrac1R\dfrac{\mathrm{d}\Psi}{\mathrm{d}t}$，于是 $\mathrm{d}q=i\,\mathrm{d}t=-\dfrac{\mathrm{d}\Psi}{R}$；取大小并在整个过程中积分，得 $\Delta q=\dfrac{2NBS}{R}$。

    **第三步**（代入数据）：$S=\pi(1.25\times10^{-2}\,\mathrm m)^2\approx4.91\times10^{-4}\,\mathrm{m^2}$，$B=\frac{R\Delta q}{2NS}\approx\frac{1.0\times10^3\times2.5\times10^{-7}}{2\times2000\times4.91\times10^{-4}}\approx1.3\times10^{-4}\,\mathrm T$。

    **结论**：待测处 $B\approx1.3\times10^{-4}\,\mathrm{T}$。测量只依赖电荷量而不依赖电流的具体波形，这是冲击电流计用法拉第定律测磁通的核心。$\square$

!!! example "例 2.1（导轨上的导体棒：电阻负载与电容负载）"
    竖直平面内有两根平行的光滑长金属导轨，间距为 $L$，导轨处在与平面垂直的匀强磁场 $\boldsymbol B$ 中。一质量为 $m$、电阻可忽略的导体棒横放在导轨上，无初速释放。导轨下端接有开关：接到电阻 $R$ 或接到电容 $C$。(1) 接 $R$ 时求棒的最大速度及达到最大速度后的能量转化；(2) 接 $C$ 时求棒的加速度，以及电容电压达到击穿电压 $U_{\text b}$ 所需时间。

??? note "解答"
    **第一步**（动生电动势）：棒以速度 $v$ 下滑时，$\mathcal E=BLv$，回路中出现电流 $I$，棒所受安培力 $BIL$ 竖直向上，阻碍运动。

    **第二步**（接电阻 $R$）：由牛顿第二定律

    $$m\frac{\mathrm{d}v}{\mathrm{d}t}=mg-\frac{B^2L^2}{R}v,$$

    令 $\mathrm{d}v/\mathrm{d}t=0$ 得最大速度 $v_{\max}=\dfrac{mgR}{B^2L^2}$。由方程得特征时间 $\tau=\dfrac{mR}{B^2L^2}$，速度按 $v=v_{\max}(1-\mathrm e^{-t/\tau})$ 渐近到 $v_{\max}$。达最大速度后动能不再增加，重力做功全部转化为电阻上的焦耳热。

    **第三步**（接电容 $C$）：$I=\dfrac{\mathrm{d}Q_C}{\mathrm{d}t}=C\dfrac{\mathrm{d}\mathcal E}{\mathrm{d}t}=CBL\dfrac{\mathrm{d}v}{\mathrm{d}t}=CBLa$。代入 $mg-BIL=ma$ 得 $a=\frac{mg}{m+B^2L^2C}$，是常量，故棒匀加速下滑。

    **第四步**（击穿时刻）：电容电压 $U=BLv=BLat$，令 $U=U_{\text b}$ 得 $t=\frac{U_{\text b}}{BLa}=\frac{U_{\text b}(m+B^2L^2C)}{BLmg}$。

    **结论**：接电阻时棒最终以 $v_{\max}=mgR/(B^2L^2)$ 匀速下滑；接电容时棒以恒定加速度 $a=mg/(m+B^2L^2C)$ 匀加速下滑，电容电压线性上升。$\square$

!!! example "例 5.1（同轴电缆的单位长度自感）"
    求半径为 $R_1$ 的实心圆柱内导体与半径为 $R_2$ 的同轴薄圆筒外导体组成的电缆的单位长度自感，电流 $I$ 在内导体中均匀分布，外导体中的返回电流集中在薄圆筒上。

??? note "解答"
    **第一步**（磁场分布）：由安培环路定理，

    $$B_1=\frac{\mu_0I}{2\pi R_1^2}r\quad(r<R_1),\qquad B_2=\frac{\mu_0I}{2\pi r}\quad(R_1<r<R_2).$$

    $r>R_2$ 处回路包围的净电流为零，故 $B=0$。

    **第二步**（内导体内的部分交链）：$r<R_1$ 处半径为 $r$ 的圆内电流为 $I'=I\,r^2/R_1^2$，与半径 $r$ 处那层磁通交链的电流比例是 $I'/I=r^2/R_1^2$。取长为 $l$ 的一段，内部磁通链为

    $$\Psi_1=\int_0^{R_1}\frac{r^2}{R_1^2}B_1l\,\mathrm{d}r=\frac{\mu_0Il}{2\pi R_1^4}\int_0^{R_1}r^3\,\mathrm{d}r=\frac{\mu_0Il}{8\pi}.$$

    **第三步**（内外导体之间的磁通）：这里每条磁感线交链全部电流，故

    $$\Psi_2=\int_{R_1}^{R_2}B_2l\,\mathrm{d}r=\frac{\mu_0Il}{2\pi}\ln\frac{R_2}{R_1}.$$

    **第四步**（单位长度自感）：总磁链 $\Psi=\Psi_1+\Psi_2$，$L'=\Psi/(Il)$，得

    $$L'=\frac{\mu_0}{2\pi}\left(\ln\frac{R_2}{R_1}+\frac14\right).$$

    若内导体是薄圆筒，内部没有磁场，则 $L'=\dfrac{\mu_0}{2\pi}\ln\dfrac{R_2}{R_1}$。第二项 $\frac14$ 就是内导体内部磁通按部分交链折算的贡献。

    **结论**：实心内导体时 $L'=\dfrac{\mu_0}{2\pi}(\ln(R_2/R_1)+1/4)$；空心内导体时 $L'=\dfrac{\mu_0}{2\pi}\ln(R_2/R_1)$。$\square$

## 习题

1. 边长 $a=0.20\,\mathrm m$、匝数 $N=100$ 的矩形线圈在 $B=0.50\,\mathrm T$ 的匀强磁场中绕垂直于磁场的轴以 $n=50\,\mathrm{r/s}$ 匀速转动。求线圈中电动势的峰值与有效值，并写出电动势随时间变化的表达式（设 $t=0$ 时线圈平面与磁场垂直）。

2. 长螺线管截面积 $S=4.0\,\mathrm{cm^2}$、长 $l=0.50\,\mathrm m$，上面重叠绕有 $N_1=500$ 匝和 $N_2=1000$ 匝两组线圈。(1) 求两组线圈的自感 $L_1$、$L_2$ 与互感 $M$；(2) 若 $N_1$ 组通以 $I=2.0\,\mathrm A$，求 $N_2$ 组中的磁链；(3) 求耦合系数 $k$。

3. 串联 RLC 电路中 $L=10\,\mathrm{mH}$、$C=1.0\,\mathrm{\mu F}$、$R=20\,\Omega$，$t=0$ 时接入直流电动势 $\mathcal E$，电容初始不带电。(1) 判断阻尼类型；(2) 求振荡角频率 $\omega$ 与衰减时间常数 $1/\beta$；(3) 求使电路处于临界阻尼的电阻值。

??? note "习题答案"
    **1.** $\omega=2\pi n=2\pi\times50\approx314\,\mathrm{s^{-1}}$，峰值 $\mathcal E_m=NBS\omega=100\times0.50\times(0.20^2)\times314\approx628\,\mathrm V$，有效值 $\mathcal E_{\mathrm{rms}}=\mathcal E_m/\sqrt2\approx444\,\mathrm V$。$t=0$ 时磁链最大、$\mathcal E=0$ 且随后上升，故 $\mathcal E=\mathcal E_m\sin\omega t\approx628\sin(314t)\,\mathrm V$。

    **2.** (1) $n_1=N_1/l=1000\,\mathrm{m^{-1}}$，$n_2=2000\,\mathrm{m^{-1}}$，$V=Sl=4.0\times10^{-4}\times0.50=2.0\times10^{-4}\,\mathrm{m^3}$。$L_1=\mu_0n_1^2V=4\pi\times10^{-7}\times10^6\times2.0\times10^{-4}\approx2.51\times10^{-4}\,\mathrm H$；$L_2=\mu_0n_2^2V\approx1.01\times10^{-3}\,\mathrm H$。两组完全重叠、视为理想耦合：$M=\mu_0n_1n_2V\approx5.03\times10^{-4}\,\mathrm H$，且 $M=\sqrt{L_1L_2}$。(2) $\Psi_{21}=MI\approx5.03\times10^{-4}\times2.0\approx1.01\times10^{-3}\,\mathrm{Wb}$。(3) $k=M/\sqrt{L_1L_2}=1$。

    **3.** (1) $\omega_0=1/\sqrt{LC}=1/\sqrt{10\times10^{-3}\times1.0\times10^{-6}}=1.0\times10^4\,\mathrm{s^{-1}}$，$\beta=R/(2L)=20/(2\times10\times10^{-3})=1.0\times10^3\,\mathrm{s^{-1}}$。$\beta<\omega_0$，欠阻尼。(2) $\omega=\sqrt{\omega_0^2-\beta^2}=\sqrt{10^8-10^6}\approx9.95\times10^3\,\mathrm{s^{-1}}$，衰减时间 $1/\beta\approx1.0\times10^{-3}\,\mathrm s$。(3) 临界阻尼要求 $\beta=\omega_0$，即 $R=2L\omega_0=2\sqrt{L/C}=2\sqrt{10\times10^{-3}/(1.0\times10^{-6})}=200\,\Omega$。

## 相关页面

- [稳恒电流与磁场](magnetostatics.md)：磁通量、安培环路定理、自感互感与磁场能量。
- [静电场](electrostatics.md)：电动势、电势与静电场环路定理。
- [麦克斯韦方程组与电磁波](maxwell-waves.md)：涡旋电场、位移电流与完整的时变场方程。
- [一阶与二阶暂态分析](../circuits/transient-analysis.md)：换路定则、三要素法与 RLC 二阶响应。
- [正弦稳态与相量法](../circuits/ac-phasors.md)：耦合电感与变压器的相量处理。
- [相对论电动力学](relativistic-ed.md)：电磁场的严格参考系变换。