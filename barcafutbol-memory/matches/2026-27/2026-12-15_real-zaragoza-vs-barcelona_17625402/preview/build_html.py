"""Build real-zaragoza-vs-barcelona-match-preview.md (trace comments stripped) and the Ghost-ready
.html fragment (h2, p, figure with charts/NN-name.png; no h1, no standfirst, no comments) from draft.md (Real Zaragoza v Barcelona preview; adapted from the Málaga preview)."""
import re, html
SLUG = "real-zaragoza-vs-barcelona-match-preview"
s = open("draft.md").read()
fm, body = re.match(r'^---\n(.*?)\n---\n(.*)$', s, re.S).groups()
clean = re.sub(r'[ \t]*<!--.*?-->', '', s, flags=re.S)
clean = re.sub(r'[ \t]+\n', '\n', clean)
open(f"{SLUG}.md", "w").write(clean)
body = re.sub(r'\s*<!--.*?-->', '', body, flags=re.S)


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    return t


out, started = [], False
for b in [b.strip() for b in body.split('\n\n') if b.strip()]:
    if b == '---':
        started = True
        continue
    if not started:
        continue  # H1 + standfirst carried by title / custom_excerpt
    m = re.match(r'!\[(.*?)\]\((charts/\d\d-[^)]*\.png)\)\s*\n\*(.*)\*\s*$', b, re.S)
    if m:
        alt, src, cap = m.groups()
        out.append(f'<figure><img src="{src}" alt="{html.escape(alt)}"><figcaption>{inline(cap)}</figcaption></figure>')
        continue
    assert not b.startswith('!['), b[:80]
    assert not b.startswith('# '), b[:80]
    out.append(f'<h2>{inline(b[3:])}</h2>' if b.startswith('## ') else f'<p>{inline(" ".join(b.splitlines()))}</p>')
open(f"{SLUG}.html", "w").write('\n'.join(out) + '\n')
txt = re.sub(r'<[^>]+>', ' ', ' '.join(out))
print("blocks", len(out), "figures", len(re.findall(r'<figure', ' '.join(out))), "words", len(txt.split()),
      "sofascore_in_html", ' '.join(out).lower().count('sofascore'), "sofascore_in_md", clean.lower().count('sofascore'),
      "comments_left", clean.count('<!--'))
