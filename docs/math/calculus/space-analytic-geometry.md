# 空间解析几何与向量代数

在右手系 $Oxyz$ 中，向量把长度与方向编码为三个分量，垂直、共面与相交则化为数量积与行列式是否为零。本页先用向量运算建立平面与直线的方程并判定位置关系，再用截痕法识别二次曲面，最后用坐标变换把一般二次方程化到标准形。

!!! tip "前置与后续"
    前置：平面向量与坐标法、立体几何中的长度与体积，以及[线性代数](../linear-algebra/index.md)中的向量空间与内积。后续：[多元函数微分学](multivariable-differential.md)用本页的平面方程与数量积定义梯度、切平面和法向量；[内积空间与谱定理](../linear-algebra/axler-inner-product.md)给出第 6 节正交对角化的一般理论。本区目录见[微积分](index.md)。

## 1. 向量及其线性运算

取定右手系 $Oxyz$ 与单位基 $\boldsymbol{i},\boldsymbol{j},\boldsymbol{k}$ 后，向量的长度与方向就由三个分量确定，几何关系也随之时化为分量运算。

!!! abstract "定义 1.1（向量的坐标、模与方向余弦）"
    设 $\boldsymbol{a}=a_x\boldsymbol{i}+a_y\boldsymbol{j}+a_z\boldsymbol{k}$，记 $\boldsymbol{a}=(a_x,a_y,a_z)$，则

    $$\|\boldsymbol{a}\|=\sqrt{a_x^2+a_y^2+a_z^2},\qquad \boldsymbol{a}^0=\frac{\boldsymbol{a}}{\|\boldsymbol{a}\|}\quad(\boldsymbol{a}\ne\boldsymbol{0}).$$

    若 $\boldsymbol{a}$ 与三条坐标轴正向的夹角为 $\alpha,\beta,\gamma$，则方向余弦为 $\cos\alpha=a_x/\|\boldsymbol{a}\|$、$\cos\beta=a_y/\|\boldsymbol{a}\|$、$\cos\gamma=a_z/\|\boldsymbol{a}\|$，且 $\cos^2\alpha+\cos^2\beta+\cos^2\gamma=1$。

线性运算按分量进行：$\lambda\boldsymbol{a}+\mu\boldsymbol{b}=(\lambda a_x+\mu b_x,\ \lambda a_y+\mu b_y,\ \lambda a_z+\mu b_z)$。两向量 $\boldsymbol{a},\boldsymbol{b}$ 共线当且仅当存在 $\lambda$ 使 $\boldsymbol{b}=\lambda\boldsymbol{a}$；以位置向量 $\boldsymbol{r}_1,\boldsymbol{r}_2$ 表示的点 $M_1,M_2$ 按定比 $\lambda\ne-1$ 分割的分点满足 $\boldsymbol{r}=(\boldsymbol{r}_1+\lambda\boldsymbol{r}_2)/(1+\lambda)$，取 $\lambda=1$ 即得中点。

## 2. 数量积与向量积

两个向量的乘积留下一个数或一个向量：数量积记录长度与夹角，用来判垂直、算投影；向量积给出一个同时垂直于两者的方向，用来判共线、算面积。

!!! abstract "定义 2.1（数量积）"
    设 $\boldsymbol{a},\boldsymbol{b}$ 的夹角为 $\theta\in[0,\pi]$，称

    $$\boldsymbol{a}\cdot\boldsymbol{b}=\|\boldsymbol{a}\|\|\boldsymbol{b}\|\cos\theta$$

    为**数量积**（dot product）。它满足交换律与分配律，且 $\boldsymbol{a}\cdot\boldsymbol{a}=\|\boldsymbol{a}\|^2$、$\boldsymbol{a}\cdot\boldsymbol{b}=0$ 当且仅当两者垂直（约定零向量与任何向量垂直）。

!!! abstract "定理 2.1（数量积的坐标公式与夹角）"
    设 $\boldsymbol{a}=(a_x,a_y,a_z)$、$\boldsymbol{b}=(b_x,b_y,b_z)$，则

    $$\boldsymbol{a}\cdot\boldsymbol{b}=a_xb_x+a_yb_y+a_zb_z,\qquad \cos\theta=\frac{\boldsymbol{a}\cdot\boldsymbol{b}}{\|\boldsymbol{a}\|\|\boldsymbol{b}\|}\quad(\boldsymbol{a},\boldsymbol{b}\ne\boldsymbol{0}).$$

??? note "推导"
    **要证**：数量积的坐标公式与夹角公式。

    **已知**：定义 2.1 给出数量积的几何定义与交换律、分配律；$\boldsymbol{i},\boldsymbol{j},\boldsymbol{k}$ 是两两垂直的单位向量，故 $\boldsymbol{i}\cdot\boldsymbol{i}=\boldsymbol{j}\cdot\boldsymbol{j}=\boldsymbol{k}\cdot\boldsymbol{k}=1$，而 $\boldsymbol{i}\cdot\boldsymbol{j}=\boldsymbol{j}\cdot\boldsymbol{k}=\boldsymbol{k}\cdot\boldsymbol{i}=0$。

    **第一步（按基展开）**：设 $(\boldsymbol{e}_1,\boldsymbol{e}_2,\boldsymbol{e}_3)=(\boldsymbol{i},\boldsymbol{j},\boldsymbol{k})$、$(a_1,a_2,a_3)=(a_x,a_y,a_z)$，则

    $$\boldsymbol{a}\cdot\boldsymbol{b}=\sum_{i=1}^{3}\sum_{j=1}^{3}a_ib_j(\boldsymbol{e}_i\cdot\boldsymbol{e}_j).$$

    **第二步（用正交性消去交叉项）**：$i\ne j$ 时 $\boldsymbol{e}_i\cdot\boldsymbol{e}_j=0$，只剩 $i=j$ 的三项且系数为 $1$，得 $\boldsymbol{a}\cdot\boldsymbol{b}=a_xb_x+a_yb_y+a_zb_z$。

    **第三步（夹角公式）**：由几何定义解出 $\cos\theta=(\boldsymbol{a}\cdot\boldsymbol{b})/(\|\boldsymbol{a}\|\|\boldsymbol{b}\|)$，再用第二步的坐标公式即得。

    **结论**：几何定义与坐标公式给出同一个数，夹角公式随之得到。 $\square$

!!! abstract "定义 2.2（向量积）"
    设 $\boldsymbol{a}=(a_x,a_y,a_z)$、$\boldsymbol{b}=(b_x,b_y,b_z)$，称

    $$\boldsymbol{a}\times\boldsymbol{b}=\begin{vmatrix}\boldsymbol{i}&\boldsymbol{j}&\boldsymbol{k}\\ a_x&a_y&a_z\\ b_x&b_y&b_z\end{vmatrix}$$

    为**向量积**（cross product），其方向由右手法则从 $\boldsymbol{a}$ 转向 $\boldsymbol{b}$ 确定。

!!! abstract "定理 2.2（向量积的几何意义）"
    $\|\boldsymbol{a}\times\boldsymbol{b}\|=\|\boldsymbol{a}\|\|\boldsymbol{b}\|\sin\theta$ 等于以 $\boldsymbol{a},\boldsymbol{b}$ 为邻边的平行四边形面积；$\boldsymbol{a}\times\boldsymbol{b}=\boldsymbol{0}$ 当且仅当两者共线，且 $\boldsymbol{b}\times\boldsymbol{a}=-\boldsymbol{a}\times\boldsymbol{b}$。

??? note "推导"
    **要证**：向量积的模等于平行四边形面积，且它为零当且仅当两向量共线。

    **已知**：定义 2.2 的行列式定义；定理 2.1 的数量积坐标公式。展开行列式得

    $$\boldsymbol{a}\times\boldsymbol{b}=(a_yb_z-a_zb_y,\ a_zb_x-a_xb_z,\ a_xb_y-a_yb_x).$$

    **第一步（计算模的平方）**：令 $S=\|\boldsymbol{a}\times\boldsymbol{b}\|^2$，把三个分量的平方相加并合并，得 Lagrange 恒等式

    $$S=(\|\boldsymbol{a}\|\|\boldsymbol{b}\|)^2-(\boldsymbol{a}\cdot\boldsymbol{b})^2.$$

    **第二步（化为面积公式）**：设夹角为 $\theta$，由 $\boldsymbol{a}\cdot\boldsymbol{b}=\|\boldsymbol{a}\|\|\boldsymbol{b}\|\cos\theta$ 得

    $$S=\|\boldsymbol{a}\|^2\|\boldsymbol{b}\|^2\sin^2\theta,\qquad \|\boldsymbol{a}\times\boldsymbol{b}\|=\|\boldsymbol{a}\|\|\boldsymbol{b}\|\sin\theta.$$

    **第三步（方向与退化）**：由行列式定义，$\boldsymbol{a}\times\boldsymbol{b}$ 垂直于 $\boldsymbol{a},\boldsymbol{b}$，方向由右手法则确定；$\|\boldsymbol{a}\times\boldsymbol{b}\|=0$ 当且仅当 $\sin\theta=0$，即两者共线；交换两行行列式变号，所以 $\boldsymbol{b}\times\boldsymbol{a}=-\boldsymbol{a}\times\boldsymbol{b}$。

    **结论**：向量积的模是以 $\boldsymbol{a},\boldsymbol{b}$ 为邻边的平行四边形面积，退化情形正好对应共线。 $\square$

## 3. 混合积与共面判定

把数量积与向量积再用一次，就得到三个向量的混合积：它把底面积与高相乘，因此直接给出体积与共面判据。

!!! abstract "定义 3.1（混合积）"
    称

    $$[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=(\boldsymbol{a}\times\boldsymbol{b})\cdot\boldsymbol{c}=\begin{vmatrix}a_x&a_y&a_z\\ b_x&b_y&b_z\\ c_x&c_y&c_z\end{vmatrix}$$

    为三向量的**混合积**（triple product）。

!!! abstract "定理 3.1（混合积是有向体积）"
    三向量不共面时，$|[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]|$ 等于以它们为棱的平行六面体体积，符号由 $(\boldsymbol{a},\boldsymbol{b},\boldsymbol{c})$ 是否构成右手系决定；$[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=0$ 当且仅当三向量共面。

??? note "推导"
    **要证**：$V=|[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]|$，且混合积为零与三向量共面等价。

    **已知**：定理 2.2 给出 $\|\boldsymbol{a}\times\boldsymbol{b}\|$ 等于以 $\boldsymbol{a},\boldsymbol{b}$ 为邻边的平行四边形面积，且 $\boldsymbol{a}\times\boldsymbol{b}$ 垂直于该平面；三向量不共面蕴含 $\boldsymbol{a},\boldsymbol{b}$ 不共线，故 $\boldsymbol{a}\times\boldsymbol{b}\ne\boldsymbol{0}$；定义 3.1 给出混合积的两种表达式。

    **第一步（取底面）**：以 $\boldsymbol{a},\boldsymbol{b}$ 张成的平行四边形为底面，底面积 $S=\|\boldsymbol{a}\times\boldsymbol{b}\|$。

    **第二步（高与体积）**：设 $\boldsymbol{c}$ 与 $\boldsymbol{a}\times\boldsymbol{b}$ 的夹角为 $\varphi$，则高 $h=\|\boldsymbol{c}\||\cos\varphi|$，于是

    $$V=S\cdot h=\|\boldsymbol{a}\times\boldsymbol{b}\|\|\boldsymbol{c}\||\cos\varphi|=|(\boldsymbol{a}\times\boldsymbol{b})\cdot\boldsymbol{c}|.$$

    **第三步（符号与共面）**：$\cos\varphi>0$ 时体积取正，对应 $(\boldsymbol{a},\boldsymbol{b},\boldsymbol{c})$ 成右手系，$\cos\varphi<0$ 时取负；$V=0$ 当且仅当 $h=0$，即 $\boldsymbol{c}$ 落在 $\boldsymbol{a},\boldsymbol{b}$ 张成的平面内，也就是三向量共面。

    **结论**：混合积是有向体积，行列式交换两行变号正好对应手性反转。 $\square$

由行列式性质得轮换不变 $[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=[\boldsymbol{b}\ \boldsymbol{c}\ \boldsymbol{a}]=[\boldsymbol{c}\ \boldsymbol{a}\ \boldsymbol{b}]$；以 $\overrightarrow{M_1M_2},\overrightarrow{M_1M_3},\overrightarrow{M_1M_4}$ 为棱的四面体体积为相应混合积绝对值的 $1/6$。

## 4. 平面与直线的方程

平面由一点和一个法向量确定，直线由一点和一个方向向量确定：前者用数量积写出，两平面交线的方向则用向量积写出。

!!! abstract "定理 4.1（平面与直线的方程）"
    过点 $M_0(x_0,y_0,z_0)$、以 $\boldsymbol{n}=(A,B,C)\ne\boldsymbol{0}$ 为法向量的平面方程为

    $$A(x-x_0)+B(y-y_0)+C(z-z_0)=0,$$

    展开即一般式 $Ax+By+Cz+D=0$。过点 $M_0$、以 $\boldsymbol{s}=(m,n,p)\ne\boldsymbol{0}$ 为方向向量的直线有对称式

    $$\frac{x-x_0}{m}=\frac{y-y_0}{n}=\frac{z-z_0}{p}$$

    与参数式 $x=x_0+mt,\ y=y_0+nt,\ z=z_0+pt$；分母为零时对应分子也必须为零。若直线是两个不平行平面的交线，法向量为 $\boldsymbol{n}_1,\boldsymbol{n}_2$，则方向向量可取 $\boldsymbol{s}=\boldsymbol{n}_1\times\boldsymbol{n}_2$。

??? note "推导"
    **要证**：上述平面方程、直线方程与交线方向公式。

    **已知**：定义 2.1 的数量积正交判据；定义 2.2 的向量积；$\boldsymbol{n}$ 垂直于平面，$\boldsymbol{s}$ 平行于直线。

    **第一步（平面）**：点 $M(x,y,z)$ 在平面上当且仅当 $\overrightarrow{M_0M}$ 与法向量垂直，即 $\boldsymbol{n}\cdot\overrightarrow{M_0M}=A(x-x_0)+B(y-y_0)+C(z-z_0)=0$，展开即一般式。

    **第二步（直线）**：点 $M$ 在直线上当且仅当 $\overrightarrow{M_0M}=t\boldsymbol{s}$；写成分量即参数式，消去 $t$ 得对称式，某个分母为零时该分量必须为零，即对应分子也为零。

    **第三步（交线方向）**：交线同时在两个平面内，其方向与 $\boldsymbol{n}_1,\boldsymbol{n}_2$ 都垂直，故可取 $\boldsymbol{n}_1\times\boldsymbol{n}_2$；两平面不平行时该向量非零。

    **结论**：平面的点法式、直线式与交线方向都由数量积、向量积的几何意义直接得到。 $\square$

位置关系可由 $\boldsymbol{n}$ 与 $\boldsymbol{s}$ 的点积、叉积读出：两平面平行当且仅当 $\boldsymbol{n}_1\times\boldsymbol{n}_2=\boldsymbol{0}$（再比较常数项区分重合），垂直当且仅当 $\boldsymbol{n}_1\cdot\boldsymbol{n}_2=0$，夹角满足 $\cos\theta=|\boldsymbol{n}_1\cdot\boldsymbol{n}_2|/(\|\boldsymbol{n}_1\|\|\boldsymbol{n}_2\|)$；直线与平面平行或在面内当且仅当 $\boldsymbol{s}\cdot\boldsymbol{n}=0$，把线上一点代入平面方程即可区分两者，夹角满足 $\sin\varphi=|\boldsymbol{s}\cdot\boldsymbol{n}|/(\|\boldsymbol{s}\|\|\boldsymbol{n}\|)$；两直线共面当且仅当 $[\boldsymbol{s}_1\ \boldsymbol{s}_2\ \overrightarrow{M_1M_2}]=0$，否则异面。

!!! abstract "定理 4.2（点到平面的距离）"
    点 $P_0(x_0,y_0,z_0)$ 到平面 $Ax+By+Cz+D=0$ 的距离为

    $$d=\frac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}}.$$

??? note "证明"
    **要证**：$d$ 等于上式。

    **已知**：$\boldsymbol{n}=(A,B,C)\ne\boldsymbol{0}$ 是平面法向量；平面上任取一点 $P_1(x_1,y_1,z_1)$，它满足 $Ax_1+By_1+Cz_1=-D$；定理 4.1 给出平面方程。

    **第一步（用投影表示距离）**：垂线段与 $\boldsymbol{n}$ 平行，故

    $$d=\left|\overrightarrow{P_1P_0}\cdot\boldsymbol{n}^0\right|=\frac{|\overrightarrow{P_1P_0}\cdot\boldsymbol{n}|}{\|\boldsymbol{n}\|}.$$

    **第二步（代入坐标）**：$\overrightarrow{P_1P_0}=(x_0-x_1,\ y_0-y_1,\ z_0-z_1)$，由 $Ax_1+By_1+Cz_1=-D$ 得

    $$\overrightarrow{P_1P_0}\cdot\boldsymbol{n}=Ax_0+By_0+Cz_0+D,$$

    而 $\|\boldsymbol{n}\|=\sqrt{A^2+B^2+C^2}$。

    **结论**：距离只依赖 $P_0$ 与平面方程的系数，与 $P_1$ 的选取无关。 $\square$

## 5. 二次曲面、柱面与锥面

三元二次方程的图形只有少数几种，识别它们用**截痕法**：用平行于坐标面的平面去截，看截线是椭圆、双曲线还是抛物线。

!!! abstract "定义 5.1（二次曲面的标准方程）"
    设 $a,b,c,p,q>0$，常见标准形为

    - 椭球面：$\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$；
    - 单叶双曲面：$\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}-\dfrac{z^2}{c^2}=1$，双叶双曲面：$\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}-\dfrac{z^2}{c^2}=-1$；
    - 二次锥面：$\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}-\dfrac{z^2}{c^2}=0$；
    - 椭圆抛物面：$z=\dfrac{x^2}{2p}+\dfrac{y^2}{2q}$，双曲抛物面：$z=\dfrac{x^2}{2p}-\dfrac{y^2}{2q}$。

截痕法的用法：椭球面被 $z=z_0$（$|z_0|<c$）截得椭圆，$z_0=\pm c$ 时退化为一点；单叶双曲面被任意 $z=z_0$ 截得椭圆，$z=0$ 处最小；双叶双曲面只在 $|z_0|\ge c$ 时才有截线；双曲抛物面被 $z=z_0\ne0$ 截得双曲线、被 $x=x_0$ 截得开口向下的抛物线。方程缺少某个变量时，曲面沿该变量方向平移不变，如 $F(x,y)=0$ 是母线平行于 $z$ 轴、准线为 $xOy$ 面内曲线 $F(x,y)=0$ 的柱面；方程对 $(x,y,z)$ 齐次时，图形是以原点为顶点的锥面。

!!! abstract "定理 5.1（旋转曲面的方程）"
    把 $yOz$ 面内的曲线 $f(y,z)=0$ 绕 $z$ 轴旋转一周，所得曲面为

    $$f\Big(\pm\sqrt{x^2+y^2},\ z\Big)=0.$$

??? note "推导"
    **要证**：旋转面上每点满足 $f(\pm\sqrt{x^2+y^2},z)=0$，且满足该式的点都在旋转面上。

    **已知**：旋转不改变点到旋转轴的距离 $r=\sqrt{x^2+y^2}$ 与高度 $z$；母线是 $yOz$ 面内的曲线 $f(y,z)=0$。

    **第一步（母线上的点）**：母线上任一点 $(0,y_0,z_0)$ 满足 $f(y_0,z_0)=0$，到 $z$ 轴的距离为 $|y_0|$。

    **第二步（旋转到一般位置）**：该点旋转后得到任意满足 $x^2+y^2=y_0^2$、$z=z_0$ 的点 $(x,y,z_0)$，此时 $\sqrt{x^2+y^2}=|y_0|$，故 $f(\pm\sqrt{x^2+y^2},z_0)=f(\pm|y_0|,z_0)=0$。

    **第三步（反向）**：若点 $(x,y,z_0)$ 满足方程，则 $(0,\pm\sqrt{x^2+y^2},z_0)$ 落在母线上，把它绕 $z$ 轴旋转即得该点。

    **结论**：绕 $z$ 轴旋转就是把母线方程中的 $y$ 换成 $\pm\sqrt{x^2+y^2}$。 $\square$

## 6. 坐标变换

同一张曲面在不同坐标系下方程可以差得很远；化简一般二次方程，就是选一套新坐标轴，使二次项只含平方项、一次项消失。

!!! abstract "定义 6.1（平移与旋转）"
    设新原点 $O'$ 在旧系中的坐标为 $(x_0,y_0,z_0)$，则**平移**为 $x=x'+x_0,\ y=y'+y_0,\ z=z'+z_0$；坐标轴只转不移的**旋转**写成 $\boldsymbol{r}=R\boldsymbol{r}'$，其中 $R$ 满足 $R^{\mathsf{T}}R=I$。$\det R=1$ 时仍是右手系，$\det R=-1$ 时右手系变成左手系（含镜面反射）。

!!! abstract "定理 6.1（正交变换保持数量积与体积）"
    设 $\boldsymbol{a}=R\boldsymbol{a}'$、$\boldsymbol{b}=R\boldsymbol{b}'$、$\boldsymbol{c}=R\boldsymbol{c}'$ 且 $R^{\mathsf{T}}R=I$，则

    $$\boldsymbol{a}\cdot\boldsymbol{b}=\boldsymbol{a}'\cdot\boldsymbol{b}',\qquad [\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=\det R\,[\boldsymbol{a}'\ \boldsymbol{b}'\ \boldsymbol{c}'].$$

    特别地，$\det R=1$ 时长度、夹角与体积都不变，$\det R=-1$ 时体积变号。

??? note "证明"
    **要证**：数量积与长度在正交变换下不变，混合积只差因子 $\det R$。

    **已知**：$R^{\mathsf{T}}R=I$；$\boldsymbol{a}=R\boldsymbol{a}'$ 等；定义 3.1 中混合积等于以三向量为行的行列式。

    **第一步（数量积不变）**：

    $$\boldsymbol{a}\cdot\boldsymbol{b}=(R\boldsymbol{a}')^{\mathsf{T}}(R\boldsymbol{b}')=\boldsymbol{a}'^{\mathsf{T}}R^{\mathsf{T}}R\boldsymbol{b}'=\boldsymbol{a}'^{\mathsf{T}}\boldsymbol{b}'=\boldsymbol{a}'\cdot\boldsymbol{b}',$$

    取 $\boldsymbol{b}=\boldsymbol{a}$ 得 $\|\boldsymbol{a}\|=\|\boldsymbol{a}'\|$，夹角由数量积与模决定，也不变。

    **第二步（体积）**：混合积等于以三向量为行的行列式，而 $\det(RB)=\det R\det B$，其中 $B$ 以 $\boldsymbol{a}',\boldsymbol{b}',\boldsymbol{c}'$ 为行，故 $[\boldsymbol{a}\ \boldsymbol{b}\ \boldsymbol{c}]=\det R\,[\boldsymbol{a}'\ \boldsymbol{b}'\ \boldsymbol{c}']$。

    **结论**：正交变换保持距离与夹角，只有反射改变手性并使体积变号。 $\square$

记 $\boldsymbol{x}=(x,y,z)^{\mathsf{T}}$，一般二次方程可写成 $\boldsymbol{x}^{\mathsf{T}}Q\boldsymbol{x}+2\boldsymbol{b}^{\mathsf{T}}\boldsymbol{x}+c=0$，其中 $Q$ 为对称矩阵。由[内积空间与谱定理](../linear-algebra/axler-inner-product.md)的正交对角化，取旋转使 $R^{\mathsf{T}}QR=\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)$（$\lambda_i$ 为 $Q$ 的特征值），交叉项消失；再用平移把一次项并进平方，即得第 5 节的标准形。特征值的符号与零的个数决定曲面类型：同号且常数项反号时为椭球面，两正一负时为双曲面族，出现零特征值时只能是抛物面或柱面。

## 例题

!!! example "例 7.1（过三点的平面与距离）"
    求过 $A(1,0,0)$、$B(0,2,0)$、$C(0,0,3)$ 的平面方程，并求原点到它的距离。

??? note "解答"
    $\overrightarrow{AB}=(-1,2,0)$ 与 $\overrightarrow{AC}=(-1,0,3)$ 都在平面内，故法向量可取

    $$\boldsymbol{n}=\overrightarrow{AB}\times\overrightarrow{AC}=(6,\ 3,\ 2).$$

    由点法式 $6(x-1)+3y+2z=0$ 得一般式 $6x+3y+2z-6=0$；由定理 4.2，原点到它的距离为

    $$d=\frac{|6\cdot0+3\cdot0+2\cdot0-6|}{\sqrt{36+9+4}}=\frac{6}{7}.$$

!!! example "例 7.2（配方认出二次曲面）"
    说明 $x^2+2y^2-z^2-4x+4=0$ 表示什么曲面。

??? note "解答"
    对 $x$ 配方：$x^2-4x+4=(x-2)^2$，方程化为

    $$(x-2)^2+2y^2-z^2=0.$$

    令 $X=x-2$（沿 $x$ 轴平移），得 $X^2+2y^2=z^2$，这是以 $(2,0,0)$ 为顶点、轴平行于 $z$ 轴的**二次锥面**。核验截痕：$X=0$ 时 $z=\pm\sqrt{2}\,y$ 是两条相交直线，$z=z_0\ne0$ 时 $X^2+2y^2=z_0^2$ 是椭圆，符合锥面的截线规律。 $\square$

## 习题

1. 设 $\boldsymbol{a}=(1,-1,2)$、$\boldsymbol{b}=(2,1,-1)$，求 $\boldsymbol{a}\times\boldsymbol{b}$、$\cos\theta$ 与以它们为邻边的平行四边形面积。
2. 求过点 $M_0(1,2,3)$ 且垂直于平面 $x-2y+2z=1$ 的直线方程，并求该直线与平面的交点。

??? note "习题答案"
    **1.** $\boldsymbol{a}\times\boldsymbol{b}=(-1,\ 5,\ 3)$，$\|\boldsymbol{a}\times\boldsymbol{b}\|=\sqrt{1+25+9}=\sqrt{35}$；$\boldsymbol{a}\cdot\boldsymbol{b}=2-1-2=-1$，$\|\boldsymbol{a}\|=\|\boldsymbol{b}\|=\sqrt{6}$，故由定理 2.1 得 $\cos\theta=-\dfrac{1}{6}$，面积为 $\sqrt{35}$。

    **2.** 方向向量取平面法向量 $\boldsymbol{n}=(1,-2,2)$，由定理 4.1 得直线 $\dfrac{x-1}{1}=\dfrac{y-2}{-2}=\dfrac{z-3}{2}$，参数式为 $(1+t,\ 2-2t,\ 3+2t)$；代入平面方程得 $(1+t)-2(2-2t)+2(3+2t)=3+9t=1$，即 $t=-\dfrac{2}{9}$，交点为 $\left(\dfrac{7}{9},\dfrac{22}{9},\dfrac{23}{9}\right)$。

## 相关页面

- [Bernstein 多项式与 Bézier 曲线](bernstein-bezier.md)：空间参数曲线与曲面的构造沿用本页的向量与坐标系语言。
- [多元函数微分学](multivariable-differential.md)：梯度是数量积的升级，切平面就是本页的平面方程。
- [微积分](index.md)：本区目录与各页的阅读顺序。
