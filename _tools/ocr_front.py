import os, subprocess, sys
os.environ['TESSDATA_PREFIX']='/home/uker/tessdata'
os.makedirs('/home/uker/tessdata',exist_ok=True)
dl='/home/uker/tessdata/chi_sim.traineddata'
if not os.path.exists(dl):
    subprocess.run(['curl','-sL','-o',dl,'https://raw.githubusercontent.com/tesseract-ocr/tessdata_fast/main/chi_sim.traineddata'],check=True)
    print('downloaded',os.path.getsize(dl))
import fitz
BOOKS={'数值分析':'num-analysis','数值线性代数':'num-linalg','数字电路':'digital-circuits','模拟电路':'analog-circuits','编译原理':'compilers'}
for fn,slug in BOOKS.items():
    d=fitz.open('/home/uker/my/textbooks/'+fn+'.pdf')
    out=[]
    for i in range(min(24,d.page_count)):
        pg=d[i]
        pix=pg.get_pixmap(dpi=300)
        png=f'/tmp/ocr_{slug}_{i}.png'
        pix.save(png)
        r=subprocess.run(['tesseract',png,'stdout','-l','chi_sim','--psm','6'],capture_output=True,text=True)
        out.append(f'===== PAGE {i+1} =====\n'+r.stdout)
        os.remove(png)
    with open(f'/home/uker/my/wiki/_src/{slug}/front_ocr.txt','w',encoding='utf-8') as f:
        f.write('\n'.join(out))
    print('OCR done',slug)
