# SVRG：检查点与全梯度控制变量

**随机方差缩减梯度法**（stochastic variance reduced gradient，SVRG）每个**轮次**（epoch）只算一次全梯度，用它作**控制变量**（control variate）的参照量，从而不必保存整张梯度表。

本页先给出检查点与 epoch 的迭代格式和每轮代价，再证明更新方向无偏、**二阶矩**（second moment）随到最优点的距离衰减，最后推出检查点序列的线性收敛率与计算量对照。

!!! tip "前置与后续"
    前置：控制变量的偏差–方差权衡与 SAG、SAGA 的梯度表见[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)；单样本梯度的无偏性见[随机梯度与采样](sgd-sampling.md) 的命题 2.1。
    后续：非凸情形见[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)；把降方差方向接到对偶与邻近框架见[对偶算法](dual-algorithms.md)。

## 1. 问题与动机

SAG 与 SAGA 要在内存里存每个样本的梯度向量，数据量大时内存开销很高；SVRG 要回答的是能否只存检查点处的全梯度，仍把方向写成“随机量减参照量”的形状。先固定问题与假设。

!!! abstract "定义 1.1（有限和问题与抽样）"
    设 $f_i:\mathbb{R}^d\to\mathbb{R}$，$i=1,\dots,N$，$f=\frac1N\sum_{i=1}^{N}f_i$。记 $x^*$ 为 $f$ 的最小值点、$f^*=f(x^*)$；$s_k$ 在 $\{1,\dots,N\}$ 上均匀抽取且与此前所有随机量独立。

!!! abstract "假设 1.2（正则性）"
    每个 $f_i$ 可微，梯度 $L$-利普希茨连续，即对一切 $x,y$ 有 $\|\nabla f_i(x)-\nabla f_i(y)\|\le L\|x-y\|$；$f$ 为 $\mu$-强凸，$\mu>0$；记**条件数**（condition number）$\kappa=L/\mu$。

SVRG 沿用控制变量的写法：设 $y$ 是一个**检查点**（checkpoint），取 $Y=\nabla f_{s_k}(y)-\nabla f(y)$，则 $\mathbb{E}Y=\mathbf{0}$，对任意 $x$，方向 $\nabla f_{s_k}(x)-Y$ 仍以 $\nabla f(x)$ 为均值，但**方差**（variance）却因 $y$ 靠近 $x$ 而变小。与 SAG、SAGA 的区别在于参照量的均值由一个检查点的全梯度精确算出，而不是从历史梯度里估出来。

与 SAG、SAGA 每步只改一行表不同，SVRG 的参照量在每个 epoch 开头整体重算一次，所以检查点会周期性重置。

## 2. 检查点与迭代格式

一个 epoch 只在开头算一次全梯度，随后用它在若干步内修正随机梯度；下面的定义把检查点、内循环、下一个检查点与每轮代价一次写全。

!!! abstract "定义 2.1（检查点、epoch 与 SVRG 更新）"
    给定初值 $\tilde x_0\in\mathbb{R}^d$ 与步长 $\alpha>0$。第 $j$ 个 epoch（$j\ge1$）令 $y=\tilde x_{j-1}$、$x_0=\tilde x_{j-1}$，计算全梯度 $\nabla f(y)$；对 $k=0,\dots,m-1$ 独立均匀抽取 $s_k$，执行

    $$v_k=\nabla f_{s_k}(x_k)-\big(\nabla f_{s_k}(y)-\nabla f(y)\big),\qquad x_{k+1}=x_k-\alpha v_k,$$

    并令下一个检查点为内层迭代的均值

    $$\tilde x_j=\frac1m\sum_{k=0}^{m-1}x_k.$$

    其中 $m\ge1$ 是内层步数；含 $m$ 步内循环的一轮称为一个 **epoch**。每个 epoch 需算 $N$ 个分量梯度（全梯度 $\nabla f(y)$ 的 $N$ 项）与 $2m$ 个分量梯度（每个内层步两个），共 $2m+N$ 个。

!!! note "注（检查点的取法）"
    下一个检查点取内循环的均值 $\tilde x_j=\frac1m\sum_{k=0}^{m-1}x_k$，而不是最后一步 $x_m$；两种取法对应不同的算法，本页采用均值。

内层每个点要算 $\nabla f_{s_k}(x_k)$ 与 $\nabla f_{s_k}(y)$ 两个分量梯度，所以总代价为 $2m+N$；$m$ 越大，全梯度的 $N$ 项摊得越薄，但每个 epoch 的随机步数线性增加。内存只需 $y$、$\nabla f(y)$ 和当前点，即 $O(d)$ 个浮点数，与 $N$ 无关。

注意 $\nabla f(y)$ 每个 epoch 只算一次，而 $\nabla f_{s_k}(y)$ 随 $s_k$ 每步重算；若缓存全部 $\nabla f_i(y)$，内存又会回到 $O(Nd)$，这就失去了 SVRG 的意义。

## 3. 方向的无偏性

每个内层步只抽取一个样本，方向仍是随机的；先确认这个随机方向没有系统偏差，才能在下一节只处理它的波动。

!!! abstract "命题 3.1（SVRG 方向的无偏性）"
    设 $s_k$ 在 $\{1,\dots,N\}$ 上均匀抽取且与 $y,s_0,\dots,s_{k-1}$ 独立。在定义 2.1 的记号下，对 $k=0,\dots,m-1$ 有

    $$\mathbb{E}[v_k\mid y,s_0,\dots,s_{k-1}]=\nabla f(x_k).$$

??? note "证明"
    **要证**：给定 $y$ 与前 $k$ 次抽样后，$v_k$ 对 $s_k$ 的条件期望等于 $\nabla f(x_k)$。

    **已知**：定义 2.1 的 $v_k=\nabla f_{s_k}(x_k)-\big(\nabla f_{s_k}(y)-\nabla f(y)\big)$；$s_k$ 均匀且与 $y,s_0,\dots,s_{k-1}$ 独立；由[随机梯度与采样](sgd-sampling.md) 的命题 2.1，$\mathbb{E}[\nabla f_{s_k}(x_k)\mid x_k]=\nabla f(x_k)$。

    **第一步（确认条件期望里只有 $s_k$ 随机）**：给定 $y,s_0,\dots,s_{k-1}$ 后，$x_k$ 由更新式完全决定，故可当常数；$\nabla f(y)$ 也只依赖 $y$。

    **第二步（两项分别取条件期望）**：第一项得 $\nabla f(x_k)$；第二项中 $y$ 固定，$s_k$ 均匀给出 $\mathbb{E}[\nabla f_{s_k}(y)]=\frac1N\sum_{i=1}^{N}\nabla f_i(y)=\nabla f(y)$，故 $\mathbb{E}[\nabla f_{s_k}(y)-\nabla f(y)]=\mathbf{0}$。

    **结论**：条件期望为 $\nabla f(x_k)-\mathbf{0}=\nabla f(x_k)$，$v_k$ 是 $\nabla f(x_k)$ 的无偏估计。$\square$

两项用同一个样本 $s_k$ 是控制变量起作用的另一个关键条件：若两项用相互独立的样本，$v_k$ 仍无偏，但方差不会随 $y$ 接近 $x_k$ 而消失。

无偏性本身不缩方差：$v_k$ 每步仍要算同一个样本在两个点的梯度，单步的波动还在。它换来的是下一节的界——那个界把 $\mathbb{E}\|v_k\|^2$ 与当前点、检查点到最优点的距离联系起来，使固定步长也能有线性收敛。

## 4. 二阶矩与方差界

要把无偏性变成速率，需要控制 $v_k$ 的波动；下面的界把波动归到两个到最优点的距离上。

!!! abstract "命题 4.1（SVRG 方向的二阶矩界）"
    在定义 1.1 与假设 1.2 下，记 $y=\tilde x_{j-1}$、$\Delta_k=\|x_k-x^*\|$，则

    $$\mathbb{E}\|v_k\|^2\le2L^2\,\mathbb{E}[\Delta_k^2]+2L^2\,\mathbb{E}\|y-x^*\|^2.$$

    又因 $\mathbb{E}[v_k]=\nabla f(x_k)$，方差 $\mathbb{E}\|v_k-\nabla f(x_k)\|^2$ 也不超过同一右端。

??? note "推导"
    **目标**：证明 $\mathbb{E}\|v_k\|^2\le2L^2\mathbb{E}[\Delta_k^2]+2L^2\mathbb{E}\|y-x^*\|^2$。

    **已知**：$v_k=\nabla f_{s_k}(x_k)-\big(\nabla f_{s_k}(y)-\nabla f(y)\big)$，$y=\tilde x_{j-1}$，$\nabla f(x^*)=\mathbf{0}$；每个 $f_i$ 的梯度 $L$-利普希茨连续；$s_k$ 均匀且与历史独立。

    **第一步（插入 $\nabla f_{s_k}(x^*)$ 并拆成两项）**：这一步让每一项都成为同一样本在两点处的梯度差。在 $v_k$ 中加、减 $\nabla f_{s_k}(x^*)$ 并重新分组：

    $$v_k=\underbrace{\nabla f_{s_k}(x_k)-\nabla f_{s_k}(x^*)}_{a}-\underbrace{\big(\nabla f_{s_k}(y)-\nabla f(y)-\nabla f_{s_k}(x^*)\big)}_{b},$$

    再用 $\|a-b\|^2\le2\|a\|^2+2\|b\|^2$ 得

    $$\mathbb{E}\|v_k\|^2\le2\,\mathbb{E}\|\nabla f_{s_k}(x_k)-\nabla f_{s_k}(x^*)\|^2+2\,\mathbb{E}\|\nabla f_{s_k}(y)-\nabla f(y)-\nabla f_{s_k}(x^*)\|^2.$$

    **第二步（估第一项）**：对每个 $s_k$ 用利普希茨条件，得 $\|\nabla f_{s_k}(x_k)-\nabla f_{s_k}(x^*)\|\le L\|x_k-x^*\|=L\Delta_k$，故第一项不超过 $2L^2\mathbb{E}[\Delta_k^2]$。

    **第三步（估第二项）**：记 $\xi=\nabla f_{s_k}(y)-\nabla f_{s_k}(x^*)$，则 $\mathbb{E}[\xi\mid y]=\nabla f(y)$，故第二项中的随机向量是 $\xi-\mathbb{E}[\xi\mid y]$；用 $\mathbb{E}\|\xi-\mathbb{E}[\xi\mid y]\|^2\le\mathbb{E}\|\xi\|^2$ 去掉中心化，再用利普希茨条件得 $\|\xi\|\le L\|y-x^*\|$，于是该项不超过 $2L^2\mathbb{E}\|y-x^*\|^2$。

    **结论**：$\mathbb{E}\|v_k\|^2\le2L^2\mathbb{E}[\Delta_k^2]+2L^2\mathbb{E}\|y-x^*\|^2$；第一项随当前点靠近 $x^*$ 变小，第二项随检查点 $y$ 更新变小。$\square$

两项缺一不可：$x_k$ 项随内循环收敛而变小，$y$ 项只在换检查点时重置；固定 $y$ 不变时第二项不会消失，这正是检查点必须周期性更新的原因。下一节再用强凸性把距离换成函数值缺口。

## 5. 检查点序列的线性收敛

二阶矩界把方差压到与距离平方同阶；再用强凸性把距离换成函数值缺口，就能得到每个 epoch 的几何收缩。

!!! abstract "定理 5.1（SVRG 的线性收敛）"
    设定义 1.1 与假设 1.2 成立，且每个 $f_i$ 凸。取步长 $0<\alpha\le\frac1{2L}$，并取 $m$ 充分大使得

    $$\rho=\frac1{\mu\alpha(1-2L\alpha)m}+\frac{2L\alpha}{1-2L\alpha}<1,$$

    则对检查点序列 $\{\tilde x_j\}$ 有

    $$\mathbb{E}[f(\tilde x_j)]-f^*\le\rho\,\big(\mathbb{E}[f(\tilde x_{j-1})]-f^*\big),\qquad j\ge1.$$

??? note "证明"
    **要证**：在定理条件下，$\mathbb{E}[f(\tilde x_j)]-f^*\le\rho\big(\mathbb{E}[f(\tilde x_{j-1})]-f^*\big)$。

    **已知**：定义 2.1 的迭代与 $\tilde x_j=\frac1m\sum_{k=0}^{m-1}x_k$；命题 3.1 的无偏性；假设 1.2 中每个 $f_i$ 可微、$L$-光滑，定理条件给出每个 $f_i$ 凸；$f$ 为 $\mu$-强凸；对凸且 $L$-光滑的 $f_i$ 有 $\|\nabla f_i(x)-\nabla f_i(x^*)\|^2\le2L\big[f_i(x)-f_i(x^*)-\langle\nabla f_i(x^*),x-x^*\rangle\big]$。

    后一条是凸 $L$-光滑函数的标准二次界：令 $\phi_i(x)=f_i(x)-f_i(x^*)-\langle\nabla f_i(x^*),x-x^*\rangle$，则 $\phi_i$ 凸、$L$-光滑且在 $x^*$ 取最小值。
    对 $\phi_i$ 用二次上界 $\phi_i(z)\le\phi_i(x)+\langle\nabla\phi_i(x),z-x\rangle+\frac L2\|z-x\|^2$，取 $z=x-\frac1L\nabla\phi_i(x)$，得 $\frac1{2L}\|\nabla\phi_i(x)\|^2\le\phi_i(x)-\phi_i(x^*)$，整理即得已知中的不等式。

    **第一步（写出一阶递推）**：令 $y=\tilde x_{j-1}$、$\Delta_k=\|x_k-x^*\|$。由 $x_{k+1}=x_k-\alpha v_k$ 与命题 3.1，

    $$\mathbb{E}[\Delta_{k+1}^2]=\mathbb{E}[\Delta_k^2]-2\alpha\mathbb{E}\langle\nabla f(x_k),x_k-x^*\rangle+\alpha^2\mathbb{E}\|v_k\|^2\le\mathbb{E}[\Delta_k^2]-2\alpha\mathbb{E}[f(x_k)-f^*]+\alpha^2\mathbb{E}\|v_k\|^2,$$

    这里用了凸性的一阶条件 $\langle\nabla f(x_k),x_k-x^*\rangle\ge f(x_k)-f^*$。

    **第二步（用凸性改进二阶矩界）**：把已知中的 $f_i$ 不等式对 $i$ 平均，并用 $\nabla f(x^*)=\mathbf{0}$，得

    $$\frac1N\sum_{i=1}^{N}\|\nabla f_i(x)-\nabla f_i(x^*)\|^2\le2L[f(x)-f^*],\qquad\forall x.$$

    照命题 4.1 证明中“插入 $\nabla f_{s_k}(x^*)$ 再拆两项”的步骤，但把利普希茨界换成这个不等式，得

    $$\mathbb{E}\|v_k\|^2\le4L\big(\mathbb{E}[f(x_k)-f^*]+\mathbb{E}[f(y)-f^*]\big).\tag{1}$$

    **第三步（合并并求和）**：把 (1) 代入第一步得

    $$\mathbb{E}[\Delta_{k+1}^2]\le\mathbb{E}[\Delta_k^2]-2\alpha(1-2L\alpha)\mathbb{E}[f(x_k)-f^*]+4L\alpha^2\mathbb{E}[f(y)-f^*].$$

    对 $k=0,\dots,m-1$ 求和，并利用 $\mathbb{E}[\Delta_m^2]\ge0$ 与强凸性 $\|y-x^*\|^2\le\frac2\mu(f(y)-f^*)$：

    $$2\alpha(1-2L\alpha)\sum_{k=0}^{m-1}\mathbb{E}[f(x_k)-f^*]\le\Big(\frac2\mu+4L\alpha^2m\Big)\mathbb{E}[f(y)-f^*].$$

    **第四步（取平均得到 $\rho$）**：由 $f$ 的凸性与 $\tilde x_j=\frac1m\sum_{k=0}^{m-1}x_k$，

    $$\mathbb{E}[f(\tilde x_j)]-f^*\le\frac1m\sum_{k=0}^{m-1}\mathbb{E}[f(x_k)-f^*]\le\Big[\frac1{\mu\alpha(1-2L\alpha)m}+\frac{2L\alpha}{1-2L\alpha}\Big]\mathbb{E}[f(y)-f^*].$$

    右端方括号正是 $\rho$；代入 $y=\tilde x_{j-1}$ 即得所要的不等式。

    **结论**：$\mathbb{E}[f(\tilde x_j)]-f^*\le\rho\big(\mathbb{E}[f(\tilde x_{j-1})]-f^*\big)$，每个 epoch 的函数值缺口按 $\rho<1$ 几何衰减。$\square$

由 $\rho<1$ 可推出 $1-2L\alpha>0$，且第二项 $<1$ 要求 $\alpha<\frac1{4L}$；第一项随 $m$ 增大而减小，但每个 epoch 的步数也线性增加，所以 $m$ 不是越大越好。这个界给出的是检查点函数值的线性收敛率。

!!! note "注（为什么取均值作检查点）"
    证明最后一步用 $f$ 的凸性把 $f(\tilde x_j)$ 压到内循环函数值的平均以下；若下一步从最后一步 $x_m$ 出发，这个平均关系不再成立，需要另一种分析。定义 2.1 取均值正是为了让这一步成立。

## 6. 计算量对照

取 $\alpha$ 为足够小的 $1/L$ 常数倍、$m$ 为足够大的 $\kappa$ 常数倍，则 $\rho<1/2$，每个 epoch 把函数值缺口缩小固定因子。每个 epoch 的计算量是 $N+2m$ 个分量梯度，故把精度做到 $f(\tilde x_j)-f^*\le\epsilon$ 的总代价为 $\mathcal{O}((N+\kappa)\log(1/\epsilon))$。

| 方法 | 达到 $f(x)-f^*\le\epsilon$ 的分量梯度数 | 额外内存 | 假设 |
| :--- | :--- | :--- | :--- |
| 全梯度法 | $\mathcal{O}(N\kappa\log(1/\epsilon))$ | $\mathcal{O}(d)$ | 强凸、$L$-光滑 |
| SVRG（$m\asymp\kappa$） | $\mathcal{O}((N+\kappa)\log(1/\epsilon))$ | $\mathcal{O}(d)$ | 强凸、$L$-光滑、$f_i$ 凸 |
| SAG、SAGA | $\mathcal{O}((N+\kappa)\log(1/\epsilon))$ | $\mathcal{O}(Nd)$ | 强凸、$L$-光滑 |
| SGD（递减步长） | $\mathcal{O}(1/\epsilon)$ | $\mathcal{O}(d)$ | 强凸、$L$-光滑 |

表中所有行都以 $f$ 强凸、$L$-光滑为底；SVRG 一行额外要求每个 $f_i$ 凸，定理 5.1 的证明在估计 $\|v_k\|^2$ 时用到这一条。

当 $N\gg\kappa$ 时，SVRG 相对全梯度法省下因子 $\kappa$；相比 SGD，它把对精度的依赖从 $1/\epsilon$ 降到 $\log(1/\epsilon)$，但要额外承担 $(N+\kappa)$ 的系数，所以在 $N$ 大而精度要求不高时 SGD 仍可能更省。

两个优势要分开记：省内存靠“参照量只存一个检查点”，省计算靠“每个 epoch 只算一次全梯度”。SVRG 每个内层步仍要算两个分量梯度；它相对全梯度法省下的是条件数因子，不是把单步代价降到 1。

## 例题

!!! example "例 1（二次函数上二阶矩为零）"
    设 $f_i(x)=\frac12(x-a_i)^2$，$a=(0,2,4)$，$N=3$。取检查点 $\tilde x=2$、当前点 $x_k=2.1$，求 SVRG 的方向 $v_k$ 与它的方差，并与 SGD 比较。

??? note "解答"
    此时 $f(x)=\frac16\sum_i(x-a_i)^2$，$\nabla f(x)=x-2$，故 $x^*=2$、$\nabla f(2.1)=0.1$。对任意样本 $s$，

    $$v_k=\nabla f_s(2.1)-\big(\nabla f_s(2)-\nabla f(2)\big)=(2.1-a_s)-(2-a_s)+0=0.1,$$

    它与 $s$ 无关，方差为零，且等于 $\nabla f(2.1)$。命题 4.1 的右端在此为 $2\Delta_k^2=0.02$，而 $\mathbb{E}\|v_k\|^2=0.01$：二阶矩上界不紧，但方差被完全抵消。SGD 的方向 $\nabla f_s(2.1)$ 在 $2.1,0.1,-1.9$ 之间跳动，均值为 $0.1$、方差为 $\frac{2^2+0^2+(-2)^2}{3}=\frac83$。$\square$

!!! example "例 2（一个 epoch 的代价）"
    设 $N=10^4$、$m=100$。求一个 epoch 需要计算多少个分量梯度，并与“每步都算全梯度”的做法比较：达到同样的 $100$ 步要多少个分量梯度？

??? note "解答"
    按定义 2.1，每个 epoch 共需 $2m+N=200+10^4=10200$ 个分量梯度。若每步都算全梯度，$100$ 步要 $mN=10^6$ 个，约是前者的 $98$ 倍。这个比值随 $m$ 增大而增加，但 $m$ 太大时每个 epoch 的步数也增加；定理 5.1 的 $\rho$ 中只有第一项随 $m$ 减小，$m$ 通常取与 $\kappa$ 同阶。$\square$

## 习题

1. 设 $f_i(x)=\frac12(x-a_i)^2$，$N=4$，$a=(-1,0,2,3)$。取 $\tilde x=x^*$ 与任意 $x_k$，写出 SVRG 的方向 $v_k$，并证明它与样本无关。
2. 取 $N=10^6$、$\kappa=L/\mu=10^4$、$\epsilon=10^{-6}$（函数值精度），估算全梯度法与 SVRG 的分量梯度计算量，并说明 SVRG 的节省来自哪一项。

??? note "习题答案"
    **1.** $\nabla f(x)=\frac14\sum_i(x-a_i)=x-1$，故 $x^*=1$；此时 $\nabla f(\tilde x)=0$，$v_k=(x_k-a_s)-(1-a_s)+0=x_k-1$，与 $s$ 无关，方差为零。

    **2.** $\ln(1/\epsilon)\approx13.8$：全梯度法约 $N\kappa\ln\frac1\epsilon\approx1.4\times10^{11}$ 个分量梯度，SVRG 约 $(N+\kappa)\ln\frac1\epsilon\approx1.4\times10^{7}$，相差四个数量级；节省来自把条件数 $\kappa$ 从全梯度法的迭代次数里移到每个 epoch 的内层步数，而每个 epoch 只付一次 $N$ 项全梯度。

## 相关页面

- 概览：[方差缩减与前沿](variance-reduction.md)
- 同组：[方差缩减：控制变量与 SAG/SAGA](variance-reduction-sag-saga.md)、[非凸降方差与自适应优化器](variance-reduction-nonconvex-adaptive.md)
- 先修：[随机优化算法](sgd.md)、[随机梯度的收敛性](sgd-convergence.md)、[随机梯度与采样](sgd-sampling.md)
- 后续：[对偶算法](dual-algorithms.md)、[梯度类方法与加速](gradient-accelerated.md)
- 记号与栏目：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[概率论基础](../probability/foundations.md)、[鞅过程](../probability/martingale.md)、[最优化](index.md)
