# UG-wiki

**UG-wiki（undergraduate wiki）** 是一个面向本科课程的知识库：把三十余部教材与讲义的知识点，按 **数学 / 物理 / 计算机** 三大模块重组为 **240 个** OI-Wiki 风格的知识页面。页面只讲知识本身，不引用具体教材。

定义与定理常驻正文，**所有证明、推导、解答默认折叠**——先把结论读通，需要细节时再展开证明。

[![deploy](https://github.com/Jerrid-Huang/UG-wiki/actions/workflows/deploy.yml/badge.svg)](https://github.com/Jerrid-Huang/UG-wiki/actions/workflows/deploy.yml)
[![MkDocs](https://img.shields.io/badge/MkDocs-1.6-526CFE?logo=materialformkdocs)](https://www.mkdocs.org/)
[![Material](https://img.shields.io/badge/theme-Material%209-4B6BFB)](https://squidfunk.github.io/mkdocs-material/)
[![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY--SA%204.0-green)](LICENSE)

在线站点：<https://jerrid-huang.github.io/UG-wiki/>

## 目录

```text
数学（60）   数理逻辑 5 · 数值线性代数 8 · 数值分析 7 · 概率与随机过程 9 · 数学物理方法 11
             最优化 16 · 图论 16 · 线性代数 7 · 实分析 5 · 常微分方程 4 · 形式逻辑 2
物理（55）   量子物理 10 · 量子力学 9 · 经典力学 4 · 电磁学 8 · 电路理论 5 · 电子电路 19
计算机（82） 数据结构 9 · 算法 16 · 专题 6 · 计算系统 34（组成 9 / OS 12 / 网络 10 / 数据库 3）· 编译原理 8 · 机器学习 9
```

外加[阅读指南](docs/guide.md)、[附录](docs/appendix/index.md)（全站索引、符号表、术语表、教材页码对照、学习路线图）与[关于本站](docs/about.md)。

## 规模

| 指标 | 数值 |
| :--- | ---: |
| 知识点页面 | 413 |
| 有效内容行数 | ≈ 54,854 行 |
| 字符数 | ≈ 500 万 |
| 定义 / 定理框 | 3,994 个 |
| 折叠块（证明、推导、解答、答案） | 3,675 个 |
| 例题 | 1,207 个 |
| 站内交叉链接 | 6,087 条 |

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
├── index.md              首页（三大模块卡片 + 模块一览）
├── guide.md              阅读指南（标记约定、符号、引用方式）
├── about.md              制作说明（数据来源、流程、规模、质控、维护）
├── math/                 数学：logic / numerical-linear-algebra / numerical-analysis / probability / math-physics
├── opt/                  最优化：凸分析、最优性、对偶、梯度法与牛顿法、ALM/ADMM、随机优化
├── graph/                图论：结构理论与最短路 / 最小生成树 / 网络流算法
├── physics/              物理：量子物理
├── electronics/          电子电路：digital / analog
├── ds/ algo/ misc/       数据结构、算法、专题
├── systems/              计算系统：ics / os / network
├── compiler/             编译原理
├── appendix/             附录：全页索引 / 符号表 / 术语表 / 教材索引 / 路线图
└── assets/               自定义 CSS、MathJax 配置与本地 MathJax 包
_meta/                    站点计划 site_plan.json、写作规范 STYLE.md / STYLE_AUDIT.md
_tools/                   逐页规范检查、命题审计、统计、链接与渲染体检脚本
mkdocs.yml                导航（3 模块 / 11 子模块）、主题、Markdown 扩展、搜索配置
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
| 出处 | `## 教材出处` | 书名 + 讲次/章号 + PDF 页码 |

每页固定骨架：导语 → 前置与后续 → 3–6 个编号小节（定义 → 直觉 → 定理 → 折叠证明）→ 例题 → 习题 → 相关页面 → 教材出处。

## 质量校验

```bash
python3 _tools/check_page.py docs/**/*.md   # 逐页规范：标题/小节/折叠/admonition 缩进/公式配对/链接存在
python3 _tools/audit_claim.py <页面...>    # 命题与目标句：折叠块上方必须有编号命题，块首必须写「要证」
python3 _tools/check_links.py              # 全站断链
python3 _tools/lint_blockmath.py           # 块级公式与正文之间必须留空行
bash    _tools/final_check.sh              # 上述全部 + strict 构建 + 统计 + 渲染体检
```

当前状态：`check_page` 240/240 通过、命题审计 0 违规、站内链接 0 断链、`mkdocs build --strict` 零警告。

## 贡献

1. 在对应模块目录新建 `.md`，按上面的体例书写（**证明一律放进 `??? note`**，并在块首写「要证」什么）；
2. 在 `mkdocs.yml` 的 `nav` 中登记，并在所属子模块的 `index.md` 表格里补一行；
3. 跑 `python3 _tools/check_page.py <新文件>`、`python3 _tools/audit_claim.py <新文件>` 与 `mkdocs build --strict`；
4. 提 PR。CI 会用 strict 模式重建，任何断链或未登记页面都会失败。

## 许可

- 构建脚本、配置与主题定制：**MIT**（见 [LICENSE](LICENSE)）；
- `docs/` 下的 Markdown 正文：**CC BY-SA 4.0**；
- 本站是对下列教材的**再组织**（重写叙述顺序、补动机与例题、把证明移入折叠块），不收录原书正文，原书著作权归各自作者与出版方：算法导论（CLRS）、图论导引（West）、数值分析（Kincaid & Cheney）、数值线性代数（徐树方等）、随机过程、数理逻辑（汪芳庭）、数学物理方法（严镇军）、计算机系统概论（Patt & Patel）、操作系统概念（Silberschatz 等）、计算机网络：自顶向下方法（Kurose & Ross）、编译原理（陈意云；王生原等）、电子技术基础·数字部分（康华光）、模拟电子技术基础（陈大钦）、量子物理（讲义）、优化理论基础（中科大讲义）。

书目、页数与章节—页面映射见 [docs/appendix/sources.md](docs/appendix/sources.md)。
