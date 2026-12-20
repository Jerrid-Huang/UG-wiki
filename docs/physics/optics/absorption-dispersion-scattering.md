# 光的吸收、色散与散射

光通过介质时，一部分能量被吸收并转化为热，一部分被不均匀性散射到其他方向，而折射率与相速度又随波长改变。本页先建立线性吸收与复折射率的关系，再讨论正常与反常色散、经典洛伦兹振子模型以及瑞利、米氏、拉曼散射，最后说明相速度、群速度与折射率测量的差别。

!!! tip "前置与后续"
    - 前置：[光的电磁理论与叠加](electromagnetic-waves.md)（复振幅、平面波与折射率）、[偏振与双折射](polarization.md)（散射光偏振）
    - 后续：[激光与光的量子性](lasers-quantum-light.md)（吸收与受激辐射的量子图像）、[非线性光学](nonlinear-optics.md)（受激拉曼、饱和吸收）；电磁场论见[麦克斯韦方程与电磁波](../electromagnetism/maxwell-waves.md)

## 1. 光的吸收：线性规律与复折射率

光波电场驱动介质中的电子作受迫振动；若振动能量最终转化为热运动，光强便沿传播方向衰减，这就是真吸收。

!!! abstract "定义 1.1（线性吸收定律）"
    单色平行光沿 $x$ 方向通过均匀介质，经过厚度 $dx$ 后光强由 $I$ 减为 $I-dI$，在很宽的光强范围内有

    $$-dI=\alpha I\,dx\quad\Longrightarrow\quad I=I_0e^{-\alpha l}.$$

    比例系数 $\alpha$ 称为吸收系数，量纲为长度的倒数；$\alpha^{-1}$ 是光强降至 $e^{-1}\approx36\%$ 所经过的厚度。$I=I_0e^{-\alpha l}$ 称为布格尔—朗伯定律；它成立的前提是 $\alpha$ 与光强无关，强激光下 $\alpha$ 可能依赖 $I$，线性规律失效。

!!! abstract "定义 1.2（比尔定律）"
    光被透明溶剂中的溶质吸收时，吸收系数与浓度 $C$ 成正比：

    $$\alpha=AC,\qquad I=I_0e^{-ACl}.$$

    $A$ 是与浓度无关的常数。浓度很大时分子间相互作用改变吸收本领，比尔定律出现偏离；在其成立的范围内，测透射比即可定量分析溶液浓度，这是吸收光谱分析的原理。

!!! abstract "定义 1.3（复折射率与消光系数）"
    取时间因子 $e^{-i\omega t}$、波沿 $+z$ 传播，令复折射率为

    $$\tilde n=n+i\kappa,$$

    则平面波的复振幅为 $E=E_0\exp[i(\omega\tilde n z/c-\omega t)]=E_0e^{-\omega\kappa z/c}e^{i(\omega nz/c-\omega t)}$，光强按 $e^{-2\omega\kappa z/c}$ 衰减。与 $I=I_0e^{-\alpha z}$ 比较得

    $$\alpha=\frac{2\omega\kappa}{c}=\frac{4\pi\kappa}{\lambda},$$

    其中 $\lambda$ 为真空波长。实部 $n$ 决定相速度 $v_p=c/n$，虚部 $\kappa$ 称为消光系数，表征吸收；透明介质 $\kappa\ll n$，金属则常有 $\kappa\gtrsim n$。

!!! abstract "定义 1.4（吸收光谱与选择吸收）"
    让连续谱白光穿过样品，再用光谱仪分光，强吸收处出现暗线或暗带，这就是吸收光谱。稀薄原子气体给出线光谱，分子气体、液体和固体给出带状光谱；同一物质的发射光谱亮线与吸收光谱暗线一一对应，因两者对应同一组跃迁频率。太阳光谱中的夫琅禾费暗线就是较冷太阳大气对核心连续谱的选择吸收。

吸收系数几乎不随波长变化称为普遍吸收（一般吸收），空气、纯水、无色玻璃在可见区即如此，光束只减弱而颜色不变；在某些波长吸收特别强烈称为选择吸收，它是物体呈色的主要原因。大部分颜色来自体内选择吸收后剩余的光，称为体色；金属表面则因选择反射呈现表面色，反射光与其透射光互为互补色。从整个波谱看普遍吸收只是相对概念：可见区透明的物质常在红外或紫外有选择吸收，例如普通玻璃不透紫外而石英可用于紫外棱镜；地球大气对可见光和 $300\ \mathrm{nm}$ 以上紫外透明，红外只在若干“大气窗口”内透明，主要吸收气体是水汽与臭氧。

金属中的自由电子可用德鲁德模型描述：$\tilde\varepsilon=1-\omega_p^2/[\omega(\omega+i\Gamma)]$，其中 $\omega_p^2=Ne^2/(\varepsilon_0m)$。自由电子使 $\tilde n$ 的虚部很大，且在可见区可能出现 $n<1$；正入射反射率为

$$R=\frac{(n-1)^2+\kappa^2}{(n+1)^2+\kappa^2},$$

$\kappa\gg n$ 时 $R\to1$。例如 $633\ \mathrm{nm}$ 处铝 $\tilde n=1.295+i7.10$、银 $\tilde n=0.065+i3.84$，反射率分别约 $91\%$ 与 $98\%$，所以金属表面既强反射又强烈吸收，光难以透入内部。

## 2. 色散现象与色散曲线

不同波长的光在介质中有不同的相速度，折射率随波长改变，这就是色散；棱镜分光与彩虹都源于此。

!!! abstract "定义 2.1（色散与色散率）"
    折射率随真空波长变化的函数 $n(\lambda)$ 称为色散函数，导数 $dn/d\lambda$ 称为色散率；透明波段内 $dn/d\lambda<0$ 称为正常色散，强吸收带附近出现 $dn/d\lambda>0$ 称为反常色散。色散本领与 $|dn/d\lambda|$ 成正比：棱镜顶角为 $A$、偏向角为 $\delta$ 时，角散为 $d\delta/d\lambda=\dfrac{2\sin(A/2)}{\cos[(A+\delta)/2]}\dfrac{dn}{d\lambda}$。

!!! abstract "定理 2.1（柯西色散公式）"
    透明波段的正常色散可用柯西经验公式描述：

    $$n=A+\frac{B}{\lambda^2}+\frac{C}{\lambda^4},$$

    其中 $A,B,C$ 由实验拟合；波长范围不大时可只取前两项 $n=A+B/\lambda^2$。此时 $dn/d\lambda=-2B/\lambda^3<0$，且随波长增大而趋于零，与实验曲线的三个特征一致：波长越长折射率越小；色散率随波长增大而减小；长波端色散率趋于零。

把测量扩展到强吸收区，曲线在吸收带附近急剧下降并偏离柯西式；带内 $dn/d\lambda>0$（反常色散），带外透明区又恢复正常，但常数换新值。把各段连起来得到完整色散曲线：正常色散区与吸收带（反常区）相间，每穿过一个吸收带 $n$ 急剧跳升，各段柯西常数 $A$ 随波长增大而抬高。极限行为：$\lambda\to0$ 时 $n\to1$（硬 X 射线与 $\gamma$ 射线 $n$ 略小于 1，可由真空入射时发生全反射），长波极限 $n\to\sqrt{\varepsilon_r}$。

实验上用交叉棱镜法把 $n(\lambda)$ 弯曲光谱直观显示；对金属蒸气（如钠蒸气）加热形成密度梯度棱镜，可在吸收线附近看到光谱带被扭曲和割断，这就是反常色散最直观的演示。

## 3. 经典色散理论：洛伦兹振子

经典模型把介质中的电子看作受准弹性力束缚的阻尼振子；同一模型同时给出吸收与色散，二者只是复极化率的虚部与实部。

!!! abstract "定义 3.1（洛伦兹振子模型）"
    设单位体积有 $N$ 个原子、每个原子有 $Z$ 个电子，电子位移 $r$ 受准弹性恢复力 $-m\omega_0^2r$ 和阻尼力 $-m\gamma\dot r$，光场电场为 $-eE_0e^{-i\omega t}$，运动方程为

    $$\ddot r+\gamma\dot r+\omega_0^2r=-\frac{eE_0}{m}e^{-i\omega t},\qquad \omega_0=\sqrt{k/m}.$$

    每个电子贡献偶极矩 $-er$，极化强度 $P=-NZe r$，与电极化率的关系为 $P=\varepsilon_0\chi E$；对非磁性稀薄介质 $\tilde n^2=1+\chi$。若原子有多种振子，则用振子强度 $f_j$ 加权，并要求 $\sum_j f_j=Z$。

!!! abstract "定理 3.1（复极化率与复折射率）"
    取稳态解 $r=r_0e^{-i\omega t}$，令 $\omega_p^2=NZe^2/(\varepsilon_0m)$，得

    $$\chi(\omega)=\frac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega},\qquad \tilde n^2=1+\chi(\omega)=1+\frac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega}.$$

    分离实部虚部（$\tilde n=n+i\kappa$）并记 $D=(\omega_0^2-\omega^2)^2+\gamma^2\omega^2$，有

    $$n^2-\kappa^2=1+\frac{\omega_p^2(\omega_0^2-\omega^2)}{D},\qquad 2n\kappa=\frac{\omega_p^2\gamma\omega}{D}.$$

??? note "推导"
    **目标**：由受迫振子方程求复极化率 $\chi$ 与 $\tilde n^2$。
    **已知**：(1) 方程 $\ddot r+\gamma\dot r+\omega_0^2r=-(eE_0/m)e^{-i\omega t}$；(2) 稳态解 $r=r_0e^{-i\omega t}$；(3) $P=-NZe r$，$\chi=P/(\varepsilon_0E)$，$\tilde n^2=1+\chi$（非磁性介质）。
    **第一步**（振幅）：代入得 $(\omega_0^2-\omega^2-i\gamma\omega)r_0=-eE_0/m$，故 $r_0=-\dfrac{eE_0}{m(\omega_0^2-\omega^2-i\gamma\omega)}$。
    **第二步**（极化率）：$P=-NZe r=\dfrac{NZe^2E_0e^{-i\omega t}}{m(\omega_0^2-\omega^2-i\gamma\omega)}$，故 $\chi=\dfrac{\omega_p^2}{\omega_0^2-\omega^2-i\gamma\omega}$。
    **第三步**（复折射率）：把分母有理化，$\chi=\dfrac{\omega_p^2(\omega_0^2-\omega^2+i\gamma\omega)}{D}$，由 $\tilde n^2=1+\chi$ 与 $\tilde n^2=(n^2-\kappa^2)+2in\kappa$ 比较实虚部即得定理中的两式。
    **结论**：吸收与色散由同一个复极化率的虚部与实部描述；无阻尼且 $\omega\ll\omega_0$ 时 $\chi\approx\omega_p^2/\omega_0^2$ 为实数，$\tilde n$ 回到通常的折射率。$\square$

曲线形状：$\omega<\omega_0$ 时 $n$ 随 $\omega$ 增大而增大（$dn/d\lambda<0$，正常色散）；在 $\omega\approx\omega_0$ 的窄区，$n$ 随 $\omega$ 增大而减小，同时 $2n\kappa$ 出现峰值——反常色散区恰好与吸收峰重合。阻尼很小时吸收峰高反比于 $\gamma$、半高全宽 $\Delta\omega\approx\gamma$（$\Delta\nu=\gamma/2\pi$）。

多种振子时把各项叠加：$\tilde n^2=1+\dfrac{Ne^2}{\varepsilon_0m}\sum_j\dfrac{f_j}{\omega_j^2-\omega^2-i\gamma_j\omega}$；每个 $\omega_j$ 附近出现一个吸收带与相应的反常色散区，带间是正常色散区。经典理论是半唯象的：量子力学保留这一函数形式，但 $\omega_j$ 应理解为两能级间的跃迁频率，$f_j$ 正比于跃迁几率（振子强度），不再是整数电子数。

!!! abstract "定理 3.2（克拉默斯-克勒尼希关系）"
    因果响应要求 $\chi(\omega)$ 在上半复平面解析且 $|\omega|\to\infty$ 时趋于零，于是实部与虚部互为希尔伯特变换。取 $e^{-i\omega t}$、$\tilde n=n+i\kappa$（$\kappa>0$ 表示吸收），对弱吸收介质有

    $$n(\omega)-1=\frac{2}{\pi}\mathcal{P}\int_0^\infty\frac{\omega'\kappa(\omega')}{\omega'^2-\omega^2}\,d\omega',\qquad \kappa(\omega)=-\frac{2\omega}{\pi}\mathcal{P}\int_0^\infty\frac{n(\omega')-1}{\omega'^2-\omega^2}\,d\omega',$$

    其中 $\mathcal{P}$ 表示主值积分。因此吸收谱一旦给定，透明区的色散曲线就被唯一确定；吸收峰的出现必然伴随附近的反常色散。

## 4. 光的散射：瑞利、米氏与天空的颜色

光在均匀介质中沿直线传播；当介质存在与波长可比拟的折射率不均匀区时，各次波不再完全相消，其余方向出现散射光。

!!! abstract "定义 4.1（散射与总消光）"
    散射由介质的不均匀性引起：不均匀团块的尺度与波长可比拟时表现为衍射，远大于波长时表现为反射与折射。按性质分为悬浮质点散射（胶体、乳浊液、烟尘，亦称廷德尔散射）与分子散射（纯净气体或液体中热运动造成的密度涨落；临界点附近涨落很大，出现临界乳光）。若同时有吸收与散射，透射光强为 $I=I_0e^{-(\alpha+\alpha_s)l}$，$\alpha_s$ 为散射系数。

!!! abstract "定理 4.1（瑞利散射定律）"
    当散射体的线度 $a\ll\lambda$ 时，它主要感生电偶极矩，散射光强与波长的四次方成反比：

    $$I_s\propto\omega^4\propto\frac{1}{\lambda^4},$$

    对自然光入射，散射强度的角分布为 $I_s(\theta)=\dfrac{I_0}{2}(1+\cos^2\theta)$，偏振态随观察方向变化。

??? note "推导"
    **要证**：$a\ll\lambda$ 时 $I_s\propto\lambda^{-4}$。
    **已知**：(1) 小颗粒处于均匀交变场中只感生电偶极矩，$p=\alpha\varepsilon_0E$，极化率 $\alpha$ 与频率无关；(2) 偶极辐射远场振幅 $E_s\propto\omega^2p/r$，强度正比于 $|E_s|^2$；(3) 分子热运动破坏次波之间的确定相位，各颗粒的强度直接相加。
    **第一步**（偶极矩）：$p$ 与入射场同频，且 $p\propto E_0$，与 $\omega$ 无关。
    **第二步**（辐射）：$E_s\propto\omega^2E_0/r$，故 $I_s\propto E_s^2\propto\omega^4$。
    **第三步**（波长）：$\omega=2\pi c/\lambda$，所以 $I_s\propto\lambda^{-4}$；偶极辐射的角分布因子 $\sin^2\Theta$ 给出偏振与方向依赖。$\square$

米氏与德拜以球形颗粒严格求解电磁散射，用参数 $ka=2\pi a/\lambda$ 表征：$ka<0.3$ 时瑞利 $\lambda^{-4}$ 律成立；$ka$ 增大后波长依赖减弱并出现振荡；$a/\lambda\gtrsim10$ 时散射几乎与波长无关。于是天空呈蓝色（大气分子与细微密度涨落对短波散射更强）、旭日和夕阳呈红色（阳光斜穿厚大气，短波被散射掉，剩下较多长波），而云、牛奶、石灰水呈白色（水滴或颗粒尺寸远大于可见光波长，散射无色）。

偏振与角分布：自然光入射时，垂直于入射方向（$\theta=90^\circ$）的散射光是线偏振的，振动面垂直于散射平面；在入射方向或逆方向（$\theta=0,\pi$）仍是自然光；$90^\circ$ 的强度只有 $0^\circ$ 的一半，其他方向为部分偏振。若入射光已是线偏振光，各方向散射光仍为线偏振，强度按 $\sin^2\Theta$ 变化（$\Theta$ 为电矢量与观察方向的夹角）。这可由受迫振动的电子作为偶极振子来理解。

## 5. 非弹性散射：拉曼与布里渊

瑞利散射不改变频率，称为弹性散射；若散射过程中介质内部有振动的能量交换，散射光频率便发生移动。

!!! abstract "定义 5.1（拉曼散射）"
    散射光中除原频率 $\omega_0$ 的瑞利线外，还存在 $\omega_0\pm\omega_j$ 的伴线；低频侧（$\omega_0-\omega_j$）称为斯托克斯线，高频侧（$\omega_0+\omega_j$）称为反斯托克斯线。频移 $\omega_j$ 与入射频率 $\omega_0$ 无关，只由散射物质的分子振动频率决定，反映了分子的能级结构；反斯托克斯线通常比斯托克斯线弱得多，这需要量子理论中初末态布居数来解释。

!!! abstract "定理 5.1（极化率调制产生边带）"
    若分子以频率 $\omega_j$ 振动并使极化率受到调制，$\alpha=\alpha_0+\alpha_j\cos\omega_j t$，则在入射场 $E=E_0\cos\omega_0t$ 作用下，

    $$p=\alpha\varepsilon_0E=\alpha_0\varepsilon_0E_0\cos\omega_0t+\frac{\alpha_j\varepsilon_0E_0}{2}[\cos(\omega_0-\omega_j)t+\cos(\omega_0+\omega_j)t],$$

    即散射场含 $\omega_0$、$\omega_0-\omega_j$、$\omega_0+\omega_j$ 三种频率。

??? note "推导"
    **目标**：由极化率随分子振动调制，求感应电偶极矩的频率成分。
    **已知**：(1) $\alpha=\alpha_0+\alpha_j\cos\omega_jt$；(2) $E=E_0\cos\omega_0t$；(3) $p=\alpha\varepsilon_0E$；(4) 积化和差公式。
    **第一步**：$p=\alpha_0\varepsilon_0E_0\cos\omega_0t+\alpha_j\varepsilon_0E_0\cos\omega_0t\cos\omega_jt$。
    **第二步**：利用 $\cos\omega_0t\cos\omega_jt=\frac12[\cos(\omega_0-\omega_j)t+\cos(\omega_0+\omega_j)t]$，得 $\omega_0\pm\omega_j$ 两个边带。
    **结论**：极化率以 $\omega_j$ 周期变化就把入射频率调制出和频与差频，这正是拉曼伴线的经典图像；$\omega_0$ 项对应瑞利散射。$\square$

晶体中的振动分高频光学支与低频声学支：光学支参与的散射叫拉曼散射，声学支（声子）参与的叫布里渊散射，后者的频移很小（约 $0.1\sim2\ \mathrm{cm}^{-1}$，属微波波段），拉曼频移常在 $50\sim1000\ \mathrm{cm}^{-1}$。任何元激发（如自旋波、等离激元）也能参与非弹性散射。拉曼光谱是研究分子结构与对称性的重要工具；入射光足够强时会出现受激拉曼散射，属于[非线性光学](nonlinear-optics.md)的内容。

## 6. 相速度、群速度与折射率测量

理想单色波的等相面以相速度 $v_p=\omega/k=c/n$ 推进；实际波列是有限长的波包，检测到的信号速度由包络决定。

!!! abstract "定义 6.1（相速度与群速度）"
    相速度 $v_p=\omega/k$ 是等相面的传播速度；准单色波包（频率在 $\omega\pm\Delta\omega/2$、波数在 $k\pm\Delta k/2$ 内）的包络中心速度为群速度

    $$v_g=\frac{d\omega}{dk}.$$

    严格推导把波包写成傅里叶积分，对 $\omega(k)$ 在中心波数附近展开到一次项，可得包络以 $d\omega/dk$ 移动。

!!! abstract "定理 6.1（相速度与群速度的关系）"
    以真空波长 $\lambda$ 表示，折射率 $n(\lambda)$ 满足

    $$v_g=\frac{d\omega}{dk}=\frac{c}{n-\lambda\,dn/d\lambda}\approx\frac{c}{n}\left(1+\frac{\lambda}{n}\frac{dn}{d\lambda}\right),$$

    近似式在弱色散（$|\lambda dn/d\lambda|\ll n$）下成立。无色散时 $v_g=v_p$；正常色散 $dn/d\lambda<0$ 时 $n_g=n-\lambda dn/d\lambda>n$，故 $v_g<v_p$；反常色散 $dn/d\lambda>0$ 时 $v_g>v_p$。

??? note "推导"
    **目标**：由波包包络速度导出 $v_g=d\omega/dk$ 与折射率的关系。
    **已知**：(1) 两列频率相近、振幅相同的波 $E_i=A\cos(\omega_it-k_iz)$；(2) 令 $\Delta\omega=(\omega_1-\omega_2)/2$、$\Delta k=(k_1-k_2)/2$、$\omega_0=(\omega_1+\omega_2)/2$、$k_0=(k_1+k_2)/2$，且 $|\Delta\omega|\ll\omega_0$、$|\Delta k|\ll k_0$；(3) 和差化积公式。
    **第一步**（拍）：$E=2A\cos(\Delta\omega t-\Delta kz)\cos(\omega_0t-k_0z)$，高频等相面速度为 $\omega_0/k_0$，包络等幅面速度为 $\Delta\omega/\Delta k$，取微分得 $v_g=d\omega/dk$。
    **第二步**（折射率）：$k=\omega n(\omega)/c$，$dk/d\omega=[n+\omega dn/d\omega]/c$，故 $v_g=c/(n+\omega dn/d\omega)$。
    **第三步**（波长）：$\omega=2\pi c/\lambda$ 给出 $\omega dn/d\omega=-\lambda dn/d\lambda$，代入得 $v_g=c/(n-\lambda dn/d\lambda)$；对弱色散作二项式展开得到近似式。
    **结论**：群速度是能量的传播速度，也是通常测得的信号速度；相速度可以超过 $c$，但因果律要求信号速度不超过 $c$。$\square$

注意反常色散区通常伴随强烈吸收，此时群速度的概念与公式也不再有简单意义。历史上，傅科和迈克耳孙测的是介质中的群速度，而折射率法测的是相速度；对钠黄光在 $\mathrm{CS_2}$ 中，$n=1.624$、$\lambda dn/d\lambda=-0.102$，得 $n-\lambda dn/d\lambda=1.726$，与速度法 $c/v_g\approx1.722$ 符合，这正是引入群速度概念的原因。

折射率测量主要有三类：棱镜最小偏向角法，$n=\sin[(A+\delta_{\min})/2]/\sin(A/2)$（顶角较小时 $\delta_{\min}\approx(n-1)A\propto n$）；全反射临界角法，$\sin i_c=1/n$；干涉法测光程差或相位差，可精确得到 $n$ 的微小变化。对吸收介质则需用椭偏或反射/透射谱同时定出复折射率的实部与虚部。速度法测得的是 $c/v_g$，不能直接当作 $n=c/v_p$。

## 例题

!!! example "例 1.1（吸收定律与厚度）"
    某介质对某单色光的吸收系数 $\alpha=0.32\ \mathrm{cm}^{-1}$。求透射光强分别为入射光强的 $10\%$、$20\%$、$50\%$、$80\%$ 时介质的厚度。

??? note "解答"
    **第一步**（反解）：由 $I=I_0e^{-\alpha l}$ 得 $l=\dfrac1\alpha\ln\dfrac{I_0}{I}$。
    **第二步**（代入）：$T=10\%$ 时 $l=7.20\ \mathrm{cm}$；$20\%$ 时 $5.03\ \mathrm{cm}$；$50\%$ 时 $2.17\ \mathrm{cm}$；$80\%$ 时 $0.697\ \mathrm{cm}$。
    **第三步**（校核）：光强每降为 $1/e$，厚度增加 $\alpha^{-1}=3.125\ \mathrm{cm}$，与上述数值一致。$\square$

!!! example "例 2.1（柯西公式拟合与色散率）"
    某玻璃对 $\lambda=4358\ \text{Å}$ 和 $5461\ \text{Å}$ 的折射率分别为 $1.65250$ 和 $1.62450$。用二常数柯西公式求 $A,B$，并计算 $\lambda=5893\ \text{Å}$ 的 $n$ 与 $dn/d\lambda$。

??? note "解答"
    **第一步**（联立）：$B=\dfrac{n_1-n_2}{1/\lambda_1^2-1/\lambda_2^2}=1.464\times10^6\ \text{Å}^2$，$A=n_1-B/\lambda_1^2=1.5754$。
    **第二步**（折射率）：$n(5893\ \text{Å})=A+B/(5893\ \text{Å})^2=1.6176$。
    **第三步**（色散率）：$dn/d\lambda=-2B/\lambda^3=-1.43\times10^{-5}\ \text{Å}^{-1}=-1.43\times10^{-4}\ \text{nm}^{-1}$，为负，属正常色散。$\square$

!!! example "例 6.1（二硫化碳中的群速度）"
    已知 $\mathrm{CS_2}$ 对钠黄光的折射率 $n=1.624$，色散率满足 $\lambda dn/d\lambda=-0.102$。求群速度 $v_g/c$ 及 $c/v_g$，并与速度法测得的 $1.722$ 比较。

??? note "解答"
    **第一步**（群折射率）：$n_g=n-\lambda dn/d\lambda=1.624+0.102=1.726$。
    **第二步**（群速度）：$v_g=c/n_g=c/1.726=0.5794c$，$c/v_g=1.726$。
    **第三步**（比较）：与迈克耳孙速度法的 $1.722$ 相差约 $0.2\%$；若用乘法近似式 $v_g\approx(c/n)(1+\lambda dn/d\lambda/n)$ 会得到 $0.5771c$，比精确式小约 $0.4\%$。$\square$

## 习题

1. 一玻璃管长 $3.50\ \mathrm{m}$，内贮标准大气压下的某种气体，吸收系数为 $0.1650\ \mathrm{m}^{-1}$。求透射光强的百分比。
2. 一棱镜顶角 $50^\circ$，材料满足二常数柯西公式，$A=1.53974$、$B=4.6528\times10^5\ \text{Å}^2$。求它对 $\lambda=5500\ \text{Å}$ 在最小偏向角处的色散本领 $d\delta/d\lambda$。
3. 照相镜头与底片的响应限制在 $3900$–$6200\ \text{Å}$，太阳光谱在此范围内视为常数；若滤色镜把 $\lambda<5500\ \text{Å}$ 的光全部吸收，求天空散射光中被去掉的百分比（散射服从瑞利定律）。

??? note "习题答案"
    **1.** $T=e^{-\alpha l}=e^{-0.1650\times3.50}=e^{-0.5775}\approx56.1\%$。
    **2.** $n=1.5551$，$\delta_{\min}=2\arcsin(n\sin25^\circ)-50^\circ\approx32.18^\circ$；$dn/d\lambda=-5.59\times10^{-6}\ \text{Å}^{-1}$，故 $d\delta/d\lambda=\dfrac{2\sin25^\circ}{\cos41.09^\circ}\dfrac{dn}{d\lambda}\approx-6.27\times10^{-6}\ \mathrm{rad/Å}\approx-6.27\times10^{-5}\ \mathrm{rad/nm}$。
    **3.** $I_s\propto\lambda^{-4}$，去掉的比例为 $\dfrac{\int_{3900}^{5500}\lambda^{-4}d\lambda}{\int_{3900}^{6200}\lambda^{-4}d\lambda}=\dfrac{3900^{-3}-5500^{-3}}{3900^{-3}-6200^{-3}}\approx85.7\%$。

## 相关页面

- [光的电磁理论与叠加](electromagnetic-waves.md)：平面波、复振幅与群速度。
- [偏振与双折射](polarization.md)：散射光偏振与晶体的各向异性。
- [非线性光学](nonlinear-optics.md)：受激拉曼散射、饱和吸收与自聚焦。
- [激光与光的量子性](lasers-quantum-light.md)：吸收、受激辐射与光子的量子图像。
- [麦克斯韦方程与电磁波](../electromagnetism/maxwell-waves.md)：介质中的波速与折射率。
- [原子物理](../quantum/atomic-physics.md)：能级跃迁、吸收光谱与振子强度。
- [复变函数](../../math/complex-analysis/index.md)：解析函数、色散关系与留数计算。
- [光的本性](../quantum/light.md)：量子物理导论中的光学概述。
