# Banach 空间三大定理

有界线性算子的空间本身是 Banach 空间，但「有界」只是逐点的要求，分析中真正需要的是三张「整体通行证」：Hahn–Banach 定理把子空间上的泛函保范延拓到全空间，保证对偶空间足够大；一致有界原理把逐点有界升级为算子范数有界；开映射定理与闭图像定理把「解存在且唯一」升级为「解连续依赖右端」。本页按这三条主线展开，并给出闭图像定理的典型反例。

!!! tip "前置与后续"
    前置：[度量空间与完备化](metric-complete.md) 的完备性与列紧性，[Hilbert 空间](hilbert.md) 的 Riesz 表示与正交分解。后续：[紧算子与谱](spectral.md) 用开映射定理证明紧算子的值域性质；对偶空间与弱收敛的完整理论见 [共轭空间与弱收敛](weak-convergence.md)，赋范空间的基础见 [赋范空间与 Banach 空间](banach-spaces.md)。

## 1. 有界线性算子与算子范数

线性算子 $T:X\to Y$ 在赋范空间之间的连续性与有界性等价：连续只用到了一个事实——存在 $M$ 使 $\|Tx\|\le M\|x\|$。

!!! abstract "定义 1.1（有界线性算子与算子范数）"
    设 $X,Y$ 是赋范空间，$T:X\to Y$ 线性。若

    $$\|T\|=\sup_{\|x\|\le1}\|Tx\|<\infty,$$

    称 $T$ **有界**，$\|T\|$ 为**算子范数**；记 $\mathcal{B}(X,Y)$ 为全体有界线性算子。$X$ 上的有界线性泛函全体记作 $X^*$，称为**对偶空间**。

$\mathcal{B}(X,Y)$ 按算子范数构成赋范空间；当 $Y$ 完备时它完备，这一点在后面反复使用而不另证。

## 2. Hahn–Banach 延拓定理

子空间上的泛函能否延拓到全空间？无穷维中不能靠基做，因为线性泛函的「基展开」需要无限和。Hahn–Banach 定理绕开这一点：只要延拓后的泛函被一个次线性泛函控制，就可以一步步延拓。

!!! abstract "定义 2.1（次线性泛函）"
    设 $X$ 是实线性空间。若 $p:X\to\mathbb{R}$ 满足 $p(x+y)\le p(x)+p(y)$ 与 $p(tx)=tp(x)$（$t\ge0$），称 $p$ 为**次线性泛函**。

!!! abstract "定理 2.1（实 Hahn–Banach 定理）"
    设 $X$ 是实线性空间，$p$ 是 $X$ 上的次线性泛函，$X_0\subset X$ 是线性子空间，$f_0:X_0\to\mathbb{R}$ 线性且 $f_0(x)\le p(x)$（$x\in X_0$）。则存在线性 $f:X\to\mathbb{R}$，使 $f|_{X_0}=f_0$ 且 $f(x)\le p(x)$（$x\in X$）。

??? note "证明"
    **要证**：$f_0$ 可延拓到全空间并保持受 $p$ 控制。

    **已知**：$p$ 次线性；$f_0\le p$ 于 $X_0$；Zorn 引理。

    **第一步（一步延拓）**：取 $x_0\in X\setminus X_0$，在 $Y=X_0+\mathbb{R}x_0$ 上令 $g(y+tx_0)=f_0(y)+tc$。为保持 $g\le p$，需

    $$f_0(y)-p(y-x_0)\le c\le f_0(z)+p(x_0-z)\qquad(y,z\in X_0).$$

    而 $f_0(y)-f_0(z)=f_0(y-z)\le p(y-z)\le p(y-x_0)+p(x_0-z)$，故左端不超过右端，这样的 $c$ 存在。

    **第二步（Zorn 引理）**：考虑所有满足「$g$ 延拓 $f_0$ 且 $g\le p$」的对 $(Y,g)$，按延拓关系排序；全序子集取并仍满足条件，故有极大元 $(Y_*,g_*)$。

    **第三步（极大即全空间）**：若 $Y_*\ne X$，第一步可再延拓一步，与极大性矛盾。

    **结论**：$f=g_*$ 即为所求。$\square$

!!! abstract "定理 2.2（复 Hahn–Banach 定理）"
    设 $X$ 是复线性空间，$p$ 是 $X$ 上的半范数，$f_0$ 是子空间 $X_0$ 上的线性泛函且 $|f_0(x)|\le p(x)$。则存在线性 $f:X\to\mathbb{C}$，使 $f|_{X_0}=f_0$ 且 $|f(x)|\le p(x)$。

??? note "证明"
    **要证**：把复泛函化为实泛函延拓，再恢复复齐性。

    **已知**：定理 2.1；半范数 $p$ 满足 $p(tx)=|t|p(x)$。

    **第一步（实化）**：令 $g_0=\operatorname{Re}f_0$，则 $g_0(x)\le|f_0(x)|\le p(x)$。由定理 2.1 得实线性 $g$ 延拓 $g_0$ 且 $g\le p$。

    **第二步（恢复复结构）**：令 $f(x)=g(x)-ig(ix)$。直接计算得 $f(ix)=if(x)$，故 $f$ 复线性，且 $f|_{X_0}=f_0$。

    **第三步（控制）**：给定 $x$，取 $\theta=\arg f(x)$，则 $|f(x)|=f(e^{-i\theta}x)=g(e^{-i\theta}x)\le p(e^{-i\theta}x)=p(x)$。

    **结论**：$f$ 满足要求。$\square$

!!! abstract "定理 2.3（保范延拓）"
    设 $X$ 是赋范空间，$X_0$ 是线性子空间，$f_0\in X_0^*$。则存在 $f\in X^*$，使 $f|_{X_0}=f_0$ 且 $\|f\|=\|f_0\|$。

取 $p(x)=\|f_0\|\,\|x\|$，实情形用定理 2.1、复情形用定理 2.2 即得：$\|f\|\le\|f_0\|$，而延拓又给出 $\|f\|\ge\|f_0\|$。

!!! abstract "推论 2.1（范数由泛函读出）"
    设 $X$ 是赋范空间，$x\in X$。则

    $$\|x\|=\max_{\|f\|=1}|f(x)|.$$

特别地，$X^*$ 能分辨不同的点：$x\ne y$ 时有 $f\in X^*$ 使 $f(x)\ne f(y)$。证明只需在 $\mathbb{C}x$ 上取 $f_0(\lambda x)=\lambda\|x\|$，再保范延拓。

延拓定理还有「精确到距离」的形式，它在证明最佳逼近与对偶理论中很常用。

!!! abstract "定理 2.4（间隙定理）"
    设 $X$ 是赋范空间，$M$ 是线性子空间，$x_0\in X$ 且 $d=\operatorname{dist}(x_0,M)>0$。则存在 $f\in X^*$，使 $f|_M=0$、$f(x_0)=d$、$\|f\|=1$。

??? note "证明"
    **要证**：构造在 $M$ 上为零、在 $x_0$ 处取到距离的泛函。

    **已知**：$d=\inf_{y\in M}\|x_0-y\|>0$；定理 2.3。

    **第一步（在张成空间上定义）**：令 $Y=M+\mathbb{C}x_0$，$f_0(y+\alpha x_0)=\alpha d$。

    **第二步（范数不超过 1）**：当 $\alpha\ne0$ 时，

    $$|f_0(y+\alpha x_0)|=|\alpha|d\le|\alpha|\left\|\frac{y}{-\alpha}+x_0\right\|=\|y+\alpha x_0\|.$$

    **第三步（延拓与范数）**：由定理 2.3，$f_0$ 保范延拓为 $f$，$\|f\|\le1$。对任意 $x$ 与 $y\in M$，$|f(x)|=|f(x-y)|\le\|f\|\|x-y\|$，对 $y$ 取下确界得 $|f(x)|\le\|f\|\operatorname{dist}(x,M)$；取 $x=x_0$ 得 $d\le\|f\|d$，故 $\|f\|\ge1$。

    **结论**：$f$ 满足三条。$\square$

几何形式同样重要：若 $E_1,E_2$ 是赋范空间中互不相交的非空凸集且 $E_1$ 有内点，则存在非零连续线性泛函 $f$ 与实数 $s$，使 $f\le s$ 于 $E_1$、$f\ge s$ 于 $E_2$，即闭超平面 $\{f=s\}$ 分离两集合。凸规划、承托超平面与次微分都由此出发。

## 3. Baire 纲与一致有界原理

完备性除了保证 Cauchy 列收敛，还能排除「空间是可数个稀疏集合之并」。这条拓扑事实把逐点估计升级为一致估计。

!!! abstract "定义 3.1（疏集与第一纲集）"
    设 $E\subset X$。若闭包 $\overline{E}$ 没有内点，称 $E$ **疏**；可数个疏集之并称为**第一纲集**，非第一纲集称为**第二纲集**。

!!! abstract "定理 3.1（Baire 纲定理）"
    完备度量空间是第二纲集。

??? note "证明"
    **要证**：完备空间不能写成可数个疏集之并。

    **已知**：疏集的定义；完备性。

    **第一步（嵌套球）**：若 $X=\bigcup_n E_n$、各 $E_n$ 疏，任取球 $B(x_0,r_0)$，由疏性可取 $B(x_1,r_1)\subset B(x_0,r_0)$，$r_1<1$，且 $\overline{B(x_1,r_1)}\cap E_1=\varnothing$；再取 $B(x_2,r_2)\subset B(x_1,r_1)$，$r_2<1/2$，$\overline{B(x_2,r_2)}\cap(E_1\cup E_2)=\varnothing$；如此继续。

    **第二步（球心收敛）**：球心列满足 $d(x_{n+p},x_n)<1/n$，是基本列，故 $x_n\to x$。

    **第三步（矛盾）**：对每个 $n$，$x\in\overline{B(x_n,r_n)}$，故 $x\notin E_1\cup\cdots\cup E_n$ 对一切 $n$ 成立，于是 $x\notin\bigcup_n E_n=X$，矛盾。

    **结论**：$X$ 是第二纲集。$\square$

!!! abstract "定理 3.2（一致有界原理）"
    设 $X$ 是 Banach 空间，$Y$ 是赋范空间，$\mathcal{W}\subset\mathcal{B}(X,Y)$。若对每个 $x\in X$ 有 $\sup_{A\in\mathcal{W}}\|Ax\|<\infty$，则 $\sup_{A\in\mathcal{W}}\|A\|<\infty$。

??? note "证明"
    **要证**：逐点有界推出算子范数一致有界。

    **已知**：Baire 纲定理；算子范数的定义。

    **第一步（闭集）**：令 $E_n=\{x\in X:\sup_{A\in\mathcal{W}}\|Ax\|\le n\}$，它是闭集之交，故闭。

    **第二步（覆盖）**：由逐点有界，$X=\bigcup_n E_n$；Baire 定理给出某个 $E_N$ 含球 $B(x_0,r)$。

    **第三步（平移与齐次化）**：对 $\|z\|\le r$，$x_0+z\in E_N$，故 $\|Az\|\le\|A(x_0+z)\|+\|Ax_0\|\le2N$。对任意 $x\ne0$ 取 $z=rx/\|x\|$，得 $\|Ax\|\le2N\|x\|/r$。

    **结论**：$\|A\|\le2N/r$ 对一切 $A\in\mathcal{W}$ 成立。$\square$

!!! abstract "定理 3.3（Banach–Steinhaus 定理）"
    设 $X$ 是 Banach 空间，$Y$ 是赋范空间，$A_n,A\in\mathcal{B}(X,Y)$，$M\subset X$ 稠密。则 $A_nx\to Ax$ 对一切 $x\in X$ 成立，当且仅当 $\|A_n\|$ 有界且 $A_ny\to Ay$ 对一切 $y\in M$ 成立。

??? note "证明"
    **要证**：稠密子集上的逐点收敛加范数有界推出全空间逐点收敛。

    **已知**：$\|A_n\|\le C$；$\|A\|\le C$（由一致有界原理）。

    **第一步（三分解）**：任取 $x\in X$、$\varepsilon>0$，取 $y\in M$ 使 $\|x-y\|<\varepsilon/(3C)$。

    **第二步（估计）**：

    $$\|A_nx-Ax\|\le\|A_n\|\|x-y\|+\|A_ny-Ay\|+\|A\|\|y-x\|<\frac{2\varepsilon}{3}+\|A_ny-Ay\|.$$

    **第三步（取 $n$ 充分大）**：由 $A_ny\to Ay$，取 $N$ 使 $n\ge N$ 时末项 $<\varepsilon/3$。

    **结论**：$A_nx\to Ax$。$\square$

## 4. 开映射定理与逆算子定理

解方程 $Tx=y$ 的稳定性问的是 $T^{-1}$ 是否连续。开映射定理把「$T$ 满射」这一存在性假设，转化为「$T$ 把开集映成开集」这一整体性质，逆算子定理随即得到。

!!! abstract "定义 4.1（开映射）"
    若 $T:X\to Y$ 把每个开集映为开集，称 $T$ 为**开映射**。

!!! abstract "定理 4.1（开映射定理）"
    设 $X,Y$ 是 Banach 空间，$T\in\mathcal{B}(X,Y)$ 是满射，则 $T$ 是开映射；等价地，存在 $\delta>0$ 使 $T(B_X(0,1))\supset B_Y(0,\delta)$。

??? note "证明"
    **要证**：满射的有界线性算子把单位球映到某个球。

    **已知**：$Y$ 完备；Baire 纲定理；$T$ 线性连续。

    **第一步（Baire 给内部）**：$Y=\bigcup_n T(B(0,n))=\bigcup_n\overline{T(B(0,n))}$，故某个 $\overline{T(B(0,n))}$ 含球 $U(y_0,r)$。由对称性与凸性，$U(0,r)\subset\overline{T(B(0,n))}$，齐次化得 $U(0,2\delta)\subset\overline{T(B(0,1))}$（$\delta=r/(2n)$）。

    **第二步（去掉闭包）**：取 $y\in U(0,\delta)$。由 $y\in\frac12U(0,2\delta)\subset\overline{T(B(0,1/2))}$，取 $x_1\in B(0,1/2)$ 使 $\|y-Tx_1\|<\delta/2$；再对 $y-Tx_1\in U(0,\delta/2)\subset\overline{T(B(0,1/4))}$ 取 $x_2$，如此得 $\sum\|x_k\|<1$ 且 $\|y-T(x_1+\cdots+x_k)\|<\delta/2^k$。

    **第三步（级数求和）**：$x=\sum_k x_k$ 收敛，$\|x\|<1$，由 $T$ 连续得 $Tx=y$，故 $U(0,\delta)\subset T(B(0,1))$。

    **结论**：$T$ 把开球映到开球，从而是开映射。$\square$

!!! abstract "定理 4.2（Banach 逆算子定理）"
    设 $X,Y$ 是 Banach 空间，$T\in\mathcal{B}(X,Y)$ 既是单射又是满射，则 $T^{-1}\in\mathcal{B}(Y,X)$。

由开映射定理，$T(B(0,1))\supset B(0,\delta)$，即 $\|T^{-1}y\|\le\|y\|/\delta$。

!!! abstract "推论 4.1（等价范数定理）"
    设线性空间 $X$ 上有两个范数 $\|\cdot\|_1,\|\cdot\|_2$，关于两者都完备，且 $\|\cdot\|_2$ 比 $\|\cdot\|_1$ 强（即 $\|\cdot\|_1\le C\|\cdot\|_2$）。则两范数等价。

把恒同映射 $I:(X,\|\cdot\|_2)\to(X,\|\cdot\|_1)$ 看作有界双射，用定理 4.2 得 $\|\cdot\|_2\le M\|\cdot\|_1$。这个推论是识别「看似 Banach 其实不完备」的快捷工具。

## 5. 闭图像定理

连续算子一定有闭图像；反过来，闭图像加上定义域闭，才推出连续。「闭」比「连续」容易验证，因为它只要求：$x_n\to x$ 且 $Tx_n\to y$ 时 $y=Tx$。

!!! abstract "定义 5.1（闭算子）"
    设 $T:D(T)\subset X\to Y$ 线性。若 $x_n\in D(T)$、$x_n\to x$、$Tx_n\to y$ 蕴含 $x\in D(T)$ 且 $y=Tx$，称 $T$ 为**闭算子**。

!!! abstract "定理 5.1（闭图像定理）"
    设 $X,Y$ 是 Banach 空间，$T:D(T)\subset X\to Y$ 是闭线性算子且 $D(T)$ 闭，则 $T$ 连续。

??? note "证明"
    **要证**：闭性加定义域闭推出有界性。

    **已知**：图模 $\|x\|_G=\|x\|+\|Tx\|$；推论 4.1。

    **第一步（图模完备）**：若 $\|x_n-x_m\|_G\to0$，则 $x_n$ 与 $Tx_n$ 都是基本列，故 $x_n\to x$、$Tx_n\to y$；由闭性 $x\in D(T)$、$y=Tx$，于是 $\|x_n-x\|_G\to0$。

    **第二步（两范数）**：$D(T)$ 上 $\|\cdot\|_G$ 与 $\|\cdot\|$ 都完备，且 $\|\cdot\|_G$ 更强。

    **第三步（等价）**：由推论 4.1，存在 $M$ 使 $\|x\|_G\le M\|x\|$，故 $\|Tx\|\le M\|x\|$。

    **结论**：$T$ 有界，从而连续。$\square$

若 $D(T)$ 不闭，结论不成立：在 $C[0,1]$ 上取 $D(T)=C^1[0,1]$、$T=\frac{d}{dt}$，它是闭算子（见例 1.3），却不连续——闭图像定理恰恰说明 $C^1[0,1]$ 在一致范数下不闭。

## 例题

!!! example "例 1.1（球的承托超平面）"
    设 $X$ 是赋范空间，$E=\{x:\|x\|\le r\}$，$\|x_0\|=r$。求证：存在 $f\in X^*$、$\|f\|=1$，使 $f(x)\le r=f(x_0)$（$x\in E$），即超平面 $\{f=r\}$ 在 $x_0$ 处承托 $E$。

??? note "解答"
    由推论 2.1，取 $f\in X^*$ 使 $\|f\|=1$、$f(x_0)=\|x_0\|=r$。对 $x\in E$，

    $$f(x)\le\|f\|\|x\|\le r=f(x_0),$$

    且 $x_0\in E$ 使等号成立，故 $\{f=r\}$ 是 $E$ 在 $x_0$ 的承托超平面。$\square$

!!! example "例 1.2（逐点收敛的算子族）"
    设 $X$ 是 Banach 空间，$Y$ 是赋范空间，$A_n\in\mathcal{B}(X,Y)$，且对每个 $x\in X$，$\{A_nx\}$ 收敛。求证：极限算子 $Ax=\lim_n A_nx$ 有界，且 $\|A\|\le\liminf_n\|A_n\|$。

??? note "解答"
    由逐点收敛，$\sup_n\|A_nx\|<\infty$ 对每个 $x$ 成立；由定理 3.2，$\|A_n\|\le C$。于是 $\|Ax\|=\lim_n\|A_nx\|\le C\|x\|$，故 $A$ 有界。对任意 $x$，$\|Ax\|=\lim_n\|A_nx\|\le\liminf_n\|A_n\|\|x\|$，取上确界得 $\|A\|\le\liminf_n\|A_n\|$。$\square$

!!! example "例 1.3（微分算子：闭但不连续）"
    在 $C[0,1]$ 上取 $D(T)=C^1[0,1]$，$Tf=f'$。求证：$T$ 是闭算子，但不连续。

??? note "解答"
    设 $f_n\in C^1$、$f_n\to f$ 于 $C[0,1]$、$f_n'\to g$ 于 $C[0,1]$。由

    $$f_n(t)-f_n(0)=\int_0^t f_n'(s)\,ds\to\int_0^t g(s)\,ds,$$

    得 $f(t)=f(0)+\int_0^t g$，故 $f\in C^1$ 且 $f'=g$，$T$ 闭。另一方面，取 $f_n(t)=\sin(n\pi t)$，则 $\|f_n\|=1$ 而 $\|Tf_n\|=n\pi\to\infty$，故 $T$ 不连续。这与定理 5.1 不矛盾：$D(T)=C^1[0,1]$ 在一致范数下不闭。$\square$

## 习题

1. 设 $X$ 是 Banach 空间，$\{x_n\}\subset X$，且对每个 $f\in X^*$，数列 $\{f(x_n)\}$ 有界。证明 $\{x_n\}$ 在 $X$ 中有界。
2. 设 $X$ 是 Banach 空间，$X_0$ 是闭子空间，$\varphi:X\to X/X_0$ 是商映射。证明 $\varphi$ 是开映射。
3. 设 $X$ 是赋范空间，$x_1,\dots,x_n$ 线性无关，$c_1,\dots,c_n\in\mathbb{K}$，$M>0$。证明：存在 $f\in X^*$ 使 $f(x_k)=c_k$ 且 $\|f\|\le M$，当且仅当对任意 $a_1,\dots,a_n\in\mathbb{K}$ 有 $\left|\sum_k a_kc_k\right|\le M\left\|\sum_k a_kx_k\right\|$。

??? note "习题答案"
    **1.** 把 $x_n$ 看作 $X^{**}$ 中的元 $\hat x_n$：$\hat x_n(f)=f(x_n)$。由假设，$\sup_n|\hat x_n(f)|<\infty$ 对每个 $f$ 成立；由一致有界原理（用于 $\mathcal{W}=\{\hat x_n\}\subset\mathcal{B}(X^*,\mathbb{K})$），$\sup_n\|\hat x_n\|<\infty$。而 $\|\hat x_n\|=\|x_n\|$，故 $\{x_n\}$ 有界。

    **2.** 商范数 $\|[x]\|=\inf_{z\in X_0}\|x-z\|$。任取 $\|[x]\|<1$，取 $z\in X_0$ 使 $\|x-z\|<1$，则 $[x]=\varphi(x-z)$ 且 $x-z\in B_X(0,1)$。故 $\varphi(B_X(0,1))\supset B_{X/X_0}(0,1)$；由线性与齐次性，$\varphi$ 把每个开球映为开球，从而是开映射。

    **3.** 必要性：若 $f$ 存在，则 $\left|\sum_k a_kc_k\right|=\left|f\left(\sum_k a_kx_k\right)\right|\le M\left\|\sum_k a_kx_k\right\|$。充分性：在 $Y=\operatorname{span}\{x_1,\dots,x_n\}$ 上令 $f_0\left(\sum_k a_kx_k\right)=\sum_k a_kc_k$，由线性无关知良定义，由假设知 $\|f_0\|\le M$；由 Hahn–Banach 定理保范延拓到 $X$。

## 相关页面

- 先修：[度量空间与完备化](metric-complete.md)——Baire 纲定理与开映射定理都以完备性为前提。
- 先修：[Hilbert 空间](hilbert.md)——Riesz 表示定理是 Hahn–Banach 定理在 Hilbert 空间中的具体化。
- 延伸：[紧算子与谱](spectral.md)——紧算子的值域与 Fredholm 二择一用到开映射定理。
- 延伸：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)——$L^p$ 的对偶与 $L^2$ 的 Riesz 表示是对偶空间的具体模型。
- 延伸：[共轭空间与弱收敛](weak-convergence.md)——Hahn–Banach 定理保证对偶空间足够大，弱收敛由此定义。
- 延伸：[赋范空间与 Banach 空间](banach-spaces.md)——算子范数、对偶空间与有限维等价范数的系统讨论。
- 上级：[数学](../index.md)。
