# 对称性与守恒律

量子力学里的对称性有三重后果：给出守恒量、解释能级简并、限制跃迁矩阵元。本页先建立“对称性 ⟺ 与哈密顿量对易的算符”这一语言，再依次处理平移、转动、宇称、时间反演四种变换，导出动量与角动量守恒、Bloch 定理、宇称与转动选择定则，最后说明简并何时出现、对称性破缺时又如何消失。前置是对易关系、本征值问题与定态薛定谔方程。

!!! tip "前置与后续"
    - 前置：[形式体系与态矢量](formalism.md) 中的厄米算符、共同本征态与 Ehrenfest 定理；[角动量与对称性](angular-momentum.md) 中的角动量代数与球谐函数。
    - 后续：[近似方法：变分法、WKB 与绝热近似](approximation-methods.md) 中被绝热追踪的“好量子数”；[氢原子与角动量](../quantum/hydrogen.md) 中的 Zeeman 分裂与偶然简并。

## 1. 对称变换与守恒量

“系统具有某种对称性”的精确含义只有一句：哈密顿量在该变换下不变。这一步一旦说清楚，守恒律就成了对易性的推论，而不再需要逐条重新证明。

!!! abstract "定义 1.1（对称变换与对称性）"
    设 $U$ 为幺正算符。若 $U^{\dagger}HU=H$，称 $U$ 是系统的一个**对称变换**，系统具有相应的对称性；等价说法是 $[H,U]=0$（因为对幺正 $U$，$U^{\dagger}HU=H$ 两边左乘 $U$ 即得 $HU=UH$）。对连续变换 $U(\alpha)=e^{-i\alpha G/\hbar}$，称厄米算符 $G$ 为该变换的**生成元**。

!!! abstract "定理 1.1（守恒量的两种意义）"
    设可观测量 $Q$ 厄米、不显含时间且 $[H,Q]=0$。则对任意态：(1) $\dfrac{d}{dt}\langle Q\rangle=0$；(2) 测量 $Q$ 得到任一给定本征值的概率不随时间改变；(3) $Q$ 与 $H$ 有共同本征基，$Q$ 的本征值可作为标记能级的好量子数。

??? note "证明"
    **要证**：(1) 期望值不随时间变；(2) 各本征值的概率分布不随时间变；(3) 存在 $Q,H$ 的共同本征基。
    
    **已知**：(i) 广义 Ehrenfest 定理 $\frac{d}{dt}\langle Q\rangle=\frac{1}{i\hbar}\langle[Q,H]\rangle+\langle\partial Q/\partial t\rangle$（[形式体系与态矢量](formalism.md) 的定理 5.1）；(ii) $[H,Q]=0$ 且 $\partial Q/\partial t=0$；(iii) 谱分解 $|\Psi(t)\rangle=\sum_m c_me^{-iE_mt/\hbar}|\psi_m\rangle$；(iv) 测量概率 $P(q)=\sum_i|\langle f^{(i)}_q|\Psi(t)\rangle|^2$，$Q|f^{(i)}_q\rangle=q|f^{(i)}_q\rangle$；(v) 对易的厄米算符存在共同本征基。
    
    **第一步（期望值）**：由 (i)(ii)，右端两项都为零，故 $d\langle Q\rangle/dt=0$，这是 (1)。
    
    **第二步（概率分布）**：由 (v) 取 $Q$ 与 $H$ 的共同本征矢 $|f^{(i)}_q\rangle=|\psi^{(i)}_q\rangle$，其能量为 $E^{(i)}_q$。则
    
    $$\langle\psi^{(i)}_q|\Psi(t)\rangle=c^{(i)}_qe^{-iE^{(i)}_qt/\hbar},\qquad P(q)=\sum_i\big|c^{(i)}_q\big|^2,$$
    
    相位模为 $1$ 被 $|\cdot|^2$ 消去，$P(q)$ 与 $t$ 无关，这是 (2)。
    
    **第三步（共同本征基）**：这正是 (v)，它给出 (3)：能量相同的态可用 $q$ 区分，$q$ 就是好量子数。
    
    **结论**：对称性与守恒律是同一件事：$[H,Q]=0$ 既保证期望值守恒，也保证概率分布守恒。$\square$

## 2. 平移、转动与生成元

平移与转动都是连续变换，因而可由无穷小形式生成；生成元分别是动量与角动量。对称性要求哈密顿量对“每一个”参数值都不变，于是无穷小形式直接给出对易关系——这就是守恒律的来源。离散平移则是例外：它不给出动量守恒，而给出 Bloch 定理。

!!! abstract "定义 2.1（平移算子与转动算子）"
    平移算子由 $T(a)\psi(x)=\psi(x-a)$ 定义，即被平移的函数在新点 $x$ 的取值等于原函数在 $x-a$ 处的取值。把它按 Taylor 级数展开得
    
    $$T(a)=\exp\Big(-\frac{i}{\hbar}a\,p\Big),\qquad T^{\dagger}(a)=T^{-1}(a)=T(-a).$$
    
    绕单位轴 $\mathbf n$ 转 $\varphi$ 角的转动算子为 $R_{\mathbf n}(\varphi)=\exp(-i\varphi\,\mathbf n\cdot\mathbf L/\hbar)$，其作用为 $R_{\mathbf n}(\varphi)\psi(\mathbf r)=\psi(\mathcal R^{-1}\mathbf r)$，$\mathcal R$ 为对应的三维转动矩阵。$p$ 与 $\mathbf L$ 分别称为平移与转动的**生成元**。

!!! abstract "定理 2.1（连续对称性给出守恒律）"
    设 $V(x)$ 连续平移不变的充要条件是 $V(x+a)=V(x)$ 对一切 $a$ 成立（一维中即 $V$ 为常数）。此时 $[H,p]=0$，动量守恒。若 $V(\mathbf r)=V(r)$ 为中心势，则 $[H,L_i]=0$（$i=1,2,3$），角动量守恒，且每个能级至少含 $2\ell+1$ 个简并态。

??? note "证明"
    **要证**：平移不变 $\Rightarrow[H,p]=0$；中心势 $\Rightarrow[H,L_i]=0$ 与 $2\ell+1$ 重简并。
    
    **已知**：(i) 定义 2.1 的 $T(a)=e^{-ia p/\hbar}$、$R_z(\varphi)=e^{-i\varphi L_z/\hbar}$；(ii) 幺正 $U$ 使 $U^{\dagger}HU=H$ 等价于 $[H,U]=0$；(iii) 无穷小展开 $T(\delta)=1-\frac{i\delta}{\hbar}p+O(\delta^2)$；(iv) $[L_i,L_j]=i\hbar\epsilon_{ijk}L_k$，$L_{\pm}=L_x\pm iL_y$；(v) 定理 1.1 的守恒判据。
    
    **第一步（平移）**：$V(x+a)=V(x)$ 对一切 $a$ 成立给 $T^{\dagger}(a)HT(a)=H$，由 (ii) 得 $[H,T(a)]=0$ 对一切 $a$。
    
    **第二步（取无穷小）**：把 $a=\delta$ 代入 (iii)，$[H,T(\delta)]=-\frac{i\delta}{\hbar}[H,p]+O(\delta^2)=0$ 对任意 $\delta$ 成立，故 $[H,p]=0$；再由 (v) 得动量守恒。中心势对绕任意轴的转动都不变，对 $x,y,z$ 三根轴逐个重复上面的论证（每根轴各对应一个幺正算子 $R_{z}$, $R_{x}$, $R_{y}$），得 $[H,L_x]=[H,L_y]=[H,L_z]=0$。
    
    **第三步（简并）**：若 $H|n\ell m\rangle=E|n\ell m\rangle$，则 $H L_{\pm}|n\ell m\rangle=L_{\pm}H|n\ell m\rangle=E L_{\pm}|n\ell m\rangle$，而 $L_{\pm}$ 把 $m$ 改变 $\pm1$、保持 $\ell$ 不变，故同一 $\ell$ 下 $m=-\ell,\dots,\ell$ 的 $2\ell+1$ 个态同能量。
    
    **结论**：连续对称性把“哈密顿量不变”翻译成“生成元与 $H$ 对易”，再由定理 1.1 得到守恒量；转动不变性同时给出 $2\ell+1$ 重简并。$\square$

!!! abstract "定理 2.2（Bloch 定理）"
    设 $V(x+a)=V(x)$ 只在离散平移下成立（例如晶体势）。则 $H$ 的本征态可取为
    
    $$\psi_q(x)=e^{iqx}u_q(x),\qquad u_q(x+a)=u_q(x),$$
    
    其中实参数 $q$ 称为**晶体动量**，取值可限制在 $[-\pi/a,\pi/a]$（第一布里渊区）。离散平移不守恒 $p$，但守恒 $q$。

??? note "证明"
    **要证**：$H$ 的本征态满足 $\psi(x+a)=e^{iqa}\psi(x)$，并可写成“平面波乘周期函数”的形式。
    
    **已知**：(i) $[H,T(a)]=0$（定理 2.1 第一步的同一论证，只需一个 $a$）；(ii) $T(a)$ 幺正，故本征值模为 $1$；(iii) 对易算符存在共同本征基；(iv) $T(a)\psi(x)=\psi(x-a)$。
    
    **第一步（共同本征态）**：由 (iii) 取 $T(a)\psi=\lambda\psi$，由 (ii) 记 $\lambda=e^{-iqa}$（$q$ 为实参数）。由 (iv) 得 $\psi(x-a)=e^{-iqa}\psi(x)$，令 $x\to x+a$ 即 $\psi(x+a)=e^{iqa}\psi(x)$。
    
    **第二步（提出平面波）**：令 $\psi(x)=e^{iqx}u(x)$，代入上式得 $e^{iq(x+a)}u(x+a)=e^{iqa}e^{iqx}u(x)$，两边约去 $e^{iq(x+a)}$ 得 $u(x+a)=u(x)$。
    
    **第三步（$q$ 的范围）**：$q$ 与 $q+2\pi/a$ 给出同一 $\psi$（相差 $u$ 的定义），故只需 $|q|\le\pi/a$。
    
    **结论**：周期性势的定态是行波乘周期调制，因而携带非零的群速度而不被理想晶格散射；离散对称性的守恒量是 $q$，不是 $p$。$\square$

## 3. 宇称

空间反演是最简单的离散变换，却决定了原子光谱最基本的“允许/禁戒”。它的算符只有两个本征值，因而把态空间干净地分成偶、奇两类。

!!! abstract "定义 3.1（宇称算子与奇偶算符）"
    宇称算子由 $P\psi(\mathbf r)=\psi(-\mathbf r)$ 定义，满足 $P^2=1$、$P=P^{\dagger}=P^{-1}$，本征值只能为 $\pm1$。算符按 $Q\mapsto P^{\dagger}QP$ 变换：若 $P^{\dagger}QP=Q$（即 $[P,Q]=0$）称 $Q$ **偶**；若 $P^{\dagger}QP=-Q$（即 $\{P,Q\}=0$）称 $Q$ **奇**。$\mathbf r$、$\mathbf p$ 为奇；$\mathbf L=\mathbf r\times\mathbf p$ 与自旋 $\mathbf S$ 为偶（称赝矢量）；$\mathbf r\cdot\mathbf r$ 偶（真标量），$\mathbf r\cdot\mathbf L$ 奇（赝标量）。

!!! abstract "定理 3.1（中心势定态的宇称）"
    若 $V(-\mathbf r)=V(\mathbf r)$（中心势自动满足），则 $[H,P]=0$，宇称守恒；且可分离开的本征态 $\psi_{n\ell m}=R_{n\ell}(r)Y_{\ell m}(\theta,\varphi)$ 是全空间宇称本征态
    
    $$P\psi_{n\ell m}=(-1)^{\ell}\psi_{n\ell m}.$$

??? note "证明"
    **要证**：$P\psi_{n\ell m}=(-1)^{\ell}\psi_{n\ell m}$。
    
    **已知**：(i) 在球坐标下 $\mathbf r\to-\mathbf r$ 即 $(r,\theta,\varphi)\to(r,\pi-\theta,\varphi+\pi)$；(ii) $Y_{\ell m}$ 是 $\ell$ 次齐次调和多项式在单位球面上的限制，故 $Y_{\ell m}(-\hat{\mathbf r})=(-1)^{\ell}Y_{\ell m}(\hat{\mathbf r})$；(iii) $R_{n\ell}$ 只依赖 $r$。
    
    **第一步（径向部分）**：由 (i)(iii)，$r\to r$ 不变，故 $P$ 只作用在角度部分：$P\psi_{n\ell m}=R_{n\ell}(r)P Y_{\ell m}$。
    
    **第二步（角度部分）**：由 (ii) 与 $-\hat{\mathbf r}$ 对应 $\hat{\mathbf r}$ 的球坐标 $(\pi-\theta,\varphi+\pi)$，得 $P Y_{\ell m}=Y_{\ell m}(-\hat{\mathbf r})=(-1)^{\ell}Y_{\ell m}$。
    
    **第三步（守恒）**：$V$ 偶给 $[H,P]=0$，由定理 1.1 宇称的测量概率不随时间变；这正是跃迁选择定则的基础。
    
    **结论**：$\ell$ 的奇偶直接给出态的宇称，这是中心势问题中最有用的分类。$\square$

## 4. 选择定则

选择定则回答“哪些矩阵元必然为零”。它的来源不是计算，而是对称性：把 $P$ 或 $L_z$ 插入矩阵元，让本征值从两侧给出一个必须满足的代数条件。

!!! abstract "定理 4.1（宇称选择定则）"
    设 $|a\rangle,|b\rangle$ 是宇称本征态，$P|a\rangle=\varepsilon_a|a\rangle$、$P|b\rangle=\varepsilon_b|b\rangle$，$\varepsilon_{a,b}=\pm1$；设算符满足 $P^{\dagger}QP=\sigma Q$，$\sigma=\pm1$。则
    
    $$\langle b|Q|a\rangle=0\quad\text{除非}\quad\varepsilon_a\varepsilon_b=\sigma .$$
    
    对电偶极算符 $\mathbf p_e=q\mathbf r$（$\sigma=-1$）即得 **Laporte 定则**：矩阵元 $\langle n'\ell'm'|\mathbf r|n\ell m\rangle=0$ 除非 $\ell+\ell'$ 为奇数。

??? note "证明"
    **要证**：非零的必要条件 $\varepsilon_a\varepsilon_b=\sigma$，及其对电偶极算符的推论。
    
    **已知**：(i) $P^2=1$，$P=P^{\dagger}=P^{-1}$，故 $Q=(PP^{\dagger})Q(PP^{\dagger})=P(P^{\dagger}QP)P^{\dagger}=\sigma PQP^{\dagger}$；(ii) $P|a\rangle=\varepsilon_a|a\rangle$ 给出 $\langle a|P^{\dagger}=\varepsilon_a\langle a|$，同法 $P|b\rangle=\varepsilon_b|b\rangle$；(iii) 定理 3.1 的 $\varepsilon=(-1)^{\ell}$。
    
    **第一步（插入宇称）**：由 (i)，$\langle b|Q|a\rangle=\sigma\langle b|PQP^{\dagger}|a\rangle$；由 (ii) 把 $P^{\dagger}$ 向右、$P$ 向左作用，得
    
    $$\langle b|Q|a\rangle=\sigma\varepsilon_a\varepsilon_b\langle b|Q|a\rangle .$$
    
    **第二步（非零条件）**：若 $\sigma\varepsilon_a\varepsilon_b\ne1$，则 $(1-\sigma\varepsilon_a\varepsilon_b)\langle b|Q|a\rangle=0$ 迫使矩阵元为零，故非零要求 $\varepsilon_a\varepsilon_b=\sigma$。
    
    **第三步（电偶极）**：$\mathbf r$ 奇即 $\sigma=-1$，由 (iii) 得 $(-1)^{\ell+\ell'}=-1$，即 $\ell+\ell'$ 为奇数，同宇称态之间的偶极矩阵元为零。
    
    **结论**：宇称把矩阵元分成“必为零”与“可能非零”两类；这是原子光谱中选择定则的最粗一层。$\square$

!!! abstract "定理 4.2（转动选择定则）"
    设 $|n\ell m\rangle$ 是 $L^2,L_z$ 的本征态。(1) 对转动标量算符 $f$（$[f,L_i]=0$）：$\langle n'\ell'm'|f|n\ell m\rangle=0$ 除非 $\Delta m=0$ 且 $\Delta\ell=0$。(2) 对矢量算符 $V_i$（$[V_i,L_j]=i\hbar\epsilon_{ijk}V_k$）：矩阵元为零除非 $\Delta m=0,\pm1$ 且 $\Delta\ell=0,\pm1$。(3) 与定理 4.1 合用：电偶极跃迁只能 $\Delta\ell=\pm1$、$\Delta m=0,\pm1$。

??? note "推导"
    **要证**：(1) 的 $\Delta m=0$；(2) 的 $\Delta m=0,\pm1$ 与 $\Delta\ell$ 的取值范围。
    
    **已知**：(i) $[L_z,f]=0$；(ii) $[L_z,V_z]=0$、$[L_z,V_{\pm}]=\pm\hbar V_{\pm}$，$V_{\pm}=V_x\pm iV_y$；(iii) $L_z|n\ell m\rangle=m\hbar|n\ell m\rangle$；(iv) 球张量的秩决定 $\Delta\ell$（Wigner–Eckart 定理的内容）。
    
    **第一步（标量算符）**：把 (i) 夹在 $\langle n'\ell'm'|$ 与 $|n\ell m\rangle$ 之间，左端 $L_z$ 取 $m'\hbar$、右端取 $m\hbar$，得 $(m'-m)\hbar\langle f\rangle=0$，故 $\Delta m=0$。对 $[L^2,f]=0$ 作同样的夹入，左端取 $\ell'(\ell'+1)\hbar^2$、右端取 $\ell(\ell+1)\hbar^2$，得 $\big[\ell'(\ell'+1)-\ell(\ell+1)\big]\hbar^2\langle f\rangle=0$，故 $\ell'=\ell$（非负），即 $\Delta\ell=0$。
    
    **第二步（矢量的 $\Delta m$）**：对 $V_z$ 重复第一步得 $m'=m$。对 $V_{\pm}$，由 (ii) 得 $(m'-m)\hbar\langle V_{\pm}\rangle=\pm\hbar\langle V_{\pm}\rangle$，即 $(m'-m\mp1)\langle V_{\pm}\rangle=0$，故非零要求 $m'=m\pm1$，而 $V_x=\frac12(V_++V_-)$、$V_y=\frac1{2i}(V_+-V_-)$ 允许 $\Delta m=\pm1$。
    
    **第三步（$\Delta\ell$ 的上界）**：由 (ii) 的 $V_{\pm},V_z$ 与 $L_z,L_{\pm}$ 的对易子与秩 $1$ 球张量完全相同，矩阵元与 $\langle\ell\,m;1\,q|\ell'\,m'\rangle$ 型 Clebsch–Gordan 系数成比例；CG 系数只在 $|\ell'-\ell|\le1$ 时非零，故 $\Delta\ell=0,\pm1$。再用定理 4.1，奇算符要求 $\ell+\ell'$ 奇，两种限制合起来给 $\Delta\ell=\pm1$。
    
    **结论**：转动对称性管 $\Delta\ell,\Delta m$，宇称再削去 $\Delta\ell=0$，两者合用就是原子光谱的偶极选择定则。$\square$

## 5. 简并与对称破缺

对称性是简并的主要来源，但并非任何对称性都给简并：若对称算符只有一个，本征态可以同时是它的本征态，简并便不出现。真正保证简并的是两个与 $H$ 对易、彼此却不对易的算符。

!!! abstract "定理 5.1（非对易对称性必然带来简并）"
    设厄米算符 $Q,\tilde Q$ 都与 $H$ 对易，但 $[Q,\tilde Q]\ne0$。则 $H$ 至少有一个本征值存在二重以上的简并。

??? note "证明"
    **要证**：存在 $H$ 的本征态 $|\psi\rangle$，使 $\tilde Q|\psi\rangle$ 与 $|\psi\rangle$ 线性无关且能量相同。
    
    **已知**：(i) $[H,Q]=[H,\tilde Q]=0$，$[Q,\tilde Q]\ne0$；(ii) 若三个算符有共同本征基，则 $Q,\tilde Q$ 在该基下同时对角，必对易；(iii) $Q$ 与 $H$ 对易，故有共同本征基 $\{|\psi_k\rangle\}$，$Q|\psi_k\rangle=q_k|\psi_k\rangle$、$H|\psi_k\rangle=E_k|\psi_k\rangle$。
    
    **第一步（$\tilde Q|\psi\rangle$ 仍同能量）**：$H\tilde Q|\psi_k\rangle=\tilde QH|\psi_k\rangle=E_k\tilde Q|\psi_k\rangle$，故 $\tilde Q|\psi_k\rangle$ 是能量 $E_k$ 的（可能为零的）态。
    
    **第二步（反证线性相关不可能普遍成立）**：若对每个 $k$ 都有 $\tilde Q|\psi_k\rangle=c_k|\psi_k\rangle$，则 $\{|\psi_k\rangle\}$ 同时是 $Q$ 与 $\tilde Q$ 的本征基，由 (ii) 得 $[Q,\tilde Q]=0$，与 (i) 矛盾。
    
    **第三步（得到简并）**：故存在某个 $k$，$\tilde Q|\psi_k\rangle$ 与 $|\psi_k\rangle$ 不成比例；两者同属能量 $E_k$，该能级至少二重简并。
    
    **结论**：中心势中 $[H,L_x]=[H,L_y]=0$ 而 $[L_x,L_y]=i\hbar L_z\ne0$，故旋转不变性必然给出简并，简并度恰为 $2\ell+1$。反之，谐振子只靠宇称这一个对称算符，不产生简并。$\square$

简并度超出对称性所能解释的部分称为**偶然简并**。氢原子的 $n^2$ 重简并（$1,4,9,\dots$）大于旋转对称性给的 $2\ell+1$（$1,3,5,\dots$），多出的部分来自 $1/r$ 势特有的额外对称性：Runge–Lenz 矢量 $\mathbf M$ 与 $\mathbf L$ 共同生成 $\mathrm{SO}(4)$，使能级只依赖 $n$。对称破缺则反向工作：加入只保留部分对称性的项，简并便部分或全部解除。沿 $z$ 轴加均匀磁场后 $[H,L_z]=0$ 而 $[H,L_x]\ne0$：$m$ 仍是好量子数，但不同 $m$ 的能级分裂，$2\ell+1$ 重简并被解除；$1/r$ 特有的 $n^2$ 重偶然简并失去了对称性依据，一阶微扰下仅因 $m=0$ 恰好同能而残留（如 $2s$ 与 $2p$ 的 $m=0$ 态）；立方晶场把转动对称性降到立方群的八个操作，$\ell$ 简并只在不可约表示内保留；若势破坏宇称（$V(-\mathbf r)\ne V(\mathbf r)$），本征态不再有确定宇称，Laporte 定则随之失效。

## 6. 时间反演与 Kramers 简并

时间反演是“让所有运动量倒转”的变换：位置不变、动量变号、自旋变号。它不是幺正算符而是反幺正算符，这一细节带来一个纯量子的后果：半整数自旋系统的能级必二重简并。

!!! abstract "定义 6.1（时间反演算子）"
    无自旋粒子的时间反演算符由复共轭给出：$\theta\,\psi(\mathbf r,t)=\psi^{*}(\mathbf r,t)$，从而 $\theta\,\mathbf r\,\theta^{-1}=\mathbf r$、$\theta\,\mathbf p\,\theta^{-1}=-\mathbf p$。$\theta$ 是**反幺正**的：$\theta(a|\alpha\rangle+b|\beta\rangle)=a^{*}\theta|\alpha\rangle+b^{*}\theta|\beta\rangle$，$\langle\theta f|\theta g\rangle=\langle f|g\rangle^{*}$。对自旋 $1/2$，矩阵形式为 $\theta\binom{a}{b}=\binom{-b^{*}}{a^{*}}$，因而 $\theta\,\mathbf S\,\theta^{-1}=-\mathbf S$ 且 $\theta^2=-1$。称系统**时间反演不变**，若 $\theta H\theta^{-1}=H$（无外磁场时成立；外磁场把 $\theta H\theta^{-1}$ 变成 $\neq H$）。

!!! abstract "定理 6.1（Kramers 简并）"
    设系统时间反演不变，即 $\theta H\theta^{-1}=H$，且 $\theta^2=-1$（总自旋为半整数，例如奇数个电子）。则每个能级至少二重简并。

??? note "证明"
    **要证**：$H|\psi\rangle=E|\psi\rangle$ 时，$\theta|\psi\rangle$ 与 $|\psi\rangle$ 线性无关且同能量。
    
    **已知**：(i) $\theta H\theta^{-1}=H$，故 $\theta H=H\theta$；(ii) $\theta$ 反幺正，$\theta(c|\psi\rangle)=c^{*}\theta|\psi\rangle$；(iii) $\theta^2=-1$。
    
    **第一步（同能量）**：$H\big(\theta|\psi\rangle\big)=\theta H|\psi\rangle=\theta\big(E|\psi\rangle\big)=E^{*}\theta|\psi\rangle=E\,\theta|\psi\rangle$（$E$ 实），故 $\theta|\psi\rangle$ 也是能量 $E$ 的本征态。
    
    **第二步（反证线性无关）**：若 $\theta|\psi\rangle=c|\psi\rangle$，则由 (ii) $\theta^2|\psi\rangle=\theta(c|\psi\rangle)=c^{*}\theta|\psi\rangle=|c|^2|\psi\rangle$；而由 (iii) $\theta^2|\psi\rangle=-|\psi\rangle$，故 $|c|^2=-1$，无解。
    
    **第三步（结论）**：$\theta|\psi\rangle$ 与 $|\psi\rangle$ 线性无关且同能量，$E$ 至少二重简并。
    
    **结论**：只要 $\theta^2=-1$，简并与具体哈密顿量的细节无关，它由变换的反幺正性本身保证。$\square$

## 例题

!!! example "例 1（氢原子偶极跃迁的允许与禁戒）"
    判断 $2p\to1s$、$2s\to1s$ 与 $3d\to1s$ 的单光子电偶极跃迁是否允许，并求 $\langle 210|z|100\rangle$ 的值。

??? note "解答"
    宇称 $\varepsilon=(-1)^{\ell}$：$1s$ 为 $+$，$2p,3d$ 为 $-$，$2s$ 为 $+$。由定理 4.1，电偶极矩阵元非零要求两端宇称相反，故 $2s\to1s$ 被宇称禁戒（只能双光子衰变），而 $2p\to1s$、$3d\to1s$ 宇称这一关能通过。再加上定理 4.2 的 $\Delta\ell=\pm1$：$2p\to1s$ 的 $\Delta\ell=-1$ 满足，$3d\to1s$ 的 $\Delta\ell=-2$ 被禁戒。所以三者的结论是：允许、禁戒、禁戒。
    
    对 $2p\to1s$ 的 $m=0$ 分量，$z=r\cos\theta$ 使积分分离为径向与角度两个因子（$R_{10}=2a^{-3/2}e^{-r/a}$，$R_{21}=\frac{1}{2\sqrt6}a^{-3/2}\frac{r}{a}e^{-r/2a}$）：
    
    $$\langle 210|z|100\rangle=\Big(\int_0^\infty r^3R_{21}R_{10}\,dr\Big)\Big(\int Y_{10}\cos\theta\,Y_{00}\,d\Omega\Big)=\frac{768}{243\sqrt6}\,a\cdot\frac{1}{\sqrt3}=-\frac{128\sqrt2}{3^{5}}a\approx-0.745\,a,$$
    
    其中用到了 $\int_0^\infty r^4e^{-3r/2a}dr=4!\,(2a/3)^5$ 与 $\int\cos^2\theta\,d\Omega=4\pi/3$；$a$ 为玻尔半径，负号来自 $R_{21}$ 取全正常数相位时的约定。矩阵元非零说明该跃迁有非零的偶极强度，光谱中可见莱曼 $\alpha$ 线；而 $2s\to1s$ 的矩阵元严格为零，所以 $2s$ 是亚稳态。

!!! example "例 2（自由粒子的 $\pm p$ 简并需要两个对称性）"
    自由粒子 $H=p^2/2m$ 同时有平移对称性与宇称对称性。说明 $\pm p$ 的简并必须用两者共同解释，并验证平移与宇称的对称算符不对易。

??? note "解答"
    取动量本征态 $f_p(x)=e^{ipx/\hbar}/\sqrt{2\pi\hbar}$。平移给 $T(a)f_p=e^{-ipa/\hbar}f_p$，宇称给 $Pf_p=f_{-p}$，两者都不改变能量 $p^2/2m$。宇称直接解释了 $E(p)=E(-p)$：它把 $f_p$ 变成 $f_{-p}$，两态必须同能量。但宇称自己的本征态 $\cos(px/\hbar)$ 与 $\sin(px/\hbar)$ 也是同能量的简并对，这一对只能由平移对称性解释（平移把余弦与正弦混合）。缺任何一方，都有一部分简并无法用对称性说明。
    
    验证不对易：$PT(a)f_p=e^{-ipa/\hbar}f_{-p}$，而 $T(a)Pf_p=e^{ipa/\hbar}f_{-p}$，比值 $e^{2ipa/\hbar}\ne1$（一般 $a$），故 $[T(a),P]\ne0$。按定理 5.1 的图像，正是这两个与 $H$ 对易却彼此不对易的算符保证了 $\pm p$ 简并；若只保留平移（去掉宇称），就没有理由要求 $E(p)=E(-p)$。

!!! example "例 3（外磁场破坏时间反演）"
    自旋 $1/2$ 电子置于沿 $z$ 的均匀磁场 $\mathbf B$ 中，$H=\frac{e}{m}\mathbf B\cdot\mathbf S$。验证该哈密顿量不具时间反演不变性，并说明本页定理 6.1 为何在此失效、能级为何能分裂。

??? note "解答"
    $\theta\,\mathbf S\,\theta^{-1}=-\mathbf S$，而 $\mathbf B$ 由外部线圈固定、在时间反演下不变，故
    
    $$\theta H\theta^{-1}=\frac{e}{m}\mathbf B\cdot\theta\mathbf S\theta^{-1}=-\frac{e}{m}\mathbf B\cdot\mathbf S=-H\ne H .$$
    
    时间反演不变性被破坏，定理 6.1 的前提不成立，简并无保障。实际能级为 $E_\pm=\pm\frac{\hbar}{2}\omega_1$，$\omega_1=eB/m$，分裂量 $\hbar\omega_1$，正是 Stern–Gerlach 型实验测到的塞曼分裂。注意若同时反转产生磁场的电流（另一套装置），则 $\mathbf B\to-\mathbf B$ 而系统整体仍时间反演不变——破坏不变性的是“只反转粒子而固定外场”这一操作。

## 习题

1. 设一维 $V(x)=V(-x)$，且基态非简并。证明基态波函数为偶函数，并说明若基态为奇函数会导出什么矛盾。
2. 用 $[L_z,V_z]=0$、$[L_z,V_{\pm}]=\pm\hbar V_{\pm}$ 判断 $V=(x,y,z)$ 三个分量允许的 $\Delta m$；再用宇称说明 $\langle n00|z|n00\rangle=0$。
3. 三个自旋 $1/2$ 粒子组成时间反演不变的系统，求 $\theta^2$ 并判断 Kramers 简并是否适用；若换成两个自旋 $1/2$，结论有何变化？

??? note "习题答案"
    **1.** 由 $[H,P]=0$，$P|0\rangle$ 与 $|0\rangle$ 同为能量 $E_0$ 的态；基态非简并迫使 $P|0\rangle=c|0\rangle$，而 $P^2=1$ 给 $c^2=1$，$c=\pm1$。若 $c=-1$，则 $\psi_0$ 为奇函数。此时 $|\psi_0|$ 与 $\psi_0$ 能量相同（动能只依赖 $|\psi_0'|^2$、势能只依赖 $|\psi_0|^2$，逐点比较两个积分即得），故 $|\psi_0|$ 也是基态；非简并迫使 $|\psi_0|=c'\psi_0$，但偶函数与奇函数成比例只能是零函数，矛盾。故 $c=+1$，基态为偶函数，与谐振子、对称方势阱的结论一致。
    
    **2.** $z$ 分量：$[L_z,z]=0$ 给 $\Delta m=0$。由 $x=\frac12(V_++V_-)$、$y=\frac1{2i}(V_+-V_-)$（此处 $V$ 就是 $\mathbf r$），$V_{\pm}=x\pm iy$ 满足 $[L_z,V_{\pm}]=\pm\hbar V_{\pm}$，故 $x,y$ 分量允许 $\Delta m=\pm1$。至于 $\langle n00|z|n00\rangle$：两端都是 $\ell=0$ 的偶宇称态，$z$ 为奇算符，由定理 4.1 需要 $\varepsilon_a\varepsilon_b=-1$ 而实际为 $+1$，故矩阵元为零——$s$ 态的永久偶极矩必须为零。
    
    **3.** 时间反演对每个自旋 $1/2$ 因子都是 $\theta_i^2=-1$，且不同粒子的因子对易，故 $\theta^2=(\theta_1\theta_2\theta_3)^2=(-1)^3=-1$，Kramers 定理适用，每个能级至少二重简并。两个自旋 $1/2$ 时 $\theta^2=+1$，不满足 $\theta^2=-1$，Kramers 简并不成立：事实上单重态与三重态之间可以有能隙（例如海森堡二聚体），能级无需简并。

## 相关页面

- [角动量与对称性](angular-momentum.md)：角动量代数、$L_{\pm}$ 与球谐函数，本页选择定则的计算基础。
- [近似方法：变分法、WKB 与绝热近似](approximation-methods.md)：绝热演化中哪些量子数保持不变，几何相位与对称性的关系。
- [形式体系与态矢量](formalism.md)：对易关系、共同本征态与 Ehrenfest 定理，本页全部推理的语言。
- [氢原子与角动量](../quantum/hydrogen.md)：库仑势的 $n^2$ 重简并、Zeeman 效应与轨道磁矩。
- [测量与算符](../quantum/measurement.md)：守恒量的测量意义与本征值概率的物理诠释。
- [自旋与角动量](../quantum/spin.md)：泡利矩阵与自旋在外场中的演化，对应本页时间反演部分。
