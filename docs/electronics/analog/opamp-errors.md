# 仪用放大与运放误差

集成运放构成的差动电路能放大两个输入之差并抑制共模，三运放仪用放大器把高输入阻抗、高共模抑制比与单端输出结合起来。与此同时，实际运放的开环增益、输入电阻、共模抑制比、失调电压与偏置电流都有限，会在输出端留下误差。本页先计算差动与仪用结构的共模抑制比，再定量分析这些非理想因素。

!!! tip "前置与后续"
    前置：[运算放大电路](opamp.md) 的理想运放与两条黄金法则，[差分放大电路](differential-amplifier.md) 的共模、差模分解与长尾对，[反馈放大电路](feedback.md) 的负反馈与反馈深度。后续：[频率补偿与稳定性](opamp-compensation.md) 把有限带宽纳入闭环稳定性分析。关联：[集成运放应用电路](opamp-applications.md) 在同一条负反馈思路上实现运算与函数变换，[系统函数与频率响应](system-functions.md) 提供误差项的频域描述。

## 1. 基本差动运放电路

单只运放本身是差动放大器，但因开环增益极大，线性输入范围只有微伏量级，不能直接使用。外加四个电阻构成负反馈，才能把差动增益降到可用范围；代价是电阻比匹配决定共模抑制比。

!!! abstract "定义 1.1（电路的共模抑制比）"
    把两个输入分解为共模与差模分量：$V_1=V_c-V_d$、$V_2=V_c+V_d$。若电路输出写成

    $$V_o=A_cV_c+A_dV_d,$$

    则电路的共模抑制比定义为

    $$\mathrm{CMRR}=\left|\frac{A_d}{A_c}\right|,$$

    常用分贝表示：$20\lg\mathrm{CMRR}$。理想差动电路 $A_c=0$，CMRR 为无穷。

!!! abstract "定理 1.1（基本差动电路的传递函数与 CMRR）"
    电路取 $V_1$ 经 $R_1$ 接反相端、$R_{f1}$ 接输出，$V_2$ 经 $R_2$ 接同相端、$R_{f2}$ 接地。理想运放下

    $$V_o=V_2\frac{R_{f2}}{R_2+R_{f2}}\left(1+\frac{R_{f1}}{R_1}\right)-V_1\frac{R_{f1}}{R_1}.$$

    若两对电阻比匹配 $R_{f2}/R_2=R_{f1}/R_1=R_f/R$，则 $V_o=(R_f/R)(V_2-V_1)$，$A_c=0$、CMRR 无穷。记 $\alpha_1=R_{f1}/R_1$、$\alpha_2=R_{f2}/R_2$，失配时

    $$\mathrm{CMRR}=\frac{(1+\alpha_1)\alpha_2+(1+\alpha_2)\alpha_1}{(1+\alpha_1)\alpha_2-(1+\alpha_2)\alpha_1}\approx\frac{2\alpha(1+\alpha)}{\Delta\alpha},$$

    其中 $\alpha=(\alpha_1+\alpha_2)/2$，$\Delta\alpha=|\alpha_2-\alpha_1|$。

??? note "证明"
    **要证**：$V_o$ 的表达式、匹配时 $V_o=(R_f/R)(V_2-V_1)$，以及失配时的 CMRR 公式。

    **已知**：(1) 虚短虚断，$V_+=V_-$；(2) 同相端由 $R_2$、$R_{f2}$ 分压，$V_+=V_2\dfrac{R_{f2}}{R_2+R_{f2}}$；(3) 反相端节点电流 $(V_1-V_-)/R_1+(V_o-V_-)/R_{f1}=0$。

    **第一步**（节点方程）：由(3)得 $V_o=V_-\left(1+\dfrac{R_{f1}}{R_1}\right)-V_1\dfrac{R_{f1}}{R_1}$，代入 $V_-=V_+$ 即得 $V_o$ 的表达式。

    **第二步**（匹配）：令 $\alpha_1=\alpha_2=\alpha$，则 $\dfrac{R_{f2}}{R_2+R_{f2}}=\dfrac{\alpha}{1+\alpha}$，$V_o=(1+\alpha)\dfrac{\alpha}{1+\alpha}V_2-\alpha V_1=\alpha(V_2-V_1)$，共模项相消。

    **第三步**（失配分解）：把 $V_1=V_c-V_d$、$V_2=V_c+V_d$ 代入，得 $A_c=(1+\alpha_1)\dfrac{\alpha_2}{1+\alpha_2}-\alpha_1$、$A_d=(1+\alpha_1)\dfrac{\alpha_2}{1+\alpha_2}+\alpha_1$；同乘 $1+\alpha_2$ 后相除即得 CMRR 的精确式。

    **第四步**（近似）：记 $\alpha_1=\alpha+\Delta\alpha/2$、$\alpha_2=\alpha-\Delta\alpha/2$，分子 $(1+\alpha_1)\alpha_2+(1+\alpha_2)\alpha_1\approx2\alpha(1+\alpha)$，分母为 $\alpha_2-\alpha_1=-\Delta\alpha$，取绝对值即得近似式。

    **结论**：外部电阻比的匹配程度直接决定共模抑制比；在失配固定时提高 $\alpha$（即提高差动增益）可改善 CMRR，但电阻容差仍会把它限制在有限值。 $\square$

!!! abstract "定理 1.2（实际运放有限 CMRR 的限制）"
    若外部两对电阻比完全匹配，但实际运放的共模抑制比为 $\mathrm{CM}$，则基本差动电路的共模抑制比约为 $\mathrm{CM}$，不会超过运放本身。

??? note "证明"
    **要证**：匹配条件下电路 CMRR $\approx\mathrm{CM}$。

    **已知**：(1) 外部 $R_{f1}/R_1=R_{f2}/R_2=R_f/R$；(2) 实际运放等效为理想运放加输入误差源 $2V_{co}/\mathrm{CM}$，其中 $V_{co}=R_fV_2/(R+R_f)$ 是实际加在同相端的共模电压；(3) $V_1=V_c-V_d$、$V_2=V_c+V_d$。

    **第一步**（理想部分）：外部电路给出的差模输出为 $\dfrac{R_f}{R}(V_2-V_1)=\dfrac{2R_f}{R}V_d$。

    **第二步**（误差部分）：误差源 $2V_{co}/\mathrm{CM}$ 被同相放大器放大，得 $\left(1+\dfrac{R_f}{R}\right)\dfrac{2V_{co}}{\mathrm{CM}}$；代入 $V_{co}=\dfrac{R_f}{R+R_f}V_2$ 并整理，得 $\dfrac{2R_f}{R}\dfrac{V_c+V_d}{\mathrm{CM}}$。

    **第三步**（合成）：$V_o=\dfrac{2R_f}{R}\left[\left(1+\dfrac{1}{\mathrm{CM}}\right)V_d+\dfrac{1}{\mathrm{CM}}V_c\right]$，故 $A_d\propto1+1/\mathrm{CM}$、$A_c\propto1/\mathrm{CM}$，CMRR$=\mathrm{CM}+1\approx\mathrm{CM}$。

    **结论**：仅靠外部电阻匹配，电路的 CMRR 只能达到所用运放的 CM；要超越它，必须选用高 CM 运放或改用下一节的平衡并联结构。 $\square$

## 2. 同相并联与三运放仪用放大器

基本差动电路的两个输入端对地电阻约等于输入电阻与反馈电阻的串联，输入阻抗不高，且增益调整必须同步改变两对电阻。把输入级改为两个同相放大器并把它们的反相端用一只电阻相连，就能同时得到高输入阻抗、单电阻调增益和很高的共模抑制比。

!!! abstract "定理 2.1（同相并联型差动电路）"
    两个运放均接成同相放大器，输入 $U_1$、$U_2$ 分别接各自同相端；两反相端之间接 $R_w$，各自经 $R_1$、$R_2$ 接反馈。则

    $$U_o=U_{o1}-U_{o2}=\left(1+\frac{R_1+R_2}{R_w}\right)(U_1-U_2).$$

    取 $R_1=R_2=R$ 时 $A=1+\dfrac{2R}{R_w}$，$U_o=A(U_1-U_2)=2AU_d$。用有限共模抑制比 $\mathrm{CM}_1$、$\mathrm{CM}_2$ 的实际运放时

    $$\mathrm{CMRR}=\frac{1+\frac{1}{\mathrm{CM}_1}+\frac{1}{\mathrm{CM}_2}}{\frac{1}{\mathrm{CM}_1}-\frac{1}{\mathrm{CM}_2}}\approx\frac{\mathrm{CM}_1\mathrm{CM}_2}{\mathrm{CM}_2-\mathrm{CM}_1}.$$

    两片运放的 CM 匹配时理论 CMRR 可无穷大；输出为平衡双端，适合悬浮负载。

??? note "证明"
    **要证**：理想时 $U_o=(1+(R_1+R_2)/R_w)(U_1-U_2)$，以及有限 CM 时的 CMRR 公式。

    **已知**：(1) 虚短使两反相端分别等于 $U_1$、$U_2$，故 $R_w$ 上电流 $I=(U_1-U_2)/R_w$；(2) 虚断使 $I$ 也全部流过 $R_1$、$R_2$；(3) 输出 $U_o=U_{o1}-U_{o2}$。

    **第一步**（理想输出）：$U_{o1}=U_1+IR_1$、$U_{o2}=U_2-IR_2$，相减得 $U_o=(U_1-U_2)+I(R_1+R_2)=\left(1+\dfrac{R_1+R_2}{R_w}\right)(U_1-U_2)$。

    **第二步**（共模与差模）：取 $R_1=R_2=R$、$U_1=V_c+V_d$、$U_2=V_c-V_d$，则 $U_o=2A V_d$，两运放输出分别含 $V_c+AV_d$ 与 $V_c-AV_d$，共模只以 1:1 出现在各自输出，靠相减抵消。

    **第三步**（有限 CM）：把输入按误差模型缩放为 $U_1(1+2/\mathrm{CM}_1)$、$U_2(1+2/\mathrm{CM}_2)$，电流变为 $I=[U_1(1+2/\mathrm{CM}_1)-U_2(1+2/\mathrm{CM}_2)]/R_w$；展开后 $A_d\propto[1+1/\mathrm{CM}_1+1/\mathrm{CM}_2]$、$A_c\propto[1/\mathrm{CM}_1-1/\mathrm{CM}_2]$，相除即得 CMRR 公式。

    **结论**：并联平衡结构的 CMRR 取决于两片运放 CM 的**匹配程度**而非绝对大小；代价是输出不接地、共模电压仍 1:1 出现在每个输出端，须保证 $|V_c+AV_d|<V_{cc}$。 $\square$

!!! abstract "定理 2.2（三运放仪用放大器）"
    在同相并联级后接基本差动电路，得到单端输出的三运放仪用放大器，其增益与 CMRR 为

    $$A=\left(1+\frac{2R}{R_w}\right)\frac{R_f}{R_1},\qquad \mathrm{CMRR}\approx\left(1+\frac{2R}{R_w}\right)\mathrm{CM}_3,$$

    其中 $\mathrm{CM}_3$ 为后级运放的共模抑制比。前级两运放的 CM 匹配时其失配误差被平衡结构抵消，故提高第一级增益可放大后级的共模抑制能力。

??? note "证明"
    **要证**：总增益 $A=A_1(R_f/R_1)$ 与 $\mathrm{CMRR}\approx A_1\mathrm{CM}_3$，其中 $A_1=1+2R/R_w$。

    **已知**：(1) 前级输出 $U_{o1}=V_c+A_1V_d$、$U_{o2}=V_c-A_1V_d$；(2) 后级为基本差动电路，电阻比匹配，运放共模抑制比为 $\mathrm{CM}_3$；(3) 后级同相端共模电压 $V_{c3}=U_{o2}R_f/(R_1+R_f)$。

    **第一步**（差模）：后级差模输出为 $\dfrac{R_f}{R_1}(U_{o1}-U_{o2})=\dfrac{R_f}{R_1}(2A_1V_d)$，即 $A=A_1\dfrac{R_f}{R_1}$。

    **第二步**（后级共模误差）：由定理 1.2，误差项为 $\dfrac{2V_{c3}}{\mathrm{CM}_3}\left(1+\dfrac{R_f}{R_1}\right)$；代入 $V_{c3}$ 与 $U_{o2}=V_c-A_1V_d$，得 $\dfrac{2R_f}{R_1}\dfrac{V_c-A_1V_d}{\mathrm{CM}_3}$。

    **第三步**（合并）：$V_o=-\dfrac{2R_f}{R_1}A_1\left(1+\dfrac{1}{\mathrm{CM}_3}\right)V_d+\dfrac{2R_f}{R_1}\dfrac{1}{\mathrm{CM}_3}V_c$（符号按输入接法），故 $A_d\propto A_1(1+1/\mathrm{CM}_3)$、$A_c\propto1/\mathrm{CM}_3$，CMRR$=A_1(1+1/\mathrm{CM}_3)\mathrm{CM}_3\approx A_1\mathrm{CM}_3$。

    **结论**：仪用放大器的总 CMRR 约等于第一级增益乘以第三只运放的 CM；第一级用同相并联结构获得高输入阻抗，第二级完成差动转单端。 $\square$

实际测量中，若传感器到仪用放大器之间的传输线较长，两条线的电阻与分布电容不匹配会把高频共模信号转成差模。把屏蔽层不接地，而是接到前级两输出中点 $V_B=(U_{o1}+U_{o2})/2=V_c$（经跟随器驱动），可使两条线对屏蔽层看到相同的共模电压，从而消除分压失配的影响。

## 3. 有限增益与输入电阻引起的误差

理想运放的 $A\to\infty$、$R_i\to\infty$ 使闭环增益只由外部电阻决定。实际运放的 $A$ 约 $10^5\sim10^7$、$R_i$ 约 $\mathrm{M\Omega}$ 量级，二者与反馈系数共同决定闭环增益的相对误差。

!!! abstract "定理 3.1（有限 A 与有限 Ri 的闭环增益）"
    设运放开环增益为 $A$、差模输入电阻为 $R_i$。对同相比例电路（反馈电阻 $R_f$、接地电阻 $R$）与反相比例电路，闭环增益分别为

    $$A_{v,\mathrm{同}}'=\frac{1+R_f/R}{1+\frac{1}{A}\left(1+\frac{R_f}{R}+\frac{R_f}{R_i}\right)},\qquad A_{v,\mathrm{反}}'=\frac{-R_f/R}{1+\frac{1}{A}\left(1+\frac{R_f}{R}+\frac{R_f}{R_i}\right)}.$$

    闭环增益的相对误差约为

    $$\delta\approx\frac{1}{A}\left(1+\frac{R_f}{R}+\frac{R_f}{R_i}\right).$$

    令 $R_i\to\infty$ 即退回只考虑有限 $A$ 的结果；同相与反相电路的分母相同，误差由噪声增益 $1+R_f/R$ 控制。

??? note "证明"
    **要证**：同相与反相电路的闭环增益表达式及相对误差估计。

    **已知**：(1) 运放输入电阻 $R_i$ 跨接在两输入端之间，$V_o=A(V_+-V_-)$；(2) 同相电路 $V_+=V_i$，反相端经 $R$ 接地、经 $R_f$ 接输出；(3) 反相电路 $V_+=0$，输入经 $R$ 接反相端。

    **第一步**（同相电路节点方程）：反相端 KCL 为 $\dfrac{V_-}{R}+\dfrac{V_--V_o}{R_f}+\dfrac{V_--V_i}{R_i}=0$，且 $V_-=V_i-\dfrac{V_o}{A}$。

    **第二步**（消去 $V_-$）：代入后乘以 $A$ 并整理，得 $AV_i\left(\dfrac1R+\dfrac1{R_f}\right)=V_o\left[\dfrac1R+\dfrac{1+A}{R_f}+\dfrac1{R_i}\right]$；解出

    $$\frac{V_o}{V_i}=\frac{1+\dfrac{R_f}{R}}{1+\dfrac{1}{A}\left(1+\dfrac{R_f}{R}+\dfrac{R_f}{R_i}\right)}.$$

    **第三步**（反相电路）：令 $V_+=0$、$V_-=-V_o/A$，对反相端列同一形式的 KCL，仅输入支路电流为 $(V_i-V_-)/R$，整理后分母与同相电路完全相同，分子为 $-R_f/R$。

    **第四步**（误差）：由 $A_v'\approx A_v/[1+(1/A)(1+R_f/R+R_f/R_i)]$，当括号内小量远小于 $1$ 时 $\delta\approx(A_v-A_v')/|A_v|\approx(1/A)(1+R_f/R+R_f/R_i)$。

    **结论**：$R_i$ 流过输入电流，等效于把 $R_f$ 减小，因而与有限 $A$ 一起使增益下降；要减小误差，应选高 $A$、高 $R_i$ 运放并降低噪声增益。 $\square$

## 4. 失调与偏置电流引起的误差

直流精密放大中，即使在输入为零时，输出也不为零。输入失调电压 $V_{os}$、输入失调电流 $I_{os}$ 与输入偏置电流 $I_b$ 可分别建模为串在输入端的电压源与并接在输入端的电流源；由于各误差源独立，可用叠加法逐项计算。

!!! abstract "定理 4.1（失调与偏置电流的输出误差）"
    同相比例电路（$R$、$R_f$）的同相端经平衡电阻 $R_p$ 接地。设两输入端静态偏置电流为 $I_{b+}$、$I_{b-}$，输入失调电压为 $V_{os}$，则输出失调为

    $$\Delta V_o=\left(1+\frac{R_f}{R}\right)V_{os}-R_p\left(1+\frac{R_f}{R}\right)I_{b+}+R_fI_{b-}.$$

    取 $R_p=R\parallel R_f$ 时 $I_b$ 项相消，设 $I_{os}=|I_{b-}-I_{b+}|$，得

    $$\Delta V_o=\left(1+\frac{R_f}{R}\right)V_{os}+R_fI_{os},\qquad \Delta V_i=\frac{\Delta V_o}{|A_v|}=V_{os}+\frac{R_f}{|A_v|}I_{os}.$$

    反相电路的失调误差与同相电路相同。

??? note "证明"
    **要证**：输出失调电压的叠加表达式，以及取 $R_p=R\parallel R_f$ 后的化简。

    **已知**：(1) 误差模型把 $V_{os}$ 串在同相输入端，把 $I_{b+}$、$I_{b-}$ 分别看作从同相端、反相端流入运放的电流；(2) 同相端经 $R_p$ 接地，反相端经 $R$ 接地、经 $R_f$ 到输出；(3) 各误差源线性独立。

    **第一步**（只有 $V_{os}$）：$V_{os}$ 加在同相端，电路是增益 $1+R_f/R$ 的同相放大器，$\Delta V_{o1}=(1+R_f/R)V_{os}$。

    **第二步**（偏置电流）：$I_{b+}$ 流过 $R_p$ 产生压降 $R_pI_{b+}$，被同相放大为 $-R_p(1+R_f/R)I_{b+}$；$I_{b-}$ 从反相端流出时只在 $R_f$ 上产生压降，得 $+R_fI_{b-}$。三项相加即得 $\Delta V_o$ 的通式。

    **第三步**（平衡电阻）：取 $R_p=R\parallel R_f=\dfrac{RR_f}{R+R_f}$，则 $R_p(1+R_f/R)=R_f$，于是 $-R_p(1+R_f/R)I_{b+}+R_fI_{b-}=R_f(I_{b-}-I_{b+})$；取绝对值上界即 $R_fI_{os}$。

    **第四步**（输入折算）：除以闭环增益 $|A_v|$，得 $\Delta V_i=V_{os}+(R_f/|A_v|)I_{os}$。

    **结论**：$V_{os}$ 被噪声增益放大，只能靠低失调运放或调零网络解决；$I_{os}$ 项与 $R_f$ 成正比，故精密电路不宜用大阻值反馈电阻，并应使两输入端看到的直流电阻相等。 $\square$

## 例题

!!! example "例 5.1（电阻失配对共模抑制比的限制）"
    基本差动电路取 $R_{f1}/R_1=100$、$R_{f2}/R_2=99$。求理想运放下的 CMRR；若再改用 $\mathrm{CM}=80\,\mathrm{dB}$ 的运放，电路 CMRR 会等于、高于还是低于 $80\,\mathrm{dB}$？

??? note "解答"
    由定理 1.1，$\alpha_1=100$、$\alpha_2=99$，

    $$\mathrm{CMRR}=\frac{101\times99+100\times100}{101\times99-100\times100}=\frac{19999}{1}\approx19999\approx86\,\mathrm{dB}.$$

    外部电阻失配与运放有限 CM 是两个独立误差源。若只是电阻失配而运放理想，CMRR 为 $86\,\mathrm{dB}$；若只是运放有限而其 CM 为 $80\,\mathrm{dB}$ 且电阻比完全匹配，由定理 1.2 电路 CMRR 约为 $80\,\mathrm{dB}$。两者同时存在时误差叠加，实际电路 CMRR 会低于 $80\,\mathrm{dB}$（近似按 $1/\mathrm{CMRR}\approx1/\mathrm{CM}_{\mathrm{运放}}+1/\mathrm{CMRR}_{\mathrm{电阻}}$ 估计约 $76.5\,\mathrm{dB}$），因此不能只取两个数中的较大者。 $\square$

!!! example "例 5.2（三运放仪用放大器的增益与 CMRR）"
    选用 $\mathrm{CM}=80\,\mathrm{dB}$ 的运放组成三运放电路，$R_f/R_1=2$、$R=100\,\mathrm{k\Omega}$，$R_w$ 在 $0.1\sim2\,\mathrm{k\Omega}$ 间调节。求总增益与 CMRR 的范围。

??? note "解答"
    $A_1=1+\dfrac{2R}{R_w}=1+\dfrac{200\,\mathrm{k\Omega}}{R_w}$，故 $A_1$ 在 $2001$ 到 $101$ 之间。总增益 $A=2A_1$ 在 $4002$ 到 $202$ 之间。由定理 2.2，$\mathrm{CMRR}\approx A_1\mathrm{CM}_3=A_1\times10^4$，在 $2.0\times10^7$ 到 $1.01\times10^6$ 之间，即约 $143\,\mathrm{dB}$ 到 $120\,\mathrm{dB}$。 $\square$

!!! example "例 5.3（失调电压与失调电流的输出误差）"
    同相比例电路取 $R=10\,\mathrm{k\Omega}$、$R_f=100\,\mathrm{k\Omega}$，运放 $V_{os}=2\,\mathrm{mV}$、$I_{os}=20\,\mathrm{nA}$。求输出失调电压与输入折算失调；若把 $R_f$ 增大到 $1\,\mathrm{M\Omega}$（保持增益 $11$，并取 $R=100\,\mathrm{k\Omega}$），误差如何变化？

??? note "解答"
    由定理 4.1，$R_p=R\parallel R_f\approx9.09\,\mathrm{k\Omega}$，

    $$\Delta V_o=11\times2\,\mathrm{mV}+100\,\mathrm{k\Omega}\times20\,\mathrm{nA}=22\,\mathrm{mV}+2\,\mathrm{mV}=24\,\mathrm{mV},$$

    输入折算 $\Delta V_i=24\,\mathrm{mV}/11\approx2.18\,\mathrm{mV}$。若取 $R_f=1\,\mathrm{M\Omega}$、$R=100\,\mathrm{k\Omega}$，增益仍为 $11$，但 $R_fI_{os}=20\,\mathrm{mV}$，$\Delta V_o=22+20=42\,\mathrm{mV}$，几乎翻倍。 $\square$

## 习题

1. 基本差动电路取 $\alpha_1=R_{f1}/R_1=100$、$\alpha_2=R_{f2}/R_2=95$。求 CMRR，并用近似式核对。
2. 三运放仪用放大器取 $\mathrm{CM}=80\,\mathrm{dB}$、$R_f/R_1=5$、$R=100\,\mathrm{k\Omega}$、$R_w=1\,\mathrm{k\Omega}$。求总增益与 CMRR；若 $R_w$ 减为 $0.5\,\mathrm{k\Omega}$，结果如何？
3. 同相比例电路取 $A=2\times10^5$、$R=1\,\mathrm{k\Omega}$、$R_f=49\,\mathrm{k\Omega}$，$R_i$ 视为无穷，$V_{os}=1\,\mathrm{mV}$、$I_{os}=10\,\mathrm{nA}$。求闭环增益的相对误差、输出失调电压与输入折算失调。

??? note "习题答案"
    **1.** 精确式：分子 $=101\times95+96\times100=9595+9600=19195$，分母 $=9595-9600=-5$，故 CMRR $=3839\approx71.7\,\mathrm{dB}$。近似式：$\alpha=(100+95)/2=97.5$、$\Delta\alpha=5$，$2\alpha(1+\alpha)/\Delta\alpha=2\times97.5\times98.5/5=3841.5$，与精确值吻合。

    **2.** $A_1=1+2R/R_w=1+200\,\mathrm{k\Omega}/1\,\mathrm{k\Omega}=201$，总增益 $A=5\times201=1005$；$\mathrm{CMRR}\approx A_1\times10^4=2.01\times10^6\approx126\,\mathrm{dB}$。$R_w=0.5\,\mathrm{k\Omega}$ 时 $A_1=401$，$A=2005$，CMRR $\approx4.01\times10^6\approx132\,\mathrm{dB}$；带宽与共模范围会相应变差。

    **3.** 噪声增益 $1+R_f/R=50$，$\delta\approx(1/A)(1+R_f/R)=50/2\times10^5=2.5\times10^{-4}=0.025\%$。输出失调 $\Delta V_o=50\times1\,\mathrm{mV}+49\,\mathrm{k\Omega}\times10\,\mathrm{nA}=50\,\mathrm{mV}+0.49\,\mathrm{mV}=50.49\,\mathrm{mV}$；输入折算 $\Delta V_i=50.49\,\mathrm{mV}/50\approx1.01\,\mathrm{mV}$。

## 相关页面

- 先修：[运算放大电路](opamp.md)、[差分放大电路](differential-amplifier.md)、[反馈放大电路](feedback.md)
- 运放应用：[集成运放应用电路](opamp-applications.md)
- 精度与稳定性：[频率补偿与稳定性](opamp-compensation.md)、[系统函数与频率响应](system-functions.md)
- 本区索引：[模拟电子技术](index.md)
