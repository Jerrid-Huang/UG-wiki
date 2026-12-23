# 凸优化建模：LP、QP、SOCP、SDP

建模的难点在「翻译」而不在「求解」：把一句「让残差尽量小」写成可解的标准形式，需要先用辅助变量把绝对值、最大值、欧氏长度、矩阵特征值这些非光滑对象搬进约束，再判断所得问题属于 LP、QP、SOCP、SDP 中的哪一族。本页先固定四族的语法，再按 LP→QP→SOCP→SDP 的顺序整理转换技巧，最后说明四族的包含关系并证明二阶锥到半正定锥的嵌入，用两个小例题演示建模过程与最优性论证。

!!! tip "前置与后续"
    前置：[凸集](convex-sets.md) 中的锥与分离定理、[凸函数](convex-functions.md) 中的复合保凸与上方图。后续：模型写定后判断「什么叫解」见[最优性条件](optimality.md)，解释乘子的含义见[对偶理论](duality.md)；求解细节见[梯度下降法](gradient-descent.md)、[牛顿法](newton.md) 与[交替方向乘子法](admm.md)，最小二乘的数值实现见[最小二乘问题](../numerical-linear-algebra/least-squares.md)。

## 1. 四族标准形式

四族不是并列而是逐级放宽：越靠后的族能表达的凸集越多，可用的求解结构也越少。先把每族的语法定死，后面的转换才有落点；本页对向量用 $\preceq$ 表示逐分量不等式，对对称矩阵用 $\preceq$ 表示半正定序（$\succ$ 表示正定，$\succeq$ 为反向关系）。

!!! abstract "定义 1.1（线性规划）"
    设 $\boldsymbol{c}\in\mathbb{R}^n$、$G\in\mathbb{R}^{m\times n}$、$\boldsymbol{h}\in\mathbb{R}^m$、$A\in\mathbb{R}^{p\times n}$、$\boldsymbol{b}\in\mathbb{R}^p$，称
    
    $$\min_{\boldsymbol{x}}\ \boldsymbol{c}^{\top}\boldsymbol{x}\quad\text{s.t.}\quad G\boldsymbol{x}\preceq\boldsymbol{h},\quad A\boldsymbol{x}=\boldsymbol{b}$$
    
    为**线性规划**（linear program，LP）。目标与约束全为仿射，可行域是多面体。

!!! abstract "定义 1.2（二次规划）"
    设 $P\in\mathbb{S}^n$ 半正定、$\boldsymbol{q}\in\mathbb{R}^n$，其中 $\mathbb{S}^n$ 为 $n$ 阶实对称矩阵集合，$G,\boldsymbol{h},A,\boldsymbol{b}$ 同定义 1.1，称
    
    $$\min_{\boldsymbol{x}}\ \tfrac12\boldsymbol{x}^{\top}P\boldsymbol{x}+\boldsymbol{q}^{\top}\boldsymbol{x}\quad\text{s.t.}\quad G\boldsymbol{x}\preceq\boldsymbol{h},\quad A\boldsymbol{x}=\boldsymbol{b}$$
    
    为**凸二次规划**（quadratic program，QP）。$P\succ0$ 时目标严格凸、最优解唯一；二次约束不在 QP 语法内，因为只有目标允许二次项。

!!! abstract "定义 1.3（二阶锥规划）"
    设 $A_i\in\mathbb{R}^{n_i\times n}$、$\boldsymbol{b}_i\in\mathbb{R}^{n_i}$、$\boldsymbol{c}_i\in\mathbb{R}^n$、$d_i\in\mathbb{R}$（$i=1,\dots,m$）、$\boldsymbol{f}\in\mathbb{R}^n$、$F\in\mathbb{R}^{p\times n}$、$\boldsymbol{g}\in\mathbb{R}^p$，称
    
    $$\min_{\boldsymbol{x}}\ \boldsymbol{f}^{\top}\boldsymbol{x}\quad\text{s.t.}\quad \|A_i\boldsymbol{x}+\boldsymbol{b}_i\|_2\le\boldsymbol{c}_i^{\top}\boldsymbol{x}+d_i,\ i=1,\dots,m,\quad F\boldsymbol{x}=\boldsymbol{g}$$
    
    为**二阶锥规划**（second-order cone program，SOCP）。每条不等式要求仿射点 $(A_i\boldsymbol{x}+\boldsymbol{b}_i,\ \boldsymbol{c}_i^{\top}\boldsymbol{x}+d_i)$ 落在二阶锥 $\mathcal{K}=\{(\boldsymbol{u},t)\mid\|\boldsymbol{u}\|_2\le t\}$ 内。

!!! abstract "定义 1.4（半正定规划）"
    设 $k\ge1$、$F_1,\dots,F_n,G\in\mathbb{S}^k$、$\boldsymbol{c}\in\mathbb{R}^n$，称
    
    $$\min_{\boldsymbol{x}}\ \boldsymbol{c}^{\top}\boldsymbol{x}\quad\text{s.t.}\quad x_1F_1+\cdots+x_nF_n\preceq G$$
    
    为**半正定规划**（semidefinite program，SDP），其中的矩阵不等式称为**线性矩阵不等式**（linear matrix inequality，LMI）。

## 2. LP 化：辅助变量与逐坐标界

把 $\min f$ 改成 $\min\tau$ 并补上 $\tau\ge f(\boldsymbol{x})$ 的仿射刻画，这一步称为**上方图技巧**：$\tau$ 是余量，仿射不等式要求余量盖住损失。绝对值与最大值恰好能被逐坐标的界覆盖，LP 化的内容就是这些界；这里 $\|\cdot\|_1$ 与 $\|\cdot\|_\infty$ 分别是向量的 $\ell_1$ 与 $\ell_\infty$ 范数。

!!! abstract "命题 2.1（$\ell_1$ 与 $\ell_\infty$ 逼近的线性规划表示）"
    设 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$、$\boldsymbol{r}(\boldsymbol{x})=A\boldsymbol{x}-\boldsymbol{b}$、$\boldsymbol{1}\in\mathbb{R}^m$ 为全 $1$ 向量，则
    
    $$\min_{\boldsymbol{x}}\ \|\boldsymbol{r}(\boldsymbol{x})\|_1=\min_{\boldsymbol{x},\boldsymbol{t}}\ \boldsymbol{1}^{\top}\boldsymbol{t}\quad\text{s.t.}\quad-\boldsymbol{t}\preceq A\boldsymbol{x}-\boldsymbol{b}\preceq\boldsymbol{t},$$
    
    $$\min_{\boldsymbol{x}}\ \|\boldsymbol{r}(\boldsymbol{x})\|_\infty=\min_{\boldsymbol{x},s}\ s\quad\text{s.t.}\quad-s\boldsymbol{1}\preceq A\boldsymbol{x}-\boldsymbol{b}\preceq s\boldsymbol{1}.$$
    
    右端分别是变量 $(\boldsymbol{x},\boldsymbol{t})\in\mathbb{R}^{n+m}$ 与 $(\boldsymbol{x},s)\in\mathbb{R}^{n+1}$ 的线性规划。

??? note "证明"
    **要证**：两式右端的线性规划与原范数逼近问题最优值相等。
    
    **已知**：$\|\boldsymbol{r}\|_1=\sum_{i=1}^m|r_i|$、$\|\boldsymbol{r}\|_\infty=\max_i|r_i|$，且极小可以先对辅助变量取、再对 $\boldsymbol{x}$ 取。
    
    **第一步（逐坐标界）**：$-\boldsymbol{t}\preceq\boldsymbol{r}\preceq\boldsymbol{t}$ 逐分量即 $-t_i\le r_i$ 与 $r_i\le t_i$，等价于 $|r_i|\le t_i$；对每个 $i$ 取 $t_i=|r_i|$ 时等号成立。同一论证对 $-s\boldsymbol{1}\preceq\boldsymbol{r}\preceq s\boldsymbol{1}$ 给出 $|r_i|\le s$，即 $s\ge\max_i|r_i|$。
    
    **第二步（$\ell_1$ 情形）**：任一可行 $(\boldsymbol{x},\boldsymbol{t})$ 满足 $\boldsymbol{1}^{\top}\boldsymbol{t}\ge\sum_i|r_i(\boldsymbol{x})|=\|\boldsymbol{r}(\boldsymbol{x})\|_1$；反过来取 $t_i=|r_i(\boldsymbol{x})|$ 可行且目标相等，故内层极小恰为 $\|\boldsymbol{r}(\boldsymbol{x})\|_1$，再对 $\boldsymbol{x}$ 取极小仍相等。
    
    **第三步（$\ell_\infty$ 情形）**：任一可行 $(\boldsymbol{x},s)$ 满足 $s\ge\max_i|r_i(\boldsymbol{x})|$，而 $s=\|\boldsymbol{r}(\boldsymbol{x})\|_\infty$ 可行，故内层极小等于 $\|\boldsymbol{r}(\boldsymbol{x})\|_\infty$，再对 $\boldsymbol{x}$ 取极小即得第二式。
    
    **结论**：两个范数逼近问题都有等价的 LP 表示，辅助变量把绝对值与最大值搬进了线性约束。$\square$

同一技巧覆盖死区线性罚 $\varphi(u)=\max\{0,|u|-a\}$（$a>0$）：其上方图是 $\{s\ge0,\ s\ge|u|-a\}$，仍是多面体，故罚函数逼近 $\min\sum_{i=1}^m\varphi(r_i)$ 仍是 LP；换成二次罚 $\varphi(u)=u^2$ 时上方图变成二次曲面，问题不再是 LP。把 $\boldsymbol{1}^{\top}\boldsymbol{t}$ 换成 $\boldsymbol{w}^{\top}\boldsymbol{t}$（$\boldsymbol{w}$ 的分量全为正）就得到加权 $\ell_1$ 逼近，权重只改数据，不改问题类型。

## 3. QP 化：平方留在目标里

平方在目标里很便宜（正好是 QP 的二次项），在约束里很贵（二次约束不在 QP 语法内）。所以 QP 化的纪律是：目标可以平方，约束保持线性。带 $\ell_1$ 正则的 **lasso**（$\ell_1$ 正则最小二乘）正是这样：损失是平方，非光滑的正则项用辅助变量搬进线性约束。

!!! abstract "命题 3.1（lasso 的二次规划表示）"
    设 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$、$\mu>0$、$\boldsymbol{1}\in\mathbb{R}^n$ 为全 $1$ 向量，则 lasso 问题
    
    $$\min_{\boldsymbol{x}}\ \tfrac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\mu\|\boldsymbol{x}\|_1$$
    
    等价于二次规划
    
    $$\min_{\boldsymbol{x},\boldsymbol{t}}\ \tfrac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2+\mu\boldsymbol{1}^{\top}\boldsymbol{t}\quad\text{s.t.}\quad-\boldsymbol{t}\preceq\boldsymbol{x}\preceq\boldsymbol{t},$$
    
    其中目标关于 $\boldsymbol{x}$ 的二次项矩阵为 $P=A^{\top}A\succeq0$，约束全为线性，故右端是凸 QP。

??? note "证明"
    **要证**：右端的 QP 与原 lasso 问题最优值相同，且右端符合定义 1.2 的 QP 语法。
    
    **已知**：$\|\boldsymbol{x}\|_1=\sum_{i=1}^n|x_i|$；$-\boldsymbol{t}\preceq\boldsymbol{x}\preceq\boldsymbol{t}$ 逐分量等价于 $|x_i|\le t_i$；以及展开式 $\tfrac12\|A\boldsymbol{x}-\boldsymbol{b}\|_2^2=\tfrac12\boldsymbol{x}^{\top}A^{\top}A\boldsymbol{x}-\boldsymbol{b}^{\top}A\boldsymbol{x}+\tfrac12\boldsymbol{b}^{\top}\boldsymbol{b}$。
    
    **第一步（内层消去辅助变量）**：固定 $\boldsymbol{x}$，约束只要求 $t_i\ge|x_i|$，而目标含 $\mu\boldsymbol{1}^{\top}\boldsymbol{t}$、$\mu>0$，故内层极小在 $t_i=|x_i|$ 处取得，值为 $\mu\|\boldsymbol{x}\|_1$。
    
    **第二步（识别 QP）**：右端问题中目标关于 $\boldsymbol{x}$ 的二次项矩阵为 $A^{\top}A\succeq0$，故目标凸；约束 $-\boldsymbol{t}\preceq\boldsymbol{x}\preceq\boldsymbol{t}$ 为线性约束，于是右端是定义 1.2 意义下的凸 QP。
    
    **结论**：两个问题最优值相同，lasso 经辅助变量化成了 QP。$\square$

## 4. SOCP 化：范数约束与最坏情形

约束里出现欧氏长度时不要平方：$\|\boldsymbol{u}\|_2\le t$ 本身就是二阶锥约束，而 $\|\boldsymbol{u}\|_2^2\le t^2$ 是二次约束。SOCP 化因此就是这条取舍——平方留给目标，范数留给约束；它在鲁棒建模里最关键，因为「不确定性有界」通常写成一个范数球。

!!! abstract "命题 4.1（范数球不确定性的最坏情形 $\ell_2$ 逼近）"
    设 $\rho\ge0$、$A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$，不确定性集 $\mathcal{U}=\{A+\Delta A:\|\Delta A\|_2\le\rho\}$，其中 $\|\cdot\|_2$ 对矩阵表示谱范数。则对每个 $\boldsymbol{x}\in\mathbb{R}^n$，
    
    $$\sup_{\Delta A\in\mathcal{U}}\|(A+\Delta A)\boldsymbol{x}-\boldsymbol{b}\|_2=\|A\boldsymbol{x}-\boldsymbol{b}\|_2+\rho\|\boldsymbol{x}\|_2,$$
    
    故鲁棒问题 $\min_{\boldsymbol{x}}\sup_{\Delta A\in\mathcal{U}}\|(A+\Delta A)\boldsymbol{x}-\boldsymbol{b}\|_2$ 等价于 $\min_{\boldsymbol{x}}\|A\boldsymbol{x}-\boldsymbol{b}\|_2+\rho\|\boldsymbol{x}\|_2$，后者可写成 SOCP。

??? note "证明"
    **要证**：对范数球型不确定性，最坏情形的逼近误差等于标称残差范数加上修正项 $\rho\|\boldsymbol{x}\|_2$。
    
    **已知**：谱范数满足 $\|\Delta A\boldsymbol{x}\|_2\le\|\Delta A\|_2\|\boldsymbol{x}\|_2$；对秩一矩阵 $\boldsymbol{a}\boldsymbol{b}^{\top}$ 有 $\|\boldsymbol{a}\boldsymbol{b}^{\top}\|_2=\|\boldsymbol{a}\|_2\|\boldsymbol{b}\|_2$；三角不等式。
    
    **第一步（上界）**：对任意 $\Delta A\in\mathcal{U}$，$\|(A+\Delta A)\boldsymbol{x}-\boldsymbol{b}\|_2\le\|A\boldsymbol{x}-\boldsymbol{b}\|_2+\|\Delta A\boldsymbol{x}\|_2\le\|A\boldsymbol{x}-\boldsymbol{b}\|_2+\rho\|\boldsymbol{x}\|_2$，故上确界不超过右端。
    
    **第二步（上界可达）**：记 $\boldsymbol{z}=A\boldsymbol{x}-\boldsymbol{b}$。当 $\boldsymbol{z}\neq\boldsymbol{0}$ 且 $\boldsymbol{x}\neq\boldsymbol{0}$ 时取 $\Delta A=\rho\,\boldsymbol{z}\boldsymbol{x}^{\top}/(\|\boldsymbol{z}\|_2\|\boldsymbol{x}\|_2)$，则 $\|\Delta A\|_2=\rho$，且 $\Delta A\boldsymbol{x}$ 与 $\boldsymbol{z}$ 同向、长度为 $\rho\|\boldsymbol{x}\|_2$，残差范数恰为 $\|\boldsymbol{z}\|_2+\rho\|\boldsymbol{x}\|_2$。
    
    **第三步（退化情形）**：$\boldsymbol{x}=\boldsymbol{0}$ 时 $\Delta A\boldsymbol{x}=\boldsymbol{0}$，两端同为 $\|\boldsymbol{b}\|_2$。$\boldsymbol{z}=\boldsymbol{0}$、$\boldsymbol{x}\neq\boldsymbol{0}$ 时，取任意单位向量 $\boldsymbol{u}$ 并令 $\Delta A=\rho\boldsymbol{u}\boldsymbol{x}^{\top}/\|\boldsymbol{x}\|_2$，则 $\|\Delta A\|_2=\rho$ 且 $\Delta A\boldsymbol{x}=\rho\|\boldsymbol{x}\|_2\boldsymbol{u}$，故上确界为 $\rho\|\boldsymbol{x}\|_2$，与右端相等。
    
    **结论**：最坏情形误差等于标称残差加 $\rho\|\boldsymbol{x}\|_2$，鲁棒问题因此可写成 SOCP。$\square$

剩下是机械改写：引入 $s_1,s_2\ge0$，把 $\min\ \|A\boldsymbol{x}-\boldsymbol{b}\|_2+\rho\|\boldsymbol{x}\|_2$ 写成 $\min\ s_1+s_2$ 受 $\|A\boldsymbol{x}-\boldsymbol{b}\|_2\le s_1$、$\rho\|\boldsymbol{x}\|_2\le s_2$ 约束，每条都是二阶锥约束；最小覆盖球也是同一形态的 SOCP。

## 5. SDP 化：Schur 补与 LMI

SDP 的约束不是逐分量的标量不等式，而是矩阵的 LMI。把标量二次不等式升级为矩阵不等式的桥是 **Schur 补**（Schur complement）：它把「二次型不超过仿射量」等价地写成「分块矩阵半正定」，从而把二次约束搬进矩阵空间。

!!! abstract "命题 5.1（Schur 补引理）"
    设 $A\in\mathbb{S}^n$ 正定、$\boldsymbol{x}\in\mathbb{R}^n$、$t\in\mathbb{R}$，则
    
    $$\boldsymbol{x}^{\top}A^{-1}\boldsymbol{x}\le t\iff \begin{pmatrix}A & \boldsymbol{x}\\ \boldsymbol{x}^{\top} & t\end{pmatrix}\succeq0.$$

??? note "证明"
    **要证**：二次不等式与分块 LMI 互为充要条件。
    
    **已知**：$A\succ0$ 保证 $A^{-1}$ 存在；对 $\boldsymbol{v}=(\boldsymbol{u},s)\in\mathbb{R}^{n+1}$ 有 $\boldsymbol{v}^{\top}M\boldsymbol{v}=\boldsymbol{u}^{\top}A\boldsymbol{u}+2s\boldsymbol{u}^{\top}\boldsymbol{x}+ts^2$，其中 $M$ 为上式的分块矩阵。
    
    **第一步（必要性）**：设 $M\succeq0$，取 $\boldsymbol{v}=s(-A^{-1}\boldsymbol{x},1)$，得 $\boldsymbol{v}^{\top}M\boldsymbol{v}=s^2(t-\boldsymbol{x}^{\top}A^{-1}\boldsymbol{x})\ge0$，取 $s\neq0$ 即得 $t\ge\boldsymbol{x}^{\top}A^{-1}\boldsymbol{x}$。
    
    **第二步（充分性）**：设 $t\ge\boldsymbol{x}^{\top}A^{-1}\boldsymbol{x}$，令 $\boldsymbol{w}=\boldsymbol{u}+sA^{-1}\boldsymbol{x}$，则 $\boldsymbol{w}^{\top}A\boldsymbol{w}=\boldsymbol{u}^{\top}A\boldsymbol{u}+2s\boldsymbol{u}^{\top}\boldsymbol{x}+s^2\boldsymbol{x}^{\top}A^{-1}\boldsymbol{x}$，于是
    
    $$\boldsymbol{v}^{\top}M\boldsymbol{v}=\boldsymbol{w}^{\top}A\boldsymbol{w}+s^2(t-\boldsymbol{x}^{\top}A^{-1}\boldsymbol{x})\ge0,$$
    
    故 $M\succeq0$。
    
    **结论**：$t\ge\boldsymbol{x}^{\top}A^{-1}\boldsymbol{x}$ 当且仅当 $M\succeq0$，二次约束由此化为 LMI。$\square$

记 $\lambda_{\max}(\cdot)$ 为对称矩阵的最大特征值。对 $X\in\mathbb{S}^n$，$\lambda_{\max}(X)\le t\iff tI-X\succeq0$，故「最小化最大特征值」是 SDP；同理，椭球 $\mathcal{E}(\boldsymbol{c},Q)=\{\boldsymbol{x}:(\boldsymbol{x}-\boldsymbol{c})^{\top}Q^{-1}(\boldsymbol{x}-\boldsymbol{c})\le1\}$（$Q\succ0$）的约束经命题 5.1 可写成 LMI。

## 6. 包含关系：二阶锥嵌入半正定锥

记 $\mathbb{S}^n_+=\{\boldsymbol{X}\in\mathbb{S}^n:\boldsymbol{X}\succeq0\}$ 为半正定锥。四族并非互不相交：取 $P=0$ 就是把 LP 读成 QP；QP 的二次目标可以引入辅助变量写成二阶锥约束；而 SOCP 的每条约束都是半正定约束的特例。于是

$$\text{LP}\subset\text{QP}\subset\text{SOCP}\subset\text{SDP}.$$

前两个包含只涉及语法与一次改写，最后一个包含要靠具体的嵌入。

!!! abstract "命题 6.1（二阶锥嵌入半正定锥）"
    对 $\boldsymbol{u}\in\mathbb{R}^n$、$t\in\mathbb{R}$，记
    
    $$M(\boldsymbol{u},t)=\begin{pmatrix}tI_n & \boldsymbol{u}\\ \boldsymbol{u}^{\top} & t\end{pmatrix},$$
    
    则 $t\ge\|\boldsymbol{u}\|_2$ 当且仅当 $M(\boldsymbol{u},t)\succeq0$。

??? note "证明"
    **要证**：$t\ge\|\boldsymbol{u}\|_2$ 与 $M(\boldsymbol{u},t)\succeq0$ 互为充要条件。
    
    **已知**：$M\succeq0$ 指对一切 $\boldsymbol{v}\in\mathbb{R}^{n+1}$ 有 $\boldsymbol{v}^{\top}M\boldsymbol{v}\ge0$。写 $\boldsymbol{v}=(\boldsymbol{w},s)$（$\boldsymbol{w}\in\mathbb{R}^n$、$s\in\mathbb{R}$），展开得
    
    $$\boldsymbol{v}^{\top}M\boldsymbol{v}=t\|\boldsymbol{w}\|_2^2+2s\,\boldsymbol{w}^{\top}\boldsymbol{u}+ts^2.$$
    
    **第一步（充分性）**：设 $t\ge\|\boldsymbol{u}\|_2$，则 $t\ge0$。由 Cauchy–Schwarz 不等式，$2s\,\boldsymbol{w}^{\top}\boldsymbol{u}\ge-2|s|\,\|\boldsymbol{w}\|_2\|\boldsymbol{u}\|_2\ge-2t|s|\,\|\boldsymbol{w}\|_2$，于是
    
    $$\boldsymbol{v}^{\top}M\boldsymbol{v}\ge t\big(\|\boldsymbol{w}\|_2-|s|\big)^2\ge0,$$
    
    故 $M(\boldsymbol{u},t)\succeq0$。
    
    **第二步（必要性）**：设 $M(\boldsymbol{u},t)\succeq0$。取 $\boldsymbol{v}=(\boldsymbol{0},1)$ 得 $t\ge0$；再取 $\boldsymbol{v}=(-\boldsymbol{u},\|\boldsymbol{u}\|_2)$，代入展开式得
    
    $$\boldsymbol{v}^{\top}M\boldsymbol{v}=2\|\boldsymbol{u}\|_2^2\big(t-\|\boldsymbol{u}\|_2\big)\ge0,$$
    
    故 $\boldsymbol{u}\neq\boldsymbol{0}$ 时 $t\ge\|\boldsymbol{u}\|_2$，$\boldsymbol{u}=\boldsymbol{0}$ 时由 $t\ge0$ 直接成立。
    
    **结论**：映射 $(\boldsymbol{u},t)\mapsto M(\boldsymbol{u},t)$ 给出二阶锥到半正定锥的嵌入，故 SOCP 的每条约束都能写成 LMI。$\square$

把 $(\boldsymbol{u},t)=(A_i\boldsymbol{x}+\boldsymbol{b}_i,\boldsymbol{c}_i^{\top}\boldsymbol{x}+d_i)$ 代入命题 6.1，即得 SOCP 约束的 LMI 形式，这就证明了 $\text{SOCP}\subset\text{SDP}$。反方向的转换一般不可行：SDP 能表达比二阶锥约束更一般的矩阵不等式，这正是四族按包含链排列的原因。

## 例题

!!! example "例 1（LP：切比雪夫直线拟合）"
    取三点 $(t_i,y_i)=(0,1),(1,2),(2,2)$，用直线 $y=a+bt$ 拟合，以 $\ell_\infty$ 范数衡量偏差。由命题 2.1 引入偏差上界 $\varepsilon\ge0$，得 LP
    
    $$\min_{a,b,\varepsilon}\ \varepsilon\quad\text{s.t.}\quad -\varepsilon\le a+bt_i-y_i\le\varepsilon,\quad i=1,2,3,\quad \varepsilon\ge0.$$
    
    ??? note "解答"
        **求解**：取 $a=\tfrac54$、$b=\tfrac12$、$\varepsilon=\tfrac14$，三个残差为 $r_1=\tfrac14$、$r_2=-\tfrac14$、$r_3=\tfrac14$，均落在 $[-\varepsilon,\varepsilon]$ 内，故最优值不超过 $\tfrac14$。
        
        **下界**：记 $r_i=a+bt_i-y_i$，消去 $a,b$ 得恒等式 $r_1-2r_2+r_3=1$，于是
        
        $$1=r_1-2r_2+r_3\le|r_1|+2|r_2|+|r_3|\le4\max_i|r_i|\le4\varepsilon,$$
        
        即 $\varepsilon\ge\tfrac14$。
        
        **结论**：$\varepsilon^*=\tfrac14$、$a^*=\tfrac54$、$b^*=\tfrac12$。把 $(1,-2,1)$ 除以 $4$ 得到的向量 $(1/4,-1/2,1/4)$ 是该 LP 对偶问题的一组可行解，给出同一个下界 $\tfrac14$；乘子造下界的思想见[对偶理论](duality.md)。

!!! example "例 2（SOCP：最小覆盖圆）"
    三点 $\boldsymbol{p}_1=(1,0)$、$\boldsymbol{p}_2=(0,1)$、$\boldsymbol{p}_3=(-1,0)$，求覆盖它们的半径最小的圆。以圆心 $\boldsymbol{c}\in\mathbb{R}^2$ 与半径 $r$ 为变量，得
    
    $$\min_{\boldsymbol{c},r}\ r\quad\text{s.t.}\quad\|\boldsymbol{c}-\boldsymbol{p}_i\|_2\le r,\ i=1,2,3.$$
    
    每条约束都是「范数不超过仿射量」的二阶锥约束，故这是 SOCP。
    
    ??? note "解答"
        **求解**：$\boldsymbol{c}=(0,0)$、$r=1$ 可行（三点到原点的距离都是 $1$），故 $r^*\le1$；又 $\|\boldsymbol{p}_1-\boldsymbol{p}_3\|_2=2$，任何覆盖这两点的圆直径不小于 $2$，即 $r\ge1$。故 $r^*=1$、$\boldsymbol{c}^*=(0,0)$。
        
        **语法**：若把约束改写成 $\|\boldsymbol{c}-\boldsymbol{p}_i\|_2^2\le r^2$，得到的是二次约束，不再属于 SOCP 语法；保持范数形式正是不做平方的理由。

## 习题

1. 设 $A\in\mathbb{R}^{m\times n}$、$\boldsymbol{b}\in\mathbb{R}^m$，把死区线性罚逼近 $\min\sum_{i=1}^m\varphi(r_i)$（$r_i=(A\boldsymbol{x}-\boldsymbol{b})_i$、$\varphi(u)=\max\{0,|u|-a\}$、$a>0$）写成 LP，并说明辅助变量的个数与维数。
2. 设 $Q_1,Q_2\succ0$、中心同为 $\boldsymbol{c}$，$\mathcal{E}(\boldsymbol{c},Q)$ 如第 5 节定义。证明 $\mathcal{E}(\boldsymbol{c},Q_1)\subseteq\mathcal{E}(\boldsymbol{c},Q_2)$ 当且仅当 $Q_1\preceq Q_2$，并说明该条件本身就是 LMI。

??? note "习题答案"
    **1.** $\min\ \boldsymbol{1}^{\top}\boldsymbol{t}$ 受 $\boldsymbol{t}\succeq A\boldsymbol{x}-\boldsymbol{b}-a\boldsymbol{1}$、$\boldsymbol{t}\succeq-(A\boldsymbol{x}-\boldsymbol{b})-a\boldsymbol{1}$、$\boldsymbol{t}\succeq\boldsymbol{0}$ 约束；辅助变量 $\boldsymbol{t}\in\mathbb{R}^m$ 每个残差配一个分量，$a$ 只带来常数平移。
    
    **2.** $\mathcal{E}(\boldsymbol{c},Q_1)$ 的点可写成 $\boldsymbol{c}+Q_1^{1/2}\boldsymbol{u}$（其中 $Q_1^{1/2}$ 为 $Q_1$ 的对称平方根，$\|\boldsymbol{u}\|_2\le1$）。令 $B=Q_1^{1/2}Q_2^{-1}Q_1^{1/2}$，包含关系等价于 $\boldsymbol{u}^{\top}B\boldsymbol{u}\le1$ 对单位球内一切 $\boldsymbol{u}$ 成立，即 $\lambda_{\max}(B)\le1$，它与 $Q_1\preceq Q_2$ 等价；而 $Q_2-Q_1\succeq0$ 本身就是关于 $(Q_1,Q_2)$ 的 LMI。

## 相关页面

- 先修：[凸集](convex-sets.md)、[凸函数](convex-functions.md)
- 后续：[最优性条件](optimality.md)、[对偶理论](duality.md)
- 算法：[梯度下降法](gradient-descent.md)、[牛顿法](newton.md)、[交替方向乘子法](admm.md)
- 相关：[机器学习与最优化](intro.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)
