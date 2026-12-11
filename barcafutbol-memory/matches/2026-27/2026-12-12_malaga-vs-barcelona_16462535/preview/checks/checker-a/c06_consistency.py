"""Checker A: HTML text = draft.md text = preview .md text; number sets; thread char counts; 'Sofascore' scan."""
import re, html, os, sys
D = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
def norm(s):
    s = html.unescape(s)
    s = s.replace('’', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip()
h = open(f'{D}/malaga-vs-barcelona-match-preview.html').read()
hb = re.sub(r'<style.*?</style>|<script.*?</script>', '', h, flags=re.S)
alts = re.findall(r'alt="([^"]*)"', hb)
hb = re.sub(r'</?(a|em|strong|b|i)\b[^>]*>', '', hb)
ht = norm(re.sub(r'<[^>]+>', ' ', hb))
def mdtext(p):
    s = open(p).read()
    s = re.sub(r'^---.*?---', '', s, count=1, flags=re.S)
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    s = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'[#*_]', '', s)
    return norm(s)
dt = mdtext(f'{D}/draft.md')
mt = mdtext(f'{D}/malaga-vs-barcelona-match-preview.md')
num = lambda s: re.findall(r'\d[\d,.]*', s)
ht2 = norm(ht.replace('*', ''))
i = dt.find('Monday night in Sevilla')
dbody = dt[i:]
print('draft body == html text:', dbody == ht2)
if dbody != ht2:
    import difflib
    for x in difflib.ndiff(re.split(r'(?<=[.?!]) ', dbody), re.split(r'(?<=[.?!]) ', ht2)):
        if x[0] in '+-': print('  ', x[:220])
print('html numbers == draft-body numbers:', num(ht2) == num(dbody))
mi = mt.find('Monday night in Sevilla')
print('preview.md body == html text:', mt[mi:] == ht2)
print('preview.md head:', mt[:mi][:600])
print('draft head:', dt[:i][:600])
print('Sofascore in HTML (any, incl. attrs):', len(re.findall('(?i)sofascore', h)), ' in thread:', len(re.findall('(?i)sofascore', open(f"{D}/thread.md").read())), ' in alts:', sum('ofascore' in a for a in alts))
th = open(f'{D}/thread.md').read()
for m in re.finditer(r'## Post (\d)/5 · (\d+) chars[^\n]*\n\n(.*?)(?=\n## Post|\Z)', th, flags=re.S):
    body = m.group(3).strip()
    print(f'post {m.group(1)} claimed {m.group(2)} actual {len(body)}')
