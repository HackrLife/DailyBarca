import re,html,json
s=open('final.md').read()
fm,body=re.match(r'^---\n(.*?)\n---\n(.*)$',s,re.S).groups()
body=re.sub(r'\s*<!--.*?-->','',body,flags=re.S)
G="https://www.barcafutbol.com/content/images/2026/12/barca-city-preview-"
def inline(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:f'<a href="{m.group(2)}">{m.group(1)}</a>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    t=re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])',r'<em>\1</em>',t)
    return t
out=[];local=[]
blocks=[b.strip() for b in body.split('\n\n') if b.strip()]
started=False
for b in blocks:
    if b.startswith('# '): continue
    if b=='---': started=True; continue
    if not started: continue   # skip H1 + standfirst (title/excerpt carry them)
    m=re.match(r'!\[(.*?)\]\(charts/((\d\d)-[^)]*)\.png\)\s*\n\*(.*)\*\s*$',b,re.S)
    if m:
        alt,name,nn,cap=m.groups()
        out.append(f'<figure class="kg-card kg-image-card kg-card-hascaption"><img src="{G}{name}.png" alt="{html.escape(alt)}"><figcaption>{inline(cap)}</figcaption></figure>')
        local.append(f'<figure><img src="charts/{name}.png" alt="{html.escape(alt)}"><figcaption>{inline(cap)}</figcaption></figure>')
        continue
    assert not b.startswith('!['),b[:80]
    if b.startswith('## '):
        h=f'<h2>{inline(b[3:])}</h2>'
    else:
        h=f'<p>{inline(" ".join(b.splitlines()))}</p>'
    out.append(h);local.append(h)
open('barcelona-vs-manchester-city-match-preview.ghost.html','w').write('\n'.join(out)+'\n')
open('barcelona-vs-manchester-city-match-preview.html','w').write('\n'.join(local)+'\n')
md=re.sub(r'\s*<!--.*?-->','',s,flags=re.S)
open('barcelona-vs-manchester-city-match-preview.md','w').write(md)
txt=re.sub(r'<[^>]+>',' ',' '.join(out))
print(len(out), txt.count('Sofascore'), len(re.findall(r'<figure',' '.join(out))), len(txt.split()))
