# 多元函数微分学

一元的导数只有一个自变量，到了 $\mathbb{R}^n$ 要回答的问题变成两个：沿哪个方向变化、变化多快。偏导数只看得见坐标轴，全微分却要求同一个线性主部在所有方向上同时有效，这两者之间的落差是本页全部反例与定理的来源。有了可微性之后，方向导数、链式法则、隐函数求导、Taylor 展开与极值条件都成了同一件事的侧面：用线性映射（梯度、Jacobi 矩阵、Hessian）逼近非线性函数。

!!! tip "前置与后续"
    前置：一元导数、中值定理与带余项的 Taylor 公式见[连续性与导数](../real-analysis/lebl-continuity-derivative.md)，内积与正交性见[内积空间](../linear-algebra/axler-inner-product.md)。后续：Hessian 的半正定性与凸性等价，见[凸函数](../../opt/convex-functions.md)；把等式约束换成不等式约束，$\nabla f=\lambda\nabla g$ 就推广为[最优性条件](../../opt/optimality.md)里的 KKT 条件。

## 1. 偏导数、全微分与可微

固定其余变量、只让一个变量动，就得到偏导数。这样算最省事，一元求导的规则原样可用，但它只摸到坐标轴方向的斜率。真正需要的是**线性主部**：一个在任意方向上都有效的同一个仿射近似。它的存在性远不是偏导数存在所能保证的。

!!! abstract "定义 1.1（偏导数）"
    设 $f$ 在点 $\boldsymbol x_0$ 的某邻域内有定义，$\boldsymbol e_i$ 是第 $i$ 个坐标单位向量。若极限

    $$\partial_i f(\boldsymbol x_0)=\frac{\partial f}{\partial x_i}(\boldsymbol x_0)=\lim_{h\to0}\frac{f(\boldsymbol x_0+h\boldsymbol e_i)-f(\boldsymbol x_0)}{h}$$

    存在，就称它为 $f$ 在 $\boldsymbol x_0$ 处对第 $i$ 个变量的**偏导数**。计算时把其余变量当作常数，一元求导法则即可原样使用。

!!! abstract "定义 1.2（可微与全微分）"
    若存在常向量 $\boldsymbol A=(A_1,\dots,A_n)$ 使

    $$f(\boldsymbol x_0+\boldsymbol h)=f(\boldsymbol x_0)+\boldsymbol A\cdot\boldsymbol h+o(\|\boldsymbol h\|)\qquad(\boldsymbol h\to\boldsymbol 0),$$

    则称 $f$ 在 $\boldsymbol x_0$ **可微**，线性函数 $\boldsymbol A\cdot\boldsymbol h$ 称为 $f$ 在 $\boldsymbol x_0$ 的**全微分**，记作 $\mathrm{d}f=\sum_{i}A_ih_i$。主部是唯一的：取 $\boldsymbol h=t\boldsymbol e_i$ 就把 $A_i$ 逼成偏导（定理 1.1）。

!!! abstract "定理 1.1（可微蕴含连续）"
    若 $f$ 在 $\boldsymbol x_0$ 可微，则 $f$ 在 $\boldsymbol x_0$ 连续，且每个偏导存在并等于 $\boldsymbol A$ 的对应分量。

??? note "证明"
    **要证**：$\lim_{\boldsymbol h\to\boldsymbol 0}f(\boldsymbol x_0+\boldsymbol h)=f(\boldsymbol x_0)$，且 $A_i=\partial_if(\boldsymbol x_0)$。

    **已知**：可微的定义 1.2，即 $f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)=\boldsymbol A\cdot\boldsymbol h+o(\|\boldsymbol h\|)$；Cauchy–Schwarz 不等式 $|\boldsymbol A\cdot\boldsymbol h|\le\|\boldsymbol A\|\,\|\boldsymbol h\|$。

    **第一步（连续）**：由 Cauchy–Schwarz，$|\boldsymbol A\cdot\boldsymbol h|\le\|\boldsymbol A\|\|\boldsymbol h\|\to0$，而 $o(\|\boldsymbol h\|)\to0$，两项相加使 $f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)\to0$。

    **第二步（偏导存在）**：取 $\boldsymbol h=t\boldsymbol e_i$，得 $f(\boldsymbol x_0+t\boldsymbol e_i)-f(\boldsymbol x_0)=tA_i+o(|t|)$。两边除以 $t$ 后令 $t\to0$，右端的 $o(|t|)/t\to0$，故 $A_i=\partial_if(\boldsymbol x_0)$。

    **结论**：全微分的系数被偏导唯一确定，「可微」蕴含「全部偏导存在」，并给出比连续性更强的信息。$\square$

!!! abstract "定理 1.2（偏导连续蕴含可微）"
    设 $f$ 在 $\boldsymbol x_0$ 的某邻域内偏导都存在，且各 $\partial_if$ 在该邻域内连续（即 $f\in C^1$），则 $f$ 在 $\boldsymbol x_0$ 可微。

??? note "证明"
    **要证**：存在 $\boldsymbol A$ 使 $f(x_0+h,y_0+k)-f(x_0,y_0)=f_x(\boldsymbol x_0)h+f_y(\boldsymbol x_0)k+o(\rho)$，其中 $\rho=\sqrt{h^2+k^2}$；二元写开后 $n$ 元按同样的折线逐段做。

    **已知**：$f_x,f_y$ 在 $\boldsymbol x_0=(x_0,y_0)$ 的邻域内存在、在该点连续；一元中值定理 $g(b)-g(a)=g'(\xi)(b-a)$。

    **第一步（拆成两段坐标变化）**：先动 $x$ 再动 $y$，每一段只让一个变量变，才能逐段用一元中值定理：

    $$f(x_0+h,y_0+k)-f(x_0,y_0)=\big[f(x_0+h,y_0+k)-f(x_0,y_0+k)\big]+\big[f(x_0,y_0+k)-f(x_0,y_0)\big].$$

    **第二步（逐段用中值定理）**：第一段固定 $y=y_0+k$，得 $=f_x(x_0+\theta h,y_0+k)\,h$；第二段固定 $x=x_0$，得 $=f_y(x_0,y_0+\eta k)\,k$，其中 $\theta,\eta\in(0,1)$。

    **第三步（用偏导连续换掉系数）**：偏导连续给 $f_x(x_0+\theta h,y_0+k)=f_x(\boldsymbol x_0)+\varepsilon_1$、$f_y(x_0,y_0+\eta k)=f_y(\boldsymbol x_0)+\varepsilon_2$，且 $|\varepsilon_i|\to0$。代回得

    $$f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)=f_x(\boldsymbol x_0)h+f_y(\boldsymbol x_0)k+\varepsilon_1h+\varepsilon_2k,$$

    而 $|\varepsilon_1h+\varepsilon_2k|\le(|\varepsilon_1|+|\varepsilon_2|)\rho=o(\rho)$，余项满足定义 1.2 的要求。

    **结论**：取 $\boldsymbol A=\nabla f(\boldsymbol x_0)$ 即得可微。条件「偏导连续」只是充分，下面的反例说明它不能减弱成「偏导存在」。$\square$

偏导存在甚至推不出连续。反例是 $f(x,y)=\dfrac{xy}{x^2+y^2}$（$(x,y)\ne(0,0)$）、$f(0,0)=0$：它在原点的两个偏导都是 $0$（沿坐标轴恒为零），但沿 $y=x$ 有 $f(t,t)\to\frac12\ne f(0,0)$，故不连续。可微要求所有方向同时线性化，它蕴含连续、蕴含偏导存在；这两个箭头都不能反推。

## 2. 方向导数与梯度

偏导只回答坐标轴方向的变化率，实际问题常要问沿任意方向的变化率：沿某条射线升温多快、沿给定曲线爬升多陡。方向导数就是这个量，而可微性保证它能由同一个向量与方向的内积一次算出，这个向量就是梯度。

!!! abstract "定义 2.1（方向导数）"
    设 $f$ 在 $\boldsymbol x_0$ 的邻域内有定义，$\boldsymbol u$ 是单位向量。若极限

    $$D_{\boldsymbol u}f(\boldsymbol x_0)=\lim_{t\to0^{+}}\frac{f(\boldsymbol x_0+t\boldsymbol u)-f(\boldsymbol x_0)}{t}$$

    存在，则称为 $f$ 沿 $\boldsymbol u$ 的**方向导数**。取 $\boldsymbol u=\boldsymbol e_i$ 回到偏导；取 $\boldsymbol u=-\boldsymbol e_i$ 得 $-\partial_if$，所以此处必须写 $t\to0^{+}$。

!!! abstract "定义 2.2（梯度）"
    若 $f$ 在 $\boldsymbol x_0$ 的全部偏导存在，则称向量

    $$\nabla f(\boldsymbol x_0)=\big(\partial_1f(\boldsymbol x_0),\dots,\partial_nf(\boldsymbol x_0)\big)$$

    为 $f$ 在 $\boldsymbol x_0$ 的**梯度**。

!!! abstract "定理 2.1（可微时方向导数由梯度给出）"
    若 $f$ 在 $\boldsymbol x_0$ 可微，则对每个单位向量 $\boldsymbol u$ 有 $D_{\boldsymbol u}f(\boldsymbol x_0)=\nabla f(\boldsymbol x_0)\cdot\boldsymbol u$，且

    $$\max_{\|\boldsymbol u\|=1}D_{\boldsymbol u}f(\boldsymbol x_0)=\|\nabla f(\boldsymbol x_0)\|,\qquad\min_{\|\boldsymbol u\|=1}D_{\boldsymbol u}f(\boldsymbol x_0)=-\|\nabla f(\boldsymbol x_0)\|,$$

    最大值在 $\boldsymbol u=\nabla f/\|\nabla f\|$ 处取到，最小值在相反方向取到。

??? note "推导"
    **要证**：$D_{\boldsymbol u}f(\boldsymbol x_0)=\nabla f(\boldsymbol x_0)\cdot\boldsymbol u$，且关于单位方向的最大值为 $\|\nabla f\|$、最小值为 $-\|\nabla f\|$。

    **已知**：可微的定义 1.2，$\nabla f(\boldsymbol x_0)$ 是线性主部的系数（定理 1.1）；Cauchy–Schwarz 不等式 $|\boldsymbol a\cdot\boldsymbol b|\le\|\boldsymbol a\|\|\boldsymbol b\|$，等号当且仅当两者线性相关。

    **第一步（算子极限）**：沿射线取 $\boldsymbol h=t\boldsymbol u$（$t>0$），可微定义给

    $$f(\boldsymbol x_0+t\boldsymbol u)-f(\boldsymbol x_0)=t\,\nabla f(\boldsymbol x_0)\cdot\boldsymbol u+o(t),$$

    两边除以 $t$ 并令 $t\to0^{+}$，$o(t)/t\to0$，即得方向导数等于内积。

    **第二步（Cauchy–Schwarz 定界）**：$\|\boldsymbol u\|=1$ 时 $|\nabla f\cdot\boldsymbol u|\le\|\nabla f\|$，于是 $-\|\nabla f\|\le D_{\boldsymbol u}f\le\|\nabla f\|$。

    **第三步（等号可取）**：取 $\boldsymbol u=\nabla f/\|\nabla f\|$ 得上界，取 $\boldsymbol u=-\nabla f/\|\nabla f\|$ 得下界，故两个最值都能达到。

    **结论**：梯度指向增长最快的方向，模就是最大方向导数；$n=2$ 时等值线 $f=c$ 在点处的切线与 $\nabla f$ 垂直。$\square$

等值面 $f(\boldsymbol x)=c$ 的法向量就是 $\nabla f$：沿曲面内任一曲线 $\boldsymbol\gamma$ 有 $f(\boldsymbol\gamma(t))\equiv c$，求导得 $\nabla f\cdot\boldsymbol\gamma'(0)=0$。于是曲面 $z=f(x,y)$ 在 $(x_0,y_0)$ 的切平面为 $z=f(x_0,y_0)+f_x(x_0,y_0)(x-x_0)+f_y(x_0,y_0)(y-y_0)$，而等值线的切线是 $f_x(x_0,y_0)(x-x_0)+f_y(x_0,y_0)(y-y_0)=0$。

## 3. 复合函数与隐函数求导

多变量函数很少以显式公式出现：它们通常是若干中间变量的复合，或者由某个方程决定而写不出解析式。链式法则把「外层线性化」与「内层线性化」相乘，隐函数求导则把方程本身线性化——它们都是把定义 1.2 的线性主部用到复合与方程上的结果。

!!! abstract "定理 3.1（链式法则与 Jacobi 矩阵）"
    设 $\boldsymbol g$ 在 $\boldsymbol t_0$ 可微、$f$ 在 $\boldsymbol u_0=\boldsymbol g(\boldsymbol t_0)$ 可微，则 $f\circ\boldsymbol g$ 在 $\boldsymbol t_0$ 可微，且

    $$J_{f\circ\boldsymbol g}(\boldsymbol t_0)=J_f(\boldsymbol u_0)\,J_g(\boldsymbol t_0),\qquad\text{即}\qquad\frac{\partial z}{\partial t_j}=\sum_{i=1}^{m}\frac{\partial z}{\partial u_i}\,\frac{\partial u_i}{\partial t_j},$$

    其中 $J_g=(\partial u_i/\partial t_j)$ 是内层的 Jacobi 矩阵，$z=f(u_1,\dots,u_m)$。

??? note "推导"
    **要证**：$f\circ\boldsymbol g$ 可微，其微分等于两个线性映射的复合。

    **已知**：$\boldsymbol g(\boldsymbol t_0+\boldsymbol s)=\boldsymbol u_0+J_g\boldsymbol s+o(\|\boldsymbol s\|)$；$f(\boldsymbol u_0+\boldsymbol h)=f(\boldsymbol u_0)+J_f\boldsymbol h+o(\|\boldsymbol h\|)$（定义 1.2）；线性映射满足 $\|J_f\boldsymbol h\|\le\|J_f\|\,\|\boldsymbol h\|$。

    **第一步（代换增量）**：令 $\boldsymbol h=\boldsymbol g(\boldsymbol t_0+\boldsymbol s)-\boldsymbol u_0$，则 $\|\boldsymbol h\|\le(\|J_g\|+1)\|\boldsymbol s\|$，即 $\|\boldsymbol h\|=O(\|\boldsymbol s\|)$。

    **第二步（外层展开）**：代入 $f$ 得 $f(\boldsymbol g(\boldsymbol t_0+\boldsymbol s))=f(\boldsymbol u_0)+J_fJ_g\boldsymbol s+J_f\,o(\|\boldsymbol s\|)+o(\|\boldsymbol h\|)$。

    **第三步（余项归并）**：$J_f\,o(\|\boldsymbol s\|)=o(\|\boldsymbol s\|)$ 因为 $J_f$ 固定；$\|\boldsymbol h\|=O(\|\boldsymbol s\|)$ 又使 $o(\|\boldsymbol h\|)=o(\|\boldsymbol s\|)$，两项合成一个 $o(\|\boldsymbol s\|)$。

    **结论**：微分为 $J_fJ_g$，写成分量就是「外层偏导乘内层偏导再求和」。一阶全微分因此有形式不变性 $\mathrm{d}z=\sum_i\frac{\partial z}{\partial u_i}\,\mathrm{d}u_i$。$\square$

!!! abstract "定理 3.2（隐函数定理的微分形式）"
    设 $F$ 在 $(x_0,y_0)$ 的 $C^1$ 邻域内定义、$F(x_0,y_0)=0$，且 $F_y(x_0,y_0)\ne0$。则在 $x_0$ 的某邻域内存在唯一的 $C^1$ 函数 $y=y(x)$ 满足 $y(x_0)=y_0$、$F(x,y(x))=0$，且

    $$y'(x)=-\frac{F_x(x,y(x))}{F_y(x,y(x))}.$$

??? note "推导"
    **要证**：$y=y(x)$ 可微且导数等于 $-F_x/F_y$。

    **已知**：$F(x,y(x))\equiv0$ 且 $y(x_0)=y_0$；$F$ 在 $(x_0,y_0)$ 可微（定义 1.2）；链式法则（定理 3.1）；$F_y\ne0$。

    **第一步（对方程求导）**：把 $x\mapsto(x,y(x))$ 看成复合，链式法则给

    $$0=\frac{\mathrm{d}}{\mathrm{d}x}F(x,y(x))=F_x(x,y(x))+F_y(x,y(x))\,y'(x).$$

    **第二步（解出 $y'$）**：$F_y\ne0$ 允许两边除以 $F_y$，得 $y'=-F_x/F_y$。

    **结论**：求隐函数的导数不必先写出 $y$，只要 $F_y\ne0$；$F_y=0$ 处可能出现两支或竖直切线，这正是定理要附加条件的原因。$\square$

方程组的情形同理：$F(x,y,z)=0$、$G(x,y,z)=0$ 决定 $y=y(x)$、$z=z(x)$ 时，对方程组求导得 $F_x+F_yy'+F_zz'=0$、$G_x+G_yy'+G_zz'=0$，只要 Jacobi 行列式 $\partial(F,G)/\partial(y,z)\ne0$ 就能解出 $(y',z')$。

## 4. 二元 Taylor 展开与 Hessian

一阶近似只说「局部像平面」，判断极值却要看二次项。多元函数的二次项由一个对称矩阵给出，于是「二阶条件」变成了二次型的正定性问题——这是分析与线性结构接轨最近的地方。

!!! abstract "定义 4.1（Hessian 矩阵）"
    若 $f$ 在 $\boldsymbol x_0$ 的邻域内二阶偏导存在，称

    $$H_f(\boldsymbol x_0)=\left(\frac{\partial^{2}f}{\partial x_i\partial x_j}(\boldsymbol x_0)\right)_{n\times n}$$

    为 $f$ 的 **Hessian 矩阵**。$f\in C^2$ 时混合偏导可换序，$H_f$ 对称，因而有实特征值与正交特征向量组。

!!! abstract "定理 4.1（带 Peano 余项的二阶展开）"
    设 $f$ 在 $\boldsymbol x_0$ 的邻域内 $C^2$，则

    $$f(\boldsymbol x_0+\boldsymbol h)=f(\boldsymbol x_0)+\nabla f(\boldsymbol x_0)\cdot\boldsymbol h+\tfrac12\,\boldsymbol h^{T}H_f(\boldsymbol x_0)\,\boldsymbol h+o(\|\boldsymbol h\|^{2}).$$

    二元写开时二次项是 $f_{xx}h^2+2f_{xy}hk+f_{yy}k^2$，各二阶偏导都在 $\boldsymbol x_0$ 处取值。

??? note "推导"
    **要证**：二阶展开式成立，二次项由 Hessian 给出。

    **已知**：$f\in C^2$，故 $H_f$ 对称且在 $\boldsymbol x_0$ 连续；一元带积分余项的 Taylor 公式 $g(1)=g(0)+g'(0)+\int_0^1(1-t)g''(t)\,\mathrm{d}t$；链式法则（定理 3.1）。

    **第一步（降为一元）**：固定 $\boldsymbol h$，令 $\varphi(t)=f(\boldsymbol x_0+t\boldsymbol h)$，则 $\varphi$ 在 $[0,1]$ 上二阶连续可导，一元 Taylor 公式给

    $$f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)-\varphi'(0)=\int_0^1(1-t)\,\varphi''(t)\,\mathrm{d}t.$$

    **第二步（算两个导数）**：链式法则给 $\varphi'(0)=\nabla f(\boldsymbol x_0)\cdot\boldsymbol h$ 与 $\varphi''(t)=\boldsymbol h^{T}H_f(\boldsymbol x_0+t\boldsymbol h)\,\boldsymbol h$。

    **第三步（把 $H_f$ 换成 $\boldsymbol x_0$ 处的值）**：由 $H_f$ 连续，$\max_{0\le t\le1}\|H_f(\boldsymbol x_0+t\boldsymbol h)-H_f(\boldsymbol x_0)\|\to0$（$\|\boldsymbol h\|\to0$）；又 $\int_0^1(1-t)\,\mathrm{d}t=\frac12$，故

    $$\int_0^1(1-t)\,\boldsymbol h^{T}H_f(\boldsymbol x_0+t\boldsymbol h)\,\boldsymbol h\,\mathrm{d}t=\tfrac12\,\boldsymbol h^{T}H_f(\boldsymbol x_0)\,\boldsymbol h+o(\|\boldsymbol h\|^{2}).$$

    这一步不能只对固定方向用 Peano 形式的 $o(t^2)$ 再令 $t=1$：余项必须对 $\boldsymbol h$ 一致，积分形式才安全。

    **结论**：一阶项是梯度、二阶项是 Hessian 的二次型，局部行为由 $\boldsymbol h^{T}H\boldsymbol h$ 的符号决定。$\square$

## 5. 无条件极值与 Lagrange 乘子法

找极值先解 $\nabla f=\boldsymbol 0$，再用 Hessian 判断类型。有等式约束时不能直接令梯度为零：可行方向只剩曲面内的那些，而在曲面内移动是被允许的，所以只能沿曲面切向做比较。

!!! abstract "定义 5.1（极值与驻点）"
    设 $f$ 在 $\boldsymbol x_0$ 的邻域内有定义。若存在 $\delta>0$，使 $\|\boldsymbol h\|<\delta$ 时恒有 $f(\boldsymbol x_0+\boldsymbol h)\ge f(\boldsymbol x_0)$（或恒有 $\le$），则称 $\boldsymbol x_0$ 为**局部极小点**（**局部极大点**）。可微时满足 $\nabla f(\boldsymbol x_0)=\boldsymbol 0$ 的点称为**驻点**；内部区域的极值点必是驻点，否则沿 $\pm\nabla f$ 移动就会下降（定理 2.1）。

!!! abstract "定理 5.1（二阶充分条件）"
    设 $f\in C^2$ 且 $\nabla f(\boldsymbol x_0)=\boldsymbol 0$。若 $H_f(\boldsymbol x_0)$ 正定，则 $\boldsymbol x_0$ 是严格局部极小点；若负定，则是严格局部极大点；若既有正特征值又有负特征值（不定），则 $\boldsymbol x_0$ 不是极值点，而是鞍点。

??? note "证明"
    **要证**：$H=H_f(\boldsymbol x_0)$ 正定时存在 $\delta>0$，使 $0<\|\boldsymbol h\|<\delta$ 时 $f(\boldsymbol x_0+\boldsymbol h)>f(\boldsymbol x_0)$。

    **已知**：$\nabla f(\boldsymbol x_0)=\boldsymbol 0$；二阶 Taylor 展开（定理 4.1）；$H$ 正定，即存在 $\lambda_{\min}>0$ 使 $\boldsymbol h^{T}H\boldsymbol h\ge\lambda_{\min}\|\boldsymbol h\|^{2}$；正定也保证 $\lambda_{\min}=\min_{\|\boldsymbol u\|=1}\boldsymbol u^{T}H\boldsymbol u$。

    **第一步（代入展开）**：一阶项为零，故

    $$f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)=\tfrac12\boldsymbol h^{T}H\boldsymbol h+o(\|\boldsymbol h\|^{2})\ge\tfrac{\lambda_{\min}}{2}\|\boldsymbol h\|^{2}+o(\|\boldsymbol h\|^{2}).$$

    **第二步（吸收余项）**：余项满足 $|o(\|\boldsymbol h\|^{2})|\le\tfrac{\lambda_{\min}}{4}\|\boldsymbol h\|^{2}$ 只要 $\|\boldsymbol h\|$ 足够小，此时差 $\ge\tfrac{\lambda_{\min}}{4}\|\boldsymbol h\|^{2}>0$。

    **结论**：正定即严格极小、负定即严格极大；不定时二次型在两条不同的直线上取相反的号，沿这两条线移动都使 $f$ 下降，故为鞍点。$\square$

二元时记 $A=f_{xx},B=f_{xy},C=f_{yy}$，$H=\begin{pmatrix}A&B\\B&C\end{pmatrix}$，于是正定等价于 $A>0$、$AC-B^2>0$，负定等价于 $A<0$、$AC-B^2>0$，而 $AC-B^2<0$ 必为鞍点。$AC-B^2=0$ 时二阶信息不足：$x^4+y^4$ 与 $x^4-y^4$ 在原点处 Hessian 都是零矩阵，前者是极小点、后者是鞍点。

!!! abstract "定理 5.2（Lagrange 乘子法）"
    设 $f,g\in C^1$，$\boldsymbol x_0$ 是 $f$ 在约束面 $S=\{\boldsymbol x:g(\boldsymbol x)=0\}$ 上的局部极值点，且 $\nabla g(\boldsymbol x_0)\ne\boldsymbol 0$（约束正则）。则存在 $\lambda\in\mathbb{R}$ 使

    $$\nabla f(\boldsymbol x_0)=\lambda\,\nabla g(\boldsymbol x_0).$$

    多个约束 $g_1=\dots=g_m=0$ 时右端换成 $\sum_i\lambda_i\nabla g_i(\boldsymbol x_0)$，条件是 $\nabla g_1,\dots,\nabla g_m$ 线性无关。

??? note "推导"
    **要证**：存在 $\lambda$ 使 $\nabla f(\boldsymbol x_0)=\lambda\nabla g(\boldsymbol x_0)$。

    **已知**：$\nabla g(\boldsymbol x_0)\ne\boldsymbol 0$，故 $S$ 在 $\boldsymbol x_0$ 附近是 $n-1$ 维光滑曲面，切空间 $T=\{\boldsymbol u:\nabla g(\boldsymbol x_0)\cdot\boldsymbol u=0\}$；方向导数公式（定理 2.1）。

    **第一步（切向上的方向导数为零）**：任取 $\boldsymbol u\in T$，$T$ 的维数与隐函数定理（定理 3.2）保证存在曲线 $\boldsymbol\gamma\subset S$ 使 $\boldsymbol\gamma(0)=\boldsymbol x_0$、$\boldsymbol\gamma'(0)=\boldsymbol u$。因 $\boldsymbol x_0$ 是约束极值点，$t\mapsto f(\boldsymbol\gamma(t))$ 在 $0$ 取极值，故

    $$0=\frac{\mathrm{d}}{\mathrm{d}t}f(\boldsymbol\gamma(t))\Big|_{t=0}=\nabla f(\boldsymbol x_0)\cdot\boldsymbol u.$$

    **第二步（正交于切空间即平行于法向）**：上式对一切 $\boldsymbol u\in T$ 成立，故 $\nabla f(\boldsymbol x_0)\perp T$；而 $T$ 的正交补是一维的、由 $\nabla g(\boldsymbol x_0)$ 张成，所以两者只差一个比例因子 $\lambda$。

    **结论**：极值点处 $f$ 的等值面与约束面相切，两个法向量平行；实际求解时联立 $\nabla f=\lambda\nabla g$ 与 $g=0$，再比较各候选点的函数值。$\square$

几何含义值得记牢：若 $\nabla f$ 与 $\nabla g$ 不平行，$\nabla f$ 在切空间 $T$ 上的投影就非零，沿约束面朝这个投影方向移动 $f$ 会变大，于是该点绝不可能是约束极值点。$\lambda$ 只表示两个法向量的比例，它的正负没有绝对意义。

## 6. 最小二乘的几何解释

超定方程组 $A\boldsymbol x=\boldsymbol b$（$m>n$）一般无解，因为 $\boldsymbol b$ 通常不在 $A$ 的列空间里。退一步不要求等式成立，只让残差尽量小；取平方是因为它的梯度是线性的，极小化于是归结为一个线性方程组。

!!! abstract "定理 6.1（正规方程与正交投影）"
    设 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol b\in\mathbb{R}^m$、$J(\boldsymbol x)=\|\boldsymbol b-A\boldsymbol x\|_2^2$，则 $\nabla J(\boldsymbol x)=2A^{T}(A\boldsymbol x-\boldsymbol b)$，且

    $$\nabla J(\boldsymbol x)=\boldsymbol 0\iff A^{T}A\boldsymbol x=A^{T}\boldsymbol b.$$

    $A$ 列满秩时 $\hat{\boldsymbol x}=(A^{T}A)^{-1}A^{T}\boldsymbol b$ 是唯一极小点，残差 $\boldsymbol r=\boldsymbol b-A\hat{\boldsymbol x}$ 与列空间 $\operatorname{Col}(A)$ 正交，$A\hat{\boldsymbol x}$ 是 $\boldsymbol b$ 在 $\operatorname{Col}(A)$ 上的正交投影。

??? note "推导"
    **要证**：$\nabla J$ 等于 $2A^{T}(A\boldsymbol x-\boldsymbol b)$，驻点方程即正规方程，且此时残差垂直于 $\operatorname{Col}(A)$。

    **已知**：$\|\boldsymbol y\|_2^2=\boldsymbol y^{T}\boldsymbol y$；梯度与偏导的关系（定义 2.2、定理 1.1）；链式法则（定理 3.1）；$A^{T}A$ 对称半正定，列满秩时正定。

    **第一步（展开并求梯度）**：$J(\boldsymbol x)=\boldsymbol b^{T}\boldsymbol b-2\boldsymbol x^{T}A^{T}\boldsymbol b+\boldsymbol x^{T}A^{T}A\boldsymbol x$ 是二次函数，记 $\boldsymbol a_i$ 为 $A$ 的第 $i$ 列，则 $\partial_iJ=2\boldsymbol a_i^{T}(A\boldsymbol x-\boldsymbol b)$，合成即 $\nabla J=2A^{T}(A\boldsymbol x-\boldsymbol b)$。

    **第二步（驻点即正规方程）**：$\nabla J=\boldsymbol 0$ 等价于 $A^{T}(A\boldsymbol x-\boldsymbol b)=\boldsymbol 0$，即 $A^{T}A\boldsymbol x=A^{T}\boldsymbol b$；$A^{T}A$ 半正定使 $J$ 凸，故驻点就是全局极小点。

    **第三步（正交解释）**：$A^{T}\boldsymbol r=\boldsymbol 0$ 等价于 $\boldsymbol r$ 与 $A$ 的每一列正交，即 $\boldsymbol r\perp\operatorname{Col}(A)$。于是 $A\hat{\boldsymbol x}$ 是 $\boldsymbol b$ 沿列空间的正交投影，勾股定理给

    $$\|\boldsymbol b\|^{2}=\|A\hat{\boldsymbol x}\|^{2}+\|\boldsymbol r\|^{2}.$$

    **结论**：最小二乘就是投影：把 $\boldsymbol b$ 投到 $\operatorname{Col}(A)$ 上，残差是投出去的分量，其模正是最小误差。$\square$

平方是最方便的选择而不是唯一的选择：换成绝对值损失，估计量对离群点更稳健，代价是解不再由线性方程组给出（一维场合它的极小点就是数据的中位数）。另外 $A^{T}A$ 的条件数是 $A$ 条件数的平方，病态时直接求逆会把误差放大一个量级，实际计算用 QR 分解或奇异值分解，见[函数逼近](../numerical-analysis/approximation.md)。

## 例题

!!! example "例 1（偏导存在但不可微）"
    设 $f(x,y)=\dfrac{xy}{\sqrt{x^2+y^2}}$（$(x,y)\ne(0,0)$）、$f(0,0)=0$。求 $f_x(0,0)$、$f_y(0,0)$，并判断 $f$ 在原点是否连续、是否可微。

??? note "解答"
    沿坐标轴计算偏导：$f(h,0)=0$、$f(0,k)=0$，故 $f_x(0,0)=\lim_{h\to0}(0-0)/h=0$，$f_y(0,0)=0$。

    若可微，由定理 1.1 线性主部只能取 $\boldsymbol A=\boldsymbol 0$，要求 $f(h,k)=o\big(\sqrt{h^2+k^2}\big)$。取 $h=k=t>0$，则 $f(t,t)=\frac{t}{\sqrt2}$，而

    $$\frac{f(t,t)}{\sqrt{2}\,t}=\frac{1}{2}\not\to0,$$

    故不可微。另一方面 $|f(x,y)|\le\frac12\sqrt{x^2+y^2}\to0$（由 $2|xy|\le x^2+y^2$），所以 $f$ 在原点连续。$\square$

!!! example "例 2（球面上的线性函数）"
    在球面 $x^2+y^2+z^2=1$ 上求 $f(x,y,z)=x+2y+3z$ 的最大值与最小值。

??? note "解答"
    $\nabla f=(1,2,3)$、$\nabla g=2(x,y,z)$，乘子方程为 $(1,2,3)=2\lambda(x,y,z)$，即 $(x,y,z)=\frac{1}{2\lambda}(1,2,3)$。代回约束

    $$\frac{1+4+9}{4\lambda^{2}}=1\implies\lambda=\pm\frac{\sqrt{14}}{2},$$

    候选点为 $\pm\frac{1}{\sqrt{14}}(1,2,3)$，函数值 $f=\pm\frac{14}{\sqrt{14}}=\pm\sqrt{14}$。最大值 $\sqrt{14}$ 在 $\frac{1}{\sqrt{14}}(1,2,3)$ 取得，最小值在相反点取得。几何上 $f$ 的等值面是平面 $x+2y+3z=c$，与球面相切时 $|c|$ 取到极值，而 $|c|=\|\boldsymbol a\|\,\|\boldsymbol x\|=\sqrt{14}$（其中 $\boldsymbol a=(1,2,3)$）。$\square$

!!! example "例 3（最小二乘拟合直线）"
    用直线 $y=a+bx$ 拟合三点 $(0,1)$、$(1,2)$、$(2,4)$，求 $a,b$ 与残差平方和。

??? note "解答"
    设计矩阵与右端为 $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$、$\boldsymbol b=(1,2,4)^{T}$，于是 $A^{T}A=\begin{pmatrix}3&3\\3&5\end{pmatrix}$、$A^{T}\boldsymbol b=(7,10)^{T}$，解正规方程

    $$3a+3b=7,\qquad 3a+5b=10\implies b=\frac{3}{2},\ a=\frac{5}{6}.$$

    拟合值 $(5/6,\,7/3,\,23/6)$，残差 $(1/6,\,-1/3,\,1/6)$，平方和 $=1/36+4/36+1/36=1/6$。残差与 $A$ 的两列都正交：$\sum r_i=\frac16-\frac13+\frac16=0$，$\sum x_ir_i=0-\frac13+\frac26=0$，与定理 6.1 一致；又 $\|\boldsymbol b\|^{2}=21$、$\|A\hat{\boldsymbol x}\|^{2}=\frac{125}{6}$，两者之差正是 $\frac16$。$\square$

## 习题

1. 设 $f(x,y)=x^2-xy+y^2$。求 $f$ 在 $(1,2)$ 处方向导数最大的方向与最大值，并写出等值线 $f=3$ 在该点的切线方程。

2. 求 $f(x,y)=x^3+y^3-3xy$ 的全部驻点，并用二阶条件判断每个驻点的类型。

3. 用直线 $y=a+bx$ 拟合 $(1,1)$、$(2,3)$、$(3,4)$，求 $a,b$ 与残差平方和；验证残差与 $\operatorname{Col}(A)$ 正交，并说明为什么不直接计算 $(A^{T}A)^{-1}$。

??? note "习题答案"
    **1.** $\nabla f=(2x-y,\,-x+2y)$，在 $(1,2)$ 处为 $(0,3)$。最大方向导数沿 $\boldsymbol u=(0,1)$，值为 $3$；由定理 2.1，等值线 $f=3$ 的切线满足 $\nabla f\cdot((x,y)-(1,2))=0$，即 $3(y-2)=0$，是水平线 $y=2$。

    **2.** $\nabla f=(3x^2-3y,\,3y^2-3x)=\boldsymbol 0$ 给 $y=x^2$、$x=y^2$，故 $x^{4}=x$，实根只有 $x=0$ 与 $x=1$，驻点为 $(0,0)$、$(1,1)$。$H=\begin{pmatrix}6x&-3\\-3&6y\end{pmatrix}$：在 $(0,0)$ 处 $AC-B^2=0-9<0$，是鞍点；在 $(1,1)$ 处 $AC-B^2=36-9=27>0$ 且 $A=6>0$，是严格局部极小点，$f(1,1)=-1$。

    **3.** $A=\begin{pmatrix}1&1\\1&2\\1&3\end{pmatrix}$、$\boldsymbol b=(1,3,4)^{T}$，$A^{T}A=\begin{pmatrix}3&6\\6&14\end{pmatrix}$、$A^{T}\boldsymbol b=(8,19)^{T}$，解得 $b=\frac32$、$a=-\frac13$。拟合值 $(7/6,\,8/3,\,25/6)$，残差 $(-1/6,\,1/3,\,-1/6)$，平方和 $=1/36+4/36+1/36=1/6$；$\sum r_i=0$、$\sum x_ir_i=-\frac16+\frac23-\frac12=0$，故与列空间正交。$A^{T}A$ 的条件数是 $A$ 条件数的平方，病态时求逆会把舍入误差放大一个量级，实际用 QR 或奇异值分解。

## 相关页面

- [空间解析几何与向量代数](space-analytic-geometry.md)：内积、平面与曲面方程是本页方向导数、切平面与 Lagrange 乘子推导的语言。
- [连续性与导数](../real-analysis/lebl-continuity-derivative.md)：一元导数、中值定理与链式法则在 $n=1$ 的原型，本页的证明都靠把它用到一条射线上。
- [凸函数](../../opt/convex-functions.md)：Hessian 半正定与凸性等价，本页的二阶充分条件在那里升级为全局结论。
- [函数逼近](../numerical-analysis/approximation.md)：最小二乘的正交投影是逼近论的起点，QR 与 SVD 给出数值稳定的解法。
- 微分形式、外微分与向量场见 [向量场与微分形式](vector-fields-forms.md)；几何造型中的 Bernstein 多项式与 Bézier 曲线见 [Bernstein 多项式与 Bézier 曲线](bernstein-bezier.md)。
- [微积分](index.md)：本区十一个页面的阅读顺序。
