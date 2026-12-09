# 术语表（中英对照）

按学科分组，每条给出中文名、英文原文与一句话解释。首次阅读某页时遇到陌生术语，可回到这里速查。

!!! tip "前置与后续"
    本页是纯查表页，无前置知识。后续：各术语的严格定义与证明见对应知识页面，记号的写法见[符号表](notation.md)，读哪些页面见[学习路线图](roadmap.md)。

## 1. 数学与数值计算

| 中文 | 英文 | 一句话解释 |
| :--- | :--- | :--- |
| 范数 | norm | 衡量向量或矩阵“大小”的函数，满足正定、齐次、三角不等式 |
| 条件数 | condition number | 输入扰动被放大的倍数，衡量问题病态程度 |
| 谱半径 | spectral radius | 矩阵特征值模的最大值 |
| 奇异值分解 | singular value decomposition (SVD) | 任意矩阵分解为 $U\Sigma V^{\mathsf T}$ |
| 最小二乘 | least squares | 使残差平方和最小的近似解 |
| 正交化 | orthogonalization | 把一组向量化为两两正交的过程 |
| 幂法 | power iteration | 反复乘矩阵求主特征值的方法 |
| 插值 | interpolation | 构造经过给定数据点的函数 |
| 差商 | divided difference | Newton 插值公式中的系数 |
| 样条 | spline | 分段低次多项式组成的平滑函数 |
| 数值积分 | numerical quadrature | 用有限个函数值的加权和近似积分 |
| 截断误差 | truncation error | 用有限过程近似无限过程产生的误差 |
| 舍入误差 | round-off error | 浮点运算舍入产生的误差 |
| 收敛阶 | order of convergence | 误差随步长下降的速度 |
| 刚性方程 | stiff equation | 含快慢悬殊时间尺度的微分方程 |
| 共轭梯度法 | conjugate gradient method | 求解对称正定线性方程组的 Krylov 方法 |

## 2. 概率与随机过程

| 中文 | 英文 | 一句话解释 |
| :--- | :--- | :--- |
| 随机过程 | stochastic process | 一族依赖时间（或参数）的随机变量 |
| 独立增量 | independent increments | 不相交时间区间上的增量相互独立 |
| 泊松过程 | Poisson process | 计数增量服从泊松分布的独立增量过程 |
| 马尔可夫链 | Markov chain | 给定现在、未来与过去条件独立的离散状态过程 |
| 转移概率 | transition probability | 从状态 $i$ 一步到 $j$ 的概率 |
| 平稳分布 | stationary distribution | 经转移矩阵作用保持不变的分布 |
| 生灭过程 | birth–death process | 状态只能加一或减一的连续时间马氏链 |
| 宽平稳 | wide-sense stationary | 均值常数、自相关只依赖时间差 |
| 功率谱密度 | power spectral density | 自相关函数的 Fourier 变换 |
| 布朗运动 | Brownian motion | 连续轨道的独立增量高斯过程 |
| 鞅 | martingale | 给定历史后下一时刻条件期望等于当前值 |
| 停时 | stopping time | 是否发生只由已发生信息决定的随机时刻 |
| 可选抽样定理 | optional sampling theorem | 鞅在停时处的期望保持性质 |

## 3. 图论

| 中文 | 英文 | 一句话解释 |
| :--- | :--- | :--- |
| 顶点 / 边 | vertex / edge | 图的两个基本成分 |
| 度 | degree | 与顶点关联的边数 |
| 子图 | subgraph | 顶点集与边集都取子集得到的图 |
| 同构 | isomorphism | 保持邻接关系的双射 |
| 连通分量 | connected component | 极大连通子图 |
| 树 | tree | 连通无圈图 |
| 生成树 | spanning tree | 包含全部顶点的树形子图 |
| 割点 | cut vertex | 删去后连通分量增加的顶点 |
| 块 | block | 极大的 2-连通子图 |
| 平面图 | planar graph | 可画在平面上且边不交叉的图 |
| 对偶图 | dual graph | 面与边互换得到的图 |
| 匹配 | matching | 两两不共端点的边集 |
| 完美匹配 | perfect matching | 覆盖全部顶点的匹配 |
| 欧拉回路 | Eulerian circuit | 经过每条边恰好一次的闭迹 |
| 哈密顿圈 | Hamiltonian cycle | 经过每个顶点恰好一次的圈 |
| 着色 | coloring | 给顶点分配颜色使相邻异色 |
| 色数 | chromatic number | 所需最少颜色数 |
| 竞赛图 | tournament | 完全图的定向 |
| 网络流 | network flow | 带容量约束的流量分配 |
| 最小割 | minimum cut | 容量最小的割集 |
| 拉普拉斯矩阵 | Laplacian matrix | $L=D-A$，刻画图的谱性质 |

## 4. 算法与数据结构

| 中文 | 英文 | 一句话解释 |
| :--- | :--- | :--- |
| 渐进记号 | asymptotic notation | 描述增长率阶的记号体系 |
| 循环不变式 | loop invariant | 循环每轮开始都成立的性质，用于正确性证明 |
| 主定理 | master theorem | 解分治递归式的通用公式 |
| 摊还分析 | amortized analysis | 把偶发高代价平均到每次操作 |
| 分治 | divide and conquer | 分解—求解—合并的范式 |
| 动态规划 | dynamic programming | 用子问题最优解构造全局最优解 |
| 贪心算法 | greedy algorithm | 每步取局部最优并证明全局最优 |
| 散列表 | hash table | 用散列函数实现平均 $O(1)$ 查找 |
| 开放寻址 | open addressing | 冲突时按探测序列寻找空槽 |
| 红黑树 | red–black tree | 带颜色约束的平衡二叉搜索树 |
| B 树 | B-tree | 面向磁盘的多路平衡搜索树 |
| 并查集 | disjoint set union | 维护不相交集合合并与查询的结构 |
| 斐波那契堆 | Fibonacci heap | 支持摊还 $O(1)$ 插入与合并的堆 |
| 最小生成树 | minimum spanning tree | 连接所有顶点且总权最小的树 |
| 单源最短路 | single-source shortest path | 一个源点到所有点的最短路 |
| 最大流 | maximum flow | 从源到汇的最大可行流量 |
| NP 完全 | NP-complete | NP 中最难的一类判定问题 |
| 近似比 | approximation ratio | 近似解与最优解的比值上界 |
| 字符串匹配 | string matching | 在主串中定位模式串 |
| 凸包 | convex hull | 包含点集的最小凸多边形 |

## 5. 计算机系统、OS 与网络

| 中文 | 英文 | 一句话解释 |
| :--- | :--- | :--- |
| 补码 | two's complement | 用取反加一表示负数的方法 |
| 浮点数 | floating-point number | 符号、阶码、尾数表示的实数近似 |
| 指令集 | instruction set architecture (ISA) | 机器指令的格式与语义规范 |
| 汇编语言 | assembly language | 指令的符号化表示 |
| 栈帧 | stack frame | 函数调用时在栈上分配的活动记录 |
| 中断 | interrupt | 设备或异常打断 CPU 执行的事件 |
| 进程 | process | 程序的一次执行实例 |
| 线程 | thread | 进程内可独立调度的执行单元 |
| 上下文切换 | context switch | 保存并恢复执行现场以切换进程 |
| 临界区 | critical section | 访问共享资源且需互斥的代码段 |
| 信号量 | semaphore | 用于同步的整型计数器 |
| 死锁 | deadlock | 一组进程互相等待永不释放的资源 |
| 银行家算法 | banker's algorithm | 通过安全性检查避免死锁 |
| 虚拟内存 | virtual memory | 用页表把逻辑地址映射到物理帧 |
| 缺页 | page fault | 访问的页不在内存而触发异常 |
| 抖动 | thrashing | 频繁换页导致系统效率骤降 |
| 文件系统 | file system | 管理文件与目录的存储抽象 |
| inode | index node | 记录文件元数据与数据块指针的结构 |
| 磁盘调度 | disk scheduling | 决定磁盘请求服务顺序的算法 |
| 分层 | layering | 网络功能按层次组织 |
| 封装 | encapsulation | 上层数据加本层首部 |
| 多路复用 | multiplexing | 多个应用共享一条传输连接 |
| 拥塞控制 | congestion control | 防止过多数据注入网络 |
| 慢启动 | slow start | 拥塞窗口指数增长的初始阶段 |
| 路由选择 | routing | 决定分组转发路径的算法 |
| 链路状态 | link state | 每台路由器掌握全网拓扑的路由算法 |
| 距离向量 | distance vector | 基于邻居交换的距离型路由算法 |

## 6. 电路与量子物理

| 中文 | 英文 | 一句话解释 |
| :--- | :--- | :--- |
| 逻辑门 | logic gate | 实现基本布尔运算的电路元件 |
| 卡诺图 | Karnaugh map | 图形化化简逻辑函数的方法 |
| 组合逻辑 | combinational logic | 输出只取决于当前输入的逻辑电路 |
| 时序逻辑 | sequential logic | 输出依赖当前输入与历史状态的电路 |
| 触发器 | flip-flop | 边沿触发的双稳态存储单元 |
| 建立时间 | setup time | 时钟沿前数据必须稳定的时长 |
| 竞争冒险 | hazard | 信号延迟导致的瞬时错误输出 |
| 数模转换 | DAC | 数字量转模拟量 |
| 模数转换 | ADC | 模拟量转数字量 |
| PN 结 | PN junction | 半导体两种掺杂区界面的势垒 |
| 二极管 | diode | 单向导电的两端器件 |
| 三极管 | bipolar junction transistor (BJT) | 电流控制电流的放大器件 |
| 场效应管 | MOSFET | 电压控制电流的器件 |
| 静态工作点 | quiescent point | 放大电路直流工作状态 |
| 小信号模型 | small-signal model | 在工作点附近线性化的等效电路 |
| 反馈 | feedback | 输出回送到输入端 |
| 运算放大器 | operational amplifier | 高增益差分输入放大器件 |
| 波粒二象性 | wave–particle duality | 微观粒子同时具有波动与粒子性 |
| 波函数 | wave function | 描述量子态的概率幅函数 |
| 不确定关系 | uncertainty principle | 共轭物理量不能同时精确确定 |
| 本征态 | eigenstate | 某物理量取确定值的量子态 |
| 自旋 | spin | 粒子的内禀角动量 |
| 泡利原理 | Pauli exclusion principle | 两个费米子不能占据同一量子态 |
| 量子纠缠 | quantum entanglement | 多粒子态不可分解为个体态之积 |

## 易混概念

??? note "几组容易混淆的术语（点击展开）"
    - **范数 vs 度量**：范数定义在向量空间上，度量定义在任意集合上；范数诱导度量，反之不然。
    - **平稳过程 vs 平稳分布**：前者是随机过程的统计性质不随时间平移改变，后者是马尔可夫链的分布不动点。
    - **连通度 vs 边连通度**：前者最少删几个顶点使图不连通，后者最少删几条边。
    - **死锁 vs 饥饿**：死锁是循环等待、永久阻塞；饥饿是长期得不到调度但系统仍在推进。
    - **进程 vs 线程**：进程有独立地址空间，线程共享所属进程的地址空间。
    - **拥塞控制 vs 流量控制**：前者防止网络过载，后者防止接收方缓冲区溢出。

## 相关页面

- [符号表](notation.md)
- [教材索引与页码对照](sources.md)
- [学习路线图](roadmap.md)

## 教材出处

术语选取自本站收录的 18 部教材；英文译名以各书术语表与通行译法为准，个别教材用词不同处在对应页面注明。
