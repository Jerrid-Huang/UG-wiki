# 留数及其应用

留数是解析函数在孤立奇点处 Laurent 展开中负一次幂的系数。它看起来只是一个局部量，却通过留数定理与整条闭曲线上的积分联系起来：闭路积分等于内部各奇点留数之和乘以 $2\pi\mathrm{i}$。本页介绍留数的定义与计算、用它计算三类实积分，并以辐角原理与 Rouché 定理收尾，展示留数方法在计数零点上的威力。

!!! tip "前置与后续"
    前置：[解析函数的级数表示](series.md)，特别是 Laurent 展开与孤立奇点分类；[复积分与 Cauchy 定理](integration.md)中的积分公式。后续：[保形变换](conformal.md)、[拉普拉斯变换](laplace-transform.md)的反演计算都要用到留数。

## 1. 留数定理

!!! abstract "定义 1.1（留数）"
    设 $a$ 是解析函数 $f$ 的孤立奇点，$f$ 在 $0<|z-a|<\rho$ 内的 Laurent 展开为
    
    $$f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n.$$
    
    系数 $c_{-1}$ 称为 $f$ 在 $a$ 处的**留数**（residue），记作 $\operatorname{Res}[f,a]$ 或 $\operatorname{Res}_{z=a}f(z)$。若 $a$ 是可去奇点，则 $\operatorname{Res}[f,a]=0$。

留数只依赖函数在奇点附近的局部行为。它的重要性来自下面的定理：一个看起来只与 $c_{-1}$ 有关的局部量，竟然决定了函数沿任意包围该奇点的闭曲线的积分。

!!! abstract "定理 1.1（留数定理）"
    设 $f$ 在简单闭曲线 $C$ 的内部除有限个孤立奇点 $a_1,a_2,\dots,a_n$ 外解析，在 $C$ 上解析，则
    
    $$\oint_C f(z)\,\mathrm{d}z=2\pi\mathrm{i}\sum_{k=1}^{n}\operatorname{Res}[f,a_k],$$
    
    其中 $C$ 取逆时针方向。

??? note "证明"
    **要证**：$\oint_C f(z)\,\mathrm{d}z=2\pi\mathrm{i}\sum_{k=1}^{n}\operatorname{Res}[f,a_k]$。

    以每个 $a_k$ 为圆心作足够小的圆 $C_k$，使各圆互不相交且都位于 $C$ 内部。由多连通区域的 Cauchy 定理，沿 $C$ 的积分等于沿各 $C_k$ 的积分之和。在 $C_k$ 内把 $f$ 展开为 Laurent 级数
    
    $$f(z)=\sum_{n=-\infty}^{\infty}c_n^{(k)}(z-a_k)^n.$$
    
    由一致收敛性可逐项积分。对 $n\ne-1$，$(z-a_k)^n$ 有原函数 $\dfrac{(z-a_k)^{n+1}}{n+1}$，沿闭曲线积分等于零；只剩 $n=-1$ 的一项是
    
    $$\oint_{C_k}\frac{c_{-1}^{(k)}}{z-a_k}\,\mathrm{d}z=c_{-1}^{(k)}\cdot2\pi\mathrm{i}=2\pi\mathrm{i}\operatorname{Res}[f,a_k].$$
    
    对 $k$ 求和即得 $\oint_C f(z)\,\mathrm{d}z=2\pi\mathrm{i}\sum_{k=1}^{n}\operatorname{Res}[f,a_k]$。$\square$

若 $C$ 取顺时针方向，则积分等于 $-2\pi\mathrm{i}\sum\operatorname{Res}[f,a_k]$。留数定理把复积分的计算化归为求若干留数，这是本章方法的核心。

## 2. 留数的计算

直接按定义求 $c_{-1}$ 需要作 Laurent 展开。对极点，有更简便的公式。

!!! abstract "定理 2.1（简单极点的留数）"
    若 $a$ 是 $f$ 的**一阶极点**（简单极点，即 Laurent 展开的主部只有 $\dfrac{c_{-1}}{z-a}$ 一项），则
    
    $$\operatorname{Res}[f,a]=\lim_{z\to a}(z-a)f(z).$$
    
    特别地，若 $f(z)=\dfrac{P(z)}{Q(z)}$，$P,Q$ 在 $a$ 解析，$P(a)\ne0$，$Q(a)=0$，$Q'(a)\ne0$，则
    
    $$\operatorname{Res}[f,a]=\frac{P(a)}{Q'(a)}.$$

??? note "证明"
    **要证**：$\operatorname{Res}[f,a]=\lim_{z\to a}(z-a)f(z)$；当 $f=P/Q$ 且 $P(a)\ne0$、$Q(a)=0$、$Q'(a)\ne0$ 时，同一极限等于 $P(a)/Q'(a)$。

    若 $a$ 是简单极点，$f$ 在 $a$ 附近的 Laurent 展开为
    
    $$f(z)=\frac{c_{-1}}{z-a}+c_0+c_1(z-a)+\cdots.$$
    
    两边乘以 $z-a$ 得 $(z-a)f(z)=c_{-1}+c_0(z-a)+\cdots$，令 $z\to a$ 即得 $c_{-1}=\lim_{z\to a}(z-a)f(z)$。
    
    对 $f=P/Q$，由 $Q(a)=0$、$Q'(a)\ne0$ 知 $a$ 是 $Q$ 的一阶零点，也是 $f$ 的简单极点。于是
    
    $$\operatorname{Res}[f,a]=\lim_{z\to a}\frac{(z-a)P(z)}{Q(z)}=\lim_{z\to a}\frac{P(z)}{\dfrac{Q(z)-Q(a)}{z-a}}=\frac{P(a)}{Q'(a)}.$$
    
    $\square$

!!! abstract "定理 2.2（$m$ 阶极点的留数）"
    若 $a$ 是 $f$ 的 **$m$ 阶极点**（$m\ge1$，即主部为 $\sum_{k=1}^{m}\dfrac{c_{-k}}{(z-a)^k}$ 且 $c_{-m}\ne0$），则
    
    $$\operatorname{Res}[f,a]=\frac{1}{(m-1)!}\lim_{z\to a}\frac{\mathrm{d}^{m-1}}{\mathrm{d}z^{m-1}}\bigl[(z-a)^m f(z)\bigr].$$
    
    当 $m=1$ 时退化为定理 2.1 的第一式。

??? note "证明"
    **要证**：$\operatorname{Res}[f,a]=\dfrac{1}{(m-1)!}\lim_{z\to a}\dfrac{\mathrm{d}^{m-1}}{\mathrm{d}z^{m-1}}\bigl[(z-a)^m f(z)\bigr]$。

    由 $m$ 阶极点的定义，$f$ 的 Laurent 展开为
    
    $$f(z)=\frac{c_{-m}}{(z-a)^m}+\cdots+\frac{c_{-1}}{z-a}+c_0+c_1(z-a)+\cdots.$$
    
    两边乘以 $(z-a)^m$，得
    
    $$(z-a)^m f(z)=c_{-m}+c_{-m+1}(z-a)+\cdots+c_{-1}(z-a)^{m-1}+c_0(z-a)^m+\cdots.$$
    
    这是 $z-a$ 的幂级数，$c_{-1}$ 出现在 $(z-a)^{m-1}$ 的系数位置。对上式求 $m-1$ 阶导数并令 $z\to a$，高于 $m-1$ 次的项消失，低于 $m-1$ 次的项求导后为零，只剩 $(m-1)!c_{-1}$，故公式成立。$\square$

!!! example "例 2.1"
    求 $f(z)=\dfrac{\mathrm{e}^z}{z^2+1}$ 在 $z=\mathrm{i}$ 处的留数，以及 $g(z)=\dfrac{z+1}{z^2-2z}$ 在 $z=0$ 处的留数。

??? note "解答"
    $z=\mathrm{i}$ 是 $z^2+1$ 的一阶零点，$\mathrm{e}^{\mathrm{i}}\ne0$，故为 $f$ 的简单极点。由定理 2.1 的第二式，
    
    $$\operatorname{Res}[f,\mathrm{i}]=\frac{\mathrm{e}^{\mathrm{i}}}{(z^2+1)'\big|_{z=\mathrm{i}}}=\frac{\mathrm{e}^{\mathrm{i}}}{2\mathrm{i}}=-\frac{\mathrm{i}\mathrm{e}^{\mathrm{i}}}{2}.$$
    
    $g(z)=\dfrac{z+1}{z(z-2)}$，$z=0$ 是简单极点，故
    
    $$\operatorname{Res}[g,0]=\lim_{z\to0}z\cdot\frac{z+1}{z(z-2)}=\lim_{z\to0}\frac{z+1}{z-2}=-\frac12.$$

对无穷远点，定义 $\operatorname{Res}[f,\infty]=-c_{-1}$，其中 $c_{-1}$ 是 $f$ 在 $\infty$ 附近展开式 $f(z)=\sum c_n z^n$ 中 $z^{-1}$ 的系数。可以证明：若 $f$ 在扩充复平面上只有有限个奇点，则**所有留数之和为零**（包括无穷远点的留数）。这个结论常用于把求 $\infty$ 留数转化为求有限点留数之和的相反数。

## 3. 用留数计算实积分

留数方法最典型的应用是计算实积分。基本思路是：把实积分补成复平面上的闭路积分，用留数定理算出闭路积分，再证明补上的部分在极限中消失。常用的辅助引理有：

- **小圆弧引理**：若 $f$ 在 $a$ 的邻域内连续且 $(z-a)f(z)\to0$（$z\to a$），则沿以 $a$ 为圆心、半径 $\rho\to0$ 的小圆弧积分趋于零；
- **大圆弧引理**：若 $|z|\to\infty$ 时 $zf(z)\to0$，则沿上半平面大圆弧的积分趋于零；
- **Jordan 引理**：若 $|z|\to\infty$ 时 $f(z)\to0$，则对 $\lambda>0$，$\int_{C_R}\mathrm{e}^{\mathrm{i}\lambda z}f(z)\,\mathrm{d}z\to0$（$C_R$ 为上半平面大圆弧）。

!!! abstract "定理 3.1（有理函数在实轴上的积分）"
    设 $f(z)=\dfrac{P(z)}{Q(z)}$ 是有理函数，$Q(z)$ 在实轴上没有零点，且 $\deg Q\ge\deg P+2$，则
    
    $$\int_{-\infty}^{+\infty}f(x)\,\mathrm{d}x=2\pi\mathrm{i}\sum_{\operatorname{Im}a_k>0}\operatorname{Res}[f,a_k],$$
    
    即积分等于上半平面内各奇点留数之和的 $2\pi\mathrm{i}$ 倍。

??? note "证明"
    **要证**：$\int_{-\infty}^{+\infty}f(x)\,\mathrm{d}x=2\pi\mathrm{i}\sum_{\operatorname{Im}a_k>0}\operatorname{Res}[f,a_k]$，即当 $R\to\infty$ 时大圆弧 $C_R$ 上的积分消失。

    取上半平面大圆盘边界 $C=[-R,R]\cup C_R$（$C_R$ 为上半圆周）。当 $R$ 足够大时，上半平面内的全部奇点都落在 $C$ 内部，由留数定理
    
    $$\int_{-R}^{R}f(x)\,\mathrm{d}x+\int_{C_R}f(z)\,\mathrm{d}z=2\pi\mathrm{i}\sum_{\operatorname{Im}a_k>0}\operatorname{Res}[f,a_k].$$
    
    因 $\deg Q\ge\deg P+2$，存在常数 $M$ 使 $|f(z)|\le M/|z|^2$（$|z|$ 充分大）。于是
    
    $$\left|\int_{C_R}f(z)\,\mathrm{d}z\right|\le\frac{M}{R^2}\cdot\pi R=\frac{\pi M}{R}\longrightarrow0\qquad(R\to\infty).$$
    
    令 $R\to\infty$，大圆弧上的积分趋于零，实轴上的积分趋于 $\int_{-\infty}^{+\infty}f(x)\,\mathrm{d}x$，故 $\int_{-\infty}^{+\infty}f(x)\,\mathrm{d}x=2\pi\mathrm{i}\sum_{\operatorname{Im}a_k>0}\operatorname{Res}[f,a_k]$。$\square$

!!! abstract "定理 3.2（三角函数有理式的积分）"
    设 $R(\cos\theta,\sin\theta)$ 是 $\cos\theta,\sin\theta$ 的有理函数，在 $0\le\theta\le2\pi$ 上连续，则
    
    $$\int_0^{2\pi}R(\cos\theta,\sin\theta)\,\mathrm{d}\theta=2\pi\sum_{|a_k|<1}\operatorname{Res}\left[\frac{1}{z}R\left(\frac{z+z^{-1}}{2},\frac{z-z^{-1}}{2\mathrm{i}}\right),a_k\right],$$
    
    其中 $a_k$ 是单位圆内的奇点。

??? note "推导"
    **目标**：把 $\int_0^{2\pi}R(\cos\theta,\sin\theta)\,\mathrm{d}\theta$ 化成单位圆周 $|z|=1$ 上的复积分，再用留数定理算出它的值。

    令 $z=\mathrm{e}^{\mathrm{i}\theta}$，$0\le\theta\le2\pi$，则 $\mathrm{d}z=\mathrm{i}\mathrm{e}^{\mathrm{i}\theta}\,\mathrm{d}\theta=\mathrm{i}z\,\mathrm{d}\theta$，且
    
    $$\cos\theta=\frac{z+z^{-1}}{2},\qquad \sin\theta=\frac{z-z^{-1}}{2\mathrm{i}},\qquad \mathrm{d}\theta=\frac{\mathrm{d}z}{\mathrm{i}z}.$$
    
    代入后积分化为
    
    $$\int_0^{2\pi}R(\cos\theta,\sin\theta)\,\mathrm{d}\theta=\frac{1}{\mathrm{i}}\oint_{|z|=1}\frac{1}{z}R\left(\frac{z+z^{-1}}{2},\frac{z-z^{-1}}{2\mathrm{i}}\right)\mathrm{d}z,$$
    
    再对单位圆内的奇点应用留数定理，注意 $\dfrac{1}{\mathrm{i}}\cdot2\pi\mathrm{i}=2\pi$，即得 $\int_0^{2\pi}R(\cos\theta,\sin\theta)\,\mathrm{d}\theta=2\pi\sum_{|a_k|<1}\operatorname{Res}\left[\frac{1}{z}R\left(\frac{z+z^{-1}}{2},\frac{z-z^{-1}}{2\mathrm{i}}\right),a_k\right]$。$\square$

!!! example "例 3.1"
    计算 $\displaystyle\int_0^{2\pi}\frac{\mathrm{d}\theta}{a+b\cos\theta}$，其中 $a>|b|\ge0$（$b=0$ 时结果为 $2\pi/a$，以下设 $b\ne0$）。

??? note "解答"
    令 $z=\mathrm{e}^{\mathrm{i}\theta}$，$\cos\theta=\dfrac{z+z^{-1}}{2}$，$\mathrm{d}\theta=\dfrac{\mathrm{d}z}{\mathrm{i}z}$，则
    
    $$\int_0^{2\pi}\frac{\mathrm{d}\theta}{a+b\cos\theta}=\oint_{|z|=1}\frac{2\,\mathrm{d}z}{\mathrm{i}(2az+bz^2+b)}=\frac{2}{\mathrm{i}}\oint_{|z|=1}\frac{\mathrm{d}z}{bz^2+2az+b}.$$
    
    分母的两根为 $z_{1,2}=\dfrac{-a\pm\sqrt{a^2-b^2}}{b}$，仅 $z_1=\dfrac{-a+\sqrt{a^2-b^2}}{b}$ 在单位圆内（因为 $|z_1z_2|=1$ 且 $|z_2|>1$）。由留数定理，积分等于 $\dfrac{2}{\mathrm{i}}\cdot2\pi\mathrm{i}\operatorname{Res}\left[\dfrac{1}{bz^2+2az+b},z_1\right]$。在简单极点 $z_1$ 处留数为 $\dfrac{1}{2bz_1+2a}=\dfrac{1}{2\sqrt{a^2-b^2}}$，故积分值为
    
    $$\frac{2}{\mathrm{i}}\cdot2\pi\mathrm{i}\cdot\frac{1}{2\sqrt{a^2-b^2}}=\frac{2\pi}{\sqrt{a^2-b^2}}.$$

!!! example "例 3.2"
    计算 $\displaystyle\int_{-\infty}^{+\infty}\frac{\mathrm{d}x}{(1+x^2)^2}$。

??? note "解答"
    $f(z)=\dfrac{1}{(1+z^2)^2}=\dfrac{1}{(z-\mathrm{i})^2(z+\mathrm{i})^2}$ 在上半平面只有一个二阶极点 $z=\mathrm{i}$。由定理 2.2（$m=2$），
    
    $$\operatorname{Res}[f,\mathrm{i}]=\lim_{z\to\mathrm{i}}\frac{\mathrm{d}}{\mathrm{d}z}\left[\frac{1}{(z+\mathrm{i})^2}\right]=\lim_{z\to\mathrm{i}}\frac{-2}{(z+\mathrm{i})^3}=\frac{-2}{(2\mathrm{i})^3}=\frac{-2}{-8\mathrm{i}}=\frac{1}{4\mathrm{i}}.$$
    
    故积分 $=2\pi\mathrm{i}\cdot\dfrac{1}{4\mathrm{i}}=\dfrac{\pi}{2}$。

## 4. 辐角原理与 Rouché 定理

!!! abstract "定理 4.1（辐角原理）"
    设 $f$ 在简单闭曲线 $C$ 的内部除有限个极点外解析，在 $C$ 上解析且无零点、无极点，$C$ 内部有 $Z$ 个零点（按重数计）与 $P$ 个极点（按阶数计），则
    
    $$\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f'(z)}{f(z)}\,\mathrm{d}z=Z-P.$$
    
    特别地，若 $f$ 在 $C$ 内解析且无极点，则右端为 $C$ 内零点的个数（按重数计）。

??? note "证明"
    **要证**：$\dfrac{1}{2\pi\mathrm{i}}\oint_C\dfrac{f'(z)}{f(z)}\,\mathrm{d}z=Z-P$，即 $f'/f$ 在 $m$ 阶零点处的留数为 $m$、在 $p$ 阶极点处的留数为 $-p$。

    只需考察 $f'/f$ 在各零点与极点处的留数。若 $a$ 是 $f$ 的 $m$ 阶零点，则 $f(z)=(z-a)^m g(z)$，$g$ 在 $a$ 解析且 $g(a)\ne0$。于是
    
    $$\frac{f'(z)}{f(z)}=\frac{m(z-a)^{m-1}g(z)+(z-a)^m g'(z)}{(z-a)^m g(z)}=\frac{m}{z-a}+\frac{g'(z)}{g(z)},$$
    
    后一项在 $a$ 解析，故 $\operatorname{Res}[f'/f,a]=m$。同理，若 $a$ 是 $f$ 的 $p$ 阶极点，$f(z)=(z-a)^{-p}g(z)$，则
    
    $$\frac{f'(z)}{f(z)}=\frac{-p}{z-a}+\frac{g'(z)}{g(z)},$$
    
    留数为 $-p$。对 $C$ 内所有零点与极点求和，由留数定理得 $Z-P$。$\square$

辐角原理的几何意义是：当 $z$ 沿 $C$ 绕行一周时，$f(z)$ 的辐角改变量等于 $2\pi(Z-P)$，即曲线 $f(C)$ 绕原点转动的圈数。因此只要数一数像曲线绕原点的圈数，就能知道内部零点的个数。

!!! abstract "定理 4.2（Rouché 定理）"
    设 $f$ 与 $g$ 在简单闭曲线 $C$ 的内部及 $C$ 上解析，且在 $C$ 上有
    
    $$|g(z)|<|f(z)|,$$
    
    则 $f$ 与 $f+g$ 在 $C$ 内的零点个数（按重数计）相同。

??? note "证明"
    **要证**：$f$ 与 $f+g$ 在 $C$ 内的零点个数（按重数计）相同。

    对 $t\in[0,1]$，令 $f_t(z)=f(z)+tg(z)$。由 $|g|<|f|$ 知在 $C$ 上 $|tg|<|f|$，故 $f_t$ 在 $C$ 上无零点。设 $N(t)$ 为 $f_t$ 在 $C$ 内的零点个数，由辐角原理
    
    $$N(t)=\frac{1}{2\pi\mathrm{i}}\oint_C\frac{f_t'(z)}{f_t(z)}\,\mathrm{d}z.$$
    
    被积函数关于 $t$ 连续，且 $f_t$ 在 $C$ 上无零点保证分母不为零，故 $N(t)$ 关于 $t$ 连续。但 $N(t)$ 只取整数值，连续函数若只取整数值必为常数，于是 $N(0)=N(1)$，即 $f$ 与 $f+g$ 在 $C$ 内零点个数相同。$\square$

!!! example "例 4.1"
    证明方程 $z^5+3z+1=0$ 在单位圆 $|z|<1$ 内恰有一个根。

??? note "解答"
    取 $f(z)=3z$，$g(z)=z^5+1$。在 $|z|=1$ 上，
    
    $$|g(z)|\le|z|^5+1=2<3=|f(z)|.$$
    
    由 Rouché 定理，$f+g=z^5+3z+1$ 与 $f=3z$ 在 $|z|<1$ 内的零点个数相同。$3z$ 恰有一个零点 $z=0$，故原方程在单位圆内恰有一个根。

## 习题

1. 求 $\dfrac{\mathrm{e}^z-1}{z^3}$ 在 $z=0$ 处的留数。
2. 计算 $\displaystyle\int_0^{2\pi}\frac{\mathrm{d}\theta}{5+4\sin\theta}$。
3. 计算 $\displaystyle\int_{-\infty}^{+\infty}\frac{\cos x}{x^2+1}\,\mathrm{d}x$。
4. 证明方程 $z^7-4z^3+z-1=0$ 在单位圆内恰有三个根（按重数计）。

??? note "习题答案"
    **1.** $\dfrac{\mathrm{e}^z-1}{z^3}=\dfrac{1}{z^2}+\dfrac{1}{2z}+\dfrac16+\cdots$，故留数为 $\dfrac12$。
    
    **2.** 令 $z=\mathrm{e}^{\mathrm{i}\theta}$，$\sin\theta=\dfrac{z-z^{-1}}{2\mathrm{i}}$，$\mathrm{d}\theta=\dfrac{\mathrm{d}z}{\mathrm{i}z}$，积分化为 $2\displaystyle\oint_{|z|=1}\dfrac{\mathrm{d}z}{4z^2+10\mathrm{i}z-4}$。分母两根为 $-\mathrm{i}/2$ 与 $-2\mathrm{i}$，仅 $-\mathrm{i}/2$ 在单位圆内；在该点的留数为 $\dfrac{1}{8z+10\mathrm{i}}\Big|_{z=-\mathrm{i}/2}=\dfrac{1}{6\mathrm{i}}$。故积分为 $2\cdot2\pi\mathrm{i}\cdot\dfrac{1}{6\mathrm{i}}=\dfrac{2\pi}{3}$。
    
    **3.** 考虑 $f(z)=\dfrac{\mathrm{e}^{\mathrm{i}z}}{z^2+1}$，上半平面奇点 $z=\mathrm{i}$，留数为 $\dfrac{\mathrm{e}^{-1}}{2\mathrm{i}}$。由 Jordan 引理大圆弧积分为零，故 $\displaystyle\int_{-\infty}^{+\infty}\frac{\cos x}{x^2+1}\,\mathrm{d}x=\operatorname{Re}(2\pi\mathrm{i}\cdot\frac{\mathrm{e}^{-1}}{2\mathrm{i}})=\frac{\pi}{\mathrm{e}}$。
    
    **4.** 取 $f(z)=-4z^3$，$g(z)=z^7+z-1$。在 $|z|=1$ 上，$|g(z)|\le1+1+1=3<4=|f(z)|$。由 Rouché 定理，$f+g$ 与 $-4z^3$ 在 $|z|<1$ 内零点数相同，均为 $3$ 个（按重数计）。

## 相关页面

- 先修：[解析函数的级数表示](series.md)、[复积分与 Cauchy 定理](integration.md)
- 后续：[保形变换](conformal.md)、[拉普拉斯变换](laplace-transform.md)
- 应用：[特殊函数](special-functions.md)、[积分变换方法与 Green 函数](integral-transform.md)

## 教材出处

教材：*数学物理方法*（严镇军，中国科学技术大学出版社），第 5 章“留数及其应用”，PDF p.161–200。