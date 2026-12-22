# Banach 空间三大定理

有限维中，线性泛函可延拓、逐点有界的算子族一致有界、满射线性算子自动是开映射，这些都可由取基与矩阵得到。无穷维中基展开不能控制范数，三类结论分别由 Hahn–Banach 定理、Baire 纲与一致有界原理、开映射/闭图像定理保证。本页证明这三组整体定理，并指出完备性假设在证明中的位置。

!!! tip "前置与后续"
    前置：[度量空间与完备化](metric-complete.md) 的完备性，[赋范线性空间与 Banach 空间](banach-spaces.md) 的算子范数、共轭空间与 $\mathcal{B}(X,Y)$ 完备性，[Hilbert 空间](hilbert.md) 的 Riesz 表示（共轭空间的具体模型）。后续：[共轭空间、弱收敛与自反空间](weak-convergence.md) 用 Hahn–Banach 定理与 Banach–Steinhaus 定理；[紧算子与谱](spectral.md) 用开映射定理与闭图像定理。

## 1. Hahn–Banach 延拓定理

记 $X^*$ 为 $X$ 上的连续线性泛函全体（**共轭空间**），$\mathcal{B}(X,Y)$ 为 $X\to Y$ 的有界线性算子全体，$\|A\|$ 为算子范数；$\mathbb{K}$ 表示 $\mathbb{R}$ 或 $\mathbb{C}$。有限维中补一组基即可延拓子空间上的线性泛函，无穷维中线性延拓仍可由基做到，但一般无法控制范数。Hahn–Banach 定理的做法是引入一个次线性泛函 $p$ 作控制，把问题化为保持 $f\le p$ 的一步延拓。

!!! abstract "定义 1.1（次线性泛函与半范数）"
    设 $X$ 是实线性空间。若 $p:X\to\mathbb{R}$ 满足 $p(x+y)\le p(x)+p(y)$ 与 $p(tx)=tp(x)$（$t\ge0$），称 $p$ 为**次线性泛函**；若 $X$ 是复线性空间，$p:X\to[0,\infty)$ 满足 $p(x+y)\le p(x)+p(y)$ 与 $p(tx)=|t|p(x)$（$t\in\mathbb{C}$），称 $p$ 为**半范数**。

!!! abstract "定理 1.1（实 Hahn–Banach 定理）"
    设 $X$ 是实线性空间，$p$ 是 $X$ 上的次线性泛函，$X_0\subset X$ 是线性子空间，$f_0:X_0\to\mathbb{R}$ 线性且 $f_0(x)\le p(x)$（$x\in X_0$）。则存在线性 $f:X\to\mathbb{R}$，使 $f|_{X_0}=f_0$ 且 $f(x)\le p(x)$（$x\in X$）。

??? note "证明"
    **要证**：$f_0$ 可延拓到全空间并保持受 $p$ 控制。

    **已知**：$p$ 次线性；$f_0\le p$ 于 $X_0$；Zorn 引理。

    **第一步（一步延拓）**：取 $x_0\in X\setminus X_0$，在 $Y=X_0+\mathbb{R}x_0$ 上令 $g(y+tx_0)=f_0(y)+tc$。为保持 $g\le p$，需

    $$f_0(y)-p(y-x_0)\le c\le f_0(z)+p(x_0-z)\qquad(y,z\in X_0).$$

    而 $f_0(y)-f_0(z)=f_0(y-z)\le p(y-z)\le p(y-x_0)+p(x_0-z)$，故左端不超过右端，这样的 $c$ 存在。

    **第二步（Zorn 引理）**：考虑所有满足 $X_0\subset Y\subset X$、$g$ 延拓 $f_0$ 且 $g\le p$ 的对 $(Y,g)$，按延拓关系排序；全序子集取并仍满足条件，故有极大元 $(Y_*,g_*)$。

    **第三步（极大即全空间）**：若 $Y_*\ne X$，第一步可再延拓一步，与极大性矛盾。

    **结论**：$f=g_*$ 即为所求。$\square$

!!! abstract "定理 1.2（复 Hahn–Banach 定理）"
    设 $X$ 是复线性空间，$p$ 是 $X$ 上的半范数，$f_0$ 是子空间 $X_0$ 上的线性泛函且 $|f_0(x)|\le p(x)$（$x\in X_0$）。则存在线性 $f:X\to\mathbb{C}$，使 $f|_{X_0}=f_0$ 且 $|f(x)|\le p(x)$（$x\in X$）。

??? note "证明"
    **要证**：复泛函可延拓到全空间并保持模受 $p$ 控制。

    **已知**：定理 1.1；$p(tx)=|t|p(x)$。

    **第一步（实化）**：令 $g_0=\operatorname{Re}f_0$，则 $g_0(x)\le|f_0(x)|\le p(x)$。由定理 1.1 得实线性 $g$ 延拓 $g_0$ 且 $g\le p$。

    **第二步（恢复复结构）**：令 $f(x)=g(x)-ig(ix)$。由 $g$ 实线性直接计算得 $f(ix)=if(x)$，故 $f$ 复线性；对 $x\in X_0$ 有 $f(x)=f_0(x)$。

    **第三步（控制模长）**：给定 $x$，取 $\theta$ 使 $f(x)=|f(x)|e^{i\theta}$（$f(x)\ne0$），则 $|f(x)|=f(e^{-i\theta}x)=g(e^{-i\theta}x)\le p(e^{-i\theta}x)=p(x)$，中间等号因 $f(e^{-i\theta}x)$ 为实数。

    **结论**：$f$ 满足要求。$\square$

!!! abstract "定理 1.3（保范延拓）"
    设 $X$ 是赋范空间，$X_0$ 是线性子空间，$f_0$ 是 $X_0$ 上的有界线性泛函。则存在 $f\in X^*$，使 $f|_{X_0}=f_0$ 且 $\|f\|=\|f_0\|$。

??? note "证明"
    **要证**：$f_0$ 可延拓到 $X$ 且保持范数。

    **已知**：定理 1.1、定理 1.2；$p(x)=\|f_0\|\,\|x\|$ 是次线性泛函，且 $p(-x)=p(x)$。

    **第一步（得到控制）**：实情形对 $f_0$ 用定理 1.1，得实线性 $f$ 满足 $f|_{X_0}=f_0$ 与 $f\le p$；因 $p$ 对称，$f(x)=-f(-x)\ge-p(-x)=-p(x)$，故 $|f(x)|\le p(x)$。复情形由定理 1.2 直接得复线性 $f$ 与同一估计。

    **第二步（比较范数）**：上式给出 $\|f\|\le\|f_0\|$；又 $f$ 延拓 $f_0$，故 $\|f\|\ge\|f_0\|$。

    **结论**：$\|f\|=\|f_0\|$。$\square$

延拓保持范数但一般不唯一；它说明 $X_0$ 上的每个有界线性泛函都能等范地延拓到 $X$。

## 2. Hahn–Banach 定理的推论与几何形式

保范延拓把泛函从子空间搬到全空间。要把 $X^*$ 当作恢复范数与测量距离的工具，还需两个推论：用 $X^*$ 的单位球读出每个点的范数，以及用 $X^*$ 读出一点到子空间的距离。

!!! abstract "推论 2.1（范数由泛函读出）"
    设 $X$ 是赋范空间，$x\in X\setminus\{0\}$。则存在 $f\in X^*$ 使 $\|f\|=1$、$f(x)=\|x\|$；等价地，$\|x\|=\max_{\|f\|=1}|f(x)|$。特别地，$X^*$ 分离不同的点。

??? note "证明"
    **要证**：存在范数为 $1$ 的泛函在 $x$ 处取到 $\|x\|$，并由此得到范数公式与分离性。

    **已知**：定理 1.3。

    **第一步（构造）**：在子空间 $\mathbb{K}x$ 上令 $f_0(\lambda x)=\lambda\|x\|$，则 $\|f_0\|=1$。由定理 1.3，存在 $f\in X^*$ 使 $f|_{\mathbb{K}x}=f_0$ 且 $\|f\|=1$，故 $f(x)=\|x\|$。

    **第二步（范数公式）**：对任意 $\|f\|=1$，$|f(x)|\le\|x\|$；结合第一步得 $\|x\|=\max_{\|f\|=1}|f(x)|$。

    **第三步（分离点）**：若 $x\ne y$，则 $x-y\ne0$；对 $x-y$ 用第一步取 $f$ 使 $\|f\|=1$、$f(x-y)=\|x-y\|>0$，故 $f(x)\ne f(y)$。

    **结论**：范数由 $X^*$ 的单位球读出，$X^*$ 分离点。$\square$

!!! abstract "定理 2.1（间隙定理）"
    设 $X$ 是赋范空间，$M\subset X$ 是线性子空间，$x_0\in X$ 且 $d=\operatorname{dist}(x_0,M)=\inf_{y\in M}\|x_0-y\|>0$。则存在 $f\in X^*$，使 $f|_M=0$、$f(x_0)=d$、$\|f\|=1$。

??? note "证明"
    **要证**：构造在 $M$ 上为零、在 $x_0$ 处取到距离且范数为 $1$ 的泛函。

    **已知**：$d>0$；定理 1.3。

    **第一步（在张成空间上定义）**：令 $Y=M+\mathbb{K}x_0$，在 $Y$ 上令 $f_0(y+\alpha x_0)=\alpha d$。

    **第二步（范数不超过 $1$）**：当 $\alpha\ne0$ 时，

    $$|f_0(y+\alpha x_0)|=|\alpha|d\le|\alpha|\left\|x_0+\frac{y}{\alpha}\right\|=\|y+\alpha x_0\|,$$

    故 $\|f_0\|\le1$。

    **第三步（延拓与范数）**：由定理 1.3，$f_0$ 保范延拓为 $f$，故 $\|f\|\le1$。对任意 $x$ 与 $y\in M$，$|f(x)|=|f(x-y)|\le\|f\|\|x-y\|$，对 $y$ 取下确界得 $|f(x)|\le\|f\|\operatorname{dist}(x,M)$；取 $x=x_0$ 得 $d\le\|f\|d$，故 $\|f\|\ge1$。

    **结论**：$\|f\|=1$ 且三条性质成立。$\square$

几何上，$\{\operatorname{Re}f=d\}$ 是过 $x_0$ 的闭超平面，$M$ 位于半空间 $\{\operatorname{Re}f<d\}$ 中；这把点与子空间的距离转化为一个泛函的取值。

## 3. Baire 纲与一致有界原理

完备性通常只用来保证基本列收敛；Baire 纲定理把它转成一条拓扑事实：完备空间不能写成可数个疏集之并。它使「对每个点有界」升级为「在全空间一致有界」，也支撑下一节的开映射定理。

!!! abstract "定义 3.1（疏集与第一纲集）"
    设 $X$ 是度量空间，$E\subset X$。若闭包 $\overline{E}$ 没有内点，称 $E$ 为**疏集**；可数个疏集之并称为**第一纲集**，不是第一纲集的集合称为**第二纲集**。

!!! abstract "定理 3.1（Baire 纲定理）"
    设 $X$ 是非空完备度量空间。则 $X$ 是第二纲集。

??? note "证明"
    **要证**：完备空间不能写成可数个疏集之并。

    **已知**：疏集的定义；完备性；$X\ne\varnothing$。

    **第一步（嵌套球）**：若 $X=\bigcup_nE_n$、各 $E_n$ 疏，任取球 $B(x_0,r_0)$，由疏性可取球 $B(x_1,r_1)\subset B(x_0,r_0)$，$r_1<1$，且 $\overline{B(x_1,r_1)}\cap E_1=\varnothing$；再取 $B(x_2,r_2)\subset B(x_1,r_1)$，$r_2<1/2$，$\overline{B(x_2,r_2)}\cap(E_1\cup E_2)=\varnothing$；如此继续。

    **第二步（球心收敛）**：球心列满足 $d(x_{n+p},x_n)<1/n$，是基本列，故 $x_n\to x$。

    **第三步（矛盾）**：对每个 $n$，$x\in\overline{B(x_n,r_n)}$，故 $x\notin E_1\cup\cdots\cup E_n$ 对一切 $n$ 成立，于是 $x\notin\bigcup_nE_n=X$，矛盾。

    **结论**：$X$ 是第二纲集。$\square$

例如 $\mathbb{Q}$ 是可数个单点之并，每个单点都是疏集，故 $\mathbb{Q}$ 是第一纲集；完备性假设不可去。

!!! abstract "定理 3.2（一致有界原理）"
    设 $X$ 是 Banach 空间，$Y$ 是赋范空间，$\mathcal{W}\subset\mathcal{B}(X,Y)$。若对每个 $x\in X$ 有 $\sup_{A\in\mathcal{W}}\|Ax\|<\infty$，则 $\sup_{A\in\mathcal{W}}\|A\|<\infty$。

??? note "证明"
    **要证**：逐点有界推出算子范数一致有界。

    **已知**：$X$ 完备；Baire 纲定理；算子范数的定义。

    **第一步（闭集）**：令 $E_n=\{x\in X:\sup_{A\in\mathcal{W}}\|Ax\|\le n\}$，它是闭集之交，故闭。

    **第二步（覆盖）**：由逐点有界，$X=\bigcup_nE_n$；由定理 3.1，某个 $E_N$ 含闭球 $\overline{B(x_0,r)}$，$r>0$。

    **第三步（平移与齐次化）**：对 $\|z\|\le r$，$x_0+z\in E_N$，故 $\|Az\|\le\|A(x_0+z)\|+\|Ax_0\|\le2N$。对任意 $x\ne0$ 取 $z=rx/\|x\|$，得 $\|Ax\|\le2N\|x\|/r$。

    **结论**：$\|A\|\le2N/r$ 对一切 $A\in\mathcal{W}$ 成立。$\square$

!!! abstract "定理 3.3（Banach–Steinhaus 定理）"
    设 $X$ 是 Banach 空间，$Y$ 是赋范空间，$A_n,A\in\mathcal{B}(X,Y)$，$M\subset X$ 稠密。则 $A_nx\to Ax$ 对一切 $x\in X$ 成立，当且仅当 $\sup_n\|A_n\|<\infty$ 且 $A_ny\to Ay$ 对一切 $y\in M$ 成立。

??? note "证明"
    **要证**：全空间逐点收敛等价于范数有界且稠密子集上收敛。

    **已知**：$X$ 完备；$M$ 稠密；定理 3.2；$A,A_n$ 有界线性。

    **第一步（必要性）**：若 $A_nx\to Ax$ 对一切 $x$ 成立，则每个 $x$ 有 $\sup_n\|A_nx\|<\infty$；由定理 3.2 得 $\sup_n\|A_n\|<\infty$。又 $M\subset X$，故 $M$ 上收敛。

    **第二步（充分性）**：设 $\sup_n\|A_n\|\le C$ 且 $A_ny\to Ay$（$y\in M$）。令 $C'=\max(C,\|A\|)$；若 $C'=0$ 则 $A_n=A=0$，以下设 $C'>0$。任取 $x\in X$ 与 $\varepsilon>0$，取 $y\in M$ 使 $\|x-y\|<\varepsilon/(3C')$。

    **第三步（三分解）**：

    $$\|A_nx-Ax\|\le\|A_n\|\|x-y\|+\|A_ny-Ay\|+\|A\|\|y-x\|<\frac{2\varepsilon}{3}+\|A_ny-Ay\|.$$

    由 $A_ny\to Ay$，取 $N$ 使 $n\ge N$ 时末项 $<\varepsilon/3$。

    **结论**：$A_nx\to Ax$。$\square$

Banach–Steinhaus 定理把稠密子集上的收敛升级为全空间收敛，一致有界假设正是为此。

## 4. 开映射定理与逆算子定理

解方程 $Tx=y$ 的稳定性问的是 $T^{-1}$ 是否连续。有限维中满射线性算子自动是开映射；无穷维中需要 $X,Y$ 都完备，证明仍回到 Baire 纲——把「满射」转成「像集含一个球」。以下 $B_X(x,r)$、$B_Y(y,r)$ 分别表示 $X,Y$ 中以给定点为心、$r$ 为半径的开球。

!!! abstract "定义 4.1（开映射）"
    设 $X,Y$ 是赋范空间，$T:X\to Y$。若 $T$ 把每个开集映为开集，称 $T$ 为**开映射**。

!!! abstract "定理 4.1（开映射定理）"
    设 $X,Y$ 是 Banach 空间，$T\in\mathcal{B}(X,Y)$ 是满射。则 $T$ 是开映射；等价地，存在 $\delta>0$ 使 $T(B_X(0,1))\supset B_Y(0,\delta)$。

??? note "证明"
    **要证**：满射的有界线性算子把开单位球映到含某球。

    **已知**：$X,Y$ 完备；$T$ 满射、线性连续；Baire 纲定理。

    **第一步（Baire 给内部）**：$Y=\bigcup_nT(B_X(0,n))=\bigcup_n\overline{T(B_X(0,n))}$，故某个 $\overline{T(B_X(0,n))}$ 含开球 $B_Y(y_0,r)$。由对称性与凸性，$B_Y(0,r)\subset\overline{T(B_X(0,n))}$；齐次化得 $B_Y(0,2\delta)\subset\overline{T(B_X(0,1))}$，其中 $\delta=r/(2n)$。

    **第二步（去掉闭包）**：取 $y\in B_Y(0,\delta)$。由 $y\in\frac12B_Y(0,2\delta)\subset\overline{T(B_X(0,\tfrac12))}$，取 $x_1\in B_X(0,\tfrac12)$ 使 $\|y-Tx_1\|<\delta/2$；再对 $y-Tx_1\in B_Y(0,\delta/2)\subset\overline{T(B_X(0,\tfrac14))}$ 取 $x_2$，如此得 $\sum_k\|x_k\|<1$ 且 $\|y-T(x_1+\cdots+x_k)\|<\delta/2^k$。

    **第三步（级数求和）**：$x=\sum_kx_k$ 收敛，$\|x\|<1$，由 $T$ 连续得 $Tx=y$，故 $B_Y(0,\delta)\subset T(B_X(0,1))$。

    **结论**：由线性与齐次性，任意开球 $B_X(x,r)$ 的像含 $B_Y(Tx,r\delta)$，故 $T$ 是开映射。$\square$

满射假设不可去：$\ell^2$ 上的右推移是单射、有界但不满射，其值域不含任何球。有限维中满射自动是开映射，无穷维中这一步正是 Baire 纲定理的用途。

!!! abstract "定理 4.2（Banach 逆算子定理）"
    设 $X,Y$ 是 Banach 空间，$T\in\mathcal{B}(X,Y)$ 既是单射又是满射，则 $T^{-1}\in\mathcal{B}(Y,X)$。

??? note "证明"
    **要证**：双射的有界线性算子的逆仍有界。

    **已知**：$T$ 单射且满射；定理 4.1；$T$ 线性。

    **第一步（像含球）**：由定理 4.1，存在 $\delta>0$ 使 $T(B_X(0,1))\supset B_Y(0,\delta)$。

    **第二步（缩放估计）**：对 $y\ne0$ 与任意 $r>\|y\|/\delta$，有 $y\in B_Y(0,r\delta)\subset T(B_X(0,r))$，故存在 $\|x\|<r$ 使 $Tx=y$，即 $\|T^{-1}y\|<r$。令 $r\downarrow\|y\|/\delta$ 得 $\|T^{-1}y\|\le\|y\|/\delta$。

    **结论**：$T^{-1}\in\mathcal{B}(Y,X)$。$\square$

!!! abstract "推论 4.1（等价范数定理）"
    设线性空间 $X$ 上有两个范数 $\|\cdot\|_1,\|\cdot\|_2$，关于两者都完备，且 $\|\cdot\|_2$ 比 $\|\cdot\|_1$ 强（即 $\|x\|_1\le C\|x\|_2$ 对某个 $C>0$ 成立）。则两范数等价。

??? note "证明"
    **要证**：两个完备范数若一个比另一个强，则二者等价。

    **已知**：两范数都完备；定理 4.2；$\|x\|_1\le C\|x\|_2$。

    **第一步（有界双射）**：恒同映射 $I:(X,\|\cdot\|_2)\to(X,\|\cdot\|_1)$ 是线性双射，且由假设 $\|Ix\|_1\le C\|x\|_2$，故 $I$ 有界。

    **第二步（逆有界）**：由定理 4.2，$I^{-1}\in\mathcal{B}((X,\|\cdot\|_1),(X,\|\cdot\|_2))$，即存在 $M>0$ 使 $\|x\|_2\le M\|x\|_1$。

    **结论**：两范数等价。$\square$

这个推论是识别「看似 Banach 其实不完备」的快捷工具。

## 5. 闭图像定理

连续算子一定有闭图像；反过来，闭图像加上定义域闭，才推出连续。闭性只要求检验 $x_n\to x$、$Tx_n\to y$ 时 $y=Tx$，往往比直接估计 $\|Tx\|$ 更容易；闭图像定理把这种序列检验升级为有界性。

!!! abstract "定义 5.1（闭算子）"
    设 $X,Y$ 是赋范空间，$T:D(T)\subset X\to Y$ 是线性算子，$D(T)$ 是线性子空间。若 $x_n\in D(T)$、$x_n\to x$、$Tx_n\to y$ 蕴含 $x\in D(T)$ 且 $y=Tx$，则称 $T$ 为**闭算子**。

!!! abstract "定理 5.1（闭图像定理）"
    设 $X,Y$ 是 Banach 空间，$T:D(T)\subset X\to Y$ 是闭线性算子，且 $D(T)$ 在 $X$ 中闭。则 $T$ 连续（即有界）。

??? note "证明"
    **要证**：闭性加定义域闭推出有界性。

    **已知**：$X,Y$ 完备；$T$ 闭且 $D(T)$ 闭；图模 $\|x\|_G=\|x\|+\|Tx\|$；推论 4.1。

    **第一步（图模完备）**：若 $\|x_n-x_m\|_G\to0$，则 $x_n$ 与 $Tx_n$ 都是基本列，故 $x_n\to x$、$Tx_n\to y$；由闭性与 $D(T)$ 闭得 $x\in D(T)$、$y=Tx$，于是 $\|x_n-x\|_G\to0$。

    **第二步（两范数）**：$D(T)$ 上 $\|\cdot\|_G$ 与 $\|\cdot\|$ 都完备，且 $\|x\|\le\|x\|_G$。

    **第三步（等价）**：由推论 4.1，存在 $M>0$ 使 $\|x\|_G\le M\|x\|$，故 $\|Tx\|\le\|x\|_G\le M\|x\|$。

    **结论**：$T$ 有界，从而连续。$\square$

因此证明有界性可以改为验证闭性；定义域不闭时结论失效。

## 例题

!!! example "例 6.1（球的承托超平面）"
    设 $X$ 是赋范空间，$r>0$，$E=\{x:\|x\|\le r\}$，$x_0\in X$ 且 $\|x_0\|=r$。证明：存在 $f\in X^*$、$\|f\|=1$，使 $\operatorname{Re}f(x)\le r=\operatorname{Re}f(x_0)$（$x\in E$）。

??? note "解答"
    由推论 2.1，取 $f\in X^*$ 使 $\|f\|=1$、$f(x_0)=\|x_0\|=r$。对 $x\in E$，

    $$\operatorname{Re}f(x)\le|f(x)|\le\|f\|\|x\|\le r=\operatorname{Re}f(x_0),$$

    故 $\{\operatorname{Re}f=r\}$ 是 $E$ 在 $x_0$ 处的承托超平面。$\square$

!!! example "例 6.2（逐点收敛的算子族）"
    设 $X$ 是 Banach 空间，$Y$ 是赋范空间，$A_n\in\mathcal{B}(X,Y)$，且对每个 $x\in X$，$\{A_nx\}$ 收敛。证明极限算子 $Ax=\lim_nA_nx$ 有界，且 $\|A\|\le\liminf_n\|A_n\|$。

??? note "解答"
    由逐点收敛，对每个 $x\in X$ 有 $\sup_n\|A_nx\|<\infty$；由定理 3.2，存在 $C$ 使 $\|A_n\|\le C$。逐点极限保持线性，故 $A$ 线性；又

    $$\|Ax\|=\lim_n\|A_nx\|\le C\|x\|,$$

    故 $A$ 有界。对任意 $x$，$\|Ax\|\le\liminf_n\|A_n\|\|x\|$，对 $\|x\|\le1$ 取上确界得 $\|A\|\le\liminf_n\|A_n\|$。$\square$

!!! example "例 6.3（微分算子：闭但不连续）"
    在 $C[0,1]$（一致范数）上取 $D(T)=C^1[0,1]$（连续可微函数全体），$Tf=f'$。证明：$T$ 是闭算子，但不连续。

??? note "解答"
    设 $f_n\in C^1[0,1]$、$f_n\to f$ 于 $C[0,1]$、$f_n'\to g$ 于 $C[0,1]$。由

    $$f_n(t)-f_n(0)=\int_0^t f_n'(s)\,ds\to\int_0^t g(s)\,ds,$$

    得 $f(t)=f(0)+\int_0^t g$，故 $f\in C^1[0,1]$ 且 $f'=g$，$T$ 闭。另一方面，取 $f_n(t)=\sin(n\pi t)$，则 $\|f_n\|_\infty=1$ 而 $\|Tf_n\|_\infty=n\pi\to\infty$，故 $T$ 不连续。这与定理 5.1 不矛盾：$D(T)=C^1[0,1]$ 在一致范数下不闭。$\square$

## 习题

1. 设 $X$ 是 Banach 空间，$\{x_n\}\subset X$，且对每个 $f\in X^*$，数列 $\{f(x_n)\}$ 有界。证明 $\{x_n\}$ 在 $X$ 中有界。
2. 设 $X$ 是 Banach 空间，$X_0$ 是闭子空间，$\varphi:X\to X/X_0$ 是商映射。证明 $\varphi$ 是开映射。
3. 设 $X$ 是赋范空间，$x_1,\dots,x_n$ 线性无关，$c_1,\dots,c_n\in\mathbb{K}$，$M>0$。证明：存在 $f\in X^*$ 使 $f(x_k)=c_k$ 且 $\|f\|\le M$，当且仅当对任意 $a_1,\dots,a_n\in\mathbb{K}$ 有 $\left|\sum_k a_kc_k\right|\le M\left\|\sum_k a_kx_k\right\|$。

??? note "习题答案"
    **1.** 对每个 $n$ 定义 $X^*$ 上的泛函 $\varphi_n(f)=f(x_n)$。由假设，对每个 $f\in X^*$，$\sup_n|\varphi_n(f)|<\infty$；$X^*$ 是 Banach 空间，由一致有界原理（定理 3.2）得 $\sup_n\|\varphi_n\|<\infty$。由推论 2.1，$\|\varphi_n\|=\|x_n\|$，故 $\{x_n\}$ 有界。

    **2.** 商范数为 $\|[x]\|=\inf_{z\in X_0}\|x-z\|$。任取 $\|[x]\|<1$，取 $z\in X_0$ 使 $\|x-z\|<1$，则 $[x]=\varphi(x-z)$ 且 $x-z\in B_X(0,1)$。故 $\varphi(B_X(0,1))$ 包含 $X/X_0$ 中的开单位球；由线性与齐次性，任意开球 $B_X(x,r)$ 的像含开球 $B_{X/X_0}(\varphi(x),r)$，故 $\varphi$ 是开映射。

    **3.** 必要性：若 $f$ 存在，则 $\left|\sum_ka_kc_k\right|=\left|f\left(\sum_ka_kx_k\right)\right|\le M\left\|\sum_ka_kx_k\right\|$。充分性：在 $Y=\operatorname{span}\{x_1,\dots,x_n\}$ 上令 $f_0\left(\sum_ka_kx_k\right)=\sum_ka_kc_k$，由线性无关知良定义，由假设知 $\|f_0\|\le M$；由定理 1.3 保范延拓到 $X$。

## 相关页面

- 先修：[度量空间与完备化](metric-complete.md)——Baire 纲定理与开映射定理都以完备性为前提。
- 先修：[赋范线性空间与 Banach 空间](banach-spaces.md)——算子范数、共轭空间与算子空间完备性的系统讨论。
- 先修：[Hilbert 空间](hilbert.md)——共轭空间在 Hilbert 情形由 Riesz 表示具体实现。
- 延伸：[紧算子与谱](spectral.md)——紧算子的值域与 Fredholm 二择一用到开映射定理。
- 延伸：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)——$L^p$ 的对偶与 $L^2$ 的 Riesz 表示是对偶空间的具体模型。
- 延伸：[共轭空间、弱收敛与自反空间](weak-convergence.md)——Hahn–Banach 定理保证对偶空间足够大，弱收敛由此定义。
- 上级：[数学](../index.md)。
