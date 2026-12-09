#!/usr/bin/env python3
import os, re, glob, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
rows = []
for f in sorted(glob.glob(os.path.join(DOCS, "**", "*.md"), recursive=True)):
    rel = os.path.relpath(f, DOCS)
    if os.path.basename(f) in ("index.md", "guide.md"):
        continue
    t = open(f, encoding="utf-8").read()
    if "本页为占位页" in t:
        rows.append({"path": rel, "stub": True, "lines": 0, "abstract": 0, "details": 0, "links": 0, "h2": 0})
        continue
    lines = [l for l in t.split("\n") if l.strip()]
    rows.append({
        "path": rel, "stub": False, "lines": len(lines),
        "abstract": len(re.findall(r"^!!! abstract", t, re.M)),
        "details": len(re.findall(r"^\?\?\? note", t, re.M)),
        "links": len(re.findall(r"\]\([^)]+\.md", t)),
        "h2": len(re.findall(r"^## ", t, re.M)),
    })
stubs = [r for r in rows if r["stub"]]
done = [r for r in rows if not r["stub"]]
print("总页数 %d，已完成 %d，待写 %d" % (len(rows), len(done), len(stubs)))
if done:
    import statistics
    print("已完成页：平均 %d 行，中位 %d 行；abstract 中位 %d；details 中位 %d；链接中位 %d" % (
        statistics.mean([r["lines"] for r in done]),
        statistics.median([r["lines"] for r in done]),
        statistics.median([r["abstract"] for r in done]),
        statistics.median([r["details"] for r in done]),
        statistics.median([r["links"] for r in done])))
    weak = [r for r in done if r["lines"] < 80 or r["details"] < 1 or r["abstract"] < 2]
    if weak:
        print("\n偏弱页面：")
        for r in weak:
            print("  %-60s lines=%d abstract=%d details=%d" % (r["path"], r["lines"], r["abstract"], r["details"]))
if stubs and "--stubs" in sys.argv:
    print("\n待写：")
    for r in stubs:
        print("  " + r["path"])
if "--json" in sys.argv:
    open(os.path.join(ROOT, "_meta", "page_stats.json"), "w", encoding="utf-8").write(json.dumps(rows, ensure_ascii=False, indent=1))
