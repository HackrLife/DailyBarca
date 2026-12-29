import re,json,html
from collections import Counter
r=lambda f:open(f,encoding='utf8').read()
F,V,S=r('final.md'),r('checks/verified.md'),r('sweep.md')
num=lambda t:Counter(re.findall(r'\d+(?:[.,]\d+)*',t))
print('numbers removed/added',num(V)-num(F),num(F)-num(V))
q=lambda t:Counter(re.findall(r'"([^"]+)"',t)); print('quotes same',q(F)==q(V)); 
for x in q(F): print('  in sweep' if x.rstrip(',').lower() in S.lower() else '  NOT IN SWEEP',x)
u=lambda t:re.findall(r'\]\(([^)]+)\)',t);print('urls same',u(F)==u(V),all(x in S for x in u(F) if x[:4]=='http'))
imgs=lambda t:re.findall(r'(!\[.*|\*[A-Z].*\*$)',t,re.M);print('alts/captions same',imgs(F)==imgs(V))
print('dashes',len(re.findall('[\u2013\u2014]',F)),'sofascore','sofascore' in F.lower())
names=lambda t:Counter(re.findall(r'\b[A-ZÀ-Ý][a-zà-ÿ]+(?:-[A-Z][a-z]+)?\b',t));print('names -',names(V)-names(F),'\n +',names(F)-names(V))
for f in('pedri-vs-vitinha-comparison.md','pedri-vs-vitinha-comparison.html'):
    t=html.unescape(re.sub('<style.*?</style>','',r(f),flags=re.S)); n=lambda s:re.sub(r'\W+',' ',re.sub(r'<[^>]+>|\]\([^)]*\)|https?://\S+',' ',s))
    miss=[p[:90] for p in F.split('\n') if p.strip() and not p.startswith('!') and n(p).strip() not in n(t)]
    print(f,'missing paras',miss)
i={x['id']:x['seasonStatistics']['statistics'] for f in('raw/ucl2627-full.json','raw/vitinha-ucl2627-full.json') for x in json.load(open(f))['items']}
for p in(992587,902029):
    s=i[p]; print(p,[round(s[k]*90/s['minutesPlayed'],3) for k in('successfulDribbles','totalDuelsWon')],round(100*s['possessionLost']/s['touches'],2))
