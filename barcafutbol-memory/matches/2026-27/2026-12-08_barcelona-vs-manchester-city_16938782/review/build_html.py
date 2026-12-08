"""Build the Ghost-ready fragments and the clean .md from final.md (frontmatter + body).
Outputs: barcelona-2-1-manchester-city-match-review.html (img src="charts/NN-name.png"),
         barcelona-2-1-manchester-city-match-review.ghost.html (Ghost image URLs, to be confirmed on upload),
         barcelona-2-1-manchester-city-match-review.md (trace comments stripped). No h1 in the HTML."""
import re, html
SLUG = "barcelona-2-1-manchester-city-match-review"
s = open("final.md").read()
fm, body = re.match(r'^---\n(.*?)\n---\n(.*)$', s, re.S).groups()
body = re.sub(r'\s*<!--.*?-->', '', body, flags=re.S)
G = "https://www.barcafutbol.com/content/images/2026/12/barca-city-review-"
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r'<em>\1</em>', t)
    return t
out, local = [], []
started = False
for b in [b.strip() for b in body.split('\n\n') if b.strip()]:
    if b.startswith('# '): continue
    if b == '---': started = True; continue
    if not started: continue
    m = re.match(r'!\[(.*?)\]\(charts/((\d\d)-[^)]*)\.png\)\s*\n\*(.*)\*\s*$', b, re.S)
    if m:
        alt, name, nn, cap = m.groups()
        out.append(f'<figure class="kg-card kg-image-card kg-card-hascaption"><img src="{G}{name}.png" alt="{html.escape(alt)}"><figcaption>{inline(cap)}</figcaption></figure>')
        local.append(f'<figure><img src="charts/{name}.png" alt="{html.escape(alt)}"><figcaption>{inline(cap)}</figcaption></figure>')
        continue
    assert not b.startswith('!['), b[:80]
    h = f'<h2>{inline(b[3:])}</h2>' if b.startswith('## ') else f'<p>{inline(" ".join(b.splitlines()))}</p>'
    out.append(h); local.append(h)
open(SLUG + '.ghost.html', 'w').write('\n'.join(out) + '\n')
open(SLUG + '.html', 'w').write('\n'.join(local) + '\n')
open(SLUG + '.md', 'w').write(re.sub(r'[ \t]*<!--.*?-->', '', s, flags=re.S))
txt = re.sub(r'<[^>]+>', ' ', ' '.join(local))
print('blocks', len(out), 'Sofascore', txt.lower().count('sofascore'), 'figures', len(re.findall(r'<figure', ' '.join(out))), 'h1', ' '.join(local).count('<h1'), 'words', len(txt.split()))
