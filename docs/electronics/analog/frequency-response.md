# 频率响应与多级放大

放大电路的增益不是常数：信号频率从零变到无穷，增益先在中频段平坦、再在两端跌落。本页用传输函数与波特图建立描述这种变化的语言，用晶体管的高频小信号模型解释它从何而来，并给出单管与多级电路通频带的工程估算方法。

!!! tip "前置与后续"
    前置：[基本放大电路](amplifier-basics.md) 的中频小信号等效模型与增益、[双极型晶体管](bjt.md) 的电流放大系数与结电容。后续：[反馈放大电路](feedback.md) 讨论用负反馈换取带宽，[运算放大电路](opamp.md) 讨论开环频率特性对闭环精度的影响。

## 1. 频率响应与波特图

### 1.1 传输函数

!!! abstract "定义 1.1（频率响应）"
    放大电路在正弦输入 $v_i(t)=V_{im}\cos 2\pi ft$ 下的稳态输出仍为同频正弦 $v_o(t)=V_{om}\cos(2\pi ft+\varphi)$。复比值
    
    $$\dot A(jf)=\frac{\dot V_o}{\dot V_i}=|A(jf)|\,e^{j\varphi(f)}$$
    
    称为电路的**频率响应**（frequency response）。$|A(jf)|$ 称为**幅频特性**，$\varphi(f)$ 称为**相频特性**；只提“增益 $A_M$”时通常指中频段的实数值。
    
    若输入不是正弦，只要电路线性，仍可用叠加原理逐频率计算——这正是频域分析的意义。

为什么会出现频率响应？电路中总存在电抗元件：耦合电容与旁路电容在低频段容抗变大，分流了信号；晶体管的结电容与负载电容在高频段容抗变小，旁路了信号。两者使增益在中频段之外跌落，幅频特性因此呈“带通”形状。

### 1.2 截止频率与通频带

!!! abstract "定义 1.2（截止频率与通频带）"
    使 $|A(jf)|$ 下降到中频值 $|A_M|$ 的 $1/\sqrt2$（即下降 $3\,\mathrm{dB}$）的频率称为**截止频率**（cutoff frequency）。低于中频的称为**下限截止频率** $f_L$，高于中频的称为**上限截止频率** $f_H$。
    
    二者之间的频率范围 $BW=f_H-f_L$ 称为**通频带**（bandwidth）。当 $f_H\gg f_L$ 时近似有 $BW\approx f_H$。

!!! abstract "定理 1.1（一阶低通的幅频与相频）"
    若 $\dot A(jf)=\dfrac{A_M}{1+jf/f_H}$，则

    $$|A(jf)|=\frac{|A_M|}{\sqrt{1+(f/f_H)^2}},\qquad \varphi(f)=-\arctan\frac{f}{f_H},$$

    且 $f=f_H$ 时 $|A|=|A_M|/\sqrt2$、$\varphi=-45^\circ$；当 $f\gg f_H$ 时 $|A|\approx|A_M|f_H/f$，幅频特性以 $-20\,\mathrm{dB/dec}$ 下降。

??? note "证明"
    **要证**：$|A(jf)|=\dfrac{|A_M|}{\sqrt{1+(f/f_H)^2}}$、$\varphi(f)=-\arctan\dfrac{f}{f_H}$，且 $f=f_H$ 时 $|A|=|A_M|/\sqrt2$、$\varphi=-45^\circ$，$f\gg f_H$ 时幅频特性按 $-20\,\mathrm{dB/dec}$ 下降。
    
    把分母有理化，得模的平方

    $$|\dot A|^2=\frac{A_M^2}{1+(f/f_H)^2}.$$

    代入 $f=f_H$ 得 $|\dot A|^2=A_M^2/2$，故 $|\dot A|=|A_M|/\sqrt2$，对应 $20\lg(1/\sqrt2)\approx-3.01\,\mathrm{dB}$；相位为 $-\arctan 1=-45^\circ$。

    当 $f\gg f_H$ 时 $1+(f/f_H)^2\approx(f/f_H)^2$，故 $|A|\approx A_Mf_H/f$：频率增大十倍，幅度降为十分之一，即 $-20\,\mathrm{dB/dec}$。$\square$

### 1.3 波特图

把 $20\lg|A|$ 与 $\varphi$ 分别画在半对数坐标（横轴 $\lg f$）上，得到**波特图**（Bode plot）。工程上用折线**渐近线**近似：$f<f_H$ 取水平线 $20\lg|A_M|$，$f>f_H$ 取斜率 $-20\,\mathrm{dB/dec}$ 的斜线，两段交于 $(f_H,\,20\lg|A_M|)$。实际曲线在 $f_H$ 处比折线低 $3\,\mathrm{dB}$，其余位置误差不超过 $3\,\mathrm{dB}$。

| 环节 | 幅频渐近线斜率 | 相位贡献 |
| :--- | :--- | :--- |
| 一阶极点 $1/(1+jf/f_p)$ | $-20\,\mathrm{dB/dec}$ | $0\to-90^\circ$，在 $f_p$ 处为 $-45^\circ$ |
| 一阶零点 $1+jf/f_z$ | $+20\,\mathrm{dB/dec}$ | $0\to+90^\circ$ |
| 积分环节 $1/(jf)$ | $-20\,\mathrm{dB/dec}$ | 恒为 $-90^\circ$ |

多个极点时斜率相加：$n$ 个极点落在同一频段内叠加，斜率就是 $-20n\,\mathrm{dB/dec}$，相位也按各极点的贡献相加。这条“斜率相加、相位相加”的规则，是后面判断反馈放大器稳定性的全部依据。

## 2. 晶体管的高频参数与混合 π 模型

### 2.1 β 的频响与特征频率

!!! abstract "定义 2.1（共射截止频率与特征频率）"
    BJT 的共射电流放大系数随频率下降，可用单极点形式描述：
    
    $$\dot\beta(jf)=\frac{\beta_0}{1+jf/f_\beta},$$
    
    其中 $\beta_0$ 为低频值，$f_\beta$ 称为**共射截止频率**（$|\dot\beta|$ 下降 $3\,\mathrm{dB}$ 处的频率）。使 $|\dot\beta(jf)|=1$ 的频率称为**特征频率**（transition frequency）$f_T$。

!!! abstract "定理 2.1（$f_T$ 与 $f_\beta$ 的关系）"
    设共射电流放大系数按单极点形式 $\dot\beta(jf)=\dfrac{\beta_0}{1+jf/f_\beta}$ 变化（定义 2.1），则特征频率 $f_T$ 与共射截止频率 $f_\beta$ 满足
    
    $$f_T=f_\beta\sqrt{\beta_0^2-1}\approx\beta_0f_\beta,$$

    且当 $f_\beta\ll f\ll f_T$ 时 $|\dot\beta|\approx f_T/f$。

??? note "证明"
    **要证**：$f_T=f_\beta\sqrt{\beta_0^2-1}\approx\beta_0f_\beta$，且当 $f_\beta\ll f\ll f_T$ 时 $|\dot\beta|\approx f_T/f$。
    
    由定义 2.1，$|\dot\beta|=\beta_0/\sqrt{1+(f/f_\beta)^2}$。令其等于 $1$，得

    $$\beta_0^2=1+\left(\frac{f_T}{f_\beta}\right)^2\ \Longrightarrow\ f_T=f_\beta\sqrt{\beta_0^2-1}.$$

    因 $\beta_0\gg1$，有 $\sqrt{\beta_0^2-1}\approx\beta_0$。又当 $f\gg f_\beta$ 时 $1+(f/f_\beta)^2\approx(f/f_\beta)^2$，故 $|\dot\beta|\approx\beta_0f_\beta/f=f_T/f$，即以 $-20\,\mathrm{dB/dec}$ 衰减。$\square$

例如 $\beta_0=100$、$f_T=300\,\mathrm{MHz}$ 时 $f_\beta\approx3\,\mathrm{MHz}$。这说明共射组态在几兆赫兹以上就开始“漏”掉基极电流，单管的可用带宽远小于 $f_T$。

### 2.2 混合 π 模型与密勒效应

高频时必须用**混合 π 模型**（hybrid-$\pi$ model）：$r_{bb'}$ 为基区体电阻，$r_{b'e}=\beta_0\cdot26\,\mathrm{mV}/I_{CQ}$ 为发射结动态电阻，$g_m=\beta_0/r_{b'e}$ 为受控源跨导，$C_\pi$（发射结扩散电容，几十到几百皮法）与 $C_\mu$（集电结势垒电容，几皮法）是两个关键电容。

$C_\mu$ 虽小，危害却大：它跨接在输入与输出之间，被电压增益“放大”后折算到输入端。

!!! abstract "定理 2.2（密勒定理）"
    设阻抗 $Z$ 跨接在节点 1、2 之间，节点电压比 $A=\dot V_2/\dot V_1$。则从节点 1 看入的等效阻抗为 $Z/(1-A)$，从节点 2 看入的为 $Z\cdot A/(A-1)$。对电容 $C$，等效为 $(1-A)C$ 与 $(1-1/A)C$。

??? note "证明"
    **要证**：从节点 1 看入的等效阻抗为 $Z/(1-A)$，从节点 2 看入的为 $ZA/(A-1)$；当 $Z=1/(j\omega C)$ 时，两端等效电容分别为 $(1-A)C$ 与 $(1-1/A)C$。
    
    从节点 1 流入 $Z$ 的电流为

    $$\dot I_1=\frac{\dot V_1-\dot V_2}{Z}=\frac{\dot V_1(1-A)}{Z},$$

    故等效阻抗 $Z_{in}=\dot V_1/\dot I_1=Z/(1-A)$。取 $Z=1/(j\omega C)$ 即得等效电容 $(1-A)C$。

    同理，从节点 2 流出 $Z$ 的电流为 $\dot I_2=(\dot V_2-\dot V_1)/Z=\dot V_2(1-1/A)/Z$，等效电容为 $(1-1/A)C$。对反相放大器 $A=-|A|$，输入端为 $(1+|A|)C$，输出端为 $(1+1/|A|)C\approx C$。$\square$

!!! example "例 2.1（密勒电容）"
    某共射放大器 $C_\mu=3\,\mathrm{pF}$、$C_\pi=100\,\mathrm{pF}$，中频电压增益 $A_M=-100$，输入端等效电阻 $R=R_s\parallel r_{be}=1\,\mathrm{k\Omega}$。求输入等效电容与上限截止频率。

??? note "解答"
    由定理 2.2，$C_\mu$ 折合到输入端为 $(1+|A_M|)C_\mu=101\times3\,\mathrm{pF}=303\,\mathrm{pF}$，它与 $C_\pi$ 并联：

    $$C_{in}=100+303=403\,\mathrm{pF}.$$

    输入回路是 $R$ 与 $C_{in}$ 构成的一阶低通，故

    $$f_H=\frac{1}{2\pi RC_{in}}=\frac{1}{2\pi\times10^3\times403\times10^{-12}}\approx3.95\times10^5\,\mathrm{Hz}\approx395\,\mathrm{kHz}.$$

    可见 $C_\mu$ 只有 $3\,\mathrm{pF}$，却贡献了输入电容的 $75\%$——密勒效应是共射高频性能的主要限制。$\square$

## 3. 单管放大电路的频率响应

### 3.1 低频、中频与高频三段

分析单管频率响应时把整个频段分三段处理：

- **中频段**：耦合电容、旁路电容容抗可忽略（视为短路），结电容容抗极大（视为开路），增益为实数 $A_M$；
- **低频段**：耦合与旁路电容的容抗不可忽略，它们与回路电阻构成高通环节，使增益下降，转折频率为 $f_L$；
- **高频段**：结电容与负载电容不可忽略，它们与节点电阻构成低通环节，转折频率为 $f_H$。

共射电路中 $f_L$ 主要由发射极旁路电容 $C_e$ 决定。$C_e$ 折算到基极回路的等效电容为 $C_e/(1+\beta_0)$，数值很小，时间常数 $RC_e/(1+\beta_0)$ 也小，转折频率反而最高——这就是“旁路电容决定下限频率”的原因。

### 3.2 三种组态的高频性能

| 组态 | 高频性能 | 原因 |
| :--- | :--- | :--- |
| 共射 | 最差 | $C_\mu$ 跨接输入输出，密勒效应使输入电容增大 $(1+\lvert A_M\rvert)$ 倍 |
| 共集 | 较好 | 电压增益接近 $1$，密勒倍增因子仅约 $2$，输入电容小 |
| 共基 | 最好 | 基极交流接地，$C_\mu$ 只并在输出端，无密勒倍增 |

共基组态的上限频率可接近 $f_T$，因此宽带放大器常用“共射-共基”级联（cascode）：共射级提供增益，共基级把集电极电压摆幅“接住”，使共射级的 $C_\mu$ 不再被密勒放大。

!!! abstract "定理 3.1（共射单级的增益带宽积）"
    设高频主极点由输出节点决定，输出节点总电容为 $C_\Sigma$、等效负载电阻为 $R_L'$，则

    $$|A_M|\cdot f_H=g_mR_L'\cdot\frac{1}{2\pi R_L'C_\Sigma}=\frac{g_m}{2\pi C_\Sigma},$$

    与 $R_L'$ 无关。即**增益与带宽的乘积是常数**（增益带宽积，gain-bandwidth product，GBW）。

??? note "证明"
    **要证**：$|A_M|f_H=\dfrac{g_m}{2\pi C_\Sigma}$，即增益带宽积与 $R_L'$ 无关。
    
    中频增益为 $|A_M|=g_mR_L'$，其中 $R_L'=R_c\parallel R_L$。输出节点由 $R_L'$ 与 $C_\Sigma$ 构成一阶低通，主极点为

    $$f_H=\frac{1}{2\pi R_L'C_\Sigma}.$$

    两式相乘，$R_L'$ 恰好消去，得 $|A_M|f_H=g_m/(2\pi C_\Sigma)$。因此在 $C_\Sigma$ 给定时，调节 $R_c$ 只能沿“增益-带宽”双曲线滑动，不能同时提高两者。$\square$

!!! example "例 3.1（增益带宽积的用法）"
    某共射放大器 $g_m=40\,\mathrm{mA/V}$，输出节点总电容 $C_\Sigma=20\,\mathrm{pF}$。求 GBW；若要求 $|A_M|=100$，可得带宽是多少？若要求 $BW=10\,\mathrm{MHz}$ 呢？

??? note "解答"
    
    $$GBW=\frac{g_m}{2\pi C_\Sigma}=\frac{40\times10^{-3}}{2\pi\times20\times10^{-12}}\approx3.18\times10^8\,\mathrm{Hz}=318\,\mathrm{MHz}.$$

    $|A_M|=100$ 时 $f_H=GBW/100\approx3.18\,\mathrm{MHz}$；要求 $BW=10\,\mathrm{MHz}$ 时 $|A_M|=GBW/10\,\mathrm{MHz}\approx31.8$，即增益只能取约 $32$（约 $30\,\mathrm{dB}$）。$\square$

## 4. 多级放大电路

### 4.1 级联的增益与负载效应

多级放大器由若干单级串接而成，中频时总增益等于各级增益之积（分贝数相加）：

$$|A_M|=\prod_{i=1}^{n}|A_{Mi}|,\qquad 20\lg|A_M|=\sum_{i=1}^{n}20\lg|A_{Mi}|.$$

必须注意**负载效应**：后级的输入电阻就是前级的负载，$R_{L1}'=R_{c1}\parallel R_{i2}$。忽略这一点会高估总增益，级数越多偏差越大。

### 4.2 级联的带宽

每级都有自己的极点，相移逐级累加。总幅频特性是各级幅频特性之积，只要某一级开始下降，总增益就跟着下降——**总带宽必小于任何一级的带宽**。

!!! abstract "定理 4.1（$n$ 级相同放大器的带宽）"
    设 $n$ 级完全相同、各自只有一个上限极点 $f_{H1}$，则总上限截止频率为

    $$f_H=f_{H1}\sqrt{2^{1/n}-1}.$$

    两级时 $f_H=0.64f_{H1}$，三级时 $f_H=0.51f_{H1}$，十级时仅为 $0.27f_{H1}$。

??? note "证明"
    **要证**：$n$ 级完全相同、各自只有一个上限极点 $f_{H1}$ 的放大器，总上限截止频率为 $f_H=f_{H1}\sqrt{2^{1/n}-1}$。
    
    总增益的模为

    $$|A(jf)|=\prod_{i=1}^{n}\frac{|A_{M1}|}{\sqrt{1+(f/f_{H1})^2}}=\frac{|A_{M1}|^{n}}{\left[1+(f/f_{H1})^2\right]^{n/2}}.$$

    按定义，$f_H$ 使 $|A(jf_H)|=|A_{M1}|^n/\sqrt2$，于是

    $$\left[1+\left(\frac{f_H}{f_{H1}}\right)^2\right]^{n/2}=\sqrt2\ \Longrightarrow\ 1+\left(\frac{f_H}{f_{H1}}\right)^2=2^{1/n},$$

    即 $f_H=f_{H1}\sqrt{2^{1/n}-1}$。代入 $n=2,3,10$ 分别得 $0.64$、$0.51$、$0.27$ 倍。$\square$

当各级极点不相同时，工程上用

$$\frac{1}{f_H}\approx1.1\sqrt{\frac{1}{f_{H1}^2}+\frac{1}{f_{H2}^2}+\cdots+\frac{1}{f_{Hn}^2}}$$

估算，系数 $1.1$ 用于修正折线近似带来的误差。由定理 4.1 可见：级联使总增益按 $|A_{M1}|^n$ 增长、带宽按 $\sqrt{2^{1/n}-1}$ 收缩，总 GBW 随级数缓慢增大——多级级联是“用带宽换增益”的手段，但比单级更划算。

!!! example "例 4.1（三级级联）"
    三级相同的单极点放大器，每级 $|A_M|=10$、$f_H=2\,\mathrm{MHz}$。求总中频增益（dB）、总带宽与总 GBW，并与单级比较。

??? note "解答"
    总增益 $|A_M|=10^3=60\,\mathrm{dB}$。由定理 4.1，

    $$f_H=2\,\mathrm{MHz}\times\sqrt{2^{1/3}-1}=2\times0.5098\approx1.02\,\mathrm{MHz}.$$

    总 GBW $=1000\times1.02\,\mathrm{MHz}\approx1.02\,\mathrm{GHz}$；单级 GBW 为 $10\times2\,\mathrm{MHz}=20\,\mathrm{MHz}$，前者是后者的 $51$ 倍。$\square$

## 5. 频带的扩展

扩展带宽的基本思路都是“削弱限制带宽的那个电容的作用”，常见手段有四类：

1. **负反馈**：以牺牲增益换取带宽。深度负反馈下 GBW 不变，增益降为 $1/(1+AF)$，带宽扩大 $1+AF$ 倍（见 [反馈放大电路](feedback.md)）。
2. **减小密勒效应**：采用共射-共基级联或共集-共射组合，使 $C_\mu$ 不再跨接在增益为 $-|A_M|$ 的节点之间。
3. **选用高频器件**：提高 $f_T$，直接减小 $C_\pi$ 与 $r_{bb'}$ 的影响。
4. **降低节点电阻**：减小 $R_c$ 与负载电阻，极点频率升高，但增益同比下降——这正是定理 3.1 的另一种说法。

## 例题

!!! example "例 6.1（由波特图读参数）"
    某放大器的幅频特性：$f<10\,\mathrm{Hz}$ 时以 $+20\,\mathrm{dB/dec}$ 上升，$10\,\mathrm{Hz}\sim100\,\mathrm{kHz}$ 平坦于 $40\,\mathrm{dB}$，之后以 $-20\,\mathrm{dB/dec}$ 下降。求 $f_L$、$f_H$、$A_M$、$BW$ 与 GBW。

??? note "解答"
    低频段斜率为 $+20\,\mathrm{dB/dec}$，说明只有一个下限极点，故 $f_L=10\,\mathrm{Hz}$；中频平台为 $40\,\mathrm{dB}$，故 $A_M=10^{40/20}=100$；高频段斜率为 $-20\,\mathrm{dB/dec}$，说明只有一个上限极点，故 $f_H=100\,\mathrm{kHz}$。

    $$BW=f_H-f_L\approx100\,\mathrm{kHz},\qquad GBW=|A_M|f_H=10\,\mathrm{MHz}.$$

    若在 $10\,\mathrm{kHz}$ 处测得增益已比中频低 $3\,\mathrm{dB}$，则说明该处还有极点，斜率为 $-40\,\mathrm{dB/dec}$，需按定理 4.1 重新核算。$\square$

## 习题

1. 某放大器 $|A_M|=60\,\mathrm{dB}$、$f_L=20\,\mathrm{Hz}$、$f_H=500\,\mathrm{kHz}$，求通频带与 GBW。
2. 放大器的三个极点分别位于 $10^4\,\mathrm{Hz}$、$10^5\,\mathrm{Hz}$、$10^6\,\mathrm{Hz}$。写出幅频特性在各频段的渐近线斜率，并求 $f=10^5\,\mathrm{Hz}$ 处的相移。
3. 某共射放大器 $C_\pi=80\,\mathrm{pF}$、$C_\mu=2\,\mathrm{pF}$、$A_M=-60$，输入端等效电阻 $R=2\,\mathrm{k\Omega}$，求输入等效电容与 $f_H$。
4. 已知某共射放大器 $|A_M|=200$、$f_H=20\,\mathrm{kHz}$。用负反馈把带宽扩展到 $200\,\mathrm{kHz}$，反馈系数 $F$ 应为多少？闭环增益为多少？

??? note "习题答案"
    **1.** $BW\approx f_H=500\,\mathrm{kHz}$，$GBW=10^3\times5\times10^5\,\mathrm{Hz}=500\,\mathrm{MHz}$。若改为三级相同放大器级联、每级 $|A_M|=20\,\mathrm{dB}$、$f_H=5\,\mathrm{MHz}$，则总增益仍为 $60\,\mathrm{dB}$，总带宽为 $0.5098\times5\,\mathrm{MHz}\approx2.55\,\mathrm{MHz}$，总 GBW 达 $2.55\,\mathrm{GHz}$，远高于单级方案。

    **2.** $f<10^4\,\mathrm{Hz}$ 为 $0$；$10^4\sim10^5\,\mathrm{Hz}$ 为 $-20\,\mathrm{dB/dec}$；$10^5\sim10^6\,\mathrm{Hz}$ 为 $-40\,\mathrm{dB/dec}$；$f>10^6\,\mathrm{Hz}$ 为 $-60\,\mathrm{dB/dec}$。相移为各极点贡献之和：

    $$\varphi=-\arctan\frac{10^5}{10^4}-\arctan1-\arctan0.1\approx-84.3^\circ-45^\circ-5.7^\circ=-135^\circ.$$

    **3.** 由定理 2.2，$C_{in}=C_\pi+(1+|A_M|)C_\mu=80+61\times2=202\,\mathrm{pF}$，故

    $$f_H=\frac{1}{2\pi\times2\times10^3\times202\times10^{-12}}\approx3.94\times10^5\,\mathrm{Hz}\approx394\,\mathrm{kHz}.$$

    **4.** 深度负反馈下 $f_{Hf}=(1+AF)f_H$，故 $1+AF=10$，$F=(10-1)/200=0.045$；闭环增益 $A_f=200/10=20$。

## 相关页面

- 先修：[基本放大电路](amplifier-basics.md)、[双极型晶体管](bjt.md)
- 后续：[反馈放大电路](feedback.md)、[运算放大电路](opamp.md)、[信号产生电路](oscillators.md)
- 器件对照：[场效应管](mosfet.md)，MOS 管的高频模型同样由栅源、栅漏电容主导
- 采样视角：[数模与模数转换](../digital/adc-dac.md)，采样定理与抗混叠滤波器的带宽约束

## 教材出处

教材：*电子技术基础·模拟部分*（康华光、张林 主编，第 7 版，高等教育出版社），第 5 章“频率响应与多级放大”；本页所据 PDF 为扫描版、无文本层，故只按章号引用，不标页码。
