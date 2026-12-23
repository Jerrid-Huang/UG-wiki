# 重积分与场论公式

一元积分沿一条曲线累加，而质量、电荷与压力常分布在平面、空间、曲线或曲面上。本页把这些累积量统一为二重、三重、第一类与第二类积分，并给出 Green、Gauss、Stokes 三个公式：区域内部的导数积分等于边界上的积分。

!!! tip "前置与后续"
    前置：[空间解析几何与向量代数](space-analytic-geometry.md) 的曲面方程与向量，[多元函数微分学](multivariable-differential.md) 的偏导与 Jacobi 矩阵，[一元函数积分学](single-variable-integral.md) 的积分基础。
    
    后续：[向量场与微分形式](vector-fields-forms.md) 把三大公式统一为微分形式的 Stokes 公式并讨论势函数；守恒律的散度形式见[数学物理方程与定解问题](../math-physics/pde-modeling.md)；电磁应用见[麦克斯韦方程组与电磁波](../../physics/electromagnetism/maxwell-waves.md)。

## 1. 二重积分与三重积分

面积与体积由「分割、取点、求和、取极限」得到；与一元积分相比，新对象只是小块的度量——面积元 $\mathrm{d}\sigma$ 与体积元 $\mathrm{d}V$。

!!! abstract "定义 1.1（二重积分与三重积分）"
    设 $f(x,y)$ 在有界闭区域 $D$ 上有界。把 $D$ 分成 $n$ 小块，第 $k$ 块的面积记为 $\Delta\sigma_k$，在其中任取一点 $(\xi_k,\eta_k)$，作 Riemann 和
    
    $$\sum_{k=1}^{n}f(\xi_k,\eta_k)\,\Delta\sigma_k.$$
    
    若各块直径的最大值 $\lambda\to0$ 时极限存在，且与分割方式、取点方式无关，则称此极限为 $f$ 在 $D$ 上的**二重积分**（double integral），记作 $\iint_D f(x,y)\,\mathrm{d}\sigma$，其中 $\mathrm{d}\sigma=\mathrm{d}x\,\mathrm{d}y$ 是**面积元素**；$f$ 连续时积分存在。
    
    对三元函数作同样的分割与和式 $\sum_k f(\xi_k,\eta_k,\zeta_k)\,\Delta V_k$，极限记作 $\iiint_\Omega f\,\mathrm{d}V$，其中 $\mathrm{d}V=\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$ 是**体积元素**。

!!! abstract "定理 1.1（Fubini 定理）"
    设 $D=\{(x,y):a\le x\le b,\ \varphi_1(x)\le y\le\varphi_2(x)\}$ 为 $x$ 型区域，$\varphi_1,\varphi_2$ 连续，$f$ 在 $D$ 上连续，则
    
    $$\iint_D f(x,y)\,\mathrm{d}\sigma=\int_a^b\left(\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\mathrm{d}y\right)\mathrm{d}x.$$
    
    对 $y$ 型区域有先对 $x$ 后对 $y$ 的对称公式；对三重积分，若 $\Omega=\{(x,y,z):(x,y)\in D,\ z_1(x,y)\le z\le z_2(x,y)\}$ 且 $z_1,z_2$ 连续，则
    
    $$\iiint_\Omega f\,\mathrm{d}V=\iint_D\left(\int_{z_1(x,y)}^{z_2(x,y)}f(x,y,z)\,\mathrm{d}z\right)\mathrm{d}\sigma.$$

??? note "证明"
    **要证**：上述二重与三重累次积分公式。
    
    **已知**：定义 1.1；$f$ 在闭区域上连续，故一致连续；$\varphi_1,\varphi_2$ 连续。
    
    **第一步（内层积分）**：固定 $x$，$y\mapsto f(x,y)$ 连续，故 $g(x)=\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\mathrm{d}y$ 存在；由一致连续性与 $\varphi_1,\varphi_2$ 连续，$g$ 在 $[a,b]$ 上连续。
    
    **第二步（比较和式）**：对 $[a,b]$ 的分割取点 $\xi_i\in[x_{i-1},x_i]$，$\sum_i g(\xi_i)\Delta x_i$ 是 $g$ 的 Riemann 和，趋于 $\int_a^b g\,\mathrm{d}x$；二元 Riemann 和趋于 $\iint_D f\,\mathrm{d}\sigma$。任给 $\varepsilon>0$，在足够细的分割上同一小矩形内 $f$ 值之差不超过 $\varepsilon$，两和式之差不超过 $\varepsilon$ 乘 $D$ 的面积，故两极限相同。
    
    **第三步（三重情形）**：固定 $(x,y)$ 先对 $z$ 用同一分组论证，再对 $D$ 用已证的二维结论。
    
    **结论**：$\iint_D f\,\mathrm{d}\sigma=\int_a^b g(x)\,\mathrm{d}x$，$y$ 型区域同理，三重公式照做。 $\square$

Fubini 定理把高维积分降为逐次的一维积分：固定一个变量积出截面，再对剩余变量累加。实际计算先判断区域型别；边界为圆、柱面或球面时先换坐标（下节）。

## 2. 换元公式与 Jacobi 因子

积分值不依赖坐标的选择，但边界形状与积分上下限会变。圆、球、柱面在直角坐标下都带根号，换成合适的坐标后边界成为常限，代价是面积元要乘一个放大因子。

!!! abstract "定理 2.1（重积分换元公式）"
    设变换 $(x,y)=(x(u,v),y(u,v))$ 在 $uv$ 平面的区域 $\Omega$ 内有一阶连续偏导，把 $\Omega$ 一一映到 $D$，且 **Jacobi 行列式**（Jacobian）
    
    $$J(u,v)=\frac{\partial(x,y)}{\partial(u,v)}=\begin{vmatrix}x_u & x_v\\ y_u & y_v\end{vmatrix}$$
    
    在 $\Omega$ 内处处不为零，$f$ 在 $D$ 上连续，则
    
    $$\iint_D f(x,y)\,\mathrm{d}x\,\mathrm{d}y=\iint_\Omega f\big(x(u,v),y(u,v)\big)\,\big|J(u,v)\big|\,\mathrm{d}u\,\mathrm{d}v.$$
    
    三重积分有同一公式，$J$ 换成 $3\times3$ 的 $\partial(x,y,z)/\partial(u,v,w)$。

??? note "推导"
    **要证**：换元后的积分值不变。
    
    **已知**：定义 1.1 的分割与 Riemann 和；变换有连续一阶偏导、一一对应，且 $J\ne0$。
    
    **第一步（面积元）**：$\Omega$ 上边长为 $\Delta u,\Delta v$ 的小矩形映成小曲边四边形，两条边近似为 $(x_u\Delta u,y_u\Delta u)$ 与 $(x_v\Delta v,y_v\Delta v)$，面积为 $\big|x_u y_v-y_u x_v\big|\Delta u\Delta v=\big|J\big|\Delta u\Delta v$，即 $\mathrm{d}\sigma=|J|\,\mathrm{d}u\,\mathrm{d}v$。
    
    **第二步（拼成积分）**：对 $\Omega$ 分割，第 $k$ 块取点 $(u_k,v_k)$，其像内取点记 $f_k$，则 $D$ 的 Riemann 和可写成 $\sum_k f_k\,|J(u_k,v_k)|\,\Delta u_k\Delta v_k$。分块加密时曲边四边形与平行四边形之差是高阶小量，两和式极限相同。
    
    **结论**：换元公式成立，三重情形逐字重复。 $\square$

!!! abstract "定理 2.2（三种坐标系的面积元与体积元）"
    约定：平面极坐标 $(r,\theta)$、柱坐标 $(r,\theta,z)$、球坐标 $(\rho,\varphi,\theta)$，其中 $\varphi$ 从 $+z$ 轴量起、$\theta$ 为方位角。三种变换与其面积元/体积元如下：
    
    | 坐标系 | 变换 | $\lvert J\rvert$ | 积分元 |
    | :--- | :--- | :--- | :--- |
    | 平面极坐标 | $x=r\cos\theta,\ y=r\sin\theta$ | $r$ | $\mathrm{d}\sigma=r\,\mathrm{d}r\,\mathrm{d}\theta$ |
    | 柱坐标 | $x=r\cos\theta,\ y=r\sin\theta,\ z=z$ | $r$ | $\mathrm{d}V=r\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}z$ |
    | 球坐标 | $x=\rho\sin\varphi\cos\theta,\ y=\rho\sin\varphi\sin\theta,\ z=\rho\cos\varphi$ | $\rho^2\sin\varphi$ | $\mathrm{d}V=\rho^2\sin\varphi\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta$ |

??? note "推导"
    **要证**：表中三个 $|J|$ 与积分元。
    
    **已知**：定理 2.1；表中坐标变换。
    
    **第一步（极坐标）**：$J=\begin{vmatrix}\cos\theta&-r\sin\theta\\ \sin\theta&r\cos\theta\end{vmatrix}=r$，故 $\mathrm{d}\sigma=r\,\mathrm{d}r\,\mathrm{d}\theta$。
    
    **第二步（柱坐标）**：$x,y$ 的块与极坐标相同，$z$ 方向长度为 $1$，故 $J=r$，$\mathrm{d}V=r\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}z$。
    
    **第三步（球坐标）**：按 $(\rho,\varphi,\theta)$ 展开得 $J=\rho^2\sin\varphi$（三个正交方向的长度因子为 $1,\rho,\rho\sin\varphi$），故 $\mathrm{d}V=\rho^2\sin\varphi\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta$。
    
    **结论**：表中三式成立，因子均为正。 $\square$

描述区域时按 $\theta$、$\varphi$、$\rho$ 的顺序写上下限；球坐标的 $\varphi$ 不是平面极角，混用两者是最常见的错误来源。

## 3. 第一类积分：对弧长、对面积

质量并不总摊在体积里：一段细丝的密度沿曲线分布，一张薄壳的电荷沿曲面分布。第一类积分把「密度乘以长度」与「密度乘以面积」写成极限，它们只看几何对象本身，与走向、正反面无关。

!!! abstract "定义 3.1（第一类曲线积分与曲面积分）"
    设 $L$ 是逐段光滑曲线，$f$ 在 $L$ 上连续，用分点把它分成 $n$ 小段，第 $k$ 段弧长为 $\Delta s_k$，段上取点 $P_k$，令 $\lambda$ 为各小段弧长的最大值，则
    
    $$\int_L f\,\mathrm{d}s=\lim_{\lambda\to0}\sum_{k=1}^{n}f(P_k)\,\Delta s_k$$
    
    称为 $f$ 沿 $L$ 的**第一类曲线积分**（对弧长）。若 $L$ 由 $\boldsymbol r(t)=(x(t),y(t),z(t))$（$\alpha\le t\le\beta$）给出，则 $\mathrm{d}s=|\boldsymbol r'(t)|\,\mathrm{d}t=\sqrt{x'^2+y'^2+z'^2}\,\mathrm{d}t$。
    
    把弧长换为曲面面积并设 $f$ 在 $\Sigma$ 上连续，得**第一类曲面积分**（对面积）$\iint_\Sigma f\,\mathrm{d}S$。若 $\Sigma:z=z(x,y)$，$(x,y)\in D$，则 $\mathrm{d}S=\sqrt{1+z_x^2+z_y^2}\,\mathrm{d}x\,\mathrm{d}y$；由参数式 $\boldsymbol r(u,v)$ 给出时，$\mathrm{d}S=|\boldsymbol r_u\times\boldsymbol r_v|\,\mathrm{d}u\,\mathrm{d}v$。

细丝的 $m=\int_L\rho\,\mathrm{d}s$、薄壳的 $m=\iint_\Sigma\rho\,\mathrm{d}S$，质心与转动惯量也由同类积分给出。注意 $\mathrm{d}s,\mathrm{d}S\ge0$，曲线反向或曲面翻面都不变号。

## 4. 第二类积分与 Green 公式

功是力与位移的内积，通量是场与面元法向的内积。这类积分把切线或法线的方向编码进去，因而与第一类积分只差一个方向余弦，但改变方向会变号。

!!! abstract "定义 4.1（第二类曲线积分与曲面积分）"
    设有向曲线 $L$ 的单位切向量为 $\boldsymbol\tau=(\cos\alpha,\cos\beta,\cos\gamma)$，向量场 $\boldsymbol F=(P,Q,R)$ 的各分量在 $L$ 上连续，则
    
    $$\int_L P\,\mathrm{d}x+Q\,\mathrm{d}y+R\,\mathrm{d}z=\int_L(P\cos\alpha+Q\cos\beta+R\cos\gamma)\,\mathrm{d}s=\int_L\boldsymbol F\cdot\mathrm{d}\boldsymbol r$$
    
    称为**第二类曲线积分**（对坐标），即 $\boldsymbol F=(P,Q,R)$ 沿 $L$ 做的功；$L$ 反向则变号，闭曲线上的这类积分也称**环量**（circulation）。
    
    对指定侧的分片光滑曲面 $\Sigma$，设 $\boldsymbol F$ 的各分量在 $\Sigma$ 上连续，取该侧的单位法向量 $\boldsymbol n=(\cos\alpha,\cos\beta,\cos\gamma)$，则
    
    $$\iint_\Sigma P\,\mathrm{d}y\,\mathrm{d}z+Q\,\mathrm{d}z\,\mathrm{d}x+R\,\mathrm{d}x\,\mathrm{d}y=\iint_\Sigma\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S$$
    
    称为**第二类曲面积分**，即 $\boldsymbol F$ 穿过 $\Sigma$ 的**通量**（flux）；换成另一侧则变号。

在流速场 $\boldsymbol v$ 中，$\iint_\Sigma\boldsymbol v\cdot\boldsymbol n\,\mathrm{d}S$ 是单位时间穿出曲面的净流量；在力场 $\boldsymbol F$ 中，$\int_L\boldsymbol F\cdot\mathrm{d}\boldsymbol r$ 是沿 $L$ 做的功。两者都依赖方向，计算前先定好方向。

!!! abstract "定理 4.1（Green 公式）"
    设 $D$ 由逐段光滑闭曲线 $L$ 围成，$P,Q$ 在 $D$ 及其边界上有一阶连续偏导，$L$ 取**正方向**（沿 $L$ 前进时 $D$ 恒在左侧，外边界即逆时针），则
    
    $$\oint_L P\,\mathrm{d}x+Q\,\mathrm{d}y=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\mathrm{d}x\,\mathrm{d}y.$$

??? note "证明"
    **要证**：$\oint_L P\,\mathrm{d}x+Q\,\mathrm{d}y=\iint_D(Q_x-P_y)\,\mathrm{d}\sigma$。
    
    **已知**：$P,Q$ 有连续一阶偏导；先设 $D$ 为 $x$ 型区域 $\{(x,y):a\le x\le b,\ \varphi_1(x)\le y\le\varphi_2(x)\}$（定理 1.1）；$L$ 的正方向由下边界自左向右、上边界自右向左拼成。
    
    **第一步（$P\,\mathrm{d}x$ 部分）**：两段都以 $x$ 为参数，故 $\oint_L P\,\mathrm{d}x=\int_a^b[P(x,\varphi_1(x))-P(x,\varphi_2(x))]\,\mathrm{d}x$。
    
    **第二步（对 $y$ 用基本定理）**：由定理 1.1，$\iint_D P_y\,\mathrm{d}\sigma=\int_a^b[P(x,\varphi_2(x))-P(x,\varphi_1(x))]\,\mathrm{d}x$，与第一步右端互为相反数，即 $\oint_L P\,\mathrm{d}x=-\iint_D P_y\,\mathrm{d}\sigma$。对 $Q\,\mathrm{d}y$ 把 $D$ 看作 $y$ 型区域得 $\oint_L Q\,\mathrm{d}y=\iint_D Q_x\,\mathrm{d}\sigma$。
    
    **结论**：两式相加即得 Green 公式；$D$ 不是单一型区域时切成若干 $x$ 型与 $y$ 型区域再逐块相加。 $\square$

在 Green 公式中取 $P=-y/2$、$Q=x/2$，得 $Q_x-P_y=1$，故平面区域 $D$ 的面积为 $\frac12\oint_L x\,\mathrm{d}y-y\,\mathrm{d}x$。在单连通区域（区域内任一闭曲线可在区域内收缩为一点）内，$P_y=Q_x$ 等价于 $P\,\mathrm{d}x+Q\,\mathrm{d}y$ 与路径无关，也等价于存在势函数 $u$ 使 $u_x=P$、$u_y=Q$；一般拓扑条件下的证明见[向量场与微分形式](vector-fields-forms.md)。

## 5. Gauss 公式、Stokes 公式与统一形式

Green 公式把平面区域内部的导数积分换成边界积分。把区域升到空间：闭曲面的通量对应体积分（Gauss），一般曲面的环量对应旋度的通量（Stokes）；先把空间中的两个局部不变量定义清楚。

!!! abstract "定义 5.1（散度与旋度）"
    设 $\boldsymbol F=(P,Q,R)$ 在区域上有一阶连续偏导。称
    
    $$\nabla\cdot\boldsymbol F=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}$$
    
    为 $\boldsymbol F$ 的**散度**（divergence），称
    
    $$\nabla\times\boldsymbol F=\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z},\ \frac{\partial P}{\partial z}-\frac{\partial R}{\partial x},\ \frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)$$
    
    为 $\boldsymbol F$ 的**旋度**（curl）。

!!! abstract "定理 5.1（Gauss 公式）"
    设 $\Omega$ 是分片光滑闭曲面 $\Sigma$ 所围的空间闭区域，$\Sigma$ 取外侧，$\boldsymbol n$ 为外侧单位法向量，$P,Q,R$ 在 $\Omega$ 上有一阶连续偏导，则
    
    $$\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\right)\mathrm{d}V=\iint_\Sigma P\,\mathrm{d}y\,\mathrm{d}z+Q\,\mathrm{d}z\,\mathrm{d}x+R\,\mathrm{d}x\,\mathrm{d}y,$$
    
    即 $\iiint_\Omega\nabla\cdot\boldsymbol F\,\mathrm{d}V=\iint_\Sigma\boldsymbol F\cdot\boldsymbol n\,\mathrm{d}S$：**穿过闭曲面的总通量等于散度的体积分**。

??? note "推导"
    **要证**：$\iint_\Sigma R\,\mathrm{d}x\,\mathrm{d}y=\iiint_\Omega R_z\,\mathrm{d}V$，另两项对 $P$、$Q$ 同法。
    
    **已知**：定义 4.1；设 $\Omega=\{(x,y,z):(x,y)\in D,\ z_1(x,y)\le z\le z_2(x,y)\}$ 为标准形（定理 1.1）；$\Sigma$ 由上下两片与母线平行于 $z$ 轴的侧面组成，侧面法向的 $z$ 分量为零。
    
    **第一步（化体积分）**：由定理 1.1 与微积分基本定理，$\iiint_\Omega R_z\,\mathrm{d}V=\iint_D[R(x,y,z_2(x,y))-R(x,y,z_1(x,y))]\,\mathrm{d}\sigma$。
    
    **第二步（化曲面积分）**：上半片外侧法向的 $z$ 分量朝上、下半片朝下，按投影计算时两者符号相反，侧面贡献为零，故 $\iint_\Sigma R\,\mathrm{d}x\,\mathrm{d}y=\iint_D R(x,y,z_2)\,\mathrm{d}\sigma-\iint_D R(x,y,z_1)\,\mathrm{d}\sigma$，与第一步相同。
    
    **结论**：三项相加得 Gauss 公式；$\Omega$ 不是标准形时切成标准块再相加。 $\square$

!!! abstract "定理 5.2（Stokes 公式）"
    设 $\Sigma$ 是分片光滑有向曲面，边界 $\partial\Sigma$ 为逐段光滑闭曲线，其方向与 $\Sigma$ 的单位法向量 $\boldsymbol n$ 成右手系，$P,Q,R$ 在含 $\Sigma$ 的区域上有一阶连续偏导，则
    
    $$\oint_{\partial\Sigma}P\,\mathrm{d}x+Q\,\mathrm{d}y+R\,\mathrm{d}z=\iint_\Sigma\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right)\mathrm{d}y\,\mathrm{d}z+\left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right)\mathrm{d}z\,\mathrm{d}x+\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\mathrm{d}x\,\mathrm{d}y,$$
    
    即 $\oint_{\partial\Sigma}\boldsymbol F\cdot\mathrm{d}\boldsymbol r=\iint_\Sigma(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm{d}S$：**沿边界的环量等于旋度的通量**。

??? note "推导"
    **要证**：$\oint_{\partial\Sigma}\boldsymbol F\cdot\mathrm{d}\boldsymbol r=\iint_\Sigma(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm{d}S$。
    
    **已知**：Green 公式（定理 4.1）；$\Sigma$ 局部为 $z=z(x,y)$、$(x,y)\in D$，取上侧；$\boldsymbol n\,\mathrm{d}S=(-z_x,-z_y,1)\,\mathrm{d}x\,\mathrm{d}y$；$\partial\Sigma$ 与 $\boldsymbol n$ 成右手系。
    
    **第一步（化成平面闭曲线积分）**：沿边界 $z=z(x,y)$，故 $\mathrm{d}z=z_x\mathrm{d}x+z_y\mathrm{d}y$，
    
    $$\oint_{\partial\Sigma}\boldsymbol F\cdot\mathrm{d}\boldsymbol r=\oint_{\partial D}\big[(P+Rz_x)\,\mathrm{d}x+(Q+Rz_y)\,\mathrm{d}y\big].$$
    
    **第二步（用 Green 公式）**：由定理 4.1，并注意 $P,Q,R$ 中的 $z$ 也依赖 $x,y$，得 $\iint_D[(Q_x+Q_z z_x+R_x z_y)-(P_y+P_z z_y+R_y z_x)]\,\mathrm{d}x\,\mathrm{d}y=\iint_D(\nabla\times\boldsymbol F)\cdot(-z_x,-z_y,1)\,\mathrm{d}x\,\mathrm{d}y$。
    
    **第三步（恢复曲面积分）**：由 $\boldsymbol n\,\mathrm{d}S=(-z_x,-z_y,1)\,\mathrm{d}x\,\mathrm{d}y$，上式等于 $\iint_\Sigma(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm{d}S$；一般曲面分片并对各片用定向相加。
    
    **结论**：Stokes 公式成立。 $\square$

三个公式还可收束为统一形式：记 $\omega$ 为 $k-1$ 次微分形式、$\mathrm{d}\omega$ 为外微分，则 $\int_{\partial\Omega}\omega=\int_\Omega\mathrm{d}\omega$；取 $k=1,2,3$ 分别得到 Newton–Leibniz、Green/Stokes 与 Gauss 公式。微分形式的定义与一般证明见[向量场与微分形式](vector-fields-forms.md)。

$\nabla\cdot\boldsymbol F$ 是通量体密度，$\nabla\times\boldsymbol F$ 是环量面密度。$\nabla\cdot\boldsymbol F=0$ 的场称**无源场**，$\nabla\times\boldsymbol F=0$ 的场称**无旋场**；静电场无旋、磁场无源，写出这些方程就是[麦克斯韦方程组与电磁波](../../physics/electromagnetism/maxwell-waves.md)。

## 例题

!!! example "例 6.1（球坐标体积分与 Gauss 公式）"
    计算 $I=\iiint_\Omega(x^2+y^2+z^2)\,\mathrm{d}V$，其中 $\Omega:x^2+y^2+z^2\le a^2$；再用 $I$ 计算 $\iint_\Sigma x^3\,\mathrm{d}y\,\mathrm{d}z+y^3\,\mathrm{d}z\,\mathrm{d}x+z^3\,\mathrm{d}x\,\mathrm{d}y$，$\Sigma$ 是球面 $x^2+y^2+z^2=a^2$，取外侧。

??? note "解答"
    **求解**：取球坐标（定理 2.2），$x^2+y^2+z^2=\rho^2$，$\mathrm{d}V=\rho^2\sin\varphi\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta$，区域为 $0\le\rho\le a$、$0\le\varphi\le\pi$、$0\le\theta\le2\pi$，三个变量可分离：
    
    $$I=\int_0^{2\pi}\mathrm{d}\theta\int_0^{\pi}\sin\varphi\,\mathrm{d}\varphi\int_0^{a}\rho^4\,\mathrm{d}\rho=2\pi\cdot2\cdot\frac{a^5}{5}=\frac{4\pi a^5}{5}.$$
    
    第二问中 $\boldsymbol F=(x^3,y^3,z^3)$，$\nabla\cdot\boldsymbol F=3(x^2+y^2+z^2)$。由 Gauss 公式（定理 5.1）且 $\Sigma$ 取外侧，
    
    $$\iint_\Sigma x^3\,\mathrm{d}y\,\mathrm{d}z+y^3\,\mathrm{d}z\,\mathrm{d}x+z^3\,\mathrm{d}x\,\mathrm{d}y=3I=\frac{12\pi a^5}{5}.$$
    
    校验：三个坐标方向的贡献相同，$\iiint_\Omega z^2\,\mathrm{d}V=\frac{4\pi a^5}{15}$，与 $I$ 相符。

!!! example "例 6.2（保守场的判别）"
    判断 $\boldsymbol F=(2xy^3-y^2\cos x,\ 3x^2y^2-2y\sin x)$ 在 $\mathbb R^2$ 上是否保守；若是，求一个势函数。

??? note "解答"
    **求解**：这里 $P=2xy^3-y^2\cos x$、$Q=3x^2y^2-2y\sin x$，有 $P_y=6xy^2-2y\cos x=Q_x$，且 $\mathbb R^2$ 单连通。由 Green 公式（定理 4.1），任一闭曲线 $L$ 所围区域 $D$ 上环量为 $\oint_L P\,\mathrm{d}x+Q\,\mathrm{d}y=\iint_D(Q_x-P_y)\,\mathrm{d}\sigma=0$，故 $\boldsymbol F$ 保守。
    
    沿从 $(0,0)$ 到 $(x,y)$ 的折线积分求势函数：
    
    $$u(x,y)=\int_0^x P(t,0)\,\mathrm{d}t+\int_0^y Q(x,s)\,\mathrm{d}s=\int_0^y(3x^2s^2-2s\sin x)\,\mathrm{d}s=x^2y^3-y^2\sin x.$$
    
    验证 $u_x=2xy^3-y^2\cos x=P$、$u_y=3x^2y^2-2y\sin x=Q$。

## 习题

1. 用柱坐标计算 $\iiint_\Omega z\,\mathrm{d}V$，$\Omega$ 为上半球 $x^2+y^2+z^2\le a^2$、$z\ge0$。
2. 用 Stokes 公式计算 $\oint_L y\,\mathrm{d}x+z\,\mathrm{d}y+x\,\mathrm{d}z$，$L$ 是平面 $x+y+z=0$ 与球面 $x^2+y^2+z^2=a^2$ 的交线，方向与法向量 $(1,1,1)$ 成右手系。

??? note "习题答案"
    **1.** 柱坐标下 $\mathrm{d}V=r\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}z$，$z$ 从 $0$ 到 $\sqrt{a^2-r^2}$，故
    
    $$\iiint_\Omega z\,\mathrm{d}V=\int_0^{2\pi}\mathrm{d}\theta\int_0^{a}r\,\mathrm{d}r\int_0^{\sqrt{a^2-r^2}}z\,\mathrm{d}z=2\pi\int_0^{a}\frac{r(a^2-r^2)}{2}\,\mathrm{d}r=\frac{\pi a^4}{4}.$$
    
    **2.** 取 $\Sigma$ 为平面 $x+y+z=0$ 上被 $L$ 围住的圆盘，其法向量 $\boldsymbol n=(1,1,1)/\sqrt3$；该平面过球心，故圆盘半径为 $a$、面积为 $\pi a^2$。$\boldsymbol F=(y,z,x)$ 的旋度 $\nabla\times\boldsymbol F=(-1,-1,-1)$，于是
    
    $$\oint_L\boldsymbol F\cdot\mathrm{d}\boldsymbol r=\iint_\Sigma\frac{-3}{\sqrt3}\,\mathrm{d}S=-\sqrt3\,\pi a^2.$$

## 相关页面

- 先修：[空间解析几何与向量代数](space-analytic-geometry.md) 与 [多元函数微分学](multivariable-differential.md)：本页用到的曲面方程、偏导与 Jacobi 矩阵。
- 后续：[向量场与微分形式](vector-fields-forms.md) 与 [数学物理方程与定解问题](../math-physics/pde-modeling.md)：散度、旋度、势函数与统一形式的严格发展，以及守恒律的散度形式。
- 索引：[微积分](index.md)：本区目录与阅读顺序。
