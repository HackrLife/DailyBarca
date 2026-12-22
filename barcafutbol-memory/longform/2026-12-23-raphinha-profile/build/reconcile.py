import json,glob,re
P=glob.glob('/root/.claude/projects/-home-user-DailyBarca/1c917a81*.jsonl')[0]; T=[]
for line in open(P):
    if 'gemini-4-neon' not in line: continue
    c=json.loads(line).get('message',{}).get('content')
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')=='tool_result':
            x=b['content']; x=x if isinstance(x,str) else ''.join(y.get('text','') for y in x)
            try: j=json.loads(x)
            except Exception: continue
            if j.get('model')=='gemini-4-neon': T.append(j['text'].strip())
key=['At half-time','## Are Bar','## What do we','Ancelotti sounded']
parts=[next(t for t in T if t.startswith(k)) for k in key]
g='\n\n'.join(parts); open('gemini-raw.md','w').write(g)
d=open('draft.md').read()
ch={m[1]:m[0] for m in re.finditer(r'!\[[^\]]*\]\(charts/(\d\d)-[^)]*\)\n\*[^\n]*\*',d)}
s='\n'.join(d.split('\n')[:3])+'\n\n'+re.sub(r'\[CHART (\d\d)\]',lambda m:ch[m[1]],g)+'\n'
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("Where the low figures of 2022/23 and 2023/24 also reflect a player who was often a substitute, last season's 40.6% reflects","The low figures of 2022/23 and 2023/24 also reflect a player who was often a substitute; last season's 40.6% reflects")
R("As [Ara](","[Ara](")
R("an ordinary return by Barça standards when Pedri covers 11.7.","which is ordinary by Barça standards; Pedri covers 11.7.")
R("only Adeyemi sprints more often, having played 498 minutes fewer.","only Adeyemi sprints more often, and he has played 498 minutes fewer.")
R("three were comfortable wins at Valencia, Levante and Deportivo, so the rule has its exceptions.","two were comfortable wins, at Valencia and Deportivo, and a third, at Levante, was 3-2 until stoppage time, so the rule has its exceptions.")
R("None of those followed a match for Brazil.","None of those came straight after a match for Brazil.")
R("Leave him out at Gijón","You leave him out at Gijón"); R("Take him off on the hour","You take him off on the hour"); R("Accept that Lisbon","You accept that Lisbon")
R("removing the usual suspect and leaving only the work itself.","which removes the usual suspect and leaves the work.")
R("Even while suspended, he remained with the squad in Singapore.","He stayed with the squad in Singapore while suspended.")
R("He is no conscript, then. Flick","So he is no conscript. Flick")
R("on the day he signed. I'm","on the day the deal was announced. I'm")
R("accounted for 30.0% of","had 30.0% of")
R("Sixteen matches is a small sample, four of them came against Atlético, and all five of those defeats fell","Sixteen matches is a small sample, and four of them came against Atlético. All five of those defeats also fell")
R("yet much of it is about","and much of it is about")
R("The second half has brought both the brilliance and","The second half has brought the brilliance and")
open('final.md','w').write(s)
nums=lambda t:sorted(re.findall(r'\d[\d,.:/-]*\d|\d',re.sub(r'\]\([^)]*\)',']',t)))
from collections import Counter
a,b=Counter(nums(d)),Counter(nums(s)); print('draft-only',a-b,'final-only',b-a)
q=lambda t:Counter(re.findall(r'"[^"]+"',re.sub(r'!\[.*?\]','',t))); print('quotes',q(d)-q(s),q(s)-q(d))
l=lambda t:Counter(re.findall(r'\]\((http[^)]*)\)',t)); print('links',l(d)-l(s),l(s)-l(d)); print('—' in s,'ofascore' in s)
