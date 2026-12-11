# 内积空间与谱定理

向量空间只记录了加法与标量乘法，丢掉了长度与角度。本页在 $\mathbb{F}$ 上的向量空间里补上内积，于是有了范数、正交与标准正交基：Gram–Schmidt 把任意一组基变成标准正交基，正交补给出直和分解，投影给出最佳逼近。随后把这些工具推到算子上：伴随与谱定理说清哪些算子能被标准正交基对角化，正算子刻画「非负」，极分解与奇异值分解把任意线性映射写成「旋转 × 拉伸」。

!!! tip "前置与后续"
    前置：[向量空间与基](axler-vector-spaces.md)（基、维数、直和）与[线性映射与矩阵](axler-linear-maps.md)（算子、矩阵表示）。后续：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[正交化与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md) 与[最小二乘](../numerical-linear-algebra/least-squares.md)；量子力学里的内积记号见[量子力学形式体系](../../physics/qm/formalism.md)。

## 1. 内积、范数与 Cauchy–Schwarz

$\mathbb{R}^n$ 的点积 $x\cdot y=\sum x_ky_k$ 已经把长度线性化：$x\cdot x=\|x\|^2$。复空间必须加共轭，否则 $\|z\|^2=z_1^2+\dots+z_n^2$ 可能为负。抽象出点积的公理即得内积。

!!! abstract "定义 1.1（内积与内积空间）"
    设 $V$ 是 $\mathbb{F}$ 上的向量空间。函数 $\langle\cdot,\cdot\rangle:V\times V\to\mathbb{F}$ 若对一切 $u,v,w\in V$、$\lambda\in\mathbb{F}$ 满足：
    
    - 正性 $\langle v,v\rangle\ge0$，且 $\langle v,v\rangle=0$ 当且仅当 $v=0$；
    - 第一变量加性 $\langle u+v,w\rangle=\langle u,w\rangle+\langle v,w\rangle$ 与齐性 $\langle\lambda u,v\rangle=\lambda\langle u,v\rangle$；
    - 共轭对称 $\langle u,v\rangle=\overline{\langle v,u\rangle}$，
    
    则称它是 $V$ 上的**内积**，称 $V$ 连同该内积为**内积空间**。$\mathbb{F}=\mathbb{R}$ 时共轭可去掉，即 $\langle u,v\rangle=\langle v,u\rangle$。

典型例子：$\mathbb{F}^n$ 上的欧氏内积 $\langle w,z\rangle=\sum w_k\overline{z_k}$；正权内积 $\sum c_kw_k\overline{z_k}$（$c_k>0$）；$C[-1,1]$ 上的 $\langle f,g\rangle=\int_{-1}^1fg$；$\mathcal{P}(\mathbb{R})$ 上的 $\langle p,q\rangle=p(0)q(0)+\int_{-1}^1p'q'$。由共轭对称与第一变量线性可推出内积对第二变量共轭线性：$\langle u,\lambda v\rangle=\bar\lambda\langle u,v\rangle$。

!!! abstract "定义 1.2（范数与正交）"
    对 $v\in V$，称 $\|v\|=\sqrt{\langle v,v\rangle}$ 为 $v$ 的**范数**。若 $\langle u,v\rangle=0$，称 $u,v$ **正交**，记作 $u\perp v$。$V$ 中的一组向量称为**标准正交**的，若它们两两正交且范数都为 $1$。

于是 $\|\lambda v\|=|\lambda|\,\|v\|$、$\|v\|=0\iff v=0$，而 $\|u+v\|^2=\|u\|^2+\|v\|^2$ 当且仅当 $u\perp v$（勾股定理）。三角不等式与平行四边形等式随后从 Cauchy–Schwarz 不等式导出。

!!! abstract "定理 1.1（Cauchy–Schwarz 不等式）"
    设 $u,v\in V$，则 $|\langle u,v\rangle|\le\|u\|\,\|v\|$，且等号成立当且仅当 $u,v$ 中一个是另一个的标量倍。

??? note "证明"
    **要证**：对一切 $u,v$ 有 $|\langle u,v\rangle|\le\|u\|\,\|v\|$，且等号只在两者共线时取到。
    
    **已知**：内积的定义 1.1；当 $v\ne0$ 时 $\|v\|^2=\langle v,v\rangle>0$。
    
    **第一步（$v=0$ 的情形）**：两边都是 $0$，不等式成立；此时 $u$ 是 $v=0$ 的标量倍，等号条件也成立。
    
    **第二步（作正交分解）**：设 $v\ne0$，令 $c=\langle u,v\rangle/\|v\|^2$、$w=u-cv$。则 $\langle w,v\rangle=\langle u,v\rangle-c\langle v,v\rangle=0$，即 $u=cv+w$ 且 $w\perp v$。
    
    **第三步（展开范数）**：$\|u\|^2=\langle cv+w,cv+w\rangle=|c|^2\|v\|^2+\|w\|^2$（交叉项为 $0$），故 $\|u\|^2\ge|\langle u,v\rangle|^2/\|v\|^2$。
    
    **结论**：两边乘 $\|v\|^2$ 再开方即得不等式；等号成立当且仅当 $w=0$，即 $u=cv$。$\square$

对 $u\ne0$，由 $\|u+v\|^2=\|u\|^2+2\operatorname{Re}\langle u,v\rangle+\|v\|^2\le(\|u\|+\|v\|)^2$ 得三角不等式 $\|u+v\|\le\|u\|+\|v\|$；把 $u+v$、$u-v$ 两式相加得平行四边形等式 $\|u+v\|^2+\|u-v\|^2=2\|u\|^2+2\|v\|^2$。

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
    
    **结论**：归纳完成；取 $v_1,\dots,v_m$ 为 $V$ 的一组基即得标准正交基。$\square$

## 3. 正交补与正交投影

!!! abstract "定义 3.1（正交补）"
    设 $U\subseteq V$，令 $U^\perp=\{v\in V:\langle u,v\rangle=0\ \text{对一切}\ u\in U\}$，称为 $U$ 的**正交补**。它是 $V$ 的子空间；且 $G\subseteq H$ 蕴涵 $H^\perp\subseteq G^\perp$。

!!! abstract "定理 3.1（正交直和分解）"
    设 $U$ 是 $V$ 的有限维子空间，则 $V=U\oplus U^\perp$，从而 $\dim U^\perp=\dim V-\dim U$。

??? note "证明"
    **要证**：每个 $v\in V$ 都能唯一写成 $u+w$，其中 $u\in U$、$w\in U^\perp$。
    
    **已知**：$U$ 有限维，取它的标准正交基 $e_1,\dots,e_m$（定理 2.1）。
    
    **第一步（存在性）**：令 $u=\sum_{k=1}^m\langle v,e_k\rangle e_k$、$w=v-u$。则 $u\in U$，且对每个 $j$，$\langle w,e_j\rangle=\langle v,e_j\rangle-\langle v,e_j\rangle=0$，故 $w$ 与 $U$ 的标准正交基正交，从而 $w\in U^\perp$。
    
    **第二步（唯一性）**：若 $v=u+w=u'+w'$，则 $u-u'=w'-w\in U\cap U^\perp$；而 $x\in U\cap U^\perp$ 给出 $\langle x,x\rangle=0$，故 $x=0$。于是 $u=u'$、$w=w'$。
    
    **结论**：$V=U\oplus U^\perp$，对直和取维数即得 $\dim U^\perp=\dim V-m$。$\square$

!!! abstract "定理 3.2（正交投影与最佳逼近）"
    设 $U$ 是 $V$ 的有限维子空间。对 $v\in V$，按定理 3.1 唯一写成 $v=u+w$（$u\in U$，$w\in U^\perp$），令 $P_Uv=u$，称为 $v$ 在 $U$ 上的**正交投影**。则对一切 $u\in U$，
    
    $$\|v-P_Uv\|\le\|v-u\|,$$
    
    等号成立当且仅当 $u=P_Uv$。

??? note "证明"
    **要证**：$v-P_Uv$ 到 $U$ 中任一点的范数都不小于 $\|v-P_Uv\|$。
    
    **已知**：$v-P_Uv\in U^\perp$，而 $u-P_Uv\in U$。
    
    **第一步（正交分解）**：$v-u=(v-P_Uv)+(P_Uv-u)$，两项分别属于 $U^\perp$ 与 $U$，故正交。
    
    **第二步（勾股定理）**：$\|v-u\|^2=\|v-P_Uv\|^2+\|P_Uv-u\|^2\ge\|v-P_Uv\|^2$。
    
    **结论**：两边开方得不等式；等号成立当且仅当 $P_Uv=u$。$\square$

$P_U$ 是线性算子、自伴且幂等（$P_U^2=P_U$），又 $\langle P_Uv,v\rangle=\langle P_Uv,P_Uv\rangle=\|P_Uv\|^2\ge0$，故 $P_U$ 是正算子。$\operatorname{range}P_U=U$、$\operatorname{null}P_U=U^\perp$。最小二乘问题 $\min_x\|Ax-b\|$ 就是取 $U=\operatorname{range}A$ 时的最佳逼近。

## 4. 伴随与谱定理

从本节起设 $V,W$ 是有限维内积空间：伴随的存在性依赖 Riesz 表示定理，而谱定理要求的特征向量标准正交基也只在有限维下存在。

!!! abstract "定义 4.1（伴随）"
    设 $T\in\mathcal{L}(V,W)$。由 Riesz 表示定理，存在唯一的 $T^*\in\mathcal{L}(W,V)$ 使
    
    $$\langle Tv,w\rangle=\langle v,T^*w\rangle\qquad(v\in V,\ w\in W),$$
    
    称它为 $T$ 的**伴随**。若 $e_1,\dots,e_n$ 与 $f_1,\dots,f_m$ 分别是 $V$、$W$ 的标准正交基，则 $\mathcal{M}(T^*)$ 是 $\mathcal{M}(T)$ 的共轭转置；非标准正交基下此式不成立。

基本性质：$(S+T)^*=S^*+T^*$、$(\lambda T)^*=\bar\lambda T^*$、$(T^*)^*=T$、$(ST)^*=T^*S^*$、$I^*=I$；并且 $\operatorname{null}T^*=(\operatorname{range}T)^\perp$、$\operatorname{range}T^*=(\operatorname{null}T)^\perp$。

!!! abstract "定义 4.2（自伴与正规）"
    设 $T\in\mathcal{L}(V)$。若 $T=T^*$，称 $T$ **自伴**；若 $TT^*=T^*T$，称 $T$ **正规**。在实内积空间上，$T$ 自伴当且仅当 $\langle Tv,w\rangle=\langle v,Tw\rangle$ 对一切 $v,w\in V$ 成立。

自伴算子之于算子，犹如实数之于复数：$\mathbb{C}$ 中 $z$ 是实数当且仅当 $z=\bar z$。正规算子对应「与共轭可交换」，在复空间上恰是能被标准正交基对角化的那类算子。

!!! abstract "引理 4.1（自伴算子的特征值）"
    设 $T$ 是 $V$ 上的自伴算子，则 $T$ 的每个特征值都是实数。

??? note "证明"
    **要证**：若 $T=T^*$ 且 $Tv=\lambda v$（$v\ne0$），则 $\lambda=\bar\lambda$。
    
    **第一步**：$\lambda\|v\|^2=\langle\lambda v,v\rangle=\langle Tv,v\rangle=\langle v,Tv\rangle=\langle v,\lambda v\rangle=\bar\lambda\|v\|^2$。
    
    **结论**：$\|v\|^2>0$，故 $\lambda=\bar\lambda$，即 $\lambda\in\mathbb{R}$。$\square$

!!! abstract "定理 4.1（谱定理）"
    设 $T\in\mathcal{L}(V)$。若 $\mathbb{F}=\mathbb{C}$ 且 $T$ 正规，或 $\mathbb{F}=\mathbb{R}$ 且 $T$ 自伴，则 $V$ 存在由 $T$ 的特征向量组成的标准正交基；等价地，$T$ 关于某组标准正交基有对角矩阵。反之，关于某组标准正交基有对角矩阵的算子必正规；在实空间上若对角元全为实数，则它自伴。

??? note "证明"
    **要证**：复正规情形与实自伴情形都能在标准正交基下对角化。
    
    **已知**：Schur 定理（Axler 6.38）：有限维复内积空间上每个算子关于某组标准正交基有上三角矩阵；正规算子满足 $\|Tw\|=\|T^*w\|$ 对一切 $w$ 成立（因 $\langle T^*Tw,w\rangle=\langle TT^*w,w\rangle$）。
    
    **第一步（复正规情形，取 Schur 基）**：设 $e_1,\dots,e_n$ 标准正交且矩阵为上三角 $(a_{jk})$。由上三角性 $Te_1=a_{11}e_1$，故 $\|Te_1\|^2=|a_{11}|^2$；而 $T^*e_1$ 的坐标是矩阵第一行的共轭，故 $\|T^*e_1\|^2=\sum_j|a_{1j}|^2$。由正规性两式相等，得 $a_{12}=\dots=a_{1n}=0$。此时 $Te_2=a_{22}e_2$，同法得第二行除对角元外全为 $0$；依次下去，矩阵为对角矩阵。
    
    **第二步（实自伴情形）**：实自伴算子的极小多项式只有实根（Axler 7.27），故它关于某组标准正交基有上三角矩阵（Axler 6.37）；该矩阵是实矩阵且等于其转置（因 $T=T^*$），上三角且对称迫使非对角元全为 $0$。
    
    **第三步（逆命题）**：若 $T$ 关于标准正交基有对角矩阵，则 $T^*$ 关于同一组基的矩阵是对角矩阵的共轭转置，仍为对角矩阵；对角矩阵两两交换，故 $T$ 正规；实对角矩阵的共轭转置就是它自己，故 $T$ 自伴。
    
    **结论**：两个方向都成立，谱定理得证。$\square$

谱定理的等价说法是谱分解：$V=\bigoplus_k E(\lambda_k,T)$ 是两两正交的特征子空间的直和，$T$ 在每个 $E(\lambda_k,T)$ 上等于数乘 $\lambda_k$。

## 5. 正算子

!!! abstract "定义 5.1（正算子与平方根）"
    $T\in\mathcal{L}(V)$ 称为**正算子**，若 $T$ 自伴且 $\langle Tv,v\rangle\ge0$ 对一切 $v\in V$ 成立。若 $R^2=T$，称 $R$ 是 $T$ 的**平方根**。在复空间上，$\langle Tv,v\rangle\ge0$ 对一切 $v$ 成立已蕴涵 $T$ 自伴，故定义中的自伴性可去掉。

!!! abstract "定理 5.1（正算子的刻画）"
    设 $T\in\mathcal{L}(V)$，则下列条件等价：(a) $T$ 是正算子；(b) $T$ 自伴且所有特征值非负；(c) 关于某组标准正交基，$T$ 的矩阵是对角元非负的对角矩阵；(d) $T$ 有正平方根；(e) $T$ 有自伴平方根；(f) $T=R^*R$ 对某个 $R\in\mathcal{L}(V)$ 成立。

??? note "证明"
    **要证**：$(a)\Rightarrow(b)\Rightarrow(c)\Rightarrow(d)\Rightarrow(e)\Rightarrow(f)\Rightarrow(a)$。
    
    **已知**：谱定理 4.1；$T$ 正时 $T$ 自伴（定义 5.1）。
    
    **第一步（$(a)\Rightarrow(b)$）**：设 $Tv=\lambda v$、$v\ne0$，则 $0\le\langle Tv,v\rangle=\lambda\|v\|^2$，故 $\lambda\ge0$。
    
    **第二步（$(b)\Rightarrow(c)\Rightarrow(d)$）**：由谱定理取特征向量标准正交基 $e_1,\dots,e_n$，对应特征值 $\lambda_k\ge0$，矩阵为 $\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。令 $Re_k=\sqrt{\lambda_k}e_k$ 并线性延拓；$R$ 在该基下是对角元非负的对角矩阵，故为正算子，且 $R^2e_k=\lambda_ke_k=Te_k$，故 $R^2=T$。
    
    **第三步（$(d)\Rightarrow(e)\Rightarrow(f)$）**：正的平方根自伴，故 $(e)$ 成立；又 $R=R^*$ 给出 $T=R^2=R^*R$。
    
    **第四步（$(f)\Rightarrow(a)$）**：$T^*=(R^*R)^*=R^*R=T$ 自伴，且 $\langle Tv,v\rangle=\langle R^*Rv,v\rangle=\langle Rv,Rv\rangle=\|Rv\|^2\ge0$。
    
    **结论**：六条条件首尾相连，故全体等价。$\square$

正算子的正平方根唯一（Axler 7.39），记作 $\sqrt T$：在特征基上就是对每个特征值取算术平方根。由此得一个重要推论：若 $T$ 正且 $\langle Tv,v\rangle=0$，则 $Tv=0$——因为 $0=\langle\sqrt T\sqrt Tv,v\rangle=\|\sqrt Tv\|^2$。此外 $T^*T$ 恒为正算子：$\langle T^*Tv,v\rangle=\|Tv\|^2\ge0$，这正是下一节奇异值的来源。

## 6. 极分解与奇异值

!!! abstract "定义 6.1（等距与酉算子）"
    $S\in\mathcal{L}(V,W)$ 称为**等距**，若 $\|Sv\|=\|v\|$ 对一切 $v\in V$ 成立；等价地 $S^*S=I$，此时还有 $\langle Su,Sv\rangle=\langle u,v\rangle$。$V$ 上的算子 $S$ 称为**酉算子**，若它是可逆等距，等价地 $S^*S=SS^*=I$，即 $S^{-1}=S^*$。

!!! abstract "定义 6.2（奇异值）"
    设 $T\in\mathcal{L}(V,W)$，$\dim V=n$。$T^*T$ 是正算子，其 $n$ 个特征值（计重数）非负，记为 $s_1^2\ge\dots\ge s_n^2\ge0$；称 $s_k=\sqrt{s_k^2}$ 为 $T$ 的**奇异值**，按降序排列。正奇异值的个数等于 $\dim\operatorname{range}T$，若 $T$ 可逆则奇异值全为正。

!!! abstract "定理 6.1（奇异值分解）"
    设 $T\in\mathcal{L}(V,W)$ 的正奇异值为 $s_1,\dots,s_m$。则存在 $V$ 中的标准正交组 $e_1,\dots,e_m$ 与 $W$ 中的标准正交组 $f_1,\dots,f_m$，使
    
    $$Tv=s_1\langle v,e_1\rangle f_1+\dots+s_m\langle v,e_m\rangle f_m\qquad(v\in V).$$

??? note "证明"
    **要证**：用 $T^*T$ 的特征向量标准正交基把 $T$ 写成上述形式。
    
    **已知**：$T^*T$ 正（$\langle T^*Tv,v\rangle=\|Tv\|^2\ge0$），故由谱定理 4.1 存在 $V$ 的标准正交基 $e_1,\dots,e_n$ 使 $T^*Te_k=s_k^2e_k$，其中 $s_1^2\ge\dots\ge s_n^2\ge0$。
    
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
    
    **已知**：定理 6.1 给出 $Tv=\sum_{k\le m}s_k\langle v,e_k\rangle f_k$；而 $\sqrt{T^*T}\,v=\sum_{k\le m}s_k\langle v,e_k\rangle e_k$（在 $T^*T$ 的特征基上逐点开方）。
    
    **第一步（延拓成酉算子）**：把 $e_1,\dots,e_m$ 与 $f_1,\dots,f_m$ 分别延拓为 $V$ 的标准正交基 $e_1,\dots,e_n$ 与 $f_1,\dots,f_n$（定理 2.1），定义 $S$ 使 $Se_k=f_k$。则 $\|Sv\|^2=\sum_k|\langle v,e_k\rangle|^2=\|v\|^2$，故 $S$ 是等距；有限维空间上等距可逆，故 $S$ 是酉算子。
    
    **第二步（复合）**：$S\sqrt{T^*T}\,v=S\big(\sum_{k\le m}s_k\langle v,e_k\rangle e_k\big)=\sum_{k\le m}s_k\langle v,e_k\rangle f_k=Tv$。
    
    **结论**：$T=S\sqrt{T^*T}$，其中 $S$ 酉。$\square$

把极分解与奇异值分解并排看：$T=S\sqrt{T^*T}$ 说任意算子都是「旋转（酉）」乘「拉伸（正）」，而定理 6.1 把拉伸的方向 $e_k$ 与倍数 $s_k$ 显式写出；若 $T$ 正规，则 $S$ 与 $\sqrt{T^*T}$ 可同时被同组标准正交基对角化。

## 例题

!!! example "例题 1（对二次多项式空间作 Gram–Schmidt）"
    在 $\mathcal{P}_2(\mathbb{R})$ 上取内积 $\langle p,q\rangle=\int_{-1}^1pq$，对基 $1,x,x^2$ 作 Gram–Schmidt，求一组标准正交基。

??? note "解答"
    **目标**：把 $1,x,x^2$ 变成同一内积下的标准正交基。
    
    **第一步**：$f_1=1$，$\|f_1\|^2=\int_{-1}^1 1=2$；$\langle x,1\rangle=\int_{-1}^1t\,dt=0$，故 $f_2=x$，$\|f_2\|^2=\frac23$。
    
    **第二步**：$\langle x^2,1\rangle=\frac23$、$\langle x^2,x\rangle=0$，故
    
    $$f_3=x^2-\frac{\langle x^2,1\rangle}{\|1\|^2}\cdot1=x^2-\frac13,\qquad \|f_3\|^2=\int_{-1}^1\Big(t^2-\frac13\Big)^2dt=\frac{8}{45}.$$
    
    **结论**：标准正交基为 $\dfrac1{\sqrt2},\ \sqrt{\dfrac32}\,x,\ \sqrt{\dfrac{45}{8}}\Big(x^2-\dfrac13\Big)$。$\square$

!!! example "例题 2（四维到三维线性映射的奇异值分解）"
    设 $T(x_1,x_2,x_3,x_4)=(-5x_4,\,0,\,x_1+x_2)$，求它的奇异值分解。

??? note "解答"
    **目标**：找出正奇异值以及标准正交组 $e_1,e_2$、$f_1,f_2$，使 $Tv=s_1\langle v,e_1\rangle f_1+s_2\langle v,e_2\rangle f_2$。
    
    **第一步（算 $T^*T$）**：$T$ 的矩阵为 $\begin{pmatrix}0&0&0&-5\\0&0&0&0\\1&1&0&0\end{pmatrix}$，故
    
    $$T^*T=\begin{pmatrix}1&1&0&0\\1&1&0&0\\0&0&0&0\\0&0&0&25\end{pmatrix},$$
    
    其特征值为 $25,2,0,0$。
    
    **第二步（取特征向量）**：$\dim E(25)=\dim E(2)=1$，正奇异值为 $s_1=5$、$s_2=\sqrt2$；取单位特征向量
    
    $$e_1=(0,0,0,1),\qquad e_2=\Big(\tfrac{1}{\sqrt2},\tfrac{1}{\sqrt2},0,0\Big).$$
    
    **第三步（取 $f_k$）**：$f_1=Te_1/5=(-1,0,0)$，$f_2=Te_2/\sqrt2=(0,0,1)$，二者标准正交。
    
    **结论**：对一切 $v\in\mathbb{F}^4$，
    
    $$Tv=5\langle v,e_1\rangle(-1,0,0)+\sqrt2\,\langle v,e_2\rangle(0,0,1)=(-5x_4,\,0,\,x_1+x_2),$$
    
    这就是 $T$ 的奇异值分解。$\square$

## 习题

1. 设 $e_1,\dots,e_m$ 是 Gram–Schmidt 对线性无关组 $v_1,\dots,v_m$ 输出的标准正交组。证明 $\langle v_k,e_k\rangle>0$ 对每个 $k$ 成立。
2. 设 $S\in\mathcal{L}(\mathbb{R}^2)$ 是逆时针旋转 $\theta$：$S(x,y)=(x\cos\theta-y\sin\theta,\ x\sin\theta+y\cos\theta)$。证明 $S$ 是等距，并求它的全部奇异值。
3. 设 $U$ 是有限维内积空间 $V$ 的有限维子空间。证明 $U^\perp=\{0\}$ 当且仅当 $U=V$。

??? note "习题答案"
    **1.** 由 $e_k=f_k/\|f_k\|$ 且 $f_k=v_k-\sum_{j<k}c_jf_j$（$c_j=\langle v_k,f_j\rangle/\|f_j\|^2$），每个 $f_j\perp f_k$ 给出 $\langle f_k,f_k\rangle=\langle f_k,v_k\rangle$；又 $f_k\ne0$（否则 $v_k$ 是前 $k-1$ 个向量的组合，与线性无关矛盾）。于是 $\langle v_k,e_k\rangle=\langle v_k,f_k\rangle/\|f_k\|=\|f_k\|>0$。
    
    **2.** $S$ 关于标准基的矩阵为 $\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$，两列标准正交，故 $S^*S=I$，$S$ 是等距。于是 $S^*S=I$ 的特征值全为 $1$，奇异值全为 $1$（共两个）。
    
    **3.** 若 $U^\perp=\{0\}$，由定理 3.1 的维数公式 $\dim U=\dim V-\dim U^\perp=\dim V$，故 $U=V$。反之若 $U=V$，则 $v\in V^\perp$ 满足 $\langle v,v\rangle=0$，故 $v=0$，即 $U^\perp=\{0\}$。

## 相关页面

- 前置：[向量空间与基](axler-vector-spaces.md)、[线性映射与矩阵](axler-linear-maps.md)
- 后续（数值）：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[正交化与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)、[最小二乘](../numerical-linear-algebra/least-squares.md)
- 谱结构：[特征值与上三角化](axler-eigenvalues.md)、[特征值问题的数值方法](../numerical-linear-algebra/eigenvalue.md)
- 正定性与二次型：[凸函数](../../opt/convex-functions.md)；范数的数值视角：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 术语：[术语表（中英对照）](../../appendix/glossary.md)

## 教材出处

教材：*Linear Algebra Done Right*（Axler，第 4 版，Springer 2024），第 6 章“Inner Product Spaces”，PDF p.199–244（内积、范数、Cauchy–Schwarz、Gram–Schmidt、正交补与极小化问题）；第 7 章“Operators on Inner Product Spaces”，PDF p.245–314（伴随、谱定理、正算子与平方根，7E 奇异值分解、7F 极分解）。