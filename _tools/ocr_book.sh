#!/bin/bash
# 用法: ocr_book.sh <pdf> <slug> [maxpage]
set -u
PDF="$1"; SLUG="$2"; MAX="${3:-0}"
OUT=/home/uker/my/wiki/_src/ocr3/$SLUG
mkdir -p "$OUT" /tmp/ocrpng_$SLUG
N=$(pdfinfo "$PDF" 2>/dev/null | awk '/^Pages:/{print $2}')
[ -z "${N:-}" ] && N=1
[ "$MAX" -gt 0 ] && [ "$MAX" -lt "$N" ] && N=$MAX
export TESSDATA_PREFIX=/home/uker/tessdata
seq 1 $N | xargs -P 12 -I{} sh -c '
  p={}
  img=/tmp/ocrpng_'"$SLUG"'/p$p
  [ -s /home/uker/my/wiki/_src/ocr3/'"$SLUG"'/page_$(printf %04d $p).txt ] && exit 0
  pdftoppm -f $p -l $p -r 300 -png -singlefile "'"$PDF"'" $img 2>/dev/null || exit 0
  [ -s $img.png ] || exit 0
  tesseract $img.png stdout -l chi_sim --psm 3 2>/dev/null > /home/uker/my/wiki/_src/ocr3/'"$SLUG"'/page_$(printf %04d $p).txt
  rm -f $img.png
'
echo "$SLUG done: $(ls "$OUT" | wc -l) pages"