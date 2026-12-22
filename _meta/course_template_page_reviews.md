# 课程模板单页重写审阅

> 本报告记录 38 门课程各一个典型知识点页的模板化重写结果与 lead 审阅意见。每个页面由负责该课程的子代理先读本课程模板和代表页面，再选取一个非导航正文页整页重写；lead 逐页检查“清晰、简洁、合理”，并给出下一步建议。

## 总体结论

| 项目 | 结果 |
| :--- | :--- |
| 课程数 / 重写页面数 | 38 / 38 完成 |
| 结构校验 | `check_page.py` 38/38 通过；`audit_claim.py` 0 violations；全站 `check_links.py` 0 断链 |
| 字符数（重写后 / 原页） | 平均 89.7%；37 页为 87.7%–90.0%，`math-math-physics` 原页已较紧凑，保持 97.3% |
| 审阅结论 | 通过 13；小修 23；需改 2 |

**总体判断**：这 38 个页面已经基本达到“一页一个知识点、按课程模板组织、证明和推导折叠”的目标。多数页面在清晰度上明显优于重写前；37 个页面把篇幅压到了原页的 90% 以内，同时保留核心定义、定理、例子与习题。需要优先处理的不是篇幅，而是两处逻辑/事实问题：数理逻辑页的循环证明，以及 LC-3 页对 TRAP/RTI 的错误描述。另有若干页面存在“编号结论无折叠推导”“页内前向引用”“结构步骤位于证明之后”等一致性问题，见下文“优先处理”。

> 说明：以下建议是审阅意见，尚未回改页面；如果采纳，可直接按建议小修。报告每节末尾的 `<details>` 附该页当前完整正文，便于与建议对照。

**判定口径**：**清晰**，读者能否顺着一条主线读完，定义、记号与条件先于使用，证明可复核；**简洁**，是否删掉了重复动机与复述，内容密度是否与知识点匹配；**合理**，页面骨架、符号、适用条件、例子、证明/推导与链接是否符合本课程模板。`通过` 表示没有实质问题；`小修` 表示有可选的小幅润色；`需改` 表示存在逻辑/事实或结构问题，应先修正。

## 优先处理

1. **循环论证**：`docs/math/logic/propositional.md` 的定理 3.3 证明引用定理 5.1/5.2，而定理 5.2 的完全性证明又依赖定理 3.3；建议给 3.3 补纯语法证明，或重排 5.2 的证明路线。
2. **事实错误**：`docs/cs/systems/ics/isa-lc3.md` §5 写“TRAP 将 PC 与 PSR 压栈，RTI 与 TRAP 互为逆操作”。标准 LC-3 中 TRAP 只把 PC+1 存入 R7，不压栈也不保存 PSR；RTI 用于中断/异常返回。需修正，并同步 `docs/cs/systems/ics/io.md` 中的同类表述。
3. **编号结论缺证明/推导**：`docs/physics/modern/one-electron-atoms.md`（命题 1.2/3.2/4.1/6.1）、`docs/physics/mechanics/statics.md`（定理 1.2/4.3）、`docs/physics/thermal/kinetic-theory.md`（定理 2.2/3.2/6.1）、`docs/math/math-physics/separation.md`（定理 2.2/4.2；定理 3.1 只证第 2 条）、`docs/electronics/signals/ctft.md`（定理 2.1/3.1/5.1/6.2）。建议补 2–3 行折叠推导，或把纯清单型结论改为不编号的总结段。
4. **页内前向引用/顺序**：`docs/math/ml-math/linear-algebra.md` 定理 3.2 的证明直接引用第 5 节定理 5.1（SVD）；`docs/cs/compiler/lexer.md` 定理 3.1 的证明先于子集构造步骤。建议改证明或调整顺序。
5. **定义/记号**：`docs/math/calculus/single-variable-differential-limits.md` 的 `~` 先于定义 3.1 使用；`docs/math/ode/ode-first-order.md` 的微分元未排正体；`docs/electronics/signals/ctft.md` 已删去 dB/波特图定义但 §6 仍在用。

## 总览：38 门课程页面与一句话建议

| # | 课程 | 页面 | 结论 | 一句话建议 |
| :---: | :--- | :--- | :---: | :--- |
| 1 | 数学分析 | [Riemann 积分与重积分](../docs/math/analysis/riemann-integral.md) | **通过** | 换元证明的“o(s)”补成可核验的对称差估计；已知项注明线性体积引理来源。 |
| 2 | 微积分 | [极限与连续](../docs/math/calculus/single-variable-differential-limits.md) | **小修** | 把等价无穷小的定义前移；可补一道条件判断型例题。 |
| 3 | 实分析 | [连续与导数](../docs/math/real-analysis/lebl-continuity-derivative.md) | **通过** | 补 $|x|$ 的“连续不可导”反例；可加 Lipschitz 充分条件。 |
| 4 | 复变函数 | [全纯函数的积分表示](../docs/math/complex-analysis/cauchy-integral.md) | **小修** | 补 Cauchy–Goursat 的关键模估计；注明奇异积分估计的前提/出处。 |
| 5 | 常微分方程 | [一阶方程](../docs/math/ode/ode-first-order.md) | **小修** | 统一 `\mathrm{d}`；补 Euler 全局收敛的 Lipschitz 前提。 |
| 6 | 泛函分析 | [Hilbert 空间](../docs/math/functional-analysis/hilbert.md) | **通过** | 在定理 4.2 处指向 Parseval 失效反例；可选补 $L^2/\ell^2$ 的具体例子。 |
| 7 | 线性代数 | [线性方程组、消元与矩阵的相抵](../docs/math/linear-algebra/linear-systems-equivalence.md) | **通过** | Cramer 法则标注选读或下移；给“相抵/秩”补一句直觉。 |
| 8 | 数理逻辑 | [命题演算](../docs/math/logic/propositional.md) | **需改** | **优先修复**：定理 3.3 与 5.2 互相引用，循环论证；需改一条为纯语法证明或重排依赖。 |
| 9 | 形式逻辑 | [真值函数逻辑](../docs/math/logic-formal/tfl.md) | **通过** | 补 NAND/NOR 表达 $\neg,\land,\lor$ 的短例；可选减少符号化例子。 |
| 10 | 图论 | [图的基本概念](../docs/math/graph/basics.md) | **通过** | 合并两道过短例题；补 Havel–Hakimi 的一句依据。 |
| 11 | 概率与随机过程 | [Poisson 过程](../docs/math/probability/poisson.md) | **通过** | §1/§3/§4 定义前补动机句；定理 2.2 后补条件分布直觉。 |
| 12 | 数理统计 | [点估计](../docs/math/statistics/estimation-mle.md) | **小修** | 给 EM/Bayes 各补一个短数值例；定理 3.2 的加强条件需显式说明。 |
| 13 | 数值分析 | [误差分析与计算机算术](../docs/math/numerical-analysis/error-arithmetic.md) | **小修** | 定理 1.3 补“反向不成立”；可加有效数字/ε_mach/u 三行对照表。 |
| 14 | 数值线性代数 | [高斯消去、LU 分解与灵敏度分析](../docs/math/numerical-linear-algebra/gauss-lu.md) | **通过** | 补条件数在不同范数间的维数依赖说明；标注 $\rho_g$ 经验界的性质。 |
| 15 | 最优化 | [凸集、凸组合与凸包](../docs/math/opt/convex-sets-basics.md) | **小修** | 把定理 2.1 的证明范围与四条陈述对齐，拆定理或注明其余留习题。 |
| 16 | 运筹学 | [线性规划](../docs/math/or/linear-programming.md) | **小修** | §5 拆为“边界情形/管理应用”两节或改小表；补大 M 与两阶段的一句话选型对比。 |
| 17 | 数学物理方法 | [分离变量法](../docs/math/math-physics/separation.md) | **小修** | 补定理 2.2/4.2 的短推导；把定理 3.1 只证正交性的范围在标题/陈述中写清。 |
| 18 | 机器学习数学基础 | [线性代数与矩阵分解](../docs/math/ml-math/linear-algebra.md) | **小修** | **结构建议**：定理 3.2 证明前向引用定理 5.1，改证明或调整位置；§6 选型段可再压。 |
| 19 | 经典力学 | [刚体静力学：力系简化与平衡](../docs/physics/mechanics/statics.md) | **小修** | 为定理 1.2/4.3 补短推导或改成不编号判据；例 3.1 后可加简化中心的几何读法。 |
| 20 | 热学 | [气体动理论与统计分布](../docs/physics/thermal/kinetic-theory.md) | **小修** | 补定理 2.2/3.2/6.1 的短推导；§6 开头注明量子统计不在本页范围。 |
| 21 | 电磁学 | [静电场：库仑定律、高斯定理与电势](../docs/physics/electromagnetism/electrostatics.md) | **通过** | 给平行板电容补 2 行推导；定理 6.1 的已知项注明组装功前提。 |
| 22 | 光学 | [光的干涉](../docs/physics/optics/interference.md) | **小修** | 命题 3.2 补一行时间相干性推导；典型干涉仪可加三行对比表。 |
| 23 | 原子与近代物理 | [单电子原子与光谱](../docs/physics/modern/one-electron-atoms.md) | **小修** | 为四个无推导的命题补短推导或改编号方式；Na 线数据与例 7.3 对齐。 |
| 24 | 量子物理 | [物理量的测量与算符](../docs/physics/quantum/measurement.md) | **通过** | 命题 5.1 改列表或补一行对易验证；芝诺效应注明只作介绍/链接。 |
| 25 | 量子力学 | [形式体系与态矢量](../docs/physics/qm/formalism.md) | **通过** | 定理 2.1 注明有限维/离散谱范围并补连续谱去向；相关页面标明密度矩阵所在。 |
| 26 | 电路分析 | [一阶与二阶电路的暂态分析](../docs/electronics/circuits/transient-analysis.md) | **小修** | §5 补回 $Q$ 与超调量简注；状态方程首次出现处列 $\boldsymbol C_o/C$ 记号提醒。 |
| 27 | 模拟电子技术 | [基本放大电路](../docs/electronics/analog/amplifier-basics.md) | **小修** | 恢复三组态 3 行对照表；共基公式补推导或注明同理。 |
| 28 | 数字电子技术 | [组合逻辑电路](../docs/electronics/digital/combinational.md) | **小修** | 例 6.1 补 3 变量卡诺图/真值表；§5 冒险条件与消除方法改小表。 |
| 29 | 信号与系统 | [连续时间傅里叶变换](../docs/electronics/signals/ctft.md) | **小修** | 恢复 dB/波特图定义；补定理 2.1/3.1/5.1/6.2 的推导或验证说明。 |
| 30 | 数据结构 | [串与模式匹配](../docs/cs/ds/string-matching.md) | **通过** | 代码前补 `SString`/1-based 约定；§5 应用可删减一条或移至相关页。 |
| 31 | 算法 | [动态规划](../docs/cs/algo/dp.md) | **小修** | §3 补一般区间 DP 形式或改导语；给 0-1 背包补一个 3 物品小例。 |
| 32 | 计算机系统概论 | [LC-3 指令集与机器语言](../docs/cs/systems/ics/isa-lc3.md) | **需改** | **优先修复**：TRAP 只存 PC+1 到 R7，不压栈/不存 PSR；RTI 非 TRAP 逆操作。同步改 `io.md`。 |
| 33 | 计算机组成 | [层次化存储与缓存](../docs/cs/systems/co/cache-hierarchy.md) | **通过** | §5 补一般 $N$ 级 AMAT 递推或注明只写两级；§2 数据表注明时代/工艺。 |
| 34 | 操作系统 | [同步与互斥](../docs/cs/systems/os/sync.md) | **小修** | §5.1 补 `empty+full=n` 不变量；§4.2 明示 Mesa 管程语义。 |
| 35 | 计算机网络 | [传输层与可靠数据传输](../docs/cs/systems/network/transport.md) | **小修** | §3 的 rdt 演进改小表；定理 2.2 补一个具体漏检例子。 |
| 36 | 数据库系统 | [数据库设计与规范化](../docs/cs/systems/db/design-normalization.md) | **小修** | §2 后补一个闭包/候选键小例（或前置例 5.1）；定理 2.1 证明按可靠性/完备性分段。 |
| 37 | 编译原理 | [词法分析与有穷自动机](../docs/cs/compiler/lexer.md) | **小修** | 把子集构造步骤移到定理 3.1 证明前；定理 2.1 的空串情形展开一句。 |
| 38 | 机器学习 | [线性网络与多层感知机](../docs/cs/ml/d2l-linear-mlp.md) | **小修** | 补 softmax/反向传播小算例；定理 4.1 注明证明超出本页/给出处。 |

## 逐页审阅

### 1. 数学分析｜Riemann 积分与重积分

- **页面**：[Riemann 积分与重积分](../docs/math/analysis/riemann-integral.md)
- **审阅结论**：**通过**
- **选页理由**：选核心定理链页，6 节从 Jordan 测度、Darboux 和、可积判据走到 Fubini 与换元，最能体现本课程“定义—判据—证明”的写法。
- **篇幅**：14,553 → 13,063 字符（重写后为原页的 89.8%）
- **清晰**：导语先讲清“面积→积分→计算”的路线，各节动机短而准，符号与条件先于结论出现。
- **简洁**：14,553 → 13,063 字符（89.8%），压缩了重复证明和长解释，保留 3 例 3 题，密度高但不堆砌。
- **合理**：6 节骨架与“编号结论后紧跟折叠证明”符合数学分析模板，主要定理均有证明，链接目标有效。
- **建议**：
  1. §6 换元证明第一步把“像与平行多面体的体积偏差是 o(s)”直接带过，建议写明这是对称差体积的一致估计，否则折叠证明的唯一跳步就在这里。
  2. 定理 6.1 的 **已知** 中“线性情形体积伸缩”是跨页结论，建议补上引用的页面或定理名。

<details>
<summary>展开重写后的完整页面（249 行，13,063 字符）</summary>

# Riemann 积分与重积分

一元积分的定义域是区间，每小段的长度一目了然；换成平面或空间区域后，「每一小块有多大」本身需要证明。本页先用 Jordan 测度定义面积，再用 Darboux 和建立可积判据，最后用 Newton–Leibniz、Fubini 与换元公式计算重积分。

!!! tip "前置与后续"
    前置：[实数理论](real-numbers.md) 的紧性与确界，[连续性与收敛性](continuity-convergence.md) 的一致连续，[度量空间上的连续函数](metric-spaces.md) 的紧集性质，[映射的微分](multivariable-derivative.md) 的 Jacobi 矩阵。后续：[重积分与场论公式](../calculus/multiple-integrals.md) 的 Green、Gauss、Stokes 公式，[测度与积分](../real-analysis/measure-integral.md) 的 Lebesgue 积分。

## 1. 从区间长度到 Jordan 测度

面积由矩形从内、外逼近定义。这样得到的 Jordan 测度只有有限可加性，这既是它的局限，也是它与 Riemann 积分对接的原因。

!!! abstract "定义 1.1（分割与内、外面积和）"
    设 $R=[a,b]\times[c,d]$。分点 $a=x_0<x_1<\cdots<x_m=b$ 与 $c=y_0<y_1<\cdots<y_n=d$ 给出 $R$ 的一个**分割** $T$，其子矩形为 $I_{kj}=[x_{k-1},x_k]\times[y_{j-1},y_j]$，并记 $\|T\|=\max_{k,j}\operatorname{diam}I_{kj}$。若 $T'$ 的每个子矩形都是 $T$ 中某些子矩形的并，称 $T'$ 是 $T$ 的**加细**。对 $D\subset R$ 令

    $$\underline\sigma_T(D)=\sum_{I_{kj}\subset D}|I_{kj}|,\qquad \overline\sigma_T(D)=\sum_{I_{kj}\cap D\neq\varnothing}|I_{kj}|.$$

加细抬高内面积和、压低外面积和：当 $T'$ 加细 $T$ 时 $\underline\sigma_T\le\underline\sigma_{T'}\le\overline\sigma_{T'}\le\overline\sigma_T$。

!!! abstract "定义 1.2（Jordan 可测与测度）"
    称 $\underline c(D)=\sup_T\underline\sigma_T(D)$ 为 $D$ 的**内面积**，$\overline c(D)=\inf_T\overline\sigma_T(D)$ 为**外面积**。若二者相等，称 $D$ 是 **Jordan 可测集**（可求面积集），公共值 $|D|$ 称为 $D$ 的**面积**或 Jordan 测度；$|D|=0$ 的集合称为**零面积集**。

公共加细给出 $\underline c(D)\le\overline c(D)$；$D$ 可测等价于存在分割列 $\{T^{(m)}\}$ 使 $\overline\sigma_{T^{(m)}}(D)-\underline\sigma_{T^{(m)}}(D)\to0$。

!!! abstract "定理 1.1（可测的边界判据）"
    有界集 $D$ 是 Jordan 可测集，当且仅当它的边界 $\partial D$ 是零面积集。

??? note "证明"
    **要证**：$\underline c(D)=\overline c(D)$ 当且仅当 $\overline c(\partial D)=0$。

    **已知**：定义 1.1、定义 1.2，记 $\Delta_T(D)=\overline\sigma_T(D)-\underline\sigma_T(D)$；既交 $D$ 又交 $R\setminus D$ 的矩形必与 $\partial D$ 相交。

    **第一步（可测推出边界零面积）**：设 $\Delta_T(D)<\varepsilon$。不在分割线上的 $\partial D$ 点落在某个既交 $D$ 又交 $R\setminus D$ 的矩形内部，故 $\partial D$ 含于这些矩形与分割线的并；前者面积和为 $\Delta_T(D)<\varepsilon$，分割线面积为零。于是 $\overline c(\partial D)<\varepsilon$，故 $\overline c(\partial D)=0$。

    **第二步（边界零面积推出可测）**：设 $\overline c(\partial D)=0$，取 $T$ 使 $\overline\sigma_T(\partial D)<\varepsilon$，加细为 $T'$ 使与 $\partial D$ 相交的 $T'$ 矩形都含于某个与 $\partial D$ 相交的 $T$ 矩形。含于 $D$ 或与 $D$ 不交的矩形对 $\Delta_{T'}(D)$ 的贡献相消，故 $\Delta_{T'}(D)\le\overline\sigma_{T'}(\partial D)<\varepsilon$。

    **结论**：$D$ 可测与 $\overline c(\partial D)=0$ 等价。$\square$

!!! abstract "性质 1.1（测度的基本性质）"
    设 $D_1,D_2$ 有界且可测。(1) 若 $D_1\subset D_2$，则 $|D_1|\le|D_2|$；(2) $D_1\cup D_2$ 可测，且 $|D_1\cup D_2|\le|D_1|+|D_2|$，当二者内部不交时取等号；(3) 有限个零面积集之并仍是零面积集。

Jordan 测度只有有限可加性，这是它与 Lebesgue 测度的根本差别。

## 2. Riemann 积分：Darboux 和与可积判据

面积就位后，「分割—求和—取极限」搬到函数上：上、下和夹住 Riemann 和，极限只取决于两者能否靠拢。

!!! abstract "定义 2.1（Darboux 和、上积分与下积分）"
    取定矩形 $R=[a,b]\times[c,d]$，设 $f$ 在 $\mathbb R^2$ 上有界且 $R$ 外为零。对 $R$ 的分割 $T$，记 $M_I=\sup_{I}f$、$m_I=\inf_{I}f$。每块取一点 $\xi_I\in I$，称

    $$S_T(f)=\sum_I M_I|I|,\qquad s_T(f)=\sum_I m_I|I|,\qquad \sum_I f(\xi_I)|I|$$

    分别为 $f$ 关于 $T$ 的**达布上和**、**达布下和**与一个 **Riemann 和**；再令 $\overline S(f)=\inf_T S_T(f)$、$\underline S(f)=\sup_T s_T(f)$，分别称为**上积分**与**下积分**。若 $\overline S(f)=\underline S(f)$，称 $f$ **Riemann 可积**，公共值记作 $\iint f$。

记 $\|f\|_\infty=\sup_R|f|$；$S_T-s_T=\sum_I(M_I-m_I)|I|$ 把可积性归结到每块上的振幅。

!!! abstract "定义 2.2（Jordan 可测集上的积分）"
    设 $D$ 是 Jordan 可测集，$f$ 在 $D$ 上有界。取矩形 $R\supset D$，在 $D$ 外把 $f$ 取 $0$；若零延拓在 $R$ 上可积，称 $f$ 在 $D$ 上可积，记 $\iint_Df=\iint_Rf\chi_D$（$\chi_D$ 为示性函数）。

值与 $R$ 的取法无关，由分块可加性即得。

!!! abstract "定理 2.1（Darboux 判据）"
    设有界 $f$ 在矩形 $R$ 外为零。则 $f$ 可积当且仅当对任意 $\varepsilon>0$ 存在 $R$ 的分割 $T$ 使 $S_T(f)-s_T(f)<\varepsilon$；此时当 $\|T\|\to0$ 时，上和、下和与任意 Riemann 和都收敛于 $\iint f$。

??? note "证明"
    **要证**：$\overline S(f)=\underline S(f)$ 等价于上述 $\varepsilon$ 条件，且三种和的极限相同。

    **已知**：定义 2.1；加细使上和不增、下和不减；$|f|\le M$。

    **第一步（判据）**：由定义有 $\underline S\le\overline S\le S_T$、$s_T\le\underline S$。若 $\varepsilon$ 条件成立，则 $\overline S-\underline S\le S_T-s_T<\varepsilon$，故可积。反之设 $\overline S=\underline S=A$，取 $T_1,T_2$ 使 $S_{T_1}<A+\varepsilon$、$s_{T_2}>A-\varepsilon$，其公共加细 $T$ 满足 $S_T-s_T<2\varepsilon$。

    **第二步（极限）**：取定 $T_0$。$\|T\|$ 很小时，只有与 $T_0$ 分割线相交的 $T$ 矩形可能跨越 $T_0$ 的两个子矩形，其面积和趋于 $0$。设 $T'$ 为公共加细，则 $S_{T'}\le S_{T_0}$ 且 $0\le S_T-S_{T'}\le2M\cdot(\text{该面积和})\to0$，故 $S_T\to\overline S$；下和同理。再由 $s_T\le\sum f(\xi_I)|I|\le S_T$ 夹逼，任意 Riemann 和收敛到同一值。

    **结论**：判据成立，积分是达布和与 Riemann 和的共同极限。$\square$

## 3. 可积函数类：振幅与连续性

可积性由振幅的大小与分布决定；精确化即得接近 Lebesgue 积分的判别法。

!!! abstract "定义 3.1（振幅与振幅集）"
    设 $f$ 定义在 $D$ 上，$P\in D$、$r>0$。记 $B_r(P)=\{Q\in\mathbb R^2:\|Q-P\|<r\}$，令 $\omega_f(P,r)=\sup\{|f(Q)-f(Q')|:Q,Q'\in D\cap B_r(P)\}$，称 $\omega_f(P)=\lim_{r\to0^+}\omega_f(P,r)$ 为 $f$ 在 $P$ 的**振幅**；对 $\delta>0$ 记 $D_\delta=\{P\in D:\omega_f(P)\ge\delta\}$。$f$ 在 $P$ 连续当且仅当 $\omega_f(P)=0$。

$\omega_f(P,r)$ 关于 $r$ 单调，故极限存在。

!!! abstract "定理 3.1（振幅判别）"
    设 $D\subset\mathbb R^2$ 是紧的 Jordan 可测集，$f$ 在 $D$ 上有界。则 $f$ 在 $D$ 上可积，当且仅当对任意 $\delta>0$，$D_\delta$ 是零面积集。

??? note "证明"
    **要证**：可积等价于每个 $D_\delta$ 都满足 $|D_\delta|=0$。

    **已知**：定义 3.1、定义 2.2、定理 1.1 与定理 2.1 的判据；$|f|\le M$；$D$ 紧且可测。

    **第一步（可积推出振幅集零面积）**：取 $T$ 使 $S_T-s_T<\frac{\delta}{2}\varepsilon$，并加细使与 $\partial D$ 相交的子矩形面积和 $<\varepsilon$。$D_\delta$ 中不在分割线上的点要么落在与 $\partial D$ 相交的矩形内，要么落在含于 $D$ 的子矩形内部，后者满足 $M_I-m_I\ge\delta/2$。于是

    $$\overline c(D_\delta)\le\sum_{\substack{I^\circ\cap D_\delta\neq\varnothing\\ I\cap\partial D=\varnothing}}|I|+\varepsilon\le\frac{2}{\delta}(S_T-s_T)+\varepsilon<2\varepsilon.$$

    **第二步（振幅集零面积推出局部小振幅）**：设 $D_\delta$ 零面积。取分割使 $\overline\sigma_T(D_\delta)<\varepsilon$，把与 $D_\delta$ 相交的矩形各边略微放大，得覆盖 $D_\delta$、总面积小于 $2\varepsilon$ 的开集 $U$；在紧集 $D\setminus U$ 上处处有 $\omega_f<\delta$。

    **第三步（紧性升级为一致估计）**：由 $D\setminus U$ 紧，存在 $\rho>0$，使其中距离小于 $\rho$ 的两点函数值相差小于 $\delta$。取分割 $T'$，令与 $D_\delta$ 相交的矩形全含于 $U$ 且 $\|T'\|<\rho$，则 $S_{T'}-s_{T'}\le\delta|D|+4M\varepsilon$，故可积。

    **结论**：可积性与所有 $D_\delta$ 零面积等价。$\square$

!!! abstract "推论 3.1（连续函数与 Lebesgue 判据）"
    若 $f$ 在紧的 Jordan 可测集 $D$ 上连续，则 $\omega_f\equiv0$，故 $f$ 可积；一般地，$D$ 上的有界函数可积，当且仅当其不连续点集 $D(f)=\bigcup_{n\ge1}D_{1/n}$ 是 Lebesgue 零测集，即对任意 $\varepsilon>0$ 可被一列矩形覆盖而面积和小于 $\varepsilon$。

紧集上 Lebesgue 零测与 Jordan 零面积一致，故这就是定理 3.1。可积函数族还包含一维单调函数（每个 $\delta$ 的 $D_\delta$ 有限）。注意 Jordan 零面积弱于 Lebesgue 零测：「可数集为零面积集」不成立。

## 4. 积分的基本性质与 Newton–Leibniz 公式

用 Darboux 判据刻画可积性后，运算封闭性只需估计 $S_T-s_T$；Newton–Leibniz 公式则把一元积分化为原函数之差。

!!! abstract "性质 4.1（积分的基本运算）"
    设 $D$ 是 Jordan 可测集，$f,g$ 在 $D$ 上可积。(1) $\alpha f+\beta g$ 可积且 $\int_D(\alpha f+\beta g)=\alpha\int_D f+\beta\int_D g$；(2) $fg$ 与 $|f|$ 可积，且 $\bigl|\int_Df\bigr|\le\int_D|f|$；(3) $f\le g$ 时 $\int_Df\le\int_Dg$；(4) 若 $D=D_1\cup D_2$，$D_1,D_2$ 可测且内部不交，则 $\int_Df=\int_{D_1}f+\int_{D_2}f$；(5) 若 $|D|=0$，则 $\int_Df=0$。

其中 (2) 用逐块估计 $M_{fg}-m_{fg}\le\|f\|_\infty(M_g-m_g)+\|g\|_\infty(M_f-m_f)$；(3)(4) 比较 Darboux 和；(5) 由 $S_T(|f|\chi_D)\le M\overline\sigma_T(D)\to0$ 得到。

!!! abstract "定理 4.1（Newton–Leibniz 公式）"
    设 $f\in C[a,b]$，$F(x)=\int_a^xf(t)\,\mathrm{d}t$，则 $F$ 在 $[a,b]$ 上可微且 $F'=f$（端点单侧）；从而对 $f$ 的任一原函数 $G$ 有 $\int_a^bf(x)\,\mathrm{d}x=G(b)-G(a)$。

??? note "证明"
    **要证**：$\lim_{h\to0}\frac{F(x+h)-F(x)}{h}=f(x)$，且任意两个原函数相差常数。

    **已知**：$f\in C[a,b]$，$F$ 的定义，微分中值定理。

    **第一步（把增量写成积分）**：当 $x$ 与 $x+h$ 都在 $[a,b]$ 内时 $F(x+h)-F(x)=\int_x^{x+h}f(t)\,\mathrm{d}t$，于是

    $$\Bigl|\frac{F(x+h)-F(x)}{h}-f(x)\Bigr|\le\frac{1}{|h|}\Bigl|\int_x^{x+h}|f(t)-f(x)|\,\mathrm{d}t\Bigr|\le\sup_{|t-x|\le|h|}|f(t)-f(x)|.$$

    **第二步（上确界随 $h\to0$ 消失）**：由连续性，右端趋于 $0$，故 $F'(x)=f(x)$。

    **第三步（任意原函数）**：若 $G'=f=F'$，则 $(G-F)'=0$，由中值定理 $G-F$ 为常数，故 $\int_a^bf=G(b)-G(a)$。

    **结论**：公式成立，积分由此化为原函数之差。$\square$

## 5. Fubini 定理：重积分化为累次积分

重积分靠降维计算：把区域切成细条，先按条积分，再按条宽积分；这要求函数与区域足够简单。

!!! abstract "定义 5.1（$x$-型区域与 $y$-型区域）"
    设 $\varphi_1,\varphi_2\in C[a,b]$ 且 $\varphi_1\le\varphi_2$。称

    $$D=\{(x,y):a\le x\le b,\ \varphi_1(x)\le y\le\varphi_2(x)\}$$

    为 **$x$-型区域**；把 $x$ 与 $y$ 互换即得 **$y$-型区域**。

其边界由连续函数图与竖直线段组成，是零面积集，故由定理 1.1 可测。

!!! abstract "定理 5.1（Fubini 定理）"
    设 $D$ 是 $x$-型区域，$f$ 在 $D$ 上连续。则 $F(x)=\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\mathrm{d}y$ 在 $[a,b]$ 上连续，$f$ 在 $D$ 上可积，且

    $$\iint_Df(x,y)\,\mathrm{d}x\mathrm{d}y=\int_a^b\mathrm{d}x\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\mathrm{d}y.$$

    矩形与 $y$-型区域同理，两种积分次序可以交换。

??? note "证明"
    **要证**：$F$ 连续，且二重积分等于 $F$ 在 $[a,b]$ 上的积分。

    **已知**：$f$ 在紧集 $\overline D$ 上连续，因而一致连续且有界；$\varphi_1,\varphi_2$ 连续；定理 1.1（$\partial D$ 零面积）与定理 2.1。

    **第一步（$F$ 连续）**：若 $|x-x'|<\rho$，则对 $y$ 有一致估计 $|f(x,y)-f(x',y)|<\varepsilon$；两截段公共部分之外只多出长度 $|\varphi_i(x)-\varphi_i(x')|$，故

    $$|F(x)-F(x')|\le\varepsilon(b-a)+\|f\|_\infty\bigl(|\varphi_1(x)-\varphi_1(x')|+|\varphi_2(x)-\varphi_2(x')|\bigr),$$

    右端随 $x'\to x$ 趋于 $0$，故 $F$ 连续。

    **第二步（分割夹逼并取极限）**：对 $[a,b]$ 的分割 $a=x_0<\cdots<x_m=b$，记 $D_k=D\cap\{x_{k-1}\le x\le x_k\}$，$m_k=\inf_{D_k}f$、$M_k=\sup_{D_k}f$，则 $m_k|D_k|\le\int_{x_{k-1}}^{x_k}F\le M_k|D_k|$。把 $D_k$ 包进矩形后多出的面积随 $\|T\|\to0$ 消失，故 $\iint_Df$ 的上、下和被这两组和夹住；取极限得 $\iint_Df=\int_a^bF$。

    **结论**：累次积分公式成立。$\square$

连续性不能省：取 $f(x,y)=1$（$x$、$y$ 都有理）与 $=0$（其余），则 $x$ 有理时 $y\mapsto f(x,y)$ 是 Dirichlet 函数，内层积分不存在。

## 6. 重积分的换元公式

体积放大率由 Jacobi 行列式给出。由[体积、可逆性与特征多项式](../linear-algebra/axler-determinant-volume.md) 中体积按 $|\det|$ 伸缩的结论，可逆线性 $\Phi:\mathbb R^n\to\mathbb R^n$ 与 Jordan 可测集 $D$ 满足 $|\Phi(D)|=|\det\Phi|\,|D|$；以下在 $\mathbb R^n$ 中沿用这些定义。

!!! abstract "定理 6.1（重积分换元公式）"
    设 $\Omega\subset\mathbb R^n$ 是开集，$\Phi:\Omega\to\mathbb R^n$ 是 $C^1$ 单射且 $\det d\Phi(u)\neq0$，$D\subset\Omega$ 是紧的 Jordan 可测集，$f$ 在 $\Phi(D)$ 上连续。则

    $$\int_{\Phi(D)}f(v)\,\mathrm{d}v=\int_Df(\Phi(u))\,|\det d\Phi(u)|\,\mathrm{d}u.$$

??? note "证明"
    **要证**：像区域的体积元被 $|\det d\Phi|$ 放大，且积分在换元下保持不变。

    **已知**：线性情形 $|\Phi(D)|=|\det\Phi|\,|D|$；可微性 $\Phi(u_0+h)=\Phi(u_0)+d\Phi(u_0)h+o(|h|)$；$\Phi$ 单射且 $d\Phi$ 可逆连续。

    **第一步（局部线性化）**：以 $u_0$ 为中心、边长 $s$ 的小立方体 $Q$，其像 $\Phi(Q)$ 与平行多面体 $d\Phi(u_0)(Q)$ 的偏差是 $o(s)$，故 $|\Phi(Q)|=(1+o(1))|\det d\Phi(u_0)|\,|Q|$，且 $o(1)$ 在紧集 $D$ 上一致。

    **第二步（分块求和）**：用边长 $s$ 的网格覆盖 $D$，每格 $Q_j$ 取 $u_j\in Q_j$。$\Phi$ 单射使各像的内部互不相交，多余部分只在边界，面积随 $s\to0$ 消失；$f$ 连续使以 $f(\Phi(u_j))$ 代换只差 $O(s)$，于是两个积分之差被 $O(s)+o(1)$ 控制。

    **第三步（取极限）**：代入第一步，并用 $d\Phi$ 的一致连续性把 $|\det d\Phi(u_j)|$ 换成格内点的值，和式收敛于 $\int_Df(\Phi(u))|\det d\Phi(u)|\,\mathrm{d}u$。

    **结论**：换元公式成立。$\square$

极坐标的 Jacobi 行列式是 $r$，球坐标的是 $\rho^2\sin\theta$。若只在零面积集上失去单射（如 $\theta$ 取遍 $[0,2\pi]$ 时边界被重复覆盖），且重复覆盖部分的像是零面积集，公式仍成立。

## 例题

!!! example "例 1.1（可测性与累次积分一次算完）"
    设 $D=\{(x,y):0\le x\le1,\ 0\le y\le x^2\}$。证明 $D$ 可求面积，求 $|D|$，并计算 $\iint_Dy\,\mathrm{d}x\mathrm{d}y$。

??? note "解答"
    **解**：$D$ 是 $x$-型区域（$\varphi_1=0$，$\varphi_2=x^2$ 连续），边界由连续函数图与竖直线段组成，是零面积集，由定理 1.1 可测。再由定理 5.1，

    $$|D|=\int_0^1x^2\,\mathrm{d}x=\frac13,\qquad \iint_Dy\,\mathrm{d}x\mathrm{d}y=\int_0^1\mathrm{d}x\int_0^{x^2}y\,\mathrm{d}y=\int_0^1\frac{x^4}{2}\,\mathrm{d}x=\frac1{10}.$$

!!! example "例 1.2（极坐标换元）"
    设 $B_R=\{(x,y):x^2+y^2\le R^2\}$，用极坐标计算 $\iint_{B_R}(x^2+y^2)\,\mathrm{d}x\mathrm{d}y$。

??? note "解答"
    **解**：取 $\Phi(r,\theta)=(r\cos\theta,r\sin\theta)$，它是 $C^1$ 的，$d\Phi=\begin{pmatrix}\cos\theta&-r\sin\theta\\ \sin\theta&r\cos\theta\end{pmatrix}$，故 $|\det d\Phi|=r$。在 $D=[0,R]\times[0,2\pi]$ 上 $\Phi$ 的像恰为 $B_R$，只有边界被重复覆盖，不影响积分。由定理 6.1，

    $$\iint_{B_R}(x^2+y^2)\,\mathrm{d}x\mathrm{d}y=\int_0^{2\pi}\!\!\int_0^Rr^2\cdot r\,\mathrm{d}r\,\mathrm{d}\theta=2\pi\cdot\frac{R^4}{4}=\frac{\pi R^4}{2}.$$

!!! example "例 1.3（稠密可数集上的函数不可积）"
    设 $S$ 是 $[0,1]^2$ 中有理点集，$f=\chi_S$。证明 $f$ 不可积，并说明 Fubini 定理中的连续性条件不能去掉。

??? note "解答"
    **解**：有理点在 $[0,1]^2$ 中稠密，故任一邻域内既含 $S$ 的点又含非 $S$ 的点，$f$ 在每点的振幅都是 $1$；取 $\delta=1/2$ 得 $D_\delta=[0,1]^2$，面积为 $1$，由定理 3.1，$f$ 不可积。

    再看累次积分：$x$ 为无理数时 $f(x,\cdot)\equiv0$，内层积分为 $0$；$x$ 为有理数时 $f(x,\cdot)$ 是 $[0,1]$ 上的 Dirichlet 函数，内层积分不存在。所以定理 5.1 假定 $f$ 连续不是多余的技术条件。

## 习题

!!! question "习题 1"
    设 $S$ 是 $[0,1]^2$ 中全体有理点。证明 $S$ 不是 Jordan 可测集，并解释这与「可数集是零测集」是否矛盾。

!!! question "习题 2"
    设 $f$ 在 $[0,1]^2$ 上有界，且不连续点全都落在对角线 $y=x$ 上。证明 $f$ 可积。

!!! question "习题 3"
    用 Fubini 定理与一维积分求三维球 $B_R=\{x^2+y^2+z^2\le R^2\}$ 的体积。

??? note "习题答案"
    **1.** $S$ 不含任何矩形，故任何分割都有 $\underline\sigma_T(S)=0$；有理点稠密，每个矩形都与 $S$ 相交，故 $\overline\sigma_T(S)=1$。于是 $\underline c(S)=0\ne1=\overline c(S)$，不可测。$S$ 确实可数，但 Jordan 测度只有有限可加性；换成 Lebesgue 测度它才是零测集。

    **2.** 对任意 $\delta>0$，$D_\delta$ 含于对角线 $\{(x,x):0\le x\le1\}$。线段可被任意小面积的窄条覆盖，故 $\overline c(D_\delta)=0$；由定理 3.1，$f$ 可积。

    **3.** 对每个固定的 $z$，截面是圆盘 $x^2+y^2\le R^2-z^2$，面积为 $\pi(R^2-z^2)$；由 Fubini 定理沿 $z$ 切片，

    $$|B_R|=\int_{-R}^{R}\pi(R^2-z^2)\,\mathrm{d}z=2\pi\Bigl(R^3-\frac{R^3}{3}\Bigr)=\frac43\pi R^3.$$

## 相关页面

- [重积分与场论公式](../calculus/multiple-integrals.md)：二重、三重积分与 Green、Gauss、Stokes 公式，本页公式的计算版本。
- [测度与积分](../real-analysis/measure-integral.md)：该页把 Jordan 测度换成 Lebesgue 测度，定理 3.1 是其判据原型。
- [不定积分技巧](indefinite-integrals.md)：原函数计算与分部，Newton–Leibniz 公式的一元工具。
- [定积分的应用](integral-applications.md)：面积、体积与弧长，定理 5.1、6.1 的几何用法。
- [反常积分](improper-integrals.md)：无界区间与瑕点，可积判据的极限推广。
- [含参量积分与 Gamma 函数](parameter-integrals.md)：一致收敛与积分号下求导，Fubini 定理的进一步展开。
- [本区索引](index.md)：本区页面与阅读顺序。

</details>

---

### 2. 微积分｜极限与连续

- **页面**：[极限与连续](../docs/math/calculus/single-variable-differential-limits.md)
- **审阅结论**：**小修**
- **选页理由**：选基础定理链页，5 节覆盖 ε-δ 极限、重要极限、等价无穷小、连续与闭区间整体性质。
- **篇幅**：10,207 → 9,178 字符（重写后为原页的 89.9%）
- **清晰**：从定义、定理到证明的层次清楚，证明步骤有命名，例题与习题能落到具体计算。
- **简洁**：10,207 → 9,178 字符（89.9%），2 例 3 题，对基础页而言篇幅合适。
- **合理**：符合微积分模板；不足是 `~` 在定义 3.1 之前已用于定理 2.1、2.2，符号先于定义出现。
- **建议**：
  1. 把定义 3.1（无穷小与等价无穷小）前移，或在定理 2.1、2.2 中改用显式极限式，解决 `~` 先使用后定义的问题。
  2. 两道例题均偏计算；若想覆盖模板建议的“判断/证明”类型，可把 §5 的一条定理改造成条件检验型例题。

<details>
<summary>展开重写后的完整页面（211 行，9,178 字符）</summary>

# 极限与连续

「$x$ 靠近 $x_0$ 时 $f(x)$ 靠近 $A$」的严格含义是：对任意 $\varepsilon>0$ 都能找到 $\delta>0$，把「靠近」兑现成不等式。日常计算靠四则运算法则、夹逼准则与等价无穷小替换；在整段上连续，得到有界、最值与介值等整体结论。

!!! tip "前置与后续"
    前置：[实数、序列与级数](../real-analysis/lebl-reals-sequences.md) 给出实数完备性。后续：[导数与中值定理](single-variable-differential-derivative.md) 用差商的极限定义导数，[Taylor 展开与极值](single-variable-differential-taylor.md) 把阶数升到任意 $n$。

## 1. 极限的 ε-δ 定义与四则运算

极限的定义只写一次，计算靠两条：四则运算法则把「先算极限再运算」合法化，夹逼准则用两端夹住中间。

!!! abstract "定义 1.1（数列极限）"
    若对任意 $\varepsilon>0$ 存在 $N$，当 $n>N$ 时 $|a_n-A|<\varepsilon$，称数列 $\{a_n\}$ 收敛于 $A$，记作 $\lim_{n\to\infty}a_n=A$。

!!! abstract "定义 1.2（函数极限）"
    设 $f$ 在 $x_0$ 的某去心邻域内有定义。若对任意 $\varepsilon>0$ 存在 $\delta>0$，当 $0<|x-x_0|<\delta$ 时 $|f(x)-A|<\varepsilon$，称 $\lim_{x\to x_0}f(x)=A$。换成单侧或 $|x|>M$ 的邻域即得 $x\to x_0^\pm$ 与 $x\to+\infty$ 的变体。

!!! abstract "定理 1.1（四则运算与复合）"
    设 $\lim f=A$、$\lim g=B$（同一过程；数列同理），则 $\lim(f\pm g)=A\pm B$，$\lim(fg)=AB$；当 $B\ne0$ 时 $\lim\frac{f}{g}=\frac{A}{B}$。若 $\lim_{y\to A}g(y)=g(A)$，则 $\lim g(f(x))=g(A)$。

??? note "证明思路"
    **要证**：四则运算与复合公式成立。
    
    **已知**：定义 1.2。
    
    **第一步（和）**：对任意 $\varepsilon>0$，取 $\delta$ 使 $|f-A|<\varepsilon/2$、$|g-B|<\varepsilon/2$，则 $|(f+g)-(A+B)|<\varepsilon$。
    
    **第二步（积、商与复合）**：$|fg-AB|\le|f||g-B|+|B||f-A|$；$f$ 在 $x_0$ 附近有界，商由 $\frac1g-\frac1B=\frac{B-g}{Bg}$ 与 $|g|$ 有正下界；复合按定义 1.2 先使 $|f(x)-A|$ 足够小。
    
    **结论**：四种运算与复合都保持极限。 $\square$

!!! abstract "定理 1.2（夹逼准则）"
    设 $g(x)\le f(x)\le h(x)$ 于 $0<|x-x_0|<\delta_0$，且 $\lim g=\lim h=A$，则 $\lim f=A$。数列同理：若 $a_n\le b_n\le c_n$ 且 $a_n,c_n\to A$，则 $b_n\to A$。

??? note "证明"
    **要证**：$\lim_{x\to x_0}f(x)=A$。
    
    **已知**：$\lim g=\lim h=A$；$g\le f\le h$ 于 $0<|x-x_0|<\delta_0$。
    
    **第一步**：对 $\varepsilon>0$，有 $\delta_1,\delta_2>0$ 使 $0<|x-x_0|<\delta_1$ 时 $|g(x)-A|<\varepsilon$、$0<|x-x_0|<\delta_2$ 时 $|h(x)-A|<\varepsilon$。
    
    **第二步**：令 $\delta=\min\{\delta_0,\delta_1,\delta_2\}$，则 $0<|x-x_0|<\delta$ 时 $A-\varepsilon<g(x)\le f(x)\le h(x)<A+\varepsilon$。
    
    **结论**：$|f(x)-A|<\varepsilon$，由定义 1.2 得 $\lim f=A$；数列情形把 δ 换成 $N$。 $\square$

## 2. 两个重要极限

第一个极限把 $\sin x$ 换成 $x$；第二个定义 $e$，给出 $\ln(1+x)\sim x$。

!!! abstract "定理 2.1（第一个重要极限）"
    $\lim_{x\to0}\dfrac{\sin x}{x}=1$；由此 $\sin x\sim x$、$\tan x\sim x$（$x\to0$）。

??? note "推导"
    **要证**：$\lim_{x\to0}\dfrac{\sin x}{x}=1$。
    
    **已知**：$0<x<\frac{\pi}{2}$ 时 $\frac12\sin x<\frac12x<\frac12\tan x$；$\cos x\to1$。
    
    **第一步**：各项除 $\frac12\sin x>0$ 得 $1<\dfrac{x}{\sin x}<\dfrac1{\cos x}$，取倒数得 $\cos x<\dfrac{\sin x}{x}<1$。
    
    **第二步**：由定理 1.2，中间项趋于 $1$；$x<0$ 时 $\frac{\sin x}{x}$ 为偶函数，结论相同。
    
    **结论**：$\lim_{x\to0}\frac{\sin x}{x}=1$；又 $\cos x\to1$，故 $\tan x\sim x$。 $\square$

!!! abstract "定理 2.2（第二个重要极限）"
    $\lim_{x\to\infty}\left(1+\dfrac1x\right)^x=e$，等价地 $\lim_{x\to0}(1+x)^{1/x}=e$；取对数得 $\ln(1+x)\sim x$（$x\to0$）。

??? note "证明思路"
    **要证**：两个极限都等于 $e$，且 $\ln(1+x)\sim x$。
    
    **已知**：定义 1.1、定义 1.2；实数完备性。
    
    **第一步（数列）**：$a_n=(1+1/n)^n$ 由二项式展开知单调递增，又 $a_n<1+1+\frac1{2!}+\cdots+\frac1{n!}<3$，故极限存在，记作 $e$。
    
    **第二步（函数与对数）**：对 $x\ge1$ 取 $n\le x<n+1$，则 $\left(1+\frac1{n+1}\right)^n<\left(1+\frac1x\right)^x<\left(1+\frac1n\right)^{n+1}$，两端趋于 $e$，由定理 1.2 得函数极限；$x<0$ 时令 $x=-y$ 化归。令 $x=1/t$ 得 $t\to0$ 的形式。取对数得 $\ln(1+x)/x\to1$。
    
    **结论**：两个极限均为 $e$，且 $\ln(1+x)\sim x$。 $\square$

## 3. 等价无穷小与替换法则

替换只对乘除因子生效：和差必须先提出主部。

!!! abstract "定义 3.1（无穷小与等价无穷小）"
    若 $\lim f=0$，称 $f$ 为该过程中的**无穷小**。设 $f,g$ 为同一过程中的无穷小且 $g\ne0$，若 $\lim\frac{f}{g}=1$，记 $f\sim g$。$x\to0$ 时常用的等价无穷小：$\sin x\sim x$、$\tan x\sim x$、$\arcsin x\sim x$、$\arctan x\sim x$、$1-\cos x\sim\frac{x^2}{2}$、$\ln(1+x)\sim x$、$e^x-1\sim x$、$(1+x)^\alpha-1\sim\alpha x$（$\alpha\in\mathbb{R}$）；由定理 2.1、2.2 与换元得到。

!!! abstract "定理 3.1（等价无穷小替换）"
    设 $x\to x_0$ 时 $f\sim f_1$、$g\sim g_1$，且 $\lim\frac{f_1}{g_1}$ 存在，则 $\lim\frac{f}{g}=\lim\frac{f_1}{g_1}$；若 $\lim f_1h$ 存在，则 $\lim fh=\lim f_1h$。**和差不可替换**。

??? note "证明"
    **要证**：$\lim\frac{f}{g}=\lim\frac{f_1}{g_1}$。
    
    **已知**：$f=f_1(1+\alpha)$、$g=g_1(1+\beta)$，$\alpha,\beta\to0$（定义 3.1）；定理 1.1。
    
    **第一步**：$\frac{f}{g}=\frac{f_1}{g_1}\cdot\frac{1+\alpha}{1+\beta}$。
    
    **第二步**：由定理 1.1，$\frac{1+\alpha}{1+\beta}\to1$，故 $\lim\frac{f}{g}=\lim\frac{f_1}{g_1}$；乘积情形同理。
    
    **结论**：乘除因子可替换。和差不行：$\frac{\sin x-x}{x^3}\to-\frac16$（见[Taylor 展开与极值](single-variable-differential-taylor.md)的定理 1.1）。 $\square$

## 4. 连续与间断点分类

导数要求函数值能接住极限，这就是连续；加在全区间上就换来最值、介值与零点。间断点按单侧极限分类。

!!! abstract "定义 4.1（连续）"
    设 $f$ 在 $x_0$ 的某邻域内有定义。若 $\lim_{x\to x_0}f(x)=f(x_0)$（定义 1.2），称 $f$ 在 $x_0$ **连续**；等价地，$\lim_{\Delta x\to0}\Delta y=0$，其中 $\Delta y=f(x_0+\Delta x)-f(x_0)$。区间上每点连续记 $f\in C(I)$。

!!! abstract "定义 4.2（间断点分类）"
    若 $f$ 在 $x_0$ 的去心邻域内有定义，但在 $x_0$ 无定义或不连续，则 $x_0$ 为间断点。两个单侧极限都存在时为**第一类**：相等但不等于 $f(x_0)$（或无定义）称**可去间断点**，不等称**跳跃间断点**；至少一侧极限不存在时为**第二类**：趋于 $\pm\infty$ 称**无穷间断点**，摆动无极限称**振荡间断点**。

四个典型例子：$x\sin\frac1x$ 在 $0$ 可去（补 $f(0)=0$ 即连续），$\operatorname{sgn}x$ 在 $0$ 跳跃，$\frac1x$ 在 $0$ 无穷，$\sin\frac1x$ 在 $0$ 振荡。第二类只需一侧极限不存在，因而比第一类更坏；「无穷」与「振荡」是两种表现，不是更细的划分。

!!! abstract "命题 4.1（局部保号性）"
    设 $f$ 在 $x_0$ 连续且 $f(x_0)>0$，则存在 $\delta>0$，使 $|x-x_0|<\delta$ 时 $f(x)>\dfrac{f(x_0)}{2}>0$。

??? note "证明"
    **要证**：存在 $\delta>0$，使 $|x-x_0|<\delta$ 时 $f(x)>f(x_0)/2$。
    
    **已知**：$f$ 在 $x_0$ 连续（定义 4.1）；定义 1.2。
    
    **第一步**：对 $\varepsilon=f(x_0)/2>0$，有 $\delta>0$ 使 $0<|x-x_0|<\delta$ 时 $f(x_0)/2<f(x)<3f(x_0)/2$；$x=x_0$ 时直接成立。
    
    **结论**：$x_0$ 附近 $f$ 保持 $f(x_0)$ 的符号；$f(x_0)<0$ 时对 $-f$ 同理。 $\square$

## 5. 闭区间上的整体性质

把每点连续加在整段上，得到有界、取到最值、取遍中间值。证明依赖实数完备性。

!!! abstract "定理 5.1（有界性与最值定理）"
    设 $f$ 在 $[a,b]$ 上连续，则 $f$ 在 $[a,b]$ 上有界，且存在 $x_1,x_2\in[a,b]$ 使 $f(x_1)=\min_{[a,b]}f$、$f(x_2)=\max_{[a,b]}f$。

??? note "证明思路"
    **要证**：$f$ 在 $[a,b]$ 上有界且取到最值。
    
    **已知**：$f$ 在 $[a,b]$ 上连续；确界原理。
    
    **第一步（有界）**：令 $S=\{x\in[a,b]:f\text{ 在 }[a,x]\text{ 上有界}\}$，$c=\sup S$。若 $c<b$，由连续性存在 $\delta>0$ 使 $f$ 在 $[c-\delta,c+\delta]$ 有界，取 $x_0\in S$ 且 $x_0>c-\delta$，则 $f$ 在 $[a,c+\delta]$ 有界，与 $c=\sup S$ 矛盾；故 $c=b$。
    
    **第二步（最值）**：取 $f(x_n)\to M=\sup_{[a,b]}f$，由致密性定理取 $x_{n_k}\to x_0$，连续性给 $f(x_0)=M$；对 $-f$ 同法。
    
    **结论**：$f$ 有界且取到最值。 $\square$

!!! abstract "命题 5.1（零点定理）"
    设 $f$ 在 $[a,b]$ 上连续且 $f(a)f(b)<0$，则存在 $c\in(a,b)$ 使 $f(c)=0$。

??? note "证明"
    **要证**：存在 $c\in(a,b)$ 使 $f(c)=0$。
    
    **已知**：$f$ 在 $[a,b]$ 上连续（定义 4.1）；不妨设 $f(a)<0<f(b)$；确界原理；命题 4.1。
    
    **第一步**：令 $S=\{x\in[a,b]:f(x)\le0\}$，则 $a\in S$ 且以 $b$ 为上界，故 $c=\sup S\in[a,b]$。
    
    **第二步**：取 $x_n\in S$、$x_n\to c$，连续性给 $f(c)\le0$；由命题 4.1，$b$ 附近 $f>0$，故 $c<b$。
    
    **第三步**：若 $f(c)<0$，对 $-f$ 用命题 4.1 得 $f<0$ 于 $(c-\delta,c+\delta)$，于是 $c+\delta/2\in S$（$\delta$ 小使 $c+\delta/2<b$），与 $c=\sup S$ 矛盾。
    
    **结论**：$f(c)=0$，且 $c\in(a,b)$。 $\square$

!!! abstract "推论 5.1（介值定理）"
    设 $f$ 在 $[a,b]$ 上连续，$m=\min_{[a,b]}f$、$M=\max_{[a,b]}f$，则对任意 $\mu\in[m,M]$ 存在 $c\in[a,b]$ 使 $f(c)=\mu$。

??? note "证明"
    **要证**：对任意 $\mu\in[m,M]$ 存在 $c\in[a,b]$ 使 $f(c)=\mu$。
    
    **已知**：定理 5.1 给出 $f(x_1)=m$、$f(x_2)=M$；命题 5.1。
    
    **第一步**：$\mu=m$ 取 $c=x_1$，$\mu=M$ 取 $c=x_2$。
    
    **第二步**：设 $m<\mu<M$ 且 $x_1<x_2$，令 $F=f-\mu$，则 $F(x_1)<0<F(x_2)$，由命题 5.1 存在 $c\in(x_1,x_2)$ 使 $F(c)=0$；$x_2<x_1$ 时对调端点。 $\square$

## 例题

!!! example "例 6.1（等价无穷小与替换）"
    求 $\lim_{x\to0}\dfrac{\sqrt[3]{1+2x}-1}{\ln(1+x)}$。

??? note "解答"
    分子是 $(1+u)^\alpha-1$ 的形状，取 $u=2x$、$\alpha=\frac13$，由定义 3.1 得 $\sqrt[3]{1+2x}-1\sim\frac{2x}{3}$；分母 $\ln(1+x)\sim x$。两者都是乘除因子，由定理 3.1 整体替换：原式 $=\lim_{x\to0}\frac{2x/3}{x}=\frac23$。
    
    和差不能这样换：$\frac{\sqrt[3]{1+2x}-1-\frac{2x}{3}}{x^2}$ 若把分子首项换成 $\frac{2x}{3}$ 会得到 $0$，真实主部却是 $-\frac49x^2$。

!!! example "例 6.2（间断点分类）"
    求 $f(x)=\dfrac{x^2-1}{x^2-3x+2}$ 的间断点并分类。

??? note "解答"
    分母 $x^2-3x+2=(x-1)(x-2)$ 在 $x=1,2$ 处为零，且去心邻域内有定义，故即全部间断点。
    
    $x=1$：约去公因子 $x-1$ 后 $f(x)=\frac{x+1}{x-2}$（$x\ne1$），$\lim_{x\to1}f(x)=-2$，两个单侧极限都存在且相等，属**可去间断点**；补 $f(1)=-2$ 即连续。
    
    $x=2$：分子趋于 $3$、分母趋于 $0$，极限不存在而趋于无穷（$x\to2^+$ 时 $+\infty$，$x\to2^-$ 时 $-\infty$），属**无穷间断点**，是第二类。

## 习题

1. 求 $\lim_{x\to0}\dfrac{\tan x-\sin x}{x^3}$。
2. 判断 $f(x)=\dfrac{e^{1/x}-1}{e^{1/x}+1}$ 在 $x=0$ 处的间断点类型。
3. 设 $f(x)=x^5-3x+1$，证明 $f$ 在 $(0,1)$ 与 $(1,2)$ 内各至少有一个零点。

??? note "习题答案"
    **1.** 化为积：$\tan x-\sin x=\tan x(1-\cos x)$。由定义 3.1 与定理 3.1，$\tan x-\sin x\sim x\cdot\frac{x^2}{2}=\frac{x^3}{2}$，故原式 $=\frac12$。和差不能直接替换。
    
    **2.** $x\to0^+$ 时 $1/x\to+\infty$，分子分母同除 $e^{1/x}$ 得 $f(x)\to1$；$x\to0^-$ 时 $e^{1/x}\to0$，得 $f(x)\to-1$。单侧极限存在但不等，按定义 4.2 属第一类**跳跃间断点**；补一个值接不住两边。
    
    **3.** $f$ 是多项式，在 $\mathbb{R}$ 上连续。$f(0)=1>0>f(1)=-1$ 给出 $f(0)f(1)<0$，由命题 5.1 存在 $c_1\in(0,1)$ 使 $f(c_1)=0$；$f(1)<0<f(2)=27$ 给出 $c_2\in(1,2)$。两区间不交，故 $c_1\ne c_2$；零点定理只给存在性。

## 相关页面

- [一元函数微分学](single-variable-differential.md)：整组概览与阅读顺序。
- [导数与中值定理](single-variable-differential-derivative.md)：差商极限定义导数；本页法则在其后复用。
- [Taylor 展开与极值](single-variable-differential-taylor.md)：把阶数升到任意 $n$，用于更难的极限。
- [实数、序列与级数](../real-analysis/lebl-reals-sequences.md)：确界原理与实数完备性。
- [连续与导数](../real-analysis/lebl-continuity-derivative.md)：连续与可导的更一般处理。
- [多元函数微分学](multivariable-differential.md)：把极限与连续推广到多元。
- [数列极限理论](../analysis/sequence-limits.md) 与 [函数极限与连续函数](../analysis/function-limits-continuity.md)：严格理论。
- [微积分](index.md)：本区目录与阅读顺序。

</details>

---

### 3. 实分析｜连续与导数

- **页面**：[连续与导数](../docs/math/real-analysis/lebl-continuity-derivative.md)
- **审阅结论**：**通过**
- **选页理由**：选标准理论正文页，5 节依次处理函数极限与连续、闭区间整体性质、一致连续、导数与中值定理、Taylor 定理。
- **篇幅**：12,296 → 11,046 字符（重写后为原页的 89.8%）
- **清晰**：每条定理都先写条件再折叠证明，例题是具体函数与具体构造，不是定理复述。
- **简洁**：12,296 → 11,046 字符（89.8%），删去数条非编号评注但保留 3 例 3 题，精炼得当。
- **合理**：符合本课程“定义—命题/定理—折叠证明—条件边界”的模板；命题 3.1 的反例与定理 3.1 的证明均完整。
- **建议**：
  1. 命题 4.1“可导蕴含连续”后可补一句反例（如 $f(x)=|x|$）说明逆命题不成立；原页此类条件边界评注在压缩时被删。
  2. §3 可补一句“$f'$ 有界则 $f$ 一致连续（Lipschitz）”作为可操作判据，帮助读者把一致连续从定义落到验证。

<details>
<summary>展开重写后的完整页面（281 行，11,046 字符）</summary>

# 连续与导数

连续把「函数值随自变量一起变」写成 $\varepsilon$-$\delta$ 语言，$[a,b]$ 上的连续函数因此有界、取到最值、取遍中间值；导数刻画「局部像直线」，中值定理把局部信息升级为整体结论，Taylor 定理再推到高阶。本页先讲函数极限、连续与闭区间上的整体性质，再讲一致连续，最后讲导数、中值定理与 Taylor 展开。

!!! tip "前置与后续"
    - 前置：[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的 $\varepsilon$-$N$ 语言、Bolzano–Weierstrass 定理与单调收敛定理。
    - 后续：[Riemann 积分](lebl-integral.md) 用连续性与介值定理证明可积；[非线性方程求根](../numerical-analysis/nonlinear-equations.md) 的二分法与 Newton 法分别来自介值定理与 Taylor 展开。

## 1. 函数极限与连续

数列的极限只关心下标趋于无穷，函数的极限还要说明 $x$ 从何处靠近 $c$；先排除「$x$ 根本无法靠近 $c$」的情形。

!!! abstract "定义 1.1（聚点与函数极限）"
    设 $S\subset\mathbb{R}$、$x\in\mathbb{R}$。若对每个 $\varepsilon>0$ 有 $(x-\varepsilon,x+\varepsilon)\cap(S\setminus\{x\})\ne\varnothing$，称 $x$ 为 $S$ 的**聚点**（cluster point）。设 $f:S\to\mathbb{R}$、$c$ 是 $S$ 的聚点；若存在 $L\in\mathbb{R}$，使对每个 $\varepsilon>0$ 存在 $\delta>0$，当 $x\in S$、$0<|x-c|<\delta$ 时 $|f(x)-L|<\varepsilon$，则称 $f$ 在 $c$ 处有**极限** $L$，记作 $\lim_{x\to c}f(x)=L$。

!!! abstract "定义 1.2（连续）"
    设 $S\subset\mathbb{R}$、$c\in S$、$f:S\to\mathbb{R}$。若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $x\in S$ 且 $|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$，称 $f$ 在 $c$ **连续**；若 $f$ 在 $S$ 的每一点连续，称 $f$ 在 $S$ 上连续。它只要求 $x=c$ 处的取值与邻近取值相容，不要求 $c$ 是聚点。

!!! abstract "命题 1.1（连续性的序列刻画）"
    设 $f:S\to\mathbb{R}$、$c\in S$。$f$ 在 $c$ 连续，当且仅当对每个满足 $x_n\in S$、$\lim_{n\to\infty}x_n=c$ 的数列都有 $\lim_{n\to\infty}f(x_n)=f(c)$。

??? note "证明"
    **要证**：等价性。

    **已知**：定义 1.2；[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定义 1.1。

    **第一步（连续推出数列）**：任给 $\varepsilon>0$，取定义 1.2 的 $\delta>0$；由 $x_n\to c$ 取 $N$ 使 $n\ge N$ 时 $|x_n-c|<\delta$，故 $|f(x_n)-f(c)|<\varepsilon$。

    **第二步（逆否）**：若 $f$ 在 $c$ 不连续，则存在 $\varepsilon>0$，对每个 $\delta>0$ 有 $x\in S$ 使 $|x-c|<\delta$ 且 $|f(x)-f(c)|\ge\varepsilon$；取 $\delta=1/n$ 得 $x_n\in S$，则 $x_n\to c$ 而 $f(x_n)\not\to f(c)$。

    **结论**：等价性成立。$\square$

## 2. 闭区间上的整体性质

开区间上的连续函数可以无界、可以不取最值；$[a,b]$ 的「有界闭」把这两种病都治好。三条定理的证明同出一辙：造一列点，用 Bolzano–Weierstrass 抽出收敛子列，再由命题 1.1 取极限。

!!! abstract "定理 2.1（有界性定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，则 $f$ 在 $[a,b]$ 上有界。

??? note "证明"
    **要证**：$f$ 有界。

    **已知**：[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1；命题 1.1。

    **第一步（反设无界）**：对每个 $n$ 取 $x_n\in[a,b]$ 使 $|f(x_n)|\ge n$。

    **第二步（抽收敛子列）**：由 Bolzano–Weierstrass 定理有子列 $x_{n_i}\to x$；又 $a\le x_{n_i}\le b$，故 $x\in[a,b]$。

    **第三步（连续性给出矛盾）**：由命题 1.1，$f(x_{n_i})\to f(x)$，故 $\{f(x_{n_i})\}$ 有界；但 $|f(x_{n_i})|\ge n_i\ge i$ 无界，矛盾。

    **结论**：$f$ 在 $[a,b]$ 上有界。$\square$

!!! abstract "定理 2.2（最值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，则 $f$ 在 $[a,b]$ 上取到最大值与最小值，即存在 $x,y\in[a,b]$ 使 $f(x)=\inf f([a,b])$、$f(y)=\sup f([a,b])$。

??? note "证明"
    **要证**：最值被取到。

    **已知**：定理 2.1；[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1；命题 1.1。

    **第一步（造逼近上确界的数列）**：令 $M=\sup f([a,b])$。对每个 $n$，$M-1/n$ 不是上界，故有 $y_n\in[a,b]$ 使 $f(y_n)>M-1/n$。

    **第二步（抽子列）**：由 Bolzano–Weierstrass 定理有子列 $y_{n_i}\to y\in[a,b]$。

    **第三步（连续性取极限）**：由命题 1.1，$f(y)=\lim_i f(y_{n_i})\ge M$；又 $f(y)\le M$，故 $f(y)=M$。对 $\inf$ 同理。

    **结论**：最值均被取到。$\square$

!!! abstract "定理 2.3（介值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，$y$ 严格介于 $f(a)$ 与 $f(b)$ 之间，则存在 $c\in(a,b)$ 使 $f(c)=y$。

??? note "证明"
    **要证**：方程 $f(c)=y$ 在 $(a,b)$ 内有解。

    **已知**：[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 2.1（单调收敛定理）；命题 1.1。

    **第一步（化归到变号）**：令 $g(x)=f(x)-y$，必要时用 $-g$ 代替 $g$，可设 $g(a)<0<g(b)$。

    **第二步（二分构造区间套）**：令 $a_1=a$、$b_1=b$。若 $g\big(\frac{a_n+b_n}{2}\big)\ge0$，令 $a_{n+1}=a_n$、$b_{n+1}=\frac{a_n+b_n}{2}$；否则令 $a_{n+1}=\frac{a_n+b_n}{2}$、$b_{n+1}=b_n$。归纳得 $g(a_n)<0\le g(b_n)$ 且 $b_n-a_n=\frac{b-a}{2^{n-1}}$。

    **第三步（取极限）**：$\{a_n\}$ 单调递增有上界，由单调收敛定理收敛到 $c$，且 $b_n\to c$、$c\in[a,b]$；由命题 1.1，$g(a_n)<0$ 与 $g(b_n)\ge0$ 给出 $g(c)\le0$ 与 $g(c)\ge0$，故 $g(c)=0$。

    **结论**：$f(c)=y$。$\square$

有界闭与连续都不能去掉：$(0,1)$ 上 $1/x$ 连续但无界、不取 $1/2$；$[0,1]$ 上 $f(0)=0$、$f(x)=1/x$ 不连续且无界。

!!! abstract "推论 2.1（奇次多项式有实根）"
    设 $p$ 是奇次实系数多项式，则存在 $x\in\mathbb{R}$ 使 $p(x)=0$。

??? note "证明"
    **要证**：存在零点。

    **第一步（两端异号）**：设 $p(x)=a_nx^n+\cdots+a_0$、$n$ 为奇数、$a_n\ne0$；则 $x\to\pm\infty$ 时 $p(x)$ 的符号由 $a_nx^n$ 决定，两端符号相反。

    **第二步（用介值定理）**：取 $R>0$ 充分大使 $p(-R)$ 与 $p(R)$ 异号，在 $[-R,R]$ 上用定理 2.3。

    **结论**：奇次多项式必有实根。$\square$

## 3. 一致连续

连续性的 $\delta$ 可以依赖点 $c$；一致连续要求同一个 $\delta$ 对所有点有效。这个区别在 $[a,b]$ 上消失，在开区间或 $\mathbb{R}$ 上却是本质的。

!!! abstract "定义 3.1（一致连续）"
    设 $S\subset\mathbb{R}$、$f:S\to\mathbb{R}$。若对每个 $\varepsilon>0$ 存在 $\delta>0$，使 $x,c\in S$ 且 $|x-c|<\delta$ 时 $|f(x)-f(c)|<\varepsilon$，称 $f$ 在 $S$ 上**一致连续**（uniformly continuous）。

!!! abstract "命题 3.1（连续不蕴含一致连续）"
    $f(x)=1/x$ 在 $(0,1)$ 上连续，但不一致连续。

??? note "证明"
    **要证**：$f$ 连续，且不一致连续。

    **第一步（连续性）**：任给 $\varepsilon>0$、$c\in(0,1)$。当 $|x-c|<c/2$ 时 $|1/x-1/c|<\frac{2|x-c|}{c^2}$，取 $\delta=\min\{\frac c2,\frac{c^2\varepsilon}{2}\}$ 得连续。

    **第二步（造两列）**：取 $n\ge2$，$x_n=1/n$、$y_n=1/(n+1)$：$|x_n-y_n|=\frac1{n(n+1)}\to0$，而 $|f(x_n)-f(y_n)|=1$。

    **第三步（否定一致连续）**：取 $\varepsilon=1$。任何 $\delta>0$ 都有 $n\ge2$ 使 $|x_n-y_n|<\delta$，而函数值差为 $1$，故不存在定义 3.1 中的 $\delta$。

    **结论**：连续不蕴含一致连续。$\square$

!!! abstract "定理 3.1（闭区间上连续即一致连续）"
    设 $f:[a,b]\to\mathbb{R}$ 连续，则 $f$ 在 $[a,b]$ 上一致连续。

??? note "证明"
    **要证**：存在只依赖 $\varepsilon$ 的 $\delta$。

    **已知**：[数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md) 的定理 3.1；命题 1.1。

    **第一步（反设并取两列）**：反设存在 $\varepsilon>0$，对每个 $n$ 取 $x_n,y_n\in[a,b]$ 使 $|x_n-y_n|<1/n$ 且 $|f(x_n)-f(y_n)|\ge\varepsilon$。

    **第二步（抽子列并夹住另一列）**：由 Bolzano–Weierstrass 定理有子列 $x_{n_k}\to c\in[a,b]$，且 $|y_{n_k}-c|\le|y_{n_k}-x_{n_k}|+|x_{n_k}-c|$ 故 $y_{n_k}\to c$。

    **第三步（连续性矛盾）**：由命题 1.1，$f(x_{n_k})$、$f(y_{n_k})\to f(c)$，故 $|f(x_{n_k})-f(y_{n_k})|\to0$，与 $\ge\varepsilon$ 矛盾。

    **结论**：$f$ 在 $[a,b]$ 上一致连续。$\square$

## 4. 导数与中值定理

导数把「局部像直线」写成差商的极限；中值定理把导数在某点的值与被比较的两点之差绑在一起，是本页最有用的桥梁。

!!! abstract "定义 4.1（导数）"
    设 $I$ 为区间、$f:I\to\mathbb{R}$、$c\in I$。若极限 $\lim_{x\to c}\frac{f(x)-f(c)}{x-c}$ 存在，称 $f$ 在 $c$ **可导**，该极限称为**导数**，记作 $f'(c)$；若 $f$ 在 $I$ 上每点可导，称 $f$ 在 $I$ 上可导。

!!! abstract "命题 4.1（可导蕴含连续）"
    若 $f:I\to\mathbb{R}$ 在 $c\in I$ 可导，则 $f$ 在 $c$ 连续。

??? note "证明"
    **要证**：$f$ 在 $c$ 连续。

    **第一步（改写增量）**：对 $x\ne c$ 有 $f(x)-f(c)=\frac{f(x)-f(c)}{x-c}\cdot(x-c)$。

    **第二步（取极限）**：由定义 4.1，右端两个因子分别趋于 $f'(c)$ 与 $0$，故 $f(x)-f(c)\to0$。

    **结论**：$f$ 在 $c$ 连续。$\square$

!!! abstract "定理 4.1（Rolle 定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续、在 $(a,b)$ 上可导且 $f(a)=f(b)$，则存在 $c\in(a,b)$ 使 $f'(c)=0$。

??? note "证明"
    **要证**：区间内部有导数为零的点。

    **第一步（最值的位置）**：由定理 2.2，$f$ 取到最大值 $M$ 与最小值 $m$。若 $f$ 非常数，则 $M>f(a)$ 或 $m<f(a)$，相应极值点在内部；若 $f$ 为常数，任取 $c\in(a,b)$。

    **第二步（内部极值点导数为零）**：设 $c$ 为内部最大值点。$x>c$ 时差商 $\le0$，$x<c$ 时差商 $\ge0$，令 $x\to c^\pm$ 得 $f'(c)\le0$ 与 $f'(c)\ge0$，故 $f'(c)=0$；最小值点同理。

    **结论**：$f'$ 在 $(a,b)$ 内有零点。$\square$

端点相等与内部可导都不可省：$f(x)=x$ 在 $[0,1]$ 上 $f'\equiv1$；$f(x)=|x|$ 在 $[-1,1]$ 上端点相等但 $0$ 处不可导。

!!! abstract "定理 4.2（中值定理）"
    设 $f:[a,b]\to\mathbb{R}$ 连续、在 $(a,b)$ 上可导，则存在 $c\in(a,b)$ 使 $f(b)-f(a)=f'(c)(b-a)$。

??? note "证明"
    **要证**：存在 $c$ 使导数等于割线斜率。

    **第一步（减去割线）**：令 $g(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a)$，则 $g(a)=g(b)=0$，且 $g$ 连续、在 $(a,b)$ 上可导。

    **第二步（用 Rolle）**：由定理 4.1 得 $c\in(a,b)$ 使 $g'(c)=0$；又 $g'(c)=f'(c)-\frac{f(b)-f(a)}{b-a}$，即得结论。

    **结论**：$f(b)-f(a)=f'(c)(b-a)$。$\square$

于是 $f'=0$ 时 $f$ 为常数，$f'>0$ 时严格递增。

## 5. Taylor 定理

中值定理可以读成「$n=0$ 的 Taylor 定理」：用 $0$ 次多项式近似，误差恰是 $f'(c)$ 乘上距离。Taylor 定理把这件事推到 $n$ 阶，「用多项式模仿函数」于是有了可计算的误差项。

!!! abstract "定义 5.1（Taylor 多项式）"
    设 $f$ 在 $x_0$ 处 $n$ 次可导，称

    $$P_n(x)=\sum_{k=0}^{n}\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k$$

    为 $f$ 在 $x_0$ 处的 $n$ 次 **Taylor 多项式**；它在 $x_0$ 处与 $f$ 有相同的 $0,1,\dots,n$ 阶导数。

!!! abstract "定理 5.1（Taylor 定理）"
    设 $f$ 在 $[a,b]$ 上有 $n$ 个连续导数、在 $(a,b)$ 上 $n+1$ 阶可导，$x_0\ne x$ 且都属于 $[a,b]$，则存在介于 $x_0$ 与 $x$ 之间的 $c$ 使

    $$f(x)=P_n(x)+\frac{f^{(n+1)}(c)}{(n+1)!}(x-x_0)^{n+1}.$$

    右端第二项称为 **Lagrange 余项**。

??? note "证明"
    **要证**：余项可以写成 $\frac{f^{(n+1)}(c)}{(n+1)!}(x-x_0)^{n+1}$。

    **第一步（用 $M$ 参数化）**：取 $M$ 使 $f(x)=P_n(x)+M(x-x_0)^{n+1}$，并令 $g(s)=f(s)-P_n(s)-M(s-x_0)^{n+1}$。

    **第二步（$g$ 的零点）**：由定义 5.1，$g(x_0)=g'(x_0)=\cdots=g^{(n)}(x_0)=0$，又 $g(x)=0$。

    **第三步（反复用 Rolle）**：在 $x_0$ 与 $x$ 之间对 $g,g',\dots,g^{(n)}$ 依次用定理 4.1，得 $c$ 使 $g^{(n+1)}(c)=0$；而 $g^{(n+1)}(s)=f^{(n+1)}(s)-(n+1)!M$，故 $M=\frac{f^{(n+1)}(c)}{(n+1)!}$。

    **结论**：Taylor 公式成立。$\square$

!!! abstract "命题 5.1（二阶导数判别法）"
    设 $f:(a,b)\to\mathbb{R}$ 二阶连续可导、$x_0\in(a,b)$、$f'(x_0)=0$、$f''(x_0)>0$，则 $f$ 在 $x_0$ 取严格极小值。

??? note "证明"
    **要证**：$x_0$ 为严格极小点。

    **第一步（保号）**：由 $f''$ 连续，存在 $\delta>0$ 使 $|x-x_0|<\delta$ 时 $f''(x)>0$。

    **第二步（Taylor 展开）**：由定理 5.1（$n=1$），存在 $c$ 介于 $x_0$ 与 $x$ 之间使 $f(x)=f(x_0)+\frac{f''(c)}{2}(x-x_0)^2$。

    **第三步（判号）**：$f''(c)>0$ 且 $(x-x_0)^2>0$，故 $f(x)>f(x_0)$。

    **结论**：$x_0$ 为严格极小点；$f''(x_0)<0$ 时同理。$\square$

## 例题

!!! example "例 1（介值定理、Rolle 定理与二分法）"
    证明 $x^3+x-1=0$ 在 $(0,1)$ 内恰有一个根，并用二分法给出误差小于 $0.1$ 的近似。

??? note "解答"
    **目标**：证明根存在唯一，并求误差小于 $0.1$ 的近似。

    **第一步（存在性）**：令 $f(x)=x^3+x-1$。$f(0)=-1<0<f(1)=1$，由定理 2.3 在 $(0,1)$ 内有根。

    **第二步（唯一性）**：若有两根 $x_1<x_2$，由定理 4.1 存在 $c\in(x_1,x_2)$ 使 $f'(c)=0$；但 $f'(x)=3x^2+1>0$，矛盾。

    **第三步（二分与误差）**：由 $f(0.5)=-0.375$、$f(0.75)=0.171875$、$f(0.625)=-0.130859$ 知根在 $(0.625,0.75)$。取中点 $0.6875$，误差不超过半区间长 $0.0625<0.1$。$\square$

!!! example "例 2（中值定理证一致连续）"
    证明对一切 $x,y\in\mathbb{R}$ 有 $|\sin x-\sin y|\le|x-y|$，并由此说明 $\sin$ 在 $\mathbb{R}$ 上一致连续。

??? note "解答"
    **目标**：用中值定理验证定义 3.1。

    **第一步（$\sin$ 的情形）**：$x=y$ 时两边为 $0$；设 $x<y$，由定理 4.2 存在 $c\in(x,y)$ 使 $\sin y-\sin x=\cos c\,(y-x)$，故 $|\sin y-\sin x|\le|y-x|$。

    **第二步（一致连续）**：给定 $\varepsilon>0$ 取 $\delta=\varepsilon$，当 $|x-y|<\delta$ 时 $|\sin x-\sin y|<\varepsilon$，正是定义 3.1。$\square$

!!! example "例 3（Taylor 余项估计数值误差）"
    用三次 Taylor 多项式估计 $e^{0.1}$，并给出误差上界。

??? note "解答"
    **目标**：写出 $P_3$，用 Lagrange 余项估计误差。

    **第一步（写出多项式）**：取 $x_0=0$、$x=0.1$，$f(x)=e^x$ 的各阶导数都是 $e^x$，故 $P_3(0.1)=1+0.1+\frac{0.1^2}{2}+\frac{0.1^3}{6}=1.1051666\ldots$。

    **第二步（估计余项）**：由定理 5.1，存在 $c\in(0,0.1)$ 使余项 $R_3=f(0.1)-P_3(0.1)=\frac{e^c}{24}(0.1)^4$；因 $e^c<e^{0.1}<1.11$，得 $|R_3|<\frac{1.11\times10^{-4}}{24}<4.7\times10^{-6}$。$\square$

## 习题

1. 证明 $f(x)=x^2$ 在 $[-1,1]$ 上一致连续，但在 $\mathbb{R}$ 上不一致连续。
2. 对 $f(x)=x^3$ 在 $[0,2]$ 上求中值定理中的 $c$，并解释为什么定理只断言 $c$ 存在而不断言唯一。
3. 用 Taylor 定理证明：对一切 $x\ge0$ 有 $e^x\ge1+x+\frac{x^2}{2}$。

??? note "习题答案"
    **1.** 在 $[-1,1]$ 上 $|x^2-y^2|\le2|x-y|$，取 $\delta=\varepsilon/2$；在 $\mathbb{R}$ 上取 $x_n=n$、$y_n=n+1/n$，则 $|x_n-y_n|\to0$ 而 $|x_n^2-y_n^2|\ge2$，故不一致连续。

    **2.** $\frac{f(2)-f(0)}{2}=4$，$f'(c)=3c^2=4$ 得 $c=2/\sqrt3\in(0,2)$；一般函数同一割线斜率可能在多处取到，定理只断言存在。

    **3.** 在 $[0,x]$ 上用定理 5.1（$n=2$，$x_0=0$）：$e^x=1+x+\frac{x^2}{2}+\frac{e^c}{6}x^3$，$c\in(0,x)$；余项非负，故得结论。

## 相关页面

- [实数、序列与级数](lebl-reals-sequences.md)：实数与数列线的入口。
- [数列极限、Cauchy 列与完备性](lebl-reals-sequences-limits.md)：Bolzano–Weierstrass 与单调收敛定理。
- [Riemann 积分](lebl-integral.md)：用连续性与介值定理证明可积。
- [R 的拓扑与连续函数](hunter-topology.md)：连续性与整体性质按开集、紧性重讲。
- [非线性方程求根](../numerical-analysis/nonlinear-equations.md)：二分法与 Newton 法。
- [牛顿法](../opt/newton.md)：一阶 Taylor 迭代。
- [梯度下降法](../opt/gradient-descent.md)：导数与中值定理型估计的应用。

</details>

---

### 4. 复变函数｜全纯函数的积分表示

- **页面**：[全纯函数的积分表示](../docs/math/complex-analysis/cauchy-integral.md)
- **审阅结论**：**小修**
- **选页理由**：选核心定理链页，6 节覆盖 Cauchy–Goursat、Cauchy 积分公式、推论、∂̄ 问题与 Runge 逼近。
- **篇幅**：16,227 → 14,601 字符（重写后为原页的 90.0%）
- **清晰**：主线非常清楚；定理依赖顺序正确，证明折叠块内部有“要证—已知—步骤—结论”。
- **简洁**：16,227 → 14,601 字符（90.0%），证明密集但基本没有重复叙述，3 例 3 题保留。
- **合理**：符合复变函数模板；代价是 Cauchy–Goursat 的可微估计和 ∂̄ 解的正则性被压缩成概括语，证明细节略薄。
- **建议**：
  1. 在定理 2.1 的折叠证明中补一行三角形分割上的模估计（或明确引用的引理），让关键结论可复核。
  2. §5 幂零/奇异常用“标准奇异积分估计”一带而过，建议标明该估计的出处与适用前提。

<details>
<summary>展开重写后的完整页面（340 行，14,601 字符）</summary>

# 全纯函数的积分表示

复变函数的积分沿曲线对复值函数求和，与实变量 Riemann 积分共享定义与估计手法；全纯性使闭曲线的积分、变上限积分与边界积分具有极强的刚性。本页先建立积分与长大不等式，再证明 Cauchy–Goursat 定理、Cauchy 积分公式及其推论，最后处理非齐次公式、一维 $\bar\partial$ 问题与 Runge 逼近。

!!! tip "前置与后续"
    前置：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[复数与复变函数](complex-numbers.md)中的曲线、模与辐角语言。后续：[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)。

## 1. 复积分

沿曲线对复变函数求和与实变量 Riemann 积分平行，只是被积函数取值于复平面并用复增量作权重。本节先给出定义，再证明长大不等式。

!!! abstract "定义 1.1（沿可求长曲线的积分）"
    设 $\gamma$ 是长度为 $L$ 的可求长曲线，$f$ 是 $\gamma$ 上的复值函数。沿 $\gamma$ 的正方向取分点 $z_0,\dots,z_n$，在第 $k$ 段弧上任取 $\zeta_k$，作 Riemann 和 $\sum_{k=1}^n f(\zeta_k)(z_k-z_{k-1})$。若当各段弧长的最大值 $\lambda\to0$ 时，不论分点与 $\zeta_k$ 如何选取，这些和总趋于同一极限，则称此极限为 $f$ 沿 $\gamma$ 的**积分**，记作

    $$\int_\gamma f(z)\,dz=\lim_{\lambda\to0}\sum_{k=1}^n f(\zeta_k)(z_k-z_{k-1}).$$

    当 $f$ 连续时该极限存在。

若 $\gamma$ 光滑，$z=\gamma(t)$（$a\le t\le b$），则 $\int_\gamma f\,dz=\int_a^b f(\gamma(t))\gamma'(t)\,dt$；由此直接算得 $\int_\gamma dz=\beta-\alpha$ 与 $\int_\gamma z\,dz=(\beta^2-\alpha^2)/2$（$\alpha,\beta$ 是起终点），且积分线性、逆向变号、首尾相接相加。特别地，对圆周 $|z-a|=r$（逆时针）与 $n\in\mathbb Z$，

$$\int_{|z-a|=r}\frac{dz}{(z-a)^n}=\begin{cases}2\pi\mathrm i,&n=1,\\0,&n\ne1.\end{cases}$$

!!! abstract "性质 1.1（长大不等式）"
    设 $f$ 在可求长曲线 $\gamma$ 上连续，$\gamma$ 的长度为 $L$，$M=\sup_{z\in\gamma}|f(z)|$。则

    $$\left|\int_\gamma f(z)\,dz\right|\le ML.$$

??? note "证明"
    **要证**：$\left|\int_\gamma f(z)\,dz\right|\le ML$。

    **已知**：定义 1.1；$|f(z)|\le M$ 于 $\gamma$。

    **第一步**：对任一 Riemann 和，由三角不等式与 $|f(\zeta_k)|\le M$，有

    $$\left|\sum_{k=1}^n f(\zeta_k)(z_k-z_{k-1})\right|\le M\sum_{k=1}^n|z_k-z_{k-1}|.$$

    **第二步**：每段弦长不超过对应弧长，故右端不超过 $ML$；令 $\lambda\to0$，由极限保序得结论。

    **结论**：长大不等式成立。$\square$

## 2. Cauchy 积分定理与原函数

若全纯函数沿闭曲线的积分总为零，则积分只依赖起点与终点，可以定义变上限积分并求导。定理 2.1 说明单连通性正是这一性质的几何条件。

!!! abstract "定理 2.1（Cauchy–Goursat 定理）"
    设 $D\subset\mathbb C$ 是单连通域，$f\in H(D)$。则对 $D$ 中任一条可求长闭曲线 $\gamma$，有 $\int_\gamma f(z)\,dz=0$。

??? note "证明"
    **要证**：单连通域 $D$ 上全纯函数的任一可求长闭曲线积分为零。

    **已知**：$D$ 单连通，$f\in H(D)$；长大不等式；Cantor 定理。

    **第一步**（三角形）：设 $\gamma$ 是 $D$ 中三角形边界，$M=\left|\int_\gamma f\,dz\right|$。把三角形四等分，四个小三角形边界的积分之和等于原积分，故其中一个小三角形边界 $\gamma_1$ 满足 $\left|\int_{\gamma_1}f\,dz\right|\ge M/4$。重复可得嵌套三角形序列 $\gamma_n$，满足 $\left|\int_{\gamma_n}f\,dz\right|\ge M/4^n$ 且直径趋于 $0$；由 Cantor 定理有公共点 $z_0\in D$。由 $f$ 在 $z_0$ 处可微，对任意 $\varepsilon>0$，当 $n$ 充分大时由长大不等式得 $\left|\int_{\gamma_n}f\,dz\right|\le\varepsilon L_n^2$（$L_n=L/2^n$ 为 $\gamma_n$ 的长度，且 $\int_{\gamma_n}dz=\int_{\gamma_n}z\,dz=0$）。与 $M/4^n$ 比较得 $M\le\varepsilon L^2$，故 $M=0$。

    **第二步**（一般情形）：多边形边界可分解为三角形；一般闭曲线可用落在 $D$ 内小圆盘中的弦逐段代替，积分差由 $f$ 的一致连续性任意小。

    **结论**：定理得证。$\square$

!!! abstract "定理 2.2（多连通域上的 Cauchy 定理）"
    设 $\gamma_0,\gamma_1,\dots,\gamma_n$ 是可求长简单闭曲线，$\gamma_1,\dots,\gamma_n$ 都在 $\gamma_0$ 内部，且其中每一条都在其余各条的外部；它们围成 $n+1$ 连通域 $D$，取正向边界 $\partial D$（区域在左侧）。若 $f\in H(D)\cap C(\overline D)$，则

    $$\int_{\partial D}f(z)\,dz=0,\qquad\text{即}\qquad \int_{\gamma_0}f\,dz=\sum_{k=1}^n\int_{\gamma_k}f\,dz,$$

    右端沿各 $\gamma_k$ 的逆时针方向计算。

??? note "证明"
    **要证**：$\int_{\partial D}f\,dz=0$。

    **已知**：$f\in H(D)\cap C(\overline D)$，$D$ 的边界由 $\gamma_0,\dots,\gamma_n$ 组成；定理 2.1。

    **第一步**：用 $D$ 内辅助线把各内边界与 $\gamma_0$ 连接，把 $D$ 分成若干单连通域；$f$ 在每个分出的闭域上连续、内部全纯。

    **第二步**：对各分块把边界略微向内移动，用定理 2.1 得积分为零，再令移动距离趋于零。相加时辅助线来回抵消，剩下沿 $\partial D$ 的积分，故为零。

    **结论**：$\int_{\partial D}f\,dz=0$，移项即得第二式。$\square$

!!! abstract "推论 2.1（同伦不变性）"
    设 $D$ 是域，$f\in H(D)$。若两条可求长曲线 $\gamma_0,\gamma_1$ 有相同起点和终点，且在 $D$ 中同伦（保持端点固定，并可通过逐段光滑的曲线族实现），则 $\int_{\gamma_0}f\,dz=\int_{\gamma_1}f\,dz$。特别地，若闭曲线在 $D$ 中可收缩为一点，则其积分为零。

??? note "证明"
    **要证**：同伦保持积分；可收缩闭曲线的积分为零。

    **已知**：定理 2.1；$f\in H(D)$；同伦 $H:[0,1]^2\to D$ 保持端点。

    **第一步**：由 $H$ 的一致连续性与 $D$ 的开性，把正方形细分为小矩形，使每个小矩形的像落在 $D$ 内一个小圆盘中；由定理 2.1，每个小矩形边界的像积分为零。相加后内部边抵消，剩下 $\gamma_0$ 与 $-\gamma_1$ 的积分差。

    **第二步**：故 $\int_{\gamma_0}f\,dz=\int_{\gamma_1}f\,dz$；闭曲线可收缩时取常值 $\gamma_1$，即得积分为零。

    **结论**：同伦不变性成立。$\square$

!!! abstract "定理 2.3（原函数存在定理）"
    设 $D$ 是单连通域，$f\in H(D)$，取定 $z_0\in D$。则 $F(z)=\int_{z_0}^{z}f(\zeta)\,d\zeta$ 与连接 $z_0,z$ 的路径无关，$F\in H(D)$，且 $F'(z)=f(z)$ 在 $D$ 上成立。

??? note "证明"
    **要证**：$F$ 单值、全纯且 $F'=f$。

    **已知**：$D$ 单连通，$f\in H(D)$；定理 2.1。

    **第一步**：两条从 $z_0$ 到 $z$ 的路径反向拼接成闭曲线，由定理 2.1 积分相等，故 $F$ 单值。

    **第二步**：对 $a\in D$ 与靠近 $a$ 的 $z$，取从 $z_0$ 到 $a$ 的路径再接线段 $[a,z]$，则 $F(z)-F(a)=\int_{[a,z]}f(\zeta)\,d\zeta$。由 $f$ 在 $a$ 处连续，$\left|\frac{F(z)-F(a)}{z-a}-f(a)\right|\le\frac{1}{|z-a|}\int_{[a,z]}|f(\zeta)-f(a)|\,|d\zeta|<\varepsilon$，故 $F'(a)=f(a)$；$a$ 任意，$F\in H(D)$ 且 $F'=f$。

    **结论**：$F$ 是 $f$ 的一个原函数。$\square$

单连通域上 $\int_{z_0}^{z}f(\zeta)\,d\zeta=\Phi(z)-\Phi(z_0)$（$\Phi'=f$）。而 $1/z$ 在 $\mathbb C\setminus\{0\}$ 上无原函数，因为 $\int_{|z|=1}dz/z=2\pi\mathrm i\ne0$。

## 3. Cauchy 积分公式

Cauchy–Goursat 定理还没有给出函数值的显式表达；下面的公式把区域内一点的函数值用边界积分表示出来，是全纯函数理论的核心表示公式。

!!! abstract "定理 3.1（Cauchy 积分公式）"
    设 $D$ 是由可求长简单闭曲线 $\gamma$ 围成的域，$f\in H(D)\cap C(\overline D)$。则对任意 $z\in D$，

    $$f(z)=\frac{1}{2\pi\mathrm i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta,$$

    其中 $\gamma$ 取正向。

??? note "证明"
    **要证**：上式对 $z\in D$ 成立。

    **已知**：$f\in H(D)\cap C(\overline D)$；定理 2.2；基本积分 $\int_{|\zeta-z|=r}\frac{d\zeta}{\zeta-z}=2\pi\mathrm i$。

    **第一步**：取 $0<r<\min_{\zeta\in\gamma}|z-\zeta|$。对 $g(\zeta)=f(\zeta)/(\zeta-z)$ 在 $\gamma$ 与圆周 $|\zeta-z|=r$ 围成的二连通域上用定理 2.2，得 $\int_\gamma g\,d\zeta=\int_{|\zeta-z|=r}g\,d\zeta$（逆时针）。

    **第二步**：由基本积分，左端与 $f(z)$ 之差等于 $\frac{1}{2\pi\mathrm i}\int_{|\zeta-z|=r}\frac{f(\zeta)-f(z)}{\zeta-z}\,d\zeta$；当 $r$ 充分小时分子模小于 $\varepsilon$，由长大不等式知其模小于 $\varepsilon$。

    **结论**：令 $\varepsilon\to0$ 即得公式。$\square$

逐次求导即得任意阶导数。

!!! abstract "定理 3.2（Cauchy 导数公式）"
    设 $D$ 是域，$f\in H(D)$。则 $f$ 在 $D$ 内有任意阶导数；若进一步 $D$ 由可求长简单闭曲线 $\gamma$ 围成且 $f\in C(\overline D)$，则对 $z\in D$ 和 $n=1,2,\dots$ 有

    $$f^{(n)}(z)=\frac{n!}{2\pi\mathrm i}\int_\gamma\frac{f(\zeta)}{(\zeta-z)^{n+1}}\,d\zeta.$$

??? note "证明"
    **要证**：$f$ 任意阶可导，且公式成立。

    **已知**：定理 3.1；取 $r>0$ 使 $\overline{B(z,r)}\subset D$。

    **第一步**：对 $w\in B(z,r)$，由定理 3.1 应用于圆周 $|\zeta-z|=r$，得 $f(w)=\frac{1}{2\pi\mathrm i}\int_{|\zeta-z|=r}\frac{f(\zeta)}{\zeta-w}\,d\zeta$。

    **第二步**：设对 $n$ 已有 $f^{(n)}(w)=\frac{n!}{2\pi\mathrm i}\int_{|\zeta-z|=r}\frac{f(\zeta)}{(\zeta-w)^{n+1}}\,d\zeta$（$w\in B(z,r/2)$）。当 $|h|$ 小时，圆周上 $|\zeta-w|\ge r/2$，被积函数的差商一致收敛到 $(n+1)f(\zeta)/(\zeta-w)^{n+2}$，故得 $f^{(n+1)}$ 的公式。最后由定理 2.2 把圆周积分换为 $\gamma$。

    **结论**：$f$ 有任意阶导数，公式成立。$\square$

## 4. 重要推论

对边界积分作估计即可控制各阶导数，进而得到一系列定性结论。

!!! abstract "定理 4.1（Cauchy 不等式）"
    设 $f$ 在 $B(a,R)$ 内全纯，$M_r=\max_{|z-a|=r}|f(z)|$（$0<r<R$）。则 $|f^{(n)}(a)|\le n!M_r/r^n$（$n=1,2,\dots$）；若 $|f(z)|\le M$ 对一切 $z\in B(a,R)$ 成立，则 $|f^{(n)}(a)|\le n!M/R^n$。

??? note "证明"
    **要证**：上述两个估计。

    **已知**：$f\in H(B(a,R))$；定理 3.2。

    **第一步**：在圆周 $|z-a|=r$ 上用定理 3.2 得 $f^{(n)}(a)=\frac{n!}{2\pi\mathrm i}\int_{|z-a|=r}\frac{f(z)}{(z-a)^{n+1}}\,dz$。

    **第二步**：由长大不等式，$|f^{(n)}(a)|\le\frac{n!}{2\pi}\frac{M_r}{r^{n+1}}2\pi r=\frac{n!M_r}{r^n}$；若 $|f|\le M$，令 $r\to R$ 得第二式。

    **结论**：两个估计成立。$\square$

!!! abstract "定理 4.2（Liouville 定理）"
    设 $f\in H(\mathbb C)$ 且有界，即存在 $M>0$ 使 $|f(z)|\le M$（$z\in\mathbb C$）。则 $f$ 为常数。

??? note "证明"
    **要证**：有界整函数为常数。

    **已知**：定理 4.1。

    **第一步**：任取 $a$，对任意 $R>0$ 用定理 4.1 的 $n=1$ 情形得 $|f'(a)|\le M/R$。

    **第二步**：令 $R\to\infty$ 得 $f'(a)=0$；由 $a$ 任意及 $\mathbb C$ 连通，$f$ 为常数。

    **结论**：成立。$\square$

!!! abstract "定理 4.3（代数学基本定理）"
    任一非常数复系数多项式 $P(z)=a_0z^n+a_1z^{n-1}+\cdots+a_n$（$a_0\ne0$，$n\ge1$）在 $\mathbb C$ 中至少有一个零点。

??? note "证明"
    **要证**：$P$ 有零点。

    **已知**：$P$ 非常数；定理 4.2。

    **第一步**：若 $P$ 无零点，则 $1/P$ 是整函数；由 $|P(z)|\to\infty$ 知 $|1/P(z)|\le1$ 于 $|z|>R$，又 $1/P$ 在闭圆盘 $|z|\le R$ 上有界，故 $1/P$ 有界。

    **第二步**：由定理 4.2，$1/P$ 为常数，于是 $P$ 为常数，矛盾。

    **结论**：$P$ 必有零点。$\square$

!!! abstract "定理 4.4（Morera 定理）"
    设 $f$ 是域 $D$ 上的连续函数。若对 $D$ 中任一可求长闭曲线 $\gamma$ 都有 $\int_\gamma f(z)\,dz=0$，则 $f\in H(D)$。

??? note "证明"
    **要证**：$f\in H(D)$。

    **已知**：定理 3.2。

    **第一步**：固定 $z_0\in D$，令 $F(z)=\int_{z_0}^{z}f(\zeta)\,d\zeta$。两条路径拼成闭曲线，故积分与路径无关；同定理 2.3 第二步，由 $f$ 的连续性得 $F'(z)=f(z)$，故 $F\in H(D)$。

    **第二步**：由定理 3.2，$F'$ 全纯；而 $F'=f$，故 $f\in H(D)$。

    **结论**：Morera 定理成立。$\square$

## 5. 非齐次 Cauchy 公式与 ∂̄ 问题

Cauchy 积分公式只适用于全纯函数。若只假设 $f$ 有一阶连续偏导数，需要在积分表示中加入一项来度量 $\partial f/\partial\bar z$；即非齐次 Cauchy 积分公式（Pompeiu 公式），它也是求解一维 $\bar\partial$ 方程的公式。

对 $f\in C^1(D)$ 记 $\frac{\partial f}{\partial\bar z}=\frac12(\partial_x+\mathrm i\partial_y)f$；由 Cauchy–Riemann 方程，$f$ 全纯当且仅当 $\partial f/\partial\bar z=0$。

!!! abstract "事实 5.1（复 Green 公式）"
    设 $D$ 由有限条可求长简单闭曲线围成，边界取正向，$f=u+\mathrm i v\in C^1(\overline D)$。则

    $$\int_{\partial D}f(z)\,dz=2\mathrm i\int_D\frac{\partial f}{\partial\bar z}(z)\,dA(z),$$

    其中 $dA$ 是面积元。这里直接引用实 Green 公式：把 $f\,dz$ 按实部与虚部展开即得。

!!! abstract "定理 5.1（非齐次 Cauchy 积分公式）"
    设 $D$ 由可求长简单闭曲线 $\gamma$ 围成，$f\in C^1(\overline D)$。则对任意 $z\in D$，

    $$f(z)=\frac{1}{2\pi\mathrm i}\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta-\frac{1}{\pi}\int_D\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta).$$

    若 $f$ 全纯，则第二项消失，公式退化为定理 3.1 的 Cauchy 积分公式，故名非齐次 Cauchy 积分公式（也称 Pompeiu 公式）。

??? note "证明"
    **要证**：上述表示式成立。

    **已知**：$f\in C^1(\overline D)$，$z\in D$；事实 5.1。

    **第一步**：取 $\varepsilon>0$ 使 $\overline{B(z,\varepsilon)}\subset D$，令 $D_\varepsilon=D\setminus\overline{B(z,\varepsilon)}$。对 $g(\zeta)=f(\zeta)/(\zeta-z)$ 在 $D_\varepsilon$ 上用事实 5.1（边界为 $\gamma$ 与顺时针的圆周 $|\zeta-z|=\varepsilon$），得

    $$\int_\gamma\frac{f(\zeta)}{\zeta-z}\,d\zeta-\int_{|\zeta-z|=\varepsilon}\frac{f(\zeta)}{\zeta-z}\,d\zeta=2\mathrm i\int_{D_\varepsilon}\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta).$$

    **第二步**：令 $\varepsilon\to0$。小圆周积分趋于 $2\pi\mathrm i f(z)$（由 $f$ 在 $z$ 处连续与基本积分），且 $\int_{B(z,\varepsilon)}\frac{dA(\zeta)}{|\zeta-z|}=2\pi\varepsilon\to0$，故右端积分趋于 $\int_D\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta)$。

    **结论**：整理即得公式。$\square$

!!! abstract "定理 5.2（一维 ∂̄ 问题的解）"
    设 $D$ 是域，$f\in C^1(D)$ 且在 $D$ 中有紧支集（或可延拓为 $\mathbb C$ 上紧支集的 $C^1$ 函数）。令

    $$u(z)=\frac{1}{\pi}\int_D\frac{f(\zeta)}{z-\zeta}\,dA(\zeta).$$

    则 $u\in C^1(\mathbb C)$ 且在 $D$ 上 $\partial u/\partial\bar z=f$。对一般的 $f\in C^1(D)$，可在相对紧子域中用截断化为上述情形；两解之差属于 $H(D)$。

??? note "证明"
    **要证**：$u\in C^1(\mathbb C)$ 且 $\partial u/\partial\bar z=f$。

    **已知**：$f$ 紧支于 $D$；定理 5.1。

    **第一步**：记 $Cf(z)=-\frac1\pi\int_{\mathbb C}\frac{f(\zeta)}{\zeta-z}\,dA(\zeta)$，则 $u=Cf$。对 $C_\varepsilon f(z)=-\frac1\pi\int_{|\zeta-z|>\varepsilon}\frac{f(\zeta)}{\zeta-z}\,dA(\zeta)$ 换元 $\zeta=z+w$ 后在积分号下求 $\partial/\partial\bar z$，得

    $$\frac{\partial}{\partial\bar z}C_\varepsilon f(z)=-\frac1\pi\int_{|\zeta-z|>\varepsilon}\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta).$$

    由 $\int_{|\zeta-z|<\varepsilon}|\zeta-z|^{-1}dA=2\pi\varepsilon\to0$，令 $\varepsilon\to0$ 得右端的全积分。

    **第二步**：对紧支集的 $f$，在大圆盘上用定理 5.1，边界项为零，得 $f(z)=-\frac1\pi\int_{\mathbb C}\frac{1}{\zeta-z}\frac{\partial f}{\partial\bar\zeta}(\zeta)\,dA(\zeta)$，故 $\partial u/\partial\bar z=f$。由标准奇异积分估计，$u\in C^1(\mathbb C)$。

    **结论**：$u$ 满足要求；两解之差属于 $H(D)$。$\square$

## 6. Runge 逼近定理

用网格把紧集附近的区域切成方块后，Cauchy 积分公式把 $f$ 写成远离 $K$ 的线段上的积分；用 Riemann 和代替得有理逼近，补集连通时再把奇点推到无穷远得多项式逼近。

!!! abstract "定理 6.1（Runge 逼近定理）"
    设 $K\subset\mathbb C$ 为紧集，$\Omega$ 为包含 $K$ 的开集，$f\in H(\Omega)$。则对任意 $\varepsilon>0$，存在奇点全在 $\mathbb C\setminus K$ 中的有理函数 $R$，使

    $$\sup_{z\in K}|f(z)-R(z)|<\varepsilon.$$

    若 $\mathbb C\setminus K$ 连通，则 $R$ 可取为多项式。

??? note "证明"
    **要证**：上述有理逼近与多项式逼近。

    **已知**：定理 3.1。

    **第一步**（网格分解）：取 $d>0$ 使每个与 $K$ 相交的边长 $d$ 的闭方块含于 $\Omega$，并作边长 $d$ 的方格剖分；设 $Q_1,\dots,Q_M$ 是所有与 $K$ 相交的闭方块，$U=\bigcup_m Q_m$，则 $K\subset U^\circ\subset U\subset\Omega$。对 $U$ 用 Cauchy 积分公式并抵消内部边，得

    $$f(z)=\sum_{n=1}^N\frac{1}{2\pi\mathrm i}\int_{\gamma_n}\frac{f(\zeta)}{\zeta-z}\,d\zeta\qquad(z\in K),$$

    其中 $\gamma_n$ 是未被抵消的边，与 $K$ 有正距离。

    **第二步**（有理逼近）：把积分用 Riemann 和逼近，取 $R(z)=\sum_{n=1}^N\frac{1}{2\pi\mathrm i}\sum_j\frac{f(\zeta_{n,j})\Delta\zeta_{n,j}}{\zeta_{n,j}-z}$。因 $\gamma_n$ 与 $K$ 有正距离且 $f(\zeta)/(\zeta-z)$ 在 $\gamma_n\times K$ 上一致连续，分割足够细时 $\sup_K|f-R|<\varepsilon$；$R$ 的极点全在 $\gamma_n\subset\mathbb C\setminus K$。

    **第三步**（化为多项式）：若 $\mathbb C\setminus K$ 连通，对单个极点 $a\notin K$ 取 $\mathbb C\setminus K$ 中通向无穷远的点列 $a=a_0,\dots,a_M$，使 $|a_M|>2\max_{z\in K}|z|$ 且相邻点足够接近。由 $\frac{1}{z-a_{j-1}}=\frac{1}{z-a_j}\bigl(1+\frac{a_{j-1}-a_j}{z-a_j}\bigr)^{-1}$ 在 $K$ 上几何展开，可逐次用仅以 $a_j$ 为极点的有理函数逼近，把极点推到 $a_M$；再按 $z/a_M$ 展开 $1/(z-a_M)$，即得多项式逼近。对每个极点同样处理。

    **结论**：Runge 逼近定理成立。$\square$

## 例题

!!! example "例 7.1"
    计算 $\int_{|z|=2}\frac{\mathrm e^z}{z^2}\,dz$。

??? note "解答"
    在 $|z|<2$ 内被积函数只有奇点 $z=0$；取 $f(z)=\mathrm e^z$，由定理 3.2，

    $$\int_{|z|=2}\frac{\mathrm e^z}{z^2}\,dz=\frac{2\pi\mathrm i}{1!}f'(0)=2\pi\mathrm i.$$

!!! example "例 7.2"
    设整函数 $f$ 满足 $|f(z)|\le C(1+|z|)^\alpha$，其中 $C>0$，$0\le\alpha<1$。证明 $f$ 为常数。

??? note "解答"
    任取 $a\in\mathbb C$。由定理 4.1 的 $n=1$ 情形，

    $$|f'(a)|\le\frac1R\max_{|z-a|=R}|f(z)|\le\frac{C(1+|a|+R)^\alpha}{R}.$$

    由于 $\alpha<1$，右边当 $R\to\infty$ 时趋于 $0$，故 $f'(a)=0$。由 $a$ 任意，$f$ 为常数。

!!! example "例 7.3"
    在单位圆盘 $D=\{|z|<1\}$ 上取 $f(z)=|z|^2$，用定理 5.1 验证 $z=0$ 处的公式。

??? note "解答"
    由 $\partial f/\partial\bar z=z$，定理 5.1 给出

    $$f(0)=\frac{1}{2\pi\mathrm i}\int_{|z|=1}\frac{|z|^2}{z}\,dz-\frac1\pi\int_{|z|<1}\frac{z}{z}\,dA.$$

    第一项为 $\frac{1}{2\pi\mathrm i}\int_{|z|=1}\frac{dz}{z}=1$，第二项为 $-\frac1\pi\cdot\pi=-1$；两项之和为 $0=|0|^2$。

## 习题

1. 计算 $\int_{|z|=2}\frac{dz}{(z-1)(z+3)}$。
2. 证明：若整函数 $f$ 满足 $\lim_{z\to\infty}\frac{f(z)}{z}=0$，则 $f$ 为常数。
3. 证明 $1/z$ 在 $\mathbb C\setminus\{0\}$ 上不存在原函数。

??? note "习题答案"
    **1.** 取 $g(z)=1/(z+3)$，它在 $|z|\le2$ 上全纯，由定理 3.1，

    $$\int_{|z|=2}\frac{dz}{(z-1)(z+3)}=2\pi\mathrm i\,g(1)=2\pi\mathrm i\cdot\frac14=\frac{\pi\mathrm i}{2}.$$

    **2.** 任取 $a\in\mathbb C$。对任意 $\varepsilon>0$，当 $|z|$ 足够大时 $|f(z)|\le\varepsilon|z|$。取充分大的 $R$，在 $|z-a|=R$ 上 $|z|\le R+|a|\le2R$，故 $|f(z)|\le2\varepsilon R$；由定理 4.1，$|f'(a)|\le2\varepsilon$，故 $f'(a)=0$，$f$ 为常数。

    **3.** 若存在 $F\in H(\mathbb C\setminus\{0\})$ 使 $F'=1/z$，则对单位圆周由链式法则与闭路端点抵消有 $\int_{|z|=1}\frac{dz}{z}=\int_{|z|=1}F'(z)\,dz=0$；但左端等于 $2\pi\mathrm i$，矛盾。

## 相关页面

- 先修：[全纯函数与 Cauchy–Riemann 方程](holomorphic.md)、[复数与复变函数](complex-numbers.md)
- 后续：[Taylor 展开、辐角原理与最大模](taylor.md)、[Laurent 展开与残数定理](laurent-residue.md)、[调和函数与多复变](harmonic.md)、[共形映射与 Riemann 映射定理](conformal.md)
- 对照：[复积分与 Cauchy 定理](../math-physics/integration.md)、[解析函数](../math-physics/analytic.md)、[留数及其应用](../math-physics/residue.md)
- 返回：[复变函数目录](index.md)

</details>

---

### 5. 常微分方程｜一阶方程

- **页面**：[一阶方程](../docs/math/ode/ode-first-order.md)
- **审阅结论**：**小修**
- **选页理由**：选分类求解页，按“能否手算”组织可分离、线性、恰当、自治与数值方法五节。
- **篇幅**：10,481 → 9,432 字符（重写后为原页的 90.0%）
- **清晰**：每类方程都有判定条件、解的公式与必要证明，五节分类逻辑贯穿全页。
- **简洁**：10,481 → 9,432 字符（90.0%），3 例 3 题，删去重复推理，适合入门。
- **合理**：结构符合模板；只是微分元沿用 `dx`、`dy`，与模板“微分 d 用正体”的约定不一致，数值节还可把收敛前提写全。
- **建议**：
  1. 统一把 `dx/dy` 的 d 改为正体 `\mathrm{d}`（含推导与例题），与全站数学排版口径一致。
  2. §5 在给出 Euler 局部/全局误差时补一句全局收敛所需的 $f$ 对 $y$ 的 Lipschitz 条件；数值不稳定例题已足够说明风险。

<details>
<summary>展开重写后的完整页面（239 行，9,432 字符）</summary>

# 一阶方程

一阶方程只含 $y$ 与 $y'$，却是冷却、混合、人口、电路等模型最先写出的式子。本页按「能不能手算」把它分成五类：可分离、线性、恰当、自治，以及无闭式解时的 Euler 与改进 Euler。每类给出判定条件、解的结构或长期行为；分类决定方法与解的存在区间。

!!! tip "前置与后续"
    前置：[一元函数积分学](../calculus/single-variable-integral.md) 的换元积分与[多元函数微分学](../calculus/multivariable-differential.md) 的全微分。后续：[高阶线性方程](ode-higher-order.md) 把线性方程推广到二阶以上；数值方法见[常微分方程数值解](../numerical-analysis/ode.md)；本区目录是[常微分方程](index.md)。

## 1. 可分离方程

若右端能写成两个单变量函数之积，方程就化为「两边各积各的」。这是只需积分就能求解的一类，也是后面隐式解法的原型。

!!! abstract "定义 1.1（可分离方程）"
    设 $f$ 在区间 $I$ 上连续，$g$ 在区间 $J$ 上连续。若方程能写成

    $$y'=f(x)g(y),$$

    则称它为**可分离方程**（separable equation）；满足 $g(y_0)=0$ 的 $y_0$ 给出常数解 $y\equiv y_0$。

除以 $g(y)$ 会漏掉常数解；下面只讨论 $g(y_0)\ne0$ 的初值问题。

!!! abstract "命题 1.1（分离变量法）"
    设 $f$ 在 $I$ 上连续、$g$ 在含 $y_0$ 的区间 $J$ 上连续，且 $g(y_0)\ne0$。若 $\varphi$ 是该方程在 $x_0$ 附近满足 $\varphi(x_0)=y_0$ 的解，则

    $$\int_{y_0}^{\varphi(x)}\frac{du}{g(u)}=\int_{x_0}^{x}f(s)\,ds .$$

??? note "证明"
    **要证**：上式在 $x_0$ 的某邻域内对解 $\varphi$ 恒成立。

    **已知**：$g(y_0)\ne0$，故 $g(\varphi(x))$ 在 $x_0$ 附近不为零；$1/g$ 连续，记 $G(y)=\int_{y_0}^{y}du/g(u)$；又 $F(x)=\int_{x_0}^{x}f(s)\,ds$，有 $G'=1/g$、$F'=f$、$F(x_0)=0$。

    **第一步（求导）**：由链式法则与 $\varphi'=f(x)g(\varphi(x))$，

    $$\frac{\mathrm{d}}{\mathrm{d}x}G(\varphi(x))=\frac{\varphi'(x)}{g(\varphi(x))}=f(x),$$

    除法合法，因为 $g(\varphi(x))\ne0$。

    **第二步（定常数）**：上式说明 $G(\varphi(x))-F(x)$ 的导数为零，故它在连通区间上为常数；在 $x=x_0$ 处 $G(\varphi(x_0))=G(y_0)=0=F(x_0)$，故该常数为零。

    **第三步（展开）**：$G(\varphi(x))=F(x)$，按定义即得所证等式。

    **结论**：隐式关系是解的必要形式；又 $G'(y_0)\ne0$，隐函数定理在 $y_0$ 附近给出局部解。$\square$

例如 $y'=xy/(y^2+1)$ 分离得 $y^2/2+\ln|y|=x^2/2+C$，隐式关系就是答案。

## 2. 线性方程与积分因子

线性方程的左端是 $y$ 与 $y'$ 的一次组合，可以凑成一个乘积的导数。

!!! abstract "定义 2.1（一阶线性方程与积分因子）"
    若方程可写成

    $$y'+p(x)y=f(x),$$

    其中 $p,f$ 是区间 $I$ 上的给定函数，则称它为**一阶线性方程**（first-order linear equation）；$f\equiv0$ 时称**齐次**（homogeneous），否则称**非齐次**。函数

    $$\mu(x)=\mathrm{e}^{\int p(x)\,dx}$$

    称为**积分因子**（integrating factor），其中原函数任取。

!!! abstract "定理 2.1（积分因子法）"
    设 $p,f$ 在区间 $I$ 上连续，则 $y'+p(x)y=f(x)$ 在 $I$ 上的通解为

    $$y=\mathrm{e}^{-\int p(x)\,dx}\left(\int \mathrm{e}^{\int p(x)\,dx}f(x)\,dx+C\right),$$

    其中 $C$ 为任意常数。

??? note "证明"
    **要证**：上式恰给出方程在 $I$ 上的全部解。

    **已知**：$\mu=\mathrm{e}^{\int p\,dx}$ 可导且 $\mu'=\mu p$；$\mu>0$；$p,f$ 连续保证 $\mu f$ 有原函数。

    **第一步（化为乘积的导数）**：方程两边乘 $\mu$，得 $\mu y'+\mu p y=\mu f$，即 $(\mu y)'=\mu f$。

    **第二步（积分）**：$\mu f$ 连续，故 $\mu y=\int\mu f\,dx+C$。

    **第三步（反解并验证）**：除以 $\mu>0$ 得 $y=\mu^{-1}\left(\int\mu f\,dx+C\right)$；对任意 $C$，该式定义的 $y$ 满足 $(\mu y)'=\mu f$，故是解；反之，任一解 $y$ 也满足此式，积分后落在同一形式中。

    **结论**：一阶线性方程的通解总能显式写出，且只含一个任意常数。$\square$

## 3. 恰当方程

把方程写成 $M\,dx+N\,dy=0$ 后，若 $(M,N)$ 是势函数的梯度，方程就等价于「势函数为常数」，解是等位线。

!!! abstract "定义 3.1（恰当方程与势函数）"
    设 $D$ 是区域。若存在可微函数 $F(x,y)$ 使

    $$F_x(x,y)=M(x,y),\qquad F_y(x,y)=N(x,y)$$

    在 $D$ 上成立，则称 $M\,dx+N\,dy=0$ 在 $D$ 上是**恰当方程**（exact equation），$F$ 称为**势函数**（potential function）。此时 $M\,dx+N\,dy=\mathrm{d}F$，而 $F(x,y)=C$ 给出隐式解。

!!! abstract "定理 3.1（恰当性的判定）"
    设 $M,N$ 在矩形区域 $D$ 上连续可微。则 $M\,dx+N\,dy=0$ 在 $D$ 上是恰当方程，当且仅当

    $$M_y(x,y)=N_x(x,y)$$

    对一切 $(x,y)\in D$ 成立。

??? note "证明"
    **要证**：存在 $F$ 使 $F_x=M$、$F_y=N$ 当且仅当 $M_y=N_x$ 在 $D$ 上恒成立。

    **已知**：$M,N$ 连续可微；$D$ 是矩形，故 $(x_0,y_0)$ 与 $(x,y)$ 间的折线留在 $D$ 内；微积分基本定理。

    **第一步（必要性）**：若 $F_x=M$、$F_y=N$，则 $M,N$ 连续可微说明 $F\in C^2(D)$，由混合偏导相等得 $M_y=F_{xy}=F_{yx}=N_x$。

    **第二步（充分性，构造势函数）**：取 $(x_0,y_0)\in D$，对 $(x,y)\in D$ 定义

    $$F(x,y)=\int_{x_0}^{x}M(s,y_0)\,ds+\int_{y_0}^{y}N(x,t)\,dt .$$

    **第三步（验证偏导）**：对 $y$ 求偏导，第一项为零，第二项由微积分基本定理得 $F_y=N(x,y)$。对 $x$ 求偏导得

    $$F_x=M(x,y_0)+\int_{y_0}^{y}N_x(x,t)\,dt=M(x,y_0)+\int_{y_0}^{y}M_y(x,t)\,dt=M(x,y),$$

    依次用了 $N_x=M_y$ 与微积分基本定理。

    **结论**：$M_y=N_x$ 是恰当性的充要条件；区域非单连通时，充分性只保证局部势函数。$\square$

「无洞」条件不能省：$-y\,dx/(x^2+y^2)+x\,dy/(x^2+y^2)=0$ 在挖去原点的平面上处处满足 $M_y=N_x$，但沿绕原点一周的闭曲线积分得 $2\pi\ne0$，故只有局部势函数 $\arctan(y/x)$。

## 4. 自治方程与相图

$x'=f(x)$ 的右端不显含 $t$，斜率只取决于当前位置：不解出 $x(t)$ 也能从 $f$ 的符号读出长期行为。

!!! abstract "定义 4.1（自治方程、临界点与稳定性）"
    形如 $x'=f(x)$、右端不显含 $t$ 的方程称为**自治方程**（autonomous equation）。满足 $f(x^*)=0$ 的 $x^*$ 称为**临界点**（critical point），常解 $x(t)\equiv x^*$ 称为**平衡解**（equilibrium solution）。若对任意 $\varepsilon>0$ 存在 $\delta>0$，使 $|x(0)-x^*|<\delta$ 的解对所有 $t\ge0$ 有定义且

    $$|x(t)-x^*|<\varepsilon,$$

    则称 $x^*$ **稳定**（stable）；若进一步 $x(t)\to x^*$，则称**渐近稳定**（asymptotically stable）。不是稳定的临界点称为**不稳定**（unstable）。

$\delta$ 只依赖 $\varepsilon$；一侧趋近、一侧远离的半稳定点按此定义属于不稳定。

!!! abstract "定理 4.1（符号判据）"
    设 $f$ 连续、$f(x^*)=0$。若存在 $\delta>0$ 使

    $$(x-x^*)f(x)<0\qquad(0<|x-x^*|<\delta),$$

    则 $x^*$ 渐近稳定，且初值在 $(x^*-\delta,x^*+\delta)$ 内的解单调趋于 $x^*$。若同一邻域内 $(x-x^*)f(x)>0$，则 $x^*$ 不稳定。

??? note "证明"
    **要证**：符号条件 $(x-x^*)f(x)<0$ 下解单调趋于 $x^*$；条件反号时 $x^*$ 不稳定。

    **已知**：$f$ 连续且 $f(x^*)=0$；由负号条件，$x>x^*$ 时 $f(x)<0$，$x<x^*$ 时 $f(x)>0$。

    **第一步（单调性）**：设 $0<x(0)-x^*<\delta$。在 $x>x^*$ 的范围内 $x'=f(x)<0$，故 $x(t)$ 严格递减，不会回升。

    **第二步（不离开 $x^*$）**：若 $x(t_1)=x^*$，则此后既不能向右离开（需 $x>x^*$ 处 $x'>0$），也不能向左离开（需 $x<x^*$ 处 $x'<0$），故 $x(t)\equiv x^*$；于是从右侧出发的解 $x(t)\in(x^*,x(0)]$。

    **第三步（极限只能是 $x^*$）**：单调有界的 $x(t)$ 收敛到某 $L\ge x^*$。若 $L>x^*$，由连续性 $f(L)<0$，充分大时 $x'\le-c<0$，于是 $x(t)\to-\infty$，与 $x(t)\ge x^*$ 矛盾。故 $L=x^*$；初值在左侧时论证对称。

    **第四步（不稳定情形）**：若 $(x-x^*)f(x)>0$，取 $x(0)>x^*$ 且 $x(0)-x^*<\delta$，则 $x'=f(x)>0$，解单调增加并达到 $x^*+\delta$；取 $\varepsilon=\delta$ 即无合格的 $\delta'$，故 $x^*$ 不稳定。

    **结论**：两侧箭头都指向临界点时渐近稳定，只要一侧背离就不稳定。$\square$

画**相图**（phase diagram）只需三步：画出 $x$ 轴、标出全部临界点、在相邻临界点之间按 $f$ 的符号画箭头（$f>0$ 向上，$f<0$ 向下）。以 logistic 方程 $x'=0.1x(5-x)$ 为例，临界点为 $0,5$；$0<x<5$ 时 $f>0$、其外 $f<0$，故 $5$ 渐近稳定、$0$ 不稳定，初值在 $(0,5)$ 内的解趋于 $5$。

## 5. 数值方法：Euler 与改进 Euler

大多数方程没有闭式解，只能从初值逐步推进：把切线延伸一小段，再在终点重算斜率。

对初值问题 $y'=f(x,y)$、$y(x_0)=y_0$，取步长 $h>0$、节点 $x_k=x_0+kh$，**Euler 方法**（Euler's method）按下式递推：

$$y_{k+1}=y_k+h f(x_k,y_k),\qquad k=0,1,2,\dots$$

其中 $y_k\approx y(x_k)$。Euler 是一阶方法：局部误差 $\mathcal{O}(h^2)$，全局误差 $\mathcal{O}(h)$。

先按 Euler 走到终点，在终点补一个斜率，再用两个斜率的平均走这一步，即得二阶的**改进 Euler 方法**（improved Euler method）：

$$k_1=f(x_k,y_k),\qquad k_2=f(x_k+h,\,y_k+h k_1),\qquad y_{k+1}=y_k+\frac{h}{2}(k_1+k_2).$$

!!! abstract "命题 5.1（改进 Euler 的局部截断误差）"
    设 $f$ 连续可微、真解 $y$ 三阶连续可微。记局部截断误差 $T_{k+1}=y(x_k+h)-y_{k+1}$，其中 $y_k=y(x_k)$。则 $T_{k+1}=\mathcal{O}(h^3)$，即改进 Euler 是二阶方法，步长减半时全局误差约降为 $1/4$。

??? note "推导"
    **目标**：证明 $T_{k+1}=y(x_k+h)-y_k-\frac{h}{2}(k_1+k_2)=\mathcal{O}(h^3)$。

    **已知**：$y'=f(x,y(x))$，沿解曲线 $y''=f_x+ff_y$ 且 $y'''$ 存在；$f$ 在 $(x_k,y_k)$ 附近可作 Taylor 展开。

    **第一步（真解展开）**：$y(x_k+h)=y_k+hf+\frac{h^2}{2}(f_x+ff_y)+\mathcal{O}(h^3)$，其中 $f,f_x,f_y$ 均在 $(x_k,y_k)$ 处取值。

    **第二步（$k_2$ 展开）**：$k_1=f$，而 $k_2=f(x_k+h,\,y_k+hf)=f+hf_x+hff_y+\mathcal{O}(h^2)$。

    **第三步（相减）**：于是

    $$y_k+\frac{h}{2}(k_1+k_2)=y_k+hf+\frac{h^2}{2}(f_x+ff_y)+\mathcal{O}(h^3),$$

    与第一步比较得 $T_{k+1}=\mathcal{O}(h^3)$。

    **结论**：改进 Euler 的局部截断误差为 $\mathcal{O}(h^3)$，累积到固定区间上给出全局误差 $\mathcal{O}(h^2)$，故步长减半时误差约变为 $1/4$。$\square$

步长还要匹配。以 $y'=-5y$ 为例，Euler 迭代为 $y_{k+1}=(1-5h)y_k$；当 $h>2/5$ 时 $|1-5h|>1$，数值解振荡增长，而真解 $\mathrm{e}^{-5x}$ 单调趋于零。这种「真解衰减、数值解爆炸」称为**数值不稳定**（numerical instability），步长门槛为 $|1+\lambda h|\le1$，$\lambda$ 是 $f_y$ 的界：$|\lambda|$ 越大，步长越小。

## 例题

!!! example "例 6.1（积分因子：初值问题）"
    求 $y'+2xy=\mathrm{e}^{x-x^2}$、$y(0)=-1$ 的解。

??? note "解答"
    **解**：$p=2x$，故积分因子为 $\mu=\mathrm{e}^{x^2}$。两边乘 $\mu$ 得 $(\mathrm{e}^{x^2}y)'=\mathrm{e}^{x^2}\cdot\mathrm{e}^{x-x^2}=\mathrm{e}^{x}$，积分得 $\mathrm{e}^{x^2}y=\mathrm{e}^{x}+C$，即 $y=\mathrm{e}^{x-x^2}+C\mathrm{e}^{-x^2}$。代入 $y(0)=1+C=-1$ 得 $C=-2$，故

    $$y=\mathrm{e}^{x-x^2}-2\mathrm{e}^{-x^2}.$$

    代回验证初值与方程，解正确。$\square$

!!! example "例 6.2（恰当方程：求势函数与解）"
    解 $(2x+y)+(x-1)y'=0$、$y(0)=1$。

??? note "解答"
    **解**：写成 $M\,dx+N\,dy=0$，得 $M=2x+y$、$N=x-1$，且 $M_y=1=N_x$，故方程恰当。由 $F_x=2x+y$ 对 $x$ 积分得 $F=x^2+xy+A(y)$；再由 $F_y=x+A'(y)=N=x-1$ 得 $A'(y)=-1$，即 $A(y)=-y$，故隐式解为

    $$x^2+xy-y=C .$$

    由 $y(0)=1$ 得 $C=-1$，解出 $y=(x^2+1)/(1-x)$。它在 $x=1$ 处无定义，故解只在 $x<1$ 上有效——隐式解的有效区间要单独检查。$\square$

!!! example "例 6.3（Euler 方法的数值不稳定）"
    取 $y'=-5y$、$y(0)=1$、$h=1$，写出前四步并与真解比较；再求保证数值解不增长的最大步长。

??? note "解答"
    **解**：真解为 $y=\mathrm{e}^{-5x}$，故 $y(4)=\mathrm{e}^{-20}\approx2.06\times10^{-9}$。Euler 迭代为 $y_{k+1}=y_k-5hy_k=(1-5)y_k=-4y_k$，于是 $y_1=-4$、$y_2=16$、$y_3=-64$、$y_4=256$：数值解以 $4^k$ 振荡增长，与真解完全相反。稳定性条件是 $|1-5h|\le1$，即 $0<h\le2/5$：$h=0.4$ 时 $y_k=(-1)^k$ 不衰减，只有 $h<0.4$ 时数值解才衰减。$\square$

## 习题

1. 解 $y'=(1+y^2)/(1+x^2)$、$y(0)=0$，并说明这个解为什么在 $\mathbb{R}$ 上整体存在。
2. 用积分因子解 $y'+3x^2y=6x^2$、$y(0)=1$。
3. 对 $x'=0.1x(5-x)$ 画相图，判断两个临界点的稳定性，求 $x(0)=1$ 与 $x(0)=7$ 时的 $\lim_{t\to\infty}x(t)$，并解释为什么 $x(0)<0$ 时解只存在有限时间。

??? note "习题答案"
    **1.** 分离变量得 $\arctan y=\arctan x+C$，由 $y(0)=0$ 得 $C=0$，故 $y=x$。直接代入验证 $y=x$ 在 $\mathbb{R}$ 上处处满足方程与初值；$\arctan x$ 不越过 $\pm\pi/2$，$y=\tan(\arctan x)$ 不会爆破。

    **2.** $p=3x^2$，$\mu=\mathrm{e}^{x^3}$，方程化为 $(\mathrm{e}^{x^3}y)'=6x^2\mathrm{e}^{x^3}$，积分得 $\mathrm{e}^{x^3}y=2\mathrm{e}^{x^3}+C$，即 $y=2+C\mathrm{e}^{-x^3}$；由 $y(0)=1$ 得 $C=-1$，故 $y=2-\mathrm{e}^{-x^3}$。

    **3.** $f(x)=0.1x(5-x)$ 在 $x=0,5$ 处为零；$x<0$ 时 $f<0$、$0<x<5$ 时 $f>0$、$x>5$ 时 $f<0$。故 $5$ 渐近稳定、$0$ 不稳定，相图上 $(0,5)$ 段箭头指向 $5$。$x(0)=1$ 时 $x(t)$ 递增趋于 $5$；$x(0)=7$ 时递减也趋于 $5$。$x(0)<0$ 时 $x$ 递减，且 $x'\approx-0.1x^2$ 使 $x$ 在有限时间内爆破到 $-\infty$。

## 相关页面

- [高阶线性方程](ode-higher-order.md)：线性方程升到二阶后需要特征方程与基本解组。
- [稳定性与相平面](ode-stability.md)：把符号判据推广到平面系统。
- [常微分方程](index.md)：本区目录与阅读顺序。
- [常微分方程数值解](../numerical-analysis/ode.md)：那里讨论 Euler 与改进 Euler 的收敛阶、绝对稳定域。
- [误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)：截断误差与舍入误差的分解，是数值解可信的前提。

</details>

---

### 6. 泛函分析｜Hilbert 空间

- **页面**：[Hilbert 空间](../docs/math/functional-analysis/hilbert.md)
- **审阅结论**：**通过**
- **选页理由**：选几何与表示页，5 节按内积、最佳逼近/投影、Riesz 表示、正交基/Parseval、伴随算子推进。
- **篇幅**：11,581 → 10,413 字符（重写后为原页的 89.9%）
- **清晰**：从有限维几何过渡到无穷维 Hilbert 空间的动机自然，证明与例子相互支撑，例 6.2 的 Parseval 失效反例尤其好。
- **简洁**：11,581 → 10,413 字符（89.9%），删去重复动机与冗余例子后更紧凑，3 例 3 题。
- **合理**：符合泛函分析模板的 5 节结构与证明要求；推论只给直接说明，不影响阅读。
- **建议**：
  1. 在定理 4.2 后加一句指向例 6.2：Parseval 等式只对完备正交规范集成立，不完备时失效；让读者在定理处就看到条件不可省。
  2. 若篇幅允许，可给 $L^2$ 与 $\ell^2$ 各一个具体内积例子，与定义 1.1 的抽象表述对照。

<details>
<summary>展开重写后的完整页面（273 行，10,413 字符）</summary>

# Hilbert 空间

有限维中，内积给出长度与角度，正交投影把向量分成子空间分量与垂直分量，正交基把向量写成坐标。无穷维中这套几何仍然成立，但最佳逼近元的存在依赖完备性，正交展开变成需要收敛性的级数。本页依次建立内积与正交几何、最佳逼近、Riesz 表示，最后刻画正交基并以伴随算子收束。

!!! tip "前置与后续"
    前置：[度量空间与完备化](metric-complete.md) 的完备性与列紧性，[赋范线性空间与 Banach 空间](banach-spaces.md) 的范数与完备性，[内积空间与谱定理](../linear-algebra/axler-inner-product.md) 的有限维正交投影。后续：[共轭空间、弱收敛与自反空间](weak-convergence.md) 从 Riesz 表示推出自反性，[紧算子与谱](spectral.md) 展开自伴紧算子的谱理论。

## 1. 内积、范数与 Cauchy–Schwarz 不等式

内积把长度与夹角一起编码：$(x,x)$ 给长度的平方，$(x,y)=0$ 给垂直；约定第一变元线性、第二变元共轭线性。

!!! abstract "定义 1.1（内积空间）"
    设 $X$ 是 $\mathbb{K}$ 上的线性空间，其中 $\mathbb{K}=\mathbb{R}$ 或 $\mathbb{C}$。二元函数 $(\cdot,\cdot):X\times X\to\mathbb{K}$ 称为**内积**，若对 $x,y,z\in X$、$\alpha,\beta\in\mathbb{K}$ 有

    (i) $(x,\alpha y+\beta z)=\bar\alpha(x,y)+\bar\beta(x,z)$；

    (ii) $(x,y)=\overline{(y,x)}$；

    (iii) $(x,x)\ge0$，且 $(x,x)=0$ 当且仅当 $x=0$。

    称 $(X,(\cdot,\cdot))$ 为**内积空间**；由 $\|x\|=(x,x)^{1/2}$ 定义的 $\|\cdot\|$ 是范数。若在此范数下完备，称 $X$ 为 **Hilbert 空间**。

以下总设 $X$ 是 $\mathbb{K}$ 上的 Hilbert 空间；典型例子是 $L^2(\Omega,\mu)$ 与 $\ell^2$，内积分别为 $\int u\bar v\,d\mu$ 与 $\sum_k x_k\bar y_k$。

!!! abstract "命题 1.1（Cauchy–Schwarz 不等式）"
    对内积空间中的 $x,y$，有 $|(x,y)|\le\|x\|\,\|y\|$，等号成立当且仅当 $x,y$ 线性相关。

??? note "证明"
    **要证**：$|(x,y)|\le\|x\|\,\|y\|$，并刻画等号。

    **已知**：内积公理；$\|x\|^2=(x,x)$。

    **第一步（二次式非负）**：设 $y\ne0$。对 $t\in\mathbb{R}$，由正定性

    $$0\le(x+ty,x+ty)=\|x\|^2+2t\operatorname{Re}(x,y)+t^2\|y\|^2.$$

    这是 $t$ 的非负二次式，判别式 $\le0$，即 $\operatorname{Re}(x,y)^2\le\|x\|^2\|y\|^2$。

    **第二步（复情形）**：取 $\theta$ 使 $e^{-i\theta}(x,y)=|(x,y)|$，把第一步用于 $x$ 与 $e^{i\theta}y$，得 $|(x,y)|\le\|x\|\|y\|$。

    **第三步（等号）**：等号成立即二次式有实根 $t_0$，故 $x+t_0y=0$；反向由 $x=\lambda y$ 直接计算。$\square$

内积范数还满足**平行四边形等式**

$$\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2.$$

$\mathbb{R}^2$ 的 $\ell^\infty$ 范数不满足它，故非内积范数；反之亦然（极化恒等式）。

## 2. 正交、最佳逼近与正交投影

有了角度，可把一点「垂直地」投到集合上。有限维中是初等几何；无穷维中则靠完备性使极小化序列收敛。

!!! abstract "定义 2.1（正交与正交补）"
    若 $(x,y)=0$，称 $x,y$ **正交**，记 $x\perp y$；若 $x$ 与 $M$ 中每个元正交，记 $x\perp M$，并称 $M^\perp=\{x:x\perp M\}$ 为 $M$ 的**正交补**。$M^\perp$ 是闭线性子空间。

!!! abstract "定理 2.1（闭凸集上的最小范数元）"
    设 $C$ 是 Hilbert 空间 $X$ 中的非空闭凸集，则存在唯一的 $x_0\in C$ 使 $\|x_0\|=\inf_{z\in C}\|z\|$。

??? note "证明"
    **要证**：极小化序列收敛，极限取到最小范数且唯一。

    **已知**：$C$ 非空闭凸；平行四边形等式。

    **第一步（极小化序列）**：令 $d=\inf_{z\in C}\|z\|$，取 $x_n\in C$ 使 $\|x_n\|\to d$。

    **第二步（基本列）**：由 $\frac{x_m+x_n}{2}\in C$ 与平行四边形等式，

    $$\|x_m-x_n\|^2=2\|x_m\|^2+2\|x_n\|^2-4\left\|\frac{x_m+x_n}{2}\right\|^2\le2\|x_m\|^2+2\|x_n\|^2-4d^2\to0.$$

    **第三步（极限与唯一）**：由完备性、闭性与范数连续性得 $x_n\to x_0\in C$、$\|x_0\|=d$。若另有 $x_0'$ 取到 $d$，同一估计给出 $\|x_0-x_0'\|^2\le4d^2-4d^2=0$。$\square$

!!! abstract "推论 2.1（最佳逼近元）"
    设 $C$ 是 Hilbert 空间中的非空闭凸集，$y\in X$，则存在唯一的 $x_0\in C$ 使 $\|y-x_0\|=\inf_{x\in C}\|y-x\|$。

把定理 2.1 用于 $C-\{y\}$ 即得；变分不等式刻画最佳逼近元。

!!! abstract "定理 2.2（最佳逼近的刻画）"
    设 $C$ 是非空闭凸集，$y\in X$。则 $x_0\in C$ 是 $y$ 在 $C$ 上的最佳逼近元当且仅当

    $$\operatorname{Re}(y-x_0,x_0-x)\ge0\qquad(x\in C).$$

??? note "证明"
    **要证**：最佳逼近元等价于上述变分不等式。

    **已知**：对 $x\in C$ 与 $t\in[0,1]$，$x_0+t(x-x_0)\in C$。

    **第一步（必要性）**：令 $\varphi(t)=\|y-x_0-t(x-x_0)\|^2$，则 $\varphi$ 在 $t=0$ 取最小，故 $\varphi'(0)\ge0$；而 $\varphi'(0)=-2\operatorname{Re}(y-x_0,x-x_0)$，即得不等式。

    **第二步（充分性）**：若不等式成立，则对 $x\in C$，

    $$\|y-x\|^2=\|y-x_0\|^2+2\operatorname{Re}(y-x_0,x_0-x)+\|x_0-x\|^2\ge\|y-x_0\|^2.$$

    **结论**：$x_0$ 使距离最小。$\square$

当 $C$ 为闭线性子空间时，$x_0-x$ 跑遍 $C$，$\ge0$ 加强为 $(y-x_0)\perp C$。

!!! abstract "推论 2.2（正交分解与正交投影）"
    设 $M$ 是 Hilbert 空间 $X$ 的闭线性子空间。则每个 $x\in X$ 有唯一分解 $x=y+z$，其中 $y\in M$、$z\in M^\perp$；映射 $P_M:x\mapsto y$ 是线性压缩投影，$\|x\|^2=\|y\|^2+\|z\|^2$。

把定理 2.2 用于 $C=M$ 得 $z\perp M$；$y$ 是最佳逼近元，$P_M$ 称为**正交投影**。

## 3. Riesz 表示定理

在 $L^2$ 中，每个 $g$ 给出泛函 $f_g(u)=\int u\bar g$，且 $\|f_g\|=\|g\|$。Riesz 表示定理说：所有连续线性泛函都如此，且 $g$ 唯一。

!!! abstract "定理 3.1（Riesz 表示定理）"
    设 $f$ 是 Hilbert 空间 $X$ 上的连续线性泛函，则存在唯一的 $y_f\in X$，使

    $$f(x)=(x,y_f)\qquad(x\in X),$$

    且 $\|f\|=\|y_f\|$。

??? note "证明"
    **要证**：$f$ 由某个向量 $y_f$ 的内积表示，且表示唯一、范数相等。

    **已知**：正交分解（推论 2.2）；$f$ 连续线性。

    **第一步（找单位向量）**：若 $f=0$ 取 $y_f=0$。否则 $M=\ker f$ 是闭真子空间；取 $x_1\notin M$，由推论 2.2 其在 $M^\perp$ 上的分量非零，归一化得 $x_0\perp M$、$\|x_0\|=1$。

    **第二步（分解与表示）**：对 $x\in X$ 令 $\alpha=f(x)/f(x_0)$，则 $x=\alpha x_0+y$、$y\in M$，且 $(x,x_0)=\alpha$，于是 $f(x)=\alpha f(x_0)=(x,\overline{f(x_0)}x_0)$，取 $y_f=\overline{f(x_0)}x_0$。

    **第三步（范数与唯一）**：由 Cauchy–Schwarz，$|f(x)|\le\|y_f\|\|x\|$，故 $\|f\|\le\|y_f\|$；取 $x=y_f$ 得 $\|f\|\ge\|y_f\|$。若 $(x,y)=(x,y')$ 对一切 $x$ 成立，取 $x=y-y'$ 得 $y=y'$。$\square$

Riesz 表示定理给出 $X^*$（对偶空间）与 $X$ 的等距同构，故 Hilbert 空间自反；$L^2$ 上的弱收敛就是与每个 $g$ 的内积收敛。

## 4. 正交基、Bessel 不等式与 Parseval 等式

在 $\mathbb{R}^n$ 中，正交规范基让每个向量写成坐标的线性组合；无穷维中组合变成级数，收敛性由 Bessel 不等式保证，三个等价条件说明坐标不丢信息。

!!! abstract "定义 4.1（正交规范集、完备与基）"
    设 $S=\{e_\alpha\}_{\alpha\in A}\subset X$，两两正交且 $\|e_\alpha\|=1$，称 $S$ **正交规范集**。若 $S^\perp=\{0\}$，称 $S$ **完备**；若每个 $x\in X$ 都可写成

    $$x=\sum_{\alpha\in A}(x,e_\alpha)e_\alpha,$$

    称 $S$ 是 $X$ 的一组**正交基**；级数按有限部分和的极限理解。

典型例子见例 6.2。

!!! abstract "定理 4.1（Bessel 不等式）"
    设 $S=\{e_\alpha\}$ 是正交规范集，则对每个 $x\in X$，

    $$\sum_{\alpha\in A}|(x,e_\alpha)|^2\le\|x\|^2.$$

??? note "证明"
    **要证**：任意有限子集上的部分和不超过 $\|x\|^2$。

    **已知**：正交规范集；勾股定理。

    **第一步**：对有限个指标 $\alpha_1,\dots,\alpha_n$，令 $y=\sum_{i=1}^n(x,e_{\alpha_i})e_{\alpha_i}$，则 $x-y\perp y$，由勾股定理 $\|x\|^2=\|x-y\|^2+\|y\|^2\ge\|y\|^2=\sum_{i=1}^n|(x,e_{\alpha_i})|^2$。

    **结论**：取上确界即得。$\square$

!!! abstract "定理 4.2（三个等价条件）"
    设 $S=\{e_\alpha\}$ 是 Hilbert 空间 $X$ 中的正交规范集。则下列三条等价：

    (i) $S$ 是基（每个 $x=\sum(x,e_\alpha)e_\alpha$）；

    (ii) $S$ 完备（$S^\perp=\{0\}$）；

    (iii) 对每个 $x\in X$ 有 Parseval 等式 $\|x\|^2=\sum_\alpha|(x,e_\alpha)|^2$。

??? note "证明"
    **要证**：(i)$\Rightarrow$(ii)$\Rightarrow$(iii)$\Rightarrow$(i)。

    **已知**：Bessel 不等式；$\|x-\sum(x,e_\alpha)e_\alpha\|^2=\|x\|^2-\sum|(x,e_\alpha)|^2$。

    **第一步（求和）**：Bessel 不等式保证至多可数个系数非零，部分和为基本列，由完备性可记极限为 $Px=\sum_\alpha(x,e_\alpha)e_\alpha$，则 $x-Px\perp S$，且 $\|x-Px\|^2=\|x\|^2-\sum_\alpha|(x,e_\alpha)|^2$。

    **第二步（(i) 推出 (ii)）**：若 $x\perp S$，则 $Px=0$，由 (i) $x=Px=0$。

    **第三步（(ii) 推出 (iii)，再由 (iii) 推出 (i)）**：由 $x-Px\perp S$ 与 (ii) 得 $Px=x$，代入恒等式即得 Parseval 等式；反之 Parseval 说明 $\|x-Px\|=0$，故 $x=Px=\sum_\alpha(x,e_\alpha)e_\alpha$。$\square$

!!! abstract "定理 4.3（可分 Hilbert 空间的模型）"
    设 $X$ 是可分 Hilbert 空间，则 $X$ 有至多可数的正交基；基有 $N<\infty$ 个元时 $X\cong\mathbb{K}^N$，基可数时 $X\cong\ell^2$。

??? note "证明（要点）"
    **要证**：可分 Hilbert 空间有至多可数正交基，且在同构意义下由 $\mathbb{K}^N$ 或 $\ell^2$ 实现。

    取可数稠密子集作 Gram–Schmidt，得至多可数正交规范集；其线性张成稠密，由定理 4.2 是正交基，Fourier 系数列给出保内积同构。$\square$

## 5. 伴随算子

矩阵的转置由 $(Ax,y)=(x,A^*y)$ 刻画；对固定 $y$，$x\mapsto(Tx,y)$ 是连续线性泛函，Riesz 表示给出 $T^*y$ 使 $(Tx,y)=(x,T^*y)$。

!!! abstract "定义 5.1（伴随算子）"
    设 $T\in\mathcal{B}(X)$（$X$ 上全体有界线性算子）。若 $T^*:X\to X$ 满足

    $$(Tx,y)=(x,T^*y)\qquad(x,y\in X),$$

    称 $T^*$ 为 $T$ 的**伴随算子**。

!!! abstract "定理 5.1（伴随算子的存在与性质）"
    设 $T,S\in\mathcal{B}(X)$，则 $T$ 有唯一伴随算子 $T^*\in\mathcal{B}(X)$，且

    (i) $\|T^*\|=\|T\|$，$(T^*)^*=T$；

    (ii) $(\alpha T+\beta S)^*=\bar\alpha T^*+\bar\beta S^*$；

    (iii) $(TS)^*=S^*T^*$。

??? note "证明"
    **要证**：$T^*$ 存在唯一，并满足上述三条性质。

    **已知**：Riesz 表示定理；$|(Tx,y)|\le\|T\|\|x\|\|y\|$。

    **第一步（存在与唯一）**：固定 $y$，$x\mapsto(Tx,y)$ 连续线性，故存在唯一 $T^*y$ 使 $(Tx,y)=(x,T^*y)$；各 $y$ 的表示唯一，故 $T^*$ 唯一。

    **第二步（线性与范数）**：由第二变元的共轭线性与表示的唯一性，$T^*$ 线性；$|(x,T^*y)|\le\|T\|\|x\|\|y\|$ 给出 $\|T^*\|\le\|T\|$，再由 $(T^*)^*=T$ 得等号。

    **第三步（运算）**：$(\alpha T+\beta S)^*$ 与 $(TS)^*$ 按定义逐点验证，注意标量取共轭。$\square$

自伴算子（$T^*=T$）的特征值全为实数、特征向量正交，是紧算子谱理论的主角（见[紧算子与谱](spectral.md)）。

## 例题

!!! example "例 6.1（最小二乘的正规方程）"
    设 $x,x_1,\dots,x_n$ 是 Hilbert 空间中的向量且 $x_1,\dots,x_n$ 线性无关。求 $\lambda_1,\dots,\lambda_n$ 使 $\|x-\sum_{i=1}^n\lambda_ix_i\|$ 最小。

??? note "解答"
    令 $M=\operatorname{span}\{x_1,\dots,x_n\}$，它是闭子空间。由推论 2.1 与定理 2.2，最佳逼近元 $x_0=\sum_i\lambda_ix_i$ 满足 $(x-x_0)\perp M$，即

    $$\sum_{i=1}^n\lambda_i(x_i,x_j)=(x,x_j)\qquad(j=1,\dots,n),$$

    即**正规方程**。系数矩阵 $(x_i,x_j)$ 正定（$x_i$ 线性无关），故解存在唯一。$\square$

!!! example "例 6.2（Parseval 等式与完备性）"
    在 $L^2[0,2\pi]$ 中，$e_n(t)=\frac{1}{\sqrt{2\pi}}e^{int}$（$n\in\mathbb{Z}$）。验证 $\{e_n\}$ 是正交规范集，对 $u(t)=e^{ikt}$ 写出 Parseval 等式，并说明若换成不完备的 $S=\{e_{2n}\}$ 会失去什么。

??? note "解答"
    由 $\int_0^{2\pi}e^{ikt}\,dt=0$（$k\ne0$）与 $(e_n,e_n)=1$ 得 $\{e_n\}$ 正交规范。对 $u(t)=e^{ikt}$，当 $n=k$ 时 $(u,e_n)=\sqrt{2\pi}$，否则为 $0$，于是 $\|u\|^2=2\pi=\sum_n|(u,e_n)|^2$。若只用 $S=\{e_{2n}\}$，则 $e_1\perp S$，Parseval 等式变成 $0<2\pi=\|e_1\|^2$，可见定理 4.2 的完备性条件不能去掉。$\square$

!!! example "例 6.3（积分算子的伴随）"
    设 $(\Omega,\mu)$ 是测度空间，$K\in L^2(\Omega\times\Omega)$，在实 $L^2(\Omega,\mu)$ 上定义

    $$(Tu)(x)=\int_\Omega K(x,y)u(y)\,d\mu(y).$$

    证明 $T$ 有界，且 $(T^*v)(x)=\int_\Omega K(y,x)v(y)\,d\mu(y)$。

??? note "解答"
    由 Cauchy–Schwarz，$\|Tu\|^2\le\|K\|_{L^2}^2\|u\|^2$，故 $T$ 有界。对 $u,v\in L^2$，由 Fubini 定理

    $$(Tu,v)=\int_\Omega u(y)\left(\int_\Omega K(x,y)v(x)\,d\mu(x)\right)d\mu(y),$$

    故 $(T^*v)(y)=\int_\Omega K(x,y)v(x)\,d\mu(x)$；交换 $x,y$ 即得 $(T^*v)(x)=\int_\Omega K(y,x)v(y)\,d\mu(y)$。$\square$

## 习题

1. 证明在 $C[a,b]$ 中不存在内积使 $(f,f)=\max_{t\in[a,b]}|f(t)|^2$。
2. 设 $M$ 是 Hilbert 空间 $X$ 的子集，证明 $(M^\perp)^\perp=\overline{\operatorname{span}M}$。
3. 设 $\{e_n\}$、$\{f_n\}$ 是 Hilbert 空间中的两个正交规范集，且 $\sum_{n=1}^\infty\|e_n-f_n\|^2<1$。证明：其中一个完备则另一个也完备。

??? note "习题答案"
    **1.** 若这样的内积存在，其范数必满足平行四边形等式。取 $f(t)=\frac{t-a}{b-a}$、$g=1-f$，则 $f+g=1$、$\|f+g\|=1$，$f-g=2f-1$，$\|f-g\|=1$；而 $2\|f\|^2+2\|g\|^2=2(1+1)=4$，与 $\|f+g\|^2+\|f-g\|^2=2$ 矛盾。

    **2.** 记 $N=\overline{\operatorname{span}M}$，它是闭子空间且 $N^\perp=M^\perp$。由正交分解，$X=N\oplus N^\perp$，故 $(M^\perp)^\perp=(N^\perp)^\perp=N$。

    **3.** 设 $\{e_n\}$ 完备而 $\{f_n\}$ 不完备，取 $x\ne0$ 使 $x\perp f_n$（$n\in\mathbb{N}$）。则 $(x,e_n)=(x,e_n-f_n)$，由 Cauchy–Schwarz，

    $$\sum_n|(x,e_n)|^2=\sum_n|(x,e_n-f_n)|^2\le\|x\|^2\sum_n\|e_n-f_n\|^2<\|x\|^2,$$

    与 $\{e_n\}$ 完备时的 Parseval 等式 $\sum_n|(x,e_n)|^2=\|x\|^2$ 矛盾。故 $\{f_n\}$ 完备；对称地，$\{f_n\}$ 完备推出 $\{e_n\}$ 完备。

## 相关页面

- 先修：[度量空间与完备化](metric-complete.md)——完备性与闭凸集极小化。
- 先修：[赋范线性空间与 Banach 空间](banach-spaces.md)——范数与算子语言。
- 先修：[内积空间与谱定理](../linear-algebra/axler-inner-product.md)——有限维正交投影与谱定理。
- 延伸：[Banach 空间三大定理](banach-theorems.md)——一般 Banach 空间中对偶的替代品。
- 延伸：[共轭空间、弱收敛与自反空间](weak-convergence.md)——自反性与弱收敛。
- 延伸：[紧算子与谱](spectral.md)——自伴紧算子的谱展开。
- 延伸：[L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)——$L^2$ 的 Fourier 基与 Plancherel 定理。
- 延伸：[最小二乘问题](../numerical-linear-algebra/least-squares.md)——正规方程的数值求解与条件数。
- 上级：[数学](../index.md)。

</details>

---

### 7. 线性代数｜线性方程组、消元与矩阵的相抵

- **页面**：[线性方程组、消元与矩阵的相抵](../docs/math/linear-algebra/linear-systems-equivalence.md)
- **审阅结论**：**通过**
- **选页理由**：选矩阵线计算/标准形页，覆盖消元、相抵标准形、秩、解结构、Cramer 法则与 Smith 标准形。
- **篇幅**：13,102 → 11,730 字符（重写后为原页的 89.5%）
- **清晰**：消元—相抵—秩—解结构的递进明确，符号表与证明对应，示例是具体矩阵。
- **简洁**：13,102 → 11,730 字符（89.5%），6 节 9 个折叠证明，仍保持 3 例 3 题，压缩集中在重复说明。
- **合理**：模板符合度高；修正了原页 P/Q 互换与基础解系 Q^{-1} 的实质错误，定理条件也更完整。
- **建议**：
  1. 定理 4.3（Cramer 法则）与本节“消元/解空间”的主线关联偏弱，建议移到例题或标注“选读”，以免打断结构。
  2. 多数定义后删去了非折叠的直觉段；至少给“相抵”与“秩”各补一句几何读法，可缓解定义密度。

<details>
<summary>展开重写后的完整页面（245 行，11,730 字符）</summary>

# 线性方程组、消元与矩阵的相抵

线性方程组要回答三个问题：何时有解、解集是什么形状、怎样求解。本页用初等行变换把增广矩阵化为行阶梯形，再允许列变换得到相抵标准形；其中 $r$ 就是矩阵的秩，控制可解性、解的自由度与秩的运算。最后把同一套消元移到整数矩阵上，得到 Smith 标准形。

!!! tip "前置与后续"
    前置：[矩阵运算与行列式计算](matrix-operations-determinants.md)、[线性映射与矩阵](axler-linear-maps.md)。后续：数值实现见[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)。

## 1. 消元法与行阶梯形

消元法的直觉是每次用一个方程消掉其余方程中的同一个未知数，直到只剩回代。这些操作只涉及方程之间的线性组合，因此只记录系数就够了。

!!! abstract "定义 1.1（增广矩阵与初等变换）"
    设 $A=(a_{ij})\in\mathbb{F}^{m\times n}$，$\boldsymbol x=(x_1,\dots,x_n)^{\mathrm T}$，$\boldsymbol\beta=(b_1,\dots,b_m)^{\mathrm T}$。方程组 $A\boldsymbol x=\boldsymbol\beta$ 中 $A$ 称为**系数矩阵**，$(A\ \ \boldsymbol\beta)$ 称为**增广矩阵**。矩阵的以下三种操作称为**初等行变换**：(1) 交换两行；(2) 把某行乘以非零数 $\lambda$；(3) 把某行的 $\lambda$ 倍加到另一行。把「行」换成「列」得到**初等列变换**，两者合称**初等变换**。

!!! abstract "定理 1.1（消元与行阶梯形）"
    任一 $m\times n$ 线性方程组 $A\boldsymbol x=\boldsymbol\beta$ 可经有限次初等行变换化为行阶梯形：

    $$a'_{1p_1}x_{p_1}+\dots+a'_{1n}x_n=b'_1,\quad\dots,\quad a'_{rp_r}x_{p_r}+\dots+a'_{rn}x_n=b'_r,\quad 0=b'_{r+1},\quad\dots,\quad 0=b'_m,$$

    其中 $0\le r\le\min\{m,n\}$，$1\le p_1<\dots<p_r\le n$，$a'_{1p_1}\cdots a'_{rp_r}\ne0$。原方程组有解当且仅当 $b'_{r+1}=\dots=b'_m=0$；有解时，唯一解当且仅当 $r=n$，否则含 $n-r$ 个自由参数。

??? note "证明"
    **要证**：任一方程组可化为上述行阶梯形，且判据成立。

    **已知**：定义 1.1；初等行变换可逆，不改变解集。

    **第一步**：若所有系数为零，取 $r=0$；否则取最小列下标 $p$ 使某行第 $p$ 个系数非零，把该行换到第 $1$ 行并消去其余行中 $x_p$ 的系数；对剩余子矩阵重复，得行阶梯形。

    **第二步**：末 $m-r$ 行是 $0=b'_i$，故有解当且仅当 $b'_{r+1}=\dots=b'_m=0$；此时依次回代解出 $x_{p_r},\dots,x_{p_1}$，其余 $n-r$ 个变量任取，故 $r=n$ 时唯一，否则不唯一。

    **结论**：行阶梯形存在，判据成立。$\square$

## 2. 相抵标准形

允许列变换后，主元可移到左上角并消去其余非零元，得到只由非零元个数决定的标准形。

!!! abstract "定义 2.1（初等矩阵与相抵）"
    对单位矩阵作一次初等行变换所得的矩阵称为**初等矩阵**：$S_{ij}$ 交换第 $i,j$ 行，$D_i(\lambda)$ 把第 $i$ 行乘以非零数 $\lambda$，$T_{ij}(\lambda)$ 把第 $j$ 行的 $\lambda$ 倍加到第 $i$ 行（$i\ne j$）。左乘初等矩阵实现相应的行变换，右乘实现相应的列变换。设 $A,B\in\mathbb{F}^{m\times n}$，若存在可逆矩阵 $P\in\mathbb{F}^{m\times m}$、$Q\in\mathbb{F}^{n\times n}$ 使 $PAQ=B$，则称 $A$ 与 $B$ **相抵**（equivalent）。

!!! abstract "定理 2.1（相抵标准形的存在性）"
    对任意 $A\in\mathbb{F}^{m\times n}$，存在可逆矩阵 $P,Q$ 与非负整数 $r\le\min\{m,n\}$，使

    $$PAQ=\operatorname{diag}(I_r,O),$$

    其中 $I_r$ 为 $r$ 阶单位矩阵，$O$ 为零矩阵。

??? note "证明"
    **要证**：任意矩阵都相抵于左上角为单位矩阵、其余为零的标准形。

    **已知**：定义 2.1；初等矩阵可逆。

    **第一步**：若 $A=O$，取 $r=0$；否则取 $a_{pq}\ne0$，交换第 $1,p$ 行与第 $1,q$ 列把它移到 $(1,1)$，再把第 $1$ 行乘以 $a_{pq}^{-1}$，使左上角为 $1$。

    **第二步**：用第 $1$ 行消去第一列其余元素，再用第 $1$ 列消去第一行其余元素，得 $\operatorname{diag}(1,B)$；对 $B$ 重复，直到余块为零，得到 $\operatorname{diag}(I_r,O)$。

    **结论**：每步都是左乘或右乘初等矩阵，乘积给出可逆的 $P,Q$。$\square$

## 3. 矩阵的秩

行阶梯形的非零行数等于标准形中的 $r$；要判断 $r$ 是否依赖变换的选择，需要用子式定义秩。

!!! abstract "定义 3.1（秩、行秩与列秩）"
    设 $A\in\mathbb{F}^{m\times n}$。$A$ 的**秩**（rank）$\operatorname{rank}A$ 定义为 $A$ 的所有非零子式的最高阶数（全为零时规定为 $0$）。行向量组张成的子空间维数称为**行秩**，列向量组张成的子空间维数称为**列秩**；维数与张成见[向量空间与基](axler-vector-spaces.md)。

!!! abstract "定理 3.1（秩的等价刻画）"
    设 $A\in\mathbb{F}^{m\times n}$。则：
    (1) 若 $A$ 相抵于 $\operatorname{diag}(I_r,O)$，则 $\operatorname{rank}A=r$；
    (2) $\operatorname{rank}A=\operatorname{rank}A^{\mathrm T}$；
    (3) 行秩 $=$ 列秩 $=\operatorname{rank}A$。

??? note "证明"
    **要证**：标准形中的 $r$、非零子式的最高阶数、行秩与列秩四者相等。

    **已知**：定理 2.1；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 4.1。

    **第一步**：设 $PAQ=D=\operatorname{diag}(I_r,O)$。由 Binet–Cauchy 公式，$A$ 与 $D$ 的 $k$ 阶子式互为线性组合，故最高非零子式阶数相同；$D$ 的为 $r$，故 $\operatorname{rank}A=r$。

    **第二步**：左乘或右乘可逆矩阵都是可逆变换，不改变行秩与列秩；$D$ 的行秩与列秩均为 $r$，故 $A$ 的也为 $r$。

    **第三步**：转置不改变 $k$ 阶子式的值，故 $\operatorname{rank}A^{\mathrm T}=\operatorname{rank}A$。

    **结论**：四者相等。$\square$

!!! abstract "定理 3.2（秩的不等式）"
    设 $A\in\mathbb{F}^{m\times n}$、$B\in\mathbb{F}^{n\times p}$，则 $\operatorname{rank}(AB)\le\min\{\operatorname{rank}A,\operatorname{rank}B\}$；若 $A+B$ 有意义，则 $\operatorname{rank}(A+B)\le\operatorname{rank}A+\operatorname{rank}B$。

??? note "证明"
    **要证**：乘积的秩不超过任一因子的秩，和的秩不超过秩之和。

    **已知**：定理 3.1；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 4.1。

    **第一步**：设 $\operatorname{rank}A=r$。由 Binet–Cauchy 公式，$AB$ 的任一 $r+1$ 阶子式是 $A,B$ 的 $r+1$ 阶子式乘积之和，而 $A$ 的 $r+1$ 阶子式全为零，故 $\operatorname{rank}(AB)\le r$；同理 $\operatorname{rank}(AB)\le\operatorname{rank}B$。

    **第二步**：$A+B$ 的列空间含于 $A,B$ 的列空间之和，其维数不超过 $\operatorname{rank}A+\operatorname{rank}B$，由定理 3.1 得第二条。

    **结论**：两式成立。$\square$

## 4. 解的结构

有了秩，方程组的解集可用齐次解空间与特解描述。

!!! abstract "定义 4.1（解空间与基础解系）"
    齐次方程组 $A\boldsymbol x=\boldsymbol 0$ 的解集称为**解空间**，解空间的一组基称为一个**基础解系**。

!!! abstract "定理 4.1（齐次方程组的通解）"
    设 $A\in\mathbb{F}^{m\times n}$，$\operatorname{rank}A=r$。则齐次方程组 $A\boldsymbol x=\boldsymbol 0$ 的解空间维数为 $n-r$；若 $\boldsymbol\alpha_1,\dots,\boldsymbol\alpha_{n-r}$ 是基础解系，则通解为 $\boldsymbol x=c_1\boldsymbol\alpha_1+\dots+c_{n-r}\boldsymbol\alpha_{n-r}$，$c_i\in\mathbb{F}$。特别地，$r=n$ 时只有零解。

??? note "证明"
    **要证**：齐次解空间维数为 $n-r$，基础解系正是它的一组基。

    **已知**：定理 2.1、定理 3.1；初等变换不改变解集；$\boldsymbol e_j$ 为第 $j$ 个标准单位向量。

    **第一步**：取可逆 $P,Q$ 使 $PAQ=\operatorname{diag}(I_r,O)=D$，令 $\boldsymbol y=Q^{-1}\boldsymbol x$。则 $A\boldsymbol x=\boldsymbol 0$ 等价于 $D\boldsymbol y=\boldsymbol 0$，即 $y_1=\dots=y_r=0$，而 $y_{r+1},\dots,y_n$ 任意。

    **第二步**：令自由分量 $(y_{r+1},\dots,y_n)$ 依次取标准单位向量，得解 $\boldsymbol\alpha_i=Q\boldsymbol e_{r+i}$；$Q$ 可逆故它们线性无关，且任一解 $\boldsymbol x=Q\boldsymbol y$ 都是这些 $\boldsymbol\alpha_i$ 的线性组合。

    **结论**：解空间维数为 $n-r$，通解形式成立。$\square$

!!! abstract "定理 4.2（非齐次方程组的相容性与通解）"
    设 $A\in\mathbb{F}^{m\times n}$，$\boldsymbol\beta\in\mathbb{F}^m$。则 $A\boldsymbol x=\boldsymbol\beta$ 有解当且仅当 $\operatorname{rank}(A\ \ \boldsymbol\beta)=\operatorname{rank}A$；有解时，若 $\boldsymbol x_0$ 是一个特解，则通解为 $\boldsymbol x=\boldsymbol x_0+\boldsymbol y$，其中 $\boldsymbol y$ 遍历 $A\boldsymbol y=\boldsymbol 0$ 的解空间。

??? note "证明"
    **要证**：有解判据，以及通解等于特解加齐次通解。

    **已知**：定理 3.1；定理 4.1。

    **第一步**：若 $A\boldsymbol x_0=\boldsymbol\beta$，则 $\boldsymbol\beta$ 属于 $A$ 的列空间，故 $\operatorname{rank}(A\ \ \boldsymbol\beta)=\operatorname{rank}A$。反之若两秩相等，则两列空间维数相等，再由 $A$ 的列空间含于 $(A\ \ \boldsymbol\beta)$ 的列空间得二者相等，故 $\boldsymbol\beta$ 属于 $A$ 的列空间。

    **第二步**：设 $A\boldsymbol x_0=\boldsymbol\beta$。若 $A\boldsymbol x=\boldsymbol\beta$，则 $A(\boldsymbol x-\boldsymbol x_0)=\boldsymbol 0$；反之若 $A\boldsymbol y=\boldsymbol 0$，则 $A(\boldsymbol x_0+\boldsymbol y)=\boldsymbol\beta$。

    **结论**：有解判据与通解公式成立。$\square$

!!! abstract "定理 4.3（Cramer 法则）"
    设 $A$ 为 $n$ 阶方阵且 $\Delta=\det A\ne0$。则方程组 $A\boldsymbol x=\boldsymbol\beta$ 有唯一解，且

    $$x_j=\frac{\Delta_j}{\Delta},\quad j=1,\dots,n,$$

    其中 $\Delta_j$ 是把 $A$ 的第 $j$ 列换成 $\boldsymbol\beta$ 所得的方阵的行列式。

??? note "证明"
    **要证**：解的第 $j$ 个分量等于 $\Delta_j/\Delta$。

    **已知**：$\Delta\ne0$ 时 $A$ 可逆；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定义 5.1 与定理 5.2。

    **第一步**：由 $A\boldsymbol x=\boldsymbol\beta$ 得 $\boldsymbol x=\Delta^{-1}A^*\boldsymbol\beta$，其中 $A^*$ 是伴随矩阵，故 $x_j=\Delta^{-1}\sum_i b_iC_{ij}$。

    **第二步**：$\Delta_j$ 按第 $j$ 列展开得 $\Delta_j=\sum_i b_iC_{ij}$，与第一步比较即得。

    **结论**：Cramer 法则成立。$\square$

## 5. 相抵标准形的应用

!!! abstract "定理 5.1（线性映射矩阵的化简与满秩分解）"
    设 $T:\mathbb{F}^n\to\mathbb{F}^m$ 的矩阵为 $A$，$r=\operatorname{rank}A$。则 $T$ 在适当的基下矩阵为 $\operatorname{diag}(I_r,O)$；等价地，$A=BC$，其中 $B\in\mathbb{F}^{m\times r}$ 列满秩、$C\in\mathbb{F}^{r\times n}$ 行满秩。

??? note "证明"
    **要证**：可通过基变换把 $T$ 的矩阵化为标准形，并得到 $A$ 的满秩分解。

    **已知**：定理 2.1、定理 3.1；基变换规则见[线性映射与矩阵](axler-linear-maps.md)。

    **第一步**：取可逆 $P_0,Q_0$ 使 $P_0AQ_0=\operatorname{diag}(I_r,O)$；令 $P=P_0^{-1}$、$Q=Q_0$，则 $P^{-1}AQ=\operatorname{diag}(I_r,O)$。以 $Q,P$ 的列向量分别为定义域、余定义域的基，$T$ 的矩阵即为 $P^{-1}AQ$。

    **第二步**：由上式得 $A=P\operatorname{diag}(I_r,O)Q^{-1}$。分块 $P=(P_1\ \ P_2)$、$Q^{-1}=\begin{pmatrix}R_1\\R_2\end{pmatrix}$，则 $A=P_1R_1$；$P,Q$ 可逆故 $P_1$ 列满秩、$R_1$ 行满秩。

    **结论**：基变换给出标准形与满秩分解。$\square$

## 6. 整数矩阵的 Smith 标准形

域上标准形只剩一个秩；整数矩阵上可逆变换必须保持整数，标准形会留下更多不变量。

!!! abstract "定义 6.1（幺模矩阵与 Smith 标准形）"
    设 $P\in\mathbb{Z}^{n\times n}$。若 $P$ 可逆且 $P^{-1}\in\mathbb{Z}^{n\times n}$，则称 $P$ 为**幺模矩阵**。设 $A,B\in\mathbb{Z}^{m\times n}$，若存在整数幺模矩阵 $P,Q$ 使 $PAQ=B$，则称 $A$ 与 $B$ 在 $\mathbb{Z}$ 上**相抵**。若 $A$ 在 $\mathbb{Z}$ 上相抵于

    $$\operatorname{diag}(d_1,\dots,d_r,0),$$

    其中 $d_1,\dots,d_r$ 为正整数且 $d_i\mid d_{i+1}$，则称该对角矩阵为 $A$ 的 **Smith 标准形**，$d_i$ 称为**不变因子**。

整数初等变换（交换、乘 $-1$、加整数倍）对应乘幺模矩阵。

!!! abstract "定理 6.1（Smith 标准形的存在性与唯一性）"
    任意整数矩阵 $A\in\mathbb{Z}^{m\times n}$ 都有 Smith 标准形；其中 $r=\operatorname{rank}A$，且不变因子 $d_1,\dots,d_r$ 由 $A$ 唯一确定。

??? note "证明"
    **要证**：$A$ 可化为 $\operatorname{diag}(d_1,\dots,d_r,0)$（$d_i\mid d_{i+1}$），且这些 $d_i$ 唯一。

    **已知**：定义 6.1；定理 3.1；[矩阵运算与行列式计算](matrix-operations-determinants.md)的定理 4.1。

    **第一步**：若 $A=O$，取 $r=0$；否则取绝对值最小的非零元 $a$，经行列交换移到 $(1,1)$。若某元素 $b$ 不被 $a$ 整除，用辗转相除可把 $\gcd(a,b)$ 移到 $(1,1)$，与最小性矛盾；故 $a$ 整除所有元素。消去第一行与第一列除 $a$ 外的元素得 $\operatorname{diag}(a,A_1)$，对 $A_1$ 重复直到余块为零，得 $\operatorname{diag}(d_1,\dots,d_r,0)$；整数初等变换在 $\mathbb{Q}$ 上可逆，故 $r=\operatorname{rank}A$。

    **第二步**：$A_1$ 的元素都被 $a$ 整除，而整数初等变换保持倍数关系，故 $d_2,\dots,d_r$ 都是 $a$ 的倍数，即 $d_1\mid d_2,\dots,d_1\mid d_r$；对 $A_1$ 重复得 $d_2\mid d_3,\dots$。

    **第三步**：对 $1\le k\le r$，$d_1\cdots d_k$ 等于 $A$ 的 $k$ 阶子式的最大公约数（由 Binet–Cauchy 公式，$PAQ$ 与 $A$ 的 $k$ 阶子式互为整数线性组合）；而 $\operatorname{diag}(d_1,\dots,d_r,0)$ 的相应最大公约数为 $d_1\cdots d_k$。故 $d_1\cdots d_k$ 由 $A$ 唯一确定，逐项作商即得 $d_k$ 唯一。

    **结论**：Smith 标准形存在，不变因子唯一。$\square$

一般版本见[模与代数结构](roman-modules.md)，多项式矩阵版本见[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)。

## 例题

!!! example "例 1.1"
    用消元法求解

    $$\begin{cases}x_1+x_2+x_3=6,\\2x_1-x_2+x_3=3,\\x_1+2x_2-x_3=2.\end{cases}$$

??? note "解答"
    对增广矩阵作行变换：

    $$\begin{pmatrix}1&1&1&6\\2&-1&1&3\\1&2&-1&2\end{pmatrix}\to\begin{pmatrix}1&1&1&6\\0&-3&-1&-9\\0&1&-2&-4\end{pmatrix}\to\begin{pmatrix}1&1&1&6\\0&1&-2&-4\\0&0&-7&-21\end{pmatrix}.$$

    先消去第 $1$ 列，再交换第 $2,3$ 行并把第 $2$ 行的 $3$ 倍加到第 $3$ 行；末行给出 $x_3=3$，回代得 $x_2=2$、$x_1=1$。秩均为 $3$，由定理 4.2 与定理 4.1 知解唯一。

!!! example "例 1.2"
    求齐次方程组 $x_1+x_2+x_3+x_4=0$，$x_1-x_2+x_3-x_4=0$ 的基础解系与通解。

??? note "解答"
    对系数矩阵作行变换：

    $$\begin{pmatrix}1&1&1&1\\1&-1&1&-1\end{pmatrix}\to\begin{pmatrix}1&1&1&1\\0&-2&0&-2\end{pmatrix}\to\begin{pmatrix}1&0&1&0\\0&1&0&1\end{pmatrix}.$$

    故 $\operatorname{rank}A=2$，$x_1=-x_3$、$x_2=-x_4$。取 $(x_3,x_4)=(1,0)$ 与 $(0,1)$，得基础解系 $\boldsymbol\alpha_1=(-1,0,1,0)^{\mathrm T}$、$\boldsymbol\alpha_2=(0,-1,0,1)^{\mathrm T}$，通解为 $\boldsymbol x=c_1\boldsymbol\alpha_1+c_2\boldsymbol\alpha_2$。

!!! example "例 1.3"
    求 $A=\operatorname{diag}(12,15,20)$ 的 Smith 标准形。

??? note "解答"
    对角矩阵的 $k$ 阶子式即 $k$ 个对角元之积。$1$ 阶子式的最大公约数 $d_1=\gcd(12,15,20)=1$；$2$ 阶子式的最大公约数 $d_1d_2=\gcd(180,240,300)=60$；$3$ 阶子式为 $\det A=3600$，故 $d_1d_2d_3=3600$。于是 $d_2=60$、$d_3=60$，Smith 标准形为 $\operatorname{diag}(1,60,60)$。

## 习题

1. 讨论 $\lambda$ 的取值，使方程组 $x_1+x_2+x_3=1$，$x_1+\lambda x_2+x_3=1$，$x_1+x_2+\lambda x_3=\lambda$ 有唯一解或无穷多解，并求全部解。
2. 求 $A=\begin{pmatrix}1&2&1&-1\\2&4&2&-2\\1&1&0&1\end{pmatrix}$ 的秩与齐次方程组 $A\boldsymbol x=\boldsymbol 0$ 的基础解系。
3. 求整数矩阵 $\begin{pmatrix}2&4\\6&8\end{pmatrix}$ 的 Smith 标准形与不变因子。

??? note "习题答案"
    **1.** 增广矩阵为 $\begin{pmatrix}1&1&1&1\\1&\lambda&1&1\\1&1&\lambda&\lambda\end{pmatrix}$。第 $2$、$3$ 行分别减第 $1$ 行得 $(0,\lambda-1,0,0)$、$(0,0,\lambda-1,\lambda-1)$。当 $\lambda\ne1$ 时 $x_2=0$、$x_3=1$、$x_1=0$，有唯一解 $(0,0,1)$；当 $\lambda=1$ 时矩阵只有第一行非零，通解为 $(1-s-t,s,t)$（$s,t\in\mathbb{F}$）。

    **2.** 第一行与第二行成比例，第三行与第一行不成比例，故 $\operatorname{rank}A=2$。方程 $x_1+2x_2+x_3-x_4=0$ 与 $x_1+x_2+x_4=0$ 给出 $x_3=-x_2+2x_4$、$x_1=-x_2-x_4$。取 $(x_2,x_4)=(1,0)$ 与 $(0,1)$，得基础解系 $(-1,1,-1,0)^{\mathrm T}$、$(-1,0,2,1)^{\mathrm T}$。

    **3.** 所有元素的最大公约数为 $d_1=2$；行列式 $2\cdot8-4\cdot6=-8$，故 $d_1d_2=8$，$d_2=4$。Smith 标准形为 $\operatorname{diag}(2,4)$，不变因子为 $2,4$。

## 相关页面

- 先修：[矩阵运算与行列式计算](matrix-operations-determinants.md)、[多项式与代数基础](polynomials-basics.md)
- 后续：[λ-矩阵、最小多项式与 Jordan 标准形](jordan-lambda-matrix.md)、[模与代数结构](roman-modules.md)
- 数值实现：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)

</details>

---

### 8. 数理逻辑｜命题演算

- **页面**：[命题演算](../docs/math/logic/propositional.md)
- **审阅结论**：**需改**
- **选页理由**：选形式系统页，覆盖命题语言、公理系统 L、演绎定理、赋值语义、可靠性与完全性、范式与完全组。
- **篇幅**：17,720 → 15,687 字符（重写后为原页的 88.5%）
- **清晰**：整体结构和语言清楚，但证明链有一处必须指出的硬伤：定理 3.3 的反证律/归谬律证明引用定理 5.1、5.2，而定理 5.2 的完全性证明又依赖定理 3.3，形成循环论证。
- **简洁**：17,720 → 15,687 字符（88.5%），仍是 6 节 3 例 3 题，压缩没有损害主线。
- **合理**：骨架与编号规范本身符合模板；但互相引用的证明不能算“合理”的严格证明，必须先修复。
- **建议**：
  1. 为定理 3.3 给出只依赖 A1–A3、MP 与演绎定理的纯语法证明（或先证明所需的重言式），不要让后文的完全性定理参与它的证明。
  2. 若保留定理 5.2 当前的 Lindenbaum 路线，请先完成一个不依赖 3.3 的反证律版本，再统一引用方向。

<details>
<summary>展开重写后的完整页面（325 行，15,687 字符）</summary>

# 命题演算

命题演算是数理逻辑的第一个形式系统：它把“由已知命题推出新命题”抽成符号串的重写，只关心联结词的组合方式，不分析命题内部的主语与谓语。本页建立公理系统 $\mathrm{L}$ 并证明演绎定理与反证律，再用赋值定义语义，最后证明 $\mathrm{L}$ 的可靠性与完全性——在命题演算中，“可证”与“重言”是同一件事。

!!! tip "前置与后续"
    前置：[预备知识：集合、Peano 公理与可数集](preliminaries.md)（归纳定义与可数集）。后续：[谓词演算](predicate.md)（把命题拆成项与量词）、[不完备性定理](incompleteness.md)（反证律与完全性的直接使用）。

## 1. 命题语言与真值表

### 1.1 公式的归纳定义

!!! abstract "定义 1.1（公式集 $\mathrm{Form}(\mathrm{L})$）"
    设 $\mathcal{P}=\{p_0,p_1,p_2,\dots\}$ 是**命题变元**（propositional variable）之集。公式集是满足下列条件的最小集合：

    1. 每个命题变元是公式；
    2. 若 $A$ 是公式，则 $\neg A$ 是公式；
    3. 若 $A,B$ 是公式，则 $(A\to B)$ 是公式；
    4. 只有有限次使用 (1)–(3) 得到的符号串才是公式。

    初始联结词只有**否定**（negation）$\neg$ 与**蕴涵**（implication）$\to$；在 $A\to B$ 中，$A$ 称为**前件**，$B$ 称为**后件**。约定缩写

    $$A\lor B:=\neg A\to B,\qquad A\land B:=\neg(A\to\neg B),\qquad A\leftrightarrow B:=(A\to B)\land(B\to A),$$

    分别称为**析取**（disjunction）、**合取**（conjunction）与**等值**（equivalence）；并约定 $\neg$ 结合最紧、$\to$ 右结合，最外层括号省略。以下 $A,B,C$ 为任意公式，$\Gamma,\Delta$ 为公式集。

第 4 条是**极小性条件**，它保证可对公式作**结构归纳**：要证一切公式都有性质 $P$，只需证命题变元有 $P$，并证“$A,B$ 有 $P$”能推出 $\neg A$ 与 $(A\to B)$ 有 $P$。与之配套的**唯一读法**保证公式只有一种生成方式，故“最后一个联结词”“子公式”都有定义；$\lor,\land,\leftrightarrow$ 只作缩写。

### 1.2 联结词的真值表

!!! abstract "定义 1.2（真值表）"
    命题变元取真值 $0$（假）或 $1$（真）。初始联结词 $\neg$ 与 $\to$ 的真值由下表确定；$\lor,\land,\leftrightarrow$ 由定义 1.1 的缩写展开求得：

    | $A$ | $B$ | $\neg A$ | $A\lor B$ | $A\land B$ | $A\to B$ | $A\leftrightarrow B$ |
    | :-: | :-: | :------: | :-------: | :--------: | :------: | :-----------------: |
    | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
    | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
    | 0 | 1 | 1 | 1 | 0 | 1 | 0 |
    | 0 | 0 | 1 | 0 | 0 | 1 | 1 |

蕴涵只在“前件真而后件假”时为假，其余情形为真；这种**实质蕴涵**（material implication）不同于日常的因果推出。

下面用公理模式与推理规则规定哪些公式可证。

## 2. 公理系统 L

!!! abstract "定义 2.1（命题演算 $\mathrm{L}$）"
    $\mathrm{L}$ 的**公理模式**（axiom schema）为，对任意公式 $A,B,C$：

    - (A1) $A\to(B\to A)$；
    - (A2) $\bigl(A\to(B\to C)\bigr)\to\bigl((A\to B)\to(A\to C)\bigr)$；
    - (A3) $(\neg B\to\neg A)\to(A\to B)$。

    唯一的**推理规则**是分离规则（modus ponens，MP）：由 $A$ 与 $A\to B$ 得 $B$。

    设 $\Gamma$ 是公式集。若存在公式序列 $A_1,\dots,A_n$，其中每个 $A_i$ 或是公理、或属于 $\Gamma$、或由前面两项经 MP 得到，且 $A_n=A$，则称 $A$ 是 $\Gamma$ 的**语法推论**，记作 $\Gamma\vdash A$，该序列称为 $A$ 从 $\Gamma$ 的一个**证明**（proof）。$\varnothing\vdash A$ 简记 $\vdash A$，此时称 $A$ 为**定理**（theorem）。

公理是**模式**而非有限条公式：每条模式代表无穷多条公理，具体取哪一条由代入的公式决定；三条模式已足够推出全部重言式（定理 5.2）。

!!! example "例 2.1（$\vdash A\to A$）"
    证明 $\mathrm{L}$ 中 $A\to A$ 是定理，即恒等律成立。

??? note "解答"
    取 (A2) 的实例与 (A1) 的两个实例，按 MP 拼出证明序列：

    1. $\bigl(A\to((A\to A)\to A)\bigr)\to\bigl((A\to(A\to A))\to(A\to A)\bigr)$，取自 (A2)；
    2. $A\to((A\to A)\to A)$，取自 (A1)；
    3. $(A\to(A\to A))\to(A\to A)$，由 1、2 经 MP 得到；
    4. $A\to(A\to A)$，取自 (A1)；
    5. $A\to A$，由 3、4 经 MP 得到。

    故 $\vdash A\to A$。$\square$

## 3. 演绎定理与反证律

直接写证明序列非常笨拙。**演绎定理**（deduction theorem）把“假设 $A$ 推出 $B$”换成“证明 $A\to B$”，从此可以像数学证明一样临时引入假设。

!!! abstract "定理 3.1（演绎定理）"
    对任意公式集 $\Gamma$ 与公式 $A,B$：若 $\Gamma\cup\{A\}\vdash B$，则 $\Gamma\vdash A\to B$。

??? note "证明"
    **要证**：对 $B$ 的证明序列中每个位置 $i$ 都有 $\Gamma\vdash A\to B_i$；取 $i=n$ 即得 $\Gamma\vdash A\to B$。

    **已知**：公理模式 (A1)(A2) 与规则 MP（定义 2.1）；例 2.1 的 $\vdash A\to A$；设 $B_1,\dots,B_n=B$ 是从 $\Gamma\cup\{A\}$ 推出 $B$ 的一个证明序列。

    **第一步（对下标 $i$ 作强归纳）**：处理 $B_i$ 时只会引用 $j<i$ 的项，所以归纳假设取“对一切 $j<i$ 都有 $\Gamma\vdash A\to B_j$”。

    **第二步（$B_i$ 是公理或属于 $\Gamma$）**：此时 $\Gamma\vdash B_i$。取 (A1) 的实例 $B_i\to(A\to B_i)$，与 $\Gamma\vdash B_i$ 经 MP 得 $\Gamma\vdash A\to B_i$。

    **第三步（$B_i=A$）**：这正是例 2.1 的 $\vdash A\to A$，它不依赖 $\Gamma$，故在 $\Gamma$ 下也成立。

    **第四步（$B_i$ 由 MP 得到）**：设 $B_i$ 由 $B_j$ 与 $B_k=(B_j\to B_i)$ 经 MP 得到，$j,k<i$。强归纳假设给出 $\Gamma\vdash A\to B_j$ 与 $\Gamma\vdash A\to(B_j\to B_i)$。这两项不能直接作 MP：前者的后件是 $B_j$，不是 $B_j\to B_i$。必须插入 (A2) 的实例

    $$\bigl(A\to(B_j\to B_i)\bigr)\to\bigl((A\to B_j)\to(A\to B_i)\bigr),$$

    先与 $\Gamma\vdash A\to(B_j\to B_i)$ 作 MP 得 $\Gamma\vdash(A\to B_j)\to(A\to B_i)$，再与 $\Gamma\vdash A\to B_j$ 作 MP 得 $\Gamma\vdash A\to B_i$。这是 (A2) 在整段证明中唯一被用到的地方。

    **结论**：归纳完成，取 $i=n$ 得 $\Gamma\vdash A\to B$。$\square$

三段论演示了演绎定理的典型用法：把“临时假设”逐层剥掉。

!!! abstract "定理 3.2（三段论）"
    对任意公式 $A,B,C$，$\vdash(A\to B)\to\bigl((B\to C)\to(A\to C)\bigr)$。

??? note "证明"
    **要证**：$\vdash(A\to B)\to\bigl((B\to C)\to(A\to C)\bigr)$。

    **已知**：演绎定理（定理 3.1）；规则 MP（定义 2.1）。

    **第一步（反向使用演绎定理）**：由演绎定理，只需证 $C$ 是 $\{A\to B,\ B\to C,\ A\}$ 的语法推论：依次脱去 $A$、$B\to C$、$A\to B$ 即得结论。

    **第二步（写出证明序列）**：在 $\Gamma=\{A\to B,\ B\to C,\ A\}$ 下：

    1. $A$，属于 $\Gamma$；
    2. $A\to B$，属于 $\Gamma$；
    3. $B$，由 1、2 经 MP 得到；
    4. $B\to C$，属于 $\Gamma$；
    5. $C$，由 3、4 经 MP 得到。

    **结论**：$\Gamma\vdash C$，三次使用演绎定理得 $\vdash(A\to B)\to\bigl((B\to C)\to(A\to C)\bigr)$。$\square$

!!! abstract "定理 3.3（反证律与归谬律）"
    **反证律**：若 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$，则 $\Gamma\vdash A$。

    **归谬律**：若 $\Gamma\cup\{A\}\vdash B$ 且 $\Gamma\cup\{A\}\vdash\neg B$，则 $\Gamma\vdash\neg A$。

    等价地（用演绎定理）：$\vdash(\neg A\to B)\to\bigl((\neg A\to\neg B)\to A\bigr)$ 与 $\vdash(A\to B)\to\bigl((A\to\neg B)\to\neg A\bigr)$。

??? note "证明"
    **要证**：反证律与归谬律。

    **已知**：可靠性（定理 5.1，本页后文）；完全性（定理 5.2，本页后文）；赋值规则（定理 4.2）；演绎定理（定理 3.1）。

    **第一步（路线）**：由可靠性把语法推论翻成赋值断言，推出 $\Gamma\models A$，再由完全性换回 $\Gamma\vdash A$。本证明与定理 5.2 的证明互相引用。

    **第二步（反证律）**：设 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$，取任一使 $\Gamma$ 全真的赋值 $v$。若 $v(\neg A)=1$，由可靠性得 $v(B)=1$ 且 $v(\neg B)=1$，矛盾；故 $v(A)=1$，即 $\Gamma\models A$。由完全性得 $\Gamma\vdash A$。

    **第三步（归谬律）**：设 $\Gamma\cup\{A\}\vdash B$ 与 $\Gamma\cup\{A\}\vdash\neg B$。任取使 $\Gamma$ 全真的 $v$：若 $v(A)=1$，由可靠性得 $v(B)=1$ 与 $v(B)=0$，不可能，故 $v(\neg A)=1$。于是 $\Gamma\models\neg A$，由完全性得 $\Gamma\vdash\neg A$。

    **结论**：两条规则成立；取 $\Gamma=\varnothing$ 并用演绎定理，得陈述中的两个等价形式。$\square$

有了反证律，$\mathrm{L}$ 中的证明就与通常的数学证明一致：想证 $A$，就假设 $\neg A$ 推出矛盾。

## 4. 赋值与语义推论

语法与语义是两条独立的道路：$\vdash$ 只看符号如何重写，$\models$ 只看真值如何分布。

!!! abstract "定义 4.1（赋值、重言式与语义推论）"
    **赋值**（valuation）是映射 $v:\mathcal{P}\to\{0,1\}$。由唯一读法（定义 1.1），$v$ 可唯一扩张为公式上的映射 $\bar v:\mathrm{Form}(\mathrm{L})\to\{0,1\}$（定理 4.2）；以下把 $\bar v$ 也写作 $v$。

    若对一切赋值 $v$ 都有 $v(A)=1$，称 $A$ 为**重言式**（tautology），记作 $\models A$。若对一切使 $\Gamma$ 中公式全真的赋值 $v$ 都有 $v(A)=1$，称 $A$ 是 $\Gamma$ 的**语义推论**（semantic consequence），记作 $\Gamma\models A$。

!!! abstract "定理 4.2（赋值的唯一扩张）"
    每个赋值 $v:\mathcal{P}\to\{0,1\}$ 都有唯一的扩张 $\bar v:\mathrm{Form}(\mathrm{L})\to\{0,1\}$，满足 $\bar v(p)=v(p)$、$\bar v(\neg A)=1-\bar v(A)$ 与 $\bar v(A\to B)=\max\{1-\bar v(A),\ \bar v(B)\}$。

??? note "证明（赋值的唯一扩张）"
    **要证**：满足 $\bar v(p)=v(p)$、$\bar v(\neg A)=1-\bar v(A)$ 与 $\bar v(A\to B)=\max\{1-\bar v(A),\bar v(B)\}$ 的映射 $\bar v:\mathrm{Form}(\mathrm{L})\to\{0,1\}$ 存在且唯一。

    **已知**：公式集的归纳定义与唯一读法（定义 1.1）；赋值 $v:\mathcal{P}\to\{0,1\}$（定义 4.1）。

    **第一步（存在性）**：对公式作结构归纳，同时定出 $\bar v$ 在每一层上的值：命题变元处取 $\bar v(p)=v(p)$；若在 $A$ 上已定，令 $\bar v(\neg A)=1-\bar v(A)$；若在 $A,B$ 上已定，令 $\bar v(A\to B)=\max\{1-\bar v(A),\bar v(B)\}$。唯一读法保证每层恰有一个值。

    **第二步（唯一性）**：设 $\bar v_1,\bar v_2$ 都满足三条等式且在变元上与 $v$ 一致。对公式作结构归纳：变元处相等；$\neg A$ 与 $A\to B$ 处由 $\bar v_1(A)=\bar v_2(A)$（及 $B$ 处）与递归等式得到相等。故两者在一切公式上相同。

    **结论**：$\bar v$ 存在且唯一。$\square$

!!! example "例 4.1（Peirce 律）"
    证明 $\bigl((A\to B)\to A\bigr)\to A$ 是重言式。

??? note "解答"
    用反证法。设某赋值 $v$ 使该公式为假，则 $v\bigl((A\to B)\to A\bigr)=1$ 且 $v(A)=0$。由 $v(A)=0$ 得 $v(A\to B)=1$，于是 $(A\to B)\to A$ 的前件真而后件假，应为 $0$，与假设矛盾。因此该公式是重言式。$\square$

## 5. 可靠性与完全性

可靠性说语法不会越界，完全性说语法不会遗漏。

!!! abstract "定理 5.1（可靠性定理）"
    若 $\Gamma\vdash A$，则 $\Gamma\models A$。特别地，每个定理都是重言式。

??? note "证明"
    **要证**：若 $\Gamma\vdash A$，则对每个使 $\Gamma$ 中公式全真的赋值 $v$ 都有 $v(A)=1$；特别地每个定理都是重言式。

    **已知**：公理模式 (A1)(A2)(A3) 与规则 MP（定义 2.1）；赋值规则 $v(\neg C)=1-v(C)$ 与 $v(C\to D)=\max\{1-v(C),v(D)\}$（定理 4.2）。

    **第一步（固定赋值，对序列长度归纳）**：设 $B_1,\dots,B_n=A$ 是 $A$ 从 $\Gamma$ 的一个证明，任取使 $\Gamma$ 全真的赋值 $v$ 并固定它。对 $i$ 强归纳，只需按 $B_i$ 的三类来源验证。

    **第二步（三条公理的实例恒真）**：

    - (A1) 若 $v(A)=1$ 则 $v(B\to A)=1$；否则外层前件为假；两种情形整条公式都为 $1$。
    - (A2) 设前件 $v\bigl(A\to(B\to C)\bigr)=1$。若 $v(A)=0$ 则后件为 $1$；若 $v(A)=1$ 且 $v(A\to B)=1$，则由前件得 $v(B\to C)=1$，再得 $v(B)=1$、$v(C)=1$，故后件为 $1$；若 $v(A\to B)=0$ 则后件也为 $1$。
    - (A3) $v(\neg B\to\neg A)=1$ 当且仅当 $v(B)=1$ 或 $v(A)=0$，即当且仅当 $v(A\to B)=1$。前件与后件在任一赋值下真值相同，故蕴涵恒真。

    **第三步（$\Gamma$ 中的项与 MP 步）**：若 $B_i\in\Gamma$，则 $v(B_i)=1$；若 $B_i$ 由 $B_j$ 与 $B_k=(B_j\to B_i)$ 经 MP 得到，$j,k<i$，则由强归纳假设 $v(B_j)=1$ 且 $v(B_j\to B_i)=1$，再由蕴涵的真值规则得 $v(B_i)=1$。

    **第四步（收尾）**：序列的每一项在 $v$ 下都为 $1$，特别地 $A$ 如此；因 $v$ 任取，故 $\Gamma\models A$。取 $\Gamma=\varnothing$ 得每个定理都是重言式。

    **结论**：若 $\Gamma\vdash A$，则 $\Gamma\models A$。$\square$

!!! abstract "定理 5.2（完全性定理）"
    若 $\Gamma\models A$，则 $\Gamma\vdash A$。等价地：每个重言式都是 $\mathrm{L}$ 的定理。

??? note "证明"
    **要证**：$\Gamma\models A$ 蕴含 $\Gamma\vdash A$；等价地（取逆否）证：若 $\Gamma\nvdash A$，则存在赋值 $v$ 使 $\Gamma$ 全真而 $v(A)=0$。

    **已知**：反证律（定理 3.3）；公理模式 (A1)(A3) 与规则 MP（定义 2.1）；公式集与命题变元集可数（[预备知识](preliminaries.md) §3）；公式上的结构归纳（§1.1）；赋值规则（定理 4.2）。

    **第一步（把 $\neg A$ 挂进假设集，得到相容集）**：称 $\Gamma$ **相容**（consistent），若不存在 $B$ 使 $\Gamma\vdash B$ 且 $\Gamma\vdash\neg B$。若 $\Gamma\cup\{\neg A\}$ 不相容，则有 $B$ 使 $\Gamma\cup\{\neg A\}\vdash B$ 且 $\Gamma\cup\{\neg A\}\vdash\neg B$；由反证律得 $\Gamma\vdash A$，矛盾。故它相容。

    **第二步（Lindenbaum：扩充为极大相容集）**：把全体公式排成 $D_0,D_1,\dots$，令 $\Delta_0=\Gamma\cup\{\neg A\}$；在 $\Delta_n\cup\{D_n\}$ 相容时取 $\Delta_{n+1}=\Delta_n\cup\{D_n\}$，否则取 $\Delta_{n+1}=\Delta_n\cup\{\neg D_n\}$，最后令 $\Delta=\bigcup_n\Delta_n$。若否则分支上 $\Delta_n\cup\{\neg D_n\}$ 不相容，则反证律给出 $\Delta_n\vdash D_n$，使 $\Delta_n\cup\{D_n\}$ 相容，矛盾。任一证明只用有限多条假设，故 $\Delta$ 相容；构造决定每个公式，故 $D$ 与 $\neg D$ 恰有一个属于 $\Delta$。

    **第三步（用 $\Delta$ 造赋值）**：令 $v(p_i)=1$ 当且仅当 $p_i\in\Delta$。对 $D$ 的结构归纳证明 $v(D)=1$ 当且仅当 $D\in\Delta$：变元处由定义；否定处用极大性；蕴涵处要两条性质：

    - (i) **MP 封闭**：$D\in\Delta$ 且 $D\to E\in\Delta$ 蕴含 $E\in\Delta$。否则 $\neg E\in\Delta$，由 $D$ 与 $D\to E$ 经 MP 得 $\Delta\vdash E$，与相容性冲突。
    - (ii) **缺前件就补后件**：$D\notin\Delta$ 时 $\neg D\in\Delta$；由 (A1) 实例 $\neg D\to(\neg E\to\neg D)$ 与 (A3) 实例 $(\neg E\to\neg D)\to(D\to E)$，两次 MP 得 $D\to E\in\Delta$。

    于是，若 $D\to E\in\Delta$，则 $D\in\Delta$ 时由 (i) 得 $E\in\Delta$，$D\notin\Delta$ 时 $v(D)=0$，故 $v(D\to E)=1$。反之若 $v(D\to E)=1$，则 $v(D)=0$ 时由 (ii) 得 $D\to E\in\Delta$，$v(E)=1$ 时由 $E\in\Delta$、$E\to(D\to E)$ 与 (i) 得 $D\to E\in\Delta$。

    **第四步（读出反例）**：由第三步，$v$ 使 $\Delta$ 中每个公式为真；$\Delta\supseteq\Gamma$，故 $v$ 使 $\Gamma$ 全真；又 $\neg A\in\Delta$ 给出 $v(A)=0$。故 $\Gamma\not\models A$。

    **结论**：若 $\Gamma\nvdash A$ 则 $\Gamma\not\models A$，取逆否即得 $\Gamma\models A$ 蕴含 $\Gamma\vdash A$；等价地，每个重言式都是 $\mathrm{L}$ 的定理。$\square$

可靠性加完全性给出 $\Gamma\vdash A\iff\Gamma\models A$：于是判定 $\vdash A$ 只需列真值表。

## 6. 范式与运算的完全组

每个公式在赋值下给出一个真值函数；$n$ 个变元的真值函数共 $2^{2^n}$ 个。范式给出统一表达，完全组讨论联结词的表达力。

!!! abstract "定义 6.1（等值、极小项与范式）"
    若对一切赋值 $v$ 都有 $v(A)=v(B)$，称 $A$ 与 $B$ **等值**（equivalent），记作 $A\simeq B$。

    设公式 $A$ 的变元恰为 $p_{i_1},\dots,p_{i_n}$。若每个 $\ell_j$ 是 $p_{i_j}$ 或 $\neg p_{i_j}$，则称 $\ell_1\land\cdots\land\ell_n$ 为 $A$ 的一个**极小项**，称 $\ell_1\lor\cdots\lor\ell_n$ 为 $A$ 的一个**极大项**。形如 $M_1\lor\cdots\lor M_k$（每个 $M_i$ 是极小项）的公式称为**析取范式**（disjunctive normal form），形如 $N_1\land\cdots\land N_k$（每个 $N_i$ 是极大项）的公式称为**合取范式**（conjunctive normal form）；空析取约定为 $\neg(p_0\to p_0)$，空合取约定为 $p_0\to p_0$。

!!! abstract "命题 6.2（等值替换与对偶律）"
    (1) 若 $A\simeq B$，且 $C'$ 是把 $C$ 中若干处 $A$ 替换为 $B$ 所得的公式，则 $C\simeq C'$。

    (2) $\neg(A\land B)\simeq\neg A\lor\neg B$，$\neg(A\lor B)\simeq\neg A\land\neg B$，$\neg(A\to B)\simeq A\land\neg B$。

??? note "证明"
    **要证**：(1) 等值替换保持等值；(2) 三条对偶律。

    **已知**：定义 6.1、1.1、1.2。

    **第一步（(1) 对 $C$ 的结构归纳）**：取任意赋值 $v$。若替换发生在 $C$ 的顶层，则 $C=A$、$C'=B$，由 $A\simeq B$ 得 $v(C)=v(C')$。否则替换都在真子公式中：$C$ 为变元时无替换（$C'=C$）；$C=\neg D$ 时由归纳假设 $v(D)=v(D')$ 与 $v(\neg D)=1-v(D)$；$C=D\to E$ 时同理。故 $C\simeq C'$。

    **第二步（(2) 比较真值条件）**：在任一赋值下，三式两边分别为真当且仅当“$A,B$ 不同时为真”“$A,B$ 都假”“$A$ 真而 $B$ 假”，故各自等值。$\square$

!!! abstract "定理 6.3（范式存在性）"
    每个公式都等值于一个析取范式，也等值于一个合取范式。

??? note "证明"
    **要证**：对任意公式 $A$，存在析取范式 $D$ 与合取范式 $C$ 使 $A\simeq D$ 且 $A\simeq C$。

    **已知**：定义 6.1、1.2；$A$ 的变元恰为 $p_{i_1},\dots,p_{i_n}$，$n\ge1$。

    **第一步（析取范式）**：对每个使 $A$ 取 $1$ 的赋值 $\sigma$，令 $M_\sigma$ 在 $\sigma(p)=1$ 处取 $p$、在 $\sigma(p)=0$ 处取 $\neg p$；它是极小项，恰在 $\sigma$ 下为真。令 $D$ 为所有 $M_\sigma$ 的析取（无真赋值时取空析取）。在任一赋值 $\tau$ 下 $D$ 真当且仅当 $\tau(A)=1$，故 $A\simeq D$。

    **第二步（合取范式）**：对每个使 $A$ 取 $0$ 的赋值 $\sigma$，令 $N_\sigma$ 在 $\sigma(p)=1$ 处取 $\neg p$、在 $\sigma(p)=0$ 处取 $p$；它是极大项，恰在 $\sigma$ 下为假。令 $C$ 为所有 $N_\sigma$ 的合取（无假赋值时取空合取）。在任一赋值 $\tau$ 下 $C$ 假当且仅当 $\tau(A)=0$，故 $A\simeq C$。

    **结论**：$A\simeq D$ 且 $A\simeq C$。$\square$

!!! abstract "定义 6.4（运算的完全组）"
    若每个真值函数都可由只含该集合中联结词的公式表示，称该集合为**运算的完全组**（functionally complete set）。

!!! abstract "命题 6.5（完全组）"
    $\{\neg,\to\}$、$\{\neg,\land\}$、$\{\neg,\lor\}$ 与 $\{\uparrow\}$（$A\uparrow B:=\neg(A\land B)$，NAND）都是运算的完全组；$\{\land,\lor\}$ 与 $\{\to\}$ 不是。

??? note "证明"
    **要证**：上述四个集合完全，另两个不完全。

    **已知**：定义 6.4、6.3、1.1。

    **第一步（$\{\neg,\to\}$ 完全）**：由定理 6.3 的构造，任一真值函数可由只含 $\neg,\land,\lor$ 的公式表示；而 $\land,\lor$ 是 $\neg,\to$ 的缩写，故完全。

    **第二步（$\{\neg,\land\}$、$\{\neg,\lor\}$ 完全）**：$A\lor B\simeq\neg(\neg A\land\neg B)$、$A\to B\simeq\neg(A\land\neg B)$ 说明 $\{\neg,\land\}$ 可表示 $\lor,\to$；$A\land B\simeq\neg(\neg A\lor\neg B)$、$A\to B\simeq\neg A\lor B$ 说明 $\{\neg,\lor\}$ 可表示 $\land,\to$。故都完全。

    **第三步（$\{\uparrow\}$ 完全）**：$\neg A\simeq A\uparrow A$、$A\to B\simeq A\uparrow(B\uparrow B)$，故完全。

    **第四步（$\{\land,\lor\}$、$\{\to\}$ 不完全）**：只含 $\land,\lor$ 的公式在全 $1$ 赋值下为 $1$（结构归纳：$1\land1=1\lor1=1$）；只含 $\to$ 的公式在该赋值下也为 $1$（$1\to1=1$）。而 $\neg A$ 在 $A=1$ 时为 $0$，故两者都不能表示 $\neg A$。

    **结论**：结论如上。$\square$

## 例题

!!! example "例 7.1（求析取范式）"
    视 $A,B$ 为命题变元，把 $A\leftrightarrow B$ 化为析取范式，并说明它在什么赋值下为真。

??? note "解答"
    按缩写展开：$A\leftrightarrow B$ 即 $(A\to B)\land(B\to A)$，而 $A\to B\simeq\neg A\lor B$、$B\to A\simeq\neg B\lor A$，故

    $$A\leftrightarrow B\simeq(\neg A\lor B)\land(\neg B\lor A)\simeq(\neg A\land\neg B)\lor(A\land B),$$

    其中第二步用分配律展开并删去矛盾项 $\neg A\land A$、$B\land\neg B$。右端就是析取范式，两个极小项分别对应“$A,B$ 同假”与“$A,B$ 同真”两种赋值。$\square$

!!! example "例 7.2（证明的机械化）"
    设 $\Gamma=\{A\to B,\ \neg B\}$。证明 $\Gamma\vdash\neg A$。

??? note "解答"
    用归谬律（定理 3.3）：在 $\Gamma\cup\{A\}$ 下，由 $A$ 与 $A\to B$ 经 MP 得 $B$，又 $\Gamma$ 给出 $\neg B$，于是得到一对矛盾 $B,\neg B$。故 $\Gamma\cup\{A\}\vdash B$ 且 $\Gamma\cup\{A\}\vdash\neg B$，由归谬律得 $\Gamma\vdash\neg A$。这正是“否定后件”推理（modus tollens）。$\square$

## 习题

1. 判断 $\bigl(A\to(B\to C)\bigr)\to\bigl((A\to B)\to(A\to C)\bigr)$ 是否为重言式，并指出它就是哪条公理。
2. 叙述演绎定理证明中“MP 步骤”的处理方式，并说明为什么这一步必须用到 (A2)；若把 (A2) 换成更弱的模式，演绎定理会失去什么？
3. 把 $\neg(A\land B)\lor C$ 化为合取范式。
4. 证明 $\{\land,\lor\}$ 不是运算的完全组，即不存在只含这两个联结词的公式等值于 $\neg A$。

??? note "习题答案"
    **1.** 是重言式：设 $(A\to(B\to C))$ 与 $A\to B$ 都真。若 $A$ 真，则由 $A\to B$ 得 $B$，再由前件得 $C$，故 $A\to C$ 真；所以后件 $(A\to B)\to(A\to C)$ 真。它正是公理模式 (A2)，因此也是定理。

    **2.** 设 $B_i$ 由 $B_j$ 与 $B_k=B_j\to B_i$ 经 MP 得到。归纳假设给出 $\Gamma\vdash A\to B_j$ 与 $\Gamma\vdash A\to(B_j\to B_i)$，但两者不能直接 MP（后件不匹配）；必须插入 (A2) 的实例

    $$\bigl(A\to(B_j\to B_i)\bigr)\to\bigl((A\to B_j)\to(A\to B_i)\bigr)$$

    才能把它们拼成 $A\to B_i$。若削弱 (A2)，归纳步骤无法闭合，$\Gamma\cup\{A\}\vdash B$ 将不再蕴含 $\Gamma\vdash A\to B$。

    **3.** 由对偶律，$\neg(A\land B)\simeq\neg A\lor\neg B$，故原式等值于 $\neg A\lor\neg B\lor C$。它是单个极大项，故合取范式就是它本身。

    **4.** 对公式作结构归纳可证：只含 $\land,\lor$ 的公式在“全 1 赋值”下取值为 $1$，因为 $1\land1=1$、$1\lor1=1$，命题变元在该赋值下也取 $1$。而 $\neg A$ 在全 1 赋值下为 $0$，故不可能等值。

## 相关页面

- 前置：[预备知识：集合、Peano 公理与可数集](preliminaries.md)
- 后续：[谓词演算](predicate.md)、[形式算术与递归函数](formal-arithmetic.md)、[递归论：递归函数与可计算性](recursion-theory.md)、[不完备性定理](incompleteness.md)
- 本区目录：[数理逻辑](index.md)
- 计算视角：[NP 完全性](../../cs/algo/topics/np.md)（SAT 与可满足性）、[数制、编码与逻辑代数](../../electronics/digital/number-systems.md)（逻辑代数与对偶原理）
- 附录：[符号表](../../appendix/notation.md)

</details>

---

### 9. 形式逻辑｜真值函数逻辑

- **页面**：[真值函数逻辑](../docs/math/logic-formal/tfl.md)
- **审阅结论**：**通过**
- **选页理由**：选真值函数逻辑页，覆盖符号化、五个联结词、语义概念、真值表判定与功能完备性。
- **篇幅**：11,175 → 10,027 字符（重写后为原页的 89.7%）
- **清晰**：从对象语言到语义概念再到判定法的顺序自然，unless 与排他或的符号化例子很具体。
- **简洁**：11,175 → 10,027 字符（89.7%），3 例 3 题，删去重复译文提示后仍保持完整。
- **合理**：符合形式逻辑模板；真值表判定与功能完备性证明均可核查，术语使用统一。
- **建议**：
  1. §5 可补一个用 NAND（或 NOR）单独表达 $\neg,\land,\lor$ 的短例，和定理 5.2 的构造直接呼应。
  2. 若课堂时间有限，可把 §1 的部分符号化示例移到习题，给功能完备性留下更多篇幅。

<details>
<summary>展开重写后的完整页面（243 行，10,027 字符）</summary>

# 真值函数逻辑

真值函数逻辑（truth-functional logic，TFL）研究只由联结词真值条件决定的推理：一个论证是否有效，与句子内容的含义无关，只取决于其中联结词的搭配方式。本页先给出 TFL 的句子与符号化，再用真值指派和真值表定义重言式与语义蕴涵，继而给出真值表判定流程，最后讨论功能完备性。

!!! tip "前置与后续"
    前置：无；集合与归纳法背景见[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)。后续：[一阶逻辑与自然演绎](fol.md)；形式系统与元定理见[命题演算](../logic/propositional.md)与[不完备性定理](../logic/incompleteness.md)。

## 1. 对象语言与符号化

论证“外面在下雨；如果外面在下雨，那么 Jenny 很痛苦；所以 Jenny 很痛苦”中，各句的真假只由其中句字母的真值与联结词的搭配决定，因此先把整句拆成句字母和五个联结词。

!!! abstract "定义 1.1（TFL 的句子）"
    TFL 的符号包括**句字母**（sentence letters）$A,B,C,\dots$（可带数字下标）、五个联结词 $\neg,\land,\lor,\to,\leftrightarrow$ 与括号。**句子**（sentence）由以下归纳规则生成：

    - 每个句字母是句子；
    - 若 $A$ 是句子，则 $\neg A$ 是句子；
    - 若 $A,B$ 是句子，则 $(A\land B)$、$(A\lor B)$、$(A\to B)$、$(A\leftrightarrow B)$ 是句子；
    - 除此之外没有别的句子。

    构造句子时最后引入的联结词称为**主逻辑运算符**（main logical operator）。$A$ 的构造过程中出现的句子称为 $A$ 的**子句**（subformula），联结词以主运算符身份支配的那部分子句称为它的**辖域**（scope）。

符号化需要一个**符号化键**（symbolization key），例如 $A$：外面在下雨；$C$：Jenny 很痛苦，上述论证即 $A,A\to C\therefore C$；$\therefore$ 读作“所以”，是元语言符号，不属于 TFL。“unless $A$, $B$”译为 $\neg A\to B$；排他或（exclusive or）$A\oplus B$ 译为 $(A\lor B)\land\neg(A\land B)$。

## 2. 真值指派与联结词的真值条件

TFL 句子的真假由句字母的取值与联结词的真值条件逐层决定。

!!! abstract "定义 2.1（真值指派）"
    给每个句字母指派真值 T 或 F 的函数称为一个**真值指派**（valuation）。

!!! abstract "定义 2.2（五个真值函数联结词）"
    **否定**（negation）的规则是：$\neg A$ 真当且仅当 $A$ 假。四个二元联结词**合取**（conjunction）、**析取**（disjunction）、**条件句**（conditional）、**双条件句**（biconditional）的真值条件如下表：

    | $A$ | $B$ | $A\land B$ | $A\lor B$ | $A\to B$ | $A\leftrightarrow B$ |
    | :--: | :--: | :--: | :--: | :--: | :--: |
    | T | T | T | T | T | T |
    | T | F | F | T | F | F |
    | F | T | F | T | T | F |
    | F | F | F | F | T | T |

$\lor$ 是**相容或**（inclusive or）：$A,B$ 都真时 $A\lor B$ 仍真；排他或须用 $\neg,\land,\lor$ 另行定义。

!!! abstract "定义 2.3（真值函数性与实质条件句）"
    一个联结词是**真值函数**（truth-functional）的，当且仅当以它为主运算符的复合句真值被成分句的真值唯一决定。由真值函数联结词构成的条件句 $A\to B$ 称为**实质条件句**（material conditional），只断言“并非 $A$ 真而 $B$ 假”，不表示因果或反事实依赖。

    实质条件句只在 $A$ 真、$B$ 假时为假，故 $A$ 假时一律为真：$A\to B$ 只断言“$A$ 真而 $B$ 假的情形不存在”。但这只是最好的真值函数条件句；反事实条件句的真假不由前后件真值决定，超出 TFL。

!!! abstract "定理 2.1（真值的唯一确定性）"
    设 $v$ 是一个真值指派，$A$ 是任意 TFL 句子。则 $A$ 在 $v$ 下的真值由 $v$ 与 $A$ 的构造唯一确定。

??? note "证明"
    **要证**：对每个 TFL 句子 $A$ 与每个真值指派 $v$，$A$ 在 $v$ 下的真值存在且唯一。
    **已知**：$v$ 已给每个句字母指派唯一的 T 或 F，五个联结词的真值条件固定。

    对 $A$ 的构造作结构归纳。**第一步（基础）**：若 $A$ 是句字母，则 $v$ 直接给出唯一真值。**第二步（归纳）**：若 $A=\neg B$ 且 $B$ 真值唯一，则按否定规则 $\neg B$ 真值唯一；若 $A=(B\circ C)$，其中 $\circ$ 是二元联结词且 $B,C$ 真值唯一，则特征真值表对四种组合各给出唯一输出，故 $A$ 的真值唯一。

    **结论**：故一切 TFL 句子的真值都被 $v$ 唯一确定，可以逐行计算真值表。$\square$

## 3. 语义概念

有了真值指派，论证的有效性与句子的恒真性都可表述为对一切指派的断言。

!!! abstract "定义 3.1（论证与有效性）"
    一个**论证**（argument）由若干**前提**（premises）与一个**结论**（conclusion）组成。若不存在使所有前提为真而结论为假的真值指派，则称该论证**有效**（valid），否则称**无效**（invalid）；使前提全真而结论假的真值指派称为该论证的**反例**（counterexample）。

有效性只关乎“前提真则结论真”的不可能性，与事实真假无关：无效论证可以有真前提和真结论，有效论证也可以有假前提。形式有效性也不等于一切有效性：“雕塑通体绿色，所以它不是通体红色”依赖词义，同形的“雕塑通体绿色，所以它不是通体发亮”却无效。TFL 只刻画由联结词决定的推理。

!!! abstract "定义 3.2（重言式、语义蕴涵与逻辑等价）"
    设 $A,B,A_1,\dots,A_n,C$ 是 TFL 句子：

    - **重言式**（tautology）：$A$ 在每个真值指派下都真；
    - **矛盾式**（contradiction）：$A$ 在每个真值指派下都假；
    - **偶然句**（contingent sentence）：$A$ 既非重言式也非矛盾式；
    - **语义蕴涵**（semantically entail）：$A_1,\dots,A_n\models C$，即不存在使所有 $A_i$ 真而 $C$ 假的真值指派；
    - **逻辑等价**（logically equivalent）：$A\equiv B$，即 $A,B$ 在每一真值指派下真值相同。

    左侧为空的 $\models C$ 表示 $C$ 是重言式。

$\to$ 是 TFL 的联结词，$A\to B$ 仍是 TFL 句子；$\models$ 是元语言符号，$A\models B$ 是关于句子的断言。$A\models B$ 成立时 $A\to B$ 是重言式，但“$A\models B$”不是 TFL 句子。

!!! abstract "命题 3.1（条件句的析取表示）"
    对任意 TFL 句子 $A,B$，$A\to B$ 与 $\neg A\lor B$ 逻辑等价。

??? note "证明"
    **要证**：对每个真值指派，$A\to B$ 与 $\neg A\lor B$ 的真值相同。
    **已知**：$A,B$ 的四种组合穷尽所有可能。

    按四种组合逐一检查。**第一步**：$A$ 真、$B$ 真时，$A\to B$ 真，$\neg A$ 假而 $\neg A\lor B$ 真。**第二步**：$A$ 真、$B$ 假时，两式都假。**第三步**：$A$ 假时，无论 $B$ 真假，$A\to B$ 与 $\neg A\lor B$ 都真。

    **结论**：四种组合下两式真值完全一致，故它们等价。$\square$

!!! abstract "定理 3.1（重言式与语义蕴涵）"
    对任意 $n\ge 1$ 与 TFL 句子 $A_1,\dots,A_n,C$，$A_1,\dots,A_n\models C$ 当且仅当 $(A_1\land\cdots\land A_n)\to C$ 是重言式。

??? note "证明"
    **要证**：两个方向——前提语义蕴涵结论时相应条件句是重言式，反之亦然。
    **已知**：$\models$ 与重言式都只涉及真值指派。

    **第一步（必要性）**：设 $A_1,\dots,A_n\models C$。若指派 $v$ 使所有 $A_i$ 真，则由定义 $v$ 使 $C$ 真，条件句真；若某个 $A_i$ 假，则合取假，条件句仍真。故条件句在一切指派下真。

    **第二步（充分性）**：设 $(A_1\land\cdots\land A_n)\to C$ 是重言式。若 $v$ 使所有 $A_i$ 真，则合取真，由条件句真得 $C$ 真，即 $A_1,\dots,A_n\models C$。

    **结论**：两个方向都成立，故等价。$\square$

## 4. 真值表判定与反例

句字母只有有限个，语义概念可以机械化检查：枚举它们的全部真值指派即可。

!!! abstract "定义 4.1（完备真值表与部分真值表）"
    含 $n$ 个句字母的句子，其**完备真值表**（complete truth table）有 $2^n$ 行，每行对应一个真值指派；列按子句由内向外排列，最后标出主运算符那一列。只列部分行的表称为**部分真值表**（partial truth table），推翻重言式或有效性时找出相应一行即可。

例如 $(H\land I)\to H$ 的完备表有四行：

| $H$ | $I$ | $H\land I$ | $(H\land I)\to H$ |
| :--: | :--: | :--: | :--: |
| T | T | T | T |
| T | F | F | T |
| F | T | F | T |
| F | F | F | T |

最后一列全为 T，故它是重言式。

!!! abstract "定理 4.1（真值表判定法）"
    设前提 $A_1,\dots,A_n$ 与结论 $C$ 共含 $m$ 个句字母。论证 $A_1,\dots,A_n\therefore C$ 有效，当且仅当其完备真值表的 $2^m$ 行中没有一行使所有前提真而结论假。

??? note "证明"
    **要证**：真值表没有“前提真、结论假”的行，当且仅当论证有效。
    **已知**：完备表对 $m$ 个句字母枚举全部 $2^m$ 个真值指派，每行恰对应一个指派。

    **第一步**：由定理 2.1，每行唯一确定每个前提与结论的真值，故表中有“前提全真而结论假”的行当且仅当存在反例。**第二步**：没有这样的行即不存在反例，这正是有效性的定义。

    **结论**：真值表的行与指派一一对应，故判定条件与有效性定义等价。$\square$

判定时先符号化、找出全部句字母，列出完备真值表，检查是否存在“前提真、结论假”的行：存在则是反例、论证无效，否则论证有效。这里有一个不对称：**证明无效只需一个反例，证明有效必须覆盖全部指派**。

例如，前提 $\neg L\to(J\lor L)$ 与 $\neg L$、结论 $J$：由 $\neg L$ 真知 $L$ 假，此时 $\neg L\to(J\lor L)$ 的真值等于 $J$；两前提同时为真只在 $J$ 真、$L$ 假一行，该行结论 $J$ 也真，故论证有效。而 $A\to B,B\therefore A$ 取 $A$ 假、$B$ 真即为反例。

句字母一多，真值表按 $2^n$ 膨胀，这引出自然演绎与下一节的表达力问题。

## 5. 功能完备性

真值表随句字母数指数增长，能否用更少的联结词表达全部真值函数？

!!! abstract "定义 5.1（联合功能完备）"
    一组联结词**联合功能完备**（jointly functionally complete），当且仅当对任意 $n$ 元真值函数（任意 $2^n$ 行的真值表），都存在只含这些联结词与句字母的句子，其真值表与该函数一致。

!!! abstract "定理 5.1（功能完备性定理）"
    TFL 的五个联结词联合功能完备；更强地，$\{\neg,\land,\lor\}$ 已经联合功能完备。

??? note "证明"
    **要证**：任给 $n\ge 1$ 元真值函数 $f$，都能用只含 $\neg,\land,\lor$ 的句子表达。
    **已知**：$f$ 的真值表有 $2^n$ 行。

    **第一步**：若 $f$ 在所有行取 F，取 $D=A\land\neg A$（$A$ 为任一句字母），它在一切指派下假，与 $f$ 一致。**第二步**：否则，对每一使 $f$ 取 T 的行 $r$ 构造**合取子句** $D_r$：行中句字母 $X$ 取 T 写 $X$，取 F 写 $\neg X$，用 $\land$ 连接；$D_r$ 恰在 $r$ 下真。**第三步**：把所有 $D_r$ 用 $\lor$ 连接得 $D$。使 $f$ 取 T 的指派使相应 $D_r$ 真，故 $D$ 真；使 $f$ 取 F 的指派与每个使 $f$ 取 T 的行至少在一个句字母上不同，故所有 $D_r$ 假，$D$ 假。

    **结论**：$D$ 的真值表恰为 $f$，故 $\{\neg,\land,\lor\}$ 联合功能完备，五个联结词也联合功能完备。$\square$

!!! abstract "定理 5.2（$\{\neg,\land\}$ 的功能完备性）"
    仅用 $\neg$ 与 $\land$ 就能表达一切真值函数。

??? note "证明"
    **要证**：由定理 5.1，只需证每个 $\{\neg,\land,\lor\}$ 句子都有等价的 $\{\neg,\land\}$ 句子。
    **已知**：$\lor$ 可由 $\neg,\land$ 定义：$(A\lor B)\equiv\neg(\neg A\land\neg B)$。

    对句子的构造作归纳，设归纳假设给出 $E'\equiv E$、$F'\equiv F$：句字母取 $D'=D$；$D=\neg E$ 时取 $D'=\neg E'$；$D=(E\land F)$ 时取 $D'=(E'\land F')$；$D=(E\lor F)$ 时取 $D'=\neg(\neg E'\land\neg F')$。各情形都有 $D'\equiv D$。

    **结论**：每个 $\{\neg,\land,\lor\}$ 句子都能改写成 $\{\neg,\land\}$ 句子，故 $\{\neg,\land\}$ 功能完备。$\square$

!!! abstract "命题 5.1（$\{\lor\}$ 不是功能完备的）"
    设 $X$ 是句字母。不存在只含 $\lor$ 且与 $\neg X$ 等价的句子，故单个 $\lor$ 不能表达一切真值函数。

??? note "证明"
    **要证**：凡只含 $\lor$ 的句子都单调，而 $\neg X$ 不单调，故 $\neg X$ 不可表达。
    **已知**：$v\le v'$ 表示对每个句字母 $Y$，$v(Y)=T$ 蕴含 $v'(Y)=T$；称 $D$ 单调，若 $v\le v'$ 且 $v(D)=T$ 时 $v'(D)=T$；只含 $\lor$ 的句子由句字母经 $\lor$ 逐层构造。

    **第一步（基础）**：若 $D$ 是句字母，$v\le v'$ 与 $v(D)=T$ 推出 $v'(D)=T$，故 $D$ 单调。**第二步（归纳）**：设 $E,F$ 单调，$D=(E\lor F)$。若 $v(D)=T$，不妨设 $v(E)=T$，由单调性 $v'(E)=T$，故 $v'(D)=T$；$v(F)=T$ 同理。**第三步**：取 $v(X)=F$、$v'(X)=T$，则 $v\le v'$，但 $v(\neg X)=T$、$v'(\neg X)=F$，故 $\neg X$ 不单调。

    **结论**：等价要求在所有指派上真值相同，而只含 $\lor$ 的句子不能与不单调的 $\neg X$ 等价。$\square$

单个联结词也能功能完备：**Sheffer 竖**（Sheffer stroke）$A\uparrow B$ 读作“并非二者皆真”，$\neg A\equiv(A\uparrow A)$ 且 $A\lor B\equiv(A\uparrow A)\uparrow(B\uparrow B)$，故 $\{\uparrow\}$ 功能完备；**Peirce 箭头**（Peirce arrow）$A\downarrow B$ 读作“二者皆假”，同理。

## 例题

!!! example "例 1（unless 的两种符号化）"
    用符号化键 $J$：你穿外套；$D$：你会感冒，符号化“除非你穿外套，否则你会感冒”，并用真值表验证两种译法等价。

??? note "解答"
    **译法一**：$\neg J\to D$。**译法二**：$J\lor D$。列真值表：

    | $J$ | $D$ | $\neg J$ | $\neg J\to D$ | $J\lor D$ |
    | :--: | :--: | :--: | :--: | :--: |
    | T | T | F | T | T |
    | T | F | F | T | T |
    | F | T | T | T | T |
    | F | F | T | F | F |

    两列真值完全相同，故 $\neg J\to D\equiv J\lor D$。

!!! example "例 2（用真值表判定论证）"
    判定论证 $A\to B,\neg B\therefore\neg A$ 是否有效；若把结论换成 $A$，结论如何？

??? note "解答"
    列四行真值表：

    | $A$ | $B$ | $A\to B$ | $\neg B$ | $\neg A$ | $A$ |
    | :--: | :--: | :--: | :--: | :--: | :--: |
    | T | T | T | F | F | T |
    | T | F | F | T | F | T |
    | F | T | T | F | T | F |
    | F | F | T | T | T | F |

    两前提同时为真的行只有 $A,B$ 都假一行，该行 $\neg A$ 真，故原论证有效，即**拒取式**（modus tollens）。若结论换成 $A$，该行前提真而 $A$ 假，故新论证无效，反例为 $A,B$ 都假。

!!! example "例 3（用 $\{\neg,\land\}$ 表达排他或）"
    把排他或 $A\oplus B$ 表达为只含 $\neg,\land$ 的句子，并说明它为何符合“二者恰有一个为真”。

??? note "解答"
    先写成 $A\oplus B\equiv(A\lor B)\land\neg(A\land B)$，再用 $A\lor B\equiv\neg(\neg A\land\neg B)$ 消去 $\lor$，得

    $$A\oplus B\equiv\neg(\neg A\land\neg B)\land\neg(A\land B).$$

    验证：$A,B$ 同真时 $\neg(A\land B)$ 假，同假时 $\neg(\neg A\land\neg B)$ 假，故合取都假；一真一假时两个因子都真，合取真。故该式恰在二者之一为真时为真，即排他或。

## 习题

1. 用真值表判定论证 $(P\lor Q)\to R,\neg R\therefore\neg P\land\neg Q$ 是否有效。
2. 证明 $\{\neg,\to\}$ 联合功能完备（提示：用命题 3.1 与 $\neg(A\to\neg B)\equiv A\land B$）。
3. 判定 $(A\to B)\lor(B\to A)$ 是否为重言式，并说明 $(A\to B)\land(B\to A)$ 与 $A\leftrightarrow B$ 是否等价。

??? note "习题答案"
    **1.** 由 $\neg R$ 真知 $R$ 假；要使 $(P\lor Q)\to R$ 真，必须 $P\lor Q$ 假，故 $P,Q$ 都假，于是 $\neg P\land\neg Q$ 真。因此不存在前提真而结论假的行，论证有效；满足两前提的行只有 $P,Q,R$ 全假一行。

    **2.** 由定理 5.1，只需用 $\neg,\to$ 表达 $\lor,\land,\leftrightarrow$：由命题 3.1，$A\lor B\equiv\neg A\to B$；对 $A\to\neg B$ 取否定得 $A\land B\equiv\neg(A\to\neg B)$；又 $A\leftrightarrow B\equiv(A\to B)\land(B\to A)$。再对句子结构归纳即得结论。

    **3.** 是重言式：若 $A\to B$ 假，则 $A$ 真 $B$ 假，此时 $B\to A$ 真；若 $A\to B$ 真，析取也真。第二问：两式等价，$A\leftrightarrow B$ 即双向条件句的合取，两式真值表逐行相同。

## 相关页面

- 后续：[一阶逻辑与自然演绎](fol.md)
- 同区：[形式逻辑](index.md)
- 对照：[命题演算](../logic/propositional.md)、[谓词演算](../logic/predicate.md)
- 元理论：[不完备性定理](../logic/incompleteness.md)
- 基础：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)

</details>

---

### 10. 图论｜图的基本概念

- **页面**：[图的基本概念](../docs/math/graph/basics.md)
- **审阅结论**：**通过**
- **选页理由**：选开篇概念奠基页，6 节覆盖图与子图、度与握手、同构、路与圈、二部图、邻接矩阵。
- **篇幅**：8,390 → 7,537 字符（重写后为原页的 89.8%）
- **清晰**：定义、定理与反例都短而准确，语言适合作为后续图论页面的公共入口。
- **简洁**：8,390 → 7,537 字符（89.8%）；6 个随堂/综合例题和 4 道习题对基础页略多，但每道都很短。
- **合理**：符合本课程定义—定理—证明—解读的模板；证明与条件均可核查。
- **建议**：
  1. 例 1.1 与例 2.1 很简短，可合并或降为正文自检；保留例 2.2、例 3.1 与两道综合例即可让页面更轻。
  2. 例 2.2 用 Havel–Hakimi 判定但未说明其正确性，建议补一句算法依据或改为“按该算法操作后验证”的交叉引用。

<details>
<summary>展开重写后的完整页面（214 行，7,537 字符）</summary>

# 图的基本概念

图论把关系抽象成顶点与边。本页覆盖图与子图、度与握手定理、同构、路与圈、二部图与邻接矩阵，并为后续的树、连通性与匹配提供共同语言。除特别说明外均讨论简单图，其他图型只作变体。

!!! tip "前置与后续"
    前置：无；只需[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)。后续：[树与生成树](trees.md)、[图的连通性](connectivity.md)；算法视角见[图的表示与遍历](graph-basic.md)。

## 1. 图与子图

图以顶点与边编码联系。

!!! abstract "定义 1.1（图）"
    一个**图**（graph）是有序对 $G=(V,E)$，其中 $V$ 是非空有限集，称为**顶点集**（vertex set）；$E$ 是由 $V$ 中元素的无序对（允许 $u=v$，且可重复）组成的族，称为**边集**（edge set）。记 $n=|V|$、$m=|E|$，分别称为**阶**（order）与**规模**（size）。

    若 $e=\{u,v\}\in E$，记 $e=uv$；称 $u,v$ 为 $e$ 的**端点**（endpoint），$u$ 与 $v$ **相邻**（adjacent），$e$ 与 $u$ **关联**（incident）。$u=v$ 时称 $e$ 为**环**（loop）；若 $E$ 没有重复元素且不含环，则称 $G$ 为**简单图**（simple graph）。$n=1$ 的简单图称为**平凡图**（trivial graph），$E=\varnothing$ 时称为**无边图**（edgeless graph）。

- **多重图**（multigraph）：允许多条**重边**（multiple edges）；
- **伪图**（pseudograph）：在多重图的基础上允许**环**；
- **有向图**（digraph）：边是有序对 $(u,v)$，称为**弧**（arc），详见[有向图](digraph.md)。

!!! abstract "定义 1.2（完全图与补图）"
    任意两顶点均相邻的 $n$ 阶简单图称为**完全图**（complete graph），记作 $K_n$。对简单图 $G=(V,E)$，以 $V$ 的二元子集中不属于 $E$ 者为边集的简单图称为 $G$ 的**补图**（complement），记作 $\overline{G}$。

$K_n$ 有 $\binom{n}{2}$ 条边，且补图把相邻与不相邻互换。

!!! abstract "定义 1.3（子图）"
    设 $G=(V,E)$，$H=(W,F)$。若 $W\subseteq V$ 且 $F\subseteq E$，则称 $H$ 为 $G$ 的**子图**（subgraph），记作 $H\subseteq G$。若 $W=V$，称 $H$ 为**生成子图**（spanning subgraph）；若 $F$ 恰为 $E$ 中两端点都在 $W$ 内的全部边，称 $H$ 为**诱导子图**（induced subgraph），记作 $G[W]$。

删去顶点集 $S$ 及关联边所得诱导子图记作 $G-S$；删去边集 $T$ 所得生成子图记作 $G-T$。

!!! example "例 1.1"
    $K_5$ 有多少条边？它的补图是什么？$K_5$ 有多少个生成子图？

??? note "解答"
    边数为 $\binom{5}{2}=10$；补图为 $5$ 阶无边图。

    生成子图共 $2^{10}=1024$ 个。

## 2. 顶点的度与握手定理

度编码局部连接数，求和得全局约束。

!!! abstract "定义 2.1（邻域与度）"
    设 $G=(V,E)$，$v\in V$。与 $v$ 相邻的顶点集合称为 $v$ 的**邻域**（neighborhood），记作 $N(v)$；与 $v$ 关联的边数称为 $v$ 的**度**（degree），记作 $\deg(v)$（环按贡献 $2$ 计）。

    $\delta(G)=\min_v\deg(v)$ 与 $\Delta(G)=\max_v\deg(v)$ 分别称为 $G$ 的**最小度**与**最大度**。若各顶点度数均为 $k$，称 $G$ 为 **$k$-正则图**（$k$-regular graph）。各点度数按非增次序排列所得序列称为 $G$ 的**度序列**（degree sequence）。

!!! abstract "定理 2.1（握手定理）"
    对任意图 $G=(V,E)$，有

    $$\sum_{v\in V}\deg(v)=2m.$$

??? note "证明"
    **要证**：对任意图 $G=(V,E)$，各顶点度数之和为边数的两倍。

    用**双重计数**：非环边在两端点各计一次，环按约定计 $2$，故每条边恰贡献 $2$，于是 $\sum_{v\in V}\deg(v)=2m$。$\square$

!!! abstract "推论 2.2（奇度顶点的个数）"
    任一图中，度为奇数的顶点个数为偶数。

??? note "证明"
    **要证**：任一图 $G=(V,E)$ 中度为奇数的顶点个数为偶数。

    设 $V_o$ 为奇度顶点集，则 $\sum_{v\in V_o}\deg(v)=2m-\sum_{v\notin V_o}\deg(v)$ 为偶数；奇数个奇数之和为奇数，故 $|V_o|$ 为偶数。$\square$

!!! example "例 2.1（握手问题）"
    晚会上朋友之间互相握手。证明：握过奇数次手的人数为偶数。

??? note "解答"
    以人为顶点、握手为边（允许多重边）；握手次数即度，由推论 2.2 得证。$\square$

!!! example "例 2.2（度序列判定）"
    序列 $(3,3,2,2,2)$ 是否为某个简单图的度序列？

??? note "解答"
    用 Havel–Hakimi 算法：降序后取最大度 $d$，删去它并让其后 $d$ 个度各减 $1$，再降序排列：

    $$(3,3,2,2,2)\longrightarrow(2,2,1,1)\longrightarrow(1,1,0)\longrightarrow(0,0).$$

    过程终止于全零序列，故它是某个简单图的度序列；出现负数则不可。

## 3. 同构

同构即结构相同。

!!! abstract "定义 3.1（同构）"
    设 $G=(V,E)$，$H=(W,F)$。若存在双射 $\varphi:V\to W$，使得

    $$uv\in E\iff \varphi(u)\varphi(v)\in F,$$

    则称 $G$ 与 $H$ **同构**（isomorphic），记作 $G\cong H$；$\varphi$ 称为**同构映射**（isomorphism）。

在双射下保持的量称为**同构不变量**（isomorphism invariant）。

!!! example "例 3.1"
    $K_{3,3}$（两侧各 $3$ 点、异侧全连的 $6$ 阶图）与三棱柱图（两个三角形按对应顶点相连）都是 $6$ 阶 $3$-正则图，它们同构吗？

??? note "解答"
    不同构：$K_{3,3}$ 中任一顶点的邻域内无边，三棱柱图中每个顶点的邻域内都有边；邻域内部的边数是同构不变量。

## 4. 路、圈与连通

把“走到”抽象为途径。

!!! abstract "定义 4.1（途径、迹、路、圈）"
    设 $G=(V,E)$。一条**途径**（walk）是顶点与边的交替序列 $v_0e_1v_1\cdots e_kv_k$，其中 $e_i=v_{i-1}v_i\in E$。边互不相同的途径称为**迹**（trail），顶点互不相同的途径称为**路**（path）；若 $v_0=v_k$ 且 $v_0,\dots,v_{k-1}$ 互不相同（$k\ge3$），称该途径为**圈**（cycle），$k$ 为圈长。

    若 $u,v$ 之间有路，称二者**连通**（connected）；连通关系是 $V$ 上的等价关系，其等价类称为**连通分量**（connected component）。只有一个连通分量的图称为**连通图**（connected graph）。$u,v$ 间最短路（边数最少的路）的长度称为**距离**（distance），记作 $d(u,v)$；连通图中 $\max_{u,v}d(u,v)$ 称为**直径**（diameter）。

!!! abstract "定理 4.1（最小度与圈）"
    若 $\delta(G)\ge2$，则 $G$ 含圈。

??? note "证明"
    **要证**：若 $G$ 的每个顶点度数都至少为 $2$，则 $G$ 中存在圈。

    取最长路 $P=v_0v_1\cdots v_k$。$v_0$ 的邻点都在 $P$ 上，否则可延长；由 $\deg(v_0)\ge2$，$v_0$ 还有邻点 $v_i$（$i\ge2$），于是 $v_0v_1\cdots v_iv_0$ 构成圈。$\square$

!!! abstract "定理 4.2（补图的连通性）"
    若 $G$ 不连通，则 $\overline{G}$ 连通。

??? note "证明"
    **要证**：若 $G$ 不连通，则 $\overline{G}$ 中任意两顶点之间有路。

    不同分量间的两点在 $G$ 中不相邻，故在 $\overline{G}$ 中相邻；同分量内的两点 $x,y$ 取另一分量中的 $z$，有 $xz,zy\in E(\overline{G})$，故 $x\to z\to y$ 是路。故 $\overline{G}$ 连通。$\square$

## 5. 二部图

顶点分两类，边跨两类。

!!! abstract "定义 5.1（二部图）"
    若 $V$ 可划分为两个子集 $X,Y$，使得每条边都有一个端点在 $X$、另一个在 $Y$，则称 $G$ 为**二部图**（bipartite graph），$(X,Y)$ 称为一个**二部划分**（bipartition），记作 $G=(X,Y;E)$。若 $X$ 中每个顶点与 $Y$ 中每个顶点都相邻，称 $G$ 为**完全二部图**（complete bipartite graph），记作 $K_{|X|,|Y|}$。

!!! abstract "定理 5.1（二部图的奇圈刻画）"
    图 $G$ 是二部图，当且仅当 $G$ 不含**奇圈**（odd cycle）。

??? note "证明（必要性）"
    **要证**：若 $G$ 是二部图，则 $G$ 不含奇圈。

    设 $G=(X,Y;E)$，$C=v_0v_1\cdots v_kv_0$ 是圈。沿圈行走时顶点在 $X,Y$ 间交替，故 $k$ 为偶数。$\square$

??? note "证明（充分性）"
    **要证**：若 $G$ 不含奇圈，则 $G$ 是二部图。

    不妨设 $G$ 连通。任取 $v\in V$，令 $X$ 为与 $v$ 距离为偶数的顶点集、$Y$ 为距离为奇数的顶点集。若边 $uw$ 两端同属 $X$（同属 $Y$ 同理），则 $d(v,u)$ 与 $d(v,w)$ 同奇偶，$v$ 到 $u$、$w$ 到 $v$ 的最短路与 $uw$ 拼成奇闭途径，其中必含奇圈，矛盾。故每条边都跨接 $X$ 与 $Y$，$G$ 是二部图。$\square$

判定时从任一点做广度优先搜索（breadth-first search，BFS）并交替二染色，发现同色顶点相邻即非二部图；Hall 与 König–Egerváry 定理见[匹配理论](matching.md)。

## 6. 图的矩阵表示

矩阵编码图的结构。

!!! abstract "定义 6.1（邻接矩阵与关联矩阵）"
    设 $G$ 的顶点为 $v_1,\dots,v_n$，边为 $e_1,\dots,e_m$。**邻接矩阵**（adjacency matrix）$A=(a_{ij})$ 中 $a_{ij}$ 为连接 $v_i$ 与 $v_j$ 的边数；**关联矩阵**（incidence matrix）$B=(b_{ij})$ 中 $b_{ij}=1$ 当且仅当 $v_i$ 与 $e_j$ 关联。

    简单图的 $A$ 是 $0$-$1$ 对称矩阵且对角元为 $0$，并且 $\deg(v_i)=\sum_{j=1}^n a_{ij}$。

!!! abstract "定理 6.1（邻接矩阵的幂）"
    设 $A$ 是 $G$ 的邻接矩阵。对任意 $k\ge1$，$(A^k)_{ij}$ 等于 $G$ 中从 $v_i$ 到 $v_j$ 的长度为 $k$ 的途径数。

??? note "证明"
    **要证**：对每个 $k\ge1$，$(A^k)_{ij}$ 恰等于 $G$ 中从 $v_i$ 到 $v_j$ 的长度为 $k$ 的途径数。

    对 $k$ 归纳。$k=1$ 时 $A_{ij}$ 是 $v_i,v_j$ 间的边数，即长度 $1$ 的途径数。设结论对 $k-1$ 成立，则

    $$(A^k)_{ij}=\sum_{l=1}^n (A^{k-1})_{il}A_{lj}.$$

    右端按倒数第二个顶点 $l$ 分类：长度 $k-1$ 的途径 $v_i\to v_l$ 再接边 $v_lv_j$，正好对应长度 $k$ 的途径。故结论对 $k$ 成立。$\square$

## 例题

!!! example "例 7.1（六人相识问题）"
    证明：任意 $6$ 个人中，总能找到 $3$ 个互相认识的人或 $3$ 个互相不认识的人。

??? note "解答"
    以人为顶点、两人认识为边，得到 $6$ 阶简单图 $G$；要证 $G$ 或 $\overline{G}$ 含三角形。

    任取顶点 $v$，它在 $G$ 与 $\overline{G}$ 中的邻点数之和为 $5$，故至少有一个不小于 $3$。不妨设 $v$ 在 $G$ 中有 $3$ 个邻点 $a,b,c$：若其中有两点相邻，则与 $v$ 构成三角形；否则 $a,b,c$ 在 $\overline{G}$ 中两两相邻。另一情形同理。$\square$

!!! example "例 7.2"
    设 $G$ 为 $n$ 阶简单图，证明 $G$ 与 $\overline{G}$ 至少有一个连通。

??? note "解答"
    若 $G$ 连通，结论已成立；若 $G$ 不连通，由定理 4.2，$\overline{G}$ 连通。$\square$

## 习题

1. 证明：$n$ 阶 $k$-正则图的边数为 $nk/2$，从而 $nk$ 为偶数。
2. 一棵**树**（tree；连通无圈的简单图，边数比顶点数少 $1$）有 $10$ 个 $1$ 度顶点、$4$ 个 $2$ 度顶点，其余为 $3$ 度顶点，求 $3$ 度顶点的个数。
3. 证明：对 $n$ 阶简单图 $G$，$\overline{G}$ 的边数为 $\binom{n}{2}-m$；并判断是否存在 $6$ 阶简单图 $G$ 满足 $G\cong\overline{G}$。
4. 5 个展厅 $1,\dots,5$ 的通道为 $12,13,23,24,34,45,51$。以展厅为顶点、通道为边，求各顶点度数，并判断该图是否连通、是否二部图。

??? note "习题答案"
    **1.** 由握手定理，

    $$nk=\sum_{v\in V}\deg(v)=2m,$$

    故 $m=nk/2$，且 $nk$ 为偶数。

    **2.** 设 $3$ 度顶点个数为 $x$，则 $n=14+x$。树有 $n-1$ 条边，由握手定理

    $$10\cdot1+4\cdot2+3x=2(n-1)=2(13+x),$$

    解得 $x=8$。

    **3.** 补图边数为 $\binom{n}{2}-m$。若 $G\cong\overline{G}$，则 $2m=\binom{n}{2}$，故 $\binom{n}{2}$ 为偶数，等价于 $n\equiv0,1\pmod4$。当 $n=6$ 时 $\binom{6}{2}=15$ 为奇数，故不存在这样的图。

    **4.** 顶点 $1,2,3,4,5$ 的度数依次为 $3,3,3,3,2$，度数之和为 $14=2\cdot7$。图中含 $5$ 圈 $1\to2\to3\to4\to5\to1$，由定理 5.1 不是二部图；各顶点可通过该圈互相到达，故连通。

## 相关页面

- 先修：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)
- 后续：[树与生成树](trees.md)、[图的连通性](connectivity.md)、[平面图](planar.md)、[匹配理论](matching.md)、[图的着色](coloring.md)
- 算法实现：[图的表示与遍历](graph-basic.md)、[最小生成树](../../cs/algo/graph/mst.md)
- 相关：[图矩阵与图空间](graph-matrix.md)

</details>

---

### 11. 概率与随机过程｜Poisson 过程

- **页面**：[Poisson 过程](../docs/math/probability/poisson.md)
- **审阅结论**：**通过**
- **选页理由**：选过程模型页，覆盖 Poisson 过程公理化定义、无穷小刻画、到达间隔、非齐次/复合/稀疏推广。
- **篇幅**：10,683 → 9,604 字符（重写后为原页的 89.9%）
- **清晰**：定义、条件与例子写得规范，例题（到达人数、首车类型、保险累计赔付）都落在具体情境。
- **简洁**：10,683 → 9,604 字符（89.9%），4 例 4 题，压缩释义后更紧凑。
- **合理**：符合概率过程模板的“对象→条件→结论→证明→例”结构；条件概率与条件分布放在 §5，层次合理。
- **建议**：
  1. §1、§3、§4 直接以定义开头，建议各补一句动机（为什么引入非齐次/复合过程），与 §2、§5 的过渡段保持一致。
  2. 定理 2.2 的条件分布公式后可补一句“给定总数的到达时刻次序是均匀/次序统计量”的直觉，帮助读者消化公式。

<details>
<summary>展开重写后的完整页面（229 行，9,604 字符）</summary>

# Poisson 过程

Poisson 过程是描述稀有事件在时间上随机发生的计数模型，电话呼入、粒子到达与事故都可近似刻画。本页给出其公理化定义与无穷小刻画，讨论到达间隔与等待时间，并推广到非齐次、复合与稀疏情形。

!!! tip "前置与后续"
    前置：独立增量、均值与协方差函数（[随机过程引论](basics.md)）。
    后续：[Markov 链](markov-chain.md)、[连续时间 Markov 链与生灭过程](continuous-markov.md)；对照：[Brown 运动](brownian.md)、[平稳过程](stationary.md)。

## 1. 定义与等价刻画

!!! abstract "定义 1.1（Poisson 过程）"
    设 $\lambda>0$。整值过程 $\{N(t),t\ge0\}$ 若满足

    (i) $N(0)=0$；

    (ii) 有独立增量；

    (iii) 对任意 $t>0$、$s\ge0$，$N(s+t)-N(s)\sim\mathrm{Poisson}(\lambda t)$，即

    $$\Pr\{N(s+t)-N(s)=k\}=\frac{(\lambda t)^k}{k!}\mathrm{e}^{-\lambda t},\qquad k=0,1,2,\dots,$$

    则称 $\{N(t)\}$ 为强度（intensity）为 $\lambda$ 的 **Poisson 过程**。

由定义得 $\mathbb{E}N(t)=\operatorname{Var}N(t)=\lambda t$；条件 (iii) 表明过程有平稳增量，$\lambda$ 是单位时间平均事件数，也称速率（rate）。

!!! abstract "定理 1.1（无穷小刻画）"
    设 $\lambda>0$，$\{N(t),t\ge0\}$ 满足 $N(0)=0$，且

    (1) 不交区间上的增量相互独立；

    (2) 增量分布只依赖区间长度；

    (3) $\Pr\{N(t+h)-N(t)\ge1\}=\lambda h+o(h)$；

    (4) $\Pr\{N(t+h)-N(t)\ge2\}=o(h)$。

    则 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程。

??? note "证明"
    **要证**：$P_m(t)=\Pr\{N(t)=m\}=\mathrm{e}^{-\lambda t}(\lambda t)^m/m!$。

    **第一步**：$P_0(t+h)=P_0(t)P_0(h)$ 且 $P_0(h)=1-\lambda h+o(h)$，令 $h\downarrow0$ 得 $P_0'=-\lambda P_0$，故 $P_0(t)=\mathrm{e}^{-\lambda t}$。

    **第二步**：$m\ge1$ 时 $P_m(t+h)=P_m(t)(1-\lambda h)+P_{m-1}(t)\lambda h+o(h)$，即 $P_m'=-\lambda P_m+\lambda P_{m-1}$，$P_m(0)=0$。

    **第三步**：由 $(\mathrm{e}^{\lambda t}P_m)'=\lambda^m t^{m-1}/(m-1)!$ 归纳积分得 $P_m(t)=\mathrm{e}^{-\lambda t}(\lambda t)^m/m!$；由 (1)(2) 得增量独立平稳。$\square$

!!! example "例 1.1（到达人数）"
    顾客按速率 $\lambda=4$ 人/小时的 Poisson 过程到达商店，9:00 开门。求 9:30 恰有 1 人到店、而到 11:30 累计到 5 人的概率。

??? note "解答"
    以小时计时，所求为 $\Pr\{N(\tfrac12)=1,\ N(\tfrac52)=5\}$。由独立增量性，它等于

    $$\Pr\{N(\tfrac12)=1\}\Pr\{N(2)=4\}=\frac{\mathrm{e}^{-2}2^1}{1!}\cdot\frac{\mathrm{e}^{-8}8^4}{4!}\approx0.0155.$$

    其中 $N(2)\sim\mathrm{Poisson}(8)$ 是后两小时内到达的人数。$\square$

## 2. 到达时间间隔与等待时间

!!! abstract "定义 2.1（到达间隔与到达时间）"
    设 $\{N(t),t\ge0\}$ 为 Poisson 过程。$X_1$ 为第一次事件的等待时间，$X_n$（$n\ge2$）为第 $n-1$ 次与第 $n$ 次事件之间的时间间隔；$W_n=X_1+\cdots+X_n$ 为第 $n$ 次事件的到达时间（arrival time）或等待时间（waiting time）。

$W_n$ 是使 $N(t)$ 首次达到 $n$ 的时刻。

!!! abstract "定理 2.1（指数间隔与 Gamma 等待时间）"
    设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程，$X_n$、$W_n$ 如定义 2.1。则 $X_1,X_2,\dots$ 相互独立且都服从 $\mathrm{Exp}(\lambda)$；$W_n\sim\Gamma(n,\lambda)$，密度为

    $$f_{W_n}(t)=\frac{\lambda(\lambda t)^{n-1}}{(n-1)!}\mathrm{e}^{-\lambda t},\qquad t>0.$$

??? note "证明"
    **要证**：$X_1,X_2,\dots$ 独立同分布为 $\mathrm{Exp}(\lambda)$，且 $W_n$ 的密度为 $\lambda(\lambda t)^{n-1}\mathrm{e}^{-\lambda t}/(n-1)!$。

    **第一步**：$\{X_1>t\}=\{N(t)=0\}$ 给出 $\Pr\{X_1>t\}=\mathrm{e}^{-\lambda t}$；给定 $X_1=s$，由独立平稳增量 $\Pr\{X_2>t\mid X_1=s\}=\mathrm{e}^{-\lambda t}$，逐次类推得独立性。

    **第二步**：由 $\{W_n\le t\}=\{N(t)\ge n\}$ 得 $\Pr\{W_n\le t\}=\sum_{j\ge n}\mathrm{e}^{-\lambda t}(\lambda t)^j/j!$，对 $t$ 求导并相消，得 $f_{W_n}(t)=\lambda(\lambda t)^{n-1}\mathrm{e}^{-\lambda t}/(n-1)!$。$\square$

!!! abstract "定理 2.2（给定总数的条件分布）"
    设 $\{N(t)\}$ 为 Poisson 过程。给定 $N(t)=n$，$(W_1,\dots,W_n)$ 的联合密度为

    $$f_{W_1,\dots,W_n\mid N(t)=n}(w_1,\dots,w_n)=\frac{n!}{t^n},\qquad 0<w_1<\dots<w_n\le t,$$

    即 $(W_1,\dots,W_n)$ 与 $[0,t]$ 上 $n$ 个独立均匀随机变量的次序统计量同分布。

??? note "证明"
    **要证**：给定 $N(t)=n$ 时 $(W_1,\dots,W_n)$ 的联合密度为 $n!/t^n$。

    **第一步**：取充分小 $\Delta w_i$。事件“$w_i\le W_i<w_i+\Delta w_i$ 且 $N(t)=n$”等价于各 $[w_i,w_i+\Delta w_i)$ 内恰有一个事件、其余区间无事件。

    **第二步**：由独立增量，其概率为 $\lambda^n\Delta w_1\cdots\Delta w_n\mathrm{e}^{-\lambda t}+o(\Delta w_1\cdots\Delta w_n)$。

    **第三步**：除以 $\Pr\{N(t)=n\}=\mathrm{e}^{-\lambda t}(\lambda t)^n/n!$，令 $\Delta w_i\to0$，得 $n!/t^n$。$\square$

!!! example "例 2.1（平均总等待时间）"
    顾客按速率 $\lambda$ 的 Poisson 过程到达车站，火车在时刻 $t$ 离站。求 $(0,t]$ 内所有顾客的总等待时间 $\sum_{i=1}^{N(t)}(t-W_i)$ 的期望。

??? note "解答"
    给定 $N(t)=n$，由定理 2.2，$W_i$ 与 $n$ 个独立 $U(0,t)$ 随机变量的次序统计量同分布，故 $\mathbb{E}\sum_{i=1}^nW_i=n\cdot\frac t2$。于是

    $$\mathbb{E}\Big[\sum_{i=1}^{N(t)}(t-W_i)\Big|N(t)=n\Big]=nt-\frac{nt}{2}=\frac{nt}{2}.$$

    再由全期望公式得平均总等待时间为 $\frac t2\mathbb{E}N(t)=\frac{\lambda t^2}{2}$。$\square$

## 3. 非齐次 Poisson 过程

!!! abstract "定义 3.1（非齐次 Poisson 过程）"
    设强度函数 $\lambda(t)>0$。整值过程 $\{N(t),t\ge0\}$ 若满足 $N(0)=0$、有独立增量，且对任意 $t\ge0$、$h>0$，

    $$\Pr\{N(t+h)-N(t)=k\}=\frac{\left(\int_t^{t+h}\lambda(u)\,\mathrm{d}u\right)^k}{k!}\mathrm{e}^{-\int_t^{t+h}\lambda(u)\,\mathrm{d}u},\qquad k=0,1,2,\dots,$$

    则称为**非齐次 Poisson 过程**（nonhomogeneous Poisson process），$\lambda(t)$ 为**强度函数**（intensity function）。

非齐次过程刻画发生率随时间变化的现象（如分时段的电话流量）；$m(t)=\int_0^t\lambda(u)\,\mathrm{d}u$ 为累积强度。

!!! abstract "定理 3.1（时间变换）"
    设 $\{N(t)\}$ 是非齐次 Poisson 过程，强度函数 $\lambda(t)$ 恒正，$m(t)=\int_0^t\lambda(u)\,\mathrm{d}u$ 的反函数为 $\ell(t)$。则 $N_1(t)=N(\ell(t))$ 是强度为 $1$ 的齐次 Poisson 过程。

??? note "证明"
    **要证**：$N_1(t)=N(\ell(t))$ 是强度 $1$ 的齐次 Poisson 过程。

    **第一步**：$N_1(0)=N(0)=0$；$N_1(t)-N_1(s)=N(\ell(t))-N(\ell(s))$ 是原过程在 $(\ell(s),\ell(t)]$ 上的增量，故 $N_1$ 有独立增量。

    **第二步**：由 $m(\ell(t))=t$，$\int_{\ell(s)}^{\ell(t)}\lambda(u)\,\mathrm{d}u=t-s$，故 $N_1(t)-N_1(s)\sim\mathrm{Poisson}(t-s)$。$\square$

例如记录值过程：对独立同分布的 $X_1,X_2,\dots$（分布函数 $F$、密度 $f$），记录值不超过 $t$ 的次数构成非齐次 Poisson 过程，强度为 $f(t)/[1-F(t)]$。

## 4. 复合 Poisson 过程

!!! abstract "定义 4.1（复合 Poisson 过程）"
    设 $\{N(t),t\ge0\}$ 是强度为 $\lambda$ 的 Poisson 过程，$Y_1,Y_2,\dots$ 独立同分布且与 $\{N(t)\}$ 独立。称

    $$X(t)=\sum_{i=1}^{N(t)}Y_i,\qquad t\ge0$$

    为**复合 Poisson 过程**（compound Poisson process），并约定 $N(t)=0$ 时 $X(t)=0$。

$X(t)$ 记录事件带来的累计量（总赔付、总维修费）；$Y_i\equiv1$ 时退化为普通 Poisson 过程。

!!! abstract "命题 4.1（均值与方差）"
    设 $X(t)$ 为定义 4.1 中的复合 Poisson 过程，$\mu=\mathbb{E}Y_1$、$\tau^2=\operatorname{Var}Y_1$ 有限。则

    $$\mathbb{E}X(t)=\lambda\mu t,\qquad \operatorname{Var}X(t)=\lambda(\tau^2+\mu^2)t.$$

??? note "推导"
    **目标**：求 $\mathbb{E}X(t)$ 与 $\operatorname{Var}X(t)$。

    **第一步**：给定 $N(t)=n$，$X(t)$ 是 $n$ 个独立同分布 $Y_i$ 之和，故 $\mathbb{E}[X(t)\mid N(t)=n]=n\mu$、$\operatorname{Var}[X(t)\mid N(t)=n]=n\tau^2$。

    **第二步**：由全期望与全方差公式，$\mathbb{E}X(t)=\mu\mathbb{E}N(t)=\lambda\mu t$，$\operatorname{Var}X(t)=\tau^2\mathbb{E}N(t)+\mu^2\operatorname{Var}N(t)=\lambda(\tau^2+\mu^2)t$。

    若 $G^{(n)}$ 为 $Y_1$ 分布的 $n$ 重卷积，则 $\Pr\{X(t)\le x\}=\sum_{n\ge0}\mathrm{e}^{-\lambda t}(\lambda t)^nG^{(n)}(x)/n!$。$\square$

复合 Poisson 过程有独立平稳增量，但方差随 $t$ 线性增长，故不是宽平稳过程。

## 5. 条件分布与稀疏

!!! abstract "定理 5.1（区间计数的条件二项分布）"
    设 $\{N(t)\}$ 为 Poisson 过程，$0<s<t$。给定 $N(t)=n$，则

    $$\Pr\{N(s)=k\mid N(t)=n\}=\binom nk\Big(\frac st\Big)^k\Big(1-\frac st\Big)^{n-k},\qquad k=0,\dots,n,$$

??? note "证明"
    **要证**：给定 $N(t)=n$ 时 $N(s)\sim\mathrm{Binomial}(n,s/t)$。

    **第一步**：由独立增量性，$N(s)$ 与 $N(t)-N(s)$ 独立，分别服从 $\mathrm{Poisson}(\lambda s)$、$\mathrm{Poisson}(\lambda(t-s))$，故

    $$\Pr\{N(s)=k,N(t)=n\}=\frac{\mathrm{e}^{-\lambda s}(\lambda s)^k}{k!}\cdot\frac{\mathrm{e}^{-\lambda(t-s)}(\lambda(t-s))^{n-k}}{(n-k)!}.$$

    **第二步**：除以 $\Pr\{N(t)=n\}=\mathrm{e}^{-\lambda t}(\lambda t)^n/n!$ 并化简，得 $\binom nk(s/t)^k(1-s/t)^{n-k}$。$\square$

!!! abstract "定理 5.2（稀疏）"
    设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程。若每个事件独立地以概率 $p$ 被保留、以概率 $1-p$ 被丢弃，则保留、丢弃事件分别构成强度 $\lambda p$、$\lambda(1-p)$ 的 Poisson 过程，且两者相互独立。

??? note "证明"
    **要证**：$N_1$、$N_2=N-N_1$ 分别是强度 $\lambda p$、$\lambda(1-p)$ 的独立 Poisson 过程。

    **第一步**：给定 $N(t)=n$，$N_1(t)\mid N(t)=n\sim\mathrm{Binomial}(n,p)$。由全概率公式，

    $$\Pr\{N_1(t)=k\}=\sum_{n\ge k}\mathrm{e}^{-\lambda t}\frac{(\lambda t)^n}{n!}\binom nk p^k(1-p)^{n-k}=\mathrm{e}^{-\lambda pt}\frac{(\lambda pt)^k}{k!},$$

    故 $N_1(t)\sim\mathrm{Poisson}(\lambda pt)$；同理 $N_2(t)\sim\mathrm{Poisson}(\lambda(1-p)t)$。

    **第二步**：独立增量与独立标记由原过程继承，且固定 $t$ 时联合概率等于两边缘概率之积，故两过程相互独立。$\square$

反过来，独立 Poisson 过程之和仍是 Poisson 过程，强度相加，称为**叠加**。

!!! example "例 5.1（叠加后的首车类型）"
    卡车按强度 $\lambda_1$ 的 Poisson 过程、小汽车按强度 $\lambda_2$ 的独立 Poisson 过程到达。求总车流中第一辆车是卡车的概率。

??? note "解答"
    总车流是强度为 $\lambda_1+\lambda_2$ 的 Poisson 过程。第一次到达来自卡车等价于 $T_1<T_2$，其中 $T_i$ 为第 $i$ 类过程的首次到达，由定理 2.1 有 $T_i\sim\mathrm{Exp}(\lambda_i)$ 且独立，故

    $$\Pr\{T_1<T_2\}=\int_0^\infty\lambda_1\mathrm{e}^{-(\lambda_1+\lambda_2)t}\,\mathrm{d}t=\frac{\lambda_1}{\lambda_1+\lambda_2}.$$

    $\square$

## 例题

!!! example "例 6.1（保险理赔的累计赔付）"
    某保险公司每天的理赔申请数服从强度 $\lambda=2$ 的 Poisson 过程，每笔赔付额独立同分布，服从 $U(0,1000)$。求 30 天内累计赔付额 $X(30)$ 的均值与方差。

??? note "解答"
    设第 $i$ 笔赔付额为 $Y_i$，则 $\mathbb{E}Y_i=500$，$\operatorname{Var}Y_i=1000^2/12\approx83333.33$。理赔次数 $N(30)\sim\mathrm{Poisson}(60)$。由命题 4.1，

    $$\mathbb{E}X(30)=\lambda\mu t=2\times500\times30=30000,$$

    $$\operatorname{Var}X(30)=\lambda(\tau^2+\mu^2)t=2\times\Big(\frac{1000^2}{12}+500^2\Big)\times30=2\times10^7.$$

    标准差约 $4472$，相对均值 $30000$ 不算大；累计赔付的波动主要来自单笔赔付额的方差。$\square$

## 习题

1. 设 $\{N(t)\}$ 是强度 $\lambda=2$ 的 Poisson 过程。求 (i) $\Pr\{N(1)\le2\}$；(ii) $\Pr\{N(1)=1,N(2)=3\}$；(iii) $\Pr\{N(1)\ge2\mid N(1)\ge1\}$。
2. 设 $0<s<t$，$\{N(t)\}$ 为 Poisson 过程。求 $\Pr\{N(s)=k\mid N(t)=n\}$，并说明其分布名称。
3. 设 $\{N(t)\}$ 是强度为 $\lambda$ 的 Poisson 过程，每个事件独立地以概率 $p$ 被记录。证明记录过程 $\{N_1(t)\}$ 是强度为 $\lambda p$ 的 Poisson 过程，且 $N(t)-N_1(t)$ 与 $N_1(t)$ 独立。
4. 设 $\{N(t)\}$ 是非齐次 Poisson 过程，强度函数 $\lambda(t)$ 恒正，$m(t)=\int_0^t\lambda(u)\,\mathrm{d}u$ 的反函数为 $\ell(t)$。证明 $N_1(t)=N(\ell(t))$ 是强度为 $1$ 的齐次 Poisson 过程。

??? note "习题答案"
    **1.** (i) $5\mathrm{e}^{-2}\approx0.6767$；(ii) $4\mathrm{e}^{-4}\approx0.0733$；(iii) $\frac{1-3\mathrm{e}^{-2}}{1-\mathrm{e}^{-2}}\approx0.6870$。

    **2.** $\binom nk(s/t)^k(1-s/t)^{n-k}$，即 $\mathrm{Binomial}(n,s/t)$。

    **3.** 同定理 5.2。

    **4.** 同定理 3.1。

## 相关页面

- 先修：[随机过程引论](basics.md)
- 后续：[Markov 链](markov-chain.md)、[连续时间 Markov 链与生灭过程](continuous-markov.md)
- 对照：[Brown 运动](brownian.md)、[平稳过程](stationary.md)

</details>

---

### 12. 数理统计｜点估计

- **页面**：[点估计](../docs/math/statistics/estimation-mle.md)
- **审阅结论**：**小修**
- **选页理由**：选方法评价型页，6 节覆盖矩估计、MLE、EM、估计量评价、充分性与 Bayes 估计。
- **篇幅**：18,342 → 16,459 字符（重写后为原页的 89.7%）
- **清晰**：各节“为什么需要—定义—定理—评价”的逻辑清楚，例题给具体分布与数值。
- **简洁**：18,342 → 16,459 字符（89.7%），6 节 19 个编号块仍偏密，但 MLE/EM/CRLB/Bayes 都是本页必须覆盖的内容。
- **合理**：符合数理统计模板；需留意定理 3.2（EM 极限点）的条件被本页加强为连续可微、有界等，应在交叉引用或教材口径上确认。
- **建议**：
  1. §3 EM 与 §6 Bayes 都无独立例题；建议各补一个 3–5 行的数值小例（如混合模型一步 E/M，或共轭先验一步后验）。
  2. 定理 3.2 的条件加强与《数据简化原理》/大样本理论页的口径可能不同，建议在定理前注明“本页采用加强条件”。

<details>
<summary>展开重写后的完整页面（306 行，16,459 字符）</summary>

# 点估计

样本只给出有限个数字，总体却是含未知参数的分布族；点估计（point estimation）用样本的函数给参数一个数值猜测。本页先讲矩估计与极大似然估计（含 EM），再讲偏差、均方误差、Cramér–Rao 下界、充分性与最佳无偏、Bayes 估计。

!!! tip "前置与后续"
    前置：[统计推断](statistical-inference.md)（统计量、无偏与相合）、[概率论基础](../probability/foundations.md)（期望与条件期望）、[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)（充分性与完备性）。
    后续：[区间估计](interval-estimation.md)、[假设检验](hypothesis-testing.md)、[大样本理论](asymptotic-theory.md)。

## 1. 点估计与矩估计

知道 $\theta$ 就确定了整个总体，样本到手后最直接的问题是：能否把 $\theta$ 压成一个数？点估计量允许任何样本函数。

!!! abstract "定义 1.1（点估计量与估计值）"
    设 $X_1,\dots,X_n$ 来自分布族 $\{f(x\mid\theta):\theta\in\Theta\}$。任一函数 $W(X_1,\dots,X_n)$ 称为 $\theta$ 的**点估计量**（point estimator）；代入观测值后的数称为**估计值**（estimate）。定义不要求 $\mathbb E_\theta W=\theta$，也不要求 $W$ 的值域落在 $\Theta$ 内。

!!! abstract "定义 1.2（矩估计）"
    设 $\theta=(\theta_1,\dots,\theta_k)$，总体矩 $\mu_j'(\theta)=\mathbb E_\theta X^j$，样本矩 $m_j=\frac1n\sum_{i=1}^n X_i^j$。方程组 $m_j=\mu_j'(\theta)$（$j=1,\dots,k$）的任一解 $\hat\theta$ 称为 $\theta$ 的**矩估计量**（method of moments estimator）。

!!! abstract "命题 1.1（样本矩的相合性）"
    设 $X_1,\dots,X_n$ 独立同分布且 $\mathbb E_\theta|X|^{2j}<\infty$，则 $m_j\xrightarrow{P}\mu_j'(\theta)$。

??? note "证明"
    **要证**：对每个 $\varepsilon>0$，$P_\theta(|m_j-\mu_j'(\theta)|\ge\varepsilon)\to0$。

    **已知**：$\mathbb E_\theta m_j=\mu_j'(\theta)$，$\operatorname{Var}_\theta(m_j)\le\mathbb E_\theta|X|^{2j}/n$；Chebyshev 不等式。

    **第一步**：$P_\theta(|m_j-\mu_j'(\theta)|\ge\varepsilon)\le\operatorname{Var}_\theta(m_j)/\varepsilon^2\le\mathbb E_\theta|X|^{2j}/(n\varepsilon^2)$。

    **结论**：右端趋于 $0$，故 $m_j\xrightarrow{P}\mu_j'(\theta)$。$\square$

矩估计把「样本矩接近总体矩」直接写成等式：样本足够多时二者接近。它只用各阶矩的表达式而无需密度，计算简单、通常相合；但可能不存在（如柯西分布没有一阶矩）、不唯一，或解出参数空间之外。

例如二项分布 $\mathrm{Binomial}(k,p)$ 两参数未知时，$\tilde k=\bar X^2\big/\big(\bar X-\frac1n\sum_i(X_i-\bar X)^2\big)$、$\tilde p=\bar X/\tilde k$；当样本均值小于样本方差时分母为负，两个估计都可能为负。矩估计更适合当候选或初值。

## 2. 极大似然估计：方程、边界与不变性

极大似然换一个提问方式：把观测当作固定事实，问参数取什么值时这份数据出现的概率最大。它把「合理」全部押在模型上，因而比矩估计更依赖模型是否正确。

!!! abstract "定义 2.1（似然函数与极大似然估计）"
    设 $X_1,\dots,X_n$ 独立同分布，密度或质量函数为 $f(x\mid\theta)$，观测为 $x_1,\dots,x_n$。把联合密度看成 $\theta$ 的函数，

    $$L(\theta\mid x)=\prod_{i=1}^n f(x_i\mid\theta),\qquad \ell(\theta)=\log L(\theta\mid x),$$

    分别称为**似然函数**与**对数似然**。使 $L$ 在 $\Theta$ 上取最大值的 $\hat\theta$ 称为**极大似然估计值**，$\hat\theta(X)$ 称为**极大似然估计量**（MLE）。

!!! abstract "命题 2.1（内点极值的必要条件）"
    设 $\hat\theta$ 是 $\Theta$ 的内点且似然在它附近可微，则 $\hat\theta$ 满足似然方程

    $$\frac{\partial}{\partial\theta_i}L(\theta\mid x)=0,\qquad i=1,\dots,k.$$

??? note "证明"
    **要证**：内点最大值点 $\hat\theta$ 的每个一阶偏导数为零。

    **已知**：$\hat\theta$ 是内点，$L$ 在它附近可微，且在此取最大值。

    **第一步**：固定其余分量，令 $\varphi(h)=L(\hat\theta+h e_i\mid x)$；$\varphi$ 在 $0$ 取最大，$\varphi'(0)$ 是第 $i$ 个偏导数。

    **结论**：$h>0$ 时差商 $\le0$ 得 $\varphi'(0)\le0$，$h<0$ 时差商 $\ge0$ 得 $\varphi'(0)\ge0$，故 $\varphi'(0)=0$ 对每个 $i$ 成立。$\square$

方程的解未必是最大值点：它可能是极小点或鞍点，也可能只是局部极大；还须比较边界与无穷远处。

正态总体 $\mathcal N(\mu,\sigma^2)$ 的 MLE 为 $\hat\mu=\bar X$、$\hat\sigma^2=\frac1n\sum_i(X_i-\bar X)^2$；伯努利总体为 $\hat p=\bar X$。均匀分布 $U(0,\theta)$ 的似然 $L(\theta\mid x)=\theta^{-n}\mathbf 1\{\theta\ge\max_i x_i\}$ 在边界 $\hat\theta=\max_i x_i$ 取最大，似然方程无根，故命题 2.1 只是必要条件，边界必须单独检查。

!!! abstract "定理 2.1（极大似然估计的不变性）"
    设 $\hat\theta$ 是 $\theta$ 的 MLE，$\tau=\tau(\theta)$。定义诱导似然

    $$L^*(\eta\mid x)=\sup_{\theta:\tau(\theta)=\eta}L(\theta\mid x),\qquad \eta\in\tau(\Theta).$$

    则 $\eta$ 的 MLE 是 $\hat\eta=\tau(\hat\theta)$。

??? note "证明"
    **要证**：对一切 $\eta\in\tau(\Theta)$ 有 $L^*(\eta\mid x)\le L^*(\tau(\hat\theta)\mid x)$。

    **已知**：$\hat\theta$ 最大化 $L$；$L^*(\eta\mid x)=\sup_{\tau(\theta)=\eta}L(\theta\mid x)$。

    **第一步**：$\sup_\eta L^*(\eta\mid x)=\sup_\eta\sup_{\tau(\theta)=\eta}L(\theta\mid x)=\sup_\theta L(\theta\mid x)=L(\hat\theta\mid x)$。

    **第二步**：$\tau(\hat\theta)$ 的纤维含 $\hat\theta$，故 $L^*(\tau(\hat\theta)\mid x)\ge L(\hat\theta\mid x)$；由第一步它也 $\le L(\hat\theta\mid x)$，故取等。

    **结论**：$\tau(\hat\theta)$ 是 $\tau(\theta)$ 的 MLE。$\square$

极大似然有数值代价：似然在最大值附近平坦时，数据的微小变动可使 MLE 大幅移动。二项分布 $\mathrm{Binomial}(k,p)$ 中 $p$ 已知而 $k$ 未知时，观测 $(16,18,22,25,27)$ 给出 $\hat k=99$，把 $27$ 改为 $28$ 却给出 $\hat k=190$。

## 3. EM 算法：用完全数据替不完全数据

有些模型含潜变量：完全数据的对数似然是简单求和，观测数据的似然却要先对潜变量积分，出现「积分再取对数」。EM 不硬啃这个 $\log\int$，而是固定当前参数猜一次潜变量分布，把期望当作已知做一次极大似然，再更新猜测。

!!! abstract "定义 3.1（EM 算法）"
    设观测数据为 $y$、缺失数据为 $x$，完全数据密度 $f(y,x\mid\theta)$，观测密度 $g(y\mid\theta)=\int f(y,x\mid\theta)\,\mathrm dx$，$k(x\mid\theta,y)=f(y,x\mid\theta)/g(y\mid\theta)$，并记 $k_\theta=k(\cdot\mid\theta,y)$。令

    $$Q(\theta\mid\theta')=\mathbb E_{\theta'}\big[\log f(y,X\mid\theta)\mid y\big].$$

    从 $\theta^{(0)}$ 出发，反复执行 E 步（求 $Q$）与 M 步

    $$\theta^{(r+1)}=\arg\max_\theta Q(\theta\mid\theta^{(r)}),$$

    直到 $\log g(y\mid\theta)$ 的变化小于阈值。

!!! abstract "定理 3.1（EM 序列单调不减）"
    由定义 3.1 产生的序列 $\{\theta^{(r)}\}$ 满足

    $$\log g(y\mid\theta^{(r+1)})\ge\log g(y\mid\theta^{(r)}),\qquad r=0,1,2,\dots.$$

    等号成立当且仅当上一轮的 $Q$ 增量与 KL 项都为零。

??? note "证明"
    **要证**：观测对数似然每步不下降。

    **已知**：$\theta^{(r+1)}$ 最大化 $Q(\cdot\mid\theta^{(r)})$；$\ell=Q-H$，其中 $\ell=\log g(y\mid\theta)$、$H(\theta\mid\theta')=\mathbb E_{\theta'}[\log k(X\mid\theta,y)\mid y]$。

    **第一步**：$Q(\theta^{(r+1)}\mid\theta^{(r)})\ge Q(\theta^{(r)}\mid\theta^{(r)})$。

    **第二步**：$H(\theta^{(r)}\mid\theta^{(r)})-H(\theta^{(r+1)}\mid\theta^{(r)})=\operatorname{KL}(k_{\theta^{(r)}}\Vert k_{\theta^{(r+1)}})\ge0$（Gibbs 不等式）。

    **结论**：两式合并得 $\ell(\theta^{(r+1)})-\ell(\theta^{(r)})\ge0$；等号要求两项都为零。$\square$

!!! abstract "定理 3.2（EM 的极限点）"
    设 $Q$ 关于 $\theta,\theta'$ 连续、关于 $\theta$ 可微，$\ell$ 可微且有上界，$\theta\mapsto k_\theta$ 可微，EM 序列有界（或 $\Theta$ 紧）。则 $\ell(\theta^{(r)})$ 单调收敛，且每个内点极限点 $\theta^*$ 都是 $\ell$ 的驻点，极限值等于 $\ell(\theta^*)$。

??? note "证明"
    **要证**：$\ell(\theta^{(r)})\to\ell(\theta^*)$，且内点极限点 $\theta^*$ 是 $\ell$ 的驻点。

    **已知**：定理 3.1；$\ell(\theta)=Q(\theta\mid\theta')+h(\theta')+\operatorname{KL}(k_{\theta'}\Vert k_\theta)$，$h(\theta')=\ell(\theta')-Q(\theta'\mid\theta')$；$Q,\ell$ 连续。

    **第一步**：$\ell(\theta^{(r)})$ 单调不减且上方有界，趋于 $L$。

    **第二步**：取子列 $\theta^{(r_k)}\to\theta^*$、$\theta^{(r_k+1)}\to\theta^{**}$。在恒等式中取 $(\theta,\theta')=(\theta^{**},\theta^*)$，由 $\ell(\theta^{**})=\ell(\theta^*)=L$ 得 $0=Q(\theta^{**}\mid\theta^*)-Q(\theta^*\mid\theta^*)+\operatorname{KL}(k_{\theta^*}\Vert k_{\theta^{**}})$；由 M 步极限，差项非负，故两项都为零。

    **第三步**：由 M 步极限，$Q(\theta\mid\theta^*)\le Q(\theta^*\mid\theta^*)$ 对一切 $\theta$，故 $\nabla_\theta Q(\theta^*\mid\theta^*)=0$；由恒等式求导（KL 项在 $\theta^*$ 取最小值）得 $\nabla_\theta\ell(\theta^*)=0$。

    **结论**：$\ell(\theta^{(r)})\to\ell(\theta^*)$，且 $\theta^*$ 是驻点。$\square$

EM 的极限点依赖初值，可能停在局部极大甚至鞍点；单调性不给出收敛速度。指数族中 $Q$ 对缺失数据线性，E 步只需算条件充分统计量的期望。

## 4. 评价估计量：MSE、无偏与下界

找到估计量还不够，还要比较谁更接近真值。均方误差把「离得远」按平方计分，并恰好拆成方差与偏差两块；无偏性把偏差压成零，再把问题化为方差比较。

!!! abstract "定义 4.1（均方误差与偏差）"
    对参数 $\theta$ 的估计量 $W=W(X_1,\dots,X_n)$，$\operatorname{MSE}_\theta(W)=\mathbb E_\theta(W-\theta)^2$ 称为**均方误差**，$\operatorname{bias}_\theta(W)=\mathbb E_\theta W-\theta$ 称为**偏差**（bias）；若 $\operatorname{bias}_\theta(W)=0$ 对一切 $\theta$ 成立，则 $W$ **无偏**（unbiased）。

!!! abstract "定理 4.1（MSE 分解）"
    若 $\mathbb E_\theta W^2<\infty$，则 $\operatorname{MSE}_\theta(W)=\operatorname{Var}_\theta(W)+(\operatorname{bias}_\theta W)^2$。

??? note "证明"
    **要证**：$\mathbb E_\theta(W-\theta)^2=\operatorname{Var}_\theta W+(\mathbb E_\theta W-\theta)^2$。

    **已知**：$W$ 的二阶矩有限。

    **第一步**：记 $m=\mathbb E_\theta W$，由 $W-\theta=(W-m)+(m-\theta)$ 得 $\mathbb E_\theta(W-\theta)^2=\mathbb E_\theta(W-m)^2+2(m-\theta)\mathbb E_\theta(W-m)+(m-\theta)^2$。

    **结论**：由 $\mathbb E_\theta(W-m)=0$ 得 $\mathbb E_\theta(W-\theta)^2=\operatorname{Var}_\theta W+(\operatorname{bias}_\theta W)^2$，即所证。$\square$

正态总体中 $S^2$ 无偏而 $\hat\sigma^2=\frac{n-1}{n}S^2$ 有偏，且 $\operatorname{MSE}_\theta(\hat\sigma^2)=\frac{2n-1}{n^2}\sigma^4<\frac{2}{n-1}\sigma^4=\operatorname{MSE}_\theta(S^2)$；$U(0,\theta)$ 中 MLE $m=\max_iX_i$ 的 MSE 为 $\frac{2\theta^2}{(n+1)(n+2)}$，$\frac{n+1}{n}m$ 的为 $\frac{\theta^2}{n(n+2)}$，$n\ge2$ 时后者更小。无偏与 MSE 最小不必同时成立。

!!! abstract "定义 4.2（最佳无偏估计量 / UMVUE）"
    若 $W^*$ 满足 $\mathbb E_\theta W^*=\tau(\theta)$（对一切 $\theta$），且对任一满足 $\mathbb E_\theta W=\tau(\theta)$ 的 $W$ 有 $\operatorname{Var}_\theta W^*\le\operatorname{Var}_\theta W$（对一切 $\theta$），则称 $W^*$ 为 $\tau(\theta)$ 的**最佳无偏估计量**（best unbiased estimator），也称一致最小方差无偏估计量（UMVUE）。

!!! abstract "定理 4.2（Cramér–Rao 不等式）"
    设 $X=(X_1,\dots,X_n)$ 的联合密度（或质量函数）为 $f(x\mid\theta)$，$W(X)$ 是 $\tau(\theta)$ 的无偏估计且方差有限。若可交换求导与积分（离散时把 $\int$ 换成 $\sum$），即

    $$\frac{\mathrm d}{\mathrm d\theta}\mathbb E_\theta W(X)=\int\frac{\partial}{\partial\theta}\big[W(x)f(x\mid\theta)\big]\,\mathrm dx,$$

    则

    $$\operatorname{Var}_\theta W(X)\ge\frac{(\tau'(\theta))^2}{I(\theta)},\qquad I(\theta)=\mathbb E_\theta\Big[\big(\frac{\partial}{\partial\theta}\log f(X\mid\theta)\big)^2\Big].$$

    $I(\theta)$ 为样本 Fisher 信息量。

??? note "证明"
    **要证**：$\operatorname{Var}_\theta W(X)\ge(\tau'(\theta))^2/I(\theta)$。

    **已知**：$\mathbb E_\theta W=\tau(\theta)$；由可交换求导，对 $U_\theta=\partial_\theta\log f(X\mid\theta)$ 有 $\mathbb E_\theta U_\theta=0$、$\mathbb E_\theta[WU_\theta]=\tau'(\theta)$。

    **第一步**：$\operatorname{Cov}_\theta(W,U_\theta)=\tau'(\theta)$，$\operatorname{Var}_\theta U_\theta=\mathbb E_\theta U_\theta^2=I(\theta)$。

    **结论**：由 Cauchy–Schwarz，$(\tau'(\theta))^2\le\operatorname{Var}_\theta W\cdot I(\theta)$，整理即得。$\square$

等号成立当且仅当存在函数 $a(\theta)$ 使

$$a(\theta)\big(W(x)-\tau(\theta)\big)=\frac{\partial}{\partial\theta}\log L(\theta\mid x),\qquad \forall x.$$

指数族中这一判据常直接定位到最佳无偏估计量。下界也可能失效：支撑集随 $\theta$ 变化（如 $U(0,\theta)$）时不可交换求导与积分；即使成立，下界也可能严格小于无偏估计的方差，此时不能断言不存在 UMVUE。

## 5. 充分性与最佳无偏估计

Cramér–Rao 下界常不可达，还需另一条路：先用充分性把估计量压到充分统计量上，再用完备性锁定最优者。充分性的定义与因子分解定理见[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)；只需：给定充分统计量 $T$ 后条件分布不含 $\theta$。

!!! abstract "定义 5.1（完备性）"
    设 $T$ 的分布族为 $\{f_T(t\mid\theta):\theta\in\Theta\}$。若对任意 $g$，$\mathbb E_\theta g(T)=0$ 对一切 $\theta$ 成立蕴含 $P_\theta(g(T)=0)=1$ 对一切 $\theta$ 成立，则称该分布族（或 $T$）**完备**（complete）；完备性是整族性质。

!!! abstract "定理 5.1（Rao–Blackwell）"
    设 $W$ 是 $\tau(\theta)$ 的无偏估计量，$T$ 是 $\theta$ 的充分统计量，$\phi(T)=\mathbb E[W\mid T]$。则 $\mathbb E_\theta\phi(T)=\tau(\theta)$，且

    $$\operatorname{Var}_\theta\phi(T)\le\operatorname{Var}_\theta W\quad\text{对所有 }\theta.$$

??? note "证明"
    **要证**：$\phi(T)$ 仍无偏，且方差不超过 $W$。

    **已知**：$\mathbb E_\theta W=\tau(\theta)$；$T$ 充分，故 $\phi(T)=\mathbb E(W\mid T)$ 是统计量；全期望与全方差公式。

    **第一步**：$\mathbb E_\theta\phi(T)=\mathbb E_\theta W=\tau(\theta)$。

    **第二步**：$\operatorname{Var}_\theta W=\operatorname{Var}_\theta\phi(T)+\mathbb E_\theta[\operatorname{Var}(W\mid T)]\ge\operatorname{Var}_\theta\phi(T)$。

    **结论**：$\phi(T)$ 一致不劣于 $W$。$\square$

!!! abstract "定理 5.2（Lehmann–Scheffé）"
    设 $T$ 是 $\theta$ 的完全充分统计量，$\phi(T)$ 只依赖 $T$。则 $\phi(T)$ 是其期望 $\tau(\theta)=\mathbb E_\theta\phi(T)$ 的唯一最佳无偏估计量。

??? note "证明"
    **要证**：对任一满足 $\mathbb E_\theta W=\tau(\theta)$ 的 $W$，$\operatorname{Var}_\theta\phi(T)\le\operatorname{Var}_\theta W$，且最优者唯一。

    **已知**：$T$ 完全充分；$\phi(T)$ 只依赖 $T$，$\mathbb E_\theta\phi(T)=\tau(\theta)$；$W$ 任一 $\tau(\theta)$ 的无偏估计。

    **第一步**：由定理 5.1，$\phi'(T)=\mathbb E(W\mid T)$ 无偏且 $\operatorname{Var}_\theta\phi'(T)\le\operatorname{Var}_\theta W$。

    **第二步**：$\mathbb E_\theta[\phi(T)-\phi'(T)]=0$ 对一切 $\theta$ 成立，由完备性得 $\phi(T)=\phi'(T)$ 几乎处处，故 $\operatorname{Var}_\theta\phi(T)\le\operatorname{Var}_\theta W$。

    **结论**：$\phi(T)$ 是最佳无偏；若 $W'$ 同为最佳，则方差分解的等号条件与完备性给出 $W'=\phi(T)$，故唯一。$\square$

最佳无偏的另一判别法：$W$ 无偏且与所有满足 $\mathbb E_\theta U=0$ 的零无偏估计 $U$ 不相关。例如 $X_i\sim U(0,\theta)$ 时 $Y=\max_iX_i$ 完备充分，$\frac{n+1}{n}Y$ 为 UMVUE，方差 $\frac{\theta^2}{n(n+2)}$ 小于形式上的 Cramér–Rao 下界 $\frac{\theta^2}{n}$——支撑集依赖 $\theta$ 时该下界前提不成立。最佳无偏若存在必唯一。

## 6. Bayes 估计与损失

Bayes 学派把 $\theta$ 看成有先验分布的随机变量：看到数据后用 Bayes 法则把先验修正为后验。评价标准从频率风险换成 Bayes 风险，最优估计是逐点最小化后验期望损失。

!!! abstract "定义 6.1（先验、后验与共轭族）"
    设样本密度为 $f(x\mid\theta)$，先验为 $\pi(\theta)$，边缘密度 $m(x)=\int f(x\mid\theta)\pi(\theta)\,\mathrm d\theta$，后验为

    $$\pi(\theta\mid x)=\frac{f(x\mid\theta)\pi(\theta)}{m(x)}.$$

    若分布族 $\Pi$ 满足：对任一 $f$、任一先验与任一观测 $x$，后验仍在 $\Pi$ 中，则称 $\Pi$ 为**共轭族**（conjugate family）。

!!! abstract "定义 6.2（风险函数与 Bayes 估计）"
    给定损失 $L(\theta,a)$，估计量 $\delta$ 的风险 $R(\theta,\delta)=\mathbb E_\theta L(\theta,\delta(X))$；关于先验 $\pi$ 的 Bayes 风险为 $\int R(\theta,\delta)\pi(\theta)\,\mathrm d\theta$。使风险最小的 $\delta^\pi$ 称为 **Bayes 法则**（$\theta$ 的 Bayes 估计）；交换积分次序可见，等价于逐点最小化后验期望损失 $\int L(\theta,\delta(x))\pi(\theta\mid x)\,\mathrm d\theta$。

!!! abstract "命题 6.1（平方损失下的 Bayes 估计）"
    对平方损失 $L(\theta,a)=(\theta-a)^2$，若后验二阶矩有限，则 $\mathbb E[(\theta-a)^2\mid x]$ 在 $a=\mathbb E(\theta\mid x)$ 处取最小；因此平方损失下的 Bayes 估计是后验均值。

??? note "推导"
    **要证**：$a\mapsto\mathbb E[(\theta-a)^2\mid x]$ 的最小值点是 $a=\mathbb E(\theta\mid x)$。

    **已知**：后验为 $\pi(\theta\mid x)$；$\mathbb E(\theta^2\mid x)<\infty$。

    **第一步**：记 $m=\mathbb E(\theta\mid x)$，配方得 $\mathbb E[(\theta-a)^2\mid x]=\mathbb E[(\theta-m)^2\mid x]+(m-a)^2$。

    **结论**：第一项与 $a$ 无关且非负，第二项非负且仅在 $a=m$ 时为零，故 $a=m$ 唯一最小化后验期望损失。$\square$

共轭先验把计算留在同一分布族内。伯努利样本 $y=\sum_i x_i$ 配 $\mathrm{Beta}(\alpha,\beta)$ 先验时，后验为 $\mathrm{Beta}(y+\alpha,n-y+\beta)$，平方损失下

$$\hat p_B=\frac{y+\alpha}{\alpha+\beta+n}=\frac{n}{\alpha+\beta+n}\bar x+\frac{\alpha+\beta}{\alpha+\beta+n}\cdot\frac{\alpha}{\alpha+\beta}.$$

正态均值配共轭先验 $\theta\sim\mathcal N(\mu,\tau^2)$ 时，后验均值也是样本均值与先验均值的加权平均，先验权重不会精确为零。绝对误差损失下 Bayes 估计改为后验中位数；当 $\mathbb E_\theta X=\theta$ 时，后验均值除退化情形外不是无偏估计量。

## 例题

!!! example "例 1.1（几何分布：两种方法重合）"
    每次试验成功的概率为 $p$，独立重复直到首次成功，记录首次成功前的失败次数。五次观测为 $3,1,0,2,4$。求 $p$ 的矩估计与极大似然估计。

??? note "解答"
    记 $X$ 为失败次数，则 $P(X=k)=(1-p)^kp$（$k=0,1,2,\dots$），$\mathbb E X=\frac{1-p}{p}$。

    **矩估计**：令 $\frac{1-p}{p}=\bar x=\frac{3+1+0+2+4}{5}=2$，得 $\hat p=\frac13$。

    **MLE**：$\ell(p)=5\log p+10\log(1-p)$，$\ell'(p)=\frac5p-\frac{10}{1-p}=0$ 给出 $p=\frac13$。

    两者重合：$\mathbb E X$ 是 $p$ 的一一函数，似然只通过 $\sum_iX_i=10$ 依赖数据。$\square$

!!! example "例 2.1（均匀分布：不可行矩估计与边界 MLE）"
    $n=4$ 的观测为 $0.2,0.7,0.5,0.9$，来自 $U(0,\theta)$。分别求矩估计、MLE 与无偏修正 $\frac{n+1}{n}m$；若观测换成 $0.1,0.2,0.3,0.95$，结论有何变化？

??? note "解答"
    记 $m=\max_i x_i$。第一组 $\bar x=0.575$、$m=0.9$：矩估计 $2\bar x=1.15$，MLE 为 $m=0.9$，无偏修正为 $\frac54(0.9)=1.125$。

    第二组 $\bar x=0.3875$、$m=0.95$：矩估计 $2\bar x=0.775<m=0.95$，它连观测 $0.95$ 都覆盖不了，因而是**不可行**的；MLE 仍为 $0.95$。边界解用了「$\theta\ge m$」这条硬约束，而矩估计只用均值信息。$\square$

!!! example "例 4.1（Poisson 的 Cramér–Rao 下界）"
    设 $X_1,\dots,X_n$ 独立同分布服从 $\mathrm{Poisson}(\lambda)$。验证 $\bar X$ 达到 $\lambda$ 的 Cramér–Rao 下界，从而说明它是最佳无偏估计量。

??? note "解答"
    $f(x\mid\lambda)=\mathrm e^{-\lambda}\lambda^x/x!$，所以 $\partial_\lambda\log f=-1+x/\lambda$，$\partial_\lambda^2\log f=-x/\lambda^2$。

    由 $\mathbb E_\lambda X=\lambda$ 与信息等式 $\mathbb E[(\partial_\lambda\log f)^2]=-\mathbb E[\partial_\lambda^2\log f]$ 得单观测信息量为 $1/\lambda$，故 $I(\lambda)=n/\lambda$。

    对 $\tau(\lambda)=\lambda$ 有 $\tau'(\lambda)=1$，Cramér–Rao 下界为 $\frac{1}{n/\lambda}=\frac{\lambda}{n}$。而 $\operatorname{Var}_\lambda\bar X=\frac{\lambda}{n}$ 达到下界，且 $\bar X$ 无偏，故它是 $\lambda$ 的 UMVUE。$\square$

## 习题

1. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathrm{Exp}(\lambda)$，密度 $\lambda\mathrm e^{-\lambda x}$（$x>0$）。求 $\lambda$ 的矩估计与 MLE，并求 $\lambda^2$ 的 MLE。
2. 设 $X_1,\dots,X_n$ 独立同分布服从 $\mathcal N(\mu,\sigma^2)$，$n=5$、$\sum_i x_i=10$、$\sum_i x_i^2=40$。求 $\hat\mu$、$\hat\sigma^2$ 与 $\mu^2$ 的 MLE。
3. 两个估计量估 $\theta$：$\hat\theta_1$ 无偏且 $\operatorname{Var}\hat\theta_1=\theta^2/n$；$\hat\theta_2$ 有偏，偏差 $\theta/n$，方差 $\theta^2/n^2$。哪个的 MSE 更小？

??? note "习题答案"
    **1.** $\mathbb E X=1/\lambda$，故矩估计为 $1/\bar X$；$\ell(\lambda)=n\log\lambda-\lambda\sum_i x_i$ 的零点给出 $\hat\lambda=1/\bar X$；由不变性，$\lambda^2$ 的 MLE 为 $1/\bar X^2$。

    **2.** $\bar x=2$，$\hat\mu=2$；$\hat\sigma^2=\frac1n\sum_ix_i^2-\bar x^2=\frac{40}{5}-4=4$；由不变性，$\mu^2$ 的 MLE 为 $\hat\mu^2=4$。

    **3.** $\operatorname{MSE}(\hat\theta_1)=\theta^2/n$，$\operatorname{MSE}(\hat\theta_2)=2\theta^2/n^2$。$n>2$ 时有偏的 $\hat\theta_2$ 更小，$n=2$ 时相等，$n=1$ 时无偏的 $\hat\theta_1$ 更小。

## 相关页面

- 先修：[概率论基础](../probability/foundations.md)、[随机样本的性质](random-sample.md)、[数据简化原理（充分性、极小充分、辅助统计量、完备性与指数族）](sufficiency-crlb.md)（充分性与完备性）、[统计推断](statistical-inference.md)。
- 后续：[假设检验](hypothesis-testing.md)、[区间估计](interval-estimation.md)、[大样本理论](asymptotic-theory.md)。
- 工具：[非线性方程求根](../numerical-analysis/nonlinear-equations.md)、[最小二乘问题](../numerical-linear-algebra/least-squares.md)（高斯误差下的 MLE）、[矩、大数律与中心极限定理](../probability/foundations-moments-limits.md)（矩估计的相合依据）。
- 延伸：[密度估计与 EM 算法](../../cs/ml/density-estimation.md)（EM 在混合模型中的应用）。

</details>

---

### 13. 数值分析｜误差分析与计算机算术

- **页面**：[误差分析与计算机算术](../docs/math/numerical-analysis/error-arithmetic.md)
- **审阅结论**：**小修**
- **选页理由**：选基础概念/判据页，覆盖误差度量、浮点数、误差传播与病态性、算法稳定性。
- **篇幅**：10,888 → 9,794 字符（重写后为原页的 90.0%）
- **清晰**：定义—定理—证明—数值例的顺序清楚，例 2.1 用具体浮点系统说明结合律失效，例 4.1 的递推不稳定也直观。
- **简洁**：10,888 → 9,794 字符（90.0%），4 例 4 题，删去 Kahan 求和后核心内容没有缺口。
- **合理**：符合数值分析模板；“有效数字—相对误差—机器精度”概念区分准确。
- **建议**：
  1. 定理 1.3 只陈述“有效数字 ⇒ 相对误差界”，但标题容易被读成等价；建议补一句“反向不成立”，或把标题改为“有效数字给出的相对误差界”。
  2. §1 与 §2 关于有效数字、机器精度、单位舍入误差的符号较多，可在节末加一张三行对照表。

<details>
<summary>展开重写后的完整页面（217 行，9,794 字符）</summary>

# 误差分析与计算机算术

数值计算只能使用有限精度算术，故须回答误差如何度量、传播与控制。本页先建立绝对误差、相对误差与有效数字，再描述浮点数系统与 IEEE 算术的边界行为，最后区分问题病态性与算法稳定性。

!!! tip "前置与后续"
    前置：微积分（Taylor 展开、中值定理）、[预备知识](../logic/preliminaries.md)；浮点表示见 [信息表示](../../cs/systems/ics/representation.md)，范数与条件数见 [向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。后续：[非线性方程求根](nonlinear-equations.md)、[线性方程组直接解法](linear-systems-direct.md)、[插值法](interpolation.md)、[数值积分与数值微分](numerical-integration.md)。

## 1. 误差的度量与有效数字

!!! abstract "定义 1.1（绝对误差与相对误差，absolute error and relative error）"
    设 $x\neq0$ 为精确值，$\bar x$ 为其近似值，称

    $$e=\bar x-x,\qquad e_r=\frac{\bar x-x}{x}$$

    分别为**绝对误差**（absolute error）与**相对误差**（relative error）。满足 $|e|\le\varepsilon$ 的 $\varepsilon$ 称为**绝对误差限**，满足 $|e_r|\le\varepsilon_r$ 的 $\varepsilon_r$ 称为**相对误差限**。

绝对误差与 $x$ 同量纲，相对误差无量纲；$1$ 厘米对 $1$ 米是灾难、对 $1$ 千米可忽略，故精度用相对误差衡量，浮点舍入控制的也正是它。

!!! abstract "定义 1.2（有效数字，significant digits）"
    设近似值 $\bar x$ 的十进制规格化形式为 $\bar x=\pm0.d_1d_2\cdots d_t\cdots\times10^{p}$，其中 $d_1\neq0$。若

    $$|\bar x-x|\le\tfrac12\times10^{p-t},$$

    则称 $\bar x$ 作为 $x$ 的近似有 $t$ 位**有效数字**（significant digits）。

!!! abstract "定理 1.3（有效数字与相对误差）"
    若 $\bar x=\pm0.d_1d_2\cdots\times10^{p}$（$d_1\neq0$）有 $t$ 位有效数字，则

    $$|e_r|\le\frac{10^{1-t}}{2d_1-10^{1-t}}\le\frac{10^{1-t}}{2d_1-1}.$$

    特别地，$d_1$ 不太小时 $|e_r|\lesssim\frac{1}{2d_1}10^{1-t}$。

??? note "证明"
    **要证**：$|e_r|\le\dfrac{10^{1-t}}{2d_1-10^{1-t}}\le\dfrac{10^{1-t}}{2d_1-1}$。

    由定义 1.2 得 $|e|\le\frac12\times10^{p-t}$，又 $|\bar x|\ge d_1\times10^{p-1}$，故 $|x|\ge|\bar x|-|e|\ge\big(d_1-\tfrac12\times10^{1-t}\big)10^{p-1}$。于是

    $$|e_r|=\frac{|e|}{|x|}\le\frac{\tfrac12\times10^{p-t}}{\big(d_1-\tfrac12\times10^{1-t}\big)10^{p-1}}=\frac{10^{1-t}}{2d_1-10^{1-t}}.$$

    由 $t\ge1$ 得 $10^{1-t}\le1$，故分母 $\ge2d_1-1$，第二个不等式成立。$\square$

!!! abstract "定义 1.4（截断误差与舍入误差，truncation error and rounding error）"
    用有限过程代替无限过程产生的误差称为**截断误差**（truncation error），有限精度算术产生的误差称为**舍入误差**（rounding error）。

## 2. 浮点数与计算机算术

!!! abstract "定义 2.1（浮点数系统，floating-point number system）"
    给定基数 $\beta\ge2$、精度 $t$、指数范围 $L<U$，

    $$\mathbb{F}(\beta,t,L,U)=\{0\}\cup\big\{\pm(0.d_1d_2\cdots d_t)_\beta\times\beta^{q}:\ L\le q\le U,\ 1\le d_1\le\beta-1\big\}.$$

    满足 $d_1\neq0$ 的数称为**规格化数**（normalized number）；$\varepsilon_{\mathrm{mach}}=\beta^{1-t}$ 称为**机器精度**（machine epsilon），即 $1$ 与下一个机器数之差。

正规格化数共 $(\beta-1)\beta^{t-1}(U-L+1)$ 个。

!!! abstract "定理 2.2（浮点舍入的相对误差界）"
    设 $x\neq0$ 在规格化范围内，$\mathrm{fl}(x)$ 为按最近舍入所得的机器数。则存在 $\delta$ 使

    $$\mathrm{fl}(x)=x(1+\delta),\qquad|\delta|\le u:=\tfrac12\beta^{1-t},$$

    称 $u$ 为**单位舍入误差**（unit roundoff）。

??? note "证明"
    **要证**：存在满足 $|\delta|\le u=\tfrac12\beta^{1-t}$ 的 $\delta$，使 $\mathrm{fl}(x)=x(1+\delta)$。

    设 $x$ 落在相邻机器数 $x_1<x<x_2$ 之间，$x\in[\beta^{q-1},\beta^{q})$。区间内机器数间距为 $\beta^{q-t}$，故最近舍入误差不超过半个间距：

    $$|\mathrm{fl}(x)-x|\le\tfrac12\beta^{q-t}.$$

    又 $x\ge x_1\ge\beta^{q-1}$，于是

    $$\left|\frac{\mathrm{fl}(x)-x}{x}\right|\le\frac{\tfrac12\beta^{q-t}}{\beta^{q-1}}=\tfrac12\beta^{1-t}=u.\qquad\square$$

一次舍入即乘以 $1+\delta$（$|\delta|\le u$），相对误差一阶相加。

**常见系统。** Marc-32 取 $\beta=2,t=24,L=-126,U=127$，得 $\varepsilon_{\mathrm{mach}}=2^{-23}\approx1.19\times10^{-7}$、$u=2^{-24}\approx5.96\times10^{-8}$；IEEE 754 双精度取 $t=53$、$L=-1022$、$U=1023$，得 $\varepsilon_{\mathrm{mach}}=2^{-52}\approx2.22\times10^{-16}$。$\varepsilon_{\mathrm{mach}}$ 与 $u$ 是两个量，不能互换。

!!! abstract "定义 2.3（上溢、下溢与 NaN）"
    在 $\mathbb{F}(\beta,t,L,U)$ 中：

    - 绝对值超过 $(1-\beta^{-t})\beta^{U}$ 时称**上溢**（overflow），返回 $\pm\infty$ 或终止；
    - 支持非规格化数时，$|x|<\beta^{L-1}$ 进入**次正规数**（subnormal）区间，再小则**下溢**（underflow）为 $0$；
    - $0/0$、$\infty-\infty$ 等无定义运算返回 **NaN**（not a number），且 NaN 的任何比较都为假。

!!! example "例 2.1（结合律失效）"
    在十进制三位舍入系统 $\mathbb{F}(10,3,-9,9)$ 中比较 $(1-1)+0.0004$ 与 $1+(-1+0.0004)$。

??? note "解答"
    小于 $1$ 的最大机器数为 $0.999$，它与 $1.00$ 的间距为 $10^{-3}$。先算括号：$1-1=0$，故 $(1-1)+0.0004=0.0004$。

    另一侧 $-1+0.0004=-0.9996$，距 $-1.00$ 为 $4\times10^{-4}$，故舍入为 $-1.00$，于是 $1+(-1.00)=0$。

    两路径结果不同，故浮点加法不满足结合律。$\square$

## 3. 误差传播与问题的病态性

!!! abstract "定理 3.1（误差传播的一阶公式）"
    设 $y=f(x_1,\dots,x_n)$ 在 $(x_1,\dots,x_n)$ 附近连续可微且 $f\neq0$，各 $x_i$ 的相对误差为 $\delta_i$（$|\delta_i|\ll1$）。则 $y$ 的相对误差一阶近似为

    $$\delta_y\approx\sum_{i=1}^{n}c_i\delta_i,\qquad c_i=\frac{x_i}{f}\frac{\partial f}{\partial x_i},$$

    称 $c_i$ 为**相对误差放大因子**，$\kappa=\sum_{i=1}^{n}|c_i|$ 为该计算问题的**条件数**（condition number）。

??? note "证明"
    **要证**：一阶近似下 $\delta_y\approx\sum_{i=1}^{n}c_i\delta_i$，且 $|\delta_y|\lesssim\kappa\max_i|\delta_i|$。

    记 $\tilde x_i=x_i(1+\delta_i)$。一阶 Taylor 展开给出

    $$f(\tilde x)-f(x)\approx\sum_{i=1}^{n}\frac{\partial f}{\partial x_i}x_i\delta_i.$$

    两端同除以 $y=f(x)$，得 $\delta_y\approx\sum_i\frac{x_i}{f}\frac{\partial f}{\partial x_i}\delta_i$；再由三角不等式

    $$|\delta_y|\lesssim\sum_{i=1}^{n}|c_i||\delta_i|\le\kappa\max_i|\delta_i|.\qquad\square$$

$\kappa$ 只依赖问题，与算法无关；$\kappa\gg1$ 为**病态问题**（ill-conditioned problem），否则为**良态问题**（well-conditioned problem）。病态问题的最坏误差放大可达 $\kappa$ 倍，任何算法都不能挽救，只能提高输入精度或改写问题。

乘法 $y=x_1x_2$ 与除法 $y=x_1/x_2$ 的放大因子分别为 $(1,1)$、$(1,-1)$，$\kappa=2$；加法的 $\kappa=\frac{|x_1|+|x_2|}{|x_1+x_2|}$，在异号相近数相加时爆炸。

两数相减 $y=x_1-x_2$ 的 $\kappa=\frac{|x_1|+|x_2|}{|x_1-x_2|}$，当 $x_1\approx x_2$ 时 $\kappa\to\infty$。这种**相近数相减的抵消**（cancellation）会抹掉高位有效数字，必须通过代数改写避免（例 5.1）。

## 4. 算法的数值稳定性

!!! abstract "定义 4.1（数值稳定性，numerical stability）"
    设算法对精确数据 $x$ 给出 $f(x)$，对扰动数据 $\tilde x$ 给出 $\tilde f(\tilde x)$。若对任意 $|\tilde x-x|\le\varepsilon$ 都有

    $$|\tilde f(\tilde x)-f(x)|=\mathcal{O}(\varepsilon)$$

    （放大因子与 $\varepsilon$ 无关），称该算法**数值稳定**（numerically stable）；若误差被放大到远大于 $\varepsilon$ 的量级，称其**不稳定**。

稳定性是算法的性质，病态性是问题的性质，不可混淆；对良态问题设计稳定算法，对病态问题事先识别。

!!! abstract "定义 4.2（向后误差与向后稳定，backward error and backward stability）"
    **向后误差分析**（backward error analysis）问的是结果是否恰为某个微小扰动数据的精确解；所需扰动量级为 $\mathcal{O}(u)$ 时称算法**向后稳定**（backward stable）。

带主元的 Gauss 消去法向后稳定，但向前误差仍会被条件数放大——稳定算法也救不了病态问题。

!!! abstract "定理 4.3（不稳定递推的误差放大）"
    设递推 $I_n=1-nI_{n-1}$ 由精确初值 $I_0$ 产生 $I_n$，$\tilde I_n$ 由初值 $I_0+\epsilon_0$ 产生。则第 $n$ 步误差为

    $$\tilde I_n-I_n=(-1)^{n}n!\,\epsilon_0,$$

    即误差按阶乘增长，该递推不稳定。

??? note "证明"
    **要证**：第 $n$ 步的绝对误差满足 $\epsilon_n=(-1)^{n}n!\,\epsilon_0$，从而 $|\epsilon_n|=n!\,|\epsilon_0|$ 按阶乘增长。

    记 $\epsilon_n=\tilde I_n-I_n$。把 $\tilde I_n=1-n\tilde I_{n-1}$ 与 $I_n=1-nI_{n-1}$ 相减，得 $\epsilon_n=-n\epsilon_{n-1}$。

    对 $n$ 归纳：$n=1$ 时 $\epsilon_1=-\epsilon_0$，符合 $(-1)^1 1!\,\epsilon_0$；设 $\epsilon_{n-1}=(-1)^{n-1}(n-1)!\epsilon_0$，则

    $$\epsilon_n=-n\epsilon_{n-1}=-n\cdot(-1)^{n-1}(n-1)!\,\epsilon_0=(-1)^{n}n!\,\epsilon_0.\qquad\square$$

!!! example "例 4.1（同一递推的两个方向）"
    设 $I_n=\int_0^1x^{n}e^{x-1}\,dx$（$n\ge0$）。证明 $n\ge1$ 时 $I_n=1-nI_{n-1}$ 且 $I_n\to0$，并说明正向递推不稳定而反向递推稳定。

??? note "解答"
    分部积分（取 $u=x^n$、$\mathrm{d}v=e^{x-1}\mathrm{d}x$）：

    $$I_n=\Big[x^{n}e^{x-1}\Big]_0^1-n\int_0^1x^{n-1}e^{x-1}\mathrm{d}x=1-nI_{n-1}.$$

    因 $e^{x-1}\le1$，有 $0<I_n\le\int_0^1x^n\mathrm{d}x=\frac{1}{n+1}$，故 $I_n\to0$。

    正向：由定理 4.3，误差放大 $n!$ 倍。双精度下 $\epsilon_0\sim10^{-16}$，$n=20$ 时 $20!\approx2.43\times10^{18}$，放大量已超过 $I_{20}$ 本身，结果完全失真。

    反向：由 $I_{n-1}=(1-I_n)/n$，误差满足 $|\epsilon_{n-1}|=|\epsilon_n|/n$。从 $I_{30}=0$ 起算（$I_{30}<1/31$，起始误差 $<0.032$），经 30 步误差缩小 $30!\approx2.65\times10^{32}$ 倍，$I_0$ 的误差 $<10^{-34}$。$\square$

## 例题

!!! example "例 5.1（相近数相减的抵消）"
    在 7 位十进制有效数字下计算 $\sqrt{10^6+1}-\sqrt{10^6}$，再与恒等式 $\sqrt{x+1}-\sqrt{x}=\frac{1}{\sqrt{x+1}+\sqrt{x}}$ 比较。

??? note "解答"
    直接计算：7 位有效数字下 $\sqrt{1000001}=1000.000$、$\sqrt{1000000}=1000.000$，相减得 $0$，有效数字全部丢失；而真值为 $4.99999875\times10^{-4}$。

    改用恒等式：

    $$\sqrt{1000001}-\sqrt{1000000}=\frac{1}{\sqrt{1000001}+\sqrt{1000000}}\approx\frac{1}{2000.000}=5.000000\times10^{-4},$$

    与真值的相对误差约 $2.5\times10^{-7}$，精度基本恢复。

    这里问题本身良态：$f(x)=\sqrt{x+1}-\sqrt{x}$ 满足 $\frac{xf'(x)}{f(x)}=-\frac12\sqrt{\frac{x}{x+1}}\approx-0.5$，条件数 $\kappa\approx0.5$。失精完全来自中间量 $\sqrt{10^6+1}$ 与 $\sqrt{10^6}$ 的相减，是算法不稳定；改写公式即消除抵消。$\square$

!!! example "例 5.2（二次方程求根的稳定化）"
    在 6 位有效数字算术下解 $x^{2}-1000x+1=0$，并给出稳定的求根方法。

??? note "解答"
    求根公式给出 $x_{1,2}=500\pm\sqrt{250000-1}$。6 位算术下 $\sqrt{249999}=499.999$，于是

    $$x_1=999.999,\qquad x_2=500-499.999=0.001,$$

    $x_2$ 只剩 1 位有效数字，而真值为 $x_2=0.001000001$。

    由韦达定理 $x_1x_2=1$，改用 $x_2=\frac{1}{x_1}=\frac{1}{999.999}=0.00100000$，6 位有效数字全部保住。

    一般地，对 $ax^2+bx+c=0$，先用公式算出 $|b|$ 较大一侧的那个根，另一个根由 $x_1x_2=c/a$ 得到，可完全避开相近数相减。$\square$

## 习题

1. 设 $\bar x=2.718$ 是 $\mathrm{e}$ 的近似值。求绝对误差限与相对误差限，并判断 $\bar x$ 有几位有效数字。
2. 证明浮点乘法满足交换律但不满足结合律，并用 $\mathbb{F}(10,3,-9,9)$ 给出反例。
3. 写出 $\mathbb{F}(10,3,-2,2)$ 中正规格化数的个数，并给出最大数、最小正规格化数与机器精度。
4. 设 $y=\frac{x_1x_2}{x_3}$（$x_i\neq0$）。求相对误差传播的一阶公式与该问题的条件数。

??? note "习题答案"
    **1.** $|e|\le\frac12\times10^{-3}=5\times10^{-4}$；又 $\bar x=0.2718\times10^1$，$p=1$，由 $0.5\times10^{1-t}=5\times10^{-4}$ 得 $t=4$，即 4 位有效数字。相对误差限为 $\frac{5\times10^{-4}}{2.718}\approx1.8\times10^{-4}$。

    **2.** 交换律：$xy=yx$ 作为实数的积相同，故 $\mathrm{fl}(xy)=\mathrm{fl}(yx)$。结合律：取 $a=1$、$b=-1$、$c=0.0004$，则 $(a+b)+c=0.0004$，而 $b+c=-0.9996$ 舍入为 $-1.00$，$a+(b+c)=0$，两者不等。

    **3.** 尾数有 $9\times10\times10=900$ 种，指数 $q\in\{-2,-1,0,1,2\}$ 有 5 种，故正规格化数 $4500$ 个。最大数 $0.999\times10^{2}=99.9$，最小正规格化数 $0.100\times10^{-2}=10^{-3}$，机器精度 $\varepsilon_{\mathrm{mach}}=10^{1-3}=10^{-2}$。

    **4.** 取对数 $\ln y=\ln x_1+\ln x_2-\ln x_3$，微分得 $\delta_y\approx\delta_1+\delta_2-\delta_3$，放大因子为 $(1,1,-1)$，条件数 $\kappa=1+1+1=3$。

## 相关页面

- 先修：[预备知识](../logic/preliminaries.md)、[信息表示：补码、浮点与编码](../../cs/systems/ics/representation.md)
- 后续：[非线性方程求根](nonlinear-equations.md)、[线性方程组直接解法](linear-systems-direct.md)、[插值法](interpolation.md)、[函数逼近与最小二乘拟合](approximation.md)、[数值积分与数值微分](numerical-integration.md)、[常微分方程数值解](ode.md)
- 对照：[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)、[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)

</details>

---

### 14. 数值线性代数｜高斯消去、LU 分解与灵敏度分析

- **页面**：[高斯消去、LU 分解与灵敏度分析](../docs/math/numerical-linear-algebra/gauss-lu.md)
- **审阅结论**：**通过**
- **选页理由**：选直接法主线页，覆盖 Gauss 变换、LU/Cholesky、选主元、条件数、向后误差与迭代改进。
- **篇幅**：17,603 → 15,647 字符（重写后为原页的 88.9%）
- **清晰**：构造—理论—误差的顺序清楚，算法 3.1/6.1 写成输入、循环与停止准则；例 7.2 修正了小主元反例。
- **简洁**：17,603 → 15,647 字符（88.9%），6 节 6 个折叠证明与 3 道数值例题，密度与篇幅匹配。
- **合理**：符合本课程“先建模、再算法、再评价”的骨架；定理 5.1、6.1 的假设（如 $1.01nu\le0.01$）写得完整。
- **建议**：
  1. §5 末“不同范数下的条件数只差与 $n$ 有关的常数倍”建议补上维数依赖的具体说明或一个 $\kappa_2$/$\kappa_\infty$ 比较，避免结论悬空。
  2. §6 可把“理论 $\rho_g\le2^{n-1}$、实际通常不超过 $n$”的两种情形标为经验判断，避免读者把常用观察当定理。

<details>
<summary>展开重写后的完整页面（221 行，15,647 字符）</summary>

# 高斯消去、LU 分解与灵敏度分析

求解 $A\boldsymbol{x}=\boldsymbol{b}$ 的直接法先把系数矩阵化为三角形矩阵的乘积，再用前代、回代求解。本页给出 Gauss 变换与 LU 分解、Cholesky 分解，并用条件数、向后误差和迭代改进说明有限精度下的误差行为；它属于课程的直接法主线，条件数见[向量范数与矩阵范数](norms.md)，QR 构造见[正交变换与 QR 分解](orthogonal-qr.md)。

!!! tip "前置与后续"
    前置：[向量范数与矩阵范数](norms.md)、[误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)；还需线性代数中的初等变换、顺序主子式与对称正定矩阵。
    后续：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[古典迭代法](classical-iteration.md)；工程实现见[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)。

## 1. 三角形方程组与 Gauss 变换

下三角方程组 $L\boldsymbol{y}=\boldsymbol{b}$ 用前代法、上三角方程组 $U\boldsymbol{x}=\boldsymbol{y}$ 用回代法，各需 $n^2$ 量级运算：

$$y_i=\frac{1}{l_{ii}}\left(b_i-\sum_{j=1}^{i-1}l_{ij}y_j\right),\quad i=1,\dots,n,$$

$$x_i=\frac{1}{u_{ii}}\left(y_i-\sum_{j=i+1}^{n}u_{ij}x_j\right),\quad i=n,n-1,\dots,1.$$

于是问题归结为把 $A$ 分解为下三角阵与上三角阵的乘积；工具是初等下三角阵。

!!! abstract "定义 1.1（Gauss 变换）"
    设 $\boldsymbol{l}_k=(0,\dots,0,l_{k+1,k},\dots,l_{nk})^T$ 的前 $k$ 个分量为零，$\boldsymbol{e}_k$ 是第 $k$ 个单位向量。称 $L_k=I-\boldsymbol{l}_k\boldsymbol{e}_k^T$ 为第 $k$ 个 **Gauss 变换**，$\boldsymbol{l}_k$ 为 **Gauss 向量**，分量 $l_{ik}$ 称为**乘数**。

!!! abstract "定理 1.1（Gauss 变换的性质）"
    对上述 $L_k$ 与任意 $\boldsymbol{x}\in\mathbb{R}^n$：$L_k^{-1}=I+\boldsymbol{l}_k\boldsymbol{e}_k^T$；$L_k\boldsymbol{x}$ 的前 $k$ 个分量不变，第 $i>k$ 个分量为 $x_i-l_{ik}x_k$；若 $x_k\ne0$，取 $l_{ik}=x_i/x_k$（$i>k$），则后 $n-k$ 个分量为零。

??? note "证明"
    **要证**：三条性质同时成立，其中取 $l_{ik}=x_i/x_k$（$i>k$）时后 $n-k$ 个分量为零。
    **已知**：$\boldsymbol{l}_k$ 的前 $k$ 个分量为零，故 $\boldsymbol{e}_k^T\boldsymbol{l}_k=0$；又 $\boldsymbol{e}_k^T\boldsymbol{x}=x_k$。
    **第一步**：由 $(I-\boldsymbol{l}_k\boldsymbol{e}_k^T)(I+\boldsymbol{l}_k\boldsymbol{e}_k^T)=I-\boldsymbol{l}_k(\boldsymbol{e}_k^T\boldsymbol{l}_k)\boldsymbol{e}_k^T=I$，得 $L_k^{-1}=I+\boldsymbol{l}_k\boldsymbol{e}_k^T$。
    **第二步**：$L_k\boldsymbol{x}=\boldsymbol{x}-x_k\boldsymbol{l}_k$，故 $i\le k$ 时分量不变、$i>k$ 时为 $x_i-l_{ik}x_k$。
    **第三步**：取 $l_{ik}=x_i/x_k$ 时后 $n-k$ 个分量为零。
    **结论**：三条性质均成立。 $\square$

## 2. Gauss 消去法与 LU 分解

令 $A^{(0)}=A$。第 $k$ 步取主元 $a_{kk}^{(k-1)}$，令乘数 $l_{ik}=a_{ik}^{(k-1)}/a_{kk}^{(k-1)}$（$i>k$），作 $A^{(k)}=L_kA^{(k-1)}$。由 $L_kA=A-\boldsymbol{l}_k(\boldsymbol{e}_k^TA)$，每步只需更新右下子块：

$$a_{ij}^{(k)}=a_{ij}^{(k-1)}-l_{ik}a_{kj}^{(k-1)},\quad i,j=k+1,\dots,n,$$

且 $a_{ik}^{(k)}=0$（$i>k$）。乘数 $l_{ik}$ 存入零元位置，故原地计算便同时得到 $L$ 与 $U$。经过 $n-1$ 步后 $U=A^{(n-1)}$，且

$$A=L_1^{-1}\cdots L_{n-1}^{-1}U=LU,\qquad L=I+\sum_{k=1}^{n-1}\boldsymbol{l}_k\boldsymbol{e}_k^T.$$

最后一步因 $j<i$ 时 $\boldsymbol{e}_j^T\boldsymbol{l}_i=0$ 而成立。$L$ 是单位下三角阵，其第 $(i,k)$ 元（$i>k$）恰为第 $k$ 步乘数；消元阶段运算量为 $\frac23n^3+O(n^2)$。

!!! abstract "定义 2.1（LU 分解）"
    若 $A=LU$，其中 $L$ 为单位下三角阵、$U$ 为上三角阵，则称其为 $A$ 的 **LU 分解**。

!!! abstract "定理 2.1（主元判据与 LU 分解的存在唯一性）"
    设 $A_i$ 为 $A$ 的 $i$ 阶顺序主子阵。对 $A\in\mathbb{R}^{n\times n}$，主元 $a_{ii}^{(i-1)}$（$i=1,\dots,k$）均不为零的充要条件是 $\det A_i\ne0$（$i=1,\dots,k$）。若 $\det A_i\ne0$（$i=1,\dots,n$），则存在唯一的单位下三角阵 $L$ 与上三角阵 $U$ 使 $A=LU$。

??? note "证明"
    **要证**：$a_{ii}^{(i-1)}\ne0$（$i=1,\dots,k$）当且仅当 $\Delta_i\ne0$（$i=1,\dots,k$），且全部 $\Delta_i\ne0$ 时 $LU$ 分解存在唯一。
    **已知**：记 $\Delta_i=\det A_i$，$(M)_k$ 为 $M$ 的左上 $k\times k$ 子块；$A^{(k-1)}=L_{k-1}\cdots L_1A$，各 $L_i$ 为单位下三角阵，其顺序主子阵的行列式为 $1$。
    **第一步（归纳）**：$k=1$ 时 $a_{11}^{(0)}=\Delta_1$。设结论对 $k-1$ 成立；若某个 $A_i$（$i<k$）奇异，则相应主元为零，结论两边同时不成立。故设 $\Delta_1,\dots,\Delta_{k-1}\ne0$，前 $k-1$ 步可做，且 $A^{(k-1)}$ 的左上 $k\times k$ 子块是上三角阵，对角元为 $a_{11}^{(0)},\dots,a_{kk}^{(k-1)}$。
    **第二步**：由 $(L_i)_k$ 为单位下三角阵及 $(A^{(k-1)})_k=(L_{k-1})_k\cdots(L_1)_kA_k$，取行列式得 $\Delta_k=\Delta_{k-1}a_{kk}^{(k-1)}$。因 $\Delta_{k-1}\ne0$，故 $\Delta_k\ne0$ 当且仅当 $a_{kk}^{(k-1)}\ne0$。
    **第三步（唯一性）**：若所有 $\Delta_k\ne0$，消元进行到底得 $A=LU$。若 $L_1U_1=L_2U_2$，则 $L_2^{-1}L_1=U_2U_1^{-1}$，左端为单位下三角阵、右端为上三角阵，故均为 $I$，从而 $L_1=L_2$、$U_1=U_2$。
    **结论**：主元判据与存在唯一性得证。 $\square$

## 3. 选主元三角分解

$A$ 非奇异不保证各阶顺序主子阵非奇异，顺序消元可能中断；即使主元非零，过小的主元也会产生很大的乘数并放大舍入误差。选主元用行或列交换把较大的元素换到主元位置。记 $I_{pq}$ 为交换单位阵第 $p,q$ 行（列）所得的初等置换矩阵：左乘交换行，右乘交换列。

全主元法在第 $k$ 步于右下子块中选

$$|a_{pq}^{(k-1)}|=\max\{|a_{ij}^{(k-1)}|:k\le i,j\le n\}.$$

若最大值为零，则消去终止（此时秩为 $k-1$）；否则交换第 $k,p$ 行（$P_k=I_{kp}$）与第 $k,q$ 列（$Q_k=I_{kq}$），再用新主元消元。

!!! abstract "定理 3.1（全主元三角分解）"
    设 $A\in\mathbb{R}^{n\times n}$，则存在排列矩阵 $P,Q$、单位下三角阵 $L$ 与上三角阵 $U$ 使 $PAQ=LU$，$|l_{ij}|\le1$，且 $U$ 的非零对角元个数等于 $\operatorname{rank}(A)$。

??? note "证明"
    **要证**：$PAQ=LU$、$|l_{ij}|\le1$，且 $U$ 的非零对角元数等于 $\operatorname{rank}(A)$。
    **已知**：每步乘数满足 $|l_{ik}|\le1$；$P_k=I_{kp}$、$Q_k=I_{kq}$（$p,q\ge k$），$L_i^{-1}=I+\boldsymbol{l}_i\boldsymbol{e}_i^T$。
    **第一步**：消去在 $r$ 步终止时 $L_rP_r\cdots L_1P_1AQ_1\cdots Q_r=U$。令 $P=P_r\cdots P_1$、$Q=Q_1\cdots Q_r$；把各 $P_k$ 移到左侧时 $P_kL_iP_k$ 只重排第 $i$ 列对角线以下的乘数。于是 $U=\hat LPAQ$，$\hat L$ 是若干列互不重叠的 Gauss 变换之积；取 $L=\hat L^{-1}$，其非对角元为被重排的乘数，故 $L$ 为单位下三角阵且 $|l_{ij}|\le1$。
    **第二步**：$P,Q$ 可逆且 $L$ 非奇异，故 $\operatorname{rank}(U)=\operatorname{rank}(A)$。过程停止时此前 $r$ 个主元非零、其后对角元为零，故 $U$ 的非零对角元数为 $r=\operatorname{rank}(A)$。
    **结论**：定理成立。 $\square$

列主元法只在第 $k$ 列对角线以下选主元：

$$|a_{pk}^{(k-1)}|=\max\{|a_{ik}^{(k-1)}|:k\le i\le n\},$$

只做行交换（$P_k=I_{kp}$）。由 $A$ 非奇异，每步第 $k$ 列残余不全为零，故过程进行到底且 $|l_{ik}|\le1$；定理 3.1 的证明取 $Q=I$ 即得 $PA=LU$。全主元法需约 $\frac13n^3$ 次比较，列主元法只需 $O(n^2)$ 次比较，数值稳定性却相当，因此成为中小型稠密方程组最常用的方法。

**算法 3.1（列主元三角分解与求解）** 输入 $A\in\mathbb{R}^{n\times n}$、$\boldsymbol{b}$，置 $P=I$。对 $k=1,\dots,n-1$：取 $p=\arg\max_{i\ge k}|a_{ik}^{(k-1)}|$；若最大值为零则停止（$A$ 奇异）；交换 $A$ 与 $P$ 的第 $k,p$ 行，对 $i>k$ 计算 $l_{ik}=a_{ik}^{(k-1)}/a_{kk}^{(k-1)}$ 并存入原位置，再更新右下块。最后解 $L\boldsymbol{y}=P\boldsymbol{b}$、$U\boldsymbol{x}=\boldsymbol{y}$。运算量 $\frac23n^3+O(n^2)$，除 $A$ 外只另存置换。

## 4. 平方根法

当 $A$ 对称正定时，全部顺序主子阵正定，消元过程无需选主元，且分解的运算量减半。

!!! abstract "定理 4.1（Cholesky 分解）"
    设 $A\in\mathbb{R}^{n\times n}$ 对称正定，则存在唯一的对角元全为正的下三角阵 $L$ 使 $A=LL^T$。该分解称为 **Cholesky 分解**，相应的求解方法称为**平方根法**。

??? note "证明"
    **要证**：存在唯一对角元全为正的下三角阵 $L$ 使 $A=LL^T$。
    **已知**：$A$ 对称正定，各阶顺序主子阵正定；由定理 2.1 写 $A=\widetilde LU$，$\widetilde L$ 为单位下三角阵。
    **第一步**：写 $U=D\widetilde U$，$D=\operatorname{diag}(u_{11},\dots,u_{nn})$，$\widetilde U$ 为单位上三角阵。由 $A^T=A$ 得 $\widetilde LD\widetilde U=\widetilde U^TD\widetilde L^T$；两端分别是单位下三角×上三角分解，由定理 2.1 的唯一性得 $\widetilde L=\widetilde U^T$ 且 $D\widetilde U=D\widetilde L^T$，故 $A=\widetilde LD\widetilde L^T$。
    **第二步**：取 $\boldsymbol{z}=\widetilde L^{-T}\boldsymbol{e}_i$，由 $A$ 正定得 $d_i=\boldsymbol{z}^TA\boldsymbol{z}>0$。令 $L=\widetilde L\operatorname{diag}(\sqrt{d_1},\dots,\sqrt{d_n})$，则 $A=LL^T$ 且 $l_{ii}>0$。
    **第三步**：若 $L_1L_1^T=L_2L_2^T$，写 $L_i=\overline L_iD_i^{1/2}$（$\overline L_i$ 为单位下三角阵，$D_i$ 的对角元为 $L_i$ 对角元的平方）；由定理 2.1 的唯一性得 $\overline L_1=\overline L_2$、$D_1=D_2$，再取正平方根得 $L_1=L_2$。
    **结论**：Cholesky 分解存在且唯一。 $\square$

比较 $A=LL^T$ 两边对应元素，可按列递推计算：

$$l_{kk}=\Big(a_{kk}-\sum_{p=1}^{k-1}l_{kp}^2\Big)^{1/2},\qquad l_{ik}=\frac{1}{l_{kk}}\Big(a_{ik}-\sum_{p=1}^{k-1}l_{ip}l_{kp}\Big),\quad i>k.$$

平方根法的运算量为 $\frac13n^3$，是 Gauss 消去法的一半；由 $a_{ii}=\sum_{k=1}^i l_{ik}^2$ 得 $|l_{ik}|\le\sqrt{a_{ii}}$，故计算稳定。若想避免开方，可求 $A=LDL^T$，其中 $L$ 为单位下三角阵、$D$ 为对角元为正的对角阵。对每个 $j=1,\dots,n$ 记 $v_k=d_kl_{jk}$（$k<j$），比较元素得

$$d_j=a_{jj}-\sum_{k=1}^{j-1}l_{jk}v_k,\qquad l_{ij}=\frac{1}{d_j}\Big(a_{ij}-\sum_{k=1}^{j-1}l_{ik}v_k\Big),\quad i>j.$$

$L$ 的严格下三角元与 $D$ 的对角元可在原矩阵位置上原地计算。此即**改进的平方根法**，运算量仍为 $\frac13n^3$；求得分解后解 $L\boldsymbol{y}=\boldsymbol{b}$ 与 $DL^T\boldsymbol{x}=\boldsymbol{y}$ 即可。

## 5. 线性方程组的灵敏度分析

条件数见[向量范数与矩阵范数](norms.md)；下面给出扰动界与数值现象。设 $A$ 非奇异，$A\boldsymbol{x}=\boldsymbol{b}$ 受扰动后变为 $(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$。例如 $A=\begin{pmatrix}2.0002&1.9998\\1.9998&2.0002\end{pmatrix}$、$\boldsymbol{b}=(4,4)^T$ 的解为 $(1,1)^T$，右端相对扰动 $5\times10^{-5}$ 使解相对误差达到 $1/2$（按 $\infty$ 范数），放大 $10^4$ 倍。

!!! abstract "定义 5.1（条件数）"
    设 $A\in\mathbb{R}^{n\times n}$ 非奇异，$\|\cdot\|$ 是满足 $\|I\|=1$ 的矩阵范数。称 $\kappa(A)=\|A\|\|A^{-1}\|$ 为线性方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 的**条件数**（condition number）；加下标如 $\kappa_2(A)=\|A\|_2\|A^{-1}\|_2$ 表示所用范数。$\kappa(A)$ 大时称问题是病态的。

对任意矩阵 $\Delta$，若 $\|\Delta\|<1$，则 $I+\Delta$ 可逆，且 $\|(I+\Delta)^{-1}\|\le(1-\|\Delta\|)^{-1}$。

!!! abstract "定理 5.1（扰动对解的影响）"
    设 $\|\cdot\|$ 满足 $\|I\|=1$，$A$ 非奇异，$\boldsymbol{b}\ne\boldsymbol{0}$，$\|A^{-1}\|\|\delta A\|<1$，且 $A\boldsymbol{x}=\boldsymbol{b}$、$(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$。则

    $$\frac{\|\delta\boldsymbol{x}\|}{\|\boldsymbol{x}\|}\le\frac{\kappa(A)}{1-\kappa(A)\|\delta A\|/\|A\|}\left(\frac{\|\delta A\|}{\|A\|}+\frac{\|\delta\boldsymbol{b}\|}{\|\boldsymbol{b}\|}\right).$$

??? note "证明"
    **要证**：在 $\|A^{-1}\|\|\delta A\|<1$ 下，解的相对误差满足上述估计。
    **已知**：$A$ 非奇异，$\boldsymbol{b}=A\boldsymbol{x}\ne\boldsymbol{0}$，$(A+\delta A)(\boldsymbol{x}+\delta\boldsymbol{x})=\boldsymbol{b}+\delta\boldsymbol{b}$；令 $\Delta=A^{-1}\delta A$，则 $\|\Delta\|<1$。
    **第一步**：两方程相减得 $(A+\delta A)\delta\boldsymbol{x}=\delta\boldsymbol{b}-\delta A\boldsymbol{x}$。写 $A+\delta A=A(I+\Delta)$，由 $\|\Delta\|<1$ 及上述标准估计知 $A+\delta A$ 可逆，故 $\delta\boldsymbol{x}=(I+\Delta)^{-1}A^{-1}(\delta\boldsymbol{b}-\delta A\boldsymbol{x})$。
    **第二步**：取范数得 $\|\delta\boldsymbol{x}\|\le\frac{\|A^{-1}\|}{1-\|A^{-1}\|\|\delta A\|}(\|\delta\boldsymbol{b}\|+\|\delta A\|\|\boldsymbol{x}\|)$。两边除以 $\|\boldsymbol{x}\|$，用 $\|\boldsymbol{b}\|\le\|A\|\|\boldsymbol{x}\|$ 即得。
    **结论**：估计成立。 $\square$

当 $\|\delta A\|/\|A\|$ 较小时，放大倍数近似为 $\kappa(A)$。不同范数下的条件数只差与 $n$ 有关的常数倍，故病态判断与范数无关。同一估计也给出逆矩阵的相对扰动界，并且 $A$ 到奇异矩阵集合的相对距离为 $1/\kappa_2(A)$——这两点见[向量范数与矩阵范数](norms.md)。

## 6. 列主元消去法的舍入误差与迭代改进

设浮点数系为 $(\beta,t,L,U)$，机器精度在舍入模式下为 $u=\frac12\beta^{1-t}$、截断模式下为 $u=\beta^{1-t}$。对范围内的实数 $x$ 有 $\mathrm{fl}(x)=x(1+\delta)$，对浮点数 $a,b$ 有 $\mathrm{fl}(a\circ b)=(a\circ b)(1+\delta)$（$|\delta|\le u$，$\circ\in\{+,-,\times,\div\}$）。若 $1.01nu\le0.01$，则 $\prod_{i=1}^n(1+\delta_i)=1+\delta$，$|\delta|\le1.01nu$。

!!! abstract "定理 6.1（列主元消去法的向后误差）"
    设 $A$ 为 $n\times n$ 浮点矩阵且非奇异，$1.01nu\le0.01$。用列主元 Gauss 消去法解 $A\boldsymbol{x}=\boldsymbol{b}$ 所得计算解 $\tilde{\boldsymbol{x}}$ 满足

    $$(A+\delta A)\tilde{\boldsymbol{x}}=\boldsymbol{b},\qquad \frac{\|\delta A\|_\infty}{\|A\|_\infty}\le4.09n^3\rho_g u,$$

    其中 $\widetilde U=(\tilde u_{ij})$ 为计算所得上三角因子，$\rho_g=\max_{i,j}|\tilde u_{ij}|/\max_{i,j}|a_{ij}|$ 称为**增长因子**。理论上 $\rho_g\le2^{n-1}$ 且上界可达到；实际计算中 $\rho_g$ 通常不超过 $n$。

??? note "证明"
    **要证**：计算解满足 $(A+\delta A)\tilde{\boldsymbol{x}}=\boldsymbol{b}$，且 $\|\delta A\|_\infty/\|A\|_\infty\le4.09n^3\rho_g u$。
    **已知**：$\widetilde P$ 为列主元产生的排列矩阵；(1) 计算所得因子满足 $\widetilde L\widetilde U=\widetilde PA+E$，$|E|\le2.05nu|\widetilde L||\widetilde U|$；(2) 三角方程组 $S\boldsymbol{x}=\boldsymbol{b}$ 的计算解满足 $(S+H)\tilde{\boldsymbol{x}}=\boldsymbol{b}$，$|H|\le1.01nu|S|$；又列主元给出 $|\tilde l_{ij}|\le1$，故 $\|\widetilde L\|_\infty\le n$，且 $\|\widetilde U\|_\infty\le n\rho_g\|A\|_\infty$。
    **第一步**：对 $\widetilde L\boldsymbol{y}=\widetilde P\boldsymbol{b}$ 与 $\widetilde U\boldsymbol{x}=\boldsymbol{y}$ 连续应用 (2)，得 $(\widetilde L+F)(\widetilde U+G)\tilde{\boldsymbol{x}}=\widetilde P\boldsymbol{b}$，其中 $|F|\le1.01nu|\widetilde L|$、$|G|\le1.01nu|\widetilde U|$。
    **第二步**：代入 (1) 得 $(A+\delta A)\tilde{\boldsymbol{x}}=\boldsymbol{b}$，其中 $\delta A=\widetilde P^T(E+F\widetilde U+\widetilde LG+FG)$。由 $1.01nu\le0.01$ 得 $|\delta A|\le4.09nu\widetilde P^T|\widetilde L||\widetilde U|$。
    **第三步**：取无穷范数并用上述范数界，得 $\|\delta A\|_\infty\le4.09nu\|\widetilde L\|_\infty\|\widetilde U\|_\infty\le4.09n^3\rho_g u\|A\|_\infty$。
    **结论**：估计成立，列主元 Gauss 消去法在向后误差意义下稳定。 $\square$

由于 $\rho_g$ 通常很小，这个向后误差通常小于测量误差。

设计算解为 $\hat{\boldsymbol{x}}$，残差 $\boldsymbol{r}=\boldsymbol{b}-A\hat{\boldsymbol{x}}$。由 $\boldsymbol{r}=A(\boldsymbol{x}-\hat{\boldsymbol{x}})$ 与 $\|\boldsymbol{b}\|_\infty\le\|A\|_\infty\|\boldsymbol{x}\|_\infty$ 得

$$\frac{\|\boldsymbol{x}-\hat{\boldsymbol{x}}\|_\infty}{\|\boldsymbol{x}\|_\infty}\le\kappa_\infty(A)\frac{\|\boldsymbol{r}\|_\infty}{\|\boldsymbol{b}\|_\infty}.$$

因此估计出 $\|A^{-1}\|_\infty$ 后，可用残差给出精度估计；实际中可用**盲人爬山法**等迭代法估计它，每轮只需用已有 $LU$ 分解解两个三角方程组，代价 $O(n^2)$。

若精度仍不足，可用如下迭代改进；$A$ 病态不严重时它可使计算精度达到机器精度，$A$ 十分病态时改进效果有限。

**算法 6.1（迭代改进）** 输入计算解 $\hat{\boldsymbol{x}}$、已有 $LU$ 分解与容差 $\varepsilon$。循环：以较高精度计算 $\boldsymbol{r}=\boldsymbol{b}-A\hat{\boldsymbol{x}}$；解 $A\boldsymbol{z}=\boldsymbol{r}$；令 $\boldsymbol{x}=\hat{\boldsymbol{x}}+\boldsymbol{z}$；若 $\|\boldsymbol{x}-\hat{\boldsymbol{x}}\|_\infty/\|\boldsymbol{x}\|_\infty\le\varepsilon$ 则停止并输出 $\boldsymbol{x}$，否则令 $\hat{\boldsymbol{x}}\leftarrow\boldsymbol{x}$ 继续。每步代价 $O(n^2)$。

## 例题

!!! example "例 7.1（LU 分解与求解）"
    设 $A=\begin{pmatrix}1&4&7\\2&5&8\\3&6&10\end{pmatrix}$，$\boldsymbol{b}=(12,15,19)^T$。求 $A$ 的 $LU$ 分解并解 $A\boldsymbol{x}=\boldsymbol{b}$。

??? note "解答"
    **解**：第一步乘数 $l_{21}=2$、$l_{31}=3$，消元得

    $$A^{(1)}=\begin{pmatrix}1&4&7\\0&-3&-6\\0&-6&-11\end{pmatrix}.$$

    第二步乘数 $l_{32}=2$，于是

    $$U=\begin{pmatrix}1&4&7\\0&-3&-6\\0&0&1\end{pmatrix},\qquad L=\begin{pmatrix}1&0&0\\2&1&0\\3&2&1\end{pmatrix}.$$

    前代解 $L\boldsymbol{y}=\boldsymbol{b}$ 得 $\boldsymbol{y}=(12,-9,1)^T$；回代解 $U\boldsymbol{x}=\boldsymbol{y}$ 得 $\boldsymbol{x}=(1,1,1)^T$。

!!! example "例 7.2（小主元与列主元）"
    在 3 位有效数字的十进制浮点运算下解 $\begin{pmatrix}0.0001&3\\2&4\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}4\\1\end{pmatrix}$，比较不选主元与列主元的结果。

??? note "解答"
    **解**：精确解 $\boldsymbol{x}_*\approx(-2.167,1.333)^T$。

    不选主元：$l_{21}=2.00\times10^4$，$\mathrm{fl}(4-2.00\times10^4\cdot3)=-6.00\times10^4$，$\mathrm{fl}(1-2.00\times10^4\cdot4)=-8.00\times10^4$，故 $x_2=1.33$，$x_1=\mathrm{fl}((4-3\times1.33)/0.0001)=100$，得 $\hat{\boldsymbol{x}}\approx(100,1.33)^T$。

    列主元：交换两行后 $l_{21}=5.00\times10^{-5}$，$\mathrm{fl}(3-5.00\times10^{-5}\cdot4)=3.00$，$\mathrm{fl}(4-5.00\times10^{-5})=4.00$，故 $x_2=1.33$，$x_1=\mathrm{fl}((1-4\times1.33)/2)=-2.16$，得 $\hat{\boldsymbol{x}}\approx(-2.16,1.33)^T$。

!!! example "例 7.3（改进的平方根法）"
    用改进的平方根法求 $A=\begin{pmatrix}4&-2&4&2\\-2&10&-2&-7\\4&-2&8&4\\2&-7&4&7\end{pmatrix}$ 的 $LDL^T$ 分解，并解 $A\boldsymbol{x}=\boldsymbol{b}$，其中 $\boldsymbol{b}=(8,2,16,6)^T$。

??? note "解答"
    **解**：依次算得 $d_1=4$，$l_{21}=-1/2,l_{31}=1,l_{41}=1/2$；$d_2=9,l_{32}=0,l_{42}=-2/3$；$d_3=4,l_{43}=1/2$；$d_4=1$。故

    $$L=\begin{pmatrix}1&0&0&0\\-1/2&1&0&0\\1&0&1&0\\1/2&-2/3&1/2&1\end{pmatrix},\qquad D=\operatorname{diag}(4,9,4,1).$$

    解 $L\boldsymbol{z}=\boldsymbol{b}$ 得 $\boldsymbol{z}=(8,6,8,2)^T$，解 $D\boldsymbol{y}=\boldsymbol{z}$ 得 $\boldsymbol{y}=(2,2/3,2,2)^T$，再解 $L^T\boldsymbol{x}=\boldsymbol{y}$ 得 $\boldsymbol{x}=(1,2,1,2)^T$。

## 习题

1. 用前代法解 $L\boldsymbol{y}=\boldsymbol{b}$，其中 $L=\begin{pmatrix}1&0&0\\2&1&0\\-1&3&1\end{pmatrix}$，$\boldsymbol{b}=(1,3,6)^T$。
2. 求一个 $3\times3$ Gauss 变换 $L_1$，使 $L_1(2,3,4)^T=(2,7,8)^T$。
3. 设 $A=\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}$，$A_{11}$ 非奇异，$S=A_{22}-A_{21}A_{11}^{-1}A_{12}$ 称为 Schur 补。证明：若 $A_{11}$ 有 $LU$ 分解，则经过 $k$ 步 Gauss 消去后，$S$ 正好等于 $A_{22}^{(k)}$（$k$ 为 $A_{11}$ 的阶数）。

??? note "习题答案"
    **1.** $y_1=1$，$y_2=3-2=1$，$y_3=6-(-1)-3=4$，即 $\boldsymbol{y}=(1,1,4)^T$。
    **2.** 取 $L_1=I-\boldsymbol{l}_1\boldsymbol{e}_1^T$。由 $(L_1\boldsymbol{x})_2=3-2l_{21}=7$、$(L_1\boldsymbol{x})_3=4-2l_{31}=8$ 得 $l_{21}=-2$、$l_{31}=-2$，故

    $$L_1=\begin{pmatrix}1&0&0\\2&1&0\\2&0&1\end{pmatrix}.$$

    **3.** 将 $A$ 作分块 $LU$ 分解：$A_{11}=L_{11}U_{11}$，$L_{21}U_{11}=A_{21}$，$L_{11}U_{12}=A_{12}$。$k$ 步消去后上三角块为 $U_{11},U_{12}$，右下块更新为 $A_{22}-L_{21}U_{12}=A_{22}-A_{21}U_{11}^{-1}L_{11}^{-1}A_{12}=A_{22}-A_{21}A_{11}^{-1}A_{12}=S$，这正是 $A_{22}^{(k)}$。

## 相关页面

- 先修：[向量范数与矩阵范数](norms.md)、[误差分析与计算机算术](../numerical-analysis/error-arithmetic.md)
- 后续：[正交变换与 QR 分解](orthogonal-qr.md)、[最小二乘问题](least-squares.md)、[古典迭代法](classical-iteration.md)
- 算法实现：[线性方程组直接解法](../numerical-analysis/linear-systems-direct.md)
- 专题：[奇异值分解与低秩逼近](svd.md)、[特征值问题的数值方法](eigenvalue.md)

</details>

---

### 15. 最优化｜凸集、凸组合与凸包

- **页面**：[凸集、凸组合与凸包](../docs/math/opt/convex-sets-basics.md)
- **审阅结论**：**小修**
- **选页理由**：选理论主题页，覆盖仿射集与凸集、封闭性、凸组合与凸包、仿射包与锥组合。
- **篇幅**：10,267 → 9,060 字符（重写后为原页的 88.2%）
- **清晰**：定义与定理层次清楚，凸包最小性的双向包含证明尤其完整。
- **简洁**：10,267 → 9,060 字符（88.2%），4 节 2 例 3 题，精简重复旁注后适合作为最优化理论入口。
- **合理**：骨架与模板相符；问题在于定理 2.1 的陈述列了四条封闭性，证明却只证“任意多凸集的交”，其余留给习题，编号定理与证明的范围没有一一对应。
- **建议**：
  1. 把定理 2.1 拆成“定理 2.1（凸集对交封闭）”与“定理 2.2（和、数乘、闭包）”；至少把“其余条款见习题 1、2”写进定理标题或陈述，避免读者误以为证明覆盖四条。
  2. 定义 1.2/3.2 后可各补一句读法，帮助读者把“凸组合”与“凸包最小性”联系起来。

<details>
<summary>展开重写后的完整页面（157 行，9,060 字符）</summary>

# 凸集、凸组合与凸包

本页回答「什么样的集合是凸的」：从仿射集与凸集的定义出发，用凸组合刻画凸集并证明凸包是包含 $S$ 的最小凸集，再引入仿射包与锥组合，最后说明凸集对交、和与缩放的封闭性。凸组合与凸包的刻画给出判定凸集的基本流程，封闭性则是拼装复杂可行域的依据。

!!! tip "前置与后续"
    前置：集合的交与映射的原像见[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)，向量与矩阵的度量见[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)。
    后续：第一批具体凸集见[常见凸集与范数](convex-sets-common.md)，凸集上的函数判别见[凸函数](convex-functions.md)。

## 1. 仿射集与凸集

凸性比较的是两点之间的线段；把线段放宽为整条直线，得到仿射集。

!!! abstract "定义 1.1（仿射集）"
    若集合 $C\subseteq\mathbb{R}^n$ 对任意 $\boldsymbol{x}_1,\boldsymbol{x}_2\in C$ 与任意 $\theta\in\mathbb{R}$ 都满足 $\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\in C$，则称 $C$ 为**仿射集**（affine set）。

!!! abstract "定义 1.2（凸集）"
    若集合 $C\subseteq\mathbb{R}^n$ 对任意 $\boldsymbol{x}_1,\boldsymbol{x}_2\in C$ 与 $0\le\theta\le1$ 都满足 $\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\in C$，则称 $C$ 为**凸集**（convex set）。

定义 1.2 把 $\theta$ 限制在 $[0,1]$，条件比定义 1.1 弱，所以每个仿射集都是凸集，反之不然；线性方程组 $A\boldsymbol{x}=\boldsymbol{b}$ 的解集是仿射集。

## 2. 凸集对交、和与缩放的封闭性

把复杂集合拆成已知凸集再拼装，需要知道交、和与数乘都不破坏凸性。

!!! abstract "定理 2.1（凸集对常用运算的封闭性）"
    设 $C,D\subseteq\mathbb{R}^n$ 是凸集，$k\in\mathbb{R}$，$\{C_{\alpha}\}_{\alpha\in\mathcal{A}}$ 是任意一族凸集（指标集 $\mathcal{A}$ 可以无限）。则
    - $kC=\{k\boldsymbol{x}\mid \boldsymbol{x}\in C\}$ 是凸集；
    - $C+D=\{\boldsymbol{x}+\boldsymbol{y}\mid \boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 是凸集；
    - $\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 是凸集；
    - 内点集 $\operatorname{int}C$ 与闭包 $\operatorname{cl}C$ 是凸集。

下面只证明第三条，它不要求 $\mathcal{A}$ 有限；其余三条同型，习题 1、2 补上其中两条。

??? note "证明（任意多凸集的交）"
    **要证**：若每个 $C_{\alpha}$（$\alpha\in\mathcal{A}$）是凸集，则 $\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 是凸集。
    
    **已知**：定义 1.2；$\boldsymbol{z}\in\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 当且仅当对每个 $\alpha\in\mathcal{A}$ 都有 $\boldsymbol{z}\in C_{\alpha}$。
    
    **第一步（写出待验证的对象）**：任取 $\boldsymbol{x},\boldsymbol{y}\in\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}$ 与 $\theta\in[0,1]$，令 $\boldsymbol{z}=\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}$；按定义 1.2 只需证 $\boldsymbol{z}$ 属于交集。
    
    **第二步（逐个指标验证）**：固定 $\alpha\in\mathcal{A}$。由交集的定义有 $\boldsymbol{x},\boldsymbol{y}\in C_{\alpha}$，再由 $C_{\alpha}$ 的凸性得 $\boldsymbol{z}=\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}\in C_{\alpha}$。
    
    **第三步（把「每个 $\alpha$」收回交集）**：第二步对任意取定的 $\alpha$ 都成立，故
    
    $$\boldsymbol{z}\in C_{\alpha}\ \text{对一切}\ \alpha\in\mathcal{A},\quad\text{即}\quad\boldsymbol{z}\in\bigcap_{\alpha\in\mathcal{A}}C_{\alpha}.$$
    
    论证未用到 $\mathcal{A}$ 有限，故无穷多个凸集的交仍凸。
    
    **结论**：任意多个凸集的交仍凸。$\square$

只要把集合写成若干半空间、超平面或半正定锥的交，凸性自动成立（见[常见凸集与范数](convex-sets-common.md)）。

## 3. 凸组合、凸包与凸集判据

对定义 1.2 反复使用，得到有限个点的组合；把它们取遍，得到包含原集合的最小凸集。

!!! abstract "定义 3.1（凸组合）"
    给定 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_k\in\mathbb{R}^n$，形如 $\boldsymbol{x}=\theta_1\boldsymbol{x}_1+\dots+\theta_k\boldsymbol{x}_k$、其中 $\theta_i\ge0$ 且 $\sum_{i=1}^{k}\theta_i=1$ 的点称为这组点的**凸组合**（convex combination）。

!!! abstract "定义 3.2（凸包）"
    集合 $S\subseteq\mathbb{R}^n$ 的所有有限凸组合构成的点集称为 $S$ 的**凸包**（convex hull），记作 $\operatorname{conv}S$。

$\mathbb{R}^2$ 中凸包就是橡皮筋把 $S$ 箍出的区域；「最小」的含义由定理 3.2 给出。

!!! abstract "定理 3.1（凸集与凸组合的相互刻画）"
    设 $S\subseteq\mathbb{R}^n$，则 $S$ 是凸集当且仅当 $\operatorname{conv}S=S$。

??? note "证明"
    **要证**：$S$ 是凸集当且仅当 $\operatorname{conv}S\subseteq S$（因 $S\subseteq\operatorname{conv}S$ 恒成立，两者等价）。
    
    **已知**：定义 1.2、定义 3.1、定义 3.2；$k=1$ 的凸组合就是该点本身，故 $S\subseteq\operatorname{conv}S$。
    
    **第一步（化简目标）**：只需证「$S$ 凸 $\iff$ 每个有限凸组合都落在 $S$ 内」；$S=\varnothing$ 时平凡，以下设 $S\neq\varnothing$。
    
    **第二步（$S$ 凸 $\Rightarrow$ $\operatorname{conv}S\subseteq S$）**：对凸组合所含点数 $k$ 归纳。$k=1$ 时 $\boldsymbol{x}=\boldsymbol{x}_1\in S$。设 $k-1$ 个点的凸组合都在 $S$ 内，取 $\boldsymbol{x}=\sum_{i=1}^k\theta_i\boldsymbol{x}_i$：若 $\sum_{i<k}\theta_i=0$，则 $\theta_k=1$ 且 $\boldsymbol{x}=\boldsymbol{x}_k\in S$；否则 $1-\theta_k=\sum_{i<k}\theta_i>0$，可写成
    
    $$\boldsymbol{x}=(1-\theta_k)\sum_{i<k}\frac{\theta_i}{1-\theta_k}\boldsymbol{x}_i+\theta_k\boldsymbol{x}_k\in S,$$
    
    内层和是 $k-1$ 个点的凸组合，由归纳假设属于 $S$；再由 $S$ 凸得 $\boldsymbol{x}\in S$。
    
    **第三步（$\operatorname{conv}S\subseteq S\Rightarrow S$ 凸）**：取 $\boldsymbol{x},\boldsymbol{y}\in S$ 与 $\theta\in[0,1]$，则 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}$ 是 $S$ 中两点的凸组合，属于 $\operatorname{conv}S\subseteq S$，故 $S$ 对任意两点的线段封闭，即凸。
    
    **结论**：$S$ 是凸集当且仅当它对有限凸组合封闭，即 $\operatorname{conv}S=S$。$\square$

凸集因此等价于对有限凸组合封闭，判定时不必逐对验证线段。

!!! abstract "定理 3.2（凸包是包含 $S$ 的最小凸集）"
    对任意 $S\subseteq\mathbb{R}^n$，$\operatorname{conv}S$ 等于包含 $S$ 的一切凸集之交，也是按包含关系最小的、含 $S$ 的凸集。

??? note "证明"
    **要证**：记 $X=\bigcap\{C\supseteq S\mid C\ \text{是凸集}\}$，则 $X=\operatorname{conv}S$。
    
    **已知**：定理 2.1 第三条（任意多个凸集的交仍凸）；定理 3.1（$C$ 凸 $\iff$ $\operatorname{conv}C=C$）；$S\subseteq\operatorname{conv}S$；$S\subseteq T$ 蕴含 $\operatorname{conv}S\subseteq\operatorname{conv}T$。
    
    **第一步（确认 $X$ 是含 $S$ 的凸集）**：族中每个集合都含 $S$，故 $S\subseteq X$；由定理 2.1 第三条，$X$ 是凸集之交，故 $X$ 凸。
    
    **第二步（$X\subseteq\operatorname{conv}S$）**：$\operatorname{conv}S$ 含 $S$；两个有限凸组合的混合 $\sum_i\theta\theta_i\boldsymbol{x}_i+\sum_j(1-\theta)\theta'_j\boldsymbol{y}_j$ 仍是有限凸组合，故 $\operatorname{conv}S$ 凸，于是它属于被交的族，从而 $X\subseteq\operatorname{conv}S$。
    
    **第三步（$\operatorname{conv}S\subseteq X$）**：由 $S\subseteq X$ 得 $\operatorname{conv}S\subseteq\operatorname{conv}X$；第一步已证 $X$ 凸，由定理 3.1 得 $\operatorname{conv}X=X$，故 $\operatorname{conv}S\subseteq X$。
    
    **结论**：两向包含合并得 $X=\operatorname{conv}S$。$\square$

凸包因此也可以定义成包含 $S$ 的最小凸集，便于做抽象论证。

## 4. 仿射包与锥组合

把凸组合的系数条件放松或收紧，得到两类相关对象：仿射组合取消非负性，锥组合取消系数和为一。

!!! abstract "定义 4.1（仿射组合与仿射包）"
    把定义 3.1 中的 $\theta_i\ge0$ 放宽为 $\theta_i\in\mathbb{R}$（仍要求 $\sum_i\theta_i=1$），所得的点称为**仿射组合**（affine combination）；$S$ 的全体仿射组合构成的集合称为 $S$ 的**仿射包**（affine hull），记作 $\operatorname{aff}S$，它是包含 $S$ 的最小仿射集。

$\mathbb{R}^3$ 中一个圆盘的仿射包就是它所在的整张平面。

!!! abstract "定义 4.2（锥、凸锥与锥组合）"
    若 $\boldsymbol{x}\in K$ 与 $t\ge0$ 蕴含 $t\boldsymbol{x}\in K$，则称 $K$ 为**锥**（cone）；锥同时是凸集时称为**凸锥**（convex cone）。形如 $\boldsymbol{x}=\sum_{i=1}^{k}\theta_i\boldsymbol{x}_i$、其中 $\theta_i\ge0$ 的点称为 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_k$ 的**锥组合**（conic combination）；$K$ 是凸锥当且仅当它对一切锥组合封闭。

锥组合不要求系数和为一，所以凸锥含从原点出发的射线；$\mathbb{R}^2$ 中两个不共线非零向量生成的凸锥是一个角域。

## 例题

!!! example "例 1（判断点是否在凸包里）"
    设 $S=\{(0,0),(2,0),(1,2),(1,1)\}$，求 $\operatorname{conv}S$，并判断 $\boldsymbol{p}=(1,1)$ 与 $\boldsymbol{q}=(1,0.5)$ 是否属于 $\operatorname{conv}S$。

??? note "解答"
    $S$ 中三点 $(0,0),(2,0),(1,2)$ 生成的凸包是三角形 $T$；而 $\boldsymbol{p}=\frac14(0,0)+\frac14(2,0)+\frac12(1,2)\in T$，所以加入 $\boldsymbol{p}$ 不扩大凸包，$\operatorname{conv}S=T$。
    
    对 $\boldsymbol{q}$ 解 $\alpha(0,0)+\beta(2,0)+\gamma(1,2)=(1,0.5)$，得 $\gamma=0.25$、$\beta=0.375$、$\alpha=0.375$，三者非负且和为 $1$，故 $\boldsymbol{q}\in\operatorname{conv}S$。

!!! example "例 2（凸锥与锥组合）"
    设 $\boldsymbol{u}=(1,0)$、$\boldsymbol{v}=(1,1)$，求它们生成的凸锥 $K=\{\alpha\boldsymbol{u}+\beta\boldsymbol{v}\mid\alpha\ge0,\ \beta\ge0\}$，并判断 $(3,1)$ 与 $(1,3)$ 是否属于 $K$。

??? note "解答"
    按定义 4.2，$K=\{(\alpha+\beta,\beta)\mid\alpha,\beta\ge0\}$。令 $(x_1,x_2)=(\alpha+\beta,\beta)$，则 $\beta=x_2\ge0$、$\alpha=x_1-x_2\ge0$，故 $K=\{(x_1,x_2)\mid x_2\ge0,\ x_1\ge x_2\}$，是以原点为顶点、夹在两条射线之间的角域。
    
    $(3,1)$ 满足 $x_2=1\ge0$、$x_1=3\ge1=x_2$，取 $\beta=1$、$\alpha=2$ 得 $\alpha\boldsymbol{u}+\beta\boldsymbol{v}=(3,1)$，故 $(3,1)\in K$；$(1,3)$ 不满足 $x_1\ge x_2$，故不属于 $K$。这也说明锥组合不要求系数和为一：$K$ 中的点可沿射线任意远离原点。

## 习题

1. 设 $C,D\subseteq\mathbb{R}^n$ 是凸集，用定义 1.2 证明 $C+D=\{\boldsymbol{x}+\boldsymbol{y}\mid\boldsymbol{x}\in C,\ \boldsymbol{y}\in D\}$ 是凸集。
2. 设 $C\subseteq\mathbb{R}^n$ 是凸集，证明内点集 $\operatorname{int}C$ 与闭包 $\operatorname{cl}C$ 都是凸集，即补上定理 2.1 的第四条。
3. 举出一对凸集使它们的并集不是凸集，并说明定理 2.1 为什么不能把「交」换成「并」。

??? note "习题答案"
    **1.** 设 $\boldsymbol{z}_1=\boldsymbol{x}_1+\boldsymbol{y}_1$、$\boldsymbol{z}_2=\boldsymbol{x}_2+\boldsymbol{y}_2$ 属于 $C+D$，$\theta\in[0,1]$，则 $\theta\boldsymbol{z}_1+(1-\theta)\boldsymbol{z}_2=\big(\theta\boldsymbol{x}_1+(1-\theta)\boldsymbol{x}_2\big)+\big(\theta\boldsymbol{y}_1+(1-\theta)\boldsymbol{y}_2\big)$，两个括号分别属于 $C$ 与 $D$，故凸组合仍在 $C+D$ 中。
    
    **2.** 记 $B(\boldsymbol{x},r)$ 为以 $\boldsymbol{x}$ 为心、$r$ 为半径的开球。内点：设 $B(\boldsymbol{x},r),B(\boldsymbol{y},r)\subseteq C$，则对 $\|\boldsymbol{w}\|<r$ 有 $\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y}+\boldsymbol{w}=\theta(\boldsymbol{x}+\boldsymbol{w})+(1-\theta)(\boldsymbol{y}+\boldsymbol{w})\in C$，故 $B(\theta\boldsymbol{x}+(1-\theta)\boldsymbol{y},r)\subseteq C$。闭包：取 $\boldsymbol{x}_k,\boldsymbol{y}_k\in C$ 且 $\boldsymbol{x}_k\to\boldsymbol{x}$、$\boldsymbol{y}_k\to\boldsymbol{y}$，由凸性 $\theta\boldsymbol{x}_k+(1-\theta)\boldsymbol{y}_k\in C$，取极限即得。
    
    **3.** 取 $C=\{(x,0)\mid x\ge0\}$ 与 $D=\{(0,y)\mid y\ge0\}$，二者都是凸集，但 $(1,0)$ 与 $(0,1)$ 的中点 $(1/2,1/2)\notin C\cup D$，故并集不凸。定理 2.1 第三条的证明只用「$\boldsymbol{z}$ 属于每个 $C_\alpha$」，而 $\boldsymbol{z}\in C\cup D$ 只保证属于其中一个，无法逐项验证。

## 相关页面

- 概览：[凸集](convex-sets.md)
- 同组：[常见凸集与范数](convex-sets-common.md)
- 同组：[保凸运算与分离超平面](convex-sets-operations.md)
- 前置：[预备知识：集合、Peano 公理与可数集](../logic/preliminaries.md)、[向量范数与矩阵范数](../numerical-linear-algebra/norms.md)
- 后续：[凸函数](convex-functions.md)
- 栏目索引：[最优化](index.md)

</details>

---

### 16. 运筹学｜线性规划

- **页面**：[线性规划](../docs/math/or/linear-programming.md)
- **审阅结论**：**小修**
- **选页理由**：选模型—判据—解法页，从标准型、可行域与基可行解、检验数判据到单纯形法与人工变量法。
- **篇幅**：14,095 → 12,631 字符（重写后为原页的 89.6%）
- **清晰**：大 M 法、两阶段法与单纯形步的证明都能追踪；例题的图解法、单纯形表与两阶段法覆盖了主要方法。
- **简洁**：14,095 → 12,631 字符（89.6%），正文压缩了重复动机，但 §5 同时装下退化/循环、多解、无界、不可行与三类管理应用，局部密度偏高。
- **合理**：符合运筹学模板的 5 节骨架；理论陈述与证明基本齐全。
- **建议**：
  1. 把 §5 拆成“退化与特殊情形”和“管理应用”两节（仍在 4–6 节内），或把三类应用改成“情境/模型/结果”小表，降低单节负载。
  2. §4 大 M 法与两阶段法都给了正确性证明；可再在开头用一句对比“大 M 需选择充分大的参数，两阶段把选择换成可判定检验”，帮助读者选法。

<details>
<summary>展开重写后的完整页面（269 行，12,631 字符）</summary>

# 线性规划

线性规划（linear programming, LP）在一组线性约束下最大化或最小化线性目标函数，是运筹学把资源配置、配方与下料等管理情境写成模型的基本工具，也是[最优化](../opt/index.md)中最基础的模型。本页从模型与标准型出发，经可行域与顶点、检验数判据和单纯形法，落到退化处理与管理应用。结论是基可行解、最优值与影子价格；前提是目标与约束线性、数据确定、变量连续。

!!! tip "前置与后续"
    前置：[运筹学](index.md)、[凸集、凸组合与凸包](../opt/convex-sets-basics.md)、线性代数中的基与逆矩阵。后续：[单纯形表的计算与修正单纯形法](simplex-tableau.md)、[对偶理论与敏感性分析](lp-duality.md)。交叉：[运输问题](transportation.md)、[整数规划](integer-programming.md)、[动态规划](../../cs/algo/dp.md)、[图论](../graph/index.md)，以及[凸优化建模：LP、QP、SOCP、SDP](../opt/boyd-modeling.md)。

## 1. 问题、变量与模型

把管理问题写成线性规划，要依次确定决策变量、目标函数与约束。本节给出模型、标准型及等价化规则，后文都在标准型上讨论。

!!! abstract "定义 1.1（线性规划模型）"
    设 $x_j$（$j=1,\dots,n$）为决策变量，$c_j$ 为目标系数，$a_{ij}$ 为第 $i$ 个约束中第 $j$ 个变量的消耗或贡献系数，$b_i$（$i=1,\dots,m$）为资源限额或要求；单位由具体情境给定（如件、小时、元）。线性规划为

    $$\max z=\sum_{j=1}^{n}c_jx_j\quad\text{或}\quad\min z=\sum_{j=1}^{n}c_jx_j,$$

    $$\text{s.t.}\quad \sum_{j=1}^{n}a_{ij}x_j\le b_i\ \text{或}\ =b_i\ \text{或}\ \ge b_i,\quad i=1,\dots,m;\qquad x_j\ge0,\quad j=1,\dots,n.$$

    目标为利润最大、约束为资源上限时称资源配置型；成本最小、约束为需求下限时称成本—收益平衡型。模型假设目标与约束线性、系数确定、变量可连续取值；有整数或 0-1 要求时转入[整数规划](integer-programming.md)，非线性情形转入[非线性规划](nonlinear-programming.md)。

!!! abstract "定义 1.2（标准型）"
    约定标准型为

    $$\max z=\sum_{j=1}^{n}c_jx_j,\qquad \text{s.t.}\quad Ax=b,\quad x\ge0,\ b\ge0,$$

    其中 $A=(a_{ij})$ 为 $m\times n$ 系数矩阵，$\operatorname{rank}A=m$，$b=(b_1,\dots,b_m)^{\mathrm T}$。目标一律极大、约束一律等式、变量一律非负。

    任意模型按下列规则等价化为标准型：

    - 求极小：令 $z=-w$ 改求 $\max w$（或把目标系数统一乘 $-1$）；
    - $\le$ 约束：左端加非负松弛变量；$\ge$ 约束：左端减非负剩余变量；
    - 自由变量 $x_j$：令 $x_j=x_j^+-x_j^-$，$x_j^+,x_j^-\ge0$；非正变量：令 $x_j=-x_j'$，$x_j'\ge0$；
    - 右端 $b_i<0$：两边乘 $-1$ 并改变不等号方向，保证 $b\ge0$。

## 2. 可行域、顶点与基可行解

两变量时图解法显示最优解落在可行域边界；一般情形要把“顶点”翻译成基可行解。本节先给图解法，再证可行域凸、基可行解与顶点等价、最优解在顶点达到。

图解法步骤：

1. 画直角坐标系，非负约束限定第一象限；
2. 画出每条约束的边界直线，判断取哪一侧，求交集得到可行域 $D$；
3. 沿目标增大的方向平移等值线 $c_1x_1+c_2x_2=z$，直到不能继续移动；若能在 $D$ 内无限平移，则目标无界；
4. 最优顶点通常由两条边界直线相交，联立方程求出坐标后代回目标函数。

约束在最优解处取等号称为**紧约束**，否则为**非紧约束**。若等值线与可行域的一条边平行，最优解沿该边有无穷多个；若 $D$ 为空，则无可行解。

设标准型为 $Ax=b$、$x\ge0$，$\operatorname{rank}A=m\le n$。

!!! abstract "定义 2.1（可行解、基与基可行解）"
    满足 $Ax=b$、$x\ge0$ 的 $x$ 为**可行解**，全体可行解构成**可行域** $D$。若 $B$ 是 $A$ 的 $m\times m$ 可逆子矩阵，则 $B$ 为**基**，其列对应的变量为**基变量**，其余为非基变量。令非基变量全为 $0$，解 $x_B=B^{-1}b$ 得**基解**；若还有 $x_B\ge0$，则 $x$ 为**基可行解**，$B$ 为**可行基**。

!!! abstract "定义 2.2（凸集与顶点）"
    若 $D$ 中任意两点 $x,y$ 连线上的点仍在 $D$ 中，则 $D$ 为**凸集**。若 $x\in D$ 不能写成 $D$ 中两个不同点的严格凸组合 $x=\alpha y+(1-\alpha)z$（$0<\alpha<1$），则 $x$ 为 $D$ 的**顶点**。

!!! abstract "定理 2.1（可行域是凸集）"
    若标准型问题的可行域 $D$ 非空，则 $D$ 是凸集。

??? note "证明"
    **要证**：对任意 $x,y\in D$ 与 $\alpha\in[0,1]$，有 $w=\alpha x+(1-\alpha)y\in D$。

    **已知**：$Ax=Ay=b$，$x\ge0$，$y\ge0$，$0\le\alpha\le1$。

    **第一步（等式约束）**：$Aw=\alpha Ax+(1-\alpha)Ay=\alpha b+(1-\alpha)b=b$，等式约束在凸组合下保持。

    **第二步（非负约束）**：逐分量 $w_j=\alpha x_j+(1-\alpha)y_j\ge0$，非负约束在凸组合下保持。

    **第三步（合并）**：$w$ 同时满足两约束，故 $w\in D$；$x,y,\alpha$ 任意说明 $D$ 对凸组合封闭。

    **结论**：可行域是凸集（也是凸多面体）。$\square$

!!! abstract "定理 2.2（基可行解与顶点等价）"
    可行解 $x\in D$ 是基可行解，当且仅当 $x$ 是 $D$ 的顶点。

??? note "证明"
    **要证**：$x\in D$ 为基可行解 $\iff$ $x$ 为 $D$ 的顶点。

    **已知**：$\operatorname{rank}A=m$；非零分量对应列线性无关时，它们可扩充为基，于是 $x_N=0$、$x_B=B^{-1}b\ge0$。

    **第一步（基可行解 ⇒ 顶点）**：设 $x$ 对应可行基 $B$，且 $x=\alpha u+(1-\alpha)v$，$u,v\in D$，$0<\alpha<1$。对非基下标 $j$，$x_j=0$ 与 $u_j,v_j\ge0$ 迫使 $u_j=v_j=0$；又 $Bu_B=Bv_B=b$，$B$ 可逆得 $u_B=v_B=x_B$，故 $u=v=x$。

    **第二步（顶点 ⇒ 基可行解）**：若 $x$ 不是基可行解，则其正分量对应的列线性相关，存在 $\mu\ne0$ 使 $A\mu=0$，且 $\mu_j=0$ 当 $x_j=0$。取 $0<\delta<\min\{x_j/|\mu_j|:\mu_j\ne0\}$，令 $x^\pm=x\pm\delta\mu$，则 $x^\pm\ge0$、$Ax^\pm=b$。

    **第三步（矛盾）**：$x^\pm$ 是 $D$ 中两个不同点，且 $x=(x^++x^-)/2$，与 $x$ 为顶点矛盾。

    **结论**：基可行解恰为可行域的顶点。$\square$

!!! abstract "定理 2.3（最优解在顶点达到）"
    若可行域 $D$ 有界，则线性规划的最优值必可在 $D$ 的某个顶点处达到。

??? note "证明"
    **要证**：存在 $D$ 的顶点 $v$ 使 $c^{\mathrm T}v=\max_{x\in D}c^{\mathrm T}x$。

    **已知**：有界凸多面体的点可写成顶点 $v_1,\dots,v_s$ 的凸组合；最优值 $z^*=c^{\mathrm T}x^*$ 在 $x^*\in D$ 处取得且有限。

    **第一步（顶点表示）**：写 $x^*=\sum_{i=1}^{s}\mu_iv_i$，其中 $\mu_i\ge0$、$\sum_i\mu_i=1$。

    **第二步（比较目标值）**：$z^*=\sum_i\mu_ic^{\mathrm T}v_i$，且 $v_i\in D$ 故 $c^{\mathrm T}v_i\le z^*$；凸组合等于 $z^*$ 迫使所有 $\mu_i>0$ 的顶点满足 $c^{\mathrm T}v_i=z^*$。

    **第三步（取到最优）**：至少有一个 $\mu_i>0$，该顶点可取到最优值。

    **结论**：最优值至少在一个基可行解处达到，只需枚举有限个基可行解。$\square$

## 3. 最优性判据

可行解的最优性不必枚举所有顶点：检验数给出目标沿非基变量方向的变化率。本节定义检验数，并给出最优性与无界判据，它们是下一节停止规则的依据。

!!! abstract "定义 3.1（检验数）"
    设 $B$ 为可行基，$N$ 为非基列下标集，$P_j$ 为 $A$ 的第 $j$ 列，$z_0=c_B^{\mathrm T}B^{-1}b$。由 $x_B=B^{-1}b-B^{-1}Nx_N$ 代入目标函数得

    $$z=z_0+\sum_{j\in N}\bigl(c_j-c_B^{\mathrm T}B^{-1}P_j\bigr)x_j.$$

    记

    $$\sigma_j=c_j-c_B^{\mathrm T}B^{-1}P_j=c_j-z_j,\qquad z_j=c_B^{\mathrm T}B^{-1}P_j,$$

    称 $\sigma_j$ 为 $x_j$ 的**检验数**（reduced cost）；基变量 $\sigma_j=0$。本页统一采用 $\sigma_j=c_j-z_j$，只讨论极大化问题：$\sigma_j>0$ 表示增大 $x_j$ 可改进目标。

!!! abstract "定理 3.1（最优性判别）"
    设 $B$ 为可行基，对应基可行解 $X_0$。若所有非基变量满足 $\sigma_j\le0$，则 $X_0$ 是极大化问题的最优解。

??? note "证明"
    **要证**：对任意可行解 $X$，有 $c^{\mathrm T}X\le c^{\mathrm T}X_0$。

    **已知**：$\sigma_j\le0$，可行解 $x_j\ge0$，$X_0$ 对应可行基 $B$。

    **第一步（展开目标）**：由 $X_B=B^{-1}b-B^{-1}NX_N$ 与定义 3.1，$c^{\mathrm T}X-c^{\mathrm T}X_0=\sum_{j\in N}\sigma_jx_j$。

    **第二步（逐项比较）**：每项 $\sigma_jx_j\le0$，故 $\sum_{j\in N}\sigma_jx_j\le0$，即 $c^{\mathrm T}X\le c^{\mathrm T}X_0$。

    **第三步（达到上界）**：$X_0$ 本身可行且取到等号，故达到上界。

    **结论**：所有非基检验数非正时当前基可行解最优。$\square$

!!! abstract "定理 3.2（无界判别）"
    设 $B$ 为可行基，$x_k$ 为非基变量，当前表中 $x_k$ 的列为 $\bar P_k=B^{-1}P_k$。若 $\sigma_k>0$ 且 $\bar P_k\le0$（每个分量非正），则极大化问题的目标在可行域上无界。

??? note "证明"
    **要证**：存在可行点列使 $c^{\mathrm T}x\to+\infty$。

    **已知**：$x_B=\bar b-\bar P_kx_k$，$\bar b=B^{-1}b\ge0$，$\sigma_k>0$，$\bar P_k\le0$。

    **第一步（构造射线）**：令 $x_k=t\ge0$、其余非基变量为 $0$，则 $x_B=\bar b-\bar P_kt\ge\bar b\ge0$，故射线上的点全可行。

    **第二步（目标发散）**：由定义 3.1，$z=z_0+\sigma_kt\to+\infty$。

    **第三步（无有限最优值）**：$t$ 任意增大，故最优值无有限上界。

    **结论**：入基列系数全非正时目标无界。$\square$

## 4. 单纯形法与人工变量法

最优性判据只回答“当前解是否最优”；若还能改进，就要沿棱换到相邻基可行解。本节给出单纯形迭代步骤，并说明约束为等式或 $\ge$ 型时怎样得到初始基。

### 4.1 单纯形法

设 $A$ 已含 $m$ 阶单位子矩阵，取它为初始基 $B$。表格列结构、$c_j-z_j$ 与 $z_j-c_j$ 两种记法及 $B^{-1}$ 的更新见[单纯形表的计算与修正单纯形法](simplex-tableau.md)。

1. 初始化：取含单位子矩阵的可行基 $B$，计算 $x_B=B^{-1}b$ 与 $\sigma_j=c_j-c_B^{\mathrm T}B^{-1}P_j$。
2. 选择入基：若所有 $\sigma_j\le0$，停止，当前基可行解最优；否则取 $\sigma_k>0$ 的 $x_k$。
3. 检查无界：若 $\bar P_k=B^{-1}P_k\le0$，由定理 3.2 判定目标无界，停止。
4. 选择出基：在 $\bar a_{ik}>0$ 的行中取最小比值 $\theta=\min\{x_{B_i}/\bar a_{ik}\}$ 对应的基变量出基；$\bar a_{ik}$ 为 $\bar P_k$ 的第 $i$ 个分量。
5. 更新：以最小比值行为主元做行变换，使 $x_k$ 列成为单位列，回到第 2 步。

每轮目标值增加 $\sigma_k\theta\ge0$，$\theta>0$ 时严格增加；若出现 $\theta=0$（退化），目标不变，处理规则见第 5 节。

### 4.2 人工变量法

当约束含 $=$ 或 $\ge$ 时，松弛变量与剩余变量不能凑出单位子矩阵，需要加入非负人工变量 $x_a$ 构造初始基。

**大 $M$ 法**：对极大化问题令 $\max z'=c^{\mathrm T}x-M\sum_a x_a$（$M>0$ 充分大）并按单纯形法求解。原问题可行且最优值有限时，$M$ 足够大时最优解中人工变量全为 $0$，去掉即得原问题最优解；若仍含正人工变量，则原问题无可行解。

**两阶段法**：第一阶段以 $\min\varphi=\sum_a x_a$ 为目标解约束 $Ax+x_a=b$ 的辅助问题；$\varphi^*=0$ 时人工变量全为 $0$，所得基可行解是原问题的初始基可行解，$\varphi^*>0$ 时原问题无可行解。第二阶段删去人工变量列、换回原目标继续迭代。它把“选多大的 $M$”换成可判定的终止检验，数值上更稳健。

!!! abstract "定理 4.1（两阶段法的正确性）"
    原问题 $Ax=b$、$x\ge0$ 可行，当且仅当辅助问题（约束 $Ax+x_a=b$，$x\ge0$，$x_a\ge0$，目标 $\min\varphi=\sum_a x_a$）的最优值 $\varphi^*=0$。当 $\varphi^*=0$ 时，辅助问题最优基可行解去掉人工变量（必要时换基或删去冗余约束）后是原问题的基可行解。

??? note "证明"
    **要证**：原问题可行 $\iff\varphi^*=0$；且 $\varphi^*=0$ 时删去人工变量得到原问题的基可行解。

    **已知**：辅助问题有初始基可行解（人工变量取 $b$），故最优值存在且 $\varphi^*\ge0$。

    **第一步（原可行 ⇒ 零最优值）**：若原问题可行，取可行解 $(x^*,0)$；辅助问题有 $\varphi=0$ 的可行解，故 $\varphi^*\le0$，结合非负性得 $\varphi^*=0$。

    **第二步（零最优值 ⇒ 原可行）**：若 $\varphi^*=0$，则最优解中各 $x_a\ge0$ 必全为 $0$；原变量部分满足 $Ax=b$、$x\ge0$，是原问题可行解；删去零人工变量并作必要换基后仍为基可行解。

    **第三步（原不可行 ⇒ 正最优值）**：若原问题不可行，任何辅助可行解都必有人工变量为正，故 $\varphi>0$；辅助问题有有限最优值，故 $\varphi^*>0$。

    **结论**：$\varphi^*=0$ 恰等价于原问题可行，且此时人工变量全为零。$\square$

!!! abstract "定理 4.2（大 $M$ 法的正确性）"
    设原问题可行且有有限最优值 $z^*$。则存在 $M_0>0$，当 $M\ge M_0$ 时大 $M$ 问题的最优值等于 $z^*$，且任一最优解中人工变量全为 $0$。若原问题不可行，则 $M$ 充分大时任一最优解都含正人工变量。

??? note "证明"
    **要证**：原问题可行且 $z^*$ 有限时，存在 $M_0$ 使 $M\ge M_0$ 时大 $M$ 最优值为 $z^*$ 且人工分量全零；原问题不可行时，充分大 $M$ 下最优解的人工分量和为正。

    **已知**：增广问题的基可行解只有有限个。设 $S$ 为人工分量不全为零的基可行解集；若 $S\ne\varnothing$，记 $\delta=\min_{x\in S}\sum_a x_a>0$、$C=\max_{x\in S}c^{\mathrm T}x$。取原问题最优基可行解 $x^0$（人工分量为 $0$），$c^{\mathrm T}x^0=z^*$。

    **第一步（比较基准）**：$x^0$ 在大 $M$ 目标下的取值为 $z^*$，故大 $M$ 问题的最优值 $z^*_M\ge z^*$。

    **第二步（排除人工分量非零的解）**：对 $x\in S$，大 $M$ 目标值 $c^{\mathrm T}x-M\sum_a x_a\le C-M\delta$。取 $M_0>\max\{0,(C-z^*)/\delta\}$，则 $M\ge M_0$ 时 $C-M\delta<z^*$，$S$ 中的点都不如 $x^0$。

    **第三步（两种情形）**：可行情形下最优解在人工分量为零的基可行解处取得，目标值 $\le z^*$，结合第一步得 $z^*_M=z^*$；不可行情形下增广可行解均含正人工变量，增广基可行解全在 $S$ 中且 $S\ne\varnothing$，最优解的人工分量和至少为 $\delta>0$。

    **结论**：$M$ 充分大时，大 $M$ 法在原问题可行时给出原问题最优解，不可行时保留正人工变量。$\square$

## 5. 退化、特殊情形与管理应用

单纯形法的终止规则在退化或可行域无界时需补充；把模型放回管理场景还要检查假设与读解。本节处理这些边界情形，并给出三类建模结构。

- **退化与循环**：最小比值并列或 $\theta=0$ 时目标不变，基可行解可能重复。处理：比值并列时取下标最小的行；出现循环时改用 Bland 规则（入基、出基均取下标最小的候选）。
- **无穷多最优解**：最优表中 $\sigma_j=0$ 的非基变量若可作正步长移动（有 $\bar a_{ij}>0$ 且最小比值 $\theta>0$，或整列非正形成可行射线），最优解不唯一；退化基下仅凭零检验数不能断言。
- **无界与不可行**：$\sigma_k>0$ 且入基列非正时目标无界（定理 3.2）；两阶段法 $\varphi^*>0$ 或大 $M$ 法最优解保留正人工变量时原问题无可行解。两者多因缺少资源约束或约束矛盾，应先检查模型。
- **生产安排（资源配置型）**：某厂用劳动力、设备与两种原材料生产两种产品，设产量 $x_1,x_2$（件），每件利润 80、100 元，约束为 $8x_1+4x_2\le360$（工时）、$4x_1+5x_2\le200$（台时）、$3x_1+10x_2\le250$（kg）、$4x_1+6x_2\le200$（kg）。$\max z=80x_1+100x_2$ 的最优解为 $(42.5,5)$，利润 3900 元，第一、四项约束（劳动力与原材料 B）为紧约束；紧约束的边际价值即[对偶理论与敏感性分析](lp-duality.md)中的影子价格。
- **营养搭配（成本—收益平衡型）**：玉米、槽料、苜蓿的配比为 $y_1,y_2,y_3$，单位成本 3、2.3、2.5 元，营养下限 60、55，则 $\min z=3y_1+2.3y_2+2.5y_3$，$90y_1+20y_2+40y_3\ge60$，$40y_1+80y_2+60y_3\ge55$，$\sum y_i=1$，$y\ge0$；最优配方 $(0.5714,0.4286,0)$，单位成本 2.7 元。
- **下料问题**：用 7.4 m 原料做 100 套（每套含 2.9、2.1、1.5 m 各一根），五种裁切方案切出三种规格的支数依次为 $(1,0,3)$、$(2,0,1)$、$(0,2,2)$、$(1,2,0)$、$(0,1,3)$。设使用根数 $x_1,\dots,x_5$，则 $\min w=0.1x_2+0.2x_3+0.3x_4+0.8x_5$，$x_1+2x_2+x_4=100$，$2x_3+2x_4+x_5=100$，$3x_1+x_2+2x_3+3x_5=100$；最优 $x_1=30,x_2=10,x_4=50$，共 90 根，废料 16 m；根数非整数时需[整数规划](integer-programming.md)。

## 例题

!!! example "例 2.1（图解法）"
    用图解法求解 $\max z=2x_1+3x_2$，约束为 $x_1+2x_2\le8$、$4x_1\le16$、$4x_2\le12$、$x_1,x_2\ge0$，指出紧约束；并说明目标改为 $z=2x_1+4x_2$ 时最优解的形态。

??? note "解答"
    **解**：可行域顶点为 $(0,0)$、$(4,0)$、$(4,2)$、$(2,3)$、$(0,3)$。等值线 $2x_1+3x_2=z$ 的斜率为 $-2/3$，最优顶点为 $(4,2)$（$x_1+2x_2=8$ 与 $4x_1=16$ 的交点），$z=2\cdot4+3\cdot2=14$；前两条约束紧，$4x_2\le12$ 松弛 4 单位。目标改为 $z=2x_1+4x_2$ 时，等值线斜率 $-1/2$ 与线段 $(2,3)$—$(4,2)$ 平行，该线段上的点全为最优解。

!!! example "例 4.1（单纯形法）"
    用单纯形法求解 $\max z=7x_1+12x_2$，约束为 $9x_1+4x_2\le36$、$4x_1+5x_2\le20$、$3x_1+10x_2\le30$、$x_1,x_2\ge0$。

??? note "解答"
    **解**：引入松弛变量 $x_3,x_4,x_5$，得 $9x_1+4x_2+x_3=36$、$4x_1+5x_2+x_4=20$、$3x_1+10x_2+x_5=30$，初始基 $(x_3,x_4,x_5)$，初始解 $(0,0,36,20,30)$，检验数 $(7,12,0,0,0)$。

    | 迭代 | 基变量 | 入基 | 出基 | $\theta$ | 目标值 |
    | :--- | :--- | :---: | :---: | :---: | ---: |
    | 初始 | $(x_3,x_4,x_5)$ | $x_2$ | $x_5$ | $3$ | $0$ |
    | 第 1 次 | $(x_3,x_4,x_2)$ | $x_1$ | $x_4$ | $2$ | $36$ |
    | 第 2 次 | $(x_3,x_1,x_2)$ | — | — | — | $214/5$ |

    第 1 次换基后 $\sigma_1=7-12\cdot\frac{3}{10}=\frac{17}{5}>0$；第二轮 $\theta=2$。最终读得 $x_1=2$、$x_2=12/5$、$x_3=42/5$、$x_4=x_5=0$，检验数全非正；最优值 $z=\frac{214}{5}=42.8$。

!!! example "例 4.2（两阶段法）"
    用两阶段法求解 $\max z=2x_1+3x_2$，约束为 $x_1+x_2\le4$、$x_1+3x_2=6$、$x_1,x_2\ge0$。

??? note "解答"
    **解**：加入松弛变量 $x_3$ 与人工变量 $x_4$，约束为 $x_1+x_2+x_3=4$、$x_1+3x_2+x_4=6$。

    第一阶段 $\max -x_4$，初始基 $(x_3,x_4)$，检验数 $(1,3,0,0)$；$x_2$ 入基，$\theta=2$，$x_4$ 出基，得 $x_2+\frac13x_1+\frac13x_4=2$ 与 $\frac23x_1+x_3-\frac13x_4=2$。此时目标值为 $0$，第一阶段结束。

    第二阶段删去 $x_4$，目标换为 $\max 2x_1+3x_2$。对基 $(x_3,x_2)$ 算得 $\sigma_1=2-3\cdot\frac13=1>0$，$x_1$ 入基，$\theta=\min\{2/(2/3),2/(1/3)\}=3$，$x_3$ 出基。最终 $x_1=3$、$x_2=1$、$x_3=0$，最优值 $z=2\cdot3+3\cdot1=9$。

## 习题

1. 将 $\min w=2x_1-x_2+3x_3$，约束 $x_1+x_2+x_3\le10$、$2x_1-x_2\ge3$、$x_1\ge0$、$x_2$ 自由、$x_3\le0$ 化为标准型。
2. 用单纯形法求解 $\max z=3x_1+5x_2$，约束 $x_1\le4$、$2x_2\le12$、$3x_1+2x_2\le18$、$x_1,x_2\ge0$。
3. 某厂生产甲、乙两种产品，每件利润分别为 40、50 元，消耗劳动工时分别为 2、1 小时，消耗机器工时分别为 1、3 小时；劳动可供 120 小时，机器可供 150 小时，且乙产品至少生产 10 件。写出利润最大的模型并求解。

??? note "习题答案"
    **1.** 令 $z=-w$、$x_2=u-v$、$x_3=-y$（$u,v,y\ge0$），引入松弛变量 $s_1\ge0$ 与剩余变量 $s_2\ge0$，得 $\max z=-2x_1+u-v+3y$，约束 $x_1+u-v-y+s_1=10$、$2x_1-u+v-s_2=3$，$x_1,u,v,y,s_1,s_2\ge0$。

    **2.** 引入松弛变量 $x_3,x_4,x_5$：$x_1+x_3=4$、$2x_2+x_4=12$、$3x_1+2x_2+x_5=18$。初始检验数 $(3,5,0,0,0)$，$x_2$ 入基、$\theta=6$，$x_4$ 出基；新检验数 $\sigma_1=3$、$\sigma_4=-5/2$，$x_1$ 入基、$\theta=2$，$x_5$ 出基；最优 $x^*=(2,6,2,0,0)$，$z^*=36$。

    **3.** 设甲、乙产量为 $x,y$（件），模型为 $\max z=40x+50y$，约束 $2x+y\le120$、$x+3y\le150$、$y\ge10$、$x,y\ge0$。顶点比较得 $(42,36)$ 最优，$40x+50y=3480$；甲 42 件、乙 36 件，最大利润 3480 元。

## 相关页面

- [运筹学](index.md)：课程目录与阅读顺序。
- [凸集、凸组合与凸包](../opt/convex-sets-basics.md)：可行域、顶点与凸性。
- [单纯形表的计算与修正单纯形法](simplex-tableau.md)：表格迭代、人工变量与 $B^{-1}$。
- [对偶理论与敏感性分析](lp-duality.md)：影子价格与敏感性分析。
- [运输问题](transportation.md)：表上作业法。

</details>

---

### 17. 数学物理方法｜分离变量法

- **页面**：[分离变量法](../docs/math/math-physics/separation.md)
- **审阅结论**：**小修**
- **选页理由**：选方法—流程页，四步流程、弦振动本征值、Sturm–Liouville 理论与非齐次处理。
- **篇幅**：10,127 → 9,850 字符（重写后为原页的 97.3%）
- **清晰**：四步流程与弦振动例子衔接自然，Sturm–Liouville 的边界项与符号修正让证明可读。
- **简洁**：10,127 → 9,850 字符（97.3%），原页已紧凑，本次主要是整理与补条件，压缩幅度有限。
- **合理**：符合本课程方法页骨架；但定理 2.2 与 4.2 没有折叠推导，定理 3.1 只证第 2 条（正交性），与模板“结论后紧跟证明/推导”的体例不完全一致。
- **建议**：
  1. 为定理 2.2、4.2 各补 2–3 行折叠推导（叠加/平移验证即可），或在定理中明确“本页只证/只验证某一部分”。
  2. 定理 3.1 可拆成“正交性（带证明）”与“经典谱结论（引用）”，或把第 1、3 条改为不编号的引用结论；避免三条结论只对应一条证明。

<details>
<summary>展开重写后的完整页面（187 行，9,850 字符）</summary>

# 分离变量法

分离变量法（separation of variables）又称 Fourier 级数法，用于求解有界区域上的混合问题与边值问题。它把解写成一元函数的乘积，使偏微分方程化为常微分方程，由齐次边界条件定出分离常数（separation constant），再叠加成级数并用初始条件定系数。本页先给四步流程，再解两端固定弦的振动问题，随后引入 Sturm–Liouville 理论并处理非齐次问题。

!!! tip "前置与后续"
    前置：[数学物理方程与定解问题](pde-modeling.md)中的三类典型方程、定解条件与叠加原理；Fourier 级数见 [Fourier 分析](../analysis/fourier-analysis.md)。后续：[特殊函数](special-functions.md)与[积分变换方法与 Green 函数](integral-transform.md)。本区目录是[数学物理方法](index.md)。

## 1. 分离变量的基本步骤

本节先限定方法的适用条件，再把分离变量写成可重复执行的步骤；分离常数由边界条件定值，这正是本征值问题（eigenvalue problem）出现的根源。

!!! abstract "定义 1.1（分离变量解与分离常数）"
    设 $u(x,t)$ 满足齐次线性偏微分方程与齐次边界条件。若存在非零一元函数 $X(x)$ 与 $T(t)$，使 $u=X(x)T(t)$ 满足方程与边界条件，则称 $u$ 为**分离变量解**（separated solution）。代入并除以 $X(x)T(t)$ 后，等式两端分别只含 $x$、$t$，故同等于常数 $-\lambda$，$\lambda$ 称为**分离常数**。关于 $X$ 的方程连同齐次边界条件构成本征值问题：使问题有非零解的 $\lambda$ 称为**本征值**（eigenvalue），相应非零解 $X$ 称为**本征函数**（eigenfunction）。

方法要求方程与边界条件齐次；非齐次时先齐次化（homogenization，第 4 节），不可分离区域改用积分变换或 Green 函数。

完整流程分为四步：

1. **分离变量**：令 $u=X(x)T(t)$ 代入并除以 $XT$，得 $X$ 的本征值问题与 $T$ 的常微分方程；
2. **解本征值问题**：求全部 $\lambda_n$ 与 $X_n(x)$；
3. **叠加**：解出 $T_n(t)$，写 $u=\sum_nX_nT_n$；
4. **定系数**：用初始条件与 Fourier 系数公式确定叠加系数。

对 $[0,l]$ 上 $X''+\lambda X=0$，两端固定时 $X_n=\sin(n\pi x/l)$、$\lambda_n=(n\pi/l)^2$（$n\ge1$）；两端自由时 $X_n=\cos(n\pi x/l)$、$\lambda_n=(n\pi/l)^2$（$n\ge0$）；一端固定一端自由时 $X_n=\sin\dfrac{(2n-1)\pi x}{2l}$、$\lambda_n=\left(\dfrac{(2n-1)\pi}{2l}\right)^2$。

矩形域上的 Laplace 方程 $u_{xx}+u_{yy}=0$ 令 $u=X(x)Y(y)$，得 $X''+\lambda X=0$ 与 $Y''-\lambda Y=0$，由边界条件定出本征函数后沿另一方向叠加。

## 2. 有界弦的自由振动

本节用最简单的混合问题走完四步流程：两端固定弦的自由振动。方程与边界条件都是齐次的，因此每个特解都是本征函数与时间因子的乘积。

考虑
$$u_{tt}=a^2u_{xx}\ (0<x<l,\ t>0),\qquad u(0,t)=u(l,t)=0,$$
初始条件 $u(x,0)=\varphi(x)$、$u_t(x,0)=\psi(x)$，其中 $a>0$ 为波速。令 $u=X(x)T(t)$ 代入得 $T''/(a^2T)=X''/X=-\lambda$，即 $T''+a^2\lambda T=0$ 与 $X''+\lambda X=0$，$X(0)=X(l)=0$。

!!! abstract "定理 2.1（弦振动本征值问题）"
    边值问题 $X''+\lambda X=0$，$X(0)=X(l)=0$ 的非零解只存在于
    $$\lambda_n=\left(\frac{n\pi}{l}\right)^2,\qquad X_n(x)=\sin\frac{n\pi x}{l},\qquad n=1,2,\dots$$
    相应本征函数可差一个非零常数倍。

??? note "推导"
    **目标**：求边值问题 $X''+\lambda X=0$、$X(0)=X(l)=0$ 的全部本征值与本征函数，证明非零解只出现在 $\lambda_n=(n\pi/l)^2$、$X_n(x)=\sin(n\pi x/l)$。

    **已知**：本征值为实数（见第 3 节 Sturm–Liouville 理论）；$X$ 满足 $X''+\lambda X=0$ 与 $X(0)=X(l)=0$，$X\not\equiv0$。

    **第一步（$\lambda<0$）**：记 $\lambda=-\mu^2$（$\mu>0$），$X=A\mathrm{e}^{\mu x}+B\mathrm{e}^{-\mu x}$。由 $X(0)=0$ 得 $A+B=0$，由 $X(l)=0$ 得 $A\mathrm{e}^{\mu l}+B\mathrm{e}^{-\mu l}=0$，两式迫使 $A=B=0$。

    **第二步（$\lambda=0$）**：$X=Ax+B$，$X(0)=X(l)=0$ 同样给出 $A=B=0$。

    **第三步（$\lambda>0$）**：记 $\lambda=\mu^2$（$\mu>0$），$X=A\cos\mu x+B\sin\mu x$。$X(0)=0$ 给出 $A=0$；$X(l)=0$ 要求 $B\sin\mu l=0$，故 $\sin\mu l=0$，即 $\mu l=n\pi$，于是 $\lambda_n=(n\pi/l)^2$，$X_n(x)=\sin(n\pi x/l)$。

    **结论**：全部本征值与本征函数如上；$X_n$ 可差一个非零常数倍。$\square$

!!! abstract "定理 2.2（有界弦自由振动的级数解）"
    设 $\varphi\in C^3[0,l]$，$\psi\in C^2[0,l]$，且
    $$\varphi(0)=\varphi(l)=\psi(0)=\psi(l)=\varphi''(0)=\varphi''(l)=0.$$
    则混合问题
    $$u_{tt}=a^2u_{xx}\ (0<x<l,\ t>0),\qquad u(0,t)=u(l,t)=0,\qquad u(x,0)=\varphi(x),\quad u_t(x,0)=\psi(x)$$
    的解为
    $$u(x,t)=\sum_{n=1}^{\infty}\left(a_n\cos\frac{n\pi at}{l}+b_n\sin\frac{n\pi at}{l}\right)\sin\frac{n\pi x}{l},$$
    其中
    $$a_n=\frac{2}{l}\int_0^l\varphi(\xi)\sin\frac{n\pi\xi}{l}\,\mathrm{d}\xi,\qquad b_n=\frac{2}{n\pi a}\int_0^l\psi(\xi)\sin\frac{n\pi\xi}{l}\,\mathrm{d}\xi.$$

级数中的每一项是一个**驻波**（standing wave），角频率 $\omega_n=n\pi a/l$；$\omega_1=\pi a/l$ 为**基频**（fundamental frequency），$\omega_n=n\omega_1$ 为**倍频**（harmonics）。固有频率只由弦长与波速决定，初始条件只决定振幅与相位。该级数是形式运算得到的**形式解**（formal solution）：满足定理 2.2 的条件时它绝对一致收敛并可逐项求导至二阶，成为古典解；若初始数据仅平方可积，则在平方平均意义下给出**广义解**（generalized solution）。

## 3. 本征值问题与 Sturm–Liouville 理论

第 2 节的本征值问题只是特例。本节把弦、杆与高维区域中的本征值问题纳入统一框架，并给出保证本征函数正交、可展开的 Sturm–Liouville 定理。

!!! abstract "定义 3.1（Sturm–Liouville 方程）"
    形如
    $$\frac{\mathrm{d}}{\mathrm{d}x}\left(p(x)\frac{\mathrm{d}y}{\mathrm{d}x}\right)+q(x)y+\lambda w(x)y=0$$
    的二阶常微分方程称为 **Sturm–Liouville 方程**（Sturm–Liouville equation），其中 $p,q,w$ 为给定函数，$w$ 称为**权函数**（weight function）。若 $[\alpha,\beta]$ 有限、系数连续且 $p,w>0$，则称相应问题为**正则**（regular）的；若区间无界或 $p,w$ 在端点为零，则称为**奇异**（singular）的，需附加有界性条件。

!!! abstract "定理 3.1（Sturm–Liouville 定理）"
    设 $[\alpha,\beta]$ 上的 Sturm–Liouville 问题为正则，并在两端附加第一、二、三类齐次边界条件。则：

    1. 本征值 $\lambda_1<\lambda_2<\cdots$ 均为实数，$\lambda_n\to+\infty$，每个本征值只对应一个线性无关的实值本征函数；
    2. 不同本征值 $\lambda_m\ne\lambda_n$ 对应的本征函数带权正交（weighted orthogonality）：
    $$\int_\alpha^\beta w(x)y_m(x)y_n(x)\,\mathrm{d}x=0;$$
    3. 本征函数系在带权平方可积空间中完备：任一满足 $\int_\alpha^\beta w(x)|f(x)|^2\,\mathrm{d}x<+\infty$ 的 $f$ 可展为 $f=\sum_nc_ny_n$（带权平方平均收敛）；若 $f$ 分段光滑且满足边界条件，级数绝对一致收敛。

??? note "证明"
    **要证**：第 2 条（正交性），即当 $\lambda_m\ne\lambda_n$ 时 $\int_\alpha^\beta w(x)y_m(x)y_n(x)\,\mathrm{d}x=0$；第 1、3 条为 Sturm–Liouville 理论的经典结论，本课程直接采用。

    **已知**：$y_m,y_n$ 满足
    $$(py_m')'+qy_m+\lambda_mwy_m=0,\qquad (py_n')'+qy_n+\lambda_nwy_n=0,$$
    且满足同一组齐次边界条件。

    **第一步（作差）**：第一式乘 $y_n$、第二式乘 $y_m$ 后相减，得
    $$\bigl[p(y_ny_m'-y_my_n')\bigr]'=(\lambda_n-\lambda_m)wy_my_n.$$

    **第二步（积分）**：在 $[\alpha,\beta]$ 上积分，由齐次边界条件（端点处 $y$ 与 $py'$ 的同一线性组合为零），边界项为零，于是
    $$(\lambda_n-\lambda_m)\int_\alpha^\beta w(x)y_m(x)y_n(x)\,\mathrm{d}x=0.$$

    **第三步（取结论）**：因 $\lambda_m\ne\lambda_n$，积分必须为零，即 $y_m,y_n$ 带权正交。$\square$

Bessel 方程与 Legendre 方程是奇异 Sturm–Liouville 问题的典型例子，详见[特殊函数](special-functions.md)。

## 4. 非齐次问题

分离变量法要求方程与边界条件齐次。本节给出两项标准处理：把非齐次源项按本征函数展开（eigenfunction expansion），把非齐次边界条件吸收到已知函数中；两者都依赖第 3 节的正交展开。

!!! abstract "定理 4.1（本征函数展开法）"
    设齐次边界条件对应的本征函数系为 $\{X_n(x)\}$，本征值为 $\{\lambda_n\}$。对非齐次热传导问题
    $$u_t=a^2u_{xx}+f(x,t)\ (0<x<l,\ t>0),\qquad u(0,t)=u(l,t)=0,\quad u(x,0)=\varphi(x),$$
    令 $u=\sum_nT_n(t)X_n(x)$、$f=\sum_nf_n(t)X_n(x)$、$\varphi=\sum_n\varphi_nX_n(x)$，代入方程并比较系数得
    $$T_n'(t)+a^2\lambda_nT_n(t)=f_n(t),\qquad T_n(0)=\varphi_n.$$
    解出每个 $T_n$ 后代回级数即得形式解。对波动方程，相应方程为 $T_n''+a^2\lambda_nT_n=f_n$，并需两个初始条件。

??? note "推导"
    **目标**：把非齐次方程 $u_t=a^2u_{xx}+f(x,t)$ 化为关于 $T_n(t)$ 的常微分方程与初值 $T_n(0)=\varphi_n$。

    **已知**：$X_n$ 满足 $X_n''+\lambda_nX_n=0$ 与齐次边界条件；$\{X_n\}$ 在 $[0,l]$ 上线性无关。

    **第一步（代入）**：将 $u=\sum_nT_nX_n$ 与 $f=\sum_nf_nX_n$ 代入方程，得
    $$\sum_n\bigl[T_n'+a^2\lambda_nT_n-f_n\bigr]X_n(x)=0.$$

    **第二步（比较系数）**：用 $X_m(x)$ 乘等式并在 $[0,l]$ 上积分，由 $\{X_n\}$ 的正交性，当 $m=n$ 时只剩第 $n$ 个方括号，故 $T_n'+a^2\lambda_nT_n=f_n$。

    **结论**：由初始条件得 $T_n(0)=\varphi_n$；解出 $T_n$ 后回代级数即得形式解。$\square$

收敛性由 $\{X_n\}$ 的完备性保证：当 $f,\varphi$ 分段光滑且满足相容性条件时，级数绝对一致收敛并可逐项求导；若仅平方可积，则所得解为广义解。

!!! abstract "定理 4.2（非齐次边界条件的齐次化）"
    设方程为 $Lu=f$，若边界条件非齐次，取满足同样边界条件的 $W(x,t)$，令 $v=u-W$。则 $v$ 满足齐次边界条件，方程右端变为 $f-LW$（$L$ 为方程左端的线性算子），初始条件也按 $u=v+W$ 替换；用定理 4.1 解出 $v$ 后回代 $u=v+W$。

例如 $u(0,t)=U_1$、$u(l,t)=U_2$（常数）时，取 $W(x)=U_1+\frac{U_2-U_1}{l}x$，则 $W_{xx}=0$，$v=u-W$ 满足齐次边界条件；若边界值依赖 $t$，$v$ 的方程会多出 $W_t$ 项。

非齐次波动方程也可用齐次化原理（见[数学物理方程与定解问题](pde-modeling.md)）转为零初值问题。

## 例题

!!! example "例 5.1（有界弦的驻波解）"
    两端固定弦长 $l$，初位移 $u(x,0)=\sin\dfrac{3\pi x}{l}$，初速度 $u_t(x,0)=0$。求弦的自由振动。

??? note "解答"
    由定理 2.2，$\varphi(x)=\sin(3\pi x/l)$ 的 Fourier 展开只有 $n=3$ 一项，$a_3=1$，其余 $a_n=0$；$\psi\equiv0$ 给出所有 $b_n=0$。因此
    $$u(x,t)=\cos\frac{3\pi at}{l}\sin\frac{3\pi x}{l}.$$
    这是三阶驻波，节点为 $x=kl/3$（$k=0,1,2,3$）。$\square$

!!! example "例 5.2（细杆的热传导）"
    长 $l$ 的均匀细杆，两端温度保持为零，初始温度处处为 $u_0$。求杆内温度分布 $u(x,t)$。

??? note "解答"
    定解问题为 $u_t=a^2u_{xx}$（$0<x<l$，$t>0$），$u(0,t)=u(l,t)=0$，$u(x,0)=u_0$。本征函数为 $\sin(n\pi x/l)$，设
    $$u(x,t)=\sum_{n=1}^{\infty}T_n(t)\sin\frac{n\pi x}{l}.$$
    代入方程得 $T_n'+a^2(n\pi/l)^2T_n=0$，故 $T_n(t)=T_n(0)\mathrm{e}^{-a^2n^2\pi^2t/l^2}$。初始条件给出
    $$T_n(0)=\frac{2}{l}\int_0^lu_0\sin\frac{n\pi x}{l}\,\mathrm{d}x=\frac{2u_0}{n\pi}\bigl(1-\cos n\pi\bigr)=\begin{cases}\dfrac{4u_0}{n\pi},&n=1,3,5,\dots,\\ 0,&n=2,4,6,\dots.\end{cases}$$
    因此
    $$u(x,t)=\frac{4u_0}{\pi}\sum_{k=0}^{\infty}\frac{1}{2k+1}\exp\left(-\frac{a^2(2k+1)^2\pi^2t}{l^2}\right)\sin\frac{(2k+1)\pi x}{l}.$$
    当 $t\to\infty$ 时 $u\to0$，与两端恒为零的边界条件一致。$\square$

!!! example "例 5.3（非齐次热传导方程）"
    求解
    $$u_t=a^2u_{xx}+Q\sin\frac{\pi x}{l}\ (0<x<l,\ t>0),\qquad u(0,t)=u(l,t)=0,\quad u(x,0)=0,$$
    其中 $Q$ 为常数。

??? note "解答"
    本征函数为 $\sin(n\pi x/l)$，源项只含 $n=1$ 的项：$f_1(t)=Q$，其余 $f_n=0$。由定理 4.1，
    $$T_1'+a^2\left(\frac{\pi}{l}\right)^2T_1=Q,\qquad T_1(0)=0,$$
    解得 $T_1(t)=\dfrac{Ql^2}{a^2\pi^2}\left(1-\mathrm{e}^{-a^2\pi^2t/l^2}\right)$，其余 $T_n\equiv0$。故
    $$u(x,t)=\frac{Ql^2}{a^2\pi^2}\left(1-\mathrm{e}^{-a^2\pi^2t/l^2}\right)\sin\frac{\pi x}{l}.$$
    当 $t\to\infty$ 时得到稳态解 $u_*=\dfrac{Ql^2}{a^2\pi^2}\sin\dfrac{\pi x}{l}$，它满足 $-a^2u_*''=Q\sin\dfrac{\pi x}{l}$。$\square$

## 习题

1. 求解 $u_t=a^2u_{xx}$（$0<x<l$，$t>0$），$u(0,t)=u(l,t)=0$，$u(x,0)=\sin\dfrac{\pi x}{l}+2\sin\dfrac{3\pi x}{l}$。
2. 求本征值问题 $X''+\lambda X=0$，$X'(0)=X'(l)=0$ 的全部本征值与本征函数。
3. 求解 $u_{tt}=a^2u_{xx}$（$0<x<l$，$t>0$），$u(0,t)=u(l,t)=0$，$u(x,0)=0$，$u_t(x,0)=\sin\dfrac{2\pi x}{l}$。
4. 说明为什么非齐次边界条件不能直接分离变量，并写出将 $u(0,t)=0$、$u(l,t)=U_0$（$U_0$ 为常数）齐次化的代换。

??? note "习题答案"
    **1.** 由叠加原理，解为两个驻波之和：$u=\mathrm{e}^{-a^2\pi^2t/l^2}\sin\dfrac{\pi x}{l}+2\mathrm{e}^{-9a^2\pi^2t/l^2}\sin\dfrac{3\pi x}{l}$。

    **2.** $\lambda=0$ 时 $X=1$ 是非零解；$\lambda>0$ 时设 $X=A\cos\mu x+B\sin\mu x$（$\lambda=\mu^2$），$X'(0)=X'(l)=0$ 给出 $B=0$、$\sin\mu l=0$，故 $\lambda_n=(n\pi/l)^2$，$X_n=\cos(n\pi x/l)$（$n=0,1,2,\dots$）；$\lambda<0$ 时指数解 $A\mathrm{e}^{\mu x}+B\mathrm{e}^{-\mu x}$ 同样只给出 $A=B=0$。

    **3.** 初始速度只含 $n=2$ 项，$b_2=\dfrac{l}{2\pi a}$，故 $u(x,t)=\dfrac{l}{2\pi a}\sin\dfrac{2\pi at}{l}\sin\dfrac{2\pi x}{l}$。

    **4.** 分离变量要求边界条件齐次，否则 $X(0)T(t)=0$ 与 $X(l)T(t)=U_0$ 无法对所有 $t$ 同时成立。可令 $W(x)=U_0x/l$，作代换 $v=u-W$，则 $v(0,t)=v(l,t)=0$。

## 相关页面

- 先修：[数学物理方程与定解问题](pde-modeling.md)：三类方程、定解条件与叠加原理。
- 后续：[特殊函数](special-functions.md)：高维区域的分离变量；[积分变换方法与 Green 函数](integral-transform.md)：无界区域的解法。
- 对照：[拉普拉斯变换](laplace-transform.md)：半无界区域用变换。
- 数值视角：[函数逼近与最小二乘拟合](../numerical-analysis/approximation.md)与[常微分方程数值解](../numerical-analysis/ode.md)给出正交展开与数值求解。

</details>

---

### 18. 机器学习数学基础｜线性代数与矩阵分解

- **页面**：[线性代数与矩阵分解](../docs/math/ml-math/linear-algebra.md)
- **审阅结论**：**小修**
- **选页理由**：选代数结构页，覆盖基与矩阵、内积与正交、投影、谱定理、SVD 与低秩近似、分解速查。
- **篇幅**：20,597 → 18,531 字符（重写后为原页的 90.0%）
- **清晰**：“基与矩阵→投影→谱分解→SVD”的机器学习视角清楚，例子（换基、投影、SVD 秩 1 近似）都带自检。
- **简洁**：20,597 → 18,531 字符（90.0%），6 节 7 个证明，仍是我的数页中篇幅较大的，但核心内容没有重复堆叠。
- **合理**：符合机器学习数学基础模板的“定义—读法—定理—落点”结构；问题是定理 3.2 的证明直接引用第 5 节的 SVD（定理 5.1），造成页内前向引用。
- **建议**：
  1. 定理 3.2 改为用 $A^\top A$ 可逆/伪逆定义直接证明，或把该定理移到 §5 之后再陈述；若保留现路线，至少把“该证明依赖第 5 节”放在证明标题而不是证明步骤里。
  2. §6 的分解速查表后“三点选型直觉”可压成两句，把空间留给 §5 的 SVD 推导。

<details>
<summary>展开重写后的完整页面（248 行，18,531 字符）</summary>

# 线性代数与矩阵分解

机器学习里的对象几乎都是向量与矩阵：样本按行叠成矩阵，参数按列排成向量，训练、压缩与降维多半是「换一组更合适的基」。这一页按「基与矩阵 → 内积与正交 → 正交投影 → 特征值与谱定理 → 奇异值分解（singular value decomposition，SVD）与低秩近似 → 分解速查」走一遍：先固定基与矩阵，再用内积得到投影与谱分解，最后用 SVD 解释低秩近似。这里只保留机器学习用到的形式，严格处理见[向量空间与基](../linear-algebra/axler-vector-spaces.md)、[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)与[内积空间与谱定理](../linear-algebra/axler-inner-product.md)。

!!! tip "前置与后续"
    前置：向量空间与基见[向量空间与基](../linear-algebra/axler-vector-spaces.md)；矩阵运算与线性方程组见[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)；本子模块的地图见[机器学习数学基础](index.md)。
    后续：范数、旋转与行列式见[解析几何与几何变换](analytic-geometry.md)；SVD 算法与伪逆见[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)；协方差谱分解见[概率、分布与推断](probability-distributions.md)；二次型见[凸函数](../opt/convex-functions.md)。

## 1. 向量空间、基与线性映射的矩阵表示

有限维线性代数都在坐标里计算，而坐标只有选定基才有意义。把线性映射写成矩阵后，换基就是左右乘；同一映射在不同基下的矩阵只差一次相似变换。

!!! abstract "定义 1.1（向量空间与基）"
    实向量空间（vector space）是集合 $V$ 连同满足向量空间公理的加法与数乘。向量组**线性无关**指 $\sum_i\lambda_i\boldsymbol{v}_i=\boldsymbol{0}$ 只有零解；张成 $V$ 的线性无关组称为**基**，其元素个数 $n$ 称为 $V$ 的**维数**。$\boldsymbol{x}=\sum_{i=1}^{n}x_i\boldsymbol{b}_i$ 中的 $(x_1,\dots,x_n)^\top$ 是 $\boldsymbol{x}$ 在基 $B=(\boldsymbol{b}_1,\dots,\boldsymbol{b}_n)$ 下的**坐标**。

向量与坐标是两个层次。

!!! abstract "定义 1.2（线性映射的矩阵表示）"
    设线性映射（linear map）$\Phi:V\to W$，$B=(\boldsymbol{b}_1,\dots,\boldsymbol{b}_n)$ 与 $C=(\boldsymbol{c}_1,\dots,\boldsymbol{c}_m)$ 是两空间的有序基。把 $\Phi(\boldsymbol{b}_j)=\sum_{i=1}^{m}a_{ij}\boldsymbol{c}_i$ 的系数按列排成 $A_\Phi\in\mathbb{R}^{m\times n}$，则 $\Phi(\boldsymbol{x})$ 在 $C$ 下的坐标等于 $A_\Phi\boldsymbol{x}_B$；映射的合成对应矩阵乘法，$\Phi$ 可逆当且仅当 $A_\Phi$ 为可逆方阵。秩–零化度给出 $\dim\ker\Phi+\dim\operatorname{Im}\Phi=\dim V$。

矩阵是映射在给定基下的坐标表示。

!!! abstract "定理 1.1（基变换与相似矩阵）"
    设 $\tilde B=(\tilde{\boldsymbol{b}}_1,\dots,\tilde{\boldsymbol{b}}_n)$、$\tilde C=(\tilde{\boldsymbol{c}}_1,\dots,\tilde{\boldsymbol{c}}_m)$ 分别是 $V$、$W$ 的另一组有序基；$S$ 的第 $j$ 列是 $\tilde{\boldsymbol{b}}_j$ 在 $B$ 下的坐标，$T$ 的第 $k$ 列是 $\tilde{\boldsymbol{c}}_k$ 在 $C$ 下的坐标。则 $\Phi$ 关于 $(\tilde B,\tilde C)$ 的矩阵是

    $$\tilde A_\Phi=T^{-1}A_\Phi S .$$

    特别地，当 $V=W$ 且 $S=T$ 时 $\tilde A=S^{-1}AS$，此时称 $A$ 与 $\tilde A$ **相似**。

??? note "证明"
    **要证**：$\tilde A_\Phi=T^{-1}A_\Phi S$，且 $V=W$、$S=T$ 时化为 $\tilde A=S^{-1}AS$。

    **已知**：$A_\Phi$ 的第 $j$ 列是 $\Phi(\boldsymbol{b}_j)$ 在 $C$ 下的坐标；$\tilde{\boldsymbol{b}}_j=\sum_is_{ij}\boldsymbol{b}_i$；$\boldsymbol{w}_C=T\boldsymbol{w}_{\tilde C}$。

    **第一步（在 $C$ 下计算）**：由线性性，$\Phi(\tilde{\boldsymbol{b}}_j)=\sum_is_{ij}\Phi(\boldsymbol{b}_i)$，而 $\Phi(\boldsymbol{b}_i)$ 在 $C$ 下的坐标是 $A_\Phi$ 的第 $i$ 列，故 $\Phi(\tilde{\boldsymbol{b}}_j)$ 在 $C$ 下的坐标是 $A_\Phi S$ 的第 $j$ 列。

    **第二步（换到 $\tilde C$ 下并逐列读出）**：由 $\boldsymbol{w}_C=T\boldsymbol{w}_{\tilde C}$，取 $\boldsymbol{w}=\Phi(\tilde{\boldsymbol{b}}_j)$ 得 $\tilde A_\Phi$ 的第 $j$ 列等于 $T^{-1}A_\Phi S$ 的第 $j$ 列；对每个 $j$ 成立，故 $\tilde A_\Phi=T^{-1}A_\Phi S$；$S=T$ 时即 $\tilde A=S^{-1}AS$。

    **结论**：换基就是左乘 $T^{-1}$、右乘 $S$；矩阵不是映射的不变量，但相似关系把同一映射的所有矩阵串成一类，对角化问的正是这一类里有没有对角代表元。$\square$

相似矩阵共享特征值，因此选基不改变谱；降维与白化就是选一组让协方差近似对角的基。

## 2. 内积、长度、夹角与正交补

只有线性结构时，「垂直」与「最近」都无处定义。内积把长度、夹角与正交装进同一个双线性函数；正交补把与子空间垂直的方向收成一个子空间。

!!! abstract "定义 2.1（内积、长度、距离与夹角）"
    内积（inner product）$\langle\cdot,\cdot\rangle:V\times V\to\mathbb{R}$ 双线性、对称且正定（$\langle\boldsymbol{x},\boldsymbol{x}\rangle>0$ 对 $\boldsymbol{x}\neq\boldsymbol{0}$）。它导出**范数**（norm）$\|\boldsymbol{x}\|=\sqrt{\langle\boldsymbol{x},\boldsymbol{x}\rangle}$、距离 $d(\boldsymbol{x},\boldsymbol{y})=\|\boldsymbol{x}-\boldsymbol{y}\|$；$\boldsymbol{x}\perp\boldsymbol{y}$ 指 $\langle\boldsymbol{x},\boldsymbol{y}\rangle=0$；夹角 $\omega\in[0,\pi]$ 由 $\cos\omega=\langle\boldsymbol{x},\boldsymbol{y}\rangle/(\|\boldsymbol{x}\|\,\|\boldsymbol{y}\|)$ 确定。

由 Cauchy–Schwarz 不等式，夹角良定义。

!!! abstract "定理 2.1（正交分解与正交补的维数）"
    设 $U\subseteq V$ 是维数为 $M$ 的子空间，$U^{\perp}=\{\boldsymbol{v}\in V:\langle\boldsymbol{v},\boldsymbol{u}\rangle=0,\ \forall\boldsymbol{u}\in U\}$ 是它的正交补，$\dim V=D$。则 $V=U\oplus U^{\perp}$：每个 $\boldsymbol{x}$ 有唯一分解 $\boldsymbol{x}=\boldsymbol{u}+\boldsymbol{w}$（$\boldsymbol{u}\in U$，$\boldsymbol{w}\in U^{\perp}$），称 $\boldsymbol{u}$ 为 $\boldsymbol{x}$ 在 $U$ 上的**正交投影**（orthogonal projection），且 $\dim U^{\perp}=D-M$。

??? note "证明"
    **要证**：分解的存在性、唯一性，以及 $\dim U^{\perp}=D-M$。

    **已知**：$U$ 有标准正交基 $(\boldsymbol{b}_1,\dots,\boldsymbol{b}_M)$，并可由 Gram–Schmidt 过程扩充为 $V$ 的标准正交基 $(\boldsymbol{b}_1,\dots,\boldsymbol{b}_D)$。

    **第一步（存在性）**：令 $\boldsymbol{u}=\sum_{m=1}^{M}\langle\boldsymbol{x},\boldsymbol{b}_m\rangle\boldsymbol{b}_m\in U$、$\boldsymbol{w}=\boldsymbol{x}-\boldsymbol{u}$，则 $\langle\boldsymbol{w},\boldsymbol{b}_m\rangle=0$ 对 $m\le M$ 成立，故 $\boldsymbol{w}\perp U$。

    **第二步（唯一性与维数）**：若 $\boldsymbol{x}=\boldsymbol{u}+\boldsymbol{w}=\boldsymbol{u}'+\boldsymbol{w}'$，则 $\boldsymbol{u}-\boldsymbol{u}'=\boldsymbol{w}'-\boldsymbol{w}\in U\cap U^{\perp}$；由正定，$\|\boldsymbol{u}-\boldsymbol{u}'\|^2=\langle\boldsymbol{u}-\boldsymbol{u}',\boldsymbol{w}'-\boldsymbol{w}\rangle=0$，故 $\boldsymbol{u}=\boldsymbol{u}'$、$\boldsymbol{w}=\boldsymbol{w}'$。又第一步给出 $U+U^{\perp}=V$，故 $D=\dim U+\dim U^{\perp}=M+\dim U^{\perp}$。

    **结论**：空间被正交地劈成两半；第 3 节把 $\boldsymbol{u}$ 改写成矩阵乘法。$\square$

正交分解是最小二乘与最小范数解的起点。

## 3. 正交投影与投影矩阵

给定子空间 $U$ 与点 $\boldsymbol{x}$，离它最近的点由「误差与 $U$ 垂直」给出（定理 2.1）；写成矩阵就得到投影矩阵。

!!! abstract "定理 3.1（正交投影矩阵的刻画）"
    设 $P\in\mathbb{R}^{n\times n}$。$P$ 是到某子空间 $U$ 的正交投影当且仅当 $P^{\top}=P$ 且 $P^2=P$；此时 $U=\operatorname{Im}P$、$\ker P=(\operatorname{Im}P)^{\perp}$，且 $\operatorname{tr}P=\dim U$。

??? note "证明"
    **要证**：正交投影必满足 $P^{\top}=P$、$P^2=P$，反之满足两条的矩阵必是到 $\operatorname{Im}P$ 的正交投影，且像、核互为正交补。

    **已知**：定理 2.1 的正交分解；$P$ 在 $\operatorname{Im}P$ 上取恒等。

    **第一步（投影 $\Rightarrow$ 对称与幂等）**：设 $P$ 把 $\boldsymbol{x}=\boldsymbol{u}+\boldsymbol{w}$ 送到 $\boldsymbol{u}$。对任意 $\boldsymbol{y}=\boldsymbol{u}_y+\boldsymbol{w}_y$，$\langle P\boldsymbol{x},\boldsymbol{y}\rangle=\langle\boldsymbol{u},\boldsymbol{u}_y\rangle=\langle\boldsymbol{x},P\boldsymbol{y}\rangle$，故 $P^{\top}=P$；又 $P\boldsymbol{x}\in U$ 而 $P$ 在 $U$ 上取恒等，故 $P^2\boldsymbol{x}=P\boldsymbol{x}$。

    **第二步（反向）**：设 $P^{\top}=P$、$P^2=P$。对 $\boldsymbol{z}\in\ker P$，$\langle\boldsymbol{x}-P\boldsymbol{x},\boldsymbol{z}\rangle=\langle\boldsymbol{x},\boldsymbol{z}\rangle-\langle\boldsymbol{x},P\boldsymbol{z}\rangle=0$，且 $\langle P\boldsymbol{y},\boldsymbol{z}\rangle=\langle\boldsymbol{y},P\boldsymbol{z}\rangle=0$，故 $\operatorname{Im}P\perp\ker P$；反之 $\boldsymbol{v}\perp\operatorname{Im}P$ 给出 $P^{\top}\boldsymbol{v}=0$ 即 $\boldsymbol{v}\in\ker P$，故 $\ker P=(\operatorname{Im}P)^{\perp}$。在 $\operatorname{Im}P$ 的正交基下 $P$ 对角元为 $1$ 与 $0$，故 $\operatorname{tr}P=\dim\operatorname{Im}P$，且 $P$ 是到 $\operatorname{Im}P$ 的正交投影。

    **结论**：对称性刻画「垂直」，幂等性刻画「投影」；验证投影只需两个代数恒等式。$\square$

最小二乘的拟合值就是 $\boldsymbol{y}$ 到设计矩阵列空间的投影。

伪逆 $A^{+}$ 由第 5 节的 SVD 构造。

!!! abstract "定理 3.2（投影矩阵 $P=AA^{+}$）"
    设 $A\in\mathbb{R}^{m\times n}$ 的列张成 $U=\operatorname{Im}A$，$A^{+}$ 是 $A$ 的 Moore–Penrose 伪逆（pseudoinverse），则 $P=AA^{+}$ 是到 $U$ 的正交投影。当 $A$ 列满秩时 $A^{+}=(A^{\top}A)^{-1}A^{\top}$，于是

    $$P=A(A^{\top}A)^{-1}A^{\top}.$$

??? note "证明"
    **要证**：$P=AA^{+}$ 满足定理 3.1 的两条且 $\operatorname{Im}P=\operatorname{Im}A$；列满秩时化为 $A(A^{\top}A)^{-1}A^{\top}$。

    **已知**：$A=U\Sigma V^{\top}$、$A^{+}=V\Sigma^{+}U^{\top}$（定理 5.1）；$\Sigma\Sigma^{+}$ 是保留非零奇异值方向的对角投影，秩为 $r=\operatorname{rk}A$。

    **第一步（乘法化简与投影性）**：$AA^{+}=U\Sigma V^{\top}V\Sigma^{+}U^{\top}=U(\Sigma\Sigma^{+})U^{\top}=U_rU_r^{\top}$，其中 $U_r$ 保留 $U$ 的前 $r$ 列；$(U_rU_r^{\top})^{\top}=U_rU_r^{\top}$，$(U_rU_r^{\top})^2=U_rU_r^{\top}$，故由定理 3.1 它是到 $\operatorname{Im}A$ 的正交投影，迹为 $r$。

    **第二步（列满秩）**：此时 $A^{\top}A$ 可逆且 $A^{+}=(A^{\top}A)^{-1}A^{\top}$；最小化 $\|\boldsymbol{x}-A\boldsymbol{\lambda}\|^2$ 得法方程 $A^{\top}A\boldsymbol{\lambda}=A^{\top}\boldsymbol{x}$，故 $A\boldsymbol{\lambda}=A(A^{\top}A)^{-1}A^{\top}\boldsymbol{x}=AA^{+}\boldsymbol{x}$。

    **结论**：$P=AA^{+}=U_rU_r^{\top}$，投影的维数等于 $\operatorname{tr}P=r$；列满秩时 $A^{+}$ 退化为 $(A^{\top}A)^{-1}A^{\top}$。$\square$

## 4. 特征值、谱定理与对角化

投影矩阵的特征值恰好只有 $0$ 与 $1$。特征值描述线性映射沿某些方向只做伸缩，这些方向正是换基能把矩阵化简的地方；对称矩阵的这些方向可以取成两两正交。

!!! abstract "定义 4.1（特征值、代数重数与几何重数）"
    $\lambda$ 是 $A\in\mathbb{R}^{n\times n}$ 的**特征值**（eigenvalue），若存在 $\boldsymbol{x}\neq\boldsymbol{0}$ 使 $A\boldsymbol{x}=\lambda\boldsymbol{x}$，$\boldsymbol{x}$ 称为**特征向量**（eigenvector）；特征空间 $E_\lambda=\ker(A-\lambda I)$ 的维数称**几何重数**，$\det(A-\lambda I)$ 中根的重数称**代数重数**。$A$ 可对角化当且仅当它有 $n$ 个线性无关的特征向量，即每个特征值的两种重数相等。

两种重数之差衡量不可对角化的程度。

!!! abstract "定理 4.1（谱定理，spectral theorem）"
    设 $A\in\mathbb{R}^{n\times n}$ 对称，则存在由 $A$ 的特征向量组成的标准正交基，且所有特征值为实数。写成矩阵即 $A=QDQ^{\top}$，其中 $Q$ 是正交矩阵（orthogonal matrix），$D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。

??? note "证明"
    **要证**：实对称矩阵有由特征向量构成的标准正交基，且其特征值全为实数。

    **已知**：单位球面 $S^{n-1}=\{\boldsymbol{x}:\|\boldsymbol{x}\|=1\}$ 紧致，连续函数在其上取到最大值；在约束 $\boldsymbol{x}^{\top}\boldsymbol{x}=1$ 下 $\nabla(\boldsymbol{x}^{\top}A\boldsymbol{x})=2A\boldsymbol{x}$、$\nabla(\boldsymbol{x}^{\top}\boldsymbol{x})=2\boldsymbol{x}$。

    **第一步（极值给出特征向量）**：令 $f(\boldsymbol{x})=\boldsymbol{x}^{\top}A\boldsymbol{x}$，取 $\boldsymbol{p}_1\in S^{n-1}$ 使 $f$ 最大并记 $\lambda_1=f(\boldsymbol{p}_1)$。Lagrange 条件给出 $A\boldsymbol{p}_1=\mu\boldsymbol{p}_1$，两边与 $\boldsymbol{p}_1$ 取内积得 $\mu=\lambda_1\in\mathbb{R}$，故 $\boldsymbol{p}_1$ 是实特征向量。

    **第二步（正交补不变与归纳）**：若 $\boldsymbol{y}\perp\boldsymbol{p}_1$，则 $\langle A\boldsymbol{y},\boldsymbol{p}_1\rangle=\boldsymbol{y}^{\top}A\boldsymbol{p}_1=\lambda_1\boldsymbol{y}^{\top}\boldsymbol{p}_1=0$，故 $U=\boldsymbol{p}_1^{\perp}$ 在 $A$ 下不变，$A|_U$ 仍对称；对 $A|_U$ 重复第一步并归纳得 $\boldsymbol{p}_2,\dots,\boldsymbol{p}_n$，连同 $\boldsymbol{p}_1$ 构成 $\mathbb{R}^n$ 的标准正交基。令 $Q=[\boldsymbol{p}_1,\dots,\boldsymbol{p}_n]$，则 $Q^{\top}AQ=D$ 且 $Q^{\top}Q=I$，即 $A=QDQ^{\top}$。

    **结论**：对称矩阵永远可以正交对角化；协方差矩阵与二次型沿正交方向解耦靠的就是这条定理。$\square$

这条定理把协方差矩阵写成 $Q\Lambda Q^{\top}$；取最大的若干主方向就是主成分分析（principal component analysis，PCA）。

非对称矩阵可能不可对角化，如 $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$（特征值 $1$ 的代数重数为 $2$、几何重数为 $1$）；它仍可被 SVD 处理。

## 5. SVD：旋转–缩放–旋转与低秩近似

对角化的失败源于「必须用同一组基同时写定义域与值域」。SVD 让定义域与值域各用一组标准正交基：矩阵变成「换基 → 沿坐标轴缩放（并升降维） → 再换基」三步，缩放量就是奇异值（singular value）。

!!! abstract "定理 5.1（奇异值分解）"
    设 $A\in\mathbb{R}^{m\times n}$ 的秩为 $r$。则存在正交矩阵 $U\in\mathbb{R}^{m\times m}$、$V\in\mathbb{R}^{n\times n}$ 与只在 $\Sigma_{ii}=\sigma_i$（$i\le r$）处非零的 $\Sigma\in\mathbb{R}^{m\times n}$，使

    $$A=U\Sigma V^{\top}=\sum_{i=1}^{r}\sigma_i\boldsymbol{u}_i\boldsymbol{v}_i^{\top},\qquad \sigma_1\ge\sigma_2\ge\dots\ge\sigma_r>0 .$$

    $\sigma_i$ 称为**奇异值**。

??? note "推导"
    **目标**：由 $A^{\top}A$ 的谱分解构造 $U,\Sigma,V$，并验证 $\sigma_i=\sqrt{\lambda_i(A^{\top}A)}$。

    **已知**：$A^{\top}A$ 对称半正定；由定理 4.1 有 $A^{\top}A=V\Lambda V^{\top}$，$\lambda_1\ge\dots\ge\lambda_n\ge0$。

    **第一步（定出 $V$ 与 $\sigma_i$）**：取 $V$ 的列为 $A^{\top}A$ 的标准正交特征向量，令 $\sigma_i=\sqrt{\lambda_i}$，并按降序把正特征值排在前 $r$ 个。

    **第二步（定出 $U$ 并验证）**：对 $i\le r$ 令 $\boldsymbol{u}_i=A\boldsymbol{v}_i/\sigma_i$，则 $\langle\boldsymbol{u}_i,\boldsymbol{u}_j\rangle=\boldsymbol{v}_i^{\top}A^{\top}A\boldsymbol{v}_j/(\sigma_i\sigma_j)=\delta_{ij}$，故 $\{\boldsymbol{u}_1,\dots,\boldsymbol{u}_r\}$ 可补全为 $\mathbb{R}^m$ 的标准正交基。$U\Sigma V^{\top}\boldsymbol{v}_j=\sigma_j\boldsymbol{u}_j$（$j\le r$）或 $\boldsymbol{0}$（$j>r$）；由定义 $A\boldsymbol{v}_j=\sigma_j\boldsymbol{u}_j$，而 $j>r$ 时 $\|A\boldsymbol{v}_j\|^2=\lambda_j=0$，故两边在基 $\{\boldsymbol{v}_j\}$ 上一致。

    **结论**：$\sigma_i=\sqrt{\lambda_i(A^{\top}A)}$、$\boldsymbol{v}_i$ 是 $A^{\top}A$ 的单位特征向量、$\boldsymbol{u}_i=A\boldsymbol{v}_i/\sigma_i$；伪逆 $A^{+}=V\Sigma^{+}U^{\top}$ 就是把这套构造反向使用。$\square$

读法：$A\boldsymbol{x}=U\Sigma V^{\top}\boldsymbol{x}$ 时，$V^{\top}$ 换到右奇异基，$\Sigma$ 缩放并补零或截断，$U$ 换到左奇异基。记 $\|M\|_2=\max_{\boldsymbol{x}\neq\boldsymbol{0}}\|M\boldsymbol{x}\|_2/\|\boldsymbol{x}\|_2$（**谱范数**，spectral norm）、$\|M\|_F=(\sum_{ij}M_{ij}^2)^{1/2}$（**Frobenius 范数**，Frobenius norm）。

!!! abstract "定理 5.2（Eckart–Young 低秩近似）"
    设 $A$ 的秩为 $r$，$\hat A_k=\sum_{i=1}^{k}\sigma_i\boldsymbol{u}_i\boldsymbol{v}_i^{\top}$（$k\le r$）。则对任意满足 $\operatorname{rk}B\le k$ 的 $B$ 有 $\|A-B\|_2\ge\sigma_{k+1}$，且

    $$\|A-\hat A_k\|_2=\sigma_{k+1},\qquad \|A-\hat A_k\|_F^2=\sum_{i=k+1}^{r}\sigma_i^2 .$$

??? note "证明"
    **要证**：$\hat A_k$ 在秩不超过 $k$ 的矩阵中最小化谱范数误差，最小值为 $\sigma_{k+1}$；且 Frobenius 误差等于被丢奇异值的平方和。

    **已知**：$\|A\|_2=\sigma_1$；秩–零化度定理 $\dim\ker B+\operatorname{rk}B=n$；$\{\boldsymbol{u}_i\}$、$\{\boldsymbol{v}_i\}$ 分别是标准正交组。

    **第一步（差矩阵的谱范数）**：$A-\hat A_k$ 把 $\boldsymbol{v}_i$（$i>k$）送成 $\sigma_i\boldsymbol{u}_i$、其余送成 $\boldsymbol{0}$。对任意 $\boldsymbol{x}=\sum_ic_i\boldsymbol{v}_i$ 有 $\|(A-\hat A_k)\boldsymbol{x}\|^2=\sum_{i>k}\sigma_i^2c_i^2\le\sigma_{k+1}^2\|\boldsymbol{x}\|^2$，在 $\boldsymbol{x}=\boldsymbol{v}_{k+1}$ 处取等，故 $\|A-\hat A_k\|_2=\sigma_{k+1}$。

    **第二步（最优性）**：反设 $\|A-B\|_2<\sigma_{k+1}$，取 $Z=\ker B\cap\operatorname{span}\{\boldsymbol{v}_1,\dots,\boldsymbol{v}_{k+1}\}$，则 $\dim Z\ge1$。取单位向量 $\boldsymbol{x}\in Z$：一方面 $\|A\boldsymbol{x}\|=\|(A-B)\boldsymbol{x}\|\le\|A-B\|_2<\sigma_{k+1}$，另一方面 $\|A\boldsymbol{x}\|^2=\sum_{i\le k+1}\sigma_i^2c_i^2\ge\sigma_{k+1}^2$，矛盾。

    **第三步（Frobenius）**：$\langle\boldsymbol{u}_i\boldsymbol{v}_i^{\top},\boldsymbol{u}_j\boldsymbol{v}_j^{\top}\rangle_F=\operatorname{tr}(\boldsymbol{v}_i\boldsymbol{u}_i^{\top}\boldsymbol{u}_j\boldsymbol{v}_j^{\top})=\delta_{ij}$，故 $A-\hat A_k$ 的各个秩 $1$ 项两两正交，$\|A-\hat A_k\|_F^2=\sum_{i>k}\sigma_i^2$。

    **结论**：截断 SVD 同时给出谱范数与 Frobenius 范数下的最优秩 $k$ 误差；丢掉的奇异值既是最优误差，也是可验证的压缩率。$\square$

SVD 截断是 PCA 的代数形式：中心化数据矩阵的最佳秩 $k$ 近似给出前 $k$ 个主方向；伪逆给出最小二乘解。

## 6. 矩阵分解速查：LU、Cholesky、QR 与 SVD

四种分解对应四种「$A$ 是什么」的判断，代价则相差常数倍到一个量级。记 $A\in\mathbb{R}^{m\times n}$ 且 $m\ge n$，主导运算量按乘加次数计：

| 分解 | 适用条件 | 分解式 | 主导运算量 | 主要用途 |
| :--- | :--- | :--- | :--- | :--- |
| LU 分解 | $A$ 非奇异（配部分主元）；无主元时各阶顺序主子式非零 | $PA=LU$ | $\tfrac{2}{3}n^3$ | 解多右端的线性方程组、算行列式 |
| Cholesky 分解 | $A$ 对称正定 | $A=LL^{\top}$，$L$ 下三角且对角为正 | $\tfrac{1}{3}n^3$ | 白化与高斯采样、判定正定性 |
| QR 分解 | $A$ 满列秩 | $A=QR$，$Q$ 列正交、$R$ 上三角 | $2mn^2-\tfrac{2}{3}n^3$ | 最小二乘、正交化、特征值算法 |
| 奇异值分解 | 任意矩阵 | $A=U\Sigma V^{\top}$ | $\approx4m^2n+8mn^2+9n^3$ | 伪逆、低秩近似、PCA |

选型直觉：Cholesky 只要 LU 一半的运算量且无需主元交换；QR 与 SVD 依赖正交变换，病态问题更稳定，LU 靠主元交换控制增长因子；分解后应解方程而非显式求逆。

## 例题

!!! example "例 1.1（换基计算）"
    设 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$B=(\boldsymbol{b}_1,\boldsymbol{b}_2)$，其中 $\boldsymbol{b}_1=(1,1)^{\top}$、$\boldsymbol{b}_2=(1,-1)^{\top}$。求换基矩阵 $S$、$A$ 关于 $B$ 的矩阵 $\tilde A=S^{-1}AS$，以及 $\boldsymbol{x}=(3,1)^{\top}$ 在 $B$ 下的坐标。

??? note "解答"
    取 $S=[\boldsymbol{b}_1,\boldsymbol{b}_2]=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$；$S^2=2I$ 给出 $S^{-1}=\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$。

    逐列计算：$A\boldsymbol{b}_1=(3,3)^{\top}=3\boldsymbol{b}_1$、$A\boldsymbol{b}_2=(1,-1)^{\top}=\boldsymbol{b}_2$，故 $\tilde A=\operatorname{diag}(3,1)=S^{-1}AS$。

    坐标为 $S^{-1}\boldsymbol{x}=\tfrac12(4,2)^{\top}=(2,1)^{\top}$，即 $\boldsymbol{x}=2\boldsymbol{b}_1+\boldsymbol{b}_2$。自检：$\operatorname{tr}A=4=3+1$、$\det A=3=3\cdot1$。$\square$

!!! example "例 3.1（投影计算）"
    设 $A=\begin{pmatrix}1&0\\1&1\\0&1\end{pmatrix}$，两列张成 $U\subseteq\mathbb{R}^3$。写出投影矩阵 $P=A(A^{\top}A)^{-1}A^{\top}$，求 $\boldsymbol{x}=(1,2,3)^{\top}$ 在 $U$ 上的投影，并验证误差与 $U$ 正交。

??? note "解答"
    $A^{\top}A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$，$\det=3$，故 $(A^{\top}A)^{-1}=\tfrac13\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$；$A(A^{\top}A)^{-1}=\tfrac13\begin{pmatrix}2&1&-1\\-1&1&2\end{pmatrix}$，于是

    $$P=\tfrac13\begin{pmatrix}2&1&-1\\1&2&1\\-1&1&2\end{pmatrix}.$$

    $P\boldsymbol{x}=\tfrac13(1,8,7)^{\top}$；误差 $\boldsymbol{x}-P\boldsymbol{x}=\tfrac13(2,-2,2)^{\top}$，与 $A$ 的两列内积分别为 $\tfrac13(2-2)=0$ 与 $\tfrac13(-2+2)=0$，确为正交。

    自检：$P$ 对称、幂等，$\operatorname{tr}P=2=\dim U$。$\square$

!!! example "例 5.1（SVD 与秩 $1$ 近似）"
    求 $A=\begin{pmatrix}2&2\\-1&1\end{pmatrix}$ 的 SVD，并给出最优秩 $1$ 近似及其误差。

??? note "解答"
    $A^{\top}A=\begin{pmatrix}5&3\\3&5\end{pmatrix}$ 的特征值为 $8,2$，故 $\sigma_1=2\sqrt2$、$\sigma_2=\sqrt2$，对应单位特征向量 $\boldsymbol{v}_1=\tfrac1{\sqrt2}(1,1)^{\top}$、$\boldsymbol{v}_2=\tfrac1{\sqrt2}(1,-1)^{\top}$。

    由 $\boldsymbol{u}_i=A\boldsymbol{v}_i/\sigma_i$：$A\boldsymbol{v}_1=(2\sqrt2,0)^{\top}$ 给出 $\boldsymbol{u}_1=(1,0)^{\top}$；$A\boldsymbol{v}_2=(0,-\sqrt2)^{\top}$ 给出 $\boldsymbol{u}_2=(0,-1)^{\top}$。于是

    $$A=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\begin{pmatrix}2\sqrt2&0\\0&\sqrt2\end{pmatrix}\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.$$

    自检：$|\det A|=4=\sigma_1\sigma_2=2\sqrt2\cdot\sqrt2$。秩 $1$ 近似 $\hat A_1=\sigma_1\boldsymbol{u}_1\boldsymbol{v}_1^{\top}=\begin{pmatrix}2&2\\0&0\end{pmatrix}$，误差 $A-\hat A_1=\begin{pmatrix}0&0\\-1&1\end{pmatrix}$ 的谱范数与 Frobenius 范数都等于 $\sqrt2=\sigma_2$。$\square$

## 习题

1. 用 SVD 证明：对任意 $A\in\mathbb{R}^{m\times n}$，$AA^{+}$ 是到 $\operatorname{Im}A$ 的正交投影，$A^{+}A$ 是到 $\operatorname{Im}A^{\top}$ 的正交投影；并说明何时 $A^{+}=A^{\top}$。
2. 证明 $\|A-\hat A_k\|_F^2=\sum_{i>k}\sigma_i^2$，说明它与定理 5.2 的谱范数版本相容（$\|M\|_2\le\|M\|_F$），并用例 5.1 的矩阵核验 $k=1$。
3. 对 $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ 求特征值、代数重数与几何重数，判断能否对角化；再求两个奇异值，并解释为什么 SVD 不受缺陷影响。

??? note "习题答案"
    **1.** 由 $A=U\Sigma V^{\top}$、$A^{+}=V\Sigma^{+}U^{\top}$ 得 $AA^{+}=U_rU_r^{\top}$ 与 $A^{+}A=V_rV_r^{\top}$；对称、幂等与像空间分别由 $U_r^{\top}U_r=I=V_r^{\top}V_r$ 与 $\operatorname{col}U_r=\operatorname{Im}A$、$\operatorname{col}V_r=\operatorname{Im}A^{\top}$ 读出，定理 3.1 给出两条投影。当 $A$ 的列标准正交时 $A^{+}=(A^{\top}A)^{-1}A^{\top}=A^{\top}$。

    **2.** 由第三步的正交性，$A-\hat A_k=\sum_{i>k}\sigma_i\boldsymbol{u}_i\boldsymbol{v}_i^{\top}$ 的秩 $1$ 项两两 Frobenius 正交，故范数平方等于系数平方和 $\sum_{i>k}\sigma_i^2$。谱范数与 Frobenius 范数满足 $\|M\|_2\le\|M\|_F\le\sqrt{\operatorname{rk}M}\,\|M\|_2$。例 5.1 中 $A-\hat A_1=\begin{pmatrix}0&0\\-1&1\end{pmatrix}$ 秩为 $1$，两种范数都等于 $\sqrt2=\sigma_2$，平方和为 $2=\sigma_2^2$。

    **3.** 特征多项式 $(1-\lambda)^2$，故 $\lambda=1$ 代数重数为 $2$；$A-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ 秩为 $1$，$E_1=\operatorname{span}\{(1,0)^{\top}\}$ 几何重数为 $1<2$，不可对角化。奇异值由 $A^{\top}A=\begin{pmatrix}1&1\\1&2\end{pmatrix}$ 的特征值 $(3\pm\sqrt5)/2$ 开方得 $\sigma_{1,2}=\sqrt{(3\pm\sqrt5)/2}\approx1.6180,\ 0.6180$，且 $\sigma_1\sigma_2=|\det A|=1$。SVD 只要求两组正交基而不要求特征向量本身构成基，故对缺陷矩阵依然存在。

## 相关页面

- 同模块：[概率、分布与推断](probability-distributions.md)：协方差的谱分解与白化。
- 同模块：[解析几何与几何变换](analytic-geometry.md)：范数、旋转与行列式的几何读法。
- 先修：[向量空间与基](../linear-algebra/axler-vector-spaces.md)：向量空间、基与维数。
- 先修：[线性映射与矩阵](../linear-algebra/axler-linear-maps.md)：核与像、矩阵表示与秩。
- 先修：[内积空间与谱定理](../linear-algebra/axler-inner-product.md)：正交投影与谱定理的严格版本。
- 数值实现：[奇异值分解与低秩逼近](../numerical-linear-algebra/svd.md)：SVD 算法与最小范数解。
- 数值实现：[正交变换与 QR 分解](../numerical-linear-algebra/orthogonal-qr.md)：Householder 反射与最小二乘。
- 数值实现：[高斯消去、LU 分解与灵敏度分析](../numerical-linear-algebra/gauss-lu.md)：主元策略与条件数。

</details>

---

### 19. 经典力学｜刚体静力学：力系简化与平衡

- **页面**：[刚体静力学：力系简化与平衡](../docs/physics/mechanics/statics.md)
- **审阅结论**：**小修**
- **选页理由**：选力系与平衡型页，6 节覆盖主矩、力偶、力系简化、平衡方程、桁架与摩擦自锁。
- **篇幅**：14,845 → 13,360 字符（重写后为原页的 90.0%）
- **清晰**：物理图像先行，主矢/主矩与平衡方程的配套关系清楚，例题的单位与数值可核验。
- **简洁**：14,845 → 13,360 字符（90.0%），6 节 3 例 3 题，删去的 Poinsot 名称不影响主线。
- **合理**：符合经典力学模板；但定理 1.2（力系等效判据）与定理 4.3（二力/三力构件）没有折叠证明或推导。
- **建议**：
  1. 定理 1.2 与 4.3 补 1–2 行由主矩定理/平衡方程直接推得的说明，或改为不编号的“判据/规则”段，避免编号定理缺少论证。
  2. §3 的力螺旋图示若用文字三行即可说清，现在已够；可在例 3.1 后加一句几何读法帮助选简化中心。

<details>
<summary>展开重写后的完整页面（306 行，13,360 字符）</summary>

# 刚体静力学：力系简化与平衡

力系作用下刚体能否静止、支座反力多大，是静力学的两个基本问题。先把力系等价成简单的形式（一个力、一个力偶或一个力螺旋），再用主矢与主矩同时为零判定平衡。本页建立力系简化、平衡方程、桁架与摩擦自锁；相邻内容见[点的运动学与刚体运动学](kinematics.md)与[虚位移原理与分析静力学](virtual-work.md)。

!!! tip "前置与后续"
    - 前置：[线性代数](../../math/linear-algebra/index.md) 的叉积与线性方程组；[点的运动学与刚体运动学](kinematics.md) 的刚体与定轴转动。
    - 后续：[虚位移原理与分析静力学](virtual-work.md) 用虚功重写平衡；[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 把平衡方程换成运动方程。

## 1. 力对点的矩、主矢与主矩

力对刚体的作用取决于大小、方向与作用线；对一点取矩把作用线位置压成矢量，各力矩之和表征转动效果。

!!! abstract "定义 1.1（力对点的矩、主矢与主矩）"
    取定参考系 $Oxyz$；力 $\boldsymbol F$ 作用于点 $P$，$\boldsymbol r_{AP}=\overrightarrow{AP}$。定义**力对点 $A$ 的矩**

    $$\boldsymbol m_A(\boldsymbol F)=\boldsymbol r_{AP}\times\boldsymbol F,\qquad |\boldsymbol m_A|=Fd,$$

    其中 $F=|\boldsymbol F|$，$d$ 为 $A$ 到作用线的距离，单位 $\mathrm{N\cdot m}$。对作用点为 $P_i$ 的力系 $\{\boldsymbol F_i\}$，定义**主矢**与对点 $A$ 的**主矩**

    $$\boldsymbol R=\sum_i\boldsymbol F_i,\qquad \boldsymbol L_A=\sum_i\boldsymbol m_A(\boldsymbol F_i).$$

!!! abstract "定理 1.1（力系主矩定理）"
    同一力系对任意两点 $A,B$ 的主矩满足

    $$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R.$$

??? note "证明"
    **要证**：$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R$。

    **已知**：（i）定义 1.1；（ii）$\overrightarrow{AP_i}=\overrightarrow{AB}+\overrightarrow{BP_i}$。

    **第一步（拆矢径）**：由定义 1.1 及（ii）得

    $$\boldsymbol L_A=\sum_i\big[\overrightarrow{AB}\times\boldsymbol F_i+\overrightarrow{BP_i}\times\boldsymbol F_i\big].$$

    **第二步（提出常矢量）**：$\overrightarrow{AB}$ 与求和指标无关，第一项为 $\overrightarrow{AB}\times\boldsymbol R$，第二项由定义 1.1 为 $\boldsymbol L_B$。

    **结论**：$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R$。$\square$

!!! abstract "定理 1.2（力系等效判据）"
    对同一刚体作用效果相同的两力系称**等效力系**；判据是主矢相同，且对同一点 $A$ 的主矩相同。充分性见定理 3.1，必要性见定理 4.1。

沿作用线滑动不改变效果（滑动矢量），故力矩可任选作用线上的点；加减平衡力系也不改变主矢与主矩。

## 2. 力偶与力偶系

大小相等、方向相反但不共线的两力主矢为零，却仍能使刚体转动；其全部信息是一个矢量——力偶矩。

!!! abstract "定义 2.1（力偶与力偶矩）"
    大小相等、方向相反且不共线的两力称**力偶**；作用线决定作用平面，间距 $d$ 称**力偶臂**。$\boldsymbol P$ 作用于 $A_1$、$-\boldsymbol P$ 作用于 $A_2$ 时，定义

    $$\boldsymbol M=\overrightarrow{A_2A_1}\times\boldsymbol P,\qquad |\boldsymbol M|=Pd,$$

    称**力偶矩**，方向垂直于作用平面。

!!! abstract "定理 2.1（力偶的性质）"
    （1）力偶的主矢恒为零；（2）力偶对任意取矩点的主矩恒等于 $\boldsymbol M$；（3）两力偶等效当且仅当 $\boldsymbol M$ 相等，故力偶矩是自由矢量。

??? note "证明"
    **要证**：（1）（2）及（3）中「等效则力偶矩相等」。

    **已知**：（i）定义 2.1；（ii）定理 1.2。

    **第一步（主矢）**：$\boldsymbol R=\boldsymbol P+(-\boldsymbol P)=\boldsymbol 0$。

    **第二步（主矩与取矩点无关）**：对任意点 $A$，

    $$\boldsymbol L_A=\overrightarrow{AA_1}\times\boldsymbol P+\overrightarrow{AA_2}\times(-\boldsymbol P)=(\overrightarrow{AA_1}-\overrightarrow{AA_2})\times\boldsymbol P=\overrightarrow{A_2A_1}\times\boldsymbol P=\boldsymbol M.$$

    **第三步（自由矢量）**：由（ii），两力偶等效只须 $\boldsymbol M$ 相同；改变 $P,d$ 而保持 $Pd$ 或平移力偶，$\boldsymbol M$ 不变。

    **结论**：力偶的全部作用由力偶矩矢量决定。$\square$

力偶系可合成一个合力偶；力偶不能与单个力平衡。

## 3. 力系向一点的简化

主矩定理使任意力系能在一点「合并」：各力平移到简化中心时补上力偶，力偶再合成，最终只剩一点的一个力与一个力偶。

!!! abstract "定义 3.1（简化中心与两个不变量）"
    把力系向点 $A$ 合并，$A$ 称**简化中心**。主矢 $\boldsymbol R$ 与 $A$ 无关，称**第一不变量**；由定理 1.1，$\boldsymbol L_A\cdot\boldsymbol R$ 也与 $A$ 无关，称**第二不变量**。

!!! abstract "定理 3.1（向一点简化的等效力系）"
    力系 $\{\boldsymbol F_i\}$ 等效于「作用于 $A$ 的力 $\boldsymbol F_A=\boldsymbol R$ 加力偶矩 $\boldsymbol M=\boldsymbol L_A$」。

??? note "证明"
    **要证**：两力系的主矢与对 $A$ 的主矩相同。

    **已知**：（i）$\boldsymbol F_i$ 移到 $A$ 需附加力偶 $\boldsymbol m_A(\boldsymbol F_i)$（定理 1.2、定义 1.1）；（ii）力偶系可合成（第 2 节）；（iii）定理 1.2。

    **第一步（逐个平移）**：由（i）得共点力系（主矢 $\boldsymbol R$）与力偶系（由（ii）合成矩 $\boldsymbol L_A$）。

    **第二步（比较特征量）**：作用于 $A$ 的力对 $A$ 的矩为零，故新力系对 $A$ 的主矩为 $\boldsymbol L_A$，主矢为 $\boldsymbol R$。

    **结论**：由（iii）两力系等效；换简化中心时 $\boldsymbol R$ 不变而 $\boldsymbol L_A$ 改变。$\square$

!!! abstract "定理 3.2（简化结果与力螺旋）"
    记 $R=|\boldsymbol R|$，设 $\boldsymbol R\ne0$。若 $\boldsymbol L_A\cdot\boldsymbol R=0$，力系化为过点 $B$ 的合力 $\boldsymbol R$，$\overrightarrow{AB}=\boldsymbol R\times\boldsymbol L_A/R^2$；若 $\boldsymbol L_A\cdot\boldsymbol R\ne0$，力系化为**力螺旋**：过 $B$ 的力 $\boldsymbol R$ 加力偶矩

    $$\boldsymbol M_B=\frac{\boldsymbol L_A\cdot\boldsymbol R}{R^2}\boldsymbol R,$$

    方向沿 $\boldsymbol R$。若 $\boldsymbol R=0$，只剩合力偶（$\boldsymbol L_A\ne0$）或平衡。

??? note "证明"
    **要证**：按 $B$ 取矩后，力系只剩力、力螺旋或合力偶/平衡四类。

    **已知**：（i）定理 1.1：$\boldsymbol L_B=\boldsymbol L_A+\overrightarrow{BA}\times\boldsymbol R$；（ii）三重矢积公式；（iii）$\overrightarrow{AB}=\boldsymbol R\times\boldsymbol L_A/R^2$。

    **第一步（把主矩搬到 $B$）**：由（i）（ii）（iii）得

    $$\boldsymbol L_B=\boldsymbol L_A-\frac{(\boldsymbol R\times\boldsymbol L_A)\times\boldsymbol R}{R^2}=\frac{\boldsymbol L_A\cdot\boldsymbol R}{R^2}\boldsymbol R.$$

    **第二步（分类）**：$\boldsymbol L_A\cdot\boldsymbol R=0$ 时 $\boldsymbol L_B=0$，只剩过 $B$ 的合力；否则 $\boldsymbol L_B\parallel\boldsymbol R$，为力螺旋。$\boldsymbol R=0$ 时力偶矩与点无关，只剩合力偶或平衡。

    **结论**：力系最终只有平衡、合力偶、合力、力螺旋四种简化结果。$\square$

!!! abstract "定义 3.2（平行力系中心与重心）"
    对沿 $z$ 轴的平行力系 $\boldsymbol F_i=F_i\hat{\boldsymbol e}_z$，若 $\sum_iF_i\ne0$，合力作用线与 $Oxy$ 平面的交点满足

    $$x_B=\frac{\sum_i x_iF_i}{\sum_i F_i},\qquad y_B=\frac{\sum_i y_iF_i}{\sum_i F_i},$$

    称**平行力系中心**。各力同向且大小与质量成正比时即**重心**；均匀场中与质心重合。

汇交力系以交点为简化中心时 $\boldsymbol L_A=0$；平面与平行力系都有 $\boldsymbol L_A\cdot\boldsymbol R=0$，除平衡或合力偶外可合成合力。

## 4. 平衡条件与平衡方程

核心判据是主矢与对一点的主矩都为零。但力系平衡不等于刚体静止：若初始已有角速度，零主矩只让它匀角速转动。

!!! abstract "定义 4.1（平衡力系与静平衡）"
    主矢与对任一点主矩同时为零的力系称**平衡力系**：

    $$\boldsymbol R=\sum_i\boldsymbol F_i=\boldsymbol 0,\qquad \boldsymbol L_A=\sum_i\boldsymbol m_A(\boldsymbol F_i)=\boldsymbol 0.$$

    若刚体初始静止（质心速度与角速度均为零）且受平衡力系作用，称它处于**静平衡**。

!!! abstract "定理 4.1（平面刚体静平衡的充要条件）"
    初始静止的刚体在平面力系作用下保持静止，当且仅当 $\boldsymbol R=0$、$\boldsymbol L_A=0$；等价地

    $$\sum_iX_i=0,\qquad \sum_iY_i=0,\qquad \sum_i m_A(\boldsymbol F_i)=0,$$

    其中 $X_i,Y_i$ 为 $\boldsymbol F_i$ 沿 $x,y$ 轴的分量，力矩按逆时针为正取代数量。

??? note "证明"
    **要证**：上述充要条件。

    **已知**：（i）平面刚体运动方程 $M\boldsymbol a_C=\boldsymbol R$、$I_C\dot\omega=L_C$（$M$ 为质量，$C$ 为质心，$I_C$ 为对质心的转动惯量）；（ii）初始 $\boldsymbol v_C=0$、$\omega=0$；（iii）定理 1.1。

    **第一步（必要性）**：保持静止则 $\boldsymbol a_C=0$、$\dot\omega=0$，由（i）得 $\boldsymbol R=0$、$L_C=0$，再由（iii）得任意点 $\boldsymbol L_A=0$。

    **第二步（充分性）**：若 $\boldsymbol R=0$、$\boldsymbol L_A=0$，由（iii）$L_C=0$；代入（i）得 $\boldsymbol a_C=0$、$\dot\omega=0$。结合（ii），质心速度与角速度保持为零，故静止。

    **结论**：力系平衡是力条件，初始静止是运动学条件，缺一不可。$\square$

!!! abstract "定理 4.2（平面平衡方程的两矩式与三矩式）"
    记 $\sum m_A=\sum_i m_A(\boldsymbol F_i)$。对平面力系：（1）若 $y$ 轴不垂直于 $AB$，则 $\sum m_A=0$、$\sum m_B=0$、$\sum Y_i=0$ 与基本方程等价；（2）若 $A,B,C$ 不共线，则 $\sum m_A=0$、$\sum m_B=0$、$\sum m_C=0$ 也与基本方程等价。

??? note "证明"
    **要证**：两组方程在各自几何条件下都等价于 $\boldsymbol R=0$、$L_A=0$。

    **已知**：（i）若 $\sum m_A=0$ 且 $\boldsymbol R\ne0$，力系化为过 $A$ 的合力；（ii）合力矩定理：$\sum_i\boldsymbol m_B(\boldsymbol F_i)=\overrightarrow{BA}\times\boldsymbol R$。

    **第一步（两矩式）**：由（i）（ii），$\sum m_A=\sum m_B=0$ 使合力作用线同时过 $A,B$，故 $\boldsymbol R\parallel\overrightarrow{BA}$；再由 $\sum Y_i=0$ 和 $y$ 轴不垂直于 $\overrightarrow{BA}$，得 $\boldsymbol R=0$。

    **第二步（三矩式）**：同理 $\sum m_A=\sum m_B=0$ 给出 $\boldsymbol R\parallel\overrightarrow{BA}$ 且过 $A,B$；若 $\boldsymbol R\ne0$，对不共线的 $C$ 取矩不可能为零，故 $\boldsymbol R=0$。

    **结论**：两种形式在几何条件下都给三个独立方程；条件不满足时方程线性相关。$\square$

!!! abstract "定理 4.3（二力构件与三力构件）"
    （1）只在两力作用下平衡的刚体，两力大小相等、方向相反，作用线沿两力作用点连线，称**二力构件**（二力杆）；（2）同一平面内三个力使刚体平衡时，三力作用线必汇交于一点（平行时交于无穷远），称**三力构件**。两结论由定理 4.1 与力的合成得到。

空间问题有六个独立方程（$X_i,Y_i,Z_i$ 为分量）：

$$\sum_iX_i=\sum_iY_i=\sum_iZ_i=0,\qquad \sum_im_{Ax}=\sum_im_{Ay}=\sum_im_{Az}=0.$$

未知量数等于方程数称**静定**，多者称**静不定**；平面刚体 $3$ 个独立方程，空间 $6$ 个。

## 5. 静定结构与桁架

工程桁架由直杆在端点铰接而成；把节点视为质点、载荷只加在节点上，每根杆只受两端沿杆轴的力——二力构件。

!!! abstract "定义 5.1（理想桁架）"
    忽略杆重、把连接抽象为光滑铰链、把所有载荷移到连接点，得到的模型称**理想桁架**，连接点称**节点**。各杆只受两端沿杆轴的力，是二力构件；轴力以拉力为正。

!!! abstract "定理 5.1（零力杆的判别）"
    （1）节点只连接两根不共线杆且无外力时，两杆轴力均为零；（2）节点连接三根杆、其中两根共线、第三根与它们不共线且无外力时，第三根杆的轴力为零。

??? note "证明"
    **要证**：上述两种情形中相应杆的轴力为零。

    **已知**：（i）二力杆的轴力沿杆轴（定理 4.3）；（ii）节点上汇交力系平衡（定理 4.1）。

    **第一步（两杆节点）**：设两杆轴力为 $\boldsymbol N_1,\boldsymbol N_2$。由（ii）$\boldsymbol N_1+\boldsymbol N_2=0$，但两力作用线不共线；由（i）它们分别沿各自杆轴，故 $\boldsymbol N_1=\boldsymbol N_2=0$。

    **第二步（三杆节点）**：设共线两杆轴力为 $\boldsymbol N_1,\boldsymbol N_2$，第三杆为 $\boldsymbol N_3$。由（ii）$\boldsymbol N_1+\boldsymbol N_2+\boldsymbol N_3=0$；前两项沿同一直线，若 $\boldsymbol N_3\ne0$，则第三杆也须沿该直线，与三杆不共线矛盾，故 $\boldsymbol N_3=0$。

    **结论**：零力杆可在列方程前删去。$\square$

平面桁架 $j$ 个节点、$m$ 根杆。节点法每节点两个方程，须从至多两个未知轴力的节点开始；截面法一个平面隔离体三个方程，通常截开三根未知杆。简单桁架 $m=2j-3$，加 $3$ 个支座反力后未知量 $2j$ 与节点方程数相等，故静定。

## 6. 摩擦平衡与自锁

真实接触处还有静摩擦力与滚阻力偶，大小可在区间内调整但不超过极限。

!!! abstract "定义 6.1（静摩擦极限、摩擦角与摩擦锥）"
    接触面有相对滑动趋势时，切向静摩擦力 $F$ 与法向力 $N$ 满足

    $$0\le F\le F_{\max}=fN,\qquad 0\le M\le M_{\max}=\delta N,$$

    其中 $f$ 为静摩擦系数，$\delta$ 为滚阻系数（长度量纲），第二式对应滚动趋势。$F=fN$ 时称**临界状态**；**摩擦角** $\varphi=\arctan f$。全反力 $\boldsymbol S=\boldsymbol N+\boldsymbol F$ 与法线夹角 $\theta$ 满足 $0\le\theta\le\varphi$，绕法线扫出的锥面称**摩擦锥**。

!!! abstract "定理 6.1（滑动自锁条件）"
    设除全反力外，其他力向接触点简化的主矢为 $\boldsymbol R_A$，它与法线的夹角为 $\alpha$。无论 $|\boldsymbol R_A|$ 多大都能静止，当且仅当 $\alpha\le\varphi$；此时称**自锁**。若 $\alpha>\varphi$，则无论 $|\boldsymbol R_A|$ 多小都会滑动。

??? note "证明"
    **要证**：存在满足库仑条件的全反力与 $\boldsymbol R_A$ 平衡，当且仅当 $\alpha\le\varphi$。

    **已知**：（i）库仑条件 $\tan\theta=F/N\le f=\tan\varphi$；（ii）平衡要求 $\boldsymbol S=-\boldsymbol R_A$，故 $\theta=\alpha$。

    **第一步（$\alpha\le\varphi$ 时）**：取 $N=|\boldsymbol R_A|\cos\alpha$、$F=|\boldsymbol R_A|\sin\alpha$，则 $F/N=\tan\alpha\le\tan\varphi=f$，符合（i）。

    **第二步（$\alpha>\varphi$ 时）**：由（ii）所需 $F/N=\tan\alpha>f$，超出静摩擦极限，库仑条件不满足。

    **结论**：自锁条件为 $0\le\alpha\le\varphi$，只与几何角度有关、与力的大小无关。$\square$

滑动后摩擦系数改称动摩擦系数 $f'$，并与相对速度有关；库仑定律只给极限不等式，不能确定 $F$。滚阻力偶矩 $M=\delta N$ 与滚动趋势反向，滚动中始终做负功，能量问题中不能忽略。

## 例题

!!! example "例 3.1（力系向一点简化并判断力螺旋）"
    取 $Oxyz$ 为定系，矢量按分量书写，力以 $\mathrm N$ 计、坐标以 $\mathrm m$ 计。刚体上作用 $\boldsymbol F_1=(2,0,0)$ 于原点 $O$，$\boldsymbol F_2=(0,0,2)$ 于 $P(0,1,0)$。把力系向 $O$ 简化并判断最终结果；若为力螺旋，求其中心线。

??? note "解答"
    由定义 1.1，$\boldsymbol R=\boldsymbol F_1+\boldsymbol F_2=(2,0,2)\,\mathrm N$，对 $O$ 的主矩

    $$\boldsymbol L_O=\boldsymbol r_P\times\boldsymbol F_2=(0,1,0)\times(0,0,2)=(2,0,0)\,\mathrm{N\cdot m}.$$

    第二不变量 $\boldsymbol L_O\cdot\boldsymbol R=4\ne0$，故不能合成一个力，最终为力螺旋。由定理 3.2，$R^2=8$，中心线上一点 $B$ 满足

    $$\overrightarrow{OB}=\frac{\boldsymbol R\times\boldsymbol L_O}{R^2}=(0,\tfrac12,0)\,\mathrm m,$$

    在 $B$ 处

    $$\boldsymbol M_B=\frac{\boldsymbol L_O\cdot\boldsymbol R}{R^2}\boldsymbol R=(1,0,1)\,\mathrm{N\cdot m},$$

    沿 $\boldsymbol R$。故力螺旋轴过 $B(0,\tfrac12,0)$ 且平行于 $\boldsymbol R$。检验：$\boldsymbol M_B\parallel\boldsymbol R$。

!!! example "例 4.1（平面梁的支座反力）"
    水平梁 $AB$ 长 $4\,\mathrm m$，$A$ 端为固定铰链，$B$ 端为滚动支座。梁上作用逆时针力偶 $M=4\,\mathrm{kN\cdot m}$，距 $A$ 端 $1\,\mathrm m$ 处有向下集中力 $F=12\,\mathrm{kN}$，全梁受向下均布载荷 $q=2\,\mathrm{kN/m}$，$A$ 端另受向右水平力 $H=6\,\mathrm{kN}$。梁重不计，求 $A,B$ 处约束反力。

??? note "解答"
    取梁为分离体，取向右、向上为正，力矩逆时针为正。设 $A$ 处反力为 $(N_{Ax},N_{Ay})$，$B$ 处竖直反力为 $N_B$。均布载荷合力 $q\cdot4=8\,\mathrm{kN}$，作用于梁中点。对 $A$ 取矩：

    $$\sum m_A=0:\quad N_B\cdot4-12\cdot1-8\cdot2+4=0,$$

    得 $N_B=6\,\mathrm{kN}$。铅垂、水平方向分别给出

    $$\sum Y=0:\quad N_{Ay}+6-12-8=0,\qquad \sum X=0:\quad N_{Ax}+6=0,$$

    故 $N_{Ay}=14\,\mathrm{kN}$（向上），$N_{Ax}=-6\,\mathrm{kN}$（向左）。检验：$N_{Ay}+N_B=20\,\mathrm{kN}$。

!!! example "例 6.1（梯子的摩擦自锁）"
    梯子 $AB$ 长 $l$，靠在光滑竖直墙上，与墙夹角为 $\alpha$；底端 $A$ 在粗糙水平地面上，静摩擦系数为 $f$，梯重不计。工人重 $P$，可沿梯上到任意位置。证明：工人到达顶端 $B$ 时，梯子不滑的安全条件为 $\alpha\le\arctan f$。

??? note "解答"
    取梯子与工人为分离体，取向右、向上为正，力矩逆时针为正。设工人在距 $A$ 端 $AC$ 处。梯子受墙的法向反力 $N_B$、工人重力 $P$、地面全反力（法向 $N_A$ 与静摩擦 $F$）。平衡方程为

    $$\sum Y=0:\quad N_A=P,\qquad \sum X=0:\quad F=N_B,$$

    对 $A$ 取矩：

    $$\sum m_A=0:\quad P\cdot(AC\sin\alpha)-N_B\cdot l\cos\alpha=0,$$

    得 $N_B=P\frac{AC}{l}\tan\alpha$，从而 $F=P\frac{AC}{l}\tan\alpha$。不滑要求 $F\le fN_A=fP$，即

    $$\tan\alpha\le\frac{l}{AC}f.$$

    条件随 $AC$ 增大而变严；$AC=l$（到达顶端）时得 $\tan\alpha\le f$，即 $\alpha\le\varphi=\arctan f$。若 $\alpha$ 再大，任何重量的工人都会滑倒；这正是定理 6.1 的几何自锁条件。

## 习题

1. 在 $x=0$、$2$、$4\,\mathrm m$ 处分别有竖直向下的力 $3$、$2$、$5\,\mathrm N$。求该平行力系的合力与作用点；若把中间的 $2\,\mathrm N$ 改为向上，合力作用点移到何处？
2. 证明力系对任意两点 $A,B$ 的主矩在主矢方向上的投影相等，并说明为什么 $\boldsymbol R\ne0$ 时「力系可化为一个合力」的充要条件是 $\boldsymbol L_A\cdot\boldsymbol R=0$。
3. 物块放在倾角为 $\theta$ 的粗糙斜面上，静摩擦系数为 $f$。求物块不下滑的条件，并说明它为什么与物块质量无关。

??? note "习题答案"
    **1.** 取向下为正。原力系合力 $F_B=3+2+5=10\,\mathrm N$，由定义 3.2，

    $$x_B=\frac{0\cdot3+2\cdot2+4\cdot5}{10}=2.4\,\mathrm m.$$

    若中间的力改为向上，则 $F_B=3-2+5=6\,\mathrm N$（向下），

    $$x_B=\frac{0\cdot3+2\cdot(-2)+4\cdot5}{6}=\frac83\,\mathrm m\approx2.67\,\mathrm m.$$

    **2.** 由定理 1.1，$\boldsymbol L_A=\boldsymbol L_B+\overrightarrow{AB}\times\boldsymbol R$，两边点乘 $\boldsymbol R$ 得 $\boldsymbol L_A\cdot\boldsymbol R=\boldsymbol L_B\cdot\boldsymbol R$，因为 $(\overrightarrow{AB}\times\boldsymbol R)\cdot\boldsymbol R=0$，这正是第二不变量。若 $\boldsymbol R\ne0$：$\boldsymbol L_A\cdot\boldsymbol R=0$ 时按定理 3.2 可取 $B$ 使 $\boldsymbol L_B=0$，力系化为一力；反之若能化为过某点的合力，对该点取矩为零，移回 $A$ 得 $\boldsymbol L_A\cdot\boldsymbol R=0$。

    **3.** 沿斜面方向，重力分力为 $mg\sin\theta$，最大静摩擦为 $fN=fmg\cos\theta$。不下滑要求 $mg\sin\theta\le fmg\cos\theta$，即 $\tan\theta\le f$，或 $\theta\le\varphi=\arctan f$。质量 $m$ 相消，故条件与质量无关；超过 $\theta=\varphi$ 时无论质量多大都下滑，这是定理 6.1 的摩擦角判据。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：刚体运动与转动惯量，是平衡条件的动力学基础。
- [虚位移原理与分析静力学](virtual-work.md)：用虚位移重写平衡条件，与本页等价。
- [动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)：把主矢、主矩换成动量与角动量的变化率。
- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：广义坐标下的受约束系统；本页是速度为零的特例。
- [线性代数](../../math/linear-algebra/index.md)：叉积与线性方程组，用于力矩与平衡方程求解。
- [物理](../index.md)：模块总入口与阅读顺序。

</details>

---

### 20. 热学｜气体动理论与统计分布

- **页面**：[气体动理论与统计分布](../docs/physics/thermal/kinetic-theory.md)
- **审阅结论**：**小修**
- **选页理由**：选微观统计页，6 节从压强微观解释到麦克斯韦分布、能量均分、玻尔兹曼分布、自由程与 van der Waals 方程。
- **篇幅**：14,523 → 13,020 字符（重写后为原页的 89.7%）
- **清晰**：每条统计规律都先有物理图像，再给公式与适用条件；例题用氧、氮、空气等具体物质，数值实在。
- **简洁**：14,523 → 13,020 字符（89.7%），删去与证明重复的柱体计数和扩展段落，3 例 3 题保留。
- **合理**：符合热学模板；但定理 2.2、3.2、6.1 没有折叠推导，与本页其他定理的写法不一致。
- **建议**：
  1. 定理 2.2（特征速率）可由麦克斯韦分布积分两行得到；定理 3.2 是能量均分求和，定理 6.1 是临界条件 $\partial p/\partial V=\cdots=0$，建议各补 2–3 行推导或明确“直接代入”。
  2. Fermi–Dirac/Bose–Einstein 已按模板移到 tip/相关页面；可在 §6 开头一句话说明本页不展开量子统计，避免读者以为遗漏。

<details>
<summary>展开重写后的完整页面（270 行，13,020 字符）</summary>

# 气体动理论与统计分布

一升空气在常温常压下约有 $2.5\times10^{22}$ 个分子，每个分子每秒碰撞约 $10^{10}$ 次。压强是壁面收回动量的平均速率，温度是平均平动动能的量度；本页把二者还原为统计平均，依次得到麦克斯韦速率分布、能量均分与玻尔兹曼分布，估算热容与平均自由程，最后用 van der Waals 方程修正真实气体。

!!! tip "前置与后续"
    前置：[热力学定律与循环](thermodynamics-laws.md) 中的状态方程 $pV=\nu RT$、内能与焓，以及 [概率与随机过程](../../math/probability/index.md) 中的分布函数与平均值。
    后续：[输运过程与相变](transport-phase.md) 用本页的平均自由程估计扩散、热导与黏性；量子统计见[交换对称性与多电子原子](../quantum/many-electron.md)。

## 1. 压强的微观解释

压强不是静力，而是持续的动量输运：器壁上一小片面积在单位时间内被大量分子撞击、反弹，平均受力等于它收回动量的速率。只需三条假设：分子线度远小于间距、碰撞完全弹性、平衡态速度分布各向同性。

!!! abstract "定义 1.1（理想气体的微观模型）"
    把 $N$ 个质量为 $m$ 的分子看作体积可忽略的刚性小球，除弹性碰撞外无相互作用；数密度 $n=N/V$，物质的量 $\nu=N/N_A$（$N_A$ 为阿伏伽德罗常量）。平衡态下速度分布各向同性，三个分量彼此独立且 $\overline{v_x^2}=\overline{v_y^2}=\overline{v_z^2}$；$f(v_x)$ 记 $x$ 分量分布密度，$\int_{-\infty}^{\infty}f(v_x)\,\mathrm{d}v_x=1$ 且为偶函数。

!!! abstract "定理 1.1（压强公式）"
    设分子数密度为 $n$、质量为 $m$，则

    $$p=\frac13nm\overline{v^{2}}=\frac23n\bar\varepsilon_k,\qquad \bar\varepsilon_k=\frac12m\overline{v^{2}}. \tag{1.1}$$

??? note "推导"
    **要证**：壁面所受平均压强等于单位面积上收回动量的速率，即 $\frac13nm\overline{v^2}$。

    **已知**：定义 1.1 的理想气体微观模型。

    **第一步（柱体计数）**：取 $x$ 轴垂直壁面。$\Delta t$ 内打到面积 $A$ 上、$v_x>0$ 的分子数为 $nf(v_x)v_xA\Delta t\,\mathrm{d}v_x$，每个交付动量 $2mv_x$。

    **第二步（积分成压强）**：对 $v_x>0$ 求和再除以 $A\Delta t$，

    $$p=2mn\int_0^\infty v_x^2f(v_x)\,\mathrm{d}v_x=mn\int_{-\infty}^{\infty}v_x^2f(v_x)\,\mathrm{d}v_x=mn\overline{v_x^2},$$

    最后一步用了 $f$ 的偶性。

    **第三步（各向同性）**：由 $\overline{v_x^2}=\frac13\overline{v^2}$ 与 $\bar\varepsilon_k=\frac12m\overline{v^2}$ 得 (1.1)。

    **结论**：压强只由数密度与平均平动动能决定。 $\square$

式 (1.1) 表明等温压缩只改变 $n$，故 $p\propto1/V$。

!!! abstract "定理 1.2（温度的微观解释）"
    对处于平衡态的理想气体，分子的平均平动动能只由温度决定：

    $$\bar\varepsilon_k=\frac32kT,\qquad k=\frac{R}{N_A}=1.381\times10^{-23}\ \mathrm{J/K}. \tag{1.2}$$

    其中 $R$ 为摩尔气体常量；与式 (1.1) 联立即得 $p=nkT$。

??? note "证明"
    **要证**：$\bar\varepsilon_k=\frac32kT$，并由此得到 $p=nkT$。

    **已知**：式 (1.1)；状态方程 $pV=\nu RT$；$k=R/N_A$，$n=N/V$。

    **第一步（改写状态方程）**：$p=\frac{\nu RT}{V}=\frac{N}{V}\frac{R}{N_A}T=nkT$。

    **第二步（联立消去 $n$）**：代入 $p=\frac23n\bar\varepsilon_k$，约去 $n$ 即得 (1.2)。

    **结论**：$T$ 是平均平动动能的量度，与分子种类无关；同温同数密度下一切理想气体压强相同。 $\square$

在 $300\ \mathrm{K}$ 时 $\bar\varepsilon_k\approx6.2\times10^{-21}\ \mathrm{J}\approx0.039\ \mathrm{eV}$，比化学键能小两个数量级；含能垒的微观过程因此随温度指数变化。

## 2. 麦克斯韦速率分布

蒸发、逃逸与反应速率都取决于「有多少分子跑得足够快」，而定理 1.1 与 1.2 只用到 $\overline{v^2}$，因此必须知道完整的分布。

!!! abstract "定义 2.1（速率分布函数）"
    设 $\mathrm{d}N$ 为速率在 $[v,v+\mathrm{d}v]$ 内的分子数，则 $\mathrm{d}N/N=f(v)\,\mathrm{d}v$；$f$ 称速率分布函数，$\int_0^\infty f(v)\,\mathrm{d}v=1$；对任意 $g(v)$，$\overline{g}=\int_0^\infty g(v)f(v)\,\mathrm{d}v$。

!!! abstract "定理 2.1（麦克斯韦速度与速率分布）"
    平衡态下速度分布是各向同性的高斯分布；换成速率后还要乘上球壳的几何权重 $4\pi v^2$：

    $$f(\boldsymbol v)\,\mathrm{d}^3v=\left(\frac{m}{2\pi kT}\right)^{3/2}\exp\left(-\frac{mv^{2}}{2kT}\right)\mathrm{d}^3v,$$

    $$f(v)\,\mathrm{d}v=4\pi\left(\frac{m}{2\pi kT}\right)^{3/2}v^{2}\exp\left(-\frac{mv^{2}}{2kT}\right)\mathrm{d}v. \tag{2.1}$$

??? note "推导"
    **要证**：速度分布为 $\left(\frac{m}{2\pi kT}\right)^{3/2}e^{-mv^2/2kT}$，乘球壳体积得速率分布。

    **已知**：（i）$f(\boldsymbol v)=f_1(v_x)f_1(v_y)f_1(v_z)=\Phi(v^2)$；（ii）$\overline{v_x^2}=kT/m$（定理 1.2 与定义 1.1）；（iii）$\int_{-\infty}^{\infty}e^{-\alpha x^2}\mathrm{d}x=\sqrt{\pi/\alpha}$。

    **第一步（分离变量）**：取对数后对 $v_x$ 求偏导得 $\frac{f_1'}{f_1}=2v_x\frac{\mathrm{d}\ln\Phi}{\mathrm{d}(v^2)}$；再对 $v_y$ 求偏导得 $\frac{\mathrm{d}^2\ln\Phi}{\mathrm{d}(v^2)^2}=0$，故 $\frac{\mathrm{d}\ln\Phi}{\mathrm{d}(v^2)}=c$、$f_1=Ae^{c v_x^2}$。归一化要求 $c<0$，记 $c=-\alpha$。

    **第二步（归一化与均分定常数）**：$A\sqrt{\pi/\alpha}=1$ 给出 $A=\sqrt{\alpha/\pi}$；又 $\overline{v_x^2}=1/(2\alpha)=kT/m$，得 $\alpha=m/(2kT)$ 与 $A=\sqrt{m/(2\pi kT)}$。

    **第三步（换成速率）**：$f(\boldsymbol v)=A^3e^{-\alpha v^2}$；球坐标下乘以 $4\pi v^2$，得 (2.1)。

    **结论**：分布由 $m$ 与 $T$ 决定，速率分布先升后降。 $\square$

!!! abstract "定理 2.2（三种特征速率）"
    同一个分布在三个物理意义不同的尺度上取到特征值——峰位、平均与均方根：

    $$v_p=\sqrt{\frac{2kT}{m}}=\sqrt{\frac{2RT}{M}},\qquad \bar v=\sqrt{\frac{8kT}{\pi m}}=\sqrt{\frac{8RT}{\pi M}},\qquad v_{\mathrm{rms}}=\sqrt{\frac{3kT}{m}}=\sqrt{\frac{3RT}{M}}, \tag{2.2}$$

    其中 $M$ 为摩尔质量。三者之比恒为 $v_p:\bar v:v_{\mathrm{rms}}=\sqrt2:\sqrt{8/\pi}:\sqrt3=1:1.128:1.225$，与气体种类和温度都无关。

峰位由 $f'(v_p)=0$ 定出，后两式由 (2.1) 的积分与 $\overline{v^2}=3kT/m$ 得到；$0.5v_p<v<1.5v_p$ 的分子约占 $71\%$，尾部含 $e^{-E_a/kT}$ 因子（$E_a$ 为能量阈值）。

## 3. 能量均分定理与热容

分子还能转动、振动，这些运动同样通过碰撞交换能量，因此也参与热容的分配；定理 2.1 只处理了平动三个自由度。

!!! abstract "定理 3.1（能量均分定理）"
    在温度 $T$ 的经典平衡态下，能量表达式中每一个**二次型**自由度——形如 $\frac12a\dot q^2$ 的动能项或 $\frac12bq^2$ 的势能项——平均都分到 $\frac12kT$。含 $i$ 个二次型自由度的分子，平均能量为 $\frac i2kT$。

??? note "推导"
    **要证**：每个二次型自由度平均贡献 $\frac12kT$。

    **已知**：平衡分布 $\propto e^{-E/kT}$，$E=\frac12aq^2$。

    **第一步（归一化）**：$\int e^{-aq^2/(2kT)}\mathrm{d}q=\sqrt{2\pi kT/a}$。

    **第二步（平均值）**：$\overline E=\frac12a\cdot\frac{\int q^2e^{-aq^2/(2kT)}\mathrm{d}q}{\int e^{-aq^2/(2kT)}\mathrm{d}q}=\frac12a\cdot\frac{kT}{a}=\frac12kT$，与 $a$ 无关。

    **第三步（求和）**：各二次型独立，$i$ 个相加得 $\frac i2kT$。

    **结论**：每个二次型自由度平均贡献 $\frac12kT$；能级间距远大于 $kT$ 时冻结。 $\square$

自由度能否激发取决于能级间距与 $kT$：双原子分子转动特征温度只有几 K，常温下 $i=5$（3 平动加 2 转动）；振动特征温度在 $10^3\ \mathrm{K}$ 量级，高温才解冻成 $i=7$（一个振动模式贡献动能与势能两个二次型）。氢的转动特征温度约 $85\ \mathrm{K}$，低温氢 $i=3$。

!!! abstract "定理 3.2（内能与摩尔热容）"
    由定理 3.1，对物质的量为 $\nu$ 的理想气体，内能 $U=\frac i2\nu RT$，且定容、定压摩尔热容与绝热指数分别为

    $$C_{V,m}=\frac i2R,\qquad C_{p,m}=\frac{i+2}{2}R,\qquad \gamma=\frac{C_{p,m}}{C_{V,m}}=1+\frac2i. \tag{3.1}$$

    定压时每摩尔多做 $R\Delta T$ 的体积功，故 $C_{p,m}-C_{V,m}=R$。

单原子气体 $C_{V,m}=12.5\ \mathrm{J/(mol\cdot K)}$、$\gamma=1.67$；双原子 $20.8$、$1.40$；$i=6$ 的非线性多原子 $24.9$、$1.33$。氮与氧的实测 $\gamma$ 接近 $1.40$。固体中每个原子三个方向各有动能与势能项，$i=6$，故每摩尔原子的 $C_{V,m}=3R$，即杜隆–珀蒂定律；低温下按 $T^3$ 跌落，是自由度冻结的证据。

## 4. 玻尔兹曼分布

加上重力、电场或离心力后，密度就不再均匀，而麦克斯韦分布与位置无关；把「按动能分配」改成「按总能量分配」，就得到有外场时的分布。

!!! abstract "定理 4.1（玻尔兹曼分布）"
    在温度 $T$ 的平衡态、外场势能 $\varepsilon_p(\boldsymbol r)$ 中，数密度按势能指数衰减：

    $$n(\boldsymbol r)=n_0\exp\left[-\frac{\varepsilon_p(\boldsymbol r)}{kT}\right],\qquad \mathrm{d}N\propto\exp\left[-\frac{\varepsilon_k+\varepsilon_p}{kT}\right]\mathrm{d}^3r\,\mathrm{d}^3v, \tag{4.1}$$

    其中 $\varepsilon_k$ 为动能，$n_0$ 为 $\varepsilon_p=0$ 处的数密度；速度分布仍是麦克斯韦分布，与位置无关。

??? note "推导"
    **要证**：等温大气中 $n(h)=n_0e^{-mgh/kT}$，并推广成按总能量加权的 (4.1)。

    **已知**：$\mathrm{d}p=-nmg\,\mathrm{d}h$，$p=nkT$，$\varepsilon_p=mgh$（$g$ 为常数）。

    **第一步（合成微分方程）**：代入 $p=nkT$，$kT\,\mathrm{d}n=-nmg\,\mathrm{d}h$，即 $\frac{\mathrm{d}n}{n}=-\frac{mg}{kT}\mathrm{d}h$。

    **第二步（积分）**：$n=n_0e^{-mgh/kT}$；等温下 $p\propto n$，故 $p=p_0e^{-mgh/kT}=p_0e^{-Mgh/RT}$。

    **第三步（认出普遍形式）**：把 $mgh$ 换成任意保守势能 $\varepsilon_p(\boldsymbol r)$；速度部分仍由定理 2.1 给出且与位置无关，相乘即 (4.1)。

    **结论**：标高 $h_0=RT/(Mg)=kT/(mg)$，分布只由势能与 $kT$ 的比值决定。 $\square$

对空气（$M=29\ \mathrm{g/mol}$、$288\ \mathrm{K}$），$h_0\approx8.4\ \mathrm{km}$，即每升高 $8.4\ \mathrm{km}$ 气压降到 $1/e$。

## 5. 平均自由程与碰撞频率

黏性、热导与扩散的量级都由分子一次自由飞行能走多远决定；真空技术则要比较这个长度与容器尺寸，才能判断气体是否还表现为连续介质。

!!! abstract "定义 5.1（平均自由程与碰撞频率）"
    平均自由程（mean free path）$\lambda$ 是分子在连续两次碰撞之间走过的平均路程；碰撞频率 $\bar Z$ 是单位时间内分子的平均碰撞次数，两者满足 $\lambda=\bar v/\bar Z$。

!!! abstract "定理 5.1（刚性球气体的自由程）"
    设稀薄气体（$\lambda$ 远小于容器尺度）中分子直径为 $d$、数密度为 $n$，则

    $$\bar Z=\sqrt2\,\pi d^2n\,\bar v,\qquad \lambda=\frac{\bar v}{\bar Z}=\frac{1}{\sqrt2\,\pi d^2n}=\frac{kT}{\sqrt2\,\pi d^2p}. \tag{5.1}$$

??? note "推导"
    **要证**：$\bar Z=\sqrt2\sigma n\bar v$、$\lambda=1/(\sqrt2\pi d^2n)$，以及 $\lambda\propto T/p$。

    **已知**：（i）刚性球直径 $d$，$\sigma=\pi d^2$；（ii）$\bar v=\sqrt{8kT/\pi m}$（定理 2.2）；（iii）$p=nkT$。

    **第一步（先让其余分子静止）**：一个分子以 $\bar v$ 飞行，$\Delta t$ 内扫过体积 $\sigma\bar v\Delta t$，其中分子数为 $\sigma\bar v\Delta t\,n$，故 $\lambda_0=1/(\sigma n)$。

    **第二步（相对速率修正）**：两独立麦克斯韦分布之差的相对速度仍是麦克斯韦型，质量换成约化质量 $m/2$，平均速率为 $\sqrt2\,\bar v$，故 $\bar Z=\sqrt2\sigma n\bar v$。

    **第三步（取倒数）**：$\lambda=1/(\sqrt2\pi d^2n)$；由 $n=p/(kT)$ 得 $\lambda=kT/(\sqrt2\pi d^2p)$。

    **结论**：$\lambda\propto T/p$，与分子质量无关。 $\square$

等温地从 $1\ \mathrm{atm}$ 抽到 $10^{-3}\ \mathrm{Pa}$，$\lambda$ 增大约 $10^8$ 倍，达到约 $6\ \mathrm{m}$，进入分子流区。黏度 $\eta\approx\frac13\rho\bar v\lambda$（$\rho$ 为质量密度）中 $\rho\propto p$ 与 $\lambda\propto1/p$ 相消，稀薄气体黏度近似与压强无关，见[输运过程与相变](transport-phase.md)。

## 6. 真实气体与 van der Waals 方程

理想模型忽略分子体积与吸引，这两条在高压低温下都失效：压缩因子 $Z=pV_m/(RT)$ 不再等于 $1$（$V_m=V/\nu$）。修正的办法是把两条假设各折算成一个参数。

!!! abstract "定理 6.1（van der Waals 方程）"
    对物质的量为 $\nu$ 的气体，

    $$\left(p+\frac{\nu^2a}{V^2}\right)(V-\nu b)=\nu RT,\qquad \left(p+\frac{a}{V_m^2}\right)(V_m-b)=RT, \tag{6.1}$$

    其中 $a$ 度量分子间吸引导致的压强亏损，$b$ 是硬球排除体积；$a,b$ 近似与温度无关，只在偏离理想气体不大的范围内可靠。

$b$ 来自硬球不可重叠：一个分子给邻近分子让出的空间是自身体积的 $4$ 倍，故 $b=\frac23N_A\pi d^3$。$a$ 来自吸引的不对称：内部分子净受力为零，离壁面一个力程内的分子被内部往内拉；撞壁分子数与每个被拉回动量都 $\propto n$，故压强亏损 $\propto n^2\propto1/V^2$。

!!! abstract "命题 6.1（临界参数与对应态）"
    对 van der Waals 气体，压缩因子在低压下展开为

    $$Z=1+\frac{1}{V_m}\left(b-\frac{a}{RT}\right)+O\left(V_m^{-2}\right). \tag{6.2}$$

    等温线的极值条件 $(\partial p/\partial V_m)_T=(\partial^2p/\partial V_m^2)_T=0$ 给出临界常数

    $$V_{m,c}=3b,\qquad p_c=\frac{a}{27b^2},\qquad T_c=\frac{8a}{27Rb},\qquad Z_c=\frac{p_cV_{m,c}}{RT_c}=\frac38. \tag{6.3}$$

    以 $p_c,V_{m,c},T_c$ 为单位重写 (6.1)，得到不含物质参数的约化方程

    $$\left(p_r+\frac{3}{v_r^2}\right)(3v_r-1)=8T_r,\qquad p_r=\frac{p}{p_c},\quad v_r=\frac{V_m}{V_{m,c}},\quad T_r=\frac{T}{T_c}. \tag{6.4}$$

    约化状态方程近似相同，这就是**对应态定律**（law of corresponding states）。

??? note "推导"
    **要证**：维里展开 (6.2)、临界常数 (6.3) 与约化方程 (6.4)。

    **已知**：(6.1)；临界条件 $(\partial p/\partial V_m)_T=(\partial^2p/\partial V_m^2)_T=0$。

    **第一步（维里展开）**：由 $p=RT/(V_m-b)-a/V_m^2$ 展开 $1/(V_m-b)$，得 (6.2)。

    **第二步（临界条件）**：一阶、二阶偏导为零给出 $V_{m,c}=3b$；代回得 $T_c=8a/(27Rb)$、$p_c=a/(27b^2)$，故 $Z_c=3/8$。

    **第三步（约化）**：以 $p=p_cp_r$、$V_m=V_{m,c}v_r$、$T=T_cT_r$ 代入 (6.1)，得 (6.4)。

    **结论**：$Z_c=3/8$ 与 $a,b$ 无关；对应态定律是近似。 $\square$

第二维里系数 $b-a/(RT)$ 在 $T_B=a/(Rb)$（**玻意耳温度**）处变号：$T>T_B$ 时 $Z$ 随压强单调增大；$T<T_B$ 时 $Z$ 先降后升。$a,b$ 因此可从等温线偏离中测出。

$T<T_c$ 时等温线有极大与极小，$\partial p/\partial V_m>0$ 的中间段力学不稳定，实际气体分裂为气液两相；$T=T_c$ 时极值合并。实测 $Z_c\approx0.23\text{–}0.31$，比 $3/8$ 小；把 $a$ 改成温度的函数可改进，临界现象见[输运过程与相变](transport-phase.md)。

## 例题

!!! example "例 2.1（氧分子的三种速率）"
    氧气（$M=32\ \mathrm{g/mol}$）处在 $300\ \mathrm{K}$。求 $v_p$、$\bar v$、$v_{\mathrm{rms}}$ 与平均平动动能，并判断转动是否已解冻。

??? note "解答"
    $v_p=\sqrt{2RT/M}\approx395\ \mathrm{m/s}$，$\bar v=\sqrt{8RT/\pi M}\approx446\ \mathrm{m/s}$，$v_{\mathrm{rms}}=\sqrt{3RT/M}\approx484\ \mathrm{m/s}$，比值与 (2.2) 一致。

    $\bar\varepsilon_k=\frac32kT\approx6.2\times10^{-21}\ \mathrm{J}\approx0.039\ \mathrm{eV}$。氧的转动特征温度约 $2\ \mathrm{K}$，故转动解冻、$i=5$；振动特征温度约 $2.3\times10^3\ \mathrm{K}$，常温下未激发。 $\square$

!!! example "例 3.1（氮气的热容与绝热指数）"
    把氮气视为双原子理想气体，求 $300\ \mathrm{K}$ 时的 $C_{V,m}$、$C_{p,m}$ 与 $\gamma$；$1\ \mathrm{mol}$ 氮气等容升温 $10\ \mathrm{K}$ 内能增加多少？误当作单原子气体会差多少？

??? note "解答"
    双原子分子 $i=5$：$C_{V,m}=\frac52R\approx20.8\ \mathrm{J/(mol\cdot K)}$，$C_{p,m}=\frac72R\approx29.1\ \mathrm{J/(mol\cdot K)}$，$\gamma=1.40$。等容升温 $\Delta U=C_{V,m}\Delta T=2.5\times8.31\times10\approx208\ \mathrm{J}$。

    若按单原子 $i=3$：$C_{V,m}\approx12.5\ \mathrm{J/(mol\cdot K)}$、$\gamma\approx1.67$、$\Delta U\approx125\ \mathrm{J}$，低约 $40\%$；实测 $\gamma\approx1.40$ 支持 $i=5$。 $\square$

!!! example "例 5.1（空气的平均自由程）"
    空气取 $d=3.7\times10^{-10}\ \mathrm{m}$、$M=29\ \mathrm{g/mol}$，在 $273\ \mathrm{K}$、$1.01\times10^{5}\ \mathrm{Pa}$ 下求数密度、平均自由程与碰撞频率，并把 $\lambda$ 与分子间距比较。

??? note "解答"
    $n=p/kT=1.01\times10^5/(1.381\times10^{-23}\times273)\approx2.7\times10^{25}\ \mathrm{m^{-3}}$，分子间距 $n^{-1/3}\approx3.3\times10^{-9}\ \mathrm{m}$；$\bar v=\sqrt{8RT/\pi M}\approx447\ \mathrm{m/s}$。

    由 (5.1)：$\lambda=1/(\sqrt2\pi d^2n)\approx6.1\times10^{-8}\ \mathrm{m}$，$\bar Z=\bar v/\lambda\approx7.3\times10^{9}\ \mathrm{s^{-1}}$。$\lambda$ 约为间距的 $18$ 倍。 $\square$

## 习题

1. 用式 (1.1) 与 (1.2) 写出 $\overline{v^2}$ 的表达式，并求 $273\ \mathrm{K}$、$1.01\times10^5\ \mathrm{Pa}$ 下氦气（$M=4\ \mathrm{g/mol}$）的数密度与方均根速率，与同温下的氧气比较。
2. 用 $x=v/v_p\gg1$ 时的渐近式估计 $v>3v_p$ 的分子所占比例，并由此说明反应速率为什么对温度极其敏感。
3. 由 (6.3) 与二氧化碳的 $T_c=304\ \mathrm{K}$、$p_c=7.4\times10^6\ \mathrm{Pa}$ 求 $a$ 与 $b$，再由 $b$ 估计分子直径。

??? note "习题答案"
    **1.** 由 $\bar\varepsilon_k=\frac12m\overline{v^2}=\frac32kT$ 得 $\overline{v^2}=3kT/m=3RT/M$。氦的数密度 $n=p/kT\approx2.7\times10^{25}\ \mathrm{m^{-3}}$，与同温同压的氧气相同；$v_{\mathrm{rms}}=\sqrt{3RT/M}\approx1.3\times10^3\ \mathrm{m/s}$，比同温氧气的 $461\ \mathrm{m/s}$ 快 $\sqrt8$ 倍。

    **2.** 令 $x=v/v_p$，则 $f(x)=\frac{4}{\sqrt\pi}x^2e^{-x^2}$。$\int_a^\infty x^2e^{-x^2}\mathrm{d}x\approx\frac{a}{2}e^{-a^2}(1+\frac{1}{2a^2})$，取 $a=3$ 得 $P(v>3v_p)\approx4.4\times10^{-4}$。指数因子为 $e^{-E_a/kT}$：$E_a/kT=30$ 时，温度升高 $10\%$ 使该比例增大约 $e^{30(1-1/1.1)}\approx15$ 倍，反应速率因此对温度极敏感。

    **3.** 由 (6.3)：$b=\frac{RT_c}{8p_c}\approx4.3\times10^{-5}\ \mathrm{m^3/mol}$，$a=\frac{27R^2T_c^2}{64p_c}\approx0.36\ \mathrm{Pa\cdot m^6/mol^2}$。由 $b=\frac23N_A\pi d^3$ 得 $d=\left(\frac{3b}{2\pi N_A}\right)^{1/3}\approx3.2\times10^{-10}\ \mathrm{m}$。

## 相关页面

- [热力学定律与循环](thermodynamics-laws.md)：状态方程与内能、焓。
- [输运过程与相变](transport-phase.md)：输运估计中的后续应用。
- [概率与随机过程](../../math/probability/index.md)：分布函数与平均值。
- [交换对称性与多电子原子](../quantum/many-electron.md)：麦克斯韦分布的量子推广。
- [热学](index.md)：知识地图与阅读顺序。

</details>

---

### 21. 电磁学｜静电场：库仑定律、高斯定理与电势

- **页面**：[静电场：库仑定律、高斯定理与电势](../docs/physics/electromagnetism/electrostatics.md)
- **审阅结论**：**通过**
- **选页理由**：选主线开篇页，6 节覆盖库仑定律、高斯定理、电势、导体、电介质与电容、静电能。
- **篇幅**：14,398 → 12,668 字符（重写后为原页的 88.0%）
- **清晰**：“力→场→通量/环流→导体/介质→能量”的物理主线完整，高斯定理与能量公式都给出折叠证明。
- **简洁**：14,398 → 12,668 字符（88.0%），删除重复动机与冗长解释，2 例 3 题，场能与电容计算的例题有双算法核对。
- **合理**：符合电磁学模板；参数、介质条件与参考点约定都交代。
- **建议**：
  1. 定义 5.2 保留了平行板电容公式但未给折叠推导；可补 2 行 $E=\sigma/\varepsilon$ 与 $U=Ed$ 的代入，保持“公式后有推导”的体例。
  2. 定理 6.1 的证明第一步直接用了“自由电荷组装功”，建议在 **已知** 中把该式的来源/适用条件写清楚（线性介质、自由电荷）。

<details>
<summary>展开重写后的完整页面（295 行，12,668 字符）</summary>

# 静电场：库仑定律、高斯定理与电势

电荷之间的相互作用如何跨越真空传递？本页把“力”拆成“场”，用电通量与环流建立高斯定理与电势，再讨论导体、电介质、电容和静电能。导体与场能专题见[导体、电容与静电场能量](conductors-capacitors-energy.md)，边值问题见[静电场的边值问题：唯一性与镜像法](boundary-value.md)。

!!! tip "前置与后续"
    - 前置：[数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)（矢量分析与 Poisson 方程）
    - 后续：[导体、电容与静电场能量](conductors-capacitors-energy.md)、[麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)

## 1. 电荷与电场强度

静电力由库仑定律给出；为把它改写成“电荷产生场、场作用于电荷”，需定义电场强度与叠加原理。

!!! abstract "定义 1.1（库仑定律）"
    真空中两个静止点电荷之间的作用力沿连线，大小与电荷量乘积成正比、与距离平方成反比：

    $$F=\frac{1}{4\pi\varepsilon_0}\frac{|q_1q_2|}{r^2},\qquad \varepsilon_0=8.854\times10^{-12}\ \mathrm{C^2/(N\cdot m^2)} .$$

    矢量形式为 $\boldsymbol F_{12}=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r_{12}^3}\boldsymbol r_{12}$，其中 $\boldsymbol r_{12}=\boldsymbol r_2-\boldsymbol r_1$ 由电荷 1 指向电荷 2，$q_1q_2>0$ 时相斥。$\varepsilon_0$ 为真空电容率（permittivity of vacuum），$k=1/(4\pi\varepsilon_0)=8.99\times10^9\ \mathrm{N\cdot m^2/C^2}$ 为库仑常数。

    实验上，在 $10^{-15}$ 到 $10^{7}\,\mathrm{m}$ 内平方反比偏离低于 $10^{-16}$；$r\to0$ 的 $F\to\infty$ 是点电荷模型的局限。

!!! abstract "定义 1.2（电场强度）"
    把试探电荷 $q_0$（电量足够小，不显著改变场源分布）放在空间某点，受力为 $\boldsymbol F$，定义该点的**电场强度**（electric field strength）

    $$\boldsymbol E=\frac{\boldsymbol F}{q_0}.$$

    $\boldsymbol E$ 只与场源分布和场点位置有关，与 $q_0$ 的大小、正负无关。点电荷 $Q$ 的场强为 $\boldsymbol E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{Q}{r^3}\boldsymbol r$；场源为多个电荷或连续分布时，场强叠加原理给出

    $$\boldsymbol E=\sum_i\boldsymbol E_i,\qquad \boldsymbol E=\frac{1}{4\pi\varepsilon_0}\int\frac{\boldsymbol r}{r^3}\,dq .$$

    式中 $\boldsymbol r$ 由电荷元 $dq$ 所在源点指向场点，$r=|\boldsymbol r|$；场与试探电荷无关。

## 2. 电通量与高斯定理

场强是逐点矢量，直接积分往往困难；电通量把闭合面上的场汇总为标量，高斯定理把它与面内电荷联系起来。

!!! abstract "定义 2.1（电通量）"
    在曲面 $S$ 上取面元 $d\boldsymbol S=\boldsymbol n\,dS$（$\boldsymbol n$ 为单位法向量），定义电场穿过 $S$ 的**电通量**（electric flux）

    $$\Phi_e=\int_S\boldsymbol E\cdot d\boldsymbol S.$$

    开放曲面的法向可任选一侧；闭合曲面约定 $\boldsymbol n$ 指向外侧，此时 $\Phi_e$ 度量电场线净流出的条数。

!!! abstract "定理 2.1（高斯定理）"
    真空中对任意闭合曲面 $S$，

    $$\oint_S\boldsymbol E\cdot d\boldsymbol S=\frac{q_{\text{内}}}{\varepsilon_0},$$

    其中 $q_{\text{内}}$ 为 $S$ 所围电荷的代数和。微分形式为 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$，其中 $\rho$ 为电荷体密度。

??? note "证明"
    **要证**：高斯定理的积分形式与微分形式。

    **已知**：点电荷场与叠加原理（定义 1.2）；立体角性质。

    **第一步**（点电荷在面内）：面元 $d\boldsymbol S$ 对电荷张的立体角为 $d\Omega=\cos\theta\,dS/r^2$（$\theta$ 为 $\boldsymbol r$ 与 $\boldsymbol n$ 的夹角），故 $\boldsymbol E\cdot d\boldsymbol S=\dfrac{q}{4\pi\varepsilon_0}d\Omega$；全面对内部点张成 $4\pi$，积分得 $q/\varepsilon_0$。

    **第二步**（点电荷在面外）：射线一进一出，进出两处 $r$ 相同而外法向相反，$d\Omega$ 反号，通量抵消为零。

    **第三步**（叠加）：对每个点电荷分别用前两步再求和，面内电荷贡献 $q_i/\varepsilon_0$，面外贡献 $0$，得 $q_{\text{内}}/\varepsilon_0$。

    **第四步**（微分形式）：取 $S$ 为体积 $V$ 的边界，由散度定理即得 $\nabla\cdot\boldsymbol E=\rho/\varepsilon_0$。

    **结论**：积分与微分形式均成立。 $\square$

高斯定理对任意闭合曲面成立，但只有对称性使场在面上大小恒定、方向与法向夹角固定时，才能由它解出场强；同心球面、同轴圆柱面与扁盒形高斯面分别给出球壳、无限长带电直线（线电荷密度 $\lambda$，$E=\lambda/(2\pi\varepsilon_0r)$）与无限大平面（面电荷密度 $\sigma$，$E=\sigma/(2\varepsilon_0)$）的场。

## 3. 环路定理与电势

高斯定理给出通量，却不给出环流；环路定理说明静电力做功与路径无关，并引出电势。

!!! abstract "定理 3.1（静电场环路定理）"
    场源电荷静止时，静电场沿任意闭合路径的环流为零：

    $$\oint_L\boldsymbol E\cdot d\boldsymbol l=0,\qquad \nabla\times\boldsymbol E=\boldsymbol 0 .$$

??? note "证明"
    **要证**：对任意闭合路径 $L$，$\oint_L\boldsymbol E\cdot d\boldsymbol l=0$。

    **已知**：点电荷场与场强叠加原理（定义 1.2）。

    **第一步**（单个点电荷，任意路径）：沿 $A\to B$ 取位移元 $d\boldsymbol l$。由 $\boldsymbol r\cdot d\boldsymbol l=r\,dr$，

    $$\boldsymbol E\cdot d\boldsymbol l=\frac{q}{4\pi\varepsilon_0}\frac{\boldsymbol r\cdot d\boldsymbol l}{r^3}=\frac{q}{4\pi\varepsilon_0}\frac{dr}{r^2},$$

    故 $\int_A^B\boldsymbol E\cdot d\boldsymbol l=\dfrac{q}{4\pi\varepsilon_0}\Big(\dfrac{1}{r_A}-\dfrac{1}{r_B}\Big)$。

    **第二步**（闭合路径）：取 $A=B$，积分值为零。

    **第三步**（叠加）：任意分布的场是各点电荷场之和，闭路积分逐项为零。

    **结论**：$\oint_L\boldsymbol E\cdot d\boldsymbol l=0$，静电场无旋。 $\square$

!!! abstract "定义 3.1（电势与电势能）"
    由定理 3.1，线积分只依赖端点。选定参考点 $P_0$（通常取无穷远）后定义**电势**（electric potential）

    $$\varphi(A)=\int_A^{P_0}\boldsymbol E\cdot d\boldsymbol l,\qquad \varphi(A)-\varphi(B)=\int_A^B\boldsymbol E\cdot d\boldsymbol l .$$

    电势单位为伏特 $\mathrm{V}=\mathrm{J/C}$。点电荷的电势为 $\varphi=\dfrac{q}{4\pi\varepsilon_0r}$，且 $\varphi=\sum_i\varphi_i$。电荷 $q$ 在电势 $\varphi$ 处的**电势能**为 $W=q\varphi$；$\boldsymbol E=-\nabla\varphi$，等势面与电场线正交。

!!! abstract "定理 3.2（Poisson 方程）"
    真空中电势满足 Poisson 方程 $\nabla^2\varphi=-\rho/\varepsilon_0$；无电荷区域退化为 Laplace 方程 $\nabla^2\varphi=0$。

??? note "证明"
    **要证**：$\nabla^2\varphi=-\rho/\varepsilon_0$。

    **已知**：高斯定理的微分形式（定理 2.1）与 $\boldsymbol E=-\nabla\varphi$（定义 3.1）。

    **第一步**：代入得 $-\nabla^2\varphi=\rho/\varepsilon_0$。

    **结论**：Poisson 方程成立；$\rho=0$ 时退化为 Laplace 方程。 $\square$

## 4. 导体与静电平衡

把静电场用于导体，先要确定自由电荷停止宏观移动后的状态。

!!! abstract "定义 4.1（静电平衡）"
    导体中的自由电荷重新分布，直到内部无宏观电流、电荷分布稳定，这一状态称为**静电平衡**（electrostatic equilibrium）。

    金属的弛豫时间约 $10^{-14}\,\mathrm{s}$。

!!! abstract "定理 4.1（静电平衡时导体的性质）"
    处于静电平衡的导体满足：(1) 内部场强处处为零；(2) 表面附近的场强垂直于表面；(3) 导体是等势体，表面是等势面；(4) 净电荷只分布在表面。

??? note "证明"
    **要证**：上述四条性质。

    **已知**：静电平衡的定义（定义 4.1）；自由电荷受力 $\boldsymbol F=q\boldsymbol E$（定义 1.2）；电势差与场强关系（定义 3.1）；高斯定理（定理 2.1）。

    **第一步**（证 (1)）：若内部 $\boldsymbol E\ne\boldsymbol 0$，自由电荷仍受力移动，与平衡矛盾，故 $\boldsymbol E=\boldsymbol 0$。

    **第二步**（证 (2)）：若有切向场 $E_t\ne0$，表面电荷受切向力滑动，与平衡矛盾，故场强沿法向。

    **第三步**（证 (3)）：内部 $\boldsymbol E=\boldsymbol 0$，任意两点间沿内部路径 $\varphi(A)-\varphi(B)=\int_A^B\boldsymbol E\cdot d\boldsymbol l=0$。

    **第四步**（证 (4)）：在导体内部任取闭合曲面，由 (1) 与高斯定理，所围净电荷为零；故净电荷只能分布在表面。

    **结论**：四条性质成立。 $\square$

!!! abstract "定理 4.2（导体表面附近的场强）"
    静电平衡时导体表面外侧附近的场强大小为 $E=\sigma/\varepsilon_0$，方向沿外法向，$\sigma$ 为当地面电荷密度。

??? note "证明"
    **要证**：$E=\sigma/\varepsilon_0$。

    **已知**：内部 $\boldsymbol E=\boldsymbol 0$、表面场强沿法向（定理 4.1）；高斯定理（定理 2.1）。

    **第一步**：作跨越表面的扁圆柱形高斯面，侧面积趋于零；内侧底面 $\boldsymbol E=\boldsymbol 0$、侧面 $\boldsymbol E$ 与法向垂直，通量只剩外侧底面的 $E\Delta S$。

    **第二步**：面内电荷为 $\sigma\Delta S$，由高斯定理 $E\Delta S=\sigma\Delta S/\varepsilon_0$，得 $E=\sigma/\varepsilon_0$。

    **结论**：场强大小为 $\sigma/\varepsilon_0$，方向沿外法向。 $\square$

导体曲率大处电荷更密集、场强更强，尖端可电离空气形成尖端放电；空腔导体内若无电荷，腔内场强为零，这是静电屏蔽。

## 5. 电介质与电容

导体之外，电介质在外场中极化并出现束缚电荷，真空中的高斯定理需要相应修正；把一对导体的储荷能力量化，则得到电容。

!!! abstract "定义 5.1（电极化强度）"
    定义单位体积内分子电偶极矩的矢量和为**电极化强度**（polarization）

    $$\boldsymbol P=\frac{1}{\Delta V}\sum_i\boldsymbol p_i .$$

    介质中出现**极化电荷**（束缚电荷，bound charge），其体密度与面密度分别为

    $$\rho'=-\nabla\cdot\boldsymbol P,\qquad \sigma'=\boldsymbol P\cdot\boldsymbol n,$$

    其中 $\boldsymbol n$ 为介质表面的外法向。各向同性线性介质中 $\boldsymbol P=\chi_e\varepsilon_0\boldsymbol E$，$\chi_e$ 为电极化率，$\varepsilon_r=1+\chi_e$ 为相对电容率，$\varepsilon=\varepsilon_0\varepsilon_r$ 为电容率（permittivity）。

!!! abstract "定理 5.1（介质中的高斯定理）"
    定义**电位移矢量**（electric displacement）$\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P$。对任意闭合曲面 $S$，

    $$\oint_S\boldsymbol D\cdot d\boldsymbol S=q_{\text{自由},\text{内}},$$

    线性介质中 $\boldsymbol D=\varepsilon\boldsymbol E$。微分形式为 $\nabla\cdot\boldsymbol D=\rho_{\text{自由}}$，其中 $\rho_{\text{自由}}$ 为自由电荷体密度。

??? note "证明"
    **要证**：$\oint_S\boldsymbol D\cdot d\boldsymbol S=q_{\text{自由},\text{内}}$。

    **已知**：真空中的高斯定理（定理 2.1）；$\rho'=-\nabla\cdot\boldsymbol P$（定义 5.1）；$\boldsymbol D=\varepsilon_0\boldsymbol E+\boldsymbol P$（定理 5.1）。

    **第一步**：面内总电荷分为自由电荷与极化电荷，$q_{\text{内}}=q_{\text{自由},\text{内}}+q'_{\text{内}}$；由散度定理，$q'_{\text{内}}=\int_V\rho'\,dV=-\oint_S\boldsymbol P\cdot d\boldsymbol S$。

    **第二步**：代入高斯定理并移项，$\oint_S(\varepsilon_0\boldsymbol E+\boldsymbol P)\cdot d\boldsymbol S=q_{\text{自由},\text{内}}$，即得结论。

    **结论**：电位移通量只由自由电荷决定。 $\square$

!!! abstract "定义 5.2（电容）"
    若一对导体带电 $\pm Q$ 时两者电势差为 $U$，定义其**电容**（capacitance）

    $$C=\frac{Q}{U}.$$

    单位为法拉 $\mathrm{F}=\mathrm{C/V}$。线性介质中 $Q$ 与 $U$ 成正比，$C$ 只由几何与介质决定。

    忽略边缘效应的平行板电容器（面积 $S$、间距 $d\ll\sqrt S$、介质 $\varepsilon_r$）有

    $$C=\frac{\varepsilon_0\varepsilon_rS}{d}.$$

    串联时 $\dfrac1C=\sum_i\dfrac1{C_i}$（等电量、电压相加），并联时 $C=\sum_iC_i$（等电压、电量相加）。

## 6. 静电能

静电能也可写成场强的体积分。

!!! abstract "定义 6.1（电容器的储能）"
    充电时电源克服静电力做功，以电势能储存。带电量 $Q$、电压 $U$ 时，储能为

    $$W=\frac{Q^2}{2C}=\frac12CU^2=\frac12QU .$$

??? note "推导"
    **目标**：$W=Q^2/(2C)$。

    **已知**：$U'=Q'/C$（定义 5.2）。

    **第一步**：把电荷从 $0$ 加到 $Q$，每小步 $dQ'$ 需做功 $U'\,dQ'$，积分得 $W=\int_0^Q\dfrac{Q'}{C}\,dQ'=\dfrac{Q^2}{2C}$。

    **结论**：$W=Q^2/(2C)=CU^2/2=QU/2$。 $\square$

!!! abstract "定理 6.1（能量按场分布）"
    对线性各向同性介质中的静电场，总能量可以写成场能密度的体积分：

    $$W=\int_V\frac12\boldsymbol E\cdot\boldsymbol D\,dV=\int_V\frac12\varepsilon_0\varepsilon_rE^2\,dV,\qquad u=\frac12\boldsymbol E\cdot\boldsymbol D=\frac12\varepsilon_0\varepsilon_rE^2 ,$$

    其中 $V$ 为场存在的区域，$u$ 为能量密度。

??? note "证明"
    **要证**：$W=\int_V\frac12\boldsymbol E\cdot\boldsymbol D\,dV$，能量密度 $u=\frac12\boldsymbol E\cdot\boldsymbol D$。

    **已知**：$W=\frac12CU^2$（定义 6.1）；$C$（定义 5.2）与板间匀强场 $U=Ed$；$\boldsymbol E=-\nabla\varphi$（定义 3.1）；$\nabla\cdot\boldsymbol D=\rho_{\text{自由}}$（定理 5.1）。

    **第一步**（平行板核对）：忽略边缘效应，板间场强均匀、板外为零，把 $C$ 与 $U=Ed$ 代入定义 6.1，

    $$W=\frac12\frac{\varepsilon_0\varepsilon_rS}{d}(Ed)^2=\frac12\varepsilon_0\varepsilon_rE^2\,Sd=\int_V\frac12\varepsilon_0\varepsilon_rE^2\,dV .$$

    **第二步**（一般情形）：把自由电荷从无穷远缓慢搬到原位，总功 $W=\frac12\int\rho_{\text{自由}}\varphi\,dV$（每对相互作用计两次，故取一半）；用 $\rho_{\text{自由}}=\nabla\cdot\boldsymbol D$ 与 $\boldsymbol E=-\nabla\varphi$，取包围电荷分布的大闭曲面 $\Sigma$ 并分部积分，

    $$W=\frac12\int_V\varphi\nabla\cdot\boldsymbol D\,dV=\frac12\oint_\Sigma\varphi\boldsymbol D\cdot d\boldsymbol S+\frac12\int_V\boldsymbol D\cdot\boldsymbol E\,dV .$$

    **第三步**（远场极限）：局域分布的 $\varphi\sim1/r$、$D\sim1/r^2$，无穷远处面积分消失，故 $W=\int_V\frac12\boldsymbol E\cdot\boldsymbol D\,dV$。

    **结论**：$u=\frac12\boldsymbol E\cdot\boldsymbol D$，总能量为其体积分。 $\square$

由于 $u\propto E^2$，点电荷模型的自能积分在 $r\to0$ 处发散；真实电荷的空间延展使其有限。

## 例题

!!! example "例 1.1（均匀带电球面的场强与电势）"
    半径为 $R$ 的球面上均匀分布总电荷 $Q$。求球内外的场强与电势（取无穷远为零），并说明场强在球面两侧为何不连续而电势连续。

??? note "解答"
    **第一步**（球外）：取半径 $r>R$ 的同心球面作高斯面。球对称使 $\boldsymbol E$ 沿径向、同球面上大小恒定，$\oint_S\boldsymbol E\cdot d\boldsymbol S=4\pi r^2E$；面内电荷为 $Q$，由定理 2.1，$E=\dfrac{Q}{4\pi\varepsilon_0r^2}$，与点电荷相同。

    **第二步**（球内）：取 $r<R$ 的同心球面，面内无电荷，$4\pi r^2E=0$，故 $E=0$。

    **第三步**（电势）：球外 $\varphi(r)=\int_r^{\infty}\dfrac{Q}{4\pi\varepsilon_0r'^2}dr'=\dfrac{Q}{4\pi\varepsilon_0r}$；球内场强为零，各点电势与球面相等，$\varphi(r)=\dfrac{Q}{4\pi\varepsilon_0R}$（$r\le R$）。

    **第四步**（核对）：$r=R$ 处 $E$ 由 $0$ 跳到 $Q/(4\pi\varepsilon_0R^2)$，跳变量恰为 $\sigma/\varepsilon_0$（定理 4.2）；电势是场强的积分，有限跳变积分为零，故连续。 $\square$

!!! example "例 1.2（球形电容器）"
    两个同心金属球壳，半径 $R_1<R_2$，内球带电 $+Q$、外球带电 $-Q$。求两球之间的场强、电势差、电容与储能。

??? note "解答"
    **第一步**（场强）：取 $R_1<r<R_2$ 的同心球面作高斯面，面内电荷为 $+Q$，由定理 2.1 得 $E=\dfrac{Q}{4\pi\varepsilon_0r^2}$；$r>R_2$ 处面内总电荷为零，$E=0$。

    **第二步**（电势差）：$U=\int_{R_1}^{R_2}E\,dr=\dfrac{Q}{4\pi\varepsilon_0}\Big(\dfrac{1}{R_1}-\dfrac{1}{R_2}\Big)=\dfrac{Q(R_2-R_1)}{4\pi\varepsilon_0R_1R_2}$。

    **第三步**（电容）：$C=\dfrac{Q}{U}=\dfrac{4\pi\varepsilon_0R_1R_2}{R_2-R_1}$；令 $R_2\to\infty$，得孤立球的电容 $C\to4\pi\varepsilon_0R_1$。

    **第四步**（储能并核对）：$W=\dfrac{Q^2}{2C}=\dfrac{Q^2(R_2-R_1)}{8\pi\varepsilon_0R_1R_2}$。另由定理 6.1，$W=\dfrac12\varepsilon_0\int E^2dV=\dfrac{Q^2}{8\pi\varepsilon_0}\int_{R_1}^{R_2}\dfrac{dr}{r^2}$，与上式一致。 $\square$

## 习题

1. 两同轴金属圆柱面半径分别为 $R_1<R_2$、长度 $l\gg R_2$，内柱单位长度带电 $\lambda$。求两柱间的场强与单位长度的电容。

2. 半径为 $R$ 的球体内均匀分布电荷，体密度为 $\rho$。求球内各点的场强与电势（取无穷远电势为零），并说明 $E$ 在 $r=R$ 处为何连续。

3. 平行板电容器极板面积 $S$、间距 $d$，原为真空，电容为 $C_0$。现将一块厚度为 $d/2$、相对电容率为 $\varepsilon_r$ 的介质板平行于极板插入。求插入后的电容。

??? note "习题答案"
    **1.** 取半径 $r$、高 $h$ 的同轴圆柱面作高斯面，侧面积 $2\pi rh$、两底面通量为零，得 $E=\dfrac{\lambda}{2\pi\varepsilon_0r}$（$R_1<r<R_2$）。电势差 $U=\dfrac{\lambda}{2\pi\varepsilon_0}\ln\dfrac{R_2}{R_1}$，故单位长度电容 $\dfrac{C}{l}=\dfrac{\lambda}{U}=\dfrac{2\pi\varepsilon_0}{\ln(R_2/R_1)}$。

    **2.** 球内半径 $r$ 的高斯面内电荷为 $\frac43\pi r^3\rho$，得 $E=\dfrac{\rho r}{3\varepsilon_0}$。球面处电势 $\varphi(R)=\dfrac{\rho R^2}{3\varepsilon_0}$；球内 $\varphi(r)=\varphi(R)+\int_r^RE\,dr'=\dfrac{\rho}{6\varepsilon_0}(3R^2-r^2)$。体电荷没有面电荷层，$E$ 在 $r=R$ 处连续。

    **3.** 插入后相当于两个电容器串联：空气层厚 $d/2$，$C_1=\dfrac{2\varepsilon_0S}{d}=2C_0$；介质层厚 $d/2$，$C_2=\dfrac{2\varepsilon_r\varepsilon_0S}{d}=2\varepsilon_rC_0$。故 $\dfrac1C=\dfrac1{C_1}+\dfrac1{C_2}=\dfrac{1+\varepsilon_r}{2\varepsilon_rC_0}$，$C=\dfrac{2\varepsilon_rC_0}{1+\varepsilon_r}$。

## 相关页面

- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md)：后续主线：电流的磁场。
- [导体、电容与静电场能量](conductors-capacitors-energy.md)：后续专题：导体表面电荷与场能。
- [稳恒电流与电路](steady-current-circuits.md)：后续：由电势到稳恒电流与暂态。
- [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)：后续主线：位移电流与电磁波。
- [数学物理方程与定解问题](../../math/math-physics/pde-modeling.md)：前置数学工具：Poisson 与 Laplace 方程。
- [光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)：跨课程：光作为电磁波。
- [半导体基础与 PN 结](../../electronics/analog/semiconductor.md)：跨课程：PN 结内建电场。

</details>

---

### 22. 光学｜光的干涉

- **页面**：[光的干涉](../docs/physics/optics/interference.md)
- **审阅结论**：**小修**
- **选页理由**：选现象—条件—装置型页，6 节覆盖相干条件、分波前/分振幅、时空相干性、多光束干涉与典型仪器。
- **篇幅**：14,996 → 13,278 字符（重写后为原页的 88.5%）
- **清晰**：每个装置都先给物理图像与输出量，再给公式与条件；例题具体到钠黄光、牛顿环、F-P 标准具。
- **简洁**：14,996 → 13,278 字符（88.5%），删去范西特–泽尼克、相干体积等扩展，核心装置链完整。
- **合理**：符合光学模板；但命题 3.2（时间相干性）给出四个公式却无折叠推导。
- **建议**：
  1. 命题 3.2 后补一行由 $\Delta\nu\approx c\Delta\lambda/\lambda^2$ 得到 $l_c\approx\lambda^2/\Delta\lambda$ 的推导，或明确标注“直接由谱宽定义得到”。
  2. §6 可补一张三行小表比较迈克耳孙、马赫–曾德尔与 F-P 的用途/光程差机制，方便选型。

<details>
<summary>展开重写后的完整页面（242 行，13,278 字符）</summary>

# 光的干涉

两列或多列光波在空间重叠时，若频率相同、光矢量存在平行分量且相位差稳定，叠加后形成稳定的强弱分布，即光的干涉。本页从复振幅叠加出发，建立相干条件与可见度，再讨论分波前、分振幅装置，空间与时间相干性，薄膜与多光束干涉，最后归结到典型干涉仪。干涉与衍射、偏振共用复振幅语言，本页关注装置与可测量。

!!! tip "前置与后续"
    前置：复振幅、光程与半波损失，见[光的电磁理论与叠加](electromagnetic-waves.md)；简谐振动与波的叠加，见[小振动与简正模](../mechanics/oscillations.md)。后续：相干叠加在[光的衍射](diffraction.md)、[偏振与双折射](polarization.md)与[傅里叶变换光学与传递函数](fourier-optics.md)中展开；量子物理导论中的光学概览见[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)。本区入口见[光学](index.md)。

## 1. 相干条件与两波叠加的强度

光场用复振幅 $\tilde E=Ae^{i\varphi}$ 描述；探测器响应时间远大于光周期，记录时间平均光强，取相对单位 $I=\tilde E^*\tilde E=A^2$。两波叠加时，强度中的交叉项能否保留取决于相位差是否稳定；叠加原理见[光的电磁理论与叠加](electromagnetic-waves.md)第 3 节。

!!! abstract "定义 1.1（相干条件）"
    两列光波在同一场点形成稳定干涉图样须满足：(1) 频率相同；(2) 光矢量存在平行分量（振动方向不互相垂直）；(3) 相位差 $\Delta\varphi$ 不随时间变化。满足三条的光称相干光；普通热光源波列短、相位无规，不同光源及同一热光源不同部分之间通常不相干。

!!! abstract "定理 1.1（两波叠加的光强）"
    两列频率相同、振动方向相同的单色光叠加，光强分别为 $I_1,I_2$，相位差为 $\Delta\varphi$，合光强为

    $$I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi .$$

    $\Delta\varphi=2m\pi$ 时 $I_{\max}=(\sqrt{I_1}+\sqrt{I_2})^2$，$\Delta\varphi=(2m+1)\pi$ 时 $I_{\min}=(\sqrt{I_1}-\sqrt{I_2})^2$。

??? note "证明"
    **要证**：合振动的平均强度满足 $I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi$。

    **已知**：$E_i=A_i\cos(\omega t+\varphi_i)$，探测器测得时间平均，且按 $I_i\propto\langle E_i^2\rangle$ 取相对单位。

    **第一步**：$E=E_1+E_2$，$\langle\cos^2(\omega t+\varphi_i)\rangle=1/2$，交叉项 $\langle\cos(\omega t+\varphi_1)\cos(\omega t+\varphi_2)\rangle=\frac12\cos\Delta\varphi$，和频项平均为零。

    **第二步**：按 $I\propto\langle E^2\rangle$ 归一化，交叉项贡献 $2\sqrt{I_1I_2}\cos\Delta\varphi$，其中 $\Delta\varphi=\varphi_2-\varphi_1$。

    **结论**：$\Delta\varphi=2m\pi$ 取极大，$(2m+1)\pi$ 取极小，等强反相时完全相消。$\square$

交叉项决定干涉图样，其幅度与相位差分别由可见度与条纹位置体现。

!!! abstract "定义 1.2（可见度与非相干叠加）"
    两束相干光叠加所成条纹的可见度（衬比度）为 $\gamma=(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$。等强两波 $\gamma=1$；振幅比 $\rho=A_2/A_1$ 时 $\gamma=2\rho/(1+\rho^2)$，仅 $\rho=1$ 达全对比。两光振动方向夹角为 $\theta$ 时交叉项乘 $\cos\theta$，$\theta=90^\circ$ 时正交偏振光不干涉。频率不同或相位差随机变化时交叉项时间平均为零，$I=I_1+I_2$，称非相干叠加。

于是实现干涉的途径是把同一波前或同一束光分成两部分，使它们满足频率、偏振与相位条件后再叠加；按分割方式分为分波前干涉与分振幅干涉。

## 2. 分波前干涉

分波前干涉把同一波前的不同部分分出，作为两个初相位相同的相干次源。杨氏双孔是原型：单孔 $S$ 发出的球面波照到双孔 $S_1,S_2$，两孔成为同相次源并在远处屏上叠加。先求条纹位置与间距，再看光源、缝宽与装置变体带来的限制。

!!! abstract "定理 2.1（杨氏双孔干涉）"
    双孔间距为 $d$，屏距为 $D$，两孔初相位相同，光波长为 $\lambda$；屏上坐标为 $x$ 的点在 $d,x\ll D$ 下有光程差 $\Delta l\approx dx/D$。亮纹、暗纹位置与条纹间距分别为

    $$x_m=m\frac{D\lambda}{d},\qquad x'_m=\left(m+\frac12\right)\frac{D\lambda}{d},\qquad \Delta x=\frac{D\lambda}{d},$$

    $m$ 为整数；两孔等强、每孔光强为 $I_0$ 时 $I=4I_0\cos^2(\pi dx/\lambda D)$。

??? note "证明"
    **要证**：在 $d,x\ll D$ 下 $\Delta l\approx dx/D$，并由此得到条纹位置与间距。

    **已知**：$S_1,S_2$ 同相、间距 $d$；$D\gg d,x$；$\Delta l=r_2-r_1$，$r_1,r_2$ 为两孔到屏上点的距离。

    **第一步**：$r_{2,1}^2=D^2+(x\pm d/2)^2$，$r_2^2-r_1^2=2dx$，$r_1+r_2\approx2D$，故 $\Delta l\approx dx/D$。

    **第二步**：由定理 1.1，亮纹 $\Delta l=m\lambda$，暗纹 $\Delta l=(m+\frac12)\lambda$，得条纹位置与间距 $D\lambda/d$。

    **第三步**：$\Delta\varphi=2\pi\Delta l/\lambda$、$I_1=I_2=I_0$，得 $I=2I_0(1+\cos\Delta\varphi)=4I_0\cos^2(\pi dx/\lambda D)$。

    **结论**：条纹等间距；$d$ 过大时条纹过密而不可分辨。$\square$

白光除中央零级为白色外，各级亮纹因波长不同错开成彩色。缝光源沿平行于双孔连线移动 $\delta s$ 时，零级亮纹反向移动 $\delta x=-(D/l)\delta s$（$l$ 为 $S$ 到双孔屏距离）；插入厚 $e$、折射率 $n$ 的薄片使条纹平移 $N=(n-1)e/\lambda$ 级。

其他分波前装置把等效双源间距代入定理 2.1：菲涅耳双面镜（两镜夹角 $\alpha$、源距 $l$，$d\approx2l\alpha$）；菲涅耳双棱镜（顶角 $\alpha$、源距 $s$，$d\approx2s(n-1)\alpha$）；劳埃德镜（源距镜面 $h$，$d=2h$，反射光有半波损失）；对切透镜（两个相干像点）。

重叠区处处可见条纹，故分波前干涉为非定域干涉。实际双缝有缝宽 $a$，条纹受单缝衍射包络调制（见[光的衍射](diffraction.md)）。

## 3. 光场的空间与时间相干性

空间相干性问扩展光源照明的波前上相距多远的两点仍可作相干次源；时间相干性问同一光源不同时刻发出的光经过延迟后仍能干涉吗。前者由光源大小决定，后者由谱线宽度决定，二者独立。

!!! abstract "命题 3.1（空间相干宽度）"
    宽度为 $b$ 的均匀扩展线光源，在场点距离 $l$ 处横截面上相距 $d$ 的两点保持相干的条件为 $d<d_c$，其中

    $$d_c=\frac{l\lambda}{b}=\frac{\lambda}{\theta_s},\qquad \beta_c=\frac{d_c}{l}=\frac{\lambda}{b},\qquad b\beta_c\approx\lambda,$$

    $\theta_s=b/l$ 为光源张角，$\beta_c$ 为相干孔径角；直径为 $b$ 的圆形光源的相干面积是直径 $1.22\,l\lambda/b$ 的圆。

??? note "推导"
    **目标**：由扩展光源的可见度零点求 $d_c$。

    **已知**：线光源宽 $b$，各元光源强度 $I_0\,dx'$ 且彼此不相干；源到场点距离 $l$，双孔间距 $d$，屏距 $D$ 沿用定理 2.1；源点 $x'$ 产生的光程差为 $(d/l)x'+(d/D)x$。

    **第一步**：对 $x'$ 积分，$I=2I_0b[1+(\sin u/u)\cos(2\pi dx/\lambda D)]$，$u=\pi bd/(\lambda l)$。

    **第二步**：可见度 $\gamma=|\sin u/u|$，首个零点 $u=\pi$，即 $bd/(\lambda l)=1$。

    **第三步**：令使可见度恰为零的孔距为 $d_c$，得 $d_c=l\lambda/b$，$\beta_c=\lambda/b$。

    **结论**：$d<d_c$ 部分相干，$d\approx d_c$ 完全不相干；光源越宽或波长越短，相干区域越窄。$\square$

迈克耳孙测星干涉仪用相距 $d$ 的两面可移动反射镜代替双孔，由 $d_c=\lambda/\theta$（$\theta$ 为恒星角直径，圆形星体取 $1.22\lambda/\theta$）求角直径。

原子波列有限；只有光程差小于相干长度时，分出的两波才来自同一波列。

!!! abstract "命题 3.2（时间相干性）"
    谱线宽度为 $\Delta\lambda$（中心波长 $\lambda$，频率宽度 $\Delta\nu$）的准单色光，其相干时间 $\tau_c$、相干长度 $l_c$、最大可分辨级次 $m_{\max}$ 与最大光程差 $\Delta l_{\max}$ 满足

    $$\tau_c\simeq\frac{1}{\Delta\nu},\qquad l_c=c\tau_c\simeq\frac{\lambda^2}{\Delta\lambda},\qquad m_{\max}\simeq\frac{\lambda}{\Delta\lambda},\qquad \Delta l_{\max}=l_c.$$

时间相干性源于非单色性，空间相干性源于光源大小，二者独立。激光相干性高；普通光源加针孔或滤光片可分别提高空间或时间相干性，但牺牲光强。钠灯线宽约 $0.01\,\mathrm{nm}$ 时 $l_c\approx3.5\,\mathrm{cm}$，激光可窄至 $10^{-6}\,\mathrm{nm}$、相干长度达数百米；白光相干长度仅微米量级，只在零光程差附近显彩色条纹。

## 4. 分振幅干涉：薄膜的等厚与等倾

分振幅干涉把同一束光的振幅分成两部分再叠加：薄膜上下表面的反射光或干涉仪的分束板都属此类。薄膜两界面反射光来自同一入射波列，光程差与相位跃变决定条纹位置；厚度均匀时为等倾条纹，厚度变化时为等厚条纹。

!!! abstract "定理 4.1（薄膜反射光的光程差）"
    折射率为 $n$、厚度为 $t$ 的薄膜中，入射角 $\theta_i$ 对应的折射角为 $\theta_r$，膜外折射率为 $n_1$，上下表面反射光的光程差为

    $$\Delta l=2nt\cos\theta_r+\delta_{\mathrm h}=2t\sqrt{n^2-n_1^2\sin^2\theta_i}+\delta_{\mathrm h},$$

    $\delta_{\mathrm h}$ 为两反射面相位跃变不同带来的附加光程：跃变之差为 $\pi$ 时 $\delta_{\mathrm h}=\lambda/2$，否则为 $0$。薄膜两侧为同种介质时总有 $\delta_{\mathrm h}=\lambda/2$；空气经 MgF$_2$ 镀到玻璃上时两界面跃变相同，$\delta_{\mathrm h}=0$。

??? note "证明"
    **要证**：几何光程差化为 $2nt\cos\theta_r$，附加项来自反射相位跃变。

    **已知**：膜厚 $t$、折射率 $n$、膜外 $n_1$；$n_1\sin\theta_i=n\sin\theta_r$；两反射光在膜外平行。

    **第一步**：膜内往返光程为 $2nt/\cos\theta_r$；两出射光在膜外的路程差为 $2t\tan\theta_r$，沿光线投影为 $2t\tan\theta_r\sin\theta_i$。

    **第二步**：作差并用折射定律得 $\Delta l=2nt/\cos\theta_r-2n_1t\tan\theta_r\sin\theta_i=2nt\cos\theta_r$。

    **第三步**：光疏到光密反射有 $\pi$ 跃变，光密到光疏无跃变；两界面跃变相差 $\pi$ 时附加 $\lambda/2$，否则无附加项。

    **结论**：反射光程差为 $2nt\cos\theta_r+\delta_{\mathrm h}$；透射光不含反射跃变，$\delta_{\mathrm h}=\lambda/2$ 时少 $\lambda/2$，二者条纹互补。$\square$

**等倾干涉**：厚度均匀时 $\Delta l$ 只依赖 $\theta_i$。扩展光源经透镜观察时，条纹是焦面上的一系列同心圆环；亮环满足 $2nt\cos\theta_r+\delta_{\mathrm h}=m\lambda$，中心级次最高、向外递减。与中心级次差 $N$ 的亮环满足 $2nt(1-\cos\theta_r)=N\lambda$，傍轴下其角半径 $\theta_N\approx\sqrt{nN\lambda/t}$（膜在空气中），环间距向外减小，故中心疏、边缘密。透射光观察时亮暗互补。

**等厚干涉**：平行光近垂直入射时 $\Delta l$ 只依赖 $t$。楔形膜（楔角 $\alpha$）产生平行于棱边的直条纹，相邻亮纹厚度差 $\lambda/(2n)$，条纹间距 $\Delta x=\lambda/(2n\alpha)$；白光只在薄膜很薄处显彩色。牛顿环是平凸透镜与平板玻璃间空气膜的等厚条纹：$t=r^2/(2R_c)$，反射光附加 $\lambda/2$，暗环 $r_m=\sqrt{mR_c\lambda}$（$m=0$ 为心暗斑，$m=1,2,\dots$ 为环），亮环 $r_m=\sqrt{(m+\frac12)R_c\lambda}$（$m=0$ 起）；$r_{m+N}^2-r_m^2=NR_c\lambda$ 可测 $R_c$。

增透膜在正入射下取 $t=\lambda/(4n)$，且 $n=\sqrt{n_0n_s}$ 时反射完全消除（$n_0,n_s$ 为膜两侧折射率）；MgF$_2$ 的 $n=1.38$ 略大于 $\sqrt{1.5}\approx1.22$，反射只能降到约 $1.4\%$。

扩展光源下，等倾条纹定域于无穷远，等厚条纹定域于膜面附近。

## 5. 多光束干涉与法布里-珀罗

两光束干涉条纹随相位差缓慢变化；让许多束等幅、等相位差的光叠加，干涉峰会变得非常锐利，即多光束干涉。法布里-珀罗腔由两块平行部分反射面构成，腔内多次反射的透射光在出射面叠加。

!!! abstract "定理 5.1（法布里-珀罗透射强度）"
    两块平行部分反射面构成间距 $t$、腔内折射率 $n$ 的腔，单面光强反射率 $R$，忽略吸收。入射角 $\theta_i$ 对应的腔内折射角为 $\theta_r$，相邻透射光相位差为

    $$\delta=\frac{4\pi nt\cos\theta_r}{\lambda},$$

    透射与反射光强为

    $$I_T=\frac{I_0}{1+F\sin^2(\delta/2)},\qquad I_R=I_0-I_T,\qquad F=\frac{4R}{(1-R)^2},$$

    $I_0$ 为入射光强，$F$ 为精细度系数。

??? note "推导"
    **目标**：对无穷多束透射光相干叠加求 $I_T$。

    **已知**：单面振幅反射系数模 $r$（$R=r^2$）、透射系数 $\tau,\tau'$，无吸收时 $\tau\tau'=1-R$；相邻透射光相位差 $\delta$；入射振幅 $A$，透射振幅依次为 $A\tau\tau'$、$A\tau\tau'r^2e^{i\delta}$、$A\tau\tau'r^4e^{2i\delta},\cdots$。

    **第一步**：等比求和 $\tilde E_T=A\tau\tau'/(1-r^2e^{i\delta})$。

    **第二步**：$I_T=|\tilde E_T|^2=I_0(1-R)^2/[(1-R)^2+4R\sin^2(\delta/2)]$。

    **第三步**：分子分母同除 $(1-R)^2$，令 $F=4R/(1-R)^2$，得 $I_T=I_0/[1+F\sin^2(\delta/2)]$；由能量守恒 $I_R=I_0-I_T$。

    **结论**：$\delta=2m\pi$ 时透射极大；$R$ 越大峰越锐，$R\to1$ 时透射谱趋于极细亮线。$\square$

透射峰相位半高全宽 $\Delta\delta=4/\sqrt F=2(1-R)/\sqrt R$，精细度 $\mathcal F=2\pi/\Delta\delta=\pi\sqrt R/(1-R)$；$R=0.95$ 时 $\mathcal F\approx61$。

正入射时 $\delta=2m\pi$ 给出 $2nt=m\lambda$，$\nu_m=mc/(2nt)$；相邻纵模间隔（自由光谱范围，free spectral range，FSR）为 $\Delta\nu_{\mathrm{FSR}}=c/(2nt)$，对应 $\Delta\lambda_{\mathrm{FSR}}=\lambda^2/(2nt)$。峰的半高宽 $\delta\nu=\Delta\nu_{\mathrm{FSR}}/\mathcal F$，分辨本领 $\lambda/\delta\lambda=m\mathcal F$。标准具用于选模，法布里-珀罗结构也是滤光片与激光腔的原型。

## 6. 典型干涉仪

前几节把装置分为分波前与分振幅两条路线。实际干涉仪把两臂光程差做成可调，并借助补偿与选频用于精密测量。

!!! abstract "定理 6.1（迈克耳孙干涉仪的臂长差与条纹计数）"
    迈克耳孙干涉仪用与光轴成 $45^\circ$ 的分束板把光分成两臂，经反射镜返回后叠加。两臂光程差改变 $\Delta l$ 时移过的条纹数满足

    $$N=\frac{\Delta l}{\lambda},\qquad \Delta l=2\Delta z,$$

    $\Delta z$ 为动镜沿臂的位移。一臂中插入长 $L$、折射率 $n$ 的气室时 $\Delta l=2(n-1)L$；钠黄双线（中心波长 $\lambda$、波长差 $\Delta\lambda$）照明时，相邻两次可见度极小的镜位移为 $\Delta z=\lambda^2/(2\Delta\lambda)$。白光仅在光程差接近零时显彩色，故用补偿板使两路穿过等厚玻璃。

??? note "推导"
    **目标**：证明 $N=\Delta l/\lambda$ 及气室、双线关系。

    **已知**：动镜位移 $\Delta z$ 使往返光程改变 $2\Delta z$；气室单程光程改变 $(n-1)L$；相邻可见度极小时两谱线相位差之差变化 $2\pi$。

    **第一步**：光程差 $\Delta l$ 对应相位变化 $2\pi\Delta l/\lambda$，每 $2\pi$ 移过一条，故 $N=\Delta l/\lambda$；动镜往返给 $\Delta l=2\Delta z$，气室给 $\Delta l=2(n-1)L$。

    **第二步**：两谱线相位差之差为 $2\pi\Delta l\,\Delta\lambda/\lambda^2$，令其等于 $2\pi$ 得 $\Delta l=\lambda^2/\Delta\lambda$，故 $\Delta z=\lambda^2/(2\Delta\lambda)$。

    **结论**：条纹计数给出臂长差、气室折射率与双线波长差；补偿板消除两路玻璃色散差，白光条纹才能在零光程差附近出现。$\square$

两镜严格垂直时看到等倾圆环，稍倾斜时看到等厚直条纹；由定理 6.1 可把条纹计数换算为 $\Delta z$、$(n-1)L$ 或 $\Delta\lambda$。

**马赫-曾德尔干涉仪**用分束板与反射镜构成矩形两臂，两臂各穿过样品一次，输出端口互补，适合相位成像与量子干涉实验。

**傅里叶变换光谱仪**扫描迈克耳孙仪的动镜，探测器信号为

$$I(\Delta l)=\int_0^\infty S(\nu)[1+\cos(2\pi\nu\Delta l/c)]\,d\nu ,$$

$S(\nu)$ 为光源光谱。去掉常数项后，随 $\Delta l$ 变化的部分是 $S(\nu)$ 的傅里叶余弦变换，逆变换即恢复光谱；分辨率 $\delta\nu\sim c/(2\Delta l_{\max})$，广泛用于红外光谱。

**干涉滤光片**镀法布里-珀罗型多层膜，只透射满足 $2nt=m\lambda$ 的窄带光。迈克耳孙结构也是引力波探测器的原型。

## 例题

!!! example "例 2.1（双孔条纹与扩展光源，综合）"
    双孔间距 $d=0.50\,\mathrm{mm}$，屏距 $D=1.0\,\mathrm{m}$，用 $\lambda=589.3\,\mathrm{nm}$ 的钠黄光照明。求条纹间距与第三级亮纹位置；线光源宽 $b=0.30\,\mathrm{mm}$、距双孔 $l=0.50\,\mathrm{m}$ 时条纹是否可见、可见度多大？

??? note "解答"
    由定理 2.1，$\Delta x=D\lambda/d=1.0\times589.3\times10^{-9}/(0.50\times10^{-3})=1.18\,\mathrm{mm}$，$x_3=3\Delta x=3.54\,\mathrm{mm}$。由命题 3.1，临界宽度 $b_c=l\lambda/d=0.589\,\mathrm{mm}>b$，故仍可见；$u=\pi bd/(\lambda l)\approx1.60$，$\gamma=|\sin1.60/1.60|\approx0.625$。

!!! example "例 4.1（牛顿环与增透膜）"
    平凸透镜曲率半径 $R_c=2.0\,\mathrm{m}$，凸面与平板玻璃接触，空气膜用 $\lambda=589.3\,\mathrm{nm}$ 垂直照明。求第 5 个暗环（$m=5$，不含中心暗斑）与第 3 个亮环的半径；中心为何暗？在 $n_0=1.50$ 玻璃上镀 $n=1.38$ 的 MgF$_2$ 膜，使 $\lambda'=550\,\mathrm{nm}$ 反射最弱的最小膜厚是多少？

??? note "解答"
    中心 $t=0$，反射光附加 $\lambda/2$，故中心为暗斑。暗环 $r_m=\sqrt{mR_c\lambda}$，$r_5=\sqrt{5\times2.0\times589.3\times10^{-9}}=2.43\,\mathrm{mm}$；亮环 $r_m=\sqrt{(m+\frac12)R_c\lambda}$，第 3 个亮环取 $m=2$，$r=\sqrt{2.5\times2.0\times589.3\times10^{-9}}=1.72\,\mathrm{mm}$。MgF$_2$ 膜两界面反射的 $\pi$ 跃变相同，相对附加光程为零，反射最弱要求 $2nt=\lambda'/2$，$t_{\min}=\lambda'/(4n)=550/(4\times1.38)\,\mathrm{nm}\approx99.6\,\mathrm{nm}$。

!!! example "例 5.1（法布里-珀罗标准具）"
    空气隙长 $t=5.0\,\mathrm{mm}$ 的法布里-珀罗标准具，单面反射率 $R=0.95$，用 $\lambda=589.3\,\mathrm{nm}$ 光正入射。求精细度系数 $F$、精细度 $\mathcal F$、自由光谱范围、透射峰宽与分辨本领。

??? note "解答"
    $F=4R/(1-R)^2=4\times0.95/0.05^2=1520$，$\mathcal F=\pi\sqrt R/(1-R)\approx61$。自由光谱范围 $\Delta\nu_{\mathrm{FSR}}=c/(2t)=3.0\times10^8/0.010=3.0\times10^{10}\,\mathrm{Hz}=30\,\mathrm{GHz}$，$\Delta\lambda_{\mathrm{FSR}}=\lambda^2/(2t)=3.47\times10^{-11}\,\mathrm{m}=0.0347\,\mathrm{nm}$。峰宽 $\delta\lambda=\Delta\lambda_{\mathrm{FSR}}/\mathcal F\approx5.7\times10^{-4}\,\mathrm{nm}$；级次 $m=2t/\lambda\approx1.70\times10^4$，分辨本领 $\lambda/\delta\lambda\approx1.04\times10^6$。

## 习题

1. 双缝间距 $d=0.40\,\mathrm{mm}$，屏距 $D=1.5\,\mathrm{m}$，$\lambda=500\,\mathrm{nm}$；线光源宽 $b=0.20\,\mathrm{mm}$，距双缝 $l=0.30\,\mathrm{m}$。求条纹间距、光源临界宽度及可见度，判断将 $d$ 增至 $1.0\,\mathrm{mm}$ 后条纹是否仍便于观察，并在 $|x|\le5\,\mathrm{mm}$ 内检验 $d,x\ll D$ 的傍轴条件。
2. 玻璃楔（$n=1.50$）的楔角 $\alpha=1.0\times10^{-4}\,\mathrm{rad}$，$\lambda=600\,\mathrm{nm}$ 垂直照明，求表面条纹间距与 $2.0\,\mathrm{cm}$ 长度内的条纹数；若改用白光，说明为什么只在楔的薄端看到彩色条纹。
3. 迈克耳孙干涉仪用钠黄双线照明，移动一臂时在相继两次可见度极小之间移过 982 条条纹，平均波长 $589.3\,\mathrm{nm}$。求反射镜移动距离与两谱线波长差，并说明可见度周期性起伏的来源。

??? note "习题答案"
    **1.** $\Delta x=D\lambda/d=1.5\times500\times10^{-9}/(0.40\times10^{-3})=1.88\,\mathrm{mm}$；临界宽度 $b_c=l\lambda/d=0.30\times500\times10^{-9}/(0.40\times10^{-3})=0.375\,\mathrm{mm}$；$u=\pi bd/(\lambda l)\approx1.68$，$\gamma=|\sin1.68/1.68|\approx0.59$。若 $d=1.0\,\mathrm{mm}$，$\Delta x=0.75\,\mathrm{mm}$、$\gamma\approx0.21$，对比度下降但仍可见。在 $|x|\le5\,\mathrm{mm}$ 内 $|x|/D\le3.3\times10^{-3}$、$d/D=2.7\times10^{-4}$，傍轴条件成立。

    **2.** $\Delta x=\lambda/(2n\alpha)=600\times10^{-9}/(2\times1.50\times1.0\times10^{-4})=2.0\,\mathrm{mm}$；$N=(20\,\mathrm{mm})/(2.0\,\mathrm{mm})=10$。白光各级条纹错开，膜厚增大时可见度下降，故只在薄端看到彩色条纹。

    **3.** $\Delta z=N\lambda/2=982\times589.3\times10^{-9}/2=2.89\times10^{-4}\,\mathrm{m}=0.289\,\mathrm{mm}$；$\Delta\lambda=\lambda^2/(2\Delta z)\approx0.60\,\mathrm{nm}$（也等于 $\lambda/N$）。两套条纹随 $\Delta l$ 相对错开，相邻可见度极小时相位差之差变化 $2\pi$，故可见度周期变化。

## 相关页面

- 本区目录：[光学](index.md)。
- 前置与基础：[光的电磁理论与叠加](electromagnetic-waves.md)、[小振动与简正模](../mechanics/oscillations.md)。
- 后续：[光的衍射](diffraction.md)、[偏振与双折射](polarization.md)、[傅里叶变换光学与传递函数](fourier-optics.md)、[激光与光的量子性](lasers-quantum-light.md)。
- 其他视角：[光的特性：几何光学、干涉、衍射与偏振](../quantum/light.md)、[原子物理](../quantum/atomic-physics.md)。
- 数学工具：[积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)。

</details>

---

### 23. 原子与近代物理｜单电子原子与光谱

- **页面**：[单电子原子与光谱](../docs/physics/modern/one-electron-atoms.md)
- **审阅结论**：**小修**
- **选页理由**：选规律—模型—能级推导页，6 节覆盖氢光谱、玻尔模型、类氢/同位素、能级图、量子亏损与特殊单电子体系。
- **篇幅**：12,404 → 11,144 字符（重写后为原页的 89.8%）
- **清晰**：从实验谱线到玻尔模型再到碱金属量子亏损的因果链清楚，数值与单位规范。
- **简洁**：12,404 → 11,144 字符（89.8%），删去 Na 线系逐条表后更简洁，3 例 3 题。
- **合理**：符合近代物理模板；但命题 1.2、3.2、4.1、6.1 四个编号命题没有折叠推导，编号结论与证明/推导的配对不完整。
- **建议**：
  1. 至少给命题 3.2（类氢标度律）与 4.1（轨道/能级间隔）补 2–3 行代入推导；命题 1.2（五个线系）与 6.1（里德伯态标度）可在标题中注明“由里德伯公式直接读出/经验规律”，或降为不编号总结。
  2. Na 线系改为概述后，例 7.3 仍需钠线数据；建议在例中给出来源或用正文中的量子亏损公式直接算，避免题目数据悬空。

<details>
<summary>展开重写后的完整页面（210 行，11,144 字符）</summary>

# 单电子原子与光谱

氢原子可见光区的巴耳末线系满足里德伯公式，谱线位置只由两个正整数决定，这是能级量子化最直接的经验证据。本页由此推导玻尔模型的轨道、速度与能级，再推广到类氢离子、同位素、里德伯态与奇特原子，并用原子实与量子亏损处理碱金属光谱。

!!! tip "前置与后续"
    前置：[原子模型的发展](atomic-models.md)（玻尔假设）、[量子论的起源：黑体辐射、光电效应与原子模型](../quantum/origins.md)（旧量子论）、[氢原子与角动量](../quantum/hydrogen.md)（角动量量子化）。
    后续：[电子自旋与原子能级的精细结构](fine-structure.md)（双线结构）、[自旋与泡利矩阵](../quantum/spin.md)（自旋与选择定则）、[交换对称性与多电子原子](../quantum/many-electron.md)（原子实与屏蔽）。

## 1. 氢原子光谱与线系规律

氢原子在放电管中发出分立的线状光谱，可见光区最亮的是巴耳末系。把谱线位置换算成波数后，整条光谱可用两个正整数与一个常数完全刻画。

!!! abstract "定义 1.1（波数、光谱项与线系限）"
    波数定义为 $\tilde\nu=1/\lambda=\nu/c$（$\nu$ 为频率）。氢原子光谱的经验规律可写成里德伯公式

    $$\tilde\nu=T(m)-T(n),\qquad T(n)=\frac{R}{n^2},$$

    其中 $m,n$ 为正整数且 $n>m$，$T(n)$ 称为光谱项，$R$ 为该体系的里德伯常数（氢为 $R_{\mathrm H}=1.0967758\times10^7\ \mathrm{m^{-1}}$，无限重核为 $R_\infty=1.0973732\times10^7\ \mathrm{m^{-1}}$）。固定 $m$、令 $n=m+1,m+2,\dots$ 得到一条谱线系；$n\to\infty$ 时 $\tilde\nu\to T(m)=R/m^2$，对应波长 $\lambda_\infty=m^2/R$ 称为线系限。

!!! abstract "命题 1.2（氢原子的五个线系）"
    五个观测线系的波长（真空值）为：

    - 赖曼系 $m=1$：紫外区，第一条 $2\to1$ 为 $121.6\ \mathrm{nm}$，系限 $91.2\ \mathrm{nm}$；
    - 巴耳末系 $m=2$：可见光区，$\mathrm{H}_\alpha$（$3\to2$）为 $656.5\ \mathrm{nm}$，系限 $364.7\ \mathrm{nm}$；
    - 帕邢系 $m=3$：红外区，第一条 $4\to3$ 为 $1875.6\ \mathrm{nm}$，系限 $820.6\ \mathrm{nm}$；
    - 布喇开系 $m=4$：红外区，第一条 $5\to4$ 为 $4052\ \mathrm{nm}$，系限 $1459\ \mathrm{nm}$；
    - 普丰德系 $m=5$：红外区，第一条 $6\to5$ 为 $7460\ \mathrm{nm}$，系限 $2279\ \mathrm{nm}$。

## 2. 玻尔模型：轨道、速度与能级

经典电动力学预言加速的电子会不断辐射而落入原子核，原子不可能稳定。玻尔模型用定态与频率条件替换这一困难，并加入角动量量子化，把光谱项与定态能量对应起来。

!!! abstract "定义 2.1（定态与跃迁假设）"
    玻尔模型包含三条假设：

    1. 定态假设：电子只能在一组分立的稳定轨道上运动，每个定态具有确定能量 $E_n$，处于定态时不辐射；
    2. 频率条件：从定态 $n$ 跃迁到 $m$ 时吸收或发射光子，$h\nu=E_n-E_m$；
    3. 角动量量子化：$L=\mu vr=n\hbar$，$n=1,2,3,\dots$，$\mu$ 为电子与核的约化质量。

!!! abstract "定理 2.2（玻尔轨道、速度与能级）"
    在非相对论圆轨道近似下，电子在电荷 $+Ze$、质量 $M$ 的核库仑场中运动并满足 $L=n\hbar$，则

    $$r_n=\frac{m_{\mathrm e}}{\mu}\frac{n^2}{Z}a_0,\qquad v_n=\frac{Z\alpha c}{n},\qquad E_n=-\frac{\mu}{m_{\mathrm e}}\frac{Z^2}{n^2}Ry,$$

    其中 $a_0=4\pi\varepsilon_0\hbar^2/(m_{\mathrm e}e^2)=0.0529\ \mathrm{nm}$，$\alpha=e^2/(4\pi\varepsilon_0\hbar c)\approx1/137$，$Ry=\tfrac12m_{\mathrm e}c^2\alpha^2=13.6\ \mathrm{eV}$。

??? note "推导"
    **要证**：在库仑圆轨道与 $L=n\hbar$ 条件下，$r_n,v_n,E_n$ 具有上述形式。

    **已知**：(1) 向心力由库仑力提供，$\mu v^2/r=Ze^2/(4\pi\varepsilon_0r^2)$；(2) $\mu vr=n\hbar$；(3) 总能量 $E=\tfrac12\mu v^2-Ze^2/(4\pi\varepsilon_0r)$。

    **第一步**（求半径）：由 (2) 得 $v=n\hbar/(\mu r)$，代入 (1) 得 $r_n=4\pi\varepsilon_0\hbar^2n^2/(\mu Ze^2)=(m_{\mathrm e}/\mu)(n^2/Z)a_0$。

    **第二步**（求速度）：把 $r_n$ 代回 (2)，得 $v_n=n\hbar/(\mu r_n)=Ze^2/(4\pi\varepsilon_0\hbar n)=Z\alpha c/n$。

    **第三步**（求能量）：由 (1) 有 $\tfrac12\mu v^2=Ze^2/(8\pi\varepsilon_0r)$，故 $E_n=-Ze^2/(8\pi\varepsilon_0r_n)=-\mu Z^2e^4/[2(4\pi\varepsilon_0)^2\hbar^2n^2]=-(\mu/m_{\mathrm e})(Z^2/n^2)Ry$。

    **结论**：$r_n\propto n^2/Z$、$v_n\propto Z/n$、$E_n\propto Z^2/n^2$，基态 $E_1=-Ry=-13.6\ \mathrm{eV}$。 $\square$

!!! abstract "定理 2.3（里德伯公式与里德伯常数）"
    由 $n$ 跃迁到 $m<n$ 的辐射波数为

    $$\tilde\nu=\frac{E_n-E_m}{hc}=R_AZ^2\left(\frac{1}{m^2}-\frac{1}{n^2}\right),\qquad R_A=\frac{R_\infty}{1+m_{\mathrm e}/M},$$

    其中 $R_\infty=m_{\mathrm e}e^4/[(4\pi\varepsilon_0)^2 4\pi\hbar^3c]=m_{\mathrm e}c\alpha^2/(2h)$，$M$ 为原子核质量。

??? note "推导"
    **要证**：谱线波数满足里德伯公式，且常数为 $R_A=R_\infty/(1+m_{\mathrm e}/M)$。

    **已知**：(1) 定理 2.2 的能级 $E_n=-(\mu/m_{\mathrm e})Z^2Ry/n^2$；(2) 约化质量 $\mu=m_{\mathrm e}M/(m_{\mathrm e}+M)$；(3) 光子能量 $h\nu=hc\tilde\nu=E_n-E_m$。

    **第一步**（代入能级）：$hc\tilde\nu=(\mu/m_{\mathrm e})Z^2Ry(1/m^2-1/n^2)$，两端除以 $hc$ 并利用 $Ry/(hc)=R_\infty$，得 $\tilde\nu=(\mu/m_{\mathrm e})Z^2R_\infty(1/m^2-1/n^2)$。

    **第二步**（整理约化质量）：$\mu/m_{\mathrm e}=M/(m_{\mathrm e}+M)=1/(1+m_{\mathrm e}/M)$，代入即得 $R_A=R_\infty/(1+m_{\mathrm e}/M)$。

    **结论**：里德伯常数由 $m_{\mathrm e},e,\hbar,c$ 决定；核质量有限时乘以 $(1+m_{\mathrm e}/M)^{-1}$。 $\square$

## 3. 类氢离子、约化质量与同位素位移

改变核电荷或核质量时，光谱按简单标度律移动；$\mathrm{He}^+$ 的皮克林线系与氢巴耳末系近似重合即源于此。两体问题需分离核与电子的运动，只保留相对坐标。

!!! abstract "定义 3.1（类氢体系与约化质量）"
    一个电荷为 $+Ze$、质量为 $M$ 的核与一个质量为 $m$、电荷为 $-e$ 的粒子在库仑力下束缚，称为类氢体系。两体相对运动的约化质量为

    $$\mu=\frac{mM}{m+M},\qquad \frac{1}{\mu}=\frac{1}{m}+\frac{1}{M}.$$

!!! abstract "命题 3.2（类氢标度律与同位素位移）"
    对类氢体系，$r_n\propto n^2/(Z\mu)$，$E_n\propto\mu Z^2/n^2$，波数 $\tilde\nu\propto\mu Z^2(1/m^2-1/n^2)$。同一元素两种同位素（核质量 $M_1<M_2$，相应的里德伯常数 $R_1<R_2$）的同一谱线，其波长相对差满足

    $$\frac{\lambda_1-\lambda_2}{\lambda_1}\simeq\frac{R_2-R_1}{R_1}\simeq m_{\mathrm e}\left(\frac{1}{M_1}-\frac{1}{M_2}\right).$$

氢与氘的 $\mathrm H_\alpha$ 真空波长差约 $0.179\ \mathrm{nm}$；$\mathrm{He}^+$ 的 $6\to4$ 线与它仅差约 $0.27\ \mathrm{nm}$，源于 $R_{\mathrm{He}^+}\neq R_{\mathrm H}$。

## 4. 轨道图、能级图与跃迁

能级图把定态画成水平线，是分析光谱的主要工具；轨道图（半径 $r_n=n^2a_0/Z$ 的同心圆）直观但轨道概念并不严格。取无限远静止电子为能量零点，束缚态能量均为负。

!!! abstract "命题 4.1（轨道间隔、能级间隔与连续谱）"
    相邻轨道半径之差为 $r_{n+1}-r_n=(2n+1)a_0/Z$，向外迅速增大。相邻能级间隔为

    $$\Delta E_{n+1,n}=Z^2Ry\left(\frac{1}{n^2}-\frac{1}{(n+1)^2}\right)=Z^2Ry\frac{2n+1}{n^2(n+1)^2}\simeq\frac{2Z^2Ry}{n^3}.$$

    能级向 $E=0$ 密集并在此处与连续谱衔接；基态电离能 $I=|E_1|=13.6Z^2\ \mathrm{eV}$。

氢的能级为 $E_1=-13.6\ \mathrm{eV}$、$E_2=-3.4\ \mathrm{eV}$、$E_3=-1.51\ \mathrm{eV}$，第一激发能 $10.2\ \mathrm{eV}$。发射光谱来自激发态向低能级的跃迁并因级联出现多个线系；吸收光谱通常从基态出发，冷氢原子只见赖曼系。连续区（$E>0$）的电子复合到束缚态 $n$ 时发出能量 $E+|E_n|$ 的连续谱；反之，$h\nu>|E_n|$ 时发生光电离。

电偶极跃迁的选择定则为 $\Delta l=\pm1$、$\Delta m_l=0,\pm1$（$l$ 为轨道角量子数，$m_l$ 为轨道磁量子数）；玻尔模型的能级只依赖 $n$，无法解释碱金属中 $l$ 简并的解除与双线结构，这需要原子实与自旋。

## 5. 碱金属原子：穿透、屏蔽与量子亏损

碱金属原子有一个 $ns$ 价电子、其余壳层全满。价电子可近似看成在原子实的球对称势中运动的单电子，但能级同时依赖 $n$ 与 $l$；以下忽略核质量修正（$m_{\mathrm e}/M\sim10^{-5}$），记 $R=R_\infty$。

!!! abstract "定义 5.1（原子实与量子亏损）"
    碱金属的内层满壳层与原子核合称原子实，其总轨道角动量、总自旋均为零，对价电子只提供球对称的有效势；价电子出现在核附近、部分穿过内层电子壳层的现象称为穿透。把价电子能级写作

    $$E_{nl}=-\frac{hcR}{(n-\Delta_{nl})^2},$$

    $\Delta_{nl}$ 称为量子亏损，$n^*=n-\Delta_{nl}$ 称为有效主量子数。

!!! abstract "定理 5.2（穿透效应与量子亏损）"
    若价电子感受到平均有效核电荷 $Z^*_{nl}>1$（忽略核质量修正），则

    $$E_{nl}=-\frac{m_{\mathrm e}c^2\alpha^2}{2}\frac{Z_{nl}^{*2}}{n^2}=-\frac{hcR}{(n-\Delta_{nl})^2},\qquad \Delta_{nl}=n\left(1-\frac{1}{Z_{nl}^*}\right)>0.$$

    电子出现在核附近的概率随 $l$ 增大而减小，故 $Z^*_{ns}>Z^*_{np}>Z^*_{nd}>\dots$，对应 $\Delta_{ns}>\Delta_{np}>\Delta_{nd}>\dots$。

??? note "推导"
    **要证**：在有效核电荷 $Z^*_{nl}>1$ 下，能级可写为量子亏损形式且 $\Delta_{nl}>0$。

    **已知**：(1) 近核概率越大，有效核电荷越大，$Z^*_{ns}>Z^*_{np}>Z^*_{nd}>\cdots>1$；(2) 类氢能级 $E_{nl}=-\tfrac12m_{\mathrm e}c^2\alpha^2Z_{nl}^{*2}/n^2$ 且 $hcR=\tfrac12m_{\mathrm e}c^2\alpha^2$。

    **第一步**（改写能级）：令 $n^*=n/Z^*_{nl}$，则 (2) 化为 $E_{nl}=-\tfrac12m_{\mathrm e}c^2\alpha^2/n^{*2}=-hcR/n^{*2}$。

    **第二步**（引入亏损）：由 (1) 知 $Z^*_{nl}>1$，故 $n^*<n$；令 $\Delta_{nl}=n-n^*=n(1-1/Z^*_{nl})$，代入第一步即得 $E_{nl}=-hcR/(n-\Delta_{nl})^2$。

    **结论**：$l$ 越小，$Z^*$ 越大、$n^*$ 越小、$\Delta_{nl}$ 越大，能级下移越显著；同一 $n$ 的 $l$ 简并因此解除。 $\square$

钠原子基态 $\Delta_{3s}=1.373$，$n^*=1.627$，$3s$ 结合能为 $5.14\ \mathrm{eV}$，远大于氢 $n=3$ 的 $1.51\ \mathrm{eV}$。下表显示 $\Delta_{nl}$ 主要由 $l$ 决定（随 $n$ 变化很弱），故记作 $\Delta_l$：

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $\Delta_{ns}$ | 1.373 | 1.358 | 1.354 | 1.352 | 1.351 | 1.351 |
| $\Delta_{np}$ | 0.883 | 0.867 | 0.862 | 0.860 | 0.859 | 0.858 |
| $\Delta_{nd}$ | 0.0110 | 0.0134 | 0.0145 | 0.0156 | 0.0161 | 0.0155 |
| $\Delta_{nf}$ | — | 0.0019 | 0.0026 | 0.0029 | 0.0036 | 0.0043 |

以 $3s$、$3p$、$3d$ 为低能级（上态主量子数为 $n$），主线系为 $np\to3s$（$n\ge3$）、锐线系为 $ns\to3p$（$n\ge4$）、漫线系为 $nd\to3p$（$n\ge3$）、基线系为 $nf\to3d$（$n\ge4$），波数由 $E_{nl}$ 公式作差得到。

除 $s$ 能级外，$l\ge1$ 的能级在自旋–轨道耦合下分裂为总角动量量子数 $j=l\pm1/2$ 的两层：主线系、锐线系呈双线，漫线系、基线系呈三线；Na 黄色双线 $589.0/589.6\ \mathrm{nm}$ 即主线系第一条。定量公式见[自旋与泡利矩阵](../quantum/spin.md)与[原子物理](../quantum/atomic-physics.md)。

## 6. 特殊单电子体系

库仑束缚的两体体系都沿用量子化条件，只需把质量换为约化质量、核电荷换为 $Z$；由此得到里德伯原子、奇特原子与粒子素三类极端体系。

!!! abstract "命题 6.1（里德伯态的标度关系）"
    主量子数 $n\gg1$ 的里德伯态满足 $r_n\propto n^2$、束缚能 $I_n\propto n^{-2}$、相邻能级间隔 $\Delta E\propto n^{-3}$；其寿命长、极化率大，易被外场和碰撞电离。

对 $n=100$ 的氢原子里德伯态，$r\approx0.53\ \mu\mathrm m$，$I\approx1.36\ \mathrm{meV}$，$\Delta E\approx27\ \mu\mathrm{eV}$；室温热碰撞（$k_BT\approx25\ \mathrm{meV}$）即可使其电离，故需在高真空中研究。

把价电子换成带负电的 $\mu^-$、$\pi^-$、$K^-$ 或反质子 $\bar p$，就得到奇特原子：仍用类氢公式，但以 $\mu=mM/(m+M)$ 取代 $m_{\mathrm e}$，即 $E_n=-(\mu/m_{\mathrm e})Z^2Ry/n^2$、$r_n=(m_{\mathrm e}/\mu)(n^2/Z)a_0$。氢 $\mu$ 原子（$\mu\approx186m_{\mathrm e}$）的基态电离能为 $2.53\ \mathrm{keV}$、半径为 $2.84\times10^{-13}\ \mathrm m$；对 $Z=50$ 的重核半径缩至 $5\times10^{-15}\ \mathrm m$ 量级，接近核半径，可用作探测核电荷分布与核磁矩的探针。

若把原子核换成 $\mu^+$、$\pi^+$ 或正电子，则得到粒子素：$\mu^+e^-$ 为 $\mu$ 子素（约化质量约 $0.995m_{\mathrm e}$，寿命约 $2.2\ \mu\mathrm s$），$\pi^+e^-$ 为 $\pi$ 介子素；$e^+e^-$ 为电子偶素，约化质量 $\mu=m_{\mathrm e}/2$，故基态结合能 $6.8\ \mathrm{eV}$、玻尔半径 $2a_0=0.106\ \mathrm{nm}$。由正电子与反质子组成的反氢原子 $\bar pe^+$ 能级与氢相同，已观测其 $1S\to2S$ 跃迁，可检验 CPT 对称性。

## 例题

!!! example "例 7.1（氢光谱线的波长与波段）"
    取 $R_{\mathrm H}=1.0967758\times10^7\ \mathrm{m^{-1}}$，求氢原子赖曼系第一条、巴耳末系第一条以及布喇开系系限的真空波长，并指出各属哪个波段。

??? note "解答"
    赖曼系第一条为 $2\to1$：$1/\lambda=R_{\mathrm H}(1-1/4)=0.75R_{\mathrm H}$，得 $\lambda=121.6\ \mathrm{nm}$，属紫外区。

    巴耳末系第一条为 $3\to2$：$1/\lambda=R_{\mathrm H}(1/4-1/9)=5R_{\mathrm H}/36$，得 $\lambda=656.5\ \mathrm{nm}$，属可见光区，即 $\mathrm{H}_\alpha$。

    布喇开系系限：$\lambda_\infty=16/R_{\mathrm H}=1459\ \mathrm{nm}$，属红外区。

!!! example "例 7.2（氦离子的里德伯常数与皮克林线）"
    取 $R_\infty=1.0973732\times10^7\ \mathrm{m^{-1}}$ 与 $m_{\mathrm e}/m_{\mathrm p}=1/1836$，求 $\mathrm{He}^+$ 的里德伯常数及其 $6\to4$ 跃迁的真空波长，并解释该线与氢 $3\to2$ 线为何如此接近。

??? note "解答"
    $\mathrm{He}^+$ 的核质量为 $M\approx4m_{\mathrm p}$，故 $R_{\mathrm{He}^+}=R_\infty/[1+m_{\mathrm e}/(4m_{\mathrm p})]\approx1.0972238\times10^7\ \mathrm{m^{-1}}$。

    对 $Z=2$ 的 $6\to4$ 跃迁，$1/\lambda=4R_{\mathrm{He}^+}(1/16-1/36)=(5/36)R_{\mathrm{He}^+}$，得 $\lambda\approx656.2\ \mathrm{nm}$。

    两跃迁的系数均为 $5/36$，差别只剩 $R_{\mathrm{He}^+}$ 与 $R_{\mathrm H}$ 的微小不同，故两线几乎重合。

!!! example "例 7.3（用量子亏损估算钠黄线）"
    钠原子 $3s$ 与 $3p$ 的量子亏损分别为 $\Delta_s=1.373$、$\Delta_p=0.883$。取 $R_\infty=1.0973732\times10^7\ \mathrm{m^{-1}}$，估算 $3p\to3s$ 的真空波长，并与观测的 $589.0\ \mathrm{nm}$、$589.6\ \mathrm{nm}$ 双线比较。

??? note "解答"
    $1/\lambda=R_\infty[(3-1.373)^{-2}-(3-0.883)^{-2}]=R_\infty(0.3778-0.2231)=1.697\times10^6\ \mathrm{m^{-1}}$，故 $\lambda\approx589.3\ \mathrm{nm}$，与观测到的 $589.0\ \mathrm{nm}$、$589.6\ \mathrm{nm}$ 双线平均值一致。

## 习题

1. 氢原子 $n=6\to5$ 的谱线属于哪个线系？求其真空波长与该线系的系限波长。
2. 某类氢离子的赖曼系第一条线真空波长为 $30.4\ \mathrm{nm}$。求核电荷数 $Z$、该离子种类及其基态电离能。
3. 钠原子锐线系第一条为 $4s\to3p$。取 $\Delta_s(n=4)=1.358$、$\Delta_p(n=3)=0.883$，求其真空波长。

??? note "习题答案"
    **1.** 属普丰德系；$1/\lambda=R_{\mathrm H}(1/25-1/36)=11R_{\mathrm H}/900$，得 $\lambda\approx7459.9\ \mathrm{nm}$；系限 $\lambda_\infty=25/R_{\mathrm H}\approx2279.4\ \mathrm{nm}$。

    **2.** $1/\lambda=Z^2R_\infty(1-1/4)$，故 $Z^2=(1/30.4\ \mathrm{nm})/(0.75R_\infty)\approx4.00$，得 $Z=2$，即 $\mathrm{He}^+$；基态电离能 $=13.6\times4\ \mathrm{eV}=54.4\ \mathrm{eV}$。

    **3.** $1/\lambda=R_\infty[(3-0.883)^{-2}-(4-1.358)^{-2}]=R_\infty(0.2231-0.1433)=0.0799R_\infty$，得 $\lambda\approx1141\ \mathrm{nm}$，属红外区。

## 相关页面

- 先修：[量子论的起源：黑体辐射、光电效应与原子模型](../quantum/origins.md)、[氢原子与角动量](../quantum/hydrogen.md)。
- 后续：[自旋与泡利矩阵](../quantum/spin.md)、[交换对称性与多电子原子](../quantum/many-electron.md)、[定态微扰与散射](../qm/perturbation-scattering.md)。
- 相关：[原子物理](../quantum/atomic-physics.md)。
- 本区：[原子模型的发展](atomic-models.md)、[电子自旋与原子能级的精细结构](fine-structure.md)、[Zeeman 效应与 Stark 效应](zeeman-stark.md)。

</details>

---

### 24. 量子物理｜物理量的测量与算符

- **页面**：[物理量的测量与算符](../docs/physics/quantum/measurement.md)
- **审阅结论**：**通过**
- **选页理由**：选算符与测量形式体系页，5 节覆盖算符/本征方程、期望与不确定度、对易关系、测量假设、守恒量。
- **篇幅**：10,651 → 9,546 字符（重写后为原页的 89.6%）
- **清晰**：从“可观测量为何用厄密算符”到测量假设与守恒量的逻辑顺，例题覆盖势阱不确定度、叠加态测量、对易子与宇称。
- **简洁**：10,651 → 9,546 字符（89.6%），删去重复动机与部分延伸，4 例 4 题仍完整。
- **合理**：符合量子物理模板；误差在于命题 5.1（常见守恒量）没有证明或说明，更像一张结论清单。
- **建议**：
  1. 把命题 5.1 改成表格/正文列表（不作为编号命题），或在 $[H,A]=0$ 处补一行验证（如动量与自由哈密顿量对易）。
  2. 芝诺效应目前只剩一句结论；若删去定量推导，建议加链接或明确“只作名词介绍”。

<details>
<summary>展开重写后的完整页面（214 行，9,546 字符）</summary>

# 物理量的测量与算符

量子力学用波函数描述状态，用算符描述可观测量。本页回答：可观测量为何用厄密算符表示、测量结果与期望值如何由本征展开给出、哪些物理量随时间守恒。测量假设与对易关系是量子力学区别于经典力学的核心。

!!! tip "前置与后续"
    前置：[波粒二象性与不确定关系](wave-particle.md) 的波函数统计诠释。
    后续：[氢原子与角动量](hydrogen.md)、[自旋与泡利矩阵](spin.md)、[二能级体系与量子信息](qubit.md) 中的本征态与测量。

## 1. 算符与本征方程

经典力学中位置、动量、能量都是数；量子力学中它们换成作用在波函数上的算符。位置表象下记内积 $(\psi,\phi)=\int\psi^*\phi\,d^3r$，常用对应为

$$\hat{\boldsymbol r}=\boldsymbol r,\qquad \hat{\boldsymbol p}=-i\hbar\nabla,\qquad \hat H=-\frac{\hbar^2}{2m}\nabla^2+V(\boldsymbol r),\qquad \hat{\boldsymbol L}=\hat{\boldsymbol r}\times\hat{\boldsymbol p}.$$

!!! abstract "定义 1.1（线性算符与本征方程）"
    若算符 $\hat A$ 满足 $\hat A(c_1\psi_1+c_2\psi_2)=c_1\hat A\psi_1+c_2\hat A\psi_2$，则称它为**线性算符**（linear operator）。若存在数 $\lambda_a$ 与非零函数 $\psi_a$ 使

    $$\hat A\psi_a=\lambda_a\psi_a,$$

    则称 $\lambda_a$ 为本征值（eigenvalue）、$\psi_a$ 为对应的本征函数（eigenfunction，常称本征态），所有本征值的集合称为**谱**（spectrum）。

!!! abstract "定义 1.2（厄密算符与可观测量假设）"
    满足 $\hat A^\dagger=\hat A$（等价地 $(\psi,\hat A\phi)=(\hat A\psi,\phi)$）的算符称为**厄密算符**（Hermitian operator）。量子力学假定可观测量由厄密算符表示。

!!! abstract "定理 1.1（厄密算符的本征值与本征态）"
    设 $\hat A$ 为具有分立谱的厄密算符。则：(1) 本征值为实数；(2) 属于不同本征值的本征函数正交；(3) 本征函数构成正交归一完备组，任一波函数可按它们展开。

??? note "证明"
    **要证**：$\hat A$ 的本征值为实数，不同本征值的本征函数正交，且本征函数构成完备组。

    由厄密性 $(\psi_a,\hat A\psi_a)=(\hat A\psi_a,\psi_a)$ 得 $\lambda_a\|\psi_a\|^2=\lambda_a^*\|\psi_a\|^2$；因 $\|\psi_a\|^2\ne0$，故 $\lambda_a=\lambda_a^*$。

    设 $\hat A\psi_b=\lambda_b\psi_b$ 且 $\lambda_b\ne\lambda_a$。同理由 $(\psi_a,\hat A\psi_b)=(\hat A\psi_a,\psi_b)$ 得 $(\lambda_b-\lambda_a)(\psi_a,\psi_b)=0$，故 $(\psi_a,\psi_b)=0$。

    完备性由谱定理给出。

    **结论**：厄密算符的本征值为实数，不同本征值的本征函数正交，且本征函数可构成完备组。 $\square$

## 2. 期望值、不确定度与测量统计

期望值与不确定度刻画测量的统计性质；本节用本征展开写出期望值，并说明它代表多次测量的平均。

!!! abstract "定义 2.1（期望值与不确定度）"
    对归一化波函数 $\psi$，物理量 $A$ 的**期望值**（expectation value）定义为

    $$\langle\hat A\rangle=(\psi,\hat A\psi)=\int\psi^*\hat A\psi\,d^3r,$$

    其**不确定度**（uncertainty）为 $\Delta A=\sqrt{\langle\hat A^2\rangle-\langle\hat A\rangle^2}$。$\Delta A=0$ 当且仅当 $\psi$ 是 $\hat A$ 的本征态。

!!! abstract "定理 2.1（本征展开下的统计平均）"
    设 $\hat A$ 具有分立谱，$\psi=\sum_a c_a\psi_a$，其中 $\psi_a$ 是归一化本征态、本征值为 $\lambda_a$。则

    $$\langle\hat A\rangle=\sum_a|c_a|^2\lambda_a,\qquad \sum_a|c_a|^2=1 .$$

??? note "证明"
    **要证**：$\langle\hat A\rangle=\sum_a|c_a|^2\lambda_a$，且 $\sum_a|c_a|^2=1$。

    把展开式代入期望值定义，利用本征方程与正交归一性 $\int\psi_b^*\psi_a\,d^3r=\delta_{ba}$：

    $$\langle\hat A\rangle=\sum_{a,b}c_b^*c_a\int\psi_b^*\hat A\psi_a\,d^3r=\sum_{a,b}c_b^*c_a\lambda_a\delta_{ba}=\sum_a|c_a|^2\lambda_a .$$

    归一化条件给出 $\sum_a|c_a|^2=(\psi,\psi)=1$。

    **结论**：期望值是本征值的加权平均，权重为 $|c_a|^2$。 $\square$

由定义 4.1，$|c_a|^2$ 是测得 $\lambda_a$ 的概率，故本征态上测量结果确定（$\Delta A=0$），而一般叠加态上的 $\langle\hat A\rangle$ 只是多次测量的平均。

## 3. 对易关系、共同本征态与完全集

两个可观测量能否同时具有确定值，取决于它们是否对易；本节把这一判定归结为共同本征态的存在性。

算符一般不能交换次序：$\hat p_x(\hat x\psi)\ne\hat x(\hat p_x\psi)$。为刻画这种不可交换性，定义

!!! abstract "定义 3.1（对易子与基本对易关系）"
    两个算符的**对易子**（commutator）定义为 $[\hat A,\hat B]=\hat A\hat B-\hat B\hat A$。坐标与动量满足（$i,j=x,y,z$）

    $$[\hat x_i,\hat p_j]=i\hbar\delta_{ij},\qquad [\hat x_i,\hat x_j]=[\hat p_i,\hat p_j]=0,$$

    对易子满足反对称性、线性性、Leibniz 法则与 Jacobi 恒等式。

对易子的物理含义是能否同时确定：$[\hat A,\hat B]=0$ 时两物理量相容；$[\hat x,\hat p_x]=i\hbar$ 给出 $\Delta x\Delta p_x\ge\hbar/2$ 的算符根源（见[波粒二象性与不确定关系](wave-particle.md)）。一般地，厄密算符满足 $[\hat A,\hat B]=i\hat C$（$\hat C$ 厄密）时，对任意态有 $\Delta A\,\Delta B\ge\frac12|\langle\hat C\rangle|$。

!!! abstract "定理 3.1（共同本征态判据）"
    设 $\hat A$、$\hat B$ 为具有分立谱的厄密算符。则 $[\hat A,\hat B]=0$ 当且仅当它们存在一组共同的正交归一完备本征态。

??? note "证明"
    **要证**：$[\hat A,\hat B]=0$ 与「存在共同的正交归一完备本征态」互为充要条件。

    **充分性**：设 $\{\psi_n\}$ 共同本征，$\hat A\psi_n=a_n\psi_n$、$\hat B\psi_n=b_n\psi_n$。对任意 $\psi=\sum_nc_n\psi_n$ 有 $\hat A\hat B\psi=\hat B\hat A\psi=\sum_nc_na_nb_n\psi_n$，故 $[\hat A,\hat B]=0$。

    **必要性**：由 $\hat A(\hat B\psi_n)=\hat B\hat A\psi_n=a_n(\hat B\psi_n)$ 知 $\hat B\psi_n$ 仍属本征值 $a_n$ 的本征子空间。非简并时 $\hat B\psi_n$ 与 $\psi_n$ 成比例；有简并时在该子空间内把 $\hat B$ 对角化，即得共同本征态。

    **结论**：$[\hat A,\hat B]=0$ 的充要条件是存在共同的正交归一完备本征态。 $\square$

例如 $[\hat L^2,\hat L_z]=0$，氢原子的共同本征态是球谐函数 $Y_{lm}$（见[氢原子与角动量](hydrogen.md)）；而 $[\hat S_x,\hat S_y]=i\hbar\hat S_z\ne0$，自旋的 $x$、$y$ 分量不能同时确定。

!!! abstract "定义 3.2（力学量的完全集）"
    一组两两对易的可观测量 $\hat A_1,\dots,\hat A_k$，若其共同本征值 $(a_1,\dots,a_k)$ 唯一确定一个量子态，则称它们构成**力学量的完全集**（complete set of commuting observables）。

## 4. 测量假设与测量效应

前几节给出算符、本征展开与对易关系，本节给出把它们同单次测量联系起来的测量假设。

!!! abstract "定义 4.1（量子力学的测量假设）"
    设 $\hat A$ 为可观测量对应的厄密算符，测量前系统处于归一化态 $\psi=\sum_a c_a\psi_a$，$\psi_a$ 为 $\hat A$ 的本征态。则：
    1. 测量 $A$ 的结果只能是 $\hat A$ 的某个本征值 $\lambda_a$；
    2. 测得 $\lambda_a$ 的概率为 $|c_a|^2$；
    3. **测量即制备**：若测得 $\lambda_a$，则测量刚结束时系统塌缩到 $\psi_a$；紧接着重复测量同一物理量必得相同结果。

偏振片既测量又制备偏振态（见[光的特性：几何光学、干涉、衍射与偏振](light.md)）；密集的投影测量还会抑制演化，把系统冻结在初态，称为**量子芝诺效应**（quantum Zeno effect）。

## 5. 守恒量与对称性

经典力学中能量、动量、角动量在相应条件下守恒。本节用对易关系给出量子力学的守恒量判据。

!!! abstract "定义 5.1（守恒量）"
    若物理量 $A$ 的期望值 $\langle\hat A\rangle$ 在系统演化过程中不随时间变化，则称 $A$ 为**守恒量**（conserved quantity）。

!!! abstract "定理 5.1（Ehrenfest 定理与守恒量判据）"
    设 $\hat H$ 为厄密哈密顿算符。对任意算符 $\hat A$，

    $$\frac{d}{dt}\langle\hat A\rangle=\frac{1}{i\hbar}\langle[\hat A,\hat H]\rangle+\left\langle\frac{\partial\hat A}{\partial t}\right\rangle .$$

    若 $\hat A$ 不显含时间且 $[\hat A,\hat H]=0$，则 $\langle\hat A\rangle$ 不随时间变化，$A$ 为守恒量。

??? note "证明"
    **要证**：Ehrenfest 公式，以及 $\hat A$ 不显含时间且 $[\hat A,\hat H]=0$ 时 $\langle\hat A\rangle$ 守恒。

    由 $i\hbar\partial_t\psi=\hat H\psi$ 及其共轭 $-i\hbar\partial_t\psi^*=(\hat H\psi)^*$，对 $\langle\hat A\rangle=\int\psi^*\hat A\psi\,d^3r$ 求导：

    $$\frac{d}{dt}\langle\hat A\rangle=\int(\partial_t\psi^*\hat A\psi+\psi^*\hat A\partial_t\psi)\,d^3r+\left\langle\frac{\partial\hat A}{\partial t}\right\rangle .$$

    代入薛定谔方程并用 $\hat H$ 的厄密性，前两项给出 $\frac{1}{i\hbar}\int\psi^*(\hat A\hat H-\hat H\hat A)\psi\,d^3r=\frac{1}{i\hbar}\langle[\hat A,\hat H]\rangle$。于是 $[\hat A,\hat H]=0$ 且 $\partial_t\hat A=0$ 时导数为零。

    **结论**：Ehrenfest 定理成立；$\hat A$ 不显含时间且与 $\hat H$ 对易时 $\langle\hat A\rangle$ 守恒。 $\square$

能量、动量、角动量守恒分别对应时间平移、空间平移与转动对称，在量子力学中体现为相应算符与 $\hat H$ 对易。

!!! abstract "命题 5.1（常见的守恒量）"
    设系统的哈密顿量为 $\hat H$。自由粒子的动量守恒（$[\hat{\boldsymbol p},\hat H]=0$）；中心力场中角动量守恒（$[\hat{\boldsymbol L},\hat H]=0$），故氢原子的 $l$、$m_l$ 可同时确定；若 $V(-x)=V(x)$，则宇称算符 $\hat P\psi(x)=\psi(-x)$ 与 $\hat H$ 对易，宇称守恒；$\hat H$ 不显含时间时能量守恒。

守恒量与跃迁矩阵元给出**选择定则**（selection rule）：只有满足特定量子数变化规律的跃迁才有非零强度。

## 例题

!!! example "例 6.1（无限深势阱中的期望值与不确定度）"
    粒子处于宽 $a$ 的一维无限深势阱（$0\le x\le a$）的第 $n$ 个定态 $\phi_n=\sqrt{\frac2a}\sin\frac{n\pi x}{a}$。求 $\langle x\rangle$、$\Delta x$、$\langle p\rangle$、$\Delta p$，并验证不确定关系。

??? note "解答"
    **解**：由 $|\phi_n|^2$ 关于 $x=a/2$ 对称，$\langle x\rangle=a/2$。积分得

    $$\langle x^2\rangle=\frac{a^2}{3}-\frac{a^2}{2n^2\pi^2},\qquad \Delta x=\frac{a}{\sqrt{12}}\sqrt{1-\frac{6}{n^2\pi^2}} .$$

    由驻波性 $\langle p\rangle=0$，$\langle p^2\rangle=(n\pi\hbar/a)^2$，故 $\Delta p=n\pi\hbar/a$。于是

    $$\Delta x\,\Delta p=\frac{\hbar}{\sqrt{12}}\sqrt{n^2\pi^2-6}.$$

    $n=1$ 时约为 $0.57\hbar>\hbar/2$，$n\to\infty$ 时线性增长，故不确定关系始终成立。 $\square$

!!! example "例 6.2（叠加态的能量测量）"
    某系统处于 $\psi=\frac12\phi_1+\frac{\sqrt3}{2}\phi_2$，其中 $\phi_{1,2}$ 是正交归一的能量本征态，$E_1=-13.6\,\mathrm{eV}$、$E_2=-3.4\,\mathrm{eV}$。求能量测量取各值的概率、能量期望值及测量后的状态。

??? note "解答"
    **解**：由定义 4.1，取 $E_1$ 的概率为 $|c_1|^2=\frac14$，取 $E_2$ 的概率为 $|c_2|^2=\frac34$。期望值

    $$\langle H\rangle=\frac14(-13.6)+\frac34(-3.4)=-5.95\,\mathrm{eV}.$$

    若测得 $E_2$，测量后状态塌缩为 $\phi_2$，紧接着重测必得 $E_2$。 $\square$

!!! example "例 6.3（对易子的计算）"
    计算 $[\hat x^2,\hat p_x]$，其中 $\hat p_x=-i\hbar\frac{d}{dx}$，并写出 $[\hat x,\hat p_x^2]$。

??? note "解答"
    **解**：把算符作用在任意函数 $f(x)$ 上：

    $$[\hat x^2,\hat p_x]f=x^2(-i\hbar f')-(-i\hbar)(x^2f)'=-i\hbar x^2f'+i\hbar(2xf+x^2f')=2i\hbar xf .$$

    故 $[\hat x^2,\hat p_x]=2i\hbar\hat x$。由 Leibniz 法则，

    $$[\hat x,\hat p_x^2]=[\hat x,\hat p_x]\hat p_x+\hat p_x[\hat x,\hat p_x]=2i\hbar\hat p_x .$$

    $\square$

!!! example "例 6.4（宇称守恒）"
    设势场满足 $V(-x)=V(x)$，定义宇称算符 $\hat P\psi(x)=\psi(-x)$。证明 $[\hat P,\hat H]=0$，并求其本征值。

??? note "解答"
    **解**：由 $V(-x)=V(x)$，$\hat P\hat H\psi(x)=-\frac{\hbar^2}{2m}\psi''(-x)+V(-x)\psi(-x)=\hat H\hat P\psi(x)$，故 $[\hat P,\hat H]=0$。

    又 $\hat P^2\psi=\psi$，若 $\hat P\psi=\lambda\psi$ 则 $\lambda^2=1$，即 $\lambda=\pm1$：本征态只能取偶函数或奇函数。 $\square$

## 习题

1. 计算 $[\hat x\hat p_x,\hat x]$ 与 $[\hat p_x^2,\hat x]$。
2. 一维无限深势阱中的粒子处于基态，若测量其动量，可能得到哪些值？概率各为多少？
3. 证明：若 $[\hat A,\hat B]=0$ 且 $\hat A$ 的本征值非简并，则 $\hat A$ 的每个本征态也是 $\hat B$ 的本征态。
4. 设谐振子处于 $\psi=\frac{1}{\sqrt2}(\phi_0+\phi_1)$，求能量期望值；若测量能量，得到 $E_0$ 与 $E_1$ 的概率各是多少？

??? note "习题答案"
    **1.** $[\hat x\hat p_x,\hat x]=\hat x[\hat p_x,\hat x]+[\hat x,\hat x]\hat p_x=-i\hbar\hat x$。由 $[\hat p_x^2,\hat x]=\hat p_x[\hat p_x,\hat x]+[\hat p_x,\hat x]\hat p_x$ 得 $-2i\hbar\hat p_x$。

    **2.** 基态 $\phi_1=\frac{1}{i\sqrt{2a}}(e^{i\pi x/a}-e^{-i\pi x/a})$，故动量只能取 $p=\pm\frac{\pi\hbar}{a}$，概率各为 $\frac12$。定态上 $\langle p\rangle=0$ 是两种取值的平均。

    **3.** 设 $\hat A\psi_a=a\psi_a$ 且 $a$ 非简并。由 $[\hat A,\hat B]=0$ 得 $\hat A(\hat B\psi_a)=a(\hat B\psi_a)$，故 $\hat B\psi_a$ 也是本征值为 $a$ 的本征态；由非简并性它必与 $\psi_a$ 成比例，故 $\psi_a$ 是 $\hat B$ 的本征态。

    **4.** 由 $E_n=(n+\frac12)\hbar\omega$，得 $\langle H\rangle=\frac12(E_0+E_1)=\hbar\omega$；测量得 $E_0$ 与 $E_1$ 的概率各为 $\frac12$。

## 相关页面

- 本区目录：[量子物理](index.md)
- 先修：[波粒二象性与不确定关系](wave-particle.md)、[薛定谔方程与一维定态问题](schrodinger.md)：波函数统计诠释、叠加与本征值问题。
- 后续：[氢原子与角动量](hydrogen.md)、[自旋与泡利矩阵](spin.md)、[交换对称性与多电子原子](many-electron.md)：共同本征态、自旋与 Pauli 原理。
- 应用：[二能级体系与量子信息](qubit.md)：测量、密度算符与纠缠。
- 延伸：[形式体系与态矢量](../qm/formalism.md)：算符代数与表象。

</details>

---

### 25. 量子力学｜形式体系与态矢量

- **页面**：[形式体系与态矢量](../docs/physics/qm/formalism.md)
- **审阅结论**：**通过**
- **选页理由**：选态矢量主线第一张正文页，5 节覆盖态矢量与叠加、算符与可观测量、测量假设、不确定关系、时间演化。
- **篇幅**：13,301 → 11,953 字符（重写后为原页的 89.9%）
- **清晰**：用“测量—提问—更新”串起公设，概念之间的关系清楚，例题（自旋 1/2、二能级振荡、Robertson 等号）可计算。
- **简洁**：13,301 → 11,953 字符（89.9%），删除教材定位与重复记号说明，3 例 3 题。
- **合理**：符合量子力学模板；定理 2.1 的谱分解目前只明确覆盖有限维/离散谱情形，连续谱需说明。
- **建议**：
  1. 在定理 2.1 后补一句连续谱/一般自伴算符的谱测度版本超出本页范围，并指向后续谱理论页面，避免把有限维结论一般化。
  2. §5 密度矩阵只在习题/后续出现；若本页不打算展开，建议在相关页面明确其位置，保持“形式体系”页的边界清楚。

<details>
<summary>展开重写后的完整页面（255 行，11,953 字符）</summary>

# 形式体系与态矢量

量子力学把系统的状态从相空间的一个点改成复希尔伯特空间中的一个矢量，把测量与演化写成与表象无关的算符语句。本页建立五块基石：态矢量与叠加、厄米算符与谱分解、测量假设、不确定关系与薛定谔方程；角动量、微扰与散射都是它们的展开。

!!! tip "前置与后续"
    前置：[线性代数](../../math/linear-algebra/index.md) 的复向量空间与厄米矩阵；[波粒二象性与不确定关系](../quantum/wave-particle.md) 的统计诠释。

    后续：[角动量与对称性](angular-momentum.md)、[定态微扰与散射](perturbation-scattering.md) 直接用本页的算符语言；入门处理见[薛定谔方程与一维定态问题](../quantum/schrodinger.md)。

## 1. 态矢量与叠加原理

经典力学用位置与动量描述状态，量子力学则用复希尔伯特空间中的矢量（波函数是它在坐标表象下的分量）。

!!! abstract "定义 1.1（态矢量、内积与射线）"
    量子系统的**纯态**（pure state）由复希尔伯特空间 $\mathcal H$ 中的非零矢量 $|\psi\rangle$ 描述，称为**态矢量**（state vector）或 **ket**；对偶的 bra 记作 $\langle\psi|$。内积 $\langle\phi|\psi\rangle$ 对右变元线性，满足 $\langle\phi|\psi\rangle=\langle\psi|\phi\rangle^*$。归一化的 $|\psi\rangle$ 与 $e^{\mathrm{i}\alpha}|\psi\rangle$（$\alpha\in\mathbb R$）描述同一物理态，构成一条**射线**（ray）。

!!! abstract "定义 1.2（正交归一基与封闭关系）"
    若矢量组 $\{|n\rangle\}$ 满足 $\langle m|n\rangle=\delta_{mn}$，且任意 $|\psi\rangle$ 都可写成 $|\psi\rangle=\sum_n c_n|n\rangle$，则称它为一组**正交归一基**（orthonormal basis），展开系数为 $c_n=\langle n|\psi\rangle$。等价地，**封闭关系**（closure relation）为

    $$\sum_n |n\rangle\langle n|=I.$$

**叠加原理**是态空间线性的直接结果：若 $|\psi_1\rangle$、$|\psi_2\rangle$ 是可能的态，则 $\alpha|\psi_1\rangle+\beta|\psi_2\rangle$ 也是；干涉来自概率幅的交叉项 $2\operatorname{Re}(\alpha^*\beta\langle\psi_1|\psi_2\rangle)$，相位因此可被实验观察到。

!!! abstract "命题 1.1（展开系数的统计解释）"
    设 $|\psi\rangle=\sum_n c_n|n\rangle$ 且 $\langle\psi|\psi\rangle=1$，则 $\sum_n|c_n|^2=1$；对任意 $|\phi\rangle=\sum_n d_n|n\rangle$，有 $\langle\phi|\psi\rangle=\sum_n d_n^*c_n$。

??? note "证明"
    **要证**：系数模方归一，且 $\langle\phi|\psi\rangle=\sum_n d_n^*c_n$。

    **已知**：$\langle m|n\rangle=\delta_{mn}$；$c_n=\langle n|\psi\rangle$，$d_n=\langle n|\phi\rangle$；$\langle\psi|\psi\rangle=1$。

    **第一步（把内积展开成系数）**：把 $|\psi\rangle=\sum_n c_n|n\rangle$ 代入归一化条件，用基的正交性：

    $$\langle\psi|\psi\rangle=\sum_{m,n}c_m^*c_n\langle m|n\rangle=\sum_n|c_n|^2.$$

    **第二步（归一化）**：由 $\langle\psi|\psi\rangle=1$ 得 $\sum_n|c_n|^2=1$，故 $|c_n|^2$ 是概率。

    **第三步（两个态的内积）**：同理，$\langle\phi|\psi\rangle=\sum_{m,n}d_m^*c_n\langle m|n\rangle=\sum_n d_n^*c_n$。

    **结论**：系数模方归一，内积等于系数向量的厄米内积。$\square$

因此 $|c_n|^2$ 是测得 $|n\rangle$ 的概率。

## 2. 算符与可观测量

测量一个物理量，是在问态在本征态上怎样分解。

!!! abstract "定义 2.1（线性算符、厄米共轭与期望值）"
    算符 $A$ 若满足 $A(\alpha|\psi\rangle+\beta|\phi\rangle)=\alpha A|\psi\rangle+\beta A|\phi\rangle$，称为**线性算符**。其**厄米共轭**（Hermitian adjoint）$A^\dagger$ 由 $\langle\phi|A\psi\rangle=\langle A^\dagger\phi|\psi\rangle$ 定义；当 $A=A^\dagger$ 时称 $A$ 为**厄米算符**（Hermitian operator）。归一化态 $|\psi\rangle$ 上 $A$ 的**期望值**为 $\langle A\rangle_\psi=\langle\psi|A|\psi\rangle$。

!!! abstract "假设 2.1（可观测量由厄米算符表示）"
    量子力学中每个可测量由一个厄米算符表示，称为**可观测量**（observable）。

!!! abstract "定理 2.1（厄米算符的谱与正交性）"
    设 $A=A^\dagger$。则 $A$ 的本征值全为实数；属于不同本征值的本征矢量相互正交。若空间有限维（离散谱情形类似），则本征矢量可取为一组正交归一基，从而有**谱分解**（spectral decomposition）

    $$A=\sum_a a\,|a\rangle\langle a|.$$

??? note "证明"
    **要证**：本征值实、不同本征值的本征矢量正交，且可组成正交归一基。

    **已知**：$A|a\rangle=a|a\rangle$、$A|b\rangle=b|b\rangle$、$A=A^\dagger$；有限维厄米矩阵可酉对角化。

    **第一步（本征值为实数）**：由 $A=A^\dagger$，

    $$a\langle a|a\rangle=\langle a|A|a\rangle=\langle Aa|a\rangle=a^*\langle a|a\rangle,$$

    而 $\langle a|a\rangle>0$，故 $a=a^*$，即 $a\in\mathbb R$。

    **第二步（不同本征值的本征矢量正交）**：若 $a\ne b$，则

    $$b\langle a|b\rangle=\langle a|A|b\rangle=\langle Aa|b\rangle=a\langle a|b\rangle,$$

    移项得 $(b-a)\langle a|b\rangle=0$；因 $a\ne b$，故 $\langle a|b\rangle=0$。

    **第三步（组成基）**：对每个本征值取本征子空间，子空间内用 Gram–Schmidt 正交化，再合并各基；不同本征值的子空间已正交，谱定理保证张成空间。

    **结论**：本征值实、本征矢量正交并张成空间，谱分解成立。$\square$

若 $|\psi\rangle=\sum_a c_a|a\rangle$，则 $\langle A\rangle_\psi=\sum_a a\,|c_a|^2$。

## 3. 测量假设

测量方式决定哪个可观测量被提问；测量假设把“提问—回答—更新”写成规则。

!!! abstract "假设 3.1（测量假设与投影更新）"
    对归一化态 $|\psi\rangle$ 测量可观测量 $A$，单次结果只能是 $A$ 的某个本征值 $a$。设 $P_a$ 是 $A$ 属于 $a$ 的投影算子且 $p_\psi(a)>0$，则

    $$p_\psi(a)=\langle\psi|P_a|\psi\rangle,\qquad |\psi\rangle\longmapsto\frac{P_a|\psi\rangle}{\sqrt{p_\psi(a)}}.$$

    当 $a$ 非简并时，$p_\psi(a)=|\langle a|\psi\rangle|^2$，更新后的态为 $|a\rangle$。

!!! abstract "定理 3.1（测量的可重复性）"
    在假设 3.1 下，若对 $|\psi\rangle$ 测量 $A$ 得到 $a$，则立即再次测量 $A$ 仍得 $a$ 的概率为 $1$，且条件期望为 $a$。

??? note "证明"
    **要证**：再次测到 $a$ 的概率为 $1$，条件期望为 $a$。

    **已知**：$p(a)=\langle\psi|P_a|\psi\rangle>0$；更新态 $|\psi_a\rangle=P_a|\psi\rangle/\sqrt{p(a)}$；投影算子满足 $P_a^2=P_a$、$P_a^\dagger=P_a$，且 $AP_a=aP_a$。

    **第一步（再次测到 $a$ 的概率）**：把更新态代入假设 3.1，

    $$p_{\psi_a}(a)=\langle\psi_a|P_a|\psi_a\rangle=\frac{\langle\psi|P_a^2|\psi\rangle}{p(a)}=\frac{\langle\psi|P_a|\psi\rangle}{p(a)}=1.$$

    **第二步（条件期望）**：同理，$\langle A\rangle_{\psi_a}=\dfrac{\langle\psi|P_aAP_a|\psi\rangle}{p(a)}=\dfrac{a\langle\psi|P_a|\psi\rangle}{p(a)}=a$。

    **第三步（其余结果消失）**：对 $a'\ne a$，$P_{a'}P_a=0$，故 $p_{\psi_a}(a')=0$。

    **结论**：测量把态投影到本征子空间，立即重测不变。$\square$

若 $[A,B]\ne0$，一般不存在联合概率分布，且先测 $A$ 再测 $B$ 与反序的分布不同；这是测量改变态的代数表现，也是第 4 节不确定关系的来源。

纯态之外，以概率 $p_i$ 处于 $|\psi_i\rangle$ 的**混合态**（mixed state）用**密度矩阵**（density matrix）$\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|$ 描述，$\langle A\rangle=\operatorname{Tr}(\rho A)$，且 $\operatorname{Tr}\rho^2\le1$，等号当且仅当 $\rho$ 为纯态投影算子。

## 4. 不确定关系

不确定度是同一态上多次测量的统计散布，不是仪器误差；对易子决定两量能否同时确定。

!!! abstract "定义 4.1（不确定度）"
    对归一化态 $|\psi\rangle$，可观测量 $A$ 的**不确定度**（dispersion）定义为

    $$\Delta_\psi A=\sqrt{\big\langle(A-\langle A\rangle_\psi)^2\big\rangle_\psi}=\sqrt{\langle A^2\rangle_\psi-\langle A\rangle_\psi^2}.$$

!!! abstract "定理 4.1（Robertson 不确定关系）"
    设 $A,B$ 为厄米算符，$|\psi\rangle$ 为任意归一化态，则

    $$\Delta_\psi A\,\Delta_\psi B\ge\frac12\left|\langle[A,B]\rangle_\psi\right|.$$

    特别地，$[x,p]=\mathrm{i}\hbar$ 给出 $\Delta x\,\Delta p\ge\hbar/2$。

??? note "证明"
    **要证**：$\Delta A\,\Delta B\ge\frac12|\langle[A,B]\rangle|$。

    **已知**：Schwarz 不等式 $\langle f|f\rangle\langle g|g\rangle\ge|\langle f|g\rangle|^2$；$[A,B]$ 反厄米，期望值为纯虚数；$\{A',B'\}$ 厄米，期望值为实数。

    **第一步（平移与造向量）**：令 $A'=A-\langle A\rangle$、$B'=B-\langle B\rangle$，并令

    $$|f\rangle=A'|\psi\rangle,\qquad |g\rangle=B'|\psi\rangle.$$

    则 $\langle f|f\rangle=\Delta A^2$、$\langle g|g\rangle=\Delta B^2$，且 $[A',B']=[A,B]$。

    **第二步（Schwarz 不等式）**：$\Delta A^2\Delta B^2=\langle f|f\rangle\langle g|g\rangle\ge|\langle f|g\rangle|^2$。

    **第三步（分解实部与虚部）**：把乘积写成对易子与反对易子之和，

    $$\langle f|g\rangle=\frac12\langle[A,B]\rangle+\frac12\langle\{A',B'\}\rangle.$$

    两项分别为纯虚数与实数，故 $|\langle f|g\rangle|^2=\frac14|\langle[A,B]\rangle|^2+\frac14|\langle\{A',B'\}\rangle|^2\ge\frac14|\langle[A,B]\rangle|^2$，开方即得结论。

    **结论**：下界由对易子与态上的期望值决定。$\square$

时间不是厄米算符的本征值，故不存在 $\Delta t\,\Delta E\ge\hbar/2$ 定理。

## 5. 时间演化与薛定谔方程

叠加原理要求演化线性，概率守恒要求演化幺正，二者合成以哈密顿量为生成元的演化。

!!! abstract "公理 5.1（时间演化与薛定谔方程）"
    孤立系统的态按 $|\psi(t)\rangle=U(t,t_0)|\psi(t_0)\rangle$ 演化，$U$ 幺正，$U(t_0,t_0)=I$、$U(t_2,t_0)=U(t_2,t_1)U(t_1,t_0)$。若 $H$ 不显含时间，$U(t,t_0)=e^{-\mathrm{i}H(t-t_0)/\hbar}$，态矢量满足**薛定谔方程**

    $$\mathrm{i}\hbar\frac{\partial}{\partial t}|\psi(t)\rangle=H|\psi(t)\rangle.$$

若 $H|E\rangle=E|E\rangle$，则 $|\psi(t)\rangle=e^{-\mathrm{i}Et/\hbar}|E\rangle$：定态只多一个整体相位，不含时可观测量的期望值与概率分布不随时间改变。

!!! abstract "定理 5.1（Ehrenfest 定理）"
    设 $A$ 可以显含时间，$|\psi(t)\rangle$ 满足公理 5.1 的薛定谔方程，则

    $$\frac{\mathrm{d}}{\mathrm{d}t}\langle A\rangle=\frac{1}{\mathrm{i}\hbar}\langle[A,H]\rangle+\left\langle\frac{\partial A}{\partial t}\right\rangle.$$

    若 $A$ 不显含时间且 $[A,H]=0$，则 $\langle A\rangle$ 不随时间改变；此时 $A$ 与 $H$ 可同时对角化。

??? note "证明"
    **要证**：上述 Ehrenfest 公式，且 $[A,H]=0$ 时 $\langle A\rangle$ 守恒。

    **已知**：$\mathrm{i}\hbar\partial_t|\psi\rangle=H|\psi\rangle$，其厄米共轭 $\partial_t\langle\psi|=-\frac{1}{\mathrm{i}\hbar}\langle\psi|H$；$H$ 厄米。

    **第一步（对期望值求导）**：由乘积法则，

    $$\frac{\mathrm{d}}{\mathrm{d}t}\langle A\rangle=(\partial_t\langle\psi|)A|\psi\rangle+\langle\psi|A(\partial_t|\psi\rangle)+\langle\psi|(\partial_tA)|\psi\rangle.$$

    **第二步（代入薛定谔方程）**：把两个时间导数代入，

    $$\frac{\mathrm{d}}{\mathrm{d}t}\langle A\rangle=-\frac{1}{\mathrm{i}\hbar}\langle\psi|HA|\psi\rangle+\frac{1}{\mathrm{i}\hbar}\langle\psi|AH|\psi\rangle+\left\langle\frac{\partial A}{\partial t}\right\rangle=\frac{1}{\mathrm{i}\hbar}\langle[A,H]\rangle+\left\langle\frac{\partial A}{\partial t}\right\rangle.$$

    **第三步（守恒情形）**：若 $[A,H]=0$ 且 $\partial_tA=0$，右端为零，故 $\langle A\rangle$ 为常数；对易的厄米算符存在共同本征基，故 $A$ 与 $H$ 可同时对角化。

    **结论**：变化率由对易子给出；与 $H$ 对易的算符守恒。$\square$

把时间依赖从态搬到算符上得**海森堡绘景**（Heisenberg picture）：$A_H(t)=U^\dagger(t,t_0)A_SU(t,t_0)$，其中 $A_S$ 为薛定谔绘景中的算符。

## 例题

记 $|\pm_x\rangle=(|+\rangle\pm|-\rangle)/\sqrt2$，$S_i=\frac{\hbar}{2}\sigma_i$；Pauli 矩阵满足 $\sigma_i^2=I$、$[\sigma_x,\sigma_y]=2\mathrm{i}\sigma_z$。

!!! example "例 1（自旋 1/2 的测量概率）"
    取 $|\psi\rangle=\cos\frac{\theta}{2}|+\rangle+e^{\mathrm{i}\varphi}\sin\frac{\theta}{2}|-\rangle$，其中 $|+\rangle,|-\rangle$ 对应 $S_z=\pm\hbar/2$。令 $\theta=\pi/3$、$\varphi=0$。求 $S_z$ 取 $\pm\hbar/2$ 的概率、$\langle S_z\rangle$，以及在测得 $+\hbar/2$ 后再测 $S_x$ 得 $+\hbar/2$ 的概率。

??? note "解答"
    由 $|c_\pm|^2$：$p_+=\cos^2(\pi/6)=3/4$，$p_-=\sin^2(\pi/6)=1/4$（$p_++p_-=1$）。于是

    $$\langle S_z\rangle=\frac{\hbar}{2}\left(\frac34-\frac14\right)=\frac{\hbar}{4}.$$

    测得 $S_z=+\hbar/2$ 后态更新为 $|+\rangle$，而 $|\langle +_x|+\rangle|^2=\frac12$。

!!! example "例 2（两能级系统的振荡）"
    设 $H=\frac{\hbar\omega}{2}\sigma_z$，初态 $|\psi(0)\rangle=|+_x\rangle=\frac{1}{\sqrt2}(|+\rangle+|-\rangle)$。求 $|\psi(t)\rangle$、回到初态的概率 $P_{|+_x\rangle}(t)$ 与 $\langle\sigma_x\rangle_t$，并给出振荡周期。

??? note "解答"
    由公理 5.1，$U(t)=e^{-\mathrm{i}\omega t\sigma_z/2}$，

    $$|\psi(t)\rangle=\frac{1}{\sqrt2}\left(e^{-\mathrm{i}\omega t/2}|+\rangle+e^{\mathrm{i}\omega t/2}|-\rangle\right).$$

    因此 $\langle+_x|\psi(t)\rangle=\cos(\omega t/2)$，$P_{|+_x\rangle}(t)=\cos^2(\omega t/2)$；而 $\langle\sigma_x\rangle_t=2\operatorname{Re}(e^{\mathrm{i}\omega t}/2)=\cos\omega t$。

    态在 $|+_x\rangle$ 与 $|-_x\rangle$ 间振荡，周期为 $2\pi/\omega$。检查：$t=0$ 时 $P=1$、$\langle\sigma_x\rangle_t=1$。

!!! example "例 3（Robertson 界的等号）"
    对 $|+\rangle$（$\sigma_z$ 的本征态）计算 $\Delta\sigma_x$、$\Delta\sigma_y$，并与定理 4.1 的界比较。

??? note "解答"
    在 $|+\rangle$ 上 $\langle\sigma_x\rangle=\langle\sigma_y\rangle=0$，而 $\sigma_x^2=\sigma_y^2=I$，故 $\Delta\sigma_x=\Delta\sigma_y=1$。又 $[\sigma_x,\sigma_y]=2\mathrm{i}\sigma_z$，于是定理 4.1 的右端为

    $$\frac12|\langle 2\mathrm{i}\sigma_z\rangle|=|\langle\sigma_z\rangle|=1,$$

    与 $\Delta\sigma_x\Delta\sigma_y=1$ 相等，该态使 Robertson 界取到等号。

## 习题

1. 设 $A$ 的本征值为 $a_1=1$、$a_2=3$，态 $|\psi\rangle=\frac{1}{\sqrt3}|1\rangle+\sqrt{\frac23}e^{\mathrm{i}\pi/4}|2\rangle$。求 $p(a_1)$、$p(a_2)$、$\langle A\rangle$ 与 $\Delta A$。
2. 设 $H=\begin{pmatrix}0&\Delta\\ \Delta&0\end{pmatrix}$，初态为 $|1\rangle=(1,0)^{\mathsf T}$，$|2\rangle=(0,1)^{\mathsf T}$。求能量本征值与本征态，并求 $|\psi(t)\rangle$ 以及 $t$ 时刻处于 $|2\rangle$ 的概率。
3. 证明：若 $[A,H]=0$ 且 $A$ 不显含时间，则 $\langle A\rangle$ 守恒；并证明 $\Delta_\psi A=0$ 当且仅当 $|\psi\rangle$ 是 $A$ 的本征态。

??? note "习题答案"
    **1.** $p(a_1)=1/3$，$p(a_2)=2/3$；$\langle A\rangle=\frac13\cdot1+\frac23\cdot3=\frac73$；$\langle A^2\rangle=\frac13\cdot1+\frac23\cdot9=\frac{19}{3}$，故

    $$\Delta A=\sqrt{\frac{19}{3}-\frac{49}{9}}=\sqrt{\frac{8}{9}}=\frac{2\sqrt2}{3}.$$

    **2.** 解 $\det(H-E I)=E^2-\Delta^2=0$ 得 $E_\pm=\pm\Delta$，本征态 $|\chi_\pm\rangle=(|1\rangle\pm|2\rangle)/\sqrt2$。于是

    $$|\psi(t)\rangle=\cos\frac{\Delta t}{\hbar}|1\rangle-\mathrm{i}\sin\frac{\Delta t}{\hbar}|2\rangle,\qquad P_{|2\rangle}(t)=\sin^2\frac{\Delta t}{\hbar}.$$

    **3.** 由定理 5.1，$[A,H]=0$ 且 $\partial_tA=0$ 时 $\mathrm{d}\langle A\rangle/\mathrm{d}t=0$。另一方面，

    $$\Delta_\psi A^2=\langle(A-\langle A\rangle)^2\rangle=\|(A-\langle A\rangle)|\psi\rangle\|^2\ge0,$$

    范数为零当且仅当 $(A-\langle A\rangle)|\psi\rangle=0$，即 $A|\psi\rangle=\langle A\rangle|\psi\rangle$，这正是本征方程。

## 相关页面

- 入门图像：[波粒二象性与不确定关系](../quantum/wave-particle.md)——不确定关系的物理来源与双缝干涉。
- 入门图像：[物理量的测量与算符](../quantum/measurement.md)——测量假设与算符代数的入门版本。
- 应用：[角动量与对称性](angular-momentum.md)——本页的对易关系与谱分解在转动群上的第一个应用。
- 后续：[定态微扰与散射](perturbation-scattering.md)——本页的本征值问题在近似方法与连续谱中的推广。
- 数学工具：[线性代数](../../math/linear-algebra/index.md)——内积空间、厄米矩阵与酉对角化的数学基础。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。

</details>

---

### 26. 电路分析｜一阶与二阶电路的暂态分析

- **页面**：[一阶与二阶电路的暂态分析](../docs/electronics/circuits/transient-analysis.md)
- **审阅结论**：**小修**
- **选页理由**：选时域暂态求解页，6 节覆盖储能元件、换路定则、一阶三要素法、二阶 RLC、阶跃/冲激响应与状态方程。
- **篇幅**：16,580 → 14,871 字符（重写后为原页的 89.7%）
- **清晰**：每节用 **动机.** 引出问题，换路前后 $0^{-}/0^{+}$ 与一阶/二阶解的物理含义清楚。
- **简洁**：16,580 → 14,871 字符（89.7%），3 例 3 题，证明与推导压缩到核心步骤，未失主线。
- **合理**：符合电路分析模板；为压篇幅删去了品质因数 $Q=1/(2\zeta)$ 与首个超调量等常用二阶指标。
- **建议**：
  1. 在 §5 末尾补回 $Q=1/(2\zeta)$ 与首个超调量的简注（2–3 行），这是二阶电路最常用的性能读数。
  2. §6 的状态方程矩阵与输出矩阵 $\boldsymbol C_o$ 已区分电容 $C$，建议在首次出现处加一句记号表，防止学生把两者混淆。

<details>
<summary>展开重写后的完整页面（288 行，14,871 字符）</summary>

# 一阶与二阶电路的暂态分析

电阻电路任一时刻的电压、电流只由当时激励决定，不「记忆」；接入电容或电感后，储能成为状态，换路之后电路要先经过一段**暂态**才落到新稳态。本页从储能元件的伏安关系与换路定则出发，经一阶三要素法与二阶 RLC 阻尼分类，到阶跃、冲激响应与状态方程。以下只讨论集总、线性、时不变电路，换路后拓扑在 $t\ge0$ 内不变。

!!! tip "前置与后续"
    前置：[一阶方程](../../math/ode/ode-first-order.md)（分离变量与一阶线性方程）、[高阶线性方程](../../math/ode/ode-higher-order.md)（常系数方程与特征根）。
    后续：[正弦稳态与相量法](ac-phasors.md)（暂态结束后的稳态）、[动态电路的 s 域分析](s-domain.md)（同一组方程的复频域解法）。

## 1. 储能元件的伏安关系与储能

**动机.** 电阻的电压电流由 $v=Ri$ 代数联系，不记忆；电容与电感含时间导数，当前值取决于历史累积的电荷与磁通，因此先把它们认成**状态**的载体。

!!! abstract "定义 1.1（电容与电感的伏安关系）"
    设 $v_C$ 与 $i_C$、$v_L$ 与 $i_L$ 都取关联参考方向，则

    $$i_C=C\frac{\mathrm{d}v_C}{\mathrm{d}t},\qquad v_L=L\frac{\mathrm{d}i_L}{\mathrm{d}t},$$

    积分形式为

    $$v_C(t)=v_C(t_0)+\frac{1}{C}\int_{t_0}^{t}i_C(\tau)\,\mathrm{d}\tau,\qquad i_L(t)=i_L(t_0)+\frac{1}{L}\int_{t_0}^{t}v_L(\tau)\,\mathrm{d}\tau.$$

    $v_C$、$i_L$ 的现值＝初值＋积分，故称二者为电路的**状态量**。

!!! abstract "定理 1.1（储能与无源性）"
    关联方向下 $p_C=v_Ci_C$、$p_L=v_Li_L$，则

    $$w_C(t)=\frac{1}{2}Cv_C^{2}(t),\qquad w_L(t)=\frac{1}{2}Li_L^{2}(t),$$

    两者非负；元件不消耗能量，只在自身与电路其余部分之间搬运。

??? note "推导"
    **目标**：$w_C=\frac12Cv_C^2$ 与 $w_L=\frac12Li_L^2$。

    **已知**：(1) 定义 1.1 的 $i_C=C\dot v_C$ 与 $v_L=L\dot i_L$；(2) 关联方向下 $p=vi$；(3) $w(t)=\int_{-\infty}^{t}p\,\mathrm{d}\tau$，$w(-\infty)=0$。

    **第一步（写成全导数）**：$p_C=v_C\,C\dot v_C=\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac12Cv_C^2\right)$，$p_L=Li_L\dot i_L=\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac12Li_L^2\right)$。

    **第二步（积分）**：$w_C=\int_{-\infty}^{t}\frac{\mathrm{d}}{\mathrm{d}\tau}\left(\frac12Cv_C^2\right)\mathrm{d}\tau=\frac12Cv_C^2(t)$，$w_L$ 同理。

    **第三步（符号）**：$w_C,w_L\ge0$ 且 $p=\dot w$，故 $p_C,p_L$ 的符号只表示能量的吸收与释放。

    **结论**：$w_C=\frac12Cv_C^2\ge0$、$w_L=\frac12Li_L^2\ge0$，功率符号只表示能量流向。$\square$

两个推论：$v_C$、$i_L$ 换路瞬间连续；直流稳态下**电容开路、电感短路**。

## 2. 换路定则与两个瞬间

**动机.** 开关在 $t=0$ 动作，拓扑与微分方程同时改变；解 $t\ge0$ 的方程需要由储能元件连续性给出的起点。

!!! abstract "定义 2.1（换路与 $0^{-}$、$0^{+}$）"
    开关动作、元件接入或断开统称**换路**（switching）；换路前后瞬间记 $0^{-}$、$0^{+}$。$0^{-}$ 按旧拓扑的稳态（或给定状态）取值，$0^{+}$ 按新拓扑工作，状态量由换路定则给出。

!!! abstract "定理 2.1（换路定则）"
    若换路瞬间电容电流 $i_C$ 与电感电压 $v_L$ 有界（不含冲激），则

    $$v_C(0^{+})=v_C(0^{-}),\qquad i_L(0^{+})=i_L(0^{-}).$$

??? note "证明"
    **要证**：$i_C$、$v_L$ 有界时，$v_C$、$i_L$ 在换路瞬间不跳变。

    **已知**：(1) 定义 1.1 的积分形式；(2) $|i_C|\le M$、$|v_L|\le N$ 在 $[0^{-},0^{+}]$ 上成立；(3) $\Delta t=0^{+}-0^{-}\to0$。

    **第一步（写成积分）**：$v_C(0^{+})-v_C(0^{-})=\frac1C\int_{0^{-}}^{0^{+}}i_C\,\mathrm{d}t$，$i_L(0^{+})-i_L(0^{-})=\frac1L\int_{0^{-}}^{0^{+}}v_L\,\mathrm{d}t$。

    **第二步（估计）**：$\left|\int_{0^{-}}^{0^{+}}i_C\,\mathrm{d}t\right|\le M\Delta t\to0$，故 $v_C(0^{+})=v_C(0^{-})$；同理 $|i_L(0^{+})-i_L(0^{-})|\le N\Delta t/L\to0$。

    **第三步（条件失效）**：若 $i_C$ 或 $v_L$ 含冲激，积分不趋于零，状态量可以跳变；例如把理想电压源直接并在电容上。

    **结论**：有限激励下 $v_C$、$i_L$ 连续，$0^{-}$ 的值可直接抄给 $0^{+}$。$\square$

实用流程：$0^{-}$ 图（$C$ 开路、$L$ 短路）求状态量并搬到 $0^{+}$，$0^{+}$ 图（$C$ 换电压源、$L$ 换电流源）求其余初值；若强行换路使 $i_C$ 或 $v_L$ 含冲激，定理 2.1 失效。

## 3. 一阶电路：零输入、零状态与时间常数

**动机.** 一阶电路只有一个独立储能元件，通解只有一个自由模式；把激励与初值分开，得到零输入、零状态两个形状，共用一个 $\tau$。

!!! abstract "定义 3.1（时间常数与等效电阻）"
    一阶电路的特征根为 $-1/\tau$，$\tau$ 称**时间常数**（time constant，单位 $\mathrm{s}$）：RC 电路 $\tau=R_{eq}C$，RL 电路 $\tau=L/R_{eq}$。$R_{eq}$ 是换路后从储能元件两端看进去的戴维南等效电阻，独立源置零（电压源短路、电流源开路）后求得。

!!! abstract "定理 3.1（零输入与零状态响应）"
    设一阶电路在 $t\ge0$ 内拓扑不变。

    - 零输入响应（zero-input response）：RC 回路无激励、$v_C(0^{+})=V_0$ 时，$v_C(t)=V_0\mathrm{e}^{-t/\tau}$，$i_C(t)=-(V_0/R)\mathrm{e}^{-t/\tau}$（$t\ge0$）；
    - 零状态响应（zero-state response）：$0^{-}$ 储能为零、加阶跃 $u_S(t)=U_S\varepsilon(t)$ 时，$v_C(t)=U_S\left(1-\mathrm{e}^{-t/\tau}\right)$，$i_C(t)=(U_S/R)\mathrm{e}^{-t/\tau}$。

    RL 对偶：零状态时 $i_L(t)=I_S(1-\mathrm{e}^{-t/\tau})$，$\tau=L/R_{eq}$。

??? note "推导"
    **目标**：上述零输入与零状态公式。

    **已知**：(1) $i_C=C\dot v_C$（定义 1.1）；(2) 放电 KVL：$Ri_C+v_C=0$，充电 KVL：$Ri_C+v_C=u_S$；(3) $v_C(0^{+})=V_0$（零输入）或 $0$（零状态）。

    **第一步（列方程）**：零输入时 $RC\dot v_C+v_C=0$，特征根 $s=-1/(RC)$，故 $\tau=RC$。

    **第二步（零输入解）**：$\mathrm{d}v_C/v_C=-\mathrm{d}t/(RC)$，积分得 $v_C=A\mathrm{e}^{-t/(RC)}$；由初值得 $A=V_0$，再由 $i_C=C\dot v_C$ 得 $i_C=-(V_0/R)\mathrm{e}^{-t/\tau}$。

    **第三步（零状态解）**：方程为 $RC\dot v_C+v_C=U_S$。令 $v_C=U_S+z$，则 $z=A\mathrm{e}^{-t/\tau}$；由 $v_C(0^{+})=0$ 得 $A=-U_S$，故 $v_C=U_S(1-\mathrm{e}^{-t/\tau})$，$i_C=(U_S/R)\mathrm{e}^{-t/\tau}$。

    **结论**：零输入按 $\mathrm{e}^{-t/\tau}$ 衰减，零状态按 $1-\mathrm{e}^{-t/\tau}$ 上升，两者共用 $\tau=RC$（RL 对偶）。$\square$

零状态响应经过一个 $\tau$ 走完剩余差的 $63.2\%$，$3\tau$ 约 $95\%$。全响应＝零输入＋零状态：

$$v_C(t)=V_0\mathrm{e}^{-t/\tau}+U_S\left(1-\mathrm{e}^{-t/\tau}\right).$$

## 4. 三要素法：直流激励下的全响应

**动机.** 一阶电路受恒定激励时，任何响应量都由初值、稳态值、时间常数三个数决定；三要素法把解微分方程换成求三张电路图。

!!! abstract "定义 4.1（初始值与稳态值）"
    对 $t\ge0$ 的响应量 $y$，$y(0^{+})$ 称**初始值**，由 $0^{+}$ 电路（含定理 2.1 给出的状态量）确定；$y(\infty)$ 称**稳态值**，由 $t\to\infty$ 的电路（$C$ 开路、$L$ 短路）确定。

!!! abstract "定理 4.1（三要素公式）"
    设一阶电路在 $t\ge0$ 内拓扑不变、受恒定激励，则任何响应量满足

    $$y(t)=y(\infty)+\left[y(0^{+})-y(\infty)\right]\mathrm{e}^{-t/\tau},\qquad t\ge0,$$

    其中 $\tau$ 由换路后的 $R_{eq}$ 与储能元件给出，与 $y$ 无关。

??? note "证明"
    **要证**：任意响应量取三要素形式，且三个量对同一网络的所有 $y$ 共用。

    **已知**：(1) 网络只有一个独立储能元件，状态量 $x$ 满足 $\dot x=-x/\tau+b/\tau$，$b$ 为常数；(2) 其余响应量满足 $y=\lambda x+\mu u$；(3) $u$ 在 $t\ge0$ 内为常数。

    **第一步（化成齐次方程）**：令 $\dot x=0$ 得 $x(\infty)=b$，故 $\dot x=-\left[x-x(\infty)\right]/\tau$；令 $z=x-x(\infty)$，则 $\dot z=-z/\tau$，$z(0^{+})=x(0^{+})-x(\infty)$。

    **第二步（解齐次方程）**：由定理 3.1 的推导，$z(t)=z(0^{+})\mathrm{e}^{-t/\tau}$，即 $x(t)=x(\infty)+\left[x(0^{+})-x(\infty)\right]\mathrm{e}^{-t/\tau}$。

    **第三步（推广到任意 $y$）**：$y(\infty)=\lambda x(\infty)+\mu u$、$y(0^{+})=\lambda x(0^{+})+\mu u$，相减得 $y(0^{+})-y(\infty)=\lambda\left[x(0^{+})-x(\infty)\right]$，故 $y-y(\infty)=\lambda z$。

    **结论**：一阶电路中所有响应量共用 $\tau$，形状由初值、稳态值、时间常数决定。$\square$

用法：$0^{-}$ 图求状态量并搬到 $0^{+}$，$0^{+}$ 图与 $\infty$ 图求 $y(0^{+})$、$y(\infty)$，由换路后的 $R_{eq}$ 求 $\tau$。适用边界：拓扑与激励在 $t\ge0$ 内不变；正弦、冲激或多次开关须分段；二阶电路不能直接套用。

## 5. 二阶 RLC 电路：特征根与三种阻尼

**动机.** 两个独立储能元件给出两个自由度，状态方程是二阶的；判别式的正负把解分成两个实指数或一对共轭复数，后者就是电路中振荡的来源。

!!! abstract "定义 5.1（串联 RLC 的特征方程与阻尼参数）"
    串联 RLC 由 $R,L,C$ 与电压源 $u_S$ 组成、以 $v_C$ 为响应时，

    $$\ddot v_C+2\alpha\dot v_C+\omega_0^{2}v_C=\omega_0^{2}u_S,\qquad \alpha=\frac{R}{2L},\quad \omega_0=\frac{1}{\sqrt{LC}},\quad \zeta=\frac{\alpha}{\omega_0}=\frac{R}{2}\sqrt{\frac{C}{L}}.$$

    其中 $\alpha$ 称**阻尼系数**，$\omega_0$ 称无阻尼自然频率，$\zeta$ 称**阻尼比**（damping ratio）；右端取零得特征方程，根为 $s_{1,2}=-\alpha\pm\sqrt{\alpha^{2}-\omega_0^{2}}$。

??? note "推导"
    **目标**：上述方程与三条参数表达式。

    **已知**：(1) 定义 1.1 的元件关系；(2) 串联回路 KVL：$v_L+v_R+v_C=u_S$；(3) $i=C\dot v_C$。

    **第一步（换成 $v_C$）**：$v_R=Ri=RC\dot v_C$，$v_L=L\dot i=LC\ddot v_C$。

    **第二步（代入 KVL）**：$LC\ddot v_C+RC\dot v_C+v_C=u_S$，除以 $LC$ 得 $\ddot v_C+\frac{R}{L}\dot v_C+\frac{1}{LC}v_C=\frac{u_S}{LC}$，读出 $2\alpha=R/L$、$\omega_0^2=1/(LC)$。

    **第三步（特征根）**：右端取零，试解 $v_C=\mathrm{e}^{st}$ 得 $s^2+2\alpha s+\omega_0^2=0$，故 $s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$。

    **结论**：$\alpha=R/(2L)$、$\omega_0=1/\sqrt{LC}$、$s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$。$\square$

!!! abstract "定理 5.1（三种阻尼形态）"
    设串联 RLC 零输入，初始状态为 $v_C(0^{+})$、$i_L(0^{+})$。按 $\zeta$ 与 $1$ 的关系，解分三类：

    - 过阻尼（$\zeta>1$，即 $R>2\sqrt{L/C}$）：$s_1\ne s_2$ 为负实数，$v_C=A_1\mathrm{e}^{s_1t}+A_2\mathrm{e}^{s_2t}$，不振荡；
    - 临界阻尼（$\zeta=1$，即 $R=2\sqrt{L/C}$）：$s_{1,2}=-\alpha$ 为二重根，$v_C=(A_1+A_2t)\mathrm{e}^{-\alpha t}$；
    - 欠阻尼（$0<\zeta<1$）：$s_{1,2}=-\alpha\pm\mathrm{j}\omega_d$，$\omega_d=\sqrt{\omega_0^2-\alpha^2}=\omega_0\sqrt{1-\zeta^2}$，$v_C=\mathrm{e}^{-\alpha t}(A_1\cos\omega_dt+A_2\sin\omega_dt)$，衰减振荡。

    三种情形的 $A_1,A_2$ 由 $v_C(0^{+})$、$i_L(0^{+})$ 定出。

??? note "证明"
    **要证**：特征根的类型与零输入解的形式一一对应。

    **已知**：(1) 特征根 $s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}$（定义 5.1）；(2) 二阶常系数齐次方程的通解由特征根决定；(3) 两个初值决定两个积分常数。

    **第一步（$\zeta>1$）**：$\alpha>\omega_0$，两根为互异负实数，通解 $A_1\mathrm{e}^{s_1t}+A_2\mathrm{e}^{s_2t}$，无振荡。

    **第二步（$\zeta=1$）**：$\alpha=\omega_0$，重根 $s_{1,2}=-\alpha$，通解 $(A_1+A_2t)\mathrm{e}^{-\alpha t}$。

    **第三步（$0<\zeta<1$）**：共轭根 $-\alpha\pm\mathrm{j}\omega_d$，通解 $\mathrm{e}^{-\alpha t}(A_1\cos\omega_dt+A_2\sin\omega_dt)$，衰减振荡。

    **结论**：判别式符号决定根的类型，根的类型决定波形。$\square$

分界点 $R=2\sqrt{L/C}$ 只由 $L,C$ 决定，增大 $R$ 依次经过欠阻尼、临界、过阻尼；阻尼越大，振荡越慢、衰减越快。特征根是 [动态电路的 s 域分析](s-domain.md) 分母的零点。

## 6. 阶跃响应、冲激响应与状态变量法初步

**动机.** 换路常被理想化为 $t=0$ 加阶跃，极短极强的扰动被理想化为冲激，两者只差一次求导；写成状态方程后，这些关系就是线性系统的基本事实。

!!! abstract "定义 6.1（阶跃响应与冲激响应）"
    零状态下，单位阶跃 $\varepsilon(t)$ 与单位冲激 $\delta(t)$ 的响应分别记 $s(t)$（阶跃响应，step response）与 $h(t)$（冲激响应，impulse response）。

!!! abstract "定理 6.1（冲激响应是阶跃响应的导数）"
    线性时不变电路的零状态响应满足 $h(t)=\mathrm{d}s(t)/\mathrm{d}t$；对一阶 RC 低通（以 $v_C$ 为响应）$s(t)=\left(1-\mathrm{e}^{-t/\tau}\right)\varepsilon(t)$，故 $h(t)=\frac{1}{\tau}\mathrm{e}^{-t/\tau}\varepsilon(t)$。

??? note "推导"
    **目标**：$h=\dot s$，并由此得 RC 低通的冲激响应。

    **已知**：(1) 电路线性时不变；(2) $\varepsilon(t)=\int_{-\infty}^{t}\delta(\tau)\,\mathrm{d}\tau$；(3) 由定理 4.1，RC 低通 $s(t)=1-\mathrm{e}^{-t/\tau}$（$t\ge0$）。

    **第一步（叠加）**：由 $\varepsilon$ 是移位冲激的叠加与线性时不变性，$s(t)=\int_{0}^{t}h(\tau)\,\mathrm{d}\tau$。

    **第二步（求导）**：$\mathrm{d}s/\mathrm{d}t=h(t)$（若 $s(0^{+})\ne0$，$h$ 另含一项冲激；RC 低通无此情形）。

    **第三步（代入）**：$s(t)=1-\mathrm{e}^{-t/\tau}$ 求导得 $h(t)=\frac1\tau\mathrm{e}^{-t/\tau}$；$h(0^{+})=1/(RC)$，与 $RCv_C(0^{+})=1$ 的物理初值一致。

    **结论**：$h=\dot s$，RC 低通 $h(t)=\frac1\tau\mathrm{e}^{-t/\tau}\varepsilon(t)$。$\square$

取 $\boldsymbol{x}=[v_C\ i_L]^{\mathsf T}$，状态方程与输出方程为（$\boldsymbol{C}_o$ 为输出矩阵，以区别于电容 $C$）：

$$\dot{\boldsymbol{x}}=\boldsymbol{A}\boldsymbol{x}+\boldsymbol{B}\boldsymbol{u},\qquad \boldsymbol{y}=\boldsymbol{C}_o\boldsymbol{x}+\boldsymbol{D}\boldsymbol{u},$$

对串联 RLC 有

$$\frac{\mathrm{d}}{\mathrm{d}t}\begin{bmatrix}v_C\\ i_L\end{bmatrix}=\begin{bmatrix}0 & 1/C\\ -1/L & -R/L\end{bmatrix}\begin{bmatrix}v_C\\ i_L\end{bmatrix}+\begin{bmatrix}0\\ 1/L\end{bmatrix}u_S .$$

!!! abstract "定理 6.2（状态矩阵的特征多项式）"
    对上述 $\boldsymbol{A}$（$\boldsymbol{I}$ 为二阶单位矩阵），$\det(s\boldsymbol{I}-\boldsymbol{A})=s^{2}+\frac{R}{L}s+\frac{1}{LC}$，与定义 5.1 的特征方程逐项相同；矩阵阶数等于独立储能元件个数，初值只需给定状态向量 $\boldsymbol{x}(0^{+})$。

??? note "证明"
    **要证**：$\det(s\boldsymbol{I}-\boldsymbol{A})$ 与定义 5.1 的特征多项式一致。

    **已知**：$\boldsymbol{A}=\begin{bmatrix}0 & 1/C\\ -1/L & -R/L\end{bmatrix}$。

    **第一步**：$s\boldsymbol{I}-\boldsymbol{A}=\begin{bmatrix}s & -1/C\\ 1/L & s+R/L\end{bmatrix}$。

    **第二步**：$\det(s\boldsymbol{I}-\boldsymbol{A})=s\left(s+\frac{R}{L}\right)-\left(-\frac{1}{C}\right)\frac{1}{L}=s^2+\frac{R}{L}s+\frac{1}{LC}$。

    **第三步**：该多项式的根就是 $\boldsymbol{A}$ 的特征值，即定义 5.1 的自然频率 $s_{1,2}$。

    **结论**：$\det(s\boldsymbol{I}-\boldsymbol{A})$ 与定义 5.1 的齐次特征方程相同。$\square$

状态方程把任意高阶电路化成一阶方程组，解为

$$\boldsymbol{x}(t)=\mathrm{e}^{\boldsymbol{A}t}\boldsymbol{x}(0^{+})+\int_{0}^{t}\mathrm{e}^{\boldsymbol{A}(t-\tau)}\boldsymbol{B}\boldsymbol{u}(\tau)\,\mathrm{d}\tau,$$

第一项是零输入响应，第二项是零状态响应。

## 例题

!!! example "例 7.1（RC 充电曲线）"
    $U_S=10\ \mathrm{V}$、$R=10\ \mathrm{k\Omega}$、$C=10\ \mu\mathrm{F}$ 串联，$t=0$ 接入电源，$v_C(0^{-})=0$。求 $v_C(t)$、$i_C(t)$、$v_C$ 达到 $6\ \mathrm{V}$ 的时刻，以及电源供出的能量与电容最终储能。

??? note "解答"
    **第一步（三要素）**：$\tau=RC=0.1\ \mathrm{s}$；$v_C(0^{+})=0$、$v_C(\infty)=U_S=10\ \mathrm{V}$，故 $v_C(t)=10(1-\mathrm{e}^{-10t})\ \mathrm{V}$，$i_C=C\dot v_C=1\ \mathrm{mA}\cdot\mathrm{e}^{-10t}$。

    **第二步（时刻）**：$1-\mathrm{e}^{-10t}=0.6$，即 $\mathrm{e}^{-10t}=0.4$，$t=0.1\ln2.5\approx91.6\ \mathrm{ms}$。

    **第三步（能量与校验）**：$W_C=\frac12CU_S^2=0.5\ \mathrm{mJ}$；电源供出 $W_S=CU_S^2=1\ \mathrm{mJ}$，差出的 $0.5\ \mathrm{mJ}$ 全耗在 $R$ 上。$t=0^{+}$ 时 $v_C=0$、$i_C=1\ \mathrm{mA}$，与电容短路的 $0^{+}$ 电路一致。$\square$

!!! example "例 7.2（RLC 欠阻尼的振荡参数）"
    串联 $R=2\ \Omega$、$L=1\ \mathrm{mH}$、$C=1\ \mu\mathrm{F}$，零输入，$v_C(0^{+})=10\ \mathrm{V}$、$i_L(0^{+})=0$。求特征根、阻尼比、振荡周期与频率、每周期幅值衰减，并指出临界阻尼所需的 $R$。

??? note "解答"
    **第一步（参数）**：$\omega_0=1/\sqrt{LC}\approx3.16\times10^{4}\ \mathrm{rad/s}$，$\alpha=R/(2L)=1000\ \mathrm{s^{-1}}$，$\zeta=\alpha/\omega_0\approx0.0316<1$，属欠阻尼。

    **第二步（特征根与周期）**：$s_{1,2}=-1000\pm\mathrm{j}\,3.16\times10^{4}$，$\omega_d=\sqrt{\omega_0^2-\alpha^2}\approx3.16\times10^{4}\ \mathrm{rad/s}$；$T=2\pi/\omega_d\approx1.99\times10^{-4}\ \mathrm{s}$，$f\approx5.03\ \mathrm{kHz}$。每周期幅值乘 $\mathrm{e}^{-\alpha T}\approx0.82$。

    **第三步（临界阻尼与波形）**：$R=2\sqrt{L/C}\approx63.2\ \Omega$ 为临界阻尼，$R>63.2\ \Omega$ 为过阻尼。由 $i_L(0^{+})=0$ 得 $\dot v_C(0^{+})=0$，故 $v_C=\mathrm{e}^{-1000t}(10\cos\omega_dt+0.3165\sin\omega_dt)\ \mathrm{V}$。校验：$\omega_d\approx\omega_0$ 与 $\zeta\ll1$ 一致。$\square$

!!! example "例 7.3（三要素法求全响应）"
    $U_S=12\ \mathrm{V}$ 经 $R_1=3\ \mathrm{k\Omega}$ 接节点 A，A 与地之间并接 $C=2\ \mu\mathrm{F}$ 与 $R_2=6\ \mathrm{k\Omega}$；$R_2$ 支路的开关 S 在 $t<0$ 时断开、$t=0$ 时闭合。求 $v_C(t)$、$i_C(t)$ 与 $i_{R1}(t)$。

??? note "解答"
    **第一步（$0^{-}$ 与 $0^{+}$）**：$0^{-}$ 时 $R_2$ 支路断开、$C$ 开路，全部电流为零，故 $v_C(0^{-})=U_S=12\ \mathrm{V}$，由定理 2.1 得 $v_C(0^{+})=12\ \mathrm{V}$。

    **第二步（稳态与 $\tau$）**：$t\to\infty$ 时 $C$ 开路，$R_1,R_2$ 分压得 $v_C(\infty)=12\times\frac{6}{3+6}=8\ \mathrm{V}$；$R_{eq}=R_1\parallel R_2=2\ \mathrm{k\Omega}$，$\tau=R_{eq}C=4\ \mathrm{ms}$。

    **第三步（响应）**：$v_C(t)=8+4\mathrm{e}^{-250t}\ \mathrm{V}$（$t\ge0$）；$i_C=C\dot v_C=-2\mathrm{e}^{-250t}\ \mathrm{mA}$（取流入电容方向）；$i_{R1}(0^{+})=0$、$i_{R1}(\infty)=(12-8)/3\approx1.333\ \mathrm{mA}$，故 $i_{R1}(t)=1.333(1-\mathrm{e}^{-250t})\ \mathrm{mA}$。

    **校验**：$t=0^{+}$ 时 $R_2$ 上电压 $12\ \mathrm{V}$ 给出 $2\ \mathrm{mA}$，$R_1$ 不供电流，故全由电容放电，与 $i_C(0^{+})=-2\ \mathrm{mA}$ 一致；$t\to\infty$ 时 $v_C\to8\ \mathrm{V}$。$\square$

## 习题

1. $L=0.2\ \mathrm{H}$ 与 $R=10\ \Omega$ 串联，$t=0$ 接入 $U_S=10\ \mathrm{V}$，$i_L(0^{-})=0$。求 $\tau$、$i_L(t)$、$i_L$ 达到 $0.5\ \mathrm{A}$ 的时刻与稳态储能。
2. 串联 RLC 取 $L=1\ \mathrm{mH}$、$C=1\ \mathrm{nF}$。求临界阻尼所需的 $R$；若取 $R=1\ \mathrm{k\Omega}$，判断阻尼类型并求 $\zeta$ 与 $\omega_d$。
3. 一阶 RC 低通（$R$、$C$ 串联，以 $v_C$ 为响应）在零状态下受单位冲激电压激励。用定理 6.1 求 $h(t)$，并说明 $h(0^{+})$ 为什么等于 $\frac{1}{RC}$。

??? note "习题答案"
    **1.** $\tau=L/R=0.02\ \mathrm{s}$，$i_L(t)=1\left(1-\mathrm{e}^{-50t}\right)\ \mathrm{A}$；由 $0.5=1-\mathrm{e}^{-50t}$ 得 $t=\frac{\ln2}{50}\approx13.9\ \mathrm{ms}$；稳态 $i_L(\infty)=1\ \mathrm{A}$，储能 $w_L=\frac12Li^2=0.1\ \mathrm{J}$。

    **2.** $\omega_0=\frac{1}{\sqrt{LC}}=10^{6}\ \mathrm{rad/s}$，临界阻尼 $R=2\sqrt{L/C}=2\ \mathrm{k\Omega}$。取 $R=1\ \mathrm{k\Omega}<2\ \mathrm{k\Omega}$ 属欠阻尼，$\zeta=\frac{R}{2}\sqrt{\frac{C}{L}}=0.5$，$\omega_d=\omega_0\sqrt{1-\zeta^2}\approx8.66\times10^{5}\ \mathrm{rad/s}$。

    **3.** $s(t)=\left(1-\mathrm{e}^{-t/\tau}\right)\varepsilon(t)$ 求导得 $h(t)=\frac{1}{\tau}\mathrm{e}^{-t/\tau}\varepsilon(t)$，$\tau=RC$，故 $h(0^{+})=\frac{1}{RC}$。物理上，冲激把面积 $1$ 分给 $R$ 与 $C$：$\int u_S\,\mathrm{d}t=R\int i\,\mathrm{d}t+\int v_C\,\mathrm{d}t$，$v_C$ 有界故末项为零，又 $\int i\,\mathrm{d}t=Cv_C(0^{+})$，故 $RCv_C(0^{+})=1$。

## 相关页面

- [频率响应与谐振](frequency-resonance.md)：二阶响应的幅频与通频带，与本页阻尼比互为表里。
- [线性方程组](../../math/ode/ode-systems.md)：状态方程、矩阵指数与相平面的数学工具。
- [静电场：库仑定律、高斯定理与电势](../../physics/electromagnetism/electrostatics.md)：电容的电荷—电压关系的场论来源。
- [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](../../physics/electromagnetism/magnetostatics.md)：电感与电磁感应的场论来源。
- [电路分析](index.md)：本课程的目录与阅读顺序。

</details>

---

### 27. 模拟电子技术｜基本放大电路

- **页面**：[基本放大电路](../docs/electronics/analog/amplifier-basics.md)
- **审阅结论**：**小修**
- **选页理由**：选单元电路分析页，5 节覆盖放大概念/组态、直流通路、图解法、小信号模型与三种组态指标。
- **篇幅**：10,985 → 9,879 字符（重写后为原页的 89.9%）
- **清晰**：直流偏置与交流小信号两条通路分开讲得很清楚，图解最大摆幅与失真方向有具体数值。
- **简洁**：10,985 → 9,879 字符（89.9%），4 例 4 题；删去组态对照表后，三种组态的横向比较略弱。
- **合理**：符合模拟电子模板；推论 5.1 只证共集组态，共基公式没有给出推导或说明。
- **建议**：
  1. 恢复一张 3 行“共射/共集/共基：$A_u,R_i,R_o$ 与用途”小表，或在正文用三行列表对比。
  2. 推论 5.1 后补一句“共基公式按同样步骤（或对偶）得到”，或补一行推导，避免只证共集的缺口。

<details>
<summary>展开重写后的完整页面（199 行，9,879 字符）</summary>

# 基本放大电路

放大电路把微弱信号放大到可驱动负载的幅度。实际电路同时有直流偏置与交流信号：偏置决定工作区，小信号才携带信息。本页以分压式偏置共射电路为主线，先用直流通路定静态工作点，再用图解法看动态范围，最后用小信号模型求 $A_u$、$R_i$、$R_o$ 并推广到共集、共基；小信号分析假设器件在放大区、信号足够小，大信号由图解法处理。

!!! tip "前置与后续"
    前置：[双极型晶体管](bjt.md)、[场效应管](mosfet.md)、[二极管及其应用电路](diode.md) 的器件模型与分段线性化。
    后续：[频率响应与多级放大](frequency-response.md)、[反馈放大电路](feedback.md)、[运算放大电路](opamp.md)。
    关联：[场效应管放大电路](fet-amplifier.md) 的共源、共漏、共栅与共射、共集、共基对偶。

## 1. 放大的概念与三种组态

放大电路要从信号源少取电流、向负载提供足够电压、频带足够宽，这三项互相牵制，所以需要三种组态互补。

!!! abstract "定义 1.1（放大电路与三种组态）"
    **放大电路**（amplifier）是晶体管或场效应管加外围电阻、电容构成的二端口网络：输入端接信号源，输出端接负载，输出功率大于输入功率。放大所需能量全部来自直流电源，输入信号只起控制作用——**放大电路是能量转换器，不是能量放大器**。

    正常工作要求：偏置在放大区（发射结正偏、集电结反偏），信号能输入、输出能带动负载，且闭环不自激（见 [反馈放大电路](feedback.md)）。

    **组态**（configuration）指输入、输出回路共用哪个电极：共射（common-emitter，CE）共用发射极，共集（common-collector，CC）共用集电极，共基（common-base，CB）共用基极。

三种组态：共射电压、电流都放大但反相；共集电压略小于 $1$、同相，$R_i$ 大、$R_o$ 小；共基电压放大、同相，$R_i$ 小、频带宽。工程上分别用作增益级、缓冲级与宽带级。

!!! abstract "定义 1.2（主要指标）"
    设输入、输出小信号电压为 $u_i$、$u_o$，信号源电压为 $u_s$。**电压增益** $A_u=u_o/u_i$（源内阻计入时为 $A_{us}=u_o/u_s$，以 $20\lg|A_u|$ 的分贝值表示）；**输入电阻** $R_i$ 从输入端看入，越大信号源负担越轻；**输出电阻** $R_o$ 从输出端看入，越小带负载能力越强；**通频带** $BW=f_H-f_L$ 为上下限截止频率之差。

## 2. 直流通路与交流通路

求 Q 点看直流通路，求增益与电阻看交流通路；两条通路分开画是后续计算的前提。

!!! abstract "定义 2.1（直流通路与交流通路）"
    **直流通路**（DC path）：电容开路、电感短路、交流信号源置零后的电路，用于求 Q 点。**交流通路**（AC path）：耦合与旁路电容短路、直流电源接地后的电路，用于求增益、$R_i$、$R_o$。前提是在 Q 点附近线性化，使直流与交流可分别计算再叠加。

理想直流电源内阻为零，正、负端对交流是同一节点，故 $V_{CC}$ 在交流通路中接地；这使 $R_C$ 的一端交流接地，输出才能从集电极取出。

!!! example "例 2.1（画两种通路）"
    分压式偏置共射电路：$V_{CC}$ 经 $R_{B1}$、$R_{B2}$ 分压接基极，$R_C$ 接集电极，$R_E$ 接发射极并有旁路电容 $C_E$；输入经 $C_1$ 接基极，输出经 $C_2$ 从集电极接 $R_L$。画出直流通路与交流通路。

??? note "解答"
    直流通路：$C_1$、$C_2$、$C_E$ 开路，$R_L$ 脱离。$V_{CC}$ 经 $R_{B1}$、$R_{B2}$ 分压得 $U_{BQ}$，$R_E$ 接地，$R_C$ 接 $V_{CC}$。分压电流远大于基极电流时，$U_{BQ}\approx V_{CC}R_{B2}/(R_{B1}+R_{B2})$，发射极静态电流 $I_{EQ}\approx(U_{BQ}-U_{BE(\mathrm{on})})/R_E$，硅管 $U_{BE(\mathrm{on})}\approx0.7\ \mathrm{V}$。

    交流通路：$C_1$、$C_2$、$C_E$ 短路，$V_{CC}$ 接地；$R_{B1}\parallel R_{B2}=R_B$ 在基极与地之间，$R_C\parallel R_L=R_L'$ 在集电极与地之间，$R_E$ 被 $C_E$ 短路。旁路电容使 $R_E$ 只在直流起作用：直流稳定 Q 点，交流短路以保增益。

## 3. 图解分析法

小信号模型只描述 Q 点附近的线性关系，不能判断大信号摆幅与失真；把外电路约束画到输出特性上，用负载线确定 Q 点与动态范围。

!!! abstract "定义 3.1（直流负载线与交流负载线）"
    在输出特性曲线上，$U_{CE}=V_{CC}-I_CR_C$ 对应的直线称为**直流负载线**（DC load line），斜率为 $-1/R_C$；它与 $I_B=I_{BQ}$ 那条特性曲线的交点即 Q 点 $(U_{CEQ},I_{CQ})$。过 Q 点、斜率为 $-1/R_L'$ 的直线称为**交流负载线**（AC load line），$R_L'=R_C\parallel R_L$。因 $R_L'<R_C$，交流负载线更陡。

图解法三步：求基极静态电流 $I_{BQ}$ 并选对应曲线；作直流负载线得 Q；过 Q 作交流负载线。工作点沿交流负载线移动，坐标增量即 $i_c$、$u_{ce}$。

**交流信号的摆幅受交流负载线与坐标轴围成的线段限制**，Q 点只决定这条线段被上下分配的比例：

- **截止失真**：Q 点偏低，$i_b$ 负半周进入截止区，输出电压**顶部**被削平（共射反相，对应输入负峰）。
- **饱和失真**：Q 点偏高，$U_{CE}$ 摆到 $U_{CES}$ 附近后无法再降，输出**底部**被削平。

由此得到共射电路的最大不失真输出幅度（峰值）：

$$U_{om}=\min\left\{I_{CQ}R_L',\ U_{CEQ}-U_{CES}\right\}.$$

两项相等时摆幅最大；空载 $R_L'=R_C$ 时 $U_{CEQ}\approx(V_{CC}+U_{CES})/2$，带负载后 $R_L'$ 变小，应按两项相等重新选 Q 点。

!!! example "例 3.1（图解求最大不失真幅度）"
    $V_{CC}=12\ \mathrm{V}$，$R_C=3\ \mathrm{k\Omega}$，$R_L=3\ \mathrm{k\Omega}$，$I_{CQ}=2\ \mathrm{mA}$，$U_{CEQ}=6\ \mathrm{V}$，$U_{CES}=0.3\ \mathrm{V}$。求最大不失真输出幅度，并判断先出现哪种失真。

??? note "解答"
    $R_L'=R_C\parallel R_L=1.5\ \mathrm{k\Omega}$，两个方向的上限为

    $$I_{CQ}R_L'=2\ \mathrm{mA}\times1.5\ \mathrm{k\Omega}=3\ \mathrm{V},\qquad U_{CEQ}-U_{CES}=6-0.3=5.7\ \mathrm{V}.$$

    故 $U_{om}=3\ \mathrm{V}$（有效值约 $2.1\ \mathrm{V}$），截止方向的上限先到，先出现**截止失真**，输出顶部被削平。

## 4. 小信号模型

Q 点确定后，在 Q 点附近线性化，得到只含线性元件的交流等效电路，用于求增益与电阻。

!!! abstract "定义 4.1（双极型晶体管的小信号模型）"
    设双极型晶体管（BJT）偏置在放大区，静态电流为 $I_{BQ}$、$I_{CQ}$、$I_{EQ}$，且输入小信号 $u_{be}$ 满足 $|u_{be}|\ll U_T$。在 Q 点附近，BJT 线性化为：输入端电阻 $r_{be}$，输出端受控电流源 $\beta i_b$（$i_b$ 为基极小信号电流，方向由集电极流向发射极），忽略输出电阻 $r_{ce}$。这就是**小信号模型**（small-signal model）；$U_T=kT/q\approx26\ \mathrm{mV}$ 为热电压。模型只在 Q 点附近成立，不能用于大信号、截止或饱和。

    输入电阻为

    $$r_{be}=r_{bb}+(1+\beta)\frac{U_T}{I_{EQ}}\approx r_{bb}+(1+\beta)\frac{26\ \mathrm{mV}}{I_{EQ}},$$

    其中 $r_{bb}$ 为基区体电阻（约 $100\sim300\ \Omega$）。$r_{be}$ 随 $I_{EQ}$ 反比变化，必须先算 Q 点再算增益。

??? note "推导"
    **目标**：由发射结动态电阻 $r_e=U_T/I_{EQ}$ 导出 $r_{be}=r_{bb}+(1+\beta)U_T/I_{EQ}$。

    **已知**：放大区发射极电流 $i_e=(1+\beta)i_b$；正偏发射结 $r_e=U_T/I_{EQ}$；$u_{be}$ 等于 $r_{bb}$ 与发射结压降之和。

    **第一步**：$u_{be}=i_br_{bb}+i_er_e=i_b\left[r_{bb}+(1+\beta)r_e\right]$，故 $r_{be}=r_{bb}+(1+\beta)r_e$。

    **第二步**：代入 $r_e=U_T/I_{EQ}$ 得结论；$I_{EQ}=1\ \mathrm{mA}$ 时 $r_{be}$ 在千欧量级，$I_{EQ}$ 加倍则 $r_{be}$ 减小。

    **结论**：$r_{be}$ 随 $I_{EQ}$ 反变，交流指标必须先定 Q 点。$\square$

场效应管的小信号模型与此平行：栅极不取电流，漏源之间为受控源（跨导 $g_m$）；共源、共漏、共栅分别与共射、共集、共基对偶，见 [场效应管放大电路](fet-amplifier.md)。

## 5. 三种组态的性能指标

由定义 4.1 代入交流通路即得下列指标；以下设电容对信号短路、$r_{ce}\to\infty$，信号源内阻为 $R_s$。

!!! abstract "定理 5.1（共射放大电路的性能指标）"
    对分压式偏置共射电路，令 $R_B=R_{B1}\parallel R_{B2}$，$R_L'=R_C\parallel R_L$。在中频、小信号、$r_{ce}\to\infty$ 时，

    $$A_u=-\frac{\beta R_L'}{r_{be}},\qquad R_i=R_B\parallel r_{be},\qquad R_o\approx R_C,\qquad A_{us}=\frac{R_i}{R_i+R_s}A_u.$$

    负号表示反相；$R_o\approx R_C$ 要求 $r_{ce}\gg R_C$。

??? note "证明"
    **要证**：$A_u=-\beta R_L'/r_{be}$，$R_i=R_B\parallel r_{be}$，$R_o\approx R_C$，$A_{us}=A_uR_i/(R_i+R_s)$。

    **已知**：定义 4.1，$u_i=i_br_{be}$、$i_c=\beta i_b$；$R_B=R_{B1}\parallel R_{B2}$ 并在输入端，$R_L'=R_C\parallel R_L$ 并在输出端；$r_{ce}\to\infty$。

    **第一步**：$u_o=-i_cR_L'=-\beta i_bR_L'$，与 $u_i=i_br_{be}$ 相除得 $A_u=-\beta R_L'/r_{be}$；输入端为 $R_B\parallel r_{be}$；令 $u_i=0$ 则 $i_b=0$、受控源开路，$R_o\approx R_C$。

    **第二步**：$A_{us}=A_uR_i/(R_i+R_s)$；$R_L\to\infty$ 时 $R_L'\to R_C$，回到空载值。

    **结论**：指标由 $r_{be}$ 与外部电阻决定；$r_{ce}\to\infty$、电容短路只在中频成立。$\square$

!!! abstract "推论 5.1（共集与共基的指标）"
    仍设 $r_{ce}\to\infty$、电容短路。共射与共基取 $R_L'=R_C\parallel R_L$，共集取 $R_L'=R_E\parallel R_L$。对共集（输入加在基极、输出取自发射极），设 $R_s'=R_s\parallel R_B$，则

    $$A_u=\frac{(1+\beta)R_L'}{r_{be}+(1+\beta)R_L'}<1,\qquad R_i=R_B\parallel\left[r_{be}+(1+\beta)R_L'\right],\qquad R_o=R_E\parallel\frac{r_{be}+R_s'}{1+\beta}.$$

    共集 $A_u$ 略小于 $1$ 且同相，$R_i$ 大、$R_o$ 小，适合作缓冲级。对共基，当 $R_E\gg r_{be}/(1+\beta)$ 时

    $$A_u=+\frac{\beta R_L'}{r_{be}},\qquad R_i\approx\frac{r_{be}}{1+\beta},\qquad R_o\approx R_C.$$

    共基输入电阻小、频带宽，常与共射组成共射-共基（cascode）结构。

??? note "证明（共集）"
    **要证**：推论 5.1 中共集的 $A_u$、$R_i$、$R_o$。

    **已知**：定义 4.1；共集通路中集电极交流接地，$R_L'=R_E\parallel R_L$、$R_s'=R_s\parallel R_B$；$i_e=(1+\beta)i_b$，$r_{ce}\to\infty$。

    **第一步**：$u_o=(1+\beta)i_bR_L'$，$u_i=i_br_{be}+u_o$，得 $A_u=(1+\beta)R_L'/[r_{be}+(1+\beta)R_L']$；分母比分子多 $r_{be}$，故 $A_u<1$ 且同相。

    **第二步**：发射极电阻折算到基极乘 $(1+\beta)$，与 $r_{be}$ 串联再与 $R_B$ 并联得 $R_i$；基极回路电阻折算到发射极除以 $(1+\beta)$，与 $R_E$ 并联得 $R_o$。

    **结论**：共集 $R_i$ 大、$R_o$ 小；$R_L\to0$ 时 $A_u\to0$，$R_L\to\infty$ 时 $A_u\to1$。$\square$

共射 $R_i$ 中等、$R_o$ 偏大，共集相反，故多级放大用共射作增益级、共集作缓冲级。上述指标只在中频、小信号下成立。

## 例题

!!! example "例 6.1（共射电路的指标计算）"
    $V_{CC}=12\ \mathrm{V}$，$R_{B1}=40\ \mathrm{k\Omega}$，$R_{B2}=10\ \mathrm{k\Omega}$，$R_C=3\ \mathrm{k\Omega}$，$R_E=1.5\ \mathrm{k\Omega}$（有旁路电容），$R_L=3\ \mathrm{k\Omega}$，$\beta=50$，$r_{bb}=200\ \Omega$。求 Q 点与 $A_u$、$R_i$、$R_o$。

??? note "解答"
    **Q 点**：分压电流远大于 $I_{BQ}$，可用分压近似；取 $U_{BE(\mathrm{on})}=0.7\ \mathrm{V}$。

    $$U_{BQ}\approx V_{CC}\frac{R_{B2}}{R_{B1}+R_{B2}}=2.4\ \mathrm{V},\qquad I_{EQ}\approx\frac{U_{BQ}-U_{BE(\mathrm{on})}}{R_E}\approx1.13\ \mathrm{mA},\qquad I_{CQ}=\frac{\beta}{1+\beta}I_{EQ}\approx1.11\ \mathrm{mA},$$

    $$U_{CEQ}=V_{CC}-I_{CQ}R_C-I_{EQ}R_E\approx7.0\ \mathrm{V},$$

    工作在放大区。**小信号参数**：$r_{be}\approx1.37\ \mathrm{k\Omega}$，$R_L'=1.5\ \mathrm{k\Omega}$。

    $$A_u\approx-54.7,\qquad R_i=40\parallel10\parallel1.37\approx1.17\ \mathrm{k\Omega},\qquad R_o\approx3\ \mathrm{k\Omega}.$$

    增益约 $54.7$ 倍（$34.8\ \mathrm{dB}$）、反相，$R_i$ 主要由 $r_{be}$ 决定。若 $R_s=2\ \mathrm{k\Omega}$，$A_{us}=A_uR_i/(R_i+R_s)\approx-20.2$，增益降到约 $37\%$。

!!! example "例 6.2（射极跟随器的指标）"
    $V_{CC}=12\ \mathrm{V}$，$R_B=200\ \mathrm{k\Omega}$，$R_E=2\ \mathrm{k\Omega}$，$R_L=2\ \mathrm{k\Omega}$，$\beta=100$，$r_{bb}=200\ \Omega$，$R_s=0$。求 Q 点与 $A_u$、$R_i$、$R_o$，并说明阻抗变换作用。

??? note "解答"
    **Q 点**：$R_E$ 折算到基极乘 $(1+\beta)$，

    $$I_{BQ}=\frac{12-0.7}{200+101\times2}\ \mathrm{mA}\approx28\ \mathrm{\mu A},\qquad I_{EQ}=101I_{BQ}\approx2.84\ \mathrm{mA},\qquad U_{CEQ}=12-2.84\times2\approx6.3\ \mathrm{V},$$

    工作在放大区。**小信号参数**：$r_{be}\approx1.13\ \mathrm{k\Omega}$，$R_L'=R_E\parallel R_L=1\ \mathrm{k\Omega}$。

    $$A_u\approx\frac{101}{1.13+101}\approx0.989,\qquad R_i=200\parallel102.1\approx67.6\ \mathrm{k\Omega},\qquad R_o=2\ \mathrm{k\Omega}\parallel\frac{1.13\ \mathrm{k\Omega}}{101}\approx11\ \Omega.$$

    电压增益不足 $1$，但 $R_i$ 从共射的千欧级升到 $67.6\ \mathrm{k\Omega}$、$R_o$ 降到约 $11\ \Omega$；带负载时电流增益约 $33$ 倍，适合作缓冲级。

## 习题

1. 固定偏置共射电路 $R_B=300\ \mathrm{k\Omega}$、$r_{be}=1\ \mathrm{k\Omega}$、$R_C=3\ \mathrm{k\Omega}$、输出空载，$\beta=50$。求 $A_u$、$R_i$、$R_o$。
2. 射极跟随器电压增益小于 $1$，为什么仍称为放大电路并广泛用作缓冲级？
3. 某共射电路 $I_{CQ}=1\ \mathrm{mA}$、$U_{CEQ}=5\ \mathrm{V}$、$R_L'=2\ \mathrm{k\Omega}$、$U_{CES}=0.3\ \mathrm{V}$。求最大不失真幅度与先出现的失真。
4. 去掉例 6.1 中的 $C_E$，写出 $A_u$ 的表达式，并用该例数据说明它为什么大幅下降。

??? note "习题答案"
    **1.** $A_u=-50\times3/1=-150$（反相）；$R_i=300\parallel1\approx1.0\ \mathrm{k\Omega}$；$R_o\approx3\ \mathrm{k\Omega}$。$R_B\gg r_{be}$，增大 $R_B$ 对 $R_i$ 影响很小；要提高 $R_i$，可降低 $I_{CQ}$ 以提高 $r_{be}$，或改用共集组态。

    **2.** 放大指功率放大：射极跟随器电流增益约 $1+\beta$（带负载时仍为几十倍），功率增益大于 $1$；且 $R_i$ 大、$R_o$ 小，实现**阻抗变换**，前级只需提供很小电流，后级却能输出较大电流。

    **3.** 上限为 $I_{CQ}R_L'=2\ \mathrm{V}$ 与 $U_{CEQ}-U_{CES}=4.7\ \mathrm{V}$，取 $U_{om}=2\ \mathrm{V}$，先出现**截止失真**（输出顶部被削平）。

    **4.** 去掉 $C_E$ 后 $R_E$ 引入串联负反馈，$A_u=-\dfrac{\beta R_L'}{r_{be}+(1+\beta)R_E}$。以例 6.1 数据代入，分母增到 $1.37+51\times1.5\approx77.9\ \mathrm{k\Omega}$，$A_u\approx-0.96$，比有旁路电容时的 $-54.7$ 下降约 $57$ 倍。

## 相关页面

- 先修：[双极型晶体管](bjt.md)、[场效应管](mosfet.md)、[二极管及其应用电路](diode.md) 提供器件模型与分段线性化。
- 后续：[频率响应与多级放大](frequency-response.md)、[反馈放大电路](feedback.md)、[运算放大电路](opamp.md) 用于带宽、闭环与集成。
- 同源/对照：[场效应管放大电路](fet-amplifier.md) 与 [差分放大电路](differential-amplifier.md) 给出对偶组态与输入级。
- 应用与附录：[功率放大与直流稳压电源](power-supply.md)、[符号表](../../appendix/notation.md)
- 本区索引：[模拟电子技术](index.md) 给出阅读顺序与页面清单。

</details>

---

### 28. 数字电子技术｜组合逻辑电路

- **页面**：[组合逻辑电路](../docs/electronics/digital/combinational.md)
- **审阅结论**：**小修**
- **选页理由**：选组合逻辑方法页，覆盖逻辑抽象、编码/译码、数据选择器、加法器/比较器与竞争冒险。
- **篇幅**：10,708 → 9,548 字符（重写后为原页的 89.2%）
- **清晰**：从逻辑抽象到 MSI 器件实现再到冒险检查的流程完整，74LS138 与 MUX 的功能表配有读法。
- **简洁**：10,708 → 9,548 字符（89.2%），5 节 5 例 4 题，删去外围扩展后核心内容齐全。
- **合理**：符合数字电子模板；例 6.1 的卡诺图合并目前只用文字说明，设计题的可复核性略弱。
- **建议**：
  1. 为例 6.1 补一张 3 变量卡诺图（或完整真值表）并圈出合并项，让设计步骤可从图上复核。
  2. §5 可把静态 1 冒险的判别条件与消除方法做成两行表（条件/消除），与定理 5.1 的证明对齐。

<details>
<summary>展开重写后的完整页面（226 行，9,548 字符）</summary>

# 组合逻辑电路

组合逻辑电路没有记忆，输出只由当前输入决定。加法器、编码器、译码器、数据选择器与比较器都是组合电路，也是运算器与控制器的标准件。本页给出分析与设计流程、中规模集成器件的实现方法与竞争冒险约束。全页路线：逻辑抽象 → 真值表与化简 → 器件实现 → 约束核验。

!!! tip "前置与后续"
    前置：[逻辑函数化简](boolean-simplification.md)（卡诺图与最简与或式）、[数制、编码与逻辑代数](number-systems.md)（BCD 码、补码）。后续：[锁存器与触发器](latches.md)、[时序逻辑电路分析与设计](sequential.md)。

## 1. 组合逻辑电路与逻辑抽象

组合逻辑电路的功能完全由当前输入决定；本节先界定其结构边界，再给出分析与设计的步骤。

!!! abstract "定义 1.1（组合逻辑电路）"
    若电路任一时刻的输出只取决于该时刻的输入，与电路过去的状态无关，则称为**组合逻辑电路**（combinational logic circuit）。结构上，它不含记忆元件，且从任一输出到任一输入都不存在反馈通路。

    组合电路的一般结构是“输入变量 $\to$ 与或阵列 $\to$ 输出函数”，可用一组逻辑函数 $Y_i=f_i(X_1,\dots,X_n)$ 完整描述；反之，任何一组逻辑函数都能用组合电路实现。

    - 与**时序逻辑电路**（sequential logic circuit）的边界：后者含存储元件，输出还依赖现态，见[时序逻辑电路分析与设计](sequential.md)。

**分析**（给电路求功能）的步骤：

1. 从输入到输出逐级写出各门输出的表达式；
2. 代入并化简，得到输出关于输入的最简式；
3. 列出真值表；
4. 用自然语言说明电路功能（加法、比较、译码等）。

**设计**（给要求求电路）反向进行：

1. 逻辑抽象：确定输入、输出变量个数，并规定 $0/1$ 的含义；
2. 列真值表，不会出现的输入组合留作无关项；
3. 化简得到最简与或式或最简或与式；
4. 按可用器件变换表达式：与非-与非、或非-或非、译码器、数据选择器；
5. 画逻辑图，核对扇入、负载与竞争冒险。

逻辑抽象是最易出错的一步：变量个数与 $0/1$ 赋值不同，得到的表达式与门数就不同；应列全输入组合、把不会出现的组合留作无关项，再选使函数最简单的赋值。中规模集成（medium-scale integration，MSI）器件把与或阵列固化在芯片内，用译码器或数据选择器实现函数往往只需再加一两个门。

!!! example "例 1.1（分析一个四门电路）"
    某电路有输入 $A,B,C_i$，内部先算 $X=A\oplus B$，再令 $S=X\oplus C_i$，$Y_1=XC_i$，$Y_2=AB$，输出 $C_o=Y_1+Y_2$。分析其功能。

??? note "解答"
    **写表达式**：$S=A\oplus B\oplus C_i$，$C_o=(A\oplus B)C_i+AB$。

    **真值表归纳**：逐组代入可知 $S=1$ 当且仅当三个输入中有奇数个 $1$，$C_o=1$ 当且仅当至少两个输入为 $1$。这正是一位**全加器**（full adder）的真值表：$S$ 为本位和，$C_o$ 为高位进位；把 $C_o$ 整理得 $C_o=AB+AC_i+BC_i$。

## 2. 编码器与译码器

编码器与译码器在 $2^n$ 根信号线与 $n$ 位二进制码之间互相转换；译码器还是实现任意逻辑函数的通用器件。

!!! abstract "定义 2.1（编码器与优先编码器）"
    **编码器**（encoder）把 $2^n$ 个输入信号中有效的那一个编成 $n$ 位二进制码输出；普通编码器要求任一时刻至多一个输入有效。**优先编码器**（priority encoder）允许同时有多个输入有效，输出其中优先级最高者的编码。

    以 8 线-3 线优先编码器 74LS148 为例：$\bar I_7\sim\bar I_0$ 低电平有效、$\bar I_7$ 优先级最高；输出 $\bar Y_2\bar Y_1\bar Y_0$ 低电平有效，另有使能输入 $\bar{EI}$、使能输出 $\bar{EO}$ 与状态标志 $\bar{GS}$。

优先编码器的级联靠 $\bar{EO}$ 与 $\bar{EI}$：高位片无有效输入时 $\bar{EO}$ 输出低电平，使低位片的 $\bar{EI}$ 有效，从而扩展为 16 线或 32 线。

!!! abstract "定义 2.2（译码器）"
    **译码器**（decoder）完成编码的逆过程：把 $n$ 位输入码翻译成 $2^n$ 个输出线中唯一有效的一根。3 线-8 线译码器 74LS138 以 $A_2A_1A_0$ 为地址输入，输出低电平有效，$Y_i=\overline{m_i}$，其中 $m_i$ 是以 $A_2A_1A_0$ 为编号的最小项；它有三个使能端：$G_1$ 高电平有效，$\bar G_{2A}$、$\bar G_{2B}$ 低电平有效，全部满足时才译码。

    由于 $Y_i=\overline{m_i}$ 恰好提供了函数的全部最小项，译码器又被称作“最小项发生器”。

下表是 74LS138 的功能表（$i$ 为地址 $A_2A_1A_0$ 对应的二进制数）：

| 条件 | 输出 $Y_0\sim Y_7$ |
| :--- | :--- |
| $G_1=1$ 且 $\bar G_{2A}=\bar G_{2B}=0$，地址 $A_2A_1A_0=i$ | $Y_i=0$，其余为 $1$ |
| $G_1=0$，或 $\bar G_{2A}=1$，或 $\bar G_{2B}=1$ | 全为 $1$ |

读法：只有第一行译码，其余情况下输出全为高电平。两片 3 线-8 线译码器可扩展成 4 线-16 线：最高位地址接一片的 $\bar G_{2A}$ 和另一片的 $G_1$，低位地址并联，其余使能端接有效电平。

!!! abstract "定理 2.1（用译码器实现逻辑函数）"
    设 $F=\sum_{i\in S}m_i$ 是 $n$ 变量逻辑函数，$m_i$ 为变量 $A_{n-1}\cdots A_0$ 构成的最小项。把变量接到 $n$ 线-$2^n$ 线译码器的地址端并使能，再把下标属于 $S$ 的输出 $Y_i$ 接到一个与非门的输入端，则与非门的输出即为 $F$。

??? note "证明"
    **要证**：在译码器使能时，若 $F=\sum_{i\in S}m_i$，则 $\overline{\prod_{i\in S}Y_i}=F$。

    译码器输出满足 $Y_i=\overline{m_i}$ 且各 $Y_i$ 相互独立。把 $i\in S$ 的 $Y_i$ 送入同一与非门，由德摩根定理，

    $$\overline{\prod_{i\in S}Y_i}=\overline{\prod_{i\in S}\overline{m_i}}=\sum_{i\in S}m_i=F.$$

    与或式中的乘积已在译码器内部“译”掉，故只增加一个与非门；前提是译码器使能、与非门扇入不少于 $|S|$。$\square$

!!! example "例 2.1（用 74LS138 实现函数）"
    用一片 74LS138 和少量门实现 $F(A,B,C)=\sum m(1,2,3,5,7)$。

??? note "解答"
    **接线**：$A,B,C$ 分别接地址端 $A_2,A_1,A_0$，使能端取 $G_1=1$、$\bar G_{2A}=\bar G_{2B}=0$。$S=\{1,2,3,5,7\}$，把 $Y_1,Y_2,Y_3,Y_5,Y_7$ 接到一个 5 输入与非门，输出即 $F$。

    **比较**：用与或门实现时最简式为 $F=C+\bar{A}B$，需反相器、与门、或门各一个；译码器方案把乘积项做进芯片，但需 MSI 器件与 5 输入与非门（扇入不足时分两级，多一级延迟）。

**显示译码器**把 8421 BCD 码译成段选信号 $a\sim g$（如 7448 七段显示译码器）；选型须核对共阴/共阳与输出极性，BCD 的六个伪码可当无关项处理。

## 3. 数据选择器与数据分配器

数据选择器按地址从多路输入中选出一路，是实现多变量逻辑函数的通用器件。

!!! abstract "定义 3.1（数据选择器与数据分配器）"
    **数据选择器**（multiplexer，MUX）按地址码 $A_{n-1}\cdots A_0$ 从 $2^n$ 路输入 $D_0\sim D_{2^n-1}$ 中选出一路送到输出：

    $$Y=\sum_{i=0}^{2^n-1}m_iD_i,$$

    其中 $m_i$ 是地址端构成的最小项。**数据分配器**（demultiplexer）方向相反：把一路数据按地址码送到 $2^n$ 个输出之一，它在结构上就是一个带使能端的译码器。

!!! abstract "定理 3.1（用数据选择器实现逻辑函数）"
    (1) $2^n$ 选 1 数据选择器可实现任意 $n$ 变量函数：变量接地址端，第 $i$ 号数据端接 $F$ 在第 $i$ 个最小项处的值（$0$ 或 $1$）。
    (2) $2^{n-1}$ 选 1 数据选择器也可实现 $n$ 变量函数：$n-1$ 个变量接地址端，剩余变量 $X$ 在数据端按四种情况接 $0$、$1$、$X$ 或 $\bar X$。

??? note "证明"
    **要证**：(1) 取 $D_i=F(i)$ 时输出 $Y=F$；(2) 以 $n-1$ 个变量为地址时，每个地址下 $F$ 至多为剩余变量 $X$ 的一元函数，接 $0,1,X,\bar X$ 之一即可。

    (1) 数据选择器输出 $Y=\sum_{i=0}^{2^n-1}m_iD_i$，取 $D_i=F(i)$ 得 $Y=\sum_i m_iF(i)$，而 $F=\sum_i m_iF(i)$，故 $Y=F$。

    (2) 一元逻辑函数只有 $0,1,X,\bar X$ 四种，逐个地址接对应形式即可；两种方案只是把“常系数表”换成“含变量的表”，数据端从 $2^n$ 个减半为 $2^{n-1}$ 个。$\square$

记 $(F|_{X=1},F|_{X=0})$ 为某地址下 $F$ 在 $X=1$、$X=0$ 处的取值，则剩余变量 $X$ 的数据端接法为：

| $(F|_{X=1},F|_{X=0})$ | 数据端接法 |
| :--- | :--- |
| $(0,0)$ | $0$（接地） |
| $(1,1)$ | $1$（接高电平） |
| $(1,0)$ | $X$ |
| $(0,1)$ | $\bar X$ |

故实现 $n$ 变量函数至多只需一个反相器。

!!! example "例 3.1（用 4 选 1 数据选择器实现函数）"
    用一片 4 选 1 数据选择器实现 $F(A,B,C)=\sum m(0,1,3,4,6)$。

??? note "解答"
    以 $A,B$ 作地址 $A_1A_0$，逐个地址考察 $F$ 关于 $C$ 的取值：

    - $AB=00$：$F(000)=1$、$F(001)=1$，故 $D_0=1$；
    - $AB=01$：$F(010)=0$、$F(011)=1$，故 $D_1=C$；
    - $AB=10$：$F(100)=1$、$F(101)=0$，故 $D_2=\bar C$；
    - $AB=11$：$F(110)=1$、$F(111)=0$，故 $D_3=\bar C$。

    于是 $F$ 由一片 4 选 1 数据选择器加一个反相器（产生 $\bar C$）实现；若用与或门实现，需要三个 2 输入与门与一个 3 输入或门，且 $\bar A,\bar B,\bar C$ 都要单独产生。

## 4. 加法器与数值比较器

加法器与数值比较器是运算器的核心，都要处理进位或判定信号的传递。

!!! abstract "定义 4.1（半加器、全加器与超前进位）"
    **半加器**（half adder）只处理两个加数位：$S=A\oplus B$，$C=AB$。**全加器**再计入低位进位 $C_i$：$S=A\oplus B\oplus C_i$，$C_o=AB+AC_i+BC_i$。

    把 $n$ 个全加器串起来即得 $n$ 位加法器，串行进位（ripple carry）的最坏延迟正比于位数。**超前进位**（carry look-ahead）对第 $i$ 位加数 $A_i,B_i$ 令 $G_i=A_iB_i$（进位生成）、$P_i=A_i\oplus B_i$（进位传递），则 $C_{i+1}=G_i+P_iC_i$；逐层展开后每个 $C_i$ 都写成 $G,P$ 的与或式，进位延迟不再随位数线性增长，代价是门数与扇入增大。

**数值比较器**（magnitude comparator）比较两个二进制数的大小。4 位数值比较器 74LS85 从高位向低位判定，输出 $Y_{A>B}$、$Y_{A=B}$、$Y_{A<B}$，并留有级联输入；多片级联时低位片输出接高位片级联输入，高位片优先。

给加数取反并令最低位进位输入为 $1$，全加器阵列即可完成减法 $A-B=A+\bar B+1$。BCD 加法还需在每四位后接“加 $6$ 修正”电路：本位和大于 $9$ 或产生进位时再加 $0110$，这是[数制、编码与逻辑代数](number-systems.md)中逢十进一规则的硬件体现。

对 $n$ 位加法器，记第 $i$ 位向高位的进位为 $c_{i+1}$（$c_0$ 为最低位进位输入），则最高位进位输出 $c_n$ 与次高位进位输出 $c_{n-1}$ 异或即得溢出标志 $c_n\oplus c_{n-1}=1$。

集成加法器 74LS283 把 4 位全加器与超前进位电路做在一片芯片内，多片级联时片间进位仍串行；更高速度时用**先行进位部件**（如 74181 运算单元、74182 进位发生器）生成各级进位。

## 5. 竞争与冒险

逻辑表达式只描述稳态，而实际门电路有延迟：同一信号经不同路径到达同一门时到达时刻不同，输出可能出现短暂尖峰，这是必须在设计阶段消除的“逻辑正确、时序出错”问题。

!!! abstract "定义 5.1（竞争与冒险）"
    输入信号经不同路径到达同一门的输入端时，由于各路径延迟不等而出现的先后错位称为**竞争**（race）。竞争若使输出产生违背稳态逻辑的窄脉冲，就称为**冒险**（hazard）。输入变化前后输出应保持不变却出现尖峰的，称为**静态冒险**（static hazard）；输出本应只变化一次却变化多次的，称为**动态冒险**（dynamic hazard）。

    静态冒险又分**静态 1 冒险**（输出应为 $1$，却出现 $1\to0\to1$ 的负尖峰）与**静态 0 冒险**（输出应为 $0$，却出现 $0\to1\to0$ 的正尖峰）。

按成因分：**逻辑冒险**源于表达式结构，改变器件不改变其存在性，须加冗余项或改编码；**功能冒险**源于多个输入同时变化时必经的中间状态，最简表达式也有，只能选通或重新编码输入回避。动态冒险通常由静态冒险叠加而生。检查时固定其余变量逐个改变输入，看是否退化为 $X+\bar X$ 型；卡诺图上则看两圈是否相切。

!!! abstract "定理 5.1（静态 1 冒险的判别与消除）"
    对二级与或电路，若变量 $X$ 与其反 $\bar X$ 分别出现在乘积项 $XQ$、$\bar XR$ 中（$Q,R$ 为其余变量的乘积），且存在一组其余变量取值使 $Q=R=1$，则 $X$ 变化时可能产生静态 1 冒险；卡诺图上表现为两圈相切。消除办法是增加冗余项 $QR$，其中 $Q,R$ 是两圈除去 $X,\bar X$ 后的因子。

??? note "证明"
    **要证**：若 $F=XQ+\bar XR$ 且存在其余变量取值使 $Q=R=1$，则 $X$ 变化时输出可能出现负尖峰；加入冗余项 $QR$ 后尖峰被填平，且不改变 $F$ 的稳态逻辑。

    当 $Q=R=1$ 时 $F\equiv1$。设 $X$ 由 $1$ 变 $0$：项 $XQ$ 经延迟 $t_1$ 由 $1$ 变 $0$，项 $\bar XR$ 经延迟 $t_2$ 由 $0$ 变 $1$；若 $t_1<t_2$，则 $t_1$ 到 $t_2$ 之间两项同时为 $0$，输出出现负尖峰。延迟的相对大小决定尖峰是否出现。

    增加冗余项后 $F=XQ+\bar XR+QR$。当 $Q=R=1$ 时 $QR=1$，与 $X$ 无关，把 $t_1$ 到 $t_2$ 之间的缺口填平，输出恒为 $1$；当 $Q,R$ 不全为 $1$ 时 $QR=0$，故 $XQ+\bar XR+QR=XQ+\bar XR$，不改变稳态逻辑。$\square$

消除冒险的四类手段：

- **增加冗余项**：按定理 5.1 补第三个圈，代价是多一个与门与或门的一路输入；
- **取样选通**：用选通脉冲在信号稳定后送出输出，代价是产生选通时序；
- **加滤波电容**：输出端并联小电容平滑尖峰，代价是减慢边沿；
- **改进输入编码**：改用格雷码使每次只变一位，代价是编码转换电路。

!!! example "例 5.1（静态 1 冒险的消除）"
    判断 $F=A\bar C+BC$ 是否存在静态冒险，若存在给出消除后的表达式。

??? note "解答"
    **判别**：令 $A=B=1$，则 $F=\bar C+C\equiv1$；取 $X=C$，则 $Q=B=1$、$R=A=1$，满足定理 5.1 的条件，故存在静态 1 冒险。

    **消除**：加冗余项 $AB$，得 $F=A\bar C+BC+AB$；$A=B=1$ 时 $AB=1$，输出恒为 $1$，尖峰被填平，且 $A,B$ 取其他组合时 $AB=0$，不改变函数值。

## 例题

!!! example "例 6.1（三人表决器设计）"
    设计一个三人表决电路：三人各有一票，赞成输出 $1$，两人及以上赞成则决议通过。要求给出最简式，并分别用与非门与 74LS138 实现。

??? note "解答"
    **逻辑抽象**：输入 $A,B,C$ 分别表示三人的态度（$1$ 赞成），输出 $Y$ 表示决议（$1$ 通过）；$Y=1$ 当且仅当至少两个输入为 $1$。

    **真值表与化简**：$Y=\sum m(3,5,6,7)$，卡诺图上三个 2 格圈分别给出 $AB$、$AC$、$BC$，故 $Y=AB+AC+BC$。

    **与非门实现**：$Y=\overline{\overline{AB}\cdot\overline{AC}\cdot\overline{BC}}$，用三个 2 输入与非门和一个 3 输入与非门，共四个门、两级延迟。

    **译码器实现**：$A,B,C$ 接 74LS138 的地址端 $A_2,A_1,A_0$，使能端取 $G_1=1$、$\bar G_{2A}=\bar G_{2B}=0$，把 $Y_3,Y_5,Y_6,Y_7$ 送入一个 4 输入与非门，输出即 $Y$。

    **检查**：$Y$ 的相邻 $1$ 格对（$m_3,m_7$ 属于 $BC$，$m_5,m_7$ 属于 $AC$，$m_6,m_7$ 属于 $AB$）均在同一圈内，故单变量变化时无静态 1 冒险。

## 习题

1. 写出 4 位超前进位加法器中 $C_4$ 关于 $G_0\sim G_3$、$P_0\sim P_3$、$C_0$ 的展开式，并说明它与串行进位相比在延迟与门数上的差别。
2. 用一片 74LS138 和与非门实现 $F(A,B,C)=\sum m(1,2,4,7)$，写出连线方案。
3. 用 4 选 1 数据选择器实现 $F(A,B,C)=\sum m(2,3,5,7)$，求四个数据端的接法。
4. 判断 $F=AB+\bar AC$ 是否存在静态冒险，若存在给出消除后的表达式。

??? note "习题答案"
    **1.** $C_1=G_0+P_0C_0$，$C_2=G_1+P_1G_0+P_1P_0C_0$，$C_3=G_2+P_2G_1+P_2P_1G_0+P_2P_1P_0C_0$，$C_4=G_3+P_3G_2+P_3P_2G_1+P_3P_2P_1G_0+P_3P_2P_1P_0C_0$。串行进位最坏延迟约 $4$ 级门；超前进位由 $G,P$ 的两级与或网络产生，允许大扇入时延迟与位数近似无关，代价是门数与扇入随位数增长。

    **2.** $A,B,C$ 接 $A_2,A_1,A_0$，$G_1=1$、$\bar G_{2A}=\bar G_{2B}=0$，把 $Y_1,Y_2,Y_4,Y_7$ 送 4 输入与非门即得 $F$；该函数是三位奇校验函数（$F=A\oplus B\oplus C$）。

    **3.** 以 $A,B$ 为地址：$AB=00$ 时 $D_0=0$；$AB=01$ 时 $D_1=1$；$AB=10$ 时 $D_2=C$；$AB=11$ 时 $D_3=C$。

    **4.** 令 $B=C=1$，$F=A+\bar A\equiv1$，存在静态 1 冒险。增加冗余项 $BC$ 得 $F=AB+\bar AC+BC$，在 $B=C=1$ 时输出恒为 $1$，尖峰被覆盖。

## 相关页面

- 先修：[逻辑函数化简](boolean-simplification.md)、[数制、编码与逻辑代数](number-systems.md)
- 后续：[锁存器与触发器](latches.md)、[时序逻辑电路分析与设计](sequential.md)
- 拓展：[计数器与寄存器](counters.md)、[半导体存储器与可编程逻辑](memory.md)、[硬件描述语言与数字系统设计](hdl.md)

</details>

---

### 29. 信号与系统｜连续时间傅里叶变换

- **页面**：[连续时间傅里叶变换](../docs/electronics/signals/ctft.md)
- **审阅结论**：**小修**
- **选页理由**：选傅里叶类变换页，6 节从周期极限到收敛/变换对、性质、卷积/调制、周期信号变换、微分方程与滤波。
- **篇幅**：13,410 → 12,051 字符（重写后为原页的 89.9%）
- **清晰**：动机段把变换对、性质与系统响应串成一条线，例 7.1–7.3 覆盖积分、微分方程与滤波。
- **简洁**：13,410 → 12,051 字符（89.9%），删去重复的 $e^{-a|t|}$ 表格条目与独立分贝定义，总体紧凑。
- **合理**：符合信号与系统模板；但定理 2.1、3.1、5.1、6.2 没有折叠证明/推导，且分贝/波特图定义被压缩掉，读者会遇到未定义的 dB。
- **建议**：
  1. 用一个小定义或注释恢复 dB 与波特图（$20\log_{10}|H|$、-3 dB、20/40 dB/dec），因为 §6 的滤波器与斜率都在使用它。
  2. 在定理 2.1、3.1 后明确“可由定义直接验证”并至少示范一条（如时移/频移或卷积定理）；定理 5.1、6.2 也补折叠推导或引用前文结论。

<details>
<summary>展开重写后的完整页面（241 行，12,051 字符）</summary>

# 连续时间傅里叶变换

周期信号的傅里叶级数把频谱限制在等间隔谐波上；让周期 $T\to\infty$，离散求和过渡为连续积分，得到连续时间傅里叶变换。本页给出收敛条件、基本变换对、性质、卷积与相乘定理，最后讨论微分方程系统的频率响应、群时延与滤波。离散时间与采样见相邻页。

!!! tip "前置与后续"
    前置：[周期信号的傅里叶级数](fourier-series.md)、[LTI 系统与卷积](lti-convolution.md)、[信号与系统基本概念](basic-concepts.md)；后续：[离散时间傅里叶变换](dtft.md)、[采样与重建](sampling.md)、[拉普拉斯变换](laplace.md)、[动态电路的 s 域分析](../circuits/s-domain.md)。

## 1. 从周期信号到非周期信号

**动机.** 周期为 $T$ 的信号只有 $\omega=k\omega_0$ 上的谐波；把 $T$ 拉长，谱线越来越密，而 $T$ 乘系数是稳定包络，极限即连续频谱。

!!! abstract "定理 1.1（由周期极限得到傅里叶变换对）"
    设 $x(t)$ 只在一有限区间内非零，以周期 $T$ 延拓为 $\tilde x$，$|t|<T/2$ 时 $\tilde x=x$，$\omega_0=2\pi/T$。当 $T\to\infty$ 时，$\tilde x$ 的级数过渡为

    $$x(t)=\frac1{2\pi}\int_{-\infty}^{\infty}X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega,\qquad X(\mathrm{j}\omega)=\int_{-\infty}^{\infty}x(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t.$$

??? note "推导"
    **要证**：$\tilde x$ 的级数在 $T\to\infty$ 时成为上述积分表示。

    **已知**：$\tilde x(t)=\sum_ka_k\mathrm{e}^{\mathrm{j}k\omega_0t}$，$a_k=\frac1T\int_{-T/2}^{T/2}\tilde x(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t$；$|t|<T/2$ 时 $\tilde x=x$，区间外 $x=0$。

    **第一步（延拓积分区间）**：$a_k=\frac1T\int_{-\infty}^{\infty}x(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t=\frac1TX(\mathrm{j}k\omega_0)$。

    **第二步（配成黎曼和）**：$\tilde x(t)=\frac1{2\pi}\sum_kX(\mathrm{j}k\omega_0)\mathrm{e}^{\mathrm{j}k\omega_0t}\omega_0$。

    **第三步（取极限）**：$T\to\infty$ 时 $\omega_0\to0$，右端为 $\frac1{2\pi}\int X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$ 的黎曼和；固定 $t$ 且 $T>2|t|$ 时 $\tilde x(t)=x(t)$。

    **结论**：积分是谐波求和的极限。$\square$

## 2. 定义、收敛与基本变换对

**动机.** 极限给出一对积分公式；积分是否存在取决于可积性，反变换又有能量与逐点两种收敛。

!!! abstract "定义 2.1（连续时间傅里叶变换对）"
    对信号 $x(t)$，称

    $$X(\mathrm{j}\omega)=\int_{-\infty}^{\infty}x(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t,\qquad x(t)=\frac1{2\pi}\int_{-\infty}^{\infty}X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$$

    为**傅里叶变换对**，$X$ 称频谱；前式分析、后式综合，记 $x(t)\leftrightarrow X(\mathrm{j}\omega)$。因子 $1/(2\pi)$ 来自 $\omega_0=2\pi/T$。

!!! abstract "定理 2.1（存在性、收敛与基本变换对）"
    (1) 绝对可积 $\int|x(t)|\,\mathrm{d}t<\infty$ 时，$X$ 有界连续；
    (2) 平方可积 $\int|x(t)|^2\,\mathrm{d}t<\infty$ 时，逆变换按能量收敛；
    (3) 满足狄利克雷（Dirichlet）条件（分段连续、分段光滑、绝对可积）时，逆变换在连续点等于 $x$、跳变点等于左右极限平均。
    基本变换对：
    - $\delta(t)\leftrightarrow1$，$1\leftrightarrow2\pi\delta(\omega)$；
    - $\mathrm{e}^{-at}u(t)\leftrightarrow\frac{1}{a+\mathrm{j}\omega}$（$\operatorname{Re}a>0$）；
    - 矩形脉冲（$|t|<T_1$ 为 1）$\leftrightarrow\frac{2\sin(\omega T_1)}{\omega}$；
    - $\cos\omega_0t\leftrightarrow\pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]$，$u(t)\leftrightarrow\frac1{\mathrm{j}\omega}+\pi\delta(\omega)$。

    含 $\delta(\omega)$ 的项来自直流或周期分量（信号不绝对可积），变换按广义函数理解；平方可积只保证能量收敛。

## 3. 傅里叶变换的性质

**动机.** 把信号拆成移位、伸缩、微分、共轭后，频谱可由已知变换读出。

!!! abstract "定理 3.1（基本性质）"
    设 $x(t)\leftrightarrow X(\mathrm{j}\omega)$、$y(t)\leftrightarrow Y(\mathrm{j}\omega)$，则
    - 线性：$ax(t)+by(t)\leftrightarrow aX(\mathrm{j}\omega)+bY(\mathrm{j}\omega)$；
    - 时移：$x(t-t_0)\leftrightarrow\mathrm{e}^{-\mathrm{j}\omega t_0}X(\mathrm{j}\omega)$；
    - 共轭：$x^*(t)\leftrightarrow X^*(-\mathrm{j}\omega)$，实信号满足 $X(-\mathrm{j}\omega)=X^*(\mathrm{j}\omega)$；
    - 微分：$x'(t)\leftrightarrow\mathrm{j}\omega X(\mathrm{j}\omega)$；
    - 积分：$\int_{-\infty}^{t}x(\tau)\,\mathrm{d}\tau\leftrightarrow\frac{X(\mathrm{j}\omega)}{\mathrm{j}\omega}+\pi X(0)\delta(\omega)$；
    - 尺度：$x(at)\leftrightarrow\frac1{|a|}X(\mathrm{j}\omega/a)$（$a\ne0$）；
    - 对偶：$X(\mathrm{j}t)\leftrightarrow2\pi x(-\omega)$。

!!! abstract "定理 3.2（帕斯瓦尔定理）"
    若 $x$ 平方可积，则

    $$\int_{-\infty}^{\infty}|x(t)|^2\,\mathrm{d}t=\frac1{2\pi}\int_{-\infty}^{\infty}|X(\mathrm{j}\omega)|^2\,\mathrm{d}\omega,$$

    总能量为 $|X|^2/(2\pi)$ 的频率积分，$|X|^2$ 称**能量谱密度**。

??? note "证明"
    **要证**：$\int|x(t)|^2\,\mathrm{d}t=\frac1{2\pi}\int|X(\mathrm{j}\omega)|^2\,\mathrm{d}\omega$。

    **已知**：反变换 $x(t)=\frac1{2\pi}\int X(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}\,\mathrm{d}\omega$，取共轭得 $x^*(t)$ 的表示；$x$ 平方可积，积分次序可交换。

    **第一步（用共轭表示）**：由 $|x|^2=xx^*$ 得 $\int|x|^2\,\mathrm{d}t=\frac1{2\pi}\int x(t)\big[\int X^*(\mathrm{j}\omega)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}\omega\big]\mathrm{d}t$。

    **第二步（交换次序）**：交换 $t$ 与 $\omega$ 的积分，内层对 $t$ 的积分正是 $X(\mathrm{j}\omega)$。

    **第三步（合并）**：故 $\int|x|^2\,\mathrm{d}t=\frac1{2\pi}\int X^*(\mathrm{j}\omega)X(\mathrm{j}\omega)\,\mathrm{d}\omega=\frac1{2\pi}\int|X|^2\,\mathrm{d}\omega$。

    **结论**：能量在时域与频域一致。$\square$

## 4. 卷积性质与相乘性质

**动机.** LTI 输出是输入与冲激响应的卷积；频域中卷积变成逐频点乘法，时域相乘产生频域卷积，对应调制与频谱搬移。

!!! abstract "定理 4.1（卷积性质）"
    设 $y=(x*h)(t)$，各变换存在。则

    $$Y(\mathrm{j}\omega)=X(\mathrm{j}\omega)H(\mathrm{j}\omega),$$

    其中 $H(\mathrm{j}\omega)$ 是 $h$ 的傅里叶变换，称**频率响应**（frequency response）。

??? note "推导"
    **要证**：$y=x*h$ 的傅里叶变换等于 $X(\mathrm{j}\omega)H(\mathrm{j}\omega)$。

    **已知**：$y(t)=\int x(\tau)h(t-\tau)\,\mathrm{d}\tau$，时移性质 $h(t-\tau)\leftrightarrow\mathrm{e}^{-\mathrm{j}\omega\tau}H(\mathrm{j}\omega)$，可交换积分次序。

    **第一步（代入交换）**：$Y(\mathrm{j}\omega)=\int x(\tau)\big[\int h(t-\tau)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t\big]\mathrm{d}\tau$。

    **第二步（用时移）**：内层为 $\mathrm{e}^{-\mathrm{j}\omega\tau}H(\mathrm{j}\omega)$，故 $Y(\mathrm{j}\omega)=H(\mathrm{j}\omega)\int x(\tau)\mathrm{e}^{-\mathrm{j}\omega\tau}\,\mathrm{d}\tau$。

    **第三步（识别）**：积分即 $X(\mathrm{j}\omega)$，故 $Y(\mathrm{j}\omega)=H(\mathrm{j}\omega)X(\mathrm{j}\omega)$。

    **结论**：卷积化为乘积。$\square$

!!! abstract "定理 4.2（相乘/调制性质）"
    设 $r(t)=s(t)p(t)$，各变换存在。则

    $$R(\mathrm{j}\omega)=\frac1{2\pi}\int S(\mathrm{j}(\omega-\eta))P(\mathrm{j}\eta)\,\mathrm{d}\eta,$$

    特别地，$s(t)\cos\omega_0t\leftrightarrow\frac12[S(\mathrm{j}(\omega-\omega_0))+S(\mathrm{j}(\omega+\omega_0))]$。

??? note "推导"
    **要证**：时域相乘对应频域卷积。

    **已知**：$S(\mathrm{j}\omega)=\int s(t)\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t$，$P$ 同理；$r=sp$；$S,P$ 绝对可积，可交换积分次序。

    **第一步（代入交换）**：$R(\mathrm{j}\omega)=\frac1{2\pi}\int P(\mathrm{j}\eta)\big[\int s(t)\mathrm{e}^{-\mathrm{j}(\omega-\eta)t}\,\mathrm{d}t\big]\mathrm{d}\eta$。

    **第二步（识别）**：方括号内为 $S(\mathrm{j}(\omega-\eta))$，故 $R$ 是 $S$ 与 $P$ 的卷积除以 $2\pi$。

    **第三步（特例）**：$p=\cos\omega_0t$ 时 $P$ 为 $\pm\omega_0$ 处两根面积 $\pi$ 的冲激，即得两份平移各乘 $\frac12$。

    **结论**：时域相乘对应频域卷积。$\square$

## 5. 周期信号的傅里叶变换

**动机.** 周期信号不绝对可积；但其级数是复指数的线性组合，每个复指数对应频域冲激。

!!! abstract "定理 5.1（周期信号的傅里叶变换）"
    设 $x(t)=\sum_{k=-\infty}^{\infty}a_k\mathrm{e}^{\mathrm{j}k\omega_0t}$ 是周期为 $T$ 的信号，$\omega_0=2\pi/T$，$a_k=\frac1T\int_Tx(t)\mathrm{e}^{-\mathrm{j}k\omega_0t}\,\mathrm{d}t$。则

    $$X(\mathrm{j}\omega)=2\pi\sum_{k=-\infty}^{\infty}a_k\delta(\omega-k\omega_0).$$

    特别地，周期冲激串 $\sum_k\delta(t-kT)\leftrightarrow\omega_0\sum_k\delta(\omega-k\omega_0)$；由 $\mathrm{e}^{\mathrm{j}\omega_0t}\leftrightarrow2\pi\delta(\omega-\omega_0)$ 与线性性叠加得到。

## 6. 微分方程、频率响应与滤波

**动机.** 把 $x(t)=\mathrm{e}^{\mathrm{j}\omega t}$、$y(t)=H(\mathrm{j}\omega)\mathrm{e}^{\mathrm{j}\omega t}$ 代入常系数线性微分方程，方程变成代数方程；由 $H(\mathrm{j}\omega)$ 的模与相位可读出增益、时延与失真。

!!! abstract "定理 6.1（由微分方程得到频率响应）"
    设稳定 LTI 系统满足 $\sum_{k=0}^{N}a_ky^{(k)}=\sum_{k=0}^{M}b_kx^{(k)}$，则

    $$H(\mathrm{j}\omega)=\frac{\sum_{k=0}^{M}b_k(\mathrm{j}\omega)^k}{\sum_{k=0}^{N}a_k(\mathrm{j}\omega)^k}=\frac{Y(\mathrm{j}\omega)}{X(\mathrm{j}\omega)}.$$

    分母是特征多项式在 $s=\mathrm{j}\omega$ 处的值；稳定要求分母的根全在左半平面且最高阶系数非零。

??? note "推导"
    **要证**：频率响应是两个 $(\mathrm{j}\omega)$ 多项式之比，系数取自微分方程。

    **已知**：系统稳定，$Y=HX$；微分性质 $y^{(k)}\leftrightarrow(\mathrm{j}\omega)^kY$，$x$ 同理；系统满足上述方程。

    **第一步（取变换）**：$\sum a_k(\mathrm{j}\omega)^kY=\sum b_k(\mathrm{j}\omega)^kX$。

    **第二步（代入 $Y=HX$）**：在 $X(\mathrm{j}\omega)\ne0$ 的频点消去 $X$，得题述 $H(\mathrm{j}\omega)$。

    **第三步（补全）**：$X=0$ 的孤立频点由连续延拓补上；分母在 $s=\mathrm{j}\omega$ 上非零由稳定保证。

    **结论**：系数直接取自微分方程。$\square$

!!! abstract "定义 6.1（幅度响应、相位响应与群时延）"
    写 $H(\mathrm{j}\omega)=|H(\mathrm{j}\omega)|\mathrm{e}^{\mathrm{j}\phi(\omega)}$，$|H|$ 为**幅度响应**（增益），$\phi$ 为**相位响应**。若 $\phi(\omega)=-\omega t_0$，输出是输入延时 $t_0$ 的副本，无失真；**群时延**（group delay）定义为

    $$\tau(\omega)=-\frac{\mathrm{d}\phi(\omega)}{\mathrm{d}\omega},$$

    即中心频率为 $\omega$ 的窄带信号的公共延时。$|H|=1$ 的系统称全通系统，只改变相位；非线性相位造成波形失真。

!!! abstract "定义 6.2（理想频率选择性滤波器）"
    理想低通滤波器是 $H(\mathrm{j}\omega)=1$（$|\omega|\le\omega_c$）、$0$（$|\omega|>\omega_c$）；其 $h(t)=\sin(\omega_ct)/(\pi t)$ 非因果，不能实时实现。实际滤波器用波纹 $\delta_1,\delta_2$、边缘频率 $\omega_p,\omega_s$ 与过渡带描述。

!!! abstract "定理 6.2（一阶与二阶连续时间系统）"
    一阶系统 $\tau y'+y=x$（$\tau>0$）有 $H(\mathrm{j}\omega)=\frac{1}{1+\mathrm{j}\omega\tau}$、$h(t)=\frac1\tau\mathrm{e}^{-t/\tau}u(t)$；$\omega=1/\tau$ 是折转频率（$-3\,\mathrm{dB}$，分贝按 $20\log_{10}|H|$ 计），高频每十倍频程下降 $20\,\mathrm{dB}$。
    二阶系统 $y''+2\zeta\omega_ny'+\omega_n^2y=\omega_n^2x$ 有

    $$H(\mathrm{j}\omega)=\frac{\omega_n^2}{(\mathrm{j}\omega)^2+2\zeta\omega_n(\mathrm{j}\omega)+\omega_n^2};$$

    $0<\zeta<1$ 欠阻尼（振铃、超量），$\zeta=1$ 临界阻尼，$\zeta>1$ 过阻尼；高频每十倍频程衰减 $40\,\mathrm{dB}$；$\zeta<\sqrt2/2$ 时 $|H|$ 在 $\omega_{\max}=\omega_n\sqrt{1-2\zeta^2}$ 处有峰值 $1/(2\zeta\sqrt{1-\zeta^2})$。

理想低通 $h(t)$ 非因果，实际滤波器只能截断或低阶近似，截断在截止附近产生振铃；波纹、过渡带与延时不能同时压小。虚轴上有极点时 $H$ 只在广义函数意义下存在。

## 例题

!!! example "例 7.1（双边指数信号的傅里叶变换）"
    求 $x(t)=\mathrm{e}^{-a|t|}$（$a>0$）的傅里叶变换，并用对称性检查结果。

    ??? note "解答"
        **解**：分两段积分，

        $$X(\mathrm{j}\omega)=\int_{-\infty}^{0}\mathrm{e}^{at}\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t+\int_{0}^{\infty}\mathrm{e}^{-at}\mathrm{e}^{-\mathrm{j}\omega t}\,\mathrm{d}t=\frac1{a-\mathrm{j}\omega}+\frac1{a+\mathrm{j}\omega}=\frac{2a}{a^2+\omega^2}.$$

        $x$ 实且偶，结果实且偶；又 $X(0)=2/a=\int x\,\mathrm{d}t$。$\square$

!!! example "例 7.2（由微分方程求频率响应与冲激响应）"
    稳定 LTI 系统满足 $y''+4y'+3y=x'+2x$。求 $H(\mathrm{j}\omega)$ 与 $h(t)$。

    ??? note "解答"
        **解**：两边取傅里叶变换，$[(\mathrm{j}\omega)^2+4\mathrm{j}\omega+3]Y=(\mathrm{j}\omega+2)X$，故

        $$H(\mathrm{j}\omega)=\frac{\mathrm{j}\omega+2}{(\mathrm{j}\omega+1)(\mathrm{j}\omega+3)}=\frac{1/2}{\mathrm{j}\omega+1}+\frac{1/2}{\mathrm{j}\omega+3}.$$

        由 $\mathrm{e}^{-at}u(t)\leftrightarrow1/(a+\mathrm{j}\omega)$ 逐项反变换得 $h(t)=\frac12(\mathrm{e}^{-t}+\mathrm{e}^{-3t})u(t)$；且 $H(0)=2/3=\int_0^\infty h\,\mathrm{d}t$。$\square$

!!! example "例 7.3（理想低通滤波器对周期冲激串的频谱裁剪）"
    周期冲激串 $x(t)=\sum_k\delta(t-kT)$ 通过截止频率为 $\omega_c$ 的理想低通滤波器，设 $N\omega_0<\omega_c<(N+1)\omega_0$，$\omega_0=2\pi/T$。求输出并解释有限带宽的效果。

    ??? note "解答"
        **解**：由定理 5.1，$X(\mathrm{j}\omega)=\omega_0\sum_k\delta(\omega-k\omega_0)$。理想低通只保留 $|k|\le N$ 的谱线，故 $Y(\mathrm{j}\omega)=\omega_0\sum_{k=-N}^{N}\delta(\omega-k\omega_0)$，反变换得

        $$y(t)=\frac{\omega_0}{2\pi}\sum_{k=-N}^{N}\mathrm{e}^{\mathrm{j}k\omega_0t}=\frac1T\sum_{k=-N}^{N}\mathrm{e}^{\mathrm{j}k\omega_0t},$$

        结果带限周期；带宽越大越接近冲激串，但截断级数在冲激附近振荡、仅在广义函数意义收敛。理想低通需无限带宽，实际滤波会损失细节并振铃。$\square$

## 习题

1. 求 $x(t)=\mathrm{e}^{-2t}u(t)-\mathrm{e}^{-3t}u(t)$ 的傅里叶变换，并写出 $X(0)$。
2. 求 $X(\mathrm{j}\omega)=\frac{1}{(1+\mathrm{j}\omega)(2+\mathrm{j}\omega)}$ 的反变换。
3. 设 $x(t)$ 带限于 $|\omega|<\omega_m$，令 $r(t)=x(t)\cos\omega_0t$。写出 $R(\mathrm{j}\omega)$，说明如何用理想低通从 $r(t)$ 恢复 $x(t)$。

??? note "习题答案"
    **1.** 由线性性与 $\mathrm{e}^{-at}u(t)\leftrightarrow1/(a+\mathrm{j}\omega)$，

    $$X(\mathrm{j}\omega)=\frac1{2+\mathrm{j}\omega}-\frac1{3+\mathrm{j}\omega}=\frac{1}{(2+\mathrm{j}\omega)(3+\mathrm{j}\omega)},\qquad X(0)=\frac16.$$

    **2.** 部分分式 $\frac1{(1+\mathrm{j}\omega)(2+\mathrm{j}\omega)}=\frac1{1+\mathrm{j}\omega}-\frac1{2+\mathrm{j}\omega}$，反变换得 $x(t)=(\mathrm{e}^{-t}-\mathrm{e}^{-2t})u(t)$。

    **3.** 由定理 4.2，$R(\mathrm{j}\omega)=\frac12[S(\mathrm{j}(\omega-\omega_0))+S(\mathrm{j}(\omega+\omega_0))]$。再乘 $2\cos\omega_0t$ 得 $x+x\cos2\omega_0t$，频谱保留 $S$ 并在 $\pm2\omega_0$ 多出两份；$\omega_0>\omega_m$ 时不重叠，用截止 $\omega_m$、增益 $1$ 的理想低通即恢复 $x(t)$。

## 相关页面

- [周期信号的傅里叶级数](fourier-series.md)：本页的周期极限来自该页。
- [LTI 系统与卷积](lti-convolution.md)：卷积定理在此推导。
- [离散时间傅里叶变换](dtft.md)：离散时间的平行理论。
- [采样与重建](sampling.md)：用于推出采样频谱。
- [拉普拉斯变换](laplace.md)：把变换推广到 $s$ 平面与收敛域。
- [积分变换方法与 Green 函数](../../math/math-physics/integral-transform.md)：数学侧的同一变换与反演。
- [系统函数与频率响应](../analog/system-functions.md)：电路中的 $H(\mathrm{j}\omega)$ 与滤波实现。

</details>

---

### 30. 数据结构｜串与模式匹配

- **页面**：[串与模式匹配](../docs/cs/ds/string-matching.md)
- **审阅结论**：**通过**
- **选页理由**：选算法—正确性页，覆盖串存储、BF、next/nextval、KMP、线性时间证明与应用。
- **篇幅**：12,106 → 10,617 字符（重写后为原页的 87.7%）
- **清晰**：BF 与 KMP 的失配动作、next 的 border 含义和复杂度证明都可追踪，例 6.1 的 next 表比原页更易读。
- **简洁**：12,106 → 10,617 字符（87.7%），5 节 3 例 4 题，删去重复叙述后更干净。
- **合理**：符合数据结构模板；还修正了原页 BF 上界与 KMP 成功后指针的两处不精确表述。
- **建议**：
  1. 代码使用 `SString` 的 `ch/length` 成员，但页内未给结构定义；在第一个代码块前补一句“定长顺序串，下标从 1 起”即可。
  2. §5 应用列出 4 类场景，略带扩展；如果目标是最小知识点页，可缩为“查找替换 + 环状 DNA + 词法分析”三条，其余放相关页面。

<details>
<summary>展开重写后的完整页面（224 行，10,617 字符）</summary>

# 串与模式匹配

串是元素限定为字符的线性表；查找替换、词法扫描与序列比对都要在主串中定位模式串。BF（Brute-Force）算法失配时回溯主串指针，最坏时间为 $\mathcal{O}(nm)$；KMP（Knuth–Morris–Pratt）算法用模式自身的重复结构构造 next 函数，使主串指针只前进不回退，把匹配时间降到 $\mathcal{O}(n+m)$。本页给出串的存储与基本操作、BF 与 KMP 的流程、next 与 nextval 的定义与正确性证明；更多内容见[字符串匹配](../algo/topics/string.md)与[词法分析与有穷自动机](../compiler/lexer.md)。

!!! tip "前置与后续"
    前置：[数组与广义表](array-generalized-list.md)、[栈、队列、链表与根树](elementary-ds.md)、[渐进记号与算法分析](../algo/asymptotics.md)。后续：[字符串匹配](../algo/topics/string.md)（Z 函数、AC 自动机、后缀结构）、[词法分析与有穷自动机](../compiler/lexer.md)。

## 1. 串的逻辑结构与存储表示

串上的操作大多面向整体（求子串、比较、连接、定位、替换），因此通常用连续的字符数组或分块的链表存储。

!!! abstract "定义 1.1（串、子串与模式）"
    设字符集为 $\Sigma$。**串**（string）是 $\Sigma$ 上字符的有限序列，记作 $S=s_1s_2\cdots s_n$，$n$ 为串长；长度为 $0$ 的串称为**空串**。串中任意个连续字符组成的子序列称为**子串**，包含该子串的串称为**主串**；模式匹配中待查找的子串 $T$ 称为**模式**（pattern）。本页字符序号从 $1$ 起，$S[i..j]$ 表示第 $i$ 到第 $j$ 个字符组成的子串，$|S|$ 为串长。

空串与空格串不同：空串长度为 $0$，空格串由一个或多个空格组成、长度大于 $0$。三种存储结构按布局与代价比较如下：

| 存储结构 | 布局 | 取舍 |
| :--- | :--- | :--- |
| 定长顺序存储 | 字符数组 `ch[1..MaxLen]`，`ch[0]` 存长度或串尾放 `\0` | 随机访问 $\mathcal{O}(1)$；容量固定，超长须截断或报错 |
| 堆分配存储 | 指针 `ch` 与长度 `length`，按需分配 | 长度可变、随机访问 $\mathcal{O}(1)$；需显式释放 |
| 块链存储 | 每块若干字符加 `next`，尾块用 `#` 补齐 | 插删方便、无长度上限；按位置访问需逐块查找 |

!!! abstract "定义 1.2（串的基本操作）"
    串的基本操作包括 `StrAssign`、`StrCopy`、`StrLength`、`Concat`、`SubString`、`Index`、`StrInsert`、`StrDelete`、`Replace` 与 `StrCompare`，依次为赋值、复制、求长、连接、求子串、定位、插入、删除、替换与字典序比较。`Index(S,T,pos)` 返回 $T$ 在 $S$ 中从 `pos` 起第一次出现的位置，不存在时返回 $0$；`StrCompare` 逐字符比较，前缀较短者更小；约定 `pos` 越界或 $T$ 为空串时返回 $0$。

这些操作依赖存储结构：`SubString`、`Concat` 需分配并复制字符，时间为结果串长度；`StrCompare` 的比较次数不超过 $\min(|S|,|T|)$。

## 2. 朴素匹配：BF 算法

BF 算法从 `pos` 开始逐一尝试每个起点：指针 `i`、`j` 扫描主串与模式，相等则同时后移，不等则令 `i` 回到本趟起点的下一个位置、`j` 回到 $1$。

```c
int Index_BF(SString S, SString T, int pos) {
    int i = pos, j = 1;
    while (i <= S.length && j <= T.length) {
        if (S.ch[i] == T.ch[j]) { ++i; ++j; }
        else { i = i - j + 2; j = 1; }
    }
    if (j > T.length) return i - T.length;
    return 0;
}
```

失配时 `i = i - j + 2` 的来历是：本趟起点 $i-j+1$ 加一，即主串指针回退了 $j-1$ 位。循环结束时若 `j > T.length` 则返回匹配起点 `i - T.length`，否则（`i > S.length`）所有起点已试过，返回 $0$。

!!! abstract "定理 2.1（BF 的正确性与最坏时间）"
    设主串 $S[1..n]$、模式 $T[1..m]$ 且 $m\le n$。`Index_BF(S,T,pos)` 返回 $T$ 在 $S$ 中从 `pos` 起第一次出现的位置，不存在时返回 $0$；比较次数不超过 $nm$，最坏时间为 $\mathcal{O}(nm)$；$m\le n/2$ 时 $S=a^{n-1}b$、$T=a^{m-1}b$ 达到 $(n-m+1)m=\Theta(nm)$ 次。

??? note "证明"
    **要证**：`Index_BF` 返回正确位置；比较次数不超过 $nm$；存在需要 $\Theta(nm)$ 次比较的实例。

    **已知**：每趟尝试固定一个起点，从左到右逐字符比较；成功时 $j>m$，失败时起点加一。

    **第一步（终止与正确性）**：每轮迭代或使 `j` 加一、或使起点 $i-j+1$ 加一（`j` 重置为 $1$），两者有界，故循环终止。算法按起点递增逐趟比较 $S[s..s+m-1]$ 与 $T[1..m]$，首次全部相等的起点即所求，全部失败则返回 $0$。

    **第二步（上界）**：起点至多 $n$ 个，每个至多比较 $m$ 次，故比较次数不超过 $nm$，时间为 $\mathcal{O}(nm)$。

    **第三步（下界实例）**：取 $S=a^{n-1}b$、$T=a^{m-1}b$ 且 $m\le n/2$。前 $n-m$ 个起点都在末字符失配、各比较 $m$ 次；起点 $n-m+1$ 匹配成功，再比较 $m$ 次；总次数 $(n-m+1)m=\Theta(nm)$。

    **结论**：BF 正确，最坏时间为 $\mathcal{O}(nm)$，$m\le n/2$ 时达到 $\Theta(nm)$。$\square$

!!! example "例 2.1（BF 的最坏情况）"
    设 $S=\text{aaaaab}$、$T=\text{aab}$，统计从位置 $1$ 开始匹配的比较次数。

??? note "解答"
    共有 $n-m+1=4$ 个起点。前三个起点上模式前两个字符匹配、第三个字符失配，每趟 $3$ 次；起点 $4$ 上 $S[4..6]=\text{aab}=T$，比较 $3$ 次成功。总比较次数为 $4\times 3=12=(n-m+1)m$，正是定理 2.1 中 $m\le n/2$ 的 $\Theta(nm)$ 实例。

## 3. next 函数与 nextval

!!! abstract "定义 3.1（next 函数）"
    设模式 $T=t_1t_2\cdots t_m$，下标从 $1$ 开始。**next 函数**定义为

    $$\mathrm{next}[1]=0,\qquad \mathrm{next}[j]=\max\{k\mid 1<k<j,\ t_1\cdots t_{k-1}=t_{j-k+1}\cdots t_{j-1}\}\quad(2\le j\le m),$$

    当集合为空时取 $\mathrm{next}[j]=1$。等价地，令 $B(j)$ 为 $T[1..j]$ 的最长 border（最长的真前缀兼后缀）长度、不存在时为 $0$，则 $\mathrm{next}[j]=B(j-1)+1$。

next 的含义是：模式第 $j$ 个字符失配时，下一步应与主串当前字符比较的模式位置；`next[j]=0` 表示连第一个字符也不匹配，需把主串指针后移一位。它与[字符串匹配](../algo/topics/string.md) 的前缀函数 $\pi$ 只差编号：$\mathrm{next}[j]=\pi[j-1]+1$（$j\ge2$）。next 只由模式决定，预处理只需一次。

### 3.1 next 的递推计算

按定义逐项求 next 要试探多个候选 border。`GetNext` 用 border 的嵌套关系递推：已知 `next[1..i]` 后，`j` 指向当前候选的比较位置，相等则前移并写出 `next[i+1]`，不等则沿 next 退到更短候选。

```c
void GetNext(SString T, int next[]) {
    int i = 1, j = 0;
    next[1] = 0;
    while (i < T.length) {
        if (j == 0 || T.ch[i] == T.ch[j]) { ++i; ++j; next[i] = j; }
        else j = next[j];
    }
}
```

循环从 `i=1, j=0` 开始，依次写出 `next[2..m]`。`j==0` 时不能访问 `T.ch[0]`，代码用短路求值跳过比较，得 `next[i+1]=1`。下标从 $1$ 起；若用 $0$ 起下标，习惯写作 `next[0]=-1`。

!!! abstract "定理 3.1（GetNext 的正确性与线性时间）"
    对任意模式 $T[1..m]$，`GetNext` 写出的 `next[1..m]` 与定义 3.1 一致，总时间为 $\mathcal{O}(m)$，空间为 $\Theta(m)$。

??? note "证明"
    **要证**：`GetNext` 写出的每个 `next[i]` 等于定义 3.1 的值，且总迭代次数为 $\mathcal{O}(m)$。

    **已知**：循环不变式：`next[1..i]` 已正确求出，且 $T[1..j-1]=T[i-j+1..i-1]$（$j=0$ 时两端为空）；初值满足，`next[1]=0`。$j>0$ 时记 $b=j-1$，它是 $T[1..i-1]$ 的 border 长度。

    **第一步（候选链）**：由 $T[1..b]$ 同时是 $T[1..i-1]$ 的前缀与后缀，短于 $b$ 的 border 与 $T[1..b]$ 的 border 一一对应，故比 $b$ 短的最长候选为 $B(b)$，对应比较位置 $\mathrm{next}[j]$；`j=next[j]` 按长度递减枚举候选，不漏掉可被 $t_i$ 延伸的 border。

    **第二步（正确性与终止）**：若 $j>0$ 且 $t_i=t_j$，则 $T[1..j]=T[i-j+1..i]$ 是 $T[1..i]$ 长度 $j$ 的 border；若有更长 border $r>j$，则 $r-1$ 是 $T[1..i-1]$ 的 border，按第一步已被比较过且 $t_i\ne t_r$，但 $r$ 为 border 要求 $t_r=t_i$，矛盾，故 $B(i)=j$、`next[i+1]=j+1`。若 `j=0`，所有候选都不能延伸，$B(i)=0$、`next[i+1]=1`。每次迭代使 `i` 加一或 `j` 严格减小，循环终止。

    **第三步（时间）**：`i` 至多增加 $m-1$ 次；`j` 每次增加都伴随 `i` 增加，故增加至多 $m-1$ 次，而它从 $0$ 出发、只在增加时变大，减小次数不超过增加次数，总迭代为 $\mathcal{O}(m)$。

    **结论**：`GetNext` 正确算出 `next[1..m]`，时间为 $\mathcal{O}(m)$。$\square$

### 3.2 nextval 的修正

!!! abstract "定义 3.2（nextval 修正）"
    在 next 的基础上定义 `nextval`：`nextval[1]=0`；对 $j>1$，若 $t_j=t_{\mathrm{next}[j]}$，则 `nextval[j]=nextval[next[j]]`，否则 `nextval[j]=next[j]`。

若 $t_j=t_{\mathrm{next}[j]}$，失配后让 `j` 退到 `next[j]` 仍会比较同一字符，`nextval` 跳过这次比较；换成 `nextval` 不影响正确性，只减少比较次数。

## 4. KMP 匹配算法与线性时间证明

KMP 让主串指针 `i` 只前进不回退，失配时按 next 跳转 `j`；若 `j` 退到 $0$，则同时推进 `i` 与 `j`，从下一个主串字符重新开始。

```c
int Index_KMP(SString S, SString T, int pos) {
    int i = pos, j = 1;
    while (i <= S.length && j <= T.length) {
        if (j == 0 || S.ch[i] == T.ch[j]) { ++i; ++j; }
        else j = next[j];
    }
    if (j > T.length) return i - T.length;
    return 0;
}
```

`j==0` 时不存在 `T[0]`，不能比较 `S.ch[i]` 与 `T.ch[j]`；代码用短路求值统一执行 `++i; ++j;`，相当于把主串推进一位、`j` 置为 $1$，漏掉该分支会越界访问 `T[0]`。

!!! abstract "定理 4.1（KMP 的正确性与运行时间）"
    设主串 $S[1..n]$、模式 $T[1..m]$，`Index_KMP` 用定义 3.1 的 next 数组从 `pos` 开始匹配；以 $j>m$ 结束时返回的 $i-m$ 是从 `pos` 起 $T$ 第一次出现的位置，返回 $0$ 则不存在匹配。主循环为 $\mathcal{O}(n)$，总时间为 $\mathcal{O}(n+m)$，额外空间为 $\mathcal{O}(m)$。

??? note "证明"
    **要证**：返回位置正确且不遗漏匹配起点；主循环时间为 $\mathcal{O}(n)$，总时间为 $\mathcal{O}(n+m)$。

    **已知**：循环开始前 `i=pos, j=1`，不变量为 $T[1..j-1]=S[i-j+1..i-1]$；失配时 `j=next[j]`，`j=0` 时执行 `++i, ++j`。

    **第一步（不变量与终止）**：初态 $j=1$，两边为空；字符相等时 `i`、`j` 同增，等式两边同增一个字符，仍成立。失配时令 $j'=\mathrm{next}[j]$：$j'>0$ 时 $j'-1$ 是 $T[1..j-1]$ 的 border 长度，取 $T[1..j-1]=S[i-j+1..i-1]$ 的后缀得 $T[1..j'-1]=S[i-j'+1..i-1]$；$j'=0$ 时下一轮 `++i, ++j` 使 $j=1$，两边为空。每次迭代或 `i` 加一（不超过 $n+1$）或 `j` 严格减小，故循环终止。

    **第二步（正确与不遗漏）**：若以 $j>m$ 结束，刚比较完 $S[i-m..i-1]=T[1..m]$，故 $i-m$ 是匹配起点；起点 $s=i-j+1$ 匹配时不变、失配时严格增大，故先报告最靠前的匹配。设在 $(i,j)$ 处失配、起点 $s$，跳转后起点 $s'=s+j-\mathrm{next}[j]$；若 $s+t$（$1\le t<j-\mathrm{next}[j]$）是匹配起点，则由已匹配段 $S[s..s+j-2]=T[1..j-1]$ 得 $T[1..j-1-t]=T[t+1..j-1]$，即 $T[1..j-1]$ 有长 $j-1-t>\mathrm{next}[j]-1$ 的 border，与 $\mathrm{next}[j]-1=B(j-1)$ 矛盾。故跳过的起点都非匹配起点，当前起点又被失配排除，循环因 `i>n` 结束时无匹配。

    **第三步（时间）**：`i` 每次只加 $1$，至多增加 $n-\mathrm{pos}+1$ 次；`j` 每次增加都伴随 `i` 增加，故增加至多 $n$ 次，而回退严格减小 `j`，总回退不超过总增加；加上定理 3.1 的 $\mathcal{O}(m)$ 预处理，总时间为 $\mathcal{O}(n+m)$。

    **结论**：KMP 返回正确位置，总时间为 $\mathcal{O}(n+m)$。$\square$

两种算法的代价与适用场合对比如下：

| 项目 | BF | KMP |
| :--- | :--- | :--- |
| 预处理 | 无 | $\mathcal{O}(m)$ 求 next |
| 主串指针 `i` | 失配时回退 | 只前进，不回退 |
| 最坏时间 | $\mathcal{O}(nm)$ | $\mathcal{O}(n+m)$ |
| 额外空间 | $\mathcal{O}(1)$ | $\mathcal{O}(m)$ |

- KMP 的线性时间来自 `i` 不回退：`i` 只扫一遍，模式回退由 next 摊销，还可流式处理。
- 模式很短或文本随机时 BF 常数更小；`nextval` 只减少比较次数，不改变渐近复杂度。

## 5. 串操作与模式匹配的应用

`Index` 的模式匹配是 `Replace` 等串操作的基础，也决定了以下应用的做法与代价：

- **文本编辑与查找替换**：`Replace` 反复调用 `Index` 定位，再用 `StrDelete`、`StrInsert` 替换；插入后从新位置继续查找，避免对替换串再次匹配。多模式查询改用[字符串匹配](../algo/topics/string.md) 中的 Trie 与 AC 自动机。
- **环状病毒 DNA 检测**：病毒串（长度 $m$）为环状、人的 DNA（长度 $n$）为线性；把病毒串复制为长 $2m$，取其 $m$ 个长度 $m$ 的窗口分别匹配，任一命中即判感染，BF 为 $\mathcal{O}(nm^2)$，KMP 为 $\mathcal{O}(m(n+m))$。
- **词法分析**：next 是模式自带的状态表，读入字符后沿匹配边前进或沿失配边回退；把状态与字符的转移预先算表即得 KMP 自动机，用查表代替按需回退。见[词法分析与有穷自动机](../compiler/lexer.md)。
- **哈希法**：比较窗口与模式的哈希值，散列均匀时期望 $\mathcal{O}(n+m)$，但没有 KMP 的最坏情况保证，见[散列表](hash.md)。

KMP 处理的是**精确模式**：不支持通配符与正则表达式；需要一处匹配多个字符时，通常先构造有穷自动机，再用类似 next 的失配转移。

## 例题

!!! example "例 6.1（next 与 nextval 的计算）"
    求模式 $T=\text{"abaabcac"}$ 的 next 与 nextval 数组。

??? note "解答"
    按定义 3.1、3.2 逐个计算，结果如下（如 $T[1..5]=\text{abaab}$ 的最长 border 为 $\text{ab}$，故 `next[6]=3`；$j=3$ 时 $t_3=t_1$，故 `nextval[3]=0`）：

    | $j$ | $T[j]$ | `next[j]` | `nextval[j]` |
    | :--- | :--- | :--- | :--- |
    | 1 | a | 0 | 0 |
    | 2 | b | 1 | 1 |
    | 3 | a | 1 | 0 |
    | 4 | a | 2 | 2 |
    | 5 | b | 2 | 1 |
    | 6 | c | 3 | 3 |
    | 7 | a | 1 | 0 |
    | 8 | c | 2 | 2 |

!!! example "例 6.2（KMP 的匹配过程）"
    用 KMP 在 $S=\text{"ababcababa"}$ 中查找 $T=\text{"ababa"}$，求首次匹配位置，并说明指针 `i`、`j` 的移动。

??? note "解答"
    先求 next：`next[1..5] = [0,1,1,2,3]`。`S[1..4] = T[1..4] = abab`，比较 `S[5] = c` 与 `T[5] = a` 失配，此时 `i=5, j=5`。

    令 `j=next[5]=3`，与 `T[3] = a` 仍失配；再令 `j=next[3]=1` 仍失配；令 `j=next[1]=0`，执行 `++i, ++j` 得 `i=6, j=1`。随后 `S[6..10] = ababa` 与 $T$ 完全匹配，结束时 `i=11, j=6`，返回 $i-m=6$，`i` 从未回退。

## 习题

1. 求模式 $T=\text{"aabaabaaa"}$ 的 next 数组与 nextval 数组。
2. 设计算法，用 KMP 返回模式 $T$ 在 $S$ 中的全部出现位置（允许重叠），并分析时间复杂度。
3. 比较定长顺序存储、堆分配存储与块链存储三种串表示，并说明块链存储中尾块用 `#` 补齐的作用。
4. 证明：模式 $T[1..m]$ 的每个 border 都是它最长 border 的 border；并据此说明 `next` 的链 $\mathrm{next}[j],\mathrm{next}[\mathrm{next}[j]],\dots$ 恰好枚举了 $T[1..j-1]$ 的所有 border 长度加一。

??? note "习题答案"
    **1.** `next[1..9] = [0,1,2,1,2,3,4,5,6]`；按定义 3.2 逐项比较，`nextval[1..9] = [0,0,2,0,0,2,0,0,6]`。

    **2.** 输出 $i-m$ 后令 $j=B(m)+1$（把 next 扩充到第 $m+1$ 项时即取此值）继续，使已匹配的最长 border 仍与主串后缀对齐，从而允许重叠；无真 border 则 $j=1$。不能把 `j` 置为 $1$，否则漏掉重叠出现。`i` 只前进，总时间 $\mathcal{O}(n+m)$。

    **3.** 定长顺序存储访问快但容量固定；堆分配存储长度可变、访问 $\mathcal{O}(1)$，但需动态分配与释放；块链存储插删方便、无长度上限，但按位置访问需逐块查找、每块有指针开销。尾块补 `#` 使每块字符数固定，便于按块定位与比较。

    **4.** 设 $b=B(i)$ 是 $T[1..i]$ 的最长 border，$r<b$ 是任一 border。由 $T[1..b]=T[i-b+1..i]$，$T[1..b]$ 的长 $r$ 后缀为 $T[b-r+1..b]=T[i-r+1..i]=T[1..r]$，故 $r$ 是 $T[1..b]$ 的 border。对 $i=j-1$ 反复应用：border 长度依次为 $B(j-1),B(B(j-1)),\dots$，各加一正是 `next` 的链。

## 相关页面

- 先修：[数组与广义表](array-generalized-list.md)、[栈、队列、链表与根树](elementary-ds.md)、[渐进记号与算法分析](../algo/asymptotics.md)
- 后续：[字符串匹配](../algo/topics/string.md)（Z 函数、AC 自动机、后缀结构）
- 应用：[词法分析与有穷自动机](../compiler/lexer.md)、[散列表](hash.md)（字符串哈希）
- 对照：[整数结构与外存搜索：二进制 trie 与 B 树](morin-integer-external.md)、[动态规划](../algo/dp.md)（编辑距离）

</details>

---

### 31. 算法｜动态规划

- **页面**：[动态规划](../docs/cs/algo/dp.md)
- **审阅结论**：**小修**
- **选页理由**：选设计范式页，6 节覆盖 DP 定义、钢条切割、状态与递推、正确性、复杂度与失效边界。
- **篇幅**：10,952 → 9,779 字符（重写后为原页的 89.3%）
- **清晰**：钢条切割作为最小原型，状态设计三原则、正确性判据与压维顺序都讲得具体，失效边界有最长路径反例。
- **简洁**：10,952 → 9,779 字符（89.3%），3 例 4 题，压缩了重复的复杂度说明。
- **合理**：符合算法模板；导语说“矩阵链、LCS、背包与区间 DP”，但 §3 的实际四类中“区间型”只用矩阵链代表，未见一般区间 DP 状态。
- **建议**：
  1. 在 §3 增加一小段一般区间 DP 的状态定义与转移（如 $dp[l][r]$ 枚举分点），或在导语把“区间 DP”改为“区间型（矩阵链）”。
  2. 0-1 背包目前只有定义与转移、无独立算例；可在 §3 定义 3.3 后补一个 3 物品小例，或把它留在习题并标注。

<details>
<summary>展开重写后的完整页面（203 行，9,779 字符）</summary>

# 动态规划

动态规划（dynamic programming，DP）与分治同属“把问题拆成子问题”的范式，区别在于它把子问题的解**记录并复用**，把指数时间的朴素递归压成多项式时间。本页以钢条切割为最小原型，用矩阵链、最长公共子序列、背包与区间 DP 说明状态设计，再给出正确性判据、优化与失效边界。

!!! tip "前置与后续"
    前置：[递归式与主定理](recurrences.md)、[渐进记号与算法分析](asymptotics.md)。
    后续：[贪心算法](greedy.md)、[全源最短路径](graph/apsp.md)。
    对照：[分治法](divide-conquer.md)（子问题互不重叠的范式）。

## 1. 范式与适用条件

动态规划不是某一个算法，而是一类算法的设计框架。它的适用性由两个性质刻画：问题能拆成结构相同的子问题（最优子结构），且子问题在递归过程中被反复遇到（重叠子问题）。

!!! abstract "定义 1.1（动态规划）"
    用动态规划求解最优化问题分四步：

    1. 刻画最优解的**结构**；
    2. 递归地**定义**最优解的值；
    3. **自底向上**计算最优值（或自顶向下记忆化）；
    4. 由计算过程**构造**出一个最优解。

    描述子问题的参数称为**状态**（state）。若状态确定后，后续决策只依赖状态本身、不依赖到达它的路径，就称该状态满足**无后效性**（no after-effect）。第 3 步是全部效率的来源：它把递归树中重复的结点合并成表中的一个格子。

!!! abstract "定义 1.2（最优子结构与重叠子问题）"
    若问题的最优解由相关子问题的最优解组合而成，称问题具有**最优子结构**（optimal substructure）。若递归求解时同一个子问题被多次遇到，称子问题**重叠**（overlapping subproblems）。

    分治适用于子问题互不相交的场合；动态规划适用于子问题重叠的场合，用记忆化或填表把每个子问题只算一次。

最优子结构不自动成立，反例见第 6 节；状态空间稀疏时优先用记忆化，转移规整或需压维时优先填表。

## 2. 最小原型：钢条切割

**钢条切割**（rod cutting）是最小的例子，它同时具备最优子结构与重叠子问题。

!!! abstract "定义 2.1（钢条切割）"
    给定长度 $n$ 的钢条与价格表 $p_1,\dots,p_n$（$p_i$ 为长度 $i$ 的价格），$r_n$ 表示最大收益。

最优方案的第一刀把钢条切成 $i$ 与 $n-i$，余下部分必须按最优方案处理，于是

$$r_n=\max_{1\le i\le n}\left(p_i+r_{n-i}\right),\qquad r_0=0.$$

若直接按此式递归，$n=4$ 时就要重复计算 $r_2$，一般的调用树共有 $2^{n-1}$ 个叶子，运行时间指数级。自底向上依次计算 $r_1,r_2,\dots,r_n$，每个 $r_j$ 枚举 $j$ 种切法，总时间 $\Theta(n^2)$、空间 $\Theta(n)$；记录每个 $r_j$ 取到最大值时的 $i$（记作 $s_j$），就能沿 $s_j$ 回溯出具体切割方案。

**递归式给出正确性，填表顺序给出复杂度**。

## 3. 状态与递推式

设计状态时抓住三条：**完备**（含后续决策所需的全部信息）、**不冗余**（不重复记录可由其他维度推出的量）、**可转移**（依赖形成有向无环图）。下面按阶段型、区间型、序列型与容量型依次给出四类问题。

**装配线调度**是阶段型状态的原型：两条装配线各有 $n$ 个工位，工位耗时 $a_{i,j}$、跨线转移耗时 $t_{i,j}$、进入与离开耗时 $e_i,x_i$。令 $f_{i,j}$ 为到达线 $i$ 第 $j$ 个工位的最短时间，则 $f_{1,j}=\min(f_{1,j-1}+a_{1,j},\ f_{2,j-1}+t_{2,j-1}+a_{1,j})$，$f_{2,j}$ 对称，初值 $f_{i,1}=e_i+a_{i,1}$，答案为 $\min(f_{1,n}+x_1,\ f_{2,n}+x_2)$；状态 $2n$ 个、每个常数次转移，总时间 $\Theta(n)$。

**矩阵链乘法**。给定矩阵链 $A_1A_2\cdots A_n$，$A_i$ 的维数为 $p_{i-1}\times p_i$；不同加括号方式的标量乘法次数可能相差一个数量级。令 $m[i,j]$ 为计算子链 $A_i\cdots A_j$ 所需的最少标量乘法次数，枚举最后一次乘法在 $k$ 处分裂，得

$$m[i,j]=\min_{i\le k<j}\left\{m[i,k]+m[k+1,j]+p_{i-1}p_kp_j\right\},\qquad m[i,i]=0.$$

转移只依赖长度更短的子区间，故按长度递增填表；该递推成立的前提是下面的最优子结构。

!!! abstract "定理 3.1（矩阵链乘法的最优子结构）"
    设 $A_i\cdots A_j$ 的一个最优加括号方案在 $k$ 处分裂成 $A_i\cdots A_k$ 与 $A_{k+1}\cdots A_j$。则这两个子链在该方案中的加括号方式分别是它们各自的最优解。

??? note "证明"
    **要证**：最优方案中左右两个子链的加括号方式各自最优，即左子链代价为 $m[i,k]$、右子链代价为 $m[k+1,j]$，都不能再降低。

    反证。若 $A_i\cdots A_k$ 存在乘法次数更少的加括号方式，把它替换进原方案、其余部分保持不变（记该方式在左子链上的代价为 $m'[i,k]<m[i,k]$），则新方案的总代价为

    $$m'[i,k]+m[k+1,j]+p_{i-1}p_kp_j<m[i,k]+m[k+1,j]+p_{i-1}p_kp_j,$$

    与 $m[i,j]$ 的最优性矛盾，故左子链必须最优；右子链同理。反之，在每个分点 $k$ 处拼接两个子链的最优方案，正好覆盖枚举的全部取法。

    **结论**：最优方案的子链必取最优，递推式枚举最后一步不重不漏。$\square$

!!! example "例 3.1（三个矩阵的两种括号）"
    设 $A_1$ 为 $10\times 100$、$A_2$ 为 $100\times 5$、$A_3$ 为 $5\times 50$，比较两种加括号方式的代价。

??? note "解答"
    $(A_1A_2)A_3$：先算 $A_1A_2$ 需 $10\cdot 100\cdot 5=5000$，得到 $10\times 5$ 矩阵，再乘 $A_3$ 需 $10\cdot 5\cdot 50=2500$，合计 $7500$。

    $A_1(A_2A_3)$：先算 $A_2A_3$ 需 $100\cdot 5\cdot 50=25000$，得到 $100\times 50$ 矩阵，再乘 $A_1$ 需 $10\cdot 100\cdot 50=50000$，合计 $75000$。

    两者相差 $10$ 倍，故 $m[1,3]=7500$，最优方案是 $(A_1A_2)A_3$。

**最优二叉搜索树**。给定有序关键字 $k_1<\cdots<k_n$、查询概率 $p_i$ 与失败查询概率 $q_0,\dots,q_n$，要求构造一棵期望查询代价最小的二叉搜索树。一次成功查询的代价为 $1+\mathrm{depth}(k_i)$（结点深度加一），故总期望代价为

$$\sum_{i=1}^{n}p_i\left(1+\mathrm{depth}(k_i)\right)+\sum_{i=0}^{n}q_i\,\mathrm{depth}(d_i).$$

令 $e[i,j]$ 为关键字 $k_i..k_j$ 连同失败区间 $d_{i-1}..d_j$ 构成的子树的最小期望代价，$w(i,j)=\sum_{t=i}^{j}p_t+\sum_{t=i-1}^{j}q_t$ 为该区间的总概率，则枚举根 $r$ 得

$$e[i,j]=\min_{i\le r\le j}\left\{e[i,r-1]+e[r+1,j]+w(i,j)\right\},\qquad e[i,i-1]=q_{i-1}.$$

加 $w(i,j)$ 是因为子树的每个结点深度都增加一层，期望代价多出区间总概率；它与矩阵链共用“区间状态 + 枚举切点”的骨架，最后一项由合并代价换成区间总概率。

**石子合并**。$n$ 堆石子排成一列，第 $i$ 堆重量为 $A_i$，每次只能合并相邻两堆，代价为两堆重量之和，求合并成一堆的最小总代价。令 $f[l][r]$ 为把 $A_l..A_r$ 合并为一堆的最小代价，$S(l,r)=\sum_{t=l}^{r}A_t$，则

$$f[l][r]=\min_{l\le k<r}\left\{f[l][k]+f[k+1][r]+S(l,r)\right\},\qquad f[l][l]=0.$$

答案为 $f[1][n]$。区间 DP 的共同特征是把“最后一次操作”作为分点：石子合并的最后一次合并、矩阵链的最后一次乘法、最优二叉搜索树的根，都是把区间切成两段的那一步。

**最长公共子序列**。给定序列 $X=\langle x_1,\dots,x_m\rangle$ 与 $Y=\langle y_1,\dots,y_n\rangle$，求二者最长公共子序列（longest common subsequence，LCS）的长度。记 $X_i=\langle x_1,\dots,x_i\rangle$、$Y_j=\langle y_1,\dots,y_j\rangle$，令 $c[i,j]$ 为 $X_i$ 与 $Y_j$ 的 LCS 长度，则

$$c[i,j]=\begin{cases}0, & \min(i,j)=0,\\ c[i-1,j-1]+1, & x_i=y_j,\\ \max\left(c[i-1,j],\ c[i,j-1]\right), & x_i\ne y_j.\end{cases}$$

!!! abstract "定理 3.2（LCS 的前缀性质）"
    设 $X_i=\langle x_1,\dots,x_i\rangle$、$Y_j=\langle y_1,\dots,y_j\rangle$。若 $x_i=y_j$，则 $X_i$ 与 $Y_j$ 的任一 LCS 都以 $x_i$ 结尾，且 $c[i,j]=c[i-1,j-1]+1$；若 $x_i\ne y_j$，则 $c[i,j]=\max\left(c[i-1,j],c[i,j-1]\right)$。

??? note "证明"
    **要证**：$x_i=y_j$ 时 $c[i,j]=c[i-1,j-1]+1$ 且 $X_i$ 与 $Y_j$ 的任一 LCS 都以 $x_i$ 结尾；$x_i\ne y_j$ 时 $c[i,j]=\max\left(c[i-1,j],c[i,j-1]\right)$。

    先设 $x_i=y_j$。若某个 LCS $Z$ 不以 $x_i$ 结尾，把 $x_i$ 接在 $Z$ 末尾仍是公共子序列（$x_i=y_j$ 是两序列的末位），长度增加 $1$，与 $Z$ 最长矛盾。设 $Z$ 的长度 $|Z|=k=c[i,j]$，则 $Z$ 的前 $k-1$ 位同时是 $X_{i-1}$ 与 $Y_{j-1}$ 的公共子序列，得 $c[i-1,j-1]\ge k-1$，即 $c[i,j]\le c[i-1,j-1]+1$；反过来把 $X_{i-1},Y_{j-1}$ 的 LCS 接上 $x_i$，得长度 $c[i-1,j-1]+1$ 的公共子序列，故 $c[i,j]\ge c[i-1,j-1]+1$。两式合并即 $c[i,j]=c[i-1,j-1]+1$。

    再设 $x_i\ne y_j$。任一公共子序列要么不含 $x_i$（落在 $X_{i-1}$ 与 $Y_j$ 中），要么不含 $y_j$（落在 $X_i$ 与 $Y_{j-1}$ 中），故 $c[i,j]\le\max\left(c[i-1,j],c[i,j-1]\right)$；反向不等式由 $X_{i-1}\subseteq X_i$、$Y_{j-1}\subseteq Y_j$ 得到。

    **结论**：两种情形分别由去掉末位后的子问题或缩小的前缀刻画。$\square$

只求长度时保留上一行即可把空间降为 $\Theta(\min(m,n))$，要输出具体的 LCS 则保留整张表并沿 $c$ 值回溯。**编辑距离**（edit distance）是同一骨架的变体：令 $d[i,j]$ 为把 $X_i$ 变成 $Y_j$ 的最少操作数，允许插入、删除、替换，则

$$d[i,j]=\min\left(d[i-1,j]+1,\ d[i,j-1]+1,\ d[i-1,j-1]+[x_i\ne y_j]\right),$$

三个候选分别对应删去 $x_i$、插入 $y_j$、把 $x_i$ 改成 $y_j$；不同问题只是给三种对齐方式赋予不同代价。

!!! abstract "定义 3.3（0-1 背包的状态与转移）"
    给定 $n$ 件物品，第 $i$ 件重 $w_i$、价值 $v_i$，背包容量 $W$，每件物品至多选一次。令 $f[i][j]$ 为只考虑前 $i$ 件物品、容量为 $j$ 时的最大总价值，则

    $$f[i][j]=\max\left(f[i-1][j],\ f[i-1][j-w_i]+v_i\right),$$

    第二项仅当 $j\ge w_i$ 时可用，边界 $f[0][j]=f[i][0]=0$。答案为 $f[n][W]$。

完全背包允许每件物品取任意多次，转移为 $f[i][j]=\max\left(f[i-1][j],\ f[i][j-w_i]+v_i\right)$：第二项下标是 $i$ 而不是 $i-1$，压维后正序枚举即可；多重背包（每件物品有数量上限 $c_i$）可二进制拆分后转成 0-1 背包。

## 4. 正确性判据

上面每个递推式的正确性都依赖两件事：**最优子结构**（替换论证：若某个子问题有更优解，替换后总代价更小，与最优性矛盾；定理 3.1 即此）与**填表顺序**（按状态依赖图的拓扑序填表，如矩阵链按区间长度、LCS 按行列下标、背包按物品数递增）。

!!! abstract "定理 4.1（记忆化与填表的等价性）"
    设状态依赖图无环。则自顶向下的记忆化搜索与按拓扑序自底向上的填表计算出相同的值，且每个状态只被计算一次；总时间等于状态数乘以单个状态的转移代价。

??? note "证明"
    **要证**：记忆化搜索与按拓扑序填表对每个状态给出相同的值、且各只计算一次，总时间同为 $O(NC)$，其中 $N$ 为状态数、$C$ 为单个状态的转移代价。

    对依赖图的拓扑序归纳。记忆化搜索第一次访问状态 $s$ 时递归计算它的全部后继，由归纳假设后继的值都正确，故 $s$ 的值正确；随后把 $s$ 标记为已算并缓存，再次访问时直接返回，不会再展开。由于依赖图无环，递归沿依赖边严格前进，必然在有限步内到达边界状态，不会死循环。

    自底向上按同一拓扑序填表时，计算 $s$ 所需的全部后继都已就绪，故得到的值与记忆化一致。

    **结论**：两法每状态只算一次，值相同、时间同为 $O(NC)$。$\square$

## 5. 复杂度与优化

总时间等于状态数乘以单个状态的转移代价，空间一般与状态数同阶。**代价估计**：矩阵链、最优二叉搜索树与石子合并各有 $\Theta(n^2)$ 个状态、每次枚举 $O(n)$ 个分点，故 $O(n^3)$；LCS 与 0-1 背包各有 $mn$、$nW$ 个状态且每次 $O(1)$ 次转移，为 $\Theta(mn)$ 与 $\Theta(nW)$（伪多项式时间见第 6 节）。

**压缩状态**：0-1 背包把第一维压掉后需**逆序**枚举 $j$，空间从 $\Theta(nW)$ 降到 $\Theta(W)$，代价是丢失中间层、无法直接回溯。

**利用结构进一步降代价**：记 $r[i,j]$ 为关键字 $k_i..k_j$ 子树的最优根下标，则 $r[i,j-1]\le r[i,j]\le r[i+1,j]$，矩阵链也有同类单调性；Knuth 优化据此把 $O(n^3)$ 降到 $O(n^2)$；最长上升子序列（longest increasing subsequence，LIS）用 $f[i]=\max\{f[j]+1: j<i,\ a_j<a_i\}$ 是 $O(n^2)$，改成维护 $g[L]$（长 $L$ 的上升子序列的最小结尾）并对每个 $a_i$ 二分替换，可做到 $O(n\lg n)$。

## 6. 失效边界

下面四条是最常出错的边界。

**最优子结构并非自动成立**。无权图上的**最长简单路径**是反例：把 $u$ 到 $v$ 的问题拆成 $u\to w$ 与 $w\to v$ 两段，即使两段各自都是最长简单路径，拼接后也可能重复经过同一顶点；子问题**共享资源**（同一批顶点）时独立性被破坏。最长路径的判定是 NP 完全的（NP-complete），对应的最短路问题却有多项式算法。

**压维的顺序不能换**。0-1 背包若正序枚举 $j$，则 $f[j-w_i]$ 可能是本层刚刚更新的值，同一件物品会被用两次，得到的是完全背包的答案而不是 0-1 背包的答案；逆序枚举保证读到的始终是上一件物品的值。

**无后效性需要检查**。钢条切割中“剩余长度”是无后效的状态；若额外限制“总共切几刀”，就必须把刀数并入状态，否则同一状态会对应不同历史。

**伪多项式时间不是多项式时间**。0-1 背包的 $\Theta(nW)$ 依赖容量 $W$ 的数值而非其二进制长度：$W$ 只占 $\log_2 W$ 位，取 $W=2^{m}$ 就使 $\Theta(nW)$ 变成关于 $m$ 的指数时间。0-1 背包的判定版是 NP 完全的，它却拥有伪多项式算法，两者并不矛盾。

## 例题

!!! example "例 7.1（钢条切割）"
    价格表为 $p_1..p_{10}=\langle 1,5,8,9,10,17,17,20,24,30\rangle$。求长度 $10$ 的钢条的最大收益与一个最优切割方案。

??? note "解答"
    自底向上计算：$r_1=1$；$r_2=\max(5,1+1)=5$；$r_3=\max(8,1+5,5+1)=8$；$r_4=\max(9,1+8,5+5,8+1)=10$（切成 $2+2$）；$r_5=\max(10,1+10,5+8,8+5,10+1)=13$（$2+3$）；$r_6=17$（$6$）；$r_7=18$（$1+6$）；$r_8=22$（$2+6$）；$r_9=25$（$3+6$）；$r_{10}=30$（不切割）。

    故最大收益为 $30$，最优方案是不切割。一般地，$s_j$ 记录 $r_j$ 取到最大值时切下的长度，从 $n$ 出发按 $s_j$ 回溯即可还原方案。

!!! example "例 7.2（最长公共子序列）"
    求 $X=\langle A,B,C,B,D,A,B\rangle$ 与 $Y=\langle B,D,C,A,B,A\rangle$ 的 LCS 长度。

??? note "解答"
    按行填 $c$ 表：$c[0,\cdot]=c[\cdot,0]=0$。当 $x_i=y_j$ 时取左上角加一，否则取上方与左方的较大者。最终 $c[7,6]=4$。

    一个长度为 $4$ 的 LCS 是 $\langle B,C,B,A\rangle$（对应 $X$ 的第 $2,3,4,6$ 位与 $Y$ 的第 $1,3,5,6$ 位），另一个是 $\langle B,D,A,B\rangle$。LCS 不唯一，但长度唯一。

## 习题

1. 举一个具体反例说明：0-1 背包若正序枚举容量，得到的是完全背包的答案而不是 0-1 背包的答案。
2. 设 $X=\langle 1,0,0,1,0,1,0,1\rangle$、$Y=\langle 0,1,0,1,1,0,1,1,0\rangle$，求 LCS 长度，并说明为什么不能简单地把两个序列的最长公共前缀与后缀拼接。
3. 设计区间 DP 求串 $s$ 的最长回文子序列长度，写出状态与转移方程，并给出 $s=\text{character}$ 的答案。
4. 说明矩阵链乘法的状态数是 $\Theta(n^2)$ 而非指数级：为什么不需要记录“已经按什么顺序合并过”？

??? note "习题答案"
    **1.** 取 $W=4$，只有一件重 $2$、价值 $3$ 的物品。0-1 背包至多选一次，答案为 $3$。若正序枚举 $j$，$f[2]=3$ 算出后 $f[4]$ 会由 $f[2]+3=6$ 更新，得到 $6$：同一件物品被选了两次，这恰是完全背包的答案。

    **2.** $|X|=8,|Y|=9$，逐行填表得 LCS 长度为 $6$，例如 $\langle 1,0,0,1,1,0\rangle$。不能拼接前后缀，是因为 LCS 的字符在两侧序列中的相对位置必须同时保持，最长公共前缀与最长公共后缀之间可能隔着必须舍弃的字符，二者之和不一定是全局最优。

    **3.** 令 $f[l][r]$ 为 $s[l..r]$ 的最长回文子序列长度。若 $s[l]=s[r]$，$f[l][r]=f[l+1][r-1]+2$；否则 $f[l][r]=\max(f[l+1][r],f[l][r-1])$；边界 $f[l][l]=1$、$f[l][l-1]=0$。按长度递增填表，$O(n^2)$ 时间与空间。对 character，最长回文子序列为 carac，长度为 $5$。

    **4.** 子链 $A_i\cdots A_j$ 一旦确定，它最终必然被合并成一个 $p_{i-1}\times p_j$ 的矩阵，与外部的合并方式无关；因此子问题只由区间端点刻画。不同的内部加括号方式已经通过 $m[i,j]$ 取最小值被比较过，无需在状态里保留历史。

## 相关页面

- 先修：[分治法](divide-conquer.md)、[递归式与主定理](recurrences.md)、[渐进记号与算法分析](asymptotics.md)
- 后续：[贪心算法](greedy.md)、[全源最短路径](graph/apsp.md)
- 应用/延伸：[字符串匹配](topics/string.md)、[摊还分析](amortized.md)

</details>

---

### 32. 计算机系统概论｜LC-3 指令集与机器语言

- **页面**：[LC-3 指令集与机器语言](../docs/cs/systems/ics/isa-lc3.md)
- **审阅结论**：**需改**
- **选页理由**：选 ISA 规格页，覆盖机器状态、指令格式/操作码、寻址模式、机器码编码、寄存器传输语义与条件码。
- **篇幅**：9,471 → 8,480 字符（重写后为原页的 89.5%）
- **清晰**：位段、操作码和寻址模式的表格清楚，编码例 4.1 与条件码循环例 5.1 可手算复核。
- **简洁**：9,471 → 8,480 字符（89.5%），5 节 6 例 4 题，篇幅适合开篇规格页。
- **合理**：**有事实错误**：§5 写“TRAP 把 PC 与 PSR 压栈、RTI 与 TRAP 互为逆操作”。标准 LC-3 中 TRAP 只把 PC+1 存入 R7，不压栈也不保存 PSR；RTI 用于中断/异常返回，不是 TRAP 的逆操作。
- **建议**：
  1. 把 §5 的两行改为标准 LC-3 语义：TRAP 保存返回地址到 R7，按 trapvect8 取入口；RTI 从栈中恢复 PC 与 PSR，用于中断/异常返回。
  2. 同一页的 `io.md` 也写了“TRAP 与中断都保存 PC/PSR、都以 RTI 返回”，需同步修正，否则两页互相矛盾。

<details>
<summary>展开重写后的完整页面（198 行，8,480 字符）</summary>

# LC-3 指令集与机器语言

同一串 16 位比特可以是一条加法、一次内存装入或一次跳转，区别只在指令集体系结构如何解释它。本页以 LC-3 为例：先定义机器状态与指令格式，再给操作码表、五种寻址模式与机器码拼接步骤，最后用寄存器传输语义和条件码规则把编码接回数据通路。

!!! tip "前置与后续"
    前置：[冯·诺依曼模型](von-neumann.md) 的指令周期与数据通路；[信息表示：补码、浮点与编码](representation.md) 的补码与十六进制。后续：[汇编语言与栈](assembly.md) 用符号书写本页定义的指令，[数据结构与递归](data-structures.md) 用它们实现栈、队列与链表。

## 1. ISA 与 LC-3 机器状态

一段机器语言能否换一台机器运行，取决于两台机器暴露给程序员的属性是否相同；ISA 就是这些属性的集合，它先于任何具体电路。

!!! abstract "定义 1.1（指令集体系结构）"
    **指令集体系结构**（instruction set architecture，ISA）是软件与硬件之间的契约，规定程序员与编译器可见的全部机器属性：**内存组织**（地址空间与可寻址性）、**寄存器组**、**指令集**（操作码、数据表示与寻址模式），以及每条指令对机器状态的改变方式。ISA 不规定微架构如何实现这些语义。

同一份 ISA 可以由不同流水线、缓存与工艺实现，只要每条指令效果一致，同一段机器语言就能运行；LC-3 的 ISA 刻意做小，便于完整实现。

!!! abstract "定义 1.2（LC-3 机器状态）"
    LC-3 的机器状态包括：内存有 $2^{16}=65536$ 个单元，每单元 16 位，按字寻址，地址即单元编号；8 个 16 位通用寄存器 R0–R7；16 位**程序计数器**（PC）；16 位**指令寄存器**（IR）；3 个**条件码**（condition code）$N,Z,P$，任何时刻至多一个为 1。

    指令执行后 PC 通常指向下一条指令，只有控制指令能改变这一顺序。

寄存器没有类型：R0 中的位模式可以是整数、地址或字符，由当前指令解释。PC 与 IR 虽然也是 16 位寄存器，但程序员不能直接读写，只能经分支、跳转与子程序调用间接改变 PC。条件码是隐式输出，由运算类与装入类指令按写入结果设置（定理 5.1）。

## 2. 指令格式与操作码

指令长度固定，操作码与寄存器编号才能各占固定位段，汇编器也才能逐字段拼接。

!!! abstract "定义 2.1（LC-3 指令格式与三类指令）"
    每条 LC-3 指令都是 16 位，位 [15:12] 为 4 位**操作码**（opcode），位 [11:0] 编码操作数。按功能分为三类：**运算指令**（`ADD`、`AND`、`NOT`）、**数据移动指令**（`LD`、`ST`、`LDI`、`STI`、`LDR`、`STR`、`LEA`）与**控制指令**（`BR`、`JMP`、`JSR`、`JSRR`、`RTI`、`TRAP`）。

    `ADD` 与 `AND` 有两种格式：位 [11:9] 为目标寄存器 DR，位 [8:6] 为源寄存器 SR1；位 [5] 为 0 时位 [2:0] 是第二个源寄存器 SR2（位 [4:3] 必须为 00），为 1 时位 [4:0] 是符号扩展的立即数 imm5。`NOT` 只有一种格式：位 [11:9] 为 DR，位 [8:6] 为 SR，位 [5:0] 必须全 1。

15 条指令的操作码如下（操作码 1101 保留未用）：

| 指令 | 操作码 | 功能 |
| :--- | :--- | :--- |
| BR | 0000 | 条件分支 |
| ADD | 0001 | 补码加法 |
| LD | 0010 | PC 相对装入 |
| ST | 0011 | PC 相对存储 |
| JSR/JSRR | 0100 | 子程序调用 |
| AND | 0101 | 按位与 |
| LDR | 0110 | 基址偏移装入 |
| STR | 0111 | 基址偏移存储 |
| RTI | 1000 | 中断返回 |
| NOT | 1001 | 按位非 |
| LDI | 1010 | 间接装入 |
| STI | 1011 | 间接存储 |
| JMP/RET | 1100 | 跳转/返回 |
| LEA | 1110 | 装入有效地址 |
| TRAP | 1111 | 系统调用 |

同一操作码 0100 用位 [11] 区分 `JSR`（PC 相对）与 `JSRR`（基址寄存器）；操作码 1100 用 BaseR 字段（位 [8:6]）指定目标寄存器，`RET` 就是 `JMP R7`。其余格式细节：

- `LD`、`LDI`、`LEA` 用位 [11:9] 作 DR，`ST`、`STI` 用位 [11:9] 作 SR，低位 [8:0] 都是 PCoffset9；
- `BR` 用位 [11:9] 作 N、Z、P 掩码，位 [8:0] 作 PCoffset9；
- `LDR`、`STR` 用位 [11:9] 作 DR 或 SR，位 [8:6] 作 BaseR，位 [5:0] 作 offset6；
- `JSR` 位 [11]=1、位 [10:0] 作 PCoffset11；`JSRR` 位 [11]=0、位 [8:6] 作 BaseR；
- `TRAP` 用位 [7:0] 作 trapvect8；`RTI` 的其余位未使用。

运算指令的结果写回寄存器；数据移动指令按寻址方式取数，`LEA` 只算地址；控制指令改写 PC，`JSR`、`JSRR` 把返回地址存入 R7，`TRAP` 经陷阱向量进入系统例程。

!!! example "例 2.1（编码 ADD 指令）"
    写出 `ADD R2, R1, R0` 的 16 位机器码。

??? note "解答"
    `ADD` 的操作码为 0001，DR=R2=010，SR1=R1=001，第二个源为寄存器 R0=000，故位 [5]=0、位 [4:3]=00。拼接得

    $$0001\ 010\ 001\ 0\ 00\ 000=0001010001000000_2=\text{x1440}.$$

    若写成 `ADD R2, R1, #-1`，则位 [5]=1、imm5=11111，机器码变为 x147F。

定长 16 位把信息压进 4 位操作码：15 条指令占满 15 个编码，只剩 1101 保留，新增指令必须放弃一条或加长指令字。

## 3. 寻址模式

指令字段多数不是寄存器编号，必须由位段算出操作数或地址；字段宽度直接决定能访问多远。

!!! abstract "定义 3.1（LC-3 的五种寻址模式）"
    五种模式规定操作数在哪里：

    - **寄存器模式**（register mode）：操作数在指令指定的通用寄存器中。
    - **立即数模式**（immediate mode）：操作数由 imm5 符号扩展得到，范围 $-16\sim15$。
    - **PC 相对模式**（PC-relative）：有效地址为增量后的 PC 加符号扩展偏移，偏移为 9 位（`LD`、`ST`、`LDI`、`STI`、`BR`、`LEA`）或 11 位（`JSR`）。
    - **间接模式**（indirect）：先按 PC 相对方式取得地址，再读该地址的内容作为最终地址（`LDI`/`STI`）。
    - **基址加偏移模式**（base+offset）：有效地址为 BaseR 加符号扩展的 6 位偏移（`LDR`/`STR`）。

    偏移字段本身要符号扩展；PC 相对模式的基准是取指后已加 1 的 PC，不是当前指令地址。

选用原则：数据已在寄存器中用寄存器模式；常数在 $-16\sim15$ 内用立即数模式，省一次访存；邻近的静态变量或标号用 PC 相对模式；指针指向的目标用间接模式；遍历数组与结构体字段用基址加偏移模式，基址不变、偏移递增。

!!! abstract "定理 3.1（PC 相对寻址的范围）"
    `LD`、`ST`、`LDI`、`STI`、`BR` 与 `LEA` 的 9 位偏移可表示 $-256\sim255$ 的地址差，`JSR` 的 11 位偏移可表示 $-1024\sim1023$。目标距离超出范围时，汇编器必须报错，程序员应改用间接或基址模式。

??? note "证明"
    **要证**：9 位 PCoffset 能表示的地址差恰为 $-256\sim255$，11 位 PCoffset 恰为 $-1024\sim1023$，超出该范围的目标无法用这两种偏移编码。

    PC 相对模式的地址为 $\text{PC}_{\text{inc}}+\text{sext}(\text{offset})$，其中 $\text{PC}_{\text{inc}}$ 是取指后已加 1 的 PC。9 位补码范围是 $-2^8\sim2^8-1$，即 $-256\sim255$；11 位补码范围是 $-2^{10}\sim2^{10}-1$，即 $-1024\sim1023$。地址差落在端点之外时，没有任何位宽内的补码与之对应，只能换用其他寻址模式。$\square$

!!! example "例 3.1（计算 PC 相对偏移）"
    `LD R2, PTR` 位于地址 x3001，标号 PTR 的地址为 x3013。求 PCoffset9 与机器码。

??? note "解答"
    取指后 PC 已变为 x3002，故偏移为 $\text{x3013}-\text{x3002}=\text{x0011}=17$，9 位表示为 000010001。`LD` 的操作码为 0010，DR=R2=010，拼接得

    $$0010\ 010\ 000010001=0010010000010001_2=\text{x2411}.$$

    验证：$\text{x3002}+17=\text{x3013}$，与 PTR 一致。

偏移范围之外还有访存代价的差别：寄存器与立即数模式不访存，`LEA` 只算地址，`LD`、`LDR` 访存一次，`LDI` 访存两次，`ST`、`STR` 写一次，`STI` 写两次。

## 4. 机器语言编码

机器语言就是 ISA 规定的二进制指令序列。把汇编指令翻译成机器码，本质是把操作码、寄存器编号与偏移逐字段填入 16 位模板，再按位拼接，手工与汇编器做的都是这件事。

编码步骤：

1. 根据助记符查操作码，填入位 [15:12]；
2. 按指令格式填写 DR、SR1、SR2 或 BaseR 等寄存器字段；
3. 判断第二个源操作数来自寄存器还是立即数，设置位 [5]；
4. 计算地址偏移，按字段位宽符号扩展或截断，填入低位字段；
5. 拼接 16 位并写成十六进制，按字段反解一遍核对。

!!! example "例 4.1（解码机器指令）"
    机器码 x977F 对应哪条汇编指令？执行前 R5 的内容为 0101000011110000，执行后 R3 与条件码如何变化？

??? note "解答"
    x977F = 1001 0111 0111 1111。高 4 位 1001 是 `NOT`，位 [11:9]=011 即 R3，位 [8:6]=101 即 R5，低 6 位全 1 符合 `NOT` 的格式。故指令为 `NOT R3, R5`。R5 按位取反得 1010111100001111，写入 R3；结果非零且最高位为 1，故 N=1、Z=0、P=0。

手工编码的错误集中在位 [5] 未按第二源类型切换、偏移未按增量 PC 计算；把结果按字段反解回指令是最便宜的检查。

## 5. 指令执行语义与数据通路

机器码只规定操作结果，不规定操作如何发生。把语义写成寄存器传输式，才能逐周期检查数据通路是否提供了所需的门控与写入信号。

!!! abstract "定义 5.1（寄存器传输语义）"
    指令语义用**寄存器传输语言**（register transfer language）描述：$\leftarrow$ 表示时钟边沿后的赋值，$M[\text{addr}]$ 表示内存内容。例如 `ADD DR,SR1,SR2` 的语义为 $\text{DR}\leftarrow\text{SR1}+\text{SR2}$、$\text{PC}\leftarrow\text{PC}+1$。

    取指阶段已完成 $\text{PC}\leftarrow\text{PC}+1$，故 PC 相对偏移以增量 PC 为基准。`ADD` 不访问内存，`LD` 至少多出算地址与访存两步，`LDI` 多出两次访存。

特殊控制指令的语义需单独列出：

- `JSR`、`JSRR` 先把增量 PC 存入 R7，再把目标地址装入 PC；
- `RET` 等价于 `JMP R7`，把 R7 中的返回地址装入 PC；
- `TRAP` 把 PC 与 PSR 压栈，再按 trapvect8 从陷阱向量表取出服务例程地址；
- `RTI` 从栈中恢复 PC 与 PSR，与 `TRAP` 的压栈互为逆操作。

!!! abstract "定理 5.1（条件码的设置规则）"
    `ADD`、`AND`、`NOT`、`LD`、`LDI`、`LDR` 与 `LEA` 根据写入目标寄存器的结果设置条件码：结果为负则 $N=1$，为零则 $Z=1$，为正则 $P=1$，其余两位为 0。`ST`、`STI`、`STR`、`BR`、`JMP`、`JSR`、`JSRR` 与 `TRAP` 不改变条件码，`RTI` 则从保存的 PSR 恢复条件码。

??? note "证明"
    **要证**：写寄存器的七条指令 `ADD`、`AND`、`NOT`、`LD`、`LDI`、`LDR`、`LEA` 按写入值设置 $N,Z,P$；`ST`、`STI`、`STR` 与 `BR`、`JMP`、`JSR`、`JSRR`、`TRAP` 不改变条件码；`RTI` 由保存的 PSR 恢复条件码。

    条件码表示最近一次写入目标寄存器的结果的性质。`ADD`、`AND`、`NOT` 的结果来自 ALU，`LD`、`LDI`、`LDR` 的结果来自 MDR，`LEA` 的结果来自地址加法器；这七条都在 STORE RESULT 阶段把结果写入目标寄存器，控制单元同时按结果的最高位与是否为零写入 N、Z、P 触发器。`ST`、`STI`、`STR` 只写内存，没有寄存器写入；`BR`、`JMP`、`TRAP` 只改 PC；`JSR`、`JSRR` 写 R7 的返回地址时禁止更新条件码，这是 ISA 对控制指令的规定。`RTI` 从栈中取回 PSR，N、Z、P 随之恢复。故分类与硬件行为一致。$\square$

!!! example "例 5.1（循环与条件码）"
    程序用 R1 计数，反复执行 `ADD R1,R1,#-1` 与 `BRp AGAIN`。若 R1 初值为 3，说明每轮条件码与分支结果。

??? note "解答"
    初值 3。第一轮减 1 得 2，结果为正，P=1，`BRp` 成立，跳回 AGAIN；第二轮得 1，P=1，继续跳回；第三轮得 0，Z=1、P=0，`BRp` 不成立，顺序执行下一条指令。循环体共执行 3 次，与计数初值一致。

条件码只在写回阶段更新，所以紧跟 `LD` 的 `BR` 看到的是新装入的值，而紧跟 `ST` 的 `BR` 仍看到上一条运算留下的条件码。

## 例题

!!! example "例 6.1（选择寻址模式）"
    要把地址 x4000 处的值装入 R1，但该地址距离当前指令超过 255 个字。可以用哪些指令？各需要几条指令？

??? note "解答"
    不能用单条 `LD`，因为 PCoffset9 放不下。可先把 x4000 装入某个基址寄存器：`LD R2,ADDR`（ADDR 是邻近单元，存放常量 x4000），再 `LDR R1,R2,#0`，共 2 条指令。也可把 x4000 存入邻近的指针单元 PTR，再 `LDI R1,PTR`，同样 2 条指令。`LEA` 只能生成当前 PC 附近的地址，不能直接生成 x4000。

!!! example "例 6.2（JSR 与 JSRR 的区别）"
    说明 `JSR` 与 `JSRR` 的编码区别，以及为什么调用库函数通常需要 `JSRR`。

??? note "解答"
    `JSR` 的操作码为 0100、位 [11]=1，位 [10:0] 是 PCoffset11，目标地址为增量 PC 加符号扩展偏移；`JSRR` 的位 [11]=0，位 [8:6] 是 BaseR，目标地址直接取自该寄存器。`JSR` 的目标与增量 PC 之差必须在 $-1024\sim1023$ 内，而库函数往往位于内存其他区域，入口地址在链接时才确定，因此先把入口地址装入寄存器，再用 `JSRR` 调用。

## 习题

1. 写出 `AND R4, R4, #0` 的机器码，并说明这条指令的作用。
2. 机器码 x1630 对应哪条指令？写出其汇编形式与执行语义。
3. 说明为什么 `ST R2, x0010` 不能更新条件码，而 `LD R2, x0010` 可以。
4. 某 `BRn` 指令位于 x3000，目标标号位于 x2FF0。判断偏移是否可表示，并写出机器码。

??? note "习题答案"
    **1.** AND 操作码 0101，DR=R4=100，SR1=R4=100，位 [5]=1，imm5=00000，故机器码为 0101 100 100 1 00000 = 0101100100100000 = x5920。它把 R4 清零。

    **2.** x1630 = 0001 0110 0011 0000。高 4 位 0001 为 ADD，DR=011 即 R3，SR1=000 即 R0，位 [5]=1，imm5=10000 即 $-16$。故指令为 `ADD R3, R0, #-16`，语义为 R3 $\leftarrow$ R0 $-$ 16，并按结果设置条件码。

    **3.** ST 把寄存器内容写入内存，没有“写入目标寄存器”的结果可供观察；LD 把内存内容写入目标寄存器，控制单元可以在 STORE RESULT 阶段根据写入值设置 N、Z、P。条件码描述的是寄存器结果，而不是内存内容。

    **4.** 取指后 PC=x3001，偏移为 $\text{x2FF0}-\text{x3001}=-17$，在 $-256\sim255$ 内，可表示。BRn 的操作码 0000，N=1 故位 [11:9]=100，偏移 $-17$ 的 9 位补码为 111101111，机器码为 0000 100 111101111 = 0000100111101111 = x09EF。

## 相关页面

- 先修：[冯·诺依曼模型](von-neumann.md) 给出指令周期与数据通路；[信息表示：补码、浮点与编码](representation.md) 给出补码与十六进制。
- 后续：[汇编语言与栈](assembly.md) 用符号书写这些指令并组织条件码分支、子程序调用与栈帧；[数据结构与递归](data-structures.md) 用这些寻址与调用机制实现栈、队列与链表。
- 系统视角：[输入输出与中断](io.md) 把 `TRAP`、陷阱向量与 `RTI` 落到设备寄存器；[进程与线程](../os/process.md) 与 [内存管理策略](../os/memory.md) 从操作系统一侧使用地址空间与特权级概念。

</details>

---

### 33. 计算机组成｜层次化存储与缓存

- **页面**：[层次化存储与缓存](../docs/cs/systems/co/cache-hierarchy.md)
- **审阅结论**：**通过**
- **选页理由**：选定量—权衡型页，6 节覆盖局部性、存储技术、cache 映射、替换/写策略、AMAT/CPI、3C 模型。
- **篇幅**：16,316 → 14,424 字符（重写后为原页的 88.4%）
- **清晰**：地址划分、AMAT 与 CPI 的推导都配有访问序列例子，3C 模型与优化取舍表便于选型。
- **简洁**：16,316 → 14,424 字符（88.4%），6 节 6 个折叠证明与 3 例 3 题，删去层次参数表后仍完整。
- **合理**：符合计算机组成模板；数据口径（2020 典型参数）与“经验值”表述基本清楚。
- **建议**：
  1. §5 只给两级 cache 的 AMAT 展开；可在定理 5.2 后补一条一般 $N$ 级递推式，或明确“本页只展开两级”。
  2. §2 的器件参数表可加一句“数量级示意，具体随工艺与年代变化”，避免被当作固定常数记忆。

<details>
<summary>展开重写后的完整页面（300 行，14,424 字符）</summary>

# 层次化存储与缓存

[处理器：数据通路与控制器](rv-datapath.md) 把存储器画成可以在一拍内取指或读数的黑盒；真实存储器不是这样：`lw` 命中一级 cache 只用一两个时钟周期，落空却要等上百个周期，而主存容量又是 cache 的上千倍。层次化存储（memory hierarchy）按块分层摆放数据，让绝大多数访问落在小而快的层上、只在少数情况下付出慢层的代价，其依据是程序的局部性。本页先比较四种存储技术，再讲 cache 映射、地址划分、替换/写策略与多级 cache，最后给出优化取舍表。

!!! tip "前置与后续"
    前置：[处理器：数据通路与控制器](rv-datapath.md) 的存储器接口与时钟周期，[流水线处理器](rv-pipeline.md) 的 MEM 级与停顿代价。后续：[虚拟存储、虚拟机与可靠存储](virtual-memory.md) 接住页表与缺页失效，[存储技术与 RAID](storage-and-raid.md) 展开本页只作概览的器件、可靠性与编码。

## 1. 局部性与层次化存储

没有任何单独一层能同时做到快和大：越快的器件每比特越贵、容量越小（四种器件数值见第 2 节），于是只能逐层缓存：把下层的一小部分搬到上层，用上层的速度访问、下层的容量兜底。这一结构之所以有效，全靠程序的局部性。

!!! abstract "定义 1.1（时间局部性与空间局部性）"
    **时间局部性**（temporal locality）：某个数据项被访问后，它在不久的将来很可能再次被访问。**空间局部性**（spatial locality）：某个数据项被访问后，与它地址相邻的数据项很可能很快也被访问。循环体与反复调用的函数提供时间局部性；顺序推进的 PC、按行遍历的数组与结构体提供空间局部性。

局部性是程序访问模式的经验规律，不是指令系统保证的性质：同一段代码换一种遍历顺序，两类局部性的强弱可以完全不同。

!!! abstract "定义 1.2（块、命中与两种时间）"
    相邻两层之间以固定大小的**块**（block，在 cache 中也称行）为单位搬运数据，数据只能相邻层之间复制，上层内容一定是下层某地址区间的副本。所需数据在本层找到称**命中**（hit），否则称**失效**（miss），转去访问下一层。**命中时间**（hit time）是访问本层的时间，含判断命中还是失效的时间；**失效代价**（miss penalty）是把块从下层搬到本层、再交回请求者的全部时间，含下层访问、块传输与本层写回。

每次失效都搬一整块，块大小因此成为第一个可调参数：块越大，启动开销摊得越薄、空间局部性用得越充分，失效率下降；但块内真正用到的比例下降，传输时间也随块近似线性增长。两者竞争使失效率先降后升，最佳点取决于带宽与 cache 容量之比。

## 2. 四种存储技术：延迟、成本与带宽

本节参数只为 cache 的失效代价与平均访存时间（AMAT）提供量级；磁盘几何、闪存磨损、纠错码（ECC）与 RAID 的完整讨论见 [存储技术与 RAID](storage-and-raid.md)。四种器件——静态随机存取存储器（SRAM）、动态随机存取存储器（DRAM）、闪存与磁盘——在 2020 年的典型参数如下，访问时间跨越七个数量级，每 GB 成本只跨越五个数量级：

| 技术 | 典型访问时间 | 单位容量成本 | 掉电保持 | 每比特结构 |
| :--- | :--- | :--- | :--- | :--- |
| SRAM | 0.5～2.5 ns | 500～1000 美元/GB | 否 | 6～8 个晶体管 |
| DRAM | 50～70 ns | 3～6 美元/GB | 否，须刷新 | 1 个晶体管加 1 个电容 |
| 闪存 | 5 000～50 000 ns | 0.06～0.12 美元/GB | 是 | EEPROM 单元 |
| 磁盘 | 5 000 000～20 000 000 ns | 0.01～0.02 美元/GB | 是 | 磁介质加机械转臂 |

越慢的器件每 GB 越便宜，但成本差距不足以抵消速度差距，这正是必须分层的理由。

!!! abstract "定理 2.1（DDR 的传输率与模块带宽）"
    设时钟频率为 $f$、每次传输的数据宽度为 $d$ 字节，双倍数据传输率（DDR）在时钟的上升沿与下降沿各传输一次，则传输率为 $2f$ 次/秒，带宽为 $2fd$ 字节/秒。DDR4-3200 的工作时钟为 1.6 GHz，配 8 字节宽的内存模块（DIMM）时带宽为 25.6 GB/s，对应型号名 PC25600。

??? note "推导"
    **目标**：由 $f$ 与 $d$ 推出传输率与带宽，并解释为什么 25.6 GB/s 的模块叫 PC25600。

    **已知**：（1）DDR 在一个时钟周期的上升沿与下降沿各传输一次；（2）DDR4-3200 的工作时钟为 $1.6\ \mathrm{GHz}$；（3）一条 DIMM 的数据宽度为 8 字节。

    **第一步**：数沿。一个周期有两个传输沿，传输率为 $2f=2\times1.6\ \mathrm{GHz}=3.2\times10^{9}$ 次/秒，正是型号中的 3200。

    **第二步**：乘宽度。每次传输 8 字节，带宽为 $8\ \mathrm{B}\times3.2\times10^{9}\ \mathrm{s^{-1}}=25.6\times10^{9}\ \mathrm{B/s}=25.6\ \mathrm{GB/s}$，即 25 600 MB/s。

    **第三步**：读命名。模块按带宽命名，故称 PC25600；同样可见，加宽数据通路与提高频率对带宽的作用等价。

    **结论**：$2fd$ 把「多宽」与「多快」合成一个数，交叉编址时再乘 bank 数。$\square$

## 3. Cache 的三种映射与地址划分

cache 要回答两个问题：块放在哪里、怎么找到它。最省事的是按地址算：给每个存储块指定唯一位置，查找退化成一次索引加一次比较；最灵活的是随便放：查找要搜遍每个块位。两者之间是可调的相联度（associativity）。

!!! abstract "定义 3.1（直接映射 cache）"
    每个存储块在 cache 中只有一个确定位置，位置由 $(\text{块地址})\bmod(\text{cache 中的块数})$ 给出；块地址是字节地址整除块大小 $B$ 后得到的部分。块数为 2 的幂时取模即取块地址低 $k$ 位，$k=\log_2(\text{块数})$；这 $k$ 位称**索引**（index），其余高位称**标签**（tag），标签与索引拼起来还原出唯一的存储地址。

直接映射的查找最简单：块地址取模得到位置，只需比较一个标签；代价是同余地址的块会互相踢出。

!!! abstract "定义 3.2（组相联与全相联 cache）"
    $A$ 路组相联把块位分成若干**组**（set），每组 $A$ 个块位；存储块先由 $(\text{块地址})\bmod(\text{组数})$ 定到唯一一组，再放在该组内任意一个空闲块位中，查找时组内 $A$ 个标签并行比较。组数为 1 时称**全相联**，块可以放在任意块位，除块内偏移外的整个地址都要参与比较。直接映射是 $A=1$ 的特例，全相联是 $A$ 等于块数的特例：三种组织的容量都是「组数 × 相联度」。

相联度是这三者之间唯一的调节旋钮：它同时改变组内比较器数与冲突失效的频率。

!!! abstract "定理 3.1（地址三段的位宽）"
    设地址宽 $w$ 位、数据容量 $C$、块大小 $B$ 字节、相联度 $A$，则组数 $S=C/(AB)$，块内偏移占 $\log_2 B$ 位、组号占 $\log_2 S$ 位、标签占 $w-\log_2 B-\log_2 S$ 位，三者之和恰为 $w$。

??? note "证明"
    **要证**：三段位宽分别为 $\log_2 B$、$\log_2 S$、$w-\log_2 B-\log_2 S$，且和恰为 $w$。

    **已知**：（1）每块含 $B$ 字节，须能区分块内每个字节；（2）组数 $S=C/(AB)$，$A$ 只改变组数；（3）组内位置由替换策略决定，不由地址决定。

    **第一步**：定偏移。区分 $B$ 个字节需 $\log_2 B$ 位，与容量、相联度无关。

    **第二步**：定组号。设字节地址为 $a$，以块为单位看地址是 $a_b=\lfloor a/B\rfloor$，组号为 $a_b\bmod S$；$S$ 是 2 的幂时取模即取 $a_b$ 的低 $\log_2 S$ 位。

    **第三步**：定标签。余下的高位就是标签，共 $w-\log_2 B-\log_2 S$ 位，命中条件为「有效位为 1 且标签相等」。

    **结论**：相联度每翻一倍，组数减半、索引少 1 位、标签多 1 位、组内比较器翻倍——地址划分只移动分界，不增不减总位数。$\square$

| 组织 | 组数 | 组内比较器 | 命中时间 | 冲突失效 |
| :--- | :--- | :--- | :--- | :--- |
| 直接映射 | $C/B$ | 1 | 最短，只需索引 | 最严重 |
| $A$ 路组相联 | $C/(AB)$ | $A$ | 略增，索引加 $A$ 选一 | 居中 |
| 全相联 | 1 | $C/B$ | 最长，无索引全并行比较 | 无 |

命中时间随相联度增长源于并行比较：$A$ 个标签同时比较，结果再经 $A$ 选一的多路选择器；$A$ 翻倍则比较器与选择器扇入都翻倍，还要多付数据 RAM 的读出电容。因此相联度很少超过 8 路。

cache 以**数据**容量命名，实际 SRAM 还要存标签与有效位。以直接映射、地址宽 $w$、$2^n$ 个块、每块 $2^q$ 个 32 位字为例，块内偏移需 $q+2$ 位，标签为 $w-(n+q+2)$ 位，真实 SRAM 位数为

$$
2^n\times\left(2^q\times32+w-n-q-1\right)
$$

写回时每块再加 1 位脏位。

!!! abstract "定理 3.2（元数据开销）"
    同一数据容量下，相联度每提高一倍，每块标签多 1 位而块数不变，标签总量增加「块数」位。以直接映射、地址宽 $w$、$2^n$ 个块、每块 $2^q$ 个 32 位字为例，命名容量只数数据位，实现要按 $2^n\left(2^q\times32+w-n-q-1\right)$ 备料；地址越宽、块越小，元数据占比越高。

??? note "推导"
    **目标**：验证 $2^n\left(2^q\times32+w-n-q-1\right)$，并给出两种配置下总容量与数据容量之比。

    **已知**：（1）32 位地址、$2^{10}$ 个块、每块 1 字时 $n=10$、$q=0$；（2）64 位地址、16 KiB 数据、每块 4 字时每块 16 B，故块数 $n=10$、$q=2$；（3）每块数据 $2^q\times32$ 位，另加标签与 1 位有效位。

    **第一步**：32 位地址、$2^{10}$ 块、每块 1 字。标签 $32-10-0-2=20$ 位，每块 $32+20+1=53$ 位；总 $1024\times53=54\,272$ 位，即 $6\,784$ 字节，而数据只有 $4\,096$ 字节，总容量约为数据的 $1.66$ 倍。

    **第二步**：64 位地址、16 KiB、每块 4 字。块数 $16\,\mathrm{KiB}/16\,\mathrm{B}=2^{10}$，$q=2$；标签 $64-10-2-2=50$ 位，每块 $128+50+1=179$ 位；总 $1024\times179=183\,296$ 位 $=22\,912$ 字节 $\approx22.4\ \mathrm{KiB}$，约为数据 $16\ \mathrm{KiB}$ 的 $1.40$ 倍。

    **第三步**：比较。两例块数相同，但后者地址更宽、块更大；地址越宽、块越小，标签占比越高。

    **结论**：命名只数数据，实现要按元数据备料；上述两例总容量分别是数据容量的 $1.66$ 倍与 $1.40$ 倍。$\square$

直接映射的冲突可以极端到每次都失效：块地址相差 8 的两个元素落在同一个块位，交替访问就互相踢出（抖动）；改成 2 路组相联后两者分占两个块位，失效消失，这由例 3.2 算到。

## 4. 替换策略与写策略

相联度大于 1 或层次里有页表时，「换哪一块」与「何时写回下层」成为两个独立决策；直接映射没有选择余地，只剩写策略问题。

!!! abstract "定义 4.1（替换策略）"
    **最近最少使用**（least recently used，LRU）换出最久未被访问的块位；**随机**替换用伪随机数选一个块位。两路 LRU 每组只需 1 位记录哪一块刚被访问过；四路时精确 LRU 已很少见，通常按「先定位最近最少使用的那一对，再定位这对中较少使用的一块」近似，两处各用 1 位。

相联度越大，替换策略越重要，但精确 LRU 的元数据与更新时序在大规模下难承受。实测两路组相联中随机替换的失效率约为 LRU 的 1.1 倍，随容量增大差距缩小，有时随机替换甚至优于简单的近似 LRU；虚拟存储例外：换页代价以百万周期计，操作系统仍用参考位近似 LRU。

!!! abstract "定义 4.2（写直达、写回与两种写分配）"
    **写直达**（write-through）每次写同时更新 cache 与下层，两者始终一致；**写回**（write-back）只写 cache 并置脏位，块被替换时才写回下层。写失效时**写分配**（write allocate）先把块取回 cache 再写，**非写分配**直接写下层；常见搭配是「写回 + 写分配」与「写直达 + 非写分配」，有些处理器允许按页切换分配策略。

写直达的代价在下面定理 4.1 中量化；写回则把同一块上的多次写合并为一次下层写。

!!! abstract "定理 4.1（写直达的 CPI 代价）"
    设程序中 store 占指令数的比例 $s$、无访存停顿的 CPI 为 $\mathrm{CPI}_0$、每完成一次下层写需 $L$ 个周期且无写缓冲吸收，则 $\mathrm{CPI}=\mathrm{CPI}_0+sL$。取 $s=10\%$、$L=100$、$\mathrm{CPI}_0=1$，得 $\mathrm{CPI}=11$，性能降到原来的 $1/11$。

??? note "推导"
    **目标**：写出写直达的每指令停顿 $sL$，并在 $s=10\%$、$L=100$、$\mathrm{CPI}_0=1$ 时求出 CPI。

    **已知**：（1）每条 store 触发一次下层写；（2）一次下层写需 $L=100$ 个处理器周期；（3）store 比例 $s=0.10$，$\mathrm{CPI}_0=1.0$。

    **第一步**：数停顿。store 占全部指令的 $s$，每次 store 让流水线等 $L$ 周期，故平均每条指令多付 $sL$ 周期。

    **第二步**：代入。$\mathrm{CPI}=1.0+100\times0.10=11$。

    **第三步**：判严重性。执行时间与 CPI 成正比，性能只剩原来的 $1/11$。

    **结论**：写直达的代价与「写频率 × 下层写延迟」成正比，唯一有效的补丁是把这 $L$ 周期藏进异步队列。$\square$

写缓冲正是那个队列：数据同时写入 cache 与缓冲，处理器继续，缓冲异步冲刷下层，只有满时才停顿；容量在 4 个字以上时这类停顿可忽略。写回把同一块上的多次写压成一次下层写，代价是脏位、一致性协议与更复杂的实现。

下层写延迟太大，因此虚拟存储只能写回，最低一级 cache 如今也普遍写回。

## 5. AMAT、CPI 与多级 Cache

命中时间、失效率、失效代价三者合起来才是一项 cache 设计的成绩；把它们合成一个数，就是平均访存时间。

!!! abstract "定义 5.1（平均访存时间）"
    **平均访存时间**（average memory access time，AMAT）定义为 $\mathrm{AMAT}=\text{命中时间}+\text{失效率}\times\text{失效代价}$，即一次访存平均花掉的时间，已把命中与失效按各自概率加权。

AMAT 是期望值：命中与失效的耗时按各自概率加权，命中时间与失效代价缺一不可。

!!! abstract "定理 5.1（AMAT 的期望形式）"
    若一次访存以概率 $1-m$ 用时 $t_{\mathrm{hit}}$、以概率 $m$ 用时 $t_{\mathrm{hit}}+P$，则 $\mathrm{AMAT}=t_{\mathrm{hit}}+mP$。取 $t_{\mathrm{hit}}=1$ 周期、$m=0.05$、$P=20$ 周期，得 $\mathrm{AMAT}=2$ 周期。

??? note "推导"
    **目标**：推出 $\mathrm{AMAT}=t_{\mathrm{hit}}+mP$，并在给定数值下算出 $\mathrm{AMAT}=2$ 周期。

    **已知**：（1）命中概率 $1-m$，用时 $t_{\mathrm{hit}}$；（2）失效概率 $m$，用时 $t_{\mathrm{hit}}+P$；（3）$t_{\mathrm{hit}}=1$ 周期、$m=0.05$、$P=20$ 周期。

    **第一步**：按期望展开，$\mathrm{AMAT}=(1-m)t_{\mathrm{hit}}+m(t_{\mathrm{hit}}+P)$。

    **第二步**：合并同类项，$t_{\mathrm{hit}}$ 的系数为 $(1-m)+m=1$，余项为 $mP$。

    **第三步**：代入数值，$\mathrm{AMAT}=1+0.05\times20=2$ 周期。

    **结论**：AMAT 是加权平均，用高概率的快路径掩盖低概率的慢路径；失效率降一半与失效代价降一半对 AMAT 的贡献相同。$\square$

把 AMAT 换成对程序的代价，要用「每条指令平均访存次数」做桥梁：

$$
\mathrm{CPI}=\mathrm{CPI}_{\text{理想}}+\frac{\text{访存次数}}{\text{指令}}\times\text{失效率}\times\text{失效代价}
$$

取指令 cache 失效率 2%、数据 cache 失效率 4%、load/store 占 36%、失效代价 100 周期、理想 CPI 为 2 时，取指失效每条指令付 $2\%\times100=2.00$ 周期，数据失效付 $36\%\times4\%\times100=1.44$ 周期，两项合计 3.44 周期，CPI 为 $2+3.44=5.44$；理想 CPI 降到 1 时访存停顿占比从 $63\%$ 升到 $77\%$，处理器越快、存储层次越成瓶颈。

!!! abstract "定义 5.2（全局失效率与局部失效率）"
    多级 cache 中，**全局失效率**（global miss rate）是在所有层次上都失效的访问占全部访问的比例，即真正访问主存的频度；**局部失效率**（local miss rate）是某一层失效的次数占该层收到的访问数的比例。设一级失效率为 $m_1$、二级局部失效率为 $m_2$，两级时全局失效率是 $m_1m_2$，二级的局部失效率是 $m_1m_2/m_1=m_2$，数值上远高于全局失效率，因为一级 cache 已把局部性好的访问过滤掉。

两者的分母不同：局部失效率只数到达该层的访问，全局失效率数全部访问；比较多级 cache 时要看全局值。

!!! abstract "定理 5.2（两级 cache 的 AMAT 分解）"
    设一级命中时间 $t_1$、一级失效率 $m_1$，二级命中时间 $t_2$、二级局部失效率 $m_2$，主存失效代价 $P$，则 $\mathrm{AMAT}=t_1+m_1(t_2+m_2P)=t_1+m_1t_2+m_1m_2P$；等价地，对 CPI 的贡献就是「一级失效率 × 二级命中时间」与「全局失效率 × 主存代价」两项。

??? note "证明"
    **要证**：$\mathrm{AMAT}=t_1+m_1t_2+m_1m_2P$，且按层展开与按项计费等价。

    **已知**：（1）每次访问先付 $t_1$；（2）以概率 $m_1$ 失效，再付 $t_2$；（3）以概率 $m_1m_2$ 在二级也失效，再付 $P$。

    **第一步**：按层次摊开。全部访问都付 $t_1$；一级失效的那 $m_1$ 部分再付 $t_2$；两级都失效的那 $m_1m_2$ 部分再付 $P$。

    **第二步**：相加得 $\mathrm{AMAT}=t_1+m_1t_2+m_1m_2P$，与 $t_1+m_1(t_2+m_2P)$ 恒等。

    **第三步**：代入数值验证。取 $t_1=1$、$m_1=0.02$、$t_2=20$、$m_1m_2=0.005$、$P=400$（周期）：$1+0.02\times20+0.005\times400=3.4$；按层展开为 $(2\%-0.5\%)\times20+0.5\%\times(20+400)+1=0.3+2.1+1=3.4$，两种算法一致。

    **结论**：全局失效率乘主存代价是主项，二级命中时间被一级失效率压缩成小项，因此两级 cache 的分工是「一级买命中时间、二级买失效率」。$\square$

因此一级 cache 只需小容量、小块，求短命中时间与更少的流水级；二级 cache 容量通常是 10 倍以上，用更大的块与更高的相联度求低失效率，因为命中时间不在关键路径上；三级 cache 把二级的失效代价降到 30～40 周期。

## 6. 3C 模型与优化取舍

失效按成因分三类，是判断「该动哪个旋钮」的定性工具。

!!! abstract "定义 6.1（3C 模型）"
    **强制失效**（compulsory）是块第一次被访问时的失效，也称冷启动失效；**容量失效**（capacity）是 cache 装不下程序执行期间所需的全部块、块被替换后又需重新调入造成的失效；**冲突失效**（conflict）是多个块争用同一组造成的失效，同容量全相联 cache 中不存在，亦称碰撞失效。

三类各有专属药方：强制失效靠加大块、预取或并行启动摊薄；容量失效靠增大容量或用分块提高复用；冲突失效靠提高相联度或改数据布局避开同余地址。但每个旋钮都会推动别的指标：增大容量拉长命中时间，提高相联度增加比较器，加大块提高失效代价。

| 手段 | 针对 | 收益（实测或公式） | 代价 |
| :--- | :--- | :--- | :--- |
| 加大块 | 强制失效 | 块内相邻字节一次搬完，失效率随块增大而降 | 失效代价随块近似线性上升，块过大时失效率反弹 |
| 提高相联度 | 冲突失效 | 64 KiB 数据 cache 上 1 路到 8 路：10.3% → 8.1%；跨容量看 1→2 路收益 20%～30%，2→4 路仅 1%～10% | 每个块位一个比较器，命中时间上升 |
| 多级 cache | 失效代价 | 一级 2%、二级 0.5% 时 CPI 由 9 降到 3.4 | 多一套 SRAM 与一次查找，命中时间略增 |
| 关键字优先、提早重启 | 失效代价 | 所需字一到就重启，不必等整块传完 | 数据访问顺序难预测，收益常被抵消 |
| 写缓冲 | 写直达的停顿 | 10% store、理想 CPI 1 时，无缓冲的 CPI 是 11 | 缓冲满时仍停顿，突发写会填满缓冲 |
| 写回 + 写分配 | 下层写流量 | 同一块多次写压成一次写回，脏块先进写回缓冲可省一半失效代价 | 脏位、一致性协议，替换时多一次写 |
| 指令/数据 cache 分离 | 带宽与端口冲突 | 带宽翻倍；32 KiB 时失效率 3.24%，混合 cache 也只有 3.18% | 同容量下失效率略高于混合 cache |
| 近似 LRU 或随机替换 | 替换元数据 | 两路时随机失效率约为精确 LRU 的 1.1 倍 | 相联度大时精确 LRU 的位数与更新时序不可承受 |
| 分块（软件） | 容量失效 | 对 $N\times N$ 矩阵乘法（分块边长 $b$）的数据访问字数从 $2N^{3}+N^{2}$ 降到 $2N^{3}/b+N^{2}$ | 只对规则循环有效，块参数 $b$ 要按 cache 容量选 |
| 预取与非阻塞访问 | 失效代价 | 失效期间仍可命中，多个失效的延迟可以重叠 | 预取可能取错，需高带宽存储与额外表项 |

预取与非阻塞不减少失效，只是让处理器在失效期间有活干；分块只改遍历顺序。

## 例题

!!! example "例 3.1（8 块直接映射 cache 的九次访问）"
    一个 8 个块位、每块一个字的空 cache，地址宽 5 位，索引取低 3 位、标签取高 2 位。处理器依次访问字地址 22、26、22、26、16、3、16、18、16。写出每次访问的索引、标签与命中情况，并指出哪一次换出了哪一块。

??? note "解答"
    逐次计算（$22=10110_2$、$26=11010_2$、$16=10000_2$、$3=00011_2$、$18=10010_2$）：

    | 次序 | 地址 | 索引 | 标签 | 结果 |
    | :-: | :--- | :-: | :-: | :--- |
    | 1 | 22 | 6 | 2 | 失效（块位为空） |
    | 2 | 26 | 2 | 3 | 失效（块位为空） |
    | 3 | 22 | 6 | 2 | 命中 |
    | 4 | 26 | 2 | 3 | 命中 |
    | 5 | 16 | 0 | 2 | 失效（块位为空） |
    | 6 | 3 | 3 | 0 | 失效（块位为空） |
    | 7 | 16 | 0 | 2 | 命中 |
    | 8 | 18 | 2 | 2 | 失效，换出标签 3 的 26 |
    | 9 | 16 | 0 | 2 | 命中 |

    九次访问 5 次失效，失效率 $5/9\approx55.6\%$。序列里只有 5 个不同的块地址（22、26、16、3、18），恰好等于失效次数，所以这 5 次全是强制失效：18 与 26 都落在索引 2 上，第 8 次访问把 26 顶掉。若接着访问 26，它会因标签 $3\neq2$ 而失效——这就是直接映射冲突失效的典型形态。

!!! example "例 3.2（同一序列在三种组织下的失效次数）"
    三个小 cache 各含 4 个数据块、每块 1 个字：一个直接映射、一个两路组相联、一个全相联。块地址序列为 0、8、0、6、8，组相联与全相联均用 LRU。分别求失效次数。

??? note "解答"
    直接映射：块地址 mod 4 得块位，$0\bmod4=0$、$8\bmod4=0$、$6\bmod4=2$。0 失效入块位 0；8 失效踢掉 0；0 失效踢掉 8；6 失效入块位 2；8 失效踢掉 0——5 次访问 5 次失效。

    两路组相联：块地址 mod 2 得组号，0、8、0、6、8 全部落在组 0（4 个块位分成 2 组）。0 失效；8 失效，组内为 {0, 8}；0 命中；6 失效，因 8 比 0 更久未被访问，按 LRU 换出 8，组内为 {0, 6}；8 失效，换出 0，组内为 {8, 6}。共 4 次失效。

    全相联：一个组 4 个块位。0 失效；8 失效；0 命中；6 失效，装入后恰好装满 {0, 8, 6}；8 命中。共 3 次失效。

    3 次是下界，因为只有 3 个不同的块地址。结论是「容量与相联度不独立」：cache 增至 8 个块位时，两路组相联也不会替换，失效次数与全相联相同——相联度买到的是组内块位，只有容量已紧时才有用。

!!! example "例 5.1（加一级 cache 的增速）"
    某处理器全在一级 cache 命中时 CPI 为 1.0，时钟频率 4 GHz。主存访问时间 100 ns，含全部失效处理。一级 cache 的失效率为 2%。现增加一个访问时间 5 ns（命中、失效相同）、容量足够大、能把失效率降到 0.5% 的二级 cache。求增速。

??? note "解答"
    时钟周期 $1/4\,\mathrm{GHz}=0.25$ ns，故主存失效代价 $100/0.25=400$ 个周期，二级 cache 命中时间 $5/0.25=20$ 个周期。只有一级 cache 时

    $$
    \mathrm{CPI}=1.0+2\%\times400=9.0
    $$

    加上二级后，一级失效先付 20 周期，只有在二级也失效（全局失效率 0.5%）时才付主存的 400 周期：

    $$
    \mathrm{CPI}=1.0+2\%\times20+0.5\%\times400=1+0.4+2.0=3.4
    $$

    增速 $9.0/3.4\approx2.6$ 倍。换个算法结果相同：二级命中部分 $(2\%-0.5\%)\times20=0.3$，主存部分 $0.5\%\times(20+400)=2.1$，三项相加仍是 $3.4$。注意二级 cache 的局部失效率是 $0.5\%/2\%=25\%$，看起来很糟，但每条指令真正访问主存的概率只有 0.5%——把局部失效率当成全局失效率，是评估多级 cache 时最常见的误读。

## 习题

1. 某 32 位机器有 16 KiB 数据 cache，块大小 4 字（16 B），两路组相联，每块含 1 位有效位与 1 位脏位。求块数、组数、块内偏移与组号、标签的位宽，以及 cache 的总位数；若同容量改为直接映射，这些量如何变化？
2. 某处理器的理想 CPI 为 1.0，一级 cache 失效率 6%，二级 cache 命中时间 15 周期，全局失效率 1%，主存失效代价 300 周期（每次一级失效都先查二级）。求实际 CPI 与二级 cache 的局部失效率。
3. 对 $N=1024$ 的矩阵乘法，取分块边长 $b=32$。不分块与分块两种写法各需访问多少个存储数据字？倍数是多少？

??? note "习题答案"
    **1.** 块数 $16\,\mathrm{KiB}/16\,\mathrm{B}=1024$，每块数据 $4\times32=128$ 位。两路时组数 $1024/2=512=2^{9}$，块内偏移 $\log_2 16=4$ 位、组号 9 位，标签 $32-4-9=19$ 位；总位数 $1024\times(128+19+2)=152\,576$ 位，即 18.625 KiB，比数据多 2.625 KiB。改成直接映射后组数 1024、块内偏移仍 4 位、组号 10 位，标签 18 位，总位数 $1024\times(128+18+2)=151\,552$ 位，少了 1024 位：每块省 1 位标签，代价是组内比较器从 2 个减为 1 个、冲突失效重新出现。

    **2.** 每次一级失效都要先付二级的 15 周期，只有在二级也失效时才再付 300 周期：$\mathrm{CPI}=1.0+6\%\times15+1\%\times300=1+0.9+3.0=4.9$。二级的局部失效率为 $1\%/6\%\approx16.7\%$，全局失效率只有 1%，两者的差别正是两级 cache 存在的意义。

    **3.** 不分块时最坏情形要访问 $2N^{3}+N^{2}=2\times2^{30}+2^{20}\approx2.148\times10^{9}$ 个字；按 $b\times b$ 子块遍历后为 $2N^{3}/b+N^{2}=2^{31}/32+2^{20}\approx6.82\times10^{7}$ 个字。比值 $2.148\times10^{9}/6.82\times10^{7}\approx31.5$，即访问量降到 $1/31.5$——块参数越大，缩减越多，直到一个子块的三个数组装不下 cache。

## 相关页面

- 先修：[RISC-V 指令集](rv-isa.md)、[处理器：数据通路与控制器](rv-datapath.md)、[流水线处理器](rv-pipeline.md)
- 后续：[虚拟存储、虚拟机与可靠存储](virtual-memory.md)、[存储技术与 RAID](storage-and-raid.md)
- 同模块：[计算机组成（RISC-V）](index.md)、[计算机算术：整数与浮点](rv-arithmetic.md)
- 延伸：[虚拟内存](../os/virtual-memory.md)、[内存管理策略](../os/memory.md)
- 横向对照：[冯·诺依曼模型](../ics/von-neumann.md)、[计算机系统概论 (ICS)](../ics/index.md)

</details>

---

### 34. 操作系统｜同步与互斥

- **页面**：[同步与互斥](../docs/cs/systems/os/sync.md)
- **审阅结论**：**小修**
- **选页理由**：选同步互斥机制页，6 节覆盖临界区、Peterson、硬件同步、信号量/管程、经典问题、死锁与饥饿。
- **篇幅**：8,165 → 7,335 字符（重写后为原页的 89.8%）
- **清晰**：互斥/前进/有限等待三条件先定义，再逐个验证算法与信号量，例题把并发场景落到了具体计数。
- **简洁**：8,165 → 7,335 字符（89.8%），4 例 4 题，是这批页面里更偏“精简”的一页，主线仍完整。
- **合理**：符合操作系统模板；管程的 signal 语义只写了“不转移控制、等待者重新竞争”，但没有点名是 Mesa 语义。
- **建议**：
  1. §5.1 有界缓冲后可补一句不变量：`empty + full = n` 且 `mutex` 仅为 0/1，说明为何 `wait` 顺序不能互换。
  2. §4.2 明确这是 Hoare 还是 Mesa 语义（当前描述对应 Mesa），避免与教材的 Hoare 管程混淆。

<details>
<summary>展开重写后的完整页面（194 行，7,335 字符）</summary>

# 同步与互斥

多个进程并发访问共享数据时，结果可能取决于指令交错的偶然顺序，这就是**竞争条件**。本页从临界区问题出发，依次介绍 Peterson 算法、原子指令、信号量与管程，再用三个经典问题检验它们，最后区分死锁与饥饿。

!!! tip "前置与后续"
    前置：[进程与线程](process.md)、[进程调度](scheduling.md)。后续：[死锁](deadlock.md)。相关：[多处理器与实时调度](multiprocessor-realtime.md)、[Linux 与 Windows 实例及演化](case-studies.md)。分工：本页讲互斥协议与同步原语；死锁的必要条件、资源分配图与银行家算法见[死锁](deadlock.md)。

## 1. 临界区问题

两个线程共享 `count`，各执行 100000 次 `count++`；一次 `count++` 分为读内存、寄存器加一、写回内存三步。若指令流交错，两个线程可能都读到同一旧值，各加一后写回，导致一次自增丢失，结果小于 200000 且随调度变化。

!!! abstract "定义 1.1（竞争条件与临界区）"
    竞争条件（race condition）指多个进程并发访问并修改共享数据时，最终结果取决于指令执行相对时序的情形。访问共享数据的代码段称为**临界区**（critical section）。临界区问题要求设计一种协议，使进程进入临界区前申请许可、退出后释放许可。

!!! abstract "定义 1.2（临界区协议的正确性条件）"
    一个正确的临界区协议必须同时满足：

    - **互斥**（mutual exclusion）：任一时刻至多一个进程在临界区内执行；
    - **前进**（progress）：临界区空闲且有进程希望进入时，必须允许其中一个进入，选择不能无限推迟；
    - **有限等待**（bounded waiting）：进程从申请进入起，到被允许进入之间，其他进程进入临界区的次数有上界。

互斥保证正确性，前进与有限等待防止停滞与饥饿。

## 2. Peterson 算法

### 2.1 算法描述

Peterson 算法用于两进程互斥。设进程编号 $i\in\{0,1\}$，另一方 $j=1-i$；共享变量为布尔数组 `flag[2]` 与整数 `turn`，初值分别为 false 与 0。进程 $P_i$ 的协议：

1. 置 `flag[i] = true`，表示想进入；
2. 置 `turn = j`，把优先权让给对方；
3. 当 `flag[j] == true` 且 `turn == j` 时循环等待；
4. 进入临界区；
5. 退出时置 `flag[i] = false`。

`flag` 表达意愿，`turn` 解决平局。

!!! abstract "定理 2.1（Peterson 算法的正确性）"
    在只有两个进程、读写具有顺序一致性且每个赋值原子完成的假设下，Peterson 算法满足互斥、前进与有限等待。

??? note "证明"
    **要证**：在定理 2.1 的假设下，Peterson 算法对任意执行都满足互斥、前进与有限等待。

    **互斥**：反设 $P_0$ 与 $P_1$ 同时在临界区，则 `flag[0]`、`flag[1]` 都为 true。设进入前最后一次写 `turn` 的是 $P_i$，写入 `turn = j`。$P_j$ 要进入，必须更早置 `flag[j] = true` 并写 `turn = i`，否则其写入更晚，与“最后一次写”矛盾；于是 $P_i$ 检查时 `flag[j]` 为 true 且 `turn == j`，只能等待，矛盾。

    **前进**：若 $P_j$ 不想进入，`flag[j] == false`，$P_i$ 立即通过；若两者都想进入，`turn` 取 0 时 $P_0$ 通过、取 1 时 $P_1$ 通过，总有一个能进入。

    **有限等待**：设 $P_i$ 已置 `flag[i] = true`。若 $P_j$ 先进入，退出时置 `flag[j] = false`，$P_i$ 即可进入；若 $P_j$ 再次竞争，它置 `turn = i`，使 $P_i$ 的等待条件 `turn == j` 为假，$P_i$ 仍能进入。故 $P_i$ 最多等待 $P_j$ 一次。$\square$

### 2.2 适用条件与局限

Peterson 算法只适用于两个进程，并依赖**顺序一致性**：编译器和 CPU 可能重排读写，改变 `flag` 与 `turn` 的写入顺序而使其失效；实际系统因此依赖原子指令或内存屏障（见 §3）。

## 3. 硬件同步

### 3.1 内存屏障

**内存屏障**（memory barrier 或 memory fence）强制排序：之前的读写全部完成后，之后的读写才能开始。**编译器屏障**只阻止编译器重排，不产生硬件开销；**硬件屏障**还刷新写缓冲、维护缓存一致性，延迟可观。

### 3.2 原子指令与自旋锁

!!! abstract "定义 3.1（原子指令与自旋锁）"
    原子指令（atomic instruction）是不可分割地完成读-改-写的一条硬件指令：`test_and_set(&lock)` 返回 `lock` 的旧值并把 `lock` 置为 true，`compare_and_swap(&value, expected, new)` 在 `value == expected` 时写入 `new` 并返回旧值。**自旋锁**（spinlock）是反复执行原子指令等待锁的互斥结构。

自旋锁的实现是循环执行 `while (test_and_set(&lock)) ;`，返回 false 时进入临界区，退出时执行 `lock = false`；等待期间不让出 CPU，称为**忙等待**（busy waiting）。

!!! abstract "定理 3.1（自旋锁的互斥性）"
    若 `test_and_set` 是原子的且 `lock` 初值为 false，则任意时刻至多一个进程进入临界区。

??? note "证明"
    **要证**：任意时刻至多一个进程能走出自旋循环进入临界区，即不可能有两个进程同时持锁。

    **第一步**：第一个进入临界区的进程必在某次 `test_and_set` 中读到 false 并把 `lock` 置为 true。此后其他进程读到的都是 true，只能继续循环，无法通过。

    **第二步**：持锁进程退出时执行 `lock = false`，下一次 `test_and_set` 才可能读到 false。由于该指令原子完成，“读取 false”与“置为 true”之间没有空隙，同一时刻只有一个进程能读到 false。$\square$

自旋锁适合临界区短、处理器多的场景；单处理器上忙等待会浪费整个时间片，应改用阻塞锁。

## 4. 信号量与管程

### 4.1 信号量

!!! abstract "定义 4.1（信号量）"
    信号量（semaphore）是一个整型变量 $S$，只能通过两个原子操作访问：`wait(S)` 在 $S>0$ 时把 $S$ 减一，否则阻塞；`signal(S)` 把 $S$ 加一，并唤醒一个等待的进程。初值为 1 的信号量称为**互斥锁**（mutex），初值为 $k$ 的计数信号量可控制同时访问资源的进程数。

用二值信号量实现互斥的协议是进入前 `wait(mutex)`、退出后 `signal(mutex)`；初值为 0 时用于**同步**（ordering）：一个进程 `signal` 表示事件发生，另一个进程 `wait` 等待它。

!!! abstract "定理 4.1（信号量互斥）"
    若互斥信号量初值为 1，且每个进程都成对调用 `wait` 与 `signal`，则任意时刻至多一个进程处于临界区。

??? note "证明"
    **要证**：已执行 `wait` 而尚未执行 `signal` 的进程至多只有一个，即任意时刻临界区内至多一个进程。

    **第一步**：第一个执行 `wait` 的进程把 $S$ 从 1 减为 0 并进入临界区；在其 `signal` 之前，其他进程执行 `wait` 都看到 0，只能阻塞。于是“临界区内有进程”与“$S=0$”同步变化，这是互斥的关键不变量。

    **第二步**：临界区内的进程执行 `signal` 后 $S$ 恢复为 1，恰好唤醒一个等待者，被唤醒者把 $S$ 减为 0 后进入。故任意时刻临界区内至多一个进程。$\square$

信号量的实现必须保证 `wait`、`signal` 原子（单处理器关中断，多处理器用原子指令或自旋锁）；阻塞实现用等待队列，`signal` 唤醒队首，避免忙等待。

使用不当会导致**死锁**或**饥饿**；**优先级反转**（priority inversion）见[多处理器与实时调度](multiprocessor-realtime.md)。

### 4.2 管程

!!! abstract "定义 4.2（管程）"
    管程（monitor）是把共享变量与操作这些变量的过程封装在一起的高级同步构造，保证任意时刻至多一个进程在管程内活动。管程内的**条件变量**（condition variable）提供 `wait` 与 `signal`，用于在条件不满足时让出管程。

管程的互斥由编译器自动加锁；条件变量的 `wait` 释放管程锁并阻塞，`signal` 只唤醒一个等待者且不计数，被唤醒者需重新竞争管程锁。

## 5. 经典同步问题

### 5.1 有界缓冲问题

生产者把数据放入容量为 $n$ 的缓冲区，消费者取出；满时生产者等待，空时消费者等待。用三个信号量：`empty = n` 记录空槽数，`full = 0` 记录满槽数，`mutex = 1` 保护缓冲区。

- 生产者：`wait(empty)` → `wait(mutex)` → 放入数据 → `signal(mutex)` → `signal(full)`；
- 消费者：`wait(full)` → `wait(mutex)` → 取出数据 → `signal(mutex)` → `signal(empty)`。

两个 `wait` 的顺序不能交换：若生产者先 `wait(mutex)` 再 `wait(empty)`，缓冲区满时它会持锁阻塞，消费者无法取得锁来取数据，系统死锁。

### 5.2 读者-作者问题

多个读者可同时读，作者必须独占。第一类方案用 `readcount` 记录读者数、`mutex` 保护计数、`wrt` 保证作者独占。读者的协议：

1. `wait(mutex)`，`readcount++`；
2. 若 `readcount == 1`，执行 `wait(wrt)`；
3. `signal(mutex)` 后读取数据；
4. 读完后 `wait(mutex)`，`readcount--`；
5. 若 `readcount == 0`，执行 `signal(wrt)`，再 `signal(mutex)`。

该方案中作者可能**饥饿**：读者源源不断时作者等不到 `wrt`。第二类方案让作者优先，读者在作者等待时不得进入，但读者可能饥饿。

### 5.3 哲学家就餐问题

五位哲学家围坐圆桌，每两人之间一根筷子；需同时拿起左右两根才能进餐。若所有哲学家同时拿起左边的筷子再等右边，就会形成循环等待而死锁。

常见解法：最多四位哲学家同时上桌；两根筷子都可用时一次拿起（管程或原子操作）；采用**非对称顺序**，奇数号先拿左筷、偶数号先拿右筷。

## 6. 死锁与饥饿的区别

!!! abstract "定义 6.1（死锁与饥饿）"
    死锁（deadlock）是一组进程互相等待对方持有的资源，导致每个进程都无法继续执行的状态；饥饿（starvation）是某个进程因调度或资源分配策略长期得不到所需资源而无限等待的状态。

死锁中的进程一定在饥饿，但饥饿不一定由死锁引起：死锁有一个**循环等待**的集合，集合内无人能推进；饥饿可能只是某进程优先级过低，系统整体仍在运行。死锁需终止进程或抢占资源（见[死锁](deadlock.md)），饥饿可用老化缓解。

## 例题

!!! example "例 1.1（竞争条件的丢失更新）"
    两个线程各执行 100000 次 `count++`，`count` 初值为 0；每次 `count++` 由“读、加、写”三步组成且没有同步。说明最终结果可能小于 200000 的原因。

??? note "解答"
    设两个线程都读到 `count = 5`，各自加一得到 6，再先后写回，最终仍为 6 而非 7，一次自增丢失。若丢失 $k$ 次，最终结果为 $200000-k$；$k=0$ 时与串行一致。

!!! example "例 2.1（Peterson 算法的执行）"
    两个进程同时尝试进入临界区：$P_0$ 执行 `flag[0]=true; turn=1`，$P_1$ 执行 `flag[1]=true; turn=0`。设 $P_1$ 的 `turn=0` 写在 $P_0$ 的 `turn=1` 之后，谁先进入？

??? note "解答"
    最终 `turn=0`。$P_0$ 检查时 `flag[1]=true` 而 `turn==1` 为假，故 $P_0$ 通过；$P_1$ 检查时 `flag[0]=true` 且 `turn==0` 为真，故 $P_1$ 等待。$P_0$ 先进入。

!!! example "例 5.1（有界缓冲的信号量取值）"
    缓冲区容量 $n=3$，初始为空。生产者放入 2 个数据，消费者取走 1 个，生产者再放入 2 个。求 `empty`、`full`、`mutex` 的值。

??? note "解答"
    初始 `empty=3, full=0, mutex=1`。放入 2 个后 `empty=1, full=2`；取走 1 个后 `empty=2, full=1`；再放入 2 个后 `empty=0, full=3`。`mutex` 每次操作前后都回到 1。

!!! example "例 5.2（哲学家就餐的死锁）"
    五位哲学家同时拿起左边的筷子，描述此时状态并给出一种破坏死锁的改法。

??? note "解答"
    每根筷子都被其右边的哲学家持有，而每位哲学家又等待右边的筷子，形成长度为 5 的循环等待，无人能进餐。

    改法之一是规定最多四位同时上桌，由信号量 `room = 4` 控制；这样至少有一位能拿到两根筷子，打破循环等待。

## 习题

1. 用 `test_and_set` 实现的自旋锁在单处理器上为何可能浪费大量 CPU 时间？应如何改进？
2. 二值信号量初值为 1，三个进程都执行 `wait(S); 临界区; signal(S);`，说明任意时刻至多一个进程在临界区，并指出若某进程忘记 `signal` 会发生什么。
3. 读者-作者问题中，第一类方案为什么可能使作者饥饿？给出一种作者优先的改进思路。
4. 用信号量实现 $n$ 个线程的**屏障**（barrier）：所有线程到达后才能继续，写出思路。

??? note "习题答案"
    **1.** 单处理器上自旋的线程不让出 CPU，其他线程无法运行，锁的持有者也无法被调度来释放锁，只会空转。改进是让等待者阻塞，由释放者唤醒。

    **2.** 初值 1，第一个 `wait` 把值减为 0，其余进程阻塞；`signal` 把值恢复为 1 并唤醒一个等待者。若忘记 `signal`，信号量永远为 0，其余进程永久阻塞，形成饥饿甚至死锁。

    **3.** 只要至少有一个读者在读，后来的读者都能直接进入，作者必须等待所有读者离开；若读者不断到达，作者永远等不到 `wrt`。改进是引入写者优先信号量：写者到达后阻止新读者进入，已有读者离开即获写权限。

    **4.** 设 `mutex=1` 保护计数器 `count`，`barrier=0` 为屏障信号量。每个线程执行 `wait(mutex); count++; signal(mutex);`，若 `count < n` 则 `wait(barrier)` 阻塞；最后一个到达的线程把 `count` 清零并连续 `signal(barrier)` $n-1$ 次，唤醒所有等待者。

## 相关页面

- 先修：[进程与线程](process.md)、[进程调度](scheduling.md)
- 后续：[死锁](deadlock.md)
- 相关：[多处理器与实时调度](multiprocessor-realtime.md)、[操作系统结构与服务](structure.md)、[汇编语言与栈](../ics/assembly.md)
- 实例与延伸：[Linux 与 Windows 实例及演化](case-studies.md)

</details>

---

### 35. 计算机网络｜传输层与可靠数据传输

- **页面**：[传输层与可靠数据传输](../docs/cs/systems/network/transport.md)
- **审阅结论**：**小修**
- **选页理由**：选协议机制页，4 个教学节覆盖服务模型、UDP、可靠传输机制、GBN/SR 窗口与利用率。
- **篇幅**：9,529 → 8,524 字符（重写后为原页的 89.5%）
- **清晰**：服务模型—UDP—rdt—GBN/SR 的路线清楚，UDP 检验和与窗口利用率都有可算例。
- **简洁**：9,529 → 8,524 字符（89.5%），5 例 4 题，删去 TCP/UDP 逐条对照后更紧凑。
- **合理**：符合计算机网络模板；§3 把 rdt1.0–3.0 的演进压成一段，信息密度偏高，读者不易横向比较。
- **建议**：
  1. 把 rdt1.0–3.0 的演进改成一张四列表（版本/新增机制/解决的问题/仍缺什么），本节会更好扫读。
  2. 定理 2.2 可补一个“突发多比特错误”或“抵消性错误”的具体字节例子，说明检验和的边界。

<details>
<summary>展开重写后的完整页面（190 行，8,524 字符）</summary>

# 传输层与可靠数据传输

传输层把网络层“主机到主机、尽力而为”的交付，转换成应用层所期望的“进程到进程”服务。本页讨论多路复用与分解、无连接传输、可靠数据传输的演进、停等与流水线协议的利用率，以及回退 N 步与选择重传的窗口约束。本页只讲传输层机制；TCP 的连接管理与拥塞控制见 [TCP 与拥塞控制](tcp.md)，网络层的承载见 [网络层：数据平面](network-layer.md)。

!!! tip "前置与后续"
    前置：[因特网与分层体系](layers.md)（分层与封装）、[应用层](application.md)（进程与套接字）。后续：[TCP 与拥塞控制](tcp.md)、[网络层：数据平面](network-layer.md)。

## 1. 传输层的位置与服务模型

网络层用 IP（网际协议，Internet Protocol）数据报把分组送到目的主机，不关心主机里的进程；传输层把交付细化到进程，并通过多路复用与分解把报文段交给正确的进程。

!!! abstract "定义 1.1（传输层与逻辑通信）"
    传输层为不同主机上的应用进程提供**逻辑通信**（logical communication）：应用看似直接对话，实际数据要经过整个网络核心。

    传输层把**主机到主机**的交付细化到**进程**；应用报文加首部形成**报文段**（segment），网络层再封装成**数据报**（datagram）。

    两个传输层协议：

    - **TCP**（传输控制协议，Transmission Control Protocol）：面向连接（需握手建立连接并维护状态）、可靠、按序的字节流服务；**流量控制**（flow control）防接收方被压垮，**拥塞控制**（congestion control）防网络被压垮；首部至少 $20$ 字节。
    - **UDP**（用户数据报协议，User Datagram Protocol）：无连接、不可靠、不保证顺序，无流量控制与拥塞控制；首部固定 $8$ 字节。

    端口号为 $16$ 位整数（$0\sim65535$），$0\sim1023$ 为**周知端口**（well-known port）。

!!! abstract "定义 1.2（多路复用、多路分解与套接字标识）"
    **多路复用**（multiplexing）：源主机从多个**套接字**（socket）收集数据，为每块数据加上含端口号的首部，封装成报文段后交给网络层。

    **多路分解**（demultiplexing）：目的主机检查首部，把报文段交给正确的套接字。

    **UDP 套接字**由二元组（目的 IP 地址，目的端口号）标识，**TCP 套接字**由四元组（源 IP 地址，源端口号，目的 IP 地址，目的端口号）标识；UDP 只按（目的 IP 地址，目的端口号）区分，TCP 中源 IP 或源端口不同就是不同连接，`accept` 为每条连接创建新套接字。

!!! example "例 1.1（多路分解）"
    服务器 S 的 IP 为 `203.0.113.5`，在端口 80 上提供 Web 服务。它先后收到两个报文段：A 的源 IP 为 `192.168.1.10`、源端口 `5000`；B 的源 IP 为 `192.168.1.11`、源端口 `5000`；目的端口均为 80。若传输层为 UDP 或 TCP，S 各把它们交给几个套接字？

??? note "解答"
    **UDP**：分解键为（`203.0.113.5`，80），两个报文段交给**同一个** UDP 套接字；源地址不参与分解，应用若要区分客户，须从 `recvfrom` 返回的地址读取。

    **TCP**：A、B 的源 IP 不同，四元组不同，属于**两条不同的连接**，交给两个不同的连接套接字。$\square$

UDP 把可靠性与拥塞控制交给应用（见 [软件定义网络与 QUIC](sdn-quic.md)），TCP 则用连接状态与首部开销换取可靠交付。

## 2. UDP：无连接传输

UDP 只增加端口复用与差错检测，代价是应用必须自己处理丢失、乱序与拥塞。

!!! abstract "定义 2.1（UDP 报文段）"
    **UDP 报文段**由 $8$ 字节首部与数据组成。首部含四个 $16$ 位字段：

    - **源端口号**：发送进程的端口；
    - **目的端口号**：接收进程的端口，供多路分解使用；
    - **长度**：首部加数据的总字节数；
    - **检验和**（checksum）：把首部、数据与伪首部按 $16$ 位字做反码求和后取反。

    **伪首部**（pseudo-header）含源 IP 地址、目的 IP 地址、协议号与 UDP 长度，只参与检验和，不发送；检验和不覆盖 IP 首部的其余字段，由端系统计算、中间节点不重算，是端到端的。IPv4 中检验和可取全 $0$，IPv6 中强制计算。

    UDP 不握手、不维护连接状态，不保证可靠交付与顺序，也不进行拥塞控制；DNS、DHCP、RTP、SNMP 等使用它，因为宁可丢报文。

!!! abstract "定理 2.2（UDP 检验和的检错能力）"
    设 UDP 检验和由所有 $16$ 位字按反码算术求和后取反得到，接收方把包括检验和在内的所有 $16$ 位字相加，结果为全 $1$ 判为无错。该检验和能发现所有单比特差错，但若一个字加 $1$、另一个字减 $1$，检验和不变，这类多比特差错无法检出。

??? note "推导"
    **目标**：说明单比特差错一定改变检验和，而存在两个字的改变使反码和保持不变，从而检验和会漏检这类差错。

    单个比特翻转使某个 $16$ 位字改变 $\pm2^{j}$（$0\le j\le15$）；反码和按模 $2^{16}-1$ 计算，$2^{j}\not\equiv0\pmod{2^{16}-1}$，故总和与检验和必变，单比特差错必被发现。

    设原来的两个字为 $w_1,w_2$，收到的字为 $w_1'=w_1+1$、$w_2'=w_2-1$（按 $16$ 位反码算术且不引起溢出回绕），则

    $$w_1'+w_2'=(w_1+1)+(w_2-1)=w_1+w_2,$$

    所有字的和不变，检验和自然不变，接收方仍判为无错。故检验和只做**差错检测**（error detection），不能保证检出所有差错；更强保护用 CRC（循环冗余检验，Cyclic Redundancy Check，见 [链路层与局域网](link.md)）。$\square$

!!! example "例 2.1（计算 UDP 检验和）"
    某 UDP 报文段总长 $12$ 字节：源端口 `0x1234`、目的端口 `0x0035`、长度 `0x000C`、检验和字段先置为 `0x0000`，数据为两个 $16$ 位字 `0x4652` 与 `0x4943`。求检验和并验证接收方的计算；若传输中 `0x4652` 变成 `0x4653`、`0x4943` 变成 `0x4942`，会发生什么？

??? note "解答"
    按反码算术累加：`0x1234 + 0x0035 + 0x000C + 0x4652 + 0x4943 = 0xA20A`；取反得检验和 `0x5DF5`。接收方把包括检验和在内的六个字相加：`0xA20A + 0x5DF5 = 0xFFFF`，判为无错。若 `0x4652` 加 $1$、`0x4943` 减 $1$，两者之和不变，检验和仍为 `0x5DF5`，接收方会漏检。$\square$

## 3. 可靠数据传输原理

底层信道可能发生比特差错、丢失或乱序；可靠数据传输协议（reliable data transfer，rdt）要保证不丢失、不重复、按序交付，它不是单一机制，而是五类机制的反复组合。

!!! abstract "定义 3.1（可靠数据传输的五个基本机制）"
    适用于不可靠信道上的发送方与接收方。可靠数据传输向上提供**不丢失、不重复、按序交付**的服务，其基本机制为：

    - **差错检测**（error detection）：检验和等冗余字段；
    - **确认**（acknowledgment，ACK）与**否认**（negative acknowledgment，NAK）：反馈接收是否正确；
    - **序号**（sequence number）：识别重复与乱序，匹配 ACK；
    - **定时器**（timer）：超时重传未确认分组；
    - **滑动窗口**（sliding window）：多分组同时在途，即**流水线**（pipelining）。

    五个机制按需引入：rdt1.0 信道完全可靠；rdt2.0 处理比特差错，加检验和与 ACK/NAK；rdt2.1 处理 ACK/NAK 自身出错或丢失，加 $0/1$ 序号；rdt2.2 用带序号 ACK 取代 NAK；rdt3.0 处理丢包，加定时器与超时重传。

定时器太短会误重传慢分组，太长则修复丢包慢；实际协议用往返时延的动态估计值设置超时（见 [TCP 与拥塞控制](tcp.md)）。

!!! abstract "定理 3.2（停等与窗口协议的信道利用率）"
    设分组长 $L$ 比特、链路速率 $R$ 比特每秒、往返时延 $\mathrm{RTT}$（round-trip time，从分组发送完毕到收到确认的时间），忽略确认传输与处理时间，且无差错、无丢包。**停等协议**（stop-and-wait）每发一个分组就等确认，信道利用率（发送数据时间占总时间比例）为

    $$U=\frac{L/R}{\mathrm{RTT}+L/R}.$$

    窗口为 $N$ 时，至多 $N$ 个分组同时在途，利用率为

    $$U_N=\min\left\{1,\ \frac{NL}{R\cdot\mathrm{RTT}+L}\right\}.$$

??? note "推导"
    **目标**：推出 $U=\dfrac{L/R}{\mathrm{RTT}+L/R}$ 与 $U_N=\min\{1,NL/(R\cdot\mathrm{RTT}+L)\}$。

    停等协议一个周期：发送分组需 $L/R$ 秒，发完后等确认需 $\mathrm{RTT}$ 秒，共 $\mathrm{RTT}+L/R$ 秒，其中传输数据 $L/R$ 秒，故 $U=\dfrac{L/R}{\mathrm{RTT}+L/R}$。

    窗口为 $N$ 时，连续发送 $N$ 个分组需 $NL/R$ 秒，第一个确认在 $L/R+\mathrm{RTT}$ 秒后到达；若 $NL/R<\mathrm{RTT}+L/R$，周期为 $\mathrm{RTT}+L/R$，发送 $NL$ 比特，故 $U_N=NL/(R\cdot\mathrm{RTT}+L)$，否则 $U_N=1$。合并即 $U_N=\min\{1,NL/(R\cdot\mathrm{RTT}+L)\}$。$\square$

!!! example "例 3.1（停等协议有多浪费）"
    分组长 $L=1000$ B，链路速率 $R=1$ Gbps，往返时延 $\mathrm{RTT}=30$ ms。求停等协议的利用率；窗口 $N=100$ 时又是多少？

??? note "解答"
    $L/R=1000\times8/10^{9}=8$ 微秒。由定理 3.2，

    $$U=\frac{8\times10^{-6}}{30\times10^{-3}+8\times10^{-6}}\approx2.7\times10^{-4},$$

    利用率约 $0.027\%$，链路只跑出约 $267$ kbps。窗口 $N=100$ 时

    $$U_N=\frac{100\times8000}{10^{9}\times30\times10^{-3}+8000}\approx2.7\%.$$

    $\square$

## 4. 流水线协议：回退 N 步与选择重传

窗口机制让多个分组同时在途；接收方如何处理乱序、发送方如何确认与重传，有回退重传与选择重传两种方案，两者都受序号空间约束。

!!! abstract "定义 4.1（回退 N 步与选择重传）"
    设发送窗口大小为 $N$，序号空间有 $2^k$ 个序号。

    **回退 N 步协议**（Go-Back-N，GBN）：发送窗口为 $N$，窗口内分组可连续发送；接收窗口为 $1$，**只按序接收**，乱序分组丢弃并重复最近正确按序分组的 ACK。GBN 用**累积确认**（cumulative ACK）：ACK $n$ 表示序号 $n$ 及之前的分组都已收到。发送方只为最早未确认分组维护一个定时器，超时后重传该分组及其后所有已发分组。

    **选择重传协议**（Selective Repeat，SR）：收发双方各维护大小为 $N$ 的窗口；接收方对每个正确到达的分组单独确认并**缓存**乱序分组；发送方为每个未确认分组各设一个定时器，超时只重传那一个。

!!! abstract "定理 4.2（窗口大小与序号空间）"
    设序号空间有 $2^{k}$ 个序号，窗口大小为 $N$。则 GBN 必须有 $N\le2^{k}-1$，SR 必须有 $N\le2^{k-1}$；超过上界时，接收方会把重传的旧分组当作新分组，造成重复交付。

??? note "证明"
    **要证**：GBN 的窗口必须满足 $N\le2^{k}-1$，SR 的窗口必须满足 $N\le2^{k-1}$；超过上界时必然出现重复交付。

    **GBN**：若 $N=2^{k}$，发送方发出 $0,\dots,2^{k}-1$，接收方按序收齐并回累积 ACK，但 ACK 全丢；发送方超时重传 $0$，接收方期待 $2^{k}\equiv0\pmod{2^{k}}$，会把 $0$ 当新分组。$N>2^{k}$ 时窗口内还会出现重复序号，更不可行。故 $N\le2^{k}-1$。

    **SR**：设 $N>2^{k-1}$。发送方发出 $0,\dots,N-1$，接收方收齐并逐个确认后窗口滑到 $[N,2N-1]$（模 $2^k$），但确认全丢；因 $2N>2^k$，该区间绕回覆盖 $0$，发送方重传的旧 $0$ 会被当作新分组。故 $N\le2^{k-1}$；取等号时新旧窗口不重叠。$\square$

差别集中在五处：接收窗口（GBN 为 $1$，SR 为 $N$）、确认（GBN 累积确认，SR 逐分组确认）、定时器（GBN 一个，SR 每分组一个）、重传范围（GBN 回退重传丢失分组及其后所有已发分组，SR 只重传超时的那一个）、接收缓存（GBN 不需要，SR 最多缓存 $N-1$ 个乱序分组）。GBN 用“多传”换“少记”，SR 用“多记”换“少传”；差错率低时 GBN 更简单，差错率高或带宽时延积大时 SR 更合适。TCP 介于两者之间：累积确认加单个定时器，用三个重复 ACK 触发快速重传；其 $16$ 位窗口字段需缩放选项覆盖长肥管道。

## 例题

!!! example "例 5.1（GBN 与 SR 的重传代价）"
    序号空间 $2^{3}=8$，窗口 $N=4$。发送方连续发送 $0,1,2,3$，其中分组 $1$ 丢失，分组 $2,3$ 正确到达但乱序，ACK 均正确返回。分别说明 GBN 与 SR 的行为，并比较重传的分组数。

??? note "解答"
    **GBN**：接收方按序收到 $0$，回 ACK $0$；$2,3$ 乱序被丢弃，重复 ACK $0$。分组 $1$ 超时，发送方重传 $1,2,3$，共 $3$ 个分组。

    **SR**：接收方收到 $0$ 回 ACK $0$，收到 $2$、$3$ 各回 ACK 并缓存；分组 $1$ 超时后只重传 $1$，随后把 $1,2,3$ 按序交付。一次丢失，GBN 重传 $3$ 个分组，SR 重传 $1$ 个。$\square$

!!! example "例 5.2（窗口、带宽时延积与利用率）"
    沿用例 3.1 的链路，序号空间 $2^{16}$。求：（1）GBN 与 SR 的最大发送窗口；（2）带宽时延积相当于多少个分组；（3）使利用率达到 $1$ 的窗口至少多大？$N=100$ 时呢？

??? note "解答"
    （1）由定理 4.2，GBN 最大 $65535$，SR 最大 $32768$。（2）$R\cdot\mathrm{RTT}=3\times10^{7}$ 比特，即 $3750$ 个分组。（3）由定理 3.2，$U_N=1$ 需 $NL\ge R\cdot\mathrm{RTT}+L$，故 $N\ge3751$；$N=100$ 时

    $$U_N=\frac{100\times8000}{3\times10^{7}+8000}\approx2.7\%.$$

    $3751$ 小于两个最大窗口，两者均可取到并跑满链路。$\square$

## 习题

1. 一个 UDP 报文段的源端口为 `0x1234`、目的端口为 `0x0035`、长度字段为 `0x0020`、检验和为 `0x0000`。求数据部分字节数，并指出最可能承载的应用。
2. 设 $R=100$ Mbps、$\mathrm{RTT}=20$ ms、$L=1500$ B。求带宽时延积相当于多少个分组；求停等协议的利用率。
3. 序号空间 $2^{3}=8$。若 GBN 的窗口取 $N=8$，说明接收方为什么会重复交付；再解释 GBN 的接收窗口为什么必须为 $1$。
4. 设 $R=10$ Mbps、$\mathrm{RTT}=40$ ms、$L=1000$ B，序号空间 $2^{8}$。若要求利用率不低于 $80\%$，窗口至少多大？GBN 与 SR 能否取到？

??? note "习题答案"
    **1.** 长度为 `0x0020` 即 $32$ 字节，减去 $8$ 字节首部得 $24$ 字节数据；目的端口 `0x0035` 即 $53$，最可能承载 DNS。

    **2.** $R\cdot\mathrm{RTT}=10^{8}\times20\times10^{-3}=2\times10^{6}$ 比特，即 $2\times10^{6}/12000\approx167$ 个分组。$L/R=0.12$ ms，$U\approx0.596\%$。

    **3.** 接收方收齐 $0,\dots,7$ 后期待 $8\equiv0\pmod{8}$，而确认全丢；发送方重传 $0$，会被当作新分组。GBN 只按序交付，乱序分组可能是旧重传，且无缓存与逐分组确认，只能丢弃并重发最近按序分组的 ACK，故接收窗口为 $1$。

    **4.** $L=8000$ 比特，令 $NL/(R\cdot\mathrm{RTT}+L)\ge0.8$ 得 $N\ge40.8$，取 $41$；GBN 上界 $255$、SR 上界 $128$，均满足。

## 相关页面

- 先修：[因特网与分层体系](layers.md)、[应用层](application.md)
- 后续：[TCP 与拥塞控制](tcp.md)、[网络层：数据平面](network-layer.md)
- 对照：[数据链路层：成帧、差错控制与滑动窗口](data-link-layer.md)
- 相邻：[链路层与局域网](link.md)、[网络安全](security.md)
- 索引：[计算机网络](index.md)
- 算法背景：[栈、队列、链表与根树](../../ds/elementary-ds.md)、[摊还分析](../../algo/amortized.md)

</details>

---

### 36. 数据库系统｜数据库设计与规范化

- **页面**：[数据库设计与规范化](../docs/cs/systems/db/design-normalization.md)
- **审阅结论**：**小修**
- **选页理由**：选判定与算法页，6 节覆盖异常、Armstrong 公理/闭包/候选键、范式、无损与保持依赖、分解算法、E-R 转换。
- **篇幅**：21,296 → 18,914 字符（重写后为原页的 88.8%）
- **清晰**：从冗余异常到函数依赖、闭包、范式与分解的推导线完整，例 5.1 一步串起闭包、候选键与 3NF 合成。
- **简洁**：21,296 → 18,914 字符（88.8%），6 节 23 个编号块、3 例 4 题，篇幅较长但信息密度确实高。
- **合理**：符合数据库模板；§2 的 Armstrong 公理/闭包与 §3 的范式层级没有随堂例题，读者要到 §4/§5 才看到完整算例。
- **建议**：
  1. 把例 5.1 的闭包计算前移一部分到 §2（或加一个 4 属性小例），让 Armstrong 公理后马上有可手算的闭包/候选键练习。
  2. 定理 2.1 的可靠性/完备性证明可分成两个带标题的段（或两个折叠块），当前合在一个块里读者不易定位分歧。

<details>
<summary>展开重写后的完整页面（322 行，18,914 字符）</summary>

# 数据库设计与规范化

数据一旦被重复存放，更新时就会自相矛盾、存储也随行数膨胀；关系模型对模式只有「分量不可再分」一条硬要求，并不足以阻止这种冗余。判断模式好坏，先得说清它承诺了哪些约束——这正是函数依赖的位置。本页由依赖与异常出发，用 Armstrong 公理与属性闭包把「隐含依赖」化为可计算的判定；再排出 1NF 到 4NF 的层级，给出无损连接与保持函数依赖两条准则及判定，落到合成法与分解法，最后接回 E-R 图到关系模式的转换。

!!! tip "前置与后续"
    前置：[关系模型与查询](relational-model.md) 中的关系、元组、超键/候选键与关系代数记号；子集、幂集与有序对的约定见[预备知识：集合、Peano 公理与可数集](../../../math/logic/preliminaries.md)。
    后续：分解后的模式要落到页与索引上，见[存储引擎与索引](storage-index.md)；连接代价见[查询处理与优化](query-processing.md)。
    分工：本页只负责函数依赖、范式与分解；SQL 的运算语义见[SQL 与关系代数](sql-relational-algebra.md)，键与约束的强制手段见[数据库完整性与安全性](integrity-security.md)。

## 1. 异常从哪里来

一个关系常同时描述几个概念，同一事实于是被存多遍；判断模式好坏，就是判断这种「多义」还剩多少，而把它说精确的第一个工具是函数依赖。

设 $U=\{\mathrm{Sno},\mathrm{School},\mathrm{Mname},\mathrm{Cno},\mathrm{Grade}\}$，语义给出 $F=\{\mathrm{Sno}\to\mathrm{School},\ \mathrm{School}\to\mathrm{Mname},\ (\mathrm{Sno},\mathrm{Cno})\to\mathrm{Grade}\}$：一个学生只属于一个学院，一个学院只有一名院长，一个学生学一门课有一个成绩。三条约束塞进同一模式会同时招来三种毛病：新学院还没有学生时院长无处存放（插入异常）；学生退掉最后一门课，删掉选课行会连带抹去学院与院长的唯一记录（删除异常）；学生转院时，每行选课记录的 $\mathrm{School}$ 都要改，漏改一行就自相矛盾（修改复杂）。

!!! abstract "定义 1.1（函数依赖）"
    设 $R(U,F)$ 是关系模式，$X,Y\subseteq U$。若对 $R$ 的**任意**满足 $F$ 的关系 $r$ 与任意 $t_1,t_2\in r$，由 $t_1[X]=t_2[X]$ 都能推出 $t_1[Y]=t_2[Y]$，则称 $X$ **函数决定** $Y$（$Y$ **函数依赖**于 $X$，functional dependency，FD），记 $X\to Y$，$X$ 称**决定因素**（determinant）。若 $Y\subseteq X$，称 $X\to Y$ **平凡**（trivial），否则非平凡；若不成立记 $X\nrightarrow Y$。

    「任意」二字是要害：它是模式级断言，只能由语义声明、由系统强制；SQL 里只有主键、唯一与外键真的拒绝违反，更一般的依赖靠断言或应用代码维护。

!!! abstract "定义 1.2（完全、部分与传递依赖）"
    在 $R(U,F)$ 中，若 $X\to Y$ 且对每个真子集 $X'\subset X$ 都有 $X'\nrightarrow Y$，则称 $Y$ **完全函数依赖**于 $X$，否则称**部分函数依赖**；若 $X\to Y$、$Y\to Z$、$Y\nrightarrow X$ 且 $Z\not\subseteq Y$，则称 $Z$ **传递函数依赖**于 $X$。出现在某个候选键中的属性称**主属性**（prime attribute），其余称非主属性。

三类异常同源：一个语义单元被复制进每个元组——学院与院长的搭配本应只出现一次。规范化就是「一事一地」：判据判断是否违反，算法负责拆。

!!! abstract "命题 1.1（依赖的违反沿超实例保持）"
    设 $X,Y\subseteq U$。(i) 若实例 $r$ 违反 $X\to Y$，则任何超实例 $r'\supseteq r$ 也违反。(ii) 若 $X\to Y$ 非平凡、$r\neq\varnothing$，且某个 $A\in Y\setminus X$ 的值域至少含两个值，则存在超实例 $r'\supseteq r$ 违反 $X\to Y$。

??? note "证明"
    **要证**：(i) 违反性沿超实例保持；(ii) 满足性不沿超实例保持。

    **已知**：定义 1.1；$X\to Y$ 非平凡即 $Y\not\subseteq X$；$r$ 非空；$A$ 的值域至少含两个值。

    **第一步**（(i)）：$r$ 违反 $X\to Y$ 的反例对 $t_1,t_2\in r$ 在 $r'\supseteq r$ 中仍是反例。

    **第二步**（(ii)）：取 $t\in r$ 与 $A\in Y\setminus X$，再取 $v\ne t[A]$；令 $t'$ 仅把 $A$ 改为 $v$，则 $A\notin X$ 使 $t[X]=t'[X]$，$A\in Y$ 使 $t[Y]\ne t'[Y]$，故 $r\cup\{t'\}$ 违反 $X\to Y$。

    **结论**：反例一旦出现就永远存在，而样本中没有反例随时可能被推翻，所以函数依赖只能由语义约定与系统强制，设计时要先写 $F$ 再看数据。$\square$

## 2. Armstrong 公理、属性闭包与候选键

$F$ 只是语义的生成元，暗含的依赖远多于 $F$ 本身：由 $\mathrm{Sno}\to\mathrm{School}$ 与 $\mathrm{School}\to\mathrm{Mname}$ 立刻得到 $\mathrm{Sno}\to\mathrm{Mname}$。把暗含依赖全列出来不现实，所以需要规则把「$F$ 是否蕴含 $X\to Y$」化成有限步判定。

!!! abstract "定义 2.1（逻辑蕴涵、$F^{+}$ 与 Armstrong 公理）"
    若 $R(U,F)$ 的每个满足 $F$ 的关系都满足 $X\to Y$，称 $F$ **逻辑蕴涵** $X\to Y$，记 $F\models X\to Y$；全体被蕴涵者构成 $F$ 的**闭包** $F^{+}=\{X\to Y:\ F\models X\to Y\}$。若 $F^{+}=G^{+}$，称 $F$ 与 $G$ **等价**（互为覆盖）。

    **Armstrong 公理系统**是三条推理规则（$YZ$ 记 $Y\cup Z$）：$\mathrm{A1}$ 自反律 $Y\subseteq X\Rightarrow X\to Y$；$\mathrm{A2}$ 增广律 $X\to Y\Rightarrow XZ\to YZ$；$\mathrm{A3}$ 传递律 $X\to Y,\ Y\to Z\Rightarrow X\to Z$。记 $F\vdash X\to Y$ 表示由 $F$ 出发经有限次 $\mathrm{A1}$–$\mathrm{A3}$ 导出；两条常用推论是合并 $X\to Y,\ X\to Z\Rightarrow X\to YZ$ 与分解 $X\to YZ\Rightarrow X\to Y,\ X\to Z$。

!!! abstract "定义 2.2（属性闭包）"
    设 $X\subseteq U$。$X$ 关于 $F$ 的**属性闭包** $X^{+}$ 由迭代算出：$X^{(0)}=X$，$X^{(t+1)}=X^{(t)}\cup\{A:\ \exists\,W\to A\in F,\ W\subseteq X^{(t)}\}$，到 $X^{(t+1)}=X^{(t)}$ 停止，取终值为 $X^{+}$。每轮扫一遍 $F$，至多 $|U|$ 轮，共 $O(|U|^{2}|F|)$ 次属性检查。

!!! abstract "引理 2.1（闭包引理）"
    对任意 $X,Y\subseteq U$，$F\vdash X\to Y\iff Y\subseteq X^{+}$。

??? note "证明"
    **要证**：两个方向。

    **已知**：定义 2.2 的迭代；单调性 $X\subseteq X'\Rightarrow X^{+}\subseteq X'^{+}$；幂等性 $(X^{+})^{+}=X^{+}$。

    **第一步**（$\impliedby$）：对轮数归纳证 $F\vdash X\to X^{(t)}$。$t=0$ 由 $\mathrm{A1}$ 得 $X\to X$。若 $A$ 在第 $t+1$ 轮因 $W\to A\in F$、$W\subseteq X^{(t)}$ 加入，则 $F\vdash X\to X^{(t)}$，由 $\mathrm{A1}$ 得 $X^{(t)}\to W$，两次 $\mathrm{A3}$ 得 $F\vdash X\to A$；合并新属性得 $F\vdash X\to X^{(t+1)}$。终止时 $F\vdash X\to X^{+}$，分解得 $F\vdash X\to Y$。

    **第二步**（$\implies$）：对导出步数归纳。$\mathrm{A1}$ 给出 $Y\subseteq X^{+}$；$\mathrm{A2}$ 的 $XZ\to YZ$ 由 $Y\subseteq X^{+}\subseteq(XZ)^{+}$ 与 $Z\subseteq(XZ)^{+}$ 保持；$\mathrm{A3}$ 的 $X\to Z$ 由 $Y\subseteq X^{+}$ 与 $Z\subseteq Y^{+}\subseteq(X^{+})^{+}=X^{+}$ 保持。故导出的每个依赖，右部都落在左部闭包里。

    **结论**：由两步得 $F\vdash X\to Y\iff Y\subseteq X^{+}$；判定蕴含只需一次 $O(|U|^{2}|F|)$ 的迭代。$\square$

!!! abstract "定理 2.1（Armstrong 系统的可靠性与完备性）"
    $F\vdash X\to Y\iff F\models X\to Y$：三条公理既保真，又足以导出全部被蕴涵的依赖。

??? note "证明"
    **要证**：可靠性（$F\vdash$ 推出 $F\models$）与完备性（$F\models$ 推出 $F\vdash$）。

    **已知**：引理 2.1；定义 1.1、定义 2.1。

    **第一步**（可靠性）：语义侧重复同一迭代：若 $A$ 在第 $t+1$ 轮由 $W\to A\in F$、$W\subseteq X^{(t)}$ 加入，则归纳给 $F\models X\to X^{(t)}$，故 $F\models X\to W$，与 $F\models W\to A$ 传递得 $F\models X\to A$；$t=0$ 时 $F\models X\to X$ 平凡。故 $F\models X\to X^{+}$；由引理 2.1，$F\vdash X\to Y$ 给出 $Y\subseteq X^{+}$，弱化得 $F\models X\to Y$。

    **第二步**（完备性）：反设 $F\models X\to Y$ 而 $F\not\vdash X\to Y$，则由引理 2.1，$Y\not\subseteq X^{+}$。构造 $r=\{t_1,t_2\}$：$t_1$ 在 $X^{+}$ 上取 $1$、$U\setminus X^{+}$ 上取 $0$，$t_2$ 在 $X^{+}$ 上取 $1$、$U\setminus X^{+}$ 上取 $2$。对任一 $W\to A\in F$，若 $t_1[W]=t_2[W]$ 则 $W\subseteq X^{+}$，由不动点性质 $A\in X^{+}$，故 $t_1[A]=t_2[A]$，即 $r$ 满足 $F$；但 $Y\not\subseteq X^{+}$ 使两元组在 $Y$ 的某属性上不同，$r$ 违反 $X\to Y$，矛盾。

    **结论**：$F\vdash X\to Y\iff Y\subseteq X^{+}\iff F\models X\to Y$。$\square$

!!! abstract "命题 2.1（候选键的闭包判别）"
    $K\subseteq U$ 是 $R(U,F)$ 的候选键，当且仅当 $K^{+}=U$ 且对每个 $A\in K$ 有 $(K\setminus\{A\})^{+}\ne U$。

??? note "证明"
    **要证**：候选键（超键且极小）与上述判据等价。

    **已知**：候选键是不含多余属性的超键；超键即 $K\to U$；引理 2.1；单调性。

    **第一步**（$K^{+}=U$ 即超键）：$K\to U$ 等价于 $U\subseteq K^{+}$，而 $K^{+}\subseteq U$，故等价于 $K^{+}=U$。

    **第二步**（极小性）：若每个 $K\setminus\{A\}$ 都不是超键，则任真子集 $K'\subsetneq K$ 都含于某个 $K\setminus\{A\}$，由单调性 $K'^{+}\subseteq(K\setminus\{A\})^{+}\ne U$，故 $K'$ 不是超键；反之若有 $K\setminus\{A\}$ 是超键，$K$ 不极小。

    **结论**：对每个属性试删一次、各算一次闭包即可判定候选键；不在任何依赖任一位置出现的属性必在每个候选键中，只出现在右部的属性必不在任何候选键中。$\square$

## 3. 范式的层级：从 1NF 到 BCNF 与 4NF

范式按「还剩哪些决定关系」排成包含链：每上一级只消灭一类冗余。

!!! abstract "定义 3.1（1NF、2NF、3NF）"
    $R(U,F)\in1\mathrm{NF}$ 指每个属性值都不可再分——这是关系模型的先天要求，本节讨论的模式默认满足。$R\in2\mathrm{NF}$ 指 $R\in1\mathrm{NF}$ 且每个非主属性都完全函数依赖于每个候选键。$R\in3\mathrm{NF}$ 指 $R\in1\mathrm{NF}$ 且每个非平凡依赖 $X\to A\in F^{+}$ 都满足：$X$ 是超键，或 $A$ 是主属性。

    3NF 等价于：不存在非主属性对候选键的部分依赖与传递依赖。

!!! abstract "定义 3.2（BCNF）"
    $R(U,F)\in\mathrm{BCNF}$ 指每个非平凡依赖 $X\to A\in F^{+}$ 的左部 $X$ 都是超键，也就是每个决定因素都包含某个候选键。

!!! abstract "定理 3.1（$\mathrm{BCNF}$ 严格强于 $3\mathrm{NF}$）"
    $\mathrm{BCNF}\subseteq3\mathrm{NF}$，且包含是严格的。

??? note "证明"
    **要证**：$\mathrm{BCNF}$ 的模式必属 $3\mathrm{NF}$，并给出一个属于 $3\mathrm{NF}$ 而不属于 $\mathrm{BCNF}$ 的模式。

    **已知**：定义 3.1、定义 3.2；超键即 $X^{+}=U$。

    **第一步**（包含）：设 $R\in\mathrm{BCNF}$ 且 $X\to A$ 非平凡；若 $X$ 不是超键则 $R\notin\mathrm{BCNF}$，矛盾，故 3NF 条件中「$X$ 是超键」一支成立。

    **第二步**（严格性）：取 $R(S,T,J)$、$F=\{SJ\to T,\ ST\to J,\ T\to J\}$（每位教师只教一门课，学生选课即固定教师）。$(S,J)^{+}=(S,T)^{+}=STJ$、$T^{+}=TJ$，故候选键为 $SJ$、$ST$，三个属性全是主属性，$R\in3\mathrm{NF}$；但 $T\to J$ 的左部不是超键，$R\notin\mathrm{BCNF}$。

    **结论**：$\mathrm{BCNF}$ 比 $3\mathrm{NF}$ 多要求的只有主属性之间的决定关系；代价是分解时可能丢掉某些依赖。$\square$

!!! abstract "定义 3.3（多值依赖）"
    设 $X,Y\subseteq U$、$Z=U\setminus XY$。称 $X\twoheadrightarrow Y$ 成立（$Y$ **多值依赖**于 $X$，multivalued dependency，MVD），若对 $R$ 的任意满足 $F$ 的关系 $r$ 与任意 $t_1,t_2\in r$ 且 $t_1[X]=t_2[X]$，都存在 $t_3,t_4\in r$ 使 $t_3[X]=t_1[X]$、$t_3[Y]=t_1[Y]$、$t_3[Z]=t_2[Z]$，且 $t_4[X]=t_1[X]$、$t_4[Y]=t_2[Y]$、$t_4[Z]=t_1[Z]$。

    直白地说：$X$ 确定后 $Y$ 配上一整块取值，且与 $Z$ 无关——两个本不相干的集合被同一个 $X$ 拉进一张表。

!!! abstract "定义 3.4（4NF）"
    $R(U,F)\in4\mathrm{NF}$ 指每个非平凡的多值依赖 $X\twoheadrightarrow Y$ 的左部 $X$ 都是超键。

!!! abstract "定理 3.2（函数依赖是多值依赖的特例）"
    若 $X\to Y$ 成立，则 $X\twoheadrightarrow Y$ 成立；因此 $4\mathrm{NF}\subseteq\mathrm{BCNF}$，且包含是严格的。

??? note "证明"
    **要证**：$X\to Y\Rightarrow X\twoheadrightarrow Y$；由此得 $4\mathrm{NF}\Rightarrow\mathrm{BCNF}$，并给出严格性反例。

    **已知**：定义 1.1、定义 3.3、定义 3.4。

    **第一步**（见证元组就在 $r$ 里）：设 $t_1,t_2\in r$、$t_1[X]=t_2[X]$，由 $X\to Y$ 得 $t_1[Y]=t_2[Y]$。取 $t_3=t_2$、$t_4=t_1$，则定义 3.3 的 $X$ 等式与 $Y$ 等式由 $t_1[X]=t_2[X]$、$t_1[Y]=t_2[Y]$ 成立，$Z$ 分量分别取自 $t_2$ 与 $t_1$，故 $X\twoheadrightarrow Y$。

    **第二步**（$4\mathrm{NF}\Rightarrow\mathrm{BCNF}$）：对非平凡 $X\to A$，第一步给出非平凡 $X\twoheadrightarrow A$，$4\mathrm{NF}$ 使 $X$ 成为超键，正是 $\mathrm{BCNF}$ 的要求。

    **第三步**（严格性）：取全码模式 $\mathrm{Teaching}(C,T,B)$（课程—教师—参考书），它没有非平凡函数依赖，故属 $\mathrm{BCNF}$；而 $C\twoheadrightarrow T$ 非平凡、$C$ 不是超键，故不属 $4\mathrm{NF}$。

    **结论**：多值依赖刻画「两个独立集合被同一决定因素拉到一起」，函数依赖是其中一翼退化的情形；消除这类冗余须到 4NF。$\square$

## 4. 无损连接与保持函数依赖

分解要「等价」，但模式拆开可能丢两样东西：投影连接回去多出行（无损连接），某条依赖没有子模式能检查（保持函数依赖）。两者都有机械判定，却常不能兼得。

!!! abstract "定义 4.1（分解与投影）"
    $\rho=\{R_1,\dots,R_k\}$ 是 $R(U,F)$ 的**分解**，若 $\bigcup_i R_i=U$。$F$ 在 $R_i$ 上的**投影**是 $\pi_{R_i}(F)=\{X\to Y\in F^{+}:\ XY\subseteq R_i\}$。

!!! abstract "定义 4.2（无损连接分解）"
    $\rho$ 具有**无损连接性**（lossless-join），若对 $R$ 的每个满足 $F$ 的关系 $r$ 都有 $r=\pi_{R_1}(r)\bowtie\cdots\bowtie\pi_{R_k}(r)$。左边恒含于右边（每个元组投影后能拼回自己），所以「无损」即不许连接结果多出行。

!!! abstract "定理 4.1（二元分解的无损判据）"
    设 $\rho=\{R_1,R_2\}$、$C=R_1\cap R_2$。$\rho$ 无损，当且仅当 $C\to R_1\setminus R_2$ 或 $C\to R_2\setminus R_1$ 属于 $F^{+}$。

??? note "证明"
    **要证**：若 $C$ 能决定任一侧的差属性则无损；两侧都决定不了则存在反例。

    **已知**：定义 4.2；$r\subseteq\pi_{R_1}(r)\bowtie\pi_{R_2}(r)$ 恒成立。

    **第一步**（$C$ 能决定一侧就无损）：设 $C\to R_1\setminus R_2$。取 $t\in\pi_{R_1}(r)\bowtie\pi_{R_2}(r)$，有 $t_1,t_2\in r$ 使 $t_1[R_1]=t[R_1]$、$t_2[R_2]=t[R_2]$。由 $t_1[C]=t[C]=t_2[C]$ 与 $C\to R_1\setminus R_2$ 得 $t_1[R_1\setminus R_2]=t_2[R_1\setminus R_2]$，于是 $t=t_2\in r$。另一侧对称。

    **第二步**（两侧都决定不了就有反例）：取 $U=\{A,B,C\}$、$R_1=\{A,B\}$、$R_2=\{B,C\}$、$F=\varnothing$，则 $B\to A,B\to C\notin F^{+}$；$r=\{(1,1,1),(2,1,2)\}$ 满足 $F$，而 $\pi_{R_1}(r)=\{(1,1),(2,1)\}$、$\pi_{R_2}(r)=\{(1,1),(1,2)\}$ 的连接多出 $(1,1,2)$ 与 $(2,1,1)$。一般情形同样构造：两行在交属性上相同、在两侧差属性上各取两个不同值。

    **结论**：二元分解的无损性完全由交属性集能否决定差属性集判定；下文自顶向下分解的交恰是 $X$、差含 $A$，故 $X\to A$ 保证该次拆分无损。$\square$

!!! abstract "定义 4.3（保持函数依赖）"
    $\rho$ **保持** $F$（dependency preservation），若 $F$ 与 $G=\bigcup_i\pi_{R_i}(F)$ 等价，即 $F\subseteq G^{+}$。

!!! abstract "定理 4.2（表格法）"
    构造 $k$ 行 $n$ 列的表 $T$：第 $i$ 行对应 $R_i$，属性 $A_j\in R_i$ 时填符号 $a_j$，否则填互不相同的 $b_{ij}$。反复执行以下改写直到不动：
    1. 对每个 $X\to A\in F$，把在 $X$ 各列上符号相同的行归为一组；
    2. 若组内某行的 $A$ 列为 $a_A$，把整组的 $A$ 列改为 $a_A$；
    3. 否则把整组的 $A$ 列改为组内最小行号的 $b$ 符号。

    则 $\rho$ 无损，当且仅当终止表有一行全为 $a_1,\dots,a_n$。

??? note "证明"
    **要证**：终止表出现全 $a$ 行与无损互为充要。

    **已知**：定义 4.2；$r\subseteq\bowtie_i\pi_{R_i}(r)$ 恒成立。

    **第一步**（两条不变量）：取满足 $F$ 的 $r$ 与 $t\in\bowtie_i\pi_{R_i}(r)$，为每行取 $s_i\in r$ 使 $s_i[R_i]=t[R_i]$。维持：(1) 第 $i$ 行第 $j$ 格为 $a_j$ 时 $s_i[A_j]=t[A_j]$；(2) 同列两格同号时对应两行在该属性上同值。初值成立：第 $i$ 行在 $R_i$ 上填 $a_j$，且 $s_i[R_i]=t[R_i]$。改写由某 $X\to A$ 触发：由 (2) 得 $s_p[X]=s_q[X]$，由 $X\to A$ 得 $s_p[A]=s_q[A]$，故改写后 (2) 在 $A$ 列仍成立，(1) 随之保持。

    **第二步**（全 $a$ 行给出无损）：若第 $i$ 行化为全 $a$，则每个 $j$ 由 (1) 得 $s_i[A_j]=t[A_j]$，即 $s_i=t\in r$；由 $t$ 的任意性，$\bowtie_i\pi_{R_i}(r)\subseteq r$，与恒有的反向包含合并即无损。

    **第三步**（无全 $a$ 行给出反例）：把终止表当作实例 $r_0$（各 $a_j$ 与各 $b$ 视为互不相同的值）。若两行在 $X$ 上同号而 $A$ 列不同号，还能再改一次，故 $r_0$ 满足 $F$；$r_0$ 每行含某个 $b$，故全 $a$ 元组不在 $r_0$ 中，却在每个 $\pi_{R_i}(r_0)$ 中（第 $i$ 行在 $R_i$ 上恰是相应的一段 $a$），于是它在连接结果里，$r_0$ 不是无损。

    **结论**：表格法只做「用 $F$ 对齐符号」，可机械执行；这就是追赶（chase）在函数依赖下的样子。$\square$

两个准则互不包含：习题 3 给出保持依赖却非无损的分解，习题 2 的无损 BCNF 分解却丢掉依赖——没有子模式同时含决定因素与被决定属性。

## 5. 分解算法：合成法与分解法

有了判据就可以问怎么拆：合成法从依赖集出发保证不丢约束、停在 3NF；分解法从违反 BCNF 的决定因素出发保证不丢信息、到达 BCNF 但可能丢约束。

!!! abstract "定义 5.1（极小覆盖）"
    $F$ 的等价依赖集 $F'$ 称**极小覆盖**（minimal cover），若 (i) 每个依赖的右部是单属性；(ii) 删去任一依赖后不再与 $F$ 等价；(iii) 每个依赖的左部没有可删属性，即对 $X\to A$ 与任意 $B\in X$ 都有 $(X\setminus\{B\})^{+}\ne X^{+}$。极小覆盖一般不唯一。

!!! abstract "定理 5.1（合成法给出保持依赖的无损分解）"
    设 $F'$ 是 $F$ 的极小覆盖。按以下步骤构造 $\rho$：
    1. 把 $F'$ 中左部相同的依赖 $\{X\to A_1,\dots,X\to A_m\}$ 归为一组，生成模式 $XA_1\cdots A_m$；
    2. 若所得模式中没有一个包含 $R$ 的候选键，补一个只含某个候选键的模式；
    3. 删去属性集被其他模式包含者。

    所得 $\rho$ 保持 $F$，且无损。

??? note "证明"
    **要证**：(a) $\rho$ 保持 $F$；(b) $\rho$ 无损。

    **已知**：$F'$ 与 $F$ 等价；分组保证每个 $X\to A\in F'$ 的 $XA$ 落在某个 $R_i$ 中；定义 2.2、定义 4.3、引理 2.1、定理 4.2。

    **第一步**（保持依赖）：每个 $X\to A\in F'$ 含于某个 $\pi_{R_i}(F)$，故 $F'\subseteq G^{+}$（$G=\bigcup_i\pi_{R_i}(F)$）；又 $G\subseteq F^{+}$，故 $F^{+}=G^{+}$。

    **第二步**（无损）：设 $R_i\supseteq K$、$K$ 为候选键，故 $K^{+}=U$。按定义 2.2 的轮数归纳：$K\subseteq R_i$ 是第 $0$ 轮基底；若 $A$ 在第 $t+1$ 轮由 $W\to A\in F'$、$W\subseteq K^{(t)}$ 加入，则第 $i$ 行在 $W$ 各列已全为 $a$，而 $WA$ 落在某个 $R_j$ 中、第 $j$ 行在 $W$ 各列也全为 $a$，表格法遂把第 $i$ 行的 $A$ 列对齐为 $a_A$。终止时 $K^{(t)}=U$，第 $i$ 行全 $a$，由定理 4.2 得无损。

    **结论**：合成法按左部归组，没有依赖被丢到模式之外，约束一条不少；它停在 3NF 而非 BCNF：若组 $XA_1\cdots A_m$ 内还有 $W\to B$（$W$ 非超键、$B$ 非主属性），则 $X\to B$ 在 $F'$ 中便成冗余依赖，与极小覆盖第二条冲突；要到 BCNF 就得放弃保持依赖。$\square$

另一条路线以 $R$ 本身为起点，反复执行：

1. 若 $\rho$ 中每个模式都属于 BCNF，停止；
2. 取某个不属于 BCNF 的 $R_j$ 与它的一条违反依赖 $X\to A$（$A\notin X$、$X$ 不是 $R_j$ 的超键）；
3. 用 $XA$ 与 $R_j\setminus\{A\}$ 替换 $R_j$，回到第 1 步。

!!! abstract "定理 5.2（分解法：无损，但不保证保持依赖）"
    上述分解法必然终止，输出的每个模式属于 BCNF 且整体无损；但它不保证保持函数依赖。

??? note "证明"
    **要证**：终止性与无损性，以及「不保证保持依赖」需要一个反例。

    **已知**：定理 4.1；自然连接满足交换律与结合律。

    **第一步**（终止）：$A\notin X$ 使 $XA\ne R_j$（否则 $X$ 已是超键），而 $R_j\setminus\{A\}$ 少一个属性，两个新模式都真含于 $R_j$；以属性数为秩归纳，递归必停。

    **第二步**（无损）：每次拆分的交是 $X$、差含 $A$，$X\to A$ 使定理 4.1 条件成立，故该次拆分无损；自然连接可结合，把无损分量换成其无损细分后整体仍无损，归纳得整体无损。

    **第三步**（反例）：取 $R(A,B,C)$、$F=\{AB\to C,\ C\to B\}$，候选键为 $AB$、$AC$；$C\to B$ 左部非超键，按它拆成 $(B,C)$、$(A,C)$，交为 $C$ 且 $C\to B$ 成立，故无损。但 $\pi_{BC}(F)=\{C\to B\}$、$\pi_{AC}(F)=\varnothing$，$(AB)^{+}_{G}=AB$，$AB\to C$ 不再被蕴涵。要保住 $AB\to C$ 只能让 $A,B,C$ 同处一个模式（即不分解），而 $(A,B,C)$ 已属 3NF，合成法原地不动。

    **结论**：BCNF 与保持依赖冲突时只能二选一；能同时保证无损与保持依赖的最高级别是 3NF。$\square$

## 6. 从 E-R 图到关系模式

规范化回答「给定模式好不好」，设计流程还差前半段：模式从哪来。概念设计的 E-R 图（实体型、属性、联系）经逻辑设计改写为关系模式集合，之后才轮到规范化检查。设实体型 $E$ 的码为 $K_E$，转换规则如下：

1. 每个实体型变成一个模式，属性即实体属性，候选键即 $K_E$。
2. 一对一联系可并入任一端，把另一端的码作为外键（并加唯一约束），也可独立成模式。
3. 一对多联系把「一」端的码作为外键并入「多」端，联系自身的属性也并入「多」端。
4. 多对多联系必须独立成模式，属性为两端码加联系自己的属性，候选键为两端码的组合。
5. 多值属性与弱实体独立成模式。

!!! abstract "命题 6.1（联系的摆放由基数决定）"
    设 $A,B$ 以多对多联系相连，码分别为 $K_A,K_B$，且 $A$ 至少有一个非主属性。若把该联系并入 $A$ 的模式，所得模式不属于 $2\mathrm{NF}$。

??? note "证明"
    **要证**：该模式存在非主属性对候选键的部分函数依赖。

    **已知**：多对多语义——同一个 $K_A$ 值可对应多个 $K_B$ 值，反之亦然；定义 1.2、定义 3.1。

    **第一步**（码只能是两端码的组合）：由语义 $K_A\nrightarrow K_B$，$K_A$ 非超键；$K_A K_B$ 决定全部属性且两端都不可省，故候选键为 $K_A K_B$。

    **第二步**（部分依赖）：$A$ 的非主属性由 $K_A$ 唯一决定，而 $K_A$ 是 $K_A K_B$ 的真子集，故它们对候选键部分函数依赖。

    **结论**：把多对多联系塞进任一端都会重演第 1 节的异常——同一实体的属性被复制进它参与的每个联系元组；「选课」必须以（学号，课程号）为码独立成模式。$\square$

转换保证语义完整，规范化检查是否冗余。工程上还有第三条修正——反规范化（denormalization）：把模式并回去，用冗余换连接开销；只读历史数据也不必为更新异常付代价。判据不是禁止冗余，而是让冗余成为一次明码标价的交易。

## 例题

!!! example "例 4.1（表格法判定无损连接）"
    设 $R(A,B,C)$、$F=\{A\to B,\ B\to C\}$，分解 $\rho=\{R_1(A,B),\ R_2(B,C)\}$。判定 $\rho$ 是否无损连接、是否保持函数依赖。

??? note "解答"
    **无损**：初始表两行为 $R_1$ 行 $(a_1,a_2,b_{13})$ 与 $R_2$ 行 $(b_{21},a_2,a_3)$。$A\to B$ 的 $A$ 列异号，不改写；$B\to C$ 的 $B$ 列同为 $a_2$ 且 $R_2$ 行 $C$ 列为 $a_3$，故把 $R_1$ 行 $C$ 列改为 $a_3$，$R_1$ 行成为 $(a_1,a_2,a_3)$，出现全 $a$ 行，按定理 4.2 无损。

    **保持依赖**：$A\to B$ 落在 $\pi_{R_1}(F)$ 中，$B\to C$ 落在 $\pi_{R_2}(F)$ 中，故 $F\subseteq G^{+}$ 且 $G\subseteq F^{+}$，保持。两准则在此兼得，但并非总能兼得（见习题 2、3）。

!!! example "例 5.1（闭包、候选键与 3NF 合成分解）"
    设学生选课模式 $R(\mathrm{Sno},\mathrm{School},\mathrm{Mname},\mathrm{Cno},\mathrm{Grade})$，$F=\{\mathrm{Sno}\to\mathrm{School},\ \mathrm{School}\to\mathrm{Mname},\ (\mathrm{Sno},\mathrm{Cno})\to\mathrm{Grade}\}$。（1）求所有候选键；（2）指出 $R$ 最高属于第几范式；（3）用合成法给出一个保持函数依赖的 3NF 分解，并说明无损性。

??? note "解答"
    **候选键**：$\mathrm{Sno}$ 与 $\mathrm{Cno}$ 都不出现在任何右部，故每个候选键必含二者；又 $(\mathrm{Sno},\mathrm{Cno})^{+}=U$，故唯一候选键为 $(\mathrm{Sno},\mathrm{Cno})$。

    **范式**：$\mathrm{Sno}$ 只是候选键的真子集而 $\mathrm{School}$ 是非主属性，故 $R$ 不满足 2NF，最高为 1NF（另有 $\mathrm{Sno}\to\mathrm{School}\to\mathrm{Mname}$ 的传递依赖）。

    **合成**：$F$ 已是极小覆盖：三个右部均为单属性，删去任一依赖都不能由其余两条推出，左部 $\{\mathrm{Sno},\mathrm{Cno}\}$ 也不能再缩。按左部分组得 $\mathrm{Student}(\mathrm{Sno},\mathrm{School})$、$\mathrm{College}(\mathrm{School},\mathrm{Mname})$、$\mathrm{Grade}(\mathrm{Sno},\mathrm{Cno},\mathrm{Grade})$；候选键 $(\mathrm{Sno},\mathrm{Cno})$ 已包含在 $\mathrm{Grade}$ 中，无需补键模式。三个模式分别以 $\mathrm{Sno}$、$\mathrm{School}$、$(\mathrm{Sno},\mathrm{Cno})$ 为键，均属 3NF；三条依赖各落在一个投影中，故保持依赖，由定理 5.1 无损。

!!! example "例 6.1（多对多联系为什么必须独立成模式）"
    设学生（学号，姓名，学院）、课程（课程号，课程名，学分）与选课（学号，课程号，成绩）三个对象。若把选课联系连同两端实体放进一个模式 $R(\text{学号},\text{姓名},\text{学院},\text{课程号},\text{课程名},\text{学分},\text{成绩})$，它属于第几范式？应如何摆放？

??? note "解答"
    **候选键**：（学号，课程号）——学号只定姓名、学院，课程号只定课程名、学分，二者合起来才定成绩。

    **范式**：姓名、学院只依赖于键的真子集「学号」，课程名、学分只依赖于键的真子集「课程号」，都是非主属性对候选键的部分依赖，所以 $R$ 只属于 1NF；把同一学生的姓名、学院重复写进每条选课记录，正是第 1 节的修改异常。

    **摆放**：按命题 6.1，多对多联系必须独立成模式：选课（学号，课程号，成绩）以（学号，课程号）为候选键，只有（学号，课程号）→成绩一条非平凡依赖，属于 BCNF；姓名、学院留在学生模式，课程名、学分留在课程模式，三处各自「一事一地」。查询需学号、姓名与成绩时连接学生与选课模式即可，或按需受控反规范化。

## 习题

1. 关系 $R(A,B,C,D)$ 上 $F=\{A\to B,\ B\to C,\ CD\to A\}$。（1）求所有候选键；（2）求最高范式；（3）用合成法给出一个 3NF 分解。
2. 关系 $R(A,B,C)$ 上 $F=\{AB\to C,\ C\to B\}$，求候选键与最高范式，并沿 $C\to B$ 做 BCNF 分解，说明它是否保持函数依赖。
3. 关系 $R(A,B,C)$ 上 $F=\{A\to B,\ C\to B\}$，分解 $\rho=\{R_1(A,B),\ R_2(B,C)\}$。判断它是否保持函数依赖、是否无损连接，并给出反例或证明。
4. 关系 $\mathrm{Teaching}(C,T,B)$ 表示「课程 $C$ 由若干教师 $T$ 讲授，并使用一套相同的参考书 $B$」，多值依赖 $C\twoheadrightarrow T$ 与 $C\twoheadrightarrow B$ 成立，候选键为 $CTB$。（1）它属于 3NF/BCNF 吗？（2）属于 4NF 吗？为什么？

??? note "习题答案"
    **1.** （1）$AD^{+}=CD^{+}=U$，$BD^{+}=U$（$B\to C$ 后由 $CD\to A$ 得 $A$）；而 $A^{+}=\{A,B,C\}$、$B^{+}=\{B,C\}$、$C^{+}=\{C\}$、$D^{+}=\{D\}$、$AB^{+}=\{A,B,C\}$、$AC^{+}=\{A,B,C\}$、$BC^{+}=\{B,C\}$ 均非超键，且 $AD$、$BD$、$CD$ 互不包含，故候选键为 $AD$、$BD$、$CD$，主属性为 $A,B,C,D$，无非主属性。

    （2）所有属性都是主属性，故 $R\in3\mathrm{NF}$；但 $A\to B$、$B\to C$ 的左部不是超键，故 $R\notin\mathrm{BCNF}$，最高为 3NF。

    （3）$F$ 已是极小覆盖（右部均为单属性，删去任一依赖不能由其余两条推出，$CD\to A$ 左部也不可缩）。按左部分组得 $AB$、$BC$、$ACD$；$ACD$ 含候选键 $CD$，无需补键模式。分解 $\{AB,BC,ACD\}$ 保持依赖且无损，三个模式分别以 $A$、$B$、$CD$ 为键，均属 BCNF。

    **2.** $AB^{+}=AC^{+}=U$，而 $A^{+}=\{A\}$、$B^{+}=\{B\}$、$C^{+}=\{C,B\}$ 非超键，故候选键为 $AB$、$AC$。$C\to B$ 左部非超键、右部为主属性，故 $R\in3\mathrm{NF}$ 但 $\notin\mathrm{BCNF}$。沿 $C\to B$ 分解为 $(B,C)$、$(A,C)$：交为 $C$ 且 $C\to B$，故无损；但 $G=\pi_{BC}(F)\cup\pi_{AC}(F)=\{C\to B\}$，$(AB)^{+}_{G}=AB$，$AB\to C$ 不再被蕴涵，故不保持依赖——保持依赖与到 BCNF 只能二选一。

    **3.** 保持：$A\to B\in\pi_{AB}(F)$、$C\to B\in\pi_{BC}(F)$，故 $F\subseteq G^{+}$。无损：交为 $B$，而 $B^{+}=\{B\}$ 推不出 $A$ 或 $C$，按定理 4.1 不无损。反例：$r=\{(a_1,b_1,c_1),(a_2,b_1,c_2)\}$ 满足 $F$，但 $\pi_{AB}(r)\bowtie\pi_{BC}(r)$ 多出 $(a_1,b_1,c_2)$ 与 $(a_2,b_1,c_1)$。两者互不包含。

    **4.** （1）无任何非平凡函数依赖，候选键 $CTB$ 为全属性，所有属性都是主属性，故 $R\in3\mathrm{NF}$ 且 $R\in\mathrm{BCNF}$。（2）$C\twoheadrightarrow T$ 非平凡而 $C$ 非超键，故 $R\notin4\mathrm{NF}$。冗余表现：给课程「物理」加一位教师，要插入与参考书数量相同的元组；删除某位教师也会连删一批参考书搭配。自然分解为 $(C,T)$ 与 $(C,B)$，在 $C$ 上连接即可还原。

## 相关页面

- 先修：[关系模型与查询](relational-model.md)（关系、键与代数记号）、[预备知识：集合、Peano 公理与可数集](../../../math/logic/preliminaries.md)（子集、幂集与有序对）。
- 后续：[存储引擎与索引](storage-index.md)（分解后的模式落到页与索引）、[查询处理与优化](query-processing.md)（连接代价与计划搜索）、[事务、并发与新型架构](transactions-architectures.md)（并发约束）。
- 相关：[数据库完整性与安全性](integrity-security.md)（键与约束的强制）、[对象关系数据库](object-relational.md)（1NF 与嵌套类型）、[数据库系统](index.md)、[命题演算](../../../math/logic/propositional.md)（可靠性与完备性的同构）。

</details>

---

### 37. 编译原理｜词法分析与有穷自动机

- **页面**：[词法分析与有穷自动机](../docs/cs/compiler/lexer.md)
- **审阅结论**：**小修**
- **选页理由**：选识别与构造页，5 节覆盖词法接口、正规文法/正规式、NFA/DFA、DFA 化简、lex 与错误恢复。
- **篇幅**：11,271 → 10,063 字符（重写后为原页的 89.3%）
- **清晰**：正规式→NFA→DFA→最小化的构造链完整，子集构造例 3.1 的转移表可以手算核对。
- **简洁**：11,271 → 10,063 字符（89.3%），5 例 4 题，删去重复说明后更适合入门。
- **合理**：符合编译原理模板；但定理 3.1 的证明先写“按下面步骤构造”，真正的构造步骤却排在证明之后，阅读时需要来回跳。
- **建议**：
  1. 把“子集构造的步骤”移到定理 3.1 的证明之前（或并入证明的第一步），让证明引用已经出现的对象。
  2. 定理 2.1 的可空/空串情形只用括注带过；可补一句“先做 ε 闭包”或把这一情形写进示例。

<details>
<summary>展开重写后的完整页面（217 行，10,063 字符）</summary>

# 词法分析与有穷自动机

词法分析（lexical analysis）把源程序的字符流切分成词法记号，为语法分析（syntax analysis）提供输入。本页先界定词法分析器的任务与接口，再用正规式与右线性文法描述记号模式，然后用有穷自动机把描述变成可执行的识别算法，最后介绍 lex 工具与词法错误恢复。

!!! tip "前置与后续"
    前置：[文法和语言](grammar.md) 中的 Chomsky 分类、正规文法与定理 3.1（右线性文法与有穷自动机等价）；[编译程序与编译过程](intro.md) 中的阶段划分。后续：[自顶向下语法分析](ll.md)、[自底向上语法分析](lr.md)。

## 1. 词法分析的任务与接口

语法分析按记号工作，因此需要先完成「字符流 → 记号流」的转换；本节规定词法分析器的基本概念与接口。

!!! abstract "定义 1.1（词法单元、模式与词法记号）"
    设 $\Sigma$ 为字母表。源程序中实际出现的一段字符序列称为**词法单元**（lexeme），如标识符 `position`、整数 `60`、符号 `:=`。描述同一类词法单元形状的规则称为**模式**（pattern），通常用正规式（regular expression）给出（定义 2.1），如标识符的模式为 $\text{letter}(\text{letter}\mid\text{digit})^*$（letter、digit 分别为字母类与数字类）。
    
    词法分析程序的输出称为**词法记号**（token），是形如〈记号名, 属性值〉的二元组：记号名是同类词法单元共用的抽象名，属性值区分同类中的不同单元（如符号表指针或常数值）。例如 `position := initial + rate * 60` 的记号流为〈id,1〉〈assign〉〈id,2〉〈+〉〈id,3〉〈*〉〈num,60〉，其中 1、2、3 是标识符在符号表中的位置。空白与注释被删除，位置信息保留供报错。

!!! abstract "定义 1.2（两种接口方式）"
    **独立扫描方式**：词法分析作为单独的一遍运行，把记号写入中间文件，语法分析再从该文件读取。
    
    **调用返回方式**：词法分析器是一个子程序，语法分析每需要一个记号就调用它一次并立即返回；现代编译器大多采用这种方式。

分离的理由是两者理论工具不同（正规式/有穷自动机 vs 上下文无关文法（context-free grammar）/下推自动机），且扫描快、设备细节被隔离。词法分析器还负责跳过空白与注释、登记标识符、转换数字、统计行号并报告词法错误。

## 2. 正规文法与正规式

词法规则要用有限描述覆盖无穷多个词法单元；正规式与正规文法给出一套等价工具。

!!! abstract "定义 2.1（正规式）"
    $\Sigma^*$ 为 $\Sigma$ 上所有有限串之集；$L^*$ 为 $L$ 中串任意次连接之集（含 $\varepsilon$）。$\Sigma$ 上的**正规式**按下列规则递归定义，每个正规式 $r$ 表示语言 $L(r)\subseteq\Sigma^*$：
    
    - $\varepsilon$ 与 $\varnothing$ 是正规式，$L(\varepsilon)=\{\varepsilon\}$，$L(\varnothing)=\varnothing$；对每个 $a\in\Sigma$，$a$ 是正规式，$L(a)=\{a\}$；
    - 若 $r,s$ 是正规式，则 $(r)\mid(s)$、$(r)(s)$、$(r)^*$ 也是正规式，分别表示 $L(r)\cup L(s)$、$L(r)L(s)$、$L(r)^*$；
    - 有限次使用上述规则得到的表达式才是正规式。
    
    优先级从高到低为闭包、连接、选择；如 $(a\mid b)^*abb$ 描述所有以 $abb$ 结尾的串。

!!! abstract "定理 2.1（正规式与正规文法的等价）"
    设 $r$ 是正规式，则存在右线性文法 $G$ 使 $L(G)=L(r)$；反之，对每个右线性文法 $G$，存在正规式 $r$ 使 $L(r)=L(G)$。这里右线性文法指每条产生式形如 $A\to aB$ 或 $A\to a$（$A,B$ 为非终结符，$a$ 为终结符），并按 [文法和语言](grammar.md) 定理 3.1 的约定允许 $S\to\varepsilon$。

??? note "证明"
    **要证**：两个方向——(1) 正规式 $r$ 有右线性文法 $G_r$ 使 $L(G_r)=L(r)$；(2) 右线性文法 $G$ 有正规式 $r$ 使 $L(r)=L(G)$。
    
    **(1)** 对 $r$ 的结构归纳。$r=\varepsilon,a,\varnothing$ 分别取 $S\to\varepsilon$、$S\to a$、空产生式集。设两子文法的开始符为 $S_1,S_2$，非终结符不交：
    
    - $r_1\mid r_2$：新开始符 $S$，把 $S_1,S_2$ 的产生式原样复制给 $S$；
    - $r_1r_2$：把 $G_1$ 的终止产生式 $A\to a$ 改为 $A\to aS_2$，并入 $G_2$；
    - $r_1^*$：新开始符 $S$，令 $S\to\varepsilon$，把 $A\to a$ 改为 $A\to aS$，并把 $S_1$ 的产生式按同样规则复制给 $S$。
    
    构造保持右线性，对推导步数归纳即得 $L(G_r)=L(r)$（$r_1$ 可空时先分出 $\varepsilon$）。
    
    **(2)** 由 [文法和语言](grammar.md) 定理 3.1，$G$ 对应有穷自动机；给每条边标上正规式，逐个消去中间状态 $X$：入边 $p\xrightarrow{r_1}X$ 与出边 $X\xrightarrow{r_2}q$ 合并为 $p\xrightarrow{r_1r^*r_2}q$。每步状态数减一，最后初态到终态的标号即 $L(G)$ 的正规式。$\square$

这给出了「正规式 → 正规文法 → 有穷自动机」的理论依据；下一节把它变成算法。

## 3. 有穷自动机与子集构造

正规式描述语言，有穷自动机执行识别：Thompson 构造产出 NFA，子集构造把它确定化。

!!! abstract "定义 3.1（DFA 与 NFA）"
    **确定的有穷自动机**（deterministic finite automaton，DFA）是五元组 $M=(Q,\Sigma,\delta,q_0,F)$：$Q$ 为状态集，$\Sigma$ 为输入字母表，$q_0\in Q$ 为初态，$F\subseteq Q$ 为终态集，$\delta:Q\times\Sigma\to Q$ 为转移函数。
    
    **不确定的有穷自动机**（nondeterministic finite automaton，NFA）的转移函数为 $\delta:Q\times(\Sigma\cup\{\varepsilon\})\to 2^Q$。$\varepsilon\text{-}CLOSURE(q)$ 是从 $q$ 只沿 $\varepsilon$ 边可达的状态集（含 $q$ 自身）；扩展转移函数 $\hat\delta$（$Q\times\Sigma^*\to 2^Q$）为 $\hat\delta(q,\varepsilon)=\varepsilon\text{-}CLOSURE(q)$、$\hat\delta(q,wa)=\varepsilon\text{-}CLOSURE\bigl(\bigcup_{p\in\hat\delta(q,w)}\delta(p,a)\bigr)$。NFA 接受 $w$ 当且仅当 $\hat\delta(q_0,w)\cap F\neq\varnothing$，DFA 时 $\hat\delta(q_0,w)$ 为单个状态。

从正规式构造 NFA 用 Thompson 构造（输入 $r$，输出识别 $L(r)$ 的 NFA）：

1. 基础：$r=\varepsilon$ 取 $\varepsilon$ 边连接的初、终态；$r=a$ 取标 $a$ 的边；$r=\varnothing$ 取不连边的初、终态。
2. 并：$r_1\mid r_2$ 新建 $s,f$，从 $s$ 用 $\varepsilon$ 边连到两子初态，从两子终态用 $\varepsilon$ 边连到 $f$。
3. 连接：$r_1r_2$ 用 $\varepsilon$ 边把 $r_1$ 终态连到 $r_2$ 初态。
4. 闭包：$r_1^*$ 新建 $s,f$，加 $\varepsilon$ 边 $s\to$ 子初态、子终态$\to f$、$s\to f$、子终态$\to$ 子初态。

每步只增加常数个状态与边，故终止；所得 NFA 有 $O(|r|)$ 个状态。

!!! abstract "定理 3.1（子集构造，NFA 与 DFA 等价）"
    设 $N=(Q_N,\Sigma,\delta_N,q_0,F_N)$ 是 NFA。则存在 DFA $D=(Q_D,\Sigma,\delta_D,q_D,F_D)$ 使 $L(D)=L(N)$，且 $|Q_D|\le 2^{|Q_N|}$。这种构造称为**子集构造**（subset construction）。

??? note "证明"
    **要证**：按下面步骤构造的 $D$ 满足 $L(D)=L(N)$ 且 $|Q_D|\le 2^{|Q_N|}$。
    
    对 $|w|$ 归纳可证 $\hat\delta_D(q_D,w)=\hat\delta_N(q_0,w)$：$|w|=0$ 由 $q_D$ 的定义，归纳步由步骤 2 的转移式与 $\hat\delta_N$ 的递归式得到。故 $D$ 接受 $w$ 当且仅当 $\hat\delta_N(q_0,w)\cap F_N\neq\varnothing$，即 $w\in L(N)$；状态数由子集总数得界。$\square$

子集构造的步骤（输入 NFA $N$，输出 DFA $D$）：

1. 令 $T_0=\varepsilon\text{-}CLOSURE(q_0)$，状态集 $Q_D=2^{Q_N}$，$q_D=T_0$，把 $T_0$ 加入状态表并置未标记。
2. 取未标记子集 $T$，对每个 $a\in\Sigma$ 算 $U=\varepsilon\text{-}CLOSURE\bigl(\bigcup_{p\in T}\delta_N(p,a)\bigr)$；若 $U$ 不在表中则加入并置未标记，置 $\delta_D(T,a)=U$。
3. 重复第 2 步直到没有未标记子集；含 $F_N$ 中状态的子集为终态（记为 $F_D$）。

子集最多 $2^{|Q_N|}$ 个，故终止；最易错的是漏掉转移后的 $\varepsilon$ 闭包。

!!! example "例 3.1（由正规式构造 DFA）"
    构造识别 $(a\mid b)^*abb$ 的 DFA。

??? note "解答"
    **目标**：构造识别 $(a\mid b)^*abb$ 的 DFA。
    
    取等价的 NFA：状态 $0$ 为初态，读 $a,b$ 自环回 $0$，另有 $0\xrightarrow{a}1$、$1\xrightarrow{b}2$、$2\xrightarrow{b}3$，终态为 $3$。
    
    子集构造得 $A=\{0\}$、$B=\{0,1\}$、$C=\{0,2\}$、$D=\{0,3\}$，依次对应空前缀、$a$、$ab$、$abb$。转移表为：
    
    | 状态 | a | b |
    | :--- | :--- | :--- |
    | $A$ | $B$ | $A$ |
    | $B$ | $B$ | $C$ |
    | $C$ | $B$ | $D$ |
    | $D$ | $B$ | $A$ |
    
    终态集为 $\{D\}$。$abab$ 沿 $A\to B\to C\to B\to C$，拒绝；$aabb$ 沿 $A\to B\to B\to C\to D$，接受。$\square$

## 4. DFA 的化简

化简的任务是在不改变语言的前提下，合并子集构造所得 DFA 中的等价状态。

!!! abstract "定义 4.1（状态的等价与可区分）"
    设 DFA $M=(Q,\Sigma,\delta,q_0,F)$，$p,q\in Q$。若对一切 $w\in\Sigma^*$，$\hat\delta(p,w)\in F$ 与 $\hat\delta(q,w)\in F$ 同时成立或同时不成立，称 $p,q$ **等价**；否则称二者**可区分**，使其结果不同的串 $w$ 称为区分串。从初态读任何串都到不了的**不可达状态**可删；**死状态**（永远到不了终态）只能合并为一个陷阱状态，因 $\delta:Q\times\Sigma\to Q$ 全定义。

!!! abstract "定理 4.1（最小 DFA 的存在性与唯一性）"
    设 $M=(Q,\Sigma,\delta,q_0,F)$ 是 DFA。则存在 DFA $M'$ 使 $L(M')=L(M)$ 且 $M'$ 的状态数不多于任何与 $M$ 等价的 DFA；这样的 $M'$ 在状态重新命名意义下唯一，称为 $M$ 的**最小 DFA**（minimal DFA）。

??? note "证明"
    **要证**：(1) 从终态／非终态开始反复按后继所在类细分得到的划分所重建的 DFA 等价且状态数最少；(2) 任意两个最小 DFA 只差状态命名。
    
    存在性：从划分 $\{F,\ Q\setminus F\}$ 出发，若某类中 $p,q$ 的后继 $\delta(p,a),\delta(q,a)$ 属于不同类，就按 $a$ 后的去向细分该类。划分逐步变细，状态数有限，故终止。终止时同类状态对每个 $a$ 都转到同一类，由串长归纳知等价；不同类由细分过程有区分串，故任何等价 DFA 至少需要同样多的状态。
    
    唯一性：对两最小 DFA 的状态对做同样的划分，把同类状态配对，得到保持初态、转移与终态的双射，故二者同构。$\square$

DFA 化简的步骤（输入 DFA $D$，输出最小 DFA $D'$）：

1. 删除不可达状态，合并全部死状态为一个陷阱状态。
2. 初始划分取终态集与非终态集两类。
3. 对每个类 $G$，若 $p,q\in G$ 与某个 $a\in\Sigma$ 使 $\delta(p,a),\delta(q,a)$ 所在类不同，则按「对每个 $a$ 的后继所在类」将 $G$ 细分。
4. 重复第 3 步直到没有类可再分；每类并成一个状态，类间转移按代表元定义。

划分每轮至少增加一个类，状态数有限，故终止。

!!! example "例 4.1（化简一个 DFA）"
    字母表 $\{a,b,c\}$ 上的 DFA：$0\xrightarrow{a}1$、$1\xrightarrow{b}2$、$1\xrightarrow{c}3$，其余转移到死状态 $4$，终态集为 $\{2,3\}$。化简该 DFA。

??? note "解答"
    **目标**：求等价类划分并重建最小 DFA。
    
    初始划分为 $\{2,3\}$ 与 $\{0,1,4\}$；$\{2,3\}$ 行为相同，不可再分。
    
    考察 $\{0,1,4\}$：读 $b$ 时 $0\to4$、$1\to2$（2 在 $\{2,3\}$ 中），1 分出；再看 $\{0,4\}$：读 $a$ 时 $0\to1$（1 已单列）、$4\to4$，0 与 4 可区分。
    
    最终划分为 $\{0\},\{1\},\{2,3\},\{4\}$；合并 $2,3$ 后状态数由 5 降为 4，最小 DFA 仍识别 $\{ab,ac\}$。$\square$

## 5. 词法分析程序的自动构造与错误处理

**lex**（自由软件版本为 flex）把「正规式 + 动作」自动变成识别 DFA 与 C 函数 yylex。描述文件三段用 `%%` 分隔：定义段（常量、头文件、正规式宏）、规则段（正规式与动作）、用户子程序段（main、yyerror）。规则段按两条原则匹配：

- **最长匹配**：取能匹配的最长前缀，而不是第一条能匹配的规则；
- **优先级**：长度相同时，取书写顺序最靠前的规则。

这是工具约定而非理论定理。

!!! example "例 5.1（一个简单的 lex 规格说明）"
    编写一个 lex 程序，统计输入行数，并识别无符号整数（输出其值）。
    
    ```c
    %{
    int lines = 0;
    %}
    %%
    [0-9]+    { printf("NUM %d\n", atoi(yytext)); }
    \n        { lines++; }
    .         { }
    %%
    int main(void) { yylex(); printf("lines = %d\n", lines); return 0; }
    ```

??? note "解答"
    **目标**：解释规则匹配与 yylex 的执行。
    
    `[0-9]+` 匹配一个或多个数字：最长匹配使 `1234` 一次匹配四位，`yytext` 指向匹配串，`atoi` 转为整数；单个数字时 `[0-9]+` 与 `.` 都匹配一位，按优先级前者胜出。`\n` 统计行数，`.` 匹配除换行外的任意字符并丢弃。lex 把正规式变成 DFA 转移表；`yylex` 循环「读字符、查表、前进」，接受时回退到最长匹配处执行动作。$\square$

词法分析器的 `yylval` 向 yacc 传属性值、`%token` 声明记号名（见 [自底向上语法分析](lr.md)）；lex 的**开始条件**可按上下文切换规则集。词法错误通常不终止编译：删去或插入字符、在下一个空白处重新同步后继续扫描（与 [自顶向下语法分析](ll.md) 的恢复同理）。

## 例题

!!! example "例 6.1（从正规文法到正规式）"
    文法 $S\to aS\mid bS\mid aA$，$A\to bB\mid b$，$B\to a$。求它生成的语言的正规式，并说明该语言对应的记号类别。

??? note "解答"
    **目标**：写出 $L(G)$ 的正规式。
    
    $S\to aS$ 与 $S\to bS$ 生成任意长的 $\{a,b\}$ 前缀；出口只能走 $S\to aA$，由 $A\to bB$、$B\to a$ 得后缀 $aba$，由 $A\to b$ 得后缀 $ab$。故 $L(G)$ 的正规式为 $(a\mid b)^*a(b\mid ba)$。
    
    它对应「以 $ab$ 或 $aba$ 结尾」的记号类别。$\square$

!!! example "例 6.2（正规语言的边界）"
    证明 $L=\{a^nb^n\mid n\ge1\}$ 不能由任何有穷自动机识别。

??? note "解答"
    **目标**：说明 $L$ 不是正规语言。
    
    设识别 $L$ 的 DFA 有 $k$ 个状态。$k+1$ 个串 $a^0,\dots,a^k$ 中必有两个 $a^i,a^j$（$i<j$）停在同一个状态；续上 $b^i$ 后接受性相同，但 $a^ib^i\in L$，$a^jb^i\notin L$，矛盾。$\square$

## 习题

1. 构造生成下列语言的文法，指出各属于 Chomsky 哪一型，并说明 $L_2$ 为什么不能由正规文法生成：$L_1=\{a^ib^j\mid i,j\ge1\}$；$L_2=\{a^nb^n\mid n\ge1\}$；$L_3=\{a^nb^nc^n\mid n\ge1\}$。
2. 对正规式 $(a\mid b)^*a(a\mid b)$，用子集构造求等价的 DFA，并指出哪些状态对应「已读到倒数第二个符号为 $a$」。
3. 判断下面的 DFA 是否已最小，若不是则化简：状态 $0,1,2,3$，终态集 $\{2\}$，$0\xrightarrow{a}1$、$1\xrightarrow{b}2$、$2\xrightarrow{a}1$、$3\xrightarrow{a}3$，其余转移到 $3$。
4. 说明为什么 lex 生成的扫描器要用「最长匹配」而不是「最先匹配」：以输入 `12ab` 与规则 `[0-9]+`、`[0-9]+[a-z]+` 为例。

??? note "习题答案"
    **1.** $L_1$：$S\to aS\mid aA$，$A\to bA\mid b$，右线性，3 型。$L_2$：$S\to aSb\mid ab$，2 型；它不是正规语言（同例 6.2）。$L_3$：$S\to aSBC\mid aBC$，$CB\to BC$，$aB\to ab$，$bB\to bb$，$bC\to bc$，$cC\to cc$，1 型。
    
    **2.** 最少需要 5 个状态。记初态 $S$，非终态 $X$（已读一个 $a$ 或末两符号 $ba$）、$Y$（已读一个 $b$ 或末两符号 $bb$），终态 $P$（末两符号 $aa$）、$Q$（末两符号 $ab$）。转移为 $S\xrightarrow{a}X,S\xrightarrow{b}Y$；$X\xrightarrow{a}P,X\xrightarrow{b}Q$；$Y\xrightarrow{a}X,Y\xrightarrow{b}Y$；$P\xrightarrow{a}P,P\xrightarrow{b}Q$；$Q\xrightarrow{a}X,Q\xrightarrow{b}Y$。终态 $P,Q$ 对应「倒数第二个符号为 $a$」。
    
    **3.** 初始划分 $\{2\}$ 与 $\{0,1,3\}$。考察 $\{0,1,3\}$：读 $b$ 时 $0\to3$、$1\to2$，故 1 分出；再看 $\{0,3\}$：读 $a$ 时 $0\to1$、$3\to3$，故 0 与 3 可区分。最终划分为 $\{0\},\{1\},\{2\},\{3\}$，该 DFA 已是最小。
    
    **4.** 输入 `12ab` 时，`[0-9]+` 只匹配 `12`，而 `[0-9]+[a-z]+` 能匹配 `12ab`。若按「最先匹配」，`[0-9]+` 会把 `12ab` 切成 `12` 与 `ab`；最长匹配则整体识别，符合词法规则。

## 相关页面

- 先修：[文法和语言](grammar.md)、[编译程序与编译过程](intro.md)
- 后续：[自顶向下语法分析](ll.md)、[自底向上语法分析](lr.md)、[语法制导翻译与中间代码](sdt.md)
- 延伸：[字符串匹配](../algo/topics/string.md)、[术语表（中英对照）](../../appendix/glossary.md)

</details>

---

### 38. 机器学习｜线性网络与多层感知机

- **页面**：[线性网络与多层感知机](../docs/cs/ml/d2l-linear-mlp.md)
- **审阅结论**：**小修**
- **选页理由**：选架构/训练推导页，5 节覆盖线性回归、最大似然、softmax、MLP 与反向传播。
- **篇幅**：17,026 → 15,276 字符（重写后为原页的 89.7%）
- **清晰**：把“模型—损失—梯度”写成一条线，正规方程、softmax 梯度与两层网络反传都有分步证明/推导。
- **简洁**：17,026 → 15,276 字符（89.7%），5 节 2 例 3 题，核心公式密集但没有重复堆叠。
- **合理**：符合机器学习模板；但只有例 1.1（损失影响）与例 4.1（XOR 轨迹），§3 softmax 与 §5 反向传播没有算例；定理 4.1 通用近似也没有折叠证明或出处注记。
- **建议**：
  1. 补一个 softmax 或反向传播的小算例（如 2 类、2 个特征的数值梯度），让 §3/§5 的核心公式有可操作落点。
  2. 定理 4.1 后补一句“证明属函数逼近理论，本页只引用其意义”，或把开头/结尾的引用写完整，保持其他命题均附证明的体例。

<details>
<summary>展开重写后的完整页面（274 行，15,276 字符）</summary>

# 线性网络与多层感知机

深度网络每次迭代都重复同一套动作：仿射变换、逐元素非线性、由最大似然导出的损失、反向传播求梯度。本页在最小可分析的模型上把这套动作走一遍：线性回归与正规方程、高斯噪声下的最大似然、softmax 交叉熵、多层感知机与通用近似，最后写出反向传播公式。卷积网络与循环网络只是把这里的矩阵换成带结构的矩阵。

!!! tip "前置与后续"
    前置：矩阵乘法、链式法则与高斯密度，线性代数背景见[线性代数](../../math/linear-algebra/index.md)，沿负梯度走多远的策略见[随机优化算法](../../math/opt/sgd.md)；本区索引见[机器学习](index.md)。
    后续：[卷积神经网络](d2l-cnn.md)与[循环网络与注意力](d2l-rnn-attention.md)把仿射层换成结构化矩阵；概率视角的重述见[深度神经网络](bishop-deep.md)。

## 1. 线性回归：仿射模型与平方损失

模型类是把特征映射为预测值的参数化函数族，线性回归取其中最窄的一族。设训练集含 $n$ 个样本，第 $i$ 个样本的特征为 $x^{(i)}\in\mathbb{R}^d$、标签为 $y^{(i)}\in\mathbb{R}$，特征按行堆成设计矩阵 $X\in\mathbb{R}^{n\times d}$，标签排成 $y\in\mathbb{R}^n$。

!!! abstract "定义 1.1（线性回归与平方损失）"
    线性回归的参数是 $w\in\mathbb{R}^d$ 与偏置 $b\in\mathbb{R}$，预测值为

    $$\hat y=Xw+b,$$

    其中标量 $b$ 按广播加到 $Xw$ 的每个分量上。经验平方损失取

    $$L(w,b)=\frac{1}{2n}\lVert Xw+b-y\rVert_2^2,$$

    训练即求解 $(w^*,b^*)=\arg\min_{w,b}L(w,b)$。

严格说来 $Xw+b$ 是仿射映射；把常数 $1$ 作为额外一列拼进 $X$、把 $b$ 并入 $w$ 后，损失简写为 $L(w)=\frac{1}{2n}\lVert y-Xw\rVert_2^2$。偏置不可省：删去它，拟合超平面被迫经过原点；系数 $1/2$ 只抵消平方求导落下的 $2$，除以 $n$ 让目标保持在单样本量级。平方惩罚对称，但对大偏差增长极快：偏离 $3$ 的损失是偏离 $1$ 的九倍。

!!! abstract "命题 1.1（正规方程与唯一极小值）"
    在增广记号下 $L(w)=\frac{1}{2n}\lVert y-Xw\rVert_2^2$，$X\in\mathbb{R}^{n\times d}$ 列满秩。记 $\hat w=(X^\top X)^{-1}X^\top y$，则 $\hat w$ 是 $L$ 的唯一全局极小值点，并满足正规方程 $X^\top Xw^*=X^\top y$。

??? note "证明"
    **要证**：$\hat w$ 唯一地最小化 $L(w)$。

    **已知**：$X$ 列满秩，故 $X^\top X$ 可逆、$Xz=0$ 只有零解，且 $X^\top X\hat w=X^\top y$。

    **第一步（正交分解）**：在范数内减去再加回 $X\hat w$，展开得

    $$\lVert y-Xw\rVert_2^2=\lVert y-X\hat w\rVert_2^2+\lVert X(\hat w-w)\rVert_2^2+2(y-X\hat w)^\top X(\hat w-w).$$

    **第二步（交叉项为零）**：$(y-X\hat w)^\top X=(X^\top y-X^\top X\hat w)^\top=0^\top$，与 $w$ 无关。

    **第三步（下界可达）**：第一项不依赖 $w$；第二项非负，且因 $X$ 列满秩当且仅当 $w=\hat w$ 时为零。故 $L(w)=L(\hat w)+\frac{1}{2n}\lVert X(\hat w-w)\rVert_2^2\ge L(\hat w)$，等号仅当 $w=\hat w$。

    **第四步（微积分复核）**：$\nabla_wL=-\frac{1}{n}X^\top(y-Xw)$，置零即 $X^\top Xw=X^\top y$。

    **结论**：$\hat w$ 是唯一全局极小值点，由正规方程定位。$\square$

几何上 $\hat w$ 使残差与 $X$ 的列空间正交，$\hat y=X\hat w$ 是 $y$ 在该列空间上的正交投影。若 $X$ 列相关（冗余特征或 $d>n$），$X^\top X$ 奇异，最小二乘解存在但不唯一。平方损失不抗离群标签，见例 1.1。

## 2. 损失从何而来：最大似然

平方损失不是先验选择，而是噪声分布的函数：把模型写成「真实关系加噪声」，损失就由似然唯一确定；同一条路线也解释分类任务为何用交叉熵。

!!! abstract "命题 2.1（高斯噪声下的平方损失）"
    设 $y^{(i)}=w^\top x^{(i)}+b+\epsilon^{(i)}$，$\epsilon^{(1)},\dots,\epsilon^{(n)}$ 独立同分布于 $\mathcal{N}(0,\sigma^2)$、$\sigma>0$ 固定。记 $\hat y^{(i)}=w^\top x^{(i)}+b$、残差 $r^{(i)}=\hat y^{(i)}-y^{(i)}$，则负对数似然为

    $$-\sum_{i=1}^{n}\log p(y^{(i)}\mid x^{(i)})=n\log\sigma+\frac{n}{2}\log(2\pi)+\frac{n}{\sigma^2}L(w,b),$$

    于是关于 $(w,b)$ 最小化负对数似然与最小化定义 1.1 的 $L(w,b)$ 等价。

??? note "证明"
    **要证**：负对数似然与 $L(w,b)$ 只差一个与 $(w,b)$ 无关的常数和一个正因子 $n/\sigma^2$，故极小值点相同。

    **已知**：$p(y^{(i)}\mid x^{(i)})=(2\pi\sigma^2)^{-1/2}\exp\!\big(-(r^{(i)})^2/(2\sigma^2)\big)$，样本独立使联合密度取乘积。

    **第一步（取对数）**：$-\log\prod_i p_i=\sum_i\big[\tfrac12\log(2\pi\sigma^2)+\frac{(r^{(i)})^2}{2\sigma^2}\big]$。

    **第二步（合并常数）**：常数项共 $\tfrac{n}{2}\log(2\pi\sigma^2)$，平方项为 $\frac{1}{2\sigma^2}\sum_i(r^{(i)})^2=\frac{n}{\sigma^2}L(w,b)$。

    **第三步（等价性）**：$n/\sigma^2>0$，故负对数似然与 $L$ 在同一点取到极小，梯度只差同一正因子。

    **结论**：高斯噪声假设下，最大似然就是最小二乘。$\square$

把噪声换成拉普拉斯分布 $p(r)\propto e^{-|r|/\beta}$（$\beta>0$），负对数似然正比于 $\sum_i|r^{(i)}|$，即最小化平均绝对误差——例 1.1 中它对单个坏标签几乎无反应。把标签换成多类的条件分布，最大似然就给出下一节的交叉熵。

## 3. softmax 回归与交叉熵

分类任务不能把类别编号当作数值直接回归：编号不带顺序。独热编码消除顺序，softmax 再把分数变成概率。

!!! abstract "定义 3.1（softmax 回归）"
    设 $q$ 个类别，标签 $y\in\{1,\dots,q\}$，其独热向量记作 $y\in\{0,1\}^q$。参数为 $W\in\mathbb{R}^{d\times q}$（第 $j$ 列为 $w_j$）与 $b\in\mathbb{R}^q$。对输入 $x\in\mathbb{R}^d$，logit 与预测分布为

    $$o=W^\top x+b,\qquad \hat y=\operatorname{softmax}(o),\quad \hat y_j=\frac{e^{o_j}}{\sum_{k=1}^{q}e^{o_k}}.$$

    小批量下 $O=XW+\mathbf 1b^\top\in\mathbb{R}^{n\times q}$、$\hat Y=\operatorname{softmax}(O)$ 按行施加，交叉熵 $l(y,\hat y)=-\sum_{j=1}^{q}y_j\log\hat y_j=-\log\hat y_y$，批量经验损失取 $L=\frac{1}{n}\sum_i l^{(i)}$。

这是通用的分类头：$d$ 个输入直接连到 $q$ 个 logit，参数量 $dq+q$。Fashion-MNIST 上 $d=784$、$q=10$，共 $7{,}850$ 个参数；交叉熵在正确类概率趋近 $1$ 时趋于 $0$，趋近 $0$ 时发散到 $+\infty$。

!!! abstract "命题 3.1（softmax 的代数性质）"
    设 $o\in\mathbb{R}^q$、$\hat y=\operatorname{softmax}(o)$，$\mathbf 1$ 为全 $1$ 向量。则

    (i) 平移不变：对任意 $c\in\mathbb{R}$，$\operatorname{softmax}(o+c\mathbf 1)=\operatorname{softmax}(o)$；
    (ii) 对数几率：$o_i-o_j=\log(\hat y_i/\hat y_j)$；
    (iii) $q=2$ 时 $\hat y_1=\sigma(o_1-o_2)$（$\sigma$ 为 sigmoid 函数），即二元 softmax 回归就是逻辑回归；
    (iv) 排序保持：$\arg\max_j\hat y_j=\arg\max_j o_j$。

??? note "证明"
    **要证**：上述 (i)–(iv) 四条。

    **已知**：$\hat y_j=e^{o_j}/\sum_k e^{o_k}$，且 $z\mapsto e^z$ 严格单调递增。

    **第一步（(i)）**：$\operatorname{softmax}(o+c\mathbf 1)_j=e^{o_j+c}/\sum_k e^{o_k+c}=\hat y_j$，与 $c$ 无关。

    **第二步（(ii)）**：$\hat y_i/\hat y_j=e^{o_i-o_j}$，两边取对数。

    **第三步（(iii)）**：$q=2$ 时分母为 $e^{o_1}+e^{o_2}$，分子分母同除 $e^{o_2}$ 得 $1/(1+e^{o_2-o_1})=\sigma(o_1-o_2)$。

    **第四步（(iv)）**：指数严格单调，故 $o_j\ge o_k$ 与 $\hat y_j\ge\hat y_k$ 等价，取最大值的下标相同。

    **结论**：softmax 只依赖 logit 之差，且在 $q=2$ 时退化为 sigmoid。$\square$

性质 (i) 给出数值保护：计算前减去 $o_{\max}$，结果不变，却把指数自变量压到不超过 $0$，避开 $e^{709}$ 以上的浮点溢出；配合 log-sum-exp 形式的融合交叉熵，整个实数范围都不会出现 inf 或 NaN。性质 (ii) 说明 logit 即对数几率。

softmax 保持 $o_j$ 的大小顺序，故类别 $j$ 的胜出区域由 $q-1$ 个半空间 $(w_j-w_k)^\top x+(b_j-b_k)\ge0$ 交成，把 $\mathbb{R}^d$ 划成 $q$ 个凸多面体；要非凸的决策区域必须插入隐藏层。

!!! abstract "命题 3.2（交叉熵的梯度是残差）"
    沿用定义 3.1 的单样本记号，设 $\hat y=\operatorname{softmax}(o)$、交叉熵 $l=-\sum_j y_j\log\hat y_j$，$y$ 为独热向量。则

    $$\frac{\partial l}{\partial o_i}=\hat y_i-y_i,$$

    批量下 $\frac{\partial L}{\partial O}=\frac{1}{n}(\hat Y-Y)$，且 $\frac{\partial L}{\partial W}=X^\top\frac{\partial L}{\partial O}$、$\frac{\partial L}{\partial b}=\mathbf 1^\top\frac{\partial L}{\partial O}$。

??? note "证明"
    **要证**：$\partial l/\partial o_i=\hat y_i-y_i$，并由此得到批量形式。

    **已知**：$\partial\hat y_j/\partial o_i=\hat y_j(\delta_{ij}-\hat y_i)$，$\sum_j y_j=1$。

    **第一步（链式法则）**：$l$ 只通过各 $\hat y_j$ 依赖 $o_i$，故

    $$\frac{\partial l}{\partial o_i}=-\sum_{j=1}^{q}\frac{y_j}{\hat y_j}\cdot\hat y_j(\delta_{ij}-\hat y_i)=-y_i+\hat y_i\sum_{j=1}^{q}y_j.$$

    **第二步（用独热性）**：$\sum_j y_j=1$ 给出 $\partial l/\partial o_i=\hat y_i-y_i$；把 $q$ 个分量并成向量并对批量取平均得 $\partial L/\partial O=(\hat Y-Y)/n$。

    **第三步（向后一层）**：$O=XW+\mathbf 1b^\top$ 关于 $W$ 线性，$\partial O_{ij}/\partial W_{kj}=X_{ik}$，故 $(X^\top G)_{kj}=\sum_i X_{ik}G_{ij}$，即 $\partial L/\partial W=X^\top G$；同理 $\partial L/\partial b=\mathbf 1^\top G$。

    **结论**：指数与对数求导后相消，交叉熵的梯度只剩残差 $\hat Y-Y$，与线性回归的 $X^\top(Xw-y)/n$ 同为「输入转置乘残差」。$\square$

命题 3.2 把分类头的梯度压成残差 $\hat Y-Y$ 与输入的乘积，第 5 节的反向传播正是把它送回隐藏层。

## 4. 多层感知机与非线性

线性层有两项结构性限制：单调性（增大 $x_i$ 总把 $o_j$ 推向同一方向）与缺乏特征交互（边际效应与其余坐标无关）；四点 XOR 是最简判例。

!!! abstract "命题 4.1（XOR 不可由仿射规则分开）"
    取四点 $(0,0),(0,1),(1,0),(1,1)$，按异或标注：恰有一个坐标等于 $1$ 时 $y=1$，否则 $y=0$。则对任意 $w_1,w_2,b\in\mathbb{R}$，决策规则「$w_1x_1+w_2x_2+b>0$ 判为 $1$」至少误分类其中一个点。

??? note "证明"
    **要证**：不存在 $w_1,w_2,b$ 使四个点全部分类正确。

    **已知**：正确分类要求 $(0,1)$ 与 $(1,0)$ 满足 $w_2+b>0$、$w_1+b>0$；$(0,0)$ 与 $(1,1)$ 满足 $b\le0$、$w_1+w_2+b\le0$。

    **第一步（类 1 一侧）**：两式相加得 $w_1+w_2+2b>0$。

    **第二步（类 0 一侧）**：两式相加得 $w_1+w_2+2b\le0$。

    **第三步（矛盾）**：同一表达式既严格大于零又不大于零，不可能。

    **结论**：任何仿射规则都至少错一个点。几何上两条对角线交于 $(1/2,1/2)$，而仿射函数在该点的值等于任一条对角线两端点取值的平均，故没有直线能分开两类。$\square$

突破方式是在输入与输出间插入隐藏层：先仿射映射，再逐元素非线性，最后由线性输出层给出 logit。

!!! abstract "定义 4.1（多层感知机）"
    设 $H^{(0)}=X\in\mathbb{R}^{n\times d}$，隐藏宽度 $h_1,\dots,h_{K-1}$，记 $h_0=d$、$h_K=q$；参数为 $W^{(k)}\in\mathbb{R}^{h_{k-1}\times h_k}$ 与 $b^{(k)}\in\mathbb{R}^{h_k}$，$\phi$ 为逐元素非线性。$K$ 层感知机按

    $$H^{(k)}=\phi\big(H^{(k-1)}W^{(k)}+b^{(k)}\big)\ (k=1,\dots,K-1),\qquad O=H^{(K-1)}W^{(K)}+b^{(K)}$$

    计算，前 $K-1$ 步的中间量称为隐藏层，$Z^{(k)}=H^{(k-1)}W^{(k)}+b^{(k)}$ 称为预激活值；参数量为 $\sum_{k=1}^{K}(h_{k-1}+1)h_k$。

对 Fashion-MNIST（$d=784$、$q=10$）取 $K=2$、$h_1=256$，参数量为 $785\times256+257\times10=203{,}530$，约是 softmax 回归的 $26$ 倍。非线性通常取 $\operatorname{ReLU}(z)=\max(z,0)$：其导数在 $z>0$ 处为 $1$、$z<0$ 处为 $0$，反向传播只做一次掩码；sigmoid 与 $\tanh$ 的导数都不超过 $1$，深层堆叠时正是梯度消失的来源。

!!! abstract "命题 4.2（无激活时多层坍缩为单仿射层）"
    若定义 4.1 中取 $\phi(z)=z$，则对任意层数 $K$ 存在 $\tilde W\in\mathbb{R}^{d\times q}$ 与 $\tilde b\in\mathbb{R}^q$ 使 $O=X\tilde W+\tilde b$；特别地 $\operatorname{rank}\tilde W\le\min_k h_k$，故只要某个隐藏层宽度小于 $d$，模型只能给出 $d\to q$ 的低秩仿射映射。

??? note "证明"
    **要证**：恒等激活下任意 $K$ 层复合等于单个仿射映射，且复合矩阵的秩被最窄一层限制。

    **已知**：$\phi$ 为恒等映射，故 $H^{(k)}=H^{(k-1)}W^{(k)}+b^{(k)}$。

    **第一步（$K=2$）**：$O=(XW^{(1)}+b^{(1)})W^{(2)}+b^{(2)}=X(W^{(1)}W^{(2)})+b^{(1)}W^{(2)}+b^{(2)}$，取 $\tilde W=W^{(1)}W^{(2)}$、$\tilde b=b^{(1)}W^{(2)}+b^{(2)}$。

    **第二步（归纳）**：设前 $k-1$ 层的复合是 $H^{(k-1)}=X\tilde W_{k-1}+\tilde b_{k-1}$，代入第 $k$ 层得 $H^{(k)}=X(\tilde W_{k-1}W^{(k)})+(\tilde b_{k-1}W^{(k)}+b^{(k)})$，仍是同一形式；递推到 $K$ 即得结论。

    **第三步（秩）**：$\tilde W=W^{(1)}W^{(2)}\cdots W^{(K)}$，而 $\operatorname{rank}(AB)\le\min\{\operatorname{rank}A,\operatorname{rank}B\}$，故 $\operatorname{rank}\tilde W\le\min_k h_k$。

    **结论**：不带非线性时，堆叠不扩展函数族，深度完全无效。$\square$

插入 ReLU 后两个隐藏单元就能求解 XOR（见例 4.1）：隐藏空间里两类线性可分，而阈值 $1/2$ 的直线原像是输入平面上的带状区域 $1/2<x_1+x_2<3/2$，不是半空间。

一维情形看得最清楚：每个单元 $a_j\operatorname{ReLU}(x-t_j)$ 贡献一个折点，$h$ 个单元之和是含 $h$ 个内节点的折线，而有界区间上的连续函数都能被足够密的折线一致逼近。推广到 $\mathbb{R}^d$ 就是通用近似定理。

!!! abstract "定理 4.1（通用近似）"
    设 $\phi:\mathbb{R}\to\mathbb{R}$ 连续且不是多项式。则对 $\mathbb{R}^d$ 的任意紧子集 $S$、任意连续函数 $f:S\to\mathbb{R}$ 与任意 $\epsilon>0$，存在深度为 $2$ 的网络（宽度 $h$、参数 $W^{(1)}\in\mathbb{R}^{d\times h}$、$b^{(1)}\in\mathbb{R}^h$、$w^{(2)}\in\mathbb{R}^h$、$b^{(2)}\in\mathbb{R}$），使

    $$\sup_{x\in S}\Big|f(x)-\Big(w^{(2)\top}\phi\big(W^{(1)\top}x+b^{(1)}\big)+b^{(2)}\Big)\Big|<\epsilon.$$

定理（Cybenko 1989；Leshno 等 1993）未说明 $h$ 要多大（可能随 $d$ 指数增长），也未说明梯度下降能否从有限数据学出这组权重。深度的作用在于参数效率：帐篷函数 $g(z)=2\operatorname{ReLU}(z)-4\operatorname{ReLU}(z-1/2)$ 与自身复合 $m$ 次得到 $2^m$ 段折线，单层表示同样段数至少需要 $2^m-1$ 个单元（$m=10$ 时单层需 $1023$ 个，而 $10$ 层只需 $20$ 个）。

## 5. 反向传播：计算图上的链式法则

把各层串起来后，训练只剩一件事：已知损失关于输出的梯度，把它送到每个参数上。反向传播前向时保存中间量，反向时从损失出发逐层左乘雅可比。

!!! abstract "命题 5.1（两层网络的梯度公式）"
    取定义 4.1 中 $K=2$ 的记号：$Z=XW^{(1)}+b^{(1)}$，$H=\phi(Z)$，$O=HW^{(2)}+b^{(2)}$，$\phi$ 逐元素可微，$L$ 是关于 $O$ 的可微标量函数，记 $G=\partial L/\partial O\in\mathbb{R}^{n\times q}$。则

    $$\frac{\partial L}{\partial W^{(2)}}=H^\top G,\quad\frac{\partial L}{\partial b^{(2)}}=\mathbf 1^\top G,\quad\frac{\partial L}{\partial H}=GW^{(2)\top},\quad\frac{\partial L}{\partial Z}=\frac{\partial L}{\partial H}\odot\phi'(Z),$$

    $$\frac{\partial L}{\partial W^{(1)}}=X^\top\frac{\partial L}{\partial Z},\quad\frac{\partial L}{\partial b^{(1)}}=\mathbf 1^\top\frac{\partial L}{\partial Z},\quad\frac{\partial L}{\partial X}=\frac{\partial L}{\partial Z}W^{(1)\top},$$

    其中 $\odot$ 为逐元素乘积，各梯度的形状分别与对应参数一致。

??? note "证明"
    **要证**：上述七个梯度恒等式。

    **已知**：$O_{ij}=\sum_k H_{ik}W^{(2)}_{kj}+b^{(2)}_j$，$Z_{ik}=\sum_l X_{il}W^{(1)}_{lk}+b^{(1)}_k$，$H_{ik}=\phi(Z_{ik})$。

    **第一步（对输出层权重）**：$L$ 只经 $O_{\cdot j}$ 依赖 $W^{(2)}_{kj}$，故 $\partial L/\partial W^{(2)}_{kj}=\sum_i G_{ij}H_{ik}=(H^\top G)_{kj}$；对 $b^{(2)}_j$ 同理得 $\sum_i G_{ij}$。

    **第二步（回传到隐藏层）**：$H_{ik}$ 只影响第 $i$ 行的 $O_{i\cdot}$，故 $\partial L/\partial H_{ik}=\sum_j G_{ij}W^{(2)}_{kj}=(GW^{(2)\top})_{ik}$。

    **第三步（穿过激活）**：$\phi$ 逐元素，$Z_{ik}$ 只影响 $H_{ik}$，故 $\partial L/\partial Z_{ik}=\partial L/\partial H_{ik}\cdot\phi'(Z_{ik})$，写成矩阵即逐元素乘积。

    **第四步（重复第一步的论证）**：把 $\partial L/\partial Z$ 当作新的上游梯度、$X$ 当作输入，即得 $\partial L/\partial W^{(1)}=X^\top\partial L/\partial Z$；对 $X$ 求导得 $\partial L/\partial X=(\partial L/\partial Z)W^{(1)\top}$。

    **结论**：每个参数的梯度都是「本层输入的转置」乘「回传到该层输出的梯度」，一次反向扫描同时得到全部梯度。$\square$

形状决定代价：$H^\top G$ 是 $h\times n$ 乘 $n\times q$，$X^\top\partial L/\partial Z$ 是 $d\times n$ 乘 $n\times h$，计算量与小批量、参数量成线性，且各样本互不依赖——这正是小批量并行与 GPU 的用武之地。一次前向加一次反向约为前向的两倍；若改用中心差分核对梯度，$203{,}530$ 个参数需约四十万次额外前向。代价在显存：反向必须复用前向的各层激活，训练显存随层数与批量线性增长。

接上命题 3.2，两层分类网络有 $\partial L/\partial W^{(2)}=H^\top(\hat Y-Y)/n$ 与 $\partial L/\partial Z=\big((\hat Y-Y)W^{(2)\top}/n\big)\odot\phi'(Z)$，其中 $H=\phi(XW^{(1)}+b^{(1)})$ 是 $W^{(1)}$ 的非线性函数，故 $\partial L/\partial W^{(1)}$ 整体非线性，非凸性来自 $H$ 对 $W^{(1)}$ 的依赖，而不来自残差项。

## 例题

!!! example "例 1.1（手算：一个坏标签对两种损失的影响）"
    在 $y=2x$ 上取 $x=1,\dots,20$ 二十个点，拟合过原点的模型 $\hat y=wx$。把 $x=6$ 处的标签由 $12$ 改成 $10000$，分别求平方损失 $\frac{1}{2n}\sum_i(wx_i-y_i)^2$ 与平均绝对误差 $\frac{1}{n}\sum_i|wx_i-y_i|$ 的最小化者，并说明差异的来源。

??? note "解答"
    **求解**：两种损失的最小化参数 $w^*$ 及差异来源。

    **平方损失**：令 $\frac{d}{dw}\frac{1}{2n}\sum_i(wx_i-y_i)^2=0$ 得 $w\sum_i x_i^2=\sum_i x_iy_i$。由 $\sum_{i=1}^{20}i^2=2{,}870$，未污染时 $\sum_i x_iy_i=2\sum_i x_i^2=5{,}740$；改动 $x=6$ 处只需减 $6\cdot12=72$、加 $6\cdot10{,}000=60{,}000$，得 $65{,}668$，故 $w^*=65{,}668/2{,}870\approx22.88$。

    **绝对误差**：它的一阶条件使 $w$ 落在比值 $y_i/x_i$ 的中位数上；十九个点的比值都是 $2$，唯一受污染的比值是 $10{,}000/6\approx1{,}667$，中位数仍是 $2.00$。

    **来源**：平方损失的梯度按残差加权，一个 $10{,}000$ 的误差压倒了十九个干净点的合力；绝对误差的梯度只记符号，单个离群点在符号上只有一票。若长尾噪声不可控，应当换损失，而不是换优化器。

!!! example "例 4.1（算法轨迹：两个 ReLU 单元求解 XOR）"
    取 $W^{(1)}_1=W^{(1)}_2=(1,1)^\top$、$b^{(1)}=(0,-1)$、$w^{(2)}=(1,-2)$、$b^{(2)}=0$，逐点算出四个 XOR 输入的前向输出，并说明隐藏空间里的一条直线如何对应输入平面上的带状区域。

??? note "解答"
    **求解**：四个输入的前向输出与线性决策边界的原像。

    **化简**：两个单元都只看 $s=x_1+x_2$，故 $h_1=\operatorname{ReLU}(s)=s$（$s\ge0$）、$h_2=\operatorname{ReLU}(s-1)$，输出 $o=h_1-2h_2$。

    **逐点**：$(0,0)$ 给 $s=0$、$h=(0,0)$、$o=0$；$(0,1)$ 与 $(1,0)$ 都给 $s=1$、$h=(1,0)$、$o=1$；$(1,1)$ 给 $s=2$、$h=(2,1)$、$o=0$。输出恰为 $(0,1,1,0)$，与异或标签一致。

    **几何**：隐藏空间里类 1 的两个点重合于 $(1,0)$，类 0 的点落在 $(0,0)$ 与 $(2,1)$，一条直线即可分开。取阈值 $1/2$ 时 $h_1-2h_2=1/2$ 的原像：$s<1$ 时化为 $s=1/2$，$s\ge1$ 时化为 $2-s=1/2$ 即 $s=3/2$，故类 1 区域是带状 $1/2<x_1+x_2<3/2$，不是任何半空间，恰是命题 4.1 的壁垒被隐藏层绕开之处。

## 习题

1. 设 $q$ 类 softmax 回归的参数为 $(W,b)$。证明把每个 $b_j$ 同时加上同一常数 $c$ 不改变任何预测与损失，并说明这对损失曲面、Hessian 与优化过程意味着什么，给出两种消除冗余的写法。
2. 在 Fashion-MNIST（$d=784$、$q=10$）上，比较 softmax 回归与含 $h=256$ 个 ReLU 单元的单隐藏层 MLP 的参数量、float32 权重占用与每样本前向的乘加次数 $dh+hq$，并解释为什么约 $26$ 倍的参数量没有带来约 $26$ 倍的训练时间。
3. 设两层 MLP 的输出 $O=HW^{(2)}+b^{(2)}$、$H=\phi(XW^{(1)}+b^{(1)})$，损失为交叉熵的批量平均。用命题 3.2 与命题 5.1 写出 $\partial L/\partial W^{(2)}$ 与 $\partial L/\partial W^{(1)}$，并与线性回归的 $\partial L/\partial w=X^\top(Xw-y)/n$ 比较非凸性的来源。

??? note "习题答案"
    **1.** 每个 $o_j$ 都加上 $c$，由命题 3.1(i) 预测与损失逐点不变。于是沿参数方向 $(0,\,c\mathbf 1)$ 损失恒定：梯度满足 $\sum_j\partial L/\partial b_j=0$，Hessian 至少有一个零特征值，最小化点不唯一，SGD 会沿该平方向随机游走、损失不降。消除办法：把某一类的 logit 固定为 $0$（如令 $w_q=\mathbf 0$、$b_q=0$），或加 $\ell_2$ 惩罚 $\frac{\lambda}{2}\lVert W\rVert_2^2+\frac{\lambda}{2}\lVert b\rVert_2^2$ 使平方向有唯一最小点。

    **2.** softmax 回归有 $784\times10+10=7{,}850$ 个参数，float32 约 $31$ kB；MLP 有 $785\times256+257\times10=203{,}530$ 个参数，约 $0.8$ MB，是前者的 $25.9$ 倍。每样本前向乘加次数分别为 $7{,}840$ 与 $784\times256+256\times10=203{,}520$。两种规模的算力都未喂满设备，每轮耗时由数据加载、框架调度与访存带宽主导，故几乎相同；实测准确率由约 $84\%$ 升到约 $87\%$，错误率降了约五分之一。

    **3.** 由命题 3.2，$G=\partial L/\partial O=(\hat Y-Y)/n$，故 $\partial L/\partial W^{(2)}=H^\top(\hat Y-Y)/n$。由命题 5.1，$\partial L/\partial H=GW^{(2)\top}$，$\partial L/\partial Z=\partial L/\partial H\odot\phi'(Z)$，从而 $\partial L/\partial W^{(1)}=X^\top\big((\hat Y-Y)W^{(2)\top}/n\odot\phi'(Z)\big)$。两者的残差结构相同：都是输入转置乘残差。区别在于第二层用的是 $H=\phi(XW^{(1)}+b^{(1)})$，$\partial L/\partial W^{(1)}$ 关于 $W^{(1)}$ 非线性；线性回归的 $X$ 固定、损失关于 $w$ 是二次的，有闭式解，MLP 则没有。

## 相关页面

- 本区：[机器学习](index.md)：本区全部页面的索引与阅读顺序。
- 先修：[线性代数](../../math/linear-algebra/index.md)：列空间、投影与秩，是命题 1.1 与命题 4.2 的几何语言。
- 先修：[随机优化算法](../../math/opt/sgd.md)：本页给出梯度，沿负梯度走多远与走多稳的策略在此。
- 后续：[卷积神经网络](d2l-cnn.md)：把全连接层换成局部连接与权重共享，直接沿用本页的仿射层与反向传播。
- 后续：[循环网络与注意力](d2l-rnn-attention.md)：序列上的 BPTT 就是命题 5.1 沿时间维度连乘。
- 对照：[深度神经网络](bishop-deep.md)：从概率与贝叶斯视角重述网络结构与训练。

</details>

---

## 附：未采纳/待决定的事项

- 本次仅完成“重写 + 审阅”，没有把上述建议回改到页面；因此报告中的“需改/小修”是待办，不是已完成修改。
- 两处“需改”建议优先于后续所有润色；尤其 `math/logic/propositional.md` 的证明完整性与 `cs/systems/ics/isa-lc3.md` 的 ISA 事实，应先处理。
- 若希望统一“每个编号结论都有折叠证明/推导”，可先从“优先处理”第 3 条的清单入手，再复查 `math-functional-analysis`、`math-analysis` 等只给直接说明的推论是否属于允许的省略。

