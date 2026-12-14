# 线性代数与矩阵分解

机器学习里的对象几乎都是向量与矩阵：样本按行叠成矩阵，参数按列排成向量，梯度是一次线性映射。所谓训练、压缩、降维，在代数上多半是「换一组更合适的基」。这一页沿这条线走完：先固定向量空间与基，把线性映射写成矩阵，看清换基时矩阵按相似关系变化；再用内积补出长度、夹角与正交补，得到正交投影与投影矩阵；然后进入特征值、谱定理与对角化；最后用 SVD 的「旋转–缩放–旋转」解释低秩近似的最优性，并把 LU、Cholesky、QR 的适用条件与代价并排列出。

!!! tip "前置与后续"
    前置：矩阵运算、秩与线性方程组见[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)；向量空间与基的公理化处理见[向量空间与基](../linear-algebra/axler-vector-spaces.md)；内积、正交性与谱定理的系统讨论见[内积空间与谱定理](../linear-algebra/axler-inner-product.md)；本子模块的地图见[机器学习数学基础](index.md)。
    后续：SVD 的数值算法与伪逆的最小范数解释见[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)；分解算法的主元与稳定性见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)与[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)；协方差的谱分解见[概率、分布与推断](probability-distributions.md)；二次型与正定性见[凸函数](../../opt/convex-functions.md)。

## 1. 向量空间、基与线性映射的矩阵表示

有限维线性代数的全部计算都发生在坐标里，而坐标只有选定基之后才有意义：向量 $\boldsymbol x$ 与它的坐标列是两个不同层次的对象。把线性映射写成矩阵，等于承认同一映射在两族基下对应两个矩阵，而两者只差一次左右乘——换基与相似的全部内容就在这一个等式里。

!!! abstract "定义 1.1（向量空间与基）"
    实向量空间是集合 $V$ 连同加法与数乘，两种运算封闭并满足结合律、交换律、分配律与 $1\boldsymbol v=\boldsymbol v$。向量组**线性无关**指 $\sum_i\lambda_i\boldsymbol v_i=\boldsymbol 0$ 只有零解；张成 $V$ 的线性无关组称为**基**，其元素个数 $n$ 与基的选择无关，称为 $V$ 的**维数**。$\boldsymbol x=\sum_{i=1}^{n}x_i\boldsymbol b_i$ 中的 $(x_1,\dots,x_n)^\top$ 是 $\boldsymbol x$ 在基 $B=(\boldsymbol b_1,\dots,\boldsymbol b_n)$ 下的**坐标**。

!!! abstract "定义 1.2（线性映射的矩阵表示）"
    设 $\Phi:V\to W$ 线性，$B=(\boldsymbol b_1,\dots,\boldsymbol b_n)$ 与 $C=(\boldsymbol c_1,\dots,\boldsymbol c_m)$ 是两空间的有序基。把 $\Phi(\boldsymbol b_j)=\sum_{i=1}^{m}a_{ij}\boldsymbol c_i$ 的系数按列排成 $A_\Phi\in\mathbb{R}^{m\times n}$，则 $\Phi(\boldsymbol x)$ 在 $C$ 下的坐标等于 $A_\Phi\boldsymbol x_B$；映射的合成对应矩阵乘法，$\Phi$ 可逆当且仅当 $A_\Phi$ 为可逆方阵。秩–零化度给出 $\dim\ker\Phi+\dim\operatorname{Im}\Phi=\dim V$。

换一对基，矩阵怎么变？答案只依赖两族基之间的坐标变换矩阵。

!!! abstract "定理 1.1（基变换与相似矩阵）"
    设 $\tilde B=(\tilde{\boldsymbol b}_1,\dots,\tilde{\boldsymbol b}_n)$、$\tilde C=(\tilde{\boldsymbol c}_1,\dots,\tilde{\boldsymbol c}_m)$ 分别是 $V$、$W$ 的另一组有序基；$S$ 的第 $j$ 列是 $\tilde{\boldsymbol b}_j$ 在 $B$ 下的坐标，$T$ 的第 $k$ 列是 $\tilde{\boldsymbol c}_k$ 在 $C$ 下的坐标。则 $\Phi$ 关于 $(\tilde B,\tilde C)$ 的矩阵是

    $$\tilde A_\Phi=T^{-1}A_\Phi S .$$

    特别地，当 $V=W$ 且两端作同一次换基（$S=T$）时 $\tilde A=S^{-1}AS$，此时称 $A$ 与 $\tilde A$ **相似**。

??? note "证明"
    **要证**：$\tilde A_\Phi=T^{-1}A_\Phi S$，且同一次换基时化为相似变换 $S^{-1}AS$。

    **已知**：$A_\Phi$ 的第 $j$ 列是 $\Phi(\boldsymbol b_j)$ 在 $C$ 下的坐标；$S\boldsymbol e_j$ 给出 $\tilde{\boldsymbol b}_j$ 在 $B$ 下的坐标；$T\boldsymbol e_k$ 给出 $\tilde{\boldsymbol c}_k$ 在 $C$ 下的坐标；坐标表示唯一。

    **第一步（$\tilde{\boldsymbol b}_j$ 用 $B$ 表示）**：由 $S$ 的定义 $\tilde{\boldsymbol b}_j=\sum_is_{ij}\boldsymbol b_i$，即它在这组基下的坐标是 $S\boldsymbol e_j$。

    **第二步（在 $C$ 下算 $\Phi(\tilde{\boldsymbol b}_j)$）**：由线性性 $\Phi(\tilde{\boldsymbol b}_j)=\sum_is_{ij}\Phi(\boldsymbol b_i)$，而 $\Phi(\boldsymbol b_i)$ 在 $C$ 下的坐标是 $A_\Phi\boldsymbol e_i$，故 $\Phi(\tilde{\boldsymbol b}_j)$ 在 $C$ 下的坐标是 $A_\Phi S\boldsymbol e_j$。

    **第三步（换成 $\tilde C$ 下的坐标）**：任意 $\boldsymbol w$ 的两组坐标由 $\boldsymbol w_C=T\boldsymbol w_{\tilde C}$ 联系；取 $\boldsymbol w=\Phi(\tilde{\boldsymbol b}_j)$ 得 $T\big(\Phi(\tilde{\boldsymbol b}_j)\big)_{\tilde C}=A_\Phi S\boldsymbol e_j$，即 $\tilde A_\Phi\boldsymbol e_j=T^{-1}A_\Phi S\boldsymbol e_j$，逐列成立即得两矩阵相等。

    **结论**：换基就是左乘 $T^{-1}$、右乘 $S$；矩阵因此不是线性映射的不变量，但相似关系把同一个映射的所有矩阵串成一类，对角化问的正是这一类里有没有对角代表元。$\square$

相似矩阵共享特征多项式，因而 $\operatorname{tr}$、$\det$ 与全部特征值都不随基改变；这句话把第 1 节与第 4 节接了起来。

## 2. 内积、长度、夹角与正交补

只有线性结构时，「垂直」与「最近」都无处定义。内积把长度、距离、夹角一次性装进同一个双线性函数，正交于是成为可检验的等式，正交补则把「与整个子空间都垂直」的方向收成一个子空间。

!!! abstract "定义 2.1（内积、长度、距离与夹角）"
    内积 $\langle\cdot,\cdot\rangle:V\times V\to\mathbb{R}$ 双线性、对称且正定（$\langle\boldsymbol x,\boldsymbol x\rangle>0$ 对 $\boldsymbol x\neq\boldsymbol 0$）。导出长度 $\|\boldsymbol x\|=\sqrt{\langle\boldsymbol x,\boldsymbol x\rangle}$、距离 $d(\boldsymbol x,\boldsymbol y)=\|\boldsymbol x-\boldsymbol y\|$；$\boldsymbol x\perp\boldsymbol y$ 指 $\langle\boldsymbol x,\boldsymbol y\rangle=0$；夹角 $\omega\in[0,\pi]$ 由 $\cos\omega=\langle\boldsymbol x,\boldsymbol y\rangle/(\|\boldsymbol x\|\,\|\boldsymbol y\|)$ 唯一确定。两两正交的非零向量组必线性无关。

右端落在 $[-1,1]$ 是 Cauchy–Schwarz 不等式 $|\langle\boldsymbol x,\boldsymbol y\rangle|\le\|\boldsymbol x\|\,\|\boldsymbol y\|$ 的直接后果，夹角因此良定义：$\omega=\pi/2$ 恰好是正交，$\omega=0$ 当且仅当两者同向。

!!! abstract "定理 2.1（正交分解与正交补的维数）"
    设 $U\subseteq V$ 是维数为 $M$ 的子空间，$U^{\perp}=\{\boldsymbol v\in V:\langle\boldsymbol v,\boldsymbol u\rangle=0,\ \forall\boldsymbol u\in U\}$，$\dim V=D$。则 $V=U\oplus U^{\perp}$：每个 $\boldsymbol x$ 有唯一分解 $\boldsymbol x=\boldsymbol u+\boldsymbol w$（$\boldsymbol u\in U$，$\boldsymbol w\in U^{\perp}$），且 $\dim U^{\perp}=D-M$。

??? note "证明"
    **要证**：分解的存在性、唯一性，以及 $\dim U^{\perp}=D-M$。

    **已知**：$U$ 有标准正交基 $(\boldsymbol b_1,\dots,\boldsymbol b_M)$，并可由 Gram–Schmidt 过程扩充为 $V$ 的标准正交基 $(\boldsymbol b_1,\dots,\boldsymbol b_D)$。

    **第一步（存在性）**：令 $\boldsymbol u=\sum_{m=1}^{M}\langle\boldsymbol x,\boldsymbol b_m\rangle\boldsymbol b_m\in U$、$\boldsymbol w=\boldsymbol x-\boldsymbol u$。对每个 $m\le M$ 有 $\langle\boldsymbol w,\boldsymbol b_m\rangle=\langle\boldsymbol x,\boldsymbol b_m\rangle-\langle\boldsymbol x,\boldsymbol b_m\rangle=0$，故 $\boldsymbol w\perp U$。

    **第二步（唯一性）**：若 $\boldsymbol x=\boldsymbol u+\boldsymbol w=\boldsymbol u'+\boldsymbol w'$，则 $\boldsymbol u-\boldsymbol u'=\boldsymbol w'-\boldsymbol w\in U\cap U^{\perp}$，于是 $\|\boldsymbol u-\boldsymbol u'\|^2=\langle\boldsymbol u-\boldsymbol u',\boldsymbol w'-\boldsymbol w\rangle=0$，即 $\boldsymbol u=\boldsymbol u'$、$\boldsymbol w=\boldsymbol w'$。

    **第三步（维数）**：第一步已给出 $U+U^{\perp}=V$，故 $D=\dim U+\dim U^{\perp}-\dim(U\cap U^{\perp})=M+\dim U^{\perp}$，因为 $U\cap U^{\perp}=\{\boldsymbol 0\}$。

    **结论**：空间被正交地劈成两半，$\boldsymbol x$ 的 $\boldsymbol u$ 分量就是它在 $U$ 上的正交投影；第 3 节把这个 $\boldsymbol u$ 改写成矩阵乘法。$\square$

## 3. 正交投影与投影矩阵

最近点问题问的是：给定子空间 $U$ 与点 $\boldsymbol x$，$U$ 中哪一点离它最近？答案是「误差向量与 $U$ 垂直」的那一点，而「最近」与「垂直」的等价正是定理 2.1 的分解。把它写成矩阵，就得到投影矩阵。

!!! abstract "定理 3.1（正交投影矩阵的刻画）"
    设 $P\in\mathbb{R}^{n\times n}$。$P$ 是到某子空间 $U$ 的正交投影当且仅当 $P^{\top}=P$ 且 $P^2=P$；此时 $U=\operatorname{Im}P$、$\ker P=(\operatorname{Im}P)^{\perp}$，且 $\operatorname{tr}P=\dim U$。

??? note "证明"
    **要证**：正交投影必满足 $P^{\top}=P$、$P^2=P$，反之满足两条的矩阵必是到 $\operatorname{Im}P$ 的正交投影，且像、核互补。

    **已知**：定理 2.1 的正交分解 $V=U\oplus U^{\perp}$；内积的双线性与对称性；$P$ 在 $\operatorname{Im}P$ 上取恒等。

    **第一步（投影 $\Rightarrow$ 对称）**：设 $P$ 把 $\boldsymbol x=\boldsymbol u+\boldsymbol w$ 送到 $\boldsymbol u$。对任意 $\boldsymbol y=\boldsymbol u_y+\boldsymbol w_y$，$\langle P\boldsymbol x,\boldsymbol y\rangle=\langle\boldsymbol u,\boldsymbol y\rangle=\langle\boldsymbol u,\boldsymbol u_y\rangle=\langle\boldsymbol x,\boldsymbol u_y\rangle=\langle\boldsymbol x,P\boldsymbol y\rangle$，故 $P^{\top}=P$。

    **第二步（投影 $\Rightarrow$ 幂等）**：$P\boldsymbol x\in U$ 而 $P$ 在 $U$ 上取恒等，故 $P^2\boldsymbol x=P(P\boldsymbol x)=P\boldsymbol x$。

    **第三步（反向：核与像互为正交补）**：设 $P^{\top}=P$、$P^2=P$。若 $\boldsymbol z\in\ker P$，则 $\langle\boldsymbol x-P\boldsymbol x,\boldsymbol z\rangle=\langle\boldsymbol x,\boldsymbol z\rangle-\langle\boldsymbol x,P^{\top}\boldsymbol z\rangle=0$，误差与整个核正交；又对 $\boldsymbol u=P\boldsymbol y\in\operatorname{Im}P$ 与 $\boldsymbol z\in\ker P$ 有 $\langle\boldsymbol u,\boldsymbol z\rangle=\langle\boldsymbol y,P\boldsymbol z\rangle=0$，而 $\boldsymbol v\perp\operatorname{Im}P$ 给出 $P^{\top}\boldsymbol v=0$ 即 $\boldsymbol v\in\ker P$，故 $\ker P=(\operatorname{Im}P)^{\perp}$。像空间的一组正交基把 $P$ 化成对角元为 $1$（$\dim\operatorname{Im}P$ 个）与 $0$ 的矩阵，故 $\operatorname{tr}P=\dim\operatorname{Im}P$。

    **结论**：对称性刻画「垂直」，幂等性刻画「投影」，两者合起来就是正交投影；验证一个矩阵是不是投影，只需两个代数恒等式。$\square$

剩下的问题是怎样造出 $P$。把 $U$ 的一组生成向量拼成 $A$，投影矩阵有闭式；下面的证明用第 5 节的 SVD 把伪逆写成显式乘积。

!!! abstract "定理 3.2（投影矩阵 $P=AA^+$）"
    设 $A\in\mathbb{R}^{m\times n}$ 的列张成 $U=\operatorname{Im}A$，$A^{+}$ 是 $A$ 的 Moore–Penrose 伪逆，则 $P=AA^{+}$ 是到 $U$ 的正交投影。当 $A$ 满列秩时 $A^{+}=(A^{\top}A)^{-1}A^{\top}$，于是

    $$P=A(A^{\top}A)^{-1}A^{\top}.$$

??? note "证明"
    **要证**：$P=AA^{+}$ 满足定理 3.1 的两条且 $\operatorname{Im}P=\operatorname{Im}A$；满列秩时化为 $A(A^{\top}A)^{-1}A^{\top}$。

    **已知**：$A=U\Sigma V^{\top}$、$A^{+}=V\Sigma^{+}U^{\top}$（定理 5.1），且 $V^{\top}V=I=U^{\top}U$；$\Sigma\Sigma^{+}$ 是只在 $\sigma_i\neq0$ 处置 $1$ 的对角投影，秩为 $r=\operatorname{rk}A$。

    **第一步（乘法化简）**：$AA^{+}=U\Sigma V^{\top}V\Sigma^{+}U^{\top}=U(\Sigma\Sigma^{+})U^{\top}=U_rU_r^{\top}$，其中 $U_r$ 保留 $U$ 的前 $r$ 列。

    **第二步（对称与幂等）**：$(U_rU_r^{\top})^{\top}=U_rU_r^{\top}$，$(U_rU_r^{\top})^2=U_r(U_r^{\top}U_r)U_r^{\top}=U_rU_r^{\top}$；由定理 3.1，$U_rU_r^{\top}$ 是到 $\operatorname{col}(U_r)=\operatorname{Im}A$ 的正交投影，迹为 $r$。

    **第三步（满列秩）**：此时 $A^{\top}A$ 可逆且 $A^{+}=(A^{\top}A)^{-1}A^{\top}$；另一方面最小化 $\|\boldsymbol x-A\boldsymbol\lambda\|^2$ 给出法方程 $A^{\top}A\boldsymbol\lambda=A^{\top}\boldsymbol x$，投影点为 $A\boldsymbol\lambda=A(A^{\top}A)^{-1}A^{\top}\boldsymbol x$，与 $AA^{+}\boldsymbol x$ 相同。

    **结论**：$P=AA^{+}=U_rU_r^{\top}$，投影的维数等于 $\operatorname{tr}P=r$；满列秩时 $A^{+}$ 退化为熟知的 $(A^{\top}A)^{-1}A^{\top}$。$\square$

## 4. 特征值、谱定理与对角化

投影矩阵恰好是「特征值只有 $0$ 与 $1$」的对称矩阵。特征值描述线性映射沿某些方向只做伸缩，这些方向正是换基能把矩阵化简的地方；对称矩阵的特别之处在于这些方向可以取成两两正交的。

!!! abstract "定义 4.1（特征值、代数重数与几何重数）"
    $\lambda$ 是 $A\in\mathbb{R}^{n\times n}$ 的**特征值**，若存在 $\boldsymbol x\neq\boldsymbol 0$ 使 $A\boldsymbol x=\lambda\boldsymbol x$，$\boldsymbol x$ 称为**特征向量**；特征空间 $E_\lambda=\ker(A-\lambda I)$ 的维数称**几何重数**，$\lambda$ 在 $\det(A-\lambda I)$ 中的重数称**代数重数**。恒有 $1\le\dim E_\lambda\le$ 代数重数；$A$ 可对角化当且仅当它有 $n$ 个线性无关的特征向量，即每个特征值的两种重数相等。

!!! abstract "定理 4.1（谱定理）"
    设 $A\in\mathbb{R}^{n\times n}$ 对称，则存在由 $A$ 的特征向量组成的标准正交基，且所有特征值为实数。写成矩阵即

    $$A=PDP^{\top},\qquad P^{\top}P=I=PP^{\top},\quad D=\operatorname{diag}(\lambda_1,\dots,\lambda_n).$$

??? note "证明"
    **要证**：实对称矩阵有由特征向量构成的标准正交基，且其特征值全为实数。

    **已知**：单位球面 $S^{n-1}=\{\boldsymbol x:\|\boldsymbol x\|=1\}$ 紧致，连续函数在其上取到最大值；在约束 $\boldsymbol x^{\top}\boldsymbol x=1$ 下 $\nabla(\boldsymbol x^{\top}A\boldsymbol x)=2A\boldsymbol x$、$\nabla(\boldsymbol x^{\top}\boldsymbol x)=2\boldsymbol x$。

    **第一步（极值给出特征向量）**：令 $f(\boldsymbol x)=\boldsymbol x^{\top}A\boldsymbol x$，取 $\boldsymbol p_1\in S^{n-1}$ 使 $f$ 最大并记 $\lambda_1=f(\boldsymbol p_1)$。Lagrange 条件给出 $A\boldsymbol p_1=\mu\boldsymbol p_1$，两边与 $\boldsymbol p_1$ 取内积得 $\mu=\boldsymbol p_1^{\top}A\boldsymbol p_1=\lambda_1\in\mathbb{R}$，故 $\boldsymbol p_1$ 是实特征向量——实对称矩阵必有实特征值。

    **第二步（正交补不变）**：若 $\boldsymbol y\perp\boldsymbol p_1$，则 $\langle A\boldsymbol y,\boldsymbol p_1\rangle=\boldsymbol y^{\top}A\boldsymbol p_1=\lambda_1\boldsymbol y^{\top}\boldsymbol p_1=0$，故 $U=\boldsymbol p_1^{\perp}$ 在 $A$ 下不变，$A|_U$ 仍是 $\dim U=n-1$ 维空间上的对称映射。

    **第三步（归纳）**：$n=1$ 平凡；把第二步用于 $A|_U$，得 $U$ 的标准正交特征向量基 $\boldsymbol p_2,\dots,\boldsymbol p_n$，连同 $\boldsymbol p_1$ 构成 $\mathbb{R}^n$ 的标准正交基。令 $P=[\boldsymbol p_1,\dots,\boldsymbol p_n]$，则 $P^{\top}AP=D$ 且 $P^{\top}P=I$，即 $A=PDP^{\top}$。

    **结论**：对称矩阵永远可以正交对角化，不存在缺陷的情形；协方差矩阵、图 Laplacian 与一切二次型能沿正交方向解耦，靠的都是这条定理。$\square$

非对称时对角化会失败：$A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ 的特征值 $\lambda=1$ 代数重数为 $2$、几何重数为 $1$，只有一个线性无关的特征向量，因而不可对角化。这种矩阵仍可被 SVD 处理，见第 5 节。

## 5. SVD：旋转–缩放–旋转与低秩近似

对角化的失败源于「必须用同一组基同时写定义域与值域」。SVD 放弃这个要求：定义域与值域各用一组标准正交基，矩阵于是变成「换基 $\to$ 沿坐标轴缩放（并升降维）$\to$ 再换基」三步，缩放量就是奇异值。

!!! abstract "定理 5.1（奇异值分解）"
    设 $A\in\mathbb{R}^{m\times n}$ 的秩为 $r$。则存在正交矩阵 $U\in\mathbb{R}^{m\times m}$、$V\in\mathbb{R}^{n\times n}$ 与只在 $\Sigma_{ii}=\sigma_i$（$i\le r$）处非零的 $\Sigma\in\mathbb{R}^{m\times n}$，使

    $$A=U\Sigma V^{\top}=\sum_{i=1}^{r}\sigma_i\boldsymbol u_i\boldsymbol v_i^{\top},\qquad \sigma_1\ge\sigma_2\ge\dots\ge\sigma_r>0 .$$

    按顺序读 $A\boldsymbol x=U\Sigma V^{\top}\boldsymbol x$：$V^{\top}$ 把 $\boldsymbol x$ 换到右奇异基，$\Sigma$ 在第 $i$ 个坐标上乘 $\sigma_i$ 并补零或截断，$U$ 再把它旋转到左奇异基。

下面把这个分解从 $A^{\top}A$ 的谱分解里造出来。

??? note "推导"
    **目标**：由 $A^{\top}A$ 的谱分解造出 $U,\Sigma,V$，并验证 $A=U\Sigma V^{\top}$ 与 $\sigma_i=\sqrt{\lambda_i(A^{\top}A)}$。

    **已知**：$A^{\top}A$ 对称且半正定（$\boldsymbol x^{\top}A^{\top}A\boldsymbol x=\|A\boldsymbol x\|^2\ge0$）；由定理 4.1 它有正交分解 $A^{\top}A=V\Lambda V^{\top}$，$\lambda_1\ge\dots\ge\lambda_n\ge0$。

    **第一步（定出 $V$ 与 $\sigma_i$）**：取 $V$ 的列为 $A^{\top}A$ 的标准正交特征向量，令 $\sigma_i=\sqrt{\lambda_i}$，并按降序把正特征值排在前 $r$ 个（其余 $\sigma_i=0$）。

    **第二步（定出 $U$）**：对 $i\le r$ 令 $\boldsymbol u_i=A\boldsymbol v_i/\sigma_i$，则 $\langle\boldsymbol u_i,\boldsymbol u_j\rangle=\boldsymbol v_i^{\top}A^{\top}A\boldsymbol v_j/(\sigma_i\sigma_j)=\lambda_j\delta_{ij}/(\sigma_i\sigma_j)=\delta_{ij}$，故 $\{\boldsymbol u_1,\dots,\boldsymbol u_r\}$ 是单位正交组，可补全为 $\mathbb{R}^m$ 的标准正交基，作为 $U$ 的其余列。

    **第三步（验证等式）**：$U\Sigma V^{\top}\boldsymbol v_j=\sigma_j\boldsymbol u_j$（$j\le r$）或 $\boldsymbol 0$（$j>r$）；同一侧由定义有 $A\boldsymbol v_j=\sigma_j\boldsymbol u_j$，而 $j>r$ 时 $\|A\boldsymbol v_j\|^2=\boldsymbol v_j^{\top}A^{\top}A\boldsymbol v_j=\lambda_j=0$ 给出 $A\boldsymbol v_j=\boldsymbol 0$。两边在基 $\{\boldsymbol v_j\}$ 上逐点一致，故 $A=U\Sigma V^{\top}$。

    **结论**：$\sigma_i=\sqrt{\lambda_i(A^{\top}A)}$、$\boldsymbol v_i$ 是 $A^{\top}A$ 的单位特征向量、$\boldsymbol u_i=A\boldsymbol v_i/\sigma_i$；伪逆 $A^{+}=V\Sigma^{+}U^{\top}$ 就是把这套构造反向使用。$\square$

奇异值按降序排好后，截断就得到一次「有原则的压缩」：留下前 $k$ 项，误差完全由被丢掉的奇异值决定，而且没有别的秩 $k$ 矩阵能做得更好。

!!! abstract "定理 5.2（Eckart–Young 低秩近似）"
    设 $A$ 的秩为 $r$，$\hat A_k=\sum_{i=1}^{k}\sigma_i\boldsymbol u_i\boldsymbol v_i^{\top}$（$k\le r$）。则对任意满足 $\operatorname{rk}B\le k$ 的 $B$ 有 $\|A-B\|_2\ge\sigma_{k+1}$，且

    $$\|A-\hat A_k\|_2=\sigma_{k+1},\qquad \|A-\hat A_k\|_F^2=\sum_{i=k+1}^{r}\sigma_i^2 .$$

??? note "证明"
    **要证**：$\hat A_k$ 在秩不超过 $k$ 的矩阵中最小化谱范数误差，最小值为 $\sigma_{k+1}$；且 Frobenius 误差等于被丢奇异值的平方和。

    **已知**：$\|A\|_2=\max_{\boldsymbol x\neq\boldsymbol 0}\|A\boldsymbol x\|/\|\boldsymbol x\|=\sigma_1$；秩–零化度定理 $\dim\ker B+\operatorname{rk}B=n$；$\{\boldsymbol u_i\}$、$\{\boldsymbol v_i\}$ 分别是标准正交组。

    **第一步（差矩阵的谱范数）**：$A-\hat A_k=\sum_{i>k}\sigma_i\boldsymbol u_i\boldsymbol v_i^{\top}$ 把 $\boldsymbol v_i$（$i>k$）送成 $\sigma_i\boldsymbol u_i$、其余送成 $\boldsymbol 0$。对任意 $\boldsymbol x=\sum_ic_i\boldsymbol v_i$ 有 $\|(A-\hat A_k)\boldsymbol x\|^2=\sum_{i>k}\sigma_i^2c_i^2\le\sigma_{k+1}^2\|\boldsymbol x\|^2$，取 $\boldsymbol x=\boldsymbol v_{k+1}$ 取等，故 $\|A-\hat A_k\|_2=\sigma_{k+1}$。

    **第二步（没有更好的秩 $k$ 矩阵）**：反设 $\|A-B\|_2<\sigma_{k+1}$，取 $Z=\ker B\cap\operatorname{span}\{\boldsymbol v_1,\dots,\boldsymbol v_{k+1}\}$，则 $\dim Z\ge(n-k)+(k+1)-n=1$。取单位向量 $\boldsymbol x\in Z$：一方面 $\|A\boldsymbol x\|=\|(A-B)\boldsymbol x\|\le\|A-B\|_2<\sigma_{k+1}$，另一方面 $\boldsymbol x$ 落在前 $k+1$ 个右奇异向量上使 $\|A\boldsymbol x\|^2=\sum_{i\le k+1}\sigma_i^2c_i^2\ge\sigma_{k+1}^2$，矛盾。

    **第三步（Frobenius）**：$\langle\boldsymbol u_i\boldsymbol v_i^{\top},\boldsymbol u_j\boldsymbol v_j^{\top}\rangle_F=\operatorname{tr}(\boldsymbol v_i\boldsymbol u_i^{\top}\boldsymbol u_j\boldsymbol v_j^{\top})=\delta_{ij}$，故 $A-\hat A_k$ 的各个秩 $1$ 项两两正交，$\|A-\hat A_k\|_F^2=\sum_{i>k}\sigma_i^2$。

    **结论**：截断 SVD 同时给出谱范数与 Frobenius 范数下的最优秩 $k$ 误差；丢掉的奇异值既是最优误差，也是可验证的压缩率。$\square$

## 6. 矩阵分解速览：LU、Cholesky、QR 与 SVD

四种分解对应四种「$A$ 是什么」的判断，代价也差着常数到量级。记 $A\in\mathbb{R}^{m\times n}$ 且 $m\ge n$，主导运算量按乘加次数计：

| 分解 | 适用条件 | 分解式 | 主导运算量 | 主要用途 |
| :--- | :--- | :--- | :--- | :--- |
| LU | $A$ 非奇异（配部分主元）；不用主元时要求各阶顺序主子式非零 | $PA=LU$ | $\tfrac{2}{3}n^3$ | 解多右端的线性方程组、算行列式 |
| Cholesky | $A$ 对称正定 | $A=LL^{\top}$，$L$ 下三角且对角为正 | $\tfrac{1}{3}n^3$ | 白化与高斯采样、判定正定性 |
| QR | $A$ 满列秩 | $A=QR$，$Q$ 列正交、$R$ 上三角 | $2mn^2-\tfrac{2}{3}n^3$ | 最小二乘、正交化、特征值算法 |
| SVD | 任意矩阵 | $A=U\Sigma V^{\top}$ | $\approx4m^2n+8mn^2+9n^3$ | 伪逆、低秩近似、PCA |

三点选型直觉。其一，Cholesky 只要 LU 一半的运算量且不需要主元交换，正定性一旦确认就该用它。其二，QR 与 SVD 依赖正交变换（Householder 反射、Golub–Kahan 双对角化），舍入误差不被放大，病态问题上才稳定；LU 则必须靠主元交换控制增长因子。其三，矩阵一旦分解，求逆就该改成解方程：解 $LU\boldsymbol x=\boldsymbol b$ 或 $QR\boldsymbol x=\boldsymbol b$ 是 $O(n^2)$，而显式求逆再相乘是 $O(n^3)$ 且更不准。

## 例题

!!! example "例 1.1（换一对基把矩阵变成对角阵）"
    设 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$B=(\boldsymbol b_1,\boldsymbol b_2)$，其中 $\boldsymbol b_1=(1,1)^{\top}$、$\boldsymbol b_2=(1,-1)^{\top}$。求换基矩阵 $S$、$A$ 关于 $B$ 的矩阵 $\tilde A=S^{-1}AS$，以及 $\boldsymbol x=(3,1)^{\top}$ 在 $B$ 下的坐标。

??? note "解答"
    取 $S=[\boldsymbol b_1,\boldsymbol b_2]=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$，其第 $j$ 列是 $\boldsymbol b_j$ 的标准坐标；$S^2=2I$ 给出 $S^{-1}=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$。

    逐列计算即可：$A\boldsymbol b_1=(3,3)^{\top}=3\boldsymbol b_1$、$A\boldsymbol b_2=(1,-1)^{\top}=\boldsymbol b_2$，故 $\tilde A=\operatorname{diag}(3,1)$，正是 $S^{-1}AS$，与定理 1.1 一致。

    坐标：$\boldsymbol\lambda=S^{-1}\boldsymbol x=\tfrac12(4,2)^{\top}=(2,1)^{\top}$，即 $\boldsymbol x=2\boldsymbol b_1+\boldsymbol b_2=(3,1)^{\top}$，与直接相加相符。自检：$\operatorname{tr}A=4=3+1$、$\det A=3=3\cdot1$；对角形式让 $A^{100}\boldsymbol x=2\cdot3^{100}\boldsymbol b_1+\boldsymbol b_2$ 一眼可算。$\square$

!!! example "例 3.1（投影矩阵、迹与误差）"
    设 $A=\begin{pmatrix}1&0\\1&1\\0&1\end{pmatrix}$，两列张成 $U\subseteq\mathbb{R}^3$。写出投影矩阵 $P=A(A^{\top}A)^{-1}A^{\top}$，求 $\boldsymbol x=(1,2,3)^{\top}$ 在 $U$ 上的投影，并验证误差与 $U$ 正交。

??? note "解答"
    $A^{\top}A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$\det=3$，故 $(A^{\top}A)^{-1}=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$；$A(A^{\top}A)^{-1}=\tfrac13\begin{pmatrix}2&1&-1\\-1&1&2\end{pmatrix}$，于是

    $$P=\tfrac13\begin{pmatrix}2&1&-1\\1&2&1\\-1&1&2\end{pmatrix}.$$

    $P\boldsymbol x=\tfrac13(1,8,7)^{\top}$；误差 $\boldsymbol x-P\boldsymbol x=\tfrac13(2,-2,2)^{\top}$，与 $A$ 的两列内积分别为 $\tfrac13(2-2)=0$ 与 $\tfrac13(-2+2)=0$，确为正交，投影点就是最近点。

    两个自检：$P$ 对称、$\operatorname{tr}P=2=\dim U$；幂等性 $P(P\boldsymbol x)=P\boldsymbol x$ 也成立。$\square$

!!! example "例 5.1（$2\times2$ 的 SVD 与秩 $1$ 近似）"
    求 $A=\begin{pmatrix}2&2\\-1&1\end{pmatrix}$ 的 SVD，并给出最优秩 $1$ 近似及其误差。

??? note "解答"
    $A^{\top}A=\begin{pmatrix}5&3\\3&5\end{pmatrix}$ 的特征值为 $8,2$，故 $\sigma_1=2\sqrt2$、$\sigma_2=\sqrt2$，对应单位特征向量 $\boldsymbol v_1=\tfrac1{\sqrt2}(1,1)^{\top}$、$\boldsymbol v_2=\tfrac1{\sqrt2}(1,-1)^{\top}$。

    由 $\boldsymbol u_i=A\boldsymbol v_i/\sigma_i$：$A\boldsymbol v_1=(2\sqrt2,0)^{\top}$ 给出 $\boldsymbol u_1=(1,0)^{\top}$；$A\boldsymbol v_2=(0,-\sqrt2)^{\top}$ 给出 $\boldsymbol u_2=(0,-1)^{\top}$。于是

    $$A=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\begin{pmatrix}2\sqrt2&0\\0&\sqrt2\end{pmatrix}\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.$$

    自检：$|\det A|=4=\sigma_1\sigma_2=2\sqrt2\cdot\sqrt2$。秩 $1$ 近似 $\hat A_1=\sigma_1\boldsymbol u_1\boldsymbol v_1^{\top}=\begin{pmatrix}2&2\\0&0\end{pmatrix}$，误差 $A-\hat A_1=\begin{pmatrix}0&0\\-1&1\end{pmatrix}$ 的谱范数与 Frobenius 范数都等于 $\sqrt2=\sigma_2$，与定理 5.2 的两种范数一致。$\square$

## 习题

1. 用 SVD 证明：对任意 $A\in\mathbb{R}^{m\times n}$，$AA^{+}$ 是到 $\operatorname{Im}A$ 的正交投影，$A^{+}A$ 是到 $\operatorname{Im}A^{\top}$ 的正交投影；并说明何时 $A^{+}=A^{\top}$。
2. 证明 $\|A-\hat A_k\|_F^2=\sum_{i>k}\sigma_i^2$，说明它与定理 5.2 的谱范数版本相容（$\|M\|_2\le\|M\|_F$），并用例 5.1 的矩阵核验 $k=1$。
3. 对 $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ 求特征值、代数重数与几何重数，判断能否对角化；再求两个奇异值，并解释为什么 SVD 不受缺陷影响。

??? note "习题答案"
    **1.** 由 $A=U\Sigma V^{\top}$、$A^{+}=V\Sigma^{+}U^{\top}$ 得 $AA^{+}=U_rU_r^{\top}$ 与 $A^{+}A=V_rV_r^{\top}$。对称与幂等由 $U_r^{\top}U_r=I=V_r^{\top}V_r$ 直接得到，像分别是 $\operatorname{col}U_r=\operatorname{Im}A$ 与 $\operatorname{col}V_r=\operatorname{Im}A^{\top}$，定理 3.1 遂给出两条投影。当 $A$ 的列标准正交时 $A^{\top}A=I$，$A^{+}=(A^{\top}A)^{-1}A^{\top}=A^{\top}$，投影退化为 $AA^{\top}$。

    **2.** 由第三步的正交性，$A-\hat A_k=\sum_{i>k}\sigma_i\boldsymbol u_i\boldsymbol v_i^{\top}$ 的秩 $1$ 项两两 Frobenius 正交，故范数平方等于系数平方和 $\sum_{i>k}\sigma_i^2$。谱范数与 Frobenius 范数满足 $\|M\|_2\le\|M\|_F\le\sqrt{\operatorname{rk}M}\,\|M\|_2$，两版本一致而 Frobenius 更严。例 5.1 中 $A-\hat A_1=\begin{pmatrix}0&0\\-1&1\end{pmatrix}$ 秩为 $1$，两种范数都等于 $\sqrt2=\sigma_2$，平方和为 $2=\sigma_2^2$。

    **3.** 特征多项式 $(1-\lambda)^2$，故 $\lambda=1$ 代数重数为 $2$；$A-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ 秩为 $1$，$E_1=\operatorname{span}\{(1,0)^{\top}\}$ 几何重数为 $1<2$，矩阵缺陷、不可对角化。奇异值由 $A^{\top}A=\begin{pmatrix}1&1\\1&2\end{pmatrix}$ 的特征值 $(3\pm\sqrt5)/2$ 开方得 $\sigma_{1,2}=\sqrt{(3\pm\sqrt5)/2}\approx1.6180,\ 0.6180$，且 $\sigma_1\sigma_2=|\det A|=1$。SVD 只要求两组正交基而不要求特征向量本身构成基，故对缺陷矩阵依然存在。

## 相关页面

- [向量空间与基](../linear-algebra/axler-vector-spaces.md)：向量空间、子空间、线性无关、基与维数的公理化处理。
- [线性映射与矩阵](../linear-algebra/axler-linear-maps.md)：核与像、矩阵表示、可逆性与秩，第 1 节的展开版本。
- [内积空间与谱定理](../linear-algebra/axler-inner-product.md)：Gram–Schmidt、正交投影与正算子的系统讨论，第 2 到 4 节的严格来源。
- [奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)：SVD 的数值算法、伪逆与最小范数解，第 5 节的算法侧。
- [正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)：Householder 反射、Gram–Schmidt 的数值稳定性与最小二乘。
- [高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)：主元策略、增长因子与条件数，第 6 节表格的后半段。
- [概率、分布与推断](probability-distributions.md)：协方差的谱分解、白化与高斯采样，把本页的对称矩阵用作协方差。
