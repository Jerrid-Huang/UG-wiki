# 近似方法：变分法、WKB 与绝热近似

精确可解的量子力学问题屈指可数，绝大多数只能靠近似。本页讲三种互不重叠的策略：变分法只用一条不等式就给出基态能量的上界；WKB 把波函数写成“缓慢变化的振幅乘快速振荡的相位”，给出束缚态量子化条件与隧穿概率；绝热近似处理外部参数缓慢变化的系统，并由此引出只依赖路径的 Berry 相位。前置是定态薛定谔方程、一维定态问题与期望值的基本运算。

!!! tip "前置与后续"
    - 前置：[薛定谔方程与一维定态问题](../quantum/schrodinger.md) 的方势阱、势垒与经典转折点；[定态微扰与散射](perturbation-scattering.md) 中的能级展开。
    - 后续：[对称性与守恒律](symmetry-conservation.md) 中的宇称与选择定则；[角动量与对称性](angular-momentum.md) 中的角动量本征态与球谐函数。

## 1. 变分原理：基态能量的上界

变分法不要求存在小参数，它只用一个事实：任何归一化态上能量的期望值都不会低于基态能量。于是把含未知参数的试探函数代入，再对参数极小化，就得到基态能量的严格上界；试探态越接近真实基态，上界越紧。

!!! abstract "定义 1.1（能量泛函）"
    设 $H$ 为自伴算符且有下界。对 $H$ 定义域内任一非零态 $|\phi\rangle$，定义**能量泛函**
    
    $$E[\phi]=\frac{\langle\phi|H|\phi\rangle}{\langle\phi|\phi\rangle}.$$
    
    $E[\phi]$ 对 $|\phi\rangle$ 的标量倍数不变，故只需在归一化态上取值。

!!! abstract "定理 1.1（变分原理）"
    设 $H$ 的本征值为 $E_0\le E_1\le E_2\le\cdots$，对应本征态 $|0\rangle,|1\rangle,\dots$。则：(1) 对一切非零 $|\phi\rangle$ 有 $E[\phi]\ge E_0$，等号成立当且仅当 $|\phi\rangle$ 属于基态本征子空间；(2) 若 $|\phi\rangle$ 与 $|0\rangle,\dots,|n\rangle$ 都正交，则 $E[\phi]\ge E_{n+1}$；(3) $E[\phi]$ 在 $|\phi\rangle$ 处的驻值条件恰为 $H|\phi\rangle=E[\phi]|\phi\rangle$。

??? note "证明"
    **要证**：(1) 上界与等号条件；(2) 正交约束下的更高上界；(3) 驻值条件即本征方程。
    
    **已知**：(i) $\{|n\rangle\}$ 是完备正交归一基，$H|n\rangle=E_n|n\rangle$；(ii) $E_0\le E_1\le\cdots$；(iii) 展开 $|\phi\rangle=\sum_n c_n|n\rangle$，故 $\langle\phi|\phi\rangle=\sum_n|c_n|^2$，$\langle\phi|H|\phi\rangle=\sum_n E_n|c_n|^2$；(iv) 定义 1.1 的能量泛函。
    
    **第一步（平均值给出上界）**：由 (iii) 把 $E[\phi]-E_0$ 写成以 $|c_n|^2$ 为权重的加权平均，
    
    $$E[\phi]-E_0=\frac{\sum_n(E_n-E_0)|c_n|^2}{\sum_n|c_n|^2}\ge0,$$
    
    因为每一项 $E_n-E_0\ge0$ 而分母为正。这就是 (1) 的不等式；等号成立当且仅当每个满足 $E_n>E_0$ 的系数 $c_n$ 为零，即 $|\phi\rangle$ 只含基态分量。
    
    **第二步（正交约束）**：若 $c_0=\cdots=c_n=0$，则分子中只有 $E_k-E_{n+1}\ge0$（$k\ge n+1$）的项，同一算法给出 $E[\phi]-E_{n+1}\ge0$，这是 (2)。
    
    **第三步（驻值即本征方程）**：取变分 $|\phi\rangle\to|\phi\rangle+|\delta\phi\rangle$，在 $\langle\phi|\phi\rangle=1$ 下展开到一阶，
    
    $$\delta E=\langle\delta\phi|H|\phi\rangle+\langle\phi|H|\delta\phi\rangle-2E[\phi]\operatorname{Re}\langle\delta\phi|\phi\rangle=2\operatorname{Re}\langle\delta\phi|\big(H-E[\phi]\big)|\phi\rangle .$$
    
    它对一切 $|\delta\phi\rangle$ 为零，当且仅当 $\big(H-E[\phi]\big)|\phi\rangle=0$；反之 $H$ 的任何本征态都使一阶变分为零，于是驻值条件与定态方程等价。
    
    **结论**：能量泛函的最小值就是基态能量，任何试探态给出的是上界；要估计第 $n$ 个激发态，必须先与低能态正交。$\square$

## 2. 参数化试探函数：标度变分与氦原子

把试探态取成带参数的一族函数，变分就退化为有限维极小化（Ritz 法）。这类计算的价值在于结果保证是上界：与实验值之差直接给出近似误差的证据。氦原子是最典型的例子——电子间排斥没有解析处理，但一个可调的“有效核电荷”已能把能量估计到实验值 $2\%$ 以内。

!!! abstract "定理 2.1（氦原子的标度变分上界）"
    采用原子单位（$\hbar=m_e=e=1$，长度以玻尔半径计，能量以 Hartree 计，$1$ Hartree $=27.21$ eV）。氦原子的哈密顿量为
    
    $$H=-\frac{\nabla_1^2}{2}-\frac{\nabla_2^2}{2}-\frac{Z}{r_1}-\frac{Z}{r_2}+\frac{1}{r_{12}},\qquad Z=2,\quad r_{12}=|\mathbf r_1-\mathbf r_2|,$$
    
    取一维试探族 $\psi_{Z_e}(\mathbf r_1,\mathbf r_2)=\dfrac{Z_e^3}{\pi}e^{-Z_e(r_1+r_2)}$，则
    
    $$E(Z_e)=Z_e^2-2ZZ_e+\frac{5}{8}Z_e,\qquad \min_{Z_e}E(Z_e)=-\Big(Z-\frac{5}{16}\Big)^2 .$$
    
    对 $Z=2$，极小点 $Z_e=27/16=1.6875$，$E_{\min}=-2.8477$ Hartree $=-77.5$ eV，比实验值 $-79.0$ eV 高；而固定 $Z_e=Z$ 只给 $-2.75$ Hartree $=-74.8$ eV。

??? note "推导"
    **要证**：$E(Z_e)=Z_e^2-2ZZ_e+\frac58Z_e$，极小点 $Z_e=Z-\frac{5}{16}$，且 $\min E=-(Z-\frac{5}{16})^2$。
    
    **已知**：(i) 电荷 $\zeta$ 的氢样 $1s$ 态满足 $\langle T\rangle=\zeta^2/2$、$\langle 1/r\rangle=\zeta$（维里定理）；(ii) 两个电荷 $\zeta$ 的 $1s$ 态之间 $\langle 1/r_{12}\rangle=\frac58\zeta$，可由 Laplace 展开 $\frac{1}{r_{12}}=\sum_{k}\frac{r_{<}^{k}}{r_{>}^{k+1}}P_k(\cos\theta_{12})$ 逐项积分得到；(iii) $\psi_{Z_e}$ 是单粒子函数的乘积，$H$ 的动能与核吸引项按电子相加。
    
    **第一步（动能与核吸引）**：每个电子贡献动能 $Z_e^2/2$ 与核吸引 $-ZZ_e$，两项合计 $Z_e^2-2ZZ_e$。
    
    **第二步（电子排斥）**：由 (ii) 直接得 $\langle 1/r_{12}\rangle=\frac58Z_e$，它与 $Z$ 无关，只随试探电荷增长。
    
    **第三步（极小化）**：$E(Z_e)$ 是二次式，$dE/dZ_e=2Z_e-2Z+\frac58=0$ 给 $Z_e=Z-\frac{5}{16}$；把 $Z_e=Z-\frac{5}{16}$ 代入并合并同类项，一次项恰好抵消，得 $\min E=-Z_e^2=-(Z-\frac{5}{16})^2$。
    
    **结论**：一个参数 $Z_e<Z$ 就把“内层电子屏蔽核电荷”的物理装进了试探函数，上界因此比一阶微扰的 $-74.8$ eV 更紧。$\square$

## 3. WKB 近似与量子化条件

当势能在波长的尺度上变化很慢时，波函数仍是“快速振荡乘缓慢变化的包络”。WKB 近似把这一图像写成显式解：相位由动量沿路径积分给出，振幅与 $1/\sqrt{p}$ 成正比。困难全部集中在经典转折点，而转折点的处理恰好决定了量子化条件中的半整数偏移。

!!! abstract "定义 3.1（WKB 波函数）"
    设 $p(x)=\sqrt{2m(E-V(x))}$ 为经典动量。在 $E>V$ 的经典区
    
    $$\psi(x)\approx\frac{C}{\sqrt{p(x)}}\exp\Big(\pm\frac{i}{\hbar}\int^{x}p(x')\,dx'\Big),$$
    
    在 $E<V$ 的禁戒区把 $p$ 换成 $i|p|$，指数变成实的 $\exp(\pm\frac{1}{\hbar}\int^{x}|p|\,dx')$。适用条件是把 $\hbar$ 视为小量的一阶近似，即
    
    $$\Big|\frac{d}{dx}\frac{\hbar}{p(x)}\Big|=\frac{\hbar|p'(x)|}{p^2}\ll1,$$
    
    它恰在转折点 $p=0$ 处失效，那里必须另行处理。

!!! abstract "定理 3.1（WKB 量子化条件）"
    设 $x_1<x_2$ 为束缚态的两个经典转折点。(1) 两侧都是光滑转折点（势从下方穿入 $E$）时，允许的能量满足
    
    $$\int_{x_1}^{x_2}p(x)\,dx=\Big(n-\frac12\Big)\pi\hbar,\qquad n=1,2,3,\dots$$
    
    (2) 一端是刚性壁（势在有限 $x$ 处跳到 $+\infty$）时，积分从硬壁算到转折点，右端改为 $(n-\frac14)\pi\hbar$；(3) 两端都是刚性壁时右端为 $n\pi\hbar$。三种情形只差 $\frac{\pi}{4}\hbar$ 的整数倍偏移，在 $n\gg1$ 的半经典区几乎无差别，但低 $n$ 时要选对硬壁的数目。

??? note "推导"
    **要证**：两端光滑转折点时 $\int_{x_1}^{x_2}p\,dx=(n-\frac12)\pi\hbar$，以及硬壁情形的偏移量。
    
    **已知**：(i) 定义 3.1 的经典区解；(ii) 右转折点 $x_2$ 的 Airy 连接公式给出经典区内 $\psi\propto p^{-1/2}\sin\big(\frac1\hbar\int_x^{x_2}p\,dx'+\frac{\pi}{4}\big)$，左转折点 $x_1$ 的连接公式给出 $\psi\propto p^{-1/2}\sin\big(\frac1\hbar\int_{x_1}^{x}p\,dx'+\frac{\pi}{4}\big)$（连接公式由转折点邻域线性化 $V$、用 Airy 函数渐近式匹配得到；两侧的相位偏移都是 $+\frac{\pi}{4}$）；(iii) 允许区内任一解都可写成 $p^{-1/2}\sin\theta$（同一频率的正弦与余弦组合仍是正弦），故两种写法只能相差常数倍，即 $\sin\theta_R=\pm\sin\theta_L$，等价于 $\theta_R+\theta_L$ 或 $\theta_R-\theta_L$ 为 $\pi$ 的整数倍。
    
    **第一步（写出两端相位）**：记 $\theta_R=\frac1\hbar\int_x^{x_2}p\,dx'+\frac{\pi}{4}$，$\theta_L=\frac1\hbar\int_{x_1}^{x}p\,dx'+\frac{\pi}{4}$，则 $\theta_R+\theta_L=\frac1\hbar\int_{x_1}^{x_2}p\,dx'+\frac{\pi}{2}$ 与 $x$ 无关，而 $\theta_R-\theta_L=\frac1\hbar\big(\int_x^{x_2}-\int_{x_1}^{x}\big)p\,dx'$ 随 $x$ 严格变化（在允许区内 $p>0$，其导数为 $-2p/\hbar\ne0$）。
    
    **第二步（排除一个条件、解出量子化）**：由 (iii)，$\theta_R-\theta_L$ 不可能恒为常数，故只能 $\theta_R+\theta_L=n\pi$，即 $\frac1\hbar\int_{x_1}^{x_2}p\,dx=n\pi-\frac{\pi}{2}$，正是 (1)。
    
    **第三步（硬壁）**：硬壁要求 $\psi=0$，连接条件退化为 $\sin\big(\frac1\hbar\int_{x_1}^{x}p\,dx'\big)=0$，故右端为整数倍的 $\pi\hbar$；只在一侧有硬壁时两个条件合起来多出 $\frac{\pi}{4}$ 的相位，右端为 $(n-\frac14)\pi\hbar$。
    
    **结论**：量子化条件把“允许的能量”化为一次定积分，每个光滑转折点贡献 $\frac{\pi}{4}$ 的相位损失，硬壁不贡献。$\square$

## 4. 隧穿与 WKB 透射系数

禁戒区的 WKB 解是实的指数函数，透射概率由指数在垒上的衰减决定。这给出隧穿最重要的特征：透射系数对垒宽与 $\sqrt{V-E}$ 是指数敏感的，因此微小的势垒变化就能带来数量级差异——这是扫描隧道显微镜能达到原子分辨率的物理基础。

!!! abstract "定理 4.1（WKB 透射系数）"
    设能量为 $E$ 的粒子自左侧入射，经典禁戒区为 $a<x<b$，$|p(x)|=\sqrt{2m(V(x)-E)}$，并设垒“高而宽”（$e^{-2\gamma}\ll1$）。则透射概率
    
    $$T\approx e^{-2\gamma},\qquad \gamma=\frac1\hbar\int_a^{b}\sqrt{2m\big(V(x)-E\big)}\,dx .$$
    
    对高 $V_0>E$、宽 $L$ 的方垒，精确解为 $T=\big[1+\frac{V_0^2\sinh^2\kappa L}{4E(V_0-E)}\big]^{-1}$，$\kappa=\sqrt{2m(V_0-E)}/\hbar$，其指数因子与 WKB 结果相同，仅前置因子不同。

??? note "推导"
    **要证**：$T\approx e^{-2\gamma}$，其中 $\gamma$ 是垒上 $|p|$ 对长度积分除以 $\hbar$。
    
    **已知**：(i) 垒外为自由区，左侧 $\psi=Ae^{ikx}+Be^{-ikx}$、右侧 $\psi=Fe^{ikx}$；(ii) 垒内 WKB 解为两项 $|p|^{-1/2}\exp(\pm\frac1\hbar\int_a^x|p|)$（定义 3.1）；(iii) 垒高而宽时向右指数增长的项必须几乎为零，故其系数 $\approx0$；(iv) 概率流对平面波给出 $|A|^2$ 与 $|F|^2$，故 $T=|F|^2/|A|^2$。
    
    **第一步（垒内的衰减）**：由 (iii) 垒内只剩衰减项，从 $a$ 走到 $b$ 时振幅被乘上 $\exp\big(-\frac1\hbar\int_a^b|p|\,dx'\big)=e^{-\gamma}$。
    
    **第二步（边界匹配）**：在 $x=a$ 与 $x=b$ 两侧要求波函数与导数连续，匹配只涉及 $\sqrt{p}$ 的比值与 $O(1)$ 的因子，它们与 $\hbar$ 无关；指数部分完全由第一步给出。
    
    **第三步（平方即概率）**：由 (iv) 把 $|F|/|A|\sim e^{-\gamma}$ 平方得 $T\approx e^{-2\gamma}$。与方垒精确式比较：$\kappa L\gg1$ 时 $\sinh\kappa L\simeq\frac12e^{\kappa L}$，得 $T\simeq\frac{16E(V_0-E)}{V_0^2}e^{-2\kappa L}$，指数与 $\gamma=\kappa L$ 一致。
    
    **结论**：WKB 正确给出隧穿的指数律，前置因子需另算；比较不同垒的相对隧穿率可靠，求绝对速率则须谨慎。$\square$

## 5. 绝热近似与 Berry 相位

若哈密顿量随外部参数缓慢变化，系统会“跟上”瞬时本征态：从第 $n$ 个本征态出发，始终留在瞬时第 $n$ 个本征态上。相位则分成两部分——随时间累积的动力学相位，以及只依赖参数空间路径的几何相位。后者在闭合回路上与相位约定无关，是可测量的量。

!!! abstract "定理 5.1（绝热定理）"
    设 $H(t)$ 依赖外部参数 $\mathbf R(t)$ 缓慢变化，瞬时本征问题 $H(t)|n(t)\rangle=E_n(t)|n(t)\rangle$ 的谱在全程离散且非简并。若系统初始处于 $|n(0)\rangle$，且参数变化的特征时间 $T_e$ 远大于 $T_i=\hbar/\min_{m\ne n}|E_m-E_n|$，则到 $O(T_i/T_e)$ 为止
    
    $$|\Psi(t)\rangle=e^{i\theta_n(t)}e^{i\gamma_n(t)}|n(t)\rangle,\qquad \theta_n(t)=-\frac1\hbar\int_0^tE_n(t')\,dt' .$$
    
    $\theta_n$ 是**动力学相位**，$\gamma_n$ 是**几何相位**。绝热条件也可写成 $|\langle m|\dot H|n\rangle|\ll|E_m-E_n|^2/\hbar$：能级间隙越大、哈密顿量变得越慢，绝热近似越好。

!!! abstract "定理 5.2（Berry 相位）"
    在定理 5.1 的设置下，用归一化瞬时本征态表示 $\gamma_n$，则
    
    $$\gamma_n(T)=i\int_0^T\langle n(t)|\partial_t n(t)\rangle\,dt=i\oint_C\langle n(\mathbf R)|\nabla_{\mathbf R}n(\mathbf R)\rangle\cdot d\mathbf R .$$
    
    对闭合回路 $C$，$\gamma_n$ 与 $|n\rangle$ 的相位约定无关，称为 **Berry 相位**。对自旋 $1/2$ 在方向绕 $z$ 轴扫出张角 $\alpha$ 的锥面的磁场中（$H=\frac{e}{m}\mathbf B\cdot\mathbf S$）沿回路一周的情形，自旋沿 $\mathbf B$ 的瞬时态获得 $\gamma_\pm=\mp\frac12\Omega$，其中 $\Omega=2\pi(1-\cos\alpha)$ 是回路在参数空间张成的立体角。

??? note "证明"
    **要证**：$\dot\gamma_n=i\langle n|\partial_t n\rangle$，从而几何相位是联络沿路径的积分；闭合回路上它与相位约定无关，并给出 $\gamma_\pm=\mp\frac12\Omega$。
    
    **已知**：(i) 定理 5.1 的绝热形式 $|\Psi\rangle=e^{i\theta}e^{i\gamma}|n(t)\rangle$；(ii) $i\hbar\partial_t|\Psi\rangle=H|\Psi\rangle$ 与 $H|n\rangle=E_n|n\rangle$；(iii) 归一化 $\langle n|n\rangle=1$，故 $\langle n|\partial_t n\rangle$ 为纯虚数；$\dot\theta=-E_n/\hbar$。
    
    **第一步（代入薛定谔方程）**：取时间导数
    
    $$i\hbar\partial_t|\Psi\rangle=e^{i\theta}e^{i\gamma}\Big[\big(-\hbar\dot\theta-\hbar\dot\gamma\big)|n\rangle+i\hbar|\partial_t n\rangle\Big],$$
    
    右端 $H|\Psi\rangle=E_ne^{i\theta}e^{i\gamma}|n\rangle$。用 $\dot\theta=-E_n/\hbar$ 消去两边的 $E_n$ 项，得 $-\hbar\dot\gamma|n\rangle+i\hbar|\partial_t n\rangle=0$。
    
    **第二步（投影到 $|n\rangle$）**：左乘 $\langle n|$，用 (iii) 得 $\dot\gamma=i\langle n|\partial_t n\rangle$，积分即得定理中的第一式；把时间导数换成 $\nabla_{\mathbf R}$ 与 $\dot{\mathbf R}$ 得第二式。
    
    **第三步（规范不变性与实例）**：作 $|n\rangle\to e^{i\lambda(\mathbf R)}|n\rangle$，联络变成 $A\to A-\nabla_{\mathbf R}\lambda$，而 $\lambda$ 单值时 $\oint_C\nabla_{\mathbf R}\lambda\cdot d\mathbf R=0$，故闭合回路的 $\gamma_n$ 不变。对自旋 $1/2$ 取 $|n\rangle=(\cos\frac\alpha2,\,e^{i\varphi}\sin\frac\alpha2)$，$\varphi=\omega t$，则 $i\langle n|\partial_\varphi n\rangle=-\sin^2\frac\alpha2=-\frac{1-\cos\alpha}{2}$，绕一周积出 $\gamma_+=-\pi(1-\cos\alpha)=-\frac{\Omega}{2}$。
    
    **结论**：几何相位是瞬时本征态在参数空间中的和乐，闭合回路上可观测；它只依赖路径的几何形状，不依赖走完路径所用的时间。$\square$

## 例题

!!! example "例 1（三角试探函数与无限深势阱）"
    宽度为 $a$ 的无限深势阱中取“三角形”试探函数
    
    $$\psi(x)=\begin{cases}Ax, & 0\le x\le a/2,\\ A(a-x), & a/2\le x\le a,\\ 0, & \text{其它},\end{cases}\qquad A=\frac2a\sqrt{\frac3a},$$
    
    估计基态能量，并与精确值 $\pi^2\hbar^2/(2ma^2)$ 比较。

??? note "解答"
    阱内 $V=0$，故 $\langle H\rangle=\langle T\rangle$。$\psi'$ 是分段常数（$A$ 与 $-A$），于是 $\psi''=A\delta(x)-2A\delta(x-a/2)+A\delta(x-a)$。利用 $\int\delta(x-x_0)\psi(x)\,dx=\psi(x_0)$ 且 $\psi(0)=\psi(a)=0$，
    
    $$\langle H\rangle=-\frac{\hbar^2}{2m}\int\psi\psi''\,dx=\frac{\hbar^2}{2m}\cdot2A\psi\Big(\frac a2\Big)=\frac{\hbar^2A^2a}{2m}=\frac{6\hbar^2}{ma^2}=\frac{12\hbar^2}{2ma^2}.$$
    
    与精确值之比为 $12/\pi^2\approx1.216$，即上界高出基态 $21.6\%$。误差来源清楚可见：真实基态是光滑的正弦，而三角形在 $x=a/2$ 处有尖点，$\psi'$ 的跳变把动能算大了。

!!! example "例 2（WKB 估计场致发射的隧穿概率）"
    金属中的电子在外电场下要穿过由镜像势与外场构成的三角形势垒，近似取 $V(x)=V_0-eFx$（$x>0$），$V_0$ 为功函数。取 $V_0-E=4.5$ eV、$F=5.0\times10^{9}$ V/m，估算其透射概率的指数因子。

??? note "解答"
    禁戒区从 $x=0$ 到 $x_0=(V_0-E)/(eF)$，$|p|=\sqrt{2m(V_0-E-eFx)}$。令 $u=V_0-E-eFx$，$dx=-du/(eF)$，
    
    $$\gamma=\frac1\hbar\int_0^{x_0}\sqrt{2m\,u}\,\frac{du}{eF}=\frac{2\sqrt{2m}\,(V_0-E)^{3/2}}{3\hbar\,eF}.$$
    
    代入 $eF=1.60\times10^{-19}\times5.0\times10^{9}=8.0\times10^{-10}$ N 与 $V_0-E=7.2\times10^{-19}$ J，
    
    $$\gamma=\frac{2\times1.35\times10^{-15}\times(7.2\times10^{-19})^{3/2}}{3\times1.055\times10^{-34}\times8.0\times10^{-10}}\approx6.5,\qquad T\approx e^{-13}\approx2\times10^{-6}.$$
    
    电场加倍时 $\gamma$ 减半，$T$ 增至 $e^{-6.5}\approx1.5\times10^{-3}$，即约 $10^3$ 倍。这种对电场的指数敏感性正是场致发射与扫描隧道显微镜的工作基础。

!!! example "例 3（自旋 1/2 的 Berry 相位）"
    大小不变、方向绕 $z$ 轴以张角 $\alpha=\pi/3$ 匀速转动的磁场中放一个电子，$H=\frac{e}{m}\mathbf B\cdot\mathbf S$。求自旋始终沿 $\mathbf B$ 的态绕行一周后累积的 Berry 相位。

??? note "解答"
    沿 $\mathbf B$ 的瞬时本征态为 $\chi_+=(\cos\frac\alpha2,\,e^{i\varphi}\sin\frac\alpha2)$，$\varphi=\omega t$。由定理 5.2，注意第一分量与 $\varphi$ 无关，
    
    $$i\langle\chi_+|\partial_\varphi\chi_+\rangle=i\Big(e^{-i\varphi}\sin\frac\alpha2\Big)\Big(i\,e^{i\varphi}\sin\frac\alpha2\Big)=-\sin^2\frac\alpha2=-\frac{1-\cos\alpha}{2}.$$
    
    绕一周积出 $\gamma_+=-\pi(1-\cos\alpha)=-\frac{\Omega}{2}$，$\Omega=2\pi(1-\cos\alpha)$ 为回路张成的立体角。$\alpha=\pi/3$ 时 $\cos\alpha=\frac12$，$\Omega=\pi$，故 $\gamma_+=-\frac{\pi}{2}$；$\chi_-$ 取相反号，$\gamma_-=+\frac{\pi}{2}$。
    
    关键在于 $\gamma_\pm$ 与转动快慢无关：只要绝热条件 $\omega\ll\omega_1=eB/m$ 成立，两个态累积的几何相位就固定为 $\mp\pi(1-\cos\alpha)$（二者相差一个立体角 $\Omega$），可由自旋干涉实验测出。

## 习题

1. 用高斯试探函数 $\phi_b(x)=(2b/\pi)^{1/4}e^{-bx^2}$ 求 $\delta$ 势 $V(x)=-\alpha\delta(x)$ 的基态能量上界，并把最优值与精确值 $-m\alpha^2/(2\hbar^2)$ 比较。
2. 用硬壁加光滑转折点的量子化条件求线性势 $V(x)=kx$（$x>0$，$x<0$ 处 $V=\infty$）的能级，并与 Airy 函数零点给出的精确能级比较前三个。
3. 同一磁场回路下，比较自旋沿 $\mathbf B$ 与逆 $\mathbf B$ 两个态的动力学相位与几何相位，说明如何用相位之和与差分离这两部分。

??? note "习题答案"
    **1.** 对 $\phi_b$ 有 $\langle T\rangle=\hbar^2b/(2m)$、$\langle V\rangle=-\alpha\phi_b(0)^2=-\alpha\sqrt{2b/\pi}$，故
    
    $$E(b)=\frac{\hbar^2b}{2m}-\alpha\sqrt{\frac{2b}{\pi}},\qquad \frac{dE}{db}=\frac{\hbar^2}{2m}-\frac{\alpha}{\sqrt{2\pi b}}=0,$$
    
    得 $b=2m^2\alpha^2/(\pi\hbar^4)$ 与 $E_{\min}=-m\alpha^2/(\pi\hbar^2)$。它与精确值之比为 $2/\pi\approx0.637$，是合理但偏松的上界：高斯型在 $x=0$ 处不够尖，而那里恰是 $\delta$ 势最需要分辨的地方。
    
    **2.** 硬壁在 $x=0$，转折点 $x_2=E/k$，$p=\sqrt{2m(E-kx)}$，故
    
    $$\int_0^{E/k}\sqrt{2m(E-kx)}\,dx=\frac{2\sqrt{2m}}{3k}E^{3/2}=\Big(n-\frac14\Big)\pi\hbar,$$
    
    即 $E_n=\big[\frac{3\pi k\hbar}{2\sqrt{2m}}(n-\frac14)\big]^{2/3}$。记 $z_n$ 为 $\mathrm{Ai}(-z)$ 的第 $n$ 个零点，精确能级为 $E_n^{\rm ex}=(\hbar^2k^2/2m)^{1/3}z_n$，而 WKB 结果等价于 $z_n^{\rm WKB}=[\frac{3\pi}{2}(n-\frac14)]^{2/3}$：$z_1=2.338$、$z_2=4.088$、$z_3=5.521$ 对应 $2.321$、$4.082$、$5.517$，偏差都在 $1\%$ 以内。
    
    **3.** 动力学相位 $\theta_\pm=-\frac1\hbar\int E_\pm\,dt$ 且 $E_+=-E_-$，故绕一周后 $\theta_++\theta_-=0$ 而 $\theta_+-\theta_-=-\frac2\hbar\int|E_+|\,dt$，只依赖周期；几何相位 $\gamma_\pm=\mp\frac12\Omega$ 给出 $\gamma_++\gamma_-=0$、$\gamma_+-\gamma_-=-\Omega$。于是几何部分只出现在总相位的差里、且与周期无关，把同一回路换不同转速重复测量即可分离两者。

## 相关页面

- [定态微扰与散射](perturbation-scattering.md)：微扰展开与变分法的另一次出现，其能级公式是本页上界的常用对照。
- [对称性与守恒律](symmetry-conservation.md)：绝热过程中哪些量子数仍是好量子数，宇称与选择定则如何限制跃迁。
- [薛定谔方程与一维定态问题](../quantum/schrodinger.md)：方势阱与方势垒的精确解，是检验 WKB 与变分结果的标尺。
- [角动量与对称性](angular-momentum.md)：角动量本征态与球谐函数，本页自旋例子的语言基础。
- [特殊函数](../../math/math-physics/special-functions.md)：Airy 函数、Legendre 多项式与 WKB 渐近展开的数学背景。
- [氢原子与角动量](../quantum/hydrogen.md)：库仑势的标度性质，标度变分与氦原子计算的出发点。
- [形式体系与态矢量](formalism.md)：本征值问题、Ehrenfest 定理与期望值的运算规则。
