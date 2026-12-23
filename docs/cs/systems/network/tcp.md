# TCP 与拥塞控制

TCP（传输控制协议，Transmission Control Protocol）是传输层面向连接、可靠、按序的字节流协议，Web、电子邮件、文件传输与远程登录都依赖它。本页先给出报文段首部与服务模型，再讲连接管理、流量控制、超时重传与拥塞控制（慢启动、加性增乘性减与快恢复），并交代拥塞控制公平性的条件。本页只讲 TCP 自身机制；可靠数据传输的一般原理（序号、确认、滑动窗口、回退 N 步与选择重传）见 [传输层与可靠数据传输](transport.md)，网际协议（IP，Internet Protocol）如何承载见 [网络层：数据平面](network-layer.md)。

!!! tip "前置与后续"
    前置：[传输层与可靠数据传输](transport.md)（累积确认、滑动窗口与序号空间）。后续：[网络层：数据平面](network-layer.md)（IP 如何承载报文段）、[网络安全](security.md) 与 [软件定义网络与 QUIC](sdn-quic.md)。相关：[应用层](application.md)（使用 TCP 的应用协议）。

## 1. TCP 的服务模型与报文段首部

TCP 位于传输层，在网络层的主机到主机交付之上提供进程到进程的交付：应用写入的字节流被切分成报文段，可靠、按序地交给对端。使用 TCP 前先要看清它向上提供什么，这由首部字段与连接状态共同支撑。

!!! abstract "定义 1.1（TCP 报文段与首部）"
    适用对象：两个端系统上的一对应用进程。TCP 把应用字节流切分成**报文段**（segment）；**首部**（header）长度以 32 位字为单位，最小 20 字节、最大 60 字节。

    - **源端口号**与**目的端口号**（各 16 位）：用于多路复用与多路分解；
    - **序号**（sequence number，32 位）：本报文段数据首字节在发送方字节流中的编号；
    - **确认号**（acknowledgment number，32 位）：期望从对端收到的下一个字节编号；
    - **首部长度**（4 位）：以 32 位字计，故首部为 20～60 字节；
    - **标志位**（各 1 位）：`ACK`（确认）、`SYN`（同步）、`FIN`（终止）、`RST`（复位）、`PSH`（推送）、`URG`（紧急），以及用于显式拥塞通知的 `ECE`、`CWR`；
    - **接收窗口**（receive window，16 位）：通告本方还能接收的字节数；
    - **检验和**（16 位）：覆盖首部、数据与含两端 IP 地址的**伪首部**（pseudo-header，只参与检验和计算而不随报文段发送）；
    - **选项**（可变长）：最大报文段长度（MSS，Maximum Segment Size）、窗口缩放、时间戳、选择确认（SACK，selective acknowledgment）。

    序号与确认号按**字节**计数，确认采用**累积确认**（cumulative acknowledgment）：确认号之前的字节已按序到达。`SYN` 与 `FIN` 各消耗一个序号，即使不携带数据；纯 `ACK` 不消耗序号。

    服务模型：
    - **面向连接**：通信前三次握手、通信结束后四次挥手；
    - **可靠、按序的字节流**：应用写入的顺序就是对端收到的顺序；
    - **全双工**：两个方向各自维护序号与窗口；
    - **流量控制与拥塞控制**：接收方限制发送方，发送方再根据丢包推断网络容量并自我限速。

TCP 把数据视为字节流而非独立报文，序号是“第几个字节”，因此重传可以改变报文段边界而不影响对方拼接。MSS 是单个报文段可携带的最大数据量，通常为链路最大传输单元（MTU，Maximum Transmission Unit）减去 IP 首部与 TCP 首部，以太网上约 1460 字节；SACK 让接收方报告乱序到达的字节区间，发送方据此只补缺口。序号与接收窗口字段分别只有 32 位与 16 位，故在高带宽时延积（bandwidth-delay product）链路上需用**窗口缩放**（window scaling）选项把接收窗口的解释左移若干位，否则最大通告窗口仅 64 KB。

## 2. 连接管理

连接管理要同步双方的初始序号，并在通信结束时分别关闭两个方向；连接状态只保存在两端系统中，中间路由器不维护连接信息。

!!! abstract "定义 2.1（TCP 连接与握手、挥手）"
    **TCP 连接**由四元组（源 IP、源端口、目的 IP、目的端口）唯一标识。**三次握手**（three-way handshake）交换并确认双方的初始序号（ISN，Initial Sequence Number）：

    1. 客户 → 服务器：`SYN=1, seq=x`；
    2. 服务器 → 客户：`SYN=1, ACK=1, seq=y, ack=x+1`；
    3. 客户 → 服务器：`ACK=1, seq=x+1, ack=y+1`。

    第 2、3 步中的 $x+1$ 与 $y+1$ 表明：`SYN` 消耗一个序号，故确认号是对方 ISN 加一。

    **四次挥手**（four-way teardown）分别关闭两个方向：
    1. 主动关闭方 → 对端：`FIN=1, seq=u`，此后它不再发送数据；
    2. 对端 → 主动关闭方：`ACK=1, ack=u+1`；
    3. 对端把剩余数据发完后 → 主动关闭方：`FIN=1, seq=v`；
    4. 主动关闭方 → 对端：`ACK=1, ack=v+1`，进入 `TIME_WAIT` 等待 $2\,\mathrm{MSL}$（最长报文段寿命，Maximum Segment Lifetime）。

    其他情形：收到不属于任何连接的报文段时回 `RST`；发出 `FIN` 后仍可接收数据，即半关闭；双方同时打开或同时关闭时状态机沿对称路径收敛；`SYN` 或 `SYN+ACK` 丢失时按指数退避重传。

    状态按阶段分为：`LISTEN`、`SYN_SENT`、`SYN_RCVD`（等待连接与握手）；`ESTABLISHED`（数据传输）；`FIN_WAIT_1`、`FIN_WAIT_2`、`CLOSE_WAIT`、`LAST_ACK`（主动或被动关闭）；`TIME_WAIT`、`CLOSED`（等待旧报文段消亡与连接结束）。

`TIME_WAIT` 的两个作用：若最后一个 `ACK` 丢失，主动关闭方能响应对端重发的 `FIN`；同时让本连接旧报文段在网络中消亡，避免干扰复用同一四元组的新连接。

!!! abstract "定理 2.2（三次握手的必要性）"
    若握手只含前两次（服务器收到 `SYN` 即进入 `ESTABLISHED`），则滞留的旧 `SYN` 副本可使服务器单方面建立客户并不使用的**半开连接**（half-open connection，只有一端认为连接已建立）并分配资源；完整的三次握手则要等到客户确认后才把连接视为已建立。

??? note "证明"
    **要证**：两次握手不能排除滞留旧 `SYN` 造成的半开连接，三次握手可以排除。

    **已知**：某客户曾发送一个 `SYN`，它因网络原因滞留很久；客户超时重传并完成、关闭正常连接后，旧 `SYN` 才到达服务器。

    **两次握手**：服务器收到旧 `SYN` 即分配缓存、进入 `ESTABLISHED` 并回 `SYN+ACK`；客户从未发起这次连接，不会回第三个报文，服务器保留这条半开连接。伪造大量源地址发送 `SYN` 可耗尽这类资源，即 SYN 泛洪（SYN flood）。

    **三次握手**：服务器只有收到匹配的 `ACK` 才建立连接；旧 `SYN` 触发的 `SYN+ACK` 会被仍存活的客户以 `RST` 拒绝，或在超时后被释放；伪造源地址则等不到第三个报文。

    **结论**：三次握手排除旧 `SYN` 造成的半开连接，两次握手不能。$\square$

第三次握手不是冗余：服务器在收到 `ACK` 前只处于半开状态，收到确认后才把半开连接转为已建立连接。它不能阻止大量伪造 `SYN` 在握手完成前占用半开连接资源，但能保证只有完成握手的对端才占用完整连接资源；代价是多一次往返。

## 3. 流量控制

接收方缓存有限，发送方不能仅凭自身能力无限注入数据；流量控制让接收方用通告窗口直接约束发送方，而无需改变网络中的任何状态。

!!! abstract "定义 3.1（接收窗口与发送方限制）"
    **流量控制**（flow control）：接收方在报文段首部的**接收窗口**字段（rwnd）中通告还能接收的字节数。设 $\mathrm{LastByteSent}$ 与 $\mathrm{LastByteAcked}$ 分别为已发送与已确认的最大字节序号，则发送方须保证在途未确认字节满足

    $$\mathrm{LastByteSent}-\mathrm{LastByteAcked}\le\mathrm{rwnd}.$$

    rwnd 降为 $0$ 时，发送方启动**持续定时器**（persist timer），周期性发送零窗口探测；接收方窗口重新打开后，发送方恢复发送。这样双方不会互相等待而死锁。

流量控制只约束发送方不超过接收方当前通告的窗口；接收方可在每个报文段中调整 rwnd，发送方以最新值为准。rwnd 为零并不关闭连接，但发送方必须持续探测。

## 4. 超时重传与 RTT 估计

确认可能丢失，数据也可能丢失；发送方用重传定时器把“等不到确认”变成可判定的超时。往返时延（RTT，round-trip time）会随路径与排队变化，定时长度必须跟随它，否则会把只是变慢误判为丢包。

!!! abstract "定义 4.1（重传定时器）"
    TCP 的**重传定时器**（retransmission timer）为最早未确认的字节（或其所在报文段）计时，超时则重传；收到新的累积 ACK 后，重启到新的最早未确认字节。TCP 不逐报文段保留定时器，故连续丢包时只能逐个重传，恢复较慢；另有可选的**保活定时器**（keepalive timer）在空闲过久时探测对端是否仍存活。

!!! abstract "定理 4.2（超时重传时间的估计）"
    设 $\mathrm{SampleRTT}$ 为一次测得的 RTT 样本，$\alpha=0.125$、$\beta=0.25$，发送方维护平滑值 $\mathrm{EstimatedRTT}$ 与偏差 $\mathrm{DevRTT}$。则 TCP 按

    $$\mathrm{EstimatedRTT}\leftarrow(1-\alpha)\,\mathrm{EstimatedRTT}+\alpha\,\mathrm{SampleRTT},$$

    $$\mathrm{DevRTT}\leftarrow(1-\beta)\,\mathrm{DevRTT}+\beta\,\lvert\mathrm{SampleRTT}-\mathrm{EstimatedRTT}\rvert,$$

    $$\mathrm{TimeoutInterval}=\mathrm{EstimatedRTT}+4\,\mathrm{DevRTT}$$

    更新状态，并取 $\mathrm{TimeoutInterval}$ 作为重传定时器的长度。

??? note "推导"
    **目标**：说明三式分别估计什么，以及超时时间为何在 RTT 均值上加 $4$ 倍偏差。

    **第一式**是 $\mathrm{SampleRTT}$ 的指数加权移动平均：$\alpha=0.125$ 使新样本权重较小、估计平滑，又能跟踪 RTT 的长期漂移；展开后旧样本按 $(1-\alpha)^k$ 衰减，实现只需保存一个变量。
    **第二式**对绝对偏差做同样的平滑，刻画 RTT 的典型波动；只有均值不够，因为“比平均慢多少才算丢包”取决于波动幅度。
    **第三式**取均值加 $4$ 倍偏差：波动小时阈值贴近 RTT，丢包能及早发现；波动大时阈值自动放宽，避免把“只是慢了”误判为丢包。故阈值随均值与波动自适应，而非固定常数。

    **结论**：按上述三式更新 RTT 估计并设置超时，其中 $\mathrm{TimeoutInterval}=\mathrm{EstimatedRTT}+4\,\mathrm{DevRTT}$。$\square$

$\alpha$、$\beta$ 是工程选择而非定理的推论：越小估计越平滑但跟踪越慢。超时过短会造成不必要的重传（伪重传），过长则恢复迟缓；连续超时后按指数退避（每次加倍）进一步放宽阈值。

## 5. 拥塞控制

即使接收方缓存充足，网络中的路由器缓存仍可能溢出；流量控制面向接收方，拥塞控制面向网络。TCP 把丢包当作拥塞信号，用拥塞窗口限制注入网络的速率。

!!! abstract "定义 5.1（拥塞窗口与加性增乘性减）"
    **拥塞控制**（congestion control）限制发送方向网络注入流量的速率。TCP 维护**拥塞窗口**（cwnd）与**慢启动阈值**（ssthresh），使发送速率约为 $\mathrm{cwnd}/\mathrm{RTT}$；与流量控制合起来，在途未确认字节数不超过 $\min\{\mathrm{cwnd},\mathrm{rwnd}\}$。接收方对乱序到达的报文段重复确认最后一个按序字节，这样的确认称为**重复 ACK**（duplicate ACK）。

    - **慢启动**（slow start）：cwnd 从 $1$ MSS 开始，每收到一个 ACK 加 $1$ MSS，每 RTT 翻倍；达到 ssthresh 后转入拥塞避免；
    - **拥塞避免**（congestion avoidance）：每 RTT 只加 $1$ MSS（每收到一个 ACK 加 $\mathrm{MSS}^2/\mathrm{cwnd}$），线性增长；
    - **超时**：$\mathrm{ssthresh}\leftarrow\lfloor\mathrm{cwnd}/2\rfloor$，$\mathrm{cwnd}\leftarrow1$ MSS，重新慢启动；
    - **快重传与快恢复**（fast retransmit / fast recovery）：收到 $3$ 个重复 ACK 时立即重传丢失的报文段；$\mathrm{ssthresh}\leftarrow\lfloor\mathrm{cwnd}/2\rfloor$，$\mathrm{cwnd}\leftarrow\mathrm{ssthresh}+3$ MSS；收到新的 ACK 后把 cwnd 降到 ssthresh 并转入拥塞避免。

以上增窗与减窗合称 AIMD（加性增、乘性减，Additive Increase, Multiplicative Decrease）：增时每 RTT 只加 $1$ MSS，减时一次减半。按“由谁判断拥塞”分三类：

- **端到端**：网络不提供显式反馈，TCP 凭超时与重复 ACK 推断拥塞；
- **网络辅助**：路由器用 IP 首部的 ECN（显式拥塞通知，Explicit Congestion Notification）位显式标记拥塞；
- **基于速率**：直接调节发送速率而不是按窗口增减。

收到 $3$ 个重复 ACK 而非 $1$ 个才重传，是因为轻微乱序也会产生少量重复 ACK；$3$ 个暗示其后至少有三个报文段到达，缺口大概率是真丢失。丢包只是拥塞的**推断**而非网络事实：路由器缓存溢出会丢包，无线链路的比特差错也会丢包，TCP 无法区分；把后者当拥塞会不必要地降速。ECN 用显式标记减少这种误判。

!!! abstract "定理 5.2（AIMD 的公平性）"
    设 $K$ 条 TCP 连接共享一条速率为 $R$ 的瓶颈链路，各连接的 RTT 与 MSS 相同、同处拥塞避免阶段且同步经历加性增与乘性减。则各连接的长期平均吞吐量趋于相等，均为 $R/K$。

??? note "证明"
    **要证**：在上述假设下，$K$ 条连接的长期平均吞吐量均趋于 $R/K$。

    先看两条连接，记速率为 $x_1,x_2$，差 $d=\lvert x_1-x_2\rvert$、和 $s=x_1+x_2$，瓶颈在 $s$ 达到 $R$ 时产生丢包。加性增阶段两连接每 RTT 各加相同的量，故 $d$ 不变；乘性减阶段两者同时减半，故 $d$ 减半而 $s$ 减半。随后加性增再把 $s$ 推回 $R$，进入下一轮。每轮之后 $d$ 至多为原来的一半，反复后 $d\to0$；瓶颈使 $s$ 的长期平均为 $R$，故 $x_1,x_2\to R/2$。对 $K$ 条连接任取一对重复上述论证得 $x_i\to x_j$，再由 $\sum_{k=1}^{K}x_k$ 的长期平均为 $R$ 得每条趋于 $R/K$。$\square$

公平性不是协议保证，它依赖 RTT 相同、同步、同处拥塞避免阶段等假设；实际网络中：

- **RTT 不同**：RTT 小的连接单位时间内增窗次数更多，会抢到更大份额；
- **不降速的流量**：用户数据报协议（UDP，User Datagram Protocol）流量不做拥塞控制，会挤占 TCP 的带宽；
- **多条连接**：应用可开多条并行 TCP 连接，把一条逻辑流伪装成多条。

ECN 与基于速率的拥塞控制正是针对这些局限的改进。

## 例题

!!! example "例 6.1（拥塞窗口的演化与发送速率）"
    某 TCP 连接初始 $\mathrm{cwnd}=1$ MSS、$\mathrm{ssthresh}=8$ MSS，MSS $=1460$ 字节，RTT $=100$ ms，忽略 ACK 的延迟。写出第 $1$ 至第 $8$ 个 RTT 结束时 cwnd（单位 MSS）的值；若第 $8$ 个 RTT 内发生超时，求新的 ssthresh 与 cwnd，并求第 $5$ 个 RTT 结束时的平均发送速率（Mbps）。

??? note "解答"
    先统一单位：$1$ MSS $=1460$ B $=11680$ bit，RTT $=0.1$ s。

    第 $1\sim3$ 个 RTT 慢启动翻倍：$1\to2\to4\to8$；达到 ssthresh $=8$ 后转入拥塞避免，第 $4\sim7$ 个 RTT 依次为 $9,10,11,12$。第 $8$ 个 RTT 内 cwnd $=12$ MSS 时超时，结束时已回到慢启动初值 $1$ MSS。

    超时后：$\mathrm{ssthresh}=\lfloor12/2\rfloor=6$ MSS，$\mathrm{cwnd}=1$ MSS；重新慢启动 $1\to2\to4$，到 $6$ 后转回拥塞避免，此后为 $7,8,9,\dots$。

    第 $5$ 个 RTT 结束时 cwnd $=10$ MSS，平均发送速率为

    $$\frac{10\times1460\times8\ \text{bit}}{0.1\ \text{s}}=1.168\ \text{Mbps}.$$

    若第 $8$ 个 RTT 内是三个重复 ACK 而非超时，则 $\mathrm{ssthresh}=6$、$\mathrm{cwnd}=9$ MSS，收到新 ACK 后降到 $6$ MSS 并进入拥塞避免，不必回到 $1$ MSS。$\square$

!!! example "例 6.2（乱序与三个重复 ACK）"
    主机 A 的起始序号为 $1000$，每个报文段携带 $500$ 字节，依次发送 1–5 号报文段。2 号报文段在网络中延迟，3、4、5 号先到达，之后 2 号到达。写出 B 每次收到报文段后回的确认号，并说明 A 何时触发快重传、2 号到达后的确认号。

??? note "解答"
    1 号覆盖 $1000\sim1499$，B 收到后回确认号 $1500$；2 号延迟。

    3、4、5 号依次到达，但 $1500\sim1999$ 仍未到，B 使用累积确认，每次只确认到缺口之前，分别回重复确认号 $1500$，共三个重复 ACK。

    A 收到第三个重复 ACK 时触发快重传，只重传 2 号报文段；2 号到达后 B 缓冲中 $1500\sim3499$ 连续，回确认号 $3500$。可见三个重复 ACK 既让 A 区分真正丢失与单个乱序，又保证只重传一个报文段。$\square$

## 习题

1. 某连接当前 $\mathrm{EstimatedRTT}=80$ ms、$\mathrm{DevRTT}=5$ ms，收到 $\mathrm{SampleRTT}=100$ ms 的样本。求更新后的 $\mathrm{EstimatedRTT}$、$\mathrm{DevRTT}$ 与 $\mathrm{TimeoutInterval}$。
2. 说明流量控制与拥塞控制的区别：它们各自防止谁被压垮、由谁决定、在报文段首部中有无对应字段或机制。

??? note "习题答案"
    **1.** $\mathrm{EstimatedRTT}=0.875\times80+0.125\times100=82.5$ ms；$\mathrm{DevRTT}=0.75\times5+0.25\times\lvert100-82.5\rvert=8.125$ ms；$\mathrm{TimeoutInterval}=82.5+4\times8.125=115$ ms。
    **2.** 流量控制防止发送方压垮**接收方**缓存，由接收方通过首部 rwnd 字段通告，发送方把在途数据限制在 rwnd 以内；拥塞控制防止发送方压垮**网络**，由发送方根据超时与重复 ACK 推断并调整 cwnd，TCP 首部没有专门的拥塞窗口字段。

## 相关页面
- 先修：[传输层与可靠数据传输](transport.md)（累积确认、滑动窗口与序号空间）、[因特网与分层体系](layers.md)（时延、封装与分层）
- 后续：[网络层：数据平面](network-layer.md)（IP 如何承载报文段）、[网络安全](security.md)（SYN 泛洪与传输层安全）、[软件定义网络与 QUIC](sdn-quic.md)（另一种传输层实现与拥塞控制）
- 相邻：[应用层](application.md)、[链路层与局域网](link.md)
- 索引：[计算机网络](index.md)；背景：[单源最短路径](../../algo/graph/sssp.md)
