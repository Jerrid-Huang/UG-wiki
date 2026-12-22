# X 射线谱与 Moseley 定律

X 射线谱是原子内壳层结构最直接的实验窗口：连续谱的短波限只由管电压决定并给出光子能量上限，特征谱线的规律则把周期表中的原子序数与核电荷数联系起来。本页从 X 射线管出发，讨论轫致辐射连续谱、内壳层空位与特征线系、Moseley 定律、吸收边，以及俄歇过程、荧光产额与光电子能谱。本页只讨论 X 射线的产生、吸收与原子内壳层退激发，不涉及晶体结构与原子核过程。

!!! tip "前置与后续"
    前置：[电子自旋与原子能级的精细结构](fine-structure.md)（内壳层 $j$ 分裂与 $K_\alpha$ 双线）、[氢原子与角动量](../quantum/hydrogen.md)（类氢能级与跃迁）、[原子物理](../quantum/atomic-physics.md)（多电子原子与内壳层）。
    后续：[固体物理初步](solid-state.md)（X 射线衍射与晶体结构）、[交换对称性与多电子原子](../quantum/many-electron.md)（多电子组态与泡利原理）、[定态微扰与散射](../qm/perturbation-scattering.md)（辐射跃迁的系统理论）。

## 1. X 射线的产生与连续谱

X 射线管中，热阴极发射的电子在数万伏电压 $V$ 下加速，以动能 $eV$ 轰击金属阳极（$e$ 为元电荷）。电子在靶原子核的库仑场中减速，部分动能化为电磁辐射，形成连续的轫致辐射；只有约 $1\%$ 的电子动能转为 X 射线，其余主要在靶中变成热，故阳极需要冷却或旋转。连续谱强度随波长平缓变化并在短波端突然截止。

!!! abstract "定理 1.1（连续谱的短波限）"
    设电子初速可忽略、靶核反冲可忽略（$m_e$、$M$ 为电子与靶核质量，$m_e/M\ll1$），经电压 $V$ 加速后轰击靶；$h$、$c$ 分别为普朗克常量与真空光速，$\nu$、$\lambda$ 为光子频率与波长。轫致辐射连续谱的最小波长为

    $$\lambda_{\min}=\frac{hc}{eV},\qquad h\nu_{\max}=eV.$$

    短波限只由加速电压决定，与靶材料的原子序数无关。

??? note "推导"
    **要证**：单次碰撞把电子动能全部转为光子时 $h\nu_{\max}=eV$，从而 $\lambda_{\min}=hc/(eV)$ 与靶材料无关。

    **已知**：（1）电子经电压 $V$ 加速，碰前动能 $T=eV$；（2）轫致辐射中电子可损失任意份额动能，光子能量 $h\nu=T-T'$，$0\le T'\le T$；（3）$h\nu=hc/\lambda$。

    **第一步**：固定 $V$ 时 $T$ 固定，$h\nu$ 在末态动能 $T'=0$ 时最大，故 $h\nu_{\max}=eV$。

    **第二步**：由（3）得 $\lambda_{\min}=hc/(h\nu_{\max})=hc/(eV)$。

    **第三步**：该式只含 $e,h,c,V$，不含靶材料参数；忽略核反冲与初速的条件保证 $T=eV$，故短波限与靶材料无关。

    **结论**：连续谱在 $\lambda_{\min}$ 处截止，$h\nu_{\max}=eV$；这是由截止波长检验能量子的依据。 $\square$

取 $hc\simeq1240\ \mathrm{eV\cdot nm}$，$V=40\ \mathrm{kV}$ 时 $\lambda_{\min}\simeq0.031\ \mathrm{nm}$。经典电动力学允许电子连续辐射任意小的能量，不能解释存在由单次碰撞决定的截止波长；短波限的观测因此是能量子概念的重要证据。当 $eV$ 超过某内壳层电离能时，连续谱上叠加分立的特征线，下一节讨论其来源。

## 2. 内壳层空位与特征谱线

特征 X 射线来自内壳层空位的退激发：高速电子击出内壳层电子形成空位，外层电子跃迁下来填补，能量以光子放出。空位越深，产生空位所需能量越大、离子态能量越高：K 空位态高于 L 空位态，与中性原子主量子数越大能量越高的图像相反。

!!! abstract "定义 2.1（内壳层记号与线系）"
    主量子数 $n=1,2,3,4$ 的壳层依次记为 K、L、M、N 层；L 层按 $2s_{1/2}$、$2p_{1/2}$、$2p_{3/2}$ 分为 $L_\mathrm I$、$L_\mathrm{II}$、$L_\mathrm{III}$。外层电子填入 K 空位产生 K 线系：$n=2\to1$ 为 $K_\alpha$，$n=3\to1$ 为 $K_\beta$；填入 L 空位为 L 线系，其中 $n=3\to2$ 为 $L_\alpha$。单空位近似下（忽略双空位与弛豫）谱线能量等于两个空位态的能量差。

!!! abstract "命题 2.2（$K_\alpha$ 双线与选择定则）"
    K 空位由电偶极跃迁填充时满足 $\Delta l=\pm1$、$\Delta j=0,\pm1$（$l$、$j$ 为轨道与总角动量量子数）。$2s_{1/2}\to1s_{1/2}$ 因 $\Delta l=0$ 被禁戒，只有 $2p_{1/2}$ 与 $2p_{3/2}$ 电子可落入 K 空位，分别给出 $K_{\alpha_2}$（$L_\mathrm{II}\to K$）与 $K_{\alpha_1}$（$L_\mathrm{III}\to K$）；忽略径向矩阵元差异，强度比约为 $4:2=2:1$。

??? note "推导"
    **要证**：K 线系的 $K_\alpha$ 由 $2p_{1/2}$ 与 $2p_{3/2}$ 两条跃迁组成，强度比约 $2:1$。

    **已知**：（1）电偶极选择定则为 $\Delta l=\pm1$、$\Delta j=0,\pm1$；（2）K 空位态为 $1s^{-1}$（$j=1/2$），$2s_{1/2}$、$2p_{1/2}$、$2p_{3/2}$ 的简并度 $2j+1$ 分别为 2、2、4；（3）$2p$ 空位态因自旋–轨道作用分为 $L_\mathrm{II}$ 与 $L_\mathrm{III}$。

    **第一步**：$1s_{1/2}$ 的 $l=0$；只有 $\Delta l=1$ 的 $2p$ 态满足选择定则，$2s_{1/2}$ 因 $\Delta l=0$ 禁戒，故 $K_\alpha$ 只含 $2p\to1s$ 的两条跃迁。

    **第二步**：跃迁的初态为 K 空位（$1s^{-1}$），末态分别为 $2p_{3/2}$ 空位（$L_\mathrm{III}$）与 $2p_{1/2}$ 空位（$L_\mathrm{II}$）；末态空位态能量略有差异，故光子能量略不同，分别给出 $K_{\alpha_1}$ 与 $K_{\alpha_2}$。

    **第三步**：两末态空位的统计权重分别为 $2j+1=4$ 与 2，故强度比约 $2:1$；实际强度还受径向矩阵元影响。

    **结论**：$K_\alpha$ 双线来自 $2p_{1/2}$ 与 $2p_{3/2}$ 两个空位态，统计强度比约 $2:1$。 $\square$

K 线系的波长只由靶元素的能级决定，与入射电子能量无关，故是元素的“指纹”；但只有入射电子能量超过该壳层电离阈值时该线系才出现。例如铜的 K 电离阈值约 $9.0\ \mathrm{keV}$，低于此值的管子只发连续谱。入射能量更高时可同时产生双空位，屏蔽减弱使伴线出现在主线短波侧。

## 3. Moseley 定律与屏蔽电荷

特征谱线的波数 $\tilde\nu=1/\lambda$ 随原子序数 $Z$ 增长，大体按 $(Z-\sigma)^2$ 规律，其中 $\sigma$ 为屏蔽常数；这与类氢能级的 $Z^2$ 规律相似，但多出一个屏蔽项。Moseley 从铝到金系统测量 38 种元素的 K、L 线，发现每一线系中 $\sqrt{\tilde\nu}$ 与 $Z$ 成直线，并由此把原子序数 $Z$ 确认为核电荷数，而不是按相对原子质量排列的序号。

!!! abstract "定理 3.1（Moseley 定律，经验规律）"
    Moseley 定律是**经验规律**：特征线的波数 $\tilde\nu=1/\lambda$ 满足

    $$\tilde\nu_{K_\alpha}\simeq R_\infty(Z-1)^2\left(\frac{1}{1^2}-\frac{1}{2^2}\right),\qquad \tilde\nu_{L_\alpha}\simeq R_\infty(Z-7.4)^2\left(\frac{1}{2^2}-\frac{1}{3^2}\right),$$

    其中 $R_\infty\simeq1.097\times10^7\ \mathrm{m^{-1}}$ 为无限重核里德伯常数。写成频率即 $\sqrt{\nu}=a(Z-\sigma)$：$K_\alpha$ 的 $\sigma\simeq1$、$a_K=\sqrt{3R_\infty c/4}\simeq4.97\times10^7\ \mathrm{Hz^{1/2}}$，$L_\alpha$ 的 $\sigma\simeq7.4$、$a_L=\sqrt{5R_\infty c/36}\simeq2.14\times10^7\ \mathrm{Hz^{1/2}}$。$\sigma$ 是拟合值而非严格整数；$\sqrt{\nu}$ 与 $Z$ 的线性在高 $Z$ 仍成立。

??? note "推导"
    **要证**：在屏蔽电荷模型 $Z_{\mathrm{eff}}=Z-\sigma$ 下，$K_\alpha$ 的 $\sqrt{\nu}$ 与 $Z$ 成线性关系，斜率 $a_K=\sqrt{3R_\infty c/4}$。

    **已知**：（1）$K_\alpha$ 对应电子从 $n=2$ 到 $n=1$，取 $Z_{\mathrm{eff}}=Z-\sigma$；（2）核固定、点核、非相对论类氢能级 $E_n=-hcR_\infty Z_{\mathrm{eff}}^2/n^2$；（3）$h\nu=E_2-E_1$。

    **第一步**：$E_1=-hcR_\infty(Z-\sigma)^2$，$E_2=-hcR_\infty(Z-\sigma)^2/4$。

    **第二步**：$h\nu=E_2-E_1=\frac34hcR_\infty(Z-\sigma)^2$，即 $\nu=\frac34cR_\infty(Z-\sigma)^2$。

    **第三步**：开方得 $\sqrt{\nu}=\sqrt{3R_\infty c/4}(Z-\sigma)$；代入拟合值 $\sigma\simeq1$ 即得 $K_\alpha$ 的经验直线。模型只说明 $(Z-\sigma)^2$ 标度的来源，$\sigma$ 的数值仍由实验拟合确定。

    **结论**：$K_\alpha$ 的 $\sqrt{\nu}$–$Z$ 图是直线；$L_\alpha$ 以 $n=3\to2$ 与拟合值 $\sigma\simeq7.4$ 同理，斜率为 $a_L$。 $\square$

对 $K_\alpha$，屏蔽主要来自 K 层剩余的一个电子，拟合值 $\sigma\simeq1$；对 $L_\alpha$，K、L 层其余电子的屏蔽更大，若完全屏蔽则有效电荷为 $Z-9$，轨道贯穿使其拟合为 $7.4$。$K_\beta$ 也服从同型规律，$\sigma_{K\beta}\simeq1.9$，在 Moseley 图上斜率与 $K_\alpha$ 不同。高 $Z$ 时相对论效应与多体关联使简单屏蔽模型出现偏差，但线性关系仍成立；测 $\sqrt{\nu}$ 可反推 $Z=\sigma+\sqrt{\nu}/a$，用于元素定性分析。

## 4. X 射线吸收与吸收边

一束准直单能 X 射线穿过物质时，光子或被光电吸收、或经散射离开原方向，束流强度按指数衰减。X 射线能区重元素以光电效应为主；光电截面随光子能量升高而下降，但当光子能量刚好达到某壳层的电离阈值时，该壳层突然成为新的吸收通道，吸收系数跃升，形成吸收边。K 吸收边出现在 K 层电离阈值（结合能）$E_K$ 处，L 层给出 L 吸收边。

!!! abstract "定理 4.1（指数吸收定律）"
    单能准直光子束通过均匀介质时，在薄层单次作用近似下

    $$I(x)=I_0\mathrm e^{-\mu x},\qquad \mu=N\sigma_{\mathrm a},$$

    其中 $I_0$ 为入射强度，$\mu$ 为线吸收系数，$N$ 为单位体积原子数，$\sigma_{\mathrm a}$ 为单原子总作用截面，平均自由程为 $1/(N\sigma_{\mathrm a})$；$\mu/\rho$（$\rho$ 为密度）称为质量吸收系数。

??? note "推导"
    **要证**：薄层中光子数减少满足 $-\Delta I=\mu I\Delta x$ 时，$I=I_0\mathrm e^{-\mu x}$，且 $\mu=N\sigma_{\mathrm a}$。

    **已知**：（1）厚度 $\Delta x$ 的薄层内移出束流的光子数 $\Delta I$ 与入射光子数和 $\Delta x$ 成正比，比例系数 $\mu$ 只依赖光子能量与介质；（2）单位体积有 $N$ 个原子，每个原子的总作用截面为 $\sigma_{\mathrm a}$；（3）薄层足够薄，忽略单个光子在层内两次作用的概率。

    **第一步**：写成微分 $\mathrm dI/\mathrm dx=-\mu I$，分离变量得 $\mathrm dI/I=-\mu\,\mathrm dx$。

    **第二步**：由 $x=0$ 的 $I_0$ 积分到 $x$ 的 $I$，得 $\ln(I/I_0)=-\mu x$，即 $I=I_0\mathrm e^{-\mu x}$。

    **第三步**：单位面积薄层内有 $N\,\mathrm dx$ 个原子，作用概率为 $N\sigma_{\mathrm a}\,\mathrm dx$，与 $-\mathrm dI/I=\mu\,\mathrm dx$ 比较得 $\mu=N\sigma_{\mathrm a}$。

    **结论**：指数吸收定律成立，平均自由程为 $1/\mu=1/(N\sigma_{\mathrm a})$。 $\square$

相邻吸收边之间光电截面粗略按 $Z^4/E^3$ 变化（$E$ 为光子能量），故重元素对低能 X 射线吸收强。吸收边的尖锐位置为内壳层结合能提供直接测量：铜 K 边约 $8.98\ \mathrm{keV}$、镍 K 边约 $8.33\ \mathrm{keV}$，二者之间的能量差可用于选择滤片。对化合物或混合物，质量吸收系数近似按元素质量分数加权相加（加和规则）。吸收边附近的近边结构（XANES）反映氧化态、配位数与局域对称性；边后数百电子伏以上的振荡（EXAFS）来自出射光电子的近邻散射干涉，可提取近邻距离、配位数与元素种类。

## 5. 俄歇过程与荧光产额

内壳层空位的退激发有两条竞争通道：辐射特征 X 射线，或把另一电子击出原子即俄歇过程（无辐射退激发）。俄歇过程按涉及的三个壳层记为 XYZ：初始空位在 X 层、Y 层电子下落填充、Z 层电子出射。

!!! abstract "命题 5.1（俄歇电子动能）"
    在单空位、忽略反冲与弛豫的近似下，以 $K L_\mathrm I L_\mathrm{II,III}$ 过程为例，L_I 电子填入 K 空位并把能量交给 L_{II,III} 电子，出射电子的动能近似为

    $$E_A\simeq E_K-E_{L_\mathrm I}-E_{L_\mathrm{II,III}},$$

    其中 $E_K$、$E_{L_\mathrm I}$、$E_{L_\mathrm{II,III}}$ 为相应壳层的结合能。

??? note "推导"
    **要证**：在单空位与结合能近似下，$K L_\mathrm I L_\mathrm{II,III}$ 俄歇电子的动能满足 $E_A\simeq E_K-E_{L_\mathrm I}-E_{L_\mathrm{II,III}}$。

    **已知**：（1）初态为单 K 空位，能量相对中性原子高 $E_K$；（2）末态为 $L_\mathrm I$ 与 $L_\mathrm{II,III}$ 双空位，能量高 $E_{L_\mathrm I}+E_{L_\mathrm{II,III}}$；（3）能量守恒，忽略原子反冲与末态弛豫。

    **第一步**：初末态能量差为 $E_K-(E_{L_\mathrm I}+E_{L_\mathrm{II,III}})$。

    **第二步**：该能量交给 L_{II,III} 电子使其电离，故电子动能 $E_A\simeq E_K-(E_{L_\mathrm I}+E_{L_\mathrm{II,III}})$。

    **第三步**：实际末态双空位之间有相互作用与弛豫，故结果为近似；动能只由能级决定，与入射方式无关。

    **结论**：$E_A\simeq E_K-E_{L_\mathrm I}-E_{L_\mathrm{II,III}}$。 $\square$

K 壳层荧光产额 $\omega_K$ 定义为每个 K 空位发射 K 光子的概率，其余概率以俄歇过程退激发；经验拟合为 $\omega_K\simeq(1+b_KZ^{-4})^{-1}$，$b_K\simeq7.5\times10^5$ 为拟合常数。低 $Z$ 元素如钠的 $\omega_K$ 仅约 0.02，K 空位几乎全部以俄歇过程退激发；锌附近升至约 0.47，高 $Z$ 元素则以发射特征 X 射线为主。俄歇线的动能只由能级决定，且低能电子在固体中的平均自由程很短，故俄歇能谱对表面敏感。

## 6. X 射线荧光、光电子能谱与同步辐射

内壳层空位也可由 X 射线光子直接产生：原子吸收光子击出内壳层电子，随后退激发发射特征 X 射线（X 射线荧光，XRF），或发出俄歇电子。测量特征荧光或光电子动能都能得到内壳层结合能，这是元素分析、化学态分析与表面分析的共同基础。

!!! abstract "命题 6.1（光电子动能与荧光能量）"
    用能量为 $h\nu_0$ 的光子击出结合能为 $E_B$ 的内壳层电子，在样品与谱仪导电连接良好的条件下，光电子动能近似为

    $$E_{\mathrm{kin}}=h\nu_0-E_B-\phi,$$

    其中 $E_B$ 为以费米能级为参考的内壳层结合能，$\phi$ 为谱仪的功函数；$E_i$、$E_j$ 为初、末空位态的能量，荧光光子能量等于空位态能量差 $h\nu_{\mathrm{fl}}=E_i-E_j$。

??? note "推导"
    **要证**：单光子光电离的光电子动能满足 $E_{\mathrm{kin}}=h\nu_0-E_B-\phi$，荧光光子能量 $h\nu_{\mathrm{fl}}=E_i-E_j$。

    **已知**：（1）入射光子能量 $h\nu_0$；（2）内壳层电子结合能 $E_B$ 以样品与谱仪的费米能级为参考；（3）谱仪功函数为 $\phi$，它表示把费米能级处的电子移到真空所需的能量；（4）荧光跃迁的初、末空位态能量分别为 $E_i$、$E_j$（$E_i>E_j$）。

    **第一步**：光电离时 $h\nu_0=E_B+E_{\mathrm{kin}}+\phi$，忽略反冲与热激发。

    **第二步**：移项得 $E_{\mathrm{kin}}=h\nu_0-E_B-\phi$。

    **第三步**：荧光过程从空位态 $E_i$ 到 $E_j$，能量守恒给出 $h\nu_{\mathrm{fl}}=E_i-E_j$。

    **结论**：由测得的光电子动能可反推 $E_B$；化学环境改变屏蔽，使 $E_B$ 产生化学位移。 $\square$

X 射线荧光谱（XRF）用特征线能量识别元素，扣除基体吸收与增强效应后可由荧光强度定量；轻元素荧光产额低、特征线能量又低，易被空气与窗口吸收，故 XRF 对轻元素较不敏感。X 射线光电子能谱（XPS）测 $E_{\mathrm{kin}}$ 反推内壳层结合能；结合能随氧化态与化学环境发生化学位移（价电子被移走时屏蔽减弱，结合能升高）。光电子在固体中的非弹性平均自由程通常只有几纳米，故 XPS 探测样品最表层几个原子层。同步辐射由储存环中弯转的相对论电子沿切线方向发出，具有宽波段、高强度、小发散角与偏振等优点，脉冲结构还提供时间分辨；可调谐单色 X 射线使吸收谱、荧光谱与光电子谱都能在连续可变的光子能量下测量。

吸收谱测空位产生的阈值与近边结构，荧光谱测元素种类与含量，光电子谱测结合能及化学位移，三者从不同侧面使用同一个内壳层结合能。

## 例题

!!! example "例 7.1（钼靶的短波限与 K 线）"
    钼靶（$Z=42$）X 射线管工作在 $V=30\ \mathrm{kV}$。求连续谱短波限、$K_\alpha$ 与 $K_\beta$ 的波长，并判断 K 线能否出现。

??? note "解答"
    由定理 1.1，$\lambda_{\min}=hc/(eV)=1240/(3.0\times10^4)\ \mathrm{nm}\simeq0.041\ \mathrm{nm}$。

    $K_\alpha$ 用定理 3.1 取 $\sigma=1$：$h\nu=\frac34\times13.6\ \mathrm{eV}\times41^2\simeq17.1\ \mathrm{keV}$，$\lambda_{K\alpha}=1240/17100\ \mathrm{nm}\simeq0.073\ \mathrm{nm}$。

    $K_\beta$ 对应 $n=3\to1$，取 $\sigma_{K\beta}\simeq1.9$：$h\nu=\frac89\times13.6\ \mathrm{eV}\times40.1^2\simeq19.4\ \mathrm{keV}$，$\lambda_{K\beta}\simeq0.064\ \mathrm{nm}$。

    钼的 K 电离阈值约 $20.0\ \mathrm{keV}$，小于电子动能 $30\ \mathrm{keV}$，故 K 空位可以产生，K 线系能够出现在连续谱上。

!!! example "例 7.2（镍滤片压低铜 $K_\beta$）"
    铜靶的 $K_\alpha$、$K_\beta$ 能量约为 $8.04$ 和 $8.90\ \mathrm{keV}$，镍的 K 吸收边为 $8.33\ \mathrm{keV}$。已知镍对这两种光子的质量吸收系数分别约为 $50$ 和 $2.8\times10^2\ \mathrm{cm^2\,g^{-1}}$，密度 $\rho=8.9\ \mathrm{g\,cm^{-3}}$。求 $20\ \mathrm{\mu m}$ 厚镍片对两线的透射率。

??? note "解答"
    厚度 $x=20\ \mathrm{\mu m}=2.0\times10^{-3}\ \mathrm{cm}$。由定理 4.1，记光学厚度 $\tau=(\mu/\rho)\rho x$，透射率 $T=\mathrm e^{-\tau}$。

    $K_\alpha$：$\tau=50\times8.9\times2.0\times10^{-3}\simeq0.89$，$T\simeq\mathrm e^{-0.89}\simeq0.41$。

    $K_\beta$：$\tau=2.8\times10^2\times8.9\times2.0\times10^{-3}\simeq4.98$，$T\simeq\mathrm e^{-4.98}\simeq6.8\times10^{-3}$。

    两线透射率之比约 60。$K_\alpha$ 能量低于镍 K 边，只被 L、M 电子吸收；$K_\beta$ 能量高于镍 K 边，额外激发 K 电子，吸收强得多，这正是利用吸收边选择滤片的原理。

!!! example "例 7.3（用 $L_\alpha$ 线检验屏蔽常数）"
    钨（$Z=74$）的 $L_\alpha$ 线实测能量约为 $8.40\ \mathrm{keV}$。用定理 3.1 计算 $L_\alpha$ 能量，并估计同一模型给出的 $K_\alpha$ 能量。

??? note "解答"
    $L_\alpha$ 是 $n=3\to2$ 跃迁，取 $\sigma=7.4$：$h\nu_{L\alpha}=13.6\times66.6^2\times(\frac14-\frac19)\ \mathrm{eV}\simeq8.38\ \mathrm{keV}$，与实测值 $8.40\ \mathrm{keV}$ 相符。

    同一屏蔽模型给出 $K_\alpha$ 能量 $10.2\times73^2\ \mathrm{eV}\simeq54.4\ \mathrm{keV}$，而钨实测 $K_\alpha$ 约 $59.3\ \mathrm{keV}$。高 $Z$ 的 K 层电子速度大，相对论效应与电子关联使简单屏蔽模型低估能量，但 $(Z-\sigma)^2$ 的标度仍成立。

## 习题

1. 铬靶（$Z=24$）X 射线管工作在 $50\ \mathrm{kV}$。求短波限和 $K_\alpha$ 波长，并判断 K 线是否会出现。
2. 测得某靶的 $K_\alpha$ 波长为 $0.1542\ \mathrm{nm}$，另一杂质靶的 $K_\alpha$ 波长为 $0.2291\ \mathrm{nm}$。用 Moseley 定律求这两种元素的原子序数。
3. 铑靶（$Z=45$）X 射线管的短波限为 $0.0620\ \mathrm{nm}$。求管电压，并判断能否观察到铑的 K 系特征线（铑的 K 电离阈值约为 $23.2\ \mathrm{keV}$）。

??? note "习题答案"
    **1.** $\lambda_{\min}=1240/50000\ \mathrm{nm}\simeq0.0248\ \mathrm{nm}$。$K_\alpha$ 能量 $10.2\times23^2\ \mathrm{eV}\simeq5.40\ \mathrm{keV}$，$\lambda_{K\alpha}=1240/5400\ \mathrm{nm}\simeq0.230\ \mathrm{nm}$。铬的 K 阈值约 $6.0\ \mathrm{keV}$，低于 $50\ \mathrm{keV}$，K 线可以出现。

    **2.** 由 $\lambda=0.1542\ \mathrm{nm}$ 得 $\nu=c/\lambda\simeq1.944\times10^{18}\ \mathrm{Hz}$，$\sqrt{\nu}\simeq1.394\times10^9\ \mathrm{Hz^{1/2}}$，于是 $Z\simeq1+1.394\times10^9/(4.97\times10^7)\simeq29.1$，为铜（$Z=29$）。同理 $\lambda=0.2291\ \mathrm{nm}$ 给出 $\sqrt{\nu}\simeq1.144\times10^9\ \mathrm{Hz^{1/2}}$、$Z\simeq24.0$，为铬（$Z=24$）。

    **3.** $V=hc/(e\lambda_{\min})=1240/0.0620\ \mathrm{V}\simeq2.0\times10^4\ \mathrm{V}=20\ \mathrm{kV}$。虽然按 Moseley 公式估算的 $K_\alpha$ 能量约 $10.2\times44^2\ \mathrm{eV}\simeq19.8\ \mathrm{keV}$ 小于 $20\ \mathrm{keV}$，但要产生 K 空位必须使电子能量超过 K 层结合能（约 $23.2\ \mathrm{keV}$），$20\ \mathrm{keV}$ 的电子做不到，因此观察不到铑的 K 系谱线。

## 相关页面

- 相关：[自旋与泡利矩阵](../quantum/spin.md)、[电磁辐射：推迟势、多极辐射与辐射反作用](../electromagnetism/radiation.md)、[量子论的起源：黑体辐射、光电效应与原子模型](../quantum/origins.md)
- 相关：[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)
- 本区：[原子模型的发展](atomic-models.md)
