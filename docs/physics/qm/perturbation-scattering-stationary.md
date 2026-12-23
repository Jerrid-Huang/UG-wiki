# 定态微扰：非简并与简并

绝大多数哈密顿量无法精确求解。微扰论（perturbation theory）把哈密顿量拆成可解部分与小修正，再把能量与本征态按小参数逐阶展开：能级互不相同时，微扰只移动能级并混入其他态；能级简并（degeneracy）时，必须先在一个简并子空间内挑出正确的零级态。本页给出两种情形的一阶、二阶公式与折叠推导，以及展开失效的判据和极限。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 的本征值问题、正交归一基与封闭关系；[对称性与守恒律](symmetry-conservation.md) 的对称性与简并来源。

    后续：[变分法](perturbation-scattering-variational.md) 给出不依赖小参数的能级上界；[散射截面与分波分析](perturbation-scattering-cross-section.md) 把同一类矩阵元推广到连续谱。

## 1. 可解部分与小修正

微扰论的起点是一个能精确求解的哈密顿量 $H_0$。把其余部分记作 $\lambda H_1$，总哈密顿量为 $H=H_0+\lambda H_1$，再要求 $\lambda$ 足够小，使微扰后的本征值与本征态可按 $\lambda$ 的幂逐阶求出。这里的 $\lambda$ 只记录展开的阶数；真正的物理小量是微扰矩阵元与未微扰能级间隔之比。本页处理 $H_1$ 不显含时间的定态微扰，含时跃迁见[含时微扰与量子跃迁](time-dependent-perturbation.md)。

!!! abstract "定义 1.1（定态微扰的设置）"
    设 $H=H_0+\lambda H_1$，$H_0$ 与 $H_1$ 厄米，$\lambda\in\mathbb R$；$H_0$ 的离散谱非简并，$H_0|n\rangle=E_n^{(0)}|n\rangle$，$\{|n\rangle\}$ 取正交归一完备基。把微扰后的本征态与本征值按 $\lambda$ 展开：

    $$|\psi_n\rangle=|n\rangle+\lambda|n^{(1)}\rangle+\lambda^2|n^{(2)}\rangle+\cdots,\qquad E_n=E_n^{(0)}+\lambda E_n^{(1)}+\lambda^2E_n^{(2)}+\cdots.$$

    取中间归一化 $\langle n|n^{(k)}\rangle=0$（$k\ge1$），使各阶态修正只含 $|n\rangle$ 以外的分量。

中间归一化把各阶修正固定在 $|n\rangle$ 的正交补内；少了这个约定，$|n^{(1)}\rangle$ 可以加上任意倍数的 $|n\rangle$ 而不改变本征方程，$E_n^{(1)}$ 也不受影响。

## 2. 非简并微扰的逐阶公式

当 $H_0$ 的能级互不相同，波函数修正的分母不为零，按 $\lambda$ 的同幂次比较即可逐阶求解。

!!! abstract "定理 2.1（非简并微扰的一阶与二阶公式）"
    在定义 1.1 的设置下，各阶系数为

    $$E_n^{(1)}=\langle n|H_1|n\rangle,\qquad E_n^{(2)}=\sum_{m\ne n}\frac{|\langle m|H_1|n\rangle|^2}{E_n^{(0)}-E_m^{(0)}},$$

    $$|n^{(1)}\rangle=\sum_{m\ne n}\frac{\langle m|H_1|n\rangle}{E_n^{(0)}-E_m^{(0)}}|m\rangle.$$

    截断到 $O(\lambda^2)$ 时，$E_n\simeq E_n^{(0)}+\lambda E_n^{(1)}+\lambda^2E_n^{(2)}$、$|\psi_n\rangle\simeq|n\rangle+\lambda|n^{(1)}\rangle$，能量与态的误差分别为 $O(\lambda^3)$ 与 $O(\lambda^2)$。

??? note "推导"
    **要证**：由 $(H_0+\lambda H_1)|\psi_n\rangle=E_n|\psi_n\rangle$ 逐阶解出 $E_n^{(1)}$、$E_n^{(2)}$ 与 $|n^{(1)}\rangle$。

    **已知**：定义 1.1 的展开与中间归一化；$\{|n\rangle\}$ 为完备正交归一基；$\lambda$ 的同幂次系数相等。

    **第一步（一阶方程）**：代入本征方程，零阶即未微扰方程，$O(\lambda)$ 项为

    $$(H_0-E_n^{(0)})|n^{(1)}\rangle+(H_1-E_n^{(1)})|n\rangle=0.$$

    左乘 $\langle n|$，第一项因 $\langle n|(H_0-E_n^{(0)})=0$ 而消失，得 $E_n^{(1)}=\langle n|H_1|n\rangle$。

    **第二步（一阶态系数）**：对 $m\ne n$ 左乘 $\langle m|$，

    $$(E_m^{(0)}-E_n^{(0)})\langle m|n^{(1)}\rangle+\langle m|H_1|n\rangle=0,$$

    故 $\langle m|n^{(1)}\rangle=\langle m|H_1|n\rangle/(E_n^{(0)}-E_m^{(0)})$；再由 $\langle n|n^{(1)}\rangle=0$ 得 $|n^{(1)}\rangle$ 的展开式。

    **第三步（二阶能量）**：$O(\lambda^2)$ 项为

    $$(H_0-E_n^{(0)})|n^{(2)}\rangle+(H_1-E_n^{(1)})|n^{(1)}\rangle-E_n^{(2)}|n\rangle=0.$$

    左乘 $\langle n|$，第一项消失，得

    $$E_n^{(2)}=\langle n|H_1|n^{(1)}\rangle=\sum_{m\ne n}\frac{|\langle m|H_1|n\rangle|^2}{E_n^{(0)}-E_m^{(0)}}.$$

    **结论**：一阶能移是 $H_1$ 在 $|n\rangle$ 上的期望值，二阶能移是耦合模方除以能级差，一阶态由其余态的混合给出。$\square$

求和遍及 $H_0$ 的全部本征态：离散谱用求和，连续谱用积分；若 $H_1$ 把束缚态耦合到连续谱，对应部分也计入二阶修正。

二阶修正的符号可直接读出：对基态每个分母都小于零，故 $E_0^{(2)}\le0$，二阶修正只把基态推低；一般能级的求和同时含向上与向下耦合，两项符号相反。

一阶能移只由 $H_1$ 的对角元决定，非对角元进入 $|n^{(1)}\rangle$ 与二阶能移；若 $H_1$ 的对角元全为零，一阶修正为零，必须看二阶或转入简并处理。

## 3. 简并子空间与一阶分裂

若 $H_0$ 在 $E_D$ 处有 $d$ 重简并，则该子空间内任意组合都是零级本征态，而定理 2.1 的分母会碰到零。此时应先在一个有限维子空间内把微扰对角化，用它确定正确的零级基。

!!! abstract "定义 3.1（简并子空间与投影算子）"
    设 $H_0$ 在能量 $E_D$ 上有 $d$ 重简并子空间 $\mathcal D$，其正交归一基为 $\{|\alpha\rangle\}_{\alpha=1}^d$。记 $P=\sum_\alpha|\alpha\rangle\langle\alpha|$ 为到 $\mathcal D$ 的投影算子（projection operator），$Q=I-P$，$I$ 为单位算符；$\mathcal D$ 外的本征态记 $|\mu\rangle$、能量 $E_\mu$。设外部能级与 $\mathcal D$ 的间隔满足

    $$|E_D-E_\mu|\gg|\lambda\langle\mu|H_1|\alpha\rangle|$$

    对所有 $|\mu\rangle\notin\mathcal D$。在该基下，$PH_1P$ 是 $\mathcal D$ 内的有限维矩阵，矩阵元为 $\langle\alpha|H_1|\beta\rangle$。

间隔远大于耦合是把 $\mathcal D$ 外分量当作小量消去的前提；若某个外部能级也落在同一间隔内，应把它并入 $\mathcal D$。

!!! abstract "定理 3.1（简并子空间的一阶分裂）"
    在定义 3.1 的设置下，按 $\lambda$ 展开

    $$E=E_D+\lambda E^{(1)}+\cdots,\qquad |\psi\rangle=|\psi^{(0)}\rangle+\lambda|\psi^{(1)}\rangle+\cdots,\quad |\psi^{(0)}\rangle\in\mathcal D.$$

    则零级态满足

    $$PH_1P|\psi^{(0)}\rangle=E^{(1)}|\psi^{(0)}\rangle.$$

    因此 $|\psi^{(0)}\rangle$ 是 $PH_1P$ 在 $\mathcal D$ 内的本征矢，$E^{(1)}$ 为其本征值；本征值互异时，$d$ 重简并在一阶被解除。把 $|\psi^{(0)}\rangle$ 在基 $\{|\alpha\rangle\}$ 中写成 $\sum_\alpha c_\alpha|\alpha\rangle$。

??? note "推导"
    **要证**：$|\psi^{(0)}\rangle$ 是 $PH_1P$ 的本征矢，本征值 $E^{(1)}$ 即一阶能量移动。

    **已知**：定义 3.1 的 $\mathcal D,P,Q$；$H_0|\psi^{(0)}\rangle=E_D|\psi^{(0)}\rangle$；$H=H_0+\lambda H_1$；按 $\lambda$ 同幂次比较。

    **第一步（一阶方程）**：零阶已满足；$O(\lambda)$ 项为

    $$(H_0-E_D)|\psi^{(1)}\rangle+(H_1-E^{(1)})|\psi^{(0)}\rangle=0.$$

    **第二步（投影到简并子空间）**：左乘 $P$。因 $PH_0=E_DP$，第一项 $P(H_0-E_D)|\psi^{(1)}\rangle=0$；剩下的项给出 $P(H_1-E^{(1)})|\psi^{(0)}\rangle=0$。由 $|\psi^{(0)}\rangle\in\mathcal D$ 得 $PH_1P|\psi^{(0)}\rangle=E^{(1)}|\psi^{(0)}\rangle$。

    **第三步（有限维对角化）**：在基 $\{|\alpha\rangle\}$ 中，上式即 $\sum_\beta\langle\alpha|H_1|\beta\rangle c_\beta=E^{(1)}c_\alpha$。厄米矩阵 $PH_1P$ 有 $d$ 个实本征值；本征值互异时其本征矢给出正确的零级基。

    **结论**：简并子空间先对角化 $PH_1P$，其一阶本征值给能级分裂、本征矢给零级态。$\square$

实际计算由久期方程（secular equation）$\det(PH_1P-E^{(1)}I)=0$ 给出一阶移动，零级态是 $PH_1P$ 的本征矢。若 $PH_1P=0$（或它在 $\mathcal D$ 内正比于单位矩阵），一阶不解除简并，必须保留 $\mathcal D$ 外的耦合。

## 4. 有效矩阵与二阶分裂

当 $PH_1P$ 在 $\mathcal D$ 内没有不同本征值时，一阶分裂为零。把 $\mathcal D$ 外的分量消去，外部耦合在 $\mathcal D$ 内留下一个二阶矩阵，简并分裂便归结为有限维本征问题。

!!! abstract "定理 4.1（简并子空间的有效矩阵）"
    在定义 3.1 的设置下，记 $\Delta E=E-E_D$，并把 $\mathcal D$ 内的分量写成 $P|\psi\rangle=\sum_\alpha c_\alpha|\alpha\rangle$。到 $O(\lambda^2)$，简并子空间内的能量移动是有效矩阵

    $$W_{\alpha\beta}=\lambda\langle\alpha|H_1|\beta\rangle+\lambda^2\sum_{\mu\notin\mathcal D}\frac{\langle\alpha|H_1|\mu\rangle\langle\mu|H_1|\beta\rangle}{E_D-E_\mu}$$

    的本征值，对应的本征矢给出正确的零级态。特别地，$PH_1P=0$ 时 $W=O(\lambda^2)$，分裂全部来自 $\mathcal D$ 外的耦合。

??? note "推导"
    **要证**：消去 $\mathcal D$ 外分量后，$\mathcal D$ 内的方程化为 $Wc=\Delta Ec$，矩阵元如上。

    **已知**：定义 3.1 的 $P,Q,\mathcal D$；$H_0|\alpha\rangle=E_D|\alpha\rangle$、$H_0|\mu\rangle=E_\mu|\mu\rangle$；保留到 $O(\lambda^2)$ 的投影方程。

    **第一步（分解本征方程）**：写 $|\psi\rangle=P|\psi\rangle+Q|\psi\rangle$，并把本征方程分别投影到 $\mathcal D$ 与 $Q$ 空间：

    $$(E_D-E)P|\psi\rangle+\lambda PH_1P|\psi\rangle+\lambda PH_1Q|\psi\rangle=0,$$

    $$(E_\mu-E)\langle\mu|\psi\rangle+\lambda\langle\mu|H_1P|\psi\rangle+\lambda\langle\mu|H_1Q|\psi\rangle=0.$$

    **第二步（解出外部分量）**：在第二式中略去 $O(\lambda^2)$ 的 $QH_1Q$ 项并用 $E\simeq E_D$，得 $\langle\mu|\psi\rangle\simeq\lambda\langle\mu|H_1P|\psi\rangle/(E_D-E_\mu)$。代回第一式，

    $$\big[\lambda PH_1P+\lambda^2PH_1Q(E_D-H_0)^{-1}QH_1P\big]P|\psi\rangle\simeq(E-E_D)P|\psi\rangle,$$

    误差为 $O(\lambda^3)$。

    **第三步（读出矩阵元）**：在基 $\{|\alpha\rangle\}$ 下写成 $\sum_\beta W_{\alpha\beta}c_\beta\simeq\Delta E\,c_\alpha$，逐项读出 $W_{\alpha\beta}$；其 $d$ 个本征值给能量移动，本征矢给零级态。

    **结论**：$\mathcal D$ 外耦合被压成二阶有效矩阵，分裂由 $W$ 的有限维本征问题给出。$\square$

$W$ 是 $d\times d$ 厄米矩阵，久期方程 $\det(W-\Delta EI)=0$ 给 $d$ 个能量移动；若 $W$ 仍正比于单位矩阵，则到此阶仍未解除简并，需更高阶或对称性分析。若 $\mathcal D$ 外只有更高能级，二阶项半负定，最低的组合被推低。

## 5. 适用条件、失效判据与极限

展开的真正判据不是 $\lambda$ 的数值，而是无量纲比值

$$\eta=\max_{m\ne n}\frac{|\lambda\langle m|H_1|n\rangle|}{|E_n^{(0)}-E_m^{(0)}|}.$$

能量保留到 $O(\lambda^2)$ 时误差为 $O(\lambda^3)$、态的误差为 $O(\lambda^2)$；只有 $\eta\ll1$ 高阶项才被压低。若 $\eta$ 接近 $1$，一阶与二阶同量级，级数不再收敛，应改用简并或近简并处理、变分法、数值对角化。

若 $|E_n^{(0)}-E_m^{(0)}|\lesssim|\lambda\langle m|H_1|n\rangle|$，应把间距与耦合同量级的一组能级并入 $\mathcal D$，组成近简并子空间，并使它与外部最近能级的间隔远大于耦合；判据是尺度分离，而不是能级必须严格相等。合并后仍按第 3、4 节在 $\mathcal D$ 内对角化 $PH_1P$ 与 $W$。

有共同对称性时，可按对称性把 $\mathcal D$ 分块：不同块之间的矩阵元为零，久期方程随之分块，分裂可由对称性预先判断。$PH_1P=0$ 时用定理 4.1 的 $W$；$W$ 正比于单位矩阵时，到该阶仍不解除简并。

取极限要留意顺序：固定 $H_1$ 令 $\lambda\to0$，所有 $\lambda^kE_n^{(k)}$（$k\ge1$）与 $W$ 都趋于零，能级回到 $E_n^{(0)}$、态回到 $|n\rangle$；但若 $H_0$ 在该处确实简并，非简并公式在到达这一步之前已因分母为零而失效，必须先做简并处理。

量级与单位：当 $H_0$、$H_1$ 同为能量算符且 $\lambda$ 无量纲时，$E_n^{(k)}$ 与 $W_{\alpha\beta}$ 都是能量；若 $H_1$ 为 $x^4$，则 $\lambda$ 带能量/长度四次方量纲，$\lambda H_1$ 仍为能量。未微扰能级差 $1\,\mathrm{eV}$、耦合矩阵元 $10^{-3}\,\mathrm{eV}$ 时 $\eta\sim10^{-3}$，二阶修正约 $10^{-6}\,\mathrm{eV}$。

## 例题

!!! example "例 1（四次微扰对谐振子基态的一阶修正）"
    设 $H_0=\frac{p^2}{2m}+\frac12m\omega^2x^2$，$H=H_0+\lambda H_1$，$H_1=x^4$，记 $H_0$ 的基态为 $|0\rangle$。求基态能量的一阶修正；写出 $x^4|0\rangle$ 的展开，并说明微扰后的基态为何不再是纯高斯函数。

??? note "解答"
    由定理 2.1，$E_0^{(1)}=\langle0|x^4|0\rangle$，能移为 $\lambda E_0^{(1)}$。令 $x=\sqrt{\frac{\hbar}{2m\omega}}(a+a^\dagger)$，其中 $a$、$a^\dagger$ 分别为湮灭与产生算符，则

    $$x^4=\left(\frac{\hbar}{2m\omega}\right)^2(a+a^\dagger)^4.$$

    把 $(a+a^\dagger)^4$ 作用于 $|0\rangle$，得

    $$(a+a^\dagger)^4|0\rangle=3|0\rangle+6\sqrt2\,|2\rangle+2\sqrt6\,|4\rangle,$$

    故 $x^4|0\rangle=\left(\frac{\hbar}{2m\omega}\right)^2\left(3|0\rangle+6\sqrt2\,|2\rangle+2\sqrt6\,|4\rangle\right)$，于是 $\langle0|x^4|0\rangle=3\left(\frac{\hbar}{2m\omega}\right)^2$，

    $$\lambda E_0^{(1)}=\frac{3\lambda\hbar^2}{4m^2\omega^2}.$$

    量纲检查：$\hbar^2/(m^2\omega^2)$ 是长度的四次方，乘 $\lambda$ 后为能量。由定理 2.1，$|0^{(1)}\rangle$ 含 $|2\rangle$、$|4\rangle$ 分量，因此微扰后的基态不再是纯高斯函数。

!!! example "例 2（简并子空间内无矩阵元时的二阶分裂）"
    在正交归一基 $\{|1\rangle,|2\rangle,|3\rangle\}$ 中，设 $H=H_0+\lambda H_1$，其中

    $$H_0=\begin{pmatrix}0&0&0\\0&0&0\\0&0&\Delta\end{pmatrix},\qquad H_1=\begin{pmatrix}0&0&M\\0&0&M\\M&M&0\end{pmatrix},$$

    且 $\Delta\gg|\lambda M|$。求二重简并基态的二阶分裂与零级态。

??? note "解答"
    取 $\mathcal D=\operatorname{span}\{|1\rangle,|2\rangle\}$，$Q$ 空间由 $|3\rangle$ 张成。$PH_1P=0$，故一阶修正为零。按定理 4.1，到 $O(\lambda^2)$，

    $$W\simeq\lambda^2(PH_1Q)\frac{1}{E_D-H_0}(QH_1P)=-\frac{\lambda^2M^2}{\Delta}\begin{pmatrix}1&1\\1&1\end{pmatrix}.$$

    本征值为 $0$ 与 $-2\lambda^2M^2/\Delta$，本征矢分别为 $(|1\rangle-|2\rangle)/\sqrt2$ 与 $(|1\rangle+|2\rangle)/\sqrt2$。反对称态不与 $|3\rangle$ 耦合，能量保持零，精确解中也严格为零；对称态被推低，简并解除。

## 习题

1. 在基 $\{|1\rangle,|2\rangle\}$ 中，设 $H=H_0+\lambda H_1$，$H_0=\begin{pmatrix}0&0\\0&\Delta\end{pmatrix}$，$H_1=\begin{pmatrix}0&1\\1&0\end{pmatrix}$，$\Delta>0$。求精确本征值，并用定理 2.1 展开到 $O(\lambda^2)$ 核对。
2. 质量为 $m$ 的粒子在二维无限深势阱 $0<x<a$、$0<y<a$ 中运动，$H_0=\boldsymbol p^2/(2m)$，本征态 $|n_xn_y\rangle$ 的能量与波函数为 $E_{n_xn_y}=\frac{\pi^2\hbar^2}{2ma^2}(n_x^2+n_y^2)$ 与 $\psi_{n_xn_y}=\frac2a\sin\frac{n_x\pi x}{a}\sin\frac{n_y\pi y}{a}$。加上 $H_1=xy$，求第一激发态（$|12\rangle$ 与 $|21\rangle$ 二重简并）的一阶分裂。

??? note "习题答案"
    **1.** 精确本征值为 $E_\pm=\frac{\Delta}{2}\pm\frac12\sqrt{\Delta^2+4\lambda^2}$。把根号展开到 $O(\lambda^2)$，

    $$E_-\simeq-\frac{\lambda^2}{\Delta},\qquad E_+\simeq\Delta+\frac{\lambda^2}{\Delta}.$$

    非简并微扰给 $E_1^{(0)}=0$、$E_2^{(0)}=\Delta$；$H_1$ 的对角元为零，一阶修正为零；二阶修正分别为 $-\lambda^2/\Delta$ 与 $+\lambda^2/\Delta$，与展开一致。

    **2.** $E_{12}^{(0)}=E_{21}^{(0)}=\frac{5\pi^2\hbar^2}{2ma^2}$。在简并子空间 $\{|12\rangle,|21\rangle\}$ 内，

    $$\langle12|H_1|12\rangle=\langle21|H_1|21\rangle=\frac{4}{a^2}\int_0^a x\sin^2\frac{\pi x}{a}\,\mathrm{d}x\int_0^a y\sin^2\frac{2\pi y}{a}\,\mathrm{d}y=\frac{a^2}{4}.$$

    由 $\int_0^a x\sin\frac{\pi x}{a}\sin\frac{2\pi x}{a}\,\mathrm{d}x=-\frac{8a^2}{9\pi^2}$ 得

    $$\langle12|H_1|21\rangle=\frac{4}{a^2}\left(\frac{8a^2}{9\pi^2}\right)^2=\frac{256a^2}{81\pi^4}.$$

    于是 $PH_1P$ 的两个本征值为 $E_\pm^{(1)}=\frac{a^2}{4}\pm\frac{256a^2}{81\pi^4}$，对应零级态 $(\psi_{12}\pm\psi_{21})/\sqrt2$；一阶能量分裂为 $\lambda(E_+^{(1)}-E_-^{(1)})=\frac{512\lambda a^2}{81\pi^4}$。

## 相关页面

- 概览：[定态微扰与散射](perturbation-scattering.md)——本页所属三页的总览与记号约定。
- 下一个主题：[变分法](perturbation-scattering-variational.md)——不依赖小参数的基态能量上界。
- 前置：[角动量与对称性](angular-momentum.md)——未微扰谱、角动量与简并的多重态结构。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
