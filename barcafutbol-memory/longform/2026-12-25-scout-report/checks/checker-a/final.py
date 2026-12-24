import re,os
from collections import Counter as C
f=lambda p:re.sub(r'<!--.*?-->','',open(p).read())
u,s=f('checks/verified.md'),f('final.md')
nolink=lambda t:re.sub(r'\]\([^)]*\)',']',t)
W='one two three four five six seven eight nine ten first second third fourth fifth quarter twice half thirds Forty-two'.split()
for n,g in {'nums':lambda t:C(re.findall(r'\d[\d,.:/-]*\d|\d',nolink(t))),'links':lambda t:C(re.findall(r'\]\(([^)]*)\)',t)),'quotes':lambda t:C(re.findall(r'"[^"\n]+"',nolink(t))),'numwords':lambda t:C(w for w in re.findall(r"[\w-]+",nolink(t)) if w in W),'caps':lambda t:C(re.findall(r'\b[A-ZÀ-Þ][\wÀ-ÿ]+',nolink(t)))}.items():
    a,b=g(u),g(s);print(n,sum(b.values()),'missing',dict(a-b),'added',dict(b-a))
im=re.findall(r'\]\((charts/[^)]*)\)',s);print(len(im),im==sorted(im),all(map(os.path.exists,im)),'comments','<!--' in open('final.md').read())
