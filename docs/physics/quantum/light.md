# 光的特性：几何光学、干涉、衍射与偏振

光学研究光的传播、干涉、衍射与偏振，是学习量子理论必不可少的准备：只有先掌握经典波动光学，才能理解 20 世纪初黑体辐射与光电效应究竟动摇了波动图像的哪一部分。本页从“光是什么”的历史争论出发，依次介绍几何光学、波动光学与偏振的基本规律。

!!! tip "前置与后续"
    前置：高中物理的反射、折射定律与简谐振动。后续：[量子论的起源：黑体辐射、光电效应与原子模型](origins.md)、[波粒二象性与不确定关系](wave-particle.md)、[薛定谔方程与一维定态问题](schrodinger.md)。

## 1. 光是什么：粒子说与波动说

!!! abstract "定义 1.1（光学）"
    光学（optics）是研究光的性质、传播规律以及光与物质相互作用的物理学分支。按研究对象与近似程度，通常分为**几何光学**（geometrical optics）、**波动光学**（wave optics）与**量子光学**（quantum optics）。

17 世纪，围绕“光是什么”形成了两种对立的理论。**微粒说**（corpuscular theory）由牛顿和笛卡尔倡导，认为光由高速运动的微粒组成：微粒不受力时沿直线运动，在介质分界面发生弹性散射，故入射角等于反射角；进入光密介质时受到法向作用力，切向速度不变，于是 $v_1\sin\theta_1=v_2\sin\theta_2$，即光密介质中光速更大。

**波动说**（wave theory）由惠更斯和胡克倡导。惠更斯于 1690 年提出：波阵面上的每一点都可看作发射次波的波源，其后时刻次波面的包络面就是新的波阵面。用同一构造可导出 $\sin\theta_1/v_1=\sin\theta_2/v_2$，结论恰好相反：光密介质中光速更小。

两种理论都能解释几何光学三定律，却给出相反的光速预言。1801 年杨氏用双缝干涉测量光波长，1808 年马吕斯发现反射光的偏振，1818 年菲涅耳用次波相干叠加解释衍射；1850 年傅科与菲佐直接测得水中光速小于空气中光速，波动说获胜。1864 年麦克斯韦建立电磁理论，确认光是电磁波。

按现代物理，光是电磁波，其基本理论是量子电动力学（quantum electrodynamics，QED）。当量子效应可以忽略时，用经典电磁场处理干涉、衍射与偏振，即波动光学；当装置尺度远大于波长时，用光线近似，即几何光学。二者都是量子光学的近似理论，这也是本页两条主线的由来。

## 2. 几何光学与费马原理

### 2.1 光程与费马原理

!!! abstract "定义 2.1（光程与费马原理）"
    光在介质中走过路径元 $ds$ 所需时间为 $ds/v$，定义**光程**（optical path length）

    $$l=\int_A^B n\,ds,\qquad n=\frac{c}{v},$$

    即光程等于同一时间内光在真空中走过的距离。**费马原理**（Fermat principle）断言：光线从空间一点传播到另一点，沿所需时间为驻值的路径传播，即 $\delta t=0$，等价地 $\delta l=0$。

驻值可以是极小值、极大值或常数。对目镜、望远镜、显微镜等成像系统，从物点发出的每条光线都遵循费马原理；若某条光线的光程取极值，其相邻光线的光程就不可能也取驻值，因此物点到像点各条光线的光程必须相等，这称为**物像等光程性**。

!!! abstract "命题 2.1（折射定律）"
    设介质 1、介质 2 的折射率分别为 $n_1=c/v_1$、$n_2=c/v_2$，分界面为平面。光由介质 1 中的点 $A$ 经界面上的点 $C$ 射入介质 2 中的点 $B$，入射角 $\theta_1$ 与折射角 $\theta_2$ 均自界面法线量起。若光沿费马原理所要求的路径 $A\to C\to B$ 传播（即 $t$ 取驻值），则

    $$n_1\sin\theta_1=n_2\sin\theta_2 .$$

??? note "证明"
    **要证**：驻值条件 $t'(x)=0$ 给出 $\sin\theta_1/v_1=\sin\theta_2/v_2$，即 $n_1\sin\theta_1=n_2\sin\theta_2$。

    设界面为 $x$ 轴，$A$、$B$ 两点分居界面两侧，到界面的距离为 $h_1$、$h_2$，水平距离为 $w$。设光线在界面上横坐标为 $x$ 的点 $C$ 处折射，则总时间为

    $$t(x)=\frac{\sqrt{h_1^2+x^2}}{v_1}+\frac{\sqrt{h_2^2+(w-x)^2}}{v_2}.$$

    费马原理要求 $t'(x)=0$，即

    $$\frac{x}{v_1\sqrt{h_1^2+x^2}}=\frac{w-x}{v_2\sqrt{h_2^2+(w-x)^2}}.$$

    注意 $x/\sqrt{h_1^2+x^2}=\sin\theta_1$，$(w-x)/\sqrt{h_2^2+(w-x)^2}=\sin\theta_2$，代入得 $\sin\theta_1/v_1=\sin\theta_2/v_2$，即 $n_1\sin\theta_1=n_2\sin\theta_2$。$\square$

### 2.2 薄透镜成像

!!! abstract "定理 2.1（薄透镜成像公式）"
    设薄透镜的物方焦距为 $f$、像方焦距为 $f'$，物距 $s$、像距 $s'$ 均自主平面量起并取正，则

    $$\frac{f}{s}+\frac{f'}{s'}=1 .$$

    在空气中使用的薄透镜 $f=f'$，上式化为 $\frac{1}{s}+\frac{1}{s'}=\frac{1}{f}$。以焦点为原点记 $x=s-f$、$x'=s'-f'$，得**牛顿公式** $xx'=ff'$。若透镜折射率为 $n_0$、两球面曲率半径为 $r_1,r_2$（左凸为正），则**磨镜者公式**为

    $$\frac{1}{f}=(n_0-1)\left(\frac{1}{r_1}-\frac{1}{r_2}\right).$$

焦距的倒数 $\Phi=1/f$ 称为**焦度**（optical power），单位为 $\mathrm{m}^{-1}$（屈光度）；例如焦距 $0.5\,\mathrm{m}$ 的透镜焦度为 $2\,\mathrm{m}^{-1}$，配镜时所说的“200 度”即 $100$ 倍于该焦度。$f>0$ 的透镜会聚光线，称凸透镜（正透镜）；$f<0$ 的透镜发散光线，称凹透镜（负透镜）。

薄透镜作图只需三条特殊光线：平行于光轴的入射光线经透镜后过像方焦点；过物方焦点的入射光线经透镜后平行于光轴；过光心的光线方向不变。任取其中两条即可定出像点。

## 3. 光是电磁波与波的叠加

### 3.1 光矢量与光强

!!! abstract "定义 3.1（光矢量与光强）"
    光波是电磁波，其电场分量使介质中的电荷受迫振动，是人眼视觉、乳胶感光与光电效应的主要起因，故称电场强度矢量为**光矢量**（light vector）。沿 $z$ 轴传播的单色平面波可写为

    $$E=E_0\cos(\omega t-kz+\varphi_0),\qquad k=\frac{2\pi}{\lambda}.$$

    光强（intensity）定义为单位时间通过单位垂直面积的平均能流；在同一介质中只关心相对分布时，取 $I=\langle E^2\rangle=\frac12 E_0^2$（下文的复振幅计算常略去常数 $\frac12$，直接记 $I=|\tilde E_0|^2$，不影响任何相对强弱）。

引入复波函数可使叠加运算变为复数加法：记复振幅 $\tilde E_0=E_0e^{i(kz-\varphi_0)}$，则 $\tilde E(t)=\tilde E_0e^{-i\omega t}$，且 $I=|\tilde E_0|^2$。光波频率约 $10^{14}\,\mathrm{Hz}$，远高于人眼与探测器的响应速度，实际接收到的总是时间平均值——这正是光强而非瞬时场强可被测量的原因。

### 3.2 叠加原理

线性介质中的麦克斯韦方程是线性偏微分方程组，故光波满足**叠加原理**（superposition principle）：多列光波同时存在时，重叠区的光矢量等于各列波光矢量之和，$\boldsymbol{E}=\boldsymbol{E}_1+\boldsymbol{E}_2+\cdots$。叠加原理是干涉、衍射与偏振的共同理论基础。

考虑同频同振向的两列波 $E_i=E_{0i}\cos(\omega t+\varphi_i)$，合成光强为

$$I=I_1+I_2+2\sqrt{I_1I_2}\cos\delta,\qquad \delta=\varphi_1-\varphi_2 .$$

!!! abstract "命题 3.1（两束相干光叠加的光强）"
    两列同频率、振动方向相同、相位差恒为 $\delta=\varphi_1-\varphi_2$ 的光波在某点叠加，各自单独到达该点的光强记为 $I_1,I_2$（按定义 3.1 取时间平均值），则合成光强为

    $$I=I_1+I_2+2\sqrt{I_1I_2}\cos\delta .$$

??? note "证明"
    **要证**：两列波的复振幅相加后再取模平方，得 $I=|\tilde E_{01}+\tilde E_{02}|^2=I_1+I_2+2\sqrt{I_1I_2}\cos\delta$。

    用复振幅计算。两列波分别为 $\tilde E_1=\tilde E_{01}e^{-i\omega t}$、$\tilde E_2=\tilde E_{02}e^{-i\omega t}$，合成复振幅为 $\tilde E_0=\tilde E_{01}+\tilde E_{02}$，于是

    $$I=|\tilde E_0|^2=|\tilde E_{01}|^2+|\tilde E_{02}|^2+\tilde E_{01}^*\tilde E_{02}+\tilde E_{01}\tilde E_{02}^* .$$

    记 $\tilde E_{0i}=E_{0i}e^{-i\varphi_i}$，则交叉项等于 $2E_{01}E_{02}\cos(\varphi_1-\varphi_2)$，而 $|\tilde E_{0i}|^2=I_i$，故 $I=I_1+I_2+2\sqrt{I_1I_2}\cos\delta$。$\square$

## 4. 光的干涉：相干条件与杨氏双缝

### 4.1 相干条件

两束或两束以上的光波叠加后产生稳定、不均匀的光强分布（明暗或彩色条纹），称为**干涉**（interference）。由叠加公式可见，若两列波频率不同，交叉项的时间平均为零，$I=I_1+I_2$，不产生干涉；若相位差随时间随机漂移，条纹同样被平均掉。

!!! abstract "定义 4.1（相干条件）"
    两列光波产生稳定干涉的必要条件称为**相干条件**（coherence condition）：

    1. 两列波存在相互平行的电场分量；
    2. 频率相同；
    3. 相位差恒定。

    满足相干条件的光称为**相干光**（coherent light）。普通光源的原子独立、随机地发光，每次发光的持续时间不超过 $10^{-8}\,\mathrm{s}$，故必须把同一原子同一次发光的波列分成两束再叠加，才能获得相干光。

对同频同振向的相干光，相位差与光程差 $L=n_2r_2-n_1r_1$ 的关系为 $\delta=\varphi_0+\frac{2\pi}{\lambda_0}L$。当初相位差为零时，干涉的判据可写成光程差的形式

$$\Delta L=\begin{cases}m\lambda_0, & \text{干涉极大},\\[2pt](m+\tfrac12)\lambda_0, & \text{干涉极小},\end{cases}\qquad m\in\mathbb{Z}.$$

干涉条纹的清晰程度用**反衬度**（visibility）$\gamma=\frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}}$ 描述，取值 $0\le\gamma\le1$。对两束单色相干光有 $\gamma=\frac{2\sqrt{I_1I_2}}{I_1+I_2}$，两束光强相等时 $\gamma=1$，条纹最清晰。

### 4.2 杨氏双缝干涉

!!! abstract "定理 4.1（杨氏双缝干涉）"
    双缝间距为 $d$，缝到屏的垂直距离为 $D$，且 $d\ll D$、$x\ll D$。屏上坐标为 $x$ 处的光程差为 $\Delta L\approx\frac{d}{D}x$，第 $m$ 级干涉极大的位置为

    $$x_m=m\frac{D\lambda_0}{d},\qquad m=0,\pm1,\pm2,\cdots$$

    相邻两条明纹（或暗纹）的间距为 $\Delta x=\frac{D\lambda_0}{d}$，与波长成正比、与缝距成反比。设单缝光强为 $I_0$，屏上光强分布为 $I(x)=4I_0\cos^2\left(\frac{\pi d}{\lambda_0D}x\right)$。

??? note "推导"
    **目标**：由光程差 $\Delta L\approx\frac{d}{D}x$ 得到第 $m$ 级极大的位置 $x_m$、相邻明纹间距 $\Delta x$ 与屏上光强分布 $I(x)$。

    由几何关系 $r_{1,2}=\sqrt{D^2+\left(x\mp\frac d2\right)^2}$。因 $d,x\ll D$，作一阶展开

    $$r_2-r_1\approx\frac{1}{2D}\left[\left(x+\frac d2\right)^2-\left(x-\frac d2\right)^2\right]=\frac{dx}{D}.$$

    代入极大条件 $\Delta L=m\lambda_0$ 得 $x_m=mD\lambda_0/d$；相邻极大位置之差即 $\Delta x=D\lambda_0/d$。

    再看光强分布：两缝的复振幅相差相位 $\delta=\frac{2\pi}{\lambda_0}\Delta L=\frac{2\pi d}{\lambda_0D}x$，合成复振幅为 $\tilde E=\tilde E_0\left(1+e^{-i\delta}\right)$，取模平方得 $I=2I_0(1+\cos\delta)=4I_0\cos^2\frac{\delta}{2}$。

    **结论**：$x_m=m\frac{D\lambda_0}{d}$，$\Delta x=\frac{D\lambda_0}{d}$，$I(x)=4I_0\cos^2\left(\frac{\pi d}{\lambda_0D}x\right)$。$\square$

## 5. 光的衍射：惠更斯–菲涅耳与单缝

### 5.1 惠更斯–菲涅耳原理

光遇到障碍物时偏离直线传播、绕入几何阴影区，称为**衍射**（diffraction）。惠更斯原理只给出次波面的包络，无法说明光强分布；菲涅耳于 1818 年补充“次波相干叠加”：波前 $\Sigma$ 上任一面元 $d\Sigma$ 都是次波源，场点 $P$ 的复振幅为全部次波在该点的相干叠加，

$$\tilde E(P)=K\iint_\Sigma \tilde E_0(Q)F(\theta_0,\theta)\frac{e^{ikr}}{r}\,d\Sigma .$$

基尔霍夫后来由电磁理论证明 $K=-\frac{i}{\lambda}$、$F=\frac{\cos\theta_0+\cos\theta}{2}$。入射光与衍射光均为平行光的特例称为**夫琅和费衍射**（Fraunhofer diffraction），否则称为菲涅耳衍射（近场衍射）。

### 5.2 单缝夫琅和费衍射

!!! abstract "定理 5.1（单缝夫琅和费衍射）"
    宽为 $a$ 的单缝被波长 $\lambda$ 的平行光垂直照射，衍射角 $\theta$ 处的光强为

    $$I=I_0\,\mathrm{sinc}^2\alpha,\qquad \alpha=\frac{\pi a}{\lambda}\sin\theta,$$

    其中 $\mathrm{sinc}\,x=\frac{\sin x}{x}$（$x=0$ 时取 $1$）。暗纹满足 $a\sin\theta=m\lambda$（$m=\pm1,\pm2,\cdots$），零级亮斑的半角宽为 $\Delta\theta=\frac{\lambda}{a}$。

??? note "推导"
    **目标**：把缝内全部次波按相位差 $\frac{2\pi}{\lambda}x'\sin\theta$ 相加，算出 $\tilde E\propto a\sin\alpha/\alpha$，再取模平方得 $I=I_0\,\mathrm{sinc}^2\alpha$，并由 $I=0$ 读出暗纹条件与零级亮斑半角宽。

    把单缝看成许多宽度为 $dx'$ 的细条，$x'$ 处的细条与原点处的细条在 $\theta$ 方向的光程差为 $x'\sin\theta$，相位差为 $\frac{2\pi}{\lambda}x'\sin\theta$。总复振幅为

    $$\tilde E\propto\int_{-a/2}^{a/2}e^{-i\frac{2\pi}{\lambda}x'\sin\theta}dx'=a\,\frac{\sin\alpha}{\alpha},\qquad \alpha=\frac{\pi a}{\lambda}\sin\theta .$$

    取模平方得 $I=I_0\,\mathrm{sinc}^2\alpha$。令 $\alpha=m\pi$ 得 $a\sin\theta=m\lambda$；零级亮斑从 $\theta=0$ 延伸到第一暗纹 $\theta=\lambda/a$，故半角宽为 $\lambda/a$。$\square$

缝宽 $a$ 越小、波长 $\lambda$ 越大，衍射斑越宽。当 $a\to\infty$ 或 $\lambda\to0$ 时 $\Delta\theta\to0$，衍射效应消失，这正是“几何光学是波动光学的短波极限”的含义。

## 6. 光的偏振

光是横波，光矢量垂直于传播方向，其端点在垂直于传播方向的平面内可描出不同轨迹，这就是**偏振**（polarization）。按端点轨迹分为线偏振光、圆偏振光与椭圆偏振光；大量原子随机发光给出**自然光**（natural light），介于自然光与线偏振光之间的是**部分偏振光**（partially polarized light）。

自然光可分解为两个振幅相等、振动方向垂直、相位差不固定的线偏振光。以 $I_{\max}$、$I_{\min}$ 表示部分偏振光在某一方向上可能出现的最大与最小光强，定义**偏振度**（degree of polarization）

$$P=\frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}},\qquad 0\le P\le1 .$$

自然光 $P=0$，线偏振光 $P=1$。用偏振片可获得线偏振光：偏振片允许透过的光矢量方向称为**透振方向**，作为起偏器时把自然光变为强度减半的线偏振光，作为检偏器时可鉴别入射光的偏振态。

!!! abstract "定理 6.1（马吕斯定律）"
    强度为 $I_0$ 的线偏振光通过透振方向与光振动方向成 $\alpha$ 角的偏振片后，出射光强为

    $$I=I_0\cos^2\alpha .$$

    当 $\alpha=90^\circ$ 时 $I=0$，称为**消光**（extinction）。

自然光在两种各向同性介质的分界面上反射和折射时，反射光与折射光都是部分偏振光：反射光中垂直于入射面的振动占优，折射光中平行于入射面的振动占优。当入射角满足

$$\theta_b=\arctan\frac{n_2}{n_1}$$

时，反射光成为振动方向垂直于入射面的线偏振光，该角称为**布儒斯特角**（Brewster angle）。

!!! abstract "命题 6.1（反射光的完全偏振）"
    光由折射率 $n_1$ 的介质入射到折射率 $n_2$ 的介质，入射角 $\theta_1$、折射角 $\theta_2$ 均自界面法线量起；$p$、$s$ 分别指振动平行于、垂直于入射面的分量。当 $\theta_1$ 等于布儒斯特角 $\theta_b=\arctan(n_2/n_1)$ 时，反射光的 $p$ 分量反射系数为零，反射光成为纯 $s$ 偏振光，且此时 $\theta_b+\theta_2=90^\circ$。

??? note "证明"
    **要证**：$\theta_1+\theta_2=90^\circ$ 时 $p$ 分量反射系数为零、反射光只剩 $s$ 分量；再把 $\theta_b+\theta_2=90^\circ$ 代入折射定律，得 $\tan\theta_b=n_2/n_1$。

    把光矢量分解为平行于入射面的 $p$ 分量与垂直于入射面的 $s$ 分量。由菲涅耳公式，$p$ 分量的反射系数正比于 $\frac{\tan(\theta_1-\theta_2)}{\tan(\theta_1+\theta_2)}$，当 $\theta_1+\theta_2=90^\circ$ 时该系数为零，$p$ 分量完全不反射，只剩 $s$ 分量，故反射光为线偏振光。

    由折射定律 $n_1\sin\theta_b=n_2\sin\theta_2$ 及 $\theta_b+\theta_2=90^\circ$ 得 $n_1\sin\theta_b=n_2\cos\theta_b$，即 $\tan\theta_b=n_2/n_1$。此时反射线与折射线互相垂直。$\square$

## 例题

!!! example "例 7.1（薄透镜成像）"
    凸透镜焦距 $f=10\,\mathrm{cm}$，物体置于镜前 $30\,\mathrm{cm}$ 处。求像距与横向放大率。

??? note "解答"
    由 $\frac{1}{s}+\frac{1}{s'}=\frac{1}{f}$ 得 $\frac{1}{s'}=\frac{1}{10}-\frac{1}{30}=\frac{1}{15}$，故 $s'=15\,\mathrm{cm}$，为实像。

    横向放大率 $\beta=-\frac{s'}{s}=-\frac{15}{30}=-\frac12$：像倒立、缩为一半。$\square$

!!! example "例 7.2（双缝的最大间距）"
    双缝到屏的距离 $D=1\,\mathrm{m}$，用 $\lambda=589.3\,\mathrm{nm}$ 的钠黄光照明。若人眼可分辨的最小条纹间隔为 $0.15\,\mathrm{mm}$，双缝间距最大为多少？

??? note "解答"
    由 $\Delta x=\frac{D\lambda}{d}$ 得

    $$d=\frac{D\lambda}{\Delta x}=\frac{1\times 589.3\times10^{-9}}{0.15\times10^{-3}}\approx3.93\times10^{-3}\,\mathrm{m}=3.93\,\mathrm{mm}.$$

    故双缝间距不得超过约 $3.9\,\mathrm{mm}$，否则条纹过密、无法分辨。$\square$

!!! example "例 7.3（云母片移动条纹）"
    用折射率 $n=1.58$ 的云母片盖住双缝的一条缝，屏上第 7 级明纹移到原来零级明纹的位置。入射光波长 $550\,\mathrm{nm}$，求云母片的厚度。

??? note "解答"
    云母片引入的附加光程差为 $(n-1)h$。条纹移动 $N=7$ 级意味着 $(n-1)h=N\lambda$，故

    $$h=\frac{7\times550\,\mathrm{nm}}{0.58}=6.6\times10^{-6}\,\mathrm{m}=6.6\,\mu\mathrm{m}.$$

    $\square$

!!! example "例 7.4（三偏振片）"
    强度为 $I_0$ 的自然光依次通过三个共轴偏振片，第一片与第二片透振方向的夹角为 $\alpha$，第三片与第一片垂直。求出射光强。

??? note "解答"
    自然光通过第一片后光强为 $I_0/2$，成为线偏振光。通过第二片后 $I_1=\frac{I_0}{2}\cos^2\alpha$；第三片与第一片垂直，故与第二片夹角为 $90^\circ-\alpha$，于是

    $$I=\frac{I_0}{2}\cos^2\alpha\cos^2(90^\circ-\alpha)=\frac{I_0}{8}\sin^2 2\alpha .$$

    当 $\alpha=45^\circ$ 时透射最强，$I=I_0/8$；当 $\alpha=0^\circ$ 或 $90^\circ$ 时 $I=0$。$\square$

## 习题

1. 一束光从空气以 $45^\circ$ 入射到折射率为 $1.5$ 的玻璃表面，求折射角，并判断折射光线与反射光线是否垂直。
2. 焦距为 $20\,\mathrm{cm}$ 的凸透镜前 $30\,\mathrm{cm}$ 处放一物，另一焦距为 $-10\,\mathrm{cm}$ 的凹透镜置于凸透镜后 $15\,\mathrm{cm}$ 处，求最终像的位置。
3. 在杨氏双缝实验中，若把整个装置浸入折射率为 $n$ 的液体中，条纹间距如何变化？若光源由空气进入液体，波长与频率各如何变化？
4. 波长 $600\,\mathrm{nm}$ 的平行光垂直照射宽 $0.2\,\mathrm{mm}$ 的单缝，缝后透镜焦距 $1\,\mathrm{m}$，求第一暗纹到中央的距离与中央明纹的宽度。

??? note "习题答案"
    **1.** 由 $1\times\sin45^\circ=1.5\sin\theta_2$ 得 $\sin\theta_2=0.471$，$\theta_2\approx28.1^\circ$。反射角 $45^\circ$，折射角 $28.1^\circ$，二者之和 $73.1^\circ\ne90^\circ$，故不垂直（垂直仅当入射角等于布儒斯特角 $\arctan1.5\approx56.3^\circ$）。

    **2.** 对凸透镜，$s_1=30\,\mathrm{cm}$、$f_1=20\,\mathrm{cm}$，得 $s_1'=60\,\mathrm{cm}$，即像在凸透镜后 $60\,\mathrm{cm}$，对凹透镜为虚物，$s_2=-(60-15)=-45\,\mathrm{cm}$。由 $\frac{1}{s_2}+\frac{1}{s_2'}=\frac{1}{-10}$ 得 $\frac{1}{s_2'}=-0.1+0.0222=-0.0778$，$s_2'\approx-12.9\,\mathrm{cm}$，即最终像在凹透镜前 $12.9\,\mathrm{cm}$ 处，为虚像。

    **3.** 液体中波长变为 $\lambda/n$，由 $\Delta x=D\lambda/d$ 知条纹间距缩小为原来的 $1/n$。光从空气进入液体时频率不变、波长变为 $\lambda/n$。（若光源本身浸入液体，则发光频率也不变。）

    **4.** 第一暗纹 $x_1=\frac{f\lambda}{a}=\frac{1\times600\times10^{-9}}{0.2\times10^{-3}}=3\,\mathrm{mm}$；中央明纹宽度 $2x_1=6\,\mathrm{mm}$。

## 相关页面

- 本区目录：[量子物理](../index.md)
- 后续：[量子论的起源：黑体辐射、光电效应与原子模型](origins.md)、[波粒二象性与不确定关系](wave-particle.md)、[薛定谔方程与一维定态问题](schrodinger.md)
- 测量视角：[物理量的测量与算符](measurement.md)

## 教材出处

教材：*量子物理*（2025 修订版讲义），第 1 章“光的特性”，PDF p.8–53。
