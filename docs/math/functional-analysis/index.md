# 泛函分析

本子模块 6 个页面，按「空间—几何—算子—谱」推进：先在度量空间上把完备性与列紧性讲透，再建立赋范线性空间与 Banach 空间的完备性理论和算子语言，进入 Hilbert 空间的正交几何与 Riesz 表示，然后用 Hahn–Banach、一致有界、开映射三张整体定理处理 Banach 空间上的算子，进而讨论对偶空间、弱收敛与自反空间，最后落到紧算子的谱与 Fredholm 二择一。

## 预备

读之前最好熟悉 $\varepsilon$-$N$ 语言与确界（[数列极限与完备性](../real-analysis/lebl-reals-sequences-limits.md)）、线性空间的基与维数（[向量空间](../linear-algebra/axler-vector-spaces.md)）、$\mathbb{R}^n$ 中的紧性与连续（[连续性与收敛性](../analysis/continuity-convergence.md)）。

## 约定

统一用 $\mathbb{K}$ 表示 $\mathbb{R}$ 或 $\mathbb{C}$，$X^*$ 表示对偶空间（共轭空间），$\mathcal{B}(X,Y)$ 表示有界线性算子全体；$C(M)$ 配一致范数，$L^2$ 配内积 $\int u\bar v$。

| 页面 | 主题 | 主要内容 |
| :--- | :--- | :--- |
| [度量空间与完备化](metric-complete.md) | 空间与紧性 | 度量与 Cauchy 列、压缩映射原理、完备化构造、列紧与完全有界、Arzelà–Ascoli 定理 |
| [赋范线性空间与 Banach 空间](banach-spaces.md) | 赋范空间 | 范数与等价范数、C[a,b] 与 L^p 完备性、有限维范数等价、算子与算子范数、算子空间的完备性 |
| [Hilbert 空间](hilbert.md) | 几何与表示 | 内积与 Cauchy–Schwarz、正交投影与最佳逼近、Riesz 表示定理、正交基与 Parseval、伴随算子 |
| [Banach 空间三大定理](banach-theorems.md) | 整体定理 | Hahn–Banach 延拓、Baire 纲与一致有界原理、开映射与逆算子定理、闭图像定理 |
| [共轭空间、弱收敛与自反空间](weak-convergence.md) | 收敛与对偶 | 共轭空间与 Riesz 表示、弱收敛与弱* 收敛、Banach–Alaoglu、自反性与 Eberlein–Šmulian |
| [紧算子与谱](spectral.md) | 算子与谱 | 预解集与谱分类、紧算子、Riesz–Schauder 谱定理、Fredholm 二择一、Hilbert–Schmidt 定理 |

## 阅读顺序

[度量空间与完备化](metric-complete.md) → [赋范线性空间与 Banach 空间](banach-spaces.md) → [Hilbert 空间](hilbert.md) → [Banach 空间三大定理](banach-theorems.md) → [共轭空间、弱收敛与自反空间](weak-convergence.md) → [紧算子与谱](spectral.md)。

- 偏几何与表示：读完 [Hilbert 空间](hilbert.md) 可接 [L^p 空间与 Fourier 变换](../real-analysis/lp-fourier.md)，正交基与 Fourier 展开是同一件事的两种说法。
- 偏方程与谱：先读 [Banach 空间三大定理](banach-theorems.md) 的开映射与闭图像两节，再读 [紧算子与谱](spectral.md)；Hilbert–Schmidt 定理需要 [Hilbert 空间](hilbert.md) 的正交基与伴随算子。
- 偏计算：最佳逼近接 [最小二乘](../numerical-linear-algebra/least-squares.md)，迭代求解接 [Krylov 与 CG](../numerical-linear-algebra/krylov-cg.md)，特征值问题接 [特征值](../numerical-linear-algebra/eigenvalue.md)。
- 上级：[数学](../index.md)。
