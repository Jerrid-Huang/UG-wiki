# Bernstein 多项式与 Bézier 曲线

给定有限个数据点，插值多项式要求逐点穿过，却在次数升高时剧烈振荡；若把目标改为整体形状受控，Bernstein 基函数提供了一种自然的逼近语言。本页从插值与 Runge 现象出发，建立 Bernstein 基与 Weierstrass 逼近，再把同一组基用于 Bézier 曲线、曲面与 Coons 曲面。

!!! tip "前置与后续"
    前置：[多项式插值：Lagrange 与 Newton](../numerical-analysis/interpolation-lagrange-newton.md)、[Hermite 插值与三次样条](../numerical-analysis/interpolation-hermite-spline.md)给出插值格式与样条构造。后续：一致收敛的语言见[连续性与收敛性](../analysis/continuity-convergence.md)，最佳逼近见[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)。

## 1. 插值问题与 Runge 现象

给定有限个数据点，逐点穿过它们的多项式称为插值多项式；节点互异时，$n+1$ 个节点唯一确定一个次数不超过 $n$ 的插值多项式（Lagrange 形式见[多项式插值：Lagrange 与 Newton](../numerical-analysis/interpolation-lagrange-newton.md)）。高次等距插值并不稳定：对 $f(x)=1/(1+25x^2)$ 在 $[-1,1]$ 上取等距节点，次数升高时端点附近的振荡加剧，最大误差无界，这就是 **Runge 现象**。

于是有两条出路：放弃整体高次，改用分段低次多项式；或放弃逐点穿过，转而控制整体形状——**插值**要求逐点穿过，**逼近**只要求整体形状受控。Bernstein 基走的是第二条路。

## 2. Hermite 插值与三次样条

若节点处还知道导数值，Hermite 插值能让曲线贴得更紧；整体高次仍会振荡，所以常把区间分段，用分段三次多项式换取二阶光滑。这两种工具在[Hermite 插值与三次样条](../numerical-analysis/interpolation-hermite-spline.md)中构造，本页只保留 Hermite 基函数。

!!! abstract "定义 2.1（三次 Hermite 基函数）"
    在 $[0,1]$ 上取四个三次多项式
    
    $$F_0(t)=1-3t^2+2t^3,\quad F_1(t)=3t^2-2t^3,\quad G_0(t)=t-2t^2+t^3,\quad G_1(t)=-t^2+t^3.$$
    
    它们满足 $F_0(0)=F_1(1)=1$、$G_0'(0)=G_1'(1)=1$，其余值或导数为 $0$。于是给定 $y_0,y_1,m_0,m_1$ 后，
    
    $$p(t)=y_0F_0(t)+y_1F_1(t)+m_0G_0(t)+m_1G_1(t)$$
    
    是满足 $p(0)=y_0$、$p(1)=y_1$、$p'(0)=m_0$、$p'(1)=m_1$ 的三次多项式。

分段三次插值样条在每段上是三次多项式，在节点处取给定值，并整体保持到二阶导数连续（即 $C^2$）；$C^2$ 条件化为一组关于节点斜率的严格对角占优三对角方程，配合两个端点条件即可求解。

## 3. Bernstein 基函数与 Bernstein 多项式

插值盯住每个节点，逼近则允许误差、只要求整体一致地小。Bernstein 基函数是一组非负且和为 $1$ 的多项式，作用在函数值上得到加权平均；这一凸组合结构正是保形性的根据。

!!! abstract "定义 3.1（Bernstein 基函数）"
    对非负整数 $n$ 与 $i=0,\dots,n$，称
    
    $$B_i^n(x)=\binom{n}{i}x^i(1-x)^{n-i},\qquad 0\le x\le1$$
    
    为 $n$ 次 **Bernstein 基函数**。

!!! abstract "定理 3.1（Bernstein 基的基本性质）"
    对 $x\in[0,1]$ 有：
    (i) $B_i^n(x)\ge0$，$\sum_{i=0}^{n}B_i^n(x)=1$；
    (ii) $B_i^n(x)=(1-x)B_i^{n-1}(x)+xB_{i-1}^{n-1}(x)$，约定 $B_{-1}^{n-1}=B_n^{n-1}=0$；
    (iii) $\dfrac{\mathrm{d}}{\mathrm{d}x}B_i^n(x)=n\bigl(B_{i-1}^{n-1}(x)-B_i^{n-1}(x)\bigr)$；
    (iv) $\sum_{i=0}^{n}\dfrac{i}{n}B_i^n(x)=x$，$\sum_{i=0}^{n}\dfrac{i^2}{n^2}B_i^n(x)=\left(1-\dfrac1n\right)x^2+\dfrac{x}{n}$；
    (v) $\sum_{i=0}^{n}(i-nx)^2B_i^n(x)=nx(1-x)\le\dfrac n4$。

??? note "证明"
    **要证**：上述五条性质成立。
    **已知**：二项式定理、逐项求导与定义 3.1。
    **第一步（单位分解与递推）**：由二项式定理，$B_i^n(x)\ge0$ 且 $\sum_{i=0}^{n}B_i^n(x)=(x+(1-x))^n=1$；由 Pascal 恒等式 $\binom ni=\binom{n-1}{i}+\binom{n-1}{i-1}$ 提出相应因子，得 (ii)。
    **第二步（求导）**：对定义 3.1 求导，得 (iii)。
    **第三步（矩与方差）**：由 $iB_i^n(x)=nxB_{i-1}^{n-1}(x)$ 得 (iv) 的第一式；由 $i(i-1)B_i^n(x)=n(n-1)x^2B_{i-2}^{n-2}(x)$ 与 $i^2=i(i-1)+i$ 得第二式；展开 $(i-nx)^2$ 并代入前两式得 (v)。
    **结论**：五条性质均成立。 $\square$

!!! abstract "定义 3.2（Bernstein 多项式）"
    设 $f$ 定义在 $[0,1]$ 上。称
    
    $$B_n(f;x)=\sum_{i=0}^{n}f\left(\frac{i}{n}\right)B_i^n(x)$$
    
    为 $f$ 的 $n$ 次 **Bernstein 多项式**。

由定理 3.1(i)，$B_n(f;x)$ 是 $f$ 在等距节点 $i/n$ 处函数值的凸组合，故落在 $f$ 的最小值与最大值之间。

!!! abstract "定理 3.2（Weierstrass 逼近定理）"
    设 $f$ 在 $[a,b]$ 上连续。则对任意 $\varepsilon>0$ 存在多项式 $P$，使 $|f(x)-P(x)|<\varepsilon$ 对一切 $x\in[a,b]$ 成立；当 $[a,b]=[0,1]$ 时，$B_n(f;x)$ 给出显式的一致逼近，即 $\max_{x\in[0,1]}|B_n(f;x)-f(x)|\to0$。

??? note "证明"
    **要证**：$f$ 在 $[0,1]$ 上连续时 $\max_{x\in[0,1]}|B_n(f;x)-f(x)|\to0$。
    **已知**：$f$ 在 $[0,1]$ 上一致连续且有界，$|f|\le M$；定理 3.1 的 (i) 与 (v)。
    **第一步（拆和式）**：由单位分解，$B_n(f;x)-f(x)=\sum_{i=0}^{n}(f(i/n)-f(x))B_i^n(x)$。取 $\delta>0$ 使 $|i/n-x|<\delta$ 时 $|f(i/n)-f(x)|<\varepsilon/2$，按 $|i/n-x|<\delta$ 是否成立把指标分为 $E_2$ 与 $E_1$，并记 $S_j=\sum_{i\in E_j}|f(i/n)-f(x)|B_i^n(x)$（$j=1,2$）。
    **第二步（近处小）**：由一致连续性与定理 3.1(i)，$S_2<\frac{\varepsilon}{2}\sum_{i\in E_2}B_i^n(x)\le\frac{\varepsilon}{2}$。
    **第三步（远处小）**：$i\in E_1$ 时 $|f(i/n)-f(x)|\le2M$ 且 $\delta^2\le(i/n-x)^2$，故
    
    $$S_1\le\frac{2M}{\delta^2}\sum_{i\in E_1}\Bigl(\frac{i}{n}-x\Bigr)^2B_i^n(x)\le\frac{2M}{\delta^2n^2}\sum_{i=0}^{n}(i-nx)^2B_i^n(x)\le\frac{M}{2n\delta^2}.$$
    
    **第四步（取足够大的 $n$）**：当 $n>M/(\varepsilon\delta^2)$ 时 $S_1<\varepsilon/2$，于是 $|B_n(f;x)-f(x)|<\varepsilon$ 对一切 $x\in[0,1]$ 成立；一般区间 $[a,b]$ 由仿射变换化到 $[0,1]$。
    **结论**：$[0,1]$ 上一致逼近成立。 $\square$

对 $f(x)=x^2$，由定理 3.1(iv) 得 $B_n(x^2;x)-x^2=x(1-x)/n\le1/(4n)$；误差阶为 $O(1/n)$（$O(\cdot)$ 表示同阶量级）。这个构造显式但数值上并不快，价值在于保形性与几何意义。

## 4. Bézier 曲线

把 Bernstein 基函数中的函数值换成空间向量，就得到自由型曲线的标准工具。设计者摆放控制点，控制多边形直观勾勒曲线形状，凸包性质保证曲线不越出控制点范围。

!!! abstract "定义 4.1（Bézier 曲线）"
    给定控制点 $\boldsymbol a_0,\dots,\boldsymbol a_n\in\mathbb R^3$（或 $\mathbb R^2$），称
    
    $$\boldsymbol p(t)=\sum_{i=0}^{n}B_i^n(t)\boldsymbol a_i,\qquad 0\le t\le1$$
    
    为 $n$ 次 **Bézier 曲线**；依次连接 $\boldsymbol a_{i-1}$ 与 $\boldsymbol a_i$ 得到的折线称为**控制多边形**。

!!! abstract "定理 4.1（端点插值与端点切向量）"
    设 $n\ge1$。对 $n$ 次 Bézier 曲线 $\boldsymbol p$，
    
    $$\boldsymbol p(0)=\boldsymbol a_0,\quad \boldsymbol p(1)=\boldsymbol a_n,\quad \boldsymbol p'(0)=n(\boldsymbol a_1-\boldsymbol a_0),\quad \boldsymbol p'(1)=n(\boldsymbol a_n-\boldsymbol a_{n-1}).$$

??? note "证明"
    **要证**：上述端点值与端点导数公式成立。
    **已知**：定义 4.1、定理 3.1(iii)，以及 $B_0^n(0)=B_n^n(1)=1$、其余基函数在端点为零。
    **第一步（端点值）**：只有 $B_0^n(0)$ 与 $B_n^n(1)$ 非零，故 $\boldsymbol p(0)=\boldsymbol a_0$、$\boldsymbol p(1)=\boldsymbol a_n$。
    **第二步（求导）**：由定理 3.1(iii) 并重排下标，$\boldsymbol p'(t)=n\sum_{i=0}^{n-1}(\boldsymbol a_{i+1}-\boldsymbol a_i)B_i^{n-1}(t)$。
    **第三步（代入端点）**：$t=0$ 时只剩 $i=0$ 项，$t=1$ 时只剩 $i=n-1$ 项，得两式；切向量分别平行于首末控制边。
    **结论**：端点值与端点切向量公式成立。 $\square$

!!! abstract "定理 4.2（凸包性质）"
    Bézier 曲线 $\boldsymbol p([0,1])$ 含于控制点 $\boldsymbol a_0,\dots,\boldsymbol a_n$ 的凸包（控制点所有凸组合的集合）内。

??? note "证明"
    **要证**：对每个 $t\in[0,1]$，$\boldsymbol p(t)$ 是控制点的凸组合。
    **已知**：定义 4.1 与定理 3.1(i)。
    **第一步**：$\boldsymbol p(t)=\sum_{i=0}^{n}B_i^n(t)\boldsymbol a_i$。
    **第二步**：由定理 3.1(i)，权重 $B_i^n(t)$ 非负且和为 $1$，故 $\boldsymbol p(t)$ 是控制点的凸组合，按凸包定义属于该凸包。
    **结论**：对一切 $t\in[0,1]$ 成立，整条曲线含于控制点的凸包。 $\square$

!!! abstract "定义 4.2（de Casteljau 算法与细分）"
    给定控制点 $\boldsymbol a_0,\dots,\boldsymbol a_n$ 与 $t\in[0,1]$。置 $\boldsymbol a_i^{(0)}=\boldsymbol a_i$（$i=0,\dots,n$）；对 $r=1,\dots,n$ 依次计算
    
    $$\boldsymbol a_i^{(r)}=(1-t)\boldsymbol a_i^{(r-1)}+t\boldsymbol a_{i+1}^{(r-1)},\qquad i=0,\dots,n-r.$$
    
    输出 $\boldsymbol a_0^{(n)}$，这就是 **de Casteljau 算法**。在 $t\in(0,1)$ 处执行时，$\boldsymbol a_0^{(0)},\dots,\boldsymbol a_0^{(n)}$ 与 $\boldsymbol a_0^{(n)},\boldsymbol a_1^{(n-1)},\dots,\boldsymbol a_n^{(0)}$ 分别给出曲线在 $[0,t]$ 与 $[t,1]$ 上的控制点，这就是**细分**。

!!! abstract "命题 4.1（de Casteljau 算法的正确性）"
    定义 4.2 输出的 $\boldsymbol a_0^{(n)}$ 等于 $\boldsymbol p(t)$。

??? note "证明"
    **要证**：对 $r=0,\dots,n$ 与 $i=0,\dots,n-r$ 有 $\boldsymbol a_i^{(r)}=\sum_{j=0}^{r}B_j^r(t)\boldsymbol a_{i+j}$；取 $r=n$、$i=0$ 即得。
    **已知**：定义 4.2 的递推与定理 3.1(ii)。
    **第一步（奠基）**：$r=0$ 时两边均为 $\boldsymbol a_i$。
    **第二步（归纳）**：设对 $r-1$ 成立，由递推与定理 3.1(ii) 得
    
    $$\boldsymbol a_i^{(r)}=(1-t)\boldsymbol a_i^{(r-1)}+t\boldsymbol a_{i+1}^{(r-1)}=\sum_{j=0}^{r}\bigl((1-t)B_j^{r-1}(t)+tB_{j-1}^{r-1}(t)\bigr)\boldsymbol a_{i+j}=\sum_{j=0}^{r}B_j^r(t)\boldsymbol a_{i+j}.$$
    
    **结论**：取 $r=n$、$i=0$ 得 $\boldsymbol a_0^{(n)}=\sum_{j=0}^{n}B_j^n(t)\boldsymbol a_j=\boldsymbol p(t)$。 $\square$

!!! abstract "定理 4.3（升阶公式）"
    设 $n$ 为非负整数，$\boldsymbol p(t)=\sum_{i=0}^{n}B_i^n(t)\boldsymbol a_i$。则它也可写成 $n+1$ 次 Bézier 曲线 $\boldsymbol p(t)=\sum_{i=0}^{n+1}B_i^{n+1}(t)\tilde{\boldsymbol a}_i$，其中
    
    $$\tilde{\boldsymbol a}_i=\frac{i}{n+1}\boldsymbol a_{i-1}+\Bigl(1-\frac{i}{n+1}\Bigr)\boldsymbol a_i,\qquad \boldsymbol a_{-1}=\boldsymbol a_{n+1}=\boldsymbol 0.$$
    
    把次数提高一次而不改变曲线，称为**升阶**。

??? note "证明"
    **要证**：$\sum_{i=0}^{n+1}B_i^{n+1}(t)\tilde{\boldsymbol a}_i=\sum_{i=0}^{n}B_i^n(t)\boldsymbol a_i$。
    **已知**：定义 3.1、定义 4.1 与上式，约定 $\boldsymbol a_{-1}=\boldsymbol a_{n+1}=\boldsymbol 0$。
    **第一步（合并系数）**：按 $\boldsymbol a_j$ 合并，系数为 $(1-\frac{j}{n+1})B_j^{n+1}(t)+\frac{j+1}{n+1}B_{j+1}^{n+1}(t)$。
    **第二步（化简）**：由 $\binom{n+1}{j}\frac{n+1-j}{n+1}=\binom n j$ 与 $\binom{n+1}{j+1}\frac{j+1}{n+1}=\binom n j$，上式化为 $(1-t)B_j^n(t)+tB_j^n(t)=B_j^n(t)$。
    **结论**：左右两端相等，且端点保持不变。 $\square$

## 5. Bézier 曲面与 Bernstein–Bézier 三角曲面

曲线用 Bernstein 基作权重；把两个方向的 Bernstein 基相乘，就得到矩形参数域上的曲面，而三角形参数域对应另一种自然基函数。它们是自由曲面造型的基本块。

!!! abstract "定义 5.1（张量积 Bézier 曲面）"
    给定 $m+1$ 行、$n+1$ 列控制点 $\boldsymbol a_{ij}$（$i=0,\dots,m$，$j=0,\dots,n$），称
    
    $$\boldsymbol S(u,v)=\sum_{i=0}^{m}\sum_{j=0}^{n}B_i^m(u)B_j^n(v)\boldsymbol a_{ij},\qquad 0\le u,v\le1$$
    
    为**张量积 Bézier 曲面**，$\boldsymbol a_{ij}$ 的网格称为**控制网**。

固定 $v$ 时 $\boldsymbol S(u,v)$ 是 $u$ 的 Bézier 曲线，固定 $u$ 时是 $v$ 的 Bézier 曲线；四条边界由控制网的边界点决定，且 $\boldsymbol S(0,0)=\boldsymbol a_{00}$、$\boldsymbol S(1,0)=\boldsymbol a_{m0}$、$\boldsymbol S(0,1)=\boldsymbol a_{0n}$、$\boldsymbol S(1,1)=\boldsymbol a_{mn}$。由定理 4.2，曲面也含于控制点的凸包。

!!! abstract "定义 5.2（Bernstein–Bézier 三角曲面）"
    设 $D=\{(x,y):x\ge0,\ y\ge0,\ x+y\le1\}$，$u=1-x-y$，$n$ 为非负整数。对 $i+j+k=n$ 的基函数
    
    $$B_{ijk}^n(x,y)=\frac{n!}{i!j!k!}x^iy^ju^k$$
    
    与实数 $a_{ijk}$，称
    
    $$f(x,y)=\sum_{i+j+k=n}a_{ijk}B_{ijk}^n(x,y)$$
    
    为 $D$ 上的 **Bernstein–Bézier 三角曲面**；点 $(i/n,j/n,a_{ijk})$ 称为控制点，相邻控制点围成的分片线性三角网称为 **B 网**。

由三项式定理，$B_{ijk}^n\ge0$ 且 $\sum_{i+j+k=n}B_{ijk}^n=(x+y+u)^n=1$，因此同样有凸包性质与角点插值：$f(0,0)=a_{00n}$、$f(1,0)=a_{n00}$、$f(0,1)=a_{0n0}$。

## 6. Coons 曲面

Hermite 插值按两端的函数值与切向量构造一段曲线。Coons 把这种混合思想用于曲面：在两个参数方向上分别用三次 Hermite 基函数混合角点位置、一阶偏导数与扭向量，便得到一张双三次曲面。

!!! abstract "定义 6.1（Coons 双三次曲面）"
    给定四个角点向量 $\boldsymbol a_{ij}$、角点处的一阶偏导向量 $\boldsymbol a_{ij,u}$、$\boldsymbol a_{ij,v}$ 以及四个扭向量 $\boldsymbol a_{ij,uv}$（$i,j\in\{0,1\}$），称
    
    $$\boldsymbol c(u,v)=\bigl(F_0(u),F_1(u),G_0(u),G_1(u)\bigr)M\bigl(F_0(v),F_1(v),G_0(v),G_1(v)\bigr)^{\mathsf T}$$
    
    为 **Coons 双三次曲面**（$0\le u,v\le1$），其中 $F_0,F_1,G_0,G_1$ 为定义 2.1 的 Hermite 基函数，
    
    $$M=\begin{pmatrix}\boldsymbol a_{00}&\boldsymbol a_{01}&\boldsymbol a_{00,v}&\boldsymbol a_{01,v}\\\boldsymbol a_{10}&\boldsymbol a_{11}&\boldsymbol a_{10,v}&\boldsymbol a_{11,v}\\\boldsymbol a_{00,u}&\boldsymbol a_{01,u}&\boldsymbol a_{00,uv}&\boldsymbol a_{01,uv}\\\boldsymbol a_{10,u}&\boldsymbol a_{11,u}&\boldsymbol a_{10,uv}&\boldsymbol a_{11,uv}\end{pmatrix}.$$

矩阵 $M$ 的 16 个向量依次为四个角点、角点处的两个一阶偏导向量与扭向量；$F_0,F_1$ 混合函数值，$G_0,G_1$ 混合切向量。由定义 2.1 的 Hermite 基函数在两个方向上混合，曲面在四个角点处插值给定的位置、一阶偏导与混合偏导。

## 例题

!!! example "例 7.1（de Casteljau 与升阶）"
    给定二次 Bézier 曲线的控制点 $\boldsymbol a_0=(0,0)$、$\boldsymbol a_1=(1,1)$、$\boldsymbol a_2=(2,0)$。(1) 用 de Casteljau 算法求 $\boldsymbol p(\frac12)$；(2) 写出等价的升阶三次 Bézier 控制点。

??? note "解答"
    **解**：由定义 4.2 与命题 4.1，取 $t=\frac12$：(1) $\boldsymbol a_0^{(1)}=\frac12(\boldsymbol a_0+\boldsymbol a_1)=(\frac12,\frac12)$，$\boldsymbol a_1^{(1)}=\frac12(\boldsymbol a_1+\boldsymbol a_2)=(\frac32,\frac12)$，$\boldsymbol a_0^{(2)}=\frac12(\boldsymbol a_0^{(1)}+\boldsymbol a_1^{(1)})=(1,\frac12)$，故 $\boldsymbol p(\frac12)=(1,\frac12)$。
    (2) 由定理 4.3，$\tilde{\boldsymbol a}_0=(0,0)$、$\tilde{\boldsymbol a}_1=\frac13\boldsymbol a_0+\frac23\boldsymbol a_1=(\frac23,\frac23)$、$\tilde{\boldsymbol a}_2=\frac23\boldsymbol a_1+\frac13\boldsymbol a_2=(\frac43,\frac23)$、$\tilde{\boldsymbol a}_3=(2,0)$。代入 $t=\frac12$，$x=\frac38\cdot\frac23+\frac38\cdot\frac43+\frac18\cdot2=1$，$y=\frac38\cdot\frac23+\frac38\cdot\frac23=\frac12$，与原曲线一致。

!!! example "例 7.2（四分之一圆的 Bézier 逼近）"
    用三次 Bézier 曲线 $\boldsymbol p(t)=\sum_{i=0}^{3}B_i^3(t)\boldsymbol a_i$ 逼近第一象限的单位圆弧，其中 $\boldsymbol a_0=(1,0)$、$\boldsymbol a_1=(1,\lambda)$、$\boldsymbol a_2=(\lambda,1)$、$\boldsymbol a_3=(0,1)$。取 $\lambda$ 使 $\boldsymbol p(\frac12)=(\frac{\sqrt2}{2},\frac{\sqrt2}{2})$，求 $\lambda$ 及 $\varepsilon(t)=x(t)^2+y(t)^2-1$ 在 $[0,1]$ 上的最大值，其中 $x(t),y(t)$ 为 $\boldsymbol p(t)$ 的坐标。

??? note "解答"
    **解**：由 $x(\frac12)=\frac18+\frac38+\frac{3\lambda}{8}=\frac{4+3\lambda}{8}$，对称地 $y(\frac12)=\frac{4+3\lambda}{8}$。令它等于 $\frac{\sqrt2}{2}$，得 $\lambda=\frac{4(\sqrt2-1)}{3}$。
    直接计算可知 $\varepsilon$ 在 $t=0,\frac12,1$ 处函数值与一阶导数同时为零，而 $\varepsilon$ 是六次多项式，故 $\varepsilon(t)=At^2(t-\frac12)^2(t-1)^2$。比较 $t^6$ 的系数得 $A=2(3\lambda-2)^2$；代入 $\lambda$ 得 $A=8(3-2\sqrt2)^2\approx0.2355$。
    令 $u=\frac12-t$，则 $t^2(t-\frac12)^2(t-1)^2=u^2(\frac14-u^2)^2$，在 $u^2=\frac1{12}$ 处取最大值 $\frac1{432}$。因此
    
    $$\max_{t\in[0,1]}\varepsilon(t)=\frac{A}{432}\approx0.000545.$$
    
    又 $A>0$，故 $\varepsilon\ge0$，曲线在单位圆外；误差最大值出现在 $t=\frac12\pm\frac1{\sqrt{12}}$。

## 习题

1. 求 $f(x)=x^3$ 的 $n$ 次 Bernstein 多项式，并说明 $|B_n(x^3;x)-x^3|$ 的一致误差阶。
2. 设 $f$ 在 $[0,1]$ 上连续且凸。证明 $B_n(f;x)$ 也在 $[0,1]$ 上凸。

??? note "习题答案"
    **1.** 用 $i^3=i(i-1)(i-2)+3i(i-1)+i$ 与 $\sum_{i=0}^{n}i(i-1)(i-2)B_i^n(x)=n(n-1)(n-2)x^3$、$\sum_{i=0}^{n}i(i-1)B_i^n(x)=n(n-1)x^2$、$\sum_{i=0}^{n}iB_i^n(x)=nx$，得
    
    $$B_n(x^3;x)=x^3+\frac{3x^2(1-x)}{n}+\frac{x(1-x)(1-2x)}{n^2}.$$
    
    故 $|B_n(x^3;x)-x^3|=O(1/n)$，从而一致收敛于 $x^3$。

    **2.** $n=1$ 时 $B_1(f;x)$ 是线性函数，结论平凡；$n\ge2$ 时由定理 3.1(iii) 两次求导得
    
    $$B_n(f;x)''=n(n-1)\sum_{i=0}^{n-2}\Delta_i^2f\,B_i^{n-2}(x),$$
    
    其中 $\Delta_i^2f=f\left(\frac{i+2}{n}\right)-2f\left(\frac{i+1}{n}\right)+f\left(\frac{i}{n}\right)$。$f$ 凸时 $\Delta_i^2f\ge0$，又 $B_i^{n-2}(x)\ge0$（定理 3.1(i)），故 $B_n(f;x)''\ge0$，即 $B_n(f)$ 在 $[0,1]$ 上凸。

## 相关页面

- [空间解析几何与向量代数](space-analytic-geometry.md)：向量运算与曲线记号。
- [插值余项、Runge 现象与插值矩阵](../numerical-analysis/interpolation-error-runge.md)：插值误差与 Runge 现象。
- [无穷级数与傅里叶展开](series.md)、[函数列与函数项级数](../analysis/function-series.md)、[幂级数与 Taylor 级数](../analysis/power-series-functions.md)：一致收敛、幂级数与 Taylor 展开的进一步语言。
- [微积分](index.md)：本区目录与阅读顺序。
