# 神经网络基础与训练

Prince 把深度学习写成一条四步流水线：选定参数化模型 $y=f[\boldsymbol{x},\boldsymbol{\phi}]$，用最大似然把「拟合得好」翻译成一个标量损失 $L[\boldsymbol{\phi}]$，用梯度类的迭代算法把损失压下去，最后靠合理的初始化让训练一开始就远离梯度消失与梯度爆炸。本页沿教材第 2–7 章走完这条线：监督学习框架、浅层网络、深层网络、损失函数、拟合算法、梯度与初始化。

!!! tip "前置与后续"
    前置：线性代数（矩阵乘法与转置）、多元微积分（链式法则）、概率（高斯分布、伯努利分布与对数似然）；把监督学习当成优化问题的语言见[机器学习与最优化](../opt/intro.md)。后续：优化算法本身见[梯度下降法](../opt/gradient-descent.md)与[随机优化算法](../opt/sgd.md)；生成模型一侧见[生成模型与扩散（Prince）](prince-generative.md)。

## 1. 监督学习框架

监督学习的输入与输出都是定长向量（教材称之为结构化或表格数据）：输入 $\boldsymbol{x}$ 的每个分量含义固定、次序固定。模型方程描述一族关系，参数选定其中一员；训练集给出 $I$ 个输入输出对，学习算法只需调整参数，使输入尽可能准确地预测对应输出。

!!! abstract "定义 1.1（监督学习模型与损失函数）"
    设训练集为 $\{(\boldsymbol{x}_i,y_i)\}_{i=1}^{I}$，模型是含参数 $\boldsymbol{\phi}$ 的函数族
    
    $$y=f[\boldsymbol{x},\boldsymbol{\phi}].$$
    
    由 $\boldsymbol{x}$ 算出 $y$ 称为**推断**（inference）。单样本损失 $\ell_i=\ell(f[\boldsymbol{x}_i,\boldsymbol{\phi}],y_i)$ 度量预测与真值的偏差，**损失函数**取
    
    $$L[\boldsymbol{\phi}]=\sum_{i=1}^{I}\ell_i.$$
    
    训练就是求 $\hat{\boldsymbol{\phi}}=\arg\min_{\boldsymbol{\phi}}L[\boldsymbol{\phi}]$；$L[\hat{\boldsymbol{\phi}}]$ 称为**训练误差**，模型在训练集之外的输入上的表现称为**泛化**（generalization）。

损失函数把「哪条曲线更好」变成一个可比较的数：线性回归里就是所有竖直残差的平方和。这个选择并不中性——平方损失对大偏差惩罚最重，因此对离群点最敏感，第 4 节的配方会说明它对应哪一种分布假设。

!!! abstract "命题 1.1（一维最小二乘的正规方程）"
    设 $f[x,\boldsymbol{\phi}]=\phi_0+\phi_1x$，损失 $L[\boldsymbol{\phi}]=\sum_{i=1}^{I}(\phi_0+\phi_1x_i-y_i)^2$，且 $I\ge2$、$x_i$ 不全相等。则损失函数的极小点唯一，由正规方程
    
    $$\sum_{i=1}^{I}(\phi_0+\phi_1x_i-y_i)=0,\qquad\sum_{i=1}^{I}x_i(\phi_0+\phi_1x_i-y_i)=0$$
    
    确定，且 $\phi_1=\dfrac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2}$，$\phi_0=\bar y-\phi_1\bar x$，其中 $\bar x=\frac{1}{I}\sum_i x_i$、$\bar y=\frac{1}{I}\sum_i y_i$。

??? note "推导"
    **目标**：由 $\partial L/\partial\phi_0=\partial L/\partial\phi_1=0$ 解出 $\phi_0,\phi_1$ 的闭式表达，并确认它是极小点而非极大点。
    
    **已知**：$L$ 是参数的二次函数，二次项系数矩阵为（即在 Hessian 中除以 $2$） $\begin{pmatrix}I&\sum_i x_i\\\sum_i x_i&\sum_i x_i^2\end{pmatrix}$；由 Cauchy–Schwarz 不等式，$I\sum_i x_i^2-(\sum_i x_i)^2=I^2\cdot\frac{1}{I}\sum_i(x_i-\bar x)^2>0$，故 Hessian 正定、驻点唯一且为极小点。
    
    **第一步（对 $\phi_0$ 求偏导）**：$\partial L/\partial\phi_0=2\sum_i(\phi_0+\phi_1x_i-y_i)=0$，两边除以 $2I$ 得 $\phi_0=\bar y-\phi_1\bar x$。
    
    **第二步（对 $\phi_1$ 求偏导并代入）**：$\partial L/\partial\phi_1=2\sum_i x_i(\phi_0+\phi_1x_i-y_i)=0$，代入第一步的结果，
    
    $$\sum_i x_i(\phi_1x_i+\bar y-\phi_1\bar x-y_i)=0\iff\phi_1\sum_i x_i(x_i-\bar x)=\sum_i x_i(y_i-\bar y).$$
    
    **第三步（把和式中心化）**：利用 $\sum_i(x_i-\bar x)=0$ 与 $\sum_i(y_i-\bar y)=0$，有 $\sum_i x_i(x_i-\bar x)=\sum_i(x_i-\bar x)^2$ 与 $\sum_i x_i(y_i-\bar y)=\sum_i(x_i-\bar x)(y_i-\bar y)$，代入第二步即得 $\phi_1$ 的表达式。
    
    **结论**：$\phi_1$ 等于样本协方差与 $x$ 的样本方差之比，$\phi_0=\bar y-\phi_1\bar x$，两者唯一确定极小点，故最小二乘的闭式解成立。$\square$

## 2. 浅层神经网络

浅层网络只有一层隐藏单元：每个隐藏单元先对输入做仿射变换，再用激活函数截断，输出层把这些单元线性组合起来。它因此是「分片线性函数」的最简单可实现类。

!!! abstract "定义 2.1（含 $D$ 个隐藏单元的浅层网络）"
    对输入 $\boldsymbol{x}\in\mathbb{R}^{D_i}$，含 $D$ 个隐藏单元的浅层网络为
    
    $$h_d=a\Big[\theta_{d0}+\sum_{i=1}^{D_i}\theta_{di}x_i\Big],\qquad y_o=\phi_{o0}+\sum_{d=1}^{D}\phi_{od}h_d,$$
    
    其中 $a[z]=\max\{0,z}$ 是 **ReLU**（rectified linear unit）激活函数，$\theta_{\cdot\cdot}$、$\phi_{\cdot\cdot}$ 为参数，$a[\cdot]$ 逐分量作用于向量。

每个隐藏单元的预激活是一个超平面，ReLU 把它的负半侧压成零，于是整个输入空间被若干超平面切成若干块，每块对应一种**激活模式**（哪些单元为正），块内网络是仿射的，块本身是凸多面体。二维时可以看到这些多边形区域像折纸一样拼接成一张连续曲面。

!!! abstract "定理 2.1（通用逼近定理）"
    设 $g$ 是紧集 $S\subset\mathbb{R}^{D_i}$ 上的连续函数。对任意 $\varepsilon>0$，存在隐藏单元数 $D$ 与参数 $\boldsymbol{\phi}$，使
    
    $$\max_{\boldsymbol{x}\in S}\big|f[\boldsymbol{x},\boldsymbol{\phi}]-g(\boldsymbol{x})\big|<\varepsilon.$$
    
    即隐藏单元足够多时，浅层网络能以任意精度逼近任意连续函数。

这是纯存在性结论：它不保证梯度下降能找到那组参数，也不告诉我们要多少隐藏单元；一维情形下机制却很直白——网络是折线，隐藏单元提供折点，折点足够密，折线就能贴着连续曲线走。同一个定理对深层网络也成立：只要让附加的层实现恒等映射（用 ReLU 可以近似做到），深层网络就退化为浅层网络。

!!! abstract "命题 2.1（一维浅层网络的线性区域数）"
    设 $D_i=1$、输出一维、隐藏单元数为 $D$，并设每个隐藏单元的预激活 $\theta_{d0}+\theta_{d1}x$ 至多有一个零点。则 $f$ 在 $\mathbb{R}$ 上至多有 $D+1$ 个线性区域。若这些零点互不相同、且 $\theta_{d1}\phi_d\ne0$ 对一切 $d$ 成立，则线性区域数恰为 $D+1$。

??? note "证明"
    **要证**：$f$ 的线性区域数不超过 $D+1$，并在零点互异且有非零斜率时恰为 $D+1$。
    
    **已知**：$a[z]=\max\{0,z}$ 在 $\mathbb{R}\setminus\{0\}$ 上线性、在 $z=0$ 处连续；有限个分片线性函数之和仍分片线性，其折点集合包含在各项折点集合之并中；$h_d=a[\theta_{d0}+\theta_{d1}x]$ 的候选折点至多一个。
    
    **第一步（每个单元写成两段）**：若 $\theta_{d0}+\theta_{d1}x>0$ 则 $h_d=\theta_{d0}+\theta_{d1}x$，否则 $h_d=0$，两段都是仿射函数，故 $f=\phi_0+\sum_d\phi_dh_d$ 的折点只能出现在这 $D$ 个位置。
    
    **第二步（用折点切分实轴）**：把至多 $D$ 个折点排序去重，它们把实轴切成至多 $D+1$ 个区间；区间内所有 $h_d$ 同时是仿射的，故 $f$ 在区间内仿射，每个区间就是一个线性区域。
    
    **第三步（验证取等）**：设折点互异且 $\theta_{d1}\phi_d\ne0$。从左向右穿过第 $d$ 个折点时，只有第 $d$ 个单元的状态改变（开启变关闭，或关闭变开启），$f$ 的斜率改变 $\phi_d\theta_{d1}\ne0$，故每穿一个折点就换一个线性区域，共得 $D+1$ 个。
    
    **结论**：一维浅层网络的折点数等于隐藏单元数（在非退化情形），线性区域数因此不超过 $D+1$ 且可以取到。$\square$

## 3. 深层网络

把浅层网络的输出接到下一层，就得到深层网络。矩阵记法让「层」变成下标，也让参数量与计算量一目了然。

!!! abstract "定义 3.1（深层网络的矩阵形式）"
    含 $K$ 个隐藏层的网络写为
    
    $$\boldsymbol{h}_1=a[\boldsymbol{\beta}_0+\boldsymbol{\Omega}_0\boldsymbol{x}],\quad\boldsymbol{h}_k=a[\boldsymbol{\beta}_{k-1}+\boldsymbol{\Omega}_{k-1}\boldsymbol{h}_{k-1}],\quad\boldsymbol{y}=\boldsymbol{\beta}_K+\boldsymbol{\Omega}_K\boldsymbol{h}_K,$$
    
    其中 $\boldsymbol{\Omega}_0$ 是 $D_1\times D_i$ 的矩阵，$\boldsymbol{\Omega}_k$ 是 $D_{k+1}\times D_k$ 的矩阵，$\boldsymbol{\beta}_{k-1}\in\mathbb{R}^{D_k}$，$\boldsymbol{\beta}_K\in\mathbb{R}^{D_o}$，参数集为 $\boldsymbol{\phi}=\{\boldsymbol{\beta}_k,\boldsymbol{\Omega}_k\}_{k=0}^{K}$。

深层网络的每一层都把输入空间「再折一次」，折点的数量于是按层相乘而不是按隐藏单元相加；这正是「深度换表达力」的算术内容。

!!! abstract "命题 3.1（深度换线性区域）"
    设 $D_i=D_o=1$、每层有 $D>2$ 个隐藏单元、层数 $K\ge2$。
    
    1. 单隐藏层网络至多有 $D+1$ 个线性区域，参数恰为 $3D+1$ 个；
    2. $K$ 层深度网络至多有 $(D+1)^K$ 个线性区域，参数恰为 $3D+1+(K-1)D(D+1)$ 个。

??? note "证明"
    **要证**：两类网络各自的线性区域上界，以及它们的参数个数。
    
    **已知**：命题 2.1（一维浅层网络的区域数上界）；每个仿射映射的自由度等于权重个数加偏置个数；分片线性函数的复合在一个线性区域内可以继续被切分。
    
    **第一步（浅层的参数与区域）**：$D$ 个隐藏单元各有偏置与斜率两个参数，共 $2D$ 个；输出层有 $D$ 个权重与 $1$ 个偏置，共 $D+1$ 个；合计 $3D+1$ 个。区域数由命题 2.1 给出上界 $D+1$。
    
    **第二步（深层的参数）**：第一层 $2D$ 个参数、输出层 $D+1$ 个，合计 $3D+1$；其后每增加一层需要 $D\times D$ 个权重与 $D$ 个偏置，即 $D(D+1)$ 个，这样的层有 $K-1$ 个，故总数为 $3D+1+(K-1)D(D+1)$。
    
    **第三步（深层的区域数）**：归纳证明第 $k$ 层输出作为 $x$ 的函数至多有 $(D+1)^k$ 个线性区域。$k=1$ 由命题 2.1 得。设 $\boldsymbol{h}_k$ 在输入的每个线性区域内是仿射的，则 $\boldsymbol{h}_{k+1}$ 的 $D$ 个预激活在该区域内也都是 $x$ 的仿射函数，各自至多有一个零点，最多把该区域再切成 $D+1$ 份，故区域数至多乘 $D+1$。于是区域数至多 $(D+1)^{k+1}$，取 $k=K$ 即得。
    
    **结论**：同一套隐藏单元数与参数预算下，深度的收益是乘法，宽度的收益是加法；但区域多并不自动等于函数好，区域之间还存在种种对称与依赖，是否需要这些依赖取决于待逼近的函数是否真的由简单函数复合而成。$\square$

## 4. 损失函数

损失的选择不是口味问题，而是对输出分布的假设。教材把它写成四步配方：先选分布，再让网络预测分布参数，然后最小化负对数似然，最后按需要返回分布或它的众数。

!!! abstract "定义 4.1（构造损失函数的配方与三种输出分布）"
    对训练集 $\{(\boldsymbol{x}_i,y_i)\}$：
    
    1. 选一个定义在输出域上的分布 $\Pr(y\mid\boldsymbol{\theta})$；
    2. 让网络预测该分布的一个或多个参数，即 $\boldsymbol{\theta}=f[\boldsymbol{x},\boldsymbol{\phi}]$；
    3. 训练时最小化负对数似然 $L[\boldsymbol{\phi}]=-\sum_{i}\log\Pr(y_i\mid f[\boldsymbol{x}_i,\boldsymbol{\phi}])$；
    4. 推断时返回整个分布，或返回它的众数 $\hat y=\arg\max_y\Pr(y\mid f[\boldsymbol{x},\hat{\boldsymbol{\phi}}])$。
    
    三种常见输出各有对应：回归取 $\Pr(y\mid\mu,\sigma^2)=N[\mu,\sigma^2]$ 并让网络预测 $\mu$，负对数似然化为**平方损失**；二分类取伯努利分布 $\Pr(y\mid\lambda)=\lambda^{y}(1-\lambda)^{1-y}$ 并令 $\lambda=\mathrm{sig}[f]$，得**二元交叉熵**，其中 $\mathrm{sig}[z]=1/(1+\exp[-z])$；多分类取分类分布并令 $\lambda_k=\mathrm{softmax}_k[f]$，得**交叉熵**
    
    $$\mathrm{softmax}_k[\boldsymbol{z}]=\frac{\exp[z_k]}{\sum_{j}\exp[z_j]},\qquad\ell=-\log\mathrm{softmax}_{y}[f[\boldsymbol{x},\boldsymbol{\phi}]].$$

sigmoid 把任意实数压进 $(0,1)$，softmax 把任意 $K$ 维实向量压到单纯形上；两者都只在把网络的线性输出翻译成合法分布参数，不改变模型本身的表达能力。

!!! abstract "命题 4.1（伯努利似然给出二元交叉熵及其梯度）"
    设 $y_i\in\{0,1}$、$\lambda_i=\mathrm{sig}[f[\boldsymbol{x}_i,\boldsymbol{\phi}]]$。则负对数似然为
    
    $$L[\boldsymbol{\phi}]=\sum_{i=1}^{I}\Big[-(1-y_i)\log(1-\lambda_i)-y_i\log\lambda_i\Big],$$
    
    且单样本损失对网络输出的导数为 $\partial\ell_i/\partial f_i=\lambda_i-y_i$。

??? note "证明"
    **要证**：负对数似然取上式，且 $\partial\ell_i/\partial f_i=\lambda_i-y_i$。
    
    **已知**：伯努利似然 $\Pr(y\mid\lambda)=\lambda^{y}(1-\lambda)^{1-y}$；$\lambda=\mathrm{sig}[f]$ 的导数满足 $\mathrm{sig}'(f)=\lambda(1-\lambda)$；$\log$ 把乘积变成和，乘 $-1$ 不改变极小点。
    
    **第一步（单样本的负对数似然）**：对似然取对数再乘 $-1$，得 $\ell_i=-y_i\log\lambda_i-(1-y_i)\log(1-\lambda_i)$；对 $i$ 求和即得命题中的 $L[\boldsymbol{\phi}]$，故第一部分成立。
    
    **第二步（对 $f_i$ 求导）**：$\lambda_i$ 只通过 $\mathrm{sig}$ 依赖 $f_i$，由链式法则
    
    $$\frac{\partial\ell_i}{\partial f_i}=-\frac{y_i}{\lambda_i}\frac{\partial\lambda_i}{\partial f_i}+\frac{1-y_i}{1-\lambda_i}\frac{\partial\lambda_i}{\partial f_i}.$$
    
    **第三步（代入导数并化简）**：把 $\partial\lambda_i/\partial f_i=\lambda_i(1-\lambda_i)$ 代入，合并两个系数
    
    $$\lambda_i(1-\lambda_i)\Big[\frac{1-y_i}{1-\lambda_i}-\frac{y_i}{\lambda_i}\Big]=\lambda_i(1-y_i)-y_i(1-\lambda_i)=\lambda_i-y_i.$$
    
    **结论**：交叉熵对网络输出的梯度恰为预测概率减标签。预测正确时梯度为零；正样本被低估、或负样本被高估时梯度为正，参数会朝减小损失的方向移动。$\square$

## 5. 拟合模型

训练是迭代的：先用启发式方法给初值，再反复做两件事——算损失对参数的梯度，沿负梯度方向走一小步。

!!! abstract "定义 5.1（梯度下降、小批量 SGD 与动量）"
    **梯度下降**（gradient descent）迭代 $\boldsymbol{\phi}\leftarrow\boldsymbol{\phi}-\alpha\frac{\partial L}{\partial\boldsymbol{\phi}}$，$\alpha>0$ 称为**学习率**（learning rate）。**随机梯度下降**（SGD）每次只取一个小批量 $B_t$：$\boldsymbol{\phi}_{t+1}\leftarrow\boldsymbol{\phi}_t-\alpha\sum_{i\in B_t}\frac{\partial\ell_i}{\partial\boldsymbol{\phi}}$；遍历训练集一次称为一个**轮次**（epoch）。**动量**（momentum）再引入一阶矩
    
    $$\boldsymbol{m}_{t+1}\leftarrow\beta\boldsymbol{m}_t+(1-\beta)\boldsymbol{g}_t,\qquad\boldsymbol{\phi}_{t+1}\leftarrow\boldsymbol{\phi}_t-\alpha\boldsymbol{m}_{t+1},$$
    
    其中 $\boldsymbol{g}_t=\sum_{i\in B_t}\partial\ell_i[\boldsymbol{\phi}_t]/\partial\boldsymbol{\phi}$，$\beta\in[0,1)$。

SGD 的噪声让每一步不再是严格最陡的方向，但平均仍在下降；代价是它通常不会严格收敛，实践中靠学习率随轮次衰减来收尾。

!!! abstract "命题 5.1（动量是梯度的指数加权平均）"
    设 $\boldsymbol{m}_0=\boldsymbol{0}$ 且 $\boldsymbol{m}_{t+1}=\beta\boldsymbol{m}_t+(1-\beta)\boldsymbol{g}_t$，则对一切 $t\ge0$ 有
    
    $$\boldsymbol{m}_{t+1}=(1-\beta)\sum_{s=0}^{t}\beta^{t-s}\boldsymbol{g}_s,\qquad\sum_{s=0}^{t}(1-\beta)\beta^{t-s}=1-\beta^{t+1}.$$

??? note "证明"
    **要证**：一阶递推可以展开成对历史梯度的加权和，且权重之和为 $1-\beta^{t+1}$。
    
    **已知**：$\boldsymbol{m}_0=\boldsymbol{0}$；$\boldsymbol{m}_{t+1}=\beta\boldsymbol{m}_t+(1-\beta)\boldsymbol{g}_t$；等比级数求和公式 $\sum_{u=0}^{t}\beta^{u}=(1-\beta^{t+1})/(1-\beta)$，$\beta\ne1$。
    
    **第一步（展开前两步看模式）**：$\boldsymbol{m}_1=(1-\beta)\boldsymbol{g}_0$，$\boldsymbol{m}_2=\beta(1-\beta)\boldsymbol{g}_0+(1-\beta)\boldsymbol{g}_1$，系数随 $s$ 逆序按 $\beta$ 的幂衰减。
    
    **第二步（归纳）**：设 $\boldsymbol{m}_{t}=(1-\beta)\sum_{s=0}^{t-1}\beta^{t-1-s}\boldsymbol{g}_s$，代入递推并用 $\beta\cdot\beta^{t-1-s}=\beta^{t-s}$，
    
    $$\boldsymbol{m}_{t+1}=\beta(1-\beta)\sum_{s=0}^{t-1}\beta^{t-1-s}\boldsymbol{g}_s+(1-\beta)\boldsymbol{g}_t=(1-\beta)\sum_{s=0}^{t}\beta^{t-s}\boldsymbol{g}_s.$$
    
    **第三步（权重和）**：把 $\sum_{s=0}^{t}\beta^{t-s}$ 换成下标 $u=t-s$，得到 $\sum_{u=0}^{t}\beta^{u}=(1-\beta^{t+1})/(1-\beta)$，乘 $1-\beta$ 即得 $1-\beta^{t+1}$。
    
    **结论**：动量是全部历史梯度的指数加权平均；方向一致的若干步叠加成更大的有效步长，方向反复变化的步相互抵消，轨迹因此更平滑，峡谷里的振荡被压下去。$\square$

Adam 在动量上再补两件事：对梯度平方也做指数加权平均得到二阶矩 $\boldsymbol{v}_t$，再把梯度逐坐标除以 $\sqrt{\boldsymbol{v}_t}$，于是每个坐标的有效步长都由学习率直接控制；又因初始几阶历史被零初始化压小，还要除以 $1-\beta^{t+1}$ 与 $1-\gamma^{t+1}$ 做偏差修正，最后更新 $\boldsymbol{\phi}_{t+1}=\boldsymbol{\phi}_t-\alpha\tilde{\boldsymbol{m}}_{t+1}/(\sqrt{\tilde{\boldsymbol{v}}_{t+1}}+\epsilon)$。

## 6. 梯度与初始化

反向传播有两条观察作支撑：每个权重乘的是源单元的激活值，所以激活要先存下来；改动一个参数的影响会沿后续层逐级传递，所以「损失对某层的导数」算一次就能被更早层的所有参数复用。二者合起来给出一次前向加一次反向的代价约为一次前向的常数倍。

!!! abstract "定义 6.1（前向与反向传播）"
    对第 3 节的网络，**前向传播**（forward pass）按层计算并缓存所有预激活与激活 $\boldsymbol{h}_k$；**反向传播**（backpropagation）从损失出发，按链式法则自 $\boldsymbol{h}_K$ 向 $\boldsymbol{h}_1$ 逐层回传损失对该层的导数，从而得到每个 $\boldsymbol{\Omega}_k$ 与 $\boldsymbol{\beta}_k$ 的梯度。整个过程复用前向缓存的中间量，额外存储与前向中间量同阶，单步代价与参数个数同阶。

初始化决定训练能否起步。若初始权重的方差过大或过小，前向激活的幅度会逐层指数增长或指数衰减，反向的梯度同样如此——这就是**梯度爆炸**与**梯度消失**。

!!! abstract "命题 6.1（He 初始化保持前向方差）"
    设相邻两层为 $\boldsymbol{h}=a[\boldsymbol{f}]$、$\boldsymbol{f}'=\boldsymbol{\beta}+\boldsymbol{\Omega}\boldsymbol{h}$，$\boldsymbol{f}\in\mathbb{R}^{D_h}$。假设偏置为零、$\Omega_{ij}\sim N(0,\sigma_{\Omega}^2)$ 与 $\boldsymbol{h}$ 的各分量相互独立，且 $\boldsymbol{f}$ 关于零对称。记 $\operatorname{Var}f_j=\sigma_f^2$，则
    
    $$\operatorname{Var}f'_i=\frac{1}{2}D_h\sigma_{\Omega}^2\sigma_f^2.$$
    
    故取 $\sigma_{\Omega}^2=2/D_h$ 时前向方差逐层不变；若还要求反向方差不变，需 $\sigma_{\Omega}^2=2/D_{h'}$，两者不能同时满足时取折中 $4/(D_h+D_{h'})$。

??? note "证明"
    **要证**：在所设假设下 $\operatorname{Var}f'_i=\frac{1}{2}D_h\sigma_{\Omega}^2\sigma_f^2$，并由此读出使前向、反向方差都不变的初始化方差。
    
    **已知**：$\boldsymbol{f}'_i=\beta_i+\sum_j\Omega_{ij}h_j$；$\mathbb{E}\Omega_{ij}=0$、$\operatorname{Var}\Omega_{ij}=\sigma_{\Omega}^2$；各 $\Omega_{ij}$ 相互独立、且与 $\boldsymbol{h}$ 的各分量独立；$\operatorname{Var}z=\mathbb{E}z^2-(\mathbb{E}z)^2$；$\boldsymbol{f}$ 对称分布时 ReLU 截掉负半轴，故 $\mathbb{E}h_j^2=\frac{1}{2}\mathbb{E}f_j^2=\frac{1}{2}\sigma_f^2$（注意 $\mathbb{E}h_j>0$，均值的消失并不依赖它）。
    
    **第一步（均值）**：由权重与激活独立，$\mathbb{E}f'_i=\mathbb{E}\beta_i+\sum_j\mathbb{E}\Omega_{ij}\mathbb{E}h_j=0+\sum_j0\cdot\mathbb{E}h_j=0$；均值归零靠的是 $\mathbb{E}\Omega_{ij}=0$，与 $\mathbb{E}h_j$ 取什么值无关。
    
    **第二步（二阶矩）**：均值既为零，$\operatorname{Var}f'_i=\mathbb{E}[f_i'^2]$；展开平方后交叉项含因子 $\mathbb{E}\Omega_{ij}$ 而消失，只剩
    
    $$\mathbb{E}[f_i'^2]=\sum_j\mathbb{E}[\Omega_{ij}^2]\mathbb{E}[h_j^2]=\sigma_{\Omega}^2\sum_j\mathbb{E}h_j^2.$$
    
    **第三步（代入 ReLU 的半方差）**：$\sum_j\mathbb{E}h_j^2=D_h\sigma_f^2/2$，故 $\operatorname{Var}f'_i=\frac{1}{2}D_h\sigma_{\Omega}^2\sigma_f^2$；令它等于 $\sigma_f^2$ 解得 $\sigma_{\Omega}^2=2/D_h$。
    
    **结论**：前向稳定要求 $\sigma_{\Omega}^2=2/D_h$。反向传播逐层乘 $\boldsymbol{\Omega}^{\mathsf T}$，同型计算给出 $\sigma_{\Omega}^2=2/D_{h'}$；当 $D_h\ne D_{h'}$ 时两个要求冲突，取两者的折中 $4/(D_h+D_{h'})$。$\square$

## 例题

!!! example "例 1.1（用正规方程拟合三个点）"
    给定训练集 $(0,1)$、$(1,3)$、$(2,4)$，用它拟合直线 $f[x,\boldsymbol{\phi}]=\phi_0+\phi_1x$，求最优参数与对应的平方损失。

??? note "解答"
    由命题 1.1，$\bar x=1$、$\bar y=8/3$，分子 $\sum_i(x_i-\bar x)(y_i-\bar y)=(-1)(-5/3)+0+(1)(4/3)=3$，分母 $\sum_i(x_i-\bar x)^2=1+0+1=2$，故
    
    $$\phi_1=\frac{3}{2},\qquad\phi_0=\frac{8}{3}-\frac{3}{2}=\frac{7}{6}.$$
    
    此时预测值为 $7/6$、$8/3$、$25/6$，残差为 $1/6$、$-1/3$、$1/6$，平方损失 $L=1/36+1/9+1/36=1/6\approx0.167$。三个点不共线，损失不为零，这正是「最小」而非「零」的含义。

!!! example "例 3.1（同样的参数预算，深与浅各能做多少区域）"
    取 $D=5$、$K=3$ 的深度网络，与一个参数预算相同的单隐藏层网络，比较两者的线性区域数上限。

??? note "解答"
    深度网络参数数 $3D+1+(K-1)D(D+1)=16+2\cdot30=76$，区域数上限 $(D+1)^K=6^3=216$。单隐藏层网络若也用 $76$ 个参数，由 $3D+1=76$ 得 $D=25$，区域数上限只有 $26$。同样的预算下深度换来 $216/26\approx8.3$ 倍的分片数。

!!! example "例 4.1（softmax 与交叉熵的数值）"
    设三分类网络的输出为 $\boldsymbol{z}=(2,1,0.5)$，真实标签为第 $2$ 类。求各类概率、交叉熵损失与损失对 $\boldsymbol{z}$ 的梯度。

??? note "解答"
    $\exp[2]=7.3891$、$\exp[1]=2.7183$、$\exp[0.5]=1.6487$，分母 $S=11.7561$，故 $\boldsymbol{p}=(0.6285,0.2312,0.1403)$，三项之和为 $1$。损失 $\ell=-\log0.2312\approx1.464$。
    
    由命题 4.1 的多分类版本（$\partial\ell/\partial z_k=p_k-\mathbf{1}\{k=y\}$），梯度为
    
    $$\frac{\partial\ell}{\partial\boldsymbol{z}}=(0.6285,0.2312-1,0.1403)=(0.6285,-0.7688,0.1403).$$
    
    正确类的分量是负的（增大它可降损失），其余两类的分量是正的，且三分量之和为零——这是 softmax 输出的仿射约束在梯度上的体现。

## 习题

1. 设一维浅层网络 $y=\phi_0+\sum_{d=1}^{3}\phi_da[\theta_{d0}+\theta_{d1}x]$。给出一组参数使线性区域恰为 $4$ 个，并说明为什么 $D=3$ 时不可能出现 $5$ 个区域。
2. 证明：对多分类交叉熵 $\ell=-\log\mathrm{softmax}_y[\boldsymbol{z}]$，有 $\partial\ell/\partial z_k=\mathrm{softmax}_k[\boldsymbol{z}]-\mathbf{1}\{k=y\}$。
3. 某两层网络每层的输入维数都是 $D_h=D_{h'}=10$。按命题 6.1 写出 He 初始化的权重方差；若把 ReLU 换成线性激活、仍要求前向方差不变，方差应改成多少？差出的因子 $2$ 从何而来？

??? note "习题答案"
    **1.** 取 $\theta_{d0}=-(d-1)$、$\theta_{d1}=1$、$\phi_d=1$、$\phi_0=0$，折点在 $x=0,1,2$，四段区间 $(-\infty,0)$、$(0,1)$、$(1,2)$、$(2,\infty)$ 的斜率依次为 $0,1,2,3$，故恰有 $4$ 个区域。由命题 2.1，$D=3$ 时折点至多 $3$ 个，区域至多 $D+1=4$ 个，$5$ 个不可能。
    
    **2.** 记 $S=\sum_j\exp[z_j]$，则 $\partial\mathrm{softmax}_k/\partial z_j=\mathrm{softmax}_k(\mathbf{1}\{k=j\}-\mathrm{softmax}_j)$。于是
    
    $$\frac{\partial\ell}{\partial z_k}=-\frac{1}{\mathrm{softmax}_y}\frac{\partial\mathrm{softmax}_y}{\partial z_k}=-(\mathbf{1}\{k=y\}-\mathrm{softmax}_k),$$
    
    即 $\partial\ell/\partial z_k=\mathrm{softmax}_k[\boldsymbol{z}]-\mathbf{1}\{k=y\}$，与例 4.1 的数值一致。
    
    **3.** $D_h=10$ 时 $\sigma_{\Omega}^2=2/D_h=0.2$，即权重标准差 $\sqrt{0.2}\approx0.447$。换成线性激活后 $\mathbb{E}h_j^2=\sigma_f^2$，方差传播式为 $\operatorname{Var}f'_i=D_h\sigma_{\Omega}^2\sigma_f^2$，保持不变要求 $\sigma_{\Omega}^2=1/D_h=0.1$。因子 $2$ 来自 ReLU 截掉负半轴，使 $\mathbb{E}h_j^2$ 只有 $\sigma_f^2$ 的一半。

## 相关页面

- [机器学习与最优化](../opt/intro.md)：经验风险最小化、凸性与最优性条件的一般框架。
- [梯度下降法](../opt/gradient-descent.md)：第 5 节的迭代格式在凸光滑情形下的收敛率与线搜索。
- [随机优化算法](../opt/sgd.md)：小批量、动量与自适应步长的系统讨论。
- [向量范数与矩阵范数](../math/numerical-linear-algebra/norms.md)：矩阵记法与矩阵范数的数值背景。
- [概率基础](../math/probability/basics.md)：高斯分布、伯努利分布与对数似然。
- [生成模型与扩散（Prince）](prince-generative.md)：本页的似然、KL 与采样语言在生成模型中的用法。
- [机器学习与深度学习](index.md)：本区八页的总览与阅读顺序。

## 教材出处

教材：*Understanding Deep Learning*（Simon J. D. Prince，MIT Press 2023，作者版 PDF），第 2–7 章，PDF p.31–131。

扫描件分段与页码：第 2 章监督学习 p.31–38、第 3 章浅层神经网络 p.39–54、第 4 章深层神经网络 p.55–69、第 5 章损失函数 p.70–90、第 6 章拟合模型 p.91–109、第 7 章梯度与初始化 p.110–131（即 _src/new/prince 下的 ch04–ch09）。
