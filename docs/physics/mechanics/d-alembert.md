# 达朗贝尔原理与动静法

受约束的质点系，其牛顿方程总是和未知的约束反力纠缠在一起，而静力学早已发展出一整套处理力系平衡的投影、取矩与简化技术。把 $-m\boldsymbol a$ 看作一项“惯性力”，动力学方程就取得力系平衡的形式，这些技术便可全部搬来使用，这就是动静法。本页先建立质点与质点系的达朗贝尔原理，再简化平动、平面运动与定轴转动刚体的惯性力系，最后给出转子静平衡与动平衡的判据。

!!! tip "前置与后续"
    - 前置：[刚体运动学与定点转动](rigid-body.md) 中的角速度、转动惯量与主惯性轴，[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 中的动量与动量矩定理。
    - 后续：[非惯性系动力学](non-inertial.md) 把惯性力推广到参考系变换，[虚位移原理与分析静力学](virtual-work.md) 用它把约束力消去；[小振动与简正模](oscillations.md) 中的转子振动可回溯到本页的动平衡条件。

## 1. 惯性力与质点的达朗贝尔原理

牛顿第二定律只对惯性系成立，对非自由质点还必须把未知的约束反力写进方程。若把加速度项搬到等号另一边，它在形式上就与力一样参加平衡，约束反力便可由静力学方程直接求出。

!!! abstract "定义 1.1（惯性力）"
    设质点在惯性系中的绝对加速度为 $\boldsymbol a$，则

    $$\boldsymbol S=-m\boldsymbol a$$

    称为质点的**惯性力**。在自然坐标中，$S_\tau=-ma_\tau=-m\dot v$，$S_n=-ma_n=-mv^2/\rho$，其中 $\rho$ 为曲率半径。

!!! abstract "定理 1.1（质点的达朗贝尔原理）"
    非自由质点受主动力 $\boldsymbol F$ 与约束反力 $\boldsymbol N$ 作用，若 $\boldsymbol S=-m\boldsymbol a$，则

    $$\boldsymbol F+\boldsymbol N+\boldsymbol S=\boldsymbol 0.$$

    在自然坐标中形式上给出 $F_\tau+N_\tau+S_\tau=0$、$F_n+N_n+S_n=0$、$F_b+N_b=0$。

??? note "证明"
    **要证**：$\boldsymbol F+\boldsymbol N+\boldsymbol S=\boldsymbol 0$ 与三个投影式。

    **已知**：（i）惯性系中的牛顿第二定律 $\boldsymbol F+\boldsymbol N=m\boldsymbol a$；（ii）定义 1.1 的 $\boldsymbol S=-m\boldsymbol a$；（iii）自然坐标中 $a_\tau=\dot v$、$a_n=v^2/\rho$、$a_b=0$。

    **第一步（代入定义）**：把 $\boldsymbol S=-m\boldsymbol a$ 代入 $\boldsymbol F+\boldsymbol N=m\boldsymbol a$，移项即得 $\boldsymbol F+\boldsymbol N+\boldsymbol S=\boldsymbol 0$。

    **第二步（投影）**：把矢量式分别投影到切向、法向与副法向，并用（iii）得三个标量式。

    **结论**：动力学方程取得平衡方程的形式；但 $\boldsymbol S$ 没有施力物体，方程只是牛顿第二定律的移项，“平衡”仅具形式意义。$\square$

惯性力作用在所研究的质点自身，方向与加速度相反；它并非外界施加的真实力，也不能用作用力与反作用定律去找其“反作用力”。当约束反力写成静反力与动反力之和时，动反力就是平衡惯性力所需的那一部分。

## 2. 质点系的达朗贝尔原理与惯性力系

对每个质点写达朗贝尔原理并求和，内力成对抵消；对任意固定点取矩，内力的矩同样成对抵消。剩下的只是外力与惯性力系之间的形式平衡，这正是动静法能套用静力学简化手段的原因。

!!! abstract "定义 2.1（惯性力系的主矢与主矩）"
    对质点系记 $\boldsymbol S_i=-m_i\boldsymbol a_i$，取固定点 $O$，定义

    $$\boldsymbol R_S=\sum_i\boldsymbol S_i,\qquad \boldsymbol L_{S,O}=\sum_i(\boldsymbol r_i-\boldsymbol r_O)\times\boldsymbol S_i,$$

    分别称为惯性力系的**主矢**与对 $O$ 的**主矩**。主动力系与外约束反力系的主矢、主矩记为 $\boldsymbol R_F,\boldsymbol L_{F,O}$ 与 $\boldsymbol R_N,\boldsymbol L_{N,O}$，则

    $$\boldsymbol R_F+\boldsymbol R_N+\boldsymbol R_S=\boldsymbol 0,\qquad \boldsymbol L_{F,O}+\boldsymbol L_{N,O}+\boldsymbol L_{S,O}=\boldsymbol 0.$$

!!! abstract "定理 2.1（惯性力系主矢主矩的动量表达）"
    设 $O$ 为惯性系中的固定点，质点系动量 $\boldsymbol p=\sum_im_i\boldsymbol v_i$，对 $O$ 的动量矩 $\boldsymbol H_O=\sum_i(\boldsymbol r_i-\boldsymbol r_O)\times m_i\boldsymbol v_i$，则

    $$\boldsymbol R_S=-\frac{\mathrm d\boldsymbol p}{\mathrm dt},\qquad \boldsymbol L_{S,O}=-\frac{\mathrm d\boldsymbol H_O}{\mathrm dt}.$$

??? note "证明"
    **要证**：上述两个等式。

    **已知**：（i）$\boldsymbol S_i=-m_i\boldsymbol a_i$ 与定义 2.1；（ii）$\boldsymbol v_i=\mathrm d\boldsymbol r_i/\mathrm dt$、$\boldsymbol a_i=\mathrm d\boldsymbol v_i/\mathrm dt$；（iii）$O$ 固定，故 $\mathrm d(\boldsymbol r_i-\boldsymbol r_O)/\mathrm dt=\boldsymbol v_i$。

    **第一步（主矢）**：$\boldsymbol R_S=-\sum_im_i\boldsymbol a_i=-\frac{\mathrm d}{\mathrm dt}\sum_im_i\boldsymbol v_i=-\mathrm d\boldsymbol p/\mathrm dt$。

    **第二步（主矩）**：$\boldsymbol L_{S,O}=-\frac{\mathrm d}{\mathrm dt}\sum_i(\boldsymbol r_i-\boldsymbol r_O)\times m_i\boldsymbol v_i=-\mathrm d\boldsymbol H_O/\mathrm dt$，求导时多出的 $\boldsymbol v_i\times m_i\boldsymbol v_i$ 为零。

    **结论**：达朗贝尔原理只是动量定理和动量矩定理的另一种写法；它的新内容在于把惯性力系当作力系来做简化与取矩。$\square$

!!! abstract "定理 2.2（惯性力系主矩的换点公式）"
    对惯性系中任意两个固定点 $A,B$，有

    $$\boldsymbol L_{S,B}=\boldsymbol L_{S,A}+\overrightarrow{BA}\times\boldsymbol R_S.$$

??? note "证明"
    **要证**：换点公式。

    **已知**：（i）定义 2.1；（ii）$\boldsymbol r_i-\boldsymbol r_B=(\boldsymbol r_i-\boldsymbol r_A)+(\boldsymbol r_A-\boldsymbol r_B)$ 且 $\overrightarrow{BA}=\boldsymbol r_A-\boldsymbol r_B$；（iii）叉积对加法分配。

    **第一步（拆位矢）**：代入 $\boldsymbol L_{S,B}=\sum_i(\boldsymbol r_i-\boldsymbol r_B)\times\boldsymbol S_i$，得 $\sum_i(\boldsymbol r_i-\boldsymbol r_A)\times\boldsymbol S_i+\overrightarrow{BA}\times\sum_i\boldsymbol S_i$。

    **第二步（认出两项）**：第一项是 $\boldsymbol L_{S,A}$，第二项由定义 2.1 为 $\overrightarrow{BA}\times\boldsymbol R_S$。

    **结论**：主矢与取矩点无关，主矩随取矩点按上式改变；取合适的点可让未知约束反力从方程中消失。$\square$

## 3. 刚体惯性力系的简化：平动与平面运动

刚体由大量质点组成，逐点加惯性力并不现实。平动时各点加速度相同；平面运动可分解为随质心的平动与绕质心的转动。两种情形下惯性力系都化成“一个力加一个力偶”。

!!! abstract "定理 3.1（平动刚体惯性力系的简化）"
    刚体以加速度 $\boldsymbol a=\boldsymbol a_C$ 平动时，惯性力构成与重力场中质量力同型的平行力系，可简化为一个通过质心 $C$ 的合力

    $$\boldsymbol R_S=-M\boldsymbol a_C,$$

    且对质心的主矩为零。

??? note "证明"
    **要证**：$\boldsymbol R_S=-M\boldsymbol a_C$ 且 $\boldsymbol L_{S,C}=\boldsymbol 0$。

    **已知**：（i）$\boldsymbol S_i=-m_i\boldsymbol a$，平动时各点加速度均为 $\boldsymbol a_C$；（ii）$M=\sum_im_i$ 与质心定义 $\sum_im_i(\boldsymbol r_i-\boldsymbol r_C)=\boldsymbol 0$；（iii）定义 2.1。

    **第一步（主矢）**：$\boldsymbol R_S=-\sum_im_i\boldsymbol a_C=-M\boldsymbol a_C$。

    **第二步（对质心的主矩）**：$\boldsymbol L_{S,C}=-\sum_i(\boldsymbol r_i-\boldsymbol r_C)\times m_i\boldsymbol a_C=-\Big(\sum_im_i(\boldsymbol r_i-\boldsymbol r_C)\Big)\times\boldsymbol a_C=\boldsymbol 0$。

    **结论**：惯性力系等价于通过质心的一个力，与重力系向质心简化的结果完全相似。$\square$

!!! abstract "定理 3.2（平面运动刚体惯性力系的简化）"
    刚体作平面运动，质心 $C$ 的加速度为 $\boldsymbol a_C$，绕通过 $C$ 且垂直于运动平面的轴的角加速度为 $\varepsilon$，该轴的转动惯量为 $I_C$。向质心 $C$ 简化后，惯性力系为一个作用在 $C$ 的力与一个力偶：

    $$\boldsymbol S=-M\boldsymbol a_C,\qquad m_S=-I_C\varepsilon,$$

    其中力偶的转向与角加速度相反；写成矢量即 $\boldsymbol M_S=-I_C\boldsymbol\varepsilon$。

??? note "证明"
    **要证**：$\boldsymbol S=-M\boldsymbol a_C$，以及向 $C$ 的主矩为 $-I_C\boldsymbol\varepsilon$。

    **已知**：（i）$\boldsymbol S_i=-m_i\boldsymbol a_i$；（ii）$\boldsymbol a_i=\boldsymbol a_C+\boldsymbol\varepsilon\times\boldsymbol\rho_i+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol\rho_i)$，$\boldsymbol\rho_i=\boldsymbol r_i-\boldsymbol r_C$；（iii）$\sum_im_i\boldsymbol\rho_i=\boldsymbol 0$；（iv）平面运动中 $\boldsymbol\rho_i\perp\boldsymbol\omega$ 且 $\boldsymbol\omega\perp\boldsymbol\varepsilon$，故 $\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol\rho_i)=-\omega^2\boldsymbol\rho_i$；（v）$I_C=\sum_im_i\rho_i^2$。

    **第一步（主矢）**：由（ii）（iii），$\sum_im_i\boldsymbol a_i=M\boldsymbol a_C+\boldsymbol\varepsilon\times\sum_im_i\boldsymbol\rho_i+\boldsymbol\omega\times(\boldsymbol\omega\times\sum_im_i\boldsymbol\rho_i)=M\boldsymbol a_C$，故 $\boldsymbol S=-M\boldsymbol a_C$。

    **第二步（对 $C$ 的主矩）**：$\boldsymbol M_S=-\sum_im_i\boldsymbol\rho_i\times\boldsymbol a_i$。向心项因 $\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol\rho_i)$ 与 $\boldsymbol\rho_i$ 共线而为零；切向项中 $\boldsymbol\rho_i\times(\boldsymbol\varepsilon\times\boldsymbol\rho_i)=\varepsilon\rho_i^2$（因 $\boldsymbol\rho_i\perp\boldsymbol\varepsilon$），故 $\boldsymbol M_S=-I_C\boldsymbol\varepsilon$。

    **结论**：平面运动刚体的惯性力系只由质心处的惯性力和绕质心的惯性力偶组成，方向分别与 $\boldsymbol a_C$、$\boldsymbol\varepsilon$ 相反。$\square$

## 4. 定轴转动刚体与轴承动反力

定轴转动的加速度由向心与切向两部分组成，惯性力系除了主矢之外还可能出现与转轴垂直的力偶。转轴的位置与转子的质量分布共同决定这个力偶；把它写成惯性积，就能看清轴承载荷的来源。

!!! abstract "定理 4.1（定轴转动刚体惯性力系的简化）"
    刚体绕固定轴 $z$ 转动，取轴上一点 $O$ 为原点，角速度与角加速度分别为 $\boldsymbol\omega=\omega\hat{\boldsymbol z}$、$\boldsymbol\varepsilon=\varepsilon\hat{\boldsymbol z}$。以瞬时体轴 $Oxyz$ 记 $I_{xz}=-\sum_im_ix_iz_i$、$I_{yz}=-\sum_im_iy_iz_i$、$I_z=\sum_im_i(x_i^2+y_i^2)$，则

    $$\boldsymbol R_S=-M\boldsymbol a_C,$$

    $$\boldsymbol L_{S,O}=(-I_{xz}\varepsilon+I_{yz}\omega^2,\;-I_{yz}\varepsilon-I_{xz}\omega^2,\;-I_z\varepsilon).$$

??? note "证明"
    **要证**：上述 $\boldsymbol R_S$ 与 $\boldsymbol L_{S,O}$ 的三个分量。

    **已知**：（i）$\boldsymbol S_i=-m_i\boldsymbol a_i$；（ii）定轴转动时 $\boldsymbol a_i=\boldsymbol\varepsilon\times\boldsymbol r_i+\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r_i)$；（iii）$\boldsymbol a_C=(1/M)\sum_im_i\boldsymbol a_i$；（iv）$I_{xz}=-\sum_im_ix_iz_i$、$I_{yz}=-\sum_im_iy_iz_i$、$I_z=\sum_im_i(x_i^2+y_i^2)$。

    **第一步（主矢）**：由（iii），$\sum_im_i\boldsymbol a_i=M\boldsymbol a_C$，故 $\boldsymbol R_S=-M\boldsymbol a_C$。

    **第二步（切向部分的主矩）**：$\boldsymbol r_i\times(\boldsymbol\varepsilon\times\boldsymbol r_i)=\varepsilon(-x_iz_i,-y_iz_i,x_i^2+y_i^2)$，这部分的主矩为 $(-I_{xz}\varepsilon,-I_{yz}\varepsilon,-I_z\varepsilon)$。

    **第三步（向心部分的主矩）**：由 $\boldsymbol\omega\times(\boldsymbol\omega\times\boldsymbol r_i)=-\omega^2(x_i,y_i,0)$ 得惯性力矩 $\sum_im_i\omega^2\boldsymbol r_i\times(x_i,y_i,0)=(I_{yz}\omega^2,-I_{xz}\omega^2,0)$，最后一步用了惯性积的定义。两部分相加即得主矩。

    **结论**：惯性积 $I_{xz},I_{yz}$ 产生与转轴垂直的惯性力偶，$I_z$ 产生绕转轴的惯性力偶；除 $I_z\varepsilon$ 外，其余项都可能引起轴承的附加动反力。$\square$

!!! abstract "定理 4.2（动反力消除条件）"
    匀速转动的转子，其转轴 $z$ 在惯性系中固定。惯性力系不在轴承上引起附加径向动反力，当且仅当 $z$ 是转子的**中心惯性主轴**：质心 $C$ 在轴上且 $I_{xz}=I_{yz}=0$。一般地，即使 $\varepsilon\ne0$，只要满足上述条件，惯性力系对轴承只有绕轴的力偶 $-I_z\varepsilon$，它由驱动或制动外力偶平衡。

??? note "证明"
    **要证**：上述充要条件。

    **已知**：（i）定理 4.1；（ii）匀速转动 $\varepsilon=0$ 时 $\boldsymbol a_C=-\omega^2\boldsymbol\rho_C$，其中 $\boldsymbol\rho_C$ 是 $C$ 到转轴的垂线矢量；（iii）附加径向动反力是轴承为平衡惯性力系横向分量而提供的支反力。

    **第一步（惯性主矢为零）**：由（i）（ii），$\boldsymbol R_S=M\omega^2\boldsymbol\rho_C$，其模 $Me\omega^2$ 在 $e=|\boldsymbol\rho_C|=0$ 时为零；反之若 $\boldsymbol R_S=\boldsymbol 0$ 且 $\omega\ne0$ 则 $e=0$。

    **第二步（惯性主矩为零）**：由（i）取 $\varepsilon=0$，$\boldsymbol L_{S,O}=(I_{yz}\omega^2,-I_{xz}\omega^2,0)$，它垂直于转轴，为零当且仅当 $I_{xz}=I_{yz}=0$。

    **第三步（一般情形）**：$\varepsilon\ne0$ 时横向分量是 $(-I_{xz}\varepsilon+I_{yz}\omega^2,-I_{yz}\varepsilon-I_{xz}\omega^2)$，其系数行列式 $\varepsilon^2+\omega^4\ne0$，故仍等价于 $I_{xz}=I_{yz}=0$；剩下的 $-I_z\varepsilon$ 沿转轴，只与外力偶平衡。

    **结论**：$e=0$ 与 $I_{xz}=I_{yz}=0$ 正是轴通过质心且为主轴的两个条件；它保证惯性力系只含绕轴的力偶。$\square$

## 5. 转子的静平衡与动平衡

工程上把消除或控制惯性力引起的轴承载荷称为平衡。静平衡只关心质心是否在轴上，动平衡则要求整条转轴是中心惯性主轴；后者的要求更高，也更能保证高速转动的平稳。

!!! abstract "定义 5.1（静平衡与动平衡）"
    对绕固定轴 $z$ 匀速转动的转子：若质心 $C$ 在转轴上（偏心距 $e=0$），称转子**静平衡**；若 $z$ 是转子的中心惯性主轴（$C$ 在轴上且 $I_{xz}=I_{yz}=0$），称转子**动平衡**。静态检验时把轴架在同一水平面的两根平行刀口上，动态检验则需在动平衡机上进行。

!!! abstract "定理 5.1（静平衡与动平衡的关系）"
    动平衡一定静平衡，静平衡不一定动平衡。

??? note "证明"
    **要证**：两件事：动平衡蕴含静平衡，且存在静平衡而不动平衡的转子。

    **已知**：（i）定义 5.1 与定理 4.2；（ii）质心定义 $\boldsymbol r_C=\sum_im_i\boldsymbol r_i/\sum_im_i$；（iii）$I_{xz}=-\sum_im_ix_iz_i$；（iv）定理 4.1 取 $\varepsilon=0$。

    **第一步（动平衡$\Rightarrow$静平衡）**：动平衡要求轴为中心惯性主轴，其中已含 $C$ 在轴上；这正是静平衡。

    **第二步（反例的静平衡）**：取两个质量均为 $m$ 的质点，位于 $(r,0,d/2)$ 与 $(-r,0,-d/2)$。总质量 $2m$，坐标和为 $m(r,0,d/2)+m(-r,0,-d/2)=\boldsymbol 0$，故 $C$ 在原点即转轴上，$e=0$，静平衡。

    **第三步（反例的动不平衡）**：$I_{xz}=-\sum_im_ix_iz_i=-[mr(d/2)+m(-r)(-d/2)]=-mrd\ne0$；由（iv）匀速转动时 $\boldsymbol L_{S,O}=(0,-I_{xz}\omega^2,0)=(0,mrd\omega^2,0)$，为垂直于转轴的非零力偶，故动不平衡。

    **结论**：静平衡只使惯性力系的主矢为零，不能保证其力偶也为零。$\square$

静平衡调整时，转子偏心会使重侧转到最低处才是稳定平衡；在重侧去重或在轻侧配重，反复调试至 $e=0$，此时转子在任意方位都能停住（随遇平衡）。动平衡调整则要在动平衡机上进行：把校正质量加在两个或更多与转轴垂直的轴向平面内，这些平面称**平衡平面**。每个平面内的配重提供一个径向惯性力，两个平面还可利用间距形成力偶；适当选择配重的大小与相位，便能同时消去主矢与主矩。只在一个平面内加配重，一般只能消去主矢，不能消去与转轴垂直的惯性力偶。高速转子即使偏心距与偏角很小，动反力也可远大于静反力。

## 例题

!!! example "例 1.1（加速小车上单摆的偏角与张力）"
    小车以恒定加速度 $\boldsymbol a_0$ 沿水平直线运动，车厢顶部悬挂一摆球，质量 $m$、摆长 $l$。当摆球相对小车静止时，摆线与铅垂方向成角 $\theta$。用动静法求 $\theta$ 及摆线张力 $T$。

??? note "解答"
    在惯性系中观察，摆球随小车一起以加速度 $\boldsymbol a_0$ 水平运动，故惯性力 $\boldsymbol S=-m\boldsymbol a_0$ 水平向后。摆球受重力 $m\boldsymbol g$（向下）与张力 $\boldsymbol T$（沿摆线），三者形式平衡。

    铅垂方向：$T\cos\theta-mg=0$，即 $T=mg/\cos\theta$。水平方向：$T\sin\theta-ma_0=0$，即 $\tan\theta=a_0/g$。于是

    $$\theta=\arctan\frac{a_0}{g},\qquad T=m\sqrt{g^2+a_0^2}.$$

    当 $a_0=0$ 时 $\theta=0$、$T=mg$，退化为静止悬挂；重力与惯性力的合力沿摆线方向，大小等于 $T$。摆长 $l$ 不影响稳态偏角。

!!! example "例 3.1（绳绕圆柱下落的加速度与张力）"
    质量 $m$、半径 $r$ 的均质圆柱，其中部绕有细绳，绳的一端固定在天花板上。圆柱由静止释放并解开绳子下落，绳保持铅垂。用动静法求质心加速度 $a_C$ 与绳中张力 $T$。

??? note "解答"
    取圆柱为研究对象。它作平面运动，绕质心轴的转动惯量 $I_C=\frac12mr^2$。设质心向下加速为 $a_C$，角加速度为 $\varepsilon$，则绳与圆柱接触点 $A$ 是瞬时不动点，有 $a_C=\varepsilon r$。

    惯性力系向质心简化：惯性力大小 $ma_C$、方向向上；惯性力偶大小 $I_C\varepsilon$、转向与 $\varepsilon$ 相反。取对 $A$ 的矩（顺时针为正）：

    $$mgr-ma_Cr-I_C\varepsilon=0.$$

    代入 $a_C=\varepsilon r$ 与 $I_C=\frac12mr^2$，得

    $$\Big(mr^2+\frac12mr^2\Big)\varepsilon=mgr \;\Rightarrow\; \varepsilon=\frac{2g}{3r},\quad a_C=\frac{2g}{3}.$$

    再由铅垂方向的平衡方程 $T+S-mg=0$ 得 $T=mg-ma_C=mg/3$。这里对 $A$ 取矩只是对形式平衡力系取矩；$A$ 是速度瞬心但加速度不为零，惯性力与惯性力偶已按质心处完整计入，故取矩点无需无加速度。

!!! example "例 4.1（偏心转子的轴承动反力）"
    质量 $m=20\,\mathrm{kg}$ 的转子以匀角速度 $\omega$ 绕水平轴转动，其对称面垂直于转轴。由于制造误差，质心 $C$ 偏离转轴 $e=0.1\,\mathrm{mm}$，转速 $n=12000\,\mathrm{r/min}$。两轴承到转子中心 $O$ 等距。求每个轴承的附加动反力，并与静反力比较。

??? note "解答"
    角速度 $\omega=2\pi n/60=2\pi\times12000/60=400\pi\,\mathrm{rad/s}$，偏心距 $e=1.0\times10^{-4}\,\mathrm m$。匀速转动且对称面垂直于转轴，故 $I_{xz}=I_{yz}=0$；由定理 4.1，惯性力系化为一个沿 $OC$ 方向、大小为

    $$S=me\omega^2=20\times1.0\times10^{-4}\times(400\pi)^2\approx3.16\times10^3\,\mathrm N$$

    的合力（惯性力偶为零）。两轴承对称，每个轴承担一半，附加动反力约 $1.58\times10^3\,\mathrm N$，方向与 $\boldsymbol S$ 相反；静反力仅为 $mg/2\approx98\,\mathrm N$，动反力约为静反力的 $16$ 倍。由于 $\boldsymbol S$ 随转子旋转，轴承反力也周期变化，会引起振动。要消除附加动反力，应重新配平，使质心 $C$ 回到转轴上。

## 习题

1. 汽车质量为 $m$，以恒定加速度 $a_0$ 沿水平路面直线行驶。质心高 $h$，到后轴与前轴的水平距离分别为 $l_1,l_2$。用动静法求前后轮对地面的压力；若两压力相等，求 $a_0$ 满足的条件。
2. 均质细杆长 $l$、质量 $m$，一端 $O$ 为固定铰链，初始静止于水平位置。用动静法求释放瞬间的角加速度 $\varepsilon$ 与铰链 $O$ 的反力。
3. 一刚性转子已静平衡，两个不平衡质量均为 $m_0=50\,\mathrm g$，位于半径 $r_0=10\,\mathrm{cm}$ 的圆周上、方位相反，轴向坐标分别为 $z=+10\,\mathrm{cm}$ 与 $z=-10\,\mathrm{cm}$。若在 $z=\pm20\,\mathrm{cm}$、半径同为 $10\,\mathrm{cm}$ 的两个平衡平面内加配重使其动平衡，求每个配重的大小与方位。

??? note "习题答案"
    **1.** 取汽车为研究对象，惯性力大小为 $ma_0$、方向向后，作用在质心。设后、前轮法向反力为 $N_r,N_f$，轮距 $L=l_1+l_2$。对后轮接地点取矩：$N_fL+ma_0h-mgl_1=0$，故 $N_f=m(gl_1-a_0h)/L$；由铅垂方向平衡 $N_r+N_f=mg$ 得 $N_r=m(gl_2+a_0h)/L$。车轮对地面的压力与这两个反力大小相等。若两压力相等，则 $gl_1-a_0h=gl_2+a_0h$，即 $a_0=g(l_1-l_2)/(2h)$。

    **2.** 铰链 $O$ 处取矩，惯性力系对 $O$ 的主矩为 $-I_O\varepsilon$，其中 $I_O=ml^2/3$；重力矩为 $mgl/2$。形式平衡给出 $mgl/2-I_O\varepsilon=0$，故 $\varepsilon=3g/(2l)$，方向与重力矩一致。释放瞬间 $\omega=0$，质心加速度 $a_C=\varepsilon l/2=3g/4$ 向下，惯性力 $ma_C$ 向上；铅垂方向平衡 $N+ma_C-mg=0$ 给出 $N=mg/4$ 向上，水平反力为零。

    **3.** 两个不平衡质量构成纯力偶，主矢为零；取向心矩，力偶矩大小为 $2m_0\omega^2r_0a$，其中 $a=10\,\mathrm{cm}$。设两平衡平面内配重均为 $m$、方位与各自平面内的不平衡质量相反；两配重的惯性力等值反向，主矢自动为零，且构成反向力偶，大小为 $2m\omega^2r_cb$，其中 $b=20\,\mathrm{cm}$、$r_c=10\,\mathrm{cm}$。令两力偶矩相等得 $m=(a/b)(r_0/r_c)m_0=\frac{10}{20}\times\frac{10}{10}\times50\,\mathrm g=25\,\mathrm g$。

## 相关页面

- [刚体运动学与定点转动](rigid-body.md)：角速度、转动惯量张量与中心惯性主轴，是定理 4.1 与动平衡判据的直接基础。
- [动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)：动量与动量矩定理给出了惯性力系主矢主矩的另一种陈述，也可用来独立校核本页结果。
- [非惯性系动力学](non-inertial.md)：把惯性力推广为牵连惯性力与科氏惯性力，是达朗贝尔原理在参考系变换中的延伸。
- [虚位移原理与分析静力学](virtual-work.md)：在理想约束下用虚位移消去约束力，与动静法互为补充。
- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：从达朗贝尔原理出发还可以导出拉格朗日方程，是分析力学的入口。
- [小振动与简正模](oscillations.md)：转子不平衡引起的受迫振动可用那里的受迫振动与共振曲线分析，本页的动平衡条件给出激励幅值。
- [物理](../index.md)：本模块的总入口。
