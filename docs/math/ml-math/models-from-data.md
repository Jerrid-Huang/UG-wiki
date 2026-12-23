# 从数据到模型

机器学习要回答的不是「模型在训练集上多准」，而是「换一批数据还准不准」。这一页按「经验风险与模型选择 → 线性与岭回归 → 主成分分析（principal component analysis，PCA）的两种视角与核 PCA → 高斯混合模型（Gaussian mixture model，GMM）与期望最大化（expectation–maximization，EM） → 支持向量机（support vector machine，SVM）与核技巧」走一遍：先用经验风险定义学习目标，再依次给出闭式解、隐变量迭代与对偶。这里只保留机器学习用到的形式，严格对偶与最优性条件见[机器学习的连续优化](continuous-optimization.md)，概率推导见[概率、分布与推断](probability-distributions.md)。

!!! tip "前置与后续"
    前置：高斯的运算律、最大似然与最大后验见[概率、分布与推断](probability-distributions.md)；对偶与最优性条件见[机器学习的连续优化](continuous-optimization.md)；谱定理与奇异值分解见[线性代数与矩阵分解](linear-algebra.md)。本子模块地图见[机器学习数学基础](index.md)。
    后续：把 GMM 与 EM 用于密度估计见[密度估计与 EM 算法](../../cs/ml/density-estimation.md)；PCA 的概率版本见[潜变量与线性因子模型](../../cs/ml/latent-variable-models.md)。

## 1. 经验风险最小化与模型选择

给定训练集 $\{(\boldsymbol{x}_n,y_n)\}_{n=1}^N$，其中 $\boldsymbol{x}_n\in\mathbb{R}^D$，学习就是在假设类 $\mathcal{F}$ 中选预测器 $f$，使它在未见数据上的损失最小。能直接计算的只有训练集上的平均损失；把经验风险与期望风险分开，是理解过拟合与模型选择的第一步。

!!! abstract "定义 1.1（经验风险、期望风险与过拟合）"
    设损失函数 $\ell(y,\hat y)\ge0$，$\mathbb{E}$ 表期望。预测器 $f$ 的**经验风险**（empirical risk）与**期望风险**（expected risk）分别为

    $$R_{\mathrm{emp}}(f)=\frac{1}{N}\sum_{n=1}^N\ell\big(y_n,f(\boldsymbol{x}_n)\big),\qquad R_{\mathrm{true}}(f)=\mathbb{E}_{\boldsymbol{x},y}\big[\ell(y,f(\boldsymbol{x}))\big].$$

    若 $R_{\mathrm{emp}}(f)$ 明显低于测试风险，称 $f$ **过拟合**（overfitting）。

!!! abstract "定义 1.2（正则化经验风险最小化）"
    设复杂度度量 $\Omega(f)\ge0$、正则化强度 $\lambda>0$。**正则化经验风险最小化**求

    $$\min_{f\in\mathcal{F}}\ R_{\mathrm{emp}}(f)+\lambda\,\Omega(f).$$

    $\lambda$ 控制拟合与复杂度的权衡：$\lambda$ 越大解越偏向简单模型，$\lambda\to0$ 退化为纯经验风险最小化。

模型选择决定 $\mathcal{F}$ 与 $\lambda$ 本身：交叉验证（cross-validation）把数据分成若干折，轮流用其余折训练、余下一折验证，以平均验证风险估计泛化误差；嵌套交叉验证在外层评估泛化、内层选超参数，避免用同一批数据既选模型又报成绩。经验风险只是训练集上的平均值，不是泛化风险。

!!! abstract "命题 1.1（经验风险的无偏性）"
    设 $\{(\boldsymbol{x}_n,y_n)\}_{n=1}^N$ 独立同分布，$f$ 固定（不依赖训练集）且 $R_{\mathrm{true}}(f)<\infty$。则对训练集取期望有 $\mathbb{E}[R_{\mathrm{emp}}(f)]=R_{\mathrm{true}}(f)$。

??? note "证明"
    **要证**：$\mathbb{E}[R_{\mathrm{emp}}(f)]=R_{\mathrm{true}}(f)$。

    **已知**：样本独立同分布，$f$ 固定，损失 $\ell\ge0$，故可逐项交换期望与求和。

    **第一步（逐项取期望）**：$\mathbb{E}[R_{\mathrm{emp}}(f)]=\frac1N\sum_{n=1}^N\mathbb{E}\big[\ell(y_n,f(\boldsymbol{x}_n))\big]$。

    **第二步（同分布）**：每一项的期望都等于 $R_{\mathrm{true}}(f)$，故 $\frac1N\sum_{n=1}^N R_{\mathrm{true}}(f)=R_{\mathrm{true}}(f)$。

    **结论**：经验风险是期望风险的无偏估计；但若 $f$ 由训练集选出，选择偏差会使它低于期望风险，这正是过拟合。$\square$

落点：后续四个模型都是这一框架的具体化——第 2 节用平方损失得到闭式解，第 3 节用重构误差导出 PCA，第 4 节用负对数似然处理隐变量，第 5 节用约束最小化给出 SVM 的对偶。

## 2. 线性回归与岭回归

设特征映射 $\boldsymbol{\phi}(\boldsymbol{x})\in\mathbb{R}^K$，并记 $\nabla_{\boldsymbol{\theta}}$ 为对 $\boldsymbol{\theta}$ 的梯度、$\succ\boldsymbol{0}$ 为正定。线性回归假设输出是特征的线性组合加高斯噪声；平方损失下的最大似然（maximum likelihood）解就是最小二乘。特征高度相关或 $K$ 接近 $N$ 时正规方程接近奇异，岭回归（ridge regression）加 $\ell_2$ 罚项把矩阵变正定并收缩系数。

!!! abstract "定义 2.1（线性回归模型）"
    设特征映射 $\boldsymbol{\phi}:\mathbb{R}^D\to\mathbb{R}^K$、参数 $\boldsymbol{\theta}\in\mathbb{R}^K$、噪声 $\epsilon\sim\mathcal{N}(0,\sigma^2)$ 且 $\sigma^2>0$；$\mathcal{N}(0,\sigma^2)$ 表均值为 $0$、方差为 $\sigma^2$ 的高斯分布。**线性回归**假设 $y=\boldsymbol{\phi}(\boldsymbol{x})^\top\boldsymbol{\theta}+\epsilon$；把样本特征按行堆成设计矩阵 $\boldsymbol{\Phi}=[\boldsymbol{\phi}(\boldsymbol{x}_1),\dots,\boldsymbol{\phi}(\boldsymbol{x}_N)]^\top\in\mathbb{R}^{N\times K}$，标签堆成 $\boldsymbol{y}=(y_1,\dots,y_N)^\top$。忽略常数后负对数似然为

    $$L(\boldsymbol{\theta})=\frac{1}{2\sigma^2}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2.$$

由于 $\sigma^2$ 只缩放目标，最小化 $L$ 等价于最小化平方误差 $\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2$；这就是「最大似然 = 最小二乘」的来源。

!!! abstract "定理 2.1（线性回归的最大似然解）"
    设 $\boldsymbol{\Phi}\in\mathbb{R}^{N\times K}$ 列满秩（$\operatorname{rank}\boldsymbol{\Phi}=K$）。最小化 $L$ 的唯一解为

    $$\hat{\boldsymbol{\theta}}_{\mathrm{ML}}=(\boldsymbol{\Phi}^\top\boldsymbol{\Phi})^{-1}\boldsymbol{\Phi}^\top\boldsymbol{y}.$$

??? note "证明"
    **要证**：$\hat{\boldsymbol{\theta}}_{\mathrm{ML}}$ 是 $L$ 的唯一全局极小点。

    **已知**：$\boldsymbol{\Phi}$ 列满秩，故 $\boldsymbol{\Phi}^\top\boldsymbol{\Phi}\succ\boldsymbol{0}$ 可逆；记 $\hat{\boldsymbol{\theta}}=\hat{\boldsymbol{\theta}}_{\mathrm{ML}}$，它满足 $\boldsymbol{\Phi}^\top(\boldsymbol{y}-\boldsymbol{\Phi}\hat{\boldsymbol{\theta}})=\boldsymbol{0}$。

    **第一步（正交分解）**：对任意 $\boldsymbol{\theta}$，令 $\boldsymbol{v}=\boldsymbol{\theta}-\hat{\boldsymbol{\theta}}$，则 $\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}=(\boldsymbol{y}-\boldsymbol{\Phi}\hat{\boldsymbol{\theta}})-\boldsymbol{\Phi}\boldsymbol{v}$，交叉项为 $\boldsymbol{v}^\top\boldsymbol{\Phi}^\top(\boldsymbol{y}-\boldsymbol{\Phi}\hat{\boldsymbol{\theta}})=\boldsymbol{0}$，故 $\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2=\|\boldsymbol{y}-\boldsymbol{\Phi}\hat{\boldsymbol{\theta}}\|_2^2+\|\boldsymbol{\Phi}\boldsymbol{v}\|_2^2$。

    **第二步（唯一性）**：$\boldsymbol{\Phi}$ 列满秩使 $\|\boldsymbol{\Phi}\boldsymbol{v}\|_2^2>0$ 对一切 $\boldsymbol{v}\neq\boldsymbol{0}$ 成立，因此 $\boldsymbol{\theta}=\hat{\boldsymbol{\theta}}$ 是唯一极小点。

    **结论**：$\hat{\boldsymbol{\theta}}_{\mathrm{ML}}$ 使残差 $\boldsymbol{y}-\boldsymbol{\Phi}\hat{\boldsymbol{\theta}}$ 与 $\boldsymbol{\Phi}$ 的每列正交，即正规方程。$\square$

!!! abstract "定理 2.2（岭回归的闭式解与最大后验对应）"
    设 $\lambda>0$，$\boldsymbol{I}$ 为相应阶数的单位阵。最小化

    $$J(\boldsymbol{\theta})=\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2+\lambda\|\boldsymbol{\theta}\|_2^2$$

    的唯一解为 $\hat{\boldsymbol{\theta}}_\lambda=(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})^{-1}\boldsymbol{\Phi}^\top\boldsymbol{y}$。在定义 2.1 的高斯噪声模型下，若先验为 $\boldsymbol{\theta}\sim\mathcal{N}(\boldsymbol{0},\tau^2\boldsymbol{I})$（$\tau^2>0$），则同一解是最大后验（maximum a posteriori，MAP）估计，且 $\lambda=\sigma^2/\tau^2$。

??? note "证明"
    **要证**：$J$ 的唯一极小点是 $\hat{\boldsymbol{\theta}}_\lambda$，且它等于高斯先验下的 MAP 估计（$\lambda=\sigma^2/\tau^2$）。

    **已知**：$\nabla_{\boldsymbol{\theta}}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2=-2\boldsymbol{\Phi}^\top(\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta})$，$\nabla_{\boldsymbol{\theta}}\|\boldsymbol{\theta}\|_2^2=2\boldsymbol{\theta}$；$\lambda>0$。

    **第一步（求梯度）**：$\nabla J=2(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})\boldsymbol{\theta}-2\boldsymbol{\Phi}^\top\boldsymbol{y}$，置零得 $(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})\boldsymbol{\theta}=\boldsymbol{\Phi}^\top\boldsymbol{y}$。

    **第二步（正定）**：对任意 $\boldsymbol{v}\neq\boldsymbol{0}$，$\boldsymbol{v}^\top(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})\boldsymbol{v}=\|\boldsymbol{\Phi}\boldsymbol{v}\|_2^2+\lambda\|\boldsymbol{v}\|_2^2>0$，故矩阵正定、解唯一。

    **第三步（MAP 对应）**：负对数后验为 $\frac{1}{2\sigma^2}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2+\frac{1}{2\tau^2}\|\boldsymbol{\theta}\|_2^2+\text{常数}$，乘以 $2\sigma^2$ 得 $J$ 当且仅当 $\lambda=\sigma^2/\tau^2$。

    **结论**：$\lambda\to0$ 回到最小二乘，$\lambda\to\infty$ 时 $\hat{\boldsymbol{\theta}}_\lambda\to\boldsymbol{0}$；岭回归是高斯先验下的 $\ell_2$ 收缩。$\square$

落点：用奇异值分解（singular value decomposition，SVD）写岭解，小奇异值方向被压得最狠（见[线性代数与矩阵分解](linear-algebra.md)第 5 节）；$\lambda$ 由交叉验证选取。「高斯噪声 $\Rightarrow$ 最小二乘、高斯先验 $\Rightarrow$ 岭回归」的概率推导见[概率、分布与推断](probability-distributions.md)的定理 5.2。

## 3. PCA 的两种视角与核 PCA

本节用 $\lambda_d$ 记 $\boldsymbol{S}$ 的特征值（与第 2 节的正则化强度 $\lambda$ 无关），并只在本节假定原始特征 $\boldsymbol{x}_n\in\mathbb{R}^D$ 已中心化（$\frac1N\sum_{n=1}^N\boldsymbol{x}_n=\boldsymbol{0}$）。PCA 要找低维子空间，使投影后的数据既散得开又能重建；最大投影方差与最小重构误差给出同一个子空间。

!!! abstract "定义 3.1（主成分子空间与重构）"
    设数据已中心化，$\boldsymbol{S}=\frac1N\sum_{n=1}^N\boldsymbol{x}_n\boldsymbol{x}_n^\top$ 为数据协方差矩阵。取 $\boldsymbol{B}=[\boldsymbol{b}_1,\dots,\boldsymbol{b}_M]\in\mathbb{R}^{D\times M}$，其列两两正交且 $\|\boldsymbol{b}_m\|_2=1$（$M\le D$）。低维编码与重构分别为

    $$\boldsymbol{z}_n=\boldsymbol{B}^\top\boldsymbol{x}_n\in\mathbb{R}^M,\qquad\tilde{\boldsymbol{x}}_n=\boldsymbol{B}\boldsymbol{B}^\top\boldsymbol{x}_n.$$

    $\boldsymbol{B}$ 的列张成的子空间称为**主成分子空间**。

$\boldsymbol{z}_n$ 是 $M$ 维坐标，$\tilde{\boldsymbol{x}}_n$ 是重构；$\boldsymbol{B}$ 的列标准正交使 $\boldsymbol{B}\boldsymbol{B}^\top$ 成为到该子空间的正交投影。

!!! abstract "定理 3.1（最大方差与最小重构误差给出同一子空间）"
    设 $\boldsymbol{S}$ 对称半正定，特征值 $\lambda_1\ge\cdots\ge\lambda_D\ge0$，对应单位正交特征向量 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_D$。则对单位向量 $\boldsymbol{b}$，$\boldsymbol{b}^\top\boldsymbol{S}\boldsymbol{b}$ 的最大值为 $\lambda_1$，在 $\boldsymbol{b}=\pm\boldsymbol{u}_1$ 处取得（$\lambda_1$ 单重时）；一般地，$M$ 维正交基 $\boldsymbol{B}$ 满足 $\sum_{m=1}^M\boldsymbol{b}_m^\top\boldsymbol{S}\boldsymbol{b}_m\le\sum_{m=1}^M\lambda_m$，平均平方重构误差

    $$J_M(\boldsymbol{B})=\frac1N\sum_{n=1}^N\|\boldsymbol{x}_n-\boldsymbol{B}\boldsymbol{B}^\top\boldsymbol{x}_n\|_2^2$$

    满足 $\min_{\boldsymbol{B}}J_M(\boldsymbol{B})=\sum_{j=M+1}^D\lambda_j$，最优 $\boldsymbol{B}$ 由 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_M$ 张成。

??? note "证明"
    **要证**：单位球上 $\boldsymbol{b}^\top\boldsymbol{S}\boldsymbol{b}\le\lambda_1$，且 $\min_{\boldsymbol{B}}J_M=\sum_{j=M+1}^D\lambda_j$。

    **已知**：由谱定理 $\boldsymbol{S}=\sum_{d=1}^D\lambda_d\boldsymbol{u}_d\boldsymbol{u}_d^\top$；把 $\boldsymbol{B}$ 的列补全为 $\mathbb{R}^D$ 的标准正交基 $\boldsymbol{b}_1,\dots,\boldsymbol{b}_D$，则 $\boldsymbol{I}-\boldsymbol{B}\boldsymbol{B}^\top=\sum_{j=M+1}^D\boldsymbol{b}_j\boldsymbol{b}_j^\top$。

    **第一步（瑞利商）**：写 $\boldsymbol{b}=\sum_d c_d\boldsymbol{u}_d$，$\sum_d c_d^2=1$，则 $\boldsymbol{b}^\top\boldsymbol{S}\boldsymbol{b}=\sum_d\lambda_d c_d^2\le\lambda_1$，等号当 $c_1^2=1$；对 $M$ 个正交方向重复估计并求和，由 Ky Fan 极大极小原理得 $\sum_{m=1}^M\boldsymbol{b}_m^\top\boldsymbol{S}\boldsymbol{b}_m\le\sum_{m=1}^M\lambda_m$，等号在 $\boldsymbol{B}$ 由 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_M$ 张成时成立。

    **第二步（改写重构误差）**：$\boldsymbol{x}_n-\boldsymbol{B}\boldsymbol{B}^\top\boldsymbol{x}_n=(\boldsymbol{I}-\boldsymbol{B}\boldsymbol{B}^\top)\boldsymbol{x}_n$，由正交性得 $\|\boldsymbol{x}_n-\boldsymbol{B}\boldsymbol{B}^\top\boldsymbol{x}_n\|_2^2=\sum_{j=M+1}^D(\boldsymbol{b}_j^\top\boldsymbol{x}_n)^2$，对 $n$ 平均得 $J_M=\sum_{j=M+1}^D\boldsymbol{b}_j^\top\boldsymbol{S}\boldsymbol{b}_j$。

    **第三步（取最小特征值）**：在 $D-M$ 维子空间上，由 Ky Fan 极大极小原理，$\sum_{j=M+1}^D\boldsymbol{b}_j^\top\boldsymbol{S}\boldsymbol{b}_j$ 的最小值为 $\sum_{j=M+1}^D\lambda_j$，在补空间由 $\boldsymbol{u}_{M+1},\dots,\boldsymbol{u}_D$ 张成时取得；其正交补即前 $M$ 个特征向量。

    **结论**：保留的投影方差为 $\sum_{m=1}^M\lambda_m$，丢弃的方差为 $\sum_{j=M+1}^D\lambda_j=\min J_M$；两种视角是同一个子空间。$\square$

!!! abstract "定义 3.2（核函数与 Gram 矩阵）"
    设 $\mathcal{X}\subseteq\mathbb{R}^D$。函数 $k:\mathcal{X}\times\mathcal{X}\to\mathbb{R}$ 称为**核函数**（kernel function），若存在 Hilbert 空间 $\mathcal{H}$ 与映射 $\boldsymbol{\psi}:\mathcal{X}\to\mathcal{H}$ 使 $k(\boldsymbol{x},\boldsymbol{x}')=\langle\boldsymbol{\psi}(\boldsymbol{x}),\boldsymbol{\psi}(\boldsymbol{x}')\rangle_{\mathcal{H}}$。样本 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_N$ 的 **Gram 矩阵**（核矩阵）为 $\boldsymbol{K}\in\mathbb{R}^{N\times N}$，$K_{ij}=k(\boldsymbol{x}_i,\boldsymbol{x}_j)$；合法核的 Gram 矩阵对称半正定。

!!! abstract "命题 3.1（核 PCA）"
    设 $\boldsymbol{K}$ 为核矩阵，$\boldsymbol{I}_N$ 为 $N$ 阶单位阵，$\boldsymbol{1}\in\mathbb{R}^N$ 为全 $1$ 向量，$\boldsymbol{H}=\boldsymbol{I}_N-\frac1N\boldsymbol{1}\boldsymbol{1}^\top$，$\tilde{\boldsymbol{K}}=\boldsymbol{H}\boldsymbol{K}\boldsymbol{H}$ 为中心化核矩阵。若 $\tilde{\boldsymbol{K}}$ 的非零特征值按降序为 $\eta_1\ge\cdots\ge\eta_r>0$，对应单位正交特征向量 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_r$，则第 $m$ 个核主成分的系数为 $\boldsymbol{\beta}^{(m)}=\boldsymbol{u}_m/\sqrt{\eta_m}$（$m=1,\dots,M\le r$），新样本 $\boldsymbol{x}$ 的投影为

    $$z_m(\boldsymbol{x})=\sum_{n=1}^N\beta_n^{(m)}\tilde{k}(\boldsymbol{x}_n,\boldsymbol{x}),\qquad m=1,\dots,M,$$

    其中 $\tilde{k}(\boldsymbol{x},\boldsymbol{x}')=k(\boldsymbol{x},\boldsymbol{x}')-\frac1N\sum_i k(\boldsymbol{x}_i,\boldsymbol{x}')-\frac1N\sum_j k(\boldsymbol{x},\boldsymbol{x}_j)+\frac1{N^2}\sum_{i,j}k(\boldsymbol{x}_i,\boldsymbol{x}_j)$ 是中心化核。

??? note "推导"
    **目标**：推出只依赖核函数的核 PCA 投影公式。

    **已知**：特征空间中 $\boldsymbol{\psi}_n=\boldsymbol{\psi}(\boldsymbol{x}_n)$，协方差 $\boldsymbol{C}=\frac1N\sum_n\boldsymbol{\psi}_n\boldsymbol{\psi}_n^\top$；特征向量落在样本张成的子空间里，写 $\boldsymbol{v}=\sum_n\beta_n\boldsymbol{\psi}_n$。

    **第一步（特征方程）**：$\boldsymbol{C}\boldsymbol{v}=\nu\boldsymbol{v}$ 两边左乘 $\boldsymbol{\psi}_m^\top$，得 $\frac1N\sum_n\beta_n k(\boldsymbol{x}_m,\boldsymbol{x}_n)=\nu\beta_m$，即 $\boldsymbol{K}\boldsymbol{\beta}=N\nu\boldsymbol{\beta}$；核矩阵特征值 $\eta=N\nu$。

    **第二步（归一化）**：$\|\boldsymbol{v}\|_2^2=\boldsymbol{\beta}^\top\boldsymbol{K}\boldsymbol{\beta}=1$；若 $\boldsymbol{K}\boldsymbol{u}=\eta\boldsymbol{u}$，取 $\boldsymbol{\beta}=\boldsymbol{u}/\sqrt{\eta}$ 即满足。

    **第三步（中心化与投影）**：特征空间中心化等价于用 $\tilde{\boldsymbol{K}}=\boldsymbol{H}\boldsymbol{K}\boldsymbol{H}$ 代替 $\boldsymbol{K}$，并把新样本核值同样中心化；投影为 $\langle\boldsymbol{v}_m,\boldsymbol{\psi}(\boldsymbol{x})\rangle_{\mathcal{H}}=\sum_n\beta_n^{(m)}\tilde{k}(\boldsymbol{x}_n,\boldsymbol{x})$，无需显式构造 $\boldsymbol{\psi}$。

    **结论**：核 PCA 只需构造 $N\times N$ 核矩阵并做一次特征分解（存储 $O(N^2)$、计算 $O(N^3)$）；它是特征空间中的线性 PCA，在原空间通常是非线性降维。$\square$

落点：主成分子空间的正交投影矩阵 $\boldsymbol{B}\boldsymbol{B}^\top$ 把 $D$ 维数据压到 $M$ 维；核 PCA 把同一构造搬到特征空间，代价是 $N\times N$ 核矩阵与一次特征分解。

## 4. 高斯混合与 EM

本节用 $K$ 记分量数（与第 2 节的特征维数 $K$ 无关）。单个高斯只能描述一个峰；把多个高斯按权重凸组合可以逼近多峰分布，但似然里出现「对和取对数」，没有闭式最大似然解。EM 引入指示隐变量，把问题拆成「算责任度（E 步）—按责任度重估参数（M 步）」两步迭代。

!!! abstract "定义 4.1（高斯混合模型与责任度）"
    设混合权重 $\pi_k>0$、$\sum_{k=1}^K\pi_k=1$，分量协方差 $\boldsymbol{\Sigma}_k$ 对称正定，均值 $\boldsymbol{\mu}_k\in\mathbb{R}^D$，$\mathcal{N}(\cdot\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)$ 为高斯密度。**高斯混合模型**（GMM）为

    $$p(\boldsymbol{x}\mid\boldsymbol{\theta})=\sum_{k=1}^K\pi_k\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k),\qquad\boldsymbol{\theta}=\{\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k,\pi_k\}_{k=1}^K.$$

    给定 $\boldsymbol{\theta}$，第 $k$ 个分量对第 $n$ 个样本的责任度为

    $$r_{nk}=\frac{\pi_k\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)}{\sum_{j=1}^K\pi_j\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_j,\boldsymbol{\Sigma}_j)},\qquad N_k=\sum_{n=1}^N r_{nk}.$$

$r_{nk}$ 是「样本 $n$ 由分量 $k$ 生成」的后验概率，也是软分配权重；$N_k$ 是第 $k$ 个分量的有效样本数。

!!! abstract "命题 4.1（EM 的 E 步与 M 步）"
    由当前参数 $\boldsymbol{\theta}^{(t)}$ 计算 $r_{nk}$（E 步）后，使完全数据对数似然期望最大的参数更新（M 步）为

    $$\boldsymbol{\mu}_k^{\mathrm{new}}=\frac{1}{N_k}\sum_{n=1}^Nr_{nk}\boldsymbol{x}_n,\qquad\boldsymbol{\Sigma}_k^{\mathrm{new}}=\frac{1}{N_k}\sum_{n=1}^Nr_{nk}(\boldsymbol{x}_n-\boldsymbol{\mu}_k^{\mathrm{new}})(\boldsymbol{x}_n-\boldsymbol{\mu}_k^{\mathrm{new}})^\top,\qquad\pi_k^{\mathrm{new}}=\frac{N_k}{N}.$$

??? note "推导"
    **目标**：从完全数据对数似然的期望（Q 函数）推出 $\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k,\pi_k$ 的更新公式。

    **已知**：引入指示变量 $\boldsymbol{z}_n=(z_{n1},\dots,z_{nK})$，$z_{nk}\in\{0,1\}$ 且 $\sum_kz_{nk}=1$；完全数据似然 $p(\boldsymbol{x}_n,\boldsymbol{z}_n)=\prod_k[\pi_k\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)]^{z_{nk}}$；E 步后 $\mathbb{E}[z_{nk}]=r_{nk}$。

    **第一步（写 Q 函数）**：$Q(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})=\sum_n\sum_k r_{nk}\big[\log\pi_k-\frac12\log|\boldsymbol{\Sigma}_k|-\frac12(\boldsymbol{x}_n-\boldsymbol{\mu}_k)^\top\boldsymbol{\Sigma}_k^{-1}(\boldsymbol{x}_n-\boldsymbol{\mu}_k)\big]+\text{常数}$。

    **第二步（均值与协方差）**：对 $\boldsymbol{\mu}_k$ 求导置零得 $\boldsymbol{\mu}_k=N_k^{-1}\sum_nr_{nk}\boldsymbol{x}_n$；利用 $\partial\log|\boldsymbol{\Sigma}|/\partial\boldsymbol{\Sigma}=\boldsymbol{\Sigma}^{-1}$ 与 $\partial\operatorname{tr}(\boldsymbol{\Sigma}^{-1}\boldsymbol{A})/\partial\boldsymbol{\Sigma}=-\boldsymbol{\Sigma}^{-1}\boldsymbol{A}\boldsymbol{\Sigma}^{-1}$，对 $\boldsymbol{\Sigma}_k$ 置零得 $\boldsymbol{\Sigma}_k=N_k^{-1}\sum_nr_{nk}(\boldsymbol{x}_n-\boldsymbol{\mu}_k)(\boldsymbol{x}_n-\boldsymbol{\mu}_k)^\top$，实践中代入更新后的均值。

    **第三步（权重）**：在约束 $\sum_k\pi_k=1$ 下对 $\pi_k$ 用拉格朗日乘子，得 $N_k/\pi_k=\text{常数}$，对 $k$ 求和定出常数 $N$，故 $\pi_k=N_k/N$。

    **结论**：E 步算后验责任度，M 步按责任度加权更新均值、协方差与频率；两步交替即 GMM 的 EM 算法。$\square$

!!! abstract "定理 4.1（EM 的单调性）"
    设 $\boldsymbol{X}$ 为全部观测 $(\boldsymbol{x}_1,\dots,\boldsymbol{x}_N)$、$\boldsymbol{Z}=(\boldsymbol{z}_1,\dots,\boldsymbol{z}_N)$ 为对应的指示变量，记 $Q(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})=\mathbb{E}_{\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{(t)}}[\log p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})]$。则 EM 迭代满足 $\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t+1)})\ge\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t)})$。

??? note "证明"
    **要证**：$\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t+1)})\ge\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t)})$。

    **已知**：对任意 $\boldsymbol{Z}$，$\log p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})=\log p(\boldsymbol{X}\mid\boldsymbol{\theta})+\log p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})$；Gibbs 不等式 $\mathbb{E}_q[\log q]\ge\mathbb{E}_q[\log p]$。

    **第一步（分解）**：对 $q(\boldsymbol{Z})=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{(t)})$ 取期望，记 $H(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})=-\mathbb{E}_q[\log p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})]$，则 $\log p(\boldsymbol{X}\mid\boldsymbol{\theta})=Q(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})+H(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})$，且 Gibbs 不等式给出 $H(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})\ge H(\boldsymbol{\theta}^{(t)}\mid\boldsymbol{\theta}^{(t)})$。

    **第二步（M 步提升 Q）**：M 步的定义使 $Q(\boldsymbol{\theta}^{(t+1)}\mid\boldsymbol{\theta}^{(t)})\ge Q(\boldsymbol{\theta}^{(t)}\mid\boldsymbol{\theta}^{(t)})$。

    **第三步（相加）**：$\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t+1)})=Q(\boldsymbol{\theta}^{(t+1)}\mid\boldsymbol{\theta}^{(t)})+H(\boldsymbol{\theta}^{(t+1)}\mid\boldsymbol{\theta}^{(t)})\ge Q(\boldsymbol{\theta}^{(t)}\mid\boldsymbol{\theta}^{(t)})+H(\boldsymbol{\theta}^{(t)}\mid\boldsymbol{\theta}^{(t)})=\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t)})$。

    **结论**：EM 每步单调提升观测数据的对数似然；但它只保证收敛到局部极大或鞍点，不保证全局最优。$\square$

落点：责任度 $r_{nk}$ 就是软聚类权重；EM 的「E 步算隐变量后验、M 步重估参数」是处理隐变量模型的标准模板，实际需多组初值并比较最终似然。

## 5. SVM 与核技巧

二分类标签取 $y_n\in\{-1,+1\}$。若两类样本可分，分界线通常不唯一；SVM 选离最近样本最远的那条。允许个别样本越界的软间隔版本是「最小化 $\frac12\|\boldsymbol{w}\|_2^2$ 加越界惩罚」的约束优化；核技巧（kernel trick）把内积换成核函数；KKT 条件（Karush–Kuhn–Tucker conditions）的一般理论见[机器学习的连续优化](continuous-optimization.md)第 4 节。

!!! abstract "定义 5.1（硬间隔与软间隔 SVM）"
    设 $y_n\in\{-1,+1\}$、$\boldsymbol{x}_n\in\mathbb{R}^D$。**硬间隔 SVM** 为 $\min_{\boldsymbol{w},b}\frac12\|\boldsymbol{w}\|_2^2$，约束 $y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)\ge1$（$n=1,\dots,N$）。**软间隔 SVM** 为

    $$\min_{\boldsymbol{w},b,\boldsymbol{\xi}}\ \frac12\|\boldsymbol{w}\|_2^2+C\sum_{n=1}^N\xi_n\quad\text{s.t.}\quad y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)\ge1-\xi_n,\quad \xi_n\ge0,$$

    其中 $C>0$ 为惩罚参数，$\boldsymbol{w}\in\mathbb{R}^D$、$b\in\mathbb{R}$、$\boldsymbol{\xi}\in\mathbb{R}_+^N$。

约束 $y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)\ge1$ 要求样本在间隔边界之外；最近样本到分界面的距离为 $1/\|\boldsymbol{w}\|_2$，$\xi_n$ 是允许的越界量，$C$ 越大惩罚越强。

!!! abstract "定理 5.1（SVM 的对偶问题）"
    软间隔 SVM 的对偶问题（dual problem）为

    $$\min_{\boldsymbol{\alpha}}\ \frac12\sum_{i=1}^N\sum_{j=1}^Ny_iy_j\alpha_i\alpha_j\langle\boldsymbol{x}_i,\boldsymbol{x}_j\rangle-\sum_{i=1}^N\alpha_i\quad\text{s.t.}\quad\sum_{i=1}^Ny_i\alpha_i=0,\ 0\le\alpha_i\le C.$$

    最优解满足 $\boldsymbol{w}^*=\sum_{n=1}^N\alpha_n^*y_n\boldsymbol{x}_n$，偏置 $b^*=y_n-\langle\boldsymbol{w}^*,\boldsymbol{x}_n\rangle$ 可取任一满足 $0<\alpha_n^*<C$ 的样本；只有 $\alpha_n^*>0$ 的样本（支持向量，support vector）进入决策函数。

??? note "推导"
    **目标**：消去 $\boldsymbol{w},b,\boldsymbol{\xi}$，得到只含乘子 $\boldsymbol{\alpha}$ 的对偶问题。

    **已知**：间隔约束的乘子 $\alpha_n\ge0$、$\xi_n\ge0$ 的乘子 $\gamma_n\ge0$；目标对原变量是凸二次的。

    **第一步（拉格朗日函数）**：$\mathcal{L}=\frac12\|\boldsymbol{w}\|_2^2+C\sum_n\xi_n-\sum_n\alpha_n[y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)-1+\xi_n]-\sum_n\gamma_n\xi_n$。

    **第二步（对原变量置零）**：对 $\boldsymbol{w}$ 得 $\boldsymbol{w}=\sum_n\alpha_ny_n\boldsymbol{x}_n$；对 $b$ 得 $\sum_n\alpha_ny_n=0$；对 $\xi_n$ 得 $C-\alpha_n-\gamma_n=0$，即 $0\le\alpha_n\le C$。

    **第三步（代回）**：代入后 $\frac12\|\boldsymbol{w}\|_2^2-\sum_n\alpha_ny_n\langle\boldsymbol{w},\boldsymbol{x}_n\rangle=-\frac12\sum_{i,j}y_iy_j\alpha_i\alpha_j\langle\boldsymbol{x}_i,\boldsymbol{x}_j\rangle$，含 $\xi_n$ 的项因 $C-\alpha_n-\gamma_n=0$ 消失，故对偶目标为 $\sum_n\alpha_n-\frac12\sum_{i,j}y_iy_j\alpha_i\alpha_j\langle\boldsymbol{x}_i,\boldsymbol{x}_j\rangle$，最大化它等价于定理中的最小化。

    **结论**：对偶只依赖样本内积，变量个数为样本数 $N$ 而非维数 $D$；$\boldsymbol{w}^*$ 是支持向量的线性组合。$\square$

互补松弛给出支持向量的分类：$\alpha_n=0$ 的样本满足 $y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)\ge1$；$0<\alpha_n<C$ 的样本在间隔边界上；$\alpha_n=C$ 的样本可能越界或分错。落点：由定义 3.2，把对偶与决策函数中的内积 $\langle\boldsymbol{x}_i,\boldsymbol{x}_j\rangle$ 换成核函数 $k(\boldsymbol{x}_i,\boldsymbol{x}_j)$，即得原空间通常非线性的分类器

$$f(\boldsymbol{x})=\sum_{i=1}^N\alpha_i^*y_i\,k(\boldsymbol{x}_i,\boldsymbol{x})+b^*.$$

由于对偶只通过核矩阵使用数据，无需显式构造 $\boldsymbol{\psi}$；核矩阵对称半正定是合法核的条件（Mercer 定理）。

## 例题

!!! example "例 2.1（岭回归的闭式解）"
    设 $\boldsymbol{\Phi}=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix}$，$\boldsymbol{y}=(1,2,3)^\top$。分别求 $\lambda=0$ 与 $\lambda=1$ 时的岭回归解，并比较系数范数。

??? note "解答"
    记 $\boldsymbol{\theta}=(\theta_1,\theta_2)^\top$；由定理 2.2，先算 $\boldsymbol{\Phi}^\top\boldsymbol{\Phi}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$\boldsymbol{\Phi}^\top\boldsymbol{y}=(4,5)^\top$。

    $\lambda=0$：解 $2\theta_1+\theta_2=4$、$\theta_1+2\theta_2=5$，得 $\hat{\boldsymbol{\theta}}_0=(1,2)^\top$，$\|\hat{\boldsymbol{\theta}}_0\|_2=\sqrt5\approx2.236$。

    $\lambda=1$：$\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\boldsymbol{I}=\begin{pmatrix}3&1\\1&3\end{pmatrix}$，逆为 $\frac18\begin{pmatrix}3&-1\\-1&3\end{pmatrix}$，故 $\hat{\boldsymbol{\theta}}_1=\frac18(12-5,\,-4+15)^\top=(7/8,11/8)^\top$，$\|\hat{\boldsymbol{\theta}}_1\|_2=\sqrt{170}/8\approx1.630$。

    系数被向零收缩：$\lambda$ 越大收缩越强，$\lambda\to\infty$ 时解趋于零。$\square$

!!! example "例 3.1（PCA 的特征分解）"
    设中心化数据的协方差矩阵为 $\boldsymbol{S}=\begin{pmatrix}3&1\\1&3\end{pmatrix}$。求两个主方向、特征值，以及 $M=1$ 时的方差贡献率与重构误差。

??? note "解答"
    特征多项式 $\det(\boldsymbol{S}-\lambda\boldsymbol{I})=(3-\lambda)^2-1=(2-\lambda)(4-\lambda)$，故 $\lambda_1=4$、$\lambda_2=2$。

    $\lambda_1=4$：对应单位特征向量 $\boldsymbol{b}_1=(1,1)^\top/\sqrt2$；$\lambda_2=2$：对应 $\boldsymbol{b}_2=(1,-1)^\top/\sqrt2$。

    $M=1$ 时保留方差 $4$，总方差 $3+3=6$，贡献率 $4/6=2/3$；由定理 3.1，重构误差 $J_1=\lambda_2=2$，占总方差 $1/3$。一维编码为 $z=\boldsymbol{b}_1^\top\boldsymbol{x}$。$\square$

## 习题

1. 证明岭回归等价于在增广数据上做最小二乘：$\min_{\boldsymbol{\theta}}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2+\lambda\|\boldsymbol{\theta}\|_2^2=\min_{\boldsymbol{\theta}}\|\tilde{\boldsymbol{y}}-\tilde{\boldsymbol{\Phi}}\boldsymbol{\theta}\|_2^2$，其中 $\tilde{\boldsymbol{y}}=(\boldsymbol{y};\boldsymbol{0})$、$\tilde{\boldsymbol{\Phi}}=(\boldsymbol{\Phi};\sqrt{\lambda}\boldsymbol{I})$。
2. 设 $y=+1$、$b=0$、单个样本 $\boldsymbol{x}=(3,4)^\top$，对硬间隔 SVM $\min_{\boldsymbol{w}}\frac12\|\boldsymbol{w}\|_2^2$ s.t. $\boldsymbol{w}^\top\boldsymbol{x}\ge1$，求 $\boldsymbol{w}^*$、间隔 $1/\|\boldsymbol{w}^*\|_2$ 与对偶乘子 $\alpha^*$。

??? note "习题答案"
    **1.** 展开增广目标：$\|\tilde{\boldsymbol{y}}-\tilde{\boldsymbol{\Phi}}\boldsymbol{\theta}\|_2^2=\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2+\lambda\|\boldsymbol{\theta}\|_2^2$；增广设计矩阵的 Gram 矩阵为 $\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I}$，由定理 2.2 得 $\hat{\boldsymbol{\theta}}=(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})^{-1}\boldsymbol{\Phi}^\top\boldsymbol{y}$。

    **2.** 由 KKT，$\boldsymbol{w}=\alpha\boldsymbol{x}$，约束积极时 $\alpha\|\boldsymbol{x}\|_2^2=1$，故 $\alpha^*=1/25$、$\boldsymbol{w}^*=(3/25,4/25)^\top$、$\|\boldsymbol{w}^*\|_2=1/5$、间隔为 $5$。对偶函数 $g(\alpha)=\alpha-\frac12\alpha^2\|\boldsymbol{x}\|_2^2$ 在 $\alpha=1/25$ 处取最大值 $1/50$，与原问题最优值 $\frac12\|\boldsymbol{w}^*\|_2^2=1/50$ 相等。

## 相关页面

- 同模块：[概率、分布与推断](probability-distributions.md)：高斯的四条运算律与最大似然、最大后验；本页定理 2.2 是其在岭回归上的落地。
- 先修：[机器学习的连续优化](continuous-optimization.md)：KKT 与对偶的严格处理；本页第 5 节的对偶推导是它的实例。
- 后续/应用：[密度估计与 EM 算法](../../cs/ml/density-estimation.md)：把 GMM 与 EM 用于密度估计，对应本页第 4 节。
