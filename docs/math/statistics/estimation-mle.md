# 点估计：矩估计与最大似然

样本只有有限个数字，总体却是一个含未知参数的分布族——点估计（point estimation）就是在这两者之间搭一座桥，给出参数的单个数值猜测。这一页写清两种最常用的搭法：把样本矩硬对上总体矩的矩估计（method of moments），以及把「已发生的数据最可能出现」写成目标函数的极大似然估计（maximum likelihood estimate）。顺着似然方程我们会遇到内点解与边界解的分岔，看到不变性为什么让估计量自动传递，最后用偏差与均方误差判断两个都合理的估计谁更好。

!!! tip "前置与后续"
    前置：样本、统计量、无偏与相合的定义见[统计推断](../probability/statistical-inference.md)，随机变量与期望方差见[概率论基础](../probability/foundations.md)。
    后续：似然方程一般没有闭式解，求根靠[非线性方程求根](../numerical-analysis/nonlinear-equations.md)；把 EM 真正用到混合模型上见[密度估计与 EM 算法](../../ml/density-estimation.md)。

## 1. 矩估计：用样本矩对总体矩

大数律保证样本矩 $m_j=\frac1n\sum_{i=1}^n X_i^j$ 依概率收敛到总体矩 $\mu_j(\theta)=\mathbb{E}_\theta X^j$：样本够多时两者应该差不多。矩估计把这句「应该差不多」直接当成等式来用，解一个关于未知参数的方程组；它的好处是只需要各阶矩的表达式，不必知道密度长什么样。

!!! abstract "定义 1.1（矩估计）"
    设总体 $X$ 的分布由 $k$ 维参数 $\theta=(\theta_1,\dots,\theta_k)$ 决定，第 $j$ 阶总体矩为 $\mu_j(\theta)=\mathbb{E}_\theta X^j$。若方程组
    
    $$\mu_j(\theta)=m_j,\qquad j=1,\dots,k$$
    
    有解，则任一解 $\hat\theta$ 称为 $\theta$ 的**矩估计**（method of moments estimator）。参数有 $k$ 个就取到第 $k$ 阶矩；必要时也可改用中心矩 $\mathbb{E}(X-\mathbb{E}X)^j$。伯努利的 $\mu_1=p$ 给出 $\hat p=\bar X$，均匀分布 $U(0,\theta)$ 的 $\mu_1=\theta/2$ 给出 $\hat\theta=2\bar X$。

矩估计的定位是「一定算得出来、通常相合、但不最优」，两个毛病要记住。**一是可能给出不可行的值**：对 $U(0,\theta)$，若某个观测大到 $\max_i X_i>2\bar X$，那么 $2\bar X$ 连「$\theta$ 不小于全部观测」都做不到。**二是可能不存在**：柯西分布没有一阶矩，方程组无从写起。因此它更适合当起点——给数值优化提供初值，再交给似然去修正。

## 2. 似然、得分方程与边界解

矩估计不问「哪个参数最能解释这份数据」，只问「哪个参数的矩与样本矩相符」。极大似然换一个提问方式：把已看到的观测当作固定事实，问参数取什么值时这份数据出现的概率最大。它把「合理」全部押在模型自身给出的概率上，所以比矩估计用得多，也更依赖模型是否正确。

!!! abstract "定义 2.1（似然函数与最大似然估计）"
    设 $X_1,\dots,X_n$ 独立同分布，密度或质量函数为 $f(x;\theta)$，观测值为 $x_1,\dots,x_n$。把联合密度看作 $\theta$ 的函数
    
    $$L(\theta)=\prod_{i=1}^n f(x_i;\theta),\qquad \ell(\theta)=\log L(\theta)=\sum_{i=1}^n\log f(x_i;\theta),$$
    
    分别称为**似然函数**（likelihood function）与**对数似然**（log-likelihood）；使 $L$ 在参数空间 $\Theta$ 上取最大的 $\hat\theta$ 称为 $\theta$ 的**最大似然估计**（maximum likelihood estimate，MLE）。

取对数是技术动作，但值得说清三件事：$\log$ 严格增，最大值点不动；连乘变求和，导数可以逐项算；$n$ 大时连乘会下溢，求和不会。

!!! abstract "定义 2.2（得分函数与似然方程）"
    若 $\theta\mapsto f(x;\theta)$ 可微，则 $S(\theta)=\partial_\theta\ell(\theta)=\sum_{i=1}^n\partial_\theta\log f(x_i;\theta)$ 称为**得分函数**（score function），方程 $S(\theta)=0$ 称为**似然方程**（likelihood equation）。它的根只保证斜率为零，还得回头确认取到的是最大值。

!!! abstract "定理 2.1（内点最大值的必要条件）"
    设 $\Theta$ 是开区间，$\ell$ 在 $\Theta$ 上可微，$\hat\theta\in\Theta$ 是 $\ell$ 的最大值点，则 $S(\hat\theta)=0$。

??? note "证明"
    **要证**：最大值点落在参数空间内部时，它满足似然方程 $S(\hat\theta)=0$。
    
    **已知**：$\Theta$ 是开区间，存在 $\varepsilon>0$ 使 $(\hat\theta-\varepsilon,\hat\theta+\varepsilon)\subset\Theta$；(2) $\ell$ 在 $\Theta$ 上可微；(3) 对一切 $\theta\in\Theta$ 有 $\ell(\theta)\le\ell(\hat\theta)$。
    
    **第一步**（化成一元问题）：令 $\varphi(h)=\ell(\hat\theta+h)$，$|h|<\varepsilon$。则 $\varphi$ 在 $h=0$ 取最大值，且 $\varphi'(0)=\ell'(\hat\theta)=S(\hat\theta)$，问题归约为「可微函数在内点取极大值」。
    
    **第二步**（左右差商夹出零）：$h>0$ 时 $\frac{\varphi(h)-\varphi(0)}{h}\le0$，令 $h\downarrow0$ 得 $\varphi'(0)\le0$；$h<0$ 时差商 $\ge0$，令 $h\uparrow0$ 得 $\varphi'(0)\ge0$。
    
    **结论**：两端夹得 $\varphi'(0)=S(\hat\theta)=0$。$\square$

定理 2.1 反过来不成立：似然方程的根也可能是极小值点或拐点，必须逐个检查；更关键的是**最大值可以落在边界上**，那时似然方程没有根，只能直接读 $L$ 的形状。

!!! abstract "命题 2.2（端点参数的边界解）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $U(0,\theta)$，记 $m=\max_i X_i$，则 $\hat\theta=m$。它落在参数空间 $[m,\infty)$ 的左端点，似然方程在可行域内无解。

??? note "推导"
    **要证**：$\theta\mapsto L(\theta)$ 在可行域 $[m,\infty)$ 上的最大值点是 $m$。
    
    **已知**：$U(0,\theta)$ 的密度为 $\theta^{-1}\mathbf{1}\{0\le x\le\theta\}$，样本独立，故 $L(\theta)=\theta^{-n}\mathbf{1}\{\theta\ge m\}$。
    
    **第一步**（砍掉不可行域）：$\theta<m$ 时必有某个 $x_i>\theta$，该点密度为零使 $L(\theta)=0$；故最大值只能在 $[m,\infty)$ 上找，那里指示函数恒为 $1$。
    
    **第二步**（在剩余区间上单调）：$[m,\infty)$ 上 $L(\theta)=\theta^{-n}$ 严格递减，得分 $S(\theta)=-n/\theta$ 恒为负、没有零点。
    
    **结论**：最大值在左端点 $\theta=m$ 取得。$\square$

似然方程一般是非线性的：多参数时要联立方程组，更复杂的模型干脆没有闭式解。这时 $\hat\theta$ 就变成一个「求 $S(\theta)$ 零点」的数值问题——Newton 法把 $\partial_\theta S$ 当作斜率迭代，把斜率换成期望信息 $\mathbb E_\theta[-\partial_\theta S(\theta)]$ 就得到 Fisher 得分法。数值上还有陷阱：算出的根可能只是极小值，必须比较多个根处的似然值，并单独检查边界与远处的行为。

## 3. 三个闭式解

多数常见分布的似然方程都能解出来，区别只在代数长短。下面三个例子各占一类：伯努利是「离散、且与矩估计重合」，正态是「多参数、依次求解」，泊松是「一阶矩本身就是参数」。

**伯努利**：设 $X_i\sim\mathrm{Bernoulli}(p)$，记 $k=\sum_{i=1}^n x_i$，则 $\ell(p)=k\log p+(n-k)\log(1-p)$，而

$$\ell'(p)=\frac{k}{p}-\frac{n-k}{1-p},\qquad \ell''(p)=-\frac{k}{p^2}-\frac{n-k}{(1-p)^2}<0,$$

令 $\ell'(p)=0$ 得 $\hat p=k/n=\bar X$；二阶导恒负说明 $\ell$ 是凹函数，驻点就是唯一最大点。矩估计用 $\mu_1=p$ 也得到 $\bar X$——一阶矩是 $p$ 的一一函数，似然又只通过 $k=\sum x_i$ 依赖数据，两条路解的是同一个方程。

!!! abstract "定理 3.1（正态总体的极大似然估计）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal N(\mu,\sigma^2)$，则 $\hat\mu=\bar X$，$\hat\sigma^2=\frac1n\sum_{i=1}^n(X_i-\bar X)^2$。

??? note "推导"
    **要证**：对数似然 $\ell(\mu,\sigma^2)$ 的最大值点即上述两个表达式。
    
    **已知**：$f(x;\mu,\sigma^2)=(2\pi\sigma^2)^{-1/2}\exp\!\big(-\frac{(x-\mu)^2}{2\sigma^2}\big)$，样本独立同分布，且 $\ell$ 在 $(\mu,\sigma^2)\in\mathbb R\times(0,\infty)$ 上可微。
    
    **第一步**（写出对数似然）：$\ell=-\frac n2\log(2\pi)-\frac n2\log\sigma^2-\frac{1}{2\sigma^2}\sum_i(x_i-\mu)^2$，前两项不含 $\mu$。
    
    **第二步**（先求 $\mu$）：$\partial_\mu\ell=\frac{1}{\sigma^2}\sum_i(x_i-\mu)$，令其为零得 $\hat\mu=\bar x$；该方程与 $\sigma^2$ 无关，故可先把 $\mu$ 定死。
    
    **第三步**（再求 $\sigma^2$）：$\partial_{\sigma^2}\ell=-\frac{n}{2\sigma^2}+\frac{1}{2\sigma^4}\sum_i(x_i-\bar x)^2$，令其为零得 $\hat\sigma^2=\frac1n\sum_i(x_i-\bar x)^2$。
    
    **结论**：分母是 $n$ 而不是 $n-1$，故 $\hat\sigma^2$ 有偏；但比值 $\frac{n}{n-1}\to1$，偏差随 $n$ 消失，与后文的偏差分析一致。$\square$

**泊松**：$X_i\sim\mathrm{Poisson}(\lambda)$，$\ell(\lambda)=\big(\sum_i x_i\big)\log\lambda-n\lambda-\sum_i\log x_i!$，令 $\ell'(\lambda)=\frac{1}{\lambda}\sum_i x_i-n=0$ 得 $\hat\lambda=\bar X$，与 $\mu_1=\lambda$ 给出的矩估计相同。

## 4. 不变性与大样本性质

同一份数据往往要估的不止 $\theta$：算出 $\sigma^2$ 后还想要 $\sigma$，算出 $p$ 后还想要优势比 $p/(1-p)$。如果每换一个目标就得重解一次似然方程，MLE 会很难用；不变性保证「先估 $\theta$、再代入变换」就是正确答案。

!!! abstract "定理 4.1（不变性）"
    设 $\hat\theta$ 是 $\theta$ 的 MLE，$g:\Theta\to\mathbb R$ 为任意函数，记 $\eta=g(\theta)$。以诱导似然 $L^*(\eta)=\sup_{\theta:g(\theta)=\eta}L(\theta)$ 作为 $\eta$ 的似然，则 $g(\hat\theta)$ 是 $\eta$ 的 MLE。

??? note "证明"
    **要证**：对一切 $\eta$ 有 $L^*(\eta)\le L^*(g(\hat\theta))$，即 $g(\hat\theta)$ 使诱导似然取到最大。
    
    **已知**：$\hat\theta$ 是 $L$ 的最大值点，即对一切 $\theta\in\Theta$ 有 $L(\theta)\le L(\hat\theta)$；(2) $L^*(\eta)$ 是 $L$ 在集合 $\{\theta:g(\theta)=\eta\}$ 上取的上确界。
    
    **第一步**（给出上界）：任取 $\theta\in\Theta$，令 $\eta=g(\theta)$，则 $L(\theta)\le L(\hat\theta)\le L^*(g(\hat\theta))$，所以 $L^*(g(\hat\theta))$ 是 $L$ 在 $\Theta$ 上的一个上界。
    
    **第二步**（上确界不超过该上界）：$L^*(\eta)$ 是一族 $L(\theta)$ 的上确界，而每个 $L(\theta)$ 都不超过 $L^*(g(\hat\theta))$，故 $L^*(\eta)\le L^*(g(\hat\theta))$；又 $\eta=g(\hat\theta)$ 的原像含 $\hat\theta$，等号可以取到。
    
    **结论**：$g(\hat\theta)$ 最大化 $L^*$。$\square$

注意 $g$ 不必一一对应：多对一时 $g(\hat\theta)$ 照样是 MLE，但反过来由 $\hat\eta$ 唯一复原 $\hat\theta$ 就不可能了。这条定理正是「$\hat\sigma=\sqrt{\hat\sigma^2}$」「用 $\hat p/(1-\hat p)$ 估计优势比」这类操作的合法性来源。

另一条相关观察：在指数族里 MLE 只通过充分统计量依赖数据——伯努利只看 $k=\sum_i x_i$，正态只看 $(\sum_i x_i,\sum_i x_i^2)$。这正是前两个例子中估计量只依赖「几个和」的原因，也再次说明矩估计与 MLE 为什么会在伯努利的参数上重合。

大样本下 MLE 还有一层理由：在正则条件下它相合，并且

$$\sqrt n\,(\hat\theta-\theta)\xrightarrow{\ d\ }\mathcal N\big(0,I(\theta)^{-1}\big),\qquad I(\theta)=\mathbb E_\theta\big[(\partial_\theta\log f(X;\theta))^2\big],$$

其中 $I(\theta)$ 是单样本的 Fisher 信息。渐近方差恰好是 Cramér–Rao 下界的倒数，所以 $n$ 大时 MLE 已无可再优；这也解释了为什么几个都相合的估计量在大样本里难分高下——它们在这一层次上打平。

## 5. EM 的直观：把求和拆成两步

有些模型是分层的：每个观测先抽一个看不见的标签 $Z_i$，再由标签决定用哪个分布生成 $X_i$。完整数据 $(x_i,z_i)$ 的对数似然是一串求和，很干净；可我们只看到 $x_i$，边缘化之后对数里出现「对 $Z$ 求和再取对数」，求导会把所有参数耦合在一起，闭式解通常不存在。EM（expectation–maximization）的思路是：不硬啃这个 $\log\sum$，而是拿当前参数猜一次标签的分布，把猜出的权重当作已知做一次简单的最大似然，再更新猜测。

!!! abstract "定义 5.1（EM 算法）"
    设观测为 $x=(x_1,\dots,x_n)$，隐变量为 $z$，参数为 $\theta$。从初值 $\theta^{(0)}$ 出发交替迭代两步：
    
    - **E 步**（求期望）：$Q(\theta\mid\theta^{(t)})=\mathbb E_{Z\mid x,\theta^{(t)}}\big[\log p(x,Z;\theta)\big]$，即在当前参数下对隐变量取条件期望；
    - **M 步**（最大化）：$\theta^{(t+1)}=\arg\max_{\theta}Q(\theta\mid\theta^{(t)})$。
    
    两步反复直到 $Q$ 或观测对数似然 $\ell$ 的变化小于阈值，输出当前 $\theta$。

以两成分混合为例，E 步算出的是**责任度**（responsibility）

$$w_{ik}=\frac{\pi_k f_k(x_i;\theta_k)}{\sum_{j=1}^2\pi_j f_j(x_i;\theta_j)},\qquad k=1,2,$$

它读作「第 $i$ 个观测有多大比例该归第 $k$ 个成分」。于是 M 步不过是加权版的 MLE：$\hat\pi_k=\frac1n\sum_i w_{ik}$，正态成分的均值就是加权平均 $\frac{\sum_i w_{ik}x_i}{\sum_i w_{ik}}$。由 Jensen 不等式可证 $\ell(\theta^{(t+1)})\ge\ell(\theta^{(t)})$，即每一步都不退步；但收敛到的是局部极大而非全局，初值仍然重要。

## 6. 偏差与均方误差

「最大似然」这个名字容易让人以为它处处最优，其实它只承诺了一件事：在给定模型下让数据最可能出现。判断估计量的好坏是另一套标准——偏差衡量系统性偏离，方差衡量抖动，两者合成一个数就是均方误差（mean squared error）。

!!! abstract "定义 6.1（偏差与均方误差）"
    设 $\hat\theta$ 用来估计 $\theta$。$\operatorname{bias}(\hat\theta)=\mathbb E_\theta\hat\theta-\theta$ 称为**偏差**（bias），不为零时称 $\hat\theta$ **有偏**；$\operatorname{MSE}(\hat\theta)=\mathbb E_\theta(\hat\theta-\theta)^2$ 称为**均方误差**。若 $\operatorname{bias}=0$ 对一切 $\theta$ 成立，称 $\hat\theta$ **无偏**（unbiased）。

!!! abstract "定理 6.1（均方误差分解）"
    设 $\mathbb E_\theta\hat\theta^2<\infty$，则 $\operatorname{MSE}(\hat\theta)=\operatorname{Var}_\theta\hat\theta+\big(\operatorname{bias}(\hat\theta)\big)^2$。

??? note "证明"
    **要证**：$\mathbb E_\theta(\hat\theta-\theta)^2=\operatorname{Var}_\theta\hat\theta+(\mathbb E_\theta\hat\theta-\theta)^2$。
    
    **已知**：$\hat\theta$ 的二阶矩有限，故期望与方差都存在；(2) $\operatorname{Var}\hat\theta=\mathbb E(\hat\theta-\mathbb E\hat\theta)^2$。
    
    **第一步**（中心化再展开）：记 $\mu_0=\mathbb E_\theta\hat\theta$，则 $\hat\theta-\theta=(\hat\theta-\mu_0)+(\mu_0-\theta)$，平方取期望后得到三项
    
    $$\mathbb E(\hat\theta-\mu_0)^2+2(\mu_0-\theta)\,\mathbb E(\hat\theta-\mu_0)+(\mu_0-\theta)^2.$$
    
    **第二步**（中间项消失）：$\mathbb E(\hat\theta-\mu_0)=\mathbb E\hat\theta-\mu_0=0$，故中间项为零，只剩一项方差、一项常数。
    
    **结论**：第一项即 $\operatorname{Var}\hat\theta$，第二项即偏差的平方。$\square$

回到 $U(0,\theta)$ 这个什么都能算的例子，比较三个估计（记 $m=\max_i X_i$）：

- MLE $\hat\theta_1=m$：$\mathbb E\hat\theta_1=\frac{n}{n+1}\theta$，$\operatorname{Var}\hat\theta_1=\frac{n}{(n+1)^2(n+2)}\theta^2$，故 $\operatorname{MSE}=\frac{2}{(n+1)(n+2)}\theta^2$；
- 缩放修正 $\hat\theta_2=\frac{n+1}{n}m$：无偏，$\operatorname{MSE}=\frac{1}{n(n+2)}\theta^2$；
- 矩估计 $\hat\theta_3=2\bar X$：无偏，$\operatorname{MSE}=\frac{\theta^2}{3n}$。

当 $n\ge2$ 时 $\frac{1}{n(n+2)}<\frac{2}{(n+1)(n+2)}$，所以**无偏的缩放版反而比 MLE 本身更好**；当 $n\ge3$ 时更有 $\frac{2}{(n+1)(n+2)}<\frac{1}{3n}$，两者都优于矩估计。结论很清楚：MLE 不必无偏，也不必是小样本下 MSE 最小者，它的优势是渐近的——相合加渐近有效。反过来，为消掉一点偏差而让方差暴涨，同样不可取。

偏差在 $n\to\infty$ 时趋于零，称为**渐近无偏**，它比无偏更弱也更容易满足：$\hat\sigma^2$ 有偏却相合，而 $S^2=\frac{1}{n-1}\sum_i(X_i-\bar X)^2$ 无偏，两者的相对差距只有 $1/n$ 量级，大样本里这点区别可以忽略，小样本里才值得为它换一个公式。

## 例题

!!! example "例 1.1（几何分布：两种方法重合）"
    某产品每次试验成功的概率为 $p$，独立重复试验直到首次成功。记录首次成功前的失败次数，五次观测为 $3,1,0,2,4$。求 $p$ 的矩估计与 MLE。

??? note "解答"
    记 $X$ 为首次成功前的失败次数，则 $\Pr(X=k)=(1-p)^kp$，$k=0,1,2,\dots$，且 $\mathbb EX=\frac{1-p}{p}$。
    
    **矩估计**：令 $\frac{1-p}{p}=\bar x$，得 $\hat p=\frac{1}{1+\bar x}$。数据给出 $\bar x=\frac{3+1+0+2+4}{5}=2$，故 $\hat p=\frac13$。
    
    **MLE**：$\ell(p)=5\log p+10\log(1-p)$，得分 $S(p)=\frac{5}{p}-\frac{10}{1-p}$，令零得 $p=\frac{5}{15}=\frac13$。
    
    两者相同并非巧合：$\mathbb EX$ 是 $p$ 的一一函数，似然也只通过 $K=\sum_i x_i$ 依赖数据，两种方法解的是同一个方程。$\square$

!!! example "例 2.1（均匀分布：不可行解与边界解）"
    $n=4$ 的观测为 $0.2,0.7,0.5,0.9$，来自 $U(0,\theta)$。分别用矩估计、MLE 与无偏修正求 $\theta$；若观测换成 $0.1,0.2,0.3,0.95$，结论怎么变？

??? note "解答"
    **第一组**：$\bar x=0.575$，$m=0.9$。矩估计 $2\bar x=1.15$；MLE 为 $m=0.9$；无偏修正 $\frac{n+1}{n}m=\frac54\times0.9=1.125$。
    
    **第二组**：$\bar x=0.3875$，$m=0.95$。矩估计 $2\bar x=0.775<0.95=m$——这个值小于观测到的最大值，$U(0,0.775)$ 根本生不出 $0.95$，所以它是**不可行估计**；MLE 仍给出 $0.95$，落在合法区域 $[m,\infty)$ 内。
    
    可见边界解不只是技术细节：MLE 用上了「$\theta$ 必须覆盖全部观测」这条硬约束，而矩估计只用了均值信息，可以把参数推到物理上不可能的位置。$\square$

!!! example "例 3.1（对数正态：不变性的一次实际使用）"
    三个观测 $1.2,\ 2.0,\ 3.5$ 来自对数正态分布，即 $\log X\sim\mathcal N(\mu,\sigma^2)$。求 $\mu$、$\sigma^2$ 以及中位数 $e^{\mu}$ 的 MLE。

??? note "解答"
    记 $y_i=\log x_i$，得 $0.182,\ 0.693,\ 1.253$。对数变换是一一的，故 $y_1,y_2,y_3$ 就是正态样本，可直接套用定理 3.1：
    
    $$\bar y=\frac{0.182+0.693+1.253}{3}\approx0.709,\qquad \hat\sigma^2=\frac1n\sum_i(y_i-\bar y)^2\approx0.191.$$
    
    中位数是 $\mu$ 的函数 $g(\mu)=e^{\mu}$，由不变性，它的 MLE 就是把 $g$ 作用在 $\hat\mu$ 上：$e^{0.709}\approx2.03$。若没有这条定理，就得把 $\theta=e^{\mu}$ 当作新参数、重写一遍似然再求导，而结果完全相同。$\square$

## 习题

1. 设 $X_1,\dots,X_n$ 独立同分布服从指数分布 $\mathrm{Exp}(\lambda)$，密度 $\lambda e^{-\lambda x}$（$x>0$）。求 $\lambda$ 的矩估计与 MLE，说明两者为何一致，并进一步求 $\lambda^2$ 的 MLE。
2. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal N(\mu,\sigma^2)$，$n=5$ 且 $\sum_i x_i=10$、$\sum_i x_i^2=40$。求 $\hat\mu$、$\hat\sigma^2$ 以及 $\mu^2$ 的 MLE。
3. 两个估计量都用来估 $\theta$：$\hat\theta_1$ 无偏且 $\operatorname{Var}\hat\theta_1=\theta^2/n$；$\hat\theta_2$ 有偏，$\operatorname{bias}=\theta/n$，$\operatorname{Var}\hat\theta_2=\theta^2/n^2$。哪个的 MSE 更小？

??? note "习题答案"
    **1.** $\mathbb EX=1/\lambda$，故矩估计 $\hat\lambda=1/\bar X$；对数似然 $\ell(\lambda)=n\log\lambda-\lambda\sum_i x_i$，得分 $S(\lambda)=\frac n\lambda-\sum_i x_i$，令零得 $\hat\lambda=\frac{n}{\sum_i x_i}=1/\bar X$。两者一致，因为 $\lambda$ 只有一个参数、一阶矩是它的单调函数。由不变性，$\lambda^2$ 的 MLE 为 $\hat\lambda^2=1/\bar X^2$。
    
    **2.** $\bar x=2$，故 $\hat\mu=2$；$\hat\sigma^2=\frac1n\sum_i(x_i-\bar x)^2=\frac1n\sum_i x_i^2-\bar x^2=\frac{40}{5}-4=4$。由不变性，$\mu^2$ 的 MLE 为 $\hat\mu^2=4$。
    
    **3.** $\operatorname{MSE}(\hat\theta_1)=\frac{\theta^2}{n}$；$\operatorname{MSE}(\hat\theta_2)=\frac{\theta^2}{n^2}+\left(\frac{\theta}{n}\right)^2=\frac{2\theta^2}{n^2}$。当 $n>2$ 时 $\frac{2}{n^2}<\frac1n$，有偏的那个反而更好；$n=2$ 时两者相等，$n=1$ 时无偏的更好。方差压得足够小时，一点偏差是划算的。

## 相关页面

- 先修：[概率论基础](../probability/foundations.md)（分布、期望与方差）、[统计推断](../probability/statistical-inference.md)（统计量、无偏与相合的全景）。
- 工具：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)（似然方程无闭式解时用 Newton 法找驻点）、[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)（矩估计相合性的依据）。
- 延伸：[密度估计与 EM 算法](../../ml/density-estimation.md)（EM 在混合模型上的完整推导）、[最小二乘问题](../numerical-linear-algebra/least-squares.md)（高斯误差下最小二乘正是正态均值的 MLE）。
