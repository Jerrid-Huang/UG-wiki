# 单电子原子与光谱

只有一个电子的两体库仑体系（氢、类氢离子、碱金属的价电子以及众多奇特原子）是检验量子化假设最简单的舞台。本页从氢原子光谱的里德伯规律出发，定量推导玻尔模型的轨道、速度与能级，再把同一套标度律推广到类氢离子、同位素、里德伯态与奇特原子，并用量子亏损处理碱金属的价电子光谱。

!!! tip "前置与后续"
    前置：[旧量子论与氢原子](../quantum/origins.md)、[氢原子与角动量](../quantum/hydrogen.md)、[原子物理](../quantum/atomic-physics.md)。
    后续：[自旋与角动量](../quantum/spin.md)、[交换对称性与多电子原子](../quantum/many-electron.md)、[量子力学·微扰与散射](../qm/perturbation-scattering.md)。

## 1. 氢原子光谱与线系规律

氢原子在放电管中发出分立的线状光谱，可见光区最亮的是巴耳末系。把谱线位置换算成波数后，整条光谱可以用两个正整数与一个常数完全刻画，这是能级量子化最直接的经验证据。

!!! abstract "定义 1.1（波数、光谱项与线系限）"
    波数定义为 $\tilde\nu=1/\lambda=\nu/c$。氢原子光谱的经验规律可写成里德伯公式

    $$\tilde\nu=T(m)-T(n),\qquad T(n)=\frac{R}{n^2},$$

    其中 $m,n$ 为正整数且 $n>m$，$T(n)$ 称为光谱项。固定 $m$、令 $n=m+1,m+2,\dots$ 得到一条谱线系；当 $n\to\infty$ 时 $\tilde\nu\to T(m)=R/m^2$，对应波长 $\lambda_\infty=m^2/R$ 称为线系限。氢的里德伯常数为 $R_{\mathrm H}=1.0967758\times10^7\ \mathrm{m^{-1}}$，而无限重核的理论值为 $R_\infty=1.0973732\times10^7\ \mathrm{m^{-1}}$，两者之差来自原子核的有限质量。

!!! abstract "命题 1.2（氢原子的五个线系）"
    里德伯公式给出五个观测线系，波长均按真空值计：

    - 赖曼系 $m=1$：紫外区，第一条 $2\to1$ 为 $121.6\ \mathrm{nm}$，系限 $91.2\ \mathrm{nm}$；
    - 巴耳末系 $m=2$：可见光区，$\mathrm{H}_\alpha$（$3\to2$）为 $656.5\ \mathrm{nm}$，系限 $364.7\ \mathrm{nm}$；
    - 帕邢系 $m=3$：红外区，第一条 $4\to3$ 为 $1875.6\ \mathrm{nm}$，系限 $820.6\ \mathrm{nm}$；
    - 布喇开系 $m=4$：红外区，第一条 $5\to4$ 为 $4052\ \mathrm{nm}$，系限 $1459\ \mathrm{nm}$；
    - 普丰德系 $m=5$：红外区，第一条 $6\to5$ 为 $7460\ \mathrm{nm}$，系限 $2279\ \mathrm{nm}$。

每个线系内部，相邻谱线的波数差随 $n$ 增大而减小，谱线向短波方向越来越密并汇入线系限；线系限以外（波长更短）是连续谱，对应电子从自由态复合到该能级。谱线系在紫外、可见与红外之间分簇，正是能级随 $n$ 按 $1/n^2$ 密集的直接后果。

## 2. 玻尔模型：轨道、速度与能级

经典电动力学预言加速的电子会不断辐射而落入原子核，原子不可能稳定。玻尔模型用定态与频率条件替换这一困难，并加入角动量量子化，把光谱项与定态能量对应起来。

!!! abstract "定义 2.1（定态与跃迁假设）"
    玻尔模型包含三条假设：

    1. 定态假设：电子只能在一组分立的稳定轨道上运动，每个定态具有确定能量 $E_n$，处于定态时不辐射；
    2. 频率条件：从定态 $n$ 跃迁到 $m$ 时吸收或发射光子，$h\nu=E_n-E_m$；
    3. 角动量量子化：$L=\mu vr=n\hbar$，$n=1,2,3,\dots$，$\mu$ 为电子与核的约化质量。

!!! abstract "定理 2.2（玻尔轨道、速度与能级）"
    电子在电荷 $+Ze$ 的核库仑场中作圆轨道运动并满足 $L=n\hbar$，则

    $$r_n=\frac{m_{\mathrm e}}{\mu}\frac{n^2}{Z}a_0,\qquad v_n=\frac{Z\alpha c}{n},\qquad E_n=-\frac{\mu}{m_{\mathrm e}}\frac{Z^2}{n^2}Ry,$$

    其中 $a_0=4\pi\varepsilon_0\hbar^2/(m_{\mathrm e}e^2)=0.0529\ \mathrm{nm}$，$\alpha=e^2/(4\pi\varepsilon_0\hbar c)\approx1/137$，$Ry=\tfrac12m_{\mathrm e}c^2\alpha^2=13.6\ \mathrm{eV}$。

??? note "推导"
    **要证**：在库仑圆轨道与 $L=n\hbar$ 条件下，$r_n,v_n,E_n$ 具有上述形式。

    **已知**：(1) 向心力由库仑力提供，$\mu v^2/r=Ze^2/(4\pi\varepsilon_0r^2)$；(2) $\mu vr=n\hbar$；(3) 总能量 $E=\tfrac12\mu v^2-Ze^2/(4\pi\varepsilon_0r)$。

    **第一步**（消去 $v$ 求半径）：由 (2) 得 $v=n\hbar/(\mu r)$，代入 (1) 得 $r_n=4\pi\varepsilon_0\hbar^2n^2/(\mu Ze^2)=(m_{\mathrm e}/\mu)(n^2/Z)a_0$。

    **第二步**（求速度）：把 $r_n$ 代回 (2)，得 $v_n=n\hbar/(\mu r_n)=Ze^2/(4\pi\varepsilon_0\hbar n)=Z\alpha c/n$。

    **第三步**（求能量）：由 (1) 有 $\tfrac12\mu v^2=Ze^2/(8\pi\varepsilon_0r)$，故 $E_n=-Ze^2/(8\pi\varepsilon_0r_n)=-\mu Z^2e^4/[2(4\pi\varepsilon_0)^2\hbar^2n^2]=-(\mu/m_{\mathrm e})(Z^2/n^2)Ry$。

    **结论**：半径按 $n^2/Z$ 量子化，速度按 $Z/n$ 量子化，能级按 $Z^2/n^2$ 量子化，基态能量为 $-Ry=-13.6\ \mathrm{eV}$。$\square$

!!! abstract "定理 2.3（里德伯公式与里德伯常数）"
    由定态 $n$ 跃迁到 $m<n$ 的辐射波数为

    $$\tilde\nu=\frac{E_n-E_m}{hc}=R_AZ^2\left(\frac{1}{m^2}-\frac{1}{n^2}\right),\qquad R_A=\frac{R_\infty}{1+m_{\mathrm e}/M},$$

    其中 $R_\infty=m_{\mathrm e}e^4/[(4\pi\varepsilon_0)^2 4\pi\hbar^3c]=m_{\mathrm e}c\alpha^2/(2h)$，$M$ 为原子核质量。

??? note "推导"
    **要证**：谱线波数满足里德伯公式，且常数为 $R_A=R_\infty/(1+m_{\mathrm e}/M)$。

    **已知**：(1) 定理 2.2 的能级 $E_n=-(\mu/m_{\mathrm e})Z^2Ry/n^2$；(2) 约化质量 $\mu=m_{\mathrm e}M/(m_{\mathrm e}+M)$；(3) 光子能量 $h\nu=hc\tilde\nu=E_n-E_m$。

    **第一步**（代入能级）：$hc\tilde\nu=(\mu/m_{\mathrm e})Z^2Ry(1/m^2-1/n^2)$，两端除以 $hc$ 并利用 $Ry/(hc)=R_\infty$，得 $\tilde\nu=(\mu/m_{\mathrm e})Z^2R_\infty(1/m^2-1/n^2)$。

    **第二步**（整理约化质量）：$\mu/m_{\mathrm e}=M/(m_{\mathrm e}+M)=1/(1+m_{\mathrm e}/M)$，代入即得 $R_A=R_\infty/(1+m_{\mathrm e}/M)$。

    **结论**：里德伯常数不是经验常数，而由 $m_{\mathrm e},e,\hbar,c$ 决定；核质量有限时按 $1/(1+m_{\mathrm e}/M)$ 修正。$\square$

## 3. 类氢离子、约化质量与同位素位移

把核电荷换成 $Ze$ 或把核质量换成不同同位素的质量，光谱会按简单的标度律移动；$\mathrm{He}^+$ 的皮克林线系与氢巴耳末系的近似重合正来源于此。两体问题的关键是把核的运动与电子的运动分离，只保留相对运动坐标。

!!! abstract "定义 3.1（类氢体系与约化质量）"
    一个电荷为 $+Ze$、质量为 $M$ 的核与一个质量为 $m$、电荷为 $-e$ 的粒子在库仑力下束缚，称为类氢体系。两体相对运动的约化质量为

    $$\mu=\frac{mM}{m+M},\qquad \frac{1}{\mu}=\frac{1}{m}+\frac{1}{M}.$$

!!! abstract "命题 3.2（类氢标度律与同位素位移）"
    对类氢体系，$r_n\propto n^2/(Z\mu)$，$E_n\propto\mu Z^2/n^2$，波数 $\tilde\nu\propto\mu Z^2(1/m^2-1/n^2)$。同一元素两种同位素（核质量 $M_1<M_2$）的同一谱线相对位移满足

    $$\frac{\delta\lambda}{\lambda}\simeq\frac{R_2-R_1}{R_1}\simeq m_{\mathrm e}\left(\frac{1}{M_1}-\frac{1}{M_2}\right).$$

氢与氘的巴耳末线经核质量修正后分别对应 $R_{\mathrm H}=1.0967758\times10^7\ \mathrm{m^{-1}}$ 与 $R_{\mathrm D}=1.0970743\times10^7\ \mathrm{m^{-1}}$，$\mathrm{H}_\alpha$ 的真空波长差为 $\lambda_{\mathrm H}-\lambda_{\mathrm D}\approx0.179\ \mathrm{nm}$，这一可分辨的小位移是光谱证认氘的依据。对 $\mathrm{He}^+$，$Z=2$ 使结合能变为 $54.4\ \mathrm{eV}$、第一玻尔轨道缩为 $a_0/2$；$n\to4$ 的皮克林系中 $6\to4$ 谱线位于 $656.2\ \mathrm{nm}$，与氢的 $\mathrm{H}_\alpha$ 只差约 $0.27\ \mathrm{nm}$，差别来自 $R_{\mathrm{He}^+}\neq R_{\mathrm H}$。

## 4. 轨道图、能级图与跃迁

轨道图把定态画成半径 $r_n=n^2a_0/Z$ 的同心圆，能级图把定态画成水平线；前者直观但不严格（微观电子没有确定轨道），后者才是分析光谱的主要工具。取电子在无穷远且静止为能量零点时，所有束缚态能量均为负。

!!! abstract "命题 4.1（轨道间隔、能级间隔与连续谱）"
    相邻轨道半径之差为 $r_{n+1}-r_n=(2n+1)a_0/Z$，向外迅速增大。相邻能级间隔为

    $$\Delta E_{n+1,n}=Z^2Ry\left(\frac{1}{n^2}-\frac{1}{(n+1)^2}\right)=Z^2Ry\frac{2n+1}{n^2(n+1)^2}\simeq\frac{2Z^2Ry}{n^3}.$$

    能级向 $E=0$ 密集并在此处与连续谱衔接；基态电离能 $I=|E_1|=13.6Z^2\ \mathrm{eV}$。

氢的能级为 $E_1=-13.6\ \mathrm{eV}$、$E_2=-3.4\ \mathrm{eV}$、$E_3=-1.51\ \mathrm{eV}$，第一激发能 $10.2\ \mathrm{eV}$。发射光谱来自激发态向低能级的跃迁，可以有不同初态并发生级联，因此同时出现赖曼、巴耳末等线系；吸收光谱则通常从基态出发，对冷氢原子只能看到赖曼系。若初态处于连续区 $E>0$，电子复合到束缚态 $n$ 发出的光子能量 $E+|E_n|$ 连续变化，形成线系限外侧的连续谱；反过来，$h\nu>|E_n|$ 时发生光电离。

电偶极跃迁还受角动量选择定则约束：$\Delta l=\pm1$，$\Delta m_l=0,\pm1$。玻尔模型给出的能级只依赖 $n$，无法区分同一 $n$ 的不同 $l$；要解释碱金属中 $l$ 简并的解除以及谱线的双线结构，必须引入原子实与自旋。

## 5. 碱金属原子：穿透、屏蔽与量子亏损

碱金属原子有一个 $ns$ 价电子、其余壳层全满。满壳层的总轨道角动量与总自旋都为零，电荷分布球对称，与原子核一起构成原子实；价电子在原子实的中心势场中运动，因而可当作单电子体系处理，但其能级同时依赖 $n$ 与 $l$。

!!! abstract "定义 5.1（原子实与量子亏损）"
    碱金属的内层满壳层与原子核合称原子实，其总轨道角动量、总自旋均为零，对价电子只提供球对称的有效势。把价电子能级写作

    $$E_{nl}=-\frac{hcR}{(n-\Delta_{nl})^2},$$

    $\Delta_{nl}$ 称为量子数亏损，$n^*=n-\Delta_{nl}$ 称为有效主量子数。

!!! abstract "定理 5.2（穿透效应与量子亏损）"
    若价电子感受到平均有效核电荷 $Z^*_{nl}>1$，则

    $$E_{nl}=-\frac{\mu c^2\alpha^2}{2}\frac{Z_{nl}^{*2}}{n^2}=-\frac{hcR}{(n-\Delta_{nl})^2},\qquad \Delta_{nl}=n\left(1-\frac{1}{Z_{nl}^*}\right)>0.$$

    电子出现在核附近的概率随 $l$ 增大而减小，故 $Z^*_{ns}>Z^*_{np}>Z^*_{nd}>\dots$，对应 $\Delta_{ns}>\Delta_{np}>\Delta_{nd}>\dots$。

??? note "推导"
    **要证**：在有效核电荷 $Z^*_{nl}>1$ 下，能级可写为量子亏损形式且 $\Delta_{nl}>0$。

    **已知**：(1) 价电子在近核处的概率越大，感受到的有效核电荷越大，$Z^*_{ns}>Z^*_{np}>Z^*_{nd}>\cdots>1$；(2) 类氢能级 $E_{nl}=-\tfrac12\mu c^2\alpha^2Z_{nl}^{*2}/n^2$ 且 $hcR=\tfrac12\mu c^2\alpha^2$。

    **第一步**（改写能级）：令 $n^*=n/Z^*_{nl}$，则 (2) 化为 $E_{nl}=-\tfrac12\mu c^2\alpha^2/n^{*2}=-hcR/n^{*2}$。

    **第二步**（引入亏损）：由 (1) 知 $Z^*_{nl}>1$，故 $n^*<n$；令 $\Delta_{nl}=n-n^*=n(1-1/Z^*_{nl})$，代入第一步即得 $E_{nl}=-hcR/(n-\Delta_{nl})^2$。

    **结论**：$l$ 越小，$Z^*$ 越大、$n^*$ 越小、$\Delta_{nl}$ 越大，能级下移越显著；同一 $n$ 的 $l$ 简并因此解除。$\square$

钠原子基态的量子亏损与能级下移最明显：$\Delta_{3s}=1.373$，$n^*=1.627$，$3s$ 结合能为 $5.14\ \mathrm{eV}$，远大于氢 $n=3$ 的 $1.51\ \mathrm{eV}$。实验值表明 $\Delta_{nl}$ 主要由 $l$ 决定、随 $n$ 变化很弱，因此常记作 $\Delta_l$：

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $\Delta_{ns}$ | 1.373 | 1.358 | 1.354 | 1.352 | 1.351 | 1.351 |
| $\Delta_{np}$ | 0.883 | 0.867 | 0.862 | 0.860 | 0.859 | 0.858 |
| $\Delta_{nd}$ | 0.0110 | 0.0134 | 0.0145 | 0.0156 | 0.0161 | 0.0155 |
| $\Delta_{nf}$ | — | 0.0019 | 0.0026 | 0.0029 | 0.0036 | 0.0043 |

以 Na 基态 $3s$ 为低能级，四类跃迁构成四个线系：

- 主线系：$np\to3s$，$\tilde\nu=R\left[\frac{1}{(3-\Delta_s)^2}-\frac{1}{(n-\Delta_p)^2}\right]$，$n=3,4,\dots$；
- 锐线系：$ns\to3p$，$\tilde\nu=R\left[\frac{1}{(3-\Delta_p)^2}-\frac{1}{(n-\Delta_s)^2}\right]$，$n=4,5,\dots$；
- 漫线系：$nd\to3p$，$\tilde\nu=R\left[\frac{1}{(3-\Delta_p)^2}-\frac{1}{(n-\Delta_d)^2}\right]$，$n=3,4,\dots$；
- 基线系：$nf\to3d$，$\tilde\nu=R\left[\frac{1}{(3-\Delta_d)^2}-\frac{1}{(n-\Delta_f)^2}\right]$，$n=4,5,\dots$。

除 $s$ 能级外，$l\ge1$ 的能级在自旋–轨道耦合下分裂为 $j=l\pm1/2$ 两层，于是主线系与锐线系呈双线、漫线系与基线系呈三线；Na 黄色双线 $589.0\ \mathrm{nm}$ 与 $589.6\ \mathrm{nm}$ 即主线系第一条的双线结构。双线间隔随 $Z$ 增大而迅速增大，其定量公式超出本页范围，可参阅[自旋与角动量](../quantum/spin.md)与[原子物理](../quantum/atomic-physics.md)。

## 6. 特殊单电子体系

一切由库仑力束缚的两体体系都沿用量子化条件，只需把粒子质量换为约化质量、核电荷换为 $Z$。改变质量与电荷得到的三类极端体系是里德伯原子、奇特原子与粒子素；它们把单电子标度律推到宏观尺度或核尺度。

!!! abstract "命题 6.1（里德伯态的标度关系）"
    主量子数 $n\gg1$ 的里德伯态满足 $r_n\propto n^2$、束缚能 $I_n\propto n^{-2}$、相邻能级间隔 $\Delta E\propto n^{-3}$；其寿命长、极化率大，易被外场和碰撞电离。

对 $n=100$ 的氢原子里德伯态，$r\approx0.53\ \mu\mathrm{m}$，$I\approx13.6\ \mathrm{meV}$，$\Delta E\approx27\ \mu\mathrm{eV}$；无碰撞寿命可达毫秒甚至秒量级，但在室温下热碰撞（$k_BT\approx25\ \mathrm{meV}$）已足以使其电离，因此需在高真空中研究。里德伯态还表现出强场电离与近乎等间距的微波共振，是研究强场原子物理与量子亏损的常用平台。

把价电子换成带负电的 $\mu^-$、$\pi^-$、$K^-$ 或反质子 $\bar p$，就得到奇特原子。此时仍用类氢公式，但约化质量 $\mu=mM/(m+M)$ 取代 $m_{\mathrm e}$：$E_n=-(\mu/m_{\mathrm e})Z^2Ry/n^2$，$r_n=(m_{\mathrm e}/\mu)(n^2/Z)a_0$。氢 $\mu$ 原子中 $\mu^-$ 与质子组成 $\mu\approx186m_{\mathrm e}$ 的两体系统，基态结合能为 $2.53\ \mathrm{keV}$、半径为 $2.84\times10^{-13}\ \mathrm{m}$，前者约为氢的 186 倍，后者约为氢的 1/186；对 $Z=50$ 的重核，半径缩至 $5\times10^{-15}\ \mathrm{m}$ 量级，已接近核半径，故奇特原子的能级可用作探测核电荷分布与核磁矩的探针。

若把原子核换成正电子或其他带正电粒子，则得到粒子素：$\mu^+e^-$ 为 $\mu$ 子素（约化质量约 $0.995m_{\mathrm e}$，性质类似轻氢同位素，寿命约 $2.2\ \mu\mathrm{s}$），$\pi^+e^-$ 为 $\pi$ 介子素；$e^+e^-$ 为电子偶素（又称正电子素），约化质量 $\mu=m_{\mathrm e}/2$，故基态结合能 $6.8\ \mathrm{eV}$、玻尔半径 $2a_0=0.106\ \mathrm{nm}$，并因正反粒子湮灭而很快消失。由正电子与反质子组成的反氢原子 $\bar pe^+$ 在电磁相互作用下应具有与氢完全相同的能级和光谱，实验室已能产生、俘获并观测其 $1S\to2S$ 跃迁，用来检验 CPT 对称性与反物质的重力行为。

## 例题

!!! example "例 7.1（氢光谱线的波长与波段）"
    取 $R_{\mathrm H}=1.0967758\times10^7\ \mathrm{m^{-1}}$，求氢原子赖曼系第一条、巴耳末系第一条以及布喇开系系限的真空波长，并指出各属哪个波段。

??? note "解答"
    赖曼系第一条为 $2\to1$：$1/\lambda=R_{\mathrm H}(1-1/4)=0.75R_{\mathrm H}$，得 $\lambda=121.6\ \mathrm{nm}$，属紫外区。

    巴耳末系第一条为 $3\to2$：$1/\lambda=R_{\mathrm H}(1/4-1/9)=5R_{\mathrm H}/36$，得 $\lambda=656.5\ \mathrm{nm}$，属可见光区，即 $\mathrm{H}_\alpha$。

    布喇开系系限 $m=4$、$n\to\infty$：$\lambda_\infty=16/R_{\mathrm H}=1459\ \mathrm{nm}$，属红外区。

!!! example "例 7.2（氦离子的里德伯常数与皮克林线）"
    取 $R_\infty=1.0973732\times10^7\ \mathrm{m^{-1}}$ 与 $m_{\mathrm e}/m_{\mathrm p}=1/1836$，求 $\mathrm{He}^+$ 的里德伯常数及其 $6\to4$ 跃迁的真空波长，并解释该线与氢 $3\to2$ 线为何如此接近。

??? note "解答"
    $\mathrm{He}^+$ 的核质量为 $M\approx4m_{\mathrm p}$，故 $R_{\mathrm{He}^+}=R_\infty/[1+m_{\mathrm e}/(4m_{\mathrm p})]\approx1.0972238\times10^7\ \mathrm{m^{-1}}$。

    对 $Z=2$ 的 $6\to4$ 跃迁，$1/\lambda=4R_{\mathrm{He}^+}(1/16-1/36)=(5/36)R_{\mathrm{He}^+}$，得 $\lambda\approx656.2\ \mathrm{nm}$。

    氢 $3\to2$ 的系数 $1/4-1/9=5/36$ 与 $\mathrm{He}^+$ 的 $4(1/16-1/36)=5/36$ 相同，差别只剩 $R_{\mathrm{He}^+}$ 与 $R_{\mathrm H}$ 的微小不同，故两线在可见光区几乎重合。

!!! example "例 7.3（用量子亏损估算钠黄线）"
    钠原子 $3s$ 与 $3p$ 的量子亏损分别为 $\Delta_s=1.373$、$\Delta_p=0.883$。取 $R_\infty=1.0973732\times10^7\ \mathrm{m^{-1}}$，估算 $3p\to3s$ 的真空波长。

??? note "解答"
    $1/\lambda=R_\infty\left[(3-1.373)^{-2}-(3-0.883)^{-2}\right]=R_\infty(0.3778-0.2231)=1.697\times10^6\ \mathrm{m^{-1}}$，故 $\lambda\approx589.3\ \mathrm{nm}$，与观测到的 $589.0\ \mathrm{nm}$、$589.6\ \mathrm{nm}$ 双线平均值一致。

## 习题

1. 氢原子 $n=6\to5$ 的谱线属于哪个线系？求其真空波长与该线系的系限波长。
2. 某类氢离子的赖曼系第一条线真空波长为 $30.4\ \mathrm{nm}$。求核电荷数 $Z$、该离子种类及其基态电离能。
3. 钠原子锐线系第一条为 $4s\to3p$。取 $\Delta_s(n=4)=1.358$、$\Delta_p(n=3)=0.883$，求其真空波长。

??? note "习题答案"
    1. $6\to5$ 对应 $m=5$，属普丰德系；$1/\lambda=R_{\mathrm H}(1/25-1/36)=11R_{\mathrm H}/900$，得 $\lambda\approx7459.9\ \mathrm{nm}$；系限 $\lambda_\infty=25/R_{\mathrm H}\approx2279.4\ \mathrm{nm}$。
    2. $1/\lambda=Z^2R_\infty(1-1/4)$，故 $Z^2=(1/30.4\ \mathrm{nm})/(0.75R_\infty)\approx4.00$，得 $Z=2$，即 $\mathrm{He}^+$；基态电离能 $=13.6\times4\ \mathrm{eV}=54.4\ \mathrm{eV}$。
    3. $1/\lambda=R_\infty\left[(3-0.883)^{-2}-(4-1.358)^{-2}\right]=R_\infty(0.2231-0.1433)=0.0799R_\infty$，得 $\lambda\approx1141\ \mathrm{nm}$，属红外区。

## 相关页面

- [旧量子论与氢原子](../quantum/origins.md)：量子化假设的提出与早期原子模型。
- [氢原子与角动量](../quantum/hydrogen.md)：中心力场的严格量子力学解与电子云。
- [原子物理](../quantum/atomic-physics.md)：精细结构、多电子原子、外场与分子光谱。
- [自旋与角动量](../quantum/spin.md)：自旋、角动量耦合与选择定则的微观起源。
- [交换对称性与多电子原子](../quantum/many-electron.md)：原子实、屏蔽与周期表。
- [量子力学·微扰与散射](../qm/perturbation-scattering.md)：能级修正与跃迁矩阵元的系统计算。
- 本区：[原子模型的发展](atomic-models.md)（实验史与玻尔假设的来源）、[电子自旋与原子能级的精细结构](fine-structure.md)（双线结构的定量来源）、[Zeeman 效应与 Stark 效应](zeeman-stark.md)（外场中的能级分裂）
