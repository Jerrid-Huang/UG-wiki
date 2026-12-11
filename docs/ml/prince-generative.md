# 生成模型与扩散（Prince）

无标签的数据只告诉我们「长什么样」，生成模型要在此基础上回答两件事：怎样造出新的样本，以及一个新样本有多可能。教材用四章给出四种答法：GAN 只造样本、归一化流两者都答但要求每层可逆、变分自编码器用下界逼近似然、扩散模型把编码器固定成加噪过程而只学去噪。本页按「分类与评价 → GAN → 流 → VAE → 扩散」的顺序把这四条路的技术核心写成可验算的命题。

!!! tip "前置与后续"
    前置：概率（条件概率、高斯分布、KL 散度）、微积分（换元与雅可比行列式）、矩阵（行列式与正定性）；监督学习的似然语言见[神经网络基础与训练](prince-neural.md)。后续：训练用的迭代算法见[梯度下降法](../opt/gradient-descent.md)与[随机优化算法](../opt/sgd.md)；概率工具的完整展开见[概率基础](../math/probability/basics.md)。

## 1. 无监督学习与生成模型的分类

无监督学习只用 $\{\boldsymbol{x}_i\}_{i=1}^{I}$、不用标签，但目标五花八门：生成、去噪、插值、压缩、聚类、异常检测。四章讨论的四种模型都属于生成一侧，共同的技术手段是引入一个低维、未观测的**潜变量**（latent variable）$\boldsymbol{z}$，先把 $\boldsymbol{z}$ 映到 $\boldsymbol{x}$，再反过来用 $\boldsymbol{x}$ 约束 $\boldsymbol{z}$。

!!! abstract "定义 1.1（潜变量、生成模型与概率生成模型）"
    设训练集 $\{\boldsymbol{x}_i\}$ 无标签。能产生新样本的模型称**生成模型**（generative model）：
    
    $$\boldsymbol{x}=g[\boldsymbol{z},\boldsymbol{\theta}],\qquad\boldsymbol{z}\sim\Pr(\boldsymbol{z}),$$
    
    即先从先验 $\Pr(\boldsymbol{z})$ 采样再映射到数据空间。若模型还能为每个数据点指定概率 $\Pr(\boldsymbol{x}\mid\boldsymbol{\phi})$，则称**概率生成模型**（probabilistic generative model），训练目标取负对数似然
    
    $$L[\boldsymbol{\phi}]=-\sum_{i=1}^{I}\log\Pr(\boldsymbol{x}_i\mid\boldsymbol{\phi}).$$
    
    反方向的模型把 $\boldsymbol{x}$ 映到 $\boldsymbol{z}$（例如 k-means 把数据映到簇编号），属于聚类或判别一侧，不在本页范围。

四类模型在同一张表上各有短板：GAN 没有似然，无法判断新样本属于同一分布的概率；流要求每层可逆且雅可比行列式可算；VAE 与扩散只能算似然的下界；扩散的编码器预先给定，全部参数都在解码器里。教材列出的六条标准——采样高效、采样质量、覆盖、潜空间良态、潜空间解耦、似然可算——没有一种模型全部满足。

评价分三条路。**测试似然**是概率模型的自然标准，但只有流能精确算。**Inception 分数**（IS）要求每张生成图的类别分布尖锐、全体生成图的平均类别分布平坦，取二者的平均 KL 距离的指数，即 $\mathrm{IS}=\exp\big[\frac{1}{I}\sum_i D_{\mathrm{KL}}\big[\Pr(y\mid x_i^*)\big\|\Pr(y)\big]\big]$；它对多样性不敏感，只生成每类一张图也能得高分。**Fréchet Inception 距离**（FID）把真实与生成样本在 inception 深层特征上的分布各近似为高斯，再算两个高斯之间的 Fréchet 距离，因此照顾了类内多样性，但只反映该网络保留的信息。**流形精确率与召回率**把「生成的样本落在数据流形内的比例」（精确率）与「真实样本落在模型流形内的比例」（召回率）分开统计，从而把「像」与「全」两件事解耦。

## 2. 生成对抗网络

GAN 的判据极其直接：如果第二个网络分不清样本来自训练集还是生成器，那生成器就成功了。训练因此在两个角色之间来回：判别器学区分，生成器学骗过判别器。

!!! abstract "定义 2.1（GAN 的极小极大目标）"
    设生成器 $g[\boldsymbol{z},\boldsymbol{\theta}]$（$\boldsymbol{z}$ 取自标准正态）、判别器为 $f[\boldsymbol{x},\boldsymbol{\phi}]$，并把 $\mathrm{sig}[f]$ 解释为「输入是真实样本」的概率。取真实样本标签为 $1$、生成样本标签为 $0$，两批样本数相同，则两个损失为
    
    $$L[\boldsymbol{\phi}]=\sum_{j}-\log\big(1-\mathrm{sig}[f[g[\boldsymbol{z}_j,\boldsymbol{\theta}],\boldsymbol{\phi}]]\big)-\sum_{i}\log\big(\mathrm{sig}[f[\boldsymbol{x}_i,\boldsymbol{\phi}]]\big),$$
    
    $$L[\boldsymbol{\theta}]=\sum_{j}\log\big(1-\mathrm{sig}[f[g[\boldsymbol{z}_j,\boldsymbol{\theta}],\boldsymbol{\phi}]]\big).$$
    
    训练交替最小化 $L[\boldsymbol{\phi}]$ 与最小化 $L[\boldsymbol{\theta}]$（等价于最大化生成样本被判为真的对数似然）。理想终点是 Nash 均衡：生成分布与真实分布重合，判别器只能返回 $1/2$。

把损失推到分布层面，GAN 的目标就露出真面目：它度量的是两个分布之间的 Jensen–Shannon 散度。

!!! abstract "定理 2.1（最优判别器下 GAN 损失是 JS 散度）"
    设真实密度为 $p$、生成密度为 $p_*$，两批样本数相同，判别器取最优解 $\lambda(\boldsymbol{x})=p(\boldsymbol{x})/(p(\boldsymbol{x})+p_*(\boldsymbol{x}))$（即 sigmoid 输出为判别器给出的「真实概率」）。则判别器损失
    
    $$L[\boldsymbol{\phi}]=-\int p_*(\boldsymbol{x})\log\big(1-\lambda(\boldsymbol{x})\big)d\boldsymbol{x}-\int p(\boldsymbol{x})\log\lambda(\boldsymbol{x})d\boldsymbol{x}$$
    
    满足 $L[\boldsymbol{\phi}]=\log4-2D_{\mathrm{JS}}[p_*\|p]$，其中
    
    $$D_{\mathrm{JS}}[p_*\|p]=\frac{1}{2}D_{\mathrm{KL}}\Big[p_*\Big\|\frac{p_*+p}{2}\Big]+\frac{1}{2}D_{\mathrm{KL}}\Big[p\Big\|\frac{p_*+p}{2}\Big].$$
    
    特别地 $p_*=p$ 时 $L[\boldsymbol{\phi}]=\log4$，判别器只能输出 $1/2$。

??? note "证明"
    **要证**：在最优先验判别器下判别器损失等于 $\log4-2D_{\mathrm{JS}}[p_*\|p]$，并在两个分布重合时取 $\log4$。
    
    **已知**：$p,p_*$ 是密度，故 $\int p=\int p_*=1$；$\log$ 的运算法则 $\log(a/b)=\log a-\log b$；KL 散度定义 $D_{\mathrm{KL}}[p\|q]=\int p\log(p/q)$；题设的最优判别器 $\lambda=p/(p+p_*)$。
    
    **第一步（代入最优判别器）**：由 $\lambda=p/(p+p_*)$ 得 $1-\lambda=p_*/(p+p_*)$，故
    
    $$L=-\int p_*\log\frac{p_*}{p_*+p}-\int p\log\frac{p}{p_*+p}.$$
    
    **第二步（凑成对半平均，拆出常数）**：记 $m=(p_*+p)/2$，则 $p_*/(p_*+p)=p_*/(2m)$、$p/(p_*+p)=p/(2m)$，每个对数的分母多一个 $2$，用 $\int p_*=\int p=1$ 把它提成常数 $\log2$：
    
    $$L=-\int p_*\log\frac{p_*}{m}-\int p\log\frac{p}{m}+\log2+\log2=\log4-\big(D_{\mathrm{KL}}[p_*\|m]+D_{\mathrm{KL}}[p\|m]\big).$$
    
    **第三步（识别 JS 散度）**：把定义代回，$D_{\mathrm{KL}}[p_*\|m]+D_{\mathrm{KL}}[p\|m]=2D_{\mathrm{JS}}[p_*\|p]$，故 $L=\log4-2D_{\mathrm{JS}}[p_*\|p]$。当 $p_*=p$ 时 $m=p_*=p$，两个 KL 都为零，$L=\log4$，判别器的 sigmoid 在最优处为 $1/2$。
    
    **结论**：GAN 的判别器损失是 $\log4$ 减去两倍 JS 散度，训练判别器等于在估计真实与生成分布的距离。但当两者的支撑集几乎不相交时，JS 散度反而饱和于 $\log2$，判别器可以完美分开两批样本，$L$ 趋于 $0$、生成器一侧的梯度随之消失——这正是模式崩溃与训练不稳的一个结构性原因。$\square$

## 3. 归一化流

流的想法是把一个简单的基分布「推」成复杂分布：$\boldsymbol{x}=f[\boldsymbol{z},\boldsymbol{\phi}]$ 可逆，于是既能采样（正向），又能算似然（反向）。密度靠变量替换公式换算——变化的量就是函数局部的伸缩率。

!!! abstract "定理 3.1（一维归一化流的密度）"
    设 $f[\cdot,\boldsymbol{\phi}]$ 严格单调、可微，$\boldsymbol{z}=f^{-1}[\boldsymbol{x},\boldsymbol{\phi}]$，基密度为 $\Pr(\boldsymbol{z})$。则模型密度为
    
    $$\Pr(\boldsymbol{x}\mid\boldsymbol{\phi})=\Big|\frac{\partial f[\boldsymbol{z},\boldsymbol{\phi}]}{\partial\boldsymbol{z}}\Big|^{-1}\Pr(\boldsymbol{z}).$$
    
    即函数把局部拉长（导数绝对值大于 $1$）时密度变小，压缩（小于 $1$）时密度变大，以保证总概率质量不变。

??? note "证明"
    **要证**：模型密度等于基密度除以导数绝对值。
    
    **已知**：$f$ 严格单调可微；记 $Z$ 的分布函数为 $F_Z$、$X=f(Z)$ 的分布函数为 $F_X(x)=\Pr(X\le x)$，且 $F_X'(x)=\Pr(x)$；链式法则。
    
    **第一步（用分布函数把两个变量对齐）**：记 $z=f^{-1}(x)$。若 $f$ 递增，事件 $\{X\le x\}$ 与 $\{Z\le z\}$ 相同，故 $F_X(x)=F_Z(z)$；若 $f$ 递减，两者互为补事件，故 $F_X(x)=1-F_Z(z)$。
    
    **第二步（两边对 $x$ 求导）**：由链式法则与 $F_Z'(z)=\Pr(z)$、$dz/dx=1/f'(z)$，递增时 $F_X'(x)=F_Z'(z)\cdot dz/dx$ 给出 $\Pr(x)=\Pr(z)/f'(z)$；递减时 $F_X'(x)=-F_Z'(z)\cdot dz/dx$，而 $dz/dx<0$，结果仍为正。
    
    **第三步（两种情形合写）**：递增时 $\Pr(x)=\Pr(z)/f'(z)$、递减时 $\Pr(x)=\Pr(z)/(-f'(z))$，合写为 $\Pr(x)=\Pr(z)/|f'(z)|$——这正是必须取绝对值的原因，否则递减段会得到负密度。
    
    **结论**：一维情形密度按导数绝对值缩放；$D$ 维把 $|f'(z)|$ 换成雅可比矩阵行列式的绝对值 $|\det(\partial f/\partial\boldsymbol{z})|$，因为行列式就是该点的体积伸缩比。$\square$

!!! abstract "定义 3.1（流的训练目标与可逆层的要求）"
    把 $K$ 个可逆层复合为 $f=f_K\circ\cdots\circ f_1$，由行列式的乘法性质，整个映射的绝对行列式等于各层绝对行列式之积。训练目标为
    
    $$\hat{\boldsymbol{\phi}}=\arg\min_{\boldsymbol{\phi}}\sum_{i=1}^{I}\Big[\log\Big|\det\frac{\partial f[\boldsymbol{z}_i,\boldsymbol{\phi}]}{\partial\boldsymbol{z}_i}\Big|-\log\Pr(\boldsymbol{z}_i)\Big],\qquad\boldsymbol{z}_i=f^{-1}[\boldsymbol{x}_i,\boldsymbol{\phi}].$$
    
    实用上每层要同时满足四条：整体足够表达、每层是双射、逆映射可高效计算、雅可比行列式可高效计算。耦合层与自回归层靠三角雅可比行列式满足后两条，多层堆叠则换来表达能力。

## 4. 变分自编码器

VAE 走的是潜变量模型这条路：把 $\Pr(\boldsymbol{x})$ 写成 $\int\Pr(\boldsymbol{x}\mid\boldsymbol{z})\Pr(\boldsymbol{z})d\boldsymbol{z}$，用网络给出 $\Pr(\boldsymbol{x}\mid\boldsymbol{z})$ 的均值。似然因此是无穷多个高斯之和，积分不可算——这就是需要下界的原因。

!!! abstract "定义 4.1（非线性潜变量模型）"
    取标准正态先验与球状高斯似然
    
    $$\Pr(\boldsymbol{z})=N[\boldsymbol{0},I],\qquad\Pr(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{\phi})=N\big[f[\boldsymbol{z},\boldsymbol{\phi}],\sigma^2I\big],$$
    
    则 $\Pr(\boldsymbol{x}\mid\boldsymbol{\phi})=\int\Pr(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{\phi})\Pr(\boldsymbol{z})d\boldsymbol{z}$。生成用祖先采样：先抽 $\boldsymbol{z}$ 再抽 $\boldsymbol{x}$。最大似然要算上式，而它既无闭式、也无法按点评估。

!!! abstract "定理 4.1（ELBO 是似然的紧下界）"
    对任意分布 $q(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\theta})$，记
    
    $$\mathrm{ELBO}[\boldsymbol{\theta},\boldsymbol{\phi}]=\int q(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\theta})\log\frac{\Pr(\boldsymbol{x},\boldsymbol{z}\mid\boldsymbol{\phi})}{q(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\theta})}d\boldsymbol{z},$$
    
    则 $\mathrm{ELBO}=\log\Pr(\boldsymbol{x}\mid\boldsymbol{\phi})-D_{\mathrm{KL}}\big[q\big\|\Pr(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\phi})\big]\le\log\Pr(\boldsymbol{x}\mid\boldsymbol{\phi})$，等号当且仅当 $q$ 等于后验。把联合分布按另一顺序分解，又得 $\mathrm{ELBO}=\mathbb{E}_q\big[\log\Pr(\boldsymbol{x}\mid\boldsymbol{z},\boldsymbol{\phi})\big]-D_{\mathrm{KL}}\big[q\big\|\Pr(\boldsymbol{z})\big]$。

??? note "证明"
    **要证**：ELBO 等于对数似然减去一个 KL 散度，故不超对数似然，且等号仅在 $q$ 取后验时成立；并给出「重构项减先验 KL」的等价形式。
    
    **已知**：条件概率法则 $\Pr(\boldsymbol{x},\boldsymbol{z})=\Pr(\boldsymbol{z}\mid\boldsymbol{x})\Pr(\boldsymbol{x})$；$\int q=1$；KL 散度非负且仅在两分布相同时为零。
    
    **第一步（把联合分布分解为后验乘证据）**：$\log\frac{\Pr(\boldsymbol{x},\boldsymbol{z})}{q}=\log\Pr(\boldsymbol{x})+\log\frac{\Pr(\boldsymbol{z}\mid\boldsymbol{x})}{q}$。
    
    **第二步（对 $q$ 积分）**：第一项与 $\boldsymbol{z}$ 无关，乘以 $\int q=1$ 后原样留下；第二项
    
    $$\int q\log\frac{\Pr(\boldsymbol{z}\mid\boldsymbol{x})}{q}d\boldsymbol{z}=-\int q\log\frac{q}{\Pr(\boldsymbol{z}\mid\boldsymbol{x})}d\boldsymbol{z}=-D_{\mathrm{KL}}\big[q\big\|\Pr(\boldsymbol{z}\mid\boldsymbol{x})\big].$$
    
    **第三步（用非负性得不等式）**：KL 散度非负，故 ELBO $=\log\Pr(\boldsymbol{x})-D_{\mathrm{KL}}\le\log\Pr(\boldsymbol{x})$；KL 为零当且仅当两个分布处处相等。再把 $\Pr(\boldsymbol{x},\boldsymbol{z})=\Pr(\boldsymbol{x}\mid\boldsymbol{z})\Pr(\boldsymbol{z})$ 代入 ELBO 的定义，同样的拆法给出重构项减先验 KL。
    
    **结论**：ELBO 是似然的下界，收紧它只能靠让 $q$ 逼近后验；VAE 的做法是用一个编码网络 $g[\boldsymbol{x},\boldsymbol{\theta}]$ 输出高斯参数，参数化 $q$，于是「变分」与「自编码」两个词同时落实。$\square$

采样步骤不可导，梯度传不过去。**重参数化技巧**把随机性挪到一条旁支上：先从 $N[\boldsymbol{0},I]$ 抽 $\boldsymbol{\epsilon}^*$，再算 $\boldsymbol{z}^*=\boldsymbol{\mu}+\boldsymbol{\Sigma}^{1/2}\boldsymbol{\epsilon}^*$，这样 $\boldsymbol{z}^*$ 对 $\boldsymbol{\mu}$、$\boldsymbol{\Sigma}$ 可导，反向传播照常进行。

## 5. 扩散模型

扩散模型把 VAE 的编码器固定下来：前向过程一点点加噪，直到数据变成标准正态；解码器则学着把每一步反过来。学到的只有去噪网络，编码器不需要训练，所以训练比 GAN 稳、样本质量比 VAE 高。

!!! abstract "定义 5.1（前向扩散过程）"
    给定数据 $\boldsymbol{x}$ 与噪声表 $\beta_t\in[0,1]$，前向过程为
    
    $$\boldsymbol{z}_1=\sqrt{1-\beta_1}\boldsymbol{x}+\sqrt{\beta_1}\boldsymbol{\epsilon}_1,\qquad\boldsymbol{z}_t=\sqrt{1-\beta_t}\boldsymbol{z}_{t-1}+\sqrt{\beta_t}\boldsymbol{\epsilon}_t,$$
    
    其中 $\boldsymbol{\epsilon}_t\sim N[\boldsymbol{0},I]$ 相互独立。等价地 $q(\boldsymbol{z}_1\mid\boldsymbol{x})=N[\sqrt{1-\beta_1}\boldsymbol{x},\beta_1I]$、$q(\boldsymbol{z}_t\mid\boldsymbol{z}_{t-1})=N[\sqrt{1-\beta_t}\boldsymbol{z}_{t-1},\beta_tI]$，故整条链是马尔可夫链，联合分布为 $q(\boldsymbol{z}_{1:T}\mid\boldsymbol{x})=q(\boldsymbol{z}_1\mid\boldsymbol{x})\prod_{t=2}^{T}q(\boldsymbol{z}_t\mid\boldsymbol{z}_{t-1})$。

!!! abstract "定理 5.1（扩散核的闭式）"
    记 $\alpha_t=\prod_{s=1}^{t}(1-\beta_s)$。则对一切 $t\ge1$ 有
    
    $$\boldsymbol{z}_t=\sqrt{\alpha_t}\boldsymbol{x}+\sqrt{1-\alpha_t}\boldsymbol{\epsilon},\qquad q(\boldsymbol{z}_t\mid\boldsymbol{x})=N\big[\sqrt{\alpha_t}\boldsymbol{x},(1-\alpha_t)I\big],$$
    
    其中 $\boldsymbol{\epsilon}\sim N[\boldsymbol{0},I]$。$T$ 足够大、使 $\alpha_T\to0$ 时，$q(\boldsymbol{z}_T\mid\boldsymbol{x})$ 趋于标准正态。

??? note "证明"
    **要证**：对一切 $t\ge1$，$\boldsymbol{z}_t$ 可写成「$\boldsymbol{x}$ 按 $\sqrt{\alpha_t}$ 收缩」加「独立标准高斯按 $\sqrt{1-\alpha_t}$ 放大」，因此条件分布是均值为 $\sqrt{\alpha_t}\boldsymbol{x}$、协方差为 $(1-\alpha_t)I$ 的高斯。
    
    **已知**：递推式；独立高斯之和仍是高斯，均值相加、方差相加；$\boldsymbol{\epsilon}\sim N[\boldsymbol{0},I]$ 时 $a\boldsymbol{\epsilon}+b\boldsymbol{\epsilon}'\sim N[\boldsymbol{0},(a^2+b^2)I]$。
    
    **第一步（两步验证系数）**：$\boldsymbol{z}_2=\sqrt{(1-\beta_2)(1-\beta_1)}\boldsymbol{x}+\sqrt{1-\beta_2}\sqrt{\beta_1}\boldsymbol{\epsilon}_1+\sqrt{\beta_2}\boldsymbol{\epsilon}_2$。后两项独立，方差和为 $(1-\beta_2)\beta_1+\beta_2=1-(1-\beta_1)(1-\beta_2)=1-\alpha_2$，均值仍为零。
    
    **第二步（归纳）**：设 $\boldsymbol{z}_{t-1}=\sqrt{\alpha_{t-1}}\boldsymbol{x}+\sqrt{1-\alpha_{t-1}}\boldsymbol{\epsilon}$，代入递推式，
    
    $$\boldsymbol{z}_t=\sqrt{(1-\beta_t)\alpha_{t-1}}\boldsymbol{x}+\sqrt{(1-\beta_t)(1-\alpha_{t-1})}\boldsymbol{\epsilon}+\sqrt{\beta_t}\boldsymbol{\epsilon}_t.$$
    
    两个噪声项独立，方差和为 $(1-\beta_t)(1-\alpha_{t-1})+\beta_t=1-\alpha_t$，而 $\sqrt{(1-\beta_t)\alpha_{t-1}}=\sqrt{\alpha_t}$，故形式成立。
    
    **结论**：$\boldsymbol{z}_t$ 的分布只依赖 $\boldsymbol{x}$ 与 $t$，与中间路径无关，因此可以在训练时一步跳到任意 $t$；当 $\alpha_T\to0$ 时均值趋于零、方差趋于 $1$，$q(\boldsymbol{z}_T\mid\boldsymbol{x})$ 与先验 $N[\boldsymbol{0},I]$ 重合。$\square$

!!! abstract "定义 5.2（反向过程与训练损失）"
    反向过程学一族高斯 $\Pr(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{\phi}_t)=N\big[f_t[\boldsymbol{z}_t,\boldsymbol{\phi}_t],\sigma_t^2I\big]$。由贝叶斯公式，给定 $\boldsymbol{x}$ 时的真实条件分布是高斯
    
    $$q(\boldsymbol{z}_{t-1}\mid\boldsymbol{z}_t,\boldsymbol{x})=N\Big[\frac{1-\alpha_{t-1}}{1-\alpha_t}\sqrt{1-\beta_t}\boldsymbol{z}_t+\frac{\sqrt{\alpha_{t-1}}\beta_t}{1-\alpha_t}\boldsymbol{x},\frac{\beta_t(1-\alpha_{t-1})}{1-\alpha_t}I\Big],$$
    
    故每步的训练目标是让 $f_t$ 去逼近上式的均值。把目标与网络都换成噪声后，平方误差化为对噪声的加权平方误差 $L=\sum_i\sum_t\frac{\beta_t^2}{2\sigma_t^2(1-\alpha_t)(1-\beta_t)}\big|\boldsymbol{\epsilon}-\boldsymbol{\epsilon}_t[\boldsymbol{z}_t^i,\boldsymbol{\phi}]\big|^2$，形式上就是「预测这一步加的噪声」。

## 例题

!!! example "例 2.1（两个高斯之间的最优判别器）"
    设真实分布 $p=N[2,1]$、生成分布 $p_*=N[0,1]$（生成器取 $x^*=z+\theta$、$\theta=0$）。求 $x=2$ 与 $x=0$ 处最优先验判别器给出的「真实概率」。

??? note "解答"
    两密度在 $x=2$ 处：$p(2)=0.39894\cdot\exp[0]=0.39894$，$p_*(2)=0.39894\cdot\exp[-2]=0.05399$。代入 $\lambda=p/(p+p_*)$ 得
    
    $$\lambda(2)=\frac{0.39894}{0.39894+0.05399}\approx0.881.$$
    
    由对称性 $\lambda(0)=0.05399/(0.05399+0.39894)\approx0.119$，而在两密度相等的 $x=1$ 处 $\lambda=0.5$。判别器在 $x=1$ 处完全无从判断——这正是「分布重叠处只能猜」的定量版本。

!!! example "例 3.1（一维流的密度与负对数似然）"
    设基变量 $\boldsymbol{z}\sim N[0,1]$，流为 $\boldsymbol{x}=f[\boldsymbol{z}]=2\boldsymbol{z}+1$。求 $\boldsymbol{x}=1$ 处的模型密度与负对数似然。

??? note "解答"
    逆映射为 $\boldsymbol{z}=(\boldsymbol{x}-1)/2$，导数 $f'(z)=2$，由定理 3.1
    
    $$\Pr(1)=\frac{1}{2}\cdot\frac{1}{\sqrt{2\pi}}\exp[0]=\frac{0.39894}{2}\approx0.1995,\qquad-\log\Pr(1)\approx1.612.$$
    
    检验归一化：记 $\varphi$ 为标准正态密度，则 $\int\Pr(x)dx=\int\frac{1}{2}\varphi\big((x-1)/2\big)dx=\int\varphi(z)dz=1$，故缩放没有改变总质量。一般地，斜率 $a>1$ 的一维线性流 $x=az+b$ 把密度压扁 $a$ 倍，负对数似然相应增加 $\log a$。

!!! example "例 5.1（两步扩散的核与逐步结果对照）"
    取 $T=2$、$\beta_1=\beta_2=0.1$，从 $\boldsymbol{x}=1$ 出发。用定理 5.1 求 $q(\boldsymbol{z}_2\mid\boldsymbol{x})$，并与逐步计算（取所有噪声为零）对照。

??? note "解答"
    $\alpha_1=0.9$、$\alpha_2=0.9\times0.9=0.81$，故 $\boldsymbol{z}_2=0.9\cdot1+\sqrt{0.19}\boldsymbol{\epsilon}$，即 $q(\boldsymbol{z}_2\mid1)=N[0.9,0.19]$。
    
    逐步计算（噪声取零）：$\boldsymbol{z}_1=\sqrt{0.9}=0.9487$，$\boldsymbol{z}_2=\sqrt{0.9}\cdot0.9487=0.9$，与闭式的均值一致。噪声方差逐步累加为 $0.1+0.9\times0.1=0.19$，也与闭式一致；若 $T=100$ 且 $\beta_t=0.03$，则 $\alpha_{100}=0.97^{100}\approx0.048$，均值几乎归零、方差几乎为 $1$。

## 习题

1. 证明：当 $q(\boldsymbol{z}\mid\boldsymbol{x})$ 取真实后验 $\Pr(\boldsymbol{z}\mid\boldsymbol{x},\boldsymbol{\phi})$ 时，ELBO 恰好等于 $\log\Pr(\boldsymbol{x}\mid\boldsymbol{\phi})$；并说明为什么实践中不能直接这样做。
2. 设先验为标准正态，$q=N[\boldsymbol{\mu},I]$ 且 $\boldsymbol{\mu}=(1,0)$、$D_z=2$。用 $D_{\mathrm{KL}}=\frac{1}{2}(\mathrm{Tr}[\Sigma]+\boldsymbol{\mu}^{\mathsf T}\boldsymbol{\mu}-D_z-\log\det[\Sigma])$ 求 KL 值，并说明 ELBO 与对数似然差多少。
3. 设 $\beta_1=0.02$、$\beta_2=0.04$。求 $\alpha_2$ 与 $q(\boldsymbol{z}_2\mid\boldsymbol{x})$ 的均值、方差；再说明为什么 $T$ 很大时 $q(\boldsymbol{z}_T\mid\boldsymbol{x})$ 会逼近先验。

??? note "习题答案"
    **1.** 把 $q$ 取为后验时，定理 4.1 中的 KL 散度 $D_{\mathrm{KL}}[q\|p_{\text{后验}}]$ 的两个分布完全相同，故 KL 为零，ELBO 等于对数似然。但后验按贝叶斯公式需要分母 $\Pr(\boldsymbol{x}\mid\boldsymbol{\phi})=\int\Pr(\boldsymbol{x}\mid\boldsymbol{z})\Pr(\boldsymbol{z})d\boldsymbol{z}$，而这个积分正是不可算的那个，所以只能用参数化的 $q$ 逼近它。
    
    **2.** $\Sigma=I$ 时 $\mathrm{Tr}[\Sigma]=2$、$\log\det[\Sigma]=0$、$\boldsymbol{\mu}^{\mathsf T}\boldsymbol{\mu}=1$，故 $D_{\mathrm{KL}}=\frac{1}{2}(2+1-2-0)=0.5$。由定理 4.1，$\mathrm{ELBO}=\log\Pr(\boldsymbol{x}\mid\boldsymbol{\phi})-0.5$，即下界与真值之间恰差 $0.5$ 奈特；缩小它就等于把 $\boldsymbol{\mu}$ 拉回零、把 $\Sigma$ 拉向 $I$。
    
    **3.** $\alpha_1=0.98$、$\alpha_2=0.98\times0.96=0.9408$，故均值为 $\sqrt{0.9408}\boldsymbol{x}\approx0.9699\boldsymbol{x}$，方差为 $1-0.9408=0.0592$。$T$ 很大时 $\alpha_T=\prod_{s=1}^{T}(1-\beta_s)$ 是多个小于 $1$ 的数之积，随 $T$ 单调降到 $0$，由定理 5.1 的闭式，均值 $\sqrt{\alpha_T}\boldsymbol{x}\to0$、协方差 $(1-\alpha_T)I\to I$，于是 $q(\boldsymbol{z}_T\mid\boldsymbol{x})\to N[\boldsymbol{0},I]$。

## 相关页面

- [神经网络基础与训练](prince-neural.md)：监督学习框架、损失函数与反向传播，本页的似然与 KL 都建立在同一套记号上。
- [机器学习与最优化](../opt/intro.md)：把负对数似然写成经验风险最小化，并讨论非凸性带来的困难。
- [随机优化算法](../opt/sgd.md)：四种模型的训练都靠小批量随机梯度的变体。
- [梯度下降法](../opt/gradient-descent.md)：单步更新的收敛分析，是理解 GAN 交替训练为何不稳的背景。
- [概率基础](../math/probability/basics.md)：条件概率、高斯分布与 KL 散度的定义。
- [机器学习与深度学习](index.md)：本区八页的总览与阅读顺序。

## 教材出处

教材：*Understanding Deep Learning*（Simon J. D. Prince，MIT Press 2023，作者版 PDF），第 14–18 章，PDF p.283–387。

扫描件分段与页码：第 14 章无监督学习 p.283–289、第 15 章生成对抗网络 p.290–317、第 16 章归一化流 p.318–340、第 17 章变分自编码器 p.341–362、第 18 章扩散模型 p.363–387（即 _src/new/prince 下的 ch16–ch20）。
