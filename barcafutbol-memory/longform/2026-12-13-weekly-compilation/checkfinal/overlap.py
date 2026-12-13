import re
D='/home/user/DailyBarca/barcafutbol-memory/longform/2026-12-13-weekly-compilation/'
final=open(D+'final.md',encoding='utf-8').read().split('---\n',2)[2]
sweep=open(D+'sweep.md',encoding='utf-8').read()
summ=' '.join(re.findall(r'- (?:Summary|Errors(?: and flags)?): (.*)', sweep))
def toks(s): return re.findall(r"[a-záéíóúñüç0-9'.]+", re.sub(r'"[^"]*"','|',s.lower()))
st=toks(summ)
for n in (5,4):
    grams={tuple(st[i:i+n]) for i in range(len(st)-n+1)}
    for para in final.split('\n\n'):
        t=toks(para); hits=[' '.join(t[i:i+n]) for i in range(len(t)-n+1) if tuple(t[i:i+n]) in grams]
        if hits: print(n, '|', para[:60].replace('\n',' '), '=>', hits)
    print()
