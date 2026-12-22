# 电子与信息

本模块收录 4 个方向、48 个知识点页面：电路分析、模拟电子技术、数字电子技术、信号与系统。前三者按「理想元件 → 真实器件 → 逻辑门」组织，信号与系统则用统一的系统函数语言处理连续与离散信号。

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [电路分析](circuits/index.md) | 7 | 电阻电路与网络定理（KCL/KVL、节点与网孔法、叠加、戴维南/诺顿）、一阶与二阶暂态、正弦稳态与相量法、动态电路的 s 域分析、频率响应与谐振、二端口网络、分布参数与传输线 |
| [模拟电子技术](analog/index.md) | 23 | 半导体与 PN 结、二极管电路、BJT、FET、基本放大电路、频率响应、反馈放大、运放与内部电路、功放与稳压、信号产生、有源滤波、模拟乘法器 |
| [数字电子技术](digital/index.md) | 9 | 数制编码、逻辑化简、组合逻辑、锁存器与触发器、时序逻辑、计数器与寄存器、存储器与可编程逻辑、ADC/DAC、HDL 与系统设计 |
| [信号与系统](signals/index.md) | 9 | 信号与系统基本概念、LTI 系统与卷积、傅里叶级数、连续/离散时间傅里叶变换、采样与重建、拉普拉斯变换、z 变换、线性反馈与状态空间 |

## 阅读顺序

**电路分析线**：[电阻电路与网络定理](circuits/resistive-networks.md) → [一阶与二阶暂态](circuits/transient-analysis.md) → [正弦稳态与相量法](circuits/ac-phasors.md) → [s 域分析](circuits/s-domain.md) → [频率响应与谐振](circuits/frequency-resonance.md) → [二端口网络](circuits/two-port.md) → [分布参数传输线](circuits/distributed.md)

**数字线**：[数制与逻辑代数](digital/number-systems.md) → [逻辑函数化简](digital/boolean-simplification.md) → [组合逻辑电路](digital/combinational.md) → [锁存器与触发器](digital/latches.md) → [时序逻辑电路](digital/sequential.md) → [计数器与寄存器](digital/counters.md) → [存储器](digital/memory.md) → [ADC/DAC](digital/adc-dac.md) → [HDL 与系统设计](digital/hdl.md)

**模拟线**：[半导体与 PN 结](analog/semiconductor.md) → [二极管](analog/diode.md) → [BJT](analog/bjt.md) → [FET](analog/mosfet.md) → [基本放大](analog/amplifier-basics.md) → [频率响应](analog/frequency-response.md) → [反馈](analog/feedback.md) → [运放](analog/opamp.md) → [功放与稳压](analog/power-supply.md) → [信号产生](analog/oscillators.md) → [调谐放大](analog/tuned-amplifier.md)

**信号与系统线**：[信号与系统基本概念](signals/basic-concepts.md) → [LTI 系统与卷积](signals/lti-convolution.md) → [周期信号的傅里叶级数](signals/fourier-series.md) → [连续时间傅里叶变换](signals/ctft.md) → [离散时间傅里叶变换](signals/dtft.md) → [采样与重建](signals/sampling.md) → [拉普拉斯变换](signals/laplace.md) → [z 变换](signals/z-transform.md) → [线性反馈系统与状态空间](signals/feedback.md)

数字侧的关键抽象是「逻辑电平 + 时钟 + 建立/保持时间」，模拟侧的关键抽象是「工作点 + 小信号模型 + 负反馈」，电路分析提供两者共用的网络语言（节点方程、网络函数、极点零点）。信号与系统把电路、滤波与控制统一到频域与系统函数上；数学工具见[复变函数](../math/complex-analysis/index.md)与[数学物理方法](../math/math-physics/index.md)，电磁场背景见[电磁学](../physics/electromagnetism/index.md)。
