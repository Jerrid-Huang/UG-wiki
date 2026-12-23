# 光的吸收、色散与散射

光通过介质时，强度沿程衰减、相速度随波长改变，部分能量还被偏折到其他方向。本页在线性响应与均匀各向同性介质近似下，用复折射率统一描述吸收与色散，并用经典振子模型解释其谱线结构。内容依次为吸收与复折射率、正常与反常色散、洛伦兹振子、瑞利与米氏散射、拉曼散射，最后用相速度与群速度收束到折射率测量。

!!! tip "前置与后续"
    前置：复振幅、平面波与相速度见[光的电磁理论与叠加](electromagnetic-waves.md)；散射光的偏振见[偏振与双折射](polarization.md)。后续：受激吸收与受激辐射见[激光与光的量子性](lasers-quantum-light.md)；受激拉曼散射与饱和吸收见[非线性光学](nonlinear-optics.md)。

## 1. 光的吸收：线性规律与复折射率

光波电场驱动介质中的电子作受迫振动，振动能量通过碰撞等过程转化为热，宏观上表现为光强沿传播方向衰减。要同时容纳吸收与后面的色散，最方便的做法是把折射率写成复数：实部管相速度，虚部管衰减。

!!! abstract "定义 1.1（线性吸收定律）"
    单色平行光沿 $+z$ 方向通过均匀介质，厚度 $\mathrm dz$ 内光强由 $I$ 减为 $I-\mathrm dI$；在 $\alpha$ 与光强无关的线性区内
    
    $$-\mathrm dI=\alpha I\,\mathrm dz,\qquad I=I_0e^{-\alpha l}.$$
    
    其中 $\alpha$ 为吸收系数（量纲为长度倒数），$\alpha^{-1}$ 是光强降到 $e^{-1}\approx36\%$ 的厚度，$l$ 为介质总厚度，$I_0$ 为入射光强；$I=I_0e^{-\alpha l}$ 称布格尔—朗伯定律。本页光强取相对单位，略去共同比例常数。该式成立的前提是弱光与均匀介质；强激光下 $\alpha$ 可能依赖 $I$，线性规律失效。

!!! abstract "定义 1.2（复折射率与消光系数）"
    取时间因子 $e^{-i\omega t}$、波沿 $+z$ 传播（$\omega=2\pi\nu$ 为角频率，$\nu$ 为频率，$c$ 为真空光速），令
    
    $$\tilde n=n+i\kappa.$$
    
    复振幅为 $\tilde E=\tilde E_0\exp(i\omega\tilde n z/c)$；实部 $n$ 决定相速度 $v_p=c/n$，虚部 $\kappa$ 称为消光系数，表征吸收；透明介质 $\kappa\ll n$，金属则常有 $\kappa\gtrsim n$。

!!! abstract "定理 1.1（吸收系数与消光系数的关系）"
    在定义 1.1、1.2 的条件下，吸收系数与消光系数满足
    
    $$\alpha=\frac{2\omega\kappa}{c}=\frac{4\pi\kappa}{\lambda_0},$$
    
    其中 $\lambda_0$ 为真空波长。

??? note "推导"
    **目标**：由复折射率求光强衰减，并得到 $\alpha=4\pi\kappa/\lambda_0$。
    
    **已知**：定义 1.1 的 $I=I_0e^{-\alpha z}$，以及定义 1.2 的 $\tilde E=\tilde E_0e^{-\omega\kappa z/c}e^{i\omega nz/c}$；光强取相对单位 $I=|\tilde E|^2$。
    
    **第一步（光强）**：由 $I=|\tilde E|^2$ 得 $I=|\tilde E_0|^2e^{-2\omega\kappa z/c}$，与 $I_0e^{-\alpha z}$ 比较得 $\alpha=2\omega\kappa/c$。
    
    **第二步（换波长）**：用 $\omega=2\pi c/\lambda_0$，得 $\alpha=4\pi\kappa/\lambda_0$。
    
    **结论**：吸收由复折射率虚部 $\kappa$ 决定；实部 $n$ 只改变相位而不影响振幅。$\square$

对透明溶剂中的溶质，吸收系数与浓度 $C_{\mathrm s}$ 近似成正比，$\alpha=KC_{\mathrm s}$（比尔定律，$K$ 为与浓度无关的常数），浓度很大时分子间相互作用使该关系偏离。让连续谱白光穿过样品再分光，强吸收处出现暗线或暗带，这就是吸收光谱；选择吸收是物体呈色的主要原因，太阳光谱中的夫琅禾费暗线来自较冷太阳大气对核心连续谱的选择吸收。金属中的自由电子使 $\kappa$ 很大，表面反射率高而透射极弱，这是复折射率虚部主导的另一个极限。

## 2. 色散现象与色散曲线

不同波长的光在同一介质中有不同相速度，折射率随波长改变即色散，棱镜分光与彩虹由此产生。把 $n(\lambda_0)$ 与吸收谱放在同一张图上，会看到透明区的正常色散与吸收带附近的反常色散相间排列；色散曲线由吸收带分段，不能只按单一公式外推。

!!! abstract "定义 2.1（色散与色散率）"
    折射率随真空波长变化的函数 $n(\lambda_0)$ 称色散函数，$\mathrm dn/\mathrm d\lambda_0$ 称色散率；透明波段内 $\mathrm dn/\mathrm d\lambda_0<0$ 为正常色散，强吸收带附近 $\mathrm dn/\mathrm d\lambda_0>0$ 为反常色散。棱镜顶角为 $\phi$、偏向角为 $\delta$；在最小偏向角 $\delta_{\min}$ 位置，角散为
    
    $$\frac{\mathrm d\delta}{\mathrm d\lambda_0}=\frac{2\sin(\phi/2)}{\cos[(\phi+\delta_{\min})/2]}\frac{\mathrm dn}{\mathrm d\lambda_0}.$$
    
    角散描述棱镜把波长差展开为角度差的能力，是棱镜光谱仪的基础。

!!! abstract "定义 2.2（柯西色散公式）"
    透明波段的正常色散可用经验公式
    
    $$n=A+\frac{B}{\lambda_0^2}+\frac{C}{\lambda_0^4}$$
    
    描述，$A,B,C$ 由实验拟合；波长范围不大时只取前两项。取前两项时 $\mathrm dn/\mathrm d\lambda_0=-2B/\lambda_0^3<0$，且随波长增大趋于零，这解释了正常色散曲线的三个特征：波长越长折射率越小、色散率随波长增大而减小、长波端色散率趋于零。

强吸收区附近曲线急剧下降并偏离柯西式，带内 $\mathrm dn/\mathrm d\lambda_0>0$（反常色散），带外透明区又恢复正常但系数换新值。把各段连起来得到完整色散曲线：正常色散区与吸收带相间，每穿过一个吸收带 $n$ 急剧跳升，各段 $A$ 随波长增大而抬高。极限行为是 $\lambda_0\to0$ 时 $n\to1$（硬 X 射线与 $\gamma$ 射线中 $n$ 略小于 1，从真空入射时可有全反射），长波极限 $n\to\sqrt{\varepsilon_r}$，其中 $\varepsilon_r$ 为静态相对介电常数。实验上用交叉棱镜法把 $n(\lambda_0)$ 的弯曲光谱直接显示；加热金属蒸气形成密度梯度棱镜，可在吸收线附近看到光谱被扭曲、割断。

## 3. 经典色散理论：洛伦兹振子

把介质中的电子看作受准弹性力束缚的阻尼振子，光场只是外部驱动力；这样吸收与色散不再是两个独立现象，而是同一复极化率的虚部与实部。振子方程给出共振响应：远离共振时折射率随频率缓变，接近共振时出现吸收峰与反常色散。

!!! abstract "定义 3.1（洛伦兹振子模型）"
    单位体积有 $N$ 个原子、每个原子有 $Z$ 个电子；电子质量 $m$、电荷 $-e$（$e$ 为元电荷）、位移 $r$，受恢复力 $-m\omega_0^2r$（$\omega_0$ 为固有角频率）与阻尼力 $-m\gamma\dot r$（$\gamma$ 为阻尼系数）。取光场复振幅 $\tilde E_0$，运动方程为
    
    $$\ddot r+\gamma\dot r+\omega_0^2r=-\frac{e\tilde E_0}{m}e^{-i\omega t}.$$
    
    每个电子贡献偶极矩 $-er$，极化强度 $P=-NZe r$，与电极化率的关系为 $P=\varepsilon_0\chi\tilde E$；对非磁性稀薄介质 $\tilde n^2=1+\chi$。若原子有多个振子，用振子强度 $f_j$ 加权并要求 $\sum_j f_j=Z$。

!!! abstract "定理 3.1（复极化率与复折射率）"
    在定义 3.1 的线性振子模型与稳态条件下，取 $r=r_0e^{-i\omega t}$，令 $\omega_p^2=NZe^2/(\varepsilon_0m)$，得
    
    $$\chi(\omega)=\frac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega},\qquad \tilde n^2=1+\chi(\omega).$$
    
    记 $D=(\omega_0^2-\omega^2)^2+\gamma^2\omega^2$，分离实部与虚部（$\tilde n=n+i\kappa$）得
    
    $$n^2-\kappa^2=1+\frac{\omega_p^2(\omega_0^2-\omega^2)}{D},\qquad 2n\kappa=\frac{\omega_p^2\gamma\omega}{D}.$$

??? note "推导"
    **目标**：由受迫振子方程求复极化率 $\chi$ 与复折射率 $\tilde n$。
    
    **已知**：(1) 方程 $\ddot r+\gamma\dot r+\omega_0^2r=-(e\tilde E_0/m)e^{-i\omega t}$；(2) 稳态解 $r=r_0e^{-i\omega t}$；(3) $P=-NZe r$，$P=\varepsilon_0\chi\tilde E$，$\tilde n^2=1+\chi$。
    
    **第一步（振幅）**：代入得 $(\omega_0^2-\omega^2-i\gamma\omega)r_0=-e\tilde E_0/m$，故 $r_0=-\dfrac{e\tilde E_0}{m(\omega_0^2-\omega^2-i\gamma\omega)}$。
    
    **第二步（极化率）**：$P=-NZe r=\dfrac{NZe^2\tilde E_0e^{-i\omega t}}{m(\omega_0^2-\omega^2-i\gamma\omega)}$，故 $\chi=\dfrac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega}$。
    
    **第三步（复折射率）**：把分母有理化，$\chi=\dfrac{\omega_p^2(\omega_0^2-\omega^2+i\gamma\omega)}{D}$，由 $\tilde n^2=1+\chi$ 与 $\tilde n^2=(n^2-\kappa^2)+2in\kappa$ 比较实虚部，即得定理中的两式。
    
    **结论**：色散与吸收由同一复极化率的实部与虚部给出；无阻尼且 $\omega\ll\omega_0$ 时 $\chi\approx\omega_p^2/\omega_0^2$ 为实数，$\tilde n$ 回到通常的折射率，这就是低频极限。$\square$

曲线形状：$\omega<\omega_0$ 时 $n$ 随 $\omega$ 增大而增大（$\mathrm dn/\mathrm d\lambda_0<0$，正常色散）；在 $\omega\approx\omega_0$ 的窄区，$n$ 随 $\omega$ 增大而减小，同时 $2n\kappa$ 出现峰值，反常色散区与吸收峰重合。阻尼很小时吸收峰高反比于 $\gamma$，半高全宽约为 $\gamma$。

多种振子时把各项叠加（下标 $j$ 标记振子，$\omega_j$、$\gamma_j$ 分别为其固有角频率与阻尼系数）：$\tilde n^2=1+\dfrac{Ne^2}{\varepsilon_0m}\sum_j\dfrac{f_j}{\omega_j^2-\omega^2-i\gamma_j\omega}$，每个 $\omega_j$ 附近出现一个吸收带与相应的反常色散区，带间是正常色散区。经典理论是半唯象的：量子力学保留这一函数形式，但 $\omega_j$ 应理解为两能级间的跃迁频率，$f_j$ 正比于跃迁几率（振子强度），不再是整数电子数。

因果响应还要求复极化率的实部与虚部通过主值积分相联系（克拉默斯-克勒尼希关系）；记主值积分为 $\mathcal P$。在 $\tilde n=n+i\kappa$、$\kappa>0$ 表示吸收的约定下，弱吸收介质满足

$$n(\omega)-1=\frac{2}{\pi}\mathcal P\int_0^\infty\frac{\omega'\kappa(\omega')}{\omega'^2-\omega^2}\,\mathrm d\omega',\qquad \kappa(\omega)=-\frac{2\omega}{\pi}\mathcal P\int_0^\infty\frac{n(\omega')-1}{\omega'^2-\omega^2}\,\mathrm d\omega',$$

于是吸收谱一旦给定，透明区的色散曲线就被唯一确定，吸收峰的出现必然伴随附近的反常色散。

## 4. 光的散射：瑞利、米氏与天空的颜色

均匀介质中次波相干叠加，光沿直线传播；当介质存在与波长可比拟的折射率不均匀区时，各次波不再完全相消，其他方向便出现散射光。团块远小于波长时散射由感生电偶极矩主导，其强度对波长的依赖解释了蓝天与红日。

!!! abstract "定义 4.1（散射与总消光）"
    散射由介质的不均匀性引起：团块尺度与波长可比拟时表现为衍射，远大于波长时表现为反射与折射。按性质分为悬浮质点散射（胶体、乳浊液、烟尘，亦称廷德尔散射）与分子散射（纯净气体或液体中热运动造成的密度涨落；临界点附近涨落增大，出现临界乳光）。若同时有吸收与散射，透射光强为 $I=I_0e^{-(\alpha+\alpha_s)l}$，$\alpha_s$ 为散射系数（量纲为长度倒数）。

!!! abstract "定理 4.1（瑞利散射定律）"
    当散射体的线度 $a\ll\lambda_0$ 时，它主要感生电偶极矩 $p=\alpha_p\varepsilon_0E$（$E$ 为入射电场，$\alpha_p$ 为与频率无关的极化率），散射光强
    
    $$I_s\propto\omega^4\propto\frac{1}{\lambda_0^4},$$
    
    对自然光入射，散射强度的角分布为 $I_s(\theta)\propto1+\cos^2\theta$，其中 $\theta$ 为散射方向与入射方向的夹角；偏振态随观察方向变化。

??? note "推导"
    **目标**：在 $a\ll\lambda_0$ 下导出 $I_s\propto\lambda_0^{-4}$。
    
    **已知**：(1) 小颗粒只感生电偶极矩 $p=\alpha_p\varepsilon_0E$，入射场振幅为 $E_0$，$\alpha_p$ 与频率无关；(2) 偶极辐射远场振幅 $E_s\propto\omega^2p$（固定距离），强度正比于 $|E_s|^2$；(3) 分子热运动破坏次波之间的确定相位，各颗粒的强度直接相加。
    
    **第一步（偶极矩）**：$p$ 与入射场同频，且 $p\propto E_0$，与 $\omega$ 无关。
    
    **第二步（辐射）**：$E_s\propto\omega^2E_0$，故 $I_s\propto|E_s|^2\propto\omega^4$。
    
    **第三步（波长）**：$\omega=2\pi c/\lambda_0$，所以 $I_s\propto\lambda_0^{-4}$；偶极辐射的角分布还给出偏振与方向依赖。$\square$

米氏与德拜对球形颗粒严格求解电磁散射，用尺寸参数 $2\pi a/\lambda_0$ 表征：$2\pi a/\lambda_0<0.3$ 时瑞利 $\lambda_0^{-4}$ 律成立；参数增大后波长依赖减弱并出现振荡；$a/\lambda_0\gtrsim10$ 时散射几乎与波长无关。于是天空呈蓝色（大气分子与细微密度涨落对短波散射更强）、旭日和夕阳呈红色（阳光斜穿厚大气，短波被散射掉），而云、牛奶、石灰水呈白色（水滴或颗粒远大于可见光波长，散射无颜色选择）。

偏振与角分布：自然光入射时，$\theta=90^\circ$ 的散射光是线偏振的，振动面垂直于散射平面；$\theta=0$、$\pi$ 方向仍是自然光；$90^\circ$ 的强度只有 $0^\circ$ 的一半，其他方向为部分偏振。若入射光已是线偏振光，各方向散射光仍为线偏振，强度按 $\sin^2\Theta$ 变化，$\Theta$ 为电矢量与观察方向的夹角。这可由受迫振动的电子作为偶极振子来理解。

## 5. 非弹性散射：拉曼与布里渊

瑞利散射不改变频率，属于弹性散射；若散射过程中分子振动或元激发与光交换能量，散射光频率就会移动。拉曼散射的频移由分子振动能级决定，布里渊散射则来自声学支（声子），两者构成非弹性散射的两类典型机制。

!!! abstract "定义 5.1（拉曼散射）"
    散射光中除频率 $\omega$ 的瑞利线外，还存在 $\omega\pm\Omega$ 的伴线；低频侧 $\omega-\Omega$ 称斯托克斯线，高频侧 $\omega+\Omega$ 称反斯托克斯线。频移 $\Omega$ 与入射频率 $\omega$ 无关，只由散射物质的分子振动角频率决定，反映分子的能级结构；反斯托克斯线通常比斯托克斯线弱得多，需要用量子理论中初末态的布居数说明。

!!! abstract "定理 5.1（极化率调制产生边带）"
    若分子以频率 $\Omega$ 振动使极化率受到调制，$\alpha_p=\alpha_{p0}+\alpha_{p1}\cos\Omega t$（$\alpha_{p0}$ 为平衡极化率，$\alpha_{p1}$ 为调制幅度），在入射场 $E=E_0\cos\omega t$（$E_0$ 为振幅）作用下，感应电偶极矩
    
    $$p=\alpha_p\varepsilon_0E=\alpha_{p0}\varepsilon_0E_0\cos\omega t+\frac{\alpha_{p1}\varepsilon_0E_0}{2}[\cos(\omega-\Omega)t+\cos(\omega+\Omega)t],$$
    
    即散射场含 $\omega$、$\omega-\Omega$、$\omega+\Omega$ 三种频率。

??? note "推导"
    **目标**：由极化率随分子振动调制，求感应电偶极矩的频率成分。
    
    **已知**：(1) $\alpha_p=\alpha_{p0}+\alpha_{p1}\cos\Omega t$；(2) $E=E_0\cos\omega t$；(3) $p=\alpha_p\varepsilon_0E$；(4) 积化和差公式。
    
    **第一步（代入）**：$p=\alpha_{p0}\varepsilon_0E_0\cos\omega t+\alpha_{p1}\varepsilon_0E_0\cos\omega t\cos\Omega t$。
    
    **第二步（积化和差）**：利用 $\cos\omega t\cos\Omega t=\frac12[\cos(\omega-\Omega)t+\cos(\omega+\Omega)t]$，得 $\omega\pm\Omega$ 两个边带。
    
    **结论**：极化率以 $\Omega$ 周期变化就把入射频率调制出和频与差频，这正是拉曼伴线的经典图像；$\omega$ 项对应瑞利散射。$\square$

晶体中高频光学支参与的散射称拉曼散射，低频声学支（声子）参与的称布里渊散射，后者频移很小（约 $0.1\sim2\,\mathrm{cm}^{-1}$），拉曼频移常在 $50\sim1000\,\mathrm{cm}^{-1}$。任何元激发（如自旋波、等离激元）也能参与非弹性散射。拉曼光谱是研究分子结构与对称性的重要工具；入射光足够强时出现受激拉曼散射，见[非线性光学](nonlinear-optics.md)。

## 6. 相速度、群速度与折射率测量

理想单色波的等相面以相速度推进，实际光波是有限长波列，探测器记录的信号速度由包络决定。介质有色散时二者不等，因此折射率测量必须区分它测的是 $c/v_p$ 还是 $c/v_g$。

!!! abstract "定义 6.1（相速度与群速度）"
    相速度 $v_p=\omega/k$ 是等相面的传播速度，$k=2\pi/\lambda$ 为介质中波数（$\lambda=\lambda_0/n$ 为介质中波长）；准单色波包（中心角频率 $\bar\omega$、中心波数 $\bar k$）的包络中心速度为群速度
    
    $$v_g=\frac{\mathrm d\omega}{\mathrm dk}.$$
    
    群速度是波包整体移动的速度，探测器记录到的信号速度由它决定。

!!! abstract "定理 6.1（群折射率与速度关系）"
    以真空波长 $\lambda_0$ 表示，折射率 $n(\lambda_0)$ 满足
    
    $$v_g=\frac{\mathrm d\omega}{\mathrm dk}=\frac{c}{n-\lambda_0\,\mathrm dn/\mathrm d\lambda_0}=\frac{c}{n_g},\qquad n_g=n-\lambda_0\,\mathrm dn/\mathrm d\lambda_0,$$
    
    其中 $n_g$ 为群折射率。弱色散（$|\lambda_0\,\mathrm dn/\mathrm d\lambda_0|\ll n$）下有近似式 $v_g\approx\frac{c}{n}\left(1+\frac{\lambda_0}{n}\frac{\mathrm dn}{\mathrm d\lambda_0}\right)$。无色散时 $v_g=v_p$；正常色散 $\mathrm dn/\mathrm d\lambda_0<0$ 时 $n_g>n$，故 $v_g<v_p$；反常色散 $\mathrm dn/\mathrm d\lambda_0>0$ 时 $v_g>v_p$。

??? note "推导"
    **目标**：由波包速度导出 $v_g=\mathrm d\omega/\mathrm dk$ 及 $v_g=c/(n-\lambda_0\,\mathrm dn/\mathrm d\lambda_0)$。
    
    **已知**：(1) 两列频率相近、振幅同为 $E_m$ 的波 $E_i=E_m\cos(\omega_i t-k_i z)$；(2) 令 $\Delta\omega=(\omega_1-\omega_2)/2$、$\Delta k=(k_1-k_2)/2$、$\bar\omega=(\omega_1+\omega_2)/2$、$\bar k=(k_1+k_2)/2$，且 $|\Delta\omega|\ll\bar\omega$、$|\Delta k|\ll\bar k$；(3) 和差化积公式。
    
    **第一步（拍）**：$E=2E_m\cos(\Delta\omega t-\Delta kz)\cos(\bar\omega t-\bar kz)$，高频等相面速度为 $\bar\omega/\bar k$，包络等幅面速度为 $\Delta\omega/\Delta k$，取微分得 $v_g=\mathrm d\omega/\mathrm dk$。
    
    **第二步（折射率）**：$k=\omega n(\omega)/c$，$\mathrm dk/\mathrm d\omega=[n+\omega\,\mathrm dn/\mathrm d\omega]/c$，故 $v_g=c/(n+\omega\,\mathrm dn/\mathrm d\omega)$。
    
    **第三步（波长）**：$\omega=2\pi c/\lambda_0$ 给出 $\omega\,\mathrm dn/\mathrm d\omega=-\lambda_0\,\mathrm dn/\mathrm d\lambda_0$，代入得 $v_g=c/(n-\lambda_0\,\mathrm dn/\mathrm d\lambda_0)$；对弱色散作二项式展开得定理中的近似式。
    
    **结论**：在透明介质中，群速度是能量传播速度，也是通常测得的信号速度；相速度可超过 $c$，但因果律要求信号速度不超过 $c$。$\square$

反常色散区通常伴随强烈吸收，此时群速度的概念与公式不再有简单意义。速度法测得的是 $c/v_g$，不能直接当作 $n=c/v_p$；历史上傅科与迈克耳孙测的正是介质中的群速度。折射率测量主要有三类：棱镜最小偏向角法（$n=\sin[(\phi+\delta_{\min})/2]/\sin(\phi/2)$，顶角较小时 $\delta_{\min}\approx(n-1)\phi\propto n$）、全反射临界角法（$i_c$ 为光从介质射向空气的临界角，$\sin i_c=1/n$）、干涉法测光程差或相位差以精确得到 $n$ 的微小变化。对吸收介质还需用椭偏或反射/透射谱同时定出复折射率的实部与虚部。

## 例题

!!! example "例 1.1（吸收定律与厚度）"
    某介质对某单色光的吸收系数 $\alpha=0.32\,\mathrm{cm}^{-1}$。求透射光强分别为入射光强的 $10\%$、$20\%$、$50\%$、$80\%$ 时介质的厚度（记透射比 $T=I/I_0$）。

??? note "解答"
    **第一步（反解）**：由 $I=I_0e^{-\alpha l}$ 得 $l=\dfrac1\alpha\ln\dfrac{I_0}{I}$。
    
    **第二步（代入）**：$T=10\%$ 时 $l=7.20\,\mathrm{cm}$；$20\%$ 时 $5.03\,\mathrm{cm}$；$50\%$ 时 $2.17\,\mathrm{cm}$；$80\%$ 时 $0.697\,\mathrm{cm}$。
    
    **第三步（校核）**：光强每降为 $1/e$，厚度增加 $\alpha^{-1}=3.125\,\mathrm{cm}$，与上述数值一致。

!!! example "例 6.1（二硫化碳中的群速度）"
    已知 $\mathrm{CS_2}$ 对钠黄光的折射率 $n=1.624$，色散率满足 $\lambda_0\,\mathrm dn/\mathrm d\lambda_0=-0.102$。求群速度 $v_g/c$ 及 $c/v_g$，并与速度法测得的 $1.722$ 比较。

??? note "解答"
    **第一步（群折射率）**：$n_g=n-\lambda_0\,\mathrm dn/\mathrm d\lambda_0=1.624+0.102=1.726$。
    
    **第二步（群速度）**：$v_g=c/n_g=c/1.726=0.5794c$，$c/v_g=1.726$。
    
    **第三步（比较）**：与迈克耳孙速度法的 $1.722$ 相差约 $0.2\%$；若用近似式 $v_g\approx(c/n)(1+\lambda_0\,\mathrm dn/\mathrm d\lambda_0/n)$，会得到 $0.5771c$，比精确式小约 $0.4\%$。

## 习题

1. 一棱镜顶角 $50^\circ$，材料满足二常数柯西公式，$A=1.53974$、$B=4.6528\times10^3\,\mathrm{nm}^2$。求它对 $\lambda_0=550.0\,\mathrm{nm}$ 在最小偏向角处的色散本领 $\mathrm d\delta/\mathrm d\lambda_0$。
2. 照相镜头与底片的响应限制在 $390\sim620\,\mathrm{nm}$，太阳光谱在此范围内视为常数；若滤色镜把 $\lambda_0<550\,\mathrm{nm}$ 的光全部吸收，求天空散射光中被去掉的百分比（散射服从瑞利定律）。

??? note "习题答案"
    **1.** $n=1.5551$，$\delta_{\min}=2\arcsin(n\sin25^\circ)-50^\circ\approx32.18^\circ$；$\mathrm dn/\mathrm d\lambda_0=-5.59\times10^{-5}\,\mathrm{nm}^{-1}$，故 $\mathrm d\delta/\mathrm d\lambda_0=\dfrac{2\sin25^\circ}{\cos41.09^\circ}\dfrac{\mathrm dn}{\mathrm d\lambda_0}\approx-6.27\times10^{-5}\,\mathrm{rad/nm}$。
    
    **2.** $I_s\propto\lambda_0^{-4}$，去掉的比例为 $\dfrac{\int_{390}^{550}\lambda_0^{-4}\mathrm d\lambda_0}{\int_{390}^{620}\lambda_0^{-4}\mathrm d\lambda_0}=\dfrac{390^{-3}-550^{-3}}{390^{-3}-620^{-3}}\approx85.7\%$。

## 相关页面

- 本区目录：[光学](index.md)：本区 10 页的阅读顺序与信息光学支线。
- 前置与后续：[光的电磁理论与叠加](electromagnetic-waves.md)（复振幅、平面波与相速度）、[偏振与双折射](polarization.md)（散射光偏振与各向异性晶体）；[激光与光的量子性](lasers-quantum-light.md)（受激吸收、受激辐射与谱线宽度）、[非线性光学](nonlinear-optics.md)（受激拉曼散射与饱和吸收）。
- 跨课程与数学工具：[麦克斯韦方程组与电磁波](../electromagnetism/maxwell-waves.md)（介质中的波速与折射率）、[原子物理](../quantum/atomic-physics.md)（能级跃迁与原子光谱）、[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)（量子物理导论中的光学概述）、[复变函数](../../math/complex-analysis/index.md)（解析函数与色散关系）。
