# 球谐函数与转动对称性

角动量代数只给出一般**角动量**（angular momentum）$\boldsymbol J$（转动生成元，量纲为 $\hbar$）的抽象谱；要把它落到坐标空间，必须把生成元实现为作用在波函数上的微分算符 $\boldsymbol L=\boldsymbol r\times\boldsymbol p/\hbar$。本页取无量纲的 $\boldsymbol L$，从最高权方程解出共同本征函数 $Y_{lm}$，用波函数的单值性说明轨道角动量为什么只取整数 $l$，并把转动不变性落实为角动量守恒与 $2j+1$ 重简并。抽象的代数推导见[角动量代数与本征谱](angular-momentum-algebra.md)。

!!! tip "前置与后续"
    前置：[角动量代数与本征谱](angular-momentum-algebra.md) 的转动算符、升降算符与谱；球坐标与特殊函数见[数学物理方法](../../math/math-physics/index.md)与[特殊函数](../../math/math-physics/special-functions.md)。
    
    后续：[定态微扰与散射](perturbation-scattering.md) 用 $l$ 做分波展开；[对称性与守恒律](symmetry-conservation.md) 讨论宇称与选择定则；$l$ 取整数的物理实例见[氢原子与角动量](../quantum/hydrogen.md)。

## 1. 轨道角动量与球谐函数

转动不改变到原点的距离，只重新安排球面上的角向分布，因此角动量本征函数是球面上的驻波。下面在坐标表象中写出轨道角动量及其球坐标形式，并采用无量纲约定，使所有本征值都不带 $\hbar$。

!!! abstract "定义 1.1（轨道角动量与球谐函数）"
    单粒子在坐标表象中的**轨道角动量**（orbital angular momentum）取无量纲约定
    
    $$\boldsymbol L=\frac{1}{\hbar}\boldsymbol r\times\boldsymbol p=-\mathrm{i}\boldsymbol r\times\nabla,\qquad L_i=\epsilon_{ijk}x_jp_k/\hbar,$$
    
    其中 $\epsilon_{ijk}$ 为 Levi-Civita 符号（$\epsilon_{123}=1$，全反对称），$\boldsymbol r$ 为位置算符、$\boldsymbol p$ 为动量算符。对易关系与**卡西米尔算符**（Casimir operator）为
    
    $$[L_i,L_j]=\mathrm{i}\epsilon_{ijk}L_k,\qquad L^2=L_1^2+L_2^2+L_3^2.$$
    
    在球坐标中 $L_3=-\mathrm{i}\partial_\varphi$，升降算符
    
    $$L_\pm=L_1\pm\mathrm{i}L_2=e^{\pm\mathrm{i}\varphi}\left(\pm\partial_\theta+\mathrm{i}\cot\theta\,\partial_\varphi\right),\qquad L_\pm^\dagger=L_\mp.$$
    
    若 $L^2$ 与 $L_3$ 的共同本征态记为 $|lm\rangle$，本征值分别写成 $l(l+1)$ 与 $m$，则
    
    $$L^2Y_{lm}=l(l+1)Y_{lm},\qquad L_3Y_{lm}=mY_{lm},$$
    
    其中 $Y_{lm}(\theta,\varphi)=\langle\theta\varphi|lm\rangle$ 称为**球谐函数**（spherical harmonic）。取归一化 $\int|Y_{lm}|^2\,\mathrm{d}\Omega=1$（$\mathrm{d}\Omega=\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$）；整体相位在需要时按标准相位（Condon–Shortley）固定。

本征态的角向节点结构由 $l$ 标记，绕 $z$ 轴转一周的相位变化由 $m$ 标记；下一节用最高权方程定出这两个量子数的允许值。

## 2. 最高权态与整数谱

在球坐标中，$L_\pm$ 是作用在 $\theta,\varphi$ 上的一阶微分算符，所以最高权条件 $L_+Y_{ll}=0$ 是一阶方程，可以直接积分；满足它的态称为**最高权态**（highest-weight state）。代数只允许 $l$ 为整数或半整数，究竟取哪一支要由波函数的单值性决定。

!!! abstract "定理 2.1（轨道角动量的整数谱）"
    设坐标表象中的波函数是空间点的单值函数。则轨道角动量只能取非负整数
    
    $$l=0,1,2,\dots,\qquad m=-l,-l+1,\dots,l,$$
    
    即 $L^2$、$L_3$ 的本征值分别为 $l(l+1)$、$m$，且对每个 $l$ 共有 $2l+1$ 个态。最高权态为
    
    $$Y_{ll}(\theta,\varphi)=c_l(\sin\theta)^l e^{\mathrm{i}l\varphi},$$
    
    其中 $c_l$ 是归一化常数。

??? note "证明"
    **要证**：$l$ 只能取非负整数，$m=-l,-l+1,\dots,l$，且最高权态为 $Y_{ll}=c_l(\sin\theta)^l e^{\mathrm{i}l\varphi}$。
    
    **已知**：定义 1.1 的球坐标表达式 $L_\pm=e^{\pm\mathrm{i}\varphi}(\pm\partial_\theta+\mathrm{i}\cot\theta\,\partial_\varphi)$；最高权条件 $L_+Y_{ll}=0$；$L_3Y_{ll}=lY_{ll}$；波函数单值且在球面上平方可积；$[L^2,L_\pm]=0$，$[L_3,L_\pm]=\pm L_\pm$，$L_\pm^\dagger=L_\mp$。
    
    **第一步（解最高权方程）**：$L_+Y_{ll}=0$ 即
    
    $$\left(\partial_\theta+\mathrm{i}\cot\theta\,\partial_\varphi\right)Y_{ll}=0.$$
    
    令 $Y_{ll}=f(\theta)e^{\mathrm{i}l\varphi}$，代入得 $f'(\theta)-l\cot\theta\,f(\theta)=0$，故 $f(\theta)=c_l(\sin\theta)^l$。
    
    **第二步（单值性与正则性）**：绕 $z$ 轴转 $2\pi$ 时 $e^{\mathrm{i}l\varphi}\to e^{2\pi\mathrm{i}l}e^{\mathrm{i}l\varphi}$，单值性要求 $e^{2\pi\mathrm{i}l}=1$，故 $l$ 为整数；$Y_{ll}$ 在 $\theta=0,\pi$ 处须平方可积，要求 $l\ge0$。因此 $l=0,1,2,\dots$。
    
    **第三步（降梯子）**：由 $[L_3,L_\pm]=\pm L_\pm$，$L_-$ 每次把 $m$ 减 $1$。由 $L_-L_+=L_1^2+L_2^2-L_3$ 得 $L^2=L_-L_++L_3^2+L_3$，结合 $L_+Y_{ll}=0$ 得 $L^2Y_{ll}=l(l+1)Y_{ll}$；又由 $L_\pm^\dagger=L_\mp$，
    
    $$\|L_-|lm\rangle\|^2=\langle lm|L_+L_-|lm\rangle=l(l+1)-m(m-1),$$
    
    它在 $m=-l$ 处为零，而在 $m>-l$ 上为正，故从 $m=l$ 反复下降得到 $m=-l,-l+1,\dots,l$，共 $2l+1$ 个态。
    
    **结论**：$l$ 只能是非负整数，$m=-l,\dots,l$，且最高权态为 $c_l(\sin\theta)^le^{\mathrm{i}l\varphi}$。$\square$

最高权态在 $l>0$ 时于 $\theta=0,\pi$ 为零；$l=0$ 时 $Y_{00}=1/\sqrt{4\pi}$ 是常数，对应转动标量。$l=1$ 的三个球谐函数与 $(x,y,z)/r$ 的线性组合相同，说明三维矢量按 $j=1$ 的转动表示变换；例 2 将核对这一点。

## 3. 单值性与 $2\pi$ 转动

代数谱只把 $j$ 限制为整数或半整数；实现到空间波函数上时还有一条几何要求：绕轴转 $2\pi$ 后各点回到原位，单值波函数也必须回到自身。转动算符在两种 $j$ 上给出的符号不同，正好把半整数分支挡在轨道角动量之外。

记 $J^2=J_1^2+J_2^2+J_3^2$，$|jm\rangle$ 为 $J^2,J_3$ 的共同本征态，$J^2|jm\rangle=\hbar^2j(j+1)|jm\rangle$、$J_3|jm\rangle=\hbar m|jm\rangle$。对只有轨道自由度的系统，$\boldsymbol J=\hbar\boldsymbol L$，于是 $Y_{lm}$ 就是 $|lm\rangle$ 的坐标表示。

!!! abstract "命题 3.1（$2\pi$ 转动与单值性）"
    设 $D_z(\varphi)=\exp(-\mathrm{i}\varphi J_3/\hbar)$，其中 $J_3=J_z$ 是绕 $z$ 轴的角动量分量。在共同本征态 $|jm\rangle$ 上
    
    $$D_z(2\pi)|jm\rangle=(-1)^{2j}|jm\rangle,$$
    
    即整数 $j$ 给出 $+1$，半整数 $j$ 给出 $-1$。因此以空间波函数 $Y_{lm}$ 描述的自由度只能承载整数角动量。

??? note "证明"
    **要证**：$D_z(2\pi)|jm\rangle=(-1)^{2j}|jm\rangle$，并说明单值性排除半整数轨道角动量。
    
    **已知**：$D_z(\varphi)=e^{-\mathrm{i}\varphi J_3/\hbar}$（[角动量代数与本征谱](angular-momentum-algebra.md)的定义 1.1）；$J_3|jm\rangle=\hbar m|jm\rangle$，$m-j\in\mathbb Z$（同页定理 4.1）；$Y_{lm}=\langle\theta\varphi|lm\rangle$ 单值，且由定理 2.1 的构造其 $\varphi$ 依赖为 $e^{\mathrm{i}m\varphi}$。
    
    **第一步（本征基上的取值）**：$D_z(2\pi)|jm\rangle=e^{-2\pi\mathrm{i}J_3/\hbar}|jm\rangle=e^{-2\pi\mathrm{i}m}|jm\rangle$，而
    
    $$e^{-2\pi\mathrm{i}m}=(-1)^{2m}.$$
    
    **第二步（换成 $j$）**：$m$ 与 $j$ 相差整数，故 $2m$ 与 $2j$ 相差偶数，$(-1)^{2m}=(-1)^{2j}$：$j$ 为整数时取 $+1$，半整数时取 $-1$。
    
    **第三步（单值性）**：绕 $z$ 轴转 $2\pi$ 时 $Y_{lm}\to e^{2\pi\mathrm{i}m}Y_{lm}$；单值性要求 $e^{2\pi\mathrm{i}m}=1$，故 $m$ 为整数，于是 $l$ 也是整数。若 $l$ 为半整数，则 $D_z(2\pi)Y_{ll}=(-1)^{2l}Y_{ll}=-Y_{ll}$，与单值性矛盾。
    
    **结论**：$2\pi$ 转动的符号区分整数与半整数表示，空间波函数的单值性选出整数分支。$\square$

**自旋**（spin）不受这条限制：它是内部自由度，没有 $(\theta,\varphi)$ 这套坐标，$j$ 取半整数的态照样存在。$2\pi$ 转动的负号只影响半整数与整数角动量态之间的相干叠加，而可观测过程不会把两个扇区相干地连起来（**超选择规则**，superselection rule）；例 1 以 $j=\frac12$ 核对。

## 4. 转动对称变换与算符分类

对称性在量子力学里比经典力学更强：它不仅给出守恒量，还固定算符在转动下的变换方式与跃迁的**选择定则**（selection rule）。以下用 $H$ 记系统的哈密顿量；先把「什么算是对称变换」以及算符按转动如何分类写成定义。

!!! abstract "定义 4.1（对称变换、标量算符与矢量算符）"
    若幺正算符 $U$ 保持所有概率 $|\langle\phi|\psi\rangle|^2$ 不变，称 $U$ 为一个**对称变换**（symmetry transformation）；可观测量按 $A\mapsto U^\dagger AU$ 变换。设 $\boldsymbol J$ 为一般角动量，若 $[A,J_i]=0$ 对 $i=1,2,3$ 都成立，称 $A$ 为转动**标量**（scalar operator）；若三个算符 $V_i$ 满足
    
    $$[V_i,J_j]=\mathrm{i}\hbar\epsilon_{ijk}V_k,$$
    
    称 $\boldsymbol V$ 为**矢量算符**（vector operator）。对无量纲的 $\boldsymbol L$，把 $\boldsymbol J$ 换成 $\boldsymbol L$、$\hbar$ 换成 $1$。

标量算符与所有 $J_i$ 对易，因而可与 $J^2,J_3$ 同时对角化；矢量算符则按上面的对易关系与 $J_i$ 联系，转动把三个分量混合。例如位置 $\boldsymbol r$ 是矢量算符，而 $L^2$ 是标量算符。

!!! abstract "定理 4.1（连续对称性给出守恒量）"
    设单参数幺正变换 $U(\alpha)=e^{-\mathrm{i}\alpha G/\hbar}$ 是 $H$ 的对称变换，即 $U^\dagger(\alpha)HU(\alpha)=H$ 对一切 $\alpha$ 成立，其中 $G$ 厄米且不显含时间。则 $[G,H]=0$，$G$ 的期望值不随时间改变；对有限维系统或离散谱，$G$ 与 $H$ 可同时对角化。

??? note "证明"
    **要证**：$[G,H]=0$，$\frac{\mathrm{d}}{\mathrm{d}t}\langle G\rangle=0$，且在离散谱情形 $G,H$ 可同时对角化。
    
    **已知**：$G$ 厄米且不显含时间；$U(\alpha)=e^{-\mathrm{i}\alpha G/\hbar}$；$U^\dagger(\alpha)HU(\alpha)=H$；[形式体系与态矢量](formalism.md) 的定理 5.1（Ehrenfest 定理）。
    
    **第一步（无穷小形式）**：取 $\alpha$ 为无穷小量，$U=I-\frac{\mathrm{i}\alpha}{\hbar}G+O(\alpha^2)$（$I$ 为单位算符），代入 $U^\dagger HU=H$ 并保留一阶项：
    
    $$H+\frac{\mathrm{i}\alpha}{\hbar}[G,H]+O(\alpha^2)=H,$$
    
    故 $[G,H]=0$。
    
    **第二步（守恒）**：由 Ehrenfest 定理，
    
    $$\frac{\mathrm{d}}{\mathrm{d}t}\langle G\rangle=\frac{1}{\mathrm{i}\hbar}\langle[G,H]\rangle+\left\langle\frac{\partial G}{\partial t}\right\rangle=0,$$
    
    因为 $[G,H]=0$ 且 $G$ 不显含时间。
    
    **第三步（同时对角化）**：在有限维空间或离散谱上，$[G,H]=0$ 的两个厄米算符存在共同本征基，故可选 $H$ 的本征态同时是 $G$ 的本征态，$G$ 的本征值就是好量子数。
    
    **结论**：连续对称性的生成元与哈密顿量对易，因而守恒并可用于标记能级。$\square$

这条定理把几何对称性翻译成 $[J_i,H]=0$；若 $G$ 显含时间，则第二步中还要保留 $\langle\partial_tG\rangle$。反过来，若 $[G,H]\ne0$，相应的对称性不成立，$G$ 不再是守恒量。下一节取 $G=J_1,J_2,J_3$，把转动不变性落实到谱上。

## 5. 转动不变性与多重态

把定理 4.1 用到转动上：若 $H$ 在绕三个轴的转动下不变，则三个生成元 $J_i$ 都与 $H$ 对易，$J^2$ 与 $J_3$ 也成为守恒量。于是能级按 $j$ 与 $m$ 分类，而给定 $j$ 的 $2j+1$ 个态必然简并。

!!! abstract "定理 5.1（转动不变性与角动量守恒）"
    若 $[H,J_i]=0$ 对 $i=1,2,3$ 都成立，则 $[H,J^2]=[H,J_3]=0$，$J^2$ 与 $J_3$ 都是守恒量。$H$ 的本征态可按 $|E,j,m\rangle$ 分类；对离散能级 $E$ 与固定的 $j$，$m=-j,\dots,j$ 的 $2j+1$ 个态具有相同能量，构成一个 $2j+1$ 重**多重态**（multiplet）。

??? note "证明"
    **要证**：$[H,J^2]=[H,J_3]=0$，$J^2,J_3$ 守恒，且固定 $j$ 的 $2j+1$ 个态简并。
    
    **已知**：$[H,J_i]=0$（$i=1,2,3$）；$J^2=J_1^2+J_2^2+J_3^2$；$[J^2,J_3]=0$、$[J_3,J_\pm]=\pm\hbar J_\pm$（[角动量代数与本征谱](angular-momentum-algebra.md)的命题 3.1）；定理 4.1；$J_\pm=J_1\pm\mathrm{i}J_2$。
    
    **第一步（$J^2$ 与 $J_3$ 守恒）**：由乘积法则，
    
    $$[H,J^2]=\sum_{i=1}^3\left(J_i[H,J_i]+[H,J_i]J_i\right)=0,$$
    
    而 $[H,J_3]=0$ 是假设。由定理 4.1，$J^2$ 与 $J_3$ 的期望值不随时间改变。
    
    **第二步（分类）**：$H,J^2,J_3$ 两两对易，故有共同本征基 $|E,j,m\rangle$，其中 $E$ 为 $H$ 的本征值。固定 $E,j$ 后，$m=-j,\dots,j$ 共 $2j+1$ 个态。
    
    **第三步（简并）**：$[H,J_\pm]=0$，所以 $J_\pm$ 只把 $m$ 改变 $\pm1$ 而不改变 $H$ 的本征值；由[角动量代数与本征谱](angular-momentum-algebra.md) 的定理 4.1，它在 $m=-j,\dots,j$ 之间逐级连接。因此这 $2j+1$ 个态具有同一能量 $E$，构成 $2j+1$ 重多重态。
    
    **结论**：转动不变的哈密顿量可用 $j,m$ 标记能级，角动量守恒与能级简并是同一对称性的两面。$\square$

这里的简并是转动对称性强制的结果，不依赖 $H$ 的具体形式；若加入破坏转动不变性的项（如晶体场），$2j+1$ 重简并解除或部分解除。另一方面，氢原子中同一 $n$ 不同 $l$ 的简并还包含库仑势的额外动力学对称性，不能全部归因于转动不变性。

## 6. 球谐函数的宇称与选择定则

除转动外，空间反演也保持距离；它在原子与散射问题中给球谐函数再添一个标记。定义**宇称算子**（parity operator）$P$ 为 $P\psi(\boldsymbol r)=\psi(-\boldsymbol r)$；在球坐标中它把 $(\theta,\varphi)$ 送到 $(\pi-\theta,\varphi+\pi)$。

!!! abstract "命题 6.1（球谐函数的宇称）"
    设 $P$ 为空间反演算符。对 $Y_{lm}$（$l=0,1,2,\dots$，$m=-l,\dots,l$）有
    
    $$PY_{lm}=(-1)^lY_{lm},$$
    
    即 $Y_{lm}(\pi-\theta,\varphi+\pi)=(-1)^lY_{lm}(\theta,\varphi)$。

??? note "证明"
    **要证**：$PY_{lm}=(-1)^lY_{lm}$ 对所有 $m=-l,\dots,l$ 成立。
    
    **已知**：$PY_{lm}(\theta,\varphi)=Y_{lm}(\pi-\theta,\varphi+\pi)$；$Y_{ll}=c_l(\sin\theta)^le^{\mathrm{i}l\varphi}$（定理 2.1）；$R(-\boldsymbol r)=-R\boldsymbol r$ 表明 $P$ 与任意转动 $R$ 可交换；$L_-$ 把 $m$ 降 $1$（第 2 节），且 $L_-Y_{lm}=c_{lm}Y_{l,m-1}$、$m>-l$ 时 $c_{lm}\ne0$。
    
    **第一步（最高权态的宇称）**：$P$ 把 $(\theta,\varphi)$ 送到 $(\pi-\theta,\varphi+\pi)$，而 $\sin(\pi-\theta)=\sin\theta$、$e^{\mathrm{i}l(\varphi+\pi)}=(-1)^le^{\mathrm{i}l\varphi}$，故 $PY_{ll}=(-1)^lY_{ll}$。
    
    **第二步（与转动生成元对易）**：$P$ 与任意转动可交换，故 $[P,L_i]=0$，从而 $[P,L_\pm]=[P,L^2]=0$；$P$ 因而把给定 $l$ 的阶梯映回同一 $l$ 子空间。
    
    **第三步（降到其余 $m$）**：由 $[P,L_-]=0$，$P(L_-Y_{lm})=L_-(PY_{lm})$。又 $L_-Y_{lm}=c_{lm}Y_{l,m-1}$ 且 $c_{lm}\ne0$，若 $PY_{lm}=(-1)^lY_{lm}$，则
    
    $$PY_{l,m-1}=\frac{1}{c_{lm}}P(L_-Y_{lm})=\frac{1}{c_{lm}}L_-(PY_{lm})=(-1)^lY_{l,m-1}.$$
    
    从 $m=l$ 出发归纳即得全部 $m$。
    
    **结论**：$Y_{lm}$ 是反演的本征函数，宇称为 $(-1)^l$。$\square$

因此给定 $l$ 的所有 $Y_{lm}$ 具有相同宇称 $(-1)^l$：偶数 $l$ 为偶宇称，奇数 $l$ 为奇宇称。这一事实连同 $L_3$ 给出的磁量子数，是原子跃迁与散射分波中宇称选择定则的角向基础；一般论证见[对称性与守恒律](symmetry-conservation.md)。

## 例题

!!! example "例 1（自旋 $\frac12$ 的 $2\pi$ 转动）"
    设粒子的自旋为 $s=\frac12$，$\boldsymbol S$ 为自旋角动量，$S_z$ 的本征态记为 $|\pm\rangle$，$S_x$ 的本征态为
    
    $$|+_x\rangle=\frac{1}{\sqrt2}\big(|+\rangle+|-\rangle\big).$$
    
    计算 $D_z(2\pi)$ 作用在 $|+_x\rangle$ 上的结果，并说明为什么这个负号观测不到。

??? note "解答"
    $D_z(\varphi)=e^{-\mathrm{i}\varphi S_z/\hbar}$，在 $|\pm\rangle$ 上分别给出 $e^{\mp\mathrm{i}\varphi/2}$。因此
    
    $$D_z(\varphi)|+_x\rangle=\frac{1}{\sqrt2}\big(e^{-\mathrm{i}\varphi/2}|+\rangle+e^{\mathrm{i}\varphi/2}|-\rangle\big).$$
    
    取 $\varphi=2\pi$，两个系数都变成 $-1$，即 $D_z(2\pi)|+_x\rangle=-|+_x\rangle$，与命题 3.1 的 $j=\frac12$ 情形一致。任何概率或期望值只含 $|\cdot|^2$ 或双线性组合，整体负号不进入可观测量；只有把自旋 $\frac12$ 态与整数角动量态相干叠加时该相位差才会影响干涉，而这种叠加被超选择规则禁止（局域可观测量不连接两个扇区）。

!!! example "例 2（$l=1$ 的三个球谐与直角坐标）"
    取 $l=1$ 的最高权态 $Y_{11}=c_1\sin\theta\,e^{\mathrm{i}\varphi}$，其中 $c_1$ 待定。(1) 用归一化定出 $|c_1|$ 并按标准相位确定 $c_1$ 的符号；(2) 用 $L_-$ 求出 $Y_{10}$ 与 $Y_{1,-1}$；(3) 说明这三个球谐函数张成的空间与 $(x,y,z)/r$ 张成的空间相同。

??? note "解答"
    **（1）** 归一化条件给出
    
    $$\int|Y_{11}|^2\,\mathrm{d}\Omega=|c_1|^2\int_0^{2\pi}\mathrm{d}\varphi\int_0^\pi\sin^3\theta\,\mathrm{d}\theta=|c_1|^2\frac{8\pi}{3}=1,$$
    
    故 $|c_1|=\sqrt{3/(8\pi)}$；标准相位取 $c_1=-\sqrt{3/(8\pi)}$，即 $Y_{11}=-\sqrt{3/(8\pi)}\sin\theta\,e^{\mathrm{i}\varphi}$。
    
    **（2）** 取球坐标下的降算符 $L_-=e^{-\mathrm{i}\varphi}(-\partial_\theta+\mathrm{i}\cot\theta\,\partial_\varphi)$，计算得
    
    $$L_-Y_{11}=\sqrt{\frac{3}{2\pi}}\cos\theta=\sqrt2\,Y_{10},$$
    
    故 $Y_{10}=\sqrt{3/(4\pi)}\cos\theta$；再作用一次得
    
    $$L_-Y_{10}=\sqrt{\frac{3}{4\pi}}\sin\theta\,e^{-\mathrm{i}\varphi}=\sqrt2\,Y_{1,-1},$$
    
    即 $Y_{1,-1}=\sqrt{3/(8\pi)}\sin\theta\,e^{-\mathrm{i}\varphi}$。
    
    **（3）** 由 $x\pm\mathrm{i}y=r\sin\theta\,e^{\pm\mathrm{i}\varphi}$、$z=r\cos\theta$，
    
    $$Y_{1,\pm1}=\mp\sqrt{\frac{3}{8\pi}}\frac{x\pm\mathrm{i}y}{r},\qquad Y_{10}=\sqrt{\frac{3}{4\pi}}\frac{z}{r}.$$
    
    三者张成的空间就是 $(x,y,z)/r$ 张成的三维空间；它们满足 $L^2Y_{1m}=2Y_{1m}$、$L_3Y_{1m}=mY_{1m}$，与定理 2.1 的 $l=1$ 谱一致。这说明 $l=1$ 的球谐空间按三维矢量表示变换，与定义 4.1 的矢量算符条件相容。

## 习题

1. 由 $\partial_\varphi=x\partial_y-y\partial_x$ 与 $\boldsymbol L=\boldsymbol r\times\boldsymbol p/\hbar$ 证明 $L_3=-\mathrm{i}\partial_\varphi$，求出 $L_3$ 的本征函数，并说明单值性怎样把 $m$ 限制为整数。

2. 设粒子的自旋为 $s=\frac12$，$\boldsymbol S$ 为自旋角动量，$\boldsymbol J=\hbar\boldsymbol L+\boldsymbol S$ 为总角动量。取 $H=H_0+\lambda\boldsymbol L\cdot\boldsymbol S$，其中 $H_0$ 只依赖轨道坐标且转动不变（故 $[H_0,L_i]=[H_0,S_i]=0$），$\lambda\ne0$。证明 $[H,\boldsymbol J]=0$，而在 $l\ge1$ 的子空间上 $[H,L_3]\ne0$；指出好量子数。

??? note "习题答案"
    **1.** 把 $L_3=(xp_y-yp_x)/\hbar$ 中的 $p_y=-\mathrm{i}\hbar\partial_y$、$p_x=-\mathrm{i}\hbar\partial_x$ 代入得 $L_3=-\mathrm{i}(x\partial_y-y\partial_x)=-\mathrm{i}\partial_\varphi$。本征方程 $-\mathrm{i}\partial_\varphi\Phi=m\Phi$ 的解为 $\Phi=f(\theta)e^{\mathrm{i}m\varphi}$；单值性 $\Phi(\varphi+2\pi)=\Phi(\varphi)$ 要求 $e^{2\pi\mathrm{i}m}=1$，故 $m$ 为整数。这是定理 2.1 与命题 3.1 中整数谱的最直接来源。
    
    **2.** 因为 $\boldsymbol L,\boldsymbol S$ 都是矢量算符，$[J_i,L_j]=\mathrm{i}\hbar\epsilon_{ijk}L_k$、$[J_i,S_j]=\mathrm{i}\hbar\epsilon_{ijk}S_k$，故
    
    $$[J_i,\boldsymbol L\cdot\boldsymbol S]=[J_i,L_j]S_j+L_j[J_i,S_j]=0.$$
    
    其中两项交换哑指标 $j\leftrightarrow k$ 后相消；再由 $[H_0,J_i]=0$ 得 $[H,J_i]=0$，即总角动量守恒。但对 $l\ge1$，
    
    $$[L_3,\boldsymbol L\cdot\boldsymbol S]=\mathrm{i}(L_yS_x-L_xS_y)\ne0$$
    
    （例如在 $|1,0\rangle\otimes|+\rangle$ 上非零），而 $[H_0,L_3]=0$、$\lambda\ne0$，故 $[H,L_3]\ne0$；同理 $[H,S_z]\ne0$，所以 $L_3,S_z$ 各自都不是好量子数。好量子数为 $E,L^2,S^2,J^2,J_3$，对应 $l,s=\frac12,j,m$；只有总角动量的三个分量都守恒。

## 相关页面

- 概览：[角动量与对称性](angular-momentum.md)——本页所在的三页总览。
- 前置：[角动量代数与本征谱](angular-momentum-algebra.md)——转动算符、升降算符、谱与矩阵元。
- 下一个主题：[角动量相加与 Clebsch–Gordan 系数](angular-momentum-coupling.md)——两个球谐函数的耦合与 CG 系数。
- 入门图像：[氢原子与角动量](../quantum/hydrogen.md)——库仑势中 $l$ 与 $m$ 的物理实例。
- 数学工具：[特殊函数](../../math/math-physics/special-functions.md)——球谐函数与 Legendre 多项式。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
