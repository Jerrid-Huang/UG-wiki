# 物理

本模块 7 个方向、58 个知识点页面：从经典力学与电磁场，到电路、量子力学与量子技术，再到数字/模拟电子电路。

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [经典力学](mechanics/index.md) | 4 | 中心力场与开普勒问题、小振动与简正模、刚体动力学、分析力学 |
| [热力学](thermal/index.md) | 3 | 热力学定律与循环、气体动理论与统计分布、输运过程与相变 |
| [电磁学](electromagnetism/index.md) | 8 | 静电场、稳恒磁场、边值问题与镜像法、多极展开与介质、麦克斯韦方程与电磁波、辐射、相对论电动力学、波导与谐振腔 |
| [电路理论](circuits/index.md) | 5 | 正弦稳态与相量法、s 域分析、频率响应与谐振、二端口网络、分布参数传输线 |
| [量子物理](quantum/index.md) | 10 | 光的本性、波粒二象性、旧量子论、薛定谔方程、测量与算符、氢原子、自旋、多电子原子、量子比特、量子技术 |
| [量子力学](qm/index.md) | 9 | 形式体系、表象与绘景、态与测量、角动量、自旋、对称性与守恒律、近似方法、微扰与散射、相对论性电子方程 |
| [电子电路](../electronics/index.md) | 19 | 数字电路 9 页（数制、化简、组合、时序、计数器、存储器、ADC/DAC、HDL）＋ 模拟电路 10 页（半导体、二极管、BJT、FET、放大、频响、反馈、运放、电源、振荡） |

## 阅读顺序

**力学线**：[中心力场与开普勒问题](mechanics/central-force.md) → [小振动与简正模](mechanics/oscillations.md) → [刚体动力学](mechanics/rigid-body.md) → [分析力学](mechanics/analytical-mechanics.md)

**场与波线**：[静电场](electromagnetism/electrostatics.md) → [稳恒磁场](electromagnetism/magnetostatics.md) → [边值问题](electromagnetism/boundary-value.md) → [多极展开与介质](electromagnetism/multipoles-dielectrics.md) → [麦克斯韦方程与电磁波](electromagnetism/maxwell-waves.md) → [辐射](electromagnetism/radiation.md) → [相对论电动力学](electromagnetism/relativistic-ed.md) → [波导与谐振腔](electromagnetism/waveguides.md)

**电路线**：[正弦稳态与相量法](circuits/ac-phasors.md) → [s 域分析](circuits/s-domain.md) → [频率响应与谐振](circuits/frequency-resonance.md) → [二端口网络](circuits/two-port.md) → [分布参数电路](circuits/distributed.md)

**量子线**：[光的本性](quantum/light.md) → [波粒二象性](quantum/wave-particle.md) → [薛定谔方程](quantum/schrodinger.md) → [形式体系](qm/formalism.md) → [表象与绘景](qm/pictures.md) → [角动量](qm/angular-momentum.md) → [微扰与散射](qm/perturbation-scattering.md) → [相对论性电子方程](qm/dirac-equation.md)

电路与电子电路是「网络」与「器件」两种视角：先看[电路理论](circuits/index.md)如何列方程、看频响，再看[模拟电路](../electronics/analog/index.md)里器件怎么工作。量子部分所需的线性代数与复变函数见[数学](../math/index.md)模块。
