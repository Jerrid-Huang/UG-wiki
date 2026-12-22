# 电子自旋与原子能级的精细结构

银原子束在非均匀磁场中只分裂为两条，而轨道磁矩为零的基态氢也给出双分裂，这迫使电子具有内禀的自旋。自旋–轨道耦合与相对论修正使类氢能级在库仑能级上叠加远小于主能级间隔的精细结构；本页从斯特恩–盖拉赫实验出发，建立自旋、总角动量与精细结构的定量图像，再讨论打破狄拉克简并的兰姆移位、电子反常磁矩以及更小的超精细分裂。

!!! tip "前置与后续"
    前置：[单电子原子与光谱](one-electron-atoms.md)（类氢能级与碱金属双线）、[自旋与泡利矩阵](../quantum/spin.md)（自旋与自旋磁矩）、[定态微扰与散射](../qm/perturbation-scattering.md)（一级微扰能移）。
    后续：[Zeeman 效应与 Stark 效应](zeeman-stark.md)（外场中的能级分裂）、[相对论性电子方程与自旋](../qm/dirac-equation.md)（狄拉克方程与自旋）、[原子物理](../quantum/atomic-physics.md)（多电子原子与精细结构）。

## 1. 轨道磁矩与斯特恩–盖拉赫实验

均匀磁场只产生力矩，不能把束流分开；在沿 $z$ 方向有梯度的磁场中，原子所受的平移力正比于磁矩的 $z$ 分量 $\mu_z$，因而能把磁矩的 $z$ 分量分选出来。

!!! abstract "定义 1.1（轨道磁矩）"
    电子绕核运动形成环形电流，磁矩与轨道角动量成正比而反向（$l$ 为轨道角量子数）：

    $$\boldsymbol{\mu}_l=-g_l\frac{\mu_B}{\hbar}\boldsymbol L,\qquad g_l=1,\qquad \mu_{lz}=-m_l\mu_B,\quad m_l=-l,\cdots,l.$$

    共有 $2l+1$ 个取向。玻尔磁子为

    $$\mu_B=\frac{e\hbar}{2m_e}\approx9.274\times10^{-24}\ \mathrm{J\,T^{-1}}\approx5.788\times10^{-5}\ \mathrm{eV\,T^{-1}}.$$

在 $\partial B_z/\partial z\neq0$ 的区域，原子受力 $F_z=\mu_z\,\partial B_z/\partial z$，偏转量正比于 $\mu_z$。按空间量子化，角动量为 $l$ 的原子束应分成 $2l+1$ 条；$l$ 为整数使条数为奇数且总有一条不偏转。

银原子束却只分成偏离中心的两条，说明电子还有一种只有两个取向的内禀角动量，即自旋。更直接的证据是基态氢：其价电子的 $l=0$、轨道磁矩为零，束流仍分裂为两条。银原子的价电子为 $5s$ 电子，$l=0$，其磁性只能来自自旋。

## 2. 电子自旋与自旋磁矩

为解释斯特恩–盖拉赫双分裂与光谱精细结构，乌伦贝克与古兹密特在 1925 年假设电子具有内禀角动量。它不能按经典自转理解：若把电子看成半径 $r_e=e^2/(4\pi\varepsilon_0m_ec^2)\approx2.82\times10^{-15}\ \mathrm m$ 的小球，并令其角动量为 $\hbar/2$，表面速度将达 $\hbar/(2m_er_e)\sim70c$。自旋是相对论量子理论中的内禀自由度，这种经典图像不成立。

!!! abstract "定义 2.1（电子自旋）"
    电子自旋角动量满足

    $$\boldsymbol S^2=s(s+1)\hbar^2,\qquad s=\frac12,\qquad S_z=m_s\hbar,\qquad m_s=\pm\frac12.$$

    沿任意轴测量只得到两个值，$2s+1=2$ 正是斯特恩–盖拉赫双分裂的来源。自旋不能写成空间坐标的函数，需要与 $m_s$ 相配的二分量旋量。

自旋磁矩与轨道磁矩形式相同但 $g$ 因子不同：$\boldsymbol\mu_s=-g_s(\mu_B/\hbar)\boldsymbol S$，$\mu_{sz}=-g_sm_s\mu_B$，$g_s\approx2$。取 $m_s=\pm1/2$，$|\mu_{sz}|\approx\mu_B$，是同样角动量按轨道公式所得值 $\mu_B/2$ 的两倍；旋磁比 $\gamma_s=g_s\mu_B/\hbar\approx e/m_e$ 也是轨道值 $e/(2m_e)$ 的两倍。

精确测量给出 $g_s=2.002319$，记 $a_e=(g_s-2)/2\approx1.1597\times10^{-3}$ 为电子反常磁矩。自旋假设同时解释了银、氢束的双分裂与碱金属光谱的双线结构；其严格基础是相对论性量子理论。

## 3. 自旋–轨道耦合

在电子静止系中，带正电的原子核绕电子运动，在电子处产生磁场；自旋磁矩与该磁场的取向能就是自旋–轨道耦合。经典图像给出的耦合能需要乘上托马斯因子 $1/2$，这是把电子静止系的进动效应换算回实验室系的结果。以下忽略核的反冲（核固定），并记精细结构常数 $\alpha=e^2/(4\pi\varepsilon_0\hbar c)\approx1/137.036$。

!!! abstract "定理 3.1（自旋–轨道耦合能）"
    对中心势 $V(r)$，自旋–轨道耦合的哈密顿量为

    $$H_{ls}=\frac{1}{2m_e^2c^2}\frac1r\frac{\mathrm{d}V}{\mathrm{d}r}\boldsymbol L\cdot\boldsymbol S.$$

    对核电荷 $+Ze$ 的类氢库仑势 $V=-Ze^2/(4\pi\varepsilon_0r)$，它化为

    $$H_{ls}=\frac{Ze^2}{8\pi\varepsilon_0m_e^2c^2r^3}\boldsymbol L\cdot\boldsymbol S.$$

    其一级能移为（$l\neq0$）

    $$\Delta E_{ls}=-E_n\frac{(Z\alpha)^2}{n^2}\frac{n[j(j+1)-l(l+1)-s(s+1)]}{2l(l+1/2)(l+1)},\qquad E_n=-\frac{m_ec^2(Z\alpha)^2}{2n^2},$$

    其中 $n$ 为主量子数，$s=1/2$，$j=l\pm1/2$ 为总角动量量子数（$l=0$ 时只有 $j=1/2$）。$l=0$ 时 $H_{ls}$ 的期望值为零。

??? note "推导"
    **要证**：$H_{ls}=\frac{1}{2m_e^2c^2}\frac1r\frac{\mathrm{d}V}{\mathrm{d}r}\boldsymbol L\cdot\boldsymbol S$，且类氢 $l\neq0$ 的一级能移为定理 3.1 中的 $\Delta E_{ls}$。

    **已知**：（1）在电子静止系中，核电荷 $Ze$ 以 $-\boldsymbol v$ 运动，产生的磁场为 $\boldsymbol B=\frac{1}{4\pi\varepsilon_0c^2}\frac{Ze(-\boldsymbol v)\times\boldsymbol r}{r^3}=\frac{Ze}{4\pi\varepsilon_0m_ec^2r^3}\boldsymbol L$，其中 $\boldsymbol L=\boldsymbol r\times m_e\boldsymbol v$；（2）取 $g_s=2$，自旋磁矩 $\boldsymbol\mu_s\approx-(e/m_e)\boldsymbol S$；（3）托马斯进动把电子静止系中的磁耦合能折半，即实验室系中 $U=U'/2$。

    **第一步（电子静止系）**：$U'=-\boldsymbol\mu_s\cdot\boldsymbol B=\frac{e}{m_e}\boldsymbol S\cdot\boldsymbol B=\frac{Ze^2}{4\pi\varepsilon_0m_e^2c^2r^3}\boldsymbol S\cdot\boldsymbol L$。

    **第二步（变换到实验室系）**：电子在核场中加速，其瞬时静止系相对实验室系有托马斯进动，使耦合能折半：$U=U'/2=\frac{Ze^2}{8\pi\varepsilon_0m_e^2c^2r^3}\boldsymbol S\cdot\boldsymbol L$。又由库仑势 $\frac1r\frac{\mathrm{d}V}{\mathrm{d}r}=\frac{Ze^2}{4\pi\varepsilon_0r^3}$，即得一般形式。

    **第三步（求期望）**：对 $l\neq0$，类氢波函数给出 $\langle r^{-3}\rangle=\frac{Z^3}{a_0^3n^3l(l+1/2)(l+1)}$；记 $\boldsymbol J=\boldsymbol L+\boldsymbol S$，由 $\boldsymbol J^2=\boldsymbol L^2+\boldsymbol S^2+2\boldsymbol L\cdot\boldsymbol S$ 得 $\boldsymbol L\cdot\boldsymbol S=\frac{\hbar^2}{2}[j(j+1)-l(l+1)-s(s+1)]$。代入 $a_0=\frac{\hbar}{m_ec\alpha}$ 与 $E_n=-\frac{m_ec^2(Z\alpha)^2}{2n^2}$ 化简，即得 $\Delta E_{ls}$。

    **结论**：$l\neq0$ 时能级按 $j$ 分裂；$j=l+1/2$ 的 $\boldsymbol L\cdot\boldsymbol S>0$、能级上移，$j=l-1/2$ 时下移；$l=0$ 态不分裂。 $\square$

对类氢 $2p$ 态取 $r\sim4a_0$、$|\boldsymbol L\cdot\boldsymbol S|\sim\hbar^2$，可得 $U\sim10^{-5}\ \mathrm{eV}$，除以玻尔磁子得电子感受到的内磁场约 $0.2\ \mathrm T$。这说明自旋–轨道分裂比主能级小约 $(Z\alpha)^2$ 倍，属于精细结构；分裂随 $Z$ 或有效核电荷迅速增大。能移的正负只取决于 $j=l+1/2$ 还是 $j=l-1/2$，因此单电子原子的 $^{2}P_{3/2}$ 总在 $^{2}P_{1/2}$ 之上。

## 4. 总角动量与光谱项

计入自旋–轨道耦合后，$L_z$ 与 $S_z$ 不再守恒；$L^2$ 与 $S^2$ 仍守恒，轨道与自旋绕总角动量进动，总角动量本身是守恒量。无外场时能量只依赖 $n,l,s,j$，不同磁子能级简并。

!!! abstract "定义 4.1（总角动量与光谱项）"
    轨道与自旋角动量合成总角动量：

    $$\boldsymbol J=\boldsymbol L+\boldsymbol S,\qquad J^2=j(j+1)\hbar^2,\qquad J_z=m_j\hbar.$$

    对单电子 $s=1/2$，$j=l\pm1/2$（$l=0$ 时只有 $j=1/2$），$m_j=m_l+m_s$ 取 $2j+1$ 个值。好量子数为 $n,l,s,j,m_j$；原子态用谱项 $^{2S+1}L_J$ 表示，其中 $S$ 为总自旋量子数、$L$ 为总轨道角动量量子数（单电子时为 $l$），字母按 $L=0,1,2,3,\dots$ 记作 S、P、D、F、…，例如氢的基态为 $1^2S_{1/2}$，第一激发态为 $2^2P_{1/2}$ 与 $2^2P_{3/2}$。

两个角动量 $j_1,j_2$ 耦合时，总角动量量子数取 $j=j_1+j_2,j_1+j_2-1,\cdots,|j_1-j_2|$，共 $2\min(j_1,j_2)+1$ 个值；对单电子 $j_2=s=1/2$，即 $j=l\pm1/2$。耦合前后的独立态数相等：

$$(2j_1+1)(2j_2+1)=\sum_{j=|j_1-j_2|}^{j_1+j_2}(2j+1).$$

由 $j_{\max}=j_1+j_2$ 与态数守恒可解出 $j_{\min}=|j_1-j_2|$，每个 $j$ 多重态的简并度是 $2j+1$。

电偶极跃迁的选择定则为 $\Delta l=\pm1$、$\Delta j=0,\pm1$、$\Delta m_j=0,\pm1$（$j=0\to0$ 禁戒），即上、下能级的 $j$ 之差不能超过 1。

## 5. 精细结构、狄拉克公式与兰姆移位

上节的自旋–轨道耦合只是 $(Z\alpha)^2$ 阶修正的一部分，同阶还有相对论动能修正与达尔文项（只作用于 $l=0$ 的 s 态）。类氢中电子速度 $v\sim Z\alpha c$，相对论效应可按 $v^2/c^2\sim(Z\alpha)^2$ 展开；能移与 $E_n$ 之比为 $(Z\alpha)^2/n^2$ 量级，这正是“精细结构常数”得名的原因。

!!! abstract "定理 5.1（类氢原子的精细结构）"
    在核固定、点核近似下，相对 $(Z\alpha)^2$ 阶，类氢能级为

    $$\Delta E_{nj}=-E_n\frac{(Z\alpha)^2}{n^2}\left(\frac34-\frac{n}{j+1/2}\right),\qquad E_{nj}=E_n+\Delta E_{nj},\qquad E_n=-\frac{m_ec^2(Z\alpha)^2}{2n^2}.$$

    点核库仑势的狄拉克方程精确给出

    $$E_{nj}=m_ec^2\left\{\left[1+\frac{(Z\alpha)^2}{\left(n-j-\frac12+\sqrt{(j+\frac12)^2-(Z\alpha)^2}\right)^2}\right]^{-1/2}-1\right\}.$$

    它只含 $n$ 与 $j$，所以同一 $n$、$j$ 而 $l$ 不同的能级（如 $2^2S_{1/2}$ 与 $2^2P_{1/2}$）在狄拉克理论中严格简并，而 $2^2P_{3/2}$ 高于 $2^2P_{1/2}$。

??? note "推导"
    **要证**：把狄拉克精确能级按 $x\equiv Z\alpha\ll1$ 展开到 $x^4$ 阶，得到上述微扰公式。

    **已知**：（1）精确能级 $E_{nj}$ 如上；（2）记 $k=j+1/2$，则分母中的 $n_r=n-k+\sqrt{k^2-x^2}$；（3）二项式展开 $(1+u)^{-1/2}=1-\frac u2+\frac{3u^2}{8}+\cdots$。

    **第一步（展开 $n_r$）**：$\sqrt{k^2-x^2}=k\sqrt{1-x^2/k^2}=k-\frac{x^2}{2k}+\cdots$，所以 $n_r=n-\frac{x^2}{2k}+\cdots$。

    **第二步（展开 $x^2/n_r^2$）**：把 $u=x^2/n_r^2$ 保留到 $x^4$ 阶，得 $u\approx\frac{x^2}{n^2}\left(1+\frac{x^2}{nk}\right)$。

    **第三步（展开能量）**：$E_{nj}+m_ec^2=m_ec^2\left[1-\frac{x^2}{2n^2}-\frac{x^4}{2n^3k}+\frac{3x^4}{8n^4}+\cdots\right]$，即 $E_{nj}=E_n+\frac{m_ec^2(Z\alpha)^4}{2n^4}\left(\frac34-\frac{n}{k}\right)+\cdots$，与微扰公式一致。

    **结论**：到 $x^4$ 阶，$E_{nj}$ 只依赖 $n$ 与 $j$，简并结构由 $j$ 决定。 $\square$

在非相对论库仑能级基础上按 $(Z\alpha)^2$ 阶计入相对论修正，三项分别是：相对论动能 $\Delta E_T=-E_n\frac{(Z\alpha)^2}{n^2}\left(\frac34-\frac{n}{l+1/2}\right)$、自旋–轨道项 $\Delta E_{ls}$（定理 3.1）与达尔文项 $\Delta E_{\mathrm D}=-E_n\frac{(Z\alpha)^2}{n}$（只对 $l=0$ 的 s 态非零）。

对 $l\neq0$，达尔文项为零，前两项相加并利用 $j=l\pm1/2$ 即得定理 5.1；对 $l=0$，$j=1/2$，$H_{ls}$ 的期望值为零，但 $\Delta E_T$ 与 $\Delta E_{\mathrm D}$ 均不为零，二者之和仍给出同一公式。因此精细结构能级按 $j$ 排列而不是按 $l$ 排列，$l$ 只在标记光谱项和决定选择定则时出现。

兰姆移位打破狄拉克简并。1947 年兰姆等人的微波波谱实验测得 $2^2S_{1/2}$ 比 $2^2P_{1/2}$ 高约 $1000\ \mathrm{MHz}$，精确值为 $1057.8\ \mathrm{MHz}=0.0353\ \mathrm{cm^{-1}}$，约为 $2^2P$ 精细分裂 $0.365\ \mathrm{cm^{-1}}$（$10.95\ \mathrm{GHz}$）的十分之一；$1^2S_{1/2}$ 的移位约 $8173\ \mathrm{MHz}$。它来自电子自能与真空极化，不能由狄拉克方程解释。

??? note "说明"
    量子电动力学（QED）中兰姆移位的两个主要来源是电子自能与真空极化。自能来自电子发射并重吸收虚光子，s 态在核处的概率密度 $|\psi(0)|^2$ 较大，移位最显著；真空极化来自虚电子–正电子对屏蔽核电荷，同样对 s 态影响更大。二者都是比精细结构高一个 $\alpha$ 的辐射修正，量级约 $\alpha^5m_ec^2$，需在重整化场论中计算；它们不由狄拉克方程给出。

狄拉克方程还给出电子自旋 $g_s=2$；实验值 $g_s=2(1+a_e)$ 中的 $a_e\approx1.1597\times10^{-3}$ 来自 QED 辐射修正，首项 $\alpha/(2\pi)\approx1.161\times10^{-3}$ 与实验接近，高阶修正补齐余下差额；这部分不能由狄拉克方程得到。

Hα 线（$n=3\to2$）的真空波长约 $656.5\ \mathrm{nm}$，波数约 $15233\ \mathrm{cm^{-1}}$，是检验精细结构的最早窗口。它的七条允许电偶极跃迁在狄拉克理论中只有五条不同谱线，双线间隔主要为 $0.329\ \mathrm{cm^{-1}}$；计入兰姆移位后，原本重合的谱线对分开，可解释双线间隔比狄拉克理论小约 $0.010\ \mathrm{cm^{-1}}$ 的精密测量偏差。

碱金属的共振双线来自 $np\,^2P_{1/2,3/2}\to ns\,^2S_{1/2}$ 跃迁，价电子穿透原子实使有效核电荷增大，分裂比氢大得多：Li、Na、K、Rb、Cs 的共振双线间隔依次为 $0.34$、$17.2$、$57.7$、$237.6$、$554.1\ \mathrm{cm^{-1}}$。类氢铀离子 $\mathrm{U}^{91+}$ 的 $2p$ 分裂可达约 $4.5\ \mathrm{keV}$，量级与 $(Z\alpha)^4$ 标度一致。

## 6. 超精细结构

原子核由核子组成，核子的自旋与轨道运动合成核自旋 $\boldsymbol I$（量子数 $I$）；核磁矩约为电子磁矩的 $m_e/m_p$ 量级（$m_e/m_p\approx1/1836$，$m_p$ 为质子质量），因而超精细分裂比精细结构再小约 $m_e/m_p$ 倍，称为超精细结构。核的电四极矩还可与核外电场梯度耦合，但 $I=0,1/2$ 或 $J=0,1/2$ 时这一效应消失。

!!! abstract "定理 6.1（磁超精细分裂）"
    设核自旋为 $\boldsymbol I$、电子总角动量为 $\boldsymbol J$，磁超精细耦合等效为 $H_{hf}=A\boldsymbol I\cdot\boldsymbol J$。记总角动量 $\boldsymbol F=\boldsymbol I+\boldsymbol J$，$F$ 取 $I+J,I+J-1,\cdots,|I-J|$，则

    $$\Delta E_F=\frac a2[F(F+1)-J(J+1)-I(I+1)],\qquad a=A\hbar^2.$$

    对氢原子基态 $1^2S_{1/2}$，$I=J=1/2$，$F=1$ 与 $0$；$F=1$ 的能移为 $+a/4$，$F=0$ 为 $-3a/4$，间隔为 $a$，且

    $$a=\frac43g_I\frac{m_e}{m_p}m_ec^2\alpha^4.$$

    取质子 $g_I=5.5857$，得 $a\approx5.87\times10^{-6}\ \mathrm{eV}$，对应跃迁频率约 $1.42\ \mathrm{GHz}$、波长约 $21\ \mathrm{cm}$。

??? note "推导"
    **要证**：由 $H_{hf}=A\boldsymbol I\cdot\boldsymbol J$ 得 $\Delta E_F$ 的表达式，并确定氢基态 $F=1,0$ 的能移与间隔 $a$。

    **已知**：（1）$\boldsymbol F=\boldsymbol I+\boldsymbol J$，且 $I^2=I(I+1)\hbar^2$、$J^2=J(J+1)\hbar^2$、$F^2=F(F+1)\hbar^2$；（2）氢基态 $I=J=1/2$；（3）对 s 态，费米接触相互作用给出 $a=\frac43g_I\frac{m_e}{m_p}m_ec^2\alpha^4$，取 $g_I=5.5857$、$m_e/m_p=1/1836$。

    **第一步（角动量平方）**：$\boldsymbol F^2=(\boldsymbol I+\boldsymbol J)^2=\boldsymbol I^2+\boldsymbol J^2+2\boldsymbol I\cdot\boldsymbol J$，故 $\boldsymbol I\cdot\boldsymbol J=\frac{\hbar^2}{2}[F(F+1)-I(I+1)-J(J+1)]$。

    **第二步（代入耦合能）**：$\Delta E_F=A\boldsymbol I\cdot\boldsymbol J=\frac a2[F(F+1)-I(I+1)-J(J+1)]$。

    **第三步（氢基态与数值）**：$F=1$ 时 $\Delta E_1=\frac a2(2-\frac34-\frac34)=\frac a4$；$F=0$ 时 $\Delta E_0=\frac a2(0-\frac34-\frac34)=-\frac{3a}4$，间隔为 $a$。代入 $m_ec^2=5.11\times10^5\ \mathrm{eV}$、$\alpha^4=2.83\times10^{-9}$ 与已知（3）得 $a\approx5.87\times10^{-6}\ \mathrm{eV}$，即频率 $a/h\approx1.42\ \mathrm{GHz}$、波长 $21\ \mathrm{cm}$。

    **结论**：超精细能级由 $F$ 标记，间隔由 $a$ 决定；氢 $1s$ 的 $F=0\leftrightarrow1$ 跃迁给出 $21\ \mathrm{cm}$ 射电谱线。 $\square$

对 $l=0$ 的 s 态，电子在核处的概率密度 $|\psi(0)|^2$ 不为零，费米接触项是超精细分裂的主项；对 $l\neq0$，接触项为零，偶极–偶极与轨道项给出较小的贡献。

氢的 $21\ \mathrm{cm}$ 线是 $1^2S_{1/2}$ 中 $F=0$ 与 $F=1$ 之间的自旋翻转跃迁，是射电天文测量中性氢分布的主要工具；实验室频率为 $1.420405751767\ \mathrm{GHz}$。

铯基态 $^{133}\mathrm{Cs}$ 的 $I=7/2$、$J=1/2$，$F=3$ 与 $4$ 的间隔约为 $9.192631770\ \mathrm{GHz}$；国际单位制把这条跃迁振荡 $9192631770$ 次的时间定义为 $1\ \mathrm{s}$。核四极矩引起的分裂只在 $I\ge1$ 且 $J\ge1$ 时出现，铯基态 $J=1/2$ 因而只有磁偶极项。

## 例题

!!! example "例 7.1（斯特恩–盖拉赫束流的偏转）"
    在温度 $T=1000\ \mathrm K$ 的原子炉中射出银原子束，穿过长 $d=3.5\ \mathrm{cm}$、磁场梯度 $\partial B_z/\partial z=10\ \mathrm{T\,cm^{-1}}$ 的非均匀磁场。设银原子磁矩的 $z$ 分量来自电子自旋，求每束的偏转量和两束的间距。

??? note "解答"
    自旋 $g_s\approx2$、$m_s=\pm1/2$，故 $\mu_{sz}=\mp\mu_B$，力的大小为 $\mu_B\,\partial B_z/\partial z$，两束向相反方向偏转。取炉内原子的典型速率满足 $\frac12Mv^2=\frac32k_{\mathrm B}T$（$M$ 为银原子质量），用 $v_x\approx v$、穿越时间 $t=d/v_x$ 作量级估计，偏转量

    $$\Delta z=\frac12\frac{F_z}{M}t^2=\frac{\mu_B\,(\partial B_z/\partial z)\,d^2}{6k_{\mathrm B}T}.$$

    代入 $\mu_B=9.274\times10^{-24}\ \mathrm{J\,T^{-1}}$、$k_{\mathrm B}=1.381\times10^{-23}\ \mathrm{J\,K^{-1}}$、$d=0.035\ \mathrm{m}$、梯度 $1000\ \mathrm{T\,m^{-1}}$，得 $\Delta z\approx1.4\times10^{-4}\ \mathrm{m}$。每束偏 $0.14\ \mathrm{mm}$，两束间距约 $0.3\ \mathrm{mm}$，这正是早期实验难以分辨的原因。

!!! example "例 7.2（氢 2P 的精细分裂）"
    计算氢原子 $2^2P_{3/2}$ 与 $2^2P_{1/2}$ 的能量差，用 $\mathrm{eV}$、$\mathrm{cm^{-1}}$ 和 $\mathrm{GHz}$ 表示，并说明兰姆移位的相对大小。

??? note "解答"
    $E_2=-13.6/4=-3.4\ \mathrm{eV}$，$\alpha^2\approx5.33\times10^{-5}$。由定理 5.1，$j=1/2$ 时 $\Delta E_{2,1/2}=-E_2\frac{\alpha^2}{4}\left(\frac34-2\right)\approx-5.66\times10^{-5}\ \mathrm{eV}$；$j=3/2$ 时 $\Delta E_{2,3/2}\approx-1.13\times10^{-5}\ \mathrm{eV}$。两者相差 $4.53\times10^{-5}\ \mathrm{eV}$，即 $0.365\ \mathrm{cm^{-1}}$ 或 $10.95\ \mathrm{GHz}$。

    兰姆移位使 $2^2S_{1/2}$ 比 $2^2P_{1/2}$ 高 $1057.8\ \mathrm{MHz}=0.0353\ \mathrm{cm^{-1}}$，约为上述 $2P$ 精细分裂的 $1/10$；它打破狄拉克理论中 $2^2S_{1/2}$ 与 $2^2P_{1/2}$ 的严格简并。

!!! example "例 7.3（钠双线的间隔与内磁场）"
    钠的共振双线为 D2 线 $588.995\ \mathrm{nm}$ 与 D1 线 $589.592\ \mathrm{nm}$。求两条谱线的波数间隔，并估计价电子感受到的内磁场。

??? note "解答"
    $\Delta\tilde\nu=\frac1{\lambda_{\mathrm{D2}}}-\frac1{\lambda_{\mathrm{D1}}}=\frac{\lambda_{\mathrm{D1}}-\lambda_{\mathrm{D2}}}{\lambda_{\mathrm{D2}}\lambda_{\mathrm{D1}}}$。取 $\lambda_{\mathrm{D2}}=5.88995\times10^{-5}\ \mathrm{cm}$、$\lambda_{\mathrm{D1}}=5.89592\times10^{-5}\ \mathrm{cm}$，得 $\Delta\tilde\nu\approx17.2\ \mathrm{cm^{-1}}$，即 $\Delta E=hc\Delta\tilde\nu\approx2.13\times10^{-3}\ \mathrm{eV}$（$\Delta\nu\approx5.16\times10^{11}\ \mathrm{Hz}$）。

    按 $\Delta E\approx2\mu_BB_{\mathrm{in}}$ 估计，$B_{\mathrm{in}}\approx\frac{2.13\times10^{-3}}{2\times5.788\times10^{-5}}\ \mathrm T\approx18.4\ \mathrm T$。这来自 $3p$ 电子的自旋–轨道耦合，远大于一般实验室磁场，说明碱金属双线不是外场引起的。

## 习题

1. 用精细结构公式计算氢原子 $n=3$ 的 $j=1/2$ 与 $j=3/2$ 能级的能量修正之差，并化为 $\mathrm{cm^{-1}}$ 与 $\mathrm{GHz}$。
2. 对氢原子 $1^2S_{1/2}$ 态，指出相对论动能、自旋–轨道与达尔文三项修正是否为零，并求总精细结构能移（以 $\mathrm{eV}$ 表示）。
3. 对氢原子基态 $1^2S_{1/2}$，写出 $F$ 的可能取值与相应能移，并利用 $a=\frac43g_I\frac{m_e}{m_p}m_ec^2\alpha^4$ 估算超精细跃迁的频率与波长；取 $g_I=5.5857$、$m_e/m_p=1/1836$，并与实验室值 $1.420405751767\ \mathrm{GHz}$ 比较。

??? note "习题答案"
    **1.** $E_3=-13.6/9\approx-1.512\ \mathrm{eV}$，$\alpha^2/9\approx5.92\times10^{-6}$。$j=1/2$：$\Delta E_{3,1/2}=-E_3\frac{\alpha^2}{9}\left(\frac34-3\right)\approx-2.01\times10^{-5}\ \mathrm{eV}$；$j=3/2$：$\Delta E_{3,3/2}\approx-6.71\times10^{-6}\ \mathrm{eV}$。差值为 $1.34\times10^{-5}\ \mathrm{eV}$，即 $0.108\ \mathrm{cm^{-1}}$、约 $3.24\ \mathrm{GHz}$。

    **2.** $1^2S_{1/2}$ 的 $l=0$、$j=1/2$。自旋–轨道项 $\Delta E_{ls}=0$；相对论动能 $\Delta E_T=-E_1\alpha^2(\frac34-2)\approx-9.06\times10^{-4}\ \mathrm{eV}$；达尔文项 $\Delta E_{\mathrm D}=-E_1\alpha^2\approx+7.25\times10^{-4}\ \mathrm{eV}$。三项之和为 $-1.81\times10^{-4}\ \mathrm{eV}$，与定理 5.1 取 $n=1,j=1/2$ 的结果一致。

    **3.** $I=1/2$、$J=1/2$，故 $F=1,0$；$F=1$ 能移 $+a/4$，$F=0$ 能移 $-3a/4$，间隔为 $a$。代入 $m_ec^2=5.11\times10^5\ \mathrm{eV}$、$\alpha^4=2.83\times10^{-9}$，得 $a\approx5.87\times10^{-6}\ \mathrm{eV}$。频率 $\nu=a/h\approx1.42\times10^9\ \mathrm{Hz}$，波长 $\lambda=hc/a\approx21\ \mathrm{cm}$，与实验室值 $1.420405751767\ \mathrm{GHz}$ 在三位有效数字内一致。

## 相关页面

- 先修：[自旋与泡利矩阵](../quantum/spin.md)、[氢原子与角动量](../quantum/hydrogen.md)、[定态微扰与散射](../qm/perturbation-scattering.md)
- 后续：[相对论性电子方程与自旋](../qm/dirac-equation.md)、[角动量相加与 Clebsch–Gordan 系数](../qm/angular-momentum-coupling.md)、[原子物理](../quantum/atomic-physics.md)
- 相关：[稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](../electromagnetism/magnetostatics.md)、[交换对称性与多电子原子](../quantum/many-electron.md)
- 本区：[原子模型的发展](atomic-models.md)（原子结构的实验基础）、[Zeeman 效应与 Stark 效应](zeeman-stark.md)（外场中的磁子能级分裂）、[X 射线谱与 Moseley 定律](x-rays.md)（内壳层精细结构与双线）
