# 双极型晶体管

双极型晶体管（bipolar junction transistor，BJT）用极小的基极电流控制较大的集电极电流，是模拟电路中最基本的电流控制器件。本页从结构与载流子运动出发，给出电流放大系数、输入与输出特性、三个工作区，最后讨论温度影响和偏置稳定性。

!!! tip "前置与后续"
    前置：[线性电路基础回顾](linear-circuit-review.md) 中的 KCL 与参考方向；[半导体基础与 PN 结](semiconductor.md) 中的少子扩散、质量作用定律与 PN 结伏安特性；[二极管及其应用电路](diode.md) 中的恒压降模型。
    后续：[基本放大电路](amplifier-basics.md) 用本页的器件特性分析放大电路；[频率响应与多级放大](frequency-response.md) 以本页的器件为基础建立高频模型。
    关联：[场效应管](mosfet.md) 是电压控制的三端器件，可与本页的电流控制方式对照。

## 1. 结构与载流子运动

BJT 的放大能力来自极薄的基区：基极只补充复合损失的一小部分电流，却控制着集电极的大电流。

!!! abstract "定义 1.1（BJT 的结构）"
    BJT 由发射区、基区、集电区三个半导体区组成，中间形成发射结与集电结两个 PN 结，并引出基极 B、发射极 E、集电极 C 三个电极。按掺杂类型分为 NPN 与 PNP 两种。以下以 NPN 为例，取 $I_B$、$I_C$ 流入管子、$I_E$ 流出管子为正，端电压记为 $U_{BE}$、$U_{CE}$；PNP 的电流方向与电压极性同时反号。

    工艺要求三点：发射区重掺杂，使注入基区的载流子足够多；基区极薄且轻掺杂，使载流子来不及复合就到达集电结；集电区面积大、掺杂轻，便于收集载流子并承受较高反压。任一条不满足，BJT 就退化为两个串联的二极管。

在发射结正偏、集电结反偏的偏置下，NPN 管中载流子的运动可分为五步：

1. 发射结正偏，发射区的多子（电子）大量注入基区；
2. 电子在薄基区中扩散，只有约 $1\%$ 与空穴复合；
3. 其余电子到达集电结边缘，被反偏电场拉入集电区，形成 $I_C$；
4. 基区因复合失去的空穴由基极电源补充，形成 $I_B$；
5. 反偏集电结中的少子漂移形成很小的反向电流，硅管中可忽略，但随温度迅速增大。

由基尔霍夫电流定律（KCL），$I_E=I_B+I_C$；因为 $I_B$ 很小，$I_E\approx I_C$。

## 2. 电流放大系数

载流子的分配比例用两个无量纲系数描述；在发射结正偏、集电结反偏的偏置下，它们近似为常数，但会随工作电流与温度变化。

!!! abstract "定义 2.1（共射与共基电流放大系数）"
    在发射结正偏、集电结反偏的偏置下，定义

    $$\beta=\frac{I_C}{I_B},\qquad \alpha=\frac{I_C}{I_E}.$$

    $\beta$ 为共射（common-emitter，CE；发射极为输入、输出公共端）接法的直流电流放大系数，典型 $20\sim200$；$\alpha$ 为共基（common-base，CB；基极为公共端）接法的直流电流放大系数，总小于 $1$，典型 $0.95\sim0.99$。$\beta$ 大表示基极微小的电流变化能控制较大的集电极电流。

!!! abstract "定理 2.1（两个电流放大系数的关系）"
    在发射结正偏、集电结反偏的偏置下，由 KCL $I_E=I_B+I_C$ 与定义 2.1，有

    $$\alpha=\frac{\beta}{1+\beta},\qquad \beta=\frac{\alpha}{1-\alpha}.$$

    $\beta\gg1$ 时 $\alpha\approx1$。

??? note "证明"
    **要证**：$\alpha=\dfrac{\beta}{1+\beta}$ 且 $\beta=\dfrac{\alpha}{1-\alpha}$。

    **已知**：定义 2.1 的 $\beta=I_C/I_B$、$\alpha=I_C/I_E$；KCL 给出 $I_E=I_B+I_C$。

    **第一步**：由 $I_C=\beta I_B$ 得 $I_E=(1+\beta)I_B$，故 $\alpha=I_C/I_E=\beta/(1+\beta)$。

    **第二步**：由 $I_B=I_E-I_C$ 与 $I_C=\alpha I_E$ 得 $\beta=I_C/I_B=\alpha/(1-\alpha)$。

    **结论**：两式互为反函数；$\beta\gg1$ 时 $\alpha\approx1$，反之 $\alpha\to1$ 时 $\beta$ 对 $\alpha$ 的变化极敏感。$\square$

放大的能量来自直流电源；BJT 只是用 $I_B$ 控制 $I_C$ 的电流控制电流源，不能用输入功率解释输出功率的来源（见 [基本放大电路](amplifier-basics.md)）。

## 3. 输入特性与输出特性

BJT 可看成双口网络：输入端口是发射结，输出端口是集电结回路。固定一个端口的量，观察另一个端口的响应，就得到下面两条曲线。

!!! abstract "定义 3.1（输入特性与输出特性）"
    共射接法的**输入特性**是 $U_{CE}$ 固定时 $I_B$ 与 $U_{BE}$ 的关系。它形如正偏二极管：$U_{BE}$ 低于死区电压（硅管约 $0.5\ \mathrm{V}$）时 $I_B\approx0$，超过后 $I_B$ 指数上升；工程上常取硅管 $U_{BE(\mathrm{on})}\approx0.7\ \mathrm{V}$、锗管 $0.3\ \mathrm{V}$ 作为导通判据。$U_{CE}$ 从 $0$ 增大到 $1\ \mathrm{V}$ 以上时曲线略向右移：集电结反偏使基区有效宽度变窄（基区宽度调制），同样的 $U_{BE}$ 下 $I_B$ 略减。

    共射接法的**输出特性**是 $I_B$ 固定时 $I_C$ 与 $U_{CE}$ 的关系，是一族以 $I_B$ 为参量的曲线。当 $U_{CE}$ 很小时 $I_C$ 随 $U_{CE}$ 迅速上升；$U_{CE}$ 增大后曲线近似水平，同一 $U_{CE}$ 下各条曲线的间距约为 $\beta I_B$；$I_B=0$ 时 $I_C\approx0$。曲线的轻微上翘来自基区宽度调制，工程近似中常忽略。

## 4. 三个工作区

输出特性按 $U_{CE}$ 与 $I_B$ 分为三个区；下面给出三者的偏置条件、判据与用途。

!!! abstract "定义 4.1（放大区、饱和区与截止区）"
    **放大区**（active region）：发射结正偏、集电结反偏，$I_C=\beta I_B$ 且几乎与 $U_{CE}$ 无关。只有在这个区，$I_C$ 才受 $I_B$ 控制，是模拟放大的唯一工作区。

    **饱和区**（saturation region）：发射结与集电结都正偏，$U_{CE}$ 很小，硅管 $U_{CES}\approx0.3\ \mathrm{V}$；$I_C$ 由外电路决定，出现 $I_C<\beta I_B$，$I_B$ 再增大也不能使 $I_C$ 明显增大。

    **截止区**（cut-off region）：发射结未导通或反偏，$I_B\approx0$，$I_C\approx0$（硅管只有纳安级漏电流）。

| 工作区 | 发射结 | 集电结 | 判据 | 典型用途 |
| :--- | :--- | :--- | :--- | :--- |
| 放大区 | 正偏 | 反偏 | $I_C=\beta I_B$，$U_{CE}>U_{CES}$ | 线性放大 |
| 饱和区 | 正偏 | 正偏 | $I_C<\beta I_B$，$U_{CE}\approx U_{CES}$ | 开关导通 |
| 截止区 | 反偏或未导通 | 反偏 | $I_B\approx0$，$I_C\approx0$ | 开关断开 |

工程上判断工作区时先假设放大区：由基极回路求 $I_B$，算 $I_C=\beta I_B$ 与 $U_{CE}=V_{CC}-I_CR_C$；若 $U_{CE}>U_{CES}$，假设成立；否则管子饱和，$I_C$ 改由外电路 $I_{CS}=(V_{CC}-U_{CES})/R_C$ 计算。这里 $V_{CC}$ 为电源电压，$R_C$ 为集电极电阻。更严格地，NPN 管放大区要求集电结反偏，即 $U_{CE}>U_{BE}$；工程判断中常以 $U_{CE}>U_{CES}\approx0.3\ \mathrm{V}$ 作为远离饱和的近似检查。

!!! abstract "定义 4.2（击穿与安全工作区）"
    当 $U_{CE}$ 超过基极开路时的击穿电压 $U_{(BR)CEO}$ 时，集电结发生**击穿**，电流急剧增大，除专门设计的器件外都应避免。手册给出的最大集电极电流 $I_{CM}$、集电结最大允许耗散功率 $P_{CM}$ 与 $U_{(BR)CEO}$ 围成的区域称为**安全工作区**（safe operating area）；正常工作时须满足 $I_C\le I_{CM}$、$U_{CE}\le U_{(BR)CEO}$、$P_C=I_C U_{CE}\le P_{CM}$。

深度饱和会在基区积累大量少子，退出饱和需要**存储时间**；因此开关电路常取浅饱和，基极电流取临界值 $I_{BS}=I_{CS}/\beta$ 的 $1\sim2$ 倍，而不是越大越好。

## 5. 温度影响与偏置稳定性

温度变化会同时改变 $\beta$、$U_{BE}$ 与反向饱和电流；下面先定义直流工作状态与偏置，再量化这些温度效应并说明偏置如何抑制它们。

!!! abstract "定义 5.1（静态工作点）"
    使 BJT 建立合适直流工作状态的电路称为**偏置电路**（biasing circuit）；无输入信号时，由偏置电路确定的 $I_{BQ}$、$I_{CQ}$、$U_{CEQ}$ 称为**静态工作点**（quiescent point，Q 点）。放大电路要求 Q 点位于放大区，且温度漂移与器件分散性引起的偏差足够小。

!!! abstract "定义 5.2（固定偏置与分压式偏置）"
    **固定偏置**（fixed bias）：基极经 $R_B$ 接 $V_{CC}$，集电极经 $R_C$ 接 $V_{CC}$，发射极接地。此时 $I_{BQ}=(V_{CC}-U_{BE(\mathrm{on})})/R_B$，在放大区 $I_{CQ}\approx\beta I_{BQ}$ 正比于 $\beta$，器件的分散性与温度漂移（温漂）会直接搬进 Q 点。

    **分压式偏置**（voltage-divider bias）：用 $R_{B1}$、$R_{B2}$ 对 $V_{CC}$ 分压固定基极静态电位 $U_{BQ}$，发射极经 $R_E$ 接地，引入直流负反馈（$I_{CQ}$ 变化经 $U_{EQ}=I_{EQ}R_E$ 影响 $U_{BE}$）。取分压支路电流 $I_2=(5\sim10)I_{BQ}$ 且 $\beta\gg1$ 时，

    $$U_{BQ}\approx\frac{R_{B2}}{R_{B1}+R_{B2}}V_{CC},\qquad I_{CQ}\approx I_{EQ}=\frac{U_{BQ}-U_{BE(\mathrm{on})}}{R_E},$$

    静态电流与 $\beta$ 基本无关。

!!! abstract "命题 5.1（温度对 BJT 参数的影响）"
    温度每升高 $1\ ^\circ\mathrm{C}$，$\beta$ 增大 $0.5\%\sim1\%$，$U_{BE}$ 减小 $2\sim2.5\ \mathrm{mV}$；温度每升高 $10\ ^\circ\mathrm{C}$，发射极开路时集电结的反向饱和电流 $I_{CBO}$ 约增大一倍。三条效应都使 $I_C$ 随温度升高而增大。

??? note "推导"
    **目标**：由三条经验规律说明固定偏置下 $I_C$ 随温度升高而增大。

    **已知**：放大区 $I_C\approx\beta I_B$；固定偏置下 $I_B=(V_{CC}-U_{BE})/R_B$。

    **第一步**：$\beta$ 增大，在 $I_B$ 一定时 $I_C=\beta I_B$ 增大。

    **第二步**：$U_{BE}$ 减小使 $I_B$ 增大，$I_C$ 进一步增大。

    **第三步**：$I_{CBO}$ 每升高 $10\ ^\circ\mathrm{C}$ 约翻倍，其经管子放大后的分量使 $I_C$ 再增大。

    **结论**：三条效应方向相同，故温度升高时 $I_C$ 单调增大；固定偏置下必须做温度补偿，且 $\beta$ 越大，温漂造成的电流增量越大。$\square$

!!! abstract "命题 5.2（穿透电流与反向饱和电流的关系）"
    设放大区的共射直流电流放大系数为 $\beta$，发射极开路时集电结的反向饱和电流为 $I_{CBO}$，则基极开路时的穿透电流为

    $$I_{CEO}=(1+\beta)I_{CBO}.$$

    $I_{CEO}$ 比 $I_{CBO}$ 大 $(1+\beta)$ 倍；后者每升高 $10\ ^\circ\mathrm{C}$ 约翻倍，故高温下穿透电流不可忽视。

??? note "推导"
    **目标**：导出 $I_{CEO}=(1+\beta)I_{CBO}$。

    **已知**：$I_{CBO}$ 的定义（命题 5.1）；放大区 $I_C=\beta I_B$（定义 2.1）。

    **第一步**：基极开路时，$I_{CBO}$ 流入基区后不能从基极流出，只能充当等效的基极电流。

    **第二步**：这个等效基极电流被放大 $\beta$ 倍，故 $I_{CEO}=I_{CBO}+\beta I_{CBO}=(1+\beta)I_{CBO}$。

    **结论**：穿透电流是反向饱和电流的 $(1+\beta)$ 倍，温度每升高 $10\ ^\circ\mathrm{C}$ 约翻一倍。$\square$

分压式偏置的稳定机理是直流负反馈：温度升高使 $I_{CQ}$ 增大、发射极静态电压 $U_{EQ}=I_{EQ}R_E$ 增大、$U_{BE}=U_{BQ}-U_{EQ}$ 减小，$I_{BQ}$ 随之减小，$I_{CQ}$ 回落。$R_E$ 越大稳定作用越强，但其直流压降会压缩 $U_{CEQ}$ 与输出动态范围（不失真输出摆幅），一般取 $U_{EQ}=(0.1\sim0.2)V_{CC}$。也可用二极管或热敏电阻补偿，或改用没有 $\beta$ 温漂的 [场效应管](mosfet.md)；具体偏置计算见 [基本放大电路](amplifier-basics.md)。

## 例题

!!! example "例 6.1（判断工作区）"
    固定偏置电路：$V_{CC}=12\ \mathrm{V}$ 经 $R_B=300\ \mathrm{k\Omega}$ 接基极、经 $R_C=3\ \mathrm{k\Omega}$ 接集电极，发射极接地。$\beta=50$，硅管 $U_{BE(\mathrm{on})}=0.7\ \mathrm{V}$，$U_{CES}=0.3\ \mathrm{V}$。判断工作区并求 $I_{CQ}$、$U_{CEQ}$。

??? note "解答"
    先假设放大区，由基极回路

    $$I_{BQ}=\frac{V_{CC}-U_{BE(\mathrm{on})}}{R_B}=\frac{12-0.7}{300\ \mathrm{k\Omega}}\approx37.7\ \mathrm{\mu A}.$$

    故

    $$I_{CQ}=\beta I_{BQ}\approx1.88\ \mathrm{mA},\qquad U_{CEQ}=V_{CC}-I_{CQ}R_C=12-1.88\times3\approx6.35\ \mathrm{V}.$$

    $U_{CEQ}=6.35\ \mathrm{V}>U_{CES}$，且 $I_{CQ}\approx1.88\ \mathrm{mA}<I_{CS}=(12-0.3)/3\ \mathrm{k\Omega}\approx3.9\ \mathrm{mA}$，放大区假设成立，BJT 工作在**放大区**。

!!! example "例 6.2（开关饱和设计）"
    硅 NPN 管作开关：$V_{CC}=12\ \mathrm{V}$，集电极经 $R_C=1\ \mathrm{k\Omega}$ 接 $V_{CC}$，发射极接地，$\beta=50$，$U_{BE(\mathrm{on})}=0.7\ \mathrm{V}$，$U_{CES}=0.3\ \mathrm{V}$。(1) 若 $R_B=100\ \mathrm{k\Omega}$，管子是否饱和？(2) 为使基极电流等于临界值的 2 倍，$R_B$ 应取多少？

??? note "解答"
    饱和临界电流 $I_{CS}=(V_{CC}-U_{CES})/R_C=(12-0.3)/1\ \mathrm{k\Omega}=11.7\ \mathrm{mA}$，临界基极电流 $I_{BS}=I_{CS}/\beta=234\ \mathrm{\mu A}$。

    (1) $I_{BQ}=(12-0.7)/100\ \mathrm{k\Omega}=113\ \mathrm{\mu A}<I_{BS}$，故管子未饱和，工作在放大区；$I_C\approx\beta I_B=5.65\ \mathrm{mA}$，$U_{CE}=12-5.65=6.35\ \mathrm{V}$。

    (2) 要求 $I_B=2I_{BS}=468\ \mathrm{\mu A}$，则

    $$R_B=\frac{V_{CC}-U_{BE(\mathrm{on})}}{2I_{BS}}\approx\frac{11.3\ \mathrm{V}}{0.468\ \mathrm{mA}}\approx24.1\ \mathrm{k\Omega}.$$

    取 E24 标称值 $22\ \mathrm{k\Omega}$，此时 $I_B\approx514\ \mathrm{\mu A}\approx2.2I_{BS}$，饱和有余量而不过深；$I_C\approx I_{CS}=11.7\ \mathrm{mA}$、$U_{CE}\approx0.3\ \mathrm{V}$。若取 $24\ \mathrm{k\Omega}$，$I_B$ 恰为 $2.0I_{BS}$，考虑电阻容差后裕量偏小。

!!! example "例 6.3（β 分散性对固定偏置的影响）"
    固定偏置电路 $V_{CC}=12\ \mathrm{V}$、$R_B=300\ \mathrm{k\Omega}$、$R_C=2\ \mathrm{k\Omega}$，取 $U_{BE(\mathrm{on})}=0.7\ \mathrm{V}$。分别取 $\beta=50$、$100$、$150$，求 $I_{CQ}$、$U_{CEQ}$，并说明分压式偏置的必要性。

??? note "解答"
    先按放大区假设：基极电流与 $\beta$ 无关，$I_{BQ}=(12-0.7)/300\ \mathrm{k\Omega}\approx37.7\ \mathrm{\mu A}$。于是

    $$\beta=50:\quad I_{CQ}\approx1.88\ \mathrm{mA},\quad U_{CEQ}=12-1.88\times2\approx8.2\ \mathrm{V};$$

    $$\beta=100:\quad I_{CQ}\approx3.77\ \mathrm{mA},\quad U_{CEQ}=12-3.77\times2\approx4.5\ \mathrm{V};$$

    $$\beta=150:\quad I_{CQ}\approx5.65\ \mathrm{mA},\quad U_{CEQ}=12-5.65\times2\approx0.7\ \mathrm{V}.$$

    $\beta=150$ 时 $U_{CEQ}$ 已降到 $U_{BE(\mathrm{on})}$ 附近，Q 点逼近饱和区，输出动态范围被严重压缩。同型号管子的 $\beta$ 相差数倍很常见，固定偏置的 Q 点因此不可控；分压式偏置借助 $R_E$ 的直流负反馈，使 $I_{CQ}$ 主要由电阻比决定而与 $\beta$ 基本无关。

## 习题

1. 某 BJT $\beta=80$，$I_E=4\ \mathrm{mA}$。求 $\alpha$、$I_C$ 与 $I_B$。
2. 固定偏置电路 $V_{CC}=12\ \mathrm{V}$、$R_B=300\ \mathrm{k\Omega}$、$R_C=2\ \mathrm{k\Omega}$，在 $25\ ^\circ\mathrm{C}$ 时 $\beta=100$、$U_{BE}=0.70\ \mathrm{V}$；温度升至 $55\ ^\circ\mathrm{C}$ 时 $\beta$ 约增至 $124$、$U_{BE}$ 约降到 $0.63\ \mathrm{V}$。求两个温度下的 $I_{CQ}$、$U_{CEQ}$，并说明 Q 点的移动方向。
3. 说明分压式偏置中 $R_E$ 稳定 Q 点的机理，并解释 $R_E$ 为什么不能取无限大。

??? note "习题答案"
    **1.** $\alpha=\beta/(1+\beta)=80/81\approx0.988$。由 $I_C=\alpha I_E\approx3.95\ \mathrm{mA}$，$I_B=I_E-I_C\approx49\ \mathrm{\mu A}$。

    **2.** $25\ ^\circ\mathrm{C}$：$I_{BQ}=(12-0.7)/300\ \mathrm{k\Omega}\approx37.7\ \mathrm{\mu A}$，$I_{CQ}=3.77\ \mathrm{mA}$，$U_{CEQ}=12-3.77\times2\approx4.46\ \mathrm{V}$。$55\ ^\circ\mathrm{C}$：$I_{BQ}=(12-0.63)/300\ \mathrm{k\Omega}\approx37.9\ \mathrm{\mu A}$，$I_{CQ}\approx124\times37.9\ \mathrm{\mu A}\approx4.70\ \mathrm{mA}$，$U_{CEQ}=12-4.70\times2\approx2.60\ \mathrm{V}$。温度升高使 $I_{CQ}$ 增大约 $25\%$、$U_{CEQ}$ 减小，Q 点向饱和区移动。

    **3.** $R_E$ 把 $I_{EQ}$ 的变化转化为 $U_{EQ}=I_{EQ}R_E$ 的变化，从而改变 $U_{BE}=U_{BQ}-U_{EQ}$ 与 $I_{BQ}$，构成直流负反馈：$I_{CQ}$ 增大时 $U_{EQ}$ 增大、$U_{BE}$ 减小、$I_{BQ}$ 减小，$I_{CQ}$ 被拉回。$R_E$ 越大反馈越强，但 $R_E$ 上的直流压降会减小 $U_{CEQ}$、压缩输出动态范围，并降低交流增益（见 [基本放大电路](amplifier-basics.md)），故一般取 $U_{EQ}=(0.1\sim0.2)V_{CC}$。

## 相关页面

- 先修：[半导体基础与 PN 结](semiconductor.md)：少子扩散、质量作用定律与 PN 结伏安特性；[二极管及其应用电路](diode.md)：恒压降模型与导通判据。
- 后续：[基本放大电路](amplifier-basics.md)：用本页的放大区判据与器件模型确定 Q 点、计算放大指标；[频率响应与多级放大](frequency-response.md)：建立 BJT 高频模型；[运算放大电路](opamp.md)：以电流源偏置与多级放大构成运算放大器。
- 对照：[场效应管](mosfet.md)：电压控制、输入电阻极高，无少子存储与 $\beta$ 温漂。
- 本区索引：[模拟电子技术](index.md)：阅读顺序与页面清单。
