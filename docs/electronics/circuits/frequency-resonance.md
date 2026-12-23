# 频率响应与谐振

电阻网络没有频率选择性，一旦电路含有储能元件，同一网络的幅值与相位就随激励频率改变，而谐振正是这种依赖最剧烈的点。本页先把网络函数 $H(s)$ 沿虚轴取值得到频率响应与对数频率特性，再用串联、并联 RLC 引入固有角频率、品质因数与通频带，最后用二阶低通、四种二阶响应与 Sallen–Key 有源低通说明谐振峰的来源。全页限于集总、线性、时不变网络；稳态频率响应要求网络极点全在开左半平面。

!!! tip "前置与后续"
    前置：[正弦稳态与相量法](ac-phasors.md)（阻抗、导纳与交流功率）、[动态电路的 s 域分析](s-domain.md)（网络函数 $H(s)$ 与零极点）。
    后续：[二端口网络](two-port.md)（把滤波网络当作端口）、[信号产生电路](../analog/oscillators.md)（用选频网络产生正弦）。

## 1. 网络函数与频率响应

s 域里的 $H(s)$ 是复频域中的代数对象；令 $s=\mathrm{j}\omega$，它就成为频率的函数。本节先定下幅频、相频与 dB 记号，再给出 Bode 图渐近斜率的规则。

!!! abstract "定义 1.1（网络函数与频率响应）"
    对线性、时不变、零状态的单输入单输出网络，设激励 $x(t)$、响应 $y(t)$ 的拉普拉斯变换分别为 $X(s)$、$Y(s)$，定义**网络函数**（network function）

    $$H(s)=\frac{Y(s)}{X(s)}=\frac{N(s)}{D(s)},$$

    其中分子 $N$ 的根为零点（zero）、分母 $D$ 的根为极点（pole）。若全部极点都在开左半平面，令 $s=\mathrm{j}\omega$ 得稳态**频率响应**（frequency response）$H(\mathrm{j}\omega)$：$|H(\mathrm{j}\omega)|$ 为**幅频特性**，$\angle H(\mathrm{j}\omega)$ 为**相频特性**（以度为单位）。工程上记

    $$A(\omega)=20\lg|H(\mathrm{j}\omega)|\ \mathrm{dB},\qquad \varphi(\omega)=\angle H(\mathrm{j}\omega),$$

    以 $\lg\omega$ 为横轴、$A(\omega)$ 与 $\varphi(\omega)$ 为纵轴的图称 **Bode 图**（Bode plot）。

!!! abstract "定理 1.1（Bode 幅频的渐近斜率）"
    设 $H(s)=K\dfrac{\prod_{k=1}^{m}(s-z_k)}{\prod_{j=1}^{n}(s-p_j)}$，零极点均计重数。当 $\omega$ 远大于所有 $|z_k|$、$|p_j|$ 时，Bode 幅频渐近线的斜率为

    $$20(m-n)\ \mathrm{dB/dec}.$$

??? note "证明"
    **要证**：高频段 $A(\omega)$ 对 $\lg\omega$ 的斜率为 $20(m-n)\ \mathrm{dB/dec}$。

    **已知**：$H(s)=K\prod_{k=1}^{m}(s-z_k)\big/\prod_{j=1}^{n}(s-p_j)$，$s=\mathrm{j}\omega$。

    **第一步（取模）**：$|H(\mathrm{j}\omega)|=|K|\prod_k|\mathrm{j}\omega-z_k|\big/\prod_j|\mathrm{j}\omega-p_j|$。

    **第二步（高频近似）**：$\omega\gg|z_k|,|p_j|$ 时每个因子的模都近似为 $\omega$，故 $|H(\mathrm{j}\omega)|\approx|K|\omega^{m-n}$。

    **第三步（换成 dB）**：$A(\omega)\approx20\lg|K|+20(m-n)\lg\omega$，对 $\lg\omega$ 的斜率即 $20(m-n)\ \mathrm{dB/dec}$。

    **结论**：高频斜率由零极点个数差记账，每出现一个零点斜率升 $20\ \mathrm{dB/dec}$、一个极点使其降 $20\ \mathrm{dB/dec}$。$\square$

以一阶低通 $H(s)=1/(1+s/\omega_c)$ 为例，$\omega_c$ 为转折频率，精确幅频为 $1/\sqrt{1+(\omega/\omega_c)^2}$：在 $\omega=\omega_c$ 处比渐近线低约 $3\ \mathrm{dB}$，这就是 $-3\ \mathrm{dB}$ 点的来源；每经过一个一阶极点，渐近斜率再减 $20\ \mathrm{dB/dec}$。

## 2. 串联谐振与并联谐振

串联 RLC 中感抗随频率升高、容抗随频率降低，二者总在某个频率相等，使阻抗呈纯阻；并联 RLC 的导纳也有同样的零虚部点。本节先解串联，再用对偶得到并联，并给出二者共有的品质因数与通频带。

!!! abstract "定理 2.1（串联谐振、品质因数与通频带）"
    设 $R$、$L$、$C$ 串联，由正弦电压源激励，取回路电流与源电压为关联参考方向，记源电压、电流的有效值分别为 $U_s$、$I$，并记 $\omega_0=1/\sqrt{LC}$。当 $\omega=\omega_0$ 时 $Z=R$ 为最小纯电阻，称**串联谐振**（series resonance），电流最大；定义**品质因数**（quality factor）

    $$Q=\frac{\omega_0L}{R}=\frac{1}{\omega_0CR}=\frac1R\sqrt{\frac LC},$$

    则电流的 $-3\ \mathrm{dB}$ 通频带（角频率）为 $\Delta\omega=\omega_0/Q$，且谐振时 $U_L=U_C=QU_s$。

??? note "证明"
    **要证**：半功率频率之差为 $\Delta\omega=\omega_0/Q$，且谐振时 $U_L=U_C=QU_s$。

    **已知**：$Z=R+\mathrm{j}X$，$X=\omega L-1/(\omega C)$，$\omega_0^2=1/(LC)$，$Q=\omega_0L/R$。

    **第一步（半功率条件）**：电流降为最大值 $U_s/R$ 的 $1/\sqrt2$ 时功率减半，故 $|Z|^2=2R^2$，即 $R^2+X^2=2R^2$，于是 $X=\pm R$。

    **第二步（解两个频率）**：$X=R$ 给出 $\omega^2-\frac RL\omega-\omega_0^2=0$，正根 $\omega_2=\frac12\big(\frac RL+\sqrt{(R/L)^2+4\omega_0^2}\big)$；$X=-R$ 给出 $\omega^2+\frac RL\omega-\omega_0^2=0$，正根 $\omega_1=\frac12\big(-\frac RL+\sqrt{(R/L)^2+4\omega_0^2}\big)$。相减得 $\Delta\omega=\omega_2-\omega_1=R/L=\omega_0/Q$。

    **第三步（电压比）**：谐振时 $Z=R$，故 $I=U_s/R$；$U_L=I\omega_0L=\frac{U_s}{R}\omega_0L=QU_s$，$U_C=I/(\omega_0C)=\frac{U_s}{R}\frac1{\omega_0C}=QU_s$。

    **结论**：$Q$ 越大通频带越窄、选择性越好；谐振时电感与电容电压可远高于源电压，实际元件需按 $Q$ 倍耐压选型。$\square$

!!! abstract "定理 2.2（并联谐振与对偶替换）"
    设 $R$、$L$、$C$ 并联，由正弦电流源激励，取端电压与源电流为关联参考方向，记源电流、端电压的有效值分别为 $I_s$、$U$。谐振条件仍为 $\omega_0=1/\sqrt{LC}$，此时导纳 $Y=1/R$ 最小、端电压最大；品质因数

    $$Q=R\sqrt{\frac CL}=\omega_0CR=\frac{R}{\omega_0L},$$

    通频带仍为 $\Delta\omega=\omega_0/Q$，谐振时电感、电容电流各为源电流的 $Q$ 倍。

??? note "证明"
    **要证**：并联谐振频率仍为 $\omega_0$，$Q$、$\Delta\omega$ 可由串联结论经对偶替换得到，且谐振时 $I_L=I_C=QI_s$。

    **已知**：串联 $Z=R+\mathrm{j}(\omega L-1/(\omega C))$，并联 $Y=1/R+\mathrm{j}(\omega C-1/(\omega L))$；表达式级的对偶替换为 $R\leftrightarrow1/R$、$L\leftrightarrow C$，它把 $Z$ 的表达式变成 $Y$ 的表达式。

    **第一步（谐振与极值）**：$Y$ 的虚部零点仍为 $\omega_0$，此时 $Y=1/R$ 为最小实数导纳，故恒流源下端电压 $U=I_sR$ 最大。

    **第二步（$Q$ 的对偶）**：把 $Q=\omega_0L/R$ 作上述替换，得 $Q=\omega_0C/(1/R)=R\omega_0C=R\sqrt{C/L}$。

    **第三步（带宽与电流比）**：把 $\Delta\omega=R/L$ 作同样替换，得 $\Delta\omega=1/(RC)=\omega_0/Q$；谐振时 $U=I_sR$，故 $I_L=U/(\omega_0L)=I_sR/(\omega_0L)=QI_s$，$I_C=U\omega_0C=QI_s$。

    **结论**：串、并联的差别只在“谁最大”：串联看电流、并联看电压；对偶替换要把 $R$ 换成 $1/R$ 并交换 $L$、$C$，只交换 $L,C$ 而漏掉 $R$ 会把公式写反。$\square$

实际电感的绕线电阻与电容的介质损耗都要并入 $R$，因此测得的 $Q$ 由总损耗决定；串联谐振常用于选频与取出 $Q$ 倍电压，并联谐振常用于恒流源激励下的选频与阻抗变换。

## 3. 二阶系统的谐振峰

上一节只讨论了单一电抗元件的抵消；两个独立储能元件给出二阶分母，其标准低通形式同时描述串联 RLC 的电容电压与各类二阶滤波器。本节回答：幅频的峰究竟出现在固有频率 $\omega_0$ 还是别处。

归一化的二阶低通（直流增益 1）为

$$H_{LP}(s)=\frac{\omega_0^2}{s^2+2\zeta\omega_0s+\omega_0^2},\qquad Q=\frac{1}{2\zeta},$$

其中 $\omega_0$ 为**固有角频率**（natural angular frequency），$\zeta$ 为**阻尼比**（damping ratio）。对串联 RLC 取电容电压为响应，$\zeta=\frac R2\sqrt{C/L}$，故 $1/(2\zeta)=\omega_0L/R$，与第 2 节的 $Q$ 定义一致。

!!! abstract "定理 3.1（谐振峰频率与峰值）"
    设 $\zeta>0$。当 $\zeta<1/\sqrt2$ 时，$|H_{LP}(\mathrm{j}\omega)|$ 在 $\omega_r=\omega_0\sqrt{1-2\zeta^2}$ 处取最大值 $|H|_{\max}=\dfrac{1}{2\zeta\sqrt{1-\zeta^2}}$；当 $\zeta\ge1/\sqrt2$ 时幅频单调下降，无峰。且 $\omega_r\ne\omega_0$（除非 $\zeta=0$）。

??? note "证明"
    **要证**：$\zeta<1/\sqrt2$ 时幅频在 $\omega_r=\omega_0\sqrt{1-2\zeta^2}$ 取最大值 $1/(2\zeta\sqrt{1-\zeta^2})$，否则无峰。

    **已知**：$H_{LP}(\mathrm{j}\omega)=\dfrac{\omega_0^2}{(\omega_0^2-\omega^2)+\mathrm{j}2\zeta\omega_0\omega}$，令 $x=\omega/\omega_0$。

    **第一步（取模平方）**：$|H_{LP}|^2=\dfrac{1}{(1-x^2)^2+4\zeta^2x^2}$，故只需使分母 $D=(1-x^2)^2+4\zeta^2x^2$ 最小。

    **第二步（配方求顶点）**：令 $u=x^2$，则 $D=u^2+(4\zeta^2-2)u+1$，顶点在 $u=1-2\zeta^2$。只有 $\zeta<1/\sqrt2$ 时 $u>0$，对应 $x_r=\sqrt{1-2\zeta^2}$，即 $\omega_r=\omega_0\sqrt{1-2\zeta^2}$；$\zeta\ge1/\sqrt2$ 时顶点 $u\le0$，$D$ 在 $u\ge0$ 上单调增，无峰。

    **第三步（代回峰值）**：在 $u=1-2\zeta^2$ 处 $D=4\zeta^2(1-\zeta^2)$，故 $|H|_{\max}=1/\sqrt D=1/(2\zeta\sqrt{1-\zeta^2})$。

    **结论**：谐振峰看 $\omega_r$ 而不是 $\omega_0$；$\zeta$ 越小峰越高、峰位越靠近 $\omega_0$。$\square$

用 $Q$ 表示时 $\zeta=1/(2Q)$，出现峰的条件为 $Q>1/\sqrt2$，此时 $\omega_r=\omega_0\sqrt{1-1/(2Q^2)}<\omega_0$；$Q$ 越大峰越高，但 $\omega_r$ 始终不等于 $\omega_0$。

## 4. 四种二阶响应

同一个二阶分母配上不同的分子，就得到低通（low-pass）、高通（high-pass）、带通（band-pass）与带阻（band-stop）四种标准响应；它们的极点相同，零点位置各不相同，决定了各自“通哪里、阻哪里”。

!!! abstract "定理 4.1（四种二阶响应的零点配置）"
    记 $H_{LP}$ 为第 3 节的归一化低通，$D(s)=s^2+2\zeta\omega_0s+\omega_0^2$，则

    $$H_{HP}(s)=H_{LP}(s)\frac{s^2}{\omega_0^2},\qquad H_{BP}(s)=H_{LP}(s)\frac{2\zeta s}{\omega_0},\qquad H_{BS}(s)=H_{LP}(s)\left(1+\frac{s^2}{\omega_0^2}\right).$$

    四者极点相同（分母同为 $D$）；HP 在原点有二重零点，BP 在原点有一阶零点与无穷远零点，BS 在 $s=\pm\mathrm{j}\omega_0$ 有零点，LP 没有有限零点。

??? note "证明"
    **要证**：三条关系成立，且四者分母相同、零点按上述位置分布。

    **已知**：$H_{LP}(s)=\omega_0^2/D(s)$，$D(s)=s^2+2\zeta\omega_0s+\omega_0^2$。

    **第一步（乘因子）**：$H_{LP}s^2/\omega_0^2=s^2/D$，$H_{LP}\cdot2\zeta s/\omega_0=2\zeta\omega_0s/D$，$H_{LP}(1+s^2/\omega_0^2)=(s^2+\omega_0^2)/D$。

    **第二步（零点与极限）**：$s^2/D$ 在原点有二重零点且 $s\to\infty$ 时幅值趋于 1；$2\zeta\omega_0s/D$ 在原点有一阶零点，低频趋于 0、高频按 $1/s$ 衰减，在 $\omega=\omega_0$ 处幅值为 1；$(s^2+\omega_0^2)/D$ 在 $s=\pm\mathrm{j}\omega_0$ 为零，故 $\omega=\omega_0$ 被完全阻断，两侧趋于 1；$\omega_0^2/D$ 无有限零点，高频按 $1/s^2$ 衰减。

    **结论**：四者分母相同（极点相同），差别只在分子零点；极点决定“多快”，零点决定“哪里不传”。$\square$

对带通 $H_{BP}$ 在 $\omega=\omega_0$ 处有 $|H_{BP}|=1$（$0\ \mathrm{dB}$），其 $-3\ \mathrm{dB}$ 带宽由第 2 节的结论为 $\omega_0/Q$；带阻 $H_{BS}$ 在 $\omega_0$ 处完全抑制，$Q$ 越大阻带越窄。

## 5. 有源低通：Sallen–Key

无源 RLC 在低频下要用电感，体积大、损耗高；用运放和 RC 构成的有源滤波器可以避开电感。Sallen–Key 是最简单的二阶有源低通，其通带增益与 $Q$ 由同一个放大器增益控制，这既是方便之处也是限制。

!!! abstract "定理 5.1（Sallen–Key 低通）"
    取两级 RC 参数相同 $R_1=R_2=R$、$C_1=C_2=C$，输出经增益 $K=1+R_f/R_g$ 的同相放大器反馈，运放理想且工作在线性区。电路连接为：输入 $V_i$ 经 $R_1$ 到节点 A，A 经 $R_2$ 到运放同相端 B；B 经 $C_2$ 接地；A 经 $C_1$ 接输出端 $V_o$；输出经 $R_f$、$R_g$ 分压反馈到反相端。令 $V_B=V_o/K$，则

    $$H(s)=\frac{V_o}{V_i}=\frac{K\omega_0^2}{s^2+\dfrac{\omega_0}{Q}s+\omega_0^2},\qquad \omega_0=\frac1{RC},\quad Q=\frac1{3-K}.$$

??? note "推导"
    **目标**：由节点 KCL 解出 $V_o/V_i$ 并化成标准二阶形式。

    **已知**：$R_1=R_2=R$、$C_1=C_2=C$，$V_B=V_o/K$，运放输入电流为零；节点电压均对地取参考。

    **第一步（列 KCL）**：对节点 A、B 分别列 KCL，得

    $$\frac{V_i-V_A}{R}=\frac{V_A-V_B}{R}+sC(V_A-V_o),\qquad \frac{V_A-V_B}{R}=sCV_B.$$

    **第二步（消元）**：由第二式 $V_A=V_B(1+sRC)=\frac{V_o}{K}(1+sRC)$；代入第一式乘 $R$ 得 $V_i=(2+sRC)V_A-V_B-sRC\,V_o$。

    **第三步（整理）**：代入 $V_A,V_B$：

    $$V_i=\frac{V_o}{K}\left[(1+sRC)(2+sRC)-1\right]-sRC\,V_o=\frac{V_o}{K}\left[s^2R^2C^2+(3-K)sRC+1\right],$$

    故 $H(s)=\dfrac{K}{s^2R^2C^2+(3-K)sRC+1}$；与标准形式对照得 $\omega_0=1/(RC)$、$1/Q=3-K$。

    **结论**：$K$ 同时决定通带增益与阻尼；$K<3$ 时电路稳定，$K\to3^{-}$ 时 $Q\to\infty$ 接近自激。$\square$

设计上，$K=1$ 时 $Q=1/2$（$\zeta=1$，临界阻尼、无峰），$K=3-\sqrt2\approx1.59$ 时 $Q=1/\sqrt2$（最平坦的 Butterworth 响应）；$K$ 由 $R_f/R_g$ 设定，调通带增益就会改变 $Q$，实际取 $K<3$ 并留裕量。

## 例题

以下两例分别检验串联谐振的数值与二阶峰的位置。

!!! example "例 6.1（串联谐振：数值计算）"
    $R=10\ \Omega$、$L=1\ \mathrm{mH}$、$C=1\ \mu\mathrm{F}$ 串联，接有效值 $1\ \mathrm{V}$、角频率可调的正弦电压源，取电流与源电压关联。求 $\omega_0$、$Q$、$\Delta\omega$ 与谐振时电感电压的有效值。

??? note "解答"
    **第一步（固有频率与 $Q$）**：$\omega_0=\frac1{\sqrt{LC}}=\frac1{\sqrt{10^{-3}\cdot10^{-6}}}\approx3.16\times10^4\ \mathrm{rad/s}$；$Q=\frac{\omega_0L}{R}=\frac{3.16\times10^4\times10^{-3}}{10}\approx3.16$。

    **第二步（带宽与电压）**：$\Delta\omega=\frac{\omega_0}{Q}\approx1.00\times10^4\ \mathrm{rad/s}$，对应 $\Delta f=\Delta\omega/(2\pi)\approx1.59\ \mathrm{kHz}$；谐振时 $U_L=QU_s\approx3.16\ \mathrm{V}$。

    校验：在 $\omega_0$ 处 $\omega_0L\approx31.6\ \Omega$、$1/(\omega_0C)\approx31.6\ \Omega$，两者抵消，$Z=R=10\ \Omega$，故 $I=U_s/R=0.1\ \mathrm{A}$、$U_L=I\omega_0L\approx3.16\ \mathrm{V}$，与 $QU_s$ 一致。$\square$

!!! example "例 6.2（谐振峰：二阶低通）"
    二阶低通的 $\omega_0=10^4\ \mathrm{rad/s}$、$Q=2$，求阻尼比 $\zeta$、谐振峰频率 $\omega_r$、峰值及其 dB 值，并与 $\omega=\omega_0$ 处的幅值比较。

??? note "解答"
    **第一步（阻尼比）**：由 $Q=1/(2\zeta)$ 得 $\zeta=1/(2Q)=0.25<1/\sqrt2$，故有峰。

    **第二步（峰频与峰值）**：$\omega_r=\omega_0\sqrt{1-2\zeta^2}=10^4\sqrt{0.875}\approx9.35\times10^3\ \mathrm{rad/s}$；$|H|_{\max}=\frac{1}{2\zeta\sqrt{1-\zeta^2}}=\frac{1}{0.5\times0.9682}\approx2.07$，即 $20\lg2.07\approx6.3\ \mathrm{dB}$。

    校验：$\omega=\omega_0$ 处 $|H|=1/(2\zeta)=2$（$6.0\ \mathrm{dB}$），峰在 $\omega_r<\omega_0$ 且比 $\omega_0$ 处高约 $0.3\ \mathrm{dB}$，故不能把 $\omega_0$ 当作峰位。$\square$

## 习题

1. 一阶 RC 低通 $\omega_c=10^3\ \mathrm{rad/s}$，求 $\omega=10^4\ \mathrm{rad/s}$ 处的衰减（dB），并用 Bode 渐近斜率作量级核对。
2. 并联谐振回路 $L=100\ \mu\mathrm{H}$、$C=100\ \mathrm{pF}$、$R=10\ \mathrm{k\Omega}$（并联），求 $\omega_0$、$Q$ 与 $\Delta\omega$。
3. 带阻 $H_{BS}$ 在 $\omega=\omega_0$ 处的输出为什么为零？求其 $-3\ \mathrm{dB}$ 阻带宽度与 $Q$ 的关系。

??? note "习题答案"
    **1.** $\omega/\omega_c=10$，$|H|=1/\sqrt{1+10^2}=1/\sqrt{101}$，故 $A=20\lg(1/\sqrt{101})=-10\lg101\approx-20.04\ \mathrm{dB}$；一阶极点超过转折频率一个十倍频程，渐近斜率 $-20\ \mathrm{dB/dec}$，与精确值相差 $0.04\ \mathrm{dB}$。

    **2.** $\omega_0=1/\sqrt{LC}=1/\sqrt{10^{-4}\cdot10^{-10}}=10^7\ \mathrm{rad/s}$，$Q=R\sqrt{C/L}=10^4\sqrt{10^{-10}/10^{-4}}=10^4\times10^{-3}=10$，$\Delta\omega=\omega_0/Q=10^6\ \mathrm{rad/s}$。

    **3.** 分子 $s^2+\omega_0^2$ 在 $s=\mathrm{j}\omega_0$ 处为 $-\omega_0^2+\omega_0^2=0$，故完全阻断；$|H_{BS}|^2=\frac{(\omega_0^2-\omega^2)^2}{(\omega_0^2-\omega^2)^2+4\zeta^2\omega_0^2\omega^2}$，令其等于 $1/2$ 得 $|\omega_0^2-\omega^2|=2\zeta\omega_0\omega$，两个正根之差为 $2\zeta\omega_0=\omega_0/Q$。

## 相关页面

- [正弦稳态与相量法](ac-phasors.md)：阻抗、导纳与交流功率；本页的 $Z$、$Y$ 与相量方程由此而来。
- [动态电路的 s 域分析](s-domain.md)：网络函数、零极点与稳定性是第 1 节频域回读的出发点。
- [二端口网络](two-port.md)：把滤波网络压缩成端口与参数。
- [分布参数电路与传输线](distributed.md)：频率高到导线长度不可忽略时，集总谐振模型失效。
- [电路分析](index.md)：本课程的目录与阅读顺序。
