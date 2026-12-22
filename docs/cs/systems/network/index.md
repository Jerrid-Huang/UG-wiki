# 计算机网络

本区共 15 个知识点页面，按认知顺序排列。

## 阅读顺序

主线自顶向下：分层 → 应用层 → 传输层 → TCP → 网络层 → 路由 → 链路层与局域网 → 网络互联 → 物理层 → 数据链路层 → MAC 子层 → 无线 → 安全 → 多媒体 → SDN/QUIC。链路层与局域网一页先给出链路层的整体图景，数据链路层与 MAC 子层两页再分别展开成帧、差错控制与介质访问的机制；若只关心 Web 性能，读到 TCP 即可。

[因特网与分层体系](layers.md) → [应用层](application.md) → [传输层与可靠数据传输](transport.md) → [TCP 与拥塞控制](tcp.md) → [网络层：数据平面](network-layer.md) → [网络层：控制平面](routing.md) → [链路层与局域网](link.md) → [网络层协议：IP、MPLS 与多播](internetworking.md) → [物理层：信号、介质与交换](physical-layer.md) → [数据链路层：成帧、差错控制与滑动窗口](data-link-layer.md) → [介质访问控制：信道分配、多址接入与交换](mac-sublayer.md) → [无线与移动网络](wireless.md) → [网络安全](security.md) → [多媒体网络](multimedia.md) → [软件定义网络与 QUIC](sdn-quic.md)

## 本区页面

| 页面 | 主要内容 |
| :--- | :--- |
| [因特网与分层体系](layers.md) | 端系统、接入网与物理媒体；分组交换与电路交换；时延、丢包与吞吐量；协议层次与封装 |
| [应用层](application.md) | CS/BS 架构与套接字；HTTP 与 Web 缓存；DNS；电子邮件（SMTP/IMAP）；P2P；CDN 与视频流 |
| [传输层与可靠数据传输](transport.md) | 多路复用/分解；UDP；可靠数据传输原理（校验、序号、ACK、定时器、滑动窗口）；回退 N 步与选择重传 |
| [TCP 与拥塞控制](tcp.md) | TCP 报文段结构与连接管理；流量控制；超时重传；拥塞控制（慢启动、AIMD、快恢复）；公平性 |
| [网络层：数据平面](network-layer.md) | 路由器结构与转发；IPv4 数据报、分片与地址；CIDR 与 DHCP；NAT；IPv6；通用转发与 SDN |
| [网络层：控制平面](routing.md) | 链路状态与距离向量算法；OSPF；BGP；ICMP；路由策略 |
| [链路层与局域网](link.md) | 差错检测与纠正；多路访问协议（ALOHA/CSMA/CD）；以太网与交换机；VLAN；链路虚拟化与数据中心网络 |
| [网络层协议：IP、MPLS 与多播](internetworking.md) | 异构网络互联与隧道；分类地址、子网划分与 CIDR；NAT 映射与架构代价；IPv6 与过渡；MPLS；广播、多播与任播 |
| [物理层：信号、介质与交换](physical-layer.md) | 傅里叶分析与带宽；奈奎斯特与香农；数字调制与线路编码；传输介质与扩频；FDM/TDM/CDMA/WDM；电路交换与接入网 |
| [数据链路层：成帧、差错控制与滑动窗口](data-link-layer.md) | 链路层服务；四种成帧方法；海明码与 CRC；停等 ARQ；滑动窗口与信道利用率；PPP/SONET/ADSL/DOCSIS 实例 |
| [介质访问控制：信道分配、多址接入与交换](mac-sublayer.md) | 静态与动态信道分配；ALOHA/CSMA/CSMA/CD；无冲突与有限竞争；以太网性能与演进；802.11/蓝牙 MAC；网桥、生成树与 VLAN |
| [无线与移动网络](wireless.md) | 无线链路特征；802.11 WiFi；蜂窝网（4G/5G 初步）；移动性管理与切换；对上层协议的影响 |
| [网络安全](security.md) | 对称/公钥密码；报文完整性与数字签名；端点鉴别；TLS；IPsec 与 VPN；防火墙与 IDS |
| [多媒体网络](multimedia.md) | 多媒体应用分类；流式存储视频与 DASH；IP 语音；实时会话协议（RTP/SIP）；多媒体网络支持 |
| [软件定义网络与 QUIC](sdn-quic.md) | 控制平面与数据平面分离、OpenFlow、QUIC 与 HTTP/3、现代拥塞控制 |
