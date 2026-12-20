# 变质量体动力学与陀螺近似理论

火箭喷出燃气时质量不断减小，高速旋转的陀螺被迫改变自转轴方向时又会对支撑物施加反作用力矩。本页用同一套动量语言处理这两类问题：先由质点系动量定理导出含质量变化率的运动方程与火箭的速度公式，再在自转角速度远大于进动角速度的条件下建立陀螺近似理论，说明定向性、进动与陀螺力矩。精确的定点转动方程与对称陀螺的严格解见[刚体运动学与定点转动](rigid-body.md)，本页只取它的高速自转极限。

!!! tip "前置与后续"
    - 前置：[动力学基本定理](dynamics-theorems.md) 中的动量定理与动量矩定理，[刚体运动学与定点转动](rigid-body.md) 中的转动惯量、极转动惯量与定点转动的角动量。
    - 后续：[非惯性系与相对运动](non-inertial.md) 用惯性力处理动量矩的变化，[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 把欧拉角作为广义坐标，可作陀螺的精确分析。

## 1. 变质量体与密歇尔斯基方程

变质量体不是质量在创生或消失，而是所跟踪的那一部分物质在某一瞬时前后发生了变化：有质量并入或有质量分出。把进入或离开的部分当作质点系中的微粒，对整体使用动量定理，就能把质量流的影响写成一项附加力。

!!! abstract "定义 1.1（变质量质点）"
    质量 $M(t)$ 随时间连续变化的质点称**变质量质点**，$\dot M=\mathrm dM/\mathrm dt>0$ 表示有质量并入，$\dot M<0$ 表示有质量分出。设质点在 $t$ 时刻的速度为 $\boldsymbol v$，即将并入（或分出后立即离开）的微小质量 $\mathrm dM$ 的绝对速度为 $\boldsymbol u$，称 $\boldsymbol v_r=\boldsymbol u-\boldsymbol v$ 为微粒相对变质量体的速度。把物体视为质点、不计其形状与质心位置的变化，在转动效应可以忽略时是合理的简化。

!!! abstract "定理 1.1（密歇尔斯基方程）"
    对变质量质点，设 $\boldsymbol F$ 为作用在变质量质点**和**即将并入（或分出）的微小质量上所有外力的主矢，则

    $$\frac{\mathrm d}{\mathrm dt}(M\boldsymbol v)-\boldsymbol u\frac{\mathrm dM}{\mathrm dt}=\boldsymbol F,$$

    等价地

    $$M\frac{\mathrm d\boldsymbol v}{\mathrm dt}=\boldsymbol F+(\boldsymbol u-\boldsymbol v)\frac{\mathrm dM}{\mathrm dt}=\boldsymbol F+\boldsymbol\Phi,\qquad \boldsymbol\Phi=\boldsymbol v_r\frac{\mathrm dM}{\mathrm dt}.$$

    称 $\boldsymbol\Phi$ 为**推力项**（反推力）。当并入前的微粒绝对速度为零（$\boldsymbol u=0$）时，第一式退化为 $\frac{\mathrm d}{\mathrm dt}(M\boldsymbol v)=\boldsymbol F$。

??? note "证明"
    **要证**：$\frac{\mathrm d}{\mathrm dt}(M\boldsymbol v)-\boldsymbol u\frac{\mathrm dM}{\mathrm dt}=\boldsymbol F$ 及第二式。

    **已知**：（i）$t$ 时刻变质量体质量为 $M$、速度为 $\boldsymbol v$，待并入（或分出）的微粒质量为 $\mathrm dM$、绝对速度为 $\boldsymbol u$；（ii）$t+\mathrm dt$ 时刻过程完成，变质量体质量为 $M+\mathrm dM$、速度为 $\boldsymbol v+\mathrm d\boldsymbol v$；（iii）质点系动量定理的微分形式 $\mathrm d\boldsymbol P=\boldsymbol F\,\mathrm dt$，$\boldsymbol F$ 为该质点系（变质量体与微粒全体）上所有外力的主矢；（iv）略去二阶小量 $\mathrm dM\,\mathrm d\boldsymbol v$。

    **第一步（写出前后动量）**：在 $t$ 时刻，系统动量为 $M\boldsymbol v+\boldsymbol u\,\mathrm dM$；在 $t+\mathrm dt$ 时刻为 $(M+\mathrm dM)(\boldsymbol v+\mathrm d\boldsymbol v)$。

    **第二步（作差并保留一阶小量）**：由（iv）得动量增量

    $$\mathrm d\boldsymbol P=M\,\mathrm d\boldsymbol v+(\boldsymbol v-\boldsymbol u)\mathrm dM,$$

    再由（iii）得 $M\,\mathrm d\boldsymbol v+(\boldsymbol v-\boldsymbol u)\mathrm dM=\boldsymbol F\,\mathrm dt$。

    **第三步（整理成两种形式）**：两边除以 $\mathrm dt$，并把 $M\dot{\boldsymbol v}+\dot M\boldsymbol v$ 合并为 $\frac{\mathrm d}{\mathrm dt}(M\boldsymbol v)$，即得第一式；移项得 $M\frac{\mathrm d\boldsymbol v}{\mathrm dt}=\boldsymbol F+(\boldsymbol u-\boldsymbol v)\dot M$，即第二式。

    **结论**：质量变化对运动的影响全部集中在推力项 $\boldsymbol\Phi=(\boldsymbol u-\boldsymbol v)\dot M$ 中。$\square$

推力项并不总是「推」。当 $\dot M>0$ 时 $\boldsymbol\Phi$ 与 $\boldsymbol v_r$ 同向，是并入微粒对变质量体的附加作用；当 $\dot M<0$ 时 $\boldsymbol\Phi$ 与 $\boldsymbol v_r$ 反向。火箭向后喷气，微粒相对速度向后而 $\dot M<0$，故 $\boldsymbol\Phi$ 向前，是真推力；若把静止的绳子不断提起，微粒并入时 $\boldsymbol u=0$、$\boldsymbol v_r=-\boldsymbol v$ 而 $\dot M>0$，$\boldsymbol\Phi$ 向下，反而表现为制动力。

## 2. 火箭运动与齐奥尔科夫斯基公式

火箭靠向后高速喷出燃气获得向前的推力，质量随燃料消耗而减小，是最典型的变质量体。先忽略重力、空气阻力与喷口压力，且设喷气相对速度大小不变，运动方程可以直接积分。

!!! abstract "定理 2.1（齐奥尔科夫斯基公式）"
    设火箭不受外力，喷出气体相对火箭的速度大小为 $v_r$、方向与火箭速度相反且保持常量。记初始质量为 $M_0$、初速度为 $v_0$，经过时间 $t$ 后质量为 $M$（$M<M_0$）、速度为 $v$，则沿运动方向

    $$v=v_0+v_r\ln\frac{M_0}{M}.$$

    燃料耗尽时 $M=M_s$，令 $v_0=0$ 得**特征速度** $v_s=v_r\ln(M_0/M_s)$。

??? note "推导"
    **要证**：$v=v_0+v_r\ln(M_0/M)$。

    **已知**：（i）定理 1.1 的方程 $M\frac{\mathrm d\boldsymbol v}{\mathrm dt}=\boldsymbol F+\boldsymbol v_r\dot M$；（ii）外力 $\boldsymbol F=0$；（iii）取沿火箭运动方向为正的一维坐标 $v$，喷气相对速度沿负方向，$\boldsymbol v_r$ 在该轴上的分量为 $-v_r$；（iv）$\dot M<0$，$M$ 从 $M_0$ 降到 $M$。

    **第一步（写出投影方程）**：由（i）（ii）（iii）得 $M\frac{\mathrm dv}{\mathrm dt}=(-v_r)\frac{\mathrm dM}{\mathrm dt}$，即 $\mathrm dv=-v_r\frac{\mathrm dM}{M}$。

    **第二步（积分）**：由（iv），从 $t=0$ 到 $t$ 有 $\int_{v_0}^{v}\mathrm dv=-v_r\int_{M_0}^{M}\frac{\mathrm dM}{M}$，故

    $$v-v_0=-v_r\ln\frac{M}{M_0}=v_r\ln\frac{M_0}{M}.$$

    **结论**：移项得 $v=v_0+v_r\ln(M_0/M)$；因 $M<M_0$，故 $v>v_0$。$\square$

由公式可见，速度增量与 $v_r$ 成正比，而与质量比的对数成正比：质量比按几何级数增大，速度只按算术级数增大。因此提高喷气速度比多带燃料有效得多，这也是不断寻找高能推进剂的原因。若还存在外力，速度增量中要加上 $\int F_t/M\,\mathrm dt$，其中 $F_t$ 是外力沿运动方向的分量；例如在匀强重力场中竖直向上发射时这一项为 $-gt$。

把火箭分成 $n$ 级，每级燃料耗尽后抛掉该级壳体再点燃下一级。若第 $i$ 级在燃料耗尽（抛壳前）的剩余质量为 $M_{si}$、所带燃料为 $m_i$，令

$$z_i=\frac{m_i}{M_{si}},\qquad \frac{M_{i-1}}{M_{si}}=1+z_i,$$

则每级提供的速度增量为 $v_r\ln(1+z_i)$，$n$ 级火箭的末速度为

$$v_n=v_0+v_r\sum_{i=1}^{n}\ln(1+z_i).$$

这里 $z_i$ 称第 $i$ 级的**齐奥尔科夫斯基数**；抛壳本身不改变速度，只减小后续各级的起飞质量。

## 3. 变质量系统的典型问题与能量

应用密歇尔斯基方程时，第一步是分清变质量体与微粒，第二步是找微粒并入前的绝对速度与全部外力。下面三类问题各有重点：质量从静止并入时推力项表现为阻力；链条的堆积方式决定是否发生能量耗散；传送带上驱动力做的功只有一半变成砂粒的动能。

**从水平面提起静止的软绳。** 线密度 $\rho$，以匀速 $v$ 竖直提起，已提起长度为 $x$。取运动中的那段绳为变质量体，$M=\rho x$、速度向上为 $v$、微粒并入前静止即 $\boldsymbol u=0$，外力为主拉力与重力之差 $G-\rho xg$。由定理 1.1 得 $\frac{\mathrm d}{\mathrm dt}(\rho xv)=G-\rho xg$。匀速时 $\dot x=v$，于是

$$G=\rho g\Big(x+\frac{v^2}{g}\Big).$$

多出的 $\rho v^2$ 正是把静止的新绳段加速到 $v$ 所需的力，对应 $\boldsymbol\Phi=-v\dot M$ 向下。若绳以加速度 $a$ 上升，则还须加上 $\rho xa$；从静止开始匀加速有 $v^2=2ax$，此时 $G=\rho gx+3\rho xa$。

**桌面小孔中滑下的链条。** 长 $l$、线密度 $\mu$ 的链条伸直放在光滑桌面上，一端从小孔略微伸出，整条链一起运动。无耗散时机械能守恒：动能 $\frac12\mu lv^2$，已滑下长度 $x$ 的那段重心下降释放势能 $\frac12\mu gx^2$，故

$$v^2=\frac{g}{l}x^2,\qquad v=\sqrt{\frac gl}\,x.$$

若链条堆在小孔周围，情形不同：只有已滑下的长度 $x$ 以速度 $v=\dot x$ 运动，新段从静止并入（$\boldsymbol u=0$），每次并入都伴随动能损失。

!!! abstract "定理 3.1（质量并入的动能损失）"
    质量为 $M$、速度为 $\boldsymbol v$ 的变质量体吸收质量为 $\mathrm dM>0$、绝对速度为 $\boldsymbol u$ 的微粒并与之共同运动。忽略二阶小量，这一完全非弹性并入过程的动能损失为

    $$\mathrm dE_{\rm loss}=\frac12|\boldsymbol u-\boldsymbol v|^2\mathrm dM.$$

??? note "证明"
    **要证**：$\mathrm dE_{\rm loss}=\frac12|\boldsymbol u-\boldsymbol v|^2\mathrm dM$。

    **已知**：（i）并入过程动量守恒，$(M+\mathrm dM)(\boldsymbol v+\mathrm d\boldsymbol v)=M\boldsymbol v+\boldsymbol u\,\mathrm dM$；（ii）动能为 $\frac12Mv^2$ 与 $\frac12u^2\mathrm dM$；（iii）略去含 $\mathrm dM$ 的二阶小量。

    **第一步（求共同速度的增量）**：由（i）解出 $\boldsymbol v+\mathrm d\boldsymbol v=\frac{M\boldsymbol v+\boldsymbol u\mathrm dM}{M+\mathrm dM}$，展开到一阶得 $\mathrm d\boldsymbol v=(\boldsymbol u-\boldsymbol v)\frac{\mathrm dM}{M}$。

    **第二步（算动能差）**：并入前 $E_{\rm before}=\frac12Mv^2+\frac12u^2\mathrm dM$；由（iii）并入后 $E_{\rm after}=\frac12Mv^2+\boldsymbol v\cdot(\boldsymbol u-\boldsymbol v)\mathrm dM+\frac12v^2\mathrm dM$。相减得 $\mathrm dE_{\rm loss}=\frac12\big(u^2-2\boldsymbol u\cdot\boldsymbol v+v^2\big)\mathrm dM$。

    **结论**：配方即得 $\mathrm dE_{\rm loss}=\frac12|\boldsymbol u-\boldsymbol v|^2\mathrm dM$；只有相对速度为零的并入才不损失宏观动能。$\square$

对堆在小孔周围的链条，取 $\mathrm dM=\mu\,\mathrm dx$、$\boldsymbol u=0$、$\boldsymbol v=\dot x$，损失率为 $\frac12\mu\dot x^2\mathrm dx$。运动方程为 $\frac{\mathrm d}{\mathrm dt}(\mu x\dot x)=\mu xg$，即

$$x\ddot x+\dot x^2=gx.$$

令 $y=\dot x^2$，由 $\ddot x=\frac12\frac{\mathrm dy}{\mathrm dx}$ 可化为 $\frac{\mathrm d}{\mathrm dx}(x^2y)=2gx^2$，解得

$$v=\sqrt{\frac{2gx}{3}}.$$

若错用机械能守恒会得到 $v=\sqrt{gx}$，偏大，因为漏掉了并入时的动能损失；把定理 3.1 的损失计入能量方程，恰能回到 $v=\sqrt{2gx/3}$。

**传送带上的落砂。** 砂粒以水平绝对速度零落到以匀速 $v$ 运动的传送带上，落砂率为 $q$。由 $\frac{\mathrm d(Mv)}{\mathrm dt}=F$ 得驱动力 $F=qv$，功率 $P=Fv=qv^2$；而砂粒动能增加率仅为 $\frac12qv^2$，其余一半按定理 3.1 耗散为内能。

使用变质量方程有两点容易出错：$\boldsymbol F$ 是变质量体与微粒所受全部外力的主矢，不能只算「物体」上的力而漏掉微粒的力；此外不能一般地套用机械能守恒，因为推导只用动量定理，未限制内力不做功，质量并入时的完全非弹性过程会耗散机械能。

## 4. 陀螺模型与近似理论的条件

高速旋转的转子有很强的「保持方向」的倾向。要利用这一性质，先要建立陀螺的力学模型，并说清在什么条件下可以把动量矩只看作自转的贡献。

!!! abstract "定义 4.1（框架陀螺、极轴与赤道轴）"
    把旋转对称的转子装在万向支架中：转子绕自身对称轴 $Oz$ 高速自转，内环绕 $Ox$ 轴相对外环转动，外环绕 $Oy$ 轴相对基座转动，三轴交于固定点 $O$。这种装置称**框架陀螺**（三自由度陀螺），其力学模型是绕定点 $O$ 运动、具有旋转对称轴的刚体。对称轴 $Oz$ 称**极轴**，转子对极轴的转动惯量 $I_z$ 称**极转动惯量**；垂直于极轴的任意两个互相垂直的方向都是主轴，称**赤道轴**，相应的转动惯量 $I_x=I_y=I_\perp$ 称**赤道转动惯量**。自转角速度大小为 $\omega$，自转轴绕另一轴 $O\xi$ 的进动角速度大小为 $\Omega$，两者夹角记为 $\theta$。

!!! abstract "定理 4.1（近似理论的适用条件与动量矩）"
    若自转角速度远大于进动角速度，即 $|\boldsymbol\omega|\gg|\boldsymbol\Omega|$（对 $I_\perp$ 与 $I_z$ 同量级的通常转子），则陀螺对定点 $O$ 的动量矩在一级近似下只由自转贡献：

    $$\boldsymbol H_O\approx I_z\omega\,\boldsymbol k,$$

    其中 $\boldsymbol k$ 为极轴单位矢量。此时 $\boldsymbol H_O$ 的大小不变，变化只表现为方向随自转轴转动；精确的修正项量级为 $I_\perp|\boldsymbol\Omega|$。

??? note "证明"
    **要证**：$\boldsymbol H_O=I_z\omega\boldsymbol k+O(I_\perp\Omega)$。

    **已知**：（i）陀螺的绝对角速度 $\boldsymbol\omega_a=\boldsymbol\omega+\boldsymbol\Omega$；（ii）在固结于转子的主轴系中惯量张量对角，$I_x=I_y=I_\perp$、$I_z$ 对应极轴 $\boldsymbol k$；（iii）$|\boldsymbol\Omega|\ll|\boldsymbol\omega|$，且 $I_\perp$ 与 $I_z$ 同量级。

    **第一步（分解绝对角速度）**：把 $\boldsymbol\Omega$ 分解为沿 $\boldsymbol k$ 的 $\Omega_\parallel\boldsymbol k$ 与垂直于 $\boldsymbol k$ 的 $\boldsymbol\Omega_\perp$。由（ii）得 $\boldsymbol H_O=I_z(\omega+\Omega_\parallel)\boldsymbol k+I_\perp\boldsymbol\Omega_\perp$。

    **第二步（估计修正项）**：横向项的模不超过 $I_\perp|\boldsymbol\Omega|$，轴向修正项 $I_z|\Omega_\parallel|\le I_z|\boldsymbol\Omega|$；由（iii），二者相对主项 $I_z\omega$ 都是 $O(|\Omega|/|\omega|)$ 量级。

    **结论**：保留主项即得 $\boldsymbol H_O\approx I_z\omega\boldsymbol k$，其大小与方向都由自转决定。$\square$

实际陀螺的自转角速度可达 $10^3\sim10^4\ \mathrm{rad/s}$，而进动角速度往往小于 $10^{-4}\ \mathrm{rad/s}$；地球自转轴的进动周期约为 $25800$ 年，也是同一数量级上的快慢对比。精确理论中进动与章动耦合，见[刚体运动学与定点转动](rigid-body.md)；本页以下都在定理 4.1 的近似下讨论。

## 5. 赖柴尔定理、进动与陀螺力矩

近似理论把动量矩看成固定在自转轴上的矢量。于是动量矩定理有了直观的几何图像：矢端的移动速度等于外力矩。由此可以立刻读出进动所需的外力矩以及陀螺对支撑物的反作用。

!!! abstract "定理 5.1（赖柴尔定理）"
    设刚体绕固定点 $O$ 运动，其对 $O$ 的动量矩为 $\boldsymbol H_O$，外力系对 $O$ 的主矩为 $\boldsymbol L_O$。若从 $O$ 画出 $\boldsymbol H_O$ 的矢端曲线，则矢端的运动速度

    $$\boldsymbol u=\frac{\mathrm d\boldsymbol H_O}{\mathrm dt}=\boldsymbol L_O.$$

??? note "证明"
    **要证**：$\boldsymbol u=\boldsymbol L_O$。

    **已知**：（i）矢端的位置矢量 $\boldsymbol r=\boldsymbol H_O(t)$；（ii）矢端速度 $\boldsymbol u=\mathrm d\boldsymbol r/\mathrm dt$；（iii）对固定点的动量矩定理 $\mathrm d\boldsymbol H_O/\mathrm dt=\boldsymbol L_O$。

    **第一步**：由（i）（ii）得 $\boldsymbol u=\frac{\mathrm d\boldsymbol r}{\mathrm dt}=\frac{\mathrm d\boldsymbol H_O}{\mathrm dt}$。

    **第二步**：代入（iii）即得 $\boldsymbol u=\boldsymbol L_O$。

    **结论**：矢端速度等于主矩，而且它像一个没有惯性的点：主矩一作用就立即有速度，主矩撤去立即停止。$\square$

!!! abstract "定理 5.2（稳定进动所需的外力矩）"
    在近似理论中设自转轴以匀角速度 $\boldsymbol\Omega$ 绕固定轴 $O\xi$ 进动，$\boldsymbol\omega$ 与 $\boldsymbol\Omega$ 的夹角 $\theta$ 保持不变。则

    $$\boldsymbol L_O=\boldsymbol\Omega\times\boldsymbol H_O\approx I_z\omega\,\boldsymbol\Omega\times\boldsymbol k,$$

    大小为 $L_O=I_z\omega\Omega\sin\theta$，方向垂直于由 $\boldsymbol\omega$ 与 $\boldsymbol\Omega$ 决定的平面。当 $\theta=0$ 时自转轴方向不变，不需要力矩。

??? note "证明"
    **要证**：$\boldsymbol L_O=\boldsymbol\Omega\times\boldsymbol H_O$。

    **已知**：（i）赖柴尔定理（定理 5.1）：$\boldsymbol L_O=\mathrm d\boldsymbol H_O/\mathrm dt$；（ii）近似理论 $\boldsymbol H_O\approx I_z\omega\boldsymbol k$，其中 $I_z\omega$ 为常量；（iii）极轴以 $\boldsymbol\Omega$ 匀速进动，$\boldsymbol\omega$ 与 $\boldsymbol\Omega$ 的夹角 $\theta$ 恒定。

    **第一步（求微商）**：由（ii）（iii），$\boldsymbol H_O$ 大小不变、方向随极轴以 $\boldsymbol\Omega$ 转动，在 $\mathrm dt$ 内 $\mathrm d\boldsymbol H_O=(\boldsymbol\Omega\,\mathrm dt)\times\boldsymbol H_O$，故 $\mathrm d\boldsymbol H_O/\mathrm dt=\boldsymbol\Omega\times\boldsymbol H_O$。

    **第二步（求大小）**：由（ii）（iii），$|\boldsymbol\Omega\times\boldsymbol H_O|=\Omega H_O\sin\theta=I_z\omega\Omega\sin\theta$；方向垂直于 $\boldsymbol\Omega$ 与 $\boldsymbol H_O$ 所在平面。

    **结论**：由（i）得 $\boldsymbol L_O=\boldsymbol\Omega\times\boldsymbol H_O$；当 $\theta=0$ 时 $\sin\theta=0$，无需力矩。$\square$

!!! abstract "定义 5.1（陀螺力矩）"
    陀螺对外力矩施力体的反作用力矩为

    $$\boldsymbol L'_O=-\boldsymbol L_O=\boldsymbol H_O\times\boldsymbol\Omega\approx I_z\omega\,\boldsymbol k\times\boldsymbol\Omega,$$

    称**陀螺力矩**，大小为 $L'_O=I_z\omega\Omega\sin\theta$。方向垂直于 $\boldsymbol\omega$ 与 $\boldsymbol\Omega$ 所在平面；按右手定则，从 $\boldsymbol L'_O$ 的末端向始端看，$\boldsymbol\omega$ 沿逆时针方向转过小于 $\pi$ 的角可与 $\boldsymbol\Omega$ 重合。任何绕对称轴高速转动的物体被迫改变转轴方向时都会产生陀螺力矩，由此引起的效应称**陀螺效应**。

外力矩、自转与进动满足「三轴互相垂直」的手性关系：$\boldsymbol L_O=\boldsymbol\Omega\times\boldsymbol H_O$ 表明外力矩必须垂直于自转轴和进动轴，进动方向由 $\boldsymbol L_O$ 与 $\boldsymbol H_O$ 共同决定。这就是高速陀螺受外力矩时并不沿力矩方向倾倒、而向垂直于力矩的方向进动的原因。

## 6. 陀螺的性质与应用

陀螺运动有定向性、进动性与章动性三个特征。近似理论已经足以说明前两个，并能解释为什么高速自转的陀螺能保持方向、为什么重力矩只使它缓慢进动而不立即倒下。

!!! abstract "定理 6.1（冲击偏转与重力进动）"
    在近似理论下：（1）陀螺原先无外力矩，轴上距 $O$ 为 $l$ 的点受到垂直于轴的冲力 $F$ 作用时间 $\Delta t$，则自转轴在垂直于力的方向上偏转小角 $\Delta\alpha=\frac{Fl\Delta t}{I_z\omega}$；（2）若支点 $O$ 固定、质心 $C$ 在自转轴上且 $OC=l$，则在重力作用下高速自转的陀螺以角速度

    $$\Omega_p=\frac{mgl}{I_z\omega}$$

    绕铅直轴进动，其中 $m$ 为陀螺质量，$g$ 为重力加速度；该角速度与自转轴偏离铅直的角度无关。

??? note "推导"
    **要证**：$\Delta\alpha=\frac{Fl\Delta t}{I_z\omega}$ 与 $\Omega_p=\frac{mgl}{I_z\omega}$。

    **已知**：（i）赖柴尔定理（定理 5.1）$\boldsymbol L_O=\mathrm d\boldsymbol H_O/\mathrm dt$；（ii）近似理论 $H_O=I_z\omega$，方向沿自转轴；（iii）冲力作用时间极短且偏角很小；（iv）重力矩大小为 $mgl\sin\vartheta$，方向水平（$\vartheta$ 为自转轴与铅直方向的夹角）。

    **第一步（冲击偏转）**：由（i）（iii），冲量矩 $Fl\Delta t$ 使动量矩矢端移动 $|\Delta\boldsymbol H_O|=Fl\Delta t$；又矢端沿圆周，$|\Delta\boldsymbol H_O|\approx H_O\Delta\alpha$，故 $\Delta\alpha=Fl\Delta t/(I_z\omega)$。

    **第二步（重力进动）**：由（iv）与定理 5.2，$mgl\sin\vartheta=I_z\omega\Omega_p\sin\vartheta$，两边约去 $\sin\vartheta$ 得 $\Omega_p=mgl/(I_z\omega)$。

    **结论**：$\omega$ 越大，同样的冲击造成的偏转越小，重力引起的进动越慢。$\square$

第（1）式说明高速转动使陀螺具有抗干扰能力，能保持自转轴方向基本不变，这正是陀螺仪可作为方向指示器与稳定器主要元件的原理。比较严格的解析分析指出，无外力矩的陀螺受冲击后，自转轴在其平衡位置附近作高频微幅振动，称为**章动**，而振动平均位置对初始方向的偏离极其微小；章动的完整处理见[刚体运动学与定点转动](rigid-body.md)。第（2）式说明重力矩不会使高速陀螺立即翻倒，而是引起与 $\omega$ 成反比的缓慢进动；同样大小的力矩若作用在静止物体上，则会使其直接倾倒。

综上，陀螺理论的两条主线是稳定性与陀螺效应：前者把陀螺用作导航系统中的指示器、稳定器（如陀螺罗盘与航向基准）；后者提醒工程中高速旋转的涡轮、压气机与螺旋桨转子在转轴被迫改变方向时会对轴承和支撑结构施加可观的附加动压力，设计时必须计入。

## 例题

!!! example "例 2.1（三级火箭的燃料质量）"
    一枚三级火箭各级壳体质量分别为 $M_1,M_2,M_3$，且 $M_2=0.5M_1$、$M_3=0.5M_2$；第一、二级的齐奥尔科夫斯基数 $z_1=z_2=4$，各级喷气相对速度 $v_r=2000\ \mathrm{m/s}$，初速为零，不计重力与阻力。要使第三级末速度达到 $8000\ \mathrm{m/s}$，所需燃料总质量是多少？若改为单级而壳体总质量不变，燃料又需多少？

??? note "解答"
    前两级每级贡献 $v_r\ln(1+z)=2000\ln5\approx3218.9\ \mathrm{m/s}$，两级共 $6437.8\ \mathrm{m/s}$。第三级需补足 $8000-6437.8=1562.2\ \mathrm{m/s}$，故

    $$\ln\Big(1+\frac{m_3}{M_3}\Big)=\frac{1562.2}{2000}=4-2\ln5\implies 1+\frac{m_3}{M_3}=\frac{\mathrm e^4}{25}\approx2.1839.$$

    由 $M_3=0.25M_1$ 得 $m_3\approx0.2960M_1$。再由 $z_2=4$ 与 $z_1=4$：

    $$m_2=4(m_3+M_2+M_3)\approx4.1839M_1,\qquad m_1=4(m_2+m_3+M_1+M_2+M_3)\approx24.920M_1.$$

    总燃料 $m=m_1+m_2+m_3=\frac14(\mathrm e^4+63)M_1\approx29.4M_1$。若单级且壳体总质量 $M_1+M_2+M_3=1.75M_1$ 不变，由 $8000=v_r\ln\big(1+m/(1.75M_1)\big)$ 得 $m=1.75(\mathrm e^4-1)M_1\approx93.8M_1$。多级方案所需燃料约为单级的 $29.4/93.8\approx31\%$，可见分级的节省非常可观。

!!! example "例 5.1（电机转子的陀螺力矩与轴承动压力）"
    电机转子质量 $m=2.72\ \mathrm{kg}$，对自转轴 $z$ 的回转半径 $\rho=0.05\ \mathrm m$，转速 $n=3600\ \mathrm{r/min}$；电机底座以转速 $n_1=6\ \mathrm{r/min}$ 绕 $x$ 轴进动。两轴承 $A,B$ 间距离 $l=0.2\ \mathrm m$，求转子的陀螺力矩及轴承上的附加动压力。

??? note "解答"
    极转动惯量 $I_z=m\rho^2=2.72\times0.05^2=6.8\times10^{-3}\ \mathrm{kg\cdot m^2}$。自转角速度与进动角速度分别为

    $$\omega=\frac{2\pi n}{60}=120\pi\approx376.99\ \mathrm{rad/s},\qquad \Omega=\frac{2\pi n_1}{60}=0.2\pi\approx0.6283\ \mathrm{rad/s}.$$

    转轴 $z$ 与进动轴 $x$ 垂直，$\sin\theta=1$，由定义 5.1 得陀螺力矩

    $$L'_O=I_z\omega\Omega=6.8\times10^{-3}\times120\pi\times0.2\pi\approx1.61\ \mathrm{N\cdot m}.$$

    陀螺力矩是力偶矩，由两轴承处一对垂直于转轴的横向力提供，力偶臂为 $l$，故每个轴承的附加动压力大小为 $N=L'_O/l\approx1.61/0.2\approx8.05\ \mathrm N$。若转速或进动方向反向，力矩反向；若 $\boldsymbol\omega\parallel\boldsymbol\Omega$，则陀螺力矩为零。

!!! example "例 6.1（玩具陀螺的进动角速度）"
    玩具陀螺对自转轴 $z$ 的回转半径 $\rho=0.02\ \mathrm m$，重心 $C$ 到支点 $O$ 的距离 $l=0.09\ \mathrm m$，自转转速 $n=1500\ \mathrm{r/min}$。陀螺绕铅直轴作规则进动，自转轴与铅直方向成 $\theta=20^\circ$，求进动角速度。

??? note "解答"
    $I_z=m\rho^2$，$\omega=2\pi n/60=50\pi\approx157.08\ \mathrm{rad/s}$。由定理 6.1（2），重力矩 $mgl\sin\theta$ 提供进动所需力矩 $I_z\omega\Omega_p\sin\theta$，故

    $$\Omega_p=\frac{mgl\sin\theta}{I_z\omega\sin\theta}=\frac{gl}{\rho^2\omega}=\frac{9.8\times0.09}{0.02^2\times50\pi}\approx14.0\ \mathrm{rad/s}.$$

    质量 $m$ 与倾角 $\theta$ 都约去了：$\theta$ 只要求 $\sin\theta\ne0$，并保证章动足够小。答案约 $14.0\ \mathrm{rad/s}$，即每秒约 $2.23$ 转。

## 习题

1. 砂粒以水平绝对速度零落到以 $2\ \mathrm{m/s}$ 匀速运动的传送带上，落砂率为 $5\ \mathrm{kg/s}$。求维持带速所需的水平驱动力与功率，并计算砂粒动能增加率与耗散率。
2. 火箭在真空匀强重力场中竖直向上以匀加速度 $a=4g$ 运动，喷气相对速度 $u=2.5\ \mathrm{km/s}$。求质量减至原有质量三分之一所需的时间，并写出质量随时间的变化规律。
3. 海轮汽轮机转子质量 $m=2500\ \mathrm{kg}$，对转轴的回转半径 $\rho=0.9\ \mathrm m$，转速 $n=1200\ \mathrm{r/min}$，转轴平行于船的纵轴；两轴承间距离 $l=1.9\ \mathrm m$。船体绕横轴俯仰，俯仰角 $\beta=\beta_0\sin(2\pi t/T)$，$\beta_0=6^\circ$、$T=6\ \mathrm s$。求转子的最大陀螺力矩及轴承上的最大附加动压力。

??? note "习题答案"
    **1.** 由 $\frac{\mathrm d(Mv)}{\mathrm dt}=F$（$u=0$）得 $F=qv=5\times2=10\ \mathrm N$，$P=Fv=20\ \mathrm W$。砂粒动能增加率为 $\frac12qv^2=\frac12\times5\times4=10\ \mathrm W$，另一半 $10\ \mathrm W$ 按定理 3.1 耗散（每次并入的相对速度为 $v$）。

    **2.** 竖直向上为正，喷气向下，由定理 1.1 得 $M a=-Mg+u|\dot M|$，故 $\frac{|\dot M|}{M}=\frac{a+g}{u}=\frac{5g}{u}\approx0.0196\ \mathrm{s^{-1}}$。质量按 $M=M_0\mathrm e^{-5gt/u}$ 衰减，$M=M_0/3$ 时

    $$t=\frac{u}{5g}\ln3\approx\frac{2500}{49}\times1.0986\approx56.1\ \mathrm s.$$

    **3.** $I_z=m\rho^2=2500\times0.9^2=2025\ \mathrm{kg\cdot m^2}$，$\omega=2\pi n/60=40\pi\approx125.66\ \mathrm{rad/s}$。俯仰角速度的最大值为 $\Omega_{\max}=\beta_0\frac{2\pi}{T}=0.10472\times1.0472\approx0.10966\ \mathrm{rad/s}$，故最大陀螺力矩 $L'_{\max}=I_z\omega\Omega_{\max}\approx2025\times125.66\times0.10966\approx2.79\times10^4\ \mathrm{N\cdot m}\approx27.9\ \mathrm{kN\cdot m}$，轴承最大附加动压力 $N_{\max}=L'_{\max}/l\approx2.79\times10^4/1.9\approx1.47\times10^4\ \mathrm N\approx14.7\ \mathrm{kN}$。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：定点转动的精确欧拉方程、对称陀螺与章动，是本页近似理论在高自转极限下的严格版本。
- [动力学基本定理](dynamics-theorems.md)：动量定理、动量矩定理与质心运动定理，是密歇尔斯基方程与赖柴尔定理的直接来源。
- [非惯性系与相对运动](non-inertial.md)：用惯性力和惯性力矩处理动参考系中的运动，可解释陀螺效应中支撑结构受到的附加惯性力矩。
- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：把欧拉角作为广义坐标处理对称陀螺，给出精确的进动与章动方程。
- [物理](../index.md)：本模块的入口与阅读顺序。
