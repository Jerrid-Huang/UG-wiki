# 相对论性电子方程与自旋

薛定谔方程把动能写成 $p^{2}/2m$，电子速度接近 $c$ 时必须修正：氢原子基态电子的速度已有 $v/c\sim1/137$，相对论效应约 $10^{-5}$ 的量级，却正好是可测的精细结构。本页先说明把 $E^{2}=p^{2}c^{2}+m^{2}c^{4}$ 直接量子化得到的 Klein–Gordon 方程为何不能充当单粒子方程，再沿 Dirac 的“能量开平方”构造一阶方程，推出自旋 $1/2$ 与正确的电子磁矩，解出自由粒子的正负能谱，用 Dirac 方程算出氢原子的精细结构，最后在非相对论极限下回到 Pauli 方程。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md)的哈密顿量与时间演化；[角动量与自旋](cohen-spin.md)的 Pauli 矩阵与角动量代数；[氢原子与角动量](../quantum/hydrogen.md)的库仑场解。

    后续：[对称性与守恒律](symmetry-conservation.md)把自旋放进连续对称性的语言；[近似方法：变分法、WKB 与绝热近似](approximation-methods.md)展开近似方法的工具箱；[量子物理](../quantum/index.md)给出反物质与自旋的实验背景。

## 1. Klein–Gordon 方程及其困难

把 $E\to\mathrm{i}\hbar\partial_{t}$、$\boldsymbol{p}\to-\mathrm{i}\hbar\nabla$ 代入 $E^{2}=p^{2}c^{2}+m^{2}c^{4}$，得到的二阶方程自动洛伦兹协变，也给出正确的色散关系；麻烦出在守恒流这一侧。

!!! abstract "定义 1.1（Klein–Gordon 方程）"
    满足

    $$\left(\Box+\mu^{2}\right)\varphi=0,\qquad \Box=\frac{1}{c^{2}}\frac{\partial^{2}}{\partial t^{2}}-\nabla^{2},\qquad \mu=\frac{mc}{\hbar}$$

    的复标量场 $\varphi(\boldsymbol{r},t)$ 称为 **Klein–Gordon 场**，上式称为 **Klein–Gordon 方程**（Klein–Gordon equation）。它对时间是二阶的，初值需同时给出 $\varphi$ 与 $\partial_{t}\varphi$。

!!! abstract "命题 1.1（守恒密度不正定）"
    若 $\varphi$ 满足定义 1.1，则

    $$\rho=\frac{\mathrm{i}\hbar}{2mc^{2}}\big(\varphi^{*}\partial_{t}\varphi-\varphi\partial_{t}\varphi^{*}\big),\qquad \boldsymbol{j}=\frac{\hbar}{2m\mathrm{i}}\big(\varphi^{*}\nabla\varphi-(\nabla\varphi^{*})\varphi\big),\qquad \partial_{t}\rho+\nabla\cdot\boldsymbol{j}=0 .$$

    但 $\rho$ 的符号由 $\partial_{t}\varphi$ 决定，不保证非负。

??? note "证明"
    **要证**：$\partial_{t}\rho+\nabla\cdot\boldsymbol{j}=0$。

    **已知**：定义 1.1 及其复共轭；$\mu^{2}=m^{2}c^{2}/\hbar^{2}$ 为实常数。

    **第一步（相减消去质量项）**：用 $\varphi^{*}$ 左乘方程、再减去复共轭乘 $\varphi$，得

    $$\frac{1}{c^{2}}\big(\varphi^{*}\partial_{t}^{2}\varphi-\varphi\partial_{t}^{2}\varphi^{*}\big)-\big(\varphi^{*}\nabla^{2}\varphi-\varphi\nabla^{2}\varphi^{*}\big)=0 .$$

    **第二步（识别全导数）**：第一项是 $\partial_{t}\big(\varphi^{*}\partial_{t}\varphi-\varphi\partial_{t}\varphi^{*}\big)$，第二项是 $-\nabla\cdot\big(\varphi^{*}\nabla\varphi-\varphi\nabla\varphi^{*}\big)$；两边乘 $\mathrm{i}\hbar/(2m)$ 并用 $\rho$、$\boldsymbol{j}$ 的定义即得

    $$\partial_{t}\rho+\nabla\cdot\boldsymbol{j}=0 .$$

    **结论**：连续性方程与守恒流存在，但 $\rho$ 含 $\partial_{t}\varphi$，其符号由初值决定，不保证非负，不能直接当概率密度。$\square$

!!! abstract "定理 1.1（负能解与负概率密度）"
    平面波 $\varphi=A\mathrm{e}^{\mathrm{i}(\boldsymbol{p}\cdot\boldsymbol{r}-Et)/\hbar}$ 满足定义 1.1 当且仅当

    $$E=\pm\sqrt{p^{2}c^{2}+m^{2}c^{4}},$$

    且该解的守恒密度为 $\rho=E|A|^{2}/(mc^{2})$，负能支的 $\rho<0$。

??? note "证明"
    **要证**：$E^{2}=p^{2}c^{2}+m^{2}c^{4}$，且 $\rho=E|A|^{2}/(mc^{2})$。

    **已知**：定义 1.1；命题 1.1 的 $\rho$ 表达式。

    **第一步（定出色散关系）**：$\partial_{t}^{2}\varphi=-(E^{2}/\hbar^{2})\varphi$、$\nabla^{2}\varphi=-(p^{2}/\hbar^{2})\varphi$，代回并约去 $\varphi$ 得 $E^{2}=p^{2}c^{2}+m^{2}c^{4}$。

    **第二步（算密度）**：由 $\partial_{t}\varphi=-(\mathrm{i}E/\hbar)\varphi$ 得 $\varphi^{*}\partial_{t}\varphi-\varphi\partial_{t}\varphi^{*}=-2\mathrm{i}E|A|^{2}/\hbar$，故 $\rho=E|A|^{2}/(mc^{2})$，在 $E<0$ 时为负。

    **结论**：方程允许负能与负“概率”，它只能是场方程，不能当单粒子波函数方程。$\square$

负能之外还有二阶时间导数带来的初值问题：能隙 $|E|\ge mc^{2}$ 意味着强场下会出现 Klein 佯谬——势阶超过 $2mc^{2}$ 时入射波被“拉”出负能态，反射系数大于 $1$。要得到只含 $\partial_{t}\psi$、且守恒密度正定的一阶方程，就必须对能量本身开平方。

## 2. Dirac 方程的构造：能量开方与矩阵代数

Dirac 的策略是绕开平方：找若干个与 $\boldsymbol{p}$ 对易的常矩阵，构造对时间一阶的哈密顿量，使它的平方等于 $(\boldsymbol{p}^{2}c^{2}+m^{2}c^{4})I$。若能做到，守恒密度只能是 $\psi^{\dagger}\psi$，代价是 $\psi$ 多带几个分量。

!!! abstract "命题 2.1（开方的条件）"
    设 $H=c\alpha_{i}p_{i}+\beta mc^{2}$，$\alpha_{i},\beta$ 是与 $\boldsymbol{p}$ 对易的常矩阵。若 $H^{2}=(p^{2}c^{2}+m^{2}c^{4})I$ 对任意 $\boldsymbol{p}$ 成立，则

    $$\alpha_{i}\alpha_{j}+\alpha_{j}\alpha_{i}=2\delta_{ij}I,\qquad \alpha_{i}\beta+\beta\alpha_{i}=0,\qquad \beta^{2}=I .$$

??? note "证明"
    **要证**：上述三组反对易关系。

    **已知**：$H^{2}=(p^{2}c^{2}+m^{2}c^{4})I$ 对任意 $\boldsymbol{p}$ 成立；$\alpha_{i},\beta$ 与 $p_{j}$ 对易。

    **第一步（展开）**：

    $$H^{2}=c^{2}\alpha_{i}\alpha_{j}p_{i}p_{j}+mc^{3}\big(\alpha_{i}\beta+\beta\alpha_{i}\big)p_{i}+\beta^{2}m^{2}c^{4}.$$

    **第二步（比较系数）**：$p_{i}p_{j}$ 对称，故第一项只含 $\tfrac12\{\alpha_{i},\alpha_{j}\}$；与 $p^{2}c^{2}$ 比较得 $\tfrac12\{\alpha_{i},\alpha_{j}\}=\delta_{ij}I$；交叉项须对任意 $\boldsymbol{p}$ 为零，故 $\{\alpha_{i},\beta\}=0$；常数项给出 $\beta^{2}=I$。

    **结论**：能量可开方等价于三组反对易关系；实数或复数无法满足它们，故 $\alpha_{i},\beta$ 只能是矩阵。$\square$

!!! abstract "定理 2.1（维数必为偶数且不小于 4）"
    若厄米矩阵 $\alpha_{i},\beta$ 满足命题 2.1 的三组关系，则它们所在空间的维数 $N$ 必为偶数且 $N\ge4$。

??? note "证明"
    **要证**：$N$ 为偶数，且 $N\ne2$。

    **已知**：$\alpha_{i}^{2}=\beta^{2}=I$，$\{\alpha_{i},\beta\}=0$，诸矩阵厄米。

    **第一步（迹为零）**：由 $\alpha_{i}\beta=-\beta\alpha_{i}$ 与迹的循环性，$\operatorname{Tr}\alpha_{i}=\operatorname{Tr}(\alpha_{i}\beta^{2})=-\operatorname{Tr}(\alpha_{i}\beta^{2})=-\operatorname{Tr}\alpha_{i}$，故 $\operatorname{Tr}\alpha_{i}=0$；同理 $\operatorname{Tr}\beta=0$。

    **第二步（维数为偶数）**：本征值只能为 $\pm1$，迹为零意味着 $\pm1$ 的个数相等，故 $N$ 为偶数。

    **第三步（排除 $N=2$）**：$2\times2$ 厄米无迹矩阵形如 $\boldsymbol{a}\cdot\boldsymbol{\sigma}$，两个这样的矩阵满足 $\{A,B\}=2(\boldsymbol{a}\cdot\boldsymbol{b})I$；四个两两反对易的矩阵需要 $\mathbb{R}^{3}$ 中四个两两正交的非零向量，不可能。

    **结论**：$N$ 为不小于 $4$ 的偶数，最小 $N=4$。$\square$

!!! abstract "定义 2.1（Dirac 方程）"
    四分量旋量 $\psi(\boldsymbol{r},t)$ 若满足

    $$\mathrm{i}\hbar\partial_{t}\psi=\big(-\mathrm{i}\hbar c\,\boldsymbol{\alpha}\cdot\nabla+\beta mc^{2}\big)\psi,\qquad \big(\mathrm{i}\gamma^{\mu}\partial_{\mu}-\tfrac{mc}{\hbar}\big)\psi=0,$$

    则称它满足 **Dirac 方程**（Dirac equation），其中 $H_{D}=-\mathrm{i}\hbar c\,\boldsymbol{\alpha}\cdot\nabla+\beta mc^{2}$ 称为 Dirac 哈密顿量，$\gamma^{0}=\beta$、$\gamma^{i}=\beta\alpha^{i}$ 满足 $\{\gamma^{\mu},\gamma^{\nu}\}=2g^{\mu\nu}I$（$g^{\mu\nu}=\operatorname{diag}(1,-1,-1,-1)$）；$\alpha_{i},\beta$ 厄米且满足命题 2.1。取 $\hbar=c=1$ 即 $\big(\mathrm{i}\gamma^{\mu}\partial_{\mu}-m\big)\psi=0$。

!!! abstract "定义 2.2（标准表示与大小分量）"
    取

    $$\alpha_{i}=\begin{pmatrix}0&\sigma_{i}\\ \sigma_{i}&0\end{pmatrix},\qquad \beta=\begin{pmatrix}I&0\\ 0&-I\end{pmatrix},\qquad \gamma^{i}=\beta\alpha^{i}=\begin{pmatrix}0&\sigma_{i}\\ -\sigma_{i}&0\end{pmatrix},$$

    其中 $\sigma_{i}$ 为 Pauli 矩阵，上述矩阵称为 **Dirac 表示**（Dirac representation，标准表示）。把旋量分块写成 $\psi=\begin{pmatrix}\varphi\\ \chi\end{pmatrix}$，$\varphi$、$\chi$ 分别称为**大分量**与**小分量**。

## 3. 自旋 1/2 的自然出现

四分量不是冗余：$\alpha_{i}$ 的反对易关系与 Pauli 矩阵同型，多出来的那个 $2$ 维指标就是自旋。因此 Dirac 方程的角动量分成轨道部分与自旋部分，轨道角动量不再单独守恒，只有总角动量守恒。

!!! abstract "定义 3.1（Dirac 自旋与螺旋度）"
    令

    $$\boldsymbol{\Sigma}=\begin{pmatrix}\boldsymbol{\sigma}&0\\ 0&\boldsymbol{\sigma}\end{pmatrix},\qquad \boldsymbol{S}=\frac{\hbar}{2}\boldsymbol{\Sigma},\qquad h=\frac{\boldsymbol{\Sigma}\cdot\boldsymbol{p}}{|\boldsymbol{p}|},$$

    称 $\boldsymbol{S}$ 为 **Dirac 自旋**（Dirac spin），$h$ 为**螺旋度**（helicity）。由 Pauli 矩阵代数（$\varepsilon_{ijk}$ 为 Levi-Civita 符号）得 $\Sigma_{i}\Sigma_{j}=\delta_{ij}I+\mathrm{i}\varepsilon_{ijk}\Sigma_{k}$，故 $\boldsymbol{S}$ 满足角动量代数且 $h^{2}=I$。

!!! abstract "定理 3.1（轨道角动量不守恒，$J=L+S$ 守恒）"
    对定义 2.1 的 $H_{D}$，设 $\boldsymbol{L}$ 为轨道角动量、$\boldsymbol{S}$ 为定义 3.1 的 Dirac 自旋，记 $\boldsymbol{J}=\boldsymbol{L}+\boldsymbol{S}$，有

    $$[H_{D},L_{a}]=-\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{a},\qquad [H_{D},S_{a}]=\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{a},\qquad [H_{D},L_{a}+S_{a}]=0 .$$

??? note "证明"
    **要证**：上述三个对易关系。

    **已知**：$H_{D}=c\alpha_{i}p_{i}+\beta mc^{2}$，$[p_{i},L_{a}]=\mathrm{i}\hbar\varepsilon_{iak}p_{k}$，$[\alpha_{i},\Sigma_{a}]=2\mathrm{i}\varepsilon_{iak}\alpha_{k}$，$[L_{a},\beta]=[\Sigma_{a},\beta]=0$，$S_{a}=\tfrac{\hbar}{2}\Sigma_{a}$。

    **第一步（轨道部分）**：$\beta$ 与 $L_{a}$ 对易，故 $[H_{D},L_{a}]=c\alpha_{i}[p_{i},L_{a}]=\mathrm{i}\hbar c\varepsilon_{iak}\alpha_{i}p_{k}=-\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{a}$，末步用 $(\boldsymbol{\alpha}\times\boldsymbol{p})_{a}=-\varepsilon_{iak}\alpha_{i}p_{k}$。

    **第二步（自旋部分）**：$\alpha_{i}$ 与 $p_{i}$ 对易，故 $[H_{D},S_{a}]=\frac{\hbar c}{2}p_{i}[\alpha_{i},\Sigma_{a}]=\mathrm{i}\hbar c\varepsilon_{iak}p_{i}\alpha_{k}=\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{a}$，末步用 $(\boldsymbol{\alpha}\times\boldsymbol{p})_{a}=\varepsilon_{iak}p_{i}\alpha_{k}$。

    **第三步（相加）**：两项等大反号，逐个分量抵消，$[H_{D},L_{a}+S_{a}]=0$。

    **结论**：角动量在轨道与自旋之间交换，只有 $\boldsymbol{J}=\boldsymbol{L}+\boldsymbol{S}$ 守恒；$\boldsymbol{\Sigma}$ 的本征值为 $\pm1$，故 $s=\tfrac12$，与 Pauli 代数一致。$\square$

于是四分量有了分工：块结构标记大、小分量，块内的 $2$ 维指标标记自旋 $\pm\hbar/2$。这解释了为什么 $N=4$：$2\times2$ 的块结构配上每个块内的 $2$ 维自旋空间，自旋不是额外加进去的假设。

## 4. 自由粒子解、正负能谱与正电子

自由 Dirac 方程只是一组常系数方程，代回平面波就得到色散关系。新的问题是 $E<0$ 的解：它可以与正能解在 $\boldsymbol{\alpha}$ 的耦合下互相转化，不能像标量场那样当数学冗余丢掉。

!!! abstract "定理 4.1（自由粒子的能谱与四重解）"
    平面波 $\psi=u\mathrm{e}^{\mathrm{i}(\boldsymbol{p}\cdot\boldsymbol{r}-Et)/\hbar}$（$u$ 为常四分量旋量）满足定义 2.1 当且仅当

    $$E=\pm\sqrt{p^{2}c^{2}+m^{2}c^{4}},$$

    且每个 $\boldsymbol{p}$ 有四个线性无关解：两支能量各按螺旋度 $h=\pm1$ 分为二重。

??? note "证明"
    **要证**：$E^{2}=p^{2}c^{2}+m^{2}c^{4}$，且每个能支二重简并。

    **已知**：命题 2.1 的 $H_{D}^{2}=(p^{2}c^{2}+m^{2}c^{4})I$；定义 3.1 的 $h$。

    **第一步（用平方关系定谱）**：设 $(H_{D}-E)u=0$。因 $E$ 与 $H_{D}$ 对易，左乘 $(H_{D}+E)$ 得

    $$0=(H_{D}+E)(H_{D}-E)u=\big(p^{2}c^{2}+m^{2}c^{4}-E^{2}\big)u,$$

    故 $E^{2}=p^{2}c^{2}+m^{2}c^{4}$。

    **第二步（取 $\boldsymbol{p}=p\boldsymbol{e}_{z}$ 分块）**：此时

    $$H_{D}=\begin{pmatrix}mc^{2}I&cp\sigma_{z}\\ cp\sigma_{z}&-mc^{2}I\end{pmatrix},$$

    它在 $\{(1,0,0,0)^{\mathsf T},(0,0,1,0)^{\mathsf T}\}$ 与 $\{(0,1,0,0)^{\mathsf T},(0,0,0,1)^{\mathsf T}\}$ 张成的不变子空间里各化为 $\begin{pmatrix}mc^{2}&\pm cp\\ \pm cp&-mc^{2}\end{pmatrix}$；两者有同一本征方程 $E^{2}-p^{2}c^{2}-m^{2}c^{4}=0$，每个根在四维空间出现两次。对一般方向用转动协变性或同样分块。

    **第三步（自旋标记）**：两块分别对应 $\sigma_{z}$ 的本征值 $\pm1$，即 $h=\pm1$；四个解可标为 $(+E,+)$、$(+E,-)$、$(-E,+)$、$(-E,-)$。

    **结论**：能量取 $\pm\sqrt{p^{2}c^{2}+m^{2}c^{4}}$ 两支，各二重简并，共四个独立解。$\square$

负能解的解释经历了从 Dirac 海（Dirac sea）到反粒子的转变：Dirac 起初假设负能态被电子填满，空位表现为质量与电子相同、电荷为 $+e$ 的粒子，1932 年 Anderson 在宇宙线中找到了正电子。现代语言不需要海：负能解沿时间反向传播等价于正能的反粒子，$E<0$ 只是“把粒子换成反粒子”的记账方式。于是电子—正电子对产生的阈值为 $2mc^{2}\approx1.022\ \mathrm{MeV}$，正是能隙 $|E|\ge mc^{2}$ 在散射中的表现。

## 5. 氢原子精细结构

把电子放进核电荷数为 $Z$ 的库仑场 $V(r)=-\frac{Ze^{2}}{4\pi\varepsilon_{0}r}$，记 $\alpha=\frac{e^{2}}{4\pi\varepsilon_{0}\hbar c}\approx1/137$，Dirac 方程可以精确求解。氢原子的 $v\sim Z\alpha c$，相对论效应是 $(Z\alpha)^{2}$ 阶的小量，却把 Bohr 理论中与轨道量子数 $l$ 有关的简并改写成只依赖总角动量量子数 $j$ 的分裂，量级约 $10^{-5}\ \mathrm{eV}$。

!!! abstract "定理 5.1（库仑场的 Dirac 能级）"
    取点核势 $V(r)=-\frac{Ze^{2}}{4\pi\varepsilon_{0}r}$（$Z\alpha<1$），束缚态能量只依赖主量子数 $n$ 与总角动量量子数 $j$：

    $$E_{nj}=mc^{2}\left[1+\frac{(Z\alpha)^{2}}{\left(n-j-\frac12+\sqrt{\left(j+\frac12\right)^{2}-(Z\alpha)^{2}}\right)^{2}}\right]^{-1/2},\qquad j=\frac12,\frac32,\dots,n-\frac12 .$$

??? note "推导"
    **要证**：展开到 $(Z\alpha)^{4}$ 阶，

    $$E_{nj}\simeq mc^{2}-\frac{Ry\,Z^{2}}{n^{2}}-\frac{mc^{2}(Z\alpha)^{4}}{2n^{3}}\left[\frac{1}{j+\frac12}-\frac{3}{4n}\right],\qquad Ry=\tfrac12 mc^{2}\alpha^{2}.$$

    **已知**：定理 5.1 的精确表达式；$x=(Z\alpha)^{2}\ll1$；$s=j+\frac12$。

    **第一步（展开根号）**：$\sqrt{s^{2}-x}=s-\frac{x}{2s}-\frac{x^{2}}{8s^{3}}+\cdots$，故 $D=n-s+\sqrt{s^{2}-x}=n\big(1-\frac{x}{2sn}\big)+O(x^{2})$。

    **第二步（展开分母）**：$D^{-2}=n^{-2}\big(1+\frac{x}{sn}\big)+O(x^{2})$。

    **第三步（展开外层并合并）**：由 $(1+xD^{-2})^{-1/2}=1-\frac{x}{2D^{2}}+\frac{3x^{2}}{8D^{4}}+\cdots$ 得

    $$E_{nj}=mc^{2}\left[1-\frac{x}{2n^{2}}-\frac{x^{2}}{2sn^{3}}+\frac{3x^{2}}{8n^{4}}\right]+O(x^{3}).$$

    **结论**：代回 $x=(Z\alpha)^{2}$、$Ry=\frac12 mc^{2}\alpha^{2}$ 并整理，即得展开式，三项依次是静止能量、Bohr 能级与精细结构。$\square$

展开的小参数是 $(Z\alpha)^{2}$，只保留到 $(Z\alpha)^{4}$ 阶；$Z\alpha\ll1$ 时收敛，高 $Z$ 原子须用未展开的精确式并计入核的有限尺寸。展开式的第三项依赖 $j$ 而不依赖 $l$：$2s_{1/2}$ 与 $2p_{1/2}$ 仍简并，$2p_{3/2}$ 与 $2p_{1/2}$ 的间隔为 $\frac{mc^{2}(Z\alpha)^{4}}{32}\approx4.5\times10^{-5}\ \mathrm{eV}$。改用微扰论时，正好需要相对论动能 $-\frac{p^{4}}{8m^{3}c^{2}}$、自旋—轨道耦合 $\frac{1}{2m^{2}c^{2}}\frac{1}{r}\frac{\mathrm{d}V}{\mathrm{d}r}\boldsymbol{L}\cdot\boldsymbol{S}$（含 Thomas 进动的因子 $\frac12$）与 Darwin 项 $\frac{\hbar^{2}}{8m^{2}c^{2}}\nabla^{2}V$ 三项，其和与定理 5.1 的展开逐项重合。$2s_{1/2}$ 与 $2p_{1/2}$ 的残余分裂为 Lamb 位移（Lamb shift），量级 $4\times10^{-6}\ \mathrm{eV}$，已属量子电动力学范围。

## 6. 非相对论极限与 Pauli 方程

把 $\psi=(\varphi,\chi)$ 代回并消去小分量，就把 Dirac 方程压回二分量形式。$|\chi|$ 比 $|\varphi|$ 小 $v/c$ 量级；领头消去给出 Pauli 方程，保留自旋与磁矩，但丢掉自旋—轨道耦合，后者要更高阶的展开才会出现。

!!! abstract "定理 6.1（Pauli 极限）"
    在定义 2.2 的标准表示下做最小耦合 $\boldsymbol{p}\to\boldsymbol{p}-q\boldsymbol{A}$、$\mathrm{i}\hbar\partial_{t}\to\mathrm{i}\hbar\partial_{t}-q\Phi$（$q$ 为粒子电荷，$\boldsymbol{A},\Phi$ 为电磁矢势与标势，$\boldsymbol{B}=\nabla\times\boldsymbol{A}$），则非相对论极限下大分量满足 **Pauli 方程**（Pauli equation）

    $$\mathrm{i}\hbar\partial_{t}\varphi=\left[\frac{(\boldsymbol{p}-q\boldsymbol{A})^{2}}{2m}+q\Phi-\frac{q\hbar}{2m}\boldsymbol{\sigma}\cdot\boldsymbol{B}\right]\varphi,$$

    第三项可写为 $-\frac{q}{m}\boldsymbol{S}\cdot\boldsymbol{B}$，与 $\boldsymbol{\mu}=g\frac{q}{2m}\boldsymbol{S}$ 比较得 $g=2$；电子 $q=-e$ 时 $\boldsymbol{\mu}=-\frac{e}{m}\boldsymbol{S}$。

??? note "推导"
    **要证**：消去 $\chi$ 后大分量满足上式，且 $\boldsymbol{\sigma}\cdot\boldsymbol{B}$ 项的系数为 $-\frac{q\hbar}{2m}$。

    **已知**：定义 2.2 的分块形式；$\sigma_{i}\sigma_{j}=\delta_{ij}I+\mathrm{i}\varepsilon_{ijk}\sigma_{k}$；$\pi_{i}=p_{i}-qA_{i}$ 满足 $[\pi_{i},\pi_{j}]=\mathrm{i}\hbar q\varepsilon_{ijk}B_{k}$；$E=mc^{2}+\varepsilon$，$\varepsilon\ll mc^{2}$。

    **第一步（写出两个耦合方程）**：把分块形式代入 $(E-q\Phi)\psi=(c\boldsymbol{\alpha}\cdot\boldsymbol{\pi}+\beta mc^{2})\psi$，得

    $$\big(E-mc^{2}-q\Phi\big)\varphi=c\boldsymbol{\sigma}\cdot\boldsymbol{\pi}\chi,\qquad \big(E+mc^{2}-q\Phi\big)\chi=c\boldsymbol{\sigma}\cdot\boldsymbol{\pi}\varphi .$$

    **第二步（解出小分量）**：在 $1/c^{2}$ 阶把分母视为 $2mc^{2}$，得 $\chi=\frac{\boldsymbol{\sigma}\cdot\boldsymbol{\pi}}{2mc}\varphi$，即 $|\chi|\sim\frac{v}{c}|\varphi|$。

    **第三步（化简 $\boldsymbol{\sigma}\cdot\boldsymbol{\pi}$ 的平方）**：把 $\chi$ 代回第一式，并用 $\boldsymbol{\sigma}\cdot\boldsymbol{\pi}\,\boldsymbol{\sigma}\cdot\boldsymbol{\pi}=\pi^{2}-\hbar q\boldsymbol{\sigma}\cdot\boldsymbol{B}$，得

    $$\big(E-mc^{2}-q\Phi\big)\varphi=\frac{1}{2m}\big(\pi^{2}-\hbar q\boldsymbol{\sigma}\cdot\boldsymbol{B}\big)\varphi .$$

    **第四步（回到时间演化）**：把 $E-mc^{2}$ 换成非相对论能量算符 $\mathrm{i}\hbar\partial_{t}-mc^{2}$，整理即得 Pauli 方程。

    **结论**：$g=2$ 不是额外假设，而是一阶方程加最小耦合在 $1/c^{2}$ 阶的必然结果。$\square$

更精细的 Foldy–Wouthuysen 变换会补上相对论动能、自旋—轨道与 Darwin 三项，正是氢原子精细结构微扰论的输入。实验给出 $g/2=1.001\,159\,652\ldots$，比 $2$ 多出约 $1.16\times10^{-3}$ 的反常磁矩，只能由量子电动力学的圈图修正解释；Dirac 方程的 $g=2$ 是这条展开的第一项。

## 例题

!!! example "例 1（Klein–Gordon 的能隙与负密度）"
    取自然单位 $\hbar=c=1$、$m=1$（以下能量以 $mc^{2}$、动量以 $mc$ 为单位），平面波 $\varphi=A\mathrm{e}^{\mathrm{i}(3z/4-Et)}$。求：(1) 允许的 $E$；(2) 群速度与相速度；(3) 守恒密度 $\rho$；(4) 非相对论动能近似与精确值之差。

??? note "解答"
    **(1)** $E^{2}=p^{2}+m^{2}=\frac{9}{16}+1=\frac{25}{16}$，故 $E=\pm\frac54$，能隙为 $|E|\ge m=1$。

    **(2)** 群速度 $v=\frac{\mathrm{d}E}{\mathrm{d}p}=\frac{p}{E}=\frac35=0.6c$，相速度 $\frac{E}{p}=\frac53$，乘积为 $c^{2}$。

    **(3)** $\rho=\frac{E|A|^{2}}{m}=\pm\frac54|A|^{2}$，负能解的密度为负，不能当概率密度。

    **(4)** 精确动能 $E-m=\frac14$，非相对论值 $\frac{p^{2}}{2m}=\frac{9}{32}\approx0.281$，相对差约 $12.5\%$，量级为 $(p/mc)^{2}$。

!!! example "例 2（氢原子 $2p$ 的精细结构分裂）"
    取 $\alpha=1/137.036$、$mc^{2}=511\ \mathrm{keV}$，用定理 5.1 的展开式求 $2p_{3/2}$ 与 $2p_{1/2}$ 的能量差及对应频率，并说明 $2s_{1/2}$ 的位置。

??? note "解答"
    对 $n=2$，$\frac{1}{j+1/2}-\frac{3}{4n}$ 在 $j=\frac12$ 时为 $\frac58$、在 $j=\frac32$ 时为 $\frac18$，故

    $$\Delta E=\frac{mc^{2}\alpha^{4}}{2\cdot 2^{3}}\left(\frac58-\frac18\right)=\frac{mc^{2}\alpha^{4}}{32}.$$

    代入 $mc^{2}\alpha^{4}=511\times10^{3}\times(7.2974\times10^{-3})^{4}\approx1.45\times10^{-3}\ \mathrm{eV}$，得 $\Delta E\approx4.5\times10^{-5}\ \mathrm{eV}$，频率 $\nu=\Delta E/h\approx1.1\times10^{10}\ \mathrm{Hz}\approx11\ \mathrm{GHz}$。$2s_{1/2}$ 与 $2p_{1/2}$ 同为 $j=\frac12$，在此近似下简并，两者之间只有 Lamb 位移。

## 习题

1. 由 Dirac 方程证明 $\partial_{t}(\psi^{\dagger}\psi)+\nabla\cdot(c\psi^{\dagger}\boldsymbol{\alpha}\psi)=0$，从而 $j^{\mu}=c\bar{\psi}\gamma^{\mu}\psi$ 守恒且 $j^{0}/c=|\psi|^{2}>0$；与命题 1.1 对照。
2. 证明 $[\boldsymbol{\Sigma}\cdot\boldsymbol{p},H_{D}]=0$ 与 $(\boldsymbol{\Sigma}\cdot\boldsymbol{p})^{2}=p^{2}I$，并说明螺旋度为何能当第四个量子数。

??? note "习题答案"
    **1.** 由 $\mathrm{i}\hbar\partial_{t}\psi=-\mathrm{i}\hbar c\boldsymbol{\alpha}\cdot\nabla\psi+\beta mc^{2}\psi$ 得 $\partial_{t}\psi=-c\boldsymbol{\alpha}\cdot\nabla\psi-\mathrm{i}\frac{mc^{2}}{\hbar}\beta\psi$；取厄米共轭得 $\partial_{t}\psi^{\dagger}=-c(\nabla\psi^{\dagger})\cdot\boldsymbol{\alpha}+\mathrm{i}\frac{mc^{2}}{\hbar}\psi^{\dagger}\beta$。两者分别右乘、左乘后相加，$\beta$ 项相消：

    $$\partial_{t}(\psi^{\dagger}\psi)=-c\big[(\nabla\psi^{\dagger})\cdot\boldsymbol{\alpha}\psi+\psi^{\dagger}\boldsymbol{\alpha}\cdot\nabla\psi\big]=-c\nabla\cdot(\psi^{\dagger}\boldsymbol{\alpha}\psi),$$

    于是 $\partial_{\mu}j^{\mu}=0$，$j^{\mu}=c\bar{\psi}\gamma^{\mu}\psi$、$\bar{\psi}=\psi^{\dagger}\gamma^{0}$，$j^{0}=c\psi^{\dagger}\psi$ 正定——这正是 Dirac 方程能当单粒子方程、而 Klein–Gordon 方程不能的原因。

    **2.** $\boldsymbol{\Sigma}$ 与 $\boldsymbol{p}$、$\beta$ 都对易，故

    $$[\boldsymbol{\Sigma}\cdot\boldsymbol{p},H_{D}]=c p_{i}p_{j}[\Sigma_{i},\alpha_{j}]=2\mathrm{i}c\varepsilon_{ijk}p_{i}p_{j}\alpha_{k}=0,$$

    因为 $\varepsilon_{ijk}p_{i}p_{j}=0$。又 $\Sigma_{i}\Sigma_{j}=\delta_{ij}I+\mathrm{i}\varepsilon_{ijk}\Sigma_{k}$ 给出 $(\boldsymbol{\Sigma}\cdot\boldsymbol{p})^{2}=p^{2}I$。于是 $h=\boldsymbol{\Sigma}\cdot\boldsymbol{p}/|\boldsymbol{p}|$ 与 $H_{D}$ 对易且 $h^{2}=1$，可与 $H_{D}$ 同时对角化，给每个能级再添一个 $\pm1$ 标签，与定理 4.1 的二重简并相符。

## 相关页面

- 前置：[形式体系与态矢量](formalism.md)——态矢量、厄米算符与时间演化，本页方程都写在这套框架里。
- 前置：[角动量与自旋](cohen-spin.md)——Pauli 矩阵与角动量代数，是自旋论证的出发点。
- 平行主题：[定态微扰与散射](perturbation-scattering.md)——微扰与散射三页的阅读顺序。
- 进阶：[定态微扰：非简并与简并](perturbation-scattering-stationary.md)——精细结构三项修正的微扰论框架。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
