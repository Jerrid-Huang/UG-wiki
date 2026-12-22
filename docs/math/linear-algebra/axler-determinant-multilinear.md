# 多线性形式、交错形式与置换

本页把线性映射的一个输入位置放宽到两个与多个：双线性形式由矩阵完全刻画，对称双线性形式总能在适当基下对角化；加上交错性后，置换的符号迫使交错 $n$-线性形式的空间只剩一维。这一维性正是下一子页定义行列式的依据。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、命题 3.1）、[线性映射与矩阵](axler-linear-maps.md)（线性泛函、矩阵表示）。后续：[行列式的定义与性质](axler-determinant-definition.md)用定理 4.2 定义行列式，[体积、可逆性与特征多项式](axler-determinant-volume.md)再把行列式用于可逆性与体积。

## 1. 双线性形式与矩阵

本页固定 $\mathbb{F}=\mathbb{R}$ 或 $\mathbb{C}$，$V$ 为 $\mathbb{F}$ 上的有限维非零向量空间。双线性形式对两个位置分别线性，因而由它在基向量对上的取值完全决定。

!!! abstract "定义 1.1（双线性形式）"
    设 $V$ 是 $\mathbb{F}$ 上的有限维非零向量空间。函数 $\beta:V\times V\to\mathbb{F}$ 称为 $V$ 上的**双线性形式**（bilinear form），若对每个 $u\in V$，$v\mapsto\beta(v,u)$ 与 $v\mapsto\beta(u,v)$ 都是 $V$ 上的线性泛函。全体记作 $V^{(2)}$，按函数的加法与标量乘法构成向量空间。

实内积空间上的 $\langle u,w\rangle$ 是双线性形式；复内积空间则不是，因为第二个位置会取出共轭。

!!! abstract "定义 1.2（双线性形式的矩阵）"
    设 $\beta\in V^{(2)}$，$e_1,\dots,e_n$ 是 $V$ 的基。$\beta$ 关于这组基的**矩阵**为 $\mathcal{M}(\beta)_{j,k}=\beta(e_j,e_k)$，$j,k=1,\dots,n$。记 $\mathbb{F}^{n,n}$ 为 $\mathbb{F}$ 上 $n\times n$ 矩阵的全体。

!!! abstract "定理 1.1（$\dim V^{(2)}=(\dim V)^2$）"
    设 $\dim V=n$，则 $\beta\mapsto\mathcal{M}(\beta)$ 是从 $V^{(2)}$ 到 $\mathbb{F}^{n,n}$ 的同构，特别地 $\dim V^{(2)}=n^2$。

??? note "证明"
    **要证**：$\beta\mapsto\mathcal{M}(\beta)$ 是线性双射。

    **已知**：定义 1.1、定义 1.2；$\dim\mathbb{F}^{n,n}=n^2$。

    **第一步（线性）**：$(\beta_1+c\beta_2)(e_j,e_k)=\beta_1(e_j,e_k)+c\beta_2(e_j,e_k)$，故矩阵映射保持加法与标量乘法。

    **第二步（单射）**：若 $\mathcal{M}(\beta)=0$，对 $u=\sum_jx_je_j$、$w=\sum_ky_ke_k$ 用双线性性得 $\beta(u,w)=\sum_{j,k}x_jy_k\beta(e_j,e_k)=0$，故 $\beta=0$。

    **第三步（满射）**：给定 $A\in\mathbb{F}^{n,n}$，定义 $\beta_A(u,w)=\sum_{j,k}A_{j,k}x_jy_k$，则 $\beta_A\in V^{(2)}$ 且 $\beta_A(e_j,e_k)=A_{j,k}$。

    **结论**：两个方向互逆，故为同构，$\dim V^{(2)}=\dim\mathbb{F}^{n,n}=n^2$。$\square$

换基时矩阵按 $A=P^{\mathrm T}BP$ 变化：$P$ 为旧基到新基的过渡矩阵，$B$、$A$ 分别为旧、新基下的矩阵；转置来自两个位置都参与变换。

## 2. 对称双线性形式

!!! abstract "定义 2.1（对称双线性形式）"
    设 $\beta\in V^{(2)}$。若对一切 $u,w\in V$ 有 $\beta(u,w)=\beta(w,u)$，则称 $\beta$ 是**对称**的，全体记作 $V^{(2)}_{\mathrm{sym}}$。方阵 $A$ 称为对称矩阵，若 $A=A^{\mathrm T}$。

对称双线性形式与二次型 $q(v)=\beta(v,v)$ 由极化恒等式

$$2\beta(u,w)=q(u+w)-q(u)-q(w)$$

互定；本页取 $\mathbb{F}=\mathbb{R}$ 或 $\mathbb{C}$，故 $2$ 可逆。

!!! abstract "定理 2.1（对称双线性形式的矩阵刻画）"
    设 $\beta\in V^{(2)}$。下列条件等价：(a) $\beta$ 对称；(b) $\beta$ 关于 $V$ 的每组基的矩阵都对称；(c) $\beta$ 关于某组基的矩阵对称；(d) $\beta$ 关于某组基的矩阵是对角矩阵。

??? note "证明"
    **要证**：四条条件等价。

    **已知**：定义 1.2、定义 2.1；极化恒等式。

    **第一步（(a)$\Rightarrow$(b)$\Rightarrow$(c)）**：$\beta$ 对称时 $\mathcal{M}(\beta)_{j,k}=\beta(e_j,e_k)=\beta(e_k,e_j)=\mathcal{M}(\beta)_{k,j}$，故对每组基都对称；全称推出存在，(b)$\Rightarrow$(c) 显然。

    **第二步（(c)$\Rightarrow$(a)）**：设某组基下矩阵对称。把 $u=\sum_ja_je_j$、$w=\sum_kb_ke_k$ 代入得 $\beta(u,w)=\sum_{j,k}a_jb_k\mathcal{M}(\beta)_{j,k}$，交换求和指标并用矩阵对称得 $\beta(w,u)=\beta(u,w)$。

    **第三步（(d)$\Rightarrow$(c)）**：对角矩阵满足 $A_{j,k}=A_{k,j}$，故对称。

    **第四步（(a)$\Rightarrow$(d)，对 $n=\dim V$ 归纳）**：$n=1$ 时任意 $1\times1$ 矩阵都是对角矩阵。设 $n>1$ 且结论对 $n-1$ 维成立。若 $\beta=0$，零矩阵已经是对角矩阵；否则由极化恒等式存在 $v$ 使 $\beta(v,v)\ne0$。令 $U=\{u\in V:\beta(u,v)=0\}$，它是非零线性泛函 $u\mapsto\beta(u,v)$ 的零空间，由[线性映射与矩阵](axler-linear-maps.md)的定理 3.1（秩–零化度定理）得 $\dim U=n-1$；由归纳假设，$\beta$ 在 $U$ 的某组基 $e_1,\dots,e_{n-1}$ 下对角。又 $v\notin U$，故 $e_1,\dots,e_{n-1},v$ 是 $V$ 的基，并由对称性有 $\beta(e_k,v)=0$。

    **结论**：在这组基下 $\beta$ 的矩阵为对角矩阵，四条条件等价。$\square$

注意上述归纳对 $\mathbb{R}$ 与 $\mathbb{C}$ 都成立，不需要正定性或大小关系：对称双线性形式总能对角化，这与算子未必可对角化不同。

## 3. 多线性形式与交错形式

!!! abstract "定义 3.1（$m$-线性形式）"
    对正整数 $m$，记 $V_m=\underbrace{V\times\cdots\times V}_{m\text{ 次}}$。函数 $\beta:V_m\to\mathbb{F}$ 称为 $V$ 上的**$m$-线性形式**（$m$-linear form），若对每个 $k\in\{1,\dots,m\}$ 与固定的 $u_1,\dots,u_m$，函数

    $$v\mapsto\beta(u_1,\dots,u_{k-1},v,u_{k+1},\dots,u_m)$$

    都是 $V$ 上的线性泛函。全体记作 $V^{(m)}$；$1$-线性形式就是线性泛函，$2$-线性形式就是双线性形式。

!!! abstract "定义 3.2（交错形式）"
    设 $\alpha\in V^{(m)}$。若只要 $v_1,\dots,v_m$ 中有两个位置上的向量相等（$v_j=v_k$，$j\ne k$）就有 $\alpha(v_1,\dots,v_m)=0$，则称 $\alpha$ 是**交错**（alternating）的，全体记作 $V^{(m)}_{\mathrm{alt}}$；它是 $V^{(m)}$ 的子空间。

交错的定义不要求 $2$ 可逆；仅「两个位置相同即取零」这一条就足以逼出符号规律。

!!! abstract "定理 3.1（交错形式在线性相关组上为零）"
    设 $\alpha\in V^{(m)}_{\mathrm{alt}}$。若 $v_1,\dots,v_m$ 线性相关，则 $\alpha(v_1,\dots,v_m)=0$。

??? note "证明"
    **要证**：线性相关时交错 $m$-线性形式取值为零。

    **已知**：[向量空间与基](axler-vector-spaces.md)的命题 3.1（线性相关引理）。

    **第一步**：由线性相关引理，某个 $v_k$ 可写成 $v_k=\sum_{j\ne k}b_jv_j$。

    **第二步**：用第 $k$ 个位置的线性性展开，$\alpha(v_1,\dots,v_m)=\sum_{j\ne k}b_j\,\alpha(v_1,\dots,v_j,\dots,v_m)$（第 $k$ 位换成 $v_j$），每项的第 $j$ 与第 $k$ 位都是 $v_j$，由交错性为 $0$。

    **结论**：$\alpha(v_1,\dots,v_m)=0$。$\square$

!!! abstract "定理 3.2（交换两个位置变号）"
    设 $\alpha\in V^{(m)}_{\mathrm{alt}}$。交换 $\alpha(v_1,\dots,v_m)$ 中任意两个位置上的向量，值乘以 $-1$。

??? note "证明"
    **要证**：$\alpha(\dots,w,\dots,v,\dots)=-\alpha(\dots,v,\dots,w,\dots)$，两个位置交换、其余位置不变。

    **已知**：$\alpha$ 是 $m$-线性的与交错的。

    **第一步**：把这两个位置上的向量都换成 $v+w$，由交错性得 $0=\alpha(\dots,v+w,\dots,v+w,\dots)$。

    **第二步**：按这两个位置展开得 $0=\alpha(v,v)+\alpha(v,w)+\alpha(w,v)+\alpha(w,w)$，首末两项为零，故 $\alpha(w,v)=-\alpha(v,w)$。

    **结论**：交换任意一对位置时值变号。$\square$

## 4. 置换、符号与交错形式的一维性

定理 3.2 说一次交换变号。下面用乱序对个数定义置换的符号，记录这种奇偶性。

!!! abstract "定义 4.1（置换与符号）"
    设 $m$ 为正整数。$(1,\dots,m)$ 的**置换**（permutation）是每个数 $1,\dots,m$ 恰好出现一次的列表 $(j_1,\dots,j_m)$，全体记作 $\mathrm{perm}_m$。其**符号**（sign）为

    $$\operatorname{sign}(j_1,\dots,j_m)=(-1)^N,$$

    其中 $N$ 是满足 $k<\ell$ 但 $k$ 出现在 $\ell$ 之后的整数对 $(k,\ell)$ 的个数。符号为 $1$ 与 $-1$ 的置换分别称为偶置换与奇置换。

!!! abstract "引理 4.1（交换改变符号，交错形式按符号重排）"
    设 $\alpha\in V^{(m)}_{\mathrm{alt}}$，$v_1,\dots,v_m\in V$。(a) 交换置换中任意两项，其符号乘以 $-1$。(b) 对每个 $(j_1,\dots,j_m)\in\mathrm{perm}_m$ 有 $\alpha(v_{j_1},\dots,v_{j_m})=\operatorname{sign}(j_1,\dots,j_m)\,\alpha(v_1,\dots,v_m)$。

??? note "证明"
    **要证**：交换改变符号；交错形式按置换重排只差符号因子。

    **已知**：定义 4.1；定理 3.2。

    **第一步（(a)）**：设交换第 $p<q$ 位两项。这两项自身的乱序状态翻转（贡献奇数）；夹在它们之间的每一项与这两项构成的乱序对数改变 $0$ 或 $\pm2$（偶数）；其余数对状态不变，故 $N$ 的奇偶性翻转。

    **第二步（(b)）**：用相邻换位把 $(j_1,\dots,j_m)$ 排成 $(1,\dots,m)$，恰需 $N$ 次。每次换位由定理 3.2 使 $\alpha$ 的值变号，故 $\alpha(v_1,\dots,v_m)=(-1)^N\alpha(v_{j_1},\dots,v_{j_m})$；由定义 4.1，$(-1)^N=\operatorname{sign}(j_1,\dots,j_m)$，移项即得 (b)。

    **结论**：(a)(b) 均成立。$\square$

!!! abstract "定理 4.1（交错 $n$-线性形式的展开公式）"
    设 $n=\dim V$，$e_1,\dots,e_n$ 是 $V$ 的基，$v_k=\sum_{j=1}^nb_{j,k}e_j$（$k=1,\dots,n$），$\alpha\in V^{(n)}_{\mathrm{alt}}$。则

    $$\alpha(v_1,\dots,v_n)=\alpha(e_1,\dots,e_n)\sum_{(j_1,\dots,j_n)\in\mathrm{perm}_n}\operatorname{sign}(j_1,\dots,j_n)\,b_{j_1,1}\cdots b_{j_n,n}.$$

??? note "证明"
    **要证**：$\alpha(v_1,\dots,v_n)$ 等于上式右端。

    **已知**：$\alpha$ 是 $n$-线性的与交错的；引理 4.1；定理 3.1。

    **第一步（展开）**：逐个代入 $v_k$，得 $\sum_{j_1,\dots,j_n}b_{j_1,1}\cdots b_{j_n,n}\,\alpha(e_{j_1},\dots,e_{j_n})$。

    **第二步（删去重指标项）**：若 $(j_1,\dots,j_n)$ 中有两个下标相同，则 $e_{j_1},\dots,e_{j_n}$ 线性相关，由定理 3.1 该项为 $0$；只剩 $\mathrm{perm}_n$ 中的置换。

    **第三步（提出符号因子）**：引理 4.1(b) 给出 $\alpha(e_{j_1},\dots,e_{j_n})=\operatorname{sign}(j_1,\dots,j_n)\,\alpha(e_1,\dots,e_n)$。

    **结论**：提出 $\alpha(e_1,\dots,e_n)$ 即得公式。$\square$

!!! abstract "定理 4.2（$\dim V^{(\dim V)}_{\mathrm{alt}}=1$）"
    设 $\dim V=n$，则 $\dim V^{(n)}_{\mathrm{alt}}=1$。

??? note "证明"
    **要证**：$V^{(n)}_{\mathrm{alt}}$ 至多一维，且含非零元素。

    **已知**：定理 3.1、定理 4.1；$\dim V=n$。

    **第一步（至多一维）**：设 $\alpha\ne0$，取 $w_1,\dots,w_n$ 使 $\alpha(w_1,\dots,w_n)\ne0$；由定理 3.1 它们线性无关，故为基，记作 $e_1,\dots,e_n$。对任意 $\alpha'$，令 $c=\alpha'(e_1,\dots,e_n)/\alpha(e_1,\dots,e_n)$；记定理 4.1 中的置换和为 $S$，则对任意 $v_1,\dots,v_n$ 有 $\alpha'(v_1,\dots,v_n)=\alpha'(e_1,\dots,e_n)S$ 与 $\alpha(v_1,\dots,v_n)=\alpha(e_1,\dots,e_n)S$，故 $\alpha'=c\alpha$。

    **第二步（非零元素存在）**：取基 $e_1,\dots,e_n$，定义坐标泛函 $\varphi_j(\sum_kx_ke_k)=x_j$，并令

    $$\alpha(v_1,\dots,v_n)=\sum_{(j_1,\dots,j_n)\in\mathrm{perm}_n}\operatorname{sign}(j_1,\dots,j_n)\,\varphi_{j_1}(v_1)\cdots\varphi_{j_n}(v_n).$$

    它对每个位置线性；若 $v_p=v_q$（$p<q$），把每个置换与交换第 $p,q$ 项后的置换配对，两项符号相反、乘积相同，故相消，$\alpha$ 交错。

    **第三步**：只有恒等置换的项非零（$\varphi_k(e_k)=1$），故 $\alpha(e_1,\dots,e_n)=1$，$\alpha\ne0$。

    **结论**：$0<\dim V^{(n)}_{\mathrm{alt}}\le1$，故等于 $1$。$\square$

!!! abstract "推论 4.1（非零交错 $n$-线性形式识别基）"
    设 $n=\dim V$，$\alpha\in V^{(n)}_{\mathrm{alt}}$ 非零。则 $e_1,\dots,e_n$ 是 $V$ 的基当且仅当 $\alpha(e_1,\dots,e_n)\ne0$。

??? note "证明"
    **要证**：取值非零恰好刻画基。

    **已知**：定理 3.1、定理 4.1、定理 4.2。

    **第一步（$\Leftarrow$）**：若 $\alpha(e_1,\dots,e_n)\ne0$，则 $e_1,\dots,e_n$ 不能线性相关（否则由定理 3.1 取值为零）；$n$ 个无关向量在 $n$ 维空间中是基。

    **第二步（$\Rightarrow$）**：设 $e_1,\dots,e_n$ 是基。因 $\alpha\ne0$，取 $v_1,\dots,v_n$ 使 $\alpha(v_1,\dots,v_n)\ne0$；由定理 4.1，$\alpha(v_1,\dots,v_n)=\alpha(e_1,\dots,e_n)S$（$S$ 为置换和），故 $\alpha(e_1,\dots,e_n)\ne0$。

    **结论**：两种情形都成立，故等价。$\square$

## 例题

!!! example "例 1（双线性形式的矩阵与对称性）"
    设 $V=\mathbb{F}^3$，$\beta((x_1,x_2,x_3),(y_1,y_2,y_3))=x_1y_2-5x_2y_3+2x_3y_1$。求 $\beta$ 关于标准基的矩阵，并判断它是否对称。

??? note "解答"
    按 $\mathcal{M}(\beta)_{j,k}=\beta(e_j,e_k)$ 算：$\beta(e_1,e_2)=1$、$\beta(e_2,e_3)=-5$、$\beta(e_3,e_1)=2$，其余为 $0$，故

    $$\mathcal{M}(\beta)=\begin{pmatrix}0&1&0\\0&0&-5\\2&0&0\end{pmatrix}.$$

    它不等于自身转置，由定理 2.1，$\beta$ 不是对称双线性形式。只看 $q(v)=\beta(v,v)=x_1x_2-5x_2x_3+2x_3x_1$ 也恢复不出 $\beta$：极化恒等式只还原其对称部分。

!!! example "例 2（置换的符号）"
    按定义 4.1 求置换 $(2,4,1,3)$ 的符号，并判断它是偶置换还是奇置换。

??? note "解答"
    逐对检查：$(1,2)$、$(1,4)$、$(3,4)$ 满足小数出现在大数之后，故 $N=3$，

    $$\operatorname{sign}(2,4,1,3)=(-1)^3=-1,$$

    它是奇置换。

## 习题

1. 证明：双线性形式 $\beta\in V^{(2)}$ 作为 $V\times V$ 上的函数是线性映射，当且仅当 $\beta=0$。
2. 设 $\dim V=n$，求对称双线性形式空间 $V^{(2)}_{\mathrm{sym}}$ 的维数。

??? note "习题答案"
    **1.** 若 $\beta$ 线性，则 $\beta(u,v)=\beta(u,0)+\beta(0,v)$；双线性性给出 $\beta(u,0)=0$ 与 $\beta(0,v)=0$，故 $\beta=0$。零形式当然线性。

    **2.** 由定理 2.1，$\beta\in V^{(2)}_{\mathrm{sym}}$ 当且仅当 $\mathcal{M}(\beta)$ 对称。保维数的同构 $\beta\mapsto\mathcal{M}(\beta)$ 把 $V^{(2)}_{\mathrm{sym}}$ 双射到 $n\times n$ 对称矩阵空间；后者由对角线上 $n$ 个位置与上方 $n(n-1)/2$ 个位置自由决定，维数为 $n+n(n-1)/2=n(n+1)/2$。

## 相关页面

- 主题入口与先修：[多线性代数与行列式](axler-determinant.md)、[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)
- 后续：[行列式的定义与性质](axler-determinant-definition.md)、[体积、可逆性与特征多项式](axler-determinant-volume.md)
- 对照、推广与应用：[双线性函数、辛形式与 Hermite 型](bilinear-forms.md)、[张量积与双线性型](roman-tensor.md)、[图矩阵与图空间](../graph/graph-matrix.md)
