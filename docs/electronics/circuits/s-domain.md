# 动态电路的 s 域分析

相量法只适用于正弦稳态，把换路瞬间的储能略去；而换路（switching）之后，初值决定的暂态与激励决定的稳态同时存在。s 域分析用单边拉普拉斯变换把线性常系数微分方程化为代数方程，初值以独立源进入，一次反演给出全响应。本页依次讲 s 域元件模型、一阶与二阶电路求解、网络函数与零极点、卷积、稳定性与 Routh–Hurwitz 判据，最后用串联 RLC 的阶跃、冲激响应互检；全页限于集总、线性、时不变网络，且 $t\ge0$ 内拓扑不变。

!!! tip "前置与后续"
    前置：[拉普拉斯变换](../../math/math-physics/laplace-transform.md)（变换、反演、卷积定理）、[一阶与二阶电路的暂态分析](transient-analysis.md)（时域解法与 $0^{-}$/$0^{+}$）。
    后续：[频率响应与谐振](frequency-resonance.md)（令 $s=\mathrm{j}\omega$ 回到频域）、[二端口网络](two-port.md)（用 s 域参数描述端口）。

## 1. 拉普拉斯变换与 s 域元件模型（含初值）

**动机.** 时域 KCL、KVL 是代数关系，元件方程却是微分关系，网络因此是带初值的线性常系数微分方程组。取单边拉普拉斯（Laplace）变换后，元件方程化为代数式，方程组退化为线性代数方程组；代价是初值必须显式搬进方程——在 s 域里它以独立源出现，这是 $0^{-}$ 储能向 $t\ge0$ 方程的记账，而不是数学技巧。

!!! abstract "定义 1.1（单边拉普拉斯变换，下限取 $0^{-}$）"
    设 $f(t)$ 在 $t\ge0$ 上分段连续、指数级增长，定义

    $$F(s)=\mathcal{L}[f](s)=\int_{0^{-}}^{+\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t,$$

    它在半平面 $\operatorname{Re}s>\sigma_0$ 内收敛且解析。电路里下限取 $0^{-}$，使 $t=0$ 处的冲激被完整计入（$\int_{0^{-}}^{0^{+}}\delta(t)\,\mathrm{d}t=1$）；初值按换路前 $0^{-}$ 取值，与状态不突变的物理事实对齐。

!!! abstract "定理 1.1（微分与积分定理）"
    设 $f$ 分段光滑、指数级增长，$\mathcal{L}[f]=F(s)$，则 $\mathcal{L}[f']=sF(s)-f(0^{-})$、$\mathcal{L}[f'']=s^{2}F(s)-sf(0^{-})-f'(0^{-})$、$\mathcal{L}\left[\int_{0}^{t}f(\tau)\,\mathrm{d}\tau\right]=F(s)/s$。

??? note "证明"
    **要证**：三条公式成立，且初值以 $-f(0^{-})$、$-sf(0^{-})-f'(0^{-})$ 的形式留在代数式里。

    **已知**：$f$ 分段光滑、指数级增长，故 $\operatorname{Re}s>\sigma_0$ 时 $\mathrm{e}^{-st}f(t)\to0$（$t\to+\infty$）。

    **第一步（分部积分）**：$\mathcal{L}[f']=\left[\mathrm{e}^{-st}f(t)\right]_{0^{-}}^{+\infty}+s\int_{0^{-}}^{+\infty}\mathrm{e}^{-st}f(t)\,\mathrm{d}t=sF(s)-f(0^{-})$，上界为零由已知保证。

    **第二步（迭代与积分）**：把 $f''$ 看成 $(f')'$ 再用第一步，得 $s^{2}F(s)-sf(0^{-})-f'(0^{-})$；对 $g(t)=\int_{0}^{t}f(\tau)\,\mathrm{d}\tau$ 用第一步，$g'=f$、$g(0^{-})=0$，故 $\mathcal{L}[g]=F/s$。

    **结论**：微分乘 $s$ 并减去初值，积分除以 $s$；初值来自微分定理而非另行补上。$\square$

!!! abstract "定理 1.2（$R$、$L$、$C$ 的 s 域模型）"
    端口电压、电流取**关联参考方向**（associated reference direction），设初值为 $i_L(0^{-})$、$v_C(0^{-})$，则

    $$V_R=RI_R,\qquad V_L=sLI_L-Li_L(0^{-}),\qquad V_C=\frac{I_C}{sC}+\frac{v_C(0^{-})}{s}.$$

    电感可等价为阻抗 $sL$ 与电压源 $Li_L(0^{-})$ 串联（或阻抗 $sL$ 与电流源 $i_L(0^{-})/s$ 并联）；电容可等价为阻抗 $1/(sC)$ 与电压源 $v_C(0^{-})/s$ 串联（或阻抗 $1/(sC)$ 与电流源 $Cv_C(0^{-})$ 并联）。

??? note "推导"
    **目标**：三条端口关系，且初值只以独立源的形式出现。

    **已知**：$v_R=Ri_R$、$v_L=L\mathrm{d}i_L/\mathrm{d}t$、$i_C=C\mathrm{d}v_C/\mathrm{d}t$ 与定理 1.1。

    **第一步（电阻与电感）**：$V_R=RI_R$；$V_L=L\left[sI_L-i_L(0^{-})\right]=sLI_L-Li_L(0^{-})$。

    **第二步（电容与等价源）**：$I_C=C\left[sV_C-v_C(0^{-})\right]$，移项得 $V_C=I_C/(sC)+v_C(0^{-})/s$；初值项 $Li_L(0^{-})$、$v_C(0^{-})/s$ 分别是串联电压源。

    **结论**：s 域中 $L$、$C$ 都是「阻抗＋由初值决定的独立源」，故换路储能可与 $t\ge0$ 激励一起用节点法或回路法一次解出。$\square$

## 2. 一阶、二阶电路的 s 域求解

**动机.** 换路后要解的是由 $0^{-}$ 状态与 $t\ge0$ 激励决定的线性常系数初值问题。s 域的 KCL、KVL 是线性代数方程组，一次消元同时给出暂态项与稳态项；系数矩阵的行列式 $D(s)$ 就是特征多项式，其根即自然频率。一阶电路只有一个独立储能元件，$D$ 为一次式；二阶有两个，$D$ 为二次式，判别式直接给出三种阻尼。

!!! abstract "定义 2.1（零输入响应与零状态响应）"
    激励为零、仅由 $0^{-}$ 储能驱动的响应称**零输入响应**（zero-input response）$y_{\mathrm{zi}}$；$0^{-}$ 储能为零、仅由激励驱动的响应称**零状态响应**（zero-state response）$y_{\mathrm{zs}}$；两者之和称全响应。

由定理 1.2，初值只以独立源进入 s 域方程，而 KCL、KVL 是线性关系，故线性时不变（LTI）网络的全响应可加地分解为零输入响应与零状态响应之和；两者共用只由网络决定的分母 $D(s)$（特征多项式），$D(s)=0$ 的根即自然频率，次数不超过独立储能元件个数。

!!! abstract "定理 2.1（一阶电路与三要素公式）"
    设电路只有一个独立储能元件，$D(s)=s+a$ 且 $a>0$，受常数激励 $x(t)=X_0$（$t\ge0$），响应为 $y(t)$、其像 $Y(s)$ 为真分式。若 $sY(s)$ 的全部极点都在开左半平面，则

    $$y(t)=y(\infty)+\left[y(0^{+})-y(\infty)\right]\mathrm{e}^{-t/\tau},\qquad \tau=\frac{1}{a},\quad y(\infty)=\lim_{s\to0}sY(s).$$

    终值定理的条件是 $sY(s)$ 的极点全在开左半平面：虚轴非零极点会使响应振荡或终值不存在，右半平面极点使响应发散。

??? note "证明"
    **要证**：$y$ 具有三要素形式，时间常数 $\tau=1/a$。

    **已知**：$D(s)=s+a$ 且 $a>0$；常数激励的像 $X(s)=X_0/s$；$Y$ 为真分式（分子次数低于分母）。

    **第一步（部分分式）**：$Y(s)$ 为真分式且分母为 $s(s+a)$，故 $Y=K_1/s+K_2/(s+a)$，其中 $K_1=\lim_{s\to0}sY(s)=y(\infty)$（$a>0$ 使终值定理条件满足）。

    **第二步（反演）**：$y(t)=K_1+K_2\mathrm{e}^{-at}$；由 $y$ 右连续，$y(0^{+})=K_1+K_2$，故 $K_2=y(0^{+})-y(\infty)$、$\tau=1/a$。

    **结论**：一阶电路由 $y(0^{+})$、$y(\infty)$、$\tau$ 三个数完全决定，这是分母只有一个根 $s=-a$ 的后果。$\square$

!!! abstract "定理 2.2（二阶电路：三种阻尼）"
    设 $D(s)=s^{2}+2\zeta\omega_0s+\omega_0^{2}$ 且 $\zeta>0$（串联 RLC 中 $\omega_0=1/\sqrt{LC}$ 为无阻尼自然频率、$\zeta=\frac{R}{2}\sqrt{C/L}$ 为阻尼比）。则零输入响应按 $\zeta$ 分三类：$\zeta>1$ 过阻尼（两个互异负实极点，两项衰减指数之和）；$\zeta=1$ 临界阻尼（二重极点 $-\omega_0$，含 $t\mathrm{e}^{-\omega_0t}$ 项）；$0<\zeta<1$ 欠阻尼（共轭极点 $-\zeta\omega_0\pm\mathrm{j}\omega_d$，$\omega_d=\omega_0\sqrt{1-\zeta^2}$，衰减振荡）。

??? note "推导"
    **目标**：三种情形的极点位置与波形，以及临界阻尼出现 $t\mathrm{e}^{-\omega_0t}$ 的原因。

    **已知**：串联回路 $V_s=\left(R+sL+1/(sC)\right)I$；由前面的分母约定，零输入响应的模态由 $D$ 的零点决定。

    **第一步（配方）**：$D(s)=(s+\zeta\omega_0)^2+\omega_0^2(1-\zeta^2)$，故极点 $p_{1,2}=-\zeta\omega_0\pm\omega_0\sqrt{\zeta^2-1}$；$\zeta>1$ 时两个负实根互异，$0<\zeta<1$ 时共轭，虚部为 $\omega_d=\omega_0\sqrt{1-\zeta^2}$。

    **第二步（重根）**：$\zeta=1$ 时 $D=(s+\omega_0)^2$，部分分式必含 $(s+\omega_0)^{-2}$ 项；由 $\mathcal{L}[t]=1/s^2$ 与位移性质，其逆变换为 $t\mathrm{e}^{-\omega_0t}$。

    **结论**：判别式符号决定极点类型，极点类型决定波形；二阶电路的全部定性行为都已含在 $D$ 的两个根里。$\square$

## 3. 网络函数 $H(s)$ 与零极点

**动机.** 实际更常问的是激励与响应之间的关系。对线性网络，零状态下这个关系是一个比值，且是 $s$ 的有理函数：换激励不必重解方程，乘一次再反演即可；它的零极点还把响应的快慢、振荡与稳定全部编码。

!!! abstract "定义 3.1（网络函数）"
    在**零状态**条件下，设单一激励的像为 $X(s)$、指定响应的像为 $Y(s)$，称

    $$H(s)=\frac{Y(s)}{X(s)}\bigg|_{\text{零状态}}=\frac{N(s)}{D(s)}$$

    为**网络函数**（network function）。激励与响应在同一端口对上时称驱动点函数（如输入阻抗），否则称转移函数（如电压放大倍数）。非零初值时 $Y/X$ 不是 $H(s)$。

!!! abstract "定理 3.1（冲激响应与网络函数互为变换）"
    设 $h(t)$ 为零状态、单位冲激 $\delta(t)$ 激励时的响应（**冲激响应**，impulse response），则 $H(s)=\mathcal{L}[h]$；且在零状态下对任意激励 $x$，$Y(s)=H(s)X(s)$。

??? note "证明"
    **要证**：$H=\mathcal{L}[h]$，且任意激励下 $Y=HX$。

    **已知**：网络线性时不变；定义 3.1 的 $H=Y/X$（零状态）；$\mathcal{L}[\delta]=1$。

    **第一步（取冲激激励）**：令 $x=\delta$，则 $X=1$、零状态响应 $y=h$，由定义 3.1 得 $H=Y/X=\mathcal{L}[h]$。

    **第二步（任意激励）**：零状态方程对 $x$ 线性，比值 $Y/X$ 只由网络决定，故任意 $x$ 有 $Y=HX$。

    **结论**：$H(s)$ 与 $h(t)$ 是一对变换，零状态下响应的像等于 $H(s)$ 乘以激励的像。$\square$

!!! abstract "定理 3.2（极点给出模态，零点给出权重）"
    设 $H(s)=N(s)/D(s)$，$\deg N<\deg D$，$N$ 与 $D$ 互素，$D$ 的根 $p_1,\dots,p_n$ 互异，则

    $$h(t)=\sum_{k=1}^{n}K_k\mathrm{e}^{p_kt},\qquad K_k=\frac{N(p_k)}{D'(p_k)}\quad(t\ge0).$$

    写 $p_k=\sigma_k+\mathrm{j}\omega_k$：$\sigma_k<0$ 时模态衰减，$\omega_k$ 是振荡角频率；$H$ 的系数为实，故复极点共轭成对，两项合为 $\mathrm{e}^{\sigma_kt}\left(A_k\cos\omega_kt+B_k\sin\omega_kt\right)$。若 $N(p_k)=0$，该模态被零点阻塞。

??? note "证明"
    **要证**：$h$ 是各极点指数项之和，系数为 $N(p_k)/D'(p_k)$，且共轭对合并后仍为实函数。

    **已知**：$\deg N<\deg D$ 且互素，$H$ 为真分式；$p_k$ 是 $D$ 的单根，$D(s)=(s-p_k)Q_k(s)$、$Q_k(p_k)=D'(p_k)\ne0$；$N,D$ 的系数为实。

    **第一步（留数）**：作部分分式 $H(s)=\sum_k K_k/(s-p_k)$，两边乘 $(s-p_k)$ 后令 $s\to p_k$，得 $K_k=N(p_k)/Q_k(p_k)=N(p_k)/D'(p_k)$。

    **第二步（反演）**：$\mathcal{L}^{-1}[1/(s-p_k)]=\mathrm{e}^{p_kt}$；由实系数，$\bar p_k$ 与 $\bar K_k$ 成对出现，两项相加为 $2\operatorname{Re}[K_k\mathrm{e}^{p_kt}]=\mathrm{e}^{\sigma_kt}(A_k\cos\omega_kt+B_k\sin\omega_kt)$。

    **结论**：极点位置决定每个模态的时间行为，零点只改变该模态的权重。$\square$

## 4. 卷积与冲激响应

**动机.** 定理 3.1 把解方程换成乘一个 $H(s)$，但时域上这个乘法的含义是叠加：任意激励是一串窄脉冲的极限，每个窄脉冲的响应都是同一个 $h$ 的平移与缩放。卷积正是这一叠加的积分形式，s 域乘法是它的像。

!!! abstract "定义 4.1（卷积）"
    对 $t\ge0$ 上有定义的 $f,g$，称

    $$(f*g)(t)=\int_{0}^{t}f(\tau)g(t-\tau)\,\mathrm{d}\tau$$

    为 $f$ 与 $g$ 的**卷积**（convolution）。它满足交换律、结合律与对加法的分配律；对因果函数，上限自然截在 $t$。

!!! abstract "定理 4.1（卷积定理）"
    设 $f,g$ 分段连续且指数级增长，$\mathcal{L}[f]=F$、$\mathcal{L}[g]=G$，则 $\mathcal{L}[f*g]=FG$，等价地 $\mathcal{L}^{-1}[FG]=f*g$。特别地，零状态响应满足 $y=h*x$、$Y=HX$（后者即定理 3.1）；若 $g$ 为单位阶跃 $\varepsilon(t)$（$t<0$ 为 0、$t>0$ 为 1）的响应（step response），则 $G=H/s$；若再有 $g(0^{+})=0$，则 $h=g'$。

??? note "证明"
    **要证**：$\mathcal{L}[f*g]=F(s)G(s)$，并由此读出 $y=h*x$ 与 $h=g'$。

    **已知**：$f,g$ 分段连续、指数级增长，相关二重积分绝对收敛，可交换积分次序；定理 3.1 的 $Y=HX$。

    **第一步（展开并换序）**：$\mathcal{L}[f*g]=\int_{0}^{+\infty}\mathrm{e}^{-s\tau}f(\tau)\left(\int_{\tau}^{+\infty}\mathrm{e}^{-s(t-\tau)}g(t-\tau)\,\mathrm{d}t\right)\mathrm{d}\tau$，积分区域由 $\{0\le\tau\le t\}$ 改为 $\{0\le\tau<+\infty,\ \tau\le t<+\infty\}$。

    **第二步（内层代换）**：令 $u=t-\tau$，内层得 $G(s)$，故 $\mathcal{L}[f*g]=G(s)F(s)$。由定理 3.1，$Y=HX=\mathcal{L}[h]\mathcal{L}[x]=\mathcal{L}[h*x]$，故 $y=h*x$；单位阶跃响应 $g=h*\varepsilon$ 给出 $G=H/s$，$g(0^{+})=0$ 表示 $h$ 在原点无冲激，此时 $h=g'$。

    **结论**：s 域乘法即时域卷积；求响应因此有「时域卷积」与「s 域相乘后反演」两条等价路径，后者通常省事得多。$\square$

## 5. 稳定性与 Routh–Hurwitz 判据

**动机.** 含受控源的网络可能不稳定：有界激励下响应发散。由定理 3.2，$h$ 的每一项在极点实部为负时衰减、为正时增长，所以稳定完全由极点落在哪个半平面决定；而 $n$ 次多项式的根难以求出，Routh 表只用系数的四则运算就能数出右半平面根的个数。

!!! abstract "定义 5.1（BIBO 稳定）"
    若对任何满足 $|x(t)|\le M_x<+\infty$ 的激励，零状态响应都满足 $|y(t)|\le M_y<+\infty$（$M_y$ 只依赖 $M_x$ 与网络），则称网络**有界输入有界输出稳定**（BIBO 稳定）。

!!! abstract "定理 5.1（BIBO 稳定的等价条件）"
    设 $H(s)$ 为严格真分式（$\deg N<\deg D$，无直通项）。因果 LTI 网络 BIBO 稳定 $\iff$ $\int_{0}^{+\infty}|h(t)|\,\mathrm{d}t<+\infty$ $\iff$ $H(s)$ 的全部极点严格位于开左半平面（$\operatorname{Re}p_k<0$）。虚轴上的单极点给出等幅振荡，积分发散，故不是 BIBO 稳定。

??? note "证明"
    **要证**：三个条件互相等价。

    **已知**：零状态响应 $y=h*x$（定理 4.1）；由部分分式展开，$h$ 是有限个 $t^{j}\mathrm{e}^{p_kt}$ 的实线性组合（重极点时 $j\ge0$）；因果性 $h(t)=0$（$t<0$）。

    **第一步（绝对可积 $\Rightarrow$ 稳定）**：令 $M_h=\int_{0}^{+\infty}|h|<+\infty$，则 $|y(t)|\le\int_{0}^{t}|h(t-\tau)||x(\tau)|\,\mathrm{d}\tau\le M_xM_h$，与 $t$ 无关。

    **第二步（绝对可积不成立 $\Rightarrow$ 不稳定）**：若 $\int_{0}^{+\infty}|h|=+\infty$，取 $x(\tau)=\operatorname{sgn}h(t_0-\tau)$（$0\le\tau\le t_0$，$|x|\le1$，可用分段常数连续化），则 $y(t_0)=\int_{0}^{t_0}|h(u)|\,\mathrm{d}u$ 可任意大，故存在有界激励使响应无界。

    **第三步（绝对可积 $\iff$ 极点全在开左半平面）**：逐项考察 $t^{j}\mathrm{e}^{p_kt}$：$\operatorname{Re}p_k<0$ 时可积；$\operatorname{Re}p_k\ge0$ 时不衰减（$\operatorname{Re}p_k=0$ 时 $t^j$ 在 $j>0$ 时增长，$\operatorname{Re}p_k>0$ 时指数增长），积分发散且不会被别的衰减项抵消。

    **结论**：BIBO 稳定 $\iff$ $h$ 绝对可积 $\iff$ 极点全在开左半平面；虚轴上的单极点虽给出有界响应，但积分不收敛，按不稳定处理。$\square$

!!! abstract "定理 5.2（Routh–Hurwitz 判据）"
    设 $D(s)=a_0s^{n}+a_1s^{n-1}+\cdots+a_n$，$a_i\in\mathbb{R}$，$a_0>0$，且 $D$ 无虚轴零点。以 $a_0,a_2,a_4,\dots$ 为第一行、$a_1,a_3,a_5,\dots$ 为第二行，第 $k\ge3$ 行由

    $$b_{k,j}=\frac{b_{k-2,1}\,b_{k-1,j+1}-b_{k-1,1}\,b_{k-2,j+1}}{b_{k-1,1}}$$

    生成，所得表格称 Routh 表。则第一列符号改变的次数等于 $D$ 在开右半平面的零点（极点）个数；特别地，$D$ 的全部零点满足 $\operatorname{Re}<0$（$D$ 为 Hurwitz 多项式）$\iff$ 第一列全部同号。由此立得：Hurwitz 多项式必有 $a_k>0$；$n=2$ 时该条件充分；$n=3$ 时还要求 $a_1a_2>a_0a_3$。

??? note "证明"
    **要证**：首列变号数等于右半平面零点数，并由此得二阶、三阶特例。

    **已知**：$a_0>0$ 且系数为实，非实根共轭成对；$D$ 无虚轴零点，记开右半平面零点数为 $Z$。

    **第一步（必要条件）**：若 $D$ 为 Hurwitz 多项式，每个实根给出因子 $(s+\alpha)$（$\alpha>0$），每对共轭根 $p,\bar p$ 给出 $(s^{2}+2\beta s+\gamma)$（$\beta=-\operatorname{Re}p>0$、$\gamma=|p|^2>0$）；正系数多项式相乘后系数仍全正，故 $a_k>0$。

    **第二步（计数机制）**：在虚轴上写 $D(\mathrm{j}\omega)=A(\omega^{2})+\mathrm{j}\omega B(\omega^{2})$，$A,B$ 为实多项式；Routh 递推对应于 $A$ 与 $\omega B$ 的欧几里得余式序列，首列各元是这些余式的首项。由 Sturm 定理与辐角原理，首列变号数等于 $D$ 在开右半平面的零点数 $Z$，故 $Z$ 只由首列符号决定。

    **第三步（低阶特例）**：$n=2$ 时首列为 $a_0,a_1,a_2$，全正即 $a_1,a_2>0$；$n=3$ 时首列为 $a_0,a_1,(a_1a_2-a_0a_3)/a_1,a_3$，全正等价于 $a_0,a_1,a_2,a_3>0$ 且 $a_1a_2>a_0a_3$。

    **结论**：首列全同号 $\iff Z=0$ $\iff$ 极点全在开左半平面。$\square$

## 例题

以下两例共用串联 RLC 电路：$R=3\ \Omega$、$L=1\ \mathrm{H}$、$C=0.5\ \mathrm{F}$，电源正极经 $R,L,C$ 回负极，取回路电流 $i$ 为顺时针方向、电容电压 $v_C$ 上正下负（对电容取关联参考方向）。由参数得 $\omega_0=1/\sqrt{LC}=\sqrt2\ \mathrm{rad/s}$、$\zeta=\frac{R}{2}\sqrt{C/L}\approx1.06>1$，属过阻尼。

!!! example "例 6.1（阶跃响应）"
    输入 $v_s(t)=\varepsilon(t)\ \mathrm{V}$，电容初始电压与电感初始电流均为零，求 $v_C(t)$。

??? note "解答"
    **解**：回路方程 $V_s=(R+sL+1/(sC))I$，而 $V_C=I/(sC)$，故

    $$H(s)=\frac{V_C}{V_s}=\frac{1/(LC)}{s^2+(R/L)s+1/(LC)}=\frac{2}{s^2+3s+2}=\frac{2}{(s+1)(s+2)}.$$

    阶跃的像为 $1/s$，于是 $V_C(s)=\frac{2}{s(s+1)(s+2)}=\frac{1}{s}-\frac{2}{s+1}+\frac{1}{s+2}$，反演得 $v_C(t)=1-2\mathrm{e}^{-t}+\mathrm{e}^{-2t}\ \mathrm{V}$（$t\ge0$）。

    校验：$v_C(0^{+})=0$（电容电压连续）；$v_C(\infty)=1\ \mathrm{V}$（稳态电容开路）；$i_C=C\dot v_C=\mathrm{e}^{-t}-\mathrm{e}^{-2t}\ \mathrm{A}$ 给出 $i_C(0^{+})=0$（电感电流连续）；极点 $-1,-2$ 均在左半平面。$\square$

!!! example "例 6.2（冲激响应与互检）"
    同一电路，输入改为单位冲激 $v_s(t)=\delta(t)$，仍设零初值，求冲激响应 $h(t)$ 并与例 6.1 及 $H(0)$ 互检。

??? note "解答"
    **解**：由定理 3.2 直接反演，$H(s)=\frac{2}{(s+1)(s+2)}=\frac{2}{s+1}-\frac{2}{s+2}$，故

    $$h(t)=2\mathrm{e}^{-t}-2\mathrm{e}^{-2t}\ \mathrm{s^{-1}}\quad(t\ge0).$$

    三重核对：其一，$h=\dot g$（定理 4.1；把例 6.1 的 $1\ \mathrm{V}$ 阶跃响应 $v_C$ 归一化后 $g$ 与其数值相同），对 $v_C$ 归一化后求导得 $2\mathrm{e}^{-t}-2\mathrm{e}^{-2t}\ \mathrm{s^{-1}}$，一致；其二，$H(0)=\frac{2}{1\cdot2}=1$ 与 $\int_{0}^{+\infty}h\,\mathrm{d}t=2(1-\frac12)=1$ 相符；其三，$\int_{0}^{+\infty}|h|\,\mathrm{d}t=1<+\infty$，与极点 $-1,-2$ 位于开左半平面一起印证定理 5.1 的 BIBO 稳定。$\square$

## 习题

1. $R=1\ \mathrm{k\Omega}$、$C=1\ \mu\mathrm{F}$ 的 RC 串联电路接 $1\ \mathrm{V}$ 阶跃，电容初值为零，取电容电压与电流为关联参考方向。用三要素公式求 $v_C(t)$ 与 $i_C(0^{+})$。
2. 用 Routh 判据判断 $D_1(s)=s^{3}+2s^{2}+2s+1$ 与 $D_2(s)=s^{3}+s^{2}+2s+8$ 是否为 Hurwitz 多项式，并说明各自的根大致在哪里。
3. 已知 $h(t)=\mathrm{e}^{-2t}\varepsilon(t)$、$x(t)=\mathrm{e}^{-3t}\varepsilon(t)$，求零状态响应 $y$，并核对 $y(0^{+})$、$y'(0^{+})$ 与 $\int_{0}^{+\infty}y\,\mathrm{d}t$。

??? note "习题答案"
    **1.** $\tau=RC=10^{-3}\ \mathrm{s}$，$v_C(t)=1-\mathrm{e}^{-1000t}\ \mathrm{V}$；$i_C=C\dot v_C=1\times10^{-3}\mathrm{e}^{-1000t}\ \mathrm{A}=\mathrm{e}^{-1000t}\ \mathrm{mA}$，故 $i_C(0^{+})=1\ \mathrm{mA}$——换路瞬间电容相当于短路。

    **2.** $D_1$ 的首列为 $1,2,\frac{2\cdot2-1\cdot1}{2}=\frac32,1$，全正，故 $D_1$ 是 Hurwitz 多项式；确实 $D_1=(s+1)(s^{2}+s+1)$，根为 $-1$ 与 $-\frac12\pm\mathrm{j}\frac{\sqrt3}{2}$。$D_2$ 的首列为 $1,1,\frac{1\cdot2-1\cdot8}{1}=-6,8$，变号两次，故有两个右半平面零点；确实 $D_2=(s+2)(s^{2}-s+4)$，根为 $-2$ 与 $\frac{1\pm\mathrm{j}\sqrt{15}}{2}$。

    **3.** $Y(s)=\frac{1}{(s+2)(s+3)}=\frac{1}{s+2}-\frac{1}{s+3}$，故 $y=\mathrm{e}^{-2t}-\mathrm{e}^{-3t}$。核对：$y(0^{+})=0$；$y'(0^{+})=h(0^{+})x(0^{+})=1$，与 $-2+3=1$ 一致；$\int_{0}^{+\infty}y\,\mathrm{d}t=Y(0)=\frac16=H(0)X(0)$，与 $\frac12-\frac13=\frac16$ 一致。

## 相关页面

- [拉普拉斯变换](../../math/math-physics/laplace-transform.md)：本页用到的变换、反演与卷积定理。
- [正弦稳态与相量法](ac-phasors.md)：阻抗与相量；令 $s=\mathrm{j}\omega$ 时 s 域模型退化为相量模型。
- [频率响应与谐振](frequency-resonance.md)：令 $s=\mathrm{j}\omega$ 后回读频域，得到 Bode 图与谐振曲线。
- [二端口网络](two-port.md)：用同一套 s 域参数描述端口，并讨论端接与互易。
- [电路分析](index.md)：本课程的目录与阅读顺序。
