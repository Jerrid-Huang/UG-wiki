# 半导体基础与 PN 结

模拟电路的非线性、温度敏感性与耐压限制都源于半导体中的自由电子与空穴。本页从本征与杂质半导体出发，建立漂移和扩散两种导电机制，再推出 PN 结的势垒、伏安特性、结电容与击穿，为后续二极管、双极型晶体管和场效应管提供共同的器件物理基础。

!!! tip "前置与后续"
    前置：电路分析中的欧姆定律与电场—电势关系（[线性电路基础回顾](linear-circuit-review.md)）。
    后续：[二极管及其应用电路](diode.md) 使用本页的伏安特性与结电容；[双极型晶体管](bjt.md) 使用少子扩散与质量作用定律；[场效应管](mosfet.md) 的源漏结也以本页的 PN 结为基础。数字电路的器件背景见 [数制、编码与逻辑代数](../digital/number-systems.md)。

## 1. 半导体与载流子

半导体的导电由电子与空穴共同承担，其浓度由温度与掺杂决定。本节给出本征半导体、杂质半导体与热平衡下的浓度关系。

!!! abstract "定义 1.1（本征半导体与本征激发）"
    纯净且晶格完整的四价元素晶体（硅 Si、锗 Ge）称为**本征半导体**（intrinsic semiconductor）。热运动使共价键中的电子挣脱束缚成为**自由电子**（free electron），原位留下带正电的**空穴**（hole），二者成对产生，称为**本征激发**。

    本征半导体中热平衡自由电子浓度 $n_0$ 与空穴浓度 $p_0$ 相等，记 $n_0=p_0=n_i$；$n_i$ 称为**本征载流子浓度**（intrinsic carrier concentration）。设 $T$ 为热力学温度，$q$ 为元电荷，$k$ 为玻尔兹曼常数，$E_g$ 为禁带宽度（硅约 $1.12\ \mathrm{eV}$，锗约 $0.67\ \mathrm{eV}$），$A_0$ 为材料常数，则 $n_i$ 随温度按

    $$n_i^2=A_0T^3e^{-E_g/(kT)}$$

    增长。室温下硅 $n_i\approx1.5\times10^{10}\ \mathrm{cm}^{-3}$；温度每升高 $10\ ^\circ\mathrm{C}$，$n_i$ 约增大一倍。

!!! abstract "定义 1.2（N 型与 P 型半导体）"
    掺入五价元素（磷 P、砷 As）的硅晶体称为 **N 型半导体**（n-type semiconductor）：五价原子提供一个多余电子，称为**施主杂质**（donor），其浓度记 $N_D$。N 型中自由电子是**多数载流子**（majority carrier，多子），空穴是**少数载流子**（minority carrier，少子）。

    掺入三价元素（硼 B、铝 Al）的硅晶体称为 **P 型半导体**（p-type semiconductor）：三价原子缺少一个价电子，等效提供一个空穴，称为**受主杂质**（acceptor），其浓度记 $N_A$。P 型中空穴是多子、自由电子是少子。掺杂浓度通常在 $10^{14}\sim10^{20}\ \mathrm{cm}^{-3}$ 之间。

!!! abstract "命题 1.1（质量作用定律）"
    设半导体处于热平衡，$n_0$、$p_0$ 为热平衡电子与空穴浓度，$n_i$ 为本征载流子浓度（定义 1.1），则

    $$n_0p_0=n_i^2,$$

    右端只由温度与材料决定，与掺杂浓度 $N_A$、$N_D$ 无关。

??? note "证明"
    **要证**：热平衡下 $n_0p_0=n_i^2$，且乘积只由温度决定、与掺杂浓度无关。

    **已知**：热平衡时产生率 $G$ 与复合率 $R=\gamma n_0p_0$ 相等（$\gamma$ 为复合系数）；$G$、$\gamma$ 只由温度与材料决定，不因掺杂而变；本征情形 $n_0=p_0=n_i$（定义 1.1）。

    **第一步（本征样品）**：$G=\gamma n_i^2$，故 $n_i^2=G/\gamma$。

    **第二步（掺杂样品）**：掺杂不改变 $G$、$\gamma$，仍有 $G=\gamma n_0p_0$；与本征式相除得 $n_0p_0=n_i^2$。

    **第三步（读结论）**：右端 $G/\gamma$ 只含温度与材料参数，与 $N_A$、$N_D$ 无关；掺杂只改变 $n_0$ 与 $p_0$ 的比例，不改变乘积。

    **结论**：$n_0p_0=n_i^2$，右端只由温度决定。$\square$

于是 N 型中 $n_0\approx N_D$、$p_0\approx n_i^2/N_D$，P 型中 $p_0\approx N_A$、$n_0\approx n_i^2/N_A$。多子浓度由掺杂决定，少子浓度由 $n_i^2$ 主导，因而对温度远比对掺杂敏感。

## 2. 漂移与扩散

电场与浓度梯度是载流子运动的两种驱动。两者可以同时存在，叠加后给出总电流密度，并锁定扩散系数与迁移率之比。

!!! abstract "定义 2.1（漂移、扩散与电导率）"
    设电子、空穴浓度为 $n$、$p$，电场为 $\mathcal E$，电势为 $\varphi$（$\mathcal E=-\mathrm d\varphi/\mathrm dx$）。电场使载流子定向运动，称为**漂移**（drift），漂移速度 $v=\mu\mathcal E$，比例系数 $\mu$ 为**迁移率**（mobility）；硅中电子与空穴的迁移率分别记 $\mu_n\approx1350$、$\mu_p\approx480\ \mathrm{cm}^2/(\mathrm{V}\cdot\mathrm{s})$。浓度梯度驱动载流子由高浓度处向低浓度处运动，称为**扩散**（diffusion），比例系数为扩散系数 $D_n$、$D_p$。

    两种机制并存时，总电流密度为

    $$J_n=qn\mu_n\mathcal E+qD_n\frac{\mathrm dn}{\mathrm dx},\qquad J_p=qp\mu_p\mathcal E-qD_p\frac{\mathrm dp}{\mathrm dx}.$$

    宏观上 $J=\sigma\mathcal E$，电导率 $\sigma=q(n\mu_n+p\mu_p)$。

!!! abstract "命题 2.1（爱因斯坦关系）"
    设电子、空穴的扩散系数为 $D_n$、$D_p$，迁移率为 $\mu_n$、$\mu_p$，记热电压 $U_T\equiv kT/q$。则

    $$\frac{D_n}{\mu_n}=\frac{D_p}{\mu_p}=U_T,$$

    室温 $T=300\ \mathrm{K}$ 时 $U_T\approx26\ \mathrm{mV}$；比值只由温度决定，与掺杂浓度和材料无关。

??? note "推导"
    **目标**：由热平衡时电子与空穴的净电流均为零，导出 $\dfrac{D_n}{\mu_n}=\dfrac{D_p}{\mu_p}=\dfrac{kT}{q}\equiv U_T$。

    **已知**：$J_n=qn\mu_n\mathcal E+qD_n\dfrac{\mathrm dn}{\mathrm dx}$、$J_p=qp\mu_p\mathcal E-qD_p\dfrac{\mathrm dp}{\mathrm dx}$（定义 2.1）；热平衡时两种载流子的净电流都为零；平衡分布 $n=n_0e^{q\varphi/(kT)}$、$p=p_0e^{-q\varphi/(kT)}$；$\mathcal E=-\dfrac{\mathrm d\varphi}{\mathrm dx}$。

    **第一步（电子）**：由 $\dfrac{\mathrm dn}{\mathrm dx}=\dfrac{q}{kT}n\dfrac{\mathrm d\varphi}{\mathrm dx}=-\dfrac{q}{kT}n\mathcal E$，代入 $J_n=0$ 得 $\mu_n=\dfrac{qD_n}{kT}$。

    **第二步（空穴）**：由 $\dfrac{\mathrm dp}{\mathrm dx}=-\dfrac{q}{kT}p\dfrac{\mathrm d\varphi}{\mathrm dx}=\dfrac{q}{kT}p\mathcal E$，代入 $J_p=0$ 得 $\mu_p=\dfrac{qD_p}{kT}$。注意扩散项前的负号与梯度中的负号相消。

    **第三步（取比值）**：两式分别整理得 $\dfrac{D_n}{\mu_n}=\dfrac{D_p}{\mu_p}=\dfrac{kT}{q}$。

    **结论**：$\dfrac{D_n}{\mu_n}=\dfrac{D_p}{\mu_p}=\dfrac{kT}{q}\equiv U_T$；右端只含 $k$、$q$、$T$，故与掺杂和材料无关。$\square$

## 3. PN 结的形成

把 P 型与 N 型半导体接在一起，多子扩散与复合在界面留下空间电荷，形成内建电场与势垒。势垒高度由两侧掺杂决定，耗尽层宽度则由电中性条件分配。

!!! abstract "定义 3.1（PN 结、耗尽层与内建电势）"
    将 P 型与 N 型半导体结合，交界处两侧的多子相互扩散并复合，留下不能移动的受主负离子与施主正离子，形成**空间电荷区**（space charge region），又称**耗尽层**（depletion layer）。空间电荷产生由 N 区指向 P 区的**内建电场**，其电势差称为**内建电势**（built-in potential），记 $U_{bi}$。

    内建电场阻止多子继续扩散，同时把少子拉过结；漂移与扩散达到动态平衡时，结宽与势垒不再变化。正偏使耗尽层变窄、势垒降低，反偏使耗尽层变宽、势垒升高。若两侧耗尽层宽度分别为 $x_n$、$x_p$，总宽度为 $W$，由电中性有

    $$x_nN_D=x_pN_A,\qquad W=x_n+x_p,$$

!!! abstract "定理 3.1（内建电势）"
    设突变 PN 结两侧的受主、施主浓度分别为 $N_A$、$N_D$，处于热平衡，则

    $$U_{bi}=U_T\ln\frac{N_AN_D}{n_i^2},$$

    其中 $U_T=kT/q$（命题 2.1），$n_i$ 为本征载流子浓度（定义 1.1）。硅在 $N_AN_D=10^{32}\ \mathrm{cm}^{-6}$ 时 $U_{bi}\approx0.7\ \mathrm{V}$，锗约 $0.3\ \mathrm{V}$；势垒高度只由两侧掺杂决定，与结面积无关。

??? note "推导"
    **目标**：由热平衡时电子净电流为零，导出 $U_{bi}=U_T\ln\dfrac{N_AN_D}{n_i^2}$。

    **已知**：远离结的中性区 $n_n\approx N_D$，P 区少子浓度 $n_p=n_i^2/N_A$（命题 1.1）；$D_n/\mu_n=U_T$（命题 2.1）；$\mathcal E=-\dfrac{\mathrm d\varphi}{\mathrm dx}$；取 P 侧 $\varphi=0$、N 侧 $\varphi=U_{bi}$（定义 3.1）。

    **第一步（零电流）**：由 $J_n=qn\mu_n\mathcal E+qD_n\dfrac{\mathrm dn}{\mathrm dx}=0$，代入 $\mathcal E=-\dfrac{\mathrm d\varphi}{\mathrm dx}$ 与 $D_n=\mu_nU_T$，得 $\dfrac{\mathrm dn}{n}=\dfrac{\mathrm d\varphi}{U_T}$。

    **第二步（积分）**：沿结从 P 侧积到 N 侧，$\ln\dfrac{n_n}{n_p}=\dfrac{U_{bi}}{U_T}$；代入 $n_n\approx N_D$、$n_p=n_i^2/N_A$，得

    $$U_{bi}=U_T\ln\frac{N_AN_D}{n_i^2}.$$

    **第三步（核对）**：右端只含掺杂浓度与 $n_i$，不含结面积；浓度与电势同向增加，势垒为正。

    **结论**：$U_{bi}=U_T\ln\dfrac{N_AN_D}{n_i^2}$，与结面积无关。$\square$

## 4. PN 结的伏安特性

结边缘的少子浓度随外加电压按玻尔兹曼因子变化，扩散方程把这一边界条件变成正向指数、反向饱和的伏安特性。

!!! abstract "定理 4.1（Shockley 方程）"
    设结面积为 $A_j$，结电流为 $I$，外加电压为 $U$（正偏取正、反偏取负），反向饱和电流为 $I_S$（reverse saturation current），$U_T=kT/q$（命题 2.1）。在低注入并忽略耗尽区复合与串联电阻时，PN 结的伏安特性为

    $$I=I_S\left(e^{U/U_T}-1\right),$$

??? note "推导"
    **目标**：由结边缘少子浓度随外加电压的变化，导出 $I=I_S(e^{U/U_T}-1)$ 并说明 $I_S$ 的组成。

    **已知**：N 区少子（空穴）浓度记为 $p_n$，其平衡值 $p_{n0}=n_i^2/N_D$；P 区平衡少子浓度 $n_{p0}=n_i^2/N_A$（命题 1.1）；扩散电流 $J_p=-qD_p\dfrac{\mathrm dp_n}{\mathrm dx}$（定义 2.1）；$L_p=\sqrt{D_p\tau_p}$、$L_n=\sqrt{D_n\tau_n}$ 为扩散长度，$\tau_p$、$\tau_n$ 为少子寿命；外加电压 $U$ 使势垒由 $U_{bi}$ 变为 $U_{bi}-U$（正偏取正、反偏取负，定义 3.1）。

    **第一步（边界浓度）**：势垒由 $U_{bi}$ 变为 $U_{bi}-U$，使结边缘少子浓度相对于平衡值变化 $e^{U/U_T}$ 倍，即 $p_n(0)=p_{n0}e^{U/U_T}$。

    **第二步（扩散解）**：中性区稳态方程 $D_p\dfrac{\mathrm d^2(p_n-p_{n0})}{\mathrm dx^2}-\dfrac{p_n-p_{n0}}{\tau_p}=0$ 的解为

    $$p_n-p_{n0}=p_{n0}\left(e^{U/U_T}-1\right)e^{-x/L_p},$$

    故边界梯度 $\left.\dfrac{\mathrm dp_n}{\mathrm dx}\right|_{0}=-\dfrac{p_{n0}}{L_p}\left(e^{U/U_T}-1\right)$，代入 $J_p=-qD_p\dfrac{\mathrm dp_n}{\mathrm dx}$ 得 $J_p=\dfrac{qD_pp_{n0}}{L_p}\left(e^{U/U_T}-1\right)$。

    **第三步（合并）**：电子侧同理得 $J_n=\dfrac{qD_nn_{p0}}{L_n}\left(e^{U/U_T}-1\right)$；两股正向扩散电流相加并乘结面积 $A_j$，得

    $$I=A_jq\left(\frac{D_pp_{n0}}{L_p}+\frac{D_nn_{p0}}{L_n}\right)\left(e^{U/U_T}-1\right)\equiv I_S\left(e^{U/U_T}-1\right),$$

    其中 $I_S$ 与 $U$ 无关。

    **第四步（核对）**：$U=0$ 时 $I=0$；$U$ 反向且 $|U|\gg U_T$ 时 $I\approx-I_S$。

    **结论**：$I=I_S(e^{U/U_T}-1)$，$I_S$ 与 $U$ 无关，其表达式已在第三步给出。$\square$

正偏且 $U\gg U_T$ 时 $I\approx I_Se^{U/U_T}$，$U$ 每增加 $U_T\ln10\approx60\ \mathrm{mV}$ 电流增大 10 倍；反偏且 $|U|\gg U_T$ 时 $I\approx-I_S$。正向指数近似是二极管恒压降模型与小信号模型的出发点。

## 5. 工作区与主要参数

按偏置把 PN 结分为正向、反向与击穿三个区；结电容和击穿电压决定了它的频率上限与耐压边界。

!!! abstract "定义 5.1（势垒电容与扩散电容）"
    反偏时空间电荷区宽度随电压变化，等效为耗尽层电荷的充放电，称为**势垒电容**（barrier capacitance）。记零偏势垒电容为 $C_{T0}$，$U$ 为实际偏压（反偏取负），$m=1/2$（突变结）或 $1/3$（缓变结），则

    $$C_T=\frac{C_{T0}}{(1-U/U_{bi})^m}.$$

    反偏越大，$C_T$ 越小。

    正偏时中性区存储的少子电荷随电压变化，等效为**扩散电容**（diffusion capacitance）$C_D=\tau I/U_T$，$\tau$ 为少子寿命。正向导通时 $C_D\gg C_T$；两者并联构成结电容 $C_j=C_T+C_D$，它限制器件的频率上限。

!!! abstract "定义 5.2（击穿）"
    反向电压的幅值增大到击穿电压 $U_{BR}$ 时反向电流急剧上升，称为**击穿**（breakdown）。$U_{BR}<5\ \mathrm{V}$ 以**齐纳击穿**（Zener breakdown）为主，强电场直接使共价键电子隧穿；$U_{BR}>7\ \mathrm{V}$ 以**雪崩击穿**（avalanche breakdown）为主，载流子在强场中碰撞晶格产生倍增。

    击穿后若功耗超过允许值，器件因过热而**热击穿**，这是不可逆损坏；只要外电路把电流限制在允许范围内，电击穿是可逆的。稳压二极管正是长期工作在击穿区的器件。

三个工作区的判据与主要参数对照如下。

| 工作区 | 偏置条件 | 伏安特性 | 主要参数 |
| :--- | :--- | :--- | :--- |
| 正向 | $U>0$，$U\gg U_T$ | $I\approx I_Se^{U/U_T}$ | 正向压降（硅约 $0.7\ \mathrm{V}$）、$C_D$ |
| 反向 | $U<0$，$U_T\ll\lvert U\rvert<U_{BR}$ | $I\approx-I_S$ | $I_S$、$C_T$ |
| 击穿 | $U<0$，$\lvert U\rvert\ge U_{BR}$ | 反向电流急剧增大 | $U_{BR}$、稳压电流范围 |

同一只 PN 结在不同偏置下因此可以是整流器、变容管或稳压管。

## 6. 温度影响与应用边界

温度升高时 $n_i$ 按定义 1.1 指数增长，$I_S$ 随之急剧增大；实际选型还要同时核对击穿、电容与恢复时间。

- **温度**：$I_S$ 每升高 $10\ ^\circ\mathrm{C}$ 约增大一倍，$U_{bi}$ 与正向压降下降；固定电流下正向压降的温度系数约 $-2\sim-2.5\ \mathrm{mV}/^\circ\mathrm{C}$，固定偏置时会使电流上升，需温度补偿。
- **击穿**：齐纳击穿的电压温度系数为负、雪崩为正，二者在 $5\sim7\ \mathrm{V}$ 并存并相互补偿，故该段稳压管温度稳定性最好；稳压管工作电流 $I_Z$ 须满足 $I_{Zmin}\le I_Z\le I_{Zmax}$（两端为手册给定的最小、最大允许电流），否则稳压失效或过流损坏。
- **电容与恢复**：反偏时 $C_T$ 小，变容管借此调谐；正偏时 $C_D$ 大且少子存储造成反向恢复，开关与高频整流应选快恢复管，高频检波应选小结电容。
- **耐压与模型**：$U_{BR}$ 随掺杂浓度降低而升高，高压器件用轻掺杂、厚漂移区；整流管额定反向电压 $U_{RM}$ 应高于反向峰值并留裕量；二极管恒压降模型取的就是 $U_{bi}$ 的量级。

## 例题

!!! example "例 7.1（正向压降与增量电阻）"
    硅二极管 $I_S=10^{-14}\ \mathrm{A}$，$T=300\ \mathrm{K}$，$U_T=26\ \mathrm{mV}$。求 $I=1\ \mathrm{mA}$ 时的端电压 $U$ 与工作点附近的增量电阻 $r_d=\mathrm dU/\mathrm dI$。

??? note "解答"
    因 $U\gg U_T$，由 $I\approx I_Se^{U/U_T}$ 得

    $$U=U_T\ln\frac{I}{I_S}=0.026\ln10^{11}\approx0.026\times25.3\approx0.66\ \mathrm{V}.$$

    对 $I=I_Se^{U/U_T}$ 求导得 $\mathrm dI/\mathrm dU=I/U_T$，故

    $$r_d=\frac{\mathrm dU}{\mathrm dI}=\frac{U_T}{I}=\frac{26\ \mathrm{mV}}{1\ \mathrm{mA}}=26\ \Omega.$$

    于是该工作点附近可等效为 $0.66\ \mathrm{V}$ 恒压源串联 $26\ \Omega$ 电阻，这就是二极管恒压降模型与小信号模型的物理来源。

!!! example "例 7.2（变容二极管的偏压选择）"
    某变容二极管 $C_{T0}=10\ \mathrm{pF}$、$U_{bi}=0.7\ \mathrm{V}$、$m=1/2$，接在 $R=1\ \mathrm{k}\Omega$ 的回路中，回路截止频率为 $f=1/(2\pi RC_T)$。若要求 $f\ge50\ \mathrm{MHz}$，求所需的最小反偏电压。

??? note "解答"
    先由频率要求定出允许的最大结电容：

    $$C_T\le\frac{1}{2\pi Rf}=\frac{1}{2\pi\times10^3\times50\times10^6}\approx3.18\ \mathrm{pF}.$$

    由定义 5.1，$C_T=C_{T0}/\sqrt{1-U/U_{bi}}$，令其不大于 $3.18\ \mathrm{pF}$：

    $$\sqrt{1-\frac{U}{0.7}}\ge\frac{10}{3.18}\approx3.14\quad\Longrightarrow\quad U\le0.7(1-9.89)\approx-6.2\ \mathrm{V}.$$

    故反偏电压至少取 $6.2\ \mathrm{V}$；实际还要核对 $U_{BR}$ 并留裕量。反偏越深，$C_T$ 越小，可用频率越高。

## 习题

1. P 型硅 $N_A=10^{16}\ \mathrm{cm}^{-3}$，$n_i=1.5\times10^{10}\ \mathrm{cm}^{-3}$。求 $p_0$ 与 $n_0$，并说明为什么少子浓度对温度远比对掺杂敏感。
2. 某硅二极管在 $25\ ^\circ\mathrm{C}$ 时 $U=0.65\ \mathrm{V}$（正向导通）。取温度系数 $-2.3\ \mathrm{mV}/^\circ\mathrm{C}$，求 $65\ ^\circ\mathrm{C}$ 时的 $U$，并说明这一效应在放大电路中的后果。
3. 解释为什么稳压二极管把稳压值选在 $5\sim7\ \mathrm{V}$ 附近时温度稳定性最好。

??? note "习题答案"
    **1.** 多子 $p_0\approx N_A=10^{16}\ \mathrm{cm}^{-3}$；由质量作用定律，少子 $n_0=n_i^2/N_A=2.25\times10^{4}\ \mathrm{cm}^{-3}$。多子浓度由掺杂固定、几乎不随温度变化；少子浓度正比于 $n_i^2$，其相对变化率是 $n_i$ 的两倍，故对温度远比对掺杂敏感。

    **2.** $U(65\ ^\circ\mathrm{C})=0.65-2.3\times10^{-3}\times40\approx0.558\ \mathrm{V}$。温度升高使正向压降下降；在固定偏置电路中，若把它作为晶体管的发射结，基极—发射极电压基本不变时集电极电流将随之上升，这是放大电路必须做温度补偿的原因。

    **3.** $5\ \mathrm{V}$ 以下以齐纳击穿为主，电压温度系数为负；$7\ \mathrm{V}$ 以上以雪崩击穿为主，温度系数为正；两者在 $5\sim7\ \mathrm{V}$ 并存并相互抵消，故该段稳压管的电压温度系数接近零。

## 相关页面

- 先修：[线性电路基础回顾](linear-circuit-review.md)：参考方向、欧姆定律与电场—电势关系。
- 后续：[二极管及其应用电路](diode.md)：恒压降与小信号模型；[双极型晶体管](bjt.md)：少子扩散；[场效应管](mosfet.md)：源漏结与结电容。
- 应用：[基本放大电路](amplifier-basics.md)、[功率放大与直流稳压电源](power-supply.md)：温度漂移与击穿裕量。
- 数字侧：[数制、编码与逻辑代数](../digital/number-systems.md)：逻辑电平与器件开关的背景。
- 本区索引：[模拟电子技术](index.md)；所属模块：[电子与信息](../index.md)。
