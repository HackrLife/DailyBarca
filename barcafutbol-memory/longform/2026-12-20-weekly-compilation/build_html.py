"""final.md -> weekly-compilation-2026-12-20.html (Ghost fragment, same layout as 13 Dec). No h1, no standfirst (goes in custom_excerpt)."""
import re, html
s = open("final.md").read()
fm, body = re.match(r'^---\n(.*?)\n---\n(.*)$', s, re.S).groups()
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r'<em>\1</em>', t)
    return t
out = []
for b in [b.strip() for b in body.split('\n\n') if b.strip()]:
    if b.startswith('# ') or b.startswith('**Standfirst'): continue
    if b == '---': out.append('<hr>'); continue
    if b.startswith('## '): out.append(f'<h2>{inline(b[3:])}</h2>'); continue
    lines = b.split('\n')
    if len(lines) == 2 and lines[1].startswith('http'):
        u = lines[1].strip()
        out.append(f'<p>{inline(lines[0])}<br><a href="{html.escape(u)}">{html.escape(u)}</a></p>'); continue
    out.append(f'<p>{inline(" ".join(lines))}</p>')
if out and out[0] == '<hr>': out = out[1:]
h = '\n'.join(out) + '\n'
open('weekly-compilation-2026-12-20.html', 'w').write(h)
txt = re.sub(r'<[^>]+>', ' ', h)
print('blocks', len(out), 'words', len(txt.split()), 'sofascore', txt.lower().count('sofascore'))
