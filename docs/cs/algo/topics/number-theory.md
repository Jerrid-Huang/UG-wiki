# 数论算法

许多密码学与随机算法问题最终归结为整数的整除结构、同余方程与素性判定。本页先固定整除与最大公约数的记号，用欧几里得算法及其扩展形式建立计算工具，再介绍模运算、线性同余、中国剩余定理、Miller–Rabin 素性测试与 Pollard–Rho 因子分解，最后以 RSA 加解密收束。

!!! tip "前置与延伸"
    前置：[渐进记号与算法分析](../asymptotics.md)、[递归式与主定理](../recurrences.md)。
    延伸：[字符串匹配](string.md) 中的多项式哈希、[近似算法与随机算法](approximation.md)。

## 1. 整除与欧几里得算法

求最大公约数是同余理论与因子分解的共同起点。本节固定整除与 $\gcd$ 的记号，并给出欧几里得算法及其带回系数的版本。全文把整数 $a$ 的输入规模取为二进制长度，时间按随机存取机（random-access machine，RAM）上的基本操作计数，具体结论会注明计数单位。

记 $a\bmod b$ 为带余除法 $a=qb+r$（$0\le r<b$，$b>0$）中的余数 $r$。

!!! abstract "定义 1.1（整除与最大公约数）"
    设 $a,b\in\mathbb{Z}$，$d\ne0$。若存在整数 $k$ 使 $a=kd$，称 $d$ **整除**（divide）$a$，记作 $d\mid a$；否则记作 $d\nmid a$。若 $d\mid a$ 且 $d\mid b$，称 $d$ 是 $a,b$ 的**公约数**。当 $a,b$ 不全为零时，公约数中最大者称为**最大公约数**（greatest common divisor），记作 $\gcd(a,b)$；若 $\gcd(a,b)=1$，称 $a,b$ **互质**（coprime）。约定 $\gcd(a,0)=|a|$，于是 $\gcd(a,b)=\gcd(|a|,|b|)$。

!!! abstract "定理 1.2（最大公约数递归定理）"
    对任意非负整数 $a$ 与正整数 $b$，有 $\gcd(a,b)=\gcd(b,a\bmod b)$。

??? note "证明"
    **要证**：对任意 $a\ge0$、$b>0$，$\gcd(a,b)=\gcd(b,a\bmod b)$。
    
    写 $a=qb+r$，其中 $q=\lfloor a/b\rfloor$、$r=a\bmod b$。只需证明 $a,b$ 的公约数集合与 $b,r$ 的公约数集合相等：若 $d\mid a$ 且 $d\mid b$，则 $d\mid a-qb=r$；反之若 $d\mid b$ 且 $d\mid r$，则 $d\mid qb+r=a$。两个集合相等，其最大元也相等，故 $\gcd(a,b)=\gcd(b,r)$。$\square$

扩展欧几里得算法在递归回溯时同时维护两个系数，使返回值既给出最大公约数，又给出系数。

算法步骤：

1. 输入 $a\ge0$、$b>0$。若 $b=0$，返回 $(a,1,0)$。
2. 令 $q=\lfloor a/b\rfloor$，递归调用 $\text{EXTENDED-EUCLID}(b,a\bmod b)$，得 $(d',x',y')$。
3. 返回 $(d',y',x'-qy')$。

!!! abstract "定理 1.3（扩展欧几里得算法与裴蜀定理）"
    对 $a\ge0$、$b>0$，上述过程终止并返回 $(d,x,y)$，满足 $d=\gcd(a,b)$ 且 $d=ax+by$。特别地，对任意不全为零的整数 $a,b$，存在整数 $x,y$ 使 $ax+by=\gcd(a,b)$，这就是**裴蜀定理**（Bézout）。

??? note "证明"
    **要证**：上述过程返回的 $(d,x,y)$ 满足 $d=\gcd(a,b)$ 与 $d=ax+by$。
    
    对递归深度做归纳。若 $b=0$，返回 $(a,1,0)$，此时 $d=a=\gcd(a,0)$，且 $a=a\cdot1+b\cdot0$。否则设递归调用返回 $(d',x',y')$，由归纳假设 $d'=\gcd(b,a\bmod b)$ 且 $d'=bx'+(a\bmod b)y'$。代入 $a\bmod b=a-\lfloor a/b\rfloor b$，得
    
    $$d'=bx'+\left(a-\left\lfloor\frac{a}{b}\right\rfloor b\right)y'=ay'+b\left(x'-\left\lfloor\frac{a}{b}\right\rfloor y'\right).$$
    
    于是取 $x=y'$、$y=x'-\lfloor a/b\rfloor y'$，即得 $d=d'=ax+by$；再由定理 1.2，$d'=\gcd(b,a\bmod b)=\gcd(a,b)$。对一般整数，由定义 1.1 先取绝对值，再按 $a,b$ 的符号调整系数，即得裴蜀等式。$\square$

每层只做一次带余除法，除法次数与欧几里得算法相同；余数每两步至少减半，最坏情形的除法次数为 $O(\lg\min(a,b))$。
## 2. 模运算与线性同余

模 $n$ 的剩余类把整数运算限制在有限范围。本节定义同余与逆元，由裴蜀等式判定二者的可解性，并用反复平方计算幂模。

!!! abstract "定义 2.1（同余与乘法逆元）"
    设 $n$ 为正整数。若 $n\mid a-b$，称 $a$ 与 $b$ **模 $n$ 同余**（congruent modulo $n$），记作 $a\equiv b\pmod n$；模 $n$ 的等价类集合记作 $\mathbb{Z}_n$。若整数 $b$ 满足 $ab\equiv1\pmod n$，称 $b$ 是 $a$ 的**乘法逆元**（modular inverse），记作 $a^{-1}\bmod n$。

!!! abstract "命题 2.2（逆元判别）"
    $a$ 在模 $n$ 下存在乘法逆元，当且仅当 $\gcd(a,n)=1$。

??? note "证明"
    **要证**：$\gcd(a,n)=1$ 时 $a$ 在模 $n$ 下可逆；反之 $a$ 可逆时 $\gcd(a,n)=1$。
    
    若 $\gcd(a,n)=1$，由定理 1.3 存在整数 $x,y$ 使 $ax+ny=1$，两边模 $n$ 得 $ax\equiv1\pmod n$，故 $x$ 是 $a$ 的逆元。反之设 $ab\equiv1\pmod n$，则存在整数 $k$ 使 $ab-kn=1$；$d=\gcd(a,n)$ 同时整除 $a$ 与 $n$，故 $d\mid ab-kn=1$，于是 $d=1$。$\square$

求逆元时直接使用定理 1.3 的系数：若 $ax+ny=1$，则 $x\bmod n$ 就是 $a^{-1}\bmod n$。模运算也是字符串哈希与散列表的基础，均匀哈希的构造见[散列表](../../ds/hash.md)。

!!! abstract "定理 2.3（线性同余方程）"
    设 $n>0$，$d=\gcd(a,n)$。同余方程 $ax\equiv b\pmod n$ 有解当且仅当 $d\mid b$。有解时它在模 $n$ 下恰有 $d$ 个解：
    
    $$x\equiv x_0+k\cdot\frac{n}{d}\pmod n,\qquad k=0,1,\dots,d-1,$$
    
    其中 $x_0$ 是任一特解。

??? note "证明"
    **要证**：方程有解当且仅当 $d\mid b$；有解时模 $n$ 下恰有 $d$ 个解。
    
    方程等价于存在整数 $y$ 使 $ax+ny=b$。由于 $d\mid a$、$d\mid n$，任何 $ax+ny$ 都是 $d$ 的倍数；又由定理 1.3，$d$ 可写成某个 $ax+ny$。故 $d$ 的倍数恰能被线性组合取遍，有解当且仅当 $d\mid b$。若有解，两边同除以 $d$，记 $a'=a/d$、$b'=b/d$、$n'=n/d$，得 $a'x\equiv b'\pmod{n'}$ 且 $\gcd(a',n')=1$。由命题 2.2，$a'$ 在模 $n'$ 下可逆，故模 $n'$ 的解唯一；把它加上 $n'$ 的整数倍，在模 $n$ 下恰得到 $d$ 个不同剩余类。$\square$

幂模 $a^b\bmod n$ 用**反复平方**（repeated squaring）计算：按 $b$ 的二进制位逐步平方底数，遇奇数位时把当前幂乘入答案；底数先对 $n$ 取模，每步乘法后立即取模，则中间值小于 $n^2$。这是后面素性测试与 RSA 的基本原语。

算法步骤：

1. 令 $r=1$、$s=a\bmod n$、$e=b$。
2. 当 $e>0$ 时，若 $e$ 为奇数则令 $r=(r\cdot s)\bmod n$；再令 $s=(s\cdot s)\bmod n$、$e=\lfloor e/2\rfloor$。
3. 返回 $r$。

!!! abstract "定理 2.4（反复平方的正确性与时间）"
    设 $n>0$、$b\ge0$。上述过程返回 $a^b\bmod n$，在 $b>0$ 时使用 $O(\lg b)$ 次模乘。

??? note "证明"
    **要证**：循环结束时 $r\equiv a^b\pmod n$，且 $b>0$ 时模乘次数为 $O(\lg b)$。
    
    维护不变式 $r\cdot s^e\equiv a^b\pmod n$，其中 $r,s,e$ 为当前变量。初始 $r=1$、$s=a$、$e=b$ 时成立。若 $e$ 为奇数，更新后 $r'=rs$、$s'=s^2$、$e'=(e-1)/2$，故 $r'(s')^{e'}=rs\cdot s^{e-1}=rs^e$；若 $e$ 为偶数，$r'=r$、$s'=s^2$、$e'=e/2$，同样有 $r'(s')^{e'}=rs^e$。不变式保持。终止时 $e=0$，得 $r\equiv a^b\pmod n$。循环每轮至多两次模乘，轮数为 $b$ 的二进制位数 $\lfloor\lg b\rfloor+1$，故总模乘次数为 $O(\lg b)$。$\square$

## 3. 中国剩余定理

一次同余方程解出后，多个模数下的条件还需要拼合。两两互质时，拼合结果在模乘积下唯一，证明同时给出构造方法。

!!! abstract "定理 3.1（中国剩余定理，CRT）"
    设 $n_1,n_2,\dots,n_k$ 两两互质，$N=n_1n_2\cdots n_k$。对任意整数 $a_1,\dots,a_k$，同余方程组
    
    $$x\equiv a_i\pmod{n_i},\qquad i=1,2,\dots,k$$
    
    在模 $N$ 下有唯一解。

??? note "证明"
    **要证**：存在解，且任意两个解在模 $N$ 下同余。
    
    令 $M_i=N/n_i$。由于 $n_i$ 与其余各模数互质，$\gcd(M_i,n_i)=1$，由命题 2.2 知 $M_i$ 在模 $n_i$ 下有逆元 $m_i$。构造
    
    $$x=\sum_{i=1}^{k}a_iM_im_i.$$
    
    当 $j\ne i$ 时 $n_j\mid M_i$，故第 $i$ 项模 $n_j$ 为 $0$；当 $j=i$ 时 $M_im_i\equiv1\pmod{n_i}$，故 $x\equiv a_i\pmod{n_i}$，构造的 $x$ 是解。若 $x,x'$ 都是解，则 $n_i\mid x-x'$ 对每个 $i$ 成立；由于 $n_i$ 两两互质，$N\mid x-x'$，故解在模 $N$ 下唯一。$\square$

CRT 把大模数下的一次同余拆成若干小模数下的一次同余。构造式也给出求解算法：逐个求 $M_i$ 在模 $n_i$ 下的逆元，再按权重 $a_iM_i$ 求和。
## 4. 素性测试与因子分解

生成 RSA 密钥需要快速判定素数，而最坏情形下试除到 $\sqrt n$ 的代价对 1024 位整数不可接受。Miller–Rabin 用随机底数与反复平方把判定变成若干次模幂运算。

!!! abstract "定义 4.1（合数性见证与 Miller–Rabin 测试）"
    设 $n>2$ 为奇数，写 $n-1=2^tu$，其中 $u$ 为奇数。称 $1\le a<n$ 为 $n$ 的**合数性见证**（witness to compositeness），如果
    
    $$a^u\not\equiv1\pmod n,\qquad a^{2^iu}\not\equiv-1\pmod n\quad(i=0,1,\dots,t-1).$$
    
    Miller–Rabin 测试独立随机选取 $s$ 个底数：只要有一个是见证就输出“合数”，否则输出“素数”。

!!! abstract "定理 4.2（Miller–Rabin 不会误判素数）"
    若 $n$ 为奇素数，则任何 $1\le a<n$ 都不是 $n$ 的合数性见证。

??? note "证明"
    **要证**：奇素数 $n$ 下，每个 $1\le a<n$ 都满足 $a^u\equiv1\pmod n$，或在某个 $i$ 处 $a^{2^iu}\equiv-1\pmod n$。
    
    由费马小定理，$a^{n-1}\equiv1\pmod n$。记 $v_i=a^{2^iu}$，则 $v_t=a^{n-1}\equiv1\pmod n$。从 $v_t$ 向前找最小的 $i$ 使 $v_i\equiv1\pmod n$；若 $v_0\equiv1$ 则已满足第一种情形。若 $i\ge1$，则 $v_{i-1}\not\equiv1$ 但 $v_{i-1}^2=v_i\equiv1\pmod n$。由于 $n$ 为素数，$n\mid(v_{i-1}-1)(v_{i-1}+1)$ 蕴含 $v_{i-1}\equiv1$ 或 $v_{i-1}\equiv-1\pmod n$，前者与最小性矛盾，故 $v_{i-1}\equiv-1\pmod n$。两种情形都说明 $a$ 不是见证。$\square$

反过来，奇合数至少有一半的底数是见证，因此随机选取时单次误判概率至多 $1/2$，独立重复 $s$ 次后至多 $2^{-s}$；素数则永不被误判（定理 4.2）。合数性见证是可在多项式时间内验证的短证书，这类“见证”在复杂性理论中的角色见 [NP 完全性](np.md)。

**Pollard–Rho 因子分解**（Pollard–Rho factorization）在不知道因子时寻找一个非平凡因子。设 $n$ 为奇合数，取参数 $c$ 与初值 $x_0$，令 $f(x)=(x^2+c)\bmod n$、$x_{i+1}=f(x_i)$，并用 Floyd 判圈同时维护 $x_i$ 与 $x_{2i}$。

算法步骤：

1. 任取 $c$ 与 $x_0$，令 $x=x_0$、$y=x_0$。
2. 每轮更新 $x=f(x)$、$y=f(f(y))$，计算 $g=\gcd(|x-y|,n)$。
3. 若 $1<g<n$，输出 $g$；若 $g=n$，换参数重试；否则继续。

输出 $g$ 时，由 $\gcd$ 的定义 $g\mid n$ 且 $g\ne1,n$，故 $g$ 是 $n$ 的非平凡因子。依据是生日悖论（birthday paradox）：若 $n$ 有小因子 $p$，序列模 $p$ 的取值约在 $O(\sqrt p)$ 步内重复，$\gcd$ 会在此前暴露 $p$；在 $n=pq$ 且 $p,q$ 同阶的启发式模型下，期望迭代次数为 $O(n^{1/4})$。
## 5. RSA 公钥加密系统

RSA 把模逆与模幂组合成公钥加密：公开模数与指数，保留素因子和私钥指数。其正确性需要分别对模 $p$ 与模 $q$ 使用费马小定理，再合并为模 $n$ 的结论。

!!! abstract "定义 5.1（RSA 加密方案）"
    取两个不同的大素数 $p,q$，令 $n=pq$、$\varphi(n)=(p-1)(q-1)$。选取 $1<e<\varphi(n)$ 且 $\gcd(e,\varphi(n))=1$，由命题 2.2 存在 $d=e^{-1}\bmod\varphi(n)$。公钥为 $(e,n)$，私钥为 $(p,q,d)$。对 $0\le m<n$，加密为 $c=m^e\bmod n$，解密为 $m'=c^d\bmod n$。

!!! abstract "定理 5.2（RSA 正确性）"
    设 $n=pq$ 为两个不同素数之积，$ed\equiv1\pmod{\varphi(n)}$。则对任意 $0\le m<n$，有 $m^{ed}\equiv m\pmod n$。

??? note "证明"
    **要证**：对每个 $0\le m<n$，解密得到的 $m^{ed}$ 与 $m$ 模 $n$ 同余。
    
    写 $ed=1+k(p-1)(q-1)$。先模 $p$ 讨论：若 $p\nmid m$，由费马小定理 $m^{p-1}\equiv1\pmod p$，故
    
    $$m^{ed}=m\cdot(m^{p-1})^{k(q-1)}\equiv m\pmod p;$$
    
    若 $p\mid m$，则 $m^{ed}\equiv m\equiv0\pmod p$，同余式仍成立。因此 $m^{ed}\equiv m\pmod p$ 对一切 $m$ 成立。完全同理可得 $m^{ed}\equiv m\pmod q$。由于 $p,q$ 互质，$m^{ed}-m$ 同时被 $p$ 与 $q$ 整除，故被 $n=pq$ 整除，即 $m^{ed}\equiv m\pmod n$。$\square$

加密与解密各用一次定理 2.4 的反复平方，求 $d$ 用定理 1.3。安全性依赖大整数分解的困难：目前没有已知多项式时间算法由 $n$ 求出 $p,q$。实际使用中需对明文做随机填充，否则确定性加密会泄露相等明文的信息；协议层的用法见 [网络安全](../../systems/network/security.md)。
## 例题

!!! example "例 6.1（扩展欧几里得）"
    求 $\gcd(99,78)$，并把它写成 $99x+78y$ 的形式。

??? note "解答"
    欧几里得过程：$99=1\cdot78+21$，$78=3\cdot21+15$，$21=1\cdot15+6$，$15=2\cdot6+3$，$6=2\cdot3+0$，故 $\gcd(99,78)=3$。回代得
    
    $$3=15-2\cdot6=3\cdot15-2\cdot21=3\cdot78-11\cdot21=14\cdot78-11\cdot99,$$
    
    故 $3=99\cdot(-11)+78\cdot14$，与定理 1.3 的结论一致。$\square$

!!! example "例 6.2（561 的合数性见证）"
    以 $a=2$ 对 $561=3\cdot11\cdot17$ 做费马测试会通过，但在 Miller–Rabin 中 $a=2$ 会暴露其合数性。

??? note "解答"
    由 $560=2^4\cdot35$，取 $u=35$、$t=4$。计算得 $2^{35}\equiv263\pmod{561}$，随后平方：
    
    $$263^2\equiv166,\quad 166^2\equiv67,\quad 67^2\equiv1\pmod{561}.$$
    
    序列 $263,166,67,1$ 中既没有首项 $1$，也没有 $-1\equiv560\pmod{561}$，故 $a=2$ 是见证。于是由定理 4.2 的逆否命题，$561$ 为合数。另一方面 $2^{560}\equiv1\pmod{561}$，所以费马测试会被 $561$ 骗过。$\square$

## 习题

1. 解同余方程组 $x\equiv1\pmod4$，$x\equiv2\pmod5$，$x\equiv3\pmod7$。
2. 说明中国剩余定理中“$n_i$ 两两互质”的假设不能去掉：取 $n_1=4$、$n_2=6$，构造一组无解的同余方程，并解释它与定理 3.1 的差别。

??? note "习题答案"
    **1.** 前两个方程给出 $x\equiv17\pmod{20}$。设 $x=17+20k$，代入第三个方程得 $17+20k\equiv3\pmod7$，即 $3+6k\equiv3\pmod7$，故 $k\equiv0\pmod7$。取 $k=0$ 得 $x\equiv17\pmod{140}$；检验 $17\bmod4=1$、$17\bmod5=2$、$17\bmod7=3$。
    
    **2.** 取 $x\equiv1\pmod4$、$x\equiv2\pmod6$。第一式要求 $x$ 为奇数，第二式要求 $x$ 为偶数，矛盾，故无解。此时 $\gcd(4,6)=2$，而 $1-2=-1$ 不被 $2$ 整除；一般地，两个同余式 $x\equiv a_1\pmod{n_1}$ 与 $x\equiv a_2\pmod{n_2}$ 有公共解必须满足 $a_1\equiv a_2\pmod{\gcd(n_1,n_2)}$，定理 3.1 的互质假设正是保证该条件对任意 $a_1,a_2$ 自动成立。

## 相关页面

- 先修：[渐进记号与算法分析](../asymptotics.md)
- 延伸：[预备知识：集合、Peano 公理与可数集](../../../math/logic/preliminaries.md)
- 应用：[网络安全](../../systems/network/security.md)
