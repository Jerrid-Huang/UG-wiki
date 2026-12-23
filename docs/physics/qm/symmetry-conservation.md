# 对称性与守恒律

经典力学中能量、动量与角动量（angular momentum）守恒分别对应时间、空间平移与空间转动不变性；量子力学把这一对应写成算符语言：连续对称变换的生成元与哈密顿量对易，离散变换则给出好量子数与选择定则（selection rule）。本页以形式体系的算符和谱分解（spectral decomposition）为工具，把守恒律、宇称、选择定则与简并（degeneracy）统一为对称性的后果，并在最后处理时间反演（time reversal）对能级简并的约束。中心势能级的转动简并、偶极跃迁的宇称禁戒与半整数自旋（spin）的时间反演简并，都是这条主线的特例。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 的对易关系、共同本征态与 Ehrenfest 定理；[氢原子与角动量](../quantum/hydrogen.md) 的角动量代数与球谐函数（入门图像）。

    后续：[定态微扰与散射](perturbation-scattering.md) 中的简并来源与选择定则；[近似方法：变分法、WKB 与绝热近似](approximation-methods.md) 中被绝热追踪的好量子数。

## 1. 对称变换与守恒量

“系统具有某种对称性”的精确含义是哈密顿量在该变换下不变。由此，守恒律不必逐条证明，而是对易性的推论。

!!! abstract "定义 1.1（对称变换与生成元）"
    设 $U$ 为作用在态空间上的幺正算符。若 $U^\dagger H U=H$，称 $U$ 为系统的一个**对称变换**（symmetry transformation）；两边左乘 $U$ 即得等价形式 $[H,U]=0$。对连续变换族 $U(\alpha)=e^{-\mathrm{i}\alpha G/\hbar}$（$\alpha\in\mathbb R$），称**厄米算符**（Hermitian operator）$G$ 为该变换的**生成元**（generator）。

对称性约束的是哈密顿量而不是某个态，因此它的后果对任意态都成立；下面的守恒定理把这一点写成三条可检验的陈述。

!!! abstract "定理 1.1（对称性与守恒量）"
    设 $H$ 不显含时间，**可观测量**（observable）$Q$ 厄米且不显含时间，$[H,Q]=0$，且 $H,Q$ 的谱离散。则对任意态：(1) $\mathrm{d}\langle Q\rangle/\mathrm{d}t=0$；(2) 测得 $Q$ 各本征值的概率不随时间改变；(3) $Q$ 与 $H$ 存在共同本征基，$Q$ 的本征值可用来标记能级。

??? note "证明"
    **要证**：上述 (1)(2)(3)。

    **已知**：Ehrenfest 定理 $\frac{\mathrm{d}}{\mathrm{d}t}\langle Q\rangle=\frac{1}{\mathrm{i}\hbar}\langle[Q,H]\rangle+\left\langle\frac{\partial Q}{\partial t}\right\rangle$（[形式体系与态矢量](formalism.md) 的定理 5.1）；$[H,Q]=0$ 且 $Q$ 不显含时间；由对易厄米算符可同时对角化，取共同本征基 $|n,\lambda\rangle$，其中 $H|n,\lambda\rangle=E_n|n,\lambda\rangle$、$Q|n,\lambda\rangle=\lambda|n,\lambda\rangle$。

    **第一步（期望值）**：由 Ehrenfest 定理与已知条件，右端两项都为零，故 $\mathrm{d}\langle Q\rangle/\mathrm{d}t=0$，即 (1)。

    **第二步（概率分布）**：把态按共同本征基展开，

    $$|\Psi(t)\rangle=\sum_{n,\lambda}c_{n\lambda}e^{-\mathrm{i}E_nt/\hbar}|n,\lambda\rangle ,$$

    则测得本征值 $\lambda$ 的概率为 $p(\lambda)=\sum_n|c_{n\lambda}|^2$；各相位因子的模为 $1$，故 $p(\lambda)$ 与 $t$ 无关，即 (2)。

    **第三步（共同本征基）**：$Q$ 与 $H$ 对易保证共同本征基存在（见已知）；在这组基下，同一能量可由 $\lambda$ 区分，$\lambda$ 因此是标记能级的好量子数，即 (3)。

    **结论**：若 $Q$ 与 $H$ 对易且不显含时间，则 $Q$ 守恒；连续对称性的生成元正是这样的守恒量。$\square$

若 $H$ 或 $Q$ 的谱连续，上式的求和改为积分，结论在相应的概率密度意义下仍成立。测量假设与概率诠释见[物理量的测量与算符](../quantum/measurement.md)。

## 2. 平移、转动与生成元

平移与转动都是连续变换，由无穷小形式生成；生成元分别是动量与角动量。对称性要求对每个参数值都不变，于是无穷小展开直接给出对易关系，这正是守恒律的来源。

!!! abstract "定义 2.1（平移算符与转动算符）"
    设单粒子质量为 $m$、势能为 $V(x)$，一维哈密顿量为 $H=p^2/2m+V(x)$，其中 $p=-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$ 为动量算符。平移算符由 $T(a)\psi(x)=\psi(x-a)$ 定义；把右端按 Taylor 级数展开得

    $$T(a)=\exp\left(-\frac{\mathrm{i}}{\hbar}ap\right),\qquad T^\dagger(a)=T^{-1}(a)=T(-a).$$

    在三维中心势问题中，哈密顿量为 $H=\boldsymbol p^2/2m+V(\boldsymbol r)$；记 $\boldsymbol L=\boldsymbol r\times\boldsymbol p$ 为**轨道角动量**（orbital angular momentum），其中 $\boldsymbol p=-\mathrm{i}\hbar\nabla$。绕单位轴 $\boldsymbol n$ 转 $\varphi$ 角的转动算符由 $D_{\boldsymbol n}(\varphi)\psi(\boldsymbol r)=\psi(\mathcal R^{-1}\boldsymbol r)$ 定义，$\mathcal R$ 为对应的三维转动矩阵；其生成元形式为

    $$D_{\boldsymbol n}(\varphi)=\exp\left(-\frac{\mathrm{i}}{\hbar}\varphi\,\boldsymbol n\cdot\boldsymbol L\right).$$

    $p$ 与 $\boldsymbol L$ 分别称为平移与转动的生成元。

!!! abstract "定理 2.1（连续对称性给出守恒律）"
    设 $V(x+a)=V(x)$ 对一切 $a$ 成立（一维中即 $V$ 为常数），则 $[H,p]=0$，动量守恒。若 $V(\boldsymbol r)=V(r)$ 为中心势（$r=|\boldsymbol r|$），则 $[H,L_i]=0$（$i=1,2,3$），角动量守恒；在离散谱中，同一轨道量子数 $l$、不同磁量子数 $m=-l,\dots,l$ 的 $2l+1$ 个态具有相同能量。

??? note "证明"
    **要证**：平移不变给出 $[H,p]=0$；中心势给出 $[H,L_i]=0$ 及同一 $l$ 的 $2l+1$ 重简并。

    **已知**：定义 2.1 的 $T(a)$ 与 $D_{\boldsymbol n}(\varphi)$；幺正 $U$ 满足 $U^\dagger HU=H$ 等价于 $[H,U]=0$；$T(\delta)=1-\mathrm{i}\delta p/\hbar+O(\delta^2)$；$[L_i,L_j]=\mathrm{i}\hbar\epsilon_{ijk}L_k$，$L_\pm=L_x\pm\mathrm{i}L_y$（角动量代数见[氢原子与角动量](../quantum/hydrogen.md)），$\epsilon_{ijk}$ 为 Levi-Civita 符号。

    **第一步（平移）**：由 $V(x+a)=V(x)$，算符

    $$T^\dagger H T=\frac{p^2}{2m}+V(x+a)=\frac{p^2}{2m}+V(x)=H ,$$

    故 $[H,T(a)]=0$ 对一切 $a$ 成立。

    **第二步（取无穷小与转动）**：令 $a=\delta$，用已知的展开式，

    $$[H,T(\delta)]=-\frac{\mathrm{i}\delta}{\hbar}[H,p]+O(\delta^2)=0 ,$$

    对任意小 $\delta$ 成立，故 $[H,p]=0$；由[形式体系与态矢量](formalism.md) 的定理 5.1，动量期望值守恒。对中心势，绕任意单位轴 $\boldsymbol n$ 的转动都不改变 $H$，即 $[H,D_{\boldsymbol n}(\varphi)]=0$；取无穷小 $\varphi$ 得 $[H,\boldsymbol n\cdot\boldsymbol L]=0$，令 $\boldsymbol n$ 取三个坐标轴即得 $[H,L_i]=0$。

    **第三步（简并）**：由 $[H,L_i]=0$ 得 $[H,L^2]=[H,L_z]=0$，可取共同本征态 $|nlm\rangle$（$n$ 标记能级）。于是 $[H,L_\pm]=0$ 给出 $H L_\pm|nlm\rangle=E L_\pm|nlm\rangle$；$L_\pm$ 把 $m$ 改变 $\pm1$ 而保持 $l$，从 $m=-l$ 到 $m=l$ 共 $2l+1$ 个态同能量。

    **结论**：连续对称性的生成元与 $H$ 对易并守恒；转动不变性同时把能级组织成 $2l+1$ 重多重态。$\square$

上述推导只保留小参数 $\delta$ 与 $\varphi$ 的一阶项，$O(\delta^2)$ 在 $\delta\to0$ 时消失；计算有限平移或有限转角时应使用完整指数式，不能把一阶展开当作精确式。中心势的 $2l+1$ 重简并是转动不变性的直接后果。

## 3. 宇称

空间反演是最简单的离散变换，只有两个本征值，却决定原子光谱最基本的“允许/禁戒”。它把态空间分成偶、奇两部分；中心势中不同 $l$ 的态按宇称分类，并为选择定则提供判据。

!!! abstract "定义 3.1（宇称算子与算符的宇称）"
    **宇称算子**（parity operator）由 $P\psi(\boldsymbol r)=\psi(-\boldsymbol r)$ 定义，满足 $P^2=1$、$P=P^\dagger=P^{-1}$，本征值只能为 $\pm1$。任一算符 $A$ 按 $A\mapsto P^\dagger AP$ 变换：若 $[P,A]=0$，称 $A$ 为**偶**算符；若 $\{P,A\}=0$，称 $A$ 为**奇**算符（$\{A,B\}=AB+BA$）。位置 $\boldsymbol r$ 与动量 $\boldsymbol p$ 为奇，$\boldsymbol L=\boldsymbol r\times\boldsymbol p$ 与 $\boldsymbol r\cdot\boldsymbol r$ 为偶（$\boldsymbol L$ 为赝矢量），$\boldsymbol r\cdot\boldsymbol L$ 为奇（赝标量）。

宇称只有两个本征子空间，单个对称算符并不强制简并；它真正的作用是给本征态贴标签并约束矩阵元。

!!! abstract "定理 3.1（中心势束缚定态的宇称）"
    若 $V(-\boldsymbol r)=V(\boldsymbol r)$（中心势自动满足），则 $[H,P]=0$，宇称是守恒量。中心势的束缚定态（stationary state）写作 $\psi_{nlm}=R_{nl}(r)Y_{lm}(\theta,\varphi)$，其中 $R_{nl}$ 为径向函数、$Y_{lm}$ 为**球谐函数**（spherical harmonic）；它是宇称本征态，

    $$P\psi_{nlm}=(-1)^l\psi_{nlm}.$$

??? note "证明"
    **要证**：$P\psi_{nlm}=(-1)^l\psi_{nlm}$。

    **已知**：球坐标下 $\boldsymbol r\to-\boldsymbol r$ 对应 $(r,\theta,\varphi)\to(r,\pi-\theta,\varphi+\pi)$；$Y_{lm}(-\hat{\boldsymbol r})=(-1)^lY_{lm}(\hat{\boldsymbol r})$（球谐函数的反演性质，显式形式见[氢原子与角动量](../quantum/hydrogen.md)），$\hat{\boldsymbol r}=\boldsymbol r/|\boldsymbol r|$；$R_{nl}$ 只依赖 $r$。

    **第一步（径向部分）**：因 $r$ 在反演下不变，$P$ 只作用在角度部分：$P\psi_{nlm}=R_{nl}(r)PY_{lm}$。

    **第二步（角度部分）**：由 $-\hat{\boldsymbol r}$ 对应的球坐标与已知的球谐函数性质，

    $$PY_{lm}=Y_{lm}(-\hat{\boldsymbol r})=(-1)^lY_{lm}.$$

    **第三步（守恒）**：$V$ 为偶函数即 $[H,P]=0$，由定理 1.1，宇称的概率分布不随时间改变；$(-1)^l$ 就是 $\psi_{nlm}$ 的宇称。

    **结论**：中心势束缚定态的宇称只由 $l$ 的奇偶决定。$\square$

因此 $l$ 的奇偶直接给出态在反演下的行为；宇称守恒给电偶极跃迁一个只看两端宇称的禁戒判据。

## 4. 选择定则

选择定则回答“哪些矩阵元必然为零”。它不依赖具体积分或势形，而来自对称性：把 $P$ 或 $L_z$ 插入矩阵元，让本征值从两侧给出一个代数条件。

!!! abstract "定理 4.1（宇称选择定则）"
    设 $|a\rangle,|b\rangle$ 是束缚态的宇称本征态，$P|a\rangle=\varepsilon_a|a\rangle$、$P|b\rangle=\varepsilon_b|b\rangle$，$\varepsilon_{a,b}=\pm1$；设算符 $A$ 满足 $P^\dagger A P=\sigma A$，$\sigma=\pm1$。则

    $$\langle b|A|a\rangle=0\quad\text{除非}\quad\varepsilon_a\varepsilon_b=\sigma .$$

    对电偶极算符 $\boldsymbol d=q\boldsymbol r$（$q$ 为粒子电荷，$\sigma=-1$），这就是 **Laporte 定则**：$\langle n'l'm'|\boldsymbol r|nlm\rangle$ 非零要求 $l+l'$ 为奇数。

??? note "证明"
    **要证**：非零的必要条件 $\varepsilon_a\varepsilon_b=\sigma$，以及电偶极情形的 $l+l'$ 为奇数。

    **已知**：$P^2=1$、$P=P^\dagger=P^{-1}$；$P^\dagger A P=\sigma A$；$P|a\rangle=\varepsilon_a|a\rangle$、$P|b\rangle=\varepsilon_b|b\rangle$；定理 3.1 的 $\varepsilon=(-1)^l$。

    **第一步（插入宇称）**：由 $P^2=1$，两边左乘 $P$、右乘 $P^\dagger$ 得 $A=\sigma P A P^\dagger$，于是

    $$\langle b|A|a\rangle=\sigma\langle b|P A P^\dagger|a\rangle=\sigma\varepsilon_a\varepsilon_b\langle b|A|a\rangle .$$

    **第二步（非零条件）**：若 $\sigma\varepsilon_a\varepsilon_b\ne1$，则 $(1-\sigma\varepsilon_a\varepsilon_b)\langle b|A|a\rangle=0$ 迫使矩阵元为零，故非零要求 $\varepsilon_a\varepsilon_b=\sigma$。

    **第三步（电偶极）**：$\boldsymbol r$ 为奇算符，$\sigma=-1$，两端宇称乘积必须为 $-1$，即 $(-1)^{l+l'}=-1$，故 $l+l'$ 为奇数。

    **结论**：宇称把矩阵元分成必为零与可能非零两类，这是原子光谱选择定则最粗的一层。$\square$

宇称只约束 $l+l'$ 的奇偶；$\Delta l$ 与 $\Delta m$ 的进一步限制来自转动对称性。

!!! abstract "定理 4.2（转动对称性给出的选择定则）"
    设 $|nlm\rangle$ 为束缚态的 $L^2,L_z$ 的归一化共同本征态，记 $\Delta m=m'-m$、$\Delta l=l'-l$。(1) 若 $f$ 是**转动标量算符**（scalar operator），即 $[f,L_i]=0$，则 $\langle n'l'm'|f|nlm\rangle\ne0$ 只在 $\Delta m=0$ 且 $\Delta l=0$ 时可能。(2) 若 $V_i$ 是**矢量算符**（vector operator），即 $[V_i,L_j]=\mathrm{i}\hbar\epsilon_{ijk}V_k$，则 $\langle n'l'm'|V_i|nlm\rangle\ne0$ 只在 $\Delta m=0,\pm1$ 时可能。

??? note "证明"
    **要证**：(1) 的 $\Delta m=0,\Delta l=0$；(2) 的 $\Delta m=0,\pm1$。

    **已知**：$[L_z,f]=0$、$[L^2,f]=0$；由矢量算符定义得 $[L_z,V_z]=0$，$[L_z,V_\pm]=\pm\hbar V_\pm$，其中 $V_\pm=V_x\pm\mathrm{i}V_y$；$L_z|nlm\rangle=m\hbar|nlm\rangle$、$L^2|nlm\rangle=l(l+1)\hbar^2|nlm\rangle$。

    **第一步（标量算符的 $\Delta m$ 与 $\Delta l$）**：把 $[L_z,f]=0$ 夹在 $\langle n'l'm'|$ 与 $|nlm\rangle$ 之间，左端 $L_z$ 取 $m'\hbar$、右端取 $m\hbar$，得 $(m'-m)\hbar\langle n'l'm'|f|nlm\rangle=0$，故 $\Delta m=0$。对 $[L^2,f]=0$ 同样夹入，得 $[l'(l'+1)-l(l+1)]\hbar^2\langle n'l'm'|f|nlm\rangle=0$，由 $l,l'\ge0$ 得 $l'=l$，即 $\Delta l=0$。

    **第二步（矢量算符的 $\Delta m$）**：对 $V_z$ 用 $[L_z,V_z]=0$ 得 $\Delta m=0$；对 $V_\pm$，把 $[L_z,V_\pm]=\pm\hbar V_\pm$ 夹入，得 $(m'-m)\hbar\langle V_\pm\rangle=\pm\hbar\langle V_\pm\rangle$，即 $(m'-m\mp1)\langle V_\pm\rangle=0$，故 $\Delta m=\pm1$。$V_x,V_y$ 是 $V_\pm$ 的线性组合，因此矢量算符允许 $\Delta m=0,\pm1$。

    **结论**：转动标量算符的非零矩阵元满足 $\Delta m=0,\Delta l=0$，矢量算符的非零矩阵元满足 $\Delta m=0,\pm1$。$\square$

矢量算符的矩阵元还受 $|\Delta l|\le1$ 的限制，这是角动量耦合的三角条件，系统推导见[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)。电偶极算符 $\boldsymbol r$ 是矢量且为奇宇称；与定理 4.1 合用，单光子电偶极跃迁要求 $\Delta l=\pm1$、$\Delta m=0,\pm1$，且两端宇称相反。这些是必要条件而非充分条件，具体强度还取决于径向积分。

## 5. 简并与对称破缺

对称性是简并的主要来源，但并非任何对称性都给简并：若只有一个与 $H$ 对易的对称算符，本征态可以同时是它的本征态，简并便不出现。真正保证简并的是两个都与 $H$ 对易、彼此却不对易的算符。

!!! abstract "定理 5.1（非对易对称性带来简并）"
    设 $H$ 的谱离散，厄米算符 $Q,\tilde Q$ 都与 $H$ 对易而 $[Q,\tilde Q]\ne0$，且 $H,Q$ 有共同本征基。则 $H$ 至少有一个本征值存在二重以上的简并。

??? note "证明"
    **要证**：存在 $H$ 的本征态 $|\psi_k\rangle$，使 $\tilde Q|\psi_k\rangle$ 与 $|\psi_k\rangle$ 线性无关且能量相同。

    **已知**：$[H,Q]=[H,\tilde Q]=0$，$[Q,\tilde Q]\ne0$；$\{|\psi_k\rangle\}$ 是 $H,Q$ 的共同本征基，$H|\psi_k\rangle=E_k|\psi_k\rangle$、$Q|\psi_k\rangle=\lambda_k|\psi_k\rangle$；若一组基同时对角化 $Q,\tilde Q$，则 $[Q,\tilde Q]=0$。

    **第一步（同能量）**：$H\tilde Q|\psi_k\rangle=\tilde QH|\psi_k\rangle=E_k\tilde Q|\psi_k\rangle$，故 $\tilde Q|\psi_k\rangle$ 仍是能量 $E_k$ 的态（可能为零）。

    **第二步（反证不能全成比例）**：若对每个 $k$ 都有 $\tilde Q|\psi_k\rangle=c_k|\psi_k\rangle$，则同一组基同时对角化 $Q$ 与 $\tilde Q$，由已知得 $[Q,\tilde Q]=0$，与 $[Q,\tilde Q]\ne0$ 矛盾。

    **第三步（得到简并）**：故存在某个 $k$，$\tilde Q|\psi_k\rangle$ 与 $|\psi_k\rangle$ 不成比例；两者同属能量 $E_k$，该能级至少二重简并。

    **结论**：两个与 $H$ 对易但彼此不对易的算符必然迫使某个能级简并。$\square$

中心势中 $[H,L_x]=[H,L_y]=0$ 而 $[L_x,L_y]=\mathrm{i}\hbar L_z\ne0$，转动不变性因此必然给出简并，简并度正是定理 2.1 的 $2l+1$。简并度超出对称性所能解释的部分称为**偶然简并**（accidental degeneracy）。

忽略自旋时，氢原子的 $n^2=\sum_{l=0}^{n-1}(2l+1)$ 重简并中，转动对称性只解释每个 $l$ 子空间内的 $2l+1$ 重简并；不同 $l$ 之间的简并（如 $2s$ 与 $2p$）来自 $1/r$ 势特有的 Runge–Lenz 动力学对称性（对应四维转动群 $SO(4)$），使能级只依赖 $n$。

**对称破缺**（symmetry breaking）则反过来解除简并：沿 $z$ 加均匀磁场后 $[H,L_z]=0$ 而 $[H,L_x]\ne0$，$m$ 仍是好量子数，$2l+1$ 重简并被解除；$n^2$ 重偶然简并失去对称性依据，一阶微扰（perturbation）下，忽略自旋时只剩 $m=0$ 的部分同能（如 $2s$ 与 $2p$ 的 $m=0$ 态）。

立方晶场把转动对称性降到立方群，$l$ 简并只在不可约表示内保留；若势破坏宇称 $V(-\boldsymbol r)\ne V(\boldsymbol r)$，本征态不再有确定宇称，Laporte 定则随之失效。

## 6. 时间反演与 Kramers 简并

时间反演让所有运动量倒转：位置不变、动量变号、自旋变号。它不是幺正算符而是**反幺正**（antiunitary）算符，这一细节带来一个纯量子后果：半整数自旋系统在时间反演不变时能级必二重简并。

!!! abstract "定义 6.1（时间反演算符）"
    对无自旋粒子，时间反演算符 $\Theta$ 由复共轭给出：$\Theta\psi(\boldsymbol r)=\psi^*(\boldsymbol r)$，从而 $\Theta\boldsymbol r\Theta^{-1}=\boldsymbol r$、$\Theta\boldsymbol p\Theta^{-1}=-\boldsymbol p$。$\Theta$ 是**反幺正**的：

    $$\Theta(a|\alpha\rangle+b|\beta\rangle)=a^*\Theta|\alpha\rangle+b^*\Theta|\beta\rangle,\qquad \langle\Theta\alpha|\Theta\beta\rangle=\langle\alpha|\beta\rangle^*.$$

    对自旋 $1/2$ 的自旋算符 $\boldsymbol S$，在 $S_z$ 本征基（$|+\rangle,|-\rangle$ 的本征值分别为 $\pm\hbar/2$）下取 $\Theta|+\rangle=|-\rangle$、$\Theta|-\rangle=-|+\rangle$，则 $\Theta\boldsymbol S\Theta^{-1}=-\boldsymbol S$ 且 $\Theta^2=-1$。若 $\Theta H\Theta^{-1}=H$，称系统**时间反演不变**；无外磁场时成立，外磁场固定时被破坏。

反幺正性来自时间反演把 $t\mapsto-t$、从而把概率幅取复共轭；$\Theta$ 没有厄米生成元，因此不能像平移或转动那样写成一参数的指数。自旋 $1/2$ 的矩阵表示见[自旋与泡利矩阵](../quantum/spin.md)。

!!! abstract "定理 6.1（Kramers 简并）"
    设系统时间反演不变，即 $\Theta H\Theta^{-1}=H$，且 $\Theta^2=-1$（总自旋为半整数，例如奇数个电子）。则每个离散能级至少二重简并。

??? note "证明"
    **要证**：若 $H|\psi\rangle=E|\psi\rangle$（$E$ 为离散谱能量），则 $\Theta|\psi\rangle$ 与 $|\psi\rangle$ 线性无关且同能量。

    **已知**：$\Theta H\Theta^{-1}=H$，故 $\Theta H=H\Theta$；$\Theta$ 反幺正，$\Theta(c|\psi\rangle)=c^*\Theta|\psi\rangle$；$\Theta^2=-1$；能量 $E$ 为实数。

    **第一步（同能量）**：$H\big(\Theta|\psi\rangle\big)=\Theta H|\psi\rangle=\Theta\big(E|\psi\rangle\big)=E^*\Theta|\psi\rangle=E\Theta|\psi\rangle$，故 $\Theta|\psi\rangle$ 也是能量 $E$ 的本征态。

    **第二步（线性无关）**：若 $\Theta|\psi\rangle=c|\psi\rangle$，则 $\Theta^2|\psi\rangle=\Theta(c|\psi\rangle)=c^*\Theta|\psi\rangle=|c|^2|\psi\rangle$，而 $\Theta^2|\psi\rangle=-|\psi\rangle$，故 $|c|^2=-1$，无解；且 $\Theta|\psi\rangle\ne0$。

    **第三步（二重简并）**：$\Theta|\psi\rangle$ 与 $|\psi\rangle$ 同能量且线性无关，$E$ 至少二重简并。

    **结论**：只要 $\Theta^2=-1$，简并与哈密顿量细节无关，由反幺正性本身保证。$\square$

Kramers 简并对每个离散能级都成立，与具体哈密顿量无关；$\Theta^2=+1$（偶数个电子）时不保证简并。外磁场固定时，时间反演还会把外场反号，系统不再时间反演不变，Zeeman 分裂解除简并。

## 例题

!!! example "例 1（氢原子电偶极跃迁的宇称选择与矩阵元）"
    氢原子束缚定态记为 $|nlm\rangle$。判断 $2p\to1s$、$2s\to1s$、$3d\to1s$ 的单光子电偶极跃迁是否被宇称禁戒，并计算 $\langle 210|z|100\rangle$。

??? note "解答"
    宇称 $\varepsilon=(-1)^l$：$1s$ 为 $+$，$2p$ 为 $-$，$2s,3d$ 为 $+$。由定理 4.1，电偶极矩阵元非零要求两端宇称相反，故 $2p\to1s$ 不被宇称禁戒，$2s\to1s$ 与 $3d\to1s$ 被宇称禁戒。

    对 $2p\to1s$ 的 $m=0$ 分量（$a_0$ 为玻尔半径），取 $z$ 轴为量子化轴，$z=r\cos\theta$。用

    $$R_{10}=2a_0^{-3/2}e^{-r/a_0},\quad R_{21}=\frac{1}{2\sqrt6}a_0^{-3/2}\frac{r}{a_0}e^{-r/(2a_0)},\quad Y_{00}=\frac{1}{\sqrt{4\pi}},\quad Y_{10}=\sqrt{\frac{3}{4\pi}}\cos\theta ,$$

    径向与角度积分分离：

    $$\langle 210|z|100\rangle=\frac{1}{\sqrt6\,a_0^4}\left(\int_0^\infty r^4e^{-3r/(2a_0)}\,\mathrm{d}r\right)\frac{1}{\sqrt3}=\frac{128\sqrt2}{243}a_0\approx0.745\,a_0 ,$$

    其中用了 $\int_0^\infty r^4e^{-3r/(2a_0)}\mathrm{d}r=4!\,(2a_0/3)^5$。取 $R_{21}>0$ 与 $Y_{10}$ 的标准相位时结果为正，整体相位约定不影响矩阵元的模。

    矩阵元非零说明 $2p\to1s$ 有偶极强度，对应莱曼 $\alpha$ 线；$2s\to1s$ 的矩阵元严格为零，故 $2s$ 是亚稳态。

## 习题

1. 设一维势满足 $V(x)=V(-x)$，某离散能量本征值非简并，对应本征态 $|\psi\rangle$。证明 $|\psi\rangle$ 有确定宇称；再举一个能量二重简并、其中存在无确定宇称本征态的一维例子。
2. 三个自旋 $1/2$ 粒子组成时间反演不变的系统，求 $\Theta^2$ 并判断 Kramers 简并是否适用；若换成两个自旋 $1/2$，结论有何变化？

??? note "习题答案"
    **1.** 由 $[H,P]=0$，$P|\psi\rangle$ 与 $|\psi\rangle$ 同能量；非简并迫使 $P|\psi\rangle=c|\psi\rangle$，而 $P^2=1$ 给 $c=\pm1$。简并例：一维自由粒子 $H=p^2/2m$ 在能量 $E=p^2/2m>0$ 有 $\pm p$ 两态 $e^{\pm\mathrm{i}px/\hbar}$，它们不是宇称本征态，$P$ 把两者互换。

    **2.** 每个自旋 $1/2$ 因子的 $\Theta_i^2=-1$，不同粒子的因子对易，故 $\Theta^2=(-1)^3=-1$，满足 Kramers 简并的前提，每个离散能级至少二重简并。两个自旋 $1/2$ 时 $\Theta^2=+1$，不满足前提，能级可以不必简并（如单重态与三重态可有能隙）。

## 相关页面

- 下一个主题：[角动量与对称性](angular-momentum.md)——本页的对称性语言在角动量代数、球谐函数与耦合三页中展开。
- 后续：[定态微扰与散射](perturbation-scattering.md)——简并子空间、微扰选择定则与散射分波。
- 入门图像：[氢原子与角动量](../quantum/hydrogen.md)——库仑势的 $n^2$ 重简并与球谐函数的宇称。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
