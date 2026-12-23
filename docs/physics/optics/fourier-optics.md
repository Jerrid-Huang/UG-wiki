# 傅里叶变换光学与传递函数

把衍射屏的复振幅透过率看成空间函数，夫琅禾费衍射就是它的傅里叶变换；若用透镜把频谱面与物面、像面共轭起来，就可以在频谱面上改变信息，从而实现空间滤波。对于相干照明，成像系统是复振幅的线性系统；对于不相干照明，强度分布在等晕区内是物面强度与点扩展函数的卷积，其频谱之比由光学传递函数描述。全页按屏函数与空间频谱、夫琅禾费衍射、空间滤波、点扩展函数与光学传递函数、相干信息处理的顺序展开。

!!! tip "前置与后续"
    前置：[光的衍射](diffraction.md)中的惠更斯-菲涅耳原理与夫琅禾费衍射，[光的电磁理论与叠加](electromagnetic-waves.md)中的复振幅与相因子。后续：[全息术](holography.md)、[激光与光的量子性](lasers-quantum-light.md)。

## 1. 衍射屏、屏函数与相位变换

衍射可看成屏对波前复振幅的改变：以屏为界，屏前是入射场，屏后是透射场，屏的作用集中在一个复函数中。把波场分解为平面波或球面波只需比较相因子：斜向平面波带线性相因子，轴上发散与会聚球面波带符号相反的二次相因子。看到线性相因子可判断为斜向平面波，看到二次相因子可判断为球面波，这正是分析薄透镜与棱镜的出发点。

!!! abstract "定义 1.1（屏函数）"
    设屏面坐标为 $(x,y)$，屏前的入射波前为 $\tilde U_1(x,y)$，屏后的透射（或反射）波前为 $\tilde U_2(x,y)$；复振幅略去时间因子 $e^{-\mathrm i\omega t}$，$\omega$ 为角频率。定义屏函数

    $$\tilde t(x,y)=\frac{\tilde U_2(x,y)}{\tilde U_1(x,y)}.$$

    $|\tilde t|$ 随位置变化的屏称为振幅型衍射屏（如圆孔、黑白光栅）；辐角随位置变化而模为常数的屏称为相位型衍射屏（如透镜、棱镜、相位板）。

屏函数把衍射问题归结为屏前后两个波前之比：振幅型屏直接调制光强分布，相位型屏只改变波前形状而不改变振幅。

!!! abstract "定理 1.1（薄透镜的相位变换）"
    在空气中，傍轴薄透镜的复振幅透过率为

    $$\tilde t_L(x,y)=\exp\left[-\mathrm i k\frac{x^2+y^2}{2F}\right],\qquad \frac1F=(n_L-1)\left(\frac1{r_1}-\frac1{r_2}\right),$$

    其中 $F$ 为透镜焦距，$n_L$ 为透镜材料折射率，$r_1,r_2$ 为两球面曲率半径，$k=2\pi/\lambda$ 为波数，$\lambda$ 为波长。正入射的平面波经过透镜后变为会聚于后焦点的球面波。

??? note "推导"
    **目标**：由透镜厚度变化造成的光程差导出二次相位因子与磨镜者公式。

    **已知**：
    1. 透镜很薄，且在傍轴孔径内，入射点与出射点横向坐标近似相同；
    2. 透镜材料折射率为 $n_L$，两球面曲率半径为 $r_1,r_2$，透镜置于空气中，忽略反射与吸收；
    3. 以中心厚度为基准，边缘变薄造成的光程差由几何关系给出。

    **第一步（几何关系）**：前后两球面造成的矢高为 $\Delta_1\approx(x^2+y^2)/(2r_1)$ 与 $\Delta_2\approx-(x^2+y^2)/(2r_2)$，总厚度变化为 $\Delta_1+\Delta_2$。

    **第二步（光程与相位）**：光程变化为 $(n_L-1)(\Delta_1+\Delta_2)$，相应相位为 $-k(n_L-1)(\Delta_1+\Delta_2)$，忽略与横向坐标无关的常数相位。

    **第三步（代入化简）**：代入 $\Delta_1+\Delta_2$，得 $\varphi_L=-k(x^2+y^2)[(n_L-1)(1/r_1-1/r_2)]/2=-k(x^2+y^2)/(2F)$，故 $\tilde t_L=\exp(\mathrm i\varphi_L)$。

    **结论**：薄透镜等价于二次相位变换屏，其焦距由 $1/F=(n_L-1)(1/r_1-1/r_2)$ 给出；傍轴近似要求孔径内 $x,y\ll r_1,r_2$。$\square$

薄透镜的二次相位变换只在傍轴、薄透镜近似下成立；它给透射波前附加二次相位，是傍轴成像的基本元件。

对于顶角为 $\alpha$ 的薄楔形棱镜，相位变换函数为 $\tilde t_P=\exp[-\mathrm i k(n_L-1)\alpha x]$，它使平面波方向偏转 $\theta_P\approx(n_L-1)\alpha$，只改变相位而不改变振幅，是典型的相位型屏。

## 2. 空间频率与傅里叶变换

空间周期 $d$ 的倒数是空间频率 $f=1/d$，单位常取 $\mathrm{mm}^{-1}$ 或 $\mathrm{m}^{-1}$。二维平面上，沿 $x,y$ 方向的空间频率记为 $f_x,f_y$，具有线性相因子 $\exp[\mathrm i2\pi(f_xx+f_yy)]$ 的波是传播方向满足 $\sin\theta_x=\lambda f_x$、$\sin\theta_y=\lambda f_y$ 的平面波，其中 $\theta_x,\theta_y$ 为波矢在 $xz$、$yz$ 平面内与 $z$ 轴的夹角；空间频率越高，对应平面波偏离光轴越远。

!!! abstract "定义 2.1（傅里叶变换与傅里叶级数）"
    二维函数 $g(x,y)$ 的傅里叶变换及其逆变换为

    $$G(f_x,f_y)=\iint_{-\infty}^{\infty}g(x,y)\exp[-\mathrm i2\pi(f_xx+f_yy)]\,\mathrm dx\,\mathrm dy,$$

    $$g(x,y)=\iint_{-\infty}^{\infty}G(f_x,f_y)\exp[\mathrm i2\pi(f_xx+f_yy)]\,\mathrm df_x\,\mathrm df_y.$$

    记该变换为 $\mathcal F\{\cdot\}$。周期为 $d$ 的一维函数可展开为傅里叶级数 $g(x)=\sum_n c_n\exp(\mathrm i2\pi n x/d)$，其中 $c_n=d^{-1}\int_{-d/2}^{d/2}g(x)\exp(-\mathrm i2\pi n x/d)\,\mathrm dx$。周期函数的频谱是分立谱，非周期函数的频谱是连续谱。

傅里叶变换是线性运算，常用性质包括：平移 $g(x-x_0)\leftrightarrow G(f)e^{-\mathrm i2\pi f x_0}$；缩放 $g(ax)\leftrightarrow |a|^{-1}G(f/a)$；微分 $g'(x)\leftrightarrow \mathrm i2\pi fG(f)$；以及卷积定理 $\mathcal F\{g*h\}=\mathcal F\{g\}\mathcal F\{h\}$。光学成像中的卷积与滤波运算正是建立在这些性质之上。

!!! abstract "定义 2.2（δ 函数及其频谱）"
    δ 函数满足 $\delta(x)=0\ (x\ne0)$、$\int_{-\infty}^{\infty}\delta(x)\,\mathrm dx=1$ 以及筛选性质 $\int g(x)\delta(x-x_0)\,\mathrm dx=g(x_0)$。其傅里叶变换为

    $$\mathcal F\{\delta(x-x_0)\}=\exp(-\mathrm i2\pi f_x x_0),$$

    周期点阵（梳状函数）的频谱仍为梳状函数：$\sum_n\delta(x-nd)\leftrightarrow d^{-1}\sum_m\delta(f_x-m/d)$。

本页取 $\operatorname{rect}(x/a)=1$（$|x|<a/2$）、其余为零，$\operatorname{sinc}u=\sin(\pi u)/(\pi u)$。几种典型函数的变换为：矩形函数 $\operatorname{rect}(x/a)\leftrightarrow a\operatorname{sinc}(af_x)$；高斯函数 $\exp(-\pi x^2)\leftrightarrow\exp(-\pi f_x^2)$；常数 $1\leftrightarrow\delta(f_x)$；余弦 $\cos(2\pi f_0x)\leftrightarrow\frac12[\delta(f_x-f_0)+\delta(f_x+f_0)]$（$f_0$ 为空间频率）。可见空间上越窄的结构，其频谱越宽。

## 3. 夫琅禾费衍射的傅里叶分析

在夫琅禾费（远场）条件下，衍射积分中的球面因子可作远场展开，场点只通过线性相因子与原波前联系。由此，位于透镜前焦面的衍射屏在后焦面上给出屏函数的傅里叶变换；对正弦光栅，这一变换只保留 0 级与 $\pm1$ 级三列平面波。

!!! abstract "定理 3.1（夫琅禾费衍射的傅里叶变换）"
    用单位振幅平面波正入射照明置于焦距为 $F$ 的薄透镜前焦面的衍射屏，屏函数为 $\tilde t(x,y)$；在夫琅禾费（远场）条件下，后焦面 $(x',y')$ 上的复振幅为

    $$\tilde U(x',y')=C\iint\tilde t(x,y)\exp\left[-\mathrm i2\pi\left(\frac{x x'}{\lambda F}+\frac{y y'}{\lambda F}\right)\right]\,\mathrm dx\,\mathrm dy,$$

    其中 $C$ 为与坐标无关的复常数，空间频率与焦面坐标满足 $f_x=x'/(\lambda F)$、$f_y=y'/(\lambda F)$。

??? note "推导"
    **目标**：导出前焦面屏函数 $\tilde t$ 与后焦面复振幅的傅里叶变换关系。

    **已知**：
    1. 屏函数（定义 1.1）与薄透镜相位变换（定理 1.1）；
    2. 傍轴菲涅耳衍射积分与夫琅禾费远场条件；
    3. 从屏到透镜、再从透镜到后焦面的距离均为 $F$。

    **第一步（消去二次相位）**：屏后场 $\tilde t$ 经距离 $F$ 传播到透镜的二次相位与透镜相位相消；再从透镜传播到后焦面时，二次相位在积分中抵消。

    **第二步（取远场线性核）**：在夫琅禾费条件下保留线性相位，积分核化为 $\exp[-\mathrm i2\pi(xx'+yy')/(\lambda F)]$，与坐标无关的振幅与相位并入 $C$。

    **结论**：后焦面复振幅是屏函数的傅里叶变换；远场条件不满足时须保留菲涅耳二次相位。$\square$

强度 $|\tilde U|^2$ 正比于屏函数的功率谱；一次衍射若只记录强度，相位信息会丢失，要保存并再处理完整频谱，需借助全息或相位补偿方法。

!!! abstract "定理 3.2（正弦光栅的衍射场）"
    振幅为 $A$ 的平面波正入射到正弦光栅 $\tilde t(x)=t_0+t_1\cos(2\pi f_0x+\varphi_0)$，透射场为三列平面波：0 级沿原方向，$\pm1$ 级方向满足 $\sin\theta_{\pm1}=\pm f_0\lambda$，振幅分别为 $At_0$ 与 $\frac12At_1$。其中 $t_0,t_1$ 为实常数，$f_0$ 为光栅空间频率，$\varphi_0$ 为初相位。

??? note "推导"
    **目标**：将正弦光栅的透射场展开为平面波，求各级方向与振幅。

    **已知**：
    1. 入射场为振幅 $A$ 的正入射平面波，$\tilde U_1=A$；
    2. 屏函数 $\tilde t=t_0+t_1\cos(2\pi f_0x+\varphi_0)$。

    **第一步（欧拉展开）**：用欧拉公式，$\tilde t=t_0+\frac{t_1}{2}\exp[\mathrm i(2\pi f_0x+\varphi_0)]+\frac{t_1}{2}\exp[-\mathrm i(2\pi f_0x+\varphi_0)]$。

    **第二步（比较相因子）**：透射场 $\tilde U_2=A\tilde t$ 的各项含线性相因子 $\exp(\pm\mathrm i2\pi f_0x)$；与平面波相因子 $\exp(\mathrm i k\sin\theta\,x)$ 比较（设该级方向与光轴夹角为 $\theta$），得 $\sin\theta_{\pm1}=\pm f_0\lambda$。

    **第三步（读取系数）**：两项的系数分别为 $A t_1/2$，0 级系数为 $A t_0$。

    **结论**：正弦光栅产生 0 级与一对 $\pm1$ 级平面波，方向由光栅方程给出，振幅由频谱系数决定。$\square$

对任意周期光栅 $\tilde t(x)=\sum_n c_n\exp(\mathrm i2\pi n x/d)$，第 $n$ 级方向由光栅方程 $\sin\theta_n=n\lambda/d$ 给出，强度正比于 $|c_n|^2$，并受单缝因子调制。当 $d<\lambda$ 时，$\pm1$ 级的 $\sin\theta$ 大于 1，不再对应传播波，而成为沿界面指数衰减的隐失波；这说明用波长 $\lambda$ 的光进行远场衍射分析，空间分辨率的极限在 $\lambda$ 的量级。

## 4. 阿贝成像原理与空间滤波

阿贝把相干成像分解为两步：入射光经物平面发生夫琅禾费衍射，在后焦面上形成一系列衍射斑（分频）；各衍射斑作为次波源在像平面上相干叠加（合成）。透镜有限的口径只能接收有限范围的衍射角，相当于一个低通滤波器；丢失的高频信息决定像面的细节分辨。

!!! abstract "定义 4.1（空间滤波）"
    在成像系统的频谱面（坐标为 $\xi,\eta$）放置透过率函数为 $\tilde t_T(\xi,\eta)$ 的光阑或相位板，使入射频谱 $\tilde S(\xi,\eta)$ 变为 $\tilde S\tilde t_T$，从而有选择地提取、阻挡或改变某些空间频率，这种操作称为空间滤波（光学滤波）。

滤波器可以是衰减某些频率的振幅型掩模，也可以是改变某些频率相位的相位板；二者都在频谱面上直接修改复振幅。

!!! abstract "定理 4.1（4F 系统的滤波成像）"
    在相干照明下，焦距均为 $F$ 的薄透镜 $L_1,L_2$ 共焦放置，物面（复振幅 $\tilde U_O(x,y)$）在 $L_1$ 的前焦面、像面 $(x',y')$ 在 $L_2$ 的后焦面，则两透镜间的公共焦面是频谱面。在频谱面（坐标为 $\xi,\eta$）放入透过率 $\tilde t_T(\xi,\eta)$ 的滤波器后，像面复振幅 $\tilde U_I(x',y')$ 满足

    $$\tilde U_I(x',y')\propto\mathcal F\left\{\mathcal F\{\tilde U_O(x,y)\}\tilde t_T(\xi,\eta)\right\},$$

    无滤波器时成倒立等大的像；有滤波器时，像面复振幅等于滤波后频谱的傅里叶变换，等价于物函数与滤波器逆变换的卷积（带坐标反转），细节按频谱响应被改造。

??? note "证明"
    **要证**：4F 系统在无滤波时成倒立等大的像；有滤波时像面复振幅等于滤波后频谱的傅里叶变换，等价于物函数与滤波器逆变换的卷积（带坐标反转）。

    **已知**：
    1. 夫琅禾费衍射的傅里叶变换关系（定理 3.1）与薄透镜相位变换（定理 1.1）；
    2. 物面在 $L_1$ 前焦面，像面在 $L_2$ 后焦面，两透镜共焦且焦距均为 $F$；
    3. 傅里叶变换的卷积定理与 $\mathcal F\{\mathcal F\{g\}\}=g(-x,-y)$。

    **第一步（分频）**：物面复振幅 $\tilde U_O$ 经 $L_1$ 在后焦面形成频谱 $\mathcal F\{\tilde U_O\}$，谱面坐标按 $f_x=\xi/(\lambda F)$、$f_y=\eta/(\lambda F)$ 标定。

    **第二步（滤波与再变换）**：频谱乘以 $\tilde t_T$ 后经 $L_2$ 再作一次傅里叶变换，像面复振幅正比于 $\mathcal F\{\mathcal F\{\tilde U_O\}\tilde t_T\}$。

    **结论**：无滤波时由 $\mathcal F\{\mathcal F\{\tilde U_O\}\}=\tilde U_O(-x,-y)$ 得到倒立等大的像；有滤波时等价于与滤波器逆变换的卷积（带坐标反转）。$\square$

常见的空间滤波器包括：低通滤波器（中心开小孔、只让低频通过）使图像变模糊、去除细纹与噪声；高通滤波器（挡掉中心零级、让高频通过）突出边缘与轮廓，形成暗场像；带通滤波器只保留某一频带；取向不同的光栅片则可用于分光与彩色编码。网格实验表明，只让中央竖直列衍射斑通过，像面上只剩横向网纹；挡掉由规则网格产生的分立谱而保留弥漫的污点频谱，还能从图像中提取或去除污点。

相衬法把透明相位物转换为强度像。对弱相位物 $\tilde t=\exp(\mathrm i\varphi)\approx1+\mathrm i\varphi$（$\varphi\ll1$），设照明振幅为 $A$，用相位板把零级衍射移相 $\delta_0$，像面强度为

$$I(x',y')\approx A^2[1+2\varphi(x',y')\sin\delta_0],$$

从而相位起伏被线性地转为强度起伏；取 $\delta_0=\pi/2$ 时对比度最大。这就是相衬显微镜的基本原理，它把不可见的相位信息变成了可见的明暗结构。

## 5. 点扩展函数、卷积与传递函数

实际光学系统不可能把物点成一点：光瞳衍射、几何像差和介质不均匀都会使点物在像面上扩展成一个晕斑。在傍轴区域的等晕区（点扩展函数不随物点位置改变的像面区域）内，不相干成像系统在强度上成为线性空不变系统，从而可以用卷积与传递函数描述。

!!! abstract "定义 5.1（点扩展函数）"
    物面上位于 $(x,y)$ 的点源在像面上造成的强度分布称为点扩展函数 $h(x,y;x',y')$，常取功率归一化 $\iint h\,\mathrm dx'\mathrm dy'=1$。在等晕区内它只依赖于相对坐标，$h(x,y;x',y')=h(x'-x,y'-y)$。仅由半径为 $r_0$ 的圆孔衍射造成、像距为 $s'$ 时，点扩展函数为艾里斑：

    $$h(r)\propto\left[\frac{2J_1(\alpha)}{\alpha}\right]^2,\qquad \alpha=\frac{2\pi r_0}{\lambda s'}\sqrt{(x')^2+(y')^2},$$

    其中 $r=\sqrt{(x')^2+(y')^2}$，$J_1$ 为一阶第一类贝塞尔函数。

点扩展函数越窄，系统能分辨的细节越细；功率归一化保证点源的总像功率不因卷积而改变。

!!! abstract "定理 5.1（等晕区内的卷积关系）"
    在非相干照明、等晕区内，物面强度分布 $I_0(x,y)$ 与像面强度分布 $I_1(x',y')$ 满足

    $$I_1(x',y')=\iint I_0(x,y)h(x'-x,y'-y)\,\mathrm dx\,\mathrm dy=I_0*h.$$

??? note "证明"
    **要证**：在非相干照明、等晕区内，$I_1(x',y')=\iint I_0(x,y)h(x'-x,y'-y)\,\mathrm dx\,\mathrm dy$。

    **已知**：
    1. 各物点独立发光，像面强度等于各物点贡献的非相干叠加；
    2. 由定义 5.1，点扩展函数归一化，且在等晕区内只依赖相对坐标 $h(x'-x,y'-y)$。

    **第一步（面元贡献）**：物面面元 $\mathrm dx\,\mathrm dy$ 发出的光功率为 $I_0(x,y)\,\mathrm dx\,\mathrm dy$，它在像面的强度贡献为 $I_0(x,y)h(x'-x,y'-y)\,\mathrm dx\,\mathrm dy$。

    **第二步（积分叠加）**：对所有物点积分，得 $I_1(x',y')=\iint I_0(x,y)h(x'-x,y'-y)\,\mathrm dx\,\mathrm dy$。

    **结论**：$I_1=I_0*h$，非相干成像在等晕区内是强度卷积。$\square$

对卷积取傅里叶变换，乘积关系给出 $\tilde I_1(f_x,f_y)=\tilde I_0(f_x,f_y)\tilde H(f_x,f_y)$；由此定义光学传递函数：

!!! abstract "定义 5.2（光学传递函数）"
    在非相干照明、等晕区内，像面强度频谱与物面强度频谱之比称为光学传递函数（optical transfer function，OTF）：

    $$\tilde H(f_x,f_y)=\frac{\tilde I_1(f_x,f_y)}{\tilde I_0(f_x,f_y)}=\iint h(x,y)\exp[-\mathrm i2\pi(f_xx+f_yy)]\,\mathrm dx\,\mathrm dy.$$

    其模 $|\tilde H|$ 称为调制传递函数（modulation transfer function，MTF），辐角称为相位传递函数（phase transfer function，PTF）；归一化后 $\tilde H(0,0)=1$。

对衍射受限的圆形光瞳（半径 $r_0$，像距 $s'$），非相干 OTF 是归一化光瞳函数的自相关，结果为

$$\tilde H(\rho)=\frac2\pi\left[\arccos\frac{\rho}{2r_0}-\frac{\rho}{2r_0}\sqrt{1-\left(\frac{\rho}{2r_0}\right)^2}\right],\qquad \rho=\lambda s'\sqrt{f_x^2+f_y^2},$$

其中 $\rho\le2r_0$，$\rho>2r_0$ 时为零。像方截止频率为 $2r_0/(\lambda s')$；用数值孔径（numerical aperture，NA）表示，物方非相干截止频率为 $2\mathrm{NA}/\lambda$，相干传递函数的截止频率为 $\mathrm{NA}/\lambda$，这里 $\mathrm{NA}=n\sin u$，$n$ 为物方折射率、$u$ 为半孔径角。宽为 $a,b$ 的矩形光瞳的 OTF 是两方向锯齿函数的乘积：$\tilde H(f_x,f_y)=(1-|\lambda s'f_x|/a)(1-|\lambda s'f_y|/b)$（在 $|\lambda s'f_x|<a$、$|\lambda s'f_y|<b$ 内，否则为零）；一维、宽度为 $a$ 时为 $1-|\lambda s'f|/a$。相干成像的对象是复振幅而非强度：相干传递函数在归一化频率坐标下就是光瞳函数本身，相干点扩展函数是光瞳函数的傅里叶逆变换；其截止频率为 $\mathrm{NA}/\lambda$，只有非相干 OTF 截止频率的一半。

用 OTF 评价像质比单看最小分辨距离更全面：高截止频率意味着能分辨更细的结构，但低频段的 MTF 决定了大块图案的层次与对比度。不同用途的镜头需要在低频对比度与高频分辨力之间取舍。串联系统（透镜、接收器、显示器）的总 OTF 等于各环节 OTF 的乘积；OTF 只适用于等晕区，空变系统需分区处理。

## 6. 相干光学信息处理

4F 系统把频谱面暴露出来，使我们可以用实体掩模或空间光调制器直接修改复振幅频谱。将物函数写在输入面，在频谱面放置滤波器，像面便输出经滤波处理的结果。这一思想可用于图像增强、边缘提取、噪声抑制、相关检测与特征识别，也可用于实现卷积、相关等光学运算。

!!! abstract "定义 6.1（匹配滤波器）"
    对已知目标振幅分布 $t(x,y)$，记其频谱 $\tilde T(f_x,f_y)=\mathcal F\{t\}$；取频谱面透过率 $\tilde t_T(f_x,f_y)=\tilde T^*(f_x,f_y)$，使输出在目标位置达到最大的信噪比与相关峰值，这种滤波器称为匹配滤波器。输出复振幅正比于输入与目标的相关函数。

匹配滤波可以在 4F 系统中用全息方法记录复数透过率，也可以由空间光调制器实时加载。若把待识别图像与参考图像并排放在同一输入面，在变换面记录它们的干涉强度，再作一次傅里叶变换，相关峰就会在输出面上成对出现，这称为联合变换相关器。这类系统已用于字符识别、指纹比对、目标跟踪与光学计算研究；主要限制是相干散斑噪声、对器件对准和光源相干性的高要求，以及复数滤波器的制作难度。

与相干处理相对，非相干成像的线性性体现在强度上，可直接用 OTF 描述；相衬、暗场、微分干涉和偏振干涉等技术则通过改变相位或偏振态把不可见的相位信息转换为强度。全息术则进一步记录和再现完整波前，为复数滤波与三维成像提供了另一条途径。

## 例题

!!! example "例 2.1（单缝的傅里叶变换与衍射图样）"
    宽度为 $a=0.10\,\mathrm{mm}$ 的单缝 $\tilde t(x)=\operatorname{rect}(x/a)$ 置于焦距 $F=0.50\,\mathrm m$ 的透镜前焦面，用 $\lambda=632.8\,\mathrm{nm}$ 的平面波照明。求后焦面的强度分布与第一暗纹位置。

??? note "解答"
    由 $\operatorname{rect}(x/a)\leftrightarrow a\operatorname{sinc}(af_x)$，得

    $$I(x')\propto a^2\operatorname{sinc}^2\left(\frac{a x'}{\lambda F}\right)=\frac{\sin^2(\pi a x'/\lambda F)}{(\pi x'/\lambda F)^2}.$$

    第一暗纹满足 $a x'/(\lambda F)=1$，即 $x'=\lambda F/a=632.8\,\mathrm{nm}\times0.50\,\mathrm m/0.10\,\mathrm{mm}\approx3.16\,\mathrm{mm}$。中央亮斑的半角宽度为 $\lambda/a$。$\square$

!!! example "例 3.1（正弦光栅的衍射级次）"
    正弦光栅 $\tilde t(x)=1+0.5\cos(2\pi f_0x)$，$f_0=50\,\mathrm{mm}^{-1}$，用 $\lambda=632.8\,\mathrm{nm}$ 的平行光正入射，焦距 $F=1.00\,\mathrm m$ 的透镜在后焦面接收。求各衍射斑的位置与相对强度。

??? note "解答"
    0 级在焦面中心，$\pm1$ 级满足 $\sin\theta_{\pm1}=\pm f_0\lambda=50\times10^3\times632.8\times10^{-9}\approx\pm0.03164$，即 $\theta_{\pm1}\approx\pm1.81^\circ$。焦面上斑的位置

    $$x'_{\pm1}\approx F\tan\theta_{\pm1}\approx\pm 1.00\times0.03166\,\mathrm m=\pm31.7\,\mathrm{mm}.$$

    0 级振幅正比于 $t_0=1$，$\pm1$ 级振幅正比于 $t_1/2=0.25$，故 $\pm1$ 级强度为 0 级的 $(0.25)^2=1/16$。$\square$

!!! example "例 5.1（圆孔衍射受限系统的截止频率）"
    某成像透镜直径 $D=5.00\,\mathrm{cm}$、焦距 $F=1.00\,\mathrm m$，物面位于透镜前焦面，用 $\lambda=0.500\,\mu\mathrm m$ 的光照明。分别求相干照明与非相干照明下物方的截止频率和最小可分辨周期。

??? note "解答"
    傍轴近似下 $\mathrm{NA}\approx D/(2F)=0.0250$，故相干截止频率

    $$f_{c,\mathrm{coh}}=\frac{\mathrm{NA}}{\lambda}=\frac{0.0250}{0.500\times10^{-6}\,\mathrm m}=5.00\times10^4\,\mathrm m^{-1}=50.0\,\mathrm{mm}^{-1},$$

    非相干截止频率为其两倍 $f_{c,\mathrm{inc}}=1.00\times10^2\,\mathrm{mm}^{-1}$。对应最小周期分别约 $20.0\,\mu\mathrm m$ 与 $10.0\,\mu\mathrm m$。与圆孔艾里斑判据 $0.61\lambda/\mathrm{NA}\approx12.2\,\mu\mathrm m$ 相比，量级一致。$\square$

## 习题

1. 一维矩形光瞳宽为 $a$。利用光瞳自相关求该系统的非相干 OTF，写出截止频率，并验证 $\tilde H(0)=1$。
2. 在 4F 系统的频谱面上放置一个只允许零级通过的小孔，输入为一维黑白光栅。说明输出像面的强度分布；若改为只允许 $0,\pm1$ 级通过，像有何变化？若遮掉零级呢？
3. 求 $\tilde t(x)=\operatorname{rect}(x/a)\cos(2\pi f_0x)$ 的傅里叶变换，并说明在后焦面上会看到什么图样。

??? note "习题答案"
    **1.** 一维矩形光瞳的归一化自相关为三角形：$\tilde H(f)=1-|\lambda s'f|/a$（$|\lambda s'f|<a$），否则为零。截止频率 $f_c=a/(\lambda s')$，且 $\tilde H(0)=1$。

    **2.** 只让零级通过时，像面是均匀照明，周期性结构完全丢失；让 $0,\pm1$ 级通过时，像面为只含基频的正弦强度分布，明暗边界变模糊；再让更高阶通过则逐步接近原方波。遮掉零级而保留其余级时，像的直流成分消失，明暗发生反转。

    **3.** 由频移定理，$\mathcal F\{\operatorname{rect}(x/a)\cos(2\pi f_0x)\}=\frac a2[\operatorname{sinc}(a(f_x-f_0))+\operatorname{sinc}(a(f_x+f_0))]$。后焦面上是两个中心位于 $x'=\pm\lambda Ff_0$、形状为单缝衍射的亮斑，即单缝图样被光栅空间频率搬移。

## 相关页面

- 本区目录：[本区索引](index.md)：本区 10 页的阅读顺序与信息光学支线。
- 前置与基础：[光的干涉](interference.md)、[光的衍射](diffraction.md)、[光的电磁理论与叠加](electromagnetic-waves.md)：相干叠加、惠更斯-菲涅耳原理与复振幅。
- 后续：[全息术](holography.md)、[激光与光的量子性](lasers-quantum-light.md)：波前记录、三维成像与激光原理。
- 其他视角：[偏振与双折射](polarization.md)、[光的特性](../quantum/light.md)：偏振器件与量子物理课程中的光学概览。
- 数学工具：[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)、[数学物理方法](../../math/math-physics/index.md)、[复变函数](../../math/complex-analysis/index.md)、[线性代数](../../math/linear-algebra/index.md)：傅里叶变换、复振幅与线性系统。
