# 线性方程组

多个未知函数互相耦合时，单个标量方程不足以刻画系统状态；把高阶方程化为一阶方程组、再用矩阵统一书写，是处理这类问题的标准做法。本页按“线性结构 → 特征值法 → 亏损情形 → 矩阵指数 → 相平面”展开，先建立齐次系统的解空间结构，再给出常系数系统的求解与几何分类；这里只讨论线性系统，非线性平衡点的线性化与一般稳定性见[稳定性与相平面](ode-stability.md)。

!!! tip "前置与后续"
    前置：[一阶方程](ode-first-order.md) 与 [高阶线性方程](ode-higher-order.md) 中的线性结构与叠加原理。后续：[解的存在唯一性](ode-existence.md) 给出本页所用 Picard 定理的证明，[稳定性与相平面](ode-stability.md) 把这里的分类推广到非线性系统；本区目录是[常微分方程](index.md)。

## 1. 一阶线性方程组与基本解矩阵

$n$ 阶标量方程总可以化为一阶方程组：令 $u_1=y,u_2=y',\dots,u_n=y^{(n-1)}$，则 $y^{(n)}=F(t,y,\dots,y^{(n-1)})$ 等价于 $u_1'=u_2,\dots,u_{n-1}'=u_n,\ u_n'=F(t,u_1,\dots,u_n)$。多个相互耦合的物理量也自然给出方程组；本节先把方程组写成矩阵形式，并确定齐次解集的结构。

!!! abstract "定义 1.1（一阶线性方程组）"
    设 $P(t)$ 为 $n\times n$ 矩阵值函数，$\boldsymbol{f}(t)$ 为 $n$ 维向量值函数，未知函数为 $\boldsymbol{x}(t)=(x_1(t),\dots,x_n(t))^T$。方程

    $$\boldsymbol{x}'(t)=P(t)\boldsymbol{x}(t)+\boldsymbol{f}(t)$$

    称为**一阶线性方程组**（first-order linear system）。当 $\boldsymbol{f}=\boldsymbol{0}$ 时称为**齐次**（homogeneous）方程组；当 $P$ 为常矩阵时称为**常系数**（constant-coefficient）方程组。

以下总假设 $P,\boldsymbol{f}$ 在区间 $I$ 上连续。由解的存在唯一性，任一初值 $\boldsymbol{x}(t_0)=\boldsymbol{b}$ 在 $t_0$ 附近有唯一解；对线性方程组，该解可延拓到整个 $I$。

!!! abstract "定义 1.2（基本解矩阵）"
    若 $n\times n$ 矩阵值函数 $X(t)$ 的列都是齐次方程组 $\boldsymbol{x}'=P(t)\boldsymbol{x}$ 的解，且 $\det X(t_0)\ne0$ 对某个 $t_0\in I$ 成立，则称 $X(t)$ 为**基本解矩阵**（fundamental matrix）。取初值 $\boldsymbol{x}_i(t_0)=\boldsymbol{e}_i$（$\boldsymbol{e}_i$ 为标准基向量）得到的 $n$ 个解在 $t_0$ 处线性无关，故基本解矩阵存在。

!!! abstract "定理 1.1（齐次解空间的结构）"
    设 $X(t)$ 是 $\boldsymbol{x}'=P(t)\boldsymbol{x}$ 的基本解矩阵，$t_0\in I$。则齐次方程的通解为 $\boldsymbol{x}(t)=X(t)\boldsymbol{c}$（$\boldsymbol{c}\in\mathbb{R}^n$），且 $\boldsymbol{c}=X(t_0)^{-1}\boldsymbol{x}(t_0)$ 由解唯一确定。

??? note "证明"
    **要证**：任一解可写成 $X(t)\boldsymbol{c}$，且系数 $\boldsymbol{c}$ 唯一。

    **已知**：$X(t)$ 的列满足 $\boldsymbol{x}_i'=P(t)\boldsymbol{x}_i$，$\det X(t_0)\ne0$；$P$ 连续，故给定初值的解唯一。

    **第一步（线性组合仍是解）**：若 $\boldsymbol{x}=X\boldsymbol{c}=\sum_ic_i\boldsymbol{x}_i$，则 $\boldsymbol{x}'=\sum_ic_iP\boldsymbol{x}_i=P\boldsymbol{x}$。

    **第二步（张成全部解）**：设 $\boldsymbol{x}$ 是任一解，令 $\boldsymbol{c}=X(t_0)^{-1}\boldsymbol{x}(t_0)$，$\boldsymbol{y}=X\boldsymbol{c}$。则 $\boldsymbol{y}$ 是解且 $\boldsymbol{y}(t_0)=X(t_0)\boldsymbol{c}=\boldsymbol{x}(t_0)$，由唯一性得 $\boldsymbol{x}=\boldsymbol{y}$。

    **第三步（系数唯一）**：若 $X(t_0)\boldsymbol{c}=X(t_0)\boldsymbol{d}$，则 $X(t_0)(\boldsymbol{c}-\boldsymbol{d})=\boldsymbol{0}$，由 $\det X(t_0)\ne0$ 得 $\boldsymbol{c}=\boldsymbol{d}$。

    **结论**：齐次方程的解集是 $n$ 维向量空间，$X(t)$ 的列构成一组基。$\square$

## 2. 常系数系统的特征值法

设 $\boldsymbol{x}'=A\boldsymbol{x}$，$A$ 为 $n\times n$ 实常矩阵，$I$ 为单位矩阵。尝试 $\boldsymbol{x}=\boldsymbol{v}\mathrm{e}^{\lambda t}$（$\boldsymbol{v}$ 为常向量），代入并约去 $\mathrm{e}^{\lambda t}$ 得 $A\boldsymbol{v}=\lambda\boldsymbol{v}$；满足该式的 $\lambda$ 称为 $A$ 的**特征值**（eigenvalue），非零向量 $\boldsymbol{v}$ 称为对应的**特征向量**（eigenvector）。每个特征对给出一个解，问题归结为凑出 $n$ 个线性无关解。

!!! abstract "定理 2.1（互异实特征值）"
    设 $A$ 为 $n\times n$ 实矩阵，有 $n$ 个互不相同的实特征值 $\lambda_1,\dots,\lambda_n$，对应的特征向量为 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_n$。则 $\boldsymbol{x}'=A\boldsymbol{x}$ 的通解为

    $$\boldsymbol{x}(t)=c_1\boldsymbol{v}_1\mathrm{e}^{\lambda_1t}+\cdots+c_n\boldsymbol{v}_n\mathrm{e}^{\lambda_nt}.$$

??? note "证明"
    **要证**：$\boldsymbol{v}_i\mathrm{e}^{\lambda_it}$（$i=1,\dots,n$）线性无关，因而由定理 1.1 给出通解。

    **已知**：$A\boldsymbol{v}_i=\lambda_i\boldsymbol{v}_i$，特征值互异，故 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_n$ 线性无关。

    **第一步（验证是解）**：$(\boldsymbol{v}_i\mathrm{e}^{\lambda_it})'=\lambda_i\boldsymbol{v}_i\mathrm{e}^{\lambda_it}=A(\boldsymbol{v}_i\mathrm{e}^{\lambda_it})$。

    **第二步（一点处证无关）**：若 $\sum_ic_i\boldsymbol{v}_i\mathrm{e}^{\lambda_it}=\boldsymbol{0}$ 对一切 $t$ 成立，令 $t=0$ 得 $\sum_ic_i\boldsymbol{v}_i=\boldsymbol{0}$，由特征向量线性无关得 $c_1=\cdots=c_n=0$。

    **结论**：这 $n$ 个解线性无关，由定理 1.1 张成全部解。$\square$

!!! abstract "定理 2.2（复特征值给出的实解）"
    设 $A$ 为实矩阵，$\lambda=a+\mathrm{i}b$（$b\ne0$）是其特征值，$\boldsymbol{v}=\boldsymbol{p}+\mathrm{i}\boldsymbol{q}$ 是对应的复特征向量，其中 $\boldsymbol{p},\boldsymbol{q}\in\mathbb{R}^n$。则

    $$\boldsymbol{x}_1(t)=\mathrm{e}^{at}\bigl(\boldsymbol{p}\cos bt-\boldsymbol{q}\sin bt\bigr),\qquad \boldsymbol{x}_2(t)=\mathrm{e}^{at}\bigl(\boldsymbol{p}\sin bt+\boldsymbol{q}\cos bt\bigr)$$

    是 $\boldsymbol{x}'=A\boldsymbol{x}$ 的两个线性无关实解。

??? note "证明"
    **要证**：$\boldsymbol{x}_1,\boldsymbol{x}_2$ 是实值解，且 $\boldsymbol{x}_1(0)=\boldsymbol{p}$、$\boldsymbol{x}_2(0)=\boldsymbol{q}$ 线性无关。

    **已知**：$A$ 实，$A\boldsymbol{v}=\lambda\boldsymbol{v}$，取共轭得 $A\overline{\boldsymbol{v}}=\overline{\lambda}\overline{\boldsymbol{v}}$。

    **第一步（取实部虚部）**：$\boldsymbol{v}\mathrm{e}^{\lambda t}$ 与 $\overline{\boldsymbol{v}}\mathrm{e}^{\overline{\lambda}t}$ 都是解；实系数方程组对解取实部、虚部仍得解，由 Euler 公式展开即得 $\boldsymbol{x}_1,\boldsymbol{x}_2$。

    **第二步（$\boldsymbol{p},\boldsymbol{q}$ 线性无关）**：若 $\boldsymbol{q}=c\boldsymbol{p}$（$c\in\mathbb{R}$），则 $\boldsymbol{v}=(1+\mathrm{i}c)\boldsymbol{p}$，由 $A\boldsymbol{v}=\lambda\boldsymbol{v}$ 得 $A\boldsymbol{p}=\lambda\boldsymbol{p}$；$A\boldsymbol{p}$ 与 $\boldsymbol{p}$ 为实向量且 $\boldsymbol{p}\ne\boldsymbol{0}$，故 $\lambda$ 为实数，与 $b\ne0$ 矛盾。若 $\boldsymbol{p}=\boldsymbol{0}$，则 $\boldsymbol{v}=\mathrm{i}\boldsymbol{q}$，同理由 $A\boldsymbol{q}=\lambda\boldsymbol{q}$ 得 $\lambda$ 为实数，矛盾。故 $\boldsymbol{p},\boldsymbol{q}$ 线性无关。

    **结论**：在 $t=0$ 处取值知 $\boldsymbol{x}_1,\boldsymbol{x}_2$ 线性无关；实部 $a$ 控制增长或衰减，虚部 $b$ 控制振荡频率。$\square$

## 3. 重特征值与亏损情形

定理 2.1 要求特征值互异；重根时特征向量可能凑不满 $n$ 个。例如 $A=\begin{pmatrix}3&1\\0&3\end{pmatrix}$ 只有特征值 $3$，特征向量只有 $(1,0)^T$ 一个方向，仅用 $\boldsymbol{v}\mathrm{e}^{\lambda t}$ 无法张成平面，这时需要广义特征向量（generalized eigenvector）。

!!! abstract "定义 3.1（代数重数与几何重数）"
    设 $\lambda_0$ 是特征方程（characteristic equation）$\det(\lambda I-A)=0$ 的 $m$ 重根，称 $m$ 为 $\lambda_0$ 的**代数重数**（algebraic multiplicity）；$\lambda_0$ 对应的线性无关特征向量的最大个数 $g$ 称为**几何重数**（geometric multiplicity）。当 $g<m$ 时称 $A$ 为**亏损**（defective）矩阵。

!!! abstract "定理 3.1（广义特征向量给出的解）"
    设 $A$ 为 $n\times n$ 实矩阵，$\lambda$ 是 $A$ 的二重特征值且几何重数为 $1$，$\boldsymbol{v}_1$ 是对应的特征向量。取 $\boldsymbol{v}_2$ 满足 $(A-\lambda I)\boldsymbol{v}_2=\boldsymbol{v}_1$，则

    $$\boldsymbol{x}_1(t)=\boldsymbol{v}_1\mathrm{e}^{\lambda t},\qquad \boldsymbol{x}_2(t)=(\boldsymbol{v}_2+\boldsymbol{v}_1t)\mathrm{e}^{\lambda t}$$

    是 $\boldsymbol{x}'=A\boldsymbol{x}$ 的两个线性无关解。

??? note "证明"
    **要证**：$\boldsymbol{x}_1,\boldsymbol{x}_2$ 满足方程，且在 $t=0$ 处线性无关。

    **已知**：$A\boldsymbol{v}_1=\lambda\boldsymbol{v}_1$，$(A-\lambda I)\boldsymbol{v}_2=\boldsymbol{v}_1$，$\boldsymbol{v}_1\ne\boldsymbol{0}$。

    **第一步（均为解）**：$\boldsymbol{x}_1'=A\boldsymbol{x}_1$；又 $A\boldsymbol{v}_2=\lambda\boldsymbol{v}_2+\boldsymbol{v}_1$，故

    $$\boldsymbol{x}_2'=\bigl(\lambda\boldsymbol{v}_2+\boldsymbol{v}_1+\lambda\boldsymbol{v}_1t\bigr)\mathrm{e}^{\lambda t}=A(\boldsymbol{v}_2+\boldsymbol{v}_1t)\mathrm{e}^{\lambda t}=A\boldsymbol{x}_2.$$

    **第二步（线性无关）**：$\boldsymbol{x}_1(0)=\boldsymbol{v}_1$，$\boldsymbol{x}_2(0)=\boldsymbol{v}_2$。若 $\boldsymbol{v}_2=c\boldsymbol{v}_1$，则 $(A-\lambda I)\boldsymbol{v}_2=\boldsymbol{0}$，与 $(A-\lambda I)\boldsymbol{v}_2=\boldsymbol{v}_1\ne\boldsymbol{0}$ 矛盾，故 $\boldsymbol{v}_1,\boldsymbol{v}_2$ 线性无关。

    **结论**：广义特征向量补足第二个解。$\square$

当二重特征值的几何重数为 $2$ 时，它已给出两个独立解，无需广义特征向量；对 $2\times2$ 矩阵此时 $A=\lambda I$，通解为 $\boldsymbol{x}=\mathrm{e}^{\lambda t}\boldsymbol{c}$。更高重数的亏损矩阵沿广义特征向量链 $\boldsymbol{v}_1,\dots,\boldsymbol{v}_m$（$(A-\lambda I)\boldsymbol{v}_j=\boldsymbol{v}_{j-1}$）补足解，构造原则相同；对 $2\times2$ 矩阵，定理 3.1 已穷尽亏损情形。若在亏损时仍只写 $\boldsymbol{v}_1\mathrm{e}^{\lambda t}$，就会漏掉含 $t$ 的这一支，通解少一维。

## 4. 矩阵指数

特征向量法要按特征值类型分类；对常系数系统还有一条统一的路线：把标量指数 $\mathrm{e}^{at}$ 的 Taylor 级数推广到矩阵。本节定义矩阵指数，证明它给出基本解矩阵，并给出对角化与幂零两类显式计算。

!!! abstract "定义 4.1（矩阵指数）"
    对 $n\times n$ 实矩阵 $A$，定义

    $$\mathrm{e}^{A}=\sum_{k=0}^{\infty}\frac{A^{k}}{k!}=I+A+\frac{1}{2!}A^{2}+\cdots.$$

    由 $\|A^k/k!\|\le\|A\|^k/k!$ 及 $\sum_k\|A\|^k/k!=\mathrm{e}^{\|A\|}<\infty$，该级数对任一矩阵范数绝对收敛；称 $\mathrm{e}^A$ 为**矩阵指数**（matrix exponential）。

!!! abstract "定理 4.1（矩阵指数给出基本解矩阵）"
    设 $A$ 为 $n\times n$ 实常矩阵。则 $\frac{\mathrm{d}}{\mathrm{d}t}\mathrm{e}^{tA}=A\mathrm{e}^{tA}=\mathrm{e}^{tA}A$，$\mathrm{e}^{tA}$ 是 $\boldsymbol{x}'=A\boldsymbol{x}$ 的基本解矩阵；初值问题 $\boldsymbol{x}(0)=\boldsymbol{b}$ 的解为 $\boldsymbol{x}(t)=\mathrm{e}^{tA}\boldsymbol{b}$。

??? note "证明"
    **要证**：$\mathrm{e}^{tA}$ 可导且导数为 $A\mathrm{e}^{tA}$，它可逆，且列构成基本解矩阵。

    **已知**：$A$ 为常矩阵，矩阵范数满足 $\|AB\|\le\|A\|\|B\|$，初值问题的解唯一。

    **第一步（逐项求导）**：在 $|t|\le R$ 上 $\|t^kA^k/k!\|\le(R\|A\|)^k/k!$，原级数与求导后的级数都一致收敛，故

    $$\frac{\mathrm{d}}{\mathrm{d}t}\mathrm{e}^{tA}=\sum_{k=1}^{\infty}\frac{kt^{k-1}A^{k}}{k!}=A\sum_{k=1}^{\infty}\frac{t^{k-1}A^{k-1}}{(k-1)!}=A\mathrm{e}^{tA};$$

    又 $A$ 与各 $A^k$ 可交换，故也等于 $\mathrm{e}^{tA}A$。

    **第二步（可逆与初值问题）**：$\mathrm{e}^{tA}$ 的列都是解。若 $\mathrm{e}^{t_1A}\boldsymbol{c}=\boldsymbol{0}$ 且 $\boldsymbol{c}\ne\boldsymbol{0}$，则解 $\boldsymbol{y}(t)=\mathrm{e}^{tA}\boldsymbol{c}$ 满足 $\boldsymbol{y}(t_1)=\boldsymbol{0}$，由唯一性得 $\boldsymbol{y}\equiv\boldsymbol{0}$，与 $\boldsymbol{y}(0)=\boldsymbol{c}\ne\boldsymbol{0}$ 矛盾，故 $\mathrm{e}^{tA}$ 可逆，其列为基本解矩阵。取 $\boldsymbol{x}(t)=\mathrm{e}^{tA}\boldsymbol{b}$ 即得初值解。

    **结论**：$\mathrm{e}^{tA}$ 可逆且为基本解矩阵，初值问题一步写出。$\square$

!!! abstract "定理 4.2（矩阵指数的两类显式计算）"
    若 $A=E\Lambda E^{-1}$，$E$ 可逆，$\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$，则

    $$\mathrm{e}^{tA}=E\operatorname{diag}\left(\mathrm{e}^{\lambda_1t},\dots,\mathrm{e}^{\lambda_nt}\right)E^{-1}.$$

    若 $A=\lambda I+B$ 且 $B^{2}=0$，则

    $$\mathrm{e}^{tA}=\mathrm{e}^{\lambda t}(I+tB).$$

??? note "推导"
    **目标**：把 $\mathrm{e}^{tA}$ 化为容易计算的初等函数矩阵。

    **已知**：$A=E\Lambda E^{-1}$ 或 $A=\lambda I+B$（$B^2=0$）；由级数逐项验证，若 $E$ 可逆则 $\mathrm{e}^{EAE^{-1}}=E\mathrm{e}^{A}E^{-1}$，且可交换矩阵满足 $\mathrm{e}^{A+B}=\mathrm{e}^{A}\mathrm{e}^{B}$。

    **第一步（对角情形）**：$\Lambda^k=\operatorname{diag}(\lambda_1^k,\dots,\lambda_n^k)$，故 $\mathrm{e}^{t\Lambda}=\operatorname{diag}(\mathrm{e}^{\lambda_1t},\dots,\mathrm{e}^{\lambda_nt})$，再由相似变换公式得 $\mathrm{e}^{tA}=E\mathrm{e}^{t\Lambda}E^{-1}$。

    **第二步（幂零情形）**：$\lambda tI$ 与 $tB$ 可交换，故 $\mathrm{e}^{tA}=\mathrm{e}^{\lambda tI}\mathrm{e}^{tB}=\mathrm{e}^{\lambda t}(I+tB)$，其中 $B^2=0$ 使 $\mathrm{e}^{tB}$ 的级数从二次项起全部为零。

    **结论**：对角化与幂零分解分别给出两类显式算法。$\square$

## 5. 相平面与稳定性

对右端不显含 $t$ 的二维系统，不必求出解，仅凭特征值就能判断长期行为。本节限于常系数线性系统 $\boldsymbol{x}'=A\boldsymbol{x}$，用迹与行列式把平衡点分类。

!!! abstract "定义 5.1（相平面、轨线与平衡点）"
    右端不显含 $t$ 的方程组 $\boldsymbol{x}'=\boldsymbol{f}(\boldsymbol{x})$ 称为**自治系统**（autonomous system）。以 $(x_1,x_2)$ 为坐标的平面称为**相平面**（phase plane）；解曲线 $\{\boldsymbol{x}(t):t\in I\}$ 称为**轨线**（trajectory），全体轨线与方向场（direction field）构成的图形称为**相图**（phase portrait）。满足 $\boldsymbol{f}(\boldsymbol{x}_*)=\boldsymbol{0}$ 的点 $\boldsymbol{x}_*$ 称为**平衡点**（equilibrium）。

!!! abstract "定义 5.2（稳定性）"
    对系统 $\boldsymbol{x}'=\boldsymbol{f}(\boldsymbol{x})$ 的平衡点 $\boldsymbol{x}_*$，称它**稳定**（stable），若对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $\|\boldsymbol{x}(0)-\boldsymbol{x}_*\|<\delta$ 蕴含 $\|\boldsymbol{x}(t)-\boldsymbol{x}_*\|<\varepsilon$ 对一切 $t\ge0$ 成立；若还满足 $\lim_{t\to\infty}\boldsymbol{x}(t)=\boldsymbol{x}_*$，则称**渐近稳定**（asymptotically stable）；稳定但不渐近稳定时只称稳定；若不满足上述条件，则称**不稳定**（unstable）。这里 $\|\cdot\|$ 为 $\mathbb{R}^2$ 上的 Euclidean 范数。

!!! abstract "定理 5.1（迹—行列式判据）"
    设 $A\in\mathbb{R}^{2\times2}$，$T=\operatorname{tr}A$，$D=\det A\ne0$。则原点是唯一平衡点，其类型与稳定性如下表；当 $D>0$ 时，$T^2\ge4D$ 给出实特征值的汇点或源点，$T^2<4D$ 时 $T\ne0$ 为螺旋汇或螺旋源、$T=0$ 为中心。

    | 条件 | 平衡点类型 | 稳定性 |
    | :--- | :--- | :--- |
    | $D<0$ | 鞍点（saddle） | 不稳定 |
    | $D>0,\ T<0$ | 汇点（sink）或螺旋汇（spiral sink） | 渐近稳定 |
    | $D>0,\ T=0$ | 中心（center） | 稳定，非渐近稳定 |
    | $D>0,\ T>0$ | 源点（source）或螺旋源（spiral source） | 不稳定 |

??? note "证明"
    **要证**：特征值实部的符号与 $T,D$ 的关系给出表中四类判据。

    **已知**：$A$ 为 $2\times2$ 实矩阵，$T=\operatorname{tr}A$，$D=\det A\ne0$；特征方程为 $\det(\lambda I-A)=\lambda^2-T\lambda+D=0$；定理 2.1、2.2 与 3.1 已给出各特征值情形的解。

    **第一步（根与系数）**：特征方程的两根为

    $$\lambda_{1,2}=\frac{T\pm\sqrt{T^2-4D}}{2},\qquad \lambda_1+\lambda_2=T,\quad \lambda_1\lambda_2=D.$$

    **第二步（$D<0$）**：两根之积为负，故一正一负。由定理 2.1，正根方向的解随时间无限增长，负根方向的解趋于原点，故为鞍点，不稳定。

    **第三步（$D>0$）**：两根同号或为共轭复根。当 $T^2\ge4D$ 时两根为实数且符号与 $T$ 相同；当 $T^2<4D$ 时两根为 $a\pm\mathrm{i}b$，$a=T/2$。因此两根实部均为负当且仅当 $T<0$，实部均为正当且仅当 $T>0$，实部均为零当且仅当 $T=0$。

    **第四步（回到稳定性）**：实部为负时，定理 2.1、2.2、3.1 以及 $A=\lambda I$ 的情形给出的解含因子 $\mathrm{e}^{\lambda t}$ 或 $\mathrm{e}^{at}$（亏损重特征值时多一个 $t$ 的多项式因子），所有解指数衰减到零，故渐近稳定；实部为正时沿对应特征方向的解不趋于零，故不稳定；实部为零时两根为纯虚根，解为周期轨线，有界但不趋于零，是中心。

    **结论**：四类判据给出平衡点类型与稳定性，且只需计算 $T$ 与 $D$ 两个数。$\square$

当 $D>0$ 且 $T\ne0$ 时，$T^2-4D$ 的符号区分结点（node）与焦点（focus）；$T^2=4D$ 且亏损时为退化结点（degenerate node），轨线沿唯一特征方向进出原点，稳定性仍由 $T$ 的符号决定。若去掉 $D\ne0$，原点不再是孤立平衡点：例如 $A=\operatorname{diag}(1,0)$ 时整条 $x_2$ 轴都是平衡点，上述判据失效。

## 例题

!!! example "例 6.1（亏损系统：矩阵指数与初值问题）"
    解初值问题 $\boldsymbol{x}'=\begin{pmatrix}3&1\\0&3\end{pmatrix}\boldsymbol{x}$，$\boldsymbol{x}(0)=\begin{pmatrix}1\\2\end{pmatrix}$。

??? note "解答"
    **解**：记 $A=3I+B$，$B=\begin{pmatrix}0&1\\0&0\end{pmatrix}$，则 $B^2=0$。由定理 4.2，

    $$\mathrm{e}^{tA}=\mathrm{e}^{3t}(I+tB)=\mathrm{e}^{3t}\begin{pmatrix}1&t\\0&1\end{pmatrix}.$$

    于是

    $$\boldsymbol{x}(t)=\mathrm{e}^{tA}\begin{pmatrix}1\\2\end{pmatrix}=\mathrm{e}^{3t}\begin{pmatrix}1+2t\\2\end{pmatrix}.$$

    检验：$\boldsymbol{x}(0)=(1,2)^T$，且 $x_1'=\mathrm{e}^{3t}(5+6t)=3x_1+x_2$，$x_2'=6\mathrm{e}^{3t}=3x_2$。$\square$

!!! example "例 6.2（迹—行列式判据：相图分类）"
    判定下列矩阵对应平衡点的类型与稳定性：$A_1=\begin{pmatrix}0&1\\-4&0\end{pmatrix}$，$A_2=\begin{pmatrix}1&1\\0&2\end{pmatrix}$，$A_3=\begin{pmatrix}-1&-1\\4&-1\end{pmatrix}$。

??? note "解答"
    **解**：$A_1$：$T=0$，$D=4>0$，特征值为 $\pm2\mathrm{i}$，由定理 5.1 为中心，稳定但非渐近稳定。

    $A_2$：$T=3$，$D=2>0$，特征值为 $1,2$，由定理 5.1 为源点，不稳定。

    $A_3$：$T=-2$，$D=5>0$，$T^2-4D=-16<0$，特征值为 $-1\pm2\mathrm{i}$，为螺旋汇，渐近稳定。$\square$

## 习题

1. 将 $y'''=2y''-y'$ 化为一阶方程组，写出系数矩阵并求其特征值。
2. 求 $\boldsymbol{x}'=\begin{pmatrix}-2&1\\0&-2\end{pmatrix}\boldsymbol{x}$ 的通解。

??? note "习题答案"
    **1.** 取 $u_1=y$，$u_2=y'$，$u_3=y''$，则

    $$\boldsymbol{u}'=\begin{pmatrix}0&1&0\\0&0&1\\0&-1&2\end{pmatrix}\boldsymbol{u},$$

    系数矩阵的特征方程为 $\lambda(\lambda-1)^2=0$，特征值为 $0,1,1$。

    **2.** $A$ 的特征值为 $-2$（二重），特征向量可取 $\boldsymbol{v}_1=(1,0)^T$；解 $(A+2I)\boldsymbol{v}_2=\boldsymbol{v}_1$ 得 $\boldsymbol{v}_2=(0,1)^T$。由定理 3.1，通解为

    $$\boldsymbol{x}=c_1\begin{pmatrix}1\\0\end{pmatrix}\mathrm{e}^{-2t}+c_2\left[\begin{pmatrix}0\\1\end{pmatrix}+\begin{pmatrix}1\\0\end{pmatrix}t\right]\mathrm{e}^{-2t}.$$

## 相关页面

- 先修：[一阶方程](ode-first-order.md) 与 [高阶线性方程](ode-higher-order.md) 给出本页的线性结构；矩阵工具见[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md) 与 [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。
- 后续：[解的存在唯一性](ode-existence.md) 与 [稳定性与相平面](ode-stability.md) 给出理论依据，[常微分方程数值解](../numerical-analysis/ode.md) 与 [拉普拉斯变换](../math-physics/laplace-transform.md) 分别承接数值与变换方法。
- 交叉与目录：[Fourier 级数与偏微分方程](ode-fourier-pde.md) 与 [分离变量法](../math-physics/separation.md) 用一阶方程组处理振动与边值问题；本区目录是[常微分方程](index.md)。
