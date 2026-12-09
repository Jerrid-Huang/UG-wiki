#!/bin/bash
cd /home/uker/my/wiki || exit 1
echo '=== 1. 逐页规范 ==='
/home/uker/.local/bin/python3 _tools/check_page.py 2>&1 | tail -2
echo '=== 2. 命题与目标句 ==='
/home/uker/.local/bin/python3 _tools/audit_claim.py 2>&1 | tail -1
echo '=== 3. 站内链接 ==='
/home/uker/.local/bin/python3 _tools/check_links.py
echo '=== 4. 构建 ==='
/home/uker/.local/bin/mkdocs build --strict 2>&1 | grep -E 'WARNING|ERROR|built' | tail -3
echo '=== 5. 统计 ==='
/home/uker/.local/bin/python3 _tools/summary.py | head -3
echo '=== 6. 渲染体检 ==='
/home/uker/.local/bin/python3 _tools/check_math_render.py 2>&1 | tail -2