# 小信号调谐放大器

调谐放大器以 LC 并联谐振回路为负载，只放大中心频率附近一个窄带内的信号，把选频与放大合并在同一级。通频带、选择性与稳定性相互牵制，设计时必须同时权衡。本页从二阶带通指标与 LC 回路出发，经接入折算和单调谐传递函数，过渡到多级同步调谐与窄带近似，最后讨论内反馈引起的稳定性问题；全页限于小信号、线性、窄带情形。

!!! tip "前置与后续"
    前置：[双极型晶体管](bjt.md) 与 [场效应管](mosfet.md) 的小信号模型，[频率响应与多级放大](frequency-response.md) 的通频带与多级带宽收缩。
    后续：[信号产生电路](oscillators.md) 的 LC 三点式振荡器沿用同一谐振回路，[有源滤波电路](active-filters.md) 用运放与 RC 实现集中选频。
    关联：[系统函数与频率响应](system-functions.md) 的零极点与伯德图，[频率响应与谐振](../circuits/frequency-resonance.md) 的二阶谐振。

## 1. 性能指标与二阶带通

理想调谐放大器只对中心频率附近的一段频带维持恒定增益，其余频带全部抑制；实际幅频特性只能做到边缘渐降。因此需要一组指标同时描述放大量、通带宽度、边缘陡度和幅度保持。先把这些指标定下来，再用二阶带通模型给出它们之间的关系。

!!! abstract "定义 1.1（调谐放大器与性能指标）"
    以 LC 并联谐振回路为负载的放大器称为**调谐放大器**（tuned amplifier），又称窄带带通放大器或选频放大器。记中心频率为 $f_0$、角频率 $\omega_0=2\pi f_0$，中心增益为 $|A_u(j\omega_0)|$；其指标为：
    
    - **通频带** $B=f_2-f_1$，其中 $|A_u(j2\pi f_1)|=|A_u(j2\pi f_2)|=|A_u(j\omega_0)|/\sqrt2$；
    - **选择性** $S=20\lg\dfrac{|A_u(j2\pi(f_0\pm\Delta f))|}{|A_u(j\omega_0)|}$，越负表示边缘下降越快；
    - **矩形系数** $K=\Delta f_{0.1}/B$，$\Delta f_{0.1}$ 为增益降到 $0.1|A_u(j\omega_0)|$ 时的带宽；
    - **品质因数** $Q=f_0/B$。

!!! abstract "定理 1.1（二阶带通的通频带与对数对称）"
    含原点零点与一对共轭极点的二阶带通函数（$A_r$ 为常数）
    
    $$A_u(s)=\frac{A_r s}{1+\dfrac{s}{Q\omega_0}+\dfrac{s^2}{\omega_0^2}}$$
    
    的中心频率为 $f_0=\omega_0/(2\pi)$，中心增益 $|A_u(j\omega_0)|=A_r\omega_0Q$，通频带 $B=f_0/Q$，两个 $-3\ \mathrm{dB}$ 边频为
    
    $$f_{1,2}=\frac{f_0}{2Q}\left(\sqrt{4Q^2+1}\mp1\right),$$
    
    且 $f_1f_2=f_0^2$，两边频在对数频率轴上关于 $f_0$ 对称。

??? note "推导"
    **目标**：由二阶带通函数导出中心增益、通频带 $B=f_0/Q$ 与边频乘积。
    
    **已知**：$A_u(s)$ 如题，记 $x=\omega/\omega_0$，半功率条件 $|A_u(j\omega)|^2=|A_u(j\omega_0)|^2/2$。
    
    **第一步**：$A_u(j\omega)=\dfrac{A_rj\omega}{1-x^2+jx/Q}$，故 $|A_u(j\omega)|^2=\dfrac{A_r^2\omega_0^2x^2}{(1-x^2)^2+x^2/Q^2}$；$x=1$ 时得 $|A_u(j\omega_0)|=A_r\omega_0Q$。
    
    **第二步**：半功率条件化为 $\dfrac{x^2}{(1-x^2)^2+x^2/Q^2}=\dfrac{Q^2}{2}$，即 $x=Q|1-x^2|$。
    
    **第三步**：$x<1$ 时解 $Qx^2+x-Q=0$ 得 $x_1=(\sqrt{4Q^2+1}-1)/(2Q)$；$x>1$ 时解 $Qx^2-x-Q=0$ 得 $x_2=(\sqrt{4Q^2+1}+1)/(2Q)$。故 $B=\dfrac{\omega_0}{2\pi}(x_2-x_1)=\dfrac{f_0}{Q}$。
    
    **第四步**：$x_1x_2=\dfrac{(\sqrt{4Q^2+1})^2-1}{4Q^2}=1$，即 $f_1f_2=f_0^2$。
    
    **结论**：二阶带通的形状只由 $f_0$ 与 $Q$ 决定；$Q$ 越大中心增益越高、通频带越窄，且两边频对数对称。$\square$

## 2. LC 并联谐振回路与接入方式

把负载换成 LC 并联回路后，增益随频率偏离中心迅速下降；谐振电阻 $R_0$ 决定中心增益，空载品质因数 $Q_0$ 决定通频带。信号源与负载若直接并在回路上，会分走回路电流，接入系数就是用来减轻这种加载的。

!!! abstract "定义 2.1（LC 并联回路的参数）"
    电感支路含损耗电阻 $r$ 的 LC 并联回路，其谐振角频率、空载品质因数与谐振电阻为
    
    $$\omega_0=\frac{1}{\sqrt{LC}},\qquad Q_0=\frac{\omega_0L}{r}=\frac{1}{r}\sqrt{\frac{L}{C}},\qquad R_0=Q_0^2r=Q_0\omega_0L=\frac{Q_0}{\omega_0C}.$$
    
    谐振时回路阻抗最大且为纯电阻 $R_0$：$\omega>\omega_0$ 时呈容性，$\omega<\omega_0$ 时呈感性。

!!! abstract "定理 2.1（窄带下的回路阻抗与通频带）"
    在 $Q_0\gg1$、$|\delta|\ll1$ 时，记归一化失谐 $\delta=(\omega-\omega_0)/\omega_0$，回路阻抗与模为
    
    $$Z(j\omega)\approx\frac{R_0}{1+j2Q_0\delta},\qquad |Z(j\omega)|\approx\frac{R_0}{\sqrt{1+(2Q_0\delta)^2}},$$
    
    相角 $\varphi_Z\approx-\arctan(2Q_0\delta)$，通频带 $B=f_0/Q_0$；在 $\delta=\pm1/(2Q_0)$ 处 $|Z|=R_0/\sqrt2$、$\varphi_Z=\mp45^\circ$。

??? note "推导"
    **目标**：导出窄带阻抗式、相角与通频带。
    
    **已知**：(1) 回路导纳 $Y(j\omega)=\dfrac{1}{r+j\omega L}+j\omega C$；(2) $\omega_0=1/\sqrt{LC}$、$Q_0=\omega_0L/r$、$R_0=\omega_0^2L^2/r$；(3) $\omega=\omega_0(1+\delta)$，$Q_0\gg1$、$|\delta|\ll1$。
    
    **第一步**：$Q_0\gg1$ 时 $r^2+\omega_0^2L^2\approx\omega_0^2L^2$，故在谐振点附近 $Y\approx\dfrac{1}{R_0}+j\left(\omega C-\dfrac{1}{\omega L}\right)$。
    
    **第二步**：电纳在 $\omega_0$ 处为零，斜率 $C+\dfrac{1}{\omega_0^2L}=2C$，故 $\omega C-\dfrac{1}{\omega L}\approx2\omega_0C\delta=\dfrac{2Q_0\delta}{R_0}$。
    
    **第三步**：$Z\approx\dfrac{R_0}{1+j2Q_0\delta}$，取模、相角得上述二式；$|Z|$ 降到 $R_0/\sqrt2$ 需 $2Q_0|\delta|=1$，故 $B=\dfrac{\omega_0}{2\pi}\cdot\dfrac{1}{Q_0}=\dfrac{f_0}{Q_0}$。
    
    **结论**：窄带内 LC 回路等效为中心频率 $f_0$、品质因数 $Q_0$ 的二阶带通；$Q_0\gg1$ 保证只留一次电纳项，$|\delta|\ll1$ 保证线性化。$\square$

!!! abstract "定理 2.2（接入系数与有载品质因数）"
    设负载 $R_L$ 与电抗 $X_2$ 并联后，再与电抗 $X_1$ 串联接在回路两端，接入系数 $p=\dfrac{X_2}{X_1+X_2}$；对电容分压 $p=\dfrac{C_1}{C_1+C_2}$，对电感分压 $p=\dfrac{L_2}{L_1+L_2}$，对变压器 $p=\dfrac{n_2}{n_1}$。在 $R_L\gg|X_2|$ 下，负载折算到回路全端的等效并联电阻为
    
    $$R_L'=\frac{R_L}{p^2}.$$
    
    电抗按 $X'=X/p^2$ 折算，电流源按 $I_s'=pI_s$ 折算。若纯电阻信号源 $R_s$ 经 $p_s$、纯电阻负载 $R_L$ 经 $p_L$ 接入，回路总电导与有载品质因数为
    
    $$G'=\frac{1}{R_0}+\frac{p_s^2}{R_s}+\frac{p_L^2}{R_L},\qquad Q_L=\frac{Q_0}{1+p_s^2R_0/R_s+p_L^2R_0/R_L},\qquad B=\frac{f_0}{Q_L}.$$

??? note "推导"
    **目标**：导出 $R_L'=R_L/p^2$ 与 $Q_L$、$B$ 的表达式。
    
    **已知**：(1) $R_L\parallel jX_2$ 在 $R_L\gg|X_2|$ 下串化为 $r=X_2^2/R_L$ 与 $jX_2$ 串联；(2) 空载 $Q_0=\omega_0CR_0$；(3) 折算后的源、负载与 $R_0$ 并联，$G_0=1/R_0$。
    
    **第一步**：$jX_1$ 与 $jX_2$ 同性质，串联电抗为 $j(X_1+X_2)$，串联合并后 $Q=(X_1+X_2)/r\gg1$；折回并联得 $R_L'=\dfrac{(X_1+X_2)^2}{r}=\dfrac{R_L}{p^2}$。
    
    **第二步**：$G'=\dfrac{1}{R_0}+\dfrac{p_s^2}{R_s}+\dfrac{p_L^2}{R_L}$。
    
    **第三步**：有载 $Q_L=\dfrac{\omega_0C}{G'}$，而 $Q_0=\omega_0CR_0=\dfrac{\omega_0C}{G_0}$，故 $\dfrac{Q_L}{Q_0}=\dfrac{G_0}{G'}=\dfrac{1}{1+p_s^2R_0/R_s+p_L^2R_0/R_L}$，$B=f_0/Q_L$。
    
    **结论**：$p<1$ 时 $R_L'$ 被放大 $1/p^2$ 倍，加载减弱；$Q_L<Q_0$，通频带展宽；$p$ 太小又会降低耦合与增益，需折中。$\square$

## 3. 单调谐放大器

把 LC 回路放在共射（或共源）晶体管的集电极，就得到单调谐放大器。高频时晶体管参数为复数，用 $y$ 参数描述最方便：$y_{22}=g_{22}+jb_{22}$ 为输出导纳，$y_{21}=g_{21}+jb_{21}$ 为正向转移导纳。

!!! abstract "定理 3.1（单调谐放大器的传递函数与指标）"
    在单向化近似下，晶体管输出导纳 $y_{22}$、负载导纳 $y_L=g_L+jb_L$ 经接入系数 $p_1$（晶体管侧）与 $p_2$（负载侧）折合到 LC 回路，回路自身谐振电导 $G_0=1/R_0$，正向转移导纳 $y_{21}$。在 $Q_L\gg1$ 下把中心频率附近的折算电纳视为常数，总电容、总电导与折合跨导为
    
    $$C'=C+\frac{p_1^2b_{22}+p_2^2b_L}{\omega_0},\qquad G'=G_0+p_1^2g_{22}+p_2^2g_L,\qquad g_m'=p_1g_{21}.$$
    
    单调谐放大器的电压传递函数为
    
    $$A_u(s)=\frac{-g_m'}{G'+sC'+1/(sL)}=\frac{-(g_m'/C')s}{s^2+(G'/C')s+1/(LC')}.$$
    
    于是 $\omega_0=1/\sqrt{LC'}$，中心增益 $|A_u(j\omega_0)|=g_m'/G'$，有载品质因数 $Q_L=\omega_0C'/G'$，通频带 $B=f_0/Q_L=G'/(2\pi C')$，增益带宽积 $|A_u(j\omega_0)|B=g_m'/(2\pi C')$。

??? note "推导"
    **目标**：导出传递函数、中心增益、$Q_L$、$B$ 与增益带宽积。
    
    **已知**：设输入、输出相量为 $\dot U_i$、$\dot U_o$；(1) 输出节点由电流源 $g_m'\dot U_i$ 驱动，负载为 $G'$、$C'$、$L$ 并联；(2) $s$ 域中电感阻抗为 $sL$、电容为 $1/(sC')$；(3) 输出电压与电流方向取负号表示反相。
    
    **第一步**：输出节点 KCL 为 $\left(G'+sC'+\dfrac{1}{sL}\right)\dot U_o=-g_m'\dot U_i$，故 $A_u(s)=-\dfrac{g_m'}{G'+sC'+1/(sL)}$。
    
    **第二步**：分子分母同乘 $s/C'$，得 $A_u(s)=\dfrac{-(g_m'/C')s}{s^2+(G'/C')s+1/(LC')}$。
    
    **第三步**：与 $s^2+(\omega_0/Q_L)s+\omega_0^2$ 对照，$\omega_0^2=1/(LC')$、$\omega_0/Q_L=G'/C'$，故 $Q_L=\omega_0C'/G'$、$B=f_0/Q_L=G'/(2\pi C')$。
    
    **第四步**：$s=j\omega_0$ 时分母实部为零，$|A_u(j\omega_0)|=g_m'/G'$，乘 $B$ 得增益带宽积 $g_m'/(2\pi C')$。
    
    **结论**：中心频率与通频带由回路元件和折合导纳共同决定；增益带宽积只由 $g_m'/C'$ 决定，与 $Q_L$ 无关，但该结论以单向化近似与 $Q_L\gg1$ 为前提。$\square$

场效应管的输出电阻很大，LC 回路可直接接在漏极而不必抽头；在同样的单向化近似下，其高频模型给出同形传递函数，只需以 $g_m$、$G_L+G_{ds}$ 与含 $C_{gd}$、$C_{ds}$ 的总电容代入。源内阻为零时输入回路的 $R_g$、$C_{gs}$ 不影响 $A_u$，但影响源电压增益并引入额外极点。

## 4. 多级调谐与窄带近似

多级调谐放大器用来提高总增益，代价是级联后通频带收缩、选择性变好。单级本身是二阶带通，$n$ 级级联后成为 $2n$ 阶；直接做高阶计算很繁琐，而 $Q_L\gg1$ 时中心频率附近可用单极点近似，使多级计算回到熟悉的一阶形式。

!!! abstract "定理 4.1（单调谐放大器的窄带近似）"
    对定理 3.1 的单调谐放大器，记 $B_\omega=2\pi B=G'/C'$。在 $Q_L\gg1$、$|\omega-\omega_0|\ll\omega_0$ 时，其传递函数与幅频特性近似为
    
    $$A_u(s)\approx-\frac{g_m'}{2C'}\frac{1}{s+B_\omega/2-j\omega_0},\qquad |A_u(j\omega)|\approx\frac{g_m'}{2C'}\frac{1}{\sqrt{(B_\omega/2)^2+(\omega-\omega_0)^2}}.$$
    
    中心增益仍为 $g_m'/G'$，通频带仍为 $B$。

??? note "推导"
    **目标**：由二阶带通导出单极点近似，并核对中心增益与通频带。
    
    **已知**：(1) $A_u(s)=-\dfrac{(g_m'/C')s}{s^2+(G'/C')s+1/(LC')}$；(2) $B_\omega=G'/C'$、$Q_L\gg1$、$|\omega-\omega_0|\ll\omega_0$。
    
    **第一步**：分母极点 $p,p^*=-\dfrac{B_\omega}{2}\pm j\sqrt{\omega_0^2-(B_\omega/2)^2}\approx-\dfrac{B_\omega}{2}\pm j\omega_0$。
    
    **第二步**：在 $s=j\omega$、$\omega\approx\omega_0$ 附近，$s\approx j\omega_0$，$s-p^*\approx j2\omega_0$，故 $A_u(s)\approx-\dfrac{(g_m'/C')j\omega_0}{(s-p)j2\omega_0}=-\dfrac{g_m'}{2C'}\dfrac{1}{s+B_\omega/2-j\omega_0}$。
    
    **第三步**：取模得幅频近似；$\omega=\omega_0$ 时为 $\dfrac{g_m'/(2C')}{B_\omega/2}=\dfrac{g_m'}{C'B_\omega}=\dfrac{g_m'}{G'}$，与原中心增益一致；降到 $1/\sqrt2$ 时 $|\omega-\omega_0|=B_\omega/2$，全宽仍为 $B_\omega$，即 $B$。
    
    **结论**：窄带近似把二阶带通化为一个复数极点；因子 $1/2$ 来自原点零点与共轭极点的幅度合并，使多级级联可作幂次计算。$\square$

!!! abstract "定理 4.2（同步调谐多级放大器的带宽收缩）"
    $n$ 级完全相同、中心频率 $f_0$、单级通频带 $B_1$（单级品质因数 $Q_1=f_0/B_1$）的单调谐放大器级联，总中心频率不变，总通频带与相对选择性为
    
    $$B_n=B_1\sqrt{2^{1/n}-1},\qquad 20\lg\frac{|A_u(j2\pi(f_0+\Delta f))|}{|A_u(j2\pi f_0)|}=-10n\lg\left[1+\left(\frac{2\Delta f}{B_1}\right)^2\right],$$
    
    总品质因数 $Q_n=Q_1/\sqrt{2^{1/n}-1}$。记 $S_n=\sqrt{2^{1/n}-1}$，则 $B_n=B_1S_n$、$Q_n=Q_1/S_n$。

??? note "推导"
    **目标**：导出同步调谐 $n$ 级的总通频带与选择性公式。
    
    **已知**：(1) 定理 4.1 给出单级幅频 $|A_1(j\omega)|=\dfrac{A_0}{\sqrt{(B_{\omega,1}/2)^2+(\omega-\omega_0)^2}}$，$A_0=g_m'/(2C')$，$B_{\omega,1}=2\pi B_1$；(2) 各级中心频率与通频带相同；(3) 级间忽略相互加载，记级联后的总幅频为 $A(j\omega)$；(4) 记 $\Delta\omega=2\pi\Delta f$。
    
    **第一步**：$|A(j\omega)|=|A_1(j\omega)|^n$，中心值 $|A(j\omega_0)|=A_0^n/(B_{\omega,1}/2)^n$。
    
    **第二步**：半功率条件 $[(B_{\omega,1}/2)^2+\Delta\omega^2]^{n/2}=\sqrt2\,(B_{\omega,1}/2)^n$，解得 $\Delta\omega^2=(B_{\omega,1}/2)^2(2^{1/n}-1)$。
    
    **第三步**：$B_n=\dfrac{2|\Delta\omega|}{2\pi}=B_1\sqrt{2^{1/n}-1}$，$Q_n=\dfrac{f_0}{B_n}=\dfrac{Q_1}{\sqrt{2^{1/n}-1}}$。
    
    **第四步**：代入幅值比，
    
    $$20\lg\frac{|A(j(\omega_0+\Delta\omega))|}{|A(j\omega_0)|}=20\lg\left[\frac{(B_{\omega,1}/2)^2}{(B_{\omega,1}/2)^2+\Delta\omega^2}\right]^{n/2}=-10n\lg\left[1+\left(\frac{2\Delta\omega}{B_{\omega,1}}\right)^2\right]=-10n\lg\left[1+\left(\frac{2\Delta f}{B_1}\right)^2\right].$$
    
    **结论**：同步调谐以带宽换选择性；级数越多，收缩因子 $\sqrt{2^{1/n}-1}$ 越小。$\square$

同步调谐把各级中心频率取成一样；**参差调谐**则把各级中心频率错开，让一个较宽的总通频带由几个错位的单级拼接而成。二级最平坦安排取每级 $B_i=B/\sqrt2$、中心 $f_0\pm B_i/2$，合成 $B=\sqrt2B_i$；三级最平坦为中间级 $B$、中心 $f_0$，两侧级 $B/2$、中心 $f_0\pm(\sqrt3/2)(B/2)$。同一总带宽下，参差调谐的边沿比同步调谐更陡，但增益与调谐也更复杂。

## 5. 稳定性与集中选频

LC 负载是电抗性的，晶体管集电结电容又把输出回路与输入回路耦合起来。在中心频率以下，输出回路呈感性，这种内反馈在输入端产生负电导，使电路有自激的可能。

!!! abstract "定理 5.1（内反馈引起的输入负电导）"
    共射晶体管集电极接导纳 $Y_L=G_L+jB_L$ 的 LC 回路，集电结电容为 $C_c$，跨导为 $g_m$。在 $|Y_L|\gg\omega C_c$ 下，从输入端看入的导纳近似为
    
    $$Y_i'\approx j\omega C_c\left(1+\frac{g_m}{Y_L}\right)=\frac{\omega C_cg_mB_L}{G_L^2+B_L^2}+j\omega C_c\left(1+\frac{g_mG_L}{G_L^2+B_L^2}\right).$$
    
    $\omega<\omega_0$ 时 $B_L<0$，实部为负，等效为负电导；$\omega>\omega_0$ 时 $B_L>0$，实部为正。负电导可抵消输入回路损耗而自激。

??? note "推导"
    **目标**：导出 $Y_i'$ 及其实部的符号。
    
    **已知**：设输入电压相量为 $\dot U$、输出电压为 $\dot U_o$、输入电流为 $\dot I$；(1) 集电极 KCL $\dot U_oY_L+(\dot U_o-\dot U)sC_c+g_m\dot U=0$；(2) 输入电流 $\dot I=(\dot U-\dot U_o)sC_c$；(3) $|Y_L|\gg\omega C_c$；(4) $\omega<\omega_0$ 时 LC 回路呈感性，$B_L<0$。
    
    **第一步**：由 KCL 得 $\dot U_o/\dot U=(sC_c-g_m)/(Y_L+sC_c)$，故 $Y_i'=\dfrac{\dot I}{\dot U}=sC_c\left(1-\dfrac{sC_c-g_m}{Y_L+sC_c}\right)=sC_c\dfrac{Y_L+g_m}{Y_L+sC_c}$。
    
    **第二步**：分母近似为 $Y_L$，$Y_i'\approx sC_c\left(1+\dfrac{g_m}{Y_L}\right)$。令 $s=j\omega$、$Y_L=G_L+jB_L$ 并有理化即得题式。
    
    **第三步**：实部 $G_i'=\omega C_cg_mB_L/(G_L^2+B_L^2)$；$\omega<\omega_0$ 时 $B_L<0$ 故 $G_i'<0$，$\omega>\omega_0$ 时 $B_L>0$ 故 $G_i'>0$。$G_i'$ 与输入回路电导相抵时总电导可降为零以下，满足自激条件。
    
    **结论**：共射调谐放大器在中心频率以下存在由 $C_c$ 内反馈引起的负电导，需减小反馈或隔离输出回路；$|Y_L|\gg\omega C_c$ 是近似成立的条件。$\square$

**共基**组态内反馈小、截止频率高、输入电阻低，适合做隔离级。把共射与共基串成**共射-共基级联**（cascode）调谐放大器，共射管提供跨导，共基管把输出回路与输入回路隔离，从而抑制上述负电导；输入与输出各接一个 LC 回路时传递函数为四阶带通，可按两级单调谐或二级参差调谐设计。

另一条路线是**集中选频式**：宽带放大器（负载多为纯电阻）负责增益，选频由单独的 LC、石英晶体、陶瓷或声表面波滤波器完成。放大与选频分开后电路稳定性好、频率特性易调，代价是插入损耗与体积。

## 例题

!!! example "例 6.1（分析：Q 值与选择性、通频带）"
    LC 并联回路 $f_0=1\ \mathrm{MHz}$、$Q_0=100$，接理想电流源。求通频带与 $\Delta f=10\ \mathrm{kHz}$ 处的选择性；若 $Q_0$ 降为 $20$，结果如何？

??? note "解答"
    由定理 2.1，$B=f_0/Q_0=1\ \mathrm{MHz}/100=10\ \mathrm{kHz}$。$\Delta f=10\ \mathrm{kHz}$ 时 $\delta=\Delta f/f_0=0.01$，选择性
    
    $$S=-10\lg\left[1+(2Q_0\delta)^2\right]=-10\lg\left[1+(2\times100\times0.01)^2\right]=-10\lg5\approx-7.0\ \mathrm{dB}.$$
    
    若 $Q_0=20$，则 $B=50\ \mathrm{kHz}$，$S=-10\lg[1+(2\times20\times0.01)^2]=-10\lg1.16\approx-0.64\ \mathrm{dB}$。$Q_0$ 越小，边沿下降越慢、选择性越差，但通频带越宽。$\square$

!!! example "例 6.2（设计：多级调谐）"
    要求多级调谐放大器的中心频率 $f_0=1\ \mathrm{MHz}$、总通频带 $B=20\ \mathrm{kHz}$。分别求二级同步、三级同步、二级参差、三级参差时各单级的中心频率与通频带。

??? note "解答"
    **二级同步**：$S_2=\sqrt{\sqrt2-1}\approx0.6436$，每级 $B_i=B/S_2\approx31.1\ \mathrm{kHz}$，$f_{01}=f_{02}=1\ \mathrm{MHz}$。
    
    **三级同步**：$S_3=\sqrt{2^{1/3}-1}\approx0.5098$，每级 $B_i\approx39.2\ \mathrm{kHz}$，$f_{01}=f_{02}=f_{03}=1\ \mathrm{MHz}$。
    
    **二级参差**：每级 $B_i=B/\sqrt2\approx14.1\ \mathrm{kHz}$，$f_{01}=1.007\ \mathrm{MHz}$，$f_{02}=0.993\ \mathrm{MHz}$。
    
    **三级参差**：中间级 $B_1=B=20\ \mathrm{kHz}$、中心 $f_{01}=1\ \mathrm{MHz}$；两侧级 $B_2=B_3=B/2=10\ \mathrm{kHz}$，$f_{02}=f_0+(\sqrt3/2)(B/2)\approx1.0087\ \mathrm{MHz}$，$f_{03}\approx0.9913\ \mathrm{MHz}$。$\square$

## 习题

1. LC 并联回路 $f_0=10\ \mathrm{MHz}$、$C=56\ \mathrm{pF}$、通频带 $B=150\ \mathrm{kHz}$。求 $L$、$Q_0$；若要把 $B$ 展宽到 $300\ \mathrm{kHz}$，应在回路两端再并联多大的电阻？
2. 单调谐放大器 $g_m'=4\ \mathrm{mS}$、$C'=100\ \mathrm{pF}$、$G'=0.1\ \mathrm{mS}$、$f_0=10\ \mathrm{MHz}$。求中心增益、通频带、有载品质因数与增益带宽积；若 $G'$ 增大一倍，上述各量如何变化？

??? note "习题答案"
    **1.** 由 $\omega_0=1/\sqrt{LC}$ 得 $L=1/[(2\pi\times10^7)^2\times56\times10^{-12}]\approx4.52\ \mathrm{\mu H}$。$Q_0=f_0/B=10^7/(1.5\times10^5)\approx66.7$。谐振电阻 $R_0=Q_0/(\omega_0C)=66.7/(3.52\times10^{-3})\approx19.0\ \mathrm{k\Omega}$；通频带加倍需等效品质因数减半，即总电导加倍，应并联一只 $R=R_0\approx19.0\ \mathrm{k\Omega}$ 的电阻。
    
    **2.** 中心增益 $|A_u(j\omega_0)|=g_m'/G'=4\times10^{-3}/1\times10^{-4}=40$（$20\lg40\approx32\ \mathrm{dB}$）；$B=G'/(2\pi C')=10^{-4}/(2\pi\times10^{-10})\approx159\ \mathrm{kHz}$；$Q_L=f_0/B\approx10\ \mathrm{MHz}/159\ \mathrm{kHz}\approx62.8$；增益带宽积 $|A_u|B=g_m'/(2\pi C')=4\times10^{-3}/(2\pi\times10^{-10})\approx6.37\times10^6\ \mathrm{Hz}$。$G'$ 加倍后中心增益减半为 $20$（约 $26\ \mathrm{dB}$），通频带加倍为 $318\ \mathrm{kHz}$，$Q_L$ 减半为 $31.4$，增益带宽积不变。

## 相关页面

- 先修：[双极型晶体管](bjt.md) 与 [场效应管](mosfet.md) 的小信号模型，[频率响应与多级放大](frequency-response.md) 的通频带与多级带宽收缩，[系统函数与频率响应](system-functions.md) 的零极点与伯德图。
- 后续/对照：[信号产生电路](oscillators.md) 的 LC 三点式振荡器沿用同一谐振回路，[有源滤波电路](active-filters.md) 用运放与 RC 实现集中选频，[频率响应与谐振](../circuits/frequency-resonance.md) 的二阶谐振。
- 本区索引：[模拟电子技术](index.md)：阅读顺序与页面清单。
