# 凸优化建模：LP、QP、SOCP、SDP

建模的难点在「翻译」而不在「求解」：把一句「让残差尽量小」写成可解的标准形式，需要先用辅助变量把绝对值、最大值、欧氏长度、矩阵特征值这些非光滑对象搬进约束，再判断所得问题属于 LP、QP、SOCP、SDP 中的哪一族。本页先固定四族的语法并证明彼此的包含关系，再按 LP→QP→SOCP→SDP 的顺序整理转换技巧，最后用两个小例题演示建模过程与最优性论证。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md) 中的锥与分离定理、[凸函数](convex-functions.md) 中的复合保凸与上方图。后续：模型写定后判断「什么叫解」看[最优性条件](optimality.md)，解释乘子的含义看[对偶理论](duality.md)；求解细节见 [梯度下降法](gradient-descent.md)、[牛顿法](newton.md) 与[交替方向乘子法](admm.md)，最小二乘的数值实现见[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)。

## 1. 四族标准形式

四族不是并列而是逐级放宽：越靠后的族能表达的凸集越多，可用的求解结构也越少。先把每族的语法定死，后面的「转换」才有落点。

!!! abstract "定义 1.1（线性规划）"
    设 $\boldsymbol{c}\in\mathbb{R}^n$、$G\in\mathbb{R}^{m\times n}$、$\boldsymbol{h}\in\mathbb{R}^m$、$A\in\mathbb{R}^{p\times n}$、$\boldsymbol{b}\in\mathbb{R}^p$，称

    $$\min_{\boldsymbol{x}}\ \boldsymbol{c}^T\boldsymbol{x}\quad\text{s.t.}\quad G\boldsymbol{x}\preceq\boldsymbol{h},\quad A\boldsymbol{x}=\boldsymbol{b}$$

    为**线性规划**（LP）。目标与约束全为仿射，可行域是多面体，$\preceq$ 表示逐分量不等式。

!!! abstract "定义 1.2（二次规划）"
    设 $P\in\mathbb{S}^n$ 半正定、$\boldsymbol{q}\in\mathbb{R}^n$，称

    $$\min_{\boldsymbol{x}}\ \tfrac12\boldsymbol{x}^TP\boldsymbol{x}+\boldsymbol{q}^T\boldsymbol{x}\quad\text{s.t.}\quad G\boldsymbol{x}\preceq\boldsymbol{h},\quad A\boldsymbol{x}=\boldsymbol{b}$$

    为**凸二次规划**（QP）。$P\succeq0$ 保证目标凸，$P\succ0$ 时严格凸、最优解唯一。二次约束（如 $\boldsymbol{x}^T\boldsymbol{x}\le1$）不在 QP 语法内，它要么升到 SOCP，要么经 Schur 补进入 SDP。

!!! abstract "定义 1.3（二阶锥规划）"
    设 $A_i\in\mathbb{R}^{n_i\times n}$、$\boldsymbol{b}_i\in\mathbb{R}^{n_i}$、$\boldsymbol{c}_i\in\mathbb{R}^n$、$\boldsymbol{f}\in\mathbb{R}^n$，称

    $$\min_{\boldsymbol{x}}\ \boldsymbol{f}^T\boldsymbol{x}\quad\text{s.t.}\quad \|A_i\boldsymbol{x}+\boldsymbol{b}_i\|_2\le\boldsymbol{c}_i^T\boldsymbol{x}+d_i,\ i=1,\dots,m,\quad F\boldsymbol{x}=\boldsymbol{g}$$

    为**二阶锥规划**（SOCP）。每条不等式要求一个仿射点落在二阶锥 $\mathcal{K}=\{(\boldsymbol{u},t):\|\boldsymbol{u}\|_2\le t\}$ 内。

!!! abstract "定义 1.4（半正定规划）"
    设 $F_1,\dots,F_n,G\in\mathbb{S}^k$、$\boldsymbol{c}\in\mathbb{R}^n$，称

    $$\min_{\boldsymbol{x}}\ \boldsymbol{c}^T\boldsymbol{x}\quad\text{s.t.}\quad x_1F_1+\cdots+x_nF_n\preceq G$$

    为**半正定规划**（SDP），其中的矩阵不等式称为**线性矩阵不等式**（LMI）。

包含关系由一次嵌入说清：二阶锥是半正定锥在 2 阶分块上的截面，于是 SOCP 的每条约束都能改写为 LMI，得到 $\text{LP}\subset\text{QP}\subset\text{SOCP}\subset\text{SDP}$——取 $P=0$ 把 LP 读成 QP，二次目标的上方图是旋转二阶锥，而下面的命题给出 SOCP 到 SDP 的嵌入。

四族还有一个共同点：每一族的对偶问题仍落在同一族内——LP 的对偶是 LP，SOCP 的对偶是 SOCP，SDP 的对偶是 SDP。这正是「把模型写成某一族」等于「把它交给成熟的内点法」的原因，也是[对偶理论](duality.md) 值得在建模阶段就读的原因。

!!! abstract "命题 1.1（二阶锥嵌入半正定锥）"
    对 $\boldsymbol{x}\in\mathbb{R}^n$、$t\in\mathbb{R}$，记 $M(\boldsymbol{x},t)=\begin{pmatrix}tI_n & \boldsymbol{x}\\ \boldsymbol{x}^T & t\end{pmatrix}$，则 $t\ge\|\boldsymbol{x}\|_2$ 当且仅当 $M(\boldsymbol{x},t)\succeq0$。

??? note "证明"
    **要证**：$t\ge\|\boldsymbol{x}\|_2$ 与 $M(\boldsymbol{x},t)\succeq0$ 互为充要条件。

    **已知**：$M\succeq0$ 指对一切 $\boldsymbol{v}\in\mathbb{R}^{n+1}$ 有 $\boldsymbol{v}^TM\boldsymbol{v}\ge0$。写 $\boldsymbol{v}=(\boldsymbol{u},s)$（$\boldsymbol{u}\in\mathbb{R}^n$、$s\in\mathbb{R}$），展开得

    $$\boldsymbol{v}^TM\boldsymbol{v}=t\|\boldsymbol{u}\|_2^2+2s\,\boldsymbol{u}^T\boldsymbol{x}+ts^2.$$

    **第一步（充分性）**：设 $t\ge\|\boldsymbol{x}\|_2$，则 $t\ge0$。由 Cauchy–Schwarz 不等式，$2s\,\boldsymbol{u}^T\boldsymbol{x}\ge-2|s|\,\|\boldsymbol{u}\|_2\|\boldsymbol{x}\|_2\ge-2t|s|\,\|\boldsymbol{u}\|_2$，于是

    $$\boldsymbol{v}^TM\boldsymbol{v}\ge t\|\boldsymbol{u}\|_2^2-2t|s|\,\|\boldsymbol{u}\|_2+ts^2=t\big(\|\boldsymbol{u}\|_2-|s|\big)^2\ge0,$$

    故 $M(\boldsymbol{x},t)\succeq0$。

    **第二步（必要性）**：设 $M\succeq0$。取 $\boldsymbol{v}=\boldsymbol{e}_{n+1}$ 得 $t\ge0$；再取 $\boldsymbol{v}=(-\boldsymbol{x},\|\boldsymbol{x}\|_2)$，代入展开式得

    $$\boldsymbol{v}^TM\boldsymbol{v}=2t\|\boldsymbol{x}\|_2^2-2\|\boldsymbol{x}\|_2^3=2\|\boldsymbol{x}\|_2^2\big(t-\|\boldsymbol{x}\|_2\big)\ge0,$$

    故 $\boldsymbol{x}\neq\boldsymbol{0}$ 时 $t\ge\|\boldsymbol{x}\|_2$，$\boldsymbol{x}=\boldsymbol{0}$ 时由 $t\ge0$ 直接成立。$\square$

## 2. LP 化：辅助变量与逐坐标界

把 $\min f$ 改成 $\min t$ 并补上 $t\ge f(\boldsymbol{x})$ 的仿射刻画，这一步称为**上方图技巧**：$t$ 是余量，仿射不等式要求余量盖住损失。绝对值与最大值恰好能被逐坐标的界覆盖，LP 化的内容就是这些界。

!!! abstract "命题 2.1（$\ell_1$ 与 $\ell_\infty$ 逼近的线性规划表示）"
    设 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$、$\boldsymbol{r}(\boldsymbol{x})=A\boldsymbol{x}-\boldsymbol{b}$，则

    $$\min_{\boldsymbol{x}}\ \|\boldsymbol{r}(\boldsymbol{x})\|_1=\min_{\boldsymbol{x},\boldsymbol{t}}\ \boldsymbol{1}^T\boldsymbol{t}\quad\text{s.t.}\quad-\boldsymbol{t}\preceq A\boldsymbol{x}-\boldsymbol{b}\preceq\boldsymbol{t},$$

    $$\min_{\boldsymbol{x}}\ \|\boldsymbol{r}(\boldsymbol{x})\|_\infty=\min_{\boldsymbol{x},t}\ t\quad\text{s.t.}\quad-t\boldsymbol{1}\preceq A\boldsymbol{x}-\boldsymbol{b}\preceq t\boldsymbol{1},$$

    右端分别是变量 $(\boldsymbol{x},\boldsymbol{t})\in\mathbb{R}^{n+m}$ 与 $(\boldsymbol{x},t)\in\mathbb{R}^{n+1}$ 的线性规划。

??? note "证明"
    **要证**：两式右端的 LP 与原范数逼近问题最优值相等。

    **已知**：$\|\boldsymbol{r}\|_1=\sum_i|r_i|$、$\|\boldsymbol{r}\|_\infty=\max_i|r_i|$，且极小可以先对 $\boldsymbol{t}$（或 $t$）取、再对 $\boldsymbol{x}$ 取。

    **第一步（逐坐标界）**：$-\boldsymbol{t}\preceq\boldsymbol{r}\preceq\boldsymbol{t}$ 逐分量即 $-t_i\le r_i$ 与 $r_i\le t_i$，合并得 $|r_i|\le t_i$；反之 $t_i\ge|r_i|$ 逐分量成立时两条分量不等式同时成立。

    **第二步（$\ell_1$ 情形）**：任一可行 $(\boldsymbol{x},\boldsymbol{t})$ 满足 $\boldsymbol{1}^T\boldsymbol{t}\ge\sum_i|r_i(\boldsymbol{x})|=\|\boldsymbol{r}(\boldsymbol{x})\|_1$，故右端 LP 的最优值不小于左端；反过来取 $t_i=|r_i(\boldsymbol{x})|$ 则可行且 $\boldsymbol{1}^T\boldsymbol{t}=\|\boldsymbol{r}(\boldsymbol{x})\|_1$，内层极小恰为 $\|\boldsymbol{r}(\boldsymbol{x})\|_1$，外层再对 $\boldsymbol{x}$ 取极小仍相等。

    **第三步（$\ell_\infty$ 情形）**：同理任一可行 $(\boldsymbol{x},t)$ 满足 $t\ge\max_i|r_i(\boldsymbol{x})|$，而 $t=\|\boldsymbol{r}(\boldsymbol{x})\|_\infty$ 可行，故内层极小等于 $\|\boldsymbol{r}(\boldsymbol{x})\|_\infty$，再对 $\boldsymbol{x}$ 取极小即得第二式。$\square$

同一技巧覆盖死区线性罚 $\varphi(u)=\max\{0,|u|-a\}$：其上方图是 $\{t\ge|u|-a,\ t\ge0\}$，仍是多面体，故罚函数逼近 $\min\sum_i\varphi(r_i)$ 仍是 LP；换成二次罚 $\varphi(u)=u^2$ 时上方图变成二次曲面，问题随之升到 QP。可见**罚函数的形状决定族**，这是 Boyd 第 6 章反复使用的建模视角。

把 $\boldsymbol{1}^T\boldsymbol{t}$ 换成 $\boldsymbol{w}^T\boldsymbol{t}$（$\boldsymbol{w}\succ\boldsymbol{0}$）就得到加权 $\ell_1$ 逼近 $\sum_i w_i|r_i|$：权重按残差各分量的相对重要性分配，问题仍是 LP——加权只改数据，不改锥。

## 3. QP 化：平方留在目标里

平方在目标里很便宜（正好是 QP 的二次项），在约束里很贵（二次约束不在 QP 语法内）。所以 QP 化的纪律是：目标可以平方，约束保持线性；约束里一旦出现范数，就该考虑下一节的 SOCP。

!!! abstract "命题 3.1（加权最小二乘与岭回归的闭式解）"
    设 $A\in\mathbb{R}^{m\times n}$ 列满秩、$W\in\mathbb{S}^m$ 正定、$\lambda>0$，则

    $$\min_{\boldsymbol{x}}\ \|W(A\boldsymbol{x}-\boldsymbol{b})\|_2^2\quad\text{的解为}\quad \boldsymbol{x}^*=(A^TW^2A)^{-1}A^TW^2\boldsymbol{b},$$

    $$\min_{\boldsymbol{x}}\ \|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\lambda\|\boldsymbol{x}\|_2^2\quad\text{的解为}\quad \boldsymbol{x}^*=(A^TA+\lambda I)^{-1}A^T\boldsymbol{b}.$$

??? note "推导"
    **目标**：把两个目标函数化为 $\tfrac12\boldsymbol{x}^TP\boldsymbol{x}+\boldsymbol{q}^T\boldsymbol{x}+r$ 且 $P\succ0$，由驻点条件 $\nabla f=0$ 得出上述闭式解。

    **第一步（展开）**：$\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2=\boldsymbol{x}^TA^TA\boldsymbol{x}-2\boldsymbol{b}^TA\boldsymbol{x}+\boldsymbol{b}^T\boldsymbol{b}$，故加权最小二乘对应 $P_W=A^TW^2A$、$\boldsymbol{q}_W=-2A^TW^2\boldsymbol{b}$，岭回归对应 $P_R=A^TA+\lambda I$、$\boldsymbol{q}_R=-2A^T\boldsymbol{b}$。

    **第二步（正定）**：$\boldsymbol{x}^TP_W\boldsymbol{x}=\|WA\boldsymbol{x}\|_2^2>0$ 对 $\boldsymbol{x}\neq\boldsymbol{0}$ 成立，故 $P_W\succ0$；$P_R=A^TA+\lambda I\succ0$ 由 $\lambda>0$ 给出。两者目标严格凸且二次可微，驻点即唯一全局极小点。

    **第三步（驻点）**：$P\boldsymbol{x}+\boldsymbol{q}=0$ 给出正规方程 $A^TW^2A\boldsymbol{x}=A^TW^2\boldsymbol{b}$ 与 $(A^TA+\lambda I)\boldsymbol{x}=A^T\boldsymbol{b}$，$P\succ0$ 保证可逆。

    **结论**：两式的 $\boldsymbol{x}^*$ 即唯一全局极小点；把 $\tilde A=WA$、$\tilde{\boldsymbol{b}}=W\boldsymbol{b}$ 代入第一式，正好说明加权范数问题仍是标准最小二乘。$\square$

带 $\ell_1$ 正则的 lasso 目标在坐标零点不可微，不能直接当 QP 的二次项，但引入 $\boldsymbol{t}$ 后写成 $\min\ \tfrac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\mu\boldsymbol{1}^T\boldsymbol{t}$ 受 $-\boldsymbol{t}\preceq\boldsymbol{x}\preceq\boldsymbol{t}$ 约束，就是「二次目标 + 线性约束」的标准 QP：两者的差别只在参数，而辅助变量把非光滑点搬进了线性约束。

数值上不必显式构造 $A^TA$：正规方程可用 [QR 分解](../math/numerical-linear-algebra/orthogonal-qr.md) 或 SVD 稳定求解；闭式解的形式正确不等于数值可信，各变量量纲相差悬殊时应先做标准化，否则 $A^TA+\lambda I$ 的条件数会把误差放大。

## 4. SOCP 化：范数约束与最坏情形

约束里出现欧氏长度时不要平方：$\|\boldsymbol{u}\|_2\le t$ 本身就是二阶锥约束，而 $\|\boldsymbol{u}\|_2^2\le t^2$ 是二次约束。SOCP 化因此就是这条取舍——平方留给目标，范数留给约束；它在鲁棒建模里最关键，因为「不确定性有界」通常写成一个范数球。

!!! abstract "命题 4.1（椭球型不确定性的最坏情形 $\ell_2$ 逼近）"
    设 $\rho\ge0$，不确定性集 $\mathcal{U}=\{A+\Delta A:\|\Delta A\|_2\le\rho\}$（$\|\cdot\|_2$ 为谱范数）。则对每个 $\boldsymbol{x}\in\mathbb{R}^n$，

    $$\sup_{\Delta A\in\mathcal{U}}\|(A+\Delta A)\boldsymbol{x}-\boldsymbol{b}\|_2=\|A\boldsymbol{x}-\boldsymbol{b}\|_2+\rho\|\boldsymbol{x}\|_2,$$

    故鲁棒问题 $\min_{\boldsymbol{x}}\sup_{\Delta A\in\mathcal{U}}\|\cdot\|_2$ 等价于 $\min_{\boldsymbol{x}}\|A\boldsymbol{x}-\boldsymbol{b}\|_2+\rho\|\boldsymbol{x}\|_2$，后者可写成 SOCP。

??? note "证明"
    **要证**：对范数球型不确定性，最坏情形的逼近误差恰等于标称残差范数加上修正项 $\rho\|\boldsymbol{x}\|_2$。

    **已知**：谱范数满足 $\|\Delta A\boldsymbol{x}\|_2\le\|\Delta A\|_2\|\boldsymbol{x}\|_2$；对秩一矩阵 $\boldsymbol{a}\boldsymbol{b}^T$ 有 $\|\boldsymbol{a}\boldsymbol{b}^T\|_2=\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$；三角不等式。

    **第一步（上界）**：对任意 $\Delta A\in\mathcal{U}$，$\|(A+\Delta A)\boldsymbol{x}-\boldsymbol{b}\|_2\le\|A\boldsymbol{x}-\boldsymbol{b}\|_2+\rho\|\boldsymbol{x}\|_2$，故上确界不超过右端。

    **第二步（上界可达）**：记 $\boldsymbol{z}=A\boldsymbol{x}-\boldsymbol{b}$。当 $\boldsymbol{z}\neq\boldsymbol{0}$ 且 $\boldsymbol{x}\neq\boldsymbol{0}$ 时取 $\Delta A=\rho\,\boldsymbol{z}\boldsymbol{x}^T/(\|\boldsymbol{z}\|_2\|\boldsymbol{x}\|_2)$，则 $\|\Delta A\|_2=\rho$，且 $\Delta A\boldsymbol{x}$ 与 $\boldsymbol{z}$ 同向、长度为 $\rho\|\boldsymbol{x}\|_2$，残差范数恰为 $\|\boldsymbol{z}\|_2+\rho\|\boldsymbol{x}\|_2$。

    **第三步（退化情形）**：$\boldsymbol{x}=\boldsymbol{0}$ 时两端同为 $\|\boldsymbol{b}\|_2$；$\boldsymbol{z}=\boldsymbol{0}$ 时两端同为 $\rho\|\boldsymbol{x}\|_2$。故等式对一切 $\boldsymbol{x}$ 成立。$\square$

剩下是机械改写：$\min\ s_1+s_2$ 受 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2\le s_1$、$\rho\|\boldsymbol{x}\|_2\le s_2$ 约束，每条都是二阶锥约束。Boyd 第 8 章把同一通道用于几何问题：分类的分离超平面是 LP，若要求最坏情形下的最小间隔则成为 SOCP；最小覆盖球以圆心与半径为变量、每个样本点一条范数约束，也是 SOCP（见例题 2）。

## 5. SDP 化：Schur 补与 LMI

SDP 的变量是矩阵而非标量，非线性以 LMI 的形式出现。把标量二次不等式升级为矩阵不等式的桥是 Schur 补：它把「二次型不超过仿射量」等价地写成「分块矩阵半正定」，从而把二次约束搬进矩阵空间。

!!! abstract "命题 5.1（Schur 补引理）"
    设 $A\in\mathbb{S}^n$ 正定、$\boldsymbol{x}\in\mathbb{R}^n$、$t\in\mathbb{R}$，则

    $$\boldsymbol{x}^TA^{-1}\boldsymbol{x}\le t\iff M=\begin{pmatrix}A & \boldsymbol{x}\\ \boldsymbol{x}^T & t\end{pmatrix}\succeq0.$$

??? note "证明"
    **要证**：二次不等式与分块 LMI 互为充要条件。

    **已知**：$A\succ0$ 保证 $A^{-1}$ 存在；对 $\boldsymbol{v}=(\boldsymbol{u},s)$ 有 $\boldsymbol{v}^TM\boldsymbol{v}=\boldsymbol{u}^TA\boldsymbol{u}+2s\boldsymbol{u}^T\boldsymbol{x}+ts^2$。

    **第一步（必要性）**：设 $M\succeq0$，取 $\boldsymbol{v}=s(-A^{-1}\boldsymbol{x},1)$，得 $\boldsymbol{v}^TM\boldsymbol{v}=s^2\big(t-\boldsymbol{x}^TA^{-1}\boldsymbol{x}\big)\ge0$，取 $s\neq0$ 即得 $t\ge\boldsymbol{x}^TA^{-1}\boldsymbol{x}$。

    **第二步（充分性）**：设 $t\ge\boldsymbol{x}^TA^{-1}\boldsymbol{x}$，令 $\boldsymbol{w}=\boldsymbol{u}+sA^{-1}\boldsymbol{x}$，代入展开并合并 $s\boldsymbol{w}^T\boldsymbol{x}$ 项（其系数恰好相消）得

    $$\boldsymbol{v}^TM\boldsymbol{v}=\boldsymbol{w}^TA\boldsymbol{w}+s^2\big(t-\boldsymbol{x}^TA^{-1}\boldsymbol{x}\big)\ge0,$$

    故 $M\succeq0$。$\square$

三个直接后果：命题 1.1 已把 $\|\boldsymbol{x}\|_2\le t$ 写成 LMI，命题 5.1 把更一般的二次型 $\boldsymbol{x}^TA^{-1}\boldsymbol{x}\le t$ 也纳进来；$\lambda_{\max}(X)\le t$ 等价于 $tI-X\succeq0$，故「最小化最大特征值」是 SDP；椭球 $\mathcal{E}(\boldsymbol{c},Q)=\{\boldsymbol{x}:(\boldsymbol{x}-\boldsymbol{c})^TQ^{-1}(\boldsymbol{x}-\boldsymbol{c})\le1\}$ 的覆盖与包含约束都能经命题 5.1 写成 LMI。Boyd 第 8 章的极小体积覆盖椭球正是以 $\log\det Q^{-1}$（凹函数，最大化它仍是凸问题）为目标、以 LMI 为约束的 maxdet 型 SDP。

建模时还要看 LMI 的阶数 $k$：变量数 $n$ 决定搜索空间的维数，$k$ 决定每步迭代的线性代数代价，故同一问题应选最小的矩阵块表示，避免把标量约束无谓地放大成矩阵块。

## 例题

### 例题 1（LP：切比雪夫直线拟合）

取三点 $(t_i,y_i)=(0,1),(1,2),(2,2)$，用直线 $y=a+bt$ 拟合，以 $\ell_\infty$ 范数衡量偏差。由命题 2.1 引入 $t\ge0$，得 LP

$$\min\ t\quad\text{s.t.}\quad -t\le a-1\le t,\quad -t\le a+b-2\le t,\quad -t\le a+2b-2\le t.$$

??? note "解答"
    **解的构造**：取 $a=\tfrac54$、$b=\tfrac12$、$t=\tfrac14$，三个残差为 $r=(\tfrac14,-\tfrac14,\tfrac14)$，均落在 $[-t,t]$ 内，故最优值不超过 $\tfrac14$。

    **下界**：记 $r_1=a-1$、$r_2=a+b-2$、$r_3=a+2b-2$，消去 $a,b$ 得与参数无关的恒等式 $r_1-2r_2+r_3=1$，于是

    $$1=r_1-2r_2+r_3\le|r_1|+2|r_2|+|r_3|\le4\max_i|r_i|,$$

    即 $\max_i|r_i|\ge\tfrac14$。

    **结论**：$t^*=\tfrac14$、$a^*=\tfrac54$、$b^*=\tfrac12$。系数 $(1,-2,1)$ 恰是该 LP 对偶问题的一个可行解，这种「用乘子造下界」的证书思想见[对偶理论](duality.md)。

### 例题 2（SOCP：最小覆盖圆）

三点 $\boldsymbol{p}_1=(1,0)$、$\boldsymbol{p}_2=(0,1)$、$\boldsymbol{p}_3=(-1,0)$，求覆盖它们的半径最小的圆。以圆心 $\boldsymbol{c}\in\mathbb{R}^2$ 与半径 $r$ 为变量，得

$$\min\ r\quad\text{s.t.}\quad\|\boldsymbol{c}-\boldsymbol{p}_i\|_2\le r,\ i=1,2,3.$$

每条约束都是「范数不超过仿射量」的二阶锥约束，故这是 SOCP，且无需任何辅助变量。

??? note "解答"
    $\boldsymbol{c}=(0,0)$、$r=1$ 可行（三点到原点的距离都是 $1$），故 $r^*\le1$；又 $\|\boldsymbol{p}_1-\boldsymbol{p}_3\|_2=2$，任何覆盖这两点的圆直径不小于 $2$，即 $r\ge1$。故 $r^*=1$、$\boldsymbol{c}^*=(0,0)$。

    若把约束改写成 $\|\boldsymbol{c}-\boldsymbol{p}_i\|_2^2\le r^2$，得到的是二次约束，不再属于 SOCP 语法；保持范数形式正是不做平方的理由——平方只在目标里出现时才是 QP 的红利。

    一般情形下约束条数随点数线性增长、每条锥的维数为 $d+1$（$d$ 为空间维数），这正是 SOCP 在定位类问题里受欢迎的原因：规模扩张只落在锥的条数上，而不落在非线性的阶数上。

## 习题

1. 把死区线性罚逼近 $\min\sum_{i=1}^m\varphi(r_i)$（$\varphi(u)=\max\{0,|u|-a\}$、$a>0$、$\boldsymbol{r}=A\boldsymbol{x}-\boldsymbol{b}$）写成 LP，并说明辅助变量的个数与维数。
2. 写出 lasso $\min\ \tfrac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\mu\|\boldsymbol{x}\|_1$ 的「二次目标 + 线性约束」形式，并解释它为何不满足[牛顿法](newton.md) 要求的二阶可微。
3. 设 $Q_1,Q_2\succ0$，中心同为 $\boldsymbol{c}$。证明 $\mathcal{E}(\boldsymbol{c},Q_1)\subseteq\mathcal{E}(\boldsymbol{c},Q_2)$ 当且仅当 $Q_1\preceq Q_2$，并说明该条件本身就是 LMI。

??? note "习题答案"
    **1.** $\min\ \boldsymbol{1}^T\boldsymbol{t}$ 受 $\boldsymbol{t}\succeq A\boldsymbol{x}-\boldsymbol{b}-a\boldsymbol{1}$、$\boldsymbol{t}\succeq-(A\boldsymbol{x}-\boldsymbol{b})-a\boldsymbol{1}$、$\boldsymbol{t}\succeq\boldsymbol{0}$ 约束；辅助变量 $\boldsymbol{t}\in\mathbb{R}^m$ 每个残差配一个分量，$a$ 只带来常数平移。

    **2.** $\min\ \tfrac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\mu\boldsymbol{1}^T\boldsymbol{t}$ 受 $-\boldsymbol{t}\preceq\boldsymbol{x}\preceq\boldsymbol{t}$ 约束；$\|\boldsymbol{x}\|_1$ 在 $x_i=0$ 处不可导，牛顿法需要的 Hessian 不存在，而辅助变量形式把非光滑点移进了线性约束。

    **3.** $\mathcal{E}(\boldsymbol{c},Q_1)$ 的点可写成 $\boldsymbol{c}+Q_1^{1/2}\boldsymbol{u}$（$\|\boldsymbol{u}\|_2\le1$）。令 $B=Q_1^{1/2}Q_2^{-1}Q_1^{1/2}$，包含关系等价于 $\boldsymbol{u}^TB\boldsymbol{u}\le1$ 对单位球内一切 $\boldsymbol{u}$ 成立，即 $\lambda_{\max}(B)\le1$，与 $Q_1\preceq Q_2$ 等价；而 $Q_2-Q_1\succeq0$ 本身就是关于 $(Q_1,Q_2)$ 的 LMI。

## 相关页面

- 先修：[凸集](convex-sets.md)、[凸函数](convex-functions.md)
- 后续：[最优性条件](optimality.md)、[对偶理论](duality.md)
- 算法：[梯度下降法](gradient-descent.md)、[牛顿法](newton.md)、[交替方向乘子法](admm.md)
- 相关：[机器学习与最优化](intro.md)、[最小二乘问题](../math/numerical-linear-algebra/least-squares.md)、[向量与矩阵范数](../math/numerical-linear-algebra/norms.md)

## 教材出处

教材：*Convex Optimization*（Stephen Boyd & Lieven Vandenberghe，Cambridge University Press，2004），第 6–8 章（Part II Applications），PDF p.303–468。

细目：范数逼近的 $\ell_\infty$ 与 $\ell_1$ 形式、罚函数逼近（含死区线性罚与 Huber 罚）见 6.1 节 PDF p.305–312；最小范数问题见 6.2 节 PDF p.316–319；鲁棒逼近的最坏情形分析见 6.4 节 PDF p.332–337；统计估计见第 7 章 PDF p.365–410；几何问题与极值体积椭球见第 8 章 PDF p.411–468。
