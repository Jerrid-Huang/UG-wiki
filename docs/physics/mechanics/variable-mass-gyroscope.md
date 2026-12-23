# 变质量体动力学与陀螺近似理论

火箭喷出燃气时质量不断减小，高速旋转的陀螺被迫改变转轴方向时又对支撑物施加反作用力矩。本页用动量与动量矩定理处理这两类问题：先导出密歇尔斯基方程、齐奥尔科夫斯基公式与质量并入的能量损失，再在 $|\boldsymbol\omega|\gg|\boldsymbol\Omega|$ 下建立陀螺近似理论，说明定向性、进动与陀螺力矩。精确的定点转动与章动见[刚体运动学与定点转动](rigid-body.md)，本页只取高速自转极限。

!!! tip "前置与后续"
    - 前置：[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 中的动量定理与动量矩定理；[刚体运动学与定点转动](rigid-body.md) 中的转动惯量与定点转动的动量矩。
    - 后续：[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 把欧拉角作为广义坐标，给出陀螺的精确分析。

## 1. 变质量体与密歇尔斯基方程

变质量体并非物质凭空产生或消失，而是所跟踪的那部分物质在过程中有质量并入或分出。把进出部分当作质点系中的微粒并对整体使用动量定理，即可把质量流的影响化为一个附加项。

!!! abstract "定义 1.1（变质量质点）"
    取惯性系 $Oxyz$。质量 $M(t)$ 随时间连续变化、可视为质点的物体称**变质量质点**：$\dot M=\mathrm dM/\mathrm dt>0$ 表示有质量并入，$\dot M<0$ 表示有质量分出。设 $t$ 时刻质点速度为 $\boldsymbol v$，即将并入或分出后立即离开的微粒（质量变化记为 $\mathrm dM=\dot M\,\mathrm dt$，并入为正、分出为负）的绝对速度为 $\boldsymbol u$，二者的相对速度为

    $$\boldsymbol v_r=\boldsymbol u-\boldsymbol v.$$

    假设：忽略物体的转动与形状变化；微粒并入或分出后随变质量体以同一速度运动；质量变化在 $t$ 时刻一次完成。

!!! abstract "定理 1.1（密歇尔斯基方程）"
    设 $\boldsymbol F$ 为作用在变质量质点**和**待并入（或分出）微粒上全部外力的主矢，则

    $$\frac{\mathrm d}{\mathrm dt}(M\boldsymbol v)-\boldsymbol u\frac{\mathrm dM}{\mathrm dt}=\boldsymbol F,$$

    等价地

    $$M\frac{\mathrm d\boldsymbol v}{\mathrm dt}=\boldsymbol F+\boldsymbol v_r\dot M=\boldsymbol F+\boldsymbol\Phi,\qquad \boldsymbol\Phi=\boldsymbol v_r\dot M.$$

    称 $\boldsymbol\Phi$ 为**推力项**（反推力）。若微粒并入前绝对速度为零（$\boldsymbol u=0$），第一式退化为 $\frac{\mathrm d}{\mathrm dt}(M\boldsymbol v)=\boldsymbol F$。

??? note "证明"
    **要证**：上述两式成立。

    **已知**：（i）$t$ 时刻变质量体质量为 $M$、速度为 $\boldsymbol v$，微粒质量为 $\mathrm dM$、绝对速度为 $\boldsymbol u$；（ii）$t+\mathrm dt$ 时刻质量为 $M+\mathrm dM$、速度为 $\boldsymbol v+\mathrm d\boldsymbol v$；（iii）外力主矢为 $\boldsymbol F$，其冲量 $\boldsymbol F\,\mathrm dt$ 等于系统动量增量；（iv）$\mathrm dM\,\mathrm d\boldsymbol v$ 为二阶小量，略去。

    **第一步（写出前后动量）**：$t$ 时刻系统动量为 $M\boldsymbol v+\boldsymbol u\,\mathrm dM$，$t+\mathrm dt$ 时刻为 $(M+\mathrm dM)(\boldsymbol v+\mathrm d\boldsymbol v)$。

    **第二步（作差）**：保留一阶小量得

    $$\mathrm d\boldsymbol P=M\,\mathrm d\boldsymbol v+(\boldsymbol v-\boldsymbol u)\mathrm dM=\boldsymbol F\,\mathrm dt.$$

    **第三步（整理）**：两边除以 $\mathrm dt$，把 $M\dot{\boldsymbol v}+\dot M\boldsymbol v$ 合并为 $\frac{\mathrm d}{\mathrm dt}(M\boldsymbol v)$ 得第一式；移项并代入 $\boldsymbol v_r=\boldsymbol u-\boldsymbol v$ 得第二式。

    **结论**：质量变化对运动的影响全部集中在推力项 $\boldsymbol\Phi=\boldsymbol v_r\dot M$ 中。$\square$

推力项并不总是「推」：$\dot M>0$ 时 $\boldsymbol\Phi$ 与 $\boldsymbol v_r$ 同向，$\dot M<0$ 时反向。火箭向后喷气，相对速度向后而 $\dot M<0$，故推力向前；把静止软绳匀速提起时微粒并入，$\boldsymbol u=0$、$\boldsymbol v_r=-\boldsymbol v$ 而 $\dot M>0$，推力项向下，表现为制动力。

## 2. 火箭运动与齐奥尔科夫斯基公式

火箭靠向后喷出燃气获得推力，燃料消耗使质量不断减小，是最典型的变质量体。忽略重力、空气阻力与喷口压力，并设喷气相对速度大小不变，运动方程可以直接积分。

!!! abstract "定理 2.1（齐奥尔科夫斯基公式）"
    设火箭不受外力，喷气相对火箭的速度大小为 $v_r$、方向与火箭速度相反且为常量。记初始质量 $M_0$、初速度 $v_0$，经时间 $t$ 后质量 $M<M_0$、速度 $v$，则沿运动方向

    $$v=v_0+v_r\ln\frac{M_0}{M}.$$

    燃料耗尽时质量记为 $M_s$，令 $v_0=0$ 得**特征速度** $v_s=v_r\ln(M_0/M_s)$。

??? note "推导"
    **要证**：$v=v_0+v_r\ln(M_0/M)$。

    **已知**：（i）定理 1.1 的第二式；（ii）$\boldsymbol F=0$；（iii）取沿火箭运动方向为正的一维坐标 $v$，喷气相对速度在该轴上的分量为 $-v_r$，且 $\dot M<0$；（iv）$v_r$ 为常量。

    **第一步（投影）**：$M\frac{\mathrm dv}{\mathrm dt}=-v_r\frac{\mathrm dM}{\mathrm dt}$。

    **第二步（分离变量并积分）**：

    $$\int_{v_0}^{v}\mathrm dv=-v_r\int_{M_0}^{M}\frac{\mathrm dM}{M}.$$

    由此 $v-v_0=v_r\ln(M_0/M)$，即得公式。$\square$

速度增量与 $v_r$ 成正比、与质量比的对数成正比：质量比按几何级数增大，速度只按算术级数增大，因此提高喷气速度比多带燃料更有效。若存在沿运动方向的外力 $F_t$，速度增量还要加上 $\int F_t/M\,\mathrm dt$；匀强重力场中竖直向上发射时该项为 $-gt$。

把火箭分为 $n$ 级。记第 $i$ 级所带燃料为 $m_i$、该级燃料耗尽时的剩余质量为 $M_{si}$，令

$$z_i=\frac{m_i}{M_{si}}.$$

则第 $i$ 级点火时火箭总质量与 $M_{si}$ 之比为 $1+z_i$，该级提供速度增量 $v_r\ln(1+z_i)$，$n$ 级火箭的末速度为

$$v_n=v_0+v_r\sum_{i=1}^{n}\ln(1+z_i).$$

$z_i$ 称**齐奥尔科夫斯基数**；抛壳不改变速度，只减小后续各级的起飞质量。

## 3. 变质量系统的能量与典型问题

应用密歇尔斯基方程要分清变质量体与微粒，并找出微粒并入前的绝对速度。与动量不同，机械能一般不守恒，因为质量并入的完全非弹性过程会耗散能量；下面先给出耗散公式，再讨论三个典型装置。

!!! abstract "定理 3.1（质量并入的动能损失）"
    质量为 $M$、速度为 $\boldsymbol v$ 的变质量体吸收质量为 $\mathrm dM>0$、绝对速度为 $\boldsymbol u$ 的微粒并与之共同运动。忽略二阶小量，这一完全非弹性并入过程的动能损失为

    $$\mathrm dE_{\rm loss}=\frac12|\boldsymbol u-\boldsymbol v|^2\mathrm dM.$$

??? note "证明"
    **要证**：$\mathrm dE_{\rm loss}=\frac12|\boldsymbol u-\boldsymbol v|^2\mathrm dM$。

    **已知**：（i）并入瞬间动量守恒：$(M+\mathrm dM)(\boldsymbol v+\mathrm d\boldsymbol v)=M\boldsymbol v+\boldsymbol u\,\mathrm dM$；（ii）并入前动能为 $\frac12Mv^2+\frac12u^2\mathrm dM$；（iii）略去含 $\mathrm dM$ 的二阶小量。

    **第一步（求速度增量）**：展开上式到一阶得 $\mathrm d\boldsymbol v=(\boldsymbol u-\boldsymbol v)\mathrm dM/M$。

    **第二步（算动能差）**：并入后动能展开为 $\frac12Mv^2+\frac12v^2\mathrm dM+\boldsymbol v\cdot(\boldsymbol u-\boldsymbol v)\mathrm dM$，与并入前相减得

    $$\mathrm dE_{\rm loss}=\frac12(u^2-2\boldsymbol u\cdot\boldsymbol v+v^2)\mathrm dM=\frac12|\boldsymbol u-\boldsymbol v|^2\mathrm dM.$$

    **结论**：只有相对速度为零的并入才不损失宏观动能。$\square$

**提起软绳。** 取向上为正。线密度 $\rho$、以匀速 $v$ 竖直提起，已提起长度为 $x$，拉力为 $G$。取运动部分 $M=\rho x$ 为变质量体，微粒并入前 $\boldsymbol u=0$；由定理 1.1 得 $\frac{\mathrm d}{\mathrm dt}(\rho xv)=G-\rho xg$，用 $\dot x=v$ 得

$$G=\rho g\Big(x+\frac{v^2}{g}\Big).$$

多出的 $\rho v^2$ 用于把静止的新绳段加速到 $v$。若绳以加速度 $a$ 上升，再添 $\rho xa$；从静止匀加速时 $v^2=2ax$，故 $G=\rho gx+3\rho xa$。

**桌面链条。** 长 $l$、线密度 $\mu$ 的链条伸直放在光滑桌面上，一端从小孔略微伸出，整条链一起运动。无耗散时机械能守恒给出 $v=\sqrt{g/l}\,x$。若链条堆在小孔周围，则只有已滑下的长度 $x$ 以速度 $v=\dot x$ 运动，新段从静止并入，由动量方程 $x\ddot x+\dot x^2=gx$ 解得

$$v=\sqrt{\frac{2gx}{3}}.$$

若错用机械能守恒会得到 $v=\sqrt{gx}$，偏大，因为漏掉了定理 3.1 的动能损失。

**传送带上的落砂。** 砂粒以水平绝对速度零落到匀速率 $v$ 的传送带上，落砂率为 $q$。由 $\frac{\mathrm d(Mv)}{\mathrm dt}=F$ 得驱动力 $F=qv$、功率 $P=qv^2$，而砂粒动能增加率仅为 $\frac12qv^2$，另一半按定理 3.1 耗散为内能。使用变质量方程时，$\boldsymbol F$ 必须包含微粒所受外力，也不可无条件套用机械能守恒。

## 4. 陀螺模型与陀螺近似

高速旋转的转子有保持转轴方向的倾向。为把这一性质变成可计算的模型，需要说明在什么条件下可以只保留自转对动量矩的贡献。

!!! abstract "定义 4.1（框架陀螺与惯量）"
    转子的旋转对称轴 $Oz$ 装在万向支架中：内环可绕 $Ox$ 相对外环转动，外环可绕 $Oy$ 相对基座转动，三轴交于固定点 $O$。这种装置称**框架陀螺**（三自由度陀螺），其力学模型是绕定点运动、具有旋转对称轴的刚体。对称轴 $Oz$ 称**极轴**，对它的转动惯量 $I_z$ 称**极转动惯量**；垂直于极轴的任意两个互相垂直的主轴称**赤道轴**，转动惯量 $I_x=I_y=I_\perp$ 称**赤道转动惯量**。自转角速度矢量 $\boldsymbol\omega$ 沿极轴、大小为 $\omega$，进动角速度矢量 $\boldsymbol\Omega$ 沿固定轴 $O\xi$、大小为 $\Omega$，两轴夹角为 $\theta$；以 $\boldsymbol k$ 记极轴单位矢量。

!!! abstract "定理 4.1（高速自转的近似动量矩）"
    若 $|\boldsymbol\omega|\gg|\boldsymbol\Omega|$，且 $I_\perp$ 与 $I_z$ 同量级，则陀螺对定点 $O$ 的动量矩 $\boldsymbol H_O$ 在一级近似下只由自转贡献：

    $$\boldsymbol H_O\approx I_z\omega\boldsymbol k.$$

    此时 $H_O$ 大小不变，方向随极轴转动；修正项量级为 $I_\perp|\boldsymbol\Omega|$。

??? note "证明"
    **要证**：$\boldsymbol H_O=I_z\omega\boldsymbol k+O(I_\perp\Omega)$。

    **已知**：（i）陀螺的绝对角速度为 $\boldsymbol\omega+\boldsymbol\Omega$；（ii）固结于转子的主轴系中惯量张量对角，$I_x=I_y=I_\perp$，极轴对应 $I_z$；（iii）$|\boldsymbol\Omega|\ll|\boldsymbol\omega|$，且 $I_\perp$ 与 $I_z$ 同量级。

    **第一步（分解角速度）**：把 $\boldsymbol\Omega$ 分为沿 $\boldsymbol k$ 的 $\Omega_\parallel\boldsymbol k$ 与垂直的 $\boldsymbol\Omega_\perp$，得 $\boldsymbol H_O=I_z(\omega+\Omega_\parallel)\boldsymbol k+I_\perp\boldsymbol\Omega_\perp$。

    **第二步（估计修正项）**：横向项模不超过 $I_\perp|\boldsymbol\Omega|$，轴向修正 $I_z|\Omega_\parallel|\le I_z|\boldsymbol\Omega|$；相对主项都是 $O(|\Omega|/|\omega|)$ 量级。

    **结论**：保留主项即得 $\boldsymbol H_O\approx I_z\omega\boldsymbol k$。$\square$

实际陀螺的自转角速度可达 $10^3\sim10^4\,\mathrm{rad/s}$，而进动角速度常小于 $10^{-4}\,\mathrm{rad/s}$，故 $|\Omega|/|\omega|\ll1$ 通常成立。精确理论中进动与章动耦合，见[刚体运动学与定点转动](rigid-body.md)。

## 5. 进动、陀螺力矩与定向性

在近似理论中，动量矩固定在极轴上，于是动量矩定理给出直观的几何图像：矢端的移动速度等于外力矩。由此可直接读出维持进动所需的外力矩和陀螺对支撑物的反作用。

!!! abstract "定理 5.1（赖柴尔定理）"
    设刚体绕固定点 $O$ 运动，对 $O$ 的动量矩为 $\boldsymbol H_O$，外力系对 $O$ 的主矩为 $\boldsymbol L_O$。若从 $O$ 画出 $\boldsymbol H_O$ 的矢端曲线，则矢端的速度

    $$\boldsymbol u=\frac{\mathrm d\boldsymbol H_O}{\mathrm dt}=\boldsymbol L_O.$$

??? note "证明"
    **要证**：矢端速度 $\boldsymbol u=\boldsymbol L_O$。

    **已知**：（i）矢端位置矢量 $\boldsymbol r=\boldsymbol H_O(t)$，故 $\boldsymbol u=\mathrm d\boldsymbol r/\mathrm dt$；（ii）对固定点的动量矩定理 $\mathrm d\boldsymbol H_O/\mathrm dt=\boldsymbol L_O$。

    **第一步**：$\boldsymbol u=\mathrm d\boldsymbol H_O/\mathrm dt$。**第二步**：代入（ii）即得。$\square$

!!! abstract "定理 5.2（稳定进动所需的外力矩）"
    在近似理论中，设极轴以匀角速度 $\boldsymbol\Omega$ 绕固定轴 $O\xi$ 进动，$\boldsymbol\omega$ 与 $\boldsymbol\Omega$ 的夹角 $\theta$ 保持不变。则

    $$\boldsymbol L_O=\boldsymbol\Omega\times\boldsymbol H_O\approx I_z\omega\,\boldsymbol\Omega\times\boldsymbol k,$$

    大小为 $L_O=I_z\omega\Omega\sin\theta$，方向垂直于 $\boldsymbol\omega$ 与 $\boldsymbol\Omega$ 所在平面；$\theta=0$ 时不需要力矩。

??? note "证明"
    **要证**：$\boldsymbol L_O=\boldsymbol\Omega\times\boldsymbol H_O$。

    **已知**：（i）定理 5.1；（ii）定理 4.1，$I_z\omega$ 为常量；（iii）极轴以 $\boldsymbol\Omega$ 匀速进动，夹角 $\theta$ 恒定。

    **第一步（求微商）**：$\boldsymbol H_O$ 大小不变、方向随极轴以 $\boldsymbol\Omega$ 转动，故 $\mathrm d\boldsymbol H_O/\mathrm dt=\boldsymbol\Omega\times\boldsymbol H_O$。

    **第二步（求大小与方向）**：$|\boldsymbol\Omega\times\boldsymbol H_O|=I_z\omega\Omega\sin\theta$，方向垂直于 $\boldsymbol\Omega$ 与 $\boldsymbol H_O$ 所在平面。由定理 5.1 即得结论；$\theta=0$ 时 $\sin\theta=0$。$\square$

!!! abstract "定义 5.1（陀螺力矩）"
    陀螺对外力矩施力体的反作用力矩为

    $$\boldsymbol L'_O=-\boldsymbol L_O=\boldsymbol H_O\times\boldsymbol\Omega\approx I_z\omega\,\boldsymbol k\times\boldsymbol\Omega,$$

    称**陀螺力矩**，大小为 $L'_O=I_z\omega\Omega\sin\theta$，方向垂直于 $\boldsymbol\omega$ 与 $\boldsymbol\Omega$ 所在平面。任何绕对称轴高速转动的物体被迫改变转轴方向时都会产生陀螺力矩，由此引起的效应称**陀螺效应**。

外力矩、自转轴与进动轴满足 $\boldsymbol L_O=\boldsymbol\Omega\times\boldsymbol H_O$ 的手性关系：外力矩必须垂直于自转轴和进动轴，进动方向由 $\boldsymbol L_O$ 与 $\boldsymbol H_O$ 共同决定。因此高速陀螺受外力矩时不沿力矩方向倾倒，而向垂直于力矩的方向进动。

!!! abstract "定理 5.3（冲击偏转与重力进动）"
    在近似理论下：（1）陀螺原先无外力矩，极轴上距 $O$ 为 $l$ 的点受到垂直于极轴的冲力 $F$ 作用时间 $\Delta t$，则自转轴在垂直于力的方向上偏转小角 $\Delta\alpha=Fl\Delta t/(I_z\omega)$；（2）支点 $O$ 固定、质心 $C$ 在极轴上且 $OC=l$，记极轴与铅直方向的夹角为 $\theta$；当 $\sin\theta\ne0$ 时，重力使高速自转的陀螺绕铅直轴以

    $$\Omega_p=\frac{mgl}{I_z\omega}$$

    进动，其中 $m$ 为质量、$g$ 为重力加速度；此角速度与 $\theta$ 无关。

??? note "推导"
    **要证**：两式成立。

    **已知**：（i）定理 5.1 与 5.2；（ii）$H_O=I_z\omega$，方向沿极轴；（iii）冲力作用时间极短且偏角很小；（iv）重力矩大小为 $mgl\sin\theta$，方向水平。

    **第一步（冲击偏转）**：冲量矩 $Fl\Delta t$ 使动量矩矢端移动 $Fl\Delta t$，而 $|\Delta\boldsymbol H_O|\approx H_O\Delta\alpha$，故 $\Delta\alpha=Fl\Delta t/(I_z\omega)$。

    **第二步（重力进动）**：由重力矩等于定理 5.2 的进动力矩，$mgl\sin\theta=I_z\omega\Omega_p\sin\theta$，约去 $\sin\theta$ 得 $\Omega_p=mgl/(I_z\omega)$。$\square$

第（1）式表明高速自转使陀螺具有抗冲击能力，可作为方向指示器与稳定器；第（2）式表明重力矩不会使高速陀螺立即翻倒，而只引起与 $\omega$ 成反比的缓慢进动。受冲击后自转轴还伴随高频微幅的**章动**，其平均位置偏离初始方向极小；完整处理见[刚体运动学与定点转动](rigid-body.md)。工程中涡轮、压气机与螺旋桨转子在转轴被迫改变方向时会对轴承施加可观的附加动压力，设计时必须计入陀螺力矩。

## 例题

!!! example "例 2.1（三级火箭的燃料质量）"
    三级火箭各级壳体质量为 $M_1,M_2,M_3$，且 $M_2=0.5M_1$、$M_3=0.5M_2$；前两级的齐奥尔科夫斯基数 $z_1=z_2=4$，喷气相对速度 $v_r=2000\,\mathrm{m/s}$，初速为零，不计重力与阻力。要使第三级末速度达到 $8000\,\mathrm{m/s}$，所需燃料总质量是多少？若改为单级而壳体总质量不变，燃料又需多少？

??? note "解答"
    取沿运动方向为正。前两级各贡献 $v_r\ln(1+z_i)=2000\ln5\approx3218.9\,\mathrm{m/s}$，共 $6437.8\,\mathrm{m/s}$。第三级需补足 $1562.2\,\mathrm{m/s}$，故

    $$\ln\Big(1+\frac{m_3}{M_3}\Big)=\frac{1562.2}{2000}=4-2\ln5,$$

    从而 $1+m_3/M_3=\mathrm e^4/25\approx2.1839$，由 $M_3=0.25M_1$ 得 $m_3\approx0.2960M_1$。再由 $z_2=4$ 与 $z_1=4$：

    $$m_2=4(m_3+M_2+M_3)\approx4.1839M_1,\qquad m_1=4(m_2+m_3+M_1+M_2+M_3)\approx24.920M_1.$$

    总燃料 $m=\sum m_i\approx29.4M_1$。若单级且壳体总质量 $1.75M_1$ 不变，由 $8000=v_r\ln[1+m/(1.75M_1)]$ 得 $m=1.75(\mathrm e^4-1)M_1\approx93.8M_1$；多级约为单级的 $31\%$。检验：同一起飞质量下，分级通过抛壳减小后续质量，末速度高于单级。

!!! example "例 5.1（电机转子的陀螺力矩与轴承动压力）"
    电机转子质量 $m=2.72\,\mathrm{kg}$，对自转轴 $z$ 的回转半径 $\rho=0.05\,\mathrm m$，转速 $n=3600\,\mathrm{r/min}$；底座以 $n_1=6\,\mathrm{r/min}$ 绕 $x$ 轴进动。两轴承 $A,B$ 间距 $l=0.2\,\mathrm m$，求转子的陀螺力矩及轴承上的附加动压力。

??? note "解答"
    取进动轴为 $x$、自转轴为 $z$，两者垂直故 $\sin\theta=1$。$I_z=m\rho^2=6.8\times10^{-3}\,\mathrm{kg\cdot m^2}$，且

    $$\omega=\frac{2\pi n}{60}=120\pi\approx376.99\,\mathrm{rad/s},\qquad \Omega=\frac{2\pi n_1}{60}=0.2\pi\approx0.6283\,\mathrm{rad/s}.$$

    由定义 5.1，

    $$L'_O=I_z\omega\Omega\approx6.8\times10^{-3}\times120\pi\times0.2\pi\approx1.61\,\mathrm{N\cdot m}.$$

    陀螺力矩是力偶矩，由两轴承处一对横向力提供，力偶臂为 $l$，故每个轴承的附加动压力 $N=L'_O/l\approx8.05\,\mathrm N$。检验：$L'_O$ 随转速与进动角速度线性增大，反向进动或 $\boldsymbol\omega\parallel\boldsymbol\Omega$ 时陀螺力矩为零。

## 习题

1. 砂粒以水平绝对速度零落到以 $2\,\mathrm{m/s}$ 匀速运动的传送带上，落砂率 $q=5\,\mathrm{kg/s}$。求维持带速所需的水平驱动力与功率，并计算砂粒动能增加率与耗散率。
2. 海轮汽轮机转子质量 $m=2500\,\mathrm{kg}$，对转轴的回转半径 $\rho=0.9\,\mathrm m$，转速 $n=1200\,\mathrm{r/min}$，转轴平行于船纵轴；两轴承间距 $l=1.9\,\mathrm m$。船体绕横轴俯仰，俯仰角 $\beta=\beta_0\sin(2\pi t/T)$，$\beta_0=6^\circ$、$T=6\,\mathrm s$。求转子的最大陀螺力矩及轴承上的最大附加动压力。

??? note "习题答案"
    **1.** 由定理 1.1 取 $\boldsymbol u=0$、$\dot M=q$，得 $F=qv=10\,\mathrm N$，$P=Fv=20\,\mathrm W$。砂粒动能增加率为 $\frac12qv^2=10\,\mathrm W$，另一半 $10\,\mathrm W$ 按定理 3.1 耗散（每次并入的相对速度为 $v$）。

    **2.** 转轴与俯仰轴垂直，故 $\sin\theta=1$。$I_z=m\rho^2=2025\,\mathrm{kg\cdot m^2}$，$\omega=2\pi n/60=40\pi\approx125.66\,\mathrm{rad/s}$。因 $\beta_0=6^\circ\approx0.10472\,\mathrm{rad}$，俯仰角速度的最大值为 $\Omega_{\max}=\beta_0(2\pi/T)\approx0.10966\,\mathrm{rad/s}$，故最大陀螺力矩 $L'_{\max}=I_z\omega\Omega_{\max}\approx2.79\times10^4\,\mathrm{N\cdot m}$，轴承最大附加动压力 $N_{\max}=L'_{\max}/l\approx1.47\times10^4\,\mathrm N\approx14.7\,\mathrm{kN}$。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：定点转动的精确欧拉方程与章动，是本页近似理论在高自转极限下的严格版本。
- [动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)：动量定理与动量矩定理，是密歇尔斯基方程与赖柴尔定理的直接来源。
- [非惯性系动力学](non-inertial.md)：用惯性力与惯性力矩处理动参考系中的运动，可解释支撑结构所承受的附加作用。
- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：把欧拉角作为广义坐标，给出对称陀螺的精确进动与章动方程。
- [物理](../index.md)：本模块的入口与阅读顺序。
