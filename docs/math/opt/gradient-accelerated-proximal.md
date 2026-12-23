# 邻近算子与近似点梯度法

复合问题 $\min_{\boldsymbol{x}} f(\boldsymbol{x})+h(\boldsymbol{x})$ 中，$f$ 光滑而 $h$ 非光滑但结构简单（如 $\ell_1$ 范数、指示函数、核范数）。本页把“让 $h$ 小”与“离当前点近”折中为邻近算子并给出其变分刻画，再与梯度步拼成近似点梯度法，最后证明固定步长 $t\le1/L$ 下函数值以 $\mathcal{O}(1/k)$ 收敛。

!!! tip "前置与后续"
    前置：[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的次微分与投影，[凸函数](convex-functions.md) 的一阶条件与 $L$-光滑。
    后续：[重球法与 Nesterov 加速](gradient-accelerated-momentum.md) 给本页迭代加上外推。

## 1. 邻近算子

非光滑项 $h$ 不能求梯度，但若“让 $h$ 小”与“离当前点近”可以合成一次容易求解的子问题，光滑部分的梯度步就仍可沿用。

!!! abstract "定义 1.1（邻近算子）"
    设 $h:\mathbb{R}^n\to\mathbb{R}\cup\{+\infty\}$ 为恰当闭凸函数（闭凸与恰当的定义见[凸函数](convex-functions.md)），$t>0$。点 $\boldsymbol{x}$ 处的**邻近算子**（proximal operator）为

    $$\mathrm{prox}_{th}(\boldsymbol{x})=\arg\min_{\boldsymbol{u}}\left\{h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2\right\}.$$

参数 $t$ 越大越强调 $h$ 小，$t\to0^+$ 时 $\mathrm{prox}_{th}(\boldsymbol{x})\to\boldsymbol{x}$；$t=1$ 时简记为 $\mathrm{prox}_h(\boldsymbol{x})$。
当 $h=I_C$ 为闭凸集 $C$ 的**指示函数**（$C$ 内取 $0$、$C$ 外取 $+\infty$）时，它退化为到 $C$ 的投影 $\operatorname{Proj}_C(\boldsymbol{x})$（定义见[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定义 4.1）。

## 2. 邻近算子的良定义与变分刻画

邻近算子定义中的极小化目标含 $h$ 与二次项，先要保证最小点存在且唯一；一阶最优性条件则给出一个不必求导的判别式，下一节的软阈值证明全靠它。

!!! abstract "定理 2.1（邻近算子的良定义与变分刻画）"
    设 $h:\mathbb{R}^n\to\mathbb{R}\cup\{+\infty\}$ 为恰当闭凸函数，$t>0$。则

    1. 对任意 $\boldsymbol{x}\in\mathbb{R}^n$，$\mathrm{prox}_{th}(\boldsymbol{x})$ 存在且唯一；
    2. $\boldsymbol{u}=\mathrm{prox}_{th}(\boldsymbol{x})$ 当且仅当 $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。

??? note "证明"
    **要证**：$\varphi(\boldsymbol{u})=h(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$ 的最小点存在且唯一，且 $\boldsymbol{u}=\mathrm{prox}_{th}(\boldsymbol{x})$ 当且仅当 $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。

    **已知**：$h$ 恰当闭凸、$t>0$；恰当闭凸函数有仿射下界，即存在 $\boldsymbol{s},c$ 使 $h(\boldsymbol{u})\ge\boldsymbol{s}^{\top}\boldsymbol{u}+c$ 对一切 $\boldsymbol{u}$ 成立；$h$ 凸且二次项 $\frac{1}{2t}\|\cdot-\boldsymbol{x}\|_2^2$ 为 $1/t$-强凸，故 $\varphi$ 是 $1/t$-强凸的闭凸函数（[凸函数的定义与一二阶判据](convex-functions-basics.md) 定义 4.1）；
    Weierstrass 定理（下半连续函数在非空紧集上取到最小值）；次微分的定义（[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定义 1.1）。

    **第一步（存在性：强制增长给出紧水平集）**：由仿射下界，当 $\|\boldsymbol{u}\|_2\to\infty$ 时

    $$\varphi(\boldsymbol{u})\ge\boldsymbol{s}^{\top}\boldsymbol{u}+c+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2\to+\infty,$$

    故每个下水平集有界；取 $\boldsymbol{u}_0$ 使 $h(\boldsymbol{u}_0)<+\infty$，则水平集 $\{\varphi\le\varphi(\boldsymbol{u}_0)\}$ 非空；$\varphi$ 下半连续，故该水平集闭，结合有界性得紧，由 Weierstrass 定理给出最小点。

    **第二步（唯一性：中点严格更低）**：若 $\boldsymbol{u}_1\ne\boldsymbol{u}_2$ 都取到最小值 $\varphi^*$，由 $\varphi$ 的 $1/t$-强凸性（取 $\theta=\frac12$）得

    $$\varphi\Big(\frac{\boldsymbol{u}_1+\boldsymbol{u}_2}{2}\Big)\le\frac{\varphi(\boldsymbol{u}_1)+\varphi(\boldsymbol{u}_2)}{2}-\frac{1}{8t}\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2^2<\varphi^*,$$

    与 $\varphi^*$ 是最小值矛盾。

    **第三步（等价刻画：把残差与修正项分离）**：对任意 $\boldsymbol{v}$ 有恒等式

    $$\varphi(\boldsymbol{v})-\varphi(\boldsymbol{u})=\Big[h(\boldsymbol{v})-h(\boldsymbol{u})-\frac{1}{t}(\boldsymbol{x}-\boldsymbol{u})^{\top}(\boldsymbol{v}-\boldsymbol{u})\Big]+\frac{1}{2t}\|\boldsymbol{v}-\boldsymbol{u}\|_2^2.$$

    方括号对一切 $\boldsymbol{v}$ 非负等价于 $\frac{1}{t}(\boldsymbol{x}-\boldsymbol{u})\in\partial h(\boldsymbol{u})$，即 $\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$；此时 $\varphi(\boldsymbol{v})\ge\varphi(\boldsymbol{u})$ 对一切 $\boldsymbol{v}$ 成立，故 $\boldsymbol{u}$ 是 $\varphi$ 的最小点。
    反之，设方括号在某 $\boldsymbol{v}$ 处为负，记 $B(\boldsymbol{v})=h(\boldsymbol{v})-h(\boldsymbol{u})-\frac{1}{t}(\boldsymbol{x}-\boldsymbol{u})^{\top}(\boldsymbol{v}-\boldsymbol{u})<0$。令 $\boldsymbol{u}_\lambda=\boldsymbol{u}+\lambda(\boldsymbol{v}-\boldsymbol{u})$（$0<\lambda<1$）；由 $h$ 的凸性，$h(\boldsymbol{u}_\lambda)\le h(\boldsymbol{u})+\lambda\big(h(\boldsymbol{v})-h(\boldsymbol{u})\big)$，故

    $$\varphi(\boldsymbol{u}_\lambda)-\varphi(\boldsymbol{u})\le\lambda B(\boldsymbol{v})+\frac{\lambda^2}{2t}\|\boldsymbol{v}-\boldsymbol{u}\|_2^2<0$$

    对充分小的 $\lambda>0$ 成立，与 $\boldsymbol{u}$ 的最小性矛盾。

    **结论**：$\mathrm{prox}_{th}(\boldsymbol{x})$ 存在唯一，且 $\boldsymbol{u}=\mathrm{prox}_{th}(\boldsymbol{x})\iff\boldsymbol{x}-\boldsymbol{u}\in t\,\partial h(\boldsymbol{u})$。$\square$

这个刻画把邻近算子的计算化成包含关系 $\boldsymbol{x}-\boldsymbol{u}\in t\partial h(\boldsymbol{u})$，对 $\ell_1$ 范数这类可分函数可以逐坐标求解。

## 3. $\ell_1$ 范数的邻近算子：软阈值

$\ell_1$ 范数 $\|\boldsymbol{x}\|_1=\sum_{i=1}^n|x_i|$ 是最常见的非光滑项；它的邻近算子按坐标分离，闭式解就是软阈值，也是 LASSO 稀疏性的来源。

!!! abstract "定理 3.1（$\ell_1$ 范数的邻近算子是软阈值）"
    设 $h(\boldsymbol{x})=\|\boldsymbol{x}\|_1$，$t>0$。则 $\mathrm{prox}_{th}$ 逐分量作用：

    $$\big[\mathrm{prox}_{th}(\boldsymbol{x})\big]_i=\operatorname{sgn}(x_i)\max\{|x_i|-t,\,0\},\qquad i=1,\dots,n,$$

    其中 $\operatorname{sgn}$ 为符号函数。

??? note "证明"
    **要证**：$[\mathrm{prox}_{th}(\boldsymbol{x})]_i=\operatorname{sgn}(x_i)\max\{|x_i|-t,0\}$ 对 $i=1,\dots,n$ 成立。

    **已知**：定理 2.1(2) 的变分刻画；$|u|$ 的次微分为 $\partial|u|=\{1\}$（$u>0$）、$[-1,1]$（$u=0$）、$\{-1\}$（$u<0$）；$\ell_1$ 范数与 $\frac12\|\cdot\|_2^2$ 都按坐标分离。

    **第一步（解耦）**：将目标乘以 $t>0$ 得 $\sum_{i=1}^n\big(t|u_i|+\frac12(u_i-x_i)^2\big)$，各坐标一元函数的最优解拼起来就是全局最优解（定理 2.1(1)）。故只需解 $\min_u\{t|u|+\frac12(u-x)^2\}$。

    **第二步（写出最优性条件）**：由定理 2.1(2)，一元问题的最优解 $u$ 满足 $x-u\in t\,\partial|u|$。

    **第三步（分三种情形）**：若 $u>0$，则 $x-u=t$，故 $x>t$ 且 $u=x-t$；若 $u<0$，则 $x-u=-t$，故 $x<-t$ 且 $u=x+t$；若 $u=0$，则 $x\in[-t,t]$，即 $|x|\le t$。
    三种情形互斥且覆盖全部 $x$，解唯一（定理 2.1(1)），合并即 $u=\operatorname{sgn}(x)\max\{|x|-t,0\}$。

    **结论**：软阈值逐分量作用，绝对值不超过 $t$ 的分量被精确置零。$\square$

绝对值不超过 $t$ 的分量被置零，正是 LASSO 得到稀疏解的原因；这一公式也用于下一节每一步迭代。

## 4. 复合优化问题与近似点梯度法

当目标由光滑项与非光滑项相加，且 $h$ 的邻近算子容易计算时，把一次梯度步与一次邻近算子组合就得到可实现的迭代。

!!! abstract "定义 4.1（复合优化问题与近似点梯度法）"
    设 $f:\mathbb{R}^n\to\mathbb{R}$ 凸且 $\nabla f$ 为 $L$-利普希茨连续（即 $\|\nabla f(\boldsymbol{x})-\nabla f(\boldsymbol{y})\|_2\le L\|\boldsymbol{x}-\boldsymbol{y}\|_2$ 对一切 $\boldsymbol{x},\boldsymbol{y}$ 成立，$L>0$；这时称 $f$ 为 $L$-光滑），$h$ 为恰当闭凸函数且 $\mathrm{prox}_{th}$ 对 $t>0$ 容易计算。**复合优化问题**（composite optimization）为

    $$\min_{\boldsymbol{x}\in\mathbb{R}^n}\ \psi(\boldsymbol{x})=f(\boldsymbol{x})+h(\boldsymbol{x}).$$

    给定步长 $t_k>0$，**近似点梯度法**（proximal gradient method）的迭代为

    $$\boldsymbol{x}^{k+1}=\mathrm{prox}_{t_kh}\big(\boldsymbol{x}^k-t_k\nabla f(\boldsymbol{x}^k)\big).$$

    在复合凸问题中也称迭代收缩阈值算法（iterative shrinkage-thresholding algorithm，ISTA）。

每步只计算一次 $\nabla f$ 与一次 $\mathrm{prox}_{t_kh}$：$h$ 为 $\ell_1$ 范数时后者是逐分量软阈值。
LASSO 是标准例子：$f(\boldsymbol{x})=\frac12\|\boldsymbol{A}\boldsymbol{x}-\boldsymbol{b}\|_2^2$、$h(\boldsymbol{x})=\mu\|\boldsymbol{x}\|_1$（$\boldsymbol{A}\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$、$\mu>0$），此时 $\nabla f(\boldsymbol{x})=\boldsymbol{A}^{\top}(\boldsymbol{A}\boldsymbol{x}-\boldsymbol{b})$，$\mathrm{prox}_{t\mu\|\cdot\|_1}$ 由定理 3.1 给出，一步迭代就是先做梯度下降再做软阈值。

## 5. 一次迭代等价于二次模型的极小化

把邻近算子的自变量写成梯度步之后，迭代可以读成对 $f$ 线性化、对 $h$ 精确求解的二次模型；这个解释同时给出次梯度关系，是下一节收敛证明的出发点。

!!! abstract "命题 5.1（一次迭代等价于二次模型的极小化）"
    记 $\boldsymbol{g}_k=\nabla f(\boldsymbol{x}^k)$。定义 4.1 的迭代等价于

    $$\boldsymbol{x}^{k+1}=\arg\min_{\boldsymbol{u}}\left\{h(\boldsymbol{u})+f(\boldsymbol{x}^k)+\boldsymbol{g}_k^{\top}(\boldsymbol{u}-\boldsymbol{x}^k)+\frac{1}{2t_k}\|\boldsymbol{u}-\boldsymbol{x}^k\|_2^2\right\},$$

    并且存在 $\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$ 使 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-t_k\boldsymbol{g}_k-t_k\boldsymbol{s}_k$。

??? note "推导"
    **目标**：把定义 4.1 的迭代改写为对 $f$ 线性化、对 $h$ 隐式求解的二次模型极小化，并读出次梯度关系。

    **已知**：定义 1.1（邻近算子）、定理 2.1(2)（变分刻画）、定义 4.1 的迭代 $\boldsymbol{x}^{k+1}=\mathrm{prox}_{t_kh}(\boldsymbol{x}^k-t_k\boldsymbol{g}_k)$。

    **第一步（记 $\hat{\boldsymbol{x}}^k=\boldsymbol{x}^k-t_k\boldsymbol{g}_k$）**：由 $\boldsymbol{u}-\hat{\boldsymbol{x}}^k=(\boldsymbol{u}-\boldsymbol{x}^k)+t_k\boldsymbol{g}_k$ 展开平方得

    $$\|\boldsymbol{u}-\hat{\boldsymbol{x}}^k\|_2^2=\|\boldsymbol{u}-\boldsymbol{x}^k\|_2^2+2t_k\boldsymbol{g}_k^{\top}(\boldsymbol{u}-\boldsymbol{x}^k)+t_k^2\|\boldsymbol{g}_k\|_2^2.$$

    **第二步（除以 $2t_k$ 并丢掉与 $\boldsymbol{u}$ 无关的项）**：常数项 $t_k^2\|\boldsymbol{g}_k\|_2^2/(2t_k)$ 不含 $\boldsymbol{u}$，删去不改变极小点，得到二次模型表示。

    **第三步（由定理 2.1(2) 读出次梯度关系）**：把 $\hat{\boldsymbol{x}}^k$ 与 $\boldsymbol{x}^{k+1}$ 分别代入定理 2.1(2) 的 $\boldsymbol{x}$ 与 $\boldsymbol{u}$，得 $\hat{\boldsymbol{x}}^k-\boldsymbol{x}^{k+1}\in t_k\partial h(\boldsymbol{x}^{k+1})$；代入 $\hat{\boldsymbol{x}}^k$ 并整理得存在 $\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$ 使 $\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-t_k\boldsymbol{g}_k-t_k\boldsymbol{s}_k$。

    **结论**：迭代等于对 $f$ 线性化、对 $h$ 精确求解，光滑部分取前向梯度步、非光滑部分取后向邻近算子步，也称前向–后向分裂。$\square$

因此迭代可以看作先对 $f$ 做一步梯度法、再对 $h$ 做一次精确极小化；$t_k$ 越小，二次项曲率 $1/t_k$ 越大，梯度步也越短。

## 6. 固定步长下的 $\mathcal{O}(1/k)$ 收敛率

按 $L$-光滑与 $h$ 的凸性，可以证明每步的函数值下降量由本步位移 $\boldsymbol{x}^k-\boldsymbol{x}^{k+1}$ 控制；望远镜求和后得到 $\mathcal{O}(1/k)$，比次梯度法高一阶。

!!! abstract "定理 6.1（固定步长近似点梯度法的 $\mathcal{O}(1/k)$ 收敛率）"
    设 $f:\mathbb{R}^n\to\mathbb{R}$ 凸且 $L$-光滑，$h$ 为恰当闭凸函数，$\psi$ 的最小值 $\psi^*$ 在 $\boldsymbol{x}^*$ 处取到，步长取定 $t_k\equiv t\le1/L$。则由定义 4.1 生成的序列满足

    $$\psi(\boldsymbol{x}^k)-\psi^*\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2kt},\qquad k\ge1.$$

??? note "证明"
    **要证**：$t\le1/L$ 时 $\psi(\boldsymbol{x}^k)-\psi^*\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2kt)$ 对一切 $k\ge1$ 成立。

    **已知**：$f$ 凸且 $L$-光滑，$h$ 恰当闭凸，$t\le1/L$，$\psi^*=\psi(\boldsymbol{x}^*)$；二次上界（[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 引理 2.1）与 $f$ 的凸性；命题 5.1 给出 $\boldsymbol{G}_k:=(\boldsymbol{x}^k-\boldsymbol{x}^{k+1})/t=\nabla f(\boldsymbol{x}^k)+\boldsymbol{s}_k$，其中 $\boldsymbol{s}_k\in\partial h(\boldsymbol{x}^{k+1})$。

    **第一步（三条不等式相加）**：$h$ 的凸性给出 $h(\boldsymbol{x}^{k+1})\le h(\boldsymbol{u})+\langle\boldsymbol{s}_k,\boldsymbol{x}^{k+1}-\boldsymbol{u}\rangle$；$f$ 的 $L$-光滑给出 $f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)+\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\rangle+\frac L2\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\|_2^2$；$f$ 的凸性给出 $f(\boldsymbol{x}^k)\le f(\boldsymbol{u})+\langle\nabla f(\boldsymbol{x}^k),\boldsymbol{x}^k-\boldsymbol{u}\rangle$。
    三式相加，$\nabla f(\boldsymbol{x}^k)$ 的系数和为 $-\big(\boldsymbol{x}^{k+1}-\boldsymbol{u}\big)+\big(\boldsymbol{x}^{k+1}-\boldsymbol{x}^k\big)+\big(\boldsymbol{x}^k-\boldsymbol{u}\big)=\boldsymbol{0}$，于是

    $$\psi(\boldsymbol{x}^{k+1})\le\psi(\boldsymbol{u})+\langle\boldsymbol{G}_k,\boldsymbol{x}^k-\boldsymbol{u}\rangle-t\left(1-\frac{Lt}{2}\right)\|\boldsymbol{G}_k\|_2^2.$$

    **第二步（取 $\boldsymbol{u}=\boldsymbol{x}^k$）**：此时内积为零，且 $t\le1/L$ 蕴含 $1-\frac{Lt}{2}\ge\frac12>0$，故 $\psi(\boldsymbol{x}^{k+1})\le\psi(\boldsymbol{x}^k)-\frac t2\|\boldsymbol{G}_k\|_2^2\le\psi(\boldsymbol{x}^k)$。

    **第三步（取 $\boldsymbol{u}=\boldsymbol{x}^*$）**：由 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=\boldsymbol{x}^k-\boldsymbol{x}^*-t\boldsymbol{G}_k$ 展开得

    $$\langle\boldsymbol{G}_k,\boldsymbol{x}^k-\boldsymbol{x}^*\rangle=\frac{1}{2t}\big(\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\big)+\frac t2\|\boldsymbol{G}_k\|_2^2,$$

    代回第一步并合并 $\|\boldsymbol{G}_k\|_2^2$ 的系数，得

    $$\psi(\boldsymbol{x}^{k+1})-\psi^*\le\frac{1}{2t}\big(\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-\|\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\big)-\frac t2(1-Lt)\|\boldsymbol{G}_k\|_2^2.$$

    **第四步（对 $k$ 求和）**：丢掉非正末项并对 $k=0,\dots,N-1$ 求和，中间项相消得 $\sum_{k=1}^{N}\big(\psi(\boldsymbol{x}^k)-\psi^*\big)\le\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2t)$；由第二步 $\psi(\boldsymbol{x}^N)\le\psi(\boldsymbol{x}^k)$ 对 $k\le N$ 成立，故

    $$\psi(\boldsymbol{x}^N)-\psi^*\le\frac1N\sum_{k=1}^{N}\big(\psi(\boldsymbol{x}^k)-\psi^*\big)\le\frac{\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{2Nt}.$$

    把 $N$ 换成任意正整数 $k$ 即得所证。

    **结论**：函数值差以 $\mathcal{O}(1/k)$ 消失。$\square$

对比次梯度法的 $\mathcal{O}(1/\sqrt{k})$（[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定理 3.1），$\mathcal{O}(1/k)$ 高一阶，这是引入邻近算子换来的回报。
步长 $t\le1/L$ 只需 $f$ 的光滑常数；本页只分析固定步长。

## 例题

!!! example "例 1（软阈值、稀疏性与 LASSO 的一步解）"
    取 $\boldsymbol{A}=\boldsymbol{I}$、$\boldsymbol{b}=(3,-1)^{\top}$，用近似点梯度法求解 $\min_{\boldsymbol{x}}\mu\|\boldsymbol{x}\|_1+\frac12\|\boldsymbol{x}-\boldsymbol{b}\|_2^2$，初值 $\boldsymbol{x}^0=\boldsymbol{0}$、步长 $t=1$。分别对 $\mu=0.5$ 与 $\mu=1.5$ 求 $\boldsymbol{x}^1$，并验证最优性。

??? note "解答"
    此时 $f(\boldsymbol{x})=\frac12\|\boldsymbol{x}-\boldsymbol{b}\|_2^2$、$L=1$，故 $t=1/L$ 合法，且 $\nabla f(\boldsymbol{0})=-\boldsymbol{b}$，第一步 $\boldsymbol{x}^1=\mathrm{prox}_{t\mu\|\cdot\|_1}((3,-1)^{\top})$。

    $\mu=0.5$ 时 $\boldsymbol{x}^1=(2.5,-0.5)^{\top}$，两个分量都未被置零；$\mu=1.5$ 时 $\boldsymbol{x}^1=(1.5,0)^{\top}$，第二分量因 $|-1|<1.5$ 被置零。由于 $\boldsymbol{A}=\boldsymbol{I}$ 时问题按坐标解耦，$\boldsymbol{x}^1$ 就是最优解。

    直接验证 $\mu=1.5$：$\nabla f(\boldsymbol{x}^1)=\boldsymbol{x}^1-\boldsymbol{b}=(-1.5,1)^{\top}$，$1.5\,\partial\|\boldsymbol{x}^1\|_1=\{1.5\}\times[-1.5,1.5]$，取第二分量的次梯度 $-1$ 便有 $(-1.5,1)+(1.5,-1)=\boldsymbol{0}$，即 $\boldsymbol{0}\in\partial\psi(\boldsymbol{x}^1)$。

!!! example "例 2（核范数的邻近算子是奇异值软阈值）"
    记 **核范数**（nuclear norm）$\|\boldsymbol{X}\|_*=\sum_i\sigma_i(\boldsymbol{X})$，其中 $\sigma_i$ 为奇异值。说明 $\mathrm{prox}_{t\|\cdot\|_*}$ 对奇异值做软阈值，并对 $\boldsymbol{X}=\operatorname{diag}(5,1)$、$t=2$ 算出结果。

??? note "解答"
    由奇异值分解 $\boldsymbol{X}=\boldsymbol{U}\operatorname{diag}(\boldsymbol{\sigma})\boldsymbol{V}^{\top}$，核范数只依赖奇异值，而 Frobenius 范数 $\|\cdot\|_F$ 在正交变换下不变，故 $\mathrm{prox}_{t\|\cdot\|_*}(\boldsymbol{X})=\boldsymbol{U}\operatorname{diag}\big(\mathrm{prox}_{t\|\cdot\|_1}(\boldsymbol{\sigma})\big)\boldsymbol{V}^{\top}$，即对奇异值逐个做软阈值（定理 3.1）。

    对角情形按对角线元解耦：$\max\{5-2,0\}=3$、$\max\{1-2,0\}=0$，故 $\mathrm{prox}_{2\|\cdot\|_*}(\boldsymbol{X})=\operatorname{diag}(3,0)$，秩从 $2$ 降到 $1$。

## 习题

1. 设 $C$ 为非空闭凸集，$I_C$ 为其指示函数。证明 $\mathrm{prox}_{tI_C}(\boldsymbol{x})=\operatorname{Proj}_C(\boldsymbol{x})$，并说明投影梯度法是近似点梯度法的特例。
2. 设 $h$ 为恰当闭凸函数，$t>0$，$\boldsymbol{u}_i=\mathrm{prox}_{th}(\boldsymbol{x}_i)$（$i=1,2$）。用定理 2.1(2) 证明邻近算子是非扩张的：$\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2\le\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2$。

??? note "习题答案"
    **1.** $\mathrm{prox}_{tI_C}$ 的极小化目标是 $I_C(\boldsymbol{u})+\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$，它在 $C$ 外取 $+\infty$，在 $C$ 上等于 $\frac{1}{2t}\|\boldsymbol{u}-\boldsymbol{x}\|_2^2$，故最小点恰为 $\arg\min_{\boldsymbol{z}\in C}\|\boldsymbol{x}-\boldsymbol{z}\|_2=\operatorname{Proj}_C(\boldsymbol{x})$。在定义 4.1 中取 $h=I_C$，迭代即 $\boldsymbol{x}^{k+1}=\operatorname{Proj}_C(\boldsymbol{x}^k-t_k\nabla f(\boldsymbol{x}^k))$。

    **2.** 由定理 2.1(2)，$\boldsymbol{x}_i-\boldsymbol{u}_i\in t\,\partial h(\boldsymbol{u}_i)$，即 $\boldsymbol{s}_i=(\boldsymbol{x}_i-\boldsymbol{u}_i)/t\in\partial h(\boldsymbol{u}_i)$。次梯度定义给出 $h(\boldsymbol{u}_2)\ge h(\boldsymbol{u}_1)+\langle\boldsymbol{s}_1,\boldsymbol{u}_2-\boldsymbol{u}_1\rangle$ 与 $h(\boldsymbol{u}_1)\ge h(\boldsymbol{u}_2)+\langle\boldsymbol{s}_2,\boldsymbol{u}_1-\boldsymbol{u}_2\rangle$；两式相加得 $\langle\boldsymbol{s}_1-\boldsymbol{s}_2,\boldsymbol{u}_1-\boldsymbol{u}_2\rangle\ge0$，代入 $\boldsymbol{s}_i$ 并乘 $t>0$：

    $$\langle(\boldsymbol{x}_1-\boldsymbol{u}_1)-(\boldsymbol{x}_2-\boldsymbol{u}_2),\boldsymbol{u}_1-\boldsymbol{u}_2\rangle\ge0.$$

    展开得 $\langle\boldsymbol{x}_1-\boldsymbol{x}_2,\boldsymbol{u}_1-\boldsymbol{u}_2\rangle\ge\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2^2$，由 Cauchy–Schwarz 不等式得 $\|\boldsymbol{x}_1-\boldsymbol{x}_2\|_2\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2\ge\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2^2$，约去 $\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2>0$ 即得；若 $\|\boldsymbol{u}_1-\boldsymbol{u}_2\|_2=0$，结论由范数非负成立。

## 相关页面

- 概览与同组：[梯度类方法与加速](gradient-accelerated.md)、[重球法与 Nesterov 加速](gradient-accelerated-momentum.md)
- 前置：[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)、[梯度下降法](gradient-descent.md)、[凸函数](convex-functions.md)、[凸集](convex-sets.md)、[凸函数的定义与一二阶判据](convex-functions-basics.md)
- 应用、相关与索引：[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)、[对偶算法](dual-algorithms.md)、[交替方向乘子法](admm.md)、[最优化](index.md)
