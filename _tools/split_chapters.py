import re, sys, os
def split(full, outdir, pattern=r'^第\s*([0-9]+)\s*章\s*(.*)$', maxch=99):
    lines = open(full, encoding='utf-8').read().split('\n')
    chapters = []  # (num, start_line)
    cur = None
    for i, l in enumerate(lines):
        m = re.match(pattern, l.strip())
        if m:
            num = int(m.group(1))
            if num != cur:
                chapters.append((num, i))
                cur = num
    # merge: keep first occurrence of each chapter number
    seen = set(); keep = []
    for num, ln in chapters:
        if num in seen: continue
        seen.add(num); keep.append((num, ln))
    keep.sort(key=lambda x: x[1])
    os.makedirs(outdir, exist_ok=True)
    for idx, (num, ln) in enumerate(keep):
        end = keep[idx+1][1] if idx+1 < len(keep) else len(lines)
        body = '\n'.join(lines[ln:end]).strip()
        p = os.path.join(outdir, 'ch%02d.txt' % num)
        open(p, 'w', encoding='utf-8').write(body + '\n')
        print('ch%02d: lines %d-%d (%d chars)' % (num, ln+1, end, len(body)))
    if not keep:
        print('no chapter headings found')
if __name__ == '__main__':
    split(sys.argv[1], sys.argv[2])
