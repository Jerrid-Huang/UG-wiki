# 电路分析

这一组 7 页讲**电路分析**本身——不是器件怎么工作（那是[模拟电路](../analog/index.md)），而是给定网络之后如何列方程、如何求解、如何看它的频域与端口特性。

| 页面 | 主要内容 |
| :--- | :--- |
| [电阻电路与网络定理](resistive-networks.md) | KCL/KVL、叠加与等效、戴维南与诺顿、最大功率传输、节点法 |
| [一阶与二阶电路的暂态分析](transient-analysis.md) | RC/RL 一阶响应、三要素法、RLC 二阶与阻尼、临界与过阻尼 |
| [正弦稳态与相量法](ac-phasors.md) | 相量与阻抗、交流功率、三相电路、互感与理想变压器 |
| [动态电路的 s 域分析](s-domain.md) | Laplace 变换与 s 域模型、网络函数、零极点、稳定性 |
| [频率响应与谐振](frequency-resonance.md) | Bode 图、串并联谐振、Q 值与通频带、四类二阶响应 |
| [二端口网络](two-port.md) | Z/Y/H/ABCD 参数、互易与对称、级联与端接 |
| [分布参数电路与传输线](distributed.md) | 电报方程、特性阻抗、反射与驻波、阻抗匹配 |

## 阅读顺序

[电阻电路与网络定理](resistive-networks.md) → [一阶与二阶电路的暂态分析](transient-analysis.md) → [正弦稳态与相量法](ac-phasors.md) → [动态电路的 s 域分析](s-domain.md) → [频率响应与谐振](frequency-resonance.md) → [二端口网络](two-port.md) → [分布参数电路与传输线](distributed.md)

前两页是电阻网络与暂态的基本功，第三页进入正弦稳态；第四、五页把电路当作「网络」来看，第六页把整块网络压缩成端口，最后一页在频率高到不能忽略导线长度时接管——它与[电磁学](../../physics/electromagnetism/index.md)中的波导、传输线理论是同一件事的两种语言。

## 与相邻模块的关系

- 器件物理与放大电路：[模拟电路](../analog/index.md)；
- 数字系统里的时序与逻辑门：[数字电路](../digital/index.md)；
- 数学工具：[Laplace 变换](../../math/math-physics/laplace-transform.md)、[复变函数](../../math/math-physics/complex.md)；
- 场与波：[麦克斯韦方程组与电磁波](../../physics/electromagnetism/maxwell-waves.md)、[波导与谐振腔](../../physics/electromagnetism/waveguides.md)。
