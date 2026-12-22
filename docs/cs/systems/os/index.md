# 操作系统

本区共 20 个知识点页面，按认知顺序排列。

## 阅读顺序

前八页是系统与并发主线（导论 → 计算机系统 → 结构 → 进程 → 调度 → 多处理器与实时调度 → 同步 → 死锁），其后八页是存储与安全主线（内存 → 虚拟内存 → 文件系统 → 文件管理 → I/O 系统与大容量存储 → I/O 管理与磁盘调度 → 保护 → 安全加固），并以 Linux 与 Windows 实例收束。另有三页设备与虚拟化支线：移动与嵌入式、非易失内存、虚拟化与云。

[操作系统导论与体系结构](intro.md) → [计算机系统概述](computer-system.md) → [操作系统结构与服务](structure.md) → [进程与线程](process.md) → [进程调度](scheduling.md) → [多处理器与实时调度](multiprocessor-realtime.md) → [同步与互斥](sync.md) → [死锁](deadlock.md) → [内存管理策略](memory.md) → [虚拟内存](virtual-memory.md) → [文件系统](filesystem.md) → [文件管理：组织、访问与共享](file-management.md) → [I/O 系统与大容量存储](io-storage.md) → [I/O 管理与磁盘调度](io-disk.md) → [保护与安全](protection.md) → [操作系统安全与加固](security-hardening.md) → [Linux 与 Windows 实例及演化](case-studies.md)

设备与虚拟化支线（主线之后按需阅读）：[移动与嵌入式操作系统](mobile-embedded.md) → [非易失内存与大容量存储](nvm-storage.md) → [虚拟化与云](virtualization-cloud.md)

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [操作系统导论与体系结构](intro.md) | 操作系统的功能与定义；计算机系统组成与存储层次概览；单处理机/多处理机/集群；双模式执行与定时器；内核数据结构 |
| [计算机系统概述](computer-system.md) | 计算机系统组成与存储层次；中断处理与优先级；缓存设计与局部性；两级存储平均访问时间与存取效率；SMP、多核与 NUMA |
| [操作系统结构与服务](structure.md) | 系统服务与系统调用；命令解释程序与 GUI；内核结构（单体、微内核、模块化、分层）；虚拟机与容器速览（深入见虚拟化与云） |
| [进程与线程](process.md) | PCB 与进程状态；上下文切换；进程创建与终止；进程间通信（共享内存、消息传递、管道）；线程模型与多线程编程 |
| [进程调度](scheduling.md) | 调度准则；FCFS、SJF、优先级、RR、多级队列；实时调度基础；多处理器与负载平衡基础（深入见多处理器与实时调度） |
| [多处理器与实时调度](multiprocessor-realtime.md) | 处理器粒度与线程调度；负载分配、组调度与专用处理器分配；多核缓存共享与亲和性；实时系统五要求、限期调度、RMS 与优先级反转；Linux/UNIX/FreeBSD/Windows 调度 |
| [同步与互斥](sync.md) | 临界区问题；Peterson 算法；硬件同步；信号量与管程；经典同步问题；死锁与饥饿的区别 |
| [死锁](deadlock.md) | 死锁的四个必要条件；资源分配图；预防、避免（银行家算法）、检测与恢复 |
| [内存管理策略](memory.md) | 地址绑定与逻辑/物理地址；连续分配与分页；页表与 TLB；分段；交换 |
| [虚拟内存](virtual-memory.md) | 请求调页；缺页处理；页面置换算法（FIFO/LRU/Clock）；帧分配与工作集；抖动与 thrashing |
| [文件系统](filesystem.md) | 操作系统层：文件与目录结构；访问方法与保护；分配方法（连续/链接/索引）；空闲空间管理；日志与一致性 |
| [文件管理：组织、访问与共享](file-management.md) | 记录层：文件、记录与文件管理系统；五种文件组织与 B 树；目录、命名与共享；访问权限与同时访问；记录组块 |
| [I/O 系统与大容量存储](io-storage.md) | I/O 硬件与驱动程序；中断与 DMA；内核 I/O 子系统与假脱机；磁盘几何与调度概览；RAID 与缓存模型 |
| [I/O 管理与磁盘调度](io-disk.md) | I/O 功能演进与软件层次；I/O 通道；单缓冲/双缓冲与加速上限；磁盘调度（含 N 步 SCAN、FSCAN）；RAID 0-6 与奇偶校验增量更新；磁盘缓存与 UNIX/Linux/Windows 实现 |
| [保护与安全](protection.md) | 保护模型与安全原理：访问矩阵与能力；认证与授权；加密与完整性；缓冲区溢出、恶意软件与防御 |
| [操作系统安全与加固](security-hardening.md) | 操作系统实现：入侵者、恶意软件与 IDS；DAC/MAC/RBAC/ABAC；UNIX 权限位与扩展 ACL；Windows 访问令牌与安全描述符；操作系统加固与安全维护 |
| [Linux 与 Windows 实例及演化](case-studies.md) | Linux 内核结构与进程/内存/文件管理；Windows 体系结构；影响深远的操作系统 |
| [移动与嵌入式操作系统](mobile-embedded.md) | 移动约束；Darwin（Mach+BSD）、ART AOT、binder、HAL、Bionic；无交换下的进程重要性回收与内存压缩；电源崩溃与唤醒锁；嵌入式实时调度与优先级反转（0~99/100~139 两档） |
| [非易失内存与大容量存储](nvm-storage.md) | NVM 器件谱系；NAND 页/块与写前擦除；FTL、垃圾回收、磨损均衡、过度供应 20%；写放大 $W=1/(1-U)\le1/p$；掉电保护边界；日志提交点、fsck、写时复制快照；TRIM 与写悬崖 |
| [虚拟化与云](virtualization-cloud.md) | 陷阱与模拟、二进制翻译；VT-x/EPT 等硬件辅助；VMM 类型 0/1/2；双级 CPU 调度与过度承诺；气球与页共享；实时迁移预拷贝；容器与虚拟机对比；SaaS/PaaS/IaaS |
