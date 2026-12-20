# 多线性形式、交错形式与置换

本页回答「把线性映射的位置从一个放开到两个、再到多个，会得到什么样的函数」：双线性形式被一个矩阵完全刻画，对称双线性形式总能在适当基下写成对角形；而对多个位置都线性的形式一旦加上「两个输入相同则输出为零」这条交错性，就被置换的符号逼出规律，最后交错 $n$-线性形式的空间只剩一维。这一维性正是下一张子页定义行列式的全部依据。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、线性相关引理）、[线性映射与矩阵](axler-linear-maps.md)（线性泛函、矩阵表示）。后续：兄弟页[行列式的定义与性质](axler-determinant-definition.md)用本页的定理 4.2 把行列式定义成唯一的伸缩系数，[体积、可逆性与特征多项式](axler-determinant-volume.md)再把行列式用回可逆性判别、体积与谱；[张量积与双线性型](roman-tensor.md)把双线性形式推广到张量积。

## 1. 双线性形式与矩阵

线性映射只吃一个向量，双线性形式吃两个，并且对每个位置分别线性。「分别线性」比展开成八条等式省事得多，也正好是矩阵能完全刻画它的原因。

!!! abstract "定义 1.1（双线性形式）"
    设 $V$ 是 $\mathbb{F}$ 上的有限维非零向量空间。函数 $\beta:V\times V\to\mathbb{F}$ 称为 $V$ 上的**双线性形式**（bilinear form），若对每个 $u\in V$，两个单变量函数

    $$v\mapsto\beta(v,u)\qquad\text{与}\qquad v\mapsto\beta(u,v)$$

    都是 $V$ 上的线性泛函。$V$ 上双线性形式的全体记作 $V^{(2)}$，按函数的加法与标量乘法，它自身是向量空间。

实内积空间上的 $\langle u,w\rangle$ 是双线性形式；复内积空间上则不是，因为第二个位置会取出共轭。基一旦固定，双线性形式就被它在基向量对上的取值完全决定，那组取值就是矩阵。

!!! abstract "定义 1.2（双线性形式的矩阵）"
    设 $\beta\in V^{(2)}$，$e_1,\dots,e_n$ 是 $V$ 的基。$\beta$ 关于这组基的**矩阵** $\mathcal{M}(\beta)$ 是 $n\times n$ 矩阵

    $$\mathcal{M}(\beta)_{j,k}=\beta(e_j,e_k),\qquad j,k=1,\dots,n.$$

!!! abstract "定理 1.1（$\dim V^{(2)}=(\dim V)^2$）"
    设 $\dim V=n$，则 $\beta\mapsto\mathcal{M}(\beta)$ 是 $V^{(2)}$ 到 $\mathbb{F}^{n,n}$ 的同构，特别地 $\dim V^{(2)}=n^2$。

??? note "证明"
    **要证**：$\beta\mapsto\mathcal{M}(\beta)$ 是线性双射。

    **已知**：定义 1.1、定义 1.2；$\dim\mathbb{F}^{n,n}=n^2$；双线性形式对每个位置分别线性。

    **第一步（线性）**：$(\beta_1+c\beta_2)(e_j,e_k)=\beta_1(e_j,e_k)+c\,\beta_2(e_j,e_k)$ 逐项成立，故矩阵映射保持加法与标量乘法。

    **第二步（单射）**：若 $\mathcal{M}(\beta)=0$，取 $u=\sum_jx_je_j$、$w=\sum_ky_ke_k$，用两个位置上的线性性得 $\beta(u,w)=\sum_{j,k}x_jy_k\beta(e_j,e_k)=0$，故 $\beta=0$。

    **第三步（满射）**：给定 $A\in\mathbb{F}^{n,n}$，定义 $\beta_A(u,w)=\sum_{j,k}A_{j,k}x_jy_k$。固定一个位置后它是另一个位置坐标的线性式，故 $\beta_A\in V^{(2)}$，且 $\beta_A(e_j,e_k)=A_{j,k}$。

    **结论**：$\beta\mapsto\mathcal{M}(\beta)$ 与 $A\mapsto\beta_A$ 互为逆映射，故为双射，两端维数相同，$\dim V^{(2)}=n^2$。$\square$

换基时双线性形式的矩阵按 $A=C^{\mathsf T}BC$ 变化（$C$ 是新基到旧基的过渡矩阵）。这里出现的是转置而不是逆，正是「两个位置都参与变换」的痕迹；对称性也因此与基的选取无关。

## 2. 对称双线性形式

!!! abstract "定义 2.1（对称双线性形式）"
    设 $\beta\in V^{(2)}$。若对一切 $u,w\in V$ 有 $\beta(u,w)=\beta(w,u)$，则称 $\beta$ 是**对称**的，全体记作 $V^{(2)}_{\mathrm{sym}}$。方阵 $A$ 称为对称矩阵，若 $A=A^{\mathsf T}$。

对称双线性形式与二次型 $q(v)=\beta(v,v)$ 是一回事：极化恒等式

$$2\beta(u,w)=\beta(u+w,u+w)-\beta(u,u)-\beta(w,w)$$

从 $q$ 反解出 $\beta$。系数 $2$ 在 $\mathbb{F}=\mathbb{R}$ 或 $\mathbb{C}$ 时可逆，这正是把标量域限制为这两个域的原因之一：在特征为 $2$ 的域上，交错与反对称、二次型与对称双线性形式会分裂成两套互不等价的物件。

!!! abstract "定理 2.1（对称双线性形式的矩阵刻画）"
    设 $\beta\in V^{(2)}$，则下列条件等价：(a) $\beta$ 对称；(b) $\beta$ 关于 $V$ 的每组基的矩阵都对称；(c) $\beta$ 关于某组基的矩阵对称；(d) $\beta$ 关于某组基的矩阵是对角矩阵。

??? note "证明"
    **要证**：四条条件等价，其中 (a) 是内蕴条件，(b)(c)(d) 是矩阵条件。

    **已知**：定义 1.2、定义 2.1；对称矩阵的定义；每个向量都能按基展开。

    **第一步（(a)$\Rightarrow$(b)$\Rightarrow$(c)）**：$\beta$ 对称时 $\mathcal{M}(\beta)_{j,k}=\beta(e_j,e_k)=\beta(e_k,e_j)=\mathcal{M}(\beta)_{k,j}$，故关于每组基都对称；(b) 蕴涵 (c)：任取一组基，$\beta$ 关于它的矩阵都对称。

    **第二步（(c)$\Rightarrow$(a)）**：设基 $e$ 下矩阵对称，$u=\sum_ja_je_j$、$w=\sum_kb_ke_k$，则 $\beta(u,w)=\sum_{j,k}a_jb_k\mathcal{M}(\beta)_{j,k}$。交换求和指标得 $\beta(w,u)=\sum_{j,k}b_ja_k\mathcal{M}(\beta)_{j,k}=\sum_{j,k}a_jb_k\mathcal{M}(\beta)_{k,j}$，由 $\mathcal{M}(\beta)_{k,j}=\mathcal{M}(\beta)_{j,k}$ 与前一式逐项相同，故 $\beta(u,w)=\beta(w,u)$。

    **第三步（(d)$\Rightarrow$(c)）**：对角矩阵满足 $A_{j,k}=A_{k,j}$（非对角位置上 $j\neq k$ 时两边都是 $0$），故它是对称矩阵。

    **第四步（(a)$\Rightarrow$(d)，对 $n=\dim V$ 归纳）**：$n=1$ 时任何 $1\times1$ 矩阵都是对角阵。设 $n>1$ 且结论对 $n-1$ 维成立。若 $\beta=0$，零矩阵在每组基下都是对角矩阵。否则存在 $u,w$ 使 $\beta(u,w)\neq0$，极化恒等式右端三项不全为 $0$，故存在 $v$ 使 $\beta(v,v)\neq0$。令 $U=\{u\in V:\beta(u,v)=0\}$，它是非零线性泛函 $u\mapsto\beta(u,v)$ 的零空间，故 $\dim U=n-1$；由归纳假设，$\beta$ 在 $U$ 上关于 $U$ 的某组基 $e_1,\dots,e_{n-1}$ 有对角矩阵。又 $v\notin U$，故 $e_1,\dots,e_{n-1},v$ 是 $V$ 的基，且由 $U$ 的构造与对称性，$\beta(e_k,v)=\beta(v,e_k)=0$。

    **结论**：$\beta$ 关于 $e_1,\dots,e_{n-1},v$ 的矩阵为对角矩阵，(a)$\Rightarrow$(d) 成立，四条条件两两等价。$\square$

注意第四步的归纳既没有用正定性，也没有用大小关系：$\mathbb{R}$ 与 $\mathbb{C}$ 上都成立。这与算子的对角化截然不同——算子不一定可对角化，而对称双线性形式总能在适当基下写成对角形。

## 3. 多线性形式与交错形式

!!! abstract "定义 3.1（$m$-线性形式）"
    对正整数 $m$，记 $V_m=\underbrace{V\times\cdots\times V}_{m\text{ 次}}$。函数 $\beta:V_m\to\mathbb{F}$ 称为 $V$ 上的**$m$-线性形式**（$m$-linear form），若对每个 $k\in\{1,\dots,m\}$ 与固定的 $u_1,\dots,u_m$，函数

    $$v\mapsto\beta(u_1,\dots,u_{k-1},v,u_{k+1},\dots,u_m)$$

    都是 $V$ 上的线性泛函。全体记作 $V^{(m)}$。$1$-线性形式就是线性泛函，$2$-线性形式就是双线性形式。

!!! abstract "定义 3.2（交错形式）"
    设 $\alpha\in V^{(m)}$。若只要 $v_1,\dots,v_m$ 中有两个位置上的向量相等（$v_j=v_k$，$j\neq k$）就有 $\alpha(v_1,\dots,v_m)=0$，则称 $\alpha$ 是**交错**（alternating）的，全体记作 $V^{(m)}_{\mathrm{alt}}$；它是 $V^{(m)}$ 的子空间。

「交错」比「反对称」更强也更干净：它不假设 $2$ 可逆，却直接给出「输入依赖则输出为零」。下一节会看到，单这一条就足以逼出符号规律。

!!! abstract "定理 3.1（交错形式在线性相关组上为零）"
    设 $\alpha\in V^{(m)}_{\mathrm{alt}}$。若 $v_1,\dots,v_m$ 线性相关，则 $\alpha(v_1,\dots,v_m)=0$。

??? note "证明"
    **要证**：线性相关时交错 $m$-线性形式取值为零。

    **已知**：线性相关意味着某个 $v_k$ 是 $v_1,\dots,v_{k-1}$ 的线性组合（[向量空间与基](axler-vector-spaces.md)的线性相关引理）；$\alpha$ 既是 $m$-线性的又是交错的。

    **第一步**：写 $v_k=\sum_{j<k}b_jv_j$，把它放进 $\alpha$ 的第 $k$ 个位置。

    **第二步**：用第 $k$ 个位置上的线性性展开，得 $\alpha(v_1,\dots,v_m)=\sum_{j<k}b_j\,\alpha(v_1,\dots,v_{k-1},v_j,v_{k+1},\dots,v_m)$。

    **第三步**：每个求和项里第 $j$ 与第 $k$ 个位置都是 $v_j$，由交错性每项为 $0$。

    **结论**：整个和为零，即 $\alpha(v_1,\dots,v_m)=0$。$\square$

!!! abstract "定理 3.2（交换两个位置变号）"
    设 $\alpha\in V^{(m)}_{\mathrm{alt}}$，则交换 $\alpha(v_1,\dots,v_m)$ 中任意两个位置上的向量，值乘以 $-1$。

??? note "证明"
    **要证**：$\alpha(\dots,w,\dots,v,\dots)=-\alpha(\dots,v,\dots,w,\dots)$，两个被交换的位置相同、其余位置不变。

    **已知**：$\alpha$ 是 $m$-线性的与交错的。

    **第一步**：把 $v+w$ 同时放进这两个位置，由交错性得 $0=\alpha(v+w,v+w,\dots)$。

    **第二步**：用这两个位置上的线性性把右端展开成四项 $\alpha(v,v)+\alpha(v,w)+\alpha(w,v)+\alpha(w,w)$，其中首末两项由交错性为零。

    **结论**：$\alpha(w,v)=-\alpha(v,w)$；对其它任意一对位置重复第一步与第二步，可得交换该对位置时值变号。$\square$

## 4. 置换、符号与交错形式的一维性

定理 3.2 只管一次交换。多次交换的净效果只取决于交换次数的奇偶性，而奇偶性不依赖所选的交换方式——这正是置换的符号要形式化的事。

!!! abstract "定义 4.1（置换与符号）"
    设 $m$ 为正整数。$(1,\dots,m)$ 的一个**置换**（permutation）是每个数 $1,\dots,m$ 恰好出现一次的列表 $(j_1,\dots,j_m)$，全体记作 $\mathrm{perm}_m$。其**符号**（sign）定义为

    $$\operatorname{sign}(j_1,\dots,j_m)=(-1)^N,$$

    其中 $N$ 是满足 $k<\ell$ 但在列表中 $k$ 出现在 $\ell$ 之后的整数对 $(k,\ell)$ 的个数。符号为 $1$ 的称偶置换，为 $-1$ 的称奇置换。

例如 $(2,1,3,4)$ 只有 $(1,2)$ 一对乱序，符号为 $-1$；$(2,3,\dots,m,1)$ 有 $(1,2),\dots,(1,m)$ 共 $m-1$ 对乱序，符号为 $(-1)^{m-1}$，它正好是「循环移动一位」的符号。

!!! abstract "引理 4.1（交换改变符号，交错形式按符号重排）"
    设 $\alpha\in V^{(m)}_{\mathrm{alt}}$，$v_1,\dots,v_m\in V$。(a) 交换置换中任意两项，其符号乘以 $-1$。(b) 对每个 $(j_1,\dots,j_m)\in\mathrm{perm}_m$ 有 $\alpha(v_{j_1},\dots,v_{j_m})=\operatorname{sign}(j_1,\dots,j_m)\,\alpha(v_1,\dots,v_m)$。

??? note "证明"
    **要证**：交换改变符号；交错形式按置换重排只差符号因子。

    **已知**：定义 4.1；定理 3.2。

    **第一步（(a)）**：设被交换的两项原来在第 $p<q$ 位。交换后这两项自身的乱序状态翻转（贡献奇数）；夹在它们之间的每一项与这两项构成的乱序对数改变 $0$ 或 $\pm2$（偶数）；其余数对状态不变。故 $N$ 的奇偶性翻转。

    **第二步（(b)）**：从 $(j_1,\dots,j_m)$ 出发，用一系列换位把它变成 $(1,\dots,m)$。由第一步，每次换位使当前置换的符号变号；由定理 3.2，$\alpha$ 的值同时变号。终点的符号为 $1$，累计变号次数为 $N$，故 $\alpha(v_{j_1},\dots,v_{j_m})=(-1)^N\alpha(v_1,\dots,v_m)$。

    **结论**：$\alpha(v_{j_1},\dots,v_{j_m})=\operatorname{sign}(j_1,\dots,j_m)\alpha(v_1,\dots,v_m)$，且符号与交换方式无关。$\square$

!!! abstract "定理 4.1（交错 $n$-线性形式的展开公式）"
    设 $n=\dim V$，$e_1,\dots,e_n$ 是 $V$ 的基，$v_k=\sum_{j=1}^nb_{j,k}e_j$（$k=1,\dots,n$），$\alpha\in V^{(n)}_{\mathrm{alt}}$。则

    $$\alpha(v_1,\dots,v_n)=\alpha(e_1,\dots,e_n)\sum_{(j_1,\dots,j_n)\in\mathrm{perm}_n}\operatorname{sign}(j_1,\dots,j_n)\,b_{j_1,1}\cdots b_{j_n,n}.$$

??? note "证明"
    **要证**：$\alpha(v_1,\dots,v_n)$ 等于上式右端。

    **已知**：$\alpha$ 是 $n$-线性的与交错的；引理 4.1；定理 3.1。

    **第一步（展开）**：逐个代入 $v_k$，用 $n$-线性展开成 $n$ 重和 $\sum_{j_1=1}^n\cdots\sum_{j_n=1}^nb_{j_1,1}\cdots b_{j_n,n}\alpha(e_{j_1},\dots,e_{j_n})$。

    **第二步（删去非置换项）**：若 $(j_1,\dots,j_n)$ 中有两个下标相同，则 $e_{j_1},\dots,e_{j_n}$ 线性相关，由定理 3.1 该项为 $0$；故只剩 $\mathrm{perm}_n$ 中的置换。

    **第三步（提出符号因子）**：对置换 $(j_1,\dots,j_n)$，引理 4.1(b) 给出 $\alpha(e_{j_1},\dots,e_{j_n})=\operatorname{sign}(j_1,\dots,j_n)\alpha(e_1,\dots,e_n)$。

    **结论**：把 $\alpha(e_1,\dots,e_n)$ 提到和号外，得到所述公式。$\square$

!!! abstract "定理 4.2（$\dim V^{(\dim V)}_{\mathrm{alt}}=1$）"
    设 $\dim V=n$，则 $V^{(n)}_{\mathrm{alt}}$ 的维数为 $1$。

??? note "证明"
    **要证**：$V^{(n)}_{\mathrm{alt}}$ 中任两个元素成比例，且其中存在非零元素。

    **已知**：定理 3.1、定理 4.1；$V$ 的基 $e_1,\dots,e_n$ 与其对偶基 $\varphi_1,\dots,\varphi_n$，即 $v=\sum_j\varphi_j(v)e_j$。

    **第一步（至多一维）**：设 $\alpha\in V^{(n)}_{\mathrm{alt}}$ 非零，取 $e_1,\dots,e_n$ 使 $\alpha(e_1,\dots,e_n)\neq0$；由定理 3.1 这组向量线性无关，故是基。对任意 $\alpha'$，令 $c=\alpha'(e_1,\dots,e_n)/\alpha(e_1,\dots,e_n)$。对任意 $v_1,\dots,v_n$，定理 4.1 给出 $\alpha'(v)=\alpha'(e)\cdot S$ 与 $\alpha(v)=\alpha(e)\cdot S$，其中置换和 $S$ 相同，故 $\alpha'=c\alpha$。

    **第二步（非零元素存在）**：取基 $e$ 与对偶基，定义 $\alpha(v_1,\dots,v_n)=\sum_{(j)\in\mathrm{perm}_n}\operatorname{sign}(j)\,\varphi_{j_1}(v_1)\cdots\varphi_{j_n}(v_n)$。它对每个位置线性；若 $v_p=v_q$（$p<q$），每个置换与「交换第 $p,q$ 项」后的置换配对，两项符号相反、数值相同，两两相消，故 $\alpha$ 交错。

    **第三步**：$\alpha(e_1,\dots,e_n)=1$，因为只有恒等置换的乘积 $\varphi_k(e_k)$ 全为 $1$，故 $\alpha\neq0$。

    **结论**：$0<\dim V^{(n)}_{\mathrm{alt}}\le1$，即 $\dim V^{(n)}_{\mathrm{alt}}=1$。$\square$

!!! abstract "推论 4.1（非零交错 $n$-线性形式识别基）"
    设 $n=\dim V$，$\alpha\in V^{(n)}_{\mathrm{alt}}$ 非零。则 $e_1,\dots,e_n$ 是 $V$ 的基当且仅当 $\alpha(e_1,\dots,e_n)\neq0$。

??? note "证明"
    **要证**：非零交错 $n$-线性形式在 $n$ 元组上取值非零，恰好刻画「这些向量构成基」。

    **已知**：定理 3.1、定理 4.1、定理 4.2。

    **第一步（必要性）**：若 $\alpha(e_1,\dots,e_n)\neq0$，则 $e_1,\dots,e_n$ 不能线性相关（否则由定理 3.1 取值为零）；$n$ 个向量在 $n$ 维空间中无关即为基。

    **第二步（充分性）**：设 $e_1,\dots,e_n$ 是基。因 $\alpha\neq0$，存在 $v_1,\dots,v_n$ 使 $\alpha(v_1,\dots,v_n)\neq0$；由定理 4.1，$\alpha(v)=\alpha(e)\cdot S$ 而 $S\neq0$（否则 $\alpha(v)=0$），故 $\alpha(e_1,\dots,e_n)\neq0$。

    **结论**：两者等价。$\square$

## 例题

!!! example "例 1（双线性形式的矩阵与对称性）"
    设 $V=\mathbb{F}^3$，$\beta((x_1,x_2,x_3),(y_1,y_2,y_3))=x_1y_2-5x_2y_3+2x_3y_1$。求 $\beta$ 关于标准基的矩阵，并判断它是否对称。

??? note "解答"
    按 $\mathcal{M}(\beta)_{j,k}=\beta(e_j,e_k)$ 逐项算：$\beta(e_1,e_2)=1$、$\beta(e_2,e_3)=-5$、$\beta(e_3,e_1)=2$，其余六个位置为 $0$，故

    $$\mathcal{M}(\beta)=\begin{pmatrix}0&1&0\\0&0&-5\\2&0&0\end{pmatrix}.$$

    它不等于自身的转置，由定理 2.1，$\beta$ 不是对称双线性形式。反过来只看 $q(v)=\beta(v,v)=x_1x_2-5x_2x_3+2x_3x_1$ 也恢复不出 $\beta$：极化恒等式只还原 $\beta$ 的对称部分。$\square$

## 习题

1. 证明：双线性形式 $\beta\in V^{(2)}$ 作为 $V\times V$ 上的函数是线性映射，当且仅当 $\beta=0$。
2. 按定义 4.1 求置换 $(2,4,1,3)$ 的符号，并判断它是偶置换还是奇置换。
3. 设 $\dim V=n$，用定理 2.1 求对称双线性形式空间 $V^{(2)}_{\mathrm{sym}}$ 的维数。

??? note "习题答案"
    **1.** 若 $\beta$ 是线性的，则 $\beta(u,v)=\beta(u,0)+\beta(0,v)$；双线性性又给出 $\beta(u,0)=0$ 与 $\beta(0,v)=0$，故 $\beta=0$。零形式当然是线性的。

    **2.** 按定义 4.1 数乱序对：$(1,2)$、$(1,4)$、$(3,4)$ 这三对满足「小数出现在大数之后」，故 $N=3$，符号 $(-1)^3=-1$，是奇置换。

    **3.** 由定理 2.1，$\beta\in V^{(2)}_{\mathrm{sym}}$ 当且仅当 $\mathcal{M}(\beta)$ 对称，故保维数的同构 $\beta\mapsto\mathcal{M}(\beta)$ 把 $V^{(2)}_{\mathrm{sym}}$ 双射到 $n\times n$ 对称矩阵空间；后者由对角线上 $n$ 个位置与对角线上方 $n(n-1)/2$ 个位置自由决定，维数为 $n+n(n-1)/2=n(n+1)/2$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)
- 兄弟页：[行列式的定义与性质](axler-determinant-definition.md)（用一维性定义行列式、置换公式、上三角与乘性）
- 兄弟页：[体积、可逆性与特征多项式](axler-determinant-volume.md)（可逆性判别、体积因子、特征值之积）
- 推广：[张量积与双线性型](roman-tensor.md)（双线性型、二次型与外幂）
- 应用：[图矩阵与图空间](../../graph/graph-matrix.md)（矩阵树定理中的行列式）
- 双线性型：[双线性函数、辛形式与 Hermite 型](bilinear-forms.md)
