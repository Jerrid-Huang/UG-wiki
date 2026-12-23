# 对偶理论

约束优化问题往往无法直接求解，但把约束「乘上乘子」并入目标后，只要对每个取定的乘子求一个无约束极小，就得到原问题最优值的一个下界；再把这族下界中的最大者取出来，便得到对偶问题。

本页是「对偶理论」主题的入口：三张子页依次回答「对偶函数与弱对偶从哪里来」「强对偶在什么条件下成立」「强对偶成立后乘子还能读出什么」，本页只保留问题设定、结论速查与阅读路线。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md) 中的分离超平面定理与[凸函数](convex-functions.md) 的一阶判别。后续：[最优性条件](optimality.md) 用对偶解释 KKT 条件；[对偶算法](dual-algorithms.md) 与[增广拉格朗日函数法](alm.md) 直接在对偶问题上迭代。

## 问题设定与记号

本组讨论一般约束优化问题（不假设凸性）：

$$\begin{aligned}
\min_{\boldsymbol{x}\in\mathbb{R}^n}\ & f(\boldsymbol{x})\\
\text{s.t.}\ & c_i(\boldsymbol{x})\le 0,\ i\in I;\qquad c_i(\boldsymbol{x})=0,\ i\in E,
\end{aligned}$$

其中 $I=\{1,\dots,m\}$、$E=\{1,\dots,p\}$，各 $c_i$ 是 $\mathbb{R}^n$ 上的实值函数；可行域记为 $X$，原问题最优值记为 $p^*$（允许取 $\pm\infty$）。

对固定的 $\lambda\in\mathbb{R}^m$（$\lambda_i\ge0$）与 $\nu\in\mathbb{R}^p$，定义 **Lagrange 函数**（Lagrangian）

$$L(\boldsymbol{x},\lambda,\nu)=f(\boldsymbol{x})+\sum_{i\in I}\lambda_i c_i(\boldsymbol{x})+\sum_{i\in E}\nu_i c_i(\boldsymbol{x})$$

及其 **Lagrange 对偶函数**（Lagrange dual function）

$$g(\lambda,\nu)=\inf_{\boldsymbol{x}\in\mathbb{R}^n}L(\boldsymbol{x},\lambda,\nu).$$

**对偶问题**（Lagrange dual problem）是 $\max_{\lambda\ge0,\ \nu\in\mathbb{R}^p}g(\lambda,\nu)$，其最优值记 $q^*$；称 $p^*-q^*\ge0$ 为 **对偶间隙**（duality gap），$p^*=q^*$ 为 **强对偶**（strong duality）。

| 记号 | 含义 |
| :--- | :--- |
| $\boldsymbol{x},x_i$ | 原始变量与它的分量 |
| $f,c_i$ | 目标函数与第 $i$ 个约束函数 |
| $I,E,m,p$ | 不等式约束指标集与等式约束指标集，$m=|I|$、$p=|E|$ |
| $X$ | 可行域，即满足全部约束的 $\boldsymbol{x}$ 的集合 |
| $p^*,q^*$ | 原问题与对偶问题的最优值，可取 $\pm\infty$ |
| $L(\boldsymbol{x},\lambda,\nu)$ | Lagrange 函数 |
| $\lambda,\nu$ | 不等式乘子（$\lambda\ge0$）与等式乘子（无符号限制） |
| $g(\lambda,\nu)$ | Lagrange 对偶函数，$g=\inf_{\boldsymbol{x}}L$ |
| $A,\boldsymbol{b}$ | 线性等式约束 $A\boldsymbol{x}=\boldsymbol{b}$ 的矩阵与右端（部分子页使用） |
| $(u,v),p^*(u,v)$ | 扰动约束右端后的参数与扰动问题最优值（子页三使用） |
| $\mu$ | 子页二分离超平面法向的第三个系数，证明中要排除 $\mu=0$ |

!!! note "注（三页共用的符号约定）"
    - 不等式约束统一写 $c_i(\boldsymbol{x})\le0$，等式约束统一写 $c_i(\boldsymbol{x})=0$ 或 $A\boldsymbol{x}=\boldsymbol{b}$。
    - 不等式乘子 $\lambda_i\ge0$，等式乘子 $\nu$ 无符号限制；Lagrange 函数取 $L=f+\sum_{i\in I}\lambda_i c_i+\sum_{i\in E}\nu_i c_i$。
    - 对偶问题一律写成极大化 $g$，对偶间隙写成 $p^*-q^*$。

三张子页的定理编号各自从 $1$ 起编，跨页引用一律带页名，写成「页面标题 的定理 $X.Y$」；本页按这一格式书写。

## 本页内容

| 页面 | 主要内容 |
| :--- | :--- |
| [Lagrange 函数与弱对偶](duality-basics.md) | Lagrange 函数与对偶函数、对偶函数的凹性、对偶问题与对偶间隙、弱对偶原理、扰动集上的支撑函数 |
| [Slater 条件与鞍点](duality-strong.md) | 约束品性与 Slater 条件、Slater 强对偶定理及其分离超平面证明、鞍点与强对偶的等价 |
| [互补松弛与敏感性](duality-sensitivity.md) | 互补松弛与严格互补松弛、扰动问题、敏感性不等式、影子价格与次梯度 |

三页是一条单线，不是三个可以跳读的话题：先用「把约束乘上乘子并入目标、再对 $\boldsymbol{x}$ 取下确界」立起 $g$，只靠 $\lambda\ge0$ 与可行性得到永远成立的下界；再问下界何时能顶到 $p^*$；最后在强对偶成立的前提下，把最优乘子读成互补松弛与敏感性。

- 子页一自足：从 Lagrange 函数与 $g$ 的定义出发，证明 $g$ 恒凹与 **弱对偶**（weak duality）无条件成立，并给出扰动集上的 **支撑函数**（support function）解释。
- 子页二在凸性之外要求 **约束品性**（constraint qualification）与 **Slater 条件**（Slater condition），用分离超平面定理证明强对偶，并把同一件事改写成无约束的 **鞍点**（saddle point）问题。
- 子页三以强对偶为前提，把鞍点刻画翻写成逐坐标的 **互补松弛**（complementary slackness）、**扰动问题**（perturbed problem）的 **敏感性**（sensitivity）不等式与 **影子价格**（shadow price）。

## 判定流程与结论速查

面对一个约束问题，按下列顺序问，每一步的产物都对应一张子页：

| 顺序 | 要回答的问题 | 产物与出处 |
| :--- | :--- | :--- |
| 1 | 固定 $(\lambda,\nu)$ 后，对 $\boldsymbol{x}$ 的极小好算吗？ | 写出 $L$ 与 $g=\inf_{\boldsymbol{x}}L$（子页一定义 1.1、定义 2.1） |
| 2 | 每个 $g(\lambda,\nu)$ 都是 $p^*$ 的下界吗？ | 弱对偶 $g\le p^*$、$q^*\le p^*$（子页一定理 3.1） |
| 3 | 下界何时能顶到 $p^*$？ | 凸性加 Slater 条件给出 $p^*=q^*$（子页二定理 3.1） |
| 4 | 取到时哪些约束紧、乘子等于多少？ | 互补松弛 $\lambda_i^*c_i(\boldsymbol{x}^*)=0$（子页三定理 2.1） |
| 5 | 约束右端扰动时最优值怎么变？ | 敏感性不等式与影子价格（子页三定理 3.1） |

把三页的核心结论按所需假设排成一张表：

| 结论 | 所需假设 | 内容 | 出处 |
| :--- | :--- | :--- | :--- |
| 对偶函数的凹性 | 无 | $g$ 恒凹，对偶问题总是凸优化问题 | 子页一定理 2.1 |
| 弱对偶 | $\lambda\ge0$ 与可行性 | $g(\lambda,\nu)\le p^*$，故 $q^*\le p^*$ | 子页一定理 3.1 |
| 支撑函数解释 | $\lambda\ge0$ | $g$ 是扰动集上的支撑函数高度，且不超过 $p^*$ | 子页一命题 5.1 |
| Slater 强对偶 | 凸问题满足 Slater 条件 | $p^*=q^*$；$q^*>-\infty$ 时对偶最优值可达 | 子页二定理 3.1 |
| 鞍点等价 | 同上；$\boldsymbol{x}^*\in X$、$\lambda^*\ge0$ | 鞍点 $\iff$ 两端同时最优且强对偶 | 子页二定理 5.1 |
| 互补松弛 | 强对偶 | $\lambda_i^*c_i(\boldsymbol{x}^*)=0$ 对一切 $i\in I$ | 子页三定理 2.1 |
| 敏感性 | 强对偶 | $p^*(u,v)\ge p^*-\lambda^{*\top}u-\nu^{*\top}v$ | 子页三定理 3.1 |
| 退化推论 | 弱对偶 | $p^*=-\infty\Rightarrow$ 对偶无可行解；$q^*=+\infty\Rightarrow$ 原问题不可行 | 子页一定理 3.1 后的推论 |
| 影子价格与次梯度（subgradient） | 强对偶且原问题凸 | $(-\lambda^*,-\nu^*)$ 是 $p^*(u,v)$ 在 $(0,0)$ 的次梯度 | 子页三第 4 节 |

!!! note "注（三个易错点）"
    - **凹性不需要凸性**：$g$ 恒凹，对偶问题总是凸优化问题；但凹性不保证 $p^*=q^*$。
    - **Slater 是充分条件**：它保证强对偶，但不是必要条件；没有 Slater 条件也可能有强对偶。
    - **互补松弛不是最优性的充分条件**：它由强对偶与两端最优推出，单独验证 $\lambda_i c_i=0$ 不能代替可行性、稳定性条件与 KKT。

## 术语速查

下表统一三张子页的译名，并标出每个术语第一次严格定义或集中使用的位置：

| 术语 | 英文 | 定义或使用位置 |
| :--- | :--- | :--- |
| **Lagrange 函数** | Lagrangian | 子页一定义 1.1 |
| **Lagrange 乘子** | Lagrange multiplier | 子页一定义 1.1 |
| **对偶函数** | Lagrange dual function | 子页一定义 2.1 |
| **对偶可行解** | dual feasible point | 子页一定义 2.1 |
| **对偶问题** | Lagrange dual problem | 子页一定义 3.1 |
| **对偶间隙** | duality gap | 子页一定义 3.1 |
| **强对偶** | strong duality | 子页一定义 3.1 |
| **弱对偶** | weak duality | 子页一定理 3.1 |
| **约束品性** | constraint qualification | 子页二第 1 节 |
| **Slater 条件** | Slater condition | 子页二定义 2.1 |
| **相对内点** | relative interior | 子页二定义 2.1 |
| **Slater 点** | Slater point | 子页二定理 3.1 的证明 |
| **鞍点** | saddle point | 子页二第 5 节 |
| **互补松弛** | complementary slackness | 子页三定理 2.1 |
| **严格互补松弛** | strict complementary slackness | 子页三第 2 节 |
| **敏感性不等式** | sensitivity inequality | 子页三定理 3.1 |
| **敏感性** | sensitivity | 子页三定理 3.1 |
| **扰动问题** | perturbed problem | 子页三第 3 节 |
| **影子价格** | shadow price | 子页三第 4 节 |
| **次梯度** | subgradient | 子页三第 4 节 |
| **支撑函数** | support function | 子页一第 5 节 |

## 阅读路线

三页按「定义 → 强对偶 → 乘子」的顺序读最省力，每一页回答前一步留下的问题：

1. 先读 [Lagrange 函数与弱对偶](duality-basics.md)：它回答「写出 $L$ 后对 $\boldsymbol{x}$ 的极小是否总给出 $p^*$ 的下界」——从 Lagrange 函数与 $g$ 的定义出发，证明 $g$ 恒凹、弱对偶无条件成立，并用扰动集上的支撑函数解释对偶值的几何意义。
2. 再读 [Slater 条件与鞍点](duality-strong.md)：它回答「下界何时能顶到 $p^*$」——定义约束品性与 Slater 条件，用分离超平面定理证明强对偶，并说明 Slater 条件在证明中排除 $\mu=0$；鞍点刻画把同一件事写成无约束的极小极大。
3. 最后读 [互补松弛与敏感性](duality-sensitivity.md)：它回答「取到时哪些约束紧、乘子等于多少、扰动右端最优值怎么变」——在强对偶下推出逐坐标的互补松弛与敏感性不等式，并把乘子读成影子价格与次梯度。

跳读入口：

- 只想要一个可计算的下界：看 [Lagrange 函数与弱对偶](duality-basics.md) 的定理 3.1 与命题 5.1。
- 只关心强对偶的成立条件：看 [Slater 条件与鞍点](duality-strong.md) 的定理 3.1 与定理 5.1。
- 只关心乘子的含义：看 [互补松弛与敏感性](duality-sensitivity.md) 的定理 2.1、定理 3.1 与第 4 节。
- 只关心退化情形（不可行、无界与对偶间隙）：看 [Lagrange 函数与弱对偶](duality-basics.md) 第 4 节。

## 小结

- $g$ 是仿射函数族的逐点下确界，因此恒凹，与原问题是否凸无关。
- 弱对偶只用到 $\lambda\ge0$ 与可行性，无条件成立；$p^*=-\infty$ 时对偶问题没有可行解，$q^*=+\infty$ 时原问题不可行。
- 强对偶需要凸性加约束品性；Slater 条件在分离证明中排除 $\mu=0$，鞍点刻画把强对偶写成无约束的极小极大。
- 强对偶下，最优乘子同时给出互补松弛、扰动最优值的一阶下界估计与影子价格。

## 例题

!!! example "例 1（一个二变量问题走完三张子页）"
    考虑 $\min\{x_1^2+x_2^2:\ x_1+x_2\ge2\}$，写出它的对偶函数与对偶问题，指出三张子页各自用在哪一步，并验证互补松弛与敏感性不等式。

??? note "解答"
    **写出对偶函数（子页一）**：把约束写成 $c(\boldsymbol{x})=2-x_1-x_2\le0$，取 $\lambda\ge0$，则 $L(\boldsymbol{x},\lambda)=x_1^2+x_2^2+\lambda(2-x_1-x_2)$。由 $\nabla_{\boldsymbol{x}}L=0$ 得 $x_1=x_2=\lambda/2$，代回得 $g(\lambda)=2\lambda-\lambda^2/2$，这是关于 $\lambda$ 的凹二次函数，与 [Lagrange 函数与弱对偶](duality-basics.md) 的定理 2.1 相符。
    
    **取对偶最优（子页一、二）**：令 $g'(\lambda)=2-\lambda=0$ 得 $\lambda^*=2$、$q^*=g(2)=2$。原问题方面，对任意可行点有 $x_1^2+x_2^2\ge(x_1+x_2)^2/2\ge2$，且在 $\boldsymbol{x}^*=(1,1)^\top$ 取等号，故 $p^*=2=q^*$。原问题是凸问题，且 $\boldsymbol{x}=(2,2)^\top$ 使约束 $2-4=-2<0$ 严格成立，故 Slater 条件成立，强对偶由 [Slater 条件与鞍点](duality-strong.md) 的定理 3.1 保证。
    
    **读乘子（子页三）**：$c(\boldsymbol{x}^*)=0$ 说明约束是紧的，互补松弛 $\lambda^*c(\boldsymbol{x}^*)=2\cdot0=0$ 成立。把约束放松为 $x_1+x_2\ge2-u$（$u\le2$），最近点沿边界移动，$p^*(u)=(2-u)^2/2$；于是 $p^*(u)-p^*+\lambda^*u=(2-u)^2/2-2+2u=u^2/2\ge0$，正是 [互补松弛与敏感性](duality-sensitivity.md) 的敏感性不等式，而 $\lambda^*=2$ 是 $p^*$ 关于约束右端的影子价格。

## 相关页面

- 子页：[Lagrange 函数与弱对偶](duality-basics.md)、[Slater 条件与鞍点](duality-strong.md)、[互补松弛与敏感性](duality-sensitivity.md)
- 先修：[凸集](convex-sets.md)、[凸函数](convex-functions.md)
- 后续：[最优性条件](optimality.md)、[对偶算法](dual-algorithms.md)
- 相关与并列：[增广拉格朗日函数法](alm.md)、[机器学习与最优化](intro.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[凸优化建模：LP、QP、SOCP、SDP](boyd-modeling.md)、[内点法](boyd-interior-point.md)
- 栏目索引：[最优化](index.md)
