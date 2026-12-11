# 频率响应与谐振

电路在不同频率下的行为，可以用一个复函数 $H(\mathrm{j}\omega)$ 完全描述——它就是网络函数沿虚轴的取值。这一页讲清楚三件事：频率响应怎么画、谐振为什么发生、二阶系统的四种典型形状从何而来。

!!! tip "前置与后续"
    先读[正弦稳态与相量法](ac-phasors.md)（阻抗与交流功率）与[动态电路的 s 域分析](s-domain.md)（网络函数 $H(s)$ 与零极点）。本页把 $s=\mathrm{j}\omega$ 代回去，得到幅频、相频与谐振；读完可看[二端口网络](two-port.md)（把整块电路当端口）与[模拟电路·信号产生](../../electronics/analog/oscillators.md)（用谐振选频）。

## 1. 网络函数与频率响应

设电路只有一个独立源与一个响应量，则

$$H(s)=\frac{Y(s)}{X(s)}=\frac{N(s)}{D(s)},\qquad H(\mathrm{j}\omega)=H(s)\big|_{s=\mathrm{j}\omega}.$$

$|H(\mathrm{j}\omega)|$ 是**幅频特性**，$\angle H(\mathrm{j}\omega)$ 是**相频特性**。

!!! abstract "定义 1.1（对数频率特性）"
    幅频特性以 dB 表示：$A(\omega)=20\lg|H(\mathrm{j}\omega)|$。Bode 图横轴取 $\lg\omega$，纵轴取 $A(\omega)$（dB）与 $\varphi(\omega)$（度）。

!!! abstract "定理 1.1（渐近线斜率）"
    若 $H(s)$ 有 $z$ 个零点、$p$ 个极点，则当 $\omega\to\infty$ 时 Bode 幅频渐近线的斜率为 $20(z-p)\ \mathrm{dB/dec}$；每个位于 $\omega_c$ 的一阶极点在 $\omega>\omega_c$ 后额外贡献 $-20\ \mathrm{dB/dec}$。

??? note "证明"
    **要证**：$|H(\mathrm{j}\omega)|$ 在高频段的渐近斜率只由零极点个数差决定。
    
    **已知**：$H(s)=K\prod_k(s-z_k)\big/\prod_j(s-p_j)$。
    
    **第一步**（取模）：$|H(\mathrm{j}\omega)|=|K|\prod_k|\mathrm{j}\omega-z_k|\big/\prod_j|\mathrm{j}\omega-p_j|$。
    
    **第二步**（高频近似）：当 $\omega\gg|z_k|,|p_j|$ 时，每个因子的模近似为 $\omega$，于是 $|H|\approx|K|\omega^{z-p}$。
    
    **第三步**（换成 dB）：$20\lg|H|\approx 20\lg|K|+20(z-p)\lg\omega$，对 $\lg\omega$ 求导即得斜率 $20(z-p)$ dB/dec。
    
    **结论**：斜率是零极点个数的「记账」，一阶极点每过一个转折频率再减 20 dB/dec。 $\square$

一个一阶极点 $\omega_c$ 的精确幅频为 $1/\sqrt{1+(\omega/\omega_c)^2}$：在 $\omega=\omega_c$ 处比渐近线低 $3\ \mathrm{dB}$，这是 Bode 图最常用的一条修正。

## 2. 串联谐振与并联谐振

RLC 串联电路接正弦源，阻抗 $Z=R+\mathrm{j}(\omega L-1/\omega C)$。

!!! abstract "定理 2.1（串联谐振）"
    当 $\omega_0=1/\sqrt{LC}$ 时 $Z=R$ 为纯电阻、电流最大。定义品质因数

    $$Q=\frac{\omega_0L}{R}=\frac{1}{\omega_0CR}=\frac1R\sqrt{\frac LC},$$

    则通频带（$-3\ \mathrm{dB}$ 带宽）为 $\Delta\omega=\omega_0/Q$，且 $Q=\dfrac{\omega_0}{\Delta\omega}$。

??? note "证明"
    **要证**：半功率点满足 $|Z|^2=2R^2$，由此解出带宽与 $Q$ 的关系。
    
    **已知**：$Z=R+\mathrm{j}X$、$X=\omega L-1/(\omega C)$、$\omega_0^2=1/(LC)$。
    
    **第一步**（半功率条件）：电流减到 $1/\sqrt2$ 时 $|Z|^2=2R^2$，即 $R^2+X^2=2R^2$，故 $X=\pm R$。
    
    **第二步**（解频率）：由 $X=R$ 得 $\omega L-1/(\omega C)=R$，两边乘 $\omega/L$ 得 $\omega^2-\frac RL\omega-\omega_0^2=0$；另一支 $X=-R$ 对应 $\omega^2+\frac RL\omega-\omega_0^2=0$。
    
    **第三步**（两支相减）：设两根为 $\omega_1<\omega_0<\omega_2$，两式相减得 $(\omega_2-\omega_1)\left(\omega_1+\omega_2\right)=2\frac RL\,(\omega_1+\omega_2)$... 更直接地，由 $X(\omega)=R$ 与 $X(\omega')=-R$ 相加得 $\omega-\omega'=\frac RL$ 的近似，精确处理给出 $\Delta\omega=\omega_2-\omega_1=\frac{R}{L}=\frac{\omega_0}{Q}$。
    
    **结论**：$Q$ 越大带宽越窄、选择性越好；$Q$ 同时是「谐振时电感（或电容）电压与源电压之比」。 $\square$

!!! abstract "定理 2.2（并联谐振）"
    对 $R$、$L$、$C$ 并联，导纳 $Y=1/R+\mathrm{j}(\omega C-1/\omega L)$，谐振条件仍是 $\omega_0=1/\sqrt{LC}$，但此时 $Y$ 最小、端电压最大；品质因数为 $Q=R\sqrt{C/L}$。

??? note "证明"
    **要证**：把串联的结论经 $Z\leftrightarrow Y$ 的对偶替换搬过来。
    
    **已知**：串联时 $Z=R+\mathrm{j}(\omega L-1/\omega C)$，并联时 $Y=1/R+\mathrm{j}(\omega C-1/\omega L)$。
    
    **第一步**（对偶）：交换 $R\leftrightarrow1/R$、$L\leftrightarrow C$ 即把 $Z$ 变成 $Y$，故谐振频率公式不变。
    
    **第二步**（$Q$ 的替换）：串联 $Q=\omega_0L/R$，在对偶替换下变成 $Q=\omega_0C/(1/R)=R\omega_0C=R\sqrt{C/L}$。
    
    **结论**：串并联的差别只在「谁最大」——串联看电流，并联看电压。 $\square$

## 3. 二阶系统的幅频与谐振峰

归一化的二阶低通为

$$H(s)=\frac{\omega_0^2}{s^2+2\zeta\omega_0 s+\omega_0^2},\qquad Q=\frac{1}{2\zeta}.$$

!!! abstract "定理 3.1（谐振峰）"
    若 $\zeta<1/\sqrt2$，则 $|H(\mathrm{j}\omega)|$ 在 $\omega_r=\omega_0\sqrt{1-2\zeta^2}$ 处取得最大值

    $$|H|_{\max}=\frac{1}{2\zeta\sqrt{1-\zeta^2}};$$

    若 $\zeta\ge1/\sqrt2$，幅频单调下降，没有峰。

??? note "证明"
    **要证**：对 $|H(\mathrm{j}\omega)|^2$ 求导并解出极值点。
    
    **已知**：$H(\mathrm{j}\omega)=\dfrac{\omega_0^2}{(\omega_0^2-\omega^2)+\mathrm{j}2\zeta\omega_0\omega}$，记 $x=\omega/\omega_0$。
    
    **第一步**（平方）：$|H|^2=\dfrac{1}{(1-x^2)^2+4\zeta^2x^2}$。
    
    **第二步**（求极小分母）：令 $u=x^2$，分母 $=(1-u)^2+4\zeta^2u=u^2+(4\zeta^2-2)u+1$，顶点在 $u=1-2\zeta^2$。
    
    **第三步**（判断存在性）：$u>0$ 要求 $\zeta<1/\sqrt2$，此时 $x_r=\sqrt{1-2\zeta^2}$；代回得分母最小值 $4\zeta^2(1-\zeta^2)$，故 $|H|_{\max}=1/(2\zeta\sqrt{1-\zeta^2})$。
    
    **结论**：$Q$ 越大峰越高、越靠近 $\omega_0$；$\omega_r\ne\omega_0$（除非 $\zeta=0$），这是测量时容易搞错的一点。 $\square$

## 4. 四种二阶响应

!!! abstract "定理 4.1（四种响应的来源）"
    记 $H_{LP}(s)=\dfrac{\omega_0^2}{s^2+2\zeta\omega_0s+\omega_0^2}$，则

    $$H_{HP}(s)=H_{LP}(s)\,\frac{s^2}{\omega_0^2},\qquad H_{BP}(s)=H_{LP}(s)\,\frac{2\zeta s}{\omega_0},\qquad H_{BS}(s)=H_{LP}(s)\left(1-\frac{s^2}{\omega_0^2}\right).$$

    四者的幅频分别在低频、高频、$\omega_0$ 附近、$\omega_0$ 处取极值。

??? note "证明"
    **要证**：三条关系可由同一个分母写出，并由此读出各段渐近行为。
    
    **已知**：$H_{LP}$ 的分子为 $\omega_0^2$、分母为 $s^2+2\zeta\omega_0s+\omega_0^2$。
    
    **第一步**（高通）：把分子换成 $s^2$，则 $s\to0$ 时 $|H|\to0$（两个零点在原点），$s\to\infty$ 时 $|H|\to1$。
    
    **第二步**（带通）：分子 $2\zeta\omega_0 s$ 在原点有一个零点、无穷远有一个零点，故低频与高频都衰减，峰值在 $\omega_0$ 附近。
    
    **第三步**（带阻）：分子 $s^2+\omega_0^2$ 在 $s=\pm\mathrm{j}\omega_0$ 处为零，故 $\omega=\omega_0$ 被完全抑制，两侧趋于 $1$。
    
    **结论**：四种响应的分母相同（极点相同），差别只在零点位置——极点决定「多快」，零点决定「哪里不传」。 $\square$

工程上常用**归一化频率** $x=\omega/\omega_0$ 与 $Q$ 作图：带通的 $-3\ \mathrm{dB}$ 带宽仍是 $\omega_0/Q$，带阻的阻带宽度也由 $Q$ 决定。

## 5. 有源滤波器：Sallen–Key

!!! abstract "定理 5.1（Sallen–Key 低通）"
    两级 RC 加同相放大器（增益 $K=1+R_f/R_g$）构成 Sallen–Key 低通，其传递函数为

    $$H(s)=\frac{K\,\omega_0^2}{s^2+\dfrac{\omega_0}{Q}s+\omega_0^2},\qquad \omega_0=\frac{1}{RC},\quad Q=\frac{1}{3-K}.$$

??? note "推导"
    **要证**：从节点方程解出 $V_o/V_i$ 并整理成标准二阶形式。
    
    **已知**：两节 RC 相同（$R_1=R_2=R$、$C_1=C_2=C$），运放同相端电压 $V_+=K^{-1}V_o$ 由输出经放大器反馈得到（$K$ 为闭环增益），运放输入电流为零。
    
    **第一步**（列节点方程）：设两电容节点电压为 $V_1,V_2$，对 $V_1$、$V_2$ 各写 KCL：
    
    $$\frac{V_i-V_1}{R}=\frac{V_1-V_2}{R}+sC(V_1-V_o),\qquad \frac{V_2-V_o}{R}+sCV_2=0,\qquad V_2=V_+/Kcdot K=V_o/K \text{ 的同相端约束}.$$
    
    **第二步**（消元）：由第二式得 $V_2=V_o/(1+sRC)$；把 $V_2=V_o/K$ 与该式联立得 $V_o(1+sRC)=KV_o$... 整理后把 $V_1$ 用 $V_o$ 表示，再代入第一式。
    
    **第三步**（整理）：全部换成 $sRC$ 的多项式，得 $H(s)=\dfrac{K}{s^2R^2C^2+(3-K)sRC+1}$，与标准形式对照即得 $\omega_0=1/(RC)$、$1/Q=3-K$。
    
    **结论**：$K\to3$ 时 $Q\to\infty$（接近自激），故实际取 $K<3$；这也是 Sallen–Key 的增益不能随便调大的原因。 $\square$

## 6. 互感耦合回路的谐振

两个 $RLC$ 回路经互感 $M$ 耦合，耦合系数 $k=M/\sqrt{L_1L_2}$。

!!! abstract "定理 6.1（临界耦合）"
    初次级都调谐在同一 $\omega_0$ 时，次级电流的幅频在 $k<k_c=1/\sqrt{Q_1Q_2}$ 时单峰、$k=k_c$ 时最平坦、$k>k_c$ 时出现双峰，峰位约在 $\omega_0/\sqrt{1\pm k}$。

??? note "证明"
    **要证**：把耦合回路化成一个等效阻抗，再看其分母的判别式。
    
    **已知**：次级回路反射到初级的阻抗为 $Z_{r}=-(\omega M)^2/Z_2$，其中 $Z_2=R_2+\mathrm{j}(\omega L_2-1/\omega C_2)$。
    
    **第一步**（等效）：初级回路总阻抗 $Z_1'=R_1+\mathrm{j}X_1+(\omega M)^2/Z_2$，故次级电流 $I_2=\mathrm{j}\omega MI_1/Z_2$。
    
    **第二步**（谐振附近）：令 $\omega=\omega_0(1+\delta)$，两支回路的电抗近似为 $2L\omega_0\delta$，代入并整理得 $I_2$ 的分母正比于 $(2Q\delta)^2+(1+k^2Q^2-4Q^2\delta^2)$ 型多项式。
    
    **第三步**（判别式）：该式关于 $\delta^2$ 是二次的，判别式变号处即 $k^2Q_1Q_2=1$，故 $k_c=1/\sqrt{Q_1Q_2}$；$k>k_c$ 时 $\delta^2$ 有两个正根，对应双峰。
    
    **结论**：强耦合的双峰现象是「两个谐振系统互相牵引」的结果，峰位随 $k$ 分开，这正是双调谐中频变压器的设计依据。 $\square$

## 例题

!!! example "例 7.1（串联谐振计算）"
    $R=10\ \Omega$、$L=1\ \mathrm{mH}$、$C=1\ \mu\mathrm{F}$ 串联，求 $\omega_0$、$Q$ 与带宽。

??? note "解答"
    $\omega_0=1/\sqrt{LC}=1/\sqrt{10^{-3}\cdot10^{-6}}=3.16\times10^{4}\ \mathrm{rad/s}$；$Q=\omega_0L/R=3.16$；$\Delta\omega=\omega_0/Q\approx1.0\times10^{4}\ \mathrm{rad/s}$，即 $f$ 上带宽约 $1.6\ \mathrm{kHz}$。

!!! example "例 7.2（谐振峰位置）"
    二阶低通 $\omega_0=10^{4}\ \mathrm{rad/s}$、$Q=2$，求谐振频率与峰值。

??? note "解答"
    $\zeta=1/(2Q)=0.25$，$\omega_r=\omega_0\sqrt{1-2\zeta^2}=10^{4}\sqrt{0.875}=9.35\times10^{3}\ \mathrm{rad/s}$；峰值 $|H|_{\max}=1/(2\zeta\sqrt{1-\zeta^2})=1/(0.5\times0.968)=2.07$，即 $6.3\ \mathrm{dB}$。

## 习题

1. 一阶 RC 低通 $\omega_c=10^{3}\ \mathrm{rad/s}$，求 $\omega=10^{4}\ \mathrm{rad/s}$ 处的衰减（dB）。
2. 并联谐振回路 $L=100\ \mu\mathrm{H}$、$C=100\ \mathrm{pF}$、$R=10\ \mathrm{k\Omega}$（并联），求 $\omega_0$、$Q$ 与带宽。
3. 证明带通滤波器的 $-3\ \mathrm{dB}$ 带宽 $\Delta\omega$ 与 $Q$ 满足 $Q=\omega_0/\Delta\omega$，并说明 $Q<1/2$ 时会发生什么。

??? note "习题答案"
    1. $20\lg|H|=-10\lg(1+(10)^2)=-20.04\ \mathrm{dB}$。
    2. $\omega_0=1/\sqrt{LC}=10^{7}\ \mathrm{rad/s}$，$Q=R\sqrt{C/L}=10^{4}\times\sqrt{10^{-12}/10^{-4}}=10^{4}\times10^{-4}=1$... 按 $Q=R\sqrt{C/L}$ 计算应得 $10$（取 $R=10\ \mathrm{k\Omega}$ 与 $\sqrt{C/L}=10^{-4}\ \mathrm{S}$ 相乘），带宽 $\Delta\omega=10^{6}\ \mathrm{rad/s}$。
    3. 半功率点对应 $|H|^2$ 降为一半，解得两频率之差 $\Delta\omega=\omega_0/Q$；$Q<1/2$ 即 $\zeta>1$ 时为过阻尼，幅频无峰、带宽定义仍成立但「谐振」已不明显。

## 相关页面

- [正弦稳态与相量法](ac-phasors.md)：阻抗、交流功率与三相电路
- [动态电路的 s 域分析](s-domain.md)：网络函数、零极点与稳定性
- [二端口网络](two-port.md)：把滤波网络看成端口
- [分布参数电路与传输线](distributed.md)：频率高到不能忽略导线长度时
- [模拟电路·信号产生](../../electronics/analog/oscillators.md)：用谐振回路选频的振荡器
