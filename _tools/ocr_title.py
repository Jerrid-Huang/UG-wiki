import os, subprocess
os.environ['TESSDATA_PREFIX']='/home/uker/tessdata'
import fitz
jobs={'compilers-tsinghua':('编译原理 (清华大学出版社)',range(0,8)),'logic':('数理逻辑',range(0,8)),'num-analysis':('数值分析',range(0,6))}
for slug,(fn,pgs) in jobs.items():
    d=fitz.open('/home/uker/my/textbooks/'+fn+'.pdf')
    out=[]
    for i in pgs:
        pix=d[i].get_pixmap(dpi=350); png='/tmp/t_%s.png'%slug; pix.save(png)
        r=subprocess.run(['tesseract',png,'stdout','-l','chi_sim','--psm','3'],capture_output=True,text=True)
        out.append('===== PAGE %d =====\n'%(i+1)+r.stdout)
        os.remove(png)
    open('/home/uker/my/wiki/_src/%s/title_ocr.txt'%slug,'w',encoding='utf-8').write('\n'.join(out))
    print('done',slug)
