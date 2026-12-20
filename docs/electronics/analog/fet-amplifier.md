# 场效应管放大电路

场效应管放大电路把栅源电压的变化变成漏极电流的变化，再在漏极电阻或负载上还原成电压。与双极型共射电路相比，它最突出的特点是输入电阻极高、热稳定性好、没有少数载流子存储，代价是在同样工作电流下跨导通常较小。本页从偏置电路出发，导出小信号模型与共源、共漏、共栅三种组态的增益和输入输出电阻，并给出与 BJT 三种组态的对应关系。

!!! tip "前置与后续"
    前置：[场效应管](mosfet.md) 的转移特性、输出特性与跨导，[基本放大电路](amplifier-basics.md) 的直流通路、交流通路、图解分析与受控源模型。后续：[频率响应与多级放大](frequency-response.md)、[电流源与有源负载](current-sources.md)、[小信号调谐放大器](tuned-amplifier.md)。

## 1. 偏置电路：分压式与自偏压

场效应管的类型多：有 N 沟道与 P 沟道之分，又有增强型与耗尽型之别。偏置电路的任务是根据管子类型提供合适的 $U_{GS}$ 与 $U_{DS}$，使管子稳定工作在恒流区（饱和区）。增强型 MOS 管需要正的栅源电压才能导通，耗尽型 MOS 管与结型场效应管在 $U_{GS}=0$ 时已导通，通常加负的栅源电压来控制电流。

!!! abstract "定义 1.1（分压偏置电路）"
    对 N 沟道增强型 MOS 管，由电源 $E_D$ 经 $R_1$、$R_2$ 分压提供栅极电位，源极经 $R_S$ 接地、漏极经 $R_D$ 接电源，便是**分压偏置电路**。栅极与源极电位分别为

    $$U_G=E_D\frac{R_2}{R_1+R_2},\qquad U_S=I_DR_S,$$

    故栅源电压满足直线方程

    $$U_{GS}=U_G-I_DR_S=E_D\frac{R_2}{R_1+R_2}-I_DR_S.$$

它与转移特性 $I_D=K(U_{GS}-U_{TN})^2$（耗尽型或 JFET 用 $I_D=I_{DSS}(1-U_{GS}/U_P)^2$）联立，即得静态工作点 $Q$。图解法就是画出这条偏置直线与转移特性曲线，取交点；解析法则是把直线方程代入平方律方程解一元二次方程，舍去不满足导通条件的根。

栅极串联的电阻 $R_G$ 上无直流电流，因而不产生直流压降、不影响 $Q$ 点；它的作用是提高交流输入电阻（通常取几兆欧），同时把栅极积累的电荷泄放到地，防止栅极悬空。

偏置电路中的 $R_S$ 引入直流负反馈以稳定工作点：若温度或器件离散使 $I_D$ 增大，则 $U_S=I_DR_S$ 升高，$U_{GS}=U_G-U_S$ 降低，进而把 $I_D$ 拉回。这与双极型分压式偏置中 $R_E$ 稳定 $I_C$ 的机制完全相同，只是 FET 的栅极不取电流，分压电阻可以取得很大。

!!! abstract "定义 1.2（自偏压电路）"
    对 N 沟道耗尽型 MOS 管或 N 沟道结型场效应管，令栅极经 $R_G$ 接地、源极经 $R_S$ 接地，则

    $$U_{GS}=-I_DR_S.$$

    栅源电压由漏极电流自身在 $R_S$ 上的压降提供，故称**自偏压电路**。

自偏压电路不需要额外的栅极电源，但它只能产生负的 $U_{GS}$，适用于耗尽型或 JFET；增强型 MOS 管要求正的 $U_{GS}$，必须用分压偏置或单独的正偏压电源。自偏压的静态工作点同样由 $I_D=I_{DSS}(1-U_{GS}/U_P)^2$ 与 $U_{GS}=-I_DR_S$ 联立求得，或用图解法取转移特性曲线与直线 $U_{GS}=-I_DR_S$ 的交点。

## 2. 小信号模型与跨导

场效应管是非线性器件，但在恒流区的静态工作点附近，增量之间近似成线性关系。把漏极电流写成 $i_D=f(u_{GS},u_{DS})$，在工作点处作全微分：

$$\mathrm{d}i_D=\left.\frac{\partial i_D}{\partial u_{GS}}\right|_{U_{DS}}\mathrm{d}u_{GS}+\left.\frac{\partial i_D}{\partial u_{DS}}\right|_{U_{GS}}\mathrm{d}u_{DS}.$$

!!! abstract "定义 2.1（低频小信号模型）"
    定义跨导 $g_m=\left.\partial i_D/\partial u_{GS}\right|_{U_{DS}}$、漏极输出电导 $g_{ds}=1/r_{ds}=\left.\partial i_D/\partial u_{DS}\right|_{U_{GS}}$。在低频小信号下，场效应管等效为：栅极与源极之间开路，漏极与源极之间为受控电流源 $g_mu_{gs}$ 并联 $r_{ds}$。这就是**低频小信号模型**。

模型中栅极开路是“电压控制”的直接体现：输入回路不取电流，所以输入电阻由外接的 $R_G$ 决定，而不是由器件本身决定。$r_{ds}$ 来自沟道长度调制效应，典型值为几十千欧到兆欧，它使单管电压增益不可能超过本征增益 $g_mr_{ds}$。

跨导可以写成工作电流的函数，从而看出工作点怎样影响增益。

!!! abstract "定理 2.2（跨导的表达式）"
    对增强型 MOS 管，饱和区 $I_D=K(U_{GS}-U_{TN})^2$，故

    $$g_m=2K(U_{GS}-U_{TN})=2\sqrt{KI_D}.$$

    对 JFET 或耗尽型 MOS 管，饱和区 $I_D=I_{DSS}(1-U_{GS}/U_P)^2$，故

    $$g_m=-\frac{2I_{DSS}}{U_P}\left(1-\frac{U_{GS}}{U_P}\right)=\frac{2\sqrt{I_DI_{DSS}}}{|U_P|}.$$

??? note "推导"
    **目标**：由平方律转移特性导出 $g_m=2K(U_{GS}-U_{TN})=2\sqrt{KI_D}$。

    **第一步**（求导）：$g_m=\partial I_D/\partial U_{GS}=2K(U_{GS}-U_{TN})$。

    **第二步**（换成电流）：由饱和区关系 $\sqrt{I_D}=\sqrt{K}(U_{GS}-U_{TN})$，代入第一步得 $g_m=2\sqrt{K}\sqrt{I_D}=2\sqrt{KI_D}$。

    **结论**：$g_m\propto\sqrt{I_D}$，电流增大到 4 倍，跨导只增大到 2 倍；增大宽长比 $W/L$（即增大 $K$）才是提高跨导的更有效手段。 $\square$

与双极型晶体管对比：BJT 的跨导 $g_m=I_C/U_T$ 与电流成正比，因此在小电流下也有可观跨导；FET 的跨导只随电流的平方根增长，同样 $1\ \text{mA}$ 电流下通常只有 $1\sim2\ \text{mA/V}$。这是 FET 放大电路的第一条设计约束：要得到高增益，就必须增大 $I_D$、增大 $W/L$，或采用有源负载来提高等效负载电阻。

高频时还要考虑极间电容 $C_{gs}$、$C_{gd}$ 与 $C_{ds}$。其中 $C_{gd}$ 跨接在输入与输出之间，会被密勒效应放大，与 BJT 的 $C_{b'c}$ 完全类似，详见 [频率响应与多级放大](frequency-response.md)。

## 3. 共源放大电路

共源极放大电路（common-source，CS）以栅极为输入、漏极为输出、源极为公共端，与双极型的共射电路对应。实用电路通常采用分压偏置，输入、输出经耦合电容 $C_1$、$C_2$ 接入，源极电阻 $R_S$ 两端并联旁路电容 $C_S$。

!!! abstract "定理 3.1（共源放大电路的性能指标）"
    在 $C_S$ 将 $R_S$ 交流短路的条件下，共源放大电路的

    $$R_i=R_G+R_1\parallel R_2\approx R_G,\qquad A_u=-g_mR_L^{\prime},\qquad R_o=r_{ds}\parallel R_D\approx R_D,$$

    其中 $R_L^{\prime}=r_{ds}\parallel R_D\parallel R_L$。负号表示输出与输入反相，增益与跨导成正比。

??? note "证明"
    **要证**：共源放大电路的 $R_i\approx R_G$、$A_u=-g_mR_L^{\prime}$、$R_o\approx R_D$。

    **已知**：(1) 栅极不取电流，输入回路只有 $R_G$ 与分压电阻 $R_1\parallel R_2$；(2) 源极被 $C_S$ 交流短路，$u_{gs}=u_i$；(3) 漏极交流负载为 $r_{ds}\parallel R_D\parallel R_L=R_L^{\prime}$；(4) $r_{ds}\gg R_D$。

    **第一步**（输入电阻）：从输入端看进去，$R_G$ 与 $R_1\parallel R_2$ 串联；因 $R_G$ 取兆欧级而分压电阻通常只有几百千欧，故 $R_i\approx R_G$。

    **第二步**（电压增益）：栅源电压 $u_{gs}=u_i$，受控电流 $g_mu_{gs}$ 从漏极流向源极，在 $R_L^{\prime}$ 上产生反相电压 $u_o=-g_mu_iR_L^{\prime}$，故 $A_u=-g_mR_L^{\prime}$。

    **第三步**（输出电阻）：令输入为零，则 $u_{gs}=0$、受控源断开，从输出端看进去只剩 $r_{ds}$ 与 $R_D$ 并联；因 $r_{ds}\gg R_D$，故 $R_o\approx R_D$。

    **结论**：共源与共射的三个公式一一对应，只需把 $\beta/r_{be}$ 换成 $g_m$、把 $r_{ce}$ 换成 $r_{ds}$；最大区别是 $R_i$ 由外接电阻决定，可以做到兆欧以上。 $\square$

若去掉旁路电容 $C_S$，$R_S$ 同时出现在直流与交流通路中，产生源极负反馈：

$$A_u=-\frac{g_mR_L^{\prime}}{1+g_mR_S}.$$

此时增益降为原来的 $1/(1+g_mR_S)$，但增益对 $g_m$ 的依赖减弱、线性与稳定性改善——这正是 [反馈放大电路](feedback.md) 中串联负反馈的雏形。实际设计常在“高增益”和“低失真、稳定”之间取舍：需要高增益时给 $R_S$ 并联旁路电容，需要线性放大时故意保留 $R_S$。

静态工作点与输出摆幅也要配合。饱和区要求 $U_{DS}\ge U_{GS}-U_{TN}$。设静态值为 $I_{DQ}$、$U_{DSQ}$，交流负载为 $R_L^{\prime}$，则最大不失真输出幅度的估算式为

$$U_{om}=\min\left\{I_{DQ}R_L^{\prime},\ U_{DSQ}-\left(U_{GSQ}-U_{TN}\right)\right\}.$$

两项中较小者先到极限：前一项对应截止方向（电流摆到零），后一项对应进入可变电阻区（饱和）。与共射电路用 $U_{CES}$ 作为饱和压降不同，MOS 管的“饱和边界”是 $U_{GS}-U_{TN}$（JFET 用 $U_{GS}-U_P$），它随工作点变化，这是 FET 放大电路图解法中必须注意的区别。

## 4. 共漏放大电路（源极输出器）

共漏极放大电路（common-drain，CD）以栅极为输入、源极为输出、漏极为交流公共端，又称**源极输出器**。它与双极型的射极跟随器对应：电压增益略小于 1、同相，输入电阻高、输出电阻低，适合作缓冲级与阻抗变换。

!!! abstract "定理 4.1（共漏放大电路的性能指标）"
    共漏放大电路采用自偏压时，

    $$R_i=R_G,\qquad A_u=\frac{g_mR_L^{\prime}}{1+g_mR_L^{\prime}},\qquad R_o=R_S\parallel r_{ds}\parallel\frac{1}{g_m}\approx R_S\parallel\frac{1}{g_m},$$

    其中 $R_L^{\prime}=r_{ds}\parallel R_S\parallel R_L$。$A_u$ 同相且小于 1，$R_o$ 只有千欧甚至几百欧量级。

??? note "证明"
    **要证**：共漏放大电路的 $R_i=R_G$、$A_u=g_mR_L^{\prime}/(1+g_mR_L^{\prime})$、$R_o\approx R_S\parallel(1/g_m)$。

    **已知**：(1) 栅极不取电流；(2) 漏极交流接地，输出电压取自源极；(3) 源极交流负载为 $r_{ds}\parallel R_S\parallel R_L=R_L^{\prime}$；(4) 受控电流源为 $g_mu_{gs}$，方向从漏极到源极。

    **第一步**（增益）：$u_o=g_mu_{gs}R_L^{\prime}$，而输入回路中 $u_i=u_{gs}+u_o=u_{gs}+g_mu_{gs}R_L^{\prime}$，两式相除得 $A_u=g_mR_L^{\prime}/(1+g_mR_L^{\prime})$。分母比分子多 1，故 $A_u<1$。

    **第二步**（输出电阻）：令输入为零（栅极接地），在输出端加测试电压 $u$、流入电流 $i$。此时 $u_{gs}=-u$，受控源电流为 $-g_mu$，方向从漏极到源极，等价于从源极向漏极流出 $g_mu$；与 $R_S$、$r_{ds}$ 的电流一起，得 $i=u/R_S+u/r_{ds}+g_mu$。

    **第三步**（整理）：$R_o=u/i=1/(1/R_S+1/r_{ds}+g_m)=R_S\parallel r_{ds}\parallel(1/g_m)$。

    **结论**：$R_i$ 由 $R_G$ 决定而极高，$R_o$ 被跨导折算后降到 $1/g_m$ 量级，增益接近 1，正是缓冲级需要的三项性质。 $\square$

共漏电路的直流电平也随 $U_{GS}$ 下移：源极电位比栅极低一个 $U_{GS}$。在直接耦合的多级电路中，这一特点可用来做直流电平移动（见 [电流源与有源负载](current-sources.md) 中关于电平移动的讨论），但也会吃掉一部分输出摆幅。

## 5. 共栅放大电路与三种组态对比

共栅极放大电路（common-gate，CG）以源极为输入、漏极为输出、栅极为交流公共端，与双极型的共基电路对应。它的输入电阻很低、频带宽、输入输出同相，通常用于高频放大器、共源-共栅级联与电流缓冲。

!!! abstract "定理 5.1（共栅放大电路的性能指标）"
    在 $r_{ds}$ 很大的近似下，共栅放大电路的

    $$R_i\approx\frac{1}{g_m},\qquad A_u\approx g_m(R_D\parallel R_L),\qquad R_o\approx R_D\parallel r_{ds}.$$

    输入信号从源极注入，栅极交流接地，故 $u_{gs}=-u_i$，输出与输入同相。

??? note "推导"
    **目标**：在 $r_{ds}\to\infty$ 的近似下导出共栅电路的 $R_i\approx1/g_m$ 与 $A_u\approx g_m(R_D\parallel R_L)$。

    **第一步**（增益）：栅极接地，$u_{gs}=-u_i$，受控源从漏极到源极的电流为 $g_mu_{gs}=-g_mu_i$，即从源极到漏极的电流为 $g_mu_i$；该电流流过 $R_D\parallel R_L$，得 $u_o=g_mu_i(R_D\parallel R_L)$，故 $A_u=g_m(R_D\parallel R_L)$ 且同相。

    **第二步**（输入电阻）：忽略 $r_{ds}$ 时，从源极流入管子的电流等于从漏极流出的电流 $g_mu_i$，故 $R_i=u_i/i_i=u_i/(g_mu_i)=1/g_m$。

    **结论**：共栅电路的输入电阻只有 $1/g_m$（几十到几百欧），电压增益与共源同量级但同相；低输入电阻使它适合与低阻信号源或共射级配合，构成共射-共基（cascode）结构。 $\square$

三种组态与 BJT 三种组态一一对应，可以用同一张表记忆：

| FET 组态 | BJT 对应 | 电压增益 | 输入电阻 | 输出电阻 | 典型用途 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 共源 | 共射 | 大，反相 | 由 $R_G$ 决定，很高 | $R_D$ | 电压放大主级 |
| 共漏 | 共集 | 略小于 1，同相 | 很高 | $1/g_m$ 量级，很低 | 缓冲、阻抗变换 |
| 共栅 | 共基 | 大，同相 | $1/g_m$，很低 | $R_D$ | 高频、宽带、cascode |

把 FET 与 BJT 放在一起看，FET 的优势集中在“栅极不取电流”：输入电阻由外接电阻决定、输入偏置电流几乎为零、没有少数载流子存储因而开关快。代价也很明确：同样电流下跨导较小、$g_m$ 随 $I_D$ 按平方根缓慢增长、$r_{ds}$ 有限使增益上限受本征增益限制，以及栅极氧化层需要过压保护与防静电措施。

## 6. 设计要点与典型应用

FET 放大电路的设计可以按“先定 Q 点、再算跨导、最后算三项指标”的顺序进行。

1. **选偏置形式**：增强型 MOS 用分压偏置；耗尽型 MOS 或 JFET 用自偏压，需要双电源或宽摆幅时也可用分压偏置。偏置电阻的比值决定 $U_G$，$R_S$ 决定直流负反馈的强弱。
2. **定 Q 点**：先由 $I_D$ 与转移特性求 $U_{GSQ}$，再检查 $U_{DSQ}\ge U_{GSQ}-U_{TN}$。若不在饱和区，需减小 $I_D$、增大 $R_D$ 或降低 $U_G$。同时用 $U_{om}$ 的表达式检查输出摆幅，避免截止或饱和失真先出现。
3. **算跨导**：由 $g_m=2\sqrt{KI_D}$ 或其实测值算出 $g_m$，再由 $A_u=-g_mR_L^{\prime}$ 算增益；若增益不足，应增大 $K$（$W/L$）或增大等效负载，而不是无限增大 $I_D$。
4. **摆输入输出电阻**：$R_i\approx R_G$ 决定前级信号源的负载效应；$R_o\approx R_D$ 决定带负载后的增益下降。需要低输出电阻时在末级加共漏缓冲；需要低输入电阻或宽频带时用共栅。
5. **处理电容**：源极旁路电容与耦合电容决定低频截止频率，$C_{gs}$ 与密勒放大后的 $C_{gd}$ 决定高频截止频率；多级放大时这二者共同决定通频带（见 [频率响应与多级放大](frequency-response.md)）。
6. **保护栅极**：MOS 管栅极不能悬空，输入回路应提供直流通路；实际使用与焊接时要防止静电击穿氧化层，电源上电顺序与信号幅度也要保证 $U_{GS}$ 不超过额定值。

在集成化场合，$R_D$ 与 $R_S$ 正被电流源取代：电流源提供稳定的直流偏置电流，同时以很高的动态电阻充当有源负载，使单级增益接近 $g_mr_{ds}$ 的本征极限。这类电路的结构与设计见 [电流源与有源负载](current-sources.md)，把共源与共栅级联则得到 [小信号调谐放大器](tuned-amplifier.md) 中常用的宽带高增益结构。

## 例题

!!! example "例 7.1（共源电路的 Q 点与增益）"
    共源放大电路：$R_1=390\ \text{k}\Omega$、$R_2=33\ \text{k}\Omega$、$R_G=3.3\ \text{M}\Omega$、$R_D=1.8\ \text{k}\Omega$、$R_S=820\ \Omega$、$R_L=2.2\ \text{k}\Omega$、$E_D=25\ \text{V}$；场效应管 $I_{DSS}=12.5\ \text{mA}$、$U_P=-4.4\ \text{V}$，$r_{ds}$ 很大可忽略。求静态工作点、$R_i$、$R_o$ 与 $A_u$。

??? note "解答"
    **静态工作点**：$U_G=25\times\dfrac{33}{390+33}\approx1.95\ \text{V}$，故 $U_{GS}=1.95-0.82I_D$（$I_D$ 以 $\text{mA}$ 计）。与 $I_D=12.5(1-U_{GS}/U_P)^2$ 联立，得两组解 $I_D=4.5\ \text{mA}$、$U_{GS}=-1.74\ \text{V}$ 与 $I_D=13.43\ \text{mA}$、$U_{GS}=-9.06\ \text{V}$。第二组 $U_{GS}<U_P$，管子已夹断，舍去。

    于是 $I_{DQ}=4.5\ \text{mA}$、$U_{GSQ}=-1.74\ \text{V}$，

    $$U_{DSQ}=E_D-I_{DQ}(R_D+R_S)=25-4.5\times(1.8+0.82)\approx13.2\ \text{V}.$$

    **跨导**：

    $$g_m=-\frac{2I_{DSS}}{U_P}\left(1-\frac{U_{GSQ}}{U_P}\right)=-\frac{2\times12.5}{-4.4}\left(1-\frac{-1.74}{-4.4}\right)\approx3.4\ \text{mA/V}.$$

    **指标**：$R_i=R_G+R_1\parallel R_2=3.3\ \text{M}\Omega+390\ \text{k}\Omega\parallel33\ \text{k}\Omega\approx3.3\ \text{M}\Omega$；

    $$A_u=-g_m(R_D\parallel R_L)=-3.4\times(1.8\parallel2.2)\approx-3.36,\qquad R_o\approx R_D=1.8\ \text{k}\Omega.$$

    增益只有 3.36 倍，原因是 $g_m$ 不大而负载电阻只有千欧量级；若把 $R_D$ 换成恒流源，同样的工作电流下增益会大幅提高。

!!! example "例 7.2（源极输出器的三项指标）"
    共漏电路：$R_G=2\ \text{M}\Omega$、$R_S=12\ \text{k}\Omega$、$R_L=12\ \text{k}\Omega$，$g_m=1\ \text{mA/V}$，$r_{ds}$ 可忽略。求 $R_i$、$R_o$ 与 $A_u$。

??? note "解答"
    $$R_i=R_G=2\ \text{M}\Omega,$$

    $$A_u=\frac{g_m(R_S\parallel R_L)}{1+g_m(R_S\parallel R_L)}=\frac{1\times6}{1+1\times6}=\frac{6}{7}\approx0.857,$$

    $$R_o=R_S\parallel\frac{1}{g_m}=12\ \text{k}\Omega\parallel1\ \text{k}\Omega\approx0.92\ \text{k}\Omega.$$

    增益不足 1，但输入电阻从共源的兆欧级再往上由 $R_G$ 保证，输出电阻却从共源的上千欧降到不足 $1\ \text{k}\Omega$。把它接在共源级之后，前级几乎不承受负载，后级却能提供较大的负载电流。

!!! example "例 7.3（自偏压 JFET 的 Q 点）"
    N 沟道 JFET：$I_{DSS}=8\ \text{mA}$、$U_P=-4\ \text{V}$，采用自偏压 $R_S=1\ \text{k}\Omega$、$R_G=1\ \text{M}\Omega$。求 $I_D$ 与 $U_{GS}$，并判断是否满足饱和条件。

??? note "解答"
    自偏压给出 $U_{GS}=-I_DR_S=-I_D$（$I_D$ 以 $\text{mA}$ 计），转移特性 $I_D=8(1-U_{GS}/(-4))^2=8(1+U_{GS}/4)^2$。代入 $U_{GS}=-I_D$：

    $$I_D=8\left(1-\frac{I_D}{4}\right)^2.$$

    展开得 $I_D^2-10I_D+16=0$，解得 $I_D=2\ \text{mA}$ 或 $8\ \text{mA}$。后者对应 $U_{GS}=-8\ \text{V}<U_P=-4\ \text{V}$，已夹断，舍去。

    故 $I_D=2\ \text{mA}$、$U_{GS}=-2\ \text{V}$，满足 $-4<U_{GS}<0$，管子工作在饱和区。

## 习题

1. N 沟道增强型 MOS 管分压偏置：$E_D=12\ \text{V}$、$R_1=200\ \text{k}\Omega$、$R_2=100\ \text{k}\Omega$、$R_S=1\ \text{k}\Omega$、$R_D=2\ \text{k}\Omega$、$K=0.5\ \text{mA/V}^2$、$U_{TN}=1\ \text{V}$。求 $I_D$、$U_{GS}$ 与 $U_{DS}$。
2. 共源电路 $R_G=1\ \text{M}\Omega$、分压电阻 $R_1=R_2=200\ \text{k}\Omega$、$R_D=5\ \text{k}\Omega$、$R_L=10\ \text{k}\Omega$、$g_m=2\ \text{mA/V}$、$r_{ds}$ 可忽略，源极有旁路电容。求 $A_u$、$R_i$ 与 $R_o$。
3. 共漏电路 $R_G=1\ \text{M}\Omega$、$R_S=4\ \text{k}\Omega$、$R_L=4\ \text{k}\Omega$、$g_m=2\ \text{mA/V}$、$r_{ds}$ 可忽略。求 $A_u$、$R_o$ 与 $R_i$，并说明它为什么适合作缓冲级。

??? note "习题答案"
    **1.** $U_G=12\times100/(300)=4\ \text{V}$，$U_{GS}=4-I_D$（$I_D$ 以 $\text{mA}$ 计）。由 $I_D=0.5(U_{GS}-1)^2=0.5(3-I_D)^2$ 得 $I_D^2-8I_D+9=0$，解得 $I_D\approx1.354\ \text{mA}$（另一根 $6.646\ \text{mA}$ 对应 $U_{GS}<U_{TN}$，舍去）。于是 $U_{GS}\approx2.646\ \text{V}$，$U_{DS}=12-1.354\times(2+1)\approx7.94\ \text{V}$，满足 $U_{DS}>U_{GS}-U_{TN}=1.646\ \text{V}$。

    **2.** $R_L^{\prime}=R_D\parallel R_L=5\parallel10=3.333\ \text{k}\Omega$，故 $A_u=-g_mR_L^{\prime}=-2\times3.333\approx-6.67$；$R_i=R_G+R_1\parallel R_2=1\ \text{M}\Omega+100\ \text{k}\Omega=1.1\ \text{M}\Omega$；$R_o\approx R_D=5\ \text{k}\Omega$。

    **3.** $R_L^{\prime}=R_S\parallel R_L=4\parallel4=2\ \text{k}\Omega$，$g_mR_L^{\prime}=4$，故 $A_u=4/(1+4)=0.8$；$R_o=R_S\parallel1/g_m=4\ \text{k}\Omega\parallel0.5\ \text{k}\Omega\approx0.444\ \text{k}\Omega$；$R_i=R_G=1\ \text{M}\Omega$。高输入电阻使它几乎不从信号源取电流，低输出电阻使它能驱动较重的负载，故适合作缓冲级。

## 相关页面

- 先修：[场效应管](mosfet.md)、[基本放大电路](amplifier-basics.md)、[线性电路基础回顾](linear-circuit-review.md)
- 后续：[频率响应与多级放大](frequency-response.md)、[差分放大电路](differential-amplifier.md)、[电流源与有源负载](current-sources.md)
- 应用：[小信号调谐放大器](tuned-amplifier.md)、[功率放大与直流稳压电源](power-supply.md)
- 附录：[符号表](../../appendix/notation.md)
