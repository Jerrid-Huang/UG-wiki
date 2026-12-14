# 语言模型：从 N 元语法到大模型

语言模型回答一个问题：**一段文本出现的概率有多大**。这个看似简单的量既是机器翻译、语音识别的打分函数，也是今天大模型逐词生成的全部依据。本页从链式法则出发，经过 N 元语法与神经网络语言模型，落到解码策略与困惑度。

!!! tip "前置与后续"
    前置：条件概率与乘法公式、对数与期望、softmax 与神经网络基础（见 [线性网络与多层感知机](d2l-linear-mlp.md)、[概率分布与推断](bishop-probabilistic.md)）。
    后续：Transformer 结构（见 [循环网络与注意力](d2l-rnn-attention.md)）、预训练与微调、基于人类反馈的强化学习。

## 1. 语言模型与链式法则

!!! abstract "定义 1.1（语言模型）"
    设 $V$ 为词表，$T=w_1w_2\cdots w_L$（$w_t\in V$）为一段文本。**语言模型**是定义在 $V^{*}$ 上的概率分布 $P$：它给出每个词序列的概率 $P(T)$，等价地给出每个位置的条件概率 $P(w_t\mid w_{1:t-1})$。记 $w_{i:j}=w_iw_{i+1}\cdots w_j$。

!!! abstract "定理 1.1（链式分解）"
    对任意 $T=w_1\cdots w_L$，
    
    $$P(T)=\prod_{t=1}^{L}P(w_t\mid w_{1:t-1}),$$
    
    其中约定 $P(w_1\mid w_{1:0})=P(w_1)$。

??? note "证明"
    **要证**：$P(w_1\cdots w_L)=\prod_{t=1}^{L}P(w_t\mid w_{1:t-1})$。
    对 $L$ 归纳。$L=1$ 时两边都是 $P(w_1)$。设结论对 $L-1$ 成立，由条件概率定义
    
    $$P(w_{1:L})=P(w_{1:L-1})\,P(w_L\mid w_{1:L-1}),$$
    
    代入归纳假设即得 $\prod_{t=1}^{L-1}P(w_t\mid w_{1:t-1})\cdot P(w_L\mid w_{1:L-1})=\prod_{t=1}^{L}P(w_t\mid w_{1:t-1})$。$\square$

这条恒等式把「给整句打分」拆成「逐个词打分」，因此语言模型天然是一个**自回归生成器**：每步用已生成的前缀预测下一个词，采到词后再接回前缀继续。

## 2. N 元语言模型

直接估计 $P(w_t\mid w_{1:t-1})$ 需要枚举所有历史，历史上文一变长，计数就急剧稀疏。于是引入截断假设。

!!! abstract "定义 2.1（马尔可夫假设与 N 元语言模型）"
    设 $n\ge 1$。若对一切 $t$ 有
    
    $$P(w_t\mid w_{1:t-1})\approx P(w_t\mid w_{t-n+1:t-1}),$$
    
    则称该模型为 **$n$ 元（N-gram）语言模型**；$n=1,2,3$ 分别称为一元、二元、三元模型。用最大似然估计条件概率：
    
    $$P(w_t\mid w_{t-n+1:t-1})=\frac{C(w_{t-n+1:t})}{C(w_{t-n+1:t-1})},$$
    
    其中 $C(\cdot)$ 是词序列在语料中的出现次数。

为使 $t<n$ 时上式有意义，在句首补 $n-1$ 个 `<bos>`（begin of sequence），句尾补 `<eos>`（end of sequence）。

!!! abstract "命题 2.1（稀疏性）"
    设词表 $|V|=V_0$，语料含 $N$ 个词元。$n$ 元模型需要估计的参数个数为 $V_0^{n}$；当 $n$ 增大时，绝大多数 $n$ 元组从未出现，$C(w_{t-n+1:t})=0$ 使整句概率变为 $0$。

??? note "证明"
    **要证**：$n$ 元模型的参数个数为 $V_0^{n}$。
    每个 $n$ 元组 $(w_{t-n+1},\dots,w_t)\in V^{n}$ 对应一个待估条件概率，共 $V_0^{n}$ 个；语料长度 $N$ 固定时，能被观察到的 $n$ 元组至多 $N$ 个，故 $N\ll V_0^{n}$ 时大量计数为零，链式乘积中出现因子 $0$。$\square$

**平滑**（smoothing）就是给未见过的 $n$ 元组分配非零概率。最简的加一平滑（Laplace）为
    
$$P(w_t\mid w_{t-n+1:t-1})=\frac{C(w_{t-n+1:t})+1}{C(w_{t-n+1:t-1})+V_0},$$
    
更常用的是回退（back-off）、插值与 Kneser–Ney 折扣：把高 $n$ 元的计数按比例「打折」，折扣出来的概率质量分给低阶模型。

!!! example "例 1（二元模型给句子打分）"
    语料由三句组成（已加边界符号）：
    `<bos> 我 爱 自然 语言 <eos>`、`<bos> 我 爱 学习 <eos>`、`<bos> 你 爱 自然 <eos>`。
    求 $P(\text{我 爱 自然 语言})$。

??? note "解答"
    先数计数：$C(\text{<bos> 我})=2$、$C(\text{我 爱})=2$、$C(\text{爱 自然})=2$、$C(\text{自然 语言})=1$、$C(\text{语言 <eos>})=1$；分母为各自前词的出现次数：$C(\text{<bos>})=3$、$C(\text{我})=2$、$C(\text{爱})=3$、$C(\text{自然})=2$、$C(\text{语言})=1$。
    逐项相乘：
    
    $$P=\frac{2}{3}\cdot\frac{2}{2}\cdot\frac{2}{3}\cdot\frac{1}{2}\cdot\frac{1}{1}=\frac{2}{9}\approx0.222.$$
    
    若对 $\text{自然 语言}$ 之后接 `<eos>` 的项改用加一平滑（$V_0$ 取 6），则最后一项变为 $\dfrac{1+1}{2+6}=\dfrac14$，整句概率降为 $\dfrac{2}{3}\cdot1\cdot\dfrac{2}{3}\cdot\dfrac12\cdot\dfrac14=\dfrac{1}{18}$。

## 3. 词元化与词向量

词表不是天然给定的：模型看到的不是「词」而是**词元**（token）。子词切分把罕见词拆成常见片段，既控制词表规模，又能表示未登录词。

!!! abstract "定义 3.1（词元化与词向量）"
    词元化是一个映射 $\tau: \Sigma^{*}\to V^{*}$，把字符串切成词表 $V$ 中的词元序列。词向量是映射 $v: V\to\mathbb{R}^{d}$，把词元 $w$ 表示为 $d$ 维稠密向量 $\boldsymbol{v}_w$（$d\ll |V|$）。

常见子词算法有 BPE（自底向上合并高频相邻符号对）、WordPiece（按似然增益合并）与 Unigram（自顶向下裁剪）。OpenAI 的 `tiktoken` 就是 BPE 的实现，同一个词可能被切成多段：

```python
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
print(enc.encode("Hello, OpenAI!"))          # 词元编号
print([enc.decode_single_token_bytes(i) for i in enc.encode("OpenAI")])
# [b'Open', b'AI'] —— 词表里没有 OpenAI，于是切成两段
```

词向量把离散符号变成可求导的实数向量，$\boldsymbol{v}_w$ 与输出层的权重一起训练；它的几何性质（近义词向量接近）是后续所有神经网络语言模型的基础。

## 4. 神经网络语言模型

### 4.1 前馈神经网络语言模型

!!! abstract "定义 4.1（FFNNLM）"
    沿用 $n$ 元假设，输入定长历史 $w_{t-n+1:t-1}$，依次经过词向量层、隐含层、输出层：
    
    $$\boldsymbol{x}=[\boldsymbol{v}_{w_{t-n+1}};\cdots;\boldsymbol{v}_{w_{t-1}}]\in\mathbb{R}^{(n-1)d},\qquad \boldsymbol{h}=f(\boldsymbol{W}^{\text{hid}}\boldsymbol{x}+\boldsymbol{b}^{\text{hid}}),\qquad \boldsymbol{y}=\operatorname{softmax}(\boldsymbol{W}^{\text{out}}\boldsymbol{h}+\boldsymbol{b}^{\text{out}}),$$
    
    其中 $\boldsymbol{W}^{\text{hid}}\in\mathbb{R}^{m\times(n-1)d}$，$\boldsymbol{W}^{\text{out}}\in\mathbb{R}^{|V|\times m}$，$\boldsymbol{y}\in\mathbb{R}^{|V|}$ 即 $P(\cdot\mid w_{t-n+1:t-1})$。

与前缀计数相比，FFNNLM 用 $\boldsymbol{v}_w$ 共享统计强度：相似的词有相似的向量，没见过的上下文也能插值出合理概率。但它的历史窗口仍被 $n$ 固定，长距离依赖用不上。

### 4.2 循环神经网络语言模型

!!! abstract "定义 4.2（RNNLM）"
    以 $\boldsymbol{h}_0=\boldsymbol{0}$、$w_0=$`<bos>` 起步，每步读入前一个词与上一时刻状态：
    
    $$\boldsymbol{x}_t=[\boldsymbol{v}_{w_{t-1}};\boldsymbol{h}_{t-1}],\qquad \boldsymbol{h}_t=\tanh(\boldsymbol{U}\boldsymbol{v}_{w_{t-1}}+\boldsymbol{V}\boldsymbol{h}_{t-1}+\boldsymbol{b}),\qquad \boldsymbol{y}_t=\operatorname{softmax}(\boldsymbol{W}^{\text{out}}\boldsymbol{h}_t),$$
    
    其中 $\boldsymbol{U}\in\mathbb{R}^{m\times d}$、$\boldsymbol{V}\in\mathbb{R}^{m\times m}$。

RNN 不再显式截断历史：信息被压缩进 $\boldsymbol{h}_t$，理论上可以覆盖任意长前缀。代价是串行计算（第 $t$ 步依赖第 $t-1$ 步）与长程梯度衰减，实践中用 LSTM/GRU 的门控缓解。

### 4.3 Transformer 语言模型

Transformer 用自注意力替代循环：每个位置都能直接读取全部前文，层内计算可并行，训练时一次前向就能得到所有位置的预测。GPT 系列是**仅解码器**结构——掩码自注意力保证位置 $t$ 只能看见 $1..t-1$，位置编码补回词序信息，输出层仍是 softmax 下一个词。

参数量的粗略估算是理解「大模型」的起点：每层注意力有 $4d^2$ 个权重（$\boldsymbol{W}_Q,\boldsymbol{W}_K,\boldsymbol{W}_V,\boldsymbol{W}_O$），前馈层约 $8d^2$，$L$ 层合计约 $12Ld^2$，再加上词嵌入 $|V|d$。

## 5. 解码策略

训练好的模型给出的是分布，生成时要从分布里取词。取法不同，文本的风格差别很大。

!!! abstract "定义 5.1（温度采样）"
    设模型在词表上的原始打分为 $x_i$，温度 $\tau>0$，则
    
    $$\operatorname{softmax}(x_i/\tau)=\frac{\exp(x_i/\tau)}{\sum_j\exp(x_j/\tau)}.$$
    
    $\tau\to0$ 时分布退化为 argmax（贪心），$\tau\to\infty$ 时趋于均匀分布。

其余三种常用策略：**贪心搜索**每步取最大概率词（确定、易重复）；**Top-$k$** 只在概率最大的 $k$ 个词中采样；**Top-$p$**（核采样）只在累计概率不超过 $p$ 的最小词集合中采样。

!!! example "例 2（Top-$k$、Top-$p$ 与温度）"
    某步模型给出四个候选：篮球 0.3、桥牌 0.4、椅子 0.2、香蕉 0.1。分别求 $k=2$ 的 Top-$k$ 分布、$p=0.8$ 的 Top-$p$ 分布，以及 $\tau=0.5$ 时的温度分布。

??? note "解答"
    按概率降序：桥牌 0.4、篮球 0.3、椅子 0.2、香蕉 0.1。
    **Top-$k$（$k=2$）**：保留 {桥牌, 篮球}，归一化后为 $\frac{0.4}{0.7}\approx0.571$ 与 $\frac{0.3}{0.7}\approx0.429$。
    **Top-$p$（$p=0.8$）**：累加 0.4、0.4+0.3=0.7 ≤ 0.8；再加椅子得 0.9 > 0.8，故集合仍是 {桥牌, 篮球}，分布同上。若 $p=0.9$ 则要被裁掉 0.1 的香蕉之外还须保留椅子，集合为 {桥牌, 篮球, 椅子}。
    **温度（$\tau=0.5$）**：取 $x_i=\ln p_i=(-1.204,-0.916,-1.609,-2.303)$，除以 0.5 后过 softmax，得 $(0.300,0.534,0.133,0.033)$——分布比原始更尖锐（$\tau<1$ 更确定，$\tau>1$ 更随机）。

## 6. 语言模型的评价

两类评价：**外部评价**把语言模型接进下游任务（翻译、摘要），看任务指标；**内部评价**只看模型给测试文本打了多高的概率。后者最常用的指标是困惑度。

!!! abstract "定义 6.1（困惑度）"
    设测试集含 $L$ 个词元，模型给出概率 $P(w_t\mid w_{1:t-1})$，则定义
    
    $$\mathrm{PP}=\left(\prod_{t=1}^{L}P(w_t\mid w_{1:t-1})\right)^{-1/L}=\exp\left(-\frac{1}{L}\sum_{t=1}^{L}\ln P(w_t\mid w_{1:t-1})\right).$$

!!! abstract "命题 6.1（均匀模型与最优模型）"
    (i) 若模型对每个词元都给 $1/|V|$，则 $\mathrm{PP}=|V|$；(ii) 若模型对测试集给的概率为 $1$，则 $\mathrm{PP}=1$；对任何模型恒有 $\mathrm{PP}\ge1$。

??? note "证明"
    **要证**：均匀分布时 $\mathrm{PP}=|V|$，且 $\mathrm{PP}\ge1$。
    (i) 每项 $P=1/|V|$，乘积 $=|V|^{-L}$，开 $-1/L$ 次方得 $|V|$。(ii) 每个 $P\le1$，故乘积 $\le1$，其 $(-1/L)$ 次方 $\ge1$；等号当且仅当所有 $P=1$。$\square$

!!! example "例 3（由概率算困惑度）"
    某模型对一条 5 词句子的逐词概率为 $0.2,0.3,0.4,0.5,0.25$，求困惑度。

??? note "解答"
    乘积 $=0.2\times0.3\times0.4\times0.5\times0.25=3\times10^{-3}$。
    
    $$\mathrm{PP}=(3\times10^{-3})^{-1/5}=e^{\frac{1}{5}\ln(1/0.003)}=e^{1.162}\approx3.19.$$
    
    等价地，困惑度 3.19 意味着模型的确定程度相当于在 3.19 个等概率候选里猜——远小于词表大小，说明模型确实学到了结构。

真实使用中困惑度只是快速体检：书里也提醒，困惑度低并不总意味着下游任务更好，两者只是正相关。Permutation 之外，生成质量还要看人工评测、任务指标与安全性评估。

!!! abstract "命题 6.2（困惑度即平均交叉熵的指数）"
    记平均负对数似然 $H=-\frac{1}{L}\sum_{t}\ln P(w_t\mid w_{1:t-1})$（以 nat 为单位），则 $\mathrm{PP}=e^{H}$；若以 2 为底取对数，则 $\mathrm{PP}=2^{H_2}$。

??? note "推导"
    **目标**：把定义 6.1 的连乘写成平均对数形式。
    对 $\mathrm{PP}=\left(\prod_t P_t\right)^{-1/L}$ 两边取对数：
    $\ln\mathrm{PP}=-\frac{1}{L}\sum_t\ln P_t=H,$
    再取指数即得 $\mathrm{PP}=e^{H}$。因为 $\log_2 x=\ln x/\ln2$，换底后 $H_2=H/\ln2$，故 $\mathrm{PP}=2^{H_2}$。$\square$

**结论**：困惑度不是新指标，它就是训练损失（交叉熵）的指数。训练时 log 打印的 `loss` 直接决定了验证集困惑度，这也是为什么大模型论文常把两者混用。

## 例题

!!! example "例 4（三元模型的参数与稀疏）"
    设词表 $|V|=50000$，语料 100 万个词元。分别估计一元、二元、三元模型需要估计的参数个数，并说明哪一个在语料中几乎无法估计。

??? note "解答"
    一元 $|V|-1\approx5\times10^{4}$；二元 $|V|^2=2.5\times10^{9}$；三元 $|V|^3=1.25\times10^{14}$。语料只有 $10^{6}$ 个词元，最多观察到 $10^{6}$ 个三元组，占 $1.25\times10^{14}$ 的百亿分之一，绝大多数三元组计数为零，因此三元模型必须依赖平滑或回退。

## 习题

1. 用例 1 的语料，计算 $P(\text{你 爱 自然})$（二元模型）。
2. 证明：若模型给每个词元相同概率 $q$，则 $\mathrm{PP}=1/q$；并说明为什么 $\mathrm{PP}=|V|$ 对应「完全不会」的模型。
3. 给定候选分布 $(0.5,0.25,0.15,0.1)$，分别求 $k=3$ 的 Top-$k$ 集合与 $p=0.75$ 的 Top-$p$ 集合。

??? note "习题答案"
    1. $P(\text{<bos> 你})=1/3$，$P(\text{你 爱})=1/1$，$P(\text{爱 自然})=2/3$，$P(\text{自然 <eos>})=1/2$，故 $P=\frac13\cdot1\cdot\frac23\cdot\frac12=\frac19$。
    2. 每项 $q$，乘积 $q^{L}$，$\mathrm{PP}=q^{-1}$。当 $q=1/|V|$ 时 $\mathrm{PP}=|V|$，即在词表上均匀乱猜——这是没有任何信息的基线，故困惑度越小模型越好。
    3. Top-$k$（$k=3$）$=\{0.5,0.25,0.15\}$；Top-$p$（$p=0.75$）：$0.5+0.25=0.75\le0.75$，再加 0.15 会超过，故集合为 $\{0.5,0.25\}$（恰好取到累计 0.75）。

## 相关页面

- [线性网络与多层感知机](d2l-linear-mlp.md)：softmax、交叉熵与反向传播，本页第 4 节的前置。
- [循环网络与注意力](d2l-rnn-attention.md)：RNN/LSTM 与 Transformer 的结构细节。
- [概率分布与推断](bishop-probabilistic.md)：条件概率、似然与指数族。
- [密度估计与 EM 算法](density-estimation.md)：最大似然与混合模型，语言模型训练目标的来源。
- [深度学习的训练与调优](deep-learning-training.md)：批量、学习率与正则化。
- [最优性条件](../opt/optimality.md) 与 [随机优化算法](../opt/sgd.md)：语言模型训练用的 SGD/Adam 的最优化视角。

## 教材出处

教材：《大模型导论》（人工智能领域「101 计划」系列教材），第 3 章「语言模型」，p.1–38（OCR 样章）。
