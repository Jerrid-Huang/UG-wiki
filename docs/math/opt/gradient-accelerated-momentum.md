# 重球法与 Nesterov 加速

梯度下降只用当前梯度；在条件数（condition number）大的问题上，迭代轨迹常呈锯齿状。本页在光滑（smooth）无约束问题上用历史位移构造动量（momentum）：重球法（heavy ball method）与 Nesterov 加速梯度法（Nesterov's accelerated gradient method）分别给出两种加速机制，末尾的连续极限则解释变化动量系数的来历。

!!! tip "前置与后续"
    前置：光滑与强凸函数、条件数的定义见[凸函数](convex-functions.md)；梯度下降的迭代格式与收敛率见[梯度下降法](gradient-descent.md)。
    后续：把加速外推到复合问题见[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)；随机梯度下的动量见[动量与自适应步长](sgd-momentum-adaptive.md)。

## 1. 动量的动机

先看基线：对凸且光滑的函数，梯度下降的函数值误差只有 $\mathcal{O}(1/k)$；在强凸（strongly convex）光滑情形，它达到线性收敛，但迭代数线性依赖于条件数。这个依赖来自每步只使用当前梯度、不保存历史。把上一步位移保存为动量后，常数系数与变系数两种用法分别在二次问题和一般凸问题上给出加速。

## 2. 重球法

梯度下降每一步只按当前负梯度移动，前一步的位移全部丢失；把位移作为一项记忆加回迭代，就得到最直接的动量方法。

!!! abstract "定义 2.1（重球法）"
    对无约束光滑问题 $\min_{\boldsymbol{x}\in\mathbb{R}^n} f(\boldsymbol{x})$，给定初始点 $\boldsymbol{x}^0$，取步长 $\alpha_k>0$、动量系数 $\theta_k\ge0$，**重球法**的迭代为

    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\alpha_k\nabla f(\boldsymbol{x}^k)+\theta_k(\boldsymbol{x}^k-\boldsymbol{x}^{k-1}),\qquad \boldsymbol{x}^{-1}=\boldsymbol{x}^0,$$

    其中 $k\ge0$，$\theta_k(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})$ 称为**动量项**（momentum term）。

??? note "推导"
    **目标**：把阻尼系统 $\beta\ddot{\boldsymbol{x}}+\dot{\boldsymbol{x}}=-\nabla f(\boldsymbol{x})$ 用二阶与一阶差分离散，得到定义 2.1 的重球法，并给出 $\alpha_k$、$\theta_k$ 与 $h_1,h_2,\beta$ 的关系。
    
    **已知**：定义 2.1；取时间步 $h_1,h_2>0$ 与质量 $\beta>0$，用 $\ddot{\boldsymbol{x}}\approx(\boldsymbol{x}^{k+1}-2\boldsymbol{x}^k+\boldsymbol{x}^{k-1})/h_1$、$\dot{\boldsymbol{x}}\approx(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})/h_2$。
    
    **第一步（代入并同乘 $h_1/\beta$）**：
    
    $$\boldsymbol{x}^{k+1}-2\boldsymbol{x}^k+\boldsymbol{x}^{k-1}+\frac{h_1}{\beta h_2}(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})=-\frac{h_1}{\beta}\nabla f(\boldsymbol{x}^k).$$
    
    **第二步（整理成重球法形式）**：移项得
    
    $$\boldsymbol{x}^{k+1}=\boldsymbol{x}^k-\frac{h_1}{\beta}\nabla f(\boldsymbol{x}^k)+\Big(1-\frac{h_1}{\beta h_2}\Big)(\boldsymbol{x}^k-\boldsymbol{x}^{k-1}),$$
    
    与定义 2.1 逐项对照得 $\alpha_k=h_1/\beta$、$\theta_k=1-h_1/(\beta h_2)$。
    
    **结论**：重球法是质量为 $\beta$ 的阻尼二阶系统的离散；$\theta_k\ge0$ 要求 $h_1\le\beta h_2$，时间步过大时动量项会反号。$\square$

$\theta_k=0$ 时重球法退化为梯度下降；$\theta_k>0$ 时每步仍只计算一次 $\nabla f(\boldsymbol{x}^k)$，只多一次向量加法的代价。

## 3. 二次问题上的重球法收敛率

重球法对一般凸问题的全局加速没有保证，但在强凸二次问题上，常数步长与常数动量可以把每个特征方向的误差压到由条件数决定的一个因子内。

!!! abstract "定理 3.1（二次问题的重球法收敛率）"
    设 $f(\boldsymbol{x})=\frac12(\boldsymbol{x}-\boldsymbol{x}^*)^{\top}Q(\boldsymbol{x}-\boldsymbol{x}^*)$，其中 $Q=Q^{\top}\succ0$，$L=\lambda_{\max}(Q)$、$\mu=\lambda_{\min}(Q)>0$，并记条件数 $\kappa=L/\mu$。取

    $$\alpha_k\equiv\frac{4}{(\sqrt L+\sqrt\mu)^2},\qquad \theta_k\equiv\rho^2,\qquad \rho=\frac{\sqrt\kappa-1}{\sqrt\kappa+1},$$

    则对任意初始点 $\boldsymbol{x}^0$ 与任意 $\epsilon>0$，存在 $k_0$，当 $k\ge k_0$ 时

    $$\left\|\begin{pmatrix}\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\\ \boldsymbol{x}^k-\boldsymbol{x}^*\end{pmatrix}\right\|_2\le(\rho+\epsilon)^k\left\|\begin{pmatrix}\boldsymbol{x}^{1}-\boldsymbol{x}^*\\ \boldsymbol{x}^0-\boldsymbol{x}^*\end{pmatrix}\right\|_2.$$

??? note "证明"
    **要证**：在题设的 $Q,L,\mu,\kappa$ 与常数 $(\alpha_k,\theta_k)$ 下，对任意 $\epsilon>0$ 与充分大的 $k$，
    
    $$\left\|\begin{pmatrix}\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\\ \boldsymbol{x}^k-\boldsymbol{x}^*\end{pmatrix}\right\|_2\le(\rho+\epsilon)^k\left\|\begin{pmatrix}\boldsymbol{x}^{1}-\boldsymbol{x}^*\\ \boldsymbol{x}^0-\boldsymbol{x}^*\end{pmatrix}\right\|_2,\qquad \rho=\frac{\sqrt\kappa-1}{\sqrt\kappa+1}.$$
    
    **已知**：定义 2.1 的迭代；$Q=Q^{\top}\succ0$，$L=\lambda_{\max}(Q)$、$\mu=\lambda_{\min}(Q)$、$\kappa=L/\mu$；$\theta_k=\rho^2$、$\alpha_k=\frac{4}{(\sqrt L+\sqrt\mu)^2}$。
    
    **第一步（把迭代写成误差递推并解耦）**：记 $\boldsymbol{e}^k=\boldsymbol{x}^k-\boldsymbol{x}^*$，则 $\nabla f(\boldsymbol{x}^k)=Q\boldsymbol{e}^k$，迭代写成
    
    $$\begin{pmatrix}\boldsymbol{e}^{k+1}\\ \boldsymbol{e}^k\end{pmatrix}=H\begin{pmatrix}\boldsymbol{e}^k\\ \boldsymbol{e}^{k-1}\end{pmatrix},\qquad H=\begin{pmatrix}(1+\theta_k)I-\alpha_kQ&-\theta_kI\\ I&0\end{pmatrix}.$$
    
    将 $Q$ 正交对角化为 $U\Lambda U^{\top}$ 后，每个特征值 $q\in[\mu,L]$ 对应的坐标满足同一个 $2\times2$ 递推，其矩阵为
    
    $$H_q=\begin{pmatrix}1+\theta_k-\alpha_kq&-\theta_k\\ 1&0\end{pmatrix}.$$
    
    **第二步（估计每个 $H_q$ 的谱半径）**：$H_q$ 的特征多项式为 $\lambda^2-b(q)\lambda+\theta_k$，其中 $b(q)=1+\theta_k-\alpha_kq$。把 $\theta_k=\rho^2$ 与 $\alpha_k$ 代入可知，$q$ 从 $\mu$ 变到 $L$ 时 $b(q)$ 从 $2\rho$ 单调减到 $-2\rho$，故 $b(q)^2\le4\rho^2=4\theta_k$。当 $b(q)^2<4\theta_k$ 时两个特征根共轭，模为 $\sqrt{\theta_k}=\rho$；当 $b(q)^2=4\theta_k$ 时重根为 $\pm\rho$。因此每个 $H_q$ 的谱半径不超过 $\rho$；即使重根处出现 Jordan 块，$\|H_q^k\|_2$ 也只多出 $k$ 的幂次。对固定的 $\epsilon>0$ 与充分大的 $k$，有限个特征方向上的常数与 $k$ 的幂次都被 $(\rho+\epsilon)^k$ 吸收。
    
    **第三步（回到原范数）**：正交对角化不改变欧氏范数，把各 $H_q^k$ 的界合起来就得到定理中的不等式（必要时把 $\epsilon$ 换成 $\epsilon/2$ 以吸收常数）。
    
    **结论**：重球法的误差以渐近因子 $\rho=\frac{\sqrt\kappa-1}{\sqrt\kappa+1}$ 收缩，$\rho$ 只由 $\kappa$ 决定；取 $\theta_k=\rho^2$ 与 $\alpha_k=\frac{4}{(\sqrt L+\sqrt\mu)^2}$ 把每个特征方向的两个根都压到半径 $\rho$。$\square$

由于 $\rho\approx1-2/\sqrt\kappa$，把误差降到 $\varepsilon$ 需要 $\mathcal{O}(\sqrt\kappa\log(1/\varepsilon))$ 步，比[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 中梯度下降的 $\mathcal{O}(\kappa\log(1/\varepsilon))$ 快一个平方根量级；代价是要预先知道 $L$ 与 $\mu$，而且这个分析只对二次函数成立，一般凸情形下重球法没有同阶保证。它仍只用一阶梯度；同样面对 $\kappa$ 的二阶方法见[牛顿法](newton.md)。

## 4. Nesterov 加速梯度法

重球法的常数动量需要预知 $L$ 与 $\mu$，且上一节的分析依赖二次结构。Nesterov 改为让外推系数随迭代增大，只用光滑常数 $L$ 就能在一般凸问题上取到最优阶。

!!! abstract "定义 4.1（Nesterov 加速梯度法）"
    给定 $\boldsymbol{x}^0$，令 $\boldsymbol{y}^0=\boldsymbol{x}^0$，取步长 $\alpha>0$（通常取 $\alpha\le1/L$，$L$ 为 $f$ 的光滑常数），对 $k\ge1$ 迭代

    $$\boldsymbol{x}^k=\boldsymbol{y}^{k-1}-\alpha\nabla f(\boldsymbol{y}^{k-1}),\qquad \boldsymbol{y}^k=\boldsymbol{x}^k+\frac{k-1}{k+2}\big(\boldsymbol{x}^k-\boldsymbol{x}^{k-1}\big).$$

    该格式称为 **Nesterov 加速梯度法**。

每步只在 $\boldsymbol{y}^{k-1}$ 处计算一次梯度，计算量与梯度下降相当；但它不是下降方法，$f(\boldsymbol{x}^k)$ 不必单调下降，外推系数 $(k-1)/(k+2)$ 随 $k$ 增大而趋于 $1$。

## 5. $O(1/k^2)$ 速率与最优性下界

Nesterov 格式每步只多一次外推，它把一般凸光滑问题的速率提高到多少？下面的定理给出 $O(1/k^2)$，并说明这个阶不能改进。

!!! abstract "定理 5.1（Nesterov 加速的 $O(1/k^2)$ 收敛率）"
    设 $f$ 凸且 $L$-光滑，$f^*=\inf_{\boldsymbol{x}}f(\boldsymbol{x})$ 在 $\boldsymbol{x}^*$ 处取到。取步长 $\alpha=1/L$，则由定义 4.1 生成的序列满足对一切 $k\ge1$，

    $$f(\boldsymbol{x}^k)-f^*\le\frac{2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{(k+1)^2}.$$

??? note "证明"
    **要证**：对一切 $k\ge1$，$f(\boldsymbol{x}^k)-f^*\le\frac{2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{(k+1)^2}$。
    
    **已知**：$f$ 凸且 $L$-光滑，$\alpha=1/L$，定义 4.1；记 $a_k=\frac{k+1}{2}$（$k\ge1$）、$a_0=0$，$\boldsymbol{p}_0=\boldsymbol{0}$、$\boldsymbol{p}_k=(a_k-1)(\boldsymbol{x}^k-\boldsymbol{x}^{k-1})$（$k\ge1$）。
    
    **第一步（把动量吸收进辅助序列）**：由 $\frac{k-1}{k+2}=\frac{a_k-1}{a_{k+1}}$ 得
    
    $$\boldsymbol{p}_k=a_{k+1}(\boldsymbol{y}^k-\boldsymbol{x}^k),\qquad k\ge0,$$
    
    再用 $\boldsymbol{x}^{k+1}=\boldsymbol{y}^k-\alpha\nabla f(\boldsymbol{y}^k)$ 得递推
    
    $$\boldsymbol{p}_{k+1}+\boldsymbol{x}^{k+1}=\boldsymbol{p}_k+\boldsymbol{x}^k-a_{k+1}\alpha\nabla f(\boldsymbol{y}^k),\qquad k\ge0.$$
    
    **第二步（对距离平方用凸性）**：记 $\boldsymbol{g}_k=\nabla f(\boldsymbol{y}^k)$。把第一步的递推两边减去 $\boldsymbol{x}^*$ 后取范数平方，并利用 $\boldsymbol{p}_k+\boldsymbol{x}^k-\boldsymbol{y}^k=(a_{k+1}-1)(\boldsymbol{y}^k-\boldsymbol{x}^k)$ 与凸性 $(\boldsymbol{y}^k-\boldsymbol{x}^k)^{\top}\boldsymbol{g}_k\ge f(\boldsymbol{y}^k)-f(\boldsymbol{x}^k)$、$(\boldsymbol{y}^k-\boldsymbol{x}^*)^{\top}\boldsymbol{g}_k\ge f(\boldsymbol{y}^k)-f^*$，得
    
    $$\|\boldsymbol{p}_{k+1}+\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\|\boldsymbol{p}_k+\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-2\alpha a_{k+1}^2\big(f(\boldsymbol{y}^k)-f^*\big)+2\alpha a_{k+1}(a_{k+1}-1)\big(f(\boldsymbol{x}^k)-f^*\big)+a_{k+1}^2\alpha^2\|\boldsymbol{g}_k\|_2^2.$$
    
    再用 $a_{k+1}(a_{k+1}-1)\le a_k^2$ 与 $L$-光滑的二次上界（[光滑与强凸假设下的收敛率](gradient-descent-convergence.md) 的引理 2.1）：$f(\boldsymbol{x}^{k+1})\le f(\boldsymbol{y}^k)-\frac{1}{2L}\|\boldsymbol{g}_k\|_2^2$，得
    
    $$\|\boldsymbol{p}_{k+1}+\boldsymbol{x}^{k+1}-\boldsymbol{x}^*\|_2^2\le\|\boldsymbol{p}_k+\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2-2\alpha a_{k+1}^2\big(f(\boldsymbol{x}^{k+1})-f^*\big)+2\alpha a_k^2\big(f(\boldsymbol{x}^k)-f^*\big).$$
    
    **第三步（望远镜收尾）**：令 $V_k=\|\boldsymbol{p}_k+\boldsymbol{x}^k-\boldsymbol{x}^*\|_2^2+2\alpha a_k^2(f(\boldsymbol{x}^k)-f^*)$，上式即 $V_{k+1}\le V_k$。又 $V_0=\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$，故 $2\alpha a_k^2(f(\boldsymbol{x}^k)-f^*)\le V_k\le V_0$；代入 $\alpha=1/L$ 与 $a_k=(k+1)/2$ 即得所证不等式。
    
    **结论**：Nesterov 加速在仅假设凸且 $L$-光滑时给出 $f(\boldsymbol{x}^k)-f^*=\mathcal{O}(1/k^2)$，证明的核心是势函数 $V_k$ 单调不增。$\square$

定理 5.1 的证明只用到 $f$ 的凸性与 $L$-光滑，步长固定在 $\alpha=1/L$；把 $f(\boldsymbol{x}^k)-f^*$ 降到 $\varepsilon$ 需要 $k=\mathcal{O}(1/\sqrt\varepsilon)$ 步。这个速率在一阶方法（first-order method）中是最优的：设问题在 $\mathbb{R}^n$ 中，在只能查询函数值与梯度的一阶方法模型中，当 $k\le(n-1)/2$ 时存在 $L$-光滑凸函数使 $f(\boldsymbol{x}^k)-f^*\ge\frac{3L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{32(k+1)^2}$（Nesterov 的下界）；所以梯度下降的 $O(1/k)$ 不是一阶方法的极限，$O(1/k^2)$ 才是。把同样的外推用于复合问题就得到快速迭代收缩阈值算法（fast iterative shrinkage-thresholding algorithm，FISTA），即[邻近算子与近似点梯度法](gradient-accelerated-proximal.md) 的加速版。

## 6. 连续极限与 Lyapunov 分析

把 Nesterov 迭代按 $\sqrt{\alpha}$ 的时间尺度写成连续时间 $\tau$，它会趋近一个阻尼系数为 $3/\tau$ 的二阶方程；这个方程有可直接求导的 Lyapunov 函数，给出平方反比的速率。

!!! abstract "命题 6.1（Nesterov 加速的连续极限）"
    设 $f$ 凸且 $L$-光滑。把定义 4.1 的迭代改写为

    $$\frac{\boldsymbol{x}^{k+1}-\boldsymbol{x}^k}{\sqrt{\alpha}}=\frac{k-1}{k+2}\cdot\frac{\boldsymbol{x}^k-\boldsymbol{x}^{k-1}}{\sqrt{\alpha}}-\sqrt{\alpha}\,\nabla f(\boldsymbol{y}^k),$$

    并设存在光滑曲线 $\boldsymbol{X}(\tau)$（$\tau\ge0$）使 $\boldsymbol{x}^k\approx\boldsymbol{X}(k\sqrt{\alpha})$。则当 $\alpha\to0$ 时，$\boldsymbol{X}$ 满足

    $$\ddot{\boldsymbol{X}}+\frac{3}{\tau}\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0,\qquad \boldsymbol{X}(0)=\boldsymbol{x}^0,\quad\dot{\boldsymbol{X}}(0)=\boldsymbol{0}.$$

??? note "推导"
    **目标**：从命题 6.1 的差分格式与 $\boldsymbol{x}^k\approx\boldsymbol{X}(k\sqrt{\alpha})$ 导出 $\ddot{\boldsymbol{X}}+\frac{3}{\tau}\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$ 及初值条件。
    
    **已知**：定义 4.1 的迭代与命题 6.1 的改写，$\tau=k\sqrt{\alpha}$，$\sqrt{\alpha}>0$ 为小参数，$\boldsymbol{X}$ 光滑。
    
    **第一步（把差分换成导数）**：在 $\tau=k\sqrt{\alpha}$ 处，前向差与后向差展开为
    
    $$\frac{\boldsymbol{x}^{k+1}-\boldsymbol{x}^k}{\sqrt{\alpha}}=\dot{\boldsymbol{X}}+\frac{\sqrt{\alpha}}{2}\ddot{\boldsymbol{X}}+o(\sqrt{\alpha}),\qquad \frac{\boldsymbol{x}^{k}-\boldsymbol{x}^{k-1}}{\sqrt{\alpha}}=\dot{\boldsymbol{X}}-\frac{\sqrt{\alpha}}{2}\ddot{\boldsymbol{X}}+o(\sqrt{\alpha}).$$
    
    **第二步（展开动量系数与梯度项）**：由 $k=\tau/\sqrt{\alpha}$ 得 $\frac{k-1}{k+2}=1-\frac{3}{k+2}=1-\frac{3\sqrt{\alpha}}{\tau}+\mathcal{O}(\alpha)$；又 $\boldsymbol{x}^k-\boldsymbol{x}^{k-1}=\mathcal{O}(\sqrt{\alpha})$，故 $\boldsymbol{y}^k=\boldsymbol{X}(\tau)+\mathcal{O}(\sqrt{\alpha})$，从而由 $L$-光滑得 $\sqrt{\alpha}\nabla f(\boldsymbol{y}^k)=\sqrt{\alpha}\nabla f(\boldsymbol{X}(\tau))+o(\sqrt{\alpha})$。
    
    **第三步（比较 $\sqrt{\alpha}$ 的一次项并读初值）**：把前两步代入命题 6.1 的差分格式，只保留到 $\sqrt{\alpha}$ 的一阶：
    
    $$\frac{\sqrt{\alpha}}{2}\ddot{\boldsymbol{X}}=-\frac{\sqrt{\alpha}}{2}\ddot{\boldsymbol{X}}-\frac{3\sqrt{\alpha}}{\tau}\dot{\boldsymbol{X}}-\sqrt{\alpha}\,\nabla f(\boldsymbol{X})+o(\sqrt{\alpha}).$$
    
    两端除以 $\sqrt{\alpha}>0$ 即得方程。$k=0$ 时 $\tau=0$，由 $\boldsymbol{y}^0=\boldsymbol{x}^0$ 得 $\boldsymbol{X}(0)=\boldsymbol{x}^0$；$k=1$ 时 $\boldsymbol{x}^1=\boldsymbol{x}^0-\alpha\nabla f(\boldsymbol{x}^0)$，故 $(\boldsymbol{x}^1-\boldsymbol{x}^0)/\sqrt{\alpha}=-\sqrt{\alpha}\nabla f(\boldsymbol{x}^0)=o(1)$，即 $\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$。
    
    **结论**：Nesterov 加速的连续极限是阻尼系数为 $3/\tau$ 的二阶方程，其中 $3/\tau$ 正是动量系数展开到 $\sqrt{\alpha}$ 一阶的产物。$\square$

!!! abstract "定理 6.1（连续极限的 $O(1/\tau^2)$ 收敛率）"
    设 $f$ 凸且 $L$-光滑，$\boldsymbol{X}$ 是命题 6.1 中方程满足 $\boldsymbol{X}(0)=\boldsymbol{x}^0$、$\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$ 的解。则对任意 $\tau>0$，

    $$f(\boldsymbol{X}(\tau))-f^*\le\frac{2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{\tau^2}.$$

??? note "证明"
    **要证**：对上述二阶方程的解，$f(\boldsymbol{X}(\tau))-f^*\le2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/\tau^2$；办法是构造关于 $\tau$ 不增的 Lyapunov 函数。
    
    **已知**：$\boldsymbol{X}$ 满足 $\ddot{\boldsymbol{X}}+\frac3\tau\dot{\boldsymbol{X}}+\nabla f(\boldsymbol{X})=0$ 及初值（命题 6.1）；$f$ 凸，故一阶条件 $f(\boldsymbol{X})-f^*\le\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\rangle$（[凸函数](convex-functions.md) 的一阶条件）。
    
    **第一步（记 $\boldsymbol{Z}=\boldsymbol{X}+\frac\tau2\dot{\boldsymbol{X}}-\boldsymbol{x}^*$ 并化简其导数）**：把方程乘以 $\frac\tau2$ 得 $\frac\tau2\ddot{\boldsymbol{X}}=-\frac32\dot{\boldsymbol{X}}-\frac\tau2\nabla f(\boldsymbol{X})$，于是
    
    $$\frac{d}{d\tau}\Big(\boldsymbol{X}+\frac\tau2\dot{\boldsymbol{X}}\Big)=\frac32\dot{\boldsymbol{X}}+\frac\tau2\ddot{\boldsymbol{X}}=-\frac\tau2\nabla f(\boldsymbol{X}).$$
    
    **第二步（对 $E(\tau)=\tau^2\big(f(\boldsymbol{X})-f^*\big)+2\|\boldsymbol{Z}\|_2^2$ 求导）**：求导中 $\tau^2\langle\nabla f(\boldsymbol{X}),\dot{\boldsymbol{X}}\rangle$ 与 $\|\boldsymbol{Z}\|_2^2$ 导数里的 $-\tau^2\langle\dot{\boldsymbol{X}},\nabla f(\boldsymbol{X})\rangle$ 相消，得
    
    $$\dot E=2\tau\big(f(\boldsymbol{X})-f^*\big)-2\tau\big\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\big\rangle.$$
    
    **第三步（用凸性看出 $\dot E\le0$）**：凸性的一阶条件即 $f(\boldsymbol{X})-f^*\le\langle\nabla f(\boldsymbol{X}),\boldsymbol{X}-\boldsymbol{x}^*\rangle$，代入第二步得 $\dot E\le0$，故 $E$ 关于 $\tau$ 不增，$E(\tau)\le E(0)$。
    
    **第四步（丢掉非负项并读初值）**：$E(\tau)\ge\tau^2\big(f(\boldsymbol{X}(\tau))-f^*\big)$，而由 $\boldsymbol{X}(0)=\boldsymbol{x}^0$、$\dot{\boldsymbol{X}}(0)=\boldsymbol{0}$ 得 $E(0)=2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2$，故
    
    $$f(\boldsymbol{X}(\tau))-f^*\le\frac{E(0)}{\tau^2}=\frac{2\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2}{\tau^2}.$$
    
    **结论**：$f(\boldsymbol{X}(\tau))-f^*=\mathcal{O}(1/\tau^2)$。$\square$

定理 6.1 的速率 $1/\tau^2$ 与定理 5.1 的 $1/(k+1)^2$ 在 $\tau\approx k\sqrt{\alpha}$ 下同阶；连续时间分析不需要步长条件，只保留凸性，这种连续极限可用[常微分方程数值解](../numerical-analysis/ode.md) 做数值验证。

## 例题

!!! example "例 1（$\kappa=100$ 时重球法与梯度法的步数）"
    取 $Q=\operatorname{diag}(1,100)$、$\boldsymbol{x}^0=(1,1)^{\top}$，要求 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\le10^{-6}\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$。分别估计步长取 $\alpha=1/L$ 的梯度下降与定理 3.1 的重球法所需迭代数。

??? note "解答"
    这里 $L=100$、$\mu=1$、$\kappa=100$、$\boldsymbol{x}^*=\boldsymbol{0}$。梯度下降取 $\alpha=1/L$ 时 $\boldsymbol{x}^{k+1}-\boldsymbol{x}^*=(\boldsymbol{I}-\alpha Q)(\boldsymbol{x}^k-\boldsymbol{x}^*)$，故 $\|\boldsymbol{x}^k-\boldsymbol{x}^*\|_2\le(1-1/\kappa)^k\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2$；由 $(99/100)^k\le10^{-6}$ 得 $k\ge\ln10^6/\ln(100/99)\approx1374$。
    
    重球法按定理 3.1 的渐近因子 $\rho=(\sqrt\kappa-1)/(\sqrt\kappa+1)=9/11$ 估计，由 $(9/11)^k\le10^{-6}$ 得 $k\ge\ln10^6/\ln(11/9)\approx69$。
    
    两者相差约 $20$ 倍，而每步都只计算一次梯度；代价是重球法需要预知 $L,\mu$，一般凸情形下没有同阶保证。

!!! example "例 2（Nesterov 加速的前三步）"
    取 $f(\boldsymbol{x})=\frac12(x_1^2+4x_2^2)$（$L=4$），步长 $\alpha=1/L=1/4$，初值 $\boldsymbol{x}^0=(1,1)^{\top}$。写出定义 4.1 的前三步迭代点，并与同一步长的梯度下降比较 $f(\boldsymbol{x}^k)$。

??? note "解答"
    $L=4$、$\nabla f(\boldsymbol{x})=(x_1,4x_2)^{\top}$、$\boldsymbol{x}^*=\boldsymbol{0}$、$\boldsymbol{y}^0=\boldsymbol{x}^0$。$k=1$：$\boldsymbol{x}^1=(1,1)-\frac14(1,4)=(0.75,0)$，动量系数为 $0$，故 $\boldsymbol{y}^1=\boldsymbol{x}^1$。
    
    $k=2$：$\boldsymbol{x}^2=(0.75,0)-\frac14(0.75,0)=(0.5625,0)$，$\boldsymbol{y}^2=\boldsymbol{x}^2+\frac14(\boldsymbol{x}^2-\boldsymbol{x}^1)=(0.5156,0)$。
    
    $k=3$：$\boldsymbol{x}^3=(0.5156,0)-\frac14(0.5156,0)\approx(0.3867,0)$。梯度下降从同一点、同一步长出发，每步把第一坐标乘 $3/4$，第三步是 $(0.4219,0)$。
    
    函数值依次为 Nesterov $\approx0.2813,0.1582,0.0748$，梯度下降 $\approx0.2813,0.1582,0.0890$：前两步相同，第三步开始外推见效；定理 5.1 的上界 $2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(k+1)^2=16/(k+1)^2$ 给出 $4.0,1.78,1.0$，比实际值宽但阶正确。

## 习题

1. 设 $f$ 凸且 $L$-光滑，$L=2$，$R=\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2=1$，迭代范围内梯度范数的上界 $G=2$。把函数值误差降到 $10^{-4}$，分别用[次梯度法与投影梯度法](gradient-accelerated-subgradient.md) 的定理 3.1、步长取 $1/L$ 的梯度下降的 $f(\boldsymbol{x}^k)-f^*\le L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2k)$ 与定理 5.1 估计所需迭代数。
2. 设 $f(\boldsymbol{x})=\frac12\boldsymbol{x}^{\top}Q\boldsymbol{x}$，$Q=\operatorname{diag}(1,4)$。用定理 3.1 算出步长、动量系数与收敛因子，并估计把误差降到 $10^{-3}$ 所需的步数；再与步长取 $1/L$ 的梯度下降对比。

??? note "习题答案"
    **1.** 次梯度法：$RG/\sqrt N=2/\sqrt N\le10^{-4}$ 给出 $N\ge4\times10^8$；梯度下降：$L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(2k)=1/k\le10^{-4}$ 给出 $k\ge10^4$；Nesterov：$2L\|\boldsymbol{x}^0-\boldsymbol{x}^*\|_2^2/(k+1)^2=4/(k+1)^2\le10^{-4}$ 给出 $k+1\ge200$，即 $k\ge199$。三者分别反映 $\mathcal{O}(1/\sqrt N)$、$\mathcal{O}(1/k)$、$\mathcal{O}(1/k^2)$ 三种速率。
    
    **2.** $L=4$、$\mu=1$、$\kappa=4$，故 $\alpha=4/(\sqrt4+\sqrt1)^2=4/9$，$\theta=(\sqrt4-1)^2/(\sqrt4+1)^2=1/9$，收敛因子 $\rho=(\sqrt\kappa-1)/(\sqrt\kappa+1)=1/3$。按渐近因子估计，由 $(1/3)^k\le10^{-3}$ 得 $k\ge\ln10^3/\ln3\approx6.3$，即 $7$ 步；梯度下降取 $\alpha=1/L$ 时因子为 $1-1/\kappa=3/4$，由 $(3/4)^k\le10^{-3}$ 得 $k\ge\ln10^3/\ln(4/3)\approx24.0$，即 $25$ 步。

## 相关页面

- 概览与索引：[梯度类方法与加速](gradient-accelerated.md)、[最优化](index.md)
- 同组：[次梯度法与投影梯度法](gradient-accelerated-subgradient.md)、[邻近算子与近似点梯度法](gradient-accelerated-proximal.md)
- 后续：[随机优化算法](sgd.md)、[方差缩减与前沿](variance-reduction.md)
