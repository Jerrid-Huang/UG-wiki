# 表象、绘景与矩阵力学

一个量子态写成什么样子，取决于挑了哪一组基；它的时间依赖挂在哪里，取决于在哪一种绘景里说话。这两个选择都不改变物理预言，却决定了计算是解微分方程还是做矩阵代数。本页先厘清表象与绘景这两层自由，再用谐振子说明矩阵力学为何能替代波动力学；随后引入密度算符、传播子与路径积分，最后把测量与塌缩放进三种绘景，验证它们给出的实验预言完全一致。

!!! tip "前置与后续"
    前置：态矢量、谱分解与测量假设见[形式体系与态矢量](formalism.md)，基变换与坐标、动量表象的入门版本见[态、表象与测量](cohen-states.md)。

    后续：相互作用绘景是[定态微扰与散射](perturbation-scattering.md)的工作语言，升降算符方法在[角动量与对称性](angular-momentum.md)与[角动量与自旋](cohen-spin.md)中以角动量代数的形式再现。

## 1. 态与算符的表象

ket 本身没有形状，只有选定一组基之后才长出分量。位置表象把 $|\psi\rangle$ 变成波函数、把 $P$ 变成微分算子，动量表象把两者对调，能量表象则让哈密顿量成为对角矩阵，时间演化退化成逐项的相位。三者是同一个抽象的三种写法，选哪一个只影响算得快不快。

!!! abstract "定义 1.1（表象与表象变换）"
    选定正交归一基（离散的 $\{|u_n\rangle\}$ 或连续的 $\{|x\rangle\}$）后，分量 $c_n=\langle u_n|\psi\rangle$、$\psi(x)=\langle x|\psi\rangle$ 与矩阵元 $A_{mn}=\langle u_m|A|u_n\rangle$、核 $A(x,x')=\langle x|A|x'\rangle$ 构成 $|\psi\rangle$ 与 $A$ 在该基下的**表象**（representation）。两组正交归一基之间的变换由 $U_{ki}=\langle v_k|u_i\rangle$ 给出，$U^{\dagger}U=UU^{\dagger}=I$，分量与矩阵按 $c'=Uc$、$A'=UAU^{\dagger}$ 变换。

!!! abstract "定理 1.1（表象无关的量）"
    设 $U$ 幺正，$A'=UAU^{\dagger}$、$B'=UBU^{\dagger}$、$|\psi'\rangle=U|\psi\rangle$。则：(i) 期望值不变，$\langle\psi'|A'|\psi'\rangle=\langle\psi|A|\psi\rangle$；(ii) $A'$ 与 $A$ 的谱相同，本征矢量按 $|a'\rangle=U|a\rangle$ 对应；(iii) $[A',B']=U[A,B]U^{\dagger}$，即对易关系与表象的选择无关。

??? note "证明"
    **要证**：期望值不变、谱不变、对易子按同一个幺正变换变换。

    **已知**：$U^{\dagger}U=UU^{\dagger}=I$；$A'=UAU^{\dagger}$，$B'=UBU^{\dagger}$；$|\psi'\rangle=U|\psi\rangle$。

    **第一步（期望值）**：在 $\langle\psi'|A'|\psi'\rangle=\langle U\psi|UAU^{\dagger}|U\psi\rangle$ 中间插入两次 $U^{\dagger}U=I$，得 $\langle\psi|U^{\dagger}UAU^{\dagger}U|\psi\rangle=\langle\psi|A|\psi\rangle$。

    **第二步（谱）**：若 $A|a\rangle=a|a\rangle$，则 $A'(U|a\rangle)=UAU^{\dagger}U|a\rangle=U(A|a\rangle)=a(U|a\rangle)$，故 $U|a\rangle$ 是 $A'$ 属于 $a$ 的本征矢；把 $U$ 换成 $U^{\dagger}$ 得反向包含，两组本征值因而相同。

    **第三步（对易子）**：$A'B'-B'A'=UAU^{\dagger}UBU^{\dagger}-UBU^{\dagger}UAU^{\dagger}=U(AB-BA)U^{\dagger}$。

    **结论**：三条都是插入 $U^{\dagger}U=I$ 的同一操作，谱、概率与对易关系不随表象改变，改变的只是分量。$\square$

连续基与离散基的差别只在于求和换成积分、$\delta_{mn}$ 换成 $\delta(x-x')$。位置基上 $X$ 是乘法，$P$ 就不能再是乘法，它必须变成导数，而这一点可以只从对易关系推出来。

!!! abstract "命题 1.1（位置表象中的动量算符）"
    在位置基 $\{|x\rangle\}$ 上 $X|x\rangle=x|x\rangle$、$\langle x|x'\rangle=\delta(x-x')$、$\langle x|\psi\rangle=\psi(x)$。若 $[X,P]=i\hbar$，则 $P$ 的作用为 $\langle x|P|\psi\rangle=-i\hbar\,d\psi/dx$。

??? note "推导"
    **要证**：$\langle x|P|\psi\rangle=-i\hbar\,\psi'(x)$。

    **已知**：(1) $X|x\rangle=x|x\rangle$；(2) $[X,P]=i\hbar$；(3) $\int|x'\rangle\langle x'|\,dx'=1$；(4) $\int\delta'(x-x')f(x')\,dx'=f'(x)$。

    **第一步（由对易关系定出核）**：把 (2) 夹在 $\langle x|$ 与 $|x'\rangle$ 之间，左端为 $(x-x')\langle x|P|x'\rangle$，右端为 $i\hbar\delta(x-x')$。用 $y\delta'(y)=-\delta(y)$ 解得 $\langle x|P|x'\rangle=-i\hbar\delta'(x-x')$。

    **第二步（对波函数作用）**：插入 (3)，$\langle x|P|\psi\rangle=\int\langle x|P|x'\rangle\psi(x')\,dx'=-i\hbar\int\delta'(x-x')\psi(x')\,dx'$，再用 (4) 即得 $-i\hbar\psi'(x)$。

    **第三步（冗余项）**：第一步的解可差一个 $c\,\delta(x-x')$，它与 $(x-x')$ 相乘为零，因而不影响 (2)；它的唯一作用是给波函数乘上实常数 $c$，属于相位约定，取 $c=0$。

    **结论**：$P=-i\hbar\,d/dx$，$X$ 是乘法，两者的对易子恰好还原 $i\hbar$。$\square$

动量表象里对称地有 $X=i\hbar\,d/dp$（见习题 1）；能量表象里 $H$ 对角、$U(t)$ 的矩阵元是 $\delta_{mn}e^{-iE_nt/\hbar}$，连续谱时把 $\delta_{mn}$ 换成 $\delta(E-E')$。定态问题之所以总在能量表象里做，是因为此时演化只剩相位。

## 2. 绘景：把时间依赖搬来搬去

薛定谔绘景把全部时间依赖压在态上，算符一动不动。可是 $U(t)$ 是幺正的，把它从态上搬到算符上只是一次相似变换，期望值不变；这样得到的海森堡绘景里，算符满足与经典力学同构的方程。再把可解的 $H_0$ 演化单独搬走，就得到相互作用绘景：态只被微扰 $V$ 驱动，这是做近似时唯一舒服的坐标系。

!!! abstract "定义 2.1（三种绘景）"
    设 $H$ 不显含时间，$U(t)=e^{-iHt/\hbar}$；设 $H=H_0+V$，$U_0(t)=e^{-iH_0t/\hbar}$。**薛定谔绘景**：$|\psi_S(t)\rangle=U(t)|\psi_S(0)\rangle$，算符 $A_S$ 不随时变。**海森堡绘景**：态固定为 $|\psi_H\rangle=|\psi_S(0)\rangle$，算符 $A_H(t)=U^{\dagger}(t)A_SU(t)$。**相互作用绘景**：$|\psi_I(t)\rangle=U_0^{\dagger}(t)|\psi_S(t)\rangle$，算符 $A_I(t)=U_0^{\dagger}(t)A_SU_0(t)$。三者在 $t=0$ 时重合。

!!! abstract "定理 2.1（绘景等价性）"
    对任意态、任意可观测量 $A$ 与任意 $t$，三种绘景给出同一期望值：$\langle\psi_S|A_S|\psi_S\rangle=\langle\psi_H|A_H|\psi_H\rangle=\langle\psi_I|A_I|\psi_I\rangle$，从而给出同一组测量概率。

??? note "证明"
    **要证**：三种绘景的期望值相等，把 $A$ 换成投影 $P_a$ 后概率也相等。

    **已知**：$|\psi_H\rangle=U^{\dagger}|\psi_S\rangle$ 且 $|\psi_S\rangle=U|\psi_H\rangle$；$A_H=U^{\dagger}A_SU$；$|\psi_S\rangle=U_0|\psi_I\rangle$；$A_I=U_0^{\dagger}A_SU_0$；$U^{\dagger}U=I$。

    **第一步（薛定谔对海森堡）**：$\langle\psi_S|A_S|\psi_S\rangle=\langle U\psi_H|A_S|U\psi_H\rangle=\langle\psi_H|U^{\dagger}A_SU|\psi_H\rangle=\langle\psi_H|A_H|\psi_H\rangle$。

    **第二步（薛定谔对相互作用）**：同理 $\langle\psi_S|A_S|\psi_S\rangle=\langle U_0\psi_I|A_S|U_0\psi_I\rangle=\langle\psi_I|U_0^{\dagger}A_SU_0|\psi_I\rangle=\langle\psi_I|A_I|\psi_I\rangle$。

    **第三步（概率）**：取 $A=P_a$，期望值就是概率 $\langle P_a\rangle$；三者相等意味着每一种测量结果在三种绘景中出现的机会相同。

    **结论**：绘景只重新分配时间依赖的位置，不改变任何可观测量。$\square$

!!! abstract "定理 2.2（海森堡方程）"
    $\dfrac{dA_H}{dt}=\dfrac{1}{i\hbar}[A_H,H_H]+\left(\dfrac{\partial A}{\partial t}\right)_H$，其中 $H_H=U^{\dagger}HU$。若 $A$ 不显含时间且 $[A_S,H]=0$，则 $A_H$ 与 $t$ 无关。

??? note "证明"
    **要证**：上式成立，并在 $[A_S,H]=0$、$\partial_tA=0$ 时给出守恒量。

    **已知**：$i\hbar\dot U=HU$，取其共轭得 $i\hbar\dot U^{\dagger}=-U^{\dagger}H$；$A_H=U^{\dagger}A_SU$；$H_H=U^{\dagger}HU$；$UU^{\dagger}=I$。

    **第一步（对 $A_H$ 求导）**：$\dot A_H=\dot U^{\dagger}A_SU+U^{\dagger}(\partial_tA_S)U+U^{\dagger}A_S\dot U$。

    **第二步（代入 $\dot U$ 与 $\dot U^{\dagger}$）**：前两项相加得 $\dfrac{1}{i\hbar}\left(U^{\dagger}A_SHU-U^{\dagger}HA_SU\right)$，在中间插入 $UU^{\dagger}=I$，即 $\dfrac{1}{i\hbar}\left(A_HH_H-H_HA_H\right)$，加上第三项 $(\partial_tA)_H$ 即为所求。

    **第三步（守恒）**：若 $\partial_tA=0$ 且 $[A_S,H]=0$，则 $[A_H,H_H]=U^{\dagger}[A_S,H]U=0$，故 $\dot A_H=0$。

    **结论**：海森堡绘景把时间依赖搬进算符，对易子扮演了经典泊松括号除以 $i\hbar$ 的角色。$\square$

!!! abstract "定理 2.3（相互作用绘景的运动方程）"
    记 $V_I=U_0^{\dagger}VU_0$。则 $i\hbar\,\partial_t|\psi_I\rangle=V_I|\psi_I\rangle$，且 $\dfrac{dA_I}{dt}=\dfrac{1}{i\hbar}[A_I,H_0]+\left(\dfrac{\partial A}{\partial t}\right)_I$。

??? note "推导"
    **要证**：态与算符在相互作用绘景中的两条运动方程。

    **已知**：$|\psi_I\rangle=U_0^{\dagger}|\psi_S\rangle$，$|\psi_S\rangle=U_0|\psi_I\rangle$；$i\hbar\partial_t|\psi_S\rangle=(H_0+V)|\psi_S\rangle$；$i\hbar\dot U_0=H_0U_0$，故 $i\hbar\dot U_0^{\dagger}=-U_0^{\dagger}H_0$。

    **第一步（态方程）**：$i\hbar\partial_t(U_0^{\dagger}|\psi_S\rangle)=(i\hbar\dot U_0^{\dagger})|\psi_S\rangle+U_0^{\dagger}(i\hbar\partial_t|\psi_S\rangle)=-U_0^{\dagger}H_0|\psi_S\rangle+U_0^{\dagger}(H_0+V)|\psi_S\rangle=U_0^{\dagger}VU_0|\psi_I\rangle=V_I|\psi_I\rangle$。

    **第二步（算符方程）**：把定理 2.2 的推导中的 $U$ 换成 $U_0$、$H$ 换成 $H_0$，即得 $\dot A_I=\frac{1}{i\hbar}[A_I,H_0]+(\partial_tA)_I$。

    **结论**：可解的 $H_0$ 演化被吸收进算符，态只被 $V_I$ 驱动。由此 $U_I=U_0^{\dagger}U$ 满足 $i\hbar\dot U_I=V_IU_I$，其时间排序指数 $\mathcal T\exp\left[-\frac{i}{\hbar}\int V_I\,dt\right]$ 就是微扰展开的出发点。$\square$

## 3. 矩阵力学：谐振子的升降算符解法

位置表象把谐振子写成二阶微分方程，求谱要做幂级数分析。矩阵力学走另一条路：只承认 $[X,P]=i\hbar$，用它构造一对升降算符，让 $H$ 直接变成对角矩阵——谱、归一化因子与矩阵元都不必再解微分方程。这条路线得名矩阵力学，因为最后剩下的只有算符的矩阵元。

!!! abstract "定义 3.1（升降算符）"
    令 $a=\sqrt{\dfrac{m\omega}{2\hbar}}\left(X+\dfrac{iP}{m\omega}\right)$、$a^{\dagger}=\sqrt{\dfrac{m\omega}{2\hbar}}\left(X-\dfrac{iP}{m\omega}\right)$，其逆为 $X=\sqrt{\dfrac{\hbar}{2m\omega}}\,(a+a^{\dagger})$、$P=i\sqrt{\dfrac{m\hbar\omega}{2}}\,(a^{\dagger}-a)$。由 $[X,P]=i\hbar$ 得 $[a,a^{\dagger}]=1$，记 $N=a^{\dagger}a$，则 $H=\dfrac{P^2}{2m}+\dfrac12m\omega^2X^2=\hbar\omega\left(N+\dfrac12\right)$。

!!! abstract "定理 3.1（数算符的谱与谐振子能谱）"
    设 $[a,a^{\dagger}]=1$、$N=a^{\dagger}a$。则 $N$ 的本征值恰为 $0,1,2,\dots$；存在满足 $a|0\rangle=0$ 的基态；$|n\rangle=\dfrac{(a^{\dagger})^n}{\sqrt{n!}}|0\rangle$ 归一且 $N|n\rangle=n|n\rangle$；于是 $H$ 的谱为 $E_n=\hbar\omega\left(n+\dfrac12\right)$，每个能级非简并。

??? note "证明"
    **要证**：$N$ 的谱为全体非负整数，$|n\rangle$ 归一且本征值为 $n$。

    **已知**：(1) $[a,a^{\dagger}]=1$；(2) 由 (1) 得 $[N,a]=-a$、$[N,a^{\dagger}]=a^{\dagger}$；(3) $N=N^{\dagger}$，故任一归一化本征矢上 $n=\langle n|N|n\rangle=\lVert a|n\rangle\rVert^2\ge0$。

    **第一步（升降关系）**：$Na|n\rangle=(aN-a)|n\rangle=(n-1)a|n\rangle$，$Na^{\dagger}|n\rangle=(a^{\dagger}N+a^{\dagger})|n\rangle=(n+1)a^{\dagger}|n\rangle$，即 $a$ 把本征值降 $1$、$a^{\dagger}$ 把它升 $1$（降到零矢时链终止）。

    **第二步（谱非负且必终止）**：由 (3) 本征值 $n\ge0$。若 $n>0$，则 $\lVert a|n\rangle\rVert^2=n>0$，$a|n\rangle$ 是本征值 $n-1$ 的非零本征矢；递降必须有限步终止（否则出现负本征值），终止处 $a|0\rangle=0$，此处 $n_0=\lVert a|0\rangle\rVert^2=0$。若 $\lambda\notin\mathbb Z_{\ge0}$，同一递降给出无穷多个 $\lambda-k$，其中必有负值，矛盾。

    **第三步（构造本征矢）**：由 $\lVert a^{\dagger}|n\rangle\rVert^2=n+1$ 得 $a^{\dagger}|n\rangle=\sqrt{n+1}\,|n+1\rangle$，归纳即得 $|n\rangle=(a^{\dagger})^n|0\rangle/\sqrt{n!}$ 归一且 $N|n\rangle=n|n\rangle$。

    **结论**：能谱为 $\hbar\omega(n+1/2)$，间隔恒为 $\hbar\omega$，基态能量 $\hbar\omega/2$ 不为零。$\square$

!!! abstract "命题 3.1（位置与动量的矩阵元）"
    能量表象（数表象）中的矩阵元为

    $$\langle m|X|n\rangle=\sqrt{\frac{\hbar}{2m\omega}}\left(\sqrt{n}\,\delta_{m,n-1}+\sqrt{n+1}\,\delta_{m,n+1}\right),\qquad \langle m|P|n\rangle=i\sqrt{\frac{m\hbar\omega}{2}}\left(\sqrt{n+1}\,\delta_{m,n+1}-\sqrt{n}\,\delta_{m,n-1}\right).$$

??? note "证明"
    **要证**：上面两个矩阵元公式。

    **已知**：$X=\sqrt{\frac{\hbar}{2m\omega}}(a+a^{\dagger})$，$P=i\sqrt{\frac{m\hbar\omega}{2}}(a^{\dagger}-a)$；$a|n\rangle=\sqrt n\,|n-1\rangle$，$a^{\dagger}|n\rangle=\sqrt{n+1}\,|n+1\rangle$。

    **第一步（$X$）**：$\langle m|a|n\rangle=\sqrt n\,\delta_{m,n-1}$、$\langle m|a^{\dagger}|n\rangle=\sqrt{n+1}\,\delta_{m,n+1}$，代入 $X$ 即得。

    **第二步（$P$）**：同一代换，注意 $a^{\dagger}-a$ 的顺序给出交叉项相减的符号。

    **结论**：$X$ 与 $P$ 都只连接相邻能级，矩阵是三对角的，且 $m=n$ 时对角元为零。$\square$

这两个矩阵把可观测量完全编码成无穷维矩阵：谱就是这些矩阵的特征值，而跃迁只发生在相邻能级之间。

## 4. 密度算符与混合态

“以一半概率处于 $|0\rangle$、一半概率处于 $|1\rangle$”与“处于 $(|0\rangle+|1\rangle)/\sqrt2$”是两件不同的事：前者没有干涉项，后者有。要描述“不知道是哪一个”，必须把概率放到一个算符上；纠缠态的子系也只能这样描述，因为它的态矢量根本不存在。

!!! abstract "定义 4.1（密度算符）"
    **密度算符**为 $\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|$，其中 $p_i\ge0$、$\sum_i p_i=1$。它满足 $\rho^{\dagger}=\rho$、$\operatorname{Tr}\rho=1$、$\rho$ 半正定；期望值 $\langle A\rangle=\operatorname{Tr}(\rho A)$；幺正演化 $\rho(t)=U(t)\rho(0)U^{\dagger}(t)$，即 $i\hbar\dot\rho=[H,\rho]$；测得 $a$ 后更新为 $\rho\to P_a\rho P_a/p$、$p=\operatorname{Tr}(P_a\rho)$。分解 $(p_i,|\psi_i\rangle)$ 不唯一：$\frac12I=\frac12|0\rangle\langle0|+\frac12|1\rangle\langle1|=\frac12|+\rangle\langle+|+\frac12|-\rangle\langle-|$。

!!! abstract "定理 4.1（纯态的判据）"
    对任意密度算符，$\operatorname{Tr}\rho^2\le1$。以下四条等价：$\rho$ 描述纯态；$\operatorname{Tr}\rho^2=1$；$\rho^2=\rho$；$\rho$ 是秩一投影。其余情形 $\operatorname{Tr}\rho^2<1$，称 $\rho$ 为混合态，且 $S=-\operatorname{Tr}(\rho\ln\rho)=-\sum_k\lambda_k\ln\lambda_k\ge0$ 仅在纯态取零。

??? note "证明"
    **要证**：$\operatorname{Tr}\rho^2\le1$ 及上述四条等价。

    **已知**：$\rho$ 厄米半正定，故存在正交归一基使 $\rho=\sum_k\lambda_k|k\rangle\langle k|$、$\lambda_k\ge0$；$\operatorname{Tr}\rho=\sum_k\lambda_k=1$。

    **第一步（用谱写纯度）**：$\operatorname{Tr}\rho^2=\sum_k\lambda_k^2$，而 $\sum_k\lambda_k=1$。

    **第二步（不等式）**：由 $\lambda_k\ge0$ 得 $\sum_k\lambda_k^2\le\left(\sum_k\lambda_k\right)^2=1$，等号当且仅当至多一个 $\lambda_k$ 非零；此时连同 $\sum_k\lambda_k=1$ 必有唯一 $\lambda=1$，即 $\rho=|k\rangle\langle k|$，故 $\rho^2=\rho$、秩为一。

    **第三步（逆命题）**：若 $\rho^2=\rho$，则 $\lambda_k^2=\lambda_k$ 给出 $\lambda_k\in\{0,1\}$，于是同样只有一个 $\lambda=1$，$\operatorname{Tr}\rho^2=1$。

    **结论**：$\operatorname{Tr}\rho^2$ 是“知不知道是哪个态”的单一数字，纯态取 $1$，两能级完全混合态 $\frac12I$ 取 $\frac12$。$\square$

!!! abstract "定理 4.2（约化密度算符与纠缠判据）"
    对复合系统 $A\otimes B$ 上的态定义 **约化密度算符** $\rho_A=\operatorname{Tr}_B\rho$。若 $\rho=|\Psi\rangle\langle\Psi|$ 为纯态，则 $\rho_A$ 纯当且仅当 $|\Psi\rangle$ 是直积态；且 $\operatorname{Tr}\rho_A^2=\sum_k s_k^2$，其中 $s_k$ 是 Schmidt 分解 $|\Psi\rangle=\sum_k\sqrt{s_k}\,|u_k\rangle|v_k\rangle$ 的权重。

??? note "证明"
    **要证**：$\rho_A$ 的纯度与 $|\Psi\rangle$ 的可分性等价，且 $\operatorname{Tr}\rho_A^2=\sum_k s_k^2$。

    **已知**：Schmidt 分解 $|\Psi\rangle=\sum_k\sqrt{s_k}\,|u_k\rangle|v_k\rangle$，$s_k\ge0$、$\sum_k s_k=1$，$\{|u_k\rangle\}$ 与 $\{|v_k\rangle\}$ 各自正交归一。

    **第一步（对 $B$ 取迹）**：$\rho_A=\operatorname{Tr}_B|\Psi\rangle\langle\Psi|=\sum_k s_k|u_k\rangle\langle u_k|$，交叉项因 $\langle v_l|v_k\rangle=\delta_{kl}$ 消失。

    **第二步（纯度）**：由 $\{|u_k\rangle\}$ 正交归一得 $\operatorname{Tr}\rho_A^2=\sum_k s_k^2\le1$，等号当且仅当只有一个 $s_k=1$，此时 $|\Psi\rangle=|u_k\rangle|v_k\rangle$ 可分。

    **结论**：纠缠等价于取部分迹之后纯度下降；Bell 态 $\frac{1}{\sqrt2}(|00\rangle+|11\rangle)$ 给出 $\rho_A=\frac12I$，纯度 $\frac12$ 已是最小值。$\square$

## 5. 传播子与路径积分初步

微分语言说“态按薛定谔方程微小地演化”，积分语言说“振幅是各条路径相位之和”。两者等价的关键，是把时间切成许多小段，每段的矩阵元做一次傅里叶积分，合起来的相位正好是 $S/\hbar$；当 $\hbar\to0$ 时振荡使权重自动集中到经典路径上。

!!! abstract "定义 5.1（传播子）"
    **传播子**是演化算符的坐标矩阵元 $K(x,t;x',t')=\langle x|U(t,t')|x'\rangle=\sum_n\psi_n(x)\psi_n^*(x')e^{-iE_n(t-t')/\hbar}$。它满足 $i\hbar\partial_tK=\hat H_xK$ 与初条件 $K(x,t';x',t')=\delta(x-x')$，因此是演化方程的基本解。

!!! abstract "定理 5.1（短时核与路径积分表示）"
    (i) 设 $H=\frac{P^2}{2m}+V$、$\varepsilon\to0$，则 $\langle x_{k+1}|e^{-iH\varepsilon/\hbar}|x_k\rangle=\sqrt{\frac{m}{2\pi i\hbar\varepsilon}}\exp\left\{\frac{i\varepsilon}{\hbar}\left[\frac{m}{2}\left(\frac{x_{k+1}-x_k}{\varepsilon}\right)^2-V(x_k)\right]\right\}+O(\varepsilon^2)$。(ii) 令 $\varepsilon=(t-t')/N$ 并把完备性插入 $U(t,t')$，则 $N\to\infty$ 给出

    $$K(x,t;x',t')=\int e^{iS[x]/\hbar}\,\mathcal Dx,\qquad S[x]=\int_{t'}^{t}L(x,\dot x)\,dt .$$

??? note "推导"
    **要证**：(i) 短时核的显式形式；(ii) 切片极限等于路径求和。

    **已知**：动量完备性 $\int|p\rangle\langle p|\,\frac{dp}{2\pi\hbar}=1$；$\langle x|p\rangle=e^{ipx/\hbar}/\sqrt{2\pi\hbar}$；$\int e^{-ap^2+bp}dp=\sqrt{\pi/a}\,e^{b^2/4a}$。

    **第一步（短时核）**：插一次动量完备性，$\langle x_{k+1}|e^{-iH\varepsilon/\hbar}|x_k\rangle=\int\frac{dp}{2\pi\hbar}\,e^{ip(x_{k+1}-x_k)/\hbar}e^{-i\varepsilon p^2/2m\hbar}e^{-i\varepsilon V(x_k)/\hbar}$，对 $p$ 做高斯积分即得 (i)，其中 $V$ 在 $\varepsilon$ 阶可取为常数。

    **第二步（切片与乘积）**：把 $U(t,t')$ 写成 $N$ 个 $e^{-iH\varepsilon/\hbar}$ 之积，在相邻两片间插入 $\int dx_k|x_k\rangle\langle x_k|=1$，得到 $N-1$ 重积分与 $N$ 个短时核的乘积。

    **第三步（取极限）**：乘积的指数是 $\frac{i}{\hbar}\sum_k\varepsilon\left[\frac{m}{2}\dot x_k^2-V(x_k)\right]$，正是黎曼和 $\frac{i}{\hbar}S[x]$；$N\to\infty$ 时前因子 $\left(m/2\pi i\hbar\varepsilon\right)^{N/2}$ 连同积分测度成为泛函测度 $\mathcal Dx$。

    **结论**：坐标表象中的演化核等于 $e^{iS/\hbar}$ 沿所有路径的求和。$\square$

!!! abstract "定理 5.2（驻相与经典路径）"
    设端点固定、$\hbar\to0$。泛函积分的主要贡献来自 $\delta S[x]=0$ 的路径，而这些路径恰是 Euler–Lagrange 方程 $\frac{\partial L}{\partial x}-\frac{d}{dt}\frac{\partial L}{\partial\dot x}=0$ 的解，此时 $S$ 取经典作用量 $S_{\mathrm{cl}}$。

??? note "证明"
    **要证**：$\delta S=0$ 对一切端点固定的变分成立，当且仅当 Euler–Lagrange 方程成立。

    **已知**：$S[x]=\int_{t'}^{t}L(x,\dot x)\,dt$；$\delta x(t')=\delta x(t)=0$；$\delta\dot x=\frac{d}{dt}\delta x$。

    **第一步（一阶变分）**：$\delta S=\int\left(\frac{\partial L}{\partial x}\delta x+\frac{\partial L}{\partial\dot x}\delta\dot x\right)dt$。

    **第二步（分部积分）**：$\int\frac{\partial L}{\partial\dot x}\frac{d}{dt}\delta x\,dt=\left[\frac{\partial L}{\partial\dot x}\delta x\right]_{t'}^{t}-\int\frac{d}{dt}\frac{\partial L}{\partial\dot x}\delta x\,dt$，边界项因端点固定而为零。

    **结论**：$\delta S=\int\left(\frac{\partial L}{\partial x}-\frac{d}{dt}\frac{\partial L}{\partial\dot x}\right)\delta x\,dt$ 对任意 $\delta x$ 为零，故括号恒为零；$\hbar\to0$ 时非驻相路径的相位剧烈振荡、互相抵消，振幅趋于 $e^{iS_{\mathrm{cl}}/\hbar}$。$\square$

对二次作用量（自由粒子、谐振子），涨落的高斯积分可精确算出，前因子与路径无关，于是 $K=A(t)\,e^{iS_{\mathrm{cl}}/\hbar}$；自由粒子有 $S_{\mathrm{cl}}=\frac{m(x-x')^2}{2(t-t')}$。

## 6. 测量与塌缩在三种绘景下的表述

测量更新不是幺正演化：它把态非线性地投到某个本征子空间。绘景只重新分配时间依赖，理应不碰测量本身；但三种绘景里的“态”定义不同，塌缩规则的写法也就不同。要验证的不是写法相同，而是概率与后验预言相同。

!!! abstract "定义 6.1（三种绘景中的投影测量）"
    在 $t$ 时刻测量 $A$：薛定谔绘景中 $p=\langle\psi_S(t)|P_a|\psi_S(t)\rangle$，后验态 $|\psi_S(t^+)\rangle=P_a|\psi_S(t)\rangle/\sqrt p$。
    海森堡绘景中态不动，测量把它替换成新的常矢量 $|\psi_H'\rangle=P_a^H(t)|\psi_H\rangle/\sqrt p$，$P_a^H(t)=U^{\dagger}(t)P_aU(t)$；相互作用绘景中 $|\psi_I(t^+)\rangle=P_a^I(t)|\psi_I(t)\rangle/\sqrt p$，$P_a^I(t)=U_0^{\dagger}(t)P_aU_0(t)$。

!!! abstract "定理 6.1（测量的绘景不变性）"
    三种绘景给出同一概率 $p$，且 $U(t)|\psi_H'\rangle=|\psi_S(t^+)\rangle$、$U_0(t)|\psi_I(t^+)\rangle=|\psi_S(t^+)\rangle$，后验态描述同一物理态；对密度算符，更新 $\rho\to P_a\rho P_a/p$ 在三种绘景中同样成立。

??? note "证明"
    **要证**：三种绘景的 $p$ 相同，后验态经相应的幺正变换互相重合。

    **已知**：$|\psi_H\rangle=U^{\dagger}|\psi_S\rangle$、$|\psi_S\rangle=U|\psi_H\rangle$；$P_a^H=U^{\dagger}P_aU$；$|\psi_S\rangle=U_0|\psi_I\rangle$；$U^{\dagger}U=I$。

    **第一步（概率）**：$\langle\psi_H|P_a^H|\psi_H\rangle=\langle\psi_H|U^{\dagger}P_aU|\psi_H\rangle=\langle\psi_S|P_a|\psi_S\rangle$，相互作用绘景同理，故 $p$ 三者相同。

    **第二步（后验态）**：$U|\psi_H'\rangle=UU^{\dagger}P_aU\,U^{\dagger}|\psi_S\rangle/\sqrt p=P_a|\psi_S(t)\rangle/\sqrt p=|\psi_S(t^+)\rangle$；对相互作用绘景把 $U$ 换成 $U_0$ 即可。

    **结论**：塌缩规则在三种绘景中只在“作用在哪个对象上”不同，概率与后验态完全一致。$\square$

!!! abstract "定理 6.2（塌缩不能并入幺正演化）"
    设 $P_a$ 为投影且 $[P_a,U(t)]\ne0$，则 $U(t)P_a\ne P_aU(t)$：把塌缩吸收进演化算符的绘景改写不存在，“先测量再演化”与“先演化再测量”给出不同的态。

??? note "证明"
    **要证**：$U P_a\ne P_aU$，并给出具体的反例。

    **已知**：(1) $P_+=|+\rangle\langle+|$ 是 $\sigma_z$ 的本征投影，$P_+^2=P_+$；(2) $U=e^{-i\theta\sigma_x/2}$，取 $\theta=\pi/2$ 得 $U=\frac{1}{\sqrt2}(I-i\sigma_x)$；(3) $\sigma_x|+\rangle=|-\rangle$。

    **第一步（先演化后测量）**：$U|+\rangle=\frac{1}{\sqrt2}(|+\rangle-i|-\rangle)$，再投影得 $P_+U|+\rangle=\frac{1}{\sqrt2}|+\rangle$。

    **第二步（先测量后演化）**：$P_+|+\rangle=|+\rangle$，再演化得 $UP_+|+\rangle=\frac{1}{\sqrt2}(|+\rangle-i|-\rangle)$，与第一步的态不同。

    **结论**：两者的范数分别为 $1/\sqrt2$ 与 $1$，$U P_+\ne P_+U$。塌缩是非幺正的，必须作为额外规则加入，不能靠换绘景消掉。$\square$

把测量仪器一并纳入系统做幺正耦合后，整体演化仍幺正，而子系统的 $\rho$ 失去非对角元；测量规则正是这一过程的粗粒化描述，概率公式仍是上面的 $p$。

## 例题

!!! example "例 1.1（二能级系统的海森堡绘景）"
    设 $H=\frac{\hbar\omega}{2}\sigma_z$、$A=\sigma_x$，初态 $|\psi(0)\rangle=|+_x\rangle=\frac{1}{\sqrt2}(|+\rangle+|-\rangle)$。求 $|\psi_S(t)\rangle$ 与 $\langle\sigma_x\rangle_t$，再求 $\sigma_x^H(t)$ 并验证两者给出同一期望值。

??? note "解答"
    $U(t)=e^{-i\omega t\sigma_z/2}$，故 $|\psi_S(t)\rangle=\frac{1}{\sqrt2}\left(e^{-i\omega t/2}|+\rangle+e^{i\omega t/2}|-\rangle\right)$，于是 $\langle\sigma_x\rangle_t=2\operatorname{Re}(a^*b)=\cos\omega t$，同时 $\langle\sigma_y\rangle_t=\sin\omega t$。
    海森堡绘景中 $\sigma_x^H(t)=e^{i\omega t\sigma_z/2}\sigma_xe^{-i\omega t\sigma_z/2}=\sigma_x\cos\omega t-\sigma_y\sin\omega t$，在 $|+_x\rangle$ 上给出 $\cos\omega t$，与上式一致。而 $\sigma_z^H=\sigma_z$ 与时间无关，因为 $[\sigma_z,H]=0$：时间依赖只落在与 $H$ 不对易的分量上，对易的分量是守恒量。

!!! example "例 2.1（谐振子的动能与势能）"
    用命题 3.1 的矩阵元计算 $\langle n|X^2|n\rangle$ 与 $\langle n|P^2|n\rangle$，验证 $\langle T\rangle=\langle V\rangle=E_n/2$，并求基态的不确定度乘积。

??? note "解答"
    $\langle n|(a+a^{\dagger})^2|n\rangle=\langle n|aa^{\dagger}|n\rangle+\langle n|a^{\dagger}a|n\rangle=2n+1$（$a^2$ 与 $(a^{\dagger})^2$ 改变能级 $2$，在该态上期望为零），故 $\langle X^2\rangle=\frac{\hbar}{2m\omega}(2n+1)$、$\langle V\rangle=\frac12m\omega^2\langle X^2\rangle=\frac{\hbar\omega}{4}(2n+1)=\frac{E_n}{2}$；同理 $\langle P^2\rangle=\frac{m\hbar\omega}{2}(2n+1)$、$\langle T\rangle=\frac{\langle P^2\rangle}{2m}=\frac{E_n}{2}$。
    基态 $n=0$：$\langle x^2\rangle=\frac{\hbar}{2m\omega}$、$\langle p^2\rangle=\frac{m\hbar\omega}{2}$，于是 $\Delta x\Delta p=\sqrt{\frac{\hbar}{2m\omega}\cdot\frac{m\hbar\omega}{2}}=\frac{\hbar}{2}$，取到不确定关系的下界；高斯型的基态正是最小不确定态。

!!! example "例 3.1（一个混态的纯度）"
    设 $\rho=\frac12|0\rangle\langle0|+\frac12|+\rangle\langle+|$，其中 $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$。求 $\rho$ 的矩阵、$\operatorname{Tr}\rho^2$ 与特征值，并判断它是纯态还是混态。

??? note "解答"
    $\rho=\frac12\begin{pmatrix}1&0\\0&0\end{pmatrix}+\frac14\begin{pmatrix}1&1\\1&1\end{pmatrix}=\frac14\begin{pmatrix}3&1\\1&1\end{pmatrix}$，$\operatorname{Tr}\rho=1$；$\operatorname{Tr}\rho^2=\frac{9+1+1+1}{16}=\frac34<1$，由定理 4.1 它是混态，不存在 $|\chi\rangle$ 使 $\rho=|\chi\rangle\langle\chi|$。
    再由 $\det\rho=\frac{3-1}{16}=\frac18$ 得特征值 $\lambda=\frac{1\pm\sqrt{1-4/8}}{2}=\frac{1\pm1/\sqrt2}{2}\approx0.854,\ 0.146$，与 $\lambda_1^2+\lambda_2^2=\frac34$ 相符。两个特征值不相等正是经典混合的标志：纯态 $|+\rangle$ 的密度矩阵特征值只会是 $1$ 与 $0$。

## 习题

1. 设 $X|x\rangle=x|x\rangle$、$\langle x|x'\rangle=\delta(x-x')$，用命题 1.1 的方法证明动量表象中 $\langle p|X|\psi\rangle=i\hbar\,d\tilde\psi/dp$，并在该表象中直接验证 $[X,P]=i\hbar$。
2. 自旋 $1/2$ 的密度算符写成 $\rho=\frac12(I+\hat n\cdot\boldsymbol\sigma)$，$\hat n$ 为实矢量。求特征值与 $\operatorname{Tr}\rho^2$，证明 $\rho$ 纯当且仅当 $|\hat n|=1$，并说明 $\hat n=0$ 时 $\rho$ 是什么。
3. 自由粒子初态 $\psi(x,0)=(\pi\sigma^2)^{-1/4}e^{-x^2/2\sigma^2}$，用 $K(x,t;0,0)=\sqrt{\frac{m}{2\pi i\hbar t}}e^{imx^2/2\hbar t}$ 与高斯积分求 $\langle x^2\rangle_t$，并问 $t$ 取何值时 $\Delta x$ 变为初值的 $\sqrt2$ 倍。

??? note "习题答案"
    **1.** 在 $p$ 表象 $P$ 是乘法、$\langle p|p'\rangle=\delta(p-p')$，对易关系给出 $(p'-p)\langle p|X|p'\rangle=i\hbar\delta(p-p')$，故 $\langle p|X|p'\rangle=-i\hbar\delta'(p'-p)$，插入完备性并用 $\int\delta'(p'-p)f(p')dp'=-f'(p)$ 得 $\langle p|X|\psi\rangle=i\hbar\,d\tilde\psi/dp$。直接验证：$[i\hbar\partial_p,p]\tilde\psi=i\hbar\partial_p(p\tilde\psi)-pi\hbar\partial_p\tilde\psi=i\hbar\tilde\psi$，与 $[X,P]=i\hbar$ 相符。
    **2.** 取 $\hat n$ 沿 $z$ 轴，$\rho=\operatorname{diag}\left(\frac{1+|\hat n|}{2},\frac{1-|\hat n|}{2}\right)$，特征值即这两个对角元，$\operatorname{Tr}\rho^2=\frac{1+|\hat n|^2}{2}$。由定理 4.1，纯态当且仅当 $\operatorname{Tr}\rho^2=1$，即 $|\hat n|=1$：Bloch 矢量落在球面上；$|\hat n|<1$ 为混态，$\hat n=0$ 时 $\rho=\frac12I$ 是完全混合态，$\operatorname{Tr}\rho^2=\frac12$、$S=\ln2$。
    **3.** 与传播子卷积得 $|\psi(x,t)|^2=\frac{1}{\sqrt\pi\,\sigma(t)}e^{-x^2/\sigma(t)^2}$，其中 $\sigma(t)^2=\sigma^2+\left(\frac{\hbar t}{m\sigma}\right)^2$，故 $\langle x^2\rangle_t=\frac{\sigma(t)^2}{2}=\frac{\sigma^2}{2}+\frac{\hbar^2t^2}{2m^2\sigma^2}$。初值 $\Delta x_0=\sigma/\sqrt2$，于是 $t=\frac{m\sigma^2}{\hbar}$ 时 $\sigma(t)^2=2\sigma^2$，$\Delta x=\sqrt2\,\Delta x_0$。

## 相关页面

- [形式体系与态矢量](formalism.md)：态矢量、谱分解、测量假设与不确定关系，本页第 1、6 节的直接前置。
- [态、表象与测量](cohen-states.md)：表象与表象变换、坐标与动量表象的入门版本，可与第 1 节对照读。
- [角动量与自旋](cohen-spin.md)：自旋 $1/2$ 的矩阵力学演练，本页升降算符与密度算符最常用的例子。
- [角动量与对称性](angular-momentum.md)：把升降算符方法推广成角动量代数，本页第 3 节的一般化。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
