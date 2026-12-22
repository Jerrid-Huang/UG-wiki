# 潜变量与线性因子模型

观测数据的维度往往远高于真正驱动它的因素数目。线性因子模型把这件事写成生成式假设：先采少数几个相互独立的潜变量，再经一次线性映射并叠加噪声得到观测，于是协方差被强制成「低秩加对角」的形状。这个假设让模型易解、让降维有了概率解释，代价是「究竟是哪几个因素」常常不可辨识，恢复出什么取决于给潜变量选了哪种先验——下面依次看四种选法：独立高斯（因子分析与概率 PCA）、独立非高斯（ICA）、因子化重尾（稀疏编码），以及绕开分布、改用时间上的缓慢变化（慢特征分析）。

!!! tip "前置与后续"
    前置：多元高斯与条件期望见[概率分布与推断](bishop-probabilistic.md)，对称阵的谱分解见[特征值问题的数值方法](../../math/numerical-linear-algebra/eigenvalue.md)。后续：把这里的模型接进深度生成框架见[生成模型](bishop-generative.md)，降维与矩阵近似的数值手段见[奇异值分解与低秩逼近](../../math/numerical-linear-algebra/svd.md)。

## 1. 线性因子模型与因子分析

若直接给 $\boldsymbol{x}\in\mathbb{R}^{n}$ 一个高斯模型，协方差有 $n(n+1)/2$ 个自由参数：数据稍少就估不准，估出来也读不出「哪几维是同一回事」。线性因子模型的回答是先把维度压下来：采一个 $d\ll n$ 维、各分量独立的 $\boldsymbol{h}$，再把它线性映回观测空间。这样维度间的全部相关性都由 $\boldsymbol{W}$ 承担，而 $\boldsymbol{h}$ 内部各分量之间毫无关系。

!!! abstract "定义 1.1（线性因子模型）"
    设潜变量先验因子化，即 $p(\boldsymbol{h})=\prod_{i}p(h_i)$，观测由**线性解码器**加噪声生成：

    $$\boldsymbol{h}\sim p(\boldsymbol{h}),\qquad \boldsymbol{x}=\boldsymbol{W}\boldsymbol{h}+\boldsymbol{b}+\boldsymbol{\epsilon},\qquad \boldsymbol{\epsilon}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{\psi}).$$

    $\boldsymbol{W}\in\mathbb{R}^{n\times d}$ 的每一列是一个**因子方向**。$\boldsymbol{\psi}=\mathrm{diag}(\sigma_1^2,\dots,\sigma_n^2)$ 是对角阵，故各观测维度在给定 $\boldsymbol{h}$ 后条件独立。

!!! abstract "定理 1.1（边缘分布与低秩协方差）"
    若 $\boldsymbol{h}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$、$\boldsymbol{\epsilon}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{\psi})$ 且二者独立，则

    $$\boldsymbol{x}\sim\mathcal{N}\big(\boldsymbol{x};\ \boldsymbol{b},\ \boldsymbol{W}\boldsymbol{W}^{\top}+\boldsymbol{\psi}\big).$$

??? note "证明"
    **要证**：$\boldsymbol{x}$ 的边缘分布是均值为 $\boldsymbol{b}$、协方差为 $\boldsymbol{W}\boldsymbol{W}^{\top}+\boldsymbol{\psi}$ 的高斯。

    **已知**：(1) $\boldsymbol{h}$ 与 $\boldsymbol{\epsilon}$ 独立；(2) 独立高斯向量经分块仿射变换后仍是高斯；(3) $\mathbb{E}[\boldsymbol{A}\boldsymbol{z}+\boldsymbol{c}]=\boldsymbol{A}\mathbb{E}\boldsymbol{z}+\boldsymbol{c}$，$\mathrm{Cov}(\boldsymbol{A}\boldsymbol{z})=\boldsymbol{A}\mathrm{Cov}(\boldsymbol{z})\boldsymbol{A}^{\top}$；(4) $\mathbb{E}[\boldsymbol{h}\boldsymbol{h}^{\top}]=\boldsymbol{I}$、$\mathrm{Cov}(\boldsymbol{\epsilon})=\boldsymbol{\psi}$。

    **第一步（整体仍是高斯）**：$\boldsymbol{x}$ 是独立高斯向量 $(\boldsymbol{h},\boldsymbol{\epsilon})$ 的分块仿射函数，故 $\boldsymbol{x}$ 服从高斯，只需再定两个参数。

    **第二步（定均值与协方差）**：均值 $\boldsymbol{W}\mathbb{E}\boldsymbol{h}+\boldsymbol{b}=\boldsymbol{b}$；协方差 $=\boldsymbol{W}\mathrm{Cov}(\boldsymbol{h})\boldsymbol{W}^{\top}+\mathrm{Cov}(\boldsymbol{\epsilon})=\boldsymbol{W}\boldsymbol{W}^{\top}+\boldsymbol{\psi}$，交叉项因独立而消失。

    **结论**：协方差恰是「秩不超过 $d$ 的低秩项加对角项」，$d$ 控制能表达的相关结构，$\boldsymbol{\psi}$ 吸收每个维度各自的噪声；给定 $\boldsymbol{h}$ 后各维条件独立，故 $\boldsymbol{h}$ 承担了全部共同变化的解释。$\square$

由此得到两条实用信息。

- **解释**：$\boldsymbol{h}$ 的每个分量是一个可读的「因子」，$\boldsymbol{W}$ 的列说明它在各个观测维度上的权重，$\boldsymbol{\psi}$ 说明每个维度各自的杂质。
- **冗余**：对任意 $d\times d$ 正交阵 $\boldsymbol{Q}$，用 $\boldsymbol{W}\boldsymbol{Q}^{\top}$ 配 $\boldsymbol{Q}\boldsymbol{h}$ 得到完全相同的 $\boldsymbol{x}$，因为 $\boldsymbol{Q}\boldsymbol{h}$ 仍是标准高斯。因子方向只能确定到一个正交旋转，参数计数上还剩 $d(d-1)/2$ 维冗余；$d$ 逼近 $n$ 时 $\boldsymbol{W}\boldsymbol{W}^{\top}+\boldsymbol{\psi}$ 甚至能表示任意正定阵，分解就彻底失去意义。

## 2. 概率 PCA 与 PCA 的特征分解

因子分析允许每个维度有各自的噪声方差 $\sigma_i^2$。把这 $n$ 个方差换成一个标量，就得到**概率 PCA**：模型只承认数据落在一个 $d$ 维子空间附近，且残余误差在各方向上一样大。这不是无害的简化——它让「哪个子空间」成为唯一要估的东西，而那个子空间恰好就是经典 PCA 的主子空间。

!!! abstract "定义 2.1（概率 PCA）"
    取 $\boldsymbol{\psi}=\sigma^2\boldsymbol{I}$，即

    $$\boldsymbol{x}=\boldsymbol{W}\boldsymbol{h}+\boldsymbol{b}+\sigma\boldsymbol{z},\qquad \boldsymbol{h},\boldsymbol{z}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I}),$$

    等价地 $\boldsymbol{x}\sim\mathcal{N}(\boldsymbol{b},\ \boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I})$。参数 $\boldsymbol{W},\sigma^2$ 的极大似然解有基于特征分解的闭式形式，也常用 EM 迭代：E 步算后验 $p(\boldsymbol{h}\mid\boldsymbol{x})$，M 步把后验均值当作伪观测做最小二乘回归。解出的 $\boldsymbol{W}$ 的各列与主成分张成同一子空间，只是不再正交也不再单位化。

经典 PCA 不引进概率，只问「哪个 $d$ 维子空间丢掉的平方误差最小」。下面的定理把这个几何问题化成特征分解，并给出误差的精确值。

!!! abstract "定理 2.1（PCA 的最优子空间）"
    设数据已中心化，$\boldsymbol{\Sigma}=\mathbb{E}[\boldsymbol{x}\boldsymbol{x}^{\top}]$ 的特征值为 $\lambda_1\ge\cdots\ge\lambda_n\ge0$，对应单位正交特征向量 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_n$。则

    $$\max_{\|\boldsymbol{u}\|=1}\mathbb{E}\big[(\boldsymbol{u}^{\top}\boldsymbol{x})^2\big]=\lambda_1,\qquad \min_{\boldsymbol{B}^{\top}\boldsymbol{B}=\boldsymbol{I}_d}\mathbb{E}\big\|\boldsymbol{x}-\boldsymbol{B}\boldsymbol{B}^{\top}\boldsymbol{x}\big\|^2=\sum_{i>d}\lambda_i,$$

    两个最优解分别取 $\boldsymbol{u}=\boldsymbol{u}_1$ 与 $\boldsymbol{B}=[\boldsymbol{u}_1,\dots,\boldsymbol{u}_d]$，且解释率为 $\sum_{i\le d}\lambda_i\big/\sum_{i}\lambda_i$。

??? note "证明"
    **要证**：单方向投影方差的最大值是 $\lambda_1$，$d$ 维正交投影的最小误差是 $\sum_{i>d}\lambda_i$。

    **已知**：(1) 谱分解 $\boldsymbol{\Sigma}=\sum_i\lambda_i\boldsymbol{u}_i\boldsymbol{u}_i^{\top}$，$\{\boldsymbol{u}_i\}$ 单位正交；(2) 投影 $\boldsymbol{P}=\boldsymbol{B}\boldsymbol{B}^{\top}$ 幂等对称，故 $\mathbb{E}\|\boldsymbol{x}-\boldsymbol{P}\boldsymbol{x}\|^2=\mathrm{tr}\big((\boldsymbol{I}-\boldsymbol{P})\boldsymbol{\Sigma}\big)$；(3) 迹的循环性 $\mathrm{tr}(\boldsymbol{P}\boldsymbol{\Sigma})=\mathrm{tr}(\boldsymbol{B}^{\top}\boldsymbol{\Sigma}\boldsymbol{B})$。

    **第一步（误差转成最大化迹）**：$\mathbb{E}\|\boldsymbol{x}-\boldsymbol{P}\boldsymbol{x}\|^2=\sum_i\lambda_i-\mathrm{tr}(\boldsymbol{B}^{\top}\boldsymbol{\Sigma}\boldsymbol{B})$，所以最小化误差等价于最大化 $\mathrm{tr}(\boldsymbol{B}^{\top}\boldsymbol{\Sigma}\boldsymbol{B})$。

    **第二步（摊到特征基上）**：把 $\boldsymbol{B}$ 的第 $j$ 列写成 $\boldsymbol{b}_j=\sum_ic_{ji}\boldsymbol{u}_i$，列单位正交给出 $\sum_ic_{ji}^2=1$、$w_i=\sum_jc_{ji}^2\ge0$、$\sum_iw_i=d$，于是 $\mathrm{tr}(\boldsymbol{B}^{\top}\boldsymbol{\Sigma}\boldsymbol{B})=\sum_j\sum_ic_{ji}^2\lambda_i=\sum_iw_i\lambda_i$。

    **第三步（单纯形上的极大）**：约束即把 $d$ 个单位质量分给 $n$ 个位置而 $\lambda_i$ 递减，故全压在前 $d$ 个上最大，上界 $\sum_{i\le d}\lambda_i$ 由 $\boldsymbol{B}=[\boldsymbol{u}_1,\dots,\boldsymbol{u}_d]$ 取到；取 $d=1$ 即得 $\max_{\|\boldsymbol{u}\|=1}\boldsymbol{u}^{\top}\boldsymbol{\Sigma}\boldsymbol{u}=\lambda_1$。

    **结论**：最小重构误差就是被丢弃特征值之和 $\sum_{i>d}\lambda_i$，最优子空间由最大的 $d$ 个特征向量张成，与「逐次取方差最大方向再正交化」的贪婪算法给出同一组方向。$\square$

!!! abstract "定理 2.2（概率 PCA 在 $\sigma\to0$ 时退化为 PCA）"
    设 $\boldsymbol{W}$ 列满秩。则给定 $\boldsymbol{x}$ 的后验为高斯，且

    $$\mathbb{E}[\boldsymbol{h}\mid\boldsymbol{x}]=\big(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I}\big)^{-1}\boldsymbol{W}^{\top}(\boldsymbol{x}-\boldsymbol{b}),\qquad \mathrm{Cov}(\boldsymbol{h}\mid\boldsymbol{x})=\sigma^2\big(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I}\big)^{-1}.$$

    当 $\sigma\to0$ 时前者趋于 $\boldsymbol{W}^{+}(\boldsymbol{x}-\boldsymbol{b})$，即 $\boldsymbol{x}-\boldsymbol{b}$ 在 $\boldsymbol{W}$ 的列空间上的正交投影换算成的因子坐标；后者趋于 $\boldsymbol{0}$。

??? note "推导"
    **要证**：上述后验均值与后验协方差两个式子，以及 $\sigma\to0$ 时的投影极限。

    **已知**：(1) 联合高斯下 $\mathbb{E}[\boldsymbol{h}\mid\boldsymbol{x}]=\mathrm{Cov}(\boldsymbol{h},\boldsymbol{x})\mathrm{Cov}(\boldsymbol{x})^{-1}(\boldsymbol{x}-\boldsymbol{b})$；(2) $\mathrm{Cov}(\boldsymbol{h},\boldsymbol{x})=\boldsymbol{W}^{\top}$、$\mathrm{Cov}(\boldsymbol{x})=\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I}$；(3) 等式 $\boldsymbol{W}^{\top}(\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I})^{-1}=(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}^{\top}$，因为两边分别与 $\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I}$ 相乘都得到 $\boldsymbol{W}^{\top}\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{W}^{\top}$。

    **第一步（代入并用小矩阵的逆）**：$\mathbb{E}[\boldsymbol{h}\mid\boldsymbol{x}]=\boldsymbol{W}^{\top}(\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I})^{-1}(\boldsymbol{x}-\boldsymbol{b})=(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}^{\top}(\boldsymbol{x}-\boldsymbol{b})$，把 $n\times n$ 的逆换成 $d\times d$ 的逆。

    **第二步（取极限得投影）**：$\sigma\to0$ 时 $(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\to(\boldsymbol{W}^{\top}\boldsymbol{W})^{-1}$，故极限为 $\boldsymbol{W}^{+}(\boldsymbol{x}-\boldsymbol{b})$，而 $\boldsymbol{W}\boldsymbol{W}^{+}$ 是到列空间的正交投影：因子反推变成确定性的线性投影。再用 $\mathrm{Cov}(\boldsymbol{h}\mid\boldsymbol{x})=\boldsymbol{I}-(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}^{\top}\boldsymbol{W}$ 得方差为 $\sigma^2(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\to\boldsymbol{0}$，后验塌缩成一点。

    **结论**：噪声各向同性且趋于零时，概率 PCA 的密度退化成主成分子空间上的一条脊：反推因子不再有不确定性，模型对不在该子空间附近的数据给出极低的似然。$\square$

因此 PCA 可以看作两步：先由定理 2.1 找子空间，再由定理 2.2 说明它正是概率 PCA 的零噪声极限。区别在于概率版本还给每个 $\boldsymbol{x}$ 赋了密度，因而能算似然、能生成样本、能在 $\sigma$ 不为零时做正则。

## 3. 独立成分分析

PCA 只用二阶统计量，把数据解到「互不相关」为止。但互不相关远弱于独立：对联合高斯二者等价，对非高斯则不然——两个不相关却强依赖的变量比比皆是。ICA 要的是最强的那个条件：找 $\boldsymbol{W}$ 使还原出的 $\boldsymbol{h}=\boldsymbol{W}^{-1}\boldsymbol{x}$ 各分量**统计独立**。典型场景是混合信号的分离，例如多路麦克风里混着几个人同时说话，头皮电极里混着心电与眼电。

!!! abstract "定义 3.1（ICA 模型）"
    设 $\boldsymbol{W}$ 为可逆方阵，$\boldsymbol{x}=\boldsymbol{W}\boldsymbol{h}$，先验因子化 $p(\boldsymbol{h})=\prod_ip(h_i)$，目标是估 $\boldsymbol{W}$（等价地估 $\boldsymbol{W}^{-1}$）使 $\boldsymbol{h}$ 的分量独立。与概率 PCA 相比两点不同：解码是**确定性**的（不含噪声），且「可辨识」的含义放宽为「只差置换与逐分量缩放」。

非高斯性是一切的关键。若先验是各向同性高斯，$\boldsymbol{W}$ 根本不可辨识。

!!! abstract "定理 3.1（高斯先验下不可辨识）"
    若 $\boldsymbol{h}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，则对任意正交阵 $\boldsymbol{Q}$，取 $\boldsymbol{W}'=\boldsymbol{W}\boldsymbol{Q}^{\top}$、$\boldsymbol{h}'=\boldsymbol{Q}\boldsymbol{h}$ 给出同一个 $\boldsymbol{x}$，且 $\boldsymbol{h}'$ 的分量仍独立、先验仍是 $\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$。

??? note "证明"
    **要证**：正交旋转后的 $\boldsymbol{h}'$ 仍满足 ICA 的全部前提，而 $\boldsymbol{W}'\neq\boldsymbol{W}$。

    **已知**：(1) $\boldsymbol{h}$ 的分量独立同是标准高斯；(2) $\boldsymbol{Q}^{\top}\boldsymbol{Q}=\boldsymbol{I}$；(3) 高斯向量线性变换后仍高斯，协方差按 $\boldsymbol{A}\mathrm{Cov}(\boldsymbol{z})\boldsymbol{A}^{\top}$ 变换。

    **第一步（求 $\boldsymbol{h}'$ 的分布）**：$\boldsymbol{Q}\boldsymbol{h}$ 是高斯的，均值 $\boldsymbol{0}$、协方差 $\boldsymbol{Q}\boldsymbol{I}\boldsymbol{Q}^{\top}=\boldsymbol{I}$。

    **第二步（独立性与同一个 $\boldsymbol{x}$）**：协方差为 $\boldsymbol{I}$ 的高斯密度等于 $\prod_i(2\pi)^{-1/2}e^{-h_i'^2/2}$，即各分量独立；同时 $\boldsymbol{W}'\boldsymbol{h}'=\boldsymbol{W}\boldsymbol{Q}^{\top}\boldsymbol{Q}\boldsymbol{h}=\boldsymbol{W}\boldsymbol{h}=\boldsymbol{x}$。

    **结论**：任意正交 $\boldsymbol{Q}$ 都给出合法解，$\boldsymbol{W}$ 在数据白化之后仍剩下一个任意的正交旋转，$d(d-1)/2$ 维自由度无法由数据裁决——这也解释了为什么 PCA 只能确定子空间，却给不出子空间里「正确」的那组方向。$\square$

非高斯如何打开这个旋转？核心是一个关于独立性的代数事实：两个独立线性组合要同时保持独立，就不能共用同一个非高斯分量。

!!! abstract "引理 3.1（重叠分量必为高斯）"
    设 $s_1,\dots,s_m$ 相互独立，$\boldsymbol{a},\boldsymbol{b}\in\mathbb{R}^{m}$，且 $y_1=\boldsymbol{a}^{\top}\boldsymbol{s}$ 与 $y_2=\boldsymbol{b}^{\top}\boldsymbol{s}$ 独立。若某个 $i$ 满足 $a_ib_i\neq0$，则 $s_i$ 服从高斯分布。

??? note "证明"
    **要证**：两个线性组合独立时，被二者同时以非零系数使用的分量必为高斯。

    **已知**：(1) 独立等价于特征函数分解 $\varphi_{y_1,y_2}(t_1,t_2)=\varphi_{y_1}(t_1)\varphi_{y_2}(t_2)$；(2) 独立变量之和的特征函数是各特征函数之积；(3) $\varPsi_i=\log\varphi_i$ 在原点邻域解析；(4) 解析函数为常数则导数为零。

    **第一步（写出恒等式）**：由 (1)(2) 得 $\prod_i\varphi_i(a_it_1+b_it_2)=\prod_i\varphi_i(a_it_1)\prod_i\varphi_i(b_it_2)$，两端取对数后右端只是 $g(t_1)+k(t_2)$ 的形式。

    **第二步（二阶混合偏导）**：对 $t_1,t_2$ 各求一次偏导，右端交叉项为零，故 $\sum_i a_ib_i\varPsi_i''(a_it_1+b_it_2)=0$ 恒成立。若只有两个下标使 $a_ib_i\neq0$，这就是 $c_1f(L_1)+c_2g(L_2)=0$，其中 $L_1,L_2$ 是不成比例的线性式；再对 $t_1,t_2$ 求导得到关于 $f'(L_1),g'(L_2)$ 的二元方程组，系数行列式为 $c_1c_2(a_1b_2-a_2b_1)\neq0$，故 $f'\equiv g'\equiv0$，$\varPsi_i''$ 为常数，$\varphi_i$ 是高斯特征函数。

    **结论**：$a_ib_i\neq0$ 的分量只能是高斯；系数多于两个时，对同一恒等式按线性式分组、逐组重复第二步，即可排除每个重叠分量。也就是说，非高斯分量无法被「摊进」另一个独立分量而不暴露自己。$\square$

!!! abstract "定理 3.2（非高斯情形的可辨识性）"
    设 $\boldsymbol{h}$ 各分量独立且**都非高斯**，$\boldsymbol{W}$ 可逆；若另一个无噪声分解 $\boldsymbol{x}=\boldsymbol{W}'\boldsymbol{h}'$ 也满足同样前提，则 $\boldsymbol{W}'=\boldsymbol{W}\boldsymbol{P}\boldsymbol{D}$，其中 $\boldsymbol{P}$ 为置换阵、$\boldsymbol{D}$ 为可逆对角阵。

??? note "证明"
    **要证**：两个合法混合矩阵只差置换与逐分量缩放。

    **已知**：(1) $\boldsymbol{W}\boldsymbol{h}=\boldsymbol{W}'\boldsymbol{h}'$，故 $\boldsymbol{A}=\boldsymbol{W}^{-1}\boldsymbol{W}'$ 可逆且 $\boldsymbol{h}'=\boldsymbol{A}^{-1}\boldsymbol{h}$；(2) $\boldsymbol{h}'$ 的分量两两独立；(3) 引理 3.1；(4) $\boldsymbol{h}$ 的分量全非高斯。

    **第一步（写成 $\boldsymbol{h}$ 的线性组合）**：$\boldsymbol{h}'$ 的第 $k$ 个分量是 $\sum_i(\boldsymbol{A}^{-1})_{ki}h_i$。固定 $k\neq l$，$h'_k$ 与 $h'_l$ 独立，对这两个组合用引理 3.1：只要某个 $i$ 同时满足 $(\boldsymbol{A}^{-1})_{ki}\neq0$ 与 $(\boldsymbol{A}^{-1})_{li}\neq0$，$h_i$ 就必须是高斯，与 (4) 冲突；故这样的 $i$ 一个也不存在。

    **第二步（稀疏的可逆阵只能是置换乘缩放）**：于是 $\boldsymbol{A}^{-1}$ 的每一列至多一个非零元；又 $\boldsymbol{A}^{-1}$ 可逆，每列必须恰有一个非零元且各行恰有一个，否则行列式为零。故 $\boldsymbol{A}^{-1}=\boldsymbol{P}\boldsymbol{D}$，即 $\boldsymbol{W}'=\boldsymbol{W}\boldsymbol{P}\boldsymbol{D}$。

    **结论**：无高斯分量时 ICA 的解在「置换 + 缩放」的等价类里唯一。尺度不可辨是结构性的：把 $h_i$ 乘 $c$、$\boldsymbol{W}$ 第 $i$ 列除 $c$，$\boldsymbol{x}$ 不变。反过来，只要有分量是高斯，就能把它按任意倍数加进别的分量而不破坏独立性（见习题 1），额外的自由度随即出现——这就是 ICA 必须要求非高斯的原因。$\square$

## 4. 稀疏编码

ICA 对先验只要求「非高斯」，稀疏编码把这个要求具体化成一种形状：零点附近尖峰、尾部很重。于是多数 $h_i$ 在推断时恰好落到 $0$，只有少数几个被激活。换个说法：$\boldsymbol{W}$ 的列是一本过完备的**字典**，每个 $\boldsymbol{x}$ 只用少数几个原子拼出来。

!!! abstract "定义 4.1（稀疏编码）"
    取各向同性高斯噪声与因子化的重尾先验：

    $$p(\boldsymbol{x}\mid\boldsymbol{h})=\mathcal{N}\big(\boldsymbol{x};\boldsymbol{W}\boldsymbol{h}+\boldsymbol{b},\beta^{-1}\boldsymbol{I}\big),\qquad p(h_i)\propto e^{-\frac{\lambda}{2}|h_i|}\ \text{或}\ p(h_i)\propto\Big(1+\frac{h_i^2}{\nu}\Big)^{-\frac{\nu+1}{2}},$$

    前者是拉普拉斯先验（稀疏惩罚强度 $\lambda$），后者是 $t$ 分布先验（自由度 $\nu$）。与概率 PCA 不同，编码不写成固定函数 $\boldsymbol{x}\mapsto\boldsymbol{h}$，而是定义成一个优化问题的解，称为**非参数编码器**。

!!! abstract "定理 4.1（MAP 编码等价于 $L_1$ 正则最小二乘）"
    在定义 4.1 的拉普拉斯先验下，最大后验码 $\boldsymbol{h}^{*}=\arg\max_{\boldsymbol{h}}p(\boldsymbol{h}\mid\boldsymbol{x})$ 满足

    $$\boldsymbol{h}^{*}=\arg\min_{\boldsymbol{h}}\ \lambda\|\boldsymbol{h}\|_1+\beta\|\boldsymbol{x}-\boldsymbol{W}\boldsymbol{h}-\boldsymbol{b}\|_2^2 .$$

??? note "推导"
    **要证**：MAP 码与上述 $L_1$ 正则最小二乘的解是同一个 $\boldsymbol{h}$。

    **已知**：(1) $p(\boldsymbol{h}\mid\boldsymbol{x})\propto p(\boldsymbol{x}\mid\boldsymbol{h})p(\boldsymbol{h})$；(2) $\log\mathcal{N}(\boldsymbol{x};\boldsymbol{W}\boldsymbol{h}+\boldsymbol{b},\beta^{-1}\boldsymbol{I})=-\frac{\beta}{2}\|\boldsymbol{x}-\boldsymbol{W}\boldsymbol{h}-\boldsymbol{b}\|^2+\text{常数}$；(3) $\log p(h_i)=-\frac{\lambda}{2}|h_i|+\text{常数}$，故 $\log p(\boldsymbol{h})=-\frac{\lambda}{2}\|\boldsymbol{h}\|_1+\text{常数}$。

    **第一步（取负对数）**：$\arg\max\log p(\boldsymbol{h}\mid\boldsymbol{x})=\arg\min\big[\frac{\beta}{2}\|\boldsymbol{x}-\boldsymbol{W}\boldsymbol{h}-\boldsymbol{b}\|^2+\frac{\lambda}{2}\|\boldsymbol{h}\|_1\big]$，常数项与 $\boldsymbol{h}$ 无关，直接丢弃。

    **第二步（乘正常数不改变解）**：两端乘 $2$ 得到定理中的目标。两个超参只在一个组合上有意义（同乘常数解不变），实践中常固定 $\beta=1$ 只调 $\lambda$。

    **结论**：高斯似然贡献平方误差项，拉普拉斯先验贡献 $L_1$ 项。$L_1$ 在零点不可导，正是解会「精确地等于零」而非仅仅变小的来源；与高斯先验给出的 $L_2$ 项相比，后者只会把系数压小、不会归零。$\square$

固定 $\boldsymbol{W}$ 后目标对 $\boldsymbol{h}$ 是凸的，而解只依赖 $\lambda/\beta$ 的比值，故可把目标归一化成 $\frac12\|\boldsymbol{x}-\boldsymbol{W}\boldsymbol{h}-\boldsymbol{b}\|^2+\mu\|\boldsymbol{h}\|_1$。坐标下降每次只动一个 $h_i$，把其余项收进残差 $\boldsymbol{r}=\boldsymbol{x}-\boldsymbol{b}-\sum_{j\ne i}\boldsymbol{w}_jh_j$，单坐标子问题有闭式解

$$h_i\leftarrow\frac{S_\mu\big(\boldsymbol{w}_i^{\top}\boldsymbol{r}\big)}{\|\boldsymbol{w}_i\|^2},\qquad S_\mu(z)=\mathrm{sgn}(z)\max(|z|-\mu,0).$$

$S_\mu$ 把绝对值不超过 $\mu$ 的输入直接压成 $0$，稀疏由此而来。与 ICA 的联系也在此：重尾即非高斯，前面 ICA 的可辨识性结论照旧适用，稀疏编码只是把「非高斯」换成一个更具体、也更好优化的形状。代价是编码需要迭代求解，无法像自编码器那样一次前向就算出，也让「先无监督预训练、再有监督微调」这条路变难。

## 5. 慢特征分析

前四节都由 $p(\boldsymbol{h})$ 的形状决定解出什么特征。慢特征分析换一条路：它不假设分布在潜空间上的形状，而用数据**随时间变化的快慢**作判据。理由是场景的语义因素变化很慢，而像素级测量变化极快——斑马从左向右走时，每个像素在黑白之间飞速切换，而「斑马是否在画面里」这个特征始终不变，「斑马的位置」则缓慢移动。于是「变化慢」成了「不变」的同义词。

!!! abstract "定义 5.1（慢特征分析）"
    设数据带时间下标 $\{\boldsymbol{x}^{(t)}\}$，特征取线性映射 $f_i(\boldsymbol{x})=\boldsymbol{w}_i^{\top}\boldsymbol{x}$。依次求解

    $$\min_{\boldsymbol{w}_i}\ \mathbb{E}_t\big(f_i(\boldsymbol{x}^{(t+1)})-f_i(\boldsymbol{x}^{(t)})\big)^2\quad\text{s.t.}\quad \mathbb{E}_tf_i=0,\ \ \mathbb{E}_tf_i^2=1,\ \ \forall j<i:\ \mathbb{E}_t(f_if_j)=0 .$$

    三个约束各有职责：零均值去掉「加常数不影响差分」的平移自由度；单位方差排除全体取零的平凡解；两两不相关防止每条特征都去抓同一条最慢信号。与 PCA 一样，特征按慢到快排序。

!!! abstract "定理 5.1（线性 SFA 的闭式解）"
    记 $\boldsymbol{\Sigma}=\mathbb{E}_t[\boldsymbol{x}\boldsymbol{x}^{\top}]$ 与 $\boldsymbol{\Delta}=\mathbb{E}_t\big[(\boldsymbol{x}^{(t+1)}-\boldsymbol{x}^{(t)})(\boldsymbol{x}^{(t+1)}-\boldsymbol{x}^{(t)})^{\top}\big]$。则上述问题等价于广义特征值问题 $\boldsymbol{\Delta}\boldsymbol{w}=\lambda\boldsymbol{\Sigma}\boldsymbol{w}$：按 $\lambda$ 由小到大取特征向量，即按慢到快得到特征；若先把数据白化到 $\boldsymbol{\Sigma}=\boldsymbol{I}$，就退化为求 $\boldsymbol{\Delta}$ 的最小特征向量。

??? note "推导"
    **要证**：在零均值、单位方差、两两不相关三个约束下，最慢方向是 $\boldsymbol{\Delta}\boldsymbol{w}=\lambda\boldsymbol{\Sigma}\boldsymbol{w}$ 的特征向量。

    **已知**：(1) $f_i$ 线性，故 $\mathbb{E}_t\big(f_i(\boldsymbol{x}^{(t+1)})-f_i(\boldsymbol{x}^{(t)})\big)^2=\boldsymbol{w}_i^{\top}\boldsymbol{\Delta}\boldsymbol{w}_i$；(2) $\mathbb{E}_tf_i^2=\boldsymbol{w}_i^{\top}\boldsymbol{\Sigma}\boldsymbol{w}_i$；(3) $\boldsymbol{\Sigma},\boldsymbol{\Delta}$ 对称半正定且 $\boldsymbol{\Sigma}$ 正定；(4) 拉格朗日乘子法。

    **第一步（目标与约束都成二次型）**：约束把目标变成商 $\boldsymbol{w}^{\top}\boldsymbol{\Delta}\boldsymbol{w}\big/\boldsymbol{w}^{\top}\boldsymbol{\Sigma}\boldsymbol{w}$；分母固定为 $1$ 时，最小化商就是最小化分子。

    **第二步（拉格朗日求驻点并排序）**：对 $\mathcal{L}=\boldsymbol{w}^{\top}\boldsymbol{\Delta}\boldsymbol{w}-\lambda(\boldsymbol{w}^{\top}\boldsymbol{\Sigma}\boldsymbol{w}-1)$ 求梯度令其为零，得 $\boldsymbol{\Delta}\boldsymbol{w}=\lambda\boldsymbol{\Sigma}\boldsymbol{w}$；左乘 $\boldsymbol{w}^{\top}$ 并用归一化条件得 $\lambda=\boldsymbol{w}^{\top}\boldsymbol{\Delta}\boldsymbol{w}$，即乘子恰是「慢度」本身。再由 $\boldsymbol{\Sigma}$ 正定可白化：令 $\boldsymbol{v}=\boldsymbol{\Sigma}^{1/2}\boldsymbol{w}$，问题化为在 $\|\boldsymbol{v}\|=1$ 下最小化 $\boldsymbol{v}^{\top}\boldsymbol{\Sigma}^{-1/2}\boldsymbol{\Delta}\boldsymbol{\Sigma}^{-1/2}\boldsymbol{v}$，解是对称阵 $\boldsymbol{\Sigma}^{-1/2}\boldsymbol{\Delta}\boldsymbol{\Sigma}^{-1/2}$ 的最小特征向量，其对应特征向量族在 $\boldsymbol{\Sigma}$ 内积下正交，恰好满足 $\mathbb{E}_t(f_if_j)=\boldsymbol{w}_i^{\top}\boldsymbol{\Sigma}\boldsymbol{w}_j=0$。

    **结论**：线性 SFA 有闭式解、无需迭代：白化后取 $\boldsymbol{\Delta}$ 的最小特征向量，再依次取次小者，得到按慢排序且两两不相关的特征。$\square$

两点补充。其一，SFA 只用二阶统计量，「快慢」是协方差层面的量，所以它不能替代 ICA 的非高斯要求，只是在有次序信息时提供一个更省事的判据；实践中常先作非线性基展开（例如加入 $x_ix_j$ 这样的二次项）再跑线性 SFA，甚至层叠成深度 SFA，用于学习对平移、位姿不变的深层特征。其二，与前面几个模型不同，SFA 不定义 $p(\boldsymbol{h})$ 也就没有 $p(\boldsymbol{x})$，它是特征提取器而非生成模型——这一点与某些不含先验的 ICA 变体相同。

## 例题

!!! example "例 1.1（因子分析的协方差从哪来）"
    取 $n=2$、$d=1$，$\boldsymbol{W}=(2,1)^{\top}$、$\boldsymbol{b}=\boldsymbol{0}$、$\boldsymbol{\psi}=\mathrm{diag}(1,1)$。求 $\boldsymbol{x}$ 的协方差与两维的相关系数，并说明相关性来自何处。

??? note "解答"
    $\boldsymbol{W}\boldsymbol{W}^{\top}=\begin{pmatrix}4&2\\2&1\end{pmatrix}$，故 $\boldsymbol{\Sigma}=\begin{pmatrix}5&2\\2&2\end{pmatrix}$，相关系数 $\rho=2/\sqrt{5\cdot2}=2/\sqrt{10}\approx0.63$。

    $\det(\boldsymbol{\Sigma}-\lambda\boldsymbol{I})=(5-\lambda)(2-\lambda)-4=\lambda^2-7\lambda+6$，故特征值为 $6$ 与 $1$：唯一的因子方向被放大到 $6$，与其正交的方向只剩噪声的 $1$。两者之差全部由 $\boldsymbol{W}$ 贡献，因为给定 $h$ 后两维条件独立，观测到的任何相关都只能归因于 $h$。$\square$

!!! example "例 2.1（主方向、解释率与丢弃误差）"
    设 $\boldsymbol{\Sigma}=\begin{pmatrix}3&1\\1&3\end{pmatrix}$，取 $d=1$。求最优投影方向、解释率与最小重构误差；并说明概率 PCA 要取多大的 $\sigma^2$ 才能复现这两个特征值。

??? note "解答"
    $\lambda_1=4$、$\lambda_2=2$，特征向量 $\boldsymbol{u}_1=(1,1)^{\top}/\sqrt2$、$\boldsymbol{u}_2=(1,-1)^{\top}/\sqrt2$。故最大方差方向是 $\boldsymbol{u}_1$、方差 $4$，解释率 $4/(4+2)=2/3$，保留一维的最小重构误差是被丢弃的 $\lambda_2=2$。

    概率 PCA 的协方差为 $\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I}$，$d=1$ 时两个特征值只能是 $(\|\boldsymbol{w}\|^2+\sigma^2,\ \sigma^2)$，故要复现 $(4,2)$ 必须 $\sigma^2=2$、$\boldsymbol{W}=\sqrt{2}\,\boldsymbol{u}_1$。若取 $\sigma^2=0.5$，则特征值为 $(4,0.5)$：主方向对得上，非主方向被严重低估，模型就无法解释数据在该方向上的残余波动。$\square$

!!! example "例 3.1（峰度给出旋转方向）"
    设两分量独立、零均值、单位方差，峰度 $\kappa_i=\mathbb{E}[z_i^4]-3$。取正交混合 $y=a_1z_1+a_2z_2$（$a_1^2+a_2^2=1$），求 $\kappa(y)$；若 $\kappa_1=2$、$\kappa_2=0$，问混合角取多少时峰度最大。

??? note "解答"
    独立性使奇次项期望为零：$\mathbb{E}[y^4]=a_1^4\mathbb{E}[z_1^4]+a_2^4\mathbb{E}[z_2^4]+6a_1^2a_2^2$。又 $(a_1^2+a_2^2)^2=1$ 把交叉项与常数配平：$3(a_1^4+a_2^4)+6a_1^2a_2^2=3$，故 $\kappa(y)=a_1^4\kappa_1+a_2^4\kappa_2$。

    取 $\kappa_1=2,\kappa_2=0$ 得 $\kappa(y)=2a_1^4$，在 $a_1^2=1$ 处取最大值 $2$，即不混合时最大。于是「最大化混合后信号的峰度」会把旋转推向 $a_1\in\{-1,1\}$，把两个源分开——这正是把 ICA 写成「最大化非高斯性」的依据。反之若两个源都是高斯（$\kappa_1=\kappa_2=0$），目标恒为 $0$，任何旋转一样好，与定理 3.1 一致。$\square$

## 习题

1. 设 $s_1$ 非高斯、$s_2\sim\mathcal{N}(0,1)$，二者独立。证明 $s_2$ 与 $s_1+s_2$ 也独立，并说明这对 ICA 的可辨识性意味着什么。

2. 在概率 PCA 中证明 $\mathrm{Cov}(\boldsymbol{h}\mid\boldsymbol{x})=\sigma^2(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}$，并解释 $\sigma\to0$ 与 $\sigma$ 很大两种极限的含义。

3. 固定其余坐标后，稀疏编码的单坐标子问题为 $\min_{h}\frac12\|\boldsymbol{x}-\boldsymbol{w}h\|^2+\lambda|h|$。证明最优解是 $h^{*}=S_\lambda(\boldsymbol{w}^{\top}\boldsymbol{x})/\|\boldsymbol{w}\|^2$，并说明 $\lambda$ 足够大时 $h^{*}=0$。

??? note "习题答案"
    **1.** 高斯特征函数满足 $\varphi_{s_2}(t+u)=\varphi_{s_2}(t)\varphi_{s_2}(u)$，而 $\varphi_{s_1+s_2}(t)=\varphi_{s_1}(t)\varphi_{s_2}(t)$。于是

    $$\mathbb{E}e^{i\big(t(s_1+s_2)+us_2\big)}=\varphi_{s_1}(t)\varphi_{s_2}(t+u)=\varphi_{s_1}(t)\varphi_{s_2}(t)\varphi_{s_2}(u)=\varphi_{s_1+s_2}(t)\varphi_{s_2}(u),$$

    右端是两个边缘特征函数之积，故 $s_1+s_2$ 与 $s_2$ 独立。同一计算对 $s_1+cs_2$ 与 $s_2$ 也成立，于是 $(s_2,\ s_1+cs_2)$ 是一族都合法的分解，对应不同 $\boldsymbol{W}$ 而给出同一个 $\boldsymbol{x}$。高斯分量因此可以「任意倍数地加进别的分量」而不破坏独立性，那一维无法单独确定——这正是定理 3.2 要求分量全非高斯的理由。

    **2.** 高斯条件公式给 $\mathrm{Cov}(\boldsymbol{h}\mid\boldsymbol{x})=\boldsymbol{I}-\boldsymbol{W}^{\top}(\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}$。利用 $(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}$ 与 $\boldsymbol{W}^{\top}$ 可交换次序，得 $\boldsymbol{I}-(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}^{\top}\boldsymbol{W}=\sigma^2(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}$。$\sigma\to0$ 时它趋于零：观测一旦确定，因子不再有不确定性；$\sigma$ 很大时 $\sigma^2(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\to\boldsymbol{I}$，后验几乎等于先验，观测提供不了信息，与「噪声淹没信号」一致。

    **3.** 目标 $F(h)=\frac12\|\boldsymbol{x}\|^2-h\,\boldsymbol{w}^{\top}\boldsymbol{x}+\frac12h^2\|\boldsymbol{w}\|^2+\lambda|h|$，只有后三项含 $h$。若 $h>0$，驻点满足 $-\boldsymbol{w}^{\top}\boldsymbol{x}+h\|\boldsymbol{w}\|^2+\lambda=0$，即 $h=(\boldsymbol{w}^{\top}\boldsymbol{x}-\lambda)/\|\boldsymbol{w}\|^2$，落在正区间当且仅当 $\boldsymbol{w}^{\top}\boldsymbol{x}>\lambda$；若 $h<0$，$\lambda|h|$ 的导数为 $-\lambda$，驻点 $h=(\boldsymbol{w}^{\top}\boldsymbol{x}+\lambda)/\|\boldsymbol{w}\|^2$，落在负区间当且仅当 $\boldsymbol{w}^{\top}\boldsymbol{x}<-\lambda$；若 $|\boldsymbol{w}^{\top}\boldsymbol{x}|\le\lambda$，则 $h=0$ 处的右导数 $-\boldsymbol{w}^{\top}\boldsymbol{x}+\lambda\ge0$、左导数 $-\boldsymbol{w}^{\top}\boldsymbol{x}-\lambda\le0$，两侧都不下降，故 $h^{*}=0$。三式合起来即 $h^{*}=S_\lambda(\boldsymbol{w}^{\top}\boldsymbol{x})/\|\boldsymbol{w}\|^2$；$\boldsymbol{w}^{\top}\boldsymbol{x}$ 的绝对值不超过 $\lambda$ 时解被整块压成零，故 $\lambda$ 越大解越稀疏。

## 相关页面

- [概率分布与推断](bishop-probabilistic.md)：多元高斯、条件期望与最大似然，是本页所有闭式解的基础。
- [生成模型](bishop-generative.md)：把线性解码器换成神经网络后，同一套潜变量语言如何发展成 VAE 与扩散。
- [特征值问题的数值方法](../../math/numerical-linear-algebra/eigenvalue.md)：定理 2.1 与定理 5.1 用到的谱分解与广义特征值问题。
- [奇异值分解与低秩逼近](../../math/numerical-linear-algebra/svd.md)：PCA 的矩阵近似形式与 $\boldsymbol{W}^{+}$ 的数值计算。
- [机器学习与深度学习](index.md)：本区全部页面的阅读顺序与依赖关系。
