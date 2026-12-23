# 表象、绘景与矩阵力学

一个量子态写成什么样子，取决于挑了哪一组基；它的时间依赖挂在哪里，取决于在哪一种绘景里说话。这两个选择都不改变物理预言，却决定了计算是解微分方程还是做矩阵代数。本页先厘清表象与绘景这两层自由，再用谐振子说明矩阵力学为何能替代波动力学，随后引入密度算符与传播子，最后验证测量与坍缩在三种绘景下给出相同的预言。

!!! tip "前置与后续"
    前置：态矢量、谱分解与测量假设见[形式体系与态矢量](formalism.md)，坐标与动量表象的入门版本见[态、表象与测量](cohen-states.md)，谐振子能谱见[一维定态与能谱](cohen-states-stationary.md)。

    后续：相互作用绘景是[定态微扰与散射](perturbation-scattering.md)的工作语言；本页的矩阵力学方法在[角动量与对称性](angular-momentum.md)与[角动量与自旋](cohen-spin.md)中以角动量代数的形式再现。

## 1. 态与算符的表象

ket 本身没有形状，只有选定一组基之后才长出分量。位置表象把 $|\psi\rangle$ 变成波函数、把位置算符 $X$ 变成乘法、动量算符 $P$ 变成微分算符，动量表象把两者对调，能量表象则让哈密顿量成为对角矩阵、时间演化退化成逐项的相位。三者是同一个抽象的三种写法，选哪一个只影响算得快不快。

!!! abstract "定义 1.1（表象与表象变换）"
    选定正交归一基（离散的 $\{|u_n\rangle\}$ 或连续的 $\{|x\rangle\}$）后，分量 $c_n=\langle u_n|\psi\rangle$（排成列矢量 $c$）、波函数 $\psi(x)=\langle x|\psi\rangle$ 与矩阵元 $A_{mn}=\langle u_m|A|u_n\rangle$（构成 $A$ 在该基下的矩阵，仍记作 $A$）、核 $A(x,x')=\langle x|A|x'\rangle$ 构成 $|\psi\rangle$ 与 $A$ 在该基下的**表象**（representation）。另一组离散正交归一基 $\{|v_k\rangle\}$ 的变换矩阵 $W_{ki}=\langle v_k|u_i\rangle$ 满足 $W^\dagger W=WW^\dagger=I$（$I$ 为单位算符），分量与矩阵按 $c'=Wc$、$A'=WAW^\dagger$ 变换；连续基把求和换成积分、$\delta_{mn}$ 换成 $\delta(x-x')$。

!!! abstract "定理 1.1（表象无关的量）"
    设在离散正交归一基下 $W$ 幺正，$A,B$ 为上述矩阵，$c$ 为归一化态的分量列矢量且 $c^\dagger c=1$；记 $A'=WAW^\dagger$、$B'=WBW^\dagger$、$c'=Wc$。则：(i) 期望值不变，$c'^\dagger A'c'=c^\dagger Ac$；(ii) $A'$ 与 $A$ 的谱相同，本征矢按 $W$ 变换；(iii) $[A',B']=W[A,B]W^\dagger$，对易关系与表象选择无关。

??? note "证明"
    **要证**：期望值不变、谱不变、对易子按同一个幺正相似变换变换。

    **已知**：$W^\dagger W=WW^\dagger=I$；$A'=WAW^\dagger$，$B'=WBW^\dagger$，$c'=Wc$。

    **第一步（期望值）**：$c'^\dagger A'c'=c^\dagger W^\dagger WAW^\dagger Wc=c^\dagger Ac$，中间用了 $W^\dagger W=I$。

    **第二步（谱）**：若 $Av=av$（$v\ne0$），则 $A'(Wv)=WAW^\dagger Wv=W(Av)=a(Wv)$，故 $Wv$ 是 $A'$ 属于 $a$ 的本征矢；把 $W$ 换成 $W^\dagger$ 得反向包含，两组本征值相同。

    **第三步（对易子）**：$A'B'-B'A'=WAW^\dagger WBW^\dagger-WBW^\dagger WAW^\dagger=W(AB-BA)W^\dagger$。

    **结论**：期望值、谱与对易关系都不随表象改变，改变的只是分量与矩阵表示。$\square$

由定理 1.1，表象无关的量是期望值、谱和对易关系；具体计算仍要挑一个方便的基。位置基把 $X$ 变成乘法，$P$ 则必须变成微分算符。

!!! abstract "命题 1.1（位置表象中的动量算符）"
    在位置基 $\{|x\rangle\}$ 上 $X|x\rangle=x|x\rangle$、$\langle x|x'\rangle=\delta(x-x')$、$\langle x|\psi\rangle=\psi(x)$。若 $[X,P]=\mathrm{i}\hbar$，则 $P$ 的作用为 $\langle x|P|\psi\rangle=-\mathrm{i}\hbar\,\mathrm{d}\psi/\mathrm{d}x$。

??? note "推导"
    **要证**：$\langle x|P|\psi\rangle=-\mathrm{i}\hbar\,\psi'(x)$。

    **已知**：$X|x\rangle=x|x\rangle$；$[X,P]=\mathrm{i}\hbar$；$\int|x'\rangle\langle x'|\,\mathrm{d}x'=I$；$\int\delta'(x-x')f(x')\,\mathrm{d}x'=f'(x)$。

    **第一步（由对易关系定出核）**：把 $[X,P]=\mathrm{i}\hbar$ 夹在 $\langle x|$ 与 $|x'\rangle$ 之间，左端为 $(x-x')\langle x|P|x'\rangle$，右端为 $\mathrm{i}\hbar\,\delta(x-x')$；用 $y\delta'(y)=-\delta(y)$ 解得 $\langle x|P|x'\rangle=-\mathrm{i}\hbar\,\delta'(x-x')$。

    **第二步（对波函数作用）**：插入完备性，$\langle x|P|\psi\rangle=-\mathrm{i}\hbar\int\delta'(x-x')\psi(x')\,\mathrm{d}x'=-\mathrm{i}\hbar\,\psi'(x)$。

    **第三步（冗余项）**：第一步的解可差 $c\,\delta(x-x')$，它与 $(x-x')$ 相乘为零，不影响对易关系；它给 $P$ 增加实常数 $c$，即平移动量原点，取 $c=0$。

    **结论**：$P=-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$，$X$ 是乘法，两者的对易子还原 $\mathrm{i}\hbar$。$\square$

动量表象里对称地有 $X=\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}p$。哈密顿量在其能量表象中是对角矩阵，时间演化退化成逐项的相位，定态问题之所以总在能量表象里做，原因正在于此。

## 2. 三种绘景

薛定谔绘景把全部时间依赖压在态上，算符一动不动。由于时间演化幺正，把它从态上搬到算符上只是一次相似变换，期望值不变；这样得到的海森堡绘景里，算符满足与经典力学同构的方程。若再把可解的一部分哈密顿量单独演化出去，就得到相互作用绘景：态只被微扰部分驱动，这是做近似时最常用的坐标系。

!!! abstract "定义 2.1（三种绘景）"
    设 $H$ 不显含时间，$U(t)=e^{-\mathrm{i}Ht/\hbar}$；又设 $H=H_0+H_1$，$U_0(t)=e^{-\mathrm{i}H_0t/\hbar}$。**薛定谔绘景**（Schrödinger picture）：$|\psi_S(t)\rangle=U(t)|\psi_S(0)\rangle$，算符 $A_S$ 不随时变。**海森堡绘景**（Heisenberg picture）：态固定为 $|\psi_H\rangle=|\psi_S(0)\rangle$，算符 $A_H(t)=U^\dagger(t)A_SU(t)$。**相互作用绘景**（interaction picture）：$|\psi_I(t)\rangle=U_0^\dagger(t)|\psi_S(t)\rangle$，算符 $A_I(t)=U_0^\dagger(t)A_SU_0(t)$。三者在 $t=0$ 重合。

!!! abstract "定理 2.1（绘景等价性）"
    对任意态、任意可观测量（observable）$A$ 与任意 $t$，三种绘景给出同一期望值：$\langle\psi_S(t)|A_S|\psi_S(t)\rangle=\langle\psi_H|A_H(t)|\psi_H\rangle=\langle\psi_I(t)|A_I(t)|\psi_I(t)\rangle$；若 $A$ 满足 $A^2=A$，则三种绘景给出的相应测量概率也相同。

??? note "证明"
    **要证**：三种绘景的期望值相等，取 $A^2=A$ 时测量概率也相等。

    **已知**：由定义 2.1，$|\psi_H\rangle=U^\dagger|\psi_S\rangle$、$|\psi_S\rangle=U|\psi_H\rangle$、$A_H=U^\dagger A_SU$、$|\psi_S\rangle=U_0|\psi_I\rangle$、$A_I=U_0^\dagger A_SU_0$，且 $U^\dagger U=I$；为简洁，以下用 $|\psi_S\rangle$ 表示 $|\psi_S(t)\rangle$。

    **第一步（薛定谔与海森堡）**：$\langle\psi_S|A_S|\psi_S\rangle=\langle U\psi_H|A_S|U\psi_H\rangle=\langle\psi_H|U^\dagger A_SU|\psi_H\rangle=\langle\psi_H|A_H|\psi_H\rangle$。

    **第二步（薛定谔与相互作用）**：同理把 $U$ 换成 $U_0$，得 $\langle\psi_S|A_S|\psi_S\rangle=\langle\psi_I|A_I|\psi_I\rangle$。

    **第三步（概率）**：若 $A^2=A$，则 $A$ 是投影算子，期望值 $\langle A\rangle$ 就是相应结果的概率；三种绘景的期望值相等，故概率相等。

    **结论**：绘景只重新分配时间依赖的位置，不改变任何物理预言。$\square$

态与算符的相对时间依赖可以自由分配，但插入 $U^\dagger U=I$ 后一切期望值与概率不变。

!!! abstract "定理 2.2（绘景中的运动方程）"
    设 $A$ 可显含时间，记 $(\partial_tA)_H=U^\dagger(\partial_tA_S)U$、$(\partial_tA)_I=U_0^\dagger(\partial_tA_S)U_0$、$H_{1,I}=U_0^\dagger H_1U_0$。则：(i) 海森堡绘景中 $\dfrac{\mathrm{d}A_H}{\mathrm{d}t}=\dfrac{1}{\mathrm{i}\hbar}[A_H,H_H]+(\partial_tA)_H$，其中 $H_H=U^\dagger HU$；若 $A$ 不显含时间且 $[A_S,H]=0$，则 $A_H$ 与 $t$ 无关。(ii) 相互作用绘景中 $\mathrm{i}\hbar\partial_t|\psi_I\rangle=H_{1,I}|\psi_I\rangle$，且 $\dfrac{\mathrm{d}A_I}{\mathrm{d}t}=\dfrac{1}{\mathrm{i}\hbar}[A_I,H_0]+(\partial_tA)_I$。

??? note "证明"
    **要证**：上面两条运动方程，以及 $[A_S,H]=0$、$\partial_tA_S=0$ 时的守恒性。

    **已知**：由定义 2.1，$A_H=U^\dagger A_SU$、$A_I=U_0^\dagger A_SU_0$；$\mathrm{i}\hbar\dot U=HU$，故 $\mathrm{i}\hbar\dot U^\dagger=-U^\dagger H$；$\mathrm{i}\hbar\dot U_0=H_0U_0$，故 $\mathrm{i}\hbar\dot U_0^\dagger=-U_0^\dagger H_0$；$\mathrm{i}\hbar\partial_t|\psi_S\rangle=(H_0+H_1)|\psi_S\rangle$；$U^\dagger U=I$；点表示 $\mathrm{d}/\mathrm{d}t$。

    **第一步（对 $A_H$ 求导）**：$\dot A_H=\dot U^\dagger A_SU+U^\dagger(\partial_tA_S)U+U^\dagger A_S\dot U$；代入 $\dot U$ 与 $\dot U^\dagger$，并在中间插入 $UU^\dagger=I$，得 $\dot A_H=\dfrac{1}{\mathrm{i}\hbar}(A_HH_H-H_HA_H)+(\partial_tA)_H$。

    **第二步（守恒性）**：若 $\partial_tA_S=0$ 且 $[A_S,H]=0$，则 $[A_H,H_H]=U^\dagger[A_S,H]U=0$，故 $\dot A_H=0$。

    **第三步（态方程）**：$\mathrm{i}\hbar\partial_t|\psi_I\rangle=(\mathrm{i}\hbar\dot U_0^\dagger)|\psi_S\rangle+U_0^\dagger(\mathrm{i}\hbar\partial_t|\psi_S\rangle)=-U_0^\dagger H_0|\psi_S\rangle+U_0^\dagger(H_0+H_1)|\psi_S\rangle=U_0^\dagger H_1U_0|\psi_I\rangle=H_{1,I}|\psi_I\rangle$。

    **第四步（算符方程）**：把第一步中的 $U$ 换成 $U_0$、$H$ 换成 $H_0$，即得 $\dot A_I=\dfrac{1}{\mathrm{i}\hbar}[A_I,H_0]+(\partial_tA)_I$。

    **结论**：海森堡绘景把时间依赖搬进算符，相互作用绘景把可解的 $H_0$ 演化吸收掉，态只被 $H_{1,I}$ 驱动。$\square$

海森堡绘景中的算符方程与经典力学的泊松括号结构对应；相互作用绘景只让态被微扰部分驱动，适合做近似。

## 3. 矩阵力学：谐振子的升降算符解法

位置表象把谐振子写成二阶微分方程，求谱要做幂级数分析。矩阵力学只承认 $[X,P]=\mathrm{i}\hbar$，用它构造一对升降算符，让 $H$ 直接变成对角矩阵——谱、归一化因子与矩阵元都不必再解微分方程。这条路线得名**矩阵力学**（matrix mechanics），因为最后剩下的只有算符的矩阵元。

!!! abstract "定义 3.1（升降算符）"
    对质量 $m$、角频率 $\omega$ 的一维谐振子，$H=\dfrac{P^2}{2m}+\dfrac12m\omega^2X^2$。定义**升降算符**（ladder operator）：
    $a=\sqrt{\dfrac{m\omega}{2\hbar}}\left(X+\dfrac{\mathrm{i}P}{m\omega}\right)$、$a^\dagger=\sqrt{\dfrac{m\omega}{2\hbar}}\left(X-\dfrac{\mathrm{i}P}{m\omega}\right)$，并记 $N=a^\dagger a$。其逆为 $X=\sqrt{\dfrac{\hbar}{2m\omega}}(a+a^\dagger)$、$P=\mathrm{i}\sqrt{\dfrac{m\hbar\omega}{2}}(a^\dagger-a)$；由 $[X,P]=\mathrm{i}\hbar$ 得 $[a,a^\dagger]=1$，且 $H=\hbar\omega\left(N+\dfrac12\right)$。

!!! abstract "定理 3.1（数算符的谱与谐振子能谱）"
    对一维谐振子，设 $[a,a^\dagger]=1$、$N=a^\dagger a$。则 $N$ 的本征值恰为 $0,1,2,\dots$；存在满足 $a|0\rangle=0$ 的基态，且 $|n\rangle=\dfrac{(a^\dagger)^n}{\sqrt{n!}}|0\rangle$ 归一、$N|n\rangle=n|n\rangle$；于是 $H$ 的谱为 $E_n=\hbar\omega\left(n+\dfrac12\right)$，每个能级非简并。

??? note "证明"
    **要证**：$N$ 的谱为全体非负整数，$|n\rangle$ 归一且本征值为 $n$。

    **已知**：$[a,a^\dagger]=1$，故 $[N,a]=-a$、$[N,a^\dagger]=a^\dagger$；$N=N^\dagger$，在任一归一化本征矢上 $n=\langle n|N|n\rangle=\lVert a|n\rangle\rVert^2\ge0$。

    **第一步（升降关系）**：$Na|n\rangle=(aN-a)|n\rangle=(n-1)a|n\rangle$，$Na^\dagger|n\rangle=(a^\dagger N+a^\dagger)|n\rangle=(n+1)a^\dagger|n\rangle$。

    **第二步（谱非负且必终止）**：由 $n\ge0$，若 $n>0$ 则 $\lVert a|n\rangle\rVert^2=n>0$，$a|n\rangle$ 是本征值 $n-1$ 的非零本征矢；递降有限步必终止于 $a|0\rangle=0$ 处，此时本征值 $n_0=\lVert a|0\rangle\rVert^2=0$。若 $N$ 有本征值 $\lambda\notin\mathbb{Z}_{\ge0}$，取对应的归一化本征矢 $|\lambda\rangle$，同一递降给出无穷多个 $\lambda-k$，其中必有负值，矛盾。

    **第三步（构造本征矢）**：由 $\lVert a^\dagger|n\rangle\rVert^2=n+1$ 得 $a^\dagger|n\rangle=\sqrt{n+1}|n+1\rangle$，归纳即得 $|n\rangle=(a^\dagger)^n|0\rangle/\sqrt{n!}$ 归一、$N|n\rangle=n|n\rangle$。

    **结论**：能谱为 $\hbar\omega(n+\frac12)$，间隔恒为 $\hbar\omega$，基态能量 $\hbar\omega/2$ 不为零，每个能级非简并。$\square$

能谱的等间距与基态零点能 $\hbar\omega/2$ 是升降算符代数的直接后果，不依赖波函数的具体形状。

!!! abstract "命题 3.1（位置与动量的矩阵元）"
    在数表象（能量表象）中，记 $r$ 为行能级指标，则

    $$\langle r|X|n\rangle=\sqrt{\frac{\hbar}{2m\omega}}\left(\sqrt n\,\delta_{r,n-1}+\sqrt{n+1}\,\delta_{r,n+1}\right),\qquad \langle r|P|n\rangle=\mathrm{i}\sqrt{\frac{m\hbar\omega}{2}}\left(\sqrt{n+1}\,\delta_{r,n+1}-\sqrt n\,\delta_{r,n-1}\right).$$

??? note "证明"
    **要证**：上面两个矩阵元公式。

    **已知**：$X=\sqrt{\frac{\hbar}{2m\omega}}(a+a^\dagger)$、$P=\mathrm{i}\sqrt{\frac{m\hbar\omega}{2}}(a^\dagger-a)$；$a|n\rangle=\sqrt n|n-1\rangle$、$a^\dagger|n\rangle=\sqrt{n+1}|n+1\rangle$。

    **第一步（$X$）**：$\langle r|a|n\rangle=\sqrt n\,\delta_{r,n-1}$、$\langle r|a^\dagger|n\rangle=\sqrt{n+1}\,\delta_{r,n+1}$，代入即得。

    **第二步（$P$）**：$\langle r|a^\dagger|n\rangle-\langle r|a|n\rangle=\sqrt{n+1}\,\delta_{r,n+1}-\sqrt n\,\delta_{r,n-1}$，乘以前因子即得。

    **结论**：$X$ 与 $P$ 只连接相邻能级，其矩阵是三对角的，且 $r=n$ 时对角元为零。$\square$

这两个矩阵把可观测量完全编码成无穷维矩阵：能谱是相应的本征值，跃迁只发生在相邻能级之间。

## 4. 密度算符与混合态

在一个两态系统中，以一半概率处于 $|0\rangle$、一半概率处于 $|1\rangle$ 与处于 $(|0\rangle+|1\rangle)/\sqrt2$ 是两件不同的事，这里 $|0\rangle,|1\rangle$ 是一组正交归一基；前者没有干涉项，后者有。要描述“不知道是哪一个”，必须把概率放到一个算符上；纠缠态的子系没有单独的态矢量，只能用对另一子系统的基取迹（部分迹）得到的约化密度算符描述。

!!! abstract "定义 4.1（密度算符）"
    设系统以概率 $p_i$ 处于归一化纯态 $|\psi_i\rangle$（$p_i\ge0$、$\sum_i p_i=1$），则**密度算符**（density operator，有限维时即密度矩阵）为 $\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|$。它满足 $\rho^\dagger=\rho$、$\operatorname{Tr}\rho=1$（$\operatorname{Tr}$ 为迹）、$\rho$ 半正定；期望值 $\langle A\rangle=\operatorname{Tr}(\rho A)$；在 $H$ 不显含时间时幺正演化 $\rho(t)=U(t)\rho(0)U^\dagger(t)$，即 $\mathrm{i}\hbar\,\mathrm{d}\rho/\mathrm{d}t=[H,\rho]$。记 $P_a$ 为可观测量 $A$ 的本征值 $a$ 对应的投影算子（简并时投到整个本征子空间），测得 $a$ 的概率 $p_a=\operatorname{Tr}(P_a\rho)$，更新为 $\rho\to P_a\rho P_a/p_a$；分解 $(p_i,|\psi_i\rangle)$ 不唯一，例如 $\frac12I$ 可写成任意一组正交归一基的等权混合。

!!! abstract "定理 4.1（纯态的判据）"
    设 $\rho$ 是有限维空间上（或具有离散谱）的密度算符。则 $\operatorname{Tr}\rho^2\le1$；以下四条等价：$\rho$ 描述纯态（pure state）；$\operatorname{Tr}\rho^2=1$；$\rho^2=\rho$；$\rho$ 是秩一投影。其余情形 $\operatorname{Tr}\rho^2<1$，称 $\rho$ 描述混合态（mixed state）。

??? note "证明"
    **要证**：$\operatorname{Tr}\rho^2\le1$，且等号当且仅当 $\rho$ 是秩一投影（纯态）。

    **已知**：$\rho$ 厄米半正定，由谱定理存在正交归一基使 $\rho=\sum_k\lambda_k|k\rangle\langle k|$，$\lambda_k\ge0$，$\sum_k\lambda_k=1$。

    **第一步（用谱写纯度）**：$\operatorname{Tr}\rho^2=\sum_k\lambda_k^2$，且 $\sum_k\lambda_k=1$。

    **第二步（不等式）**：$\sum_k\lambda_k^2\le\left(\sum_k\lambda_k\right)^2=1$，等号当且仅当至多一个 $\lambda_k$ 非零；此时由 $\sum_k\lambda_k=1$ 有唯一 $\lambda=1$，即 $\rho=|k\rangle\langle k|$，它是秩一投影，$\rho^2=\rho$。

    **第三步（逆命题）**：若 $\rho^2=\rho$，则 $\lambda_k^2=\lambda_k$，故 $\lambda_k\in\{0,1\}$，结合 $\sum_k\lambda_k=1$ 仍只有一个 $\lambda=1$，于是 $\operatorname{Tr}\rho^2=1$，$\rho$ 为纯态。

    **结论**：$\operatorname{Tr}\rho^2$ 是“知不知道是哪个态”的单一数字，纯态取 1，两能级完全混合态 $\frac12I$ 取 $\frac12$。$\square$

分解不唯一是混合态的特征；对纯态，任意系综分解都只能包含同一个态（相差相位）。纠缠态的子系统没有单独态矢量，取部分迹得到约化密度算符，其纯度低于 1，这也是密度算符不可缺少的原因。

## 5. 传播子与路径积分

微分语言说“态按薛定谔方程微小地演化”，积分语言说“概率幅是各条路径相位之和”。这就是路径积分（path integral）的出发点。两者等价的关键，是把时间切成许多小段，每段的矩阵元做一次动量积分，合起来的相位正好是 $S/\hbar$，其中 $S$ 为作用量；当 $\hbar\to0$ 时振荡使权重自动集中到经典路径上。

!!! abstract "定义 5.1（传播子）"
    设 $H$ 不显含时间，$U(t,t')=e^{-\mathrm{i}H(t-t')/\hbar}$。**传播子**（propagator）是演化算符的坐标矩阵元 $K(x,t;x',t')=\langle x|U(t,t')|x'\rangle=\sum_n\psi_n(x)\psi_n^*(x')e^{-\mathrm{i}E_n(t-t')/\hbar}$，其中 $H|n\rangle=E_n|n\rangle$、$\psi_n(x)=\langle x|n\rangle$；连续谱时把求和换成积分并对简并指标求和。它满足 $\mathrm{i}\hbar\partial_tK=H_xK$ 与初条件 $K(x,t';x',t')=\delta(x-x')$，其中 $H_x$ 表示把 $H$ 中的 $P$ 换成 $-\mathrm{i}\hbar\partial_x$ 后的微分算符，故 $K$ 是演化方程的基本解。

!!! abstract "定理 5.1（短时核与路径积分表示）"
    (i) 对一维粒子，设 $H=\dfrac{P^2}{2m}+V(x)$（$V$ 为势能）、$\varepsilon\to0$，则对任意相邻位置 $x_k,x_{k+1}$，$\langle x_{k+1}|e^{-\mathrm{i}H\varepsilon/\hbar}|x_k\rangle=\sqrt{\dfrac{m}{2\pi\mathrm{i}\hbar\varepsilon}}\exp\left\{\dfrac{\mathrm{i}\varepsilon}{\hbar}\left[\dfrac{m}{2}\left(\dfrac{x_{k+1}-x_k}{\varepsilon}\right)^2-V(x_k)\right]\right\}+O(\varepsilon^2)$。(ii) 令 $\varepsilon=(t-t')/M$、$t_k=t'+k\varepsilon$、$x_0=x'$、$x_M=x$，在相邻切片间插入位置完备性，则 $M\to\infty$ 给出

    $$K(x,t;x',t')=\int e^{\mathrm{i}S[x]/\hbar}\,\mathcal Dx,\qquad S[x]=\int_{t'}^{t}L(x,\dot x)\,\mathrm{d}t,$$

    其中 $L=\dfrac m2\dot x^2-V(x)$ 为拉格朗日量、$\dot x=\mathrm{d}x/\mathrm{d}t$、$\mathcal Dx$ 为路径测度。

??? note "推导"
    **要证**：(i) 短时核的显式形式；(ii) 切片极限等于路径积分。

    **已知**：动量基 $|p\rangle$（$P|p\rangle=p|p\rangle$）满足完备性 $\int|p\rangle\langle p|\,\mathrm{d}p=I$；$\langle x|p\rangle=e^{\mathrm{i}px/\hbar}/\sqrt{2\pi\hbar}$；$\int e^{-\alpha p^2+\beta p}\,\mathrm{d}p=\sqrt{\pi/\alpha}\,e^{\beta^2/4\alpha}$；把 $e^{-\mathrm{i}H\varepsilon/\hbar}$ 按 $\varepsilon$ 展开到一阶，即把 $V$ 在该阶内看成常数。

    **第一步（短时核）**：插一次动量完备性，得 $\langle x_{k+1}|e^{-\mathrm{i}H\varepsilon/\hbar}|x_k\rangle=\int\mathrm{d}p\,\langle x_{k+1}|p\rangle e^{-\mathrm{i}\varepsilon p^2/2m\hbar}\langle p|x_k\rangle e^{-\mathrm{i}\varepsilon V(x_k)/\hbar}+O(\varepsilon^2)$；代入 $\langle x|p\rangle=e^{\mathrm{i}px/\hbar}/\sqrt{2\pi\hbar}$ 得 $\int\dfrac{\mathrm{d}p}{2\pi\hbar}e^{\mathrm{i}p(x_{k+1}-x_k)/\hbar}e^{-\mathrm{i}\varepsilon p^2/2m\hbar}e^{-\mathrm{i}\varepsilon V(x_k)/\hbar}+O(\varepsilon^2)$，对 $p$ 做高斯积分即得 (i)。

    **第二步（切片与乘积）**：把 $U(t,t')$ 写成 $M$ 个 $e^{-\mathrm{i}H\varepsilon/\hbar}$ 之积，在相邻两片间插入 $\int\mathrm{d}x_k|x_k\rangle\langle x_k|=I$，得到 $M-1$ 重积分与 $M$ 个短时核的乘积。

    **第三步（取极限）**：乘积的指数是 $\dfrac{\mathrm{i}}{\hbar}\sum_k\varepsilon\left[\dfrac m2\dot x_k^2-V(x_k)\right]$，正是黎曼和 $\dfrac{\mathrm{i}}{\hbar}S[x]$；$M\to\infty$ 时前因子 $\left(\dfrac{m}{2\pi\mathrm{i}\hbar\varepsilon}\right)^{M/2}$ 连同积分测度成为路径测度 $\mathcal Dx$。

    **结论**：坐标表象中的演化核等于 $e^{\mathrm{i}S/\hbar}$ 沿所有路径的求和。$\square$

短时核的误差为 $O(\varepsilon^2)$，要求 $V$ 足够光滑且 $\varepsilon$ 足够小；切片数 $M$ 必须趋于无穷，否则误差累积；前因子 $\sqrt{m/(2\pi\mathrm{i}\hbar\varepsilon)}$ 的量纲为长度的倒数，与 $K$ 作为坐标矩阵元的量纲一致。当 $V=0$ 时高斯积分精确给出自由粒子核，误差项为零。

$\hbar\to0$ 时非驻相路径的相位 $S/\hbar$ 剧烈振荡而相互抵消，主要贡献来自 $\delta S=0$ 的经典路径，其作用量 $S_{\mathrm{cl}}$ 给出主相位；控制驻相展开的是无量纲相位 $S/\hbar$。对二次作用量（自由粒子与谐振子），高斯涨落积分可精确算出，$K=F(t)e^{\mathrm{i}S_{\mathrm{cl}}/\hbar}$，其中前因子 $F(t)$ 与路径无关；对一般势，若 $\hbar$ 不小、不同路径的相位差不再远大于 $1$，驻相近似失效。

## 6. 测量与坍缩在三种绘景中的表述

投影测量（projective measurement）的更新不是幺正演化：它把态非线性地投到某个本征子空间。绘景只重新分配时间依赖，理应不碰测量本身；但三种绘景里的“态”定义不同，坍缩（collapse）规则的写法也就不同。要验证的不是写法相同，而是概率与后验预言相同。

!!! abstract "定义 6.1（三种绘景中的投影测量）"
    沿用定义 4.1 的投影算子 $P_a$ 与概率 $p_a$（对纯态 $p_a=\langle\psi_S(t)|P_a|\psi_S(t)\rangle$），记测量刚结束的时刻为 $t^+$。在 $t$ 时刻测量 $A$：薛定谔绘景中后验态 $|\psi_S(t^+)\rangle=P_a|\psi_S(t)\rangle/\sqrt{p_a}$；海森堡绘景中态不动，测量把它替换成新的常矢量 $|\psi_H'\rangle=P_a^H(t)|\psi_H\rangle/\sqrt{p_a}$，其中 $P_a^H(t)=U^\dagger(t)P_aU(t)$；相互作用绘景中 $|\psi_I(t^+)\rangle=P_a^I(t)|\psi_I(t)\rangle/\sqrt{p_a}$，其中 $P_a^I(t)=U_0^\dagger(t)P_aU_0(t)$。若系统用密度算符描述，三种绘景中的密度算符分别记 $\rho_S(t)$、$\rho_H$、$\rho_I(t)$，其联系与态相同。

!!! abstract "定理 6.1（测量的绘景不变性）"
    三种绘景给出同一概率 $p_a$，且 $U(t)|\psi_H'\rangle=|\psi_S(t^+)\rangle$、$U_0(t)|\psi_I(t^+)\rangle=|\psi_S(t^+)\rangle$，后验态描述同一物理态；对密度算符（定义 6.1 中的 $\rho_S,\rho_H,\rho_I$），更新 $\rho\to P_a\rho P_a/p_a$ 在三种绘景中同样成立。

??? note "证明"
    **要证**：三种绘景的 $p_a$ 相同，后验态经相应的幺正变换互相重合；密度算符的更新形式相同。

    **已知**：由定义 2.1，$|\psi_H\rangle=U^\dagger|\psi_S\rangle$、$|\psi_S\rangle=U|\psi_H\rangle$，$P_a^H=U^\dagger P_aU$；$|\psi_S\rangle=U_0|\psi_I\rangle$，$P_a^I=U_0^\dagger P_aU_0$；$U^\dagger U=I$；$P_a$ 是投影算子，$p_a=\operatorname{Tr}(P_a\rho_S)$；$\rho_S=U\rho_HU^\dagger$、$\rho_I=U_0^\dagger\rho_SU_0$；以下省略时间自变量。

    **第一步（概率）**：$\langle\psi_H|P_a^H|\psi_H\rangle=\langle\psi_H|U^\dagger P_aU|\psi_H\rangle=\langle\psi_S|P_a|\psi_S\rangle$；相互作用绘景同理，故三者相同。

    **第二步（后验态）**：$U|\psi_H'\rangle=UU^\dagger P_aU\,U^\dagger|\psi_S(t)\rangle/\sqrt{p_a}=P_a|\psi_S(t)\rangle/\sqrt{p_a}=|\psi_S(t^+)\rangle$；把 $U$ 换成 $U_0$ 即得相互作用绘景。

    **第三步（密度算符）**：在薛定谔绘景中 $p_a=\operatorname{Tr}(P_a\rho_S)$，更新为 $\rho_S^+=P_a\rho_SP_a/p_a$；代入 $\rho_S=U\rho_HU^\dagger$ 与 $P_a^H=U^\dagger P_aU$ 得 $\rho_H^+=P_a^H\rho_HP_a^H/p_a$，且由 $\operatorname{Tr}(P_a\rho_S)=\operatorname{Tr}(P_a^H\rho_H)$ 分母相同。相互作用绘景同理，说明更新法则形式不变。

    **结论**：坍缩规则在三种绘景中只在“作用在哪个对象上”不同，概率与后验态完全一致。$\square$

测量更新不是幺正变换：若 $P_a$ 与 $U(t)$ 不对易，先测量后演化与先演化后测量给出不同态，因此坍缩不能通过换绘景并入演化算符。把测量仪器并入系统做幺正耦合后，整体演化仍幺正，而子系统的密度算符失去非对角元；测量规则正是这一过程的粗粒化描述。

## 例题

记 $\sigma_{x,y,z}$ 为 Pauli 矩阵，满足 $\sigma_x^2=\sigma_y^2=\sigma_z^2=I$、$[\sigma_x,\sigma_y]=2\mathrm{i}\sigma_z$；$\sigma_z$ 的本征态记 $|+\rangle,|-\rangle$，本征值分别为 $+1,-1$，并令 $|+_x\rangle=(|+\rangle+|-\rangle)/\sqrt2$ 为 $\sigma_x$ 的本征值 $+1$ 的本征态。

!!! example "例 1（二能级系统的海森堡绘景）"
    取 $H=\frac{\hbar\omega}{2}\sigma_z$、$A=\sigma_x$，初态 $|\psi(0)\rangle=|+_x\rangle$。求 $|\psi_S(t)\rangle$ 与 $\langle\sigma_x\rangle_t$，再求 $\sigma_x^H(t)$ 并验证两者给出同一期望值。

??? note "解答"
    由 $U(t)=e^{-\mathrm{i}\omega t\sigma_z/2}$，$|\psi_S(t)\rangle=\frac1{\sqrt2}(e^{-\mathrm{i}\omega t/2}|+\rangle+e^{\mathrm{i}\omega t/2}|-\rangle)$；记 $|+\rangle$、$|-\rangle$ 的系数为 $c_+,c_-$，则 $\langle\sigma_x\rangle_t=2\operatorname{Re}(c_+^*c_-)=\cos\omega t$（$\operatorname{Re}$ 为实部），同时 $\langle\sigma_y\rangle_t=\sin\omega t$。

    海森堡绘景中 $\sigma_x^H(t)=e^{\mathrm{i}\omega t\sigma_z/2}\sigma_xe^{-\mathrm{i}\omega t\sigma_z/2}=\sigma_x\cos\omega t-\sigma_y\sin\omega t$（由 $[\sigma_z,\sigma_x]=2\mathrm{i}\sigma_y$ 展开指数可得），在 $|+_x\rangle$ 上给出 $\cos\omega t$，与上式一致；$\sigma_z^H(t)=\sigma_z$ 与时间无关，因为 $[\sigma_z,H]=0$，时间依赖只落在与 $H$ 不对易的分量上。

!!! example "例 2（谐振子的动能与势能）"
    用命题 3.1 的矩阵元计算 $\langle n|X^2|n\rangle$ 与 $\langle n|P^2|n\rangle$，验证势能期望与动能期望都等于 $E_n/2$，并求基态的不确定度乘积 $\Delta X\Delta P$（$\Delta A$ 为 $A$ 的不确定度）。

??? note "解答"
    $\langle n|(a+a^\dagger)^2|n\rangle=\langle n|aa^\dagger|n\rangle+\langle n|a^\dagger a|n\rangle=2n+1$，因为 $a^2$ 与 $(a^\dagger)^2$ 改变能级 2、在该态上期望为零。故 $\langle X^2\rangle=\frac{\hbar}{2m\omega}(2n+1)$，势能期望 $\frac12m\omega^2\langle X^2\rangle=\frac{\hbar\omega}{4}(2n+1)=\frac{E_n}{2}$；同理 $\langle P^2\rangle=\frac{m\hbar\omega}{2}(2n+1)$，动能期望 $\frac{\langle P^2\rangle}{2m}=\frac{E_n}{2}$。

    在 $|n\rangle$ 上，基态 $n=0$：由 $X$、$P$ 只连接相邻能级且对角元为零，$\langle X\rangle=\langle P\rangle=0$；按 $\Delta A=\sqrt{\langle A^2\rangle-\langle A\rangle^2}$ 得 $\langle X^2\rangle=\frac{\hbar}{2m\omega}$、$\langle P^2\rangle=\frac{m\hbar\omega}{2}$，故 $\Delta X\Delta P=\sqrt{\langle X^2\rangle\langle P^2\rangle}=\frac{\hbar}{2}$，取到不确定关系 $\Delta X\Delta P\ge\hbar/2$ 的下界；基态是最小不确定态。

## 习题

1. 设 $X|x\rangle=x|x\rangle$、$\langle x|x'\rangle=\delta(x-x')$，记动量基为 $|p\rangle$，满足 $\langle p|p'\rangle=\delta(p-p')$，并记 $\tilde\psi(p)=\langle p|\psi\rangle$。仿照命题 1.1 的推导，证明在动量表象中 $\langle p|X|\psi\rangle=\mathrm{i}\hbar\,\mathrm{d}\tilde\psi/\mathrm{d}p$，并在该表象中直接验证 $[X,P]=\mathrm{i}\hbar$。

2. 自旋 $1/2$ 的密度算符写成 $\rho=\frac12(I+\boldsymbol n\cdot\boldsymbol\sigma)$，其中 $\boldsymbol n$ 为实矢量且 $|\boldsymbol n|\le1$，$\boldsymbol\sigma=(\sigma_x,\sigma_y,\sigma_z)$ 为 Pauli 矩阵。求 $\rho$ 的本征值与 $\operatorname{Tr}\rho^2$，证明 $\rho$ 为纯态当且仅当 $|\boldsymbol n|=1$，并说明 $\boldsymbol n=0$ 时 $\rho$ 是什么。

??? note "习题答案"
    **1.** 在动量表象中 $P$ 为乘法、$\langle p|p'\rangle=\delta(p-p')$、$\int|p'\rangle\langle p'|\,\mathrm{d}p'=I$。把 $[X,P]=\mathrm{i}\hbar$ 夹在 $\langle p|$ 与 $|p'\rangle$ 之间：$(p'-p)\langle p|X|p'\rangle=\mathrm{i}\hbar\,\delta(p-p')$，故 $\langle p|X|p'\rangle=-\mathrm{i}\hbar\,\delta'(p'-p)$。插入完备性，用 $\int\delta'(p'-p)f(p')\,\mathrm{d}p'=-f'(p)$，得 $\langle p|X|\psi\rangle=\mathrm{i}\hbar\,\mathrm{d}\tilde\psi/\mathrm{d}p$。直接验证：$[X,P]\tilde\psi=\mathrm{i}\hbar\,\mathrm{d}(p\tilde\psi)/\mathrm{d}p-p\,\mathrm{i}\hbar\,\mathrm{d}\tilde\psi/\mathrm{d}p=\mathrm{i}\hbar\tilde\psi$，与 $[X,P]=\mathrm{i}\hbar$ 相符。

    **2.** 由旋转对称性，取 $\boldsymbol n$ 沿 $z$ 轴，则 $\rho=\frac12(I+|\boldsymbol n|\sigma_z)$，本征值为 $\frac{1\pm|\boldsymbol n|}{2}$，且 $\operatorname{Tr}\rho^2=\frac{(1+|\boldsymbol n|)^2+(1-|\boldsymbol n|)^2}{4}=\frac{1+|\boldsymbol n|^2}{2}$。由定理 4.1，纯态当且仅当 $\operatorname{Tr}\rho^2=1$，即 $|\boldsymbol n|=1$，此时 $\boldsymbol n$ 是单位矢量；$|\boldsymbol n|<1$ 时为混合态；$\boldsymbol n=0$ 时 $\rho=\frac12I$，是完全混合态，$\operatorname{Tr}\rho^2=\frac12$。

## 相关页面

- 前置：[形式体系与态矢量](formalism.md)——态矢量、谱分解、测量假设与密度矩阵，本页的直接前置。
- 概览：[态、表象与测量](cohen-states.md)——坐标与动量表象变换的入门版本，可与本页对照。
- 平行主题：[角动量与自旋](cohen-spin.md)——自旋 $1/2$ 的矩阵力学演练，本页升降算符与密度算符的具体例子。
- 进阶：[角动量与对称性](angular-momentum.md)——把升降算符方法推广成角动量代数。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。