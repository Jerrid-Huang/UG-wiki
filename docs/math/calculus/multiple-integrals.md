# 重积分与场论公式

一元积分沿一条曲线累加，而物理量通常分布在面上或体里：电荷充满体积，压力作用在曲面上。本页把积分推广到平面区域、空间区域、曲线与曲面四类对象上，并把第一类积分与第二类积分的换算写成方向余弦与法向量的语言。核心结果是 Green、Gauss、Stokes 三个公式，它们说的是同一件事：区域内部的导数之和等于边界上的积分，而散度与旋度正是这件事的局部密度。

!!! tip "前置与后续"
    前置：[空间解析几何与向量代数](space-analytic-geometry.md) 中的向量、平面与曲面方程，[多元函数微分学](multivariable-differential.md) 中的偏导与 Jacobi 矩阵，以及[一元函数积分学](single-variable-integral.md) 的积分基础。
    
    后续：用微分形式统一三公式见[向量场与微分形式](vector-fields-forms.md)；[数学物理方程与定解问题](../math-physics/pde-modeling.md) 用 Gauss 公式把守恒律写成散度形式；[麦克斯韦方程组与电磁波](../../physics/electromagnetism/maxwell-waves.md) 是 Gauss 与 Stokes 两公式最直接的物理应用。

## 1. 二重积分与三重积分

面积与体积是积分的度量单位：分割区域、在每小块上取点、求和、取极限。与一元积分相比，唯一的新东西是小块的度量——面积元 $\mathrm{d}\sigma$ 与体积元 $\mathrm{d}V$。

!!! abstract "定义 1.1（二重积分与三重积分）"
    设 $f(x,y)$ 在有界闭区域 $D$ 上有界。把 $D$ 分成 $n$ 小块，第 $k$ 块的面积记为 $\Delta\sigma_k$，在其中任取一点 $(\xi_k,\eta_k)$，作 Riemann 和
    
    $$\sum_{k=1}^{n}f(\xi_k,\eta_k)\,\Delta\sigma_k.$$
    
    若当各块直径的最大值 $\lambda\to0$ 时该极限存在，且与分割方式、取点方式无关，则称此极限为 $f$ 在 $D$ 上的**二重积分**（double integral），记作 $\iint_D f(x,y)\,\mathrm{d}\sigma$，其中 $\mathrm{d}\sigma=\mathrm{d}x\,\mathrm{d}y$ 是**面积元素**；$f$ 连续时积分必存在。
    
    对三元函数作同样的分割与和式 $\sum_k f(\xi_k,\eta_k,\zeta_k)\,\Delta V_k$，极限记作 $\iiint_\Omega f\,\mathrm{d}V$，其中 $\mathrm{d}V=\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$ 是**体积元素**。若 $\Omega=\{(x,y,z):(x,y)\in D,\ z_1(x,y)\le z\le z_2(x,y)\}$，则投影法给出
    
    $$\iiint_\Omega f\,\mathrm{d}V=\iint_D\left(\int_{z_1(x,y)}^{z_2(x,y)}f(x,y,z)\,\mathrm{d}z\right)\mathrm{d}\sigma.$$
    
    两个积分都有线性性、区域可加性与保序性。若 $m$ 与 $M$ 分别是 $f$ 在区域上的最小值与最大值，则得估值 $m\,|\Omega|\le\iiint_\Omega f\,\mathrm{d}V\le M\,|\Omega|$ 与积分中值定理。

!!! abstract "定理 1.1（Fubini 定理）"
    设 $D$ 为 $x$ 型区域 $D=\{(x,y):a\le x\le b,\ \varphi_1(x)\le y\le\varphi_2(x)\}$，其中 $\varphi_1,\varphi_2$ 连续，$f$ 在 $D$ 上连续，则
    
    $$\iint_D f(x,y)\,\mathrm{d}\sigma=\int_a^b\left(\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,\mathrm{d}y\right)\mathrm{d}x.$$
    
    若 $D$ 为 $y$ 型区域 $D=\{(x,y):c\le y\le d,\ \psi_1(y)\le x\le\psi_2(y)\}$，则有先对 $x$ 后对 $y$ 的对称公式。

定义本身只保证存在性，不能直接拿来算。Fubini 定理把二维极限降为两次一维极限：固定 $x$ 沿竖直方向积出截面，再沿 $x$ 方向累加。所以算二重积分的第一步永远是画图、判断区域型别；边界越怪，越应该先换坐标（下节）。

## 2. 换元公式与 Jacobi 因子

积分值只依赖函数与区域本身，与用什么坐标描述无关。但坐标会改变边界：圆、球、柱在直角坐标下都带根号，换坐标后边界变成常数、累次积分的上下限也随之简化（柱面、球面、锥面这些二次曲面的方程见[空间解析几何与向量代数](space-analytic-geometry.md)）；代价是面积元要乘一个放大因子。

!!! abstract "定理 2.1（二重积分换元公式）"
    设变换 $x=x(u,v),\ y=y(u,v)$ 在 $uv$ 平面的区域 $\Omega$ 内有一阶连续偏导，把 $\Omega$ 一一映到 $D$，且在 $\Omega$ 内部 **Jacobi 行列式**（Jacobian）
    
    $$J(u,v)=\frac{\partial(x,y)}{\partial(u,v)}=\begin{vmatrix}x_u & x_v\\ y_u & y_v\end{vmatrix}$$
    
    处处不为零，$f$ 在 $D$ 上连续，则
    
    $$\iint_D f(x,y)\,\mathrm{d}x\,\mathrm{d}y=\iint_\Omega f\big(x(u,v),y(u,v)\big)\,\big|J(u,v)\big|\,\mathrm{d}u\,\mathrm{d}v.$$

??? note "推导"
    **要证**：$D$ 上的二重积分等于 $f$ 换元后乘以 $\big|J\big|$ 在 $\Omega$ 上的二重积分。
    **已知**：分割与 Riemann 和的定义（定义 1.1），变换的一阶连续偏导与 Jacobi 行列式（定理 2.1），且 $J\ne0$。
    **第一步**：看一个无穷小的面积单元。$\Omega$ 上边长为 $\Delta u,\Delta v$ 的小矩形被映成 $xy$ 平面上的小曲边四边形；由一阶 Taylor 展开，它的两条边近似为 $(x_u\Delta u,y_u\Delta u)$ 与 $(x_v\Delta v,y_v\Delta v)$，故面积的主部是这两个向量张成的四边形面积
    
    $$\big|x_u y_v-y_u x_v\big|\,\Delta u\,\Delta v=\big|J(u,v)\big|\,\Delta u\,\Delta v,$$
    
    即 $\mathrm{d}\sigma=\big|J\big|\,\mathrm{d}u\,\mathrm{d}v$。
    **第二步**：把局部结论拼成积分。对 $\Omega$ 作分割，第 $k$ 块映到 $D$ 中一块像，在像内取点 $(\xi_k,\eta_k)$ 记 $f_k=f(\xi_k,\eta_k)$，于是 $D$ 上的 Riemann 和可改写成 $\Omega$ 上的 Riemann 和
    
    $$\sum_k f_k\,\big|J(u_k,v_k)\big|\,\Delta u_k\,\Delta v_k,$$
    
    分块加密时曲边四边形与平行四边形之差是高阶小量、趋于零，两和式的极限相同。
    **结论**：换元后积分值不变，定理 2.1 的公式成立。 $\square$

!!! abstract "定理 2.2（三种坐标系的面积元与体积元）"
    记 $\theta$ 为方位角（$xy$ 平面内的转角），$\varphi$ 为与 $z$ 轴的夹角。极坐标 $x=r\cos\theta,\ y=r\sin\theta$ 的 Jacobi 行列式为 $r$；柱坐标在它上面再加 $z$；球坐标 $x=\rho\sin\varphi\cos\theta,\ y=\rho\sin\varphi\sin\theta,\ z=\rho\cos\varphi$ 的 Jacobi 行列式为 $\rho^2\sin\varphi$。于是
    
    $$\mathrm{d}\sigma=r\,\mathrm{d}r\,\mathrm{d}\theta,\qquad \mathrm{d}V=r\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}z,\qquad \mathrm{d}V=\rho^2\sin\varphi\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta.$$
    
    因子逐个可读：$\rho$ 方向伸长为 $1$，$\varphi$ 方向为 $\rho\,\mathrm{d}\varphi$，$\theta$ 方向为 $\rho\sin\varphi\,\mathrm{d}\theta$，三者相乘就是体积元。

球坐标的 $\varphi$ 是从 $z$ 轴量起的角，不是平面极角，混用两者是最常见的错误来源；描述区域时顺序也要固定：先 $\theta$（$0\le\theta\le2\pi$），再 $\varphi$，最后 $\rho$。

三重积分同样可以换元：把 $J$ 换成 $3\times3$ 的 Jacobi 行列式 $\partial(x,y,z)/\partial(u,v,w)$ 即可，绝对值仍是体积放大率，定理 2.1 的推导一字不改。柱坐标与球坐标正是它的两个特例。

## 3. 第一类积分：对弧长、对面积

质量并不总摊在体积里：一段细丝的密度沿曲线分布，一张薄壳的电荷沿曲面分布。把“密度乘以长度”和“密度乘以面积”写成极限，就是第一类积分；它们只看几何对象本身，与走向、正反面无关。

!!! abstract "定义 3.1（第一类曲线积分与曲面积分）"
    设 $L$ 是逐段光滑曲线，用分点把它分成 $n$ 小段，第 $k$ 段弧长为 $\Delta s_k$，段上取点 $P_k$，则
    
    $$\int_L f\,\mathrm{d}s=\lim_{\lambda\to0}\sum_{k=1}^{n}f(P_k)\,\Delta s_k$$
    
    称为 $f$ 沿 $L$ 的**第一类曲线积分**（对弧长）。若 $L$ 由 $\boldsymbol{r}(t)=(x(t),y(t),z(t))$（$\alpha\le t\le\beta$）给出，则 $\mathrm{d}s=|\boldsymbol{r}'(t)|\,\mathrm{d}t=\sqrt{x'^2+y'^2+z'^2}\,\mathrm{d}t$。
    
    把弧长换为曲面面积，得**第一类曲面积分**（对面积）$\iint_\Sigma f\,\mathrm{d}S$。若 $\Sigma:z=z(x,y)$，$(x,y)\in D$，则 $\mathrm{d}S=\sqrt{1+z_x^2+z_y^2}\,\mathrm{d}x\,\mathrm{d}y$；由参数式 $\boldsymbol{r}(u,v)$ 给出时，$\mathrm{d}S=|\boldsymbol{r}_u\times\boldsymbol{r}_v|\,\mathrm{d}u\,\mathrm{d}v$。

于是细丝的 $m=\int_L\rho\,\mathrm{d}s$、薄壳的 $m=\iint_\Sigma\rho\,\mathrm{d}S$，质心与转动惯量也由同类积分给出。注意 $\mathrm{d}s\ge0$、$\mathrm{d}S\ge0$，反向或翻面都不会变号。

曲面面积本身就是第一类曲面积分：$S=\iint_\Sigma\mathrm{d}S$。把球面 $x^2+y^2+z^2=a^2$ 参数化为 $\boldsymbol{r}(\varphi,\theta)=(a\sin\varphi\cos\theta,a\sin\varphi\sin\theta,a\cos\varphi)$，先算出 $|\boldsymbol{r}_\varphi\times\boldsymbol{r}_\theta|=a^2\sin\varphi$，于是

$$\iint_\Sigma\mathrm{d}S=\int_0^{2\pi}\mathrm{d}\theta\int_0^{\pi}a^2\sin\varphi\,\mathrm{d}\varphi=4\pi a^2.$$

曲线与曲面的面积元分别由 $|\boldsymbol{r}'|$ 与 $|\boldsymbol{r}_u\times\boldsymbol{r}_v|$ 给出，这是第一类积分最实用的计算公式。

## 4. 第二类积分与 Green 公式

功是力与位移的内积，通量是场与面元法向分量的内积。这类积分要把切向量、法向量的方向编码进去，于是有第二类积分；它们与第一类积分只差一个方向余弦。

!!! abstract "定义 4.1（第二类曲线积分与曲面积分）"
    设有向曲线 $L$ 的单位切向量方向余弦为 $\cos\alpha,\cos\beta,\cos\gamma$，则
    
    $$\int_L P\,\mathrm{d}x+Q\,\mathrm{d}y+R\,\mathrm{d}z=\int_L(P\cos\alpha+Q\cos\beta+R\cos\gamma)\,\mathrm{d}s=\int_L\boldsymbol{F}\cdot\mathrm{d}\boldsymbol{r}$$
    
    称为**第二类曲线积分**（对坐标），即向量场 $\boldsymbol{F}=(P,Q,R)$ 沿 $L$ 做的功；$L$ 反向则变号。
    
    对指定侧的分片光滑曲面 $\Sigma$，取该侧的单位法向量 $\boldsymbol{n}=(\cos\alpha,\cos\beta,\cos\gamma)$，则
    
    $$\iint_\Sigma P\,\mathrm{d}y\,\mathrm{d}z+Q\,\mathrm{d}z\,\mathrm{d}x+R\,\mathrm{d}x\,\mathrm{d}y=\iint_\Sigma\boldsymbol{F}\cdot\boldsymbol{n}\,\mathrm{d}S$$
    
    称为**第二类曲面积分**，即 $\boldsymbol{F}$ 穿过 $\Sigma$ 的**通量**（flux）；换成另一侧则变号。

两个积分都有明确的物理读法：在流速场 $\boldsymbol{v}$ 中，$\iint_\Sigma\boldsymbol{v}\cdot\boldsymbol{n}\,\mathrm{d}S$ 是单位时间穿出曲面的净流量；在力场 $\boldsymbol{F}$ 中，$\int_L\boldsymbol{F}\cdot\mathrm{d}\boldsymbol{r}$ 是沿 $L$ 做的功。两者都依赖方向，计算之前必须先定好方向。

!!! abstract "定理 4.1（Green 公式）"
    设 $D$ 由逐段光滑闭曲线 $L$ 围成，$P,Q$ 在 $D$ 及其边界上有一阶连续偏导，$L$ 取**正方向**（沿 $L$ 前进时 $D$ 恒在左侧，外边界即逆时针），则
    
    $$\oint_L P\,\mathrm{d}x+Q\,\mathrm{d}y=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\mathrm{d}x\,\mathrm{d}y.$$

??? note "证明"
    **要证**：在定理 4.1 的条件下 $\oint_L P\,\mathrm{d}x+Q\,\mathrm{d}y=\iint_D\big(Q_x-P_y\big)\,\mathrm{d}\sigma$。
    **已知**：$P,Q$ 有连续偏导（定理 4.1）；先设 $D$ 为 $x$ 型区域 $\{(x,y):a\le x\le b,\ \varphi_1(x)\le y\le\varphi_2(x)\}$（定理 1.1）；$L$ 的正方向由下边界 $y=\varphi_1(x)$ 自左向右、上边界 $y=\varphi_2(x)$ 自右向左拼成。
    **第一步**：先算 $P\,\mathrm{d}x$ 的一半。沿下边界 $y=\varphi_1(x)$ 自左向右、沿上边界 $y=\varphi_2(x)$ 自右向左，两段都以 $x$ 为参数，故
    
    $$\oint_L P\,\mathrm{d}x=\int_a^b\big[P(x,\varphi_1(x))-P(x,\varphi_2(x))\big]\mathrm{d}x.$$
    
    **第二步**：把二重积分化为累次积分，再对 $y$ 用微积分基本定理。由定理 1.1，
    
    $$\iint_D\frac{\partial P}{\partial y}\,\mathrm{d}\sigma=\int_a^b\big[P(x,\varphi_2(x))-P(x,\varphi_1(x))\big]\mathrm{d}x,$$
    
    它与第一步的右端互为相反数，即 $\oint_L P\,\mathrm{d}x=-\iint_D P_y\,\mathrm{d}\sigma$。对 $Q\,\mathrm{d}y$ 用同一论证（把 $D$ 看作 $y$ 型区域）得 $\oint_L Q\,\mathrm{d}y=\iint_D Q_x\,\mathrm{d}\sigma$；若 $D$ 不是单一型区域，先用平行于坐标轴的直线把它切成若干 $x$ 型与 $y$ 型的并，再逐块相加。
    **结论**：两块相加即得 $\oint_L P\,\mathrm{d}x+Q\,\mathrm{d}y=\iint_D(Q_x-P_y)\,\mathrm{d}\sigma$。 $\square$

!!! abstract "推论 4.1（用曲线积分求面积）"
    在定理 4.1 中取 $P=-y/2$、$Q=x/2$，则 $Q_x-P_y=1$，故平面区域 $D$ 的面积为
    
    $$|D|=\frac12\oint_L x\,\mathrm{d}y-y\,\mathrm{d}x.$$

同法可得路径无关的判据：在单连通区域内若 $P_y=Q_x$，则 $\int_L P\,\mathrm{d}x+Q\,\mathrm{d}y$ 与路径无关，$\boldsymbol{F}$ 有势函数 $u$（$u_x=P$，$u_y=Q$），且 $P\,\mathrm{d}x+Q\,\mathrm{d}y=\mathrm{d}u$ 是全微分；此时沿任何闭曲线的环量为零。

## 5. Gauss 公式、Stokes 公式与统一形式

Green 公式给出平面结论：区域内部的导数积分等于边界上的积分。把这件事抬到空间，边界可以换成闭曲面（总通量）或一般曲面（环量），就分别得到 Gauss 与 Stokes 公式。

!!! abstract "定理 5.1（Gauss 公式）"
    设 $\Omega$ 是分片光滑闭曲面 $\Sigma$ 所围的空间闭区域，$\Sigma$ 取外侧，$P,Q,R$ 在 $\Omega$ 上有一阶连续偏导，则
    
    $$\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\right)\mathrm{d}V=\iint_\Sigma P\,\mathrm{d}y\,\mathrm{d}z+Q\,\mathrm{d}z\,\mathrm{d}x+R\,\mathrm{d}x\,\mathrm{d}y.$$
    
    右端是 $\boldsymbol{F}$ 穿出闭曲面的总通量，左端是散度的体积分：**通量等于散度的体积分**。

??? note "推导"
    **要证**：$\iint_\Sigma R\,\mathrm{d}x\,\mathrm{d}y=\iiint_\Omega R_z\,\mathrm{d}V$（另两项对 $P$、对 $Q$ 完全同法）。
    **已知**：第二类曲面积分的定义（定义 4.1）；投影式 $\Omega=\{(x,y,z):(x,y)\in D,\ z_1(x,y)\le z\le z_2(x,y)\}$（定义 1.1）；$\Sigma$ 由上半片、下半片与母线平行于 $z$ 轴的侧面组成，侧面法向的 $z$ 分量为零。
    **第一步**：化体积分。由定义 1.1 的投影式与微积分基本定理，先对 $z$ 积出
    
    $$\iiint_\Omega R_z\,\mathrm{d}V=\iint_D\big[R(x,y,z_2(x,y))-R(x,y,z_1(x,y))\big]\mathrm{d}\sigma.$$
    
    **第二步**：化曲面积分。上半片外侧法向的 $z$ 分量朝上、下半片朝下，按投影计算时两者符号相反，侧面贡献为零，故
    
    $$\iint_\Sigma R\,\mathrm{d}x\,\mathrm{d}y=\iint_D R(x,y,z_2)\,\mathrm{d}\sigma-\iint_D R(x,y,z_1)\,\mathrm{d}\sigma,$$
    
    与第一步的结果相同。对 $P$、$Q$ 重复论证后相加即得公式；若 $\Omega$ 不是标准形，沿平行于坐标轴的方向切成标准块再相加。
    **结论**：穿过闭曲面的通量等于散度的体积分，Gauss 公式成立。 $\square$

!!! abstract "定理 5.2（Stokes 公式）"
    设 $\Sigma$ 是分片光滑有向曲面，边界 $\partial\Sigma$ 为逐段光滑闭曲线，其方向与 $\Sigma$ 的单位法向量 $\boldsymbol{n}$ 成右手系，$P,Q,R$ 在含 $\Sigma$ 的区域上有一阶连续偏导，则
    
    $$\oint_{\partial\Sigma}P\,\mathrm{d}x+Q\,\mathrm{d}y+R\,\mathrm{d}z=\iint_\Sigma\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right)\mathrm{d}y\,\mathrm{d}z+\left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right)\mathrm{d}z\,\mathrm{d}x+\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\mathrm{d}x\,\mathrm{d}y,$$
    
    即 $\oint_{\partial\Sigma}\boldsymbol{F}\cdot\mathrm{d}\boldsymbol{r}=\iint_\Sigma(\nabla\times\boldsymbol{F})\cdot\boldsymbol{n}\,\mathrm{d}S$：**沿边界的环量等于旋度的通量**。

??? note "证明思路"
    与 Gauss 公式平行：把 $\Sigma$ 局部写成 $z=z(x,y)$，则 $\oint_{\partial\Sigma}P\,\mathrm{d}x=\oint_{\partial D}P(x,y,z(x,y))\,\mathrm{d}x$，用 Green 公式（定理 4.1）化成 $\iint_D$ 上的积分；再由 $\boldsymbol{n}\,\mathrm{d}S=(-z_x,-z_y,1)\,\mathrm{d}x\,\mathrm{d}y$ 就得到 $P_z\,\mathrm{d}z\,\mathrm{d}x-P_y\,\mathrm{d}x\,\mathrm{d}y$ 对应的两项，其余两项对另两个坐标面重复，一般曲面分片线性化即可。

这两个量就是三个公式的局部形式：

$$\nabla\cdot\boldsymbol{F}=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z},\qquad \nabla\times\boldsymbol{F}=\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z},\ \frac{\partial P}{\partial z}-\frac{\partial R}{\partial x},\ \frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right).$$

它们也能写成与坐标无关的极限形式，只用到通量与环量本身：

$$\operatorname{div}\boldsymbol{F}(M)=\lim_{\Omega\to M}\frac{1}{|\Omega|}\iint_{\partial\Omega}\boldsymbol{F}\cdot\boldsymbol{n}\,\mathrm{d}S,\qquad \left(\nabla\times\boldsymbol{F}\right)\cdot\boldsymbol{n}=\lim_{S\to M}\frac{1}{|S|}\oint_{\partial S}\boldsymbol{F}\cdot\mathrm{d}\boldsymbol{r}.$$

$\nabla\cdot\boldsymbol{F}$ 是**通量体密度**：它等于无穷小闭曲面上的通量除以体积，正值为源、负值为汇。$\nabla\times\boldsymbol{F}$ 是**环量面密度**：它在 $\boldsymbol{n}$ 上的分量等于单位面积边界上的环量，度量场的涡旋程度。$\nabla\cdot\boldsymbol{F}=0$ 的场称**无源场**（如磁场，$\nabla\cdot\boldsymbol{B}=0$，没有磁单极）；$\nabla\times\boldsymbol{F}=0$ 的场称**无旋场**，在单连通区域内必有势函数，是保守场（推论 4.1）。静电场满足 $\nabla\cdot\boldsymbol{E}=\rho/\varepsilon_0$、$\nabla\times\boldsymbol{E}=0$，故 $\boldsymbol{E}=-\nabla u$；把这几条与磁场的一起写出来，就是[麦克斯韦方程组](../../physics/electromagnetism/maxwell-waves.md)。

!!! abstract "定理 5.3（统一形式）"
    记 $\Omega$ 为带边的 $k$ 维区域，$\partial\Omega$ 为其边界，$\omega$ 是 $k-1$ 次微分形式，$\mathrm{d}$ 为外微分，则
    
    $$\int_{\partial\Omega}\omega=\int_\Omega\mathrm{d}\omega.$$
    
    取 $k=1$ 得 Newton–Leibniz 公式 $\int_a^b\mathrm{d}f=f(b)-f(a)$；$k=2$ 在平面区域上得 Green 公式、在曲面上得 Stokes 公式；$k=3$ 得 Gauss 公式。差别只在区域与边界的维数：边界上的积分被搬成内部的导数积分，“取边界”与“求外微分”是同一对运算的两侧。

本页只把统一形式作为三大公式的收束；微分形式、外微分与一般 Stokes 公式的系统处理见[向量场与微分形式](vector-fields-forms.md)。

## 例题

!!! example "例 6.1（球坐标下的体积分）"
    用球坐标计算 $\displaystyle\iiint_\Omega(x^2+y^2+z^2)\,\mathrm{d}V$，其中 $\Omega:x^2+y^2+z^2\le a^2$。

??? note "解答"
    由定理 2.2 取球坐标：$x^2+y^2+z^2=\rho^2$，$\mathrm{d}V=\rho^2\sin\varphi\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta$，三个变量可分离，
    
    $$\iiint_\Omega(x^2+y^2+z^2)\,\mathrm{d}V=\int_0^{2\pi}\mathrm{d}\theta\int_0^{\pi}\sin\varphi\,\mathrm{d}\varphi\int_0^{a}\rho^4\,\mathrm{d}\rho=2\pi\cdot2\cdot\frac{a^5}{5}=\frac{4\pi a^5}{5}.$$
    
    用对称性可以检验：$\iiint_\Omega z^2\,\mathrm{d}V=2\pi\cdot\frac23\cdot\frac{a^5}{5}=\frac{4\pi a^5}{15}$，三个坐标方向的贡献之和恰为 $\frac{4\pi a^5}{5}$。

!!! example "例 6.2（用 Green 公式算三角形边界上的积分）"
    计算 $\displaystyle\oint_L(2x-y+4)\,\mathrm{d}x+(5y+3x-6)\,\mathrm{d}y$，$L$ 是以 $(0,0),(3,0),(3,2)$ 为顶点的三角形的边界，取正方向。

??? note "解答"
    $P=2x-y+4$，$Q=5y+3x-6$，故 $Q_x-P_y=3-(-1)=4$。由 Green 公式（定理 4.1），积分等于 $4$ 乘三角形面积：
    
    $$\oint_L(2x-y+4)\,\mathrm{d}x+(5y+3x-6)\,\mathrm{d}y=4\cdot\frac{3\cdot2}{2}=12.$$
    
    逐段参数化也能算，但三条边上要分别写出 $\mathrm{d}x,\mathrm{d}y$ 并检查方向，符号容易出错；Green 公式把这部分工作换成了区域面积。

!!! example "例 6.3（用 Gauss 公式算球面通量）"
    计算 $\displaystyle\iint_\Sigma x^3\,\mathrm{d}y\,\mathrm{d}z+y^3\,\mathrm{d}z\,\mathrm{d}x+z^3\,\mathrm{d}x\,\mathrm{d}y$，$\Sigma$ 是球面 $x^2+y^2+z^2=a^2$，取外侧。

??? note "解答"
    这里 $\boldsymbol{F}=(x^3,y^3,z^3)$，散度 $\nabla\cdot\boldsymbol{F}=3(x^2+y^2+z^2)$，由 Gauss 公式（定理 5.1）与例 6.1 的结果
    
    $$\iint_\Sigma x^3\,\mathrm{d}y\,\mathrm{d}z+y^3\,\mathrm{d}z\,\mathrm{d}x+z^3\,\mathrm{d}x\,\mathrm{d}y=3\iiint_\Omega(x^2+y^2+z^2)\,\mathrm{d}V=\frac{12\pi a^5}{5}.$$
    
    若按定义直接投影，球面要拆成上下两片，每片还带分母 $\sqrt{a^2-x^2-y^2}$；Gauss 公式把它换成一个可分离的体积分。

## 习题

1. 用柱坐标计算 $\displaystyle\iiint_\Omega z\,\mathrm{d}V$，$\Omega$ 为上半球 $x^2+y^2+z^2\le a^2$、$z\ge0$。
2. 计算 $\displaystyle\oint_L(2xy^3-y^2\cos x)\,\mathrm{d}x+(3x^2y^2-2y\sin x)\,\mathrm{d}y$，$L$ 为任一取正向的逐段光滑闭曲线。
3. 用 Stokes 公式计算 $\displaystyle\oint_L y\,\mathrm{d}x+z\,\mathrm{d}y+x\,\mathrm{d}z$，$L$ 是平面 $x+y+z=0$ 与球面 $x^2+y^2+z^2=a^2$ 的交线，方向与法向量 $(1,1,1)$ 成右手系。

??? note "习题答案"
    **1.** 柱坐标下 $\mathrm{d}V=r\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}z$，$z$ 从 $0$ 到 $\sqrt{a^2-r^2}$，故
    
    $$\iiint_\Omega z\,\mathrm{d}V=\int_0^{2\pi}\mathrm{d}\theta\int_0^{a}r\,\mathrm{d}r\int_0^{\sqrt{a^2-r^2}}z\,\mathrm{d}z=2\pi\int_0^{a}\frac{r(a^2-r^2)}{2}\,\mathrm{d}r=\frac{\pi a^4}{4}.$$
    
    **2.** $P_y=6xy^2-2y\cos x=Q_x$，由 Green 公式（定理 4.1）积分等于 $\iint_D(Q_x-P_y)\,\mathrm{d}\sigma=0$：这正是保守场的判据，沿任何闭曲线的环量为零。
    
    **3.** 取 $\Sigma$ 为平面 $x+y+z=0$ 上被 $L$ 围住的圆盘，其法向量 $\boldsymbol{n}=(1,1,1)/\sqrt3$；该平面过球心，故圆盘半径为 $a$，面积 $\pi a^2$。$\boldsymbol{F}=(y,z,x)$ 的旋度 $\nabla\times\boldsymbol{F}=(-1,-1,-1)$，于是
    
    $$\oint_L\boldsymbol{F}\cdot\mathrm{d}\boldsymbol{r}=\iint_\Sigma\frac{-3}{\sqrt3}\,\mathrm{d}S=-\sqrt3\,\pi a^2.$$

## 相关页面

- 先修：[空间解析几何与向量代数](space-analytic-geometry.md)、[多元函数微分学](multivariable-differential.md)
- 本区索引：[微积分](index.md)
- 后续：[数学物理方程与定解问题](../math-physics/pde-modeling.md)
- 应用：[麦克斯韦方程组与电磁波](../../physics/electromagnetism/maxwell-waves.md)
- 微分形式、外微分与广义 Stokes 公式见 [向量场与微分形式](vector-fields-forms.md)。
