# 量子论的起源：黑体辐射、光电效应与原子模型

19 世纪末至 20 世纪初，经典物理在解释黑体辐射、光电效应、康普顿散射和原子光谱时相继失效。本页按历史顺序给出这些实验事实与经典理论的矛盾，以及普朗克能量子、爱因斯坦光子、卢瑟福核式模型和玻尔模型如何把量子概念引入物理学，为后续波粒二象性与薛定谔方程作准备。

!!! tip "前置与后续"
    前置：[光的特性：几何光学、干涉、衍射与偏振](light.md) 中的电磁波与光强概念。
    后续：[波粒二象性与不确定关系](wave-particle.md) 使用本页的光子能量–动量关系与玻尔模型，[薛定谔方程与一维定态问题](schrodinger.md) 使用本页的普朗克–爱因斯坦关系。

## 1. 黑体辐射与能量子假设

任何物体都在发射和吸收电磁波。黑体辐射的波长分布只由温度决定，经典理论却在解释这一分布时遇到尖锐困难。

!!! abstract "定义 1.1（热辐射与黑体）"
    物体因热运动发射电磁波称**热辐射**（thermal radiation）。温度为 $T$、波长为 $\lambda$ 时，单位面积、单位时间、单位波长间隔内的辐射能 $r(\lambda,T)$ 称**单色辐射本领**，总辐射本领 $R(T)=\int_0^\infty r(\lambda,T)\,d\lambda$。

    物体吸收部分与入射部分之比为单色吸收本领 $a(\lambda,T)$。对任意两个物体，热平衡时 $r_1/a_1=r_2/a_2$；该比值只由 $\lambda,T$ 决定，记作 $r_0(\lambda,T)$，即**基尔霍夫定律**（Kirchhoff law）。$a(\lambda,T)=1$ 的物体称**黑体**（black body），其辐射本领为 $r_0(\lambda,T)$；带小孔的空腔可近似黑体，因为进入小孔的光经多次反射几乎全部被吸收。

!!! abstract "黑体辐射的经验规律"
    实验测得黑体的总辐射本领 $R$ 与单色辐射本领的峰值波长 $\lambda_m$ 分别满足

    $$R=\sigma T^4,\qquad \sigma=5.670\times10^{-8}\,\mathrm{W\,m^{-2}K^{-4}},$$

    $$\lambda_mT=b,\qquad b=2.898\times10^{-3}\,\mathrm{m\cdot K},$$

    即**斯特藩–玻尔兹曼定律**与**维恩位移定律**，其中 $\sigma$ 为斯特藩–玻尔兹曼常数，$b$ 为维恩位移常数。
    温度越高，辐射最强的波长越短。

维恩（Wien）由热力学得到的经验公式 $r_0=c_1\lambda^{-5}e^{-c_2/(\lambda T)}$（$c_1,c_2$ 为常数）只在短波段与实验符合；瑞利与金斯（Rayleigh–Jeans）由电磁理论和能量均分定理得到 $r_0=2\pi ck_BT/\lambda^4$，其中 $c$ 为真空光速、$k_B=1.380649\times10^{-23}\,\mathrm{J\,K^{-1}}$ 为玻尔兹曼常数。后者只在长波段符合，短波段发散，称为**紫外灾难**（ultraviolet catastrophe）。

!!! abstract "定义 1.2（普朗克能量子假设）"
    1900 年普朗克（Planck）假定：黑体空腔壁上的振子能量不能连续变化，只能取 $h\nu$ 的整数倍，其中 $\nu$ 为振动频率，$h=6.62607015\times10^{-34}\,\mathrm{J\,s}$ 为普朗克常数：

    $$E=nh\nu,\qquad n=0,1,2,\cdots,$$

    $n$ 称**量子数**（quantum number）。

!!! abstract "普朗克黑体辐射公式"
    由定义 1.2 与统计力学得到与实验符合的黑体辐射公式

    $$r_0(\lambda,T)=\frac{2\pi hc^2}{\lambda^5}\frac{1}{e^{hc/(\lambda k_BT)}-1}.$$

    能量量子化使高频振子被指数因子压低，从而消除紫外灾难：该公式在长波段回到瑞利–金斯公式，在短波段回到维恩公式。这一假设是量子论的起点。

## 2. 光电效应与光子

光照射金属时，电子吸收光能逸出表面，称为**光电效应**（photoelectric effect）。实验规律与经典电磁理论直接冲突。

实验事实：对固定频率的单色光，饱和光电流与光强成正比；存在红限频率 $\nu_0$，低于它不产生光电流；反向遏止电压 $V_0$ 随入射光频率 $\nu$ 线性升高，且 $eV_0=\frac12m_ev_m^2$，其中 $e$ 为基本电荷，$m_e$ 为电子质量，$v_m$ 为光电子最大逸出速率；光照后逸出几乎立即发生，弛豫时间小于 $10^{-9}\,\mathrm{s}$。
按经典电磁理论，光强越大电子应获得越多能量，任何频率只要光强足够大都能打出电子；电子积累能量也需远长于 $10^{-9}\,\mathrm{s}$ 的时间。

!!! abstract "定义 2.1（光子假设）"
    1905 年爱因斯坦（Einstein）提出：光在发射、传播与吸收时能量集中在**光子**（photon）上，每个光子能量为 $E=h\nu$，只能整个被吸收或发射；对单色光，光强正比于光子流密度。

!!! abstract "定理 2.1（爱因斯坦光电方程）"
    在电子一次吸收一个光子、逸出过程无碰撞能量损失的近似下，设 $A$ 为电子逸出金属所需的**逸出功**（work function），则

    $$h\nu=\frac12m_ev_m^2+A=eV_0+A.$$

    由此红限频率 $\nu_0=A/h$，$V_0$ 对 $\nu$ 的斜率 $K=h/e$ 与金属种类无关。

??? note "推导"
    **目标**：由定义 2.1 的光子能量与能量守恒导出 $h\nu=\frac12m_ev_m^2+A=eV_0+A$，并得 $\nu_0=A/h$、$K=h/e$。

    **已知**：电子一次吸收一个光子；反向遏止电压满足 $eV_0=\frac12m_ev_m^2$。

    电子吸收光子后先付出逸出功 $A$，剩余全部为最大初动能，故 $h\nu=\frac12m_ev_m^2+A$。令 $\frac12m_ev_m^2=0$ 得 $\nu_0=A/h$；把 $eV_0=h\nu-A$ 除以 $e$ 得 $V_0=(h/e)\nu-A/e$，斜率 $K=h/e$ 与材料无关。

    **结论**：$h\nu=eV_0+A$，红限 $\nu_0=A/h$，斜率 $K=h/e$。 $\square$

对固定频率的光，光强增大只增加单位时间的光子数，不改变单个光子能量，因此只增大饱和光电流而不改变遏止电压；单光子吸收使弛豫时间极短。

对无质量光子，相对论能量–动量关系为 $E=pc$，故 $p=h\nu/c=h/\lambda$，方向沿传播方向。
记 $\omega=2\pi\nu$ 为角频率、$\boldsymbol k$ 为波矢量（$k=|\boldsymbol k|=2\pi/\lambda$）、$\hbar=h/(2\pi)$，则**普朗克–爱因斯坦关系**为

$$\begin{cases}E=\hbar\omega=h\nu,\\ \boldsymbol p=\hbar\boldsymbol k.\end{cases}$$

左端是粒子性量，右端是波动性量；同一光子既能产生干涉、衍射，又显示粒子性，即**波粒二象性**（wave–particle duality）。

## 3. 康普顿散射

经典电磁理论认为，电子在入射电磁场中受迫振动并发出同频率的散射光，散射不改变波长。康普顿（Compton）用波长 $\lambda_0=0.071\,\mathrm{nm}$ 的 X 射线照射石墨，发现散射光波长随散射角 $\theta$（散射方向与入射方向的夹角）增大而增大。

!!! abstract "定理 3.1（康普顿散射公式）"
    设波长为 $\lambda_0$ 的光子与静止自由电子（质量 $m_e$）碰撞，散射角为 $\theta$，则散射光波长 $\lambda$ 满足

    $$\Delta\lambda=\lambda-\lambda_0=2\lambda_c\sin^2\frac\theta2,\qquad \lambda_c=\frac{h}{m_ec}\approx2.43\times10^{-12}\,\mathrm{m}=0.0243\,\mathrm{Å},$$

    其中 $\lambda_c$ 为**康普顿波长**（Compton wavelength）。

??? note "证明"
    **要证**：由能量、动量守恒消去电子动量 $q$，得 $\frac1p-\frac1{p_0}=\frac{2}{m_e}\sin^2\frac\theta2$，即 $\Delta\lambda=2\lambda_c\sin^2\frac\theta2$。

    **已知**：取自然单位 $c=1$、$\hbar=1$（此时 $h=2\pi$）。碰撞前光子动量大小与能量均为 $p_0$，电子静止且能量为 $m_e$；碰撞后光子动量大小与能量均为 $p$，电子动量大小为 $q$、能量为 $\sqrt{q^2+m_e^2}$。

    动量守恒 $\boldsymbol p_0=\boldsymbol p+\boldsymbol q$，平方得 $p_0^2+p^2-2p_0p\cos\theta=q^2$。能量守恒 $p_0+m_e=p+\sqrt{q^2+m_e^2}$，移项平方得 $(p_0+m_e-p)^2-m_e^2=q^2$。两式相减消去 $q^2$：

    $$2m_e(p_0-p)=2p_0p(1-\cos\theta)=4p_0p\sin^2\frac\theta2,$$

    即 $\frac1p-\frac1{p_0}=\frac{2}{m_e}\sin^2\frac\theta2$。自然单位中 $p=2\pi/\lambda$；恢复 SI 单位后 $p=h/\lambda$，注意 $h/(m_ec)=\lambda_c$，得 $\Delta\lambda=2\lambda_c\sin^2\frac\theta2$。

    **结论**：$\Delta\lambda=\lambda-\lambda_0=2\lambda_c\sin^2\frac\theta2$，波长改变量只由散射角决定。 $\square$

波长改变量只由散射角决定、与入射波长无关，这是康普顿散射区别于经典散射的特征；它也表明散射是光子与电子的弹性碰撞，是光子概念的有力证据。
对可见光（$\lambda_0\approx500\,\mathrm{nm}$）有 $\lambda_c/\lambda_0\sim10^{-5}$，波长改变量无法测量，因此康普顿效应通常用 X 射线观察。

## 4. 原子模型与 α 粒子散射

1897 年汤姆逊（Thomson）测定了电子的荷质比，随后确认所有原子都含电子而呈电中性，故必存在带正电且贡献几乎全部原子质量的部分。当时主要有两种原子模型：

!!! abstract "定义 4.1（汤姆逊模型与卢瑟福核式模型）"
    **汤姆逊模型**（Thomson model，1903）：正电荷均匀分布在半径约 $1\,\mathrm{Å}=10^{-10}\,\mathrm{m}$ 的球内，电子镶嵌其中。

    **卢瑟福核式模型**（Rutherford model，1911）：正电荷集中在原子中心极小的区域，称为**原子核**（nucleus），电子分布在核外。

卢瑟福（Rutherford）用 $\alpha$ 粒子（$\mathrm{He}^{2+}$，电荷 $2e$）轰击金箔：大部分 $\alpha$ 粒子散射角很小，但有约 $1/8000$ 的粒子散射角大于 $90^\circ$；按汤姆逊模型估算，这一概率应小于 $10^{-2000}$。
差别来自正电荷的分布：汤姆逊模型中均匀带电球内 $F\propto r$，球外才按 $1/r^2$ 衰减；核式模型中正电荷集中于一点，设靶核原子序数为 $Z$、真空介电常数为 $\varepsilon_0$，则 $\alpha$ 粒子在距核 $r$ 处受库仑力

$$F=\frac{2Ze^2}{4\pi\varepsilon_0r^2}.$$

$r$ 很小时 $F$ 极大，足以造成大角度散射；卢瑟福的散射计算与实验符合，核式模型由此确立。

## 5. 原子光谱与玻尔模型

气体放电产生的光谱是分立的线状谱。记**里德伯常数**（Rydberg constant）$R_H=1.0967758\times10^{7}\,\mathrm{m^{-1}}$，氢原子可见光系的波数满足

$$\frac1\lambda=R_H\left(\frac1{2^2}-\frac1{n^2}\right),\qquad n=3,4,5,\cdots.$$

更一般地，记主量子数（principal quantum number）为 $m,n$（$n>m\ge1$），定义**谱项**（term）$T_n=R_H/n^2$，则各线系可写成 $\frac1\lambda=T_m-T_n$；同一元素的吸收谱与发射谱位置重合，太阳光谱暗线可用来分析恒星成分。
经典理论无法解释线状谱与原子稳定性：沿圆轨道运动的电子有加速度，会连续辐射而坠入核内；轨道半径可取任意值，也无法解释原子为何有确定大小。

!!! abstract "定义 5.1（玻尔的三条假设）"
    1913 年玻尔（Bohr）提出：

    1. **定态假设**：原子只能处于一系列能量确定的稳定状态，称为**定态**（stationary state）；
    2. **频率规则**：原子从能量 $E_i$ 的初态跃迁到能量 $E_f$ 的末态时吸收或发射光子，$|E_f-E_i|=h\nu$；
    3. **角动量量子化**：电子绕核作圆周运动时角动量只能取 $\hbar$ 的整数倍，$m_evr=n\hbar$，$n=1,2,3,\cdots$（$v$ 为速率，$r$ 为轨道半径，$n$ 为主量子数）。

    能量最低的定态称为**基态**（ground state），其余称为**激发态**（excited state）。

!!! abstract "定理 5.1（氢原子能级与光谱）"
    对核电荷为 $Ze$、核外只有一个电子的类氢离子（$Z=1$ 为氢原子），取电子在无穷远处静止为能量零点；记**玻尔半径**（Bohr radius）$a_0=\frac{4\pi\varepsilon_0\hbar^2}{m_ee^2}=0.529\,\mathrm{Å}$、**精细结构常数**（fine-structure constant）$\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac1{137}$，由定义 5.1 得

    $$r_n=\frac{n^2}{Z}a_0,\qquad v_n=\frac{Z\alpha c}{n},\qquad E_n=-\frac12\alpha^2m_ec^2\frac{Z^2}{n^2}.$$

    $Z=1$ 时 $E_n\approx-13.6\,\mathrm{eV}/n^2$；记 $R_\infty=\frac{m_e\alpha^2c}{2h}$，则跃迁 $n\to m$（$n>m\ge1$）的谱线满足

    $$\frac1\lambda=Z^2R_\infty\left(\frac1{m^2}-\frac1{n^2}\right).$$

    其中 $m,n$ 为主量子数，$R_\infty$ 为假设原子核静止时的里德伯常数。

??? note "推导"
    **目标**：由库仑力提供向心力 $\frac{m_ev^2}{r}=\frac{Ze^2}{4\pi\varepsilon_0r^2}$ 与 $m_evr=n\hbar$ 解出 $r_n$、$v_n$、$E_n$，并由 $h\nu=E_n-E_m$ 写出波数公式。

    库仑力提供向心力：$\frac{m_ev^2}{r}=\frac{Ze^2}{4\pi\varepsilon_0r^2}$；与 $m_evr=n\hbar$ 联立，消去 $v$ 得

    $$r=\frac{4\pi\varepsilon_0\hbar^2}{m_ee^2}\frac{n^2}{Z}=\frac{n^2}{Z}a_0,\qquad v=\frac{Ze^2}{4\pi\varepsilon_0\hbar n}=\frac{Z\alpha c}{n}.$$

    再由 $E=\frac12m_ev^2-\frac{Ze^2}{4\pi\varepsilon_0r}$ 得

    $$E_n=-\frac{m_eZ^2e^4}{8\varepsilon_0^2h^2n^2}=-\frac12\alpha^2m_ec^2\frac{Z^2}{n^2}.$$

    对跃迁 $n\to m$（$n>m$），$h\nu=E_n-E_m=\frac12\alpha^2m_ec^2Z^2\left(\frac1{m^2}-\frac1{n^2}\right)$；除以 $hc$ 即得波数公式，其中 $R_\infty=\frac{m_e\alpha^2c}{2h}$。

    **结论**：$r_n=\frac{n^2}{Z}a_0$，$v_n=\frac{Z\alpha c}{n}$，$E_n=-\frac12\alpha^2m_ec^2\frac{Z^2}{n^2}$，且 $\frac1\lambda=Z^2R_\infty\left(\frac1{m^2}-\frac1{n^2}\right)$。 $\square$

理论值 $R_\infty=1.0973731\times10^7\,\mathrm{m^{-1}}$ 与氢光谱的实验值 $R_H=1.0967758\times10^7\,\mathrm{m^{-1}}$ 接近；差别来自原子核并非固定不动：用约化质量（reduced mass）$\mu=m_em_p/(m_e+m_p)$（$m_p$ 为质子质量）代替 $m_e$ 得 $R_H=\mu\alpha^2c/(2h)$，与实验符合，不同同位素的质量不同因而谱线有微小同位素位移。

1914 年弗兰克–赫兹实验用电子与汞蒸气碰撞，测得阳极电流每隔 $4.9\,\mathrm{V}$ 出现一个峰，正是汞原子第一激发态与基态的能量差，用非光谱方法证实了原子能级的分立。
玻尔理论成功解释了氢原子与类氢离子光谱，但无法处理多电子原子、不能说明谱线强度，且把经典轨道与量子化条件拼合，逻辑上并不自洽；这些困难需要波动力学解决。

## 例题

!!! example "例 6.1（维恩位移定律估算太阳表面温度）"
    测得太阳辐射最强的波长为 $4.65\times10^{-7}\,\mathrm{m}$，估算太阳表面温度。

??? note "解答"
    **解**：由维恩位移定律 $\lambda_mT=b$（$b=2.898\times10^{-3}\,\mathrm{m\cdot K}$），

    $$T=\frac{b}{\lambda_m}=\frac{2.898\times10^{-3}}{4.65\times10^{-7}}\approx6.2\times10^3\,\mathrm{K}.$$

    量纲检查：$\mathrm{m\cdot K}/\mathrm{m}=\mathrm{K}$；太阳表面温度约为 $6200\,\mathrm{K}$。

!!! example "例 6.2（光电效应的概念判断与遏止电压计算）"
    某金属的红限频率 $\nu_0=5.44\times10^{14}\,\mathrm{Hz}$。用频率为 $\nu=2\nu_0$、光强为 $I$ 的光照射金属。判断：（1）保持 $\nu$ 不变而把光强增大到 $2I$，饱和光电流和反向遏止电压如何变化？（2）保持光强 $I$ 不变而把频率增大到 $4\nu_0$，饱和光电流和反向遏止电压如何变化？（3）求频率为 $2\nu_0$ 时的遏止电压。

??? note "解答"
    **解**：由定理 2.1，$eV_0=h\nu-A$，且 $A=h\nu_0$。

    （1）对单色光，光子流密度为 $I/(h\nu)$，与光强成正比；频率不变而光强加倍时光子数加倍，饱和光电流加倍；遏止电压只由 $h\nu-A$ 决定，保持不变。

    （2）频率加倍而光强不变时，单个光子能量加倍、光子数减半，饱和光电流减半；遏止电压由 $h\nu_0/e$ 增至 $3h\nu_0/e$。

    （3）$V_0=\frac{h\nu-A}{e}=\frac{h\nu_0}{e}=\frac{6.626\times10^{-34}\times5.44\times10^{14}}{1.602\times10^{-19}}\approx2.25\,\mathrm{V}$。量纲 $\mathrm{J/C}=\mathrm{V}$，结果合理。

## 习题

1. 铝的逸出功为 $4.2\,\mathrm{eV}$，用波长 $200\,\mathrm{nm}$ 的光照射，求红限波长、光电子最大初动能与反向遏止电压；若改用 $300\,\mathrm{nm}$ 的光，能否产生光电子？
2. 求 $\mathrm{B}^{4+}$ 离子从 $n=2$ 跃迁到基态所辐射光子的能量与波长，并指出它属于哪一波段。

??? note "习题答案"
    **1.** 红限波长 $\frac{hc}{A}=\frac{1240\,\mathrm{eV\cdot nm}}{4.2\,\mathrm{eV}}\approx295\,\mathrm{nm}$。$200\,\mathrm{nm}$ 光子能量为 $\frac{1240}{200}\,\mathrm{eV}=6.2\,\mathrm{eV}$，最大初动能 $6.2-4.2=2.0\,\mathrm{eV}$，反向遏止电压 $V_0=2.0\,\mathrm{V}$。$300\,\mathrm{nm}>295\,\mathrm{nm}$（光子能量 $4.13\,\mathrm{eV}<4.2\,\mathrm{eV}$），不能产生光电子。

    **2.** $\mathrm{B}^{4+}$ 的 $Z=5$，由定理 5.1，$E=13.6\,\mathrm{eV}\times5^2\left(1-\frac1{2^2}\right)=255\,\mathrm{eV}$，$\lambda=\frac{hc}{E}=\frac{1240\,\mathrm{eV\cdot nm}}{255\,\mathrm{eV}}\approx4.86\,\mathrm{nm}$，属软 X 射线波段。

## 相关页面

- 本区目录：[量子物理](index.md)：本区各页的阅读顺序与分工。
- 前置：[光的特性：几何光学、干涉、衍射与偏振](light.md)：本页使用的电磁波与光强概念。
- 后续：[氢原子与角动量](hydrogen.md)：玻尔模型的量子力学处理。
- 延伸/对照：[交换对称性与多电子原子](many-electron.md)：从单电子原子推广到多电子体系。