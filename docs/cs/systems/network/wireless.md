# 无线与移动网络

无线与移动网络同时打破了有线网络的两个默认假设：链路可靠、地址不变。信号在空中会衰减、受到干扰并产生多径反射，设备移动后接入点与 IP（网际协议，Internet Protocol）地址也可能改变。本页讨论无线链路特征、802.11 无线局域网、蜂窝网（4G/5G）、移动性管理与切换，以及这些特征如何反过来影响传输控制协议（TCP，Transmission Control Protocol）等上层协议；802.11 的介质访问控制时序与帧结构见[介质访问控制：信道分配、多址接入与交换](mac-sublayer.md)，码分多址的物理层实现见[物理层：信号、介质与交换](physical-layer.md)。

!!! tip "前置与后续"
    前置：[链路层与局域网](link.md) 中的多路访问与链路层地址、[网络层：数据平面](network-layer.md) 中的 IP 编址与 DHCP（动态主机配置协议，Dynamic Host Configuration Protocol）。后续：[网络安全](security.md) 中的无线链路安全与 WPA（Wi-Fi 保护访问，Wi-Fi Protected Access）、[多媒体网络](multimedia.md) 中的移动环境实时应用。

    相关/背景：[介质访问控制：信道分配、多址接入与交换](mac-sublayer.md) 中的 802.11 介质访问控制时序与帧结构、[物理层：信号、介质与交换](physical-layer.md) 中的码分复用与扩频。

## 1. 无线链路与网络特征

!!! abstract "定义 1.1（无线网络的要素）"
    无线网络由四类要素构成：

    - **无线主机**（wireless host）：运行应用的移动设备；
    - **无线链路**（wireless link）：把主机接入网络，如 802.11、蜂窝无线链路或蓝牙；
    - **基站**（base station）：为与之关联的主机收发数据，如接入点（AP，Access Point）或蜂窝基站；
    - **网络基础设施**（network infrastructure）：基站之后的有线网络。

    主机通过基站接入基础设施的称为**基础设施模式**（infrastructure mode）；没有基站、主机之间直接通信的称为 **ad hoc 模式**。

无线链路有三条与有线截然不同的性质：

- **衰减**（path loss）：信号强度随距离平方乃至更高次幂下降；
- **干扰**（interference）：同一频段上的其他信号叠加进来；
- **多径传播**（multipath propagation）：反射信号以不同时延到达，使接收波形失真。

三者共同作用的结果是**信噪比**（SNR，signal-to-noise ratio）随距离与时间剧烈波动，**比特错误率**（BER，bit error rate）远高于有线链路。

信噪比与速率是一对矛盾：SNR 越高，越可以用高阶调制一次携带更多比特；SNR 越低，只能退回到低速、鲁棒的调制方式。因此无线网卡普遍实现**速率自适应**（rate adaptation），根据测得的 SNR 动态切换调制与编码方案。常见无线链路按覆盖范围与速率排列：

- **802.11 WiFi**：室内几十米，速率几十到几百 Mb/s，工作在无需执照的频段；
- **4G/5G 蜂窝**：小区半径数百米到数公里，速率从几 Mb/s 到 Gb/s，需运营商执照；
- **蓝牙**：十米量级，速率几 Mb/s，采用主从结构的微微网（介质访问控制细节见[介质访问控制：信道分配、多址接入与交换](mac-sublayer.md)）；
- **卫星链路**：覆盖全球，但单程时延达数百毫秒，适合广播与偏远地区接入。

无线信道同样是共享介质；蜂窝网使用 **CDMA**（码分多址，Code-Division Multiple Access）这一信道划分方式：它既不按时间也不按频率分割，而是给每个发送者分配彼此正交的码片序列。码分复用与扩频的物理层背景见[物理层：信号、介质与交换](physical-layer.md)。

!!! abstract "定理 1.2（CDMA 的正交解码）"
    设发送者集合为 $S$，发送者 $s\in S$ 的码片序列为 $\mathbf{c}_s=(c_{s,1},\dots,c_{s,m})$，其中 $c_{s,i}\in\{-1,+1\}$，且不同发送者的序列两两正交：$\mathbf{c}_s\cdot\mathbf{c}_{s'}=0$（$s\neq s'$）。记 $b_s=+1$ 表示 $s$ 发送比特 $1$，$b_s=-1$ 表示发送比特 $0$，$b_s=0$ 表示静默，则信道上的叠加向量为 $\mathbf{P}=\sum_{s\in S}b_s\mathbf{c}_s$。接收方对目标发送者 $s$ 计算 $\dfrac{\mathbf{P}\cdot\mathbf{c}_s}{m}$，即可恢复 $b_s$。

??? note "证明"
    **要证**：$\dfrac{\mathbf{P}\cdot\mathbf{c}_s}{m}=b_s$。

    **已知**：$\mathbf{P}=\sum_{s'\in S}b_{s'}\mathbf{c}_{s'}$，且 $s'\neq s$ 时 $\mathbf{c}_{s'}\cdot\mathbf{c}_s=0$，$\mathbf{c}_s\cdot\mathbf{c}_s=m$。

    于是

    $$\mathbf{P}\cdot\mathbf{c}_s=\sum_{s'\in S}b_{s'}(\mathbf{c}_{s'}\cdot\mathbf{c}_s)=b_s(\mathbf{c}_s\cdot\mathbf{c}_s)=b_s m.$$

    两边除以 $m$ 得 $\mathbf{P}\cdot\mathbf{c}_s/m=b_s$。每个接收者只需知道自己的码片，就能从所有发送者的叠加信号中取出自己的比特。$\square$

正交性把多址干扰变成了内积中的零项；代价是每比特要发 $m$ 个码片，占用带宽约为单流比特率的 $m$ 倍，且收发双方必须同步、码片正交性要在信道中保持。

## 2. 无线局域网：802.11

802.11 要让多个站点共享同一无线信道，又要适应高误码率；它把网络组织成基本服务集，用带碰撞避免的载波侦听多址接入代替检测碰撞。

!!! abstract "定义 2.1（BSS、AP 与 SSID）"
    802.11 把网络组织成**基本服务集**（Basic Service Set, BSS）：一个 BSS 包含一台**接入点**（AP）和若干关联到它的无线主机。AP 周期性发送**信标帧**（beacon frame），携带 **SSID**（服务集标识，Service Set Identifier）与工作信道；主机通过监听信标的**被动扫描**或主动发送探测请求的**主动扫描**发现 AP，再与 AP **关联**（association）。同一 BSS 内主机之间的通信也要经 AP 转发两跳。2.4 GHz 频段相邻信道部分重叠，实际只有 3 个信道互不干扰；5 GHz 频段可用信道更多。

!!! abstract "定义 2.2（CSMA/CA）"
    **CSMA/CA**（带碰撞避免的载波侦听多址接入，Carrier Sense Multiple Access with Collision Avoidance）是 802.11 的介质访问方式：站点侦听到信道连续空闲一个 **DIFS**（分布式帧间间隔，DCF Interframe Space）后，随机退避若干时隙；退避计数归零才发送。接收方在 **SIFS**（短帧间间隔，Short Interframe Space）后立即回送确认（ACK，Acknowledgement）；SIFS 远短于 DIFS，使 ACK 能抢在其他站点开始新的竞争之前发出。可选地用 **RTS/CTS**（请求发送/允许发送，Request to Send/Clear to Send）：发送方先发一个很短的 RTS 帧，AP 回送 CTS 帧（其中指出允许发送的时长），所有听到 CTS 的站点都在该时长内保持安静。

802.11 不能用 CSMA/CD（带碰撞检测的载波侦听多址接入，Carrier Sense Multiple Access with Collision Detection）：无线网卡很难在发送的同时检测微弱的到达信号，自己的发送功率比接收信号高几个数量级；即使能检测，隐藏终端导致的碰撞发生在接收方而不是发送方。**隐藏终端**指 A 与 C 都能与 B 通信，但 A 与 C 相距太远彼此听不到，双方都以为信道空闲而同时发送，在 B 处碰撞。RTS/CTS 让听得到 AP 的站点在发送期间静默，从而避免这种碰撞。802.11 因此用“收到 ACK 才算成功”代替“发送时检测碰撞”。

802.11 帧的地址字段最能体现无线链路的特殊性。有线以太网只有源、目的两个地址，而 802.11 帧最多有四个地址：

- **地址 1**：无线链路上直接接收该帧的站点（通常是 AP 或主机）的 MAC 地址（链路层地址）；
- **地址 2**：发送该帧的站点的 MAC 地址；
- **地址 3**：帧要跨越 AP 转发到有线网络时，指向路由器接口的 MAC 地址；
- **地址 4**：仅在 ad hoc 模式下使用。

帧中还带有序号（用于去重，因为链路层会重传）与 $32$ 位循环冗余校验（CRC，Cyclic Redundancy Check），因此无线帧的开销明显高于以太网帧；帧格式与 MAC 时序见[介质访问控制：信道分配、多址接入与交换](mac-sublayer.md)。

## 3. 蜂窝网：4G 与 5G

蜂窝网把覆盖扩展到广域，并把无线资源的管理集中到基站和核心网。

!!! abstract "定义 3.1（4G LTE 的体系结构）"
    4G LTE（长期演进，Long Term Evolution）把网络分为**无线接入网**与**核心网**（Evolved Packet Core, EPC）两部分。基站称为 **eNodeB**，负责无线资源管理与调度；核心网由**服务网关**（Serving Gateway, SGW）、**PDN 网关**（Packet Data Network Gateway, PGW）、**移动性管理实体**（Mobility Management Entity, MME）与**归属用户服务器**（Home Subscriber Server, HSS）组成。

用户数据走用户平面：主机 → eNodeB → SGW → PGW → 因特网；控制信令走控制平面：eNodeB ↔ MME ↔ HSS。这种**控制与承载分离**是蜂窝网的核心设计，使移动性管理（由 MME 负责）不必与数据转发（由 SGW 负责）绑在一起。各实体的分工是：

- **eNodeB**：无线资源调度、调制编码选择、切换的发起者；
- **SGW**：用户平面的本地锚点，切换时负责转发尚未送达的数据；
- **PGW**：为终端分配 IP 地址，是蜂窝网通往因特网的出口；
- **MME**：控制平面核心，管理附着、鉴权、切换与寻呼；
- **HSS**：存储用户签约信息与当前位置，相当于移动网络的用户数据库。

蜂窝网与 WiFi 的差别不只是“距离更远”。基站对无线资源做集中式调度：它按帧（$1$ ms 的传输时间间隔）把时频资源块分配给各个用户，因而不需要像 802.11 那样靠竞争与退避；这使蜂窝网在高负载下效率更高，也便于做服务质量（QoS，Quality of Service）与服务计费。

5G 在此之上做了三项扩展：

- **毫米波**：频段带宽大但传播损耗极大，需要密集小基站；
- **大规模 MIMO**（多输入多输出，Multiple-Input Multiple-Output）：用天线阵列做波束赋形，把能量集中到用户方向；
- **网络切片**：把一个物理网络切成多个逻辑网络，分别服务增强移动宽带、海量机器通信与超可靠低时延（URLLC，Ultra-Reliable Low-Latency Communication）业务。

前两项解决容量，后一项解决“同一张网服务不同业务”的问题。

## 4. 移动性管理与切换

移动性管理要回答两个问题：网络如何知道主机在哪个小区，以及主机更换基站时如何保持连接。

LTE 用两级结构定位空闲终端：若干相邻小区组成一个**跟踪区**（tracking area），空闲终端只在跨越跟踪区时向 MME 登记；有下行数据时，MME 在跟踪区内的所有小区**寻呼**（paging）该终端。登记范围越大，寻呼开销越大；登记越频繁，信令开销越大。

!!! abstract "定义 4.1（归属代理、外部代理与转交地址）"
    移动 IP 把网络分成**归属网络**（home network）与**外部网络**（foreign network）。移动主机在归属网络有一个长期不变的**永久地址**（permanent address），归属网络中有一台**归属代理**（home agent）代表它接收分组；到了外部网络，它从**外部代理**（foreign agent）获得一个临时的**转交地址**（care-of address, COA），并通过**注册**（registration）把 COA 告诉归属代理。

注册过程分三步：

1. 移动主机到达外部网络，向外部代理（或本地 DHCP）请求转交地址；
2. 主机把“永久地址、COA、注册寿命”发送给归属代理；
3. 归属代理记录绑定并回送确认。

此后归属代理收到发往永久地址的分组，就把它封装进一个新的 IP 数据报（外层目的地址为 COA），这就是**隧道**（tunneling）；外部代理拆封后交给移动主机。隧道只在归属代理与外部代理之间使用，中间路由器看到的只是普通 IP 分组。

这叫**间接路由**（indirect routing）：通信对端完全不知道主机在移动。代价是**三角路由**（triangle routing）：分组先绕到归属网络再去外部网络，绕行距离可能远大于实际距离。**直接路由**（direct routing）则让对端从归属代理处查询到 COA 后直接隧道过去，代价是对端需要软件支持，且查询本身有开销。

**切换**（handover）是移动性的另一半：当主机从源基站移动到目标基站时，网络必须在不中断业务的前提下把它的连接迁移过去。4G 中的流程是：

1. 源 eNodeB 检测到信号变弱，向 MME 发起切换请求；
2. MME 选定目标 eNodeB 并通知其准备资源；
3. 目标准备好后，源把尚未确认的下行数据经 eNodeB 之间的 X2 接口转发给目标；
4. 主机接入目标基站，路径改由目标基站到 SGW。

整个过程对上层应用表现为短暂的时延抖动与个别丢包，而不是连接断开。

按是否“先断后连”，切换分为两类：**硬切换**（break-before-make）先断开源链路再建立目标链路，切换期间业务短暂中断，4G 靠数据转发把中断压到毫秒级；**软切换**（make-before-break）同时保持两条链路，由网络合并信号，3G 的 CDMA 系统支持这种更平滑的方式。

## 5. 对高层协议的影响

无线与移动给传输层带来两类麻烦：**信道误码**被 TCP 误判为拥塞，**地址变化**使连接的四元组失效。

!!! abstract "定理 5.1（TCP 稳态吞吐量与丢包率）"
    设报文段长度为 $\mathrm{MSS}$（最大报文段长度，Maximum Segment Size）、往返时延为 $\mathrm{RTT}$（往返时间，Round-Trip Time）、稳态丢包率为 $L$；连接长期运行、RTT 基本不变、每次丢包使拥塞窗口减半，忽略超时与延迟确认，且丢包率低到每个窗口周期约丢一个报文段。则 AIMD（加性增乘性减，Additive Increase Multiplicative Decrease）拥塞控制下的长期平均吞吐量 $\mathrm{Throughput}$ 近似为

    $$\mathrm{Throughput}\approx\frac{1.22\,\mathrm{MSS}}{\mathrm{RTT}\sqrt{L}}.$$

??? note "推导"
    **目标**：推出稳态吞吐量 $\mathrm{Throughput}\approx\dfrac{1.22\,\mathrm{MSS}}{\mathrm{RTT}\sqrt{L}}$，其中 $L$ 为报文段的稳态丢包率。

    设拥塞窗口在 $W$ 与 $W/2$ 之间锯齿变化：每丢一个报文段窗口减半，之后每个 RTT 增加 $1$ 个 MSS，需 $W/2$ 个 RTT 才从 $W/2$ 回到 $W$。

    这段时间内发送的报文段总数为 $\sum_{w=W/2}^{W}w\approx\frac{3}{8}W^{2}$，其中恰有一个丢失，故 $L\approx\dfrac{8}{3W^{2}}$，即 $W\approx\sqrt{\dfrac{8}{3L}}$。

    平均窗口为 $\frac{3}{4}W$，所以平均吞吐量为

    $$\mathrm{Throughput}\approx\frac{(3W/4)\,\mathrm{MSS}}{\mathrm{RTT}}=\frac{0.75\,\mathrm{MSS}}{\mathrm{RTT}}\sqrt{\frac{8}{3L}}=\frac{1.22\,\mathrm{MSS}}{\mathrm{RTT}\sqrt{L}}.$$

    $\square$

该式说明吞吐量与丢包率的平方根成反比：丢包率从 $10^{-6}$ 恶化到 $10^{-2}$，吞吐量下降两个数量级。无线链路的误码率可能落在这个区间，且随信道条件波动；TCP 把这种丢包当作拥塞而降窗，方向就错了。工程上有三条对策：

- **链路层重传**：把无线链路的丢包在本地修好，让 TCP 根本看不见，例如 802.11 的 ACK 与重传；
- **TCP 拆分**（split connection）：在无线段之前设置代理，代理与有线端、无线端各维护一条连接，各自的超时与窗口独立调节；
- **显式丢失通知**（Explicit Loss Notification, ELN）：由无线侧告知发送端该丢包源于无线误码，TCP 不把它当作拥塞；这需要网络或接收端支持。

移动性的影响同样直接：IP 地址一变，TCP 四元组（源 IP、源端口、目的 IP、目的端口）随之改变，已有的连接必然中断。移动 IP 用永久地址掩盖了这一点，但三角路由的代价抵消了部分收益；蜂窝网把锚点放在核心网，通过隧道转发保持上层连接，使切换对 TCP 透明。对实时应用（如语音）而言，切换期间的丢包与时延抖动比吞吐量下降更难容忍，这也是[多媒体网络](multimedia.md) 中抖动缓冲要处理的问题。

## 例题

!!! example "例 6.1（无线链路上的 TCP 吞吐量）"
    某移动终端的 TCP 连接 $\mathrm{MSS}=1460$ 字节、$\mathrm{RTT}=100$ ms。若无线链路丢包率为 $1\%$，估算吞吐量；若换成丢包率 $10^{-6}$ 的有线链路，吞吐量又是多少？

??? note "解答"
    由定理 5.1，$L=0.01$ 时 $\sqrt{L}=0.1$，故

    $$\mathrm{Throughput}=\frac{1.22\times1460}{0.1\times0.1}\approx1.78\times10^{5}\ \text{B/s}\approx1.42\ \text{Mb/s}.$$

    $L=10^{-6}$ 时 $\sqrt{L}=10^{-3}$，故 $\mathrm{Throughput}\approx1.78\times10^{7}\ \text{B/s}\approx142\ \mathrm{Mb/s}$。同样的带宽与时延，仅因丢包率不同，吞吐量差了两个数量级；这正是链路层重传对无线网络如此重要的原因。$\square$

!!! example "例 6.2（三角路由与直接路由的时延）"
    通信对端 CN 与被访移动主机 MH 在同一城市，单程时延 $1$ ms；归属网络在另一城市，CN 到归属代理的单程时延为 $15$ ms，归属代理到 MH 的单程时延也是 $15$ ms。比较间接路由与直接路由的往返时延。

??? note "解答"
    **间接路由**：CN → 归属代理 → MH 的单程时延为 $15+15=30$ ms，往返 $60$ ms。

    **直接路由**：CN 直接隧道到 MH，单程 $1$ ms，往返 $2$ ms。

    三角路由把往返时延放大了 $30$ 倍。$\square$

## 习题

1. 若 TCP 的 RTT 为 $50$ ms、MSS 为 $1000$ 字节、丢包率为 $0.04$，用定理 5.1 估算吞吐量；若要求吞吐量不低于 $10$ Mb/s，丢包率至多应为多少？
2. 某 802.11 网络中，站点 A 与 AP 关联，B 与 A 相互听不到但都能与 AP 通信。说明 A 发送给 AP 时 B 为何可能碰撞，并说明 RTS/CTS 如何避免。

??? note "习题答案"
    **1.** $L=0.04$ 时 $\sqrt{L}=0.2$，吞吐量 $\dfrac{1.22\times1000}{0.05\times0.2}=1.22\times10^{5}\ \text{B/s}\approx0.98\ \text{Mb/s}$。要求 $10\ \text{Mb/s}=1.25\times10^{6}\ \text{B/s}$，由 $\dfrac{1.22\times1000}{0.05\sqrt{L}}\ge1.25\times10^{6}$ 得 $\sqrt{L}\le0.0195$，即 $L\le3.8\times10^{-4}$。

    **2.** A 与 B 彼此听不到（隐藏终端），B 侦听信道时听不到 A 正在发送，于是也发送，两者在 AP 处碰撞。使用 RTS/CTS 时，A 先向 AP 发 RTS，AP 回 CTS 广播；B 虽听不到 A，却听得到 AP 的 CTS，其中指明了静默时长，因而不会在 A 发送期间开始发送。

## 相关页面

- 先修：[链路层与局域网](link.md)（多路访问与 MAC 地址）、[介质访问控制：信道分配、多址接入与交换](mac-sublayer.md)（802.11 MAC 时序与帧结构）、[网络层：数据平面](network-layer.md)（IP 编址与 DHCP）
- 后续：[网络安全](security.md)（无线链路安全与 WPA）、[多媒体网络](multimedia.md)（移动环境下的实时应用）
- 相邻：[网络层：控制平面](routing.md)（策略路由）、[TCP 与拥塞控制](tcp.md)（AIMD 拥塞控制）
- 索引：[计算机网络](index.md)、[术语表（中英对照）](../../../appendix/glossary.md)
