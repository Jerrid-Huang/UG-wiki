# 光的特性：几何光学、干涉、衍射与偏振

光既表现出直线传播、成像等几何规律，又在干涉、衍射与偏振中显出波动本性；“光是什么”的粒子说与波动说之争，正是量子论起源的直接背景。本页按“实验事实 → 经典模型 → 近似边界”的顺序，依次给出几何光学的费马原理、光波叠加与杨氏双缝干涉、单缝衍射和偏振的核心结论。

!!! tip "前置与后续"
    前置：高中物理的反射、折射定律与简谐振动；[光学](../optics/index.md) 中的几何光学与波动光学基础。
    后续：[量子论的起源：黑体辐射、光电效应与原子模型](origins.md) 与 [波粒二象性与不确定关系](wave-particle.md)。

## 1. 光是什么：粒子说与波动说

17 世纪，围绕“光是什么”形成了两种对立理论。记介质 1、2 中的光速为 $v_1,v_2$，入射角与折射角为 $\theta_1,\theta_2$（均自界面法线量起）。**微粒说**（corpuscular theory）由牛顿和笛卡尔倡导：光由高速微粒组成，在界面弹性散射给出入射角等于反射角；进入光密介质时受法向力、切向速度不变，于是 $v_1\sin\theta_1=v_2\sin\theta_2$，预言光密介质中光速更大。**波动说**（wave theory）由惠更斯和胡克倡导：惠更斯于 1690 年提出，波阵面上每一点都是发射次波的波源，次波面的包络就是新的波阵面；同一构造导出 $\sin\theta_1/v_1=\sin\theta_2/v_2$，预言光密介质中光速更小。

两说都能解释反射、折射与直线传播，却给出相反的光速预言。1801 年杨氏用双缝实验测出光波长，1808 年马吕斯发现反射光的偏振，1818 年菲涅耳用次波相干叠加解释衍射；1850 年傅科与斐佐直接测得水中光速小于空气中，波动说获胜。1864 年麦克斯韦建立电磁理论，确认光是电磁波。

现代物理认为，光的基本理论是量子电动力学（quantum electrodynamics，QED）。量子效应可忽略时，用经典电磁场处理干涉、衍射与偏振，即波动光学；装置尺度远大于波长时用光线近似，即几何光学。二者都是量子光学的近似，这一边界也是本页讨论波动光学的出发点。

## 2. 几何光学与费马原理

在短波极限 $\lambda\to0$（装置尺度远大于波长）下，光沿光线传播。光程把不同介质中的传播时间换算成真空中的距离，费马原理据此统一给出反射与折射定律。

!!! abstract "定义 2.1（光程与费马原理）"
    设真空光速为 $c$，光在折射率为 $n$ 的介质中速度为 $v$，则 $n=c/v$。**光程**（optical path length）为

    $$l=\int_A^B n\,ds,\qquad n=\frac{c}{v},$$

    即同一时间内光在真空中走过的距离。**费马原理**（Fermat principle）断言：光线从空间一点 $A$ 传播到另一点 $B$，沿所需时间为驻值的路径传播，即 $\delta t=0$，等价地 $\delta l=0$。驻值可为极小、极大或常数；对成像系统，这要求物点到像点各条光线的光程相等。

!!! abstract "命题 2.1（折射定律）"
    两种介质的折射率分别为 $n_1=c/v_1$、$n_2=c/v_2$，分界面为平面。光由介质 1 中的点 $A$ 经界面上点 $C$ 射入介质 2 中的点 $B$，入射角 $\theta_1$ 与折射角 $\theta_2$ 均自界面法线量起。若光沿费马原理所要求的路径 $A\to C\to B$ 传播（$t$ 取驻值），则

    $$n_1\sin\theta_1=n_2\sin\theta_2 .$$

??? note "证明"
    **要证**：驻值条件 $t'(x)=0$ 给出 $\sin\theta_1/v_1=\sin\theta_2/v_2$，即 $n_1\sin\theta_1=n_2\sin\theta_2$。

    取界面为 $x$ 轴，$A$、$B$ 到界面的距离分别为 $h_1,h_2$，水平距离为 $w$，折射点横坐标为 $x$，则总时间为

    $$t(x)=\frac{\sqrt{h_1^2+x^2}}{v_1}+\frac{\sqrt{h_2^2+(w-x)^2}}{v_2}.$$

    由 $t'(x)=0$ 得

    $$\frac{x}{v_1\sqrt{h_1^2+x^2}}=\frac{w-x}{v_2\sqrt{h_2^2+(w-x)^2}}.$$

    左、右两比值分别是 $\sin\theta_1$ 与 $\sin\theta_2$，故 $\sin\theta_1/v_1=\sin\theta_2/v_2$，乘以 $c$ 即得折射定律。

    **结论**：$n_1\sin\theta_1=n_2\sin\theta_2$。 $\square$

!!! abstract "定理 2.1（薄透镜成像公式）"
    薄透镜两侧折射率相同，物方焦距与像方焦距相等，记为 $f$。物距 $s$、像距 $s'$ 均自主平面量起，实物与实像取正，虚物与虚像取负；在近轴近似下

    $$\frac1s+\frac1{s'}=\frac1f .$$

    焦距的倒数 $\Phi=1/f$ 称为**焦度**（optical power），单位为 $\mathrm{m^{-1}}$；$f>0$ 的透镜会聚光线，称凸透镜，$f<0$ 的透镜发散光线，称凹透镜。

??? note "推导"
    **目标**：在薄透镜近轴近似下推出 $\frac1s+\frac1{s'}=\frac1f$。

    平行光轴的光线经透镜后过像方焦点，过光心的光线方向不变。设物高为 $h$、像高为 $h'$，由相似三角形（取长度绝对值）得 $h'/h=s'/s$ 与 $h'/h=(s'-f)/f$，消去 $h'/h$ 得 $s'/s=(s'-f)/f$，整理即得成像公式。

    **结论**：近轴薄透镜满足 $\frac1s+\frac1{s'}=\frac1f$。 $\square$

## 3. 光的叠加与干涉：相干条件与杨氏双缝

两束或两束以上的光波叠加后产生稳定、不均匀光强分布（明暗或彩色条纹）的现象称为**干涉**（interference）。频率不同或相位差随机漂移时，交叉项的时间平均为零，合成光强等于两列光强之和；要形成稳定条纹，必须明确光的可测量量并满足相干条件。

!!! abstract "定义 3.1（光矢量与光强）"
    光波是电磁波，电场分量使介质中的电荷受迫振动，是人眼视觉、感光与光电效应的主要起因，故称电场强度矢量为**光矢量**（light vector）。沿 $z$ 轴传播的单色平面波可写为

    $$E=E_0\cos(\omega t-kz+\varphi_0),\qquad k=\frac{2\pi}{\lambda},$$

    其中 $E_0$ 为振幅，$\omega=2\pi\nu$ 为角频率（$\nu$ 为频率），$\lambda$ 为波长，$\varphi_0$ 为初相位。**光强**（intensity）定义为单位时间通过单位垂直面积的平均能流；在同一介质中只比较相对强弱时取 $I=\langle E^2\rangle=\frac12E_0^2$。引入复振幅 $\tilde E_0=E_0e^{i(kz-\varphi_0)}$ 后叠加化为复数加法，并记 $I=|\tilde E_0|^2$（略去常数 $\frac12$）；光的频率约 $10^{14}\,\mathrm{Hz}$，远高于探测器响应，实际测得的是时间平均值。

线性介质中麦克斯韦方程组是线性的，因此光波满足**叠加原理**（superposition principle）：多列光波在重叠区的光矢量等于各列光矢量之和。这是干涉、衍射与偏振的共同基础。

!!! abstract "命题 3.1（两束相干光叠加的光强）"
    两列同频率、振动方向相同、相位差恒为 $\delta=\varphi_1-\varphi_2$ 的光波在某点叠加，单独到达该点时的光强分别为 $I_1,I_2$（按定义 3.1 取时间平均值），则

    $$I=I_1+I_2+2\sqrt{I_1I_2}\cos\delta .$$

??? note "证明"
    **要证**：两列同频同振向光波叠加后的光强为 $I=I_1+I_2+2\sqrt{I_1I_2}\cos\delta$。

    在考察点记两列波的复振幅为 $\tilde E_{0i}=E_{0i}e^{-i\varphi_i}$（略去 $\frac12$ 与空间因子），则 $|\tilde E_{0i}|^2=I_i$，合成复振幅 $\tilde E=\tilde E_{01}+\tilde E_{02}$。取模平方得

    $$I=|\tilde E|^2=|\tilde E_{01}|^2+|\tilde E_{02}|^2+\tilde E_{01}^*\tilde E_{02}+\tilde E_{01}\tilde E_{02}^*.$$

    交叉项等于 $2E_{01}E_{02}\cos(\varphi_1-\varphi_2)=2\sqrt{I_1I_2}\cos\delta$。

    **结论**：$I=I_1+I_2+2\sqrt{I_1I_2}\cos\delta$。 $\square$

!!! abstract "定义 3.2（相干条件）"
    两列光波产生稳定干涉的必要条件称为**相干条件**（coherence condition）：

    1. 频率相同；
    2. 电场分量相互平行；
    3. 相位差恒定。

    满足相干条件的光称为**相干光**（coherent light）。普通光源的原子独立、随机发光，波列持续时间不超过 $10^{-8}\,\mathrm{s}$，故须把同一原子同一次发光的波列分成两束再叠加，才能获得相干光。

对同频同振向的相干光，相位差与光程差 $\Delta L=n_2r_2-n_1r_1$ 的关系为 $\delta=\frac{2\pi}{\lambda_0}\Delta L$（初相位差为零），其中 $\lambda_0$ 为真空波长，$r_i$ 为两束光到考察点的几何路程。于是

$$\Delta L=\begin{cases}m\lambda_0, & \text{干涉极大},\\ (m+\tfrac12)\lambda_0, & \text{干涉极小},\end{cases}\qquad m\in\mathbb Z .$$

条纹清晰度用**反衬度**（visibility）$\gamma=\frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}}$ 描述，$0\le\gamma\le1$；两束单色相干光有 $\gamma=\frac{2\sqrt{I_1I_2}}{I_1+I_2}$，等光强时 $\gamma=1$。

!!! abstract "定理 3.1（杨氏双缝干涉）"
    双缝间距为 $d$，缝到屏的垂直距离为 $D$，且 $d\ll D$、$x\ll D$。屏上坐标为 $x$ 处的光程差 $\Delta L\approx\frac dD x$，第 $m$ 级干涉极大的位置为

    $$x_m=m\frac{D\lambda_0}{d},\qquad m=0,\pm1,\pm2,\cdots$$

    相邻明（暗）纹的间距为 $\Delta x=\frac{D\lambda_0}{d}$。设单缝单独到达屏点的光强为 $I_0$，屏上光强分布为

    $$I(x)=4I_0\cos^2\left(\frac{\pi d}{\lambda_0D}x\right).$$

??? note "推导"
    **目标**：由远场光程差 $\Delta L\approx\frac dD x$ 得到 $x_m$、$\Delta x$ 与屏上光强分布 $I(x)$。

    由几何关系 $r_{1,2}=\sqrt{D^2+(x\mp\frac d2)^2}$，因 $d,x\ll D$ 作一阶展开

    $$r_2-r_1\approx\frac{1}{2D}\left[\left(x+\frac d2\right)^2-\left(x-\frac d2\right)^2\right]=\frac{dx}{D}.$$

    代入极大条件 $\Delta L=m\lambda_0$ 得 $x_m=mD\lambda_0/d$，相邻极大之差即 $\Delta x=D\lambda_0/d$。

    两缝到屏点的相位差 $\delta=\frac{2\pi}{\lambda_0}\Delta L=\frac{2\pi dx}{\lambda_0D}$，合成复振幅 $\tilde E=\tilde E_0(1+e^{-i\delta})$，故 $I=2I_0(1+\cos\delta)=4I_0\cos^2\frac\delta2$。

    **结论**：$x_m=m\frac{D\lambda_0}{d}$，$\Delta x=\frac{D\lambda_0}{d}$，$I(x)=4I_0\cos^2\left(\frac{\pi d}{\lambda_0D}x\right)$。 $\square$

## 4. 光的衍射：惠更斯–菲涅耳原理与单缝

光遇到障碍物偏离直线传播、绕入几何阴影区的现象称为**衍射**（diffraction）。惠更斯原理只给出次波面的包络，无法说明光强分布；菲涅耳于 1818 年补充“次波相干叠加”：波前 $\Sigma$ 上任一面元都是次波源，场点 $P$ 的复振幅为全部次波在该点的相干叠加。入射光与衍射光均为平行光的特例称为**夫琅和费衍射**（Fraunhofer diffraction），否则称为菲涅耳衍射。

!!! abstract "定理 4.1（单缝夫琅和费衍射）"
    宽为 $a$ 的单缝被波长 $\lambda$ 的平行光垂直照射，在远场衍射角 $\theta$ 处的光强为

    $$I=I_0\,\mathrm{sinc}^2\alpha,\qquad \alpha=\frac{\pi a}{\lambda}\sin\theta,$$

    其中 $\mathrm{sinc}\,x=\frac{\sin x}{x}$（$x=0$ 时取 $1$），$I_0$ 为中央（$\theta=0$）光强。暗纹满足 $a\sin\theta=m\lambda$（$m=\pm1,\pm2,\cdots$），零级亮斑的半角宽为 $\Delta\theta=\frac{\lambda}{a}$。

??? note "推导"
    **目标**：把缝内全部次波按相位差相加，算出 $\tilde E\propto a\sin\alpha/\alpha$，再取模平方得 $I=I_0\,\mathrm{sinc}^2\alpha$，并读出暗纹条件与零级亮斑半角宽。

    把单缝分成宽为 $dx'$ 的细条，$x'$ 处的细条与中心细条在 $\theta$ 方向的光程差为 $x'\sin\theta$，相位差为 $\frac{2\pi}{\lambda}x'\sin\theta$。总复振幅

    $$\tilde E\propto\int_{-a/2}^{a/2}e^{-i\frac{2\pi}{\lambda}x'\sin\theta}dx'=a\,\frac{\sin\alpha}{\alpha},\qquad \alpha=\frac{\pi a}{\lambda}\sin\theta .$$

    取模平方得 $I=I_0\,\mathrm{sinc}^2\alpha$。令 $\alpha=m\pi$ 得 $a\sin\theta=m\lambda$；零级亮斑从 $\theta=0$ 延伸到第一暗纹 $\theta=\lambda/a$，故半角宽为 $\lambda/a$。

    **结论**：$I=I_0\,\mathrm{sinc}^2\alpha$，暗纹 $a\sin\theta=m\lambda$，半角宽 $\Delta\theta=\lambda/a$。 $\square$

缝宽 $a$ 越小、波长 $\lambda$ 越大，衍射斑越宽。$a\to\infty$ 或 $\lambda\to0$ 时 $\Delta\theta\to0$，衍射效应消失，这正是“几何光学是波动光学的短波极限”的含义。

## 5. 光的偏振：马吕斯定律与布儒斯特角

光是横波，光矢量垂直于传播方向；其端点在垂直传播方向的平面内描出的轨迹称为**偏振**（polarization）。按轨迹分为线偏振光、圆偏振光与椭圆偏振光；大量原子随机发光给出**自然光**（natural light），介于自然光与线偏振光之间的是**部分偏振光**（partially polarized light）。

自然光可分解为两个振幅相等、振动方向垂直、相位差不固定的线偏振光。以 $I_{\max}$、$I_{\min}$ 表示部分偏振光在某个方向上可能出现的最大与最小光强，定义**偏振度**（degree of polarization）

$$P=\frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}},\qquad 0\le P\le1 .$$

自然光 $P=0$，线偏振光 $P=1$。偏振片允许透过的光矢量方向称为**透振方向**；作为起偏器时，它把自然光变为强度减半的线偏振光，作为检偏器时可鉴别入射光的偏振态。

!!! abstract "定理 5.1（马吕斯定律）"
    强度为 $I_0$ 的线偏振光通过透振方向与光振动方向成 $\alpha$ 角的偏振片后，出射光强为

    $$I=I_0\cos^2\alpha .$$

    该定律只对线偏振入射成立；自然光过起偏器后强度先减半。当 $\alpha=90^\circ$ 时 $I=0$，称为**消光**（extinction）。

??? note "证明"
    **要证**：线偏振光通过偏振片后光强变为 $I_0\cos^2\alpha$。

    偏振片只通过沿透振方向的光矢量分量，其振幅为 $E_0\cos\alpha$；光强正比于振幅平方，故 $I\propto E_0^2\cos^2\alpha=I_0\cos^2\alpha$。当 $\alpha=90^\circ$ 时分量为零，出现消光。

    **结论**：$I=I_0\cos^2\alpha$。 $\square$

自然光在两种各向同性介质的分界面上反射、折射时，反射光中垂直于入射面的振动占优，折射光中平行于入射面的振动占优。当入射角满足 $\tan\theta_b=n_2/n_1$ 时，反射光成为振动方向垂直于入射面的线偏振光，该角称为**布儒斯特角**（Brewster angle）。

!!! abstract "命题 5.1（反射光的完全偏振）"
    光由折射率 $n_1$ 的介质入射到折射率 $n_2$ 的介质，入射角 $\theta_1$、折射角 $\theta_2$ 均自界面法线量起；$p$、$s$ 分别指振动平行于、垂直于入射面的分量。当 $\theta_1$ 等于布儒斯特角 $\theta_b=\arctan(n_2/n_1)$ 时，反射光的 $p$ 分量为零，反射光成为纯 $s$ 偏振光，且此时 $\theta_b+\theta_2=90^\circ$。

??? note "证明"
    **要证**：$\theta_1+\theta_2=90^\circ$ 时 $p$ 分量反射系数为零、反射光只剩 $s$ 分量；再结合折射定律得 $\tan\theta_b=n_2/n_1$。

    把光矢量分解为平行入射面的 $p$ 分量与垂直入射面的 $s$ 分量。由菲涅耳公式，$p$ 分量的反射系数正比于 $\frac{\tan(\theta_1-\theta_2)}{\tan(\theta_1+\theta_2)}$；当 $\theta_1+\theta_2=90^\circ$ 时该比值为零，$p$ 分量完全不反射，只剩 $s$ 分量，故反射光为线偏振光。

    由折射定律 $n_1\sin\theta_b=n_2\sin\theta_2$ 与 $\theta_b+\theta_2=90^\circ$ 得 $n_1\sin\theta_b=n_2\cos\theta_b$，即 $\tan\theta_b=n_2/n_1$。此时反射线与折射线互相垂直。

    **结论**：$\theta_b+\theta_2=90^\circ$，反射光为纯 $s$ 偏振，且 $\theta_b=\arctan(n_2/n_1)$。 $\square$

## 例题

!!! example "例 6.1（双缝干涉的数值估算）"
    双缝到屏的距离 $D=1\,\mathrm{m}$，用波长 $\lambda_0=589.3\,\mathrm{nm}$ 的钠黄光照明。若人眼可分辨的最小条纹间隔为 $0.15\,\mathrm{mm}$，双缝间距最大为多少？

??? note "解答"
    **解**：由定理 3.1 的条纹间距 $\Delta x=D\lambda_0/d$ 得

    $$d=\frac{D\lambda_0}{\Delta x}=\frac{1\times589.3\times10^{-9}}{0.15\times10^{-3}}\approx3.93\times10^{-3}\,\mathrm{m}=3.93\,\mathrm{mm}.$$

    故双缝间距不得超过约 $3.9\,\mathrm{mm}$，否则条纹过密、无法分辨。

!!! example "例 6.2（三偏振片与自然光）"
    强度为 $I_0$ 的自然光依次通过三个共轴偏振片，第一片与第二片透振方向的夹角为 $\alpha$，第三片与第一片垂直。求出射光强。

??? note "解答"
    **解**：自然光通过第一片后强度减半为 $I_0/2$，成为线偏振光；由定理 5.1，通过第二片后为 $I_1=\frac{I_0}{2}\cos^2\alpha$；第三片与第二片夹角为 $90^\circ-\alpha$，故

    $$I=\frac{I_0}{2}\cos^2\alpha\cos^2(90^\circ-\alpha)=\frac{I_0}{8}\sin^2 2\alpha .$$

    当 $\alpha=45^\circ$ 时 $I=I_0/8$；当 $\alpha=0^\circ$ 或 $90^\circ$ 时 $I=0$。

## 习题

1. 波长 $600\,\mathrm{nm}$ 的平行光垂直照射宽 $0.2\,\mathrm{mm}$ 的单缝，缝后透镜焦距 $1\,\mathrm{m}$。求第一暗纹到中央的距离与中央明纹的宽度。
2. 在杨氏双缝实验中，若把整个装置浸入折射率为 $n$ 的液体中，条纹间距如何变化？若光从空气进入液体，波长与频率各如何变化？

??? note "习题答案"
    **1.** 由定理 4.1 的暗纹条件 $a\sin\theta=m\lambda$，第一暗纹 $\theta_1\approx\lambda/a$，且屏在透镜焦平面，故

    $$x_1=f\theta_1=\frac{f\lambda}{a}=\frac{1\times600\times10^{-9}}{0.2\times10^{-3}}\,\mathrm{m}=3\,\mathrm{mm}.$$

    中央明纹宽度为 $2x_1=6\,\mathrm{mm}$。

    **2.** 液体中光波长变为 $\lambda/n$，由定理 3.1 的 $\Delta x=D\lambda_0/d$ 知条纹间距缩小为原来的 $1/n$。光从空气进入液体时频率不变、波长变为 $\lambda/n$。

## 相关页面

- 本区目录：[量子物理](index.md)
- 后续：[薛定谔方程与一维定态问题](schrodinger.md)：本页的波动图像在物质波与定态问题中推广。
- 延伸：[物理量的测量与算符](measurement.md)：从经典波的相干叠加过渡到量子测量与算符形式。
