# 线性反馈系统与状态空间

反馈（feedback）把输出送回输入端与参考信号比较，用误差驱动正向通路：它移动闭环极点、降低对正向通路漂移的灵敏度，也会在增益或相位过大时把稳定系统推向振荡。本页以线性时不变（LTI）系统函数（system function）为工具，连续时间用 $s$、离散时间用 $z$，依次建立闭环系统函数、反馈的应用与代价、根轨迹、奈奎斯特判据与稳定裕度，最后把状态空间方程、系统函数和状态反馈（state feedback）接起来。多变量情形与输出反馈设计不在本页展开。

!!! tip "前置与后续"
    前置：[LTI 系统与卷积](lti-convolution.md) 的方框图、[拉普拉斯变换](laplace.md) 与 [z 变换](z-transform.md) 的系统函数与零极点、[采样与重建](sampling.md) 的零阶保持。后续：[反馈放大电路](../analog/feedback.md)、[动态电路的 s 域分析](../circuits/s-domain.md) 与[稳定性与相平面](../../math/ode/ode-stability.md)。

## 1. 基本反馈结构与环路增益

反馈把输出经反馈通路送回输入端，在求和点与参考输入相减，误差再经正向通路作用于对象。负号是约定：跟踪系统中误差本应如此；正反馈只需在反馈通路中加一个负号，即可纳入同一套公式。

!!! abstract "定义 1.1（基本反馈结构与环路增益）"
    连续时间基本反馈系统中，正向通路的系统函数记为 $H(s)$，反馈通路的系统函数记为 $G(s)$；输出 $y(t)$ 经 $G$ 得到反馈信号 $f(t)$，从输入 $x(t)$ 中减去得误差 $e(t)=x(t)-f(t)$，再经 $H$ 得到输出。设 $H,G$ 对应因果 LTI 系统，则乘积

    $$L(s)=G(s)H(s)$$

    称为**环路增益**（loop gain），$1+L(s)$ 称为**反馈深度**（feedback depth）。离散时间把 $s$ 换成 $z$、$t$ 换成 $n$，后文不再重复。

!!! abstract "定理 1.1（闭环系统函数与灵敏度）"
    对基本反馈互联，闭环系统函数（closed-loop transfer function）与误差传递函数为

    $$Q(s)=\frac{Y(s)}{X(s)}=\frac{H(s)}{1+G(s)H(s)},\qquad \frac{E(s)}{X(s)}=\frac{1}{1+G(s)H(s)}.$$

    无零极点相消（pole-zero cancellation）时，$Q$ 的极点即 $1+L(s)$ 的零点，称为**闭环极点**（closed-loop pole）。正向通路 $H$ 的灵敏度（sensitivity）定义为

    $$S_H^Q=\frac{H}{Q}\frac{\partial Q}{\partial H}=\frac{1}{1+G(s)H(s)},$$

    它给出 $H$ 的小相对变化所引起的 $Q$ 的相对变化比例。

??? note "推导"
    **要证**：$Q=H/(1+GH)$，且 $E/X=1/(1+GH)$。

    **已知**：结构关系 $E=X-GY$ 与 $Y=HE$，其中 $G,H$ 为因果 LTI 系统函数。

    **第一步（消去反馈回路）**：把 $Y=HE$ 代入 $E=X-GY$，得 $E=X-GHE$，整理为 $(1+GH)E=X$。

    **第二步（求闭环与灵敏度）**：由 $Y=HE$ 得 $(1+GH)Y=HX$，故 $Q=H/(1+GH)$。对 $Q$ 关于 $H$ 求偏导，

    $$\frac{\partial Q}{\partial H}=\frac{1}{(1+GH)^2},\qquad S_H^Q=\frac{H}{Q}\frac{\partial Q}{\partial H}=\frac{1}{1+GH}.$$

    **结论**：闭环函数与灵敏度只由环路增益 $L=GH$ 决定；$z$ 域推导完全相同。 $\square$

## 2. 反馈的应用

反馈的典型用途是以高环路增益近似实现逆系统、把补偿放在反馈通路以减小元件漂移的影响、移动极点以稳定不稳定对象，以及让输出跟踪输入。每种用途都以增益或带宽为代价，增益、相位与测量噪声之间存在权衡。

!!! abstract "反馈的用途与代价"
    - **近似逆**：取 $H(s)=K$、$G(s)=P(s)$，则 $Q=K/(1+KP)$；在 $|KP|\gg1$ 的频段内 $Q\approx1/P$。若正向通路的增益未知但稳定，取 $G=K$，则 $|KH|\gg1$ 时 $Q\approx1/K$，闭环特性由反馈元件决定，对 $H$ 的灵敏度为 $1/(1+KH)$。
    - **稳定化**：对 $H(s)=b/(s-a)$、$G=K$，有 $Q=b/(s-a+Kb)$，$K>a/b$ 时右半平面极点被移入左半平面。对二阶振荡对象 $H(s)=b/(s^2+a)$，纯比例反馈只改变常数项、不能引入阻尼；取比例加微分 $G(s)=K_1+K_2s$ 后 $Q=b/(s^2+bK_2s+a+K_1b)$，$bK_2>0$ 且 $a+K_1b>0$ 时两个闭环极点都在左半平面。
    - **跟踪（离散情形）**：记离散频率为 $\Omega$。取 $G(z)=1$，对象与补偿器级联记 $H(z)=H_c(z)H_p(z)$，则 $Y(z)=\frac{H(z)}{1+H(z)}X(z)$、$E(z)=\frac{1}{1+H(z)}X(z)$。要减小误差，应在输入能量集中的频段让 $|H(\mathrm{e}^{\mathrm{j}\Omega})|$ 尽可能大；但反馈通路中的测量噪声 $N(z)$ 使 $Y(z)=\frac{H(z)}{1+H(z)}\bigl(X(z)-N(z)\bigr)$，$|H|$ 越大噪声传得越厉害。典型折中是让 $|H|$ 在低频大、在 $\Omega$ 接近 $\pi$ 的高频小。
    - **代价**：$|KP|\gg1$ 的频带有限；$P$ 的右半平面零点在 $1/P$ 中变成右半平面极点，故非最小相位（non-minimum-phase）对象的逆不能稳定实现；高增益还可能先表现为阻尼下降、超调乃至振荡。

## 3. 根轨迹

把反馈增益 $K$ 从 $-\infty$ 变到 $+\infty$，闭环极点在复平面上的路径就是根轨迹；它把求解高次方程变成作图找点。本节给出起点、终点与作图规则，并用轨迹与虚轴或单位圆的交点求临界增益。

!!! abstract "定义 3.1（根轨迹）"
    在含可调实增益 $K$ 的反馈系统中，闭环极点方程 $1+KG(s)H(s)=0$ 的解随 $K$ 变化所描出的轨迹称为**根轨迹**（root locus）。$K=0$ 时闭环极点就是 $G(s)H(s)$ 的极点，$|K|\to\infty$ 时趋近其零点；零点数少于极点数时，不足的零点位于无穷远。

!!! abstract "定理 3.1（角条件与模条件）"
    设 $G(s_0)H(s_0)$ 有定义且非零，$K$ 为实数，$k\in\mathbb{Z}$，$\angle$ 表示辐角。则 $s_0$ 对某个 $K>0$ 是闭环极点，当且仅当

    $$\angle G(s_0)H(s_0)=(2k+1)\pi,\qquad |K|=\frac{1}{|G(s_0)H(s_0)|};$$

    对某个 $K<0$ 是闭环极点，当且仅当

    $$\angle G(s_0)H(s_0)=2k\pi,\qquad K=-\frac{1}{|G(s_0)H(s_0)|}.$$

??? note "推导"
    **要证**：$s_0$ 为闭环极点时，$K>0$ 与 $K<0$ 分别满足上述角条件与模条件，反之亦然。

    **已知**：$s_0$ 为闭环极点等价于 $G(s_0)H(s_0)=-1/K$，其中 $K\neq0$ 为实数。

    **第一步（比较相位）**：右端 $-1/K$ 是实数，辐角只取 $0$ 或 $\pi$ 模 $2\pi$；$K>0$ 时 $-1/K<0$，取 $(2k+1)\pi$，$K<0$ 时 $-1/K>0$，取 $2k\pi$。

    **第二步（比较模）**：两边取模得 $|G(s_0)H(s_0)|=1/|K|$，按 $K$ 的正负解出 $K$，即得模条件。

    **结论**：角条件筛出轨迹上的点、模条件定出该点的增益，两者合起来等价于 $1+KG(s_0)H(s_0)=0$。 $\square$

!!! abstract "作图规律"
    - **实轴段**：实轴上某点右侧的实极点与实零点总数为奇数时，该点属于 $K>0$ 的根轨迹；为偶数时属于 $K<0$ 的根轨迹。
    - **分支与渐近线**：$n$ 个开环极点各引出一条分支，其中 $m$ 条终止于有限零点，其余 $n-m$ 条趋于无穷远；$K>0$ 时渐近方向为 $(2k+1)\pi/(n-m)$，$K<0$ 时为 $2k\pi/(n-m)$。
    - **分离点**：由 $K=-1/[G(s)H(s)]$ 的驻点 $\mathrm{d}K/\mathrm{d}s=0$ 求两支在实轴相遇后离开实轴的位置。
    - **临界增益**：连续时间要求全部闭环极点在左半平面 $\operatorname{Re}s<0$，离散时间要求 $|z|<1$；轨迹与虚轴或单位圆的交点给出临界 $K$。

## 4. 奈奎斯特稳定性判据

如果不求每个 $K$ 下的极点位置，只判断闭环是否稳定，可以沿一条包围不稳定区域的围线给开环函数取值，数它对临界点的绕数。与根轨迹不同，奈奎斯特判据（Nyquist criterion）直接使用频率响应，不要求先写出有理解析式。

!!! abstract "围线性质（辐角原理）"
    设 $W(p)$ 为有理函数，$p$ 沿一条不经过 $W$ 的零点与极点的顺时针简单闭围线 $C$ 走一周。则 $W(p)$ 在 $W$ 平面上绕原点的净顺时针绕数等于 $C$ 内 $W$ 的零点数减去极点数；这里“净顺时针绕数”指顺时针圈数减去逆时针圈数。直观上，每个零点使辐角净减 $2\pi$，每个极点使辐角净增 $2\pi$。

!!! abstract "定理 4.1（奈奎斯特稳定性判据）"
    设开环函数 $L=GH$ 为严格真有理函数（strictly proper，分子次数小于分母次数）。对连续时间，$L(s)$ 在虚轴上无极点；对离散时间，$L(z)$ 在单位圆上无极点；并设临界点 $-1$ 不在相应的奈奎斯特曲线（Nyquist plot）上。则：

    （1）连续时间：记 $P_{\mathrm{RHP}}$ 为 $L(s)$ 在开右半平面 $\operatorname{Re}s>0$ 的极点数，令 $\omega$ 从 $-\infty$ 变到 $+\infty$，则 $1+L(s)$ 的零点（闭环极点）全在左半平面当且仅当 $L(\mathrm{j}\omega)$ 的曲线顺时针绕 $-1$ 点的净圈数为 $-P_{\mathrm{RHP}}$。

    （2）离散时间：记 $P_{\mathrm{out}}$ 为 $L(z)$ 在 $|z|>1$ 的极点数，令 $z=\mathrm{e}^{\mathrm{j}\Omega}$、$\Omega$ 从 $0$ 变到 $2\pi$，则 $1+L(z)$ 的零点（闭环极点）全在单位圆内当且仅当 $L(\mathrm{e}^{\mathrm{j}\Omega})$ 的曲线顺时针绕 $-1$ 点的净圈数为 $-P_{\mathrm{out}}$。

    若从 $L=GH$ 中再提出可调增益 $K$（闭环方程为 $1+KGH=0$），则判据中的 $-1$ 换成 $-1/K$。

??? note "推导"
    **要证**：连续与离散时间下，奈奎斯特曲线顺时针绕 $-1$ 的净圈数分别为 $-P_{\mathrm{RHP}}$ 与 $-P_{\mathrm{out}}$ 时，闭环极点全在左半平面（或单位圆内）。

    **已知**：闭环极点方程 $1+L=0$；$L$ 严格真有理；$L$ 在虚轴（或单位圆）上无极点。

    **第一步（构造辅助函数与围线）**：令 $F(s)=1+L(s)$，则 $F$ 的零点为闭环极点、极点为开环极点。取从 $-\mathrm{j}\infty$ 沿虚轴到 $+\mathrm{j}\infty$、再沿右半平面大圆弧回到 $-\mathrm{j}\infty$ 的顺时针围线 $C$；严格真有理保证大圆弧上 $L\to0$，不贡献绕数。

    **第二步（用围线性质计数）**：记 $Z_{\mathrm{RHP}}$ 为 $F$ 在右半平面的零点数。围线性质给出 $F$ 绕原点的净顺时针绕数为 $Z_{\mathrm{RHP}}-P_{\mathrm{RHP}}$；曲线 $F=L+1$ 只是把 $L$ 的曲线向右平移 $1$，故 $F$ 绕原点等于 $L$ 绕 $-1$。稳定要求 $Z_{\mathrm{RHP}}=0$，于是 $L$ 顺时针绕 $-1$ 的净圈数为 $-P_{\mathrm{RHP}}$。

    **第三步（离散情形）**：取大圆 $|z|=R$ 逆时针与单位圆顺时针围成圆环，$R\to\infty$ 时 $L\to0$。记 $Z_{\mathrm{out}}$ 为 $F$ 在单位圆外的零点数；围线性质给出 $F$ 沿圆环边界的逆时针绕数为 $Z_{\mathrm{out}}-P_{\mathrm{out}}$。把单位圆改为逆时针（$\Omega$ 从 $0$ 到 $2\pi$）后，$F$ 的顺时针绕数为 $Z_{\mathrm{out}}-P_{\mathrm{out}}$；稳定要求 $Z_{\mathrm{out}}=0$，得 $-P_{\mathrm{out}}$。

    **结论**：两类判据成立。 $\square$

若开环本身稳定（$P_{\mathrm{RHP}}=0$ 或 $P_{\mathrm{out}}=0$），判据简化为奈奎斯特曲线不包围 $-1$。连续时间下，对有理 $L$，绕数判据与对 $1+L$ 的分子多项式使用劳斯–赫尔维茨判据（Routh–Hurwitz criterion）等价；奈奎斯特判据的优势是直接使用频率响应、适合实测数据。若 $L$ 在虚轴或单位圆上有极点，曲线经过无穷远，需挖去小半圆作修正，不能照搬“不包围即稳定”。

## 5. 增益裕度与相位裕度

模型中的 $G,H$ 只是标称值：增益随温度与磨损漂移，时延和寄生参数带来附加相移。稳定不等于可靠，还要知道离失稳边界还有多少增益与相位余量。

!!! abstract "定义 5.1（增益裕度与相位裕度）"
    在标称闭环稳定的系统中，把环路增益乘以附加增益 $K>0$ 与附加滞后相位 $\phi>0$，即 $K\mathrm{e}^{-\mathrm{j}\phi}L(s)$（标称时 $K=1,\phi=0$）。临界稳定发生在某个频率 $\omega_0$ 使

    $$1+K\mathrm{e}^{-\mathrm{j}\phi}L(\mathrm{j}\omega_0)=0.$$

    $\phi=0$ 时使上式有解的最小 $K>1$ 称为**增益裕度**（gain margin）$K_{\mathrm{gm}}$；$K=1$ 时使上式有解的最小 $\phi>0$ 称为**相位裕度**（phase margin）。

!!! abstract "从幅相曲线读裕度"
    设标称开环系统稳定，且在正频率（离散为 $0<\Omega<\pi$）上 $|L|$ 由 $>1$ 穿过 $1$ 到 $<1$ 只有一次；记 $\omega_{\mathrm{gc}}$ 为幅值穿越频率（gain crossover frequency，$|L(\mathrm{j}\omega_{\mathrm{gc}})|=1$）。若 $\angle L$ 由 $>-\pi$ 穿过 $-\pi$ 到 $<-\pi$ 也只有一次，记 $\omega_{\mathrm{pc}}$ 为相位穿越频率（phase crossover frequency，$\angle L(\mathrm{j}\omega_{\mathrm{pc}})=-\pi$），则

    $$\text{相位裕度}=\pi+\angle L(\mathrm{j}\omega_{\mathrm{gc}}),\qquad K_{\mathrm{gm}}=\frac{1}{|L(\mathrm{j}\omega_{\mathrm{pc}})|}.$$

    以分贝（dB）计的增益裕度为 $-20\log_{10}|L(\mathrm{j}\omega_{\mathrm{pc}})|$；曲线不穿越负实轴时 $K_{\mathrm{gm}}=\infty$。在波特图（Bode plot）上，$0\,\mathrm{dB}$ 处读相位再加 $\pi$ 得相位裕度，$-\pi$ 处读模的倒数得增益裕度。离散时间在单位圆上取值，把 $s$ 换成 $z$、$\omega$ 换成 $\Omega$、$\mathrm{j}\omega$ 换成 $\mathrm{e}^{\mathrm{j}\Omega}$。

相位裕度表示还能承受多少附加滞后，增益裕度表示失稳前还能增加多少增益。它们都是沿单一参数方向首次到达失稳边界的距离：超过增益裕度后闭环可能再次稳定，要对任意大的 $K$ 判断稳定性，应回到根轨迹或奈奎斯特判据；多个穿越频率时需逐点检查。

## 6. 状态空间表示与状态反馈

系统函数只刻画零初始条件下的单输入单输出输入输出关系，不直接显示内部状态与初始条件。状态空间（state space）把高阶方程拆成一阶向量方程：极点成为矩阵特征值，状态反馈变成特征值配置。

!!! abstract "定义 6.1（状态空间方程）"
    设状态向量 $\boldsymbol{x}\in\mathbb{R}^n$、输入 $u$、输出 $y$。连续时间 LTI 系统写成

    $$\dot{\boldsymbol{x}}=A\boldsymbol{x}+Bu,\qquad y=C\boldsymbol{x}+Du;$$

    离散时间 LTI 系统写成

    $$\boldsymbol{x}[n+1]=A\boldsymbol{x}[n]+Bu[n],\qquad y[n]=C\boldsymbol{x}[n]+Du[n],$$

    其中 $A$ 为 $n\times n$ 系统矩阵，$B$ 为输入矩阵，$C$ 为输出矩阵，$D$ 为直接馈通矩阵。

!!! abstract "定理 6.1（状态空间系统函数）"
    在零初始状态下，连续时间系统的系统函数为

    $$H(s)=C(sI-A)^{-1}B+D,$$

    离散时间系统的系统函数为 $H(z)=C(zI-A)^{-1}B+D$。$H$ 的极点只能来自 $A$ 的特征值；若某个特征值在输入或输出方向上不可见，则它与零点相消，不出现在 $H$ 中。

??? note "推导"
    **要证**：零初始条件下 $H(s)=C(sI-A)^{-1}B+D$。

    **已知**：$\dot{\boldsymbol{x}}=A\boldsymbol{x}+Bu$、$y=C\boldsymbol{x}+Du$，且 $\boldsymbol{x}(0)=\boldsymbol{0}$。

    **第一步（取拉普拉斯变换）**：记 $\mathcal{L}$ 为拉普拉斯变换，由 $\mathcal{L}\{\dot{\boldsymbol{x}}\}=sX(s)-\boldsymbol{x}(0)$ 得

    $$(sI-A)X(s)=BU(s).$$

    **第二步（解出状态并代入输出）**：在 $sI-A$ 可逆的区域内 $X(s)=(sI-A)^{-1}BU(s)$，故

    $$Y(s)=\left[C(sI-A)^{-1}B+D\right]U(s);$$

    取 $Y/U$ 即得。离散情形把 $s$ 换成 $z$、拉普拉斯变换换成 $z$ 变换。 $\square$

内部稳定性（internal stability）要求 $A$ 的全部特征值满足 $\operatorname{Re}\lambda<0$（离散时间 $|\lambda|<1$）；这些模式即使被零极点相消，也会在状态响应中出现。

!!! abstract "定理 6.2（状态反馈与极点配置）"
    取状态反馈 $u=r-\boldsymbol{K}\boldsymbol{x}$，其中 $r$ 为参考输入，$\boldsymbol{K}\in\mathbb{R}^{1\times n}$。则闭环状态方程为

    $$\dot{\boldsymbol{x}}=(A-B\boldsymbol{K})\boldsymbol{x}+Br,\qquad y=(C-D\boldsymbol{K})\boldsymbol{x}+Dr,$$

    闭环特征多项式为 $\det[sI-(A-B\boldsymbol{K})]$。若 $(A,B)$ 能控（controllable），即

    $$\operatorname{rank}\begin{bmatrix}B&AB&\cdots&A^{n-1}B\end{bmatrix}=n,$$

    则任意给定的 $n$ 个闭环极点（实极点或共轭对）都可由某个 $\boldsymbol{K}$ 配置（pole placement）；离散情形把 $s$ 换成 $z$，能控性条件相同。

??? note "推导"
    **要证**：$(A,B)$ 能控时，可用 $\boldsymbol{K}$ 任意配置 $(A-B\boldsymbol{K})$ 的特征值。

    **已知**：能控性矩阵 $[B\ AB\ \cdots\ A^{n-1}B]$ 满秩；$u=r-\boldsymbol{K}\boldsymbol{x}$。

    **第一步（闭环矩阵）**：把 $u=r-\boldsymbol{K}\boldsymbol{x}$ 代入 $\dot{\boldsymbol{x}}=A\boldsymbol{x}+Bu$ 得 $\dot{\boldsymbol{x}}=(A-B\boldsymbol{K})\boldsymbol{x}+Br$，故闭环极点为 $A-B\boldsymbol{K}$ 的特征值。

    **第二步（化到能控标准型）**：能控性保证存在非奇异相似变换 $T$，把 $(A,B)$ 化为能控标准型 $(\tilde A,\tilde B)$；其中 $\tilde A$ 的最后一行由其特征多项式系数的负值组成，$\tilde B$ 的最后一行为 $1$。记变换后的反馈增益为 $\tilde{\boldsymbol{K}}$。

    **第三步（匹配系数）**：在标准型下，$\tilde A-\tilde B\tilde{\boldsymbol{K}}$ 改变最后一行中的每个系数，故闭环特征多项式的 $n$ 个系数与 $\tilde{\boldsymbol{K}}$ 的 $n$ 个分量一一对应；给定期望系数解出 $\tilde{\boldsymbol{K}}$，再由 $T$ 反变换回原坐标。

    **结论**：能控条件下极点配置总有解。 $\square$

能观性（observable）由 $\operatorname{rank}\begin{bmatrix}C\\CA\\ \vdots\\CA^{n-1}\end{bmatrix}=n$ 定义。$(A,B)$ 能控且 $(C,A)$ 能观时，状态空间实现与系统函数之间没有零极点相消，称为最小实现（minimal realization）；系统函数只反映状态中能控且能观的部分。

## 例题

!!! example "例 7.1（三阶系统的临界增益）"
    基本反馈取 $H(s)=1/[s(s+1)(s+2)]$、$G(s)=K>0$。求闭环特征方程、使系统稳定的 $K$ 范围，以及根轨迹与虚轴交点对应的 $K$ 与频率；并求实轴上的分离点。

??? note "解答"
    **求解**：闭环特征方程为

    $$1+G(s)H(s)=0\iff s^3+3s^2+2s+K=0.$$

    劳斯表第一列为 $1,3,(6-K)/3,K$，全部为正要求 $0<K<6$。令 $s=\mathrm{j}\omega$：

    $$(K-3\omega^2)+\mathrm{j}\omega(2-\omega^2)=0,$$

    实部、虚部分别为零得 $\omega=\sqrt2$、$K=6$，即轨迹在 $\pm\mathrm{j}\sqrt2$ 处穿过虚轴。分离点由 $K=-s(s+1)(s+2)$ 的驻点 $3s^2+6s+2=0$ 给出，在 $(-1,0)$ 内的根为 $s=-1+1/\sqrt3\approx-0.423$，对应 $K\approx0.385$。 $\square$

!!! example "例 7.2（状态反馈极点配置）"
    系统

    $$\dot{\boldsymbol{x}}=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}\boldsymbol{x}+\begin{bmatrix}0\\1\end{bmatrix}u,\qquad y=\begin{bmatrix}1&0\end{bmatrix}\boldsymbol{x}.$$

    求系统函数；判断能控性；用 $u=r-\boldsymbol{K}\boldsymbol{x}$ 把闭环极点配置到 $-2\pm2\mathrm{j}$。

??? note "解答"
    **求解**：记 $A=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}$、$B=\begin{bmatrix}0\\1\end{bmatrix}$、$C=\begin{bmatrix}1&0\end{bmatrix}$。由

    $$(sI-A)^{-1}B=\frac{1}{s^2+3s+2}\begin{bmatrix}s+3&1\\-2&s\end{bmatrix}\begin{bmatrix}0\\1\end{bmatrix}=\frac{1}{s^2+3s+2}\begin{bmatrix}1\\s\end{bmatrix},$$

    得 $H(s)=C(sI-A)^{-1}B=1/(s^2+3s+2)$，极点为 $-1,-2$。能控性矩阵

    $$[B\ AB]=\begin{bmatrix}0&1\\1&-3\end{bmatrix},\qquad \det[B\ AB]=-1\neq0,$$

    故 $(A,B)$ 能控。取 $\boldsymbol{K}=[k_1\ k_2]$，则

    $$A-B\boldsymbol{K}=\begin{bmatrix}0&1\\-2-k_1&-3-k_2\end{bmatrix},\qquad \det[sI-(A-B\boldsymbol{K})]=s^2+(3+k_2)s+(2+k_1).$$

    期望多项式 $(s+2-2\mathrm{j})(s+2+2\mathrm{j})=s^2+4s+8$。比较系数得 $k_2=1$、$k_1=6$，所以 $\boldsymbol{K}=[6\ 1]$，即 $u=r-6x_1-x_2$。 $\square$

## 习题

1. 基本反馈的环路增益为 $K/(s+1)^3$。分别用奈奎斯特判据与劳斯判据求使闭环稳定的 $K$ 范围，并求临界增益下的虚轴交点频率。
2. 设 $H(s)=1/(s^2+s+1)$、$G(s)=1$。求增益裕度与相位裕度；若反馈通路串入纯时延 $\mathrm{e}^{-sT}$，求保持稳定的最大 $T$。

??? note "习题答案"
    **1.** 闭环特征方程为 $s^3+3s^2+3s+1+K=0$。劳斯第一列为 $1,3,(8-K)/3,1+K$，故 $-1<K<8$。对 $K>0$，开环右半平面无极点，临界时奈奎斯特曲线经过 $-1$，对应 $3\arctan\omega=\pi$，即 $\omega=\sqrt3$、$K=8$。对 $K<0$，在 $\omega=0$ 处有 $L(0)=K$，故 $K=-1$ 时 $L(0)=-1$，闭环在 $s=0$ 处临界。

    **2.** 由 $|H(\mathrm{j}\omega)|=1$ 得 $\omega^4-\omega^2=0$，除 $\omega=0$ 外的交点为 $\omega_{\mathrm{gc}}=1$。此时 $H(\mathrm{j}\omega_{\mathrm{gc}})=1/\mathrm{j}=-\mathrm{j}$，$\angle H(\mathrm{j}\omega_{\mathrm{gc}})=-\pi/2$，故相位裕度为 $\pi/2$。相位始终不到 $-\pi$，增益裕度为 $\infty$。时延只增加 $-\omega T$ 的相位，临界条件为 $\omega_{\mathrm{gc}}T^*=\pi/2$，故 $T^*=\pi/2\approx1.571$；$|H|=1$ 只在 $\omega=0,1$ 出现，所以这也是全局条件。

## 相关页面

- 同组：[LTI 系统与卷积](lti-convolution.md)、[拉普拉斯变换](laplace.md)、[z 变换](z-transform.md)、[采样与重建](sampling.md)：本页直接使用的系统函数、零极点与零阶保持。
- 应用与电路：[反馈放大电路](../analog/feedback.md)、[系统函数与频率响应](../analog/system-functions.md)、[动态电路的 s 域分析](../circuits/s-domain.md)、[频率响应与谐振](../circuits/frequency-resonance.md)：环路增益与稳定裕度在放大器和动态电路中的实现。
- 数学工具：[线性方程组](../../math/ode/ode-systems.md)、[稳定性与相平面](../../math/ode/ode-stability.md)、[拉普拉斯变换](../../math/math-physics/laplace-transform.md)：状态方程、稳定性判据与积分变换。
