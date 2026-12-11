# 一阶与二阶电路的暂态分析

电阻电路任何时刻的电压电流只由当时的激励决定，所以它不「记忆」；一旦接入电容或电感，储能就成为状态，换路之后电路必须先经过一段**暂态**才落到新的稳态。这一页用时间域的语言把这段过程算清楚：储能元件的伏安关系与换路定则给出初值，一阶电路的三个基本响应与三要素法给出解析解，二阶 RLC 的特征根给出衰减与振荡的分界，最后用阶跃、冲激响应与状态方程把这些结果串成线性系统的统一图景。

!!! tip "前置与后续"
    前置：分离变量与一阶线性方程（[一阶方程](../../math/ode/ode-first-order.md)）、常系数方程与特征根（[高阶线性方程](../../math/ode/ode-higher-order.md)）；元件的场论来源见[静电场](../electromagnetism/electrostatics.md)（电容）与[稳恒电流与磁场](../electromagnetism/magnetostatics.md)（电磁感应）。
    后续：把同一组方程搬到复频域求解释[动态电路的 s 域分析](s-domain.md)；二阶响应的频域形状（$Q$ 值、通频带）见[频率响应与谐振](frequency-resonance.md)；暂态结束后的稳态见[正弦稳态与相量法](ac-phasors.md)；系统的矩阵语言见[线性方程组](../../math/ode/ode-systems.md)。

## 1. 储能元件的伏安关系与储能

**动机.** 电阻的电压电流由代数关系 $v=Ri$ 联系，任一时刻知道一个就知道另一个，所以电阻不记忆。电容与电感则含时间导数：今天的电压、电流取决于从历史上累积到今天的电荷与磁通。要描述换路后的过程，必须先把这两个元件认成**状态**的载体，而不是通路里的元件。

!!! abstract "定义 1.1（电容与电感的伏安关系）"
    设 $v_C$ 与 $i_C$、$v_L$ 与 $i_L$ 都取关联参考方向，则

    $$i_C=C\frac{\mathrm{d}v_C}{\mathrm{d}t},\qquad v_L=L\frac{\mathrm{d}i_L}{\mathrm{d}t},$$

    积分形式为

    $$v_C(t)=v_C(t_0)+\frac{1}{C}\int_{t_0}^{t}i_C(\tau)\,\mathrm{d}\tau,\qquad i_L(t)=i_L(t_0)+\frac{1}{L}\int_{t_0}^{t}v_L(\tau)\,\mathrm{d}\tau.$$

    右式说明：$v_C$ 与 $i_L$ 的现值＝初值＋一段积分，故称二者为电路的**状态量**，其余电压电流只是它们的代数组合。

!!! abstract "定理 1.1（储能与无源性）"
    关联方向下 $p_C=v_Ci_C$、$p_L=v_Li_L$，于是

    $$w_C(t)=\frac{1}{2}Cv_C^{2}(t),\qquad w_L(t)=\frac{1}{2}Li_L^{2}(t),$$

    两者非负；元件不消耗能量，只在自身与电路其余部分之间搬运。

??? note "推导"
    **要证**：$w_C=\frac12Cv_C^2$ 与 $w_L=\frac12Li_L^2$。

    **已知**：(i) 定义 1.1 的 $i_C=C\dot v_C$ 与 $v_L=L\dot i_L$；(ii) 关联方向下瞬时功率 $p=vi$；(iii) 取 $t_0\to-\infty$ 时储能为零，$w(t)=\int_{-\infty}^{t}p\,\mathrm{d}\tau$。

    **第一步**（把功率写成全导数）：$p_C=v_C\,C\dot v_C=\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac12Cv_C^2\right)$，同理 $p_L=Li_L\dot i_L=\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac12Li_L^2\right)$。这一步能用，是因为 $C$、$L$ 为常数，系数可以整个放进导数里。

    **第二步**（从 $-\infty$ 积到 $t$）：$w_C=\int_{-\infty}^{t}\frac{\mathrm{d}}{\mathrm{d}\tau}\left(\frac12Cv_C^2\right)\mathrm{d}\tau=\frac12Cv_C^2(t)-\frac12Cv_C^2(-\infty)$，由已知 (iii) 末项为零；对 $w_L$ 同一做法。

    **结论**：$w_C=\frac12Cv_C^2\ge0$、$w_L=\frac12Li_L^2\ge0$，$p_C,p_L$ 的符号只表示能量流向。$\square$

两个马上要用的推论。其一：有限激励不能瞬时吞吐有限能量，所以 $v_C$ 与 $i_L$ 在换路瞬间连续。其二：直流稳态下 $\dot v_C=\dot i_L=0$，即**电容相当于开路、电感相当于短路**——这条替换规则是后面所有 $0^{-}$ 电路与稳态电路分析的根据。

## 2. 换路定则与两个瞬间

**动机.** 开关在 $t=0$ 动作，拓扑突变，微分方程也跟着变。要解 $t\ge0$ 的方程，必须先有起点；起点不能靠「稳态」猜，只能由储能元件的连续性给出。

!!! abstract "定义 2.1（换路与 $0^{-}$、$0^{+}$）"
    开关动作、元件接入或断开统称**换路**；换路前一瞬间记 $t=0^{-}$、后一瞬间记 $t=0^{+}$，两者间隔趋于零。$0^{-}$ 时电路已按旧拓扑处于稳态（或先给定了状态），$0^{+}$ 时已按新拓扑工作，但状态量取换路定则给出的值。

!!! abstract "定理 2.1（换路定则）"
    若换路瞬间电容电流 $i_C$ 与电感电压 $v_L$ 有界（不含冲激），则

    $$v_C(0^{+})=v_C(0^{-}),\qquad i_L(0^{+})=i_L(0^{-}).$$

??? note "证明"
    **要证**：在 $i_C$、$v_L$ 有界的条件下，状态量 $v_C$、$i_L$ 在换路瞬间不跳变。

    **已知**：(i) 定义 1.1 的积分形式；(ii) 存在常数 $M,N$ 使 $|i_C(t)|\le M$、$|v_L(t)|\le N$ 在 $[0^{-},0^{+}]$ 上成立；(iii) 区间长度 $\Delta t=0^{+}-0^{-}\to0$。

    **第一步**（把跳变量写成积分）：$v_C(0^{+})-v_C(0^{-})=\frac1C\int_{0^{-}}^{0^{+}}i_C\,\mathrm{d}t$。

    **第二步**（估计积分）：$\left|\int_{0^{-}}^{0^{+}}i_C\,\mathrm{d}t\right|\le M\Delta t\to0$，故 $v_C(0^{+})=v_C(0^{-})$；对电感用同一估计，$|i_L(0^{+})-i_L(0^{-})|=\frac1L\left|\int v_L\,\mathrm{d}t\right|\le N\Delta t/L\to0$。

    **结论**：有限激励下 $v_C$、$i_L$ 连续，$0^{-}$ 的值可以直接抄给 $0^{+}$。$\square$

实用流程分两步。第一步求状态量：在 $0^{-}$ 电路里按直流稳态把 $C$ 开路、$L$ 短路，解出 $v_C(0^{-})$、$i_L(0^{-})$，再由定理 2.1 得到 $v_C(0^{+})$、$i_L(0^{+})$。第二步求其余初值：画出 $0^{+}$ 电路，把 $C$ 换成一个电压为 $v_C(0^{+})$ 的电压源、把 $L$ 换成一个电流为 $i_L(0^{+})$ 的电流源，剩下的纯电阻网络用 KCL、KVL 一次解出。反过来，若电感被理想电流源强行断开、或电容被理想电压源强行换路，$v_L$ 或 $i_C$ 会含冲激，定理 2.1 的前提失效，此时必须把冲激强度单独记账。

## 3. 一阶电路：零输入、零状态与时间常数

**动机.** 只含一个独立储能元件的电路，状态方程是一阶的，通解里只有一个自由模式。把激励与初值分开看，就得到零输入与零状态两个普适形状，而它们共用的参数只有一个——$\tau$。

!!! abstract "定义 3.1（时间常数与等效电阻）"
    一阶电路的特征根为 $-1/\tau$，$\tau$ 称**时间常数**（单位 s）：RC 电路 $\tau=R_{\mathrm{eq}}C$，RL 电路 $\tau=L/R_{\mathrm{eq}}$。$R_{\mathrm{eq}}$ 是换路后从储能元件两端看进去的戴维南等效电阻，求法是把独立源置零（电压源短路、电流源开路）后算端口电阻。

!!! abstract "定理 3.1（零输入响应）"
    $t\ge0$ 内无激励、仅由初值 $v_C(0^{+})=V_0$ 驱动的 RC 回路中

    $$v_C(t)=V_0\,\mathrm{e}^{-t/\tau},\qquad i_C(t)=-\frac{V_0}{R}\,\mathrm{e}^{-t/\tau},\qquad t\ge0 .$$

??? note "推导"
    **要证**：上式及其中的 $\tau=RC$。

    **已知**：(i) 定义 1.1 的 $i_C=C\dot v_C$；(ii) 放电回路的 KVL：$Ri_C+v_C=0$；(iii) 初值 $v_C(0^{+})=V_0$。

    **第一步**（列方程）：把 (i) 代入 (ii) 得 $RC\dot v_C+v_C=0$，即 $\dot v_C=-\frac{1}{RC}v_C$，一阶线性齐次方程，特征根 $s=-\frac{1}{RC}$，故 $\tau=RC$。

    **第二步**（分离变量求解）：$v_C\ne0$ 时 $\frac{\mathrm{d}v_C}{v_C}=-\frac{\mathrm{d}t}{RC}$，积分得 $\ln|v_C|=-\frac{t}{RC}+c_1$，即 $v_C=A\mathrm{e}^{-t/(RC)}$。

    **第三步**（定常数）：令 $t=0^{+}$ 得 $A=v_C(0^{+})=V_0$；再由 (i) 求 $i_C=C\dot v_C=-\frac{V_0}{R}\mathrm{e}^{-t/\tau}$，负号表示电流实际从电容正端流出。

    **结论**：$v_C=V_0\mathrm{e}^{-t/\tau}$，$i_C=-\frac{V_0}{R}\mathrm{e}^{-t/\tau}$，$\tau=RC$。$\square$

零状态响应则把注意力放在激励上：阶跃 $u_S=V_s\varepsilon(t)$ 接入时 $v_C=V_s\left(1-\mathrm{e}^{-t/\tau}\right)$、$i_C=\frac{V_s}{R}\mathrm{e}^{-t/\tau}$；RL 电路换电流源有对偶结果 $i_L=I_s\left(1-\mathrm{e}^{-t/\tau}\right)$。两条曲线都从元件在 $0^{+}$ 相当于短路或开路的初始值出发，按 $\tau$ 指数趋近终值：经过一个 $\tau$ 走完剩余差的 $63.2\%$，经过 $3\tau$ 走完约 $95\%$。

全响应＝零输入＋零状态，$v_C=V_0\mathrm{e}^{-t/\tau}+V_s\left(1-\mathrm{e}^{-t/\tau}\right)$。这不是新公式，而是同一个一阶方程按初值与激励拆成两项，两项共用同一个 $\tau$（[动态电路的 s 域分析](s-domain.md) 在复频域给出同样的分解）。$\tau$ 也可以读成几何量：若保持初始斜率 $-V_0/\tau$ 不变，曲线会在 $t=\tau$ 处降到零。

## 4. 三要素法：直流激励下的全响应

**动机.** 一阶电路受恒定激励时，任何响应量都由三个数决定：初值、稳态值、时间常数。三要素法把「解微分方程」换成「求三张电路图」，是手算暂态最常用的套路。

!!! abstract "定义 4.1（初始值与稳态值）"
    对 $t\ge0$ 的响应量 $y$，$y(0^{+})$ 称**初始值**，由 $0^{+}$ 电路（含定理 2.1 给出的状态量）确定；$y(\infty)$ 称**稳态值**，由 $t\to\infty$ 的电路（$C$ 开路、$L$ 短路）确定。

!!! abstract "定理 4.1（三要素公式）"
    一阶电路在 $t\ge0$ 内受恒定激励，则任何响应量满足

    $$y(t)=y(\infty)+\left[y(0^{+})-y(\infty)\right]\mathrm{e}^{-t/\tau},\qquad t\ge0,$$

    其中 $\tau$ 由换路后的 $R_{\mathrm{eq}}$ 与储能元件给出，与 $y$ 的具体选择无关。

??? note "证明"
    **要证**：任意响应量都取三要素形式，且三个量对同一网络的所有 $y$ 共用。

    **已知**：(i) $t\ge0$ 内网络只有一个独立储能元件，状态量 $x$（$v_C$ 或 $i_L$）满足 $\dot x=-\frac{1}{\tau}x+\frac{b}{\tau}$，$b$ 为常数；(ii) 其余响应量与 $x$、激励 $u$ 只通过电阻网络的代数关系联系：$y=\lambda x+\mu u$；(iii) $u$ 在 $t\ge0$ 内为常数。

    **第一步**（化成齐次方程）：令 $\dot x=0$ 得稳态 $x(\infty)=b$；代入原方程得 $\dot x=-\frac{1}{\tau}\left[x-x(\infty)\right]$。令 $z=x-x(\infty)$，则 $\dot z=-z/\tau$，$z(0^{+})=x(0^{+})-x(\infty)$。

    **第二步**（解齐次方程）：由定理 3.1 的推导，$z(t)=z(0^{+})\mathrm{e}^{-t/\tau}$，即 $x(t)=x(\infty)+\left[x(0^{+})-x(\infty)\right]\mathrm{e}^{-t/\tau}$。

    **第三步**（推广到任意 $y$）：由 (ii)(iii)，$y(\infty)=\lambda x(\infty)+\mu u$、$y(0^{+})=\lambda x(0^{+})+\mu u$，相减得 $y(0^{+})-y(\infty)=\lambda\left[x(0^{+})-x(\infty)\right]$，故 $y-y(\infty)=\lambda z$，与 $x$ 乘同一个衰减因子。

    **结论**：一阶电路中所有响应量共用同一个 $\tau$，形状只由三要素决定。$\square$

用法就是三张图：$0^{-}$ 图求状态量并搬到 $0^{+}$，$0^{+}$ 图求 $y(0^{+})$，$\infty$ 图求 $y(\infty)$，再在换路后的拓扑上把独立源置零、从储能元件端口求 $R_{\mathrm{eq}}$ 得 $\tau$。适用边界也要记住：拓扑与激励在 $t\ge0$ 内不变；激励为正弦、冲激，或开关多次动作时必须分段或换用别的方法；二阶电路不能直接套用，但「初值＋稳态＋特征根」的思路照样有效。

## 5. 二阶 RLC 电路：特征根与三种阻尼

**动机.** 两个独立储能元件给出两个自由度，状态方程是二阶的；判别式的正负把解分成两族，一族是两个实指数，一族是一对共轭复数。前者单调爬升，后者一边振荡一边衰减——这就是电路中振荡的来源。

!!! abstract "定义 5.1（串联 RLC 的特征方程与阻尼参数）"
    串联 RLC 由 $R,L,C$ 与电压源 $u_S$ 组成、以 $v_C$ 为响应时，

    $$\ddot v_C+2\alpha\dot v_C+\omega_0^{2}v_C=\omega_0^{2}u_S,\qquad \alpha=\frac{R}{2L},\quad \omega_0=\frac{1}{\sqrt{LC}},\quad \zeta=\frac{\alpha}{\omega_0}=\frac{R}{2}\sqrt{\frac{C}{L}}.$$

    其中 $\alpha$ 称**阻尼系数**，$\omega_0$ 称无阻尼自然频率，$\zeta$ 称**阻尼比**；令右端为零即得特征方程，其根为 $s_{1,2}=-\alpha\pm\sqrt{\alpha^{2}-\omega_0^{2}}$。

??? note "推导"
    **要证**：上述方程与三条参数表达式。

    **已知**：(i) 定义 1.1 的元件关系；(ii) 串联回路 KVL：$v_L+v_R+v_C=u_S$；(iii) 电流 $i=C\dot v_C$ 由电源经 $R$、$L$ 流入电容。

    **第一步**（把元件电压都换成 $v_C$）：$v_R=Ri=RC\dot v_C$，$v_L=L\dot i=LC\ddot v_C$。

    **第二步**（代入 KVL）：$LC\ddot v_C+RC\dot v_C+v_C=u_S$，除以 $LC$ 得 $\ddot v_C+\frac{R}{L}\dot v_C+\frac{1}{LC}v_C=\frac{u_S}{LC}$，与定义 5.1 对照读出 $2\alpha=\frac{R}{L}$、$\omega_0^2=\frac{1}{LC}$。

    **第三步**（求特征根）：右端取零，试解 $v_C=\mathrm{e}^{st}$ 得 $s^2+2\alpha s+\omega_0^2=0$，于是 $s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$，判别式 $\alpha^2-\omega_0^2$ 的正负决定根为实或复。

    **结论**：$\alpha=\frac{R}{2L}$、$\omega_0=\frac{1}{\sqrt{LC}}$、$s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$。$\square$

!!! abstract "定理 5.1（三种阻尼形态）"
    按 $\zeta$ 与 1 的关系，零输入解分三类：

    - 过阻尼（$\zeta>1$，即 $R>2\sqrt{L/C}$）：$s_1\ne s_2$ 为负实数，$v_C=A_1\mathrm{e}^{s_1t}+A_2\mathrm{e}^{s_2t}$，两个单调衰减模式叠加，不振荡；
    - 临界阻尼（$\zeta=1$，即 $R=2\sqrt{L/C}$）：$s_{1,2}=-\alpha$ 是二重根，$v_C=(A_1+A_2t)\mathrm{e}^{-\alpha t}$，非振荡情形中到达稳态最快；
    - 欠阻尼（$\zeta<1$）：$s_{1,2}=-\alpha\pm\mathrm{j}\omega_d$，$\omega_d=\sqrt{\omega_0^2-\alpha^2}=\omega_0\sqrt{1-\zeta^2}$，$v_C=\mathrm{e}^{-\alpha t}\left(A_1\cos\omega_d t+A_2\sin\omega_d t\right)$，衰减振荡。

    三种情形的 $A_1,A_2$ 都由 $v_C(0^{+})$ 与 $i_L(0^{+})=C\dot v_C(0^{+})$ 两个初值条件定出。

分界点 $R=2\sqrt{L/C}$ 只由 $L,C$ 决定，与激励无关；固定 $L,C$ 而增大 $R$，电路依次经过欠阻尼、临界、过阻尼。欠阻尼下 $\omega_d=\omega_0\sqrt{1-\zeta^2}<\omega_0$：阻尼越大，振荡越慢、衰减越快；$R\to0$ 时 $\alpha\to0$，退化为等幅振荡 $\omega_0$。特征根就是[动态电路的 s 域分析](s-domain.md) 中分母的零点，也是[频率响应与谐振](frequency-resonance.md) 里 $Q=1/(2\zeta)$ 与通频带的来源；欠阻尼阶跃响应越过终值再振荡回落，首个峰的超调量为 $\mathrm{e}^{-\pi\zeta/\sqrt{1-\zeta^2}}$。

## 6. 阶跃响应、冲激响应与状态变量法初步

**动机.** 换路通常被理想化为「在 $t=0$ 加上一个阶跃」，而极短极强的扰动被理想化为冲激；两者只差一次求导。把电路写成一阶方程组后，这些关系就是线性系统的基本事实，也解释了为什么独立储能元件的个数等于状态变量个数、等于特征多项式的次数。

!!! abstract "定义 6.1（阶跃响应与冲激响应）"
    零状态下，以单位阶跃 $\varepsilon(t)$ 为激励的响应记 $s(t)$（阶跃响应），以单位冲激 $\delta(t)$ 为激励的响应记 $h(t)$（冲激响应）。二者只由网络结构与参数决定，与激励幅度无关。

!!! abstract "定理 6.1（冲激响应是阶跃响应的导数）"
    线性时不变电路的零状态响应满足 $h(t)=\frac{\mathrm{d}s(t)}{\mathrm{d}t}$；对一阶 RC 低通（以 $v_C$ 为响应）$s(t)=\left(1-\mathrm{e}^{-t/\tau}\right)\varepsilon(t)$，故 $h(t)=\frac{1}{\tau}\mathrm{e}^{-t/\tau}\varepsilon(t)$。

??? note "推导"
    **要证**：$h=\dot s$，并由此得 RC 低通的冲激响应。

    **已知**：(i) 电路线性时不变，故零状态响应可叠加；(ii) $\varepsilon(t)=\int_{-\infty}^{t}\delta(\tau)\,\mathrm{d}\tau$，即 $\dot\varepsilon=\delta$；(iii) 由定理 4.1，RC 低通的阶跃响应 $s(t)=1-\mathrm{e}^{-t/\tau}$（$t\ge0$）。

    **第一步**（把阶跃拆成冲激的叠加）：由 (ii)，$\varepsilon$ 是无穷多个移位冲激之和，而移位冲激 $\delta(t-\tau)$ 的响应是 $h(t-\tau)$（时不变性），由叠加得 $s(t)=\int_{0}^{t}h(t-\tau)\,\mathrm{d}\tau$，换元即得 $s(t)=\int_{0}^{t}h(\tau)\,\mathrm{d}\tau$。

    **第二步**（对 $t$ 求导）：由微积分基本定理，$\frac{\mathrm{d}}{\mathrm{d}t}\int_{0}^{t}h(\tau)\mathrm{d}\tau=h(t)$，故 $h=\dot s$；若 $s$ 在 $t=0$ 处有跳变，$h$ 还要加一项冲激，RC 低通 $s(0^{+})=0$ 无跳变，故无此项。

    **第三步**（代入一阶结果）：$s(t)=1-\mathrm{e}^{-t/\tau}$ 求导得 $h(t)=\frac{1}{\tau}\mathrm{e}^{-t/\tau}$；$t=0^{+}$ 时 $h=\frac{1}{RC}$，与「冲激瞬间电流全走电容、由 $RCv_C(0^{+})=1$ 定初值」的结论一致。

    **结论**：$h=\dot s$，RC 低通的 $h(t)=\frac{1}{\tau}\mathrm{e}^{-t/\tau}\varepsilon(t)$。$\square$

把上述情形写成矩阵形式，就是状态变量法。取 $\boldsymbol{x}=\begin{bmatrix}v_C & i_L\end{bmatrix}^{\mathsf T}$，则

$$\dot{\boldsymbol{x}}=A\boldsymbol{x}+B\boldsymbol{u},\qquad \boldsymbol{y}=C\boldsymbol{x}+D\boldsymbol{u},$$

对串联 RLC 有

$$\frac{\mathrm{d}}{\mathrm{d}t}\begin{bmatrix}v_C\\ i_L\end{bmatrix}=\begin{bmatrix}0 & 1/C\\ -1/L & -R/L\end{bmatrix}\begin{bmatrix}v_C\\ i_L\end{bmatrix}+\begin{bmatrix}0\\ 1/L\end{bmatrix}u_S .$$

!!! abstract "定理 6.2（状态矩阵的特征多项式）"
    对上述 $A$，$\det(sI-A)=s^{2}+\frac{R}{L}s+\frac{1}{LC}$，与定义 5.1 的特征方程逐项相同；矩阵阶数等于独立储能元件个数，初值只需给定状态向量 $\boldsymbol{x}(0^{+})$。

??? note "证明"
    **要证**：$\det(sI-A)$ 与定义 5.1 的特征多项式一致。

    **已知**：$A=\begin{bmatrix}0 & 1/C\\ -1/L & -R/L\end{bmatrix}$，$I$ 为二阶单位矩阵。

    **第一步**（写出 $sI-A$）：$sI-A=\begin{bmatrix}s & -1/C\\ 1/L & s+R/L\end{bmatrix}$。

    **第二步**（算行列式）：$\det(sI-A)=s\left(s+\frac{R}{L}\right)-\left(-\frac{1}{C}\right)\frac{1}{L}=s^2+\frac{R}{L}s+\frac{1}{LC}$。

    **结论**：$\det(sI-A)=s^2+\frac{R}{L}s+\frac{1}{LC}$，与定义 5.1 的齐次特征方程相同，故 $A$ 的特征值就是自然频率 $s_{1,2}$。$\square$

状态方程的好处是「一阶化」：任意高阶电路都化成一阶方程组，解为 $\boldsymbol{x}(t)=\mathrm{e}^{At}\boldsymbol{x}(0^{+})+\int_{0}^{t}\mathrm{e}^{A(t-\tau)}B\boldsymbol{u}(\tau)\,\mathrm{d}\tau$，其理论见[线性方程组](../../math/ode/ode-systems.md)。第一项正是零输入响应，第二项正是零状态响应，前面所有公式都是它的特例。

## 例题

!!! example "例 7.1（RC 充电曲线）"
    $U_S=10\ \mathrm{V}$、$R=10\ \mathrm{k}\Omega$、$C=10\ \mu\mathrm{F}$ 串联，$t=0$ 接入电源，$v_C(0^{-})=0$。求 $v_C(t)$ 与 $i_C(t)$、$v_C$ 达到 $6\ \mathrm{V}$ 的时刻，以及电源供出的能量与电容最终储能。

??? note "解答"
    $\tau=RC=10^{4}\times10^{-5}=0.1\ \mathrm{s}$。三要素为 $v_C(0^{+})=0$、$v_C(\infty)=10\ \mathrm{V}$，故 $v_C(t)=10\left(1-\mathrm{e}^{-10t}\right)\ \mathrm{V}$，$i_C=C\dot v_C=10^{-3}\mathrm{e}^{-10t}\ \mathrm{A}=1\ \mathrm{mA}\cdot\mathrm{e}^{-10t}$。

    达 $6\ \mathrm{V}$：$1-\mathrm{e}^{-10t}=0.6$，即 $\mathrm{e}^{-10t}=0.4$，$t=0.1\ln2.5\approx91.6\ \mathrm{ms}$，仍不足一个 $\tau$。

    能量：$W_C=\frac12CU_S^2=0.5\ \mathrm{mJ}$；电源供出 $W_S=U_S\int_0^{\infty}i_C\,\mathrm{d}t=U_SCU_S=CU_S^2=1\ \mathrm{mJ}$。差出的 $0.5\ \mathrm{mJ}$ 全消耗在 $R$ 上，与 $R$ 的取值无关，充电效率恒为 $1/2$。

!!! example "例 7.2（RLC 欠阻尼的振荡参数）"
    串联 $R=2\ \Omega$、$L=1\ \mathrm{mH}$、$C=1\ \mu\mathrm{F}$，零输入，$v_C(0^{+})=10\ \mathrm{V}$、$i_L(0^{+})=0$。求特征根、阻尼比、振荡周期与频率、每周期幅值衰减，并指出临界阻尼所需的 $R$。

??? note "解答"
    $\omega_0=\frac{1}{\sqrt{LC}}=10^{4.5}\approx3.16\times10^{4}\ \mathrm{rad/s}$，$\alpha=\frac{R}{2L}=\frac{2}{2\times10^{-3}}=10^{3}\ \mathrm{s^{-1}}$，$\zeta=\frac{\alpha}{\omega_0}\approx0.0316<1$，属欠阻尼。

    $s_{1,2}=-\alpha\pm\mathrm{j}\omega_d=-1000\pm\mathrm{j}\,3.16\times10^{4}$，其中 $\omega_d=\sqrt{\omega_0^2-\alpha^2}\approx3.16\times10^{4}\ \mathrm{rad/s}$（$\omega_d/\omega_0\approx0.9995$）。

    $T=\frac{2\pi}{\omega_d}\approx1.99\times10^{-4}\ \mathrm{s}$，即 $f\approx5.03\ \mathrm{kHz}$；每周期幅值乘 $\mathrm{e}^{-\alpha T}=\mathrm{e}^{-0.199}\approx0.82$，衰减很慢，对应 $Q=\frac{1}{2\zeta}\approx16$。

    临界阻尼要求 $\zeta=1$，即 $R=2\sqrt{L/C}=2\sqrt{10^{-3}/10^{-6}}\approx63.2\ \Omega$；$R>63.2\ \Omega$ 为过阻尼。

    又因 $i_L(0^{+})=0$ 使 $\dot v_C(0^{+})=i_L(0^{+})/C=0$，故 $v_C=\mathrm{e}^{-1000t}\left(10\cos\omega_dt+0.316\sin\omega_dt\right)\ \mathrm{V}\approx10\,\mathrm{e}^{-1000t}\cos\omega_dt\ \mathrm{V}$，包络为 $\pm10\mathrm{e}^{-1000t}$。

!!! example "例 7.3（三要素法求全响应）"
    $U_S=12\ \mathrm{V}$ 经 $R_1=3\ \mathrm{k}\Omega$ 接到节点 $A$，$A$ 与地之间并接 $C=2\ \mu\mathrm{F}$ 与 $R_2=6\ \mathrm{k}\Omega$；$R_2$ 支路的开关 $S$ 在 $t<0$ 时断开、$t=0$ 时闭合。求 $v_C(t)$、$i_C(t)$ 与 $i_{R1}(t)$。

??? note "解答"
    $0^{-}$ 时 $R_2$ 支路断开、$C$ 开路，全部电流为零，故 $v_C(0^{-})=U_S=12\ \mathrm{V}$，由定理 2.1 得 $v_C(0^{+})=12\ \mathrm{V}$。$t\to\infty$ 时 $C$ 开路，$R_1,R_2$ 分压：$v_C(\infty)=12\times\frac{6}{3+6}=8\ \mathrm{V}$。$R_{\mathrm{eq}}=R_1\parallel R_2=2\ \mathrm{k}\Omega$，$\tau=R_{\mathrm{eq}}C=2\times10^{3}\times2\times10^{-6}=4\ \mathrm{ms}$。

    三要素公式给 $v_C(t)=8+4\mathrm{e}^{-250t}\ \mathrm{V}$（$t\ge0$，$250\ \mathrm{s^{-1}}=1/\tau$）。

    $i_C=C\dot v_C=2\times10^{-6}\times(-1000)\mathrm{e}^{-250t}=-2\,\mathrm{e}^{-250t}\ \mathrm{mA}$；$i_C$ 取由节点流入电容的方向，负号表示电流实际从电容流出。$0^{+}$ 时 $R_2$ 上电压 $12\ \mathrm{V}$ 给出 $2\ \mathrm{mA}$，而 $R_1$ 两端电压为零不供电流，可见这 $2\ \mathrm{mA}$ 全部来自放电的电容。

    $i_{R1}(0^{+})=\frac{12-12}{3}=0$、$i_{R1}(\infty)=\frac{12-8}{3}\approx1.333\ \mathrm{mA}$，同一 $\tau$ 得 $i_{R1}(t)=1.333\left(1-\mathrm{e}^{-250t}\right)\ \mathrm{mA}$。

    检验：$v_C=10\ \mathrm{V}$ 时 $10=8+4\mathrm{e}^{-250t}$，即 $\mathrm{e}^{-250t}=0.5$，$t=4\ln2\approx2.77\ \mathrm{ms}$。

## 习题

1. $L=0.2\ \mathrm{H}$ 与 $R=10\ \Omega$ 串联，$t=0$ 接入 $U_S=10\ \mathrm{V}$，$i_L(0^{-})=0$。求 $\tau$、$i_L(t)$、$i_L$ 达到 $0.5\ \mathrm{A}$ 的时刻与稳态储能。
2. 串联 RLC 取 $L=1\ \mathrm{mH}$、$C=1\ \mathrm{nF}$。求临界阻尼所需的 $R$；若取 $R=1\ \mathrm{k}\Omega$，判断阻尼类型并求 $\zeta$ 与 $\omega_d$。
3. 一阶 RC 低通（$R$、$C$ 串联，以 $v_C$ 为响应）在零状态下受单位冲激电压激励。用定理 6.1 求 $h(t)$，并说明 $h(0^{+})$ 为什么等于 $\frac{1}{RC}$。

??? note "习题答案"
    1. $\tau=L/R=0.02\ \mathrm{s}$，$i_L(t)=1\left(1-\mathrm{e}^{-50t}\right)\ \mathrm{A}$；由 $0.5=1-\mathrm{e}^{-50t}$ 得 $t=\frac{\ln2}{50}\approx13.9\ \mathrm{ms}$；稳态 $i_L(\infty)=1\ \mathrm{A}$，储能 $w_L=\frac12Li^2=0.1\ \mathrm{J}$，此时 $R$ 上耗散 $10\ \mathrm{W}$。
    2. $\omega_0=\frac{1}{\sqrt{LC}}=10^{6}\ \mathrm{rad/s}$，临界阻尼 $R=2\sqrt{L/C}=2\sqrt{10^{6}}=2\ \mathrm{k}\Omega$。取 $R=1\ \mathrm{k}\Omega<2\ \mathrm{k}\Omega$ 属欠阻尼，$\zeta=\frac{R}{2}\sqrt{\frac{C}{L}}=500\times10^{-3}=0.5$，$\omega_d=\omega_0\sqrt{1-\zeta^2}\approx8.66\times10^{5}\ \mathrm{rad/s}$。
    3. $s(t)=\left(1-\mathrm{e}^{-t/\tau}\right)\varepsilon(t)$ 求导得 $h(t)=\frac{1}{\tau}\mathrm{e}^{-t/\tau}\varepsilon(t)$，$\tau=RC$，故 $h(0^{+})=\frac{1}{RC}$。物理上冲激把电压—时间面积 $1$ 分配给 $R$ 与 $C$：$\int u_S\,\mathrm{d}t=R\int i\,\mathrm{d}t+\int v_C\,\mathrm{d}t$，$v_C$ 有界故末项为零，而 $\int i\,\mathrm{d}t=Cv_C(0^{+})$，于是 $RCv_C(0^{+})=1$，$v_C(0^{+})=\frac{1}{RC}$，随后按零输入衰减。

## 相关页面

- [动态电路的 s 域分析](s-domain.md)：同一批过程的复频域解法、网络函数与稳定性判据。
- [频率响应与谐振](frequency-resonance.md)：二阶响应的幅频、$Q$ 值与通频带，与本页的阻尼比互为表里。
- [正弦稳态与相量法](ac-phasors.md)：暂态结束后的稳态计算与交流功率。
- [一阶方程](../../math/ode/ode-first-order.md)：分离变量与线性方程的通解。
- [高阶线性方程](../../math/ode/ode-higher-order.md)：特征根、重根与阻尼振荡的完整理论。
- [线性方程组](../../math/ode/ode-systems.md)：状态方程、矩阵指数与相平面。
- [静电场](../electromagnetism/electrostatics.md)：电容的电荷—电压关系的场论来源。
- [电路理论](index.md)：本模块的阅读顺序。