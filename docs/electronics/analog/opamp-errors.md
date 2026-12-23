# 仪用放大与运放误差

理想运放与外部电阻能把闭环增益和共模抑制比设定到任意精度，但电阻比失配、运放有限的共模抑制比与开环增益、输入失调电压与偏置电流都会在输出端留下误差。本页先算差动电路与三运放仪用放大器的共模抑制比由什么限制，再把有限 $A_{od}$、$R_{id}$ 与失调项逐项折算到输出，给出精密放大时的取值原则。

!!! tip "前置与后续"
    前置：[运算放大电路](opamp.md) 的虚短虚断与比例运算电路，[差分放大电路](differential-amplifier.md) 的差模/共模分解、长尾对与 CMRR 定义，[反馈放大电路](feedback.md) 的负反馈与反馈深度。
    后续：[频率补偿与稳定性](opamp-compensation.md) 把有限带宽与相位裕度纳入闭环分析，[集成运放应用电路](opamp-applications.md) 在同一负反馈框架下作运算与函数变换。
    关联：[系统函数与频率响应](system-functions.md) 给出零极点与频域指标；本页的误差只按直流与低频处理。

## 1. 基本差动电路：电阻比匹配决定共模抑制比

单只运放是差动放大器，但开环增益极大，线性的差模输入范围只有微伏量级，不能直接接入信号。外加四个电阻构成负反馈才能把差模增益降到可用值；代价是增益与共模抑制比都由两对电阻之比决定，一旦失配，共模就漏到输出端。

!!! abstract "定义 1.1（电路的共模抑制比）"
    两个输入 $u_{i1}$、$u_{i2}$ 分解为差模分量 $u_{id}=u_{i1}-u_{i2}$ 与共模分量 $u_{ic}=(u_{i1}+u_{i2})/2$；运放同相端、反相端电压记为 $u_+$、$u_-$。若电路输出写成

    $$u_o=A_{ud}u_{id}+A_{uc}u_{ic},$$

    则电路的**共模抑制比**（common-mode rejection ratio）定义为

    $$\mathrm{CMRR}=\left|\frac{A_{ud}}{A_{uc}}\right|,\qquad 20\lg\mathrm{CMRR}\ (\mathrm{dB}).$$

    理想差动电路 $A_{uc}=0$、$\mathrm{CMRR}\to\infty$。运放自身的共模抑制比记作 $\mathrm{CMRR}_{OA}$，以区别于整个电路的 CMRR。

!!! abstract "定理 1.1（基本差动电路的传递函数与失配 CMRR）"
    取 $u_{i1}$ 经 $R_1$ 接反相端、反相端经 $R_{f1}$ 接输出，$u_{i2}$ 经 $R_2$ 接同相端、同相端经 $R_{f2}$ 接地。理想运放下

    $$u_o=(1+\alpha_1)\frac{\alpha_2}{1+\alpha_2}u_{i2}-\alpha_1u_{i1},\qquad \alpha_1=\frac{R_{f1}}{R_1},\quad \alpha_2=\frac{R_{f2}}{R_2}.$$

    $\alpha_1=\alpha_2=\alpha$ 时 $u_o=\alpha(u_{i2}-u_{i1})$、$A_{uc}=0$。记 $\alpha=(\alpha_1+\alpha_2)/2$、$\Delta\alpha=|\alpha_1-\alpha_2|$，失配时的共模抑制比为

    $$\mathrm{CMRR}\approx\frac{\alpha(1+\alpha)}{\Delta\alpha}.$$

??? note "证明"
    **要证**：$u_o$ 的表达式与失配时的 CMRR 近似式。

    **已知**：(1) 理想运放虚短 $u_+=u_-$、虚断；(2) 同相端分压 $u_+=u_{i2}\frac{\alpha_2}{1+\alpha_2}$；(3) 反相端 KCL：$\frac{u_{i1}-u_-}{R_1}+\frac{u_o-u_-}{R_{f1}}=0$。

    **第一步（节点方程）**：由 (3) 得 $u_o=u_-(1+\alpha_1)-\alpha_1u_{i1}$，代入 $u_-=u_+$ 即得 $u_o$ 的表达式。

    **第二步（分解）**：$\alpha_1=\alpha_2=\alpha$ 时 $u_o=\alpha(u_{i2}-u_{i1})$，共模相消。一般情形把 $u_{i1}=u_{ic}+u_{id}/2$、$u_{i2}=u_{ic}-u_{id}/2$ 代入，得 $A_{uc}=(1+\alpha_1)\frac{\alpha_2}{1+\alpha_2}-\alpha_1$、$A_{ud}=-\frac12\left[(1+\alpha_1)\frac{\alpha_2}{1+\alpha_2}+\alpha_1\right]$。

    **第三步（比值与近似）**：取 $A_{ud}$、$A_{uc}$ 绝对值的比，同乘 $1+\alpha_2$ 得 $\mathrm{CMRR}=\frac{(1+\alpha_1)\alpha_2+(1+\alpha_2)\alpha_1}{2|(1+\alpha_1)\alpha_2-(1+\alpha_2)\alpha_1|}$。代入 $\alpha_{1,2}=\alpha\pm\Delta\alpha/2$，分子 $\approx2\alpha(1+\alpha)$、分母为 $2\Delta\alpha$，化简即得近似式。

    **结论**：$\Delta\alpha=0$ 时共模项完全相消；失配越小 CMRR 越高，且同样失配下 $\alpha$ 越大（电阻比越大）CMRR 越高。$\square$

!!! abstract "定理 1.2（运放有限 CMRR 的上限）"
    运放开环增益仍视为无穷大、两对电阻完全匹配时，电路 CMRR 约等于 $\mathrm{CMRR}_{OA}$，不能靠外部电阻超过它。两种误差并存时

    $$\frac{1}{\mathrm{CMRR}}\approx\frac{1}{\mathrm{CMRR}_R}+\frac{1}{\mathrm{CMRR}_{OA}},$$

    $\mathrm{CMRR}_R$ 为按定理 1.1 由电阻失配算出的值。

??? note "证明"
    **要证**：匹配时 $\mathrm{CMRR}\approx\mathrm{CMRR}_{OA}$，两项误差按倒数相加。

    **已知**：(1) 两对电阻匹配，$u_o=\alpha(u_{i2}-u_{i1})$，故 $|A_{ud}|=\alpha$；(2) 运放的有限 CMRR 等效为在输入回路串入 $u_+/\mathrm{CMRR}_{OA}$ 的误差电压；(3) 纯共模输入 $u_{i1}=u_{i2}=u_{ic}$ 时 $u_+=u_{ic}\frac{\alpha}{1+\alpha}$。

    **第一步（只有运放误差）**：误差电压被同相放大 $(1+\alpha)$ 倍，输出误差为 $(1+\alpha)\frac{u_{ic}\alpha}{(1+\alpha)\mathrm{CMRR}_{OA}}=\frac{\alpha u_{ic}}{\mathrm{CMRR}_{OA}}$，故 $|A_{uc}|=\alpha/\mathrm{CMRR}_{OA}$，$\mathrm{CMRR}=|A_{ud}|/|A_{uc}|=\mathrm{CMRR}_{OA}$。

    **第二步（两项合成）**：电阻失配与运放误差各自产生的共模输出大小为 $|A_{ud}|/\mathrm{CMRR}_R$ 与 $|A_{ud}|/\mathrm{CMRR}_{OA}$，叠加后除以 $|A_{ud}|$ 取倒数即得合成式。

    **结论**：外部电阻匹配得再好，电路 CMRR 也封顶在 $\mathrm{CMRR}_{OA}$；提高运放 CMRR 与提高电阻匹配精度同等重要。$\square$

## 2. 同相并联级与三运放仪用放大器

基本差动电路两输入端的对地电阻只有千欧量级（反相端约 $R_1$，同相端约 $R_2+R_{f2}$），信号源内阻一大就产生分压；调节增益还要同时改动两对电阻。把输入级换成两个同相放大器、两反相端之间只接一只电阻，就能同时得到高输入阻抗、单电阻调增益，以及取决于两片运放 CMRR 匹配程度的抑制能力。

!!! abstract "定义 2.1（同相并联型差动电路）"
    两只运放的反相输入端各经反馈电阻 $R$ 接自己的输出，两反相端之间接 $R_w$；输入 $u_{i1}$、$u_{i2}$ 分别接各自同相端，两输出记为 $u_{o1}$、$u_{o2}$，输出取两者之差。这种输入级称为**同相并联型差动电路**：两输入只接运放同相端，输入电阻很高，增益由 $R_w$ 单独调节。

!!! abstract "定理 2.1（同相并联级的增益与 CMRR）"
    对定义 2.1 的结构，理想运放下

    $$u_{o1}-u_{o2}=\left(1+\frac{2R}{R_w}\right)(u_{i1}-u_{i2})=A_1u_{id},\qquad A_1=1+\frac{2R}{R_w}.$$

    两运放的共模抑制比分别为 $\mathrm{CMRR}_1$、$\mathrm{CMRR}_2$ 时，该级差模输出的共模抑制比为

    $$\mathrm{CMRR}_{12}\approx\frac{\mathrm{CMRR}_1\mathrm{CMRR}_2}{|\mathrm{CMRR}_2-\mathrm{CMRR}_1|}.$$

    共模电压以 1:1 同时出现在两输出端，靠相减抵消；$\mathrm{CMRR}_1=\mathrm{CMRR}_2$ 时理论上无穷大。

??? note "推导"
    **目标**：由虚短虚断导出 $u_{o1}-u_{o2}$ 与 $\mathrm{CMRR}_{12}$。

    **已知**：(1) 理想运放下两反相端电压 $u_{-,1}$、$u_{-,2}$ 分别跟随 $u_{i1}$、$u_{i2}$，$R_w$ 上电流 $I=(u_{i1}-u_{i2})/R_w$；(2) 虚断使 $I$ 全部流过两只反馈电阻 $R$；(3) 有限 CMRR 使反相端相对同相端偏移 $u_{i1}/\mathrm{CMRR}_1$ 与 $u_{i2}/\mathrm{CMRR}_2$。

    **第一步（理想增益）**：$u_{o1}=u_{i1}+IR$、$u_{o2}=u_{i2}-IR$，相减得 $(u_{i1}-u_{i2})+2IR=\left(1+\frac{2R}{R_w}\right)(u_{i1}-u_{i2})$。

    **第二步（有限 CMRR）**：计入偏移后 $u_{-,1}-u_{-,2}=u_{id}\left(1+\frac{1}{2\mathrm{CMRR}_1}+\frac{1}{2\mathrm{CMRR}_2}\right)+u_{ic}\left(\frac{1}{\mathrm{CMRR}_1}-\frac{1}{\mathrm{CMRR}_2}\right)$，而 $u_{o1}-u_{o2}$ 只是把它乘上 $\left(1+\frac{2R}{R_w}\right)$。

    **第三步（比值）**：差模系数约为 1，共模系数为 $\frac{1}{\mathrm{CMRR}_1}-\frac{1}{\mathrm{CMRR}_2}$，相除取绝对值即得 $\mathrm{CMRR}_{12}$。

    **结论**：该级 CMRR 取决于两片运放 CMRR 的**匹配程度**而非绝对值；$A_1$ 只由 $R_w$ 调节，不改变匹配条件。$\square$

!!! abstract "定理 2.2（三运放仪用放大器）"
    在同相并联级后接定理 1.1 的基本差动电路作为第二级（输入电阻 $R_a$、反馈电阻 $R_f$，电阻比匹配），得到单端输出的三运放仪用放大器。前级两运放 CMRR 匹配时

    $$A_u=\left(1+\frac{2R}{R_w}\right)\frac{R_f}{R_a},\qquad \mathrm{CMRR}\approx\left(1+\frac{2R}{R_w}\right)\mathrm{CMRR}_3,$$

    $\mathrm{CMRR}_3$ 为第二级运放的共模抑制比。

??? note "推导"
    **目标**：总增益 $A_u=A_1R_f/R_a$ 与 $\mathrm{CMRR}\approx A_1\mathrm{CMRR}_3$。

    **已知**：(1) 前级匹配，输出 $u_{o1}=u_{ic}+A_1u_{id}/2$、$u_{o2}=u_{ic}-A_1u_{id}/2$；(2) 第二级电阻比匹配，差模增益 $R_f/R_a$；(3) 第二级同相端分压系数 $k=R_f/(R_a+R_f)$。

    **第一步（增益）**：第二级输出为 $\frac{R_f}{R_a}(u_{o1}-u_{o2})=A_1\frac{R_f}{R_a}u_{id}$。

    **第二步（第二级共模误差）**：同相端电压 $ku_{o1}$ 乘以 $1/\mathrm{CMRR}_3$ 折算到第二级输入，再乘 $1+R_f/R_a$，得共模输出 $A_{uc}=\frac{R_f}{R_a}\frac{u_{ic}}{\mathrm{CMRR}_3}$。

    **第三步（比值）**：$A_{ud}/A_{uc}=A_1\mathrm{CMRR}_3$。

    **结论**：提高第一级增益 $A_1$ 等于把第二级的共模抑制放大 $A_1$ 倍；若前级失配给出的 $\mathrm{CMRR}_{12}$ 更低，总 CMRR 由前者决定，取两者中的较小值。$\square$

## 3. 有限开环增益与输入电阻所造成的误差

理想运放的 $A_{od}\to\infty$、$R_{id}\to\infty$ 使闭环增益只由外部电阻决定。实际运放的 $A_{od}$ 约 $10^5\sim10^7$、$R_{id}$ 在 $\mathrm{M\Omega}$ 量级；对电阻 $R$ 与反馈电阻 $R_f$ 构成的比例电路，二者都会让实际闭环增益比标称值略低，误差的大小由噪声增益 $1+R_f/R$ 控制。

!!! abstract "定理 3.1（有限 $A_{od}$、$R_{id}$ 的闭环增益）"
    对同相比例电路（反馈 $R_f$、接地 $R$）与反相比例电路（输入 $R$、反馈 $R_f$），输入 $u_i$、输出 $u_o$；开环差模增益 $A_{od}$、差模输入电阻 $R_{id}$，记 $A_u$ 为理想闭环增益（同相 $1+R_f/R$、反相 $-R_f/R$），$A_u'$ 为实际值，则

    $$A_u'=\frac{1+R_f/R}{1+\frac{1}{A_{od}}\left(1+\frac{R_f}{R}+\frac{R_f}{R_{id}}\right)},\qquad A_u'=\frac{-R_f/R}{1+\frac{1}{A_{od}}\left(1+\frac{R_f}{R}+\frac{R_f}{R_{id}}\right)},$$

    相对误差 $\delta=|A_u'-A_u|/|A_u|\approx\frac{1}{A_{od}}\left(1+\frac{R_f}{R}+\frac{R_f}{R_{id}}\right)$。令 $R_{id}\to\infty$ 即退回只有有限 $A_{od}$ 的结果；两种电路的分母相同，误差只由噪声增益 $1+R_f/R$ 控制。

??? note "推导"
    **目标**：同相与反相比例电路的 $A_u'$ 与相对误差 $\delta$。

    **已知**：(1) 差模输入电阻 $R_{id}$ 跨接在两输入端之间，$u_o=A_{od}(u_+-u_-)$；(2) 同相电路 $u_+=u_i$，反相端经 $R$ 接地、经 $R_f$ 接输出；(3) 反相电路 $u_+=0$，输入经 $R$ 接反相端。

    **第一步（同相电路 KCL）**：$\frac{u_-}{R}+\frac{u_--u_o}{R_f}+\frac{u_--u_i}{R_{id}}=0$，且 $u_-=u_i-\frac{u_o}{A_{od}}$。

    **第二步（消去 $u_-$）**：代入并整理得 $A_{od}u_i\left(\frac1R+\frac1{R_f}\right)=u_o\left[\frac1R+\frac{1+A_{od}}{R_f}+\frac1{R_{id}}\right]$，解出 $A_u'=\frac{1+R_f/R}{1+\frac{1}{A_{od}}\left(1+\frac{R_f}{R}+\frac{R_f}{R_{id}}\right)}$。

    **第三步（反相电路）**：令 $u_+=0$、$u_-=-u_o/A_{od}$，沿反相端列同一形式的 KCL，分母相同、分子换成 $-R_f/R$。

    **第四步（误差与极限）**：分母括号内的小量远小于 1 时，$\delta=|A_u'-A_u|/|A_u|\approx\frac{1}{A_{od}}\left(1+\frac{R_f}{R}+\frac{R_f}{R_{id}}\right)$；$A_{od}\to\infty$、$R_{id}\to\infty$ 时 $\delta\to0$，回到理想公式。

    **结论**：误差由噪声增益 $1+R_f/R$ 与 $R_f/R_{id}$ 决定，$A_{od}$、$R_{id}$ 越大、噪声增益越小，闭环增益越接近理想值。$\square$

## 4. 失调电压与偏置电流

输入为零时输出并不为零，是直流精密放大首先要解决的问题。运放的三个直流误差源——输入失调电压、输入偏置电流与输入失调电流——都是常数或慢变量，可按线性电路逐项叠加，最后统一折算到输入端与信号比较。

!!! abstract "定义 4.1（输入失调电压、偏置电流与失调电流）"
    **输入失调电压**（input offset voltage）$V_{IO}$：使输出电压为零需在输入端串入的直流补偿电压。**输入偏置电流** $I_B=(I_{B1}+I_{B2})/2$ 与**输入失调电流** $I_{IO}=|I_{B1}-I_{B2}|$：分别从同相端、反相端流入运放的静态电流 $I_{B1}$、$I_{B2}$ 的平均值与差值，下文中 $R\parallel R_f$ 表示两者的并联。BJT 输入级的 $I_B$ 在 $\mathrm{nA}\sim\mathrm{\mu A}$ 量级，CMOS 输入级可低至 $\mathrm{pA}$ 量级。

!!! abstract "定理 4.1（失调与偏置电流的输出误差）"
    同相比例电路（$R$、$R_f$，同相端经平衡电阻 $R_p$ 接地）在三个误差源作用下的输出误差为

    $$U_{oE}=\left(1+\frac{R_f}{R}\right)\left[V_{IO}+I_B(R\parallel R_f-R_p)+\frac{I_{IO}}{2}(R_p+R\parallel R_f)\right].$$

    取 $R_p=R\parallel R_f$ 时 $I_B$ 项消去，$U_{oE}=\left(1+\frac{R_f}{R}\right)V_{IO}+R_fI_{IO}$；按噪声增益折算到输入端为 $U_{iE}=U_{oE}/\left(1+\frac{R_f}{R}\right)$。反相比例电路的输出误差相同。

??? note "推导"
    **目标**：三个误差源在输出端按上式叠加，并在 $R_p=R\parallel R_f$ 时消去 $I_B$ 项。

    **已知**：(1) $V_{IO}$ 串在同相输入端，$I_{B1}$、$I_{B2}$ 分别从同相端、反相端流入运放；(2) 同相端经 $R_p$ 接地，反相端经 $R$ 接地、经 $R_f$ 接输出；(3) 各误差源线性独立，可逐个令其余源为零。

    **第一步（只有 $V_{IO}$）**：$V_{IO}$ 加在同相端，是增益 $1+R_f/R$ 的同相放大器，$U_{oE1}=(1+R_f/R)V_{IO}$。

    **第二步（偏置电流）**：$I_{B1}$ 由地经 $R_p$ 流入同相端，使同相端电压为 $-I_{B1}R_p$，被放大为 $-(1+R_f/R)I_{B1}R_p$；$I_{B2}$ 只能由 $R_f$ 支路提供，在输出上产生 $+I_{B2}R_f$。

    **第三步（换坐标）**：取 $I_{B2}=I_B+I_{IO}/2$、$I_{B1}=I_B-I_{IO}/2$（反号时 $I_{IO}$ 项变号，取上界即绝对值），叠加得 $U_{oE}=(1+R_f/R)\left[V_{IO}+I_B(R\parallel R_f-R_p)+\frac{I_{IO}}{2}(R_p+R\parallel R_f)\right]$。

    **第四步（平衡电阻与折算）**：取 $R_p=R\parallel R_f$，$I_B$ 项为零，且 $(1+R_f/R)(R\parallel R_f)=R_f$，故 $U_{oE}=(1+R_f/R)V_{IO}+R_fI_{IO}$；除以噪声增益 $1+R_f/R$ 得输入折算值。

    **结论**：$V_{IO}$ 被噪声增益放大，只能靠低失调运放或调零解决；$I_{IO}$ 项与 $R_f$ 成正比，精密电路不宜用大反馈电阻，并应使两输入端看到的直流电阻相等。$\square$

四类误差源的控制参数与减小办法汇总如下：

| 误差源 | 决定参数 | 减小办法 |
| :--- | :--- | :--- |
| 电阻比失配 | $\Delta\alpha$、$\alpha$ | 使用匹配电阻对；失配固定时提高 $\alpha$ |
| 运放有限 CMRR | $\mathrm{CMRR}_{OA}$ | 选高 CMRR 运放；用三运放结构提高第一级增益 |
| 有限 $A_{od}$、$R_{id}$ | 噪声增益 $1+R_f/R$、$A_{od}$、$R_{id}$ | 降低噪声增益，选高 $A_{od}$ 与高 $R_{id}$ 运放 |
| 失调与偏置电流 | $V_{IO}$、$I_B$、$I_{IO}$、$R_f$ | 低失调运放、减小 $R_f$、取平衡电阻 $R_p=R\parallel R_f$ |

读表可见，前两类分别靠电阻匹配与运放选型，后两类折算到输入端后与信号直接比较。设计时按下面次序逐项核算：

1. 定噪声增益 $1+R_f/R$，在输出电流与稳定性允许时取较小的 $R_f$，以减小 $I_{IO}$ 项。
2. 用 $V_{IO}$、$I_{IO}$ 估算 $U_{oE}$，除以噪声增益 $1+R_f/R$ 折算到输入端，与最小信号比较。
3. 取平衡电阻 $R_p=R\parallel R_f$，并让两输入端看到的直流电阻相等。

## 例题

!!! example "例 5.1（电阻失配与运放 CMRR 的合成）"
    基本差动电路取 $R_{f1}/R_1=100$、$R_{f2}/R_2=99$。求理想运放下的 CMRR；若改用 $\mathrm{CMRR}_{OA}=80\ \mathrm{dB}$ 的运放，电路 CMRR 会等于、高于还是低于 $80\ \mathrm{dB}$？

??? note "解答"
    由定理 1.1，$\alpha_1=100$、$\alpha_2=99$，

    $$\mathrm{CMRR}_R=\frac{101\times99+100\times100}{2\,|101\times99-100\times100|}=\frac{19999}{2}\approx1.0\times10^4\ \text{即}\ 80.0\ \mathrm{dB}.$$

    由定理 1.2，两种误差按倒数相加：$1/\mathrm{CMRR}\approx1/9999.5+1/10^4\approx2.0\times10^{-4}$，得 $\mathrm{CMRR}\approx5.0\times10^3\approx74.0\ \mathrm{dB}$，**低于** $80\ \mathrm{dB}$。只取两个数中较大者会高估电路性能，两项误差都必须算进去。$\square$

!!! example "例 5.2（失调电压与失调电流的输出误差）"
    同相比例电路取 $R=10\ \mathrm{k\Omega}$、$R_f=100\ \mathrm{k\Omega}$，运放 $V_{IO}=2\ \mathrm{mV}$、$I_{IO}=20\ \mathrm{nA}$，并按 $R_p=R\parallel R_f$ 取平衡电阻。求输出失调电压与输入折算失调；若为保持增益 $11$ 而把 $R_f$ 增至 $1\ \mathrm{M\Omega}$、$R$ 增至 $100\ \mathrm{k\Omega}$，误差如何变化？

??? note "解答"
    由定理 4.1，$R_p=R\parallel R_f\approx9.09\ \mathrm{k\Omega}$，

    $$U_{oE}=11\times2\ \mathrm{mV}+100\ \mathrm{k\Omega}\times20\ \mathrm{nA}=22\ \mathrm{mV}+2\ \mathrm{mV}=24\ \mathrm{mV},$$

    输入折算 $U_{iE}=24\ \mathrm{mV}/11\approx2.18\ \mathrm{mV}$。改取 $R_f=1\ \mathrm{M\Omega}$、$R=100\ \mathrm{k\Omega}$ 时增益仍为 $11$，但 $\pm R_fI_{IO}=20\ \mathrm{mV}$，$U_{oE}=22+20=42\ \mathrm{mV}$，几乎翻倍。$\square$

## 习题

1. 三运放仪用放大器取 $\mathrm{CMRR}_{OA}=80\ \mathrm{dB}$、$R_f/R_a=5$、$R=100\ \mathrm{k\Omega}$、$R_w=1\ \mathrm{k\Omega}$。求总增益与 CMRR；若 $R_w$ 减为 $0.5\ \mathrm{k\Omega}$，结果如何？
2. 同相比例电路取 $A_{od}=2\times10^5$、$R=1\ \mathrm{k\Omega}$、$R_f=49\ \mathrm{k\Omega}$，$R_{id}$ 视为无穷，$V_{IO}=1\ \mathrm{mV}$、$I_{IO}=10\ \mathrm{nA}$，取 $R_p=R\parallel R_f$。求闭环增益的相对误差、输出失调电压与输入折算失调。

??? note "习题答案"
    **1.** $A_1=1+2R/R_w=201$，总增益 $A_u=5\times201=1005$；$\mathrm{CMRR}\approx201\times10^4=2.01\times10^6\approx126\ \mathrm{dB}$。$R_w=0.5\ \mathrm{k\Omega}$ 时 $A_1=401$、$A_u=2005$，CMRR $\approx4.01\times10^6\approx132\ \mathrm{dB}$；增益提高的代价是带宽与共模输入范围变差。

    **2.** 噪声增益 $1+R_f/R=50$，$\delta\approx50/(2\times10^5)=2.5\times10^{-4}=0.025\%$。$R_p=1\times49/50\approx0.98\ \mathrm{k\Omega}$，输出失调 $U_{oE}=50\times1\ \mathrm{mV}+49\ \mathrm{k\Omega}\times10\ \mathrm{nA}=50\ \mathrm{mV}+0.49\ \mathrm{mV}\approx50.5\ \mathrm{mV}$，输入折算 $50.5\ \mathrm{mV}/50\approx1.01\ \mathrm{mV}$。

## 相关页面

- 先修：[运算放大电路](opamp.md)（虚短虚断与比例运算电路）、[差分放大电路](differential-amplifier.md)（差模/共模、CMRR 定义与长尾对）、[反馈放大电路](feedback.md)（负反馈与反馈深度）。
- 后续与对照：[频率补偿与稳定性](opamp-compensation.md)（有限带宽、相位裕度与稳定判据）、[集成运放应用电路](opamp-applications.md)（同一负反馈框架下的运算与函数变换）、[系统函数与频率响应](system-functions.md)（零极点与误差项的频域描述）。
- 本区索引：[模拟电子技术](index.md)（阅读顺序与页面清单）。