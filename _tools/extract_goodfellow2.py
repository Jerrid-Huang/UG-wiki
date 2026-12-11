
import os, re, sys, json
from bs4 import BeautifulSoup
SRC='/home/uker/my/wiki/tmp/textbooks/Goodfellow_DeepLearning_html'
OUT='/home/uker/my/wiki/_src/new2/goodfellow'
os.makedirs(OUT, exist_ok=True)
order=['intro','linear_algebra','prob','numerical','ml_basics','mlp','deep_models','regularization',
       'optimization','convnets','rnn','guidelines','applications','autoencoders','linear_factors',
       'graphical_models','inference','generative_models','acknowledgements']
files=sorted(os.listdir(os.path.join(SRC,'contents')))
counts={}
for f in files:
    if not f.endswith('.html'): continue
    slug=f[:-5]
    html=open(os.path.join(SRC,'contents',f),encoding='utf-8',errors='ignore').read()
    soup=BeautifulSoup(html,'html.parser')
    for t in soup(['script','style','nav']): t.decompose()
    # 正文通常在 div.body 或 div.section
    body=soup.find('div', class_='body') or soup.find('div', class_='section') or soup.body or soup
    txt=body.get_text('\n')
    txt=re.sub(r'\n{3,}','\n\n',txt)
    txt=re.sub(r'[ \t]{2,}',' ',txt).strip()
    counts[slug]=len(txt)
    open(os.path.join(OUT, slug+'.txt'),'w',encoding='utf-8').write(txt)
print(json.dumps(counts, ensure_ascii=False, indent=0))
print('total chars', sum(counts.values()))
