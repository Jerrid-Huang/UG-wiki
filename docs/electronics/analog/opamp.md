# 运算放大电路

运算放大器（operational amplifier，运放）是模拟电路的核心器件：它把极高的开环增益封在一个三端元件里，只要外加少量电阻电容构成负反馈，就能实现比例、加减、积分、微分、滤波、比较等几乎全部模拟信号处理功能。本页从理想模型与“虚短虚断”出发，依次讨论线性运算电路、有源滤波电路与非线性比较器电路。

!!! tip "前置与后续"
    前置：[基本放大电路](amplifier-basics.md) 的增益与输入、输出电阻，[反馈放大电路](feedback.md) 的负反馈与深度负反馈计算。后续：[集成运放内部电路](integrated-opamp.md) 把理想模型落到实际器件，[有源滤波电路](active-filters.md) 展开第 3 节的滤波器专题，[仪用放大与运放误差](opamp-errors.md) 展开第 2.4 节的仪用放大与误差分析，[信号产生电路](oscillators.md) 用运放构成方波、三角波发生器，[功率放大与直流稳压电源](power-supply.md) 用运放构成串联稳压的误差放大级。

## 1. 理想运算放大器与两条黄金法则

### 1.1 理想化模型

!!! abstract "定义 1.1（理想运算放大器）"
    理想运放是一个双端输入、单端输出的电压放大器，其**开环差模电压增益** $A_{od}\to\infty$、**差模输入电阻** $R_{id}\to\infty$、**输出电阻** $R_o\to0$、**共模抑制比** $\mathrm{CMRR}\to\infty$，且带宽无限、无失调与温漂。

    同相端（$+$）与反相端（$-$）对地的电压分别为 $v_+$、$v_-$，输出 $v_o=A_{od}(v_+-v_-)$。理想化只保留一个事实：**开环增益大到可以认为无穷**。

把增益理想化为无穷，是运放分析的全部技巧所在：它使“输出有限”这一条件反过来约束输入，从而得到不依赖具体增益的电路关系。实际运放 $A_{od}$ 约 $10^5\sim10^7$（$100\sim140\,\mathrm{dB}$），只要输出不饱和，理想化带来的误差通常在 $10^{-3}$ 以下。

### 1.2 虚短与虚断

!!! abstract "定理 1.1（虚短与虚断）"
    若运放工作在线性区（输出未饱和）且电路中存在**负反馈**，则两输入端近似等电位

    $$v_+\approx v_-,\qquad i_+\approx i_-\approx0.$$

    前式称为**虚短**（virtual short），后式称为**虚断**（virtual open）。

??? note "证明"
    **要证**：运放线性工作且有负反馈时，$v_+\approx v_-$ 且 $i_+\approx i_-\approx0$。

    由 $v_o=A_{od}(v_+-v_-)$ 得 $v_+-v_-=v_o/A_{od}$。线性工作时 $|v_o|\le V_{om}$（$V_{om}$ 为输出饱和电压，约 $10\,\mathrm{V}$），而 $A_{od}\ge10^5$，故

    $$|v_+-v_-|\le\frac{10}{10^5}=10^{-4}\,\mathrm{V}=0.1\,\mathrm{mV},$$

    相对于伏特级的信号可以忽略，即 $v_+\approx v_-$。又因 $R_{id}\to\infty$，输入端电流 $i_+=i_-=v_{id}/R_{id}\to0$，即虚断。$\square$

必须强调两条前提：**负反馈**与**未饱和**。开环工作的比较器没有负反馈，$v_+\ne v_-$，只有虚断成立；一旦输出饱和，虚短也随之失效。这是初学者最容易出错的地方。

### 1.3 实际运放的主要参数

实际运放偏离理想之处，最终都表现为直流误差、交流误差或大信号限制三类：

- **输入失调电压** $V_{IO}$（典型 $1\sim5\,\mathrm{mV}$）：使输出为零所需在输入端补加的直流电压，被闭环增益放大后成为输出直流误差；
- **输入偏置电流** $I_{IB}$（典型 $\mathrm{nA}\sim\mathrm{\mu A}$ 级）：流过反馈电阻产生附加失调；
- **有限开环增益** $A_{od}$：使闭环增益略小于理想值，相对误差约为 $1/(1+A_{od}F)$；
- **增益带宽积** $GBW$：闭环带宽 $f_H=GBW/A_f$，增益越高带宽越窄；
- **摆率** $SR=\max|\mathrm{d}v_o/\mathrm{d}t|$（典型 $0.5\sim10\,\mathrm{V/\mu s}$）：限制大信号下的最高工作频率，输出幅度为 $V_{om}$ 的正弦波要求 $f\le SR/(2\pi V_{om})$。

!!! example "例 1.1（实际参数引起的误差）"
    用 $A_{od}=10^5$、$V_{IO}=2\,\mathrm{mV}$ 的运放构成同相放大器，要求闭环增益 $100$。求实际增益、相对误差与输出端的直流失调。

??? note "解答"
    同相放大器反馈系数 $F=R_1/(R_1+R_f)=1/100=0.01$，反馈深度 $1+A_{od}F=1+10^5\times0.01=1001$。实际增益

    $$A_f=\frac{A_{od}}{1+A_{od}F}=\frac{10^5}{1001}\approx99.90,$$

    相对误差约 $0.1\%$。输出直流失调为 $V_{IO}\times A_f=2\,\mathrm{mV}\times100=200\,\mathrm{mV}$——这比增益误差严重得多，所以精密直流放大必须选低失调运放或加调零电路。$\square$

## 2. 线性运算电路

### 2.1 比例运算

!!! abstract "定理 2.1（反相与同相比例运算）"
    **反相比例**：输入经 $R_1$ 接反相端，$R_f$ 接在输出与反相端之间，同相端接地，则

    $$v_o=-\frac{R_f}{R_1}v_i,\qquad R_{if}=R_1.$$

    **同相比例**：输入直接接同相端，反相端经 $R_1$ 接地、经 $R_f$ 接输出，则

    $$v_o=\left(1+\frac{R_f}{R_1}\right)v_i,\qquad R_{if}\to\infty.$$

??? note "证明"
    **要证**：反相比例 $v_o=-\dfrac{R_f}{R_1}v_i$、$R_{if}=R_1$；同相比例 $v_o=\left(1+\dfrac{R_f}{R_1}\right)v_i$、$R_{if}\to\infty$。

    反相：同相端接地，由虚短 $v_-=v_+=0$，反相端是**虚地**。对反相端节点列 KCL（虚断，流入运放的电流为零）：

    $$\frac{v_i-0}{R_1}+\frac{v_o-0}{R_f}=0\ \Longrightarrow\ v_o=-\frac{R_f}{R_1}v_i.$$

    输入电流 $i_i=v_i/R_1$，故 $R_{if}=v_i/i_i=R_1$。

    同相：$v_+=v_i$，由虚短 $v_-=v_i$。对反相端节点列 KCL：

    $$\frac{0-v_i}{R_1}+\frac{v_o-v_i}{R_f}=0\ \Longrightarrow\ v_o=\left(1+\frac{R_f}{R_1}\right)v_i.$$

    输入信号直接加在运放同相端，$R_{if}\to\infty$。$\square$

反相结构牺牲了输入电阻却换来虚地，便于做加法与电流-电压转换；同相结构输入电阻高，但共模电压等于输入信号，对共模抑制要求更高。当 $R_f=0$ 或 $R_1\to\infty$ 时同相比例退化为**电压跟随器** $v_o=v_i$，常用作缓冲级。

### 2.2 加法与减法

!!! abstract "定理 2.2（加法与减法运算）"
    **反相加法**：各路输入经 $R_1,\dots,R_n$ 接虚地，公共反馈电阻 $R_f$，则

    $$v_o=-R_f\sum_{k=1}^{n}\frac{v_{ik}}{R_k}.$$

    **差分减法**：$v_{i1}$ 经 $R_1$ 接反相端、$R_f$ 接输出；$v_{i2}$ 经 $R_2$ 接同相端、$R_3$ 接地。当 $R_1=R_2$、$R_f=R_3$ 时

    $$v_o=\frac{R_f}{R_1}(v_{i2}-v_{i1}).$$

??? note "证明"
    **要证**：反相加法 $v_o=-R_f\sum_{k=1}^{n}\dfrac{v_{ik}}{R_k}$；当 $R_1=R_2$、$R_f=R_3$ 时，差分减法 $v_o=\dfrac{R_f}{R_1}(v_{i2}-v_{i1})$。

    加法：反相端为虚地 $v_-=0$，由虚断，各支路电流之和为零：

    $$\sum_{k=1}^{n}\frac{v_{ik}}{R_k}+\frac{v_o}{R_f}=0\ \Longrightarrow\ v_o=-R_f\sum_{k=1}^{n}\frac{v_{ik}}{R_k}.$$

    减法：同相端由 $R_2,R_3$ 分压，$v_+=v_{i2}\dfrac{R_3}{R_2+R_3}$；由虚短 $v_-=v_+$。对反相端列 KCL：

    $$\frac{v_{i1}-v_-}{R_1}+\frac{v_o-v_-}{R_f}=0.$$

    代入 $R_1=R_2$、$R_f=R_3$ 及 $v_-=v_{i2}\dfrac{R_f}{R_1+R_f}$，整理得 $v_o=\dfrac{R_f}{R_1}(v_{i2}-v_{i1})$。$\square$

减法电路的精度取决于四个电阻的匹配。把 $R_3$ 换成可调电阻即可调零，但任何失配都会把共模输入转成差模输出，这是下一例的主题。

!!! example "例 2.1（电阻失配限制共模抑制比）"
    差分减法电路取 $R_1=R_2=10\,\mathrm{k\Omega}$、$R_f=100\,\mathrm{k\Omega}$，但 $R_3$ 误用为 $101\,\mathrm{k\Omega}$。输入 $v_{i1}=1\,\mathrm{V}$、$v_{i2}=1.1\,\mathrm{V}$。求实际输出与共模抑制比。

??? note "解答"
    同相端电压 $v_+=1.1\times\dfrac{101}{10+101}=1.0009\,\mathrm{V}$，由叠加得

    $$v_o=\left(1+\frac{100}{10}\right)v_+-\frac{100}{10}v_{i1}=11\times1.0009-10=1.0099\,\mathrm{V}.$$

    理想输出应为 $1.000\,\mathrm{V}$，误差约 $1\%$。输入共模电压 $v_{ic}=1.05\,\mathrm{V}$、差模电压 $v_{id}=0.1\,\mathrm{V}$，差模增益 $10$，共模增益 $A_{cm}=11\times\dfrac{101}{111}-10\approx0.0090$，故

    $$\mathrm{CMRR}=\frac{|A_d|}{|A_{cm}|}\approx\frac{10}{0.0090}\approx1110\approx61\,\mathrm{dB}.$$

    仅 $1\%$ 的电阻失配就把共模抑制比压到 $60\,\mathrm{dB}$，说明分立电阻做不出高精度差分放大。$\square$

### 2.3 积分与微分

!!! abstract "定理 2.3（积分与微分运算）"
    **积分器**：输入经 $R$ 接虚地，电容 $C$ 接在输出与反相端之间，则

    $$v_o(t)=-\frac{1}{RC}\int_0^{t}v_i(\tau)\,\mathrm{d}\tau+v_o(0).$$

    **微分器**：电容 $C$ 接在输入端与虚地之间，电阻 $R$ 作为反馈元件，则

    $$v_o(t)=-RC\,\frac{\mathrm{d}v_i(t)}{\mathrm{d}t}.$$

??? note "证明"
    **要证**：积分器 $v_o(t)=-\dfrac{1}{RC}\int_0^{t}v_i(\tau)\,\mathrm{d}\tau+v_o(0)$，微分器 $v_o(t)=-RC\dfrac{\mathrm{d}v_i(t)}{\mathrm{d}t}$。

    积分器：反相端虚地 $v_-=0$，故 $i_R=v_i/R$。由虚断，$i_R$ 全部流入电容，$i_C=i_R$。电容两端电压为 $v_--v_o=-v_o$，故

    $$i_C=C\frac{\mathrm{d}(-v_o)}{\mathrm{d}t}=\frac{v_i}{R}\ \Longrightarrow\ \frac{\mathrm{d}v_o}{\mathrm{d}t}=-\frac{v_i}{RC}.$$

    两边从 $0$ 到 $t$ 积分即得 $v_o(t)=-\dfrac{1}{RC}\int_0^{t}v_i(\tau)\,\mathrm{d}\tau+v_o(0)$。微分器与此对偶：$i_C=C\dfrac{\mathrm{d}v_i}{\mathrm{d}t}$ 全部流过 $R$，$v_o=-i_C R=-RC\dfrac{\mathrm{d}v_i}{\mathrm{d}t}$。$\square$

积分器把方波变成三角波、把阶跃变成斜坡，是模拟计算与波形发生的基础；微分器对高频噪声极其敏感，实际电路中常在输入串入小电阻以限制高频增益。

### 2.4 仪用放大器

把三个运放组合起来可得到**仪用放大器**（instrumentation amplifier）：前级两个同相放大器分别放大 $v_{i1}$、$v_{i2}$，共用一只增益电阻 $R_G$，后级一个差分电路抑制共模。其总增益为

$$A_u=\left(1+\frac{2R_1}{R_G}\right)\frac{R_3}{R_2},$$

输入电阻极高（同相端输入），共模抑制比由后级电阻匹配决定，广泛用于传感器微弱信号放大与心电图机前端。这一结构的完整推导、CMRR 计算与失调误差分析见 [仪用放大与运放误差](opamp-errors.md)。

## 3. 有源滤波电路

本节只保留与运算电路直接相关的一阶、二阶结论；滤波器分类、逼近类型、状态变量滤波器与设计步骤见 [有源滤波电路](active-filters.md)。

### 3.1 一阶有源滤波

!!! abstract "定理 3.1（一阶有源低通与高通）"
    把 $RC$ 低通网络接在同相比例放大器的输入端，得到**一阶有源低通**：

    $$A_u(jf)=\frac{A_{up}}{1+jf/f_0},\qquad A_{up}=1+\frac{R_f}{R_1},\qquad f_0=\frac{1}{2\pi RC}.$$

    把 $R$ 与 $C$ 位置互换，得到**一阶有源高通**：$A_u(jf)=\dfrac{A_{up}\,jf/f_0}{1+jf/f_0}$，$f_0$ 定义同上。

??? note "证明"
    **要证**：一阶有源低通 $A_u(jf)=\dfrac{A_{up}}{1+jf/f_0}$、一阶有源高通 $A_u(jf)=\dfrac{A_{up}\,jf/f_0}{1+jf/f_0}$，其中 $A_{up}=1+\dfrac{R_f}{R_1}$、$f_0=\dfrac{1}{2\pi RC}$。

    低通：同相端接在 $RC$ 低通的分压点上，$v_+=\dfrac{1/(j\omega C)}{R+1/(j\omega C)}v_i=\dfrac{v_i}{1+j\omega RC}$。同相放大器增益 $A_{up}=1+R_f/R_1$，故

    $$A_u=\frac{v_o}{v_i}=A_{up}\cdot\frac{1}{1+j\omega RC}=\frac{A_{up}}{1+jf/f_0}.$$

    高通：把 $R$ 与 $C$ 互换，分压比变为 $\dfrac{R}{R+1/(j\omega C)}=\dfrac{j\omega RC}{1+j\omega RC}$，于是 $A_u(jf)=A_{up}\cdot\dfrac{jf/f_0}{1+jf/f_0}=\dfrac{A_{up}\,jf/f_0}{1+jf/f_0}$。$\square$

### 3.2 二阶有源滤波与品质因数

!!! abstract "定理 3.2（二阶低通的幅频特性与品质因数）"
    二阶有源低通可写成标准形式

    $$A_u(jf)=\frac{A_{up}}{1+j\dfrac{1}{Q}\dfrac{f}{f_0}-\left(\dfrac{f}{f_0}\right)^2},$$

    其中 $f_0$ 为特征频率、$Q$ 为**品质因数**（quality factor）。当 $Q>1/\sqrt2$ 时幅频特性出现峰值，峰值位于 $f_m=f_0\sqrt{1-1/(2Q^2)}$，峰值为 $A_{up}Q/\sqrt{1-1/(4Q^2)}$；$Q=1/\sqrt2$ 时为**最大平坦**（Butterworth）响应。

??? note "证明"
    **要证**：$Q>1/\sqrt2$ 时二阶低通的幅频特性出现峰值，峰值位于 $f_m=f_0\sqrt{1-1/(2Q^2)}$，峰值为 $A_{up}Q/\sqrt{1-1/(4Q^2)}$。

    记 $u=(f/f_0)^2$，则

    $$|A_u|^2=\frac{A_{up}^2}{(1-u)^2+u/Q^2}.$$

    分母对 $u$ 求导并令其为零：$\dfrac{\mathrm{d}}{\mathrm{d}u}\left[(1-u)^2+\dfrac{u}{Q^2}\right]=-2(1-u)+\dfrac{1}{Q^2}=0$，得 $u=1-\dfrac{1}{2Q^2}$，要求 $Q>1/\sqrt2$ 才有 $u>0$。

    把 $u$ 代回分母，得最小值 $\dfrac{1}{Q^2}\left(1-\dfrac{1}{4Q^2}\right)$，故峰值 $|A_u|_{max}=\dfrac{A_{up}Q}{\sqrt{1-1/(4Q^2)}}$。$Q=1/\sqrt2$ 时 $u=0$，峰值出现在直流处，即幅频最平坦。$\square$

由同相端输入的 **Sallen-Key** 二阶电路（两节 $RC$ 取相同元件）恰好给出 $f_0=1/(2\pi RC)$、$Q=1/(3-A_{up})$。令 $Q=1/\sqrt2$ 可解出 Butterworth 条件 $A_{up}=3-\sqrt2\approx1.586$，即闭环增益只能取 $1.586$；要更大的通带增益，须改用多级或其它拓扑。这正是“有源滤波器的增益与 $Q$ 互相牵制”的典型表现。

## 4. 电压比较器与非线性应用

### 4.1 过零比较器与限幅

比较器让运放**开环或正反馈**工作，输出只有高、低两态（$\pm U_{om}$，$U_{om}$ 略低于电源电压）。**过零比较器**把同相端接地、输入接反相端：$v_i>0$ 时 $v_o=-U_{om}$，$v_i<0$ 时 $v_o=+U_{om}$，输出在过零点跳变。

实际比较器常在输出端加双向稳压管限幅，把 $\pm U_{om}$ 钳位到 $\pm U_Z$，以便与后级逻辑电平匹配；输入端的二极管则用于保护运放，防止差模电压过大。

### 4.2 滞回比较器

单限比较器在输入接近阈值时会因噪声反复翻转。引入**正反馈**可把阈值分成两个，形成**滞回比较器**（Schmitt trigger）。

!!! abstract "定理 4.1（反相滞回比较器的阈值）"
    输入 $v_i$ 经 $R$ 接反相端；同相端经 $R_1$ 接输出、经 $R_2$ 接地。则同相端电压为

    $$v_+=\frac{R_2}{R_1+R_2}v_o,$$

    两个阈值（**上门限**与**下门限**）为

    $$U_{T+}=+\frac{R_2}{R_1+R_2}U_{om},\qquad U_{T-}=-\frac{R_2}{R_1+R_2}U_{om},$$

    回差（滞回宽度）$\Delta U=U_{T+}-U_{T-}=\dfrac{2R_2}{R_1+R_2}U_{om}$。

??? note "证明"
    **要证**：反相滞回比较器的上门限 $U_{T+}=\dfrac{R_2}{R_1+R_2}U_{om}$、下门限 $U_{T-}=-\dfrac{R_2}{R_1+R_2}U_{om}$，回差 $\Delta U=\dfrac{2R_2}{R_1+R_2}U_{om}$。

    运放输出只有两态。设 $v_o=+U_{om}$，由分压 $v_+=+\dfrac{R_2}{R_1+R_2}U_{om}$。输入 $v_i$ 从负向正增大，当 $v_i$ 略超过 $v_+$ 时反相端高于同相端，输出翻转为 $-U_{om}$，此即上门限 $U_{T+}$。

    翻转后 $v_o=-U_{om}$，同相端变为 $-\dfrac{R_2}{R_1+R_2}U_{om}$。$v_i$ 必须降到该值以下才能再次翻转，此即下门限 $U_{T-}$。两阈值之差即回差 $\Delta U=U_{T+}-U_{T-}=\dfrac{2R_2}{R_1+R_2}U_{om}$。$\square$

回差提高了抗噪能力，但也带来“阈值滞后”——输入缓慢变化时输出跳变点与理论值有偏差。回差越小越灵敏，越大越抗噪，需按噪声幅度折中选取。

### 4.3 窗口比较器与精密整流

把两个单限比较器的输出用二极管或门组合，可构成**窗口比较器**：输入落在 $[U_1,U_2]$ 之内时输出一种电平，之外时输出另一种电平，用于电压监测与越限报警。

把二极管放进运放的负反馈回路，可消除二极管的正向压降，构成**精密整流**（precision rectifier）：运放把二极管导通所需的压降“补”回来，使 $0.1\,\mathrm{V}$ 级的信号也能被理想整流。这是运放非线性应用中最实用的一类电路。

## 例题

!!! example "例 5.1（积分器把方波变为三角波）"
    积分器 $R=10\,\mathrm{k\Omega}$、$C=0.01\,\mathrm{\mu F}$，输入为 $\pm1\,\mathrm{V}$、频率 $1\,\mathrm{kHz}$ 的方波。求输出三角波的峰值与频率，并核算运放是否可能饱和。

??? note "解答"
    时间常数 $RC=10^4\times10^{-8}=10^{-4}\,\mathrm{s}$。半周期 $T/2=0.5\,\mathrm{ms}$ 内输入恒定，输出线性变化：

    $$\Delta v_o=\frac{|v_i|}{RC}\cdot\frac{T}{2}=\frac{1}{10^{-4}}\times5\times10^{-4}=5\,\mathrm{V}.$$

    故三角波峰峰值为 $5\,\mathrm{V}$、频率与输入相同（$1\,\mathrm{kHz}$）。若运放用 $\pm15\,\mathrm{V}$ 电源，$5\,\mathrm{V}$ 的峰峰值（即 $\pm2.5\,\mathrm{V}$）是安全的；若输入改为 $\pm10\,\mathrm{V}$，峰峰值将达 $50\,\mathrm{V}$（即 $\pm25\,\mathrm{V}$），远超电源电压，运放必然进入饱和而削顶。$\square$

!!! example "例 5.2（滞回比较器的设计）"
    要求滞回比较器的上门限 $U_{T+}=1\,\mathrm{V}$、下门限 $U_{T-}=-1\,\mathrm{V}$，运放输出饱和电压 $U_{om}=12\,\mathrm{V}$。取 $R_2=10\,\mathrm{k\Omega}$，求 $R_1$ 与回差。

??? note "解答"
    由定理 4.1，$U_{T+}=\dfrac{R_2}{R_1+R_2}U_{om}=1\,\mathrm{V}$，即

    $$\frac{10}{R_1+10}\times12=1\ \Longrightarrow\ R_1+10=120\ \Longrightarrow\ R_1=110\,\mathrm{k\Omega}.$$

    回差 $\Delta U=2U_{T+}=2\,\mathrm{V}$。若噪声峰峰值约 $0.5\,\mathrm{V}$，该回差足以抑制误翻转；若噪声更大，可减小 $R_2$ 以加宽回差。$\square$

## 习题

1. 反相比例放大器取 $R_1=20\,\mathrm{k\Omega}$、$R_f=200\,\mathrm{k\Omega}$，输入 $v_i=-0.5\,\mathrm{V}$。求输出与输入电阻；若运放 $A_{od}=2\times10^5$，估算闭环增益的相对误差。
2. 反相加法器的 $R_f=100\,\mathrm{k\Omega}$，三路输入分别为 $v_{i1}=1\,\mathrm{V}$（$R_1=10\,\mathrm{k\Omega}$）、$v_{i2}=0.5\,\mathrm{V}$（$R_2=20\,\mathrm{k\Omega}$）、$v_{i3}=-0.2\,\mathrm{V}$（$R_3=50\,\mathrm{k\Omega}$）。求输出。
3. 一阶有源低通取 $R=10\,\mathrm{k\Omega}$、$C=0.01\,\mathrm{\mu F}$、$A_{up}=10$。求 $f_0$、$f=f_0$ 处的增益（dB）与相移、$f=10f_0$ 处的增益。
4. 某滞回比较器 $R_1=100\,\mathrm{k\Omega}$、$R_2=10\,\mathrm{k\Omega}$、$U_{om}=\pm12\,\mathrm{V}$。求上、下门限与回差；若输入是幅度 $3\,\mathrm{V}$ 的正弦波，画出输出波形要点。

??? note "习题答案"
    **1.** $v_o=-\dfrac{200}{20}\times(-0.5)=5\,\mathrm{V}$，$R_{if}=R_1=20\,\mathrm{k\Omega}$。反馈系数 $F=\dfrac{R_1}{R_1+R_f}=\dfrac{20}{220}\approx0.0909$，相对误差约 $\dfrac{1}{1+A_{od}F}=\dfrac{1}{1+2\times10^5\times0.0909}\approx0.0055\%$。

    **2.** $v_o=-100\left(\dfrac{1}{10}+\dfrac{0.5}{20}+\dfrac{-0.2}{50}\right)=-100\times(0.1+0.025-0.004)=-12.1\,\mathrm{V}$（电阻以 $\mathrm{k\Omega}$ 计、电流以 $\mathrm{mA}$ 计，$\mathrm{k\Omega}\cdot\mathrm{mA}=\mathrm{V}$）。已接近 $\pm12\,\mathrm{V}$ 的饱和边界，实际输出会被削顶，应减小 $R_f$。

    **3.** $f_0=\dfrac{1}{2\pi\times10^4\times10^{-8}}\approx1592\,\mathrm{Hz}$；$f=f_0$ 时 $|A_u|=10/\sqrt2\approx7.07$（即 $17\,\mathrm{dB}$，比中频低 $3\,\mathrm{dB}$），相移 $-45^\circ$；$f=10f_0$ 时 $|A_u|\approx10/\sqrt{101}\approx1$（约 $0\,\mathrm{dB}$），相移约 $-84^\circ$。

    **4.** $U_{T+}=\dfrac{10}{110}\times12\approx1.09\,\mathrm{V}$，$U_{T-}\approx-1.09\,\mathrm{V}$，回差 $\approx2.18\,\mathrm{V}$。幅度 $3\,\mathrm{V}$ 的正弦波每周期两次越过门限，输出为近似方波，但跳变点分别推迟到 $+1.09\,\mathrm{V}$ 上升沿与 $-1.09\,\mathrm{V}$ 下降沿，占空比略小于 $50\%$。

## 相关页面

- 先修：[基本放大电路](amplifier-basics.md)、[反馈放大电路](feedback.md)
- 后续：[集成运放内部电路](integrated-opamp.md)、[集成运放应用电路](opamp-applications.md)、[模拟乘法器](analog-multiplier.md)、[仪用放大与运放误差](opamp-errors.md)、[有源滤波电路](active-filters.md)、[频率补偿与稳定性](opamp-compensation.md)
- 应用延伸：[信号产生电路](oscillators.md)（文氏桥、方波与三角波发生器均由运放构成）、[功率放大与直流稳压电源](power-supply.md)（稳压电路中的误差放大器）
- 频率视角：[频率响应与多级放大](frequency-response.md)（运放的 $GBW$ 与主极点）、[数模与模数转换](../digital/adc-dac.md)（采样保持与比较器在 ADC 中的作用）
- 器件基础：[双极型晶体管](bjt.md)、[场效应管](mosfet.md)（运放输入级的差分对）
