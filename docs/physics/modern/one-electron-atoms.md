# 单电子原子与光谱

氢原子可见光区的巴耳末线系满足里德伯公式，谱线位置只由两个正整数决定，这是能级量子化最直接的经验证据。本页由此推导玻尔模型的轨道、速度与能级，再推广到类氢离子、同位素、里德伯态与奇特原子，并用原子实与量子亏损处理碱金属光谱。本页只讨论单电子与准单电子体系的能级位置与光谱规律，精细结构与外场效应的定量处理留到后续页面。

!!! tip "前置与后续"
    前置：[原子模型的发展](atomic-models.md)（玻尔假设与卢瑟福散射）、[量子论的起源：黑体辐射、光电效应与原子模型](../quantum/origins.md)（旧量子论）、[氢原子与角动量](../quantum/hydrogen.md)（角动量量子化；入门概要，本页只引用其结论）。
    后续：[电子自旋与原子能级的精细结构](fine-structure.md)（双线与精细结构）、[自旋与泡利矩阵](../quantum/spin.md)（自旋与选择定则）、[交换对称性与多电子原子](../quantum/many-electron.md)（原子实与屏蔽）。

## 1. 氢原子光谱与线系规律

氢原子在放电管中发出分立的线状光谱，可见光区最亮的是巴耳末系。把谱线位置换算成波数后，整条光谱可用两个正整数与一个常数完全刻画，这是本页模型的出发点。

!!! abstract "定义 1.1（波数、光谱项与线系限）"
    波数定义为 $\tilde\nu=1/\lambda=\nu/c$（$\nu$ 为频率，$\lambda$ 为真空波长）。氢原子光谱的经验规律可写成里德伯公式

    $$\tilde\nu=T(m)-T(n),\qquad T(n)=\frac{R}{n^2},$$

    其中 $m,n$ 为正整数且 $n>m$，$T(n)$ 称为光谱项，$R$ 为该体系的里德伯常数（氢 $R_{\mathrm H}=1.0967758\times10^7\ \mathrm{m^{-1}}$，无限重核 $R_\infty=1.0973732\times10^7\ \mathrm{m^{-1}}$）。固定 $m$、令 $n=m+1,m+2,\dots$ 得到一条线系；$n\to\infty$ 时 $\tilde\nu\to T(m)=R/m^2$，对应波长 $\lambda_\infty=m^2/R$ 称为线系限。

固定 $m$ 得到五条观测线系；下表列出各线系第一条线（$n=m+1$）与线系限的真空波长：

| 线系 | $m$ | 波段 | 第一条 | 线系限 $\lambda_\infty/\mathrm{nm}$ |
| :--- | :---: | :--- | :--- | ---: |
| 赖曼系 | 1 | 紫外 | $121.6\ \mathrm{nm}$（$2\to1$） | 91.2 |
| 巴耳末系 | 2 | 可见 | $656.5\ \mathrm{nm}$（$3\to2$，$\mathrm{H}_\alpha$） | 364.7 |
| 帕邢系 | 3 | 红外 | $1875.6\ \mathrm{nm}$（$4\to3$） | 820.6 |
| 布喇开系 | 4 | 红外 | $4052\ \mathrm{nm}$（$5\to4$） | 1459 |
| 普丰德系 | 5 | 红外 | $7460\ \mathrm{nm}$（$6\to5$） | 2279 |

## 2. 玻尔模型：轨道、速度与能级

经典电动力学预言加速的电子会不断辐射而落入原子核，原子不可能稳定。玻尔模型用定态与频率条件替换这一困难，并加入角动量量子化，把光谱项与定态能量对应起来。

!!! abstract "定义 2.1（定态与跃迁假设）"
    取电子质量 $m_{\mathrm e}$、核质量 $M$；两体相对运动用约化质量

    $$\mu=\frac{m_{\mathrm e}M}{m_{\mathrm e}+M}.$$

    核固定近似（$M\gg m_{\mathrm e}$）下 $\mu\simeq m_{\mathrm e}$；核质量有限时必须用 $\mu$ 取代 $m_{\mathrm e}$。玻尔模型包含三条假设：

    1. 定态假设：电子只能在一组分立的稳定轨道上运动，每个定态具有确定能量 $E_n$，处于定态时不辐射；
    2. 频率条件：从定态 $n$ 跃迁到 $m$ 时吸收或发射光子，$h\nu=E_n-E_m$；
    3. 角动量量子化：$L=\mu vr=n\hbar$，$n=1,2,3,\dots$，其中 $L$ 为电子相对核的轨道角动量。

!!! abstract "定理 2.2（玻尔轨道、速度与能级）"
    在点核、非相对论（$Z\alpha\ll1$）、圆轨道、忽略辐射的近似下，电子在电荷为 $+Ze$（$Z$ 为核电荷数）、质量为 $M$ 的核库仑场中相对运动（约化质量 $\mu$ 见定义 2.1），并满足 $L=n\hbar$，则

    $$r_n=\frac{m_{\mathrm e}}{\mu}\frac{n^2}{Z}a_0,\qquad v_n=\frac{Z\alpha c}{n},\qquad E_n=-\frac{\mu}{m_{\mathrm e}}\frac{Z^2}{n^2}Ry,$$

    其中 $a_0=4\pi\varepsilon_0\hbar^2/(m_{\mathrm e}e^2)=0.0529\ \mathrm{nm}$，$\alpha=e^2/(4\pi\varepsilon_0\hbar c)\approx1/137$，$Ry=\tfrac12m_{\mathrm e}c^2\alpha^2=13.6\ \mathrm{eV}$，$v_n$ 为轨道速度。核固定时 $m_{\mathrm e}/\mu\to1$，$r_n=n^2a_0/Z$、$E_n=-Z^2Ry/n^2$。

??? note "推导"
    **要证**：在库仑圆轨道与 $L=n\hbar$ 条件下，$r_n,v_n,E_n$ 具有上述形式。

    **已知**：（1）向心力由库仑力提供，$\mu v^2/r=Ze^2/(4\pi\varepsilon_0r^2)$；（2）$\mu vr=n\hbar$；（3）总能量 $E=\tfrac12\mu v^2-Ze^2/(4\pi\varepsilon_0r)$。

    **第一步（求半径）**：由（2）得 $v=n\hbar/(\mu r)$，代入（1）得 $r_n=4\pi\varepsilon_0\hbar^2n^2/(\mu Ze^2)=(m_{\mathrm e}/\mu)(n^2/Z)a_0$。

    **第二步（求速度）**：把 $r_n$ 代回（2），得 $v_n=n\hbar/(\mu r_n)=Ze^2/(4\pi\varepsilon_0\hbar n)=Z\alpha c/n$。

    **第三步（求能量）**：由（1）有 $\tfrac12\mu v^2=Ze^2/(8\pi\varepsilon_0r)$，故 $E_n=-Ze^2/(8\pi\varepsilon_0r_n)=-\mu Z^2e^4/[2(4\pi\varepsilon_0)^2\hbar^2n^2]=-(\mu/m_{\mathrm e})(Z^2/n^2)Ry$。

    **结论**：$r_n\propto n^2/Z$、$v_n\propto Z/n$、$E_n\propto Z^2/n^2$，基态（核固定）$E_1=-Ry=-13.6\ \mathrm{eV}$。 $\square$

!!! abstract "定理 2.3（里德伯公式与里德伯常数）"
    在定理 2.2 的近似下，由 $n$ 跃迁到 $m<n$ 的辐射波数为

    $$\tilde\nu=\frac{E_n-E_m}{hc}=R_AZ^2\left(\frac{1}{m^2}-\frac{1}{n^2}\right),\qquad R_A=\frac{R_\infty}{1+m_{\mathrm e}/M},$$

    其中 $R_\infty=\dfrac{m_{\mathrm e}e^4}{(4\pi\varepsilon_0)^2 4\pi\hbar^3c}=\dfrac{m_{\mathrm e}c\alpha^2}{2h}$，$M$ 为原子核质量，$R_A$ 为该核素体系的里德伯常数。

??? note "推导"
    **要证**：谱线波数满足里德伯公式，且常数为 $R_A=R_\infty/(1+m_{\mathrm e}/M)$。

    **已知**：（1）定理 2.2 的能级 $E_n=-(\mu/m_{\mathrm e})Z^2Ry/n^2$；（2）约化质量 $\mu=m_{\mathrm e}M/(m_{\mathrm e}+M)$（定义 2.1）；（3）光子能量 $h\nu=hc\tilde\nu=E_n-E_m$，且 $Ry/(hc)=R_\infty$。

    **第一步（能量差）**：$hc\tilde\nu=E_n-E_m=(\mu/m_{\mathrm e})Z^2Ry(1/m^2-1/n^2)$。

    **第二步（化为波数）**：两端除以 $hc$，利用 $Ry/(hc)=R_\infty$，得 $\tilde\nu=(\mu/m_{\mathrm e})Z^2R_\infty(1/m^2-1/n^2)$。

    **第三步（整理约化质量）**：$\mu/m_{\mathrm e}=M/(m_{\mathrm e}+M)=1/(1+m_{\mathrm e}/M)$，代入即得 $R_A=R_\infty/(1+m_{\mathrm e}/M)$。

    **结论**：里德伯常数由 $m_{\mathrm e},e,\hbar,c$ 决定；核质量有限时乘以 $(1+m_{\mathrm e}/M)^{-1}$。 $\square$

## 3. 类氢离子、约化质量与同位素位移

改变核电荷或核质量时，光谱按简单标度律移动；$\mathrm{He}^+$ 的皮克林线系与氢巴耳末系近似重合即源于此。两体问题需分离核与电子的运动，只保留相对坐标。

!!! abstract "定义 3.1（类氢体系）"
    一个电荷为 $+Ze$、质量为 $M$ 的核与一个电荷为 $-e$、质量为 $m$ 的粒子在库仑力下束缚，称为类氢体系；对电子取 $m=m_{\mathrm e}$。两体相对运动由定义 2.1 的约化质量 $\mu$ 描述，$Z$ 与 $M$ 是两个独立的控制参数。

!!! abstract "命题 3.2（类氢标度律与同位素位移）"
    在定理 2.2、2.3 的近似下，将 $m_{\mathrm e}$ 换成约化质量 $\mu$，类氢体系的轨道、能级与波数为

    $$r_n=\frac{m_{\mathrm e}}{\mu}\frac{n^2}{Z}a_0,\qquad E_n=-\frac{\mu}{m_{\mathrm e}}\frac{Z^2}{n^2}Ry,\qquad \tilde\nu=\frac{\mu}{m_{\mathrm e}}Z^2R_\infty\left(\frac{1}{m^2}-\frac{1}{n^2}\right).$$

    同一元素两种同位素（核质量 $M_1<M_2$，相应里德伯常数 $R_1<R_2$）的同一谱线，其真空波长 $\lambda_1>\lambda_2$ 的相对差满足

    $$\frac{\lambda_1-\lambda_2}{\lambda_1}\simeq\frac{R_2-R_1}{R_1}\simeq m_{\mathrm e}\left(\frac{1}{M_1}-\frac{1}{M_2}\right).$$

??? note "推导"
    **要证**：类氢体系的能级与波数按 $\mu$ 标度，且同一谱线的同位素波长相对差满足上式。

    **已知**：（1）定理 2.2、2.3 的公式已含 $\mu$，且 $\mu/m_{\mathrm e}=M/(m_{\mathrm e}+M)=1/(1+m_{\mathrm e}/M)$；（2）同一跃迁的波数正比于 $R_A$，$\lambda=1/\tilde\nu$；（3）$m_{\mathrm e}/M\ll1$。

    **第一步（标度）**：定理 2.2 中 $r_n\propto n^2/(Z\mu)$、$E_n\propto \mu Z^2/n^2$；定理 2.3 中 $\tilde\nu\propto\mu Z^2(1/m^2-1/n^2)$。比较不同 $Z$、不同 $M$ 的体系只需替换 $\mu$ 与 $Z$。

    **第二步（波长比）**：同一跃迁 $1/\lambda\propto R_A$，故 $\lambda_1/\lambda_2=R_2/R_1$，从而 $(\lambda_1-\lambda_2)/\lambda_1=1-R_1/R_2=(R_2-R_1)/R_2\simeq(R_2-R_1)/R_1$。

    **第三步（展开 $R_A$）**：$R_A=R_\infty/(1+m_{\mathrm e}/M)\simeq R_\infty(1-m_{\mathrm e}/M)$，故 $(R_2-R_1)/R_1\simeq m_{\mathrm e}(1/M_1-1/M_2)$。

    **结论**：核质量越大，$R_A$ 越接近 $R_\infty$、谱线越偏向短波；氢与氘的 $\mathrm{H}_\alpha$ 真空波长差约 $0.179\ \mathrm{nm}$。 $\square$

## 4. 能级图、跃迁与连续谱

能级图把定态画成水平线，是分析光谱的主要工具；轨道图（半径 $r_n$ 的同心圆）直观但轨道概念并不严格。取无限远静止电子为能量零点，束缚态能量均为负；能级值 $E_n$、激发能 $E_n-E_1$ 与电离能 $|E_1|$ 必须区分。以下取核固定近似（$\mu\simeq m_{\mathrm e}$）写成整数形式。

!!! abstract "命题 4.1（轨道间隔、能级间隔与连续谱）"
    在核固定近似下，类氢原子的相邻轨道半径之差与相邻能级间隔为

    $$r_{n+1}-r_n=\frac{2n+1}{Z}a_0,\qquad \Delta E_{n+1,n}=Z^2Ry\left(\frac{1}{n^2}-\frac{1}{(n+1)^2}\right)=Z^2Ry\frac{2n+1}{n^2(n+1)^2}\simeq\frac{2Z^2Ry}{n^3}.$$

    能级向 $E=0$ 密集并在此处与连续谱衔接；基态电离能 $I=|E_1|=13.6Z^2\ \mathrm{eV}$。

??? note "推导"
    **要证**：在核固定近似下，$r_{n+1}-r_n=(2n+1)a_0/Z$，$\Delta E_{n+1,n}$ 具有上述形式且 $E=0$ 为连续谱阈值。

    **已知**：（1）定理 2.2 在核固定时的结果 $r_n=n^2a_0/Z$、$E_n=-Z^2Ry/n^2$；（2）$E_n$ 随 $n$ 增大递增趋于零；（3）能级间隔定义为 $\Delta E_{n+1,n}=E_{n+1}-E_n$。

    **第一步（半径差）**：$r_{n+1}-r_n=[(n+1)^2-n^2]a_0/Z=(2n+1)a_0/Z$。

    **第二步（能量差）**：$\Delta E_{n+1,n}=Z^2Ry[1/n^2-1/(n+1)^2]=Z^2Ry(2n+1)/[n^2(n+1)^2]$。

    **第三步（大 $n$ 极限）**：$n\gg1$ 时 $2n+1\simeq2n$、$n^2(n+1)^2\simeq n^4$，故 $\Delta E\simeq2Z^2Ry/n^3$；同时 $E_n\to0^-$，$E>0$ 的态不受束缚，构成连续谱。

    **结论**：能级随 $n$ 增大而变密，极限 $E=0$ 处衔接连续谱；基态 $E_1=-Z^2Ry$，故 $I=Z^2Ry=13.6Z^2\ \mathrm{eV}$。 $\square$

氢原子（$Z=1$）的低能级如下（核固定近似，$E_n=-13.6\ \mathrm{eV}/n^2$）：

| $n$ | 1 | 2 | 3 | 4 | 5 | $\infty$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| $E_n/\mathrm{eV}$ | $-13.6$ | $-3.40$ | $-1.51$ | $-0.850$ | $-0.544$ | 0 |

第一激发能 $E_2-E_1=10.2\ \mathrm{eV}$，基态电离能 $|E_1|=13.6\ \mathrm{eV}$。发射光谱来自激发态向低能级的跃迁并因级联出现多个线系；吸收光谱通常从基态出发，冷氢原子只见赖曼系。连续区（$E>0$）的电子复合到束缚态 $n$ 时发出能量 $E+|E_n|$ 的连续谱；反之，$h\nu>|E_n|$ 时发生光电离。

电偶极跃迁的选择定则为 $\Delta l=\pm1$、$\Delta m_l=0,\pm1$，其中 $l$ 为轨道角动量量子数、$m_l$ 为轨道磁量子数；更高阶多极与自旋规则见[原子物理](../quantum/atomic-physics.md)。玻尔模型只给出能级位置，不能解释 $l$ 简并的解除与碱金属双线，也不能给出谱线强度与选择定则；这些需要原子实、电子自旋与量子力学的跃迁理论（见[电子自旋与原子能级的精细结构](fine-structure.md)与[原子物理](../quantum/atomic-physics.md)）。

## 5. 碱金属原子：穿透、屏蔽与量子亏损

碱金属原子有一个 $ns$ 价电子，其余壳层全满。价电子可近似看成在原子实的球对称势中运动的单电子，但能级同时依赖 $n$ 与 $l$；以下忽略核质量修正（$m_{\mathrm e}/M\sim10^{-5}$），记 $R=R_\infty$。

!!! abstract "定义 5.1（原子实与量子亏损）"
    碱金属的内层满壳层与原子核合称原子实，其总轨道角动量、总自旋均为零，对价电子只提供球对称的有效势；价电子出现在核附近、部分穿过内层电子壳层的现象称为穿透。把价电子能级写作

    $$E_{nl}=-\frac{hcR}{(n-\Delta_{nl})^2},$$

    其中 $\Delta_{nl}$ 称为量子亏损，$n^*=n-\Delta_{nl}$ 称为有效主量子数。

!!! abstract "定理 5.2（穿透效应与量子亏损）"
    若价电子感受到平均有效核电荷 $Z^*_{nl}>1$（忽略核质量修正），则

    $$E_{nl}=-\frac{m_{\mathrm e}c^2\alpha^2}{2}\frac{Z_{nl}^{*2}}{n^2}=-\frac{hcR}{(n-\Delta_{nl})^2},\qquad \Delta_{nl}=n\left(1-\frac{1}{Z_{nl}^*}\right)>0.$$

    电子出现在核附近的概率随 $l$ 增大而减小，故 $Z^*_{ns}>Z^*_{np}>Z^*_{nd}>\cdots$，对应 $\Delta_{ns}>\Delta_{np}>\Delta_{nd}>\cdots$。

??? note "推导"
    **要证**：在有效核电荷 $Z^*_{nl}>1$ 下，能级可写为量子亏损形式且 $\Delta_{nl}>0$。

    **已知**：（1）近核概率越大，有效核电荷越大，$Z^*_{ns}>Z^*_{np}>Z^*_{nd}>\cdots>1$；（2）类氢能级 $E_{nl}=-\tfrac12m_{\mathrm e}c^2\alpha^2Z_{nl}^{*2}/n^2$ 且 $hcR=\tfrac12m_{\mathrm e}c^2\alpha^2$。

    **第一步（确定标度）**：由（1）把价电子在原子实中的平均作用写成有效核电荷 $Z^*_{nl}>1$ 的库仑场，其能级按（2）标度为 $Z_{nl}^{*2}/n^2$。

    **第二步（改写能级）**：令 $n^*=n/Z^*_{nl}$，则（2）化为 $E_{nl}=-\tfrac12m_{\mathrm e}c^2\alpha^2/n^{*2}=-hcR/n^{*2}$。

    **第三步（引入亏损）**：由（1）知 $Z^*_{nl}>1$，故 $n^*<n$；令 $\Delta_{nl}=n-n^*=n(1-1/Z^*_{nl})$，代入第二步即得 $E_{nl}=-hcR/(n-\Delta_{nl})^2$。

    **结论**：$l$ 越小，$Z^*$ 越大、$n^*$ 越小、$\Delta_{nl}$ 越大，能级下移越显著；同一 $n$ 的 $l$ 简并因此解除。 $\square$

钠原子基态 $\Delta_{3s}=1.373$，$n^*=1.627$，$3s$ 结合能为 $5.14\ \mathrm{eV}$，远大于氢 $n=3$ 的 $1.51\ \mathrm{eV}$。下表显示 $\Delta_{nl}$（无量纲）主要由 $l$ 决定（随 $n$ 变化很弱），故常记作 $\Delta_l$：

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\Delta_{ns}$ | 1.373 | 1.358 | 1.354 | 1.352 | 1.351 | 1.351 |
| $\Delta_{np}$ | 0.883 | 0.867 | 0.862 | 0.860 | 0.859 | 0.858 |
| $\Delta_{nd}$ | 0.0110 | 0.0134 | 0.0145 | 0.0156 | 0.0161 | 0.0155 |
| $\Delta_{nf}$ | — | 0.0019 | 0.0026 | 0.0029 | 0.0036 | 0.0043 |

以 $3s$、$3p$、$3d$ 为低能级（上态主量子数为 $n$），主线系为 $np\to3s$（$n\ge3$）、锐线系为 $ns\to3p$（$n\ge4$）、漫线系为 $nd\to3p$（$n\ge3$）、基线系为 $nf\to3d$（$n\ge4$），波数由 $E_{nl}$ 公式作差得到。除 $s$ 能级外，$l\ge1$ 的能级在电子自旋与轨道运动耦合下分裂为总角动量量子数 $j=l\pm1/2$ 的两层；因此主线系、锐线系呈双线，漫线系、基线系呈三线，Na 黄色双线 $589.0/589.6\ \mathrm{nm}$ 即主线系第一条。定量公式见[电子自旋与原子能级的精细结构](fine-structure.md)与[原子物理](../quantum/atomic-physics.md)。

## 6. 特殊单电子体系

主量子数 $n\gg1$ 的高激发态称为里德伯态；把电子或核换成带不同质量的粒子，则得到奇特原子与粒子素。这些体系仍用同一量子化条件，只需把质量换成约化质量、核电荷换成 $Z$。

!!! abstract "命题 6.1（里德伯态的标度关系）"
    对主量子数 $n\gg1$ 的里德伯态，在核固定近似下，轨道半径 $r_n\propto n^2$、束缚能 $I_n=|E_n|\propto n^{-2}$、相邻能级间隔 $\Delta E\propto n^{-3}$；$n$ 越大，能级越密。

??? note "推导"
    **要证**：对 $n\gg1$ 的里德伯态，$r_n\propto n^2$、$I_n\propto n^{-2}$、$\Delta E\propto n^{-3}$。

    **已知**：（1）定理 2.2 在核固定时的 $r_n=n^2a_0/Z$、$E_n=-Z^2Ry/n^2$；（2）命题 4.1 的 $\Delta E\simeq2Z^2Ry/n^3$；（3）$n\gg1$。

    **第一步（半径）**：$r_n=(a_0/Z)n^2\propto n^2$。

    **第二步（束缚能）**：$I_n=|E_n|=(Z^2Ry)/n^2\propto n^{-2}$。

    **第三步（间隔）**：由（2）$\Delta E\simeq2Z^2Ry/n^3\propto n^{-3}$；$n\to\infty$ 时 $I_n\to0$、$\Delta E\to0$，能级趋于连续谱。

    **结论**：高 $n$ 态的轨道与相邻能级间距按 $n$ 的幂次发散或收缩，能级越来越密。 $\square$

取 $Z=1,n=100$：$r\approx0.53\ \mu\mathrm m$，$I\approx1.36\ \mathrm{meV}$，$\Delta E\approx27\ \mu\mathrm{eV}$；室温 $k_BT\approx25\ \mathrm{meV}$（$k_B$ 为玻尔兹曼常量）远大于 $I$，热碰撞即可使其电离，故里德伯原子需在高真空中研究。

把电子换成质量 $m$、带负电的 $\mu^-$、$\pi^-$、$K^-$ 或反质子 $\bar p$，就得到奇特原子：仍用类氢公式，但以约化质量 $\mu=mM/(m+M)$（$M$ 为核质量）取代 $m_{\mathrm e}$，即 $E_n=-(\mu/m_{\mathrm e})Z^2Ry/n^2$、$r_n=(m_{\mathrm e}/\mu)(n^2/Z)a_0$。氢 $\mu$ 原子（约化质量 $\mu\approx186m_{\mathrm e}$）的基态电离能为 $2.53\ \mathrm{keV}$、半径为 $2.84\times10^{-13}\ \mathrm m$；对 $Z=50$ 的重核半径缩至 $5\times10^{-15}\ \mathrm m$ 量级，接近核半径，可用作探测核电荷分布与核磁矩的探针。

若把原子核换成带正电的 $\mu^+$、$\pi^+$ 或正电子，则得到粒子素：$\mu^+e^-$ 为 $\mu$ 子素（约化质量约 $0.995m_{\mathrm e}$，寿命约 $2.2\ \mu\mathrm s$），$\pi^+e^-$ 为 $\pi$ 介子素；$e^+e^-$ 为电子偶素，约化质量 $\mu=m_{\mathrm e}/2$，故基态结合能 $6.8\ \mathrm{eV}$、玻尔半径 $2a_0=0.106\ \mathrm{nm}$。

## 例题

!!! example "例 7.1（氢光谱线的波长与波段）"
    取 $R_{\mathrm H}=1.0967758\times10^7\ \mathrm{m^{-1}}$，求氢原子赖曼系第一条、巴耳末系第一条以及布喇开系系限的真空波长，并指出各属哪个波段。

??? note "解答"
    赖曼系第一条为 $2\to1$：$1/\lambda=R_{\mathrm H}(1-1/4)=0.75R_{\mathrm H}$，得 $\lambda=121.6\ \mathrm{nm}$，属紫外区。

    巴耳末系第一条为 $3\to2$：$1/\lambda=R_{\mathrm H}(1/4-1/9)=5R_{\mathrm H}/36$，得 $\lambda=656.5\ \mathrm{nm}$，属可见光区，即 $\mathrm{H}_\alpha$。

    布喇开系系限：$\lambda_\infty=16/R_{\mathrm H}=1459\ \mathrm{nm}$，属红外区。

!!! example "例 7.2（氦离子的里德伯常数与皮克林线）"
    取 $R_\infty=1.0973732\times10^7\ \mathrm{m^{-1}}$ 与 $m_{\mathrm e}/m_{\mathrm p}=1/1836$，求 $\mathrm{He}^+$ 的里德伯常数及其 $6\to4$ 跃迁的真空波长，并解释该线与氢 $3\to2$ 线为何如此接近。

??? note "解答"
    $\mathrm{He}^+$ 的核质量为 $M\approx4m_{\mathrm p}$，故 $R_{\mathrm{He}^+}=R_\infty/[1+m_{\mathrm e}/(4m_{\mathrm p})]\approx1.0972238\times10^7\ \mathrm{m^{-1}}$。

    对 $Z=2$ 的 $6\to4$ 跃迁，$1/\lambda=4R_{\mathrm{He}^+}(1/16-1/36)=(5/36)R_{\mathrm{He}^+}$，得 $\lambda\approx656.2\ \mathrm{nm}$，与 $\mathrm{H}_\alpha$ 的 $656.5\ \mathrm{nm}$ 仅差约 $0.3\ \mathrm{nm}$。

    两跃迁的系数均为 $5/36$，差别只剩 $R_{\mathrm{He}^+}$ 与 $R_{\mathrm H}$ 的微小不同，故两线几乎重合。

!!! example "例 7.3（用量子亏损估算钠黄线）"
    钠原子 $3s$ 与 $3p$ 的量子亏损分别为 $\Delta_s=1.373$、$\Delta_p=0.883$。取 $R_\infty=1.0973732\times10^7\ \mathrm{m^{-1}}$，估算 $3p\to3s$ 的真空波长，并与观测的 $589.0\ \mathrm{nm}$、$589.6\ \mathrm{nm}$ 双线比较。

??? note "解答"
    $1/\lambda=R_\infty[(3-1.373)^{-2}-(3-0.883)^{-2}]=R_\infty(0.3778-0.2231)=1.697\times10^6\ \mathrm{m^{-1}}$，故 $\lambda\approx589.3\ \mathrm{nm}$，与观测双线的平均值一致。

## 习题

1. 氢原子 $n=6\to5$ 的谱线属于哪个线系？求其真空波长与该线系的系限波长。
2. 某类氢离子的赖曼系第一条线真空波长为 $30.4\ \mathrm{nm}$。求核电荷数 $Z$、该离子种类及其基态电离能。
3. 钠原子锐线系第一条为 $4s\to3p$。取 $\Delta_s(n=4)=1.358$、$\Delta_p(n=3)=0.883$，求其真空波长。

??? note "习题答案"
    **1.** 属普丰德系；$1/\lambda=R_{\mathrm H}(1/25-1/36)=11R_{\mathrm H}/900$，得 $\lambda\approx7459.9\ \mathrm{nm}$；系限 $\lambda_\infty=25/R_{\mathrm H}\approx2279.4\ \mathrm{nm}$。

    **2.** $1/\lambda=Z^2R_\infty(1-1/4)$，故 $Z^2=(30.4\ \mathrm{nm})^{-1}/(0.75R_\infty)\approx4.00$，得 $Z=2$，即 $\mathrm{He}^+$；基态电离能 $=13.6\times4\ \mathrm{eV}=54.4\ \mathrm{eV}$。

    **3.** $1/\lambda=R_\infty[(3-0.883)^{-2}-(4-1.358)^{-2}]=R_\infty(0.2231-0.1433)=0.0799R_\infty$，得 $\lambda\approx1141\ \mathrm{nm}$，属红外区。

## 相关页面

- 先修：[原子模型的发展](atomic-models.md)（玻尔假设与卢瑟福散射）。
- 后续：[电子自旋与原子能级的精细结构](fine-structure.md)（双线与精细结构）。
- 相关：[原子物理](../quantum/atomic-physics.md)（选择定则与原子光谱）。
- 相关：[定态微扰与散射](../qm/perturbation-scattering.md)（微扰方法）。
- 本区：[Zeeman 效应与 Stark 效应](zeeman-stark.md)（外场中的能级分裂）。
