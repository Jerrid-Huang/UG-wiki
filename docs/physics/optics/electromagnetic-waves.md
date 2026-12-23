# 光的电磁理论与叠加

光是电磁波。几何光学之外，干涉、衍射与偏振都要求把光写成时空中的场，而不只是追踪光线。本页在单色、定态、线性与均匀各向同性介质的模型下，先给出复振幅、平面波与球面波以及傍轴和远场条件，再由叠加原理讨论相干条件与可见度，随后讨论偏振态与界面菲涅耳公式，最后进入相位梯度超表面；更浅的全景可对照[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)。

!!! tip "前置与后续"
    前置：简谐振动与波见[小振动与简正模](../mechanics/oscillations.md)，电磁波方程与界面条件见[麦克斯韦方程组与电磁波](../electromagnetism/maxwell-waves.md)。后续：相干装置与条纹见[光的干涉](interference.md)，晶体偏振与波片见[偏振与双折射](polarization.md)。

## 1. 定态简谐光波与复振幅

在无源、线性、各向同性介质中，麦克斯韦方程组给出波动方程，单色平面波的电场与波矢垂直，故光波是横波；界面切向场连续则给出反射与折射定律。完整推导与能量流见[麦克斯韦方程组与电磁波](../electromagnetism/maxwell-waves.md)。波动光学只保留其中的定态简谐部分，用复振幅统一处理振幅与相位，平面波与球面波是构成波场的两种基本波前。

!!! abstract "定义 1.1（定态光波与复振幅）"
    各点扰动同频简谐、振幅不随时间变化的波场称定态波场。标量波函数为 $U(P,t)=A(P)\cos[\omega t-\varphi(P)]$（$\omega$ 为角频率）；采用 $e^{-i\omega t}$ 约定后可写

    $$U(P,t)=A(P)e^{i[\varphi(P)-\omega t]},\qquad \tilde U(P)=A(P)e^{i\varphi(P)},$$

    略去公共时间因子的 $\tilde U(P)$ 称复振幅，其模为振幅、辐角为空间相位。光强取相对单位 $I=\tilde U^*\tilde U=A^2$。与物质相互作用以电矢量 $\boldsymbol E$ 为主，故常取 $\boldsymbol E$ 为光矢量；矢量波的两个正交横向分量分别处理后，强度为两者强度之和。

!!! abstract "定义 1.2（平面波、球面波与波矢）"
    平面波的振幅 $A$ 为常数、相位是坐标的线性函数：$\tilde U=Ae^{i(\boldsymbol k\cdot\boldsymbol r+\varphi_0)}$，其中 $\varphi_0$ 为初相位，$\boldsymbol r$ 为位置矢量，$\boldsymbol k$ 指向传播方向，$|\boldsymbol k|=k=2\pi/\lambda$，等相面为平面。球面波的振幅为 $a/r$、相位为 $kr+\varphi_0$：$\tilde U=(a/r)e^{i(kr+\varphi_0)}$，$r$ 为到波源的距离，等相面是以波源为中心的球面。这里 $\lambda=\lambda_0/n$ 为介质中波长，$\lambda_0$ 为真空波长，$n$ 为折射率，$k_0=2\pi/\lambda_0$。若 $\boldsymbol k$ 在 $x$-$z$ 平面内与 $z$ 轴成 $\theta$ 角，则 $z=0$ 平面上 $\tilde U=Ae^{i(kx\sin\theta+\varphi_0)}$。

在非铁磁介质中，振幅为 $E_0$ 的单色平面波的平均能流密度为

$$\langle S\rangle=\frac{n}{2c\mu_0}E_0^2,$$

其中 $\mu_0$ 为真空磁导率、$c$ 为真空光速；相对光强 $I\propto nE_0^2$，同种介质中常略去共同常数而直接取 $I=E_0^2$。复振幅的模与辐角运算即复数运算，见[复变函数](../../math/complex-analysis/index.md)。

## 2. 傍轴、远场条件与高斯光束

点光源的球面波到达远处接收面时，若横向尺度远小于距离，局域波前近于平面；但振幅与相位对尺度的要求不同。真实激光束既非严格平面波也非严格球面波，高斯光束给出二者的连续过渡，薄透镜则用二次相位把平面波前变为球面波前。

!!! abstract "定义 2.1（傍轴条件与远场条件）"
    点源到相距 $z$ 的接收面，场点横向距离 $\rho=\sqrt{x^2+y^2}$，有

    $$r=\sqrt{z^2+\rho^2}\approx z+\frac{\rho^2}{2z}+\cdots.$$

    使振幅可视为常数需 $\rho^2\ll z^2$，称傍轴条件；使二次相因子 $k\rho^2/(2z)\ll\pi$，即 $z\gg\rho^2/\lambda$，称远场条件；二者同时满足时球面波在局部化为垂直入射的平面波。光学中远场条件通常强于傍轴条件。

!!! abstract "定理 2.1（高斯光束的束宽与波前）"
    单色、傍轴、完全相干、均匀介质中的高斯光束，设束腰半径为 $w_0$、腰位于 $z=0$，瑞利长度 $z_R=\pi w_0^2/\lambda$。其横向振幅按 $\exp[-\rho^2/w^2(z)]$ 分布，光束半径 $w(z)$ 与等相面曲率半径 $R_c(z)$ 为

    $$w(z)=w_0\sqrt{1+\left(\frac{z}{z_R}\right)^2},\qquad R_c(z)=z\left[1+\left(\frac{z_R}{z}\right)^2\right].$$

    在半径 $w(z)$ 处振幅降为轴上的 $1/e$、强度降为 $e^{-2}$；腰处等相面为平面。$z\gg z_R$ 时 $w\approx\lambda z/(\pi w_0)$、$R_c\approx z$，光束过渡为球面波，远场发散半角 $\theta\approx\lambda/(\pi w_0)$；束腰越细，发散越快。

??? note "推导"
    **目标**：由 $w(z),R_c(z)$ 求高斯光束的远场发散半角与等相面极限。

    **已知**：$w(z)=w_0[1+(z/z_R)^2]^{1/2}$，$R_c(z)=z[1+(z_R/z)^2]$，$z_R=\pi w_0^2/\lambda$，远场条件 $z\gg z_R$。

    **第一步（取远场极限）**：$z\gg z_R$ 时根号内第二项远大于 1，故 $w(z)\approx w_0 z/z_R=\lambda z/(\pi w_0)$，光斑随距离线性展宽。

    **第二步（确定波前与发散角）**：同一极限下 $R_c(z)\approx z$，等相面曲率半径随距离线性增大，局部近于以束腰中心为球心的球面波；由 $\theta\approx w/z$ 得 $\theta\approx\lambda/(\pi w_0)$。

    **结论**：远场高斯光束近似为球面波，发散半角反比于束腰。$\square$

!!! abstract "定义 2.2（薄透镜的相位变换）"
    薄透镜在傍轴范围内把平面波前变为球面波前：入射复振幅为 $\tilde U(x,y)$ 时，紧贴透镜后的场为

    $$\tilde U'(x,y)=\tilde U(x,y)\exp\left[-i\frac{k(x^2+y^2)}{2f}\right],$$

    其中 $f$ 为焦距，透镜厚度相对于其曲率半径与物距、像距可忽略。抛物型相位因子 $k\rho^2/(2f)$ 正是傍轴球面波的二次相因子，透镜把平行光会聚到后焦面，成为二维傅里叶变换的物理实现，见[傅里叶变换光学与传递函数](fourier-optics.md)与[数学物理方法](../../math/math-physics/index.md)。当波长远小于孔径时，这套相位变换退化为几何光学的薄透镜成像，见[几何光学与光度学](geometric-optics.md)。

## 3. 光波的叠加与相干条件

线性介质中几列波相遇时，场点的瞬时振动是各列波单独振动的矢量和，但探测器记录的是时间平均光强；交叉项是否保留，决定是否出现干涉。普通光源由大量原子的随机、断续自发辐射组成，相干条件不能自动满足；要得到稳定条纹，通常必须由同一波列分出两束光。

!!! abstract "定义 3.1（叠加原理与复数法）"
    线性介质中，各列波在交叠区独立传播，场点的瞬时振动是各列波单独引起振动的矢量和；介质须为线性、光强不很高（无非线性效应），叠加的是场量而不是光强。同频、同振向时可用代数法（瞬时值相加）、复数法（复振幅相加 $\tilde U=\sum_j\tilde U_j$）或振幅矢量法（复平面上首尾相接），三者等价；光强须对交叉项取时间平均。

!!! abstract "定理 3.1（两列同频同振向光波的干涉强度）"
    在线性介质中，设两列波同频、同振向，在观测时间内相位差稳定，在场点的振幅为 $A_1,A_2$、相位差为 $\Delta\varphi=\varphi_1-\varphi_2$ 时，合成光强为

    $$I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi=I_{\mathrm b}(1+\gamma\cos\Delta\varphi),\qquad I_{\mathrm b}=I_1+I_2,$$

    其中 $I_j=A_j^2$，可见度（衬比度）$\gamma=(I_{\max}-I_{\min})/(I_{\max}+I_{\min})=2A_1A_2/(A_1^2+A_2^2)$，$I_{\max},I_{\min}$ 为干涉场中的极大、极小光强。

??? note "证明"
    **要证**：$I=|\tilde U_1+\tilde U_2|^2=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi$。

    **已知**：$\tilde U_j=A_je^{i\varphi_j}$，$I_j=|\tilde U_j|^2=A_j^2$；两波同频、同振向，可用标量叠加；$I=|\tilde U|^2$。

    **第一步（相加）**：$\tilde U=\tilde U_1+\tilde U_2$，故 $I=A_1^2+A_2^2+\tilde U_1\tilde U_2^*+\tilde U_1^*\tilde U_2$。

    **第二步（取交叉项）**：交叉项为 $A_1A_2(e^{i\Delta\varphi}+e^{-i\Delta\varphi})=2A_1A_2\cos\Delta\varphi$，与 $A_j^2=I_j$ 合并即得所求；对 $I$ 求极大、极小即得 $\gamma$ 公式。

    **结论**：交叉项只由相位差决定，因而场点出现稳定的亮暗重分布。$\square$

$\Delta\varphi=2m\pi$（$m$ 为整数）时 $I=(A_1+A_2)^2$，$\Delta\varphi=(2m+1)\pi$ 时 $I=(A_1-A_2)^2$；等振幅时 $\gamma=1$，振幅比悬殊时 $\gamma\to0$。两列同频、同振向波的相位差由光程差决定：

$$\Delta\varphi=2\pi\frac{\Delta L}{\lambda_0}=k_0\Delta L,\qquad L=\int n\,\mathrm ds,\quad \Delta L=L_2-L_1,$$

其中 $L$ 为光程，$L_1,L_2$ 为两波各自的光程；稳定条纹的装置与时空相干性见[光的干涉](interference.md)。

!!! abstract "定义 3.2（相干条件与普通光源）"
    产生稳定干涉的必要条件是：(1) 频率相同；(2) 存在相互平行的振动分量；(3) 场点相位差稳定。普通光源的波列持续时间不超过约 $10^{-8}\,\mathrm{s}$，各原子、各次辐射的初相位与振动方向随机，故不同光源乃至同一光源不同部分的相位差迅速随机变化，时间平均后交叉项为零，为非相干叠加 $I=I_1+I_2$；不同频率与正交振动分量的交叉项平均也为零。

两列频率相近的等幅波叠加时，合振幅随时间缓慢变化，形成光学拍；准单色波包的相干长度与群速度为

$$l_c=\frac{2\pi}{\Delta k_0}=\frac{\lambda_0^2}{\Delta\lambda_0},\qquad n_g=n-\lambda_0\frac{\mathrm dn}{\mathrm d\lambda_0},\qquad v_g=\frac{c}{n_g},\qquad v_p=\frac{c}{n}.$$

其中 $\Delta k_0,\Delta\lambda_0$ 为真空波矢与真空波长的谱宽，$n_g$ 为群折射率。真空中 $v_g=v_p=c$；正常色散（$n$ 随 $\lambda_0$ 增大而减小）时 $v_g<v_p$。色散介质中能量与信息沿波包传播，实验通常测得群速度，色散与相速度的细节见[光的吸收、色散与散射](absorption-dispersion-scattering.md)。

## 4. 偏振态与马吕斯定律

干涉与衍射只证明光有波动性，偏振现象才证明光是横波：电矢量在垂直于传播方向的平面内有两个自由度。旋转检偏器时透射光强的变化是最直接的偏振检验，但并非所有偏振态都能仅凭它区分。

!!! abstract "定义 4.1（偏振态与偏振度）"
    电矢量端点随时间的变化方式称偏振态。自然光各振动方向的振幅相等且无固定相位关系，可分解为两个振幅相等、振动垂直、相位无关的线偏振光。设两正交横向分量的初相位为 $\varphi_x,\varphi_y$，相位差 $\delta=\varphi_y-\varphi_x$：线偏振光的电矢量始终在同一振动面内（两分量同相、反相或一个分量为零）；圆偏振光的两正交分量振幅相等、相位差 $\delta=\pm\pi/2$；其余情形（两分量的振幅与相位差取其他值）下电矢量端点描出椭圆，称椭圆偏振光。部分偏振光某一方向占优；转动检偏器时测得的最大、最小透射光强为 $I_{\max},I_{\min}$，偏振度 $P=(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$，自然光 $P=0$、线偏振光 $P=1$。在 $e^{-i\omega t}$ 约定下，$\delta=\pm\pi/2$ 区分两组旋向，比较旋向须注明观察方向；圆偏振光经理想偏振片后光强恒为入射的 $1/2$。

!!! abstract "定理 4.1（马吕斯定律）"
    光强为 $I_0$ 的线偏振光通过透振方向与其振动面成 $\alpha$ 角的理想检偏器后，

    $$I=I_0\cos^2\alpha.$$

    $\alpha=0$ 时最强，$\alpha=\pi/2$ 时消光。

??? note "证明"
    **要证**：线偏振光经检偏器后 $I=I_0\cos^2\alpha$。

    **已知**：入射光为线偏振光，电矢量振幅为 $E_0$，其方向与检偏器透振方向成 $\alpha$ 角；检偏器只透过平行于透振方向的分量；光强与振幅平方成正比。

    **第一步（投影）**：透射振幅 $E=E_0\cos\alpha$。

    **第二步（求强度）**：$I/I_0=E^2/E_0^2=\cos^2\alpha$，$\alpha=\pi/2$ 时消光。

    **结论**：马吕斯定律成立。$\square$

自然光通过理想起偏器后透射光强为入射的 $1/2$；转动检偏器一周，线偏振光出现两次最强、两次消光，部分偏振光只有强弱变化而无消光，圆偏振光强度不变。自然光与圆偏振光可在检偏器前插入四分之一波片区分。偏振态的检验、斯托克斯参量、晶体双折射、波片与偏振光干涉见[偏振与双折射](polarization.md)。

## 5. 界面的反射与折射：菲涅耳公式

反射、折射定律只给出传播方向；能量如何分配、相位是否跃变、偏振态如何改变，需要界面切向电场与磁场的连续性。把电矢量分解为垂直入射面的 s 分量与平行入射面的 p 分量，二者在界面上独立反射、折射，这正是菲涅耳公式可以分别写出的原因。

!!! abstract "定义 5.1（s、p 分量与振幅、能流反射率）"
    以入射面为参考，电矢量垂直入射面的分量为 s 分量、平行入射面的分量为 p 分量；每束光的 p、s、k 构成右手正交系。设入射、折射介质折射率为 $n_1,n_2$，入射角、折射角为 $\theta_1,\theta_2$。以复振幅 $\tilde E$ 表示电矢量的 s 或 p 分量，定义振幅反射率 $r=\tilde E'/\tilde E$、振幅透射率 $t=\tilde E''/\tilde E$（$\tilde E,\tilde E',\tilde E''$ 为入射、反射、透射复振幅，对 s、p 分别定义），光强反射率 $R=|r|^2$，能流透射率

    $$T=\frac{n_2\cos\theta_2}{n_1\cos\theta_1}|t|^2,$$

    非铁磁介质中能量守恒给 $R+T=1$。p、s 分量在界面独立反射与折射；$r$ 的符号以该右手系为准，比较反射前后的相位时须让 p 基矢随各自的波分别取向。

!!! abstract "定理 5.1（菲涅耳公式）"
    设单色平面波由折射率 $n_1$ 的介质入射到折射率 $n_2$ 的介质，两侧均为均匀非铁磁介质，界面为光滑平面，入射角、折射角为 $\theta_1,\theta_2$，$n_1\sin\theta_1=n_2\sin\theta_2$。由界面切向电场、磁场连续得

    $$r_s=\frac{n_1\cos\theta_1-n_2\cos\theta_2}{n_1\cos\theta_1+n_2\cos\theta_2}=\frac{\sin(\theta_2-\theta_1)}{\sin(\theta_2+\theta_1)},\quad r_p=\frac{n_2\cos\theta_1-n_1\cos\theta_2}{n_2\cos\theta_1+n_1\cos\theta_2}=\frac{\tan(\theta_1-\theta_2)}{\tan(\theta_1+\theta_2)},$$

    $$t_s=\frac{2n_1\cos\theta_1}{n_1\cos\theta_1+n_2\cos\theta_2},\qquad t_p=\frac{2n_1\cos\theta_1}{n_2\cos\theta_1+n_1\cos\theta_2}.$$

??? note "推导"
    **目标**：由界面切向场连续导出 s、p 偏振的菲涅耳公式。

    **已知**：取入射面为 $x$-$z$ 平面，界面为 $z=0$；入射、反射、折射波满足反射与折射定律；切向电场与切向磁场连续；各波局域坐标按 p、s、k 右手系，非铁磁介质中 $\tilde H=n\tilde E/Z_0$（$\tilde H$ 为磁场复振幅，$Z_0=\sqrt{\mu_0/\epsilon_0}$ 为真空波阻抗，$\epsilon_0$ 为真空介电常量），入射、反射、透射复振幅分别为 $\tilde E_1,\tilde E_1',\tilde E_2$。

    **第一步（s 偏振）**：$\tilde E$ 沿 y，切向电场连续给 $\tilde E_1+\tilde E_1'=\tilde E_2$；切向磁场连续给 $n_1(\tilde E_1-\tilde E_1')\cos\theta_1=n_2\tilde E_2\cos\theta_2$。消去 $\tilde E_2$ 得 $r_s$，代回得 $t_s$。

    **第二步（p 偏振）**：$\tilde H$ 沿 y，$n_1(\tilde E_1+\tilde E_1')=n_2\tilde E_2$；切向电场连续给 $(\tilde E_1-\tilde E_1')\cos\theta_1=\tilde E_2\cos\theta_2$。消去 $\tilde E_2$ 得 $r_p$，代回得 $t_p$。

    **结论**：四式即菲涅耳公式；正入射时与能量守恒 $R+T=1$ 一致。$\square$

令 $r_p=0$ 得布儒斯特角 $\tan\theta_B=n_2/n_1$；此时 $\theta_B+\theta_2=\pi/2$，反射光只含 s 分量，折射光仍为部分偏振但偏振度最大。空气—玻璃界面 $\theta_B\approx56.3^\circ$（光由玻璃射向空气时为 $33.7^\circ$），用于偏振分束器、玻片堆与激光布儒斯特窗。正入射时 $R=((n_2-n_1)/(n_2+n_1))^2$，空气到 $n=1.5$ 玻璃约 $4\%$。

外反射（$n_1<n_2$）在正入射和掠入射都有半波损失：$r_s<0$ 表示 s 分量相位跃变 $\pi$，等效于光程差附加 $\lambda_0/2$；内反射正入射无半波损失，透射光在所有情形都无半波损失。正入射下，p 分量按右手系比较时 $r_p$ 与 $r_s$ 符号相反，物理相位跃变相同。

当 $n_1>n_2$ 且 $\theta_1>\theta_c=\arcsin(n_2/n_1)$ 时发生全反射：$r_s,r_p$ 变为复数，s、p 相移不同，线偏振光一般变为椭圆偏振光；全反射相移与波片器件见[偏振与双折射](polarization.md)。全反射时第二介质（取 $z>0$）中仍有电磁场：法向波矢变为纯虚数。写 $k_{2z}=i\kappa$、$k_{2x}=k_1\sin\theta_1$，其中 $k_1=2\pi/\lambda_1$、$\lambda_1=\lambda_0/n_1$，则

$$\kappa=\frac{2\pi}{\lambda_1}\sqrt{\sin^2\theta_1-n_{21}^2},\qquad d_z=\frac1\kappa,\qquad n_{21}=\frac{n_2}{n_1}.$$

第二介质中的复振幅为 $\tilde{\boldsymbol E}_2=\tilde{\boldsymbol E}_{20}e^{-\kappa z}e^{ik_{2x}x}$（$\tilde{\boldsymbol E}_{20}$ 为 $z=0$ 处的复振幅），对应场随 $e^{-i\omega t}$ 振荡：沿界面传播、法向指数衰减，称隐失波，穿透深度 $d_z$ 仅波长量级，沿法向的平均能流为零。当另一折射率较高的介质靠近到间距小于 $d_z$ 时，隐失波可耦合过去使全反射受抑，称受抑全反射（光子隧道效应），用于波导耦合、近场扫描显微镜与表面等离激元激发。界面切向场连续与介质宏观场的关系见[多极展开、电介质与宏观电磁场](../electromagnetism/multipoles-dielectrics.md)。

## 6. 相位梯度超表面：广义反射与折射

若界面并非均匀平面，而是由亚波长单元排布，反射与折射波前会获得额外的突变相位；此时边界条件不再只给出经典定律。把每个单元看作可独立调节相位、振幅与偏振的次波源，就能在亚波长厚度内实现光束偏折、聚焦与全息。

!!! abstract "定义 6.1（界面相位突变与相位梯度）"
    在界面 $z=0$ 上引入沿 $x$ 方向的相位突变 $\varphi(x)$：透射或反射波相对入射波在该点额外获得相位 $\varphi(x)$。单位长度的相位变化 $\mathrm d\varphi/\mathrm dx$ 称相位梯度；适用条件为单元尺度远小于波长、局域相位近似成立，且入射波为单色平面波。

!!! abstract "定理 6.1（广义折射与反射定律）"
    设在 $z=0$ 界面上沿 $x$ 方向存在相位突变 $\varphi(x)$，入射角、透射角与反射角 $\theta_i,\theta_t,\theta_r$ 均在 $x$-$z$ 平面内自法线量起；两侧折射率为 $n_i,n_t$。切向相位匹配给出

    $$n_t\sin\theta_t-n_i\sin\theta_i=\frac{\lambda_0}{2\pi}\frac{\mathrm d\varphi}{\mathrm dx},\qquad \sin\theta_r-\sin\theta_i=\frac{\lambda_0}{2\pi n_i}\frac{\mathrm d\varphi}{\mathrm dx}.$$

    $\mathrm d\varphi/\mathrm dx=0$ 时退化为通常的折射、反射定律；相位梯度提供额外切向波矢，可把光束偏折到设计方向。

??? note "推导"
    **目标**：由界面切向相位匹配导出广义折射、反射定律。

    **已知**：$k_0=2\pi/\lambda_0$；界面附加相位为 $\varphi(x)$；界面两侧切向相位连续。

    **第一步（透射）**：令 $k_0n_t\sin\theta_t\,x=k_0n_i\sin\theta_i\,x+\varphi(x)$，对 $x$ 求导得 $k_0n_t\sin\theta_t=k_0n_i\sin\theta_i+\mathrm d\varphi/\mathrm dx$。

    **第二步（反射）**：反射波与入射波在同一介质，$k_0n_i\sin\theta_r\,x=k_0n_i\sin\theta_i\,x+\varphi(x)$，求导得 $k_0n_i(\sin\theta_r-\sin\theta_i)=\mathrm d\varphi/\mathrm dx$。

    **结论**：除以 $k_0$（反射再除以 $n_i$）即得广义定律；$\mathrm d\varphi/\mathrm dx=0$ 回到经典情形。$\square$

相位梯度超表面由亚波长金属或介质单元排布而成；V 形天线、柱状颗粒可在 $0$ 到 $2\pi$ 内调相，用于光束偏折、超透镜聚焦、全息与结构光。单元间耦合与转换效率是实际限制。本页限于线性、弱场模型；激光与光量子内容见[激光与光的量子性](lasers-quantum-light.md)。

## 例题

!!! example "例 2.1（高斯光束的束宽与发散角）"
    氦氖激光的真空波长 $\lambda_0=632.8\,\mathrm{nm}$（空气中取 $\lambda\approx\lambda_0$），束腰半径 $w_0=0.50\,\mathrm{mm}$。求瑞利长度 $z_R$、远场发散半角 $\theta$ 以及 $z=z_R$ 处的束宽 $w$。

??? note "解答"
    **第一步（列式）**：$z_R=\pi w_0^2/\lambda$，远场发散半角 $\theta=\lambda/(\pi w_0)$，束宽 $w(z)=w_0\sqrt{1+(z/z_R)^2}$。

    **第二步（代入）**：$z_R=\pi(0.50\times10^{-3})^2/(632.8\times10^{-9})=1.24\,\mathrm{m}$；$\theta=632.8\times10^{-9}/(\pi\times0.50\times10^{-3})=4.03\times10^{-4}\,\mathrm{rad}$，约 $0.0231^\circ$；在 $z=z_R$ 处 $w=\sqrt2\,w_0=0.707\,\mathrm{mm}$。

    **结论**：瑞利长度约 $1.24\,\mathrm{m}$；远场光斑随距离线性展宽，束腰越细发散越快。

!!! example "例 5.1（全反射与隐失波的穿透深度）"
    氦氖激光（$\lambda_0=632.8\,\mathrm{nm}$）从 $n_1=1.52$ 的玻璃以 $45^\circ$ 射向空气。求临界角、隐失波的衰减系数与穿透深度。

??? note "解答"
    **第一步（判据）**：$\theta_c=\arcsin(1/1.52)=41.1^\circ<45^\circ$，发生全反射；$n_{21}=1/1.52$。

    **第二步（列式与代入）**：$\sin^2\theta_1-n_{21}^2=0.5-0.4328=0.0672$；玻璃中 $\lambda_1=\lambda_0/n_1=416.3\,\mathrm{nm}$；$\kappa=(2\pi/\lambda_1)\sqrt{0.0672}=3.91\times10^6\,\mathrm{m^{-1}}$；$d_z=1/\kappa=0.256\,\mu\mathrm{m}$。

    **结论**：隐失波沿界面传播，法向振幅在约 $0.26\,\mu\mathrm{m}$ 内衰减到 $1/e$；沿法向无净能流。

## 习题

1. 真空中在 $x$-$z$ 平面内与 $z$ 轴成 $30^\circ$、向 $+z$ 方向传播的单色平面波，振幅为 $A$、初相位为 0、真空波长为 $\lambda_0$。求波矢分量及 $z=0$ 平面上的复振幅。
2. 光从空气以 $45^\circ$ 入射到 $n=1.5$ 的玻璃，求 $r_s,r_p$、$R_s,R_p$ 与自然光总反射率；能否发生全反射？

??? note "习题答案"
    **1.** $k=2\pi/\lambda_0$，$k_x=k\sin30^\circ=\pi/\lambda_0$，$k_y=0$，$k_z=k\cos30^\circ=\sqrt{3}\pi/\lambda_0$；$z=0$ 平面上 $\tilde U(x,y)=Ae^{i\pi x/\lambda_0}$。

    **2.** $\theta_2=\arcsin(\sin45^\circ/1.5)=28.1^\circ$；$r_s=-0.3033$，$R_s=9.20\%$；$r_p=0.0920$，$R_p=0.847\%$；自然光 $R=(9.20\%+0.847\%)/2=5.02\%$。光从光疏介质射向光密介质，不会发生全反射。

## 相关页面

- 本区目录：[光学](index.md)：本区知识点的定位与阅读顺序。
- 后续：[光的衍射](diffraction.md)：本页的复振幅叠加与界面相位进入远场衍射、分辨本领与光栅。
- 数学工具：[复变函数](../../math/complex-analysis/index.md)：复振幅、相位与叠加的复数运算。
