"""Gemini parts + verified draft -> final.md, .md, .html"""
import json,re,sys,html
from collections import Counter
SLUG='mikel-arteta-coach-profile'
if len(sys.argv)>1:
    parts=[]
    for l in open(sys.argv[1]):
        if 'gemini-4-neon' not in l: continue
        m=json.loads(l).get('message',{}).get('content')
        if not isinstance(m,list): continue
        for b in m:
            if b.get('type')!='tool_result': continue
            c=b['content'];c=c if isinstance(c,str) else ''.join(x.get('text','') for x in c)
            try:d=json.loads(c)
            except Exception: continue
            if isinstance(d,dict) and d.get('model')=='gemini-4-neon': parts.append(d['text'])
    assert len(parts)==4; open('gemini-raw.md','w').write('\n\n'.join(parts))
g=open('gemini-raw.md').read();v=open('checks/verified.md').read();vb=v.split('\n\n',2)[2]
for i,c in enumerate(re.findall(r'!\[.*?\]\(.*?\)\n\*.*?\*(?=\n)',v),1):
    k=f'[[CHART {i:02d}]]';assert g.count(k)==1,k;g=g.replace(k,c)
assert '[[' not in g and '—' not in g and 'ofascore' not in g
strip=lambda t:re.sub(r'!\[.*?\]\(.*?\)','',t)
qs=lambda t:sorted(re.findall(r'"([^"]+)"',strip(t)));ln=lambda t:sorted(re.findall(r'\]\((http[^)]+)\)',t));nm=lambda t:Counter(re.findall(r'\d[\d.,]*\d|\d',re.sub(r'\]\(.*?\)',']',t)));hd=lambda t:re.findall(r'^## .*',t,flags=re.M)
print('quotes',qs(g)==qs(vb),'links',ln(g)==ln(vb),'headings',hd(g)==hd(vb),'num',nm(g)-nm(vb),nm(vb)-nm(g))
title,stand=v.split('\n\n',2)[:2];title=title[2:];stand=stand.replace('**Standfirst:** ','')
open('final.md','w').write('\n\n'.join(v.split('\n\n',2)[:2])+'\n\n'+g+'\n')
mt='Mikel Arteta tactics: how his Arsenal play in 2026/27';md="Arsenal lead England but have no clean sheet since November. How Mikel Arteta's team plays, where it can be hurt, and how it would match up with Barça."
assert len(mt)<=60 and len(md)<=155,(len(mt),len(md)); assert len(stand)<=300,len(stand)
J=lambda s:json.dumps(s,ensure_ascii=False)
open(SLUG+'.md','w').write(f'---\ntitle: {J(title)}\nsubtitle: {J(stand)}\nmeta_title: {J(mt)}\nmeta_description: {J(md)}\nslug: {SLUG}\ndate: 2027-01-02\nauthor: Dev Das\ntags: ["Tactics", "Premier League", "Champions League", "Mikel Arteta", "Arsenal", "Hansi Flick", "Declan Rice", "Martin Ødegaard"]\n---\n\n{g}\n')
def inl(t):
    o,p=[],0
    for m in re.finditer(r'\[([^\]]+)\]\(([^)]+)\)',t): o+=[html.escape(t[p:m.start()],quote=False),f'<a href="{html.escape(m[2])}">{html.escape(m[1],quote=False)}</a>'];p=m.end()
    return ''.join(o)+html.escape(t[p:],quote=False)
H=[];w=0
for b in g.split('\n\n'):
    b=b.strip()
    if b.startswith('## '):H.append(f'<h2>{inl(b[3:])}</h2>')
    elif b.startswith('!['):
        m=re.match(r'!\[(.*?)\]\((.*?)\)\n\*(.*)\*$',b,re.S);H.append(f'<figure class="kg-card kg-image-card kg-card-hascaption"><img src="{m[2]}" class="kg-image" alt="{html.escape(m[1])}"><figcaption>{inl(m[3])}</figcaption></figure>')
    elif b: H.append(f'<p>{inl(b)}</p>');w+=len(re.sub(r'\]\([^)]+\)','',b).split())
open(SLUG+'.html','w').write('\n'.join(H)+'\n');print('words',w,'figures',sum('<figure' in h for h in H),title,'|',len(stand))
