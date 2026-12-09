import os, subprocess
os.environ['TESSDATA_PREFIX']='/home/uker/tessdata'
import fitz
jobs={'digital-circuits':('数字电路',list(range(0,20))),'analog-circuits':('模拟电路',list(range(0,20))),'compilers':('编译原理',list(range(0,24)))}
for slug,(fn,pgs) in jobs.items():
    d=fitz.open('/home/uker/my/textbooks/'+fn+'.pdf')
    out=[]
    for i in pgs:
        if i>=d.page_count: break
        pix=d[i].get_pixmap(dpi=400); png=f'/tmp/o2_{slug}.png'; pix.save(png)
        r=subprocess.run(['tesseract',png,'stdout','-l','chi_sim','--psm','3'],capture_output=True,text=True)
        out.append(f'===== PAGE {i+1} =====\n'+r.stdout)
        os.remove(png)
    open(f'/home/uker/my/wiki/_src/{slug}/front_ocr2.txt','w',encoding='utf-8').write('\n'.join(out))
    print('done',slug)
