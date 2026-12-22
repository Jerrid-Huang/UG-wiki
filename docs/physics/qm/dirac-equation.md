# 相对论性电子方程与自旋

薛定谔方程把能量当作 $p^{2}/2m$，电子速度接近 $c$ 时它必然失效：氢原子基态电子的速度已是 $v\sim\alpha c$，相对论修正虽只有 $\alpha^{2}\sim10^{-5}$ 的量级，却正好是可测的精细结构。本页先说明把相对论色散关系直接量子化所得到的 Klein–Gordon 方程为何不能充当单粒子方程，再跟着 Dirac 把能量“开平方”，看自旋 $1/2$ 与 $g=2$ 如何从矩阵代数里被逼出来，最后解出自由粒子的正负能谱、正电子与氢原子的精细结构，并用非相对论极限落回 Pauli 方程。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md)中的哈密顿量、厄米算符与时间演化；[角动量与自旋](cohen-spin.md)中的 Pauli 矩阵与角动量代数；[氢原子与角动量](../quantum/hydrogen.md)中的库仑场解。

    后续：[对称性与守恒律](symmetry-conservation.md)把自旋放进连续对称性的语言；[近似方法](approximation-methods.md)用微扰论复核本页的精细结构；[量子物理](../quantum/index.md)给出反物质与自旋的实验背景。

## 1. Klein–Gordon 方程及其困难

把 $E\to\mathrm{i}\hbar\partial_{t}$、$\boldsymbol{p}\to-\mathrm{i}\hbar\nabla$ 代入 $E^{2}=p^{2}c^{2}+m^{2}c^{4}$，得到的二阶方程就是 Klein–Gordon 方程。它自动洛伦兹协变，也自动给出正确的色散关系；麻烦出在“概率”这一侧。

!!! abstract "定义 1.1（Klein–Gordon 方程）"
    满足

    $$\left(\Box+\mu^{2}\right)\varphi=0,\qquad \Box=\frac{1}{c^{2}}\frac{\partial^{2}}{\partial t^{2}}-\nabla^{2},\qquad \mu=\frac{mc}{\hbar}$$

    的实或复标量场 $\varphi(\boldsymbol{r},t)$ 称为 Klein–Gordon 场，上式称为 **Klein–Gordon 方程**（Klein–Gordon equation）。与薛定谔方程不同，它对时间是二阶的，故初值需要 $\varphi$ 与 $\partial_{t}\varphi$ 两份数据。

!!! abstract "命题 1.1（Klein–Gordon 的守恒流）"
    若 $\varphi$ 满足定义 1.1，则

    $$j^{0}=\frac{\mathrm{i}\hbar}{2mc^{2}}\big(\varphi^{*}\partial_{t}\varphi-\varphi\partial_{t}\varphi^{*}\big),\qquad \boldsymbol{j}=\frac{\hbar}{2m\mathrm{i}}\big(\varphi^{*}\nabla\varphi-(\nabla\varphi^{*})\varphi\big),\qquad \partial_{t}j^{0}+\nabla\cdot\boldsymbol{j}=0 .$$

    写成四维形式即 $j^{\mu}=\frac{\mathrm{i}\hbar}{2m}\big(\varphi^{*}\partial^{\mu}\varphi-(\partial^{\mu}\varphi^{*})\varphi\big)$、$\partial_{\mu}j^{\mu}=0$。

??? note "证明"
    **要证**：$\partial_{t}j^{0}+\nabla\cdot\boldsymbol{j}=0$，即 $\partial_{\mu}j^{\mu}=0$。

    **已知**：定义 1.1 的方程与它的复共轭；$\mu^{2}=m^{2}c^{2}/\hbar^{2}$ 是实常数。

    **第一步（配出全导数）**：用 $\varphi^{*}$ 左乘方程，再减去其复共轭乘 $\varphi$，$\mu^{2}|\varphi|^{2}$ 项相消，得

    $$\frac{1}{c^{2}}\big(\varphi^{*}\partial_{t}^{2}\varphi-\varphi\partial_{t}^{2}\varphi^{*}\big)-\big(\varphi^{*}\nabla^{2}\varphi-\varphi\nabla^{2}\varphi^{*}\big)=0 .$$

    **第二步（识别为导数）**：两个括号分别是 $\partial_{t}\big(\varphi^{*}\partial_{t}\varphi-\varphi\partial_{t}\varphi^{*}\big)$ 与 $\nabla\cdot\big(\varphi^{*}\nabla\varphi-\varphi\nabla\varphi^{*}\big)$，于是

    $$\partial_{t}\Big[\frac{1}{c^{2}}\big(\varphi^{*}\partial_{t}\varphi-\varphi\partial_{t}\varphi^{*}\big)\Big]+\nabla\cdot\big[\varphi\nabla\varphi^{*}-\varphi^{*}\nabla\varphi\big]=0 .$$

    **第三步（乘归一化因子）**：两边乘 $\mathrm{i}\hbar/(2m)$，两个方括号正是命题中的 $j^{0}$ 与 $\boldsymbol{j}$。

    **结论**：$\partial_{\mu}j^{\mu}=0$ 成立；但 $j^{0}$ 含 $\partial_{t}\varphi$，其符号由 $\partial_{t}\varphi$ 决定，不保证非负。$\square$

!!! abstract "定理 1.1（负能解与负概率密度）"
    平面波 $\varphi=A\mathrm{e}^{\mathrm{i}(\boldsymbol{p}\cdot\boldsymbol{r}-Et)/\hbar}$ 满足定义 1.1 当且仅当

    $$E=\pm\sqrt{p^{2}c^{2}+m^{2}c^{4}},$$

    且该解的守恒密度为 $j^{0}=E|A|^{2}/(mc^{2})$；对负能解 $\rho=j^{0}<0$。

??? note "证明"
    **要证**：$E^{2}=p^{2}c^{2}+m^{2}c^{4}$，且 $j^{0}=E|A|^{2}/(mc^{2})$。

    **已知**：定义 1.1 的方程；命题 1.1 中 $j^{0}$ 的表达式。

    **第一步（代回方程定出 $E$）**：平面波给出 $\partial_{t}^{2}\varphi=-(E^{2}/\hbar^{2})\varphi$ 与 $\nabla^{2}\varphi=-(p^{2}/\hbar^{2})\varphi$，代入并约去 $\varphi$：

    $$-\frac{E^{2}}{\hbar^{2}c^{2}}+\frac{p^{2}}{\hbar^{2}}+\frac{m^{2}c^{2}}{\hbar^{2}}=0\quad\Longrightarrow\quad E^{2}=p^{2}c^{2}+m^{2}c^{4}.$$

    **第二步（算密度）**：由 $\partial_{t}\varphi=-(\mathrm{i}E/\hbar)\varphi$ 得 $\varphi^{*}\partial_{t}\varphi-\varphi\partial_{t}\varphi^{*}=-2\mathrm{i}E|A|^{2}/\hbar$，故

    $$j^{0}=\frac{\mathrm{i}\hbar}{2mc^{2}}\Big(-\frac{2\mathrm{i}E|A|^{2}}{\hbar}\Big)=\frac{E|A|^{2}}{mc^{2}}.$$

    **第三步（读出符号）**：$E<0$ 时 $j^{0}<0$，故 $j^{0}$ 不能解释为概率密度。

    **结论**：方程允许任意负能与负“概率”，它只能是场方程，不能当单粒子波函数方程。$\square$

负能并不是唯一的病：二阶的时间导数让初值问题必须同时指定 $\partial_{t}\varphi$，而能隙 $|E|\ge mc^{2}$ 又意味着单粒子图像在强场下必然失效（Klein 佯谬：势阶超过 $2mc^{2}$ 时入射波被“拉”出负能态，反射系数大于 $1$）。要一个只含 $\psi$、且守恒密度正定的一阶方程，就必须对能量本身开平方。

## 2. Dirac 方程的构造：能量开方与矩阵代数

Dirac 的策略是绕开平方：找若干个常矩阵，使 $H=c\alpha_{i}p_{i}+\beta mc^{2}$ 的平方恰好等于 $p^{2}c^{2}+m^{2}c^{4}$。若能做到，方程对时间一阶，守恒密度只能是 $\psi^{\dagger}\psi$，而 $\psi$ 必须多带几个分量。

!!! abstract "命题 2.1（开方的条件）"
    设 $H=c\alpha_{i}p_{i}+\beta mc^{2}$，其中 $\alpha_{i},\beta$ 是与 $\boldsymbol{p}$ 对易的常矩阵。若 $H^{2}=(p^{2}c^{2}+m^{2}c^{4})I$ 对任意 $\boldsymbol{p}$ 成立，则

    $$\alpha_{i}\alpha_{j}+\alpha_{j}\alpha_{i}=2\delta_{ij}I,\qquad \alpha_{i}\beta+\beta\alpha_{i}=0,\qquad \beta^{2}=I .$$

??? note "证明"
    **要证**：上述三组反对易关系。

    **已知**：$H^{2}=(p^{2}c^{2}+m^{2}c^{4})I$ 对任意 $\boldsymbol{p}$ 成立；$\alpha_{i},\beta$ 与 $p_{j}$ 对易。

    **第一步（展开）**：把 $H$ 自乘并按 $p$ 的次数分组，

    $$H^{2}=c^{2}\alpha_{i}\alpha_{j}p_{i}p_{j}+mc^{3}\big(\alpha_{i}\beta+\beta\alpha_{i}\big)p_{i}+\beta^{2}m^{2}c^{4}.$$

    **第二步（按 $\boldsymbol{p}$ 的幂次比较系数）**：$p_{i}p_{j}$ 对 $i,j$ 对称，故第一项只依赖 $\alpha_{i}\alpha_{j}$ 的对称部分 $\tfrac12\{\alpha_{i},\alpha_{j}\}$；与 $p^{2}c^{2}$ 比较得 $\tfrac12\{\alpha_{i},\alpha_{j}\}=\delta_{ij}I$。交叉项须对任意 $\boldsymbol{p}$ 为零，故 $\{\alpha_{i},\beta\}=0$；常数项给出 $\beta^{2}=I$。

    **结论**：能量可开方等价于这三组反对易关系。实数或复数满足不了它：$\beta^{2}=1$ 只允许 $\beta=\pm1$，而 $\{\alpha_{i},\beta\}=0$ 便迫使 $\alpha_{i}=0$，与 $\alpha_{i}^{2}=1$ 矛盾，故 $\alpha_{i},\beta$ 只能是矩阵。$\square$

!!! abstract "定义 2.1（Dirac 方程）"
    四分量旋量 $\psi(\boldsymbol{r},t)$ 若满足

    $$\mathrm{i}\hbar\partial_{t}\psi=\big(-\mathrm{i}\hbar c\,\boldsymbol{\alpha}\cdot\nabla+\beta mc^{2}\big)\psi,\qquad \big(\mathrm{i}\gamma^{\mu}\partial_{\mu}-\tfrac{mc}{\hbar}\big)\psi=0,$$

    则称它满足 **Dirac 方程**（Dirac equation）。其中 $\alpha_{i},\beta$ 厄米并满足命题 2.1 的关系，$\gamma^{0}=\beta$、$\gamma^{i}=\beta\alpha^{i}$ 满足 $\{\gamma^{\mu},\gamma^{\nu}\}=2g^{\mu\nu}I$；取 $\hbar=c=1$ 即 $\big(\mathrm{i}\gamma^{\mu}\partial_{\mu}-m\big)\psi=0$。

!!! abstract "定理 2.1（维数必为偶数且不小于 4）"
    若厄米矩阵 $\alpha_{i},\beta$ 满足命题 2.1 的三组关系，则它们所在空间的维数 $N$ 必为偶数且 $N\ge4$。

??? note "证明"
    **要证**：$N$ 为偶数，且 $N\ne2$。

    **已知**：$\alpha_{i}^{2}=\beta^{2}=I$；$\{\alpha_{i},\beta\}=0$；诸矩阵厄米。

    **第一步（迹为零）**：由 $\alpha_{i}\beta=-\beta\alpha_{i}$ 与迹的循环性，

    $$\operatorname{tr}\alpha_{i}=\operatorname{tr}\big(\alpha_{i}\beta^{2}\big)=\operatorname{tr}\big(\beta\alpha_{i}\beta\big)=-\operatorname{tr}\big(\alpha_{i}\beta^{2}\big)=-\operatorname{tr}\alpha_{i};$$

    同理 $\operatorname{tr}\beta=\operatorname{tr}\big(\beta\alpha_{x}^{2}\big)=\operatorname{tr}\big(\alpha_{x}\beta\alpha_{x}\big)=-\operatorname{tr}\big(\beta\alpha_{x}^{2}\big)=-\operatorname{tr}\beta$。故 $\operatorname{tr}\alpha_{i}=\operatorname{tr}\beta=0$。

    **第二步（维数为偶数）**：$\alpha_{i}^{2}=\beta^{2}=I$ 且矩阵厄米，本征值只能是 $\pm1$；迹为零意味着 $+1$ 与 $-1$ 的个数相等，故 $N$ 为偶数。

    **第三步（排除 $N=2$）**：$2\times2$ 的厄米无迹矩阵都可写成 $\boldsymbol{a}\cdot\boldsymbol{\sigma}$，而两个这样的矩阵满足 $\{A,B\}=2(\boldsymbol{a}\cdot\boldsymbol{b})I$。若四个矩阵两两反对易，其系数向量须是 $\mathbb{R}^{3}$ 中四个两两正交的非零向量，这不可能。

    **结论**：$N$ 为不小于 $4$ 的偶数，最小即 $N=4$，这正是四分量旋量的来历。$\square$

!!! abstract "定义 2.2（标准表示与大小分量）"
    取

    $$\alpha_{i}=\begin{pmatrix}0&\sigma_{i}\\ \sigma_{i}&0\end{pmatrix},\qquad \beta=\begin{pmatrix}I&0\\ 0&-I\end{pmatrix},\qquad \gamma^{i}=\beta\alpha^{i}=\begin{pmatrix}0&\sigma_{i}\\ -\sigma_{i}&0\end{pmatrix},$$

    称为 **Dirac 表示**（标准表示）。此时把旋量分块写成 $\psi=\begin{pmatrix}\varphi\\ \chi\end{pmatrix}$，$\varphi$、$\chi$ 各为二分量，分别叫**大分量**与**小分量**。

## 3. 自旋 1/2 的自然出现：Pauli 矩阵与四分量旋量

四分量不是冗余：$\alpha_{i}$ 的反对易关系与 Pauli 矩阵同型，多出来的那个 $2$ 维指标就是自旋。也正因为它，Dirac 方程的角动量分成了两份：轨道角动量不再单独守恒，$\boldsymbol{L}+\boldsymbol{S}$ 才守恒。

!!! abstract "定义 3.1（Dirac 自旋与螺旋度）"
    令

    $$\boldsymbol{\Sigma}=\begin{pmatrix}\boldsymbol{\sigma}&0\\ 0&\boldsymbol{\sigma}\end{pmatrix},\qquad \boldsymbol{S}=\frac{\hbar}{2}\boldsymbol{\Sigma},\qquad h=\frac{\boldsymbol{\Sigma}\cdot\boldsymbol{p}}{|\boldsymbol{p}|},$$

    称 $\boldsymbol{S}$ 为 **Dirac 自旋**（Dirac spin）、$h$ 为**螺旋度**（helicity）。由 Pauli 矩阵的代数得 $\Sigma_{i}^{2}=I$、$\Sigma_{i}\Sigma_{j}+\Sigma_{j}\Sigma_{i}=2\delta_{ij}I$，即 $\Sigma_{i}\Sigma_{j}=\delta_{ij}I+\mathrm{i}\varepsilon_{ijk}\Sigma_{k}$，故 $\boldsymbol{S}$ 满足角动量代数、$h^{2}=I$。

!!! abstract "定理 3.1（轨道角动量不守恒，$J=L+S$ 守恒）"
    对定义 2.1 的 $H_{D}$，有

    $$[H_{D},L_{j}]=\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{j},\qquad [H_{D},S_{j}]=-\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{j},\qquad [H_{D},L_{j}+S_{j}]=0 .$$

??? note "证明"
    **要证**：$[H_{D},L_{j}]=\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{j}$ 与 $[H_{D},S_{j}]=-\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{j}$，从而 $[H_{D},L_{j}+S_{j}]=0$。

    **已知**：$H_{D}=c\alpha_{i}p_{i}+\beta mc^{2}$；$[p_{i},L_{j}]=\mathrm{i}\hbar\varepsilon_{ijk}p_{k}$；$[\alpha_{i},\Sigma_{j}]=2\mathrm{i}\varepsilon_{ijk}\alpha_{k}$；$[L_{j},\beta]=[\Sigma_{j},\beta]=0$；$S_{j}=\tfrac{\hbar}{2}\Sigma_{j}$。

    **第一步（轨道部分）**：$\beta$ 与 $L_{j}$ 对易，故

    $$[H_{D},L_{j}]=c\alpha_{i}[p_{i},L_{j}]=\mathrm{i}\hbar c\,\varepsilon_{ijk}\alpha_{i}p_{k}=\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{j}.$$

    **第二步（自旋部分）**：$\alpha_{i}$ 与 $p_{i}$ 对易，故

    $$[H_{D},S_{j}]=\frac{\hbar c}{2}p_{i}[\alpha_{i},\Sigma_{j}]=\frac{\hbar c}{2}\cdot 2\mathrm{i}\varepsilon_{ijk}p_{i}\alpha_{k}=-\mathrm{i}\hbar c(\boldsymbol{\alpha}\times\boldsymbol{p})_{j},$$

    末一步用到 $(\boldsymbol{\alpha}\times\boldsymbol{p})_{j}=\varepsilon_{jab}\alpha_{a}p_{b}=-\varepsilon_{ijk}p_{i}\alpha_{k}$：$\alpha_{k}$ 与 $p_{i}$ 对易，把指标次序换一次，Levi-Civita 符号就变号。

    **第三步（相加）**：两项符号相反，逐个分量抵消，$[H_{D},L_{j}+S_{j}]=0$。

    **结论**：角动量在轨道与自旋之间交换，只有 $\boldsymbol{J}=\boldsymbol{L}+\boldsymbol{S}$ 守恒；而 $\boldsymbol{\Sigma}$ 的本征值为 $\pm1$，故 $s=\frac12$，与自旋 $1/2$ 的 Pauli 代数一致。$\square$

于是四分量有了分工：$2\times2$ 的块结构标记大、小分量，块内的 $2$ 维标记自旋 $\pm\frac{\hbar}{2}$，正好凑成 $2+2$。这解释了第 2 节为什么必须 $N=4$，也说明自旋不是额外加进去的假设：Dirac 方程的每一次转动都自动把轨道与自旋一起旋转，$g=2$ 的那个因子就藏在这套反对易关系里，第 6 节会把它显式算出来。

## 4. 自由粒子解、正负能谱与正电子

自由的 Dirac 方程只是一组常系数方程，代回平面波就得到色散关系。真正的新问题是 $E<0$ 的解：KG 方程可以把它当数学冗余丢掉，Dirac 方程却丢不掉——负能解与正能解在 $\boldsymbol{\alpha}$ 的耦合下可以互相转化。

!!! abstract "定理 4.1（自由粒子的能谱与四重解）"
    平面波 $\psi=u\mathrm{e}^{\mathrm{i}(\boldsymbol{p}\cdot\boldsymbol{r}-Et)/\hbar}$ 满足定义 2.1 当且仅当

    $$E=\pm\sqrt{p^{2}c^{2}+m^{2}c^{4}},$$

    且对每个 $\boldsymbol{p}$ 恰有四个线性无关的解：能量取 $\pm\sqrt{p^{2}c^{2}+m^{2}c^{4}}$ 两支，每支再按螺旋度 $h=\pm1$ 分成两个。

??? note "证明"
    **要证**：$E^{2}=p^{2}c^{2}+m^{2}c^{4}$，且每个能支为二重简并。

    **已知**：命题 2.1 的反对易关系 $H_{D}^{2}=(p^{2}c^{2}+m^{2}c^{4})I$；定义 3.1 的 $\boldsymbol{\Sigma}$ 与 $h$；$E$ 是标量。

    **第一步（用平方关系定谱）**：设 $(H_{D}-E)u=0$。因为 $E$ 与 $H_{D}$ 对易，可在左端再乘 $(H_{D}+E)$：

    $$0=(H_{D}+E)(H_{D}-E)u=\big(H_{D}^{2}-E^{2}\big)u=\big(p^{2}c^{2}+m^{2}c^{4}-E^{2}\big)u,$$

    故 $E^{2}=p^{2}c^{2}+m^{2}c^{4}$。

    **第二步（取 $\boldsymbol{p}=p\boldsymbol{e}_{z}$ 显式分块）**：此时

    $$H_{D}=\begin{pmatrix}mc^{2}I&cp\sigma_{z}\\ cp\sigma_{z}&-mc^{2}I\end{pmatrix},$$

    它在 $\{(1,0,0,0)^{\mathsf{T}},(0,0,1,0)^{\mathsf{T}}\}$ 与 $\{(0,1,0,0)^{\mathsf{T}},(0,0,0,1)^{\mathsf{T}}\}$ 张成的不变子空间里分别化为 $\begin{pmatrix}mc^{2}&\pm cp\\ \pm cp&-mc^{2}\end{pmatrix}$；两个 $2\times2$ 块有同一特征方程 $E^{2}-p^{2}c^{2}-m^{2}c^{4}=0$，它的两个根在每个块中各出现一次，故在整个四维空间里每个根出现两次。对一般方向，用同样的分块或直接用转动协变性。

    **第三步（自旋标记）**：两块分别对应 $\sigma_{z}$ 的本征值 $+1$ 与 $-1$，即 $h=\pm1$；四个解可标为 $(+E,+)$、$(+E,-)$、$(-E,+)$、$(-E,-)$。

    **结论**：能量只有 $\pm\sqrt{p^{2}c^{2}+m^{2}c^{4}}$ 两个值，各二重简并，共四个独立解。$\square$

负能解怎么处理，是 Dirac 方程最曲折的一步。Dirac 起初假设所有负能态被电子填满（**Dirac 海**），一个空位（“空穴”）表现为质量与电子相同、电荷为 $+e$ 的粒子；1932 年 Anderson 在宇宙线中找到了正电子。现代语言不需要海：负能解沿时间反向传播等价于正能的反粒子，能量仍取正值，$E<0$ 只是“把粒子换成反粒子”的记账方式。于是对产生有阈值：光子转化为电子—正电子对至少需要 $2mc^{2}\approx1.022\ \mathrm{MeV}$，这个能隙正是定理 1.1 的 $|E|\ge mc^{2}$ 在散射过程中的表现。

## 5. 氢原子精细结构

把电子放进库仑场 $V(r)=-Ze^{2}/(4\pi\varepsilon_{0}r)$，Dirac 方程可以精确求解。氢原子的 $v\sim Z\alpha c$，相对论效应是 $\alpha^{2}$ 阶的小量，但它把 Bohr 理论里与 $l$ 有关的简并改写成只依赖 $j$ 的分裂，量级约 $10^{-5}\ \mathrm{eV}$，恰在光谱分辨能力之内。

!!! abstract "定理 5.1（库仑场的 Dirac 能级与精细结构）"
    取 $V(r)=-\frac{Ze^{2}}{4\pi\varepsilon_{0}r}$、$\alpha=\frac{e^{2}}{4\pi\varepsilon_{0}\hbar c}$，束缚态能量只依赖 $n$ 与 $j$：

    $$E_{nj}=mc^{2}\left[1+\frac{(Z\alpha)^{2}}{\left(n-j-\frac12+\sqrt{\left(j+\frac12\right)^{2}-(Z\alpha)^{2}}\right)^{2}}\right]^{-1/2},\qquad j=\frac12,\frac32,\dots,n-\frac12 .$$

??? note "推导"
    **要证**：展开到 $(Z\alpha)^{4}$ 阶，

    $$E_{nj}\simeq mc^{2}-\frac{Ry\,Z^{2}}{n^{2}}-\frac{mc^{2}(Z\alpha)^{4}}{2n^{3}}\left[\frac{1}{j+\frac12}-\frac{3}{4n}\right],\qquad Ry=\tfrac12 mc^{2}\alpha^{2}.$$

    **已知**：定理 5.1 的精确表达式；$x=(Z\alpha)^{2}\ll1$；记 $s=j+\frac12$。

    **第一步（展开根号与分母）**：$\sqrt{s^{2}-x}=s-\frac{x}{2s}-\frac{x^{2}}{8s^{3}}+\cdots$，故

    $$D=n-s+\sqrt{s^{2}-x}=n-\frac{x}{2s}-\frac{x^{2}}{8s^{3}}+\cdots=n\Big(1-\frac{x}{2sn}\Big)+O(x^{2}).$$

    **第二步（展开 $D^{-2}$）**：由上式 $D^{-2}=n^{-2}\big(1+\frac{x}{sn}\big)+O(x^{2})$。

    **第三步（展开外层再合并）**：用 $\big(1+xD^{-2}\big)^{-1/2}=1-\frac{x}{2D^{2}}+\frac{3x^{2}}{8D^{4}}+\cdots$ 与第二步，

    $$E_{nj}=mc^{2}\left[1-\frac{x}{2n^{2}}-\frac{x^{2}}{2sn^{3}}+\frac{3x^{2}}{8n^{4}}\right]+O(x^{3}).$$

    **结论**：把 $x=(Z\alpha)^{2}$、$Ry=\frac12 mc^{2}\alpha^{2}$ 代回并整理括号，即得所要的展开式，第一项是静止能量、第二项是 Bohr 能级、第三项就是精细结构。$\square$

第三项依赖 $j$ 而不依赖 $l$：$2s_{1/2}$ 与 $2p_{1/2}$ 仍简并，$2p_{3/2}$ 被抬高 $\frac{mc^{2}(Z\alpha)^{4}}{32}\approx4.5\times10^{-5}\ \mathrm{eV}$。若改用微扰论，需要的正是三项修正：相对论动能 $-\frac{p^{4}}{8m^{3}c^{2}}$、自旋—轨道耦合 $\frac{1}{2m^{2}c^{2}}\frac{1}{r}\frac{\mathrm{d}V}{\mathrm{d}r}\boldsymbol{L}\cdot\boldsymbol{S}$（系数里已含 Thomas 进动的 $\frac12$）、以及 Darwin 项 $\frac{\hbar^{2}}{8m^{2}c^{2}}\nabla^{2}V$；三者之和与定理 5.1 的展开逐项重合，这是 Dirac 方程最漂亮的一次自洽。$2s_{1/2}$ 与 $2p_{1/2}$ 的残余分裂要由 Lamb 位移（真空极化与电子自能）解释，量级 $4\times10^{-6}\ \mathrm{eV}$，已属量子电动力学的范围。

## 6. 非相对论极限与 Pauli 方程

把 $\psi=(\varphi,\chi)$ 代回并消去小分量，就把 Dirac 方程压回二分量形式。$|\chi|$ 比 $|\varphi|$ 小 $v/c$ 量级，故消去 $\chi$ 会丢掉 $1/c^{2}$ 阶的自旋—轨道耦合，却完整保留自旋与 $g=2$。

!!! abstract "定理 6.1（Pauli 极限）"
    在定义 2.2 的标准表示下做最小耦合 $\boldsymbol{p}\to\boldsymbol{p}-q\boldsymbol{A}$、能量加 $q\Phi$，则非相对论极限下大分量满足 **Pauli 方程**

    $$\mathrm{i}\hbar\partial_{t}\varphi=\left[\frac{(\boldsymbol{p}-q\boldsymbol{A})^{2}}{2m}+q\Phi-\frac{q\hbar}{2m}\boldsymbol{\sigma}\cdot\boldsymbol{B}\right]\varphi,$$

    第三项即磁矩 $\boldsymbol{\mu}=\frac{q}{m}\boldsymbol{S}$ 与磁场的相互作用，$g=2$；电子 $q=-e$ 时 $\boldsymbol{\mu}=-\frac{e}{m}\boldsymbol{S}=-\frac{e}{2m}g\boldsymbol{S}$。

??? note "推导"
    **要证**：消去 $\chi$ 后大分量满足上式，且 $\boldsymbol{\sigma}\cdot\boldsymbol{B}$ 项系数为 $-\frac{q\hbar}{2m}$。

    **已知**：定义 2.2 的分块形式；$\sigma_{i}\sigma_{j}=\delta_{ij}I+\mathrm{i}\varepsilon_{ijk}\sigma_{k}$；$\pi_{i}=p_{i}-qA_{i}$ 满足 $[\pi_{i},\pi_{j}]=\mathrm{i}\hbar q\varepsilon_{ijk}B_{k}$；$E=mc^{2}+\varepsilon$、$\varepsilon\ll mc^{2}$。

    **第一步（写出两个耦合方程）**：把分块形式代入 $\big(E-q\Phi\big)\psi=\big(c\boldsymbol{\alpha}\cdot\boldsymbol{\pi}+\beta mc^{2}\big)\psi$，

    $$\big(E-mc^{2}-q\Phi\big)\varphi=c\boldsymbol{\sigma}\cdot\boldsymbol{\pi}\chi,\qquad \big(E+mc^{2}-q\Phi\big)\chi=c\boldsymbol{\sigma}\cdot\boldsymbol{\pi}\varphi.$$

    **第二步（解出 $\chi$）**：第二式给出 $\chi=\dfrac{c\boldsymbol{\sigma}\cdot\boldsymbol{\pi}}{E+mc^{2}-q\Phi}\varphi$；在 $1/c^{2}$ 阶把分母视为 $2mc^{2}$，得 $\chi=\dfrac{\boldsymbol{\sigma}\cdot\boldsymbol{\pi}}{2mc}\varphi$，即 $|\chi|\sim\frac{v}{c}|\varphi|$。

    **第三步（化简 $\boldsymbol{\sigma}\cdot\boldsymbol{\pi}$ 的平方）**：把 $\chi$ 代回第一式，并用 $\boldsymbol{\sigma}\cdot\boldsymbol{\pi}\boldsymbol{\sigma}\cdot\boldsymbol{\pi}=\pi^{2}-\hbar q\boldsymbol{\sigma}\cdot\boldsymbol{B}$，其中交叉项来自 $(i/2)\varepsilon_{ijk}\sigma_{k}[\pi_{i},\pi_{j}]$：

    $$\big(E-mc^{2}-q\Phi\big)\varphi=\frac{1}{2m}\Big(\pi^{2}-\hbar q\boldsymbol{\sigma}\cdot\boldsymbol{B}\Big)\varphi.$$

    **第四步（回到时间演化）**：把 $E-mc^{2}$ 换成非相对论能量算符 $\mathrm{i}\hbar\partial_{t}-mc^{2}$，整理即得 Pauli 方程。

    **结论**：$g=2$ 不是额外假设，而是一阶方程加最小耦合在 $1/c^{2}$ 阶的必然结果；$|\chi|\sim(v/c)|\varphi|$ 也解释了为何非相对论物理只看二分量波函数。$\square$

更精细的展开（Foldy–Wouthuysen 变换到 $\frac{1}{c^{2}}$ 阶）会补上 $-\frac{p^{4}}{8m^{3}c^{2}}$、自旋—轨道与 Darwin 三项，正是第 5 节微扰论的输入。若把 $g$ 测到更高精度，实验给出 $g/2=1.001\,159\,652\ldots$，比 $2$ 多出约 $1.16\times10^{-3}$ 的反常磁矩，这只能由量子电动力学的圈图修正解释；Dirac 方程给出的 $g=2$ 是这条展开的第一项。

## 例题

!!! example "例 1.1（Klein–Gordon 的能隙与负密度）"
    取 $\hbar=c=1$、$m=1$，平面波 $\varphi=A\mathrm{e}^{\mathrm{i}(3z/4-Et)}$。求：(1) 允许的 $E$；(2) 群速度与相速度；(3) 守恒密度 $j^{0}$；(4) 非相对论近似 $p^{2}/2m$ 与精确动能之差。

??? note "解答"
    **(1)** $E^{2}=p^{2}+m^{2}=\frac{9}{16}+1=\frac{25}{16}$，故 $E=\pm\frac54$，能隙为 $|E|\ge m=1$，$E=0$ 的态不存在。

    **(2)** 群速度 $v=\frac{\mathrm{d}E}{\mathrm{d}p}=\frac{p}{E}=\frac{3/4}{5/4}=\frac35=0.6c$，相速度 $\frac{E}{p}=\frac53$，两者乘积 $c^{2}$。

    **(3)** $j^{0}=\frac{E|A|^{2}}{m}=\pm\frac54|A|^{2}$：负能解的守恒密度为负，不能当概率密度。

    **(4)** 精确动能 $E-m=\frac14=0.25$，非相对论值 $\frac{p^{2}}{2m}=\frac{9}{32}\approx0.281$，相对差 $12.5\%$，量级正是 $(p/m)^{2}/2$。

!!! example "例 2.1（Dirac 矩阵的手算检验）"
    取标准表示（定义 2.2）、$\boldsymbol{p}=p\boldsymbol{e}_{z}$。求：(1) 验证 $\{\alpha_{z},\beta\}=0$ 与 $\alpha_{z}^{2}=I$；(2) $\operatorname{tr}\beta$、$\operatorname{tr}\alpha_{z}$；(3) 为什么 $2\times2$ 矩阵不够用。

??? note "解答"
    **(1)** 分块相乘得 $\alpha_{z}\beta=\begin{pmatrix}0&-\sigma_{z}\\ \sigma_{z}&0\end{pmatrix}$、$\beta\alpha_{z}=\begin{pmatrix}0&\sigma_{z}\\ -\sigma_{z}&0\end{pmatrix}$，相加为零；又 $\alpha_{z}^{2}=\operatorname{diag}(\sigma_{z}^{2},\sigma_{z}^{2})=I$。

    **(2)** $\operatorname{tr}\beta=1+1-1-1=0$，$\operatorname{tr}\alpha_{z}=0$。

    **(3)** 需要四个两两反对易的厄米矩阵；$2\times2$ 的厄米无迹矩阵只有 $\sigma_{x},\sigma_{y},\sigma_{z}$ 三个独立方向，第四个不可能与它们全部反对易，故维数至少为 $4$。

!!! example "例 5.1（氢原子 $2p$ 的精细结构分裂）"
    取 $\alpha=1/137.036$、$mc^{2}=511\ \mathrm{keV}$，用定理 5.1 的展开式求 $2p_{3/2}$ 与 $2p_{1/2}$ 的能量差及其频率，并说明 $2s_{1/2}$ 的位置。

??? note "解答"
    对 $n=2$，括号 $\frac{1}{j+1/2}-\frac{3}{4n}$ 在 $j=\frac12$ 时为 $1-\frac38=\frac58$，在 $j=\frac32$ 时为 $\frac12-\frac38=\frac18$，故

    $$\Delta E=\frac{mc^{2}\alpha^{4}}{2\cdot 2^{3}}\Big(\frac58-\frac18\Big)=\frac{mc^{2}\alpha^{4}}{32}.$$

    代入 $mc^{2}\alpha^{4}=511\times10^{3}\times(7.2974\times10^{-3})^{4}\approx1.45\times10^{-3}\ \mathrm{eV}$，得 $\Delta E\approx4.5\times10^{-5}\ \mathrm{eV}$，对应频率 $\nu=\Delta E/h\approx1.1\times10^{10}\ \mathrm{Hz}\approx11\ \mathrm{GHz}$。$2s_{1/2}$ 与 $2p_{1/2}$ 同为 $j=\frac12$，在此近似下简并，二者之间只有 Lamb 位移约 $4\times10^{-6}\ \mathrm{eV}$。

## 习题

1. 由 Dirac 方程证明 $\partial_{t}(\psi^{\dagger}\psi)+\nabla\cdot(c\psi^{\dagger}\boldsymbol{\alpha}\psi)=0$，从而 $j^{\mu}=c\bar{\psi}\gamma^{\mu}\psi$ 守恒且 $j^{0}c^{-1}=|\psi|^{2}>0$；与命题 1.1 对照。
2. 证明 $[\boldsymbol{\Sigma}\cdot\boldsymbol{p},H_{D}]=0$ 与 $(\boldsymbol{\Sigma}\cdot\boldsymbol{p})^{2}=p^{2}I$，并说明螺旋度为何能当第四个量子数。
3. 由海森堡方程求速度算符 $\boldsymbol{v}=\frac{\mathrm{i}}{\hbar}[H_{D},\boldsymbol{x}]=c\boldsymbol{\alpha}$，说明它本征值只能是 $\pm c$，并解释为何平均速度仍小于 $c$。

??? note "习题答案"
    **1.** 由 $\mathrm{i}\hbar\partial_{t}\psi=-\mathrm{i}\hbar c\boldsymbol{\alpha}\cdot\nabla\psi+\beta mc^{2}\psi$ 得 $\partial_{t}\psi=-c\boldsymbol{\alpha}\cdot\nabla\psi-\mathrm{i}\frac{mc^{2}}{\hbar}\beta\psi$；取厄米共轭得 $\partial_{t}\psi^{\dagger}=-c(\nabla\psi^{\dagger})\cdot\boldsymbol{\alpha}+\mathrm{i}\frac{mc^{2}}{\hbar}\psi^{\dagger}\beta$。两者分别右乘、左乘后相加：

    $$\partial_{t}\big(\psi^{\dagger}\psi\big)=-c\Big[(\nabla\psi^{\dagger})\cdot\boldsymbol{\alpha}\psi+\psi^{\dagger}\boldsymbol{\alpha}\cdot\nabla\psi\Big]=-c\nabla\cdot\big(\psi^{\dagger}\boldsymbol{\alpha}\psi\big),$$

    $\beta$ 项因两式符号相反、系数共轭而相消。于是 $\partial_{\mu}j^{\mu}=0$，$j^{\mu}=c\bar{\psi}\gamma^{\mu}\psi$、$\bar{\psi}=\psi^{\dagger}\gamma^{0}$，且 $j^{0}=c\psi^{\dagger}\psi$ 正定——这正是 Dirac 方程能当单粒子方程、而 KG 方程不能的原因。

    **2.** $\boldsymbol{\Sigma}$ 与 $\boldsymbol{p}$ 对易、与 $\beta$ 对易，故

    $$[\boldsymbol{\Sigma}\cdot\boldsymbol{p},H_{D}]=c\,p_{i}p_{j}[\Sigma_{i},\alpha_{j}]=2\mathrm{i}c\,\varepsilon_{ijk}p_{i}p_{j}\alpha_{k}=0,$$

    因为 $\varepsilon_{ijk}p_{i}p_{j}=0$。又 $\Sigma_{i}\Sigma_{j}=\delta_{ij}I+\mathrm{i}\varepsilon_{ijk}\Sigma_{k}$ 给出 $(\boldsymbol{\Sigma}\cdot\boldsymbol{p})^{2}=p^{2}I+\mathrm{i}\varepsilon_{ijk}p_{i}p_{j}\Sigma_{k}=p^{2}I$。于是 $h=\boldsymbol{\Sigma}\cdot\boldsymbol{p}/|\boldsymbol{p}|$ 与 $H_{D}$ 对易、$h^{2}=1$，可与 $H_{D}$ 同时对角化，给每个能级再添一个 $\pm1$ 标签，与定理 4.1 的二重简并相符。

    **3.** $[H_{D},x_{j}]=c\alpha_{i}[p_{i},x_{j}]=-\mathrm{i}\hbar c\alpha_{j}$，故 $v_{j}=\frac{\mathrm{i}}{\hbar}[H_{D},x_{j}]=c\alpha_{j}$。$\alpha_{j}^{2}=I$ 且厄米，本征值为 $\pm1$，任一瞬间的速度测量只给 $\pm c$；但 $\boldsymbol{\alpha}$ 与 $H_{D}$ 不对易，速度不是守恒量。在正能平面波上 $\langle\boldsymbol{v}\rangle=c^{2}\boldsymbol{p}/E=\boldsymbol{p}/m\gamma$，小于 $c$，因为 $c\boldsymbol{\alpha}$ 在 $h/mc^{2}$ 量级的时间尺度上高速抖动（Zitterbewegung），平均后才给出经典速度。

## 相关页面

- 前置：[形式体系与态矢量](formalism.md)——态矢量、厄米算符与时间演化，本页的方程都写在这套框架里。
- 前置：[角动量与自旋](cohen-spin.md)——Pauli 矩阵与角动量代数，第 3 节的出发点是它的结论。
- 相关：[对称性与守恒律](symmetry-conservation.md)——把 $\boldsymbol{L}+\boldsymbol{S}$ 的守恒放进连续对称性的语言。
- 相关：[定态微扰：非简并与简并](perturbation-scattering-stationary.md)——第 5 节精细结构三项修正（相对论动能、自旋—轨道、Darwin）的微扰论框架。
- 相关：[定态微扰与散射](perturbation-scattering.md)——自旋—轨道耦合按微扰论逐项计算时的框架。
- 后续：[量子物理](../quantum/index.md)——正电子、自旋与反物质的实验图像。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
