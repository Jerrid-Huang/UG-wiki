# UG-wiki

**UG-wiki（undergraduate wiki）** 是一个面向本科课程的知识库：把三十余部教材与讲义的知识点，按 **数学 / 物理 / 电子与信息 / 计算机** 四大模块重组为 **505 个** OI-Wiki 风格的知识页面。页面只讲知识本身，不引用具体教材。

定义与定理常驻正文，**所有证明、推导、解答默认折叠**——先把结论读通，需要细节时再展开证明。

[![deploy](https://github.com/Jerrid-Huang/UG-wiki/actions/workflows/deploy.yml/badge.svg)](https://github.com/Jerrid-Huang/UG-wiki/actions/workflows/deploy.yml)
[![MkDocs](https://img.shields.io/badge/MkDocs-1.6-526CFE?logo=materialformkdocs)](https://www.mkdocs.org/)
[![Material](https://img.shields.io/badge/theme-Material%209-4B6BFB)](https://squidfunk.github.io/mkdocs-material/)
[![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY--SA%204.0-green)](LICENSE)

在线站点：<https://jerrid-huang.github.io/UG-wiki/>

## 目录

```text
数学（234）    分析与方程 71（数学分析 16 · 微积分 11 · 实分析 14 · 复变函数 17 · 常微分方程 7 · 泛函分析 6）
               代数与离散 38（线性代数 19 · 数理逻辑 6 · 形式逻辑 2 · 图论 11）
               概率与统计 24（概率与随机过程 13 · 数理统计 11）
               计算数学与运筹 84（数值分析 10 · 数值线性代数 8 · 最优化 49 · 运筹学 17）
               交叉与应用 17（数学物理方法 11 · 机器学习数学基础 6）
物理（84）     经典物理 43（经典力学 13 · 热学 3 · 电磁学 17 · 光学 10）
               近代与量子 41（原子与近代物理 9 · 量子物理 11 · 量子力学 21）
电子与信息（48） 电路与电子 39（电路分析 7 · 模拟电子技术 23 · 数字电子技术 9）· 信号与系统 9
计算机（139）   计算机基础 47（数据结构 17 · 算法 30）
               计算机系统 66（系统概论 9 / 组成 8 / 操作系统 20 / 网络 15 / 数据库 14）
               语言与智能 26（编译原理 8 · 机器学习 18）
```

外加[阅读指南](docs/guide.md)与[附录](docs/appendix/index.md)（全站索引、术语表、学习路线图）。

## 规模

| 指标 | 数值 |
| :--- | ---: |
| 知识点页面 | 505 |
| 有效内容行数 | ≈ 69,563 行 |
| 字符数 | ≈ 637 万 |
| 定义 / 定理框 | 5,214 个 |
| 折叠块（证明、推导、解答、答案） | 4,579 个 |
| 例题 | 1,487 个 |
| 站内交叉链接 | 7,885 条 |

## 本地构建

```bash
python3 -m pip install mkdocs==1.6.1 mkdocs-material==9.7.7
mkdocs build --strict          # 生成静态站点到 site/
mkdocs serve -a 0.0.0.0:8765   # 本地预览 http://127.0.0.1:8765
```

公式由 MathJax 3 渲染，完整的 TeX 扩展包随站点本地提供（`docs/assets/javascripts/mathjax/tex-svg-full.js`，2.2 MB），**离线可用、不依赖 CDN**。

## 仓库结构

```text
docs/
├── index.md              首页（四大模块卡片 + 模块一览）
├── guide.md              阅读指南（标记约定、符号与分类）
├── math/                 数学：analysis / calculus / real-analysis / complex-analysis / ode / functional-analysis
│                          linear-algebra / logic / logic-formal / graph
│                          probability / statistics
│                          numerical-analysis / numerical-linear-algebra / opt / or
│                          math-physics / ml-math
├── physics/              物理：mechanics / thermal / electromagnetism / optics / modern / quantum / qm
├── electronics/          电子与信息：circuits / analog / digital / signals
├── cs/                   计算机：ds / algo（含 graph、topics） / systems / compiler / ml
├── appendix/             附录：全页索引 / 术语表 / 学习路线图
└── assets/               自定义 CSS、MathJax 配置与本地 MathJax 包
_meta/                    站点计划 site_plan.json、写作规范 STYLE.md / STYLE_AUDIT.md
_tools/                   逐页规范检查、命题审计、统计、链接与渲染体检脚本
mkdocs.yml                导航（4 模块 / 12 领域）、主题、Markdown 扩展、搜索配置
.github/workflows/        CI：strict 构建 + 部署到 gh-pages
```

> 教材抽取出的中间文本（`_src/`，22 MB，含原书正文）不在仓库中，`.gitignore` 已排除。

## 页面体例

| 元素 | 写法 | 行为 |
| :--- | :--- | :--- |
| 定义 / 定理 | `!!! abstract "定理 2.1（名称）"` | 常驻展开 |
| 证明 / 推导 / 解答 | `??? note "证明"` | **默认折叠**，块首写明「**要证**：…」，块末给出结论 |
| 例题 | `!!! example "例 3.1"` | 常驻展开，解答折叠 |
| 习题 | `## 习题` + `??? note "习题答案"` | 答案折叠 |

每页固定骨架：导语 → 前置与后续 → 4–6 个编号小节（定义 → 直觉 → 定理 → 折叠证明）→ 例题 → 习题 → 相关页面。

简洁要求：单页以 120–180 个非空行为目标（硬上限 200）；例题 2–3、习题 2–3、相关页面 3–5；无短证明的编号结论改为不编号或链接，不为补内容扩写。

## 质量校验

```bash
python3 _tools/check_page.py docs/**/*.md   # 逐页规范：标题/小节/折叠/admonition 缩进/公式配对/链接存在
python3 _tools/audit_claim.py <页面...>    # 命题与目标句：折叠块上方必须有编号命题，块首必须写「要证」
python3 _tools/check_links.py              # 全站断链
python3 _tools/lint_blockmath.py           # 块级公式与正文之间必须留空行
bash    _tools/final_check.sh              # 上述全部 + strict 构建 + 统计 + 渲染体检
```

当前状态：`check_page` 507/507 通过、命题审计 0 违规、站内链接 0 断链、`mkdocs build --strict` 零警告。

## 贡献

1. 在对应模块目录新建 `.md`，按上面的体例书写（**证明一律放进 `??? note`**，并在块首写「要证」什么）；
2. 在 `mkdocs.yml` 的 `nav` 中登记，并在所属子模块的 `index.md` 表格里补一行；
3. 跑 `python3 _tools/check_page.py <新文件>`、`python3 _tools/audit_claim.py <新文件>` 与 `mkdocs build --strict`；
4. 提 PR。CI 会用 strict 模式重建，任何断链或未登记页面都会失败。

## 许可

- 构建脚本、配置与主题定制：**MIT**（见 [LICENSE](LICENSE)）；
- `docs/` 下的 Markdown 正文：**CC BY-SA 4.0**；
- 本站是对多部本科数学、物理、计算机教材与讲义的**再组织**（重写叙述顺序、补动机与例题、把证明移入折叠块），不收录原书正文，原书著作权归各自作者与出版方。
