# 物理

本模块收录 3 个方向、34 个知识点页面：量子物理从实验事实走到形式体系与量子信息，电子电路从半导体器件走到数字与模拟系统。

两者共享同一套物理直觉——能级与跃迁、载流子与势垒——只是一个回答「物质为什么这样」，一个回答「电路怎么搭」。

| 方向 | 页面数 | 主要内容 |
| :--- | ---: | :--- |
| [经典力学](mechanics/index.md) | 2 | 刚体运动学与转动惯量、欧拉方程与陀螺、拉格朗日与哈密顿形式、泊松括号与诺特定理 |
| [电磁学](electromagnetism/index.md) | 3 | 静电场与导体电介质、稳恒磁场与电磁感应、麦克斯韦方程与电磁波 |
| [量子物理](quantum/index.md) | 10 | 光的本性、波粒二象性、旧量子论、薛定谔方程、算符与测量、氢原子、自旋、多电子原子、量子比特、量子技术 |
| [量子力学](qm/index.md) | 5 | 形式体系、角动量与对称性、微扰与散射、态与表象、自旋（Gottfried / Cohen-Tannoudji） |
| [电子电路](../electronics/index.md) | 19 | 数字电路 9 页（数制、化简、组合、触发器、时序、计数器、存储器、ADC/DAC、HDL）＋ 模拟电路 10 页（半导体、二极管、BJT、FET、放大、频响、反馈、运放、电源、振荡） |

## 阅读顺序

**量子线**：[光的本性](quantum/light.md) → [波粒二象性](quantum/wave-particle.md) → [旧量子论与氢原子](quantum/origins.md) → [薛定谔方程](quantum/schrodinger.md) → [物理量的测量与算符](quantum/measurement.md) → [氢原子与角动量](quantum/hydrogen.md) → [自旋](quantum/spin.md) → [多电子原子](quantum/many-electron.md) → [量子比特](quantum/qubit.md) → [量子技术](quantum/quantum-tech.md)

**电路线**：数字侧从[数制与逻辑代数](../electronics/digital/number-systems.md)到[HDL 与系统设计](../electronics/digital/hdl.md)；模拟侧从[半导体与 PN 结](../electronics/analog/semiconductor.md)到[信号产生](../electronics/analog/oscillators.md)。两条线都遵循「器件 → 单元电路 → 系统」。

量子物理需要的数学工具（线性代数、微分方程、复变函数）见[数学](../math/index.md)模块；数字电路与[计算机组成](../systems/ics/index.md)直接衔接。
