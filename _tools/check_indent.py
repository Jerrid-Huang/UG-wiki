#!/usr/bin/env python3
"""检测 admonition / details 块内被真空行（0 空格）提前截断的情况。"""
import os, re, glob, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
FIX = "--fix" in sys.argv
hdr = re.compile(r"^(!!!|\?\?\?)\s+\S")
total_bad = 0
files_bad = 0
for f in sorted(glob.glob(os.path.join(DOCS, "**", "*.md"), recursive=True)):
    lines = open(f, encoding="utf-8").read().split("\n")
    changed = False
    i = 0
    bad_here = 0
    while i < len(lines):
        if hdr.match(lines[i]):
            i += 1
            while i < len(lines):
                l = lines[i]
                if l == "":
                    # 真空行：判断块是否被截断
                    j = i + 1
                    while j < len(lines) and lines[j].strip() == "":
                        j += 1
                    if j < len(lines) and lines[j].startswith("    "):
                        bad_here += 1
                        if FIX:
                            lines[i] = "    "
                            changed = True
                    else:
                        break
                elif l.startswith("    "):
                    pass
                else:
                    break
                i += 1
            continue
        i += 1
    if bad_here:
        files_bad += 1
        total_bad += bad_here
        print("%s: %d 处" % (os.path.relpath(f, DOCS), bad_here))
        if changed:
            open(f, "w", encoding="utf-8").write("\n".join(lines))
print("总计 %d 个文件、%d 处" % (files_bad, total_bad))
