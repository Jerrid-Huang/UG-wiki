# 密度估计与 EM 算法

只有样本时，密度估计要回答样本背后的分布是什么。参数化方法把密度限制在有限参数的分布族，非参数方法只留一个带宽，混合模型用若干分量描述多峰数据并由期望最大化（expectation–maximization，EM）求解。本页先给最大似然与核密度估计，再推导混合模型的 E/M 步与模型选择准则，最后落到潜变量（latent variable）模型。

!!! tip "前置与后续"
    前置：随机变量、期望与条件分布；最大似然与指数族见[概率分布与推断](bishop-probabilistic.md)；步长与迭代见[梯度下降法](../../math/opt/gradient-descent.md)。
    后续：[生成模型](bishop-generative.md)把离散潜变量换成连续变量并用变分下界训练；本区索引见[机器学习](index.md)。

## 1. 参数化密度估计与最大似然

设观测 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_N\in\mathbb{R}^D$ 独立同分布，密度属于参数族 $\{p(\boldsymbol{x}\mid\boldsymbol{\theta}):\boldsymbol{\theta}\in\Theta\}$。**对数似然**为 $\ell(\boldsymbol{\theta})=\sum_{n=1}^{N}\ln p(\boldsymbol{x}_n\mid\boldsymbol{\theta})$，**最大似然估计**（maximum likelihood estimate，MLE）为 $\hat{\boldsymbol{\theta}}=\arg\max_{\boldsymbol{\theta}\in\Theta}\ell(\boldsymbol{\theta})$。

!!! abstract "定义 1.1（指数族）"
    若族可写成 $p(\boldsymbol{x}\mid\boldsymbol{\theta})=h(\boldsymbol{x})\,g(\boldsymbol{\theta})\exp\!\big(\boldsymbol{\theta}^{\top}\boldsymbol{u}(\boldsymbol{x})\big)$，称其为**指数族**（exponential family），$\boldsymbol{u}(\boldsymbol{x})$ 为**充分统计量**（sufficient statistic）。

!!! abstract "定理 1.1（指数族的 MLE 是矩匹配）"
    在定义 1.1 下，若 $\hat{\boldsymbol{\theta}}$ 是内点极大值，则

    $$\mathbb{E}_{\hat{\boldsymbol{\theta}}}\big[\boldsymbol{u}(\boldsymbol{x})\big]=\frac{1}{N}\sum_{n=1}^{N}\boldsymbol{u}(\boldsymbol{x}_n).$$

??? note "证明"
    **要证**：$\hat{\boldsymbol{\theta}}$ 使模型期望统计量等于样本平均统计量。

    **已知**：归一化恒等式 $g(\boldsymbol{\theta})\int h(\boldsymbol{x})\,e^{\boldsymbol{\theta}^{\top}\boldsymbol{u}(\boldsymbol{x})}\,\mathrm{d}\boldsymbol{x}=1$；$\ell(\boldsymbol{\theta})=\sum_n\ln h(\boldsymbol{x}_n)+N\ln g(\boldsymbol{\theta})+\boldsymbol{\theta}^{\top}\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$。

    **第一步（对归一化恒等式求梯度）**：两边对 $\boldsymbol{\theta}$ 求梯度并除以 $g(\boldsymbol{\theta})$，用归一化条件得 $\nabla\ln g(\boldsymbol{\theta})=-\mathbb{E}_{\boldsymbol{\theta}}[\boldsymbol{u}(\boldsymbol{x})]$。

    **第二步（令似然梯度为零）**：$\nabla\ell(\hat{\boldsymbol{\theta}})=N\nabla\ln g(\hat{\boldsymbol{\theta}})+\sum_n\boldsymbol{u}(\boldsymbol{x}_n)=\boldsymbol{0}$，代入第一步得 $N\,\mathbb{E}_{\hat{\boldsymbol{\theta}}}[\boldsymbol{u}]=\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$，两边除以 $N$。

    **结论**：MLE 把模型矩对齐到样本矩；Bernoulli 的 $\boldsymbol{u}(x)=x$ 给出样本均值，高斯给出样本均值与样本协方差。$\square$

样本只通过 $\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$ 进入似然，充分统计量因此压缩了数据。若真实密度不在族内，MLE 收敛到族内与真实分布 Kullback–Leibler（KL）距离最小的分布；参数估计误差按 $N^{-1/2}$ 缩小，这是下面非参数方法的参照。

## 2. 非参数方法：核密度估计

直方图把轴切成等宽箱，用箱内频率除以箱宽估计密度，只依赖箱宽 $h$；核密度估计把每个样本摊成一个小核再叠加，得到连续曲线。两者都用带宽平衡偏差与方差。下面先看 $D=1$ 的情形，记标量样本为 $x_1,\dots,x_N$。

!!! abstract "定义 2.1（核密度估计）"
    设核 $K$ 满足 $K\ge0$、$\int K(u)\,\mathrm{d}u=1$、$\int uK(u)\,\mathrm{d}u=0$、$\mu_2(K)=\int u^2K(u)\,\mathrm{d}u<\infty$，记 $R(K)=\int K(u)^2\,\mathrm{d}u$。带宽为 $h$ 的**核密度估计**（kernel density estimation）为

    $$\hat{p}(x)=\frac{1}{Nh}\sum_{n=1}^{N}K\!\left(\frac{x-x_n}{h}\right).$$

    高斯核 $K(u)=\frac{1}{\sqrt{2\pi}}e^{-u^2/2}$ 满足 $\mu_2(K)=1$、$R(K)=\frac{1}{2\sqrt{\pi}}$。

!!! abstract "定理 2.1（核密度估计的偏差、方差与最优带宽）"
    在定义 2.1 下，若 $p$ 在 $x$ 处二阶可微、$h\to0$ 且 $Nh\to\infty$，则

    $$\mathbb{E}[\hat{p}(x)]-p(x)=\frac{h^2}{2}\mu_2(K)\,p''(x)+o(h^2),\qquad \mathrm{Var}[\hat{p}(x)]=\frac{p(x)R(K)}{Nh}+o\!\left(\frac{1}{Nh}\right).$$

    最小化均方误差主项得

    $$h^*=\left(\frac{R(K)}{\mu_2(K)^2\,N\int (p'')^2}\right)^{1/5},$$

    积分后误差按 $N^{-4/5}$ 下降。

??? note "推导"
    **要证**：偏差与方差的主项，以及最优带宽阶。

    **已知**：$\hat{p}(x)=\frac{1}{Nh}\sum_nK\!\big(\frac{x-x_n}{h}\big)$，各 $x_n$ 独立同分布；核满足定义 2.1 的条件；$p$ 二阶可微。

    **第一步（期望）**：令 $u=(x-z)/h$，则 $\mathbb{E}[\hat{p}(x)]=\int K(u)\,p(x-hu)\,\mathrm{d}u$。代入 $p(x-hu)=p(x)-hu\,p'(x)+\frac{h^2u^2}{2}p''(x)+o(h^2)$，分别积出 $p(x)$、$0$、$\frac{h^2}{2}\mu_2(K)p''(x)$。

    **第二步（方差）**：由独立性，$\mathrm{Var}[\hat{p}(x)]=\frac{1}{Nh^2}\mathrm{Var}\big[K\!\big(\frac{x-x_1}{h}\big)\big]$，而

    $$\mathbb{E}\!\left[K\!\left(\frac{x-x_1}{h}\right)^2\right]=\int K(u)^2p(x-hu)\,h\,\mathrm{d}u=h\,R(K)\,p(x)+o(h),$$

    故主项为 $\frac{p(x)R(K)}{Nh}$。

    **第三步（最优带宽）**：令 $\frac{\mathrm{d}}{\mathrm{d}h}\big[\frac{h^4}{4}\mu_2^2(p'')^2+\frac{pR(K)}{Nh}\big]=0$，得 $h^5=\frac{pR(K)}{\mu_2^2(p'')^2N}$；对 $x$ 积分即得 $h^*$ 与 $N^{-4/5}$ 的误差阶。

    **结论**：带宽增大压低方差但抬高偏差，最优值是两者的折中。$\square$

实践中 $p''$ 未知，$\mathrm{IQR}$ 为四分位距，Silverman 规则 $h=0.9\min\big(\hat{\sigma},\mathrm{IQR}/1.34\big)N^{-1/5}$ 与 Scott 规则 $h=1.06\hat{\sigma}N^{-1/5}$ 用高斯参考密度替代 $\int(p'')^2$。指数 $N^{-1/5}$ 很钝：样本增到 $100$ 倍，最优带宽只降到约 $0.40$ 倍（例 2.1）。直方图的箱内常数假设留下 $O(h^2)$ 的积分偏差，与方差权衡给出 $h\propto N^{-1/3}$、误差 $N^{-2/3}$。

## 3. 混合模型与 EM

多峰或异质数据用若干简单分量的加权和描述。对数似然中出现 $\ln\sum_k$，直接求导没有闭式解；把「样本来自哪个分量」看成未观测潜变量，就可用交替算法求解。

!!! abstract "定义 3.1（高斯混合与责任度）"
    设分量数为 $K$，潜变量 $\boldsymbol{z}$ 取 one-hot 编码（仅一位为 $1$）、$p(z_k=1)=\pi_k$、$\sum_k\pi_k=1$，且 $p(\boldsymbol{x}\mid z_k=1)=\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)$。**高斯混合**为

    $$p(\boldsymbol{x}\mid\boldsymbol{\theta})=\sum_{k=1}^{K}\pi_k\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k),\qquad \boldsymbol{\theta}=\{\pi_k,\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k\}_{k=1}^{K}.$$

    给定参数后，**责任度**（responsibility）为 $\gamma_{nk}=p(z_{nk}=1\mid\boldsymbol{x}_n,\boldsymbol{\theta})$，记 $N_k=\sum_n\gamma_{nk}$。

!!! abstract "定理 3.1（ELBO 分解与 EM 的单调性）"
    对任意分布 $q(\boldsymbol{Z})$ 与参数 $\boldsymbol{\theta}$，

    $$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=\mathcal{L}(q,\boldsymbol{\theta})+\mathrm{KL}\big(q(\boldsymbol{Z})\,\|\,p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})\big),$$

    其中 $\mathcal{L}(q,\boldsymbol{\theta})=\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\ln\frac{p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})}{q(\boldsymbol{Z})}$ 为**证据下界**（evidence lower bound，ELBO）。E 步更新 $q$、M 步最大化 $\mathcal{L}$ 的迭代不降低 $\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})$。

??? note "证明"
    **要证**：分解式成立，且一轮 E 步与 M 步不降低对数似然。

    **已知**：$\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})=1$；Jensen 不等式 $\ln\mathbb{E}[Y]\ge\mathbb{E}[\ln Y]$；KL 非负。

    **第一步（写成期望并用 Jensen）**：

    $$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=\ln\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\frac{p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})}{q(\boldsymbol{Z})}\ge\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\ln\frac{p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})}{q(\boldsymbol{Z})}=\mathcal{L}(q,\boldsymbol{\theta}),$$

    等号当且仅当 $q(\boldsymbol{Z})\propto p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})$。

    **第二步（差距是 KL）**：$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})-\mathcal{L}(q,\boldsymbol{\theta})=\mathrm{KL}\big(q\,\|\,p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})\big)\ge0$，故取后验时下界取等。

    **第三步（交替上升）**：E 步取 $q^{\mathrm{new}}=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{old}})$，使 $\mathcal{L}(q^{\mathrm{new}},\boldsymbol{\theta}^{\mathrm{old}})=\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}})$；M 步取 $\boldsymbol{\theta}^{\mathrm{new}}=\arg\max_{\boldsymbol{\theta}}\mathcal{L}(q^{\mathrm{new}},\boldsymbol{\theta})$，故 $\mathcal{L}(q^{\mathrm{new}},\boldsymbol{\theta}^{\mathrm{new}})\ge\mathcal{L}(q^{\mathrm{new}},\boldsymbol{\theta}^{\mathrm{old}})$，再由第二步得 $\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{new}})\ge\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}})$。

    **结论**：EM 是在下界上做坐标上升，似然单调不降。$\square$

!!! abstract "定理 3.2（高斯混合的 E 步与 M 步）"
    在定义 3.1 下，E 步为

    $$\gamma_{nk}=\frac{\pi_k\,\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)}{\sum_{j=1}^{K}\pi_j\,\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_j,\boldsymbol{\Sigma}_j)},$$

    M 步为

    $$\boldsymbol{\mu}_k=\frac{1}{N_k}\sum_{n}\gamma_{nk}\boldsymbol{x}_n,\qquad \boldsymbol{\Sigma}_k=\frac{1}{N_k}\sum_{n}\gamma_{nk}(\boldsymbol{x}_n-\boldsymbol{\mu}_k)(\boldsymbol{x}_n-\boldsymbol{\mu}_k)^{\top},\qquad \pi_k=\frac{N_k}{N}.$$

??? note "推导"
    **要证**：最大化 $\mathcal{L}$ 给出上述三组更新式。

    **已知**：固定 $\boldsymbol{\theta}$ 时 $\mathcal{L}$ 关于 $q$ 取最大在 $q=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})$；$\mathcal{L}=\sum_n\sum_k\gamma_{nk}\{\ln\pi_k+\ln\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)\}-\sum_n\sum_k\gamma_{nk}\ln\gamma_{nk}$，末项与 $\boldsymbol{\theta}$ 无关；高斯对数密度为 $-\frac12(\boldsymbol{x}-\boldsymbol{\mu})^{\top}\boldsymbol{\Sigma}^{-1}(\boldsymbol{x}-\boldsymbol{\mu})-\frac12\ln|\boldsymbol{\Sigma}|+\text{const}$；约束 $\sum_k\pi_k=1$。

    **第一步（E 步）**：对每个样本用贝叶斯公式展开 $p(z_{nk}=1\mid\boldsymbol{x}_n,\boldsymbol{\theta})$，分母为 $\sum_j\pi_j\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_j,\boldsymbol{\Sigma}_j)$，即得 E 步公式。

    **第二步（对 $\boldsymbol{\mu}_k$ 求导）**：$\frac{\partial\mathcal{L}}{\partial\boldsymbol{\mu}_k}=\sum_n\gamma_{nk}\boldsymbol{\Sigma}_k^{-1}(\boldsymbol{x}_n-\boldsymbol{\mu}_k)=\boldsymbol{0}$，由 $\boldsymbol{\Sigma}_k^{-1}$ 可逆得加权均值。

    **第三步（对 $\pi_k$ 与 $\boldsymbol{\Sigma}_k$ 求导）**：对 $\mathcal{L}+\lambda\big(\sum_k\pi_k-1\big)$ 求导得 $\pi_k=N_k/(-\lambda)$，对 $k$ 求和并用约束得 $-\lambda=N$，故 $\pi_k=N_k/N$；对 $\boldsymbol{\Sigma}_k^{-1}$ 求导并整理得加权协方差式。

    **结论**：E 步逐样本算责任度，M 步做加权平均，两步都是闭式。$\square$

单调性只保证似然不降，不保证到全局最大：似然曲面有多个局部极大值，分量标号置换又给出 $K!$ 个等价解，两个分量重合时参数不可辨识。还有退化：某分量只抓住一个样本并使 $\boldsymbol{\Sigma}_k\to0$ 时似然发散，最大似然解不存在——这是过拟合在密度估计里的原型。实践中用 k-means 初始化均值、多组随机重启，并对协方差加小量正则。

## 4. 模型选择与维度灾难

选 $h$、选 $K$、选参数族都是模型选择。训练似然不能作标准：模型越灵活训练似然越高，直至发散。需要的量是新数据上的期望对数似然，交叉验证直接估计它，信息准则用参数个数加惩罚，常用的是贝叶斯信息准则（Bayesian information criterion，BIC）与赤池信息准则（Akaike information criterion，AIC）。

!!! abstract "定理 4.1（BIC 的 Laplace 近似）"
    设模型 $M$ 的参数维数为 $p$，$\hat{\boldsymbol{\theta}}$ 为 $p(\boldsymbol{X}\mid\boldsymbol{\theta})p(\boldsymbol{\theta})$ 的极大点，$\boldsymbol{H}=-\nabla^2\ln\big[p(\boldsymbol{X}\mid\boldsymbol{\theta})p(\boldsymbol{\theta})\big]\big|_{\hat{\boldsymbol{\theta}}}$。当 $\frac{1}{2}\ln|\boldsymbol{H}|=\frac{p}{2}\ln N+O(1)$ 时，

    $$\mathrm{BIC}=-2\ln p(\boldsymbol{X}\mid\hat{\boldsymbol{\theta}})+p\ln N.$$

    两模型比较时 BIC 小者证据大；AIC 的惩罚项为 $2p$，不随 $N$ 增长。

??? note "推导"
    **要证**：边际似然的高斯积分近似给出 BIC。

    **已知**：$f(\boldsymbol{\theta})=\ln\big[p(\boldsymbol{X}\mid\boldsymbol{\theta})p(\boldsymbol{\theta})\big]$ 在 $\hat{\boldsymbol{\theta}}$ 处取极大，$\nabla f(\hat{\boldsymbol{\theta}})=\boldsymbol{0}$，$\boldsymbol{H}=-\nabla^2f(\hat{\boldsymbol{\theta}})$ 正定；高斯积分 $\int e^{-\frac12\boldsymbol{u}^{\top}\boldsymbol{H}\boldsymbol{u}}\,\mathrm{d}\boldsymbol{u}=(2\pi)^{p/2}|\boldsymbol{H}|^{-1/2}$。

    **第一步（众数处展开）**：$f(\boldsymbol{\theta})=f(\hat{\boldsymbol{\theta}})-\frac12(\boldsymbol{\theta}-\hat{\boldsymbol{\theta}})^{\top}\boldsymbol{H}(\boldsymbol{\theta}-\hat{\boldsymbol{\theta}})+O(\|\boldsymbol{\theta}-\hat{\boldsymbol{\theta}}\|^3)$，一次项因梯度为零而消失。

    **第二步（高斯积分）**：

    $$\int e^{f(\boldsymbol{\theta})}\,\mathrm{d}\boldsymbol{\theta}\approx e^{f(\hat{\boldsymbol{\theta}})}\int e^{-\frac12\boldsymbol{u}^{\top}\boldsymbol{H}\boldsymbol{u}}\,\mathrm{d}\boldsymbol{u}=e^{f(\hat{\boldsymbol{\theta}})}\,(2\pi)^{p/2}|\boldsymbol{H}|^{-1/2}.$$

    **第三步（取对数并粗化）**：两边取对数得第一式；$\frac12\ln|\boldsymbol{H}|=\frac{p}{2}\ln N+O(1)$，并入先验与常数项后 $\ln p(\boldsymbol{X}\mid M)\approx\ln p(\boldsymbol{X}\mid\hat{\boldsymbol{\theta}})-\frac{p}{2}\ln N$，乘 $-2$ 即 BIC。

    **结论**：BIC 是对边际似然的近似，$\ln N$ 的惩罚比 AIC 的 $2$ 重，更倾向简单模型。$\square$

交叉验证把数据分成 $F$ 折轮流留出，拟合后计算留出折的对数似然并平均，对 $h$ 与 $K$ 都适用，代价是重训 $F$ 次。比较不同 $K$ 前要固定分量标号约定；$K$ 过大时某分量退化成单点尖峰，协方差下限比 $p\ln N$ 惩罚更直接。维度灾难同时打击非参数方法：$D$ 维直方图每轴 $M$ 个箱要 $M^D$ 个格子；核密度的方差变成 $O(1/(Nh^D))$、偏差仍是 $O(h^2)$，故 $h^*\propto N^{-1/(4+D)}$、误差按 $N^{-4/(4+D)}$ 下降，$D=10$ 时指数只有 $2/7$。这正是高维下改用混合、流形或神经网络等低维结构的原因。

## 5. 与潜变量模型和 k-means 的联系

混合模型是最简单的潜变量模型：潜变量离散、分量密度为高斯、EM 是它的最大似然算法。把潜变量换成连续变量、把 $q$ 放宽为可学习的近似族，就得到变分推断与变分自编码器的训练目标。方差趋零时责任度退化为硬分配，EM 也就退化为 k-means。

!!! abstract "定理 5.1（k-means 是等方差混合的极限）"
    设 $\boldsymbol{\Sigma}_k=\sigma^2\boldsymbol{I}$、$\pi_k=\frac{1}{K}$。当 $\sigma^2\to0$ 时

    $$\gamma_{nk}\longrightarrow\mathbf{1}\!\left\{k=\arg\min_{j}\|\boldsymbol{x}_n-\boldsymbol{\mu}_j\|^2\right\},$$

    且 $2\sigma^2\mathcal{L}$ 收敛到 $-\sum_n\min_k\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2$ 加常数，与最小化簇内平方和同解。

??? note "证明"
    **要证**：责任度极限是硬分配，目标极限是 k-means 目标。

    **已知**：等方差等权重时 $\gamma_{nk}\propto\exp\big(-\|{\boldsymbol{x}}_n-\boldsymbol{\mu}_k\|^2/(2\sigma^2)\big)$；记 $z_n$ 为 $\boldsymbol{x}_n$ 所属分量的编号，完整数据对数似然为 $-\frac{1}{2\sigma^2}\sum_n\|\boldsymbol{x}_n-\boldsymbol{\mu}_{z_n}\|^2-\frac{N}{2}\ln(2\pi\sigma^2)+\sum_n\ln\pi_{z_n}$。

    **第一步（责任度极限）**：对 $j\ne k$，$\frac{\gamma_{nk}}{\gamma_{nj}}=\exp\!\left(-\frac{\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2-\|\boldsymbol{x}_n-\boldsymbol{\mu}_j\|^2}{2\sigma^2}\right)$。若 $k$ 是最近中心，指数中的差 $\le0$，比值趋于无穷，故 $\gamma_{nk}\to1$、其余趋于 $0$。

    **第二步（M 步极限）**：硬分配下 $\gamma_{nk}\in\{0,1\}$，$N_k$ 是分给 $k$ 的样本数，$\boldsymbol{\mu}_k$ 就是簇均值；$\pi_k=1/K$ 时 $\sum_n\ln\pi_{z_n}=-N\ln K$ 为常数。

    **第三步（目标对齐）**：$\sum_k\gamma_{nk}\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2\to\min_k\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2$，故 $2\sigma^2\mathcal{L}\to-\sum_n\min_k\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2$ 加常数，最大化 $\mathcal{L}$ 等价于最小化簇内平方和。

    **结论**：硬分配快但抹掉归属不确定性，软责任度慢却给出归属概率并接上连续潜变量。$\square$

## 例题

!!! example "例 2.1（数值：用 Silverman 规则选带宽）"
    某组样本 $N=100$，样本标准差 $\hat{\sigma}=1.2$，四分位距 $\mathrm{IQR}=1.6$。按 Silverman 规则求带宽 $h$；若样本增到 $N=10^4$，$h$ 变为多少？

??? note "解答"
    **求解**：两次样本量下的带宽。

    Silverman 规则为 $h=0.9\min\big(\hat{\sigma},\mathrm{IQR}/1.34\big)N^{-1/5}$。$\mathrm{IQR}/1.34=1.6/1.34\approx1.194<1.2$，取 $1.194$；由 $100^{1/5}\approx2.512$ 得 $h\approx0.9\times1.194/2.512\approx0.428$。

    $N=10^4$ 时 $N^{1/5}\approx6.310$，$h\approx0.9\times1.194/6.310\approx0.170$。样本量增 $100$ 倍，带宽只缩到 $10^{-2/5}\approx0.40$ 倍，印证 $N^{-1/5}$ 的钝性。$\square$

!!! example "例 3.1（算法轨迹：一次 EM 迭代）"
    一维两分量混合，初始均值 $\mu_1^{(0)}=0$、$\mu_2^{(0)}=4$，$\sigma^2=1$、$\pi_1=\pi_2=\frac12$，数据为 $x_1=0.5$、$x_2=1.5$。做一次 E 步与 M 步。

??? note "解答"
    **求解**：责任度与更新后的参数。

    等方差等权重时 $\gamma_{n1}/\gamma_{n2}=\exp\big(((x_n-\mu_2)^2-(x_n-\mu_1)^2)/(2\sigma^2)\big)$，故 $\gamma_{n1}=\frac{1}{1+\exp\big(-((x_n-\mu_2)^2-(x_n-\mu_1)^2)/(2\sigma^2)\big)}$。

    $x_1=0.5$：指数 $(3.5^2-0.5^2)/2=6$，$\gamma_{11}\approx0.9975$；$x_2=1.5$：指数 $(2.5^2-1.5^2)/2=2$，$\gamma_{21}\approx0.8808$。于是 $N_1=1.8783$、$N_2=0.1217$。

    M 步给出 $\mu_1\approx(0.4988+1.3212)/1.8783\approx0.969$、$\mu_2\approx(0.0013+0.1788)/0.1217\approx1.480$、$\pi_1=N_1/2\approx0.939$。初始在 $4$ 的分量只占约 $6\%$ 的责任度，仍被拉回 $1.48$；更新完全由责任度加权，这是局部极值与退化的来源。$\square$

## 习题

1. 设直方图箱宽为 $h$，$p$ 在箱内一阶可微，积分平方误差 $\mathrm{ISE}=\int(\hat{p}(x)-p(x))^2\,\mathrm{d}x$。证明 $\mathrm{ISE}\approx\frac{h^2}{12}\int(p')^2+\frac{1}{Nh}$，并求最优箱宽的量级。
2. 证明高斯混合的似然对分量标号置换不变；并说明两个分量初始参数完全相同时 EM 为何停在原地。

??? note "习题答案"
    **1.** 箱上 $\hat{p}$ 为常数 $n_j/(Nh)$，故 $\mathbb{E}[\hat{p}]=p_j/h$、$\mathrm{Var}[\hat{p}]=p_j(1-p_j)/(Nh^2)$。箱内 $p$ 与箱均值之差的平方平均约为 $\frac{h^2}{12}(p')^2$，乘箱长求和得积分偏差 $\frac{h^2}{12}\int(p')^2$；方差关于 $x$ 积分得 $1/(Nh)$。于是对 $\frac{h^2}{12}\int(p')^2+\frac{1}{Nh}$ 求导得 $h^3=6/\big(N\int(p')^2\big)$，即 $h^*\propto N^{-1/3}$、$\mathrm{ISE}\propto N^{-2/3}$。

    **2.** 似然是 $\sum_k$ 的对称函数，对分量重标号只重排求和顺序，故不变；每个解都有 $K!$ 个拷贝，比较不同 $K$ 前需固定标号约定。若两分量初始参数相同，它们对每个样本的责任度相等、M 步更新也相等，于是永远保持相同——这是 $\mathcal{L}$ 的驻点而非极大点，把二者稍许分开即可使下界上升。

## 相关页面

- 本区：[机器学习](index.md)：本区页面总览与四条阅读线。
- 先修：[概率分布与推断](bishop-probabilistic.md)：指数族、最大似然与偏差—方差分解，第 1–2 节的概率语言来源。
- 先修：[梯度下降法](../../math/opt/gradient-descent.md)：EM 两步都可看作对下界的优化，那里给出步长与收敛的语言。
- 后续：[生成模型](bishop-generative.md)：把后验下界推广为变分下界，对应第 5 节的延伸。
