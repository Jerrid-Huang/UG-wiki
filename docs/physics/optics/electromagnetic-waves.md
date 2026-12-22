# 光的电磁理论与叠加

从麦克斯韦方程组看光是电磁波，但干涉、衍射与偏振的定量计算几乎都只用到“定态简谐波 + 复振幅 + 叠加”这一套语言。本页先给出平面波、球面波与高斯光束的数学描述以及傍轴、远场条件，再讨论叠加原理、相干条件与衬比度，随后介绍偏振态与界面上的菲涅耳公式，最后回到麦克斯韦方程组与相位梯度超表面。希望先看全景时，可对照[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)，本页在其基础上补足推导与数值关系。

!!! tip "前置与后续"
    前置：[小振动与简正模](../mechanics/oscillations.md)与[麦克斯韦方程组与电磁波](../electromagnetism/maxwell-waves.md)，几何近似见[几何光学与光度学](geometric-optics.md)。后续：[光的干涉](interference.md)、[光的衍射](diffraction.md)、[偏振与双折射](polarization.md)、[傅里叶变换光学与传递函数](fourier-optics.md)、[光的吸收、色散与散射](absorption-dispersion-scattering.md)；量子层面见[光的特性](../quantum/light.md)。

## 1. 简谐光波的数学描述

波动光学的研究对象是定态波场：各点作同频简谐振动，振幅不随时间变化。引入复振幅后，时间因子可从计算中整体分离，叠加、微分与相位比较都化为复数运算；平面波与球面波则是构成任意波场的两种基本“积木”。

!!! abstract "定义 1.1（定态光波与复振幅）"
    空间各点扰动同频简谐、振幅不随时间变化的波场称定态波场。标量波函数为 $U(P,t)=A(P)\cos[\omega t-\varphi(P)]$；写成复指数并采用 $e^{-i\omega t}$ 约定：

    $$U(P,t)=A(P)e^{i[\varphi(P)-\omega t]},\qquad \tilde U(P)=A(P)e^{i\varphi(P)},$$

    略去公共时间因子的 $\tilde U(P)$ 称复振幅，其模为振幅、辐角为空间相位；光强取相对单位 $I=\tilde U^*\tilde U=A^2$。矢量波需按两个正交横向分量分别叠加后再求强度和 $I=A_x^2+A_y^2$；与物质相互作用以电场为主，故常取电矢量 $\boldsymbol E$ 为光矢量。

!!! abstract "定义 1.2（平面波、球面波与共轭波）"
    平面波的振幅为常数、相位是坐标的线性函数：$\tilde U=Ae^{i(\boldsymbol k\cdot\boldsymbol r+\varphi_0)}$，$|\boldsymbol k|=2\pi/\lambda$，$\boldsymbol k$ 指向传播方向，等相面为平面；球面波振幅为 $a/r$、相位为 $kr+\varphi_0$，$\tilde U=(a/r)e^{i(kr+\varphi_0)}$，等相面是以波源为中心的球面。复振幅互为共轭的一对波称共轭波：沿 $z$ 轴的平面波与反向波共轭，发散球面波与会聚球面波共轭；波矢在 $x$-$z$ 面内、与 $z$ 轴成 $\theta$ 角的平面波在 $z=0$ 平面上为 $\tilde U=Ae^{ikx\sin\theta}$。

在非铁磁介质中，振幅为 $E_0$ 的单色平面波的磁场振幅 $H_0$ 满足 $E_0/H_0=\sqrt{\mu/\epsilon}$（$\mu=\mu_0$），平均能流密度为

$$\langle S\rangle=\tfrac12E_0H_0=\frac{n}{2c\mu_0}E_0^2\propto nE_0^2,$$

故光强用 $I\propto n|E|^2$ 度量（$n$ 为折射率、$c$ 为真空光速），同种介质中常取 $I=|E|^2$。光程差与相位差的关系为 $\Delta\varphi=2\pi\Delta L/\lambda_0=k_0\Delta L$，其中 $\Delta L=n(r_2-r_1)$、$\lambda_0$ 为真空波长、$k_0=2\pi/\lambda_0$；同频同振向的两波在同一场点叠加时只需比较这一相位差。

## 2. 傍轴条件、远场条件与高斯光束

点光源发出的球面波到达远处的接收面时，若横向尺度远小于距离，波前局部近于平面。但“近于平面”有振幅与相位两重含义，所需条件不同；真实的激光束既非严格平面波也非严格球面波，高斯光束给出二者之间的连续过渡。

!!! abstract "定义 2.1（傍轴条件与远场条件）"
    点源到相距 $z$ 的接收面，场点横向距离 $\rho=\sqrt{x^2+y^2}$，$r=\sqrt{z^2+\rho^2}\approx z+\rho^2/(2z)+\cdots$。使振幅可视为常数需 $\rho^2\ll z^2$，称傍轴条件；使二次相因子 $k\rho^2/(2z)\ll\pi$，即 $z\gg\rho^2/\lambda$，称远场条件；二者同时满足时球面波在局部化为垂直入射的平面波。对轴外物点，物面与接收面的横向尺度各自需满足同样不等式；交叉项 $\exp[-ik(xx'+yy')/z]$ 保留，正是傅里叶变换的线性相位核。光学中波长极短，远场条件通常强于傍轴条件；用透镜把球面波变成平面波，可在有限距离内实现远场条件。

!!! abstract "定理 2.1（高斯光束的轮廓与传播）"
    激光束的复振幅可写成 $\tilde U=\frac{A}{w(z)}\exp[-\rho^2/w^2(z)]\exp[-ik(\rho^2/(2r(z))+z)+i\varphi(z)]$，其中束腰半径为 $w_0$、腰位于 $z=0$，$z_R=\pi w_0^2/\lambda$ 为瑞利长度，

    $$w(z)=w_0\sqrt{1+\left(\frac{\lambda z}{\pi w_0^2}\right)^2},\qquad r(z)=z\left[1+\left(\frac{\pi w_0^2}{\lambda z}\right)^2\right].$$

    半径 $w$ 处振幅降为轴上的 $1/e$、强度降为 $e^{-2}$；腰处等相面为平面。$z\gg\pi w_0^2/\lambda$ 时 $w\approx\lambda z/(\pi w_0)$、$r\approx z$，过渡为球面波，远场发散半角 $\theta\approx\lambda/(\pi w_0)$；束腰越细，发散越快。

??? note "推导"
    **目标**：由 $w(z),r(z)$ 求高斯光束的远场发散角与等相面极限。

    **已知**：
    (1) $w(z)=w_0[1+(\lambda z/(\pi w_0^2))^2]^{1/2}$；
    (2) $r(z)=z[1+(\pi w_0^2/(\lambda z))^2]$；
    (3) 远场条件 $z\gg\pi w_0^2/\lambda$。

    **第一步**：远场时根号内第二项远大于 1，故 $w(z)\approx w_0\cdot\lambda z/(\pi w_0^2)=\lambda z/(\pi w_0)$，光斑随距离线性展宽。

    **第二步**：同一极限下 $r(z)\approx z$，二次相因子化为 $-k\rho^2/(2z)$，与点源球面波的傍轴相位相同；把 $w(z)$ 视为光斑半径即得 $\theta=w/z\approx\lambda/(\pi w_0)$。

    **结论**：远场高斯光束近似为球面波，发散半角反比于束腰，这是衍射极限的直接体现。$\square$

!!! abstract "定义 2.2（薄透镜的相位变换）"
    薄透镜在傍轴范围内把平面波前变成球面波前：若入射复振幅为 $\tilde U(x,y)$，紧贴透镜后的场为 $\tilde U'(x,y)=\tilde U(x,y)\exp[-ik(x^2+y^2)/(2f)]$，其中 $f$ 为焦距。抛物型相位因子 $k\rho^2/(2f)$ 正是傍轴球面波的二次相因子；在傅里叶光学中，透镜把平行光会聚到后焦面，成为二维傅里叶变换的物理实现，详见[傅里叶变换光学与传递函数](fourier-optics.md)。

## 3. 光波的叠加与相干条件

光波满足独立传播定律与叠加原理，但叠加的是场量而不是光强；交叉项是否保留，决定了是否出现干涉。普通光源的发光是大量原子随机、断续的自发辐射，因此相干条件必须单独讨论，而由同一波列分出的两束光才能形成稳定条纹。

!!! abstract "定义 3.1（叠加原理与三种叠加方法）"
    线性介质中，各列波在交叠区独立传播，场点的瞬时振动是各列波单独引起振动的矢量和；同频、同振向时可用代数法（瞬时值相加）、复数法（复振幅相加 $\tilde U=\sum_j\tilde U_j$）或振幅矢量法（复平面上依次首尾相接），三者等价。介质须为线性、光强不很大；叠加的是场量而不是光强，光强还须对交叉项取时间平均。

!!! abstract "定理 3.1（两列同频同振向光波的干涉强度）"
    两列波在场点的振幅为 $A_1,A_2$、相位差为 $\Delta\varphi=\varphi_1-\varphi_2$ 时，合成光强为

    $$I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi=I_0(1+\gamma\cos\Delta\varphi),\qquad I_0=I_1+I_2,$$

    其中衬比度 $\gamma=(I_M-I_m)/(I_M+I_m)=2A_1A_2/(A_1^2+A_2^2)$。$\Delta\varphi=2m\pi$ 时相长、$I=(A_1+A_2)^2$；$\Delta\varphi=(2m+1)\pi$ 时相消、$I=(A_1-A_2)^2$；等振幅时 $\gamma=1$，振幅比悬殊时 $\gamma\to0$。两列同频平面波以夹角 $2\alpha$ 相交时，干涉场是平行于角平分线的直条纹，相邻间距 $\Delta=\lambda/(2\sin\alpha)$。

??? note "证明"
    **要证**：合光强 $I=|\tilde U_1+\tilde U_2|^2=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi$。
    **已知**：
    (1) $\tilde U_j=A_je^{i\varphi_j}$，$I_j=|\tilde U_j|^2=A_j^2$；
    (2) 两波同频、同振向，可用标量叠加；
    (3) $I=|\tilde U|^2$。
    **第一步**：$\tilde U=\tilde U_1+\tilde U_2$，故 $I=A_1^2+A_2^2+\tilde U_1\tilde U_2^*+\tilde U_1^*\tilde U_2$。
    **第二步**：交叉项为 $A_1A_2(e^{i\Delta\varphi}+e^{-i\Delta\varphi})=2A_1A_2\cos\Delta\varphi$，与 $A_j^2=I_j$ 合并得 $I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi$。
    **结论**：只有相位差项依赖场点位置，因而出现稳定的亮暗重分布；对 $I$ 求极大、极小即得衬比度公式。$\square$

!!! abstract "定义 3.2（相干条件与普通光源的发光）"
    产生稳定干涉的必要条件是：(1) 频率相同；(2) 存在相互平行的振动分量；(3) 场点相位差稳定。普通光源由大量原子的自发辐射组成，每次波列持续时间不超过约 $10^{-8}\,\mathrm{s}$，各原子、各次辐射的初相位与振动方向都随机，故不同光源乃至同一光源不同部分发出的光相位差迅速随机变化，$\langle\cos\Delta\varphi\rangle=0$，为非相干叠加 $I=I_1+I_2$。观测时间远大于波列寿命时，只有同一波列自身分出的两束光才能相干；正交振动分量与不同频率的交叉项时间平均均为零。

两列频率相近、振幅相等的波叠加为 $2A_0\cos(k_mz-\omega_mt)\cos(\bar kz-\bar\omega t)$（其中 $k_m=(k_1-k_2)/2$、$\omega_m=(\omega_1-\omega_2)/2$、$\bar k=(k_1+k_2)/2$、$\bar\omega=(\omega_1+\omega_2)/2$），光强以角频率 $|\omega_1-\omega_2|$ 周期性变化，称光学拍。准单色波（波矢在 $k_0\pm\Delta k/2$ 内）叠加成波包，有效长度与群速度为

$$L_0=\frac{2\pi}{\Delta k}=\frac{\lambda^2}{\Delta\lambda}=\frac{c}{\Delta\nu},\qquad v_g=\frac{\mathrm d\omega}{\mathrm dk}=v_p-\lambda\frac{\mathrm dv_p}{\mathrm d\lambda},$$

其中 $\nu=\omega/(2\pi)$ 为频率。单色成分以相速度 $v_p=\omega/k$ 传播；真空中无色散，$v_g=v_p=c$；正常色散时 $v_g<v_p$。色散介质中能量与信息由波包传播，实验测得的光速通常是群速度。

本节建立的复振幅叠加、相干条件与衬比度公式是后续干涉、衍射与偏振计算的共同语言；杨氏双孔、时空相干性、薄膜与多光束干涉及典型干涉仪等装置与实验见[光的干涉](interference.md)。

## 4. 偏振态与偏振光的产生

干涉与衍射只证明光具有波动性，偏振现象才证明光是横波。电矢量在与传播方向垂直的平面内有两个自由度；如何描述这两个分量的合成，以及如何从自然光中获得线偏振光，是波动光学的基本问题。

!!! abstract "定义 4.1（五种偏振态与偏振度）"
    横波在与传播方向垂直的平面内有两个自由度，电矢量端点随时间的变化方式称偏振态。自然光由大量原子随机辐射，各方向振幅相等且无固定相位关系，可分解为两个振幅相等、振动垂直、相位无关的线偏振光；线偏振光的电矢量始终在同一振动面内；部分偏振光某一方向占优，偏振度 $P=(I_M-I_m)/(I_M+I_m)$，自然光 $P=0$、线偏振光 $P=1$；圆偏振光的两垂直分量振幅相等、相位差 $\delta=\varphi_y-\varphi_x=\pm\pi/2$（$\varphi_x,\varphi_y$ 为两分量的初相位）；椭圆偏振光振幅不等或相位差非 $\pm\pi/2$。在 $e^{-i\omega t}$ 约定下，迎着传播方向看，$\delta=+\pi/2$ 时电矢量逆时针旋转（左旋），$\delta=-\pi/2$ 时顺时针旋转（右旋）；圆偏振光经偏振片后光强恒为入射的 $1/2$。

!!! abstract "定理 4.1（马吕斯定律）"
    线偏振光 $I_0$ 通过透振方向与其振动面成 $\alpha$ 的检偏器后，

    $$I=I_0\cos^2\alpha.$$

    $\alpha=0$ 时最强，$\alpha=\pi/2$ 消光；自然光通过理想起偏器后强度减半，$I=I_0/2$。转动检偏器一周，线偏振光出现两次最强、两次消光，部分偏振光只有强弱变化而无消光，圆偏振光强度不变；因此起偏器加检偏器可鉴别线偏振、部分偏振与自然光，自然光与圆偏振光还需用四分之一波片区分。

??? note "证明"
    **要证**：线偏振光经检偏器后 $I=I_0\cos^2\alpha$。
    **已知**：
    (1) 入射线偏振光的电矢量与检偏器透振方向成 $\alpha$ 角；
    (2) 检偏器只透过平行于透振方向的分量；
    (3) 光强与振幅平方成正比。
    **第一步**：透射振幅 $E=E_0\cos\alpha$。
    **第二步**：故 $I/I_0=E^2/E_0^2=\cos^2\alpha$，$\alpha=\pi/2$ 时消光。
    **结论**：马吕斯定律成立；自然光因各方向无规，通过理想起偏器后强度减半。$\square$

自然光在两种介质界面反射、折射时一般为部分偏振光：反射光中垂直入射面的分量占优，折射光中平行入射面的分量占优。当入射角满足

$$\tan\theta_B=\frac{n_2}{n_1}$$

时 $\theta_B+\theta_2=\pi/2$（$\theta_2$ 为折射角），平行入射面的分量反射率为零，反射光成为唯含垂直分量的线偏振光；此时折射光仍为部分偏振光但偏振度最大。空气—玻璃界面的 $\theta_B\approx56.3^\circ$（光由玻璃射向空气时为 $33.7^\circ$）。布儒斯特角用于偏振分束器、玻片堆与激光布儒斯特窗；更多晶体偏振器件见[偏振与双折射](polarization.md)。

偏振态的检验、斯托克斯参量、晶体双折射、波片与偏振光干涉见[偏振与双折射](polarization.md)；本节只保留波动光学所需的偏振描述、马吕斯定律与布儒斯特定律。

## 5. 界面的反射与折射：菲涅耳公式

光在介质界面上的传播方向由反射、折射定律给出，但能量如何分配、相位如何跃变、偏振态如何改变，需要电磁场的边界条件和由它导出的菲涅耳公式。把电矢量分解为垂直入射面的 s 分量与平行入射面的 p 分量，二者在界面上独立反射、折射。

!!! abstract "定义 5.1（s、p 分量与振幅、能流反射率）"
    以入射面为参考，电矢量垂直入射面的分量为 s 分量、平行入射面的分量为 p 分量；每束光的 p、s、k 构成右手正交系。定义振幅反射率 $r=E'/E$ 与振幅透射率 $t=E''/E$（$E',E''$ 为反射、透射振幅，对 s、p 分别定义），光强反射率 $R=|r|^2$；能流透射率 $T=\frac{n_2\cos\theta_2}{n_1\cos\theta_1}|t|^2$（$\theta_1,\theta_2$ 为入射角、折射角），非铁磁介质中能量守恒给 $R+T=1$。p、s 分量在界面独立反射与折射，这是菲涅耳公式可分别写出的原因。

!!! abstract "定理 5.1（菲涅耳公式）"
    设入射角、折射角为 $\theta_1,\theta_2$，$n_1\sin\theta_1=n_2\sin\theta_2$。由界面切向电场、磁场连续得

    $$\begin{aligned}r_s&=\frac{n_1\cos\theta_1-n_2\cos\theta_2}{n_1\cos\theta_1+n_2\cos\theta_2}=\frac{\sin(\theta_2-\theta_1)}{\sin(\theta_2+\theta_1)},\\ r_p&=\frac{n_2\cos\theta_1-n_1\cos\theta_2}{n_2\cos\theta_1+n_1\cos\theta_2}=\frac{\tan(\theta_1-\theta_2)}{\tan(\theta_1+\theta_2)},\\ t_s&=\frac{2n_1\cos\theta_1}{n_1\cos\theta_1+n_2\cos\theta_2},\qquad t_p=\frac{2n_1\cos\theta_1}{n_2\cos\theta_1+n_1\cos\theta_2}.\end{aligned}$$

    正入射 $\theta_1=\theta_2=0$ 时 $R=((n_2-n_1)/(n_2+n_1))^2$、$T=4n_1n_2/(n_1+n_2)^2$；空气到 $n=1.5$ 玻璃正入射 $R\approx4\%$。由光路可逆还可得斯托克斯倒逆关系 $r'=-r$、$tt'=1-r^2$（$r',t'$ 为反向入射的振幅系数，p、s 分别成立），它用于多层膜与多光束干涉。

??? note "推导"
    **目标**：由界面切向场连续导出 s、p 偏振的菲涅耳公式。
    **已知**：
    (1) 界面为 $z=0$，入射、反射、折射波满足反射与折射定律；
    (2) 切向电场与切向磁场连续；
    (3) 各波局域坐标按 p、s、k 右手系，非铁磁介质中 $H=nE/Z_0$，$Z_0=\sqrt{\mu_0/\epsilon_0}$，入射、反射、透射振幅分别为 $E_1,E_1',E_2$。
    **第一步**：对 s 偏振，E 沿 y，$E_1+E_1'=E_2$；H 切向连续给 $n_1(E_1-E_1')\cos\theta_1=n_2E_2\cos\theta_2$。消去 $E_2$ 得 $r_s$，代回得 $t_s$。
    **第二步**：对 p 偏振，H 沿 y，$n_1(E_1+E_1')=n_2E_2$；E 切向连续给 $(E_1-E_1')\cos\theta_1=E_2\cos\theta_2$。消去 $E_2$ 得 $r_p$，代回得 $t_p$。
    **结论**：四式即菲涅耳公式；正入射时令 $\theta_1=\theta_2=0$ 即得 $R,T$，与能量守恒一致。$\square$

反射系数为负表示电矢量相位跃变 $\pi$，等效于在几何光程差上附加 $\pm\lambda/2$，称半波损失：外反射（$n_1<n_2$）在正入射与掠入射均有半波损失，内反射（$n_1>n_2$）正入射无半波损失，透射光在任何情形都无半波损失。全反射 $\theta_1>\theta_c=\arcsin(n_2/n_1)$ 时 $r_s,r_p$ 为复数，相移为 $\delta_s=-2\arctan[\sqrt{\sin^2\theta_1-n_{21}^2}/\cos\theta_1]$、$\delta_p=-2\arctan[\sqrt{\sin^2\theta_1-n_{21}^2}/(n_{21}^2\cos\theta_1)]$，其中 $n_{21}=n_2/n_1$；二者不等，故线偏振光全反射后一般变为椭圆偏振光，适当选择入射角可使 $\delta_s-\delta_p=\pm\pi/2$ 而得到圆偏振光。

随入射角增大，$R_s$ 单调上升；$R_p$ 先降至零（布儒斯特角）再上升；光从光疏到光密掠入射时 $R_s,R_p$ 都趋近 1；光从光密到光疏时，在临界角处二者都达到 1。

全反射时第二介质中仍有电磁场：波矢法向分量变为纯虚数。写 $k_{2z}=i\kappa$，则

$$\kappa=\frac{2\pi}{\lambda_1}\sqrt{\sin^2\theta_1-n_{21}^2},\qquad d_z=\frac1\kappa=\frac{\lambda_1}{2\pi\sqrt{\sin^2\theta_1-n_{21}^2}},$$

其中 $\lambda_1=\lambda_0/n_1$ 为第一种介质中的波长。第二介质中的场为 $\boldsymbol E_2=\boldsymbol E_{20}e^{-\kappa z}e^{i(k_{2x}x-\omega t)}$：沿界面传播、法向指数衰减，称隐失波，穿透深度 $d_z$ 仅波长量级；沿法向的平均能流为零。当另一折射率较高的介质靠近到间距小于 $d_z$ 时，隐失波可耦合过去使全反射被抑制，称受抑全反射（光子隧道效应），用于波导耦合、近场扫描显微镜与表面等离激元激发。

## 6. 电磁理论基础与相位梯度超表面

麦克斯韦方程组不仅预言电磁波的存在，还决定其速度、横波性与界面行为；把光波视为电磁波，才能在单一框架内解释反射定律、折射定律与菲涅耳公式。若界面本身具有亚波长结构，边界上的突变相位将修正经典的折射与反射定律。

!!! abstract "定义 6.1（从麦克斯韦方程组到光波方程）"
    无源、各向同性、线性介质中，麦克斯韦方程组为 $\nabla\cdot\boldsymbol D=0$、$\nabla\cdot\boldsymbol B=0$、$\nabla\times\boldsymbol E=-\partial\boldsymbol B/\partial t$、$\nabla\times\boldsymbol H=\partial\boldsymbol D/\partial t$。取 $\boldsymbol D=\epsilon\boldsymbol E$、$\boldsymbol B=\mu\boldsymbol H$，得波动方程

    $$\nabla^2\boldsymbol E=\epsilon\mu\frac{\partial^2\boldsymbol E}{\partial t^2},\qquad v=\frac1{\sqrt{\epsilon\mu}}=\frac cn,\quad n=\sqrt{\epsilon_r\mu_r}\approx\sqrt{\epsilon_r}.$$

    平面波解 $\boldsymbol E=\boldsymbol E_0e^{i(\boldsymbol k\cdot\boldsymbol r-\omega t)}$ 中 $\boldsymbol E_0\perp\boldsymbol k$，$\boldsymbol B_0=\boldsymbol k\times\boldsymbol E_0/\omega$，故光波是横波；$|\boldsymbol k|=\omega/v=2\pi/\lambda$。电场使介质中电荷受迫振动，与物质相互作用以电矢量为主，因此常取 $\boldsymbol E$ 为光矢量。界面切向 $\boldsymbol E$、$\boldsymbol H$ 连续给出反射与折射定律，也是菲涅耳公式的出发点；非铁磁介质中 $H_0=nE_0/Z_0$，$Z_0=\sqrt{\mu_0/\epsilon_0}\approx377\,\Omega$。

!!! abstract "定理 6.1（广义折射定律与广义反射定律）"
    在界面引入沿 $x$ 方向的突变相位 $\varphi(x)$ 后，记入射、透射、反射角分别为 $\theta_i,\theta_t,\theta_r$，对应介质折射率为 $n_i,n_t$；界面切向相位匹配变为 $k_0n_t\sin\theta_t=k_0n_i\sin\theta_i+\mathrm d\varphi/\mathrm dx$。于是

    $$n_t\sin\theta_t-n_i\sin\theta_i=\frac{\lambda_0}{2\pi}\frac{\mathrm d\varphi}{\mathrm dx},\qquad \sin\theta_r-\sin\theta_i=\frac{\lambda_0}{2\pi n_i}\frac{\mathrm d\varphi}{\mathrm dx}.$$

    $\mathrm d\varphi/\mathrm dx=0$ 时退化为通常的折射、反射定律；相位梯度提供额外切向波矢，可把光束偏折到设计方向。相位梯度超表面由亚波长金属或介质单元排布而成，每个单元近似一个可独立调节相位、振幅与偏振的次波源；V 形天线、柱状颗粒可在 $0$–$2\pi$ 内调相，用于光束偏折、超透镜聚焦、全息与结构光。

??? note "推导"
    **目标**：由界面切向相位匹配导出广义折射、反射定律。
    **已知**：
    (1) 入射、透射、反射波沿界面的切向相位依次为 $k_0n_i\sin\theta_i\,x+\varphi(x)$、$k_0n_t\sin\theta_t\,x$、$k_0n_i\sin\theta_r\,x$；
    (2) 界面两侧切向相位连续；
    (3) $k_0=2\pi/\lambda_0$。
    **第一步**：对透射，令切向相位相等并对 $x$ 求导得 $k_0n_t\sin\theta_t=k_0n_i\sin\theta_i+\mathrm d\varphi/\mathrm dx$。
    **第二步**：对反射，反射波与入射波在同一介质，切向匹配给 $k_0n_i\sin\theta_r=k_0n_i\sin\theta_i+\mathrm d\varphi/\mathrm dx$。
    **结论**：除以 $k_0$（反射再除以 $n_i$）即得广义折射、反射定律；$\mathrm d\varphi/\mathrm dx=0$ 回到经典情形。$\square$

## 例题

!!! example "例 2.1（高斯光束的发散角与瑞利长度）"
    氦氖激光的真空波长 $\lambda_0=632.8\,\mathrm{nm}$（空气中取 $\lambda\approx\lambda_0$），束腰半径 $w_0=0.50\,\mathrm{mm}$。求瑞利长度 $z_R$、远场发散半角及 $z=z_R$ 处的光斑半径。

??? note "解答"
    $z_R=\pi w_0^2/\lambda=\pi\times(0.50\times10^{-3})^2/(632.8\times10^{-9})=1.24\,\mathrm{m}$。远场发散半角 $\theta=\lambda/(\pi w_0)=632.8\times10^{-9}/(\pi\times0.50\times10^{-3})=4.03\times10^{-4}\,\mathrm{rad}$，约 $1.4$ 角分。在 $z=z_R$ 处 $w=w_0\sqrt{1+1}=\sqrt2\,w_0=0.707\,\mathrm{mm}$。

!!! example "例 5.1（布儒斯特角与界面反射率）"
    自然光从空气以布儒斯特角射向 $n=1.5$ 的玻璃。求 $\theta_B$、s 分量的光强反射率与自然光总反射率，并说明反射光的偏振态。

??? note "解答"
    $\theta_B=\arctan1.5=56.3^\circ$，$\theta_2=90^\circ-\theta_B=33.7^\circ$。$r_s=\sin(\theta_2-\theta_1)/\sin(\theta_2+\theta_1)=-\sin22.6^\circ=-0.385$，$R_s=0.148$；$R_p=0$。自然光总反射率 $R=(R_s+R_p)/2=7.40\%$，反射光为振动垂直于入射面的线偏振光。

!!! example "例 5.2（全反射隐失波的穿透深度）"
    氦氖激光（$\lambda_0=632.8\,\mathrm{nm}$）从 $n_1=1.52$ 的玻璃以 $45^\circ$ 射向空气。求临界角、隐失波的衰减系数与穿透深度。

??? note "解答"
    $\theta_c=\arcsin(1/1.52)=41.1^\circ<45^\circ$，发生全反射。$n_{21}=1/1.52$，$\sin^2\theta_1-n_{21}^2=0.5-0.4328=0.0672$；玻璃中的波长 $\lambda_1=\lambda_0/n_1=416.3\,\mathrm{nm}$，故 $\kappa=(2\pi/\lambda_1)\sqrt{0.0672}=3.91\times10^6\,\mathrm{m^{-1}}$，$d_z=1/\kappa=0.256\,\mu\mathrm{m}$。隐失波沿界面传播，法向振幅在约 $0.26\,\mu\mathrm{m}$ 内衰减到 $1/e$。

## 习题

1. 真空中沿 $x$-$z$ 面内与 $z$ 轴成 $30^\circ$、向 $+z$ 方向传播的单色平面波，振幅为 $A$、初相位为 0、真空波长为 $\lambda_0$。求波矢分量与 $z=0$ 平面上的复振幅。
2. 两束同频同振向的相干光振幅比为 $3:1$，求干涉条纹的衬比度与极大、极小光强之比。
3. 光从空气以 $45^\circ$ 入射到 $n=1.5$ 的玻璃，求 $r_s,r_p$、$R_s,R_p$ 与自然光总反射率；能否发生全反射？

??? note "习题答案"
    **1.** $k=2\pi/\lambda_0$，$k_x=k\sin30^\circ=\pi/\lambda_0$，$k_y=0$，$k_z=\sqrt3\,k/2=\sqrt3\pi/\lambda_0$；在 $z=0$ 平面上 $\tilde U(x,y)=Ae^{i\pi x/\lambda_0}$。
    **2.** $\gamma=2A_1A_2/(A_1^2+A_2^2)=2\times3/(9+1)=0.6$；$I_M/I_m=(A_1+A_2)^2/(A_1-A_2)^2=16/4=4$。
    **3.** $\theta_2=\arcsin(\sin45^\circ/1.5)=28.1^\circ$；$r_s=-0.303$，$R_s=9.20\%$；$r_p=+0.092$，$R_p=0.846\%$；自然光 $R=(0.0920+0.00846)/2=5.02\%$。光从光疏介质射向光密介质，不会发生全反射。

## 相关页面

[光学](index.md) · [几何光学与光度学](geometric-optics.md) · [光的干涉](interference.md) · [光的衍射](diffraction.md) · [偏振与双折射](polarization.md) · [傅里叶变换光学与传递函数](fourier-optics.md) · [光的吸收、色散与散射](absorption-dispersion-scattering.md) · [激光与光的量子性](lasers-quantum-light.md) · [光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md) · [麦克斯韦方程组与电磁波](../electromagnetism/maxwell-waves.md) · [多极展开、电介质与宏观电磁场](../electromagnetism/multipoles-dielectrics.md) · [数学物理方法](../../math/math-physics/index.md) · [复变函数](../../math/complex-analysis/index.md)
