# 电磁学

本区收录 17 个知识点页面，按「静态场 → 稳恒场 → 时变场」推进：每一层都先给场的方程，再给介质中的修正，最后落到能量与波。

| 页面 | 主要内容 |
| :--- | :--- |
| [静电场：库仑定律、高斯定理与电势](electrostatics.md) | 库仑定律与场强、高斯定理、电势与 Poisson 方程、导体静电平衡、电介质与电容、静电能 |
| [导体、电容与静电场能量](conductors-capacitors-energy.md) | 静电平衡与屏蔽、典型电容器与电容矩阵、电介质极化机制、铁电与压电、点电荷系统与场能 |
| [稳恒电流与电路](steady-current-circuits.md) | 电流密度与连续性方程、欧姆定律与德鲁特模型、导体界面与导电介质、电源与电动势、基尔霍夫定律、RC 暂态 |
| [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md) | 电流与连续性方程、毕奥-萨伐尔定律、安培环路定理、磁介质、电磁感应、自感互感与磁能 |
| [磁介质、磁性材料与磁场能量](magnetic-media-energy.md) | 磁化强度与磁化电流、磁场强度与边值关系、磁化规律、磁路与磁屏蔽、特殊磁性材料、磁场能量密度 |
| [电磁感应与暂态过程](induction-transients.md) | 法拉第定律与楞次定律、动生与感生电动势、涡旋电场、涡电流与趋肤效应、互感自感、RL 与 RLC 暂态 |
| [交流电路与电力输送](ac-circuits-power.md) | 正弦交流电与有效值、相量法、复阻抗、功率与功率因数、谐振与交流电桥、变压器与高压输电 |
| [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md) | 多极展开、电偶极与四极场、极化与束缚电荷、介质界面条件、宏观麦克斯韦方程组 |
| [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md) | 位移电流、麦克斯韦方程组、电磁波方程、平面波性质、能量与坡印廷矢量、导体中的衰减与电磁波谱 |
| [静电场的边值问题：唯一性与镜像法](boundary-value.md) | 边值问题的总览：三类边界条件、唯一性定理、镜像法与分离变量两条构造路线、电容矩阵 |
| [边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) | Poisson 与 Laplace 方程、三类边界条件、Neumann 数据的相容性、Dirichlet 与 Neumann 唯一性定理 |
| [镜像法与 Green 函数](boundary-value-images-green.md) | 接地平面与接地导体球的镜像电荷、平面介质界面、Dirichlet Green 函数与 Green 表示定理 |
| [分离变量与电容矩阵](boundary-value-separation-capacitance.md) | 直角、圆柱、球坐标的分离变量与正交性定系数、电容矩阵的对称正定与两导体互电容 |
| [电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md) | 推迟势、多极辐射、天线、辐射反作用与 Abraham–Lorentz 力 |
| [狭义相对论电动力学](relativistic-ed.md) | Lorentz 变换、场强张量与协变麦克斯韦方程组、场的变换、能量动量张量与辐射压、相对论带电粒子运动、两个 Lorentz 不变量 |
| [运动电荷的场：推迟势、辐射与辐射阻尼](moving-charges-fields.md) | 推迟势与 Liénard–Wiechert 势、速度场与加速度场的分层结构、Larmor 与相对论辐射、韧致与同步辐射谱、辐射阻尼与自然线宽 |
| [波导与谐振腔](waveguides.md) | 矩形与圆波导的模式、截止频率、色散与衰减、谐振腔品质因数 |

## 阅读顺序

主线（静态场 → 稳恒场 → 时变场）：[静电场：库仑定律、高斯定理与电势](electrostatics.md) → [导体、电容与静电场能量](conductors-capacitors-energy.md) → [稳恒电流与电路](steady-current-circuits.md) → [稳恒电流与磁场：毕奥-萨伐尔定律、安培环路定理与电磁感应](magnetostatics.md) → [磁介质、磁性材料与磁场能量](magnetic-media-energy.md) → [电磁感应与暂态过程](induction-transients.md) → [交流电路与电力输送](ac-circuits-power.md) → [多极展开、电介质与宏观电磁场](multipoles-dielectrics.md) → [麦克斯韦方程组与电磁波：位移电流、平面波与能量输运](maxwell-waves.md)

边值问题支线：读完[静电场：库仑定律、高斯定理与电势](electrostatics.md) 即可开始，[边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) 是[导体、电容与静电场能量](conductors-capacitors-energy.md) 屏蔽论证的前提，可插在主线第二页之前。顺序为[静电场的边值问题：唯一性与镜像法](boundary-value.md) → [边值问题的表述：三类边界条件与唯一性定理](boundary-value-formulation.md) → [镜像法与 Green 函数](boundary-value-images-green.md) → [分离变量与电容矩阵](boundary-value-separation-capacitance.md)。

辐射与高频：读完主线末页[麦克斯韦方程组与电磁波](maxwell-waves.md) 与[多极展开、电介质与宏观电磁场](multipoles-dielectrics.md) 后，按[电磁辐射：推迟势、多极辐射与辐射反作用](radiation.md) → [狭义相对论电动力学](relativistic-ed.md) → [运动电荷的场：推迟势、辐射与辐射阻尼](moving-charges-fields.md) → [波导与谐振腔](waveguides.md) 阅读。

数学工具：矢量分析与场论见[数学物理方法](../../math/math-physics/index.md)；电路的集总模型见[模拟电路](../../electronics/analog/index.md)。
