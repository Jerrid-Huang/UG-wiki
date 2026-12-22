# 内积空间与谱定理

向量空间只记录了加法与标量乘法，丢掉了长度与角度。本页设 $\mathbb{F}=\mathbb{R}$ 或 $\mathbb{C}$，在 $\mathbb{F}$ 上的向量空间中引入内积、范数、正交与标准正交基，证明 Gram–Schmidt 与正交直和分解；再把工具推到算子上，用伴随与谱定理刻画可标准正交对角化的算子，并以正算子、奇异值分解与极分解收束。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、直和）与[线性映射与矩阵](axler-linear-maps.md)（算子、矩阵表示）。后续：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md) 与[最小二乘问题](../numerical-linear-algebra/least-squares.md)；量子力学里的内积记号见[形式体系与态矢量](../../physics/qm/formalism.md)。

## 1. 内积、范数与 Cauchy–Schwarz

$\mathbb{R}^n$ 的点积 $x\cdot y=\sum x_ky_k$ 满足 $x\cdot x=\|x\|^2$；复空间必须取共轭，否则 $z_1^2+\dots+z_n^2$ 可能为负。抽象出点积的公理即得内积。

!!! abstract "定义 1.1（内积与内积空间）"
    设 $V$ 是 $\mathbb{F}$ 上的向量空间。函数 $\langle\cdot,\cdot\rangle:V\times V\to\mathbb{F}$ 若对一切 $u,v,w\in V$、$\lambda\in\mathbb{F}$ 满足：

    - 正性 $\langle v,v\rangle\ge0$，且 $\langle v,v\rangle=0$ 当且仅当 $v=0$；
    - 第一变量加性 $\langle u+v,w\rangle=\langle u,w\rangle+\langle v,w\rangle$ 与齐性 $\langle\lambda u,v\rangle=\lambda\langle u,v\rangle$；
    - 共轭对称 $\langle u,v\rangle=\overline{\langle v,u\rangle}$，

    则称它是 $V$ 上的**内积**（inner product），称 $V$ 连同该内积为**内积空间**（inner product space）。$\mathbb{F}=\mathbb{R}$ 时共轭可去掉，即 $\langle u,v\rangle=\langle v,u\rangle$。

例如 $\mathbb{F}^n$ 上的标准内积 $\langle w,z\rangle=\sum w_k\overline{z_k}$，以及连续函数空间 $C[-1,1]$ 上的 $\langle f,g\rangle=\int_{-1}^1fg$。共轭对称与第一变量线性推出内积对第二变量共轭线性：$\langle u,\lambda v\rangle=\bar\lambda\langle u,v\rangle$。

!!! abstract "定义 1.2（范数与正交）"
    对 $v\in V$，称 $\|v\|=\sqrt{\langle v,v\rangle}$ 为 $v$ 的**范数**（norm）。若 $\langle u,v\rangle=0$，称 $u,v$ **正交**（orthogonal），记作 $u\perp v$。$V$ 中的一组向量称为**标准正交**（orthonormal）的，若它们两两正交且范数都为 $1$；若它们还构成 $V$ 的一组基，则称为**标准正交基**（orthonormal basis）。

于是 $\|\lambda v\|=|\lambda|\,\|v\|$、$\|v\|=0\iff v=0$，且 $\|u+v\|^2=\|u\|^2+\|v\|^2$ 当且仅当 $u\perp v$（勾股定理）。

!!! abstract "定理 1.1（Cauchy–Schwarz 不等式）"
    设 $u,v\in V$，则 $|\langle u,v\rangle|\le\|u\|\,\|v\|$，且等号成立当且仅当 $u,v$ 中一个是另一个的标量倍。

??? note "证明"
    **要证**：对一切 $u,v$ 有 $|\langle u,v\rangle|\le\|u\|\,\|v\|$，且等号只在两者共线时取到。

    **已知**：定义 1.1；当 $v\ne0$ 时 $\|v\|^2=\langle v,v\rangle>0$。

    **第一步（$v=0$ 的情形）**：两边都是 $0$，不等式成立；此时 $v$ 是 $u$ 的标量倍，等号条件也成立。

    **第二步（作正交分解）**：设 $v\ne0$，令 $c=\langle u,v\rangle/\|v\|^2$、$w=u-cv$。则 $\langle w,v\rangle=\langle u,v\rangle-c\langle v,v\rangle=0$，即 $u=cv+w$ 且 $w\perp v$。

    **第三步（展开范数）**：$\|u\|^2=\langle cv+w,cv+w\rangle=|c|^2\|v\|^2+\|w\|^2$（交叉项为 $0$），故 $\|u\|^2\ge|\langle u,v\rangle|^2/\|v\|^2$。

    **结论**：两边乘 $\|v\|^2$ 再开方即得不等式；等号成立当且仅当 $w=0$，即 $u=cv$。$\square$

## 2. 正交基与 Gram–Schmidt

标准正交基把坐标计算变成内积计算：若 $e_1,\dots,e_n$ 是标准正交基，则每个 $v$ 唯一写成 $v=\sum_{k=1}^n\langle v,e_k\rangle e_k$，且 $\|v\|^2=\sum_{k=1}^n|\langle v,e_k\rangle|^2$（Parseval 等式）。

!!! abstract "定理 2.1（Gram–Schmidt 正交化）"
    设 $v_1,\dots,v_m$ 是 $V$ 中线性无关的向量组。令 $f_1=v_1$，对 $k\ge2$ 归纳地令

    $$f_k=v_k-\frac{\langle v_k,f_1\rangle}{\|f_1\|^2}f_1-\dots-\frac{\langle v_k,f_{k-1}\rangle}{\|f_{k-1}\|^2}f_{k-1},\qquad e_k=\frac{f_k}{\|f_k\|}.$$

    则 $e_1,\dots,e_m$ 是标准正交组，且 $\operatorname{span}(v_1,\dots,v_k)=\operatorname{span}(e_1,\dots,e_k)$ 对每个 $k$ 成立。特别地，有限维内积空间必有标准正交基，而任意标准正交组都可延拓成标准正交基。

??? note "证明"
    **要证**：对每个 $k$，$e_1,\dots,e_k$ 标准正交且与 $v_1,\dots,v_k$ 张成同一子空间。

    **已知**：$v_1,\dots,v_m$ 线性无关；内积对第一变量线性、对第二变量共轭线性。

    **第一步（$k=1$）**：$e_1=f_1/\|f_1\|$ 的范数为 $1$，且 $e_1$ 与 $v_1$ 只差非零倍数，故张成相同。

    **第二步（归纳）**：设结论对 $k-1$ 成立。因 $v_k\notin\operatorname{span}(v_1,\dots,v_{k-1})=\operatorname{span}(f_1,\dots,f_{k-1})$，有 $f_k\ne0$，故 $e_k$ 有定义、范数为 $1$。对 $j<k$，

    $$\langle f_k,f_j\rangle=\langle v_k,f_j\rangle-\frac{\langle v_k,f_j\rangle}{\|f_j\|^2}\|f_j\|^2=0,$$

    故 $e_k\perp e_j$，$e_1,\dots,e_k$ 标准正交。

    **第三步（张成）**：由公式，$f_k$ 与 $v_k$ 只差前 $k-1$ 个 $f_j$ 的组合，故 $\operatorname{span}(e_1,\dots,e_k)\subseteq\operatorname{span}(v_1,\dots,v_k)$；两边维数都是 $k$，故相等。

    **结论**：归纳完成；取 $v_1,\dots,v_m$ 为 $V$ 的一组基即得标准正交基；若已有标准正交组，先扩充为基再用同一过程，即得包含它的标准正交基。$\square$

## 3. 正交补与正交投影

!!! abstract "定义 3.1（正交补）"
    设 $V$ 是内积空间，$U\subseteq V$。令 $U^\perp=\{v\in V:\langle u,v\rangle=0\ \text{对一切}\ u\in U\}$，称为 $U$ 的**正交补**（orthogonal complement）。它是 $V$ 的子空间；若 $G\subseteq H\subseteq V$，则 $H^\perp\subseteq G^\perp$。

!!! abstract "定理 3.1（正交直和分解）"
    设 $V$ 是有限维内积空间，$U$ 是 $V$ 的子空间，则 $V=U\oplus U^\perp$，从而 $\dim U^\perp=\dim V-\dim U$。

??? note "证明"
    **要证**：每个 $v\in V$ 都能唯一写成 $u+w$，其中 $u\in U$、$w\in U^\perp$。

    **已知**：$U$ 有限维，取它的标准正交基 $e_1,\dots,e_m$（定理 2.1）。

    **第一步（存在性）**：令 $u=\sum_{k=1}^m\langle v,e_k\rangle e_k$、$w=v-u$。则 $u\in U$，且对每个 $j$，$\langle w,e_j\rangle=\langle v,e_j\rangle-\langle v,e_j\rangle=0$，故 $w$ 与 $U$ 的标准正交基正交，从而 $w\in U^\perp$。

    **第二步（唯一性）**：若 $v=u+w=u'+w'$，则 $u-u'=w'-w\in U\cap U^\perp$；而 $x\in U\cap U^\perp$ 给出 $\langle x,x\rangle=0$，故 $x=0$。于是 $u=u'$、$w=w'$。

    **结论**：$V=U\oplus U^\perp$，对直和取维数即得 $\dim U^\perp=\dim V-m$。$\square$

!!! abstract "定理 3.2（正交投影与最佳逼近）"
    设 $V$ 是有限维内积空间，$U$ 是 $V$ 的子空间。对 $v\in V$，按定理 3.1 唯一写成 $v=u+w$（$u\in U$，$w\in U^\perp$），令 $P_Uv=u$，称为 $v$ 在 $U$ 上的**正交投影**（orthogonal projection）。则对一切 $u\in U$，

    $$\|v-P_Uv\|\le\|v-u\|,$$

    等号成立当且仅当 $u=P_Uv$。

??? note "证明"
    **要证**：$v-P_Uv$ 到 $U$ 中任一点的范数都不小于 $\|v-P_Uv\|$。

    **已知**：$v-P_Uv\in U^\perp$，而 $u-P_Uv\in U$。

    **第一步（正交分解）**：$v-u=(v-P_Uv)+(P_Uv-u)$，两项分别属于 $U^\perp$ 与 $U$，故正交。

    **第二步（勾股定理）**：$\|v-u\|^2=\|v-P_Uv\|^2+\|P_Uv-u\|^2\ge\|v-P_Uv\|^2$。

    **结论**：两边开方得不等式；等号成立当且仅当 $P_Uv=u$。$\square$

## 4. 伴随与谱定理

从本节起设 $V,W$ 是有限维内积空间。

!!! abstract "定义 4.1（伴随）"
    设 $T\in\mathcal{L}(V,W)$。存在唯一的 $T^*\in\mathcal{L}(W,V)$ 使

    $$\langle Tv,w\rangle=\langle v,T^*w\rangle\qquad(v\in V,\ w\in W),$$

    称 $T^*$ 为 $T$ 的**伴随**（adjoint）。

在标准正交基 $e_1,\dots,e_n$ 与 $f_1,\dots,f_m$ 下，$\mathcal{M}(T^*)$ 是 $\mathcal{M}(T)$ 的共轭转置；伴随还满足 $(S+T)^*=S^*+T^*$、$(\lambda T)^*=\bar\lambda T^*$、$(T^*)^*=T$、$(ST)^*=T^*S^*$。

!!! abstract "定义 4.2（自伴与正规）"
    设 $T\in\mathcal{L}(V)$。若 $T=T^*$，称 $T$ **自伴**（self-adjoint）；若 $TT^*=T^*T$，称 $T$ **正规**（normal）。

自伴算子之于算子，犹如实数之于复数。

!!! abstract "引理 4.1（自伴算子的特征值）"
    设 $T$ 是 $V$ 上的自伴算子，则 $T$ 的每个特征值都是实数。

??? note "证明"
    **要证**：若 $T=T^*$ 且 $Tv=\lambda v$（$v\ne0$），则 $\lambda=\bar\lambda$。

    **第一步**：$\lambda\|v\|^2=\langle\lambda v,v\rangle=\langle Tv,v\rangle=\langle v,Tv\rangle=\langle v,\lambda v\rangle=\bar\lambda\|v\|^2$。

    **结论**：$\|v\|^2>0$，故 $\lambda=\bar\lambda$，即 $\lambda\in\mathbb{R}$。$\square$

!!! abstract "定理 4.1（谱定理）"
    设 $T\in\mathcal{L}(V)$。若 $\mathbb{F}=\mathbb{C}$ 且 $T$ 正规，或 $\mathbb{F}=\mathbb{R}$ 且 $T$ 自伴，则 $V$ 存在由 $T$ 的特征向量组成的标准正交基；等价地，$T$ 关于某组标准正交基有对角矩阵。反之，关于某组标准正交基有对角矩阵的算子必正规；若该对角矩阵为实对角矩阵，则它自伴。

??? note "证明"
    **要证**：复正规情形与实自伴情形都能在标准正交基下对角化。

    **已知**：Schur 定理（[欧氏空间与酉空间](euclidean-unitary-space.md)的定理 5.1）：有限维复内积空间上每个算子关于某组标准正交基有上三角矩阵；正规算子满足 $\|Tw\|=\|T^*w\|$ 对一切 $w$ 成立（因 $\langle T^*Tw,w\rangle=\langle TT^*w,w\rangle$）。

    **第一步（复正规情形，取 Schur 基）**：设 $e_1,\dots,e_n$ 标准正交且矩阵为上三角 $(a_{jk})$。由上三角性 $Te_1=a_{11}e_1$，故 $\|Te_1\|^2=|a_{11}|^2$；而 $T^*e_1$ 的坐标是矩阵第一行的共轭，故 $\|T^*e_1\|^2=\sum_j|a_{1j}|^2$。由正规性两式相等，得 $a_{12}=\dots=a_{1n}=0$。此时 $Te_2=a_{22}e_2$，同法得第二行除对角元外全为 $0$；依次下去，矩阵为对角矩阵。

    **第二步（实自伴情形）**：实自伴算子的特征值全为实数（引理 4.1），由[特征值与上三角化](axler-eigenvalues.md)的定理 4.2，其极小多项式的零点全为特征值，故只有实根并分解为一次因式之积；再由[特征值与上三角化](axler-eigenvalues.md)的定理 5.3，$T$ 关于某组基有上三角矩阵。对该基作 Gram–Schmidt（定理 2.1）得到标准正交基，且各 $\operatorname{span}(e_1,\dots,e_k)$ 在 $T$ 下不变，故矩阵仍上三角；它是实矩阵且等于其转置（因 $T=T^*$），上三角且对称迫使非对角元全为 $0$。

    **第三步（逆命题）**：若 $T$ 关于标准正交基有对角矩阵，则 $T^*$ 关于同一组基的矩阵是对角矩阵的共轭转置，仍为对角矩阵；对角矩阵两两交换，故 $T$ 正规；实对角矩阵的共轭转置就是它自己，故 $T$ 自伴。

    **结论**：两个方向都成立，谱定理得证。$\square$

在复空间上，正规算子恰是能在标准正交基下对角化的算子；谱定理也可表述为：$V$ 是 $T$ 的两两正交的特征子空间的直和，$T$ 在每个特征子空间上都是数乘。

## 5. 正算子

!!! abstract "定义 5.1（正算子）"
    $T\in\mathcal{L}(V)$ 称为**正算子**（positive operator），若 $T$ 自伴且 $\langle Tv,v\rangle\ge0$ 对一切 $v\in V$ 成立。若 $R^2=T$ 且 $R$ 为正算子，称 $R$ 为 $T$ 的**正平方根**（positive square root）。

!!! abstract "定理 5.1（正算子的刻画）"
    设 $T\in\mathcal{L}(V)$，则下列条件等价：(a) $T$ 是正算子；(b) $T$ 自伴且所有特征值非负；(c) 关于某组标准正交基，$T$ 的矩阵是对角元非负的对角矩阵；(d) $T$ 有正平方根。

??? note "证明"
    **要证**：$(a)\Rightarrow(b)\Rightarrow(c)\Rightarrow(d)\Rightarrow(a)$。

    **已知**：谱定理 4.1；正算子自伴（定义 5.1）。

    **第一步（$(a)\Rightarrow(b)$）**：设 $Tv=\lambda v$、$v\ne0$，则 $0\le\langle Tv,v\rangle=\lambda\|v\|^2$，故 $\lambda\ge0$。

    **第二步（$(b)\Rightarrow(c)$）**：由谱定理 4.1 取特征向量组成的标准正交基 $e_1,\dots,e_n$，对应特征值 $\lambda_k\ge0$，矩阵为 $\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。

    **第三步（$(c)\Rightarrow(d)$）**：令 $Re_k=\sqrt{\lambda_k}e_k$ 并线性延拓；$R$ 在该基下是对角元非负的对角矩阵，故为正算子，且 $R^2e_k=\lambda_ke_k=Te_k$，即 $R^2=T$。

    **第四步（$(d)\Rightarrow(a)$）**：设 $T=R^2$ 且 $R$ 为正算子，则 $T^*=R^*R^*=R^2=T$ 自伴，且 $\langle Tv,v\rangle=\langle R^2v,v\rangle=\langle Rv,Rv\rangle=\|Rv\|^2\ge0$。

    **结论**：四条条件首尾相连，故全体等价。$\square$

正算子 $T$ 的正平方根唯一：$R$ 与 $T$ 可交换，故保持各特征子空间；在每个特征子空间上 $R^2=\lambda_kI$，正性迫使 $R=\sqrt{\lambda_k}I$。记 $\sqrt T$ 为此唯一正平方根。又 $T^*T$ 自伴且 $\langle T^*Tv,v\rangle=\|Tv\|^2\ge0$，故为正算子。

## 6. 极分解与奇异值

!!! abstract "定义 6.1（等距与酉算子）"
    $S\in\mathcal{L}(V,W)$ 称为**等距**（isometry），若 $\|Sv\|=\|v\|$ 对一切 $v\in V$ 成立；等价地 $S^*S=I$，此时还有 $\langle Su,Sv\rangle=\langle u,v\rangle$。$V$ 上的算子 $S$ 称为**酉算子**（unitary operator），若它是可逆等距，等价地 $S^*S=SS^*=I$，即 $S^{-1}=S^*$。

!!! abstract "定义 6.2（奇异值）"
    设 $T\in\mathcal{L}(V,W)$，$\dim V=n$。$T^*T$ 是正算子，其 $n$ 个特征值（计重数）非负，记为 $s_1^2\ge\dots\ge s_n^2\ge0$；称 $s_k=\sqrt{s_k^2}$ 为 $T$ 的**奇异值**（singular value），按降序排列。正奇异值的个数等于 $\dim\operatorname{range}T$，若 $T$ 可逆则奇异值全为正。

!!! abstract "定理 6.1（奇异值分解）"
    设 $T\in\mathcal{L}(V,W)$ 的正奇异值为 $s_1,\dots,s_m$。则存在 $V$ 中的标准正交组 $e_1,\dots,e_m$ 与 $W$ 中的标准正交组 $f_1,\dots,f_m$，使

    $$Tv=s_1\langle v,e_1\rangle f_1+\dots+s_m\langle v,e_m\rangle f_m\qquad(v\in V).$$

??? note "证明"
    **要证**：用 $T^*T$ 的特征向量标准正交基把 $T$ 写成上述形式。

    **已知**：$T^*T$ 正，故由谱定理 4.1 存在 $V$ 的标准正交基 $e_1,\dots,e_n$ 使 $T^*Te_k=s_k^2e_k$，其中 $s_1^2\ge\dots\ge s_n^2\ge0$。

    **第一步（构造 $f_k$）**：对 $k\le m$ 令 $f_k=Te_k/s_k$。则当 $j,k\le m$ 时

    $$\langle f_j,f_k\rangle=\frac{1}{s_js_k}\langle Te_j,Te_k\rangle=\frac{1}{s_js_k}\langle e_j,T^*Te_k\rangle=\frac{s_k}{s_j}\langle e_j,e_k\rangle=\delta_{jk},$$

    故 $f_1,\dots,f_m$ 是 $W$ 中的标准正交组。

    **第二步（零奇异值）**：若 $k>m$，则 $s_k=0$，$T^*Te_k=0$，于是 $\|Te_k\|^2=\langle T^*Te_k,e_k\rangle=0$，即 $Te_k=0$。

    **第三步（展开）**：对 $v=\sum_{k=1}^n\langle v,e_k\rangle e_k$ 用线性性与第一步的记号，

    $$Tv=\sum_{k=1}^n\langle v,e_k\rangle Te_k=\sum_{k=1}^m s_k\langle v,e_k\rangle f_k.$$

    **结论**：所构造的 $e_k$ 与 $f_k$ 给出 $T$ 的奇异值分解。$\square$

!!! abstract "定理 6.2（极分解）"
    设 $T\in\mathcal{L}(V)$，则存在酉算子 $S\in\mathcal{L}(V)$ 使 $T=S\sqrt{T^*T}$。

??? note "证明"
    **要证**：把 $T$ 的奇异值分解拆成「酉算子 × 正算子」两个因子。

    **已知**：定理 6.1 给出 $Tv=\sum_{k\le m}s_k\langle v,e_k\rangle f_k$；而 $\sqrt{T^*T}\,v=\sum_{k\le m}s_k\langle v,e_k\rangle e_k$（在 $T^*T$ 的特征向量标准正交基上逐点开方）。

    **第一步（延拓成酉算子）**：把 $e_1,\dots,e_m$ 与 $f_1,\dots,f_m$ 分别延拓为 $V$ 的标准正交基 $e_1,\dots,e_n$ 与 $f_1,\dots,f_n$（定理 2.1），定义 $S$ 使 $Se_k=f_k$。则 $\|Sv\|^2=\sum_k|\langle v,e_k\rangle|^2=\|v\|^2$，故 $S$ 是等距；等距是单射，有限维空间上单射即同构，故 $S$ 是酉算子。

    **第二步（复合）**：$S\sqrt{T^*T}\,v=S\big(\sum_{k\le m}s_k\langle v,e_k\rangle e_k\big)=\sum_{k\le m}s_k\langle v,e_k\rangle f_k=Tv$。

    **结论**：$T=S\sqrt{T^*T}$，其中 $S$ 酉。$\square$

## 例题

!!! example "例 1（对二次多项式空间作 Gram–Schmidt）"
    在二次多项式空间 $\mathcal{P}_2(\mathbb{R})$ 上取内积 $\langle p,q\rangle=\int_{-1}^1pq$，对基 $1,x,x^2$ 作 Gram–Schmidt，求一组标准正交基。

??? note "解答"
    **目标**：把 $1,x,x^2$ 变成同一内积下的标准正交基。

    **第一步**：$f_1=1$，$\|f_1\|^2=\int_{-1}^1 1=2$；$\langle x,1\rangle=\int_{-1}^1t\,dt=0$，故 $f_2=x$，$\|f_2\|^2=\frac23$。

    **第二步**：$\langle x^2,1\rangle=\frac23$、$\langle x^2,x\rangle=0$，故

    $$f_3=x^2-\frac{\langle x^2,1\rangle}{\|1\|^2}\cdot1=x^2-\frac13,\qquad \|f_3\|^2=\int_{-1}^1\Big(t^2-\frac13\Big)^2dt=\frac{8}{45}.$$

    **结论**：由定理 2.1，标准正交基为 $\dfrac1{\sqrt2},\ \sqrt{\dfrac32}\,x,\ \sqrt{\dfrac{45}{8}}\Big(x^2-\dfrac13\Big)$。$\square$

!!! example "例 2（四维到三维线性映射的奇异值分解）"
    设 $T\in\mathcal{L}(\mathbb{F}^4,\mathbb{F}^3)$ 由 $T(x_1,x_2,x_3,x_4)=(-5x_4,\,0,\,x_1+x_2)$ 定义，求它的奇异值分解。

??? note "解答"
    **目标**：找出正奇异值以及标准正交组 $e_1,e_2$、$f_1,f_2$，使 $Tv=s_1\langle v,e_1\rangle f_1+s_2\langle v,e_2\rangle f_2$。

    **第一步（算 $T^*T$）**：$T$ 的矩阵为 $\begin{pmatrix}0&0&0&-5\\0&0&0&0\\1&1&0&0\end{pmatrix}$，故

    $$T^*T=\begin{pmatrix}1&1&0&0\\1&1&0&0\\0&0&0&0\\0&0&0&25\end{pmatrix},$$

    其特征值为 $25,2,0,0$。

    **第二步（取特征向量）**：$25$ 与 $2$ 都是单重特征值，正奇异值为 $s_1=5$、$s_2=\sqrt2$；取单位特征向量

    $$e_1=(0,0,0,1),\qquad e_2=\Big(\tfrac{1}{\sqrt2},\tfrac{1}{\sqrt2},0,0\Big).$$

    **第三步（取 $f_k$）**：$f_1=Te_1/5=(-1,0,0)$，$f_2=Te_2/\sqrt2=(0,0,1)$，二者标准正交。

    **结论**：对一切 $v\in\mathbb{F}^4$，

    $$Tv=5\langle v,e_1\rangle(-1,0,0)+\sqrt2\,\langle v,e_2\rangle(0,0,1)=(-5x_4,\,0,\,x_1+x_2),$$

    这就是 $T$ 的奇异值分解。$\square$

## 习题

1. 设 $e_1,\dots,e_m$ 是 Gram–Schmidt 对线性无关组 $v_1,\dots,v_m$ 输出的标准正交组。证明 $\langle v_k,e_k\rangle>0$ 对每个 $k$ 成立。
2. 设 $S\in\mathcal{L}(\mathbb{R}^2)$ 是逆时针旋转 $\theta$：$S(x,y)=(x\cos\theta-y\sin\theta,\ x\sin\theta+y\cos\theta)$。证明 $S$ 是等距，并求它的全部奇异值。

??? note "习题答案"
    **1.** 由 $e_k=f_k/\|f_k\|$ 且 $f_k=v_k-\sum_{j<k}c_jf_j$（$c_j=\langle v_k,f_j\rangle/\|f_j\|^2$），每个 $f_j\perp f_k$ 给出 $\langle f_k,f_k\rangle=\langle f_k,v_k\rangle$；又 $f_k\ne0$（否则 $v_k$ 是前 $k-1$ 个向量的线性组合，与线性无关矛盾）。于是 $\langle v_k,e_k\rangle=\langle v_k,f_k\rangle/\|f_k\|=\|f_k\|>0$。

    **2.** $S$ 关于标准基的矩阵为 $\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$，两列标准正交，故 $S^*S=I$，$S$ 是等距。于是 $S^*S=I$ 的特征值全为 $1$，奇异值全为 $1$（共两个）。

## 相关页面

- 先修：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)、[特征值与上三角化](axler-eigenvalues.md)
- 后续与数值实现：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 对照与推广：[欧氏空间与酉空间](euclidean-unitary-space.md)、[正交矩阵与 QR 分解](orthogonal-matrix-qr.md)、[二次型、合同变换与惯性定理](quadratic-forms-inertia.md)、[凸函数](../opt/convex-functions.md)、[术语表（中英对照）](../../appendix/glossary.md)
