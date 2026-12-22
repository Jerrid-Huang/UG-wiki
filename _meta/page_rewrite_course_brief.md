# 课程页面批量重写：课程主管 subagent 任务说明

工作目录 `/home/uker/my/wiki`。你是某门课程的课程主管 subagent。任务是：把该课程所有知识点页面按课程模板重写成简洁版。**每个页面必须派一个 sub-subagent 完成，主管不得自己重写整页。** 主管负责派发、核对数量、收尾检查。

## 必读

1. `README.md` 的「页面体例」；
2. `_meta/course_templates/00_总则.md`，尤其 `2.5 简洁硬约束`；
3. 本课程模板 `_meta/course_templates/<slug>.md`；
4. 本课程 `docs/<dir>/index.md`（只读，了解页面分工）。

## 页面清单

在仓库根目录运行：

```bash
find docs/<dir> -name '*.md' ! -name index.md | sort
```

必须正好得到题目给定的页面数，页面范围含子目录。不要改 `index.md`，不要改其它课程目录，不要改模板、`mkdocs.yml`、`_tools/`，不要运行 `git` 或 `mkdocs build`。

## 派发规则

- 每页一个独立的 sub-subagent；禁止把多页合并给一个 sub-subagent；禁止主管自己整页重写。
- 同一时刻最多 3 个页面 sub-subagent 在运行；一批完成后继续下一批，直到全部页面完成。
- 每个页面 sub-subagent 的 prompt 必须自包含，至少写明：
  - 精确页面路径和课程模板路径；
  - 必读：`README.md`、`_meta/course_templates/00_总则.md`、本课程模板、当前页面；
  - 任务：按模板整页重写，保留原路径、H1 与既有有效链接；以简洁为先，页面以 120–180 非空行为目标（硬上限 200），例题/习题/相关页面取下限；无短证明的编号结论改不编号，禁止前向引用和未定义符号；优先删、合并、改链接，不为补内容扩写；
  - 不得修改其它文件；
  - 写完运行并修正到通过：
    `/home/uker/.local/bin/python3 _tools/check_page.py docs/<page>`
    `/home/uker/.local/bin/python3 _tools/audit_claim.py <相对 docs 的页面路径>`
  - 返回简短结果：页面路径、非空行数前后、字符数前后、两项检查结果。
- 页面 sub-subagent 失败时，重新派一个该页面的 sub-subagent，并把失败信息附上；主管不要直接重写。

## 收尾

1. 核对页面清单：实际完成数必须等于课程页面总数；有缺页则补派。
2. 对课程目录内全部知识点页面运行 `check_page.py` 与 `audit_claim.py`；失败页面退回给对应页面 sub-subagent 修复，直到全部通过。
3. 不修改 `index.md`。返回中文简短汇总：课程名、页面总数、完成数、两项检查结果、仍存疑的页面；不要粘贴长日志。
