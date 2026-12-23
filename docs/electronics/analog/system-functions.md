# 系统函数与频率响应

线性电子线路的分析主线是：先在复频域用系统函数 $H(s)$ 描述网络，再由零极点读出频率响应与阶跃响应。本页从系统函数与零极点出发，说明正弦稳态为什么等于 $H(s)$ 在虚轴上的取值，给出伯德图的渐近线规则，并把上升时间、斜降、上冲等时域指标与频域截止频率联系起来。

!!! tip "前置与后续"
    前置：[动态电路的 s 域分析](../circuits/s-domain.md) 的拉普拉斯变换与网络函数、[基本放大电路](amplifier-basics.md) 的增益与输入输出电阻、[频率响应与多级放大](frequency-response.md) 的伯德图与一阶极点。
    后续：[反馈放大电路](feedback.md) 用相频特性判断稳定性，[小信号调谐放大器](tuned-amplifier.md) 与 [有源滤波电路](active-filters.md) 从零极点设计选频与滤波特性。

## 1. 系统函数与零极点

由电阻、电容、电感与线性受控源组成的任一网络，在零初始状态下，其输出象函数与输入象函数之比是一个与激励无关的 $s$ 有理函数。网络的结构与元件参数全部编码在分子、分母多项式的系数里，因此只要写出这一个函数，就同时掌握了网络的频率特性、时域响应形状与稳定性。

!!! abstract "定义 1.1（系统函数）"
    零状态条件下，线性系统的输出象函数 $Y(s)$ 与输入象函数 $F(s)$ 之比

    $$H(s)=\frac{Y(s)}{F(s)}=\frac{a_m s^m+a_{m-1}s^{m-1}+\cdots+a_0}{b_n s^n+b_{n-1}s^{n-1}+\cdots+b_0}$$

    称为**系统函数**（system function），又称传递函数。按输入、输出量取电压或电流，它分为电压传递函数、电流传递函数、互阻传递函数与互导传递函数。物理可实现系统满足 $m\le n$，分母次数 $n$ 等于网络独立储能元件的数目。

!!! abstract "定义 1.2（极点、零点与稳定条件）"
    把分子、分母分解因式得

    $$H(s)=K\frac{\prod_{i=1}^{m}(s-z_i)}{\prod_{j=1}^{n}(s-p_j)}.$$

    分母的根 $p_j$ 称为**极点**（pole），分子的根 $z_i$ 称为**零点**（zero）。实系数保证极点、零点或为实数，或成共轭对出现。稳定系统的全部极点都位于 $s$ 平面左半开平面，即 $\operatorname{Re}p_j<0$；虚轴上的单极点对应等幅振荡或常数，右半平面极点对应随时间指数增长的分量。

极点位置与冲激响应的对应关系如下（设 $a,b>0$，$\varphi_0$ 为初相）：

| 极点位置 | 冲激响应中的对应项 | 稳定性 |
| :--- | :--- | :--- |
| 负实轴 | $e^{-at}$ | 衰减 |
| 左半平面共轭对 | $e^{-at}\cos(bt+\varphi_0)$ | 阻尼振荡 |
| 虚轴单极点 | 常数或等幅正弦 | 临界稳定 |
| 右半平面 | $e^{at}$ 或发散振荡 | 不稳定 |

因此只需看极点位于左半平面、虚轴还是右半平面，就能判断响应是衰减、临界还是发散。

## 2. 正弦稳态与伯德图渐近线

正弦激励的象函数在虚轴上有一对共轭极点，正好与网络自身的极点分开。稳定网络的暂态分量随时间衰减，留下的稳态分量只由这对虚轴极点决定，于是频率响应就是 $H(s)$ 限制在 $s=j\omega$ 上的取值。

!!! abstract "定理 2.1（正弦稳态响应）"
    设稳定系统的系统函数为 $H(s)=U_o(s)/U_i(s)$，输入 $u_i(t)=\sin\omega_0 t$。则 $t\to\infty$ 时的稳态输出为

    $$u_{o,ss}(t)=|H(j\omega_0)|\sin\bigl[\omega_0 t+\varphi(\omega_0)\bigr],\qquad \varphi(\omega_0)=\arg H(j\omega_0).$$

    即输出仍为同频率正弦，幅度乘以 $|H(j\omega_0)|$，相位移动 $\varphi(\omega_0)$。

??? note "证明"
    **要证**：输入 $\sin\omega_0 t$ 时稳态输出为 $|H(j\omega_0)|\sin[\omega_0 t+\varphi(\omega_0)]$。

    **已知**：(1) $H(s)$ 的极点全在左半平面；(2) $U_i(s)=\omega_0/(s^2+\omega_0^2)$；(3) $U_o(s)=H(s)U_i(s)$。

    **第一步**（部分分式）：把 $U_o(s)$ 按 $H(s)$ 的极点与 $\pm j\omega_0$ 展开，

    $$U_o(s)=\sum_{j}\frac{K_j}{s-p_j}+\frac{K_0}{s+j\omega_0}+\frac{K_0^*}{s-j\omega_0}.$$

    **第二步**（留数）：$K_0=[U_o(s)(s+j\omega_0)]_{s=-j\omega_0}=H(-j\omega_0)/(-2j)$，同理 $K_0^*=H(j\omega_0)/(2j)$；暂态分量因 $\operatorname{Re}p_j<0$ 在 $t\to\infty$ 时趋于零。

    **第三步**（反变换）：记 $H(j\omega_0)=|H|e^{j\varphi}$，则

    $$u_{o,ss}(t)=K_0e^{-j\omega_0 t}+K_0^*e^{j\omega_0 t}=|H|\sin(\omega_0 t+\varphi).$$

    **结论**：稳定系统的正弦稳态响应由 $H(j\omega_0)$ 完全确定，其模为幅度放大倍数，幅角为相移。 $\square$

由此得到两条实用规则：幅频特性是 $|H(j\omega)|$ 随 $\omega$ 的变化，相频特性是 $\varphi(\omega)=\arg H(j\omega)$ 随 $\omega$ 的变化；工程上把幅度取分贝 $20\lg|H(j\omega)|$、频率轴取对数，相乘的因子就变成可以逐段相加的折线。

!!! abstract "定理 2.2（实极点与实零点的伯德渐近线）"
    对负实极点 $p=-\omega_H$（转折频率 $f_H=\omega_H/(2\pi)$），因子 $1/(1+j\omega/\omega_H)$ 的幅频渐近线在 $\omega<\omega_H$ 时为 $0\ \mathrm{dB}$，在 $\omega>\omega_H$ 时为斜率 $-20\ \mathrm{dB/dec}$ 的直线，在 $\omega=\omega_H$（即 $f=f_H$）处实际值比渐近线低 $3\ \mathrm{dB}$；相频为 $-\arctan(\omega/\omega_H)$，在 $0.1\omega_H$ 到 $10\omega_H$ 之间近似为斜率 $-45^\circ/\mathrm{dec}$ 的直线。

    负实零点 $z=-\omega_z$ 的幅频斜率为 $+20\ \mathrm{dB/dec}$、相位为 $+\arctan(\omega/\omega_z)$；右半平面零点 $z=+\omega_z$ 的幅频斜率同为 $+20\ \mathrm{dB/dec}$，但相位为 $-\arctan(\omega/\omega_z)$，即相位由 $0^\circ$ 降至 $-90^\circ$。

??? note "证明"
    **要证**：负实极点因子 $1/(1+j\omega/\omega_H)$ 的幅频与相位渐近线如上，实零点的贡献由因子符号得到。

    **已知**：(1) 极点 $p=-\omega_H$ 对应因子 $1/(1+j\omega/\omega_H)$；(2) 幅值取 $20\lg$，频率轴取 $\lg\omega$。

    **第一步**（模值）：$20\lg|1+j\omega/\omega_H|^{-1}=-20\lg\sqrt{1+(\omega/\omega_H)^2}$。当 $\omega\ll\omega_H$ 时根号内近似为 $1$，得 $0\ \mathrm{dB}$；当 $\omega\gg\omega_H$ 时近似为 $\omega/\omega_H$，得 $-20\lg(\omega/\omega_H)$，即每十倍频下降 $20\ \mathrm{dB}$。

    **第二步**（转折处）：代入 $\omega=\omega_H$ 得 $-20\lg\sqrt{2}\approx-3\ \mathrm{dB}$，而渐近线为 $0\ \mathrm{dB}$，故误差为 $-3\ \mathrm{dB}$；这里正是两条渐近线的交点。

    **第三步**（相位）：因子 $1+j\omega/\omega_H$ 的幅角为 $\arctan(\omega/\omega_H)$，取负号后为 $-\arctan(\omega/\omega_H)$；$\omega=0.1\omega_H$ 时约 $-6^\circ$，$\omega=\omega_H$ 时为 $-45^\circ$，$\omega=10\omega_H$ 时约 $-84^\circ$，故在十倍频区间内用 $-45^\circ/\mathrm{dec}$ 的直线近似。

    **第四步**（零点）：$z=-\omega_z$ 的因子为 $1+j\omega/\omega_z$，模为 $\sqrt{1+(\omega/\omega_z)^2}$，高频段幅频斜率为 $+20\ \mathrm{dB/dec}$，相位为 $+\arctan(\omega/\omega_z)$；$z=+\omega_z$ 的因子为 $1-j\omega/\omega_z$，模相同而幅角反号，故幅频斜率仍为 $+20\ \mathrm{dB/dec}$，相位为 $-\arctan(\omega/\omega_z)$。

    **结论**：一阶因子的伯德图只需转折频率、斜率与转折处误差描述；右半平面零点的幅频与左半平面零点相同，相位却更滞后。 $\square$

## 3. 复极点对与谐振峰

二阶系统的极点常为共轭对，它们在转折频率附近一起贡献斜率与相位，并在阻尼较小时形成谐振峰。记极点实部与虚部为 $-\xi\omega_n$ 与 $\pm\omega_n\sqrt{1-\xi^2}$，其中 $\xi$ 为阻尼比、$\omega_n$ 为固有角频率。

!!! abstract "定理 3.1（复共轭极点对的渐近线与谐振峰）"
    设 $H(s)$ 的共轭极点对为 $p,p^*=-\xi\omega_n\pm j\omega_n\sqrt{1-\xi^2}$（$0<\xi<1$），记 $u=\omega/\omega_n$。则二阶低通因子 $1/[(1-s/p)(1-s/p^*)]$ 的幅频为

    $$\left|\frac{1}{(1-j\omega/p)(1-j\omega/p^*)}\right|=\frac{1}{\sqrt{(1-u^2)^2+(2\xi u)^2}}.$$

    渐近线在 $u<1$ 为 $0\ \mathrm{dB}$，在 $u>1$ 为 $-40\ \mathrm{dB/dec}$；$u=1$ 处实际值为 $1/(2\xi)$，与 $0\ \mathrm{dB}$ 渐近线相差 $-20\lg(2\xi)\ \mathrm{dB}$。当 $\xi<1/\sqrt{2}$ 时幅频在 $u=\sqrt{1-2\xi^2}$ 处出现峰值 $1/(2\xi\sqrt{1-\xi^2})$，且峰值随 $\xi$ 减小而增大；相频从 $0^\circ$ 经 $u=1$ 的 $-90^\circ$ 到 $-180^\circ$，过渡段近似斜率 $-90^\circ/\mathrm{dec}$。

??? note "证明"
    **要证**：共轭极点对的幅频表达式、渐近线、转折处误差与峰值位置如上。

    **已知**：(1) $p,p^*=-\xi\omega_n\pm j\omega_n\sqrt{1-\xi^2}$，$0<\xi<1$；(2) $(1-s/p)(1-s/p^*)=1+2\xi s/\omega_n+s^2/\omega_n^2$。

    **第一步**（代入 $s=j\omega$）：分母为 $1-u^2+j2\xi u$，模的平方为 $(1-u^2)^2+(2\xi u)^2$，取倒数开方即得幅频式。

    **第二步**（渐近线）：$u\ll1$ 时分母模趋于 $1$，为 $0\ \mathrm{dB}$；$u\gg1$ 时 $(1-u^2)^2\approx u^4$，幅值约为 $1/u^2$，即 $-40\lg u$，每十倍频下降 $40\ \mathrm{dB}$。

    **第三步**（转折与峰值）：$u=1$ 时分母模为 $2\xi$，故实际值 $1/(2\xi)$，与 $0\ \mathrm{dB}$ 渐近线相差 $-20\lg(2\xi)\ \mathrm{dB}$。令 $x=u^2$，分母平方为 $x^2+(4\xi^2-2)x+1$，其最小值点在 $x=1-2\xi^2$（需 $\xi<1/\sqrt{2}$），最小值为 $4\xi^2(1-\xi^2)$，故峰值为 $1/(2\xi\sqrt{1-\xi^2})$。

    **结论**：实极点每十倍频只改变 $20\ \mathrm{dB}$，共轭对一次改变 $40\ \mathrm{dB}$；$\xi$ 既决定转折处的误差，也决定幅频有无峰值，因此可由曲线形状反推极点位置。 $\square$

对欠阻尼二阶低通，在 $\xi<1/\sqrt{2}$ 的范围内，品质因数 $Q=1/(2\xi)$ 越大，谐振峰越高、过渡带越陡；在 $\xi\ll1$ 时峰值约为 $Q$。这既是选频回路高选择性的来源，也是阻尼不足在频域上的直接表现。

## 4. 阶跃响应、上升时间、斜降与欠阻尼上冲

阶跃信号在 $t=0$ 处突跳，最直接地暴露系统的高频与低频特性：高频受限使上升需要时间，低频受限使顶部无法长期保持，欠阻尼时还会出现上冲与振荡。把 $H(s)$ 乘以 $1/s$ 再作反变换，即可同时读出这些指标。

!!! abstract "定理 4.1（一阶低通与高通的阶跃响应）"
    (i) 一阶低通 $H(s)=H_0/(1+s/\omega_H)$（$H_0$ 为通带增益，$\omega_H=2\pi f_H$，$u(t)$ 为单位阶跃函数）的单位阶跃响应为

    $$y(t)=H_0(1-e^{-\omega_H t})u(t),$$

    上升时间 $t_R=t_{90}-t_{10}=2.2/\omega_H=0.35/f_H$，延迟时间 $t_d=t_{50}=0.69/\omega_H$；其中 $t_{10}$、$t_{50}$、$t_{90}$ 分别为 $y/H_0=0.1$、$0.5$、$0.9$ 的时刻。

    (ii) 一阶高通 $H(s)=H_0s/(s+\omega_L)$ 的单位阶跃响应为

    $$y(t)=H_0e^{-\omega_L t}u(t),$$

    在 $t_1$ 时刻的**斜降**（顶部相对平顶的下降比例）为 $\delta(t_1)=1-e^{-\omega_L t_1}\approx\omega_L t_1$（$\omega_L t_1\ll1$）。

??? note "推导"
    **目标**：由 $H(s)$ 与单位阶跃象函数 $1/s$ 导出 (i)(ii) 的阶跃响应与相应指标。

    **已知**：(1) 定理 4.1 给出的两个 $H(s)$；(2) 单位阶跃的象函数为 $1/s$；(3) 上升时间取 $y$ 从 $0.1H_0$ 升到 $0.9H_0$ 的时间，斜降定义为 $\delta=(H_0-y)/H_0$。

    **第一步**（低通反变换）：$Y(s)=\dfrac{H_0}{s(1+s/\omega_H)}=H_0\left(\dfrac{1}{s}-\dfrac{1}{s+\omega_H}\right)$，故 $y(t)=H_0(1-e^{-\omega_H t})u(t)$。

    **第二步**（关键时刻）：令 $y/H_0=0.1,0.5,0.9$，得 $t_{10}\approx0.105/\omega_H$、$t_{50}\approx0.693/\omega_H$、$t_{90}\approx2.303/\omega_H$，于是 $t_R\approx2.198/\omega_H$、$t_d\approx0.69/\omega_H$。

    **第三步**（高通反变换与斜降）：$Y(s)=H_0/(s+\omega_L)$，故 $y(t)=H_0e^{-\omega_L t}u(t)$，在 $t=0^+$ 直接跳到 $H_0$；$\delta(t_1)=1-e^{-\omega_L t_1}$，当 $\omega_L t_1\ll1$ 时用 $e^{-x}\approx1-x$ 得 $\delta(t_1)\approx\omega_L t_1$。

    **结论**：$\omega_H$ 越大上升越快、$\omega_L$ 越小顶部下降越慢；一阶系统的时域指标与截止频率成反比。 $\square$

!!! abstract "定理 4.2（欠阻尼二阶低通的上冲）"
    对 $H(s)=\omega_n^2/(s^2+2\xi\omega_n s+\omega_n^2)$（$0<\xi<1$），单位阶跃响应为

    $$y(t)=1-\frac{e^{-\xi\omega_n t}}{\sqrt{1-\xi^2}}\sin(\omega_d t+\beta),\qquad \omega_d=\omega_n\sqrt{1-\xi^2},\quad \beta=\arccos\xi.$$

    第一次达到峰值的时间 $t_p=\pi/\omega_d$，相对上冲（峰值相对稳态值的超出量）为

    $$M_p=e^{-\pi\xi/\sqrt{1-\xi^2}}.$$

    品质因数 $Q$ 越大，上冲越大、$t_p$ 越短。

??? note "证明"
    **要证**：阶跃响应表达式、峰值时刻 $t_p=\pi/\omega_d$ 与上冲 $M_p$ 如上。

    **已知**：(1) $H(s)=\omega_n^2/(s^2+2\xi\omega_n s+\omega_n^2)$，$0<\xi<1$；(2) 输入为单位阶跃，象函数为 $1/s$；(3) 记 $\omega_d=\omega_n\sqrt{1-\xi^2}$。

    **第一步**（部分分式）：$\dfrac{H(s)}{s}=\dfrac{1}{s}-\dfrac{s+2\xi\omega_n}{s^2+2\xi\omega_ns+\omega_n^2}=\dfrac{1}{s}-\dfrac{(s+\xi\omega_n)+\xi\omega_n}{(s+\xi\omega_n)^2+\omega_d^2}$。

    **第二步**（反变换）：得 $y(t)=1-e^{-\xi\omega_n t}\left[\cos\omega_dt+\dfrac{\xi}{\sqrt{1-\xi^2}}\sin\omega_dt\right]$，令 $\beta=\arccos\xi$ 合并同名项即得题式。

    **第三步**（求峰值）：求导得 $y'(t)=\dfrac{\omega_n^2}{\omega_d}e^{-\xi\omega_n t}\sin\omega_dt$，首个极值点为 $\omega_dt=\pi$，即 $t_p=\pi/\omega_d$；代入得 $y(t_p)=1+e^{-\pi\xi/\sqrt{1-\xi^2}}$，故上冲为指数项。

    **结论**：$\xi$ 越小，极点越靠近虚轴，频率响应峰值越高，阶跃上冲也越大；$\xi\to0$ 时 $M_p\to1$，$\xi\to1$ 时 $M_p\to0$，与极限情形一致。这组公式使频域指标与时域波形可以互相换算。 $\square$

把 $Q=1/(2\xi)$ 代入可知，品质因数大的谐振回路既给出尖锐的选频特性，也给出明显的阶跃上冲。这是二阶系统无法回避的时间—带宽制约：想让响应快，就要容忍振荡；想让它平稳无峰，就要接受较慢的上升。

## 例题

!!! example "例 5.1（高通/低通判别、通带增益与相位）"
    已知 $H(s)=\dfrac{2\times10^2 s(s+2)}{(s+1)(s+20)}$。判断系统是高通还是低通，求通带增益与 $3\ \mathrm{dB}$ 下截止角频率，并估算 $\omega=20\ \mathrm{rad/s}$ 的相位。

??? note "解答"
    把 $H(s)$ 写成标准形式

    $$H(s)=20\frac{s(1+s/2)}{(1+s)(1+s/20)},$$

    可知零点 $z_1=0$ 与 $z_2=-2$、极点 $p_1=-1$ 与 $p_2=-20$。高频时 $s\to\infty$，$H(\infty)=200$，即通带增益 $H_0=200$（约 $46\ \mathrm{dB}$），这是高通型响应。

    由 $|H(j\omega_1)|=200/\sqrt{2}$ 得 $\omega_1\approx19.8\ \mathrm{rad/s}$（渐近线估计约 $20\ \mathrm{rad/s}$）。$\omega=20\ \mathrm{rad/s}$ 时按各一阶因子的相位相加：原点零点贡献 $+90^\circ$，零点 $-2$ 贡献 $+84^\circ$，极点 $-1$ 贡献 $-87^\circ$，极点 $-20$ 处于转折处贡献 $-45^\circ$，合计约 $42^\circ$，与直接计算 $\arg H(j20)$ 一致。

!!! example "例 5.2（欠阻尼二阶低通的上冲与截止频率）"
    二阶低通取 $\omega_n=1000\ \mathrm{rad/s}$、$\xi=0.25$。求上冲、峰值时间、$3\ \mathrm{dB}$ 截止角频率与幅频峰值。

??? note "解答"
    由定理 4.2，$\sqrt{1-\xi^2}=\sqrt{0.9375}=0.9682$，故

    $$M_p=e^{-\pi\times0.25/0.9682}=e^{-0.811}=0.444\ (44.4\%),\qquad t_p=\frac{\pi}{1000\times0.9682}\approx3.24\ \mathrm{ms}.$$

    由定理 3.1 的幅频式，截止角频率满足 $(1-u^2)^2+4\xi^2u^2=2$。令 $x=u^2$，得 $x^2-1.75x-1=0$，取正根 $x=2.204$，故 $u=1.484$，$\omega_H\approx1484\ \mathrm{rad/s}$。幅频峰值在 $u=\sqrt{1-2\xi^2}=\sqrt{0.875}=0.935$ 处，峰值 $1/(2\xi\sqrt{1-\xi^2})=1/(0.5\times0.9682)\approx2.07$（约 $6.3\ \mathrm{dB}$）。

## 习题

1. 一阶低通的上限截止频率 $f_H=1\ \mathrm{MHz}$。求单位阶跃响应的上升时间与延迟时间；若要求上升时间不超过 $0.1\ \mathrm{\mu s}$，带宽至少应为多少？
2. 一阶高通 $H(s)=H_0s/(s+100)$，输入单位阶跃。分别用精确式与近似式求 $t_1=5\ \mathrm{ms}$ 处的斜降，并说明近似成立的条件。
3. 某稳定系统的系统函数在左半平面有一对共轭极点 $p,p^*=(-2\pm j3)\ \mathrm{rad/s}$，在右半平面有一实零点 $z=+5\ \mathrm{rad/s}$（无其它零极点）。判断其阶跃响应是否振荡、高频段幅频渐近线的斜率，并说明该右半平面零点对相位的影响。

??? note "习题答案"
    **1.** $t_R=0.35/f_H=0.35/10^6=0.35\ \mathrm{\mu s}$，$t_d=0.69/\omega_H=0.69/(2\pi\times10^6)\approx0.11\ \mathrm{\mu s}$。若 $t_R\le0.1\ \mathrm{\mu s}$，则 $f_H\ge0.35/0.1\ \mathrm{\mu s}=3.5\ \mathrm{MHz}$。

    **2.** 精确式 $\delta=1-e^{-100\times0.005}=1-e^{-0.5}\approx0.393$；近似式 $\delta\approx\omega_L t_1=0.5$，误差约 $27\%$。近似成立的条件是 $\omega_L t_1\ll1$，本例 $\omega_L t_1=0.5$ 已不算很小，故近似偏大。

    **3.** 极点位于左半平面且为共轭对，系统稳定；$\xi=2/\sqrt{13}\approx0.555<1$，阶跃响应为衰减振荡，振荡角频率为虚部 $3\ \mathrm{rad/s}$。高频段共轭极点贡献 $-40\ \mathrm{dB/dec}$，零点贡献 $+20\ \mathrm{dB/dec}$，净斜率为 $-20\ \mathrm{dB/dec}$。右半平面零点的幅频斜率与左半平面零点相同，但相位贡献为 $-\arctan(\omega/5)$，最多滞后 $90^\circ$。

## 相关页面

- 先修：[动态电路的 s 域分析](../circuits/s-domain.md)、[基本放大电路](amplifier-basics.md) 与 [频率响应与多级放大](frequency-response.md)：拉普拉斯变换与网络函数、小信号增益、结电容与一阶极点。
- 后续：[反馈放大电路](feedback.md) 与 [频率补偿与稳定性](opamp-compensation.md)：用相频特性与相位裕度判断闭环稳定性。
- 选频与滤波：[小信号调谐放大器](tuned-amplifier.md) 与 [有源滤波电路](active-filters.md)：由零极点设计选频与滤波特性。
- 信号产生：[信号产生电路](oscillators.md)：由零极点与相位条件判断振荡。
- 本区索引：[模拟电子技术](index.md)：阅读顺序与页面清单。
