import re,json,html
from collections import Counter
f=open('final.md').read();v=open('checks/verified.md').read()
Q=lambda t:Counter(re.findall(r'"([^"]+)"',t));L=lambda t:Counter(re.findall(r'\]\(([^)]+)\)',t));N=lambda t:Counter(re.findall(r'\d+(?:[.,]\d+)*%?',re.sub(r'\]\([^)]*\)','',t)))
C=lambda t:re.findall(r'!\[.*?\]\(.*?\)\n\*.*?\*',t);H=lambda t:re.findall(r'^#.*',t,re.M)
for n,g in(('quotes',Q),('links',L),('numbers',N)): print(n,sum(g(f).values()),'added',dict(g(f)-g(v)),'lost',dict(g(v)-g(f)))
print('captions+alt same',C(f)==C(v),len(C(f)),'headings same',H(f)==H(v),'top same',f.split('\n\n')[:2]==v.split('\n\n')[:2])
W=lambda t:Counter(re.findall(r'\b[A-ZØ][\wéøëñíãç]+',re.sub(r'\]\([^)]*\)','',t)))
print('capitalised words added',dict(W(f)-W(v)),'\nlost',dict(W(v)-W(f)))
b=f.split('\n\n',2)[2].strip();m=open('mikel-arteta-coach-profile.md').read().split('---\n',2);print('md body == final',m[2].strip()==b);print(m[1])
T=lambda t:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))).strip()
P=lambda t:re.sub(r'\W+','',t)
h=open('mikel-arteta-coach-profile.html').read();x=re.sub(r'!\[.*?\]\(.*?\)','',b);x=re.sub(r'\]\([^)]*\)','',x);print('html text == final',P(T(h))==P(x),'alts',h.count('alt='),'links',h.count('<a href'))
for n,i in(('Calafiori',957602),('Rice',856714)):
    p=json.load(open(f'raw/players-heatmap-{i}.json'))['items'][0]['seasonHeatmap']['points'];a=[z for z in p if z['x']>200/3];s=sum(z['count'] for z in a);print(n,'final third',s,'left share',100*sum(z['count'] for z in a if z['y']>200/3)/s, 'box',sum(z['count'] for z in p if z['x']>=84 and 21<z['y']<79),'box left half',sum(z['count'] for z in p if z['x']>=84 and 50<z['y']<79))
