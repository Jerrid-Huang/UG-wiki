# 非惯性系动力学

在惯性系中，牛顿第二定律把加速度与真实的力直接联系起来；一旦观察者站在加速的车厢或自转的地球上，质点相对观察者的加速度就不再满足这一形式。解决办法是把动系的牵连加速度与科氏加速度折算成惯性力，使相对运动的方程重新具有牛顿第二定律的外形。本页建立相对运动微分方程，分解牵连惯性力与科氏惯性力，讨论相对平衡、地球自转的力学效应和傅科摆的进动。

!!! tip "前置与后续"
    - 前置：[点的运动学与刚体运动学](kinematics.md) 中的速度、加速度合成公式；[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 中的牛顿第二定律与惯性系概念。
    - 后续：[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 用广义势处理惯性力；[小振动与简正模](oscillations.md) 处理加速系中的受迫振动；[变质量体动力学与陀螺近似理论](variable-mass-gyroscope.md) 的陀螺效应在旋转参考系中描述。

## 1. 相对运动微分方程

设惯性系 $Oxyz$ 为定系，动系 $O'x'y'z'$ 以角速度 $\boldsymbol\omega(t)$ 相对定系转动，原点 $O'$ 的位置由 $\boldsymbol r_0(t)$ 给出。质点相对定系的加速度为 $\boldsymbol a$，相对动系的加速度为 $\boldsymbol a_r$。运动学给出的加速度合成公式把 $\boldsymbol a$ 分成牵连、相对与科氏三部分，这正是动力学方程改写的起点。

!!! abstract "定义 1.1（定系、动系与三类加速度）"
    取惯性系为定系，相对它运动的系为动系；质点相对定系与动系的位矢为 $\boldsymbol r$ 与 $\boldsymbol r'$，满足 $\boldsymbol r=\boldsymbol r_0+\boldsymbol r'$。质点相对动系的速度与加速度记作 $\boldsymbol v_r,\boldsymbol a_r$。动系上与该质点瞬时重合的点的加速度称为**牵连加速度** $\boldsymbol a_e$，并有

    $$\boldsymbol a=\boldsymbol a_e+\boldsymbol a_r+\boldsymbol a_k,\qquad \boldsymbol a_k=2\boldsymbol\omega\times\boldsymbol v_r,$$

    $$\boldsymbol a_e=\boldsymbol a_0+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')+\dot{\boldsymbol\omega}\times\boldsymbol r',$$

    其中 $\boldsymbol a_0=\ddot{\boldsymbol r}_0$，$\boldsymbol a_k$ 称为**科氏加速度**。

!!! abstract "定理 1.1（相对运动微分方程）"
    设质点质量为 $m$，所受主动力与约束反力分别为 $\boldsymbol F,\boldsymbol N$，则

    $$m\boldsymbol a_r=\boldsymbol F+\boldsymbol N+\boldsymbol S_e+\boldsymbol S_k,$$

    其中 $\boldsymbol S_e=-m\boldsymbol a_e$ 称为**牵连惯性力**，$\boldsymbol S_k=-m\boldsymbol a_k=-2m\boldsymbol\omega\times\boldsymbol v_r$ 称为**科氏惯性力**（科里奥利力）。

??? note "证明"
    **要证**：$m\boldsymbol a_r=\boldsymbol F+\boldsymbol N+\boldsymbol S_e+\boldsymbol S_k$。

    **已知**：（i）惯性系中牛顿第二定律 $m\boldsymbol a=\boldsymbol F+\boldsymbol N$；（ii）加速度合成公式 $\boldsymbol a=\boldsymbol a_e+\boldsymbol a_r+\boldsymbol a_k$（定义 1.1）；（iii）$\boldsymbol S_e=-m\boldsymbol a_e$，$\boldsymbol S_k=-m\boldsymbol a_k$。

    **第一步（代入合成公式）**：由（ii）把（i）的左边写成 $m(\boldsymbol a_e+\boldsymbol a_r+\boldsymbol a_k)$，得 $m(\boldsymbol a_e+\boldsymbol a_r+\boldsymbol a_k)=\boldsymbol F+\boldsymbol N$。

    **第二步（移项）**：把含 $\boldsymbol a_e,\boldsymbol a_k$ 的项移到右端，得 $m\boldsymbol a_r=\boldsymbol F+\boldsymbol N-m\boldsymbol a_e-m\boldsymbol a_k$。

    **第三步（代入惯性力定义）**：由（iii），右端后两项即 $\boldsymbol S_e+\boldsymbol S_k$。

    **结论**：在动系中补上牵连惯性力与科氏惯性力后，相对运动方程仍呈牛顿第二定律的形式。$\square$

若动系作匀速直线运动，则 $\boldsymbol a_e=\boldsymbol a_k=\boldsymbol0$，两个惯性力全为零，动系本身也是惯性系；若动系只作平动，则 $\boldsymbol a_k=0$，只剩牵连惯性力。质点相对动系静止（$\boldsymbol v_r=0$）时科氏惯性力消失；相对加速度为零的情形见相对平衡。方程沿动系三个坐标轴投影后，求解方式与惯性系中的牛顿方程完全相同。

## 2. 惯性力的分解

惯性力的大小和方向完全由动系的运动决定。把牵连加速度的三项分开，可以看清平动、转动和角加速度各自的贡献，也可以看清为什么离心惯性力总指向转轴之外。

!!! abstract "定理 2.1（牵连惯性力的分解）"
    由定义 1.1 的 $\boldsymbol a_e$，

    $$\boldsymbol S_e=-m\boldsymbol a_0-m\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')-m\dot{\boldsymbol\omega}\times\boldsymbol r'.$$

    三项依次称为**平动惯性力**、**离心惯性力**与**欧拉惯性力**。当动系绕固定轴匀速转动时 $\boldsymbol a_0=\boldsymbol0$、$\dot{\boldsymbol\omega}=\boldsymbol0$，只剩

    $$\boldsymbol S_e^{\text{离}}=-m\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')=m\omega^2\boldsymbol r'_\perp,$$

    其中 $\boldsymbol r'_\perp$ 是 $\boldsymbol r'$ 垂直于转轴的分量，方向背离转轴。科氏惯性力为 $\boldsymbol S_k=-2m\boldsymbol\omega\times\boldsymbol v_r$，方向垂直于 $\boldsymbol v_r$。

??? note "推导"
    **要证**：分解式以及匀速定轴转动时 $\boldsymbol S_e^{\text{离}}=m\omega^2\boldsymbol r'_\perp$。

    **已知**：（i）$\boldsymbol a_e=\boldsymbol a_0+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')+\dot{\boldsymbol\omega}\times\boldsymbol r'$（定义 1.1）；（ii）$\boldsymbol S_e=-m\boldsymbol a_e$；（iii）矢量恒等式 $\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')=\boldsymbol\omega(\boldsymbol\omega\cdot\boldsymbol r')-\omega^2\boldsymbol r'$。

    **第一步（乘 $-m$）**：由（i）（ii）直接得三条分解式。匀速定轴转动时 $\boldsymbol a_0=\boldsymbol0$、$\dot{\boldsymbol\omega}=\boldsymbol0$，且 $\boldsymbol\omega$ 沿转轴，故只剩中间一项。

    **第二步（化为垂直分量）**：由（iii），离心项的加速度部分为 $-m\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r')=m[\omega^2\boldsymbol r'-\boldsymbol\omega(\boldsymbol\omega\cdot\boldsymbol r')]=m\omega^2\boldsymbol r'_\perp$，其中 $\boldsymbol r'_\perp=\boldsymbol r'-(\boldsymbol r'\cdot\hat{\boldsymbol\omega})\hat{\boldsymbol\omega}$。此式不含沿轴分量，且方向与 $\boldsymbol r'_\perp$ 相同，即从转轴向外。

    **结论**：离心惯性力沿轴向外，大小为 $m\omega^2r_\perp$；欧拉惯性力只在角速度变化时出现。$\square$

惯性力是为在非惯性系中保持牛顿定律形式而引入的假想力：找不到具体的施力物体，没有反作用力，也不满足牛顿第三定律。它随参考系的选择而改变：在地面观察者看来，加速车厢中悬摆的偏转来自绳的真实作用力；在车厢观察者看来，则是挂球受到水平惯性力所致。两种描述各自成立，关键在于明确所选参考系。科氏惯性力与相对速度垂直，对相对运动不做功；离心惯性力在匀速转动时可由势 $-\frac12m\omega^2r_\perp^2$ 导出。

## 3. 相对平衡与旋转液面

当质点相对动系静止或作匀速直线运动时，相对加速度为零，动力学问题退化为静力学问题：只需把真实力与惯性力一起代入平衡方程。旋转液体表面的形状就是这一原理的典型应用。

!!! abstract "定义 3.1（相对平衡与相对静止）"
    若质点相对动系的加速度 $\boldsymbol a_r=\boldsymbol0$，称**相对平衡**，此时

    $$\boldsymbol F+\boldsymbol N+\boldsymbol S_e+\boldsymbol S_k=\boldsymbol0.$$

    若同时 $\boldsymbol v_r=\boldsymbol0$，则 $\boldsymbol S_k=\boldsymbol0$，称为**相对静止**，平衡条件化为 $\boldsymbol F+\boldsymbol N+\boldsymbol S_e=\boldsymbol0$；此时质点的绝对加速度等于动系上重合点的加速度 $\boldsymbol a_e$。

!!! abstract "定理 3.1（旋转液面的形状）"
    圆柱形容器绕竖直轴以恒定角速度 $\omega$ 转动，液体随之相对静止。取 $z$ 轴竖直向上、$r$ 为到转轴的水平距离，则自由液面是旋转抛物面

    $$z=\frac{\omega^2r^2}{2g}+C,$$

    半径 $R$ 处与轴心处的液面高度差为 $\Delta h=\omega^2R^2/(2g)$。

??? note "推导"
    **要证**：自由液面方程 $z=\omega^2r^2/(2g)+C$。

    **已知**：（i）液体在转动系中相对静止，$\boldsymbol a_r=\boldsymbol v_r=\boldsymbol0$；（ii）在相对静止的流体中，压力梯度与单位体积的有效体力平衡，单位质量所受有效体力为 $-g\hat{\boldsymbol e}_z+\omega^2r\hat{\boldsymbol e}_r$；（iii）自由液面是等压面。

    **第一步（写压力微分）**：由（ii），静力平衡给出 $\nabla p=\rho(-g\hat{\boldsymbol e}_z+\omega^2r\hat{\boldsymbol e}_r)$；在柱坐标下 $p$ 只依赖 $r,z$，于是 $\mathrm dp=\rho(-g\,\mathrm dz+\omega^2r\,\mathrm dr)$。

    **第二步（令压力不变）**：由（iii）沿自由液面 $\mathrm dp=0$，故 $-g\,\mathrm dz+\omega^2r\,\mathrm dr=0$，即 $\mathrm dz/\mathrm dr=\omega^2r/g$。

    **第三步（积分）**：积分得 $z=\omega^2r^2/(2g)+C$；取 $r=0$ 处 $z=C$，则半径 $R$ 处高出轴心 $\Delta h=\omega^2R^2/(2g)$。

    **结论**：液面是旋转抛物面，离心惯性力使边缘升高。$\square$

这一抛物面在子午面内的截线 $z=\omega^2r^2/(2g)+C$，与旋转细管中处处相对静止的曲线形状相同（见例 3.1），因为两者都是有效重力场的等势面。若动系作匀加速平动，相对静止的判据同样给出等效重力场：悬摆平衡位置、液面倾角等都可以用一条「有效重力垂直于自由面」的规则统一处理。

## 4. 地球自转与有效重力

工程计算常把地球当作惯性系；地球自转的角速度虽然只有 $7.27\times10^{-5}\,\mathrm{rad/s}$，但它产生的离心惯性力会改变重力加速度的大小和方向，也会让长距离运动产生可观测的偏转。先看静止物体的有效重力。

!!! abstract "定义 4.1（有效重力）"
    在地球固连系中，静止物体受地球引力 $\boldsymbol F$ 与牵连惯性力 $\boldsymbol S_e$，合力 $\boldsymbol P=\boldsymbol F+\boldsymbol S_e$ 称为**有效重力**，其大小记为 $P=mg$，方向就是当地铅垂线的方向。

!!! abstract "定理 4.1（有效重力的偏角与纬度依赖）"
    设地球半径为 $R$、自转角速度为 $\omega$、纬度为 $\varphi$，把地球近似为球体。有效重力与地球半径的夹角 $\lambda$ 满足

    $$\sin\lambda=\frac{R\omega^2}{2g}\sin2\varphi,$$

    在 $\varphi=45^\circ$ 时取最大值。忽略 $\lambda$ 的高阶小量时，

    $$g=g_0+R\omega^2\sin^2\varphi,$$

    其中 $g_0$ 是赤道处的重力加速度。

??? note "推导"
    **要证**：$\sin\lambda=\frac{R\omega^2}{2g}\sin2\varphi$ 与 $g=g_0+R\omega^2\sin^2\varphi$。

    **已知**：（i）$\boldsymbol P=\boldsymbol F+\boldsymbol S_e$（定义 4.1）；（ii）$S_e=mR\omega^2\cos\varphi$，方向垂直转轴并背离转轴；（iii）正弦定理与 $g=P/m$。

    **第一步（正弦定理求偏角）**：在由 $\boldsymbol F,\boldsymbol S_e,\boldsymbol P$ 构成的三角形中，$\boldsymbol S_e$ 的对角为 $\lambda$，$\boldsymbol P$ 的对角为 $\varphi$，故 $S_e/\sin\lambda=P/\sin\varphi$，即

    $$\sin\lambda=\frac{S_e\sin\varphi}{P}=\frac{R\omega^2\sin\varphi\cos\varphi}{g}=\frac{R\omega^2}{2g}\sin2\varphi.$$

    当 $\sin2\varphi=1$ 即 $\varphi=45^\circ$ 时 $\lambda$ 最大。

    **第二步（用 $\boldsymbol P$ 表示引力）**：同一三角形中 $F/\sin(\varphi+\lambda)=P/\sin\varphi$，故

    $$F=P\frac{\sin(\varphi+\lambda)}{\sin\varphi}=P\left(\cos\lambda+\frac{R\omega^2}{g}\cos^2\varphi\right).$$

    因 $\lambda\le0.098^\circ$，取 $\cos\lambda\approx1$，得 $F\approx P(1+R\omega^2\cos^2\varphi/g)$。

    **第三步（球体近似消去引力）**：在赤道 $\varphi=0$ 处记 $g=g_0$，上式给出 $F=mg_0(1+R\omega^2/g_0)$。若地球是球体，$F$ 不随纬度改变，于是 $mg(1+R\omega^2\cos^2\varphi/g)=mg_0(1+R\omega^2/g_0)$，即 $g+R\omega^2\cos^2\varphi=g_0+R\omega^2$，整理得 $g=g_0+R\omega^2\sin^2\varphi$。

    **结论**：纬度越高重力加速度越大；偏角 $\lambda$ 在 $45^\circ$ 附近最大。$\square$

取 $R=6370\,\mathrm{km}$、$\omega=7.27\times10^{-5}\,\mathrm{rad/s}$ 与 $g\approx9.8\,\mathrm{m/s^2}$，可算得 $R\omega^2\approx0.0337\,\mathrm{m/s^2}$、$R\omega^2/g\approx1/290$、$\lambda_{\max}\approx0.098^\circ\approx5'54''$。球体模型只给出赤道到极地约 $0.034\,\mathrm{m/s^2}$ 的变化；实际地球的扁率还贡献了额外的纬度项，常用拟合式（$g$ 的单位为 $\mathrm{cm/s^2}$）为

$$g=978.03\left(1+0.0052884\sin^2\varphi-0.0000059\sin^2(2\varphi)\right),$$

它给出赤道约 $978.03$、极地约 $983.20$，而 $45^\circ$ 附近约 $980.62$。日常力学问题中这个变化很小，常把 $g$ 当作常量；研究长距离运动时则必须保留科氏惯性力。

## 5. 落体东偏与抛体偏转

在地面参考系中，离心惯性力已经并入有效重力，剩下的是科氏惯性力。因为 $\omega$ 很小，通常把科氏惯性力当作微扰：先求无自转时的轨道，再沿轨道积分一次修正量。

!!! abstract "定义 5.1（地球固连系的局部坐标与相对运动方程）"
    在北纬 $\varphi$ 处取固连于地面的右手系 $Oxyz$：$x$ 轴沿经线指向南方，$y$ 轴沿纬线指向东方，$z$ 轴竖直向上。地球自转角速度在此系中为

    $$\boldsymbol\omega=-\omega\cos\varphi\,\hat{\boldsymbol e}_x+\omega\sin\varphi\,\hat{\boldsymbol e}_z.$$

    把离心惯性力并入有效重力 $m\boldsymbol g$ 后，质点的相对运动方程是

    $$m\boldsymbol a_r=m\boldsymbol g+\boldsymbol F+\boldsymbol N-2m\boldsymbol\omega\times\boldsymbol v_r.$$

!!! abstract "定理 5.1（自由落体的东偏）"
    在北纬 $\varphi$ 处从高度 $h$ 无初速释放质点，忽略空气阻力，保留到 $\omega$ 的一次项时

    $$x=0,\qquad y=\frac{1}{3}\omega gt^3\cos\varphi,\qquad z=h-\frac{1}{2}gt^2,$$

    落地点相对释放点铅垂线的东偏为

    $$y_f=\frac{\omega\cos\varphi}{3}\sqrt{\frac{8h^3}{g}},\qquad T=\sqrt{\frac{2h}{g}}.$$

    保留到 $\omega^2$ 时还出现向南的偏移 $x=\frac{1}{6}\omega^2gt^4\sin\varphi\cos\varphi$。

??? note "推导"
    **要证**：上述近似解与落点东偏公式。

    **已知**：（i）定义 5.1 的方程，且 $\boldsymbol F=\boldsymbol N=\boldsymbol0$、$\boldsymbol g=-g\hat{\boldsymbol e}_z$；（ii）$\boldsymbol v_r=(\dot x,\dot y,\dot z)$；（iii）$\omega$ 是一阶小量，采用逐次逼近：先令 $\omega=0$ 求零阶解，再代回右端求一阶修正。

    **第一步（写出分量方程）**：由定义 5.1 的 $\boldsymbol\omega$ 分量与 $\boldsymbol S_k=-2m\boldsymbol\omega\times\boldsymbol v_r$，得

    $$\ddot x=2\omega\dot y\sin\varphi,\qquad \ddot y=-2\omega(\dot x\sin\varphi+\dot z\cos\varphi),\qquad \ddot z=-g+2\omega\dot y\cos\varphi.$$

    初始条件为 $x=y=0$、$z=h$、$\dot x=\dot y=\dot z=0$。

    **第二步（零阶解）**：令 $\omega=0$，三式变为 $\ddot x=\ddot y=0$、$\ddot z=-g$，积分得 $x=y=0$、$\dot z=-gt$、$z=h-\frac{1}{2}gt^2$。

    **第三步（一阶修正）**：把零阶解代回第一步的右端并保留一阶项，得 $\ddot x=0$、$\ddot y=2\omega gt\cos\varphi$、$\ddot z=-g$。再积分并利用零初值，得 $x=0$、$\dot y=\omega gt^2\cos\varphi$、$y=\frac{1}{3}\omega gt^3\cos\varphi$，以及原来的 $z$。再把一阶的 $\dot y=\omega gt^2\cos\varphi$ 代回第一式并积分两次，得 $x=\frac16\omega^2gt^4\sin\varphi\cos\varphi$。令 $z=0$ 得落地时间 $T=\sqrt{2h/g}$，代入 $y$ 即得 $y_f$。

    **结论**：落体向东偏；南偏是 $\omega^2$ 阶效应，比东偏小约两个数量级。$\square$

北半球水平运动也受科氏惯性力：由定义 5.1 的分量，东向速度 $v_E=\dot y$ 产生向南的加速度 $2\omega v_E\sin\varphi$，北向速度 $v_N=-\dot x$ 产生向东的加速度 $2\omega v_N\sin\varphi$，向上速度 $v_U=\dot z$ 产生向西的加速度 $2\omega v_U\cos\varphi$。因此炮弹在北半球水平运动时总是向运动方向的右侧偏转；在南半球 $\sin\varphi<0$，偏向相反。飞行时间为 $T$ 时，恒定水平速度 $v_E$ 造成的南偏量为 $\omega v_ET^2\sin\varphi$。

## 6. 傅科摆的进动

傅科摆是悬挂点固定、摆长很长而摆幅很小的单摆。若地球不自转，摆面在惯性空间中固定；一旦摆面相对地面缓慢旋转，就直接显示出地球自转。

!!! abstract "定义 6.1（傅科摆的坐标与近似）"
    在纬度 $\varphi$ 处取固连于地球的坐标系：原点 $O$ 在悬挂点，$z$ 轴竖直向下，$x$ 轴指向东方，$y$ 轴指向南方。摆长 $l$ 很大、摆幅很小，忽略 $z$ 方向运动并对 $\omega$ 的一次项严格线性化。

!!! abstract "定理 6.1（傅科摆摆面的进动）"
    在忽略高阶小量的近似下，摆面的方位角以恒定角速度转动：

    $$\Omega=\omega\sin\varphi,\qquad T_p=\frac{2\pi}{\omega|\sin\varphi|}.$$

    北半球从上向下看摆面顺时针旋转；南半球逆时针旋转；赤道处不旋转，极地处进动周期等于恒星日。

??? note "证明"
    **要证**：摆面方位角满足 $\dot\theta=\omega\sin\varphi$。

    **已知**：（i）定义 6.1 的坐标与近似；（ii）小幅近似下 $z\approx l$、$x,y,\dot x,\dot y$ 均为一阶小量，$z$ 方向方程给出张力 $N=mg-2m\omega\dot x\cos\varphi$；（iii）$\boldsymbol S_k=-2m\boldsymbol\omega\times\boldsymbol v_r$。

    **第一步（写出小振动方程）**：该坐标系中 $\boldsymbol\omega=-\omega\cos\varphi\,\hat{\boldsymbol e}_y-\omega\sin\varphi\,\hat{\boldsymbol e}_z$，科氏惯性力的水平分量为 $S_{kx}=-2m\omega\dot y\sin\varphi$、$S_{ky}=2m\omega\dot x\sin\varphi$（均保留一阶）。把 $N\approx mg$ 代入并略去 $\omega\dot x\,x$、$\omega\dot x\,y$ 等三阶小量，得

    $$\ddot x=-\frac{g}{l}x-2\omega\dot y\sin\varphi,\qquad \ddot y=-\frac{g}{l}y+2\omega\dot x\sin\varphi.$$

    **第二步（构造角动量型关系）**：第二式乘 $x$ 减第一式乘 $y$，得

    $$x\ddot y-y\ddot x=2\omega\sin\varphi\,(x\dot x+y\dot y).$$

    由 $2(x\dot x+y\dot y)=\mathrm d\rho^2/\mathrm dt$ 及 $x\ddot y-y\ddot x=\mathrm d(x\dot y-y\dot x)/\mathrm dt$，上式化为 $\mathrm d(x\dot y-y\dot x)/\mathrm dt=\omega\sin\varphi\,\mathrm d\rho^2/\mathrm dt$。

    **第三步（化为方位角）**：取 $x=\rho\cos\theta$、$y=\rho\sin\theta$，则 $x\dot y-y\dot x=\rho^2\dot\theta$，于是 $\mathrm d(\rho^2\dot\theta)/\mathrm dt=\omega\sin\varphi\,\mathrm d\rho^2/\mathrm dt$，积分得 $\rho^2\dot\theta=\omega\sin\varphi\,\rho^2+C$。摆开始时位于某一竖直平面内偏离平衡位置最远处且速度为零，则 $\dot\theta(0)=0$、$\rho(0)\ne0$，故 $C=0$；在 $\rho\ne0$ 处除以 $\rho^2$ 得 $\dot\theta=\omega\sin\varphi$。

    **结论**：摆面以角速度 $\omega\sin\varphi$ 匀速进动；$\theta$ 从 $x$（东）向 $y$（南）量，北半球 $\dot\theta>0$ 对应从上向下看的顺时针方向。$\square$

进动角速度只取地球角速度沿当地铅垂线的分量，因此与摆长、摆幅和摆动相位无关；在赤道 $\sin\varphi=0$，摆面不转；在极地 $|\sin\varphi|=1$，进动周期就是一个恒星日。傅科摆的摆动本身周期 $2\pi\sqrt{l/g}$ 通常只有几秒到十几秒，远短于摆面的慢进动，所以能在同一桌面上同时观察到两个尺度完全不同的转动。

## 例题

!!! example "例 3.1（旋转细管中的随遇平衡）"
    一光滑细管弯成曲线 $y=f(x)$，放在竖直平面内绕竖直的 $y$ 轴以恒定角速度 $\omega$ 转动。质量为 $m$ 的小球可在管内滑动。要使小球在管内任意位置都能相对静止，求曲线方程及管壁对小球的法向反力大小（设曲线过原点）。

??? note "解答"
    在随管转动的系中，小球相对静止，$\boldsymbol a_r=\boldsymbol v_r=0$，故 $\boldsymbol S_k=0$，只有重力 $\boldsymbol P=(0,-mg)$ 与离心惯性力 $\boldsymbol S_e=(m\omega^2x,0)$，以及管壁法向反力 $\boldsymbol N$。切线方向受力为零，沿切线矢量 $(1,f')$ 投影得 $-mg f'+m\omega^2x=0$，故 $f'(x)=\omega^2x/g$；由 $f(0)=0$ 积分得

    $$f(x)=\frac{\omega^2x^2}{2g}.$$

    法向反力由垂直切线方向的平衡给出：$N_x=-m\omega^2x$、$N_y=mg$，大小为 $N=m\sqrt{g^2+\omega^4x^2}$。这正是定理 3.1 的旋转抛物面在子午面内的截线。

!!! example "例 5.1（落体东偏估算）"
    在北纬 $40^\circ$ 处，一物体从高 $h=200\,\mathrm m$ 处无初速释放，取 $g=9.80\,\mathrm{m/s^2}$。估算落地的东偏距离；并说明若要看到南偏需要保留到 $\omega$ 的什么阶。

??? note "解答"
    由定理 5.1，落地时间 $T=\sqrt{2h/g}=\sqrt{400/9.80}\approx6.39\,\mathrm s$，东偏为

    $$y_f=\frac{\omega gT^3\cos\varphi}{3}=\frac{7.27\times10^{-5}\times9.80\times6.39^3\times0.7660}{3}\approx4.7\,\mathrm{cm}.$$

    南偏项含 $\omega^2$，约为 $x_f=\frac16\omega^2gT^4\sin\varphi\cos\varphi\approx7\times10^{-4}\,\mathrm{cm}$，比东偏小两个数量级。因此观察落体的南偏必须保留到 $\omega$ 的二次项；若只保留一次项，这条轨迹就落在南北子午面内。

!!! example "例 6.1（傅科摆的进动周期）"
    在北纬 $40^\circ$ 处有一台傅科摆。求摆面进动的角速度、完整进动周期以及摆面转过 $90^\circ$ 所需的时间。

??? note "解答"
    由定理 6.1，进动角速度为 $\Omega=\omega\sin\varphi$。取地球自转角速度 $\omega=2\pi/(24\,\mathrm h)$，完整进动周期为

    $$T_p=\frac{2\pi}{\omega\sin\varphi}=\frac{24\,\mathrm h}{\sin40^\circ}\approx\frac{24}{0.6428}\approx37.3\,\mathrm h,$$

    摆面转过 $90^\circ$ 需 $T_p/4\approx9.33\,\mathrm h$。北半球从上向下看为顺时针旋转。若用恒星日 $23\,\mathrm h\,56\,\mathrm{min}$，所得周期约为 $37.2\,\mathrm h$。

## 习题

1. 一平板以恒定加速度 $a<g$ 竖直向下运动，板上悬一长为 $l$ 的单摆。求摆的微振动周期。
2. 一圆盘以恒定角速度 $\omega$ 绕竖直轴转动，盘上沿半径开一光滑细槽。质量为 $m$ 的小球在槽内距轴 $a$ 处相对圆盘静止释放。求小球相对圆盘的运动方程 $r(t)$ 及槽对小球的侧向反力大小。
3. 在北纬 $\varphi$ 处，炮弹以初速 $v_0$、仰角 $\alpha$ 向东发射，忽略空气阻力。证明落地时炮弹相对发射点向南偏移

   $s=\frac{4\omega v_0^3}{g^2}\sin^2\alpha\cos\alpha\sin\varphi.$

??? note "习题答案"
    **1.** 在随平板向下加速的平动系中，牵连惯性力为向上的 $ma$，有效重力为 $m(g-a)$ 向下。单摆的小振动方程为 $\ddot\theta+\frac{g-a}{l}\theta=0$，故周期 $T=2\pi\sqrt{l/(g-a)}$。若 $a\ge g$，等效重力反向，铅垂平衡位置失稳。

    **2.** 在随盘转动的系中，沿槽方向只剩离心惯性力，$m\ddot r=m\omega^2r$，即 $\ddot r=\omega^2r$。取 $r(0)=a$、$\dot r(0)=0$，解得 $r(t)=a\cosh(\omega t)$。侧向反力用于平衡科氏惯性力，其大小为 $N=2m\omega\dot r=2m\omega^2a\sinh(\omega t)$，方向沿槽的法向。

    **3.** 忽略自转时，飞行时间 $T=2v_0\sin\alpha/g$，东向速度 $v_E=v_0\cos\alpha$。由定义 5.1 中的科氏惯性力分量，东向速度在北半球产生向南的加速度 $2\omega v_E\sin\varphi$，故南偏量为

    $$s=\frac12(2\omega v_0\cos\alpha\sin\varphi)\left(\frac{2v_0\sin\alpha}{g}\right)^2=\frac{4\omega v_0^3}{g^2}\sin^2\alpha\cos\alpha\sin\varphi.$$

## 相关页面

- [点的运动学与刚体运动学](kinematics.md)：速度与加速度合成，定义了牵连、相对和科氏加速度，是本页方程的运动学基础。
- [动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)：惯性系中的牛顿第二定律、动量定理与质心运动定理。
- [刚体运动学与定点转动](rigid-body.md)：定点转动时在本体系中写欧拉方程，正是本页方法的应用。
- [小振动与简正模](oscillations.md)：加速参考系中的等效重力会改变振动频率，见习题 1。
- [中心力场与开普勒问题](central-force.md)：旋转参考系中的离心惯性力与离心势垒同源。
- [流体力学](fluid-mechanics.md)：旋转液面、静压分布与有效重力场。
- [物理](../index.md)：本模块的总入口与阅读顺序。
