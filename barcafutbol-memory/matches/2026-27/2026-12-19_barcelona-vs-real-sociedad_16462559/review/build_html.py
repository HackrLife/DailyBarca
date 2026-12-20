"""Build Ghost-ready HTML and the clean .md from final.md.
Outputs: <SLUG>.html (img src charts/NN.png), <SLUG>.ghost.html (Ghost URLs from ghost-images.json if present), <SLUG>.md (trace comments stripped). No h1."""
import re, html, json, os, sys
SLUG = "barcelona-3-0-real-sociedad-match-review"
src = sys.argv[1] if len(sys.argv) > 1 else "final.md"
s = open(src).read()
fm, body = re.match(r'^---\n(.*?)\n---\n(.*)$', s, re.S).groups()
body = re.sub(r'^<!--.*?-->[ \t]*\n', '', body, flags=re.S | re.M)
body = re.sub(r'\s*<!--.*?-->', '', body, flags=re.S)
G = json.load(open("ghost-images.json")) if os.path.exists("ghost-images.json") else {}
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r'<em>\1</em>', t)
    return t
out, local, started = [], [], False
for b in [b.strip() for b in body.split('\n\n') if b.strip()]:
    if b.startswith('# '): continue
    if b == '---': started = True; continue
    if not started: continue
    m = re.match(r'!\[(.*?)\]\(charts/([^)]*\.png)\)\s*\n\*(.*)\*\s*$', b, re.S)
    if m:
        alt, name, cap = m.groups()
        url = G.get(name, "charts/" + name)
        out.append(f'<figure class="kg-card kg-image-card kg-card-hascaption"><img src="{url}" alt="{html.escape(alt)}"><figcaption>{inline(cap)}</figcaption></figure>')
        local.append(f'<figure><img src="charts/{name}" alt="{html.escape(alt)}"><figcaption>{inline(cap)}</figcaption></figure>')
        continue
    assert not b.startswith('!['), b[:80]
    h = f'<h2>{inline(b[3:])}</h2>' if b.startswith('## ') else f'<p>{inline(" ".join(b.splitlines()))}</p>'
    out.append(h); local.append(h)
open(SLUG + '.ghost.html', 'w').write('\n'.join(out) + '\n')
open(SLUG + '.html', 'w').write('\n'.join(local) + '\n')
open(SLUG + '.md', 'w').write(re.sub(r'[ \t]*<!--.*?-->', '', re.sub(r'^<!--.*?-->[ \t]*\n', '', s, flags=re.S | re.M), flags=re.S))
txt = re.sub(r'<[^>]+>', ' ', ' '.join(local))
print('blocks', len(out), 'Sofascore', txt.lower().count('sofascore'), 'figures', len(re.findall(r'<figure', ' '.join(out))), 'words', len(txt.split()), 'unmapped', sum(1 for o in out if 'src="charts/' in o))
