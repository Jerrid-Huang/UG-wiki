# 密度估计与 EM 算法

只有样本时，最直接的问题是：它们背后的概率密度长什么样？参数化方法把答案限制在一个由有限个参数决定的分布族里，非参数方法让答案随数据自由伸缩、只留一个带宽，而多峰数据需要混合模型——它的对数似然里有对数求和，EM 用一组责任度把难解的最大化拆成两步闭式更新。这一页沿这条线走：最大似然与指数族、直方图与核密度估计、高斯混合的 E/M 步与单调性、模型选择与维度灾难，最后把 EM 放回潜变量模型与生成模型的语境里。

!!! tip "前置与后续"
    前置：随机变量、期望与条件分布。最大似然、指数族与偏差—方差分解见[概率分布与推断](bishop-probabilistic.md)；迭代与步长的语言见[梯度下降法](../../math/opt/gradient-descent.md)。后续：把隐变量换成连续变量、把下界换成变分目标，见[生成模型](bishop-generative.md)；本区其余主题见[机器学习与深度学习](index.md)。

## 1. 参数化密度估计

参数化方法的假设是：真实密度属于一个已知的族 $p(\boldsymbol{x}\mid\boldsymbol{\theta})$，只是参数未知。估计密度于是退化成估计参数，最大似然给出最常用的答案——选让已观测样本出现概率最大的那个参数。它对数据的使用方式往往由一个低维统计量概括，这正是「参数化」省下样本的地方。

设 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_N$ 独立同分布、密度属于族 $\{p(\boldsymbol{x}\mid\boldsymbol{\theta}):\boldsymbol{\theta}\in\Theta\}$，则**对数似然**为 $\ell(\boldsymbol{\theta})=\sum_{n}\ln p(\boldsymbol{x}_n\mid\boldsymbol{\theta})$，**最大似然估计**为 $\hat{\boldsymbol{\theta}}=\arg\max_{\boldsymbol{\theta}\in\Theta}\ell(\boldsymbol{\theta})$。若族还能写成

$$p(\boldsymbol{x}\mid\boldsymbol{\theta})=h(\boldsymbol{x})\,g(\boldsymbol{\theta})\exp\!\big(\boldsymbol{\theta}^{\top}\boldsymbol{u}(\boldsymbol{x})\big),$$

称其为**指数族**（exponential family），$\boldsymbol{u}(\boldsymbol{x})$ 为**充分统计量**（sufficient statistic）。

!!! abstract "定理 1.1（指数族的极大似然是矩匹配）"
    在上述指数族下，$\hat{\boldsymbol{\theta}}$ 满足

    $$\mathbb{E}_{\hat{\boldsymbol{\theta}}}\big[\boldsymbol{u}(\boldsymbol{x})\big]=\frac{1}{N}\sum_{n=1}^{N}\boldsymbol{u}(\boldsymbol{x}_n),$$

    即最大似然把模型的期望统计量对齐到样本统计量；解只通过右端的样本和依赖数据。

??? note "证明"
    **要证**：$\hat{\boldsymbol{\theta}}$ 满足 $\mathbb{E}_{\hat{\boldsymbol{\theta}}}[\boldsymbol{u}]=\frac{1}{N}\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$。

    **已知**：归一化恒等式 $g(\boldsymbol{\theta})\int h(\boldsymbol{x})\,e^{\boldsymbol{\theta}^{\top}\boldsymbol{u}(\boldsymbol{x})}\,\mathrm{d}\boldsymbol{x}=1$ 对一切 $\boldsymbol{\theta}$ 成立；$\ell(\boldsymbol{\theta})=\sum_n\ln h(\boldsymbol{x}_n)+N\ln g(\boldsymbol{\theta})+\boldsymbol{\theta}^{\top}\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$。

    **第一步（对归一化恒等式求梯度）**：两边对 $\boldsymbol{\theta}$ 求梯度，得

    $$\nabla g(\boldsymbol{\theta})\int h\,e^{\boldsymbol{\theta}^{\top}\boldsymbol{u}}\,\mathrm{d}\boldsymbol{x}+g(\boldsymbol{\theta})\int h\,e^{\boldsymbol{\theta}^{\top}\boldsymbol{u}}\,\boldsymbol{u}(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}=\boldsymbol{0},$$

    除以 $g(\boldsymbol{\theta})$ 并用归一化条件，第二项就是 $\mathbb{E}_{\boldsymbol{\theta}}[\boldsymbol{u}]$，故 $\nabla\ln g(\boldsymbol{\theta})=-\mathbb{E}_{\boldsymbol{\theta}}[\boldsymbol{u}]$。

    **第二步（令对数似然的梯度为零）**：$\nabla\ell=N\nabla\ln g(\boldsymbol{\theta})+\sum_n\boldsymbol{u}(\boldsymbol{x}_n)=\boldsymbol{0}$，代入第一步的恒等式得 $N\,\mathbb{E}_{\boldsymbol{\theta}}[\boldsymbol{u}]=\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$。

    **结论**：两边除以 $N$ 即为所求；Bernoulli 的 $\boldsymbol{u}(x)=x$ 给出样本均值，高斯的给出样本均值与样本协方差。$\square$

指数族因此把「估计」变成「对齐矩」，也解释了充分统计量为何能压缩数据：整个样本只通过 $\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$ 进入似然。代价是族的假设本身——若真实密度不在族内，最大似然收敛到的是族内与真实分布 KL 距离最小的分布，而不是真实密度。估计误差随 $N$ 增大按 $N^{-1/2}$ 缩小，这个速度是下面两种非参数方法的参照。

## 2. 非参数方法：直方图与核密度估计

直方图是最古老的密度估计：把轴切成等宽的箱，用箱内频率除以箱宽当密度。它只依赖一个光滑参数，即箱宽；箱太宽会把结构抹平，太窄则每箱只剩几个点。核密度估计把同样的权衡做得更平滑：每个样本放一个小核，叠加成连续曲线，带宽扮演箱宽的角色。

!!! abstract "定义 2.1（直方图与核密度估计）"
    设箱宽为 $h$、箱 $B_j=[a+jh,a+(j+1)h)$ 内样本数为 $n_j$，**直方图密度估计**为

    $$\hat{p}(x)=\frac{n_j}{Nh},\qquad x\in B_j.$$

    设核 $K$ 满足 $K\ge0$、$\int K=1$、$\int uK(u)\,\mathrm{d}u=0$、$\mu_2(K)=\int u^2K(u)\,\mathrm{d}u<\infty$，记 $R(K)=\int K(u)^2\,\mathrm{d}u$。**核密度估计**（kernel density estimation）为

    $$\hat{p}(x)=\frac{1}{Nh}\sum_{n=1}^{N}K\!\left(\frac{x-x_n}{h}\right).$$

    高斯核取 $K(u)=\frac{1}{\sqrt{2\pi}}e^{-u^2/2}$，此时 $\mu_2(K)=1$、$R(K)=\frac{1}{2\sqrt{\pi}}$。

!!! abstract "定理 2.1（核密度估计的偏差、方差与最优带宽）"
    在定义 2.1 下，若 $p$ 在 $x$ 处二阶可微、$h\to0$ 且 $Nh\to\infty$，则

    $$\mathbb{E}[\hat{p}(x)]-p(x)=\frac{h^2}{2}\mu_2(K)\,p''(x)+o(h^2),\qquad \mathrm{Var}[\hat{p}(x)]=\frac{p(x)R(K)}{Nh}+o\!\left(\frac{1}{Nh}\right).$$

    故均方误差主项为 $\frac{h^4}{4}\mu_2^2(p'')^2+\frac{pR(K)}{Nh}$；积分后对 $h$ 最小化得

    $$h^{*}=\left(\frac{R(K)}{\mu_2(K)^2\,N\int(p'')^2}\right)^{1/5},\qquad \mathrm{AMISE}(h^*)\propto N^{-4/5}.$$

??? note "推导"
    **要证**：偏差为 $\frac{h^2}{2}\mu_2p''+o(h^2)$、方差为 $\frac{pR(K)}{Nh}+o(1/(Nh))$，最优带宽按 $N^{-1/5}$ 缩。

    **已知**：$\hat{p}(x)=\frac{1}{Nh}\sum_nK\!\big(\frac{x-x_n}{h}\big)$，各 $x_n$ 独立同分布；核满足 $\int K=1$、$\int uK=0$、$\mu_2(K)=\int u^2K$、$R(K)=\int K^2$；$p$ 二阶可微。

    **第一步（期望：换元后展开）**：令 $u=(x-z)/h$，

    $$\mathbb{E}[\hat{p}(x)]=\frac{1}{h}\int K\!\left(\frac{x-z}{h}\right)p(z)\,\mathrm{d}z=\int K(u)\,p(x-hu)\,\mathrm{d}u,$$

    代入 $p(x-hu)=p(x)-hu\,p'(x)+\frac{h^2u^2}{2}p''(x)+o(h^2)$，三项分别积出 $p(x)$、$0$、$\frac{h^2}{2}\mu_2p''(x)$。

    **第二步（方差）**：由独立性，$\mathrm{Var}[\hat{p}]=\frac{1}{Nh^2}\mathrm{Var}\big[K\big(\frac{x-x_1}{h}\big)\big]\le\frac{1}{Nh^2}\mathbb{E}[K^2]$，而

    $$\mathbb{E}[K^2]=\int K(u)^2p(x-hu)\,h\,\mathrm{d}u=h\,R(K)\,p(x)+o(h),$$

    故主项为 $\frac{p(x)R(K)}{Nh}$。

    **第三步（权衡）**：令 $\frac{\mathrm{d}}{\mathrm{d}h}\big[\frac{h^4}{4}\mu_2^2(p'')^2+\frac{pR}{Nh}\big]=0$，得 $\mu_2^2(p'')^2h^3=\frac{pR}{Nh^2}$，即 $h^5=\frac{pR}{\mu_2^2(p'')^2N}$；对 $x$ 积分时把 $p$ 并入 $\int(p'')^2$，代回可见误差按 $N^{-4/5}$ 下降。

    **结论**：偏差随 $h^2$ 增、方差随 $1/(Nh)$ 减，最优带宽是两者的折中。$\square$

实践中 $p''$ 未知，两条经验规则用高斯参考密度替代 $\int(p'')^2$：Silverman 规则 $h=0.9\min\big(\hat{\sigma},\mathrm{IQR}/1.34\big)N^{-1/5}$，Scott 规则 $h=1.06\hat{\sigma}N^{-1/5}$，其中 $1.06\approx(4/3)^{1/5}$。指数 $N^{-1/5}$ 很钝：样本增到 $100$ 倍，最优带宽也只降到约 $40\%$（见例 1）。直方图更慢：它把箱内密度近似为常数，即使 $N\to\infty$ 也留下约 $\frac{h^2}{12}\int(p')^2$ 的积分偏差，与 $\frac{1}{Nh}$ 的方差权衡给出 $h\propto N^{-1/3}$、误差 $N^{-2/3}$。核密度的连续性是它相对直方图的主要好处，代价是每个点都要扫过全部样本。

## 3. 混合模型与 EM

混合模型把密度写成若干简单分量的加权和，用来描述多峰或异质的数据。困难在对数似然里出现 $\ln\sum_k$：直接对参数求导得不到闭式解。把「样本来自哪个分量」当成未观测的隐变量，带缺失数据的最大似然就由一个交替算法解决。

!!! abstract "定义 3.1（高斯混合与责任度）"
    设隐变量 $\boldsymbol{z}$ 取 one-hot 值、$p(z_k=1)=\pi_k$、$\sum_k\pi_k=1$，且 $p(\boldsymbol{x}\mid z_k=1)=\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)$，则**高斯混合**为

    $$p(\boldsymbol{x}\mid\boldsymbol{\theta})=\sum_{k=1}^{K}\pi_k\,\mathcal{N}(\boldsymbol{x}\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k),\qquad \boldsymbol{\theta}=\{\pi_k,\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k\}_{k=1}^{K}.$$

    给定参数后，样本属于第 $k$ 个分量的**责任度**（responsibility）为 $\gamma_{nk}=p(z_{nk}=1\mid\boldsymbol{x}_n,\boldsymbol{\theta})$。

!!! abstract "定理 3.1（ELBO 与 EM 的单调性）"
    对任意分布 $q(\boldsymbol{Z})$ 与参数 $\boldsymbol{\theta}$，

    $$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=\mathcal{L}(q,\boldsymbol{\theta})+\mathrm{KL}\big(q(\boldsymbol{Z})\,\|\,p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})\big),$$

    其中 $\mathcal{L}(q,\boldsymbol{\theta})=\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\ln\frac{p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})}{q(\boldsymbol{Z})}$ 称为**证据下界**（ELBO）。取 $q=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})$ 时下界取等；以 E 步更新 $q$、M 步最大化 $\mathcal{L}$ 的迭代不会降低 $\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})$。

??? note "证明"
    **要证**：似然分解为下界与 KL 之和，且 E 步使下界变紧、M 步不降下界，故一轮迭代后似然不减。

    **已知**：$\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})=1$；Jensen 不等式 $\ln\mathbb{E}[Y]\ge\mathbb{E}[\ln Y]$；KL 非负。

    **第一步（写成期望并用 Jensen）**：对 $q>0$，

    $$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})=\ln\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\frac{p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})}{q(\boldsymbol{Z})}\ge\sum_{\boldsymbol{Z}}q(\boldsymbol{Z})\ln\frac{p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})}{q(\boldsymbol{Z})}=\mathcal{L}(q,\boldsymbol{\theta}),$$

    等号当且仅当被取对数的比值关于 $\boldsymbol{Z}$ 为常数，即 $q(\boldsymbol{Z})\propto p(\boldsymbol{X},\boldsymbol{Z}\mid\boldsymbol{\theta})$。

    **第二步（把差距写成 KL）**：$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta})-\mathcal{L}(q,\boldsymbol{\theta})=\mathrm{KL}\big(q\,\|\,p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})\big)\ge0$，故 $q$ 取后验时等号成立。

    **第三步（交替上升）**：E 步取 $q^{\mathrm{new}}=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta}^{\mathrm{old}})$，使 $\mathcal{L}(q^{\mathrm{new}},\boldsymbol{\theta}^{\mathrm{old}})=\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}})$；M 步取 $\boldsymbol{\theta}^{\mathrm{new}}=\arg\max_{\boldsymbol{\theta}}\mathcal{L}(q^{\mathrm{new}},\boldsymbol{\theta})$，故 $\mathcal{L}(q^{\mathrm{new}},\boldsymbol{\theta}^{\mathrm{new}})\ge\mathcal{L}(q^{\mathrm{new}},\boldsymbol{\theta}^{\mathrm{old}})$；再由第二步，$\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{new}})\ge\mathcal{L}(q^{\mathrm{new}},\boldsymbol{\theta}^{\mathrm{new}})$。

    **结论**：串起三式得 $\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{new}})\ge\ln p(\boldsymbol{X}\mid\boldsymbol{\theta}^{\mathrm{old}})$，EM 是在下界上的坐标上升。$\square$

!!! abstract "定理 3.2（高斯混合的 E 步与 M 步）"
    在定义 3.1 下，记 $N_k=\sum_{n}\gamma_{nk}$，则 E 步为

    $$\gamma_{nk}=\frac{\pi_k\,\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)}{\sum_{j=1}^{K}\pi_j\,\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_j,\boldsymbol{\Sigma}_j)},$$

    M 步为

    $$\boldsymbol{\mu}_k=\frac{1}{N_k}\sum_{n}\gamma_{nk}\boldsymbol{x}_n,\qquad \boldsymbol{\Sigma}_k=\frac{1}{N_k}\sum_{n}\gamma_{nk}(\boldsymbol{x}_n-\boldsymbol{\mu}_k)(\boldsymbol{x}_n-\boldsymbol{\mu}_k)^{\top},\qquad \pi_k=\frac{N_k}{N}.$$

??? note "推导"
    **要证**：最大化 $\mathcal{L}$ 给出上述三组更新式。

    **已知**：$\mathcal{L}=\sum_n\sum_k\gamma_{nk}\{\ln\pi_k+\ln\mathcal{N}(\boldsymbol{x}_n\mid\boldsymbol{\mu}_k,\boldsymbol{\Sigma}_k)\}+H(\boldsymbol{\gamma})$，其中 $H$ 与 $\boldsymbol{\theta}$ 无关；高斯对数密度为 $-\frac12(\boldsymbol{x}-\boldsymbol{\mu})^{\top}\boldsymbol{\Sigma}^{-1}(\boldsymbol{x}-\boldsymbol{\mu})-\frac12\ln|\boldsymbol{\Sigma}|+\text{const}$；约束 $\sum_k\pi_k=1$。

    **第一步（E 步）**：固定 $\boldsymbol{\theta}$ 时 $\mathcal{L}$ 关于 $q$ 的最大值在 $q=p(\boldsymbol{Z}\mid\boldsymbol{X},\boldsymbol{\theta})$ 处，逐样本用贝叶斯公式即得 $\gamma_{nk}$ 的表达式；它只用到旧的 $\boldsymbol{\theta}$。

    **第二步（对 $\boldsymbol{\mu}_k$ 求导）**：$\frac{\partial\mathcal{L}}{\partial\boldsymbol{\mu}_k}=\sum_n\gamma_{nk}\boldsymbol{\Sigma}_k^{-1}(\boldsymbol{x}_n-\boldsymbol{\mu}_k)=\boldsymbol{0}$，因 $\boldsymbol{\Sigma}_k^{-1}$ 可逆，得 $\boldsymbol{\mu}_k=\frac{1}{N_k}\sum_n\gamma_{nk}\boldsymbol{x}_n$。

    **第三步（用拉格朗日乘子求 $\pi_k$）**：对 $\mathcal{L}+\lambda\big(\sum_k\pi_k-1\big)$ 求导得 $N_k/\pi_k+\lambda=0$，即 $\pi_k=N_k/(-\lambda)$；对 $k$ 求和并用约束得 $-\lambda=N$，故 $\pi_k=N_k/N$。协方差同理：对 $\boldsymbol{\Sigma}_k^{-1}$ 求导并整理即得加权协方差式。

    **结论**：E 步逐样本算责任度，M 步做加权平均，两步都是闭式。$\square$

单调性只保证似然不降，不保证到全局最大：似然曲面有多个局部极大值与鞍点，分量标号置换又给出 $K!$ 个等价的解，两个分量重合时参数不可辨识。更麻烦的是退化：若某分量只抓住一个样本并把 $\boldsymbol{\Sigma}_k\to0$，似然发散到无穷，最大似然解根本不存在——这是过拟合在密度估计里的原型。实践中用 k-means 初始化均值、多组随机重启，并对协方差加小量正则，都是为了避开这些点。

## 4. 模型选择与维度灾难

选 $h$、选 $K$、选哪个参数族，都是模型选择。标准不能是训练集似然：越灵活的模型训练似然越高，直到像上一段那样发散。需要的量是「在新数据上的期望对数似然」，交叉验证直接估计它，信息准则则用参数个数加惩罚。

!!! abstract "定理 4.1（BIC 的 Laplace 近似）"
    设模型 $M$ 的参数维数为 $p$，$\hat{\boldsymbol{\theta}}$ 为 $p(\boldsymbol{X}\mid\boldsymbol{\theta})p(\boldsymbol{\theta})$ 的极大点，$\boldsymbol{H}=-\nabla^2\ln\big[p(\boldsymbol{X}\mid\boldsymbol{\theta})p(\boldsymbol{\theta})\big]\big|_{\hat{\boldsymbol{\theta}}}$，则

    $$\ln p(\boldsymbol{X}\mid M)\approx\ln p(\boldsymbol{X}\mid\hat{\boldsymbol{\theta}})+\ln p(\hat{\boldsymbol{\theta}})+\frac{p}{2}\ln(2\pi)-\frac{1}{2}\ln|\boldsymbol{H}|.$$

    若 $\boldsymbol{H}$ 是 $N$ 个样本的曲率之和、$\frac{1}{2}\ln|\boldsymbol{H}|=\frac{p}{2}\ln N+O(1)$，丢掉 $O(1)$ 项即得

    $$\mathrm{BIC}=-2\ln p(\boldsymbol{X}\mid\hat{\boldsymbol{\theta}})+p\ln N,\qquad \mathrm{AIC}=-2\ln p(\boldsymbol{X}\mid\hat{\boldsymbol{\theta}})+2p,$$

    两模型比较时 BIC 小者证据大；AIC 估计的是预测风险，惩罚不随 $N$ 增长。

??? note "推导"
    **要证**：$\int p(\boldsymbol{X}\mid\boldsymbol{\theta})p(\boldsymbol{\theta})\,\mathrm{d}\boldsymbol{\theta}\approx p(\boldsymbol{X}\mid\hat{\boldsymbol{\theta}})p(\hat{\boldsymbol{\theta}})(2\pi)^{p/2}|\boldsymbol{H}|^{-1/2}$，并由此得到 BIC。

    **已知**：$f(\boldsymbol{\theta})=\ln\big[p(\boldsymbol{X}\mid\boldsymbol{\theta})p(\boldsymbol{\theta})\big]$ 在 $\hat{\boldsymbol{\theta}}$ 处取极大，$\nabla f(\hat{\boldsymbol{\theta}})=\boldsymbol{0}$，$\boldsymbol{H}=-\nabla^2f(\hat{\boldsymbol{\theta}})$ 正定；高斯积分 $\int e^{-\frac12\boldsymbol{u}^{\top}\boldsymbol{H}\boldsymbol{u}}\,\mathrm{d}\boldsymbol{u}=(2\pi)^{p/2}|\boldsymbol{H}|^{-1/2}$。

    **第一步（众数处展开）**：$f(\boldsymbol{\theta})=f(\hat{\boldsymbol{\theta}})-\frac12(\boldsymbol{\theta}-\hat{\boldsymbol{\theta}})^{\top}\boldsymbol{H}(\boldsymbol{\theta}-\hat{\boldsymbol{\theta}})+O(\|\boldsymbol{\theta}-\hat{\boldsymbol{\theta}}\|^3)$，一次项因梯度为零而消失。

    **第二步（高斯积分）**：把展开代回，

    $$\int e^{f(\boldsymbol{\theta})}\,\mathrm{d}\boldsymbol{\theta}\approx e^{f(\hat{\boldsymbol{\theta}})}\int e^{-\frac12\boldsymbol{u}^{\top}\boldsymbol{H}\boldsymbol{u}}\,\mathrm{d}\boldsymbol{u}=e^{f(\hat{\boldsymbol{\theta}})}\,(2\pi)^{p/2}|\boldsymbol{H}|^{-1/2}.$$

    **第三步（取对数并粗化）**：两边取对数即第一式。$\boldsymbol{H}$ 是 $N$ 个样本对数似然曲率之和，$\frac12\ln|\boldsymbol{H}|=\frac{p}{2}\ln N+O(1)$，把 $O(1)$ 的先验与常数项并入，得 $\ln p(\boldsymbol{X}\mid M)\approx\ln p(\boldsymbol{X}\mid\hat{\boldsymbol{\theta}})-\frac{p}{2}\ln N$，乘 $-2$ 即 BIC。

    **结论**：BIC 是对边际似然的一阶近似，$\ln N$ 的惩罚比 AIC 的 $2$ 重，因此更倾向简单模型。$\square$

交叉验证是另一个入口：把数据分成 $F$ 折，轮流留出一折，用其余数据拟合后算留出折的对数似然并平均；它对 $h$ 与 $K$ 都适用，代价是要重训 $F$ 次。可辨识性限制也要记住：混合似然对分量标号置换不变，比较不同 $K$ 前要固定标号约定；$K$ 过大时某个分量会退化成单点尖峰，$p\ln N$ 的惩罚往往来不及救，协方差下限是更直接的补丁。

维度灾难在这一节收尾：直方图的格数随维数指数增长，$D$ 维每轴 $M$ 个箱要 $M^D$ 个格子，样本数不变时每格只剩 $N/M^D$ 个点。核密度估计也躲不掉：把定理 2.1 的三步搬到 $D$ 维，方差变成 $O\big(1/(Nh^D)\big)$ 而偏差仍是 $O(h^2)$，故 $h^*\propto N^{-1/(4+D)}$、误差按 $N^{-4/(4+D)}$ 下降；$D=10$ 时指数只有 $2/7$，要看到收敛需要极多样本，这正是高维下改用混合、流形或神经网络等低维结构的原因。

## 5. 与潜变量模型的联系

混合模型是最简单的潜变量模型：隐变量离散、解码器是高斯，EM 就是它的最大似然算法。把隐变量换成连续变量、把解码器换成神经网络、把 $q$ 从后验放宽到可学习的近似族，同一套「下界 + 交替优化」就变成变分自编码器的训练目标。方差趋于零时，责任度退化成硬分配，EM 也就退化成 k-means。

!!! abstract "定理 5.1（k-means 是等方差混合的极限）"
    设 $\boldsymbol{\Sigma}_k=\sigma^2\boldsymbol{I}$、$\pi_k=\frac{1}{K}$。当 $\sigma^2\to0$ 时

    $$\gamma_{nk}\longrightarrow\mathbf{1}\Big\{k=\arg\min_{j}\|\boldsymbol{x}_n-\boldsymbol{\mu}_j\|^2\Big\},$$

    且目标 $\mathcal{L}$ 乘以 $2\sigma^2$ 后收敛到 $-\sum_n\min_k\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2$ 加常数，故与 k-means 的簇内平方和同解。

??? note "证明"
    **要证**：责任度的极限是硬分配，目标函数的极限是 k-means 目标。

    **已知**：等方差等权重时 $\gamma_{nk}\propto\exp\big(-\|{\boldsymbol{x}}_n-\boldsymbol{\mu}_k\|^2/(2\sigma^2)\big)$；完整数据对数似然为 $-\frac{1}{2\sigma^2}\sum_n\|\boldsymbol{x}_n-\boldsymbol{\mu}_{z_n}\|^2-\frac{N}{2}\ln(2\pi\sigma^2)+\sum_n\ln\pi_{z_n}$。

    **第一步（责任度的极限）**：对 $j\ne k$，

    $$\frac{\gamma_{nk}}{\gamma_{nj}}=\exp\!\left(-\frac{\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2-\|\boldsymbol{x}_n-\boldsymbol{\mu}_j\|^2}{2\sigma^2}\right).$$

    若 $k$ 是最近中心，指数中的差 $\le0$，比值 $\to+\infty$，故 $\gamma_{nk}\to1$、其余 $\to0$。

    **第二步（M 步的极限）**：硬分配下 $\gamma_{nk}\in\{0,1\}$，$N_k$ 是分给 $k$ 的样本数，$\boldsymbol{\mu}_k=\frac{1}{N_k}\sum_n\gamma_{nk}\boldsymbol{x}_n$ 就是簇均值；$\pi_k=\frac{1}{K}$ 时 $\sum_n\ln\pi_{z_n}=-N\ln K$ 是常数。

    **第三步（目标对齐）**：$\sum_k\gamma_{nk}\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2\to\min_k\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2$，故 $2\sigma^2\mathcal{L}\to-\sum_n\min_k\|\boldsymbol{x}_n-\boldsymbol{\mu}_k\|^2$ 加常数，最大化 $\mathcal{L}$ 等价于最小化簇内平方和。

    **结论**：k-means 是混合模型在方差趋零时的硬 EM 极限，两者共享「分配—更新中心」的交替结构。$\square$

这条极限说明两类方法的取舍：硬分配快，但把每个点的归属不确定性抹掉；软责任度慢，却给出归属概率，也自然接上连续隐变量。把 $q$ 限制在后验、但允许它是任意可学的分布，就是变分推断；把 $\mathcal{L}$ 中的期望用网络参数化的 $q_{\phi}$ 与解码器 $p_{\theta}(\boldsymbol{x}\mid\boldsymbol{z})$ 来算，就是变分自编码器；扩散模型仍是在不同噪声层次上对 $\ln p(\boldsymbol{x})$ 写下界。合起来看这一页：密度估计给出目标，潜变量给出分解，EM 或变分给出算法。

## 例题

!!! example "例 1（用 Silverman 规则选带宽）"
    某组样本 $N=100$，样本标准差 $\hat{\sigma}=1.2$，四分位距 $\mathrm{IQR}=1.6$。按 Silverman 规则求带宽 $h$；若样本增到 $N=10^4$，$h$ 变为多少？

??? note "解答"
    Silverman 规则为 $h=0.9\min\big(\hat{\sigma},\mathrm{IQR}/1.34\big)N^{-1/5}$。$\mathrm{IQR}/1.34=1.6/1.34\approx1.194<1.2$，故取 $1.194$；又 $100^{1/5}=10^{0.4}\approx2.512$，得 $h\approx0.9\times1.194/2.512\approx0.428$。

    $N=10^4$ 时 $N^{1/5}=10^{0.8}\approx6.310$，$h\approx0.9\times1.194/6.310\approx0.170$。样本量增 $100$ 倍，带宽只缩到 $10^{-2/5}\approx0.398$ 倍，这就是 $N^{-1/5}$ 的钝性：提高分辨率要付出极多的样本。$\square$

!!! example "例 2（一次 EM 迭代）"
    一维两分量混合，初始均值 $\mu_1^{(0)}=0$、$\mu_2^{(0)}=4$，$\sigma^2=1$、$\pi_1=\pi_2=\frac12$，数据为 $x_1=0.5$、$x_2=1.5$。做一次 E 步与 M 步。

??? note "解答"
    等方差等权重时 $\gamma_{n1}/\gamma_{n2}=\exp\big(((x_n-\mu_2)^2-(x_n-\mu_1)^2)/(2\sigma^2)\big)$，故

    $$\gamma_{n1}=\frac{1}{1+\exp\Big(-\frac{(x_n-\mu_2)^2-(x_n-\mu_1)^2}{2\sigma^2}\Big)}.$$

    $x_1=0.5$：指数 $(3.5^2-0.5^2)/2=6$，$\gamma_{11}=1/(1+e^{-6})\approx0.9975$；$x_2=1.5$：指数 $(2.5^2-1.5^2)/2=2$，$\gamma_{21}=1/(1+e^{-2})\approx0.8808$。

    于是 $N_1=1.8783$、$N_2=0.1217$，代入 M 步得 $\mu_1\approx(0.4988+1.3212)/1.8783\approx0.9689$、$\mu_2\approx(0.0013+0.1788)/0.1217\approx1.480$、$\pi_1=N_1/2\approx0.939$。

    两个均值都被拽进 $[0.5,1.5]$：初始在 $4$ 的分量只占约 $6\%$ 的责任度，却仍被拉回 $1.48$。更新完全由责任度加权，远端中心会被「拖进来」，这也是局部极值与退化的来源。$\square$

!!! example "例 3（BIC 与 AIC 结论相反）"
    $N=100$ 个一维样本，单分量高斯的对数似然为 $-180$，两分量为 $-176$。分别用 AIC 与 BIC 选模型。

??? note "解答"
    单分量 $p=2$（$\mu,\sigma^2$）；两分量 $p=2K+(K-1)=5$（每分量的 $\mu,\sigma^2$ 加 $K-1$ 个自由权重）。

    AIC：$-2(-180)+2\times2=364$ 与 $-2(-176)+2\times5=362$，选两分量。

    BIC：$\ln100\approx4.605$，故 $-2(-180)+2\times4.605\approx369.21$ 与 $-2(-176)+5\times4.605\approx375.03$，选单分量。

    同一组数字，AIC 认为多出的三个参数换 $4$ 个单位似然提升是划算的，BIC 认为抵不过 $\ln N$ 的惩罚。差别来自目标不同：AIC 估预测风险，BIC 估模型证据。$\square$

## 习题

1. 设直方图箱宽为 $h$，$p$ 在箱内一阶可微。证明积分平方误差约为 $\frac{h^2}{12}\int(p')^2+\frac{1}{Nh}$，并求最优箱宽的量级。
2. 设 $K=2$、$\pi_1=\pi_2=\frac12$、$\boldsymbol{\Sigma}_1=\boldsymbol{\Sigma}_2=\sigma^2\boldsymbol{I}$，记 $\Delta_n=\big(\|\boldsymbol{x}_n-\boldsymbol{\mu}_2\|^2-\|\boldsymbol{x}_n-\boldsymbol{\mu}_1\|^2\big)/(2\sigma^2)$。证明 $\gamma_{n1}=1/(1+e^{-\Delta_n})$，求出 $\gamma_{n1}=\frac12$ 的点集，并说明它为何让 EM 对初始值敏感。
3. 证明混合模型的似然对分量标号置换不变；并说明「两个分量初始参数完全相同」为何会让 EM 停在原地。

??? note "习题答案"
    **1.** 箱上 $\hat{p}$ 为常数 $n_j/(Nh)$，故 $\mathbb{E}[\hat{p}]=p_j/h$、$\mathrm{Var}[\hat{p}]=p_j(1-p_j)/(Nh^2)$。箱内 $p$ 与箱均值之差的平方平均约为 $\frac{h^2}{12}(p')^2$，乘以箱长求和得积分偏差 $\frac{h^2}{12}\int(p')^2$；方差关于 $x$ 积分得 $1/(Nh)$。故 $\mathrm{ISE}\approx\frac{h^2}{12}\int(p')^2+\frac{1}{Nh}$，对 $h$ 求导得 $h^3=6/\big(N\int(p')^2\big)$，即 $h^*\propto N^{-1/3}$、$\mathrm{ISE}\propto N^{-2/3}$。

    **2.** $\gamma_{n1}/\gamma_{n2}=\exp\big((\|\boldsymbol{x}_n-\boldsymbol{\mu}_2\|^2-\|\boldsymbol{x}_n-\boldsymbol{\mu}_1\|^2)/(2\sigma^2)\big)$，写成 $1/(1+e^{-\Delta_n})$ 即所证式。$\gamma_{n1}=\frac12$ 当且仅当 $\|\boldsymbol{x}-\boldsymbol{\mu}_1\|^2=\|\boldsymbol{x}-\boldsymbol{\mu}_2\|^2$，即垂直平分面 $2\boldsymbol{x}^{\top}(\boldsymbol{\mu}_2-\boldsymbol{\mu}_1)=\|\boldsymbol{\mu}_2\|^2-\|\boldsymbol{\mu}_1\|^2$。初始中心决定这条分界面，故不同初值给出不同的分块与不同的收敛点。

    **3.** 似然是 $\sum_k$ 的对称函数，对分量重标号只是重排求和顺序，故不变；于是每个解都有 $K!$ 个拷贝，$K$ 相同时的比较也必须先固定标号约定（如按 $\pi_k$ 排序）。若两分量初始参数相同，它们对每个样本的责任度相等、M 步更新也相等，于是永远保持相同——这是 $\mathcal{L}$ 的驻点而非极大点，把二者稍许分开即可使下界上升。

## 相关页面

- [概率分布与推断](bishop-probabilistic.md)：指数族、最大似然与偏差—方差分解，本页参数化与非参数部分的语言来源。
- [生成模型](bishop-generative.md)：ELBO、变分推断与扩散模型，把本页的离散隐变量换成连续隐变量。
- [梯度下降法](../../math/opt/gradient-descent.md)：EM 的两步都可看成对下界的优化，那里给出步长与收敛的一般语言。
- [机器学习与深度学习](index.md)：本区页面的总览与三种视角。
