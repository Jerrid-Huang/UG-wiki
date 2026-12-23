# 张量积与双线性型

双线性映射在每个变量上分别线性，却不是线性映射；张量积把每个双线性映射唯一地提升为线性映射，从而把双线性问题化归为线性代数。本页用泛性质构造张量积及其与线性映射的相容性，随后讨论对称幂与外幂、双线性型与二次型，并用对偶配对刻画转置与伴随。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)与[线性映射与矩阵](axler-linear-maps.md)。后续：[多线性代数与行列式](axler-determinant.md)与[内积空间与谱定理](axler-inner-product.md)。

## 1. 双线性映射与张量积的泛性质

先固定双线性映射与张量积的泛性质，这是本页所有构造的出发点。

!!! abstract "定义 1.1（双线性映射）"
    设 $V,W,U$ 是域 $\mathbb{F}$ 上的向量空间。映射 $\beta:V\times W\to U$ 称为**双线性映射**（bilinear map），若对一切 $v,v'\in V$、$w,w'\in W$ 与 $a,a'\in\mathbb{F}$ 有

    $$\beta(av+a'v',w)=a\beta(v,w)+a'\beta(v',w),\qquad \beta(v,aw+a'w')=a\beta(v,w)+a'\beta(v,w').$$

    当 $U=\mathbb{F}$ 时称 $\beta$ 为 $V\times W$ 上的**双线性型**（bilinear form）；全体双线性映射记作 $\operatorname{Bil}(V\times W;U)$。

双线性性等价于固定一个变量时对另一个变量线性；两个变量同时变化时并没有可加性。

!!! abstract "定义 1.2（张量积）"
    设 $V,W$ 是 $\mathbb{F}$-向量空间。一对 $(T,\tau)$，其中 $T$ 是向量空间、$\tau:V\times W\to T$ 是双线性映射，称为 $V$ 与 $W$ 的**张量积**（tensor product），若对任意双线性映射 $\beta:V\times W\to U$，存在唯一的线性映射 $\bar\beta:T\to U$ 使 $\beta=\bar\beta\circ\tau$。此时记 $T=V\otimes W$，$\tau(v,w)=v\otimes w$，称 $v\otimes w$ 为**分解张量**（decomposable tensor）。

泛性质把双线性问题化归为线性问题：在 $V\otimes W$ 上定义线性映射，只需给出 $V\times W$ 上的双线性规则。由泛性质，任意两个满足条件的 $(T,\tau)$ 典范同构；分解张量张成 $V\otimes W$，但一般不是基。

!!! abstract "定理 1.1（张量积的基与维数）"
    设 $V$ 有基 $e_1,\dots,e_m$，$W$ 有基 $f_1,\dots,f_n$。则 $\{e_i\otimes f_j:1\le i\le m,\ 1\le j\le n\}$ 是 $V\otimes W$ 的基，且 $\dim(V\otimes W)=mn$。

??? note "证明"
    **要证**：存在张量积模型 $T$，它以 $e_i\otimes f_j$ 为基，从而 $\dim(V\otimes W)=mn$。

    **已知**：$e_1,\dots,e_m$ 与 $f_1,\dots,f_n$ 分别是 $V,W$ 的基。

    **构造**：取向量空间 $T$，以形式符号 $e_i\otimes f_j$ 为基；对 $v=\sum_i a_ie_i$、$w=\sum_j b_jf_j$ 令 $\tau(v,w)=\sum_{i,j}a_ib_j(e_i\otimes f_j)$。由系数乘法可知 $\tau$ 双线性。

    **泛性质**：给定双线性 $\beta:V\times W\to U$，令 $\bar\beta(e_i\otimes f_j)=\beta(e_i,f_j)$ 并线性延拓，则 $\bar\beta(\tau(v,w))=\sum_{i,j}a_ib_j\beta(e_i,f_j)=\beta(v,w)$。由于 $e_i\otimes f_j$ 是 $T$ 的基，$\bar\beta$ 由这些值唯一确定。

    **结论**：$(T,\tau)$ 满足张量积的泛性质，$\{e_i\otimes f_j\}$ 是基，故 $\dim(V\otimes W)=mn$。$\square$

## 2. 张量积与线性映射

记 $\operatorname{Hom}(V,W)$ 为 $V$ 到 $W$ 的线性映射全体，它对加法与数乘构成向量空间。张量积对每个变量线性，因此线性映射可以「张量」起来；下面把双线性映射与张量积上的线性映射等同起来。

!!! abstract "定理 2.1（双线性映射与线性映射）"
    对任意 $\mathbb{F}$-向量空间 $V,W,U$，映射 $\Phi\mapsto\Phi\circ\tau$ 给出线性同构

    $$\operatorname{Hom}(V\otimes W,U)\cong\operatorname{Bil}(V\times W;U),\qquad \Phi\mapsto\big((v,w)\mapsto\Phi(v\otimes w)\big).$$

??? note "证明"
    **要证**：$\Phi\mapsto\Phi\circ\tau$ 是 $\operatorname{Hom}(V\otimes W,U)$ 到 $\operatorname{Bil}(V\times W;U)$ 的线性双射。

    **已知**：$\tau$ 是定义 1.2 中的双线性映射，$U$ 是任意向量空间。

    **线性与满射**：复合线性；满射即定义 1.2 的泛性质，每个双线性 $\beta$ 有唯一的 $\bar\beta$ 使 $\beta=\bar\beta\circ\tau$。

    **单射**：若 $\Phi\circ\tau=0$，则 $\Phi$ 在一切分解张量上为零；由定理 1.1，分解张量张成 $V\otimes W$，故 $\Phi=0$。

    **结论**：映射是线性双射，给出同构。$\square$

!!! abstract "定理 2.2（线性映射的张量积）"
    设 $S:V\to V'$、$T:W\to W'$ 是线性映射。则存在唯一的线性映射 $S\otimes T:V\otimes W\to V'\otimes W'$ 使

    $$(S\otimes T)(v\otimes w)=S(v)\otimes T(w).$$

??? note "证明"
    **要证**：存在唯一线性映射 $S\otimes T$ 在分解张量上取指定值。

    **已知**：$S:V\to V'$、$T:W\to W'$ 是线性映射。

    **构造**：映射 $\beta:V\times W\to V'\otimes W'$、$\beta(v,w)=S(v)\otimes T(w)$ 双线性，因为 $S,T$ 线性且张量积对每个变量双线性。由定义 1.2 的泛性质，存在唯一线性 $\bar\beta$ 使 $\bar\beta(v\otimes w)=S(v)\otimes T(w)$；令 $S\otimes T=\bar\beta$。

    **结论**：这样的线性映射存在且唯一。$\square$

在基 $e_i\otimes f_j$ 与 $e'_{i'}\otimes f'_{j'}$ 下，若 $S,T$ 的矩阵分别为 $A=(a_{i'i})$、$B=(b_{j'j})$，则 $S\otimes T$ 的矩阵为分块矩阵 $(a_{i'i}B)$，称为 $A$ 与 $B$ 的 **Kronecker 积**（Kronecker product）。

## 3. 对称幂与外幂

本节设 $\operatorname{char}\mathbb{F}=0$，并记 $V^{\otimes k}$ 为 $k$ 重张量积，$V^{\otimes0}=\mathbb{F}$、$V^{\otimes1}=V$。该假设使反对称张量与外幂一致；正特征时这一对应失效，须另作定义。

!!! abstract "定义 3.1（对称幂与外幂）"
    设 $\dim V=n$、$k\ge0$，$S_k$ 为 $k$ 元置换群。对 $\sigma\in S_k$ 令

    $$\sigma\cdot(v_1\otimes\cdots\otimes v_k)=v_{\sigma^{-1}(1)}\otimes\cdots\otimes v_{\sigma^{-1}(k)}.$$

    称 $t\in V^{\otimes k}$ **对称**，若 $\sigma\cdot t=t$ 对一切 $\sigma\in S_k$；称**反对称**，若 $\sigma\cdot t=\operatorname{sgn}(\sigma)t$ 对一切 $\sigma$。对称张量全体记作 $S^kV$，反对称张量全体记作 $\Lambda^kV$，分别称为**对称幂**（symmetric power）与**外幂**（exterior power）。记 $v_1\wedge\cdots\wedge v_k=\sum_{\sigma\in S_k}\operatorname{sgn}(\sigma)v_{\sigma(1)}\otimes\cdots\otimes v_{\sigma(k)}$，其中 $\operatorname{sgn}$ 为置换符号，称其为**外积**（exterior product）。

对称幂与外幂都是 $V^{\otimes k}$ 的子空间；下面的维数公式由张量基下的置换轨道计数得到。

!!! abstract "定理 3.1（两类张量的维数）"
    设 $\dim V=n$、$k\ge0$，则

    $$\dim S^kV=\binom{n+k-1}{k},\qquad \dim\Lambda^kV=\binom{n}{k}.$$

    特别地，$k>n$ 时 $\Lambda^kV=0$，且 $\Lambda^nV$ 是一维的。

??? note "证明"
    **要证**：两式给出的维数，且 $\Lambda^nV$ 一维。

    **已知**：$e_1,\dots,e_n$ 是 $V$ 的基；由定理 1.1 反复应用，$V^{\otimes k}$ 的基为 $e_{i_1}\otimes\cdots\otimes e_{i_k}$。

    **反对称情形**：对严格递增指标 $I=(i_1<\cdots<i_k)$，令 $e_I=e_{i_1}\wedge\cdots\wedge e_{i_k}$。每个 $e_I$ 是反对称张量；在张量基下，不同 $I$ 支撑在互不相交的置换轨道上，故这些 $e_I$ 线性无关。

    **张成与计数**：任一反对称张量的系数在同一轨道内只差置换符号；指标有重复时交换两个相等指标得 $t=-t$，由 $\operatorname{char}\mathbb{F}=0$ 得 $t=0$。于是反对称张量由这些 $e_I$ 张成，个数为 $\binom{n}{k}$。对称情形把严格递增指标换成非降指标 $i_1\le\cdots\le i_k$，轨道论证相同，个数为 $\binom{n+k-1}{k}$。

    **结论**：两式成立；$k>n$ 时没有严格递增指标，$\Lambda^kV=0$。$\square$

!!! abstract "定理 3.2（外幂与行列式）"
    设 $\dim V=n$。线性映射 $T:V\to V$ 诱导 $\Lambda^nT$，即其 $n$ 重张量积 $T^{\otimes n}$ 在 $\Lambda^nV$ 上的限制；存在唯一的数 $\det T$ 使

    $$\Lambda^nT=\det(T)\cdot\operatorname{id}_{\Lambda^nV}.$$

    映射 $T\mapsto\det T$ 满足 $\det(ST)=\det S\det T$、$\det I=1$；若 $T$ 在某组基下的矩阵为 $A$，则 $\det T=\det A$。

??? note "证明"
    **要证**：$\Lambda^nT$ 是数乘 $\det T\cdot\operatorname{id}$，该数乘可乘，且等于 $\det A$。

    **已知**：$\dim V=n$，$T:V\to V$ 线性，$e_1,\dots,e_n$ 是 $V$ 的基，$T^{\otimes n}$ 为反复应用定理 2.2 得到的张量幂。

    **构造**：由定理 3.1，$\Lambda^nV$ 一维。$T^{\otimes n}$ 与置换作用交换，故保持 $\Lambda^nV$；其在 $\Lambda^nV$ 上的限制必为某个数乘，记该数为 $\det T$。

    **可乘性**：由定理 2.2，$(S\otimes T)(v\otimes w)=S(v)\otimes T(w)$ 给出 $\Lambda^n(ST)=\Lambda^nS\circ\Lambda^nT$；一维空间上数乘的复合相乘，故 $\det(ST)=\det S\det T$，且 $\Lambda^nI=\operatorname{id}$ 给出 $\det I=1$。

    **矩阵公式**：写 $T(e_i)=\sum_j a_{ji}e_j$，则

    $$\Lambda^nT(e_1\wedge\cdots\wedge e_n)=\sum_{j_1,\dots,j_n}a_{j_1 1}\cdots a_{j_n n}e_{j_1}\wedge\cdots\wedge e_{j_n}.$$

    指标重复的项为零，其余项按置换重排，得系数 $\sum_{\sigma}\operatorname{sgn}(\sigma)\prod_i a_{\sigma(i),i}=\det A$。

    **结论**：$\det T$ 存在、唯一、可乘，且等于 $\det A$。$\square$

## 4. 双线性型与二次型

双线性型是取 $U=\mathbb{F}$ 的双线性映射，在选定基后由矩阵表示；二次型则通过对称双线性型来刻画。

!!! abstract "定义 4.1（双线性型的矩阵与合同）"
    设 $V$ 是有限维 $\mathbb{F}$-向量空间，$\beta:V\times V\to\mathbb{F}$ 是双线性型，$\mathcal{B}=(e_1,\dots,e_n)$ 是 $V$ 的基。称 $A=(\beta(e_i,e_j))$ 为 $\beta$ 在 $\mathcal B$ 下的**矩阵**。对 $x=\sum_ix_ie_i$、$y=\sum_jy_je_j$ 有

    $$\beta(x,y)=[x]_{\mathcal B}^{\mathrm T}A[y]_{\mathcal B}.$$

    若 $\mathcal B'=(e'_1,\dots,e'_n)$ 是另一组基，$P$ 满足 $e'_j=\sum_ip_{ij}e_i$，则 $\beta$ 在 $\mathcal B'$ 下的矩阵为 $P^{\mathrm T}AP$。若存在可逆 $P$ 使两个矩阵满足这一关系，称它们**合同**（congruent）；合同变换保持秩（乘以可逆矩阵不改变秩）。

!!! abstract "定义 4.2（二次型）"
    设 $V$ 是 $\mathbb{F}$-向量空间。映射 $q:V\to\mathbb{F}$ 称为**二次型**（quadratic form），若 $q(av)=a^2q(v)$ 对一切 $a\in\mathbb{F}$、$v\in V$ 成立，且

    $$\beta_q(u,v)=q(u+v)-q(u)-q(v)$$

    是 $V$ 上的对称双线性型。

!!! abstract "定理 4.1（极化恒等式）"
    设 $\operatorname{char}\mathbb{F}\ne2$。则 $q\mapsto\beta_q$ 是 $V$ 上二次型与对称双线性型之间的一一对应，逆映射为 $\beta\mapsto q_\beta$，其中 $q_\beta(v)=\frac12\beta(v,v)$。

??? note "证明"
    **要证**：$q\mapsto\beta_q$ 与 $\beta\mapsto q_\beta$ 互为逆。

    **已知**：$\operatorname{char}\mathbb{F}\ne2$，$q$ 是二次型，$\beta$ 是对称双线性型。

    **第一步**：若 $q$ 是二次型，则

    $$q_{\beta_q}(v)=\frac12\beta_q(v,v)=\frac12\big(q(2v)-2q(v)\big)=\frac12\big(4q(v)-2q(v)\big)=q(v).$$

    **第二步**：若 $\beta$ 是对称双线性型，则 $q_\beta(av)=a^2q_\beta(v)$，且

    $$\beta_{q_\beta}(u,v)=\frac12\big[\beta(u+v,u+v)-\beta(u,u)-\beta(v,v)\big]=\beta(u,v).$$

    **结论**：两映射互为逆，$q$ 与对称双线性型一一对应。$\square$

在 $\operatorname{char}\mathbb{F}=2$ 时 $\beta_q(v,v)=0$，对称双线性型不能还原 $q$，因此二次型必须与双线性型分开处理。

## 5. 对偶、转置与伴随

对偶空间把双线性配对变成线性泛函的取值，从而给出转置；配上非退化双线性型后，转置的「对偶版本」就是伴随。

!!! abstract "定义 5.1（对偶空间与对偶配对）"
    设 $V$ 是有限维 $\mathbb{F}$-向量空间。**对偶空间**（dual space）$V^*=\operatorname{Hom}(V,\mathbb{F})$，其元素称为**线性泛函**（linear functional）。对 $f\in V^*$、$v\in V$ 记 $\langle f,v\rangle=f(v)$；配对 $\langle\cdot,\cdot\rangle:V^*\times V\to\mathbb{F}$ 是双线性的，并由泛性质诱导线性泛函 $V^*\otimes V\to\mathbb{F}$。若 $e_1,\dots,e_n$ 是 $V$ 的基，则存在对偶基 $e^1,\dots,e^n\in V^*$ 满足 $e^i(e_j)=\delta_{ij}$，其中 $\delta_{ij}$ 为 Kronecker 符号。

!!! abstract "定理 5.1（Hom 与张量积）"
    设 $V,W$ 有限维。线性映射

    $$\Phi:V^*\otimes W\to\operatorname{Hom}(V,W),\qquad f\otimes w\mapsto\big(v\mapsto f(v)w\big)$$

    是同构。

??? note "证明"
    **要证**：$\Phi$ 良定义且为双射。

    **已知**：$V,W$ 有限维。

    **良定义**：$(f,w)\mapsto(v\mapsto f(v)w)$ 是 $V^*\times W\to\operatorname{Hom}(V,W)$ 的双线性映射，由定义 1.2 的泛性质诱导线性 $\Phi$。

    **单射**：取 $W$ 的基 $w_1,\dots,w_n$。由定理 1.1，任意 $t\in V^*\otimes W$ 唯一写成 $\sum_jf_j\otimes w_j$。若 $\Phi(t)=0$，则 $\sum_jf_j(v)w_j=0$ 对一切 $v$ 成立；由 $w_j$ 线性无关得 $f_j=0$，故 $t=0$。

    **满射**：由对偶基 $\dim V^*=\dim V$，由矩阵表示 $\dim\operatorname{Hom}(V,W)=(\dim V)(\dim W)$；故 $\dim(V^*\otimes W)=(\dim V)(\dim W)=\dim\operatorname{Hom}(V,W)$，单射的线性映射在等维空间之间为同构。

    **结论**：$\Phi$ 是同构。$\square$

!!! abstract "定义 5.2（转置与非退化双线性型）"
    设 $T:V\to W$ 线性，其**转置**（transpose）$T^{t}:W^*\to V^*$ 定义为 $(T^{t}f)(v)=f(Tv)$。称双线性型 $\beta$ 为**非退化**（nondegenerate），若 $\beta(v,w)=0$ 对一切 $w$ 蕴含 $v=0$，且 $\beta(v,w)=0$ 对一切 $v$ 蕴含 $w=0$；有限维时这等价于 $u\mapsto\beta(\cdot,u)$ 是同构（Riesz 映射）。若 $V,W$ 各配有非退化双线性型 $\beta_V,\beta_W$，则线性映射 $T^*:W\to V$ 若满足

    $$\beta_W(Tv,w)=\beta_V(v,T^*w)\qquad(v\in V,\ w\in W)$$

    就称为 $T$ 的**伴随**（adjoint）。

!!! abstract "定理 5.2（转置与伴随的基本性质）"
    设 $V,W$ 有限维。

    1. 对可复合的线性映射，转置反变：$(ST)^{t}=T^{t}S^{t}$；在对偶基下，$T^{t}$ 的矩阵是 $T$ 的矩阵的转置。
    2. 若 $\beta_V,\beta_W$ 非退化，则每个 $T:V\to W$ 有唯一伴随 $T^*:W\to V$；在复合有意义时 $(ST)^*=T^*S^*$。

??? note "证明"
    **要证**：转置的反变性与矩阵表示；非退化双线性型下伴随的存在唯一性与反变性。

    **已知**：$V,W$ 有限维；在 (2) 中 $\beta_V,\beta_W$ 非退化。取 $V$ 的基 $e_1,\dots,e_m$ 与 $W$ 的基 $f_1,\dots,f_n$，以及各自的对偶基。

    **转置**：对 $f\in W^*$、$v\in V$，$((ST)^{t}f)(v)=f(STv)=(S^{t}f)(Tv)=(T^{t}S^{t}f)(v)$，故 $(ST)^t=T^tS^t$。若 $T$ 在基 $e_j$ 与 $f_i$ 下的矩阵为 $A=(a_{ij})$，则 $(T^t f^i)(e_j)=f^i(Te_j)=a_{ij}$，即 $T^t$ 在对偶基下的矩阵为 $A^{\mathrm T}$。

    **伴随的存在唯一性**：固定 $w\in W$，映射 $v\mapsto\beta_W(Tv,w)$ 是 $V$ 上的线性泛函。非退化性使 Riesz 映射 $u\mapsto\beta_V(\cdot,u)$ 为 $V\to V^*$ 的同构，故存在唯一 $T^*w\in V$ 使 $\beta_V(v,T^*w)=\beta_W(Tv,w)$ 对一切 $v$；由唯一性，$w\mapsto T^*w$ 良定义，再由等式两边对 $w$ 线性得 $T^*$ 线性。

    **伴随的反变性**：设 $T:V\to W$、$S:W\to U$，并设 $U$ 配有非退化双线性型 $\beta_U$。对 $u\in U$，

    $$\beta_V(v,(ST)^*u)=\beta_U(STv,u)=\beta_U(S(Tv),u)=\beta_W(Tv,S^*u)=\beta_V(v,T^*S^*u),$$

    由存在唯一性得 $(ST)^*=T^*S^*$。

    **结论**：两条性质成立。$\square$

对 $T:V\to V$，在标准正交基下，实内积空间中 $T^*$ 的矩阵为 $A^{\mathrm T}$，复内积空间中为共轭转置 $A^{*}$（即伴随的矩阵）；内积空间的定义见[内积空间与谱定理](axler-inner-product.md)。

## 例题

!!! example "例 1（分解张量的判定）"
    设 $V=W=\mathbb R^2$，基为 $e_1,e_2$ 与 $f_1,f_2$。判断

    $$t=(e_1+e_2)\otimes(f_1+f_2),\qquad t'=e_1\otimes f_1+e_2\otimes f_2$$

    是否都是分解张量，并写出 $t$ 在基 $e_i\otimes f_j$ 下的系数矩阵。

??? note "解答"
    由定理 1.1，分解张量可用基 $e_i\otimes f_j$ 的系数矩阵判断。$t$ 展开为 $e_1\otimes f_1+e_1\otimes f_2+e_2\otimes f_1+e_2\otimes f_2$，系数矩阵为

    $$\begin{pmatrix}1&1\\1&1\end{pmatrix},$$

    秩为 $1$，且 $t$ 本身已是分解张量。$t'$ 的系数矩阵是单位矩阵，秩为 $2$；若 $t'=v\otimes w$，则其系数矩阵是列向量 $[v]$ 与行向量 $[w]^{\mathrm T}$ 的乘积，秩至多 $1$，矛盾，故 $t'$ 不是分解张量。两个分解张量之和可以不是分解张量，所以分解张量不构成子空间。$\square$

!!! example "例 2（二次型的极化）"
    设 $q:\mathbb R^2\to\mathbb R$，$q(x,y)=x^2+2xy+3y^2$。求 $\beta_q$ 在标准基 $(1,0),(0,1)$ 下的矩阵与秩，并验证 $q(v)=\frac12\beta_q(v,v)$。

??? note "解答"
    由定义 4.2，

    $$\beta_q((x_1,y_1),(x_2,y_2))=q(x_1+x_2,y_1+y_2)-q(x_1,y_1)-q(x_2,y_2)=2x_1x_2+2x_1y_2+2y_1x_2+6y_1y_2.$$

    故 $\beta_q$ 的矩阵为

    $$\begin{pmatrix}2&2\\2&6\end{pmatrix},$$

    其行列式为 $12-4=8\ne0$，秩为 $2$。取 $v=(x,y)$，则 $\frac12\beta_q(v,v)=\frac12(2x^2+4xy+6y^2)=x^2+2xy+3y^2=q(v)$。$\square$

## 习题

1. 在 $V=\mathbb R^3$ 中取标准基 $e_1,e_2,e_3$，写出 $\Lambda^2V$ 的一组基，计算 $(e_1+e_2)\wedge(e_2+e_3)$，并求 $\dim\Lambda^3V$。
2. 设 $V,W$ 是有限维向量空间，$v_1,\dots,v_k\in V$ 线性无关。证明：若 $\sum_{i=1}^kv_i\otimes w_i=0$，则所有 $w_i=0$。

??? note "习题答案"
    **1.** $\Lambda^2V$ 的基为 $e_1\wedge e_2,e_1\wedge e_3,e_2\wedge e_3$。展开得 $(e_1+e_2)\wedge(e_2+e_3)=e_1\wedge e_2+e_1\wedge e_3+e_2\wedge e_3$（$e_2\wedge e_2=0$）。由定理 3.1，$\dim\Lambda^3V=\binom{3}{3}=1$，基为 $e_1\wedge e_2\wedge e_3$。

    **2.** 把 $v_1,\dots,v_k$ 扩充为 $V$ 的基，取对偶基中的 $f_1,\dots,f_k$ 使 $f_j(v_i)=\delta_{ij}$。对等式两边作用由 $g_j(v\otimes w)=f_j(v)w$ 诱导的线性映射 $g_j:V\otimes W\to W$，得 $w_j=0$。对每个 $j$ 成立，故所有 $w_i=0$。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)
- 后续：[多线性代数与行列式](axler-determinant.md)、[内积空间与谱定理](axler-inner-product.md)
- 本页对照：[特征值与上三角化](axler-eigenvalues.md)
- 推广与应用：[二次型、合同变换与惯性定理](quadratic-forms-inertia.md)、[双线性函数、辛形式与 Hermite 型](bilinear-forms.md)、[凸函数](../opt/convex-functions.md)
