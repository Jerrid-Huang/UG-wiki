# 小信号调谐放大器

调谐放大器以 LC 并联谐振回路为负载，只放大中心频率附近一个窄带内的信号。它把选频与放大合并在一级电路中，因此通频带、选择性与稳定性成为设计的核心指标。本页从 LC 回路的阻抗特性出发，说明接入方式如何减轻负载对回路 Q 值的影响，再给出单调谐、多级同步调谐与窄带近似的定量关系。

!!! tip "前置与后续"
    前置：[双极型晶体管](bjt.md) 与 [场效应管](mosfet.md) 的小信号模型、[频率响应与多级放大](frequency-response.md) 的带宽与多级收缩、[系统函数与频率响应](system-functions.md) 的零极点与伯德图。后续：[信号产生电路](oscillators.md) 的 LC 三点式振荡器沿用同一谐振回路，[有源滤波电路](active-filters.md) 用运放与 RC 实现集中选频。

## 1. 调谐放大的性能指标

理想调谐放大器只对中心频率附近的一段频带给出一致的增益，其余频率全部抑制。实际幅频特性只能做成边缘逐渐下降，于是需要一组指标同时描述“放得多大、通带多宽、边缘多陡、离矩形多近”。

!!! abstract "定义 1.1（调谐放大器的性能指标）"
    以 LC 并联谐振回路为负载的放大器称为**调谐放大器**（tuned amplifier），又称窄带带通放大器或选频放大器。其性能指标为：

    - **中心频率** $\omega_0$ 与**中心频率增益** $|A(j\omega_0)|$；
    - **通频带** $B=\omega_2-\omega_1$，其中 $|A(j\omega_1)|=|A(j\omega_2)|=|A(j\omega_0)|/\sqrt2$；
    - **选择性** $S=20\lg\dfrac{|A(j(\omega_0\pm\Delta\omega))|}{|A(j\omega_0)|}$，越负表示边缘下降越快；
    - **矩形系数** $K=\Delta\omega_{0.1}/B$，$\Delta\omega_{0.1}$ 为增益降到 $0.1|A(j\omega_0)|$ 时的带宽；
    - **品质因数** $Q=\omega_0/B$。

!!! abstract "定理 1.1（二阶带通的通频带与对数对称）"
    具有原点零点与一对复共轭极点的二阶带通函数

    $$A(s)=\frac{A_rs}{1+\dfrac{s}{Q\omega_0}+\dfrac{s^2}{\omega_0^2}}$$

    中心频率为 $\omega_0$，中心增益 $|A(j\omega_0)|=A_r\omega_0Q$，通频带 $B=\omega_0/Q$，两个 $3\,\mathrm{dB}$ 边频为

    $$\omega_{1,2}=\frac{\omega_0}{2Q}\left(\sqrt{4Q^2+1}\mp1\right),$$

    且 $\omega_1\omega_2=\omega_0^2$，两个边频在对数频率轴上关于 $\omega_0$ 对称。

??? note "证明"
    **要证**：中心频率 $\omega_0$、中心增益 $A_r\omega_0Q$、通频带 $\omega_0/Q$，以及 $\omega_1\omega_2=\omega_0^2$。

    **已知**：(1) 传递函数如题；(2) 令 $x=\omega/\omega_0$；(3) 半功率条件 $|A|^2=|A(j\omega_0)|^2/2$。

    **第一步**（求模与中心值）：$A(j\omega)=\dfrac{A_rj\omega}{1-x^2+jx/Q}$，故 $|A|^2=\dfrac{A_r^2\omega_0^2x^2}{(1-x^2)^2+x^2/Q^2}$。$x=1$ 时分母为 $1/Q^2$，得 $|A(j\omega_0)|=A_r\omega_0Q$。

    **第二步**（半功率方程）：$\dfrac{x^2}{(1-x^2)^2+x^2/Q^2}=\dfrac{Q^2}{2}$，两边乘分母整理得 $x^2=Q^2(1-x^2)^2$，即 $x=Q|1-x^2|$。

    **第三步**（解边频）：$x<1$ 时 $x=Q(1-x^2)$，解 $Qx^2+x-Q=0$ 得 $x_1=(\sqrt{4Q^2+1}-1)/(2Q)$；$x>1$ 时 $x=Q(x^2-1)$，解 $Qx^2-x-Q=0$ 得 $x_2=(\sqrt{4Q^2+1}+1)/(2Q)$。因此 $\omega_{1,2}=\omega_0x_{1,2}$，且 $B=\omega_0(x_2-x_1)=\omega_0/Q$。

    **第四步**（乘积）：$x_1x_2=\dfrac{(\sqrt{4Q^2+1}-1)(\sqrt{4Q^2+1}+1)}{4Q^2}=\dfrac{4Q^2}{4Q^2}=1$，即 $\omega_1\omega_2=\omega_0^2$。

    **结论**：二阶带通的形状只由 $\omega_0$ 与 $Q$ 决定；$Q$ 越大，中心增益越高、通频带越窄、边频对数对称。 $\square$

## 2. LC 并联谐振回路与接入方式

把放大器的负载换成 LC 并联回路，增益就会随频率偏离中心而迅速下降。理解这一选频作用的关键，是回路的谐振电阻 $R_0$ 与品质因数 $Q_0$：前者决定中心增益，后者决定通频带。

!!! abstract "定义 2.1（LC 并联回路的基本参数）"
    电感支路含损耗电阻 $r$ 的 LC 并联回路，其谐振频率、回路 Q 与谐振电阻分别为

    $$\omega_0=\frac{1}{\sqrt{LC}},\qquad Q_0=\frac{\omega_0L}{r}=\frac{1}{r}\sqrt{\frac{L}{C}},\qquad R_0=Q_0^2r=Q_0\omega_0L=\frac{Q_0}{\omega_0C}.$$

    在 $\omega=\omega_0$ 时回路阻抗最大，为纯电阻 $R_0$；偏离谐振时 $\omega>\omega_0$ 呈容性，$\omega<\omega_0$ 呈感性。

!!! abstract "定理 2.1（窄带下的并联回路阻抗）"
    记归一化失谐 $\delta=(\omega-\omega_0)/\omega_0$。当 $|\delta|\ll1$、$Q_0\gg1$ 时，回路阻抗可近似为

    $$Z(j\omega)\approx\frac{R_0}{1+j2Q_0\delta},\qquad |Z|\approx\frac{R_0}{\sqrt{1+(2Q_0\delta)^2}},$$

    通频带 $B=\omega_0/Q_0$，阻抗相角 $\varphi_Z\approx-\arctan(2Q_0\delta)$；在 $\delta=\pm1/(2Q_0)$ 处 $|Z|=R_0/\sqrt2$、$\varphi_Z=\mp45^\circ$。

??? note "证明"
    **要证**：窄带下 $Z(j\omega)\approx R_0/(1+j2Q_0\delta)$，以及由此得到的通频带与相位。

    **已知**：(1) 回路阻抗 $Z(s)=\dfrac{(r+sL)/(sC)}{r+sL+1/(sC)}$；(2) $\omega_0=1/\sqrt{LC}$，$Q_0=\omega_0L/r$，$R_0=Q_0^2r$；(3) $\omega=\omega_0(1+\delta)$，$|\delta|\ll1$。

    **第一步**（化简）：整理得 $Z(j\omega)=\dfrac{r+j\omega L}{1-\omega^2LC+j\omega Cr}$。

    **第二步**（在谐振点附近展开）：分子 $r+j\omega L\approx j\omega_0L=jQ_0r$；分母 $1-(1+\delta)^2+j(1+\delta)/(Q_0)\approx-2\delta+j/Q_0=\dfrac{j}{Q_0}(1+j2Q_0\delta)$。

    **第三步**（取比）：$Z\approx\dfrac{jQ_0r}{(j/Q_0)(1+j2Q_0\delta)}=\dfrac{Q_0^2r}{1+j2Q_0\delta}=\dfrac{R_0}{1+j2Q_0\delta}$。

    **第四步**（读指标）：模为 $R_0/\sqrt{1+(2Q_0\delta)^2}$，半功率时 $2Q_0|\delta|=1$，即 $|\delta|=1/(2Q_0)$，全宽 $B=2\omega_0|\delta|=\omega_0/Q_0$；相角为 $-\arctan(2Q_0\delta)$，$\delta>0$ 为负（容性），$\delta<0$ 为正（感性）。

    **结论**：窄带条件下 LC 回路就是一个中心频率为 $\omega_0$、Q 为 $Q_0$ 的二阶带通网络。 $\square$

若把信号源或负载直接并在回路上，它们的内阻/输入电阻会分流，使等效 $R_0'$ 下降、$Q$ 降低、通频带变宽。工程上采用抽头或变压器**部分接入**，把低阻负载折算成高阻，从而减小这种加载。

!!! abstract "定理 2.2（接入系数与阻抗折算）"
    设电阻 $R_L$ 通过电抗 $X_1$、$X_2$ 的分压接入回路，接入系数 $p=\dfrac{X_2}{X_1+X_2}$；对电容分压 $p=\dfrac{C_1}{C_1+C_2}$，对电感分压 $p=\dfrac{L_2}{L_1+L_2}$，对变压器 $p=\dfrac{n_2}{n_1}$。在 $R_L\gg|X_2|$ 条件下，负载折算到回路全端的等效并联电阻为

    $$R_L'=\frac{R_L}{p^2}.$$

    同理，电抗元件的折算为 $X'=X/p^2$（电容 $C'=p^2C$），电流源的折算为 $I_s'=pI_s$。

??? note "证明"
    **要证**：部分接入的负载可等效为并在回路两端的电阻 $R_L/p^2$（在 $R_L\gg|X_2|$ 时）。

    **已知**：(1) $R_L$ 与 $jX_2$ 并联后与 $jX_1$ 串联；(2) $p=X_2/(X_1+X_2)$；(3) $R_L\gg|X_2|$，即 $R_L\parallel jX_2$ 的 $Q\gg1$。

    **第一步**（并转串）：并联 $R_L\parallel jX_2$ 的导纳为 $1/R_L-j/X_2$。在 $Q\gg1$ 下其串联形式为电阻 $r=X_2^2/R_L$ 与电抗 $jX_2$ 串联。

    **第二步**（串联总电抗）：$jX_1$ 与 $jX_2$ 同性质，合为 $j(X_1+X_2)$，再与 $r$ 串联；其串联 Q 为 $(X_1+X_2)/r\gg1$。

    **第三步**（串转并）：把它折成并联，等效并联电阻为 $R_L'=\dfrac{(X_1+X_2)^2}{r}=\dfrac{(X_1+X_2)^2}{X_2^2}R_L=\dfrac{R_L}{p^2}$，电抗仍为 $j(X_1+X_2)$。

    **结论**：$p<1$ 时 $R_L'$ 被放大 $1/p^2$ 倍，负载对回路的加载被削弱；$p$ 太小又会降低耦合与增益，需折中选取。 $\square$

!!! abstract "定理 2.3（有载 Q 与通频带）"
    设信号源内阻 $R_s$ 经接入系数 $p_1$、负载 $R_L$ 经 $p_2$ 接入回路，回路自身谐振电阻为 $R_0$、空载 Q 为 $Q_0$。则回路总电导为

    $$G'=\frac{1}{R_0}+\frac{p_1^2}{R_s}+\frac{p_2^2}{R_L},$$

    有载品质因数与通频带为

    $$Q_L=Q_0\frac{1}{1+p_1^2R_0/R_s+p_2^2R_0/R_L},\qquad B=\frac{\omega_0}{Q_L}.$$

??? note "证明"
    **要证**：有载 $Q_L$ 与 $B$ 的表达式。

    **已知**：(1) 由定理 2.2，信号源电阻折算为 $R_s/p_1^2$，负载折算为 $R_L/p_2^2$；(2) 空载 $Q_0=\omega_0C R_0$；(3) 三只电阻并联，总电导 $G'$ 如题。

    **第一步**（电导相加）：把 $R_s'$、$R_L'$ 与 $R_0$ 并联，$G'=1/R_0+p_1^2/R_s+p_2^2/R_L$。

    **第二步**（Q 的定义）：有载 $Q_L=\omega_0C/G'$，而 $G_0=1/R_0$ 时 $Q_0=\omega_0CG_0$，故 $Q_L/Q_0=G_0/G'$。

    **第三步**（代入）：$G_0/G'=\dfrac{1/R_0}{1/R_0+p_1^2/R_s+p_2^2/R_L}=\dfrac{1}{1+p_1^2R_0/R_s+p_2^2R_0/R_L}$；通频带 $B=\omega_0/Q_L$。

    **结论**：负载、信号源内阻与 $R_0$ 的比值决定 Q 的下降；接入系数平方起放大作用，是调谐放大器设计的主要自由度。 $\square$

## 3. 单调谐放大器

把 LC 回路放在共发射极（或共源极）晶体管的集电极，就得到单调谐放大器。高频时晶体管参数都是复数，用 $y$ 参数等效最方便：$y_{11}'=g_{11}+jb_{11}$、$y_{12}=g_{12}+jb_{12}$、$y_{21}=g_{21}+jb_{21}$、$y_{22}=g_{22}+jb_{22}$，分别表示输入导纳、反向转移导纳、正向转移导纳与输出导纳。

!!! abstract "定理 3.1（单调谐放大器的传递函数）"
    设晶体管输出导纳 $y_{22}=g_{22}+jb_{22}$、负载导纳 $y_L=g_L+jb_L$ 经接入系数 $p_1$、$p_2$ 折合到 LC 回路，回路总电容与总电导为

    $$C'=C+p_1^2\frac{b_{22}}{\omega_0}+p_2^2\frac{b_L}{\omega_0},\qquad G'=G_0+p_1^2g_{22}+p_2^2g_L,\qquad g_m'=p_1g_{21}.$$

    在中心频率附近把电纳视为常数，则单调谐放大器的电压传递函数为

    $$A_v(s)=\frac{V_o}{V_i}=\frac{-g_m'}{G'+sC'+1/(sL)}=\frac{-(g_m'/C')s}{s^2+sG'/C'+1/(LC')}.$$

    于是 $\omega_0=1/\sqrt{LC'}$，$|A_v(j\omega_0)|=g_m'/G'$，有载 $Q=\omega_0C'/G'$，$B=G'/C'$，增益带宽积 $|A_v(j\omega_0)|B=g_m'/C'$。

??? note "证明"
    **要证**：单调谐放大器的传递函数及中心频率、中心增益、Q、B、增益带宽积的表达式。

    **已知**：(1) 输出节点由电流源 $g_m'V_i$ 驱动，负载为 $G'$、$C'$、$L$ 并联；(2) $s$ 域阻抗分别为 $1/G'$、$1/(sC')$、$sL$；(3) 输出取负号表示反相。

    **第一步**（节点方程）：输出节点 KCL 为 $V_o(G'+sC'+1/(sL))=-g_m'V_i$，即 $A_v(s)=\dfrac{-g_m'}{G'+sC'+1/(sL)}$。

    **第二步**（化成带动点形式）：分子分母同乘 $s/C'$，得 $A_v(s)=\dfrac{-(g_m'/C')s}{s^2+(G'/C')s+1/(LC')}$。

    **第三步**（读参数）：与 $s^2+(\omega_0/Q)s+\omega_0^2$ 对照，$\omega_0^2=1/(LC')$、$\omega_0/Q=G'/C'$，故 $Q=\omega_0C'/G'$、$B=G'/C'$。

    **第四步**（中心增益）：$s=j\omega_0$ 时分母为 $j\omega_0G'/C'$，分子为 $-jg_m'\omega_0/C'$，故 $|A_v(j\omega_0)|=g_m'/G'$，且 $|A_v(j\omega_0)|B=(g_m'/G')(G'/C')=g_m'/C'$。

    **结论**：中心频率与带宽由回路元件和折合电导/电容共同决定；增益带宽积只取决于 $g_m'/C'$，与回路 Q 无关。 $\square$

场效应管的输出电阻很大，常把 LC 回路直接接在漏极，不必抽头；其高频 $\pi$ 模型给出 $A_v(s)\approx -g_ms/[s^2(C_{gd}+C_{ds}+C)+s(G_L+G_{ds})+1/L]$，与上式同形，只是 $C'=C_{gd}+C_{ds}+C$、$G'=G_L+G_{ds}$。输入回路的 $R_g$、$C_{gs}$ 在信号源内阻为零时不影响 $V_o/V_i$，但会影响源电压增益并引入新的极点。

## 4. 多级调谐与窄带近似

多级调谐放大器用来提高总增益，代价是级联后通频带收缩、选择性变好。单级本身是二阶带通，$n$ 级级联后成为 $2n$ 阶带通；直接做高阶计算很繁琐。由于 $Q\gg1$，中心频率附近可以用一阶复数极点近似，使多级计算回到熟悉的一阶低通形式。

!!! abstract "定理 4.1（窄带近似）"
    对单调谐放大器

    $$A_v(s)=-\frac{g_m}{C}\frac{s}{(s-p)(s-p^*)},\qquad p,p^*=-\frac{B}{2}\pm j\omega_0\quad(Q\gg1),$$

    在中心频率附近可近似为

    $$A_v(s)\approx-\frac{g_m}{2C}\frac{1}{s+B/2-j\omega_0},\qquad |A_v(j\omega)|\approx\frac{g_m}{2C}\frac{1}{\sqrt{(B/2)^2+(\omega-\omega_0)^2}}.$$

    即原点零点与共轭极点 $p^*$ 的影响在幅度上合并为一个因子 $1/2$，带通近似为只有一个复数极点的函数，中心增益仍为 $g_m/G$、通带仍为 $B=G/C$。

??? note "证明"
    **要证**：在 $Q\gg1$、$\omega\approx\omega_0$ 条件下，$A_v(s)$ 与 $|A_v(j\omega)|$ 可化为上述单极点形式。

    **已知**：(1) $A_v(s)=\dfrac{-(g_m/C)s}{s^2+(G/C)s+1/(LC)}$；(2) 令 $B=G/C$，$Q\gg1$；(3) 输入频率限制在 $\omega_0\pm B/2$ 附近。

    **第一步**（极点）：令分母为零得 $p,p^*=-B/2\pm j\sqrt{\omega_0^2-(B/2)^2}\approx-B/2\pm j\omega_0$，其中 $\omega_0=1/\sqrt{LC}$。

    **第二步**（幅度近似）：$|A_v(j\omega)|=\dfrac{(g_m/C)\omega}{|j\omega-p||j\omega-p^*|}$。在 $\omega\approx\omega_0$ 时，$|j\omega-p^*|\approx|B/2+j2\omega_0|\approx2\omega_0$，故

    $$|A_v(j\omega)|\approx\frac{g_m}{2C}\frac{1}{|j(\omega-\omega_0)+B/2|}=\frac{g_m}{2C}\frac{1}{\sqrt{(B/2)^2+(\omega-\omega_0)^2}}.$$

    **第三步**（中心值与带宽）：$\omega=\omega_0$ 时上式为 $(g_m/(2C))/(B/2)=g_m/(CB)=g_m/G$；令其等于 $1/\sqrt2$ 倍中心值，得 $|\omega-\omega_0|=B/2$，故半功率全宽仍为 $B=G/C$。

    **结论**：窄带近似把一个二阶带通化成一个复数极点的一阶函数，因子 $1/2$ 来自 $p^*$ 与原点零点的抵消；它使多级级联的计算变成幂次相乘。 $\square$

!!! abstract "定理 4.2（同步调谐多级放大器的带宽收缩）"
    $n$ 级完全相同、中心频率与通频带均为 $\omega_0$、$B_1$ 的单调谐放大器级联，则总中心频率不变，总通频带为

    $$B_n=B_1\sqrt{2^{1/n}-1}=B_1S_n,\qquad S_n=\sqrt{2^{1/n}-1},$$

    总品质因数 $Q_n=Q_1/S_n$，相对选择性为

    $$20\lg\frac{|A(j(\omega_0+\Delta\omega))|}{|A(j\omega_0)|}=-10n\lg\left[1+\left(\frac{2\Delta\omega}{B_1}\right)^2\right].$$

??? note "证明"
    **要证**：同步调谐 $n$ 级的总通频带 $B_n=B_1\sqrt{2^{1/n}-1}$ 与选择性公式。

    **已知**：(1) 由窄带近似，单级 $|A_1(j\omega)|=\dfrac{K}{\sqrt{(B_1/2)^2+(\omega-\omega_0)^2}}$；(2) 各级中心频率、带宽相同；(3) 级间忽略相互加载。

    **第一步**（级联）：$|A(j\omega)|=|A_1(j\omega)|^n=\dfrac{K^n}{[(B_1/2)^2+(\omega-\omega_0)^2]^{n/2}}$，中心值 $|A(j\omega_0)|=K^n/(B_1/2)^n$。

    **第二步**（半功率）：令 $|A(j\omega)|=|A(j\omega_0)|/\sqrt2$，得 $[(B_1/2)^2+\Delta\omega^2]^{n/2}=\sqrt2(B_1/2)^n$，即 $\Delta\omega^2=(B_1/2)^2(2^{1/n}-1)$。

    **第三步**（全宽与 Q）：$B_n=2|\Delta\omega|=B_1\sqrt{2^{1/n}-1}$；$Q_n=\omega_0/B_n=Q_1/S_n$。

    **第四步**（选择性）：$20\lg\dfrac{|A(j(\omega_0+\Delta\omega))|}{|A(j\omega_0)|}=20\lg\left[\dfrac{(B_1/2)^2}{(B_1/2)^2+\Delta\omega^2}\right]^{n/2}=-10n\lg\left[1+\left(\dfrac{2\Delta\omega}{B_1}\right)^2\right]$。

    **结论**：同步调谐以带宽换选择性；级数越多，收缩因子越小。 $\square$

同步调谐把各级中心频率取成一样；**参差调谐**则把各级中心频率错开，让一个较宽的总通带由几个错位的单级拼接而成。二级最平坦安排取每级 $B_i=B/\sqrt2$，中心分别为 $\omega_0\pm B_i/2$，合成通频带 $B=\sqrt2B_i$；三级最平坦安排为中间级带宽 $B$、中心 $\omega_0$，两侧级带宽 $B/2$、中心 $\omega_0\pm(\sqrt3/2)(B/2)$。在同一总带宽下，参差调谐的边沿比同步调谐更陡，但增益与调谐也更复杂。

## 5. 稳定性、共发-共基级联与集中选频

调谐放大器的负载是电抗性的，晶体管内部的集电结电容又把输出回路与输入回路耦合起来。在中心频率以下，输出回路呈感性，这种内反馈会在输入端产生负电导，使电路有自激的可能。

!!! abstract "定理 5.1（内反馈引起的输入负电导）"
    共发晶体管集电极接导纳 $Y_L=G_L+jB_L$ 的 LC 回路，集电结电容为 $C_c$。若 $|Y_L|\gg\omega C_c$，则从晶体管输入端看进去的导纳近似为

    $$Y_i'\approx j\omega C_c\left(1+\frac{g_m}{Y_L}\right)=\frac{\omega C_cg_mB_L}{G_L^2+B_L^2}+j\omega C_c\left(1+\frac{g_mG_L}{G_L^2+B_L^2}\right).$$

    当 $\omega<\omega_0$ 时 $B_L<0$，实部为负，输入回路被注入负电导；当 $\omega>\omega_0$ 时 $B_L>0$，实部为正。负电导可能抵消输入回路损耗，引起自激。

??? note "证明"
    **要证**：输入导纳的实部为 $\omega C_cg_mB_L/(G_L^2+B_L^2)$，且在 $\omega<\omega_0$ 时为负。

    **已知**：(1) 输出节点电流 $I=g_mV+(V-I/(sC_c))Y_L$；(2) $|Y_L|\gg\omega C_c$；(3) LC 回路的导纳 $Y_L=G_L+jB_L$，在 $\omega<\omega_0$ 时回路呈感性，$B_L<0$。

    **第一步**（整理）：$I\left(1+\dfrac{Y_L}{sC_c}\right)=(g_m+Y_L)V$，故 $Y_i'=\dfrac{I}{V}=\dfrac{sC_c(g_m+Y_L)}{sC_c+Y_L}$。

    **第二步**（单向化近似）：因 $|Y_L|\gg\omega C_c$，分母近似为 $Y_L$，$Y_i'\approx sC_c\left(1+\dfrac{g_m}{Y_L}\right)$。令 $s=j\omega$ 并有理化：

    $$Y_i'\approx j\omega C_c\left[1+\frac{g_m(G_L-jB_L)}{G_L^2+B_L^2}\right]=\frac{\omega C_cg_mB_L}{G_L^2+B_L^2}+j\omega C_c\left(1+\frac{g_mG_L}{G_L^2+B_L^2}\right).$$

    **第三步**（判号）：实部 $G_i'=\omega C_cg_mB_L/(G_L^2+B_L^2)$。$\omega<\omega_0$ 时 $B_L<0$，故 $G_i'<0$；$\omega>\omega_0$ 时 $B_L>0$，故 $G_i'>0$。负电导与输入回路电导相抵时总电导可降为零或变负，满足自激条件。

    **结论**：共发调谐放大器在中心频率以下存在由 $C_c$ 内反馈引起的负阻机制，必须通过减小反馈或隔离输出回路来保证稳定。 $\square$

**共基组态**内反馈极小、截止频率高、输入电阻低，适合做隔离级。把共发与共基串联成**共发-共基级联**（cascode）调谐放大器：共发管提供跨导，共基管把输出回路与输入回路隔离，从而抑制上述负电导；输入端与输出端各用一个 LC 回路时，传递函数为四阶带通，可按两级单调谐或二参差调谐来设计。

另一条路线是**集中选频式**：宽带放大器（负载多为纯电阻）负责增益，选频由单独的 LC 滤波器、石英晶体滤波器、陶瓷滤波器或声表面波滤波器完成。放大与选频分开后，电路稳定性好、频率特性容易调整，代价是要接受滤波器的插入损耗与体积。

## 例题

!!! example "例 6.1（Q 值与选择性、通频带）"
    LC 并联回路 $f_0=1\,\mathrm{MHz}$、$Q_0=100$，接理想电流源。求通频带与 $\Delta f=10\,\mathrm{kHz}$ 处的选择性；若 $Q_0$ 降为 $20$，结果如何？

??? note "解答"
    由定理 2.1，$B=f_0/Q_0=1\,\mathrm{MHz}/100=10\,\mathrm{kHz}$。$\Delta f=10\,\mathrm{kHz}$ 时 $\delta=\Delta f/f_0=0.01$，故选择性

    $$S=-10\lg\left[1+(2Q_0\delta)^2\right]=-10\lg\left[1+(2\times100\times0.01)^2\right]=-10\lg5\approx-7.0\,\mathrm{dB}.$$

    若 $Q_0=20$，则 $B=50\,\mathrm{kHz}$，选择性 $-10\lg[1+(2\times20\times0.01)^2]=-10\lg1.16\approx-0.64\,\mathrm{dB}$。Q 越小，边沿下降越慢、选择性越差，但通频带越宽。 $\square$

!!! example "例 6.2（多级调谐的设计）"
    要求多级调谐放大器的中心频率 $f_0=1\,\mathrm{MHz}$、总通频带 $B=20\,\mathrm{kHz}$。分别求二级同步、三级同步、二级参差、三级参差时各单级的中心频率与通频带。

??? note "解答"
    **二级同步**：$S_2=\sqrt{\sqrt2-1}=0.6436$，每级 $B_i=B/S_2=20/0.6436=31.1\,\mathrm{kHz}$，$f_{01}=f_{02}=1\,\mathrm{MHz}$。

    **三级同步**：$S_3=\sqrt{2^{1/3}-1}=\sqrt{0.2599}=0.5098$，每级 $B_i=20/0.5098=39.2\,\mathrm{kHz}$，$f_{01}=f_{02}=f_{03}=1\,\mathrm{MHz}$。

    **二级参差**：每级 $B_i=B/\sqrt2=14.1\,\mathrm{kHz}$，$f_{01}=f_0+B_i/2=1.007\,\mathrm{MHz}$，$f_{02}=f_0-B_i/2=0.993\,\mathrm{MHz}$。

    **三级参差**：中间级 $B_1=B=20\,\mathrm{kHz}$、$f_{01}=1\,\mathrm{MHz}$；两侧级 $B_2=B_3=B/2=10\,\mathrm{kHz}$，$f_{02}=f_0+(\sqrt3/2)(B/2)\approx1.0087\,\mathrm{MHz}$，$f_{03}\approx0.9913\,\mathrm{MHz}$。 $\square$

!!! example "例 6.3（接入方式对 Q 的影响）"
    回路 $f_0=10\,\mathrm{MHz}$、$Q_0=100$、$R_0=100\,\mathrm{k\Omega}$。信号源内阻 $R_s=10\,\mathrm{k\Omega}$ 经 $p_1=0.5$ 接入，负载 $R_L=5\,\mathrm{k\Omega}$ 经 $p_2=0.2$ 接入。求有载 Q 与通频带。

??? note "解答"
    折算后的源电阻与负载电阻为

    $$R_s'=\frac{R_s}{p_1^2}=\frac{10}{0.25}=40\,\mathrm{k\Omega},\qquad R_L'=\frac{R_L}{p_2^2}=\frac{5}{0.04}=125\,\mathrm{k\Omega}.$$

    由定理 2.3，

    $$Q_L=\frac{Q_0}{1+R_0/R_s'+R_0/R_L'}=\frac{100}{1+2.5+0.8}=\frac{100}{4.3}\approx23.3,$$

    故 $B=f_0/Q_L=10\,\mathrm{MHz}/23.3\approx429\,\mathrm{kHz}$。若直接接入（$p_1=p_2=1$），Q 将更低。 $\square$

## 习题

1. LC 并联回路 $f_0=10\,\mathrm{MHz}$、$C=56\,\mathrm{pF}$、$B=150\,\mathrm{kHz}$。求 $L$、$Q_0$ 与 $\Delta f=600\,\mathrm{kHz}$ 处的选择性；若要把 $B$ 展宽到 $300\,\mathrm{kHz}$，应在回路两端再并联多大的电阻？
2. 调幅收音机的中频放大器中心频率 $f_0=465\,\mathrm{kHz}$、总通频带 $B=10\,\mathrm{kHz}$。若采用二级同步调谐，求每级的通频带；若改用二级参差调谐，每级带宽与中心频率又为多少？
3. 单调谐放大器 $g_m'=4\,\mathrm{mS}$、$C'=100\,\mathrm{pF}$、$G'=0.1\,\mathrm{mS}$、$f_0=10\,\mathrm{MHz}$。求中心增益、通频带、有载 Q 与增益带宽积；若 $G'$ 增大一倍，上述各量如何变化？

??? note "习题答案"
    **1.** 由 $\omega_0=1/\sqrt{LC}$ 得 $L=1/[(2\pi\times10^7)^2\times56\times10^{-12}]\approx4.52\,\mu\mathrm{H}$。$Q_0=f_0/B=10^7/1.5\times10^5\approx66.7$。$\delta=600\,\mathrm{kHz}/10\,\mathrm{MHz}=0.06$，选择性 $-10\lg[1+(2\times66.7\times0.06)^2]\approx-18.1\,\mathrm{dB}$。谐振电阻 $R_0=Q_0/(\omega_0C)=66.7/(3.52\times10^{-3})\approx19.0\,\mathrm{k\Omega}$；带宽加倍需 Q 减半，即总电导加倍，应并联一只 $R=R_0\approx19.0\,\mathrm{k\Omega}$ 的电阻。

    **2.** 二级同步：$S_2=0.6436$，每级 $B_i=10/0.6436\approx15.5\,\mathrm{kHz}$，两级中心均为 $465\,\mathrm{kHz}$。二级参差：每级 $B_i=B/\sqrt2\approx7.07\,\mathrm{kHz}$，中心分别为 $465\pm3.54\,\mathrm{kHz}$，即约 $468.5\,\mathrm{kHz}$ 与 $461.5\,\mathrm{kHz}$。

    **3.** 中心增益 $g_m'/G'=4\times10^{-3}/1\times10^{-4}=40$（约 $32\,\mathrm{dB}$）；$B=G'/C'=10^{-4}/10^{-10}=1\times10^6\,\mathrm{rad/s}$，即约 $159\,\mathrm{kHz}$；$Q=\omega_0/B=(2\pi\times10^7)/10^6\approx62.8$；增益带宽积 $|A|B=g_m'/C'=4\times10^{-3}/10^{-10}=4\times10^7\,\mathrm{s^{-1}}$。$G'$ 加倍后中心增益减半为 $20$，带宽加倍为 $2\times10^6\,\mathrm{rad/s}$，Q 减半为 $31.4$，增益带宽积不变。

## 相关页面

- 先修：[双极型晶体管](bjt.md)、[场效应管](mosfet.md)、[频率响应与多级放大](frequency-response.md)
- 理论基础：[系统函数与频率响应](system-functions.md)、[频率响应与谐振](../../physics/circuits/frequency-resonance.md)
- 同源选频：[信号产生电路](oscillators.md) 的 LC 振荡器、[有源滤波电路](active-filters.md)
- 本区索引：[模拟电路](index.md)