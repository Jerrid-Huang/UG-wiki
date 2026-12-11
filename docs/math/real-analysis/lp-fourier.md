# L^p 空间与 Fourier 变换

「平均意义下」的收敛需要一个完备空间来安置极限，而平均的度量方式是积分：$\lVert f\rVert_p=\big(\int\lvert f\rvert^{p}\big)^{1/p}$。本页先定义 $L^{p}$ 空间，用 Hölder 与 Minkowski 不等式证明它是赋范空间，再用 Riesz–Fischer 定理证明它完备。有了完备性，Fourier 变换才能从 $L^{1}$ 上的积分延拓成 $L^{2}$ 上的酉算子，即 Plancherel 定理。

!!! tip "前置与后续"
    - 前置：[测度与积分](measure-integral.md) 中的可测函数、单调收敛与控制收敛定理、Fubini 定理（本页的证明反复要用），以及[函数列与度量空间](lebl-function-sequences.md) 中的 Cauchy 列与完备性。
    - 后续：[积分变换方法与 Green 函数](../math-physics/integral-transform.md) 中 $\omega$ 约定的 Fourier 变换与反演公式、[Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md) 中的正交展开；概率论中的 $L^{2}$ 观点见[鞅论](../probability/martingale.md)。

## 1. L^p 空间与范数

$\int\lvert f\rvert^{p}$ 只看见函数在零测集以外的值，因此「$f=0$」在 $L^{p}$ 中必须理解为「几乎处处为零」，否则会出现范数为零、而函数在积分意义下并不可忽略的矛盾。把几乎处处相等的函数粘成同一个等价类，范数公理才能成立。

!!! abstract "定义 1.1（$L^{p}$ 空间与本质有界）"
    设 $(X,\mathcal{M},\mu)$ 为测度空间，$1\le p<\infty$。令 $\lVert f\rVert_p=\Big(\displaystyle\int_X\lvert f\rvert^{p}\,d\mu\Big)^{1/p}$，$L^{p}(\mu)=\{f\text{ 可测}:\lVert f\rVert_p<\infty\}$，并把几乎处处相等的函数视为同一元素。对 $p=\infty$ 令
    
    $$\lVert f\rVert_\infty=\inf\{M\ge0:\mu(\{\lvert f\rvert>M\})=0\},$$
    
    称为 $f$ 的**本质上界**（essential supremum），$L^{\infty}(\mu)=\{f:\lVert f\rVert_\infty<\infty\}$。

!!! abstract "命题 1.1（Chebyshev 不等式）"
    设 $1\le p<\infty$，$f\in L^{p}(\mu)$。则对每个 $\lambda>0$ 有 $\mu(\{\lvert f\rvert>\lambda\})\le\lambda^{-p}\displaystyle\int\lvert f\rvert^{p}\,d\mu=\lambda^{-p}\lVert f\rVert_p^{p}$。

??? note "证明"
    **要证**：$f$ 的分布函数被 $L^{p}$ 范数控制。
    
    **已知**：积分的单调性（第 1 页定义 3.2）；$\mu(\{\lvert f\rvert>\lambda\})>0$ 时该集合上的积分不小于 $\lambda^{p}$ 乘其测度。
    
    **第一步（只在坏集上积分）**：$\lVert f\rVert_p^{p}=\int\lvert f\rvert^{p}\ge\int_{\{\lvert f\rvert>\lambda\}}\lvert f\rvert^{p}\ge\lambda^{p}\mu(\{\lvert f\rvert>\lambda\})$。
    
    **第二步（移项）**：两边除以 $\lambda^{p}>0$ 即得。
    
    **结论**：$L^{p}$ 中的小范数蕴含分布函数的小尾巴，这是 $L^{p}$ 收敛到依测度收敛的桥梁。$\square$

## 2. Hölder 与 Minkowski 不等式

两个函数的乘积能否积分，取决于它们分别落在哪两个 $L^{p}$ 中；和的范数是否受控，取决于范数是否满足三角不等式。这两个问题分别由 Hölder 与 Minkowski 不等式回答，源头都是 Young 不等式。

!!! abstract "引理 2.1（Young 不等式）"
    设 $1<p<\infty$、$1/p+1/q=1$，$a,b\ge0$。则 $ab\le\dfrac{a^{p}}{p}+\dfrac{b^{q}}{q}$，等号当且仅当 $a^{p}=b^{q}$。

??? note "证明"
    **要证**：乘积被两个幂次之和控制。
    
    **已知**：$\ln$ 在 $(0,\infty)$ 上严格凹（$\ln''x=-1/x^{2}<0$）；凹性即 $\ln(tu+(1-t)v)\ge t\ln u+(1-t)\ln v$。
    
    **第一步（分离退化情形）**：若 $a=0$ 或 $b=0$ 两边都为 $0$，结论成立；以下设 $a,b>0$。
    
    **第二步（对 $\ln$ 用凹性）**：取 $t=1/p$、$u=a^{p}$、$v=b^{q}$，则
    
    $$\ln\Big(\frac{a^{p}}{p}+\frac{b^{q}}{q}\Big)\ge\frac1p\ln a^{p}+\frac1q\ln b^{q}=\ln a+\ln b=\ln(ab).$$
    
    **第三步（取指数）**：$\exp$ 单调递增，故 $ab\le a^{p}/p+b^{q}/q$；凹性严格且 $u\neq v$ 时取严格不等号，即等号只在 $a^{p}=b^{q}$ 时成立。
    
    **结论**：Young 不等式成立，它把乘积换成幂次之和，这正是 Hölder 证明中「逐点估计再积分」的那一步。$\square$

!!! abstract "定理 2.1（Hölder 不等式）"
    设 $1\le p,q\le\infty$、$1/p+1/q=1$（称 $q$ 为 $p$ 的**共轭指数**）。若 $f\in L^{p}$、$g\in L^{q}$，则 $fg\in L^{1}$ 且 $\lVert fg\rVert_1\le\lVert f\rVert_p\lVert g\rVert_q$。

??? note "证明"
    **要证**：$\int\lvert fg\rvert\le\lVert f\rVert_p\lVert g\rVert_q$。
    
    **已知**：引理 2.1（Young）；积分的线性与单调性（第 1 页定义 3.2）；$q=\infty$ 时 $\lvert fg\rvert\le\lVert g\rVert_\infty\lvert f\rvert$ 几乎处处成立（本质上界的定义）。
    
    **第一步（$p=1$ 或 $q=1$）**：若 $p=1$（此时 $q=\infty$），由 $\lVert g\rVert_\infty$ 的定义得 $\lvert fg\rvert\le\lVert g\rVert_\infty\lvert f\rvert$ 几乎处处，积分即得 $\lVert fg\rVert_1\le\lVert f\rVert_1\lVert g\rVert_\infty$；若 $q=1$ 则把 $f$ 与 $g$ 的角色对调，结论相同。
    
    **第二步（归一化）**：设 $1<p<\infty$、$\lVert f\rVert_p=\lVert g\rVert_q=1$。对每点取 $a=\lvert f(x)\rvert$、$b=\lvert g(x)\rvert$ 用引理 2.1 并积分，得
    
    $$\int\lvert fg\rvert\le\frac{1}{p}\int\lvert f\rvert^{p}+\frac{1}{q}\int\lvert g\rvert^{q}=\frac1p+\frac1q=1.$$
    
    **第三步（齐次性还原一般情形）**：若 $\lVert f\rVert_p$ 或 $\lVert g\rVert_q$ 为零则 $fg=0$ 几乎处处；否则对 $f/\lVert f\rVert_p$、$g/\lVert g\rVert_q$ 用第二步，乘回即得一般形式。
    
    **结论**：Hölder 不等式成立；$p=q=2$ 时即 Cauchy–Schwarz 不等式。$\square$

!!! abstract "定理 2.2（Minkowski 不等式）"
    设 $1\le p\le\infty$，$f,g\in L^{p}$。则 $\lVert f+g\rVert_p\le\lVert f\rVert_p+\lVert g\rVert_p$；从而 $L^{p}$ 对加法封闭，$\lVert\cdot\rVert_p$ 是范数。

??? note "证明"
    **要证**：三角不等式。
    
    **已知**：定理 2.1（Hölder，共轭指数 $q=p/(p-1)$）；$\lVert\cdot\rVert_p$ 的齐次性与 $\lVert f\rVert_p=0\iff f=0$ 几乎处处；积分的单调性。
    
    **第一步（$p=1$ 与 $p=\infty$）**：$p=1$ 时由逐点不等式 $\lvert f+g\rvert\le\lvert f\rvert+\lvert g\rvert$ 积分即得；$p=\infty$ 时几乎处处取上界即得。以下设 $1<p<\infty$。
    
    **第二步（拆成两项）**：由凸性 $\lvert f+g\rvert^{p}\le2^{p-1}(\lvert f\rvert^{p}+\lvert g\rvert^{p})$ 知 $f+g\in L^{p}$，且
    
    $$\int\lvert f+g\rvert^{p}\le\int\lvert f\rvert\lvert f+g\rvert^{p-1}+\int\lvert g\rvert\lvert f+g\rvert^{p-1}.$$
    
    **第三步（对每项用 Hölder）**：$\lvert f+g\rvert^{p-1}\in L^{q}$，其 $L^{q}$ 范数为 $\big(\int\lvert f+g\rvert^{p}\big)^{1/q}$，故右端不超过 $\big(\lVert f\rVert_p+\lVert g\rVert_p\big)\big(\int\lvert f+g\rvert^{p}\big)^{1/q}$。
    
    **第四步（约去公因子）**：若 $\int\lvert f+g\rvert^{p}=0$，则左端 $\lVert f+g\rVert_p=0$，不等式自动成立；否则两边除以 $\big(\int\lvert f+g\rvert^{p}\big)^{1/q}$，用 $1-1/q=1/p$ 得 $\lVert f+g\rVert_p\le\lVert f\rVert_p+\lVert g\rVert_p$。
    
    **结论**：三角不等式成立，配合齐次性与「范数为零即几乎处处为零」，$\lVert\cdot\rVert_p$ 是 $L^{p}$ 上的范数。$\square$

当 $\mu(X)<\infty$ 时，Hölder 还给出嵌套 $L^{q}\subset L^{p}$（$p<q$）与 $\lVert f\rVert_p\le\mu(X)^{1/p-1/q}\lVert f\rVert_q$：对 $\lvert f\rvert^{p}$ 与 $1$ 用指数 $q/p$ 及其共轭指数即可。测度无穷时嵌套失效，例如 $1/(1+\lvert x\rvert)\in L^{2}(\mathbb{R})\setminus L^{1}(\mathbb{R})$，而 $\lvert x\rvert^{-1/2}\mathbf{1}_{[-1,1]}\in L^{1}\setminus L^{2}$。

## 3. 完备性与收敛

$L^{p}$ 的价值在于 Cauchy 列一定收敛——这正是 Riemann 可积函数空间做不到的：Riemann 可积函数在 $L^{1}$ 范数下的极限可以不再是 Riemann 可积的。证明的思路是：先沿子列把范数差求和，用单调收敛定理得到一个几乎处处有限的「总管函数」，再用控制收敛定理把范数差压到零。

!!! abstract "定理 3.1（Riesz–Fischer 完备性定理）"
    设 $1\le p\le\infty$，则 $L^{p}(\mu)$ 是 Banach 空间：每个 $L^{p}$ 中的 Cauchy 列都收敛于某个 $f\in L^{p}$。$p=2$ 时它是 Hilbert 空间。

??? note "证明"
    **要证**：Cauchy 列在 $L^{p}$ 中收敛。以下设 $1\le p<\infty$；$p=\infty$ 时把证明中所有积分估计换成本质上界的估计，逐步对应。
    
    **已知**：定理 2.2（Minkowski，$L^{p}$ 是赋范空间）；单调收敛定理与控制收敛定理（第 1 页定理 3.1、4.1）；命题 1.1（Chebyshev）并非必需，但第 1 页命题 2.2 给出极限可测。
    
    **第一步（抽子列并求和）**：取子列使 $\lVert f_{n_{k+1}}-f_{n_k}\rVert_p<2^{-k}$，令 $g=\sum_{k}\lvert f_{n_{k+1}}-f_{n_k}\rvert$。由 Minkowski 不等式，$\lVert g\rVert_p\le\sum_k2^{-k}=1$，故 $g<\infty$ 几乎处处。
    
    **第二步（几乎处处收敛）**：$f_{n_k}=f_{n_1}+\sum_{j<k}(f_{n_{j+1}}-f_{n_j})$，其绝对值被 $\lvert f_{n_1}\rvert+g$ 控制，而 $g<\infty$ 几乎处处，故部分和几乎处处绝对收敛，即存在可测 $f$ 使 $f_{n_k}\to f$ 几乎处处，且 $\lvert f\rvert\le\lvert f_{n_1}\rvert+g$ 几乎处处。
    
    **第三步（子列 $L^{p}$ 收敛）**：由 $\lvert f_{n_k}\rvert\le\lvert f_{n_1}\rvert+g$ 与 $\lvert f\rvert\le\lvert f_{n_1}\rvert+g$ 得 $\lvert f_{n_k}-f\rvert^{p}\le2^{p}\big(\lvert f_{n_1}\rvert+g\big)^{p}$，右端可积（$\lvert f_{n_1}\rvert+g\in L^{p}$，用定理 2.2），由控制收敛定理得 $\lVert f_{n_k}-f\rVert_p^{p}=\int\lvert f_{n_k}-f\rvert^{p}\to0$，特别 $f\in L^{p}$。
    
    **第四步（整列收敛）**：给定 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $\lVert f_n-f_m\rVert_p<\varepsilon$；固定 $k$ 充分大使 $n_k\ge N$ 且 $\lVert f_{n_k}-f\rVert_p<\varepsilon$，则由三角不等式 $n\ge N$ 时 $\lVert f_n-f\rVert_p<2\varepsilon$。
    
    **结论**：$L^{p}$ 完备，极限唯一到几乎处处相等。$\square$

!!! abstract "命题 3.1（$L^{p}$ 收敛强于依测度收敛）"
    若 $f_n\to f$ 于 $L^{p}$（$1\le p<\infty$），则 $f_n\to f$ 依测度，且存在子列几乎处处收敛。逆命题不成立。

??? note "证明"
    **要证**：$L^{p}$ 收敛推出依测度收敛与子列几乎处处收敛。
    
    **已知**：命题 1.1（Chebyshev）；第 1 页命题 4.1（依测度收敛可抽子列几乎处处收敛）。
    
    **第一步（Chebyshev）**：$\mu(\{\lvert f_n-f\rvert>\varepsilon\})\le\varepsilon^{-p}\lVert f_n-f\rVert_p^{p}\to0$，故依测度收敛。
    
    **第二步（抽子列）**：由第 1 页命题 4.1(a)，依测度收敛的序列有几乎处处收敛的子列。
    
    **结论**：三种收敛的强弱关系是 $L^{p}\Rightarrow$ 依测度 $\Rightarrow$ 子列几乎处处；反例 $f_n=n^{1/p}\mathbf{1}_{(0,1/n)}$ 依测度收敛而 $\lVert f_n\rVert_p=1$ 不收敛到 $0$。$\square$

$L^{p}$ 的对偶空间也有统一的描述：当 $1<p<\infty$ 时每个有界线性泛函都形如 $f\mapsto\int fg\,d\mu$，其中 $g\in L^{q}$ 且共轭指数 $q$ 唯一，即 $(L^{p})^{*}\cong L^{q}$；$p=1$ 时对偶是 $L^{\infty}$（在 $\sigma$-有限情形），而 $(L^{\infty})^{*}$ 严格大于 $L^{1}$。特别地 $L^{2}$ 与自身对偶，这使 $L^{2}$ 上的 Fourier 变换可以用内积来表述。

## 4. Fourier 变换与基本性质

Fourier 变换把一个函数按频率 $\xi$ 分解：$\hat f(\xi)$ 是 $f$ 与复指数波 $e^{2\pi ix\xi}$ 的内积。本页采用无系数的频率约定，使 Plancherel 定理不带 $2\pi$ 因子；与[积分变换](../math-physics/integral-transform.md) 的 $\omega$ 约定相差 $\xi=\omega/2\pi$。

!!! abstract "定义 4.1（Fourier 变换）"
    设 $f\in L^{1}(\mathbb{R})$，称 $\hat f(\xi)=\displaystyle\int_{\mathbb{R}}f(x)e^{-2\pi ix\xi}\,dx$ 为 $f$ 的 **Fourier 变换**；相应地 $\check g(x)=\int_{\mathbb{R}}g(\xi)e^{2\pi ix\xi}\,d\xi$ 称**逆变换**。

!!! abstract "命题 4.1（基本性质）"
    设 $f,g\in L^{1}$，下表各式的右端存在：
    
    | 运算 | 变换 |
    | :--- | :--- |
    | 平移 $f(x-a)$ | $e^{-2\pi ia\xi}\hat f(\xi)$ |
    | 调制 $e^{2\pi ibx}f(x)$ | $\hat f(\xi-b)$ |
    | 伸缩 $f(cx)$，$c>0$ | $c^{-1}\hat f(\xi/c)$ |
    | 导数 $f'$（$f$ 绝对连续且 $f'\in L^{1}$） | $2\pi i\xi\hat f(\xi)$ |
    | 卷积 $(f*g)(x)=\int f(x-y)g(y)\,dy$ | $\hat f\,\hat g$ |
    
    五条都由换元或 Fubini 定理（第 1 页定理 5.2）逐行验证，控制收敛定理给出求导与取极限的合法性。

!!! abstract "定理 4.1（Riemann–Lebesgue 引理）"
    设 $f\in L^{1}(\mathbb{R})$。则 $\hat f$ 有界连续，$\lVert\hat f\rVert_\infty\le\lVert f\rVert_1$，且 $\lvert\hat f(\xi)\rvert\to0$（$\lvert\xi\rvert\to\infty$）；即 Fourier 变换把 $L^{1}$ 映入 $C_0(\mathbb{R})$。

??? note "证明"
    **要证**：有界、连续、在无穷远处趋于零。
    
    **已知**：$\lvert e^{-2\pi ix\xi}\rvert=1$；控制收敛定理（第 1 页定理 4.1）；$L^{1}$ 中的平移连续性 $\lVert f(\cdot-h)-f\rVert_1\to0$（由简单函数逼近与积分对平移的连续性得到）；阶梯函数在 $L^{1}$ 中稠密（第 1 页定理 2.1）。
    
    **第一步（有界）**：$\lvert\hat f(\xi)\rvert\le\int\lvert f\rvert=\lVert f\rVert_1$。
    
    **第二步（连续）**：$\lvert\hat f(\xi+h)-\hat f(\xi)\rvert\le\int\lvert f(x-h)-f(x)\rvert\,dx=\lVert f(\cdot-h)-f\rVert_1\to0$，故一致连续。
    
    **第三步（对区间算极限）**：$f=\mathbf{1}_{(a,b)}$ 时 $\hat f(\xi)=\dfrac{e^{-2\pi ia\xi}-e^{-2\pi ib\xi}}{2\pi i\xi}$，故 $\lvert\hat f(\xi)\rvert\le\dfrac{1}{\pi\lvert\xi\rvert}\to0$；阶梯函数由之线性组合得到同样的结论。
    
    **第四步（稠密延拓）**：任给 $\varepsilon>0$，取阶梯函数 $s$ 使 $\lVert f-s\rVert_1<\varepsilon$。则 $\lvert\hat f(\xi)\rvert\le\lvert\hat s(\xi)\rvert+\varepsilon$，故 $\limsup_{\lvert\xi\rvert\to\infty}\lvert\hat f\rvert\le\varepsilon$；$\varepsilon$ 任意即得极限为零。
    
    **结论**：$\hat f\in C_0(\mathbb{R})$，且变换是 $L^{1}\to C_0$ 的压缩映射。$\square$

!!! abstract "引理 4.2（乘法公式）"
    设 $f,g\in L^{1}(\mathbb{R})$，则 $\displaystyle\int_{\mathbb{R}}\hat f(\xi)g(\xi)\,d\xi=\int_{\mathbb{R}}f(x)\hat g(x)\,dx$。

??? note "证明"
    **要证**：两个变换可互相搬动。
    
    **已知**：Fubini 定理（第 1 页定理 5.2）；$\hat f$、$\hat g$ 有界（定理 4.1），故两个单重积分绝对收敛；$\lvert f(x)g(\xi)\rvert$ 在 $\mathbb{R}^{2}$ 上可积。
    
    **第一步（写成二重积分）**：$\int\hat f(\xi)g(\xi)\,d\xi=\iint f(x)g(\xi)e^{-2\pi ix\xi}\,dx\,d\xi$，把 $\hat f$ 的定义代入并交换积分次序（Fubini 适用见「已知」）。
    
    **第二步（先对 $x$ 积分）**：$\iint f(x)g(\xi)e^{-2\pi ix\xi}\,d\xi\,dx=\int f(x)\hat g(x)\,dx$，因为内层正是 $\hat g(x)$ 的定义。
    
    **结论**：乘法公式成立，它是 Plancherel 定理的唯一计算输入。$\square$

## 5. L^2 理论与 Plancherel 定理

$L^{1}$ 上的 Fourier 变换不是满射，也不保持范数（$\hat f$ 可以不属于 $L^{1}$，如 $f=\mathbf{1}_{(0,1)}$）。但把它限制在 $L^{1}\cap L^{2}$ 上，它恰好是等距的，于是由第 3 节的完备性可以唯一延拓成 $L^{2}$ 上的酉算子。

!!! abstract "定理 5.1（反演公式）"
    设 $f\in L^{1}(\mathbb{R})$ 且 $\hat f\in L^{1}(\mathbb{R})$。则 $f(x)=\check{\hat f}(x)=\displaystyle\int\hat f(\xi)e^{2\pi ix\xi}\,d\xi$ 对几乎每个 $x$ 成立（特别在 $f$ 的每个连续点成立）。

??? note "证明"
    **要证**：$f$ 由 $\hat f$ 的逆变换还原。
    
    **已知**：$\int_{\mathbb{R}}e^{-\pi t^{2}}dt=1$ 与伸缩换元给出 Gauss 核 $G_\varepsilon(z)=\varepsilon^{-1/2}e^{-\pi z^{2}/\varepsilon}=\int e^{-\varepsilon\pi\xi^{2}}e^{2\pi iz\xi}\,d\xi$，且 $\int G_\varepsilon=1$；Fubini 定理；控制收敛定理；$G_\varepsilon$ 是逼近恒等（$\lVert f*G_\varepsilon-f\rVert_1\to0$，且在 $f$ 的 Lebesgue 点处 $(f*G_\varepsilon)(x)\to f(x)$）。
    
    **第一步（加 Gauss 因子）**：令 $f_\varepsilon(x)=\int e^{-\varepsilon\pi\xi^{2}}\hat f(\xi)e^{2\pi ix\xi}\,d\xi$；因 $\hat f\in L^{1}$ 且 Gauss 因子有界，积分绝对收敛。
    
    **第二步（化为卷积）**：把 $\hat f$ 的定义代入并用 Fubini 交换（$f\in L^{1}$、Gauss 因子可积），得 $f_\varepsilon(x)=\int f(y)G_\varepsilon(x-y)\,dy=(f*G_\varepsilon)(x)$。
    
    **第三步（控制收敛）**：$\lvert e^{-\varepsilon\pi\xi^{2}}\hat f(\xi)e^{2\pi ix\xi}\rvert\le\lvert\hat f(\xi)\rvert\in L^{1}$，且 $\varepsilon\downarrow0$ 时因子递增到 $1$，故由控制收敛定理 $f_\varepsilon(x)\to\check{\hat f}(x)$ 对每个 $x$ 成立。
    
    **第四步（比较两条极限）**：由逼近恒等性质，$f_\varepsilon(x)\to f(x)$ 几乎处处（在 $f$ 的 Lebesgue 点处，连续点都属于 Lebesgue 点），故 $f=\check{\hat f}$ 几乎处处。
    
    **结论**：$\hat f\in L^{1}$ 时逆变换还原 $f$，且 Gauss 因子在控制收敛中只起「使积分绝对收敛、可以取极限」的作用。$\square$

!!! abstract "定理 5.2（Plancherel 定理）"
    设 $f\in L^{1}\cap L^{2}(\mathbb{R})$。则 $\hat f\in L^{2}$ 且 $\lVert\hat f\rVert_2=\lVert f\rVert_2$；Fourier 变换唯一延拓为 $L^{2}(\mathbb{R})$ 上的酉算子 $\mathcal{F}$，满足 $\mathcal{F}^{*}=\mathcal{F}^{-1}$ 与 Parseval 等式 $\langle f,g\rangle=\langle\hat f,\hat g\rangle$。

??? note "证明"
    **要证**：等距、延拓为酉算子、Parseval 等式。
    
    **已知**：定理 5.1（反演公式，用于 $f\in L^{1}$ 且 $\hat f\in L^{1}$）；引理 4.2（乘法公式）；定理 3.1（$L^{2}$ 完备）；$C_c^{\infty}(\mathbb{R})\subset L^{1}\cap L^{2}$ 且在 $L^{2}$ 中稠密，其变换属于 $L^{1}$。
    
    **第一步（在稠密类上验证等距）**：设 $f\in C_c^{\infty}$，则 $\hat f\in L^{1}$。令 $g=\overline{\hat f}\in L^{1}$，由定理 5.1 得 $\hat g(\xi)=\overline{\int\hat f(x)e^{2\pi ix\xi}dx}=\overline{f(\xi)}$。对 $f,g$ 用引理 4.2：$\int\hat f\,g=\int f\,\hat g$，即 $\int\lvert\hat f\rvert^{2}=\int\lvert f\rvert^{2}$。
    
    **第二步（延拓）**：设 $f\in L^{2}$，取 $f_n\in C_c^{\infty}$ 使 $\lVert f_n-f\rVert_2\to0$。由第一步 $\{\hat f_n\}$ 是 $L^{2}$ 中的 Cauchy 列，由定理 3.1 收敛于某 $F\in L^{2}$；若另取一列 $h_n$，则 $\lVert\hat f_n-\hat h_n\rVert_2=\lVert f_n-h_n\rVert_2\to0$（第一步的等距），故两个极限几乎处处相等，$F$ 与逼近列的选取无关。定义 $\mathcal{F}f=F$，等距性由范数的连续性推出。若 $f\in L^{1}\cap L^{2}$，则截断积分 $\int_{-N}^{N}fe^{-2\pi ix\xi}dx$ 由控制收敛定理几乎处处收敛到 $\hat f$、又按上面的构造在 $L^{2}$ 中收敛到 $\mathcal{F}f$，故 $\mathcal{F}f=\hat f$ 几乎处处，两种定义一致。
    
    **第三步（满射与逆）**：记 $Rh=h(-\cdot)$，它对 $L^{2}$ 等距。对 $f\in C_c^{\infty}$，反演公式给出 $R\mathcal{F}f=f$；两边在 $L^{2}$ 中取极限（$R$、$\mathcal{F}$ 都已按第一步延拓为连续算子），得 $R\mathcal{F}={\rm id}$ 于 $L^{2}$。于是对任意 $h\in L^{2}$，取 $f=Rh$ 便有 $\mathcal{F}f=h$，故 $\mathcal{F}$ 满射且可逆，逆为 $R$，即 $\mathcal{F}^{*}=\mathcal{F}^{-1}$。
    
    **第四步（Parseval）**：由极化恒等式 $\langle f,g\rangle=\frac14\sum_{k=0}^{3}i^{k}\lVert f+i^{k}g\rVert_2^{2}$ 与等距性，内积在变换下保持不变。
    
    **结论**：Plancherel 定理成立——Fourier 变换在 $L^{2}$ 上是酉算子，因此「能量」$\lVert f\rVert_2^{2}$ 与正交性都被保持不变。$\square$

## 例题

!!! example "例 1（用 Hölder 内插两个 $L^{p}$ 范数）"
    设 $1<p<r<s<\infty$，$f$ 使 $\lVert f\rVert_p,\lVert f\rVert_s<\infty$。取 $\theta\in(0,1)$ 使 $\dfrac1r=\dfrac{\theta}{p}+\dfrac{1-\theta}{s}$，证明 $\lVert f\rVert_r\le\lVert f\rVert_p^{\theta}\lVert f\rVert_s^{1-\theta}$，从而 $f\in L^{r}$。

??? note "解答"
    **第一步（拆幂次）**：$\lvert f\rvert^{r}=\lvert f\rvert^{\theta r}\cdot\lvert f\rvert^{(1-\theta)r}$，为此在 Hölder 不等式中取指数 $p/(\theta r)$ 与 $s/((1-\theta)r)$。
    
    **第二步（验证共轭）**：由 $\theta$ 的取法，$\dfrac{\theta r}{p}+\dfrac{(1-\theta)r}{s}=1$，故这对指数互为共轭。
    
    **第三步（Hölder）**：$\int\lvert f\rvert^{r}\le\Big(\int\lvert f\rvert^{p}\Big)^{\theta r/p}\Big(\int\lvert f\rvert^{s}\Big)^{(1-\theta)r/s}$，两边开 $r$ 次方即得结论。$\square$

!!! example "例 2（用 Plancherel 算积分）"
    证明 $\displaystyle\int_0^{\infty}\Big(\dfrac{\sin t}{t}\Big)^{2}dt=\dfrac{\pi}{2}$。

??? note "解答"
    **第一步（取方波）**：令 $f=\mathbf{1}_{[-1,1]}$，则 $\lVert f\rVert_2^{2}=2$，且 $\hat f(\xi)=\int_{-1}^{1}e^{-2\pi ix\xi}dx=\dfrac{\sin(2\pi\xi)}{\pi\xi}$。
    
    **第二步（用 Plancherel）**：$f\in L^{1}\cap L^{2}$，由定理 5.2 得 $\int\big(\dfrac{\sin2\pi\xi}{\pi\xi}\big)^{2}d\xi=2$。
    
    **第三步（换元）**：令 $t=2\pi\xi$，被积函数化为 $\dfrac{4\sin^{2}t}{t^{2}}$，$d\xi=\dfrac{dt}{2\pi}$，故 $\dfrac{2}{\pi}\int_0^{\infty}\dfrac{\sin^{2}t}{t^{2}}dt=2$，即 $\int_0^{\infty}\dfrac{\sin^{2}t}{t^{2}}dt=\dfrac{\pi}{2}$。$\square$

## 习题

1. 设 $\mu(X)<\infty$，$f\in L^{\infty}$。证明 $\lVert f\rVert_q\to\lVert f\rVert_\infty$（$q\to\infty$）。
2. 在 Riesz–Fischer 定理的证明中，为什么只对子列证明 $L^{p}$ 收敛就足够？把这一步补成完整的论证。
3. 取 $f=\mathbf{1}_{(0,1)}$，算出 $\hat f$ 并证明 $\hat f\notin L^{1}$；再说明这不与 Plancherel 定理矛盾。

??? note "习题答案"
    **1.** 令 $M=\lVert f\rVert_\infty$。上界：$\lVert f\rVert_q\le M\mu(X)^{1/q}\to M$。下界：任给 $\varepsilon>0$，集合 $A=\{\lvert f\rvert>M-\varepsilon\}$ 的测度 $c>0$，故 $\lVert f\rVert_q\ge(M-\varepsilon)c^{1/q}\to M-\varepsilon$；先令 $q\to\infty$ 再令 $\varepsilon\downarrow0$ 得极限为 $M$。
    
    **2.** 设子列 $f_{n_k}\to f$ 于 $L^{p}$。任给 $\varepsilon>0$，取 $N$ 使 $m,n\ge N$ 时 $\lVert f_n-f_m\rVert_p<\varepsilon$；取 $k$ 使 $n_k\ge N$ 且 $\lVert f_{n_k}-f\rVert_p<\varepsilon$，则 $n\ge N$ 时 $\lVert f_n-f\rVert_p\le\lVert f_n-f_{n_k}\rVert_p+\lVert f_{n_k}-f\rVert_p<2\varepsilon$，故整列收敛到同一个 $f$，极限也必然属于 $L^{p}$。
    
    **3.** $\hat f(\xi)=\dfrac{1-e^{-2\pi i\xi}}{2\pi i\xi}$，于是 $\lvert\hat f(\xi)\rvert=\dfrac{\lvert\sin\pi\xi\rvert}{\pi\lvert\xi\rvert}$，在 $\xi=0$ 附近有 $\lvert\hat f\rvert\approx1$ 而远处按 $1/(\pi\lvert\xi\rvert)$ 衰减，故 $\int\lvert\hat f\rvert=\infty$。这不矛盾：定理 5.2 延拓后的 $\mathcal{F}$ 用 $L^{2}$ 极限定义，而不是逐点的 Lebesgue 积分；$\hat f$ 只是原积分公式给出的代表元。

## 相关页面

- [测度与积分](measure-integral.md)：本页的范数由那里的积分定义，Riesz–Fischer 的证明用单调收敛与控制收敛，Plancherel 的证明用 Fubini 与乘法公式。
- [函数列与度量空间](lebl-function-sequences.md)：一般度量空间中的 Cauchy 列与完备化；阶梯函数空间不完备，它的完备化正是 $L^{p}$。
- [积分变换方法与 Green 函数](../math-physics/integral-transform.md)：$\omega$ 约定的 Fourier 变换、反演公式与用它解偏微分方程的流程。
- [Fourier 级数与偏微分方程](../ode/ode-fourier-pde.md)：周期情形下的离散版本——正交展开代替积分变换，Bessel 不等式代替 Plancherel。
- [概率论基础](../probability/basics.md)：条件期望与相关系数都落在 $L^{2}$ 中，Cauchy–Schwarz 就是本页 Hölder 不等式在 $p=q=2$ 的情形。
