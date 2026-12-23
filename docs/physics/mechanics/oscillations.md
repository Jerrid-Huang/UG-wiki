# 小振动与简正模

几乎所有稳定平衡附近都像抛物线：势能展开到二阶，剩下的是一条线性弹簧。于是从单摆、分子骨架到晶格振动，同一个线性方程在不同自由度上反复出现，差别只在矩阵的阶数与对称性。本页先讲清单自由度的简谐、阻尼与受迫振动，再用相空间线性化给出稳定性判据，然后把多自由度小振动化为质量矩阵与刚度矩阵的特征值问题，得到简正模与拍，最后用 Mathieu 方程说明参数共振。

!!! tip "前置与后续"
    - 前置：[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 中的拉格朗日方程与广义坐标；[线性方程组](../../math/ode/ode-systems.md) 中的二阶常系数方程与相平面。
    - 后续：[中心力场与开普勒问题](central-force.md) 把有效势在圆轨道极小点展开到二阶，给出径向小振动的频率。

## 1. 单自由度：简谐、阻尼与受迫振动

势阱底部的小振动之所以能一概而论，是因为在极小点处一阶导数消失，最低阶的非平凡项必然是二次项。只要振幅足够小，三次以上的项就无关紧要，剩下的工作是解一个二阶常系数线性方程，再看阻力与周期外力加入后解的形状。

!!! abstract "定义 1.1（小振动与简谐振子）"
    取惯性系，单自由度坐标为 $q$，规定 $q$ 增大的方向为正；系统质量为 $m>0$，势能 $V(q)$ 在 $q=q_*$ 处取严格极小，即 $V'(q_*)=0$、$V''(q_*)=k>0$。记 $x=q-q_*$，设 $V$ 在 $q_*$ 附近三阶连续可导；只保留二次项所得运动称**小振动**，$\omega_0=\sqrt{k/m}$ 称**自然频率**，其解称**简谐振动**，$E=\frac12m\dot x^2+\frac12kx^2$ 称**振动能量**并沿解守恒；近似条件为 $|x|$ 足够小，使 $O(x^3)$ 项远小于二次项。此时

    $$T=\frac12m\dot x^2,\qquad V=V_0+\frac12V''(q_*)x^2+O(x^3),\qquad m\ddot x+kx=0 .$$

!!! abstract "定理 1.1（简谐解与等时性）"
    在定义 1.1 的二次近似下，$k,m>0$。方程 $m\ddot x+kx=0$ 的一切解可写成 $x=A\cos(\omega_0t+\varphi)$，其中 $A\ge0$；$A>0$ 时初值 $x_0=x(0)$、$v_0=\dot x(0)$ 通过下式唯一确定 $A$ 与 $\varphi\in[0,2\pi)$，而 $x_0=v_0=0$ 时 $x\equiv0$、相位任意；周期 $T=2\pi/\omega_0$ 与振幅无关（**等时性**）：

    $$A=\sqrt{x_0^2+\left(\frac{v_0}{\omega_0}\right)^2},\qquad \cos\varphi=\frac{x_0}{A},\quad \sin\varphi=-\frac{v_0}{\omega_0A}.$$

??? note "证明"
    **要证**：解的形状、$A>0$ 时振幅与相位由初值确定、周期与振幅无关。

    **已知**：（i）$m,k>0$，故 $\omega_0=\sqrt{k/m}\ne0$；（ii）$\cos\omega_0t$ 与 $\sin\omega_0t$ 代入方程成立，其 Wronskian 为 $\omega_0\ne0$，二者线性无关；（iii）二阶线性齐次方程的解空间是二维的。

    **第一步（通解）**：由（ii）（iii），任一解可写成 $x=C_1\cos\omega_0t+C_2\sin\omega_0t$。

    **第二步（合成振幅与相位）**：取 $A=\sqrt{C_1^2+C_2^2}$；$A>0$ 时令 $\cos\varphi=C_1/A$、$\sin\varphi=-C_2/A$，则 $x=A\cos(\omega_0t+\varphi)$；$A=0$ 时 $x\equiv0$。

    **第三步（初值与周期）**：$t=0$ 给出 $C_1=x_0$、$C_2=v_0/\omega_0$，代入第二步得 $A$ 与 $\cos\varphi,\sin\varphi$，从而唯一确定 $\varphi\in[0,2\pi)$；$\cos(\omega_0t+\varphi)$ 的周期只由 $\omega_0$ 决定，与 $A$ 无关。

    **结论**：振幅由初值定，周期由 $m,k$ 定。$\square$

!!! abstract "定义 1.2（阻尼振动与受迫振动）"
    取惯性系 $Ox$ 轴，位移 $x$ 从平衡位置量起、向右为正。质量为 $m>0$ 的滑块除回复力 $-kx$ 外，受阻力 $-c\dot x$（$c>0$）或周期外力 $F_0\cos\omega t$（$F_0>0$、$\omega>0$）；其中 $\gamma=c/(2m)>0$ 称**衰减率**，$\zeta=\gamma/\omega_0$ 称**阻尼比**（$\zeta>0$，无量纲），$Q=1/(2\zeta)=\omega_0/(2\gamma)$ 称**品质因数**，欠阻尼时 $\omega_d=\sqrt{\omega_0^2-\gamma^2}$ 称**阻尼频率**。两种方程分别为

    $$m\ddot x+2m\gamma\dot x+kx=0,\qquad m\ddot x+2m\gamma\dot x+kx=F_0\cos\omega t.$$

!!! abstract "定理 1.2（三种阻尼形态）"
    在定义 1.2 的齐次方程中设 $k,m,\gamma>0$，特征方程 $\lambda^2+2\gamma\lambda+\omega_0^2=0$ 的根为 $\lambda_\pm=-\gamma\pm\sqrt{\gamma^2-\omega_0^2}$。于是：（1）$\gamma<\omega_0$（欠阻尼）时 $x=\mathrm e^{-\gamma t}(C_1\cos\omega_dt+C_2\sin\omega_dt)$，相邻两次同方向过零点间隔 $2\pi/\omega_d$，其间振幅缩为 $\mathrm e^{-2\pi\gamma/\omega_d}$ 倍；（2）$\gamma=\omega_0$（临界阻尼）时 $x=(C_1+C_2t)\mathrm e^{-\omega_0t}$；（3）$\gamma>\omega_0$（过阻尼）时 $x=C_1\mathrm e^{\lambda_+t}+C_2\mathrm e^{\lambda_-t}$。三种情形都有 $x\to0$，且临界与过阻尼时至多经过平衡位置一次。

??? note "证明"
    **要证**：三种解式、临界与过阻尼至多过零一次、三种情形 $x\to0$。

    **已知**：（i）$\lambda_\pm$ 由特征方程给出，$\lambda_++\lambda_-=-2\gamma$、$\lambda_+\lambda_-=\omega_0^2$；（ii）$\gamma<\omega_0$ 时 $\lambda_\pm=-\gamma\pm\mathrm i\omega_d$ 为共轭复根；（iii）$\gamma\ge\omega_0$ 时两根为负实数或重根 $-\omega_0$。

    **第一步（按判别式分类）**：判别式 $\gamma^2-\omega_0^2$ 的符号把根分为共轭复根、重根与两个实根，分别给出（1）（2）（3）的解式。

    **第二步（欠阻尼）**：$\mathrm e^{-\gamma t}\cos\omega_dt$ 与 $\mathrm e^{-\gamma t}\sin\omega_dt$ 线性无关，组合即（1）；过零点由 $\cos(\omega_dt-\varphi)=0$ 给出，相邻同方向零点间隔 $2\pi/\omega_d$，振幅比 $\mathrm e^{-2\pi\gamma/\omega_d}$。

    **第三步（$\gamma\ge\omega_0$ 与衰减）**：由（iii）两根为负实数；重根时补一个线性无关解 $t\mathrm e^{-\omega_0t}$。对（2）（3）求导，导数的零点至多一个；若两次过零，由 Rolle 定理需两个极值，矛盾，故至多经过平衡位置一次。三种解中每一项都含 $\mathrm e^{-\omega t}$（$\omega>0$）因子，故 $x\to0$。

    **结论**：阻力的大小只决定返回方式，$\gamma=\omega_0$ 是振荡与不振荡的分界。$\square$

!!! abstract "定理 1.3（受迫振动的稳态响应与共振峰）"
    在定义 1.2 的受迫方程中设 $m,k,\gamma>0$。当 $t\to\infty$ 时一切解趋于 $x=A(\omega)\cos(\omega t-\delta)$，其中 $A(\omega)>0$、$\delta\in(0,\pi)$；当 $\gamma<\omega_0/\sqrt2$ 时，$A$ 在 $\omega_r=\sqrt{\omega_0^2-2\gamma^2}<\omega_0$ 处取极大 $A_{\max}=(F_0/m)\big/\big(2\gamma\sqrt{\omega_0^2-\gamma^2}\big)$（$\omega_r$ 称**峰值频率**），而 $\gamma\ll\omega_0$ 时 $A_{\max}\approx QF_0/k$；当 $\gamma\ge\omega_0/\sqrt2$ 时 $A$ 随 $\omega$ 单调减，无峰。$A$ 与 $\delta$ 由下式给出：

    $$A(\omega)=\frac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+4\gamma^2\omega^2}},\qquad \tan\delta=\frac{2\gamma\omega}{\omega_0^2-\omega^2}.$$

??? note "证明"
    **要证**：稳态响应 $A(\omega)$、相位差 $\delta$、峰位 $\omega_r$、峰高 $A_{\max}$ 与 $Q$ 倍渐近。

    **已知**：（i）定理 1.2 表明齐次解按 $\mathrm e^{-\gamma t}$ 衰减，故 $t\to\infty$ 时只剩受迫特解；（ii）线性方程可对复形式求解，$\operatorname{Re}(\mathrm e^{\mathrm i\omega t})=\cos\omega t$；（iii）$k=m\omega_0^2$，$Q=\omega_0/(2\gamma)$。

    **第一步（复数特解）**：设 $x=\operatorname{Re}(X\mathrm e^{\mathrm i\omega t})$，代入方程并约去 $\mathrm e^{\mathrm i\omega t}$，得 $(-\omega^2+2\mathrm i\gamma\omega+\omega_0^2)X=F_0/m$。

    **第二步（取模与辐角）**：$X=\frac{F_0/m}{(\omega_0^2-\omega^2)+2\mathrm i\gamma\omega}$，故 $|X|=A(\omega)$、$\arg X=-\delta$ 且 $\tan\delta=2\gamma\omega/(\omega_0^2-\omega^2)$；因 $2\gamma\omega>0$，$X$ 的虚部为负，故 $\delta\in(0,\pi)$，稳态解为 $A\cos(\omega t-\delta)$。

    **第三步（峰位与峰高）**：令 $u=\omega^2$，极小化 $D(u)=(\omega_0^2-u)^2+4\gamma^2u$；$D'(u)=0$ 给出 $u=\omega_0^2-2\gamma^2$，$D''=2>0$，故 $\gamma<\omega_0/\sqrt2$ 时 $\omega_r=\sqrt{\omega_0^2-2\gamma^2}$ 为峰值频率，否则 $D'$ 在 $u>0$ 上无零点、$A$ 单调减；代回得 $A_{\max}$。由（iii），$A_{\max}=\frac{QF_0}{k}\frac{\omega_0}{\sqrt{\omega_0^2-\gamma^2}}$，$\gamma\ll\omega_0$ 时约 $QF_0/k$。

    **结论**：稳态响应的频率依赖只由 $\omega_0,\gamma,\omega$ 决定；在 $F_0/m$ 固定时峰高 $\propto1/\gamma$，峰位低于 $\omega_0$。$\square$

小振动的适用条件是 $|x|$ 小到 $O(x^3)$ 可忽略：例如单摆 $V(\theta)=-mgl\cos\theta$（摆长 $l$，$g$ 为重力加速度），在 $\theta_*=0$ 附近 $V\approx\frac12mgl\theta^2$，其中用到 $\sin\theta\approx\theta$，只在 $\theta\ll1$ 时成立。欠阻尼时阻力使振荡频率变为 $\omega_d$、峰高降低；有峰时受迫峰位 $\omega_r$ 低于自然频率 $\omega_0$，只有在 $\gamma\ll\omega_0$ 时二者才近似相等。

## 2. 相空间与稳定性

把一个二阶方程写成一阶方程组后，初值问题在 $(x,\dot x)$ 平面上确定一族轨道；平衡点附近不看具体解，只看线性化矩阵的特征值，就能判断小扰动是增长、衰减还是绕圈。对非线性系统，双曲平衡点的类型由线性化决定，非双曲情形则需要看高阶项。

!!! abstract "定义 2.1（相平面、不动点与线性化矩阵）"
    对 $\ddot x=f(x,\dot x)$，取 $\boldsymbol z=(x,\dot x)^{\mathsf T}$，写成 $\dot{\boldsymbol z}=\boldsymbol F(\boldsymbol z)$；$(x,\dot x)$ 平面称**相平面**，$\boldsymbol F(\boldsymbol z_*)=0$ 的点称**不动点**（平衡点）。称 $J=\partial\boldsymbol F/\partial\boldsymbol z\big|_{\boldsymbol z_*}$ 为**线性化矩阵**，记 $\tau=\operatorname{tr}J$、$\Delta=\det J$，其特征值为 $\lambda_\pm=\frac12\big(\tau\pm\sqrt{\tau^2-4\Delta}\big)$。

!!! abstract "定理 2.1（二维不动点的分类）"
    对线性系统 $\dot{\boldsymbol z}=J\boldsymbol z$，按 $(\tau,\Delta)$ 分类：（1）$\Delta<0$ 为**鞍点**，不稳定；（2）$\Delta>0,\ \tau^2\ge4\Delta$ 为**结点**（等号时为退化结点），$\tau<0$ 稳定、$\tau>0$ 不稳定；（3）$\Delta>0,\ \tau^2<4\Delta$ 为**焦点**，$\tau<0$ 时螺旋收缩、$\tau>0$ 时螺旋发散，$\tau=0$ 时为**中心**且轨道闭合；（4）$\Delta=0$ 时至少一个特征值为零，不是渐近稳定；（5）原点渐近稳定当且仅当 $\tau<0$ 且 $\Delta>0$。

??? note "证明"
    **要证**：各情形的轨线类型与渐近稳定判据。

    **已知**：（i）$\lambda_\pm$ 满足 $\lambda_++\lambda_-=\tau$、$\lambda_+\lambda_-=\Delta$，判别式 $\tau^2-4\Delta$ 定实复；（ii）实根时解含 $\mathrm e^{\lambda t}$，复根时解含 $\mathrm e^{(\tau/2)t}\cos(\beta t+\varphi)$，其中 $\beta=|\operatorname{Im}\lambda|$；（iii）渐近稳定当且仅当两特征值实部都为负。

    **第一步（$\Delta<0$）**：两根之积为负，故一正一负；沿正根对应的特征矢量取初值，解按 $\mathrm e^{|\lambda|t}$ 离开原点，不稳定，是鞍点。

    **第二步（$\Delta>0$ 的实根）**：两根同号，符号由 $\tau$ 决定：$\tau<0$ 时两根皆负，解按指数衰减（等根时出现 $t\mathrm e^{\lambda t}$，仍衰减）；$\tau>0$ 时两根皆正，解增长，为不稳定结点。

    **第三步（复根、中心与零根）**：复根实部为 $\tau/2$，故 $\tau<0$ 时焦点稳定、$\tau>0$ 时不稳定；$\tau=0$ 时 $\lambda_\pm=\pm\mathrm i\beta$，由 Cayley–Hamilton 定理 $J^2=-\beta^2I$（$I$ 为单位矩阵），于是 $\mathrm e^{Jt}=\cos\beta t\,I+(\sin\beta t/\beta)J$，轨道以 $2\pi/\beta$ 为周期闭合，是中心。$\Delta=0$ 时至少一个特征值为零，解含常数或线性项，不是渐近稳定。

    **结论**：由（iii），两实部皆负当且仅当 $\tau<0$ 且 $\Delta>0$；其余情形按上三步不稳定或仅稳定不渐近，判据成立。$\square$

非线性项何时能改写这幅图：$\tau\ne0$ 且 $\Delta\ne0$ 时不动点是双曲的，线性系统与真实系统在不动点邻域局部拓扑共轭，定理 2.1 的类型可直接读出；$\tau=0$ 的中心不是双曲的，高阶项可能把它变成缓慢的螺旋。以单摆 $\ddot\theta+\omega_0^2\sin\theta=0$ 为例：在 $\theta=0$ 处 $J=\begin{pmatrix}0&1\\-\omega_0^2&0\end{pmatrix}$，$\tau=0$、$\Delta=\omega_0^2>0$，是中心；在 $\theta=\pi$ 附近令 $\phi=\theta-\pi$，$\sin\theta\approx-\phi$，$J=\begin{pmatrix}0&1\\\omega_0^2&0\end{pmatrix}$，$\Delta=-\omega_0^2<0$，是鞍点。第 1 节的阻尼振子有 $\tau=-2\gamma<0$、$\Delta=\omega_0^2>0$，由定理 2.1 也直接读出渐近稳定。

## 3. 多自由度：质量矩阵与刚度矩阵

自由度多了以后逐个受力分析走不通，但小振动的动能永远是速度的二次型，势能在稳定平衡附近展开到二阶也是二次型。于是整个动力学被压缩成两个对称矩阵，问题化为线性代数。

!!! abstract "定义 3.1（质量矩阵与刚度矩阵）"
    设系统有 $n$ 个自由度，广义坐标为 $\boldsymbol q$（上标 $\mathsf T$ 表示转置），在稳定平衡 $\boldsymbol q_*$ 附近取 $\boldsymbol x=\boldsymbol q-\boldsymbol q_*$，记 $V_0=V(\boldsymbol q_*)$。动能与势能展开为下式，其中 $M=M^{\mathsf T}>0$ 称**质量矩阵**（正定：动能只在 $\dot{\boldsymbol x}=0$ 时为零），$K=K^{\mathsf T}=\partial^2V/\partial\boldsymbol x^2\big|_{\boldsymbol q_*}$ 称**刚度矩阵**；由拉格朗日方程得小振动方程 $M\ddot{\boldsymbol x}+K\boldsymbol x=0$：

    $$T=\frac12\dot{\boldsymbol x}^{\mathsf T}M\dot{\boldsymbol x},\qquad V=V_0+\frac12\boldsymbol x^{\mathsf T}K\boldsymbol x+O(\|\boldsymbol x\|^3).$$

!!! abstract "定理 3.1（同时对角化与 $M$-正交特征矢量）"
    设 $M=M^{\mathsf T}>0$、$K=K^{\mathsf T}$，$\delta_{ij}$ 为 Kronecker 符号；则广义特征值问题 $(K-\lambda M)\boldsymbol a=0$ 有 $n$ 个实特征值 $\lambda_1\le\cdots\le\lambda_n$，并可取实特征矢量 $\boldsymbol a_1,\dots,\boldsymbol a_n$ 使

    $$\boldsymbol a_i^{\mathsf T}M\boldsymbol a_j=\delta_{ij},\qquad \boldsymbol a_i^{\mathsf T}K\boldsymbol a_j=\lambda_i\delta_{ij}.$$

??? note "证明"
    **要证**：特征值全实，且可取实特征矢量按 $M$ 正交、按 $K$ 对角。

    **已知**：（i）对称正定矩阵有唯一对称正定平方根 $M^{1/2}$，它可逆；（ii）实对称矩阵的特征值全实，特征矢量可取标准正交基；（iii）$(M^{1/2})^{\mathsf T}M^{1/2}=M$。

    **第一步（对称化）**：令 $A=M^{-1/2}KM^{-1/2}$，则 $A^{\mathsf T}=M^{-1/2}K^{\mathsf T}M^{-1/2}=A$，故 $A$ 实对称。

    **第二步（用谱定理）**：由（ii），$A$ 有实特征值 $\lambda_i$ 与标准正交特征矢量 $\boldsymbol u_i$，$A\boldsymbol u_i=\lambda_i\boldsymbol u_i$、$\boldsymbol u_i^{\mathsf T}\boldsymbol u_j=\delta_{ij}$。

    **第三步（换回原变量）**：取 $\boldsymbol a_i=M^{-1/2}\boldsymbol u_i$，则 $K\boldsymbol a_i=M^{1/2}AM^{1/2}\boldsymbol a_i=M^{1/2}A\boldsymbol u_i=\lambda_iM\boldsymbol a_i$，且 $\boldsymbol a_i^{\mathsf T}M\boldsymbol a_j=\boldsymbol u_i^{\mathsf T}\boldsymbol u_j=\delta_{ij}$、$\boldsymbol a_i^{\mathsf T}K\boldsymbol a_j=\lambda_j\delta_{ij}$。

    **结论**：$M^{-1/2}$ 把 $M$ 化为单位阵，广义问题由此退回普通对称特征值问题；$\lambda_i$ 可正可负，由 $K$ 的惯性定。$\square$

!!! abstract "定理 3.2（多自由度小振动的稳定性判据）"
    对线性化方程 $M\ddot{\boldsymbol x}+K\boldsymbol x=0$（$M>0$），设 $\lambda_i$ 为 $M^{-1}K$ 的特征值。则：（1）全部 $\lambda_i>0$ 时平衡点稳定；（2）某个 $\lambda_j<0$ 时平衡点不稳定，沿 $\boldsymbol a_j$ 的扰动按 $\mathrm e^{\sqrt{|\lambda_j|}t}$ 增长；（3）$K$ 半正定且存在 $\lambda_j=0$ 时，线性化判据失效，稳定性由 $V$ 的三阶以上项决定。

??? note "证明"
    **要证**：正、负、零特征值对应的三个分支。

    **已知**：（i）定理 3.1 给出 $M$-正交基，任一 $\boldsymbol x=\sum_i\eta_i\boldsymbol a_i$；（ii）代入方程并左乘 $\boldsymbol a_j^{\mathsf T}$，由正交性得 $\ddot\eta_j+\lambda_j\eta_j=0$；（iii）该方程在 $\lambda>0$ 时解有界、$\lambda<0$ 时含 $\mathrm e^{\pm\sqrt{|\lambda|}t}$、$\lambda=0$ 时含常数与一次项。

    **第一步（解耦）**：由（ii），$n$ 个 $\eta_j$ 各自满足一个单自由度方程，互不耦合。

    **第二步（正、负特征值）**：由（iii），$\lambda_j>0$ 时每个 $\eta_j$ 有界，且 $E=\frac12\dot{\boldsymbol x}^{\mathsf T}M\dot{\boldsymbol x}+\frac12\boldsymbol x^{\mathsf T}K\boldsymbol x$ 守恒为正定，故 $\boldsymbol x$ 有界，平衡点稳定；若 $\lambda_j<0$，取 $\eta_j(0)=h\ne0$、其余为零，则 $\eta_j=h\cosh(\sqrt{|\lambda_j|}t)\to\infty$，不稳定。

    **第三步（零特征值）**：$\lambda_j=0$ 时线性化解为 $C_1+C_2t$；取单位质量的两个模型 $V=\pm\frac14\kappa x_1^4$（$\kappa>0$），它们线性化后都给出 $\ddot x_1=0$，但前者在 $x_1=0$ 稳定、后者沿 $x_1>0$ 发散，故线性化不能判定。

    **结论**：$K$ 正定时稳定，有负特征值时不稳定；零特征值是临界情形，需保留高阶项。$\square$

稳定性只由 $K$ 的惯性与 $M$ 无关（$M$ 正定，$M^{-1}K$ 与 $M^{-1/2}KM^{-1/2}$ 同谱）；$\lambda_i$ 的量纲是 $\mathrm s^{-2}$，$\omega_i=\sqrt{\lambda_i}$ 是角频率。$M$ 与 $K$ 同时乘同一常数不改变 $\lambda_i$，但只缩放 $K$ 或只缩放 $M$ 都会改变频率。

## 4. 简正模与简正频率

多自由度系统最整齐的运动是所有质点以同一频率、同一相位摆动，位移比例保持不变；这种同步模式称为简正模。定理 3.1 保证总能找到一组基，把 $n$ 个自由度的运动完全解耦，于是复杂运动只是若干简正模的叠加。

!!! abstract "定义 4.1（简正模与简正频率）"
    设 $K>0$。若存在 $\boldsymbol a\ne0$、$\omega>0$ 使 $\boldsymbol x(t)=\boldsymbol a\cos(\omega t+\varphi)$ 满足 $M\ddot{\boldsymbol x}+K\boldsymbol x=0$，则称该运动为**简正模**，$\boldsymbol a$ 为**振型**，$\omega$ 为**简正频率**。代入方程得

    $$K\boldsymbol a=\omega^2M\boldsymbol a,$$

    即 $\omega^2$ 是 $M^{-1}K$ 的特征值、$\boldsymbol a$ 是相应的特征矢量（不同振型可按 $M$ 正交归一）；以振型为基的坐标称**简正坐标**；同一简正模中各质点的位移比恒定。

!!! abstract "定理 4.1（简正模的完备性与通解）"
    设 $K>0$（全部 $\lambda_i>0$）。$n$ 自由度系统恰有 $n$ 个简正模（频率重根按重数计），简正频率 $\omega_i=\sqrt{\lambda_i}$；一切解可写成

    $$\boldsymbol x(t)=\sum_{i=1}^n\boldsymbol a_i\big(C_i\cos\omega_it+D_i\sin\omega_it\big),$$

    其中 $2n$ 个实常数由 $\boldsymbol x(0)$ 与 $\dot{\boldsymbol x}(0)$ 唯一确定。

??? note "证明"
    **要证**：$n$ 个简正模、通解形状、常数唯一。

    **已知**：（i）定理 3.1：$\{\boldsymbol a_i\}$ 是 $M$-正交基，$\boldsymbol a_i^{\mathsf T}K\boldsymbol a_j=\lambda_i\delta_{ij}$；（ii）任一矢量按基展开唯一；（iii）$\ddot\eta_i+\lambda_i\eta_i=0$ 的通解为 $C_i\cos\omega_it+D_i\sin\omega_it$。

    **第一步（每个基矢量给出一个简正模）**：把 $\boldsymbol x=\boldsymbol a_i\cos\omega_it$ 代入方程，左端为 $(-\omega_i^2M+K)\boldsymbol a_i=0$，由 $\omega_i^2=\lambda_i$ 与（i）成立；$\sin$ 项同理。

    **第二步（通解完备）**：任一解按（ii）展开为 $\boldsymbol x=\sum_i\eta_i\boldsymbol a_i$，代入方程并左乘 $\boldsymbol a_j^{\mathsf T}$，由（i）得 $\ddot\eta_j+\lambda_j\eta_j=0$，再由（iii）即得通解。

    **第三步（常数唯一）**：$\eta_i(0)=\boldsymbol a_i^{\mathsf T}M\boldsymbol x(0)$、$\dot\eta_i(0)=\boldsymbol a_i^{\mathsf T}M\dot{\boldsymbol x}(0)$ 被初值唯一确定，而 $\eta_i(0)=C_i$、$\dot\eta_i(0)=\omega_iD_i$，故 $C_i,D_i$ 唯一。

    **结论**：$n$ 自由度小振动等价于简正坐标下的 $n$ 个互不耦合的一自由度振子。$\square$

若系统有自由平移或转动（如习题 2 的圆环），$K$ 有零特征值，相应的零模不振动，需用定理 3.2 的退化情形讨论。$\omega_i$ 的量纲为 $\mathrm{s^{-1}}$（角频率，单位 $\mathrm{rad/s}$），与第 1 节的 $\omega_0$ 相同。

## 5. 耦合振子与拍

两个相同的振子用弱弹簧连起来，直觉是它们会互相带节奏；严谨的说法是耦合把原来的一条频率劈成两条，频率差给出一个慢尺度现象：拍。下面取最简单的对称双振子，先写模型，再解出两个简正模，并讨论初始位移集中在一个振子时出现的拍。

!!! abstract "定义 5.1（耦合振子模型）"
    取惯性系 $Oxyz$，两滑块质量均为 $m>0$，沿 $Ox$ 轴在光滑水平面上运动，$x_1,x_2$ 为各自相对平衡位置的位移，向右为正。两滑块分别用刚度 $k$ 的弹簧连到固定墙，彼此之间用刚度 $k'>0$ 的弹簧相连。假设：（i）滑块与地面无摩擦；（ii）弹簧质量不计且满足胡克定律；（iii）$|x_i|$ 足够小，弹簧力始终近似沿 $Ox$ 轴。则

    $$T=\frac12m(\dot x_1^2+\dot x_2^2),\qquad V=\frac12k(x_1^2+x_2^2)+\frac12k'(x_2-x_1)^2,$$

    即 $M=mI$（$I$ 为单位矩阵），$K=\begin{pmatrix}k+k'&-k'\\-k'&k+k'\end{pmatrix}$；$k'$ 称**耦合刚度**。

!!! abstract "定理 5.1（两个简正模与拍）"
    在定义 5.1 的模型中，两个简正模的振型为 $(1,1)$ 与 $(1,-1)$；同相模 $(1,1)$ 中 $x_1=x_2$、中间弹簧形变为零，反相模 $(1,-1)$ 中 $x_1=-x_2$、中间弹簧形变为 $x_2-x_1=-2x_1$。若 $A>0$ 且 $x_1(0)=A$、$x_2(0)=0$、$\dot x_1(0)=\dot x_2(0)=0$，则运动为拍，包络角频率 $\omega_{\rm beat}=(\omega_--\omega_+)/2$，半拍时刻 $t=\pi/(\omega_--\omega_+)$ 时两振子的包络振幅互换。两个简正频率为

    $$\omega_+=\sqrt{k/m},\qquad \omega_-=\sqrt{(k+2k')/m}.$$

??? note "证明"
    **要证**：两个振型与频率、给定初值下的解与拍。

    **已知**：（i）定义 5.1 的 $M=mI$、$K$ 与方程；（ii）$\cos\alpha+\cos\beta=2\cos\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}$，$\cos\alpha-\cos\beta=-2\sin\frac{\alpha+\beta}{2}\sin\frac{\alpha-\beta}{2}$。

    **第一步（解耦）**：两方程 $m\ddot x_1=-kx_1+k'(x_2-x_1)$、$m\ddot x_2=-kx_2-k'(x_2-x_1)$ 相加、相减，令 $u=x_1+x_2$、$v=x_1-x_2$，得 $\ddot u=-\omega_+^2u$、$\ddot v=-\omega_-^2v$。

    **第二步（认出简正模）**：$u$ 只含同相分量，给出振型 $(1,1)$ 与频率 $\omega_+$；$v$ 只含反相分量，给出 $(1,-1)$ 与 $\omega_-$。

    **第三步（初值解与拍）**：初值给出 $u(0)=v(0)=A$、$\dot u(0)=\dot v(0)=0$，故 $u=A\cos\omega_+t$、$v=A\cos\omega_-t$；由 $x_1=(u+v)/2$、$x_2=(u-v)/2$ 与（ii）得

    $$x_1=A\cos\frac{\omega_--\omega_+}{2}t\,\cos\frac{\omega_++\omega_-}{2}t,\qquad x_2=A\sin\frac{\omega_--\omega_+}{2}t\,\sin\frac{\omega_++\omega_-}{2}t,$$

    包络为 $|A\cos\omega_{\rm beat}t|$ 与 $|A\sin\omega_{\rm beat}t|$；$t=\pi/(\omega_--\omega_+)$ 时前者为零、后者取极大。

    **结论**：弱耦合 $k'\ll k$ 时 $\omega_{\rm beat}\ll(\omega_++\omega_-)/2$，慢包络调制快载波，这就是拍。$\square$

拍是频率相近的两个简正模叠加的慢调制：$\omega_{\rm beat}$ 描述包络，$\bar\omega=(\omega_++\omega_-)/2$ 描述载波，二者不能混同。$k'\to0$ 时 $\omega_-\to\omega_+$、$\omega_{\rm beat}\to0$，拍周期趋于无穷。取 $m=1\,\mathrm{kg}$、$k=16\,\mathrm{N/m}$、$k'=4.5\,\mathrm{N/m}$，得 $\omega_+=4\,\mathrm{rad/s}$、$\omega_-=5\,\mathrm{rad/s}$，半拍时刻 $t=\pi\,\mathrm s$ 时直接代入上式得 $x_1=0$、$x_2=A$，验证了包络互换。

## 6. 参数共振：Mathieu 方程

受迫共振靠外力推，参数共振靠系统自身参数周期变化：秋千上的人周期性改变质心高度，而不是被外力直接推。此时方程系数是周期的，解不再必然有界，会出现按指数增长的失稳；最宽的主共振发生在调制频率约等于 $2\omega_0$ 时。

!!! abstract "定义 6.1（Mathieu 方程与调制参数）"
    取惯性系 $Ox$ 轴、位移向右为正。设系统参数以角频率 $\Omega>0$ 作周期调制：

    $$\ddot x+\omega_0^2(1+\varepsilon\cos\Omega t)x=0,\qquad 0<\varepsilon\ll1 .$$

    称 $\varepsilon$ 为**调制深度**、$\Omega$ 为**调制频率**；令 $\xi=\Omega t/2$，方程化为标准形（下式），称 **Mathieu 方程**：

    $$\frac{\mathrm d^2x}{\mathrm d\xi^2}+(a-2q\cos2\xi)x=0,\qquad a=\frac{4\omega_0^2}{\Omega^2},\quad q=-\frac{a\varepsilon}{2}.$$

!!! abstract "定理 6.1（Floquet 判据）"
    设 $\ddot x+P(t)x=0$ 中 $P$ 以 $T$ 为周期，取 $\boldsymbol z=(x,\dot x)^{\mathsf T}$、$A(t)=\begin{pmatrix}0&1\\-P(t)&0\end{pmatrix}$，写成 $\dot{\boldsymbol z}=A(t)\boldsymbol z$。存在常矩阵 $\mathcal M$（**单值矩阵**，$\det\mathcal M=1$），使 $\boldsymbol z(T)=\mathcal M\boldsymbol z(0)$；两个特征值 $\rho_\pm$ 满足 $\rho_+\rho_-=1$。若 $|\operatorname{tr}\mathcal M|<2$，则 $|\rho_\pm|=1$，一切解有界；若 $|\operatorname{tr}\mathcal M|>2$，则存在按 $\mathrm e^{\Gamma t}$ 增长的解，$\Gamma=\ln|\rho_{\max}|/T$；若 $|\operatorname{tr}\mathcal M|=2$，则存在 $T$ 或 $2T$ 的周期解，或解按线性增长。

??? note "证明"
    **要证**：$\det\mathcal M=1$、$\rho_+\rho_-=1$ 及三种情形下解的有界性。

    **已知**：（i）$A(t)$ 周期为 $T$ 且 $\operatorname{tr}A=0$；（ii）基本解矩阵 $\Phi$ 满足 $\dot\Phi=A\Phi$、$\Phi(0)=I$，Liouville 公式给出 $\frac{\mathrm d}{\mathrm dt}(\det\Phi)=\operatorname{tr}A\,\det\Phi$；（iii）任一解 $\boldsymbol z(t)=\Phi(t)\boldsymbol z(0)$。

    **第一步（单值矩阵）**：取 $\mathcal M=\Phi(T)$；由（ii）与 $\operatorname{tr}A=0$ 得 $\det\Phi$ 为常数，故 $\det\mathcal M=\det\Phi(0)=1$，$\mathcal M$ 可逆，且 $\rho_+\rho_-=\det\mathcal M=1$。

    **第二步（Floquet 结构）**：比较初值问题 $\dot{\boldsymbol z}=A\boldsymbol z$ 在 $t$ 与 $t+T$ 的解，得 $\Phi(t+T)=\Phi(t)\mathcal M$；取 $\mathcal M$ 的特征矢量 $\boldsymbol v$（特征值 $\rho$），则 $\boldsymbol z(t)=\Phi(t)\boldsymbol v$ 每经过 $T$ 乘 $\rho$。

    **第三步（按迹分类）**：特征多项式 $\rho^2-\operatorname{tr}\mathcal M\,\rho+1=0$，判别式为 $(\operatorname{tr}\mathcal M)^2-4$。$|\operatorname{tr}\mathcal M|<2$ 时两根共轭且模为 $1$，一切解有界；$|\operatorname{tr}\mathcal M|>2$ 时两根实且互为倒数，最大模大于 $1$，解按 $\mathrm e^{\Gamma t}$ 增长；$|\operatorname{tr}\mathcal M|=2$ 时重根 $\pm1$，若 $\mathcal M$ 不可对角化则出现 $t$ 乘 $T$（或 $2T$）周期因子，即线性增长。

    **结论**：解的长期行为由单值矩阵 $\mathcal M$ 的谱决定；$|\operatorname{tr}\mathcal M|>2$ 是参数失稳的入口。$\square$

!!! abstract "定理 6.2（主参数共振带与增长率）"
    对定义 6.1 的方程，记 $\sigma=\Omega-2\omega_0$，并设 $0<\varepsilon\ll1$、$\sigma=O(\varepsilon\omega_0)$。在 $O(\varepsilon)$ 精度内，当 $|\sigma|<\frac{\varepsilon\omega_0}{2}$ 时存在按 $\mathrm e^{\Gamma t}$ 增长的解，增长率为

    $$\Gamma=\frac12\sqrt{\frac{\varepsilon^2\omega_0^2}{4}-\sigma^2}\le\frac{\varepsilon\omega_0}{4};$$

    若再加入阻尼 $2\gamma\dot x$（$\gamma=O(\varepsilon\omega_0)$），增长率减为 $\Gamma-\gamma$，最大增长率为 $\varepsilon\omega_0/4-\gamma$，故起振阈值为 $\gamma<\varepsilon\omega_0/4$。

??? note "证明"
    **要证**：失稳带、增长率与加阻尼后的阈值。

    **已知**：（i）$0<\varepsilon\ll1$，设 $x=x_0+\varepsilon x_1+\cdots$；（ii）取 $t_0=t$ 与慢时间 $t_1=\varepsilon t$，$\partial_t=\partial_{t_0}+\varepsilon\partial_{t_1}$，以下撇号表示对 $t_1$ 求导；（iii）$\Omega=2\omega_0+\sigma$，记 $\Sigma=\sigma/\varepsilon=O(\omega_0)$，$\cos\Omega t=\operatorname{Re}\mathrm e^{\mathrm i(2\omega_0t_0+\Sigma t_1)}$。

    **第一步（消共振）**：零阶方程给出 $x_0=B(t_1)\mathrm e^{\mathrm i\omega_0t_0}+\text{c.c.}$，$B(t_1)$ 为待定的慢变复振幅；一阶方程中 $\mathrm e^{\mathrm i\omega_0t_0}$ 的系数须为零以消除长期项，得 $2\mathrm i\omega_0B'+\frac12\omega_0^2\bar B\mathrm e^{\mathrm i\Sigma t_1}=0$，即 $B'=\frac{\mathrm i\omega_0}{4}\bar B\mathrm e^{\mathrm i\Sigma t_1}$。

    **第二步（求增长率）**：令 $B=C\mathrm e^{\mathrm i\Sigma t_1/2}$ 消去相位因子，得 $C'+\mathrm i\frac{\Sigma}{2}C=\mathrm i\frac{\omega_0}{4}\bar C$；写 $C=c_r+\mathrm ic_i$ 分离实虚部，得 $c_r'=(\frac{\Sigma}{2}+\frac{\omega_0}{4})c_i$、$c_i'=(\frac{\omega_0}{4}-\frac{\Sigma}{2})c_r$，特征值 $\mu$ 满足 $\mu^2=\frac{\omega_0^2}{16}-\frac{\Sigma^2}{4}$。

    **结论**：$\mu>0\iff|\Sigma|<\omega_0/2\iff|\sigma|<\frac12\varepsilon\omega_0$，此时 $|B|\propto\mathrm e^{\mu t_1}=\mathrm e^{\Gamma t}$，$\Gamma=\varepsilon\mu=\frac12\sqrt{\varepsilon^2\omega_0^2/4-\sigma^2}$，在 $\sigma=0$ 取最大 $\varepsilon\omega_0/4$；加阻尼时第二步的系数矩阵减去 $\gamma I$，增长率变为 $\Gamma-\gamma$，阈值即 $\gamma<\varepsilon\omega_0/4$。$\square$

主参数共振的调制频率满足 $\Omega\approx2\omega_0$，而不是受迫共振的 $\omega\approx\omega_0$；失稳带总宽度为 $\varepsilon\omega_0$，最大增长率为 $\varepsilon\omega_0/4$。各阶共振出现在 $\Omega\approx2\omega_0/n$（$n=1,2,\ldots$），$n=1$ 即主共振，$n\ge2$ 的带宽为 $O(\varepsilon^n)$，阻尼会优先抑制高阶带。$\varepsilon\to0$ 时失稳带缩为零、$\Gamma\to0$，回到无调制的简谐振动。

## 例题

!!! example "例 1.1（受迫振子的共振曲线）"
    质量 $m=0.5\,\mathrm{kg}$ 的滑块连在 $k=8\,\mathrm{N/m}$ 的弹簧上，阻力系数 $c=2m\gamma=1\,\mathrm{N\cdot s/m}$，受迫力 $F_0=2\,\mathrm N$、角频率 $\omega=3\,\mathrm{rad/s}$。求自然频率、品质因数、稳态振幅与相位差，以及 $A(\omega)$ 的峰位和峰值。

??? note "解答"
    取惯性系 $Ox$ 轴、位移向右为正，外力角频率 $\omega>0$；由定义 1.1 与 1.2，$\omega_0=\sqrt{k/m}=\sqrt{8/0.5}=4\,\mathrm{rad/s}$，$\gamma=c/(2m)=1\,\mathrm{s^{-1}}$，$Q=\omega_0/(2\gamma)=2$，静位移 $F_0/k=0.25\,\mathrm m$。

    由定理 1.3，$A(3)=\frac{F_0/m}{\sqrt{(16-9)^2+4\cdot1^2\cdot9}}=\frac{4}{\sqrt{85}}\approx0.434\,\mathrm m$，是静位移的 $1.74$ 倍；$\tan\delta=\frac{2\gamma\omega}{\omega_0^2-\omega^2}=\frac67$，$\delta\approx40.6^\circ$（位移落后外力）。

    峰位 $\omega_r=\sqrt{\omega_0^2-2\gamma^2}=\sqrt{14}\approx3.74\,\mathrm{rad/s}$，峰值 $A_{\max}=\frac{F_0/m}{2\gamma\sqrt{\omega_0^2-\gamma^2}}=\frac{2}{\sqrt{15}}\approx0.516\,\mathrm m$，约为 $QF_0/k=0.5\,\mathrm m$。

    检验：$A$ 与 $F_0/k$ 同为长度量纲；$\gamma\to0$ 时 $\omega_r\to\omega_0$、$A_{\max}\to\infty$，回到无阻尼共振；峰值频率 $3.74\,\mathrm{rad/s}$ 低于自然频率 $4\,\mathrm{rad/s}$，两者不能混同。

!!! example "例 4.1（两个自由度的简正频率）"
    墙—$k_1=1\,\mathrm{N/m}$—$m_1=2\,\mathrm{kg}$—$k_2=1\,\mathrm{N/m}$—$m_2=1\,\mathrm{kg}$—$k_3=1\,\mathrm{N/m}$—墙依次连接，滑块沿光滑水平直线运动。求简正频率与振型，并核对 $M$-正交与迹。

??? note "解答"
    取两滑块静止时所在直线为 $Ox$ 轴，$x_1,x_2$ 向右为正。由定义 3.1 与定理 4.1，

    $$M=\begin{pmatrix}2&0\\0&1\end{pmatrix},\qquad K=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.$$

    解 $\det(K-\lambda M)=(2-2\lambda)(2-\lambda)-1=2\lambda^2-6\lambda+3=0$，得 $\lambda=\frac{3\pm\sqrt3}{2}$，故 $\omega_1\approx0.796\,\mathrm{rad/s}$、$\omega_2\approx1.538\,\mathrm{rad/s}$。

    振型由 $(2-2\lambda)a_1-a_2=0$ 读出：$\lambda_1$ 给 $\boldsymbol a_1=(1,\sqrt3-1)$，$\lambda_2$ 给 $\boldsymbol a_2=(1,-(1+\sqrt3))$。

    检验：$M$-正交性 $2\cdot1\cdot1+1\cdot(\sqrt3-1)\cdot\big(-(1+\sqrt3)\big)=2-(3-1)=0$；迹核对 $\lambda_1+\lambda_2=3=\operatorname{tr}(M^{-1}K)=1+2$；$(\mathrm{N/m})/\mathrm{kg}=\mathrm{s^{-2}}$，故 $\omega$ 的单位为 $\mathrm{rad/s}$。

## 习题

1. 阻尼振子 $m=1\,\mathrm{kg}$、$k=4\,\mathrm{N/m}$、$c=4\,\mathrm{N\cdot s/m}$：（1）判断阻尼形态并写出通解，说明临界或过阻尼时至多经过平衡位置几次；（2）若 $c$ 减半，求阻尼频率与每周期振幅比。
2. 三个质量均为 $m$ 的质点套在光滑圆环上，相邻两点用沿环切向、刚度 $k$、原长等于弧长的弹簧相连，取各质点沿环的切向位移为坐标。求三个简正频率，并说明零频率模的物理意义。
3. 取 $\omega_0=2\,\mathrm{rad/s}$、$\varepsilon=0.1$，Mathieu 方程的主参数共振：带宽、最大增长率与 $e$ 倍时间各是多少？若再加阻尼 $2\gamma\dot x$ 且 $\gamma=0.01\,\mathrm{s^{-1}}$，是否仍发生共振？

??? note "习题答案"
    **1.** $\gamma=c/(2m)=2\,\mathrm{s^{-1}}$、$\omega_0=2\,\mathrm{rad/s}$，故 $\gamma=\omega_0$：临界阻尼，$x=(C_1+C_2t)\mathrm e^{-2t}$，由定理 1.2 至多经过平衡位置一次；$Q=\omega_0/(2\gamma)=1/2$。$c=2\,\mathrm{N\cdot s/m}$ 时 $\gamma=1\,\mathrm{s^{-1}}$、$\omega_d=\sqrt{4-1}=\sqrt3\,\mathrm{rad/s}$，每周期振幅比 $\mathrm e^{-2\pi\gamma/\omega_d}=\mathrm e^{-2\pi/\sqrt3}\approx0.0266$。

    **2.** $M=mI$，$K=k(3I-U)$（$U$ 为全 1 矩阵）；$U$ 的特征值为 $3,0,0$（后两个二重），故 $K$ 的特征值为 $0,3k,3k$，即 $\omega=0,\sqrt{3k/m}$（二重）。零模是 $(1,1,1)$：三质点同向沿环滑动，各弹簧形变不变，故不产生恢复力，是整体转动而非振动。

    **3.** 由定理 6.2，失稳带为 $|\sigma|=|\Omega-2\omega_0|<\varepsilon\omega_0/2=0.1\,\mathrm{rad/s}$，故带宽 $\varepsilon\omega_0=0.2\,\mathrm{rad/s}$、$\Omega\in(3.9,4.1)\,\mathrm{rad/s}$；$\Gamma_{\max}=\varepsilon\omega_0/4=0.05\,\mathrm{s^{-1}}$，$e$ 倍时间 $1/\Gamma_{\max}=20\,\mathrm s$。阻尼 $\gamma=0.01\,\mathrm{s^{-1}}$ 满足 $\gamma<\varepsilon\omega_0/4=0.05\,\mathrm{s^{-1}}$，共振仍发生，最大增长率降为 $0.04\,\mathrm{s^{-1}}$，$e$ 倍时间变为 $25\,\mathrm s$。

## 相关页面

- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：小振动方程是拉格朗日方程在稳定平衡附近的线性化，本页的 $M,K$ 就是动能与势能的二阶项。
- [中心力场与开普勒问题](central-force.md)：圆轨道附近的径向小振动来自有效势在极小点展开到二阶，其频率由本页的线性化方法给出。
- [内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)：定理 3.1 的 $M$-正交对角化依赖实对称矩阵的谱定理与正定二次型。
- [线性方程组](../../math/ode/ode-systems.md)：相平面、线性化稳定性与常系数线性方程，是本页第 1–2 节的数学基础。
- [物理](../index.md)：父模块索引，给出经典力学在物理模块中的位置与阅读顺序。
