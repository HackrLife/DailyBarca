"""final.md -> weekly-compilation-2026-12-27.html (Ghost fragment). No h1 or standfirst (they go in the Ghost fields)."""
import re, html
U='https://www.barcafutbol.com/content/images/2026/12/barca-weekly-2026-12-27-'
def inl(t):
    t=html.escape(t,quote=False); t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])',r'<em>\1</em>',t)
o=[]
for b in open('final.md').read().strip().split('\n\n'):
    if b.startswith(('# ','**Standfirst')): continue
    if b=='---': o.append('<hr>'); continue
    if b.startswith('## '): o.append(f'<h2>{inl(b[3:])}</h2>'); continue
    m=re.match(r'!\[(.*?)\]\(charts/\d+-(.*?)\)\n\*(.*)\*$',b,re.S)
    if m: o.append(f'<figure><img src="{U}{m[2]}" alt="{html.escape(m[1])}"><figcaption>{inl(m[3])}</figcaption></figure>'); continue
    L=b.split('\n')
    if len(L)==2 and L[1].startswith('http'): o.append(f'<p>{inl(L[0])}<br><a href="{L[1]}">{L[1]}</a></p>'); continue
    o.append(f'<p>{inl(b)}</p>')
if o[0]=='<hr>': o=o[1:]
open('weekly-compilation-2026-12-27.html','w').write('\n'.join(o)+'\n')
