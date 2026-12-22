# 从数据到模型

机器学习要回答的不是「模型在训练集上多准」，而是「换一批数据还准不准」。这一页把从数据到模型的五个环节串起来：先用经验风险与模型选择定义「学得好」的标准，再给出线性回归与岭回归的闭式解，然后用最大方差与重构误差两种视角建立 PCA（并推广到核 PCA），接着用 EM 在含隐变量的高斯混合模型上做最大似然，最后用对偶与核技巧把最大间隔分类器变成可计算的 SVM。

!!! tip "前置与后续"
    前置：概率、期望与高斯运算见[概率、分布与推断](probability-distributions.md)；梯度、Hessian 与 KKT 见[机器学习的连续优化](continuous-optimization.md)；特征分解与谱定理见[线性代数与矩阵分解](linear-algebra.md)（系统处理见[线性代数](../linear-algebra/index.md)）、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)。
    后续：把混合模型用于密度估计见[密度估计与 EM 算法](../../cs/ml/density-estimation.md)；PCA 的概率版本见[潜变量与线性因子模型](../../cs/ml/latent-variable-models.md)；最小二乘的数值解法见[最小二乘问题](../numerical-linear-algebra/least-squares.md)；对偶的完整理论见[Lagrange 函数与弱对偶](../opt/duality-basics.md)与[最优性条件](../opt/optimality.md)。

## 1. 经验风险最小化与模型选择

给定训练集 $\{(\boldsymbol{x}_1,y_1),\dots,(\boldsymbol{x}_N,y_N)\}$，学习就是从假设类 $\mathcal{F}$ 中选一个预测器 $f$，使它在**未见数据**上的期望损失最小。期望风险依赖未知的数据分布，无法直接计算；能算的只有训练集上的平均损失。把两者分开，是理解过拟合与模型选择的第一步。

!!! abstract "定义 1.1（经验风险、期望风险与过拟合）"
    设损失函数 $\ell(y,\hat y)\ge0$，预测器 $f$ 的**期望风险**为 $R_{\mathrm{true}}(f)=\mathbb{E}_{\boldsymbol{x},y}[\ell(y,f(\boldsymbol{x}))]$，**经验风险**为

    $$R_{\mathrm{emp}}(f)=\frac1N\sum_{n=1}^N\ell\big(y_n,f(\boldsymbol{x}_n)\big).$$

    若训练集上的经验风险明显低于测试集上的经验风险，称 $f$ **过拟合**（overfitting）：模型记住了训练样本的噪声而没有学到规律。

!!! abstract "定义 1.2（正则化经验风险最小化）"
    设复杂度度量 $\Omega(f)\ge0$、正则化参数 $\lambda\ge0$。**正则化经验风险最小化**求解

    $$\min_{f\in\mathcal{F}}\ R_{\mathrm{emp}}(f)+\lambda\,\Omega(f).$$

    $\lambda$ 越大，解越偏向 $\Omega$ 小的简单模型；$\lambda=0$ 退化为纯经验风险最小化。

过拟合的典型配方是「小数据 + 复杂假设类」：多项式次数越高、网络越宽，训练误差单调下降，测试误差却先降后升。正则化是给搜索加一个复杂度罚项，等价于在贝叶斯视角下给参数加先验（下一节的岭回归就是高斯先验）。

模型选择则决定假设类与超参数本身：$K$ 折交叉验证把数据分成 $K$ 块，轮流用 $K-1$ 块训练、剩下 1 块验证，以平均验证风险估计泛化误差；嵌套交叉验证在外层评估泛化、内层选超参数，避免用同一批数据既选模型又报成绩。贝叶斯模型选择走另一条路：给模型先验 $p(M_k)$，用**边缘似然**（evidence）

$$p(\mathcal{D}\mid M_k)=\int p(\mathcal{D}\mid\boldsymbol{\theta}_k)p(\boldsymbol{\theta}_k\mid M_k)\,\mathrm{d}\boldsymbol{\theta}_k$$

做模型比较，$p(M_k\mid\mathcal{D})\propto p(M_k)p(\mathcal{D}\mid M_k)$；两个模型的比值 $p(\mathcal{D}\mid M_1)/p(\mathcal{D}\mid M_2)$ 称为 **Bayes 因子**。边缘似然自动惩罚过度灵活的模型（Occam 剃刀），而 AIC 与 BIC 是最大似然视角下带复杂度罚项的替代。

## 2. 线性回归与岭回归

线性回归假设输出是特征的线性组合加高斯噪声：$y=\boldsymbol{\phi}^\top(\boldsymbol{x})\boldsymbol{\theta}+\epsilon$，$\epsilon\sim\mathcal{N}(0,\sigma^2)$。把 $N$ 个样本堆成设计矩阵 $\boldsymbol{\Phi}\in\mathbb{R}^{N\times K}$，负对数似然（忽略常数）就是平方误差

$$L(\boldsymbol{\theta})=\frac{1}{2\sigma^2}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2.$$

对它求梯度并置零，得到著名的正规方程——这是「最大似然 = 最小二乘」的代数表达。

!!! abstract "定理 2.1（线性回归的最大似然解）"
    设 $\boldsymbol{\Phi}\in\mathbb{R}^{N\times K}$ 列满秩（$\operatorname{rank}\boldsymbol{\Phi}=K$），$\boldsymbol{y}\in\mathbb{R}^N$。最小化 $L(\boldsymbol{\theta})=\frac{1}{2\sigma^2}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2$ 的解存在且唯一，为

    $$\hat{\boldsymbol{\theta}}_{\mathrm{ML}}=(\boldsymbol{\Phi}^\top\boldsymbol{\Phi})^{-1}\boldsymbol{\Phi}^\top\boldsymbol{y}.$$

??? note "证明"
    **要证**：$\hat{\boldsymbol{\theta}}_{\mathrm{ML}}=(\boldsymbol{\Phi}^\top\boldsymbol{\Phi})^{-1}\boldsymbol{\Phi}^\top\boldsymbol{y}$ 是 $L$ 的唯一全局极小点。

    **已知**：$\nabla_{\boldsymbol{\theta}}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2=-2\boldsymbol{\Phi}^\top(\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta})$；$\boldsymbol{\Phi}$ 列满秩保证 $\boldsymbol{\Phi}^\top\boldsymbol{\Phi}$ 正定、可逆。

    **第一步（展开目标）**：$L=\frac{1}{2\sigma^2}(\boldsymbol{y}^\top\boldsymbol{y}-2\boldsymbol{y}^\top\boldsymbol{\Phi}\boldsymbol{\theta}+\boldsymbol{\theta}^\top\boldsymbol{\Phi}^\top\boldsymbol{\Phi}\boldsymbol{\theta})$，它对 $\boldsymbol{\theta}$ 是二次函数。

    **第二步（求导置零）**：$\nabla L=-\frac{1}{\sigma^2}\boldsymbol{\Phi}^\top(\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta})=\boldsymbol{0}$，即正规方程 $\boldsymbol{\Phi}^\top\boldsymbol{\Phi}\boldsymbol{\theta}=\boldsymbol{\Phi}^\top\boldsymbol{y}$；左乘逆得 $\hat{\boldsymbol{\theta}}_{\mathrm{ML}}$。

    **第三步（验证极小）**：Hessian $\nabla^2L=\frac{1}{\sigma^2}\boldsymbol{\Phi}^\top\boldsymbol{\Phi}\succ0$，故驻点就是唯一全局极小点。

    **结论**：拟合值 $\hat{\boldsymbol{y}}=\boldsymbol{\Phi}\hat{\boldsymbol{\theta}}_{\mathrm{ML}}$ 是 $\boldsymbol{y}$ 在 $\boldsymbol{\Phi}$ 列空间上的正交投影，残差与每一列正交：$\boldsymbol{\Phi}^\top(\boldsymbol{y}-\boldsymbol{\Phi}\hat{\boldsymbol{\theta}})=\boldsymbol{0}$。$\square$

当 $\boldsymbol{\Phi}^\top\boldsymbol{\Phi}$ 接近奇异（特征高度相关或 $K$ 接近 $N$）时，最小二乘解的方差会爆炸。岭回归在目标里加 $\ell_2$ 罚项，既把矩阵变成严格正定，又把系数向零收缩。

!!! abstract "定理 2.2（岭回归的闭式解与 MAP 对应）"
    设 $\lambda>0$。最小化 $J(\boldsymbol{\theta})=\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2+\lambda\|\boldsymbol{\theta}\|_2^2$ 的唯一解为

    $$\hat{\boldsymbol{\theta}}_{\lambda}=(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})^{-1}\boldsymbol{\Phi}^\top\boldsymbol{y}.$$

    若先验为 $\boldsymbol{\theta}\sim\mathcal{N}(\boldsymbol{0},b^2\boldsymbol{I})$、噪声方差为 $\sigma^2$，则同一解是 MAP 估计，正则化强度为 $\lambda=\sigma^2/b^2$。

??? note "证明"
    **要证**：$J$ 的唯一极小点由上式给出，且它等于高斯先验下的 MAP 估计（$\lambda=\sigma^2/b^2$）。

    **已知**：$\nabla_{\boldsymbol{\theta}}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2=-2\boldsymbol{\Phi}^\top(\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta})$，$\nabla_{\boldsymbol{\theta}}\|\boldsymbol{\theta}\|_2^2=2\boldsymbol{\theta}$；$\boldsymbol{\Phi}^\top\boldsymbol{\Phi}\succeq\boldsymbol{0}$，$\lambda>0$。

    **第一步（写梯度）**：$\nabla J=2\boldsymbol{\Phi}^\top(\boldsymbol{\Phi}\boldsymbol{\theta}-\boldsymbol{y})+2\lambda\boldsymbol{\theta}=2[(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})\boldsymbol{\theta}-\boldsymbol{\Phi}^\top\boldsymbol{y}]$。

    **第二步（解方程）**：置零得 $(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})\boldsymbol{\theta}=\boldsymbol{\Phi}^\top\boldsymbol{y}$。对任意 $\boldsymbol{v}\neq\boldsymbol{0}$，$\boldsymbol{v}^\top(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})\boldsymbol{v}=\|\boldsymbol{\Phi}\boldsymbol{v}\|_2^2+\lambda\|\boldsymbol{v}\|_2^2>0$，故矩阵正定、解唯一。

    **第三步（MAP 对应）**：负对数后验为 $\frac{1}{2\sigma^2}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|_2^2+\frac{1}{2b^2}\|\boldsymbol{\theta}\|_2^2+\text{常数}$；乘以 $2\sigma^2$ 即得 $J$，此时 $\lambda=\sigma^2/b^2$。

    **结论**：$\lambda\to0$ 时回到最小二乘，$\lambda\to\infty$ 时 $\hat{\boldsymbol{\theta}}_\lambda\to\boldsymbol{0}$；岭回归是「用高斯先验做收缩」的确定性版本。$\square$

用 SVD $\boldsymbol{\Phi}=\boldsymbol{U}\boldsymbol{\Sigma}\boldsymbol{V}^\top$ 可以把岭解写成 $\hat{\boldsymbol{\theta}}_\lambda=\sum_k\frac{\sigma_k}{\sigma_k^2+\lambda}\boldsymbol{u}_k^\top\boldsymbol{y}\,\boldsymbol{v}_k$：小奇异值方向被压得最狠，条件数从 $\sigma_{\max}/\sigma_{\min}$ 变成 $(\sigma_{\max}^2+\lambda)/(\sigma_{\min}^2+\lambda)$。$\lambda$ 通常由交叉验证选择；这两条对应的概率版本（高斯噪声 $\Rightarrow$ 最小二乘、高斯先验 $\Rightarrow$ 岭回归）见[概率分布与推断](../../cs/ml/bishop-probabilistic.md)；本子模块内[概率、分布与推断](probability-distributions.md)第 5 节的定理 5.2 给出同一 MAP 对应的贝叶斯推导。

## 3. PCA 的两种视角与核 PCA

PCA 要找低维子空间，使投影后的数据既「散得开」又「重建得回去」。这两种说法——最大方差与最小重构误差——给出同一个子空间；差别只在把哪件事当作目标函数。

!!! abstract "定义 3.1（主成分子空间与重构）"
    设数据中心化，$\boldsymbol{S}=\frac1N\sum_{n=1}^N\boldsymbol{x}_n\boldsymbol{x}_n^\top$ 为数据协方差矩阵。取 $\boldsymbol{B}=[\boldsymbol{b}_1,\dots,\boldsymbol{b}_M]\in\mathbb{R}^{D\times M}$，列向量两两正交且长度为 $1$。低维编码为 $\boldsymbol{z}_n=\boldsymbol{B}^\top\boldsymbol{x}_n\in\mathbb{R}^M$，重构为 $\tilde{\boldsymbol{x}}_n=\boldsymbol{B}\boldsymbol{z}_n=\boldsymbol{B}\boldsymbol{B}^\top\boldsymbol{x}_n$。$\boldsymbol{B}$ 的列张成的子空间称为**主成分子空间**。

!!! abstract "定理 3.1（最大方差方向是协方差矩阵的最大特征向量）"
    设 $\boldsymbol{S}$ 对称半正定，特征值 $\lambda_1\ge\lambda_2\ge\dots\ge\lambda_D\ge0$，对应单位正交特征向量 $\boldsymbol{u}_1,\dots,\boldsymbol{u}_D$。则

    $$\max_{\|\boldsymbol{b}\|=1}\boldsymbol{b}^\top\boldsymbol{S}\boldsymbol{b}=\lambda_1,$$

    当 $\lambda_1$ 为单重特征值时，最大值只在 $\boldsymbol{b}=\pm\boldsymbol{u}_1$ 时取得（重特征值时取对应的特征子空间）。更一般地，对任意 $M$ 维正交基 $\boldsymbol{B}$ 有 $\sum_{m=1}^M\boldsymbol{b}_m^\top\boldsymbol{S}\boldsymbol{b}_m\le\sum_{m=1}^M\lambda_m$，等号在 $\boldsymbol{B}$ 张成前 $M$ 个特征向量时成立。

??? note "证明"
    **要证**：单位球上 $\boldsymbol{b}^\top\boldsymbol{S}\boldsymbol{b}$ 的最大值是最大特征值，且 $M$ 维投影方差之和不超过前 $M$ 个特征值之和。

    **已知**：$\boldsymbol{S}$ 对称，由谱定理存在单位正交特征基 $\{\boldsymbol{u}_d\}$ 使 $\boldsymbol{S}=\sum_d\lambda_d\boldsymbol{u}_d\boldsymbol{u}_d^\top$；任意单位向量可写成 $\boldsymbol{b}=\sum_d c_d\boldsymbol{u}_d$，$\sum_d c_d^2=1$。

    **第一步（二次型对角化）**：$\boldsymbol{b}^\top\boldsymbol{S}\boldsymbol{b}=\sum_d\lambda_d c_d^2$，这是特征值的凸组合，故不超过 $\lambda_1$，等号只在 $c_1^2=1$ 即 $\boldsymbol{b}=\pm\boldsymbol{u}_1$ 时成立。

    **第二步（拉格朗日乘子）**：也可写 $\mathcal{L}=\boldsymbol{b}^\top\boldsymbol{S}\boldsymbol{b}+\mu(1-\boldsymbol{b}^\top\boldsymbol{b})$，对 $\boldsymbol{b}$ 求导置零得 $\boldsymbol{S}\boldsymbol{b}=\mu\boldsymbol{b}$，故驻点都是特征向量，目标值等于对应特征值。

    **第三步（$M$ 维情形）**：把 $\boldsymbol{B}$ 扩充为 $\mathbb{R}^D$ 的单位正交基，$\sum_{m=1}^M\boldsymbol{b}_m^\top\boldsymbol{S}\boldsymbol{b}_m=\operatorname{tr}(\boldsymbol{B}^\top\boldsymbol{S}\boldsymbol{B})$；由 Ky Fan 极大极小原理（或对剩余子空间重复第一步），其最大值是前 $M$ 个特征值之和。

    **结论**：主方向按特征值从大到小排列，第 $m$ 个主成分的方差恰为 $\lambda_m$。$\square$

!!! abstract "定理 3.2（重构误差最小化给出同一主成分子空间）"
    在定义 3.1 的记号下，平均平方重构误差为

    $$J_M(\boldsymbol{B})=\frac1N\sum_{n=1}^N\|\boldsymbol{x}_n-\boldsymbol{B}\boldsymbol{B}^\top\boldsymbol{x}_n\|_2^2.$$

    把它写成 $\sum_{j=M+1}^D\boldsymbol{b}_j^\top\boldsymbol{S}\boldsymbol{b}_j$（$\{\boldsymbol{b}_{M+1},\dots,\boldsymbol{b}_D\}$ 为补空间的标准正交基），则 $J_M$ 的最小值为 $\sum_{j=M+1}^D\lambda_j$，在 $\boldsymbol{B}$ 由前 $M$ 个特征向量组成时取得。

??? note "推导"
    **目标**：证明 $J_M(\boldsymbol{B})$ 的最小值等于被丢弃的后 $D-M$ 个特征值之和，且最优 $\boldsymbol{B}$ 由最大的 $M$ 个特征向量张成。

    **已知**：$\boldsymbol{B}^\top\boldsymbol{B}=\boldsymbol{I}_M$，$\boldsymbol{P}=\boldsymbol{B}\boldsymbol{B}^\top$ 是到主成分子空间的正交投影；把 $\boldsymbol{B}$ 补全为 $\mathbb{R}^D$ 的标准正交基 $\boldsymbol{b}_1,\dots,\boldsymbol{b}_D$，则 $\boldsymbol{I}-\boldsymbol{P}=\sum_{j=M+1}^D\boldsymbol{b}_j\boldsymbol{b}_j^\top$。

    **第一步（改写误差）**：$\boldsymbol{x}_n-\boldsymbol{B}\boldsymbol{B}^\top\boldsymbol{x}_n=(\boldsymbol{I}-\boldsymbol{P})\boldsymbol{x}_n=\sum_{j=M+1}^D(\boldsymbol{b}_j^\top\boldsymbol{x}_n)\boldsymbol{b}_j$，由正交性得 $\|\boldsymbol{x}_n-\boldsymbol{B}\boldsymbol{B}^\top\boldsymbol{x}_n\|_2^2=\sum_{j=M+1}^D(\boldsymbol{b}_j^\top\boldsymbol{x}_n)^2$。

    **第二步（换成协方差）**：对 $n$ 求平均并交换求和，$J_M=\sum_{j=M+1}^D\boldsymbol{b}_j^\top\boldsymbol{S}\boldsymbol{b}_j$。这是补空间上 $D-M$ 个正交方向的 Rayleigh 商之和。

    **第三步（选最小的特征值）**：与定理 3.1 同样的论证给出，$D-M$ 维子空间上该和的最小值是 $\sum_{j=M+1}^D\lambda_j$，由最小的 $D-M$ 个特征向量张成；其正交补就是最大的 $M$ 个特征向量。

    **结论**：$\min_{\boldsymbol{B}}J_M=\sum_{j=M+1}^D\lambda_j$，保留的方差为 $\sum_{m=1}^M\lambda_m$；「最小重构误差」与「最大投影方差」是同一件事的两种说法。$\square$

当数据在输入空间中不落在一个线性子空间附近时，可先把 $\boldsymbol{x}$ 映到高维特征空间 $\mathcal{H}$，再在 $\mathcal{H}$ 里做 PCA。由于 PCA 只用到内积，所有计算都可写成核函数 $k(\boldsymbol{x},\boldsymbol{x}')=\langle\boldsymbol{\phi}(\boldsymbol{x}),\boldsymbol{\phi}(\boldsymbol{x}')\rangle_{\mathcal{H}}$ 的形式，不必显式构造 $\boldsymbol{\phi}$。

!!! abstract "命题 3.1（核 PCA）"
    设 $k$ 为半正定核，$\boldsymbol{K}\in\mathbb{R}^{N\times N}$ 为 Gram 矩阵，$K_{ij}=k(\boldsymbol{x}_i,\boldsymbol{x}_j)$。中心化核矩阵为 $\tilde{\boldsymbol{K}}=\boldsymbol{K}-\boldsymbol{1}_N\boldsymbol{K}-\boldsymbol{K}\boldsymbol{1}_N+\boldsymbol{1}_N\boldsymbol{K}\boldsymbol{1}_N$，其中 $\boldsymbol{1}_N=\frac1N\boldsymbol{1}\boldsymbol{1}^\top$。若 $\tilde{\boldsymbol{K}}=\boldsymbol{U}\boldsymbol{\Lambda}\boldsymbol{U}^\top$，$\lambda_1\ge\dots\ge\lambda_N>0$，则第 $m$ 个核主成分的系数为 $\boldsymbol{\alpha}^{(m)}=\boldsymbol{u}_m/\sqrt{\lambda_m}$，新样本的投影为

    $$z_m(\boldsymbol{x})=\sum_{n=1}^N\alpha_n^{(m)}\tilde k(\boldsymbol{x}_n,\boldsymbol{x}),\qquad m=1,\dots,M,$$

    其中 $\tilde k(\boldsymbol{x}_n,\boldsymbol{x})=k(\boldsymbol{x}_n,\boldsymbol{x})-\frac1N\sum_i k(\boldsymbol{x}_i,\boldsymbol{x})-\frac1N\sum_j k(\boldsymbol{x}_n,\boldsymbol{x}_j)+\frac1{N^2}\sum_{i,j}k(\boldsymbol{x}_i,\boldsymbol{x}_j)$ 是中心化核。

??? note "推导"
    **目标**：从特征空间中的 PCA 推出只依赖核矩阵的计算公式。

    **已知**：$\boldsymbol{\phi}_n=\boldsymbol{\phi}(\boldsymbol{x}_n)$，特征空间协方差 $\boldsymbol{C}=\frac1N\sum_n\boldsymbol{\phi}_n\boldsymbol{\phi}_n^\top$；特征向量可写成 $\boldsymbol{v}=\sum_n\alpha_n\boldsymbol{\phi}_n$（它落在样本张成的子空间里）。

    **第一步（特征方程）**：记特征空间的方程为 $\boldsymbol{C}\boldsymbol{v}=\nu\boldsymbol{v}$；两边左乘 $\boldsymbol{\phi}_m^\top$，得 $\frac1N\sum_n\alpha_n k(\boldsymbol{x}_m,\boldsymbol{x}_n)=\nu\alpha_m$，即 $\boldsymbol{K}\boldsymbol{\alpha}=N\nu\boldsymbol{\alpha}$：$\boldsymbol{\alpha}$ 是核矩阵的特征向量，对应特征值 $\lambda=N\nu$。

    **第二步（归一化）**：要求 $\|\boldsymbol{v}\|^2=\boldsymbol{\alpha}^\top\boldsymbol{K}\boldsymbol{\alpha}=1$。若 $\boldsymbol{K}\boldsymbol{u}=\lambda\boldsymbol{u}$（$\lambda$ 为核矩阵特征值），取 $\boldsymbol{\alpha}=\boldsymbol{u}/\sqrt{\lambda}$ 即满足归一化。

    **第三步（中心化与投影）**：特征空间中的数据中心化等价于用 $\tilde{\boldsymbol{K}}$ 代替 $\boldsymbol{K}$，并把新样本的核值同样中心化；投影为 $\langle\boldsymbol{v}_m,\boldsymbol{\phi}(\boldsymbol{x})\rangle=\sum_n\alpha_n^{(m)}\tilde k(\boldsymbol{x}_n,\boldsymbol{x})$，无需知道 $\boldsymbol{\phi}$ 本身。

    **结论**：核 PCA 只需构造 $N\times N$ 的核矩阵并做一次特征分解（存储 $O(N^2)$、计算 $O(N^3)$）；它是在高维（乃至无穷维）特征空间里的线性 PCA，在原输入空间看则是非线性降维。$\square$

## 4. 高斯混合与 EM

单个高斯只能描述一个峰。把多个高斯按权重凸组合，就能逼近多峰分布；代价是似然里出现「对和取对数」，不再有闭式最大似然解。EM 把这个和拆成隐变量后的完全数据似然，用「猜责任度—再拟合」两步迭代求解。

!!! abstract "定义 4.1（高斯混合模型）"
    设混合权重 $\pi_k\ge0$、$\sum_{k=1}^K\pi_k=1$，分量 $\mathcal{N}(\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)$。**高斯混合模型**为

    $$p(\boldsymbol{x}\mid\boldsymbol{\theta})=\sum_{k=1}^K\pi_k\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k),\qquad\boldsymbol{\theta}=\{\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k,\pi_k\}_{k=1}^K.$$

!!! abstract "定义 4.2（责任度）"
    给定参数 $\boldsymbol{\theta}$，第 $k$ 个分量对第 $n$ 个样本的**责任度**为

    $$r_{nk}=\frac{\pi_k\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)}{\sum_{j=1}^K\pi_j\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_j,\boldsymbol{\Sigma}_j)},\qquad N_k=\sum_{n=1}^N r_{nk}.$$

    $r_{nk}$ 是「样本 $n$ 由分量 $k$ 生成」的后验概率，也是把样本软分配给各分量的权重。

!!! abstract "命题 4.1（GMM 的 E 步与 M 步）"
    由当前参数计算责任度（E 步）后，使完全数据对数似然的期望最大的参数更新（M 步）为

    $$\boldsymbol{\mu}_k^{\mathrm{new}}=\frac{1}{N_k}\sum_{n=1}^Nr_{nk}\boldsymbol{x}_n,\qquad\boldsymbol{\Sigma}_k^{\mathrm{new}}=\frac{1}{N_k}\sum_{n=1}^Nr_{nk}(\boldsymbol{x}_n-\boldsymbol{\mu}_k^{\mathrm{new}})(\boldsymbol{x}_n-\boldsymbol{\mu}_k^{\mathrm{new}})^\top,\qquad\pi_k^{\mathrm{new}}=\frac{N_k}{N}.$$

??? note "推导"
    **目标**：从完全数据对数似然的期望出发，推出 $\boldsymbol{\mu}_k$、$\boldsymbol{\Sigma}_k$、$\pi_k$ 的更新公式。

    **已知**：引入指示变量 $z_{nk}\in\{0,1\}$，完全数据似然为 $p(\boldsymbol{x}_n,\boldsymbol{z}_n)=\prod_k[\pi_k\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)]^{z_{nk}}$；E 步后 $\mathbb{E}[z_{nk}]=r_{nk}$。

    **第一步（写 Q 函数）**：完全数据对数似然对后验取期望，

    $$Q(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})=\sum_{n=1}^N\sum_{k=1}^Kr_{nk}\big[\log\pi_k-\tfrac12\log|\boldsymbol{\Sigma}_k|-\tfrac12(\boldsymbol{x}_n-\boldsymbol{\mu}_k)^\top\boldsymbol{\Sigma}_k^{-1}(\boldsymbol{x}_n-\boldsymbol{\mu}_k)\big]+\text{常数}.$$

    **第二步（对均值求导）**：$\partial Q/\partial\boldsymbol{\mu}_k=\sum_nr_{nk}\boldsymbol{\Sigma}_k^{-1}(\boldsymbol{x}_n-\boldsymbol{\mu}_k)=\boldsymbol{0}$，左乘 $\boldsymbol{\Sigma}_k$ 得 $\boldsymbol{\mu}_k=N_k^{-1}\sum_nr_{nk}\boldsymbol{x}_n$。

    **第三步（对协方差求导）**：利用 $\partial\log|\boldsymbol{\Sigma}|/\partial\boldsymbol{\Sigma}=\boldsymbol{\Sigma}^{-1}$ 与 $\partial\operatorname{tr}(\boldsymbol{\Sigma}^{-1}\boldsymbol{A})/\partial\boldsymbol{\Sigma}=-\boldsymbol{\Sigma}^{-1}\boldsymbol{A}\boldsymbol{\Sigma}^{-1}$，置零得 $\boldsymbol{\Sigma}_k=N_k^{-1}\sum_nr_{nk}(\boldsymbol{x}_n-\boldsymbol{\mu}_k)(\boldsymbol{x}_n-\boldsymbol{\mu}_k)^\top$；实践中用更新后的均值代入。

    **第四步（对权重求导）**：$\sum_n\sum_kr_{nk}\log\pi_k$ 在约束 $\sum_k\pi_k=1$ 下用拉格朗日乘子，得 $N_k/\pi_k=\text{常数}$，求和定出常数 $N$，故 $\pi_k=N_k/N$。

    **结论**：E 步算后验责任度，M 步是按责任度加权的均值、协方差与频率；两步交替即 GMM 的 EM。$\square$

EM 为什么可靠？关键恒等式把对数似然拆成「完全数据项」与「隐变量后验的交叉熵」：

!!! abstract "定理 4.1（EM 的单调性）"
    设 $Q(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})=\mathbb{E}_{\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\theta}^{(t)}}[\log p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})]$，$H(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})=-\mathbb{E}_{\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\theta}^{(t)}}[\log p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})]$。则对任意 $\boldsymbol{\theta}$ 有 $\log p(\boldsymbol{X}\mid\boldsymbol{\theta})=Q(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})+H(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})$；且 EM 迭代满足 $\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t+1)})\ge\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t)})$。

??? note "证明"
    **要证**：每一步 EM 都不会降低观测数据的对数似然。

    **已知**：对任意 $\boldsymbol{z}$，$\log p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})=\log p(\boldsymbol{X}\mid\boldsymbol{\theta})+\log p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})$；Gibbs 不等式 $\mathrm{KL}(q\|p)\ge0$，即 $\mathbb{E}_q[\log q]\ge\mathbb{E}_q[\log p]$。

    **第一步（拆解）**：对 $q(\boldsymbol{z})=p(\boldsymbol{z}\mid\boldsymbol{X},\boldsymbol{\theta}^{(t)})$ 取期望，得 $\log p(\boldsymbol{X}\mid\boldsymbol{\theta})=Q(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})+H(\boldsymbol{\theta}\mid\boldsymbol{\theta}^{(t)})$；由 Gibbs 不等式，固定 $q$ 时 $H$ 在 $\boldsymbol{\theta}=\boldsymbol{\theta}^{(t)}$ 处取最小。

    **第二步（下界）**：M 步使 $Q(\boldsymbol{\theta}^{(t+1)}\mid\boldsymbol{\theta}^{(t)})\ge Q(\boldsymbol{\theta}^{(t)}\mid\boldsymbol{\theta}^{(t)})$；E 步的不动点性质给 $H(\boldsymbol{\theta}^{(t+1)}\mid\boldsymbol{\theta}^{(t)})\ge H(\boldsymbol{\theta}^{(t)}\mid\boldsymbol{\theta}^{(t)})$。

    **第三步（相加）**：$\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t+1)})=Q(\boldsymbol{\theta}^{(t+1)}\mid\boldsymbol{\theta}^{(t)})+H(\boldsymbol{\theta}^{(t+1)}\mid\boldsymbol{\theta}^{(t)})\ge Q(\boldsymbol{\theta}^{(t)}\mid\boldsymbol{\theta}^{(t)})+H(\boldsymbol{\theta}^{(t)}\mid\boldsymbol{\theta}^{(t)})=\log p(\boldsymbol{X}\mid\boldsymbol{\theta}^{(t)})$。

    **结论**：EM 的每一步都是对对数似然的单调提升；但它只保证收敛到局部极大或鞍点，不保证全局最优，实践中要多组初值并比较最终似然。$\square$

## 5. SVM 与核技巧

分类器若能把两类分开，往往有无数条分界线；SVM 选其中离最近样本最远的那条。最大化间隔等价于最小化 $\|\boldsymbol{w}\|$，而「允许个别样本越界」的软间隔版本正是经验风险最小化加上 $\ell_2$ 正则。对偶与 KKT 的一般理论见[机器学习的连续优化](continuous-optimization.md)第 4 节。

!!! abstract "定义 5.1（硬间隔与软间隔 SVM）"
    **硬间隔 SVM**：$\min_{\boldsymbol{w},b}\frac12\|\boldsymbol{w}\|_2^2$，约束 $y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)\ge1$，$n=1,\dots,N$。**软间隔 SVM**：$\min_{\boldsymbol{w},b,\boldsymbol{\xi}}\frac12\|\boldsymbol{w}\|_2^2+C\sum_n\xi_n$，约束 $y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)\ge1-\xi_n$、$\xi_n\ge0$，$C>0$ 为惩罚参数。

!!! abstract "定理 5.1（SVM 的对偶问题）"
    软间隔 SVM 的对偶问题为

    $$\min_{\boldsymbol{\alpha}}\ \frac12\sum_{i=1}^N\sum_{j=1}^Ny_iy_j\alpha_i\alpha_j\langle\boldsymbol{x}_i,\boldsymbol{x}_j\rangle-\sum_{i=1}^N\alpha_i\quad\text{s.t.}\quad\sum_{i=1}^Ny_i\alpha_i=0,\ 0\le\alpha_i\le C.$$

    最优解满足 $\boldsymbol{w}^*=\sum_{i=1}^N\alpha_i^*y_i\boldsymbol{x}_i$；只有 $\alpha_i^*>0$ 的样本（支持向量）参与决策函数。

??? note "推导"
    **目标**：消去原变量 $\boldsymbol{w},b,\boldsymbol{\xi}$，得到只含乘子 $\boldsymbol{\alpha}$ 的对偶问题。

    **已知**：拉格朗日乘子 $\alpha_n\ge0$（对应间隔约束）、$\gamma_n\ge0$（对应 $\xi_n\ge0$）；目标与约束对 $\boldsymbol{w}$ 是凸二次的。

    **第一步（写拉格朗日函数）**：$\mathcal{L}=\frac12\|\boldsymbol{w}\|^2+C\sum_n\xi_n-\sum_n\alpha_n[y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)-1+\xi_n]-\sum_n\gamma_n\xi_n$。

    **第二步（对原变量求导置零）**：$\partial\mathcal{L}/\partial\boldsymbol{w}=\boldsymbol{w}-\sum_n\alpha_ny_n\boldsymbol{x}_n=\boldsymbol{0}$ 给出 $\boldsymbol{w}=\sum_n\alpha_ny_n\boldsymbol{x}_n$；$\partial\mathcal{L}/\partial b=-\sum_n\alpha_ny_n=0$；$\partial\mathcal{L}/\partial\xi_n=C-\alpha_n-\gamma_n=0$ 给出 $0\le\alpha_n\le C$。

    **第三步（代回）**：代入后 $\frac12\|\boldsymbol{w}\|^2-\sum_n\alpha_ny_n\langle\boldsymbol{w},\boldsymbol{x}_n\rangle=-\frac12\|\boldsymbol{w}\|^2=-\frac12\sum_{i,j}y_iy_j\alpha_i\alpha_j\langle\boldsymbol{x}_i,\boldsymbol{x}_j\rangle$，含 $\xi_n$ 的项因 $C-\alpha_n-\gamma_n=0$ 消失，故对偶目标为 $\sum_n\alpha_n-\frac12\sum_{i,j}y_iy_j\alpha_i\alpha_j\langle\boldsymbol{x}_i,\boldsymbol{x}_j\rangle$，最大化它等价于定理中的最小化。

    **结论**：对偶只依赖样本间的内积，变量个数是 $N$ 而非特征维数 $D$；$\boldsymbol{w}$ 由支持向量线性组合而成（表示定理）。$\square$

!!! abstract "命题 5.1（KKT 条件与支持向量）"
    在软间隔 SVM 的最优解处，互补松弛条件为 $\alpha_n[y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)-1+\xi_n]=0$ 与 $(C-\alpha_n)\xi_n=0$。因此：$\alpha_n=0$ 的样本满足 $y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)\ge1$；$0<\alpha_n<C$ 的样本恰在间隔边界上（$\xi_n=0$ 且 $y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)=1$）；$\alpha_n=C$ 的样本满足 $y_n(\langle\boldsymbol{w},\boldsymbol{x}_n\rangle+b)\le1$，可能在边界上、间隔内或分错。

!!! abstract "定义 5.2（核函数与核矩阵）"
    函数 $k:\mathcal{X}\times\mathcal{X}\to\mathbb{R}$ 称为**核函数**，若存在 Hilbert 空间 $\mathcal{H}$ 与特征映射 $\boldsymbol{\phi}:\mathcal{X}\to\mathcal{H}$ 使 $k(\boldsymbol{x},\boldsymbol{x}')=\langle\boldsymbol{\phi}(\boldsymbol{x}),\boldsymbol{\phi}(\boldsymbol{x}')\rangle_{\mathcal{H}}$。矩阵 $K_{ij}=k(\boldsymbol{x}_i,\boldsymbol{x}_j)$ 称为 **Gram 矩阵**（核矩阵），它必须对称半正定：$\boldsymbol{z}^\top\boldsymbol{K}\boldsymbol{z}\ge0$。常用例子有多项式核 $k=(\boldsymbol{x}^\top\boldsymbol{x}'+c)^d$（$c\ge0$、$d\in\mathbb{N}$）与高斯核 $k=\exp(-\|\boldsymbol{x}-\boldsymbol{x}'\|^2/(2\sigma^2))$。

!!! abstract "命题 5.2（核技巧）"
    将 SVM 对偶与决策函数中的内积 $\langle\boldsymbol{x}_i,\boldsymbol{x}_j\rangle$ 替换为 $k(\boldsymbol{x}_i,\boldsymbol{x}_j)$，得到在特征空间中线性、在原输入空间中通常非线性的分类器

    $$f(\boldsymbol{x})=\sum_{i=1}^N\alpha_i^*y_i\,k(\boldsymbol{x}_i,\boldsymbol{x})+b^*.$$

    由于对偶只通过核矩阵使用数据，无需显式构造 $\boldsymbol{\phi}$。

核函数把「选分类器」与「选特征表示」解耦：线性核给出线性 SVM，高斯核给出无穷维特征空间中的线性分类器，而原空间看到的是光滑的非线性边界。核的合法性由 Mercer 定理保证——Gram 矩阵半正定即可作为核使用。

## 例题

!!! example "例 1.1（岭回归的闭式解）"
    设 $\boldsymbol{\Phi}=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix}$，$\boldsymbol{y}=(1,2,3)^\top$。分别求 $\lambda=0$ 与 $\lambda=1$ 时的岭回归解，并比较系数范数。

??? note "解答"
    先算 $\boldsymbol{\Phi}^\top\boldsymbol{\Phi}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$\boldsymbol{\Phi}^\top\boldsymbol{y}=(1+3,\,2+3)^\top=(4,5)^\top$。

    $\lambda=0$：解 $2\theta_1+\theta_2=4$、$\theta_1+2\theta_2=5$，得 $\boldsymbol{\theta}=(1,2)^\top$，$\|\boldsymbol{\theta}\|_2=\sqrt5\approx2.236$。

    $\lambda=1$：$\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\boldsymbol{I}=\begin{pmatrix}3&1\\1&3\end{pmatrix}$，逆为 $\frac18\begin{pmatrix}3&-1\\-1&3\end{pmatrix}$，故 $\boldsymbol{\theta}=\frac18(12-5,\,-4+15)^\top=(7/8,11/8)^\top$，$\|\boldsymbol{\theta}\|_2=\sqrt{170}/8\approx1.630$。

    验证正规方程：$3\times0.875+1\times1.375=4$，$0.875+3\times1.375=5$。系数被向零收缩，且两个高度相关的方向一起缩小；$\lambda$ 越大收缩越强，$\lambda\to\infty$ 时趋向零向量。$\square$

!!! example "例 2.1（PCA 的特征分解）"
    设中心化数据的协方差矩阵为 $\boldsymbol{S}=\begin{pmatrix}3&1\\1&3\end{pmatrix}$。求两个主方向、特征值，以及 $M=1$ 时的方差贡献率与重构误差。

??? note "解答"
    特征多项式 $\det(\boldsymbol{S}-\lambda\boldsymbol{I})=(3-\lambda)^2-1=(2-\lambda)(4-\lambda)$，故 $\lambda_1=4$、$\lambda_2=2$。

    $\lambda_1=4$：$\boldsymbol{S}-4\boldsymbol{I}=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$，特征向量 $\boldsymbol{b}_1=(1,1)^\top/\sqrt2$。$\lambda_2=2$：对应 $\boldsymbol{b}_2=(1,-1)^\top/\sqrt2$。

    $M=1$ 时保留方差 $\lambda_1=4$，总方差 $\operatorname{tr}\boldsymbol{S}=6$，贡献率 $4/6=2/3$；重构误差 $J_1=\lambda_2=2$，占总方差 $1/3$。一维编码就是 $z=(x_1+x_2)/\sqrt2$。$\square$

!!! example "例 3.1（EM 的一次迭代）"
    一维数据 $\mathcal{X}=\{-2,-1,1,2\}$，取 $K=2$、初始 $\mu_1=-2$、$\mu_2=2$、$\sigma_1^2=\sigma_2^2=1$、$\pi_1=\pi_2=1/2$。做一次 E 步并更新均值与方差。

??? note "解答"
    两个分量方差相同、权重相同，故对数密度比只由均值差给出：$\log\frac{\mathcal{N}(x\mid-2,1)}{\mathcal{N}(x\mid2,1)}=-4x$，于是 $r_{n1}=1/(1+e^{4x_n})$。代入 $x=-2,-1,1,2$ 得 $r_{n1}\approx0.9997,\,0.9820,\,0.0180,\,0.0003$。

    对称性给 $N_1=N_2=2$，权重保持 $\pi_1=\pi_2=1/2$。

    $\mu_1^{\mathrm{new}}=\frac{1}{2}\big[0.9997(-2)+0.9820(-1)+0.0180(1)+0.0003(2)\big]\approx\frac{-2.9628}{2}\approx-1.4814$，$\mu_2^{\mathrm{new}}\approx1.4814$。

    $\sigma_1^{2,\mathrm{new}}=\frac{1}{2}\big[0.9997(-2+1.4814)^2+0.9820(-1+1.4814)^2+0.0180(1+1.4814)^2+0.0003(2+1.4814)^2\big]\approx0.305$，另一分量同值。

    读法：责任度接近 $1$ 的样本把均值拉向自己，两个均值从 $\pm2$ 向数据中心靠拢，方差缩小；下一轮责任度会更「硬」，直到对数似然不再上升。$\square$

## 习题

1. 证明岭回归等价于在增广数据上做最小二乘：$\min_{\boldsymbol{\theta}}\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|^2+\lambda\|\boldsymbol{\theta}\|^2=\min_{\boldsymbol{\theta}}\|\tilde{\boldsymbol{y}}-\tilde{\boldsymbol{\Phi}}\boldsymbol{\theta}\|^2$，其中 $\tilde{\boldsymbol{y}}=(\boldsymbol{y};\boldsymbol{0})$、$\tilde{\boldsymbol{\Phi}}=(\boldsymbol{\Phi};\sqrt{\lambda}\boldsymbol{I})$。
2. 设 $\boldsymbol{S}=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，求两个主方向与特征值；取 $M=1$ 时求重构误差 $J_1$ 与方差贡献率。
3. 对单样本硬间隔 SVM：$\min_{\boldsymbol{w}}\frac12\|\boldsymbol{w}\|^2$ s.t. $\boldsymbol{w}^\top\boldsymbol{x}\ge1$，$\boldsymbol{x}=(3,4)^\top$。求 $\boldsymbol{w}^*$、间隔 $1/\|\boldsymbol{w}\|$ 与对偶乘子 $\alpha^*$。

??? note "习题答案"
    **1.** 把增广目标展开：$\|\tilde{\boldsymbol{y}}-\tilde{\boldsymbol{\Phi}}\boldsymbol{\theta}\|^2=\|\boldsymbol{y}-\boldsymbol{\Phi}\boldsymbol{\theta}\|^2+\|\sqrt{\lambda}\boldsymbol{\theta}\|^2$，第二项即 $\lambda\|\boldsymbol{\theta}\|^2$。增广设计矩阵的 Gram 矩阵为 $\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I}$，由定理 2.2 得 $\hat{\boldsymbol{\theta}}=(\boldsymbol{\Phi}^\top\boldsymbol{\Phi}+\lambda\boldsymbol{I})^{-1}\boldsymbol{\Phi}^\top\boldsymbol{y}$——正则化只是往设计矩阵下方补了 $\sqrt{\lambda}\boldsymbol{I}$、往标签下方补了零。
    **2.** $\det(\boldsymbol{S}-\lambda\boldsymbol{I})=(2-\lambda)^2-1$，故 $\lambda_1=3$、$\lambda_2=1$；对应单位特征向量 $\boldsymbol{b}_1=(1,1)^\top/\sqrt2$、$\boldsymbol{b}_2=(1,-1)^\top/\sqrt2$。$J_1=\lambda_2=1$，总方差 $4$，贡献率 $3/4$。
    **3.** 由 KKT，$\boldsymbol{w}=\alpha\boldsymbol{x}$ 且约束积极 $\alpha\|\boldsymbol{x}\|^2=1$，故 $\alpha^*=1/25=0.04$，$\boldsymbol{w}^*=(3/25,4/25)^\top$，$\|\boldsymbol{w}^*\|=1/5$，间隔为 $5$。对偶函数 $g(\alpha)=\alpha-\frac12\alpha^2\|\boldsymbol{x}\|^2$ 在 $\alpha=1/25$ 取最大值 $1/50=0.02$，与原问题最优值 $\frac12\|\boldsymbol{w}^*\|^2=1/50$ 相等（强对偶）。

## 相关页面

- 同模块：[机器学习数学基础](index.md)、[线性代数与矩阵分解](linear-algebra.md)、[概率、分布与推断](probability-distributions.md)、[机器学习的连续优化](continuous-optimization.md)
- 线性代数与数值：[线性代数](../linear-algebra/index.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)、[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)
- 最优化：[Lagrange 函数与弱对偶](../opt/duality-basics.md)、[最优性条件](../opt/optimality.md)
- 机器学习：[密度估计与 EM 算法](../../cs/ml/density-estimation.md)、[潜变量与线性因子模型](../../cs/ml/latent-variable-models.md)、[机器学习与深度学习](../../cs/ml/index.md)
