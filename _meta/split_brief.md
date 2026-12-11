# 页面拆分规范（本轮）

目标：把「一页讲多个主题」的大页拆成 OI-Wiki 那样的小页——单页 70–130 个非空行、4–6 个二级小节、一个主题讲透。

## 拆分方式（固定套路）
1. **原页保留为概览页**：保留 H1 与导语（可微调），把原来的大部分内容**搬走**，只留：导语 2–3 句、`!!! tip "前置与后续"`、一张「本页内容」表（链接到拆分后的各页 + 一句话概括）、可选的 1 个短例题、`## 相关页面`。整页 40–70 非空行。
2. **新页 2–3 个**：文件名用原文件名加语义后缀，例如 `convex-sets.md` → `convex-sets-basics.md`、`convex-sets-operations.md`；`gradient-descent.md` → `gradient-descent-stepsize.md`、`gradient-descent-convergence.md`。每个新页 70–130 非空行。
3. **新页结构**（照现有风格）：
   - `# 标题`
   - 导语 2–3 句：这一页回答什么问题
   - `!!! tip "前置与后续"`：指向前置页与后续页（同子模块的兄弟页要互链）
   - 4–6 个编号二级小节（`## 1. …`）
   - `## 例题`：1–2 个 `!!! example` + 折叠解答
   - `## 习题`：2–3 题 + `??? note "习题答案"`
   - `## 相关页面`：4–6 条
4. **不要**出现「教材」「讲义」「书」「作者」「页码」「第 N 章」「## 教材出处」。

## 数学写作要求
- 定义/定理/命题用 `!!! abstract "定义 1.1（名称）"`，编号按「小节号.同类型序号」；
- 证明用 `??? note "证明"`，块内固定：`**要证**：…` → `**已知**：…`（带编号引用）→ `**第一步**：…` → `**结论**：… $\square$`；
- 禁止「显然/易得/即得/同理/容易验证」，一律写出代入或点名引用；
- 行内公式 `$...$`；块级 `$$...$$` 独占一行，前后各留一个空行（在 admonition 内空行要缩进 4 空格）；
- 表格单元格里不要写含 `|` 的公式，用 `\lvert … \rvert`。

## 交付时必须做
1. 新页与概览页全部通过：`/home/uker/.local/bin/python3 _tools/check_page.py <文件…>` → PASS；
2. `python3 _tools/audit_claim.py` → `SUMMARY: 0 violations`；
3. 更新**所在子模块的 index.md**：表格加新行（页面/一句话内容），阅读顺序串起新页；
4. 全站链接检查：`python3 _tools/check_links.py` → `broken links: 0`（旧链接指向原页仍然有效，因为原页保留）；
5. 在 `/home/uker/my/wiki/_meta/split_log.tsv` **追加一行**（制表符分隔）：`子模块目录<TAB>原页相对路径<TAB>新页1;新页2<TAB>建议分组名1;建议分组名2`，例如 `opt	opt/convex-sets.md	opt/convex-sets-basics.md;opt/convex-sets-operations.md	凸集基础;保凸运算`。

## 注意
- 只动你负责的那一页及其新页、index.md、split_log.tsv；不要改 mkdocs.yml（导航由主代理统一生成）；
- 不要把原页删掉；不要改动其他学科的页面。
