# 互补松弛与敏感性

强对偶 $p^*=q^*$ 只说明原问题与对偶问题的最优值相等，还没有说明取到它们的点之间如何对应。本页从 $L$ 在最优解处的夹逼等式出发，推出互补松弛与最优值对约束右端扰动的敏感性不等式，再把乘子读成影子价格与次梯度。这两条结论随后被拼进 KKT 条件，并解释对偶算法与增广拉格朗日函数法中的乘子行为。

!!! tip "前置与后续"
    前置：兄弟页[Lagrange 函数与弱对偶](duality-basics.md) 的 $L$、$g$ 与弱对偶原理，兄弟页[Slater 条件与鞍点](duality-strong.md) 的强对偶与鞍点刻画。后续：[最优性条件](optimality.md) 把互补松弛拼成 KKT 条件，[对偶算法](dual-algorithms.md) 直接迭代对偶问题。

## 1. 强对偶下的夹逼等式

强对偶只给出值相等；要得到解与乘子之间的逐坐标关系，需要先把 $L$ 在最优解处的值从上下两侧夹住。下面的引理是后面两条结论的共同来源。

!!! abstract "定义 1.1（原问题、对偶问题与最优解对）"
    设 $f,c_i:\mathbb{R}^n\to\mathbb{R}$，$|I|=m$、$|E|=p$，原问题为

    $$\min_{\boldsymbol{x}\in X}f(\boldsymbol{x}),\qquad X=\{\boldsymbol{x}:\ c_i(\boldsymbol{x})\le0\ (i\in I),\ c_i(\boldsymbol{x})=0\ (i\in E)\},$$

    最优值记为 $p^*$。Lagrange 函数 $L(\boldsymbol{x},\lambda,\nu)=f(\boldsymbol{x})+\sum_{i\in I}\lambda_ic_i(\boldsymbol{x})+\sum_{i\in E}\nu_ic_i(\boldsymbol{x})$（$\lambda\in\mathbb{R}^m$、$\lambda_i\ge0$，$\nu\in\mathbb{R}^p$ 无符号限制）与对偶函数 $g(\lambda,\nu)=\inf_{\boldsymbol{x}}L(\boldsymbol{x},\lambda,\nu)$ 见[Lagrange 函数与弱对偶](duality-basics.md) 的定义 1.1、定义 2.1、定义 3.1，对偶问题最优值记为 $q^*$。**本页总设** $p^*$ 有限、强对偶 $p^*=q^*$ 成立，且两端都取到最优：$\boldsymbol{x}^*\in X$ 是原问题最优解，$(\lambda^*,\nu^*)$ 是对偶问题最优解，即 $\lambda^*\ge0$ 且 $g(\lambda^*,\nu^*)=q^*$。

!!! abstract "引理 1.1（夹逼等式）"
    在定义 1.1 的设定下，$L(\boldsymbol{x}^*,\lambda^*,\nu^*)=f(\boldsymbol{x}^*)$。

??? note "证明"
    **要证**：$L(\boldsymbol{x}^*,\lambda^*,\nu^*)=f(\boldsymbol{x}^*)$。

    **已知**：定义 1.1 的设定；$L(\boldsymbol{x},\lambda,\nu)=f(\boldsymbol{x})+\sum_{i\in I}\lambda_ic_i(\boldsymbol{x})+\sum_{i\in E}\nu_ic_i(\boldsymbol{x})$；$\boldsymbol{x}^*\in X$，即 $c_i(\boldsymbol{x}^*)\le0\ (i\in I)$、$c_i(\boldsymbol{x}^*)=0\ (i\in E)$；$\lambda^*\ge0$；$g(\lambda^*,\nu^*)=q^*=p^*=f(\boldsymbol{x}^*)$；$g(\lambda,\nu)=\inf_{\boldsymbol{x}}L(\boldsymbol{x},\lambda,\nu)\le L(\boldsymbol{x}^*,\lambda,\nu)$。

    **第一步（用可行性与 $\lambda^*\ge0$ 得到上界）**：这一步把乘子项压成非正。对 $i\in I$，$\lambda_i^*c_i(\boldsymbol{x}^*)\le0$；对 $i\in E$，$c_i(\boldsymbol{x}^*)=0$，故

    $$L(\boldsymbol{x}^*,\lambda^*,\nu^*)=f(\boldsymbol{x}^*)+\sum_{i\in I}\lambda_i^*c_i(\boldsymbol{x}^*)\ \le\ f(\boldsymbol{x}^*).$$

    **第二步（用对偶最优与强对偶得到下界）**：这一步把 $L(\boldsymbol{x}^*,\lambda^*,\nu^*)$ 压到下确界之上。由下确界的定义与 $g(\lambda^*,\nu^*)=p^*$，

    $$L(\boldsymbol{x}^*,\lambda^*,\nu^*)\ \ge\ g(\lambda^*,\nu^*)=q^*=p^*=f(\boldsymbol{x}^*).$$

    **结论**：上下两界重合，故 $L(\boldsymbol{x}^*,\lambda^*,\nu^*)=f(\boldsymbol{x}^*)$；强对偶正是通过这条等式进入后面的互补松弛与敏感性。$\square$

读法：引理把「$\boldsymbol{x}^*$ 可行」与「$(\lambda^*,\nu^*)$ 最优」拼成一条等式；上界取等当且仅当和式中的每个非正项都为零，这正是下一节互补松弛的来源。

## 2. 互补松弛

互补松弛回答哪些约束在最优解处起作用；它直接从引理 1.1 的和式读出：$\sum_{i\in I}\lambda_i^*c_i(\boldsymbol{x}^*)=0$，而每一项都不大于零，有限个非正数之和为零，只能逐项为零。

!!! abstract "定义 2.1（互补松弛与严格互补松弛）"
    设 $\boldsymbol{x}\in X$ 可行、$(\lambda,\nu)$ 是**对偶可行解**（dual feasible point，即 $\lambda\ge0$、$g(\lambda,\nu)>-\infty$）。若

    $$\lambda_ic_i(\boldsymbol{x})=0\qquad(i\in I),$$

    则称 $\boldsymbol{x}$ 与 $(\lambda,\nu)$ 满足**互补松弛**（complementary slackness）；若对每个 $i\in I$，$\lambda_i$ 与 $c_i(\boldsymbol{x})$ 恰有一个为零，则称**严格互补松弛**（strict complementary slackness）成立。对可行点 $\boldsymbol{x}$，称 $c_i(\boldsymbol{x})=0$ 的约束为**紧约束**（active constraint），$c_i(\boldsymbol{x})<0$ 的为**松约束**（inactive constraint）。

!!! abstract "定理 2.1（强对偶下的互补松弛）"
    在定义 1.1 的设定下，对一切 $i\in I$ 有 $\lambda_i^*c_i(\boldsymbol{x}^*)=0$，即 $\boldsymbol{x}^*$ 与 $(\lambda^*,\nu^*)$ 满足互补松弛。

??? note "证明"
    **要证**：$\lambda_i^*c_i(\boldsymbol{x}^*)=0$ 对一切 $i\in I$ 成立。

    **已知**：定义 1.1 的设定；引理 1.1 的 $L(\boldsymbol{x}^*,\lambda^*,\nu^*)=f(\boldsymbol{x}^*)$；$L$ 的表达式；$\boldsymbol{x}^*$ 可行；$\lambda^*\ge0$。

    **第一步（把夹逼等式化为乘子项之和为零）**：由引理 1.1 与 $L$ 的表达式，并且等式约束项 $c_i(\boldsymbol{x}^*)=0\ (i\in E)$ 消失，得

    $$0=L(\boldsymbol{x}^*,\lambda^*,\nu^*)-f(\boldsymbol{x}^*)=\sum_{i\in I}\lambda_i^*c_i(\boldsymbol{x}^*).$$

    **第二步（由和为零推出逐项为零）**：对每个 $i\in I$，$\lambda_i^*\ge0$ 与 $c_i(\boldsymbol{x}^*)\le0$ 给出 $\lambda_i^*c_i(\boldsymbol{x}^*)\le0$。若某项严格小于零，则有限和严格小于零，与第一步矛盾；故每项都等于零。

    **结论**：$\lambda_i^*c_i(\boldsymbol{x}^*)=0\ (i\in I)$，即最优解与最优乘子满足互补松弛。$\square$

读法：$c_i(\boldsymbol{x}^*)<0$ 的松约束必有 $\lambda_i^*=0$，$\lambda_i^*>0$ 的约束必是紧约束；这是筛选候选最优解的常用手段。反方向不成立：紧约束的乘子可能为零；严格互补松弛正是把这一方向也补上的额外条件。

## 3. 扰动问题与敏感性不等式

互补松弛只回答哪些约束起作用，不回答右端移动一步时最优值变化多少。把约束右端看成参数，乘子就给出最优值的一阶下界。

!!! abstract "定义 3.1（扰动问题与扰动最优值）"
    对 $u\in\mathbb{R}^m$、$v\in\mathbb{R}^p$，把约束右端改为 $c_i(\boldsymbol{x})\le u_i\ (i\in I)$ 与 $c_i(\boldsymbol{x})=v_i\ (i\in E)$，所得问题的最优值记为 $p^*(u,v)$，于是原问题 $p^*=p^*(0,0)$。扰动问题的 Lagrange 函数与对偶函数为

    $$L_{u,v}(\boldsymbol{x},\lambda,\nu)=L(\boldsymbol{x},\lambda,\nu)-\lambda^\top u-\nu^\top v,\qquad g_{u,v}(\lambda,\nu)=g(\lambda,\nu)-\lambda^\top u-\nu^\top v,$$

    其中第二式由第一式对 $\boldsymbol{x}$ 取下确界、且 $\lambda^\top u+\nu^\top v$ 与 $\boldsymbol{x}$ 无关得到。

!!! abstract "定理 3.1（敏感性不等式）"
    在定义 1.1 的设定下，对一切 $u\in\mathbb{R}^m$、$v\in\mathbb{R}^p$，

    $$p^*(u,v)\ \ge\ p^*-\lambda^{*\top}u-\nu^{*\top}v.$$

??? note "证明"
    **要证**：$p^*(u,v)\ge p^*-\lambda^{*\top}u-\nu^{*\top}v$ 对一切 $u\in\mathbb{R}^m$、$v\in\mathbb{R}^p$ 成立。

    **已知**：定义 1.1 的设定（$p^*=q^*$、$g(\lambda^*,\nu^*)=p^*$）；定义 3.1 中扰动问题的 $L_{u,v}$ 与 $g_{u,v}$；弱对偶原理（[Lagrange 函数与弱对偶](duality-basics.md) 的定理 3.1）：任一问题的任一对偶可行解处，其最优值不小于该点处的对偶值。

    **第一步（确认原对偶最优解对扰动问题仍对偶可行）**：乘子的符号限制不变，故 $\lambda^*\ge0$；由 $g(\lambda^*,\nu^*)=p^*$ 与定义 3.1，

    $$g_{u,v}(\lambda^*,\nu^*)=p^*-\lambda^{*\top}u-\nu^{*\top}v>-\infty,$$

    最后一个不等式由 $p^*$ 有限与 $u,v$ 有限得到，故 $(\lambda^*,\nu^*)$ 在扰动问题的对偶可行域内（即 $\lambda^*\ge0$ 且 $g_{u,v}(\lambda^*,\nu^*)>-\infty$）。

    **第二步（在扰动问题上用弱对偶）**：对扰动问题的最优值 $p^*(u,v)$ 与对偶可行解 $(\lambda^*,\nu^*)$ 用弱对偶，得

    $$p^*(u,v)\ \ge\ g_{u,v}(\lambda^*,\nu^*)=p^*-\lambda^{*\top}u-\nu^{*\top}v.$$

    **结论**：最优乘子给出扰动最优值的一个对一切方向同时成立的仿射下界。$\square$

读法：不等式的左端是扰动后的真实最优值，右端仅由原问题的乘子线性算出；两者之差衡量扰动问题的松弛程度。乘子为零的约束，右端的一阶移动不改变下界，这与§2的互补松弛一致。

## 4. 影子价格与次梯度

敏感性不等式还给出乘子的经济含义：它刻画约束右端移动时最优值的变化。把 $u$ 单独取出，定理 3.1 给出 $p^*(u,0)\ge p^*-\lambda^{*\top}u$。当 $u_i>0$ 时，放松第 $i$ 个约束使最优值下降的量不超过 $\lambda_i^*u_i$；当 $u_i<0$ 时，收紧该约束使最优值上升的量至少为 $\lambda_i^*|u_i|$。因此 $\lambda_i^*$ 是第 $i$ 个约束右端的**影子价格**（shadow price）：它给出松弛或收紧该约束时最优值变化的一阶量级，$\lambda_i^*=0$ 的约束没有一阶边际价值，与§2中松约束的乘子为零一致。等式乘子 $\nu_i^*$ 无符号限制，$v_i$ 改变时下界的方向由 $\nu_i^*$ 的符号决定。

若原问题是凸问题（$f,c_i$ 凸，等式约束仿射），则 $p^*(u,v)$ 关于 $(u,v)$ 是凸函数：对有限值扰动 $(u_1,v_1)$、$(u_2,v_2)$、$\theta\in[0,1]$ 与任意 $\varepsilon>0$，取可行点 $\boldsymbol{x}_i$ 使 $f(\boldsymbol{x}_i)\le p^*(u_i,v_i)+\varepsilon$（$i=1,2$）；凸组合 $\boldsymbol{x}=\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2$ 对混合扰动 $\theta(u_1,v_1)+(1-\theta)(u_2,v_2)$ 仍可行，且 $f(\boldsymbol{x})\le\theta f(\boldsymbol{x}_1)+(1-\theta)f(\boldsymbol{x}_2)\le\theta p^*(u_1,v_1)+(1-\theta)p^*(u_2,v_2)+\varepsilon$，令 $\varepsilon\to0$ 即得凸性。记 $z=(u,v)$、$s=(-\lambda^*,-\nu^*)$，定理 3.1 即

$$p^*(z)\ge p^*(0)+s^\top z\qquad(\forall z).$$

这正是**次梯度**（subgradient）的定义：称 $s$ 为凸函数 $p^*$ 在 $z=0$ 处的次梯度，若上式对一切 $z$ 成立。因此 $(-\lambda^*,-\nu^*)$ 是 $p^*$ 在原点的一个次梯度；乘子作为影子价格不是类比，而是对扰动最优值函数求次梯度的结果。对偶问题的最优解因此可直接作为灵敏度分析的输入；若扰动最优值函数在原点可微，则次梯度唯一，$\nabla p^*(0)=(-\lambda^*,-\nu^*)$。

## 例题

!!! example "例 1（线性规划的对偶与互补松弛）"
    取 $A=(1,\ 1)$、$b=1$、$\boldsymbol{w}=(1,2)^\top$，求标准形线性规划 $\min\{\boldsymbol{w}^\top\boldsymbol{x}:\ A\boldsymbol{x}=b,\ \boldsymbol{x}\ge0\}$ 的对偶问题，并验证强对偶与互补松弛。

??? note "解答"
    可行点满足 $x_1+x_2=1$，故 $\boldsymbol{w}^\top\boldsymbol{x}=x_1+2x_2=1+x_2$，在 $\boldsymbol{x}^*=(1,0)^\top$ 取到 $p^*=1$。

    把 $\boldsymbol{x}\ge0$ 写成 $-\boldsymbol{x}\le0$，乘子记为 $s\ge0$；等式约束的乘子记为 $\nu\in\mathbb{R}$，则

    $$L(\boldsymbol{x},s,\nu)=\boldsymbol{w}^\top\boldsymbol{x}+\nu(A\boldsymbol{x}-b)-s^\top\boldsymbol{x}=-b\nu+(A^\top\nu-s+\boldsymbol{w})^\top\boldsymbol{x}.$$

    对 $\boldsymbol{x}$ 取下确界得 $g(s,\nu)=-b\nu$（当 $A^\top\nu-s+\boldsymbol{w}=0$）或 $-\infty$，故对偶问题为 $\max\{-b\nu:\ A^\top\nu+\boldsymbol{w}\ge0\}$。令 $y=-\nu$，化为 $\max\{y:\ y\le1,\ y\le2\}$，其最优解 $y^*=1$，$q^*=1=p^*$。

    互补松弛：$x_1(\boldsymbol{w}-A^\top y^*)_1=1\cdot(1-1)=0$，$x_2(\boldsymbol{w}-A^\top y^*)_2=0\cdot(2-1)=0$；第二个对偶约束 $y\le2$ 松，对应的 $x_2=0$。这正是定理 2.1 在把 $\boldsymbol{x}\ge0$ 写成不等式约束后的逐坐标结论。

!!! example "例 2（松约束的乘子为零与扰动最优值）"
    考虑 $\min\{x_1^2+x_2^2:\ x_1+x_2\ge1,\ x_1\ge0\}$。求最优解与对偶最优解，并验证互补松弛与敏感性不等式。

??? note "解答"
    把约束写成 $c_1(\boldsymbol{x})=1-x_1-x_2\le0$ 与 $c_2(\boldsymbol{x})=-x_1\le0$。无约束极小点在原点，不可行；把原点推到直线 $x_1+x_2=1$ 上最近的 $(1/2,1/2)$，得 $\boldsymbol{x}^*=(1/2,1/2)$、$p^*=1/2$，此时 $c_1(\boldsymbol{x}^*)=0$、$c_2(\boldsymbol{x}^*)=-1/2<0$。

    由 $L(\boldsymbol{x},\lambda)=x_1^2+x_2^2+\lambda_1(1-x_1-x_2)-\lambda_2x_1$，令 $\nabla_{\boldsymbol{x}}L=0$ 得 $x_1=(\lambda_1+\lambda_2)/2$、$x_2=\lambda_1/2$，代回得

    $$g(\lambda)=-\tfrac14(\lambda_1+\lambda_2)^2-\tfrac14\lambda_1^2+\lambda_1.$$

    固定 $\lambda_1\ge0$ 时 $g$ 对 $\lambda_2\ge0$ 单调递减，故 $\lambda_2^*=0$；再由 $\partial_{\lambda_1}g=1-\lambda_1-\lambda_2/2=0$ 得 $\lambda_1^*=1$，$g(\lambda^*)=1/2=p^*$。

    互补松弛：$\lambda_1^*c_1(\boldsymbol{x}^*)=1\cdot0=0$、$\lambda_2^*c_2(\boldsymbol{x}^*)=0\cdot(-1/2)=0$，其中松约束 $x_1\ge0$ 的乘子恰为零，与定理 2.1 一致。

    敏感性：把第一个约束改为 $x_1+x_2\ge1-u$。$u<1$ 时 $p^*(u)=(1-u)^2/2$；$u\ge1$ 时原点可行，$p^*(u)=0$。而定理 3.1 给出的下界是 $p^*-\lambda_1^*u=1/2-u$：$u<1$ 时 $p^*(u)-(1/2-u)=u^2/2\ge0$，$u\ge1$ 时 $0-(1/2-u)=u-1/2\ge1/2>0$。

## 习题

1. 设强对偶成立，$\boldsymbol{x}^*$ 与 $(\lambda^*,\nu^*)$ 最优。证明：若 $c_i(\boldsymbol{x}^*)<0$，则 $\lambda_i^*=0$；若 $\lambda_i^*>0$，则 $c_i(\boldsymbol{x}^*)=0$。并把这条结论读成一句话。
2. 对 $\min\{x^2:\ 1-x\le0\}$ 写出扰动最优值 $p^*(u)$（约束改为 $1-x\le u$），并验证敏感性不等式 $p^*(u)\ge p^*-\lambda^*u$ 在 $u<1$ 与 $u\ge1$ 两侧都成立。
3. 在例 1 中把 $b=1$ 换成 $b=1+\delta$（$\delta$ 足够小），分别用直接计算与定理 3.1 说明 $p^*$ 的变化率等于 $y^*=1$。

??? note "习题答案"
    **1.** 由定理 2.1，$\lambda_i^*c_i(\boldsymbol{x}^*)=0$，而 $\lambda_i^*\ge0$、$c_i(\boldsymbol{x}^*)\le0$ 是乘积的两个因子。若 $c_i(\boldsymbol{x}^*)<0$，则乘积为零迫使 $\lambda_i^*=0$；若 $\lambda_i^*>0$，同理迫使 $c_i(\boldsymbol{x}^*)=0$。一句话：**非零乘子只出现在紧约束上，松约束的乘子必为零**。

    **2.** 扰动后可行集为 $x\ge1-u$。当 $u\ge1$ 时 $x=0$ 可行，$p^*(u)=0$；当 $u<1$ 时最优解被推到边界 $x=1-u$，$p^*(u)=(1-u)^2$。原问题 $p^*=1$；由 $L(x,\lambda)=x^2+\lambda(1-x)$ 得 $g(\lambda)=\lambda-\lambda^2/4$，故 $\lambda^*=2$。验证：$u<1$ 时 $(1-u)^2-(1-2u)=u^2\ge0$；$u\ge1$ 时 $0-(1-2u)=2u-1\ge1>0$。

    **3.** 直接计算：$\min\{x_1+2x_2:\ x_1+x_2=1+\delta,\ \boldsymbol{x}\ge0\}$ 的可行点满足 $x_1=1+\delta-x_2$，目标值为 $1+\delta+x_2$，故在 $x_2=0$ 取到 $p^*(0,\delta)=1+\delta$，变化率为 $1$。用定理 3.1：取 $u=0$、$v=\delta$，原乘子 $\nu^*=-y^*=-1$，不等式给出 $p^*(0,\delta)\ge p^*-\nu^*\delta=1+\delta$，与直接计算取等号；这说明 $y^*=1$ 正是 $b$ 的影子价格。

## 相关页面

- 概览：[对偶理论](duality.md)（本主题的入口与三页分工）
- 后续：[增广拉格朗日函数法](alm.md)（乘子更新与影子价格）
- 相关：[机器学习与最优化](intro.md)（有限和与正则化）
- 对照：[最小二乘问题](../numerical-linear-algebra/least-squares.md)（右端扰动下的误差界）
- 栏目索引：[最优化](index.md)
