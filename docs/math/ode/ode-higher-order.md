# 高阶线性方程

二阶及以上的线性方程描述振动、电路与梁的弯曲：输入（外力）与输出（位移）之间的关系是线性的，所以通解总能拆成「齐次通解 + 一个特解」。本页先证明这个结构，再用特征方程解常系数齐次方程，把三种根型读成机械振动的三种阻尼，最后处理非齐次项：待定系数法及其失效时的共振，以及适用于任意连续右端的变参数法。

!!! tip "前置与后续"
    前置：[一阶方程](ode-first-order.md) 中的线性方程与积分因子；复数指数与 Euler 公式见[复数与平面点集](../math-physics/complex.md)。后续：[拉普拉斯变换](../math-physics/laplace-transform.md) 把初值问题化为代数方程，[常微分方程数值解](../numerical-analysis/ode.md) 处理强迫振动与刚性方程；本区目录是[常微分方程](index.md)。

## 1. 线性结构与叠加原理

把方程写成算子形式之后，「线性」这个词才有可操作的用处：算子作用在解的线性组合上，等于分别作用再组合。由此，非齐次方程的解集就是「一个特解 + 整个齐次解空间」。

!!! abstract "定义 1.1（$n$ 阶线性方程与线性算子）"
    设 $a_0,\dots,a_{n-1},f$ 是区间 $I$ 上的连续函数，记
    
    $$L[y]=y^{(n)}+a_{n-1}(x)y^{(n-1)}+\cdots+a_1(x)y'+a_0(x)y .$$
    
    称 $L[y]=f(x)$ 为 **$n$ 阶线性方程**（$f\equiv0$ 时称**齐次**，否则称**非齐次**），$L[y]=0$ 为对应的齐次方程。$L$ 是**线性算子**：对任意常数 $\alpha,\beta$ 与 $n$ 次可微函数 $y_1,y_2$ 有 $L[\alpha y_1+\beta y_2]=\alpha L[y_1]+\beta L[y_2]$。

!!! abstract "定理 1.1（非齐次方程的通解结构）"
    设 $y_p$ 是 $L[y]=f$ 的一个特解，$y_c$ 是 $L[y]=0$ 的通解。则 $y=y_c+y_p$ 是 $L[y]=f$ 的通解；并且 $L[y]=f$ 的任意两个解之差是齐次解。

??? note "证明"
    **要证**：$y_c+y_p$ 满足 $L[y]=f$，且 $L[y]=f$ 的每个解都能写成「齐次解 + $y_p$」。
    
    **已知**：$L$ 线性（定义 1.1）；$L[y_p]=f$；$L[y_c]=0$。
    
    **第一步（$y_c+y_p$ 是解）**：由线性性，$L[y_c+y_p]=L[y_c]+L[y_p]=0+f=f$。
    
    **第二步（通解性）**：设 $y$ 是任一解，令 $w=y-y_p$，则 $L[w]=L[y]-L[y_p]=f-f=0$，即 $w$ 是齐次解。于是 $y=w+y_p$ 已含在第一步给出的解族中。
    
    **结论**：非齐次方程的解集恰为齐次解空间平移 $y_p$，因此求通解可以拆成「求齐次通解」与「找任一特解」两件独立的事。$\square$

正因如此，特解的选取不唯一：用试探法或变参数法得到的形式可能不同，但都给出同一个通解。

## 2. 常系数方程与特征方程

系数为常数时，指数函数求导后形状不变，于是把 $y=\mathrm{e}^{rx}$ 代进去，微分方程就退化为一个代数方程。

!!! abstract "定义 2.1（特征方程）"
    对常系数齐次方程
    
    $$a y''+b y'+c y=0\qquad(a\ne0),$$
    
    把 $y=\mathrm{e}^{rx}$ 代入并约去 $\mathrm{e}^{rx}$，得
    
    $$a r^2+b r+c=0,$$
    
    称为该方程的**特征方程**（characteristic equation），其根称为**特征根**。$n$ 阶常系数齐次方程的特征方程是 $r^n+a_{n-1}r^{n-1}+\cdots+a_0=0$。

齐次方程的线性无关解称为**基本解组**。两个解的 Wronskian（朗斯基行列式）$W=y_1y_2'-y_1'y_2$ 不为零，等价于它们线性无关，也就等价于它们是基本解组。

!!! abstract "定理 2.1（二阶常系数齐次方程的通解）"
    设特征方程的两根为 $r_1,r_2$，则 $ay''+by'+cy=0$ 的通解为以下三种情形。
    
    （i）$r_1\ne r_2$ 为实数（$b^2-4ac>0$）：$y=C_1\mathrm{e}^{r_1x}+C_2\mathrm{e}^{r_2x}$；
    
    （ii）$r_1=r_2=r$（$b^2-4ac=0$）：$y=(C_1+C_2x)\mathrm{e}^{rx}$；
    
    （iii）$r=\alpha\pm\mathrm{i}\beta$（$b^2-4ac<0$）：$y=\mathrm{e}^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x)$。

??? note "证明"
    **要证**：(ii) 中 $x\mathrm{e}^{rx}$ 也是解且与 $\mathrm{e}^{rx}$ 线性无关；(iii) 中 $\mathrm{e}^{\alpha x}\cos\beta x$ 与 $\mathrm{e}^{\alpha x}\sin\beta x$ 都是实值解。
    
    **已知**：$r$ 是特征根即 $ar^2+br+c=0$；重根还满足 $2ar+b=0$（判别式为零时 $-b/(2a)$ 是唯一根）；实系数方程的非实根成共轭对出现；$L$ 的系数为实常数，故 $z=u+\mathrm{i}v$ 满足 $L[z]=0$ 时 $L[u]=L[v]=0$。
    
    **第一步（重根：直接代入）**：取 $y=x\mathrm{e}^{rx}$，则 $y'=(1+rx)\mathrm{e}^{rx}$、$y''=(2r+r^2x)\mathrm{e}^{rx}$，代入左端并整理，
    
    $$a y''+b y'+c y=\mathrm{e}^{rx}\big[(2ar+b)+x(ar^2+br+c)\big]=\mathrm{e}^{rx}(0+x\cdot0)=0 .$$
    
    又 $x\mathrm{e}^{rx}/\mathrm{e}^{rx}=x$ 不是常数，故两解线性无关。
    
    **第二步（复根：实化）**：$r=\alpha+\mathrm{i}\beta$ 时 $y_1=\mathrm{e}^{(\alpha+\mathrm{i}\beta)x}$ 是复值解，由 Euler 公式
    
    $$\mathrm{e}^{(\alpha+\mathrm{i}\beta)x}=\mathrm{e}^{\alpha x}\cos\beta x+\mathrm{i}\,\mathrm{e}^{\alpha x}\sin\beta x .$$
    
    写成 $u+\mathrm{i}v$ 后，$L$ 的系数为实常数，故 $L[u]+\mathrm{i}L[v]=L[y_1]=0$，比较实部虚部得 $L[u]=L[v]=0$。
    
    **第三步（通解）**：二阶方程的解由初值 $(y(x_0),y'(x_0))$ 唯一确定，故解空间至多二维；而每组解都给出两个线性无关的解，故恰为二维。情形 (i) 中 $L[\mathrm{e}^{rx}]=\mathrm{e}^{rx}(ar^2+br+c)=0$，两解由 $r_1\ne r_2$ 保证线性无关；情形 (ii)、(iii) 的两组解也都线性无关。三个基本解组各自生成全部解，线性组合即通解。
    
    **结论**：三种根型给出三种通解；复根型通过取实部与虚部化为实值解，解的增减由 $\operatorname{Re}r=\alpha$ 的符号决定。$\square$

重根可以看成「两个几乎相等的根」的极限：$r_1\ne r_2$ 时 $\left(\mathrm{e}^{r_2x}-\mathrm{e}^{r_1x}\right)/(r_2-r_1)$ 是解，令 $r_2\to r_1$ 即得 $x\mathrm{e}^{rx}$。物理上重根对应下一节的临界阻尼。

## 3. 机械振动与阻尼

把 $m x''+c x'+k x=F(t)$ 里的三项读成惯性力、阻力与弹性恢复力，特征方程的三个根型就变成了三种可观察的运动形态。

!!! abstract "定义 3.1（质量-弹簧系统与阻尼分类）"
    质量 $m>0$、阻尼系数 $c\ge0$、弹性系数 $k>0$ 的系统满足
    
    $$m x''+c x'+k x=F(t),$$
    
    其中 $x$ 是偏离平衡位置的位移、$F$ 是外力。记**自然频率** $\omega_0=\sqrt{k/m}$ 与阻尼参数 $p=c/(2m)$。$F=0$ 时按 $c^2-4km$ 的符号分类：大于零为**过阻尼**（overdamped），等于零为**临界阻尼**（critically damped），小于零为**欠阻尼**（underdamped）；欠阻尼时记 $\omega_1=\sqrt{\omega_0^2-p^2}$，它是实际的振荡频率。

!!! abstract "命题 3.1（欠阻尼振动的衰减包络）"
    欠阻尼时自由振动的通解可写成
    
    $$x(t)=C\mathrm{e}^{-pt}\cos(\omega_1 t-\gamma),\qquad \omega_1=\sqrt{\omega_0^2-p^2}<\omega_0,$$
    
    其中 $C\ge0$、$\gamma$ 由初值决定。故 $|x(t)|\le C\mathrm{e}^{-pt}$：振幅按指数衰减，且振荡频率低于自然频率。

??? note "推导"
    **目标**：把 $x=\mathrm{e}^{-pt}(A\cos\omega_1t+B\sin\omega_1t)$ 化为 $C\mathrm{e}^{-pt}\cos(\omega_1t-\gamma)$，并比较 $\omega_1$ 与 $\omega_0$。
    
    **已知**：欠阻尼即 $c^2<4km$，等价于 $p^2<\omega_0^2$；特征方程 $r^2+2pr+\omega_0^2=0$。
    
    **第一步（写出特征根）**：由求根公式 $r=-p\pm\mathrm{i}\sqrt{\omega_0^2-p^2}$，故 $\omega_1=\sqrt{\omega_0^2-p^2}$ 为正实数，且 $\omega_1^2=\omega_0^2-p^2<\omega_0^2$，即 $\omega_1<\omega_0$。
    
    **第二步（由定理 2.1(iii) 写通解）**：$x=\mathrm{e}^{-pt}(A\cos\omega_1t+B\sin\omega_1t)$。
    
    **第三步（三角合成）**：令 $C=\sqrt{A^2+B^2}$，取 $\gamma$ 使 $\cos\gamma=A/C$、$\sin\gamma=B/C$，由余弦差角公式
    
    $$C\cos(\omega_1t-\gamma)=C\cos\gamma\cos\omega_1t+C\sin\gamma\sin\omega_1t=A\cos\omega_1t+B\sin\omega_1t .$$
    
    于是 $|x(t)|=C\mathrm{e}^{-pt}|\cos(\omega_1t-\gamma)|\le C\mathrm{e}^{-pt}$。
    
    **结论**：欠阻尼解是频率 $\omega_1<\omega_0$、包络 $C\mathrm{e}^{-pt}$ 的衰减振荡。$\square$

三种阻尼的差别在解的形状上：过阻尼有两个负实根，解无振荡，最多穿越平衡位置一次；临界阻尼是过阻尼的极限，解形如 $(C_1+C_2t)\mathrm{e}^{-pt}$，教材特别提醒它在现实中只是理论位置；欠阻尼则一边振荡一边衰减。阻尼越大，瞬态消失得越快。

## 4. 待定系数法与共振

右端只有有限多种「独立导数」时，可以按右端的形状猜出特解，再解代数方程定系数。试探形式按右端选取：多项式试同次多项式；$\mathrm{e}^{\alpha x}$ 试 $\mathrm{e}^{\alpha x}$；$\cos\beta x$ 或 $\sin\beta x$ 两者都要试；乘积则按乘积法则组合。右端是几项之和时逐项求特解再相加，这是定理 1.1 的线性性。

唯一的技术障碍是「撞车」：若试探形式中的某项已经是齐次解，代入左边必得零，永远凑不出右端。此时把试探解乘 $x^s$，$s$ 取该特征根在特征方程中的重数（$0,1,2$）——乘到不再重复为止，但不要多乘。撞车的极端情形就是共振。

!!! abstract "定理 4.1（共振：无阻尼受迫振动）"
    考虑 $x''+\omega_0^2x=\dfrac{F_0}{m}\cos\omega t$，其中 $F_0\ne0$、$\omega>0$。若 $\omega\ne\omega_0$，存在有界特解
    
    $$x_p=\frac{F_0}{m(\omega_0^2-\omega^2)}\cos\omega t ;$$
    
    若 $\omega=\omega_0$，存在特解
    
    $$x_p=\frac{F_0}{2m\omega_0}\,t\sin\omega_0 t,$$
    
    其振幅 $\dfrac{F_0}{2m\omega_0}t$ 随 $t$ 无界增长。

??? note "证明"
    **要证**：两种情形下所给 $x_p$ 都满足方程，且 $\omega=\omega_0$ 时振幅 $\dfrac{F_0t}{2m\omega_0}$ 无界。
    
    **已知**：$x''+\omega_0^2x=\dfrac{F_0}{m}\cos\omega t$；$(\cos\omega t)''=-\omega^2\cos\omega t$；$\sin$、$\cos$ 的乘积与求导公式。
    
    **第一步（$\omega\ne\omega_0$）**：取 $x_p=A\cos\omega t$，则 $x_p''=-\omega^2A\cos\omega t$，代入得 $A(\omega_0^2-\omega^2)\cos\omega t=\dfrac{F_0}{m}\cos\omega t$，故 $A=\dfrac{F_0}{m(\omega_0^2-\omega^2)}$，振幅有界。
    
    **第二步（$\omega=\omega_0$，试探 $x_p=Bt\sin\omega_0t$）**：直接求导得
    
    $$x_p'=B\sin\omega_0t+B\omega_0t\cos\omega_0t,\qquad x_p''=2B\omega_0\cos\omega_0t-B\omega_0^2t\sin\omega_0t,$$
    
    故 $x_p''+\omega_0^2x_p=2B\omega_0\cos\omega_0t$。
    
    **第三步（定系数）**：令 $2B\omega_0=\dfrac{F_0}{m}$，得 $B=\dfrac{F_0}{2m\omega_0}$，即 $x_p=\dfrac{F_0}{2m\omega_0}t\sin\omega_0t$。
    
    **结论**：$\omega=\omega_0$ 时特解振幅线性增长，而 $\omega\ne\omega_0$ 时振幅有界且随 $\omega\to\omega_0$ 趋于无穷；共振的数学内容就是「齐次解与强迫项同频时，试探解必须乘 $t$」。$\square$

有阻尼（$c>0$）时 $\pm\mathrm{i}\omega$ 不是特征根，待定系数法不会撞车，特解恒有界；教材把此时振幅随 $\omega$ 变化的极大值称为**实际共振**（practical resonance），极大点在 $\omega=\sqrt{\omega_0^2-2p^2}$（该值存在时）。$\omega\ne\omega_0$ 但两者接近时，解是两个近频余弦的叠加，表现为周期性的**拍**（beating）。

## 5. 变参数法

待定系数法只对「导数张成有限维空间」的右端有效；$\tan x$、$\sec x$、$\ln x$ 求一次导就换一副面孔，试探无从下手。变参数法的做法是把齐次解里的常数换成函数，用两个待定函数去满足方程与一个可自由添加的辅助条件。

!!! abstract "定理 5.1（变参数法）"
    设 $y_1,y_2$ 是齐次方程 $y''+p(x)y'+q(x)y=0$ 的基本解组，$W=y_1y_2'-y_1'y_2$ 在区间 $I$ 上处处不为零，$f$ 在 $I$ 上连续。则非齐次方程 $y''+p(x)y'+q(x)y=f(x)$ 有特解
    
    $$y_p=-y_1\int\frac{y_2f}{W}\,dx+y_2\int\frac{y_1f}{W}\,dx .$$

??? note "证明"
    **要证**：上述 $y_p$ 满足 $L[y_p]=f$。
    
    **已知**：$L[y_1]=L[y_2]=0$；$W\ne0$；设 $y_p=u_1y_1+u_2y_2$，并附加条件 $u_1'y_1+u_2'y_2=0$（两个未知函数只有一个方程要满足，故可自由加一个条件）。
    
    **第一步（化简一阶导）**：由附加条件，$y_p'=u_1'y_1+u_2'y_2+u_1y_1'+u_2y_2'=u_1y_1'+u_2y_2'$。
    
    **第二步（二阶导与代入）**：$y_p''=u_1'y_1'+u_2'y_2'+u_1y_1''+u_2y_2''$，代入左端得
    
    $$L[y_p]=u_1L[y_1]+u_2L[y_2]+u_1'y_1'+u_2'y_2'=u_1'y_1'+u_2'y_2' ,$$
    
    故 $L[y_p]=f$ 等价于 $u_1'y_1'+u_2'y_2'=f$。
    
    **第三步（解 $2\times2$ 方程组）**：与附加条件联立，
    
    $$\begin{cases}u_1'y_1+u_2'y_2=0,\\ u_1'y_1'+u_2'y_2'=f,\end{cases}$$
    
    系数行列式正是 $W\ne0$，由 Cramer 法则得 $u_1'=-\dfrac{y_2f}{W}$、$u_2'=\dfrac{y_1f}{W}$。
    
    **第四步（积分即得）**：取 $u_1=-\int\frac{y_2f}{W}dx$、$u_2=\int\frac{y_1f}{W}dx$（原函数任取）代入 $y_p=u_1y_1+u_2y_2$，即得定理中的表达式；由第三步它满足 $L[y_p]=f$。
    
    **结论**：只要会求基本解组并算两个积分，任意连续右端都能处理；代价是积分可能没有初等形式。$\square$

两个方法的分工很清楚：待定系数法是查表加代数，快但只认有限维的右端；变参数法通用，但每道题都要算积分。方程若写成 $ay''+by'+cy=f$，两法都要先除以 $a$ 再动手。

## 例题

!!! example "例 6.1（特征方程与初值问题）"
    求 $y''-6y'+13y=0$、$y(0)=0$、$y'(0)=10$ 的解。

??? note "解答"
    特征方程 $r^2-6r+13=0$ 配方得 $(r-3)^2+2^2=0$，故 $r=3\pm2\mathrm{i}$，由定理 2.1(iii)，
    
    $$y=\mathrm{e}^{3x}(C_1\cos2x+C_2\sin2x).$$
    
    由 $y(0)=C_1$ 得 $C_1=0$；再求导 $y'=C_2\mathrm{e}^{3x}(3\sin2x+2\cos2x)$，由 $y'(0)=2C_2=10$ 得 $C_2=5$。故 $y=5\mathrm{e}^{3x}\sin2x$：振幅按 $\mathrm{e}^{3x}$ 增长的振荡。$\square$

!!! example "例 6.2（待定系数与共振乘子）"
    求 $y''-9y=\mathrm{e}^{3x}$ 的通解。

??? note "解答"
    特征方程 $r^2-9=0$ 给出 $r=\pm3$，故 $y_c=C_1\mathrm{e}^{3x}+C_2\mathrm{e}^{-3x}$。若试 $y_p=A\mathrm{e}^{3x}$，代入左端得 $9A\mathrm{e}^{3x}-9A\mathrm{e}^{3x}=0\ne\mathrm{e}^{3x}$，这正是撞车（$\mathrm{e}^{3x}$ 已是齐次解）。改试 $y_p=Ax\mathrm{e}^{3x}$：
    
    $$y_p''-9y_p=A\mathrm{e}^{3x}(6+9x)-9Ax\mathrm{e}^{3x}=6A\mathrm{e}^{3x}\ \Longrightarrow\ A=\frac16 .$$
    
    故通解为 $y=C_1\mathrm{e}^{3x}+C_2\mathrm{e}^{-3x}+\dfrac{x}{6}\mathrm{e}^{3x}$。这里乘一次 $x$ 就够，因为 $r=3$ 是单根。$\square$

!!! example "例 6.3（近频叠加与拍）"
    解 $0.5x''+8x=10\cos\pi t$、$x(0)=0$、$x'(0)=0$，并说明解是「高频振荡被低频包络调制」。

??? note "解答"
    这里 $m=0.5$、$k=8$、$F_0=10$、$\omega=\pi$，故 $\omega_0=\sqrt{8/0.5}=4\ne\pi$。由定理 4.1，
    
    $$x_p=\frac{10}{0.5(16-\pi^2)}\cos\pi t=\frac{20}{16-\pi^2}\cos\pi t .$$
    
    通解为 $x=C_1\cos4t+C_2\sin4t+x_p$；由 $x(0)=0$ 得 $C_1=-20/(16-\pi^2)$，由 $x'(0)=4C_2=0$ 得 $C_2=0$。于是
    
    $$x=\frac{20}{16-\pi^2}\left(\cos\pi t-\cos4t\right)=\frac{40}{16-\pi^2}\sin\frac{4-\pi}{2}t\ \sin\frac{4+\pi}{2}t .$$
    
    两个 $\sin$ 的频率之比约为 $1:8$，于是出现周期性的**拍**：高频振荡被低频包络调制。代入 $16-\pi^2\approx6.13$ 得包络振幅约 $6.53$，与教材 p.112 的图一致。$\square$

## 习题

1. 解 $y''+4y'+4y=0$、$y(0)=1$、$y'(0)=3$。
2. 求 $y''-y'-6y=\mathrm{e}^{2x}$ 的一个特解，并说明为什么不需要乘 $x$。
3. 用变参数法求 $y''+y=\sec x$ 的一个特解。

??? note "习题答案"
    **1.** 特征方程 $(r+2)^2=0$ 有重根 $r=-2$，故 $y=(C_1+C_2x)\mathrm{e}^{-2x}$。由 $y(0)=C_1=1$，又 $y'=(C_2-2C_1-2C_2x)\mathrm{e}^{-2x}$ 给出 $y'(0)=C_2-2=3$，故 $C_2=5$，即 $y=(1+5x)\mathrm{e}^{-2x}$。
    
    **2.** 特征根为 $3$ 与 $-2$，$2$ 不是特征根，故试 $y_p=A\mathrm{e}^{2x}$；代入得 $(4A-2A-6A)\mathrm{e}^{2x}=-4A\mathrm{e}^{2x}=\mathrm{e}^{2x}$，故 $A=-1/4$，即 $y_p=-\mathrm{e}^{2x}/4$。
    
    **3.** 齐次解 $y_c=C_1\cos x+C_2\sin x$，$W=\cos^2x+\sin^2x=1$。于是 $u_1'=-\sin x\sec x=-\tan x$、$u_2'=\cos x\sec x=1$，积分得 $u_1=\ln|\cos x|$、$u_2=x$，故 $y_p=\cos x\ln|\cos x|+x\sin x$。

## 相关页面

- [一阶方程](ode-first-order.md)：本页的线性结构与积分因子都从那里来。
- [常微分方程](index.md)：本区目录与四页的阅读顺序。
- [拉普拉斯变换](../math-physics/laplace-transform.md)：用变换把带初值的常系数方程化为代数方程，正对本页第 3、4 节的问题。
- [复数与平面点集](../math-physics/complex.md)：Euler 公式与复指数，是定理 2.1(iii) 的前提。
- [常微分方程数值解](../numerical-analysis/ode.md)：强迫振动、刚性方程与变步长方法在这里走向实用。

## 教材出处

教材：*Notes on Diffy Qs: Differential Equations for Engineers*（Jiří Lebl，版本 6.11，CC BY-NC-SA），第 2 章「Higher-order linear ODEs」，PDF p.81–117。本页对应 §2.1 二阶线性方程（p.81–84）、§2.2 常系数方程与特征方程（p.84–89）、§2.4 机械振动（p.96–103）、§2.5 非齐次方程：待定系数法与变参数法（p.104–110）与 §2.6 强迫振动与共振（p.111–117）。
