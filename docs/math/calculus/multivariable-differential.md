# 多元函数微分学

一元的导数只有一个自变量；到了 $\mathbb{R}^n$，要回答的是沿哪个方向变化、变化多快。偏导数只看坐标轴方向，全微分却要求同一个仿射近似在所有方向上同时有效，两者的落差正是本页反例与定理的来源。有了可微性，方向导数、链式法则、隐函数求导、Taylor 展开与极值条件都成为同一件事的侧面：用线性映射（梯度、Jacobi 矩阵）与 Hessian 二次型局部逼近非线性函数。

!!! tip "前置与后续"
    前置：[空间解析几何与向量代数](space-analytic-geometry.md)的向量、内积与曲面方程；[导数与中值定理](single-variable-differential-derivative.md)的一元导数与中值定理。后续：[重积分与场论公式](multiple-integrals.md)把偏导与积分合起来处理累积量；[最优性条件](../opt/optimality.md)把等式约束的乘子条件推广为 KKT 条件。

## 1. 偏导数、全微分与可微

固定其余变量、只让一个变量动，就得到偏导数；它只摸到坐标轴方向的斜率。真正需要的是一个在任意方向上都有效的同一个仿射近似。一元情形的严格讨论见[连续与导数](../real-analysis/lebl-continuity-derivative.md)。

!!! abstract "定义 1.1（偏导数）"
    设 $f$ 在点 $\boldsymbol x_0$ 的某邻域内有定义，$\boldsymbol e_i$ 是第 $i$ 个坐标单位向量。若极限

    $$\partial_i f(\boldsymbol x_0)=\frac{\partial f}{\partial x_i}(\boldsymbol x_0)=\lim_{h\to0}\frac{f(\boldsymbol x_0+h\boldsymbol e_i)-f(\boldsymbol x_0)}{h}$$

    存在，就称它为 $f$ 在 $\boldsymbol x_0$ 处对第 $i$ 个变量的**偏导数**；计算时把其余变量当作常数，一元求导法则原样可用。

!!! abstract "定义 1.2（可微与全微分）"
    若存在常向量 $\boldsymbol A=(A_1,\dots,A_n)$ 使

    $$f(\boldsymbol x_0+\boldsymbol h)=f(\boldsymbol x_0)+\boldsymbol A\cdot\boldsymbol h+o(\|\boldsymbol h\|)\qquad(\boldsymbol h\to\boldsymbol 0),$$

    则称 $f$ 在 $\boldsymbol x_0$ **可微**，线性函数 $\boldsymbol A\cdot\boldsymbol h$ 称为**全微分**（线性主部），记作 $\mathrm{d}f=\sum_i A_i h_i$；其中 $o(g)$ 表示 $g\to0$ 时与 $g$ 之比趋于 $0$ 的量。

!!! abstract "定理 1.1（可微蕴含连续）"
    若 $f$ 在 $\boldsymbol x_0$ 可微，则 $f$ 在 $\boldsymbol x_0$ 连续，且每个偏导存在并等于 $\boldsymbol A$ 的对应分量。

??? note "证明"
    **要证**：$\lim_{\boldsymbol h\to\boldsymbol 0}f(\boldsymbol x_0+\boldsymbol h)=f(\boldsymbol x_0)$，且 $A_i=\partial_i f(\boldsymbol x_0)$。

    **已知**：定义 1.2；Cauchy–Schwarz 不等式 $|\boldsymbol A\cdot\boldsymbol h|\le\|\boldsymbol A\|\|\boldsymbol h\|$。

    **第一步（连续）**：由 Cauchy–Schwarz，$\boldsymbol A\cdot\boldsymbol h\to0$ 且 $o(\|\boldsymbol h\|)\to0$，故 $f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)\to0$。

    **第二步（偏导存在）**：取 $\boldsymbol h=t\boldsymbol e_i$，得 $f(\boldsymbol x_0+t\boldsymbol e_i)-f(\boldsymbol x_0)=tA_i+o(|t|)$；除以 $t$ 并令 $t\to0$，得 $A_i=\partial_i f(\boldsymbol x_0)$。

    **结论**：线性主部的系数由偏导唯一确定，可微蕴含偏导存在且强于连续。$\square$

!!! abstract "定理 1.2（偏导连续蕴含可微）"
    设 $f$ 在 $\boldsymbol x_0$ 的某邻域内偏导都存在且连续（即 $f\in C^1$），则 $f$ 在 $\boldsymbol x_0$ 可微。

??? note "证明"
    **要证**：存在 $\boldsymbol A$ 使 $f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)=\boldsymbol A\cdot\boldsymbol h+o(\|\boldsymbol h\|)$。

    **已知**：$f$ 在 $\boldsymbol x_0$ 的邻域内偏导存在且连续；Lagrange 中值定理（[导数与中值定理](single-variable-differential-derivative.md) 的定理 3.3）。

    **第一步（拆成坐标折线）**：对 $\|\boldsymbol h\|$ 充分小，记 $\boldsymbol h=(h_1,\dots,h_n)$，令 $\boldsymbol x^{(k)}=\boldsymbol x_0+(h_1,\dots,h_k,0,\dots,0)$，则

    $$f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)=\sum_{k=1}^{n}\bigl[f(\boldsymbol x^{(k)})-f(\boldsymbol x^{(k-1)})\bigr].$$

    **第二步（逐段用中值定理）**：第 $k$ 段只让第 $k$ 个坐标变化，故存在 $\theta_k\in(0,1)$ 使

    $$f(\boldsymbol x^{(k)})-f(\boldsymbol x^{(k-1)})=\partial_k f\bigl(\boldsymbol x^{(k-1)}+\theta_k h_k\boldsymbol e_k\bigr)\,h_k.$$

    **第三步（连续性吸收系数差）**：上式右端为 $[\partial_k f(\boldsymbol x_0)+\varepsilon_k(\boldsymbol h)]h_k$，其中 $\varepsilon_k(\boldsymbol h)\to0$；又 $\sum_k|h_k|\le\sqrt n\|\boldsymbol h\|$，故

    $$f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)-\nabla f(\boldsymbol x_0)\cdot\boldsymbol h=\sum_{k=1}^n\varepsilon_k(\boldsymbol h)h_k=o(\|\boldsymbol h\|).$$

    **结论**：取 $\boldsymbol A=\nabla f(\boldsymbol x_0)$ 即满足定义 1.2；条件「偏导连续」只是充分条件。$\square$

偏导存在推不出连续：$f(x,y)=\dfrac{xy}{x^2+y^2}$（$(x,y)\ne(0,0)$）、$f(0,0)=0$ 在原点的两个偏导都为 $0$，但沿 $y=x$ 有 $f(t,t)=\frac12\ne f(0,0)$，故不连续。结合定理 1.1 的逆否命题，偏导存在也推不出可微；即使连续也未必可微。

## 2. 方向导数与梯度

偏导只回答坐标轴方向的变化率，实际问题常要问沿任意方向的变化率。方向导数刻画沿射线的变化率，可微性保证它能由梯度与方向的内积一次算出；内积与正交性的系统讨论见[内积空间与谱定理](../linear-algebra/axler-inner-product.md)。

!!! abstract "定义 2.1（方向导数）"
    设 $f$ 在 $\boldsymbol x_0$ 的某邻域内有定义，$\boldsymbol u$ 是单位向量。若极限

    $$D_{\boldsymbol u}f(\boldsymbol x_0)=\lim_{t\to0^+}\frac{f(\boldsymbol x_0+t\boldsymbol u)-f(\boldsymbol x_0)}{t}$$

    存在，则称它为 $f$ 沿 $\boldsymbol u$ 的**方向导数**。取 $\boldsymbol u=\boldsymbol e_i$ 回到偏导，取 $\boldsymbol u=-\boldsymbol e_i$ 得 $-\partial_i f$，所以此处必须写 $t\to0^+$。

!!! abstract "定义 2.2（梯度）"
    若 $f$ 在 $\boldsymbol x_0$ 的全部偏导存在，则称向量

    $$\nabla f(\boldsymbol x_0)=\bigl(\partial_1 f(\boldsymbol x_0),\dots,\partial_n f(\boldsymbol x_0)\bigr)$$

    为 $f$ 在 $\boldsymbol x_0$ 的**梯度**。

!!! abstract "定理 2.1（可微时方向导数由梯度给出）"
    若 $f$ 在 $\boldsymbol x_0$ 可微，则对每个单位向量 $\boldsymbol u$ 有 $D_{\boldsymbol u}f(\boldsymbol x_0)=\nabla f(\boldsymbol x_0)\cdot\boldsymbol u$，且

    $$\max_{\|\boldsymbol u\|=1}D_{\boldsymbol u}f(\boldsymbol x_0)=\|\nabla f(\boldsymbol x_0)\|,\qquad\min_{\|\boldsymbol u\|=1}D_{\boldsymbol u}f(\boldsymbol x_0)=-\|\nabla f(\boldsymbol x_0)\|,$$

    最大值在 $\boldsymbol u=\nabla f/\|\nabla f\|$、最小值在相反方向取到（$\nabla f\ne\boldsymbol 0$ 时）。

??? note "推导"
    **要证**：$D_{\boldsymbol u}f(\boldsymbol x_0)=\nabla f(\boldsymbol x_0)\cdot\boldsymbol u$，且单位方向上的最大值为 $\|\nabla f\|$、最小值为 $-\|\nabla f\|$。

    **已知**：可微的定义 1.2；$\nabla f(\boldsymbol x_0)$ 是线性主部的系数（定理 1.1）；Cauchy–Schwarz 不等式。

    **第一步（沿射线展开）**：取 $\boldsymbol h=t\boldsymbol u$（$t>0$），由定义 1.2，

    $$f(\boldsymbol x_0+t\boldsymbol u)-f(\boldsymbol x_0)=t\nabla f(\boldsymbol x_0)\cdot\boldsymbol u+o(t);$$

    除以 $t$ 并令 $t\to0^+$ 得方向导数等于内积。

    **第二步（Cauchy–Schwarz 定界）**：$\|\boldsymbol u\|=1$ 时 $|\nabla f\cdot\boldsymbol u|\le\|\nabla f\|$，故 $-\|\nabla f\|\le D_{\boldsymbol u}f\le\|\nabla f\|$。

    **第三步（等号可取）**：$\nabla f\ne\boldsymbol 0$ 时取 $\boldsymbol u=\pm\nabla f/\|\nabla f\|$ 分别达到上、下界；$\nabla f=\boldsymbol 0$ 时 $D_{\boldsymbol u}f\equiv0$，结论也成立。

    **结论**：梯度指向增长最快的方向，其模是最大方向导数。$\square$

公式的前提是 $f$ 可微：只有偏导存在或方向导数存在时，$D_{\boldsymbol u}f=\nabla f\cdot\boldsymbol u$ 未必成立。

## 3. 复合函数与隐函数求导

多变量函数很少以显式公式出现：它们通常是若干中间变量的复合，或由某个方程隐式确定。链式法则把外层与内层的线性化相乘，隐函数求导则把方程本身线性化。

!!! abstract "定理 3.1（链式法则与 Jacobi 矩阵）"
    设 $\boldsymbol g=(g_1,\dots,g_m)$ 在 $\boldsymbol t_0$ 可微、$f$ 在 $\boldsymbol u_0=\boldsymbol g(\boldsymbol t_0)$ 可微，则 $f\circ\boldsymbol g$ 在 $\boldsymbol t_0$ 可微，且

    $$J_{f\circ\boldsymbol g}(\boldsymbol t_0)=J_f(\boldsymbol u_0)J_g(\boldsymbol t_0),\qquad\text{即}\qquad\frac{\partial z}{\partial t_j}=\sum_{i=1}^{m}\frac{\partial z}{\partial u_i}\frac{\partial u_i}{\partial t_j},$$

    其中 $u_i=g_i(\boldsymbol t)$，$J_g=(\partial u_i/\partial t_j)$、$J_f=(\partial z/\partial u_i)$ 分别为内层与外层的 Jacobi 矩阵，$z=f(u_1,\dots,u_m)$。

??? note "推导"
    **要证**：$f\circ\boldsymbol g$ 可微，其微分是 $J_fJ_g$。

    **已知**：$\boldsymbol g(\boldsymbol t_0+\boldsymbol s)=\boldsymbol u_0+J_g\boldsymbol s+o(\|\boldsymbol s\|)$；$f(\boldsymbol u_0+\boldsymbol h)=f(\boldsymbol u_0)+J_f\boldsymbol h+o(\|\boldsymbol h\|)$（定义 1.2）；$J_f$ 是固定线性映射。

    **第一步（内层增量有界）**：令 $\boldsymbol h=\boldsymbol g(\boldsymbol t_0+\boldsymbol s)-\boldsymbol u_0$，则存在常数 $C$ 使 $\|\boldsymbol h\|\le C\|\boldsymbol s\|$（$\|\boldsymbol s\|$ 充分小），故 $o(\|\boldsymbol h\|)=o(\|\boldsymbol s\|)$。

    **第二步（外层展开）**：代入得

    $$f(\boldsymbol g(\boldsymbol t_0+\boldsymbol s))=f(\boldsymbol u_0)+J_fJ_g\boldsymbol s+J_f\,o(\|\boldsymbol s\|)+o(\|\boldsymbol s\|).$$

    **第三步（余项归并）**：固定线性映射 $J_f$ 与高阶无穷小相乘仍是 $o(\|\boldsymbol s\|)$，两项合成一个余项。

    **结论**：微分为 $J_fJ_g$，写成分量即「外层偏导乘内层偏导再求和」。$\square$

!!! abstract "定理 3.2（隐函数定理与隐函数求导）"
    设 $F$ 在 $(x_0,y_0)$ 的某邻域内有连续一阶偏导（即 $F\in C^1$），$F(x_0,y_0)=0$，且 $F_y(x_0,y_0)\ne0$。则存在 $x_0$ 的邻域 $U$ 与唯一的 $C^1$ 函数 $y:U\to\mathbb R$，使 $y(x_0)=y_0$、$F(x,y(x))=0$（$x\in U$），且

    $$y'(x)=-\frac{F_x(x,y(x))}{F_y(x,y(x))}.$$

    对 $m$ 个方程组成的方程组，把 $F_y$ 换成由各 $F_i$ 对所求变量的一阶偏导排成的 $m$ 阶 Jacobi 行列式，条件 $\ne0$ 与结论不变。

??? note "推导"
    **要证**：在定理 3.2 所给 $C^1$ 隐函数存在的条件下，$y'=-F_x/F_y$。

    **已知**：$y\in C^1$ 且 $F(x,y(x))\equiv0$（定理 3.2）；$F\in C^1$，由定理 1.2 可微；链式法则（定理 3.1）；$F_y\ne0$。

    **第一步（对方程求导）**：把 $x\mapsto(x,y(x))$ 看成复合，链式法则给

    $$0=\frac{\mathrm{d}}{\mathrm{d}x}F(x,y(x))=F_x(x,y(x))+F_y(x,y(x))y'(x).$$

    **第二步（解出 $y'$）**：$F_y\ne0$，两边除以 $F_y$ 得 $y'=-F_x/F_y$。

    **结论**：不必先写出 $y$ 即可求导；$F_y=0$ 处可能无法解出 $y$ 或出现竖直切线。$\square$

## 4. 多元 Taylor 展开与 Hessian

一阶近似只说「局部像平面」，判断极值却要看二次项。多元函数的二次项由 Hessian 矩阵给出，二阶条件于是化为二次型的正定性；一元 Taylor 公式见[Taylor 展开与极值](single-variable-differential-taylor.md)。

!!! abstract "定义 4.1（Hessian 矩阵）"
    若 $f$ 在 $\boldsymbol x_0$ 的邻域内二阶偏导存在，称

    $$H_f(\boldsymbol x_0)=\left(\frac{\partial^2 f}{\partial x_i\partial x_j}(\boldsymbol x_0)\right)_{n\times n}$$

    为 $f$ 在 $\boldsymbol x_0$ 的 **Hessian 矩阵**。当 $f\in C^2$（二阶偏导连续）时混合偏导可换序，$H_f$ 对称，因而有实特征值与正交特征向量组；若对一切 $\boldsymbol h\ne\boldsymbol 0$ 有 $\boldsymbol h^T H_f\boldsymbol h>0$，称 $H_f$ 正定；对一切 $\boldsymbol h\ne\boldsymbol 0$ 有 $\boldsymbol h^T H_f\boldsymbol h<0$，称负定；若二次型既有正值又有负值，称不定。

!!! abstract "定理 4.1（带 Peano 余项的二阶展开）"
    设 $f$ 在 $\boldsymbol x_0$ 的某邻域内 $C^2$，则

    $$f(\boldsymbol x_0+\boldsymbol h)=f(\boldsymbol x_0)+\nabla f(\boldsymbol x_0)\cdot\boldsymbol h+\frac12\boldsymbol h^T H_f(\boldsymbol x_0)\boldsymbol h+o(\|\boldsymbol h\|^2).$$

    二次项系数 $\frac12$、余项 $o(\|\boldsymbol h\|^2)$ 与二阶展开匹配；二元写开时二次项为 $f_{xx}h^2+2f_{xy}hk+f_{yy}k^2$，各二阶偏导在 $\boldsymbol x_0$ 处取值。

??? note "推导"
    **要证**：上式成立，二次项由 Hessian 给出。

    **已知**：$f\in C^2$；一元 Taylor 公式（[Taylor 展开与极值](single-variable-differential-taylor.md) 的定理 1.1 取 $n=1$）；链式法则（定理 3.1）。

    **第一步（降为一元）**：固定充分小的 $\boldsymbol h$，令 $\varphi(t)=f(\boldsymbol x_0+t\boldsymbol h)$，则 $\varphi$ 在 $[0,1]$ 上二阶可导。由一元 Taylor 公式，存在 $\xi\in(0,1)$ 使

    $$\varphi(1)=\varphi(0)+\varphi'(0)+\frac12\varphi''(\xi).$$

    **第二步（算导数）**：链式法则给 $\varphi'(0)=\nabla f(\boldsymbol x_0)\cdot\boldsymbol h$、$\varphi''(\xi)=\boldsymbol h^T H_f(\boldsymbol x_0+\xi\boldsymbol h)\boldsymbol h$。

    **第三步（连续性吸收偏移）**：$H_f$ 在 $\boldsymbol x_0$ 连续，故 $\max_{0\le t\le1}\|H_f(\boldsymbol x_0+t\boldsymbol h)-H_f(\boldsymbol x_0)\|\to0$；又 $0<\xi<1$，于是

    $$\frac12\boldsymbol h^T H_f(\boldsymbol x_0+\xi\boldsymbol h)\boldsymbol h=\frac12\boldsymbol h^T H_f(\boldsymbol x_0)\boldsymbol h+o(\|\boldsymbol h\|^2).$$

    **结论**：一次项是梯度、二次项是 Hessian 的二次型，局部行为由 $\boldsymbol h^T H_f(\boldsymbol x_0)\boldsymbol h$ 的符号决定。$\square$

## 5. 无条件极值与 Lagrange 乘子法

找极值先解 $\nabla f=\boldsymbol 0$，再用 Hessian 判断类型。有等式约束时不能直接令梯度为零：可行方向只剩约束曲面内的切向，比较只能在切空间上做。

!!! abstract "定义 5.1（极值与驻点）"
    设 $f$ 在 $\boldsymbol x_0$ 的某邻域内有定义。若存在 $\delta>0$，使 $0<\|\boldsymbol h\|<\delta$ 时恒有 $f(\boldsymbol x_0+\boldsymbol h)\ge f(\boldsymbol x_0)$（或恒有 $\le$），则称 $\boldsymbol x_0$ 为**局部极小点**（**局部极大点**）。可微时满足 $\nabla f(\boldsymbol x_0)=\boldsymbol 0$ 的点称为**驻点**；内部极值点必为驻点，否则沿 $\pm\nabla f$ 移动即与极值性矛盾（定理 2.1）。

!!! abstract "定理 5.1（二阶充分条件）"
    设 $f\in C^2$ 且 $\nabla f(\boldsymbol x_0)=\boldsymbol 0$。若 $H_f(\boldsymbol x_0)$ 正定，则 $\boldsymbol x_0$ 是严格局部极小点；若负定，则是严格局部极大点；若不定（既有正特征值又有负特征值），则 $\boldsymbol x_0$ 不是极值点。

??? note "证明"
    **要证**：$H$ 正定时 $\boldsymbol x_0$ 是严格局部极小点，负定时是严格局部极大点，不定的不是极值点。

    **已知**：$\nabla f(\boldsymbol x_0)=\boldsymbol 0$；二阶展开（定理 4.1）；记 $H=H_f(\boldsymbol x_0)$，$H$ 正定，即存在 $\lambda_{\min}>0$ 使 $\boldsymbol h^T H\boldsymbol h\ge\lambda_{\min}\|\boldsymbol h\|^2$；$f\in C^2$。

    **第一步（代入展开）**：一阶项为零，故

    $$f(\boldsymbol x_0+\boldsymbol h)-f(\boldsymbol x_0)=\frac12\boldsymbol h^T H\boldsymbol h+o(\|\boldsymbol h\|^2)\ge\left(\frac{\lambda_{\min}}2+o(1)\right)\|\boldsymbol h\|^2.$$

    **第二步（吸收余项）**：$o(1)\to0$，取 $\delta$ 使 $\|\boldsymbol h\|<\delta$ 时 $|o(1)|<\lambda_{\min}/4$，则上式 $\ge\frac{\lambda_{\min}}4\|\boldsymbol h\|^2>0$。

    **第三步（负定与不定）**：负定时对 $-f$ 用已证结论；不定时取 $\boldsymbol u_+,\boldsymbol u_-$ 分别对应正、负特征值，则 $f(\boldsymbol x_0+t\boldsymbol u_+)>f(\boldsymbol x_0)$ 与 $f(\boldsymbol x_0+t\boldsymbol u_-)<f(\boldsymbol x_0)$ 对充分小的 $t$ 成立，故非极值点。

    **结论**：正定即严格极小、负定即严格极大；不定时二次型取两种符号，为鞍点。$\square$

二元时 $H_f=\begin{pmatrix}A&B\\B&C\end{pmatrix}$，其中 $A=f_{xx}$、$B=f_{xy}$、$C=f_{yy}$；正定等价于 $A>0$、$AC-B^2>0$，负定等价于 $A<0$、$AC-B^2>0$，$AC-B^2<0$ 时为鞍点。$AC-B^2=0$ 时二阶信息不足：$x^4+y^4$ 与 $x^4-y^4$ 在原点处 Hessian 都是零矩阵，前者是极小点、后者是鞍点。

!!! abstract "定理 5.2（Lagrange 乘子法）"
    设 $f,g\in C^1$，$\boldsymbol x_0$ 是 $f$ 在约束面 $S=\{\boldsymbol x:g(\boldsymbol x)=0\}$ 上的局部极值点，且 $\nabla g(\boldsymbol x_0)\ne\boldsymbol 0$（约束正则）。则存在 $\lambda\in\mathbb R$ 使

    $$\nabla f(\boldsymbol x_0)=\lambda\nabla g(\boldsymbol x_0).$$

    多个约束 $g_1=\dots=g_m=0$ 时，条件是 $\nabla g_1(\boldsymbol x_0),\dots,\nabla g_m(\boldsymbol x_0)$ 线性无关，结论改为 $\nabla f(\boldsymbol x_0)=\sum_{i=1}^{m}\lambda_i\nabla g_i(\boldsymbol x_0)$。

??? note "推导"
    **要证**：存在 $\lambda$ 使 $\nabla f(\boldsymbol x_0)=\lambda\nabla g(\boldsymbol x_0)$。

    **已知**：$f,g\in C^1$；$\nabla g(\boldsymbol x_0)\ne\boldsymbol 0$；$\boldsymbol x_0$ 是约束极值点；链式法则（定理 3.1）与隐函数定理（定理 3.2）。

    **第一步（切空间上的方向导数为零）**：记切空间 $T=\{\boldsymbol u:\nabla g(\boldsymbol x_0)\cdot\boldsymbol u=0\}$。任取 $\boldsymbol u\in T$，由隐函数定理附近可取 $\boldsymbol\gamma\subset S$ 使 $\boldsymbol\gamma(0)=\boldsymbol x_0$、$\boldsymbol\gamma'(0)=\boldsymbol u$；$t\mapsto f(\boldsymbol\gamma(t))$ 在 $0$ 取极值，由链式法则

    $$0=\frac{\mathrm{d}}{\mathrm{d}t}f(\boldsymbol\gamma(t))\Big|_{t=0}=\nabla f(\boldsymbol x_0)\cdot\boldsymbol u.$$

    **第二步（正交于切空间）**：上式对一切 $\boldsymbol u\in T$ 成立，故 $\nabla f(\boldsymbol x_0)\perp T$；$T$ 的正交补由 $\nabla g(\boldsymbol x_0)$ 张成且是一维的，故两者相差一个因子 $\lambda$。

    **结论**：极值点处 $f$ 的等值面与约束面相切，两法向量平行；实际求解联立 $\nabla f=\lambda\nabla g$ 与 $g=0$，再比较各候选点的函数值。$\square$

## 6. 最小二乘的几何解释

超定方程组 $A\boldsymbol x=\boldsymbol b$（$m>n$）一般无解，因为 $\boldsymbol b$ 通常不在 $A$ 的列空间里。退一步只让残差尽量小；取平方使梯度是线性的，极小化于是归结为一个线性方程组。

!!! abstract "定理 6.1（正规方程与正交投影）"
    设 $A\in\mathbb R^{m\times n}$、$\boldsymbol b\in\mathbb R^m$、$J(\boldsymbol x)=\|\boldsymbol b-A\boldsymbol x\|_2^2$（$\|\cdot\|_2$ 为 Euclidean 范数，$\operatorname{Col}(A)$ 为 $A$ 的列空间），则 $\nabla J(\boldsymbol x)=2A^T(A\boldsymbol x-\boldsymbol b)$，且

    $$\nabla J(\boldsymbol x)=\boldsymbol 0\iff A^TA\boldsymbol x=A^T\boldsymbol b.$$

    $A$ 列满秩时 $\hat{\boldsymbol x}=(A^TA)^{-1}A^T\boldsymbol b$ 是唯一极小点，残差 $\boldsymbol r=\boldsymbol b-A\hat{\boldsymbol x}$ 与列空间 $\operatorname{Col}(A)$ 正交，$A\hat{\boldsymbol x}$ 是 $\boldsymbol b$ 在 $\operatorname{Col}(A)$ 上的正交投影。

??? note "推导"
    **要证**：$\nabla J=2A^T(A\boldsymbol x-\boldsymbol b)$；驻点方程即正规方程；残差与 $\operatorname{Col}(A)$ 正交。

    **已知**：$\|\boldsymbol y\|_2^2=\boldsymbol y^T\boldsymbol y$；梯度与偏导的关系（定义 2.2、定理 1.1）；链式法则（定理 3.1）；$A^TA$ 对称半正定。

    **第一步（展开求梯度）**：$J(\boldsymbol x)=\boldsymbol b^T\boldsymbol b-2\boldsymbol x^TA^T\boldsymbol b+\boldsymbol x^TA^TA\boldsymbol x$，记 $\boldsymbol a_i$ 为 $A$ 的第 $i$ 列，则 $\partial_iJ=2\boldsymbol a_i^T(A\boldsymbol x-\boldsymbol b)$，合成得 $\nabla J=2A^T(A\boldsymbol x-\boldsymbol b)$。

    **第二步（驻点即正规方程）**：$\nabla J=\boldsymbol 0\iff A^T(A\boldsymbol x-\boldsymbol b)=\boldsymbol 0\iff A^TA\boldsymbol x=A^T\boldsymbol b$；$A^TA$ 半正定使 $J$ 凸，故驻点就是全局极小点；列满秩时 $A^TA$ 正定，极小点唯一。

    **第三步（正交解释）**：$A^T\boldsymbol r=\boldsymbol 0$ 等价于 $\boldsymbol r$ 与 $A$ 的每一列正交，即 $\boldsymbol r\perp\operatorname{Col}(A)$；故 $A\hat{\boldsymbol x}$ 是 $\boldsymbol b$ 沿列空间的正交投影，且 $\|\boldsymbol b\|^2=\|A\hat{\boldsymbol x}\|^2+\|\boldsymbol r\|^2$。

    **结论**：最小二乘就是投影：把 $\boldsymbol b$ 投到 $\operatorname{Col}(A)$，残差的模就是最小误差。$\square$

平方不是唯一选择：换成绝对值损失，估计对离群点更稳健，但极小点不再由线性方程给出（一维时是数据的中位数）。另外 $A^TA$ 的条件数是 $A$ 条件数的平方，病态时直接求逆会放大误差，实际计算用 QR 分解或奇异值分解，见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 例题

!!! example "例 7.1（偏导存在但不可微）"
    设 $f(x,y)=\dfrac{xy}{\sqrt{x^2+y^2}}$（$(x,y)\ne(0,0)$）、$f(0,0)=0$。求 $f_x(0,0)$、$f_y(0,0)$，并判断 $f$ 在原点是否连续、是否可微。

??? note "解答"
    沿坐标轴，$f(h,0)=0$、$f(0,k)=0$，故 $f_x(0,0)=\lim_{h\to0}\frac{0-0}{h}=0$，$f_y(0,0)=0$。

    若可微，由定理 1.1 线性主部只能取 $\boldsymbol A=(f_x(0,0),f_y(0,0))=\boldsymbol 0$；按定义 1.2 需 $f(h,k)=o(\sqrt{h^2+k^2})$。取 $h=k=t>0$，则 $f(t,t)=\frac{t}{\sqrt2}$，而

    $$\frac{f(t,t)}{\sqrt2\,t}=\frac12\not\to0,$$

    故不可微。另一方面 $|f(x,y)|\le\frac12\sqrt{x^2+y^2}\to0$（由 $2|xy|\le x^2+y^2$），所以 $f$ 在原点连续。$\square$

!!! example "例 7.2（球面上的线性函数）"
    在球面 $x^2+y^2+z^2=1$ 上求 $f(x,y,z)=x+2y+3z$ 的最大值与最小值。

??? note "解答"
    $\nabla f=(1,2,3)$、$\nabla g=2(x,y,z)$，乘子方程为 $(1,2,3)=2\lambda(x,y,z)$，即 $(x,y,z)=\frac{1}{2\lambda}(1,2,3)$。代回约束

    $$\frac{1+4+9}{4\lambda^2}=1\implies\lambda=\pm\frac{\sqrt{14}}2.$$

    候选点为 $\pm\frac{1}{\sqrt{14}}(1,2,3)$，函数值 $f=\pm\sqrt{14}$；约束面紧致且 $\nabla g\ne0$，故最大值 $\sqrt{14}$、最小值 $-\sqrt{14}$ 分别在 $\pm\frac{1}{\sqrt{14}}(1,2,3)$ 取得（定理 5.2 的条件满足）。$\square$

## 习题

1. 求 $f(x,y)=x^3+y^3-3xy$ 的全部驻点，并用二阶条件判断类型。
2. 用直线 $y=a+bx$ 拟合点 $(1,1)$、$(2,3)$、$(3,4)$，求 $a,b$ 与残差平方和；验证残差与 $\operatorname{Col}(A)$ 正交。

??? note "习题答案"
    **1.** $\nabla f=(3x^2-3y,3y^2-3x)=\boldsymbol 0$ 给 $y=x^2$、$x=y^2$，故 $x^4=x$，实根为 $x=0,1$，驻点为 $(0,0)$、$(1,1)$。$H=\begin{pmatrix}6x&-3\\-3&6y\end{pmatrix}$：在 $(0,0)$ 处 $AC-B^2=-9<0$，是鞍点；在 $(1,1)$ 处 $AC-B^2=27>0$、$A=6>0$，是严格局部极小点，$f(1,1)=-1$。

    **2.** $A=\begin{pmatrix}1&1\\1&2\\1&3\end{pmatrix}$、$\boldsymbol b=(1,3,4)^T$，$A^TA=\begin{pmatrix}3&6\\6&14\end{pmatrix}$、$A^T\boldsymbol b=(8,19)^T$，解得 $b=\frac32$、$a=-\frac13$。拟合值 $(\frac76,\frac83,\frac{25}6)$，残差 $(-\frac16,\frac13,-\frac16)$，平方和 $\frac16$；$\sum r_i=0$、$\sum x_ir_i=0$，故残差与列空间正交。$A^TA$ 的条件数是 $A$ 条件数的平方，病态时宜用 QR 或奇异值分解。

## 相关页面

- [凸函数](../opt/convex-functions.md)：Hessian 半正定与凸性等价，二阶充分条件在那里升级为全局结论。
- [向量场与微分形式](vector-fields-forms.md)：把梯度与方向导数放进场的结构，讨论势函数与区域拓扑条件；同组的几何造型见 [Bernstein 多项式与 Bézier 曲线](bernstein-bezier.md)。
- [微积分](index.md)：本区十一个页面的阅读顺序与分工。
