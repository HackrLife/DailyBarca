"""Checker A, part 6: thread post lengths/hashtags, Sofascore mentions, HTML vs md consistency."""
import os, re, html
D = os.path.join(os.path.dirname(__file__), '../..')
t = open(os.path.join(D, 'thread.md'), encoding='utf-8').read()
parts = re.split(r'^## Post (\d)/5[^\n]*\n', t, flags=re.M)
posts = {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}
for n, p in sorted(posts.items()):
    tags = re.findall(r'#\w+', p)
    print('POST', n, 'len', len(p), 'hashtags', tags, 'sofascore' if 'sofascore' in p.lower() else '', 'Data:' in p)
hdr = re.findall(r'## Post (\d)/5 · (\d+) chars', t)
print('declared counts', hdr)

h = open(os.path.join(D, 'real-zaragoza-vs-barcelona-match-preview.html'), encoding='utf-8').read()
m = open(os.path.join(D, 'draft.md'), encoding='utf-8').read()
pub = open(os.path.join(D, 'real-zaragoza-vs-barcelona-match-preview.md'), encoding='utf-8').read()
for name, s in (('html', h), ('draft.md', m), ('published md', pub), ('thread', t)):
    print(name, 'sofascore mentions:', [s[max(0, i.start() - 60):i.end() + 20].replace('\n', ' ') for i in re.finditer('(?i)sofascore', s)])
# compare visible text html vs draft (comments stripped)
def norm(x): return re.sub(r'\s+', ' ', x).strip()
ht = html.unescape(re.sub(r'<[^>]+>', ' ', h))
md = re.sub(r'<!--.*?-->', '', m, flags=re.S)
md = re.sub(r'^---.*?---', '', md, flags=re.S)
md = re.sub(r'!\[([^\]]*)\]\([^)]*\)', r'\1', md); md = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', md)
md = re.sub(r'[*#]', '', md)
nums_h = sorted(re.findall(r'\d+(?:[.,]\d+)?', ht)); nums_m = sorted(re.findall(r'\d+(?:[.,]\d+)?', md))
from collections import Counter
ch, cm = Counter(nums_h), Counter(nums_m)
print('numbers in html not in md:', dict(ch - cm))
print('numbers in md not in html:', dict(cm - ch))
