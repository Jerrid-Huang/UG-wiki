# 深度神经网络

单层线性模型把输入到输出的映射限制在一个固定基函数张成的空间里；深度网络让基函数本身带参数：每层先做仿射变换，再过非线性激活，复合若干层得到高度灵活的参数化映射。本页按「结构—损失—梯度—优化—正则」的顺序，把训练一个深度网络所需的部件串起来，结论落在损失选择、反向传播、步长与正则化四个训练动作上。

!!! tip "前置与后续"
    前置：线性模型与最小二乘、链式法则与矩阵求导，见[概率分布与推断](bishop-probabilistic.md) 与[机器学习与最优化](../../math/opt/intro.md)；本区索引见[机器学习](index.md)。
    后续：[随机优化算法](../../math/opt/sgd.md)把第 4 节的小批量、动量与自适应步长系统展开；[生成模型](bishop-generative.md)把这里的前馈网络换成编码器—解码器与扩散网络。

## 1. 多层网络与表示

一个两层网络已经能逼近很广的函数类：隐层把输入映射到一组学出来的基函数，输出层在这些基函数上做线性组合。把这种复合继续叠深，就得到逐层抽象表示的深度网络。

!!! abstract "定义 1.1（多层前馈网络）"
    设输入 $\boldsymbol{x}\in\mathbb{R}^{D}$，网络共 $K$ 层；第 $l$ 层宽度为 $M_l$（$M_0=D$，$M_K$ 为输出维数）、参数矩阵 $\boldsymbol{W}^{(l)}\in\mathbb{R}^{M_l\times M_{l-1}}$、偏置 $\boldsymbol{b}^{(l)}\in\mathbb{R}^{M_l}$，激活函数 $h^{(l)}$ 逐元素作用。**多层前馈网络**递归定义为

    $$\boldsymbol{a}^{(l)}=\boldsymbol{W}^{(l)}\boldsymbol{z}^{(l-1)}+\boldsymbol{b}^{(l)},\qquad \boldsymbol{z}^{(l)}=h^{(l)}(\boldsymbol{a}^{(l)}),\qquad \boldsymbol{z}^{(0)}=\boldsymbol{x},\quad \boldsymbol{z}^{(K)}=\boldsymbol{y}.$$

    两层情形写开就是 $a_j=\sum_i w_{ji}x_i+w_{j0}$、$z_j=h(a_j)$、$y_k=\sum_j w_{kj}z_j+w_{k0}$；$a_j$ 称为**预激活**，$z_j$ 称为**隐单元**，$w_{ji}$ 为**权重**、$w_{j0}$ 为**偏置**。总参数量为 $\sum_{l=1}^{K}(M_{l-1}+1)M_l$。

宽度 $M_l$ 决定每层基函数的个数，深度 $K$ 决定复合的次数；参数量随宽度平方增长、随深度线性增长，所以加宽通常比加深更贵。

!!! abstract "定义 1.2（常用隐层激活函数）"
    常用的逐元素激活函数包括 logistic sigmoid $\sigma(a)=\frac{1}{1+e^{-a}}$、双曲正切 $\tanh(a)=\frac{e^{a}-e^{-a}}{e^{a}+e^{-a}}$、softplus $\ln(1+e^{a})$、修正线性单元（rectified linear unit，ReLU）$\max(0,a)$ 与带泄漏的 ReLU（leaky ReLU）$\max(0,a)+\alpha\min(0,a)$（$0<\alpha<1$）。sigmoid、$\tanh$、softplus 处处可导；ReLU 与 leaky ReLU 在 $a=0$ 处不可导，工程上取次梯度 $0$ 或 $\alpha$；ReLU 的导数在 $a>0$ 时为 $1$、$a<0$ 时为 $0$。

没有非线性激活时，多层复合仍是一次仿射变换，深度会失去意义；ReLU 在负半轴的零斜率则是「死亡 ReLU」的来源。

!!! abstract "命题 1.1（权重空间的对称性）"
    一个两层、隐单元为 $\tanh$、层间全连接的网络，若隐单元个数为 $M$，则对映射函数而言，权重空间至少有 $M!\,2^{M}$ 个等价的参数配置；多层网络的总对称因子是各隐层因子的乘积。

??? note "证明"
    **要证**：对每个隐单元可独立做「符号翻转」与「重新编号」，二者都不改变网络的输入—输出映射，且合计给出 $M!\,2^{M}$ 个配置。

    **已知**：$\tanh$ 是奇函数，$\tanh(-a)=-\tanh(a)$；隐单元 $j$ 的预激活为 $a_j=\sum_iw_{ji}x_i+w_{j0}$，输出为 $z_j=\tanh(a_j)$，它对输出的贡献是 $\sum_kw_{kj}z_j$。

    **第一步（符号翻转）**：把送入单元 $j$ 的全部权重与偏置取负，则 $a_j\mapsto-a_j$、$z_j\mapsto-z_j$；再把从单元 $j$ 送出的全部权重取负，贡献 $w_{kj}z_j$ 不变。每个隐单元独立二选一，共 $2^{M}$ 种。

    **第二步（重新编号）**：同时交换两个隐单元的全部输入权重、偏置与输出权重，只是把求和中的两项互换，映射不变；$M$ 个单元的全排列共 $M!$ 种。

    **第三步（独立性）**：两种变换作用于不同的权重集合，可任意复合，故至少得到 $M!\,2^{M}$ 个不同配置；除偶然的参数巧合外，这些就是全部对称性。

    **结论**：同一映射至少有 $M!\,2^{M}$ 个等价权重向量，故损失曲面上的极小点成族出现；多层情形把每层的因子乘起来。$\square$

对称性的实践含义是：优化算法停在哪一个等价极小点并不重要，重要的是这些点给出同一个函数。它也解释了为什么初始化必须打破对称——若同一层的所有单元取相同初值，它们会永远同步更新，等价于只有一个单元。

## 2. 损失函数

损失函数由输出变量的条件分布决定：假设 $t\mid\boldsymbol{x}$ 服从什么分布，取负对数似然就得到什么损失。本页所有损失对 $N$ 个样本取平均，单样本损失记 $l_n$，样本下标 $n=1,\dots,N$。

!!! abstract "定义 2.1（输出单元与匹配的损失函数）"
    设 $C$ 为类别数，三种标准配对为：

    - **回归**：输出取恒等 $y_k=a_k$，损失 $L(\boldsymbol{w})=\frac{1}{2N}\sum_{n=1}^{N}\|\boldsymbol{y}(\boldsymbol{x}_n,\boldsymbol{w})-\boldsymbol{t}_n\|_2^2$；
    - **二分类**：输出取 sigmoid $y=\sigma(a)$，损失 $L(\boldsymbol{w})=-\frac{1}{N}\sum_{n=1}^{N}\big[t_n\ln y_n+(1-t_n)\ln(1-y_n)\big]$；
    - **多分类**：输出取 softmax $y_k=e^{a_k}/\sum_j e^{a_j}$，损失 $L(\boldsymbol{w})=-\frac{1}{N}\sum_{n=1}^{N}\sum_{k=1}^{C}t_{nk}\ln y_k(\boldsymbol{x}_n,\boldsymbol{w})$。

    回归行是高斯负对数似然去掉常数，后两行分别是 Bernoulli 与多项分布的负对数似然；这种「输出激活 + 损失」的配对称为**典范链接**（canonical link）。

输出激活决定预测的尺度，损失决定梯度的形状；下面两条命题给出分类情形共同的 $\boldsymbol{y}-\boldsymbol{t}$ 形式。

!!! abstract "命题 2.1（二分类交叉熵的梯度）"
    设 $y=\sigma(a)$、$t\in\{0,1\}$，单样本损失 $l=-[t\ln y+(1-t)\ln(1-y)]$，则

    $$\frac{\partial l}{\partial a}=y-t.$$

??? note "证明"
    **要证**：$\partial l/\partial a=y-t$。

    **已知**：$y=\sigma(a)$、$\sigma'(a)=\sigma(a)\big(1-\sigma(a)\big)=y(1-y)$；$l=-t\ln y-(1-t)\ln(1-y)$。

    **第一步（对 $y$ 求导）**：$\frac{\partial l}{\partial y}=-\frac{t}{y}+\frac{1-t}{1-y}=\frac{y-t}{y(1-y)}$。

    **第二步（链式法则）**：$\frac{\partial l}{\partial a}=\frac{\partial l}{\partial y}\cdot\frac{\mathrm{d}y}{\mathrm{d}a}=\frac{y-t}{y(1-y)}\cdot y(1-y)=y-t$。

    **结论**：交叉熵与 sigmoid 配对时，对预激活的梯度就是「预测减标签」，与平方损失对线性输出的梯度同形。$\square$

交叉熵与 sigmoid 配对时 $\sigma'$ 在求导中约掉，饱和区的步子不会被它压小，这是二分类默认用这一配对的原因。

!!! abstract "命题 2.2（softmax 交叉熵的梯度）"
    设 $\boldsymbol{y}=\mathrm{softmax}(\boldsymbol{a})$、$\boldsymbol{t}$ 为 one-hot 标签，$l=-\sum_k t_k\ln y_k$，则

    $$\frac{\partial l}{\partial a_k}=y_k-t_k.$$

??? note "证明"
    **要证**：$\partial l/\partial a_k=y_k-t_k$ 对每个 $k$ 成立。

    **已知**：$y_k=e^{a_k}/Z$、$Z=\sum_j e^{a_j}$，故 $\ln y_k=a_k-\ln Z$；$\sum_k t_k=1$。

    **第一步（把对数拆开）**：$l=-\sum_k t_k(a_k-\ln Z)=-\sum_k t_ka_k+\ln Z$，因为 $\sum_k t_k=1$。

    **第二步（求导）**：$\frac{\partial l}{\partial a_k}=-t_k+\frac{\partial\ln Z}{\partial a_k}=-t_k+\frac{e^{a_k}}{Z}=-t_k+y_k$。

    **结论**：softmax 与交叉熵配对时同样得到 $\boldsymbol{y}-\boldsymbol{t}$；由于 $\sum_k(y_k-t_k)=0$，给所有 logits 加同一常数不改变梯度。$\square$

这个「预测减标签」的形式不是巧合：它来自指数族与典范链接的一般构造，也是交叉熵比平方损失更适合分类的原因——梯度不会因为 sigmoid 饱和而消失。

## 3. 反向传播

反向传播不是新算法，而是链式法则在计算图上的系统化：前向传播算出各单元激活并缓存，反向按相反顺序把误差信号从输出传回输入，每个权重只做一次乘法就能得到梯度。它的代价与前向传播同阶，因此是训练深网可行的前提。

!!! abstract "定理 3.1（反向传播公式）"
    设前馈网络由 $a_j=\sum_iw_{ji}z_i+b_j$、$z_j=h(a_j)$ 组成，$l_n$ 是第 $n$ 个样本的损失。记 $\delta_j=\partial l_n/\partial a_j$，则

    $$\delta_j=h'(a_j)\sum_{k}w_{kj}\delta_k\quad(\text{隐单元}),\qquad \frac{\partial l_n}{\partial w_{ji}}=\delta_jz_i,\qquad \frac{\partial l_n}{\partial b_j}=\delta_j,$$

    其中对输出单元直接取 $\delta_k=\partial l_n/\partial a_k$（在典范链接下就是 $y_k-t_k$），求和跑遍所有接收 $j$ 输出的单元 $k$。

??? note "证明"
    **要证**：$\partial l_n/\partial w_{ji}=\delta_jz_i$、$\partial l_n/\partial b_j=\delta_j$，且隐单元的 $\delta_j$ 满足 $\delta_j=h'(a_j)\sum_kw_{kj}\delta_k$。

    **已知**：$a_j=\sum_iw_{ji}z_i+b_j$ 与 $z_j=h(a_j)$；链式法则 $\frac{\partial l_n}{\partial w_{ji}}=\frac{\partial l_n}{\partial a_j}\frac{\partial a_j}{\partial w_{ji}}$；$\delta_j$ 的定义。

    **第一步（权重与偏置的局部梯度）**：$\frac{\partial a_j}{\partial w_{ji}}=z_i$、$\frac{\partial a_j}{\partial b_j}=1$，故 $\frac{\partial l_n}{\partial w_{ji}}=\delta_jz_i$、$\frac{\partial l_n}{\partial b_j}=\delta_j$。

    **第二步（把 $\delta_j$ 展开）**：$a_j$ 只通过它送出的那些单元 $k$ 影响 $l_n$，而 $a_k$ 又只通过 $z_j$ 依赖 $a_j$，故

    $$\delta_j=\sum_k\frac{\partial l_n}{\partial a_k}\frac{\partial a_k}{\partial a_j}=\sum_k\delta_k\frac{\partial a_k}{\partial z_j}\frac{\partial z_j}{\partial a_j}=\sum_k\delta_k\,w_{kj}\,h'(a_j).$$

    **第三步（顺序）**：输出单元的 $\delta_k$ 由损失对输出预激活的导数给出，上式对隐单元从后往前递推，故一次反向遍历即可算出全部 $\delta_j$，再与缓存的前向激活 $z_i$ 相乘得到所有权重偏导。

    **结论**：反向传播以一次前向、一次反向的代价给出全部梯度，每层只需矩阵转置乘法。$\square$

复杂度值得单独说：设总参数数为 $P$，一次前向是 $O(P)$，反向也是 $O(P)$，故全部梯度约为前向的常数倍（实践约 2–3 倍）；有限差分要对每个参数扰动一次，代价 $O(P^2)$。自动微分的前向模式一次传播一列雅可比、需与输入维数相同的次数，反向模式一次传播一行、需与输出维数相同的次数；训练时损失是标量，反向模式一次即可。

## 4. 优化

深度网络的损失是非凸、高维、数据量大的（凸情形由[凸函数](../../math/opt/convex-functions.md)保证全局最优，深度网络没有这一保证），二阶方法通常不可行，实际训练靠一阶随机方法。核心问题不是「如何精确走到全局最优」，而是「如何用便宜的噪声梯度稳定地下降」。

!!! abstract "定义 4.1（随机梯度下降与小批量）"
    设平均损失 $L(\boldsymbol{w})=\frac1N\sum_{n=1}^{N}l_n(\boldsymbol{w})$。**随机梯度下降**（stochastic gradient descent，SGD）每次取一个样本 $n$ 更新

    $$\boldsymbol{w}^{(\tau)}=\boldsymbol{w}^{(\tau-1)}-\eta\nabla l_n(\boldsymbol{w}^{(\tau-1)}),$$

    其中 $\eta>0$ 为**学习率**；每次用 $B$ 个样本的平均梯度代替单样本，称为**小批量**（mini-batch），遍历一遍训练集称为一个 **epoch**（轮）。

小批量平均 $B$ 个样本的梯度，方差约降为单样本的 $1/B$，每步计算量却升为 $B$ 倍；$B$ 是方差与吞吐的折中。

!!! abstract "定理 4.1（SGD 的梯度是无偏的）"
    设样本编号 $n$ 从 $\{1,\dots,N\}$ 中均匀抽取，则

    $$\mathbb{E}\big[\nabla l_n(\boldsymbol{w})\big]=\nabla L(\boldsymbol{w}),$$

    即 SGD 的单步更新在期望上等于全批量梯度下降的一步。

??? note "证明"
    **要证**：$\mathbb{E}[\nabla l_n(\boldsymbol{w})]=\nabla L(\boldsymbol{w})$。

    **已知**：$L(\boldsymbol{w})=\frac1N\sum_{n=1}^{N}l_n(\boldsymbol{w})$；$n$ 均匀抽取，即 $\Pr(n)=1/N$。

    **第一步（按定义写期望）**：$\mathbb{E}[\nabla l_n]=\sum_{n=1}^{N}\Pr(n)\nabla l_n=\frac1N\sum_{n=1}^{N}\nabla l_n$。

    **第二步（与全梯度比较）**：由平均损失的定义 $\nabla L=\frac1N\sum_{n=1}^{N}\nabla l_n$，故 $\mathbb{E}[\nabla l_n]=\nabla L$；SGD 的一步在期望上就是全批量梯度下降的一步。

    **结论**：SGD 引入的只是方差，不是偏差；小批量越大方差越小，但代价是每步更贵。$\square$

无偏性只保证方向正确；单步方差由样本数与批量大小控制，下面的动量与自适应方法都在处理方差与曲率。

!!! abstract "命题 4.1（动量放大有效学习率）"
    设动量更新

    $$\Delta\boldsymbol{w}^{(\tau)}=-\eta\nabla L(\boldsymbol{w}^{(\tau-1)})+\mu\Delta\boldsymbol{w}^{(\tau-1)},\qquad 0\le\mu<1,$$

    且 $\boldsymbol{w}^{(\tau)}=\boldsymbol{w}^{(\tau-1)}+\Delta\boldsymbol{w}^{(\tau)}$。若梯度在若干步内近似不变，记 $\boldsymbol{g}=\nabla L$，则稳态更新为

    $$\Delta\boldsymbol{w}=-\frac{\eta}{1-\mu}\boldsymbol{g},$$

    即有效学习率从 $\eta$ 放大到 $\eta/(1-\mu)$。

??? note "推导"
    **目标**：在梯度恒定的假设下求动量递推的稳态解。

    **已知**：递推 $\Delta\boldsymbol{w}^{(\tau)}=-\eta\boldsymbol{g}+\mu\Delta\boldsymbol{w}^{(\tau-1)}$，$\boldsymbol{g}=\nabla L$ 为常数。

    **第一步（展开递推）**：把 $\Delta\boldsymbol{w}^{(\tau-1)}$ 反复代入，得 $\Delta\boldsymbol{w}^{(\tau)}=-\eta\boldsymbol{g}(1+\mu+\mu^2+\dots+\mu^{\tau-1})$。

    **第二步（求和）**：$0\le\mu<1$ 时几何级数收敛，$\sum_{j=0}^{\infty}\mu^j=\frac{1}{1-\mu}$，故稳态为 $\Delta\boldsymbol{w}=-\frac{\eta}{1-\mu}\boldsymbol{g}$。

    **结论**：动量把有效学习率放大 $1/(1-\mu)$ 倍，常用 $\mu=0.9$ 相当于把步长放大约 $10$ 倍；在高曲率方向梯度反复变号，动量项相互抵消，故不会同比放大振荡。$\square$

确定性全批量版本及其步长条件见[梯度下降法](../../math/opt/gradient-descent.md)，非凸条件下只能保证收敛到稳定点的讨论见[最优性条件](../../math/opt/optimality.md)。

Adam 在 SGD 上对每个参数累积梯度的一阶矩与二阶矩并做偏差修正，更新约为 $w_i\leftarrow w_i-\eta\hat{s}_i/(\sqrt{\hat{r}_i}+10^{-8})$，其中 $\hat{s}_i,\hat{r}_i$ 是梯度与梯度平方的指数滑动平均；它按参数各自的历史尺度缩放步长，因而对学习率不那么敏感。初始化方面，零初始化会让同层单元永远同步，故必须随机初始化；He 初始化取标准差 $\sqrt{2/d_{\mathrm{in}}}$（$d_{\mathrm{in}}$ 为输入连接数），使 ReLU 网络的预激活方差逐层大致不变。

## 5. 正则化与泛化

训练误差低不等于泛化好：模型容量相对数据量过大时，网络会记住噪声。正则化就是把自己的先验写进目标函数或训练过程，用一点训练误差换取更稳定的预测。

!!! abstract "定义 5.1（正则化与权重衰减）"
    在平均损失上加惩罚项，得到

    $$\widetilde{L}(\boldsymbol{w})=L(\boldsymbol{w})+\lambda\,\Omega(\boldsymbol{w}),$$

    其中 $\lambda\ge0$ 为**正则化系数**，$\Omega$ 为**正则项**。取 $\Omega(\boldsymbol{w})=\frac12\|\boldsymbol{w}\|_2^2$ 称为**权重衰减**（weight decay），其梯度为 $\nabla L+\lambda\boldsymbol{w}$；它等价于零均值高斯先验下的最大后验估计（maximum a posteriori，MAP，见[概率分布与推断](bishop-probabilistic.md) 的定理 4.1）。

权重衰减把不重要的参数压向零，$\lambda$ 越大先验越强、有效参数数越少；它与其他正则项共用同一个加法框架。

!!! abstract "命题 5.1（模型平均降低方差）"
    设 $M$ 个模型 $y_m(\boldsymbol{x})=f(\boldsymbol{x})+\epsilon_m(\boldsymbol{x})$ 共享真实函数 $f$，误差满足 $\mathbb{E}[\epsilon_m]=0$，且 $m\ne l$ 时 $\mathbb{E}[\epsilon_m\epsilon_l]=0$。记 $R_{\mathrm{AV}}=\frac1M\sum_m\mathbb{E}[\epsilon_m^2]$，则平均预测 $y_{\mathrm{COM}}=\frac1M\sum_my_m$ 的期望平方误差为

    $$R_{\mathrm{COM}}=\frac1M R_{\mathrm{AV}}.$$

??? note "证明"
    **要证**：$\mathbb{E}\big[\big(\frac1M\sum_m\epsilon_m\big)^2\big]=\frac1M R_{\mathrm{AV}}$。

    **已知**：$\mathbb{E}[\epsilon_m]=0$、$\mathbb{E}[\epsilon_m\epsilon_l]=0$（$m\ne l$），$R_{\mathrm{AV}}=\frac1M\sum_m\mathbb{E}[\epsilon_m^2]$。

    **第一步（展开平方）**：$\big(\frac1M\sum_m\epsilon_m\big)^2=\frac{1}{M^2}\sum_m\epsilon_m^2+\frac{1}{M^2}\sum_{m\ne l}\epsilon_m\epsilon_l$。

    **第二步（取期望）**：交叉项的期望为零，只剩 $\frac{1}{M^2}\sum_m\mathbb{E}[\epsilon_m^2]=\frac1M\cdot\frac1M\sum_m\mathbb{E}[\epsilon_m^2]=\frac1M R_{\mathrm{AV}}$。

    **结论**：误差不相关时，平均 $M$ 个模型把方差降为 $1/M$；实际中误差高度相关，降幅更小，但平均预测的误差不会超过成员的平均误差。$\square$

这一条给出集成、丢弃法（dropout）与权重平均的共同理由：它们都在制造多个有差异的模型再做平均。权重衰减从另一侧控制容量：它把不重要的参数压向零，有效参数数随 $\lambda$ 增大而减少。早停（early stopping）与权重衰减有定量对应：在二次误差面附近，停止时的 $\tau\eta$ 起 $1/\lambda$ 的作用，故训练到验证误差最低点再停，等价于一种隐式正则。

偏差—方差分解（[概率分布与推断](bishop-probabilistic.md) 的定理 6.1）说明容量选择的两难：容量小偏差大，容量大方差大。现代深度网络还表现出**双下降**（double descent）：参数数超过样本数后，测试误差先升后降，因为过参数化网络在插值解中偏向范数小的那一个，隐式正则重新起作用。这提醒我们，参数数本身不是过拟合的充分判据，优化算法的归纳偏置同样关键。

## 例题

!!! example "例 2.1（数值：softmax 交叉熵）"
    某三分类样本的 logits 为 $\boldsymbol{a}=(1,2,0)^{\top}$，真实类别为第 $2$ 类（$\boldsymbol{t}=(0,1,0)^{\top}$）。求预测分布、损失与对 logits 的梯度。

??? note "解答"
    **求解**：$\boldsymbol{y}$、$l$ 与 $\partial l/\partial\boldsymbol{a}$。

    $Z=e^{1}+e^{2}+e^{0}=2.7183+7.3891+1=11.1073$，故

    $$\boldsymbol{y}=\frac{1}{Z}(e, e^{2}, 1)^{\top}\approx(0.2447,\,0.6652,\,0.0900)^{\top}.$$

    损失 $l=-\ln y_2=-\ln0.6652\approx0.4076$。由命题 2.2，梯度 $\boldsymbol{y}-\boldsymbol{t}\approx(-0.2447,\,-0.3348,\,0.0900)^{\top}$，三个分量之和为零。

    若把 $\boldsymbol{a}$ 整体加 $10$，$\boldsymbol{y}$、$l$ 与梯度都不变——softmax 只依赖 logits 的差。

!!! example "例 3.1（手算：前向与反向传播）"
    取 $\boldsymbol{x}=(1,2)^{\top}$、目标 $t=1$，网络为 $\boldsymbol{W}^{(1)}=\begin{pmatrix}1&-1\\0.5&0.5\end{pmatrix}$、$\boldsymbol{b}^{(1)}=(0,1)^{\top}$、$\boldsymbol{W}^{(2)}=(1,-2)$、$b^{(2)}=0.5$，隐层用 ReLU，输出线性，损失 $l=\frac12(y-t)^2$。求全部梯度。

??? note "解答"
    **求解**：第一层权重与偏置的梯度、输出层权重与偏置的梯度。

    **前向**：$a_1=1\cdot1-1\cdot2+0=-1$，故 $z_1=0$；$a_2=0.5\cdot1+0.5\cdot2+1=2.5$，故 $z_2=2.5$；$y=1\cdot0-2\cdot2.5+0.5=-4.5$，$l=\frac12(-5.5)^2=15.125$。

    **输出层**：$\delta^{(2)}=y-t=-5.5$，故 $\partial l/\partial w^{(2)}_{1}=\delta^{(2)} z_1=0$、$\partial l/\partial w^{(2)}_{2}=\delta^{(2)} z_2=-13.75$、$\partial l/\partial b^{(2)}=-5.5$。

    **隐层**：$\delta_1=h'(a_1)\,w^{(2)}_1\delta^{(2)}=0$（ReLU 在 $a_1<0$ 处导数为 $0$），$\delta_2=h'(a_2)\,w^{(2)}_2\delta^{(2)}=1\cdot(-2)\cdot(-5.5)=11$。于是 $\partial l/\partial\boldsymbol{w}^{(1)}_{1}=(0,0)$、$\partial l/\partial\boldsymbol{w}^{(1)}_{2}=(11,22)$、$\partial l/\partial\boldsymbol{b}^{(1)}=(0,11)$。

    第一个隐单元在该样本上收不到误差信号；若在整个训练集上都如此，它就是「死亡 ReLU」，只能靠偏置或后续输入把它推到正半轴来恢复。

## 习题

1. 一个两层网络有 $M=3$ 个 $\tanh$ 隐单元。写出其权重空间对称因子并算出数值；说明为什么这不会妨碍训练，却会让「比较两个训练好的网络是否相同」变得复杂。

2. 单输入、单隐单元、单输出的网络取 $w_1=0.5$、$b_1=0$、$w_2=1$、$b_2=0$，隐层 sigmoid、输出线性、$x=1$、$t=1$，损失为平方损失。求 $y$、$l$ 与四个参数的梯度；若把输出层也换成 sigmoid，梯度会多出哪个因子，饱和时会发生什么？

??? note "习题答案"
    **1.** 对称因子 $M!\,2^{M}=6\cdot8=48$。训练只会停在其中一个等价点，映射相同，故不影响预测；但两个网络的权重向量可能完全不同却表示同一函数，比较参数或做权重平均时要先对齐隐单元。

    **2.** $a_1=0.5$、$z=\sigma(0.5)\approx0.6225$、$y=z$、$l=\frac12(0.6225-1)^2\approx0.0712$。$\delta_{\mathrm{out}}=y-t=-0.3775$，$\delta_{\mathrm{hid}}=\sigma'(0.5)\cdot1\cdot\delta_{\mathrm{out}}=0.6225\cdot0.3775\cdot(-0.3775)\approx-0.0887$。故 $\partial l/\partial w_1=-0.0887$、$\partial l/\partial b_1=-0.0887$、$\partial l/\partial w_2=\delta_{\mathrm{out}}z\approx-0.2350$、$\partial l/\partial b_2=-0.3775$。若输出层也用 sigmoid，$\partial l/\partial a_2=(y-t)y(1-y)$，多出 $y(1-y)$ 因子；$y$ 接近 $0$ 或 $1$ 时该因子趋零，梯度饱和消失，这正是交叉熵与 sigmoid 配对（命题 2.1）所消除的。

## 相关页面

- 本区：[机器学习](index.md)：本区 18 页的索引与四条阅读线。
- 先修：[概率分布与推断](bishop-probabilistic.md)：第 2 节的损失即负对数似然，第 5 节权重衰减对应其定理 4.1 的高斯先验 MAP。
- 后续：[随机优化算法](../../math/opt/sgd.md)：第 4 节小批量与动量的系统展开。
