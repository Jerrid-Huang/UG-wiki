# 光的干涉

两列或多列光波在空间重叠时，若频率相同、振动方向不互相垂直且相位差稳定，叠加后会出现强弱相间的稳定分布，即光的干涉。本页从两波叠加的强度公式出发，建立相干条件与可见度，讨论分波前、分振幅两类实验装置，光场的空间与时间相干性，薄膜干涉、多光束干涉与典型干涉仪。

!!! tip "前置与后续"
    前置：[光的电磁理论与叠加](electromagnetic-waves.md)（复振幅、光程与半波损失）、[机械振动与波](../mechanics/oscillations.md)。后续：[光的衍射](diffraction.md)、[偏振与双折射](polarization.md)、[傅里叶变换光学与传递函数](fourier-optics.md)；量子物理导论中的光学概述见[光的特性](../quantum/light.md)。

## 1. 相干条件与两波叠加的强度

光场用复振幅 $\tilde E=Ae^{i\varphi}$ 描述，光强 $I=|\tilde E|^2$。两光波叠加时，决定干涉的是交叉项，而它取决于相位差是否稳定。

!!! abstract "定义 1.1（相干条件）"
    两列光波在同一场点形成稳定干涉图样，必须满足：(1) 频率相同；(2) 光矢量振动方向不互相垂直，即存在平行分量；(3) 相位差 $\Delta\varphi$ 不随时间变化。满足这三条的光波称为**相干光**。普通热光源来自大量原子彼此独立的随机自发辐射，波列短、相位无规，因而不同光源之间不相干。

!!! abstract "定理 1.1（两波叠加的光强）"
    两列频率相同、振动方向相同的单色光在某点叠加，光强分别为 $I_1,I_2$，相位差为 $\Delta\varphi$，合光强为

    $$I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi .$$

??? note "证明"
    **要证**：合振动的平均强度满足上式。
    **已知**：(1) $E_1=A_1\cos(\omega t+\varphi_1)$，$E_2=A_2\cos(\omega t+\varphi_2)$；(2) 探测器响应时间远大于 $2\pi/\omega$，测得的是时间平均值；(3) $I_i\propto\langle E_i^2\rangle\propto A_i^2/2$。
    **第一步**：将 $E=E_1+E_2$ 平方，$\langle\cos^2(\omega t+\varphi_i)\rangle=1/2$，交叉项 $\langle\cos(\omega t+\varphi_1)\cos(\omega t+\varphi_2)\rangle=\frac12\cos(\varphi_1-\varphi_2)$，和频项平均为零。
    **第二步**：按 $I\propto\langle E^2\rangle$ 归一化，交叉项给出 $2\sqrt{I_1I_2}\cos\Delta\varphi$，其中 $\Delta\varphi=\varphi_2-\varphi_1$。
    **结论**：$\Delta\varphi=2m\pi$ 时 $I_{\max}=(\sqrt{I_1}+\sqrt{I_2})^2$，$\Delta\varphi=(2m+1)\pi$ 时 $I_{\min}=(\sqrt{I_1}-\sqrt{I_2})^2$；两波反相且等强时完全相消。$\square$

定义**可见度**（衬比度）$\gamma=(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$。由上式，等强两波 $\gamma=1$；一般振幅比 $\rho=A_2/A_1$ 时 $\gamma=2\rho/(1+\rho^2)$，只有 $\rho=1$ 才能达到全对比。实验中还需两束光强尽量接近。

若两光振动方向夹角为 $\theta$，交叉项还要乘 $\cos\theta$；$\theta=90^\circ$ 时交叉项消失，两束正交偏振光不发生干涉，这正是偏振片能抑制或消除干涉的原因。频率不同或相位差随机变化时，交叉项时间平均为零，合强度退化为 $I=I_1+I_2$，称为**非相干叠加**；不同原子、不同波长和不同光源之间的叠加都属于此类。

由此得到实现干涉的两条途径：把同一波前（或同一束光）分成两部分，使它们满足频率、偏振与相位条件后再叠加。按分割方式不同，可分为分波前干涉与分振幅干涉；前者用波前的空间分离，后者用振幅的分割。

## 2. 分波前干涉

把同一波前的不同部分分出作为两个相干次源，称为**分波前干涉**。杨氏双孔实验是原型：单孔 $S$ 发出的球面波照到双孔 $S_1,S_2$，两孔初相位相同，在远处屏上相干叠加。

!!! abstract "定理 2.1（杨氏双孔干涉）"
    双孔间距为 $d$，屏距为 $D$，屏上坐标为 $x$ 的点在傍轴 $x\ll D$ 条件下有光程差 $\Delta l\approx dx/D$。亮纹、暗纹位置与条纹间距分别为

    $$x_m=m\frac{D\lambda}{d},\qquad x'_m=\left(m+\frac12\right)\frac{D\lambda}{d},\qquad \Delta x=\frac{D\lambda}{d},$$

    前者给出亮纹，后者给出暗纹。两孔等强时强度为 $I=4I_0\cos^2\left(\dfrac{\pi dx}{\lambda D}\right)$。

??? note "证明"
    **要证**：傍轴光程差 $\Delta l\approx dx/D$，并由此得到条纹位置与间距。
    **已知**：(1) $S_1,S_2$ 同相，间距 $d$；(2) $D\gg d,x$，两光线近似平行；(3) 光程差 $\Delta l=r_2-r_1$。
    **第一步**：$r_{2,1}^2=D^2+(x\pm d/2)^2$，相减得 $r_2^2-r_1^2=2dx$；因 $r_1+r_2\approx2D$，故 $\Delta l\approx dx/D$。
    **第二步**：由定理 1.1，亮纹满足 $\Delta l=m\lambda$，暗纹满足 $\Delta l=(m+\frac12)\lambda$，解出 $x$ 即得条纹位置，相邻亮纹之差为 $D\lambda/d$。
    **第三步**：代入 $\Delta\varphi=2\pi\Delta l/\lambda$ 与 $I_1=I_2=I_0$，得 $I=2I_0(1+\cos\Delta\varphi)=4I_0\cos^2(\pi dx/\lambda D)$。
    **结论**：条纹等间距，间距与 $d$ 成反比、与 $D\lambda$ 成正比；$d$ 过大时条纹过密而不可分辨。$\square$

白光照明时，除中央零级为白色外，各级亮纹因波长不同而错开成彩色；光谱宽度 $\Delta\lambda$ 限制可分辨的最高级次 $m_{\max}\approx\lambda/\Delta\lambda$，对应最大光程差 $\Delta l_{\max}\approx\lambda^2/\Delta\lambda$。

若缝光源 $S$ 沿平行于双孔连线的方向移动 $\delta s$，零级亮纹向相反方向移动 $\delta x=-(D/l)\delta s$（$l$ 为 $S$ 到双孔屏的距离），但条纹间距不变；在一条光路中插入厚 $h$、折射率 $n$ 的薄片，附加光程差 $(n-1)h$ 使条纹平移 $N=(n-1)h/\lambda$ 级。这两个关系常用于测量微小位移、膜厚与折射率。

其他分波前装置：菲涅耳双面镜（两镜夹角 $\alpha$，源距交线 $l$，虚源间距 $d\approx2l\alpha$）、菲涅耳双棱镜（顶角 $\alpha$，源距棱镜 $a$，$d\approx2a(n-1)\alpha$）、劳埃德镜（源距镜面 $h$，$d=2h$，反射光有半波损失，条纹与直射光互补）、对切透镜（把透镜切开后拉开，形成两个相干像点）。它们都可用等效双源间距代入定理 2.1。

两束光的重叠区处处可见条纹，因此分波前干涉属于**非定域干涉**；若用线光源或扩展光源，重叠区内的条纹可见度取决于光源宽度，必须限制光源大小。

实际双缝中每条缝都有有限宽度 $a$，缝间干涉因子还会被单缝衍射因子 $\operatorname{sinc}^2(\pi a x/\lambda D)$ 调制，故亮纹包络中心附近的级次最强、远离中心时迅速减弱（见[光的衍射](diffraction.md)）。

要看到条纹，通常需 $D\lambda/d$ 大于约 $0.1\,\mathrm{mm}$；例如 $d=1\,\mathrm{mm}$、$D=1\,\mathrm{m}$、$\lambda=500\,\mathrm{nm}$ 时 $\Delta x=0.5\,\mathrm{mm}$，增大 $d$ 会迅速使条纹过密。

实际光源有宽度 $b$。源上各点独立发光并各自形成一套条纹，彼此非相干叠加；当宽度达到临界值 $b_c=l\lambda/d$ 时，各套条纹彼此错开半个周期，可见度首次降为零。对均匀线光源，可见度随宽度按 $\gamma=|\sin u/u|$ 衰减，其中 $u=\pi bd/(\lambda l)$；这提示我们，扩展光源的相干范围是有限的，下一节将把它提炼为空间相干性。

## 3. 光场的空间与时间相干性

空间相干性问：给定的扩展光源照明的波前上，相距多远的两点仍可作为相干次源？对宽度 $b$、距离 $l$ 的均匀线光源，答案由上一节的可见度零点给出。

!!! abstract "命题 3.1（空间相干宽度）"
    宽度为 $b$ 的均匀扩展线光源，在场点距离 $l$ 处的横截面上，相距 $d$ 的两点能保持相干的条件为 $d<d_c$，其中

    $$d_c=\frac{l\lambda}{b}=\frac{\lambda}{\theta_s},\qquad \beta_c=\frac{d_c}{l}=\frac{\lambda}{b},\qquad b\beta_c\approx\lambda,$$

    $\theta_s=b/l$ 为光源的张角，$\beta_c$ 为相干孔径角。对直径为 $b$ 的圆形光源，相干面积是直径为 $1.22\,l\lambda/b$ 的圆。

??? note "推导"
    **目标**：由扩展光源的可见度零点求横向相干宽度 $d_c$。
    **已知**：(1) 线光源宽 $b$，各元光源强度为 $I_0\,dx'$ 且彼此不相干；(2) 源到场点距离 $l$，双孔间距 $d$；(3) 源点 $x'$ 产生的光程差为 $(d/l)x'+(d/D)x$。
    **第一步**：对 $x'\in[-b/2,b/2]$ 积分，$I=2I_0b[1+\frac{\sin u}{u}\cos(2\pi dx/\lambda D)]$，$u=\pi bd/(\lambda l)$。
    **第二步**：可见度 $\gamma=|\sin u/u|$，第一个零点满足 $u=\pi$，即 $bd/(\lambda l)=1$。
    **第三步**：把使可见度恰为零的孔距记为 $d_c$，得 $d_c=l\lambda/b$；除以 $l$ 即得相干孔径角 $\beta_c=\lambda/b$。
    **结论**：$d<d_c$ 的两点部分相干，$d\approx d_c$ 时完全不相干；增大光源宽度或减小波长都会压缩相干区域。$\square$

迈克耳孙测星干涉仪用这一原理：把两面可移动反射镜放到相距 $d$ 的位置，代替双孔；当 $d$ 增大到条纹刚消失时，由 $d_c=\lambda/\theta$（圆形星体取 $1.22\lambda/\theta$）求出恒星的角直径。对波长 $570\,\mathrm{nm}$、角直径 $2.3\times10^{-7}\,\mathrm{rad}$ 的星体，需要 $d\sim3\,\mathrm{m}$，这正是干涉测量能突破望远镜口径限制的原因。

相干面积的数量级为 $S_c\approx(\lambda/\theta_s)^2=(l\lambda/b)^2$；三维情形还可定义相干体积 $V_c=S_c\,l_c$。相干体积内的光波近似同相，可当作一个近似单色的点源使用。

更一般地，范西特–泽尼克定理指出，远场两点的复相干度等于扩展光源强度分布的傅里叶变换；因此光源越小、越接近圆对称，相干区域越宽。太阳的角直径约为 $0.5^\circ$，在 $\lambda=550\,\mathrm{nm}$ 下其横向相干宽度仅约 $70\,\mu\mathrm{m}$，故太阳光必须经针孔才适合做干涉实验。

时间相干性问：同一光源在不同时刻发出的光，经过不同延迟后仍能干涉吗？原子每次发光的波列有限长，相邻波列之间相位无规；只有光程差小于**相干长度**时，分出的两列波才来自同一波列。

!!! abstract "命题 3.2（时间相干性）"
    谱线宽度为 $\Delta\lambda$（中心波长 $\lambda$，频率宽度 $\Delta\nu$）的准单色光，其相干时间、相干长度与最大可分辨级次满足

    $$\tau_c\simeq\frac{1}{\Delta\nu},\qquad l_c=c\tau_c\simeq\frac{\lambda^2}{\Delta\lambda},\qquad m_{\max}\simeq\frac{\lambda}{\Delta\lambda},\qquad \Delta l_{\max}=l_c.$$

    对矩形谱线，可见度按 $\gamma=\left|\dfrac{\sin(\pi\Delta\nu\,t)}{\pi\Delta\nu\,t}\right|$ 随延迟 $t=\Delta l/c$ 衰减。

时间相干性源于非单色性，空间相干性源于光源的有限大小，二者彼此独立。激光器同时具有高空间相干性与高时间相干性；普通光源可在双孔前加针孔提高空间相干性、加滤光片提高时间相干性，但都要牺牲光强。

以钠灯为例，单条谱线宽约 $0.01\,\mathrm{nm}$，相干长度 $l_c\approx(589\,\mathrm{nm})^2/(0.01\,\mathrm{nm})\approx3.5\,\mathrm{cm}$；激光线宽可窄到 $10^{-6}\,\mathrm{nm}$ 甚至更小，相干长度可达数百米以上。白光含整个可见光谱，相干长度仅微米量级，所以只能在零光程差附近观察到彩色条纹。

## 4. 分振幅干涉：薄膜的等厚与等倾

分振幅干涉将同一束光的振幅分成两部分：薄膜上下表面的反射光、或干涉仪的分束板，都属此类。

!!! abstract "定理 4.1（薄膜反射光的光程差）"
    折射率为 $n$、厚度为 $t$ 的薄膜中，入射角 $\theta_i$ 对应的折射角为 $\theta_r$，上下表面反射光的光程差为

    $$\Delta l=2nt\cos\theta_r+\delta_{\mathrm h}=2t\sqrt{n^2-n_1^2\sin^2\theta_i}+\delta_{\mathrm h},$$

    其中 $n_1$ 为膜外介质折射率，$\delta_{\mathrm h}$ 为两反射面相位跃变不同带来的附加光程：若两反射面的相位跃变之差为 $\pi$，则 $\delta_{\mathrm h}=\lambda/2$，否则为 $0$。薄膜两侧为同种介质时总有 $\delta_{\mathrm h}=\lambda/2$；光从空气经 MgF$_2$ 镀到玻璃上时两界面跃变相同，$\delta_{\mathrm h}=0$。

??? note "证明"
    **要证**：几何光程差化为 $2nt\cos\theta_r$，并说明附加项来自反射相位跃变。
    **已知**：(1) 膜厚 $t$、折射率 $n$，膜外折射率 $n_1$；(2) 入射角 $\theta_i$、折射角 $\theta_r$，且 $n_1\sin\theta_i=n\sin\theta_r$；(3) 两反射光在膜外平行，几何光程差为 $n(AC+CB)-n_1AD$。
    **第一步**：几何关系 $AC=CB=t/\cos\theta_r$，$AB=2t\tan\theta_r$，$AD=AB\sin\theta_i$。
    **第二步**：代入并用折射定律：$\Delta l=2nt/\cos\theta_r-2n_1t\tan\theta_r\sin\theta_i=2nt/\cos\theta_r-2nt\sin^2\theta_r/\cos\theta_r=2nt\cos\theta_r$。
    **第三步**：比较两反射光的相位：由光疏到光密反射有 $\pi$ 跃变，由光密到光疏无跃变；两界面跃变相差 $\pi$ 时附加光程 $\lambda/2$，否则无附加项。
    **结论**：反射光程差为 $2nt\cos\theta_r+\delta_{\mathrm h}$；透射光没有反射跃变之差，其光程差少 $\lambda/2$，故透射与反射条纹互补。$\square$

**等倾干涉**：厚度均匀时 $\Delta l$ 只依赖入射倾角 $\theta_i$，同一倾角的光对应同一级条纹。以扩展光源和透镜观察时，条纹是在透镜焦面上的一系列同心圆环；亮环满足 $2nt\cos\theta_r+\delta_{\mathrm h}=m\lambda$，中心级次最高，向外递减。第 $N$ 个环（从中心数起）的角半径在傍轴下为 $\theta_N\approx\sqrt{nN\lambda/t}$（膜在空气中），相邻环的角间距随半径增大而减小，因此中心疏、边缘密。改用透射光观察，亮暗互补。

中心恰好为亮点时，中心级次 $m_0$ 最大；从中心向外第 $N$ 环满足 $2nt(1-\cos\theta_r^{(N)})=N\lambda$，傍轴下 $\theta_r^{(N)}\approx\sqrt{N\lambda/(nt)}$，膜外角半径 $\theta_N\approx\sqrt{nN\lambda/t}$。中心级次高、外围级次低，圆环中心疏、边缘密。

**等厚干涉**：平行光近垂直入射时 $\Delta l$ 只依赖厚度 $t$。楔形膜（楔角 $\alpha$）产生平行于棱边的直条纹，相邻亮纹的厚度差 $\lambda/(2n)$，表面上的条纹间距 $\Delta x=\lambda/(2n\alpha)$；用白色光时只在薄膜很薄处能看到彩色条纹。牛顿环是平凸透镜与平板玻璃间空气膜形成的等厚条纹：$t=r^2/(2R)$，反射光有 $\lambda/2$ 附加项，暗环半径 $r_m=\sqrt{mR\lambda}$（$m=0$ 为中心暗斑，$m=1,2,\dots$ 为环），亮环半径 $r_m=\sqrt{(m+\frac12)R\lambda}$（$m=0$ 起）；由 $r_{m+N}^2-r_m^2=NR\lambda$ 可测透镜曲率半径 $R$。

膜太厚时，不同波长同级条纹错开，加上谱线宽度限制，可见度会降为零；这就是白光只能在薄膜很薄处看到彩色条纹的原因。透射光的牛顿环中心是亮点（$t=0$ 时光程差为零），与反射光的中心暗斑互补。

等厚条纹可检验表面平整度：条纹弯曲或移动一个条纹间距对应厚度变化 $\lambda/2$；也可由条纹数测厚度 $t=N\lambda/(2n)$。增透膜利用薄膜干涉使反射相消：单层膜在正入射下取 $t=\lambda/(4n)$，且 $n=\sqrt{n_1n_2}$ 时反射可完全消除；实际 MgF$_2$ 的 $n=1.38$ 接近但略大于 $\sqrt{1.5}\approx1.22$，只能把反射降到约 $1.4\%$。增反膜则采用交替的高低折射率 $\lambda/4$ 层，利用多层反射同相叠加，反射率可接近 $100\%$，常用作激光腔镜。

单层膜的剩余反射率为 $R_{\min}=\left(\dfrac{n_0n_s-n^2}{n_0n_s+n^2}\right)^2$，当 $n=\sqrt{n_0n_s}$ 时为零；其中 $n_0,n_s$ 为膜两侧折射率。

薄膜上下表面的多次反射也会影响反射率；当单面反射率较大时，需要用多光束公式处理，而不能再只取前两束光。

扩展光源下，等倾条纹定域在无穷远（透镜焦面），等厚条纹定域在膜面附近；这源于空间相干性条件 $b\beta<\lambda$，$\beta=0$ 的定域中心对比度不受源宽影响。

## 5. 多光束干涉与法布里-珀罗

两光束干涉的条纹随相位差缓慢变化；若让许多束等幅、等相位差的光参与叠加，干涉峰将变得非常锐利，这就是多光束干涉的威力。

!!! abstract "定理 5.1（法布里-珀罗透射强度）"
    两块平行的部分反射面构成空气腔，间距 $t$、腔内折射率 $n$，单面光强反射率为 $R$。相邻透射光束的相位差为

    $$\delta=\frac{4\pi nt\cos\theta_r}{\lambda},$$

    忽略吸收时透射光强与反射光强为

    $$I_T=\frac{I_0}{1+F\sin^2(\delta/2)},\qquad I_R=I_0-I_T,\qquad F=\frac{4R}{(1-R)^2}.$$

??? note "推导"
    **目标**：对无穷多束透射光相干叠加，求出 $I_T$。
    **已知**：(1) 单面振幅反射系数模 $r$（$R=r^2$）、透射系数 $t,t'$，无吸收时 $tt'=1-R$；(2) 相邻透射光相位差 $\delta$；(3) 各透射光振幅依次为 $Att',Att'r^2e^{i\delta},Att'r^4e^{2i\delta},\dots$。
    **第一步**：等比级数求和 $\tilde E_T=Att'/(1-r^2e^{i\delta})$。
    **第二步**：$I_T=|\tilde E_T|^2=I_0(1-R)^2/[(1-R)^2+4R\sin^2(\delta/2)]$，这里用了 $|1-r^2e^{i\delta}|^2=(1-r^2)^2+4r^2\sin^2(\delta/2)$。
    **第三步**：分子分母同除 $(1-R)^2$，令 $F=4R/(1-R)^2$，得 $I_T=I_0/[1+F\sin^2(\delta/2)]$；由能量守恒 $I_R=I_0-I_T$。
    **结论**：$\delta=2m\pi$ 时透射极大、反射极小；$R$ 越大峰越锐，$R\to1$ 时透射谱趋近于一组极细的亮线。$\square$

透射峰的相位半高全宽为 $\Delta\delta=4/\sqrt F=2(1-R)/\sqrt R$；定义精细度 $\mathcal F=2\pi/\Delta\delta=\pi\sqrt R/(1-R)$。$\mathcal F$ 随 $R$ 增大迅速增大，$R=0.95$ 时约 $61$，$R=0.99$ 时约 $313$，因此法布里-珀罗腔的透射峰极窄。

当 $R$ 很小时 $F\ll1$，$I_T$ 的等倾图样退化为双光束余弦条纹；当 $R\to1$ 时，透射峰极窄，在等倾圆环上表现为极细的亮环，反射光则是亮背景上的细暗环。

正入射时 $\delta=2m\pi$ 给出 $2nt=m\lambda$，频率 $\nu_m=mc/(2nt)$；相邻纵模间隔（自由光谱范围）$\Delta\nu=c/(2nt)$，对应 $\Delta\lambda=\lambda^2/(2nt)$。峰宽 $\delta\nu=\Delta\nu/\mathcal F$，分辨本领 $\lambda/\delta\lambda=m\mathcal F$。标准具用固定间隔实现高分辨光谱与激光选模；法布里-珀罗结构也是窄带滤光片和激光谐振腔的原型。

自由光谱范围也可写成 $\Delta\lambda_{\mathrm{FSR}}=\lambda^2/(2nt)$，它与纵模间隔满足 $\Delta\nu_{\mathrm{FSR}}/\delta\nu=\mathcal F$；$t$ 越大，谱线越窄、分辨越高，但不重叠的波长范围越小，测量时必须兼顾。

## 6. 典型干涉仪

**迈克耳孙干涉仪**用与光轴成 $45^\circ$ 的分束板把光分成两臂，经 $M_1,M_2$ 反射后回到分束板叠加；补偿板使两路都穿过同样厚度的玻璃。两反射镜的虚像位于相距 $t$ 的平面，等价于厚度 $t$ 的空气膜：臂长差改变 $\Delta t$ 时，零级处移过的条纹数为 $N=2\Delta t/\lambda$，即 $\Delta t=N\lambda/2$。两镜严格垂直时看到等倾圆环，稍倾斜时看到等厚直条纹。

白光只在两臂光程差接近零时出现彩色条纹；补偿板使两路穿过等厚的玻璃，消除玻璃色散造成的附加程差，因此白光干涉必须使用补偿板。

迈克耳孙干涉仪可用于测长度与波长；在一个臂插入长为 $L$、折射率为 $n$ 的气室，光程差改变 $2(n-1)L$，数出移动条纹数即可测 $n$；钠黄双线 $\lambda$ 与 $\lambda+\Delta\lambda$ 使可见度随光程差周期变化，相邻最清晰（或最模糊）之间镜移动 $\Delta t=\lambda^2/(2\Delta\lambda)$，由此测波长差。

**马赫-曾德尔干涉仪**用两块分束板与两块反射镜构成矩形光路；两臂各只穿过样品一次，便于在一条臂中放置相位样品，两个输出端口互补，常用于干涉测量、相位成像和量子干涉演示。

与迈克耳孙仪不同，马赫-曾德尔仪的两臂彼此分离，样品只放在一个臂；调节两臂光程差可把相位差调到任意值，因而适合相位物体成像和量子干涉实验。

**傅里叶变换光谱仪**让迈克耳孙仪的动镜扫描光程差 $\Delta$，宽谱光源的探测器信号为 $I(\Delta)=\int_0^\infty S(\nu)[1+\cos(2\pi\nu\Delta/c)]\,d\nu$。去掉常数项后，随 $\Delta$ 变化的部分正是光谱 $S(\nu)$ 的傅里叶余弦变换；做逆变换即可由干涉图恢复光谱。它同时具有高通量与高波数精度，广泛用于红外光谱。

与色散型光谱仪相比，傅里叶变换光谱仪不用狭缝，通量高；其光谱分辨率由动镜最大行程 $\Delta_{\max}$ 决定，$\delta\nu\sim c/(2\Delta_{\max})$。

**干涉滤光片**在基底上镀法布里-珀罗型多层膜，只有满足 $2nt=m\lambda$ 的窄带光透射，带宽由腔镜反射率决定，用于荧光显微、天文观测和激光系统的选频。

迈克耳孙干涉仪也是引力波探测器的原型：千米级臂长与高功率激光、法布里-珀罗腔、隔振系统相结合，把臂长变化转换成干涉光强的变化，激光的高相干性为这种测量提供了基础。

## 例题

!!! example "例 2.1（双孔条纹与扩展光源）"
    双孔间距 $d=0.50\,\mathrm{mm}$，屏距 $D=1.0\,\mathrm{m}$，用 $\lambda=589.3\,\mathrm{nm}$ 的钠黄光照明。求：(1) 条纹间距与第三级亮纹位置；(2) 若用宽 $b=0.30\,\mathrm{mm}$ 的线光源，距双孔 $l=0.50\,\mathrm{m}$，条纹是否可见？可见度多大？

??? note "解答"
    (1) $\Delta x=D\lambda/d=1.0\times589.3\times10^{-9}/(0.50\times10^{-3})=1.18\,\mathrm{mm}$，第三级亮纹 $x_3=3\Delta x=3.54\,\mathrm{mm}$。
    (2) 临界宽度 $b_c=l\lambda/d=0.50\times589.3\times10^{-9}/(0.50\times10^{-3})=0.589\,\mathrm{mm}>b$，故仍可见。$u=\pi bd/(\lambda l)=\pi\times0.30\times10^{-3}\times0.50\times10^{-3}/(589.3\times10^{-9}\times0.50)\approx1.60$，$\gamma=|\sin1.60/1.60|\approx0.625$。

!!! example "例 4.1（牛顿环与增透膜）"
    平凸透镜曲率半径 $R=2.0\,\mathrm{m}$，凸面与平板玻璃接触，空气膜用 $\lambda=589.3\,\mathrm{nm}$ 垂直照明。求第 5 个暗环（$m=5$，不含中心暗斑）和第 3 个亮环的半径；中心为何是暗的？若在 $n_1=1.50$ 玻璃上镀 $n=1.38$ 的 MgF$_2$ 增透膜，为使 $\lambda'=550\,\mathrm{nm}$ 反射最弱，最小膜厚是多少？

??? note "解答"
    中心 $t=0$，反射光附加 $\lambda/2$，故中心为暗斑。暗环 $r_m=\sqrt{mR\lambda}$，$r_5=\sqrt{5\times2.0\times589.3\times10^{-9}}=2.43\,\mathrm{mm}$；亮环 $r_m=\sqrt{(m+\frac12)R\lambda}$，第 3 个亮环取 $m=2$，$r=\sqrt{2.5\times2.0\times589.3\times10^{-9}}=1.72\,\mathrm{mm}$。
    对 MgF$_2$ 膜，上、下界面反射都有 $\pi$ 跃变（空气低于膜、膜低于玻璃），相对附加光程为零，反射最弱要求 $2nt=\lambda'/2$，最小 $t=\lambda'/(4n)=550/(4\times1.38)\,\mathrm{nm}\approx99.6\,\mathrm{nm}$。由于 $n=1.38\ne\sqrt{1.5}\approx1.22$，两束反射振幅不相等，反射率只能降到约 $1.4\%$。

!!! example "例 5.1（法布里-珀罗标准具）"
    空气隙长 $t=5.0\,\mathrm{mm}$ 的法布里-珀罗标准具，单面反射率 $R=0.95$，用 $\lambda=589.3\,\mathrm{nm}$ 光正入射。求精细度系数 $F$、精细度 $\mathcal F$、自由光谱范围、透射峰宽与分辨本领。

??? note "解答"
    $F=4R/(1-R)^2=4\times0.95/0.05^2=1520$，$\mathcal F=\pi\sqrt R/(1-R)\approx61$。
    自由光谱范围 $\Delta\nu=c/(2t)=3.0\times10^8/0.010=3.0\times10^{10}\,\mathrm{Hz}=30\,\mathrm{GHz}$，对应 $\Delta\lambda=\lambda^2/(2t)=3.47\times10^{-11}\,\mathrm{m}=0.0347\,\mathrm{nm}$。
    峰宽 $\delta\lambda=\Delta\lambda/\mathcal F\approx5.7\times10^{-4}\,\mathrm{nm}$（约 $0.57\,\mathrm{pm}$）；级次 $m=2t/\lambda\approx1.70\times10^4$，分辨本领 $\lambda/\delta\lambda\approx1.04\times10^6$。

## 习题

1. 双缝间距 $d=0.40\,\mathrm{mm}$，屏距 $D=1.5\,\mathrm{m}$，$\lambda=500\,\mathrm{nm}$；线光源宽 $b=0.20\,\mathrm{mm}$，距双缝 $l=0.30\,\mathrm{m}$。求条纹间距、光源临界宽度及可见度。
2. 玻璃楔（$n=1.50$）的楔角 $\alpha=1.0\times10^{-4}\,\mathrm{rad}$，$\lambda=600\,\mathrm{nm}$ 垂直照明，求表面条纹间距与 $2.0\,\mathrm{cm}$ 长度内的条纹数。
3. 迈克耳孙干涉仪用钠黄双线照明，移动一臂时在相继两次可见度极小之间移过 $982$ 条条纹，平均波长 $589.3\,\mathrm{nm}$。求反射镜移动距离与两谱线波长差。

??? note "习题答案"
    **1.** $\Delta x=D\lambda/d=1.5\times500\times10^{-9}/(0.40\times10^{-3})=1.88\,\mathrm{mm}$；临界宽度 $b_c=l\lambda/d=0.30\times500\times10^{-9}/(0.40\times10^{-3})=0.375\,\mathrm{mm}$；$u=\pi bd/(\lambda l)=\pi\times0.20\times10^{-3}\times0.40\times10^{-3}/(500\times10^{-9}\times0.30)\approx1.68$，$\gamma=|\sin1.68/1.68|\approx0.59$。
    **2.** $\Delta x=\lambda/(2n\alpha)=600\times10^{-9}/(2\times1.50\times1.0\times10^{-4})=2.0\,\mathrm{mm}$；$N=L/\Delta x=20\,\mathrm{mm}/2.0\,\mathrm{mm}=10$。
    **3.** $\Delta t=N\lambda/2=982\times589.3\times10^{-9}/2=2.89\times10^{-4}\,\mathrm{m}=0.289\,\mathrm{mm}$；$\Delta\lambda=\lambda^2/(2\Delta t)\approx0.60\,\mathrm{nm}$（或 $\lambda/N$）。

## 相关页面

- 本区目录：[光学](index.md)
- 前置与基础：[光的电磁理论与叠加](electromagnetic-waves.md)、[机械振动与波](../mechanics/oscillations.md)
- 后续：[光的衍射](diffraction.md)、[偏振与双折射](polarization.md)、[傅里叶变换光学与传递函数](fourier-optics.md)、[激光与光的量子性](lasers-quantum-light.md)
- 其他视角：[光的特性](../quantum/light.md)、[原子物理中的光谱](../quantum/atomic-physics.md)
