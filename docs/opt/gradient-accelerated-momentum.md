# 重球法与 Nesterov 加速

本页回答两个问题：加一项“动量”能把梯度法加快多少，以及 Nesterov 加速的 $O(1/k^2)$ 为什么是最优阶。前者在二次问题上给出 $\mathcal{O}(\sqrt\kappa\log(1/\epsilon))$ 的复杂度，后者靠连续极限里的阻尼系数 $\frac3\tau$ 解释动量系数的来历。

!!! tip "前置与后续"
    前置：[梯度下降法](gradient-descent.md)（复杂度的 $\kappa$ 依赖与下降引理）、[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)（$L$-光滑与复合问题的 $O(1/k)$）、[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)；$\mu$-强凸、$L$-光滑与条件数 $\kappa=L/\mu$ 的定义见[凸函数](convex-functions.md)。后续：把这里的外推移到复合问题上就是 FISTA，随机梯度下的动量见[随机优化算法](sgd.md) 与[方差缩减与前沿](variance-reduction.md)；第 6 节的连续极限可用[常微分方程数值解](../math/numerical-analysis/ode.md) 做数值验证。全区的阅读顺序见[最优化](index.md)。
## 1. 动量的动机

梯度下降只看当前梯度，路径常呈锯齿状，且迭代复杂度只有 $\mathcal{O}(\kappa\log(1/\epsilon))$（强凸光滑）与 $\mathcal{O}(1/\epsilon)$（凸光滑）。朴素的想法是利用历史信息、加一个“动量”缓冲来平滑轨迹；重球法与 Nesterov 加速正是这一思路的两个层次。

## 2. 重球法

!!! abstract "定义 2.1（重球法）"
    对无约束光滑问题 $\min_{\boldsymbol{x}\in\mathbb{R}^n}f(\boldsymbol{x})$，**重球法**（heavy ball method，Polyak 1964）的迭代为

    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\eta_k\nabla f(\boldsymbol{x}^k)+\theta_k(\boldsymbol{x}^k-\boldsymbol{x}^{k-1}),\qquad \boldsymbol{x}^{-1}=\boldsymbol{x}^0,$$

    其中 $\eta_k>0$ 为步长，$\theta_k\ge0$ 为动量（momentum）系数，$\theta_k(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})$ 称为动量项。

用差分 $\ddot{\boldsymbol{x}}\approx(\boldsymbol{x}^{k+1}-2\boldsymbol{x}^k+\boldsymbol{x}^{k-1})/h_1$、$\dot{\boldsymbol{x}}\approx(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})/h_2$ 代入可见，重球法是阻尼二阶系统 $\beta\ddot{\boldsymbol{x}}+\dot{\boldsymbol{x}}=-\nabla f(\boldsymbol{x})$ 的离散化（$\eta_k=h_1/\beta$，$\theta_k=1-h_1/(\beta h_2)$）：$\beta$ 是质量，二阶项提供“惯性”，故轨迹更平滑。

## 3. 二次问题的重球法收敛率

!!! abstract "定理 3.1（二次问题的重球法收敛率）"
    设 $f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^TQ(\boldsymbol{x}-\boldsymbol{x}^*)$，$Q\succ0$，$f$ 的 $L$-光滑与 $\mu$-强凸由 $Q$ 的特征值给出，$\kappa=L/\mu$。取

    $$\eta_k\equiv\frac{4}{(\sqrt L+\sqrt\mu)^2},\qquad \theta_k\equiv\max\big\{(1-\sqrt{\eta_kL})^2,\ (1-\sqrt{\eta_k\mu})^2\big\},$$

    则对充分大的 $k$ 与某个 $\epsilon>0$，

    $$\left\|\begin{pmatrix}\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\\ \boldsymbol{x}^k-\boldsymbol{x}^*\end{pmatrix}\right\|_2\le\Big(\frac{\sqrt\kappa-1}{\sqrt\kappa+1}+\epsilon\Big)^{k}\left\|\begin{pmatrix}\boldsymbol{x}^{1}-\boldsymbol{x}^*\\ \boldsymbol{x}^0-\boldsymbol{x}^*\end{pmatrix}\right\|_2 .$$

分析的入口是把迭代写成系统形式：记 $\boldsymbol{e}^k=\boldsymbol{x}^k-\boldsymbol{x}^*$，则 $\nabla f(\boldsymbol{x}^k)=Q\boldsymbol{e}^k$，迭代等价于

$$\begin{pmatrix}\boldsymbol{e}^{k+1}\\ \boldsymbol{e}^{k}\end{pmatrix}=H_k\begin{pmatrix}\boldsymbol{e}^{k}\\ \boldsymbol{e}^{k-1}\end{pmatrix},\qquad H_k=\begin{pmatrix}(1+\theta_k)I-\eta_kQ&-\theta_kI\\ I&0\end{pmatrix},$$

收敛性由 $H_k$ 的谱范数控制，关键在于用 $\eta_k,\theta_k$ 把谱半径压到 $(\sqrt\kappa-1)/(\sqrt\kappa+1)$。于是迭代复杂度为 $\mathcal{O}(\sqrt\kappa\log(1/\epsilon))$，优于梯度法的 $\mathcal{O}(\kappa\log(1/\epsilon))$：以 $Q=\operatorname{diag}(1,100)$（$\kappa=100$）为例，把误差降 $10^{-6}$，梯度法需 $\ln10^6/\ln(100/99)\approx1374$ 步，重球法只需 $\ln10^6/\ln(11/9)\approx69$ 步。代价是必须预知 $L$ 与 $\mu$，而一般凸情形下重球法只能退回与梯度法同阶的全局收敛性。

## 4. Nesterov 加速梯度法

!!! abstract "定义 4.1（Nesterov 加速梯度法）"
    任意给定 $\boldsymbol{x}^0$，令 $\boldsymbol{y}^0=\boldsymbol{x}^0$，对 $k\ge1$ 迭代

    $$\boldsymbol{x}^k=\boldsymbol{y}^{k-1}-s\nabla f(\boldsymbol{y}^{k-1}),\qquad \boldsymbol{y}^k=\boldsymbol{x}^k+\frac{k-1}{k+2}\big(\boldsymbol{x}^k-\boldsymbol{x}^{k-1}\big),$$

    其中 $s>0$ 为步长，通常取 $s\le1/L$。该格式称为 **Nesterov 加速梯度法**（Nesterov's accelerated gradient method，1983）。

它的每步成本与梯度法几乎相同（只算一次梯度），却不是下降方法（不保证 $f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{x}^k)$）；系数 $(k-1)/(k+2)$ 的来历只能从连续极限看出。

## 5. $O(1/k^2)$ 的速率与最优性下界

!!! abstract "定理 5.1（Nesterov 加速的 $O(1/k^2)$ 收敛率）"
    设 $f$ 凸且 $L$-光滑，步长取 $s=1/L$，则由定义 4.1 生成的序列满足

    $$f(\boldsymbol{x}^k)-f^*\le\frac{2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{(k+1)^2},$$

    即把误差降到 $\epsilon$ 只需 $\mathcal{O}(1/\sqrt\epsilon)$ 次迭代。

这个速率是最优的：对任何一阶方法（第 $k$ 步只允许使用 $f$ 的取值与梯度的线性组合），当 $k\le(n-1)/2$ 时存在同一问题类中的 $f$ 使 $f(\boldsymbol{x}^k)-f^*\ge3L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/\big(32(k+1)^2\big)$（Nesterov 1983 给出的下界），故梯度法的 $1/k$ 速率不是最优的，而 Nesterov 加速已达最优阶。把这一外推用到复合问题上，就得到 [ISTA](gradient-accelerated-proximal.md) 的加速版 FISTA（Beck–Teboulle 2009）。

## 6. 连续极限与 Lyapunov 分析

!!! abstract "命题 6.1（Nesterov 加速的连续极限）"
    把定义 4.1 的迭代改写为

    $$\frac{\boldsymbol{x}^{k+1}-\boldsymbol{x}^k}{\sqrt s}=\frac{k-1}{k+2}\cdot\frac{\boldsymbol{x}^k-\boldsymbol{x}^{k-1}}{\sqrt s}-\sqrt s\,\nabla f(\boldsymbol{y}^k),$$

    并设存在光滑曲线 $\boldsymbol{X}(\tau)$ 使 $\boldsymbol{x}^k\approx\boldsymbol{X}(k\sqrt s)$。则当 $s\to0$ 时 $\boldsymbol{X}$ 满足

    $$\ddot{\boldsymbol{X}}+\frac{3}{\tau}\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0,\qquad \boldsymbol{X}(0)=\boldsymbol{x}^0,\quad\dot{\boldsymbol{X}}(0)=0.$$

??? note "推导"
    **目标**：由命题 6.1 的差分格式导出 $\ddot{\boldsymbol{X}}+\frac{3}{\tau}\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$ 与初值条件 $\boldsymbol{X}(0)=\boldsymbol{x}^0$、$\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$。

    **已知**：定义 4.1 的迭代与命题 6.1 的改写形式 $(\boldsymbol{x}^{k+1}-\boldsymbol{x}^k)/\sqrt s=\frac{k-1}{k+2}\cdot(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})/\sqrt s-\sqrt s\,\nabla f(\boldsymbol{y}^k)$；存在光滑曲线使 $\boldsymbol{x}^k\approx\boldsymbol{X}(k\sqrt s)$；$\sqrt s>0$ 是小参数。

    **第一步（把时间尺度换成 $\tau=k\sqrt s$，让差分变成导数）**：$\tau=k\sqrt s$ 时 $(\boldsymbol{x}^{k+1}-\boldsymbol{x}^k)/\sqrt s$ 是 $\boldsymbol{X}$ 在 $\tau$ 处的**前向**差分、$(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})/\sqrt s$ 是**后向**差分，两者的二阶项相差一个符号：

    $$\frac{\boldsymbol{x}^{k+1}-\boldsymbol{x}^k}{\sqrt s}=\dot{\boldsymbol{X}}+\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}+o(\sqrt s),\qquad \frac{\boldsymbol{x}^{k}-\boldsymbol{x}^{k-1}}{\sqrt s}=\dot{\boldsymbol{X}}-\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}+o(\sqrt s).$$

    **第二步（把动量系数展开到 $\sqrt s$ 的一阶）**：这是唯一产生 $\frac{3}{\tau}\dot{\boldsymbol{X}}$ 的地方。由 $k=\tau/\sqrt s$ 得 $\frac{k-1}{k+2}=1-\frac{3}{k+2}=1-\frac{3}{\tau/\sqrt s+2}=1-\frac{3\sqrt s}{\tau}+\mathcal{O}(s)$；又由第一步知 $\boldsymbol{x}^k-\boldsymbol{x}^{k-1}=\mathcal{O}(\sqrt s)$，故 $\boldsymbol{y}^k=\boldsymbol{X}(\tau)+\mathcal{O}(\sqrt s)$，从而 $\sqrt s\,\nabla f(\boldsymbol{y}^k)=\sqrt s\,\nabla f(\boldsymbol{X}(\tau))+o(\sqrt s)$。

    **第三步（代入并比较 $\sqrt s$ 的一次项）**：把前两步代回命题 6.1 的改写格式，只保留到 $\sqrt s$ 的一阶：

    $$\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}=-\frac{\sqrt s}{2}\ddot{\boldsymbol{X}}-\frac{3\sqrt s}{\tau}\dot{\boldsymbol{X}}-\sqrt s\,\nabla f(\boldsymbol{X})+o(\sqrt s),$$

    两端除以 $\sqrt s>0$，得到 $\ddot{\boldsymbol{X}}+\frac{3}{\tau}\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$。

    **第四步（初值：$\boldsymbol{X}(0)=\boldsymbol{x}^0$ 与 $\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$）**：$k=0$ 时 $\tau=0$，而定义 4.1 取 $\boldsymbol{y}^0=\boldsymbol{x}^0$，故 $\boldsymbol{X}(0)=\boldsymbol{x}^0$。又 $k=1$ 时 $\tau=\sqrt s$：由 $\boldsymbol{x}^1=\boldsymbol{y}^0-s\nabla f(\boldsymbol{y}^0)=\boldsymbol{x}^0-s\nabla f(\boldsymbol{x}^0)$ 得 $(\boldsymbol{x}^1-\boldsymbol{x}^0)/\sqrt s=-\sqrt s\,\nabla f(\boldsymbol{x}^0)=o(1)$，即初始速度 $\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$。

    **结论**：Nesterov 加速的连续极限是阻尼系数 $3/\tau$ 的二阶方程；$r=3$ 是保证 $\mathcal{O}(1/\tau^2)$ 收敛的最小常数，任意 $r\ge3$ 仍收敛（Su–Boyd–Candès 2016）。$\square$

!!! abstract "定理 6.1（连续极限的 $O(1/\tau^2)$ 收敛率）"
    设 $\boldsymbol{X}(\tau)$ 是命题 6.1 中 ODE 的解，$f$ 凸。则对任意 $\tau>0$，

    $$f(\boldsymbol{X}(\tau))-f^*\le\frac{2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{\tau^2}.$$

??? note "证明"
    **要证**：对命题 6.1 的 ODE 解 $\boldsymbol{X}$，$f(\boldsymbol{X}(\tau))-f^*\le 2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/\tau^2$，办法是找一个关于 $\tau$ 不增的 Lyapunov 函数。

    **已知**：$\boldsymbol{X}$ 满足 $\ddot{\boldsymbol{X}}+\frac3\tau\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$ 且 $\boldsymbol{X}(0)=\boldsymbol{x}^0$、$\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$（命题 6.1）；$f$ 凸，故一阶条件给出 $f(\boldsymbol{X})-f^*\le\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\rangle$（[凸函数](convex-functions.md) 的一阶条件）。

    **第一步（先算 $\boldsymbol{Z}=\boldsymbol{X}+\frac\tau2\dot{\boldsymbol{X}}-\boldsymbol{x}^*$ 的导数）**：Lyapunov 函数里会出现 $\boldsymbol{Z}$，它的导数要靠 ODE 化简。把 ODE 乘以 $\frac\tau2$ 得 $\frac\tau2\ddot{\boldsymbol{X}}=-\frac32\dot{\boldsymbol{X}}-\frac\tau2\nabla f(\boldsymbol{X})$，于是

    $$\frac{d}{d\tau}\Big(\boldsymbol{X}+\frac\tau2\dot{\boldsymbol{X}}\Big)=\frac32\dot{\boldsymbol{X}}+\frac\tau2\ddot{\boldsymbol{X}}=-\frac\tau2\nabla f(\boldsymbol{X}).$$

    **第二步（对 $E(\tau)=\tau^2\big(f(\boldsymbol{X})-f^*\big)+2\|\boldsymbol{Z}\|_2^2$ 求导：含 $\dot{\boldsymbol{X}}$ 的两项相消）**：由第一步，$\frac{d}{d\tau}\|\boldsymbol{Z}\|_2^2=2\big\langle\boldsymbol{Z},-\frac\tau2\nabla f(\boldsymbol{X})\big\rangle=-\tau\langle\boldsymbol{Z},\nabla f(\boldsymbol{X})\rangle$，乘以系数 $2$ 即 $-2\tau\langle\boldsymbol{Z},\nabla f\rangle$；把 $\boldsymbol{Z}=(\boldsymbol{X}-\boldsymbol{x}^*)+\frac\tau2\dot{\boldsymbol{X}}$ 展开成两项后，其中 $-\tau^2\langle\dot{\boldsymbol{X}},\nabla f\rangle$ 与 $\tau^2\big\langle\nabla f(\boldsymbol{X}),\dot{\boldsymbol{X}}\big\rangle$ 因内积对称而相消：

    $$\dot E=2\tau\big(f(\boldsymbol{X})-f^*\big)+\tau^2\big\langle\nabla f(\boldsymbol{X}),\dot{\boldsymbol{X}}\big\rangle-2\tau\Big\langle(\boldsymbol{X}-\boldsymbol{x}^*)+\frac\tau2\dot{\boldsymbol{X}},\,\nabla f(\boldsymbol{X})\Big\rangle=2\tau\big(f(\boldsymbol{X})-f^*\big)-2\tau\big\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\big\rangle .$$

    **第三步（用凸性看出 $\dot E\le0$）**：这一步说明 $E$ 是 Lyapunov 函数。凸性的一阶条件即 $f(\boldsymbol{X})-f^*\le\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\rangle$，把它代入第二步的结果得 $\dot E\le0$，故 $E$ 关于 $\tau$ 不增，$E(\tau)\le E(0)$。

    **第四步（读出结论：丢掉非负项，$E(0)$ 又恰是可算的初值）**：$E(\tau)\ge\tau^2\big(f(\boldsymbol{X}(\tau))-f^*\big)$（丢掉了 $\ge0$ 的范数项），而 $E(0)=2\|\boldsymbol{x}^0+\boldsymbol{0}-\boldsymbol{x}^*\|_2^2=2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$（用了 $\boldsymbol{X}(0)=\boldsymbol{x}^0$、$\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$），故

    $$f(\boldsymbol{X}(\tau))-f^*\le\frac{E(\tau)}{\tau^2}\le\frac{E(0)}{\tau^2}=\frac{2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{\tau^2} .$$

    **结论**：$f(\boldsymbol{X}(\tau))-f^*=\mathcal{O}(1/\tau^2)$；以 $\tau\approx k\sqrt s$ 代入就解释了 Nesterov 加速的 $\mathcal{O}(1/k^2)$。$\square$

## 例题

!!! example "例 1（$\kappa=100$ 时重球法与梯度法的步数）"
    取 $Q=\operatorname{diag}(1,100)$，于是 $L=100$、$\mu=1$、$\kappa=100$。要求误差降到 $\|\boldsymbol{e}^k\|_2\le10^{-6}\|\boldsymbol{e}^0\|_2$。分别估计步长取 $\eta=1/L$ 的梯度法与定理 3.1 的重球法所需的迭代次数。

??? note "解答"
    梯度法：$\|\boldsymbol{e}^k\|_2\le(1-1/\kappa)^k\|\boldsymbol{e}^0\|_2$，要求 $(1-1/100)^k\le10^{-6}$。两端取对数得 $k\ln(99/100)\le-6\ln10$，即 $k\ge6\ln10/\ln(100/99)$；取 $\ln10\approx2.3026$、$\ln(100/99)\approx0.01005$，得 $k\ge1374$。

    重球法：收敛因子为 $(\sqrt\kappa-1)/(\sqrt\kappa+1)=9/11$，要求 $(9/11)^k\le10^{-6}$；同样取对数得 $k\ge6\ln10/\ln(11/9)$，取 $\ln(11/9)\approx0.2001$，得 $k\ge13.816/0.2001\approx69$。

    两者相差约 $20$ 倍，而每步都只算一次梯度。代价是定理 3.1 要求预先知道 $L$ 与 $\mu$，而一般凸情形下重球法只能退回与梯度法同阶的全局收敛性。

!!! example "例 2（Nesterov 加速的前三步）"
    取 $f(\boldsymbol{x})=\frac12(x_1^2+4x_2^2)$，故 $L=4$，步长取 $s=1/L=0.25$，初值 $\boldsymbol{x}^0=(1,1)^T$，极小点 $\boldsymbol{x}^*=\boldsymbol{0}$。写出定义 4.1 的前三步，并与同样步长的梯度法对比 $f(\boldsymbol{x}^k)$。

??? note "解答"
    $\nabla f(\boldsymbol{x})=(x_1,4x_2)^T$，$\boldsymbol{y}^0=\boldsymbol{x}^0=(1,1)^T$。$k=1$：$\boldsymbol{x}^1=(1,1)-0.25(1,4)=(0.75,0)^T$，动量系数为 $\frac{0}{3}$，故 $\boldsymbol{y}^1=\boldsymbol{x}^1=(0.75,0)^T$。

    $k=2$：$\boldsymbol{x}^2=(0.75,0)-0.25(0.75,0)=(0.5625,0)^T$，$\boldsymbol{y}^2=\boldsymbol{x}^2+\frac14(\boldsymbol{x}^2-\boldsymbol{x}^1)=(0.5625,0)+0.25(-0.1875,0)=(0.5156,0)^T$。

    $k=3$：$\boldsymbol{x}^3=(0.5156,0)-0.25(0.5156,0)=(0.3867,0)^T$。梯度法从同一点出发、步长同为 $0.25$，每步把第一坐标乘 $0.75$，第三步是 $(0.4219,0)^T$。

    函数值与定理 5.1 的上界 $2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(k+1)^2=16/(k+1)^2$ 对照：

    | $k$ | 1 | 2 | 3 |
    | :--- | :--- | :--- | :--- |
    | Nesterov | $0.2813$ | $0.1582$ | $0.0748$ |
    | 梯度法 | $0.2813$ | $0.1582$ | $0.0890$ |
    | 上界 | $4.0$ | $1.78$ | $1.0$ |

    前两步两者相同（$k=1$ 的动量系数为 $0$），第三步外推开始见效；上界比实际值宽，但阶是对的。

## 习题

1. 设 $f$ 为 $L=2$ 的光滑凸函数，$\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2=1$，梯度上界取 $G=2$。估计把 $f(\boldsymbol{x}^k)-f^*$ 降到 $10^{-4}$ 所需的迭代次数：分别用次梯度法（[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 定理 3.1）、梯度法（$f(\boldsymbol{x}^k)-f^*\le L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2k)$）与 Nesterov 加速（定理 5.1）。

2. 把 $\ddot{\boldsymbol{x}}\approx(\boldsymbol{x}^{k+1}-2\boldsymbol{x}^k+\boldsymbol{x}^{k-1})/h_1$、$\dot{\boldsymbol{x}}\approx(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})/h_2$ 代入阻尼系统 $\beta\ddot{\boldsymbol{x}}+\dot{\boldsymbol{x}}=-\nabla f(\boldsymbol{x})$，验证定义 2.1 的重球法正是它的离散化，并写出 $\eta_k$、$\theta_k$ 与 $h_1,h_2,\beta$ 的关系。

3. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^TQ\boldsymbol{x}$，$Q=\operatorname{diag}(1,4)$。用定理 3.1 的公式算出 $\eta$、$\theta$ 与收敛因子，并估计把误差降到 $10^{-3}$ 所需的步数；再与步长取 $1/L$ 的梯度法对比。

??? note "习题答案"
    **1.** 次梯度法 $RG/\sqrt N=2/\sqrt N\le10^{-4}$ 给出 $N\ge4\times10^8$；梯度法 $L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2k)=1/k\le10^{-4}$ 给出 $k\ge10^4$；Nesterov 加速 $2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(k+1)^2=4/(k+1)^2\le10^{-4}$ 给出 $k+1\ge200$，即 $k\ge199$。三者依次为 $10^8$、$10^4$、$2\times10^2$ 量级，正好对应 $O(1/\sqrt k)$、$O(1/k)$、$O(1/k^2)$ 三个速率。

    **2.** 把三个差分代入后两端乘以 $h_1/\beta>0$，得 $\boldsymbol{x}^{k+1}-2\boldsymbol{x}^k+\boldsymbol{x}^{k-1}+\frac{h_1}{\beta h_2}(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})=-\frac{h_1}{\beta}\nabla f(\boldsymbol{x}^k)$。把 $\boldsymbol{x}^{k+1}$ 移到一边：

    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac{h_1}{\beta}\nabla f(\boldsymbol{x}^k)+\Big(1-\frac{h_1}{\beta h_2}\Big)(\boldsymbol{x}^k-\boldsymbol{x}^{k-1}) ,$$

    与定义 2.1 逐项对照得 $\eta_k=h_1/\beta$、$\theta_k=1-\frac{h_1}{\beta h_2}$。$\theta_k\ge0$ 等价于 $h_1\le\beta h_2$：时间步取得过大时离散格式失稳，动量项的符号会反过来。

    **3.** $L=4$、$\mu=1$、$\kappa=4$，故 $\eta=4/(\sqrt4+\sqrt1)^2=4/9\approx0.444$，$\theta=\max\{(1-\sqrt{\eta L})^2,(1-\sqrt{\eta\mu})^2\}=\max\{1/9,1/9\}=1/9$。收敛因子为 $(\sqrt\kappa-1)/(\sqrt\kappa+1)=1/3$，要求 $(1/3)^k\le10^{-3}$，得 $k\ge\ln10^3/\ln3\approx6.3$，即 $7$ 步。梯度法步长取 $1/L$ 时因子为 $1-1/\kappa=3/4$，要求 $(3/4)^k\le10^{-3}$，得 $k\ge\ln10^3/\ln(4/3)\approx24.0$，即 $25$ 步。

## 相关页面

- 前置：[梯度下降法](gradient-descent.md)、[凸函数](convex-functions.md)（$\mu$-强凸、$L$-光滑与条件数）
- 同组：[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)、[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)
- 概览：[梯度类方法与加速](gradient-accelerated.md)、栏目索引：[最优化](index.md)
- 后续：[随机优化算法](sgd.md)（随机梯度下的动量）、[方差缩减与前沿](variance-reduction.md)
- 相关：[常微分方程数值解](../math/numerical-analysis/ode.md)（连续极限的数值验证）、[牛顿法](newton.md)（二阶信息与条件数）
