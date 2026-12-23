# 场效应管放大电路

场效应管（field-effect transistor，FET）放大电路用栅源电压控制漏极电流，栅极几乎不取电流，因而输入电阻很高。本页先由分压偏置与自偏压确定静态工作点（quiescent point，Q 点），建立小信号模型与跨导，再导出共源、共漏、共栅三种组态的增益与输入、输出电阻，最后讨论输出摆幅设计并与双极型晶体管（bipolar junction transistor，BJT）的组态对照。小信号结论只在中频、恒流区且输入幅度为几十毫伏以内成立，大信号摆幅须用恒流区边界另行核对。

!!! tip "前置与后续"
    前置：[场效应管](mosfet.md) 的转移特性、工作区判据与跨导；[基本放大电路](amplifier-basics.md) 的直流通路、交流通路与小信号分析；[线性电路基础回顾](linear-circuit-review.md) 的受控源与等效电源。
    后续：[频率响应与多级放大](frequency-response.md) 把中频模型推广到频带；[电流源与有源负载](current-sources.md) 用恒流源替代 $R_D$ 提高等效负载电阻。

## 1. 偏置电路：分压偏置与自偏压

偏置的任务是选定 $U_{GS}$ 与 $U_{DS}$，使管子稳定工作在恒流区。场效应管分为结型场效应管（junction field-effect transistor，JFET）与金属-氧化物-半导体场效应管（metal-oxide-semiconductor field-effect transistor，MOSFET）；增强型 N 沟道 MOSFET（NMOS）需要正的栅源电压，耗尽型 MOSFET 与 JFET 在 $U_{GS}=0$ 时已导通，通常加负的 $U_{GS}$ 控制电流。

!!! abstract "定义 1.1（分压偏置电路）"
    对 N 沟道 FET 采用分压偏置：$V_{DD}$ 经 $R_1$ 接栅极、栅极经 $R_2$ 接地，漏极经 $R_D$ 接 $V_{DD}$，源极经 $R_S$ 接地；输入经耦合电容 $C_1$ 接栅极，输出经 $C_2$ 从漏极接负载 $R_L$，$R_S$ 两端并联旁路电容 $C_S$。以地为参考，

    $$U_G=V_{DD}\frac{R_2}{R_1+R_2},\qquad U_{GS}=U_G-I_DR_S.$$

    $R_S$ 引入直流负反馈：$I_D$ 增大时，$R_S$ 上的压降升高、$U_{GS}$ 降低，从而稳定 Q 点。栅极不取电流，$R_1$、$R_2$ 可选得较大。增强型 NMOS 用 $I_D=K(U_{GS}-U_{TN})^2$，$U_{TN}>0$ 为开启电压、$K$ 为跨导常数；JFET/耗尽型用 $I_D=I_{DSS}(1-U_{GS}/U_P)^2$，$I_{DSS}$ 为 $U_{GS}=0$ 时的漏极电流、$U_P<0$ 为 N 沟道夹断电压。

!!! abstract "定义 1.2（自偏压电路）"
    对 N 沟道 JFET 或耗尽型 MOSFET，令栅极经 $R_G$ 接地、源极经 $R_S$ 接地、$V_{DD}$ 经 $R_D$ 接漏极，则

    $$U_{GS}=-I_DR_S.$$

    栅极经 $R_G$ 接地且不取直流电流，$U_{GS}$ 由 $I_D$ 在 $R_S$ 上的压降提供。自偏压只能产生负的 $U_{GS}$，适用于 $U_{GS}=0$ 时已导通的耗尽型 MOSFET 与 JFET；增强型 NMOS 需正的 $U_{GS}$，不能用自偏压。$R_G$ 为栅极提供直流通路并决定交流输入电阻，通常取兆欧级。

两种偏置的 Q 点都由偏置直线与转移特性联立求得；增强型 NMOS 的恒流区条件为 $U_{GS}>U_{TN}$ 且 $U_{DS}\ge U_{GS}-U_{TN}$，JFET/耗尽型为 $U_{GS}>U_P$、$U_{DS}\ge U_{GS}-U_P$。

## 2. 小信号模型与跨导

Q 点确定后，在 Q 点附近把增量关系线性化，得到只含线性元件的交流等效电路。

!!! abstract "定义 2.1（低频小信号模型）"
    设 FET 偏置在恒流区，输入幅度为几十毫伏以内、频率较低（极间电容可忽略），静态工作点为 $(U_{GSQ},I_{DQ},U_{DSQ})$。定义跨导与输出电阻

    $$g_m=\left.\frac{\partial i_D}{\partial u_{GS}}\right|_{U_{DS}},\qquad r_{ds}=\left.\frac{\partial u_{DS}}{\partial i_D}\right|_{U_{GS}}.$$

    在 Q 点附近，栅极与源极之间开路（$u_{gs}$ 为栅源小信号电压），漏极与源极之间为受控电流源 $g_m u_{gs}$ 并联 $r_{ds}$。$r_{ds}$ 来自沟道长度调制，典型值为几十千欧到兆欧，它使单管电压增益不超过本征增益 $g_mr_{ds}$；栅极不取电流，输入电阻由外接电阻决定。

!!! abstract "定理 2.1（跨导的表达式）"
    在恒流区，增强型 NMOS 的跨导为

    $$g_m=2K(U_{GS}-U_{TN})=2\sqrt{KI_D};$$

    JFET 或耗尽型 MOSFET 为

    $$g_m=-\frac{2I_{DSS}}{U_P}\left(1-\frac{U_{GS}}{U_P}\right)=\frac{2\sqrt{I_DI_{DSS}}}{|U_P|}.$$

    两式说明 $g_m$ 随 $I_D$ 变化：电流增大到 4 倍，跨导只增大到 2 倍；增大宽长比（增大 $K$）可在同样电流下提高 $g_m$。

??? note "推导"
    **目标**：由平方律转移特性导出定理 2.1 中的跨导表达式。

    **已知**：定义 1.1 的平方律转移特性；$g_m=\partial I_D/\partial U_{GS}$（恒流区中忽略沟道长度调制）。

    **第一步（增强型）**：求导得 $g_m=2K(U_{GS}-U_{TN})$；由 $\sqrt{I_D}=\sqrt{K}(U_{GS}-U_{TN})$ 代入得 $g_m=2\sqrt{KI_D}$。

    **第二步（JFET/耗尽型）**：求导得 $g_m=-\frac{2I_{DSS}}{U_P}(1-\frac{U_{GS}}{U_P})$；用 $1-\frac{U_{GS}}{U_P}=\sqrt{I_D/I_{DSS}}$ 及 $U_P<0$ 得 $g_m=\frac{2\sqrt{I_DI_{DSS}}}{|U_P|}$。

    **结论**：$I_D\to0$ 时 $g_m\to0$，$I_D=I_{DSS}$ 时 $g_m=2I_{DSS}/|U_P|$，与直接求导一致。$\square$

与 BJT 比较：BJT 的跨导 $g_m=I_{CQ}/U_T$（$I_{CQ}$ 为静态集电极电流，$U_T=kT/q\approx26\ \mathrm{mV}$）与静态电流成正比，而 FET 的 $g_m$ 只随 $\sqrt{I_D}$ 增长；在 $1\ \mathrm{mA}$ 工作电流下 FET 的 $g_m$ 通常只有 $1\sim2\ \mathrm{mA/V}$。FET 提高增益需增大 $K$（$W/L$）、$I_D$ 或采用有源负载。

## 3. 共源、共漏、共栅三种组态

把定义 2.1 的小信号模型代入交流通路（耦合、旁路电容中频短路，直流电源接地），即得共源（common-source，CS）、共漏（common-drain，CD）、共栅（common-gate，CG）三种组态。记输入、输出小信号电压为 $u_i$、$u_o$，电压增益 $A_u=u_o/u_i$，输入电阻 $R_i$ 从输入端看入，输出电阻 $R_o$ 令输入置零后从输出端看入。

!!! abstract "定理 3.1（共源电路的指标）"
    分压偏置共源电路在 $C_S$ 将 $R_S$ 交流短路、中频、小信号且 $r_{ds}\gg R_D$ 时，

    $$R_i=R_1\parallel R_2,\qquad A_u=-g_mR_L',\qquad R_o=r_{ds}\parallel R_D\approx R_D,$$

    其中 $R_L'=r_{ds}\parallel R_D\parallel R_L$。负号表示输出与输入反相；若信号源电压为 $u_s$、内阻为 $R_s$，则源电压增益 $A_{us}=A_uR_i/(R_i+R_s)$。去掉 $C_S$ 后 $R_S$ 进入交流通路，在 $r_{ds}$ 很大的近似下 $A_u=-g_mR_L'/(1+g_mR_S)$，增益下降但线性与稳定性改善（见 [反馈放大电路](feedback.md)）。

??? note "证明"
    **要证**：共源电路的 $R_i=R_1\parallel R_2$、$A_u=-g_mR_L'$、$R_o\approx R_D$ 与 $A_{us}=A_uR_i/(R_i+R_s)$。

    **已知**：定义 2.1；栅极不取电流；$C_S$ 使源极交流接地，$u_{gs}=u_i$；漏极交流负载为 $R_L'=r_{ds}\parallel R_D\parallel R_L$；$r_{ds}\gg R_D$。

    **第一步（输入电阻）**：栅极不取电流，输入回路只有 $R_1$、$R_2$ 到交流地，故 $R_i=R_1\parallel R_2$。

    **第二步（电压增益）**：$u_{gs}=u_i$，受控电流 $g_m u_{gs}$ 由漏极流向源极，在 $R_L'$ 上产生反相电压 $u_o=-g_m u_iR_L'$，故 $A_u=-g_mR_L'$。

    **第三步（输出电阻与源增益）**：令输入为零，$u_{gs}=0$、受控源断开，从输出端看入为 $r_{ds}\parallel R_D\approx R_D$；$u_i=u_sR_i/(R_i+R_s)$ 给出 $A_{us}=A_uR_i/(R_i+R_s)$。

    **结论**：$r_{ds}\to\infty$ 时 $R_o\to R_D$、$R_L'\to R_D\parallel R_L$；共源与共射的三个公式一一对应。$\square$

!!! abstract "推论 3.1（共漏电路的指标）"
    共漏电路以栅极为输入、源极为输出、漏极交流接地，又称源极输出器；采用自偏压，记 $R_L'=r_{ds}\parallel R_S\parallel R_L$。在 $r_{ds}\gg R_S,R_L$ 时

    $$R_i=R_G,\qquad A_u=\frac{g_mR_L'}{1+g_mR_L'},\qquad R_o=R_S\parallel r_{ds}\parallel\frac{1}{g_m}\approx R_S\parallel\frac{1}{g_m}.$$

    $A_u$ 同相且小于 1；$R_i$ 很高、$R_o$ 很低，适合作缓冲与阻抗变换级。

??? note "证明（共漏）"
    **要证**：共漏电路的 $R_i=R_G$、$A_u=g_mR_L'/(1+g_mR_L')$ 与 $R_o=R_S\parallel r_{ds}\parallel(1/g_m)$。

    **已知**：定义 2.1；栅极不取电流；自偏压下栅极经 $R_G$ 接地，漏极交流接地，输出电压取自源极；源极交流负载为 $R_L'=r_{ds}\parallel R_S\parallel R_L$。

    **第一步（增益）**：$u_o=g_m u_{gs}R_L'$，输入回路 $u_i=u_{gs}+u_o=(1+g_mR_L')u_{gs}$，故 $A_u=g_mR_L'/(1+g_mR_L')$，同相且小于 1。

    **第二步（输出电阻）**：令输入为零（栅极接地），在输出端加测试电压 $u$、流入电流 $i$；此时 $u_{gs}=-u$，受控源与 $R_S$、$r_{ds}$ 的总电流为 $i=u/R_S+u/r_{ds}+g_m u$，故 $R_o=u/i=R_S\parallel r_{ds}\parallel(1/g_m)$。

    **结论**：$R_L\to0$ 时 $A_u\to0$，$R_L\to\infty$ 时 $A_u\to1$；$R_i$ 由 $R_G$ 决定，$R_o$ 被跨导折算到 $1/g_m$ 量级。$\square$

!!! abstract "推论 3.2（共栅电路的指标）"
    共栅电路以源极为输入、漏极为输出、栅极交流接地。在 $r_{ds}\gg R_D,R_L$ 时

    $$R_i\approx\frac{1}{g_m},\qquad A_u\approx g_m(R_D\parallel R_L),\qquad R_o\approx R_D\parallel r_{ds}.$$

    $u_{gs}=-u_i$，故输出与输入同相；输入电阻低、频带宽，常用于高频放大、电流缓冲与共源-共栅（cascode）级联。

??? note "证明（共栅）"
    **要证**：共栅电路的 $R_i\approx1/g_m$、$A_u\approx g_m(R_D\parallel R_L)$ 与 $R_o\approx R_D\parallel r_{ds}$。

    **已知**：定义 2.1；栅极交流接地；输入加在源极，$u_{gs}=-u_i$；$r_{ds}$ 很大，近似取 $r_{ds}\to\infty$。

    **第一步（电压增益）**：受控电流 $g_mu_{gs}=-g_mu_i$（由漏极流向源极），即由源极向漏极流入 $g_mu_i$，该电流流过 $R_D\parallel R_L$，得 $u_o=g_mu_i(R_D\parallel R_L)$，故 $A_u=g_m(R_D\parallel R_L)$ 且同相。

    **第二步（输入电阻）**：忽略 $r_{ds}$ 时，从源极流入管子的电流为 $g_mu_i$，故 $R_i=u_i/(g_mu_i)=1/g_m$。

    **结论**：共栅的电压增益与共源同量级但同相；低输入电阻使它适合低阻信号源或与共源组成共源-共栅级联。$\square$

## 4. Q 点与输出摆幅设计

Q 点既要保证管子工作在恒流区，又要给输出留出摆幅。与 BJT 用固定的集电极—发射极饱和压降 $U_{CES}$ 不同，FET 的恒流区边界 $U_{DS}=U_{GS}-U_{TN}$ 随工作点移动，因此偏置、交流负载与输出摆幅必须一起核对。

!!! abstract "定理 4.1（共源电路最大不失真输出幅度的估算）"
    设增强型 NMOS 共源电路有源极旁路电容，交流负载 $R_L'=r_{ds}\parallel R_D\parallel R_L$，静态工作点为 $(I_{DQ},U_{DSQ},U_{GSQ})$，忽略截止区残余电流；作偏置估算时把恒流区边界取为 Q 点值 $U_{DS}=U_{GSQ}-U_{TN}$。则输出不失真正弦峰值至多为

    $$U_{om}=\min\left\{I_{DQ}R_L',\ U_{DSQ}-(U_{GSQ}-U_{TN})\right\}.$$

    前一项对应截止方向（漏极电流降到零），后一项对应进入可变电阻区；对 JFET/耗尽型把 $U_{GSQ}-U_{TN}$ 换成 $U_{GSQ}-U_P$。两项相等时 Q 点位于允许摆幅的中点。该式忽略栅极交流摆幅对边界的影响，用于偏置设计；大信号时应按输出特性核对。

??? note "推导"
    **目标**：由交流负载线与两个工作区边界导出定理 4.1 的 $U_{om}$。

    **已知**：交流负载线过 Q 点、斜率为 $-1/R_L'$；截止边界为 $i_D=0$，恒流区边界为 $u_{DS}=u_{GS}-U_{TN}$，输出以 Q 点为中心作正弦摆动。

    **第一步（截止方向）**：漏极电流从 $I_{DQ}$ 降到零时，沿负载线的电压上升量为 $I_{DQ}R_L'$，故输出正半周峰值不能超过 $I_{DQ}R_L'$，否则进入截止区、顶部削平。

    **第二步（恒流区方向）**：漏源电压从 $U_{DSQ}$ 降到 $U_{GSQ}-U_{TN}$ 后不能再降，故输出负半周峰值不能超过 $U_{DSQ}-(U_{GSQ}-U_{TN})$，否则进入可变电阻区、底部削平。

    **第三步（取较小者）**：峰值须同时满足两个边界，故 $U_{om}=\min\{I_{DQ}R_L',\ U_{DSQ}-(U_{GSQ}-U_{TN})\}$；两项相等时 Q 点居中。

    **结论**：摆幅由先到的边界决定；$R_L\to\infty$ 时 $R_L'$ 由 $r_{ds}\parallel R_D$ 决定，截止方向上限随之增大，而恒流区方向上限不变。$\square$

设计时按以下顺序核对：

1. **定 Q 点**：由目标 $I_D$ 与转移特性求 $U_{GSQ}$，再选 $R_D$、$R_S$ 使 $U_{DSQ}\ge U_{GSQ}-U_{TN}$；$R_S$ 带来的裕量损失与所需 $g_m$ 要一并考虑。
2. **检查摆幅**：用带载的 $R_L'$（不是 $R_D$）代入定理 4.1；截止方向受限时增大 $I_{DQ}$ 或 $R_L'$，恒流区方向受限时增大 $U_{DSQ}$ 或降低 $I_{DQ}$，使两项接近。
3. **算跨导与增益**：由 $g_m=2\sqrt{KI_{DQ}}$ 算 $g_m$，再由 $A_u=-g_mR_L'$ 算增益；增益不足时优先增大 $K$（$W/L$）或采用有源负载，而不是无限增大 $I_D$。
4. **兼顾输入、输出电阻**：$R_i$ 由分压电阻或 $R_G$ 决定，$R_o$ 主要由 $R_D$ 决定；需要低输出电阻时加共漏缓冲，需要低输入电阻或宽频带时用共栅。

常见错误：有 $C_S$ 时仍把 $R_S$ 计入增益；把 $U_{GSQ}-U_{TN}$ 当成固定压降；用空载 $R_D$ 代替带载 $R_L'$ 检查摆幅。MOSFET 栅极不能悬空，输入回路必须有直流通路。

## 5. 与 BJT 组态对照

FET 的 CS、CD、CG 分别与 BJT 的共射（common-emitter，CE）、共集（common-collector，CC）、共基（common-base，CB）对偶：BJT 的电流放大系数 $\beta$ 与基极—发射极小信号电阻 $r_{be}$ 之比对应 FET 的 $g_m$，输出电阻 $r_{ce}$ 对应 $r_{ds}$。三种组态的关键指标与用途如下：

| FET 组态 | BJT 对应 | $A_u$ | $R_i$ / $R_o$ | 典型用途 |
| :--- | :--- | :--- | :--- | :--- |
| 共源 CS | 共射 CE | $-g_mR_L'$，反相 | 高（$R_1\parallel R_2$）/ $\approx R_D$ | 电压放大主级 |
| 共漏 CD | 共集 CC | $\frac{g_mR_L'}{1+g_mR_L'}$，同相，略小于 1 | $R_G$ / $\approx R_S\parallel1/g_m$ | 缓冲、阻抗变换 |
| 共栅 CG | 共基 CB | $+g_m(R_D\parallel R_L)$，同相 | $\approx1/g_m$ / $\approx R_D$ | 宽带、共源-共栅级联 |

FET 的优势集中在栅极不取电流：输入电阻可由外接电阻决定，没有少数载流子存储，开关速度快。代价是跨导较小，且 $r_{ds}$ 有限使单管增益受本征增益 $g_mr_{ds}$ 限制；栅极氧化层还需防静电与过压保护。高频时 $C_{gd}$ 的密勒效应限制带宽（见 [频率响应与多级放大](frequency-response.md)）；用有源负载代替 $R_D$ 可把增益提高到接近 $g_mr_{ds}$（见 [电流源与有源负载](current-sources.md)）；共源-共栅级联则用于宽带高增益（见 [小信号调谐放大器](tuned-amplifier.md)）。

## 例题

!!! example "例 6.1（共源电路的 Q 点与指标）"
    分压偏置共源 JFET 电路：$V_{DD}=25\ \mathrm{V}$，$R_1=390\ \mathrm{k\Omega}$，$R_2=33\ \mathrm{k\Omega}$，$R_D=1.8\ \mathrm{k\Omega}$，$R_S=820\ \Omega$，$R_L=2.2\ \mathrm{k\Omega}$，$I_{DSS}=12.5\ \mathrm{mA}$，$U_P=-4.4\ \mathrm{V}$，$r_{ds}$ 可忽略，$R_S$ 有旁路电容。求 Q 点、$g_m$、$A_u$、$R_i$ 与 $R_o$。

??? note "解答"
    **Q 点**：$U_G=25\times\frac{33}{390+33}\approx1.95\ \mathrm{V}$，故 $U_{GS}=1.95-0.82I_D$（$I_D$ 以 $\mathrm{mA}$ 计）。与 $I_D=12.5(1-U_{GS}/U_P)^2$ 联立得 $I_{DQ}=4.5\ \mathrm{mA}$、$U_{GSQ}=-1.74\ \mathrm{V}$；另一解 $13.4\ \mathrm{mA}$ 给出 $U_{GS}\approx-9.1\ \mathrm{V}<U_P$，已夹断，舍去。

    $$U_{DSQ}=25-4.5\times(1.8+0.82)\approx13.2\ \mathrm{V},$$

    满足 $U_{GSQ}>U_P$ 且 $U_{DSQ}\ge U_{GSQ}-U_P\approx2.66\ \mathrm{V}$，工作在恒流区。

    **指标**：

    $$g_m=\frac{2\sqrt{I_{DQ}I_{DSS}}}{|U_P|}=\frac{2\sqrt{4.5\times12.5}}{4.4}\approx3.4\ \mathrm{mA/V},$$

    $$R_L'=R_D\parallel R_L=1.8\parallel2.2\approx0.99\ \mathrm{k\Omega},\qquad A_u=-g_mR_L'\approx-3.4,$$

    $$R_i=R_1\parallel R_2=390\parallel33\approx30.4\ \mathrm{k\Omega},\qquad R_o\approx R_D=1.8\ \mathrm{k\Omega}.$$

!!! example "例 6.2（分压偏置与输出摆幅设计）"
    增强型 NMOS 共源电路：$V_{DD}=12\ \mathrm{V}$，$U_{TN}=2\ \mathrm{V}$，$K=0.5\ \mathrm{mA/V^2}$，要求 $I_{DQ}\approx1\ \mathrm{mA}$；取 $R_S=1\ \mathrm{k\Omega}$、$R_D=6.8\ \mathrm{k\Omega}$、$R_L=3\ \mathrm{k\Omega}$。求 $U_{GSQ}$ 与所需的 $U_G$，取标称分压电阻，并检查恒流区与最大不失真输出幅度。

??? note "解答"
    **Q 点**：由 $I_D=K(U_{GS}-U_{TN})^2$ 得

    $$U_{GSQ}=U_{TN}+\sqrt{\frac{I_{DQ}}{K}}=2+\sqrt{2}\approx3.41\ \mathrm{V},$$

    故 $U_G=U_{GSQ}+I_{DQ}R_S\approx4.41\ \mathrm{V}$，分压比 $R_2/(R_1+R_2)\approx0.368$；取 $R_1=22\ \mathrm{k\Omega}$、$R_2=13\ \mathrm{k\Omega}$（$U_G\approx4.46\ \mathrm{V}$），得 $I_D\approx1.03\ \mathrm{mA}$、$U_{GS}\approx3.43\ \mathrm{V}$。

    **恒流区**：$U_{DSQ}=12-I_D(R_D+R_S)\approx12-1.03\times7.8\approx3.96\ \mathrm{V}$；$U_{GS}-U_{TN}\approx1.43\ \mathrm{V}$，$U_{DSQ}>1.43\ \mathrm{V}$，满足恒流区条件。

    **摆幅**：$R_L'=R_D\parallel R_L=6.8\parallel3\approx2.08\ \mathrm{k\Omega}$，

    $$U_{om}=\min\{I_{DQ}R_L',\ U_{DSQ}-(U_{GSQ}-U_{TN})\}\approx\min\{2.14,\ 2.53\}\ \mathrm{V}=2.14\ \mathrm{V}.$$

    截止方向先到，输出峰值约 $2.1\ \mathrm{V}$。

## 习题

1. N 沟道 JFET 自偏压电路：$I_{DSS}=8\ \mathrm{mA}$、$U_P=-4\ \mathrm{V}$、$R_S=1\ \mathrm{k\Omega}$、$R_G=1\ \mathrm{M\Omega}$、$R_D=3\ \mathrm{k\Omega}$、$V_{DD}=12\ \mathrm{V}$。求 $I_D$、$U_{GS}$、$U_{DS}$，并判断是否工作在恒流区。
2. 共漏电路：$R_G=1\ \mathrm{M\Omega}$、$R_S=4\ \mathrm{k\Omega}$、$R_L=4\ \mathrm{k\Omega}$、$g_m=2\ \mathrm{mA/V}$、$r_{ds}$ 可忽略。求 $A_u$、$R_o$ 与 $R_i$，并说明它为什么适合作缓冲级。

??? note "习题答案"
    **1.** 自偏压给出 $U_{GS}=-I_DR_S=-I_D$（$I_D$ 以 $\mathrm{mA}$ 计），转移特性为 $I_D=8(1-U_{GS}/U_P)^2=8(1+U_{GS}/4)^2$。代入得 $I_D=8(1-I_D/4)^2$，即 $I_D^2-10I_D+16=0$，解得 $I_D=2\ \mathrm{mA}$ 或 $8\ \mathrm{mA}$；后者对应 $U_{GS}=-8\ \mathrm{V}<U_P=-4\ \mathrm{V}$，已夹断，舍去。故 $I_D=2\ \mathrm{mA}$、$U_{GS}=-2\ \mathrm{V}$，$U_{DS}=12-2\times(3+1)=4\ \mathrm{V}$。又 $U_{GS}>U_P$ 且 $U_{DS}\ge U_{GS}-U_P=2\ \mathrm{V}$，工作在恒流区。

    **2.** $R_L'=R_S\parallel R_L=4\parallel4=2\ \mathrm{k\Omega}$，$g_mR_L'=4$，故 $A_u=4/(1+4)=0.8$；$R_o=R_S\parallel1/g_m=4\ \mathrm{k\Omega}\parallel0.5\ \mathrm{k\Omega}\approx0.444\ \mathrm{k\Omega}$；$R_i=R_G=1\ \mathrm{M\Omega}$。高输入电阻使它几乎不从信号源取电流，低输出电阻使它能够驱动较重负载，故适合作缓冲级。

## 相关页面

- 先修：[场效应管](mosfet.md) 与 [线性电路基础回顾](linear-circuit-review.md)：转移特性、工作区判据与受控源模型。
- 对照：[基本放大电路](amplifier-basics.md) 与 [双极型晶体管](bjt.md)：BJT 组态、直流通路与小信号模型。
- 后续：[频率响应与多级放大](frequency-response.md) 与 [电流源与有源负载](current-sources.md)：高频模型与有源负载。
- 关联：[反馈放大电路](feedback.md)、[差分放大电路](differential-amplifier.md)、[小信号调谐放大器](tuned-amplifier.md)、[功率放大与直流稳压电源](power-supply.md)：源极负反馈、FET 差分对、共源-共栅级联与大信号应用。
- 本区索引：[模拟电子技术](index.md)：阅读顺序与页面清单。
