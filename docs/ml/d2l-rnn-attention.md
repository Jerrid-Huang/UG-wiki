# 循环网络与注意力

序列预测的核心矛盾是：历史应当存成什么。循环网络把全部前缀压进一个固定尺寸的状态向量，注意力则保留每个位置的表示、在当前预测需要时按相似度检索。本页先给出循环层的定义与时间反向传播（BPTT）的雅可比乘积，说明梯度为何随序列长度指数消失或爆炸、梯度裁剪如何控制它；随后引入缩放点积注意力、掩码、自注意力与多头注意力，并说明 Transformer 为何能用一次并行查找取代逐词递推。

!!! tip "前置与后续"
    前置：多层感知机与反向传播（[线性网络与多层感知机](d2l-linear-mlp.md)）、softmax 与交叉熵、矩阵乘法的结合律；线性代数背景见[线性代数](../math/linear-algebra/index.md)。后续阅读：[卷积神经网络](d2l-cnn.md)、[深度神经网络](bishop-deep.md)；优化算法见[随机梯度下降](../opt/sgd.md)，序列的概率模型见[马尔可夫链](../math/probability/markov-chain.md)。

## 1. 带隐藏状态的循环神经网络

!!! abstract "定义 1.1（循环神经网络层）"
    设小批量输入序列为 $X_t\in\mathbb{R}^{b\times d}$（$b$ 是批量大小，$t=1,\dots,T$），隐藏大小为 $h$，输出维数为 $q$。循环神经网络层的参数是 $W_{xh}\in\mathbb{R}^{d\times h}$、$W_{hh}\in\mathbb{R}^{h\times h}$、$b_h\in\mathbb{R}^{1\times h}$ 与输出投影 $W_{hq}\in\mathbb{R}^{h\times q}$、$b_q\in\mathbb{R}^{1\times q}$。取初始状态 $H_0=\boldsymbol{0}$，按

    $$H_t=\phi\left(X_tW_{xh}+H_{t-1}W_{hh}+b_h\right),\qquad O_t=H_tW_{hq}+b_q$$

    递推，其中 $\phi$ 是逐元素激活函数（通常取 $\tanh$）。

式中的两个矩阵乘法等价于把输入与上一状态横向连结、把权重纵向堆叠的单次乘积：

$$[X_t,H_{t-1}]\begin{bmatrix}W_{xh}\\W_{hh}\end{bmatrix}=X_tW_{xh}+H_{t-1}W_{hh}.$$

框架仍把两项分开保留，因为训练时全部输入 $X_1,\dots,X_T$ 预先已知，可以把 $T$ 步的 $X_tW_{xh}$ 批量提到时间循环之外一次算完。

这五个参数张量在每个时间步被原样复用，因此参数量与序列长度无关：把 $T$ 步展开，得到的正是一个所有层共享同一组权重的 $T$ 层前馈网络。每一步只依赖 $H_{t-1}$ 与 $X_t$，所以每步的内存与计算量恒定——$h=128$ 个 float32 单元的状态只占 512 字节。这种恒定占用同时也是有损瓶颈：前缀里的每个细节都必须挤过这 512 字节，而注意力保留每个历史位置的表示，代价是开销随序列长度增长。

以词表 $|\mathcal{V}|=1027$、嵌入宽度 $d=64$、隐藏大小 $h=128$ 的语言模型为例，参数量集中在与词表等大的嵌入层与输出层，循环层只占约 11%：

| 组件 | 形状 | 参数量 |
| :--- | :--- | ---: |
| 嵌入表 $E$ | $1027\times 64$ | 65,728 |
| 输入权重 $W_{xh}$ | $64\times 128$ | 8,192 |
| 循环权重 $W_{hh}$ | $128\times 128$ | 16,384 |
| 隐藏偏置 $b_h$ | $128$ | 128 |
| 输出权重 $W_{hq}$ | $128\times 1027$ | 131,456 |
| 输出偏置 $b_q$ | $1027$ | 1,027 |
| 总计 | | 222,915 |

训练语言模型时，第 $t$ 步的输入始终是语料中的真实词元，与上一步预测无关，这种训练方式称为**教师强制**（teacher forcing）；生成时每步采样出的词元却要回喂为下一步输入，模型因此暴露在自身误差之下。

!!! abstract "命题 1.1（BPTT 的雅可比乘积）"
    沿用定义 1.1 的记号，记 $A_t=X_tW_{xh}+H_{t-1}W_{hh}+b_h$，$\phi$ 逐元素可微。则对 $t>k$ 有

    $$\frac{\partial H_t}{\partial H_k}=\prod_{j=t}^{k+1}\operatorname{diag}\bigl(\phi'(A_j)\bigr)\,W_{hh},$$

    乘积按 $j=t,t-1,\dots,k+1$ 的次序自左向右排列。

    特别地，当 $\phi=\tanh$ 时 $\lVert\partial H_t/\partial H_k\rVert_2\le\lVert W_{hh}\rVert_2^{\,t-k}$。

??? note "证明"
    **要证**：对 $t>k$，$H_t$ 关于 $H_k$ 的雅可比等于 $t-k$ 个 $\operatorname{diag}(\phi'(A_j))W_{hh}$（$j=t,t-1,\dots,k+1$，自左向右）的连乘，并有范数上界 $\lVert W_{hh}\rVert_2^{\,t-k}$。
    **已知**：$H_j=\phi(A_j)$ 逐元素作用，$A_j=X_jW_{xh}+H_{j-1}W_{hh}+b_h$ 关于 $H_{j-1}$ 线性，$\tanh'(x)=1-\tanh^2x\in(0,1]$。
    **第一步**：对单个时间步用链式法则。$\partial H_j/\partial A_j=\operatorname{diag}(\phi'(A_j))$，$\partial A_j/\partial H_{j-1}=W_{hh}$，故

    $$\frac{\partial H_j}{\partial H_{j-1}}=\operatorname{diag}\bigl(\phi'(A_j)\bigr)W_{hh}.$$

    **第二步**：对 $j=t,t-1,\dots,k+1$ 依次左乘。$H_t$ 经由 $H_{t-1}$ 唯一依赖 $H_k$，矩阵链式法则不要求因子可交换，连乘形式成立。
    **第三步**：$\lVert\operatorname{diag}(\phi'(A_j))\rVert_2=\max_i|\phi'(A_{j,i})|\le1$，由算子范数的次乘性得 $\lVert\partial H_t/\partial H_k\rVert_2\le\lVert W_{hh}\rVert_2^{\,t-k}$。
    **结论**：跨 $T$ 步的反向传播是同一矩阵的 $T$ 次连乘，其尺度由 $W_{hh}$ 的谱与 $\tanh$ 的导数共同决定。$\square$

若 $\lVert W_{hh}\rVert_2<1$，梯度沿时间指数衰减（消失）；若 $\lVert W_{hh}\rVert_2>1$，梯度指数放大（爆炸）。取 $W_{hh}$ 的元素独立服从 $\mathcal{N}(0,\sigma^2)$ 时谱半径约为 $\sigma\sqrt{h}$：$\sigma=0.01$、$h=128$ 给出约 $0.11$，未训练的循环单元会迅速丢弃历史状态，把记忆能力留给训练过程去生长。

## 2. 长期依赖与梯度裁剪

由命题 1.1，长序列上的梯度尺度是序列长度的指数函数，一次突如其来的梯度尖峰足以把参数推出当前一阶泰勒近似成立的邻域，一步毁掉许多次更新。梯度裁剪不缩小学习率，而是把全体参数拼成的梯度向量投影到半径 $\theta$ 的球面上。

!!! abstract "定义 2.1（梯度裁剪）"
    设 $\boldsymbol{g}$ 是全部参数梯度的拼接，$\theta>0$ 为阈值。梯度裁剪把 $\boldsymbol{g}$ 替换为

    $$\boldsymbol{g}\leftarrow\min\left(1,\frac{\theta}{\lVert\boldsymbol{g}\rVert}\right)\boldsymbol{g}.$$

    长度超过 $\theta$ 的梯度沿原方向缩回长度 $\theta$，长度不超过 $\theta$ 的梯度保持不变。

该操作在反向传播之后、优化器步之前执行。它只改模长不改方向，因而保留下降方向，同时保证单步参数位移不超过 $\eta\theta$。配合教师强制，裁剪让展开 $T$ 步的训练可以安全地使用较大的学习率。

## 3. 注意力作为可微检索

精确的键值查找不可微：数据库 $\{(2,10),(5,20)\}$ 上查询 $q=5$ 返回 20，而 $q=4$ 匹配不到任何键。把硬查找换成软查找——对每个键打分再取加权平均——就得到可训练的网络层。

!!! abstract "定义 3.1（缩放点积注意力）"
    设查询 $Q\in\mathbb{R}^{n\times d}$、键 $K\in\mathbb{R}^{m\times d}$、值 $V\in\mathbb{R}^{m\times d_v}$，$q_i^{\top}$ 与 $k_j^{\top}$ 分别为 $Q$、$K$ 的第 $i$、$j$ 行。得分与权重为

    $$a_{ij}=\frac{q_i^{\top}k_j}{\sqrt{d}},\qquad \alpha_{ij}=\frac{\exp(a_{ij})}{\sum_{l=1}^{m}\exp(a_{il})},$$

    输出 $O=\operatorname{softmax}\left(QK^{\top}/\sqrt{d}\right)V\in\mathbb{R}^{n\times d_v}$，其中 softmax 逐行施加，第 $i$ 行为 $o_i=\sum_{j=1}^{m}\alpha_{ij}v_j$。

!!! abstract "命题 3.1（$1/\sqrt{d}$ 的方差校准）"
    设 $q,k\in\mathbb{R}^{d}$ 的 $2d$ 个坐标相互独立，均值均为 $0$、方差均为 $1$。则 $\mathbb{E}[q^{\top}k]=0$，$\operatorname{Var}(q^{\top}k)=d$，从而缩放得分 $q^{\top}k/\sqrt{d}$ 的方差为 $1$。

??? note "证明"
    **要证**：$q^{\top}k$ 的均值为 $0$、方差为 $d$，除以 $\sqrt{d}$ 后方差为 $1$。
    **已知**：各坐标独立同分布，$\mathbb{E}[q_j]=\mathbb{E}[k_j]=0$，$\mathbb{E}[q_j^2]=\mathbb{E}[k_j^2]=1$。
    **第一步**：由独立性 $\mathbb{E}[q_jk_j]=\mathbb{E}[q_j]\mathbb{E}[k_j]=0$，故 $\mathbb{E}[q^{\top}k]=\sum_j\mathbb{E}[q_jk_j]=0$。
    **第二步**：$\operatorname{Var}(q_jk_j)=\mathbb{E}[q_j^2k_j^2]-0=\mathbb{E}[q_j^2]\mathbb{E}[k_j^2]=1$；各乘积 $q_jk_j$ 由互不相交的独立变量决定，相互独立，方差可加：

    $$\operatorname{Var}(q^{\top}k)=\sum_{j=1}^{d}\operatorname{Var}(q_jk_j)=d.$$

    **第三步**：对常数 $c=1/\sqrt{d}$ 有 $\operatorname{Var}(cq^{\top}k)=c^2d=1$。$\square$

与点积评分并列的另一族是**加性注意力** $a(q,k)=w_v^{\top}\tanh(W_qq+W_kk)\in\mathbb{R}$，$W_q\in\mathbb{R}^{r\times d_q}$、$W_k\in\mathbb{R}^{r\times d_k}$、$w_v\in\mathbb{R}^{r}$ 均需学习。两者渐近运算量相近（对 $n$ 个查询与 $m$ 个键分别为 $O(nmr)$ 与 $O(nmd)$），但加性注意力必须物化 $n\times m\times r$ 的隐藏激活并逐元素施加 $\tanh$，而点积注意力用单次矩阵乘法 $QK^{\top}$ 就算出全部 $n\times m$ 个得分。点积还去掉了高斯核的范数惩罚项：$-\tfrac12\lVert q-k_i\rVert^2=q^{\top}k_i-\tfrac12\lVert k_i\rVert^2-\tfrac12\lVert q\rVert^2$ 中前两个范数项在 softmax 下相消，剩余的范数之比使更长的键从每个对齐的查询处吸引更大权重，成为一类乘法先验。

命题 3.1 说明缩放让初始得分的锐度与头宽 $d$ 解耦。若省略 $1/\sqrt{d}$，得分标准差按 $\sqrt{d}$ 增长，$\alpha$ 逼近独热向量而 softmax 饱和；此时雅可比 $\partial\alpha/\partial a=\operatorname{diag}(\alpha)-\alpha\alpha^{\top}$ 趋于零矩阵，反向传播到得分的梯度消失，未被选中的键很难再夺回权重。

## 4. 掩码与多头注意力

两类查询–键对必须被排除：变长小批量中的填充位置，以及自回归生成中的未来位置。它们都由布尔掩码表示：允许查询 $i$ 关注键 $j$ 时 $M_{ij}=1$。

!!! abstract "定义 4.1（掩蔽 softmax）"
    设 $A\in\mathbb{R}^{n\times m}$ 为得分矩阵，$M\in\{0,1\}^{n\times m}$ 为布尔掩码，$c=\operatorname{finfo}(\mathrm{dtype}).\min$ 为该浮点格式的最小有限负值。掩蔽 softmax 按行计算

    $$\alpha_{ij}=\frac{\exp\left(a_{ij}+c\,(1-M_{ij})\right)}{\sum_{l=1}^{m}\exp\left(a_{il}+c\,(1-M_{il})\right)},$$

    并对整行都被掩码的查询（$\sum_l M_{il}=0$）显式取 $\alpha_{ij}=0$。

填充值的选择受浮点格式约束：硬编码 $-10^{6}$ 在 float16（最大有限值 65,504）上会上溢；字面 $-\infty$ 会让整行掩码的行在减去行最大值时产生 $-\infty-(-\infty)=\mathrm{NaN}$；$\operatorname{finfo}(\mathrm{dtype}).\min$ 则使被排除项的指数精确下溢为零。因果掩码只允许 $j\le i$，是下三角矩阵；多项约束同时生效时，一对查询–键仅在每项约束都允许时才有效，故布尔掩码在广播下用逻辑与组合。

单头对每个查询只产生一个权重分布、只返回一个混合向量。下面说明这不是实现细节，而是信息论瓶颈。

!!! abstract "命题 4.1（单头的双复制瓶颈）"
    考虑单个注意力头、两个只编码位置因而权重固定的键，值 $v_1,v_2\in\mathbb{R}^{d_v}$ 的坐标独立服从标准正态且两者相互独立。头输出 $m=\alpha_1v_1+\alpha_2v_2$（$\alpha_1+\alpha_2=1$），读出为 $m$ 的任意线性函数，目标是重构 $t=[v_1;v_2]\in\mathbb{R}^{2d_v}$。则无论 $\alpha_1,\alpha_2$ 取何值，可达到的最小相对平方误差 $\mathbb{E}\lVert\hat{t}-t\rVert^2/\mathbb{E}\lVert t\rVert^2$ 均为 $1/2$。

??? note "证明"
    **要证**：对任意权重对 $(\alpha_1,\alpha_2)$，双复制任务的最小相对平方误差都恰为 $1/2$。
    **已知**：$v_1,v_2$ 各坐标独立同分布 $\mathcal{N}(0,1)$ 且相互独立，故 $\mathbb{E}\lVert t\rVert^2=2d_v$；唯一可观测的是 $m=\alpha_1v_1+\alpha_2v_2$。
    **第一步**：均方误差最小的估计量是条件期望；$(v_1,m)$ 联合高斯，故 $\mathbb{E}[v_1\mid m]$ 是 $m$ 的线性函数。逐坐标算得 $\operatorname{Cov}(v_1,m)=\alpha_1$、$\operatorname{Var}(m)=\alpha_1^2+\alpha_2^2$，于是

    $$\mathbb{E}[v_1\mid m]=\frac{\alpha_1}{\alpha_1^2+\alpha_2^2}\,m.$$

    **第二步**：扣除该线性估计后，重构 $v_1$ 的每坐标残差方差为 $1-\alpha_1^2/(\alpha_1^2+\alpha_2^2)=\alpha_2^2/(\alpha_1^2+\alpha_2^2)$；由对称性，重构 $v_2$ 的每坐标残差方差为 $\alpha_1^2/(\alpha_1^2+\alpha_2^2)$。
    **第三步**：每个坐标上二者之和为 $(\alpha_1^2+\alpha_2^2)/(\alpha_1^2+\alpha_2^2)=1$，而 $t$ 在该坐标上的方差为 $1$——$d_v$ 对坐标合计后总残差方差为 $d_v$，目标总方差为 $2d_v$。
    **结论**：相对平方误差为 $d_v/(2d_v)=1/2$，与 $(\alpha_1,\alpha_2)$ 无关；相对均方根误差下界为 $\sqrt{1/2}\approx0.707$。$\square$

突破这一瓶颈需要两组线性无关的权重分布，以及足以容纳 $2d_v$ 个检索坐标的输出空间。多头注意力并行运行 $H$ 个这样的子空间。

!!! abstract "定义 4.2（多头注意力）"
    设头数 $H$、头宽 $d_h=d/H$，第 $i$ 个头有投影 $W_i^{(q)},W_i^{(k)}\in\mathbb{R}^{d\times d_h}$、$W_i^{(v)}\in\mathbb{R}^{d\times d_v}$，输出投影 $W_o\in\mathbb{R}^{Hd_v\times d}$。令

    $$Z_i=\operatorname{softmax}\left(\frac{(XW_i^{(q)})(XW_i^{(k)})^{\top}}{\sqrt{d_h}}\right)XW_i^{(v)}\in\mathbb{R}^{n\times d_v},$$

    则多头注意力为 $\operatorname{MultiHead}(X)=[Z_1,\dots,Z_H]\,W_o$。

头宽取 $d_h=d/H$ 时，$H$ 个查询投影并排堆叠恰是一个 $d\times d$ 矩阵，键、值与输出投影同理，故参数量为 $4d^2$、主阶浮点运算为 $8nd^2+4n^2d$，都与头数无关；把 $d$ 拆成 $H$ 个头使每个头的内积缩小 $1/H$，同时并行计算 $H$ 个头，只有 $O(Hn^2)$ 的 softmax 开销随 $H$ 增长。$d_h$ 也不能任意小：$d_h=1$ 时标量得分关于键单调，查询只能聚焦到极值键上，实践中常取 $d_h\in\{64,128\}$。

| 层类型 | 复杂度 | 顺序操作数 | 最大路径长度 |
| :--- | :--- | :--- | :--- |
| 卷积（核大小 $k$） | $O(knd^2)$ | $O(1)$ | $O(n/k)$ |
| 循环 | $O(nd^2)$ | $O(n)$ | $O(n)$ |
| 自注意力 | $O(nd^2+n^2d)$ | $O(1)$ | $O(1)$ |

## 5. Transformer：用查找取代递推

自注意力把同一序列 $X$ 用作查询、键与值，每个词元先投影出三种角色，再用缩放点积注意力聚合上下文。它一步连接所有位置对，代价是二次方的打分与混合项。但纯内容匹配对词序视而不见。

!!! abstract "命题 5.1（自注意力对置换等变）"
    设 $P\in\mathbb{R}^{n\times n}$ 是置换矩阵（$P^{\top}P=I$），$A(X)=\operatorname{softmax}\left(XW_qW_k^{\top}X^{\top}/\sqrt{d_h}\right)XW_v$ 为单头自注意力在无掩码时的输出。则 $A(PX)=P\,A(X)$：同时置换输入的行只置换输出的行，输出不携带任何词序信息。

??? note "证明"
    **要证**：对任意置换矩阵 $P$，$A(PX)=P\,A(X)$。
    **已知**：$P^{\top}P=I$；softmax 沿最后一维逐行施加，只依赖行内各元素。
    **第一步**：投影与置换可交换，$(PX)W_q=P(XW_q)$，$(PX)W_k=P(XW_k)$，$(PX)W_v=P(XW_v)$。
    **第二步**：得分矩阵 $(PX)W_qW_k^{\top}(PX)^{\top}/\sqrt{d_h}=PSP^{\top}$，其中 $S=XW_qW_k^{\top}X^{\top}/\sqrt{d_h}$；$PSP^{\top}$ 的第 $i$ 行是 $S$ 的第 $\pi(i)$ 行按同一置换重排，行内元素集合不变。
    **第三步**：逐行 softmax 只依赖行内元素，故 $\operatorname{softmax}(PSP^{\top})=P\operatorname{softmax}(S)P^{\top}$。代入并用 $P^{\top}P=I$：

    $$A(PX)=P\operatorname{softmax}(S)P^{\top}P\,XW_v=P\operatorname{softmax}(S)XW_v=P\,A(X).$$

    **结论**：自注意力关于输入置换等变，词序必须由位置编码显式注入。$\square$

因此位置信息必须外部注入，常见方案是正弦绝对位置编码、旋转位置编码（RoPE）与相对位置编码（ALiBi）。一个 Transformer 块由多头自注意力、残差连接、层归一化与前馈网络组成；仅解码器语言模型（GPT）用因果掩码保证每个位置只看前缀，并在生成时缓存键值。分组查询注意力（GQA）让每组 $H/H_{kv}$ 个查询头共享一个键值头，把缓存压缩 $H/H_{kv}$ 倍，只要共享值宽度满足 $H_{kv}d_h\ge d_v$ 就能保持检索能力；令 $H_{kv}=1$ 即得多查询注意力。代价是打分项 $4n^2d$ 随长度二次增长，当 $n>2d$（$d=768$ 的 GPT-2 small 在 $n>1536$ 时）便超过投影开销 $8nd^2$。

查询与键也不必来自同一序列：自注意力取 $\operatorname{attention}(X,X,X)$，而**交叉注意力**从目标序列 $A$ 取查询、从源序列 $B$ 取键与值，即 $\operatorname{attention}(A,B,B)$，为 $A$ 的每个词元产出一行输出。编码器–解码器 Transformer 用它读取编码后的源句，多模态模型用它让文本词元查询视觉特征——这也是注意力取代循环的原始动机：解码器不必依赖一个定长向量。

## 例题

!!! example "例 1（缩放点积注意力的手算）"
    设 $d=4$，故 $1/\sqrt{d}=1/2$。查询 $q_1=(2,2,0,0)$、$q_2=(0,0,2,0)$；键 $k_1=(1,1,0,0)$、$k_2=(0,0,1,1)$、$k_3=(0,0,1,-1)$；值 $v_1=(1,0)$、$v_2=(0,1)$、$v_3=(1,1)$。求两个查询的注意力权重与输出。

??? note "解答"
    **缩放得分**：$q_1$ 与三个键的原始点积为 $(4,0,0)$，$q_2$ 为 $(0,2,2)$；除以 $\sqrt{4}=2$ 得 $q_1:(2,0,0)$，$q_2:(0,1,1)$。
    **权重**：$q_1$ 得 $\left(e^2/(e^2+2),\,1/(e^2+2),\,1/(e^2+2)\right)\approx(0.787,0.107,0.107)$；$q_2$ 得 $\left(1/(1+2e),\,e/(1+2e),\,e/(1+2e)\right)\approx(0.155,0.422,0.422)$。
    **输出**：

    $$o_1\approx0.787v_1+0.107v_2+0.107v_3\approx(0.893,\,0.213),\qquad o_2\approx(0.578,\,0.845).$$

    正交的键也分到非零权重 $0.107$，在查询活跃坐标上打平的 $k_2$ 与 $k_3$ 平分剩余权重。若省去 $1/2$ 缩放，$q_1$ 落在 $k_1$ 上的权重会从 $0.787$ 锐化到 $e^4/(e^4+2)\approx0.96$，这正是命题 3.1 预防的饱和。

!!! example "例 2（BPTT 的梯度尺度估计）"
    设 $h=128$，$W_{hh}$ 的元素独立服从 $\mathcal{N}(0,\sigma^2)$，谱半径约为 $\sigma\sqrt{h}$，并用 $T=32$ 步截断反向传播。分别取 $\sigma=0.01$ 与 $\sigma=0.1$，用命题 1.1 的上界估计梯度沿时间累积的缩放因子，并判断哪种情形必须裁剪。

??? note "解答"
    **谱半径**：$\sigma\sqrt{h}$ 在 $\sigma=0.01$ 时约为 $0.01\times11.31\approx0.113$，在 $\sigma=0.1$ 时约为 $1.131$。
    **31 步累积**：由 $\lVert\partial H_T/\partial H_1\rVert_2\le\lVert W_{hh}\rVert_2^{31}$ 得

    $$0.113^{31}\approx5\times10^{-30},\qquad 1.131^{31}\approx45.$$

    **判读**：小初始化下梯度沿时间几乎完全消失，循环层学不到长程依赖；大初始化下梯度被放大约一个半数量级，$\tanh$ 的导数还会额外缩小因子。故爆炸侧必须用定义 2.1 的裁剪把全局范数封顶在 $\theta$，消失侧只能靠训练把 $W_{hh}$ 的谱推向接近 $1$ 而不敢越过。

## 习题

**习题 1**　小批量含两条长度 4 的序列，有效长度分别为 2 与 3，得分全为 $0$，填充掩码按形状 $(2,1,4)$ 广播。写出掩蔽 softmax 的输出权重，并说明填充值为何既不能取 $-10^{6}$，也不能取 $-\infty$。

**习题 2**　设头数 $H$、头宽 $d_h=d/H$，各投影不含加性偏置。证明多头自注意力层的参数量为 $4d^2$，与 $H$ 无关；并说明为什么无论怎样选取 $H$，$H=1$ 即单头的情形都无法突破命题 4.1 的 $1/2$ 下界。

**习题 3**　证明 $n\times n$ 的因果掩码恰好排除了 $n(n-1)/2$ 个查询–键对，并算出 $n=1024$ 时的数目。

??? note "习题答案"
    **(1)** 得分全为 $0$ 时 softmax 在有效位置上均匀：第一条序列的权重为 $(0.5,0.5,0,0)$，第二条为 $(1/3,1/3,1/3,0)$。填充值取 $-10^{6}$ 会在 float16 上溢（该格式最大有限值为 65,504，结果变成 $-\mathrm{inf}$ 或 NaN）；取 $-\infty$ 则在整行被掩码时因数值稳定实现减去行最大值而出现 $-\infty-(-\infty)=\mathrm{NaN}$；取 $\operatorname{finfo}(\mathrm{dtype}).\min$ 可让被排除项的指数精确下溢到 $0$，再对空行显式置零，float16、bfloat16 与 float32 都安全。
    **(2)** 每个头的 $W_i^{(q)}$ 为 $d\times d_h$，$H$ 个头并排拼成 $d\times(Hd_h)=d\times d$，参数 $d^2$；$W^{(k)}$、$W^{(v)}$ 同理各 $d^2$；输出投影 $W_o$ 为 $Hd_h\times d=d\times d$，也是 $d^2$。合计 $4d^2$，与 $H$ 无关。$H=1$ 时每个查询仍只得到一个 softmax 权重行、只得到一个 $m=\alpha_1v_1+\alpha_2v_2$，而命题 4.1 的证明既不依赖 $d_h$ 的取值，也不依赖键如何构造，故 $H=1$ 时下界 $1/2$ 不变。
    **(3)** 允许的对是 $j\le i$，共 $\sum_{i=1}^{n}i=n(n+1)/2$ 个；总对数 $n^2$ 减去它得排除数 $n^2-n(n+1)/2=n(n-1)/2$。$n=1024$ 时为 $1024\times1023/2=523{,}776$。

## 相关页面

- [线性网络与多层感知机](d2l-linear-mlp.md)：多层感知机、反向传播与 softmax 回归，是定义 1.1 的出发点。
- [卷积神经网络](d2l-cnn.md)：局部连接与权重共享是另一种归纳偏置，可对照第 4 节末尾的三类序列层对比。
- [深度神经网络](bishop-deep.md)：从概率视角重述网络结构与训练。
- [马尔可夫链](../math/probability/markov-chain.md)：序列数据的概率模型与平稳性。
- [随机梯度下降](../opt/sgd.md)：梯度裁剪所服务的优化算法。
- [线性代数](../math/linear-algebra/index.md)：特征分解与奇异值分解，谱半径与多头子空间分析的预备。

## 教材出处

教材：*动手学深度学习*（第二版，中文版），第 8、10 章，PDF p.551–567、p.640–657。
