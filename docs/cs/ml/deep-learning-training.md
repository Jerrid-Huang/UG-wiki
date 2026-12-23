# 深度网络的训练：正则化、优化与归一化

训练深度网络时，优化算法负责把训练损失压下去，正则化负责让压出来的解也适用于未见数据。本页先说明训练目标与泛化差距、L2 惩罚和丢弃法（dropout）与早停，再处理鞍点、梯度消失与爆炸、动量与批量归一化，最后给出可直接执行的训练流程与判据。

!!! tip "前置与后续"
    前置：[线性网络与多层感知机](d2l-linear-mlp.md)（仿射模型、交叉熵梯度、反向传播）、[梯度下降法](../../math/opt/gradient-descent.md)（步长、二次型与条件数）；本区索引见[机器学习](index.md)。
    后续：[随机优化算法](../../math/opt/sgd.md)（小批量方差、动量与自适应步长）、[卷积神经网络](d2l-cnn.md)（权重共享与批量归一化的工程写法）、[深度学习的实践方法](deep-practice.md)（学习率搜索与调试）。

## 1. 训练误差、泛化误差与正则化目标

训练集上的平均损失写 $\hat R(\theta)$，未见数据上的期望损失写 $R(\theta)$；训练只看得到前者，要的却是后者。两者的差距同时受模型容量、样本数和先验与任务匹配程度影响。

!!! abstract "定义 1.1（正则化的训练目标）"
    设训练集为 $\{(x^{(i)},y^{(i)})\}_{i=1}^{n}$，其中 $x^{(i)}\in\mathbb{R}^{d}$、$y^{(i)}\in\mathbb{R}$，逐样本损失为 $l$，模型为 $f(\cdot;\theta)$。正则化（regularization）的平均训练目标为

    $$J(\theta)=\hat R(\theta)+\lambda\Omega(\theta)=\frac{1}{n}\sum_{i=1}^{n}l\big(f(x^{(i)};\theta),y^{(i)}\big)+\lambda\,\Omega(\theta),$$

    其中 $\hat R$ 是平均训练损失，惩罚项 $\Omega\ge0$ 编码「什么样的参数算简单」，$\lambda\ge0$ 控制惩罚强度，$\lambda=0$ 时退化为经验风险最小化。

这个定义把正则化统一成「改目标函数」：限制模型族（权重共享）、改造数据（数据增强）、改造训练过程（早停、注入噪声）或平均多个模型，只要训练损失上升而验证损失下降都属于正则化。

!!! abstract "命题 1.1（惩罚形式包含在约束形式中）"
    设 $\lambda>0$，$\theta^\star$ 是 $J(\theta)=\hat R(\theta)+\lambda\lVert\theta\rVert_2^{2}$ 的全局最小值点。取 $r=\lVert\theta^\star\rVert_2$，则 $\theta^\star$ 也是约束问题 $\min\hat R(\theta)$（$\lVert\theta\rVert_2\le r$）的最优解。

??? note "证明"
    **要证**：对任意 $\lVert u\rVert_2\le r$ 都有 $\hat R(u)\ge\hat R(\theta^\star)$。
    **已知**：$J(\theta^\star)\le J(u)$ 对一切 $u$ 成立，$\lambda>0$，$r=\lVert\theta^\star\rVert_2$。
    **第一步**（比较目标）：由 $J(\theta^\star)\le J(u)$ 得 $\hat R(u)\ge\hat R(\theta^\star)+\lambda\big(r^{2}-\lVert u\rVert_2^{2}\big)$。
    **第二步**（丢弃非负项）：$\lVert u\rVert_2\le r$ 使括号非负，乘以 $\lambda>0$ 后仍非负，故 $\hat R(u)\ge\hat R(\theta^\star)$。
    **结论**：每个惩罚强度 $\lambda$ 都对应半径 $r=\lVert\theta^\star\rVert_2$ 的约束问题，惩罚解必是某个约束问题的解。$\square$

反向不自动成立：约束问题的解只在 $\lambda$ 等于相应 KKT 乘子时才满足惩罚形式的一阶条件（对偶与 KKT 条件见[凸函数](../../math/opt/convex-functions.md)）。惩罚形式无约束、可直接用梯度下降；约束形式便于用投影维持，例如把权重限制在球内。

## 2. L2 惩罚与权重衰减

最简单的正则化是直接惩罚参数幅度，它在最小二乘上有闭式解。以下用到的奇异值分解见[线性代数](../../math/linear-algebra/index.md)。

!!! abstract "定义 2.1（L2 正则化与权重衰减）"
    设 $X\in\mathbb{R}^{n\times d}$、$y\in\mathbb{R}^{n}$，平方损失取求和形式。L2 正则化（岭回归，ridge regression）的目标为

    $$J(w)=\frac{1}{2}\lVert Xw-y\rVert_2^{2}+\frac{\lambda}{2}\lVert w\rVert_2^{2},\qquad\lambda>0,$$

    若模型含偏置，偏置通常不参与惩罚；把损失换成平均 $\frac{1}{2n}\lVert Xw-y\rVert_2^{2}$ 只相当于重标定 $\lambda$。

惩罚项不只「让参数小」：它在 $X^\top X$ 的零空间附近给出唯一解，并把条件数从 $\sigma_{\max}^{2}/\sigma_{\min}^{2}$ 改善到 $(\sigma_{\max}^{2}+\lambda)/(\sigma_{\min}^{2}+\lambda)$，数值求解随之稳定。

!!! abstract "命题 2.1（岭解沿奇异方向收缩）"
    设 $n\ge d$，$X=U\Sigma V^\top$ 为瘦奇异值分解，$\Sigma=\operatorname{diag}(\sigma_1,\dots,\sigma_d)$，$u_j$、$v_j$ 分别为 $U$、$V$ 的第 $j$ 列。则定义 2.1 的唯一最小值点为

    $$w_\lambda=\sum_{j=1}^{d}\frac{\sigma_j}{\sigma_j^{2}+\lambda}\,v_j\,u_j^\top y,\qquad Xw_\lambda=\sum_{j=1}^{d}\frac{\sigma_j^{2}}{\sigma_j^{2}+\lambda}\,u_j u_j^\top y,$$

    即每个奇异方向上的拟合值按因子 $\frac{\sigma_j^{2}}{\sigma_j^{2}+\lambda}\in(0,1)$ 收缩，$\sigma_j$ 越小收缩越狠。

??? note "证明"
    **要证**：$w_\lambda$ 满足 $X^\top Xw+\lambda w=X^\top y$，且由该方程唯一确定。
    **已知**：$X^\top X=V\Sigma^{2}V^\top$、$X^\top y=V\Sigma U^\top y$，$V$ 正交，$\lambda>0$，故 $\Sigma^{2}+\lambda I$ 对角元全正。
    **第一步**（求梯度）：$\nabla J=X^\top(Xw-y)+\lambda w$，置零得 $(X^\top X+\lambda I)w=X^\top y$。
    **第二步**（换基）：左乘 $V^\top$，令 $c=V^\top w$，用 $V^\top V=I$ 得 $(\Sigma^{2}+\lambda I)c=\Sigma U^\top y$，逐分量 $c_j=\frac{\sigma_j u_j^\top y}{\sigma_j^{2}+\lambda}$。
    **第三步**（回到原基）：$w_\lambda=Vc=\sum_j\frac{\sigma_j}{\sigma_j^{2}+\lambda}v_j u_j^\top y$，左乘 $X=U\Sigma V^\top$ 得拟合值公式；对角阵可逆故唯一。
    **结论**：正则化在原方向上只做乘性折扣，折扣率随 $\sigma_j^{2}$ 单调递增，$\sigma_j^{2}\ll\lambda$ 的方向几乎被抹平。$\square$

与无正则最小二乘对比：后者在 $\sigma_j>0$ 的方向完全拟合、在零奇异方向由伪逆取 $0$；岭解在所有方向连续收缩。把定义 2.1 代入梯度下降得

$$w\leftarrow w-\eta\big(X^\top(Xw-y)+\lambda w\big)=(1-\eta\lambda)w-\eta X^\top(Xw-y),$$

每步先把权重整体乘上 $1-\eta\lambda$ 再沿数据梯度走，$0<\eta\lambda<1$ 时权重单调收缩向零，这就是权重衰减（weight decay）；$\lambda$ 与 $\eta$ 只以乘积出现，AdamW 的解耦正是为了消除这一耦合。

## 3. 丢弃法、数据增强与早停

丢弃法（dropout）、数据增强（data augmentation）与早停（early stopping）都不改损失的可微性，只在「喂给优化器的数据」或「训练何时停下」上动手脚，因此可与任意优化器叠加。

!!! abstract "定义 3.1（丢弃法）"
    设某层激活为 $h\in\mathbb{R}^{m}$，丢弃概率 $q\in(0,1)$。训练时独立采样掩码 $\mu_j\sim\mathrm{Bernoulli}(1-q)$，掩码乘法记为 $\tilde h=\mu\odot h$；推理时直接使用 $h$。采用反向缩放约定（inverted dropout）时，训练前传与反传使用 $\tilde h/(1-q)$，使两侧期望一致；以下矩公式针对未缩放的 $\tilde h$。

!!! abstract "命题 3.1（丢弃法的期望一致性与方差）"
    设 $\mu_1,\dots,\mu_m$ 相互独立、$\Pr(\mu_j=0)=q$，而 $\tilde h_j=\mu_j h_j$。则 $\mathbb{E}\tilde h_j=(1-q)h_j$、$\operatorname{Var}(\tilde h_j)=q(1-q)h_j^{2}$；对线性读出 $o=w^\top\tilde h$ 有

    $$\mathbb{E}o=(1-q)\,w^\top h,\qquad\operatorname{Var}o=q(1-q)\sum_{j=1}^{m}w_j^{2}h_j^{2}.$$

??? note "证明"
    **要证**：激活与读出层的一阶、二阶矩公式。
    **已知**：$\mu_j$ 独立、$\mathbb{E}\mu_j=1-q$、$\operatorname{Var}\mu_j=q(1-q)$。
    **第一步**（一阶矩）：由期望线性性，$\mathbb{E}\tilde h_j=h_j\mathbb{E}\mu_j=(1-q)h_j$。
    **第二步**（二阶矩）：$h_j$ 为常数，故 $\operatorname{Var}(\mu_jh_j)=h_j^{2}q(1-q)$。
    **第三步**（读出层）：$\mathbb{E}o=\sum_jw_j\mathbb{E}\tilde h_j=(1-q)w^\top h$；独立性使协方差为零，方差可加得 $\operatorname{Var}o=q(1-q)\sum_jw_j^{2}h_j^{2}$。
    **结论**：未缩放时训练输出平均小 $1-q$ 倍，训练侧除以 $1-q$ 才与推理对齐；方差正比于 $w_j^{2}h_j^{2}$，故丢弃法是按样本激活幅度自适应的加权二范数惩罚，不是 L2。$\square$

方差公式说明丢弃法等价于对激活注入乘性噪声；它也可看作 $2^{m}$ 个共享权重的掩码子网络的集成，这被认为是最主要的收益来源。推理时必须保持尺度一致，否则训练与测试的输入分布会相差 $1-q$ 倍。

数据增强把随机性放在输入端：设 $\mathcal{T}$ 是保持标签的变换族，训练目标改为

$$\frac{1}{n}\sum_{i=1}^{n}\mathbb{E}_{t\sim\mathcal{T}}\,l\big(f(t(x^{(i)});\theta),y^{(i)}\big),$$

前提是标签在变换下真的不变——翻转可用于自然图像，却会把数字 $6$ 变成 $9$。

!!! abstract "命题 3.2（早停的等效 L2 强度）"
    设 $J$ 在无正则最小值点 $w^\star$ 附近的二次近似为 $\frac{1}{2}(w-w^\star)^\top H(w-w^\star)$，对称矩阵 $H$ 的特征值为 $\nu_1,\dots,\nu_d$。从 $w_0=0$ 出发做步长 $\eta$ 的梯度下降 $\tau$ 步，所得 $w_\tau$ 在每个特征方向上的分量与 $J+\frac{\alpha}{2}\lVert w\rVert_2^{2}$ 的岭解同形，等效惩罚强度为 $\alpha\approx1/(\eta\tau)$。

??? note "证明"
    **要证**：$\tau$ 步梯度下降的分量因子 $1-(1-\eta\nu_j)^{\tau}$ 与岭解因子 $\nu_j/(\nu_j+\alpha)$ 一阶相同，取 $\alpha=1/(\eta\tau)$。
    **已知**：二次近似下梯度为 $H(w-w^\star)$，迭代为 $w_{k+1}=w_k-\eta H(w_k-w^\star)$，$H=\sum_j\nu_jq_jq_j^\top$ 且 $q_j$ 为正交归一特征向量。
    **第一步**（解递推）：令 $e_k=w_k-w^\star$，则 $e_{k+1}=(I-\eta H)e_k$，故 $w_\tau=\big(I-(I-\eta H)^\tau\big)w^\star$。
    **第二步**（转特征基）：$(w_\tau)_j=\big(1-(1-\eta\nu_j)^\tau\big)w^\star_j$。
    **第三步**（小步长近似）：记 $x=\eta\nu_j$，则 $(1-x)^\tau\approx e^{-x\tau}$，且 $1-e^{-x}\approx\frac{x}{1+x}$，故分量因子 $\approx\frac{\eta\nu_j\tau}{1+\eta\nu_j\tau}=\frac{\nu_j}{\nu_j+1/(\eta\tau)}$。
    **结论**：早停用训练步数换取了与 L2 用参数幅度相同的谱收缩，$\tau$ 越小等效 $\alpha$ 越大，小特征值方向先被压平。$\square$

早停不必把 $\lambda$ 当超参数，只需每轮在验证集上评估并保留最优参数；代价是需要额外验证集，且最优步数 $\tau$ 随学习率与批大小漂移。实践中它与权重衰减并不完全冗余：早停偏向靠近初始点的解，权重衰减偏向靠近原点的解。

## 4. 优化的难点：鞍点与梯度尺度

深度网络的目标非凸，一阶方法只能保证停在梯度足够小的地方；真正的困难是临界点的类型与梯度的尺度。

!!! abstract "定义 4.1（临界点与鞍点）"
    设 $J$ 二阶连续可微，记 $H(w)=\nabla^{2}J(w)$ 为 Hessian。若 $\nabla J(w^\star)=0$，称 $w^\star$ 为临界点；若 $H(w^\star)$ 正定，则 $w^\star$ 是严格局部极小；若 $H(w^\star)$ 同时有正、负特征值，则它是鞍点；若 $H$ 半正定且含零特征值，曲率不足以判定。

一维临界点非极小即极大，高维时曲率沿 $d$ 个独立方向各有符号，全部为正的概率按 $2^{-d}$ 衰减；随机初始化落在精确临界点的概率为零，实际停顿更多来自平坦区与病态条件数。

!!! abstract "命题 4.1（负曲率方向必可下降）"
    设 $\nabla J(w^\star)=0$，$H(w^\star)$ 有特征对 $(\nu,v)$ 满足 $\nu<0$、$\lVert v\rVert_2=1$。则存在 $t_0>0$，使一切 $0<t<t_0$ 都有 $J(w^\star+tv)<J(w^\star)$。

??? note "证明"
    **要证**：$\varphi(t)=J(w^\star+tv)$ 在 $t=0$ 的右邻域内严格小于 $\varphi(0)$。
    **已知**：$J$ 二阶可微，$\nabla J(w^\star)=0$，$H(w^\star)v=\nu v$，$\lVert v\rVert_2=1$，$\nu<0$。
    **第一步**（一阶与二阶导）：$\varphi'(0)=\nabla J(w^\star)^\top v=0$，$\varphi''(0)=v^\top H(w^\star)v=\nu<0$。
    **第二步**（泰勒展开）：$\varphi(t)=\varphi(0)+\frac{1}{2}\nu t^{2}+o(t^{2})$；$o(t^{2})/t^{2}\to0$，故存在 $t_0$ 使 $0<t<t_0$ 时 $\varphi(t)-\varphi(0)\le\frac{1}{4}\nu t^{2}<0$。
    **结论**：沿负特征向量方向函数值必然下降；鞍点处梯度为零并非无路可走，只是梯度信息看不出路。$\square$

一阶梯度下降在临界点附近因梯度为零而停滞，但离开临界点仍有下降方向；牛顿法用 $H^{-1}$ 决定性移动，反而可能被鞍点吸引。深度学习因此偏爱一阶方法加噪声，并用动量或二阶矩估计消除平坦区影响。

!!! abstract "命题 4.2（梯度沿深度为矩阵乘积）"
    设 $K$ 层无偏置、无激活的网络 $h^{(l)}=W^{(l)}h^{(l-1)}$，记 $g^{(l)}=\partial J/\partial h^{(l)}$。则

    $$g^{(0)}=\Big(\prod_{l=1}^{K}W^{(l)\top}\Big)g^{(K)},$$

    乘积中 $W^{(1)\top}$ 位于最右。若所有层共享同一矩阵 $W$，则 $\sigma_{\min}(W)^{K}\lVert g^{(K)}\rVert_2\le\lVert g^{(0)}\rVert_2\le\sigma_{\max}(W)^{K}\lVert g^{(K)}\rVert_2$。

??? note "证明"
    **要证**：链式乘积形式，以及共享矩阵情形下的范数上下界。
    **已知**：$h^{(l)}=W^{(l)}h^{(l-1)}$ 关于 $h^{(l-1)}$ 线性，故 $\partial h^{(l)}/\partial h^{(l-1)}=W^{(l)}$；反向传播为 $g^{(l-1)}=(\partial h^{(l)}/\partial h^{(l-1)})^\top g^{(l)}$。
    **第一步**（单层）：代入得 $g^{(l-1)}=W^{(l)\top}g^{(l)}$。
    **第二步**（归纳）：从 $l=K$ 反复代到 $l=1$，得 $g^{(0)}=W^{(1)\top}W^{(2)\top}\cdots W^{(K)\top}g^{(K)}$。
    **第三步**（共享矩阵与范数界）：$W^{(l)}=W$ 时 $g^{(0)}=(W^\top)^{K}g^{(K)}$，其奇异值为 $W$ 的奇异值的 $K$ 次幂；由 $\sigma_{\min}(A)\lVert x\rVert_2\le\lVert Ax\rVert_2\le\sigma_{\max}(A)\lVert x\rVert_2$ 取 $A=(W^\top)^{K}$ 即得两界。
    **结论**：$\sigma_{\max}(W)<1$ 时梯度按 $\sigma_{\max}^{K}$ 指数消失，$\sigma_{\min}(W)>1$ 时按指数爆炸。$\square$

数值上 $0.9^{50}\approx5.2\times10^{-3}$、$1.1^{50}\approx117$；sigmoid 的导数不超过 $1/4$，每层再乘一个 $1/4$ 会让十层后的梯度只剩百万分之一。缓解手段都瞄准这个乘积：初始化让每层输出方差守恒（输入方差为 $1$、权重零均值时 $n_{\mathrm{in}}\operatorname{Var}(w)\approx1$，$n_{\mathrm{in}}$ 为输入单元数），ReLU 取 $2/n_{\mathrm{in}}$ 补偿一半单元被置零，正交初始化把奇异值钉在 $1$，残差连接把乘积换成和。另一类困难是曲率方向差：在 $f(x_1,x_2)=\frac{1}{2}(x_1^{2}+100x_2^{2})$ 上，步长受最大曲率限制不能超过 $2/100$，$x_1$ 方向每步只缩小约 $2\%$，条件数 $\kappa=100$ 把两个方向的收敛速度拉开一百倍。

## 5. 自适应步长与动量

梯度尺度之外，优化器还会沿方向与坐标分别平滑梯度。设 $g_t=\nabla J(w_t)$。

!!! abstract "定义 5.1（动量、RMSProp 与 Adam）"
    设 $\beta,\beta_1,\beta_2\in[0,1)$。动量法累积速度

    $$v_{t+1}=\beta v_t+g_t,\qquad w_{t+1}=w_t-\eta v_{t+1};$$

    Adam 维护梯度的一阶、二阶矩指数滑动平均

    $$m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\qquad s_t=\beta_2s_{t-1}+(1-\beta_2)g_t^{2},$$

    并以 $w_{t+1}=w_t-\eta\,\hat m_t/(\sqrt{\hat s_t}+\epsilon)$ 更新，其中 $\hat m_t=m_t/(1-\beta_1^{t})$、$\hat s_t=s_t/(1-\beta_2^{t})$ 为偏差修正；RMSProp 只用 $s_t$ 作分母的预条件。

!!! abstract "命题 5.1（恒定梯度下动量的等效步长）"
    若 $g_t\equiv g$、$v_0=0$，则 $v_t=g\frac{1-\beta^{t}}{1-\beta}$，从而 $v_t\to\frac{g}{1-\beta}$：恒定梯度下动量把步长放大 $\frac{1}{1-\beta}$ 倍。$\beta=0.9$ 时 $\beta^{20}\approx0.12$，即只有最近约 $\frac{1}{1-\beta}=10$ 步的梯度有实质贡献。

??? note "证明"
    **要证**：速度的闭式解、极限与记忆长度的量级。
    **已知**：$v_{t+1}=\beta v_t+g$，$v_0=0$，$0\le\beta<1$。
    **第一步**（展开递推）：$v_t=g\sum_{i=1}^{t}\beta^{t-i}=g\sum_{k=0}^{t-1}\beta^{k}$。
    **第二步**（等比求和）：$v_t=g\frac{1-\beta^{t}}{1-\beta}$，由 $\beta<1$ 得 $\beta^{t}\to0$，故 $v_t\to g/(1-\beta)$。
    **第三步**（读权重）：第 $t-k$ 步的梯度进入当前速度时权重为 $\beta^{k}$，衰减到 $e^{-1}$ 所需步数 $-1/\ln\beta\approx1/(1-\beta)$，$\beta=0.9$ 时为 $10$ 步。
    **结论**：动量把均匀步长换成对历史梯度的指数加权平均，方向稳定的分量按 $\eta/(1-\beta)$ 前进，来回抖动的分量因正负相消被压制。$\square$

Adam 的两个分母不是装饰：因 $m_0=0$，$m_t=(1-\beta_1)\sum_{i=1}^{t}\beta_1^{t-i}g_i$ 在梯度平稳时满足 $\mathbb{E}m_t=(1-\beta_1^{t})g$，除以 $1-\beta_1^{t}$ 才无偏；$\beta_1=0.9$ 时第一步只用到真值的一成，$\beta_2=0.999$ 时 $s_1$ 只有真值的千分之一。动量沿方向平滑，二阶矩沿坐标缩放：$1/\sqrt{s_t}$ 放大长期小的坐标、压制长期大的坐标，部分抵消损失曲面的各向异性；代价是对噪声敏感，需要 $\epsilon$ 兜底并在训练后期衰减步长。

## 6. 归一化与训练流程

批量归一化改的是层的输入分布，训练流程则把前述判据串成顺序。

!!! abstract "定义 6.1（批量归一化）"
    设一个小批量（minibatch）中某坐标上的激活为 $x_1,\dots,x_B$。批量归一化（batch normalization，BN）先算批统计量

    $$\mu_B=\frac{1}{B}\sum_{i=1}^{B}x_i,\qquad\sigma_B^{2}=\frac{1}{B}\sum_{i=1}^{B}(x_i-\mu_B)^{2},$$

    再输出 $y_i=\gamma\hat x_i+\beta$，其中 $\hat x_i=\frac{x_i-\mu_B}{\sqrt{\sigma_B^{2}+\epsilon}}$；$\gamma$ 为缩放、$\beta$ 为平移，二者可学习，$\epsilon>0$。训练时用当前批统计量，推理时改用训练期间累积的滑动平均 $\hat\mu,\hat\sigma^{2}$。

把批内输入整体换成 $ax_i+b$（$a>0$）时 $\mu_B\mapsto a\mu_B+b$、$\sigma_B\mapsto a\sigma_B$，$\epsilon=0$ 时标准化值 $\hat x_i$ 逐点不变，前层尺度变化被吸收，改由 $\gamma$ 显式承担。由此可读三步：其一，激活量级不再放大梯度，反向中 $\partial\hat x_i/\partial x_i$ 的量级由 $1/\sigma_B$ 控制，因而可用更大学习率、对初始化更宽容；其二，层间输入的均值方差被钉住，前层参数移动不再层层累积地改变后层输入的分布；其三，$\mu_B,\sigma_B$ 是估计量，批小时噪声大且训练与推理统计量不一致，所以小批量或序列模型改用层归一化、组归一化等不跨样本估计的变体。$\gamma,\beta$ 可学习，当 $B\ge2$ 时该层可逆，它是参数化而非表达能力约束。

训练流程按顺序走能省下大量试错：

1. **划分数据**：训练、验证、测试三份；验证集只用于选超参与早停，测试集只在最后看一次，否则它事实上变成了验证集。
2. **建立基线**：先用闭式解或单层线性模型量出损失量级，再上小网络，确保每个新组件的收益都能比较。
3. **定学习率**：这是唯一必须优先调的超参数，从 $10^{-3}$ 起按 $3\times$ 或 $10\times$ 扫描，看前几百步损失——发散说明过大，几乎不降说明过小或梯度有问题。
4. **看两条曲线**：训练损失高则增大容量、减弱正则、换优化器；训练低而验证高则加强正则、补数据、早停；两者都高且训练不降，问题在优化或实现，先查梯度。
5. **定正则强度与固定随机性**：dropout 常取 $0.1\sim0.5$，权重衰减常取 $10^{-4}\sim10^{-2}$，早停按验证曲线；设定种子、记录每步损失与验证指标，并先用小数据做一次「能否过拟合」的健全性检查。

## 例题

!!! example "例 2.1（岭回归的谱收缩）"
    设 $X=\begin{pmatrix}2&0\\0&1\\0&0\end{pmatrix}$、$y=(4,3,0)^{\top}$，取 $\lambda=1$。求无正则的最小二乘解与定义 2.1 的岭解，并核对各奇异方向上拟合值的收缩比例。

??? note "解答"
    **求解**：无正则最小二乘解 $w$、岭解 $w_\lambda$ 及各方向的拟合值收缩比例。

    由 $X^\top X=\operatorname{diag}(4,1)$、$X^\top y=(8,3)^{\top}$，正规方程给出无正则解 $w=(2,3)$。加正则后 $(X^\top X+I)w=X^\top y$，即 $5w_1=8$、$2w_2=3$，故 $w_\lambda=(1.6,1.5)$。

    奇异值为 $\sigma_1=2$、$\sigma_2=1$，收缩因子分别为 $\frac{4}{4+1}=0.8$ 与 $\frac{1}{1+1}=0.5$。拟合值 $Xw_\lambda=(3.2,1.5,0)^{\top}$ 与 $0.8\times4=3.2$、$0.5\times3=1.5$ 一致，参数等于拟合值除以 $\sigma_j$：$3.2/2=1.6$、$1.5/1=1.5$。$\sigma_2^{2}=1$ 与 $\lambda=1$ 同量级，故该方向只保留一半；$\sigma_1^{2}=4$ 的方向保留八成。

!!! example "例 3.1（早停的等效强度与动量叠加）"
    某网络用步长 $\eta=0.05$ 的梯度下降训练，验证损失在 $\tau=200$ 步后开始回升。按命题 3.2 估计早停的等效 L2 强度；若在此基础上改用动量法 $\beta=0.9$，同一 $\eta$ 下验证损失的最优点会提前还是推后，等效强度又如何变化？

??? note "解答"
    **求解**：早停的等效 L2 强度，以及加入动量后的最优点位置与等效强度。

    直接代入命题 3.2 得 $\alpha\approx\frac{1}{0.05\times200}=0.1$，即早停在 200 步处截断约等于给参数加 $\frac{0.1}{2}\lVert w\rVert_2^{2}$ 的惩罚。

    动量在恒定梯度下把有效步长放大 $\frac{1}{1-\beta}=10$ 倍（命题 5.1），同一 200 步走过的参数距离相当于无动量的 2000 步，故验证损失回升提前到 $\tau\approx20$ 步；代回公式得 $\alpha\approx\frac{1}{0.05\times20}=1$，比原来强十倍。

    这说明加了动量却沿用原早停轮数等于同时加强正则。命题 3.2 的二次近似只在最优点附近成立，梯度不恒定时 $1/(1-\beta)$ 只是量级估计。

## 习题

1. 设 $X=\operatorname{diag}(3,1)\in\mathbb{R}^{2\times2}$、$y=(3,1)^{\top}$、$\lambda=2$，求岭解与无正则解；并证明命题 2.1 中 $\lVert w_\lambda\rVert_2$ 随 $\lambda$ 单调不增。
2. 设某层激活 $h=(1,2,3)^{\top}$、读出权重 $w=(1,1,1)^{\top}$、丢弃概率 $q=0.5$。分别写出「训练不缩放、推理乘 $1-q$」与「训练除 $1-q$（inverted dropout）」两种约定下推理输出的值，并比较两种约定下训练时读出的方差。

??? note "习题答案"
    **1.** 无正则时 $X^\top X=\operatorname{diag}(9,1)$、$X^\top y=(9,1)^{\top}$，解为 $(1,1)$。加正则后 $(9+2)w_1=9$、$(1+2)w_2=1$，得 $w_\lambda=(9/11,\,1/3)\approx(0.818,0.333)$。

    单调性：由命题 2.1，$\lVert w_\lambda\rVert_2^{2}=\sum_j\frac{\sigma_j^{2}(u_j^\top y)^{2}}{(\sigma_j^{2}+\lambda)^{2}}$，每一项都是 $\lambda>0$ 的减函数，故和随 $\lambda$ 单调不增。

    **2.** 不缩放时 $\mathbb{E}o=(1-q)w^\top h=0.5\times6=3$，推理必须乘 $0.5$ 才与训练期望一致，否则直接算 $w^\top h=6$ 偏大一倍。inverted dropout 在训练时用 $\tilde h/(1-q)$，期望已等于 $6$，推理直接用 $h$ 即可。方差方面，前者训练时 $\operatorname{Var}o=q(1-q)\sum_jw_j^{2}h_j^{2}=0.25\times(1+4+9)=3.5$；后者再补因子 $1/(1-q)^{2}=4$，方差为 $14$，即训练扰动更大而推理端无偏。

## 相关页面

- 本区：[机器学习](index.md)：全部页面与四条阅读线的入口。
- 前置：[线性网络与多层感知机](d2l-linear-mlp.md)：仿射模型、交叉熵梯度与反向传播。
- 后续：[随机优化算法](../../math/opt/sgd.md)：小批量方差、动量与自适应步长的系统处理。
- 后续：[深度学习的实践方法](deep-practice.md)：把学习率、正则强度与调试判据落到可执行流程。
- 对照：[深度神经网络](bishop-deep.md)：从概率与贝叶斯角度重述训练与正则化。
