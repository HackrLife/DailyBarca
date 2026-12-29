import json,re,sys
parts=[]
for l in open(sys.argv[1]):
    if 'gemini-4-neon' not in l: continue
    j=json.loads(l);m=j.get('message',{}).get('content')
    if not isinstance(m,list): continue
    for b in m:
        if b.get('type')!='tool_result': continue
        c=b['content'];c=c if isinstance(c,str) else ''.join(x.get('text','') for x in c)
        try: d=json.loads(c)
        except Exception: continue
        if d.get('model')=='gemini-4-neon': parts.append(d['text'])
assert len(parts)==3,len(parts)
g='\n\n'.join(parts);open('gemini-raw.md','w').write(g)
v=open('checks/verified.md').read()
def r(a,b):
    global g
    assert g.count(a)==1,a; g=g.replace(a,b)
r("saw two mistakes lead to shots, and came off at 1-1","made two mistakes that led to shots, and came off at 1-1")
r("He recovers the ball more often, dribbles past opponents less,","He recovers the ball more often, 6.96 to 7.94, dribbles past opponents less,")
r("In Europe he has also lost the edge","In Europe Pedri has also lost the edge")
r("his densest cluster sits","the densest cluster sits")
r("The first number is the one Flick will like. The dribbles are the one we would like back.","The recoveries are what Flick will like. The dribbles are what we would like back.")
r("who hardly ever loses the ball and reasoned that","who hardly ever loses the ball and seems to have reasoned that")
r("Better opponents push Vitinha back","Better opponents seem to push Vitinha back")
r("Pedri settled that question in September","Pedri answered that in September")
for i,c in enumerate(re.findall(r'!\[.*?\]\(.*?\)\n\*.*?\*(?=\n)',v),1): r(f'[[CHART {i:02d}]]',c)
assert '[[' not in g and '—' not in g and 'ofascore' not in g
qs=lambda t:sorted(re.findall(r'"([^"]+)"',re.sub(r'!\[.*?\]\(.*?\)','',t)));ln=lambda t:sorted(re.findall(r'\]\((http[^)]+)\)',t))
assert ln(g)==ln(v); print('quotes equal',qs(g)==qs(v.split('\n\n',2)[2]))
nm=lambda t:sorted(re.findall(r'\d[\d.,]*\d|\d',re.sub(r'\]\(.*?\)',']',t)))
from collections import Counter
a,b=Counter(nm(g)),Counter(nm(v.split('\n\n',2)[2]));print('num diff',a-b,b-a)
open('final.md','w').write('\n\n'.join(v.split('\n\n',2)[:2])+'\n\n'+g+'\n')
