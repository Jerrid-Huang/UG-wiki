# 符号表

全站符号按学科分组。同一符号在不同学科中可能有不同含义，使用前请先确认所在小节。

!!! tip "前置与后续"
    本页是纯查表页，无前置知识。后续：与[术语表（中英对照）](glossary.md)、[教材索引与页码对照](sources.md)配合使用，各记号的完整定义见对应知识页面，阅读顺序见[学习路线图](roadmap.md)。

## 1. 集合、逻辑与证明

| 符号 | 含义 | 符号 | 含义 |
| :--- | :--- | :--- | :--- |
| $\varnothing$ | 空集 | $A\subseteq B$ | $A$ 是 $B$ 的子集 |
| $A\cup B$、$A\cap B$ | 并、交 | $A\setminus B$ | 差集 |
| $\lvert A\rvert$ | 集合的基数 | $\mathcal{P}(A)$ | 幂集 |
| $\forall$、$\exists$ | 任意、存在 | $\neg$、$\wedge$、$\vee$ | 非、且、或 |
| $\Rightarrow$、$\Leftrightarrow$ | 蕴含、等价 | $\vdash$、$\vDash$ | 可证、语义蕴涵 |
| $\square$ | 证明结束 | $\blacksquare$ | 证明结束（强调） |

## 2. 数学分析与数值计算

| 符号 | 含义 | 符号 | 含义 |
| :--- | :--- | :--- | :--- |
| $\lvert x\rvert$ | 绝对值 | $\lVert x\rVert_p$ | 向量 $p$-范数 |
| $\lVert A\rVert$ | 矩阵范数 | $\kappa(A)$ | 条件数 $\lVert A\rVert\lVert A^{-1}\rVert$ |
| $\rho(A)$ | 谱半径 | $\sigma(A)$ | 谱（特征值集合） |
| $\lambda_i$ | 特征值 | $\sigma_i$ | 奇异值 |
| $A^{\mathsf T}$、$A^{*}$ | 转置、共轭转置 | $A^{\dagger}$ | Moore–Penrose 伪逆 |
| $O(h^p)$ | $p$ 阶截断误差 | $\varepsilon_{\mathrm{mach}}$ | 机器精度 |
| $f[x_0,\dots,x_n]$ | 差商 | $H_n$ | Hilbert 矩阵 |
| $\nabla f$ | 梯度 | $\Delta f$ | Laplacian |
| $\partial_t u$、$u_t$ | 对 $t$ 的偏导 | $\hat{f}(\xi)$ | Fourier 变换 |

## 3. 概率与随机过程

| 符号 | 含义 | 符号 | 含义 |
| :--- | :--- | :--- | :--- |
| $\Pr(A)$ | 事件概率 | $\mathbb{E}[X]$ | 期望 |
| $\operatorname{Var}(X)$ | 方差 | $\operatorname{Cov}(X,Y)$ | 协方差 |
| $X\sim N(\mu,\sigma^2)$ | 正态分布 | $X\sim\mathrm{Po}(\lambda)$ | 泊松分布 |
| $P=(p_{ij})$ | 转移概率矩阵 | $\pi$ | 平稳分布 |
| $N(t)$ | 计数过程 | $\{X_t\}$ | 随机过程 |
| $\mathcal{F}_t$ | 信息流（$\sigma$ 代数） | $\tau$ | 停时 |
| $B(t)$、$W(t)$ | Brown 运动 | $R_X(\tau)$ | 自相关函数 |
| $S_X(\omega)$ | 功率谱密度 | $\mu_t=\mathbb{E}[X_t]$ | 均值函数 |

## 4. 图论

| 符号 | 含义 | 符号 | 含义 |
| :--- | :--- | :--- | :--- |
| $G=(V,E)$ | 图 | $\lvert V\rvert,\lvert E\rvert$ | 阶、规模 |
| $\deg(v)$ | 顶点度 | $\delta(G)$、$\Delta(G)$ | 最小度、最大度 |
| $N(v)$ | 邻域 | $d(u,v)$ | 距离 |
| $\kappa(G)$ | 点连通度 | $\kappa'(G)$ | 边连通度 |
| $\chi(G)$ | 色数 | $\chi'(G)$ | 边色数 |
| $K_n$、$K_{m,n}$ | 完全图、完全二部图 | $\overline{G}$ | 补图 |
| $G[W]$ | 诱导子图 | $G-S$ | 删点 |
| $A(G)$、$L(G)$ | 邻接矩阵、Laplacian | $\omega(G)$ | 团数 |
| $\alpha(G)$ | 独立数 | $\nu(G)$ | 匹配数；图论部分页面也用 $\nu$ 表示顶点数（各页首次出现处有说明） |

## 5. 算法与复杂度

| 符号 | 含义 | 符号 | 含义 |
| :--- | :--- | :--- | :--- |
| $\Theta(f)$ | 紧渐进界 | $O(f)$、$\Omega(f)$ | 上界、下界 |
| $o(f)$、$\omega(f)$ | 严格低阶、严格高阶 | $T(n)$ | 时间复杂度 |
| $f(n)=O(g(n))$ | $f$ 不超过 $g$ 的常数倍 | $\operatorname{poly}(n)$ | 多项式时间 |
| $\mathrm{P}$、$\mathrm{NP}$ | 多项式时间可解、可验证 | $\le_p$ | 多项式归约 |
| $\mathrm{OPT}$ | 最优值 | $\rho$ | 近似比 |
| $\operatorname{lowbit}(x)$ | $x$ 的最低位 1 | $\operatorname{popcount}(x)$ | 二进制中 1 的个数 |

## 6. 计算机系统与网络

| 符号 | 含义 | 符号 | 含义 |
| :--- | :--- | :--- | :--- |
| $\mathrm{PC}$、$\mathrm{IR}$ | 程序计数器、指令寄存器 | $\mathrm{MAR}$、$\mathrm{MDR}$ | 地址、数据寄存器 |
| $\mathrm{PSW}$ | 程序状态字 | $\mathrm{TLB}$ | 快表 |
| $2^{n}$ | 地址空间大小 | $\mathrm{CPI}$ | 每条指令周期数 |
| $R(t)$ | 传输速率 | $d_{\text{proc}}$、$d_{\text{queue}}$ | 处理、排队时延 |
| $\mathrm{RTT}$ | 往返时间 | $\mathrm{MSS}$ | 最大报文段长度 |
| $\mathrm{cwnd}$、$\mathrm{rwnd}$ | 拥塞窗口、接收窗口 | $\mathrm{TCP}$、$\mathrm{UDP}$ | 传输层协议 |

## 7. 电路与量子物理

| 符号 | 含义 | 符号 | 含义 |
| :--- | :--- | :--- | :--- |
| $V_{BE}$、$V_{CE}$ | 三极管结电压 | $\beta$、$\alpha$ | 电流放大系数 |
| $g_m$ | 跨导 | $r_{be}$ | 输入电阻 |
| $A_u$、$A_i$ | 电压、电流增益 | $f_H$、$f_L$ | 上限、下限截止频率 |
| $\mathrm{GBW}$ | 增益带宽积 | $\mathrm{CMRR}$ | 共模抑制比 |
| $\psi(x,t)$ | 波函数 | $\hat{H}$ | 哈密顿算符 |
| $\hbar$ | 约化普朗克常数 | $\lvert n,l,m\rangle$ | 原子轨道量子态 |
| $\sigma_x,\sigma_y,\sigma_z$ | 泡利矩阵 | $\lvert 0\rangle,\lvert 1\rangle$ | 量子比特基态 |

## 8. 排版速查

??? note "本站的 LaTeX 写法约定（点击展开）"
    - 行内公式：`$E=mc^2$`；独立公式：`$$ ... $$`，单独成行且前后空行。
    - 多行对齐用 `$$\begin{aligned} a &= b \\ c &= d \end{aligned}$$`。
    - 不要用 `\[`、`\(` 定界符，也不要用 Unicode 上下标（如 x²）。
    - 中文放进 `\text{...}`，例如 `$d(v,u)\text{ 为偶数}$`。
    - 证明结束用 `$\square$`，不要用 `\blacksquare` 以外的符号。

## 相关页面

- [术语表（中英对照）](glossary.md)
- [教材索引与页码对照](sources.md)
- [阅读指南](../guide.md)

## 教材出处

本表综合全部 18 部教材的记号习惯整理；个别教材的特有记号会在对应页面首次出现处说明。
