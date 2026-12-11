# 多线性代数与行列式

行列式通常以「按第一行展开」的公式登场，那样入门只能记住算法，记不住性质。本页走 Axler 第 9 章的路线：先讲双线性形式与多线性形式，再用置换的符号把交错形式「交换变量变号」的规律压成一条公式，证明交错 $n$-线性形式空间是一维的，然后用这一维性把算子的行列式定义为「唯一使 $\alpha T=(\det T)\alpha$ 的数」。这样定义出的行列式自带 $\det(ST)=(\det S)(\det T)$ 与「可逆 $\iff$ 行列式非零」，最后回到几何：$|\det T|$ 是体积的伸缩因子。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、线性相关引理）、[线性映射与矩阵](axler-linear-maps.md)（算子、矩阵表示、可逆性）、[特征值与上三角化](axler-eigenvalues.md)（特征值、上三角矩阵）。后续：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)用行变换实际计算行列式；[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)给出体积因子的另一算法；[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)从特征多项式出发。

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

对称双线性形式与二次型 $q(v)=\beta(v,v)$ 是一回事：极化恒等式 $2\beta(u,w)=\beta(u+w,u+w)-\beta(u,u)-\beta(w,w)$ 从 $q$ 反解出 $\beta$。系数 $2$ 在 $\mathbb{F}=\mathbb{R}$ 或 $\mathbb{C}$ 时可逆，这也是全书把标量域限制为这两个域的方式之一。

!!! abstract "定理 2.1（对称双线性形式的矩阵刻画）"
    设 $\beta\in V^{(2)}$，则下列条件等价：(a) $\beta$ 对称；(b) $\beta$ 关于 $V$ 的每组基的矩阵都对称；(c) $\beta$ 关于某组基的矩阵对称；(d) $\beta$ 关于某组基的矩阵是对角矩阵。

??? note "证明"
    **要证**：四条等价，其中 (a) 是内蕴条件，(b)(c)(d) 是矩阵条件。
    
    **已知**：定义 1.2、定义 2.1；对称矩阵的定义；每个向量都能按基展开。
    
    **第一步（(a)$\Rightarrow$(b)$\Rightarrow$(c)）**：$\beta$ 对称时 $\mathcal{M}(\beta)_{j,k}=\beta(e_j,e_k)=\beta(e_k,e_j)=\mathcal{M}(\beta)_{k,j}$，故关于每组基都对称；(b) 蕴涵 (c) 显然。
    
    **第二步（(c)$\Rightarrow$(a)）**：设基 $e$ 下矩阵对称，$u=\sum_ja_je_j$、$w=\sum_kb_ke_k$，则 $\beta(u,w)=\sum_{j,k}a_jb_k\beta(e_j,e_k)$，交换求和指标并利用矩阵对称性即得 $\beta(u,w)=\beta(w,u)$。
    
    **第三步（(d)$\Rightarrow$(c)）**：对角矩阵必对称。
    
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
    
    **结论**：$\alpha(w,v)=-\alpha(v,w)$，其余位置同理。$\square$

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
    
    **结论**：把 $\alpha(e_1,\dots,e_n)$ 提到和号外即得所述公式。$\square$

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

## 5. 行列式的公理化定义

关键一步到了：$V^{(\dim V)}_{\mathrm{alt}}$ 只有一维，因此任何算子 $T$ 在这个空间上诱导的映射 $\alpha\mapsto\alpha T$ 只能是数乘。那个数就是行列式——定义里没有基、没有矩阵、没有展开式。

!!! abstract "定义 5.1（$\alpha T$ 与行列式）"
    设 $T\in\mathcal{L}(V)$，$m$ 为正整数，$\alpha\in V^{(m)}_{\mathrm{alt}}$。定义 $\alpha T(v_1,\dots,v_m)=\alpha(Tv_1,\dots,Tv_m)$，则 $\alpha T\in V^{(m)}_{\mathrm{alt}}$，且 $\alpha\mapsto\alpha T$ 是 $V^{(m)}_{\mathrm{alt}}$ 上的线性映射。当 $m=\dim V$ 时，由定理 4.2 存在唯一数 $\det T\in\mathbb{F}$ 使
    
    $$\alpha T=(\det T)\alpha\qquad\text{对一切 }\alpha\in V^{(\dim V)}_{\mathrm{alt}}\text{ 成立},$$
    
    称 $\det T$ 为 $T$ 的**行列式**（determinant）。对 $n\times n$ 矩阵 $A$，取 $\mathbb{F}^n$ 上以 $A$ 为标准基下矩阵的算子 $T$，定义 $\det A=\det T$。

注意 $\alpha T$ 确实是交错的：若 $v_j=v_k$，则 $Tv_j=Tv_k$，于是 $\alpha T(v_1,\dots,v_m)=0$。这个平凡观察正是行列式乘性的全部来源。

!!! abstract "定理 5.1（列向量的行列式是交错 $n$-线性形式）"
    设 $n$ 为正整数，则 $(v_1,\dots,v_n)\mapsto\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$ 是 $\mathbb{F}^n$ 上的交错 $n$-线性形式，且在标准基上取值 $1$。

??? note "证明"
    **要证**：把 $n$ 个列向量送进行列式得到的函数是交错 $n$-线性形式，且在标准基上等于 $1$。
    
    **已知**：定义 5.1；定义 3.2；定理 4.2 第二步构造了在标准基上取 $1$ 的交错 $n$-线性形式。
    
    **第一步**：设 $e$ 为标准基，$T\in\mathcal{L}(\mathbb{F}^n)$ 由 $Te_k=v_k$ 定义，则 $\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}$ 是 $T$ 关于 $e$ 的矩阵，故 $\det(v_1\ \cdots\ v_n)=\det T$。
    
    **第二步**：取 $\alpha\in(\mathbb{F}^n)^{(n)}_{\mathrm{alt}}$ 使 $\alpha(e_1,\dots,e_n)=1$，则 $\det T=(\det T)\alpha(e_1,\dots,e_n)=\alpha(Te_1,\dots,Te_n)=\alpha(v_1,\dots,v_n)$。
    
    **结论**：该映射等于交错 $n$-线性形式 $\alpha$，它在标准基上取 $1$。$\square$

!!! abstract "定理 5.2（矩阵行列式的置换公式）"
    设 $A$ 为 $n\times n$ 矩阵，则
    
    $$\det A=\sum_{(j_1,\dots,j_n)\in\mathrm{perm}_n}\operatorname{sign}(j_1,\dots,j_n)\,A_{j_1,1}\cdots A_{j_n,n}.$$

??? note "证明"
    **要证**：$\det A$ 等于所有置换的带符号乘积之和。
    
    **已知**：定理 4.1、定理 5.1；$\det I=1$。
    
    **第一步**：在定理 4.1 中取 $V=\mathbb{F}^n$、$e$ 为标准基、$\alpha(v_1,\dots,v_n)=\det(v_1\ \cdots\ v_n)$，并令 $v_k$ 为 $A$ 的第 $k$ 列，则 $b_{j,k}=A_{j,k}$。
    
    **第二步**：$\alpha(e_1,\dots,e_n)=\det I=1$，故定理 4.1 的公式就是本定理的公式。
    
    **结论**：$2$ 阶时得 $A_{1,1}A_{2,2}-A_{1,2}A_{2,1}$，$3$ 阶时是六个带号项之和；求和共 $n!$ 项，$n$ 稍大就不能直接算。$\square$

!!! abstract "定理 5.3（三条基本性质）"
    (a) 上三角矩阵 $A$ 的行列式等于其对角元之积。(b) 对 $S,T\in\mathcal{L}(V)$ 有 $\det(ST)=(\det S)(\det T)$，对同阶方阵有 $\det(AB)=(\det A)(\det B)$。(c) $T$ 可逆当且仅当 $\det T\neq0$，此时 $\det(T^{-1})=1/\det T$；方阵可逆当且仅当其行列式非零。

??? note "证明"
    **要证**：上三角行列式、(b) 乘性、(c) 可逆性三条。
    
    **已知**：定义 5.1、定理 4.1、定理 5.2、推论 4.1；$I$ 的矩阵是单位矩阵。
    
    **第一步（(a)）**：设 $e$ 为标准基，$T$ 是 $A$ 对应的算子，则由定义 5.1 有 $\alpha(Te_1,\dots,Te_n)=(\det T)\alpha(e_1,\dots,e_n)$，而 $\det A=\det T$。把第 $k$ 列记作 $Te_k=\sum_jA_{j,k}e_j$ 代入定理 4.1：若置换不是恒等，则存在 $k$ 使 $j_k>k$，而 $A_{j_k,k}=0$，故只有恒等置换有贡献，得 $\det A=A_{1,1}\cdots A_{n,n}$。
    
    **第二步（(b)）**：对 $\alpha\in V^{(n)}_{\mathrm{alt}}$ 与 $v_1,\dots,v_n$，有 $\alpha(ST)(v)=\alpha(STv_1,\dots,STv_n)=(\det S)\alpha(Tv_1,\dots,Tv_n)=(\det S)(\det T)\alpha(v)$；由定义 5.1 中数的唯一性即得 $\det(ST)=(\det S)(\det T)$。矩阵情形取标准基下的算子即可。
    
    **第三步（(c) 必要性）**：$TT^{-1}=I$ 与 (b) 给出 $1=\det I=(\det T)(\det T^{-1})$，故 $\det T\neq0$ 且 $\det(T^{-1})=1/\det T$。
    
    **第四步（(c) 充分性）**：设 $\det T\neq0$ 且 $Tv=0$。若 $v\neq0$，把 $v$ 扩充成基 $v,e_2,\dots,e_n$，取非零 $\alpha\in V^{(n)}_{\mathrm{alt}}$，由推论 4.1 有 $\alpha(v,e_2,\dots,e_n)\neq0$；但 $\alpha(Tv,Te_2,\dots,Te_n)=(\det T)\alpha(v,e_2,\dots,e_n)\neq0$，而 $Tv=0$ 使左边为 $0$，矛盾。故 $T$ 是单射，等维时即双射。
    
    **结论**：三条性质全部成立。$\square$

由 (a) 得到实算行列式的标准流程：用行变换把矩阵化成上三角，其中交换两行变号、某行乘 $c$ 则行列式乘 $c$、把一行的倍数加到另一行不变，最后取对角元之积。这些规则都来自「列向量行列式是交错多线性形式」这一条事实，而它们正是数值计算中 LU 分解能顺带给出行列式的原因。

## 6. 体积解释与特征多项式

行列式的绝对值有一个不依赖坐标的解释：它是线性映射对体积的伸缩比。这既解释了多元微积分换元公式里为什么出现 $|\det|$，也解释了 $\det T$ 的符号——它记录取向是否被翻转。

!!! abstract "定理 6.1（$|\det T|$ 等于奇异值之积）"
    设 $V$ 是内积空间，$T\in\mathcal{L}(V)$，$s_1,\dots,s_n$ 是 $T$ 的奇异值（$T^*T$ 的特征值的非负平方根，计重数）。则 $|\det T|=\sqrt{\det(T^*T)}=s_1\cdots s_n$。

??? note "证明"
    **要证**：$|\det T|=\sqrt{\det(T^*T)}=s_1\cdots s_n$。
    
    **已知**：$\det(AB)=(\det A)(\det B)$（定理 5.3(b)）；$\det(T^*)=\overline{\det T}$（取正交基，$T^*$ 的矩阵是 $T$ 的矩阵的共轭转置；把定理 5.2 的和按置换的逆重排，符号不变，故转置不改变行列式）；$T^*T$ 是正算子，故有正交特征基，特征值为 $s_k^2$（谱定理）。
    
    **第一步**：$|\det T|^2=(\det T)\overline{(\det T)}=(\det T)(\det T^*)=\det(T^*T)$。
    
    **第二步**：取 $T^*T$ 的正交特征基 $e_1,\dots,e_n$（特征值 $s_k^2$），由定义 5.1 与多线性性，$\alpha(T^*Te_1,\dots,T^*Te_n)=s_1^2\cdots s_n^2\,\alpha(e_1,\dots,e_n)$，故 $\det(T^*T)=s_1^2\cdots s_n^2$。
    
    **结论**：开方得 $|\det T|=\sqrt{\det(T^*T)}=s_1\cdots s_n$。$\square$

!!! abstract "定理 6.2（体积按 $|\det T|$ 伸缩）"
    设 $T\in\mathcal{L}(\mathbb{R}^n)$，$\Omega\subseteq\mathbb{R}^n$，则 $\operatorname{volume}T(\Omega)=|\det T|\cdot\operatorname{volume}\Omega$。

??? note "证明"
    **要证**：每个可测集的体积在 $T$ 下乘以 $|\det T|$。
    
    **已知**：奇异值分解 $T=U\Sigma V^*$，其中 $U,V$ 是正交算子、$\Sigma$ 关于标准基是对角矩阵 $\mathrm{diag}(s_1,\dots,s_n)$（见[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)）；定理 6.1。
    
    **第一步（正交变换保体积）**：正交算子保内积，把集合变成全等的集合，体积不变。故 $\operatorname{volume}T(\Omega)=\operatorname{volume}\Sigma(\Omega')$，其中 $\Omega'=V^*\Omega$。
    
    **第二步（对角算子按坐标拉伸）**：$\Sigma$ 把第 $k$ 个坐标乘以 $s_k$。对长方体这是各方向上的独立缩放，体积乘 $s_1\cdots s_n$；对一般可测集，用长方体覆盖并以极限或多元换元公式传递该结论。
    
    **结论**：由定理 6.1，$s_1\cdots s_n=|\det T|$，故 $\operatorname{volume}T(\Omega)=|\det T|\operatorname{volume}\Omega$。$\square$

!!! abstract "定理 6.3（复空间上行列式等于特征值之积）"
    设 $\mathbb{F}=\mathbb{C}$，$T\in\mathcal{L}(V)$。则 $\det T$ 等于 $T$ 的全部特征值之积，每个特征值按重数计。

??? note "证明"
    **要证**：$\det T=\lambda_1\cdots\lambda_n$（重数计），其中 $n=\dim V$。
    
    **已知**：复空间上存在基 $e_1,\dots,e_n$ 使 $T$ 的矩阵上三角，对角元恰为全部特征值（[特征值与上三角化](axler-eigenvalues.md)的定理 5.2）；定理 4.1；定义 5.1；推论 4.1。
    
    **第一步**：在这组基下 $Te_k=\sum_{j\le k}b_{j,k}e_j$，其中 $b_{k,k}=\lambda_k$。由定义 5.1 有 $\alpha(Te_1,\dots,Te_n)=(\det T)\alpha(e_1,\dots,e_n)$。
    
    **第二步**：对 $Te_1,\dots,Te_n$ 用定理 4.1，只有对所有 $k$ 满足 $j_k\le k$ 的置换才有非零贡献；这样的置换只能是 $(1,\dots,n)$，贡献为 $\lambda_1\cdots\lambda_n\,\alpha(e_1,\dots,e_n)$。取非零 $\alpha$，由推论 4.1 有 $\alpha(e_1,\dots,e_n)\neq0$。
    
    **结论**：比较两式得 $\det T=\lambda_1\cdots\lambda_n$。$\square$

!!! abstract "定义 6.2（特征多项式）"
    设 $T\in\mathcal{L}(V)$。多项式 $z\mapsto\det(zI-T)$ 称为 $T$ 的**特征多项式**（characteristic polynomial）；$\lambda$ 是 $T$ 的特征值当且仅当 $\det(\lambda I-T)=0$。

在 $\mathbb{C}$ 上，对每个固定的 $z$ 把定理 6.3 用于算子 $zI-T$：它的特征值是 $z-\lambda_k$（重数 $d_k$ 照旧），故 $\det(zI-T)=\prod_k(z-\lambda_k)^{d_k}$，特征多项式是首一的 $\dim V$ 次多项式，其零点恰为特征值。$\det$ 与迹还分别给出最低次与次低次系数（相差符号），这也是人们常用它们检查数值结果的缘故。

## 例题

!!! example "例 1（双线性形式的矩阵与对称性）"
    设 $V=\mathbb{F}^3$，$\beta((x_1,x_2,x_3),(y_1,y_2,y_3))=x_1y_2-5x_2y_3+2x_3y_1$。求 $\beta$ 关于标准基的矩阵，并判断它是否对称。

??? note "解答"
    按 $\mathcal{M}(\beta)_{j,k}=\beta(e_j,e_k)$ 逐项算：$\beta(e_1,e_2)=1$、$\beta(e_2,e_3)=-5$、$\beta(e_3,e_1)=2$，其余六个位置为 $0$，故
    
    $$\mathcal{M}(\beta)=\begin{pmatrix}0&1&0\\0&0&-5\\2&0&0\end{pmatrix}.$$
    
    它不等于自身的转置，由定理 2.1，$\beta$ 不是对称双线性形式。反过来只看 $q(v)=\beta(v,v)=x_1x_2-5x_2x_3+2x_3x_1$ 也恢复不出 $\beta$：极化恒等式只还原 $\beta$ 的对称部分。$\square$

!!! example "例 2（置换公式、符号与体积）"
    设 $A=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-1\end{pmatrix}$。用定理 5.2 求 $\det A$，并把 $A$ 看成 $\mathbb{R}^3$ 上的算子说明其几何意义。

??? note "解答"
    定理 5.2 中的项 $A_{j_1,1}A_{j_2,2}A_{j_3,3}$ 只有每列都取到非零元才贡献：第 $1$ 列只有 $A_{2,1}=1$，第 $2$ 列只有 $A_{1,2}=1$，第 $3$ 列只有 $A_{3,3}=-1$，故唯一非零项对应 $(j_1,j_2,j_3)=(2,1,3)$，其符号为 $-1$（只有 $(1,2)$ 一对乱序）。于是 $\det A=(-1)\cdot1\cdot1\cdot(-1)=-1$。
    
    几何上 $A$ 交换前两个坐标、把第三个坐标反号，单位立方体仍被映成单位立方体：$|\det A|=1$ 对应体积不变，$\det A<0$ 表示取向被翻转。若把 $A$ 换成 $\mathrm{diag}(2,3,4)$，则 $\det=24$，单位立方体的像体积为 $24$，与定理 6.2 一致。$\square$

## 习题

1. 证明：双线性形式 $\beta\in V^{(2)}$ 作为 $V\times V$ 上的函数是线性映射，当且仅当 $\beta=0$。
2. 用「$V^{(n)}_{\mathrm{alt}}$ 是一维的」证明 $\det A^{\mathsf T}=\det A$。
3. 设 $T\in\mathcal{L}(\mathbb{R}^2)$，$T(x,y)=(3x,2y)$，$\Omega$ 是单位圆盘。求 $\operatorname{volume}T(\Omega)$，并用两种方式核对答案。

??? note "习题答案"
    **1.** 若 $\beta$ 是线性的，则 $\beta(u,v)=\beta(u,0)+\beta(0,v)$；双线性性又给出 $\beta(u,0)=0$ 与 $\beta(0,v)=0$，故 $\beta=0$。零形式当然是线性的。
    
    **2.** 令 $\alpha(v_1,\dots,v_n)=\det\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}^{\mathsf T}$。由定理 5.2 的求和式，$\alpha$ 对每个位置线性；若 $v_p=v_q$，则 $\begin{pmatrix}v_1&\cdots&v_n\end{pmatrix}^{\mathsf T}$ 有两行相同，它对任何方阵 $B$ 乘出的矩阵也有两行相同，故不等于 $I$，于是不可逆、行列式为 $0$（定理 5.3(c)），即 $\alpha$ 交错。又 $\alpha(e_1,\dots,e_n)=\det I=1$，与定理 5.1 的列行列式同为在标准基上取 $1$ 的交错 $n$-线性形式，由定理 4.2 两者相等，故 $\det A^{\mathsf T}=\det A$。
    
    **3.** $\mathcal{M}(T)=\mathrm{diag}(3,2)$，故 $\det T=6$，由定理 6.2 得 $\operatorname{volume}T(\Omega)=6\pi$。另一路线：$T^*T=\mathrm{diag}(9,4)$，奇异值为 $3,2$，其积 $6=|\det T|$（定理 6.1），两者一致。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[特征值与上三角化](axler-eigenvalues.md)
- 计算：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)（行变换与行列式的符号）、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)（$\det Q=\pm1$）
- 体积与谱：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)（$|\det|$ 与奇异值）、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)（特征多项式）
- 应用与术语：[图矩阵与图空间](../../graph/graph-matrix.md)（矩阵树定理中的行列式）、[术语表（中英对照）](../../appendix/glossary.md)

## 教材出处

教材：*Linear Algebra Done Right*（Axler，第 4 版，Springer 2024），第 9 章“Multilinear Algebra and Determinants”，PDF p.350–400；双线性形式与对称双线性形式见 9A，交错多线性形式与置换见 9B，行列式与特征多项式见 9C。