# 刚体运动学与定点转动

刚体是任意两点距离保持不变的质点系，位形由 6 个自由度描述；固定一点后只剩 3 个转动自由度，转动惯量与角动量定理给出定点转动的完整动力学。本页依次建立角速度与欧拉角、转动惯量张量、刚体欧拉方程，并用线性化判断自由刚体绕主轴的稳定性。点的运动学、刚体平面运动与运动合成见[点的运动学与刚体运动学](kinematics.md)，本页不重复这些内容。

!!! tip "前置与后续"
    - 前置：[点的运动学与刚体运动学](kinematics.md) 中的速度场与刚体运动分解；[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md) 中的实对称矩阵对角化。
    - 后续：[动力学基本定理：动量、动量矩与动能](dynamics-theorems.md) 把转动惯量用于定轴与平面运动；[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 把欧拉角当作广义坐标建立刚体动力学。

## 1. 刚体运动学与角速度

刚体上各点的运动并不独立：选定一个基点后，所有点的速度由基点的速度和同一个角速度决定。本节的目的是把转动从平动中分离出来，并用一个矢量刻画瞬时转动；固定一点时，问题进一步化为绕定点的转动。

!!! abstract "定义 1.1（刚体与自由度）"
    取惯性系 $Ox'y'z'$。若质点系中任意两点 $\alpha,\beta$ 满足 $|\boldsymbol r_\alpha-\boldsymbol r_\beta|=d_{\alpha\beta}$（$d_{\alpha\beta}$ 为常数），称该系统为**刚体**。$N\ge3$ 且不共线时独立约束数为 $3N-6$，刚体有 6 个自由度：3 个定位某一点，3 个定取向；固定一点后剩 3 个自由度，称**定点转动**，再固定转轴只剩 1 个自由度。

!!! abstract "定理 1.1（角速度与速度场）"
    在惯性系 $Ox'y'z'$ 中，刚体的任意瞬时运动可分解为随任一基点 $C$ 的平动与绕 $C$ 的转动；存在唯一矢量 $\boldsymbol\omega(t)$（**角速度**），使刚体上任一点 $P$ 的速度为

    $$\boldsymbol v_P=\boldsymbol v_C+\boldsymbol\omega\times(\boldsymbol r_P-\boldsymbol r_C).$$

    定点转动时取 $C=O$ 且 $\boldsymbol v_O=0$，得 $\boldsymbol v_P=\boldsymbol\omega\times\boldsymbol r_P$；$\boldsymbol\omega$ 沿瞬时转轴，方向由右手定则确定。

??? note "证明"
    **要证**：存在唯一 $\boldsymbol\omega$ 使 $\boldsymbol v_P=\boldsymbol v_C+\boldsymbol\omega\times(\boldsymbol r_P-\boldsymbol r_C)$，且 $\boldsymbol\omega$ 与基点选择无关。

    **已知**：（i）刚体上固连本体系，质点相对基点的位矢 $\boldsymbol\rho_\alpha$ 是常矢量；（ii）惯性系中 $\boldsymbol r_\alpha=\boldsymbol r_C+R\boldsymbol\rho_\alpha$，$R(t)$ 为正交矩阵，$R^{\mathsf T}R=\mathbb 1$；（iii）三维反对称矩阵 $A$ 可写成 $A\boldsymbol x=\boldsymbol\omega\times\boldsymbol x$。

    **第一步（对时间求导）**：由（i）（ii）得 $\dot{\boldsymbol r}_\alpha=\dot{\boldsymbol r}_C+\dot R\boldsymbol\rho_\alpha=\boldsymbol v_C+\dot RR^{\mathsf T}(\boldsymbol r_\alpha-\boldsymbol r_C)$。

    **第二步（反对称性）**：对 $RR^{\mathsf T}=\mathbb 1$ 求导得 $\dot RR^{\mathsf T}+R\dot R^{\mathsf T}=0$，且 $R\dot R^{\mathsf T}=(\dot RR^{\mathsf T})^{\mathsf T}$，故 $A=\dot RR^{\mathsf T}$ 反对称；由（iii）存在 $\boldsymbol\omega$ 使 $A\boldsymbol x=\boldsymbol\omega\times\boldsymbol x$，代入第一步即得上式。

    **第三步（唯一与基点无关）**：若另取基点 $C'$ 与 $\boldsymbol\omega'$，两式相减并利用 $\boldsymbol v_{C'}=\boldsymbol v_C+\boldsymbol\omega\times(\boldsymbol r_{C'}-\boldsymbol r_C)$，得 $(\boldsymbol\omega-\boldsymbol\omega')\times(\boldsymbol r_P-\boldsymbol r_{C'})=0$ 对任意 $P$ 成立，故 $\boldsymbol\omega'=\boldsymbol\omega$。

    **结论**：速度场由基点速度与唯一角速度决定；定点转动时取 $C=O$ 即得 $\boldsymbol v_P=\boldsymbol\omega\times\boldsymbol r_P$。$\square$

有限转动不是矢量：绕 $x$ 轴转 $90^\circ$ 再绕 $y$ 轴转 $90^\circ$ 与反序结果不同。但无穷小转动可加：若 $R_i=\mathbb 1+\eta A_i$（$A_i$ 反对称，$\eta\ll1$），则

$$R_3R_2R_1=\mathbb 1+\eta(A_1+A_2+A_3)+O(\eta^2),$$

一阶项只看到三个角速度之和，这是下一节把三个欧拉角速度直接相加的依据。$\boldsymbol\omega$ 的 SI 单位为 $\mathrm{rad/s}$，方向由右手定则确定，换基点不改变它。

## 2. 欧拉角

刚体的取向由三个独立参数确定。欧拉角把任一取向拆成绕三个特定轴的依次转动：进动、章动与自转，三个角各有明确的几何意义；参数化的代价是出现坐标奇点。

!!! abstract "定义 2.1（欧拉角）"
    取惯性系 $Ox'y'z'$ 与本体系 $Oxyz$，两原点重合于定点 $O$，$z'$ 轴在惯性系中固定，$z$ 轴固连刚体；设 $z'$ 轴与 $z$ 轴不平行。两平面 $x'y'$ 与 $xy$ 的交线称**节线**，取单位矢量 $\hat{\boldsymbol n}=(\hat{\boldsymbol e}_{z'}\times\hat{\boldsymbol e}_z)/\sin\theta$。**进动角** $\varphi$ 是绕 $z'$ 轴从 $x'$ 量到 $\hat{\boldsymbol n}$ 的角；**章动角** $\theta$ 是 $z'$ 轴与 $z$ 轴的夹角；**自转角** $\psi$ 是绕 $z$ 轴从 $\hat{\boldsymbol n}$ 量到 $x$ 的角。$\varphi$ 与 $\psi$ 的正方向按右手定则确定，取值范围 $\varphi\in[0,2\pi)$、$\theta\in(0,\pi)$、$\psi\in[0,2\pi)$，三者合称**欧拉角**。

!!! abstract "定理 2.1（角速度的欧拉角分量）"
    在上述约定下，角速度为

    $$\boldsymbol\omega=\dot\varphi\,\hat{\boldsymbol e}_{z'}+\dot\theta\,\hat{\boldsymbol n}+\dot\psi\,\hat{\boldsymbol e}_z,$$

    其在本体系 $Oxyz$ 中的分量为

    $$\omega_x=\dot\varphi\sin\theta\sin\psi+\dot\theta\cos\psi,\qquad \omega_y=\dot\varphi\sin\theta\cos\psi-\dot\theta\sin\psi,\qquad \omega_z=\dot\varphi\cos\theta+\dot\psi.$$

??? note "证明"
    **要证**：上述分解式与三式。

    **已知**：（i）定理 1.1 后评注中的无穷小转动可加性；（ii）定义 2.1 的欧拉角与节线方向；（iii）本体系正交归一基 $\hat{\boldsymbol e}_x,\hat{\boldsymbol e}_y,\hat{\boldsymbol e}_z$，自转角 $\psi$ 从 $\hat{\boldsymbol n}$ 量到 $\hat{\boldsymbol e}_x$。

    **第一步（三个基本转动叠加）**：$\dot\varphi$ 绕 $\hat{\boldsymbol e}_{z'}$、$\dot\theta$ 绕 $\hat{\boldsymbol n}$、$\dot\psi$ 绕 $\hat{\boldsymbol e}_z$；在 $\mathrm dt$ 内均为无穷小转动，由（i）其角速度相加，得 $\boldsymbol\omega=\dot\varphi\hat{\boldsymbol e}_{z'}+\dot\theta\hat{\boldsymbol n}+\dot\psi\hat{\boldsymbol e}_z$。

    **第二步（节线与 $z'$ 轴的分量）**：由（iii）$\hat{\boldsymbol e}_x=\cos\psi\,\hat{\boldsymbol n}+\sin\psi(\hat{\boldsymbol e}_z\times\hat{\boldsymbol n})$，故 $\hat{\boldsymbol n}=\cos\psi\,\hat{\boldsymbol e}_x-\sin\psi\,\hat{\boldsymbol e}_y$，$\hat{\boldsymbol e}_z\times\hat{\boldsymbol n}=\sin\psi\,\hat{\boldsymbol e}_x+\cos\psi\,\hat{\boldsymbol e}_y$。又 $\hat{\boldsymbol e}_{z'}$ 在 $\hat{\boldsymbol e}_z$ 上的投影为 $\cos\theta$，垂直分量由 $\hat{\boldsymbol e}_{z'}\times\hat{\boldsymbol e}_z=\sin\theta\,\hat{\boldsymbol n}$ 确定为 $\sin\theta(\hat{\boldsymbol e}_{z}\times\hat{\boldsymbol n})$，故

    $$\hat{\boldsymbol e}_{z'}=\sin\theta\sin\psi\,\hat{\boldsymbol e}_x+\sin\theta\cos\psi\,\hat{\boldsymbol e}_y+\cos\theta\,\hat{\boldsymbol e}_z.$$

    **第三步（收集分量）**：将三轴表达式代入第一步，按 $\hat{\boldsymbol e}_x,\hat{\boldsymbol e}_y,\hat{\boldsymbol e}_z$ 的系数整理即得三式。

    **结论**：$\boldsymbol\omega$ 由欧拉角变化率按上述三式给出，三式称**欧拉运动学方程**。$\square$

反解得 $\dot\theta=\omega_x\cos\psi-\omega_y\sin\psi$、$\dot\varphi=(\omega_x\sin\psi+\omega_y\cos\psi)/\sin\theta$、$\dot\psi=\omega_z-\cot\theta\,(\omega_x\sin\psi+\omega_y\cos\psi)$。当 $\sin\theta=0$（$z$ 轴与 $z'$ 轴平行）时 $\dot\varphi$ 发散，这是欧拉角参数化的坐标奇点，不是物理奇点；$\dot\varphi,\dot\theta,\dot\psi$ 的单位均为 $\mathrm{rad/s}$。

## 3. 转动惯量张量

刚体对不同方向的转轴有不同的转动惯量，坐标轴不与主轴重合时角动量与角速度也不平行。把质量分布对定点 $O$ 的二阶矩写成张量，动能与角动量便可用统一的形式表示；本节给出这个张量及其主轴。

!!! abstract "定义 3.1（转动惯量张量）"
    设刚体绕定点 $O$ 转动，$Oxyz$ 为固连本体系，第 $\alpha$ 个质点质量为 $m_\alpha$、相对 $O$ 的位矢为 $\boldsymbol r_\alpha=(x_\alpha,y_\alpha,z_\alpha)$，$\delta_{ij}$ 为 Kronecker 符号。二阶张量

    $$I_{ij}=\sum_\alpha m_\alpha\left(\delta_{ij}r_\alpha^2-r_{\alpha i}r_{\alpha j}\right),\qquad i,j=x,y,z,$$

    称**转动惯量张量**；连续体取 $I_{ij}=\int_V\rho(\boldsymbol r)(\delta_{ij}r^2-r_ir_j)\,\mathrm dV$。对角元 $I_{xx}=\sum_\alpha m_\alpha(y_\alpha^2+z_\alpha^2)$ 等称对相应坐标轴的**转动惯量**，非对角元 $I_{xy}=-\sum_\alpha m_\alpha x_\alpha y_\alpha$ 称**惯量积**；$I_{ij}$ 的 SI 单位为 $\mathrm{kg\cdot m^2}$。

!!! abstract "定义 3.2（主惯性轴与主转动惯量）"
    由定义 3.1 的对称性，存在正交矩阵 $R$ 使 $R^{\mathsf T}IR=\operatorname{diag}(I_1,I_2,I_3)$（实对称矩阵的谱定理，见[内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)）。使所有惯量积为零的三个相互垂直的方向称**主惯性轴**，相应的对角元 $I_k$ 称**主转动惯量**；在主轴系中 $I_{ij}=I_i\delta_{ij}$，且由定义 3.1 有 $I_k\ge0$。

!!! abstract "定理 3.1（动能与角动量的张量形式）"
    在 $Oxyz$ 中绕定点 $O$ 转动时，刚体的转动动能与关于 $O$ 的角动量（本页以 $\boldsymbol L$ 记角动量）为

    $$T=\frac12\sum_{i,j}I_{ij}\omega_i\omega_j=\frac12\boldsymbol\omega^{\mathsf T}I\boldsymbol\omega,\qquad \boldsymbol L=I\boldsymbol\omega,$$

    其中 $I$ 是以 $I_{ij}$ 为矩阵元的惯量矩阵。

??? note "证明"
    **要证**：$T=\frac12\boldsymbol\omega^{\mathsf T}I\boldsymbol\omega$ 与 $\boldsymbol L=I\boldsymbol\omega$。

    **已知**：（i）定点转动时 $\boldsymbol v_\alpha=\boldsymbol\omega\times\boldsymbol r_\alpha$（定理 1.1）；（ii）矢量恒等式 $(\boldsymbol a\times\boldsymbol b)^2=a^2b^2-(\boldsymbol a\cdot\boldsymbol b)^2$ 与 $\boldsymbol a\times(\boldsymbol b\times\boldsymbol c)=\boldsymbol b(\boldsymbol a\cdot\boldsymbol c)-\boldsymbol c(\boldsymbol a\cdot\boldsymbol b)$；（iii）定义 3.1。

    **第一步（展开动能）**：由（i）（ii）

    $$T=\frac12\sum_\alpha m_\alpha(\boldsymbol\omega\times\boldsymbol r_\alpha)^2=\frac12\sum_\alpha m_\alpha\left(|\boldsymbol\omega|^2r_\alpha^2-(\boldsymbol\omega\cdot\boldsymbol r_\alpha)^2\right).$$

    **第二步（提取 $\omega_i\omega_j$）**：$|\boldsymbol\omega|^2r_\alpha^2-(\boldsymbol\omega\cdot\boldsymbol r_\alpha)^2=\sum_{i,j}\omega_i\omega_j(\delta_{ij}r_\alpha^2-r_{\alpha i}r_{\alpha j})$，交换求和次序并用（iii）得 $T=\frac12\sum_{i,j}I_{ij}\omega_i\omega_j$。

    **第三步（角动量）**：由（i）（ii）$\boldsymbol L=\sum_\alpha m_\alpha\boldsymbol r_\alpha\times(\boldsymbol\omega\times\boldsymbol r_\alpha)=\sum_\alpha m_\alpha\left(r_\alpha^2\boldsymbol\omega-\boldsymbol r_\alpha(\boldsymbol r_\alpha\cdot\boldsymbol\omega)\right)$，其第 $i$ 分量为 $\sum_\alpha m_\alpha\sum_j(\delta_{ij}r_\alpha^2-r_{\alpha i}r_{\alpha j})\omega_j=\sum_jI_{ij}\omega_j$。

    **结论**：$T$ 是 $\boldsymbol\omega$ 的二次型，$\boldsymbol L$ 由 $I$ 线性作用在 $\boldsymbol\omega$ 上。$\square$

!!! abstract "定理 3.2（平行轴定理）"
    设 $C$ 为质心，$Q$ 为任一点，$\boldsymbol a=\boldsymbol r_C-\boldsymbol r_Q$，$M=\sum_\alpha m_\alpha$。则关于 $Q$ 的惯量张量与关于 $C$ 的惯量张量满足

    $$I^{(Q)}_{ij}=I^{(C)}_{ij}+M\left(a^2\delta_{ij}-a_ia_j\right);$$

    对任意单位矢量 $\hat{\boldsymbol n}$，绕过 $Q$ 沿 $\hat{\boldsymbol n}$ 的轴的转动惯量为

    $$I_Q(\hat{\boldsymbol n})=I_C(\hat{\boldsymbol n})+Md^2,$$

    其中 $d$ 为质心到该轴的垂直距离。

??? note "证明"
    **要证**：张量式与标量式。

    **已知**：（i）$\boldsymbol r_\alpha-\boldsymbol r_Q=\boldsymbol a+\boldsymbol\rho_\alpha$，$\boldsymbol\rho_\alpha=\boldsymbol r_\alpha-\boldsymbol r_C$；（ii）质心定义 $\sum_\alpha m_\alpha\boldsymbol\rho_\alpha=0$；（iii）定义 3.1 与 $I_Q(\hat{\boldsymbol n})=\hat{\boldsymbol n}^{\mathsf T}I^{(Q)}\hat{\boldsymbol n}$。

    **第一步（代入定义并消去交叉项）**：将（i）代入 $I^{(Q)}_{ij}=\sum_\alpha m_\alpha[\delta_{ij}|\boldsymbol a+\boldsymbol\rho_\alpha|^2-(a_i+\rho_{\alpha i})(a_j+\rho_{\alpha j})]$，分解为 $\sum_\alpha m_\alpha(\delta_{ij}\rho_\alpha^2-\rho_{\alpha i}\rho_{\alpha j})=I^{(C)}_{ij}$、$M(\delta_{ij}a^2-a_ia_j)$ 与含 $\sum_\alpha m_\alpha\boldsymbol\rho_\alpha$ 的交叉项；由（ii）交叉项为零，得张量式。

    **第二步（缩并成标量）**：由（iii）$I_Q(\hat{\boldsymbol n})=I_C(\hat{\boldsymbol n})+M[a^2-(\boldsymbol a\cdot\hat{\boldsymbol n})^2]$，而 $a^2-(\boldsymbol a\cdot\hat{\boldsymbol n})^2=|\boldsymbol a-\hat{\boldsymbol n}(\hat{\boldsymbol n}\cdot\boldsymbol a)|^2=d^2$，其中 $d$ 为 $C$ 到该轴的垂直距离。

    **结论**：$I^{(Q)}_{ij}=I^{(C)}_{ij}+M(a^2\delta_{ij}-a_ia_j)$，绕质心轴的转动惯量最小。$\square$

刚体的对称轴、旋转对称轴以及对称面的法线都是主惯性轴；薄板位于 $xy$ 平面内时，因 $z_\alpha=0$，有 $I_z=I_{xx}+I_{yy}$（垂直轴定理）。方程 $\boldsymbol r^{\mathsf T}I\boldsymbol r=1$ 给出**惯量椭球**，沿单位矢量 $\hat{\boldsymbol n}$ 的半轴长为 $1/\sqrt{I(\hat{\boldsymbol n})}$，其中 $I(\hat{\boldsymbol n})=\hat{\boldsymbol n}^{\mathsf T}I\hat{\boldsymbol n}$。

## 4. 刚体欧拉方程

角动量定理在惯性系中形式简单，但惯量张量只在本体系中是常矩阵：刚体转动时，本体基矢本身也在改变方向。把惯性系中的时间导数拆成本体变化率与基矢转动带来的部分，就能在主轴系中写出只含三个主转动惯量的运动方程。

!!! abstract "定义 4.1（本体主轴系与外力矩）"
    取定点 $O$ 为原点，本体系 $Oxyz$ 的三个轴沿主惯性轴，主转动惯量 $I_1,I_2,I_3$ 分别对应 $x,y,z$ 轴；角速度 $\boldsymbol\omega=(\omega_x,\omega_y,\omega_z)$，由定理 3.1 关于 $O$ 的角动量为 $\boldsymbol L=(I_1\omega_x,I_2\omega_y,I_3\omega_z)$。外力对 $O$ 的合力矩记为 $\boldsymbol N=(N_x,N_y,N_z)$，各分量按右手定则取正。

!!! abstract "定理 4.1（刚体欧拉方程）"
    在上述主轴系中，刚体绕定点 $O$ 运动、外力矩为 $\boldsymbol N$ 时，角速度分量满足

    $$I_1\dot\omega_x-(I_2-I_3)\omega_y\omega_z=N_x,\qquad I_2\dot\omega_y-(I_3-I_1)\omega_z\omega_x=N_y,\qquad I_3\dot\omega_z-(I_1-I_2)\omega_x\omega_y=N_z.$$

??? note "推导（角动量定理 → 刚体欧拉方程）"
    **要证**：上述三式。

    **已知**：（i）惯性系中角动量定理 $\mathrm d\boldsymbol L/\mathrm dt=\boldsymbol N$；（ii）本体基矢随刚体转动，$\mathrm d\hat{\boldsymbol e}_i/\mathrm dt=\boldsymbol\omega\times\hat{\boldsymbol e}_i$；（iii）主轴系中 $I_{ij}=I_i\delta_{ij}$（定义 3.2），故 $\boldsymbol L=(I_1\omega_x,I_2\omega_y,I_3\omega_z)$（定理 3.1）。

    **第一步（换到本体系求导）**：写 $\boldsymbol L=L_x\hat{\boldsymbol e}_x+L_y\hat{\boldsymbol e}_y+L_z\hat{\boldsymbol e}_z$，由（ii）得 $\dot{\boldsymbol L}=\dot L_x\hat{\boldsymbol e}_x+\dot L_y\hat{\boldsymbol e}_y+\dot L_z\hat{\boldsymbol e}_z+\boldsymbol\omega\times\boldsymbol L$。

    **第二步（计算 $x$ 分量）**：由（iii）$\dot L_x=I_1\dot\omega_x$，而 $(\boldsymbol\omega\times\boldsymbol L)_x=\omega_yI_3\omega_z-\omega_zI_2\omega_y=-(I_2-I_3)\omega_y\omega_z$；代入（i）的 $x$ 分量即得第一式。

    **第三步（循环置换）**：对 $(x,y,z)$ 与 $(1,2,3)$ 作循环置换，得另外两式。

    **结论**：三式即**刚体欧拉方程**；方程只通过 $I_1,I_2,I_3$ 依赖刚体，与刚体的具体形状无关。$\square$

欧拉方程（3 个一阶方程）与欧拉运动学方程（定理 2.1 的 3 个关系）共 6 个方程；实用上先由欧拉方程解出 $\boldsymbol\omega(t)$，再用运动学方程积分出 $\varphi,\theta,\psi$。方程中 $I_i\dot\omega_i$ 与 $I_i\omega_j\omega_k$ 的量纲都是 $\mathrm{kg\cdot m^2/s^2}=\mathrm{N\cdot m}$，与力矩 $N_i$ 一致。由于只含主转动惯量，主转动惯量相同的刚体在相同外力矩下转动完全相同。

## 5. 对称陀螺与主轴稳定性

外力矩为零时，绕任一主轴的匀速转动都是自由刚体的稳态解，但只有绕最大或最小主转动惯量主轴的转动能抵抗小扰动。轴对称刚体（对称陀螺）的自由转动则表现为横向角速度绕对称轴的匀速进动；以下先区分定点转动的两类标准情形，再给出稳定性判据。

!!! abstract "定义 5.1（对称陀螺与欧拉、拉格朗日情形）"
    若刚体有旋转对称轴 $Oz$，定点 $O$ 与质心 $C$ 都在 $Oz$ 上，且关于 $O$ 的主转动惯量满足 $I_1=I_2=I_\perp\ne I_3$，称**对称陀螺**；$I_3$ 为极轴 $Oz$ 的转动惯量，$I_\perp$ 为赤道转动惯量。外力矩 $\boldsymbol N=0$ 的定点转动称**欧拉情形**；在均匀重力场中 $O$ 固定、重力对 $O$ 有力矩而其余外力矩可忽略的情形称**拉格朗日情形**。

!!! abstract "定理 5.1（自由刚体绕主轴的稳定性）"
    设 $\boldsymbol N=0$、刚体绕定点 $O$ 自由转动，$\boldsymbol\omega_0=(\Omega,0,0)$（$\Omega\ne0$）是绕 $x$ 轴的稳态解。在线性化意义下，小扰动保持有界当且仅当 $I_1$ 是 $I_1,I_2,I_3$ 中的最大或最小者；若 $I_1$ 严格介于 $I_2$ 与 $I_3$ 之间，则扰动指数增长，转动不稳定。

??? note "证明"
    **要证**：当且仅当 $(I_1-I_3)(I_1-I_2)>0$ 时小扰动有界，否则指数增长。

    **已知**：（i）定理 4.1 且 $\boldsymbol N=0$；（ii）令 $\omega_x=\Omega+\delta_1$、$\omega_y=\delta_2$、$\omega_z=\delta_3$，保留到 $\delta$ 的一阶项；（iii）$\ddot x=-kx$ 的解有界当且仅当 $k>0$。

    **第一步（线性化）**：代入欧拉方程并略去 $\delta$ 的二阶项，得 $\dot\delta_1=0$ 以及

    $$I_2\dot\delta_2=(I_3-I_1)\Omega\delta_3,\qquad I_3\dot\delta_3=(I_1-I_2)\Omega\delta_2.$$

    **第二步（消元成单个二阶方程）**：对第一式求导并代入第二式，得 $\ddot\delta_2=-k\delta_2$，其中

    $$k=\frac{(I_1-I_3)(I_1-I_2)}{I_2I_3}\Omega^2.$$

    **第三步（判据）**：若 $(I_1-I_3)(I_1-I_2)>0$，则 $k>0$，$\delta_2,\delta_3$ 以角频率 $\sqrt k$ 作简谐振动，扰动有界；若 $I_1$ 介于 $I_2$ 与 $I_3$ 之间，则 $k<0$，解含 $\mathrm e^{\pm\sqrt{|k|}t}$，任意非零扰动都会放大。

    **结论**：自由刚体只能稳定地绕最大或最小主转动惯量主轴转动，绕中间轴不稳定。$\square$

对自由对称陀螺（$I_1=I_2=I_\perp$），定理 4.1 给出 $\dot\omega_z=0$；横向角速度以角频率 $\Omega_0=\omega_z(I_3-I_\perp)/I_\perp$ 绕 $z$ 轴匀速转动，这一运动称**本体进动**。由于 $\boldsymbol L=(I_\perp\omega_x,I_\perp\omega_y,I_3\omega_z)$ 一般不与 $\boldsymbol\omega$ 平行，$\boldsymbol\omega$ 在惯性系中绕 $\boldsymbol L$ 画圆锥、在本体系中绕 $z$ 轴画圆锥。拉格朗日情形有三个守恒量（能量、$L_{z'}$ 与 $L_z$，均为角动量分量），一般表现为章动叠加进动；章动角 $\theta$ 恒定时称**规则进动**。稳定性判据中 $k$ 的单位为 $\mathrm{s^{-2}}$，与 $\Omega^2$ 一致。

## 例题

!!! example "例 3.1（长方体的惯量张量与主轴）"
    均匀长方体质量 $M$、边长 $a,b,c$，取质心 $C$ 为原点、三条棱为坐标轴。求关于 $C$ 的惯量张量与主转动惯量，并验证薄板极限 $c\to0$ 下的垂直轴关系。

??? note "解答"
    取质心 $C$ 为原点，三条棱分别沿 $x,y,z$ 轴正方向。由定义 3.1，$I_{xx}=\rho\int_V(y^2+z^2)\,\mathrm dV$；均匀矩形截面对 $y^2$ 的积分只与边长 $b$ 有关，同理

    $$I_{xx}=\frac{M}{12}(b^2+c^2),\qquad I_{yy}=\frac{M}{12}(a^2+c^2),\qquad I_{zz}=\frac{M}{12}(a^2+b^2).$$

    非对角元如 $I_{xy}=-\rho\int_Vxy\,\mathrm dV$：被积函数对 $x$ 为奇函数，积分区域关于 $x=0$ 对称，故 $I_{xy}=0$，其余同理。因此坐标轴即主惯性轴，三个对角元即主转动惯量。$c\to0$ 时 $I_{zz}=\frac{M}{12}(a^2+b^2)=I_{xx}+I_{yy}$，即薄板的垂直轴关系；$a=b=c$ 时三个主转动惯量均为 $Ma^2/6$，惯量张量为数量矩阵，过质心的任意方向都是主惯性轴。量纲核对：$I_{ij}$ 的各项量纲均为 $ML^2$，即 $\mathrm{kg\cdot m^2}$。

!!! example "例 4.1（对称刚体的自由转动）"
    设刚体关于 $z$ 轴对称（$I_1=I_2=I_\perp\ne I_3$），在惯性系中绕定点 $O$ 自由转动（$\boldsymbol N=0$），初始 $\omega_z=\Omega_3\ne0$。证明 $\omega_z$ 恒定，横向角速度的大小不变、方向以角频率 $\Omega_0=\Omega_3(I_3-I_\perp)/I_\perp$ 匀速转动，并说明 $\boldsymbol L$ 与 $\boldsymbol\omega$ 一般不平行。

??? note "解答"
    取惯性系 $Ox'y'z'$ 与本体主轴系 $Oxyz$，原点重合于定点 $O$，$z$ 轴为对称轴；规定绕 $z$ 轴的正方向按右手定则，$\Omega_3>0$ 时取正。由定理 4.1 且 $\boldsymbol N=0$：

    $$I_3\dot\omega_z=(I_1-I_2)\omega_x\omega_y=0,$$

    故 $\omega_z=\Omega_3$ 恒定；另外两式化为

    $$I_\perp\dot\omega_x=(I_\perp-I_3)\Omega_3\omega_y,\qquad I_\perp\dot\omega_y=(I_3-I_\perp)\Omega_3\omega_x.$$

    令 $w=\omega_x+\mathrm i\omega_y$，两式合并为 $\dot w=\mathrm i\Omega_0w$，故 $w(t)=w(0)\mathrm e^{\mathrm i\Omega_0t}$：横向角速度大小不变，方向以 $\Omega_0$ 匀速转动。又 $\boldsymbol L=(I_\perp\omega_x,I_\perp\omega_y,I_3\Omega_3)$，只有 $\omega_x=\omega_y=0$ 或 $I_3=I_\perp$ 时才有 $\boldsymbol L\parallel\boldsymbol\omega$，一般两者不平行；因 $\boldsymbol N=0$ 时 $\boldsymbol L$ 在惯性系中固定，$\boldsymbol\omega$ 在惯性系中绕 $\boldsymbol L$ 画圆锥、在本体系中绕 $\hat{\boldsymbol e}_z$ 画圆锥。量纲核对：$\Omega_0$ 与 $\Omega_3$ 同为 $\mathrm{rad/s}$；当 $I_3\to I_\perp$ 时 $\Omega_0\to0$，退化为球对称刚体，$\boldsymbol L$ 与 $\boldsymbol\omega$ 总是平行。

## 习题

1. 用定理 1.1 证明：刚体上任意两点 $P,Q$ 满足 $(\boldsymbol v_P-\boldsymbol v_Q)\cdot(\boldsymbol r_P-\boldsymbol r_Q)=0$，并说明它与「两点距离不变」等价。
2. 均匀细杆长 $l$、质量 $M$，一端固连于原点 $O$，与 $z$ 轴成 $\theta$ 角并位于 $xz$ 平面内。求关于 $O$ 的惯量张量、主转动惯量，以及绕杆本身的转动惯量。
3. 用定理 4.1 证明：当 $\boldsymbol N=0$ 时，刚体的转动动能 $T$ 与 $|\boldsymbol L|^2$ 都守恒，并说明为什么这两个守恒量不能排除定理 5.1 中绕中间轴的稳态解。

??? note "习题答案"
    **1.** 由定理 1.1，$\boldsymbol v_P-\boldsymbol v_Q=\boldsymbol\omega\times(\boldsymbol r_P-\boldsymbol r_Q)$，故点积为 $(\boldsymbol\omega\times\boldsymbol R)\cdot\boldsymbol R=0$（$\boldsymbol R=\boldsymbol r_P-\boldsymbol r_Q$，混合积中有两行相同）。反之，记 $\boldsymbol R=\boldsymbol r_P-\boldsymbol r_Q$，则 $\frac{\mathrm d}{\mathrm dt}|\boldsymbol R|^2=2\boldsymbol R\cdot\dot{\boldsymbol R}=0$，即长度不变。可见刚体的几何约束等价于相对速度垂直于相对位矢。

    **2.** 杆上距 $O$ 为 $s$ 处取体元 $\mathrm dm=\frac{M}{l}\mathrm ds$，位矢 $\boldsymbol s=s(\sin\theta,0,\cos\theta)$。由定义 3.1，$I_{ij}=\frac{M}{l}\int_0^ls^2\mathrm ds\,(\delta_{ij}-u_iu_j)$，$\boldsymbol u=(\sin\theta,0,\cos\theta)$，故

    $$I_{xx}=\frac{Ml^2}{3}\cos^2\theta,\quad I_{yy}=\frac{Ml^2}{3},\quad I_{zz}=\frac{Ml^2}{3}\sin^2\theta,\quad I_{xz}=-\frac{Ml^2}{3}\sin\theta\cos\theta,$$

    其余分量为零。特征方向为 $\hat{\boldsymbol e}_y$（特征值 $\frac{Ml^2}{3}$）、$\boldsymbol u$（特征值 $0$）以及与二者垂直的 $\boldsymbol u_\perp=(\cos\theta,0,-\sin\theta)$（特征值 $\frac{Ml^2}{3}$），与定义 3.2 一致。绕杆的转动惯量为 $\boldsymbol u^{\mathsf T}I\boldsymbol u=0$，因为杆上每点到杆轴的距离为零。量纲核对：各分量均为 $ML^2$。

    **3.** 记 $T=\frac12\sum_iI_i\omega_i^2$，由定理 4.1（$\boldsymbol N=0$）有 $I_1\dot\omega_1=(I_2-I_3)\omega_2\omega_3$ 及其轮换，于是

    $$\dot T=\sum_iI_i\omega_i\dot\omega_i=\omega_1\omega_2\omega_3[(I_2-I_3)+(I_3-I_1)+(I_1-I_2)]=0.$$

    同法可得 $\frac{\mathrm d}{\mathrm dt}\sum_iI_i^2\omega_i^2=2\omega_1\omega_2\omega_3[I_1(I_2-I_3)+I_2(I_3-I_1)+I_3(I_1-I_2)]=0$，而 $\sum_iI_i^2\omega_i^2=|\boldsymbol L|^2$。这两个守恒量只给出两个与 $\boldsymbol\omega$ 有关的等式，绕中间轴的稳态解 $\boldsymbol\omega=(0,\Omega,0)$ 完全满足它们；不稳定是扰动沿「能量面与角动量球交线」上的指数方向增长的结果，与守恒量并不矛盾。

## 相关页面

- [点的运动学与刚体运动学](kinematics.md)：速度场、刚体运动分解与运动合成，是本页角速度与欧拉角的基础。
- [动力学基本定理：动量、动量矩与动能](dynamics-theorems.md)：把转动惯量与角动量定理用于定轴转动、平面运动与动能计算。
- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：把欧拉角当作三个广义坐标，用拉格朗日方程重新建立刚体动力学。
- [内积空间与谱定理](../../math/linear-algebra/axler-inner-product.md)：实对称矩阵的正交对角化，是主惯性轴与主转动惯量存在的数学依据。
- [物理](../index.md)：本模块的总入口与阅读顺序。
