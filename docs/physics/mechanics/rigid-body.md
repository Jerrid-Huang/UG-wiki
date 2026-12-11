# 刚体运动学与定点转动

刚体是约束最强的质点系：任意两点的距离固定，$3N$ 个坐标被压到只剩 6 个。本页先把位形的描述理清——角速度、欧拉角与欧拉运动学方程，再把「转动的质量」写成转动惯量张量，最后由角动量定理得到欧拉方程，并用它判断自由刚体绕主轴转动的稳定性。前置是矢量代数、微积分与实对称矩阵的对角化。

!!! tip "前置与后续"
    - 前置：[物理](../index.md) 中的矢量运算与牛顿定律；实对称矩阵的[特征值与谱定理](../../math/linear-algebra/axler-eigenvalues.md)。
    - 后续：[拉格朗日力学与哈密顿正则形式](analytical-mechanics.md) 把欧拉角当作三个广义坐标，是建立刚体动力学方程的第二条路；[角动量与对称性](../qm/angular-momentum.md) 是本页角动量代数的量子版本。

## 1. 刚体、自由度与角速度

刚体有两种等价的刻画：写出 $3N-6$ 个约束方程，或者说「位形 $=$ 一个平移矢量加一个正交矩阵」。后者更适合求速度，因为它把平动与转动彻底分开，并把「转动」压缩成一个矢量 $\boldsymbol\omega$。

!!! abstract "定义 1.1（刚体与自由度）"
    若 $N$ 个质点满足 $|\mathbf r_\alpha-\mathbf r_\beta|=d_{\alpha\beta}$ 对一切 $\alpha,\beta$ 恒成立（$d_{\alpha\beta}$ 为常数），称该系统为**刚体**。$N\ge3$ 且不共线时独立约束数为 $3N-6$，故刚体有 6 个自由度：3 个定位某一点，3 个定取向。若再固定一点，只剩 3 个自由度，称**定点转动**；若转轴也固定，则只剩 1 个自由度。

!!! abstract "定理 1.1（沙勒定理与速度场）"
    任一刚体位移可分解为随任意基点 $C$ 的平动与绕 $C$ 的转动。存在唯一矢量 $\boldsymbol\omega(t)$（**角速度**），使刚体上任一点 $P$ 的速度为

    $$\mathbf v_P=\mathbf v_C+\boldsymbol\omega\times(\mathbf r_P-\mathbf r_C).$$

    定点转动时 $\mathbf v_C=0$，得 $\mathbf v_P=\boldsymbol\omega\times\mathbf r_P$，且 $\boldsymbol\omega$ 沿瞬时转轴。

??? note "证明"
    **要证**：存在 $\boldsymbol\omega$ 使上式成立，且 $\boldsymbol\omega$ 与基点的选取无关。

    **已知**：（i）刚体各点在本体系中的位矢 $\boldsymbol\rho_\alpha$ 与 $t$ 无关；（ii）惯性系中的位矢 $\mathbf r_\alpha=\mathbf r_C+R\boldsymbol\rho_\alpha$，其中 $R(t)$ 是正交矩阵，$RR^{\mathsf T}=\mathbb 1$；（iii）三维反对称矩阵可以用矢量写成分量形式（第 3 步验算）。

    **第一步（对时间求导）**：由（i）$\boldsymbol\rho_\alpha$ 是常矢量，于是

    $$\mathbf v_\alpha=\dot{\mathbf r}_C+\dot R\boldsymbol\rho_\alpha=\mathbf v_C+\dot RR^{\mathsf T}(\mathbf r_\alpha-\mathbf r_C),$$

    这里用（ii）把 $\boldsymbol\rho_\alpha$ 换回 $R^{\mathsf T}(\mathbf r_\alpha-\mathbf r_C)$。

    **第二步（$\dot RR^{\mathsf T}$ 反对称）**：对 $RR^{\mathsf T}=\mathbb 1$ 求导得 $\dot RR^{\mathsf T}+R\dot R^{\mathsf T}=0$；又 $R\dot R^{\mathsf T}=(\dot RR^{\mathsf T})^{\mathsf T}$，故 $A=\dot RR^{\mathsf T}$ 满足 $A^{\mathsf T}=-A$。

    **第三步（把反对称矩阵写成叉积）**：取 $\omega_1=A_{32}$、$\omega_2=A_{13}$、$\omega_3=A_{21}$，则 $A_{jk}=-\epsilon_{jkl}\omega_l$，逐分量验算得 $A\mathbf x=\boldsymbol\omega\times\mathbf x$。例如第一分量为 $A_{12}x_2+A_{13}x_3=-\omega_3x_2+\omega_2x_3=(\boldsymbol\omega\times\mathbf x)_1$。

    **第四步（基点无关）**：换基点 $C'$ 时应得 $\mathbf v_P=\mathbf v_{C'}+\boldsymbol\omega'\times(\mathbf r_P-\mathbf r_{C'})$；同时把第一式中的 $\mathbf v_{C'}=\mathbf v_C+\boldsymbol\omega\times(\mathbf r_{C'}-\mathbf r_C)$ 代入，两种写法相减得 $(\boldsymbol\omega-\boldsymbol\omega')\times(\mathbf r_P-\mathbf r_{C'})=0$。因刚性允许 $P$ 取任意方向且长度不变，只能 $\boldsymbol\omega'=\boldsymbol\omega$。

    **结论**：速度场由 $\mathbf v_C$ 与 $\boldsymbol\omega$ 唯一决定，式中的 $\boldsymbol\omega$ 就是角速度。$\square$

有限转动不是矢量。绕 $x$ 轴转 $90^\circ$ 再绕 $y$ 轴转 $90^\circ$，与反序的结果不同，因此「转角」不能当矢量相加。但**无穷小**转动可以：若 $R_i=\mathbb 1+\varepsilon A_i$（$A_i$ 反对称），则

$$R_3R_2R_1=\mathbb 1+\varepsilon(A_1+A_2+A_3)+O(\varepsilon^2),$$

一阶项只看到三个角速度之和。这正是下一节把三个欧拉角速度直接相加的依据，也是「角速度是矢量」而「有限转角不是矢量」的分界线。

## 2. 欧拉角与欧拉运动学方程

取向是转动群 $SO(3)$ 的元素，需要 3 个参数。欧拉角把任一取向拆成绕三个特定轴的依次转动，代价是参数化存在奇点，好处是三个角各有清楚的物理意义。

!!! abstract "定义 2.1（欧拉角）"
    取惯性系 $Ox'y'z'$ 与本体系 $Oxyz$，要求 $z'$ 轴与 $z$ 轴不平行、$x'y'$ 平面与 $xy$ 平面不重合。**节线** $\mathbf n$ 是 $\hat{\mathbf z}'\times\hat{\mathbf z}$ 方向的单位矢量，同时垂直于两平面。令**进动角** $\varphi$ 为绕 $z'$ 轴从 $x'$ 量到 $\mathbf n$ 的角，**章动角** $\theta$ 为 $z'$ 轴与 $z$ 轴的夹角，**自转角** $\psi$ 为绕 $z$ 轴从 $\mathbf n$ 量到 $x$ 的角，取值 $\varphi\in[0,2\pi)$、$\theta\in(0,\pi)$、$\psi\in[0,2\pi)$。三者合称**欧拉角**。

!!! abstract "定理 2.1（角速度的欧拉角分量）"
    角速度是三个基本转动之和 $\boldsymbol\omega=\dot\varphi\,\hat{\mathbf z}'+\dot\theta\,\mathbf n+\dot\psi\,\hat{\mathbf z}$，其在本体系中的分量为

    $$\omega_x=\dot\varphi\sin\theta\sin\psi+\dot\theta\cos\psi,\qquad \omega_y=\dot\varphi\sin\theta\cos\psi-\dot\theta\sin\psi,\qquad \omega_z=\dot\varphi\cos\theta+\dot\psi.$$

??? note "证明"
    **要证**：上述三式。

    **已知**：（i）第 1 节末的「无穷小转动可相加」，即复合的瞬时角速度等于各瞬时角速度之和；（ii）定义 2.1 中 $\hat{\mathbf z}'$、$\mathbf n$、$\hat{\mathbf z}$ 的几何含义与 $\theta$ 的含义；（iii）本体系正交归一基 $\hat{\mathbf x},\hat{\mathbf y},\hat{\mathbf z}$，其中 $\psi$ 是绕 $\hat{\mathbf z}$ 从 $\mathbf n$ 量到 $\hat{\mathbf x}$ 的角。

    **第一步（三个基本转动叠加）**：$\dot\varphi$ 的转动绕 $\hat{\mathbf z}'$、$\dot\theta$ 的转动绕节线 $\mathbf n$、$\dot\psi$ 的转动绕 $\hat{\mathbf z}$；在 $\mathrm dt$ 内三者都是无穷小转动，由（i）其角速度相加，得 $\boldsymbol\omega=\dot\varphi\hat{\mathbf z}'+\dot\theta\mathbf n+\dot\psi\hat{\mathbf z}$。

    **第二步（把三个轴用本体系表示）**：由（iii）$\hat{\mathbf x}=\cos\psi\,\mathbf n+\sin\psi\,(\hat{\mathbf z}\times\mathbf n)$，解出

    $$\mathbf n=\cos\psi\,\hat{\mathbf x}-\sin\psi\,\hat{\mathbf y},$$

    再由右手规则得 $\hat{\mathbf z}\times\mathbf n=\sin\psi\,\hat{\mathbf x}+\cos\psi\,\hat{\mathbf y}$。又 $\hat{\mathbf z}'$ 在 $\hat{\mathbf z}$ 上的投影为 $\cos\theta$，在垂直于 $\hat{\mathbf z}$ 的平面内的投影长为 $\sin\theta$，方向由 $\hat{\mathbf z}'\times\hat{\mathbf z}=\sin\theta\,\mathbf n$ 确定为 $\hat{\mathbf z}\times\mathbf n$，故

    $$\hat{\mathbf z}'=\sin\theta\sin\psi\,\hat{\mathbf x}+\sin\theta\cos\psi\,\hat{\mathbf y}+\cos\theta\,\hat{\mathbf z}.$$

    **第三步（按分量收集）**：把 $\hat{\mathbf z}'$、$\mathbf n$、$\hat{\mathbf z}$ 的分量分别乘 $\dot\varphi$、$\dot\theta$、$\dot\psi$ 后相加，$\hat{\mathbf x}$、$\hat{\mathbf y}$、$\hat{\mathbf z}$ 的系数就是三式。

    **结论**：三式称**欧拉运动学方程**，它们把角速度与三个欧拉角的变化率联系起来。$\square$

反解给出 $\dot\theta=\omega_x\cos\psi-\omega_y\sin\psi$、$\dot\varphi=(\omega_x\sin\psi+\omega_y\cos\psi)/\sin\theta$、$\dot\psi=\omega_z-\cot\theta\,(\omega_x\sin\psi+\omega_y\cos\psi)$。当 $\sin\theta=0$（自转轴与 $z'$ 轴平行）时 $\dot\varphi$ 发散：这是参数化的坐标奇点（与万向节死锁同源），不是物理奇点。在惯性系中求分量时，把两个坐标系「互换角色」，只需作替换 $\varphi\to-\psi$、$\theta\to-\theta$、$\psi\to-\varphi$。

## 3. 转动惯量与惯量张量

定点转动只需要转动惯量这一个标量吗？不够：刚体对不同方向的转轴有不同的「惯性」，而这些数值之间还通过惯量积耦合。把它们装成一个二阶张量，动能与角动量都变成一次矩阵乘法。

!!! abstract "定义 3.1（转动惯量张量）"
    设刚体绕定点 $O$ 转动，第 $\alpha$ 个质点质量 $m_\alpha$、相对 $O$ 的位矢 $\mathbf r_\alpha$。二阶张量

    $$I_{ij}=\sum_\alpha m_\alpha\big(\delta_{ij}r_\alpha^2-r_{\alpha i}r_{\alpha j}\big)$$

    称**转动惯量张量**（连续体取 $I_{ij}=\int_V\rho(\mathbf r)(\delta_{ij}r^2-r_ir_j)\,\mathrm dV$）。对角元 $I_{xx}=\sum_\alpha m_\alpha(y_\alpha^2+z_\alpha^2)$ 等称**转动惯量**，非对角元 $I_{xy}=-\sum_\alpha m_\alpha x_\alpha y_\alpha$ 称**惯量积**。

!!! abstract "定理 3.1（动能与角动量的张量形式）"
    对绕定点 $O$ 的转动，$T=\frac12\sum_{ij}I_{ij}\omega_i\omega_j=\frac12\boldsymbol\omega^{\mathsf T}I\boldsymbol\omega$，且关于 $O$ 的角动量为 $\mathbf L=I\boldsymbol\omega$。

??? note "证明"
    **要证**：$T=\frac12\boldsymbol\omega^{\mathsf T}I\boldsymbol\omega$ 与 $\mathbf L=I\boldsymbol\omega$。

    **已知**：（i）$\mathbf v_\alpha=\boldsymbol\omega\times\mathbf r_\alpha$（定理 1.1）；（ii）矢量恒等式 $(\mathbf a\times\mathbf b)^2=a^2b^2-(\mathbf a\cdot\mathbf b)^2$ 与 $\mathbf a\times(\mathbf b\times\mathbf c)=\mathbf b(\mathbf a\cdot\mathbf c)-\mathbf c(\mathbf a\cdot\mathbf b)$；（iii）定义 3.1。

    **第一步（展开动能）**：由（i）（ii）

    $$T=\tfrac12\sum_\alpha m_\alpha(\boldsymbol\omega\times\mathbf r_\alpha)^2=\tfrac12\sum_\alpha m_\alpha\big(\omega^2r_\alpha^2-(\boldsymbol\omega\cdot\mathbf r_\alpha)^2\big).$$

    **第二步（提取 $\omega_i\omega_j$）**：$\omega^2r_\alpha^2-(\boldsymbol\omega\cdot\mathbf r_\alpha)^2=\sum_{ij}\omega_i\omega_j\big(\delta_{ij}r_\alpha^2-r_{\alpha i}r_{\alpha j}\big)$，交换求和次序并用（iii），得 $T=\frac12\sum_{ij}I_{ij}\omega_i\omega_j$。

    **第三步（角动量）**：由（i）（ii）$\mathbf L=\sum_\alpha m_\alpha\mathbf r_\alpha\times(\boldsymbol\omega\times\mathbf r_\alpha)=\sum_\alpha m_\alpha\big(r_\alpha^2\boldsymbol\omega-\mathbf r_\alpha(\mathbf r_\alpha\cdot\boldsymbol\omega)\big)$，其第 $i$ 分量为 $\sum_\alpha m_\alpha\sum_j\big(\delta_{ij}r_\alpha^2-r_{\alpha i}r_{\alpha j}\big)\omega_j=\sum_j I_{ij}\omega_j$。

    **结论**：$T$ 是 $\boldsymbol\omega$ 的二次型，$\mathbf L$ 由 $I$ 线性作用在 $\boldsymbol\omega$ 上。$\square$

!!! abstract "定理 3.2（平行轴定理）"
    设 $C$ 为质心，$Q$ 为任一点，$\mathbf a=\mathbf r_C-\mathbf r_Q$，总质量 $M=\sum_\alpha m_\alpha$。则 $I^{(Q)}_{ij}=I^{(C)}_{ij}+M\big(a^2\delta_{ij}-a_ia_j\big)$；对任意单位矢量 $\hat{\mathbf n}$ 有 $I_Q(\hat{\mathbf n})=I_C(\hat{\mathbf n})+Md^2$，$d$ 为质心到过 $Q$ 沿 $\hat{\mathbf n}$ 的轴的垂直距离。

??? note "证明"
    **要证**：张量式与标量式。

    **已知**：（i）$\mathbf r_\alpha-\mathbf r_Q=\mathbf a+\boldsymbol\rho_\alpha$，其中 $\boldsymbol\rho_\alpha=\mathbf r_\alpha-\mathbf r_C$；（ii）质心的定义 $\sum_\alpha m_\alpha\boldsymbol\rho_\alpha=0$；（iii）定义 3.1；（iv）$I_Q(\hat{\mathbf n})=\hat{\mathbf n}^{\mathsf T}I^{(Q)}\hat{\mathbf n}$（由定理 3.1 取 $\boldsymbol\omega=\hat{\mathbf n}$）。

    **第一步（代入定义）**：把（i）代入 $I^{(Q)}_{ij}=\sum_\alpha m_\alpha(\delta_{ij}|\mathbf a+\boldsymbol\rho_\alpha|^2-(a_i+\rho_{\alpha i})(a_j+\rho_{\alpha j}))$，得三类项：$\sum_\alpha m_\alpha(\delta_{ij}\rho_\alpha^2-\rho_{\alpha i}\rho_{\alpha j})=I^{(C)}_{ij}$、$M(\delta_{ij}a^2-a_ia_j)$、以及交叉项 $2\big(\delta_{ij}\mathbf a\cdot\sum_\alpha m_\alpha\boldsymbol\rho_\alpha-a_i\sum_\alpha m_\alpha\rho_{\alpha j}\big)$。

    **第二步（交叉项为零）**：由（ii），交叉项中两个求和都为零，故只剩前两类，得张量式。

    **第三步（缩并成标量）**：由（iv）$I_Q(\hat{\mathbf n})=I_C(\hat{\mathbf n})+M\big(a^2-(\mathbf a\cdot\hat{\mathbf n})^2\big)$，而 $a^2-(\mathbf a\cdot\hat{\mathbf n})^2=|\mathbf a-\hat{\mathbf n}(\hat{\mathbf n}\cdot\mathbf a)|^2$ 正是 $C$ 到该轴的垂直距离的平方，记为 $d^2$。

    **结论**：绕质心轴的转动惯量最小，任一点的值等于质心值加上 $Md^2$。$\square$

!!! abstract "定理 3.3（主惯性轴的存在性）"
    $I$ 为实对称矩阵，故存在正交矩阵 $R$ 使 $R^{\mathsf T}IR=\mathrm{diag}(I_1,I_2,I_3)$，特征值 $I_k\ge0$。三个特征方向称**主惯性轴**，相应的 $I_k$ 称**主转动惯量**；在主轴坐标系中所有惯量积为零。

??? note "证明"
    **要证**：$I$ 可被正交矩阵对角化，特征值非负，特征方向正交。

    **已知**：（i）实对称矩阵的谱定理：特征值全为实数，可取一组正交归一特征矢量为基，从而正交对角化；（ii）$I_{ij}$ 对 $i,j$ 对称（定义 3.1）；（iii）$\mathbf u^{\mathsf T}I\mathbf u=\sum_\alpha m_\alpha|\mathbf u\times\mathbf r_\alpha|^2$。

    **第一步（对称性）**：定义 3.1 中 $\delta_{ij}r^2-r_ir_j$ 对 $i,j$ 交换不变，故 $I_{ij}=I_{ji}$，即（ii）。

    **第二步（对角化）**：由（i），以特征矢量为新坐标基时 $I$ 成为对角矩阵；对角矩阵意味着所有惯量积为零，特征方向就是使 $I_{ij}\ (i\ne j)$ 全为零的三个相互垂直的方向，即主轴。

    **第三步（非负性）**：由（iii），对任意 $\mathbf u$ 有 $\mathbf u^{\mathsf T}I\mathbf u\ge0$；取 $\mathbf u=$ 第 $k$ 个特征矢量得 $I_k\ge0$。等号成立当且仅当全部质量落在该方向的直线上。

    **结论**：主轴总存在且互相垂直，主转动惯量非负。$\square$

常用三条推论，理由都来自定义 3.1：刚体的对称轴与旋转对称轴必是主轴（对称操作不改变 $I$，故 $I$ 的特征子空间含该方向）；对称面的法线必是主轴（同理，法向在对称下反向不变）；薄板在 $xy$ 平面内时 $I_{zz}=I_{xx}+I_{yy}$（因 $z_\alpha=0$，$I_{zz}=\sum m_\alpha(x_\alpha^2+y_\alpha^2)$）。方程 $\mathbf r^{\mathsf T}I\mathbf r=1$ 给出**惯量椭球**，沿 $\hat{\mathbf n}$ 的半轴长为 $1/\sqrt{I(\hat{\mathbf n})}$，椭球的三根主轴就是主惯性轴。

## 4. 欧拉方程

角动量定理在惯性系中写作 $\dot{\mathbf L}=\mathbf N$，但 $I$ 只在本体系里是常数矩阵。把微商拆成「本体变化率 $+$ 本体转动带来的变化」就能两边都用本体系表述。

!!! abstract "定理 4.1（欧拉动力学方程）"
    在本体主轴系中记主转动惯量 $I_1,I_2,I_3$、$\boldsymbol\omega=(\omega_x,\omega_y,\omega_z)$、关于定点 $O$ 的外力矩 $\mathbf N=(N_x,N_y,N_z)$，则

    $$I_1\dot\omega_x-(I_2-I_3)\omega_y\omega_z=N_x,\qquad I_2\dot\omega_y-(I_3-I_1)\omega_z\omega_x=N_y,\qquad I_3\dot\omega_z-(I_1-I_2)\omega_x\omega_y=N_z.$$

??? note "证明"
    **要证**：上述三式。

    **已知**：（i）惯性系中角动量定理 $\mathrm d\mathbf L/\mathrm dt=\mathbf N$；（ii）本体基矢随刚体转动，$\mathrm d\hat{\mathbf e}_i/\mathrm dt=\boldsymbol\omega\times\hat{\mathbf e}_i$；（iii）主轴系中 $I_{ij}=I_i\delta_{ij}$（定理 3.3），故 $\mathbf L=(I_1\omega_x,I_2\omega_y,I_3\omega_z)$（定理 3.1）。

    **第一步（换到本体坐标系求微商）**：写 $\mathbf L=L_i\hat{\mathbf e}_i$，由（ii）

    $$\dot{\mathbf L}=\dot L_i\hat{\mathbf e}_i+L_i\,\boldsymbol\omega\times\hat{\mathbf e}_i=\dot{\mathbf L}_{\rm body}+\boldsymbol\omega\times\mathbf L.$$

    **第二步（算分量）**：由（iii）$\dot L_x=I_1\dot\omega_x$，而 $(\boldsymbol\omega\times\mathbf L)_x=\omega_yI_3\omega_z-\omega_zI_2\omega_y=-(I_2-I_3)\omega_y\omega_z$。代入（i）的 $x$ 分量即得第一式。

    **第三步（轮换）**：对 $x\to y\to z\to x$ 作循环置换，$1\to2\to3$，得另外两式。

    **结论**：三式即**欧拉方程**，它们与本体系结构的关系只通过三个主转动惯量。$\square$

欧拉方程（3 个一阶方程）与欧拉运动学方程（3 个关系）共 6 个方程，消去 $\omega_x,\omega_y,\omega_z$ 得 $\varphi,\theta,\psi$ 的 3 个二阶非线性方程。实用解法分两步：先由欧拉方程解出 $\boldsymbol\omega(t)$，再由运动学方程积分出欧拉角。由于方程只含三个主转动惯量，凡主转动惯量相同的刚体在相同力矩下的转动完全相同——转动问题里每个刚体都可以换成同主转动惯量的均匀椭球。

## 5. 定点转动：对称陀螺与主轴稳定性

!!! abstract "定义 5.1（欧拉情形与拉格朗日情形）"
    定点转动按力矩分两类：$\mathbf N=0$ 的**欧拉情形**（自由刚体，如失重环境中的物体）；重力矩不为零、但刚体关于 $z$ 轴对称（$I_1=I_2=I_\perp\ne I_3$）且质心在对称轴上的**拉格朗日情形**，此刚体称**对称陀螺**。

!!! abstract "定理 5.1（自由刚体绕主轴的稳定性）"
    设 $\mathbf N=0$，$\boldsymbol\omega_0=(\Omega,0,0)$（绕 1-轴匀速转动）是稳态解。则小扰动有界（转动稳定）当且仅当 $I_1$ 是三个主转动惯量中的最大或最小者；若 $I_1$ 严格介于 $I_2$ 与 $I_3$ 之间，则扰动指数增长，转动不稳定。

??? note "证明"
    **要证**：稳定性判据，即当且仅当 $(I_1-I_3)(I_1-I_2)>0$ 时扰动有界。

    **已知**：（i）欧拉方程（定理 4.1）且 $\mathbf N=0$；（ii）一阶线性化：令 $\omega_1=\Omega+\delta_1$、$\omega_2=\delta_2$、$\omega_3=\delta_3$，只保留一阶项；（iii）二阶常系数方程 $\ddot x=-kx$ 的解有界当且仅当 $k>0$。

    **第一步（线性化）**：三个方程右端的 $\omega_i\omega_j$ 中，凡含 $\delta$ 因子两个以上的都是二阶小量，故得 $\dot\delta_1=0$，以及

    $$I_2\dot\delta_2=(I_3-I_1)\Omega\delta_3,\qquad I_3\dot\delta_3=(I_1-I_2)\Omega\delta_2.$$

    **第二步（消元成单个二阶方程）**：对第一式求导并代入第二式，得 $\ddot\delta_2=-k\delta_2$，其中

    $$k=\frac{(I_1-I_3)(I_1-I_2)}{I_2I_3}\Omega^2.$$

    **第三步（判据）**：若 $(I_1-I_3)(I_1-I_2)>0$，即 $I_1$ 同时大于或同时小于 $I_2,I_3$，则 $k>0$，$\delta_2$ 作角频率 $\sqrt k$ 的简谐振动，$\delta_3$ 同样有界，故稳定。若 $I_1$ 介于 $I_2$ 与 $I_3$ 之间，则 $k<0$，解为 $\mathrm e^{\pm\sqrt{|k|}t}$ 的组合，任意非零扰动都会放大，故不稳定。

    **结论**：自由刚体只能稳定地绕最大或最小惯量主轴转动，绕中间轴必翻倒。$\square$

对对称陀螺（欧拉情形），$\omega_3$ 恒定，横向分量以角速度 $\omega_3(I_3-I_\perp)/I_\perp$ 绕 $z$ 轴匀速转动，这一运动称**本体进动**；由于 $\mathbf L=(I_\perp\omega_1,I_\perp\omega_2,I_3\omega_3)$，一般 $\mathbf L$ 与 $\boldsymbol\omega$ 不平行，$\boldsymbol\omega$ 分别绕 $\mathbf L$（在惯性系中看）与绕 $\hat{\mathbf z}$（在本体系看）各画一个圆锥。拉格朗日情形有三条守恒量（能量、$L_z'$、$L_z$），通常表现为章动叠进动；当章动角 $\theta$ 恒定时称**规则进动**，其角速度由 $\dot\varphi$ 与 $\dot\psi$ 的两个二次方程联立确定。

## 例题

!!! example "例 3.1（长方体的惯量张量与主轴）"
    均匀长方体质量 $M$、边长 $a,b,c$，取质心为原点、三条棱为坐标轴。求惯量张量、主转动惯量，并验证薄板极限下的垂直轴定理。

??? note "解答"
    由定义 3.1 的连续形式，$I_{xx}=\rho\int_V(y^2+z^2)\,\mathrm dV$。均匀矩形截面对 $y^2$ 的积分只与 $y$ 方向的边长 $b$ 有关：$\int_V y^2\mathrm dV=\frac{M}{\rho}\cdot\frac{b^2}{12}$，故

    $$I_{xx}=\frac{M}{12}(b^2+c^2),\qquad I_{yy}=\frac{M}{12}(a^2+c^2),\qquad I_{zz}=\frac{M}{12}(a^2+b^2).$$

    非对角元如 $I_{xy}=-\rho\int_V xy\,\mathrm dV$：被积函数对 $x$ 为奇函数而区域关于 $x=0$ 对称，积分为零，其余同理。故坐标轴即主轴，三个对角元即主转动惯量（定理 3.3）。令 $c\to0$ 得薄板：$I_{zz}=\frac{M}{12}(a^2+b^2)=I_{xx}+I_{yy}$，正是第 3 节末的垂直轴定理。若 $a=b=c$，三个主转动惯量都等于 $Ma^2/6$，由定理 3.3 的注记，过质心的任意方向都是主轴，惯量椭球退化为球。

!!! example "例 5.1（对称刚体的自由转动）"
    设 $I_1=I_2=I_\perp\ne I_3$、$\mathbf N=0$，初始 $\omega_3=\Omega_3\ne0$。证明 $\omega_3$ 恒定，横向分量以角速度 $\Omega_0=\Omega_3(I_3-I_\perp)/I_\perp$ 匀速转动，并说明 $\mathbf L$ 与 $\boldsymbol\omega$ 一般不平行。

??? note "解答"
    由定理 4.1 取 $\mathbf N=0$：$I_3\dot\omega_3=(I_1-I_2)\omega_1\omega_2=0$，故 $\omega_3=\Omega_3$ 恒定；另两式为

    $$I_\perp\dot\omega_1=(I_\perp-I_3)\Omega_3\omega_2,\qquad I_\perp\dot\omega_2=(I_3-I_\perp)\Omega_3\omega_1.$$

    令 $w=\omega_1+\mathrm i\omega_2$，两式合起来是 $\dot w=\mathrm i\Omega_0w$，故 $w(t)=w(0)\mathrm e^{\mathrm i\Omega_0t}$：横向分量大小不变、方向以 $\Omega_0$ 匀速旋转。又 $\mathbf L=(I_\perp\omega_1,I_\perp\omega_2,I_3\Omega_3)$，只有 $\omega_1=\omega_2=0$ 或 $I_3=I_\perp$ 时才有 $\mathbf L\parallel\boldsymbol\omega$，一般情形两者不平行；因 $\mathbf L$ 在惯性系中固定，$\boldsymbol\omega$ 在惯性系中绕 $\mathbf L$ 画圆锥，在本体系中绕 $\hat{\mathbf z}$ 画圆锥。

## 习题

1. 用定理 1.1 证明：刚体上任意两点 $P,Q$ 满足 $(\mathbf v_P-\mathbf v_Q)\cdot(\mathbf r_P-\mathbf r_Q)=0$，并说明它与「两点距离不变」等价。
2. 均匀细杆长 $l$、质量 $M$，一端固连于原点 $O$，与 $z$ 轴成 $\alpha$ 角并位于 $xz$ 平面内。求关于 $O$ 的惯量张量、主转动惯量，以及绕杆本身的转动惯量。
3. 用定理 4.1 证明 $\mathbf N=0$ 时转动动能与 $|\mathbf L|^2$ 都守恒，并说明为什么这两个守恒量不能排除定理 5.1 中「绕中间轴转动」的稳态解。

??? note "习题答案"
    **1.** 由定理 1.1，$\mathbf v_P-\mathbf v_Q=\boldsymbol\omega\times(\mathbf r_P-\mathbf r_Q)$，故点积为 $(\boldsymbol\omega\times\mathbf R)\cdot\mathbf R=0$（混合积有两行相同）。反之，记 $\mathbf R=\mathbf r_P-\mathbf r_Q$，则 $\frac{\mathrm d}{\mathrm dt}|\mathbf R|^2=2\mathbf R\cdot\dot{\mathbf R}=0$，即长度不变。可见「刚体」的几何约束等价于「相对速度垂直于相对位矢」。

    **2.** 杆上距 $O$ 为 $s$ 处的体元 $\mathrm dm=\frac{M}{l}\mathrm ds$，位矢 $\mathbf s=s(\sin\alpha,0,\cos\alpha)$。由定义 3.1，$I_{ij}=\frac{M}{l}\int_0^ls^2\mathrm ds\,(\delta_{ij}-u_iu_j)$，其中 $\mathbf u=(\sin\alpha,0,\cos\alpha)$，故

    $$I_{xx}=\frac{Ml^2}{3}\cos^2\alpha,\quad I_{yy}=\frac{Ml^2}{3},\quad I_{zz}=\frac{Ml^2}{3}\sin^2\alpha,\quad I_{xz}=-\frac{Ml^2}{3}\sin\alpha\cos\alpha,$$

    其余分量为零。特征方向为 $\hat{\mathbf y}$（特征值 $\frac{Ml^2}{3}$）、$\mathbf u$（特征值 $0$）、以及与二者垂直的 $\mathbf u_\perp=(\cos\alpha,0,-\sin\alpha)$（特征值 $\frac{Ml^2}{3}$），与定理 3.3 一致。绕杆的转动惯量即 $\mathbf u^{\mathsf T}I\mathbf u=0$，因为杆上每点到杆轴的距离为零。

    **3.** 记 $E=\frac12\sum_iI_i\omega_i^2$，由定理 4.1（$\mathbf N=0$）有 $I_1\dot\omega_1=(I_2-I_3)\omega_2\omega_3$ 及其轮换，于是

    $$\dot E=\sum_iI_i\omega_i\dot\omega_i=\omega_1\omega_2\omega_3\big[(I_2-I_3)+(I_3-I_1)+(I_1-I_2)\big]=0.$$

    同法可得 $\frac{\mathrm d}{\mathrm dt}\sum_iI_i^2\omega_i^2=2\omega_1\omega_2\omega_3[I_1(I_2-I_3)+I_2(I_3-I_1)+I_3(I_1-I_2)]=0$，即 $|\mathbf L|^2$ 守恒。这两个守恒量只给出两个等式，而 $\boldsymbol\omega$ 有三维，绕中间轴的稳态解完全满足它们；不稳定是扰动沿「能量面与角动量球交线」上那个指数方向增长的结果，与守恒量并不矛盾。

## 相关页面

- [拉格朗日力学与哈密顿正则形式](analytical-mechanics.md)：把欧拉角当作广义坐标、用拉格朗日方程重新推导刚体的运动方程。
- [角动量与对称性](../qm/angular-momentum.md)：$\mathbf L=I\boldsymbol\omega$ 与 $\mathbf L=\mathbf r\times\mathbf p$ 的量子对应物，对易代数给出角动量的谱。
- [特征值与谱定理](../../math/linear-algebra/axler-eigenvalues.md)：实对称矩阵正交对角化，是主惯性轴存在性的全部依据。
- [物理](../index.md)：本模块的总入口与阅读顺序。
