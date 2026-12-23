# 基本放大电路

放大电路的直流偏置把晶体管固定在放大区，交流小信号叠加其上：偏置决定工作区，小信号携带信息，二者必须分开分析再叠加。本页以分压式偏置共射电路为主线，先由直流通路求 Q 点，再用图解法考察大信号摆幅，接着建立小信号模型求 $A_u$、$R_i$、$R_o$ 并推广到共集、共基，最后讨论失真与设计边界。小信号结论只在放大区、中频且输入幅度足够小时成立，大信号摆幅与削顶方向由负载线和饱和边界判断。

!!! tip "前置与后续"
    前置：[双极型晶体管](bjt.md) 的电流放大系数与工作区判据，[二极管及其应用电路](diode.md) 的恒压降模型，[线性电路基础回顾](linear-circuit-review.md) 的受控源与等效电源。
    后续：[频率响应与多级放大](frequency-response.md) 把中频模型推广到频带，[反馈放大电路](feedback.md) 讨论 $R_E$ 与闭环，[运算放大电路](opamp.md) 用集成运放实现。
    关联：[场效应管放大电路](fet-amplifier.md) 的共源、共漏、共栅分别与共射、共集、共基对偶。

## 1. 放大的概念与三种组态

放大电路用直流电源的能量复制并增强输入信号；组态与指标是后续 Q 点、负载线和交流计算的共同语言。

!!! abstract "定义 1.1（放大电路与三种组态）"
    放大电路（amplifier）是由双极型晶体管（bipolar junction transistor，BJT）或场效应管与外围元件构成的二端口网络：输入接信号源，输出接负载，输出功率大于输入功率。放大所需能量全部来自直流电源，输入信号只起控制作用；**放大电路是能量转换器，不是能量放大器**。BJT 的电流放大系数 $\beta$ 满足 $I_C=\beta I_B$、$I_E=(1+\beta)I_B$。

    正常放大条件：BJT 工作在放大区（发射结正偏、集电结反偏），信号能输入、输出能驱动负载，闭环不自激（见 [反馈放大电路](feedback.md)）。**组态**（configuration）指输入、输出回路共用的电极：共射（common-emitter，CE）共用发射极，共集（common-collector，CC）共用集电极，共基（common-base，CB）共用基极。

!!! abstract "定义 1.2（主要指标）"
    设输入、输出小信号电压为 $u_i$、$u_o$，信号源电压为 $u_s$、内阻为 $R_s$，输入、输出小信号电流为 $i_i$、$i_o$。**电压增益** $A_u=u_o/u_i$，**源电压增益** $A_{us}=u_o/u_s$，**电流增益** $A_i=i_o/i_i$；**输入电阻** $R_i=u_i/i_i$ 从输入端看入，**输出电阻** $R_o$ 令 $u_s=0$ 后从输出端看入。$R_i$ 越大信号源负担越轻，$R_o$ 越小带负载能力越强；分贝值按 $20\lg|A_u|$ 计算。

## 2. 直流通路与 Q 点

求静态工作点先作直流通路。本页采用分压式偏置共射电路：$V_{CC}$ 经 $R_{B1}$ 接基极，基极经 $R_{B2}$ 接地，集电极经 $R_C$ 接 $V_{CC}$，发射极经 $R_E$ 接地，$R_E$ 两端并联旁路电容 $C_E$；输入信号经耦合电容 $C_1$ 接基极，输出经 $C_2$ 从集电极接负载 $R_L$。以下以地为参考。

!!! abstract "定义 2.1（直流通路与交流通路）"
    **直流通路**：电容开路、电感短路、交流信号源置零后的电路，用于求 Q 点。**交流通路**：耦合与旁路电容短路、直流电源置零后的电路；理想直流电压源内阻为零，其正、负端对交流是同一节点，故 $V_{CC}$ 在交流通路中接地，$R_L$ 保留，用于求 $A_u$、$R_i$、$R_o$。两通路可分别计算再叠加，前提是器件在 Q 点附近线性化且信号足够小。

!!! abstract "定义 2.2（静态工作点与放大区判据）"
    对 NPN 管，基极电流 $I_{BQ}$、集电极电流 $I_{CQ}$ 取流入方向，发射极电流 $I_{EQ}$ 取流出方向。在直流通路中令交流信号为零，把基极、发射极对地电压记为 $U_{BQ}$、$U_{EQ}$，基极—发射极、集电极—发射极电压记为 $U_{BEQ}$、$U_{CEQ}$，这一组直流量称为**静态工作点**（quiescent point，Q 点）。放大区判据为发射结正偏、集电结反偏；静态检查为

    $$U_{BEQ}>U_{BE(\mathrm{on})}\approx0.7\ \mathrm{V},\qquad U_{CEQ}>U_{CES}\approx0.3\ \mathrm{V}.$$

!!! abstract "定理 2.1（分压式偏置的 Q 点）"
    设分压支路电流远大于 $I_{BQ}$，硅管取 $U_{BE(\mathrm{on})}\approx0.7\ \mathrm{V}$，则

    $$U_{BQ}\approx V_{CC}\frac{R_{B2}}{R_{B1}+R_{B2}},\qquad I_{EQ}\approx\frac{U_{BQ}-U_{BE(\mathrm{on})}}{R_E},$$

    $$I_{CQ}=\frac{\beta}{1+\beta}I_{EQ},\qquad U_{CEQ}=V_{CC}-I_{CQ}R_C-I_{EQ}R_E.$$

    工程上分压电流常取 $I_{BQ}$ 的 $5\sim10$ 倍以上，否则 $U_{BQ}$ 随 $\beta$ 变化；$R_E$ 通过直流负反馈稳定 Q 点，求得 Q 点后还要核对放大区条件。

??? note "推导"
    **目标**：由直流通路导出定理 2.1 的 Q 点公式，并说明分压近似的条件。

    **已知**：$V_{CC}$ 经 $R_{B1}$、$R_{B2}$ 分压，基极电流 $I_{BQ}$ 从分压节点流入基极；$I_{EQ}=(1+\beta)I_{BQ}$、$I_{CQ}=\beta I_{BQ}$；发射结正偏，$U_{BQ}-U_{EQ}=U_{BE(\mathrm{on})}$、$U_{EQ}=I_{EQ}R_E$。

    **第一步（分压近似）**：记流经 $R_{B1}$、$R_{B2}$ 的电流为 $I_{RB1}$、$I_{RB2}$，则 $I_{RB2}=I_{RB1}-I_{BQ}$；条件 $I_{BQ}\ll I_{RB2}$ 使 $I_{RB1}\approx I_{RB2}$，于是 $U_{BQ}\approx V_{CC}R_{B2}/(R_{B1}+R_{B2})$。

    **第二步（电流关系）**：由 $U_{BQ}=U_{BE(\mathrm{on})}+I_{EQ}R_E$ 解出 $I_{EQ}$；再由 $I_{CQ}/I_{EQ}=\beta/(1+\beta)$ 得 $I_{CQ}$。

    **第三步（管压降与核对）**：沿 $V_{CC}$、$R_C$、集电极—发射极、$R_E$ 到地的回路列 KVL，得 $U_{CEQ}=V_{CC}-I_{CQ}R_C-I_{EQ}R_E$；核对 $U_{CEQ}>U_{CES}$ 且 $I_{EQ}>0$，否则晶体管截止或饱和。若温度使 $I_{CQ}$ 增大，则 $U_{EQ}$ 升高、$U_{BEQ}$ 降低，$R_E$ 的直流负反馈把电流拉回。

    **结论**：分压近似只用条件 $I_{BQ}\ll I_{RB2}$；$R_E$ 的直流压降会占用 $V_{CC}$ 的电压裕量，$\beta\gg1$ 时 $I_{CQ}\approx I_{EQ}$。$\square$

## 3. 图解法

图解法直接在输出特性上作图，不依赖 Q 点附近的线性化，适合作大信号摆幅的判别；把外电路约束画成负载线，可同时读出 Q 点与动态范围。

!!! abstract "定义 3.1（直流负载线与交流负载线）"
    在输出特性 $I_C$-$U_{CE}$ 平面上，外电路直流约束对应的直线称为**直流负载线**。对发射极直接接地的共射电路，$U_{CE}=V_{CC}-I_CR_C$，斜率为 $-1/R_C$，两个坐标截距分别为 $V_{CC}$ 与 $V_{CC}/R_C$；它与 $I_B=I_{BQ}$ 特性曲线的交点即 Q 点 $(U_{CEQ},I_{CQ})$。过 Q 点、斜率为 $-1/(R_C\parallel R_L)$ 的直线称为**交流负载线**，记 $R_L'=R_C\parallel R_L$；因 $R_L'<R_C$，交流负载线更陡。

    本页分压式偏置电路的 $R_E$ 在直流通路中不可忽略，直流负载线应为 $U_{CE}=V_{CC}-I_C(R_C+R_E)$（$I_E\approx I_C$）；$C_E$ 将 $R_E$ 交流短路，故交流负载线不变。图解法三步：由偏置求 $I_{BQ}$ 并选曲线；作直流负载线得 Q；过 Q 作交流负载线。工作点沿交流负载线移动，横、纵坐标的增量分别给出输出电压、电流的变化量。

## 4. 小信号模型

Q 点确定后，在 Q 点附近把 BJT 的增量关系线性化，就得到只含线性元件的交流等效电路，供下一节求增益与电阻。

!!! abstract "定义 4.1（BJT 的小信号模型）"
    设 NPN 型 BJT 偏置在放大区，静态电流为 $I_{BQ}$、$I_{CQ}$、$I_{EQ}$；输入小信号电压 $u_{be}$ 满足 $|u_{be}|\ll U_T$，信号处于耦合、旁路电容已短路而结电容可忽略的中频段。在 Q 点附近，BJT 等效为：基极—发射极间电阻 $r_{be}$，集电极—发射极间受控电流源 $\beta i_b$ 并联输出电阻 $r_{ce}$；$i_b$ 为从基极流入的小信号电流，受控源电流方向由集电极流向发射极。本页取 $r_{ce}\to\infty$，$\beta i_b$ 即集电极小信号电流 $i_c$。$U_T=kT/q\approx26\ \mathrm{mV}$ 为热电压（300 K），$r_{bb}$ 为基区体电阻，约 $100\sim300\ \Omega$。

    $$r_{be}=r_{bb}+(1+\beta)\frac{U_T}{I_{EQ}}.$$

    $r_{be}$ 随 $I_{EQ}$ 增大而减小，必须先求 Q 点再算交流指标；模型不能用于大信号、截止或饱和区。

??? note "推导"
    **目标**：由发射结动态电阻 $r_e=U_T/I_{EQ}$ 导出 $r_{be}=r_{bb}+(1+\beta)U_T/I_{EQ}$。

    **已知**：放大区 $i_e=(1+\beta)i_b$；发射结动态电阻 $r_e=U_T/I_{EQ}$；$u_{be}$ 等于 $r_{bb}$ 上的压降与发射结压降之和。

    **第一步**：$u_{be}=i_br_{bb}+i_er_e=i_b\left[r_{bb}+(1+\beta)r_e\right]$，故 $r_{be}=u_{be}/i_b=r_{bb}+(1+\beta)r_e$。

    **第二步**：代入 $r_e=U_T/I_{EQ}$ 得结论；取 $I_{EQ}=1\ \mathrm{mA}$、$\beta=100$、$r_{bb}=200\ \Omega$，得 $r_{be}\approx2.8\ \mathrm{k\Omega}$，若 $I_{EQ}$ 加倍则降为约 $1.5\ \mathrm{k\Omega}$。

    **结论**：$r_{be}$ 随 $I_{EQ}$ 增大而减小，交流指标依赖 Q 点；$I_{EQ}$ 过小时 $r_{bb}$ 不可忽略，近似条件为 $|u_{be}|\ll U_T$ 与低频小信号。$\square$

场效应管的低频小信号模型与此平行：栅极不取电流，漏源之间为受控源，跨导记 $g_m$；共源、共漏、共栅与共射、共集、共基对偶，见 [场效应管放大电路](fet-amplifier.md)。

## 5. 三种组态的性能指标

把定义 4.1 的小信号模型代入交流通路，即得增益与输入、输出电阻。以下设耦合、旁路电容对信号短路，$r_{ce}\to\infty$，信号源内阻为 $R_s$；对共射仍用第 2 节的分压式偏置电路，令 $R_B=R_{B1}\parallel R_{B2}$，$R_L'=R_C\parallel R_L$。

!!! abstract "定理 5.1（共射放大电路的性能指标）"
    在中频、小信号与 $r_{ce}\to\infty$ 条件下，

    $$A_u=-\frac{\beta R_L'}{r_{be}},\qquad R_i=R_B\parallel r_{be},\qquad R_o\approx R_C,\qquad A_{us}=\frac{R_i}{R_i+R_s}A_u.$$

    负号表示输出与输入反相；$R_o\approx R_C$ 还要求 $r_{ce}\gg R_C$。若 $R_s$ 与 $R_i$ 同量级，源内阻分压会使 $A_{us}$ 明显小于 $A_u$。

??? note "证明"
    **要证**：$A_u=-\beta R_L'/r_{be}$，$R_i=R_B\parallel r_{be}$，$R_o\approx R_C$，$A_{us}=A_uR_i/(R_i+R_s)$。

    **已知**：定义 4.1；$u_i=u_{be}=i_br_{be}$，$i_c=\beta i_b$；输入回路 $R_B$ 与 $r_{be}$ 并联，输出回路 $R_C$ 与 $R_L$ 并联为 $R_L'$；$r_{ce}\to\infty$。

    **第一步（增益）**：受控源从集电极流向发射极，在 $R_L'$ 上产生反相电压 $u_o=-i_cR_L'=-\beta i_bR_L'$，故 $A_u=u_o/u_i=-\beta R_L'/r_{be}$。

    **第二步（输入、输出电阻）**：从输入端看入为 $R_B\parallel r_{be}$；令 $u_s=0$ 则 $i_b=0$、受控源开路，从输出端看入仅剩 $R_C$，故 $R_o\approx R_C$。

    **第三步（源增益与极限）**：$u_s$ 经 $R_s$ 与 $R_i$ 分压，$u_i=u_sR_i/(R_i+R_s)$，故 $A_{us}=A_uR_i/(R_i+R_s)$；$R_L\to\infty$ 时 $R_L'\to R_C$，回到空载增益，$R_s\to0$ 时 $A_{us}\to A_u$。

    **结论**：共射增益由 $\beta R_L'/r_{be}$ 决定，反相；$R_i$ 主要由 $r_{be}$ 决定，$R_o$ 偏大；条件为中频、小信号、$r_{ce}\gg R_C$。$\square$

!!! abstract "推论 5.1（共集放大电路的指标）"
    共集电路由基极输入、发射极输出、集电极交流接地；令 $R_L'=R_E\parallel R_L$、$R_s'=R_s\parallel R_B$。在与定理 5.1 相同的条件下，

    $$A_u=\frac{(1+\beta)R_L'}{r_{be}+(1+\beta)R_L'}<1,\qquad R_i=R_B\parallel\left[r_{be}+(1+\beta)R_L'\right],\qquad R_o=R_E\parallel\frac{r_{be}+R_s'}{1+\beta}.$$

    $A_u$ 同相且略小于 $1$；$R_i$ 大、$R_o$ 小，故共集电路适合作缓冲级与阻抗变换。

??? note "证明（共集）"
    **要证**：推论 5.1 中共集电路的 $A_u$、$R_i$、$R_o$。

    **已知**：定义 4.1；共集时集电极交流接地，$R_L'=R_E\parallel R_L$、$R_s'=R_s\parallel R_B$；$i_e=(1+\beta)i_b$，$r_{ce}\to\infty$。

    **第一步（增益）**：$u_o=(1+\beta)i_bR_L'$，输入回路 $u_i=i_br_{be}+u_o$，得 $A_u=(1+\beta)R_L'/[r_{be}+(1+\beta)R_L']$；分母比分子多 $r_{be}$，故 $A_u<1$ 且同相。

    **第二步（输入、输出电阻）**：发射极电阻折算到基极乘 $(1+\beta)$，与 $r_{be}$ 串联后再与 $R_B$ 并联得 $R_i$；基极回路电阻 $r_{be}+R_s'$ 折算到发射极除以 $(1+\beta)$，与 $R_E$ 并联得 $R_o$。

    **结论**：共集 $R_i$ 大、$R_o$ 小；$R_L\to\infty$ 时 $A_u\to1$，$R_L\to0$ 时 $A_u\to0$；$R_s$ 越大，经 $(1+\beta)$ 折算后的 $R_o$ 越大。$\square$

共基组态由发射极输入、集电极输出、基极交流接地；与共集同理（不另证），当 $R_E\gg r_{be}/(1+\beta)$ 时

$$A_u=+\frac{\beta R_L'}{r_{be}},\qquad R_i\approx\frac{r_{be}}{1+\beta},\qquad R_o\approx R_C.$$

共基同相、输入电阻小、频带宽，常与共射组成共射-共基（cascode）级联；条件仍为中频、$r_{ce}\to\infty$。

三种组态并排对照如下（$R_L'$ 在共射、共基中取 $R_C\parallel R_L$，在共集中取 $R_E\parallel R_L$）：

| 组态 | $A_u$ | $R_i$ | $R_o$ | 典型用途 |
| :--- | :--- | :--- | :--- | :--- |
| 共射 CE | $-\beta R_L'/r_{be}$，反相 | $R_B\parallel r_{be}$ | $\approx R_C$ | 电压放大主级 |
| 共集 CC | $(1+\beta)R_L'/[r_{be}+(1+\beta)R_L']$，同相，略小于 $1$ | $R_B\parallel[r_{be}+(1+\beta)R_L']$ | $R_E\parallel\frac{r_{be}+R_s'}{1+\beta}$ | 缓冲、阻抗变换 |
| 共基 CB | $+\beta R_L'/r_{be}$，同相 | $\approx r_{be}/(1+\beta)$ | $\approx R_C$ | 宽带、共射-共基级联 |

由表可见：需要电压增益取共射，需要高输入、低输出电阻取共集，需要低输入电阻或宽带取共基。

## 6. 失真与设计边界

Q 点与交流负载线共同决定最大不失真幅度；偏置稳定性、负载效应与近似条件界定了第 5 节公式的适用边界。

!!! abstract "定理 6.1（最大不失真幅度）"
    对发射极交流接地的共射电路，设 Q 点为 $(U_{CEQ},I_{CQ})$、交流负载为 $R_L'$、饱和压降 $U_{CES}\approx0.3\ \mathrm{V}$，并忽略截止区残余电流。则最大不失真幅度（峰值）

    $$U_{om}=\min\left\{I_{CQ}R_L',\ U_{CEQ}-U_{CES}\right\}.$$

    $I_{CQ}R_L'$ 项对应截止边界，届时输出顶部削平；$U_{CEQ}-U_{CES}$ 项对应饱和边界，输出底部削平。Q 点偏低先截止失真，偏高先饱和失真；共射反相，故输入负半周对应输出正半周。

??? note "推导"
    **目标**：由交流负载线与截止、饱和边界导出定理 6.1 的最大不失真幅度公式。

    **已知**：交流负载线过 Q 点，斜率为 $-1/R_L'$；截止边界取集电极电流为零，饱和边界取 $U_{CE}=U_{CES}$；输出为正弦时以 Q 点为中心上下对称摆动。

    **第一步（截止方向）**：集电极电流从 $I_{CQ}$ 降到零，沿负载线的电压增量为 $I_{CQ}R_L'$，故输出正半周最多上升 $I_{CQ}R_L'$，否则进入截止、顶部削平。

    **第二步（饱和方向）**：$U_{CE}$ 从 $U_{CEQ}$ 降到 $U_{CES}$ 后不能再降，故输出负半周最多下降 $U_{CEQ}-U_{CES}$，否则进入饱和、底部削平。

    **第三步（取较小者）**：输出峰值须同时不超过两个方向的上限，故 $U_{om}=\min\{I_{CQ}R_L',\ U_{CEQ}-U_{CES}\}$；两项相等时 Q 点位于未削波线段中点，允许摆幅最大。

    **结论**：摆幅由先到的边界决定；$R_L\to\infty$ 时 $R_L'\to R_C$，截止方向上限随之增大；提高 $U_{om}$ 需让两项都足够大，并兼顾 $V_{CC}$ 与偏置网络。$\square$

设计时按以下边界核对：

1. **Q 点与摆幅**：先定 Q 点，再用 $U_{om}$ 检查带载后的摆幅；接入 $R_L$ 使 $R_L'<R_C$，不能沿用空载值。
2. **偏置稳定性**：分压式偏置要求分压支路电流远大于 $I_{BQ}$，$R_E$ 提供直流负反馈；固定偏置（基极经 $R_B$ 接 $V_{CC}$、发射极接地）的 Q 点随 $\beta$ 与温度漂移。$R_E$ 被 $C_E$ 旁路时不进入交流增益；去掉 $C_E$ 后 $R_E$ 引入串联负反馈，增益降为 $A_u=-\beta R_L'/[r_{be}+(1+\beta)R_E]$，但线性与稳定性改善（见 [反馈放大电路](feedback.md)）。
3. **模型与频率边界**：$r_{be}$ 随 $I_{EQ}$ 增大而减小，换管或换工作点后必须重算；$|u_{be}|\ll U_T$ 是线性化前提，大信号摆幅不能用小信号模型；耦合、旁路电容限制低频，结电容限制高频，详见 [频率响应与多级放大](frequency-response.md)。$r_{ce}$ 有限时 $R_o<R_C$、增益下降，精确计算时保留。

常见错误：把 $R_E$ 计入有 $C_E$ 的共射增益（旁路电容使 $R_E$ 只在直流起作用）；混用直流与交流负载线的斜率；把共射截止失真的削顶方向写反；在 Q 点未定时就先算 $r_{be}$ 与 $A_u$。

## 例题

!!! example "例 7.1（共射电路的 Q 点与指标）"
    $V_{CC}=12\ \mathrm{V}$，$R_{B1}=40\ \mathrm{k\Omega}$，$R_{B2}=10\ \mathrm{k\Omega}$，$R_C=3\ \mathrm{k\Omega}$，$R_E=1.5\ \mathrm{k\Omega}$（有旁路电容 $C_E$），$R_L=3\ \mathrm{k\Omega}$，$\beta=50$，$r_{bb}=200\ \Omega$。求 Q 点及 $A_u$、$R_i$、$R_o$，并判断是否工作在放大区。

??? note "解答"
    **Q 点**：分压电流约 $0.24\ \mathrm{mA}\gg I_{BQ}\approx22\ \mu\mathrm{A}$，取 $U_{BE(\mathrm{on})}=0.7\ \mathrm{V}$。

    $$U_{BQ}\approx V_{CC}\frac{R_{B2}}{R_{B1}+R_{B2}}=2.4\ \mathrm{V},\qquad I_{EQ}\approx\frac{2.4-0.7}{1.5\ \mathrm{k\Omega}}\approx1.13\ \mathrm{mA},$$

    $$I_{CQ}=\frac{\beta}{1+\beta}I_{EQ}\approx1.11\ \mathrm{mA},\qquad U_{CEQ}=V_{CC}-I_{CQ}R_C-I_{EQ}R_E\approx7.0\ \mathrm{V}.$$

    $U_{CEQ}$ 远大于饱和压降且发射结正偏，工作于放大区。**小信号参数**：

    $$r_{be}=r_{bb}+(1+\beta)\frac{U_T}{I_{EQ}}\approx200\ \Omega+51\times\frac{26\ \mathrm{mV}}{1.13\ \mathrm{mA}}\approx1.37\ \mathrm{k\Omega},\qquad R_L'=R_C\parallel R_L=1.5\ \mathrm{k\Omega}.$$

    $$A_u=-\frac{\beta R_L'}{r_{be}}\approx-54.7,\qquad R_i=R_B\parallel r_{be}=8\ \mathrm{k\Omega}\parallel1.37\ \mathrm{k\Omega}\approx1.17\ \mathrm{k\Omega},\qquad R_o\approx3\ \mathrm{k\Omega}.$$

    其中 $R_B=R_{B1}\parallel R_{B2}=8\ \mathrm{k\Omega}$。增益约 $54.7$ 倍（$20\lg|A_u|\approx34.8\ \mathrm{dB}$）、反相；若 $R_s=2\ \mathrm{k\Omega}$，$A_{us}=A_uR_i/(R_i+R_s)\approx-20.2$，增益降到约 $37\%$。

!!! example "例 7.2（共集电路的指标）"
    共集电路（基极经 $R_B$ 接 $V_{CC}$，集电极接 $V_{CC}$，发射极经 $R_E$ 接地并经耦合电容接 $R_L$）：$V_{CC}=12\ \mathrm{V}$，$R_B=200\ \mathrm{k\Omega}$，$R_E=2\ \mathrm{k\Omega}$，$R_L=2\ \mathrm{k\Omega}$，$\beta=100$，$r_{bb}=200\ \Omega$，$R_s=0$。求 Q 点及 $A_u$、$R_i$、$R_o$，并说明它为何适合作缓冲级。

??? note "解答"
    **Q 点**：$R_E$ 折算到基极乘以 $(1+\beta)$，

    $$I_{BQ}=\frac{V_{CC}-U_{BE(\mathrm{on})}}{R_B+(1+\beta)R_E}=\frac{12-0.7}{200+101\times2}\ \mathrm{mA}\approx28\ \mu\mathrm{A},$$

    $$I_{EQ}=(1+\beta)I_{BQ}\approx2.84\ \mathrm{mA},\qquad U_{CEQ}=V_{CC}-I_{EQ}R_E\approx6.3\ \mathrm{V}.$$

    工作在放大区。**小信号参数**：$r_{be}\approx1.13\ \mathrm{k\Omega}$，$R_L'=R_E\parallel R_L=1\ \mathrm{k\Omega}$，$R_s'=R_s\parallel R_B=0$。

    $$A_u=\frac{(1+\beta)R_L'}{r_{be}+(1+\beta)R_L'}\approx\frac{101}{1.13+101}\approx0.989,$$

    $$R_i=R_B\parallel[r_{be}+(1+\beta)R_L']=200\ \mathrm{k\Omega}\parallel102.1\ \mathrm{k\Omega}\approx67.6\ \mathrm{k\Omega},$$

    $$R_o=R_E\parallel\frac{r_{be}+R_s'}{1+\beta}=2\ \mathrm{k\Omega}\parallel\frac{1.13\ \mathrm{k\Omega}}{101}\approx11\ \Omega.$$

    $A_u<1$ 但同相；$R_i$ 从共射的千欧级升到 $67.6\ \mathrm{k\Omega}$，$R_o$ 降到约 $11\ \Omega$；带 $2\ \mathrm{k\Omega}$ 负载时电流增益 $A_i\approx33$。前级只需提供很小的输入电流，负载却能获得较大电流，故适合作缓冲级。

!!! example "例 7.3（最大不失真幅度与失真判别）"
    发射极接地的共射电路（集电极经 $R_C$ 接 $V_{CC}$，输出经耦合电容接 $R_L$）：$V_{CC}=12\ \mathrm{V}$，$R_C=3\ \mathrm{k\Omega}$，$R_L=3\ \mathrm{k\Omega}$，$I_{CQ}=2\ \mathrm{mA}$，$U_{CEQ}=6\ \mathrm{V}$，$U_{CES}=0.3\ \mathrm{V}$。求最大不失真幅度并判断先出现哪种失真。

??? note "解答"
    $R_L'=R_C\parallel R_L=1.5\ \mathrm{k\Omega}$，两个方向的上限为

    $$I_{CQ}R_L'=2\ \mathrm{mA}\times1.5\ \mathrm{k\Omega}=3\ \mathrm{V},\qquad U_{CEQ}-U_{CES}=6-0.3=5.7\ \mathrm{V}.$$

    故 $U_{om}=3\ \mathrm{V}$（有效值约 $2.1\ \mathrm{V}$），截止方向先到，先出现**截止失真**，输出顶部被削平。

## 习题

1. 固定偏置共射电路：$R_B=300\ \mathrm{k\Omega}$，$r_{be}=1\ \mathrm{k\Omega}$，$R_C=3\ \mathrm{k\Omega}$，输出空载，$\beta=50$。求 $A_u$、$R_i$、$R_o$。
2. 共集电路电压增益小于 $1$，为什么仍能放大信号并常用作缓冲级？
3. 对例 7.1 的电路去掉旁路电容 $C_E$，写出 $A_u$ 的表达式，并用该例数据说明增益如何变化。

??? note "习题答案"
    **1.** $A_u=-\beta R_C/r_{be}=-50\times3/1=-150$（反相）；$R_i=R_B\parallel r_{be}=300\ \mathrm{k\Omega}\parallel1\ \mathrm{k\Omega}\approx1.0\ \mathrm{k\Omega}$；$R_o\approx R_C=3\ \mathrm{k\Omega}$。$R_i$ 主要由 $r_{be}$ 决定，增大 $R_B$ 作用有限；要增大 $R_i$，可减小 $I_{CQ}$ 以提高 $r_{be}$，或改用共集组态。

    **2.** 共集的电压增益略小于 $1$，但电流增益接近 $1+\beta$，带负载时仍为几十倍，功率增益可大于 $1$。它的 $R_i$ 大、$R_o$ 小，实现**阻抗变换**，前级只需提供很小的电流，后级却能输出较大的负载电流。

    **3.** 去掉 $C_E$ 后 $R_E$ 进入交流通路，引入串联负反馈，$A_u=-\beta R_L'/[r_{be}+(1+\beta)R_E]$。以例 7.1 的数据代入：$r_{be}\approx1.37\ \mathrm{k\Omega}$，$(1+\beta)R_E=51\times1.5\ \mathrm{k\Omega}=76.5\ \mathrm{k\Omega}$，分母约 $77.9\ \mathrm{k\Omega}$，故 $A_u\approx-0.96$，约为有 $C_E$ 时 $-54.7$ 的 $1/57$。

## 相关页面

- 先修：[双极型晶体管](bjt.md) 给出 $\beta$ 与放大区判据，[二极管及其应用电路](diode.md) 给出恒压降模型，[线性电路基础回顾](linear-circuit-review.md) 给出受控源与等效电源。
- 后续：[频率响应与多级放大](frequency-response.md) 把中频模型推广到频带，[反馈放大电路](feedback.md) 讨论 $R_E$ 与闭环，[运算放大电路](opamp.md) 用集成运放实现。
- 同源/对照：[场效应管](mosfet.md) 与 [场效应管放大电路](fet-amplifier.md) 给出对偶器件与组态，[差分放大电路](differential-amplifier.md) 以共射半边电路为单元。
- 应用：[功率放大与直流稳压电源](power-supply.md) 使用大信号摆幅与失真概念。
- 本区索引：[模拟电子技术](index.md) 给出阅读顺序与页面清单。
