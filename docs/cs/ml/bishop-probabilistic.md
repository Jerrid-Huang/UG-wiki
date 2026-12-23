# 概率分布与推断

深度学习里的模型最终都写成一个概率分布：给定输入，网络输出标签或目标的条件分布，训练就是让观测数据的概率尽可能大。本页先写概率规则与贝叶斯公式、标准分布与指数族，再推最大似然与最大后验，最后用线性回归把损失、正则项与偏差—方差接起来。这些结论直接决定损失函数、正则项与过拟合判断。

!!! tip "前置与后续"
    前置：概率的加法与乘法规则见[概率与随机过程](../../math/probability/index.md)；多元微积分中的求导与极值；最小二乘与最大似然见[机器学习与最优化](../../math/opt/intro.md)；本区索引见[机器学习](index.md)。
    后续：[密度估计与 EM 算法](density-estimation.md)把这里的最大似然用于混合模型；把条件分布换成网络参数化模型见[深度神经网络](bishop-deep.md)；把参数后验换成潜变量后验见[生成模型](bishop-generative.md)。

## 1. 概率规则与贝叶斯公式

概率运算可以压缩成两条规则：沿一个变量求和得到边缘分布，按条件概率分解联合分布。贝叶斯公式是这两条规则的推论，作用是把已知方向的条件概率翻转过来。

!!! abstract "定义 1.1（联合、边缘与条件概率）"
    设 $X,Y$ 为随机变量（离散用求和、连续用积分，下同），$p(X,Y)$ 为**联合分布**，$p(X)=\sum_{Y}p(X,Y)$ 为**边缘分布**，$p(Y\mid X)=p(X,Y)/p(X)$（要求 $p(X)>0$）为**条件概率**。若 $p(X,Y)=p(X)p(Y)$ 对一切取值成立，称 $X$ 与 $Y$ **独立**。

联合分布是完整描述；边缘化与条件化分别由求和与除法实现，贝叶斯公式只是把乘积规则的两个方向写成等式。

!!! abstract "定理 1.1（贝叶斯公式）"
    设 $p(X)>0$，则

    $$p(Y\mid X)=\frac{p(X\mid Y)p(Y)}{p(X)},\qquad p(X)=\sum_{Y}p(X\mid Y)p(Y).$$

    右端分母是归一化常数；$p(Y)$ 称为**先验**（prior），$p(X\mid Y)$ 称为**似然**（likelihood），$p(Y\mid X)$ 称为**后验**（posterior）。

??? note "证明"
    **要证**：$p(Y\mid X)=p(X\mid Y)p(Y)/p(X)$，且 $p(X)=\sum_{Y}p(X\mid Y)p(Y)$。

    **已知**：乘积规则 $p(X,Y)=p(Y\mid X)p(X)=p(X\mid Y)p(Y)$（定义 1.1）与边缘化 $p(X)=\sum_{Y}p(X,Y)$。

    **第一步（写同一联合分布）**：由乘积规则得 $p(Y\mid X)p(X)=p(X,Y)=p(X\mid Y)p(Y)$。

    **第二步（除以 $p(X)$）**：因为 $p(X)>0$，两边同除以 $p(X)$，得 $p(Y\mid X)=p(X\mid Y)p(Y)/p(X)$。

    **第三步（分母展开）**：对 $p(X,Y)$ 关于 $Y$ 求和并用乘积规则，得 $p(X)=\sum_{Y}p(X\mid Y)p(Y)$。

    **结论**：贝叶斯公式成立，分母由全概率公式给出。$\square$

先验是看到数据前的信念，$p(X\mid Y)$ 描述数据在不同原因下的可能性，后验是看到数据后的信念。分母 $p(X)$ 是归一化常数，要对所有 $Y$ 求和或积分；把 $Y$ 换成参数、$X$ 换成数据，就得到参数推断。

## 2. 标准分布与指数族

常见分布是 Bernoulli、分类分布（categorical）与高斯；它们都能写成同一个指数族，指数族把归一化常数、充分统计量与最大似然（maximum likelihood）方程统一起来。

!!! abstract "定义 2.1（Bernoulli、分类与高斯分布）"
    设 $x\in\{0,1\}$、$\mu\in[0,1]$，**Bernoulli 分布**为

    $$\mathrm{Bern}(x\mid\mu)=\mu^{x}(1-\mu)^{1-x},\qquad \mathbb{E}[x]=\mu,\quad \mathrm{Var}[x]=\mu(1-\mu).$$

    设 $\boldsymbol{x}=(x_1,\dots,x_C)^{\top}$ 是**独热编码**（one-hot）向量、$\mu_c\ge0$ 且 $\sum_{c=1}^{C}\mu_c=1$，记 $\boldsymbol{\mu}=(\mu_1,\dots,\mu_C)^{\top}$，**分类分布**（categorical distribution）为 $p(\boldsymbol{x}\mid\boldsymbol{\mu})=\prod_{c=1}^{C}\mu_c^{x_c}$。一元**高斯分布**为

    $$\mathcal{N}(x\mid\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right).$$

!!! abstract "定义 2.2（指数族）"
    称分布族

    $$p(\boldsymbol{x}\mid\boldsymbol{\eta})=h(\boldsymbol{x})\,g(\boldsymbol{\eta})\,\exp\!\big(\boldsymbol{\eta}^{\top}\boldsymbol{u}(\boldsymbol{x})\big)$$

    为**指数族**（exponential family），其中 $\boldsymbol{\eta}$ 为**自然参数**（natural parameter），$\boldsymbol{u}(\boldsymbol{x})$ 为**充分统计量**（sufficient statistic），$g(\boldsymbol{\eta})$ 由归一化条件 $g(\boldsymbol{\eta})\int h(\boldsymbol{x})\exp(\boldsymbol{\eta}^{\top}\boldsymbol{u}(\boldsymbol{x}))\,\mathrm{d}\boldsymbol{x}=1$ 确定（离散分布把积分换成求和）。Bernoulli 取 $\eta=\ln\frac{\mu}{1-\mu}$、$u(x)=x$、$h(x)=1$、$g(\eta)=\operatorname{sigmoid}(-\eta)$，其中 $\operatorname{sigmoid}(z)=1/(1+e^{-z})$。

指数族把数据的入口压成 $\boldsymbol{u}(\boldsymbol{x})$，把归一化交给 $g(\boldsymbol{\eta})$；Bernoulli 的自然参数 $\eta=\ln\frac{\mu}{1-\mu}$ 把 $\mu\in(0,1)$ 映到实数轴。

!!! abstract "定理 2.1（指数族的最大似然只依赖充分统计量）"
    设 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_N$ 独立同分布于定义 2.2 的指数族，且 $g$ 可微、对数似然在内点取得极大值，则最大似然估计 $\boldsymbol{\eta}_{\mathrm{ML}}$ 满足

    $$-\nabla\ln g(\boldsymbol{\eta}_{\mathrm{ML}})=\frac{1}{N}\sum_{n=1}^{N}\boldsymbol{u}(\boldsymbol{x}_n),$$

    因而解只通过 $\sum_{n=1}^{N}\boldsymbol{u}(\boldsymbol{x}_n)$ 依赖数据。

??? note "推导"
    **目标**：从归一化恒等式推出上式，并说明数据只以 $\sum_{n}\boldsymbol{u}(\boldsymbol{x}_n)$ 的形式进入。

    **已知**：归一化条件 $g(\boldsymbol{\eta})\int h(\boldsymbol{x})e^{\boldsymbol{\eta}^{\top}\boldsymbol{u}(\boldsymbol{x})}\,\mathrm{d}\boldsymbol{x}=1$；对数似然为 $\sum_n\ln h(\boldsymbol{x}_n)+N\ln g(\boldsymbol{\eta})+\boldsymbol{\eta}^{\top}\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$。

    **第一步（对归一化条件求梯度）**：两边对 $\boldsymbol{\eta}$ 求梯度，得 $\nabla g(\boldsymbol{\eta})\int h\,e^{\boldsymbol{\eta}^{\top}\boldsymbol{u}}\,\mathrm{d}\boldsymbol{x}+g(\boldsymbol{\eta})\int h\,e^{\boldsymbol{\eta}^{\top}\boldsymbol{u}}\,\boldsymbol{u}(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}=\boldsymbol{0}$。

    **第二步（化成期望）**：用归一化条件把两个积分分别写成 $1/g(\boldsymbol{\eta})$ 与 $\mathbb{E}[\boldsymbol{u}]/g(\boldsymbol{\eta})$，两边乘 $g(\boldsymbol{\eta})$，得 $-\nabla\ln g(\boldsymbol{\eta})=\mathbb{E}[\boldsymbol{u}(\boldsymbol{x})]$。

    **第三步（对 $\boldsymbol{\eta}$ 求导并令零）**：对数似然对 $\boldsymbol{\eta}$ 的梯度为 $N\nabla\ln g(\boldsymbol{\eta})+\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$，令其为零并用第二步的恒等式，即得所求方程；方程中只剩 $\sum_n\boldsymbol{u}(\boldsymbol{x}_n)$。

    **结论**：指数族的最大似然方程只通过充分统计量的样本和依赖数据，$g(\boldsymbol{\eta})$ 的梯度给出该统计量的期望。$\square$

这一方程把最大似然化成「样本平均充分统计量 $=$ 模型期望」的矩匹配，因此实现时只需累积充分统计量，不必反复访问原始数据；Bernoulli 的充分统计量就是正例个数。

## 3. 最大似然估计

最大似然把「哪个参数最可能生成这组数据」写成优化问题：不设先验，只把似然看作参数的函数；取对数把连乘变求和，也把许多模型的目标变成最小二乘或交叉熵。

!!! abstract "定义 3.1（似然函数与最大似然估计）"
    给定独立同分布数据 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_N$ 与由参数 $\boldsymbol{\theta}$ 决定的分布 $p(\boldsymbol{x}\mid\boldsymbol{\theta})$，称

    $$L(\boldsymbol{\theta})=\prod_{n=1}^{N}p(\boldsymbol{x}_n\mid\boldsymbol{\theta}),\qquad \ell(\boldsymbol{\theta})=\ln L(\boldsymbol{\theta})=\sum_{n=1}^{N}\ln p(\boldsymbol{x}_n\mid\boldsymbol{\theta})$$

    为**似然函数**与**对数似然**，$\boldsymbol{\theta}_{\mathrm{ML}}=\arg\max_{\boldsymbol{\theta}}\ell(\boldsymbol{\theta})$ 为**最大似然估计**（maximum likelihood estimate，MLE）。

似然是参数的函数，不是参数上的概率分布，$\int L(\boldsymbol{\theta})\,\mathrm{d}\boldsymbol{\theta}$ 一般不为 $1$；取对数不改变极大点，却把乘积转成求和。

!!! abstract "定理 3.1（高斯分布的最大似然估计）"
    设 $x_1,\dots,x_N$ 独立同分布于 $\mathcal{N}(x\mid\mu,\sigma^2)$，则

    $$\mu_{\mathrm{ML}}=\frac{1}{N}\sum_{n=1}^{N}x_n,\qquad \sigma^2_{\mathrm{ML}}=\frac{1}{N}\sum_{n=1}^{N}(x_n-\mu_{\mathrm{ML}})^2.$$

??? note "推导"
    **目标**：分别对 $\mu$ 与 $\sigma^2$ 最大化对数似然，得到样本均值与样本方差。

    **已知**：$\ln p(x\mid\mu,\sigma^2)=-\frac{(x-\mu)^2}{2\sigma^2}-\frac12\ln\sigma^2-\frac12\ln(2\pi)$，故 $\ell=-\frac{1}{2\sigma^2}\sum_n(x_n-\mu)^2-\frac{N}{2}\ln\sigma^2-\frac{N}{2}\ln(2\pi)$。

    **第一步（对 $\mu$ 求导）**：$\frac{\partial\ell}{\partial\mu}=\frac{1}{\sigma^2}\sum_n(x_n-\mu)$，令其为零得 $\mu_{\mathrm{ML}}=\frac1N\sum_nx_n$。

    **第二步（对 $\sigma^2$ 求导）**：把 $\sigma^2$ 看成独立变量，$\frac{\partial\ell}{\partial\sigma^2}=\frac{1}{2\sigma^4}\sum_n(x_n-\mu)^2-\frac{N}{2\sigma^2}$，令其为零得 $\sigma^2=\frac1N\sum_n(x_n-\mu)^2$，再代入第一步的 $\mu_{\mathrm{ML}}$。

    **第三步（确认极大）**：二阶导 $\frac{\partial^2\ell}{\partial\mu^2}=-N/\sigma^2<0$，对 $\sigma^2$ 的二阶导在驻点处为 $-N/(2\sigma^4)<0$，故两式确为最大似然解。

    **结论**：$\mu_{\mathrm{ML}}$ 是样本均值，$\sigma^2_{\mathrm{ML}}$ 是相对样本均值度量的样本方差。$\square$

两式的计算顺序是先算 $\mu_{\mathrm{ML}}$，再算围绕它的平均平方离差 $\sigma^2_{\mathrm{ML}}$。

!!! abstract "命题 3.1（高斯方差的最大似然估计有偏）"
    在定理 3.1 的设定下，若 $x_1,\dots,x_N$ 的真实分布为 $\mathcal{N}(\mu,\sigma^2)$，则

    $$\mathbb{E}[\mu_{\mathrm{ML}}]=\mu,\qquad \mathbb{E}[\sigma^2_{\mathrm{ML}}]=\frac{N-1}{N}\sigma^2,$$

    故 $\sigma^2_{\mathrm{ML}}$ 系统性地低估真实方差。

??? note "证明"
    **要证**：$\mathbb{E}[\mu_{\mathrm{ML}}]=\mu$ 且 $\mathbb{E}[\sigma^2_{\mathrm{ML}}]=\frac{N-1}{N}\sigma^2$。

    **已知**：$\mathbb{E}[x_n]=\mu$、$\mathrm{Var}[x_n]=\sigma^2$ 且各 $x_n$ 独立；$\mathrm{Var}[\mu_{\mathrm{ML}}]=\sigma^2/N$。

    **第一步（均值的无偏性）**：由期望的线性性，$\mathbb{E}[\mu_{\mathrm{ML}}]=\frac1N\sum_n\mu=\mu$。

    **第二步（拆离差平方和）**：$\sum_n(x_n-\mu_{\mathrm{ML}})^2=\sum_n(x_n-\mu)^2-N(\mu_{\mathrm{ML}}-\mu)^2$，交叉项因 $\sum_n(x_n-\mu_{\mathrm{ML}})=0$ 而消失。

    **第三步（取期望）**：$\mathbb{E}[\sum_n(x_n-\mu)^2]=N\sigma^2$，$\mathbb{E}[(\mu_{\mathrm{ML}}-\mu)^2]=\sigma^2/N$，故 $\mathbb{E}[\sum_n(x_n-\mu_{\mathrm{ML}})^2]=(N-1)\sigma^2$，除以 $N$ 即得。

    **结论**：均值估计无偏，方差估计低估因子 $(N-1)/N$；用 $\frac{1}{N-1}\sum_n(x_n-\mu_{\mathrm{ML}})^2$ 可去掉这一偏差。$\square$

这个偏差来自用同一组数据先估计均值再算离差平方和，白白损失一个自由度；深度学习里批量方差与归一化统计量也要区分除以 $N$ 还是 $N-1$。训练时负对数似然就是损失：单样本负对数似然在分类问题给出交叉熵，在高斯问题退化为平方损失。数据规模大时，最大似然通常用[随机优化算法](../../math/opt/sgd.md)的小批量梯度近似求解。

## 4. 贝叶斯推断与最大后验

最大似然只给一个点估计；贝叶斯推断给参数一个后验分布，数据越多后验越集中，预测时对所有可能的参数加权平均，而不是只取一个最优点。

!!! abstract "定义 4.1（先验、后验与预测分布）"
    设数据为 $\mathcal{D}$、参数为 $\boldsymbol{w}$、先验为 $p(\boldsymbol{w})$，则**后验**为 $p(\boldsymbol{w}\mid\mathcal{D})=p(\mathcal{D}\mid\boldsymbol{w})p(\boldsymbol{w})/p(\mathcal{D})$，**最大后验估计**（maximum a posteriori，MAP）为 $\boldsymbol{w}_{\mathrm{MAP}}=\arg\max_{\boldsymbol{w}}p(\boldsymbol{w}\mid\mathcal{D})$。对新输入 $\boldsymbol{x}$ 与目标 $t$ 的**预测分布**为

    $$p(t\mid\boldsymbol{x},\mathcal{D})=\int p(t\mid\boldsymbol{x},\boldsymbol{w})\,p(\boldsymbol{w}\mid\mathcal{D})\,\mathrm{d}\boldsymbol{w}.$$

点估计只用后验的一个峰；预测分布对 $p(\boldsymbol{w}\mid\mathcal{D})$ 积分，把参数的不确定性也带进预测。后验的分母 $p(\mathcal{D})$ 与 $\boldsymbol{w}$ 无关，MAP 只需最大化分子。

!!! abstract "定理 4.1（高斯先验下的 MAP 即岭回归）"
    设基函数向量 $\boldsymbol{\varphi}(\boldsymbol{x})\in\mathbb{R}^{M}$ 已知、$\boldsymbol{w}$ 为对应权重；给定 $N$ 个观测，$t_n=\boldsymbol{w}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}_n)+\epsilon_n$，其中 $\epsilon_n\sim\mathcal{N}(0,\sigma^2)$ 独立，先验 $p(\boldsymbol{w})=\prod_{i=1}^{M}\mathcal{N}(w_i\mid0,s^2)$。则最大后验估计等价于最小化

    $$E(\boldsymbol{w})=\frac{1}{2\sigma^2}\sum_{n=1}^{N}\big(t_n-\boldsymbol{w}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}_n)\big)^2+\frac{1}{2s^2}\|\boldsymbol{w}\|_2^2,$$

    即取 $\lambda=\sigma^2/s^2$ 的岭回归（ridge regression）；$\lambda\to0$ 退化为最大似然，$\lambda\to\infty$ 把 $\boldsymbol{w}$ 压向零。

??? note "推导"
    **目标**：证明高斯先验下最大化后验等价于最小化 $E(\boldsymbol{w})$。

    **已知**：$p(\boldsymbol{w}\mid\mathcal{D})\propto p(\mathcal{D}\mid\boldsymbol{w})p(\boldsymbol{w})$；对数似然 $\ln p(\mathcal{D}\mid\boldsymbol{w})=-\frac{1}{2\sigma^2}\sum_n(t_n-\boldsymbol{w}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}_n))^2+\text{const}$；高斯先验 $\ln p(\boldsymbol{w})=-\frac{1}{2s^2}\|\boldsymbol{w}\|_2^2+\text{const}$。

    **第一步（取负对数）**：$\boldsymbol{w}_{\mathrm{MAP}}$ 最大化 $\ln p(\boldsymbol{w}\mid\mathcal{D})=\ln p(\mathcal{D}\mid\boldsymbol{w})+\ln p(\boldsymbol{w})-\ln p(\mathcal{D})$，等价于最小化 $-\ln p(\mathcal{D}\mid\boldsymbol{w})-\ln p(\boldsymbol{w})$。

    **第二步（代入两项）**：丢掉与 $\boldsymbol{w}$ 无关的常数，得 $-\ln p(\mathcal{D}\mid\boldsymbol{w})-\ln p(\boldsymbol{w})=\frac{1}{2\sigma^2}\sum_n(t_n-\boldsymbol{w}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}_n))^2+\frac{1}{2s^2}\|\boldsymbol{w}\|_2^2+\text{const}$。

    **第三步（化成岭回归）**：两边乘 $2\sigma^2$ 并令 $\lambda=\sigma^2/s^2$，目标等价于 $\sum_n(t_n-\boldsymbol{w}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}_n))^2+\lambda\|\boldsymbol{w}\|_2^2$；记设计矩阵 $\boldsymbol{\Phi}$ 的第 $n$ 行为 $\boldsymbol{\varphi}(\boldsymbol{x}_n)^{\top}$、$\boldsymbol{t}=(t_1,\dots,t_N)^{\top}$，一阶条件即 $(\boldsymbol{\Phi}^{\top}\boldsymbol{\Phi}+\lambda\boldsymbol{I})\boldsymbol{w}=\boldsymbol{\Phi}^{\top}\boldsymbol{t}$（一阶条件的一般理论见[最优性条件](../../math/opt/optimality.md)）。

    **结论**：高斯先验的负对数就是二次正则项，MAP 解与岭回归解相同；$s^2$ 越小先验越强，$\lambda$ 越大。$\square$

这一条把正则化从工程技巧变成概率假设：加 $\ell_2$ 罚等价于相信参数不大且服从高斯先验；换成非二次罚则对应重尾先验，可把部分参数压到零。选择正则项因此等价于选择先验；若用完整的后验积分而不是点估计，则得到贝叶斯预测分布。

## 5. 线性回归的概率视角

线性回归通常写成「最小化残差平方和」，但平方和并非任意选择：噪声是高斯的，最小二乘恰好是最大似然；噪声是重尾的，最大似然给出的是另一类损失。

!!! abstract "定义 5.1（线性回归的概率模型）"
    设基函数 $\varphi_0(\boldsymbol{x})=1$，基函数向量 $\boldsymbol{\varphi}(\boldsymbol{x})=(\varphi_0(\boldsymbol{x}),\dots,\varphi_{M-1}(\boldsymbol{x}))^{\top}$，模型输出 $y(\boldsymbol{x},\boldsymbol{w})=\boldsymbol{w}^{\top}\boldsymbol{\varphi}(\boldsymbol{x})$，观测

    $$t=y(\boldsymbol{x},\boldsymbol{w})+\epsilon,\qquad \epsilon\sim\mathcal{N}(0,\sigma^2),$$

    即 $p(t\mid\boldsymbol{x},\boldsymbol{w},\sigma^2)=\mathcal{N}\big(t\mid\boldsymbol{w}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}),\sigma^2\big)$，各观测的噪声独立。把 $N$ 个观测排成设计矩阵 $\boldsymbol{\Phi}\in\mathbb{R}^{N\times M}$（第 $n$ 行为 $\boldsymbol{\varphi}(\boldsymbol{x}_n)^{\top}$），目标向量为 $\boldsymbol{t}=(t_1,\dots,t_N)^{\top}$。

给定 $\boldsymbol{w}$ 与 $\sigma^2$，$N$ 个观测的联合密度是各行高斯密度的乘积；平方损失的概率来源就是这份高斯似然。

!!! abstract "定理 5.1（高斯噪声下最小二乘即最大似然）"
    在定义 5.1 下，若 $\boldsymbol{\Phi}^{\top}\boldsymbol{\Phi}$ 可逆，则最大似然解为

    $$\boldsymbol{w}_{\mathrm{ML}}=(\boldsymbol{\Phi}^{\top}\boldsymbol{\Phi})^{-1}\boldsymbol{\Phi}^{\top}\boldsymbol{t},\qquad \sigma^2_{\mathrm{ML}}=\frac1N\sum_{n=1}^{N}\big(t_n-\boldsymbol{w}_{\mathrm{ML}}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}_n)\big)^2,$$

    且 $\boldsymbol{w}_{\mathrm{ML}}$ 与最小二乘解相同，求解不需要知道 $\sigma^2$。

??? note "推导"
    **目标**：说明最大化对数似然与最小化 $\frac12\|\boldsymbol{\Phi}\boldsymbol{w}-\boldsymbol{t}\|_2^2$ 给出同一个 $\boldsymbol{w}$，并求出 $\sigma^2_{\mathrm{ML}}$。

    **已知**：各观测独立（定义 5.1），$p(\boldsymbol{t}\mid\boldsymbol{x}_1,\dots,\boldsymbol{x}_N,\boldsymbol{w},\sigma^2)=\prod_n\mathcal{N}(t_n\mid\boldsymbol{w}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}_n),\sigma^2)$；一元高斯密度的对数如定理 3.1 的推导。

    **第一步（写出对数似然）**：$\ln p(\boldsymbol{t}\mid\boldsymbol{x}_1,\dots,\boldsymbol{x}_N,\boldsymbol{w},\sigma^2)=-\frac{1}{2\sigma^2}\sum_n(t_n-\boldsymbol{w}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}_n))^2-\frac{N}{2}\ln\sigma^2-\frac{N}{2}\ln(2\pi)$。

    **第二步（丢掉与 $\boldsymbol{w}$ 无关的项）**：后两项含 $\sigma^2$ 但不含 $\boldsymbol{w}$；系数 $1/(2\sigma^2)>0$，故关于 $\boldsymbol{w}$ 最大化等价于最小化残差平方和 $\frac12\|\boldsymbol{\Phi}\boldsymbol{w}-\boldsymbol{t}\|_2^2$。

    **第三步（正规方程）**：对 $\boldsymbol{w}$ 求导得 $\boldsymbol{\Phi}^{\top}(\boldsymbol{\Phi}\boldsymbol{w}-\boldsymbol{t})=\boldsymbol{0}$，在可逆条件下即得第一式；再对 $\sigma^2$ 求导并代入 $\boldsymbol{w}_{\mathrm{ML}}$，得第二式。

    **结论**：高斯噪声下最小二乘解就是最大似然解，$\sigma^2$ 只影响似然的常数项；预测分布为 $\mathcal{N}(t\mid\boldsymbol{w}_{\mathrm{ML}}^{\top}\boldsymbol{\varphi}(\boldsymbol{x}),\sigma^2_{\mathrm{ML}})$。$\square$

所以训练线性模型时最小化平方损失无须先估 $\sigma^2$；$\sigma^2$ 只在做预测区间或比较模型时估计。若 $\boldsymbol{\Phi}^{\top}\boldsymbol{\Phi}$ 奇异，需用正则或最小范数解，数值处理见[最小二乘问题](../../math/numerical-linear-algebra/least-squares.md)。

## 6. 偏差—方差分解

模型复杂度不是越高越好：参数越多，训练误差越小，但换一组数据重训，预测的波动也越大。偏差—方差分解把期望平方损失拆成系统性偏离、对数据的敏感度与不可约噪声，给过拟合一个可量化解释。

!!! abstract "定理 6.1（期望平方损失的偏差—方差分解）"
    设目标为 $t$、输入为 $\boldsymbol{x}$，$h(\boldsymbol{x})=\mathbb{E}[t\mid\boldsymbol{x}]$，学习算法在数据集 $\mathcal{D}$ 上给出预测 $f(\boldsymbol{x};\mathcal{D})$，则对每个 $\boldsymbol{x}$，

    $$\mathbb{E}_{\mathcal{D}}\big[\{f(\boldsymbol{x};\mathcal{D})-h(\boldsymbol{x})\}^2\big]=\underbrace{\{\mathbb{E}_{\mathcal{D}}[f(\boldsymbol{x};\mathcal{D})]-h(\boldsymbol{x})\}^2}_{\text{偏差}^2}+\underbrace{\mathbb{E}_{\mathcal{D}}\big[\{f(\boldsymbol{x};\mathcal{D})-\mathbb{E}_{\mathcal{D}}[f(\boldsymbol{x};\mathcal{D})]\}^2\big]}_{\text{方差}},$$

    从而期望平方损失 $=$ 偏差平方 $+$ 方差 $+$ 噪声，其中噪声项 $\mathbb{E}\big[\{h(\boldsymbol{x})-t\}^2\mid\boldsymbol{x}\big]$ 与算法无关。

??? note "证明"
    **要证**：$\mathbb{E}_{\mathcal{D}}[\{f-h\}^2]=(\mathbb{E}_{\mathcal{D}}[f]-h)^2+\mathbb{E}_{\mathcal{D}}[\{f-\mathbb{E}_{\mathcal{D}}[f]\}^2]$。

    **已知**：$h=\mathbb{E}[t\mid\boldsymbol{x}]$ 与 $\mathcal{D}$ 无关；期望的线性性；$\mathbb{E}_{\mathcal{D}}[f-\mathbb{E}_{\mathcal{D}}[f]]=0$。

    **第一步（加一项减一项）**：在括号内插入 $\mathbb{E}_{\mathcal{D}}[f]$，得 $f-h=\{f-\mathbb{E}_{\mathcal{D}}[f]\}+\{\mathbb{E}_{\mathcal{D}}[f]-h\}$。

    **第二步（平方展开）**：平方后得三项：$\{f-\mathbb{E}[f]\}^2$、$\{\mathbb{E}[f]-h\}^2$ 与交叉项；对 $\mathcal{D}$ 取期望时，交叉项中的 $\mathbb{E}[f]-h$ 是常数，且 $\mathbb{E}_{\mathcal{D}}[f-\mathbb{E}[f]]=0$，故交叉项消失。

    **第三步（读回两项）**：剩下的第一项对 $\mathcal{D}$ 取期望即方差，第二项为常数即偏差平方；再加上 $t$ 相对 $h$ 的噪声项 $\mathbb{E}[\{t-h\}^2\mid\boldsymbol{x}]$，即得期望损失分解。

    **结论**：期望平方损失 $=$ 偏差平方 $+$ 方差 $+$ 噪声；灵活模型偏差小、方差大，刚性模型偏差大、方差小。$\square$

注意分解是对「重复抽样得到的数据集」取期望，现实中只有一组数据，所以它主要用于解释而非直接计算；操作建议仍是实在的：数据少时用强正则或简单模型压低方差，数据多时再放开容量。

## 例题

!!! example "例 1.1（数值：医学筛查中的先验与后验）"
    某病在人群中的患病率为 $1\%$。检测对患者的阳性率为 $90\%$，对健康人的假阳性率为 $3\%$。随机抽一人检测，求：（1）检测阳性的概率；（2）若检测阳性，实际患病的概率。

??? note "解答"
    **求解**：$p(T=1)$ 与 $p(C=1\mid T=1)$。

    记 $C=1$ 为患病、$T=1$ 为阳性，已知 $p(C=1)=0.01$、$p(T=1\mid C=1)=0.9$、$p(T=1\mid C=0)=0.03$。

    （1）由全概率公式（定理 1.1），$p(T=1)=0.9\times0.01+0.03\times0.99=0.009+0.0297=0.0387$，即约 $3.87\%$。

    （2）由贝叶斯公式，$p(C=1\mid T=1)=\dfrac{0.9\times0.01}{0.0387}=\dfrac{90}{387}\approx0.233$，即阳性者中只有约 $23.3\%$ 真正患病。

    先验 $1\%$ 被证据抬高到约 $23\%$，但远不到 $90\%$：假阳性来自 $99\%$ 的健康人群，基数大，抵消了检测的高灵敏度。

!!! example "例 5.1（比较：一维线性回归的 MLE 与 MAP）"
    数据为 $(-1,0),(0,1),(1,3)$，模型 $t=w_0+w_1x$、噪声方差 $\sigma^2$。求最小二乘解 $\boldsymbol{w}_{\mathrm{ML}}$、$\sigma^2_{\mathrm{ML}}$；再取零均值高斯先验、正则系数 $\lambda=1$，求 MAP 解。

??? note "解答"
    **求解**：$\boldsymbol{w}_{\mathrm{ML}}$、$\sigma^2_{\mathrm{ML}}$ 与 $\lambda=1$ 的 $\boldsymbol{w}_{\mathrm{MAP}}$。

    设计矩阵与目标为

    $$\boldsymbol{\Phi}=\begin{pmatrix}1&-1\\1&0\\1&1\end{pmatrix},\qquad \boldsymbol{t}=\begin{pmatrix}0\\1\\3\end{pmatrix}.$$

    因为 $\sum_nx_n=0$，$\boldsymbol{\Phi}^{\top}\boldsymbol{\Phi}=\operatorname{diag}(3,2)$、$\boldsymbol{\Phi}^{\top}\boldsymbol{t}=(4,3)^{\top}$，故 $\boldsymbol{w}_{\mathrm{ML}}=(4/3,\,3/2)^{\top}$。

    残差为 $1/6,-1/3,1/6$，平方和为 $1/6$，故 $\sigma^2_{\mathrm{ML}}=\frac13\cdot\frac16=\frac1{18}$。

    由定理 4.1，$\lambda=1$ 时正规方程变为 $(\boldsymbol{\Phi}^{\top}\boldsymbol{\Phi}+\boldsymbol{I})\boldsymbol{w}=\boldsymbol{\Phi}^{\top}\boldsymbol{t}$，即 $4w_0=4$、$3w_1=3$，解为 $\boldsymbol{w}_{\mathrm{MAP}}=(1,1)^{\top}$。两个分量都被压向零，先验用一点偏差换更小的方差。

## 习题

1. 验证 Bernoulli 分布属于指数族，写出 $\eta,u(x),h(x),g(\eta)$，并用定理 2.1 的方程求 $\mathbb{E}[x]$；说明其最大似然为什么只依赖 $\sum_nx_n$。
2. 设 $x_1,\dots,x_N$ 独立同分布于 $\mathcal{N}(\mu,\sigma^2)$，对 $N=4$ 的数据 $1,2,3,4$ 算出 $\sigma^2_{\mathrm{ML}}$ 与无偏估计，并说明为什么 MLE 会低估方差。

??? note "习题答案"
    **1.** $\mathrm{Bern}(x\mid\mu)=\exp\{x\ln\mu+(1-x)\ln(1-\mu)\}=(1-\mu)\exp\big(x\ln\frac{\mu}{1-\mu}\big)$，故 $\eta=\ln\frac{\mu}{1-\mu}$、$u(x)=x$、$h(x)=1$、$g(\eta)=1-\mu=\operatorname{sigmoid}(-\eta)$。由定理 2.1，$-g^{\prime}(\eta)/g(\eta)=\mathbb{E}[x]$；直接算 $g(\eta)=\operatorname{sigmoid}(-\eta)$ 得 $\mathbb{E}[x]=\operatorname{sigmoid}(\eta)=\mu$。最大似然方程只含 $\sum_nx_n$。

    **2.** 由命题 3.1 的第三步，$\mathbb{E}[\sum_n(x_n-\mu_{\mathrm{ML}})^2]=(N-1)\sigma^2$，除以 $N$ 即得；$N=4$ 时 $\mu_{\mathrm{ML}}=2.5$，$\sum_n(x_n-2.5)^2=5$，故 $\sigma^2_{\mathrm{ML}}=5/4=1.25$，无偏估计为 $5/3\approx1.667$。低估来自用同组数据先估均值再算离差平方和，损失一个自由度。

## 相关页面

- 本区：[机器学习](index.md)：本区 18 页与四条阅读线，本页是概率线的起点。
- 先修：[概率与随机过程](../../math/probability/index.md)：概率公理、随机变量与条件期望的系统版本，对应第 1–2 节。
- 后续：[密度估计与 EM 算法](density-estimation.md)：把本页的最大似然与指数族用于混合密度与 EM，概率线的下一站。