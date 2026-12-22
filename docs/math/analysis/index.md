# 数学分析

本区 16 个页面把分析学的基础重新走一遍：先在实数上建立极限、连续与收敛，并推广到度量空间；再以映射的微分为多元情形做准备，随后展开不定积分、Riemann 积分与重积分、定积分的应用、反常积分与含参量积分；最后进入数项级数、函数项级数、幂级数与 Fourier 分析。各页按依赖关系排列，前一页的结论常是后一页的已知条件；每页开头的「前置与后续」给出可选的局部路线。

## 子模块概览

- **基础与极限层：** [实数理论](real-numbers.md)、[数列极限理论](sequence-limits.md)、[函数极限与连续函数](function-limits-continuity.md)、[连续性与收敛性](continuity-convergence.md)、[度量空间上的连续函数](metric-spaces.md)、[迭代与混沌](iteration-chaos.md)。这一层把 $\varepsilon$-$N$、$\varepsilon$-$\delta$ 与紧性、完备性、上下极限做扎实。
- **多元与微分层：** [映射的微分](multivariable-derivative.md) 把导数理解为最佳线性逼近，得到链式法则、逆映射与隐映射定理、秩定理以及约束极值的 Lagrange 乘子法。
- **积分层：** [不定积分技巧](indefinite-integrals.md)、[Riemann 积分与重积分](riemann-integral.md)、[定积分的应用](integral-applications.md)、[反常积分](improper-integrals.md)、[含参量积分与 Gamma 函数](parameter-integrals.md)。从原函数的计算与微元法出发，走到收敛判别、一致收敛与多元积分。
- **级数与变换层：** [数项级数理论](series-of-numbers.md)、[函数列与函数项级数](function-series.md)、[幂级数与 Taylor 级数](power-series-functions.md)、[Fourier 分析](fourier-analysis.md)。从数项级数的精细判别到一致收敛，再到幂级数与 Fourier 展开。

[连续性与收敛性](continuity-convergence.md) 是跨专题的综合页：连续函数与一致连续的专题展开见[函数极限与连续函数](function-limits-continuity.md)，一致收敛判别与和函数性质见[函数列与函数项级数](function-series.md)，Fourier 级数的完整理论见 [Fourier 分析](fourier-analysis.md)；Dini 定理与 Arzelà–Ascoli 定理只在该页给出。

## 本区页面

| 页面 | 主要内容 | 读它之前应先会 |
| :--- | :--- | :--- |
| [实数理论](real-numbers.md) | 有理数的不完备性；Cauchy 列与等价类构造实数；正性与序、稠密性；Cauchy 收敛准则；确界原理与区间套；开集、闭集、聚点；Heine–Borel 紧性 | 集合运算、等价关系、有理数的序与绝对值 |
| [数列极限理论](sequence-limits.md) | 子列与 Bolzano–Weierstrass；单调有界原理与 $e$；Cauchy 收敛准则；上、下极限；Stolz 定理 | 数列极限的 $\varepsilon$-$N$ 定义、确界原理 |
| [函数极限与连续函数](function-limits-continuity.md) | 函数极限的 Heine 刻画与 Cauchy 准则；函数上下极限；振幅与间断点；闭区间连续函数的整体性质；Cantor 定理；单调函数与反例 | 极限语言、区间套与确界 |
| [连续性与收敛性](continuity-convergence.md) | 连续的序列与开集刻画；振幅与一致连续；数项级数的 Cauchy 准则、绝对收敛与重排；Weierstrass 判别与 $\sup$ 范数；Dini 定理与 Arzelà–Ascoli 定理；Fourier 级数的局部化与 Dirichlet 收敛定理 | 数列极限的 $\varepsilon$-$N$ 语言、上确界 |
| [度量空间上的连续函数](metric-spaces.md) | 度量空间与完备性；开球、开集、闭集与相对拓扑；紧性与序列紧、Heine–Borel；连续映射的三种等价刻画；压缩映射原理；紧致性、连通性与介值性质 | 开集、闭集、紧性、$\mathbb{R}^n$ 的范数 |
| [迭代与混沌](iteration-chaos.md) | 迭代、周期点与周期轨；压缩映射；周期 3 蕴涵任意周期；Sharkovsky 序；Li–Yorke 混沌 | 闭区间连续函数性质、压缩映射原理 |
| [映射的微分](multivariable-derivative.md) | 线性映射与算子范数；可微映射与链式法则；方向导数与梯度；拟微分中值定理；逆映射与隐映射定理；秩定理、约束曲面与 Lagrange 乘子法 | 线性映射与矩阵、度量空间、连续性 |
| [不定积分技巧](indefinite-integrals.md) | 原函数与 Darboux 性质；换元、分部与递推；有理函数的部分分式积分；万能代换与 Euler 代换；Chebyshev 判别 | 导数、中值定理、基本积分表 |
| [Riemann 积分与重积分](riemann-integral.md) | Jordan 测度与边界判据；Darboux 和与可积判据；振幅判别与 Lebesgue 判据；积分性质与 Newton–Leibniz 公式；Fubini 定理；重积分换元公式 | 上、下确界、一致连续、多元微分 |
| [定积分的应用](integral-applications.md) | 平面面积、体积、弧长与旋转曲面面积；物理应用；面积原理；Wallis 与 Stirling 公式 | Riemann 积分、换元与分部积分 |
| [反常积分](improper-integrals.md) | 无穷积分与瑕积分；比较、Dirichlet 与 Abel 判别；反常重积分；Cauchy 主值 | 极限、Riemann 积分与重积分、数项级数判别法 |
| [含参量积分与 Gamma 函数](parameter-integrals.md) | 含参常义积分；一致收敛与极限交换；Gamma 函数；Beta 函数；Dirichlet 积分 | 一致收敛、反常积分、Fubini 定理 |
| [数项级数理论](series-of-numbers.md) | 收敛与结合律；正项级数判别；Kummer、Raabe、Gauss 判别；Dirichlet/Abel；Riemann 重排；乘积与无穷乘积 | Cauchy 准则、极限与比较 |
| [函数列与函数项级数](function-series.md) | 一致收敛判别；和函数性质；Bernstein 多项式与 Weierstrass 逼近；处处连续处处不可微函数；Peano 曲线 | 一致收敛、闭区间连续函数性质 |
| [幂级数与 Taylor 级数](power-series-functions.md) | Abel 定理与和函数性质；Taylor 级数与解析性；二项式级数；生成函数与组合计数 | 一致收敛、幂级数收敛半径、Taylor 公式 |
| [Fourier 分析](fourier-analysis.md) | Fourier 系数与 Riemann–Lebesgue 引理；局部化与 Dini 收敛判别；Cesàro 求和与 Fejér 定理；Bessel/Parseval；Fourier 积分与变换；典型展开与反例 | 级数一致收敛、Riemann 积分、三角级数展开 |

## 阅读顺序

- **极限与连续线：** [实数理论](real-numbers.md) → [数列极限理论](sequence-limits.md) → [函数极限与连续函数](function-limits-continuity.md) → [连续性与收敛性](continuity-convergence.md) → [度量空间上的连续函数](metric-spaces.md)；[迭代与混沌](iteration-chaos.md) 可在读完度量空间上的连续函数后插入。
- **多元微分：** [映射的微分](multivariable-derivative.md) 可在极限与连续线之后独立阅读，并为 [Riemann 积分与重积分](riemann-integral.md) 的重积分换元作准备。
- **积分线：** [不定积分技巧](indefinite-integrals.md) → [Riemann 积分与重积分](riemann-integral.md) → [定积分的应用](integral-applications.md) → [反常积分](improper-integrals.md) → [含参量积分与 Gamma 函数](parameter-integrals.md)。
- **级数与 Fourier 线：** [数项级数理论](series-of-numbers.md) → [函数列与函数项级数](function-series.md) → [幂级数与 Taylor 级数](power-series-functions.md) → [Fourier 分析](fourier-analysis.md)。

## 使用建议

- 每页的结构相同：先给动机与直觉，再给编号的定义、命题与定理，最后是折叠的证明与例题。读第一遍可以先跳过证明，只记住结论的适用范围。
- 证明都写成「**要证** → **已知** → 分步 → **结论**」的骨架，卡住时先回看「已知」里列了哪几条编号结论，缺的那一条通常就是需要补的引理。
- 例题与习题的解答折叠在页末，先自己做再看；习题多半是把某条定理的条件去掉一项，看结论如何失效。
- 每页末尾的「相关页面」列出的是真实存在的相邻知识点，横向跳转比按顺序重读更省时间。
- 证明里反复出现的同一条估计（三角不等式、$\varepsilon/2$ 技巧、区间套）都给了编号，回看时直接找编号，不必重读整段。

## 每页的共同骨架

这些页面用同一套写法，读的时候可以按骨架定位信息：

- 先有一段动机，说明这一节要解决的问题为什么必须解决，以及直觉上该往哪里走。
- 然后是编号的定义、命题与定理，编号按「节号.序号」编排，正文里的引用都指向这些编号。
- 证明、推导与解答一律折叠，先自己推一遍再展开对照；例题放在各节之后，习题在页末并附答案。

## 记号约定

- $\mathbb{N}$ 从 $1$ 开始；$\mathbb{R}$ 中的 $(a,b)$ 与 $[a,b]$ 在端点取 $-\infty$ 或 $+\infty$ 时表示无界区间。
- $\varepsilon$-$N$ 与 $\varepsilon$-$\delta$ 语言中的 $\varepsilon$ 一律指任意小的正实数；$1/m$（$m\in\mathbb{N}$）只在构造实数、避免循环论证时出现。
- 集合的余集记作 $\mathbb{R}\setminus B$，$x$ 的邻域指含 $x$ 的开集，$r$-邻域指开区间 $(x-r,x+r)$。
- 折叠块的「证明」按「**要证** → **已知** → 分步 → **结论**」书写，$\square$ 表示证毕，$\Rightarrow$ 表示「蕴含」。
- 「紧」「有界闭」「列紧」三者等价只在 $\mathbb{R}$ 中成立，进入度量空间后要看空间本身的条件。

## 相关页面

- [实分析](../real-analysis/index.md)：同一批主题的另一条路线，以有序域、序列与拓扑为主，可与本区的构造性讲法对读。
- [数值分析](../numerical-analysis/index.md)：把这里的极限、连续与积分换成可计算的算法，误差估计正是本区估计手法的工程版本。
- [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)：紧性、完备性与三角不等式在有限维空间中的具体形态。
- [数学物理方法](../math-physics/index.md)：级数展开与积分变换的物理用法，其收敛性讨论回落到本区的公理与准则。
- [预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)：本区各页共用的集合、映射与可数性语言。
