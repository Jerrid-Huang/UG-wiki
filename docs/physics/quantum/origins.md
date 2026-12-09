# 量子论的起源：黑体辐射、光电效应与原子模型

19 世纪末，经典物理在解释黑体辐射、光电效应、康普顿散射与原子光谱时接连失效。本页按历史顺序梳理这四个实验事实，以及普朗克能量子、爱因斯坦光子、卢瑟福核式模型与玻尔模型如何一步步把“量子”引入物理学，为下一章的物质波与薛定谔方程做准备。

!!! tip "前置与后续"
    前置：[光的特性：几何光学、干涉、衍射与偏振](light.md) 中的电磁波与光强概念。后续：[波粒二象性与不确定关系](wave-particle.md)、[薛定谔方程与一维定态问题](schrodinger.md)、[氢原子与角动量](hydrogen.md)。

## 1. 黑体辐射与普朗克假设

### 1.1 热辐射与基尔霍夫定律

任何物体都在发射各种波长的电磁波，原因是其中的分子或原子由带电粒子组成，热运动时产生电磁辐射，这种现象称为**热辐射**（thermal radiation）。设在温度 $T$ 下，单位面积、单位时间、单位波长范围内辐射的能量为 $r(\lambda,T)$，称为**单色辐射本领**；单位面积辐射的总功率 $R(T)=\int_0^\infty r(\lambda,T)\,d\lambda$ 称为**总辐射本领**。

物体同时吸收外界辐射的能量，吸收部分与入射部分之比称为**单色吸收本领** $\alpha(\lambda,T)$。考虑两个温度相同的物体通过只传导某一波长的波导交换能量，达到热平衡时必有 $r_1/\alpha_1=r_2/\alpha_2$，这比值是与物体性质无关的普适函数 $r_0(\lambda,T)$，即**基尔霍夫定律**（Kirchhoff law）。吸收本领恒为 $1$ 的物体称为**黑体**（black body），其单色辐射本领就是普适函数 $r_0(\lambda,T)$。自然界没有理想黑体，但在空腔上开一个小孔即可很好地近似：进入小孔的光要经过多次反射才能逃逸，绝大部分能量已被吸收。

!!! abstract "定理 1.1（斯特藩–玻尔兹曼定律）"
    黑体的总辐射本领与绝对温度的四次方成正比，

    $$R=\sigma T^4,\qquad \sigma=5.670\times10^{-8}\,\mathrm{W\,m^{-2}K^{-4}} .$$

!!! abstract "定理 1.2（维恩位移定律）"
    在给定温度下，黑体的单色辐射本领在某一波长 $\lambda_m$ 处取极大值，且

    $$\lambda_m T=b,\qquad b=2.898\times10^{-3}\,\mathrm{m\cdot K}.$$

温度越高，辐射最强的波长越短，这正是炉火由暗红变橙黄、再变白炽的原因。

### 1.2 黑体辐射的经验定律

维恩由热力学原理推出经验公式 $r_0=c_1\lambda^{-5}e^{-c_2/(\lambda T)}$，它在短波段与实验符合、在长波段偏离；瑞利与金斯用电磁学加能量均分定理得到 $r_0=2\pi c k_BT/\lambda^4$，在长波段符合、短波段却趋于无穷，与实验严重矛盾，被称为**紫外灾难**（ultraviolet catastrophe）。经典物理在此失效。

### 1.3 普朗克能量子假设

!!! abstract "定理 1.3（普朗克公式与能量量子化）"
    1900 年普朗克假定：黑体中原子的振动能量不能连续变化，只能取最小能量单元 $h\nu$ 的整数倍，

    $$E=nh\nu,\qquad n=0,1,2,\cdots,\qquad h=6.62607015\times10^{-34}\,\mathrm{J\cdot s}.$$

    由此导出与实验完全符合的公式

    $$r_0(\lambda,T)=\frac{2\pi h c^2}{\lambda^5}\frac{1}{e^{hc/(\lambda k_BT)}-1},$$

    其中 $n$ 称为**量子数**（quantum number），$h$ 称为**普朗克常数**（Planck constant）。

能量量子化替换了经典统计中的能量均分定理，使高频振子被指数因子强烈压低，从而消除了紫外灾难。普朗克因此被称为量子论的开创者；2019 年起国际单位制改用 $h$ 定义千克，取代了国际千克原器。

## 2. 光电效应与爱因斯坦光子理论

### 2.1 实验规律

光照射金属时，金属中的电子吸收光的能量逸出表面形成光电子，这种现象称为**光电效应**（photoelectric effect）。实验规律可归纳为六条：

1. 存在饱和电流 $I_m=ne$，$n$ 为单位时间逸出的光电子数；
2. 存在反向截止电压 $V_0$，满足 $eV_0=\frac12 m_ev_m^2$；
3. 饱和电流与光强成正比，即光电子产生率与光强成正比；
4. 改变频率而保持光强不变时，饱和电流不变；
5. 截止电压随频率线性升高，$V_0=K(\nu-\nu_0)$，且存在红限频率 $\nu_0$，低于它则不产生光电流；$K$ 与金属种类无关，$\nu_0$ 与金属有关；
6. 从光照到逸出光电子的弛豫时间小于 $10^{-9}\,\mathrm{s}$。

这些事实与经典理论尖锐冲突：按经典电磁理论，光强越大电子获得的能量越多，截止电压应随光强增大；电子有共振频率，截止电压与频率不应是线性关系；只要光强足够大，任何频率都应能打出电子；而逐渐积累能量的过程需要远长于 $10^{-9}\,\mathrm{s}$ 的时间。

### 2.2 光子假设与爱因斯坦方程

!!! abstract "定理 2.1（爱因斯坦光电方程）"
    1905 年爱因斯坦提出光子假设：光与物质作用时能量集中在**光子**（photon）上，每个光子能量为 $E=h\nu$，光子只能整个被吸收或发射。电子一次吸收一个光子后逸出，由能量守恒

    $$h\nu=\frac12 m_ev_m^2+A=eV_0+A,$$

    其中 $A$ 为电子逸出金属所需的**逸出功**（work function）。由此得红限频率 $\nu_0=A/h$，且 $K=h/e$ 与金属种类无关。

光强正比于光子流密度，故光强增大只增加光电子数目而不增加其最大动能；单个光子被一次性吸收，故弛豫时间极短。爱因斯坦因这项工作获得 1921 年诺贝尔物理学奖。

光电效应是光电倍增管、光电池与图像传感器的物理基础，也是把光信号转换为电信号的最直接手段。利用相对论质能关系可得光子的动量 $p=mc=E/c=h\nu/c=h/\lambda=\hbar k$。粒子性与波动性由**普朗克–爱因斯坦关系**联系起来：

$$\left\{\begin{aligned}E&=\hbar\omega=h\nu,\\ \boldsymbol{p}&=\hbar\boldsymbol{k},\end{aligned}\right.\qquad \hbar=\frac{h}{2\pi}.$$

等式左边是能量与动量（粒子性），右边是圆频率与波矢量（波动性），桥梁是普朗克常数。光子能产生干涉、衍射，也能在黑体辐射与光电效应中显示粒子性，这就是**波粒二象性**（wave–particle duality）。

## 3. 康普顿散射

经典电磁理论认为，电子在入射电磁场中受迫振动并发出同频率的散射光，散射不改变波长。康普顿用光子与电子的弹性碰撞解释实验：用波长 $\lambda_0=0.071\,\mathrm{nm}$ 的 X 射线照射石墨，散射光的波长随散射角 $\theta$ 增大而增大。

!!! abstract "定理 3.1（康普顿散射公式）"
    设入射光子与静止自由电子碰撞，散射角为 $\theta$，则散射光波长的改变量为

    $$\Delta\lambda=\lambda-\lambda_0=2\lambda_c\sin^2\frac\theta2,\qquad \lambda_c=\frac{h}{m_ec}\approx2.43\times10^{-12}\,\mathrm{m}=0.0243\,\mathrm{Å}.$$

    其中 $\lambda_c$ 称为**康普顿波长**（Compton wavelength）。

??? note "证明"
    **要证**：由动量守恒与能量守恒消去电子动量 $q$，得到 $\frac{1}{p}-\frac{1}{p_0}=\frac{2}{m_e}\sin^2\frac\theta2$，即 $\Delta\lambda=2\lambda_c\sin^2\frac\theta2$。

    取自然单位 $c=1$。碰撞前光子动量和能量均为 $p_0$，电子静止，能量为 $m_e$；碰撞后光子动量为 $\boldsymbol{p}$、能量为 $p$，电子动量为 $\boldsymbol{q}$、能量为 $\sqrt{q^2+m_e^2}$。动量守恒 $\boldsymbol{p}_0=\boldsymbol{p}+\boldsymbol{q}$，平方得

    $$p_0^2+p^2-2p_0p\cos\theta=q^2 .$$

    能量守恒 $p_0+m_e=p+\sqrt{q^2+m_e^2}$，移项平方得 $(p_0+m_e-p)^2-m_e^2=q^2$。两式相减消去 $q^2$，得 $(p_0-p)m_e=2p_0p\sin^2\frac\theta2$，即

    $$\frac{1}{p}-\frac{1}{p_0}=\frac{2}{m_e}\sin^2\frac\theta2 .$$

    代入 $p=2\pi/\lambda$（$\hbar=1$）即得 $\Delta\lambda=2\pi\left(\frac{1}{p}-\frac{1}{p_0}\right)=2\lambda_c\sin^2\frac\theta2$，其中 $\lambda_c=h/(m_ec)$。

    **结论**：$\Delta\lambda=\lambda-\lambda_0=2\lambda_c\sin^2\frac\theta2$——波长的改变量只由散射角 $\theta$ 决定、与入射波长 $\lambda_0$ 无关，这正是康普顿散射区别于经典散射的特征。$\square$

康普顿散射证明散射的是整个光子，而非连续能量流；它也证明在微观碰撞中能量与动量守恒依然成立，是光子概念最有力的证据之一。对可见光（$\lambda\approx500\,\mathrm{nm}$）而言 $\lambda_c/\lambda\sim10^{-5}$，波长的相对改变小到无法测量，因此康普顿效应只有用 X 射线才能观察到。这也说明波动图像在长波极限下是很好的近似。

## 4. 原子模型与 α 粒子散射

1897 年汤姆逊测定了电子的荷质比，随后确认所有原子都含电子，而电子质量只有氢原子的 $1/1836$；原子又呈电中性，故必存在带正电且贡献几乎全部原子质量的部分。

### 4.1 两种原子模型

!!! abstract "定义 4.1（汤姆逊模型与卢瑟福核式模型）"
    **汤姆逊模型**（Thomson model，1903）：正电荷均匀分布在一个半径约 $1\,\mathrm{Å}=10^{-10}\,\mathrm{m}$ 的球内，电子镶嵌其中，俗称“葡萄干蛋糕”模型。

    **卢瑟福核式模型**（Rutherford model，1911）：正电荷集中在原子中心极小的区域，称为**原子核**（nucleus），电子分布在核外。

### 4.2 α 粒子散射实验

卢瑟福用 $\alpha$ 粒子（$\mathrm{He}^{2+}$）轰击金箔检验上述模型。实验发现大部分 $\alpha$ 粒子散射角很小，但有约 $1/8000$ 的粒子散射角大于 $90^\circ$；按汤姆逊模型计算，这一概率应小于 $10^{-2000}$。

原因在于作用力随距离的变化：汤姆逊模型中均匀带电球对 $r<R$ 处的作用力正比于 $r$，对 $r>R$ 才按 $1/r^2$ 衰减；而核式模型中正电荷集中于一点，$F=\frac{2Ze^2}{4\pi\varepsilon_0r^2}$ 在近距离可极大，足以使 $\alpha$ 粒子大角度反弹。卢瑟福的计算与实验符合得很好，核式模型由此确立。

## 5. 原子光谱与玻尔模型

### 5.1 氢原子光谱

气体放电产生的光谱是分立的线状谱。1885 年巴尔末给出氢原子可见光谱的经验公式 $\lambda=3645.6\,\frac{n^2}{n^2-4}\,\mathrm{Å}$；1889 年里德伯把它改写成波数的形式，并引入**里德伯常数** $R_H=1.0967758\times10^7\,\mathrm{m^{-1}}$：

$$\frac{1}{\lambda}=R_H\left(\frac{1}{2^2}-\frac{1}{n^2}\right),\qquad n=3,4,5,\cdots$$

此后在紫外区发现赖曼系、在红外区发现帕邢系、布拉开系与普丰德系，全部可写成 $\frac{1}{\lambda}=T_m-T_n$，其中**谱项** $T_n=R_H/n^2$。

同一种原子的吸收谱线与发射谱线完全重合：白光穿过气体后，被吸收的恰是该原子能发射的那些波长，于是在连续谱上留下暗线。太阳光谱中的暗线正是由此产生的，它使人们无需取样就能分析恒星的化学成分。

经典理论无法解释线状谱与原子稳定性：沿圆轨道运动的电子有加速度，会连续辐射而坠入核内；轨道半径可取任意值，也无法解释原子为何有确定大小。

### 5.2 玻尔的三条假设

!!! abstract "定义 5.1（玻尔的三条假设）"
    1913 年玻尔提出：

    1. **定态假设**：原子只能处于一系列具有确定能量的稳定状态，称为**定态**（stationary state）；
    2. **频率规则**：原子从能量 $E_i$ 的定态跃迁到 $E_f$ 的定态时吸收或发射光子，$E_f-E_i=\pm h\nu$；
    3. **角动量量子化**：电子绕核作圆周运动的角动量只能取 $\hbar$ 的整数倍，$m_erv=n\hbar$，$n=1,2,3,\cdots$。

能量最低的定态称为**基态**（ground state），其余称为**激发态**（excited state）。

### 5.3 氢原子能级与光谱

!!! abstract "定理 5.1（氢原子能级与光谱）"
    对核电荷为 $Ze$、核外只有一个电子的原子，量子化条件给出

    $$r_n=\frac{n^2}{Z}a_0,\qquad v_n=\frac{Z\alpha c}{n},\qquad E_n=-\frac12\alpha^2m_ec^2\frac{Z^2}{n^2},$$

    其中玻尔半径 $a_0=\frac{4\pi\varepsilon_0\hbar^2}{m_ee^2}=0.529\,\mathrm{Å}$，精细结构常数 $\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac{1}{137}$。对氢原子 $Z=1$，$E_n\approx-13.6\,\mathrm{eV}/n^2$，跃迁谱线满足

    $$\frac{1}{\lambda}=Z^2R\left(\frac{1}{m^2}-\frac{1}{n^2}\right),\qquad n>m .$$

??? note "推导"
    **目标**：由库仑力提供向心力 $\frac{m_ev^2}{r}=\frac{Ze^2}{4\pi\varepsilon_0r^2}$ 与 $m_evr=n\hbar$ 解出 $r_n$、$v_n$、$E_n$，并由 $h\nu=E_n-E_m$ 写出波数公式。

    库仑力提供向心力：$\frac{m_ev^2}{r}=\frac{Ze^2}{4\pi\varepsilon_0r^2}$；与 $m_evr=n\hbar$ 联立，消去 $v$ 得

    $$r=\frac{4\pi\varepsilon_0\hbar^2}{m_ee^2}\frac{n^2}{Z}=\frac{n^2}{Z}a_0,\qquad v=\frac{Ze^2}{4\pi\varepsilon_0\hbar n}=\frac{Z\alpha c}{n}.$$

    再由 $E=\frac12m_ev^2-\frac{Ze^2}{4\pi\varepsilon_0r}$ 得 $E_n=-\frac{m_eZ^2e^4}{8\varepsilon_0^2h^2n^2}=-\frac12\alpha^2m_ec^2\frac{Z^2}{n^2}$。

    对跃迁 $n\to m$（$n>m$），$h\nu=E_n-E_m=\frac12\alpha^2m_ec^2Z^2\left(\frac{1}{m^2}-\frac{1}{n^2}\right)$，除以 $hc$ 即得波数公式，其中 $R_\infty=\frac{m_e\alpha^2c}{2h}$。$\square$

理论值 $R_\infty=1.0973731\times10^7\,\mathrm{m^{-1}}$ 与氢光谱的实验值 $R_H=1.0967758\times10^7\,\mathrm{m^{-1}}$ 很接近。差别来自原子核并非固定不动：把电子质量换成折合质量 $\mu=m_em_p/(m_e+m_p)$，得 $R_H=\mu\alpha^2c/(2h)$，与实验完全符合；氘核质量不同，因而谱线出现微小的同位素位移。

1914 年的弗兰克–赫兹实验用电子与汞蒸气碰撞，测得阳极电流每隔 $4.9\,\mathrm{V}$ 出现一个峰，正是汞原子第一激发态与基态的能量差，用非光谱学方法证实了原子能级的分立。玻尔理论成功解释了氢原子与类氢离子的光谱，但无法处理多电子原子，也无法说明谱线强度，且以经典轨道加量子化条件的方式拼合，逻辑上并不自洽。这些困难只有靠波动力学才能解决。

## 例题

!!! example "例 6.1（由维恩位移定律估算太阳温度）"
    测得太阳辐射最强的波长为 $4.65\times10^{-7}\,\mathrm{m}$，估算太阳表面温度。

??? note "解答"
    由 $\lambda_mT=b$ 得

    $$T=\frac{b}{\lambda_m}=\frac{2.898\times10^{-3}}{4.65\times10^{-7}}\approx6.2\times10^3\,\mathrm{K}.$$

    即太阳表面温度约为 $6200\,\mathrm{K}$。$\square$

!!! example "例 6.2（钾的光电效应）"
    钾的红限频率 $\nu_0=5.44\times10^{14}\,\mathrm{Hz}$，用波长 $435.8\,\mathrm{nm}$ 的光照射，求反向截止电压。

??? note "解答"
    逸出功 $A=h\nu_0=6.63\times10^{-34}\times5.44\times10^{14}=3.61\times10^{-19}\,\mathrm{J}$。

    光子能量 $E=h\frac{c}{\lambda}=\frac{6.63\times10^{-34}\times3\times10^8}{435.8\times10^{-9}}=4.56\times10^{-19}\,\mathrm{J}$。

    故 $V_0=\frac{E-A}{e}=\frac{4.56-3.61}{1.6}\,\mathrm{V}=0.60\,\mathrm{V}$。$\square$

!!! example "例 6.3（康普顿散射）"
    波长 $0.01\,\mathrm{nm}$ 的 X 射线与静止电子碰撞，在 $90^\circ$ 方向探测散射光。求散射光波长与反冲电子的动能。

??? note "解答"
    由 $\Delta\lambda=2\lambda_c\sin^2(\theta/2)$ 及 $\theta=90^\circ$ 得 $\Delta\lambda=\lambda_c=0.0243\,\mathrm{Å}$，故

    $$\lambda=\lambda_0+\lambda_c=0.01\,\mathrm{nm}+0.00243\,\mathrm{nm}\approx0.0124\,\mathrm{nm}.$$

    由能量守恒，反冲电子动能为

    $$E_e=hc\left(\frac{1}{\lambda_0}-\frac{1}{\lambda}\right)=\frac{hc\Delta\lambda}{\lambda_0\lambda}\approx3.9\times10^{-15}\,\mathrm{J}\approx24\,\mathrm{keV}.$$

    $\square$

!!! example "例 6.4（氢原子的激发）"
    处于基态的氢原子吸收单色光后被激发，随后发出的光只有三条谱线。求入射单色光的波长。

??? note "解答"
    只有三条谱线说明电子被激发到 $n=3$，可发出 $3\to2$、$3\to1$、$2\to1$ 三条谱线。所需能量

    $$h\nu=E_3-E_1=13.6\left(1-\frac{1}{9}\right)\mathrm{eV}=12.1\,\mathrm{eV},$$

    故 $\lambda=\frac{hc}{h\nu}=\frac{1240\,\mathrm{eV\cdot nm}}{12.1\,\mathrm{eV}}\approx102\,\mathrm{nm}$，属紫外波段。$\square$

## 习题

1. 利用普朗克公式证明维恩位移定律，并求常数 $b$ 与 $\sigma$ 的关系式（不必算出数值）。
2. 铝的逸出功为 $4.2\,\mathrm{eV}$，用波长 $200\,\mathrm{nm}$ 的光照射，求截止波长、光电子最大初动能与截止电压。
3. 能量为 $0.41\,\mathrm{MeV}$ 的 X 射线光子与静止自由电子碰撞，反冲电子速度为 $0.6c$，求散射光波长与散射角（可用能量、动量守恒列式）。
4. 求 $\mathrm{B}^{4+}$ 离子从 $n=2$ 跃迁到基态所辐射的光子能量与波长。

??? note "习题答案"
    **1.** 令 $\partial r_0/\partial\lambda=0$，对 $r_0=\frac{2\pi hc^2}{\lambda^5}(e^{hc/\lambda k_BT}-1)^{-1}$ 求导，化得超越方程 $5(1-e^{-x})=x$，其中 $x=hc/(\lambda_mk_BT)$，其根 $x\approx4.965$，故 $\lambda_mT=hc/(4.965k_B)=2.898\times10^{-3}\,\mathrm{m\cdot K}$。对 $r_0$ 积分并用 $\int_0^\infty\frac{x^3}{e^x-1}dx=\frac{\pi^4}{15}$ 可得 $R=\sigma T^4$，$\sigma=\frac{2\pi^5k_B^4}{15h^3c^2}$。

    **2.** 截止波长 $\lambda_0=hc/A=\frac{1240}{4.2}\,\mathrm{nm}\approx295\,\mathrm{nm}$。$200\,\mathrm{nm}$ 光子的能量为 $1240/200=6.2\,\mathrm{eV}$，故最大初动能 $6.2-4.2=2.0\,\mathrm{eV}$，截止电压 $2.0\,\mathrm{V}$。

    **3.** 由能量守恒，散射光子能量 $E'=0.41\,\mathrm{MeV}-(\gamma-1)m_ec^2$，其中 $\gamma=1/\sqrt{1-0.36}=1.25$，$\gamma-1=0.25$，故 $E'=0.41-0.128=0.282\,\mathrm{MeV}$，$\lambda'=hc/E'\approx4.4\,\mathrm{pm}$。再由 $\Delta\lambda=2\lambda_c\sin^2(\theta/2)$ 解出 $\sin^2(\theta/2)=\frac{1.37}{4.86}=0.282$，得 $\theta\approx64^\circ$。

    **4.** $Z=5$，$E=13.6\times25\times(1-1/4)=255\,\mathrm{eV}$，$\lambda=hc/E\approx4.86\,\mathrm{nm}$，属极紫外区。

## 相关页面

- 本区目录：[量子物理](../index.md)
- 前置：[光的特性：几何光学、干涉、衍射与偏振](light.md)
- 后续：[波粒二象性与不确定关系](wave-particle.md)、[薛定谔方程与一维定态问题](schrodinger.md)、[氢原子与角动量](hydrogen.md)
- 多电子体系：[交换对称性与多电子原子](many-electron.md)

## 教材出处

教材：*量子物理*（2025 修订版讲义），第 2 章“量子论和原子模型”，PDF p.54–71。
