# 半导体基础与 PN 结

模拟电路的非线性、温度漂移与耐压边界，都来自半导体中的电子、空穴及其形成的 PN 结。本页先建立本征与杂质半导体、质量作用定律，再描述漂移和扩散两种输运机制，随后推出 PN 结的势垒、伏安特性、结电容与击穿。全页沿「载流子 → 输运 → 结 → 器件参数」推进，其结论是二极管、双极型晶体管和场效应管模型的共同基础。

!!! tip "前置与后续"
    前置：[线性电路基础回顾](linear-circuit-review.md) 给出的欧姆定律与电场—电势关系。
    后续：[二极管及其应用电路](diode.md)、[双极型晶体管](bjt.md) 与 [场效应管](mosfet.md) 分别使用本页的伏安特性、少子扩散和源漏结模型。

## 1. 半导体与载流子浓度

半导体的导电由电子和空穴共同承担，两者的浓度由温度与掺杂决定。本节给出本征半导体、N/P 型掺杂与热平衡浓度关系，为后面的输运和结方程准备符号。

!!! abstract "定义 1.1（本征半导体与本征激发）"
    纯净且晶格完整的四价元素晶体（硅、锗）称为**本征半导体**（intrinsic semiconductor）。热运动使共价键中的电子挣脱束缚成为**自由电子**（free electron），原位留下带正电的**空穴**（hole），二者成对产生，称为**本征激发**。

    热平衡时自由电子与空穴浓度相等，记 $n_0=p_0=n_i$，$n_i$ 为**本征载流子浓度**。设 $T$ 为热力学温度，$q$ 为元电荷，$k$ 为玻尔兹曼常数，$E_g$ 为禁带宽度（硅约 $1.12\ \mathrm{eV}$，锗约 $0.67\ \mathrm{eV}$），$A_0$ 为材料常数，则

    $$n_i^2=A_0T^3e^{-E_g/(kT)}.$$

    室温下硅 $n_i\approx1.5\times10^{10}\ \mathrm{cm}^{-3}$；温度每升高 $10\ ^\circ\mathrm{C}$，$n_i$ 约增大一倍。

!!! abstract "定义 1.2（N 型与 P 型半导体）"
    掺入五价元素（磷、砷）的硅称为 **N 型半导体**（n-type semiconductor），五价原子提供一个多余电子，称为**施主杂质**（donor），浓度记 $N_D$。N 型中自由电子是**多数载流子**（majority carrier，多子），空穴是**少数载流子**（minority carrier，少子）。

    掺入三价元素（硼、铝）的硅称为 **P 型半导体**（p-type semiconductor），三价原子缺少一个价电子，等效提供一个空穴，称为**受主杂质**（acceptor），浓度记 $N_A$。P 型中空穴是多子、自由电子是少子。掺杂浓度通常在 $10^{14}\sim10^{20}\ \mathrm{cm}^{-3}$ 之间。

!!! abstract "命题 1.1（质量作用定律）"
    设半导体处于热平衡，$n_0$、$p_0$ 为热平衡电子与空穴浓度，$n_i$ 为本征载流子浓度（定义 1.1），则

    $$n_0p_0=n_i^2,$$

    右端只由温度与材料决定，与掺杂浓度 $N_A$、$N_D$ 无关。

??? note "证明"
    **要证**：热平衡下 $n_0p_0=n_i^2$，且乘积与掺杂浓度无关。

    **已知**：热平衡时产生率 $G$ 与复合率 $R=\gamma n_0p_0$ 相等，$\gamma$ 为复合系数；$G$、$\gamma$ 只由温度与材料决定；本征时 $n_0=p_0=n_i$（定义 1.1）。

    **第一步（本征样品）**：$G=\gamma n_i^2$，故 $n_i^2=G/\gamma$。

    **第二步（掺杂样品）**：掺杂不改变 $G$ 与 $\gamma$，仍有 $G=\gamma n_0p_0$；与上式相除得 $n_0p_0=n_i^2$。

    **结论**：右端 $G/\gamma$ 只含温度与材料参数，掺杂只改变 $n_0$ 与 $p_0$ 的比例。$\square$

于是 N 型中 $n_0\approx N_D$、$p_0\approx n_i^2/N_D$；P 型中 $p_0\approx N_A$、$n_0\approx n_i^2/N_A$。多子浓度由掺杂控制，少子浓度正比于 $n_i^2$，故少子对温度远比对掺杂敏感。

## 2. 漂移、扩散与爱因斯坦关系

电场与浓度梯度分别驱动漂移和扩散两种运动；两者叠加给出总电流密度，并由此确定扩散系数与迁移率的比值。

!!! abstract "定义 2.1（漂移、扩散与电流密度）"
    设电子、空穴浓度为 $n$、$p$，电场为 $\mathcal E$，电势为 $\varphi$（$\mathcal E=-\mathrm d\varphi/\mathrm dx$）。电场驱动的定向运动称为**漂移**（drift），速度 $v=\mu\mathcal E$，比例系数 $\mu$ 为**迁移率**（mobility）；硅中 $\mu_n\approx1350$、$\mu_p\approx480\ \mathrm{cm}^2/(\mathrm{V}\cdot\mathrm{s})$。

    浓度梯度驱动的运动称为**扩散**（diffusion），比例系数为扩散系数 $D_n$、$D_p$。两种机制并存时

    $$J_n=qn\mu_n\mathcal E+qD_n\frac{\mathrm dn}{\mathrm dx},\qquad J_p=qp\mu_p\mathcal E-qD_p\frac{\mathrm dp}{\mathrm dx}.$$

    宏观上 $J=\sigma\mathcal E$，电导率 $\sigma=q(n\mu_n+p\mu_p)$。

!!! abstract "命题 2.1（爱因斯坦关系）"
    设扩散系数为 $D_n$、$D_p$，迁移率为 $\mu_n$、$\mu_p$，记热电压 $U_T\equiv kT/q$，则

    $$\frac{D_n}{\mu_n}=\frac{D_p}{\mu_p}=U_T.$$

    室温 $T=300\ \mathrm{K}$ 时 $U_T\approx26\ \mathrm{mV}$；比值只由温度决定，与掺杂浓度和材料无关。

??? note "推导"
    **目标**：由热平衡时电子与空穴净电流均为零，导出 $D_n/\mu_n=D_p/\mu_p=kT/q\equiv U_T$。

    **已知**：$J_n$、$J_p$ 由定义 2.1 给出，热平衡时二者均为零；平衡分布 $n=n_0e^{q\varphi/(kT)}$、$p=p_0e^{-q\varphi/(kT)}$；$\mathcal E=-\mathrm d\varphi/\mathrm dx$。

    **第一步（电子）**：$\mathrm dn/\mathrm dx=-(q/kT)n\mathcal E$，代入 $J_n=0$ 得 $D_n/\mu_n=kT/q$。

    **第二步（空穴）**：$\mathrm dp/\mathrm dx=(q/kT)p\mathcal E$，代入 $J_p=0$，注意扩散项负号与梯度符号相消，得 $D_p/\mu_p=kT/q$。

    **第三步（核对）**：两式右端都只含 $k$、$q$、$T$，与掺杂、材料无关。$\square$

## 3. PN 结的形成与内建电势

把 P 型与 N 型半导体接在一起，多子扩散并在界面复合，留下空间电荷与内建电场。势垒高度由两侧掺杂和温度决定，耗尽层宽度则由电中性条件分配。

!!! abstract "定义 3.1（PN 结、耗尽层与内建电势）"
    将 P 区与 N 区结合，交界处两侧多子相互扩散并复合，留下不能移动的受主负离子与施主正离子，形成**空间电荷区**（space charge region），又称**耗尽层**（depletion layer）。空间电荷建立由 N 区指向 P 区的**内建电场**，其电势差称为**内建电势**（built-in potential），记 $U_{bi}$。

    内建电场阻止多子继续扩散，同时把少子拉过结；漂移与扩散达到平衡时，结宽与势垒稳定。正偏使耗尽层变窄、势垒降低，反偏使耗尽层变宽、势垒升高。若两侧耗尽层宽度为 $x_n$、$x_p$，总宽 $W=x_n+x_p$，电中性要求

    $$x_nN_D=x_pN_A.$$

!!! abstract "定理 3.1（内建电势）"
    设突变 PN 结两侧受主、施主浓度分别为 $N_A$、$N_D$，处于热平衡，则

    $$U_{bi}=U_T\ln\frac{N_AN_D}{n_i^2},$$

    其中 $U_T$ 由命题 2.1 定义，$n_i$ 由定义 1.1 定义。硅在 $N_AN_D=10^{32}\ \mathrm{cm}^{-6}$ 时 $U_{bi}\approx0.7\ \mathrm{V}$，锗约 $0.3\ \mathrm{V}$；给定材料与温度时，$U_{bi}$ 随两侧掺杂浓度提高而升高，与结面积无关。

??? note "推导"
    **目标**：由热平衡时电子净电流为零，导出 $U_{bi}=U_T\ln(N_AN_D/n_i^2)$。

    **已知**：中性区 $n_n\approx N_D$，P 区少子 $n_p=n_i^2/N_A$（命题 1.1）；$D_n/\mu_n=U_T$（命题 2.1）；$\mathcal E=-\mathrm d\varphi/\mathrm dx$；P 侧取 $\varphi=0$，N 侧取 $\varphi=U_{bi}$（定义 3.1）。

    **第一步（零电流）**：在 $J_n=0$ 中代入定义 2.1、$D_n=\mu_nU_T$ 与 $\mathcal E=-\mathrm d\varphi/\mathrm dx$，得 $\mathrm dn/n=\mathrm d\varphi/U_T$。

    **第二步（积分）**：沿结从 P 侧积到 N 侧，$\ln(n_n/n_p)=U_{bi}/U_T$；代入 $n_n\approx N_D$、$n_p=n_i^2/N_A$，即得

    $$U_{bi}=U_T\ln\frac{N_AN_D}{n_i^2}.$$

    **结论**：右端只含掺杂、$n_i$ 与 $U_T$，不含结面积；掺杂浓度越高，势垒越高。$\square$

## 4. PN 结的伏安特性

结边缘的少子浓度随外加电压按玻尔兹曼因子变化，扩散方程把这一边界条件变成正向指数、反向饱和的伏安特性。

!!! abstract "定理 4.1（Shockley 方程）"
    设结面积为 $A_j$，结电流为 $I$，外加电压为 $U$（正偏取正、反偏取负），反向饱和电流为 $I_S$（reverse saturation current），$U_T$ 同命题 2.1。在低注入、忽略耗尽区复合与串联电阻时，

    $$I=I_S\left(e^{U/U_T}-1\right).$$

    正偏且 $U\gg U_T$ 时 $I\approx I_Se^{U/U_T}$，$U$ 每增加 $U_T\ln10\approx60\ \mathrm{mV}$ 电流增大 10 倍；反偏且 $|U|\gg U_T$ 时 $I\approx-I_S$。

??? note "推导"
    **目标**：由结边缘少子浓度随外加电压的变化，导出 $I=I_S(e^{U/U_T}-1)$ 并说明 $I_S$ 的组成。

    **已知**：N 区平衡少子 $p_{n0}=n_i^2/N_D$，P 区平衡少子 $n_{p0}=n_i^2/N_A$（命题 1.1）；扩散电流公式见定义 2.1，扩散长度 $L_p=\sqrt{D_p\tau_p}$、$L_n=\sqrt{D_n\tau_n}$，$\tau_p$、$\tau_n$ 为少子寿命；势垒由 $U_{bi}$ 变为 $U_{bi}-U$（定义 3.1）。

    **第一步（边界浓度）**：结边缘少子浓度相对平衡值变化 $e^{U/U_T}$ 倍，即 $p_n(0)=p_{n0}e^{U/U_T}$。

    **第二步（扩散解）**：稳态扩散方程的解为

    $$p_n-p_{n0}=p_{n0}\left(e^{U/U_T}-1\right)e^{-x/L_p},$$

    故边界梯度 $\left.\mathrm dp_n/\mathrm dx\right|_0=-(p_{n0}/L_p)(e^{U/U_T}-1)$，代入 $J_p=-qD_p\,\mathrm dp_n/\mathrm dx$ 得 $J_p=(qD_pp_{n0}/L_p)(e^{U/U_T}-1)$。

    **第三步（合并）**：电子侧同理得 $J_n=(qD_nn_{p0}/L_n)(e^{U/U_T}-1)$；两股扩散电流相加并乘结面积，得

    $$I=A_jq\left(\frac{D_pp_{n0}}{L_p}+\frac{D_nn_{p0}}{L_n}\right)\left(e^{U/U_T}-1\right)\equiv I_S\left(e^{U/U_T}-1\right),$$

    其中 $I_S$ 与 $U$ 无关。

    **第四步（核对）**：$U=0$ 时 $I=0$；$U$ 反向且 $|U|\gg U_T$ 时 $I\approx-I_S$。$\square$

正向指数近似是二极管恒压降模型与小信号模型的出发点。

## 5. 结电容、击穿与工作区参数

结电容限制频率上限，击穿决定耐压边界。按偏置可把 PN 结分为正向、反向与击穿三个工作区，同一只结由此获得整流、变容或稳压等不同用途。

!!! abstract "定义 5.1（势垒电容与扩散电容）"
    反偏时耗尽层宽度随电压变化，耗尽层电荷的充放电等效为**势垒电容**（barrier capacitance）。记零偏时电容为 $C_{T0}$，实际偏压为 $U$（反偏取负），突变结 $m=1/2$、缓变结 $m=1/3$，则

    $$C_T=\frac{C_{T0}}{(1-U/U_{bi})^m}.$$

    反偏越深，$C_T$ 越小。正偏时中性区存储的少子电荷随电压变化，等效为**扩散电容**（diffusion capacitance）$C_D=\tau I/U_T$，$\tau$ 为少子寿命；正向导通时 $C_D\gg C_T$。两者并联构成结电容 $C_j=C_T+C_D$。

!!! abstract "定义 5.2（击穿）"
    反向电压幅值增大到击穿电压 $U_{BR}$ 时反向电流急剧上升，称为**击穿**（breakdown）。$U_{BR}<5\ \mathrm{V}$ 以**齐纳击穿**（Zener breakdown）为主，强电场直接使共价键电子隧穿；$U_{BR}>7\ \mathrm{V}$ 以**雪崩击穿**（avalanche breakdown）为主，载流子在强场中碰撞晶格产生倍增。

    击穿后若功耗超过允许值，器件因过热发生不可逆的**热击穿**；外电路限流时，电击穿是可逆的，稳压二极管正长期工作在击穿区。

三个工作区的判据与主要参数对照如下。

| 工作区 | 偏置条件 | 伏安特性 | 主要参数 |
| :--- | :--- | :--- | :--- |
| 正向 | $U>0$，$U\gg U_T$ | $I\approx I_Se^{U/U_T}$ | 正向压降（硅约 $0.7\ \mathrm{V}$）、$C_D$ |
| 反向 | $U<0$，$U_T\ll\lvert U\rvert<U_{BR}$ | $I\approx-I_S$ | $I_S$、$C_T$ |
| 击穿 | $U<0$，$\lvert U\rvert\ge U_{BR}$ | 反向电流急剧增大 | $U_{BR}$、稳压电流范围 |

## 6. 温度影响与应用边界

温度升高时 $n_i$ 与 $I_S$ 迅速增大；实际选型还要同时核对击穿、结电容、反向恢复与耐压。

- **温度**：$I_S$ 正比于 $n_i^2$，随温度急剧增大，而 $U_{bi}$ 与正向压降下降；固定电流下正向压降的温度系数约 $-2\sim-2.5\ \mathrm{mV}/^\circ\mathrm{C}$，固定偏置时电流随之上升，放大电路需要温度补偿。
- **击穿**：齐纳击穿的电压温度系数为负、雪崩为正，二者在 $5\sim7\ \mathrm{V}$ 并存并相互补偿，故该段稳压管的温度稳定性最好；稳压电流须满足 $I_{Z\min}\le I_Z\le I_{Z\max}$（手册给定），否则稳压失效或过流损坏。
- **电容与恢复**：反偏时 $C_T$ 小，变容管借此调谐；正偏时 $C_D$ 大且少子存储造成反向恢复，开关与高频整流应选快恢复管，高频检波应选小结电容。
- **耐压与模型**：$U_{BR}$ 随掺杂浓度降低而升高，高压器件用轻掺杂、厚漂移区；整流管额定反向电压应高于反向峰值并留裕量；二极管恒压降模型取的是 $U_{bi}$ 的量级。

## 例题

!!! example "例 7.1（正向压降与增量电阻）"
    硅二极管 $I_S=2\times10^{-15}\ \mathrm{A}$，$T=300\ \mathrm{K}$，$U_T=26\ \mathrm{mV}$。求 $I=2\ \mathrm{mA}$ 时的端电压 $U$ 与工作点附近的增量电阻 $r_d=\mathrm dU/\mathrm dI$。

??? note "解答"
    正向电流远大于 $I_S$，由定理 4.1 的指数近似

    $$U=U_T\ln\frac{I}{I_S}=0.026\ln\left(\frac{2\times10^{-3}}{2\times10^{-15}}\right)=0.026\ln10^{12}\approx0.718\ \mathrm{V}\approx0.72\ \mathrm{V}.$$

    由 $I\approx I_Se^{U/U_T}$ 求导得 $\mathrm dI/\mathrm dU=I/U_T$，故

    $$r_d=\frac{\mathrm dU}{\mathrm dI}=\frac{U_T}{I}=\frac{26\ \mathrm{mV}}{2\ \mathrm{mA}}=13\ \Omega.$$

    该工作点附近可等效为 $0.72\ \mathrm{V}$ 恒压源串联 $13\ \Omega$ 电阻，这正是恒压降模型与小信号模型的来源。

!!! example "例 7.2（变容二极管的偏压选择）"
    变容二极管 $C_{T0}=10\ \mathrm{pF}$、$U_{bi}=0.7\ \mathrm{V}$、$m=1/2$，与 $R=1\ \mathrm{k}\Omega$ 构成截止频率 $f=1/(2\pi RC_T)$ 的 $RC$ 回路。要求 $f\ge50\ \mathrm{MHz}$，求所需的最小反偏电压。

??? note "解答"
    由频率要求定出允许的最大结电容：

    $$C_T\le\frac{1}{2\pi Rf}=\frac{1}{2\pi\times10^3\times50\times10^6}\approx3.18\ \mathrm{pF}.$$

    代入定义 5.1（反偏 $U<0$）：

    $$\sqrt{1-\frac{U}{0.7}}\ge\frac{10}{3.18}\approx3.14\quad\Longrightarrow\quad U\le0.7(1-3.14^2)\approx-6.2\ \mathrm{V}.$$

    故反偏电压至少取 $6.2\ \mathrm{V}$；实际还应核对 $U_{BR}$ 并留裕量。反偏越深，$C_T$ 越小，可用频率越高。

## 习题

1. P 型硅 $N_A=10^{16}\ \mathrm{cm}^{-3}$，$n_i=1.5\times10^{10}\ \mathrm{cm}^{-3}$。求 $p_0$、$n_0$，并说明为什么少子浓度对温度远比对掺杂敏感。
2. 某硅二极管在 $25\ ^\circ\mathrm{C}$ 时正向压降 $U=0.65\ \mathrm{V}$，温度系数取 $-2.3\ \mathrm{mV}/^\circ\mathrm{C}$。求 $65\ ^\circ\mathrm{C}$ 时的 $U$，并说明这一效应在放大电路中为什么需要补偿。

??? note "习题答案"
    **1.** $p_0\approx N_A=10^{16}\ \mathrm{cm}^{-3}$；由命题 1.1，$n_0=n_i^2/N_A=2.25\times10^4\ \mathrm{cm}^{-3}$。多子浓度由掺杂固定、几乎不随温度变化；少子浓度正比于 $n_i^2$，相对变化率是 $n_i$ 的两倍，故对温度远比对掺杂敏感。

    **2.** $U(65\ ^\circ\mathrm{C})=0.65-2.3\times10^{-3}\times(65-25)\approx0.558\ \mathrm{V}$。温度升高使发射结正向压降下降；偏置电压不变时集电极电流随之上升，所以放大电路需要温度补偿。

## 相关页面

- 先修：[线性电路基础回顾](linear-circuit-review.md)：参考方向、欧姆定律与电场—电势关系。
- 后续与应用：[二极管及其应用电路](diode.md)、[双极型晶体管](bjt.md)、[场效应管](mosfet.md)、[基本放大电路](amplifier-basics.md)、[功率放大与直流稳压电源](power-supply.md)：依次涉及伏安特性、少子扩散、源漏结、温度漂移与击穿裕量。
- 本区索引：[模拟电子技术](index.md)、[电子与信息](../index.md)；数字侧：[数制、编码与逻辑代数](../digital/number-systems.md)：器件开关背景。
