# 线性网络与多层感知机

深度网络每次迭代都重复同一套动作：仿射变换、逐元素非线性、由最大似然导出的损失、反向传播求梯度。本页在最小可分析的模型上走通这条链：线性回归（linear regression）与正规方程、高斯噪声下的最大似然（maximum likelihood）、softmax 回归与交叉熵（cross-entropy）、多层感知机（multilayer perceptron）与通用近似（universal approximation），最后写出两层网络的反向传播（backpropagation）。这些结论落在损失选择、梯度计算与参数更新上，而卷积与循环网络只是把这里的矩阵换成带结构的矩阵。

!!! tip "前置与后续"
    前置：矩阵乘法、链式法则与高斯密度见[线性代数](../../math/linear-algebra/index.md)；沿负梯度更新见[随机优化算法](../../math/opt/sgd.md)；本区索引见[机器学习](index.md)。
    后续：[卷积神经网络](d2l-cnn.md)与[循环网络与注意力](d2l-rnn-attention.md)把仿射层换成结构化矩阵；概率视角的重述见[深度神经网络](bishop-deep.md)。

## 1. 线性回归：仿射模型与平方损失

模型类是把特征映射为预测值的参数化函数族，线性回归取其中最窄的一族。设训练集含 $n$ 个样本，第 $i$ 个样本的特征为 $x^{(i)}\in\mathbb{R}^d$、标签为 $y^{(i)}\in\mathbb{R}$；特征按行堆成设计矩阵 $X\in\mathbb{R}^{n\times d}$，标签排成 $y\in\mathbb{R}^n$。

!!! abstract "定义 1.1（线性回归与平方损失）"
    线性回归的参数是 $w\in\mathbb{R}^d$ 与偏置 $b\in\mathbb{R}$，预测值为

    $$\hat y=Xw+b,$$

    其中标量 $b$ 按广播加到 $Xw$ 的每个分量上。经验平方损失取

    $$L(w,b)=\frac{1}{2n}\lVert Xw+b-y\rVert_2^2,$$

    训练即求解 $(w^*,b^*)=\arg\min_{w,b}L(w,b)$。

严格说 $Xw+b$ 是仿射映射；把常数 $1$ 作为额外一列拼进 $X$、把 $b$ 并入 $w$ 后，原问题化为增广记号下的 $L(w)=\frac{1}{2n}\lVert y-Xw\rVert_2^2$，此时 $w$ 与 $X$ 的列数同步增加 $1$。偏置不可省：删去它，拟合超平面被迫经过原点；系数 $1/2$ 抵消平方求导落下的 $2$，除以 $n$ 让目标保持在单样本量级。平方惩罚对称，但对大偏差增长极快：偏离 $3$ 的损失是偏离 $1$ 的九倍。

!!! abstract "命题 1.1（正规方程与唯一极小值）"
    在增广记号下 $L(w)=\frac{1}{2n}\lVert y-Xw\rVert_2^2$，$X\in\mathbb{R}^{n\times d}$ 列满秩。记 $\hat w=(X^\top X)^{-1}X^\top y$，则 $\hat w$ 是 $L$ 的唯一全局极小值点，并满足正规方程 $X^\top X\hat w=X^\top y$。

??? note "证明"
    **要证**：$\hat w$ 唯一地最小化 $L(w)$。

    **已知**：$X$ 列满秩，故 $X^\top X$ 可逆且 $X^\top X\hat w=X^\top y$。

    **第一步（正交分解）**：在范数内减去再加回 $X\hat w$，展开得

    $$\lVert y-Xw\rVert_2^2=\lVert y-X\hat w\rVert_2^2+\lVert X(\hat w-w)\rVert_2^2+2(y-X\hat w)^\top X(\hat w-w).$$

    **第二步（交叉项为零）**：$(y-X\hat w)^\top X=(X^\top y-X^\top X\hat w)^\top=0^\top$，与 $w$ 无关。

    **第三步（下界可达）**：第一项不依赖 $w$；第二项非负，且因 $X$ 列满秩当且仅当 $w=\hat w$ 时为零。故 $L(w)=L(\hat w)+\frac{1}{2n}\lVert X(\hat w-w)\rVert_2^2\ge L(\hat w)$，等号仅当 $w=\hat w$。

    **结论**：$\hat w$ 是唯一全局极小值点，由正规方程定位。$\square$

几何上 $\hat w$ 使残差与 $X$ 的列空间正交，$\hat y=X\hat w$ 是 $y$ 在该列空间上的正交投影；令 $\nabla_wL=\frac{1}{n}X^\top(Xw-y)=0$ 也得到正规方程。若 $X$ 列相关（冗余特征或 $d>n$），$X^\top X$ 奇异，最小二乘解存在但不唯一。平方损失不抗离群标签，见例 1.1。

## 2. 损失从何而来：最大似然

平方损失不是先验选择，而是噪声分布的函数：把模型写成「真实关系加噪声」，损失就由似然唯一确定；同一条路线也解释分类任务为何用交叉熵。

!!! abstract "命题 2.1（高斯噪声下的平方损失）"
    设 $y^{(i)}=w^\top x^{(i)}+b+\epsilon^{(i)}$，$\epsilon^{(1)},\dots,\epsilon^{(n)}$ 独立同分布于 $\mathcal{N}(0,\sigma^2)$、$\sigma>0$ 固定。记 $\hat y^{(i)}=w^\top x^{(i)}+b$、残差 $r^{(i)}=\hat y^{(i)}-y^{(i)}$，则负对数似然为

    $$-\sum_{i=1}^{n}\log p(y^{(i)}\mid x^{(i)})=n\log\sigma+\frac{n}{2}\log(2\pi)+\frac{n}{\sigma^2}L(w,b),$$

    于是关于 $(w,b)$ 最小化负对数似然与最小化定义 1.1 的 $L(w,b)$ 等价。

??? note "推导"
    **目标**：把负对数似然化成 $L(w,b)$ 的常数倍加常数，读出极小值点相同。

    **已知**：$p(y^{(i)}\mid x^{(i)})=(2\pi\sigma^2)^{-1/2}\exp\!\big(-(r^{(i)})^2/(2\sigma^2)\big)$，样本独立使联合密度取乘积。

    **第一步（取对数）**：$-\log\prod_i p_i=\sum_i\big[\tfrac12\log(2\pi\sigma^2)+\frac{(r^{(i)})^2}{2\sigma^2}\big]$。

    **第二步（合并常数）**：常数项共 $\tfrac{n}{2}\log(2\pi\sigma^2)$，平方项为 $\frac{1}{2\sigma^2}\sum_i(r^{(i)})^2=\frac{n}{\sigma^2}L(w,b)$。

    **第三步（等价性）**：$n/\sigma^2>0$，故负对数似然与 $L$ 在同一点取到极小，梯度只差同一正因子。

    **结论**：高斯噪声假设下，最大似然就是最小二乘。$\square$

把噪声换成拉普拉斯分布 $p(r)\propto e^{-|r|/\beta}$（$\beta>0$），负对数似然正比于 $\sum_i|r^{(i)}|$，即最小化平均绝对误差——例 1.1 中它对单个坏标签几乎无反应。把标签换成多类的条件分布，最大似然就给出下一节的交叉熵。

## 3. softmax 回归与交叉熵

分类任务不能把类别编号当作数值直接回归：编号不带顺序。独热编码消除顺序，softmax 再把分数变成概率。

!!! abstract "定义 3.1（softmax 回归）"
    设 $q$ 个类别，真实类别为 $c\in\{1,\dots,q\}$，其独热向量记作 $y\in\{0,1\}^q$（仅第 $c$ 位为 $1$）。参数为 $W\in\mathbb{R}^{d\times q}$（第 $j$ 列为 $w_j$）与 $b\in\mathbb{R}^q$。对输入 $x\in\mathbb{R}^d$，logit 与预测分布为

    $$o=W^\top x+b,\qquad \hat y=\operatorname{softmax}(o),\quad \hat y_j=\frac{e^{o_j}}{\sum_{k=1}^{q}e^{o_k}}.$$

    小批量下把独热标签按行堆成 $Y\in\{0,1\}^{n\times q}$，取 $O=XW+\mathbf 1b^\top\in\mathbb{R}^{n\times q}$（$\mathbf 1$ 为全 $1$ 向量）与 $\hat Y=\operatorname{softmax}(O)$（按行施加）；逐样本交叉熵 $l^{(i)}=-\sum_j Y_{ij}\log\hat Y_{ij}$，批量经验损失 $L=\frac{1}{n}\sum_i l^{(i)}$。

这是通用的分类头：$d$ 个输入直接连到 $q$ 个 logit，参数量 $dq+q$；Fashion-MNIST 上 $d=784$、$q=10$，共 $7{,}850$ 个参数。交叉熵在正确类概率趋近 $1$ 时趋于 $0$，趋近 $0$ 时发散到 $+\infty$。

!!! abstract "命题 3.1（softmax 的代数性质）"
    设 $o\in\mathbb{R}^q$、$\hat y=\operatorname{softmax}(o)$，$\mathbf 1$ 为全 $1$ 向量。则

    (i) 平移不变：对任意 $c\in\mathbb{R}$，$\operatorname{softmax}(o+c\mathbf 1)=\operatorname{softmax}(o)$；
    (ii) 对数几率：$o_i-o_j=\log(\hat y_i/\hat y_j)$；
    (iii) $q=2$ 时 $\hat y_1=\sigma(o_1-o_2)$，其中 $\sigma(\cdot)$ 为 sigmoid 函数，即二元 softmax 回归就是逻辑回归；
    (iv) 排序保持：$\arg\max_j\hat y_j=\arg\max_j o_j$。

??? note "证明"
    **要证**：上述 (i)–(iv) 四条。

    **已知**：$\hat y_j=e^{o_j}/\sum_k e^{o_k}$，且 $z\mapsto e^z$ 严格单调递增。

    **第一步（(i) 与 (ii)）**：$\operatorname{softmax}(o+c\mathbf 1)_j=e^{o_j+c}/\sum_k e^{o_k+c}=\hat y_j$；又 $\hat y_i/\hat y_j=e^{o_i-o_j}$，两边取对数得 (ii)。

    **第二步（(iii) 与 (iv)）**：$q=2$ 时分子分母同除以 $e^{o_2}$ 得 $\hat y_1=1/(1+e^{o_2-o_1})=\sigma(o_1-o_2)$；指数严格单调使 $o_j\ge o_k\Leftrightarrow\hat y_j\ge\hat y_k$，取最大值的下标相同。

    **结论**：softmax 只依赖 logit 之差，在 $q=2$ 时退化为 sigmoid。$\square$

性质 (i) 给出数值保护：计算前减去 $o_{\max}$，结果不变，却把指数自变量压到不超过 $0$，避开 $e^{709}$ 以上的浮点溢出；配合 log-sum-exp 形式的融合交叉熵，整个实数范围都不会出现 inf 或 NaN。性质 (ii) 说明 logit 即对数几率。softmax 保持 $o_j$ 的大小顺序，故类别 $j$ 的胜出区域由 $q-1$ 个半空间 $(w_j-w_k)^\top x+(b_j-b_k)\ge0$ 交成，把 $\mathbb{R}^d$ 划成 $q$ 个凸多面体；要非凸的决策区域必须插入隐藏层。

!!! abstract "命题 3.2（交叉熵的梯度是残差）"
    沿用定义 3.1 的单样本记号，设 $\hat y=\operatorname{softmax}(o)$、交叉熵 $l=-\sum_j y_j\log\hat y_j$，$y$ 为独热向量。则

    $$\frac{\partial l}{\partial o_i}=\hat y_i-y_i,$$

    批量下记 $G=\partial L/\partial O$，则 $G=(\hat Y-Y)/n$，且 $\partial L/\partial W=X^\top G$、$\partial L/\partial b=\mathbf 1^\top G$。

??? note "推导"
    **目标**：推出 $\partial l/\partial o_i=\hat y_i-y_i$ 及批量形式。

    **已知**：$\partial\hat y_j/\partial o_i=\hat y_j(\delta_{ij}-\hat y_i)$，其中 $\delta_{ij}$ 在 $i=j$ 时为 $1$、否则为 $0$；独热向量满足 $\sum_j y_j=1$。

    **第一步（链式法则）**：$l$ 只通过各 $\hat y_j$ 依赖 $o_i$，故

    $$\frac{\partial l}{\partial o_i}=-\sum_{j=1}^{q}\frac{y_j}{\hat y_j}\cdot\hat y_j(\delta_{ij}-\hat y_i)=-y_i+\hat y_i\sum_{j=1}^{q}y_j.$$

    **第二步（用独热性）**：$\sum_j y_j=1$ 给出 $\partial l/\partial o_i=\hat y_i-y_i$；对批量取平均得 $\partial L/\partial O=(\hat Y-Y)/n$。

    **第三步（向后一层）**：$O=XW+\mathbf 1b^\top$ 关于 $W$ 线性，$\partial O_{ij}/\partial W_{kj}=X_{ik}$，故 $(X^\top G)_{kj}=\sum_i X_{ik}G_{ij}$，即 $\partial L/\partial W=X^\top G$；同理 $\partial L/\partial b=\mathbf 1^\top G$。

    **结论**：指数与对数求导后相消，交叉熵的梯度只剩残差 $\hat Y-Y$，与线性回归的 $X^\top(Xw-y)/n$ 同为「输入转置乘残差」。$\square$

命题 3.2 把分类头的梯度压成残差 $\hat Y-Y$ 与输入的乘积，第 5 节的反向传播正是把它送回隐藏层。

## 4. 多层感知机与非线性

线性层有两项结构性限制：单调性（增大 $x_i$ 总把 $o_j$ 推向同一方向）与缺乏特征交互（边际效应与其余坐标无关）；四点异或（XOR）是最简判例。

!!! abstract "命题 4.1（异或不可由仿射规则分开）"
    取四点 $(0,0),(0,1),(1,0),(1,1)$，按异或标注：恰有一个坐标等于 $1$ 时 $y=1$，否则 $y=0$。则对任意 $w_1,w_2,b\in\mathbb{R}$，决策规则「$w_1x_1+w_2x_2+b>0$ 判为 $1$」至少误分类其中一个点。

??? note "证明"
    **要证**：不存在 $w_1,w_2,b$ 使四个点全部分类正确。

    **已知**：正确分类要求 $(0,1)$ 与 $(1,0)$ 满足 $w_2+b>0$、$w_1+b>0$；$(0,0)$ 与 $(1,1)$ 满足 $b\le0$、$w_1+w_2+b\le0$。

    **第一步（类 1 一侧）**：两式相加得 $w_1+w_2+2b>0$。

    **第二步（类 0 一侧）**：两式相加得 $w_1+w_2+2b\le0$。

    **第三步（矛盾）**：同一表达式既严格大于零又不大于零，不可能。

    **结论**：任何仿射规则都至少错一个点。$\square$

突破方式是在输入与输出间插入隐藏层：先仿射映射，再逐元素非线性，最后由线性输出层给出 logit。

!!! abstract "定义 4.1（多层感知机）"
    设 $H^{(0)}=X\in\mathbb{R}^{n\times d}$，隐藏宽度 $h_1,\dots,h_{K-1}$，记 $h_0=d$、$h_K=q$；参数为 $W^{(k)}\in\mathbb{R}^{h_{k-1}\times h_k}$ 与 $b^{(k)}\in\mathbb{R}^{h_k}$，$\phi$ 为逐元素非线性。$K$ 层感知机按

    $$H^{(k)}=\phi\big(H^{(k-1)}W^{(k)}+b^{(k)}\big)\ (k=1,\dots,K-1),\qquad O=H^{(K-1)}W^{(K)}+b^{(K)}$$

    计算，前 $K-1$ 步的中间量称为隐藏层，$Z^{(k)}=H^{(k-1)}W^{(k)}+b^{(k)}$ 称为预激活值；参数量为 $\sum_{k=1}^{K}(h_{k-1}+1)h_k$。

对 Fashion-MNIST（$d=784$、$q=10$）取 $K=2$、$h_1=256$，参数量为 $785\times256+257\times10=203{,}530$，约是 softmax 回归的 $26$ 倍。非线性通常取 $\operatorname{ReLU}(z)=\max(z,0)$（rectified linear unit）：其导数在 $z>0$ 处为 $1$、$z<0$ 处为 $0$，反向传播只做一次掩码；sigmoid 与 $\tanh$ 的导数都不超过 $1$，深层堆叠时正是梯度消失的来源。

!!! abstract "命题 4.2（无激活时多层坍缩为单仿射层）"
    若定义 4.1 中取 $\phi(z)=z$，则对任意 $K\ge2$ 存在 $\tilde W\in\mathbb{R}^{d\times q}$ 与 $\tilde b\in\mathbb{R}^q$ 使 $O=X\tilde W+\tilde b$；特别地 $\operatorname{rank}\tilde W\le\min\{d,q,h_1,\dots,h_{K-1}\}$。

??? note "证明"
    **要证**：恒等激活下任意 $K$ 层复合等于单个仿射映射，且复合矩阵的秩被最窄一层限制。

    **已知**：$\phi$ 为恒等映射，故 $H^{(k)}=H^{(k-1)}W^{(k)}+b^{(k)}$。

    **第一步（$K=2$）**：$O=(XW^{(1)}+b^{(1)})W^{(2)}+b^{(2)}=X(W^{(1)}W^{(2)})+b^{(1)}W^{(2)}+b^{(2)}$，取 $\tilde W=W^{(1)}W^{(2)}$、$\tilde b=b^{(1)}W^{(2)}+b^{(2)}$。

    **第二步（归纳）**：设前 $k-1$ 层的复合是 $H^{(k-1)}=X\tilde W_{k-1}+\tilde b_{k-1}$，代入第 $k$ 层得 $H^{(k)}=X(\tilde W_{k-1}W^{(k)})+(\tilde b_{k-1}W^{(k)}+b^{(k)})$，仍是同一形式；递推到 $K$ 即得结论。

    **第三步（秩）**：$\tilde W=W^{(1)}W^{(2)}\cdots W^{(K)}$，而 $\operatorname{rank}(AB)\le\min\{\operatorname{rank}A,\operatorname{rank}B\}$，故 $\operatorname{rank}\tilde W\le\min\{d,q,h_1,\dots,h_{K-1}\}$。

    **结论**：不带非线性时，堆叠不扩展函数族，深度完全无效。$\square$

插入 ReLU 后两个隐藏单元就能求解异或（见例 4.1）：隐藏空间里两类线性可分，而输出阈值 $1/2$ 的等值线原像是输入平面上的带状区域 $1/2<x_1+x_2<3/2$，不是半空间。

一维情形看得最清楚：设隐藏宽度为 $h$，则每个隐藏单元 $a_j\operatorname{ReLU}(x-t_j)$（$a_j$ 为输出权重、$t_j$ 为折点位置）贡献一个折点，$h$ 个单元之和是含 $h$ 个内节点的折线，而有界区间上的连续函数都能被足够密的折线一致逼近。推广到 $\mathbb{R}^d$ 得到通用近似定理（universal approximation theorem）：激活 $\phi$ 连续且不是多项式时，任意紧集上的连续函数都能被单隐藏层网络以任意精度一致逼近（Cybenko 1989；Leshno 等 1993）；这是存在性结论，不说明宽度要多大，也不保证梯度下降能从有限数据学出这组权重，证明超出本页，陈述见[神经网络基础与训练](prince-neural.md)。深度的作用在于参数效率：帐篷函数 $g(z)=2\operatorname{ReLU}(z)-4\operatorname{ReLU}(z-1/2)$ 与自身复合 $m$ 次得到 $2^m$ 段折线，单层表示同样段数至少需要 $2^m-1$ 个单元（$m=10$ 时单层需 $1023$ 个，而 $10$ 层只需 $20$ 个）。

## 5. 反向传播：计算图上的链式法则

把各层串起来后，训练只剩一件事：已知损失关于输出的梯度，把它送到每个参数上。反向传播（backpropagation）前向时保存中间量，反向时从损失出发逐层左乘雅可比。

!!! abstract "命题 5.1（两层网络的梯度公式）"
    取定义 4.1 中 $K=2$ 的记号：$Z=XW^{(1)}+b^{(1)}$，$H=\phi(Z)$，$O=HW^{(2)}+b^{(2)}$，$\phi$ 逐元素可微，$L$ 是关于 $O$ 的可微标量函数，记 $G=\partial L/\partial O\in\mathbb{R}^{n\times q}$。则

    $$\frac{\partial L}{\partial W^{(2)}}=H^\top G,\quad\frac{\partial L}{\partial b^{(2)}}=\mathbf 1^\top G,\quad\frac{\partial L}{\partial H}=GW^{(2)\top},\quad\frac{\partial L}{\partial Z}=\frac{\partial L}{\partial H}\odot\phi'(Z),$$

    $$\frac{\partial L}{\partial W^{(1)}}=X^\top\frac{\partial L}{\partial Z},\quad\frac{\partial L}{\partial b^{(1)}}=\mathbf 1^\top\frac{\partial L}{\partial Z},\quad\frac{\partial L}{\partial X}=\frac{\partial L}{\partial Z}W^{(1)\top},$$

    其中 $\odot$ 为逐元素乘积，各梯度的形状分别与对应参数一致。

??? note "推导"
    **目标**：推出上述七个梯度恒等式。

    **已知**：$O_{ij}=\sum_k H_{ik}W^{(2)}_{kj}+b^{(2)}_j$，$Z_{ik}=\sum_l X_{il}W^{(1)}_{lk}+b^{(1)}_k$，$H_{ik}=\phi(Z_{ik})$。

    **第一步（对输出层权重）**：$L$ 只经 $O_{\cdot j}$ 依赖 $W^{(2)}_{kj}$，故 $\partial L/\partial W^{(2)}_{kj}=\sum_i G_{ij}H_{ik}=(H^\top G)_{kj}$；对 $b^{(2)}_j$ 同理得 $\sum_i G_{ij}$。

    **第二步（回传到隐藏层）**：$H_{ik}$ 只影响第 $i$ 行的 $O_{i\cdot}$，故 $\partial L/\partial H_{ik}=\sum_j G_{ij}W^{(2)}_{kj}=(GW^{(2)\top})_{ik}$；又 $Z_{ik}$ 只通过 $H_{ik}$ 依赖，故 $\partial L/\partial Z_{ik}=(\partial L/\partial H_{ik})\phi'(Z_{ik})$，矩阵形式为逐元素乘积。

    **第三步（重复第一步的论证）**：把 $\partial L/\partial Z$ 当作新的上游梯度、$X$ 当作输入，即得 $\partial L/\partial W^{(1)}=X^\top\partial L/\partial Z$；对 $X$ 求导得 $\partial L/\partial X=(\partial L/\partial Z)W^{(1)\top}$。

    **结论**：每个参数的梯度都是「本层输入的转置」乘「回传到该层输出的梯度」，一次反向扫描同时得到全部梯度。$\square$

形状决定代价：设隐藏宽度为 $h$，则 $H^\top G$ 是 $h\times n$ 乘 $n\times q$，$X^\top\partial L/\partial Z$ 是 $d\times n$ 乘 $n\times h$，计算量与小批量、参数量成线性，且各样本互不依赖——这正是小批量并行与图形处理器（GPU）的用武之地。一次前向加一次反向约为前向的 2–3 倍；若改用中心差分核对梯度，$203{,}530$ 个参数需约四十万次额外前向。代价在显存：反向必须复用前向的各层激活，训练显存随层数与批量线性增长。

接上命题 3.2，两层分类网络有 $\partial L/\partial W^{(2)}=H^\top(\hat Y-Y)/n$ 与 $\partial L/\partial Z=\big((\hat Y-Y)W^{(2)\top}/n\big)\odot\phi'(Z)$，其中 $H=\phi(XW^{(1)}+b^{(1)})$ 是 $W^{(1)}$ 的非线性函数，故 $\partial L/\partial W^{(1)}$ 整体非线性，非凸性来自 $H$ 对 $W^{(1)}$ 的依赖，而不来自残差项。

## 例题

!!! example "例 1.1（手算：一个坏标签对两种损失的影响）"
    在 $y=2x$ 上取 $x=1,\dots,20$ 二十个点，拟合过原点的模型 $\hat y=wx$。把 $x=6$ 处的标签由 $12$ 改成 $10{,}000$，分别求平方损失 $\frac{1}{2n}\sum_i(wx_i-y_i)^2$ 与平均绝对误差 $\frac{1}{n}\sum_i|wx_i-y_i|$ 的最小化者，并说明差异的来源。

??? note "解答"
    **求解**：两种损失的最小化参数 $w^*$ 及差异来源。

    **平方损失**：一阶条件 $w\sum_i x_i^2=\sum_i x_i y_i$；由 $\sum_{i=1}^{20}i^2=2{,}870$，未污染时 $\sum_i x_iy_i=2\sum_i x_i^2=5{,}740$；改动 $x=6$ 处只需减 $6\cdot12=72$、加 $6\cdot10{,}000=60{,}000$，得 $65{,}668$，故 $w^*=65{,}668/2{,}870\approx22.88$。

    **绝对误差**：其一阶条件使 $w$ 落在比值 $y_i/x_i$ 关于权重 $x_i$ 的加权中位数上；除 $i=6$ 外的十九个点权重和为 $204$，超过总权重 $210$ 的一半，故加权中位数仍是 $2.00$。

    **来源**：平方损失的梯度按残差加权，一个 $10{,}000$ 的误差压倒了十九个干净点的合力；绝对误差的梯度只记符号，单个离群点在符号上只有一票。若长尾噪声不可控，应当换损失，而不是换优化器。

!!! example "例 4.1（算法轨迹：两个 ReLU 单元求解异或）"
    取两个隐藏单元共用输入权重 $(1,1)^\top$（即 $W^{(1)}$ 的两列都是 $(1,1)^\top$），偏置 $b^{(1)}=(0,-1)$，输出权重 $w^{(2)}=(1,-2)$、$b^{(2)}=0$，逐点算出四个异或输入的前向输出，并说明隐藏空间里的一条直线如何对应输入平面上的带状区域。

??? note "解答"
    **求解**：四个输入的前向输出与线性决策边界的原像。

    **化简**：两个单元都只看 $s=x_1+x_2$，故 $h_1=\operatorname{ReLU}(s)$、$h_2=\operatorname{ReLU}(s-1)$，输出 $o=h_1-2h_2$。

    **逐点**：$(0,0)$ 给 $s=0$、$h=(0,0)$、$o=0$；$(0,1)$ 与 $(1,0)$ 都给 $s=1$、$h=(1,0)$、$o=1$；$(1,1)$ 给 $s=2$、$h=(2,1)$、$o=0$。输出恰为 $(0,1,1,0)$，与异或标签一致。

    **几何**：隐藏空间里类 1 的两个点重合于 $(1,0)$，类 0 的点落在 $(0,0)$ 与 $(2,1)$，一条直线即可分开。取阈值 $1/2$ 时 $h_1-2h_2=1/2$ 的原像：$s<1$ 时化为 $s=1/2$，$s\ge1$ 时化为 $2-s=1/2$ 即 $s=3/2$，故类 1 区域是带状 $1/2<x_1+x_2<3/2$，不是任何半空间，恰是命题 4.1 的壁垒被隐藏层绕开之处。

## 习题

1. 设 $q$ 类 softmax 回归的参数为 $(W,b)$。证明把每个 $b_j$ 同时加上同一常数 $c$ 不改变任何预测与损失，并说明这对损失曲面、Hessian 与优化过程意味着什么，给出两种消除冗余的写法。
2. 设两层多层感知机的输出 $O=HW^{(2)}+b^{(2)}$、$H=\phi(XW^{(1)}+b^{(1)})$，损失为交叉熵的批量平均。用命题 3.2 与命题 5.1 写出 $\partial L/\partial W^{(2)}$ 与 $\partial L/\partial W^{(1)}$，并与线性回归的 $\partial L/\partial w=X^\top(Xw-y)/n$ 比较非凸性的来源。

??? note "习题答案"
    **1.** 每个 $o_j$ 都加上 $c$，由命题 3.1(i) 预测与损失逐点不变。于是沿参数方向 $(0,\,c\mathbf 1)$ 损失恒定：梯度满足 $\sum_j\partial L/\partial b_j=0$，Hessian 至少有一个零特征值，最小化点不唯一，梯度下降会沿该平方向随机游走、损失不降。消除办法：把某一类的 logit 固定为 $0$（如令 $w_q=\mathbf 0$、$b_q=0$），或加 $\ell_2$ 惩罚 $\frac{\lambda}{2}(\lVert W\rVert_2^2+\lVert b\rVert_2^2)$（$\lambda>0$）使平方向有唯一最小点。

    **2.** 由命题 3.2，$G=\partial L/\partial O=(\hat Y-Y)/n$，故 $\partial L/\partial W^{(2)}=H^\top(\hat Y-Y)/n$。由命题 5.1，$\partial L/\partial H=GW^{(2)\top}$，$\partial L/\partial Z=(\partial L/\partial H)\odot\phi'(Z)$，从而 $\partial L/\partial W^{(1)}=X^\top\big((\hat Y-Y)W^{(2)\top}/n\odot\phi'(Z)\big)$。两者的残差结构相同：都是输入转置乘残差；区别在于 $H=\phi(XW^{(1)}+b^{(1)})$ 使 $\partial L/\partial W^{(1)}$ 关于 $W^{(1)}$ 非线性，线性回归的 $X$ 固定、损失关于 $w$ 是二次的，有闭式解，多层感知机则没有。

## 相关页面

- 本区：[机器学习](index.md)：本区全部页面的索引与阅读顺序。
- 先修：[线性代数](../../math/linear-algebra/index.md)：列空间、投影与秩，是命题 1.1 与命题 4.2 的几何语言。
- 后续：[卷积神经网络](d2l-cnn.md)：把全连接层换成局部连接与权重共享，直接沿用本页的仿射层与反向传播。
- 对照：[深度神经网络](bishop-deep.md)：从概率与贝叶斯视角重述网络结构与训练。
