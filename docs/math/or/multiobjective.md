# 多目标决策

实际决策中，一个方案往往要同时兼顾射程、耗油量与成本，或利润、质量与污染等相互冲突的指标。多目标决策不把这些指标简单压成一个数，而是先刻画「不存在全面更优方案」的非劣解，再借助权重、距离或对话在非劣解中挑选。本页依次给出非劣解与理想点、化多为少的评价函数、分层序列法、改变权系数法，以及多目标线性规划的逐步法（STEM）与妥协约束法。

!!! tip "前置与后续"
    前置：[线性规划](linear-programming.md) 的可行域与单纯形法、向量与范数；对照[目标规划](goal-programming.md) 的优先因子。后续：[非线性规划](nonlinear-programming.md) 的最优性条件、[决策分析](decision-analysis.md) 的偏好与效用；交叉页见[最优化](../opt/index.md)，目录见[运筹学](index.md)。

## 1. 多目标问题与非劣解

多目标问题中每个可行解对应一个目标向量，单目标的大小关系在这里变成向量间的半序；本节先固定记号，区分非劣、弱非劣与最优。

设可行域为 $R$，有 $m$ 个目标 $f_1(\boldsymbol x),\dots,f_m(\boldsymbol x)$，均要求越大越好；某目标越小越好时，将其取负后统一处理。记 $\boldsymbol F(\boldsymbol x)=(f_1(\boldsymbol x),\dots,f_m(\boldsymbol x))^{\mathrm T}$，向量目标问题记为 $V-\max_{\boldsymbol x\in R}\boldsymbol F(\boldsymbol x)$。

!!! abstract "定义 1.1（非劣解与最优解）"
    对 $\boldsymbol x_0\in R$，若存在 $\boldsymbol x\in R$ 使 $\boldsymbol F(\boldsymbol x)\ge\boldsymbol F(\boldsymbol x_0)$ 且 $\boldsymbol F(\boldsymbol x)\ne\boldsymbol F(\boldsymbol x_0)$（逐分量比较），称 $\boldsymbol x$ 优于 $\boldsymbol x_0$，$\boldsymbol x_0$ 被 $\boldsymbol x$ 支配，被支配的可行解也称**劣解**。若不存在这样的 $\boldsymbol x$，称 $\boldsymbol x_0$ 为**非劣解**（有效解，non-dominated solution）；若对一切 $\boldsymbol x\in R$ 都有 $\boldsymbol F(\boldsymbol x)\le\boldsymbol F(\boldsymbol x_0)$，称 $\boldsymbol x_0$ 为**最优解**；若不存在 $\boldsymbol x\in R$ 使 $\boldsymbol F(\boldsymbol x)>\boldsymbol F(\boldsymbol x_0)$ 逐分量严格成立，称 $\boldsymbol x_0$ 为**弱非劣解**。

非劣解也称 Pareto 解；弱非劣解只排除在所有目标上都严格更差的解。

目标空间中对应的点分别称为非劣点（有效点）与最优点；单目标时二者重合，多目标时必须区分。

!!! abstract "定义 1.2（理想点）"
    记 $f_i^0=\max_{\boldsymbol x\in R}f_i(\boldsymbol x)$，$\boldsymbol F^0=(f_1^0,\dots,f_m^0)^{\mathrm T}$ 称为**理想点**（ideal point）。它是各目标单独最优时的目标值组合，通常不可达，只作衡量接近程度的参照。

!!! abstract "定理 1.1（最优解必为非劣解）"
    若 $\boldsymbol x_0$ 为 $R$ 中的最优解，则 $\boldsymbol x_0$ 必为非劣解；反之不一定成立。

??? note "证明"
    **要证**：最优解必为非劣解，但非劣解不一定是最优解。
    
    **已知**：$\boldsymbol x_0$ 最优，即对任意 $\boldsymbol x\in R$ 都有 $\boldsymbol F(\boldsymbol x)\le\boldsymbol F(\boldsymbol x_0)$。
    
    **第一步（反设）**：若存在 $\boldsymbol x\in R$ 优于 $\boldsymbol x_0$，则 $\boldsymbol F(\boldsymbol x)\ge\boldsymbol F(\boldsymbol x_0)$ 且至少一个分量严格大于，与已知矛盾；故 $\boldsymbol x_0$ 非劣。
    
    **第二步（反例说明反之不然）**：取 $f_1(x)=x$、$f_2(x)=1-x$、$R=[0,1]$，两目标都要求最大。对任意 $x\in[0,1]$，没有可行解能逐分量不小于它且至少一个分量严格更大，故全部可行解都是非劣解；但 $f_1$ 在 $x=1$ 最大、$f_2$ 在 $x=0$ 最大，没有共同最优解，例如 $x_0=1/2$ 非劣但非最优。
    
    **结论**：最优解必为非劣解，非劣解集一般严格大于最优解集；单目标时二者一致。$\square$

## 2. 化多为少（一）：主要目标法与加权和类方法

直接处理向量目标较困难，常用办法是把它化为一个或几个标量优化问题。不同化法反映不同的得失权衡；本节先给主要目标法、加权和及其两目标变体。

**主要目标法**：选一个目标（如 $f_1$）要求它最大，其余目标只须落在规格区间 $f_i'\le f_i(\boldsymbol x)\le f_i''$（$i=2,\dots,m$）内；令 $R'$ 为 $R$ 中满足该规格的点集，原问题化为 $\max_{\boldsymbol x\in R'}f_1(\boldsymbol x)$。规格过紧可能使 $R'$ 为空，宜先放宽再收紧。

当某目标的上下限取无穷时，该限制成为单边约束。

主要目标法只利用其余目标的合格/不合格信息，不表达目标间的交换率；它适合有明确硬性标准的工程选型，偏好权衡宜改用加权、距离或对话式方法。

**线性加权和法**：取权系数 $\lambda_i\ge0$（不全为零），构造

$$U(\boldsymbol x)=\sum_{i=1}^{m}\lambda_i f_i(\boldsymbol x),$$

解 $\max_{\boldsymbol x\in R}U(\boldsymbol x)$。各目标应先统一量纲或无量纲化，否则数值大的目标会主导结果；权系数体现目标间的相对重要性与可接受的交换率。若 $f_i^0>0$，也可取 $\lambda_i=1/f_i^0$ 作归一化（$\lambda$ 法）。

**$\alpha$ 法（两目标）**：设 $f_1$ 要求最小、$f_2$ 要求最大，$\boldsymbol x^{(1)},\boldsymbol x^{(2)}$ 分别为 $f_1,f_2$ 的单目标最优解，取

$$\alpha_1=\frac{f_2(\boldsymbol x^{(2)})-f_2(\boldsymbol x^{(1)})}{[f_1(\boldsymbol x^{(2)})-f_1(\boldsymbol x^{(1)})]+[f_2(\boldsymbol x^{(2)})-f_2(\boldsymbol x^{(1)})]},\qquad \alpha_2=1-\alpha_1,$$

再解 $\max_{\boldsymbol x\in R}[-\alpha_1 f_1(\boldsymbol x)+\alpha_2 f_2(\boldsymbol x)]$。在 $(f_1,f_2)$ 平面上，等值线斜率 $\alpha_1/\alpha_2$ 等于连接 $\boldsymbol F(\boldsymbol x^{(1)})$ 与 $\boldsymbol F(\boldsymbol x^{(2)})$ 的直线斜率，相当于把等值线移到可行目标集最外侧。

**平方和加权法**：若给定各目标的希望值 $f_i^{\mathrm d}$，取

$$U(\boldsymbol x)=\sum_{i=1}^{m}\lambda_i[f_i(\boldsymbol x)-f_i^{\mathrm d}]^2,\qquad \min_{\boldsymbol x\in R}U(\boldsymbol x),$$

其中 $\lambda_i\ge0$ 表示偏差惩罚权重。平方使正负偏差同等对待；与目标规划不同，它不引入偏差变量，而是把希望值当作贴近中心。

## 3. 化多为少（二）：理想点、乘除法与功效系数

理想点 $\boldsymbol F^0$ 一般不可达，于是可用目标向量到它的距离、目标值之比或各目标的评分构造标量评价函数。

**理想点法**：对 $1\le p<\infty$，定义

$$L_p(\boldsymbol x)=\left[\sum_{i=1}^{m}(f_i^0-f_i(\boldsymbol x))^p\right]^{1/p},$$

并约定 $L_\infty(\boldsymbol x)=\max_{1\le i\le m}(f_i^0-f_i(\boldsymbol x))$，求 $\min_{\boldsymbol x\in R}L_p(\boldsymbol x)$。$p=1$ 为缺口之和，$p=2$ 为目标空间中的欧氏距离，$p$ 越大越看重最大缺口；对有限 $p$，若 $\boldsymbol x'$ 优于 $\boldsymbol x$，则每个缺口不增且至少一个严格减，故 $L_p(\boldsymbol x')<L_p(\boldsymbol x)$，因此最优解必为非劣解。$p=\infty$ 时最优解不一定非劣，需另按非劣性筛选。

**乘除法**：设前 $k$ 个目标要求最小、后 $m-k$ 个目标要求最大（$1\le k\le m-1$），且目标都取正值，取

$$U(\boldsymbol x)=\frac{f_1(\boldsymbol x)\cdots f_k(\boldsymbol x)}{f_{k+1}(\boldsymbol x)\cdots f_m(\boldsymbol x)}\longrightarrow\min.$$

分子中任一目标下降或分母中任一目标上升都会使 $U$ 减小，故同时照顾两类目标；使用前应检查正性并作比例缩放。

**功效系数法**：对每个目标给评分 $d_i\in[0,1]$（$1$ 最满意、$0$ 最差），$d_i=F_i(f_i(\boldsymbol x))$ 称为功效函数；$F_i$ 按偏好取单调增（越大越好）、单调减（越小越好）或单峰（适中最好）。得 $d_1,\dots,d_m$ 后用几何平均

$$D(\boldsymbol x)=\left(\prod_{i=1}^{m}d_i(\boldsymbol x)\right)^{1/m}$$

作为评价函数，取 $\max_{\boldsymbol x\in R}D(\boldsymbol x)$。任一 $d_i=0$ 即 $D=0$，体现一票否决；几何平均比算术平均更强调各目标的均衡改善。

直线、折线或指数曲线均可构造 $F_i$，只需把可接受区间映到 $[0,1]$；$D=1$ 当且仅当各目标都达到最满意值。

## 4. 分层序列法

若目标的重要程度可以严格排出 $f_1\succ f_2\succ\cdots\succ f_m$，可逐层在最优点集中求下一个目标的最优，而不必给不同量纲的目标加权。先对 $f_1$ 求最优并保留全部最优解，记 $R_0$；再在 $R_0$ 内对 $f_2$ 求最优，保留全部最优解记 $R_1$；依此类推：

$$R_0=\{\boldsymbol x\in R:\ f_1(\boldsymbol x)=\max_{\boldsymbol u\in R}f_1(\boldsymbol u)\},$$

$$R_k=\{\boldsymbol x\in R_{k-1}:\ f_{k+1}(\boldsymbol x)=\max_{\boldsymbol u\in R_{k-1}}f_{k+1}(\boldsymbol u)\},\qquad k=1,\dots,m-1.$$

最终 $R_{m-1}$ 中任一点都是按该重要次序的序列最优解。方法能继续的前提是各层最优集非空；若某层最优集为单点，后面的目标没有选择余地，分层序列退化为一次确定。

若 $R$ 紧致且各 $f_i$ 连续，每层最大值都能达到，可保证各层最优集非空，但不能保证其不是单点。

若优先序不严格，或只能给出区间偏好，则不能直接套用分层序列法。

每层必须保留全部最优解，否则等于提前替决策者做了后续选择。按严格优先序得到的任一序列最优解必为非劣解，但非劣解未必满足该优先序，且该方法可能排除其他非劣解。它与目标规划的优先因子思想相通，区别在前一层要求严格最优、没有偏差变量带来的弹性。

## 5. 直接求非劣解：改变权系数法

前面的化多为少方法最终给出一个解或一组按规则选出的解；若决策者希望先列出非劣备选，再用未写进模型的偏好挑选，就要直接求非劣解集。从非劣解中最终选出的方案称为**选好解**。

对加权和 $U(\boldsymbol x)=\sum_{i=1}^{m}\lambda_i f_i(\boldsymbol x)$：$\lambda_i\ge0$ 不全为零时，任一最优解都是弱非劣解；所有 $\lambda_i>0$ 时，最优解必为非劣解（不需凸性）。反之，若 $R$ 为凸集且各 $f_i$ 为凹函数（线性多目标问题即属此类），每个非劣解都可由某组非负权产生；一般非凸情形下，有些非劣解不是任何非负权加权和的最优解，称为非支撑非劣解。

实际计算可先求各单目标最优解，再扫描权重（两目标时令 $\lambda_2=1-\lambda_1\in[0,1]$），记录并去重每次最优解。加权和只能得到支撑非劣解，非凸问题中不能走遍全部非劣解。

对分段最优解，可按有效约束分段求出对应的权重区间。

## 6. 多目标线性规划的解法：STEM 与妥协约束法

当目标函数与约束都是线性时，问题写成

$$V-\max_{\boldsymbol x\in R}\boldsymbol C\boldsymbol x,\qquad R=\{\boldsymbol x:\boldsymbol A\boldsymbol x\le b,\ \boldsymbol x\ge0\},$$

其中 $\boldsymbol A,\boldsymbol C$ 分别为 $m\times n$、$k\times n$ 矩阵，第 $j$ 行 $\boldsymbol c^j$ 对应目标 $\boldsymbol c^j\boldsymbol x$。下面两种方法均通过求解标量线性规划迭代得到折中方案。

**逐步法（STEM）**：每轮解一个标量线性规划并把结果交给决策者评价，满意则停止，否则按意见调整后重解。

1. **求理想值**：分别解 $k$ 个单目标问题 $\max_{\boldsymbol x\in R}\boldsymbol c^j\boldsymbol x$，得 $\boldsymbol x^{(j)}$ 与 $M_j=\boldsymbol c^j\boldsymbol x^{(j)}$；令 $m_j=\min_{1\le i\le k}\boldsymbol c^j\boldsymbol x^{(i)}$。

2. **计算权系数**：取

$$ \alpha_j=\frac{M_j-m_j}{|M_j|}\frac{1}{\|\boldsymbol c^j\|},\qquad \pi_j=\frac{\alpha_j}{\sum_{l=1}^{k}\alpha_l},\quad j=1,\dots,k, $$

其中 $\|\boldsymbol c^j\|=\sqrt{\sum_{i=1}^{n}(c_i^j)^2}$，并假定 $M_j\ne0$。

$\alpha_j$ 综合目标 $j$ 的跨度与目标函数范数，$\pi_j$ 是归一化后的权系数。

3. **求第一轮解**：解极小极大线性规划

$$ \min\ \theta\quad\text{s.t.}\quad \theta\ge\pi_i(M_i-\boldsymbol c^i\boldsymbol x)\ (i=1,\dots,k),\quad \boldsymbol x\in R,\ \theta\ge0. $$

记解为 $\bar{\boldsymbol x}$ 并计算其目标值；$\theta$ 是最大加权缺口，压小它即让各目标尽量接近理想值。

4. **对话与调整**：满意则停止；否则选一个可放宽的目标 $j$，允许它比当前解差 $\Delta_j>0$，置 $\pi_j=0$，并加入约束 $\boldsymbol c^j\boldsymbol x\ge\boldsymbol c^j\bar{\boldsymbol x}-\Delta_j$、$\boldsymbol c^i\boldsymbol x\ge\boldsymbol c^i\bar{\boldsymbol x}$（$i\ne j$），重解同一极小极大问题。

STEM 每轮解至少为弱非劣解（各目标同时严格改进会使最大加权缺口下降），非劣性需按定义核验；它适用于目标、约束线性且可求各单目标最优值的问题，解依赖决策者的放宽量与满意判断。

**妥协约束法（两目标）**：分别解 $\max_{\boldsymbol x\in R}\boldsymbol c^1\boldsymbol x$ 与 $\max_{\boldsymbol x\in R}\boldsymbol c^2\boldsymbol x$，得理想值 $M_1,M_2$ 及最优解 $\boldsymbol x^{(1)},\boldsymbol x^{(2)}$。若 $\boldsymbol x^{(1)}$ 同时使第二目标最优（或 $\boldsymbol x^{(2)}$ 同时使第一目标最优），已有共同最优解，停止；否则取 $w_1,w_2>0$、$w_1+w_2=1$，令超目标 $z=w_1\boldsymbol c^1\boldsymbol x+w_2\boldsymbol c^2\boldsymbol x$ 和妥协约束

$$ R^1:\ w_1(\boldsymbol c^1\boldsymbol x-M_1)-w_2(\boldsymbol c^2\boldsymbol x-M_2)=0,\quad \boldsymbol x\in R. $$

在 $R^1$ 上解 $\max z$（或 $\max\boldsymbol c^1\boldsymbol x$、$\max\boldsymbol c^2\boldsymbol x$，三者等价）得妥协解，即两目标按权重分担让步（加权缺口相等）。妥协解未必非劣，需按定义核验；方法仅适用于两目标、目标与约束线性的情形，结果依赖 $w_1,w_2$ 与决策判断。

两种方法都把决策者纳入迭代：STEM 用加权缺口逐轮修正，妥协约束法用权重直接规定让步方式。

## 例题

!!! example "例 3.1（理想点法：计算）"
    设 $f_1(\boldsymbol x)=-3x_1+2x_2$、$f_2(\boldsymbol x)=4x_1+3x_2$ 都要求最大，可行域为 $2x_1+3x_2\le18$、$2x_1+x_2\le10$、$x_1,x_2\ge0$。用 $p=2$ 的理想点法求解，并求理想点。

??? note "解答"
    **求解**：先求单目标最优与理想点，再在可行域上极小化 $L_2$。
    
    单目标最优：$f_1$ 在 $\boldsymbol x^{(1)}=(0,6)$ 取 $f_1^0=12$，$f_2$ 在 $\boldsymbol x^{(2)}=(3,4)$ 取 $f_2^0=24$。理想点 $\boldsymbol F^0=(12,24)$；两个最优解不同，无共同最优解。
    
    极小化 $L_2$ 等价于极小化 $D(\boldsymbol x)=[f_1(\boldsymbol x)-12]^2+[f_2(\boldsymbol x)-24]^2$。方程 $f_1=12$、$f_2=24$ 的解 $(12/17,120/17)\approx(0.706,7.059)$ 不满足 $2x_1+3x_2\le18$，故最优点在可行域边界上。令 $2x_1+3x_2=18$，即 $x_2=6-\frac{2}{3}x_1$，则
    
    $$f_1=12-\frac{13}{3}x_1,\qquad f_2=18+2x_1,\qquad D(x_1)=\left(\frac{13}{3}x_1\right)^2+(2x_1-6)^2.$$
    
    求导得 $D'(x_1)=\frac{410}{9}x_1-24$，令其为零得 $x_1=\frac{108}{205}\approx0.5268$，于是 $x_2=\frac{1158}{205}\approx5.6488$。该点满足 $x_1,x_2\ge0$ 且 $2x_1+x_2\approx6.70<10$，在可行边界线段内。代入得
    
    $$\boldsymbol x^*\approx(0.5268,5.6488),\qquad f_1^*\approx9.717,\qquad f_2^*\approx19.054,\qquad L_2(\boldsymbol x^*)\approx5.45.$$
    
    在另一条边界 $2x_1+x_2=10$ 上，$D$ 的驻点为 $x_1=68/53<3$，在可行段 $[3,5]$ 上 $D$ 递增，最小值在端点 $(3,4)$，此时 $L_2=13$；检查其余顶点与边界也均大于上述值。因此该点为 $p=2$ 的理想点解，且它是非劣解。

!!! example "例 5.1（改变权系数法：非劣解集）"
    设 $f_1(x)=2x-x^2$、$f_2(x)=x$，$R=[0,2]$，求 $V-\max_{x\in R}\boldsymbol F(x)$ 的非劣解集，并说明如何用线性加权和遍历它。

??? note "解答"
    **求解**：先判别非劣解，再用加权和扫描权重。
    
    单目标最优：$f_1$ 在 $x=1$ 取最大值 $1$，$f_2$ 在 $x=2$ 取最大值 $2$，二者不同，无共同最优解。
    
    当 $x\in[0,1)$ 时，取 $x'=1$ 有 $f_1(x')>f_1(x)$ 且 $f_2(x')>f_2(x)$，故 $x$ 为劣解；当 $x\in[1,2]$ 时，$f_1$ 严格下降而 $f_2$ 严格上升，没有可行解优于 $x$。所以非劣解集为 $[1,2]$。
    
    作加权和
    
    $$U(x)=\lambda(2x-x^2)+(1-\lambda)x,\qquad 0\le\lambda\le1,$$
    
    其导数 $U'(x)=\lambda(2-2x)+(1-\lambda)=1+\lambda-2\lambda x$。当 $\lambda>0$ 时驻点为
    
    $$x=\frac{1+\lambda}{2\lambda}.$$
    
    对 $\lambda\in[1/3,1]$，$1\le x\le2$ 为凹二次函数的驻点；$\lambda=1/3$ 得 $x=2$，$\lambda=1$ 得 $x=1$，连续跑遍 $[1,2]$（给定 $x$ 取 $\lambda=1/(2x-1)$）。对 $\lambda\in[0,1/3]$，导数在 $[0,2]$ 上非负，最大值在 $x=2$。故只有 $\lambda\in[1/3,1]$ 产生新的非劣解，权系数变化的有效区间正是 $[1/3,1]$。

!!! example "例 6.1（妥协约束法：计算）"
    求多目标线性规划 $\max z_1=3x_1+x_2$、$\max z_2=x_1+2x_2$，约束为 $x_1+x_2\le7$、$x_1\le5$、$x_2\le5$、$x_1,x_2\ge0$，取 $w_1=w_2=\frac12$ 用妥协约束法求解。

??? note "解答"
    **求解**：先求两目标单独最优，再在等加权缺口约束上优化。
    
    分别解单目标得：$\max z_1$ 在 $\boldsymbol x^{(1)}=(5,2)$ 取 $M_1=17$，$\max z_2$ 在 $\boldsymbol x^{(2)}=(2,5)$ 取 $M_2=12$。$\boldsymbol x^{(1)}$ 处 $z_2=9<12$，故继续。超目标为
    
    $$z=\tfrac12(3x_1+x_2)+\tfrac12(x_1+2x_2)=2x_1+1.5x_2.$$
    
    妥协约束为 $\tfrac12(z_1-17)-\tfrac12(z_2-12)=0$，即 $2x_1-x_2=5$。与可行约束联立得 $x_2=2x_1-5$、$x_1\in[2.5,4]$；线上 $z=5x_1-7.5$ 递增，取 $x_1=4$、$x_2=3$。故妥协解 $(4,3)$，$z_1=15$、$z_2=10$，各比理想值少 $2$。

## 习题

1. 某两目标最大化问题有可行解对应的目标值 $A=(4,2)$、$B=(3,5)$、$C=(2,1)$、$D=(5,1)$、$E=(1,4)$、$G=(3,6)$。指出哪些是劣解、哪些是非劣解，并判断是否存在最优解。
2. 设 $f_1(x)=x$、$f_2(x)=1-x^2$，$0\le x\le1$，两目标都要求最大。求非劣解集；对加权和 $U=\lambda f_1+(1-\lambda)f_2$（$0\le\lambda\le1$），求能产生各非劣解的 $\lambda$ 范围。
3. 用妥协约束法求多目标线性规划：$\max z_1=2x_1+x_2$，$\max z_2=x_1+2x_2$，约束 $x_1+x_2\le6$、$x_1\le4$、$x_2\le4$、$x_1,x_2\ge0$，取 $w_1=w_2=\frac12$。

??? note "习题答案"
    **1.** $C$ 被 $A$、$B$、$D$、$G$ 中的点支配（例如 $A\ge C$），$B$ 被 $G$ 支配，$E$ 被 $G$ 支配；剩余 $A=(4,2)$、$D=(5,1)$、$G=(3,6)$ 互不支配，均为非劣解。$f_1$ 的最大值为 $5$（在 $D$），$f_2$ 的最大值为 $6$（在 $G$），没有同一目标值同时达到两最大值，故无最优解。
    
    **2.** 单目标最优分别在 $x=1$（$f_1=1$）与 $x=0$（$f_2=1$），无共同最优解；$[0,1]$ 上 $f_1$ 增、$f_2$ 减，互不支配，故非劣解集为 $[0,1]$。$U'=\lambda-2(1-\lambda)x$；$0\le\lambda<1$ 时驻点 $x=\lambda/[2(1-\lambda)]$。$0\le\lambda\le2/3$ 时 $x\in[0,1]$ 且随 $\lambda$ 单调增，跑遍非劣解集；$2/3<\lambda\le1$ 时最大点为 $x=1$。给定 $x\in[0,1]$ 可取 $\lambda=2x/(1+2x)$。
    
    **3.** 分别单目标求解得 $\boldsymbol x^{(1)}=(4,2)$、$M_1=10$，$\boldsymbol x^{(2)}=(2,4)$、$M_2=10$。超目标 $z=\frac12(z_1+z_2)=\frac32(x_1+x_2)$；妥协约束 $\frac12(z_1-10)-\frac12(z_2-10)=0$ 即 $z_1=z_2$，即 $x_1=x_2$。联立可行约束得 $0\le x_1\le3$；线上 $z=3x_1$，故取 $x_1=x_2=3$，妥协解 $(3,3)$，$z_1=z_2=9$。

## 相关页面

- [线性规划](linear-programming.md)：可行域、单纯形法与灵敏度分析。
- [目标规划](goal-programming.md)：优先因子与偏差变量。
- [决策分析](decision-analysis.md)：偏好、效用与层次分析法。
- [非线性规划](nonlinear-programming.md)：约束优化的最优性条件。
- [运筹学](index.md)：本区目录与阅读顺序。
