# 潜变量与线性因子模型

观测数据往往由少数因素驱动，但直接为 $\boldsymbol{x}\in\mathbb{R}^n$ 指定一个全协方差高斯要估计 $n(n+1)/2$ 个参数，既估不准也读不出因素。本页把这件事写成线性因子模型（linear factor model）：用 $d\ll n$ 维相互独立的潜变量（latent variable）经线性映射加噪声生成观测，再看潜变量先验取高斯、非高斯、重尾，或改用时间慢变判据时分别能恢复什么。结论落在协方差的低秩加对角结构、后验与最大后验编码的计算，以及可辨识性由先验决定这一判断上。

!!! tip "前置与后续"
    前置：多元高斯与条件期望见[概率分布与推断](bishop-probabilistic.md)，对称阵的谱分解见[特征值问题的数值方法](../../math/numerical-linear-algebra/eigenvalue.md)；本区索引见[机器学习](index.md)。
    后续：[近似推断与配分函数](approximate-inference.md)处理一般潜变量模型的后验与下界，[生成模型](bishop-generative.md)把线性解码器换成神经网络。

## 1. 线性因子模型：数据与假设

观测 $\boldsymbol{x}\in\mathbb{R}^{n}$ 的各维往往一起变化，而真正独立的因素可能只有 $d$ 个。线性因子模型用少数潜变量解释这些共同变化，把协方差参数从 $n(n+1)/2$ 降到 $nd+n$。

!!! abstract "定义 1.1（线性因子模型）"
    设潜变量先验因子化，即 $p(\boldsymbol{h})=\prod_{i=1}^{d}p(h_i)$，观测由线性解码器加噪声生成。其中 $\boldsymbol{h}\in\mathbb{R}^{d}$ 为潜变量，$\boldsymbol{W}\in\mathbb{R}^{n\times d}$ 的每一列是一个因子方向（记第 $i$ 列为 $\boldsymbol{w}_i$），$\boldsymbol{b}\in\mathbb{R}^{n}$ 为偏置，$\boldsymbol{\psi}=\mathrm{diag}(\sigma_1^2,\dots,\sigma_n^2)$ 为噪声协方差，则
    
    $$\boldsymbol{h}\sim p(\boldsymbol{h}),\qquad \boldsymbol{x}=\boldsymbol{W}\boldsymbol{h}+\boldsymbol{b}+\boldsymbol{\epsilon},\qquad \boldsymbol{\epsilon}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{\psi}).$$
    
给定 $\boldsymbol{h}$ 后各观测维条件独立，因此维度间的所有相关都只能来自 $\boldsymbol{h}$；$\boldsymbol{\psi}$ 只吸收每维自己的噪声。

!!! abstract "定理 1.1（边缘分布与低秩协方差）"
    在定义 1.1 中取 $\boldsymbol{h}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，且 $\boldsymbol{h}$ 与 $\boldsymbol{\epsilon}$ 独立，则
    
    $$\boldsymbol{x}\sim\mathcal{N}\big(\boldsymbol{x};\ \boldsymbol{b},\ \boldsymbol{W}\boldsymbol{W}^{\top}+\boldsymbol{\psi}\big).$$

??? note "证明"
    **要证**：$\boldsymbol{x}$ 的边缘分布是均值为 $\boldsymbol{b}$、协方差为 $\boldsymbol{W}\boldsymbol{W}^{\top}+\boldsymbol{\psi}$ 的高斯。
    
    **已知**：$\boldsymbol{h}$ 与 $\boldsymbol{\epsilon}$ 独立，$\mathrm{Cov}(\boldsymbol{h})=\boldsymbol{I}$，$\mathrm{Cov}(\boldsymbol{\epsilon})=\boldsymbol{\psi}$；独立高斯向量的仿射变换仍为高斯，且 $\mathrm{Cov}(\boldsymbol{A}\boldsymbol{z})=\boldsymbol{A}\mathrm{Cov}(\boldsymbol{z})\boldsymbol{A}^{\top}$。
    
    **第一步（整体仍是高斯）**：$\boldsymbol{x}$ 是独立高斯向量 $(\boldsymbol{h},\boldsymbol{\epsilon})$ 的仿射函数，故仍服从高斯，只需定出均值与协方差。
    
    **第二步（定均值与协方差）**：$\mathbb{E}[\boldsymbol{x}]=\boldsymbol{W}\mathbb{E}[\boldsymbol{h}]+\boldsymbol{b}=\boldsymbol{b}$；$\mathrm{Cov}(\boldsymbol{x})=\boldsymbol{W}\mathrm{Cov}(\boldsymbol{h})\boldsymbol{W}^{\top}+\mathrm{Cov}(\boldsymbol{\epsilon})=\boldsymbol{W}\boldsymbol{W}^{\top}+\boldsymbol{\psi}$，交叉项因独立而消失。
    
    **结论**：协方差恰为“秩不超过 $d$ 的低秩项加对角项”，$d$ 控制能表达的相关结构，$\boldsymbol{\psi}$ 吸收各维独立的噪声。$\square$

这个分解把方差拆成两部分：$\boldsymbol{W}\boldsymbol{W}^{\top}$ 负责维度之间的相关，$\boldsymbol{\psi}$ 只落在对角线上。它同时暴露一个缺口：对任意正交阵 $\boldsymbol{Q}$，用 $\boldsymbol{W}\boldsymbol{Q}^{\top}$ 配 $\boldsymbol{Q}\boldsymbol{h}$ 给出同一个 $\boldsymbol{x}$，因为 $\boldsymbol{Q}\boldsymbol{h}$ 仍是标准高斯；因子方向只能确定到正交旋转，参数中至少剩 $d(d-1)/2$ 个冗余。

## 2. 概率主成分分析：噪声同方差与主子空间

因子分析（factor analysis）允许每个观测维有各自的噪声方差 $\sigma_i^2$；把这 $n$ 个方差换成一个标量 $\sigma^2$，就得到概率主成分分析（probabilistic PCA，PPCA）。这不是无害的简化：模型从此只承认数据落在一个 $d$ 维子空间附近，而那个子空间恰好就是经典主成分分析（principal component analysis，PCA）的主子空间。

!!! abstract "定义 2.1（概率主成分分析）"
    在定义 1.1 中取 $\boldsymbol{\psi}=\sigma^2\boldsymbol{I}$、$\boldsymbol{h}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，并把噪声写成 $\boldsymbol{\epsilon}=\sigma\boldsymbol{z}$，$\boldsymbol{z}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，则
    
    $$\boldsymbol{x}=\boldsymbol{W}\boldsymbol{h}+\boldsymbol{b}+\sigma\boldsymbol{z},\qquad \boldsymbol{x}\sim\mathcal{N}\big(\boldsymbol{b},\ \boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^{2}\boldsymbol{I}\big).$$
    
$\boldsymbol{W}$ 的列仍张成主子空间；与经典 PCA 不同，这里能对每个 $\boldsymbol{x}$ 写出密度、计算似然。

!!! abstract "定理 2.1（PCA 的最优子空间）"
    设数据已中心化，$\boldsymbol{\Sigma}=\mathbb{E}[\boldsymbol{x}\boldsymbol{x}^{\top}]$ 的特征值为 $\lambda_1\ge\cdots\ge\lambda_n\ge0$，对应单位正交特征向量 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_n$。则对任意 $n\times d$ 列正交阵 $\boldsymbol{B}$（$\boldsymbol{B}^{\top}\boldsymbol{B}=\boldsymbol{I}_d$），
    
    $$\max_{\|\boldsymbol{u}\|=1}\mathbb{E}\big[(\boldsymbol{u}^{\top}\boldsymbol{x})^2\big]=\lambda_1,\qquad \min_{\boldsymbol{B}^{\top}\boldsymbol{B}=\boldsymbol{I}_d}\mathbb{E}\big\|\boldsymbol{x}-\boldsymbol{B}\boldsymbol{B}^{\top}\boldsymbol{x}\big\|^2=\sum_{i>d}\lambda_i,$$
    
    最优解分别取 $\boldsymbol{u}=\boldsymbol{u}_1$ 与 $\boldsymbol{B}=[\boldsymbol{u}_1,\dots,\boldsymbol{u}_d]$；解释率为 $\sum_{i\le d}\lambda_i/\sum_i\lambda_i$。

??? note "证明"
    **要证**：单方向投影方差的最大值是 $\lambda_1$，$d$ 维正交投影的最小误差是 $\sum_{i>d}\lambda_i$。
    
    **已知**：$\boldsymbol{\Sigma}=\sum_i\lambda_i\boldsymbol{u}_i\boldsymbol{u}_i^{\top}$，$\{\boldsymbol{u}_i\}$ 单位正交；对中心化数据，投影 $\boldsymbol{P}=\boldsymbol{B}\boldsymbol{B}^{\top}$ 满足 $\mathbb{E}\|\boldsymbol{x}-\boldsymbol{P}\boldsymbol{x}\|^2=\mathrm{tr}\big((\boldsymbol{I}-\boldsymbol{P})\boldsymbol{\Sigma}\big)$，且 $\mathrm{tr}(\boldsymbol{P}\boldsymbol{\Sigma})=\mathrm{tr}(\boldsymbol{B}^{\top}\boldsymbol{\Sigma}\boldsymbol{B})$。
    
    **第一步（误差转成最大化迹）**：$\mathbb{E}\|\boldsymbol{x}-\boldsymbol{P}\boldsymbol{x}\|^2=\sum_i\lambda_i-\mathrm{tr}(\boldsymbol{B}^{\top}\boldsymbol{\Sigma}\boldsymbol{B})$，故最小化误差等价于最大化 $\mathrm{tr}(\boldsymbol{B}^{\top}\boldsymbol{\Sigma}\boldsymbol{B})$。
    
    **第二步（摊到特征基上）**：把 $\boldsymbol{B}$ 的第 $j$ 列写成 $\boldsymbol{b}_j=\sum_ic_{ji}\boldsymbol{u}_i$，记 $\boldsymbol{C}$ 为第 $j$ 列是 $(c_{1j},\dots,c_{nj})^{\top}$ 的矩阵。列单位正交即 $\boldsymbol{C}^{\top}\boldsymbol{C}=\boldsymbol{I}_d$，故 $\boldsymbol{C}\boldsymbol{C}^{\top}$ 是秩 $d$ 的正交投影，其对角元 $v_i=\sum_jc_{ji}^2$ 满足 $0\le v_i\le1$ 且 $\sum_iv_i=d$；于是 $\mathrm{tr}(\boldsymbol{B}^{\top}\boldsymbol{\Sigma}\boldsymbol{B})=\sum_iv_i\lambda_i$。
    
    **第三步（上界约束下的极大）**：约束 $0\le v_i\le1$、$\sum_iv_i=d$ 是把 $d$ 个单位质量分给 $n$ 个位置且每个位置至多 $1$；由于 $\lambda_i$ 递减，把前 $d$ 个位置各取 $1$ 得最大，上界 $\sum_{i\le d}\lambda_i$ 由 $\boldsymbol{B}=[\boldsymbol{u}_1,\dots,\boldsymbol{u}_d]$ 取到。令 $d=1$ 即得 $\max_{\|\boldsymbol{u}\|=1}\boldsymbol{u}^{\top}\boldsymbol{\Sigma}\boldsymbol{u}=\lambda_1$。
    
    **结论**：最小重构误差恰是丢弃特征值之和，最优子空间由最大的 $d$ 个特征向量张成。$\square$

!!! abstract "定理 2.2（给定观测的因子后验）"
    设 $\boldsymbol{W}$ 列满秩，$\boldsymbol{x}=\boldsymbol{W}\boldsymbol{h}+\boldsymbol{b}+\sigma\boldsymbol{z}$。则给定 $\boldsymbol{x}$ 后，$\boldsymbol{h}$ 的后验为高斯，均值与协方差为
    
    $$\mathbb{E}[\boldsymbol{h}\mid\boldsymbol{x}]=\big(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I}\big)^{-1}\boldsymbol{W}^{\top}(\boldsymbol{x}-\boldsymbol{b}),\qquad \mathrm{Cov}(\boldsymbol{h}\mid\boldsymbol{x})=\sigma^2\big(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I}\big)^{-1}.$$
    
    当 $\sigma\to0$ 时，均值趋于 $\boldsymbol{W}^{+}(\boldsymbol{x}-\boldsymbol{b})$，其中 $\boldsymbol{W}^{+}=(\boldsymbol{W}^{\top}\boldsymbol{W})^{-1}\boldsymbol{W}^{\top}$；协方差趋于 $\boldsymbol{0}$。

??? note "推导"
    **目标**：推出上述后验均值、后验协方差以及 $\sigma\to0$ 时的极限。
    
    **已知**：联合高斯下 $\mathbb{E}[\boldsymbol{h}\mid\boldsymbol{x}]=\mathrm{Cov}(\boldsymbol{h},\boldsymbol{x})\mathrm{Cov}(\boldsymbol{x})^{-1}(\boldsymbol{x}-\boldsymbol{b})$，$\mathrm{Cov}(\boldsymbol{h},\boldsymbol{x})=\boldsymbol{W}^{\top}$，$\mathrm{Cov}(\boldsymbol{x})=\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I}$；$(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}^{\top}=\boldsymbol{W}^{\top}(\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I})^{-1}$。
    
    **第一步（代入并换成小矩阵的逆）**：$\mathbb{E}[\boldsymbol{h}\mid\boldsymbol{x}]=\boldsymbol{W}^{\top}(\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I})^{-1}(\boldsymbol{x}-\boldsymbol{b})=(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}^{\top}(\boldsymbol{x}-\boldsymbol{b})$，把 $n\times n$ 的逆换成 $d\times d$ 的逆。
    
    **第二步（取极限得投影）**：$\sigma\to0$ 时 $(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\to(\boldsymbol{W}^{\top}\boldsymbol{W})^{-1}$，故均值趋于 $\boldsymbol{W}^{+}(\boldsymbol{x}-\boldsymbol{b})$，即 $\boldsymbol{x}-\boldsymbol{b}$ 在 $\boldsymbol{W}$ 列空间上的正交投影所对应的因子坐标。
    
    **第三步（后验协方差）**：$\mathrm{Cov}(\boldsymbol{h}\mid\boldsymbol{x})=\boldsymbol{I}-\boldsymbol{W}^{\top}(\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}=\boldsymbol{I}-(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}^{\top}\boldsymbol{W}=\sigma^2(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\to\boldsymbol{0}$。
    
    **结论**：噪声同方差趋于零时，后验塌缩成 $\boldsymbol{W}^{+}(\boldsymbol{x}-\boldsymbol{b})$ 一点；$\sigma$ 有限时后验仍有不确定性。$\square$

因此 PCA 可以看作两步：先用定理 2.1 找子空间，再由定理 2.2 看到它是 PPCA 的零噪声极限；有限 $\sigma^2$ 让模型对子空间外的数据保留概率，可用来比较不同 $d$ 的似然。特征分解与广义特征值的做法见[特征值问题的数值方法](../../math/numerical-linear-algebra/eigenvalue.md)，矩阵近似形式见[奇异值分解与低秩逼近](../../math/numerical-linear-algebra/svd.md)。

## 3. 独立成分分析：非高斯与可辨识性

PCA 只用二阶统计量，把数据解到互不相关为止；但互不相关弱于独立，只有联合高斯时二者等价。独立成分分析（independent component analysis，ICA）要求更强：找到可逆 $\boldsymbol{W}$，使 $\boldsymbol{x}=\boldsymbol{W}\boldsymbol{h}$ 中的 $\boldsymbol{h}$ 各分量统计独立。

!!! abstract "定义 3.1（独立成分分析）"
    设观测由 $\boldsymbol{x}=\boldsymbol{W}\boldsymbol{h}$ 生成，其中 $\boldsymbol{W}$ 为可逆方阵，$\boldsymbol{h}$ 的分量相互独立且先验因子化。目标是从数据估计 $\boldsymbol{W}$（等价地估计 $\boldsymbol{W}^{-1}$），使变换后的分量相互独立；可辨识性只要求到置换与逐分量缩放。

与概率主成分分析不同，这里没有噪声项，解码是确定性的。

!!! abstract "定理 3.1（高斯先验下不可辨识）"
    若 $\boldsymbol{h}\sim\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$，则对任意正交阵 $\boldsymbol{Q}$，取 $\boldsymbol{W}'=\boldsymbol{W}\boldsymbol{Q}^{\top}$、$\boldsymbol{h}'=\boldsymbol{Q}\boldsymbol{h}$ 给出同一个 $\boldsymbol{x}$，且 $\boldsymbol{h}'$ 的分量仍独立、先验仍是 $\mathcal{N}(\boldsymbol{0},\boldsymbol{I})$。

??? note "证明"
    **要证**：非恒等正交旋转后的 $\boldsymbol{h}'$ 仍满足 ICA 的全部前提，而 $\boldsymbol{W}'\ne\boldsymbol{W}$。
    
    **已知**：$\boldsymbol{h}$ 的分量独立同是标准高斯；$\boldsymbol{Q}^{\top}\boldsymbol{Q}=\boldsymbol{I}$；高斯向量线性变换后仍高斯，协方差按 $\boldsymbol{A}\mathrm{Cov}(\boldsymbol{z})\boldsymbol{A}^{\top}$ 变换。
    
    **第一步（求 $\boldsymbol{h}'$ 的分布）**：$\boldsymbol{Q}\boldsymbol{h}$ 是高斯的，均值 $\boldsymbol{0}$、协方差 $\boldsymbol{Q}\boldsymbol{I}\boldsymbol{Q}^{\top}=\boldsymbol{I}$。
    
    **第二步（独立性与同一个 $\boldsymbol{x}$）**：协方差为 $\boldsymbol{I}$ 的高斯密度等于 $\prod_i(2\pi)^{-1/2}e^{-h_i'^2/2}$，即各分量独立；同时 $\boldsymbol{W}'\boldsymbol{h}'=\boldsymbol{W}\boldsymbol{Q}^{\top}\boldsymbol{Q}\boldsymbol{h}=\boldsymbol{W}\boldsymbol{h}=\boldsymbol{x}$。
    
    **结论**：除恒等旋转外，任意正交 $\boldsymbol{Q}$ 都给出合法且不同的解；$\boldsymbol{W}$ 在数据白化之后仍剩一个任意的正交旋转，$d(d-1)/2$ 维自由度无法由数据裁决。$\square$

!!! abstract "引理 3.1（重叠分量必为高斯）"
    设 $h_1,\dots,h_m$ 相互独立，$\boldsymbol{a},\boldsymbol{b}\in\mathbb{R}^{m}$，且 $y_1=\boldsymbol{a}^{\top}\boldsymbol{h}$ 与 $y_2=\boldsymbol{b}^{\top}\boldsymbol{h}$ 独立。若某个 $i$ 满足 $a_ib_i\ne0$，则 $h_i$ 服从高斯分布。

??? note "证明"
    **要证**：两个线性组合独立时，被二者同时以非零系数使用的分量必为高斯。
    
    **已知**：独立等价于特征函数分解 $\varphi_{y_1,y_2}(t_1,t_2)=\varphi_{y_1}(t_1)\varphi_{y_2}(t_2)$；独立变量之和的特征函数是各特征函数之积；记 $\varphi_i$ 为 $h_i$ 的特征函数，$\varPsi_i=\log\varphi_i$ 在原点邻域解析，解析函数为常数则导数为零。
    
    **第一步（写出恒等式）**：由特征函数分解与独立性得 $\prod_i\varphi_i(a_it_1+b_it_2)=\prod_i\varphi_i(a_it_1)\prod_i\varphi_i(b_it_2)$，两端取对数后右端只是 $g(t_1)+k(t_2)$ 的形式。
    
    **第二步（二阶混合偏导）**：对 $t_1,t_2$ 各求一次偏导，右端交叉项为零，故 $\sum_i a_ib_i\varPsi_i''(a_it_1+b_it_2)=0$ 恒成立。若只有两个下标使 $a_ib_i\ne0$，这就是 $c_1f(L_1)+c_2g(L_2)=0$，其中 $L_1,L_2$ 是不成比例的线性式；再对 $t_1,t_2$ 求导得到关于 $f'(L_1),g'(L_2)$ 的二元方程组，系数行列式为 $c_1c_2(a_1b_2-a_2b_1)\ne0$，故 $f'\equiv g'\equiv0$，$\varPsi_i''$ 为常数，$\varphi_i$ 是高斯特征函数。
    
    **结论**：$a_ib_i\ne0$ 的分量只能是高斯；系数多于两个时，对同一恒等式按线性式分组、逐组重复第二步，即可排除每个重叠分量。$\square$

!!! abstract "定理 3.2（非高斯情形的可辨识性）"
    设 $\boldsymbol{h}$ 各分量独立且都非高斯，$\boldsymbol{W}$ 可逆；若另一个无噪声分解 $\boldsymbol{x}=\boldsymbol{W}'\boldsymbol{h}'$ 也满足同样前提，则 $\boldsymbol{W}'=\boldsymbol{W}\boldsymbol{P}\boldsymbol{D}$，其中 $\boldsymbol{P}$ 为置换阵、$\boldsymbol{D}$ 为可逆对角阵。

??? note "证明"
    **要证**：两个合法混合矩阵只差置换与逐分量缩放。
    
    **已知**：$\boldsymbol{W}\boldsymbol{h}=\boldsymbol{W}'\boldsymbol{h}'$，故 $\boldsymbol{A}=\boldsymbol{W}^{-1}\boldsymbol{W}'$ 可逆且 $\boldsymbol{h}'=\boldsymbol{A}^{-1}\boldsymbol{h}$；$\boldsymbol{h}'$ 的分量两两独立；$\boldsymbol{h}$ 的分量全非高斯；引理 3.1。
    
    **第一步（写成 $\boldsymbol{h}$ 的线性组合）**：$\boldsymbol{h}'$ 的第 $k$ 个分量是 $\sum_i(\boldsymbol{A}^{-1})_{ki}h_i$。固定 $k\ne l$，$h'_k$ 与 $h'_l$ 独立，对这两个组合用引理 3.1：只要某个 $i$ 同时满足 $(\boldsymbol{A}^{-1})_{ki}\ne0$ 与 $(\boldsymbol{A}^{-1})_{li}\ne0$，$h_i$ 就必须是高斯，与“全非高斯”冲突；故这样的 $i$ 一个也不存在。
    
    **第二步（稀疏的可逆阵只能是置换乘缩放）**：于是 $\boldsymbol{A}^{-1}$ 的每一列至多一个非零元；又 $\boldsymbol{A}^{-1}$ 可逆，每列必须恰有一个非零元且各行恰有一个，否则行列式为零。故 $\boldsymbol{A}^{-1}$ 是置换乘对角阵，$\boldsymbol{A}$ 亦然，于是 $\boldsymbol{W}'=\boldsymbol{W}\boldsymbol{P}\boldsymbol{D}$。
    
    **结论**：无高斯分量时 ICA 的解在“置换 + 缩放”的等价类里唯一；尺度不可辨是结构性的：把 $h_i$ 乘 $c$、$\boldsymbol{W}$ 第 $i$ 列除 $c$，$\boldsymbol{x}$ 不变。$\square$

定理 3.1 与定理 3.2 合起来给出 ICA 的判据：数据白化后仍有旋转自由度，只有非高斯分量能把它定住；解出的是源方向，但源信号的尺度与次序仍由数据无法确定。实践中常先白化数据，再在正交阵中按非高斯性准则旋转。

## 4. 稀疏编码：重尾先验与 $L_1$ 编码

独立成分分析对先验只要求非高斯；稀疏编码（sparse coding）把这一要求具体化为零点附近尖峰、尾部很重的先验。于是推断时多数分量被推进到零，只有少数激活；当 $d>n$ 时，$\boldsymbol{W}$ 的列构成一本过完备字典，每个 $\boldsymbol{x}$ 只用少数原子拼出。

!!! abstract "定义 4.1（稀疏编码）"
    取各向同性高斯噪声（精度 $\beta$）与因子化的重尾先验：拉普拉斯先验（惩罚强度 $\lambda$），或 $t$ 分布先验（自由度 $\nu$）。
    
    $$p(\boldsymbol{x}\mid\boldsymbol{h})=\mathcal{N}\big(\boldsymbol{x};\boldsymbol{W}\boldsymbol{h}+\boldsymbol{b},\beta^{-1}\boldsymbol{I}\big),\qquad p(h_i)\propto e^{-\frac{\lambda}{2}|h_i|}\ \text{或}\ p(h_i)\propto\Big(1+\frac{h_i^2}{\nu}\Big)^{-\frac{\nu+1}{2}},$$
    
编码不是固定函数，而是优化问题的解，称为非参数编码器；下文的 $\|\cdot\|_1$、$\|\cdot\|_2$ 分别记 $\ell_1$、$\ell_2$ 范数。

!!! abstract "定理 4.1（MAP 编码等价于 $L_1$ 正则最小二乘）"
    在定义 4.1 的拉普拉斯先验下，最大后验（maximum a posteriori，MAP）码 $\boldsymbol{h}^{*}=\arg\max_{\boldsymbol{h}}p(\boldsymbol{h}\mid\boldsymbol{x})$ 满足
    
    $$\boldsymbol{h}^{*}=\arg\min_{\boldsymbol{h}}\ \lambda\|\boldsymbol{h}\|_1+\beta\|\boldsymbol{x}-\boldsymbol{W}\boldsymbol{h}-\boldsymbol{b}\|_2^2.$$

??? note "推导"
    **目标**：证明 MAP 码与上述 $L_1$ 正则最小二乘的解相同。
    
    **已知**：$p(\boldsymbol{h}\mid\boldsymbol{x})\propto p(\boldsymbol{x}\mid\boldsymbol{h})p(\boldsymbol{h})$；$\log\mathcal{N}(\boldsymbol{x};\boldsymbol{W}\boldsymbol{h}+\boldsymbol{b},\beta^{-1}\boldsymbol{I})=-\frac{\beta}{2}\|\boldsymbol{x}-\boldsymbol{W}\boldsymbol{h}-\boldsymbol{b}\|_2^2+\text{常数}$；$\log p(h_i)=-\frac{\lambda}{2}|h_i|+\text{常数}$。
    
    **第一步（取负对数）**：$\arg\max_{\boldsymbol{h}}\log p(\boldsymbol{h}\mid\boldsymbol{x})=\arg\min_{\boldsymbol{h}}\big[\frac{\beta}{2}\|\boldsymbol{x}-\boldsymbol{W}\boldsymbol{h}-\boldsymbol{b}\|_2^2+\frac{\lambda}{2}\|\boldsymbol{h}\|_1\big]$，与 $\boldsymbol{h}$ 无关的常数项丢弃。
    
    **第二步（乘正常数不改变解）**：两端同乘 $2$ 即得定理中的目标；两个超参数只通过比值 $\lambda/\beta$ 影响解，实践中常固定 $\beta=1$ 只调 $\lambda$。
    
    **结论**：高斯似然贡献平方误差项，拉普拉斯先验贡献 $L_1$ 项；$L_1$ 在零点不可导，是解会精确等于零而非仅仅变小的来源。$\square$

固定 $\boldsymbol{W}$ 后，目标对 $\boldsymbol{h}$ 是凸的；把目标除以 $\beta$ 并记 $\mu=\lambda/\beta$，可归一化为 $\frac12\|\boldsymbol{x}-\boldsymbol{W}\boldsymbol{h}-\boldsymbol{b}\|_2^2+\mu\|\boldsymbol{h}\|_1$。坐标下降每次只动一个 $h_i$，把其余项收进残差 $\boldsymbol{r}=\boldsymbol{x}-\boldsymbol{b}-\sum_{j\ne i}\boldsymbol{w}_jh_j$，单坐标子问题有闭式解

$$h_i\leftarrow\frac{S_\mu\big(\boldsymbol{w}_i^{\top}\boldsymbol{r}\big)}{\|\boldsymbol{w}_i\|^2},\qquad S_\mu(z)=\mathrm{sgn}(z)\max(|z|-\mu,0).$$

$S_\mu$ 把绝对值不超过 $\mu$ 的输入直接压成 $0$，稀疏由此而来。重尾即非高斯，ICA 的可辨识性结论照旧适用；代价是编码需要迭代求解，无法像自编码器那样一次前向给出。

## 5. 慢特征分析：时间判据与模型边界

前四节都由 $p(\boldsymbol{h})$ 的形状决定解出什么特征。慢特征分析（slow feature analysis，SFA）换一条路：它不假设潜空间上的分布形状，而用数据随时间变化的快慢作为判据。语义因素往往变化慢，而像素级测量变化快，于是“变化慢”成为“稳定特征”的代理。

!!! abstract "定义 5.1（慢特征分析）"
    设时间序列 $\{\boldsymbol{x}^{(t)}\}$ 已去均值，$\mathbb{E}_t$ 表示对时间下标取平均，特征取线性映射 $f_i(\boldsymbol{x})=\boldsymbol{a}_i^{\top}\boldsymbol{x}$。依次求解
    
    $$\min_{\boldsymbol{a}_i}\ \mathbb{E}_t\big(f_i(\boldsymbol{x}^{(t+1)})-f_i(\boldsymbol{x}^{(t)})\big)^2\quad\text{s.t.}\quad \mathbb{E}_tf_i^2=1,\ \ \forall j<i:\ \mathbb{E}_t(f_if_j)=0,$$
    
单位方差约束排除零解，两两不相关约束防止每条特征重复抓同一条最慢信号。

!!! abstract "定理 5.1（线性 SFA 的闭式解）"
    记 $\boldsymbol{\Sigma}=\mathbb{E}_t[\boldsymbol{x}^{(t)}\boldsymbol{x}^{(t)\top}]$ 与 $\boldsymbol{\Delta}=\mathbb{E}_t\big[(\boldsymbol{x}^{(t+1)}-\boldsymbol{x}^{(t)})(\boldsymbol{x}^{(t+1)}-\boldsymbol{x}^{(t)})^{\top}\big]$。则上述问题的解是广义特征值问题 $\boldsymbol{\Delta}\boldsymbol{a}=\lambda\boldsymbol{\Sigma}\boldsymbol{a}$ 的特征向量（本节 $\lambda$ 表慢度），按 $\lambda$ 由小到大排列即按慢到快；若先把数据白化到 $\boldsymbol{\Sigma}=\boldsymbol{I}$，就化为求 $\boldsymbol{\Delta}$ 的最小特征向量。

??? note "推导"
    **目标**：在单位方差与两两不相关约束下，证明最慢方向是 $\boldsymbol{\Delta}\boldsymbol{a}=\lambda\boldsymbol{\Sigma}\boldsymbol{a}$ 的特征向量。
    
    **已知**：$\mathbb{E}_t(f_i(\boldsymbol{x}^{(t+1)})-f_i(\boldsymbol{x}^{(t)}))^2=\boldsymbol{a}_i^{\top}\boldsymbol{\Delta}\boldsymbol{a}_i$，$\mathbb{E}_tf_i^2=\boldsymbol{a}_i^{\top}\boldsymbol{\Sigma}\boldsymbol{a}_i$；$\boldsymbol{\Sigma},\boldsymbol{\Delta}$ 对称半正定且 $\boldsymbol{\Sigma}$ 正定；拉格朗日乘子法。
    
    **第一步（目标与约束都成二次型）**：单位方差约束把目标变成商 $\boldsymbol{a}^{\top}\boldsymbol{\Delta}\boldsymbol{a}/\boldsymbol{a}^{\top}\boldsymbol{\Sigma}\boldsymbol{a}$；固定分母为 $1$ 时，最小化商就是最小化分子。
    
    **第二步（拉格朗日求驻点）**：对 $\mathcal{L}=\boldsymbol{a}^{\top}\boldsymbol{\Delta}\boldsymbol{a}-\lambda(\boldsymbol{a}^{\top}\boldsymbol{\Sigma}\boldsymbol{a}-1)$ 求梯度并令其为零，得 $\boldsymbol{\Delta}\boldsymbol{a}=\lambda\boldsymbol{\Sigma}\boldsymbol{a}$；左乘 $\boldsymbol{a}^{\top}$ 得 $\lambda=\boldsymbol{a}^{\top}\boldsymbol{\Delta}\boldsymbol{a}$，即乘子就是慢度。
    
    **第三步（白化与正交性）**：令 $\boldsymbol{v}=\boldsymbol{\Sigma}^{1/2}\boldsymbol{a}$，问题化为在 $\|\boldsymbol{v}\|=1$ 下最小化 $\boldsymbol{v}^{\top}\boldsymbol{\Sigma}^{-1/2}\boldsymbol{\Delta}\boldsymbol{\Sigma}^{-1/2}\boldsymbol{v}$。该对称阵的特征向量给出解，且不同特征值对应的解在 $\boldsymbol{\Sigma}$ 内积下正交，即 $\mathbb{E}_t(f_if_j)=\boldsymbol{a}_i^{\top}\boldsymbol{\Sigma}\boldsymbol{a}_j=0$；按特征值从小到大依次取即得慢到快的排序。
    
    **结论**：线性 SFA 有闭式解，无需迭代；先白化再取 $\boldsymbol{\Delta}$ 的最小特征向量即可。$\square$

慢特征分析只用二阶统计量，不能替代 ICA 的非高斯要求；它的优势在于有次序信息时可以把“稳定”直接写成优化目标。与前面几个模型不同，SFA 不定义 $p(\boldsymbol{h})$，也没有 $p(\boldsymbol{x})$，因此它是特征提取器而非生成模型。

把这些模型并排看，差别只在潜变量先验或判据：高斯先验保旋转但丢方向，非高斯先验定方向但丢尺度，重尾先验让编码稀疏，时间判据把稳定性变成可优化目标。共性代价是后验与边缘似然在高维下难算，这正是后续近似推断的动机。

## 例题

!!! example "例 2.1（数值：主方向、解释率与丢弃误差）"
    设 $\boldsymbol{\Sigma}=\begin{pmatrix}3&1\\1&3\end{pmatrix}$，取 $d=1$。求最优投影方向、解释率和最小重构误差；再说明 PPCA 取多大的 $\sigma^2$ 才能复现这两个特征值。

??? note "解答"
    **求解**：最优投影方向、解释率、最小重构误差，以及能复现两个特征值的 PPCA 参数。
    
    $\lambda_1=4$、$\lambda_2=2$，特征向量 $\boldsymbol{u}_1=(1,1)^{\top}/\sqrt2$、$\boldsymbol{u}_2=(1,-1)^{\top}/\sqrt2$。故最大方差方向是 $\boldsymbol{u}_1$，解释率为 $4/(4+2)=2/3$，保留一维的最小重构误差是被丢弃的 $\lambda_2=2$。
    
    PPCA 的协方差为 $\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I}$，$d=1$ 时两个特征值只能是 $(\|\boldsymbol{w}_1\|^2+\sigma^2,\ \sigma^2)$，故要复现 $(4,2)$ 必须 $\sigma^2=2$、唯一的载荷列取 $\sqrt{2}\,\boldsymbol{u}_1$。若取 $\sigma^2=0.5$，则载荷列为 $\sqrt{3.5}\,\boldsymbol{u}_1$ 时特征值为 $(4,0.5)$：主方向对得上，非主方向被严重低估，模型无法解释数据在该方向上的残余波动。$\square$

!!! example "例 3.1（比较：峰度与旋转方向）"
    设两分量 $h_1,h_2$ 独立、零均值、单位方差，超额峰度 $\kappa_i=\mathbb{E}[h_i^4]-3$。取正交混合 $y=a_1h_1+a_2h_2$，$a_1^2+a_2^2=1$。求 $\kappa(y)$；若 $\kappa_1=2$、$\kappa_2=0$，问系数取何值时峰度最大？

??? note "解答"
    **求解**：$\kappa(y)$ 的表达式，以及给定峰度下使 $\kappa(y)$ 最大的混合方向。
    
    独立性使奇次项期望为零：$\mathbb{E}[y^4]=a_1^4\mathbb{E}[h_1^4]+a_2^4\mathbb{E}[h_2^4]+6a_1^2a_2^2$。又 $(a_1^2+a_2^2)^2=1$ 把交叉项与常数配平：$3(a_1^4+a_2^4)+6a_1^2a_2^2=3$，故 $\kappa(y)=a_1^4\kappa_1+a_2^4\kappa_2$。
    
    取 $\kappa_1=2,\kappa_2=0$ 得 $\kappa(y)=2a_1^4$，在 $a_1^2=1$ 处取最大值 $2$，即不混合时最大。于是“最大化混合后信号的峰度”会把旋转推向 $a_1\in\{-1,1\}$，把两个源分开；若两个源都是高斯，目标恒为 $0$，任何旋转一样好，与定理 3.1 一致。$\square$

## 习题

1. 设 $h_1$ 非高斯、$h_2\sim\mathcal{N}(0,1)$，二者独立。证明 $h_2$ 与 $h_1+h_2$ 也独立，并说明这对 ICA 的可辨识性意味着什么。

2. 设 $\boldsymbol{W}$ 列满秩。证明 $\mathrm{Cov}(\boldsymbol{h}\mid\boldsymbol{x})=\sigma^2(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}$，并说明 $\sigma\to0$ 与 $\sigma$ 很大两种极限的含义；再取 $n=d=1$、$\boldsymbol{W}=2$、$\sigma^2=1$、$x-b=3$ 算出后验均值与方差。

??? note "习题答案"
    **1.** 高斯特征函数满足 $\varphi_{h_2}(t+u)=\varphi_{h_2}(t)\varphi_{h_2}(u)$，而 $\varphi_{h_1+h_2}(t)=\varphi_{h_1}(t)\varphi_{h_2}(t)$。于是
    
    $$\mathbb{E}e^{i\big(t(h_1+h_2)+uh_2\big)}=\varphi_{h_1}(t)\varphi_{h_2}(t+u)=\varphi_{h_1}(t)\varphi_{h_2}(t)\varphi_{h_2}(u)=\varphi_{h_1+h_2}(t)\varphi_{h_2}(u),$$
    
    右端是两个边缘特征函数之积，故 $h_1+h_2$ 与 $h_2$ 独立。同一计算对 $h_1+ch_2$ 与 $h_2$ 也成立，于是 $(h_2,\ h_1+ch_2)$ 是一族都合法的分解，对应不同 $\boldsymbol{W}$ 而给出同一个 $\boldsymbol{x}$。高斯分量因此可以“任意倍数地加进别的分量”而不破坏独立性，那一维无法单独确定——这正是定理 3.2 要求分量全非高斯的理由。
    
    **2.** 高斯条件公式给 $\mathrm{Cov}(\boldsymbol{h}\mid\boldsymbol{x})=\boldsymbol{I}-\boldsymbol{W}^{\top}(\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}$。利用 $\boldsymbol{W}^{\top}(\boldsymbol{W}\boldsymbol{W}^{\top}+\sigma^2\boldsymbol{I})^{-1}=(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}^{\top}$，得 $\boldsymbol{I}-(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}\boldsymbol{W}^{\top}\boldsymbol{W}=\sigma^2(\boldsymbol{W}^{\top}\boldsymbol{W}+\sigma^2\boldsymbol{I})^{-1}$。$\sigma\to0$ 时它趋于零，观测一旦确定因子便无不确定性；$\sigma$ 很大时它趋于 $\boldsymbol{I}$，后验几乎等于先验。对 $n=d=1$、$\boldsymbol{W}=2$、$\sigma^2=1$、$x-b=3$，均值为 $\frac{2\cdot3}{2^2+1}=\frac65$，方差为 $\frac{1}{2^2+1}=\frac15$。

## 相关页面

- 先修：[概率分布与推断](bishop-probabilistic.md)：多元高斯、条件期望与最大似然，是本页所有闭式解的基础。
- 后续：[近似推断与配分函数](approximate-inference.md)：把后验计算从高斯闭式推广到变分下界与配分函数。
- 对照：[生成模型](bishop-generative.md)：把线性解码器换成神经网络后，同一套潜变量语言发展成 VAE 与扩散。