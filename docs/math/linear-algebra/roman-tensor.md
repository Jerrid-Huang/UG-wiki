# 张量积与双线性型

双线性函数在每一个变量上分别线性，但它本身不是线性映射：定义域是笛卡儿积 $V\times W$，而不是向量空间 $V\oplus W$。张量积 $V\otimes W$ 的作用，是把每个双线性映射唯一地「提升」为线性映射；对称幂与外幂再把多线性映射中对称、反对称的部分分离出来。本页用泛性质建立这些构造，然后讨论双线性型、二次型，以及由对偶配对诱导的转置与伴随。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)中的基与维数、[线性映射与矩阵](axler-linear-maps.md)中的线性映射与对偶。后续：[多线性代数与行列式](axler-determinant.md)中的行列式与外幂、[内积空间与谱定理](axler-inner-product.md)中的伴随；二次型的优化视角见[凸函数](../../opt/convex-functions.md)。

## 1. 双线性映射与张量积的泛性质

!!! abstract "定义 1.1（双线性映射）"
    设 $V,W,U$ 是域 $\mathbb{F}$ 上的向量空间。映射 $\beta:V\times W\to U$ 称为**双线性映射**（bilinear map），若对一切 $v,v'\in V$、$w,w'\in W$、$a,a'\in\mathbb{F}$ 有
    
    $$\beta(av+a'v',w)=a\beta(v,w)+a'\beta(v',w),\qquad \beta(v,aw+a'w')=a\beta(v,w)+a'\beta(v,w').$$
    
    当 $U=\mathbb{F}$ 时称 $\beta$ 为 $V\times W$ 上的**双线性型**（bilinear form）；全体双线性映射记作 $\operatorname{Bil}(V\times W;U)$。

双线性比线性弱：它只对每个变量分别线性，不能由若干对基向量上的值「任取」后自动延拓成 $V\times W$ 上的线性映射；它也不是 $V\oplus W\to U$ 的线性映射。张量积的用途正是消除这一差别。

!!! abstract "定义 1.2（张量积）"
    设 $V,W$ 是 $\mathbb{F}$-向量空间。一对 $(T,\tau)$，其中 $T$ 是向量空间、$\tau:V\times W\to T$ 是双线性映射，称为 $V$ 与 $W$ 的**张量积**（tensor product），若对任意双线性映射 $\beta:V\times W\to U$，存在唯一的线性映射 $\bar\beta:T\to U$ 使 $\beta=\bar\beta\circ\tau$。此时记 $T=V\otimes W$，$\tau(v,w)=v\otimes w$，并称 $v\otimes w$ 为**分解张量**（decomposable tensor）。

泛性质把双线性问题化归为线性问题：要在 $V\otimes W$ 上定义线性映射，只需给出一个双线性规则，再由 $\bar\beta$ 延拓。由泛性质，任意两个满足条件的 $(T,\tau)$ 典范同构，故可以称「the」张量积；分解张量张成 $V\otimes W$，但一般不是基。

!!! abstract "定理 1.1（张量积的基与维数）"
    设 $V$ 有基 $e_1,\dots,e_m$，$W$ 有基 $f_1,\dots,f_n$。则 $\{e_i\otimes f_j:1\le i\le m,\ 1\le j\le n\}$ 是 $V\otimes W$ 的基，且 $\dim(V\otimes W)=mn$。

??? note "证明"
    **要证**：存在一个张量积模型 $T$，它以 $e_i\otimes f_j$ 为基，从而基与维数如命题所述。
    
    **已知**：$e_1,\dots,e_m$ 与 $f_1,\dots,f_n$ 分别是 $V,W$ 的基。
    
    构造：令 $T=\operatorname{span}\{e_i\otimes f_j\}$，对 $v=\sum_i a_i e_i$、$w=\sum_j b_j f_j$ 定义 $\tau(v,w)=\sum_{i,j}a_i b_j(e_i\otimes f_j)$。由系数乘法可知 $\tau$ 双线性。
    
    泛性质：给定双线性 $\beta:V\times W\to U$，定义 $\bar\beta(e_i\otimes f_j)=\beta(e_i,f_j)$ 并线性延拓。则 $\bar\beta(\tau(v,w))=\sum_{i,j}a_i b_j\beta(e_i,f_j)=\beta(v,w)$，即 $\beta=\bar\beta\circ\tau$；由于 $e_i\otimes f_j$ 是 $T$ 的基，$\bar\beta$ 由这些值唯一确定。
    
    **结论**：$(T,\tau)$ 满足张量积的泛性质，且 $\{e_i\otimes f_j\}$ 是基，故 $\dim(V\otimes W)=mn$。$\square$

## 2. 张量积的函子性质

张量积对每个变量都是线性的，因此线性映射可以「张量」起来；双线性映射的空间也可以由张量积的对偶来描述。记 $\operatorname{Hom}(V,W)$ 为 $V$ 到 $W$ 的线性映射全体，它对加法与数乘构成向量空间。

!!! abstract "定理 2.1（双线性映射与线性映射）"
    对任意向量空间 $V,W,U$，映射 $\Phi\mapsto\Phi\circ\tau$ 给出自然同构
    
    $$\operatorname{Hom}(V\otimes W,U)\cong\operatorname{Bil}(V\times W;U),\qquad \Phi\mapsto\big((v,w)\mapsto\Phi(v\otimes w)\big).$$
    
    特别地，取 $U=\mathbb{F}$ 得 $(V\otimes W)^*\cong\operatorname{Bil}(V\times W;\mathbb{F})$。

??? note "证明"
    **要证**：$\Phi\mapsto\Phi\circ\tau$ 是 $\operatorname{Hom}(V\otimes W,U)$ 到 $\operatorname{Bil}(V\times W;U)$ 的线性双射。
    
    **已知**：$\tau:V\times W\to V\otimes W$ 是张量映射，$U$ 是任意向量空间。
    
    线性显然。满射就是定义 1.2 的泛性质：每个双线性 $\beta$ 都有唯一的 $\bar\beta$ 使 $\beta=\bar\beta\circ\tau$。
    
    单射：若 $\Phi\circ\tau=0$，则 $\Phi$ 在一切分解张量 $v\otimes w$ 上为零；分解张量张成 $V\otimes W$，故 $\Phi=0$。
    
    **结论**：映射是自然同构。$\square$

!!! abstract "定理 2.2（线性映射的张量积）"
    设 $S:V\to V'$、$T:W\to W'$ 是线性映射。则存在唯一的线性映射 $S\otimes T:V\otimes W\to V'\otimes W'$ 使
    
    $$(S\otimes T)(v\otimes w)=S(v)\otimes T(w).$$
    
    若取基，$S\otimes T$ 的矩阵是 $S$ 与 $T$ 的矩阵的 Kronecker 积。

??? note "证明"
    **要证**：存在唯一线性映射 $S\otimes T$ 在分解张量上取指定值。
    
    **已知**：$S:V\to V'$、$T:W\to W'$ 是线性映射。
    
    映射 $\beta:V\times W\to V'\otimes W'$、$\beta(v,w)=S(v)\otimes T(w)$ 双线性：$S,T$ 线性，张量积对每个变量双线性。由定义 1.2 的泛性质，存在唯一线性 $\overline{\beta}$ 使 $\overline{\beta}(v\otimes w)=S(v)\otimes T(w)$；令 $S\otimes T=\overline{\beta}$。
    
    **结论**：这样的线性映射存在且唯一。$\square$

矩阵公式：若 $S$ 在基下的矩阵为 $A=(a_{ij})$、$T$ 的矩阵为 $B$，则 $S\otimes T$ 在基 $e_i\otimes f_j$ 下的矩阵是分块矩阵 $(a_{ij}B)$，即 Kronecker 积 $A\otimes B$。这是张量积在数值计算中的具体形态。

## 3. 对称幂与外幂

!!! abstract "定义 3.1（对称幂与外幂）"
    设 $\dim V=n$，$k\ge0$。记 $V^{\otimes k}$ 为 $k$ 个 $V$ 的张量幂（$V^{\otimes 0}=\mathbb{F}$）。对 $\sigma\in S_k$，令 $\sigma(v_1\otimes\cdots\otimes v_k)=v_{\sigma^{-1}(1)}\otimes\cdots\otimes v_{\sigma^{-1}(k)}$。称 $\tau\in V^{\otimes k}$ **对称**，若 $\sigma\tau=\tau$ 对一切 $\sigma$；称**反对称**，若 $\sigma\tau=\operatorname{sgn}(\sigma)\tau$。对称张量全体记作 $S^kV$，反对称张量全体记作 $\Lambda^kV$，分别称为**对称幂**（symmetric power）与**外幂**（exterior power）。

当 $\operatorname{char}\mathbb{F}\ne2$ 时，$\Lambda^kV$ 就是通常的外幂；特征 $2$ 时 $-1=1$，反对称条件退化为对称条件，不能区分外幂，需改用交替张量与商空间定义。Roman 第 14 章采用特征无关的版本；本页默认 $\operatorname{char}\mathbb{F}=0$，以便直接使用张量子空间。

!!! abstract "定理 3.1（两类张量的维数）"
    设 $\dim V=n$，则
    
    $$\dim S^kV=\binom{n+k-1}{k},\qquad \dim\Lambda^kV=\binom{n}{k}.$$
    
    特别地，$k>n$ 时 $\Lambda^kV=0$，且 $\Lambda^nV$ 是一维的。

??? note "证明"
    **要证**：两组显式的基，并由此数出维数。
    
    **已知**：$\dim V=n$，$e_1,\dots,e_n$ 是 $V$ 的基，$\operatorname{char}\mathbb{F}=0$。
    
    取 $V$ 的基 $e_1,\dots,e_n$。对严格递增的指标 $I=(i_1<\cdots<i_k)$，令 $e_I=\sum_{\sigma\in S_k}\operatorname{sgn}(\sigma)e_{i_{\sigma(1)}}\otimes\cdots\otimes e_{i_{\sigma(k)}}$。每个 $e_I$ 是反对称张量；在张量基下，$e_I$ 只在序列 $(i_1,\dots,i_k)$ 的置换轨道上有非零系数，而不同的严格递增 $I$ 给出不同的轨道，故这些 $e_I$ 线性无关。
    
    张成：任取反对称 $\tau$，它在同一轨道的各张量上的系数只差置换符号；若指标有重复，交换两个相等指标得 $\tau=-\tau$，故这些系数为零。于是 $\tau$ 是各 $e_I$ 的线性组合。指标 $I$ 的个数为 $\binom{n}{k}$，这就是 $\dim\Lambda^kV$。
    
    对称情形把「严格递增指标」换成「多重指标 $i_1\le\cdots\le i_k$」，轨道论证相同；这样的多重指标与方程 $x_1+\cdots+x_n=k$ 的非负整数解一一对应，个数为 $\binom{n+k-1}{k}$。
    
    **结论**：两式成立，且 $k>n$ 时没有严格递增指标，$\Lambda^kV=0$。$\square$

!!! abstract "定理 3.2（外幂与行列式）"
    设 $\dim V=n$。线性算子 $T:V\to V$ 诱导 $\Lambda^nV$ 上的线性映射 $\Lambda^nT$（即 $T^{\otimes n}$ 在 $\Lambda^nV$ 上的限制）；存在唯一的数 $\det T$ 使
    
    $$\Lambda^nT=\det(T)\cdot\operatorname{id}_{\Lambda^nV}.$$
    
    映射 $T\mapsto\det T$ 满足 $\det(ST)=\det S\det T$ 与 $\det I=1$。若 $T$ 在某组基下的矩阵为 $A$，则 $\det T=\det A$。

??? note "证明"
    **要证**：$T$ 在 $\Lambda^nV$ 上诱导数乘，该数乘可乘，且等于矩阵行列式。
    
    **已知**：$\dim V=n$，$T:V\to V$ 是线性算子。
    
    由定理 3.1，$\Lambda^nV$ 一维。$T^{\otimes n}$ 与置换作用交换，故把 $\Lambda^nV$ 映到自身；一维空间上的线性映射必为某个数乘，记这个数为 $\det T$。
    
    可乘性：$\Lambda^n(ST)=\Lambda^nS\circ\Lambda^nT$（因为 $(S\otimes T)(v\otimes w)=S(v)\otimes T(w)$，诱导映射保持复合），一维空间上两个数乘的复合是数乘的乘积，故 $\det(ST)=\det S\det T$；$\Lambda^nI=\operatorname{id}$ 给出 $\det I=1$。
    
    矩阵公式：设 $T(e_i)=\sum_j a_{ji}e_j$，则 $T(e_1)\wedge\cdots\wedge T(e_n)=\sum_{j_1,\dots,j_n}a_{j_1 1}\cdots a_{j_n n}\,e_{j_1}\wedge\cdots\wedge e_{j_n}$。指标有重复的项为零，其余项按置换 $\sigma$ 重排，$e_{\sigma(1)}\wedge\cdots\wedge e_{\sigma(n)}=\operatorname{sgn}(\sigma)e_1\wedge\cdots\wedge e_n$。故系数为 $\sum_{\sigma}\operatorname{sgn}(\sigma)\prod_{i=1}^n a_{\sigma(i),i}=\det A$。
    
    **结论**：$\det T$ 存在、唯一、可乘，且等于 $\det A$。$\square$

## 4. 双线性型与二次型

!!! abstract "定义 4.1（双线性型与矩阵）"
    设 $V$ 是 $\mathbb{F}$-向量空间。双线性型 $\beta:V\times V\to\mathbb{F}$ 在有序基 $\mathcal{B}=(e_1,\dots,e_n)$ 下的**矩阵**是 $A=(\beta(e_i,e_j))$。对 $x=\sum_i x_i e_i$、$y=\sum_j y_j e_j$ 有
    
    $$\beta(x,y)=[x]_{\mathcal B}^{T}A\,[y]_{\mathcal B}.$$
    
    若 $\mathcal B'$ 是另一组基，$P$ 是从 $\mathcal B$ 到 $\mathcal B'$ 的过渡矩阵，则新矩阵为 $P^{T}AP$；称 $A$ 与 $P^{T}AP$ **合同**（congruent）。$\beta$ 的**秩**定义为 $A$ 的秩，合同变换保持秩。

!!! abstract "定义 4.2（二次型）"
    映射 $q:V\to\mathbb{F}$ 称为**二次型**（quadratic form），若 $q(av)=a^2q(v)$ 对一切 $a\in\mathbb{F}$、$v\in V$ 成立，且
    
    $$\beta_q(u,v)=q(u+v)-q(u)-q(v)$$
    
    是 $V$ 上的对称双线性型。

!!! abstract "定理 4.1（极化恒等式）"
    设 $\operatorname{char}\mathbb{F}\ne2$。则 $q\mapsto\beta_q$ 是 $V$ 上二次型与对称双线性型之间的一一对应，逆映射为 $\beta\mapsto q_\beta(v)=\frac12\beta(v,v)$。

??? note "证明"
    **要证**：两个映射 $q\mapsto\beta_q$ 与 $\beta\mapsto q_\beta$ 互为逆。
    
    **已知**：$\operatorname{char}\mathbb{F}\ne2$，$q$ 是二次型，$\beta$ 是对称双线性型。
    
    若 $q$ 是二次型，$\beta_q$ 按定义是对称双线性型。计算
    
    $$q_{\beta_q}(v)=\frac12\beta_q(v,v)=\frac12\big(q(2v)-q(v)-q(v)\big)=\frac12\big(4q(v)-2q(v)\big)=q(v).$$
    
    若 $\beta$ 是对称双线性型，$q_\beta(v)=\frac12\beta(v,v)$ 满足 $q_\beta(av)=a^2q_\beta(v)$，且
    
    $$\beta_{q_\beta}(u,v)=\frac12\big[\beta(u+v,u+v)-\beta(u,u)-\beta(v,v)\big]=\frac12\big[2\beta(u,v)\big]=\beta(u,v).$$
    
    故两个映射互为逆，给出双射。
    
    **结论**：$q\leftrightarrow\beta$ 一一对应。$\square$

二次型在特征 $2$ 时不能这样还原：此时 $\beta_q(v,v)=q(2v)-2q(v)=0$，对称双线性型的信息不足以决定 $q$。这正是教材把双线性型与二次型分开处理的原因。

## 5. 对偶与伴随

!!! abstract "定义 5.1（对偶空间与对偶配对）"
    设 $V$ 是有限维 $\mathbb{F}$-向量空间。对偶空间 $V^*=\operatorname{Hom}(V,\mathbb{F})$，其元素称为**线性泛函**（linear functional）。对 $f\in V^*$、$v\in V$ 记 $\langle f,v\rangle=f(v)$；配对
    
    $$\langle\cdot,\cdot\rangle:V^*\times V\to\mathbb{F}$$
    
    是双线性的，并由泛性质诱导线性泛函 $V^*\otimes V\to\mathbb{F}$。在典范同构 $V^*\otimes V\cong\operatorname{End}(V)$（$\operatorname{End}(V)=\operatorname{Hom}(V,V)$）下，这个泛函就是迹。

!!! abstract "定理 5.1（Hom 与张量积）"
    设 $V,W$ 有限维。则线性映射
    
    $$\Phi:V^*\otimes W\to\operatorname{Hom}(V,W),\qquad f\otimes w\mapsto\big(v\mapsto f(v)w\big)$$
    
    是同构。

??? note "证明"
    **要证**：$\Phi$ 良定义且为双射。
    
    **已知**：$V,W$ 有限维，$\Phi(f\otimes w)(v)=f(v)w$。
    
    良定义：$(f,w)\mapsto(v\mapsto f(v)w)$ 是 $V^*\times W\to\operatorname{Hom}(V,W)$ 的双线性映射，由张量积的泛性质诱导线性 $\Phi$。
    
    单射：取 $W$ 的基 $w_1,\dots,w_n$，由定理 1.1，任意 $t\in V^*\otimes W$ 唯一写成 $\sum_j f_j\otimes w_j$。若 $\Phi(t)=0$，则对一切 $v$ 有 $\sum_j f_j(v)w_j=0$；由 $w_j$ 线性无关得 $f_j(v)=0$ 对一切 $v$，故 $f_j=0$，$t=0$。
    
    满射：$\dim(V^*\otimes W)=(\dim V)(\dim W)=\dim\operatorname{Hom}(V,W)$，单射的线性映射在等维空间之间必为同构。
    
    **结论**：$\Phi$ 是同构。$\square$

!!! abstract "定义 5.2（转置与伴随）"
    设 $T:V\to W$ 线性。其**转置**（transpose）$T^{t}:W^*\to V^*$ 定义为 $(T^{t}f)(v)=f(Tv)$。若 $V,W$ 各配有非退化双线性型 $\langle\cdot,\cdot\rangle_V$、$\langle\cdot,\cdot\rangle_W$，则 $T$ 的**伴随**（adjoint）$T^{*}:W\to V$ 由
    
    $\langle Tv,w\rangle_W=\langle v,T^{*}w\rangle_V\qquad(v\in V,\ w\in W)$
    
    刻画。若 $\langle v,w\rangle=0$ 对一切 $w$ 蕴涵 $v=0$，称该双线性型**非退化**（nondegenerate）；有限维时这等价于 Riesz 映射 $u\mapsto\langle\cdot,u\rangle$ 是同构。

!!! abstract "定理 5.2（转置与伴随的基本性质）"
    设 $V,W$ 有限维。
    
    1. 转置反变：$(ST)^{t}=T^{t}S^{t}$，且 $T^{t}$ 在基下的矩阵是 $T$ 的矩阵的转置。
    2. 若两个双线性型都非退化，则每个 $T:V\to W$ 有唯一伴随 $T^*:W\to V$；在复合有意义时 $(ST)^*=T^*S^*$。

??? note "证明"
    **要证**：转置的反变性与矩阵表示；非退化双线性型下伴随的存在唯一性与反变性。
    
    **已知**：$V,W$ 有限维，两个双线性型都非退化。
    
    (1) 对 $f\in W^*$、$v\in V$，$((ST)^{t}f)(v)=f(STv)=(S^{t}f)(Tv)=(T^{t}S^{t}f)(v)$，故 $(ST)^t=T^tS^t$。取对偶基后 $[T^t]=[T]^T$。
    
    (2) 固定 $w\in W$，$v\mapsto\langle Tv,w\rangle_W$ 是 $V$ 上的线性泛函。非退化性使 Riesz 映射 $u\mapsto\langle\cdot,u\rangle_V$ 是 $V\to V^*$ 的同构，故存在唯一 $T^*w\in V$ 使 $\langle v,T^*w\rangle_V=\langle Tv,w\rangle_W$ 对一切 $v$。$w\mapsto T^*w$ 线性，唯一性由非退化性。
    
    (3) 反变性：设 $T:V\to W$、$S:W\to U$。对 $u\in U$，$\langle v,(ST)^*u\rangle_V=\langle STv,u\rangle_U=\langle Tv,S^*u\rangle_W=\langle v,T^*S^*u\rangle_V$，由唯一性得 $(ST)^*=T^*S^*$。
    
    **结论**：两条性质成立。$\square$

当基为标准正交基时，$T$ 的矩阵为 $A$，伴随的矩阵为 $A^{T}$；复内积空间用 Hermite 型，伴随矩阵为 $A^{*}$（共轭转置）。这解释了数值线性代数中「转置」与「伴随」两个词的重合与区别。

## 例题

!!! example "例 1（简单张量与分解）"
    设 $V=W=\mathbb{R}^2$，基为 $e_1,e_2$ 与 $f_1,f_2$。判断
    
    $$t=(e_1+e_2)\otimes(f_1+f_2),\qquad t'=e_1\otimes f_1+e_2\otimes f_2$$
    
    是否都是分解张量，并写出 $t$ 的系数矩阵。

??? note "解答"
    $t$ 展开为 $e_1\otimes f_1+e_1\otimes f_2+e_2\otimes f_1+e_2\otimes f_2$，系数矩阵（行对应 $e_i$、列对应 $f_j$）为
    
    $$\begin{pmatrix}1&1\\1&1\end{pmatrix},$$
    
    秩为 $1$，且 $t=(e_1+e_2)\otimes(f_1+f_2)$ 确实是分解张量。
    
    $t'$ 的系数矩阵是 $\begin{pmatrix}1&0\\0&1\end{pmatrix}$，秩为 $2$。若 $t'=v\otimes w$，则其系数矩阵是列向量 $[v]$ 与行向量 $[w]^{T}$ 的乘积，秩至多 $1$，矛盾；故 $t'$ 不是分解张量。
    
    这说明分解张量不构成子空间：两个分解张量之和可以不是分解张量。$\square$

!!! example "例 2（二次型的极化）"
    设 $q:\mathbb{R}^2\to\mathbb{R}$，$q(x,y)=x^2+2xy+3y^2$。求 $\beta_q$ 的矩阵与秩，并验证 $q(v)=\frac12\beta_q(v,v)$。

??? note "解答"
    由定义，
    
    $$\beta_q((x_1,y_1),(x_2,y_2))=q(x_1+x_2,y_1+y_2)-q(x_1,y_1)-q(x_2,y_2)=2x_1x_2+2x_1y_2+2y_1x_2+6y_1y_2.$$
    
    故 $\beta_q$ 在标准基下的矩阵为
    
    $$\begin{pmatrix}2&2\\2&6\end{pmatrix},$$
    
    行列式为 $12-4=8\ne0$，秩为 $2$。
    
    取 $v=(x,y)$，$\frac12\beta_q(v,v)=\frac12(2x^2+4xy+6y^2)=x^2+2xy+3y^2=q(v)$。$\square$

## 习题

1. 设 $V=\mathbb{R}^3$、$W=\mathbb{R}^2$，判断 $t=e_1\otimes f_1+e_2\otimes f_1+e_3\otimes f_2$ 是否为分解张量，并求 $\dim(V\otimes W)$。
2. 对 $V=\mathbb{R}^3$，写出 $\Lambda^2V$ 的一组基，计算 $(e_1+e_2)\wedge(e_2+e_3)$，并说明 $\Lambda^3V$ 的维数。
3. 证明：若 $v_1,\dots,v_k\in V$ 线性无关，且 $\sum_{i=1}^k v_i\otimes w_i=0$，则所有 $w_i=0$。

??? note "习题答案"
    **1.** $\dim(V\otimes W)=3\cdot2=6$。把 $t$ 的系数排成 $3\times2$ 矩阵，两列分别为 $(1,1,0)^{T}$ 与 $(0,0,1)^{T}$，秩为 $2$。若 $t$ 分解，系数矩阵应为秩 $1$ 的 $[v][w]^{T}$，矛盾；故 $t$ 不是分解张量，尽管它是三个分解张量之和。
    
    **2.** 基为 $e_1\wedge e_2,\ e_1\wedge e_3,\ e_2\wedge e_3$。展开得 $(e_1+e_2)\wedge(e_2+e_3)=e_1\wedge e_2+e_1\wedge e_3+e_2\wedge e_3$。由定理 3.1，$\dim\Lambda^3V=\binom{3}{3}=1$，基为 $e_1\wedge e_2\wedge e_3$。
    
    **3.** 由于 $v_1,\dots,v_k$ 线性无关，可把它们扩充为 $V$ 的基，再取对偶基中的 $f_1,\dots,f_k$ 使 $f_j(v_i)=\delta_{ij}$。对等式两边作用 $f_j\otimes\operatorname{id}:V\otimes W\to W$（$v\otimes w\mapsto f_j(v)w$），得 $w_j=0$。对每个 $j$ 成立，故所有 $w_i=0$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)
- 先修：[线性映射与矩阵](axler-linear-maps.md)
- 后续：[多线性代数与行列式](axler-determinant.md)
- 后续：[内积空间与谱定理](axler-inner-product.md)
- 相关：[特征值与上三角化](axler-eigenvalues.md)
- 相关：[凸函数](../../opt/convex-functions.md)

## 教材出处

教材：*Advanced Linear Algebra*（Steven Roman，3rd ed.，Springer GTM 135），第 11、14 章，PDF p.267–308、p.362–416；对偶与伴随另见第 3 章，PDF p.100–120。