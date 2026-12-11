import re,html,sys,difflib
import sys
d=open(sys.argv[1] if len(sys.argv)>1 else 'draft.md').read()
d=re.sub(r'<!--.*?-->','',d,flags=re.S)
d=re.sub(r'!\[([^\]]*)\]\([^)]*\)',r'[IMG \1]',d)
d=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',d)
d=d.replace('**','').replace('*','').replace('## ','')
h=open('thom-van-bergen-scout-report.html').read()
links=re.findall(r'href="([^"]+)"',h)
h=re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>',r'[IMG \1]',h)
h=re.sub(r'<[^>]+>','\n',h); h=html.unescape(h)
norm=lambda s:[l.strip() for l in s.splitlines() if l.strip()]
D=norm(d); H=norm(h)
# drop title/standfirst lines from draft
D=[l for l in D if not l.startswith('# ') and not l.startswith('Standfirst:')]
diff=list(difflib.unified_diff(D,H,lineterm='',n=0))
print('\n'.join(diff) if diff else 'NO TEXT DRIFT (body, captions, alt text)')
nd=re.findall(r'\d[\d,.]*',' '.join(D)); nh=re.findall(r'\d[\d,.]*',' '.join(H))
print('numbers draft',len(nd),'html',len(nh),'identical sequence',nd==nh)
print('links in html',links)
print('Sofascore mentions in html:',len(re.findall('(?i)sofascore',open('thom-van-bergen-scout-report.html').read())))
