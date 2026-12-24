import json,re
from collections import Counter
P='/root/.claude/projects/-home-user-DailyBarca/38853b9f-5212-55ef-80c8-bb98958de188.jsonl';T=[]
for line in open(P):
    if 'gemini-4-neon' not in line: continue
    c=json.loads(line).get('message',{}).get('content')
    if not isinstance(c,list): continue
    for b in c:
        if isinstance(b,dict) and b.get('type')=='tool_result':
            x=b['content']; x=x if isinstance(x,str) else ''.join(y.get('text','') for y in x if isinstance(y,dict))
            try: j=json.loads(x)
            except Exception: continue
            if j.get('model')=='gemini-4-neon': T.append(j['text'].strip())
g='\n\n'.join(next(t for t in T if t.startswith(k)) for k in('Gerard Martín will','## How did 309','## Is this season','## What happens when','Castello Lukeba'))
open('gemini-raw.md','w').write(g+'\n')
u=open('checks/verified.md').read(); d=[b.strip() for b in u.split('\n\n') if b.strip()]; G=[b.strip() for b in g.split('\n\n') if b.strip()]
out=d[:2]; it=iter(G)
for b in d[2:]:
    out.append(b if b.startswith('![') else next(it))
assert next(it,None) is None
s='\n\n'.join(out)+'\n'
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
R("one name separates himself quickly","one name stands out quickly")
R("The player said he had heard nothing, calling it a nice compliment.","The player said he had heard nothing, and called it a nice compliment.")
R("still a high return for a centre-back and identical to Martín's","still a high return for a centre-back and level with Martín's")
R("the side against whom he completed","the side against which he completed")
R("The best combined duel record of the six, ground and air taken together,","The best duel record of the six, ground and air taken together,")
R("At 19 and 194cm, listed as two-footed, he wins","At 19 and 194cm, and listed as two-footed, he wins")
R("The claim is simply that Baas is the best fit within this group, which is a smaller claim than calling him the best in Europe.","The claim is that Baas is the best fit within this group, which is a smaller claim than the best in Europe.")
R("Ajax play again on 9 January, yet we have found no diagnosis and no return date, and anybody","Ajax play again on 9 January. We have found no diagnosis and no return date, and anybody")
R("yet he registers 7.7 completed passes","yet he makes 7.7 completed passes")
R("Barça have unearthed defenders that way before","Barça have found defenders that way before")
R("At 23 and 188cm, he is left-footed and under contract","He is 23, 188cm, left-footed and under contract")
R("At 18, he is left-footed, 195cm and already a regular at FC Twente, sitting second to Baas among the 42 for passes in the opposition half with 32.6 per 90.","He is 18, left-footed, 195cm and already a regular at FC Twente, and he sits second to Baas among the 42 for passes in the opposition half, with 32.6 per 90.")
open('final.md','w').write(s)
nums=lambda t:Counter(re.findall(r'\d[\d,.:/-]*\d|\d',re.sub(r'\]\([^)]*\)',']',t)))
q=lambda t:Counter(re.findall(r'"[^"]+"',re.sub(r'!\[.*?\]','',t))); l=lambda t:Counter(re.findall(r'\]\((http[^)]*)\)',t))
for n,f in(('nums',nums),('quotes',q),('links',l)): print(n,f(u)-f(s),f(s)-f(u))
print('bad', '—' in s, 'ofascore' in s)
