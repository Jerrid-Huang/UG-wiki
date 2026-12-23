# 无约束优化方法

无约束问题 $\min_{X\in\mathbb R^n}f(X)$ 没有可行域，求解几乎全靠迭代：从初始点出发，沿下降方向走一步，再重新选方向。本页先给出下降迭代的记号与停止判据，再说明一维搜索、最速下降法（steepest descent）、Newton 法、共轭梯度法（conjugate gradient）与 DFP 变尺度法（variable metric method）的初始化、迭代规则、终止性和特殊情形。结论是各算法的方向、步长与收敛性边界。

!!! tip "前置与后续"
    前置：[非线性规划](nonlinear-programming.md) 的无约束最优性条件与[最优性条件](../opt/optimality.md)；[线性规划](linear-programming.md) 作为背景。后续：[二次规划与可行方向法](quadratic-programming.md)；更一般的理论见[最优化](../opt/index.md)。本区目录见[运筹学](index.md)。

## 1. 记号与下降迭代框架

记 $X^{(k)}$ 为第 $k$ 个迭代点，$f_k=f(X^{(k)})$，$g_k=\nabla f(X^{(k)})$，$H_k=\nabla^2 f(X^{(k)})$；搜索方向 $P^{(k)}$、步长 $\lambda_k>0$ 由下面的框架产生。本节定出下降方向、迭代格式、收敛阶与停止判据。

!!! abstract "定义 1.1（下降方向）"
    设 $f$ 在 $X$ 处可微。若 $\nabla f(X)^{\mathrm T}P<0$，则称 $P$ 为 $f$ 在 $X$ 处的下降方向。

迭代取

$$
X^{(k+1)}=X^{(k)}+\lambda_kP^{(k)},\qquad g_k^{\mathrm T}P^{(k)}<0.
$$

若作精确一维搜索，$\lambda_k=\arg\min_{\lambda\ge0}f(X^{(k)}+\lambda P^{(k)})$；不用精确搜索时，取使 $f(X^{(k+1)})<f(X^{(k)})$ 的可接受步长即可。由于 $X^*$ 未知，停止判据使用 $\|X^{(k+1)}-X^{(k)}\|<\varepsilon_1$、$|f_{k+1}-f_k|<\varepsilon_2$ 或 $\|g_k\|<\varepsilon_3$；目标值与变量尺度未知时，梯度准则通常更可靠。

!!! abstract "定义 1.2（收敛阶）"
    设 $X^{(k)}\to X^*$。若存在 $k_0$、$\beta>0$ 与 $\alpha\ge1$，使 $k\ge k_0$ 时 $\|X^{(k+1)}-X^*\|\le\beta\|X^{(k)}-X^*\|^\alpha$，则称点列 $\alpha$ 阶收敛。$\alpha=2$ 为二阶收敛，$1<\alpha<2$ 为超线性收敛，$\alpha=1$ 且 $\beta<1$ 为线性收敛。

## 2. 一维搜索：区间、初始化与停止

方向选定后要定步长，即解 $\min_{\lambda\ge0}f(X^{(k)}+\lambda P^{(k)})$。本节给出单峰区间上的比较规则、Fibonacci 法与 0.618 法的初始试点、迭代和停止条件。

!!! abstract "定义 2.1（单峰函数与区间缩减）"
    设 $f$ 在 $[a,b]$ 上有唯一极小点 $t^*$，在 $[a,t^*]$ 上严格递减、在 $[t^*,b]$ 上严格递增，则称 $f$ 为下单峰函数。对任意 $a\le t_1<t_2\le b$：若 $f(t_1)<f(t_2)$，则 $t^*\in[a,t_2]$；若 $f(t_1)\ge f(t_2)$，则 $t^*\in[t_1,b]$。该规则要求 $f$ 在搜索区间上单峰，否则可能删去真正的极小点。

!!! abstract "定义 2.2（Fibonacci 数与试点）"
    数列由 $F_0=F_1=1$、$F_n=F_{n-1}+F_{n-2}$（$n\ge2$）定义，前几项为 $1,1,2,3,5,8,13,\dots$；用 $n$ 个试点最多把搜索区间缩短为原长的 $1/F_n$。设初始区间为 $[a_0,b_0]$；给定相对精度 $\delta$（最终区间不超过原长 $\delta$ 倍），取最小 $n$ 使 $F_n\ge1/\delta$；给定绝对精度 $\eta$ 则取 $F_n\ge(b_0-a_0)/\eta$。第 $k$ 轮在当前区间 $[a_{k-1},b_{k-1}]$ 上取试点为
    
    $$
    t_k=b_{k-1}+\frac{F_{n-k}}{F_{n-k+1}}(a_{k-1}-b_{k-1}),\qquad
    t_k'=a_{k-1}+\frac{F_{n-k}}{F_{n-k+1}}(b_{k-1}-a_{k-1}),\quad k=1,\dots,n-1.
    $$
    
    两试点关于区间中点对称。比较 $f(t_k)$ 与 $f(t_k')$，保留含较优点的区间并复用该点，每轮只补算一个新点。到 $k=n-1$ 时两试点重合，改用中点附近相距 $\varepsilon$ 的两点确定最后一段。

0.618 法取试点 $a_0+0.382(b_0-a_0)$ 与 $a_0+0.618(b_0-a_0)$，以后每轮保留较优点、在对称位置补算一个新点；它无需预先定 $n$，可每轮检查 $b_k-a_k\le\delta(b_0-a_0)$ 停止。它比 Fibonacci 法达到同一精度所需的试点数略多，但缩短率固定、实现简单。

!!! abstract "定理 2.1（0.618 法的缩短率）"
    设 $F_0=F_1=1$，$F_n=F_{n-1}+F_{n-2}$，则 $\lim_{n\to\infty}F_{n-1}/F_n=\mu=(\sqrt5-1)/2\approx0.618$。以固定缩短率 $\mu$ 代替逐轮变化的缩短率时，$n$ 个试点后区间长为 $(b_0-a_0)\mu^{n-1}$，故给定相对精度 $\delta$ 应取使 $\mu^{n-1}\le\delta$ 的最小 $n$。

??? note "证明"
    **要证**：$F_{n-1}/F_n\to\mu=(\sqrt5-1)/2$，且固定缩短率下 $n$ 个试点使区间缩为 $(b_0-a_0)\mu^{n-1}$。
    **已知**：$F_0=F_1=1$，$F_n=F_{n-1}+F_{n-2}$。
    
    **第一步（比值递推）**：令 $r_n=F_{n-1}/F_n$，由 $F_n=F_{n-1}+F_{n-2}$ 得 $r_n=1/(1+r_{n-1})$。
    **第二步（取极限）**：奇偶子列分别单调有界，记极限为 $p,q$；由递推式得 $p=1/(1+q)$、$q=1/(1+p)$，消去得 $q^2+q-1=0$，取正根得 $p=q=(\sqrt5-1)/2$。
    **第三步（计数）**：初始两个试点完成第一次缩短，以后每增加一个试点再缩短一次，故 $n$ 个试点共缩短 $n-1$ 次，区间长为 $(b_0-a_0)\mu^{n-1}$。
    
    **结论**：缩短率极限为 $\mu$，按 $\mu^{n-1}\le\delta$ 取 $n$。$\square$

## 3. 迭代规则与判据

给定初始点 $X^{(0)}$ 后，最速下降与共轭梯度取 $P^{(0)}=-g_0$，Newton 法需 $H_0$ 可逆，DFP 需正定初始矩阵。本节给出四种方向的构造、下降性判据与步长公式。

!!! abstract "定理 3.1（负梯度方向的最速下降性）"
    设 $f$ 在 $X$ 处可微且 $g=\nabla f(X)\ne0$。在固定模长 $\|P\|=r$ 的方向中，$P=-rg/\|g\|$ 使 $g^{\mathrm T}P$ 最小；特别地，沿 $P=-g$ 有 $f(X+\lambda P)<f(X)$ 对充分小的 $\lambda>0$ 成立。

??? note "证明"
    **要证**：固定 $\|P\|=r$ 时 $P=-rg/\|g\|$ 使 $g^{\mathrm T}P$ 最小，且沿 $-g$ 小步长降低函数值。
    **已知**：$f$ 在 $X$ 处可微，$g\ne0$，$\|P\|=r>0$。
    
    **第一步（内积与夹角）**：由内积公式，$g^{\mathrm T}P=\|g\|r\cos\theta$，其中 $\theta$ 为 $g$ 与 $P$ 的夹角。
    **第二步（取最小）**：$\|g\|r$ 固定，故 $\cos\theta=-1$ 时最小，此时 $P=-rg/\|g\|$；取 $r=\|g\|$ 得 $P=-g$。
    **第三步（函数值下降）**：沿 $-g$ 有 $g^{\mathrm T}P=-\|g\|^2<0$，由可微性 $f(X+\lambda P)=f(X)+\lambda g^{\mathrm T}P+o(\lambda)<f(X)$ 对充分小的 $\lambda>0$ 成立。
    
    **结论**：负梯度方向是局部下降最快的方向。$\square$

沿 $P^{(k)}=-g_k$ 作精确一维搜索即最速下降法。对正定二次函数 $f(X)=\frac12X^{\mathrm T}AX+B^{\mathrm T}X+c$，有 $g_k=AX^{(k)}+B$，步长为

$$
\lambda_k=\frac{g_k^{\mathrm T}g_k}{g_k^{\mathrm T}Ag_k},\qquad X^{(k+1)}=X^{(k)}-\lambda_k g_k.
$$

精确搜索满足 $(P^{(k)})^{\mathrm T}g_{k+1}=0$，取 $P^{(k)}=-g_k$ 得 $g_{k+1}^{\mathrm T}g_k=0$：相邻梯度正交，路径在共心椭圆等值线上呈直角锯齿，椭圆越扁（$A$ 的条件数越大）收敛越慢。一般 $f$ 可用精确搜索或回溯法；若用 Hessian，由二次展开得 $\lambda_k=g_k^{\mathrm T}g_k/(g_k^{\mathrm T}H_kg_k)$。

!!! abstract "定义 3.1（Newton 方向与阻尼 Newton 法）"
    设 $f$ 二阶连续可微、$H_k=\nabla^2f(X^{(k)})$ 可逆。称 $P^{(k)}=-H_k^{-1}g_k$ 为 Newton 方向；取 $X^{(k+1)}=X^{(k)}+\lambda_kP^{(k)}$，其中 $0<\lambda_k\le1$ 由回溯一维搜索确定，称阻尼 Newton 法。

若 $H_k$ 正定，则 $g_k^{\mathrm T}P^{(k)}=-g_k^{\mathrm T}H_k^{-1}g_k<0$，方向下降；若 $H_k$ 奇异或不定，Newton 方向不存在或可能不是下降方向，需用 $H_k+\nu I$（$\nu>0$）正定修正，或改用梯度类方法。在 $X^{(k)}$ 处用二次模型 $f_k+g_k^{\mathrm T}P+\frac12P^{\mathrm T}H_kP$ 逼近，其驻点给出 Newton 方向；若 $f$ 为正定二次函数，二次模型精确，取 $\lambda=1$ 从任一点一步到达 $X^*=-A^{-1}B$。一般 $f$ 在极小点附近且 $H(X^*)$ 正定时，$\lambda_k$ 自动趋近 $1$，方法二阶收敛，而最速下降法一般只线性收敛。

!!! abstract "定义 3.2（$A$-共轭方向组）"
    设 $A$ 为 $n$ 阶对称正定阵。若 $X^{\mathrm T}AY=0$，称 $X$ 与 $Y$ 关于 $A$ 共轭；若非零向量组 $P^{(0)},\dots,P^{(n-1)}$ 满足 $(P^{(i)})^{\mathrm T}AP^{(j)}=0$（$i\ne j$），则称其为 $A$-共轭方向组。$A=I$ 时就是通常的正交。

共轭梯度法不必预先给定方向组，而是用新梯度自动生成。对上述二次函数取 $P^{(0)}=-g_0$，按

$$
\lambda_k=-\frac{g_k^{\mathrm T}P^{(k)}}{(P^{(k)})^{\mathrm T}AP^{(k)}},\qquad
X^{(k+1)}=X^{(k)}+\lambda_kP^{(k)},\qquad
P^{(k+1)}=-g_{k+1}+\beta_kP^{(k)},\quad
\beta_k=\frac{g_{k+1}^{\mathrm T}g_{k+1}}{g_k^{\mathrm T}g_k}
$$

迭代（Fletcher–Reeves（FR）公式）。由精确搜索 $g_{k+1}^{\mathrm T}P^{(k)}=0$，$\lambda_k$ 也可写成 $g_k^{\mathrm T}g_k/((P^{(k)})^{\mathrm T}AP^{(k)})$。

!!! abstract "定义 3.3（拟 Newton 条件与 DFP 校正）"
    设 $s_k=X^{(k+1)}-X^{(k)}$，$y_k=g_{k+1}-g_k$。若矩阵 $\bar H^{(k+1)}$ 满足 $s_k=\bar H^{(k+1)}y_k$，称该式为拟 Newton 条件（割线条件），$\bar H$ 用于逼近 Hessian 的逆。DFP 法取 $\bar H^{(0)}=I$，按
    
    $$
    \bar H^{(k+1)}=\bar H^{(k)}+\frac{s_ks_k^{\mathrm T}}{y_k^{\mathrm T}s_k}-\frac{\bar H^{(k)}y_ky_k^{\mathrm T}\bar H^{(k)}}{y_k^{\mathrm T}\bar H^{(k)}y_k}
    $$
    
    更新，方向 $P^{(k)}=-\bar H^{(k)}g_k$，步长 $\lambda_k>0$ 用一维搜索确定。

## 4. 正确性与终止性

本节检查迭代的下降性、正定性和有限终止。精确一维搜索下共轭方向法有二次终止性，而 DFP 在正定初值下保持正定，这是两类方法可用于实际计算的理论依据。

!!! abstract "定理 4.1（共轭方向法的二次终止性）"
    对 $f(X)=\frac12X^{\mathrm T}AX+B^{\mathrm T}X+c$，设 $A$ 对称正定，$P^{(0)},\dots,P^{(n-1)}$ 为非零的 $A$-共轭向量。从任意 $X^{(0)}$ 出发，按 $X^{(k+1)}=X^{(k)}+\lambda_kP^{(k)}$、$\lambda_k=\arg\min_{\lambda}f(X^{(k)}+\lambda P^{(k)})$ 迭代，则 $X^{(n)}=X^*=-A^{-1}B$。

??? note "证明"
    **要证**：沿 $A$-共轭方向作 $n$ 次精确一维搜索后 $X^{(n)}=X^*$。
    **已知**：$A$ 对称正定；$P^{(0)},\dots,P^{(n-1)}$ 为 $A$-共轭非零向量；精确搜索满足 $(P^{(k)})^{\mathrm T}g_{k+1}=0$；$g_k=AX^{(k)}+B$。
    
    **第一步（方向组线性无关）**：若 $\sum_{i=0}^{n-1}\alpha_iP^{(i)}=0$，左乘 $(P^{(j)})^{\mathrm T}A$ 得 $\alpha_j(P^{(j)})^{\mathrm T}AP^{(j)}=0$；由 $A$ 正定与 $P^{(j)}\ne0$ 得 $\alpha_j=0$，故 $P^{(0)},\dots,P^{(n-1)}$ 线性无关。
    **第二步（梯度展开并取内积）**：由 $g_{k+1}-g_k=\lambda_kAP^{(k)}$，得 $g_n=g_{k+1}+\sum_{j=k+1}^{n-1}\lambda_jAP^{(j)}$；用 $(P^{(k)})^{\mathrm T}$ 左乘并利用精确搜索与共轭性，得 $(P^{(k)})^{\mathrm T}g_n=0$ 对 $k=0,\dots,n-1$ 成立。
    **第三步（推出梯度为零）**：由第一步，$P^{(i)}$ 构成 $\mathbb R^n$ 的基；$g_n$ 与基中每个向量正交，故 $g_n=0$，即 $AX^{(n)}+B=0$，所以 $X^{(n)}=-A^{-1}B=X^*$。
    
    **结论**：$n$ 步精确到达二次函数的极小点。$\square$

上述 $n$ 步终止性只在正定二次函数且精确搜索时成立。一般非线性函数中，$\lambda_k$ 用一维搜索计算、$\beta_k$ 仍用 Fletcher–Reeves 公式，但每隔 $n$ 步应令 $P^{(k)}=-g_k$ 重新开始。

!!! abstract "定理 4.2（DFP 校正的正定性与拟 Newton 条件）"
    设 $\bar H^{(0)}$ 对称正定，每步作精确一维搜索、$g_k\ne0$ 且 $\lambda_k>0$。则 DFP 校正得到的 $\bar H^{(k)}$ 均对称正定，满足拟 Newton 条件 $s_k=\bar H^{(k+1)}y_k$，方向 $P^{(k)}=-\bar H^{(k)}g_k$ 满足 $g_k^{\mathrm T}P^{(k)}<0$。

??? note "证明"
    **要证**：若 $\bar H^{(k)}$ 对称正定且 $g_k\ne0$，则按 DFP 公式得到的 $\bar H^{(k+1)}$ 对称正定、满足 $s_k=\bar H^{(k+1)}y_k$，且 $P^{(k)}$ 为下降方向。
    **已知**：$P^{(k)}=-\bar H^{(k)}g_k$，精确搜索使 $g_{k+1}^{\mathrm T}P^{(k)}=0$，$s_k=\lambda_kP^{(k)}$，$y_k=g_{k+1}-g_k$；记 $M=\bar H^{(k)}$。
    
    **第一步（分母为正）**：$y_k^{\mathrm T}s_k=(g_{k+1}-g_k)^{\mathrm T}s_k=-g_k^{\mathrm T}s_k=-\lambda_kg_k^{\mathrm T}P^{(k)}=\lambda_kg_k^{\mathrm T}Mg_k>0$，故校正公式分母非零。
    **第二步（对称正定）**：对任意 $v\ne0$，令 $M'=\bar H^{(k+1)}$，则
    
    $$
    v^{\mathrm T}M'v
    =v^{\mathrm T}Mv+\frac{(v^{\mathrm T}s_k)^2}{s_k^{\mathrm T}y_k}-\frac{(v^{\mathrm T}My_k)^2}{y_k^{\mathrm T}My_k}
    =\frac{(v^{\mathrm T}Mv)(y_k^{\mathrm T}My_k)-(v^{\mathrm T}My_k)^2}{y_k^{\mathrm T}My_k}+\frac{(v^{\mathrm T}s_k)^2}{s_k^{\mathrm T}y_k}\ge0,
    $$
    
    其中第一项由 $M$ 内积的 Cauchy–Schwarz 不等式非负，第二项由 $s_k^{\mathrm T}y_k>0$ 非负；若两项同时为零，则 $v^{\mathrm T}s_k=0$ 且 $v=cy_k$，进而 $c=0$、$v=0$，矛盾，故 $v^{\mathrm T}M'v>0$，且 $M'$ 对称。
    **第三步（下降方向）**：$g_k^{\mathrm T}P^{(k)}=-g_k^{\mathrm T}Mg_k<0$。
    **第四步（拟 Newton 条件）**：由校正公式，
    
    $$
    \bar H^{(k+1)}y_k
    =My_k+\frac{s_k(s_k^{\mathrm T}y_k)}{y_k^{\mathrm T}s_k}
    -My_k\frac{y_k^{\mathrm T}My_k}{y_k^{\mathrm T}My_k}
    =s_k,
    $$
    
    故所给校正满足割线条件。
    
    **结论**：DFP 校正保持对称正定、满足拟 Newton 条件并给出下降方向。$\square$

由拟 Newton 条件 $s_k=\bar H^{(k+1)}y_k$ 与精确搜索条件 $g_{k+1}^{\mathrm T}P^{(k)}=0$，可按 $k$ 归纳验证正定二次函数下 DFP 生成的 $P^{(k)}$ 关于 $A$ 共轭；于是由定理 4.1 至多 $n$ 步到达极小点，且 $\bar H^{(0)}=I$ 时迭代点与共轭梯度法一致。

## 5. 退化、特殊情形与算法选择

- **Hessian 奇异或不定**：Newton 方向不存在或不是下降方向；改用 $H_k+\nu I$ 正定修正、阻尼 Newton 或梯度类方法。$H(X^*)$ 不正定时，局部二阶收敛的结论不成立。
- **锯齿与病态**：最速下降法的相邻梯度正交，等值线为扁椭圆时路径呈直角锯齿，条件数越大越慢；$A$ 为数量矩阵时负梯度直指极小点，一步到达。
- **区间不缩短或步长失效**：Fibonacci 法最后一轮两试点重合，需用 $\varepsilon$ 扰动；0.618 法若 $b_k-a_k$ 不再下降（达到数值精度），按 $b_k-a_k\le\delta(b_0-a_0)$ 或 $\|g_k\|<\varepsilon$ 停止，并报告当前最优试点。
- **非二次与非精确搜索**：共轭梯度法在非二次函数上失去精确 $n$ 步终止性，每 $n$ 步重置 $P=-g$；DFP 在非精确搜索下需保证 $y_k^{\mathrm T}s_k>0$，否则重置 $\bar H=I$。
- **计算量选择**：Newton 每步需 Hessian 与线性方程组；DFP 需存储并更新 $n\times n$ 矩阵；共轭梯度只存少量向量。高维且内存受限时优先共轭梯度法，维数不高且二阶信息易得时用 Newton 或 DFP。

## 例题

!!! example "例 3.1（最速下降法：锯齿轨迹）"
    用精确一维搜索的最速下降法求 $f(X)=x_1^2+25x_2^2$ 的极小点，取 $X^{(0)}=(2,2)^{\mathrm T}$，计算前三次迭代并说明锯齿现象。

??? note "解答"
    $g(X)=(2x_1,50x_2)^{\mathrm T}$，$A=\operatorname{diag}(2,50)$，用 $\lambda_k=(g_k^{\mathrm T}g_k)/(g_k^{\mathrm T}Ag_k)$ 迭代，得 $\lambda_0\approx0.0200$、$\lambda_1\approx0.4815$、$\lambda_2\approx0.0200$ 及
    
    $$
    X^{(1)}\approx(1.9199,-0.0031)^{\mathrm T},\quad f=3.6862;\qquad
    X^{(2)}\approx(0.0709,0.0709)^{\mathrm T},\quad f=0.1307;
    $$
    
    $$
    X^{(3)}\approx(0.0680,-0.0001)^{\mathrm T},\quad f=0.00463.
    $$
    
    $f(X^{(0)})=104$，目标值开头下降快、随后变慢；且 $g_0^{\mathrm T}g_1\approx0$、$g_1^{\mathrm T}g_2\approx0$，相邻梯度正交，路径呈直角锯齿。等值线 $x_1^2+25x_2^2=c$ 在 $x_2$ 方向被压扁，越接近原点步长越小。
    
    故极小点为 $X^*=(0,0)^{\mathrm T}$，极小值 $f(X^*)=0$；但迭代需作锯齿式反复逼近。

!!! example "例 3.2（共轭梯度法：二次函数）"
    用 FR 共轭梯度法求 $f(X)=\frac32x_1^2+\frac12x_2^2-x_1x_2-2x_1$ 的极小点，取 $X^{(0)}=(-2,4)^{\mathrm T}$。

??? note "解答"
    写成 $\frac12X^{\mathrm T}AX+B^{\mathrm T}X$，得 $A=\begin{pmatrix}3&-1\\-1&1\end{pmatrix}$、$B=(-2,0)^{\mathrm T}$，$\nabla f=(3x_1-x_2-2,\ x_2-x_1)^{\mathrm T}$。
    
    $g_0=(-12,6)^{\mathrm T}$，$P^{(0)}=(12,-6)^{\mathrm T}$，$\lambda_0=5/17$，$X^{(1)}=(26/17,38/17)^{\mathrm T}$，$g_1=(6/17,12/17)^{\mathrm T}$。
    
    $\beta_0=(g_1^{\mathrm T}g_1)/(g_0^{\mathrm T}g_0)=1/289$，$P^{(1)}=(-90/289,-210/289)^{\mathrm T}$，$\lambda_1=17/10$，$X^{(2)}=(1,1)^{\mathrm T}$，$g_2=0$。
    
    故 $X^*=(1,1)^{\mathrm T}$，$f(X^*)=-1$；$n=2$，两步到达极小点，验证二次终止性。

## 习题

1. 用 Fibonacci 法求 $f(t)=t^2-t+2$ 在 $[-1,3]$ 上的极小点，要求相对精度 $\delta=0.08$，确定试点数 $n$ 及前两个试点。
2. 对例 3.2 的二次函数，已知 $s_0=X^{(1)}-X^{(0)}$、$y_0=g_1-g_0$，按 DFP 公式由 $\bar H^{(0)}=I$ 计算 $\bar H^{(1)}$ 与 $P^{(1)}$，并验证下一步到达 $(1,1)$。

??? note "习题答案"
    **1.** $F_6=13\ge12.5$，故 $n=6$；$t_1=3+\frac{8}{13}(-1-3)=0.5385$，$t_1'=-1+\frac{8}{13}(3+1)=1.4615$。
    
    **2.** $s_0=(60/17,-30/17)^{\mathrm T}$，$y_0=(210/17,-90/17)^{\mathrm T}$。代入 DFP 校正得 $\bar H^{(1)}=\frac1{986}\begin{pmatrix}385&241\\241&891\end{pmatrix}$，$P^{(1)}=(-9/29,-21/29)^{\mathrm T}$，$\lambda_1=29/17$，$X^{(2)}=(1,1)^{\mathrm T}$。

## 相关页面

- [梯度下降法](../opt/gradient-descent.md)：一阶方法的一般讨论。
- [牛顿法](../opt/newton.md)：二阶方法。
- [拟牛顿条件、BFGS 与 L-BFGS](../opt/newton-quasinewton.md)：DFP 的后续拟牛顿族。
- [Krylov 子空间方法与共轭梯度法](../numerical-linear-algebra/krylov-cg.md)：共轭梯度的线性代数视角。
- [动态规划](../../cs/algo/dp.md)：多阶段决策视角。
