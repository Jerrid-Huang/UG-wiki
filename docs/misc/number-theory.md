# 数论算法

数论算法研究整数的整除结构、同余方程与素数判定，是现代密码学与随机算法的数学基础。本页从最大公约数出发，依次介绍扩展欧几里得算法、模线性方程、中国剩余定理、Miller–Rabin 素性测试与 Pollard–Rho 因子分解，并完整给出 RSA 公钥加密系统的构造与正确性证明。

!!! tip "前置与后续"
    前置：[渐进记号与算法分析](../algo/asymptotics.md)、[递归式与主定理](../algo/recurrences.md)。后续：[字符串匹配](string.md) 中的多项式哈希、[NP 完全性](np.md) 与 [近似算法与随机算法](approximation.md)；密码学应用见 [网络安全](../systems/network/security.md)。

## 1. 整除、最大公约数与欧几里得算法

!!! abstract "定义 1.1（整除与最大公约数）"
    设 $a,b\in\mathbb{Z}$，$d\neq 0$。若存在整数 $k$ 使 $a=kd$，称 $d$ **整除**（divide）$a$，记作 $d\mid a$；否则记 $d\nmid a$。若 $d\mid a$ 且 $d\mid b$，称 $d$ 是 $a,b$ 的**公约数**（common divisor）。当 $a,b$ 不全为零时，公约数中最大的一个称为**最大公约数**（greatest common divisor），记作 $\gcd(a,b)$；若 $\gcd(a,b)=1$，称 $a,b$ **互质**（coprime）。
    
    约定 $\gcd(a,0)=|a|$、$\gcd(0,0)=0$，于是 $\gcd(a,b)=\gcd(|a|,|b|)$ 对一切整数成立。

!!! abstract "定理 1.1（GCD 递归定理）"
    对任意非负整数 $a$ 与正整数 $b$，有 $\gcd(a,b)=\gcd(b,a\bmod b)$。

??? note "证明"
    **要证**：对任意 $a\ge0$ 与 $b>0$，$\gcd(a,b)=\gcd(b,a\bmod b)$。
    
    设 $a=qb+r$，其中 $q=\lfloor a/b\rfloor$，$r=a\bmod b$。只需证明 $a,b$ 的公约数集合与 $b,r$ 的公约数集合相同。
    
    - 若 $d\mid a$ 且 $d\mid b$，则 $d\mid a-qb=r$，故 $d$ 也是 $b,r$ 的公约数；
    - 反之，若 $d\mid b$ 且 $d\mid r$，则 $d\mid qb+r=a$，故 $d$ 也是 $a,b$ 的公约数。
    
    两个集合相等，其最大元自然相等，即 $\gcd(a,b)=\gcd(b,r)$。$\square$

!!! abstract "定理 1.2（裴蜀定理，Bézout）"
    设 $a,b$ 是不全为零的整数，$d=\gcd(a,b)$。则存在整数 $x,y$ 使
    
    $$ax+by=d,$$
    
    并且 $d$ 是集合 $\{ax+by:x,y\in\mathbb{Z}\}$ 中的最小正元素。

??? note "证明"
    **要证**：$a,b$ 的整系数线性组合中最小的正元素 $s$ 等于 $d=\gcd(a,b)$，从而存在整数 $x,y$ 使 $ax+by=d$。
    
    设 $s$ 是该线性组合集中最小的正元素，$s=ax+by$。由带余除法写 $a=qs+r$，其中 $0\le r<s$，则
    
    $$r=a-qs=a(1-qx)+b(-qy)$$
    
    仍是 $a,b$ 的线性组合。若 $r>0$，则 $r$ 是比 $s$ 更小的正线性组合，矛盾，故 $r=0$，即 $s\mid a$；同理 $s\mid b$。
    
    于是 $s$ 是 $a,b$ 的公约数，故 $s\le d$。另一方面 $d\mid a$ 且 $d\mid b$，所以 $d\mid ax+by=s$，即 $d\le s$。因此 $s=d$，且该最小正元素可由算法求得。$\square$

扩展欧几里得算法（extended Euclid）在递归回溯时同时维护两个系数，使返回值既给出最大公约数、又给出裴蜀等式所需的系数。下面先把这一递归过程写成自足的陈述，再证明它返回的三元组确实满足 $d=ax+by$。

!!! abstract "命题 1.1（扩展欧几里得的系数正确性）"
    设 $a\ge0$、$b>0$。定义递归过程 $\text{EXTENDED-EUCLID}(a,b)$：若 $b=0$，返回 $(a,1,0)$；否则先递归调用 $(d',x',y')=\text{EXTENDED-EUCLID}(b,a\bmod b)$，再返回
    
    $$(d,\,x,\,y)=\left(d',\,y',\,x'-\left\lfloor\frac{a}{b}\right\rfloor y'\right).$$
    
    则该过程返回的三元组 $(d,x,y)$ 满足 $d=\gcd(a,b)$ 且 $d=ax+by$。

??? note "推导"
    **目标**：得到 $d=ax+by$ 并确认 $d=\gcd(a,b)$，即回溯时的系数变换保持裴蜀等式。
    
    对递归深度归纳。若 $b=0$，返回 $(a,1,0)$ 满足 $a=a\cdot1+b\cdot0$。否则设递归调用返回 $(d',x',y')$ 且 $d'=bx'+(a\bmod b)y'$。代入 $a\bmod b=a-\lfloor a/b\rfloor b$，得
    
    $$d'=bx'+\left(a-\left\lfloor\frac{a}{b}\right\rfloor b\right)y'=ay'+b\left(x'-\left\lfloor\frac{a}{b}\right\rfloor y'\right).$$
    
    故 $d=d'$，取 $x=y'$、$y=x'-\lfloor a/b\rfloor y'$ 即满足 $d=ax+by$；又由定理 1.1 与归纳假设，$d'=\gcd(b,a\bmod b)=\gcd(a,b)$，故 $d=\gcd(a,b)$。递归每层做一次带余除法，深度与欧几里得算法相同。
    
    **结论**：$\text{EXTENDED-EUCLID}(a,b)$ 返回的 $(d,x,y)$ 满足 $d=\gcd(a,b)$ 与 $d=ax+by$，代价为 $O(\log\min(a,b))$ 次带余除法。$\square$

最大公约数与最小公倍数（least common multiple）还有关系 $\gcd(a,b)\cdot\operatorname{lcm}(a,b)=|ab|$。若把 $a,b$ 写成同一组素数的幂次乘积，则 $\gcd$ 取各指数的最小值、$\operatorname{lcm}$ 取最大值；但大整数分解本身困难，因此这一公式不能作为计算 $\gcd$ 的高效方法，欧几里得算法才是正确工具。

## 2. 模运算与线性同余

设 $n$ 为正整数。对整数 $a$，记 $a\bmod n$ 为 $a$ 除以 $n$ 的余数，取值满足 $0\le a\bmod n<n$。若 $n\mid a-b$，称 $a$ 与 $b$ **模 $n$ 同余**（congruent modulo $n$），记作 $a\equiv b\pmod n$。模 $n$ 的全体等价类记作 $\mathbb{Z}_n$，其上加法与乘法分别定义为 $(a+b)\bmod n$ 与 $(ab)\bmod n$。若存在整数 $b$ 使 $ab\equiv1\pmod n$，称 $b$ 是 $a$ 的**乘法逆元**（modular inverse）。

!!! abstract "命题 2.1（逆元判别）"
    $a$ 在模 $n$ 下存在乘法逆元当且仅当 $\gcd(a,n)=1$。

??? note "证明"
    **要证**：$\gcd(a,n)=1$ 时 $a$ 在模 $n$ 下有逆元；反之 $a$ 有逆元时 $\gcd(a,n)=1$。
    
    若 $\gcd(a,n)=1$，由裴蜀定理存在整数 $x,y$ 使 $ax+ny=1$。两边模 $n$ 得 $ax\equiv1\pmod n$，故 $x$ 是 $a$ 的逆元。
    
    反之设 $ab\equiv1\pmod n$，则 $n\mid ab-1$，即存在整数 $k$ 使 $ab-kn=1$。设 $d=\gcd(a,n)$，则 $d\mid a$ 且 $d\mid n$，故 $d\mid ab-kn=1$，于是 $d=1$。$\square$

!!! abstract "定理 2.1（线性同余方程）"
    设 $n>0$，$d=\gcd(a,n)$。同余方程 $ax\equiv b\pmod n$ 有解当且仅当 $d\mid b$。若有解，则它在模 $n$ 下恰有 $d$ 个解：
    
    $$x\equiv x_0+k\cdot\frac{n}{d}\pmod n,\qquad k=0,1,\dots,d-1,$$
    
    其中 $x_0$ 是任意一个特解。

??? note "证明"
    **要证**：$ax\equiv b\pmod n$ 有解当且仅当 $d=\gcd(a,n)$ 整除 $b$；有解时在模 $n$ 下恰有 $d$ 个解 $x\equiv x_0+k\cdot\frac{n}{d}\pmod n$，$k=0,\dots,d-1$。
    
    原方程等价于存在整数 $y$ 使 $ax+ny=b$。由裴蜀定理，$a$ 与 $n$ 的整系数线性组合恰为 $d$ 的倍数，故有解当且仅当 $d\mid b$。
    
    若有解，两边同除以 $d$，得 $a'x\equiv b'\pmod{n'}$，其中 $a'=a/d$，$b'=b/d$，$n'=n/d$，且 $\gcd(a',n')=1$。由逆元判别法，$a'$ 在模 $n'$ 下可逆，故模 $n'$ 的解唯一。把该解加上 $n'$ 的整数倍，在模 $n$ 下恰得到 $d$ 个不同的剩余类。$\square$

计算 $a^b\bmod n$ 用**反复平方**（repeated squaring）：把 $b$ 写成二进制，从高位到低位逐位平方，遇 $1$ 再乘 $a$，只需 $O(\log b)$ 次模乘。这是后面素性测试与 RSA 的基本原语。实现时注意：

- 底数先对 $n$ 取模，避免中间结果过大；
- 每做一次乘法立即取模，保证所有中间值小于 $n^2$；
- 指数按二进制从高位到低位处理，可用位运算逐位读取。

## 3. 中国剩余定理

!!! abstract "定理 3.1（中国剩余定理，CRT）"
    设 $n_1,n_2,\dots,n_k$ 两两互质，$N=n_1n_2\cdots n_k$。对任意整数 $a_1,\dots,a_k$，同余方程组
    
    $$x\equiv a_i\pmod{n_i},\qquad i=1,2,\dots,k$$
    
    在模 $N$ 下有唯一解。

??? note "证明"
    **要证**：构造出的 $x=\sum_{i=1}^{k}a_iM_im_i$ 满足每个同余式 $x\equiv a_i\pmod{n_i}$，且任何两个解在模 $N=n_1n_2\cdots n_k$ 下同余。
    
    令 $M_i=N/n_i$。由于 $n_i$ 与其余各模数互质，$\gcd(M_i,n_i)=1$，故 $M_i$ 在模 $n_i$ 下存在逆元 $m_i$。构造
    
    $$x=\sum_{i=1}^{k}a_iM_im_i.$$
    
    当 $j\neq i$ 时 $n_j\mid M_i$，故第 $i$ 项模 $n_j$ 为 $0$；而当 $j=i$ 时 $M_im_i\equiv 1\pmod{n_i}$，故 $x\equiv a_i\pmod{n_i}$，构造的 $x$ 确实是解。
    
    若 $x,x'$ 都是解，则 $n_i\mid x-x'$ 对每个 $i$ 成立。因 $n_i$ 两两互质，$N\mid x-x'$，故解在模 $N$ 下唯一。$\square$

CRT 把“大模数下的一次同余”拆成若干“小模数下的一次同余”，在多项式快速傅里叶变换、大整数运算与秘密共享中都有应用。

## 4. 素性测试与因子分解

设 $n>2$ 为奇数，写 $n-1=2^t u$，其中 $u$ 为奇数。称底数 $a$（$1\le a<n$）是 $n$ 的**合数性见证**（witness to compositeness），当且仅当

$$a^u\not\equiv 1\pmod n,\qquad a^{2^iu}\not\equiv -1\pmod n\quad(i=0,1,\dots,t-1).$$

Miller–Rabin 算法随机选取若干底数 $a$，只要有一个见证就判定 $n$ 为合数；否则判定为素数。

!!! abstract "定理 4.1（Miller–Rabin 不会误判素数）"
    若 $n$ 为奇素数，则任何底数 $a$（$1\le a<n$）都不是 $n$ 的见证。

??? note "证明"
    **要证**：当 $n=p$ 为奇素数时，对每个 $1\le a<p$，$a$ 都不满足见证的两个条件，即测试必然通过。
    
    设 $n=p$ 为奇素数，$1\le a<p$。由费马小定理 $a^{p-1}\equiv 1\pmod p$。考察序列
    
    $$a^u,\ a^{2u},\ a^{4u},\dots,\ a^{2^tu}=a^{p-1}.$$
    
    其最后一项为 $1$。设 $v_i=a^{2^iu}$，若某个 $v_i\equiv 1$，则 $v_{i-1}^2\equiv 1\pmod p$。在域 $\mathbb{Z}_p$ 中 $x^2=1$ 只有解 $x=\pm1$，故 $v_{i-1}\equiv\pm1$。从末尾倒推可知：要么 $a^u\equiv1$，要么序列中首次出现 $1$ 的前一项为 $-1$，两种情况都说明 $a$ 不是见证。
    
    因此素数一定通过测试，算法不会把素数误判为合数。$\square$

反过来，若 $n$ 为奇合数，CLRS 定理 31.38 证明至少 $(n-1)/2$ 个底数是见证。于是单次随机测试命中见证的概率至少 $1/2$，独立重复 $s$ 次后误判概率至多 $2^{-s}$。

**Pollard–Rho 因子分解**（Pollard–Rho factorization）的流程如下：设 $n$ 为合数，取伪随机函数 $f(x)=(x^2+c)\bmod n$ 与初值 $x_0$，迭代 $x_{i+1}=f(x_i)$，并用 Floyd 判圈同时维护 $x_i$ 与 $x_{2i}$。若 $g=\gcd(|x_i-x_{2i}|,n)$ 满足 $1<g<n$，则 $g$ 是 $n$ 的一个非平凡因子；若 $g=n$ 则换参数重试。

Pollard–Rho 的依据是**生日悖论**（birthday paradox）：若 $n$ 有小因子 $p$，则序列模 $p$ 约在 $O(\sqrt p)$ 步内出现重复，而 $\gcd$ 会在此之前暴露 $p$。在 $n=pq$ 且 $p,q$ 同阶的启发式模型下，期望迭代次数为 $O(n^{1/4})$。

实际实现素性测试时，通常先用小素数试除剔除大多数合数，再用 Miller–Rabin 做随机判定；对小于 $3.3\times10^{24}$ 的整数，测试前 $13$ 个素数底数即可得到确定性结论，但这一界来自计算验证而非数学证明。

## 5. RSA 公钥加密系统

!!! abstract "定义 5.1（RSA 加密方案）"
    选取两个大素数 $p,q$，令 $n=pq$，$\varphi(n)=(p-1)(q-1)$。选取与 $\varphi(n)$ 互质的整数 $e$，计算 $d=e^{-1}\bmod\varphi(n)$。公钥为 $(e,n)$，私钥为 $(p,q,d)$。
    
    加密：$c=m^e\bmod n$；解密：$m'=c^d\bmod n$，其中明文 $0\le m<n$。

!!! abstract "定理 5.1（RSA 正确性）"
    设 $ed\equiv 1\pmod{\varphi(n)}$，则对任意 $0\le m<n$，有 $m^{ed}\equiv m\pmod n$。

??? note "证明"
    **要证**：对每个 $0\le m<n$ 都有 $m^{ed}\equiv m\pmod n$，其中 $ed=1+k\varphi(n)$。
    
    设 $ed=1+k(p-1)(q-1)$。先模 $p$ 讨论：若 $p\nmid m$，由费马小定理 $m^{p-1}\equiv1\pmod p$，故
    
    $$m^{ed}=m\cdot(m^{p-1})^{k(q-1)}\equiv m\pmod p;$$
    
    若 $p\mid m$，则两边模 $p$ 都为 $0$，同余式仍成立。因此 $m^{ed}\equiv m\pmod p$ 对一切 $m$ 成立。
    
    完全同理可得 $m^{ed}\equiv m\pmod q$。由于 $p,q$ 互质，$m^{ed}-m$ 同时被 $p$ 与 $q$ 整除，故被 $n=pq$ 整除，即 $m^{ed}\equiv m\pmod n$。$\square$

RSA 的安全性依赖于大整数分解的困难性：已知 $n$ 求 $p,q$ 目前没有多项式时间算法。实际使用中还需对明文做填充（如 OAEP），否则确定性加密会泄露相等明文的信息；协议层的具体用法见 [网络安全](../systems/network/security.md)。

## 例题

!!! example "例 6.1（扩展欧几里得）"
    求 $\gcd(99,78)$，并把它写成 $99x+78y$ 的形式。

??? note "解答"
    欧几里得过程：$99=1\cdot78+21$，$78=3\cdot21+15$，$21=1\cdot15+6$，$15=2\cdot6+3$，$6=2\cdot3+0$，故 $\gcd(99,78)=3$。
    
    回代：$3=15-2\cdot6=15-2(21-15)=3\cdot15-2\cdot21=3(78-3\cdot21)-2\cdot21=3\cdot78-11\cdot21=3\cdot78-11(99-78)=14\cdot78-11\cdot99$。因此 $3=99\cdot(-11)+78\cdot14$。$\square$

!!! example "例 6.2（线性同余方程）"
    解 $14x\equiv 30\pmod{100}$。

??? note "解答"
    $d=\gcd(14,100)=2$，且 $2\mid30$，故有两个解。两边除以 $2$ 得 $7x\equiv15\pmod{50}$。扩展欧几里得给出 $7\cdot43=301\equiv1\pmod{50}$，故
    
    $$x\equiv15\cdot43=645\equiv45\pmod{50}.$$
    
    在模 $100$ 下两个解为 $x=45$ 与 $x=95$。验证 $14\cdot45=630\equiv30\pmod{100}$。$\square$

!!! example "例 6.3（中国剩余定理）"
    解同余方程组 $x\equiv2\pmod3$，$x\equiv3\pmod5$，$x\equiv2\pmod7$。

??? note "解答"
    $N=3\cdot5\cdot7=105$。取 $M_1=35,M_2=21,M_3=15$，分别求逆元：$35\equiv2\pmod3$ 的逆为 $2$；$21\equiv1\pmod5$ 的逆为 $1$；$15\equiv1\pmod7$ 的逆为 $1$。于是
    
    $$x=2\cdot35\cdot2+3\cdot21\cdot1+2\cdot15\cdot1=140+63+30=233\equiv23\pmod{105}.$$
    
    验证：$23\bmod3=2$，$23\bmod5=3$，$23\bmod7=2$。$\square$

!!! example "例 6.4（RSA 加解密）"
    取 $p=61$，$q=53$，$e=17$，加密明文 $m=65$，再解密验证。

??? note "解答"
    $n=61\cdot53=3233$，$\varphi(n)=60\cdot52=3120$。用扩展欧几里得求得 $d=2753$，因为 $17\cdot2753=46801=15\cdot3120+1$。
    
    加密：$c=65^{17}\bmod3233=2790$。解密：
    
    $$2790^{2753}\bmod3233=65,$$
    
    恢复出原文。定理 5.1 对一切 $0\le m<n$ 成立，$65$ 与 $3233$ 是否互质不影响解密结果。$\square$

## 习题

1. 证明：对任意整数 $k$，$\gcd(a,b)=\gcd(a,b+ka)$，并说明欧几里得算法为什么只需递归处理余数。
2. 解同余方程 $35x\equiv10\pmod{80}$。
3. 解同余方程组 $x\equiv1\pmod4$，$x\equiv2\pmod5$，$x\equiv3\pmod7$。
4. 设 RSA 的模数 $n=pq$，证明当 $\gcd(m,n)>1$ 时 $m$ 必为 $p$ 或 $q$ 的倍数，并说明定理 5.1 的证明为何仍覆盖这种情形。

??? note "习题答案"
    **1.** 设 $d$ 是 $a,b$ 的公约数，则 $d\mid b+ka$，故 $d$ 也是 $a,b+ka$ 的公约数；反之若 $d\mid a$ 且 $d\mid b+ka$，则 $d\mid (b+ka)-ka=b$。两边的公约数集合相同，最大公约数相等。取 $k=-\lfloor a/b\rfloor$ 即得 $\gcd(a,b)=\gcd(a,a\bmod b)$，故只需对余数递归。
    
    **2.** $d=\gcd(35,80)=5$，且 $5\mid10$，故有 $5$ 个解。除以 $5$ 得 $7x\equiv2\pmod{16}$。因 $7\cdot7=49\equiv1\pmod{16}$，$x\equiv2\cdot7=14\pmod{16}$。模 $80$ 的五个解为 $x=14,30,46,62,78$。
    
    **3.** 前两个方程给出 $x\equiv17\pmod{20}$。设 $x=17+20k$，代入第三个方程得 $17+20k\equiv3\pmod7$，即 $3+6k\equiv3\pmod7$，故 $6k\equiv0\pmod7$，$k\equiv0\pmod7$。取 $k=0$ 得 $x\equiv17\pmod{140}$。
    
    **4.** 若 $\gcd(m,n)>1$，因 $n=pq$ 只有素因子 $p,q$，故 $p\mid m$ 或 $q\mid m$。定理 5.1 的证明分别讨论了 $p\nmid m$ 与 $p\mid m$ 两种情形，后者两边同为 $0$；对 $q$ 同理，因此结论对一切 $m$ 成立。

## 相关页面

- 先修：[渐进记号与算法分析](../algo/asymptotics.md)、[递归式与主定理](../algo/recurrences.md)
- 后续：[字符串匹配](string.md)、[NP 完全性](np.md)、[近似算法与随机算法](approximation.md)
- 应用：[网络安全](../systems/network/security.md)、[散列表](../ds/hash.md)
- 数学基础：[预备知识：集合、Peano 公理与可数集](../math/logic/preliminaries.md)

## 教材出处

教材：*算法导论*（CLRS 中文版，第 3 版），第 31 章“数论算法”，PDF p.557–590。
