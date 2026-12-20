# 空间解析几何与向量代数

平面、直线与曲面一旦放进坐标系，就都成了方程；而「垂直、共面、相交」这些几何关系，则变成某个乘积是否为零。向量正是把长度与方向写成代数对象的那套语言。本页先建立数量积、向量积与混合积，用它们写出平面与直线的方程并判定位置关系，再用截痕法认出常见二次曲面，最后用坐标变换把一般二次方程化到标准形。

!!! tip "前置与后续"
    前置：平面向量与坐标法、立体几何中的长度与体积，以及[线性代数](../linear-algebra/index.md)里的向量空间与内积。后续：[多元函数微分学](multivariable-differential.md)里的梯度、切平面与法向量，直接以本页的平面方程和数量积为工具；数量积的一般理论见[内积空间与谱定理](../linear-algebra/axler-inner-product.md)；本区目录是[微积分](index.md)。

## 1. 向量及其线性运算

几何里的向量只承诺两件事：长度与方向。取定右手系 $Oxyz$ 与单位基 $\boldsymbol{i},\boldsymbol{j},\boldsymbol{k}$ 之后，这两件事就变成三个数，几何命题也随之一一化为代数运算。

!!! abstract "定义 1.1（向量的坐标、模与方向余弦）"
    设 $\boldsymbol{a}=a_x\boldsymbol{i}+a_y\boldsymbol{j}+a_z\boldsymbol{k}$，记 $\boldsymbol{a}=(a_x,a_y,a_z)$，则

    $$\|\boldsymbol{a}\|=\sqrt{a_x^2+a_y^2+a_z^2},\qquad \boldsymbol{a}^0=\frac{\boldsymbol{a}}{\|\boldsymbol{a}\|}\quad(\boldsymbol{a}\ne\boldsymbol{0});$$

    $\boldsymbol{a}$ 与三条坐标轴正向的夹角 $\alpha,\beta,\gamma$ 的余弦称为**方向余弦**（direction cosines）：

    $$\cos\alpha=\frac{a_x}{\|\boldsymbol{a}\|},\qquad \cos\beta=\frac{a_y}{\|\boldsymbol{a}\|},\qquad \cos\gamma=\frac{a_z}{\|\boldsymbol{a}\|},$$

    它们满足 $\cos^2\alpha+\cos^2\beta+\cos^2\gamma=1$，即方向余弦落在单位球面上。

线性运算按分量进行：$\lambda\boldsymbol{a}+\mu\boldsymbol{b}=(\lambda a_x+\mu b_x,\ \lambda a_y+\mu b_y,\ \lambda a_z+\mu b_z)$；$\boldsymbol{a}$ 与 $\boldsymbol{b}$ 共线当且仅当存在 $\lambda$ 使 $\boldsymbol{b}=\lambda\boldsymbol{a}$。若 $M_1,M_2$ 的位置向量为 $\boldsymbol{r}_1,\boldsymbol{r}_2$，按定比 $\lambda\ne-1$ 分割 $\overrightarrow{M_1M_2}$ 的分点满足

$$\boldsymbol{r}=\frac{\boldsymbol{r}_1+\lambda\boldsymbol{r}_2}{1+\lambda},$$

取 $\lambda=1$ 得中点公式 $(\boldsymbol{r}_1+\boldsymbol{r}_2)/2$，取 $\lambda=0$ 得 $M_1$ 自身。

## 2. 数量积与向量积

两个向量的乘积有两种，区别在于留下什么：一种留下一个数，记录长度与夹角；一种留下一个向量，指向与两者都垂直的方向。前者用来判垂直、算投影，后者用来判共线、算面积，还顺手给出平面的法向量。

!!! abstract "定义 2.1（数量积）"
    设 $\boldsymbol{a},\boldsymbol{b}$ 的夹角为 $\theta\in[0,\pi]$，称

    $$\boldsymbol{a}\cdot\boldsymbol{b}=\|\boldsymbol{a}\|\|\boldsymbol{b}\|\cos\theta$$

    为**数量积**（dot product）。它满足交换律、分配律与 $\boldsymbol{a}\cdot\boldsymbol{a}=\|\boldsymbol{a}\|^2$；$\boldsymbol{a}\cdot\boldsymbol{b}=0$ 当且仅当两者垂直（约定零向量与任何向量垂直），其符号由 $\theta$ 是否为钝角决定。

坐标一旦取定，就不必再找夹角：

??? note "推导"
    **要证**：$\boldsymbol{a}\cdot\boldsymbol{b}=a_xb_x+a_yb_y+a_zb_z$。

    **已知**：$\boldsymbol{i},\boldsymbol{j},\boldsymbol{k}$ 是两两垂直的单位向量，故 $\boldsymbol{i}\cdot\boldsymbol{i}=\boldsymbol{j}\cdot\boldsymbol{j}=\boldsymbol{k}\cdot\boldsymbol{k}=1$，而 $\boldsymbol{i}\cdot\boldsymbol{j}=\boldsymbol{j}\cdot\boldsymbol{k}=\boldsymbol{k}\cdot\boldsymbol{i}=0$；数量积满足分配律与数乘结合律。

    **第一步（按基展开）**：把两个向量都写成基的组合再相乘，共得九项，

    $$\boldsymbol{a}\cdot\boldsymbol{b}=\sum_{i=1}^{3}\sum_{j=1}^{3}a_ib_j\,(\boldsymbol{e}_i\cdot\boldsymbol{e}_j),$$

    其中 $(\boldsymbol{e}_1,\boldsymbol{e}_2,\boldsymbol{e}_3)=(\boldsymbol{i},\boldsymbol{j},\boldsymbol{k})$，$(a_1,a_2,a_3)=(a_x,a_y,a_z)$。

    **第二步（用正交性删去混合项）**：$i\ne j$ 时 $\boldsymbol{e}_i\cdot\boldsymbol{e}_j=0$，只剩 $i=j$ 的三项且系数为 $1$，于是 $\boldsymbol{a}\cdot\boldsymbol{b}=a_xb_x+a_yb_y+a_zb_z$。

    **结论**：数量积是分量的双线性配对，几何定义与坐标公式给出同一个数。$\square$

!!! abstract "定理 2.1（夹角、投影与 Cauchy–Schwarz 不等式）"
    对非零向量有 $\cos\theta=\dfrac{\boldsymbol{a}\cdot\boldsymbol{b}}{\|\boldsymbol{a}\|\|\boldsymbol{b}\|}$，$\boldsymbol{a}$ 在 $\boldsymbol{b}$ 上的投影为 $\mathrm{Prj}_{\boldsymbol{b}}\boldsymbol{a}=\boldsymbol{a}\cdot\boldsymbol{b}^0=\dfrac{\boldsymbol{a}\cdot\boldsymbol{b}}{\|\boldsymbol{b}\|}$；并且 $|\boldsymbol{a}\cdot\boldsymbol{b}|\le\|\boldsymbol{a}\|\|\boldsymbol{b}\|$，等号成立当且仅当两者共线。

两个向量还可以乘出一个垂直方向，这正是「过一点作平面的法线」所需要的。

!!! abstract "定义 2.2（向量积）"
    称

    $$\boldsymbol{a}\times\boldsymbol{b}=\begin{vmatrix}\boldsymbol{i}&\boldsymbol{j}&\boldsymbol{k}\\ a_x&a_y&a_z\\ b_x&b_y&b_z\end{vmatrix}$$

    为**向量积**（cross product），其方向由右手法则从 $\boldsymbol{a}$ 转向 $\boldsymbol{b}$ 确定。

!!! abstract "定理 2.2（向量积的模是平行四边形面积）"
    $\|\boldsymbol{a}\times\boldsymbol{b}\|=\|\boldsymbol{a}\|\|\boldsymbol{b}\|\sin\theta$ 等于以 $\boldsymbol{a},\boldsymbol{b}$ 为邻边的平行四边形面积，故三角形面积为它的一半；$\boldsymbol{a}\times\boldsymbol{b}=\boldsymbol{0}$ 当且仅当两者共线。又 $\boldsymbol{b}\times\boldsymbol{a}=-\boldsymbol{a}\times\boldsymbol{b}$，顺序不可交换。

## 3. 混合积与共面判定

三个向量乘两次得到一个数，它同时编码底面积与高，也就是体积。体积为零就是共面，于是「三点共面」「四点共面」「两直线异面」这些判定被统一成一次行列式计算。

!!! abstract "定义 3.1（混合积）"
    称

    $$[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=(\boldsymbol{a}\times\boldsymbol{b})\cdot\boldsymbol{c}=\begin{vmatrix}a_x&a_y&a_z\\ b_x&b_y&b_z\\ c_x&c_y&c_z\end{vmatrix}$$

    为三向量的**混合积**（triple product）。

!!! abstract "定理 3.1（混合积是平行六面体的有向体积）"
    三向量不共面时，$|[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]|$ 等于以它们为棱的平行六面体体积，符号由 $(\boldsymbol{a},\boldsymbol{b},\boldsymbol{c})$ 是否构成右手系决定；$[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=0$ 当且仅当三向量共面。

??? note "推导"
    **要证**：$V=|[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]|$，且混合积为零与共面等价。

    **已知**：以 $\boldsymbol{a},\boldsymbol{b}$ 为邻边的平行四边形面积 $S=\|\boldsymbol{a}\|\|\boldsymbol{b}\|\sin\theta=\|\boldsymbol{a}\times\boldsymbol{b}\|$；$\boldsymbol{n}=\boldsymbol{a}\times\boldsymbol{b}$ 垂直于该底面。

    **第一步（取底面）**：以 $\boldsymbol{a},\boldsymbol{b}$ 张成的平行四边形为底面，则 $S=\|\boldsymbol{n}\|$。

    **第二步（高与体积）**：设 $\boldsymbol{c}$ 与 $\boldsymbol{n}$ 的夹角为 $\varphi$，高为 $h=\|\boldsymbol{c}\||\cos\varphi|$，于是

    $$V=S\cdot h=\|\boldsymbol{a}\times\boldsymbol{b}\|\|\boldsymbol{c}\||\cos\varphi|=|(\boldsymbol{a}\times\boldsymbol{b})\cdot\boldsymbol{c}| .$$

    **第三步（符号与退化）**：$(\boldsymbol{a},\boldsymbol{b},\boldsymbol{c})$ 为右手系时 $\varphi$ 为锐角、体积取正，左手系取负；$h=0$ 表明 $\boldsymbol{c}$ 落在 $\boldsymbol{a},\boldsymbol{b}$ 张成的平面内，而 $\boldsymbol{a},\boldsymbol{b}$ 共线时底面本身退化。

    **结论**：混合积是有向体积，行列式交换两行变号正好对应手性反转。$\square$

行列式的性质直接给出轮换不变：$[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=[\boldsymbol{b}\ \boldsymbol{c}\ \boldsymbol{a}]=[\boldsymbol{c}\ \boldsymbol{a}\ \boldsymbol{b}]$。以 $\overrightarrow{M_1M_2},\overrightarrow{M_1M_3},\overrightarrow{M_1M_4}$ 为棱的四面体体积则是相应的 $1/6$。

## 4. 平面与直线的方程

平面由「一点 + 一个法向量」确定，直线由「一点 + 一个方向向量」确定。写成方程用的仍是数量积（法向量与面上向量的点积为零）与向量积（两平面法向量的叉积给出交线方向）。

!!! abstract "定理 4.1（平面的点法式与一般式）"
    过点 $M_0(x_0,y_0,z_0)$、以 $\boldsymbol{n}=(A,B,C)\ne\boldsymbol{0}$ 为法向量的平面由 $\boldsymbol{n}\cdot\overrightarrow{M_0M}=0$ 给出：

    $$A(x-x_0)+B(y-y_0)+C(z-z_0)=0,$$

    展开即**一般式** $Ax+By+Cz+D=0$，其中 $x,y,z$ 的系数就是法向量的分量。

!!! abstract "定理 4.2（直线的对称式、参数式与一般式）"
    过点 $M_0(x_0,y_0,z_0)$、以 $\boldsymbol{s}=(m,n,p)\ne\boldsymbol{0}$ 为方向向量的直线可写成**对称式**

    $$\frac{x-x_0}{m}=\frac{y-y_0}{n}=\frac{z-z_0}{p}$$

    与**参数式** $x=x_0+mt,\ y=y_0+nt,\ z=z_0+pt$；某个分母为零时对应分子也必须为零，该式按两个独立的比例等式理解。若直线写成两平面的交线，则其方向向量为 $\boldsymbol{s}=\boldsymbol{n}_1\times\boldsymbol{n}_2$。

位置关系全由 $\boldsymbol{n}$ 与 $\boldsymbol{s}$ 的点积、叉积读出：两平面平行当且仅当 $\boldsymbol{n}_1\times\boldsymbol{n}_2=\boldsymbol{0}$（再比较 $D$ 分辨重合），垂直当且仅当 $\boldsymbol{n}_1\cdot\boldsymbol{n}_2=0$，夹角满足 $\cos\theta=\dfrac{|\boldsymbol{n}_1\cdot\boldsymbol{n}_2|}{\|\boldsymbol{n}_1\|\|\boldsymbol{n}_2\|}$；直线与平面平行或落在面上当且仅当 $\boldsymbol{s}\cdot\boldsymbol{n}=0$，此时把线上一点代入平面方程即可区分两种情形，夹角满足 $\sin\varphi=\dfrac{|\boldsymbol{s}\cdot\boldsymbol{n}|}{\|\boldsymbol{s}\|\|\boldsymbol{n}\|}$；两直线共面当且仅当 $[\boldsymbol{s}_1\ \boldsymbol{s}_2\ \overrightarrow{M_1M_2}]=0$，否则它们异面。

!!! abstract "定理 4.3（点到平面的距离）"
    点 $P_0(x_0,y_0,z_0)$ 到平面 $Ax+By+Cz+D=0$ 的距离为

    $$d=\frac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}} .$$

??? note "证明"
    **要证**：$d$ 等于上式。

    **已知**：$\boldsymbol{n}=(A,B,C)\ne\boldsymbol{0}$ 是平面法向量；平面上任取一点 $P_1(x_1,y_1,z_1)$，它满足 $Ax_1+By_1+Cz_1=-D$；点到平面的距离等于 $\overrightarrow{P_1P_0}$ 在 $\boldsymbol{n}$ 上投影的长度。

    **第一步（用投影表示距离）**：垂线段与 $\boldsymbol{n}$ 平行，故

    $$d=\left|\overrightarrow{P_1P_0}\cdot\boldsymbol{n}^0\right|=\frac{|\overrightarrow{P_1P_0}\cdot\boldsymbol{n}|}{\|\boldsymbol{n}\|}.$$

    **第二步（代入坐标）**：$\overrightarrow{P_1P_0}=(x_0-x_1,\ y_0-y_1,\ z_0-z_1)$，由 $Ax_1+By_1+Cz_1=-D$ 得

    $$\overrightarrow{P_1P_0}\cdot\boldsymbol{n}=Ax_0+By_0+Cz_0+D,$$

    而 $\|\boldsymbol{n}\|=\sqrt{A^2+B^2+C^2}$。

    **结论**：结果只含 $P_0$ 的坐标与平面方程的系数，与 $P_1$ 的取法无关。$\square$

同类公式都能由几何意义直接写出：点 $P_0$ 到过 $M_1$、以 $\boldsymbol{s}$ 为方向的直线的距离是平行四边形的高 $d=\dfrac{\|\overrightarrow{M_1P_0}\times\boldsymbol{s}\|}{\|\boldsymbol{s}\|}$；异面直线 $M_1+\mathbb{R}\boldsymbol{s}_1$ 与 $M_2+\mathbb{R}\boldsymbol{s}_2$ 的距离为 $d=\dfrac{|[\overrightarrow{M_1M_2}\ \boldsymbol{s}_1\ \boldsymbol{s}_2]|}{\|\boldsymbol{s}_1\times\boldsymbol{s}_2\|}$。

## 5. 二次曲面、柱面与锥面

三元二次方程的图形只有少数几种。认出它们的办法是**截痕法**：用平行于坐标面的平面去截，看截线是椭圆、双曲线还是抛物线；标准方程不过是这些截痕规律的汇总。

!!! abstract "定义 5.1（二次曲面的标准方程）"
    设 $a,b,c>0$，$p,q>0$，常见标准形为

    - 椭球面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$；
    - 单叶双曲面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}-\dfrac{z^2}{c^2}=1$，双叶双曲面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}-\dfrac{z^2}{c^2}=-1$；
    - 二次锥面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}-\dfrac{z^2}{c^2}=0$；
    - 椭圆抛物面 $z=\dfrac{x^2}{2p}+\dfrac{y^2}{2q}$，双曲抛物面（马鞍面）$z=\dfrac{x^2}{2p}-\dfrac{y^2}{2q}$。

截痕法的用法：椭球面被 $z=z_0$（$|z_0|<c$）截得椭圆，$z_0=\pm c$ 时退化为一个点；单叶双曲面被任意 $z=z_0$ 截得椭圆，$z=0$ 处的喉圆最小；双叶双曲面只在 $|z_0|\ge c$ 才有截线；双曲抛物面被 $z=z_0\ne0$ 截得双曲线、被 $z=0$ 截得两条相交直线，被 $x=x_0$ 截得开口向下的抛物线。截线类型定了，曲面也就认出来了。

方程缺少某个变量时，曲面沿该变量的方向平移不变，这就是柱面：不含 $z$ 的方程 $F(x,y)=0$ 表示母线平行于 $z$ 轴、准线为 $xOy$ 面内曲线 $F(x,y)=0$ 的柱面，例如椭圆柱面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ 与抛物柱面 $y^2=2px$。若方程对 $(x,y,z)$ 是齐次的（各项次数相同），则图形沿过原点的每条直线伸缩不变，是以原点为顶点的锥面。

旋转曲面由一条曲线绕坐标轴转出，方程只需把「到轴的距离」代回母线方程。

!!! abstract "定理 5.1（旋转曲面的方程）"
    把 $yOz$ 面内的曲线 $f(y,z)=0$ 绕 $z$ 轴旋转一周，所得曲面为

    $$f\Big(\pm\sqrt{x^2+y^2},\ z\Big)=0 .$$

??? note "推导"
    **要证**：旋转面上每个点都满足 $f(\pm\sqrt{x^2+y^2},z)=0$，且满足该式的点都在旋转面上。

    **已知**：旋转不改变点到旋转轴的距离 $\rho=\sqrt{x^2+y^2}$ 与高度 $z$；母线是 $yOz$ 面内的曲线 $f(y,z)=0$。

    **第一步（母线上的点）**：母线上任一点形如 $(0,y_0,z_0)$，满足 $f(y_0,z_0)=0$，它到 $z$ 轴的距离是 $|y_0|$。

    **第二步（转到一般位置）**：该点绕 $z$ 轴旋转后落到 $(\pm\sqrt{x^2+y^2},\,z_0)$ 处，且 $\sqrt{x^2+y^2}=|y_0|$，故 $f(\pm\sqrt{x^2+y^2},\,z_0)=f(\pm|y_0|,\,z_0)=0$。

    **第三步（反过来）**：若点 $(\rho,z_0)$ 满足方程，则 $(0,\pm\rho,z_0)$ 落在母线上，把它绕 $z$ 轴转回原处即得该点。

    **结论**：绕 $z$ 轴旋转就是把母线方程中的 $y$ 换成 $\pm\sqrt{x^2+y^2}$，绕 $x$ 轴、$y$ 轴同理。$\square$

## 6. 坐标变换

同一张曲面在不同坐标系里的方程可以差得很远：一个椭球可能被写成带 $xy$ 交叉项的一般二次方程。化简就是换一套刻度，让二次项只剩平方项、一次项消失。

!!! abstract "定义 6.1（平移与旋转）"
    新原点 $O'(x_0,y_0,z_0)$ 在旧系中时，**平移**为 $x=x'+x_0,\ y=y'+y_0,\ z=z'+z_0$；坐标轴只转不动的**旋转**写成 $\boldsymbol{r}=R\boldsymbol{r}'$，其中 $R$ 满足 $R^{\mathsf{T}}R=I$。$\det R=1$ 时右手系仍是右手系，$\det R=-1$ 则把右手系翻成左手系（含镜面反射）。

!!! abstract "定理 6.1（正交变换保持数量积与体积）"
    设 $\boldsymbol{a}=R\boldsymbol{a}'$、$\boldsymbol{b}=R\boldsymbol{b}'$、$\boldsymbol{c}=R\boldsymbol{c}'$ 且 $R$ 正交，则 $\boldsymbol{a}\cdot\boldsymbol{b}=\boldsymbol{a}'\cdot\boldsymbol{b}'$，从而长度与夹角都不变；又 $[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=\det R\,[\boldsymbol{a}'\ \boldsymbol{b}'\ \boldsymbol{c}']$，故 $\det R=1$ 时体积不变，$\det R=-1$ 时体积变号。

??? note "证明"
    **要证**：数量积与长度在正交变换下不变，混合积只差因子 $\det R$。

    **已知**：$R^{\mathsf{T}}R=I$；$\boldsymbol{a}=R\boldsymbol{a}'$ 等；混合积等于以三向量为行的行列式。

    **第一步（数量积不变）**：

    $$\boldsymbol{a}\cdot\boldsymbol{b}=(R\boldsymbol{a}')^{\mathsf{T}}(R\boldsymbol{b}')=\boldsymbol{a}'^{\mathsf{T}}R^{\mathsf{T}}R\boldsymbol{b}'=\boldsymbol{a}'^{\mathsf{T}}\boldsymbol{b}'=\boldsymbol{a}'\cdot\boldsymbol{b}',$$

    取 $\boldsymbol{b}=\boldsymbol{a}$ 立即得 $\|\boldsymbol{a}\|=\|\boldsymbol{a}'\|$；夹角只由数量积与两个模决定，故也不变。

    **第二步（体积）**：混合积是行列式，而 $\det(RA)=\det R\det A$，其中 $A$ 以 $\boldsymbol{a}',\boldsymbol{b}',\boldsymbol{c}'$ 为行；于是 $[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=\det R\,[\boldsymbol{a}'\ \boldsymbol{b}'\ \boldsymbol{c}']$。

    **结论**：旋转与反射都保距离与夹角，只有反射改手性并让体积变号。$\square$

一般二次方程可写成 $\boldsymbol{x}^{\mathsf{T}}A\boldsymbol{x}+2\boldsymbol{b}^{\mathsf{T}}\boldsymbol{x}+c=0$，其中 $A$ 是对称矩阵。由正交对角化（见[内积空间与谱定理](../linear-algebra/axler-inner-product.md)）取旋转 $R$ 使 $R^{\mathsf{T}}AR=\mathrm{diag}(\lambda_1,\lambda_2,\lambda_3)$，交叉项随之消失；再用平移把一次项并进平方，便得到第 5 节的标准形。三个特征值的符号与零的个数决定曲面类型：同号且常数项反号是椭球面，两正一负是双曲面族，出现零特征值则只能是抛物面或柱面。

## 例题

!!! example "例 7.1（过三点的平面与距离）"
    求过 $A(1,0,0)$、$B(0,2,0)$、$C(0,0,3)$ 的平面方程，并求原点到它的距离。

??? note "解答"
    $\overrightarrow{AB}=(-1,2,0)$ 与 $\overrightarrow{AC}=(-1,0,3)$ 都在平面内，故法向量可取

    $$\boldsymbol{n}=\overrightarrow{AB}\times\overrightarrow{AC}=(6,\ 3,\ 2).$$

    由点法式 $6(x-1)+3y+2z=0$ 得一般式 $6x+3y+2z-6=0$；原点到它的距离为

    $$d=\frac{|6\cdot0+3\cdot0+2\cdot0-6|}{\sqrt{36+9+4}}=\frac{6}{7}.$$

    三个截距 $1,2,3$ 与截距式 $\dfrac{x}{1}+\dfrac{y}{2}+\dfrac{z}{3}=1$ 相符，可以核对。$\square$

!!! example "例 7.2（混合积：四点是否共面）"
    判断 $P_0(1,0,0)$、$P_1(0,1,0)$、$P_2(0,0,1)$、$P_3(1,1,1)$ 是否共面；若不共面，求四面体 $P_0P_1P_2P_3$ 的体积。

??? note "解答"
    以 $P_0$ 为起点作混合积：

    $$[\overrightarrow{P_0P_1}\ \overrightarrow{P_0P_2}\ \overrightarrow{P_0P_3}]=\begin{vmatrix}-1&1&0\\ -1&0&1\\ 0&1&1\end{vmatrix}=(-1)\cdot(-1)-1\cdot(-1)+0=2\ne0,$$

    故四点不共面。四面体体积是平行六面体体积的 $1/6$，即 $V=\dfrac{1}{6}|2|=\dfrac{1}{3}$。$\square$

!!! example "例 7.3（配方认出二次曲面）"
    说明 $x^2+2y^2-z^2-4x+4=0$ 表示什么曲面。

??? note "解答"
    对 $x$ 配方：$x^2-4x+4=(x-2)^2$，方程化为

    $$(x-2)^2+2y^2-z^2=0 .$$

    令 $X=x-2$（沿 $x$ 轴平移），得 $X^2+2y^2=z^2$，这是以 $(2,0,0)$ 为顶点、轴平行于 $x$ 轴的**二次锥面**。核验截痕：$X=0$ 时 $z=\pm\sqrt{2}\,y$ 是两条直线，$z=z_0\ne0$ 时 $X^2+2y^2=z_0^2$ 是椭圆，正是锥面的截线规律。$\square$

## 习题

1. 设 $\boldsymbol{a}=(1,-1,2)$、$\boldsymbol{b}=(2,1,-1)$，求 $\boldsymbol{a}\times\boldsymbol{b}$、$\cos\theta$ 与以它们为邻边的平行四边形面积。
2. 求过点 $M_0(1,2,3)$ 且垂直于平面 $x-2y+2z=1$ 的直线方程，并求该直线与平面的交点。
3. 用截痕法判断 $z=x^2-2y^2$ 是什么曲面，并写出它与 $z=1$、$x=1$ 的截线。

??? note "习题答案"
    **1.** $\boldsymbol{a}\times\boldsymbol{b}=(-1,\ 5,\ 3)$，$\|\boldsymbol{a}\times\boldsymbol{b}\|=\sqrt{1+25+9}=\sqrt{35}$；$\boldsymbol{a}\cdot\boldsymbol{b}=2-1-2=-1$，$\|\boldsymbol{a}\|=\|\boldsymbol{b}\|=\sqrt{6}$，故 $\cos\theta=-\dfrac{1}{6}$，面积为 $\sqrt{35}$。

    **2.** 方向向量取平面法向量 $\boldsymbol{n}=(1,-2,2)$，直线为 $\dfrac{x-1}{1}=\dfrac{y-2}{-2}=\dfrac{z-3}{2}$，参数式 $(1+t,\ 2-2t,\ 3+2t)$；代入平面方程得 $(1+t)-2(2-2t)+2(3+2t)=3+9t=1$，即 $t=-\dfrac{2}{9}$，交点为 $\left(\dfrac{7}{9},\dfrac{22}{9},\dfrac{23}{9}\right)$。

    **3.** $z=x^2-2y^2$ 是双曲抛物面（马鞍面）：$z=1$ 时截线为双曲线 $x^2-2y^2=1$，$x=1$ 时截线为抛物线 $z=1-2y^2$，开口向下。

## 相关页面

- Bézier 曲线与 Bernstein 曲面见 [Bernstein 多项式与 Bézier 曲线](bernstein-bezier.md)。
- [微积分](index.md)：本区目录与各页的阅读顺序。
- [多元函数微分学](multivariable-differential.md)：梯度是数量积的升级，切平面就是本页的平面方程。
- [线性代数](../linear-algebra/index.md)：向量空间、基与坐标的一般定义在这里给出，本页只是三维的特例。
- [内积空间与谱定理](../linear-algebra/axler-inner-product.md)：正交变换与对称矩阵对角化，是第 6 节化简二次曲面的依据。
