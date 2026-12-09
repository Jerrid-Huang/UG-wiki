#!/usr/bin/env python3
"""逐页检查教材知识库的 markdown 规范。

用法：
    python3 _tools/check_page.py docs/math/graph-theory/basics.md
    python3 _tools/check_page.py docs/math/graph-theory/*.md
无参数时检查 docs 下所有 .md 文件。
"""
import sys, os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
FENCE = chr(96) * 3

def strip_code(text):
    out, fence = [], False
    for line in text.split("\n"):
        if line.strip().startswith(FENCE):
            fence = not fence
            out.append("")
            continue
        out.append("" if fence else line)
    return out

def check(path):
    errs, warns = [], []
    text = open(path, encoding="utf-8").read()
    lines = strip_code(text)

    h1 = [l for l in lines if l.startswith("# ")]
    if len(h1) != 1:
        errs.append("H1 标题数量应为 1，实际 %d" % len(h1))
    elif lines.index(h1[0]) > 0:
        errs.append("H1 之前存在非空内容")

    h2 = [l for l in lines if l.startswith("## ")]
    if len(h2) < 3:
        errs.append("二级小节过少（%d < 3）" % len(h2))
    if not any(re.match(r"^##\s*(教材出处|出处|参考)", h) for h in h2):
        warns.append("缺少“## 教材出处”小节")

    det = [i for i, l in enumerate(lines) if re.match(r"^\?\?\?\s*\S", l)]
    if not det:
        errs.append("没有任何折叠块（??? note），本站所有证明必须折叠")
    for i in det:
        l = lines[i]
        if l.startswith("???+"):
            errs.append("第 %d 行使用了 ???+（默认展开），应改为 ???" % (i + 1))
        if not re.match(r'^\?\?\?\s+(note|example|abstract|tip|warning|info|question)\s+"[^"]+"\s*$', l):
            errs.append("第 %d 行折叠块标题格式不规范：%s" % (i + 1, l))
        j = i + 1
        while j < len(lines) and lines[j].strip() == "":
            j += 1
        if j < len(lines) and not lines[j].startswith("    "):
            errs.append("第 %d 行的折叠块内容未缩进 4 空格" % (i + 1))

    for i, l in enumerate(lines):
        if re.match(r"^(证明|证毕|Proof)\s*[:：。]", l) or l.strip() in ("**证明**", "**证毕**"):
            errs.append("第 %d 行：证明出现在正文，必须放进 ??? note \"证明\" 折叠块" % (i + 1))
        if re.match(r"^(\*\*)?(证明|推导)(\*\*)?\s*$", l):
            errs.append("第 %d 行：疑似正文中的证明标题，必须折叠" % (i + 1))

    for i, l in enumerate(lines):
        if re.match(r"^!!!\s+", l):
            if not re.match(r'^!!!\s+(abstract|example|note|tip|warning|info|success|failure|question|quote|bug|todo|danger|attention|caution|error|hint|important|seealso|summary)\s+"[^"]+"\s*$', l):
                errs.append("第 %d 行 admonition 格式不规范：%s" % (i + 1, l))
            j = i + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j < len(lines) and not lines[j].startswith("    "):
                errs.append("第 %d 行 admonition 内容未缩进 4 空格" % (i + 1))

    body = "\n".join(lines)
    if body.count("$$") % 2:
        errs.append("$$ 定界符不成对（出现 %d 次）" % body.count("$$"))
    inline = re.findall(r"(?<!\\)\$(?!\$)", body)
    if len(inline) % 2:
        warns.append("行内 $ 数量为奇数（%d），可能有未闭合公式" % len(inline))
    for i, l in enumerate(lines):
        if re.match(r"^\\\[|^\\\(", l):
            errs.append("第 %d 行使用了方括号/圆括号定界符，请用 $$ 与 $" % (i + 1))

    for i, l in enumerate(lines):
        for bad in ("待编写", "TODO", "此处省略", "TBD"):
            if bad in l:
                errs.append("第 %d 行含占位标记：%s" % (i + 1, bad))

    base = os.path.dirname(path)
    for m in re.finditer(r"\[[^\]]*\]\(([^)#]+?\.md)(#[^)]*)?\)", body):
        tgt = os.path.normpath(os.path.join(base, m.group(1)))
        if not os.path.exists(tgt):
            errs.append("链接目标不存在：%s" % m.group(1))

    links = re.findall(r"\]\(([^)]+\.md)", body)
    if len(links) < 3:
        warns.append("站内链接偏少（%d < 3）" % len(links))

    substantive = [l for l in lines if l.strip()]
    n = len(substantive)
    if n < 80:
        warns.append("正文行数偏少（%d < 80）" % n)
    if n > 420:
        warns.append("正文行数偏多（%d > 420）" % n)

    return errs, warns, n

def main(argv):
    files = argv[1:] if len(argv) > 1 else sorted(glob.glob(os.path.join(DOCS, "**", "*.md"), recursive=True))
    files = [f for f in files if os.path.basename(f) not in ("index.md", "guide.md", "about.md", "all-pages.md")]
    bad = 0
    for f in files:
        rel = os.path.relpath(f, DOCS)
        errs, warns, n = check(f)
        if errs:
            bad += 1
            print("FAIL %s  (%d 行)" % (rel, n))
            for e in errs:
                print("   x " + e)
            for w in warns:
                print("   ! " + w)
        else:
            print("PASS %s  (%d 行)%s" % (rel, n, ("  [%d warn]" % len(warns)) if warns else ""))
    print("\n%d/%d 通过" % (len(files) - bad, len(files)))
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
