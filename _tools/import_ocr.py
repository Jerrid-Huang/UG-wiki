#!/usr/bin/env python3
"""把 cluster OCR 的整本 txt（页以「===== 第 N 页 =====」分隔）拆成每页一个文件。

用法：python3 _tools/import_ocr.py <book.txt> <slug> [--out _src/ocr5]
产出：<out>/<slug>/page_0001.txt ... 与 full.txt
同时做一次保险清洗：去掉 <BLOCK>…<FORK> 与残留 HTML 标签、连续空行。
"""
import argparse, re, sys
from pathlib import Path

BLOCK_RE = re.compile(r"<BLOCK>\s*([a-zA-Z_]+)?\s*\[\s*[\d,\s]+\s*\]\s*<FORK>")
TAG_RE = re.compile(r"</?(?:table|tr|td|th|html|body|thead|tbody|div|span|p|br)\b[^>]*>")

def clean(s: str) -> str:
    s = BLOCK_RE.sub("", s)
    s = s.replace("<PAGE>", "").replace("<FORK>", "").replace("<BLOCK>", "")
    s = TAG_RE.sub("", s)
    s = re.sub(r"</[a-zA-Z]+>", "", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("txt"); ap.add_argument("slug")
    ap.add_argument("--out", default="_src/ocr5")
    a = ap.parse_args()
    raw = Path(a.txt).read_text(encoding="utf-8", errors="ignore")
    parts = re.split(r"^===== 第 (\d+) 页 =====$", raw, flags=re.M)
    # parts[0] 是首页分隔符前的内容
    pages = []
    it = iter(parts[1:])
    for num, body in zip(it, it):
        pages.append((int(num), clean(body)))
    pages.sort()
    d = Path(a.out) / a.slug
    d.mkdir(parents=True, exist_ok=True)
    full = []
    for n, body in pages:
        (d / f"page_{n:04d}.txt").write_text(body + "\n", encoding="utf-8")
        full.append(f"===== PAGE {n} =====\n{body}\n")
    (d / "full.txt").write_text("\n".join(full), encoding="utf-8")
    empty = sum(1 for n, b in pages if not b.strip())
    print(f"{a.slug}: {len(pages)} pages, empty {empty} -> {d}")

main()
