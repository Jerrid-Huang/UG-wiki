# 系统函数与频率响应

线性电子线路的分析主线是：先在复频域用系统函数 $H(s)$ 描述网络，再由零极点读出频率响应与阶跃响应。本页从系统函数与零极点出发，说明正弦稳态为什么等于 $H(s)$ 在虚轴上的取值，给出伯德图的渐近线规则，并把上升时间、斜降、上冲等时域指标与频域截止频率联系起来。

!!! tip "前置与后续"
    前置：[动态电路的 s 域分析](../circuits/s-domain.md) 的拉普拉斯变换与网络函数、[基本放大电路](amplifier-basics.md) 的增益与输入输出电阻、[频率响应与多级放大](frequency-response.md) 的波特图与一阶极点。后续：[反馈放大电路](feedback.md) 用相频特性判断稳定性，[小信号调谐放大器](tuned-amplifier.md) 与 [有源滤波电路](active-filters.md) 从零极点设计选频与滤波特性。

## 1. 系统函数与零极点

由电阻、电容、电感与线性受控源组成的任一网络，在零初始状态下，其输出象函数与输入象函数之比是一个与激励无关的 $s$ 有理函数。网络的结构与元件参数全部编码在分子、分母多项式的系数里，因此只要写出这一个函数，就同时掌握了网络的频率特性、时域响应形状与稳定性。

!!! abstract "定义 1.1（系统函数）"
    零状态条件下，线性系统的输出象函数 $Y(s)$ 与输入象函数 $F(s)$ 之比

    $$H(s)=\frac{Y(s)}{F(s)}=\frac{a_m s^m+a_{m-1}s^{m-1}+\cdots+a_0}{b_n s^n+b_{n-1}s^{n-1}+\cdots+b_0}$$

    称为**系统函数**（system function），又称传递函数。按输入、输出量取电压或电流，它分为电压传递函数、电流传递函数、互阻传递函数与互导传递函数。物理可实现系统满足 $m\le n$，分母次数 $n$ 等于网络独立储能元件的数目。

!!! abstract "定义 1.2（极点、零点与稳定条件）"
    把分子、分母分解因式得

    $$H(s)=K\frac{\prod_{i=1}^{m}(s-z_i)}{\prod_{j=1}^{n}(s-p_j)}.$$

    分母的根 $p_j$ 称为**极点**（pole），分子的根 $z_i$ 称为**零点**（zero）。实系数保证极点、零点或为实数，或成共轭对出现。稳定系统的全部极点都位于 $s$ 平面左半开平面，即 $\operatorname{Re}p_j<0$；虚轴上的单极点对应等幅正弦振荡，右半平面极点对应随时间指数增长的分量。

| 极点位置 | 冲激响应中的对应项 | 稳定性 |
| :--- | :--- | :--- |
| 负实轴 | $e^{-at}$ | 衰减 |
| 左半平面共轭对 | $e^{-at}\cos(bt+\varphi)$ | 阻尼振荡 |
| 虚轴单极点 | 常数或等幅正弦 | 临界稳定 |
| 右半平面 | $e^{at}$ 或发散振荡 | 不稳定 |

## 2. 频率响应：系统函数在虚轴上的取值

正弦激励的象函数在虚轴上有一对共轭极点，正好与网络自身的极点分开。稳定网络的自由响应随时间衰减，留下的稳态分量只由这对虚轴极点决定，于是频率响应就是 $H(s)$ 限制在 $s=j\omega$ 上的取值。

!!! abstract "定理 2.1（正弦稳态响应）"
    设稳定系统的系统函数为 $H(s)$，输入 $f(t)=\sin\omega_0 t$。则 $t\to\infty$ 时的稳态输出为

    $$y_{ss}(t)=|H(j\omega_0)|\sin\bigl[\omega_0 t+\varphi(\omega_0)\bigr],\qquad \varphi(\omega_0)=\arg H(j\omega_0).$$

    即输出仍为同频率正弦，幅度乘以 $|H(j\omega_0)|$，相位移动 $\varphi(\omega_0)$。

??? note "证明"
    **要证**：输入 $\sin\omega_0 t$ 时稳态输出为 $|H(j\omega_0)|\sin[\omega_0 t+\varphi(\omega_0)]$。

    **已知**：(1) $H(s)$ 的极点全在左半平面；(2) $\sin\omega_0 t$ 的象函数 $F(s)=\omega_0/(s^2+\omega_0^2)$；(3) 输出 $Y(s)=H(s)F(s)$。

    **第一步**（部分分式）：把 $Y(s)$ 按 $H(s)$ 的极点与 $\pm j\omega_0$ 展开，

    $$Y(s)=\sum_{j}\frac{K_j}{s-p_j}+\frac{K_0}{s+j\omega_0}+\frac{K_0^*}{s-j\omega_0}.$$

    **第二步**（留数）：令 $K_0=[Y(s)(s+j\omega_0)]_{s=-j\omega_0}=H(-j\omega_0)/(-2j)$，同理 $K_0^*=H(j\omega_0)/(2j)$；自由响应项因 $\operatorname{Re}p_j<0$ 在 $t\to\infty$ 时趋于零。

    **第三步**（反变换）：记 $H(j\omega_0)=|H|e^{j\varphi}$，则

    $$y_{ss}(t)=K_0e^{-j\omega_0 t}+K_0^*e^{j\omega_0 t}=|H|\sin(\omega_0 t+\varphi).$$

    **结论**：稳定系统的正弦稳态响应由 $H(j\omega_0)$ 完全确定，其模为幅度放大倍数，幅角为相移。 $\square$

由此得到两条实用规则：幅频特性是 $|H(j\omega)|$ 随 $\omega$ 的变化，相频特性是 $\varphi(\omega)=\arg H(j\omega)$ 随 $\omega$ 的变化；工程上把幅度取分贝 $20\lg|H(j\omega)|$，把频率轴取对数，相乘的因子就变成可以逐段相加的折线。

## 3. 伯德图：极点与零点的贡献相加

把 $H(s)$ 写成 $K'\prod(1-s/z_i)/\prod(1-s/p_j)$ 后，取对数即得 $20\lg|H(j\omega)|=20\lg|K'|+\sum 20\lg|1-j\omega/z_i|-\sum 20\lg|1-j\omega/p_j|$。于是只需记住单个一阶因子与单个共轭对因子的折线，其余全部叠加。

!!! abstract "定理 3.1（负实极点与实零点的伯德渐近线）"
    对负实极点 $p=-\omega_0$，因子 $1/(1-j\omega/p)=1/(1+j\omega/\omega_0)$ 的幅频渐近线在 $\omega<\omega_0$ 时为 $0\,\mathrm{dB}$，在 $\omega>\omega_0$ 时为斜率 $-20\,\mathrm{dB/dec}$ 的直线，转折频率 $\omega_0$ 处实际值比渐近线低 $3\,\mathrm{dB}$；相频为 $-\arctan(\omega/\omega_0)$，在 $0.1\omega_0$ 到 $10\omega_0$ 间近似为斜率 $-45^\circ/\mathrm{dec}$ 的直线。

    负实零点 $z=-\omega_z$ 的幅频为相反方向的 $+20\,\mathrm{dB/dec}$，相位为 $+\arctan(\omega/\omega_z)$；右半平面零点 $z=+\omega_z$ 的幅频斜率同样是 $+20\,\mathrm{dB/dec}$，但相位贡献为 $-\arctan(\omega/\omega_z)$，即额外滞后 $90^\circ$。原点处的零点贡献 $+20\,\mathrm{dB/dec}$ 与 $+90^\circ$。

??? note "证明"
    **要证**：负实极点的幅频渐近线为 $0\,\mathrm{dB}$ 与 $-20\,\mathrm{dB/dec}$，转折处误差 $-3\,\mathrm{dB}$，相位渐近为 $-45^\circ/\mathrm{dec}$。

    **已知**：(1) 极点 $p=-\omega_0$，对应因子 $1/(1+j\omega/\omega_0)$；(2) 幅值取 $20\lg$，频率轴取 $\lg\omega$。

    **第一步**（模值）：$20\lg|1+j\omega/\omega_0|^{-1}=-20\lg\sqrt{1+(\omega/\omega_0)^2}$。当 $\omega\ll\omega_0$ 时括号内近似为 $1$，得 $0\,\mathrm{dB}$；当 $\omega\gg\omega_0$ 时近似为 $(\omega/\omega_0)^2$，开方后得 $-20\lg(\omega/\omega_0)$，即每十倍频下降 $20\,\mathrm{dB}$。

    **第二步**（转折处）：代入 $\omega=\omega_0$，实际值为 $-20\lg\sqrt2\approx-3\,\mathrm{dB}$，而渐近线为 $0\,\mathrm{dB}$，故误差为 $-3\,\mathrm{dB}$；此处正是两条渐近线的交点。

    **第三步**（相位）：因子 $1+j\omega/\omega_0$ 的幅角为 $\arctan(\omega/\omega_0)$，取负号后为 $-\arctan(\omega/\omega_0)$；$\omega=0.1\omega_0$ 时约 $-6^\circ$，$\omega=\omega_0$ 时为 $-45^\circ$，$\omega=10\omega_0$ 时约 $-84^\circ$，故在十倍频区间内用 $-45^\circ/\mathrm{dec}$ 的直线近似。

    **结论**：一阶负实极点的全部信息可由转折频率、$-20\,\mathrm{dB/dec}$ 斜率与 $-45^\circ/\mathrm{dec}$ 相位斜率描述；零点只需把斜率与相位符号反过来。 $\square$

!!! abstract "定理 3.2（复共轭极点对的伯德渐近线）"
    设共轭极点对为 $p,p^*=-\xi\omega_n\pm j\omega_n\sqrt{1-\xi^2}$，记号 $u=\omega/\omega_n$。因子 $1/[(1-j\omega/p)(1-j\omega/p^*)]$ 的幅频为

    $$\left|\frac{1}{(1-\mathrm{j}\omega/p)(1-\mathrm{j}\omega/p^*)}\right|=\frac{1}{\sqrt{(1-u^2)^2+(2\xi u)^2}}.$$

    渐近线在 $\omega<\omega_n$ 为 $0\,\mathrm{dB}$，在 $\omega>\omega_n$ 为 $-40\,\mathrm{dB/dec}$；$u=1$ 处实际值为 $1/(2\xi)$，与渐近线相差 $-20\lg(2\xi)=-6\,\mathrm{dB}-20\lg\xi$。当 $\xi<1/\sqrt2$ 时幅频在 $u=\sqrt{1-2\xi^2}$ 处出现峰值 $1/(2\xi\sqrt{1-\xi^2})$；相频从 $0^\circ$ 经 $u=1$ 的 $-90^\circ$ 到 $-180^\circ$，过渡段近似斜率 $-90^\circ/\mathrm{dec}$。

??? note "证明"
    **要证**：复共轭极点对的幅频表达式、渐近线、转折处误差与峰值位置。

    **已知**：(1) 极点 $p,p^*=-\xi\omega_n\pm j\omega_n\sqrt{1-\xi^2}$，$0<\xi<1$；(2) $(1-s/p)(1-s/p^*)=1+2\xi s/\omega_n+s^2/\omega_n^2$。

    **第一步**（代入 $s=j\omega$）：分母为 $1-u^2+j2\xi u$，取模的平方得 $(1-u^2)^2+(2\xi u)^2$，开方后取倒数即得幅频式。

    **第二步**（渐近线）：$u\ll1$ 时分母趋于 $1$，为 $0\,\mathrm{dB}$；$u\gg1$ 时 $(1-u^2)^2\approx u^4$，幅值约为 $1/u^2$，即 $-40\lg u$，每十倍频下降 $40\,\mathrm{dB}$。

    **第三步**（转折与峰值）：$u=1$ 时分母为 $2\xi$，故实际值 $1/(2\xi)$，与 $0\,\mathrm{dB}$ 渐近线相差 $-20\lg(2\xi)$。令 $x=u^2$，分母平方为 $x^2+(4\xi^2-2)x+1$，其最小值点在 $x=1-2\xi^2$（需 $\xi<1/\sqrt2$），最小值为 $4\xi^2(1-\xi^2)$，故峰值为 $1/(2\xi\sqrt{1-\xi^2})$。

    **结论**：实极点每十倍频只改变 $20\,\mathrm{dB}$，共轭对一次改变 $40\,\mathrm{dB}$；$\xi$ 既决定转折处的误差，也决定幅频有无峰值，因此可由曲线形状反推极点位置。 $\square$

## 4. 一阶电路的阶跃响应：上升时间与斜降

阶跃信号在 $t=0$ 处突跳，最直接地暴露系统的高频与低频特性：高频受限使上升需要时间，低频受限使顶部无法长期保持。把 $H(s)$ 乘以 $1/s$ 再作反变换，即可同时读出这两项。

!!! abstract "定理 4.1（一阶低通的阶跃响应与上升时间）"
    一阶低通 $H(s)=H_0/(1+s/\omega_h)$ 的单位阶跃响应为

    $$y(t)=H_0\bigl(1-e^{-\omega_h t}\bigr)u(t).$$

    上升时间 $t_R=t_{90}-t_{10}=2.2/\omega_h=0.35/f_h$，延迟时间 $t_d=t_{50}=0.69/\omega_h$。

??? note "证明"
    **要证**：阶跃响应为 $H_0(1-e^{-\omega_h t})u(t)$，且 $t_R=2.2/\omega_h$、$t_d=0.69/\omega_h$。

    **已知**：(1) $H(s)=H_0/(1+s/\omega_h)$；(2) 单位阶跃的象函数为 $1/s$；(3) 上升时间定义为 $y$ 从 $0.1H_0$ 上升到 $0.9H_0$ 的时间。

    **第一步**（部分分式）：$Y(s)=\dfrac{H_0}{s(1+s/\omega_h)}=H_0\left(\dfrac{1}{s}-\dfrac{1}{s+\omega_h}\right)$。

    **第二步**（反变换）：逐项反变换得 $y(t)=H_0(1-e^{-\omega_h t})u(t)$。

    **第三步**（关键时刻）：令 $y/H_0=0.1,0.5,0.9$，得 $t_{10}=-\ln0.9/\omega_h\approx0.105/\omega_h$、$t_{50}=-\ln0.5/\omega_h\approx0.693/\omega_h$、$t_{90}=-\ln0.1/\omega_h\approx2.303/\omega_h$。于是 $t_R=t_{90}-t_{10}\approx2.198/\omega_h$，$t_d=t_{50}\approx0.69/\omega_h$。

    **结论**：低通带宽越宽（$\omega_h$ 越大），上升越快；$t_R$ 与 $\omega_h$ 成反比，正是高频截止频率在时域中的体现。 $\square$

!!! abstract "定理 4.2（一阶高通的阶跃响应与斜降）"
    一阶高通 $H(s)=H_0s/(s+\omega_l)$ 的单位阶跃响应为

    $$y(t)=H_0e^{-\omega_l t}u(t).$$

    输出在 $t=0^+$ 直接跳到 $H_0$（$t_R=0$），随后按指数衰减；在 $t_p$ 时刻的**斜降**为

    $$\delta(t_p)=1-e^{-\omega_l t_p}\approx\omega_l t_p\qquad(t_p\ll1/\omega_l).$$

??? note "证明"
    **要证**：阶跃响应为 $H_0e^{-\omega_l t}u(t)$，且 $t_p\ll1/\omega_l$ 时斜降近似为 $\omega_l t_p$。

    **已知**：(1) $H(s)=H_0s/(s+\omega_l)$；(2) 单位阶跃象函数为 $1/s$；(3) 斜降定义为 $\delta=(H_0-y(t_p))/H_0$。

    **第一步**（化简）：$Y(s)=H(s)\cdot\dfrac{1}{s}=\dfrac{H_0}{s+\omega_l}$。

    **第二步**（反变换）：$y(t)=H_0e^{-\omega_l t}u(t)$，在 $t=0^+$ 取值为 $H_0$，故上升时间为零；随 $t$ 增大按 $e^{-\omega_l t}$ 下降。

    **第三步**（斜降近似）：$\delta(t_p)=1-e^{-\omega_l t_p}$。当 $\omega_l t_p\ll1$ 时展开 $e^{-x}\approx1-x$，得 $\delta\approx\omega_l t_p$。

    **结论**：高通的下限截止频率越低（$\omega_l$ 越小），顶部下降越慢、平顶保持越好；斜降把低频特性与阶跃响应的顶部衰减直接联系起来。 $\square$

## 5. 二阶系统的阶跃响应与上冲

欠阻尼二阶系统的极点离开实轴，阶跃响应因此出现阻尼振荡。极点实部决定衰减快慢，虚部决定振荡频率，两者的比值 $\xi$ 同时控制频率响应的峰值与时域的上冲。

!!! abstract "定理 5.1（欠阻尼二阶低通的上冲）"
    对 $H(s)=\omega_n^2/(s^2+2\xi\omega_n s+\omega_n^2)$（$0<\xi<1$），单位阶跃响应为

    $$y(t)=1-\frac{e^{-\xi\omega_n t}}{\sqrt{1-\xi^2}}\sin(\omega_d t+\beta),\qquad \omega_d=\omega_n\sqrt{1-\xi^2},\quad \beta=\arccos\xi.$$

    第一次达到峰值的时间 $t_p=\pi/\omega_d$，相对上冲为

    $$\frac{\Delta}{H_0}=e^{-\pi\xi/\sqrt{1-\xi^2}}.$$

    品质因数 $Q=1/(2\xi)$ 越大，上冲越大、$t_p$ 越短。

??? note "证明"
    **要证**：阶跃响应表达式、峰值时刻 $t_p=\pi/\omega_d$ 与上冲 $e^{-\pi\xi/\sqrt{1-\xi^2}}$。

    **已知**：(1) $H(s)=\omega_n^2/(s^2+2\xi\omega_n s+\omega_n^2)$，$0<\xi<1$；(2) 输入为单位阶跃 $U(s)=1/s$；(3) 记 $\omega_d=\omega_n\sqrt{1-\xi^2}$。

    **第一步**（部分分式）：$\dfrac{H(s)}{s}=\dfrac{1}{s}-\dfrac{s+2\xi\omega_n}{s^2+2\xi\omega_ns+\omega_n^2}=\dfrac{1}{s}-\dfrac{(s+\xi\omega_n)+\xi\omega_n}{(s+\xi\omega_n)^2+\omega_d^2}$。

    **第二步**（反变换）：得 $y(t)=1-e^{-\xi\omega_n t}\left[\cos\omega_dt+\dfrac{\xi}{\sqrt{1-\xi^2}}\sin\omega_dt\right]$，合并同名项即得题式（$\cos\beta=\xi$，$\sin\beta=\sqrt{1-\xi^2}$）。

    **第三步**（求峰值）：求导得 $y'(t)=\dfrac{\omega_n^2}{\omega_d}e^{-\xi\omega_nt}\sin\omega_dt$，首个极值点为 $\omega_dt=\pi$，即 $t_p=\pi/\omega_d$；代入得 $y(t_p)=1+e^{-\pi\xi/\sqrt{1-\xi^2}}$，故上冲为指数项。

    **结论**：$\xi$ 越小，极点越靠近虚轴，频率响应峰值越高，阶跃上冲也越大；这组公式使频域指标与时域波形可以互相换算。 $\square$

把 $\xi=1/(2Q)$ 代入可知，$Q$ 大的谐振回路既给出尖锐的选频特性，也给出响亮的阶跃上冲。这是二阶系统无法回避的“时间—带宽”制约：想让响应快，就要容忍振荡；想让它稳定无峰，就要接受较慢的上升。

## 例题

!!! example "例 6.1（高通系统的通带增益、截止频率与相位）"
    已知 $H(s)=\dfrac{2\times10^2 s(s+2)}{(s+1)(s+20)}$。求通带增益、3 dB 下截止频率，并估算 $\omega=20\,\mathrm{rad/s}$ 的相位。

??? note "解答"
    把 $H(s)$ 写成标准形式

    $$H(s)=20\frac{s(1+s/2)}{(1+s)(1+s/20)},$$

    可知 $K'=20$、零点 $z_1=0$ 与 $z_2=-2$、极点 $p_1=-1$ 与 $p_2=-20$。高频时 $s\to\infty$，$H(\infty)=200$，即通带增益 $H_0=200\approx46\,\mathrm{dB}$，这是高通型响应。

    由 $|H(j\omega_1)|=200/\sqrt2$ 得 $\omega_1\approx19.8\,\mathrm{rad/s}$（由 $-20\,\mathrm{dB/dec}$ 的渐近线与相邻极点估计约 $20\,\mathrm{rad/s}$）。$\omega=20$ 时，按伯德图各因子相位叠加：原点零点 $+90^\circ$，零点 $-2$ 贡献 $+90^\circ$，极点 $-1$ 贡献 $-90^\circ$，极点 $-20$ 处于转折处贡献 $-45^\circ$，合计约 $+45^\circ$；精确计算 $\varphi=\arg H(j20)\approx42^\circ$，近似吻合。 $\square$

!!! example "例 6.2（一阶低通的上升时间与延迟时间）"
    一阶低通的上限截止频率 $f_h=1\,\mathrm{MHz}$。求单位阶跃响应的上升时间、延迟时间；若要求上升时间不超过 $0.1\,\mu\mathrm{s}$，带宽至少应为多少？

??? note "解答"
    由定理 4.1，$t_R=0.35/f_h=0.35/10^6=0.35\,\mu\mathrm{s}$，$t_d=0.69/\omega_h=0.69/(2\pi\times10^6)\approx0.11\,\mu\mathrm{s}$。若 $t_R\le0.1\,\mu\mathrm{s}$，则 $f_h\ge0.35/0.1\,\mu\mathrm{s}=3.5\,\mathrm{MHz}$。可见脉冲上升沿越陡，要求的带宽越宽。 $\square$

!!! example "例 6.3（欠阻尼二阶低通的上冲与截止频率）"
    二阶低通取 $\omega_n=1000\,\mathrm{rad/s}$、$\xi=0.25$。求上冲、峰值时间、3 dB 截止频率与幅频峰值。

??? note "解答"
    由定理 5.1，$\sqrt{1-\xi^2}=\sqrt{0.9375}=0.9682$，故

    $$\frac{\Delta}{H_0}=e^{-\pi\times0.25/0.9682}=e^{-0.811}=0.444\ (44.4\%),\qquad t_p=\frac{\pi}{1000\times0.9682}\approx3.24\,\mathrm{ms}.$$

    截止频率由 $(1-u^2)^2+4\xi^2u^2=2$ 求得。令 $x=u^2$，得 $x^2-1.75x-1=0$，取正根 $x=2.204$，故 $u=1.484$，$\omega_h\approx1484\,\mathrm{rad/s}$。幅频峰值在 $u=\sqrt{1-2\xi^2}=\sqrt{0.875}=0.935$ 处，峰值 $1/(2\xi\sqrt{1-\xi^2})=1/(0.5\times0.9682)\approx2.07$（约 $6.3\,\mathrm{dB}$）。 $\square$

## 习题

1. 已知 $H(s)=\dfrac{200s(s+2)}{(s+1)(s+20)}$，写出标准形式，指出 $K'$、各零点与极点，并给出 $\omega=0.5$、$5$、$50\,\mathrm{rad/s}$ 处幅频渐近线的斜率。
2. 一阶高通 $H(s)=H_0s/(s+100)$，输入单位阶跃。分别用精确式与近似式求 $t_p=5\,\mathrm{ms}$ 处的斜降，并说明近似成立的条件。
3. 二阶低通取 $\omega_n=1000\,\mathrm{rad/s}$、$\xi=0.5$。求上冲、峰值时间与 3 dB 截止频率。

??? note "习题答案"
    **1.** 标准形式 $H(s)=20\dfrac{s(1+s/2)}{(1+s)(1+s/20)}$，$K'=20$，零点 $z_1=0$、$z_2=-2$，极点 $p_1=-1$、$p_2=-20$。在 $\omega=0.5$ 处只有原点零点起作用，斜率 $+20\,\mathrm{dB/dec}$；$\omega=5$ 处零点 $-2$ 与极点 $-1$ 都已起作用，斜率 $+20+20-20=+20\,\mathrm{dB/dec}$；$\omega=50$ 处两个极点均起作用，斜率 $+20+20-20-20=0$，进入通带。

    **2.** 精确式 $\delta=1-e^{-100\times0.005}=1-e^{-0.5}\approx0.393$；近似式 $\delta\approx\omega_l t_p=0.5$，误差约 $27\%$。近似成立的条件是 $\omega_l t_p\ll1$，本例 $\omega_l t_p=0.5$ 已不算很小，故近似偏大。

    **3.** 上冲 $e^{-\pi\times0.5/\sqrt{0.75}}=e^{-1.814}=0.163$（$16.3\%$）；$t_p=\pi/(1000\times0.866)\approx3.63\,\mathrm{ms}$。由 $(1-u^2)^2+u^2=2$ 得 $u^4-u^2-1=0$，$u^2=(1+\sqrt5)/2=1.618$，$u=1.272$，故 $\omega_h\approx1272\,\mathrm{rad/s}$。

## 相关页面

- 先修：[动态电路的 s 域分析](../circuits/s-domain.md)、[基本放大电路](amplifier-basics.md)、[频率响应与多级放大](frequency-response.md)
- 频域方法：[频率响应与多级放大](frequency-response.md)、[有源滤波电路](active-filters.md)
- 选频与振荡：[小信号调谐放大器](tuned-amplifier.md)、[信号产生电路](oscillators.md)
- 稳定性：[反馈放大电路](feedback.md)、[频率补偿与稳定性](opamp-compensation.md)
- 本区索引：[模拟电子技术](index.md)
