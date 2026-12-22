# 一阶与二阶电路的暂态分析

电阻电路任一时刻的电压、电流只由当时激励决定，不“记忆”；接入电容或电感后，储能成为状态，换路后的电路要先经过一段**暂态**（transient）才落到新稳态。本页从储能元件的伏安关系与换路定则出发，经一阶三要素法与二阶 RLC 阻尼分类，到阶跃、冲激响应与状态方程；以下只讨论集总、线性、时不变电路，且换路后拓扑在 $t\ge0$ 内不变。

!!! tip "前置与后续"
    前置：[一阶方程](../../math/ode/ode-first-order.md)（分离变量与一阶线性方程）、[高阶线性方程](../../math/ode/ode-higher-order.md)（常系数方程与特征根）。
    后续：[正弦稳态与相量法](ac-phasors.md)（暂态结束后的稳态）、[动态电路的 s 域分析](s-domain.md)（同一组方程的复频域解法）。

## 1. 储能元件的伏安关系与储能

**动机.** 电阻的电压、电流由 $v=Ri$ 代数联系，不记忆；电容与电感含时间导数，当前值取决于历史累积的电荷与磁通，故先把它们当作**状态**的载体。

!!! abstract "定义 1.1（电容与电感的伏安关系）"
    设 $v_C$ 与 $i_C$、$v_L$ 与 $i_L$ 都取**关联参考方向**（associated reference direction），则

    $$i_C=C\frac{\mathrm{d}v_C}{\mathrm{d}t},\qquad v_L=L\frac{\mathrm{d}i_L}{\mathrm{d}t},$$

    积分形式为

    $$v_C(t)=v_C(t_0)+\frac{1}{C}\int_{t_0}^{t}i_C(\tau)\,\mathrm{d}\tau,\qquad i_L(t)=i_L(t_0)+\frac{1}{L}\int_{t_0}^{t}v_L(\tau)\,\mathrm{d}\tau.$$

    $v_C$、$i_L$ 的现值等于初值加积分，故称二者为电路的状态量（state variable）；记 $\dot x=\mathrm{d}x/\mathrm{d}t$，直流稳态下 $v_C$、$i_L$ 不随时间变化，故 $i_C=0$、$v_L=0$，即电容开路、电感短路。

!!! abstract "定理 1.1（储能与无源性）"
    关联方向下 $p_C=v_Ci_C$、$p_L=v_Li_L$，则

    $$w_C(t)=\frac{1}{2}Cv_C^{2}(t),\qquad w_L(t)=\frac{1}{2}Li_L^{2}(t),$$

    两者非负；元件不消耗能量，只在自身与电路其余部分之间搬运。

??? note "推导"
    **目标**：$w_C=\frac12Cv_C^2$ 与 $w_L=\frac12Li_L^2$。

    **已知**：(1) 定义 1.1 的 $i_C=C\dot v_C$ 与 $v_L=L\dot i_L$；(2) 关联方向下 $p=vi$；(3) $w(t)=\int_{-\infty}^{t}p\,\mathrm{d}\tau$，$w(-\infty)=0$。

    **第一步（写成全导数）**：$p_C=v_C\,C\dot v_C=\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac12Cv_C^2\right)$，$p_L=Li_L\dot i_L=\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac12Li_L^2\right)$。

    **第二步（积分）**：$w_C=\int_{-\infty}^{t}\frac{\mathrm{d}}{\mathrm{d}\tau}\left(\frac12Cv_C^2\right)\mathrm{d}\tau=\frac12Cv_C^2(t)$，$w_L$ 同理。

    **第三步（符号）**：$w_C,w_L\ge0$ 且 $p=\dot w$，故 $p_C,p_L$ 的符号只表示能量的吸收与释放。

    **结论**：$w_C=\frac12Cv_C^2\ge0$、$w_L=\frac12Li_L^2\ge0$，功率符号只表示能量流向。$\square$

## 2. 换路定则与两个瞬间

**动机.** 开关在 $t=0$ 动作，拓扑与微分方程同时改变；解 $t\ge0$ 的方程需要由储能元件的连续性给出的起点。

!!! abstract "定义 2.1（换路与 $0^{-}$、$0^{+}$）"
    开关动作、元件接入或断开统称**换路**（switching）；换路前后的瞬间分别记为 $0^{-}$、$0^{+}$，对应各电压、电流记为 $v(0^{-})$、$i(0^{-})$ 与 $v(0^{+})$、$i(0^{+})$。$0^{-}$ 取旧拓扑在换路前的状态（直流稳态或给定初值），$0^{+}$ 的其余量按新拓扑与状态量初值确定。

!!! abstract "定理 2.1（换路定则）"
    若换路瞬间电容电流 $i_C$ 与电感电压 $v_L$ 有界（不含冲激），则

    $$v_C(0^{+})=v_C(0^{-}),\qquad i_L(0^{+})=i_L(0^{-}).$$

??? note "证明"
    **要证**：$i_C$、$v_L$ 有界时，$v_C$、$i_L$ 在换路瞬间不跳变。

    **已知**：(1) 定义 1.1 的积分形式；(2) $|i_C|\le M$、$|v_L|\le N$ 在 $[0^{-},0^{+}]$ 上成立；(3) $\Delta t=0^{+}-0^{-}\to0$。

    **第一步（写成积分）**：$v_C(0^{+})-v_C(0^{-})=\frac1C\int_{0^{-}}^{0^{+}}i_C\,\mathrm{d}t$，$i_L(0^{+})-i_L(0^{-})=\frac1L\int_{0^{-}}^{0^{+}}v_L\,\mathrm{d}t$。

    **第二步（估计）**：$\left|\int_{0^{-}}^{0^{+}}i_C\,\mathrm{d}t\right|\le M\Delta t\to0$，故 $v_C(0^{+})=v_C(0^{-})$；同理 $i_L(0^{+})=i_L(0^{-})$。

    **第三步（条件失效）**：若 $i_C$ 或 $v_L$ 含冲激，积分不趋于零，状态量可以跳变；例如理想电压源直接并在电容两端。

    **结论**：$i_C$、$v_L$ 不含冲激时 $v_C$、$i_L$ 不跳变，$0^{-}$ 的状态量可直接搬到 $0^{+}$。$\square$

换路前电路已达直流稳态时，$0^{-}$ 电路用 $C$ 开路、$L$ 短路求 $v_C(0^{-})$、$i_L(0^{-})$；初值已给定时直接采用。$0^{+}$ 电路中 $C$ 用电压源 $v_C(0^{+})$、$L$ 用电流源 $i_L(0^{+})$ 替代（电压源极性与 $v_C$ 一致、电流源方向与 $i_L$ 一致），求其余量初值；$t\to\infty$ 的直流稳态才再次用 $C$ 开路、$L$ 短路。若 $i_C$ 或 $v_L$ 含冲激，定理 2.1 失效。

## 3. 一阶电路：零输入、零状态与时间常数

**动机.** 一阶电路只有一个独立储能元件，通解只有一个自由模式；把激励与初值分开，得到零输入、零状态两个形状，共用一个 $\tau$。

!!! abstract "定义 3.1（时间常数与等效电阻）"
    一阶电路的特征根为 $-1/\tau$，$\tau$ 称**时间常数**（time constant，单位 $\mathrm{s}$）：RC 串联电路 $\tau=R_{\mathrm{eq}}C$，RL 串联电路 $\tau=L/R_{\mathrm{eq}}$。$R_{\mathrm{eq}}$ 是换路后从储能元件两端看进去的戴维南等效电阻（见[电阻电路与网络定理](resistive-networks.md)）：独立源置零（电压源短路、电流源开路），受控源保留，用外加电源法求得。

!!! abstract "定理 3.1（零输入与零状态响应）"
    设 RC 串联电路（$v_C$、$i_C$ 关联，$\tau=RC$）在 $t\ge0$ 内拓扑不变，则

    - 零输入响应（zero-input response）：无激励、$v_C(0^{+})=V_0$ 时，$v_C(t)=V_0\mathrm{e}^{-t/\tau}$，$i_C(t)=-\frac{V_0}{R}\mathrm{e}^{-t/\tau}$（$t\ge0$）；
    - 零状态响应（zero-state response）：$0^{-}$ 储能为零、$t=0$ 接入恒定电压 $U_S$ 时，$v_C(t)=U_S\left(1-\mathrm{e}^{-t/\tau}\right)$，$i_C(t)=\frac{U_S}{R}\mathrm{e}^{-t/\tau}$。

    RL 情形（串联 RL，$i_L$ 与 $v_L$ 关联，$\tau=L/R$）：零输入 $i_L(t)=I_0\mathrm{e}^{-t/\tau}$（$i_L(0^{+})=I_0$）；零状态（$t=0$ 接入 $U_S$）$i_L(t)=\frac{U_S}{R}\left(1-\mathrm{e}^{-t/\tau}\right)$。

??? note "推导"
    **目标**：上述零输入与零状态公式。

    **已知**：(1) $i_C=C\dot v_C$（定义 1.1）；(2) 放电 KVL：$Ri_C+v_C=0$，充电 KVL：$Ri_C+v_C=U_S$；(3) $v_C(0^{+})=V_0$（零输入）或 $0$（零状态）。

    **第一步（列方程）**：零输入时 $RC\dot v_C+v_C=0$，特征根 $s=-1/(RC)$，故 $\tau=RC$。

    **第二步（零输入解）**：$\mathrm{d}v_C/v_C=-\mathrm{d}t/(RC)$，积分得 $v_C=A\mathrm{e}^{-t/(RC)}$；由初值得 $A=V_0$，再由 $i_C=C\dot v_C$ 得 $i_C=-(V_0/R)\mathrm{e}^{-t/\tau}$。

    **第三步（零状态解）**：方程为 $RC\dot v_C+v_C=U_S$。令 $v_C=U_S+z$，则 $z=A\mathrm{e}^{-t/\tau}$；由 $v_C(0^{+})=0$ 得 $A=-U_S$，故 $v_C=U_S(1-\mathrm{e}^{-t/\tau})$，$i_C=(U_S/R)\mathrm{e}^{-t/\tau}$。RL 情形把 $C\dot v_C$ 换成 $L\dot i_L$、$v_C$ 换成 $i_L$ 即得同一形式，$\tau=L/R$。

    **结论**：零输入按 $\mathrm{e}^{-t/\tau}$ 衰减，零状态按 $1-\mathrm{e}^{-t/\tau}$ 上升，两者共用 $\tau=RC$（RL 为 $L/R$）。$\square$

零状态阶跃响应在 $t=\tau$ 时达终值的 $63.2\%$，$3\tau$ 时达 $95.0\%$。

## 4. 三要素法：直流激励下的全响应

**动机.** 一阶电路受恒定激励时，任何响应量都由初值、稳态值、时间常数三个数决定；三要素法把解微分方程换成求三张电路图。

!!! abstract "定义 4.1（初始值与稳态值）"
    对 $t\ge0$ 的响应量 $y$，$y(0^{+})$ 称**初始值**，由第 2 节的 $0^{+}$ 等效电路确定；$y(\infty)$ 称**稳态值**，在恒定激励下由 $t\to\infty$ 的直流稳态电路（$C$ 开路、$L$ 短路）确定。

!!! abstract "定理 4.1（三要素公式）"
    设一阶电路在 $t\ge0$ 内拓扑不变、受恒定激励且 $\tau>0$，则任何响应量满足

    $$y(t)=y(\infty)+\left[y(0^{+})-y(\infty)\right]\mathrm{e}^{-t/\tau},\qquad t\ge0,$$

    其中 $\tau$ 由换路后的 $R_{\mathrm{eq}}$ 与储能元件给出，与 $y$ 无关。

??? note "证明"
    **要证**：任意响应量取三要素形式，且三个量对同一网络的所有 $y$ 共用。

    **已知**：(1) 网络只有一个独立储能元件，状态量 $x$ 满足 $\dot x=-x/\tau+b/\tau$，$b$ 为常数；(2) 任意响应量满足 $y=\lambda x+\mu u$，$\lambda,\mu$ 为常数；(3) $u$ 在 $t\ge0$ 内为常数。

    **第一步（化成齐次方程）**：令 $\dot x=0$ 得 $x(\infty)=b$，故 $\dot x=-\left[x-x(\infty)\right]/\tau$；令 $z=x-x(\infty)$，则 $\dot z=-z/\tau$，$z(0^{+})=x(0^{+})-x(\infty)$。

    **第二步（解齐次方程）**：由定理 3.1 的推导，$z(t)=z(0^{+})\mathrm{e}^{-t/\tau}$，即 $x(t)=x(\infty)+\left[x(0^{+})-x(\infty)\right]\mathrm{e}^{-t/\tau}$。

    **第三步（推广到任意 $y$）**：$y(\infty)=\lambda x(\infty)+\mu u$、$y(0^{+})=\lambda x(0^{+})+\mu u$，相减得 $y(0^{+})-y(\infty)=\lambda\left[x(0^{+})-x(\infty)\right]$，故 $y-y(\infty)=\lambda z$。

    **结论**：一阶电路中所有响应量共用 $\tau$，形状由初值、稳态值、时间常数决定。$\square$

用法：$0^{-}$ 电路（或给定初值）求状态量并搬到 $0^{+}$，$0^{+}$ 电路与 $\infty$ 电路求 $y(0^{+})$、$y(\infty)$，由换路后的 $R_{\mathrm{eq}}$ 求 $\tau$。适用边界：拓扑与激励在 $t\ge0$ 内不变；正弦、冲激或多次开关须分段；二阶及以上电路不能直接套用。

## 5. 二阶 RLC 电路：特征根与三种阻尼

**动机.** 两个独立储能元件给出两个自由度，状态方程是二阶的；判别式的符号把特征根分成两个实根、重根或一对共轭复根，后者就是电路中振荡的来源。

!!! abstract "定义 5.1（串联 RLC 的特征方程与阻尼参数）"
    设 $R,L,C$ 与电压源 $u_S$ 串联，取回路电流 $i=i_C=i_L$ 从 $u_S$ 正端流出，$R,L,C$ 的电压与 $i$ 关联（$v_C$ 上正下负），以 $v_C$ 为响应，则

    $$\ddot v_C+2\alpha\dot v_C+\omega_0^{2}v_C=\omega_0^{2}u_S,\qquad \alpha=\frac{R}{2L},\quad \omega_0=\frac{1}{\sqrt{LC}},\quad \zeta=\frac{\alpha}{\omega_0}=\frac{R}{2}\sqrt{\frac{C}{L}}.$$

    其中 $\alpha$ 称**阻尼系数**（damping coefficient），$\omega_0$ 称无阻尼自然频率（undamped natural frequency），$\zeta$ 称**阻尼比**（damping ratio）；右端取零得特征方程，记判别式 $\Delta=\alpha^{2}-\omega_0^{2}=\omega_0^{2}(\zeta^{2}-1)$，则特征根为 $s_{1,2}=-\alpha\pm\sqrt{\Delta}$。

??? note "推导"
    **目标**：上述方程与三条参数表达式。

    **已知**：(1) 定义 1.1 的元件关系；(2) 串联回路 KVL：$v_L+v_R+v_C=u_S$；(3) $i_C=C\dot v_C$。

    **第一步（换成 $v_C$）**：$v_R=Ri=RC\dot v_C$，$v_L=L\dot i=LC\ddot v_C$。

    **第二步（代入 KVL）**：$LC\ddot v_C+RC\dot v_C+v_C=u_S$，除以 $LC$ 得 $\ddot v_C+\frac{R}{L}\dot v_C+\frac{1}{LC}v_C=\frac{u_S}{LC}$，读出 $2\alpha=R/L$、$\omega_0^2=1/(LC)$。

    **第三步（特征根）**：右端取零，试解 $v_C=\mathrm{e}^{st}$ 得 $s^2+2\alpha s+\omega_0^2=0$，故 $s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$。

    **结论**：$\alpha=R/(2L)$、$\omega_0=1/\sqrt{LC}$、$s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$。$\square$

!!! abstract "定理 5.1（三种阻尼形态）"
    设串联 RLC 零输入，初始状态为 $v_C(0^{+})$、$i_L(0^{+})$（参考方向同定义 5.1），$\Delta=\alpha^{2}-\omega_0^{2}$。按 $\Delta$ 的符号，零输入响应分三类：

    - 过阻尼（$\Delta>0$，即 $\zeta>1$，$R>2\sqrt{L/C}$）：$s_1\ne s_2$ 为互异负实根，$v_C=A_1\mathrm{e}^{s_1t}+A_2\mathrm{e}^{s_2t}$，不振荡；
    - 临界阻尼（$\Delta=0$，即 $\zeta=1$，$R=2\sqrt{L/C}$）：$s_{1,2}=-\alpha$ 为二重根，$v_C=(A_1+A_2t)\mathrm{e}^{-\alpha t}$；
    - 欠阻尼（$\Delta<0$，即 $0<\zeta<1$）：$s_{1,2}=-\alpha\pm\mathrm{j}\omega_d$，$\omega_d=\sqrt{\omega_0^{2}-\alpha^{2}}=\omega_0\sqrt{1-\zeta^{2}}$，$v_C=\mathrm{e}^{-\alpha t}(A_1\cos\omega_dt+A_2\sin\omega_dt)$，衰减振荡。

    三种情形的 $A_1,A_2$ 由 $v_C(0^{+})$、$i_L(0^{+})$ 定出；$R=0$ 时 $\zeta=0$、$s_{1,2}=\pm\mathrm{j}\omega_0$，为无阻尼等幅振荡。

??? note "证明"
    **要证**：特征根的类型与零输入解的形式一一对应。

    **已知**：(1) 特征根 $s_{1,2}=-\alpha\pm\sqrt{\Delta}$，$\Delta=\alpha^{2}-\omega_0^{2}$（定义 5.1）；(2) 二阶常系数齐次方程的通解由特征根决定；(3) 两个初值决定两个积分常数。

    **第一步（$\Delta>0$）**：$\alpha>\omega_0$，两根为互异负实根，通解 $A_1\mathrm{e}^{s_1t}+A_2\mathrm{e}^{s_2t}$，无振荡。

    **第二步（$\Delta=0$）**：$\alpha=\omega_0$，二重根 $s_{1,2}=-\alpha$，通解 $(A_1+A_2t)\mathrm{e}^{-\alpha t}$。

    **第三步（$\Delta<0$）**：$0<\alpha<\omega_0$，共轭复根 $-\alpha\pm\mathrm{j}\omega_d$，通解 $\mathrm{e}^{-\alpha t}(A_1\cos\omega_dt+A_2\sin\omega_dt)$，衰减振荡。

    **结论**：判别式符号决定根的类型，根的类型决定波形。$\square$

分界点 $R=2\sqrt{L/C}$ 只由 $L,C$ 决定；欠阻尼区增大 $R$ 使 $\omega_d$ 降低、$\alpha$ 增大，过临界后不再振荡。

## 6. 阶跃响应、冲激响应与状态方程

**动机.** 换路常被理想化为 $t=0$ 加阶跃，极短极强的扰动被理想化为冲激，两者只差一次求导；写成状态方程后，这些关系就是线性系统的基本事实。

!!! abstract "定义 6.1（阶跃响应与冲激响应）"
    零状态下，单位阶跃 $\varepsilon(t)$ 与单位冲激 $\delta(t)$（面积 $1$）的响应分别记 $s(t)$（阶跃响应，step response）与 $h(t)$（冲激响应，impulse response）。

!!! abstract "定理 6.1（冲激响应是阶跃响应的导数）"
    线性时不变电路在零状态下，单位冲激响应与单位阶跃响应满足 $h(t)=\mathrm{d}s(t)/\mathrm{d}t$（按分布导数理解）；对 $R$ 串联、$C$ 对地的 RC 低通（以 $v_C$ 为响应），$s(t)=\left(1-\mathrm{e}^{-t/\tau}\right)\varepsilon(t)$，故 $h(t)=\frac{1}{\tau}\mathrm{e}^{-t/\tau}\varepsilon(t)$。

??? note "推导"
    **目标**：$h=\dot s$，并由此得 RC 低通的冲激响应。

    **已知**：(1) 电路线性时不变；(2) $\varepsilon(t)=\int_{-\infty}^{t}\delta(\tau)\,\mathrm{d}\tau$；(3) 由定理 4.1，RC 低通 $s(t)=1-\mathrm{e}^{-t/\tau}$（$t\ge0$）。

    **第一步（叠加）**：由 $\varepsilon$ 是移位冲激的叠加与线性时不变性，$s(t)=\int_{0}^{t}h(\tau)\,\mathrm{d}\tau$。

    **第二步（求导）**：$\mathrm{d}s/\mathrm{d}t=h(t)$（若 $s(0^{+})\ne0$，$h$ 另含一项冲激；RC 低通无此情形）。

    **第三步（代入）**：$s(t)=1-\mathrm{e}^{-t/\tau}$ 求导得 $h(t)=\frac1\tau\mathrm{e}^{-t/\tau}$；$h(0^{+})=1/\tau$。

    **结论**：$h=\dot s$，RC 低通 $h(t)=\frac1\tau\mathrm{e}^{-t/\tau}\varepsilon(t)$。$\square$

取 $\boldsymbol{x}=[v_C\ i_L]^{\mathsf T}$，对串联 RLC（$i_L$ 与 $v_C$ 关联），状态方程与各矩阵为

$$\dot{\boldsymbol{x}}=\boldsymbol{A}\boldsymbol{x}+\boldsymbol{B}u_S,\qquad \boldsymbol{A}=\begin{bmatrix}0 & 1/C\\ -1/L & -R/L\end{bmatrix},\quad \boldsymbol{B}=\begin{bmatrix}0\\ 1/L\end{bmatrix}.$$

其中 $\boldsymbol{A}$ 为状态矩阵、$\boldsymbol{B}$ 为输入矩阵、$\boldsymbol{u}$ 为输入向量；含 $n$ 个独立储能元件的线性时不变电路都可写成 $\dot{\boldsymbol{x}}=\boldsymbol{A}\boldsymbol{x}+\boldsymbol{B}\boldsymbol{u}$，即 $n$ 维一阶方程组，其解为

$$\boldsymbol{x}(t)=\mathrm{e}^{\boldsymbol{A}t}\boldsymbol{x}(0^{+})+\int_{0}^{t}\mathrm{e}^{\boldsymbol{A}(t-\tau)}\boldsymbol{B}\boldsymbol{u}(\tau)\,\mathrm{d}\tau,$$

第一项为零输入响应，第二项为零状态响应；$\mathrm{e}^{\boldsymbol{A}t}=\sum_{k\ge0}(\boldsymbol{A}t)^k/k!$ 为矩阵指数。对上面的 $\boldsymbol{A}$（$\boldsymbol{I}$ 为二阶单位矩阵），$\det(s\boldsymbol{I}-\boldsymbol{A})=s^{2}+\frac{R}{L}s+\frac{1}{LC}$，与定义 5.1 的特征方程一致。

## 例题

!!! example "例 7.1（三要素法：含开关的 RC 电路）"
    $U_S=12\ \mathrm{V}$ 源正端经 $R_1=3\ \mathrm{k\Omega}$ 接节点 A，源负端接地，A 与地之间并接 $C=2\ \mu\mathrm{F}$ 与串有开关 S 的 $R_2=6\ \mathrm{k\Omega}$ 支路，$R_2$ 支路在 $t<0$ 断开、$t=0$ 闭合；换路前电路已达直流稳态。取 $v_C$ 为 A 对地电压、$i_C$ 流入电容正端、$i_{R1}$ 由电源流向 A。求 $v_C(t)$、$i_C(t)$ 与 $i_{R1}(t)$。

??? note "解答"
    **解**：

    **第一步（$0^{-}$ 与 $0^{+}$）**：$0^{-}$ 时 $R_2$ 支路断开、$C$ 开路，全部电流为零，故 $v_C(0^{-})=U_S=12\ \mathrm{V}$；由定理 2.1，$v_C(0^{+})=12\ \mathrm{V}$。

    **第二步（稳态与 $\tau$）**：$t\to\infty$ 时 $C$ 开路，$R_1,R_2$ 分压得 $v_C(\infty)=12\times\frac{6}{3+6}=8\ \mathrm{V}$；从 $C$ 两端看入的 $R_{\mathrm{eq}}=R_1\parallel R_2=2\ \mathrm{k\Omega}$，$\tau=R_{\mathrm{eq}}C=4\ \mathrm{ms}$。

    **第三步（响应）**：$v_C(t)=8+4\mathrm{e}^{-250t}\ \mathrm{V}$（$t\ge0$）；$i_C(t)=C\dot v_C=-2\mathrm{e}^{-250t}\ \mathrm{mA}$；$i_{R1}(0^{+})=0$、$i_{R1}(\infty)=\frac{4}{3}\ \mathrm{mA}\approx1.33\ \mathrm{mA}$，故 $i_{R1}(t)=\frac43\left(1-\mathrm{e}^{-250t}\right)\ \mathrm{mA}$。

    **校验**：$t=0^{+}$ 时 $R_2$ 上电压为 $12\ \mathrm{V}$，给出 $2\ \mathrm{mA}$ 的放电电流；$R_1$ 两端电压为零、不供电流，故全由电容放电，与 $i_C(0^{+})=-2\ \mathrm{mA}$ 一致；$t\to\infty$ 时 $v_C\to8\ \mathrm{V}$、$i_C\to0$。$\square$

!!! example "例 7.2（RLC 欠阻尼：振荡参数）"
    由 $R=2\ \Omega$、$L=1\ \mathrm{mH}$、$C=1\ \mu\mathrm{F}$ 串联成闭合回路，取回路电流 $i_L$ 流入电容正端、$v_C$ 上正下负（$i_L$ 与 $v_C$ 关联）。零输入，$v_C(0^{+})=10\ \mathrm{V}$、$i_L(0^{+})=0$。求特征根、阻尼比、振荡周期与频率、每周期幅值衰减，以及临界阻尼所需的 $R$。

??? note "解答"
    **解**：

    **第一步（参数）**：$\omega_0=1/\sqrt{LC}\approx3.16\times10^{4}\ \mathrm{rad/s}$，$\alpha=R/(2L)=1000\ \mathrm{s^{-1}}$，$\zeta=\alpha/\omega_0\approx0.0316<1$，属欠阻尼。

    **第二步（特征根与周期）**：$\omega_d=\sqrt{\omega_0^{2}-\alpha^{2}}\approx3.16\times10^{4}\ \mathrm{rad/s}$，$s_{1,2}\approx(-1.00\times10^{3}\pm\mathrm{j}\,3.16\times10^{4})\ \mathrm{s^{-1}}$；$T=2\pi/\omega_d\approx1.99\times10^{-4}\ \mathrm{s}$，$f=1/T\approx5.03\ \mathrm{kHz}$。每周期幅值乘 $\mathrm{e}^{-\alpha T}\approx0.82$。

    **第三步（临界阻尼与波形）**：$R=2\sqrt{L/C}\approx63.2\ \Omega$ 为临界阻尼，$R>63.2\ \Omega$ 为过阻尼，$0<R<63.2\ \Omega$ 为欠阻尼。由 $i_C(0^{+})=i_L(0^{+})=0$ 得 $\dot v_C(0^{+})=0$，于是 $A_1=v_C(0^{+})=10\ \mathrm{V}$、$A_2=\alpha A_1/\omega_d\approx0.316\ \mathrm{V}$，$v_C(t)=\mathrm{e}^{-1000t}\left(10\cos\omega_dt+0.316\sin\omega_dt\right)\ \mathrm{V}$（$t\ge0$）。校验：$\omega_d\approx\omega_0$ 与 $\zeta\ll1$ 一致，且 $v_C(0^{+})=10\ \mathrm{V}$。$\square$

## 习题

1. $L=0.2\ \mathrm{H}$ 与 $R=10\ \Omega$ 串联，取 $i_L$ 从电压源正端流出、经 $R,L$ 回流，$v_L$ 与 $i_L$ 关联，$t=0$ 接入 $U_S=10\ \mathrm{V}$，$i_L(0^{-})=0$。求 $\tau$、$i_L(t)$、$i_L$ 达到 $0.5\ \mathrm{A}$ 的时刻与稳态储能。
2. 零状态的一阶 RC 低通（$R$ 串联、$C$ 对地，以 $v_C$ 为响应，取 $v_C$、$i_C$ 关联）受单位冲激电压激励。用定理 6.1 求 $h(t)$，并说明 $h(0^{+})$ 为什么等于 $1/(RC)$。

??? note "习题答案"
    **1.** 由换路定则 $i_L(0^{+})=0$。$\tau=L/R=0.02\ \mathrm{s}$，$i_L(t)=1\left(1-\mathrm{e}^{-50t}\right)\ \mathrm{A}$；由 $0.5=1-\mathrm{e}^{-50t}$ 得 $t=\frac{\ln2}{50}\approx13.9\ \mathrm{ms}$；稳态 $i_L(\infty)=1\ \mathrm{A}$，储能 $w_L=\frac12Li_L^2=0.1\ \mathrm{J}$。

    **2.** 由定理 6.1，$h(t)=\dot s(t)=\frac{1}{\tau}\mathrm{e}^{-t/\tau}\varepsilon(t)$，$\tau=RC$，故 $h(0^{+})=1/(RC)$。物理上，冲激把面积 $1$ 分给 $R$ 与 $C$：沿串联回路积分得 $\int u_S\,\mathrm{d}t=R\int i\,\mathrm{d}t+\int v_C\,\mathrm{d}t$，$v_C$ 有界故末项为零；又 $\int i\,\mathrm{d}t=Cv_C(0^{+})$，故 $RCv_C(0^{+})=1$，于是 $h(0^{+})=v_C(0^{+})=1/(RC)$。

## 相关页面

- [频率响应与谐振](frequency-resonance.md)：二阶响应的幅频与通频带，与本页阻尼比互为表里。
- [线性方程组](../../math/ode/ode-systems.md)：状态方程、矩阵指数与相平面的数学工具。
- [静电场：库仑定律、高斯定理与电势](../../physics/electromagnetism/electrostatics.md)：电容的电荷—电压关系的场论来源。
- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](../../physics/electromagnetism/magnetostatics.md)：电感与电磁感应的场论来源。
- [电路分析](index.md)：本课程的目录与阅读顺序。
