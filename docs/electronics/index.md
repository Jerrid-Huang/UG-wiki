# 电子电路

本区收录 2 个方向、19 个知识点页面：数字电路从数制与逻辑代数走到时序系统设计，模拟电路从半导体物理走到放大、反馈与信号产生。

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [数字电路](digital/index.md) | 9 | 数制编码、逻辑化简、组合电路、触发器、时序电路、计数器、存储器与可编程逻辑、ADC/DAC、HDL 与系统设计 |
| [模拟电路](analog/index.md) | 10 | 半导体与 PN 结、二极管、BJT、FET、基本放大、频率响应、反馈、运放、功放与稳压、信号产生 |

## 阅读顺序

数字线：[数制与逻辑代数](digital/number-systems.md) → [逻辑函数化简](digital/boolean-simplification.md) → [组合逻辑电路](digital/combinational.md) → [锁存器与触发器](digital/latches.md) → [时序逻辑电路](digital/sequential.md) → [计数器与寄存器](digital/counters.md) → [存储器与可编程逻辑](digital/memory.md) → [ADC/DAC](digital/adc-dac.md) → [HDL 与系统设计](digital/hdl.md)

模拟线：[半导体与 PN 结](analog/semiconductor.md) → [二极管电路](analog/diode.md) → [BJT](analog/bjt.md) → [FET](analog/mosfet.md) → [基本放大电路](analog/amplifier-basics.md) → [频率响应](analog/frequency-response.md) → [反馈放大](analog/feedback.md) → [运放](analog/opamp.md) → [功放与稳压](analog/power-supply.md) → [信号产生](analog/oscillators.md)

两条线都遵循「器件 → 单元电路 → 系统」的递进：数字侧的关键抽象是「逻辑电平 + 时钟」，模拟侧的关键抽象是「工作点 + 小信号模型」。
