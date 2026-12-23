# 神经网络基础与训练

含隐藏层的网络把仿射变换与逐元素非线性交替堆叠；要用它从数据中学习，需要回答三个问题：它表示什么函数、损失由什么分布假设导出、参数怎样由迭代得到。本页先建立监督学习、浅层网络与深层网络的记号，再用分片线性区域的计数比较深度与宽度，接着从输出分布导出平方损失与交叉熵，最后写出小批量更新、反向传播与 He 初始化对前向方差的约束。这些结论分别落到损失选择、梯度计算与初始化方差这三个训练动作上。

!!! tip "前置与后续"
    前置：矩阵乘法与转置见[线性代数](../../math/linear-algebra/index.md)；高斯、伯努利分布与似然见[概率论基础](../../math/probability/foundations.md)；把训练写成优化问题见[机器学习与最优化](../../math/opt/intro.md)；本区索引见[机器学习](index.md)。
    后续：迭代格式的收敛分析见[梯度下降法](../../math/opt/gradient-descent.md)与[随机优化算法](../../math/opt/sgd.md)；生成模型中的似然与采样见[生成模型与扩散](prince-generative.md)；概率视角的网络与训练见[深度神经网络](bishop-deep.md)。

## 1. 监督学习：模型与经验损失

监督学习从一组输入输出对中学习一个含参数的函数。以下用 $n$ 表示样本数、$d$ 表示输入维数、$q$ 表示输出维数（分类时是类别数），损失对样本求和而不取平均；两者的极小点相同，只差常数因子。

!!! abstract "定义 1.1（监督学习模型与经验损失）"
    设训练集为 $\{(\boldsymbol{x}_i,y_i)\}_{i=1}^n$，其中 $\boldsymbol{x}_i\in\mathbb{R}^d$。模型是含参数 $\boldsymbol{\theta}$ 的函数族 $y=f(\boldsymbol{x};\boldsymbol{\theta})$。给定单样本损失 $\ell_i=\ell(f(\boldsymbol{x}_i;\boldsymbol{\theta}),y_i)$，**经验损失**定义为

    $$L(\boldsymbol{\theta})=\sum_{i=1}^n\ell_i,$$

    训练即求 $\hat{\boldsymbol{\theta}}=\arg\min_{\boldsymbol{\theta}}L(\boldsymbol{\theta})$；$L(\hat{\boldsymbol{\theta}})$ 称为**训练误差**，模型在未见输入上的表现称为**泛化**（generalization）。

损失选择并不中性：平方损失对大偏差惩罚最重、对离群点最敏感，分类问题则用交叉熵（cross-entropy）。线性回归的正规方程与最小二乘闭式见[线性网络与多层感知机](d2l-linear-mlp.md)的命题 1.1，本页不再重推。

## 2. 浅层网络：分片线性函数

浅层网络只含一层隐藏单元：每个单元先做仿射变换，再用激活函数截断，输出层把这些单元线性组合。它是最简单的分片线性函数族，也是理解深度收益的基线。

!!! abstract "定义 2.1（含 $h$ 个隐藏单元的浅层网络）"
    对输入 $\boldsymbol{x}\in\mathbb{R}^d$，含 $h$ 个隐藏单元的浅层网络为

    $$\boldsymbol{h}=a(W_1\boldsymbol{x}+\boldsymbol{b}_1),\qquad \hat{\boldsymbol{y}}=W_2\boldsymbol{h}+\boldsymbol{b}_2,$$

    其中 $W_1\in\mathbb{R}^{h\times d}$、$\boldsymbol{b}_1\in\mathbb{R}^h$、$W_2\in\mathbb{R}^{q\times h}$、$\boldsymbol{b}_2\in\mathbb{R}^q$，$a(z)=\max\{0,z\}$ 是 **ReLU**（rectified linear unit）激活函数，逐分量作用。输出一维时记 $f(\boldsymbol{x};\boldsymbol{\theta})=b_2+\sum_{j=1}^h W_{2,j}a(W_{1,j\cdot}\boldsymbol{x}+b_{1,j})$，其中 $W_{1,j\cdot}$ 表示 $W_1$ 的第 $j$ 行、$W_{2,j}$ 表示 $W_2$ 的第 $j$ 个分量。

每个隐藏单元的预激活 $W_{1,j\cdot}\boldsymbol{x}+b_{1,j}=0$ 是输入空间里的一个超平面；ReLU 把负半侧压成零，于是输入空间被这些超平面切成若干块，每块对应一种**激活模式**（哪些单元为正），块内网络是仿射的，块本身是凸多面体。参数量为 $h(d+1)+(h+1)q$。

!!! abstract "通用近似定理（universal approximation theorem）"
    设 $g$ 是紧集 $S\subset\mathbb{R}^d$ 上的连续函数。对任意 $\varepsilon>0$，存在隐藏单元数 $h$ 与参数 $\boldsymbol{\theta}$，使

    $$\max_{\boldsymbol{x}\in S}|f(\boldsymbol{x};\boldsymbol{\theta})-g(\boldsymbol{x})|<\varepsilon.$$

这是纯存在性结论：它不保证梯度下降能找到那组参数，也不告诉我们需要多少隐藏单元。一维时机制很直白：网络是折线，隐藏单元提供折点，折点足够密就能贴着连续曲线走；其证明超出本页范围。

!!! abstract "命题 2.1（一维浅层网络的线性区域数）"
    设 $d=q=1$、隐藏宽度为 $h$，每个隐藏单元的预激活 $W_{1,j}x+b_{1,j}$ 至多有一个零点。则 $f$ 在 $\mathbb{R}$ 上至多有 $h+1$ 个线性区域；若这些零点互异且 $W_{1,j}W_{2,j}\ne0$ 对一切 $j$ 成立，则线性区域数恰为 $h+1$。

??? note "证明"
    **要证**：$f$ 的线性区域数不超过 $h+1$，并在零点互异、权重非零时恰为 $h+1$。

    **已知**：$a(z)=\max\{0,z\}$ 在 $\mathbb{R}\setminus\{0\}$ 上线性、在 $z=0$ 处连续；有限个分片线性函数之和仍分片线性，其折点包含在各项折点之并中；$a(W_{1,j}x+b_{1,j})$ 的候选折点至多一个。

    **第一步（每个单元写成两段）**：若 $W_{1,j}x+b_{1,j}>0$，则 $a(W_{1,j}x+b_{1,j})=W_{1,j}x+b_{1,j}$，否则为 $0$，两段都是仿射的，故 $f$ 的折点只能出现在这 $h$ 个位置。

    **第二步（用折点切分实轴）**：把至多 $h$ 个折点排序去重，它们把实轴切成至多 $h+1$ 个区间；区间内所有隐藏单元同时是仿射的，故 $f$ 在区间内仿射，每个区间就是一个线性区域。

    **第三步（验证取等）**：设折点互异且 $W_{1,j}W_{2,j}\ne0$。从左向右穿过第 $j$ 个折点时，只有第 $j$ 个单元的状态改变，$f$ 的斜率改变 $W_{2,j}W_{1,j}\ne0$，故每穿一个折点就换一个线性区域，共得 $h+1$ 个。

    **结论**：一维浅层网络的折点数至多等于隐藏单元数，线性区域数因此不超过 $h+1$ 且可以取到。$\square$

这个上界给出宽度的直接含义：一维输入下每增加一个 ReLU 单元最多多切一个区域，想要更多折点只能加宽；深度的作用是把这种加法增长变成乘法增长，见第 3 节。

## 3. 深层网络：区域数的乘法

把浅层网络的输出接到下一层，就得到深层网络。矩阵记号让层变成下标，参数量与区域数可以逐层递推。

!!! abstract "定义 3.1（深层网络的矩阵形式）"
    含 $K$ 个隐藏层的网络写为

    $$\boldsymbol{h}_1=a(W_1\boldsymbol{x}+\boldsymbol{b}_1),\qquad \boldsymbol{h}_k=a(W_k\boldsymbol{h}_{k-1}+\boldsymbol{b}_k)\ (k=2,\dots,K),$$

    $$\hat{\boldsymbol{y}}=W_{K+1}\boldsymbol{h}_K+\boldsymbol{b}_{K+1},$$

    其中 $W_1\in\mathbb{R}^{h_1\times d}$、$W_k\in\mathbb{R}^{h_k\times h_{k-1}}$、$W_{K+1}\in\mathbb{R}^{q\times h_K}$，偏置的维数随之确定；参数集为 $\boldsymbol{\theta}=\{W_k,\boldsymbol{b}_k\}_{k=1}^{K+1}$。

深层网络的每一层都把输入空间“再折一次”，线性区域数随层数相乘而不随宽度相加；这正是“深度换表达力”的算术内容。

!!! abstract "命题 3.1（深度换线性区域）"
    设 $d=q=1$、每个隐藏层宽度为 $h>2$、共有 $K\ge1$ 个隐藏层，则单隐藏层网络至多有 $h+1$ 个线性区域、参数 $3h+1$ 个；$K$ 个隐藏层的网络至多有 $(h+1)^K$ 个线性区域，参数为

    $$3h+1+(K-1)h(h+1).$$

??? note "证明"
    **要证**：两类网络的线性区域上界与参数个数。

    **已知**：命题 2.1（一维浅层网络的区域数上界）；每个仿射映射的自由度等于权重个数加偏置个数；分片线性函数的复合在一个线性区域内可以继续被切分。

    **第一步（浅层网络的参数与区域）**：$d=q=1$ 时，$h$ 个隐藏单元各有 1 个权重与 1 个偏置，共 $2h$ 个参数；输出层有 $h$ 个权重与 1 个偏置，共 $h+1$ 个；合计 $3h+1$ 个。区域数由命题 2.1 给出上界 $h+1$。

    **第二步（深层的参数）**：第一个隐藏层 $2h$ 个、输出层 $h+1$ 个；其余 $K-1$ 个隐藏层每层有 $h^2$ 个权重与 $h$ 个偏置，即 $h(h+1)$ 个，故总数为 $3h+1+(K-1)h(h+1)$。

    **第三步（深层的区域数）**：对 $k$ 归纳，$k=1$ 由命题 2.1 得。若前 $k$ 个隐藏层的输出在输入的每个线性区域内是仿射的，则第 $k+1$ 层的 $h$ 个预激活在该区域内也都是 $x$ 的仿射函数，各自至多有一个零点，最多把该区域再切成 $h+1$ 份，故区域数至多乘 $h+1$。于是区域数至多 $(h+1)^{k+1}$，取 $k=K$ 即得。

    **结论**：同一套隐藏单元数与参数预算下，深度的收益是乘法，宽度的收益是加法；但区域多并不自动等于函数好，区域之间还存在对称与依赖，是否需要这些依赖取决于待逼近的函数是否真的由简单函数复合而成。$\square$

## 4. 损失函数：从分布到负对数似然

损失的选择不是口味问题，而是对输出分布的假设。通用配方是：先选分布，再让网络预测分布参数，然后最小化负对数似然，最后按需要返回分布或它的众数。

!!! abstract "定义 4.1（由输出分布构造损失）"
    对训练集 $\{(\boldsymbol{x}_i,y_i)\}_{i=1}^n$，构造损失分四步：

    1. 选一个定义在输出域上的分布 $p(y\mid\boldsymbol{\eta})$；
    2. 让网络预测该分布的参数 $\boldsymbol{\eta}=f(\boldsymbol{x};\boldsymbol{\theta})$；
    3. 训练时最小化负对数似然 $L(\boldsymbol{\theta})=-\sum_{i=1}^n\log p(y_i\mid\boldsymbol{\eta}_i)$，其中 $\boldsymbol{\eta}_i=f(\boldsymbol{x}_i;\boldsymbol{\theta})$；
    4. 推断时返回整个分布，或返回众数 $\hat y=\arg\max_y p(y\mid\boldsymbol{\eta})$。

    三种常见输出：回归取 $p(y\mid\mu)=\mathcal{N}(\mu,\sigma^2)$（$\sigma^2$ 固定）、网络预测 $\mu$，负对数似然化为平方损失；二分类取伯努利分布 $p(y\mid\lambda)=\lambda^y(1-\lambda)^{1-y}$、令 $\lambda=\operatorname{sig}(f)$，得二元交叉熵；多分类取分类分布 $p(y\mid\boldsymbol{p})=\prod_{k=1}^q p_k^{\mathbf{1}\{y=k\}}$、令 $\boldsymbol{p}=\operatorname{softmax}(\boldsymbol{o})$，得交叉熵

    $$\operatorname{softmax}_k(\boldsymbol{o})=\frac{e^{o_k}}{\sum_{j=1}^q e^{o_j}},\qquad \ell=-\log\operatorname{softmax}_y(\boldsymbol{o}).$$

    这里 $\mathbf{1}\{y=k\}$ 在 $y=k$ 时为 1、否则为 0；$\operatorname{sig}(z)=1/(1+e^{-z})$ 是 sigmoid 函数；二分类时 $y\in\{0,1\}$，多分类时 $y\in\{1,\dots,q\}$。

$\operatorname{sig}$ 把任意实数压进 $(0,1)$，$\operatorname{softmax}$ 把任意 $q$ 维实向量压到概率单纯形；两者都只是把网络的线性输出翻译成合法分布参数，不改变模型本身的表达能力。回归时若 $\sigma^2$ 也由网络预测，负对数似然还会包含 $\log\sigma^2$ 项，此时不能简单化为平方损失。

!!! abstract "命题 4.1（伯努利似然给出二元交叉熵及其梯度）"
    设 $y_i\in\{0,1\}$、网络输出 logit（对数几率）$f_i$、$\lambda_i=\operatorname{sig}(f_i)$。则负对数似然为

    $$L(\boldsymbol{\theta})=\sum_{i=1}^n\big[-y_i\log\lambda_i-(1-y_i)\log(1-\lambda_i)\big],$$

    且单样本损失对网络输出的导数为 $\partial\ell_i/\partial f_i=\lambda_i-y_i$。

??? note "推导"
    **目标**：推出上述负对数似然，并证明 $\partial\ell_i/\partial f_i=\lambda_i-y_i$。

    **已知**：伯努利似然 $p(y\mid\lambda)=\lambda^y(1-\lambda)^{1-y}$；$\lambda=\operatorname{sig}(f)$ 的导数满足 $\operatorname{sig}'(f)=\lambda(1-\lambda)$；对数把乘积变成和，最大化似然等价于最小化负对数似然。

    **第一步（单样本的负对数似然）**：对似然取对数再乘 $-1$，得 $\ell_i=-y_i\log\lambda_i-(1-y_i)\log(1-\lambda_i)$；对 $i$ 求和即得命题中的 $L(\boldsymbol{\theta})$，故第一部分成立。

    **第二步（对 $f_i$ 求导）**：$\lambda_i$ 只通过 $\operatorname{sig}$ 依赖 $f_i$，由链式法则

    $$\frac{\partial\ell_i}{\partial f_i}=-\frac{y_i}{\lambda_i}\frac{\partial\lambda_i}{\partial f_i}+\frac{1-y_i}{1-\lambda_i}\frac{\partial\lambda_i}{\partial f_i}.$$

    **第三步（代入导数并化简）**：把 $\partial\lambda_i/\partial f_i=\lambda_i(1-\lambda_i)$ 代入，合并两个系数

    $$\lambda_i(1-\lambda_i)\Big[\frac{1-y_i}{1-\lambda_i}-\frac{y_i}{\lambda_i}\Big]=\lambda_i(1-y_i)-y_i(1-\lambda_i)=\lambda_i-y_i.$$

    **结论**：交叉熵对网络输出的梯度恰为预测概率减标签。预测正确时梯度为零；正样本被低估、或负样本被高估时梯度为正，参数会朝减小损失的方向移动。$\square$

多分类的同类结论是 $\partial\ell/\partial o_k=p_k-\mathbf{1}\{k=y\}$，其推导与批量形式见[线性网络与多层感知机](d2l-linear-mlp.md)的命题 3.2；例 4.1 直接使用该式。

## 5. 拟合：梯度下降与小批量

训练是迭代的：先用启发式方法给初值，再反复做两件事——算损失对参数的梯度，沿负梯度方向走一小步。小批量是深度网络在有限显存下扩展数据量的关键。

!!! abstract "定义 5.1（梯度下降与小批量随机梯度下降）"
    设参数为 $\boldsymbol{\theta}$，损失为定义 1.1 的 $L(\boldsymbol{\theta})=\sum_{i=1}^n\ell_i$。**梯度下降**（gradient descent）的迭代为

    $$\boldsymbol{\theta}_{t+1}=\boldsymbol{\theta}_t-\eta\nabla_{\boldsymbol{\theta}}L(\boldsymbol{\theta}_t),$$

    其中 $\eta>0$ 称为**学习率**（learning rate）。**随机梯度下降**（stochastic gradient descent，SGD）每步只取一个小批量 $B_t\subset\{1,\dots,n\}$：

    $$\boldsymbol{\theta}_{t+1}=\boldsymbol{\theta}_t-\eta\sum_{i\in B_t}\nabla_{\boldsymbol{\theta}}\ell_i(\boldsymbol{\theta}_t);$$

    遍历一次训练集称为一个**轮次**（epoch）。

均匀抽取的 $B_t$ 满足 $\mathbb{E}\sum_{i\in B_t}\nabla_{\boldsymbol{\theta}}\ell_i(\boldsymbol{\theta})=(|B_t|/n)\nabla_{\boldsymbol{\theta}}L(\boldsymbol{\theta})$；把 $\eta$ 换成 $\eta n/|B_t|$ 后，小批量梯度就是全梯度的无偏估计。噪声使每一步不再严格沿最陡方向，但平均仍在下降；代价是它通常不会严格收敛到驻点，实践中靠学习率随轮次衰减来收尾。动量、自适应步长与更细的收敛条件见[深度网络的训练：正则化、优化与归一化](deep-learning-training.md)与[随机优化算法](../../math/opt/sgd.md)。

## 6. 梯度与初始化

反向传播有两条观察作支撑：每个权重乘的是源单元的激活值，所以激活要先存下来；改动一个参数的影响会沿后续层逐级传递，所以“损失对某层的导数”算一次就能被更早层的所有参数复用。二者合起来给出一次前向加一次反向的代价约为一次前向的常数倍。

!!! abstract "定义 6.1（前向传播与反向传播）"
    对第 3 节的 $K$ 个隐藏层网络（约定 $\boldsymbol{h}_0=\boldsymbol{x}$），**前向传播**（forward pass）按层计算并缓存所有预激活 $\boldsymbol{z}_k=W_k\boldsymbol{h}_{k-1}+\boldsymbol{b}_k$ 与激活 $\boldsymbol{h}_k=a(\boldsymbol{z}_k)$；**反向传播**（backpropagation）从损失 $L$ 出发，按链式法则先求输出层梯度，再自 $\boldsymbol{h}_K$ 向 $\boldsymbol{h}_1$ 逐层回传损失对该层的导数，从而得到每个 $W_k$ 与 $\boldsymbol{b}_k$（$k=1,\dots,K+1$）的梯度。整个过程复用前向缓存的中间量，额外存储与前向中间量同阶，单步代价与参数个数同阶（按批量大小线性放大）。

初始化决定训练能否起步。若初始权重的方差过大或过小，前向激活的幅度会逐层指数增长或指数衰减，反向的梯度同样如此——这就是**梯度爆炸**与**梯度消失**。

!!! abstract "命题 6.1（He 初始化保持前向方差）"
    设相邻两层为 $\boldsymbol{h}=a(\boldsymbol{z})$、$\boldsymbol{z}'=W\boldsymbol{h}+\boldsymbol{b}$，其中 $\boldsymbol{z},\boldsymbol{h}\in\mathbb{R}^{D_{\mathrm{in}}}$、$\boldsymbol{z}'\in\mathbb{R}^{D_{\mathrm{out}}}$，$W_{ij}\sim\mathcal{N}(0,\sigma_W^2)$ 相互独立且与 $\boldsymbol{h}$ 独立，偏置为零，$\boldsymbol{z}$ 关于零对称且 $\operatorname{Var}(z_j)=\sigma_z^2$。则

    $$\operatorname{Var}(z'_i)=\frac{1}{2}D_{\mathrm{in}}\sigma_W^2\sigma_z^2.$$

    故 $\sigma_W^2=2/D_{\mathrm{in}}$ 时前向方差逐层不变；若还要求反向方差不变，需 $\sigma_W^2=2/D_{\mathrm{out}}$，两者不能同时满足时取折中 $4/(D_{\mathrm{in}}+D_{\mathrm{out}})$。

??? note "推导"
    **目标**：在所设假设下推出 $\operatorname{Var}(z'_i)=\frac{1}{2}D_{\mathrm{in}}\sigma_W^2\sigma_z^2$，并读出使前向、反向方差都不变的初始化方差。

    **已知**：$z'_i=b_i+\sum_j W_{ij}h_j$；$\mathbb{E}W_{ij}=0$、$\operatorname{Var}(W_{ij})=\sigma_W^2$；各 $W_{ij}$ 相互独立且与 $\boldsymbol{h}$ 的各分量独立；$\operatorname{Var}(z)=\mathbb{E}z^2-(\mathbb{E}z)^2$；$\boldsymbol{z}$ 对称分布时 ReLU 截掉负半轴，故 $\mathbb{E}h_j^2=\frac{1}{2}\mathbb{E}z_j^2=\frac{1}{2}\sigma_z^2$。

    **第一步（均值）**：由权重与激活独立，$\mathbb{E}z'_i=\mathbb{E}b_i+\sum_j\mathbb{E}W_{ij}\mathbb{E}h_j=0+\sum_j0\cdot\mathbb{E}h_j=0$；均值归零靠的是 $\mathbb{E}W_{ij}=0$，与 $\mathbb{E}h_j$ 取什么值无关。

    **第二步（二阶矩）**：均值既为零，$\operatorname{Var}(z'_i)=\mathbb{E}[(z'_i)^2]$；展开平方后交叉项含因子 $\mathbb{E}W_{ij}$ 而消失，只剩

    $$\mathbb{E}[(z'_i)^2]=\sum_j\mathbb{E}[W_{ij}^2]\mathbb{E}[h_j^2]=\sigma_W^2\sum_j\mathbb{E}h_j^2.$$

    **第三步（代入 ReLU 的半方差）**：$\sum_j\mathbb{E}h_j^2=D_{\mathrm{in}}\sigma_z^2/2$，故 $\operatorname{Var}(z'_i)=\frac{1}{2}D_{\mathrm{in}}\sigma_W^2\sigma_z^2$；令它等于 $\sigma_z^2$ 解得 $\sigma_W^2=2/D_{\mathrm{in}}$。

    **结论**：前向稳定要求 $\sigma_W^2=2/D_{\mathrm{in}}$。反向传播逐层乘 $W^\top$，同型计算给出 $\sigma_W^2=2/D_{\mathrm{out}}$；当 $D_{\mathrm{in}}\ne D_{\mathrm{out}}$ 时两个要求冲突，取折中 $4/(D_{\mathrm{in}}+D_{\mathrm{out}})$。$\square$

He 初始化因此把权重标准差设为 $\sqrt{2/D_{\mathrm{in}}}$。若把 ReLU 换成线性激活，$\mathbb{E}h_j^2=\sigma_z^2$，同样的计算给出 $\sigma_W^2=1/D_{\mathrm{in}}$；因子 $2$ 来自 ReLU 截掉负半轴。这个结论只保证初始化时方差逐层不变，并不保证训练过程中一直不变。

## 例题

!!! example "例 3.1（比较：同样的参数预算，深与浅各能做多少区域）"
    取 $h=5$、$K=3$ 的深层网络（3 个隐藏层、每层 5 个单元），与一个参数预算相同的单隐藏层网络，比较两者的线性区域数上限。

??? note "解答"
    **求解**：两种网络的参数个数与线性区域数上限。

    由命题 3.1，深层网络参数个数 $3h+1+(K-1)h(h+1)=16+2\cdot30=76$，区域数上限 $(h+1)^K=6^3=216$。单隐藏层网络若也用 $76$ 个参数，由 $3h'+1=76$ 得 $h'=25$，区域数上限只有 $h'+1=26$。同样的预算下深度换来 $216/26\approx8.3$ 倍的区域数；但区域多不等于函数好，区域之间仍存在对称与依赖。

!!! example "例 4.1（数值：softmax 与交叉熵）"
    设三分类网络的输出为 $\boldsymbol{o}=(2,1,0.5)$，真实标签为第 2 类。求各类概率、交叉熵损失与损失对 $\boldsymbol{o}$ 的梯度。

??? note "解答"
    **求解**：各类概率、交叉熵损失与损失对 logits 的梯度。

    $e^2=7.3891$、$e^1=2.7183$、$e^{0.5}=1.6487$，分母 $S=11.7561$，故

    $$\boldsymbol{p}=\operatorname{softmax}(\boldsymbol{o})=(0.6285,0.2312,0.1403).$$

    三项之和为 1。真实类为第 2 类，$\ell=-\log p_2=-\log0.2312\approx1.464$。

    由第 4 节给出的多分类梯度 $\partial\ell/\partial o_k=p_k-\mathbf{1}\{k=2\}$（推导见[线性网络与多层感知机](d2l-linear-mlp.md)的命题 3.2），

    $$\frac{\partial\ell}{\partial\boldsymbol{o}}=(0.6285,-0.7688,0.1403).$$

    正确类的分量为负（增大它可降损失），其余两类为正，三个分量之和为零——这是 softmax 输出概率和为 1 在梯度上的体现。

## 习题

1. 设一维浅层网络 $f(x)=b_2+\sum_{j=1}^{3}W_{2,j}a(W_{1,j}x+b_{1,j})$。给出一组参数使线性区域恰为 $4$ 个，并说明为什么 $h=3$ 时不可能出现 $5$ 个区域。
2. 某两层网络每层的输入宽度与输出宽度都是 $10$。按命题 6.1 写出 He 初始化的权重方差；若把 ReLU 换成线性激活、仍要求前向方差不变，方差应改成多少？差出的因子 $2$ 从何而来？

??? note "习题答案"
    **1.** 取 $b_{1,j}=-(j-1)$、$W_{1,j}=1$、$W_{2,j}=1$、$b_2=0$，折点在 $x=0,1,2$，四段区间 $(-\infty,0)$、$(0,1)$、$(1,2)$、$(2,\infty)$ 的斜率依次为 $0,1,2,3$，故恰有 $4$ 个区域。由命题 2.1，$h=3$ 时折点至多 $3$ 个，区域至多 $h+1=4$ 个，$5$ 个不可能。

    **2.** $D_{\mathrm{in}}=10$ 时 $\sigma_W^2=2/D_{\mathrm{in}}=0.2$，即权重标准差 $\sqrt{0.2}\approx0.447$。换成线性激活后 $\mathbb{E}h_j^2=\sigma_z^2$，方差传播式为 $\operatorname{Var}(z'_i)=D_{\mathrm{in}}\sigma_W^2\sigma_z^2$，保持不变要求 $\sigma_W^2=1/D_{\mathrm{in}}=0.1$。因子 $2$ 来自 ReLU 截掉负半轴，使 $\mathbb{E}h_j^2$ 只有 $\sigma_z^2$ 的一半。

## 相关页面

- 本区：[机器学习](index.md)：本区全部页面的索引与四条阅读线。
- 先修：[向量范数与矩阵范数](../../math/numerical-linear-algebra/norms.md)：矩阵记法与矩阵范数。
- 后续：[深度网络的训练：正则化、优化与归一化](deep-learning-training.md)：动量、Adam、正则化与批量归一化的系统处理。
