# 非惯性系动力学

在惯性系中，牛顿第二定律把加速度与真实力直接联系起来；在加速车厢或自转地球上，质点相对观察者的加速度不再满足这一形式。把动系的牵连加速度与科氏加速度折算成惯性力，相对运动方程便重新具有牛顿第二定律的外形。本页先建立相对运动微分方程并分解惯性力，再讨论相对平衡、旋转液面、地球自转的力学效应与傅科摆。

!!! tip "前置与后续"
    - 前置：[点的运动学与刚体运动学](kinematics.md) 中的加速度合成公式；[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 中的牛顿第二定律与惯性系概念。
    - 后续：[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 用广义势处理惯性力；[变质量体动力学与陀螺近似理论](variable-mass-gyroscope.md) 的陀螺效应在旋转参考系中描述。

## 1. 相对运动微分方程与惯性力

车厢加速时悬摆在车厢中偏向后方，地球自转时长距离运动的物体向运动方向一侧偏转；这些现象都来自参考系的加速，而不是新的相互作用。运动学已经给出绝对加速度与相对加速度的关系，本节据此把牛顿第二定律改写到动系中，并把多出的项写成惯性力。

!!! abstract "定义 1.1（定系、动系与三类加速度）"
    取惯性系 $Oxyz$ 为定系，动系 $O'x'y'z'$ 相对它以角速度 $\boldsymbol\omega(t)$ 转动，原点位置为 $\boldsymbol r_0(t)$。质点相对定系与动系的位矢分别为 $\boldsymbol r$ 与 $\boldsymbol r'=\boldsymbol r-\boldsymbol r_0$，相对动系的速度与加速度记作 $\boldsymbol v_r,\boldsymbol a_r$。动系上与质点瞬时重合的点的加速度称为**牵连加速度** $\boldsymbol a_e$，并有

    $$\boldsymbol a=\boldsymbol a_e+\boldsymbol a_r+\boldsymbol a_k,\qquad \boldsymbol a_k=2\boldsymbol\omega\times\boldsymbol v_r,$$

    $$\boldsymbol a_e=\boldsymbol a_0+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')+\dot{\boldsymbol\omega}\times\boldsymbol r',$$

    其中 $\boldsymbol a_0=\ddot{\boldsymbol r}_0$，$\boldsymbol a_k$ 称为**科氏加速度**；$\boldsymbol a$ 是质点相对定系的加速度，牵连点为瞬时重合点而非固定质点。

!!! abstract "定理 1.1（相对运动微分方程）"
    在动系中观察质量为 $m$ 的质点，设它受到的真实力为 $\boldsymbol F+\boldsymbol N$（主动力与约束反力），则

    $$m\boldsymbol a_r=\boldsymbol F+\boldsymbol N+\boldsymbol S_e+\boldsymbol S_k,$$

    $$\boldsymbol S_e=-m\boldsymbol a_e,\qquad \boldsymbol S_k=-m\boldsymbol a_k=-2m\boldsymbol\omega\times\boldsymbol v_r,$$

    $\boldsymbol S_e$ 与 $\boldsymbol S_k$ 分别称为**牵连惯性力**与**科氏惯性力**（科里奥利力）。

??? note "证明"
    **要证**：$m\boldsymbol a_r=\boldsymbol F+\boldsymbol N+\boldsymbol S_e+\boldsymbol S_k$。

    **已知**：（i）惯性系中牛顿第二定律 $m\boldsymbol a=\boldsymbol F+\boldsymbol N$；（ii）$\boldsymbol a=\boldsymbol a_e+\boldsymbol a_r+\boldsymbol a_k$（定义 1.1）；（iii）$\boldsymbol S_e=-m\boldsymbol a_e$、$\boldsymbol S_k=-m\boldsymbol a_k$。

    **第一步（代入合成公式）**：把（ii）代入（i），得 $m(\boldsymbol a_e+\boldsymbol a_r+\boldsymbol a_k)=\boldsymbol F+\boldsymbol N$。

    **第二步（移项并代入惯性力）**：把 $\boldsymbol a_e,\boldsymbol a_k$ 移到右端，并用（iii）改写，得 $m\boldsymbol a_r=\boldsymbol F+\boldsymbol N+\boldsymbol S_e+\boldsymbol S_k$。

    **结论**：在动系中补入牵连与科氏惯性力后，相对运动方程与牛顿第二定律同形。$\square$

若动系作匀速直线运动，则 $\boldsymbol a_e=\boldsymbol a_k=\boldsymbol0$，动系本身也是惯性系；若动系只作平动，则 $\boldsymbol a_k=\boldsymbol0$，只剩牵连惯性力；质点相对动系静止（$\boldsymbol v_r=\boldsymbol0$）时科氏惯性力消失。惯性力是为在动系中保留牛顿定律形式而引入的虚拟力：它没有施力物体与反作用力，随参考系的选择而改变；方程投影到动系三轴后，解法与惯性系相同。

!!! abstract "定理 1.2（牵连惯性力的分解）"
    由定义 1.1 的 $\boldsymbol a_e$，

    $$\boldsymbol S_e=-m\boldsymbol a_0-m\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')-m\dot{\boldsymbol\omega}\times\boldsymbol r'.$$

    三项依次称为**平动惯性力**、**离心惯性力**与**欧拉惯性力**。当动系绕固定轴匀速转动（$\boldsymbol a_0=\boldsymbol0$、$\dot{\boldsymbol\omega}=\boldsymbol0$）时只剩离心惯性力

    $$\boldsymbol S_e^{\text{离}}=m\omega^2\boldsymbol r'_\perp,$$

    其中 $\omega=|\boldsymbol\omega|$，$\hat{\boldsymbol\omega}=\boldsymbol\omega/\omega$（$\omega\ne0$），$\boldsymbol r'_\perp=\boldsymbol r'-(\boldsymbol r'\cdot\hat{\boldsymbol\omega})\hat{\boldsymbol\omega}$ 是 $\boldsymbol r'$ 垂直于转轴的分量，方向背离转轴；记 $r_\perp=|\boldsymbol r'_\perp|$。

??? note "推导"
    **要证**：上述分解式，以及匀速定轴转动时 $\boldsymbol S_e^{\text{离}}=m\omega^2\boldsymbol r'_\perp$。

    **已知**：（i）$\boldsymbol a_e=\boldsymbol a_0+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')+\dot{\boldsymbol\omega}\times\boldsymbol r'$（定义 1.1）；（ii）$\boldsymbol S_e=-m\boldsymbol a_e$；（iii）$\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')=\boldsymbol\omega(\boldsymbol\omega\cdot\boldsymbol r')-\omega^2\boldsymbol r'$。

    **第一步（乘 $-m$）**：由（i）（ii）直接得到三条分解式；匀速定轴转动时 $\boldsymbol a_0=\boldsymbol0$、$\dot{\boldsymbol\omega}=\boldsymbol0$，只剩中间一项。

    **第二步（化为垂直分量）**：由（iii），$-m\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')=m[\omega^2\boldsymbol r'-\boldsymbol\omega(\boldsymbol\omega\cdot\boldsymbol r')]=m\omega^2\boldsymbol r'_\perp$；该矢量垂直于转轴且背离转轴。

    **结论**：离心惯性力沿轴向外、大小为 $m\omega^2r_\perp$；欧拉惯性力只在角速度变化时出现。$\square$

科氏惯性力与 $\boldsymbol v_r$ 垂直，对相对运动不做功；匀速转动时离心惯性力可由势 $U_{\text{离}}=-\tfrac12m\omega^2r_\perp^2$ 导出，与[中心力场与开普勒问题](central-force.md)中的离心势垒同源。量纲核对：$m\omega^2r_\perp$ 的单位为 $\mathrm{kg\cdot m/s^2}=\mathrm N$。

## 2. 相对平衡与旋转液面

当质点相对动系静止或作匀速直线运动时，相对加速度为零，动力学退化为静力学：把真实力与惯性力一起代入平衡方程即可。旋转液体表面的抛物面形状就是这一原则的典型应用。

!!! abstract "定义 2.1（相对平衡与相对静止）"
    若质点相对动系的加速度 $\boldsymbol a_r=\boldsymbol0$，称**相对平衡**，此时

    $$\boldsymbol F+\boldsymbol N+\boldsymbol S_e+\boldsymbol S_k=\boldsymbol0.$$

    若同时 $\boldsymbol v_r=\boldsymbol0$，则 $\boldsymbol S_k=\boldsymbol0$，称**相对静止**，平衡条件化为 $\boldsymbol F+\boldsymbol N+\boldsymbol S_e=\boldsymbol0$；此时质点的绝对加速度等于动系上重合点的加速度 $\boldsymbol a_e$。

!!! abstract "定理 2.1（旋转液面的形状）"
    圆柱形容器绕竖直轴以恒定角速度 $\omega$ 转动，液体随之相对静止。取 $z$ 轴竖直向上、$r$ 为到转轴的水平距离，则自由液面为旋转抛物面

    $$z=\frac{\omega^2r^2}{2g}+C,$$

    半径 $R_c$ 处与轴心处的液面高度差为 $\Delta h=\frac{\omega^2R_c^2}{2g}$。

??? note "推导"
    **要证**：自由液面方程 $z=\omega^2r^2/(2g)+C$。

    **已知**：（i）液体在转动系中相对静止，$\boldsymbol a_r=\boldsymbol v_r=\boldsymbol0$；（ii）压力 $p$ 与密度 $\rho$ 满足有效重力场中的静力平衡；（iii）自由液面是等压面；（iv）$\hat{\boldsymbol e}_r,\hat{\boldsymbol e}_z$ 为径向与竖直轴向单位矢量。

    **第一步（写压力微分）**：在相对静止的液体中，单位质量的有效体力为 $-g\hat{\boldsymbol e}_z+\omega^2r\hat{\boldsymbol e}_r$，故 $\nabla p=\rho(-g\hat{\boldsymbol e}_z+\omega^2r\hat{\boldsymbol e}_r)$；$p$ 只依赖 $r,z$，于是 $\mathrm dp=\rho(-g\,\mathrm dz+\omega^2r\,\mathrm dr)$。

    **第二步（沿自由液面积分）**：自由液面上 $\mathrm dp=0$，故 $-g\,\mathrm dz+\omega^2r\,\mathrm dr=0$，即 $\mathrm dz/\mathrm dr=\omega^2r/g$。

    **结论**：积分得 $z=\omega^2r^2/(2g)+C$，取 $r=0$ 时 $z=C$，则 $r=R_c$ 处比轴心高 $\Delta h$；液面是旋转抛物面，边缘升高。$\square$

该抛物面与绕竖直轴匀速转动的光滑细管内小球的相对静止曲线形状相同，也与[流体力学](fluid-mechanics.md)中的静压分布共用同一有效重力场。若动系作匀加速平动，等效重力场同样给出“有效重力垂直于自由面”的规则；量纲核对：$\omega^2R_c^2/g$ 的单位为 $\mathrm m$。

## 3. 地球自转与有效重力

工程计算常把地球当作惯性系；地球自转角速度只有 $7.27\times10^{-5}\,\mathrm{rad/s}$，但其离心惯性力改变重力加速度的大小与方向，长时间的大范围运动还会显示科氏效应。先看静止物体的有效重力。

!!! abstract "定义 3.1（有效重力）"
    在地球固连系中，静止物体受地球引力 $\boldsymbol F$ 与牵连惯性力 $\boldsymbol S_e$，合力

    $$\boldsymbol P=\boldsymbol F+\boldsymbol S_e$$

    称为**有效重力**，其大小记为 $P=mg$，方向为当地铅垂线方向。

!!! abstract "定理 3.1（有效重力的偏角与纬度依赖）"
    设地球半径为 $R$、自转角速度大小为 $\omega$、纬度为 $\varphi$，把地球近似为球体。记有效重力 $\boldsymbol P$ 与指向地心的半径方向的夹角为 $\lambda$，则

    $$\sin\lambda=\frac{R\omega^2}{2g}\sin2\varphi,$$

    它在 $\varphi=45^\circ$ 时取最大值。忽略 $\lambda$ 的高阶小量时，

    $$g=g_0+R\omega^2\sin^2\varphi,$$

    其中 $g_0$ 是赤道处的有效重力加速度。

??? note "推导"
    **要证**：$\sin\lambda=\frac{R\omega^2}{2g}\sin2\varphi$ 与 $g=g_0+R\omega^2\sin^2\varphi$。

    **已知**：（i）$\boldsymbol P=\boldsymbol F+\boldsymbol S_e$（定义 3.1）；（ii）$\boldsymbol S_e=mR\omega^2\cos\varphi$，方向垂直自转轴并背离自转轴；（iii）地球为球体，$\boldsymbol F$ 指向地心且大小 $F$ 与纬度无关，$P=mg$。

    **第一步（正弦定理求偏角）**：在 $\boldsymbol F,\boldsymbol S_e,\boldsymbol P$ 构成的三角形中，$\boldsymbol F$ 与 $\boldsymbol S_e$ 的夹角为 $180^\circ-\varphi$，$\boldsymbol F$ 与 $\boldsymbol P$ 的夹角为 $\lambda$；由正弦定理

    $$\frac{S_e}{\sin\lambda}=\frac{P}{\sin\varphi},$$

    得 $\sin\lambda=\frac{mR\omega^2\cos\varphi\sin\varphi}{mg}=\frac{R\omega^2}{2g}\sin2\varphi$，$\sin2\varphi=1$ 即 $\varphi=45^\circ$ 时最大。

    **第二步（用 P 表示引力）**：$\boldsymbol F$ 所对的角为 $180^\circ-(\varphi+\lambda)$，故

    $$\frac{F}{\sin(\varphi+\lambda)}=\frac{P}{\sin\varphi},\qquad F=P\left(\cos\lambda+\cot\varphi\sin\lambda\right)=P\left(\cos\lambda+\frac{R\omega^2\cos^2\varphi}{g}\right).$$

    因 $\lambda$ 很小（约 $0.1^\circ$），取 $\cos\lambda\approx1$，得 $F\approx P(1+R\omega^2\cos^2\varphi/g)$。

    **第三步（用赤道值与球体条件消去引力）**：在赤道 $\varphi=0$ 处 $\boldsymbol S_e$ 与 $\boldsymbol F$ 反向，$P=F-mR\omega^2=mg_0$，故 $F=mg_0(1+R\omega^2/g_0)$。球体模型中 $F$ 不随纬度改变，于是

    $$P\left(1+\frac{R\omega^2\cos^2\varphi}{g}\right)=mg_0\left(1+\frac{R\omega^2}{g_0}\right),$$

    代入 $P=mg$ 并略去 $\omega^4$ 项，整理得 $g=g_0+R\omega^2\sin^2\varphi$。

    **结论**：纬度越高有效重力越大；偏角 $\lambda$ 在 $45^\circ$ 附近最大。$\square$

取 $R=6370\,\mathrm{km}$、$\omega=7.27\times10^{-5}\,\mathrm{rad/s}$ 与 $g\approx9.8\,\mathrm{m/s^2}$，得 $R\omega^2\approx3.37\times10^{-2}\,\mathrm{m/s^2}$、$R\omega^2/g\approx1/290$、$\lambda_{\max}\approx0.098^\circ$。球体模型只给出赤道到极地约 $0.034\,\mathrm{m/s^2}$ 的变化；实际地球的扁率还会引入额外的纬度项。日常力学问题中常把 $g$ 当作常量，研究长距离运动时才保留科氏惯性力。

## 4. 落体东偏与抛体偏转

在地面参考系中，离心惯性力已经并入有效重力，剩下的是科氏惯性力。由于 $\omega$ 很小，通常把科氏惯性力当作微扰：先求无自转时的轨道，再沿轨道积分一次修正量。

!!! abstract "定义 4.1（地球固连系的局部坐标与相对运动方程）"
    在北纬 $\varphi$ 处取固连于地面的右手系 $Oxyz$（定义 1.1 意义下的动系）：$x$ 轴沿经线指向南方，$y$ 轴沿纬线指向东方，$z$ 轴沿当地铅垂线竖直向上。地球自转角速度在此系中为

    $$\boldsymbol\omega=-\omega\cos\varphi\,\hat{\boldsymbol e}_x+\omega\sin\varphi\,\hat{\boldsymbol e}_z,$$

    其中 $\hat{\boldsymbol e}_x,\hat{\boldsymbol e}_z$ 为坐标轴单位矢量。假设：（i）所考察范围远小于地球半径，局部小范围内把离心惯性力并入常矢量有效重力 $\boldsymbol g=-g\hat{\boldsymbol e}_z$；（ii）其他真实力（如空气阻力、约束反力）合并记为 $\boldsymbol F+\boldsymbol N$，其具体形式由题设给出。则相对运动方程为

    $$m\boldsymbol a_r=m\boldsymbol g+\boldsymbol F+\boldsymbol N-2m\boldsymbol\omega\times\boldsymbol v_r.$$

!!! abstract "定理 4.1（自由落体的东偏）"
    按定义 4.1 的坐标，在北纬 $\varphi$ 处从高度 $h$ 无初速释放质点，忽略空气阻力，保留到 $\omega$ 的一次项时

    $$x=0,\qquad y=\frac13\omega gt^3\cos\varphi,\qquad z=h-\frac12gt^2,$$

    落地时间为 $t_f=\sqrt{2h/g}$，落地点相对释放点铅垂线的东偏为

    $$y_f=\frac{\omega\cos\varphi}{3}\sqrt{\frac{8h^3}{g}}.$$

    保留到 $\omega^2$ 时还出现向南偏移 $x=\frac16\omega^2gt^4\sin\varphi\cos\varphi$。

??? note "推导"
    **要证**：上述近似解与落点东偏公式。

    **已知**：（i）定义 4.1 的方程，取 $\boldsymbol F=\boldsymbol N=\boldsymbol0$、$\boldsymbol g=-g\hat{\boldsymbol e}_z$；（ii）$\boldsymbol v_r=(\dot x,\dot y,\dot z)$；（iii）$\omega$ 是一阶小量，采用逐次逼近：先令 $\omega=0$ 求零阶解，再代回右端求一阶修正。

    **第一步（写分量方程）**：由定义 4.1 的 $\boldsymbol\omega$ 分量与科氏项，得

    $$\ddot x=2\omega\dot y\sin\varphi,\qquad \ddot y=-2\omega(\dot x\sin\varphi+\dot z\cos\varphi),\qquad \ddot z=-g+2\omega\dot y\cos\varphi,$$

    初始条件为 $x=y=0$、$z=h$、$\dot x=\dot y=\dot z=0$。

    **第二步（零阶解）**：令 $\omega=0$，得 $\ddot x=\ddot y=0$、$\ddot z=-g$，积分得 $x=y=0$、$\dot z=-gt$、$z=h-\frac12gt^2$。

    **第三步（一阶修正与落地）**：把零阶解的 $\dot z=-gt$ 代回，保留 $\omega$ 的一次项，得 $\ddot x=0$、$\ddot y=2\omega gt\cos\varphi$、$\ddot z=-g$；积分得 $x=0$、$y=\frac13\omega gt^3\cos\varphi$，$z$ 不变。令 $z=0$ 得 $t_f=\sqrt{2h/g}$，代入 $y$ 得 $y_f$。再把一阶速度 $\dot y=\omega gt^2\cos\varphi$ 代回第一式，保留到 $\omega^2$ 阶并积分两次，得 $x=\frac16\omega^2gt^4\sin\varphi\cos\varphi$。

    **结论**：落体向东偏；南偏是 $\omega^2$ 阶效应。$\square$

落体向东偏；在数百米高度下落时，$\omega^2$ 阶的南偏比东偏小约四个数量级。由同一组分量方程，北半球东向、北向与向上的速度分量 $v_E,v_N,v_U$ 分别产生向南、向东与向西的加速度 $2\omega v_E\sin\varphi$、$2\omega v_N\sin\varphi$、$2\omega v_U\cos\varphi$（注意 $x$ 轴向南）。因此北半球水平运动的抛体向运动方向右侧偏转，南半球相反；恒定东向速度在飞行时间 $t_f$ 内造成南偏 $\omega v_Et_f^2\sin\varphi$。

## 5. 傅科摆的进动

傅科摆是悬挂点固定、摆长很长而摆幅很小的单摆。若地球不自转，摆面在惯性空间中固定；摆面相对地面缓慢转动，就直接显示出地球自转。

!!! abstract "定义 5.1（傅科摆的坐标与近似）"
    沿用定义 4.1 的地面坐标系（$x$ 轴向南、$y$ 轴向东、$z$ 轴向上），原点改取悬挂点，摆球平衡位置在 $z=-l$ 处；摆线张力记为 $N$。摆长 $l$ 很大、摆幅很小：$x,y$ 与水平速度均为一阶小量，忽略 $z$ 方向运动，并对 $\omega$ 的一次项线性化。

!!! abstract "定理 5.1（傅科摆摆面的进动）"
    在定义 5.1 的近似下，摆动平面的方位角以恒定角速度进动：

    $$\Omega=\omega\sin\varphi,\qquad T_p=\frac{2\pi}{\omega|\sin\varphi|}.$$

    北半球从上向下看，摆面顺时针转动；南半球逆时针；赤道处 $\sin\varphi=0$，摆面不进动；极地处进动周期等于一个恒星日。

??? note "证明"
    **要证**：摆动平面的方位角以 $\Omega=\omega\sin\varphi$ 的速率进动，北半球俯视顺时针。

    **已知**：（i）定义 4.1 的 $\boldsymbol\omega=-\omega\cos\varphi\hat{\boldsymbol e}_x+\omega\sin\varphi\hat{\boldsymbol e}_z$；（ii）定义 5.1 的坐标与近似，竖直方向平衡给出 $N\approx mg$，水平张力分量约为 $(-mgx/l,-mgy/l)$；（iii）定义 4.1 的方程取 $\boldsymbol F=\boldsymbol0$，即 $m\boldsymbol a_r=m\boldsymbol g+\boldsymbol N-2m\boldsymbol\omega\times\boldsymbol v_r$，其中有效重力 $\boldsymbol g=-g\hat{\boldsymbol e}_z$。

    **第一步（写出线性化方程）**：取 $\boldsymbol v_r=(\dot x,\dot y,0)$，由（i）与科氏项 $-2\boldsymbol\omega\times\boldsymbol v_r$ 得

    $$\ddot x=-\omega_0^2x+2\Omega\dot y,\qquad \ddot y=-\omega_0^2y-2\Omega\dot x,$$

    其中 $\omega_0=\sqrt{g/l}$，$\Omega=\omega\sin\varphi$。

    **第二步（化为复方程）**：令 $q=x+\mathrm i y$（$\mathrm i$ 为虚数单位），其辐角以从 $x$ 转向 $y$ 为正、俯视为逆时针；把第一式加上 $\mathrm i$ 倍第二式，得

    $$\ddot q+2\mathrm i\Omega\dot q+\omega_0^2q=0.$$

    **第三步（分离慢进动）**：令 $q=\mathrm e^{-\mathrm i\Omega t}\tilde q$，代入得 $\ddot{\tilde q}+(\omega_0^2+\Omega^2)\tilde q=0$。因 $\Omega\ll\omega_0$，$\tilde q$ 描述固定在自身平面内的快速椭圆（或直线）小振动，而因子 $\mathrm e^{-\mathrm i\Omega t}$ 使整个振动图像以角速度 $\Omega$ 绕竖直轴转动。故摆动平面以 $\Omega=\omega\sin\varphi$ 进动；$\Omega>0$ 时方位角减小，对应北半球俯视顺时针。

    **结论**：进动角速度只含地球自转角速度的竖直分量 $\omega\sin\varphi$，与摆长、摆幅无关。$\square$

进动角速度只取地球角速度沿当地铅垂线的分量，因此与摆长、摆幅和摆动相位无关；在赤道 $\sin\varphi=0$，摆面不转；在极地 $|\sin\varphi|=1$，进动周期就是一个恒星日。摆的摆动周期 $2\pi\sqrt{l/g}$ 通常只有几秒到几十秒（见[小振动与简正模](oscillations.md)），远短于摆面的慢进动，所以能在同一桌面上同时观察到两个尺度迥异的转动。

## 例题

!!! example "例 4.1（自由落体的东偏估算）"
    在北纬 $40^\circ$ 处，一物体从高 $h=200\,\mathrm m$ 处无初速释放，取 $g=9.80\,\mathrm{m/s^2}$、$\omega=7.27\times10^{-5}\,\mathrm{rad/s}$。估算落地的东偏距离，并说明南偏需要保留到 $\omega$ 的什么阶。

??? note "解答"
    取定义 4.1 的地面系，规定 $x$ 向南、$y$ 向东、$z$ 向上为正。由定理 4.1，落地时间

    $$t_f=\sqrt{\frac{2h}{g}}=\sqrt{\frac{400}{9.80}}\approx6.39\,\mathrm s,$$

    东偏为

    $$y_f=\frac{\omega gt_f^3\cos\varphi}{3}=\frac{7.27\times10^{-5}\times9.80\times6.39^3\times0.7660}{3}\approx4.7\times10^{-2}\,\mathrm m.$$

    南偏项含 $\omega^2$：$x_f=\frac16\omega^2gt_f^4\sin\varphi\cos\varphi\approx7.1\times10^{-6}\,\mathrm m$，约为东偏的 $1.5\times10^{-4}$。因此只保留 $\omega$ 的一次项时 $x=0$，要看到南偏必须保留到 $\omega^2$。

!!! example "例 5.1（傅科摆的进动周期）"
    在北纬 $40^\circ$ 处有一台傅科摆。取地球自转角速度 $\omega=7.27\times10^{-5}\,\mathrm{rad/s}$，求摆面进动角速度、完整进动周期以及摆面转过 $90^\circ$ 所需的时间。

??? note "解答"
    取定义 5.1 的坐标系。由定理 5.1，

    $$\Omega=\omega\sin40^\circ=7.27\times10^{-5}\times0.6428\approx4.67\times10^{-5}\,\mathrm{rad/s}.$$

    完整进动周期为

    $$T_p=\frac{2\pi}{\Omega}=\frac{2\pi}{4.67\times10^{-5}}\approx1.34\times10^5\,\mathrm s.$$

    即约 $37.3$ 小时；转过 $90^\circ$ 需 $T_p/4\approx9.34$ 小时。北半球从上向下看为顺时针。

## 习题

1. 一圆盘以恒定角速度 $\omega$ 绕竖直轴转动，盘上沿半径开一光滑细槽。质量为 $m$ 的小球在槽内距轴 $a$ 处相对圆盘静止释放。求小球相对圆盘的运动方程 $r(t)$ 及槽对小球的侧向反力大小。
2. 在北纬 $\varphi$ 处，炮弹以初速 $v_0$、仰角 $\alpha$ 向东发射，忽略空气阻力。证明落地时炮弹相对发射点向南偏移 $s=\frac{4\omega v_0^3}{g^2}\sin^2\alpha\cos\alpha\sin\varphi$。

??? note "习题答案"
    **1.** 在随盘转动的系中，沿槽方向只剩离心惯性力，$m\ddot r=m\omega^2r$，即 $\ddot r=\omega^2r$。取 $r(0)=a$、$\dot r(0)=0$，解得 $r(t)=a\cosh(\omega t)$。槽的侧向反力平衡科氏惯性力，大小为 $N=2m\omega\dot r=2m\omega^2a\sinh(\omega t)$，方向沿槽的法向。

    **2.** 忽略自转时，飞行时间 $t_f=2v_0\sin\alpha/g$，东向速度 $v_E=v_0\cos\alpha$。由第 4 节的分量方程，北半球东向速度产生向南的加速度 $2\omega v_E\sin\varphi$，故南偏为

    $$s=\frac12(2\omega v_0\cos\alpha\sin\varphi)t_f^2=\frac{4\omega v_0^3}{g^2}\sin^2\alpha\cos\alpha\sin\varphi.$$

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：定点转动时在旋转系中写欧拉方程，正是本页方法的应用。
- [空间解析几何与向量代数](../../math/calculus/space-analytic-geometry.md)：本页用到的矢量积与矢量恒等式。
- [物理](../index.md)：本模块的总入口与阅读顺序。
