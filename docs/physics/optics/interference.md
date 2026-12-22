# 光的干涉

两列或多列光波在空间重叠时，若频率相同、光矢量存在平行分量且相位差稳定，叠加后形成稳定的强弱分布，即光的干涉。本页从复振幅叠加出发，建立相干条件与可见度，再讨论分波前、分振幅装置，空间与时间相干性，薄膜与多光束干涉，最后归结到典型干涉仪。干涉与衍射、偏振共用复振幅语言，本页关注装置与可测量。

!!! tip "前置与后续"
    前置：复振幅、光程与半波损失，见[光的电磁理论与叠加](electromagnetic-waves.md)；简谐振动与波的叠加，见[小振动与简正模](../mechanics/oscillations.md)。后续：相干叠加在[光的衍射](diffraction.md)、[偏振与双折射](polarization.md)与[傅里叶变换光学与传递函数](fourier-optics.md)中展开；量子物理导论中的光学概览见[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)。本区入口见[光学](index.md)。

## 1. 相干条件与两波叠加的强度

光场用复振幅 $\tilde E=Ae^{i\varphi}$（$A$ 为振幅、$\varphi$ 为相位）描述；探测器响应时间远大于光周期，记录时间平均光强，取相对单位 $I=\tilde E^*\tilde E=A^2$。两波叠加时，强度中的交叉项能否保留取决于相位差是否稳定；叠加原理见[光的电磁理论与叠加](electromagnetic-waves.md)第 3 节。

!!! abstract "定义 1.1（相干条件）"
    两列光波在同一场点形成稳定干涉图样须满足：(1) 频率相同；(2) 光矢量存在平行分量（振动方向不互相垂直）；(3) 相位差 $\Delta\varphi=\varphi_2-\varphi_1$ 不随时间变化。满足三条的光称相干光；普通热光源波列短、相位无规，不同光源及同一热光源不同部分之间通常不相干。

!!! abstract "定理 1.1（两波叠加的光强）"
    两列频率相同、振动方向相同的单色光叠加，光强分别为 $I_1,I_2$，相位差为 $\Delta\varphi$，合光强为

    $$I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi .$$

    $\Delta\varphi=2m\pi$ 时 $I_{\max}=(\sqrt{I_1}+\sqrt{I_2})^2$，$\Delta\varphi=(2m+1)\pi$ 时 $I_{\min}=(\sqrt{I_1}-\sqrt{I_2})^2$（$m$ 为整数）。

??? note "证明"
    **要证**：合振动的平均强度满足 $I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi$。

    **已知**：$E_i=A_i\cos(\omega t+\varphi_i)$，探测器测得时间平均，且按 $I_i\propto\langle E_i^2\rangle$ 取相对单位。

    **第一步**：$E=E_1+E_2$，$\langle\cos^2(\omega t+\varphi_i)\rangle=1/2$，交叉项 $\langle\cos(\omega t+\varphi_1)\cos(\omega t+\varphi_2)\rangle=\frac12\cos\Delta\varphi$，和频项平均为零。

    **第二步**：按 $I\propto\langle E^2\rangle$ 归一化，交叉项贡献 $2\sqrt{I_1I_2}\cos\Delta\varphi$，其中 $\Delta\varphi=\varphi_2-\varphi_1$。

    **结论**：$\Delta\varphi=2m\pi$ 取极大，$(2m+1)\pi$ 取极小，等强反相时完全相消。$\square$

交叉项决定干涉图样，其幅度与相位差分别由可见度与条纹位置体现。

!!! abstract "定义 1.2（可见度与非相干叠加）"
    两束相干光叠加所成条纹的可见度（衬比度）为 $\gamma=(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$。等强两波 $\gamma=1$；振幅比 $\rho=A_2/A_1$ 时 $\gamma=2\rho/(1+\rho^2)$，仅 $\rho=1$ 达全对比。两光振动方向夹角为 $\theta$ 时交叉项乘 $\cos\theta$，$\theta=90^\circ$ 时正交偏振光不干涉。频率不同或相位差随机变化时交叉项时间平均为零，$I=I_1+I_2$，称非相干叠加。

于是实现干涉的途径是把同一波前或同一束光分成两部分，使它们满足频率、偏振与相位条件后再叠加；按分割方式分为分波前干涉与分振幅干涉。

## 2. 分波前干涉

分波前干涉把同一波前的不同部分分出，作为两个初相位相同的相干次源。杨氏双孔是原型：单孔 $S$ 发出的球面波照到双孔 $S_1,S_2$，两孔成为同相次源并在远处屏上叠加。先求条纹位置与间距，再看光源、缝宽与装置变体带来的限制。

!!! abstract "定理 2.1（杨氏双孔干涉）"
    双孔间距为 $d$，屏距为 $D$，两孔初相位相同，单色光波长为 $\lambda$；屏上坐标为 $x$ 的点在 $d,x\ll D$ 下有光程差 $\Delta l\approx dx/D$。亮纹、暗纹位置与条纹间距分别为

    $$x_m=m\frac{D\lambda}{d},\qquad x'_m=\left(m+\frac12\right)\frac{D\lambda}{d},\qquad \Delta x=\frac{D\lambda}{d},$$

    $m$ 为整数；两孔等强、每孔光强为 $I_0$ 时 $I=4I_0\cos^2(\pi dx/\lambda D)$。

??? note "证明"
    **要证**：在 $d,x\ll D$ 下 $\Delta l\approx dx/D$，并由此得到条纹位置与间距。

    **已知**：$S_1,S_2$ 同相、间距 $d$；$D\gg d,x$；$\Delta l=r_2-r_1$，$r_1,r_2$ 为两孔到屏上点的距离。

    **第一步**：$r_{2,1}^2=D^2+(x\pm d/2)^2$，$r_2^2-r_1^2=2dx$，$r_1+r_2\approx2D$，故 $\Delta l\approx dx/D$。

    **第二步**：由定理 1.1，亮纹 $\Delta l=m\lambda$，暗纹 $\Delta l=(m+\frac12)\lambda$，得条纹位置与间距 $D\lambda/d$。

    **第三步**：$\Delta\varphi=2\pi\Delta l/\lambda$、$I_1=I_2=I_0$，得 $I=2I_0(1+\cos\Delta\varphi)=4I_0\cos^2(\pi dx/\lambda D)$。

    **结论**：条纹等间距；$d$ 过大时条纹过密而不可分辨。$\square$

白光除中央零级为白色外，各级亮纹因波长不同错开成彩色。缝光源沿平行于双孔连线移动 $\delta s$ 时，零级亮纹反向移动 $\delta x=-(D/l)\delta s$（$l$ 为 $S$ 到双孔屏距离）；插入厚 $e$、折射率 $n$ 的薄片使条纹平移 $N=(n-1)e/\lambda$ 级。

其他分波前装置把等效双源间距代入定理 2.1：菲涅耳双面镜（两镜夹角 $\alpha$、源距 $l$，$d\approx2l\alpha$）；菲涅耳双棱镜（顶角 $\alpha$、源距 $s$，$d\approx2s(n-1)\alpha$）；劳埃德镜（源距镜面 $h$，$d=2h$，反射光有半波损失）；对切透镜（两个相干像点）。

重叠区处处可见条纹，故分波前干涉为非定域干涉。实际双缝有缝宽 $a$，条纹受单缝衍射包络调制（见[光的衍射](diffraction.md)）。

## 3. 光场的空间与时间相干性

空间相干性问扩展光源照明的波前上相距多远的两点仍可作相干次源；时间相干性问同一光源不同时刻发出的光经过延迟后仍能干涉吗。前者由光源大小决定，后者由谱线宽度决定，二者独立。

!!! abstract "命题 3.1（空间相干宽度）"
    宽度为 $b$ 的均匀扩展线光源，在场点距离 $l$ 处横截面上相距 $d$ 的两点保持相干的条件为 $d<d_c$，其中

    $$d_c=\frac{l\lambda}{b}=\frac{\lambda}{\theta_s},\qquad \beta_c=\frac{d_c}{l}=\frac{\lambda}{b},\qquad b\beta_c\approx\lambda,$$

    $\theta_s=b/l$ 为光源张角，$\beta_c$ 为相干孔径角；直径为 $b$ 的圆形光源的相干面积是直径 $1.22\,l\lambda/b$ 的圆。

??? note "推导"
    **目标**：由扩展光源的可见度零点求 $d_c$。

    **已知**：线光源宽 $b$，各元光源强度 $I_0\,dx'$ 且彼此不相干；源到场点距离 $l$，双孔间距 $d$，屏距 $D$ 沿用定理 2.1；源点 $x'$ 产生的光程差为 $(d/l)x'+(d/D)x$。

    **第一步**：对 $x'$ 积分，$I=2I_0b[1+(\sin u/u)\cos(2\pi dx/\lambda D)]$，$u=\pi bd/(\lambda l)$。

    **第二步**：可见度 $\gamma=|\sin u/u|$，首个零点 $u=\pi$，即 $bd/(\lambda l)=1$。

    **第三步**：令使可见度恰为零的孔距为 $d_c$，得 $d_c=l\lambda/b$，$\beta_c=\lambda/b$。

    **结论**：$d<d_c$ 部分相干，$d\approx d_c$ 完全不相干；光源越宽或波长越短，相干区域越窄。$\square$

迈克耳孙测星干涉仪用相距 $d$ 的两面可移动反射镜代替双孔，由 $d_c=\lambda/\theta$（$\theta$ 为恒星角直径，圆形星体取 $1.22\lambda/\theta$）求角直径。

原子波列有限；只有光程差小于相干长度时，分出的两波才来自同一波列。

!!! abstract "命题 3.2（时间相干性）"
    谱线宽度为 $\Delta\lambda$（中心波长 $\lambda$，频率宽度 $\Delta\nu$）的准单色光，其相干时间 $\tau_c$、相干长度 $l_c$、最大可分辨级次 $m_{\max}$ 与最大光程差 $\Delta l_{\max}$ 满足

    $$\tau_c\simeq\frac{1}{\Delta\nu},\qquad l_c=c\tau_c\simeq\frac{\lambda^2}{\Delta\lambda},\qquad m_{\max}\simeq\frac{\lambda}{\Delta\lambda},\qquad \Delta l_{\max}=l_c.$$

??? note "推导"
    **目标**：由谱宽关系得到 $l_c\simeq\lambda^2/\Delta\lambda$ 与 $m_{\max}\simeq\lambda/\Delta\lambda$。

    **已知**：$\tau_c\simeq1/\Delta\nu$，$l_c=c\tau_c$，$\Delta\nu\simeq c\Delta\lambda/\lambda^2$（准单色 $\Delta\lambda\ll\lambda$）。

    **第一步**：代入得 $l_c\simeq c\lambda^2/(c\Delta\lambda)=\lambda^2/\Delta\lambda$；又 $\Delta l_{\max}=l_c$，$m_{\max}=\Delta l_{\max}/\lambda\simeq\lambda/\Delta\lambda$。

    **结论**：相干长度与谱宽成反比；$1/\Delta\nu$ 来自有限波列，准单色近似要求 $\Delta\lambda\ll\lambda$。$\square$

时间相干性源于非单色性，空间相干性源于光源大小，二者独立。激光相干性高；普通光源加针孔或滤光片可分别提高空间或时间相干性，但牺牲光强。钠灯线宽约 $0.01\,\mathrm{nm}$ 时 $l_c\approx3.5\,\mathrm{cm}$，激光可窄至 $10^{-6}\,\mathrm{nm}$、相干长度达数百米；白光相干长度仅微米量级，只在零光程差附近显彩色条纹。

## 4. 分振幅干涉：薄膜的等厚与等倾

分振幅干涉把同一束光的振幅分成两部分再叠加：薄膜上下表面的反射光或干涉仪的分束板都属此类。薄膜两界面反射光来自同一入射波列，光程差与相位跃变决定条纹位置；厚度均匀时为等倾条纹，厚度变化时为等厚条纹。

!!! abstract "定理 4.1（薄膜反射光的光程差）"
    均匀、各向同性、无吸收、折射率为 $n$、厚度为 $t$ 的薄膜（只取上下表面各一次反射的两束光）中，入射角 $\theta_i$ 对应的折射角为 $\theta_r$，入射侧介质折射率为 $n_1$，这两束反射光的光程差为

    $$\Delta l=2nt\cos\theta_r+\delta_{\mathrm h}=2t\sqrt{n^2-n_1^2\sin^2\theta_i}+\delta_{\mathrm h},$$

    $\delta_{\mathrm h}$ 为两反射面相位跃变不同带来的附加光程：跃变之差为 $\pi$ 时 $\delta_{\mathrm h}=\lambda/2$，否则为 $0$。薄膜两侧为同种介质时总有 $\delta_{\mathrm h}=\lambda/2$；空气经 MgF$_2$ 镀到玻璃上时两界面跃变相同，$\delta_{\mathrm h}=0$。

??? note "证明"
    **要证**：几何光程差化为 $2nt\cos\theta_r$，附加项来自反射相位跃变。

    **已知**：膜厚 $t$、折射率 $n$、入射侧折射率 $n_1$；$n_1\sin\theta_i=n\sin\theta_r$；两反射光在膜外平行。

    **第一步**：膜内往返光程为 $2nt/\cos\theta_r$；两出射光在膜外的路程差为 $2t\tan\theta_r$，沿光线投影为 $2t\tan\theta_r\sin\theta_i$。

    **第二步**：作差并用折射定律得 $\Delta l=2nt/\cos\theta_r-2n_1t\tan\theta_r\sin\theta_i=2nt\cos\theta_r$。

    **第三步**：光疏到光密反射有 $\pi$ 跃变，光密到光疏无跃变；两界面跃变相差 $\pi$ 时附加 $\lambda/2$，否则无附加项。

    **结论**：反射光程差为 $2nt\cos\theta_r+\delta_{\mathrm h}$；透射光不含反射跃变，$\delta_{\mathrm h}=\lambda/2$ 时少 $\lambda/2$，二者条纹互补。$\square$

**等倾干涉**：厚度均匀时 $\Delta l$ 只依赖 $\theta_i$。扩展光源经透镜观察时，条纹是焦面上的一系列同心圆环；亮环满足 $2nt\cos\theta_r+\delta_{\mathrm h}=m\lambda$，中心级次最高、向外递减。与中心级次差 $N$ 的亮环满足 $2nt(1-\cos\theta_r)=N\lambda$，傍轴下其角半径 $\theta_N\approx\sqrt{nN\lambda/t}$（膜在空气中），环间距向外减小，故中心疏、边缘密。透射光观察时亮暗互补。

**等厚干涉**：平行光近垂直入射时 $\Delta l$ 只依赖 $t$。楔形膜（楔角 $\alpha$）产生平行于棱边的直条纹，相邻亮纹厚度差 $\lambda/(2n)$，条纹间距 $\Delta x=\lambda/(2n\alpha)$；白光只在薄膜很薄处显彩色。牛顿环是平凸透镜与平板玻璃间空气膜的等厚条纹：$t=r^2/(2R_c)$（$r$ 为距接触点的半径，$R_c$ 为透镜曲率半径），反射光附加 $\lambda/2$，暗环 $r_m=\sqrt{mR_c\lambda}$（$m=0$ 为心暗斑，$m=1,2,\dots$ 为环），亮环 $r_m=\sqrt{(m+\frac12)R_c\lambda}$（$m=0$ 起）；$r_{m+N}^2-r_m^2=NR_c\lambda$ 可测 $R_c$。

增透膜在正入射下取 $t=\lambda/(4n)$，且 $n=\sqrt{n_0n_s}$ 时反射完全消除（$n_0,n_s$ 为膜两侧折射率）；MgF$_2$ 的 $n=1.38$ 略大于 $\sqrt{1.5}\approx1.22$，反射只能降到约 $1.4\%$。

扩展光源下，等倾条纹定域于无穷远，等厚条纹定域于膜面附近。

## 5. 多光束干涉与法布里-珀罗

两光束干涉条纹随相位差缓慢变化；让许多束等幅、等相位差的光叠加，干涉峰会变得非常锐利，即多光束干涉。法布里-珀罗腔由两块平行部分反射面构成，腔内多次反射的透射光在出射面叠加。

!!! abstract "定理 5.1（法布里-珀罗透射强度）"
    两块平行部分反射面构成间距 $t$、腔内折射率 $n$ 的腔，单面光强反射率 $R$，忽略吸收。入射角 $\theta_i$ 对应的腔内折射角为 $\theta_r$，相邻透射光相位差为

    $$\delta=\frac{4\pi nt\cos\theta_r}{\lambda},$$

    透射与反射光强为

    $$I_T=\frac{I_0}{1+F\sin^2(\delta/2)},\qquad I_R=I_0-I_T,\qquad F=\frac{4R}{(1-R)^2},$$

    $I_0$ 为入射光强，$F$ 为精细度系数。

??? note "推导"
    **目标**：对无穷多束透射光相干叠加求 $I_T$。

    **已知**：单面振幅反射系数模 $r$（$R=r^2$）、透射系数 $\tau,\tau'$，无吸收时 $\tau\tau'=1-R$；相邻透射光相位差 $\delta$；入射振幅 $A$，透射振幅依次为 $A\tau\tau'$、$A\tau\tau'r^2e^{i\delta}$、$A\tau\tau'r^4e^{2i\delta},\cdots$。

    **第一步**：等比求和 $\tilde E_T=A\tau\tau'/(1-r^2e^{i\delta})$。

    **第二步**：$I_T=|\tilde E_T|^2=I_0(1-R)^2/[(1-R)^2+4R\sin^2(\delta/2)]$。

    **第三步**：分子分母同除 $(1-R)^2$，令 $F=4R/(1-R)^2$，得 $I_T=I_0/[1+F\sin^2(\delta/2)]$；由能量守恒 $I_R=I_0-I_T$。

    **结论**：$\delta=2m\pi$ 时透射极大；$R$ 越大峰越锐，$R\to1$ 时透射谱趋于极细亮线。$\square$

透射峰相位半高全宽 $\Delta\delta=4/\sqrt F=2(1-R)/\sqrt R$，精细度 $\mathcal F=2\pi/\Delta\delta=\pi\sqrt R/(1-R)$；$R=0.95$ 时 $\mathcal F\approx61$。

正入射时 $\delta=2m\pi$ 给出 $2nt=m\lambda$，$\nu_m=mc/(2nt)$；相邻纵模间隔（自由光谱范围，free spectral range，FSR）为 $\Delta\nu_{\mathrm{FSR}}=c/(2nt)$，对应 $\Delta\lambda_{\mathrm{FSR}}=\lambda^2/(2nt)$。峰的半高宽 $\delta\nu=\Delta\nu_{\mathrm{FSR}}/\mathcal F$，分辨本领 $\lambda/\delta\lambda=m\mathcal F$。标准具用于选模，法布里-珀罗结构也是滤光片与激光腔的原型。

## 6. 典型干涉仪

前几节把装置分为分波前与分振幅两条路线。实际干涉仪把两臂光程差做成可调，并借助补偿与选频用于精密测量。

!!! abstract "定理 6.1（迈克耳孙干涉仪的臂长差与条纹计数）"
    迈克耳孙干涉仪用与光轴成 $45^\circ$ 的分束板把光分成两臂，经反射镜返回后叠加。两臂光程差改变 $\Delta l$ 时移过的条纹数满足

    $$N=\frac{\Delta l}{\lambda},\qquad \Delta l=2\Delta z,$$

    $\Delta z$ 为动镜沿臂的位移。一臂中插入长 $L$、折射率 $n$ 的气室时 $\Delta l=2(n-1)L$；钠黄双线（中心波长 $\lambda$、波长差 $\Delta\lambda$）照明时，相邻两次可见度极小的镜位移为 $\Delta z=\lambda^2/(2\Delta\lambda)$。白光仅在光程差接近零时显彩色，故用补偿板使两路穿过等厚玻璃。

??? note "推导"
    **目标**：证明 $N=\Delta l/\lambda$ 及气室、双线关系。

    **已知**：动镜位移 $\Delta z$ 使往返光程改变 $2\Delta z$；气室单程光程改变 $(n-1)L$；相邻可见度极小时两谱线相位差之差变化 $2\pi$。

    **第一步**：光程差 $\Delta l$ 对应相位变化 $2\pi\Delta l/\lambda$，每 $2\pi$ 移过一条，故 $N=\Delta l/\lambda$；动镜往返给 $\Delta l=2\Delta z$，气室给 $\Delta l=2(n-1)L$。

    **第二步**：两谱线相位差之差为 $2\pi\Delta l\,\Delta\lambda/\lambda^2$，令其等于 $2\pi$ 得 $\Delta l=\lambda^2/\Delta\lambda$，故 $\Delta z=\lambda^2/(2\Delta\lambda)$。

    **结论**：条纹计数给出臂长差、气室折射率与双线波长差；补偿板消除两路玻璃色散差，白光条纹才能在零光程差附近出现。$\square$

两镜严格垂直时看到等倾圆环，稍倾斜时看到等厚直条纹；由定理 6.1 可把条纹计数换算为 $\Delta z$、$(n-1)L$ 或 $\Delta\lambda$。

三类典型干涉仪的光程差机制与用途对比如下：

| 干涉仪 | 光程差机制 | 典型用途 |
| :--- | :--- | :--- |
| 迈克耳孙 | 动镜使一臂往返光程改变 $2\Delta z$，双线照明时可见度周期起伏 | 测长、测气室折射率、傅里叶变换光谱 |
| 马赫-曾德尔 | 两臂各穿过样品一次，两输出端口互补 | 相位成像、量子干涉 |
| 法布里-珀罗 | 腔内多次反射形成多光束，透射峰窄 | 选模、滤光、高分辨光谱 |

**傅里叶变换光谱仪**扫描迈克耳孙仪的动镜，探测器信号为

$$I(\Delta l)=\int_0^\infty S(\nu)[1+\cos(2\pi\nu\Delta l/c)]\,d\nu ,$$

$S(\nu)$ 为光源光谱。去掉常数项后，随 $\Delta l$ 变化的部分是 $S(\nu)$ 的傅里叶余弦变换，逆变换即恢复光谱；分辨率 $\delta\nu\sim c/(2\Delta l_{\max})$（$\Delta l_{\max}$ 为最大扫描光程差），广泛用于红外光谱。

**干涉滤光片**镀法布里-珀罗型多层膜，只透射满足 $2nt=m\lambda$ 的窄带光。迈克耳孙结构也是引力波探测器的原型。

## 例题

!!! example "例 2.1（双孔条纹与扩展光源，综合）"
    双孔间距 $d=0.50\,\mathrm{mm}$，屏距 $D=1.0\,\mathrm{m}$，用 $\lambda=589.3\,\mathrm{nm}$ 的钠黄光照明。求条纹间距与第三级亮纹位置；线光源宽 $b=0.30\,\mathrm{mm}$、距双孔 $l=0.50\,\mathrm{m}$ 时条纹是否可见、可见度多大？

??? note "解答"
    由定理 2.1，$\Delta x=D\lambda/d=1.0\times589.3\times10^{-9}/(0.50\times10^{-3})=1.18\,\mathrm{mm}$，$x_3=3\Delta x=3.54\,\mathrm{mm}$。由命题 3.1，临界宽度 $b_c=l\lambda/d=0.589\,\mathrm{mm}>b$，故仍可见；$u=\pi bd/(\lambda l)\approx1.60$，$\gamma=|\sin1.60/1.60|\approx0.625$。

!!! example "例 4.1（牛顿环与增透膜）"
    平凸透镜曲率半径 $R_c=2.0\,\mathrm{m}$，凸面与平板玻璃接触，空气膜用 $\lambda=589.3\,\mathrm{nm}$ 垂直照明。求第 5 个暗环（$m=5$，不含中心暗斑）与第 3 个亮环的半径；中心为何暗？在 $n_0=1.50$ 玻璃上镀 $n=1.38$ 的 MgF$_2$ 膜，使 $\lambda'=550\,\mathrm{nm}$ 反射最弱的最小膜厚是多少？

??? note "解答"
    中心 $t=0$，反射光附加 $\lambda/2$，故中心为暗斑。暗环 $r_m=\sqrt{mR_c\lambda}$，$r_5=\sqrt{5\times2.0\times589.3\times10^{-9}}=2.43\,\mathrm{mm}$；亮环 $r_m=\sqrt{(m+\frac12)R_c\lambda}$，第 3 个亮环取 $m=2$，$r=\sqrt{2.5\times2.0\times589.3\times10^{-9}}=1.72\,\mathrm{mm}$。MgF$_2$ 膜两界面反射的 $\pi$ 跃变相同，相对附加光程为零，反射最弱要求 $2nt=\lambda'/2$，$t_{\min}=\lambda'/(4n)=550/(4\times1.38)\,\mathrm{nm}\approx99.6\,\mathrm{nm}$。

!!! example "例 5.1（法布里-珀罗标准具）"
    空气隙长 $t=5.0\,\mathrm{mm}$ 的法布里-珀罗标准具，单面反射率 $R=0.95$，用 $\lambda=589.3\,\mathrm{nm}$ 光正入射。求精细度系数 $F$、精细度 $\mathcal F$、自由光谱范围、透射峰宽与分辨本领。

??? note "解答"
    $F=4R/(1-R)^2=4\times0.95/0.05^2=1520$，$\mathcal F=\pi\sqrt R/(1-R)\approx61$。自由光谱范围 $\Delta\nu_{\mathrm{FSR}}=c/(2t)=3.0\times10^8/0.010=3.0\times10^{10}\,\mathrm{Hz}=30\,\mathrm{GHz}$，$\Delta\lambda_{\mathrm{FSR}}=\lambda^2/(2t)=3.47\times10^{-11}\,\mathrm{m}=0.0347\,\mathrm{nm}$。峰宽 $\delta\lambda=\Delta\lambda_{\mathrm{FSR}}/\mathcal F\approx5.7\times10^{-4}\,\mathrm{nm}$；级次 $m=2t/\lambda\approx1.70\times10^4$，分辨本领 $\lambda/\delta\lambda\approx1.04\times10^6$。

## 习题

1. 双缝间距 $d=0.40\,\mathrm{mm}$，屏距 $D=1.5\,\mathrm{m}$，$\lambda=500\,\mathrm{nm}$；线光源宽 $b=0.20\,\mathrm{mm}$，距双缝 $l=0.30\,\mathrm{m}$。求条纹间距、光源临界宽度及可见度，判断将 $d$ 增至 $1.0\,\mathrm{mm}$ 后条纹是否仍便于观察，并在 $|x|\le5\,\mathrm{mm}$ 内检验 $d,x\ll D$ 的傍轴条件。
2. 玻璃楔（$n=1.50$）的楔角 $\alpha=1.0\times10^{-4}\,\mathrm{rad}$，$\lambda=600\,\mathrm{nm}$ 垂直照明，求表面条纹间距与 $2.0\,\mathrm{cm}$ 长度内的条纹数；若改用白光，说明为什么只在楔的薄端看到彩色条纹。
3. 迈克耳孙干涉仪用钠黄双线照明，移动一臂时在相继两次可见度极小之间移过 982 条条纹，平均波长 $589.3\,\mathrm{nm}$。求反射镜移动距离与两谱线波长差，并说明可见度周期性起伏的来源。

??? note "习题答案"
    **1.** $\Delta x=D\lambda/d=1.5\times500\times10^{-9}/(0.40\times10^{-3})=1.88\,\mathrm{mm}$；临界宽度 $b_c=l\lambda/d=0.30\times500\times10^{-9}/(0.40\times10^{-3})=0.375\,\mathrm{mm}$；$u=\pi bd/(\lambda l)\approx1.68$，$\gamma=|\sin1.68/1.68|\approx0.59$。若 $d=1.0\,\mathrm{mm}$，$\Delta x=0.75\,\mathrm{mm}$、$\gamma\approx0.21$，对比度下降但仍可见。在 $|x|\le5\,\mathrm{mm}$ 内 $|x|/D\le3.3\times10^{-3}$、$d/D=2.7\times10^{-4}$，傍轴条件成立。

    **2.** $\Delta x=\lambda/(2n\alpha)=600\times10^{-9}/(2\times1.50\times1.0\times10^{-4})=2.0\,\mathrm{mm}$；$N=(20\,\mathrm{mm})/(2.0\,\mathrm{mm})=10$。白光各级条纹错开，膜厚增大时可见度下降，故只在薄端看到彩色条纹。

    **3.** $\Delta z=N\lambda/2=982\times589.3\times10^{-9}/2=2.89\times10^{-4}\,\mathrm{m}=0.289\,\mathrm{mm}$；$\Delta\lambda=\lambda^2/(2\Delta z)\approx0.60\,\mathrm{nm}$（也等于 $\lambda/N$）。两套条纹随 $\Delta l$ 相对错开，相邻可见度极小时相位差之差变化 $2\pi$，故可见度周期变化。

## 相关页面

- 本区目录：[光学](index.md)。
- 前置与基础：[光的电磁理论与叠加](electromagnetic-waves.md)、[小振动与简正模](../mechanics/oscillations.md)。
- 后续：[光的衍射](diffraction.md)、[偏振与双折射](polarization.md)、[傅里叶变换光学与传递函数](fourier-optics.md)、[激光与光的量子性](lasers-quantum-light.md)。
- 其他视角：[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)、[原子物理](../quantum/atomic-physics.md)。
- 数学工具：[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)。
