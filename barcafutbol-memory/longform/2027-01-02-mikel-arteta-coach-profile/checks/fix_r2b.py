import re
t=open('draft.md').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("with ten clean sheets before 7 November and none after","with ten clean sheets up to 7 November and none after")
r("The two players who make most of them both work on the right.","The two regulars who make them most often both work on the right.")
r("By the standards of this league they are still very good. No team in England has","Even so, no team in England has")
r("the boy who left La Masia without a competitive match for the first team will have built something his old university would recognise.","the boy from La Masia will have built something his old university would recognise.")
open('draft.md','w').write(t); open('checks/verified.md','w').write(t)
n=[0]
def f(m): n[0]+=1; return f'[[CHART {n[0]:02d}]]'
b=re.sub(r'!\[.*?\]\(.*?\)\n\*.*?\*(?=\n)',f,t.split('\n\n',2)[2]);print(n)
P=[];c=''
for s in re.split(r'(?=^## )',b,flags=re.M):
    if len(c)+len(s)>4700 and c: P.append(c);c=''
    c+=s
P.append(c)
for i,p in enumerate(P): print(f'=====PART{i} {len(p)}');print(p)
