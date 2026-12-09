# 氢原子与角动量

氢原子是唯一可以精确求解的原子：一个质子与一个电子在库仑势中运动。本页先在球坐标下把两体定态方程分离为角向与径向两部分，得到角动量的本征值、球谐函数与氢原子能级公式，再用波函数的模方说明电子云与轨道磁矩，最后导出正常 Zeeman 效应。这套结果是自旋、多电子原子乃至量子信息各页的共同出发点。

!!! tip "前置与后续"
    前置：[薛定谔方程与一维定态问题](schrodinger.md) 中的定态方程与束缚态概念，[物理量的测量与算符](measurement.md) 中的算符、本征方程与对易关系；球坐标分离变量的数学细节见 [分离变量法](../../math/math-physics/separation.md)。后续：[自旋与泡利矩阵](spin.md) 加入内禀自由度，[交换对称性与多电子原子](many-electron.md) 把结论推广到多电子体系。

## 1. 球坐标下的定态方程

### 1.1 两体问题与相对运动

氢原子由质量为 $m_p$ 的质子与质量为 $m_e$ 的电子组成，二者之间的库仑势为

$$V(r)=-\frac{e^{2}}{4\pi\epsilon_0}\frac{1}{r},$$

它只依赖于电子到核的距离 $r=|\boldsymbol{r}_2-\boldsymbol{r}_1|$，与方向无关，称为**中心力场**（central force field）。中心力场中角动量守恒，因此球坐标是自然的求解坐标。

引入相对坐标 $\boldsymbol{r}=\boldsymbol{r}_2-\boldsymbol{r}_1$ 与质心坐标 $\boldsymbol{R}=(m_1\boldsymbol{r}_1+m_2\boldsymbol{r}_2)/(m_1+m_2)$ 后，动能算符分解为质心项与相对项，总波函数写成 $\Psi(\boldsymbol{R},\boldsymbol{r})=e^{i\boldsymbol{K}\cdot\boldsymbol{R}}\psi(\boldsymbol{r})$。质心运动不反映原子内部结构，内部能级只由相对运动波函数 $\psi(\boldsymbol{r})$ 满足的方程决定，其中的质量应换成**约化质量**（reduced mass）

$$\mu=\frac{m_pm_e}{m_p+m_e}\approx 0.9995\,m_e.$$

### 1.2 球坐标下的分离变量

!!! abstract "定理 1.1（中心力场的分离变量）"
    设势能只依赖于 $r$。在球坐标 $(r,\theta,\phi)$ 下，拉普拉斯算符分解为
    
    $$\nabla^{2}=\frac{1}{r^{2}}\frac{\partial}{\partial r}\left(r^{2}\frac{\partial}{\partial r}\right)-\frac{\hat{L}^{2}}{\hbar^{2}r^{2}},$$
    
    其中 $\hat{L}^{2}$ 为总角动量算符，只作用于角度变量。于是定态波函数可以分离为 $\psi(r,\theta,\phi)=R(r)Y(\theta,\phi)$，角向部分与径向部分各自满足一个本征方程。

??? note "推导"
    **目标**：把 $\psi=R(r)Y(\theta,\phi)$ 代入定态方程，将其分离为角向方程 $\hat{L}^{2}Y=\lambda\hbar^{2}Y$ 与关于 $u=rR$ 的径向方程。
    
    把 $\psi=R(r)Y(\theta,\phi)$ 代入 $\left[-\frac{\hbar^{2}}{2\mu}\nabla^{2}+V(r)\right]\psi=E\psi$，两边乘以 $r^{2}/(RY)$，得到
    
    $$\frac{1}{R}\frac{d}{dr}\left(r^{2}\frac{dR}{dr}\right)+\frac{2\mu r^{2}}{\hbar^{2}}\bigl[E-V(r)\bigr]=\frac{1}{\hbar^{2}Y}\hat{L}^{2}Y.$$
    
    左端只含 $r$，右端只含 $\theta,\phi$，故两端只能同等于一个常数，记作 $\lambda$。角向方程成为 $\hat{L}^{2}Y=\lambda\hbar^{2}Y$；把 $\lambda=l(l+1)$ 代回并令 $u(r)=rR(r)$，径向方程化为
    
    $$\left[-\frac{\hbar^{2}}{2\mu}\frac{d^{2}}{dr^{2}}+\frac{\hbar^{2}l(l+1)}{2\mu r^{2}}+V(r)\right]u(r)=Eu(r).$$
    
    第二项称为**离心势**（centrifugal potential），它把角动量的影响归结为一个附加的一维势垒。$\square$

角向方程决定 $\lambda$ 的取值，径向方程决定能量。求解顺序是：先由球谐函数的本征值得到 $\lambda=l(l+1)$，再代入径向方程求 $E$ 与 $R(r)$。

## 2. 角动量算符与球谐函数

### 2.1 角动量算符及其对易关系

经典轨道角动量为 $\boldsymbol{L}=\boldsymbol{r}\times\boldsymbol{p}$。量子化后得到

$$\hat{L}_x=\hat{y}\hat{p}_z-\hat{z}\hat{p}_y,\qquad \hat{L}_y=\hat{z}\hat{p}_x-\hat{x}\hat{p}_z,\qquad \hat{L}_z=\hat{x}\hat{p}_y-\hat{y}\hat{p}_x.$$

在球坐标下它们只含角度导数，例如 $\hat{L}_z=-i\hbar\dfrac{\partial}{\partial\phi}$。三个分量不对易，这决定了角动量没有确定的空间指向。

!!! abstract "定义 2.1（角动量算符与升降算符）"
    称 $\hat{L}_x,\hat{L}_y,\hat{L}_z$ 为**轨道角动量算符**（orbital angular momentum operator），它们满足对易关系
    
    $$[\hat{L}_i,\hat{L}_j]=i\hbar\epsilon_{ijk}\hat{L}_k,\qquad [\hat{L}^{2},\hat{L}_i]=0.$$
    
    定义**升降算符**（ladder operators）$\hat{L}_{\pm}=\hat{L}_x\pm i\hat{L}_y$，则 $[\hat{L}_z,\hat{L}_{\pm}]=\pm\hbar\hat{L}_{\pm}$，$[\hat{L}^{2},\hat{L}_{\pm}]=0$。

!!! abstract "命题 2.1（角动量算符的分量对易关系）"
    定义 2.1 引入的轨道角动量算符 $\hat{L}_x,\hat{L}_y,\hat{L}_z$ 满足
    
    $$[\hat{L}_x,\hat{L}_y]=i\hbar\hat{L}_z,\qquad [\hat{L}_y,\hat{L}_z]=i\hbar\hat{L}_x,\qquad [\hat{L}_z,\hat{L}_x]=i\hbar\hat{L}_y,$$
    
    即 $[\hat{L}_i,\hat{L}_j]=i\hbar\epsilon_{ijk}\hat{L}_k$，其中 $\epsilon_{ijk}$ 为 Levi-Civita 符号。

??? note "证明"
    **要证**：$[\hat{L}_x,\hat{L}_y]=i\hbar\hat{L}_z$，其余两个对易式由 $x,y,z$ 的轮换得到。
    
    只需验证 $[\hat{L}_x,\hat{L}_y]=i\hbar\hat{L}_z$，其余分量由轮换得到。利用 $[\hat{x}_i,\hat{p}_j]=i\hbar\delta_{ij}$ 与 $[\hat{x}_i,\hat{x}_j]=[\hat{p}_i,\hat{p}_j]=0$，展开
    
    $$[\hat{L}_x,\hat{L}_y]=[\hat{y}\hat{p}_z-\hat{z}\hat{p}_y,\hat{z}\hat{p}_x-\hat{x}\hat{p}_z].$$
    
    四项中只有 $[\hat{y}\hat{p}_z,\hat{z}\hat{p}_x]=\hat{y}[\hat{p}_z,\hat{z}]\hat{p}_x=-i\hbar\hat{y}\hat{p}_x$ 与 $[\hat{z}\hat{p}_y,\hat{x}\hat{p}_z]=\hat{x}[\hat{z},\hat{p}_z]\hat{p}_y=i\hbar\hat{x}\hat{p}_y$ 非零，其余两项因同一分量的坐标与动量不对易但被不同分量隔开而为零。相加得 $[\hat{L}_x,\hat{L}_y]=i\hbar(\hat{x}\hat{p}_y-\hat{y}\hat{p}_x)=i\hbar\hat{L}_z$。$\square$

### 2.2 本征值与球谐函数

!!! abstract "定理 2.1（角动量的本征值）"
    $\hat{L}^{2}$ 与 $\hat{L}_z$ 的共同本征态记作 $|l,m\rangle$，满足
    
    $$\hat{L}^{2}|l,m\rangle=l(l+1)\hbar^{2}|l,m\rangle,\qquad \hat{L}_z|l,m\rangle=m\hbar|l,m\rangle,$$
    
    其中 $l=0,1,2,\cdots$，$m=-l,-l+1,\cdots,l$。给定 $l$ 时共有 $2l+1$ 个不同的 $m$，即能级至少是 $(2l+1)$ 重简并的。

??? note "推导"
    **目标**：由升降算符的性质与恒等式 $\hat{L}^{2}=\hat{L}_{-}\hat{L}_{+}+\hat{L}_z^{2}+\hbar\hat{L}_z$ 推出 $\hat{L}^{2}$ 的本征值为 $l(l+1)\hbar^{2}$、$m=-l,\cdots,l$，且 $l$ 为非负整数。
    
    设 $\hat{L}^{2}$ 的本征值为 $\lambda\hbar^{2}$。由 $[\hat{L}^{2},\hat{L}_{\pm}]=0$ 知 $\hat{L}_{\pm}|l,m\rangle$ 仍是 $\hat{L}^{2}$ 的本征态；由 $[\hat{L}_z,\hat{L}_{\pm}]=\pm\hbar\hat{L}_{\pm}$ 知它把 $m$ 变为 $m\pm1$。
    
    由于 $\langle\hat{L}^{2}\rangle=\langle\hat{L}_x^{2}\rangle+\langle\hat{L}_y^{2}\rangle+\langle\hat{L}_z^{2}\rangle\ge \langle\hat{L}_z^{2}\rangle=m^{2}\hbar^{2}$，对固定的 $l$，$m$ 必须有上界与下界，记为 $m_{\max}=l$ 与 $m_{\min}=-l$。反复用 $\hat{L}_{+}$ 升到最高态时必须终止，即 $\hat{L}_{+}|l,l\rangle=0$。
    
    利用恒等式 $\hat{L}^{2}=\hat{L}_{-}\hat{L}_{+}+\hat{L}_z^{2}+\hbar\hat{L}_z$，作用在 $|l,l\rangle$ 上得 $\lambda\hbar^{2}=l^{2}\hbar^{2}+l\hbar^{2}=l(l+1)\hbar^{2}$，故 $\lambda=l(l+1)$。同理从最低态出发得 $m_{\min}=-l$，且 $l$ 必须为非负整数，否则阶梯无法在有限步内终止。$\square$

!!! abstract "定义 2.2（球谐函数）"
    角向本征函数记为**球谐函数**（spherical harmonics）
    
    $$Y_l^{m}(\theta,\phi)=(-1)^{m}\sqrt{\frac{(l-m)!(2l+1)}{4\pi(l+m)!}}\,P_l^{m}(\cos\theta)\,e^{im\phi},$$
    
    其中 $P_l^{m}$ 为连带 Legendre 多项式。它们满足正交归一性 $\int Y_l^{m*}Y_{l'}^{m'}\,d\Omega=\delta_{ll'}\delta_{mm'}$，并构成角度函数的完备基。

球谐函数的两条性质在后续计算中反复用到：宇称 $Y_l^{m}(\pi-\theta,\pi+\phi)=(-1)^{l}Y_l^{m}(\theta,\phi)$，以及复共轭关系 $Y_l^{m*}=(-1)^{m}Y_l^{-m}$。前者说明角量子数 $l$ 决定原子态的宇称，后者说明 $m$ 与 $-m$ 的态互为共轭。

!!! abstract "命题 2.2（球谐函数的宇称）"
    球谐函数 $Y_l^{m}(\theta,\phi)$（定义 2.2）在空间反演 $\boldsymbol{r}\to-\boldsymbol{r}$（即 $\theta\to\pi-\theta$、$\phi\to\pi+\phi$）下满足
    
    $$Y_l^{m}(\pi-\theta,\pi+\phi)=(-1)^{l}Y_l^{m}(\theta,\phi),$$
    
    即其宇称只由角量子数 $l$ 决定：$l$ 为偶数时为偶宇称，$l$ 为奇数时为奇宇称。

??? note "证明"
    **要证**：$r^{l}Y_l^{m}$ 是 $x,y,z$ 的 $l$ 次齐次多项式，故在 $\boldsymbol{r}\to-\boldsymbol{r}$ 下乘以 $(-1)^{l}$；而 $r\to r$ 不变，于是 $Y_l^{m}\to(-1)^{l}Y_l^{m}$。
    
    由 $x=r\sin\theta\cos\phi,\;y=r\sin\theta\sin\phi,\;z=r\cos\theta$ 可知，$r^{l}Y_l^{m}(\theta,\phi)$ 可以写成 $x,y,z$ 的 $l$ 次齐次多项式：因为 $P_l^{m}(\cos\theta)e^{im\phi}$ 中 $\cos\theta=z/r$，而 $\sin^{m}\theta\,e^{\pm im\phi}=(x\pm iy)^{m}/r^{m}$，两者相乘后乘以 $r^{l}$ 恰好消去全部分母。
    
    空间反演 $\boldsymbol{r}\to-\boldsymbol{r}$ 等价于 $x,y,z$ 同时变号。$l$ 次齐次多项式在反演下乘以 $(-1)^{l}$，故 $r^{l}Y_l^{m}$ 变号 $(-1)^{l}$，而 $r\to r$ 不变，于是 $Y_l^{m}\to(-1)^{l}Y_l^{m}$。$\square$

### 2.3 角向波函数的展开

由于 $\{Y_l^{m}\}$ 完备，任意角度分布都可展开为 $\psi(\theta,\phi)=\sum_{l,m}c_{lm}Y_l^{m}(\theta,\phi)$，系数由正交性给出 $c_{lm}=\int Y_l^{m*}\psi\,d\Omega$。测量 $\hat{L}^{2}$ 得 $l(l+1)\hbar^{2}$ 的概率为 $\sum_m|c_{lm}|^{2}$，测量 $\hat{L}_z$ 得 $m\hbar$ 的概率为 $|c_{lm}|^{2}$。

氢原子的实数轨道 $2p_x,2p_y,2p_z$ 并不是 $\hat{L}_z$ 的本征态，而是 $m=\pm1$ 本征态的线性组合。例如 $\psi_{2p_x}=(\psi_{2,1,-1}-\psi_{2,1,1})/\sqrt{2}$，$\psi_{2p_y}=(\psi_{2,1,1}+\psi_{2,1,-1})/(i\sqrt{2})$，$\psi_{2p_z}=\psi_{2,1,0}$。它们仍是 $\hat{L}^{2}$ 的本征态，但测量 $L_z$ 会以各半的概率得到 $\pm\hbar$。

## 3. 径向方程与能级

### 3.1 氢原子的能级公式

!!! abstract "定理 3.1（氢原子的能级与量子数）"
    氢原子束缚态的能量只依赖于主量子数 $n$：
    
    $$E_n=-\frac{\mu e^{4}}{32\pi^{2}\epsilon_0^{2}\hbar^{2}}\frac{1}{n^{2}}=E_0\frac{1}{n^{2}},\qquad E_0=-13.6\ \mathrm{eV},$$
    
    其中 $n=1,2,3,\cdots$。给定 $n$ 时 $l=0,1,\cdots,n-1$，$m=-l,\cdots,l$；不计自旋的简并度为 $\sum_{l=0}^{n-1}(2l+1)=n^{2}$，计入自旋后为 $2n^{2}$。

能级公式中的长度标尺是**玻尔半径**（Bohr radius）

$$a_0=\frac{4\pi\epsilon_0\hbar^{2}}{\mu e^{2}}\approx 0.529\ \text{Å},$$

它等于基态电子出现概率最大的半径（见 §4），也是原子物理的天然长度单位。

??? note "推导"
    **目标**：由 $\rho\to0$ 与 $\rho\to\infty$ 处的渐近行为设出 $u$，由级数截断条件 $\rho_0=2n$ 得到 $\kappa_n$，进而得到 $E_n=E_0/n^{2}$ 与 $l\le n-1$。
    
    对束缚态 $E<0$ 令 $\kappa=\sqrt{-2\mu E}/\hbar$，$\rho=\kappa r$，径向方程化为
    
    $$\left[\frac{d^{2}}{d\rho^{2}}-\frac{l(l+1)}{\rho^{2}}+\frac{\rho_0}{\rho}-1\right]u(\rho)=0,\qquad \rho_0=\frac{\mu e^{2}}{2\pi\epsilon_0\hbar^{2}\kappa}.$$
    
    当 $\rho\to\infty$ 时 $u\sim e^{-\rho}$（舍去发散的 $e^{\rho}$）；当 $\rho\to0$ 时 $u\sim\rho^{l+1}$（舍去发散的 $\rho^{-l}$）。于是设 $u=e^{-\rho}\rho^{l+1}v(\rho)$，代入得 $v$ 的方程，再令 $v=\sum_k c_k\rho^{k}$ 得到递推
    
    $$c_{k+1}=\frac{2(k+l+1)-\rho_0}{(k+1)(k+2l+2)}\,c_k.$$
    
    若级数不截断，则当 $k$ 很大时 $c_{k+1}\approx 2c_k/k$，从而 $v\sim e^{2\rho}$、$u\sim e^{\rho}$ 发散，不符合束缚态要求。故必须存在整数 $k_m$ 使分子为零，即 $\rho_0=2(k_m+l+1)=2n$。代回 $\kappa=2\mu e^{2}/(4\pi\epsilon_0\hbar^{2}\cdot2n)$ 即得 $E_n=E_0/n^{2}$，且 $l\le n-1$。$\square$

### 3.2 径向波函数与节点

径向波函数可用连带 Laguerre 多项式写出

$$R_{nl}(r)=\sqrt{\left(\frac{2Z}{na_0}\right)^{3}\frac{(n-l-1)!}{2n[(n+l)!]^{3}}}\,e^{-Zr/(na_0)}\left(\frac{2Zr}{na_0}\right)^{l}L_{n-l-1}^{2l+1}\left(\frac{2Zr}{na_0}\right),$$

其中 $Z$ 为核电荷数，对氢 $Z=1$。最低几个态为

$$R_{10}=2\left(\frac{Z}{a_0}\right)^{3/2}e^{-Zr/a_0},\qquad R_{20}=\frac{1}{\sqrt{8}}\left(\frac{Z}{a_0}\right)^{3/2}\left(2-\frac{Zr}{a_0}\right)e^{-Zr/(2a_0)},$$

$$R_{21}=\frac{1}{2\sqrt{6}}\left(\frac{Z}{a_0}\right)^{3/2}\frac{Zr}{a_0}e^{-Zr/(2a_0)}.$$

$R_{nl}$ 在 $r>0$ 上的零点个数（不计 $r=0$ 与无穷远）为 $n_r=n-l-1$，称为**径向量子数**（radial quantum number）。$l$ 越大，离心势越强，电子越难靠近原子核，波函数在原点附近越平坦。把 $Z$ 换成其他核电荷数，以上结果直接适用于 $\mathrm{He}^{+}$、$\mathrm{Li}^{2+}$ 等类氢离子。

## 4. 电子云与轨道磁矩

### 4.1 电子云分布

!!! abstract "定义 4.1（径向分布函数）"
    在半径 $r$ 到 $r+dr$ 的球壳内找到电子的概率为 $P_{nl}(r)\,dr$，其中
    
    $$P_{nl}(r)=r^{2}|R_{nl}(r)|^{2},\qquad \int_0^{\infty}P_{nl}(r)\,dr=1.$$
    
    $P_{nl}$ 称为**径向分布函数**（radial distribution function），其极大值位置称为最可几半径。

对基态 $P_{10}(r)=4(Z/a_0)^{3}r^{2}e^{-2Zr/a_0}$，由 $dP/dr=0$ 得 $r=a_0/Z$；对 $l=n-1$ 的圆轨道态，最可几半径为 $r=n^{2}a_0/Z$。核外电子的平均半径为

$$\bar{r}=\int_0^{\infty}rP_{nl}(r)\,dr=\frac{1}{2}\left[3n^{2}-l(l+1)\right]\frac{a_0}{Z}.$$

可见同一 $n$ 下 $l$ 越大，电子离核越近；这与离心势随 $l$ 增大而增强的直觉一致。

### 4.2 轨道磁矩与玻尔磁子

!!! abstract "定义 4.2（轨道磁矩与玻尔磁子）"
    电子绕核运动等效于环形电流，其**轨道磁矩**（orbital magnetic moment）为
    
    $$\hat{\boldsymbol{\mu}}=-\frac{e}{2m_e}\hat{\boldsymbol{L}}=-g_l\frac{\mu_B}{\hbar}\hat{\boldsymbol{L}},\qquad g_l=1,$$
    
    其中**玻尔磁子**（Bohr magneton）$\mu_B=\dfrac{e\hbar}{2m_e}=9.274\times10^{-24}\ \mathrm{J/T}=5.788\times10^{-5}\ \mathrm{eV/T}$。负号表示磁矩方向与角动量方向相反。

若取磁场方向为 $z$ 轴，则 $\hat{\mu}_z\psi_{nlm}=-m\mu_B\psi_{nlm}$，即磁矩的 $z$ 分量也是量子化的，取值为 $-m\mu_B$。

## 5. Zeeman 效应

!!! abstract "定理 5.1（正常 Zeeman 效应）"
    把氢原子置于沿 $z$ 方向的均匀外磁场 $\boldsymbol{B}=B\hat{z}$ 中，具有量子数 $(n,l,m)$ 的定态能量移动为
    
    $$\Delta E_m=\langle\psi_{nlm}|(-\hat{\mu}_zB)|\psi_{nlm}\rangle=m\mu_BB,\qquad m=0,\pm1,\cdots,\pm l.$$
    
    原来 $(2l+1)$ 重简并的能级劈裂成 $(2l+1)$ 条等间距谱线，间距为 $\mu_BB$，这就是**正常 Zeeman 效应**（normal Zeeman effect）。

??? note "推导"
    **目标**：由 $W=-\hat{\boldsymbol{\mu}}\cdot\boldsymbol{B}=-\hat{\mu}_zB$ 在 $(n,l,m)$ 态上的期望值算出 $\Delta E_m=m\mu_BB$，从而说明 $(2l+1)$ 条谱线等间距。
    
    外磁场中磁矩的作用能为 $W=-\hat{\boldsymbol{\mu}}\cdot\boldsymbol{B}=-\hat{\mu}_zB$。在 $(n,l,m)$ 态上取期望值，利用 $\hat{\mu}_z=-\dfrac{e}{2m_e}\hat{L}_z$ 与 $\hat{L}_z\psi_{nlm}=m\hbar\psi_{nlm}$，得
    
    $$\Delta E_m=-B\left\langle-\frac{e}{2m_e}\hat{L}_z\right\rangle=\frac{e\hbar}{2m_e}B\,m=m\mu_BB.$$
    
    由于 $\Delta E_m$ 与 $m$ 成正比，相邻谱线间距恒为 $\mu_BB$，故 $2l+1$ 条谱线等间距排列。$\square$

对氢原子基态 $l=0$，从而 $m=0$，不计自旋时没有 Zeeman 劈裂。实验上碱金属光谱在弱场中出现双线结构，这来自电子的内禀自旋，将在 [自旋与泡利矩阵](spin.md) 中讨论。

## 例题

!!! example "例 1（球谐函数展开）"
    设波函数 $\psi=(r+x+2y+2z)f(r)$，其中 $f(r)$ 只依赖于 $r$。求测量 $\hat{L}^{2}$ 与 $\hat{L}_z$ 的可能取值及相应概率。

??? note "解答"
    提出 $r f(r)$，把方括号内的 $x/r,y/r,z/r$ 用低阶球谐函数表示。由 $Y_0^0=1/\sqrt{4\pi}$、$Y_1^0=\sqrt{3/4\pi}\,z/r$、$Y_1^{\pm1}=\mp\sqrt{3/8\pi}\,(x\pm iy)/r$，可得
    
    $$\psi=r f(r)\left[\sqrt{4\pi}Y_0^0+\sqrt{\frac{2\pi}{3}}(1-2i)Y_1^{-1}+\sqrt{\frac{2\pi}{3}}(-1-2i)Y_1^{1}+2\sqrt{\frac{4\pi}{3}}Y_1^{0}\right].$$
    
    各系数模方为 $|c_{00}|^{2}=4\pi$，$|c_{1,-1}|^{2}=|c_{1,1}|^{2}=10\pi/3$，$|c_{10}|^{2}=16\pi/3$，总和为 $16\pi$。归一化后：测量 $\hat{L}^{2}$ 得 $0$ 的概率为 $1/4$，得 $l(l+1)\hbar^{2}=2\hbar^{2}$ 的概率为 $3/4$；测量 $\hat{L}_z$ 得 $m=0$ 的概率为 $1/3$，得 $m=\pm1$ 的概率各为 $5/24$。$\square$

!!! example "例 2（$n=2$ 的能级与节点）"
    求氢原子 $n=2$ 各态的能量、简并度与径向节点数，并指出 $2s$ 与 $2p$ 的差别。

??? note "解答"
    由 $E_n=E_0/n^{2}$ 得 $E_2=-13.6/4=-3.4\ \mathrm{eV}$。$n=2$ 时 $l=0,1$，对应 $m$ 的个数为 $1+3=4$，故不计自旋简并度为 $4$，计入自旋为 $8$。
    
    $2s$ 态 $(n,l)=(2,0)$ 的径向节点数为 $n-l-1=1$，即 $R_{20}$ 在 $r=2a_0$ 处变号；$2p$ 态 $(2,1)$ 的径向节点数为 $0$，$R_{21}$ 在 $r>0$ 上不变号。两者的角分布也不同：$2s$ 球对称，$2p$ 呈哑铃形。$\square$

!!! example "例 3（$2p$ 态的 Zeeman 劈裂）"
    把氢原子 $2p$ 态置于 $B=1\ \mathrm{T}$ 的磁场中，求各子能级的能量移动与对应光子的频率。

??? note "解答"
    $2p$ 的 $l=1$，$m=-1,0,1$，于是 $\Delta E_m=m\mu_BB$，取值为 $0,\pm5.788\times10^{-5}\ \mathrm{eV}$。相邻能级间距为 $5.788\times10^{-5}\ \mathrm{eV}$。
    
    对应频率 $\nu=\Delta E/h=\mu_BB/h=9.274\times10^{-24}/6.626\times10^{-34}\approx1.4\times10^{10}\ \mathrm{Hz}$，即约 $14\ \mathrm{GHz}$，处于微波波段。$\square$

## 习题

1. 证明 $[\hat{L}^{2},\hat{L}_z]=0$，并说明为什么 $\hat{L}_x$ 与 $\hat{L}_y$ 不能与 $\hat{L}_z$ 同时有确定值。
2. 氢原子处于 $n=3$ 的态，列出所有可能的 $(l,m)$ 组合；若再计入自旋，简并度是多少？
3. 求氢原子基态电子到核的平均距离，并与最可几半径比较。
4. 在 $B=2\ \mathrm{T}$ 的磁场中，氢原子 $3d$ 态（$l=2$）的 Zeeman 谱线共有几条？相邻谱线间距为多少 eV？

??? note "习题答案"
    **1.** 由 $[\hat{L}^{2},\hat{L}_i]=0$ 直接得 $[\hat{L}^{2},\hat{L}_z]=0$。而 $[\hat{L}_x,\hat{L}_y]=i\hbar\hat{L}_z\neq0$，两算符不对易，由不确定关系它们不能同时有确定值；同理 $\hat{L}_x,\hat{L}_z$ 与 $\hat{L}_y,\hat{L}_z$ 也不对易。
    
    **2.** $n=3$ 时 $l=0,1,2$。$l=0$ 有 $m=0$；$l=1$ 有 $m=-1,0,1$；$l=2$ 有 $m=-2,-1,0,1,2$。共 $1+3+5=9$ 个态；计入自旋后简并度为 $2n^{2}=18$。
    
    **3.** 基态 $n=1,l=0$，$\bar{r}=\frac{1}{2}[3-0]a_0=1.5a_0$，大于最可几半径 $a_0$。这是因为 $P_{10}(r)$ 的分布向右拖尾，平均值被较大的 $r$ 拉高。
    
    **4.** $l=2$ 给出 $2l+1=5$ 条谱线。间距为 $\mu_BB=5.788\times10^{-5}\times2=1.158\times10^{-4}\ \mathrm{eV}$。

## 相关页面

- 先修：[薛定谔方程与一维定态问题](schrodinger.md)、[物理量的测量与算符](measurement.md)
- 后续：[自旋与泡利矩阵](spin.md)、[交换对称性与多电子原子](many-electron.md)、[二能级体系与量子信息](qubit.md)
- 数学工具：[特殊函数](../../math/math-physics/special-functions.md) 中的 Legendre 多项式与球谐函数，[分离变量法](../../math/math-physics/separation.md)

## 教材出处

教材：*量子物理*（讲义 2025 修订版），第 4 章“氢原子的定态波函数”，PDF p.115–139。
