# Bernstein 多项式与 Bézier 曲线

给定有限个节点上的函数值，插值多项式能精确穿过这些点，却在次数升高时剧烈振荡；如果把目标从「穿点」换成「整体形状受控」，Bernstein 基函数提供了一个自然的语言。本页从 Lagrange 插值与 Runge 现象出发，经 Hermite 插值、三次样条过渡到 Bernstein 基函数与 Bernstein 多项式，证明 Weierstrass 逼近定理，再把 Bernstein 基搬到参数曲线与曲面上：Bézier 曲线、Bézier 曲面、Bernstein–Bézier 三角曲面与 Coons 曲面。

!!! tip "前置与后续"
    前置：[多项式插值：Lagrange 与 Newton](../numerical-analysis/interpolation-lagrange-newton.md)、[Hermite 插值与三次样条](../numerical-analysis/interpolation-hermite-spline.md)给出插值格式与样条构造，[空间解析几何与向量代数](space-analytic-geometry.md)提供向量与参数曲线的记号。后续：一致收敛与函数列的语言见[连续性与收敛性](../analysis/continuity-convergence.md)，最佳逼近与正交多项式见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)，幂级数与 Fourier 展开见[无穷级数与傅里叶展开](series.md)。

## 1. 插值问题与 Runge 现象

测量数据通常只有有限个点，最自然的念头是找一条多项式曲线穿过它们。把每个节点的值都固定下来，这就是插值；先写成显式的基函数形式，才能看出高次插值为何不稳定。

!!! abstract "定义 1.1（Lagrange 插值）"
    设 $x_0<x_1<\cdots<x_n$，给定 $y_0,\dots,y_n$。满足 $p(x_i)=y_i$（$i=0,\dots,n$）的次数不超过 $n$ 的多项式称为**插值多项式**，由 Lagrange 基函数

    $$L_i(x)=\prod_{j\ne i}\frac{x-x_j}{x_i-x_j}$$

    可写成 $p(x)=\sum_{i=0}^{n}y_iL_i(x)$。这里 $L_i(x_j)=\delta_{ij}$；节点互异时插值多项式唯一，因为两个插值多项式之差有 $n+1$ 个互异零点而次数不超过 $n$。

高次插值的问题不在计算量，而在形状与稳定性。取等距节点把 $f(x)=1/(1+25x^2)$ 在 $[-1,1]$ 上插值，次数升高时端点附近的曲线越摆越厉害，最大误差甚至无界，这就是 **Runge 现象**。因此有两条出路：放弃整体高次，改用分段低次（下一节）；或放弃逐点穿过，转而控制整体形状与极值（后四节）。

## 2. Hermite 插值与三次样条

若节点处还知道导数值，可让曲线贴得更紧；但整体高次仍会振荡，于是把区间切开，用分段三次多项式换取二阶光滑。Hermite 插值逐段独立、只保证 $C^1$；三次样条通过联立三对角方程组把各段耦合起来，换来整体 $C^2$。

!!! abstract "定义 2.1（三次 Hermite 基函数）"
    在 $[0,1]$ 上取四个三次多项式

    $$F_0(t)=1-3t^2+2t^3,\quad F_1(t)=3t^2-2t^3,\quad G_0(t)=t-2t^2+t^3,\quad G_1(t)=-t^2+t^3.$$

    它们满足 $F_0(0)=F_1(1)=1$、$G_0'(0)=G_1'(1)=1$，其余值或导数为 $0$，且 $F_0+F_1\equiv1$。于是给定 $y_0,y_1,m_0,m_1$ 后

    $$p(t)=y_0F_0(t)+y_1F_1(t)+m_0G_0(t)+m_1G_1(t)$$

    是满足 $p(0)=y_0$、$p(1)=y_1$、$p'(0)=m_0$、$p'(1)=m_1$ 的三次多项式。

!!! abstract "定义 2.2（三次插值样条）"
    设节点 $x_0<\cdots<x_n$，$h_i=x_i-x_{i-1}$。称 $S$ 为三次插值样条，若 (i) 在每个 $[x_{i-1},x_i]$ 上 $S$ 是三次多项式；(ii) $S\in C^2[x_0,x_n]$；(iii) $S(x_i)=y_i$（$i=0,\dots,n$）。

记 $m_i=S'(x_i)$。在 $[x_{i-1},x_i]$ 上取 $t=(x-x_{i-1})/h_i$，并置

$$S(x)=y_{i-1}F_0(t)+y_iF_1(t)+h_i m_{i-1}G_0(t)+h_i m_iG_1(t),$$

则 $S$ 自动满足插值条件与 $C^1$；要求 $S\in C^2$ 则给出连续性方程组

$$\lambda_i m_{i-1}+2m_i+\mu_i m_{i+1}=c_i,\qquad i=1,\dots,n-1,$$

其中

$$\lambda_i=\frac{h_{i+1}}{h_i+h_{i+1}},\quad \mu_i=\frac{h_i}{h_i+h_{i+1}},\quad c_i=3\left(\lambda_i\frac{y_i-y_{i-1}}{h_i}+\mu_i\frac{y_{i+1}-y_i}{h_{i+1}}\right).$$

再在两端补充两个端点条件（给定端点一阶导数，或给定端点二阶导数），便得到 $n+1$ 阶三对角方程组。它的系数矩阵严格对角占优、因而可逆，所以三次插值样条存在且唯一；求 $m_i$ 用追赶法，只需 $O(n)$ 次运算。

## 3. Bernstein 基函数与 Bernstein 多项式

插值盯住每个节点，逼近则允许误差，只要求整体一致地小。Bernstein 基函数是一组非负且和为 $1$ 的多项式，把它们作用在函数值上得到加权平均——这正是「保形」的来源；同一组基函数也是下节 Bézier 曲线的权重。

!!! abstract "定义 3.1（Bernstein 基函数）"
    对非负整数 $n$ 与 $i=0,\dots,n$，称

    $$B_i^n(x)=\binom{n}{i}x^i(1-x)^{n-i}$$

    为 $n$ 次 **Bernstein 基函数**（$0\le x\le1$）。

!!! abstract "定理 3.1（Bernstein 基的基本性质）"
    对 $x\in[0,1]$ 有：
    (i) $B_i^n(x)\ge0$，$\sum_{i=0}^{n}B_i^n(x)=1$；
    (ii) $\dfrac{\mathrm{d}}{\mathrm{d}x}B_i^n(x)=n\bigl(B_{i-1}^{n-1}(x)-B_i^{n-1}(x)\bigr)$，约定 $B_{-1}^{n-1}=B_n^{n-1}=0$；
    (iii) $\sum_{i=0}^{n}\dfrac{i}{n}B_i^n(x)=x$，$\sum_{i=0}^{n}\dfrac{i^2}{n^2}B_i^n(x)=\left(1-\dfrac1n\right)x^2+\dfrac{x}{n}$。

上述五条恒等式都由二项式定理与逐项求导直接得到；下面的方差估计与 Weierstrass 逼近定理反复使用它们。

!!! abstract "定义 3.2（Bernstein 多项式）"
    设 $f$ 定义在 $[0,1]$ 上。称

    $$B_n(f;x)=\sum_{i=0}^{n}f\left(\frac{i}{n}\right)B_i^n(x)$$

    为 $f$ 的 $n$ 次 **Bernstein 多项式**。

$B_n(f;x)$ 是 $f$ 在等距节点 $i/n$ 上取值的二项加权平均；由定理 3.1(i)，它总落在 $f$ 的最小值与最大值之间。特别地，$B_n(1;x)=1$、$B_n(x;x)=x$、$B_n(x^2;x)=(1-\frac1n)x^2+\frac{x}{n}$。它保持端点值、正性、单调性与凸性，这些保形性质在几何设计中的价值远大于它的逼近速度。

!!! abstract "引理 3.1（Bernstein 方差估计）"
    对 $x\in[0,1]$，

    $$\sum_{k=0}^{n}(k-nx)^2B_k^n(x)=nx(1-x)\le\frac n4.$$

??? note "证明"
    **要证**：所给等式与不等式成立。
    **已知**：定理 3.1(i),(iii) 的 $\sum B_k^n=1$、$\sum\frac{k}{n}B_k^n=x$、$\sum\frac{k^2}{n^2}B_k^n=(1-\frac1n)x^2+\frac{x}{n}$。
    **第一步（展开平方）**：

    $$\sum_{k=0}^{n}(k-nx)^2B_k^n(x)=n^2\left(\sum_{k=0}^{n}\frac{k^2}{n^2}B_k^n-2x\sum_{k=0}^{n}\frac{k}{n}B_k^n+x^2\sum_{k=0}^{n}B_k^n\right).$$

    **第二步（代入矩）**：括号内等于 $(1-\frac1n)x^2+\frac{x}{n}-2x^2+x^2=\frac{x(1-x)}{n}$，故左端等于 $nx(1-x)$。
    **第三步（配方）**：$x(1-x)=\frac14-(x-\frac12)^2\le\frac14$，从而 $nx(1-x)\le\frac n4$。
    **结论**：引理成立。$\square$

!!! abstract "定理 3.2（Weierstrass 逼近定理）"
    设 $f\in C[a,b]$。则对任意 $\varepsilon>0$ 存在多项式 $P$，使 $|f(x)-P(x)|<\varepsilon$ 对一切 $x\in[a,b]$ 成立。特别地，当 $[a,b]=[0,1]$ 时，Bernstein 多项式 $B_n(f;x)$ 给出显式的一致逼近。

??? note "证明"
    **要证**：$f\in C[0,1]$ 时 $\|B_n(f)-f\|_\infty\to0$；一般区间 $[a,b]$ 由仿射变换化到 $[0,1]$。
    **已知**：$f$ 在 $[0,1]$ 上一致连续，故对 $\varepsilon>0$ 有 $\delta>0$，当 $|x'-x''|<\delta$ 时 $|f(x')-f(x'')|<\varepsilon/2$；$f$ 有界，$|f|\le M$；定理 3.1(i) 与引理 3.1。
    **第一步（拆和式）**：由单位分解，$B_n(f;x)-f(x)=\sum_{k=0}^{n}(f(k/n)-f(x))B_k^n(x)$。按 $|k/n-x|<\delta$ 与否把指标分为 $E_2$ 与 $E_1$，记 $S_i=\sum_{k\in E_i}|f(k/n)-f(x)|B_k^n(x)$，则

    $$|B_n(f;x)-f(x)|\le S_1+S_2.$$

    **第二步（近处小）**：$k\in E_2$ 时由一致连续性，$S_2<\frac\varepsilon2\sum_{k\in E_2}B_k^n(x)\le\frac\varepsilon2$。
    **第三步（远处小）**：$k\in E_1$ 时 $|f(k/n)-f(x)|\le2M$ 且 $\delta^2\le(k/n-x)^2$，故

    $$S_1\le\frac{2M}{\delta^2}\sum_{k\in E_1}\Bigl(\frac{k}{n}-x\Bigr)^2B_k^n(x)\le\frac{2M}{\delta^2n^2}\sum_{k=0}^{n}(k-nx)^2B_k^n(x)\le\frac{M}{2n\delta^2}.$$

    **第四步（取足够大的 $n$）**：当 $n>M/(\varepsilon\delta^2)$ 时 $S_1<\varepsilon/2$，于是 $|B_n(f;x)-f(x)|<\varepsilon$ 对一切 $x\in[0,1]$ 成立。
    **结论**：$[0,1]$ 上的一致逼近成立；对 $[a,b]$，令 $g(t)=f(a+t(b-a))$，把 $[0,1]$ 上对 $g$ 的逼近多项式 $P(t)$ 代回 $t=(x-a)/(b-a)$，即得 $[a,b]$ 上的多项式逼近。$\square$

对 $f(x)=x^2$，由二阶矩公式 $B_n(x^2;x)-x^2=x(1-x)/n\le1/(4n)$，说明 Bernstein 逼近的阶至多 $O(1/n)$，数值上并不快；但它的保形性与几何意义使它成为曲线曲面设计的标准工具。

## 4. Bézier 曲线

把 Bernstein 基函数中的函数值换成空间向量，就得到自由型曲线的标准工具。设计者不逐点指定曲线，而是摆放控制点；控制多边形的形状直观地勾勒出曲线，凸包性质则保证曲线不会跑出控制点的范围。

!!! abstract "定义 4.1（Bézier 曲线）"
    给定控制点 $\boldsymbol a_0,\dots,\boldsymbol a_n\in\mathbb R^3$（或 $\mathbb R^2$），称

    $$\boldsymbol p(t)=\sum_{i=0}^{n}B_i^n(t)\boldsymbol a_i,\qquad 0\le t\le1$$

    为 $n$ 次 **Bézier 曲线**；依次连接 $\boldsymbol a_{i-1}$ 与 $\boldsymbol a_i$ 得到的折线称为**控制多边形**。

!!! abstract "定理 4.1（端点插值与端点切向量）"
    对 $n$ 次 Bézier 曲线 $\boldsymbol p$，

    $$\boldsymbol p(0)=\boldsymbol a_0,\quad \boldsymbol p(1)=\boldsymbol a_n,\quad \boldsymbol p'(0)=n(\boldsymbol a_1-\boldsymbol a_0),\quad \boldsymbol p'(1)=n(\boldsymbol a_n-\boldsymbol a_{n-1}).$$

??? note "证明"
    **要证**：上述端点值与端点导数公式成立。
    **已知**：定义 4.1 与定理 3.1(ii) 的求导公式 $\frac{\mathrm d}{\mathrm dt}B_i^n=n(B_{i-1}^{n-1}-B_i^{n-1})$。
    **第一步（端点值）**：$B_0^n(0)=1$ 而其它的 $B_i^n(0)=0$；$B_n^n(1)=1$ 而其它的 $B_i^n(1)=0$，故 $\boldsymbol p(0)=\boldsymbol a_0$、$\boldsymbol p(1)=\boldsymbol a_n$。
    **第二步（求导）**：由求导公式并重新编号，得

    $$\boldsymbol p'(t)=n\sum_{i=0}^{n-1}(\boldsymbol a_{i+1}-\boldsymbol a_i)B_i^{n-1}(t).$$

    **第三步（代入端点）**：$t=0$ 时只剩 $i=0$ 项，$t=1$ 时只剩 $i=n-1$ 项，于是得到两式。
    **结论**：端点值与端点切向量公式成立，切向量平行于首末控制边。$\square$

!!! abstract "定理 4.2（凸包性质）"
    Bézier 曲线 $\boldsymbol p([0,1])$ 含于控制点 $\boldsymbol a_0,\dots,\boldsymbol a_n$ 的凸包内。

??? note "证明"
    **要证**：对每个 $t\in[0,1]$，$\boldsymbol p(t)$ 是控制点的凸组合。
    **已知**：$B_i^n(t)\ge0$ 且 $\sum_{i=0}^{n}B_i^n(t)=1$（定理 3.1(i)）。
    **第一步**：由定义 4.1，$\boldsymbol p(t)=\sum_{i=0}^{n}B_i^n(t)\boldsymbol a_i$。
    **第二步**：定理 3.1(i) 说明 $B_i^n(t)\ge0$ 且总和为 $1$，故上式是控制点的凸组合；按凸包的定义，$\boldsymbol p(t)$ 属于凸包。
    **结论**：对一切 $t\in[0,1]$ 成立，整条曲线含于控制点的凸包。$\square$

!!! abstract "定义 4.2（de Casteljau 算法与细分）"
    令 $\boldsymbol a_i^{(0)}=\boldsymbol a_i$，对 $r=1,\dots,n$ 递推

    $$\boldsymbol a_i^{(r)}=(1-t)\boldsymbol a_i^{(r-1)}+t\boldsymbol a_{i+1}^{(r-1)},\qquad i=0,\dots,n-r.$$

    则 $\boldsymbol a_0^{(n)}=\boldsymbol p(t)$（正确性见习题 1）；这一只用凸组合的计算称为 **de Casteljau 算法**。在 $t\in(0,1)$ 处执行时，$\boldsymbol a_0^{(0)},\dots,\boldsymbol a_0^{(n)}$ 与 $\boldsymbol a_0^{(n)},\boldsymbol a_1^{(n-1)},\dots,\boldsymbol a_n^{(0)}$ 分别给出曲线在 $[0,t]$ 与 $[t,1]$ 上的控制点，这就是**细分**。

!!! abstract "定理 4.3（升阶公式）"
    设 $\boldsymbol p(t)=\sum_{i=0}^{n}B_i^n(t)\boldsymbol a_i$。则它也可写成 $n+1$ 次 Bézier 曲线 $\boldsymbol p(t)=\sum_{i=0}^{n+1}B_i^{n+1}(t)\tilde{\boldsymbol a}_i$，其中

    $$\tilde{\boldsymbol a}_i=\frac{i}{n+1}\boldsymbol a_{i-1}+\Bigl(1-\frac{i}{n+1}\Bigr)\boldsymbol a_i,\qquad \boldsymbol a_{-1}=\boldsymbol a_{n+1}=\boldsymbol 0.$$

    把次数提高一次而不改变曲线，称为**升阶**；反复升阶可把不同次数的 Bézier 段拼接起来。

## 5. Bézier 曲面与 Bernstein–Bézier 三角曲面

曲线用 Bernstein 基作权重；把两个方向的 Bernstein 基相乘就得到矩形参数域上的曲面，而三角形参数域对应另一种自然基函数。这两种曲面是自由曲面造型的基本块。

!!! abstract "定义 5.1（张量积 Bézier 曲面）"
    给定 $m+1$ 行、$n+1$ 列控制点 $\boldsymbol a_{ij}$，称

    $$\boldsymbol S(u,v)=\sum_{i=0}^{m}\sum_{j=0}^{n}B_i^m(u)B_j^n(v)\boldsymbol a_{ij},\qquad 0\le u,v\le1$$

    为 **Bézier 曲面**，$\boldsymbol a_{ij}$ 的网格称为控制网。

固定 $v$ 时 $\boldsymbol S(u,v)$ 是 $u$ 的 Bézier 曲线，固定 $u$ 时是 $v$ 的 Bézier 曲线；四条边界由控制网的边界点决定，且 $\boldsymbol S(0,0)=\boldsymbol a_{00}$、$\boldsymbol S(1,0)=\boldsymbol a_{m0}$、$\boldsymbol S(0,1)=\boldsymbol a_{0n}$、$\boldsymbol S(1,1)=\boldsymbol a_{mn}$。由定理 4.2，曲面也含于控制点的凸包内。

!!! abstract "定义 5.2（Bernstein–Bézier 三角曲面）"
    设 $D=\{(x,y):x\ge0,\ y\ge0,\ x+y\le1\}$，$u=1-x-y$，$n$ 为非负整数。对 $i+j+k=n$ 的基函数

    $$B_{ijk}^n(x,y)=\frac{n!}{i!j!k!}x^iy^ju^k$$

    与实数 $a_{ijk}$，称

    $$f(x,y)=\sum_{i+j+k=n}a_{ijk}B_{ijk}^n(x,y)$$

    为 $D$ 上的 **Bernstein–Bézier 三角曲面**；点 $(i/n,j/n,a_{ijk})$ 称为控制点，相邻控制点围成的分片线性三角网称为 **B 网**。

由三项式定理，$B_{ijk}^n\ge0$ 且 $\sum_{i+j+k=n}B_{ijk}^n=(x+y+u)^n=1$，因此同样有凸包性质与角点插值：$f(0,0)=a_{00n}$、$f(1,0)=a_{n00}$、$f(0,1)=a_{0n0}$。引入移位算子 $E_1a_{ijk}=a_{i+1,j,k}$、$E_2a_{ijk}=a_{i,j+1,k}$、$E_3a_{ijk}=a_{i,j,k+1}$，曲面可简写为 $f=(xE_1+yE_2+uE_3)^{n}a_{000}$；若 B 网是凸网，即 $(E_2-E_1)(E_3-E_1)a_{ijk}\ge0$ 及其轮换（$i+j+k=n-2$）成立，则两两相加还得到 $(E_1-E_2)^2a_{ijk}\ge0$ 等，进而推出曲面的三个二阶偏导非负。

## 6. Coons 曲面：拟圆周、拟球面与双三次曲面

Hermite 插值按两端的函数值与切向量构造一段曲线。Coons 把同样的混合思想用到曲面上：在参数域的两个方向上各用一次 Hermite 基函数，就能由角点数据和边界切向数据生成一张自由型曲面。

!!! abstract "定义 6.1（拟圆周）"
    取 $\sigma=4(\sqrt2-1)$，称平面参数曲线

    $$x(t)=F_0(t)-\sigma G_1(t),\qquad y(t)=F_1(t)+\sigma G_0(t),\qquad 0\le t\le1$$

    为**拟圆周**。它从 $(1,0)$ 到 $(0,1)$，两端切向量沿坐标轴方向且长度为 $\sigma$，并满足 $x(\frac12)=y(\frac12)=\frac{\sqrt2}{2}$；在 $t=0,\frac12,1$ 三点处与单位圆弧相切。半径 $R$ 的拟圆周把两个坐标同时乘以 $R$。

!!! abstract "定义 6.2（拟球面）"
    令 $\varphi(t)=F_0(t)-\sigma G_1(t)$、$\psi(t)=F_1(t)+\sigma G_0(t)$，$\sigma=4(\sqrt2-1)$。称

    $$x=\varphi(u)\varphi(v),\qquad y=\varphi(u)\psi(v),\qquad z=\psi(u),\qquad 0\le u,v\le1$$

    为**拟球面**。它过 $A=(1,0,0)$、$B=(0,1,0)$、$C=(0,0,1)$，三条边界分别是坐标平面内的拟圆周。与单位球面的半径平方差 $E=x^2+y^2+z^2-1$ 满足 $0\le E\le0.00109\cdots$。

!!! abstract "定义 6.3（Coons 双三次曲面）"
    给定四个角点向量 $\boldsymbol a_{ij}$、角点处的一阶偏导向量 $\boldsymbol a_{ij,u}$、$\boldsymbol a_{ij,v}$ 以及四个扭向量 $\boldsymbol a_{ij,uv}$（$i,j\in\{0,1\}$），称

    $$\boldsymbol c(u,v)=\bigl(F_0(u),F_1(u),G_0(u),G_1(u)\bigr)M\bigl(F_0(v),F_1(v),G_0(v),G_1(v)\bigr)^{\mathsf T}$$

    为 **Coons 双三次曲面**，其中

    $$M=\begin{pmatrix}\boldsymbol a_{00}&\boldsymbol a_{01}&\boldsymbol a_{00,v}&\boldsymbol a_{01,v}\\\boldsymbol a_{10}&\boldsymbol a_{11}&\boldsymbol a_{10,v}&\boldsymbol a_{11,v}\\\boldsymbol a_{00,u}&\boldsymbol a_{01,u}&\boldsymbol a_{00,uv}&\boldsymbol a_{01,uv}\\\boldsymbol a_{10,u}&\boldsymbol a_{11,u}&\boldsymbol a_{10,uv}&\boldsymbol a_{11,uv}\end{pmatrix}.$$

这个 $4\times4$ 矩阵的 16 个向量分别为四个角点、角点处沿两个方向的切向量以及角点处的扭向量；$F_0,F_1$ 混合函数值，$G_0,G_1$ 混合切向量，因此在 $(u,v)$ 的四个角点处，曲面同时插值给定位置、一阶偏导与混合偏导。拟圆周所用的 Hermite 基函数，正是这一构造在两个方向上的原型。

## 例题

!!! example "例 7.1（de Casteljau 与升阶）"
    给定二次 Bézier 曲线的控制点 $\boldsymbol a_0=(0,0)$、$\boldsymbol a_1=(1,1)$、$\boldsymbol a_2=(2,0)$。(1) 用 de Casteljau 算法求 $\boldsymbol p(\frac12)$；(2) 写出等价的升阶三次 Bézier 控制点。

??? note "解答"
    解：(1) $\boldsymbol a_0^{(1)}=\frac12(\boldsymbol a_0+\boldsymbol a_1)=(\frac12,\frac12)$，$\boldsymbol a_1^{(1)}=\frac12(\boldsymbol a_1+\boldsymbol a_2)=(\frac32,\frac12)$，$\boldsymbol a_0^{(2)}=\frac12(\boldsymbol a_0^{(1)}+\boldsymbol a_1^{(1)})=(1,\frac12)$，故 $\boldsymbol p(\frac12)=(1,\frac12)$。
    (2) 由定理 4.3，$\tilde{\boldsymbol a}_0=(0,0)$、$\tilde{\boldsymbol a}_1=\frac13\boldsymbol a_0+\frac23\boldsymbol a_1=(\frac23,\frac23)$、$\tilde{\boldsymbol a}_2=\frac23\boldsymbol a_1+\frac13\boldsymbol a_2=(\frac43,\frac23)$、$\tilde{\boldsymbol a}_3=(2,0)$。代入 $t=\frac12$，$x=\frac38\cdot\frac23+\frac38\cdot\frac43+\frac18\cdot2=1$，$y=\frac38\cdot\frac23+\frac38\cdot\frac23=\frac12$，与原曲线一致。

!!! example "例 7.2（四分之一圆的 Bézier 逼近）"
    用三次 Bézier 曲线 $\boldsymbol p(t)=\sum_{i=0}^{3}B_i^3(t)\boldsymbol a_i$ 逼近第一象限的单位圆弧，其中 $\boldsymbol a_0=(1,0)$、$\boldsymbol a_1=(1,\lambda)$、$\boldsymbol a_2=(\lambda,1)$、$\boldsymbol a_3=(0,1)$。取 $\lambda$ 使 $\boldsymbol p(\frac12)=(\frac{\sqrt2}{2},\frac{\sqrt2}{2})$，求 $\lambda$ 及 $\varepsilon(t)=x(t)^2+y(t)^2-1$ 在 $[0,1]$ 上的最大值。

??? note "解答"
    解：$x(\frac12)=\frac18+\frac38+\frac{3\lambda}{8}=\frac{4+3\lambda}{8}$，对称地 $y(\frac12)=\frac{4+3\lambda}{8}$。令它等于 $\frac{\sqrt2}{2}$，得 $\lambda=\frac{4(\sqrt2-1)}{3}$。
    直接计算可知 $\varepsilon$ 在 $t=0,\frac12,1$ 处函数值与导数同时为零，而 $\varepsilon$ 是六次多项式，故 $\varepsilon(t)=At^2(t-\frac12)^2(t-1)^2$。比较 $t^6$ 的系数得 $A=2(3\lambda-2)^2$；代入 $\lambda$ 得 $A=8(3-2\sqrt2)^2\approx0.2355$。
    令 $u=\frac12-t$，则 $t^2(t-\frac12)^2(t-1)^2=u^2(\frac14-u^2)^2$，在 $u^2=\frac1{12}$ 处取最大值 $\frac1{432}$。因此

    $$\max_{[0,1]}\varepsilon(t)=\frac{A}{432}\approx0.000545.$$

    $\varepsilon\ge0$ 说明曲线在圆外，这个数就是最大半径平方偏差；按本题参数得到的逼近已相当接近圆弧。

## 习题

1. 证明 de Casteljau 递推给出的 $\boldsymbol a_0^{(n)}$ 等于 $\boldsymbol p(t)$。
2. 求 $f(x)=x^3$ 的 $n$ 次 Bernstein 多项式，并说明 $B_n(x^3;x)\to x^3$ 的误差阶。
3. 设 $f$ 在 $[0,1]$ 上连续且凸。证明 $B_n(f;x)$ 也在 $[0,1]$ 上凸。

??? note "习题答案"
    **1.** 令 $\boldsymbol b_i^{(r)}=\sum_{j=0}^{r}B_j^r(t)\boldsymbol a_{i+j}$。$r=0$ 时显然；若对 $r-1$ 成立，则由递推与恒等式 $B_j^r=(1-t)B_j^{r-1}+tB_{j-1}^{r-1}$（约定 $B_{-1}^{r-1}=B_r^{r-1}=0$）得 $\boldsymbol b_i^{(r)}=(1-t)\boldsymbol b_i^{(r-1)}+t\boldsymbol b_{i+1}^{(r-1)}$，归纳完成。取 $r=n,i=0$ 即得 $\boldsymbol a_0^{(n)}=\boldsymbol p(t)$。

    **2.** 用 $i^3=i(i-1)(i-2)+3i(i-1)+i$ 与等式 $\sum i(i-1)(i-2)B_i^n=n(n-1)(n-2)x^3$、$\sum i(i-1)B_i^n=n(n-1)x^2$、$\sum iB_i^n=nx$，得
    $B_n(x^3;x)=x^3+\frac{3x^2(1-x)}{n}+\frac{x(1-x)(1-2x)}{n^2}.$
    故 $|B_n(x^3;x)-x^3|=O(1/n)$，Bernstein 多项式在 $[0,1]$ 上一致收敛于 $x^3$。

    **3.** 由定理 3.1(ii) 两次求导得 $B_n(f;x)''=n(n-1)\sum_{i=0}^{n-2}\Delta_i^2fB_i^{n-2}(x)$，其中 $\Delta_i^2f=f(\frac{i+2}{n})-2f(\frac{i+1}{n})+f(\frac{i}{n})$。$f$ 凸时 $\Delta_i^2f\ge0$，又 $B_i^{n-2}(x)\ge0$，故 $B_n(f;x)''\ge0$，即 $B_n(f)$ 在 $[0,1]$ 上凸。

## 相关页面

- 插值：[多项式插值：Lagrange 与 Newton](../numerical-analysis/interpolation-lagrange-newton.md)、[Hermite 插值与三次样条](../numerical-analysis/interpolation-hermite-spline.md)、[插值余项、Runge 现象与插值矩阵](../numerical-analysis/interpolation-error-runge.md)
- 逼近：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)
- 收敛性：[连续性与收敛性](../analysis/continuity-convergence.md)
- 几何：[空间解析几何与向量代数](space-analytic-geometry.md)
- 级数与逼近后续：[幂级数与 Taylor 级数](../analysis/power-series-functions.md)、[函数列与函数项级数](../analysis/function-series.md)：Bernstein 多项式是 Weierstrass 逼近定理的构造性证明，可与这两页对读。
- 目录：[微积分](index.md)：本区目录与全部页面的阅读顺序。
