# 线性方程组

多个未知函数互相耦合时，单个方程不足以刻画系统的状态；把高阶方程化为一阶方程组，并用矩阵记号 $\boldsymbol{x}'=P(t)\boldsymbol{x}+\boldsymbol{f}(t)$ 书写，是统一处理这类问题的标准做法。本页建立线性方程组的基本理论：齐次方程的叠加原理与基本解矩阵、常系数情形的特征值方法、矩阵指数，以及二维系统的相平面分类与稳定性判据。

!!! tip "前置与后续"
    前置：[一阶方程](ode-first-order.md) 与 [高阶线性方程](ode-higher-order.md) 中的线性结构与叠加原理，线性代数背景见[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)。后续：数值求解见[常微分方程数值解](../numerical-analysis/ode.md)，变换方法见[拉普拉斯变换](../math-physics/laplace-transform.md)，分离变量与偏微分方程见 [Fourier 级数与偏微分方程](ode-fourier-pde.md)。

## 1. 一阶线性方程组

一个 $n$ 阶方程总可以化成一阶方程组：令 $u_1=y,u_2=y',\dots,u_n=y^{(n-1)}$，则 $y^{(n)}=F(t,y,y',\dots,y^{(n-1)})$ 等价于 $u_1'=u_2,\dots,u_{n-1}'=u_n,u_n'=F(t,u_1,\dots,u_n)$。因此下面的理论虽然以一阶方程组叙述，却覆盖了所有有限阶方程。反过来，多个相互耦合的物理量（盐水箱的含盐量、多个弹簧连接的质量块）也自然给出方程组而不是单个方程。

!!! abstract "定义 1.1（一阶线性方程组）"
    设 $P(t)$ 是 $n\times n$ 矩阵值函数，$\boldsymbol{f}(t)$ 是 $n$ 维向量值函数。方程
    
    $$\boldsymbol{x}'(t)=P(t)\boldsymbol{x}(t)+\boldsymbol{f}(t)$$
    
    称为**一阶线性方程组**（first-order linear system）。当 $\boldsymbol{f}=\boldsymbol{0}$ 时称为**齐次**（homogeneous）方程组；当 $P$ 为常矩阵时称为**常系数**（constant-coefficient）方程组。

下面除非另作说明，都假设 $P$ 连续。由 Picard 定理，任一初值 $\boldsymbol{x}(t_0)=\boldsymbol{b}$ 在 $t_0$ 附近有唯一解，这是后文多处论证的根据。

!!! abstract "定理 1.1（齐次方程的叠加原理）"
    设 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_n$ 是齐次方程组 $\boldsymbol{x}'=P(t)\boldsymbol{x}$ 的解，则任意线性组合仍是解。若这 $n$ 个解在某个 $t_0$ 处线性无关，则任一解都可唯一地写成
    
    $$\boldsymbol{x}(t)=c_1\boldsymbol{x}_1(t)+\cdots+c_n\boldsymbol{x}_n(t).$$

??? note "证明"
    **要证**：线性组合仍是解；且当 $X(t_0)=[\boldsymbol{x}_1(t_0)\ \cdots\ \boldsymbol{x}_n(t_0)]$ 可逆时，每个解都是这 $n$ 个解的线性组合，系数唯一。
    
    **已知**：每个 $\boldsymbol{x}_i$ 满足 $\boldsymbol{x}_i'=P(t)\boldsymbol{x}_i$；$X(t_0)$ 可逆；$P(t)$ 连续，故 Picard 定理保证满足给定初值的解在 $t_0$ 附近唯一。
    
    **第一步（线性组合仍是解）**：设 $\boldsymbol{x}=\sum_ic_i\boldsymbol{x}_i$，则 $\boldsymbol{x}'=\sum_ic_iP\boldsymbol{x}_i=P\sum_ic_i\boldsymbol{x}_i=P\boldsymbol{x}$，故 $\boldsymbol{x}$ 是解。
    
    **第二步（用唯一性说明张成）**：设 $\boldsymbol{x}$ 是任一解，令 $\boldsymbol{c}=X(t_0)^{-1}\boldsymbol{x}(t_0)$，并令 $\boldsymbol{y}=X\boldsymbol{c}=\sum_ic_i\boldsymbol{x}_i$。则 $\boldsymbol{y}$ 也是解，且 $\boldsymbol{y}(t_0)=X(t_0)\boldsymbol{c}=\boldsymbol{x}(t_0)$。由 Picard 唯一性得 $\boldsymbol{x}=\boldsymbol{y}$。
    
    **第三步（系数唯一）**：若还有 $\boldsymbol{d}$ 使 $\boldsymbol{x}=X\boldsymbol{d}$，则在 $t_0$ 处 $X(t_0)(\boldsymbol{c}-\boldsymbol{d})=\boldsymbol{0}$，由 $X(t_0)$ 可逆得 $\boldsymbol{c}=\boldsymbol{d}$。
    
    **结论**：齐次方程的解集是 $n$ 维向量空间，$X(t)$ 的各列构成一组基。$\square$
    
!!! abstract "定义 1.2（基本解矩阵）"
    若 $n\times n$ 矩阵值函数 $X(t)$ 的列向量是齐次方程组的 $n$ 个线性无关解，则称 $X(t)$ 为**基本解矩阵**（fundamental matrix）。此时齐次方程的通解为 $\boldsymbol{x}=X(t)\boldsymbol{c}$，其中 $\boldsymbol{c}\in\mathbb{R}^n$ 为任意常向量。

基本解矩阵不唯一：若 $C$ 是可逆常矩阵，则 $X(t)C$ 仍是基本解矩阵。由于线性无关只需在一点检验，实际计算中只要验证 $\det X(t_0)\ne0$。

## 2. 特征值方法

设 $\boldsymbol{x}'=A\boldsymbol{x}$，$A$ 为常矩阵。受[一阶方程](ode-first-order.md) 中 $x'=\lambda x$ 的解 $\mathrm{e}^{\lambda t}$ 启发，尝试 $\boldsymbol{x}=\boldsymbol{v}\mathrm{e}^{\lambda t}$，其中 $\boldsymbol{v}$ 为非零常向量。代入并约去 $\mathrm{e}^{\lambda t}$，得到矩阵特征值问题 $A\boldsymbol{v}=\lambda\boldsymbol{v}$。于是每个特征对 $(\lambda,\boldsymbol{v})$ 给出一个解 $\boldsymbol{v}\mathrm{e}^{\lambda t}$，求解方程组的问题化为寻找足够多的线性无关特征向量。

!!! abstract "定理 2.1（互异实特征值）"
    设 $n\times n$ 实矩阵 $A$ 有 $n$ 个互不相同的实特征值 $\lambda_1,\dots,\lambda_n$，对应的特征向量为 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_n$。则 $\boldsymbol{x}'=A\boldsymbol{x}$ 的通解为
    
    $$\boldsymbol{x}(t)=c_1\boldsymbol{v}_1\mathrm{e}^{\lambda_1t}+\cdots+c_n\boldsymbol{v}_n\mathrm{e}^{\lambda_nt}.$$

??? note "证明"
    **要证**：$n$ 个解 $\boldsymbol{v}_1\mathrm{e}^{\lambda_1t},\dots,\boldsymbol{v}_n\mathrm{e}^{\lambda_nt}$ 线性无关，因而由定理 1.1 给出通解。
    
    **已知**：$A\boldsymbol{v}_i=\lambda_i\boldsymbol{v}_i$ 且 $\boldsymbol{v}_i\ne\boldsymbol{0}$；互异特征值对应的特征向量线性无关；定理 1.1 已给出齐次方程的通解结构。
    
    **第一步（逐个验证）**：$(\boldsymbol{v}_i\mathrm{e}^{\lambda_it})'=\lambda_i\boldsymbol{v}_i\mathrm{e}^{\lambda_it}=A\boldsymbol{v}_i\mathrm{e}^{\lambda_it}$，故每个都是解。
    
    **第二步（在 $t=0$ 处证线性无关）**：设 $\sum_ic_i\boldsymbol{v}_i\mathrm{e}^{\lambda_it}=\boldsymbol{0}$ 对一切 $t$ 成立，令 $t=0$ 得 $\sum_ic_i\boldsymbol{v}_i=\boldsymbol{0}$。由特征向量的线性无关性，$c_1=\cdots=c_n=0$。
    
    **结论**：这 $n$ 个解线性无关，由定理 1.1 它们张成全部解，故通解为 $\sum_ic_i\boldsymbol{v}_i\mathrm{e}^{\lambda_it}$。$\square$
    
!!! abstract "定理 2.2（复特征值给出的实解）"
    设 $A$ 为实矩阵，$a+ib$（$b\ne0$）是其特征值，$\boldsymbol{v}=\boldsymbol{p}+i\boldsymbol{q}$ 是对应的复特征向量，其中 $\boldsymbol{p},\boldsymbol{q}$ 为实向量。则
    
    $$\boldsymbol{x}_1(t)=\mathrm{e}^{at}\bigl(\boldsymbol{p}\cos bt-\boldsymbol{q}\sin bt\bigr),\qquad \boldsymbol{x}_2(t)=\mathrm{e}^{at}\bigl(\boldsymbol{p}\sin bt+\boldsymbol{q}\cos bt\bigr)$$
    
    是 $\boldsymbol{x}'=A\boldsymbol{x}$ 的两个线性无关实解。

??? note "证明"
    **要证**：$\boldsymbol{x}_1,\boldsymbol{x}_2$ 都是实值解，且 $\boldsymbol{x}_1(0)=\boldsymbol{p}$、$\boldsymbol{x}_2(0)=\boldsymbol{q}$ 线性无关。
    
    **已知**：$A$ 实，$A\boldsymbol{v}=\lambda\boldsymbol{v}$，$\lambda=a+ib$（$b\ne0$），$\boldsymbol{v}=\boldsymbol{p}+i\boldsymbol{q}$；共轭运算与实矩阵乘法可交换，即 $\overline{A\boldsymbol{v}}=A\overline{\boldsymbol{v}}$。
    
    **第一步（共轭也是解）**：对 $A\boldsymbol{v}=\lambda\boldsymbol{v}$ 取共轭得 $A\overline{\boldsymbol{v}}=\overline{\lambda}\overline{\boldsymbol{v}}$，故 $\overline{\boldsymbol{v}}\mathrm{e}^{\overline{\lambda}t}$ 也是解。
    
    **第二步（分离实部与虚部）**：实系数线性组合 $\operatorname{Re}(\boldsymbol{v}\mathrm{e}^{\lambda t})=\frac12(\boldsymbol{v}\mathrm{e}^{\lambda t}+\overline{\boldsymbol{v}}\mathrm{e}^{\overline{\lambda}t})$ 与 $\operatorname{Im}(\boldsymbol{v}\mathrm{e}^{\lambda t})=\frac{1}{2i}(\boldsymbol{v}\mathrm{e}^{\lambda t}-\overline{\boldsymbol{v}}\mathrm{e}^{\overline{\lambda}t})$ 仍为解。由 Euler 公式 $\mathrm{e}^{(a+ib)t}=\mathrm{e}^{at}(\cos bt+i\sin bt)$ 展开即得 $\boldsymbol{x}_1,\boldsymbol{x}_2$ 的表达式，它们都是实值。
    
    **第三步（$\boldsymbol{p},\boldsymbol{q}$ 线性无关）**：若 $\boldsymbol{q}=c\boldsymbol{p}$，则
    
    $$A\boldsymbol{p}=\operatorname{Re}(A\boldsymbol{v})=\operatorname{Re}(\lambda\boldsymbol{v})=a\boldsymbol{p}-b\boldsymbol{q}=(a-bc)\boldsymbol{p},$$
    
    即 $\boldsymbol{p}$ 是实特征向量，对应实特征值 $a-bc\ne a+ib$；这与“不同特征值的特征向量线性无关”矛盾（$b\ne0$，且此时 $\boldsymbol{p}\ne\boldsymbol{0}$）。故 $\boldsymbol{p},\boldsymbol{q}$ 线性无关，$\boldsymbol{x}_1,\boldsymbol{x}_2$ 在 $t=0$ 处也线性无关。
    
    **结论**：一对共轭复特征值给出两个线性无关实解，实部 $a$ 控制增长或衰减，虚部 $b$ 控制振荡频率。$\square$
    
## 3. 重特征值与广义特征向量

设 $\lambda_0$ 是特征多项式的 $m$ 重根，称 $m$ 为 $\lambda_0$ 的**代数重数**（algebraic multiplicity）；对应线性无关特征向量的最大个数 $g$ 称为**几何重数**（geometric multiplicity），且恒有 $g\le m$。当 $g<m$ 时，$\lambda_0$ 给出的独立解不够用，称 $A$ 为**亏损**（defective）矩阵，差 $m-g$ 称为缺陷。

!!! abstract "定理 3.1（广义特征向量给出的解）"
    设 $\lambda$ 是 $A$ 的二重特征值，几何重数为 $1$，$\boldsymbol{v}_1$ 是对应的特征向量，$\boldsymbol{v}_2$ 满足 $(A-\lambda I)\boldsymbol{v}_2=\boldsymbol{v}_1$。则
    
    $$\boldsymbol{x}_1(t)=\boldsymbol{v}_1\mathrm{e}^{\lambda t},\qquad \boldsymbol{x}_2(t)=(\boldsymbol{v}_2+\boldsymbol{v}_1t)\mathrm{e}^{\lambda t}$$
    
    是 $\boldsymbol{x}'=A\boldsymbol{x}$ 的两个线性无关解。

??? note "证明"
    **要证**：$\boldsymbol{x}_2$ 满足方程，且 $\boldsymbol{x}_1,\boldsymbol{x}_2$ 在 $t=0$ 处线性无关。
    
    **已知**：$(A-\lambda I)\boldsymbol{v}_1=\boldsymbol{0}$ 且 $\boldsymbol{v}_1\ne\boldsymbol{0}$；$(A-\lambda I)\boldsymbol{v}_2=\boldsymbol{v}_1$。
    
    **第一步（$\boldsymbol{x}_1$ 是解）**：由 $A\boldsymbol{v}_1=\lambda\boldsymbol{v}_1$ 得 $(\boldsymbol{v}_1\mathrm{e}^{\lambda t})'=\lambda\boldsymbol{v}_1\mathrm{e}^{\lambda t}=A\boldsymbol{v}_1\mathrm{e}^{\lambda t}$。
    
    **第二步（$\boldsymbol{x}_2$ 是解）**：由 $(A-\lambda I)\boldsymbol{v}_2=\boldsymbol{v}_1$ 得 $A\boldsymbol{v}_2=\lambda\boldsymbol{v}_2+\boldsymbol{v}_1$。于是
    
    $$\boldsymbol{x}_2'=\bigl(\lambda\boldsymbol{v}_2+\boldsymbol{v}_1+\lambda\boldsymbol{v}_1t\bigr)\mathrm{e}^{\lambda t},$$
    
    而
    
    $$A\boldsymbol{x}_2=\bigl(A\boldsymbol{v}_2+A\boldsymbol{v}_1t\bigr)\mathrm{e}^{\lambda t}=\bigl(\lambda\boldsymbol{v}_2+\boldsymbol{v}_1+\lambda\boldsymbol{v}_1t\bigr)\mathrm{e}^{\lambda t}=\boldsymbol{x}_2'.$$
    
    **第三步（线性无关）**：在 $t=0$ 处 $\boldsymbol{x}_1(0)=\boldsymbol{v}_1$，$\boldsymbol{x}_2(0)=\boldsymbol{v}_2$。若 $\boldsymbol{v}_2=c\boldsymbol{v}_1$，则 $(A-\lambda I)\boldsymbol{v}_2=\boldsymbol{0}$，与 $(A-\lambda I)\boldsymbol{v}_2=\boldsymbol{v}_1\ne\boldsymbol{0}$ 矛盾，故二者线性无关。
    
    **结论**：二重特征值在几何重数为 $1$ 时，用广义特征向量补足第二个解，通解仍由两个独立解张成。$\square$
    
更高重数的亏损情形需要更长的广义特征向量链，构造原则相同：$(A-\lambda I)^k\boldsymbol{v}_k=\boldsymbol{v}_{k-1}$。对 $2\times2$ 矩阵，定理 3.1 已穷尽所有亏损情形，因为此时几何重数只能是 $1$。

## 4. 矩阵指数与基本解矩阵

对常系数系统，除特征向量外还有一条更统一的路线：把标量指数 $\mathrm{e}^{at}$ 的 Taylor 级数推广到矩阵。这样得到的 $\mathrm{e}^{tA}$ 本身就是基本解矩阵，初值问题可以一步写出。

!!! abstract "定义 4.1（矩阵指数）"
    对 $n\times n$ 实矩阵 $A$，定义
    
    $$\mathrm{e}^{A}=I+A+\frac{1}{2!}A^{2}+\frac{1}{3!}A^{3}+\cdots=\sum_{k=0}^{\infty}\frac{A^{k}}{k!}.$$
    
    由于 $\|A^k/k!\|\le\|A\|^k/k!$ 且 $\sum_k\|A\|^k/k!=\mathrm{e}^{\|A\|}<\infty$，该级数绝对收敛，$\mathrm{e}^A$ 是良定义的。

!!! abstract "定理 4.1（矩阵指数给出基本解矩阵）"
    设 $A$ 为常矩阵。则 $\dfrac{d}{dt}\mathrm{e}^{tA}=A\mathrm{e}^{tA}=\mathrm{e}^{tA}A$，且 $\mathrm{e}^{tA}$ 是 $\boldsymbol{x}'=A\boldsymbol{x}$ 的基本解矩阵；初值问题 $\boldsymbol{x}(0)=\boldsymbol{b}$ 的解为 $\boldsymbol{x}(t)=\mathrm{e}^{tA}\boldsymbol{b}$。

??? note "证明"
    **要证**：$\mathrm{e}^{tA}$ 可导且导数为 $A\mathrm{e}^{tA}$，并且 $\mathrm{e}^{tA}$ 可逆。
    
    **已知**：$A$ 为常矩阵；矩阵范数满足 $\|AB\|\le\|A\|\|B\|$；$P(t)=A$ 连续，故 Picard 定理保证初值问题解唯一。
    
    **第一步（一致收敛与逐项求导）**：级数 $\sum_{k\ge0}t^kA^k/k!$ 在任意区间 $|t|\le T$ 上一致收敛，因为 $\|t^kA^k/k!\|\le(T\|A\|)^k/k!$ 而 $\sum_k(T\|A\|)^k/k!$ 收敛。故可逐项求导：
    
    $$\frac{d}{dt}\mathrm{e}^{tA}=\sum_{k=1}^{\infty}\frac{kt^{k-1}A^{k}}{k!}=A\sum_{k=1}^{\infty}\frac{t^{k-1}A^{k-1}}{(k-1)!}=A\mathrm{e}^{tA}.$$
    
    **第二步（可逆性）**：$\mathrm{e}^{tA}$ 的每一列都是解。若某 $\boldsymbol{c}\ne\boldsymbol{0}$ 使 $\mathrm{e}^{t_1A}\boldsymbol{c}=\boldsymbol{0}$，则解 $\boldsymbol{y}(t)=\mathrm{e}^{tA}\boldsymbol{c}$ 满足 $\boldsymbol{y}(t_1)=\boldsymbol{0}$；由唯一性得 $\boldsymbol{y}\equiv\boldsymbol{0}$，与 $\boldsymbol{y}(0)=\boldsymbol{c}\ne\boldsymbol{0}$ 矛盾。故 $\mathrm{e}^{tA}$ 可逆。
    
    **第三步（初值问题）**：由第一步，$\mathrm{e}^{tA}$ 的列是解且线性无关，构成基本解矩阵；取 $\boldsymbol{c}=\boldsymbol{b}$，则 $\boldsymbol{x}(t)=\mathrm{e}^{tA}\boldsymbol{b}$ 满足 $\boldsymbol{x}(0)=\boldsymbol{b}$。
    
    **结论**：对常系数系统，矩阵指数 $\mathrm{e}^{tA}$ 就是最方便的基本解矩阵，初值问题一步写出。$\square$
    
!!! abstract "定理 4.2（指数律与相似变换）"
    设 $A,B$ 为同阶矩阵。若 $AB=BA$，则 $\mathrm{e}^{A+B}=\mathrm{e}^{A}\mathrm{e}^{B}$；若 $AB\ne BA$，一般地 $\mathrm{e}^{A+B}\ne \mathrm{e}^{A}\mathrm{e}^{B}$。若 $E$ 可逆，则 $\mathrm{e}^{EAE^{-1}}=E\mathrm{e}^{A}E^{-1}$。

!!! abstract "定理 4.3（矩阵指数的计算）"
    若 $A=EDE^{-1}$，$D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$，则
    
    $$\mathrm{e}^{tA}=E\operatorname{diag}\left(\mathrm{e}^{\lambda_1t},\dots,\mathrm{e}^{\lambda_nt}\right)E^{-1}.$$
    
    若 $A=\lambda I+B$ 且 $B^{2}=0$，则
    
    $$\mathrm{e}^{tA}=\mathrm{e}^{\lambda t}(I+tB).$$

??? note "推导"
    **目标**：把 $\mathrm{e}^{tA}$ 化为容易计算的初等函数矩阵。
    
    **已知**：$A=EDE^{-1}$ 且 $D$ 为对角矩阵，或 $A=\lambda I+B$ 且 $B^2=0$；指数律与相似变换公式（定理 4.2）；$\mathrm{e}^{tD}$ 按级数逐项计算。
    
    **第一步（对角情形）**：$D^k=\operatorname{diag}(\lambda_1^k,\dots,\lambda_n^k)$，故 $\mathrm{e}^{tD}=\operatorname{diag}(\mathrm{e}^{\lambda_1t},\dots,\mathrm{e}^{\lambda_nt})$。由相似变换公式，$\mathrm{e}^{tA}=\mathrm{e}^{E(tD)E^{-1}}=E\mathrm{e}^{tD}E^{-1}$。
    
    **第二步（幂零情形）**：$\lambda tI$ 与 $tB$ 交换，由指数律 $\mathrm{e}^{tA}=\mathrm{e}^{\lambda tI}\mathrm{e}^{tB}=\mathrm{e}^{\lambda t}(I+tB)$，其中 $\mathrm{e}^{tB}=I+tB$ 是因为 $B^2=0$ 使 Taylor 级数从二次项起全部消失。
    
    **结论**：$\mathrm{e}^{tA}=E\operatorname{diag}(\mathrm{e}^{\lambda_it})E^{-1}$；当 $A=\lambda I+B$、$B^2=0$ 时 $\mathrm{e}^{tA}=\mathrm{e}^{\lambda t}(I+tB)$。$\square$
    
## 5. 相平面与稳定性

对二维自治系统，解在平面上的图形称为相图；研究相图可以在不求出解的情况下判断长期行为。常系数线性系统的所有轨线都由特征值决定，因此分类可以完全由矩阵的迹与行列式给出。

!!! abstract "定义 5.1（相平面、轨线与相图）"
    对二维自治系统 $\boldsymbol{x}'=f(\boldsymbol{x})$，以 $(x_1,x_2)$ 为坐标的平面称为**相平面**（phase plane）；解曲线 $\{\boldsymbol{x}(t):t\in I\}$ 称为**轨线**（trajectory），全体轨线与方向场构成的图形称为**相图**（phase portrait）。

!!! abstract "定义 5.2（平衡点与稳定性）"
    称满足 $A\boldsymbol{x}_0=\boldsymbol{0}$ 的 $\boldsymbol{x}_0$ 为线性系统 $\boldsymbol{x}'=A\boldsymbol{x}$ 的**平衡点**（equilibrium）。对平衡点 $\boldsymbol{0}$，若对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $\|\boldsymbol{x}(0)\|<\delta$ 蕴含 $\|\boldsymbol{x}(t)\|<\varepsilon$ 对一切 $t\ge0$ 成立，则称 $\boldsymbol{0}$ **稳定**（stable）；若稳定且还有 $\boldsymbol{x}(t)\to\boldsymbol{0}$（$t\to\infty$），则称**渐近稳定**（asymptotically stable）；若稳定性条件不成立，则称**不稳定**（unstable）。

!!! abstract "定理 5.1（二维线性系统的相图分类）"
    设 $A$ 为 $2\times2$ 实矩阵且 $\det A\ne0$，并设 $A$ 有两个线性无关的特征向量（重特征值且亏损的情形见本定理后的说明）。则相图由特征值决定：
    
    - 两实特征值同为正：**源点**（source），轨线沿特征向量方向远离原点；
    - 两实特征值同为负：**汇点**（sink），轨线沿特征向量方向趋近原点；
    - 两实特征值异号：**鞍点**（saddle），只有两条轨线趋近原点，其余先靠近再远离；
    - 纯虚特征值 $\pm ib$（$b\ne0$）：**中心**（center），轨线为椭圆；
    - 复特征值 $a\pm ib$（$a\ne0$）：$a>0$ 时为**螺旋源**，$a<0$ 时为**螺旋汇**。

当 $A$ 只有一个线性无关的特征向量（重特征值且亏损）时，结点退化为沿唯一特征方向的抛物型轨线，稳定性仍由特征值的符号决定。

!!! abstract "定理 5.2（迹-行列式判据）"
    设 $A\in\mathbb{R}^{2\times2}$，$\tau=\operatorname{tr}A$，$\Delta=\det A$。若 $\Delta\ne0$，则：
    
    1. 鞍点当且仅当 $\Delta<0$；
    2. 平衡点渐近稳定当且仅当 $\tau<0$ 且 $\Delta>0$；
    3. 中心当且仅当 $\tau=0$ 且 $\Delta>0$；
    4. 平衡点不稳定当且仅当 $\tau>0$ 或 $\Delta<0$。

??? note "证明"
    **要证**：特征值的实部符号与 $\tau,\Delta$ 的关系给出上述四条判据。
    
    **已知**：$A$ 为 $2\times2$ 实矩阵，$\tau=\operatorname{tr}A$，$\Delta=\det A\ne0$；特征多项式为 $\lambda^2-\tau\lambda+\Delta$；定理 2.1、2.2 与 3.1 已给出各种特征值情形下解的结构。
    
    **第一步（根与系数）**：特征方程的两根为
    
    $$\lambda_{1,2}=\frac{\tau\pm\sqrt{\tau^2-4\Delta}}{2},\qquad \lambda_1+\lambda_2=\tau,\quad \lambda_1\lambda_2=\Delta.$$
    
    **第二步（$\Delta<0$）**：两根之积为负，故一正一负，为鞍点。
    
    **第三步（$\Delta>0$）**：两根同号或为共轭复根。当 $\tau^2\ge4\Delta$ 时两根为实数且符号与 $\tau$ 相同；当 $\tau^2<4\Delta$ 时两根为 $a\pm ib$，$a=\tau/2$。因此两根实部均为负当且仅当 $\tau<0$，实部均为正当且仅当 $\tau>0$，实部为零当且仅当 $\tau=0$。
    
    **第四步（回到稳定性）**：实部为负时，定理 2.1、2.2 与 3.1 的解都含因子 $\mathrm{e}^{\lambda t}$ 或 $\mathrm{e}^{at}$（重特征值时多一个 $t$ 的多项式因子），故所有解指数衰减到零；实部为正时沿对应特征方向出发的解不趋于零。实部为零时解有界但不趋于零，是中心。
    
    **结论**：四条判据给出平衡点类型与稳定性，且只需计算 $\tau$ 与 $\Delta$ 两个数。$\square$
    
## 例题

!!! example "例 6.1（亏损系统的初值问题）"
    解初值问题 $\boldsymbol{x}'=\begin{pmatrix}3&1\\0&3\end{pmatrix}\boldsymbol{x}$，$\boldsymbol{x}(0)=\begin{pmatrix}1\\2\end{pmatrix}$。

??? note "解答"
    $A$ 的特征值为 $3$（二重），$(A-3I)\boldsymbol{v}=\boldsymbol{0}$ 给出 $v_2=0$，取 $\boldsymbol{v}_1=(1,0)^T$。再解 $(A-3I)\boldsymbol{v}_2=\boldsymbol{v}_1$：
    
    $$\begin{pmatrix}0&1\\0&0\end{pmatrix}\boldsymbol{v}_2=\begin{pmatrix}1\\0\end{pmatrix},$$
    
    取 $\boldsymbol{v}_2=(0,1)^T$。由定理 3.1，
    
    $$\boldsymbol{x}=c_1\begin{pmatrix}1\\0\end{pmatrix}\mathrm{e}^{3t}+c_2\left[\begin{pmatrix}0\\1\end{pmatrix}+\begin{pmatrix}1\\0\end{pmatrix}t\right]\mathrm{e}^{3t}.$$
    
    代入 $t=0$ 得 $c_1=1,c_2=2$，故 $\boldsymbol{x}(t)=\mathrm{e}^{3t}(1+2t,\,2)^T$。检验：$x_1'=\mathrm{e}^{3t}(5+6t)=3x_1+x_2$，$x_2'=6\mathrm{e}^{3t}=3x_2$。

!!! example "例 6.2（矩阵指数与初值问题）"
    求 $A=\begin{pmatrix}5&4\\-1&1\end{pmatrix}$ 的矩阵指数 $\mathrm{e}^{tA}$，并用它解 $\boldsymbol{x}'=A\boldsymbol{x}$、$\boldsymbol{x}(0)=(1,0)^T$。

??? note "解答"
    把 $A$ 写成 $A=3I+B$，其中 $B=\begin{pmatrix}2&4\\-1&-2\end{pmatrix}$，直接计算得 $B^2=0$。由定理 4.3，
    
    $$\mathrm{e}^{tA}=\mathrm{e}^{3t}(I+tB)=\mathrm{e}^{3t}\begin{pmatrix}1+2t&4t\\-t&1-2t\end{pmatrix}.$$
    
    于是
    
    $$\boldsymbol{x}(t)=\mathrm{e}^{tA}\begin{pmatrix}1\\0\end{pmatrix}=\mathrm{e}^{3t}\begin{pmatrix}1+2t\\-t\end{pmatrix}.$$
    
    检验：$\boldsymbol{x}(0)=(1,0)^T$，且 $x_1'=\mathrm{e}^{3t}(5+6t)=5x_1+4x_2$，$x_2'=\mathrm{e}^{3t}(-1-3t)=-x_1+x_2$。

!!! example "例 6.3（相图分类）"
    判定下列矩阵对应平衡点的类型与稳定性：$A_1=\begin{pmatrix}0&1\\-4&0\end{pmatrix}$，$A_2=\begin{pmatrix}1&1\\0&2\end{pmatrix}$，$A_3=\begin{pmatrix}-1&-1\\4&-1\end{pmatrix}$。

??? note "解答"
    $A_1$：$\tau=0$，$\Delta=4>0$，特征值为 $\pm2i$，故为中心，稳定但非渐近稳定。
    
    $A_2$：$\tau=3$，$\Delta=2>0$，特征值为 $1,2$，同为正，故为源点，不稳定。
    
    $A_3$：$\tau=-2$，$\Delta=5>0$，$\tau^2-4\Delta=-16<0$，特征值为 $-1\pm2i$，实部为负，故为螺旋汇，渐近稳定。

## 习题

1. 将 $y'''=2y''-y'$ 化为一阶方程组，写出系数矩阵并求其特征值。
2. 求 $\boldsymbol{x}'=\begin{pmatrix}-2&1\\0&-2\end{pmatrix}\boldsymbol{x}$ 的通解。
3. 判定 $A=\begin{pmatrix}0&1\\-2&-1\end{pmatrix}$ 对应平衡点的类型，并判断是否渐近稳定。

??? note "习题答案"
    **1.** 取 $u_1=y$，$u_2=y'$，$u_3=y''$，得
    
    $$\boldsymbol{u}'=\begin{pmatrix}0&1&0\\0&0&1\\0&-1&2\end{pmatrix}\boldsymbol{u}.$$
    
    特征多项式为 $-\lambda(\lambda-1)^2$，特征值为 $0,1,1$。
    
    **2.** $A$ 的特征值为 $-2$（二重），特征向量可取 $\boldsymbol{v}_1=(1,0)^T$；解 $(A+2I)\boldsymbol{v}_2=\boldsymbol{v}_1$ 得 $\boldsymbol{v}_2=(0,1)^T$。由定理 3.1，
    
    $$\boldsymbol{x}=c_1\begin{pmatrix}1\\0\end{pmatrix}\mathrm{e}^{-2t}+c_2\left[\begin{pmatrix}0\\1\end{pmatrix}+\begin{pmatrix}1\\0\end{pmatrix}t\right]\mathrm{e}^{-2t}.$$
    
    **3.** $\tau=-1$，$\Delta=2>0$，$\tau^2-4\Delta=-7<0$，特征值为 $(-1\pm i\sqrt7)/2$，实部为负，故为螺旋汇且渐近稳定。

## 相关页面

- 先修：[一阶方程](ode-first-order.md)、[高阶线性方程](ode-higher-order.md)、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)
- 后续：[Fourier 级数与偏微分方程](ode-fourier-pde.md)、[常微分方程数值解](../numerical-analysis/ode.md)、[拉普拉斯变换](../math-physics/laplace-transform.md)
- 相关：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[分离变量法](../math-physics/separation.md)
- 目录：[常微分方程](index.md)

## 教材出处

教材：*Notes on Diffy Qs: Differential Equations for Engineers*（Lebl，6.11 版），第 3 章“Systems of ODEs”，PDF p.119–176。