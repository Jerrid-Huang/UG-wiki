# 电子

本区 3 个方向、39 个知识点页面：电路分析（网络方程与定理、暂态、相量、s 域、二端口、传输线）、数字电路（逻辑到系统）、模拟电路（器件到放大、反馈与电源）。

三者的关系是「理想元件 → 逻辑门 → 真实器件」：电路分析把 RLC 与受控源当理想元件做网络计算；数字电路在此之上引入逻辑电平与时钟；模拟电路再引入 PN 结、晶体管的小信号模型与非理想效应。

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [电路分析](../physics/circuits/index.md) | 7 | 电阻电路与网络定理（KCL/KVL、节点与网孔法、叠加、戴维南/诺顿）、一阶与二阶暂态、正弦稳态与相量法、动态电路的 s 域分析、频率响应与谐振、二端口网络、分布参数与传输线 |
| [数字电路](digital/index.md) | 9 | 数制编码、逻辑化简、组合逻辑、锁存器与触发器、时序逻辑、计数器与寄存器、存储器与可编程逻辑、ADC/DAC、HDL 与系统设计 |
| [模拟电路](analog/index.md) | 23 | 半导体与 PN 结、二极管电路、BJT、FET、基本放大电路、频率响应、反馈放大、运放与内部电路、功放与稳压、信号产生、有源滤波、模拟乘法器 |

## 阅读顺序

**电路分析线**：[电阻电路与网络定理](../physics/circuits/resistive-networks.md) → [一阶与二阶暂态](../physics/circuits/transient-analysis.md) → [正弦稳态与相量法](../physics/circuits/ac-phasors.md) → [s 域分析](../physics/circuits/s-domain.md) → [频率响应与谐振](../physics/circuits/frequency-resonance.md) → [二端口网络](../physics/circuits/two-port.md) → [分布参数传输线](../physics/circuits/distributed.md)

**数字线**：[数制与逻辑代数](digital/number-systems.md) → [逻辑函数化简](digital/boolean-simplification.md) → [组合逻辑电路](digital/combinational.md) → [锁存器与触发器](digital/latches.md) → [时序逻辑电路](digital/sequential.md) → [计数器与寄存器](digital/counters.md) → [存储器](digital/memory.md) → [ADC/DAC](digital/adc-dac.md) → [HDL 与系统设计](digital/hdl.md)

**模拟线**：[半导体与 PN 结](analog/semiconductor.md) → [二极管](analog/diode.md) → [BJT](analog/bjt.md) → [FET](analog/mosfet.md) → [基本放大](analog/amplifier-basics.md) → [频率响应](analog/frequency-response.md) → [反馈](analog/feedback.md) → [运放](analog/opamp.md) → [功放与稳压](analog/power-supply.md) → [信号产生](analog/oscillators.md)

数字侧的关键抽象是「逻辑电平 + 时钟 + 建立/保持时间」，模拟侧的关键抽象是「工作点 + 小信号模型 + 负反馈」，电路分析提供两者共用的网络语言（节点方程、网络函数、极点零点）。

