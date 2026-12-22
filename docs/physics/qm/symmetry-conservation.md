# 对称性与守恒律

量子力学把对称性定义为哈密顿量 $H$ 在变换下的不变性：连续对称变换的生成元与 $H$ 对易，因而是守恒量；离散变换则给出好量子数与选择定则。本页从这条语言出发，依次处理平移、转动、宇称与时间反演，并说明简并的来源、偶然简并与对称破缺。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 的对易关系、共同本征态与 Ehrenfest 定理；[角动量与对称性](angular-momentum.md) 的角动量代数与球谐函数（可与本页并行阅读）。

    后续：[定态微扰与散射](perturbation-scattering.md) 中的简并来源与选择定则；[近似方法：变分法、WKB 与绝热近似](approximation-methods.md) 中被绝热追踪的好量子数。

## 1. 对称变换与守恒量

“系统具有某种对称性”的精确含义是哈密顿量在该变换下不变。由此，守恒律不再需要逐条证明，而是对易性的推论。

!!! abstract "定义 1.1（对称变换与生成元）"
    设 $U$ 为作用在态空间上的幺正算符。若 $U^\dagger H U=H$，称 $U$ 为系统的一个**对称变换**（symmetry transformation）；两边左乘 $U$ 即得等价形式 $[H,U]=0$。对连续变换族 $U(\alpha)=e^{-\mathrm{i}\alpha G/\hbar}$（$\alpha\in\mathbb R$），称厄米算符 $G$ 为该变换的**生成元**（generator）。

对称性约束的是哈密顿量而不是某个态，因此它的后果对任意态都成立；下面的守恒定理把这一点写成三条可检验的陈述。

!!! abstract "定理 1.1（对称性与守恒量）"
    设可观测量 $Q$ 厄米、不显含时间且 $[H,Q]=0$，其谱为离散。则对任意态：(1) $\mathrm{d}\langle Q\rangle/\mathrm{d}t=0$；(2) 测得 $Q$ 各本征值的概率不随时间改变；(3) $Q$ 与 $H$ 存在共同本征基，$Q$ 的本征值可用来标记能级。

??? note "证明"
    **要证**：上述 (1)(2)(3)。

    **已知**：Ehrenfest 定理 $\frac{\mathrm{d}}{\mathrm{d}t}\langle Q\rangle=\frac{1}{\mathrm{i}\hbar}\langle[Q,H]\rangle+\left\langle\frac{\partial Q}{\partial t}\right\rangle$（[形式体系与态矢量](formalism.md) 的定理 5.1）；$[H,Q]=0$ 且 $Q$ 不显含时间；由对易厄米算符的共同本征基定理，可取 $H,Q$ 的共同本征基 $|n,q\rangle$，且 $H|n,q\rangle=E_n|n,q\rangle$、$Q|n,q\rangle=q|n,q\rangle$。

    **第一步（期望值）**：由 Ehrenfest 定理与已知条件，右端两项都为零，故 $\mathrm{d}\langle Q\rangle/\mathrm{d}t=0$，即 (1)。

    **第二步（概率分布）**：把态按共同本征基展开，
    $$|\Psi(t)\rangle=\sum_{n,q}c_{nq}e^{-\mathrm{i}E_nt/\hbar}|n,q\rangle ,$$
    则测得本征值 $q$ 的概率为 $P(q)=\sum_n|c_{nq}|^2$，各相位因子的模为 $1$，$P(q)$ 与 $t$ 无关，即 (2)。

    **第三步（共同本征基）**：$Q$ 与 $H$ 对易保证共同本征基存在（见已知），在这组基下能量相同的态可由 $q$ 区分；$q$ 因此是标记能级的好量子数，即 (3)。

    **结论**：若 $Q$ 与 $H$ 对易且不显含时间，则 $Q$ 守恒，守恒律等价于对称性。$\square$

谱连续时，(2) 中的求和改为对概率密度的积分，结论不变；第 (3) 条只用到对易厄米算符的共同本征基，不依赖具体动力学。测量假设与概率诠释见[物理量的测量与算符](../quantum/measurement.md)。

## 2. 平移、转动与生成元

平移与转动都是连续变换，由无穷小形式生成；生成元分别是动量与角动量。对称性要求对每个参数值都不变，于是无穷小展开直接给出对易关系，这正是守恒律的来源。

!!! abstract "定义 2.1（平移算子与转动算子）"
    设单粒子质量为 $m$、势能为 $V(x)$，哈密顿量为 $H=p^2/2m+V(x)$，其中 $p=-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$ 为动量算符。一维平移算子由 $T(a)\psi(x)=\psi(x-a)$ 定义；把右端按 Taylor 级数展开得

    $$T(a)=\exp\left(-\frac{\mathrm{i}}{\hbar}ap\right),\qquad T^\dagger(a)=T^{-1}(a)=T(-a).$$

    绕单位轴 $\boldsymbol n$ 转 $\varphi$ 角的转动算子为 $R_{\boldsymbol n}(\varphi)=\exp(-\mathrm{i}\varphi\,\boldsymbol n\cdot\boldsymbol L/\hbar)$，作用为 $R_{\boldsymbol n}(\varphi)\psi(\boldsymbol r)=\psi(\mathcal R^{-1}\boldsymbol r)$，$\boldsymbol r$ 为位置矢量，$\mathcal R$ 为对应的三维转动矩阵，$\boldsymbol L$ 为轨道角动量。$p$ 与 $\boldsymbol L$ 分别称为平移与转动的生成元。

连续参数下只需检查一阶项，因为 $\alpha$ 的任意性把一阶对易关系提升为整个变换族的对称性。

!!! abstract "定理 2.1（连续对称性给出守恒律）"
    设 $V(x+a)=V(x)$ 对一切 $a$ 成立（一维中即 $V$ 为常数），则 $[H,p]=0$，动量守恒。若 $V(\boldsymbol r)=V(r)$ 为中心势，则 $[H,L_i]=0$（$i=1,2,3$），角动量守恒；同一轨道量子数 $l$ 的 $2l+1$ 个磁子态具有相同能量。

??? note "证明"
    **要证**：平移不变给出 $[H,p]=0$；中心势给出 $[H,L_i]=0$ 及同一 $l$ 的 $2l+1$ 重简并。

    **已知**：定义 2.1 的 $T(a)$ 与 $R_{\boldsymbol n}(\varphi)$；幺正 $U$ 满足 $U^\dagger HU=H$ 等价于 $[H,U]=0$；$T(\delta)=1-\mathrm{i}\delta p/\hbar+O(\delta^2)$；$[L_i,L_j]=\mathrm{i}\hbar\epsilon_{ijk}L_k$（$\epsilon_{ijk}$ 为 Levi-Civita 符号），$L_\pm=L_x\pm\mathrm{i}L_y$（[角动量与对称性](angular-momentum.md) 的角动量代数）；定理 1.1。

    **第一步（平移）**：由 $V(x+a)=V(x)$，算子
    $$T^\dagger H T=\frac{p^2}{2m}+V(x+a)=\frac{p^2}{2m}+V(x)=H ,$$
    故 $[H,T(a)]=0$ 对一切 $a$ 成立。

    **第二步（取无穷小与转动）**：令 $a=\delta$，用已知的展开式，
    $$[H,T(\delta)]=-\frac{\mathrm{i}\delta}{\hbar}[H,p]+O(\delta^2)=0 ,$$
    对任意小 $\delta$ 成立，故 $[H,p]=0$；由定理 1.1，动量期望值守恒。对中心势，绕任意单位轴 $\boldsymbol n$ 的转动都不改变 $H$，即 $[H,R_{\boldsymbol n}(\varphi)]=0$；取无穷小 $\varphi$ 得 $[H,\boldsymbol n\cdot\boldsymbol L]=0$，令 $\boldsymbol n$ 取三个坐标轴即得 $[H,L_i]=0$。

    **第三步（简并）**：由 $[H,L_i]=0$ 得 $[H,L^2]=[H,L_z]=0$，可取共同本征态 $|nlm\rangle$（$m$ 为磁量子数）。于是 $[H,L_\pm]=0$ 给出 $H L_\pm|nlm\rangle=E L_\pm|nlm\rangle$；$L_\pm$ 把 $m$ 改变 $\pm1$ 而保持 $l$，从 $m=-l$ 到 $m=l$ 共 $2l+1$ 个态同能量。

    **结论**：连续对称性的生成元与 $H$ 对易并守恒；转动不变性同时把能级组织成 $2l+1$ 重多重态。$\square$

上述推导只保留小参数 $\delta$ 的一阶项，$O(\delta^2)$ 在 $\delta\to0$ 时消失；计算有限平移或有限转角时应使用完整指数式，不能把一阶展开当作精确式。中心势的 $2l+1$ 重简并是转动不变性的直接后果；并非每个对称性都产生简并，第 5 节将说明何时必然简并。

## 3. 宇称

空间反演是最简单的离散变换，只有两个本征值，却决定原子光谱最基本的“允许/禁戒”。它把态空间分成偶、奇两部分，并为中心势本征态提供 $l$ 的奇偶分类。

!!! abstract "定义 3.1（宇称算子与奇偶算符）"
    宇称算子由 $P\psi(\boldsymbol r)=\psi(-\boldsymbol r)$ 定义，满足 $P^2=1$、$P=P^\dagger=P^{-1}$，本征值只能为 $\pm1$。算符按 $Q\mapsto P^\dagger QP$ 变换：若 $[P,Q]=0$ 称 $Q$ 为**偶**算符，若 $\{P,Q\}=0$ 称 $Q$ 为**奇**算符（$\{P,Q\}=PQ+QP$）。位置 $\boldsymbol r$、动量 $\boldsymbol p$ 为奇；$\boldsymbol L=\boldsymbol r\times\boldsymbol p$ 与自旋 $\boldsymbol S$ 为偶（赝矢量）；$\boldsymbol r\cdot\boldsymbol r$ 为偶（真标量），$\boldsymbol r\cdot\boldsymbol L$ 为奇（赝标量）。

宇称只有两个本征子空间，单个对称算符并不强制简并；它真正的作用是给本征态贴标签并约束矩阵元。

!!! abstract "定理 3.1（中心势定态的宇称）"
    若 $V(-\boldsymbol r)=V(\boldsymbol r)$（中心势自动满足），则 $[H,P]=0$，宇称是守恒量；中心势的定态 $\psi_{nlm}=R_{nl}(r)Y_{lm}(\theta,\varphi)$（$n$ 标记能级）是宇称本征态，
    $$P\psi_{nlm}=(-1)^l\psi_{nlm}.$$

??? note "证明"
    **要证**：$P\psi_{nlm}=(-1)^l\psi_{nlm}$。

    **已知**：球坐标下 $\boldsymbol r\to-\boldsymbol r$ 对应 $(r,\theta,\varphi)\to(r,\pi-\theta,\varphi+\pi)$；$Y_{lm}(-\hat{\boldsymbol r})=(-1)^lY_{lm}(\hat{\boldsymbol r})$（取自球谐函数的定义，$\hat{\boldsymbol r}=\boldsymbol r/|\boldsymbol r|$）；$R_{nl}$ 只依赖 $r$。

    **第一步（径向部分）**：因 $r$ 在反演下不变，$P$ 只作用在角度部分：$P\psi_{nlm}=R_{nl}(r)PY_{lm}$。

    **第二步（角度部分）**：由 $-\hat{\boldsymbol r}$ 对应的球坐标与 $Y_{lm}$ 的 $l$ 次齐次性，
    $$PY_{lm}=Y_{lm}(-\hat{\boldsymbol r})=(-1)^lY_{lm}.$$

    **第三步（守恒）**：$V$ 偶即 $[H,P]=0$，由定理 1.1，宇称的概率分布不随时间改变；$(-1)^l$ 就是 $\psi_{nlm}$ 的宇称。

    **结论**：中心势定态的宇称只由 $l$ 的奇偶决定。$\square$

因此 $l$ 的奇偶直接给出态在反演下的行为；宇称守恒使偶极算符的选择定则只取决于两端宇称是否相反。

## 4. 选择定则

选择定则回答“哪些矩阵元必然为零”。它不依赖具体积分或势形，而来自对称性：把 $P$ 或 $L_z$ 插入矩阵元，让本征值从两侧给出一个代数条件。

!!! abstract "定理 4.1（宇称选择定则）"
    设 $|a\rangle,|b\rangle$ 是宇称本征态，$P|a\rangle=\varepsilon_a|a\rangle$、$P|b\rangle=\varepsilon_b|b\rangle$，$\varepsilon_{a,b}=\pm1$；设算符 $Q$ 满足 $P^\dagger QP=\sigma Q$，$\sigma=\pm1$。则
    $$\langle b|Q|a\rangle=0\quad\text{除非}\quad\varepsilon_a\varepsilon_b=\sigma .$$
    对电偶极算符 $\boldsymbol d=q\boldsymbol r$（$q$ 为电荷，$\sigma=-1$），这就是 **Laporte 定则**：$\langle n'l'm'|\boldsymbol r|nlm\rangle$ 非零要求 $l+l'$ 为奇数。

??? note "证明"
    **要证**：非零的必要条件 $\varepsilon_a\varepsilon_b=\sigma$，以及电偶极情形的 $l+l'$ 为奇数。

    **已知**：$P^2=1$、$P=P^\dagger=P^{-1}$；$P^\dagger QP=\sigma Q$；$P|a\rangle=\varepsilon_a|a\rangle$、$P|b\rangle=\varepsilon_b|b\rangle$；定理 3.1 的 $\varepsilon=(-1)^l$。

    **第一步（插入宇称）**：由 $P^2=1$，左乘 $P$、右乘 $P^\dagger$ 得 $Q=\sigma PQP^\dagger$，于是
    $$\langle b|Q|a\rangle=\sigma\langle b|PQP^\dagger|a\rangle=\sigma\varepsilon_a\varepsilon_b\langle b|Q|a\rangle .$$

    **第二步（非零条件）**：若 $\sigma\varepsilon_a\varepsilon_b\ne1$，则 $(1-\sigma\varepsilon_a\varepsilon_b)\langle b|Q|a\rangle=0$ 迫使矩阵元为零，故非零要求 $\varepsilon_a\varepsilon_b=\sigma$。

    **第三步（电偶极）**：$\boldsymbol r$ 为奇算符，$\sigma=-1$，两端宇称乘积必须为 $-1$，即 $(-1)^{l+l'}=-1$，故 $l+l'$ 为奇数。

    **结论**：宇称把矩阵元分成必为零与可能非零两类，这是原子光谱选择定则最粗的一层。$\square$

宇称只约束 $l+l'$ 的奇偶；“$\Delta l$ 只能取 $\pm1$、$\Delta m$ 只能取 $0,\pm1$”来自转动对称性。

!!! abstract "定理 4.2（转动选择定则）"
    设 $|nlm\rangle$ 是 $L^2,L_z$ 的本征态，记 $\Delta m=m'-m$、$\Delta l=l'-l$。(1) 对转动标量算符 $f$（$[f,L_i]=0$），$\langle n'l'm'|f|nlm\rangle=0$ 除非 $\Delta m=0$ 且 $\Delta l=0$。(2) 对矢量算符 $V_i$（即秩 1 球张量，$[V_i,L_j]=\mathrm{i}\hbar\epsilon_{ijk}V_k$），矩阵元非零要求 $\Delta m=0,\pm1$ 且 $\Delta l=0,\pm1$。(3) 与定理 4.1 合用，电偶极跃迁只能 $\Delta l=\pm1$、$\Delta m=0,\pm1$。

??? note "推导"
    **要证**：(1) 中 $\Delta m=0,\Delta l=0$；(2) 中 $\Delta m=0,\pm1,\Delta l=0,\pm1$；(3) 的组合结论。

    **已知**：$[L_z,f]=0$、$[L^2,f]=0$；$[L_z,V_z]=0$、$[L_z,V_\pm]=\pm\hbar V_\pm$，$V_\pm=V_x\pm\mathrm{i}V_y$；$L_z|nlm\rangle=m\hbar|nlm\rangle$、$L^2|nlm\rangle=l(l+1)\hbar^2|nlm\rangle$；秩 1 球张量的矩阵元只有当 $|l'-l|\le1$ 才可能非零（角动量耦合的三角条件，见[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)）；定理 4.1。

    **第一步（标量算符）**：把 $[L_z,f]=0$ 夹在 $\langle n'l'm'|$ 与 $|nlm\rangle$ 之间，左端 $L_z$ 取 $m'\hbar$、右端取 $m\hbar$，得 $(m'-m)\hbar\langle f\rangle=0$，故 $\Delta m=0$。对 $[L^2,f]=0$ 同样夹入，得 $[l'(l'+1)-l(l+1)]\hbar^2\langle f\rangle=0$，故 $l'=l$，即 $\Delta l=0$。

    **第二步（矢量的 $\Delta m$）**：对 $V_z$ 重复第一步得 $\Delta m=0$；对 $V_\pm$，夹入 $[L_z,V_\pm]=\pm\hbar V_\pm$ 得 $(m'-m)\hbar\langle V_\pm\rangle=\pm\hbar\langle V_\pm\rangle$，即 $(m'-m\mp1)\langle V_\pm\rangle=0$，故 $\Delta m=\pm1$。$V_x,V_y$ 是 $V_\pm$ 的组合，因此矢量算符允许 $\Delta m=0,\pm1$。

    **第三步（$\Delta l$ 与电偶极）**：矢量算符是秩 1 球张量，其矩阵元只有当 $|l'-l|\le1$ 才可能非零，故 $\Delta l=0,\pm1$；电偶极 $\boldsymbol r$ 是奇算符，由定理 4.1 要求 $l+l'$ 为奇，排除 $\Delta l=0$，只剩 $\Delta l=\pm1$。

    **结论**：转动对称性限制 $\Delta l,\Delta m$，宇称削去 $\Delta l=0$，两者合起来给出原子光谱的偶极选择定则。$\square$

于是单光子电偶极跃迁只连接 $\Delta l=\pm1$、$\Delta m=0,\pm1$ 且宇称相反的能级；这些是必要条件而非充分条件，具体强度仍取决于径向积分。

## 5. 简并与对称破缺

对称性是简并的主要来源，但并非任何对称性都给简并：若只有一个与 $H$ 对易的对称算符，本征态可以同时是它的本征态，简并便不出现。真正保证简并的是两个都与 $H$ 对易、彼此却不对易的算符。

!!! abstract "定理 5.1（非对易对称性带来简并）"
    设厄米算符 $Q,\tilde Q$ 都与 $H$ 对易，但 $[Q,\tilde Q]\ne0$，且 $H,Q$ 有共同本征基。则 $H$ 至少有一个本征值存在二重以上的简并。

??? note "证明"
    **要证**：存在 $H$ 的本征态 $|\psi_k\rangle$，使 $\tilde Q|\psi_k\rangle$ 与 $|\psi_k\rangle$ 线性无关且能量相同。

    **已知**：$[H,Q]=[H,\tilde Q]=0$，$[Q,\tilde Q]\ne0$；$\{|\psi_k\rangle\}$ 是 $H,Q$ 的共同本征基，$H|\psi_k\rangle=E_k|\psi_k\rangle$、$Q|\psi_k\rangle=q_k|\psi_k\rangle$；若一组基同时对角化 $Q,\tilde Q$，则 $[Q,\tilde Q]=0$。

    **第一步（同能量）**：$H\tilde Q|\psi_k\rangle=\tilde QH|\psi_k\rangle=E_k\tilde Q|\psi_k\rangle$，故 $\tilde Q|\psi_k\rangle$ 仍是能量 $E_k$ 的态（可能为零）。

    **第二步（反证不能全成比例）**：若对每个 $k$ 都有 $\tilde Q|\psi_k\rangle=c_k|\psi_k\rangle$，则同一组基同时对角化 $Q$ 与 $\tilde Q$，由已知得 $[Q,\tilde Q]=0$，与 $[Q,\tilde Q]\ne0$ 矛盾。

    **第三步（得到简并）**：故存在某个 $k$，$\tilde Q|\psi_k\rangle$ 与 $|\psi_k\rangle$ 不成比例；两者同属能量 $E_k$，该能级至少二重简并。

    **结论**：两个与 $H$ 对易但彼此不对易的算符必然迫使某个能级简并。$\square$

中心势中 $[H,L_x]=[H,L_y]=0$ 而 $[L_x,L_y]=\mathrm{i}\hbar L_z\ne0$，转动不变性因此必然给出简并，简并度正是定理 2.1 的 $2l+1$；一维谐振子只有宇称这一个对称算符，不产生简并。简并度超出对称性所能解释的部分称为**偶然简并**。氢原子的 $n^2=\sum_{l=0}^{n-1}(2l+1)$ 重简并中，转动对称性只解释每个 $l$ 子空间内的 $2l+1$ 重简并；不同 $l$ 之间的简并（如 $2s$ 与 $2p$）来自 $1/r$ 势特有的 Runge–Lenz 动力学对称性（对应四维转动群 $SO(4)$），使能级只依赖 $n$。对称破缺反向工作：对轨道运动，沿 $z$ 加均匀磁场后 $[H,L_z]=0$ 而 $[H,L_x]\ne0$，$m$ 仍是好量子数，不同 $m$ 的能级分裂，$2l+1$ 重简并被解除；$n^2$ 重偶然简并失去对称性依据，一阶微扰（忽略自旋）下只剩 $m=0$ 的部分同能（如 $2s$ 与 $2p$ 的 $m=0$ 态）；立方晶场把转动对称性降到立方群，$l$ 简并只在不可约表示内保留；若势破坏宇称 $V(-\boldsymbol r)\ne V(\boldsymbol r)$，本征态不再有确定宇称，Laporte 定则随之失效。

## 6. 时间反演与 Kramers 简并

时间反演让所有运动量倒转：位置不变、动量变号、自旋变号。它不是幺正算符而是反幺正算符，这一细节带来一个纯量子后果：半整数自旋系统的能级必二重简并。

!!! abstract "定义 6.1（时间反演算子）"
    对无自旋粒子，时间反演算符由复共轭给出：$\theta\psi(\boldsymbol r)=\psi^*(\boldsymbol r)$，从而 $\theta\boldsymbol r\theta^{-1}=\boldsymbol r$、$\theta\boldsymbol p\theta^{-1}=-\boldsymbol p$。$\theta$ 是**反幺正**的：
    $$\theta(a|\alpha\rangle+b|\beta\rangle)=a^*\theta|\alpha\rangle+b^*\theta|\beta\rangle,\qquad \langle\theta\alpha|\theta\beta\rangle=\langle\alpha|\beta\rangle^*.$$
    对自旋 $1/2$，在 $S_z$ 本征基（$|+\rangle,|-\rangle$ 的本征值分别为 $\pm\hbar/2$）下取 $\theta|+\rangle=|-\rangle$、$\theta|-\rangle=-|+\rangle$，则 $\theta\boldsymbol S\theta^{-1}=-\boldsymbol S$ 且 $\theta^2=-1$。若 $\theta H\theta^{-1}=H$，称系统**时间反演不变**；无外磁场时成立，外磁场固定时被破坏。

反幺正性来自时间反演把 $t\mapsto-t$、从而把概率幅取复共轭；$\theta$ 没有厄米生成元，因此不能像平移或转动那样写成一参数的指数。自旋 $1/2$ 的矩阵表示见[自旋与泡利矩阵](../quantum/spin.md)。

!!! abstract "定理 6.1（Kramers 简并）"
    设系统时间反演不变，即 $\theta H\theta^{-1}=H$，且 $\theta^2=-1$（总自旋为半整数，例如奇数个电子）。则每个能级至少二重简并。

??? note "证明"
    **要证**：若 $H|\psi\rangle=E|\psi\rangle$，则 $\theta|\psi\rangle$ 与 $|\psi\rangle$ 线性无关且同能量。

    **已知**：$\theta H\theta^{-1}=H$，故 $\theta H=H\theta$；$\theta$ 反幺正，$\theta(c|\psi\rangle)=c^*\theta|\psi\rangle$；$\theta^2=-1$；能量 $E$ 为实数。

    **第一步（同能量）**：$H\big(\theta|\psi\rangle\big)=\theta H|\psi\rangle=\theta\big(E|\psi\rangle\big)=E^*\theta|\psi\rangle=E\theta|\psi\rangle$，故 $\theta|\psi\rangle$ 也是能量 $E$ 的本征态。

    **第二步（线性无关）**：若 $\theta|\psi\rangle=c|\psi\rangle$，则 $\theta^2|\psi\rangle=\theta(c|\psi\rangle)=c^*\theta|\psi\rangle=|c|^2|\psi\rangle$，而 $\theta^2|\psi\rangle=-|\psi\rangle$，故 $|c|^2=-1$，无解；且 $\theta|\psi\rangle\ne0$。

    **第三步（结论）**：$\theta|\psi\rangle$ 与 $|\psi\rangle$ 同能量且线性无关，$E$ 至少二重简并。

    **结论**：只要 $\theta^2=-1$，简并与哈密顿量细节无关，由反幺正性本身保证。$\square$

Kramers 简并对每个能级都成立，与具体哈密顿量无关；$\theta^2=+1$（偶数个电子）时不保证简并。外磁场固定时（如自旋 $1/2$ 电子的 $H=\frac{e}{m}\boldsymbol B\cdot\boldsymbol S$）有 $\theta H\theta^{-1}=-H$，Kramers 前提失效，Zeeman 分裂即其表现；下面的例题检验电偶极选择定则。

## 例题

!!! example "例 1（氢原子电偶极跃迁的允许与禁戒）"
    判断 $2p\to1s$、$2s\to1s$ 与 $3d\to1s$ 的单光子电偶极跃迁是否允许，并求 $\langle 210|z|100\rangle$。

??? note "解答"
    宇称 $\varepsilon=(-1)^l$：$1s$ 为 $+$，$2p$ 为 $-$，$2s,3d$ 为 $+$。由定理 4.1，电偶极矩阵元非零要求两端宇称相反，故 $2s\to1s$ 与 $3d\to1s$ 都被宇称禁戒，而 $2p\to1s$ 通过宇称这一关。再由定理 4.2 的 $\Delta l=\pm1$：$2p\to1s$ 的 $\Delta l=-1$ 满足，$3d\to1s$ 的 $\Delta l=-2$ 也不允许。所以三者的结论是：允许、禁戒、禁戒。

    对 $2p\to1s$ 的 $m=0$ 分量（$a$ 为玻尔半径），用 $R_{10}=2a^{-3/2}e^{-r/a}$、$R_{21}=\frac{1}{2\sqrt6}a^{-3/2}\frac{r}{a}e^{-r/2a}$、$Y_{00}=1/\sqrt{4\pi}$、$Y_{10}=\sqrt{3/(4\pi)}\cos\theta$，径向与角度积分分离：
    $$\langle 210|z|100\rangle=\frac{1}{\sqrt6\,a^4}\left(\int_0^\infty r^4e^{-3r/(2a)}\,\mathrm dr\right)\frac{1}{\sqrt3}=\frac{128\sqrt2}{243}a\approx0.745\,a ,$$
    其中用了 $\int_0^\infty r^4e^{-3r/(2a)}\mathrm dr=4!\,(2a/3)^5$。取 $R_{21}>0$ 与 $Y_{10}$ 的标准相位时结果为正，整体相位约定不影响矩阵元的模。矩阵元非零说明 $2p\to1s$ 有偶极强度，对应莱曼 $\alpha$ 线；$2s\to1s$ 的矩阵元严格为零，故 $2s$ 是亚稳态。

## 习题

1. 设 $V(x)=V(-x)$，某能量本征态 $|\psi\rangle$ 非简并。证明 $|\psi\rangle$ 有确定宇称；再举一个能量二重简并、其中存在无确定宇称本征态的一维例子。
2. 三个自旋 $1/2$ 粒子组成时间反演不变的系统，求 $\theta^2$ 并判断 Kramers 简并是否适用；若换成两个自旋 $1/2$，结论有何变化？

??? note "习题答案"
    **1.** 由 $[H,P]=0$，$P|\psi\rangle$ 与 $|\psi\rangle$ 同能量；非简并迫使 $P|\psi\rangle=c|\psi\rangle$，而 $P^2=1$ 给 $c=\pm1$。简并例：一维自由粒子 $H=p^2/2m$ 在能量 $E=p^2/2m>0$ 有 $\pm p$ 两态 $e^{\pm\mathrm{i}px/\hbar}$，它们不是宇称本征态，$P$ 把两者互换。

    **2.** 每个自旋 $1/2$ 因子的 $\theta_i^2=-1$，不同粒子的因子对易，故 $\theta^2=(-1)^3=-1$，Kramers 定理适用，每个能级至少二重简并。两个自旋 $1/2$ 时 $\theta^2=+1$，不满足前提，能级可以不必简并（如单重态与三重态可有能隙）。

## 相关页面

- 概览：[角动量与对称性](angular-momentum.md)——本页对称性论证在角动量代数与球谐函数上的展开。
- 后续：[定态微扰与散射](perturbation-scattering.md)——简并子空间、微扰选择定则与散射分波。
- 入门图像：[氢原子与角动量](../quantum/hydrogen.md)——库仑势的 $n^2$ 重简并、Zeeman 效应与轨道磁矩。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
