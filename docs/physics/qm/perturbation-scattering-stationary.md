# 定态微扰：非简并与简并

微扰论的想法很朴素：先把哈密顿量拆成可解的部分与一个小修正，再把能量和态按小参数展开。未微扰能级彼此分开时，微扰只让能级小幅移动、让态小幅混合；未微扰能级简并时，微扰先从简并子空间里挑出一组「正确的」零阶态，再解除简并。本页把这两种情形各讲一遍，并给出展开失效的判据。

!!! tip "前置与后续"
    前置：[形式体系与态矢量](formalism.md) 中的本征值问题、正交归一基与封闭关系；[角动量与对称性](angular-momentum.md) 中的角动量代数。

    后续：[变分法](perturbation-scattering-variational.md) 给出不依赖小参数的能级上界；[散射截面与分波分析](perturbation-scattering-cross-section.md) 把同一类矩阵元用到连续谱；[对称性与守恒律](symmetry-conservation.md) 讨论简并的来源与选择定则。

## 1. 非简并定态微扰

非简并情形是最干净的起点：$H_0$ 的未微扰能级彼此分开，微扰只会让能级小幅移动、让态小幅混合。

!!! abstract "定义 1.1（定态微扰的设置）"
    设 $H=H_0+\lambda H_1$，其中 $H_0$ 的离散谱非简并，$H_0|n\rangle=E_n^{(0)}|n\rangle$，$\lambda$ 为小参数。把微扰后的本征态与能量写成

    $$|\psi_n\rangle=|n\rangle+\lambda|n^{(1)}\rangle+\lambda^2|n^{(2)}\rangle+\cdots,\qquad E_n=E_n^{(0)}+\lambda E_n^{(1)}+\lambda^2E_n^{(2)}+\cdots,$$

    并要求中间归一化 $\langle n|n^{(k)}\rangle=0$（$k\ge1$），使修正只含「别的态」的成分。

!!! abstract "定理 1.1（非简并微扰的一阶与二阶公式）"
    在定义 1.1 的设置下，

    $$E_n^{(1)}=\langle n|H_1|n\rangle,\qquad E_n^{(2)}=\sum_{m\ne n}\frac{|\langle m|H_1|n\rangle|^2}{E_n^{(0)}-E_m^{(0)}},$$

    $$|n^{(1)}\rangle=\sum_{m\ne n}\frac{\langle m|H_1|n\rangle}{E_n^{(0)}-E_m^{(0)}}|m\rangle.$$

    因此能级的一阶移动是微扰在未微扰态上的期望值；二阶移动来自与其它态的耦合，符号由能级差决定。

??? note "推导"
    **要证**：从 $(H_0+\lambda H_1)|\psi_n\rangle=E_n|\psi_n\rangle$ 出发，逐阶解出 $E_n^{(1)}$、$E_n^{(2)}$ 与 $|n^{(1)}\rangle$。

    **已知**：$H_0|n\rangle=E_n^{(0)}|n\rangle$；$\{|n\rangle\}$ 是正交归一完备基；$\langle n|n^{(k)}\rangle=0$（$k\ge1$）；$\lambda$ 是形式小参数，比较同幂次。

    **第一步（零阶与一阶方程）**：把展开式代入本征方程，零阶给出未微扰方程。一阶项为

    $$\big(H_0-E_n^{(0)}\big)|n^{(1)}\rangle+\big(H_1-E_n^{(1)}\big)|n\rangle=0.$$

    左乘 $\langle n|$，第一项因 $\langle n|(H_0-E_n^{(0)})=0$ 而消失，得 $E_n^{(1)}=\langle n|H_1|n\rangle$。

    **第二步（一阶态的系数）**：对 $m\ne n$ 左乘 $\langle m|$，

    $$\big(E_m^{(0)}-E_n^{(0)}\big)\langle m|n^{(1)}\rangle+\langle m|H_1|n\rangle=0,$$

    故 $\langle m|n^{(1)}\rangle=\langle m|H_1|n\rangle/(E_n^{(0)}-E_m^{(0)})$；再补上 $\langle n|n^{(1)}\rangle=0$，把所有系数合起来就得到 $|n^{(1)}\rangle$ 的展开式。

    **第三步（二阶能量）**：二阶项为

    $$\big(H_0-E_n^{(0)}\big)|n^{(2)}\rangle+\big(H_1-E_n^{(1)}\big)|n^{(1)}\rangle-E_n^{(2)}|n\rangle=0.$$

    左乘 $\langle n|$，第一项消失，

    $$E_n^{(2)}=\langle n|H_1|n^{(1)}\rangle=\sum_{m\ne n}\frac{\langle n|H_1|m\rangle\langle m|H_1|n\rangle}{E_n^{(0)}-E_m^{(0)}}=\sum_{m\ne n}\frac{|\langle m|H_1|n\rangle|^2}{E_n^{(0)}-E_m^{(0)}}.$$

    **结论**：一阶能量是期望值，二阶能量是耦合模方除以能级差；一阶态由其它态的混合给出。$\square$

## 2. 展开的适用条件

公式成立的前提是 $|\lambda\langle m|H_1|n\rangle|\ll|E_n^{(0)}-E_m^{(0)}|$ 对所有强耦合的 $m$ 成立。若两个未微扰能级几乎相等，分母趋近于零，展开失效；此时必须把简并子空间单独挑出来，先对角化微扰，这就是第 3 节与第 4 节的内容。

二阶修正的符号可以直接读出来：对基态（能级最低）每个分母 $E_0^{(0)}-E_m^{(0)}$ 都是负数，故 $E_0^{(2)}\le0$，二阶修正只会把基态推低。其它能级则不一定，求和里既含向上耦合（分母为负）也含向下耦合（分母为正），两部分的符号相反。

## 3. 简并子空间与投影算子

简并子空间里的任意线性组合都可能是零阶态，微扰会从中挑出一组「正确的」零阶态并解除简并。关键不是求单个矩阵元，而是把微扰投影到简并子空间，再对角化这个有限维矩阵。

!!! abstract "定义 3.1（简并子空间与投影算子）"
    设 $H_0$ 在能量 $E_D$ 附近有一个简并或近简并子空间 $\mathcal D$，$P$ 是到 $\mathcal D$ 的投影算子，$Q=1-P$。假设 $\mathcal D$ 与外部态的能量间隔远大于微扰矩阵元，即对 $\mu\notin\mathcal D$ 有 $|E_D-E_\mu|\gg|\lambda\langle\mu|H_1|\alpha\rangle|$。

## 4. 简并子空间的有效矩阵

!!! abstract "定理 4.1（简并子空间的有效矩阵）"
    在定义 3.1 的条件下，设 $P|\psi\rangle=\sum_\alpha c_\alpha|\alpha\rangle$，则到 $O(\lambda^2)$ 为止，$\mathcal D$ 内的能级移动 $E-E_D$ 是有效矩阵 $W$ 的本征值，其矩阵元为

    $$W_{\alpha\beta}=\lambda\langle\alpha|H_1|\beta\rangle+\lambda^2\sum_{\mu\notin\mathcal D}\frac{\langle\alpha|H_1|\mu\rangle\langle\mu|H_1|\beta\rangle}{E_D-E_\mu}.$$

    先对角化 $P H_1P$ 得到一阶移动；若 $P H_1P=0$（例如对称性禁止子空间内矩阵元），则由第二项给出二阶移动并解除简并。

??? note "推导"
    **要证**：把 $\mathcal D$ 内的本征方程化为有效矩阵 $W$ 的有限维本征方程，并导出上述矩阵元。

    **已知**：$H=H_0+\lambda H_1$；$P$ 投影到 $\mathcal D$，$Q=1-P$；$\mathcal D$ 内 $H_0=E_D$；外部态 $\mu$ 满足 $E_\mu\ne E_D$。

    **第一步（分解态与方程）**：把试探态写成 $|\psi\rangle=P|\psi\rangle+Q|\psi\rangle$，其中 $P|\psi\rangle=\sum_\alpha c_\alpha|\alpha\rangle$，$Q|\psi\rangle=\sum_\mu d_\mu|\mu\rangle$。本征方程投影到 $\mathcal D$ 与外部：

    $$(E_D-E)P|\psi\rangle+\lambda P H_1P|\psi\rangle+\lambda P H_1Q|\psi\rangle=0,$$

    $$(E_\mu-E)d_\mu+\lambda\langle\mu|H_1P|\psi\rangle+\lambda\langle\mu|H_1Q|\psi\rangle=0.$$

    **第二步（消去外部态）**：在第二式中忽略 $O(\lambda^2)$ 的 $QH_1Q$ 项，并把 $E$ 近似为 $E_D$，得

    $$d_\mu=\frac{\lambda\langle\mu|H_1P|\psi\rangle}{E_D-E_\mu}+O(\lambda^2).$$

    代回第一式，

    $$\big(E_D-E\big)P|\psi\rangle+\lambda P H_1P|\psi\rangle+\lambda^2 P H_1Q\frac{1}{E_D-H_0}QH_1P|\psi\rangle=0.$$

    **第三步（写成矩阵）**：把上式移项为 $[\lambda P H_1P+\lambda^2P H_1Q(E_D-H_0)^{-1}QH_1P]P|\psi\rangle=(E-E_D)P|\psi\rangle$，在 $\mathcal D$ 的基 $\{|\alpha\rangle\}$ 下左乘 $\langle\alpha|$、右乘 $|\beta\rangle$，逐项读出 $W_{\alpha\beta}$ 的矩阵元公式；$W$ 的本征值就是能级移动。

    **结论**：简并微扰归结为有限维矩阵 $W$ 的对角化；子空间内的矩阵元给一阶分裂，子空间外的耦合给二阶分裂。$\square$

实际计算中，一阶分裂由久期方程 $\det(W^{(1)}-E^{(1)}I)=0$ 给出，其中 $W^{(1)}_{\alpha\beta}=\langle\alpha|H_1|\beta\rangle$；零级态就是 $W^{(1)}$ 的本征矢。若 $W^{(1)}=0$，才需要把二阶项也纳入有效矩阵并再次对角化。

## 例题

!!! example "例 1（四次微扰对谐振子基态的一阶修正）"
    设 $H_0=\frac{p^2}{2m}+\frac12m\omega^2x^2$，$H=H_0+\lambda x^4$（即 $H_1=x^4$）。求基态能量的一阶修正。

??? note "解答"
    由定理 1.1，$E_0^{(1)}=\langle0|x^4|0\rangle$，能量移动为 $\lambda E_0^{(1)}$。令 $x=\sqrt{\frac{\hbar}{2m\omega}}(a+a^\dagger)$，则

    $$x^4=\left(\frac{\hbar}{2m\omega}\right)^2(a+a^\dagger)^4.$$

    在 $|0\rangle$ 上只有含两个 $a$ 与两个 $a^\dagger$ 且完全收缩的项非零，收缩方式共三种，故 $\langle0|(a+a^\dagger)^4|0\rangle=3$，

    $$\lambda E_0^{(1)}=\frac{3\lambda\hbar^2}{4m^2\omega^2}.$$

    一阶能量修正只移动能级；态的一阶修正由 $|0^{(1)}\rangle$ 给出，其中会出现 $|2\rangle$、$|4\rangle$ 等分量，因此微扰后的基态不再纯是 Gaussian。

!!! example "例 2（简并子空间内无矩阵元时的二阶分裂）"
    设 $H_0=\operatorname{diag}(0,0,\Delta)$，微扰 $\lambda H_1$ 的矩阵为

    $$\lambda H_1=\lambda\begin{pmatrix}0&0&M\\0&0&M\\M&M&0\end{pmatrix}.$$

    求基态二重简并如何被解除。

??? note "解答"
    $\mathcal D=\operatorname{span}\{|1\rangle,|2\rangle\}$，$P H_1P=0$，故一阶修正为零。按定理 4.1，

    $$W=\lambda^2 P H_1Q\frac{1}{E_D-H_0}QH_1P=-\frac{\lambda^2M^2}{\Delta}\begin{pmatrix}1&1\\1&1\end{pmatrix}.$$

    本征值为 $0$ 与 $-2\lambda^2M^2/\Delta$，本征态分别为 $(|1\rangle-|2\rangle)/\sqrt2$ 与 $(|1\rangle+|2\rangle)/\sqrt2$。反对称态不与激发态耦合，能量保持 $0$；对称态被推到负能量，简并因此解除。精确解也给出一个严格为零的本征值，这是该三能级模型的特殊之处。

!!! example "例 3（二维无限深势阱第一激发态的一阶分裂）"
    粒子质量 $\mu$ 在二维无限深势阱 $0<x<a$、$0<y<a$ 中运动，未微扰能量与波函数为

    $$E_{n_xn_y}=\frac{\pi^2\hbar^2}{2\mu a^2}(n_x^2+n_y^2),\qquad \psi_{n_xn_y}(x,y)=\frac2a\sin\frac{n_x\pi x}{a}\sin\frac{n_y\pi y}{a}.$$

    加上微扰 $H'=\lambda xy$（$\lambda\ll1$）。求第一激发态（$(n_x,n_y)=(1,2)$ 与 $(2,1)$ 二重简并）的一阶能量分裂。

??? note "解答"
    未微扰能级 $E_{12}^{(0)}=E_{21}^{(0)}=\frac{5\pi^2\hbar^2}{2\mu a^2}$。在简并子空间 $\{|12\rangle,|21\rangle\}$ 内计算 $W^{(1)}$ 矩阵元。对角元

    $$W_{11}^{(1)}=W_{22}^{(1)}=\frac{4\lambda}{a^2}\int_0^a x\sin^2\frac{\pi x}{a}\,\mathrm dx\int_0^a y\sin^2\frac{2\pi y}{a}\,\mathrm dy=\frac{\lambda a^2}{4}.$$

    非对角元用到

    $$\int_0^a x\sin\frac{\pi x}{a}\sin\frac{2\pi x}{a}\,\mathrm dx=-\frac{8a^2}{9\pi^2},$$

    故

    $$W_{12}^{(1)}=W_{21}^{(1)}=\frac{4\lambda}{a^2}\left(-\frac{8a^2}{9\pi^2}\right)^2=\frac{256\lambda a^2}{81\pi^4}.$$

    久期方程

    $$\det\begin{pmatrix}\lambda a^2/4-E^{(1)}&256\lambda a^2/(81\pi^4)\\256\lambda a^2/(81\pi^4)&\lambda a^2/4-E^{(1)}\end{pmatrix}=0$$

    给出

    $$E^{(1)}_{\pm}=\frac{\lambda a^2}{4}\pm\frac{256\lambda a^2}{81\pi^4}.$$

    于是

    $$E_\pm=\frac{5\pi^2\hbar^2}{2\mu a^2}+\frac{\lambda a^2}{4}\pm\frac{256\lambda a^2}{81\pi^4},$$

    本征态为 $(\psi_{12}\pm\psi_{21})/\sqrt2$。微扰在 $(1,2)$ 与 $(2,1)$ 之间耦合，二者能量相同，一阶就解除简并；分裂量为 $2\cdot256\lambda a^2/(81\pi^4)$。

## 习题

1. 设 $H_0=\operatorname{diag}(0,\Delta)$，$V=\begin{pmatrix}0&v\\v&0\end{pmatrix}$，$\Delta>0$。求精确本征值，并用非简并微扰展开到 $v^2$ 阶，核对结果。

2. 一维谐振子 $H_0=\frac{p^2}{2m}+\frac12m\omega^2x^2$ 受 $\lambda x^3$ 微扰。判断基态的一阶修正是否为零，并说明二阶修正的符号；不必算出具体数值。

3. 设 $H_0$ 的离散谱非简并且 $H_1$ 有界。证明对全部能级求和有 $\sum_n E_n^{(2)}=0$，并解释这与「微扰不改变能级总和」的关系。

??? note "习题答案"
    **1.** 精确解为 $E_\pm=\frac{\Delta}{2}\pm\frac12\sqrt{\Delta^2+4v^2}$。把根号展开，

    $$E_-\simeq-\frac{v^2}{\Delta},\qquad E_+\simeq\Delta+\frac{v^2}{\Delta}.$$

    与定理 1.1 一致：非简并微扰的二阶修正为 $\pm v^2/\Delta$，符号由能级差决定，基态被推低。

    **2.** 一阶修正为 $E_0^{(1)}=\langle0|x^3|0\rangle$。$x^3$ 是奇函数而 $|0\rangle$ 的波函数是偶函数，被积函数为奇函数，故积分为零：一阶修正为零。二阶修正的求和里只有 $\langle1|x^3|0\rangle$ 与 $\langle3|x^3|0\rangle$ 两个矩阵元非零（算符改变宇称，中间态的宇称必须与 $|0\rangle$ 相反），两者对应的分母 $E_0^{(0)}-E_1^{(0)}$、$E_0^{(0)}-E_3^{(0)}$ 都是负数，故 $E_0^{(2)}<0$。

    **3.** 把双重和按无序对 $\{n,m\}$ 配对。同一对在 $n$ 的求和里贡献 $|\langle m|H_1|n\rangle|^2/(E_n^{(0)}-E_m^{(0)})$，在 $m$ 的求和里贡献 $|\langle n|H_1|m\rangle|^2/(E_m^{(0)}-E_n^{(0)})$；两个矩阵元互为复共轭，模方相等，而分母互为相反数，故两栏之和为零。每一对都贡献零，全部配对相加得到 $\sum_n E_n^{(2)}=0$：二阶修正只在能级之间搬移能量，不改变总和。

## 相关页面

- 概览：[定态微扰与散射](perturbation-scattering.md)——本页所属三页的总览。
- 下一个主题：[变分法](perturbation-scattering-variational.md)——不依赖小参数的能级上界。
- 连续谱：[散射截面与分波分析](perturbation-scattering-cross-section.md)——把同一类矩阵元用到散射态。
- 简并的来源：[对称性与守恒律](symmetry-conservation.md)——对称破缺与选择定则。
- 语言基础：[形式体系与态矢量](formalism.md)——本征值问题与谱分解。
- 栏目：[量子力学](index.md)——本区全部页面的阅读顺序。
