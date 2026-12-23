# 原子物理

原子光谱把能级、角动量与电子填充变成可测量的波长、分裂与强度，是检验量子理论最直接的窗口。本页按「单电子 → 多电子 → 外场 → 分子」的层级重排全课程结论，每节只给一条主结论及其折叠推导，完整求解仍以对应专题页为准。它处在课程主线的末端，用来把原子结构、外场响应与分子光谱连成整体。

!!! tip "前置与后续"
    前置：[氢原子与角动量](hydrogen.md) 的类氢能级与角动量量子数，[交换对称性与多电子原子](many-electron.md) 的 Pauli 原理与壳层填充。
    后续：[形式体系与态矢量](../qm/formalism.md)：本页结论在算符与表象语言中的系统表述。

## 1. 单电子原子：能级、简并与谱线

类氢体系（H、$\mathrm{He^+}$、$\mathrm{Li^{2+}}$ 等）只有一个电子，非相对论能级只依赖主量子数 $n$，既是最简单的光谱规律，也是后续精细结构、多电子修正与外场分裂的基准。

!!! abstract "定理 1.1（类氢离子的能级与谱线）"
    在非相对论、电子只受核库仑势 $V(r)=-Ze^2/(4\pi\varepsilon_0r)$ 的条件下，定态方程给出束缚态能级（能量零点取在电离阈 $E=0$）

    $$E_n=-\frac{\mu Z^2e^4}{2(4\pi\varepsilon_0)^2\hbar^2}\frac{1}{n^2}\approx-13.6\ \mathrm{eV}\,\frac{Z^2}{n^2},\qquad n=1,2,3,\cdots,$$

    其中 $Z$ 为核电荷数，$e$ 为基本电荷（电子电荷为 $-e$），$m_e,m_N$ 分别为电子与核的质量，$\mu=m_em_N/(m_e+m_N)$ 为约化质量（氢中 $\mu\approx0.9995m_e$）。跃迁 $n_2\to n_1$（$n_2>n_1$）的波数为

    $$\tilde\nu=\frac1\lambda=Z^2R_\infty\frac{\mu}{m_e}\left(\frac{1}{n_1^2}-\frac{1}{n_2^2}\right),\qquad R_\infty=1.097\times10^7\ \mathrm{m^{-1}}.$$

??? note "推导（旧量子论的 Bohr 模型）"
    **目标**：在 Bohr 模型中由圆轨道量子化条件 $L=n\hbar$ 与库仑力提供向心力，复现 $E_n\propto-Z^2/n^2$ 的系数；该方法只作旧量子论过渡。

    **已知**：电子在半径 $r$ 的圆轨道上运动，$\mu v^2/r=Ze^2/(4\pi\varepsilon_0r^2)$，角动量 $L=\mu vr=n\hbar$。

    由向心力条件得 $\mu v^2=Ze^2/(4\pi\varepsilon_0r)$，与角动量条件联立得

    $$r_n=\frac{4\pi\varepsilon_0\hbar^2}{\mu Ze^2}n^2=\frac{m_e}{\mu}\frac{a_0n^2}{Z},\qquad a_0\equiv\frac{4\pi\varepsilon_0\hbar^2}{m_ee^2}\approx0.529\ \mathrm{\AA}.$$

    代入 $E=T+V=\frac12\mu v^2-\frac{Ze^2}{4\pi\varepsilon_0r_n}=-\frac{Ze^2}{8\pi\varepsilon_0r_n}$，得

    $$E_n=-\frac{\mu Z^2e^4}{2(4\pi\varepsilon_0)^2\hbar^2n^2}.$$

    **结论**：$E_n\approx-13.6\ \mathrm{eV}\,Z^2/n^2$，能级随 $n$ 增大趋向 $E=0$；这是旧量子论结果，量子力学由定态方程得到同一能级。 $\square$

Bohr 模型的圆轨道量子化条件 $L=n\hbar$ 不给出简并结构；量子力学中 $\hat L^2=l(l+1)\hbar^2$，$l=0,1,\cdots,n-1$ 为角量子数、$m_l=-l,\cdots,l$ 为磁量子数，同一 $E_n$ 有 $n^2$ 个轨道态（不计自旋）。

约化质量因子 $\mu/m_e$ 使氢与氘的谱线产生微小位移。

## 2. 单电子原子：精细结构与 Lamb 位移

非相对论能级对 $l$ 简并；相对论动能修正、自旋–轨道耦合（spin–orbit coupling）与 Darwin 项使能级依赖总角动量量子数 $j$，形成精细结构（fine structure）；Lamb 位移再打破剩余的 $l$ 简并。

!!! abstract "定理 2.1（单电子原子的精细结构）"
    对单电子原子，在非相对论展开中保留到 $(Z\alpha)^2$ 阶，精细结构来自相对论动能修正、自旋–轨道耦合与 Darwin 项。忽略 Lamb 位移时，能移为

    $$\Delta E_{n,j}=-\frac{E_n^2}{2m_ec^2}\left(\frac{4n}{j+\frac12}-3\right),$$

    其中 $m_e$ 为电子质量（略去其与约化质量 $\mu$ 的差别），$\alpha=e^2/(4\pi\varepsilon_0\hbar c)\approx1/137$ 为精细结构常数（$c$ 为真空光速），$j$ 为总角动量量子数：$l>0$ 时 $j=l\pm\frac12$，$l=0$ 时 $j=\frac12$。能级依赖 $n$ 与 $j$，同一 $n,j$ 而不同 $l$ 的能级在此近似下仍简并。

??? note "推导（自旋–轨道能移的量级）"
    **目标**：估计自旋–轨道耦合的能移为 $E_n(Z\alpha)^2$ 量级，与相对论动能修正同阶，并说明精细结构分裂随 $Z$ 增大。

    **已知**：核库仑场量级 $E_{\rm nuc}\sim Ze/(4\pi\varepsilon_0r^2)$；类氢基态半径 $r\sim a_0/Z$、速度 $v\sim Z\alpha c$；电子自旋磁矩量级 $\mu_s\sim\mu_B=e\hbar/(2m_e)$（玻尔磁子），$g_s\approx2$。

    相对论动能修正为 $\Delta E_{\rm rel}\sim E_n(v/c)^2\sim E_n(Z\alpha)^2$。电子在实验室系感受的等效磁场 $B_{\rm eff}\sim vE_{\rm nuc}/c^2$；代入 $v,r$ 并利用 $e^2/(4\pi\varepsilon_0)=\alpha\hbar c$ 得

    $$B_{\rm eff}\sim\frac{Z^4\alpha^2\hbar}{ea_0^2},\qquad \mu_BB_{\rm eff}\sim\frac{\hbar^2Z^4\alpha^2}{2m_ea_0^2}\sim Z^4\alpha^4m_ec^2\sim E_n(Z\alpha)^2,$$

    其中末步取 $a_0\approx\hbar/(m_e\alpha c)$ 与 $n=1$ 的量级。自旋–轨道能移 $\Delta E_{\rm so}\sim\mu_BB_{\rm eff}$，与 $\Delta E_{\rm rel}$ 同阶。

    **结论**：精细结构是 $E_n(Z\alpha)^2$ 量级的修正，因此分裂随 $Z$ 迅速增大；Na 双线 $589.0/589.6\ \mathrm{nm}$ 是可分辨的精细结构实例。 $\square$

Lamb 位移（$2S_{1/2}$ 与 $2P_{1/2}$ 的能级差约 $1057\ \mathrm{MHz}$，对应 $4.4\times10^{-6}\ \mathrm{eV}$）来自量子电动力学的真空极化与电子自能，不属于上述三项修正；它打破同一 $n,j$ 下不同 $l$ 的简并，是量子电动力学的早期精确检验。

## 3. 多电子原子：壳层填充与周期表

多电子原子中，电子间的库仑排斥与 Pauli 不相容原理（Pauli exclusion principle）共同决定基态；中心场近似把每个电子看成在核与其余电子的平均球对称场中独立运动，壳层容量便只由单电子量子数决定。

!!! abstract "定理 3.1（壳层与次壳层容量）"
    电子是费米子。由 Pauli 不相容原理，多电子波函数交换反对称，任何两个电子不能占据同一单电子态 $(n,l,m_l,m_s)$。在中心场近似下，$n=1,2,\cdots$，$l=0,\cdots,n-1$，$m_l=-l,\cdots,l$，$m_s=\pm\frac12$；角量子数为 $l$ 的次壳层最多容纳 $2(2l+1)$ 个电子，主量子数为 $n$ 的壳层最多容纳

    $$N(n)=2\sum_{l=0}^{n-1}(2l+1)=2n^2.$$

    Pauli 原理只适用于费米子；玻色子以对称波函数填充，不受这一限制。

??? note "证明"
    **要证**：角量子数为 $l$ 的次壳层最多容纳 $2(2l+1)$ 个电子，主量子数为 $n$ 的壳层最多容纳 $2n^2$ 个电子。

    **已知**：$l=0,\cdots,n-1$，固定 $l$ 有 $2l+1$ 个 $m_l$，每个 $(n,l,m_l)$ 可配 $m_s=\pm\frac12$ 两个自旋态；Pauli 原理禁止两个电子占据同一 $(n,l,m_l,m_s)$。

    固定 $l$ 时，$m_l$ 的 $2l+1$ 个取值分别配两种自旋，故次壳层容量 $2(2l+1)$；再对 $l$ 求和得 $N(n)=2\sum_{l=0}^{n-1}(2l+1)=2n^2$。

    **结论**：次壳层容量 $2(2l+1)$，壳层容量 $2n^2$。 $\square$

基态按 $n+l$ 升序填充（$n+l$ 相同则 $n$ 小者先），这是解释周期表的近似次序：$4s$ 的 $n+l=4$ 小于 $3d$ 的 $5$，所以 $4s$ 先填充；更本质的图像是 $4s$ 穿透内层、屏蔽较弱造成能级交错。

同一亚层内电子优先单占据且自旋平行，之后才成对，这是 Hund 规则（经验规律，不是 Pauli 原理的推论）。周期长度依次为 $2,8,8,18,18,32,32$；总趋势是同一周期从左到右电离能升高，进入新壳层时骤降。

## 4. 多电子原子：内层空位与 X 射线

内层电子被激发或电离后留下空位，较外层电子跃入空位时发射特征 X 射线；谱线频率随核电荷数的系统变化，是确定原子序数的早期实验依据。

!!! abstract "定理 4.1（Moseley 定律）"
    对特征 X 射线，$K_\alpha$ 线（电子从 $n=2$ 的 L 层跃迁到 $n=1$ 的 K 层空位时发射）的频率满足

    $$\sqrt{\nu}=a(Z-\sigma),$$

    其中 $Z$ 为核电荷数（原子序数），$\sigma$ 为屏蔽常数，$a$ 为与谱线类型有关的常数；对 $K_\alpha$ 线 $\sigma\approx1$，故 $\sqrt{\nu}\propto Z-1$。适用条件：跃迁可用类氢能级加有效核电荷 $Z_{\mathrm{eff}}=Z-\sigma$ 近似，忽略多电子关联。

??? note "推导"
    **目标**：在类氢能级与屏蔽近似下推出 $K_\alpha$ 线频率满足 $\sqrt{\nu}\propto Z-1$。

    **已知**：$K_\alpha$ 线对应 $n=2\to1$ 跃迁，$h\nu=E_2-E_1$；对 K 层空位，剩余电子的屏蔽近似为 1，取 $Z_{\mathrm{eff}}=Z-1$。取 $m_N\gg m_e$，用 $R_\infty hc\approx13.6\ \mathrm{eV}$。

    由定理 1.1 的类氢公式，

    $$h\nu=13.6\ \mathrm{eV}\left[\frac{(Z-1)^2}{1^2}-\frac{(Z-1)^2}{2^2}\right]=\frac34\times13.6\ \mathrm{eV}\,(Z-1)^2.$$

    于是 $\nu\propto(Z-1)^2$，开方得 $\sqrt{\nu}\propto Z-1$。

    **结论**：$K_\alpha$ 线满足 $\sqrt{\nu}=a(Z-1)$，即 Moseley 定律。 $\square$

Moseley 用 $\sqrt{\nu}$ 对 $Z$ 的直线确定元素序号，纠正了周期表中的若干错位；对重元素，屏蔽常数略偏离 1，该关系给出的是线性趋势与量级，而不是精确能量。内层电子的 $j=l\pm\frac12$ 分裂使 $K_\alpha$ 实为双线（$K_{\alpha1}$、$K_{\alpha2}$），这是精细结构在 X 射线谱中的表现。

## 5. 外场中的原子：Zeeman 效应与 Paschen–Back 区

均匀磁场与原子磁矩相互作用，使简并能级按磁量子数分裂；弱场保留 $J$、$m_J$ 为好量子数，强场时 $L$、$S$ 解耦，两类图像对应不同的谱线结构。

!!! abstract "定理 5.1（弱场 Zeeman 效应）"
    在 LS 耦合中，各电子的轨道角动量先合成总轨道角动量 $\hat{\boldsymbol L}$、自旋先合成总自旋 $\hat{\boldsymbol S}$，再合成总角动量 $\hat{\boldsymbol J}=\hat{\boldsymbol L}+\hat{\boldsymbol S}$；相应量子数 $L,S,J$ 满足 $|L-S|\le J\le L+S$，原子态记为 $^{2S+1}L_J$（$L=0,1,2,\cdots$ 依次用字母 $S,P,D,\cdots$ 标记）。在沿 $z$ 方向的均匀磁场 $\boldsymbol B=B\hat{\boldsymbol z}$ 中，当

    $$g_J\mu_BB\ll\Delta E_{\rm fs}$$

    （$\Delta E_{\rm fs}$ 为相邻精细结构能级间距，此时 $J$、$m_J$ 仍标记能级）时，能级移动为

    $$\Delta E_{m_J}=g_J\mu_BBm_J,\qquad m_J=-J,-J+1,\cdots,J,$$

    其中朗德 g 因子（Landé g factor）为

    $$g_J=1+\frac{J(J+1)-L(L+1)+S(S+1)}{2J(J+1)},$$

    $\mu_B=e\hbar/(2m_e)=9.274\times10^{-24}\ \mathrm{J\,T^{-1}}$ 为玻尔磁子。能级分裂为 $2J+1$ 条等间距子能级。当 $g_J\mu_BB$ 与 $\Delta E_{\rm fs}$ 可比或更大时，$L$ 与 $S$ 解耦，进入 Paschen–Back 区，能移（取 $g_S\approx2$）为 $\mu_BB(M_L+2M_S)$，$g_J$ 不再适用；$M_L,M_S$ 分别为总轨道、总自旋磁量子数。

??? note "推导"
    **目标**：弱场下把总磁矩投影到总角动量 $\hat{\boldsymbol J}$ 上，导出 $\Delta E_{m_J}=g_J\mu_BBm_J$ 与 $g_J$ 的表达式。

    **已知**：总磁矩 $\hat{\boldsymbol\mu}=-\frac{\mu_B}{\hbar}(g_L\hat{\boldsymbol L}+g_S\hat{\boldsymbol S})$，$g_L=1$、$g_S\approx2$；弱场下 $J$ 为近似好量子数，给定 $J,m_J$ 时 $\hat{\boldsymbol\mu}$ 垂直于 $\hat{\boldsymbol J}$ 的分量平均为零；$\hat{\boldsymbol L}\cdot\hat{\boldsymbol J}=(\hat J^2+\hat L^2-\hat S^2)/2$，$\hat{\boldsymbol S}\cdot\hat{\boldsymbol J}=(\hat J^2+\hat S^2-\hat L^2)/2$。

    在 $|J,m_J\rangle$ 态中，$\langle\hat\mu_z\rangle=\frac{m_J\hbar}{J(J+1)\hbar^2}\langle\hat{\boldsymbol\mu}\cdot\hat{\boldsymbol J}\rangle$。代入上述磁矩与内积，取 $g_L=1$、$g_S\approx2$，得

    $$\langle\hat\mu_z\rangle=-g_J\mu_Bm_J,\qquad g_J=1+\frac{J(J+1)-L(L+1)+S(S+1)}{2J(J+1)}.$$

    于是 $\Delta E_{m_J}=\langle-\hat\mu_zB\rangle=g_J\mu_BBm_J$。

    **结论**：弱场下每个 $J$ 能级分裂为 $2J+1$ 条等间距子能级，间距 $g_J\mu_BB$。 $\square$

电偶极跃迁的选择定则为 $\Delta J=0,\pm1$（$J=0\nrightarrow0$）与 $\Delta m_J=0,\pm1$；若上下能级的 $g_J$ 不同，谱线一般多于三条，称为反常 Zeeman 效应（anomalous Zeeman effect），这是电子自旋的早期证据。单态（$S=0$）能级满足 $g_J=1$，对应正常 Zeeman 三重线。

## 6. 双原子分子：转动–振动光谱

双原子分子的低激发能在电子能级之上分成振动与转动两套结构；把键长近似固定、把键的伸缩近似为谐振子，就能用转动惯量 $I$ 与振动频率 $\omega$ 读出键长和键的劲度。

!!! abstract "命题 6.1（双原子分子的转动与振动能级）"
    设双原子分子两原子质量为 $m_1,m_2$，约化质量 $\mu_{\rm mol}=m_1m_2/(m_1+m_2)$，平衡键长为 $r_0$。在刚性转子近似（$r_0$ 固定、忽略离心畸变）下，转动惯量 $I=\mu_{\rm mol}r_0^2$，转动量子数 $J=0,1,2,\cdots$ 的能级为

    $$E_J=\frac{\hbar^2}{2I}J(J+1)=B_{\rm rot}J(J+1),\qquad B_{\rm rot}=\frac{\hbar^2}{2I},$$

    相邻能级间隔为 $\frac{\hbar^2}{I}(J+1)$。在简谐近似（小振动，势能 $\frac12k(r-r_0)^2$，$k$ 为键的劲度系数）下，振动量子数 $v=0,1,2,\cdots$ 的能级为

    $$E_v=\hbar\omega\left(v+\frac12\right),\qquad \omega=\sqrt{\frac{k}{\mu_{\rm mol}}},$$

    相邻间隔均为 $\hbar\omega$；振动能量零点在势能最低处，基态有 $\frac12\hbar\omega$ 的零点能。

??? note "推导"
    **目标**：由刚性转子的角动量本征值与一维谐振子的本征值，推出 $E_J$ 与 $E_v$。

    **已知**：分子转动的哈密顿量 $\hat H_{\rm rot}=\hat{\boldsymbol J}^2/(2I)$，角动量平方的本征值为 $J(J+1)\hbar^2$；把分子势能 $U(r)$ 在 $r_0$ 附近展开到二阶，得 $U(r)\approx U(r_0)+\frac12k(r-r_0)^2$，对应角频率 $\omega=\sqrt{k/\mu_{\rm mol}}$ 的一维谐振子。

    转动部分直接取 $\hat{\boldsymbol J}^2$ 的本征值：

    $$E_J=\frac{\langle\hat{\boldsymbol J}^2\rangle}{2I}=\frac{\hbar^2}{2I}J(J+1).$$

    振动部分取一维谐振子本征值 $E_v=\hbar\omega(v+\frac12)$，相邻间隔 $\hbar\omega$；转动能级相邻间隔为 $\frac{\hbar^2}{I}(J+1)$。

    **结论**：刚性转子给出 $J(J+1)$ 型转动能级，谐振子给出等间距振动能级。 $\square$

纯转动跃迁的选择定则为 $\Delta J=\pm1$，谱线频率间隔为 $2B_{\rm rot}/h$；振动跃迁在红外，简谐与电偶极近似下 $\Delta v=\pm1$，并伴随 $\Delta J=\pm1$ 的转动支，形成带状光谱。

电子跃迁（可见–紫外）叠加在这些转动–振动能级上，分子光谱按能量尺度分为电子带、红外振动带与微波转动谱；由转动常数可反推 $I$ 与键长 $r_0$。

## 例题

!!! example "例 7.1（类氢离子的电离能与谱线）"
    $\mathrm{He^+}$ 的电离能是多少？$n=2\to1$ 跃迁的波长是多少？取 $hc\approx1240\ \mathrm{eV\,nm}$ 与类氢近似（忽略有限核质量修正）。

??? note "解答"
    **解**：由定理 1.1，取 $m_N\gg m_e$ 的类氢近似，$E_n\approx-13.6\ \mathrm{eV}\,Z^2/n^2$。对 $\mathrm{He^+}$，$Z=2$，基态 $E_1\approx-54.4\ \mathrm{eV}$，故电离能为 $54.4\ \mathrm{eV}$。

    $n=2\to1$ 的跃迁能量 $\Delta E=E_2-E_1=54.4\left(1-\frac14\right)\ \mathrm{eV}=40.8\ \mathrm{eV}$，于是 $\lambda=hc/\Delta E\approx1240/40.8\ \mathrm{nm}\approx30.4\ \mathrm{nm}$，位于远紫外区。量纲检查：$hc/\Delta E$ 的单位为 $\mathrm{eV\,nm/eV}=\mathrm{nm}$，结果合理；有限核质量修正约 $10^{-4}$ 量级。 $\square$

!!! example "例 7.2（弱场 Zeeman 分裂的谱线条数）"
    某原子在弱磁场中发生 $^2P_{3/2}\to{}^2S_{1/2}$ 跃迁，谱线分裂成几条？写出各谱线相对无场位置的能移，并说明它为何不是正常 Zeeman 三重线。

??? note "解答"
    **解**：由定理 5.1，$^2P_{3/2}$ 有 $L=1,S=\frac12,J=\frac32$，$^2S_{1/2}$ 有 $L=0,S=\frac12,J=\frac12$。朗德因子为

    $$g_J(^2P_{3/2})=1+\frac{\frac{15}{4}-2+\frac34}{2\cdot\frac{15}{4}}=\frac43,\qquad g_J(^2S_{1/2})=1+\frac{\frac34-0+\frac34}{2\cdot\frac34}=2.$$

    上能级 $m_J=\pm\frac32,\pm\frac12$（4 个），下能级 $m_J=\pm\frac12$（2 个）；选择定则 $\Delta m_J=0,\pm1$ 允许 6 个跃迁，能移（以 $\mu_BB$ 为单位）为 $\pm\frac13$、$\pm1$、$\pm\frac53$，即 6 条等间距谱线，间距为 $\frac23\mu_BB$。

    若上下能级的 $g_J$ 相同，选择定则只给出三条等间距谱线，即正常 Zeeman 三重线；这里上下 $g_J$ 分别为 $\frac43$ 与 $2$，所以是反常 Zeeman 效应下的 6 条谱线。 $\square$

## 习题

1. 氢原子 $n=3\to2$ 的谱线波长是多少？属于哪个线系？取 $hc\approx1240\ \mathrm{eV\,nm}$。
2. $\mathrm{HCl}$ 分子的转动常数 $B_{\rm rot}/(hc)=10.6\ \mathrm{cm^{-1}}$，约化质量 $\mu_{\rm mol}=1.63\times10^{-27}\ \mathrm{kg}$。求转动惯量 $I$ 与键长 $r_0$。

??? note "习题答案"
    **1.** 由定理 1.1，$\Delta E=13.6\left(\frac14-\frac19\right)\ \mathrm{eV}\approx1.89\ \mathrm{eV}$，故 $\lambda=hc/\Delta E\approx1240/1.89\ \mathrm{nm}\approx656\ \mathrm{nm}$，属 Balmer 系（$H_\alpha$）。

    **2.** $B_{\rm rot}=hc\cdot(10.6\ \mathrm{cm^{-1}})=hc\cdot1060\ \mathrm{m^{-1}}\approx2.11\times10^{-22}\ \mathrm{J}$（取 $hc\approx1.986\times10^{-25}\ \mathrm{J\,m}$）。由命题 6.1 的 $B_{\rm rot}=\hbar^2/(2I)$，得 $I=\hbar^2/(2B_{\rm rot})\approx2.64\times10^{-47}\ \mathrm{kg\,m^2}$，$r_0=\sqrt{I/\mu_{\rm mol}}\approx1.27\times10^{-10}\ \mathrm{m}=1.27\ \mathrm{\AA}$，与 HCl 的实测键长一致。

## 相关页面

- 本区目录：[量子物理](index.md)
- 先修：[量子论的起源：黑体辐射、光电效应与原子模型](origins.md)：该页给出类氢能级公式的 Bohr 模型来源。
- 先修：[自旋与泡利矩阵](spin.md)：自旋–轨道耦合与精细结构在该页有完整讨论。
- 延伸：[定态微扰与散射](../qm/perturbation-scattering.md)：该页给出精细结构、选择定则与多电子能级修正的系统方法。
