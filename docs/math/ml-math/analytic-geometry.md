# 解析几何与几何变换

机器学习里的几何问题通常只有三个动作：量距离、转坐标、算体积。范数决定「多远」，内积决定「夹角与正交」，旋转矩阵把「只转不缩放」写成 $R^\top R=I$，仿射映射在此之上再加平移，而行列式把「体积放大多少」压成一个数。这一页按这条线索走：先建立范数与内积的语言，再讨论 $SO(n)$ 与 Rodrigues 公式，随后把平移纳入仿射空间与齐次坐标，最后用行列式解释定向体积的缩放。

!!! tip "前置与后续"
    前置：[线性代数](../linear-algebra/index.md)中的向量空间、基与线性映射，[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)中的 $p$-范数、谱范数与条件数。
    后续：投影与最小二乘的算法见[正交化与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)，用范数度量收敛与正则见[机器学习的连续优化](continuous-optimization.md)，协方差作为内积见[概率、分布与推断](probability-distributions.md)。

## 1. 范数、距离与单位球

模型的好坏最后都被写成一个数：残差、正则项、对抗扰动的大小。选哪种「大小」不是记号问题，它决定了误差的形状，也决定了单位球的形状。

!!! abstract "定义 1.1（范数）"
    设 $V$ 是实向量空间。函数 $\|\cdot\|:V\to\mathbb R$ 称为**范数**，若对一切 $\boldsymbol x,\boldsymbol y\in V$、$\lambda\in\mathbb R$ 满足：绝对齐次 $\|\lambda\boldsymbol x\|=|\lambda|\,\|\boldsymbol x\|$；三角不等式 $\|\boldsymbol x+\boldsymbol y\|\le\|\boldsymbol x\|+\|\boldsymbol y\|$；正定 $\|\boldsymbol x\|\ge0$，且 $\|\boldsymbol x\|=0$ 当且仅当 $\boldsymbol x=\boldsymbol 0$。

由范数诱导的距离是 $d(\boldsymbol x,\boldsymbol y)=\|\boldsymbol x-\boldsymbol y\|$，它自动满足正定、对称与三角不等式；距离只需要范数，不需要内积。

!!! abstract "定义 1.2（$p$-范数与单位球）"
    对 $1\le p<\infty$，$\|\boldsymbol x\|_p=\big(\sum_{i=1}^n|x_i|^p\big)^{1/p}$；$p=\infty$ 时 $\|\boldsymbol x\|_\infty=\max_i|x_i|$。单位球是 $B_p=\{\boldsymbol x\in\mathbb R^n:\|\boldsymbol x\|_p\le1\}$。$p=1,2,\infty$ 分别称为曼哈顿范数、欧氏范数与最大范数。

只有 $p\ge1$ 才是范数：$p=1/2$ 时取 $\boldsymbol x=(1,0)^\top$、$\boldsymbol y=(0,1)^\top$，有 $\|\boldsymbol x+\boldsymbol y\|_{1/2}=4>2=\|\boldsymbol x\|_{1/2}+\|\boldsymbol y\|_{1/2}$，三角不等式失效。单位球的形状直接对应先验：$B_1$ 的菱形把质量推向坐标轴，$B_2$ 的圆盘旋转不变，$B_\infty$ 的方盒只看最大分量。

!!! abstract "命题 1.1（$p$-范数的单调性与极限）"
    对 $1\le p\le q\le\infty$ 与任意 $\boldsymbol x\in\mathbb R^n$，有 $\|\boldsymbol x\|_q\le\|\boldsymbol x\|_p$，且 $\lim_{p\to\infty}\|\boldsymbol x\|_p=\|\boldsymbol x\|_\infty$。

??? note "证明"
    **要证**：$p$ 增大时范数不增，且 $p\to\infty$ 时趋于最大分量。

    **已知**：$p$-范数的定义；若 $\|\boldsymbol y\|_p=1$，则 $\sum_i|y_i|^p=1$，故每个 $|y_i|\le1$。

    **第一步（归一化）**：$\boldsymbol x\ne\boldsymbol 0$ 时令 $\boldsymbol y=\boldsymbol x/\|\boldsymbol x\|_p$，则 $\|\boldsymbol y\|_p=1$。对 $q<\infty$，由 $|y_i|\le1$ 得 $|y_i|^q\le|y_i|^p$，于是 $\|\boldsymbol y\|_q^q=\sum_i|y_i|^q\le\sum_i|y_i|^p=1$；$q=\infty$ 时同样有 $\|\boldsymbol y\|_\infty\le1$。乘以 $\|\boldsymbol x\|_p$ 即得单调性。

    **第二步（夹逼）**：记 $M=\max_i|x_i|$。若 $M=0$ 则 $\boldsymbol x=\boldsymbol 0$，结论显然；否则 $M^p\le\sum_i|x_i|^p\le nM^p$，开 $p$ 次方得

    $$M\le\|\boldsymbol x\|_p\le n^{1/p}M.$$

    $n^{1/p}\to1$，由夹逼定理 $\|\boldsymbol x\|_p\to M=\|\boldsymbol x\|_\infty$。

    **结论**：$p$ 越大单位球越小，$B_1\supseteq B_2\supseteq\cdots\supseteq B_\infty$，且 $p\to\infty$ 时 $p$-范数连续地过渡到最大范数。$\square$

## 2. 内积诱导的几何

内积比范数多一层结构：它不仅能给出长度，还能判断两个方向是否垂直。机器学习里的「去相关」「白化」「核函数」本质上都在换一个内积，然后在新内积下重新定义长度与夹角。

!!! abstract "定义 2.1（内积）"
    双线性、对称、正定的映射 $\langle\cdot,\cdot\rangle:V\times V\to\mathbb R$ 称为**内积**：$\langle\lambda\boldsymbol x+\mu\boldsymbol y,\boldsymbol z\rangle=\lambda\langle\boldsymbol x,\boldsymbol z\rangle+\mu\langle\boldsymbol y,\boldsymbol z\rangle$，$\langle\boldsymbol x,\boldsymbol y\rangle=\langle\boldsymbol y,\boldsymbol x\rangle$，且 $\boldsymbol x\ne\boldsymbol 0$ 时 $\langle\boldsymbol x,\boldsymbol x\rangle>0$。它诱导范数 $\|\boldsymbol x\|=\sqrt{\langle\boldsymbol x,\boldsymbol x\rangle}$。

在标准坐标下，任何内积都可写成 $\langle\boldsymbol x,\boldsymbol y\rangle=\boldsymbol x^\top A\boldsymbol y$，其中 $A$ 对称正定；$A=I$ 时就是点积。并非每个范数都来自内积：平行四边形恒等式 $\|\boldsymbol x+\boldsymbol y\|^2+\|\boldsymbol x-\boldsymbol y\|^2=2\|\boldsymbol x\|^2+2\|\boldsymbol y\|^2$ 是必要条件；当 $n\ge2$ 时，$p$-范数中只有 $p=2$ 满足。

!!! abstract "定理 2.1（Cauchy–Schwarz 不等式）"
    设 $\langle\cdot,\cdot\rangle$ 是内积，$\|\cdot\|$ 是其诱导范数，则对任意 $\boldsymbol x,\boldsymbol y\in V$，

    $$|\langle\boldsymbol x,\boldsymbol y\rangle|\le\|\boldsymbol x\|\,\|\boldsymbol y\|,$$

    等号成立当且仅当 $\boldsymbol x,\boldsymbol y$ 线性相关。

??? note "证明"
    **要证**：内积的绝对值不超过长度乘积，且等号只在共线时出现。

    **已知**：内积双线性、对称、正定，故 $\|\boldsymbol x\|^2=\langle\boldsymbol x,\boldsymbol x\rangle\ge0$。

    **第一步（平凡情形）**：$\boldsymbol y=\boldsymbol 0$ 时两边为 $0$，且 $\boldsymbol x,\boldsymbol y$ 线性相关，结论成立。

    **第二步（投影化归）**：设 $\boldsymbol y\ne\boldsymbol 0$，令 $t=\langle\boldsymbol x,\boldsymbol y\rangle/\langle\boldsymbol y,\boldsymbol y\rangle$。由正定性

    $$0\le\|\boldsymbol x-t\boldsymbol y\|^2=\|\boldsymbol x\|^2-2t\langle\boldsymbol x,\boldsymbol y\rangle+t^2\|\boldsymbol y\|^2=\|\boldsymbol x\|^2-\frac{\langle\boldsymbol x,\boldsymbol y\rangle^2}{\|\boldsymbol y\|^2}.$$

    移项得 $\langle\boldsymbol x,\boldsymbol y\rangle^2\le\|\boldsymbol x\|^2\|\boldsymbol y\|^2$，开方即得不等式。

    **第三步（等号）**：等号成立当且仅当 $\|\boldsymbol x-t\boldsymbol y\|=0$，即 $\boldsymbol x=t\boldsymbol y$；结合第一步，这正是线性相关。

    **结论**：内积的绝对值被长度乘积控制，夹角 $\cos\omega=\langle\boldsymbol x,\boldsymbol y\rangle/(\|\boldsymbol x\|\|\boldsymbol y\|)$ 因此落在 $[-1,1]$。$\square$

!!! abstract "定义 2.2（角度、正交与标准正交）"
    对非零向量 $\boldsymbol x,\boldsymbol y$，满足 $\cos\omega=\langle\boldsymbol x,\boldsymbol y\rangle/(\|\boldsymbol x\|\|\boldsymbol y\|)$ 的唯一 $\omega\in[0,\pi]$ 称为它们的**夹角**。若 $\langle\boldsymbol x,\boldsymbol y\rangle=0$，称 $\boldsymbol x$ 与 $\boldsymbol y$ **正交**，记作 $\boldsymbol x\perp\boldsymbol y$；若一组向量两两正交且长度都为 $1$，称为**标准正交**。

角度依赖内积的选择：同一对向量在点积下可能垂直，换一个正定矩阵 $A$ 后就不再垂直。正交是「在指定内积下成直角」，不是绝对的几何事实。

!!! abstract "定理 2.2（正交投影与勾股定理）"
    设 $\boldsymbol u_1,\dots,\boldsymbol u_k$ 标准正交，$\boldsymbol p=\sum_{i=1}^k\langle\boldsymbol x,\boldsymbol u_i\rangle\boldsymbol u_i$。则 $\boldsymbol x-\boldsymbol p$ 与每个 $\boldsymbol u_j$ 正交，且

    $$\|\boldsymbol x\|^2=\|\boldsymbol p\|^2+\|\boldsymbol x-\boldsymbol p\|^2,\qquad \|\boldsymbol p\|^2=\sum_{i=1}^k\langle\boldsymbol x,\boldsymbol u_i\rangle^2.$$

??? note "证明"
    **要证**：残差与每个基向量正交，且长度按勾股定理分解。

    **已知**：$\langle\boldsymbol u_i,\boldsymbol u_j\rangle=\delta_{ij}$；内积对两个变量线性。

    **第一步（残差正交）**：$\langle\boldsymbol x-\boldsymbol p,\boldsymbol u_j\rangle=\langle\boldsymbol x,\boldsymbol u_j\rangle-\sum_i\langle\boldsymbol x,\boldsymbol u_i\rangle\langle\boldsymbol u_i,\boldsymbol u_j\rangle=\langle\boldsymbol x,\boldsymbol u_j\rangle-\langle\boldsymbol x,\boldsymbol u_j\rangle=0$。

    **第二步（勾股定理）**：$\boldsymbol p\perp(\boldsymbol x-\boldsymbol p)$，故 $\|\boldsymbol x\|^2=\|\boldsymbol p+(\boldsymbol x-\boldsymbol p)\|^2=\|\boldsymbol p\|^2+\|\boldsymbol x-\boldsymbol p\|^2$。

    **第三步（投影长度）**：$\|\boldsymbol p\|^2=\sum_i\sum_j\langle\boldsymbol x,\boldsymbol u_i\rangle\langle\boldsymbol x,\boldsymbol u_j\rangle\delta_{ij}=\sum_i\langle\boldsymbol x,\boldsymbol u_i\rangle^2$。

    **结论**：标准正交基下的坐标就是内积 $\langle\boldsymbol x,\boldsymbol u_i\rangle$，投影把长度拆成互不干扰的两段；最小二乘、PCA 与核方法都建立在这个分解上。$\square$

## 3. 正交矩阵与旋转

正交矩阵是「保长度、不缩放」的线性映射：它保持长度、距离与夹角。行列式把这类映射分成两类——$+1$ 是旋转，$-1$ 是含反射的旋转。三维旋转另外有一个紧凑的参数化：一根轴加一个角。

!!! abstract "定义 3.1（正交矩阵）"
    方阵 $A\in\mathbb R^{n\times n}$ 称为**正交矩阵**，若 $A^\top A=AA^\top=I$，等价于它的列（从而行）构成标准正交基；此时 $A^{-1}=A^\top$。所有正交矩阵构成正交群 $O(n)$。

!!! abstract "定理 3.1（正交变换保持长度、角度与距离）"
    设 $A$ 正交，则对任意 $\boldsymbol x,\boldsymbol y$，

    $$\langle A\boldsymbol x,A\boldsymbol y\rangle=\langle\boldsymbol x,\boldsymbol y\rangle,\qquad \|A\boldsymbol x\|=\|\boldsymbol x\|,\qquad \|A\boldsymbol x-A\boldsymbol y\|=\|\boldsymbol x-\boldsymbol y\|,$$

    且 $|\det A|=1$。

??? note "证明"
    **要证**：内积、长度、距离都不变，且行列式为 $\pm1$。

    **已知**：$A^\top A=I$；$\det(A^\top)=\det A$，$\det(AB)=\det A\det B$。

    **第一步（保内积）**：$\langle A\boldsymbol x,A\boldsymbol y\rangle=(A\boldsymbol x)^\top(A\boldsymbol y)=\boldsymbol x^\top A^\top A\boldsymbol y=\boldsymbol x^\top\boldsymbol y$。

    **第二步（保长度与夹角）**：取 $\boldsymbol y=\boldsymbol x$ 得 $\|A\boldsymbol x\|=\|\boldsymbol x\|$；距离 $\|A\boldsymbol x-A\boldsymbol y\|=\|A(\boldsymbol x-\boldsymbol y)\|=\|\boldsymbol x-\boldsymbol y\|$；夹角的分子与分母同时不变。

    **第三步（行列式）**：$1=\det I=\det(A^\top A)=\det(A^\top)\det A=(\det A)^2$，故 $\det A=\pm1$。

    **结论**：$A\in O(n)$；$\det A=1$ 时定向不变（旋转），$\det A=-1$ 时定向反转（反射）。$\square$

!!! abstract "定义 3.2（$SO(n)$ 与旋转矩阵）"
    行列式为 $1$ 的正交矩阵构成**特殊正交群** $SO(n)$。平面旋转矩阵为

    $$R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.$$

    记 $c=\cos\theta$、$s=\sin\theta$，绕三个坐标轴的旋转矩阵分别是

    $$R_1(\theta)=\begin{pmatrix}1&0&0\\0&c&-s\\0&s&c\end{pmatrix},\quad R_2(\theta)=\begin{pmatrix}c&0&s\\0&1&0\\-s&0&c\end{pmatrix},\quad R_3(\theta)=\begin{pmatrix}c&-s&0\\s&c&0\\0&0&1\end{pmatrix}.$$

在二维，$R(\theta)R(\phi)=R(\theta+\phi)$，所有平面旋转可交换；到三维，绕不同轴的旋转一般不可交换，顺序会改变结果。

!!! abstract "定理 3.2（Rodrigues 公式）"
    设 $\boldsymbol k\in\mathbb R^3$ 是单位向量，$\theta\in\mathbb R$，

    $$K=[\boldsymbol k]_\times=\begin{pmatrix}0&-k_3&k_2\\k_3&0&-k_1\\-k_2&k_1&0\end{pmatrix},\qquad R(\boldsymbol k,\theta)=I+\sin\theta\,K+(1-\cos\theta)K^2.$$

    则 $R(\boldsymbol k,\theta)\in SO(3)$，它固定 $\boldsymbol k$，并在 $\boldsymbol k^\perp$ 上诱导转角为 $\theta$ 的平面旋转；反之每个 $R\in SO(3)$ 都可写成这种轴角形式。

??? note "证明"
    **要证**：$R(\boldsymbol k,\theta)$ 是旋转、固定轴 $\boldsymbol k$、在轴的正交补上转 $\theta$；且任意 $SO(3)$ 元素都有这种表示。

    **已知**：$\boldsymbol k$ 是单位向量，$K\boldsymbol k=\boldsymbol 0$，$K^2=\boldsymbol k\boldsymbol k^\top-I$，$K^3=-K$，$K^4=-K^2$，$K^\top=-K$。

    **第一步（不动轴）**：$K\boldsymbol k=\boldsymbol 0$ 与 $K^2\boldsymbol k=\boldsymbol 0$ 给出 $R(\boldsymbol k,\theta)\boldsymbol k=\boldsymbol k$。

    **第二步（平面旋转）**：对任意 $\boldsymbol v$ 分解为 $\boldsymbol v=(\boldsymbol k^\top\boldsymbol v)\boldsymbol k+\boldsymbol v_\perp$，其中 $\boldsymbol v_\perp\perp\boldsymbol k$。则 $K\boldsymbol v=\boldsymbol k\times\boldsymbol v_\perp$，$K^2\boldsymbol v=-\boldsymbol v_\perp$，于是

    $$R\boldsymbol v=(\boldsymbol k^\top\boldsymbol v)\boldsymbol k+\cos\theta\,\boldsymbol v_\perp+\sin\theta\,(\boldsymbol k\times\boldsymbol v_\perp).$$

    $\boldsymbol k\times\boldsymbol v_\perp$ 与 $\boldsymbol v_\perp$ 等长且再转 $90^\circ$，故右端正是 $\boldsymbol k^\perp$ 内转角 $\theta$ 的旋转。

    **第三步（正交与行列式）**：由 $K^\top=-K$ 与 $K^3=-K$，

    $$R^\top R=I+\big(2(1-\cos\theta)-\sin^2\theta-(1-\cos\theta)^2\big)K^2=I,$$

    故 $R$ 正交；它在 $\boldsymbol k$ 上为恒等、在 $\boldsymbol k^\perp$ 上为平面旋转，所以 $\det R=1$。

    **第四步（存在性）**：$R\in SO(3)$ 的特征多项式是三次实系数多项式，故有实特征值；正交矩阵的实特征值为 $\pm1$，若没有实特征值 $1$，则实根全为 $-1$、复根为模 $1$ 的共轭对，必有 $\det R=-1$，与 $\det R=1$ 矛盾。取单位特征向量 $\boldsymbol k$，$R$ 在 $\boldsymbol k^\perp$ 上是行列式为 $1$ 的正交变换，即某个角 $\theta$ 的平面旋转；它与 $R(\boldsymbol k,\theta)$ 在 $\boldsymbol k$ 与 $\boldsymbol k^\perp$ 上作用相同，故相等。

    **结论**：$SO(3)$ 的每个元素都由一根轴与一个角确定，Rodrigues 公式把这三个参数写成显式的 $3\times3$ 矩阵。$\square$

轴角表示在数值上还有一个好处：只有三个参数，插值时不会破坏正交性；代价是轴角在 $\theta=\pi$ 附近有奇异，工程上常用四元数替代。长时间连乘旋转矩阵后，舍入误差会让 $R^\top R$ 逐渐偏离 $I$，需要周期性重新正交化（例如极分解或 QR）。

## 4. 仿射空间与仿射映射

线性映射把原点固定，但真实模型几乎总有偏置：全连接层是 $\boldsymbol y=A\boldsymbol x+\boldsymbol b$，相机外参是旋转加平移，BatchNorm 的缩放平移也是仿射的。仿射空间是「可以不过原点的线性空间」，仿射映射就是「线性映射加平移」。

!!! abstract "定义 4.1（仿射子空间）"
    设 $U\subseteq V$ 是子空间，$\boldsymbol x_0\in V$。集合 $L=\boldsymbol x_0+U=\{\boldsymbol x_0+\boldsymbol u:\boldsymbol u\in U\}$ 称为**仿射子空间**，$U$ 是它的方向空间，$\boldsymbol x_0$ 是支撑点。若 $(\boldsymbol b_1,\dots,\boldsymbol b_k)$ 是 $U$ 的基，则 $L$ 可参数化为 $\boldsymbol x=\boldsymbol x_0+\sum_{i=1}^k\lambda_i\boldsymbol b_i$；$k=1$ 是直线，$k=2$ 是平面，$k=n-1$ 是超平面（低维时名称可能重合）。

当 $\boldsymbol x_0\notin U$ 时，$L$ 不含原点，因此不是向量子空间；但它与 $U$ 只差一个平移，维数、平行性与相交结构都继承自 $U$。

!!! abstract "定义 4.2（仿射映射）"
    设 $A:V\to W$ 是线性映射，$\boldsymbol b\in W$。映射 $\phi(\boldsymbol x)=A\boldsymbol x+\boldsymbol b$ 称为**仿射映射**，$\boldsymbol b$ 称为平移向量；它等于「先做线性映射 $A$，再平移 $\boldsymbol b$」。

!!! abstract "定理 4.1（仿射映射的复合与齐次坐标）"
    设 $\phi(\boldsymbol x)=A\boldsymbol x+\boldsymbol b$，$\psi(\boldsymbol y)=C\boldsymbol y+\boldsymbol d$。则 $\psi\circ\phi(\boldsymbol x)=(CA)\boldsymbol x+(C\boldsymbol b+\boldsymbol d)$；若 $A$ 可逆，$\phi^{-1}(\boldsymbol y)=A^{-1}(\boldsymbol y-\boldsymbol b)$。把 $\boldsymbol x$ 写成齐次坐标 $\tilde{\boldsymbol x}=(\boldsymbol x,1)$，则 $\phi$ 对应块矩阵

    $$\tilde A=\begin{pmatrix}A&\boldsymbol b\\\boldsymbol 0^\top&1\end{pmatrix},\qquad \tilde A\tilde{\boldsymbol x}=\begin{pmatrix}A\boldsymbol x+\boldsymbol b\\1\end{pmatrix},$$

    复合对应矩阵乘积，逆对应 $\tilde A^{-1}=\begin{pmatrix}A^{-1}&-A^{-1}\boldsymbol b\\\boldsymbol 0^\top&1\end{pmatrix}$。

??? note "证明"
    **要证**：复合仍为仿射且参数为 $(CA,C\boldsymbol b+\boldsymbol d)$；可逆时逆映射为 $A^{-1}(\boldsymbol y-\boldsymbol b)$；齐次坐标下复合对应块矩阵乘积。

    **已知**：$A,C$ 是线性映射，块矩阵乘法规则，$\boldsymbol 0^\top$ 是零行向量。

    **第一步（复合）**：$(\psi\circ\phi)(\boldsymbol x)=C(A\boldsymbol x+\boldsymbol b)+\boldsymbol d=(CA)\boldsymbol x+(C\boldsymbol b+\boldsymbol d)$。

    **第二步（逆）**：$A$ 可逆时解 $\boldsymbol y=A\boldsymbol x+\boldsymbol b$ 得 $\boldsymbol x=A^{-1}(\boldsymbol y-\boldsymbol b)$，它仍是仿射映射。

    **第三步（齐次坐标）**：$\tilde A\tilde{\boldsymbol x}=\begin{pmatrix}A&\boldsymbol b\\\boldsymbol 0^\top&1\end{pmatrix}\begin{pmatrix}\boldsymbol x\\1\end{pmatrix}=\begin{pmatrix}A\boldsymbol x+\boldsymbol b\\1\end{pmatrix}$；两个这样的块矩阵相乘，左上角为 $CA$、右上角为 $C\boldsymbol b+\boldsymbol d$，与复合的参数一致。逆矩阵为 $\begin{pmatrix}A^{-1}&-A^{-1}\boldsymbol b\\\boldsymbol 0^\top&1\end{pmatrix}$。

    **结论**：仿射映射的复合与求逆都可以用 $(n+1)\times(n+1)$ 矩阵的乘法与求逆完成，平移因此在齐次坐标里变成线性运算。$\square$

齐次坐标的代价是末尾多一维，但它把「旋转 + 平移」统一成一个矩阵，图形学与机器人学里的位姿连乘因此只是一次矩阵乘法。注意最后一行必须保持 $(0,\ldots,0,1)$，否则得到的是射影变换而不是仿射变换。

## 5. 行列式：定向体积的缩放

行列式常被当作解方程的工具，几何上它是**定向体积的缩放因子**：矩阵的列向量张成一个平行六面体，$|\det A|$ 是它的体积，符号记录这组列向量相对标准基是右手系还是左手系。换元积分里的 Jacobian、正态密度的 $|\Sigma|^{-1/2}$、归一化流的似然修正，用的都是这个解释。

!!! abstract "定义 5.1（行列式）"
    对 $A=(a_{ij})\in\mathbb R^{n\times n}$，

    $$\det A=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\prod_{i=1}^n a_{i,\sigma(i)},$$

    其中 $S_n$ 是 $n$ 元置换群，$\operatorname{sgn}(\sigma)$ 是置换的符号。等价地，$\det$ 是列向量的多重线性、交错函数，并满足 $\det I=1$；它满足 $\det(AB)=\det A\det B$、$\det(A^\top)=\det A$，且 $\det A\ne0$ 当且仅当列向量线性无关。

!!! abstract "定理 5.1（行列式是定向体积）"
    设 $A=[\boldsymbol a_1,\dots,\boldsymbol a_n]$，$P=\{\sum_{i=1}^n t_i\boldsymbol a_i:0\le t_i\le1\}$ 是列向量张成的平行六面体。则 $\operatorname{vol}(P)=|\det A|$；$\det A>0$ 表示 $(\boldsymbol a_1,\dots,\boldsymbol a_n)$ 与标准基同向，$\det A<0$ 表示反向。

??? note "证明"
    **要证**：有向体积等于 $\det A$，从而体积等于 $|\det A|$，符号等于定向。

    **已知**：行列式是列向量的多重线性、交错函数，且 $\det I=1$；几何上有向体积对每条棱多重线性，交换两条棱反号，单位立方体体积为 $1$。

    **第一步（体积的多重线性）**：固定其余棱，把一条棱伸长 $\lambda$ 倍，有向体积变为 $\lambda$ 倍（普通体积变为 $|\lambda|$ 倍）；把一条棱拆成 $\boldsymbol u+\boldsymbol v$，两个平行六面体拼成原体（Cavalieri 原理），有向体积相加。故有向体积对每条棱线性。

    **第二步（交错性）**：交换两条棱是镜像，体积不变而定向反转，故有向体积反号；两条棱相同时图形退化，体积为 $0$。这正是一个交错多重线性函数。

    **第三步（唯一性）**：把 $A$ 的列按标准基展开，多重线性给出 $n^n$ 项，交错性杀掉重复指标，只剩排列项；每一项的系数是 $\operatorname{sgn}(\sigma)$，所以有向体积恰好等于 $\sum_\sigma\operatorname{sgn}(\sigma)\prod_i a_{i,\sigma(i)}=\det A$。

    **结论**：$|\det A|$ 是体积，$\det A>0$ 表示列向量构成右手系，$\det A<0$ 表示左手系；$\det A=0$ 时列向量线性相关，体积为零。$\square$

!!! abstract "定理 5.2（线性映射的体积缩放）"
    设 $T(\boldsymbol x)=A\boldsymbol x$，$A\in\mathbb R^{n\times n}$，$S\subseteq\mathbb R^n$ 可测。则 $\operatorname{vol}(T(S))=|\det A|\operatorname{vol}(S)$；$\det A=0$ 时右端为 $0$，即 $T$ 把 $n$ 维体积压成低维。

??? note "证明"
    **要证**：线性映射把任意可测集的体积放大 $|\det A|$ 倍。

    **已知**：定理 5.1；体积对不交并可加；$\det(AB)=\det A\det B$。

    **第一步（单位立方体）**：$T$ 把单位立方体映成列向量张成的平行六面体，由定理 5.1，其体积为 $|\det A|$。

    **第二步（分割逼近）**：把 $S$ 分成边长 $h$ 的小立方体；线性性使每个小立方体的像仍是平行六面体，体积为 $h^n|\det A|$。对所有小立方体求和，再令 $h\to0$，即得 $\operatorname{vol}(T(S))=|\det A|\operatorname{vol}(S)$。

    **结论**：$\det A$ 是体积的相对变化率，$\det A=0$ 时映射降维，体积信息不可逆地丢失。$\square$

## 例题

!!! example "例 1（验证旋转矩阵并读出轴角）"
    设

    $$R=\frac13\begin{pmatrix}2&-2&1\\2&1&-2\\1&2&2\end{pmatrix}.$$

    验证 $R\in SO(3)$，求它的旋转角与转轴，并用 Rodrigues 公式从轴角还原 $R$。

??? note "解答"
    直接计算 $R^\top R$：三列两两正交且长度都为 $1$（例如第一、二列的内积为 $(4-2-2)/9=0$），故 $R^\top R=I$；按第一行展开得 $\det R=\frac1{27}(2\cdot6+2\cdot6+1\cdot3)=1$，所以 $R\in SO(3)$。

    迹为 $\operatorname{tr}R=\frac{2+1+2}{3}=\frac53$，故 $\cos\theta=\frac{\operatorname{tr}R-1}{2}=\frac13$，$\theta=\arccos\frac13\approx70.53^\circ$。解 $(R-I)\boldsymbol k=\boldsymbol 0$：第一行给出 $-k_1-2k_2+k_3=0$，第二行给出 $k_1-k_2-k_3=0$，联立得 $k_2=0$、$k_3=k_1$，故轴为 $\boldsymbol k=(1,0,1)^\top/\sqrt2$。

    Rodrigues 还原：$\sin\theta=\frac{2\sqrt2}{3}$，$K=\frac1{\sqrt2}\begin{pmatrix}0&-1&0\\1&0&-1\\0&1&0\end{pmatrix}$，$\sin\theta\,K=\frac23\begin{pmatrix}0&-1&0\\1&0&-1\\0&1&0\end{pmatrix}$，$(1-\cos\theta)K^2=\begin{pmatrix}-1/3&0&1/3\\0&-2/3&0\\1/3&0&-1/3\end{pmatrix}$；相加确实得到 $R$。

    三列标准正交且行列式为 $1$，这个矩阵是绕 $\boldsymbol k$ 的正旋转；若把 $\theta$ 换成 $-\theta$，轴不变而转向相反。$\square$

!!! example "例 2（仿射变换的复合与齐次坐标）"
    设 $f(\boldsymbol x)=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\boldsymbol x+\begin{pmatrix}1\\2\end{pmatrix}$，$g(\boldsymbol y)=\begin{pmatrix}2&0\\0&1\end{pmatrix}\boldsymbol y+\begin{pmatrix}0\\-1\end{pmatrix}$。求 $g\circ f$ 与 $f^{-1}$，并用齐次坐标验证 $g\circ f$。

??? note "解答"
    记 $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$、$\boldsymbol b=(1,2)^\top$，$C=\begin{pmatrix}2&0\\0&1\end{pmatrix}$、$\boldsymbol d=(0,-1)^\top$。则 $CA=\begin{pmatrix}0&-2\\1&0\end{pmatrix}$，$C\boldsymbol b+\boldsymbol d=\begin{pmatrix}2\\2\end{pmatrix}+\begin{pmatrix}0\\-1\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}$，故

    $$g\circ f(\boldsymbol x)=\begin{pmatrix}0&-2\\1&0\end{pmatrix}\boldsymbol x+\begin{pmatrix}2\\1\end{pmatrix}.$$

    由 $A^{-1}=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$，得 $f^{-1}(\boldsymbol y)=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\begin{pmatrix}y_1-1\\y_2-2\end{pmatrix}=\begin{pmatrix}y_2-2\\1-y_1\end{pmatrix}$。

    齐次矩阵为 $H_f=\begin{pmatrix}0&-1&1\\1&0&2\\0&0&1\end{pmatrix}$、$H_g=\begin{pmatrix}2&0&0\\0&1&-1\\0&0&1\end{pmatrix}$，乘积

    $$H_gH_f=\begin{pmatrix}0&-2&2\\1&0&1\\0&0&1\end{pmatrix},$$

    其左上 $2\times2$ 块与右上向量正是 $g\circ f$ 的参数。取 $\boldsymbol x=(1,1)^\top$ 检验：$f(\boldsymbol x)=(0,3)^\top$、$g(f(\boldsymbol x))=(0,2)^\top$，与公式一致。$\square$

!!! example "例 3（用行列式计算体积）"
    设 $A=[\boldsymbol r,\boldsymbol g,\boldsymbol b]=\begin{pmatrix}2&6&1\\0&1&4\\-8&0&-1\end{pmatrix}$。计算 $\det A$，给出三个列向量张成的平行六面体体积与定向；若交换前两列，体积与符号如何变化？

??? note "解答"
    按第一行展开：

    $$\det A=2\begin{vmatrix}1&4\\0&-1\end{vmatrix}-6\begin{vmatrix}0&4\\-8&-1\end{vmatrix}+1\begin{vmatrix}0&1\\-8&0\end{vmatrix}=2(-1)-6(32)+8=-186.$$

    故体积为 $|\det A|=186$。$\det A<0$ 说明 $(\boldsymbol r,\boldsymbol g,\boldsymbol b)$ 相对标准基是左手系；交换前两列等于交换矩阵的两列，行列式变号为 $+186$，体积仍为 $186$。

    这也说明符号只记录定向：把三个向量同时取反，行列式变为 $(-1)^3\det A=186$，体积不变而定向翻转。$\square$

## 习题

1. 证明 $\|\boldsymbol x\|_\infty\le\|\boldsymbol x\|_2\le\sqrt n\|\boldsymbol x\|_\infty$，并用 $\boldsymbol x=(1,-2,2)^\top$ 验证；说明对应的单位球包含关系。
2. 设 $R_1(\theta)$、$R_2(\theta)$ 分别为绕 $e_1$、$e_2$ 的旋转。计算 $R_1(\pi/2)R_2(\pi/2)$ 与 $R_2(\pi/2)R_1(\pi/2)$，说明三维旋转一般不交换；两者是否都属于 $SO(3)$？
3. 设 $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$，$S=\begin{pmatrix}1&1\\0&1\end{pmatrix}$。求 $\det A$ 与 $A$ 的列向量张成的平行四边形面积；再算 $\det(SA)$，验证剪切 $S$ 不改变面积。

??? note "习题答案"
    **1.** 对每个 $i$，$|x_i|^2\le\sum_j|x_j|^2$，故 $\max_i|x_i|\le\|\boldsymbol x\|_2$；又 $\|\boldsymbol x\|_2^2=\sum_i|x_i|^2\le n\max_i|x_i|^2$，开方得 $\|\boldsymbol x\|_2\le\sqrt n\|\boldsymbol x\|_\infty$。取 $\boldsymbol x=(1,-2,2)^\top$：$\|\boldsymbol x\|_\infty=2$、$\|\boldsymbol x\|_2=3$，而 $\sqrt3\cdot2\approx3.464$，不等式成立。第一式说明 $B_2\subseteq B_\infty$；第二式说明 $B_\infty\subseteq\sqrt n\,B_2$，一般没有 $B_\infty\subseteq B_2$。
    **2.** $R_1(\pi/2)=\begin{pmatrix}1&0&0\\0&0&-1\\0&1&0\end{pmatrix}$，$R_2(\pi/2)=\begin{pmatrix}0&0&1\\0&1&0\\-1&0&0\end{pmatrix}$。直接相乘得

    $$R_1R_2=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},\qquad R_2R_1=\begin{pmatrix}0&1&0\\0&0&1\\-1&0&0\end{pmatrix}.$$

    两者不同：$(R_1R_2)e_3=e_1$，而 $(R_2R_1)e_3=e_2$。它们都是正交矩阵且行列式为 $1$，所以都属于 $SO(3)$；差异只来自旋转顺序，说明 $SO(3)$ 非交换。
    **3.** $\det A=1\cdot4-2\cdot3=-2$，面积为 $2$。$SA=\begin{pmatrix}4&6\\3&4\end{pmatrix}$，$\det(SA)=16-18=-2=\det S\det A$（$\det S=1$），面积仍为 $2$；剪切把平行四边形压斜但不改变底与高，故体积不变。

## 相关页面

- [线性代数](../linear-algebra/index.md)：向量空间、基、线性映射与特征值，本页结论的代数底座。
- [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)：$p$-范数、诱导范数与条件数的系统处理。
- [正交化与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)：Gram–Schmidt、Householder 与正交矩阵的数值构造。
- [行列式与体积](../linear-algebra/axler-determinant-volume.md)：从多重线性与交错性推出体积解释的另一条路径。
- [概率、分布与推断](probability-distributions.md)：协方差作为内积、白化与马氏距离，接续本页的内积几何。
- [机器学习的连续优化](continuous-optimization.md)：范数在梯度、步长与收敛分析中的用法。