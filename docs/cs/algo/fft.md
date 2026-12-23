# 多项式与快速傅里叶变换

多项式既可以按系数存放，也可以按若干个点上的取值存放：前一种表示下乘法要逐项求和，后一种表示下乘法只是逐点相乘。**快速傅里叶变换**（fast Fourier transform，FFT）利用单位复根的自相似性，把两种表示之间的转换做到 $\Theta(n\lg n)$，从而使多项式乘法降至近线性。本页按“表示 → 单位根 → 快速变换 → 逆变换 → 多项式乘法”的顺序展开，并解释求值点为什么必须取单位复根。

!!! tip "前置与后续"
    前置：[分治法](divide-conquer.md)、[递归式与主定理](recurrences.md)。
    后续：[插值法](../../math/numerical-analysis/interpolation.md)、[数论算法](topics/number-theory.md)。
    对照：[位运算技巧](topics/bit-tricks.md)。

## 1. 多项式的两种表示

两种表示之间的转换是乘法代价的全部来源。本页把输入规模取为多项式系数的个数 $n$，代价按域上的算术运算次数计。先固定次数界与插值这两个基本事实，再比较两种表示下各种运算的代价。

!!! abstract "定义 1.1（系数表示与次数界）"
    设 $\mathbb{F}$ 是一个域，$A(x)=\sum_{j=0}^{n-1}a_jx^j$（$a_j\in\mathbb{F}$），记 $\deg A$ 为 $A$ 的次数（最高非零项的次数，零多项式约定为 $-\infty$）。向量 $a=(a_0,a_1,\dots,a_{n-1})$ 称为 $A$ 的**系数表示**（coefficient representation）；若 $\deg A<n$，则称 $n$ 为 $A$ 的一个**次数界**（degree-bound）。

!!! abstract "定义 1.2（点值表示、求值与插值）"
    设 $x_0,\dots,x_{n-1}\in\mathbb{F}$ 两两不同，$A$ 的次数界为 $n$。集合 $\{(x_0,A(x_0)),\dots,(x_{n-1},A(x_{n-1}))\}$ 称为 $A$ 的一个**点值表示**（point-value representation）。由系数表示算出点值表示称为**求值**（evaluation），由点值表示还原系数表示称为**插值**（interpolation）。

次数界把“次数不超过 $n-1$”写成一个统一上界，于是所有长度为 $n$ 的系数向量都不必区分真实次数。更关键的是它带来一条刚性：

!!! abstract "定理 1.3（插值多项式的存在唯一性）"
    设 $x_0,\dots,x_{n-1}\in\mathbb{F}$ 两两不同，$y_0,\dots,y_{n-1}\in\mathbb{F}$ 任意。则存在唯一的次数界为 $n$ 的多项式 $A$，使 $A(x_k)=y_k$（$k=0,1,\dots,n-1$）。

??? note "证明"
    **要证**：线性方程组 $Va=y$ 有唯一解，其中 $V$ 是 $n\times n$ 矩阵，$V_{kj}=x_k^j$，$a$ 是系数列向量。

    **已知**：$n\times n$ 方阵可逆当且仅当其行列式非零（见[多线性代数与行列式](../../math/linear-algebra/axler-determinant.md)）；Vandermonde 行列式 $\det V=\prod_{0\le j<k\le n-1}(x_k-x_j)$。

    **第一步**：把第 $k$ 个等式 $A(x_k)=y_k$ 写成 $\sum_{j=0}^{n-1}x_k^ja_j=y_k$。第 $k$ 行恰是 $(1,x_k,x_k^2,\dots,x_k^{n-1})$，故整组等式就是 $Va=y$。

    **第二步**：由行列式公式，$\det V$ 是 $\binom{n}{2}$ 个因子 $x_k-x_j$（$j<k$）之积。各 $x_k$ 两两不同使每个因子非零，域中非零元之积非零，故 $\det V\ne0$，$V$ 可逆。

    **结论**：$a=V^{-1}y$ 是唯一解，插值多项式存在且唯一。$\square$

两种表示的运算代价如下：

| 运算 | 系数表示 | 点值表示 |
| :--- | :--- | :--- |
| 加法 | $\Theta(n)$：逐项相加 | $\Theta(n)$：同一点上的值相加 |
| 乘法 | $\Theta(n^2)$：系数逐项求和 | $\Theta(n)$：逐点相乘 |
| 表示互转 | 求值：$n$ 次 Horner，$\Theta(n^2)$ | 插值：解 $n$ 元线性方程组 |

Horner 法则把单点求值写成 $A(x_0)=a_0+x_0\bigl(a_1+x_0(\cdots+x_0a_{n-1})\bigr)$，由内向外只需 $n-1$ 次乘法与 $n-1$ 次加法。点值表示下，乘法要先处理次数界：$A,B$ 的次数界均为 $n$ 时 $\deg(AB)\le2n-2$，按定理 1.3 至少需要 $2n-1$ 个互异点，通常取 $2n$ 个，并在 $2n$ 个点上分别求值。

加法与逐点乘法都是线性时间，瓶颈在系数乘法的 $\Theta(n^2)$ 与两种表示之间的转换：一般点集的 $n$ 点求值是 $n$ 次 Horner 共 $\Theta(n^2)$，插值还要解 $n$ 元线性方程组。若求值点没有结构，求值只能逐个点做；要递归地拆分求值，求值点必须在平方后仍落在同一类点中。下一节构造这样的点集。

## 2. 单位复根与三条引理

第 1 节把难点定位在求值点的结构上。本节定义一组在乘法下封闭的点，并证明消去、折半与求和三条引理，它们分别支撑递归求值、子问题规模减半与逆变换。

!!! abstract "定义 2.1（单位复根）"
    满足 $\omega^n=1$ 的复数 $\omega$ 称为**$n$ 次单位根**（complex $n$th root of unity）。它们恰有 $n$ 个：

    $$\omega_n^k=e^{2\pi ik/n}=\cos\frac{2\pi k}{n}+i\sin\frac{2\pi k}{n},\qquad k=0,1,\dots,n-1,$$

    其中 $i$ 是虚数单位，$\omega_n=e^{2\pi i/n}$ 称为**主 $n$ 次单位根**，且 $\omega_n^j\omega_n^k=\omega_n^{(j+k)\bmod n}$ 对一切整数 $j,k$ 成立。

    后面反复用到 $\omega_n^n=1$；当 $n$ 为偶数时 $\omega_n^{n/2}=e^{\pi i}=-1$，于是 $\omega_n^{k+n/2}=-\omega_n^k$。

!!! abstract "引理 2.2（消去引理）"
    对任意整数 $n\ge1$、$k\ge0$ 与 $d\ge1$，有 $\omega_{dn}^{dk}=\omega_n^k$。

??? note "证明"
    **要证**：$\omega_{dn}^{dk}=\omega_n^k$。

    **已知**：$\omega_m=e^{2\pi i/m}$。

    **第一步**：按定义展开左边，$\omega_{dn}^{dk}=\left(e^{2\pi i/(dn)}\right)^{dk}=e^{2\pi ik/n}$。

    **结论**：右边按定义正是 $e^{2\pi ik/n}$，故两边相等。$\square$

!!! abstract "引理 2.3（折半引理）"
    设 $n>0$ 为偶数，则对 $k=0,1,\dots,n/2-1$ 有

    $$\left(\omega_n^k\right)^2=\left(\omega_n^{k+n/2}\right)^2=\omega_{n/2}^k,$$

    即 $n$ 个 $n$ 次单位根的平方恰好取遍 $n/2$ 个 $(n/2)$ 次单位根，每个取到两次。

??? note "证明"
    **要证**：两处平方都等于 $\omega_{n/2}^k$，且 $k=0,\dots,n/2-1$ 时这些平方值把全部 $(n/2)$ 次单位根各取两次。

    **已知**：消去引理（引理 2.2）与 $\omega_n^{n/2}=-1$（$n$ 为偶数）。

    **第一步**：由消去引理，$\left(\omega_n^k\right)^2=\omega_n^{2k}=\omega_{n/2}^k$；又 $\left(\omega_n^{k+n/2}\right)^2=\omega_n^{2k+n}=\omega_n^{2k}\omega_n^n=\omega_n^{2k}=\omega_{n/2}^k$。

    **第二步**：若 $0\le k<k'<n/2$ 且 $\omega_{n/2}^k=\omega_{n/2}^{k'}$，则 $\omega_{n/2}^{k'-k}=1$。但 $0<k'-k<n/2$，由 $\omega_{n/2}^t=1$ 当且仅当 $(n/2)\mid t$（$t$ 为整数）知 $\omega_{n/2}^{k'-k}\ne1$，矛盾。故 $k\mapsto\omega_{n/2}^k$ 在 $0\le k<n/2$ 上单射，$n/2$ 个值互不相同。

    **结论**：$(n/2)$ 次单位根恰有 $n/2$ 个，故这些平方值取遍它们；原像 $k$ 与 $k+n/2$ 给出同一个值，且二者穷尽全部 $n$ 个原像，所以每个值取到两次。$\square$

!!! abstract "引理 2.4（求和引理）"
    对任意整数 $n\ge1$ 与任意整数 $k$，

    $$\sum_{j=0}^{n-1}\left(\omega_n^k\right)^j=\begin{cases}n, & n\mid k,\\ 0, & n\nmid k.\end{cases}$$

??? note "证明"
    **要证**：和式在 $n\mid k$ 时等于 $n$，在 $n\nmid k$ 时等于 $0$。

    **已知**：等比求和公式 $\sum_{j=0}^{n-1}r^j=\frac{r^n-1}{r-1}$（$r\ne1$）；$e^{2\pi i\theta}=1$ 当且仅当 $\theta\in\mathbb{Z}$。

    **第一步**：若 $n\mid k$，写 $k=qn$，则 $\omega_n^k=(\omega_n^n)^q=1$，和式的 $n$ 项全为 $1$，和为 $n$。

    **第二步**：若 $n\nmid k$，令 $r=\omega_n^k$。则 $r^n=\omega_n^{kn}=1$，且 $r=1$ 会推出 $k/n\in\mathbb{Z}$，与 $n\nmid k$ 矛盾，故 $r\ne1$。由等比求和公式，和为 $\frac{r^n-1}{r-1}=0$。

    **结论**：合并两种情形即得引理。$\square$

三条引理分别把大下标单位根降到小下标、把平方后的点集规模减半、把单位根的幂和算成 $0$ 或 $n$。

## 3. 离散傅里叶变换与 FFT

第 2 节的单位根选定了求值点。把系数到这些点值的映射写下来，就得到一个具有自相似结构的线性变换；它的偶奇拆分给出快速算法。

!!! abstract "定义 3.1（离散傅里叶变换）"
    给定系数向量 $a=(a_0,\dots,a_{n-1})\in\mathbb{C}^n$，令

    $$y_k=\sum_{j=0}^{n-1}a_j\omega_n^{jk},\qquad k=0,1,\dots,n-1,$$

    则 $y=(y_0,\dots,y_{n-1})$ 称为 $a$ 的**离散傅里叶变换**（discrete Fourier transform，DFT），记 $y=\operatorname{DFT}_n(a)$。

按定义 1.2，$\operatorname{DFT}_n$ 就是把 $A(x)=\sum_ja_jx^j$ 在全部 $n$ 次单位根处的值收集起来：$y_k=A(\omega_n^k)$。直接按定义计算需要 $n^2$ 次乘法。

FFT 的观察只有一句：把系数按下标的奇偶分开，两个子多项式仍以同一套单位根为求值点，只是规模减半。

!!! abstract "定理 3.2（FFT 的偶奇分解）"
    设 $n$ 为偶数，$A(x)=\sum_{j=0}^{n-1}a_jx^j$，令

    $$A^{[0]}(x)=\sum_{j=0}^{n/2-1}a_{2j}x^j,\qquad A^{[1]}(x)=\sum_{j=0}^{n/2-1}a_{2j+1}x^j,$$

    并设 $y^{[0]}=\operatorname{DFT}_{n/2}(a_0,a_2,\dots,a_{n-2})$、$y^{[1]}=\operatorname{DFT}_{n/2}(a_1,a_3,\dots,a_{n-1})$。则 $y=\operatorname{DFT}_n(a)$ 满足

    $$y_k=y_k^{[0]}+\omega_n^ky_k^{[1]},\qquad y_{k+n/2}=y_k^{[0]}-\omega_n^ky_k^{[1]},\qquad k=0,1,\dots,n/2-1.$$

??? note "证明"
    **要证**：上述两条合并公式成立，即 $n$ 点 DFT 可由两个 $(n/2)$ 点 DFT 加 $\Theta(n)$ 次运算得到。

    **已知**：$\omega_n^{n/2}=-1$；折半引理（引理 2.3）给出 $(\omega_n^k)^2=\omega_{n/2}^k$；由定义 3.1，$y_k^{[0]}=A^{[0]}(\omega_{n/2}^k)$、$y_k^{[1]}=A^{[1]}(\omega_{n/2}^k)$。

    **第一步**：按奇偶下标拆开 $A$，$A(x)=A^{[0]}(x^2)+xA^{[1]}(x^2)$。

    **第二步**：取 $x=\omega_n^k$（$0\le k<n/2$），由 $x^2=\omega_{n/2}^k$ 得 $y_k=A(\omega_n^k)=A^{[0]}(\omega_{n/2}^k)+\omega_n^kA^{[1]}(\omega_{n/2}^k)=y_k^{[0]}+\omega_n^ky_k^{[1]}$。

    **第三步**：取 $x=\omega_n^{k+n/2}=-\omega_n^k$。此时 $x^2=\omega_n^{2k}=\omega_{n/2}^k$ 不变而 $x$ 变号，故 $y_{k+n/2}=A^{[0]}(\omega_{n/2}^k)-\omega_n^kA^{[1]}(\omega_{n/2}^k)=y_k^{[0]}-\omega_n^ky_k^{[1]}$。

    **结论**：每个 $k$ 只用一次乘法 $\omega_n^ky_k^{[1]}$ 与一次加法、一次减法即得两行输出，合并总代价 $\Theta(n)$，子问题规模减半且同型。$\square$

!!! abstract "定理 3.3（FFT 的运行时间）"
    设 $n$ 是 $2$ 的幂，则 $\operatorname{DFT}_n$ 可在 $\Theta(n\lg n)$ 时间内算出。

??? note "证明"
    **要证**：存在算法在 $\Theta(n\lg n)$ 时间内计算 $\operatorname{DFT}_n$。

    **已知**：定理 3.2 把 $n$ 点 DFT 化为两个 $(n/2)$ 点 DFT 加 $\Theta(n)$ 次合并；$n=1$ 时 $\operatorname{DFT}_1$ 只有 $a_0$，代价 $\Theta(1)$。

    **第一步**：递归计算两个子问题再合并，得 $T(n)=2T(n/2)+\Theta(n)$，$T(1)=\Theta(1)$。

    **第二步**：展开递归树。第 $j$ 层（$0\le j<\lg n$）有 $2^j$ 个规模为 $n/2^j$ 的子问题，层代价为 $\Theta(n)$；共 $\lg n$ 层，故总代价为 $\Theta(n\lg n)$。

    **结论**：$\operatorname{DFT}_n$ 的代价为 $\Theta(n\lg n)$，比按定义直接算的 $\Theta(n^2)$ 少一个 $\lg n$ 因子。$\square$

每层合并作用在一对输入 $(u,v)$ 上：$(u,v)\mapsto(u+\omega_n^kv,\;u-\omega_n^kv)$，两进两出，称为**蝶形操作**（butterfly），$\omega_n^k$ 称为**旋转因子**（twiddle factor）；正负两种形式共用一次乘法。递归调用树是一棵完全二叉树，叶子按下标的二进制反转排列；迭代实现先按位反转重排输入，再自底向上做 $\lg n$ 层蝶形。相邻层之间只依赖前一层，整个计算的电路深度为 $\Theta(\lg n)$。

## 4. 逆变换：从点值回到系数

插值是求值的逆运算。DFT 把系数向量线性地映成点值向量，下面写出这个线性变换的矩阵及其逆矩阵，并给出逆变换的代价。

!!! abstract "定理 4.1（逆 DFT 矩阵）"
    设 $\omega=\omega_n$，$n\times n$ 矩阵 $V_n$ 的 $(k,j)$ 元素为 $\omega^{jk}$，矩阵 $M$ 的 $(j,k)$ 元素为 $\omega^{-jk}/n$。则 $M=V_n^{-1}$；等价地，若 $y=V_na$，则

    $$a_j=\frac{1}{n}\sum_{k=0}^{n-1}y_k\omega_n^{-jk},\qquad j=0,1,\dots,n-1.$$

??? note "证明"
    **要证**：$V_nM=I_n$（$I_n$ 为 $n$ 阶单位矩阵），即乘积的 $(k,k')$ 元素在 $k=k'$ 时为 $1$、否则为 $0$。

    **已知**：求和引理（引理 2.4）。$V_n$ 的第 $k$ 行是 $(1,\omega^k,\dots,\omega^{(n-1)k})$，$M$ 的第 $k'$ 列是 $(1,\omega^{-k'},\dots,\omega^{-(n-1)k'})^{\mathsf T}/n$。

    **第一步**：$(V_nM)_{kk'}=\sum_{j=0}^{n-1}\omega^{jk}\cdot\frac{\omega^{-jk'}}{n}=\frac{1}{n}\sum_{j=0}^{n-1}\left(\omega^{k-k'}\right)^j$。

    **第二步**：若 $k=k'$，被求和项恒为 $1$，和为 $n$，元素为 $1$；若 $k\ne k'$，则 $0<|k-k'|\le n-1$，即 $n\nmid(k-k')$，求和引理给出 $0$。

    **结论**：$V_nM=I_n$，故 $M=V_n^{-1}$，$a=My$ 即逆变换公式。$\square$

把定义 3.1 与定理 4.1 对照，两式结构相同：把 $\omega_n$ 换成 $\omega_n^{-1}$、输入输出互换、最后除以 $n$。因此同一个 FFT 过程稍加修改即可计算 $\operatorname{DFT}_n^{-1}$，插值也只需 $\Theta(n\lg n)$：偶奇分解对 $\omega_n^{-1}$ 同样成立，合并步骤不变，只是最后每个分量除以 $n$。

## 5. 卷积与多项式乘法

系数表示下，乘积多项式的每个系数都是一族逐项求和，直接计算需要 $\Theta(n^2)$ 次乘法。借助 DFT 的点值表示，这个求和可以变成逐点乘积。本节定义这一运算并证明卷积定理。

!!! abstract "定义 5.1（卷积）"
    设 $a=(a_0,\dots,a_{n-1})$、$b=(b_0,\dots,b_{n-1})$，$A(x)=\sum_{j=0}^{n-1}a_jx^j$，$B(x)=\sum_{j=0}^{n-1}b_jx^j$。令

    $$c_k=\sum_{j=0}^{k}a_jb_{k-j},\qquad k=0,1,\dots,2n-2,$$

    其中下标越界的项按 $0$ 处理。则 $c=(c_0,\dots,c_{2n-2})$ 称为 $a$ 与 $b$ 的**卷积**（convolution），它是 $C(x)=A(x)B(x)$ 的系数向量。

按定义直接计算需要 $\Theta(n^2)$ 次乘法，这正是系数表示下多项式乘法的代价。用单位根求值后，卷积变成逐点乘法：

!!! abstract "定理 5.2（卷积定理）"
    设 $m$ 是 $2$ 的幂，$a,b$ 的长度分别为 $n_1,n_2$ 且 $n_1+n_2-1\le m$。先按定义 5.1 取卷积 $c$，再把 $a,b,c$ 都补零到长度 $m$；记 $\hat a=\operatorname{DFT}_m(a)$、$\hat b=\operatorname{DFT}_m(b)$、$\hat c=\operatorname{DFT}_m(c)$，则

    $$\hat c_k=\hat a_k\hat b_k,\qquad k=0,1,\dots,m-1,$$

    右边是逐点乘积。

??? note "证明"
    **要证**：对每个 $k=0,\dots,m-1$，$\hat c_k=\hat a_k\hat b_k$。

    **已知**：由定义 3.1，长度 $m$ 的向量 $z$ 的 DFT 第 $k$ 个分量是 $Z(\omega_m^k)$，其中 $Z(x)=\sum_jz_jx^j$；补零不改变多项式；由定义 5.1，$c$ 是 $C=AB$ 的系数向量。

    **第一步**：$a,b$ 补零后长度 $m$，对应多项式 $A,B$ 的次数界为 $m$，故 $\hat a_k=A(\omega_m^k)$、$\hat b_k=B(\omega_m^k)$。

    **第二步**：$\hat a_k\hat b_k=A(\omega_m^k)B(\omega_m^k)=C(\omega_m^k)$。由 $n_1+n_2-1\le m$ 得 $\deg C\le n_1+n_2-2<m$，而 $c$ 是 $C$ 的系数向量补零到长度 $m$，故 $C(\omega_m^k)=\hat c_k$。

    **结论**：每个 $k$ 都有 $\hat c_k=\hat a_k\hat b_k$，即逐点乘积等于卷积的 DFT。$\square$

!!! abstract "定理 5.3（多项式乘法的 $\Theta(n\lg n)$ 算法）"
    设 $A,B$ 的次数界分别为 $n_1,n_2$，$m$ 是不小于 $n_1+n_2-1$ 的 $2$ 的幂。则乘积 $C=AB$ 的系数可在 $\Theta(m\lg m)$ 时间内求出；当 $n_1=n_2=n$ 且 $n$ 是 $2$ 的幂时取 $m=2n$，时间为 $\Theta(n\lg n)$。

??? note "证明"
    **要证**：按下列四步能在 $\Theta(m\lg m)$ 时间内得到 $C$ 的系数，且输出正确。

    **已知**：定理 3.3 给出一次 $m$ 点 FFT 用时 $\Theta(m\lg m)$；定理 4.1 的逆变换公式只把 $\omega_m$ 换成 $\omega_m^{-1}$ 并除以 $m$，而偶奇分解对 $\omega_m^{-1}$ 同样成立，故逆 FFT 的递归式与定理 3.3 相同，用时 $\Theta(m\lg m)$；定理 5.2 给出逐点乘积与卷积的关系。

    **第一步**：把 $A,B$ 的系数各补零到长度 $m$。由 $m\ge n_1+n_2-1$，$A,B$ 的次数界均为 $m$，且 $\deg C\le n_1+n_2-2<m$；补零代价为 $\Theta(m)$。

    **第二步**：对两个长度为 $m$ 的系数向量各做一次 $m$ 点 FFT，得到 $A,B$ 在全部 $m$ 个 $m$ 次单位根处的值，代价 $\Theta(m\lg m)$。

    **第三步**：逐点相乘。由定理 5.2，逐点乘积的第 $k$ 个分量就是 $C$ 的 $m$ 点 DFT 的第 $k$ 个分量，代价 $\Theta(m)$。

    **第四步**：对逐点乘积做一次 $m$ 点逆 FFT；由定理 4.1 与 $\deg C<m$，还原出的正是 $C$ 的系数，代价 $\Theta(m\lg m)$。

    **结论**：总代价 $\Theta(m)+\Theta(m\lg m)+\Theta(m)+\Theta(m\lg m)=\Theta(m\lg m)$。$\square$

实际实现有两点。**长度**：若 $n_1+n_2-1$ 不是 $2$ 的幂，取 $m=2^{\lceil\lg(n_1+n_2-1)\rceil}$；因 $m<2(n_1+n_2-1)$，时间为 $\Theta(m\lg m)=O\bigl((n_1+n_2)\lg(n_1+n_2)\bigr)$。**数值**：FFT 通常用浮点数实现，系数很大时会累积舍入误差；若系数是模素数 $p$ 的整数且 $p-1$ 含有足够大的 $2$ 的幂因子，可取模 $p$ 下的单位根做**数论变换**（number-theoretic transform，NTT），全程整数运算，避免误差。

## 例题

!!! example "例 6.1（手算 4 点 DFT）"
    取 $n=4$、$\omega_4=i$，求 $a=(0,1,2,3)$ 的 $4$ 点 DFT，并用偶奇分解复核。

??? note "解答"
    按定义 3.1，$y_k=0\cdot i^{0}+1\cdot i^k+2\cdot i^{2k}+3\cdot i^{3k}$，首项为零。

    $k=0$：$1+2+3=6$。

    $k=1$：$i-2-3i=-2-2i$。

    $k=2$：$-1+2-3=-2$。

    $k=3$：$-i-2+3i=-2+2i$。

    于是 $\operatorname{DFT}_4(a)=(6,-2-2i,-2,-2+2i)$。

    复核：$a^{[0]}=(0,2)$、$a^{[1]}=(1,3)$ 的 $2$ 点 DFT 分别为 $(2,-2)$ 与 $(4,-2)$。由定理 3.2，$k=0$ 时 $y_0=2+4=6$、$y_2=2-4=-2$；$k=1$ 时 $\omega_4^1=i$，$y_1=-2+i(-2)=-2-2i$、$y_3=-2-i(-2)=-2+2i$。

!!! example "例 6.2（用 4 点 FFT 做多项式乘法）"
    用 FFT 计算 $(1+x)(1+x+x^2)$ 的系数。

??? note "解答"
    次数界分别为 $2$ 与 $3$，乘积的次数界为 $4$，取 $m=4$（$2$ 的幂且 $4\ge2+3-1$），$\omega_4=i$。补零后 $a=(1,1,0,0)$、$b=(1,1,1,0)$。

    求值：$A(1)=2$、$A(i)=1+i$、$A(-1)=0$、$A(-i)=1-i$；$B(1)=3$、$B(i)=i$、$B(-1)=1$、$B(-i)=-i$。

    逐点相乘得 $\hat c=(6,-1+i,0,-1-i)$，其分量依次对应求值点 $1,i,-1,-i$。

    插值：$c_j=\frac14\sum_k\hat c_k i^{-jk}$，逐个计算得

    $$c_0=\frac{6+(-1+i)+(-1-i)}{4}=1,\qquad c_1=\frac{6+(1+i)+(1-i)}{4}=2,$$

    $$c_2=\frac{6+(1-i)+(1+i)}{4}=2,\qquad c_3=\frac{6+(-1-i)+(-1+i)}{4}=1.$$

    故乘积为 $1+2x+2x^2+x^3$，与直接展开一致。

## 习题

1. 用求和引理计算 $\sum_{j=0}^{7}\left(\omega_8^3\right)^j$ 与 $\sum_{j=0}^{7}\left(\omega_8^8\right)^j$，并说明后者为什么不能直接用等比求和公式。
2. 证明：当 $a_0,\dots,a_{n-1}$ 全为实数时，$n$ 点 DFT 满足 $y_{n-k}=\overline{y_k}$（$k=1,\dots,n-1$），从而实际只需计算约一半输出。

??? note "习题答案"
    **1.** 前者 $n=8$、$k=3$，因 $8\nmid3$，由引理 2.4 和为 $0$。后者 $k=8$，$\omega_8^8=1$，每项都是 $1$，和为 $8$；此时等比求和公式的分母 $\omega_8^8-1=0$，公式失效，所以引理 2.4 必须把 $n\mid k$ 单独处理。

    **2.** 由 $\overline{\omega_n^k}=\omega_n^{-k}$ 与 $\overline{a_j}=a_j$ 得

    $$\overline{y_k}=\sum_{j=0}^{n-1}a_j\overline{\omega_n^{jk}}=\sum_{j=0}^{n-1}a_j\omega_n^{-jk}=\sum_{j=0}^{n-1}a_j\omega_n^{(n-k)j}=y_{n-k}\quad(k=1,\dots,n-1).$$

    故 $y_{n-k}$ 与 $y_k$ 互为共轭；独立分量只有实数 $y_0=\sum_ja_j$ 与 $k=1,\dots,\lfloor n/2\rfloor$ 的 $y_k$，共 $\lfloor n/2\rfloor+1$ 个。

## 相关页面

- 先修：[分治法](divide-conquer.md)、[递归式与主定理](recurrences.md)
- 后续：[插值法](../../math/numerical-analysis/interpolation.md)、[数论算法](topics/number-theory.md)
- 对照：[位运算技巧](topics/bit-tricks.md)
