# 非线性光学

线性光学中不同频率的光在介质中互不耦合，叠加原理成立；当光场接近原子内部电场时，介质极化出现高次项，产生新频率、波间耦合与光束自作用。本页取标量近似与局域响应，用极化强度的幂级数展开描述这一强场效应。以下先建立 $\chi^{(n)}$ 展开与特征场强，再讨论二阶、三阶过程、相位匹配与自聚焦，最后归到非线性材料与应用。

!!! tip "前置与后续"
    前置：强激光与受激辐射见[激光与光的量子性](lasers-quantum-light.md)，复振幅与麦克斯韦方程见[光的电磁理论与叠加](electromagnetic-waves.md)，双折射见[偏振与双折射](polarization.md)，线性吸收与色散见[光的吸收、色散与散射](absorption-dispersion-scattering.md)。后续：单光子与压缩态见[量子物理](../quantum/index.md)，量子论背景见[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)；相干性与相位差见[光的干涉](interference.md)，空间频谱与脉冲成形见[傅里叶变换光学与传递函数](fourier-optics.md)。

## 1. 线性光学与非线性光学的分界

弱光下极化强度与场强成正比，麦克斯韦方程是线性的；强光使电子位移超出线性区，极化必须按场强幂级数展开。展开系数决定可以混合哪些频率，其大小由原子内部场强控制。

!!! abstract "定义 1.1（非线性极化率与特征场强）"
    设介质均匀、各向同性，$P$ 与 $E$ 分别表示极化强度和光场在同一方向的分量。响应局域时，极化强度按场强展开：
    
    $$ P=\varepsilon_0\left(\chi^{(1)}E+\chi^{(2)}E^2+\chi^{(3)}E^3+\cdots\right),\qquad P^{(n)}=\varepsilon_0\chi^{(n)}E^n. $$
    
    其中 $\varepsilon_0$ 为真空介电常数；$\chi^{(n)}$ 为 $n$ 阶非线性极化率，一般各向异性介质中它是 $n+1$ 阶张量。相邻阶极化率与特征场强 $E_a$ 满足 $\chi^{(n+1)}/\chi^{(n)}\sim1/E_a$，$E_a$ 约为原子内部电场 $10^{10}\,\mathrm{V/m}$。

!!! abstract "命题 1.1（高阶项的相对大小）"
    当 $E\ll E_a$ 时，相邻阶极化项之比 $P^{(n+1)}/P^{(n)}\sim E/E_a\ll1$，高阶项可忽略；$E$ 接近 $E_a$ 时各阶项量级相当。取 $I=\frac12\varepsilon_0cE^2$（$c$ 为真空光速；真空中平面波，略去介质折射率），$E=E_a$ 对应 $I_a\approx1.3\times10^{17}\,\mathrm{W/m^2}$。

??? note "推导"
    **目标**：估计 $P^{(n+1)}/P^{(n)}$ 以及出现显著非线性所需的强度。
    
    **已知**：$P^{(n)}=\varepsilon_0\chi^{(n)}E^n$，$\chi^{(n+1)}/\chi^{(n)}\sim1/E_a$；真空中平面波强度 $I=\frac12\varepsilon_0cE^2$。
    
    **第一步（比较相邻项）**：$P^{(n+1)}/P^{(n)}=\left(\chi^{(n+1)}/\chi^{(n)}\right)E\sim E/E_a$，故 $E\ll E_a$ 时最低阶非零项主导。
    
    **第二步（估计强度）**：取 $E=E_a=10^{10}\,\mathrm{V/m}$，$I_a\approx\frac12\times8.85\times10^{-12}\times3.00\times10^8\times(10^{10})^2\,\mathrm{W/m^2}\approx1.3\times10^{17}\,\mathrm{W/m^2}$。
    
    **结论**：非线性效应要求场强达到原子内部场强量级，故依赖强激光；$E\ll E_a$ 时线性项已足够。$\square$

中心反演对称介质在 $E\to-E$ 时必有 $P\to-P$，故所有偶阶项（尤其 $\chi^{(2)}$）为零，最低非线性项是 $\chi^{(3)}$；二阶过程只出现在非中心对称晶体中。按介质是否与光交换能量，过程分为参量过程（介质终态不变，只在光波间交换能量）与非参量过程（介质参与能量交换或伴随吸收、激发）。

## 2. 二阶非线性过程：倍频、和频与差频

非中心对称介质中的 $\chi^{(2)}$ 把两个频率混合。把场强的平方展开即可看出，单频入射同时产生直流与二倍频，双频入射还产生和频与差频。下面给出统一的频率成分，再说明倍频与光整流的对应。

!!! abstract "定理 2.1（二阶极化的频率成分）"
    设非中心对称介质中两列角频率为 $\omega_1,\omega_2$、振幅为 $E_1,E_2$ 的单色光 $E=E_1\cos\omega_1t+E_2\cos\omega_2t$ 同时入射；取最低阶非线性近似（只保留 $\chi^{(2)}$，并假定入射光场在晶体内不因转换而明显减弱）。二阶极化强度为
    
    $$ P^{(2)}=\frac{\varepsilon_0\chi^{(2)}}{2}\left[E_1^2(1+\cos2\omega_1t)+E_2^2(1+\cos2\omega_2t)\right]+\varepsilon_0\chi^{(2)}E_1E_2\left[\cos(\omega_1+\omega_2)t+\cos(\omega_1-\omega_2)t\right]. $$
    
    出现直流、和频 $\omega_1+\omega_2$ 与差频 $\omega_1-\omega_2$，以及二次谐波分量（倍频，second-harmonic generation，SHG）$2\omega_1,2\omega_2$。取 $E_2=0$ 时，直流项对应光整流，$2\omega_1$ 项对应 SHG。

??? note "推导"
    **目标**：展开 $P^{(2)}=\varepsilon_0\chi^{(2)}E^2$ 并分离各频率分量。
    
    **已知**：$E=E_1\cos\omega_1t+E_2\cos\omega_2t$；$\cos^2\theta=(1+\cos2\theta)/2$，$\cos\alpha\cos\beta=[\cos(\alpha+\beta)+\cos(\alpha-\beta)]/2$。
    
    **第一步（平方展开）**：$E^2=E_1^2\cos^2\omega_1t+E_2^2\cos^2\omega_2t+2E_1E_2\cos\omega_1t\cos\omega_2t$。
    
    **第二步（分离频率）**：逐项用倍角与积化和差公式，得
    
    $$ E^2=\frac{E_1^2}{2}(1+\cos2\omega_1t)+\frac{E_2^2}{2}(1+\cos2\omega_2t)+E_1E_2[\cos(\omega_1+\omega_2)t+\cos(\omega_1-\omega_2)t], $$
    
    乘以 $\varepsilon_0\chi^{(2)}$ 即得定理中的 $P^{(2)}$。
    
    **结论**：二阶响应把输入频率两两相加或相减，并产生直流与倍频；所列分量在低转换效率、$\chi^{(2)}\ne0$ 时都存在。$\square$

单频时直流极化形成光整流，二倍频项辐射 SHG；双频时和频可把可见光移向紫外，差频可产生中红外。SHG 只能发生在 $\chi^{(2)}\ne0$ 的非中心对称晶体中，是频率转换中最基本的过程。

## 3. 光参量过程与相位匹配

介质色散使基频与倍频的折射率不同，各点产生的谐波在传播中逐渐失相。利用各向异性晶体的双折射（不同偏振方向的折射率不同）或对非线性系数作周期性调制，可以恢复相位关系，使转换在长晶体中累积。

!!! abstract "定义 3.1（相位失配、相干长度与 sinc 函数）"
    对三波过程 $\omega_1+\omega_2=\omega_3$，定义波矢失配
    
    $$ \Delta k=k_1+k_2-k_3,\qquad k_j=\frac{\omega_jn_j}{c}, $$
    
    其中 $n_j$ 为频率 $\omega_j$ 的折射率。对 SHG（$\omega_1=\omega_2=\omega$，$\omega_3=2\omega$），$\Delta k=2k_\omega-k_{2\omega}$。累积相位差达到 $\pi$ 的传播长度称相干长度
    
    $$ L_c=\frac{\pi}{|\Delta k|}; $$
    
    本页取 $\operatorname{sinc}x=\sin x/x$，且 $\operatorname{sinc}0=1$。

!!! abstract "定理 3.1（低转换效率下的相位匹配因子）"
    设均匀、非吸收晶体长度为 $L$，三波过程 $\omega_1+\omega_2=\omega_3$ 的入射光场在晶体内基本不变（低转换效率），入射光强为 $I_1,I_2$，沿晶体出射的 $\omega_3$ 光强 $I_3$ 为
    
    $$ I_3\propto\left(\chi^{(2)}\right)^2I_1I_2L^2\,\operatorname{sinc}^2\!\left(\frac{\Delta kL}{2}\right). $$
    
    $\Delta k=0$ 时转换效率最大且随 $L^2$ 增长；$\Delta k\ne0$ 时，同相累积的有效长度由定义 3.1 的 $L_c$ 给出，$L=2L_c$ 时 sinc 因子首次为零。

??? note "推导"
    **目标**：沿晶体积分相位失配的 $\omega_3$ 贡献，得到 sinc² 因子与相干长度。
    
    **已知**：位置 $z$ 处产生的 $\omega_3$ 波到出射面 $L$ 的相位因子为 $e^{-i\Delta kz}$；光强与振幅模平方成正比。
    
    **第一步（叠加振幅）**：各点贡献的振幅比例为 $\int_0^L e^{-i\Delta kz}\,\mathrm{d}z=\frac{1-e^{-i\Delta kL}}{i\Delta k}$。
    
    **第二步（取模平方）**：强度因子为 $\left|\frac{1-e^{-i\Delta kL}}{\Delta k}\right|^2=\frac{4\sin^2(\Delta kL/2)}{(\Delta k)^2}=L^2\operatorname{sinc}^2\!\left(\frac{\Delta kL}{2}\right)$。
    
    **第三步（极限与零点）**：$\Delta k\to0$ 时该因子趋于 $L^2$；$\Delta kL=\pi$ 对应 $L=L_c=\pi/|\Delta k|$，而 $\operatorname{sinc}^2$ 的第一个零点在 $L=2L_c$。
    
    **结论**：相位匹配时强度按 $L^2$ 累积；失配时只在 $L_c$ 量级的长度内同相，超过后逐渐相消；$L_c$ 与 $|\Delta k|$ 成反比。$\square$

相位匹配可用双折射实现：单轴晶体中，o 光（寻常光）与 e 光（非常光）的折射率不同，e 光的折射率还随波法线方向变化；SHG 的 I 类匹配让两个基频光子取相同偏振，II 类匹配取正交偏振，调节晶体角度或温度即可使基频与倍频在各自偏振方向上的折射率相等。周期极化则让 $\chi^{(2)}$ 每经过 $L_c$ 改变一次符号，使各段产生的谐波重新同相，构成准相位匹配（quasi-phase matching，QPM），极化周期为 $\Lambda=2\pi/|\Delta k|$。

将强泵浦光 $\omega_p$ 与弱信号光 $\omega_s$ 入射到 $\chi^{(2)}$ 晶体，差频过程产生空闲光 $\omega_i=\omega_p-\omega_s$ 并放大信号，称为光参量放大（optical parametric amplification，OPA）。

把晶体置于谐振腔内，让信号光与空闲光往返振荡，构成光参量振荡（optical parametric oscillator，OPO）；改变相位匹配角或晶体温度可连续调谐输出波长。极高增益下，量子真空涨落被放大为强关联的光子对，即自发参量下转换（spontaneous parametric down-conversion，SPDC），可用于预报式单光子源与纠缠分发。

## 4. 三阶非线性过程

$\chi^{(3)}$ 在中心对称介质中也不为零，故三阶过程在气体、液体和晶体中普遍存在。它既给出与光强有关的折射率，也把多束光混合，或通过虚部引起吸收与频移散射。

!!! abstract "定义 4.1（光学克尔效应）"
    对同一频率的单束线偏振光，在非共振、瞬时电子响应近似下，折射率随光强线性变化：
    
    $$ n=n_0+n_2I,\qquad n_2=\frac{3\chi^{(3)}}{4n_0^2\varepsilon_0c}, $$
    
    其中 $n_0$ 为线性折射率，$I$ 为光强，$n_2$ 为非线性折射率（单位 $\mathrm{m^2/W}$）。$n_2>0$ 时强光使折射率增大，称自聚焦；$n_2<0$ 时称自散焦。

!!! abstract "定理 4.1（三阶极化与四波混频）"
    设单频场 $E=E_0\cos\omega t$ 作用于 $\chi^{(3)}$ 介质，三阶极化强度为
    
    $$ P^{(3)}=\varepsilon_0\chi^{(3)}E_0^3\cos^3\omega t=\frac{\varepsilon_0\chi^{(3)}E_0^3}{4}\left[3\cos\omega t+\cos3\omega t\right]. $$
    
    与入射光同频的分量使折射率随场强变化，产生自相位调制；$3\omega$ 分量产生三次谐波。三束频率为 $\omega_1,\omega_2,\omega_3$ 的光同时入射时，四波混频还产生频率
    
    $$ \omega_4=\pm\omega_1\pm\omega_2\pm\omega_3 $$
    
    的新分量，具体组合由能量守恒与相位匹配决定。

??? note "推导"
    **目标**：由 $\cos^3\omega t$ 展开说明三阶项产生的频率分量。
    
    **已知**：$P^{(3)}=\varepsilon_0\chi^{(3)}E^3$；三倍角公式 $\cos3\theta=4\cos^3\theta-3\cos\theta$；多频场代入后按乘积组合频率。
    
    **第一步（三倍角展开）**：$\cos^3\omega t=\frac34\cos\omega t+\frac14\cos3\omega t$，乘以 $\varepsilon_0\chi^{(3)}E_0^3$ 得定理中的单频表达式。
    
    **第二步（识别分量）**：$\cos\omega t$ 分量与入射光同频，改变有效折射率并产生自相位调制；$\cos3\omega t$ 分量对应三次谐波。
    
    **第三步（多频乘积）**：把多频场代入 $E^3$ 后，乘积项中出现 $\pm\omega_1\pm\omega_2\pm\omega_3$ 的组合；进一步筛选需满足能量守恒与相位匹配。
    
    **结论**：$\chi^{(3)}$ 同时导致强度依赖折射率、三次谐波与四波混频；具体产生哪些分量还取决于频率组合与相位关系。$\square$

三阶的非参量过程来自 $\chi^{(3)}$ 的虚部或共振响应。受激拉曼散射（stimulated Raman scattering，SRS）中，频率为 $\omega_{\mathrm{L}}$ 的强激光与角频率为 $\Omega$ 的分子振动作用，产生斯托克斯光 $\omega_{\mathrm{S}}=\omega_{\mathrm{L}}-\Omega$ 与反斯托克斯光 $\omega_{\mathrm{AS}}=\omega_{\mathrm{L}}+\Omega$；小信号、泵浦不耗尽时，沿传播方向 $z$ 的斯托克斯光强满足

$$ I_{\mathrm{S}}(z)=I_{\mathrm{S}}(0)\exp(g_RI_{\mathrm{L}}z), $$

其中 $g_R$ 为拉曼增益系数，$I_{\mathrm{L}}$ 为泵浦光强。双光子吸收使吸收系数写成 $\alpha(I)=\alpha_0+\beta I$，光强沿 $z$ 满足 $\mathrm{d}I/\mathrm{d}z=-\alpha_0I-\beta I^2$，其中 $\alpha_0$ 为线性吸收系数，$\beta$ 为双光子吸收系数；高光强下吸收剧增，可产生光学限幅。

饱和吸收则相反：$\alpha=\alpha_0/(1+I/I_{\mathrm{sat}})$，其中 $I_{\mathrm{sat}}$ 为饱和光强；强光下吸收趋于零，出现光致透明，可用于产生超短脉冲。自相位调制使脉冲不同部分的相位延迟不同，产生频率啁啾和频谱展宽；强飞秒脉冲在光纤中可展宽为超连续谱。

## 5. 自聚焦与自散焦

在 $n_2>0$ 的介质中，横向光强呈高斯分布的光束在轴线上最强，轴上折射率也最大。光束截面上的相位分布因此像一个凸透镜，当自聚焦足以克服衍射时，光束半径会收缩。

!!! abstract "定理 5.1（自聚焦临界功率）"
    在无损耗、均匀克尔介质（$n=n_0+n_2I$，$n_2>0$）中，连续高斯光束的衍射与自聚焦平衡给出与初始束斑无关的临界功率
    
    $$ P_{\mathrm{cr}}\approx\frac{3.77\lambda_0^2}{8\pi n_0n_2}\approx0.15\frac{\lambda_0^2}{n_0n_2}, $$
    
    其中 $\lambda_0$ 为真空波长；记入射光束功率为 $P_{\mathrm{in}}$（与极化强度 $P$ 区分）。$P_{\mathrm{in}}>P_{\mathrm{cr}}$ 时束趋于坍缩，$P_{\mathrm{in}}<P_{\mathrm{cr}}$ 时衍射占优，只发生有限自聚焦。

??? note "推导"
    **目标**：用衍射半角与非线性偏折角的平衡估计 $P_{\mathrm{cr}}$ 的量级，并说明与束斑无关。
    
    **已知**：束腰半径为 $w_0$ 的高斯光束衍射半角 $\theta_d\approx\lambda_0/(\pi n_0w_0)$；峰值光强 $I_0\approx2P_{\mathrm{in}}/(\pi w_0^2)$；非线性折射率变化 $\Delta n=n_2I_0$ 对应的偏折角量级 $\theta_{\mathrm{nl}}\approx\sqrt{2\Delta n/n_0}$。
    
    **第一步（角平衡）**：令 $\theta_{\mathrm{nl}}\approx\theta_d$，代入 $I_0$ 得 $\sqrt{4n_2P_{\mathrm{in}}/(\pi n_0w_0^2)}\approx\lambda_0/(\pi n_0w_0)$。
    
    **第二步（消去束斑）**：两边平方并消去 $w_0^2$，得 $P_{\mathrm{in}}\sim\lambda_0^2/(4\pi n_0n_2)$，与定理中的系数 $3.77/(8\pi)$ 同数量级；精确系数来自非线性传播方程的临界解。
    
    **结论**：$P_{\mathrm{cr}}$ 只由 $\lambda_0,n_0,n_2$ 决定，与初始束斑大小无关；这里只作量级估算，严格阈值需解非线性传播方程。$\square$

超过临界功率后，理想克尔介质中的自聚焦会使束斑持续收缩；真实介质中局部光强升高引起电离，等离子体散焦终止坍缩，形成有限长度的光丝并伴随超连续谱。$n_2<0$ 时轴上折射率较小，光束发散（自散焦），可用于光束清理与激光防护；超短脉冲的峰值功率随时间变化，脉冲前后沿对应的焦点不同。

## 6. 非线性光学材料与应用

非线性器件的性能取决于 $\chi^{(2)}$ 或 $\chi^{(3)}$ 的大小、透明波段、损伤阈值（材料可承受的最大光强）与接收范围。实际选材要在转换效率、功率容量和工作波长之间取舍。

!!! abstract "定义 6.1（有效非线性系数与接收范围）"
    对给定的偏振与相位匹配方式，参与过程的 $\chi^{(2)}$ 张量分量组合成有效非线性系数 $d_{\mathrm{eff}}$（单位 $\mathrm{m/V}$，量级与 $\chi^{(2)}$ 相当）；由定理 3.1，转换效率随 $d_{\mathrm{eff}}^2$ 增大。使 $\operatorname{sinc}^2(\Delta kL/2)$ 保持较大值的角度与波长范围称为接收角 $\Delta\theta$ 与接收带宽 $\Delta\lambda$；晶体越长，接收范围越窄。

常用二阶晶体的特点与典型用途：

| 材料 | 特点 | 典型用途 |
| :--- | :--- | :--- |
| KDP、ADP（$\mathrm{KH_2PO_4}$、$\mathrm{NH_4H_2PO_4}$） | 透明至近红外，损伤阈值高，$\chi^{(2)}$ 中等 | 倍频、电光调制 |
| $\mathrm{LiNbO_3}$ | $\chi^{(2)}$ 大，可周期极化 | QPM、中红外 OPO |
| KTP（$\mathrm{KTiOPO_4}$） | 相位匹配范围宽，化学稳定 | 固体激光倍频、OPO |
| BBO、LBO | 损伤阈值高，双折射大 | 深紫外、短脉冲倍频 |
| $\mathrm{AgGaS_2}$、$\mathrm{AgGaSe_2}$ | 透明至中红外 | 中红外差频与 OPO |

三阶材料以 $n_2$、双光子吸收系数 $\beta$ 和拉曼增益 $g_R$ 表征。石英光纤的 $n_2$ 很小，但光场被限制在很小的截面内、作用长度又长，累积非线性相位可观，是超连续谱、拉曼放大与光频梳的载体；半导体 $\chi^{(3)}$ 大，但双光子吸收限制其高功率应用；有机材料、液晶与冷原子气体可通过分子设计或共振增强实现低功率非线性。

应用上，SHG、和频与三倍频把激光扩展到可见与紫外，差频与 OPO 覆盖中红外，用于光谱分析与痕量气体传感；SRS 提供拉曼放大和分子振动谱，双光子吸收用于三维显微、光刻与光学限幅；四波混频用于波长转换和量子光源，自相位调制与超连续谱用于光频梳与超短脉冲测量。更高光强下，高次谐波产生把红外激光转换为极紫外与阿秒脉冲。

## 例题

!!! example "例 1.1（产生非线性所需场强）"
    某介质的原子内部场强为 $E_a=10^{10}\,\mathrm{V/m}$。要使二阶非线性项达到线性项的 $1\%$，入射光电场应为多大？对应光强为多少（取 $I=\frac12\varepsilon_0cE^2$，略去介质折射率）？

??? note "解答"
    **解**：由命题 1.1，$P^{(2)}/P^{(1)}\sim E/E_a$。令其等于 $0.01$，得 $E=0.01E_a=1.0\times10^8\,\mathrm{V/m}$。代入光强关系：
    
    $$ I\approx\frac12\times8.85\times10^{-12}\times3.00\times10^8\times(1.0\times10^8)^2\,\mathrm{W/m^2}\approx1.3\times10^{13}\,\mathrm{W/m^2}. $$
    
    **判断**：这远高于普通连续激光的功率密度，需用强激光聚焦短脉冲达到；非线性光学实验因此几乎都依赖脉冲强光。

!!! example "例 3.1（倍频的相干长度）"
    基频光波长为 $\lambda_0=1064\,\mathrm{nm}$，晶体对基频与倍频的折射率差为 $0.012$。求两波在晶体中的波矢失配和相干长度，并指出该长度下是否已完全相消。

??? note "解答"
    **解**：对 SHG，$\Delta k=2k_\omega-k_{2\omega}=\frac{4\pi}{\lambda_0}[n(\omega)-n(2\omega)]$。取 $|n(2\omega)-n(\omega)|=0.012$，得
    
    $$ |\Delta k|=\frac{4\pi\times0.012}{1064\times10^{-9}\,\mathrm{m}}\approx1.42\times10^5\,\mathrm{m^{-1}}. $$
    
    相干长度 $L_c=\pi/|\Delta k|\approx2.22\times10^{-5}\,\mathrm{m}=22.2\,\mu\mathrm{m}$。在 $L=L_c$ 时相位差为 $\pi$，尚未完全相消；到 $L=2L_c\approx44.4\,\mu\mathrm{m}$ 时 sinc² 因子首次为零，输出完全相消。
    
    **判断**：若不利用双折射或 QPM，倍频只能在约 $20\,\mu\mathrm{m}$ 的量级内有效累积，实际器件必须实现相位匹配。

## 习题

1. 某非中心对称介质 $\chi^{(2)}=1.0\times10^{-12}\,\mathrm{m/V}$，单频入射光振幅 $E_0=1.0\times10^7\,\mathrm{V/m}$。求二次谐波极化强度的振幅与直流极化强度（取 $\varepsilon_0=8.85\times10^{-12}\,\mathrm{F/m}$）。
2. 某介质 $n_0=1.5$、$n_2=2.0\times10^{-20}\,\mathrm{m^2/W}$，入射波长 $\lambda_0=1064\,\mathrm{nm}$。用定理 5.1 计算自聚焦临界功率；若入射高斯光束峰值功率为 $3.0\,\mathrm{MW}$，判断光束是否趋于坍缩，并说明结论所依赖的近似。

??? note "习题答案"
    **1.** 由定理 2.1，单频时 $P^{(2)}=\frac{\varepsilon_0\chi^{(2)}E_0^2}{2}(1+\cos2\omega t)$，故二次谐波振幅与直流极化强度相等：
    
    $$ P_{2\omega}=P_0=\frac12\varepsilon_0\chi^{(2)}E_0^2=\frac12\times8.85\times10^{-12}\times1.0\times10^{-12}\times(1.0\times10^7)^2\,\mathrm{C/m^2}\approx4.4\times10^{-10}\,\mathrm{C/m^2}. $$
    
    **2.** $P_{\mathrm{cr}}\approx\frac{3.77\lambda_0^2}{8\pi n_0n_2}=\frac{3.77\times(1.064\times10^{-6})^2}{8\pi\times1.5\times2.0\times10^{-20}}\,\mathrm{W}\approx5.7\times10^6\,\mathrm{W}=5.7\,\mathrm{MW}$。因 $3.0\,\mathrm{MW}<P_{\mathrm{cr}}$，衍射占优，光束只作有限自聚焦而不坍缩；该结论以无损耗、均匀克尔介质和连续（或准连续）高斯光束为前提，强脉冲下电离与饱和效应会改变阈值。

## 相关页面

- 本区目录：[光学](index.md)：课程入口与阅读顺序。
- 前置与后续：[激光与光的量子性](lasers-quantum-light.md)：强激光与受激辐射；[量子物理](../quantum/index.md)：单光子、压缩态与量子信息。
- 跨课程与信息光学：[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)：量子论背景；[傅里叶变换光学与传递函数](fourier-optics.md)：空间频谱与脉冲成形。
