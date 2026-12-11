# 定态微扰与散射

精确可解的量子力学问题屈指可数。束缚态问题通常只能求近似能谱与近似本征态，连续谱问题则要把「入射—相互作用—出射」翻译成散射截面。本页是这条主线的总览：三页分别处理离散谱的微扰、离散谱的变分上界、连续谱的分波展开与 Born 近似。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的本征值问题与 Ehrenfest 定理；[角动量与对称性](angular-momentum.md) 中的角动量本征态与球谐函数。

    后续：含时跃迁、S 矩阵与共振是下一层主题；参数化试探函数与 WKB 的系统处理见[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)；入门级的方势垒散射见[薛定谔方程与一维定态问题](../quantum/schrodinger.md)。

## 本页内容

三页共用一套记号：$H_1$ 记微扰，$|n\rangle$ 与 $E_n^{(0)}$ 记 $H_0$ 的本征态与能级，$\eta_l$ 记第 $l$ 分波的出射振幅，$f(k,\theta)$ 记散射振幅。按表格顺序阅读即可。

| 页面 | 回答什么问题 |
| :--- | :--- |
| [定态微扰：非简并与简并](perturbation-scattering-stationary.md) | 微扰怎样移动离散谱；一阶与二阶公式从哪来；简并子空间为什么要先对角化 |
| [变分法](perturbation-scattering-variational.md) | 没有小参数时怎样给出基态能量的上界；驻值条件为什么就是定态方程；参数化试探函数怎样极小化 |
| [散射截面与分波分析](perturbation-scattering-cross-section.md) | 截面怎样从散射振幅读出；分波与相移；光学定理；Born 近似与它的判据 |

## 两条主线

第一页与第二页都在处理离散谱，依据却不同。微扰论假定 $H=H_0+\lambda H_1$ 中的 $\lambda$ 足够小，靠能级差做分母把展开逐阶算下去；变分法不假定任何小参数，只靠一条不等式 $E[\phi]\ge E_0$ 把参数族压到最小值。前者给出近似值，后者给出可靠的上界，两者互补。

第三页换到连续谱。这里没有「第几个能级」，只有入射波与出射波的渐近形式；截面的全部信息装在散射振幅 $f(k,\theta)$ 里，分波分析把它按角动量 $l$ 拆成一个个独立的复数参数 $\eta_l$。

两条主线由同一类量连接：微扰的能级移动由矩阵元 $\langle m|H_1|n\rangle$ 与能级差决定，散射振幅由势的矩阵元 $\langle\mathbf k'|V|\mathbf k\rangle$ 决定。区别只在于前者的下标离散、后者的下标连续。

顺序上有个自然的衔接：微扰展开在能级近简并时失效，于是简并子空间要先对角化；分波展开在低能时只需保留少数几个 $l$，而在高能时求和变慢，于是改用 Born 近似。三页各自给出一种「把无穷维问题截成有限维」的手段。

## 记号约定

- 未微扰量与微扰量：$H_0$、$E_n^{(0)}$、$|n\rangle$ 与 $H_1$、$\lambda$；修正按 $\lambda$ 的幂编号，如 $E_n^{(1)}$、$|n^{(1)}\rangle$。
- 简并子空间：$P$ 是到 $\mathcal D$ 的投影算子，$Q=1-P$，有效矩阵记作 $W$。
- 变分：$E[\phi]=\langle\phi|H|\phi\rangle/\langle\phi|\phi\rangle$ 是能量泛函，$\mathcal G_0$ 是基态本征子空间。
- 散射：$k$ 是入射波数，$\theta$ 是散射角，$\mathbf k'=k\hat{\mathbf r}$ 是出射波矢，$\mathbf q=\mathbf k-\mathbf k'$ 是动量转移，其大小 $q=2k\sin(\theta/2)$ 只依赖散射角。
- 相移：纯弹性时 $\eta_l=e^{2i\delta_l}$，$\delta_l$ 是第 $l$ 分波的相移；有非弹性过程时保留 $\eta_l$ 的一般复数形式，概率守恒要求 $|\eta_l|\le1$。
- 截面：$d\sigma/d\Omega=|f|^2$ 是微分截面，$\sigma$ 是总截面，量纲都是面积；散射振幅 $f$ 的量纲是长度。
- 量纲：微扰与变分里的 $E_n^{(k)}$ 都是能量，$W_{\alpha\beta}$ 也是能量；分波展开中 $\eta_l$ 无量纲。

## 例题

!!! example "例 1（同一个移动的三种读法）"
    一维谐振子 $H_0=\frac{p^2}{2m}+\frac12m\omega^2x^2$ 加上微扰 $H_1=\lambda x^2$。(1) 用一阶微扰求基态能量移动；(2) 用精确解核对；(3) 说明变分上界为什么也能检验这个结果。

??? note "解答"
    **(1)** 由[定态微扰](perturbation-scattering-stationary.md)的一阶公式，$E_0^{(1)}=\langle0|x^2|0\rangle$，而 $\langle0|x^2|0\rangle=\hbar/(2m\omega)$，故

    $$\Delta E=\lambda\langle0|x^2|0\rangle=\frac{\lambda\hbar}{2m\omega}.$$

    **(2)** 总哈密顿量仍是谐振子，只是频率改为 $\omega'^2=\omega^2+2\lambda/m$，精确基态能量是 $E_0'=\frac12\hbar\omega'$。把根号展开到一阶，

    $$E_0'=\frac{\hbar\omega}{2}\sqrt{1+\frac{2\lambda}{m\omega^2}}\simeq\frac{\hbar\omega}{2}\left(1+\frac{\lambda}{m\omega^2}\right)=\frac{\hbar\omega}{2}+\frac{\lambda\hbar}{2m\omega},$$

    与 (1) 一致。

    **(3)** 取试探族 $\phi_a(x)=\big(\frac{2a}{\pi}\big)^{1/4}e^{-ax^2}$，由[变分法](perturbation-scattering-variational.md)的极小化，$a$ 的最优值是 $m\omega'/(2\hbar)$，此时 $E(a)$ 恰好等于 $E_0'$：试探族里含有精确基态，上界在该点取等号。

## 相关页面

- [定态微扰：非简并与简并](perturbation-scattering-stationary.md)——本页的第一条主线，处理离散谱的移动。
- [变分法](perturbation-scattering-variational.md)——本页的第二条主线，给出基态能量的上界。
- [散射截面与分波分析](perturbation-scattering-cross-section.md)——连续谱、分波、光学定理与 Born 近似。
- [氢原子与角动量](../quantum/hydrogen.md)——库仑问题与球谐函数，微扰与变分在原子物理中的典型应用场景。
- [数学物理方法](../../math/math-physics/index.md)——分离变量、积分方程与 Green 函数，Lippmann–Schwinger 方程的数学背景。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
