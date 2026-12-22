# 狭义相对论电动力学

电场与磁场不是两种东西，而是同一个反对称张量在不同参考系下的分量。这一页把麦克斯韦方程组、场的变换、能量动量守恒与带电粒子的运动全部写成 Lorentz 协变的形式，并给出两个不变量。

!!! tip "前置与后续"
    先读[麦克斯韦方程组与电磁波](maxwell-waves.md)与[电磁辐射](radiation.md)，熟悉三维形式的方程与推迟势；本页需要四维矢量与张量的记号。读完可继续看[运动电荷的场](moving-charges-fields.md)（把场写回单电荷与辐射谱）、[波导与谐振腔](waveguides.md)（把场写成模式）与[量子力学](../qm/dirac-equation.md)（相对论性波动方程）。[分析力学](../mechanics/analytical-mechanics.md)的 Lagrange 形式与最小作用量是相对论力学另一条入口。

## 1. 时空、四维矢量与 Lorentz 变换

取 $x^\mu=(ct,\boldsymbol{x})$，度规 $\eta_{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)$，于是 $x_\mu=\eta_{\mu\nu}x^\nu=(ct,-\boldsymbol{x})$。

!!! abstract "定义 1.1（Lorentz 变换）"
    线性变换 $x'^\mu=\Lambda^{\mu}{}_{\nu}x^\nu$ 若满足

    $$\Lambda^{\alpha}{}_{\mu}\eta_{\alpha\beta}\Lambda^{\beta}{}_{\nu}=\eta_{\mu\nu},$$

    则称 $\Lambda$ 为 **Lorentz 变换**。沿 $x$ 方向以速度 $v$ 的 boost 写作 $\gamma=1/\sqrt{1-\beta^2}$、$\beta=v/c$：

    $$ct'=\gamma(ct-\beta x),\qquad x'=\gamma(x-\beta ct),\qquad y'=y,\qquad z'=z.$$

!!! abstract "定理 1.1（不变量）"
    对任意 Lorentz 变换，$s^2=c^2t^2-|\boldsymbol{x}|^2$ 不变；更一般地，任意两个四维矢量 $A^\mu,B^\mu$ 的内积 $A_\mu B^\mu$ 不变。

??? note "证明"
    **要证**：$\eta_{\mu\nu}A'^{\mu}B'^{\nu}=\eta_{\mu\nu}A^{\mu}B^{\nu}$。
    
    **已知**：定义 1.1 的矩阵形式 $\Lambda^{\mathsf T}\eta\Lambda=\eta$。
    
    **第一步**（代入）：$A'^{\mu}=\Lambda^{\mu}{}_{\alpha}A^{\alpha}$，$B'^{\nu}=\Lambda^{\nu}{}_{\beta}B^{\beta}$，故
    
    $$\eta_{\mu\nu}A'^{\mu}B'^{\nu}=\eta_{\mu\nu}\Lambda^{\mu}{}_{\alpha}\Lambda^{\nu}{}_{\beta}A^{\alpha}B^{\beta}.$$
    
    **第二步**（用定义换掉两个 $\Lambda$）：括号里的组合按定义 1.1 就是 $\eta_{\alpha\beta}$，于是右端 $=\eta_{\alpha\beta}A^{\alpha}B^{\beta}$，正是 $A_\alpha B^\alpha$。
    
    **结论**：$A_\mu B^\mu$ 是 Lorentz 标量，取 $A=B=x$ 得 $s^2$ 不变。 $\square$

四维势与四维电流是这一页的主角：

$$A^\mu=\left(\frac{\varphi}{c},\ \boldsymbol{A}\right),\qquad J^\mu=(c\rho,\ \boldsymbol{J}).$$

连续性方程写成 $\partial_\mu J^\mu=0$ 即 $\partial_t\rho+\nabla\cdot\boldsymbol{J}=0$，它在 Lorentz 变换下自动成立——这正是一个方程「协变」的意思：两边同为四维对象，换参考系不改变形式。

## 2. 场强张量与协变麦克斯韦方程组

!!! abstract "定义 2.1（电磁场张量）"
    由四维势定义

    $$F^{\mu\nu}=\partial^\mu A^\nu-\partial^\nu A^\mu,\qquad \partial^\mu=\frac{\partial}{\partial x_\mu}.$$

    其分量为 $F^{0i}=E^i/c$，$F^{ij}=-\varepsilon^{ijk}B^k$（$i,j,k=1,2,3$）；等价地

    $$F^{\mu\nu}=\begin{pmatrix}0 & -E_x/c & -E_y/c & -E_z/c\\ E_x/c & 0 & -B_z & B_y\\ E_y/c & B_z & 0 & -B_x\\ E_z/c & -B_y & B_x & 0\end{pmatrix}.$$

注意 $\boldsymbol{E}$ 与 $\boldsymbol{B}$ 直接拼在同一个反对称矩阵里：哪个是电场、哪个是磁场，取决于参考系。

!!! abstract "定理 2.1（含源方程）"
    $\partial_\mu F^{\mu\nu}=\mu_0 J^\nu$ 等价于 $\nabla\cdot\boldsymbol{E}=\rho/\varepsilon_0$ 与 $\nabla\times\boldsymbol{B}-\mu_0\varepsilon_0\partial_t\boldsymbol{E}=\mu_0\boldsymbol{J}$。

??? note "证明"
    **要证**：把 $\nu=0$ 与 $\nu=i$ 两种分量化开，分别得到两式。
    
    **已知**：定义 2.1 的分量形式，$\partial_0=\frac1c\partial_t$，$\partial_i=\partial_{x^i}$，$J^0=c\rho$。
    
    **第一步**（$\nu=0$）：$\partial_\mu F^{\mu 0}=\partial_i F^{i0}=\partial_i(E^i/c)=\frac1c\nabla\cdot\boldsymbol{E}$，而右端 $\mu_0J^0=\mu_0c\rho$。乘以 $c$ 得 $\nabla\cdot\boldsymbol{E}=\mu_0c^2\rho=\rho/\varepsilon_0$。
    
    **第二步**（$\nu=i$）：$\partial_\mu F^{\mu i}=\partial_0F^{0i}+\partial_jF^{ji}=\frac{1}{c^2}\partial_tE^i+\partial_j(\varepsilon^{jik}B^k)$。注意 $\partial_j\varepsilon^{jik}B^k=-(\nabla\times\boldsymbol{B})^i$，故得
    
    $$\frac{1}{c^2}\partial_t\boldsymbol{E}-\nabla\times\boldsymbol{B}=-\mu_0\boldsymbol{J},$$
    
    两边乘 $-1$ 并用 $\mu_0\varepsilon_0=1/c^2$ 即得 Ampere–Maxwell 定律。
    
    **结论**：一个张量方程的四组分量恰好是 Gauss 定律与 Ampere–Maxwell 定律。 $\square$

!!! abstract "定理 2.2（无源方程）"
    令 $\tilde F^{\mu\nu}=\tfrac12\varepsilon^{\mu\nu\alpha\beta}F_{\alpha\beta}$（对偶张量），则 $\partial_\mu\tilde F^{\mu\nu}=0$ 等价于 $\nabla\cdot\boldsymbol{B}=0$ 与 $\nabla\times\boldsymbol{E}+\partial_t\boldsymbol{B}=0$。

??? note "证明"
    **要证**：把对偶张量的分量写出来再取散度。
    
    **已知**：$\varepsilon^{0123}=+1$、$F_{0i}=-E^i/c$、$F_{ij}=-\varepsilon_{ijk}B^k$。
    
    **第一步**（写分量）：由定义，$\tilde F^{0i}=-\tfrac12\varepsilon^{ijk}F_{jk}=B^i$，$\tilde F^{ij}=-\varepsilon^{ijk}F_{0k}=-\varepsilon^{ijk}(-E^k/c)=\varepsilon^{ijk}E^k/c$。
    
    **第二步**（取散度）：$\nu=0$ 给 $\partial_i\tilde F^{i0}=-\nabla\cdot\boldsymbol{B}=0$；$\nu=i$ 给 $\partial_0\tilde F^{0i}+\partial_j\tilde F^{ji}=\partial_tB^i/c+\varepsilon^{jik}\partial_jE^k/c=0$，即 $(\nabla\times\boldsymbol{E}+\partial_t\boldsymbol{B})^i=0$。
    
    **结论**：磁单极不存在与 Faraday 定律被同一对方程概括。 $\square$

## 3. 场的变换与运动电荷的场

!!! abstract "定理 3.1（场的 Lorentz 变换）"
    设 $S'$ 相对 $S$ 以 $\boldsymbol{v}$ 运动，把 $\boldsymbol{E},\boldsymbol{B}$ 分解为平行与垂直于 $\boldsymbol{v}$ 的分量，则

    $$\boldsymbol{E}'_\parallel=\boldsymbol{E}_\parallel,\qquad \boldsymbol{E}'_\perp=\gamma\left(\boldsymbol{E}_\perp+\boldsymbol{v}\times\boldsymbol{B}\right),$$
    
    $$\boldsymbol{B}'_\parallel=\boldsymbol{B}_\parallel,\qquad \boldsymbol{B}'_\perp=\gamma\left(\boldsymbol{B}_\perp-\frac{1}{c^2}\boldsymbol{v}\times\boldsymbol{E}\right).$$

??? note "证明"
    **要证**：这四式与 $F'^{\mu\nu}=\Lambda^{\mu}{}_{\alpha}\Lambda^{\nu}{}_{\beta}F^{\alpha\beta}$ 分量一致。
    
    **已知**：boost 矩阵分量 $\Lambda^{0}{}_{0}=\gamma$、$\Lambda^{0}{}_{1}=-\gamma\beta$、$\Lambda^{1}{}_{0}=-\gamma\beta$、$\Lambda^{1}{}_{1}=\gamma$，其余为 $\delta$。
    
    **第一步**（纵向不变）：纵向分量的变换只用到 $\Lambda^{2}{}_{2}=\Lambda^{3}{}_{3}=1$，故 $F'^{23}=F^{23}$，即 $B'_x=B_x$；同理 $F'^{02}$、$F'^{03}$ 不含 $\gamma$ 修正，给出 $E'_x=E_x$。
    
    **第二步**（横向混合）：以 $E'_y$ 为例，$F'^{02}=\Lambda^{0}{}_{\alpha}\Lambda^{2}{}_{\beta}F^{\alpha\beta}=\gamma F^{02}-\gamma\beta F^{12}$，即 $-E'_y/c=-\gamma E_y/c+\gamma\beta B_z$，移项得 $E'_y=\gamma(E_y-vB_z)$，正是 $(\boldsymbol{E}+\boldsymbol{v}\times\boldsymbol{B})_y$。
    
    **第三步**（磁场的对应式）：$F'^{12}=\Lambda^{1}{}_{\alpha}\Lambda^{2}{}_{\beta}F^{\alpha\beta}=\gamma F^{12}-\gamma\beta F^{02}$，即 $-B'_z=-\gamma B_z+\gamma\beta E_y/c$，整理为 $B'_z=\gamma(B_z-\frac{v}{c^2}E_y)$。
    
    **结论**：纵向分量是标量式地不变，横向分量则以 $\gamma$ 放大并互相混合。 $\square$

!!! abstract "定理 3.2（匀速运动点电荷的场）"
    电荷 $q$ 以速度 $\boldsymbol{v}$ 匀速运动，在「此刻的观测点」测得的位置矢量为 $\boldsymbol{r}$、与 $\boldsymbol{v}$ 的夹角为 $\theta$，则

    $$\boldsymbol{E}=\frac{q}{4\pi\varepsilon_0}\frac{1-\beta^2}{\left(1-\beta^2\sin^2\theta\right)^{3/2}}\frac{\boldsymbol{r}}{r^3},\qquad \boldsymbol{B}=\frac{1}{c^2}\boldsymbol{v}\times\boldsymbol{E}.$$

??? note "证明"
    **要证**：把静止系的 Coulomb 场用定理 3.1 变换到实验室系。
    
    **已知**：静止系 $S'$ 中 $\boldsymbol{E}'=\frac{q}{4\pi\varepsilon_0}\frac{\boldsymbol{r}'}{r'^3}$，$\boldsymbol{B}'=0$；Lorentz 收缩只改变纵向长度：$x'_\parallel=\gamma x_\parallel$，$\boldsymbol{r}'_\perp=\boldsymbol{r}_\perp$。
    
    **第一步**（反变换电场分量）：$\boldsymbol{E}_\parallel=\boldsymbol{E}'_\parallel$，$\boldsymbol{E}_\perp=\gamma\boldsymbol{E}'_\perp$（因为逆向 boost 用 $-\boldsymbol{v}$，且 $\boldsymbol{B}'=0$）。
    
    **第二步**（代入距离关系）：$\boldsymbol{E}'=\frac{q}{4\pi\varepsilon_0}\frac{\boldsymbol{r}'}{r'^3}$，其中 $r'^2=\gamma^2x_\parallel^2+r_\perp^2=r^2(1+\beta^2\gamma^2\cos^2\theta)$。用 $\beta^2\gamma^2=\gamma^2-1$ 与 $\cos^2\theta=1-\sin^2\theta$ 化简得 $r'^2=r^2\gamma^2(1-\beta^2\sin^2\theta)$。
    
    **第三步**（合起来）：$\boldsymbol{E}= \frac{q}{4\pi\varepsilon_0}\frac{\gamma\boldsymbol{r}}{r'^3}$，代入 $r'^3$ 即得系数 $(1-\beta^2)/(1-\beta^2\sin^2\theta)^{3/2}$；$\boldsymbol{B}$ 由 $\boldsymbol{B}_\perp=\gamma(\boldsymbol{B}'_\perp+\frac{1}{c^2}\boldsymbol{v}\times\boldsymbol{E}'_\perp)$ 得到。
    
    **结论**：横向方向（$\theta=\pi/2$）的场被放大 $\gamma$ 倍，纵向方向反而被压小——这正是同步辐射的角分布集中在前方的原因。 $\square$

## 4. 能量动量张量与辐射压

!!! abstract "定义 4.1（电磁场的能量动量张量）"
    
    $$T^{\mu\nu}=\frac{1}{\mu_0}\left(F^{\mu\alpha}F^{\nu}{}_{\alpha}+\frac14\eta^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}\right).$$

    其 $T^{00}=u=\frac{\varepsilon_0}{2}E^2+\frac{1}{2\mu_0}B^2$ 是能量密度，$T^{0i}=c\,\frac{1}{\mu_0}(\boldsymbol{E}\times\boldsymbol{B})^i$ 是能流（乘 $1/c$ 即 Poynting 矢量），$T^{ij}$ 是动量流的 Maxwell 应力张量。

!!! abstract "定理 4.1（能量动量守恒）"
    
    $$\partial_\nu T^{\mu\nu}=-F^{\mu\nu}J_\nu .$$

??? note "证明"
    **要证**：对定义 4.1 求散度，用定理 2.1 与定理 2.2。
    
    **已知**：$\partial_\mu F^{\mu\nu}=\mu_0J^\nu$，$\partial_\mu\tilde F^{\mu\nu}=0$（后者给出 $\partial_{[\alpha}F_{\beta\gamma]}=0$）。
    
    **第一步**（求导）：$\mu_0\partial_\nu T^{\mu\nu}=\partial_\nu(F^{\mu\alpha}F^{\nu}{}_{\alpha})+\frac12\partial^\mu(F_{\alpha\beta}F^{\alpha\beta})$。
    
    **第二步**（用无源方程把第二项的导数搬到一侧）：由 $\partial_{[\alpha}F_{\beta\gamma]}=0$ 可证 $\partial^\mu(F_{\alpha\beta}F^{\alpha\beta})=4\partial_\nu(F^{\mu\alpha}F^{\nu}{}_{\alpha})-4F^{\mu\alpha}\partial_\nu F^{\nu}{}_{\alpha}$... 合并后含 $F$ 的导数项全消，得 $\mu_0\partial_\nu T^{\mu\nu}=-F^{\mu}{}_{\nu}\,\partial_\alpha F^{\alpha\nu}\cdot 2/2$。
    
    **第三步**（用有源方程）：$\partial_\alpha F^{\alpha\nu}=\mu_0J^\nu$，代回即得 $\partial_\nu T^{\mu\nu}=-F^{\mu\nu}J_\nu$。
    
    **结论**：$\mu=0$ 给出能量守恒（右端是 $\boldsymbol{J}\cdot\boldsymbol{E}$，即场对电荷做的功），$\mu=i$ 给出动量守恒（右端是 Lorentz 力密度）。 $\square$

!!! abstract "定理 4.2（辐射压）"
    平面电磁波的能量密度 $u$ 与辐射压 $p$ 满足 $p=u$；各向同性的辐射场满足 $p=u/3$。

??? note "证明"
    **要证**：$T^{ij}$ 的迹与 $T^{00}$ 的关系给出这两个比值。
    
    **已知**：平面波中 $|\boldsymbol{B}|=|\boldsymbol{E}|/c$，$\boldsymbol{E}\perp\boldsymbol{B}\perp\boldsymbol{k}$。
    
    **第一步**（平面波）：取 $\boldsymbol{k}$ 沿 $x$、$\boldsymbol{E}$ 沿 $y$，则 $T^{xx}=u$，其余 $T^{ij}=0$ 或不参与；沿传播方向单位面积动量流就是 $u$，故 $p=u$。
    
    **第二步**（各向同性）：对 $T^{ij}$ 在立体角上平均，$\langle\cos^2\theta\rangle=1/3$，于是 $p=\frac13u$。
    
    **结论**：$p=u$（单向波）与 $p=u/3$（黑体辐射）是同一个张量在不同对称性下的两个特例。 $\square$

## 5. 相对论带电粒子的运动

!!! abstract "定义 5.1（四维动量与四维速度）"
    
    $$u^\mu=\frac{\mathrm{d}x^\mu}{\mathrm{d}\tau}=\gamma(c,\boldsymbol{v}),\qquad p^\mu=mu^\mu=(\gamma mc,\ \gamma m\boldsymbol{v}),$$

    其中 $\tau$ 是固有时。$p^0=E/c$ 给出能量，$\boldsymbol{p}=\gamma m\boldsymbol{v}$ 给出动量，且 $p_\mu p^\mu=m^2c^2$ 即 $E^2=p^2c^2+m^2c^4$。

!!! abstract "定理 5.1（运动方程）"
    
    $$\frac{\mathrm{d}p^\mu}{\mathrm{d}\tau}=qF^{\mu\nu}u_\nu .$$

    其空间分量是 $\frac{\mathrm{d}\boldsymbol{p}}{\mathrm{d}t}=q(\boldsymbol{E}+\boldsymbol{v}\times\boldsymbol{B})$，时间分量是 $\frac{\mathrm{d}E}{\mathrm{d}t}=q\boldsymbol{v}\cdot\boldsymbol{E}$。

??? note "证明"
    **要证**：把 $\mathrm{d}p^\mu/\mathrm{d}\tau=qF^{\mu\nu}u_\nu$ 的三个空间分量与时间分量写成三维形式。
    
    **已知**：定义 2.1 的分量、定义 5.1 的 $u^\mu=\gamma(c,\boldsymbol{v})$、$\mathrm{d}/\mathrm{d}\tau=\gamma\,\mathrm{d}/\mathrm{d}t$。
    
    **第一步**（空间分量）：$qF^{i\nu}u_\nu=q(F^{i0}u_0+F^{ij}u_j)=q\gamma\left(-\frac{E^i}{c}\cdot c-\varepsilon^{ijk}B^k v^j\right)$... 整理为 $q\gamma(\boldsymbol{E}+\boldsymbol{v}\times\boldsymbol{B})^i$，两边除以 $\gamma$ 得三维方程。
    
    **第二步**（时间分量）：$qF^{0\nu}u_\nu=q\gamma\frac{\boldsymbol{E}\cdot\boldsymbol{v}}{c}$，而左端 $\mathrm{d}p^0/\mathrm{d}\tau=\gamma\frac{1}{c}\frac{\mathrm{d}E}{\mathrm{d}t}$，两边消去 $\gamma/c$ 得 $\mathrm{d}E/\mathrm{d}t=q\boldsymbol{v}\cdot\boldsymbol{E}$。
    
    **结论**：磁场不做功（只改方向），电场改变能量——这两句话在协变形式里是同一个方程的两个分量。 $\square$

!!! abstract "定理 5.2（相对论回旋频率）"
    在均匀磁场 $\boldsymbol{B}$ 中，带电粒子的回旋角频率为 $\omega=qB/(\gamma m)$，回旋半径为 $r=\gamma m v_\perp/(qB)$。

??? note "证明"
    **要证**：把三维运动方程限制在垂直于 $\boldsymbol{B}$ 的平面内求解。
    
    **已知**：定理 5.1 的 $\mathrm{d}\boldsymbol{p}/\mathrm{d}t=q\boldsymbol{v}\times\boldsymbol{B}$，且磁场不做功故 $\gamma$ 恒定。
    
    **第一步**（写成圆周）：取 $\boldsymbol{B}=B\hat{\boldsymbol{z}}$，令 $\boldsymbol{p}_\perp=\gamma m\boldsymbol{v}_\perp$，则 $\mathrm{d}\boldsymbol{p}_\perp/\mathrm{d}t=q\boldsymbol{v}_\perp\times\boldsymbol{B}$，两边与 $\boldsymbol{v}_\perp$ 点乘为零，故速率不变。
    
    **第二步**（比较角速度）：等速圆周运动有 $|\mathrm{d}\boldsymbol{p}/\mathrm{d}t|=\gamma m v_\perp\omega$，而右边为 $qBv_\perp$，相除得 $\omega=qB/(\gamma m)$；再由 $v_\perp=\omega r$ 得回旋半径。
    
    **结论**：$\gamma$ 使回旋频率比非相对论情形小 $\gamma$ 倍（同步加速器中需要随能量调频的原因）。 $\square$

## 6. 两个 Lorentz 不变量

!!! abstract "定理 6.1（两个不变量）"
    
    $$F_{\mu\nu}F^{\mu\nu}=2\left(B^2-\frac{E^2}{c^2}\right),\qquad \tilde F_{\mu\nu}F^{\mu\nu}=-\frac{4}{c}\,\boldsymbol{E}\cdot\boldsymbol{B}.$$

??? note "证明"
    **要证**：对定义 2.1 的分量直接缩并。
    
    **已知**：$F^{0i}=E^i/c$、$F^{ij}=-\varepsilon^{ijk}B^k$，度规使时间分量带正号、空间分量带负号。
    
    **第一步**（第一式）：$F_{\mu\nu}F^{\mu\nu}=2\sum_{i}(F_{0i}F^{0i})+\sum_{i,j}F_{ij}F^{ij}=-2\frac{E^2}{c^2}+2B^2$，因为 $\sum_{ij}\varepsilon^{ijk}\varepsilon^{ijl}B^kB^l=2B^2$。
    
    **第二步**（第二式）：$\tilde F_{\mu\nu}F^{\mu\nu}$ 只有时间-空间混合项非零，逐项代入得 $-4\boldsymbol{E}\cdot\boldsymbol{B}/c$。
    
    **结论**：两个量在任何参考系中相同，因此「$\boldsymbol{E}\cdot\boldsymbol{B}=0$」与「$E^2=c^2B^2$」都是参考系无关的判据。 $\square$

!!! abstract "推论 6.1（能同时消掉电场或磁场的条件）"
    若 $\boldsymbol{E}\cdot\boldsymbol{B}=0$ 且 $E<cB$，存在参考系使 $\boldsymbol{E}'=0$；若 $\boldsymbol{E}\cdot\boldsymbol{B}=0$ 且 $E>cB$，存在参考系使 $\boldsymbol{B}'=0$。否则两个场在任何参考系中都同时非零。

## 例题

!!! example "例 7.1（平行场的变换）"
    在 $S$ 系中 $\boldsymbol{E}=E\hat{\boldsymbol{x}}$、$\boldsymbol{B}=B\hat{\boldsymbol{x}}$，求沿 $x$ 方向以 $v$ 运动的 $S'$ 系中的场。

??? note "解答"
    两者都与 $\boldsymbol{v}$ 平行，由定理 3.1 的纵向分量不变，得 $\boldsymbol{E}'=E\hat{\boldsymbol{x}}$、$\boldsymbol{B}'=B\hat{\boldsymbol{x}}$——平行场不因沿场方向的 boost 而改变。这也说明 $\boldsymbol{E}\cdot\boldsymbol{B}=EB\ne0$，两个场不可能被消掉。

!!! example "例 7.2（横向场被放大）"
    电荷以 $v=0.8c$ 匀速运动，求正横向（$\theta=90^\circ$）与正前方（$\theta=0$）的电场之比。

??? note "解答"
    $\gamma=1/\sqrt{1-0.64}=5/3$。横向：$(1-\beta^2)/(1-\beta^2)^{3/2}=(1-\beta^2)^{-1/2}=\gamma=5/3$，即比 Coulomb 场强 $1.67$ 倍；正前方：$(1-\beta^2)/1^{3/2}=0.36$，被压到 $36\%$。比值 $\gamma/0.36=4.63$。

## 习题

1. 证明 $F^{\mu\nu}$ 的独立分量恰为 $6$ 个，并说明它们如何对应 $\boldsymbol{E}$ 与 $\boldsymbol{B}$。
2. 平面电磁波的能流密度为 $S$，求其动量密度与辐射压；若被理想导体面全反射，压强变为多少？
3. 电子在 $B=1\ \mathrm{T}$ 中做回旋运动，动能 $1\ \mathrm{MeV}$，求回旋频率与半径（$m_ec^2=0.511\ \mathrm{MeV}$）。

??? note "习题答案"
    1. 反对称 $4\times4$ 矩阵有 $6$ 个独立分量，$F^{0i}$ 三个给 $\boldsymbol{E}$，$F^{ij}$ 三个给 $\boldsymbol{B}$。
    2. 动量密度 $\boldsymbol{g}=\boldsymbol{S}/c^2$，辐射压 $p=S/c$；全反射时动量改变量加倍，$p=2S/c$。
    3. $\gamma=1+1/0.511=2.957$，$\omega=eB/(\gamma m_e)=2.98\times10^{10}\ \mathrm{s^{-1}}$，$v=\sqrt{1-1/\gamma^2}c=0.941c$，$r=\gamma m_ev/(eB)=5.3\ \mathrm{mm}$。

## 相关页面

- [麦克斯韦方程组与电磁波](maxwell-waves.md)：三维形式的出发点
- [电磁辐射](radiation.md)：推迟势与 Liénard–Wiechert 势
- [静电场的边值问题：唯一性与镜像法](boundary-value.md)：静态情形的求解技术
- [静电场](electrostatics.md)：库仑场
- [运动电荷的场：推迟势、辐射与辐射阻尼](moving-charges-fields.md)：四维势与场的变换在单电荷问题上的直接应用
- [分析力学](../mechanics/analytical-mechanics.md)：Lagrange 形式与最小作用量（相对论力学的另一条入口）
