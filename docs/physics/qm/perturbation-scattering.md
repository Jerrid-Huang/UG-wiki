# 定态微扰与散射

精确可解的量子力学问题屈指可数。束缚态问题通常只能求近似能谱与近似本征态，连续谱问题则要把“入射—相互作用—出射”翻译成散射截面。本页沿两条线展开：先讲定态微扰的非简并与简并情形、变分法，再讲散射截面、分波分析与 Born 近似。前者处理离散谱的移动，后者处理连续谱的角分布；两者共同构成量子力学中最常用的近似工具箱。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的本征值问题与 Ehrenfest 定理；[角动量与对称性](angular-momentum.md) 中的角动量本征态与球谐函数。后续：含时跃迁、S 矩阵与共振见后续章节；入门级的方势垒散射见[薛定谔方程与一维定态问题](../quantum/schrodinger.md)。

## 1. 非简并定态微扰

微扰论的想法很朴素：先把哈密顿量拆成可解的部分与一个小修正，再把能量和态按小参数展开。非简并情形是最干净的起点：未微扰能级彼此分开，微扰只让能级小幅移动、让态小幅混合。

!!! abstract "定义 1.1（定态微扰的设置）"
    设 $H=H_0+\lambda H_1$，其中 $H_0$ 的离散谱非简并，$H_0|n\rangle=E_n^{(0)}|n\rangle$，$\lambda$ 为小参数。把微扰后的本征态与能量写成
    
    $$|\psi_n\rangle=|n\rangle+\lambda|n^{(1)}\rangle+\lambda^2|n^{(2)}\rangle+\cdots,\qquad E_n=E_n^{(0)}+\lambda E_n^{(1)}+\lambda^2E_n^{(2)}+\cdots,$$
    
    并要求中间归一化 $\langle n|n^{(k)}\rangle=0$（$k\ge1$），使修正只含“别的态”的成分。

!!! abstract "定理 1.1（非简并微扰的一阶与二阶公式）"
    在定义 1.1 的设置下，
    
    $$E_n^{(1)}=\langle n|H_1|n\rangle,\qquad E_n^{(2)}=\sum_{m\ne n}\frac{|\langle m|H_1|n\rangle|^2}{E_n^{(0)}-E_m^{(0)}},$$
    
    $$|n^{(1)}\rangle=\sum_{m\ne n}\frac{\langle m|H_1|n\rangle}{E_n^{(0)}-E_m^{(0)}}|m\rangle.$$
    
    因此能级的一阶移动是微扰在未微扰态上的期望值；二阶移动来自与其它态的耦合，符号由能级差决定。

??? note "推导"
    **目标**：从 $(H_0+\lambda H_1)|\psi_n\rangle=E_n|\psi_n\rangle$ 出发，逐阶解出 $E_n^{(1)}$、$E_n^{(2)}$ 与 $|n^{(1)}\rangle$。
    
    **已知**：$H_0|n\rangle=E_n^{(0)}|n\rangle$；$\{|n\rangle\}$ 是正交归一完备基；$\langle n|n^{(k)}\rangle=0$（$k\ge1$）；$\lambda$ 是形式小参数，比较同幂次。
    
    **第一步（零阶与一阶方程）**：把展开式代入本征方程，零阶给出未微扰方程。一阶项为
    
    $$\big(H_0-E_n^{(0)}\big)|n^{(1)}\rangle+\big(H_1-E_n^{(1)}\big)|n\rangle=0.$$
    
    左乘 $\langle n|$，第一项因 $\langle n|(H_0-E_n^{(0)})=0$ 而消失，得 $E_n^{(1)}=\langle n|H_1|n\rangle$。
    
    **第二步（一阶态的系数）**：对 $m\ne n$ 左乘 $\langle m|$，
    
    $$\big(E_m^{(0)}-E_n^{(0)}\big)\langle m|n^{(1)}\rangle+\langle m|H_1|n\rangle=0,$$
    
    故 $\langle m|n^{(1)}\rangle=\langle m|H_1|n\rangle/(E_n^{(0)}-E_m^{(0)})$；加上 $\langle n|n^{(1)}\rangle=0$ 即得 $|n^{(1)}\rangle$ 的展开。
    
    **第三步（二阶能量）**：二阶项为
    
    $$\big(H_0-E_n^{(0)}\big)|n^{(2)}\rangle+\big(H_1-E_n^{(1)}\big)|n^{(1)}\rangle-E_n^{(2)}|n\rangle=0.$$
    
    左乘 $\langle n|$，第一项消失，
    
    $$E_n^{(2)}=\langle n|H_1|n^{(1)}\rangle=\sum_{m\ne n}\frac{\langle n|H_1|m\rangle\langle m|H_1|n\rangle}{E_n^{(0)}-E_m^{(0)}}=\sum_{m\ne n}\frac{|\langle m|H_1|n\rangle|^2}{E_n^{(0)}-E_m^{(0)}}.$$
    
    **结论**：一阶能量是期望值，二阶能量是耦合模方除以能级差；一阶态由其它态的混合给出。$\square$

公式成立的前提是 $|\lambda\langle m|H_1|n\rangle|\ll|E_n^{(0)}-E_m^{(0)}|$ 对所有强耦合的 $m$ 成立。若两个未微扰能级几乎相等，分母趋近于零，展开失效；此时必须把简并子空间单独挑出来，先对角化微扰，这就是下一节的内容。

## 2. 简并定态微扰

简并子空间里的任意线性组合都可能是零阶态，微扰会从中挑出一组“正确的”零阶态并解除简并。关键不是求单个矩阵元，而是把微扰投影到简并子空间，再对角化这个有限维矩阵。

!!! abstract "定义 2.1（简并子空间与投影算子）"
    设 $H_0$ 在能量 $E_D$ 附近有一个简并或近简并子空间 $\mathcal D$，$P$ 是到 $\mathcal D$ 的投影算子，$Q=1-P$。假设 $\mathcal D$ 与外部态的能量间隔远大于微扰矩阵元，即对 $\mu\notin\mathcal D$ 有 $|E_D-E_\mu|\gg|\lambda\langle\mu|H_1|\alpha\rangle|$。

!!! abstract "定理 2.1（简并子空间的有效矩阵）"
    在定义 2.1 的条件下，设 $P|\psi\rangle=\sum_\alpha c_\alpha|\alpha\rangle$，则到 $O(\lambda^2)$ 为止，$\mathcal D$ 内的能级移动 $E-E_D$ 是有效矩阵 $W$ 的本征值，其矩阵元为
    
    $$W_{\alpha\beta}=\lambda\langle\alpha|H_1|\beta\rangle+\lambda^2\sum_{\mu\notin\mathcal D}\frac{\langle\alpha|H_1|\mu\rangle\langle\mu|H_1|\beta\rangle}{E_D-E_\mu}.$$
    
    先对角化 $P H_1P$ 得到一阶移动；若 $P H_1P=0$（例如对称性禁止子空间内矩阵元），则由第二项给出二阶移动并解除简并。

??? note "推导"
    **目标**：把 $\mathcal D$ 内的本征方程化为有效矩阵 $W$ 的有限维本征方程，并导出上述矩阵元。
    
    **已知**：$H=H_0+\lambda H_1$；$P$ 投影到 $\mathcal D$，$Q=1-P$；$\mathcal D$ 内 $H_0=E_D$；外部态 $\mu$ 满足 $E_\mu\ne E_D$。
    
    **第一步（分解态与方程）**：把试探态写成 $|\psi\rangle=P|\psi\rangle+Q|\psi\rangle$，其中 $P|\psi\rangle=\sum_\alpha c_\alpha|\alpha\rangle$，$Q|\psi\rangle=\sum_\mu d_\mu|\mu\rangle$。本征方程投影到 $\mathcal D$ 与外部：
    
    $$(E_D-E)P|\psi\rangle+\lambda P H_1P|\psi\rangle+\lambda P H_1Q|\psi\rangle=0,$$
    
    $$(E_\mu-E)d_\mu+\lambda\langle\mu|H_1P|\psi\rangle+\lambda\langle\mu|H_1Q|\psi\rangle=0.$$
    
    **第二步（消去外部态）**：在第二式中忽略 $O(\lambda^2)$ 的 $QH_1Q$ 项，并把 $E$ 近似为 $E_D$，得
    
    $$d_\mu=\frac{\lambda\langle\mu|H_1P|\psi\rangle}{E_D-E_\mu}+O(\lambda^2).$$
    
    代回第一式，
    
    $$\big(E_D-E\big)P|\psi\rangle+\lambda P H_1P|\psi\rangle+\lambda^2 P H_1Q\frac{1}{E_D-H_0}QH_1P|\psi\rangle=0.$$
    
    **第三步（写成矩阵）**：把上式移项为 $[\lambda P H_1P+\lambda^2P H_1Q(E_D-H_0)^{-1}QH_1P]P|\psi\rangle=(E-E_D)P|\psi\rangle$，在 $\mathcal D$ 的基下即得 $W$ 的矩阵元公式；$W$ 的本征值就是能级移动。
    
    **结论**：简并微扰归结为有限维矩阵 $W$ 的对角化；子空间内的矩阵元给一阶分裂，子空间外的耦合给二阶分裂。$\square$

## 3. 变分法

微扰论要求有一个可解的小参数展开，变分法不要求。它只用一条不等式：任意试探态上的能量期望值都不会低于基态能量。于是把含参数的试探函数代进去，对参数极小化，就得到基态能量的上界；参数越多，上界通常越紧。

!!! abstract "定义 3.1（能量泛函）"
    对任意非零试探态 $|\phi\rangle$，定义**能量泛函**
    
    $$E[\phi]=\frac{\langle\phi|H|\phi\rangle}{\langle\phi|\phi\rangle}.$$

!!! abstract "定理 3.1（变分原理）"
    设 $H$ 厄米、有下界，基态能量为 $E_0$，基态本征子空间为 $\mathcal G_0$。则对一切非零 $|\phi\rangle$ 有 $E[\phi]\ge E_0$，等号成立当且仅当 $|\phi\rangle\in\mathcal G_0$；并且 $E[\phi]$ 在 $H$ 的每个本征态处取驻值。

??? note "证明"
    **要证**：$E[\phi]\ge E_0$，等号条件为 $|\phi\rangle\in\mathcal G_0$，且 $E[\phi]$ 在 $H$ 的本征态处驻定。
    
    **已知**：$H|n\rangle=E_n|n\rangle$，$\{|n\rangle\}$ 为完备正交归一基，$E_0\le E_1\le\cdots$；$|\phi\rangle=\sum_n c_n|n\rangle$。
    
    **第一步（展开能量泛函）**：
    
    $$E[\phi]=\frac{\sum_n E_n|c_n|^2}{\sum_n|c_n|^2}.$$
    
    这是以 $|c_n|^2$ 为权重的 $E_n$ 加权平均，故必不小于最小值 $E_0$：
    
    $$E[\phi]-E_0=\frac{\sum_n(E_n-E_0)|c_n|^2}{\sum_n|c_n|^2}\ge0.$$
    
    **第二步（等号条件）**：右端每一项非负，和为零当且仅当对所有 $E_n>E_0$ 有 $c_n=0$，即 $|\phi\rangle$ 只含基态分量，$|\phi\rangle\in\mathcal G_0$。
    
    **第三步（驻值）**：设 $|\phi\rangle\to|\phi\rangle+|\delta\phi\rangle$，一阶变分为
    
    $$\delta E=\frac{2\operatorname{Re}\langle\delta\phi|(H-E[\phi])|\phi\rangle}{\langle\phi|\phi\rangle}.$$
    
    对任意 $|\delta\phi\rangle$ 为零当且仅当 $(H-E[\phi])|\phi\rangle=0$，即 $|\phi\rangle$ 是 $H$ 的本征态。
    
    **结论**：变分给出基态能量的上界，驻值条件就是定态薛定谔方程。$\square$

## 4. 散射截面与分波分析

散射实验测量的是粒子飞向各个方向的通量。把入射平面波与出射球面波在无穷远处的渐近形式写出来，截面的全部信息就集中在**散射振幅** $f(\theta)$ 上；分波分析再把 $f$ 按角动量拆开，使每个分波只贡献一个复数参数。

!!! abstract "定义 4.1（散射振幅与截面）"
    设入射波为 $e^{ikz}$，在 $r\to\infty$ 时总波函数为
    
    $$\psi_k(\mathbf r)\sim e^{ikz}+f(k,\theta)\frac{e^{ikr}}{r}.$$
    
    则**微分截面**与**总截面**为
    
    $$\frac{d\sigma}{d\Omega}=|f(k,\theta)|^2,\qquad \sigma=\int |f(k,\theta)|^2\,d\Omega.$$
    
    $f$ 的量纲是长度；$\theta$ 是散射角，方位角对称情形下 $f$ 只依赖 $\theta$。

!!! abstract "定理 4.1（分波展开与弹性截面）"
    对中心势，散射振幅可按 Legendre 多项式展开：
    
    $$f(k,\theta)=\frac{1}{2ik}\sum_{l=0}^{\infty}(2l+1)(\eta_l-1)P_l(\cos\theta),$$
    
    弹性截面为
    
    $$\sigma_{\rm el}=\frac{\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)|\eta_l-1|^2,$$
    
    其中 $\eta_l$ 是第 $l$ 分波的出射振幅，概率守恒要求 $|\eta_l|\le1$。若只有弹性散射，$\eta_l=e^{2i\delta_l}$，$\delta_l$ 为**相移**（phase shift），此时
    
    $$\sigma_{\rm el}=\frac{4\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)\sin^2\delta_l.$$

??? note "推导"
    **目标**：从平面波的分波展开与径向渐近形式，导出 $f$ 的分波表示与 $\sigma_{\rm el}$ 的求和公式。
    
    **已知**：$e^{ikz}=\sum_l(2l+1)i^lj_l(kr)P_l(\cos\theta)$；$j_l(kr)\sim\sin(kr-l\pi/2)/(kr)$；中心势下每个分波独立，径向解在 $r\to\infty$ 时可写成自由解与一个复系数 $\eta_l$ 的乘积。
    
    **第一步（写出渐近径向函数）**：对第 $l$ 分波，纯弹性情形
    
    $$R_l(k;r)\sim\frac{1}{kr}\sin\left(kr-\frac{l\pi}{2}+\delta_l\right),$$
    
    把它写成出射波与入射波之和，出射波相对自由情形多出因子 $e^{2i\delta_l}=\eta_l$；有非弹性过程时只保留 $|\eta_l|\le1$。
    
    **第二步（提取散射波）**：从总波函数中减去入射平面波，利用 $i^le^{-il\pi/2}=1$，得到
    
    $$\psi_k-e^{ikz}\sim\frac{e^{ikr}}{r}\frac{1}{2ik}\sum_l(2l+1)(\eta_l-1)P_l(\cos\theta).$$
    
    与定义 4.1 比较即得 $f$ 的分波展开。
    
    **第三步（对立体角积分）**：由 Legendre 多项式的正交性
    
    $$\int P_l(\cos\theta)P_{l'}(\cos\theta)\,d\Omega=\frac{4\pi}{2l+1}\delta_{ll'},$$
    
    逐项积分 $|f|^2$，交叉项消失，
    
    $$\sigma_{\rm el}=\frac{\pi}{k^2}\sum_l(2l+1)|\eta_l-1|^2.$$
    
    纯弹性时 $\eta_l=e^{2i\delta_l}$，$|\eta_l-1|^2=4\sin^2\delta_l$，即得相移公式。
    
    **结论**：每个分波独立贡献一个复数出射振幅，截面是各分波贡献之和。$\square$

!!! abstract "定理 4.2（光学定理与总截面）"
    对中心势弹性散射，前向振幅的虚部与总截面满足**光学定理**（optical theorem）
    
    $$\sigma_{\rm tot}=\frac{4\pi}{k}\operatorname{Im}f(k,0),$$
    
    且
    
    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)(1-\operatorname{Re}\eta_l).$$

??? note "证明"
    **要证**：$\sigma_{\rm tot}=4\pi\operatorname{Im}f(k,0)/k$，并导出总截面的分波求和。
    
    **已知**：定理 4.1 的分波展开；概率守恒 $|\eta_l|\le1$；每个分波的弹性截面为 $\frac{\pi}{k^2}(2l+1)|\eta_l-1|^2$，非弹性截面为 $\frac{\pi}{k^2}(2l+1)(1-|\eta_l|^2)$。
    
    **第一步（前向振幅的虚部）**：在 $\theta=0$ 处 $P_l(1)=1$，且 $1/(2ik)=-i/(2k)$，故
    
    $$\operatorname{Im}f(k,0)=\frac{1}{2k}\sum_l(2l+1)(1-\operatorname{Re}\eta_l).$$
    
    **第二步（总截面）**：弹性与非弹性截面相加，
    
    $$\sigma_{\rm tot}=\frac{\pi}{k^2}\sum_l(2l+1)\Big(|\eta_l-1|^2+1-|\eta_l|^2\Big).$$
    
    展开 $|\eta_l-1|^2=|\eta_l|^2-2\operatorname{Re}\eta_l+1$，括号内化为 $2(1-\operatorname{Re}\eta_l)$，故
    
    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\sum_l(2l+1)(1-\operatorname{Re}\eta_l).$$
    
    **第三步（与虚部比较）**：把第一步的 $\operatorname{Im}f(k,0)$ 乘以 $4\pi/k$，正好得到第二步的求和，故光学定理成立。
    
    **结论**：总截面由前向散射振幅的虚部决定；这是概率守恒在散射理论中的直接后果。$\square$

分波分析在低能时特别有用：若 $ka\ll1$（$a$ 为相互作用程），只有 $l\lesssim ka$ 的分波被显著散射，通常只需保留 $s$ 波。高能时参与的分波增多，分波求和变慢，此时更适合用下一节的 Born 近似或程函近似。

## 5. Born 近似

如果相互作用足够弱，入射波只被轻微扭曲，那么散射态可以用未微扰平面波代替。这样散射振幅就化成势的傅里叶变换；这就是 Born 近似。它给出截面的一阶估计，也清楚显示了“高能看细节、低能看整体”的物理图像。

!!! abstract "定理 5.1（第一 Born 近似）"
    设 $V(\mathbf r)$ 为定域势，$\mathbf k$ 为入射波矢，$\mathbf k'$ 为出射波矢，动量转移 $\mathbf q=\mathbf k-\mathbf k'$。第一 Born 近似的散射振幅为
    
    $$f_B(\mathbf k',\mathbf k)=-\frac{m}{2\pi\hbar^2}\int e^{i\mathbf q\cdot\mathbf r}V(\mathbf r)\,d^3r.$$
    
    对中心势 $V(r)$，
    
    $$f_B(\theta)=-\frac{2m}{\hbar^2q}\int_0^{\infty}rV(r)\sin(qr)\,dr,\qquad q=2k\sin\frac{\theta}{2}.$$

??? note "推导"
    **目标**：从 Lippmann–Schwinger 方程的一阶迭代导出 $f_B$ 的傅里叶表示与中心势公式。
    
    **已知**：$|\psi_k^{(+)}\rangle=|\mathbf k\rangle+G_0(E+i0)V|\psi_k^{(+)}\rangle$，$G_0(E+i0)$ 的坐标表示为 $-\frac{m}{2\pi\hbar^2}\frac{e^{ik|\mathbf r-\mathbf r'|}}{|\mathbf r-\mathbf r'|}$；$E=\hbar^2k^2/(2m)$；$r\to\infty$ 时 $|\mathbf r-\mathbf r'|\simeq r-\hat{\mathbf r}\cdot\mathbf r'$。
    
    **第一步（一阶迭代）**：把 $|\psi_k^{(+)}\rangle$ 换成 $|\mathbf k\rangle$，
    
    $$\psi_k(\mathbf r)\simeq e^{i\mathbf k\cdot\mathbf r}-\frac{m}{2\pi\hbar^2}\int d^3r'\,\frac{e^{ik|\mathbf r-\mathbf r'|}}{|\mathbf r-\mathbf r'|}V(\mathbf r')e^{i\mathbf k\cdot\mathbf r'}.$$
    
    **第二步（取渐近形式）**：用 $|\mathbf r-\mathbf r'|\simeq r-\hat{\mathbf r}\cdot\mathbf r'$，
    
    $$\psi_k(\mathbf r)\sim e^{i\mathbf k\cdot\mathbf r}-\frac{m}{2\pi\hbar^2}\frac{e^{ikr}}{r}\int d^3r'\,e^{i(\mathbf k-\mathbf k')\cdot\mathbf r'}V(\mathbf r'),$$
    
    其中 $\mathbf k'=k\hat{\mathbf r}$。与定义 4.1 比较即得 $f_B$。
    
    **第三步（中心势的角积分）**：对 $V(r)$，令 $\mathbf q$ 沿 $z$ 轴，
    
    $$\int d\Omega_{\mathbf r'}e^{i\mathbf q\cdot\mathbf r'}=2\pi\int_{-1}^{1}e^{iqr'\cos\theta'}d(\cos\theta')=\frac{4\pi\sin(qr')}{qr'},$$
    
    故 $f_B=-\frac{m}{2\pi\hbar^2}\cdot\frac{4\pi}{q}\int_0^\infty r'V(r')\sin(qr')dr'$，即定理中的中心势公式。
    
    **结论**：Born 振幅是势的傅里叶变换；中心势下只依赖动量转移的大小。$\square$

Born 近似是否可靠，要看波函数在相互作用区内的扭曲是否足够小。Gottfried 给出的判据是 $|C(k)|\ll1$，其中

$$C(k)=\frac{1}{k}\int_0^{\infty}e^{ikr}\sin(kr)\,U(r)\,dr,\qquad U(r)=\frac{2m}{\hbar^2}V(r).$$

低能极限 $k\to0$ 时 $\sin(kr)\simeq kr$，判据化为 $\left|\frac{2m}{\hbar^2}\int_0^\infty rV(r)dr\right|\ll1$：势必须弱到不足以束缚一个态。高能时 $1/k$ 因子与振荡使 $|C(k)|$ 减小，Born 近似通常变好；但若势在短距离上极强（例如原子间的排斥芯），傅里叶变换可能根本不存在，Born 近似从一开始就失效。

## 例题

!!! example "例 1（四次微扰对谐振子基态的一阶修正）"
    设 $H_0=\frac{p^2}{2m}+\frac12m\omega^2x^2$，$H=H_0+\lambda x^4$（即 $H_1=x^4$）。求基态能量的一阶修正。

??? note "解答"
    由定理 1.1，$E_0^{(1)}=\langle0|x^4|0\rangle$，能量移动为 $\lambda E_0^{(1)}$。令 $x=\sqrt{\frac{\hbar}{2m\omega}}(a+a^\dagger)$，则
    
    $$x^4=\left(\frac{\hbar}{2m\omega}\right)^2(a+a^\dagger)^4.$$
    
    在 $|0\rangle$ 上只有含两个 $a$ 与两个 $a^\dagger$ 且完全收缩的项非零，收缩方式共三种，故 $\langle0|(a+a^\dagger)^4|0\rangle=3$，
    
    $$\lambda E_0^{(1)}=\frac{3\lambda\hbar^2}{4m^2\omega^2}.$$
    
    一阶能量修正只移动能级；态的一阶修正由 $|0^{(1)}\rangle$ 给出，其中会出现 $|2\rangle$、$|4\rangle$ 等分量，因此微扰后的基态不再纯是 Gaussian。

!!! example "例 2（简并子空间内无矩阵元时的二阶分裂）"
    设 $H_0=\operatorname{diag}(0,0,\Delta)$，微扰 $\lambda H_1$ 的矩阵为
    
    $$\lambda H_1=\lambda\begin{pmatrix}0&0&M\\0&0&M\\M&M&0\end{pmatrix}.$$
    
    求基态二重简并如何被解除。

??? note "解答"
    $\mathcal D=\operatorname{span}\{|1\rangle,|2\rangle\}$，$P H_1P=0$，故一阶修正为零。按定理 2.1，
    
    $$W=\lambda^2 P H_1Q\frac{1}{E_D-H_0}QH_1P=-\frac{\lambda^2M^2}{\Delta}\begin{pmatrix}1&1\\1&1\end{pmatrix}.$$
    
    本征值为 $0$ 与 $-2\lambda^2M^2/\Delta$，本征态分别为 $(|1\rangle-|2\rangle)/\sqrt2$ 与 $(|1\rangle+|2\rangle)/\sqrt2$。反对称态不与激发态耦合，能量保持 $0$；对称态被推到负能量，简并因此解除。精确解也给出一个严格为零的本征值，这是该三能级模型的特殊之处。

!!! example "例 3（Yukawa 势的 Born 截面）"
    设 $V(r)=V_0e^{-\alpha r}/r$。求 Born 近似的微分截面，并计算 $k=\alpha$ 时前向（$\theta=0$）与 $90^\circ$ 的截面之比。

??? note "解答"
    $\tilde V(q)=\int e^{i\mathbf q\cdot\mathbf r}V(r)d^3r=4\pi V_0/(q^2+\alpha^2)$，故
    
    $$f_B(\theta)=-\frac{2mV_0}{\hbar^2(q^2+\alpha^2)},\qquad \frac{d\sigma}{d\Omega}=\frac{4m^2V_0^2}{\hbar^4(q^2+\alpha^2)^2},$$
    
    其中 $q=2k\sin(\theta/2)$。当 $k=\alpha$ 时，前向 $q=0$，$90^\circ$ 时 $q^2=2\alpha^2$，故
    
    $$\frac{(d\sigma/d\Omega)_{\theta=0}}{(d\sigma/d\Omega)_{\theta=\pi/2}}=\left(\frac{2\alpha^2+\alpha^2}{\alpha^2}\right)^2=9.$$
    
    低能时 $q\ll\alpha$，截面近似各向同性；高能时 $q$ 增大，截面强烈前倾，并出现 $1/q^4$ 型的行为。

## 习题

1. 设 $H_0=\operatorname{diag}(0,\Delta)$，$V=\begin{pmatrix}0&v\\v&0\end{pmatrix}$，$\Delta>0$。求精确本征值，并用非简并微扰展开到 $v^2$ 阶，核对结果。
2. 取试探函数 $\phi_a(x)=\left(\frac{2a}{\pi}\right)^{1/4}e^{-ax^2}$ 估计一维谐振子 $H=\frac{p^2}{2m}+\frac12m\omega^2x^2$ 的基态能量；对 $a$ 极小化并说明结果。
3. 设某中心势只有 $s$ 波与 $p$ 波贡献，$\eta_0=\frac12$、$\eta_1=1$。求 $\sigma_{\rm el}$、$\sigma_{\rm tot}$ 与 $\sigma_{\rm inel}$（用 $k$ 表示）。

??? note "习题答案"
    **1.** 精确解为 $E_\pm=\frac{\Delta}{2}\pm\frac12\sqrt{\Delta^2+4v^2}$。把根号展开，
    
    $$E_-\simeq-\frac{v^2}{\Delta},\qquad E_+\simeq\Delta+\frac{v^2}{\Delta}.$$
    
    与定理 1.1 一致：非简并微扰的二阶修正为 $\pm v^2/\Delta$，符号由能级差决定，基态被推低。
    
    **2.** 对 $\phi_a$ 计算 $\langle p^2\rangle=\hbar^2a$ 与 $\langle x^2\rangle=1/(4a)$，得
    
    $$E(a)=\frac{\hbar^2a}{2m}+\frac{m\omega^2}{8a}.$$
    
    极小化 $dE/da=0$ 给出 $a=\frac{m\omega}{2\hbar}$，代回得 $E_{\min}=\frac12\hbar\omega$，恰好等于精确基态能量，因为 Gaussian 试探函数包含了谐振子基态。
    
    **3.** 由定理 4.1，
    
    $$\sigma_{\rm el}=\frac{\pi}{k^2}\Big[|\eta_0-1|^2+3|\eta_1-1|^2\Big]=\frac{\pi}{k^2}\cdot\frac14=\frac{\pi}{4k^2}.$$
    
    又由定理 4.2，
    
    $$\sigma_{\rm tot}=\frac{2\pi}{k^2}\Big[(1-\operatorname{Re}\eta_0)+3(1-\operatorname{Re}\eta_1)\Big]=\frac{\pi}{k^2}.$$
    
    故 $\sigma_{\rm inel}=\sigma_{\rm tot}-\sigma_{\rm el}=\frac{3\pi}{4k^2}$。

## 相关页面

- [形式体系与态矢量](formalism.md)：本征值问题、谱分解与 Ehrenfest 定理，是微扰论与变分法的语言基础。
- [角动量与对称性](angular-momentum.md)：分波展开的角动量量子数与球谐函数，散射振幅按 $l$ 分解的依据。
- [薛定谔方程与一维定态问题](../quantum/schrodinger.md)：方势垒与方势阱的透射、反射，可与本页的散射截面定义对照。
- [氢原子与角动量](../quantum/hydrogen.md)：库仑问题与球谐函数，微扰与变分在原子物理中的典型应用场景。
- [特殊函数](../../math/math-physics/special-functions.md)：Legendre 多项式、球谐函数与 Bessel 函数，分波展开的计算工具。
- [数学物理方法](../../math/math-physics/index.md)：分离变量、积分方程与 Green 函数，Lippmann–Schwinger 方程的数学背景。

## 教材出处

教材：*Quantum Mechanics: Fundamentals*（Gottfried & Yan，2nd ed., Springer 2003），第 3 章 §3.7（PDF p.164–179）与第 8 章 §8.1–8.3（PDF p.348–381）。第 3 章 §3.7 给出非简并与简并定态微扰、含时微扰与变分原理，其中变分原理的证明对应本节定理 3.1；第 8 章 §8.1 给出截面、分波与光学定理，§8.2 给出 Lippmann–Schwinger 方程，§8.3 给出 Born 近似及其适用条件。原书在散射部分取 $\hbar=1$，本页恢复了 $\hbar$。