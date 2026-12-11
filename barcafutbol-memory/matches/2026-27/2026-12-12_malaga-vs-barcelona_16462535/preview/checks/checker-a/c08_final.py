"""Checker A final pass: final.md body == shipping HTML; figures/alt/captions == draft.md (round-2 verified); numbers in order."""
import re, html, os, importlib.util
D = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
spec = importlib.util.spec_from_file_location('c06', os.path.join(os.path.dirname(__file__), 'c06_consistency.py'))
src = open(spec.origin).read().split("dt = mdtext")[0]   # reuse helpers only
ns = {"__file__": spec.origin}; exec(src, ns)
ht2 = ns['norm'](ns['ht'].replace('*', ''))
ft = ns['mdtext'](f'{D}/final.md'); ft = ft[ft.find('Monday night in Sevilla'):]
dt = ns['mdtext'](f'{D}/draft.md'); dt = dt[dt.find('Monday night in Sevilla'):]
num = lambda s: re.findall(r'\d[\d,.]*', s)
print('final.md body == HTML text:', ft == ht2)
print('HTML numbers == draft (round-2 verified) numbers, in order:', num(ht2) == num(dt), len(num(ht2)))
h = open(f'{D}/malaga-vs-barcelona-match-preview.html').read()
figs_h = re.findall(r'<img src="([^"]+)" alt="([^"]*)"><figcaption>(.*?)</figcaption>', h)
d = open(f'{D}/draft.md').read()
figs_d = re.findall(r'!\[([^\]]*)\]\(([^)]+)\)\n\*(.*?)\*', d)
print('figures:', len(figs_h), len(figs_d))
print('figures/alt/captions identical to round-2 draft:', [(a, html.unescape(b), html.unescape(c)) for a, b, c in figs_h] == [(b, a, c) for a, b, c in figs_d])
print('h2 identical:', [html.unescape(x) for x in re.findall(r'<h2>(.*?)</h2>', h)] == re.findall(r'^## (.*)$', d, flags=re.M))
print('Sofascore in HTML:', len(re.findall('(?i)sofascore', h)), ' quotation marks in HTML text:', len(re.findall(r'[«»“”"]', ht2)))
