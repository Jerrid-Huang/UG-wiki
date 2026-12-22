# 原子物理

原子物理是量子力学的「低能实验室」：能级、角动量、自旋、选择定则这些抽象概念，都能在光谱里以波长的形式读到。这一页按「单电子 → 多电子 → 外场 → 分子」的层级展开，每条结论都对应一条可测的谱线规律。本页也是全课程的综合复习页，可与各专题页配合阅读。

!!! tip "前置与后续"
    前置：[量子论的起源](origins.md)（黑体辐射、光电效应）、[氢原子与角动量](hydrogen.md)、[自旋与泡利矩阵](spin.md)、[交换对称性与多电子原子](many-electron.md)。
    延伸：[量子力学·形式体系](../qm/formalism.md)、[量子力学·微扰与散射](../qm/perturbation-scattering.md) 提供系统推导。

## 1. 氢原子能级与玻尔模型

!!! abstract "定理 1.1（氢原子能级）"
    类氢离子（核电荷 $Z$）的束缚态能量为
    
    $$E_n=-\frac{\mu Z^2e^4}{2(4\pi\varepsilon_0)^2\hbar^2}\cdot\frac{1}{n^2}=-13.6\ \mathrm{eV}\cdot\frac{Z^2}{n^2}\quad(\text{用约化质量}\ \mu),$$
    
    谱线波数 $\tilde\nu=RZ^2\left(\dfrac{1}{n_1^2}-\dfrac{1}{n_2^2}\right)$，$R=1.097\times10^7\ \mathrm{m^{-1}}$ 为 Rydberg 常数。

??? note "推导"
    **要证**：$E_n\propto-1/n^2$，且系数为 $-\mu e^4/(2(4\pi\varepsilon_0)^2\hbar^2)$。
    
    **已知**：库仑势 $V=-Ze^2/(4\pi\varepsilon_0 r)$；圆轨道上向心力由库仑力提供；玻尔量子化条件 $L=n\hbar$。
    
    **第一步**（力平衡）：$\dfrac{\mu v^2}{r}=\dfrac{Ze^2}{4\pi\varepsilon_0r^2}$，得 $\mu v^2=\dfrac{Ze^2}{4\pi\varepsilon_0r}$。
    
    **第二步**（量子化定半径）：$L=\mu vr=n\hbar$，与上式联立得 $r_n=\dfrac{4\pi\varepsilon_0\hbar^2}{\mu Ze^2}n^2=a_0\dfrac{n^2}{Z}$，$a_0=0.529\ \mathrm{\AA}$。
    
    **第三步**（算能量）：$E=T+V=\dfrac12\mu v^2-\dfrac{Ze^2}{4\pi\varepsilon_0r}=-\dfrac{Ze^2}{8\pi\varepsilon_0r_n}$，代入 $r_n$ 得 $E_n=-\dfrac{\mu Z^2e^4}{2(4\pi\varepsilon_0)^2\hbar^2n^2}$。
    
    **结论**：能级按 $1/n^2$ 收敛，极限 $-13.6Z^2\ \mathrm{eV}$ 对应电离能。$\square$

约化质量的修正不可忽略：氢的 $R$ 与「无限重核」值差 $0.05\%$，氘的同位素位移即由此来；这也是发现氘的实验依据之一。

## 2. 精细结构：自旋–轨道耦合与相对论修正

!!! abstract "定理 2.1（精细结构能移）"
    单电子原子的精细结构由三项修正给出：相对论动能修正、自旋–轨道耦合、Darwin 项。总修正为
    
    $$\Delta E_{n,j}=-\frac{E_n^2}{2mc^2}\left(\frac{4n}{j+1/2}-3\right),$$
    
    故能级只依赖 $n$ 与 $j=l\pm1/2$，同一 $n,l$ 的 $j$ 不同则分裂。

??? note "推导（自旋–轨道的量级）"
    **要证**：自旋–轨道能移的量级为 $E_n\cdot\alpha^2$，$\alpha=1/137$。
    
    **已知**：电子在核库仑场中运动，实验室系看到磁场 $\boldsymbol B\approx-\dfrac{\boldsymbol v\times\boldsymbol E}{c^2}$；自旋磁矩 $\boldsymbol\mu_s=-g_s\mu_B\boldsymbol S/\hbar$，$g_s\approx2$。
    
    **第一步**（估磁场）：$E\sim Ze/(4\pi\varepsilon_0r^2)$，$v\sim\alpha c Z$，得 $B\sim\dfrac{Ze v}{4\pi\varepsilon_0c^2r^2}\sim\dfrac{Z^4\alpha^3mc^2}{e\hbar}\cdot\hbar$ 量级。
    
    **第二步**（估能量）：$\Delta E\sim\mu_BB\sim\dfrac{e\hbar}{2m}\cdot B\sim\alpha^2E_n Z^2$，与相对论修正同阶。
    
    **结论**：精细结构是 $\alpha^2$ 级修正，故碱金属的双线（如 Na 的 589.0/589.6 nm）间隔随 $Z$ 迅速增大。$\square$

Lamb 位移（$2S_{1/2}$ 与 $2P_{1/2}$ 的差，约 1057 MHz）超出狄拉克方程，需要量子电动力学（真空极化与自能）；它打破了「只依赖 $j$」的简并，是 QED 的第一个精确检验。

## 3. 多电子原子与能级填充

!!! abstract "命题 3.1（填充规则）"
    基态电子按 $(n+l)$ 升序填充（相同则 $n$ 小者先），每个 $(n,l)$ 容纳 $2(2l+1)$ 个电子（Pauli 原理），同一亚层内按 Hund 规则先平行自旋。

由此得到周期表的周期长度 $2,8,8,18,18,32$，也解释了为什么 $4s$ 先于 $3d$ 填充（$n+l$ 相同而 $n$ 更小）。

电离能与原子半径沿周期呈锯齿变化：同一周期从左到右有效核电荷增大、半径缩小、电离能升高；每开始一个新壳层则骤降。

## 4. 外场中的原子

!!! abstract "定理 4.1（Zeeman 分裂）"
    弱磁场中，原子能级按总角动量 $J$ 的磁量子数分裂：$\Delta E=g_J\mu_BBm_J$，$g_J$ 为 Landé 因子；强磁场中 $L$ 与 $S$ 解耦，分裂退化为正常 Zeeman 三重线（Paschen–Back 效应）。

??? note "推导"
    **要证**：弱场下能移为 $g_J\mu_BBm_J$。
    
    **已知**：磁矩 $\boldsymbol\mu=-\mu_B(g_L\boldsymbol L+g_S\boldsymbol S)/\hbar$；弱场下 $\boldsymbol J=\boldsymbol L+\boldsymbol S$ 守恒，$\boldsymbol\mu$ 的垂直分量平均为零。
    
    **第一步**（取投影）：$\mu_J=\dfrac{\boldsymbol\mu\cdot\boldsymbol J}{|\boldsymbol J|}\cdot\dfrac{m_J\hbar}{|\boldsymbol J|}$，把 $\boldsymbol\mu\cdot\boldsymbol J$ 用 $\boldsymbol L^2,\boldsymbol S^2,\boldsymbol J^2$ 表示。
    
    **第二步**（Landé 因子）：$g_J=1+\dfrac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}$，于是 $\Delta E=-\mu_J B=g_J\mu_BBm_J$。
    
    **结论**：分裂条数为 $2J+1$，间隔相等 $g_J\mu_BB$。$\square$

选择定则 $\Delta m_J=0,\pm1$ 给出三条谱线（正常三重线）；若 $g_J$ 因能级而异，则谱线多于三条（反常 Zeeman 效应），这正是电子自旋存在的早期证据。

## 5. X 射线与 Moseley 定律

!!! abstract "定理 5.1（Moseley 定律）"
    特征 X 射线 $K_\alpha$ 的频率满足 $\sqrt{\nu}\propto(Z-1)$；一般地 $\sqrt{\nu}=a(Z-\sigma)$，$\sigma$ 为屏蔽常数。

??? note "推导"
    **要证**：$K_\alpha$ 线满足 $\sqrt{\nu}\propto(Z-1)$。
    
    **已知**：$K_\alpha$ 是电子从 $L$ 壳（$n=2$）跃迁到 $K$ 壳（$n=1$）发出的辐射；内层电子感受到的核电荷被一个剩余电子部分屏蔽。
    
    **第一步**（用类氢能级）：把跃迁能量写成 $h\nu=E_2-E_1$，对有效核电荷 $Z_{\text{eff}}=Z-1$ 用类氢公式。
    
    **第二步**（代入）：$h\nu=\dfrac{3}{4}\cdot13.6\ \mathrm{eV}\cdot(Z-1)^2$，故 $\sqrt{\nu}\propto(Z-1)$。
    
    **结论**：$\sqrt\nu$ 与 $Z$ 成线性，Moseley 正是用它确定了元素序号，从而纠正了周期表中若干错位。$\square$

## 6. 分子光谱与转动–振动结构

!!! abstract "命题 6.1（双原子分子的转动与振动能级）"
    刚性转子的转动能级 $E_J=\dfrac{\hbar^2}{2I}J(J+1)$，相邻间隔 $\Delta E=\dfrac{\hbar^2}{I}(J+1)$；谐振子振动能级 $E_v=\hbar\omega(v+\tfrac12)$，间隔相等。转动–振动带因此是一串等间距的谱线，间距反映转动惯量 $I=\mu r_0^2$。

红外吸收对应振动跃迁（$\Delta v=\pm1$），拉曼散射对应极化率变化；转动常数 $B=\hbar^2/(2I)$ 可反推键长，这是测定分子结构的经典手段。电子跃迁（可见–紫外）叠加在转动–振动之上，形成带状光谱。

## 例题

!!! example "例 7.1（类氢离子的电离能与谱线）"
    $\mathrm{He^+}$ 的电离能是多少？$n=2\to1$ 的跃迁波长是多少？

??? note "解答"
    类氢离子 $E_n=-13.6Z^2/n^2\ \mathrm{eV}$，$Z=2$，电离能 $=13.6\times4=54.4\ \mathrm{eV}$。
    
    跃迁能量 $\Delta E=54.4\left(1-\tfrac14\right)=40.8\ \mathrm{eV}$，$\lambda=hc/\Delta E=1240/40.8\approx30.4\ \mathrm{nm}$（远紫外）。

!!! example "例 7.2（Zeeman 分裂与谱线数）"
    某原子跃迁 $^2P_{3/2}\to{}^2S_{1/2}$，弱磁场中分裂成几条谱线？

??? note "解答"
    $J=3/2$ 有 $m_J=\pm3/2,\pm1/2$（4 条），$J=1/2$ 有 $m_J=\pm1/2$（2 条）；选择定则 $\Delta m_J=0,\pm1$ 使每条上能级可连 2–3 条下能级，共 6 条（反常 Zeeman 六重线）。
    
    若用 Landé 因子算间隔：$g_{3/2}=4/3$、$g_{1/2}=2/3$，两组间隔不等，故不是三重线。

## 习题

1. 氢原子 $n=3\to2$ 的谱线波长是多少？属于哪个线系？
2. 估算 $Z=30$ 的元素 $K_\alpha$ 线能量，与 $13.6\ \mathrm{eV}\times\frac34(Z-1)^2$ 比较。
3. 双原子分子转动常数 $B=2.0\ \mathrm{cm^{-1}}$，求转动惯量与键长（取约化质量 $1.6\times10^{-27}\ \mathrm{kg}$）。

??? note "习题答案"
    1. $\Delta E=13.6(1/4-1/9)=1.89\ \mathrm{eV}$，$\lambda=1240/1.89\approx656\ \mathrm{nm}$，属 Balmer 系（$H_\alpha$）。
    2. $13.6\times0.75\times29^2\approx8.6\ \mathrm{keV}$，实测约 8.0 keV，偏差来自屏蔽常数并非严格为 1。
    3. $B=2.0\ \mathrm{cm^{-1}}=3.97\times10^{-23}\ \mathrm{J}$，$I=\hbar^2/(2B)\approx2.8\times10^{-46}\ \mathrm{kg\,m^2}$，$r_0=\sqrt{I/\mu}\approx1.3\times10^{-10}\ \mathrm{m}$。

## 相关页面

- 本区目录：[量子物理](index.md)
- [氢原子与角动量](hydrogen.md)：中心力场的严格解。
- [自旋与泡利矩阵](spin.md)：自旋与磁矩。
- [交换对称性与多电子原子](many-electron.md)：Pauli 原理与 Hartree–Fock。
- [量子力学·微扰与散射](../qm/perturbation-scattering.md)：精细结构与选择定则的系统方法。
