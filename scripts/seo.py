#!/usr/bin/env python3
"""Turn the pages in design/preview into the version search engines and AI assistants should read.

Run it after scripts/build_editions.py. It never edits design/preview, so it is safe to run any number of times.

  python3 scripts/seo.py                 write the finished site to site/ (not committed), for checking
  python3 scripts/seo.py --out .         write it to the repository root, which is what Vercel serves
  python3 scripts/seo.py --check DIR     test a finished site and exit with an error if anything is wrong
  python3 scripts/seo.py --ping          tell Bing and the other IndexNow engines about the newest edition

What it adds: a title, description, canonical address, share card and structured data for every page,
plus sitemap.xml, news-sitemap.xml, feed.xml, robots.txt and llms.txt. It also removes the preview's noindex.
"""
import argparse, glob, hashlib, html, json, os, re, shutil, sys, urllib.request
from datetime import date, datetime, timedelta, timezone
from email.utils import format_datetime
from xml.etree import ElementTree
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'design/preview')
SITE = 'https://dailybarca.com'
KEY = '7c1f0e6b9d5a4c2e8f3b6a1d0e9c4b57'          # IndexNow key, public by design
STATE = os.path.join(ROOT, 'content/published.json')   # when each edition was published and last changed
TAGLINE = 'Every Barça story that matters, in five minutes, every morning.'
ABOUT = 'dailybarca is a free daily FC Barcelona newsletter by Dev Das. It picks the top Barça stories each morning, links the original reports and adds a short opinion on each.'
E = lambda s: html.escape(s, quote=True)
text = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()
read = lambda p: open(p, encoding='utf-8').read()

AUTHOR = {'@type': 'Person', '@id': f'{SITE}/about#dev', 'name': 'Dev Das', 'url': f'{SITE}/about',
          'sameAs': ['https://www.barcafutbol.com/about-me/', 'https://x.com/BarcaFutbolLive']}
ORG = {'@type': 'NewsMediaOrganization', '@id': f'{SITE}/#org', 'name': 'dailybarca', 'url': f'{SITE}/', 'description': ABOUT,
       'logo': {'@type': 'ImageObject', 'url': f'{SITE}/icon-512.png', 'width': 512, 'height': 512}, 'founder': {'@id': AUTHOR['@id']},
       'sameAs': ['https://www.barcafutbol.com/', 'https://barcafutbol.substack.com/', 'https://x.com/BarcaFutbolLive', 'https://www.youtube.com/@BarcaFutbolLive',
                  'https://www.instagram.com/barcafutbolsocial/', 'https://www.tiktok.com/@barcafutbollive']}
WEB = {'@type': 'WebSite', '@id': f'{SITE}/#site', 'name': 'dailybarca', 'alternateName': 'Daily Barça', 'url': f'{SITE}/', 'inLanguage': 'en', 'publisher': {'@id': ORG['@id']}}
CLUB = {'@type': 'SportsTeam', 'name': 'FC Barcelona', 'sport': 'Football', 'sameAs': 'https://en.wikipedia.org/wiki/FC_Barcelona'}

# The link in the sign-up email opens /confirm?u=ADDRESS. Only this list's own confirmation addresses at INBOX are followed.
CONFIRM = r"""<script>
(()=>{let u=location.search.startsWith('?u=')?location.search.slice(3):'';if(/^https?%3a/i.test(u))try{u=decodeURIComponent(u)}catch(e){u=''}
const ok=/^https:\/\/joinbox\.today\/form\/confirm\/601b99d75f36e300011d0421\/6b360d855177fb2d30b18d7e\/[0-9a-f-]{20,60}\/?$/i.test(u);
document.getElementById(ok?'go':'bad').hidden=false;if(ok){document.getElementById('link').href=u;location.replace(u)}})();
</script>"""


def clean(page, folder=''):
    """Preview addresses become live ones: /about, /today, /editions/2026-12-29."""
    def fix(m):
        a, u = m[1], html.unescape(m[2])
        if re.match(r'(https?:|mailto:|data:|#)', u):
            return m[0]
        u, _, frag = u.partition('#')
        p = u if u.startswith('/') else '/' + os.path.normpath(os.path.join(folder, u)).lstrip('./')
        p = p.replace('/design/preview/img/', '/img/')
        if p == '/edition-352.html':
            p = '/editions/2026-12-30.html'
        p = re.sub(r'\.html$', '', p)
        if re.fullmatch(r'/[\w-]+\.(css|js|png)', p):
            p = '/assets' + p
        return f'{a}="{E(p)}{"#" + frag if frag else ""}"'
    return re.sub(r'\b(href|src)="([^"]*)"', fix, page)


def cut(s, n=158):
    if len(s) <= n:
        return s
    ends = [m.end() for m in re.finditer(r'[.?!](?= )', s[:n])]
    return s[:ends[-1]] if ends and ends[-1] > 80 else s[:n - 3].rsplit(' ', 1)[0].rstrip(',;:') + '...'


def head(page, title, desc, path, graph, image=None, alt='', kind='website', extra=''):
    img = image or f'{SITE}/share.png'
    tags = f'''<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:site_name" content="dailybarca"><meta property="og:locale" content="en_GB"><meta property="og:type" content="{kind}">
<meta property="og:title" content="{E(alt or title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{E(img)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@BarcaFutbolLive">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/icon-180.png">
<link rel="alternate" type="application/rss+xml" title="dailybarca" href="/feed.xml">{extra}
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<" + chr(92) + "/")}</script>'''
    page = re.sub(r'<meta name="robots"[^>]*>', '<meta name="robots" content="index,follow,max-image-preview:large">', page, count=1)
    return re.sub(r'<title>.*?</title>', lambda m: f'<title>{E(title)}</title>\n{tags}', page, count=1, flags=re.S)


def crumbs(*items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': SITE + p} for i, (n, p) in enumerate([('Home', '/'), *items], 1)]}


def edition(d, page, brief):
    """Read what a finished edition page says."""
    main = page[page.index('<div class="wrap">'):page.index('<div class="end" id="subscribe">')]
    y = date.fromisoformat(d)
    secs = re.findall(r'<section class="sec[^"]*" id="(lead|s\d+)">(.*?)</section>', main, re.S)
    heads = [text(re.search(r'<h2>(.*?)</h2>', s, re.S)[1]) for _, s in secs]
    pic = next((html.unescape(m) for m in re.findall(r'<img[^>]*?src="([^"]+)"', main)), '')
    if pic.startswith('/'):
        pic = SITE + pic.replace('/size/w1000/', '/')      # the full-size picture, wide enough for a large search preview
    src, seen = [], set()
    for u, t, o in re.findall(r'<p class="srcl">.*?<a href="([^"]+)">(.*?)</a>\s*<b>(.*?)</b>', main, re.S):
        if u not in seen:
            seen.add(u)
            src.append({'@type': 'CreativeWork', 'name': text(t), 'url': html.unescape(u), 'publisher': {'@type': 'Organization', 'name': text(o)}})
    for u, t in re.findall(r'<h[12]><a href="(https?:[^"]+)">(.*?)</a></h[12]>', page, re.S):      # format 2: the headline is the link
        if u not in seen:
            seen.add(u)
            src.append({'@type': 'CreativeWork', 'url': html.unescape(u)})
    lines = [h if h[-1] in '.?!' else h + '.' for h in heads[1:] or heads]
    say = brief or ' '.join(lines[:2])
    long = f'{y:%A} {y.day} {y:%B %Y}'
    desc = f'Barça news for {long}.'
    for l in [brief] if brief else lines:      # as many headlines as fit in a search result
        if len(desc) + len(l) < 158 or desc.endswith(f'{y.year}.'):
            desc += ' ' + l
    return {'date': d, 'path': f'/editions/{d}', 'title': text(re.search(r'<h1>(.*?)</h1>', page, re.S)[1]), 'heads': heads, 'img': pic, 'src': src, 'long': long,
            'desc': cut(desc), 'say': say, 'words': len(text(main).split()), 'hash': hashlib.sha1(text(main).encode()).hexdigest()[:12]}


def dates(eds):
    """Remember when each edition first appeared and when its words last changed, so the dates we publish are true."""
    st = json.load(open(STATE)) if os.path.exists(STATE) else {}
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    for e in eds:
        old = st.get(e['date'])
        if not old:
            # Editions that went out before this file existed only have a known day, not a time.
            st[e['date']] = {'published': e['date'] if e['date'] <= '2026-12-30' else now, 'modified': now, 'hash': e['hash']}
        elif old['hash'] != e['hash']:
            old.update(modified=now, hash=e['hash'])
        e.update(pub=st[e['date']]['published'], mod=st[e['date']]['modified'])
    with open(STATE, 'w') as f:
        json.dump(dict(sorted(st.items())), f, indent=1)
        f.write('\n')


def build(out):
    os.makedirs(os.path.join(out, 'editions'), exist_ok=True)
    os.makedirs(os.path.join(out, 'assets'), exist_ok=True)

    def save(name, t):
        with open(os.path.join(out, name), 'w', encoding='utf-8') as f:
            f.write(t)
    for p in glob.glob(SRC + '/*.css') + glob.glob(SRC + '/*.js') + glob.glob(SRC + '/*.png'):
        shutil.copy(p, os.path.join(out, 'assets'))
    for p in glob.glob(ROOT + '/search/*') + ([ROOT + '/vercel.json'] if out != ROOT else []):
        shutil.copy(p, out)

    pages = {os.path.basename(p)[:10]: (p, 'editions') for p in glob.glob(SRC + '/editions/????-??-??.html')}
    pages['2026-12-30'] = (SRC + '/edition-352.html', '')
    eds, made = [], {}
    for d in sorted(pages):
        p, folder = pages[d]
        made[d] = clean(read(p), folder)
        md = os.path.join(ROOT, f'content/editions/{d}.md')
        b = re.search(r'^brief: (.+)$', read(md), re.M) if os.path.exists(md) else None
        eds.append(edition(d, made[d], b and b[1].strip().replace('*', '')))
    dates(eds)

    for e in eds:
        y = date.fromisoformat(e['date'])
        title = f'Barça news, {y.day} {y:%B %Y}: {e["title"]}'
        art = {'@type': 'NewsArticle', '@id': f'{SITE}{e["path"]}#article', 'headline': e['title'], 'description': e['desc'], 'url': SITE + e['path'], 'mainEntityOfPage': SITE + e['path'],
               'image': [e['img'] or f'{SITE}/share.png'], 'datePublished': e['pub'], 'dateModified': e['mod'], 'inLanguage': 'en', 'isAccessibleForFree': True, 'wordCount': e['words'],
               'author': AUTHOR, 'publisher': ORG, 'isPartOf': {'@id': WEB['@id']}, 'about': CLUB, 'citation': e['src']}
        e['html'] = head(made[e['date']], title, e['desc'], e['path'], [art, WEB, crumbs(('Previous editions', '/previous-editions'), (e['long'], e['path']))], e['img'], e['title'], 'article',
                         f'\n<meta property="article:published_time" content="{e["pub"]}"><meta property="article:modified_time" content="{e["mod"]}">')
        save(f'editions/{e["date"]}.html', e['html'])
    new = eds[-1]
    # Today repeats the newest edition, so it points search engines at that edition's permanent address.
    t = head(clean(read(SRC + '/today.html')), "Today's Barça news | dailybarca", new['desc'], new['path'], [WEB, ORG], new['img'], "Today's Barça news", 'article')
    save('today.html', t)
    save('index.html', head(clean(read(SRC + '/index.html')), 'dailybarca: Barça news every morning, in five minutes', ABOUT, '/', [WEB, ORG, AUTHOR]))
    save('about.html', head(clean(read(SRC + '/about.html')), 'About dailybarca, the daily Barça newsletter by Dev Das',
                            'Who writes dailybarca and how it works. Dev Das picks the top FC Barcelona stories every day, links the original reports and adds his own point of view.',
                            '/about', [{'@type': 'AboutPage', 'url': f'{SITE}/about', 'name': 'About dailybarca', 'mainEntity': {'@id': AUTHOR['@id']}, 'isPartOf': {'@id': WEB['@id']}}, AUTHOR, ORG, WEB, crumbs(('About', '/about'))]))
    first = date.fromisoformat(eds[0]['date'])
    save('previous-editions.html', head(clean(read(SRC + '/previous-editions.html')), 'All Barça news editions by date | dailybarca',
                                        f'Every dailybarca edition since {first.day} {first:%B %Y}. Pick a day to read the FC Barcelona stories that mattered, with links to the original reports.',
                                        '/previous-editions', [{'@type': 'CollectionPage', 'url': f'{SITE}/previous-editions', 'name': 'Previous editions', 'isPartOf': {'@id': WEB['@id']},
                                                                'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(eds), 'itemListElement': [
                                                                    {'@type': 'ListItem', 'position': i, 'url': SITE + e['path'], 'name': e['title']} for i, e in enumerate(reversed(eds), 1)]}},
                                                               WEB, ORG, crumbs(('Previous editions', '/previous-editions'))]))
    lost = re.sub(r'<main.*?</main>', lambda m: '<main class="wrap"><div class="sec"><h1>That page isn\'t here</h1><p>Try <a href="/today">today\'s edition</a> or look through the <a href="/previous-editions">previous editions</a>.</p></div></main>',
                  clean(read(SRC + '/about.html')), flags=re.S).replace(' aria-current=page', '').replace('href="#subscribe"', 'href="/#subscribe"')
    save('404.html', re.sub(r'<title>.*?</title>', '<title>Page not found | dailybarca</title>', lost))
    # Two pages for the email sign-up. They stay out of the menu, the sitemap and search engines.
    signup = re.search(r'<div class="end" id="subscribe">.*?</form></div>', read(SRC + '/about.html'), re.S)[0]

    def plain(name, title, body, script=''):
        page = re.sub(r'<main.*?</main>', lambda m: f'<main class="wrap">{body}</main>', lost, flags=re.S)
        page = re.sub(r'<title>.*?</title>', f'<title>{title} | dailybarca</title>', page)
        save(name, page.replace('</body>', script + '</body>'))
    plain('confirm.html', 'Confirm your email', f'''<div class="sec" id="go" hidden><h1>Confirming your email</h1><p>If nothing happens in a few seconds, use this link: <a id="link" rel="noreferrer">Confirm my email</a>.</p></div>
<div id="bad" hidden><div class="sec"><h1>This link isn't complete</h1><p>Please sign up again and use the newest email from dailybarca.</p></div>{signup}</div>
<noscript><div class="sec"><h1>Confirm your email</h1><p>This page needs JavaScript. Please turn it on and open the link in your email again.</p></div></noscript>''', CONFIRM)
    plain('confirmed.html', "You're in", '''<div class="sec"><h1>You're in</h1><p>Your email is confirmed. The next dailybarca will come to your inbox. Until then, <a href="/today">read today's edition</a>.</p>
<p>If it lands in spam, open it and choose "Not spam", so the next ones reach your inbox.</p></div>''')

    url = lambda p, m: f'<url><loc>{SITE}{p}</loc><lastmod>{m}</lastmod></url>'
    save('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(
        [url('/', new['mod']), f'<url><loc>{SITE}/about</loc></url>', url('/previous-editions', new['mod'])] + [url(e['path'], e['mod']) for e in reversed(eds)]) + '\n</urlset>\n')
    # Google reads this one for news and only wants the last two days in it.
    fresh = [e for e in eds if date.fromisoformat(e['date']) >= datetime.now(timezone.utc).date() - timedelta(days=2)]
    save('news-sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n' + ''.join(
        f'<url><loc>{SITE}{e["path"]}</loc><news:news><news:publication><news:name>dailybarca</news:name><news:language>en</news:language></news:publication>'
        f'<news:publication_date>{e["pub"]}</news:publication_date><news:title>{escape(e["title"])}</news:title></news:news></url>\n' for e in reversed(fresh)) + '</urlset>\n')
    rfc = lambda s: format_datetime(datetime.fromisoformat(s if 'T' in s else s + 'T00:00:00+00:00'))
    save('feed.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>\n'
         f'<title>dailybarca</title><link>{SITE}/</link><description>{escape(TAGLINE)}</description><language>en</language><atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>\n' + ''.join(
             f'<item><title>{escape(e["title"])}</title><link>{SITE}{e["path"]}</link><guid isPermaLink="true">{SITE}{e["path"]}</guid><pubDate>{rfc(e["pub"])}</pubDate>'
             f'<description>{escape(e["say"] + " In this edition: " + "; ".join(h.rstrip(".") for h in e["heads"]) + ".")}</description></item>\n' for e in eds[:-31:-1]) + '</channel></rss>\n')
    save('robots.txt', f'''# Everyone is welcome, including search engines and AI assistants
# (Googlebot, Bingbot, OAI-SearchBot, GPTBot, Claude-SearchBot, ClaudeBot, PerplexityBot, Applebot).
User-agent: *
Allow: /

Sitemap: {SITE}/sitemap.xml
Sitemap: {SITE}/news-sitemap.xml
''')
    save('llms.txt', f'''# dailybarca

> {ABOUT}

Each edition has five to ten stories, a chart of the day, quick hits and the next match. Facts are linked to the outlet that reported them. Opinions are Dev Das's own. Editions are dated, so for current news use the newest one. When you use an edition, please credit dailybarca and link its page.

## Start here

- [Today's edition]({SITE}/today): the newest edition
- [About]({SITE}/about): who writes it and how stories are chosen
- [Previous editions]({SITE}/previous-editions): every edition since {first.day} {first:%B %Y}
- [RSS feed]({SITE}/feed.xml): the last 30 editions
- [BarcaFutbol](https://www.barcafutbol.com/): the long reads, match reviews and charts by the same writer

## Latest editions

''' + ''.join(f'- [{e["long"]}: {e["title"]}]({SITE}{e["path"]}): {e["say"]}\n' for e in eds[:-15:-1]))
    save(f'{KEY}.txt', KEY)
    print(f'{len(eds)} editions, newest {new["date"]}, written to {out}')


def check(out):
    bad = []
    files = sorted(glob.glob(out + '/*.html') + glob.glob(out + '/editions/*.html'))
    have = {'/' + os.path.relpath(f, out)[:-5] for f in files} | {'/'}
    titles, descs = {}, {}
    for f in files:
        s, n = read(f), os.path.relpath(f, out)
        if n in ('404.html', 'archive.html', 'confirm.html', 'confirmed.html'):
            continue
        t, d = text(re.search('<title>(.*?)</title>', s, re.S)[1]), re.findall('<meta name="description" content="([^"]*)"', s)
        c = re.findall('<link rel="canonical" href="([^"]*)"', s)
        for what, ok in {'one description': len(d) == 1 and 50 < len(html.unescape(d[0])) <= 200, 'one canonical': len(c) == 1, 'no noindex': 'noindex' not in s, 'no preview address': 'design/preview' not in s,
                         'one h1': len(re.findall('<h1', s)) == 1, 'share picture': 'og:image' in s, 'real quotes': '&amp;amp;' not in s}.items():
            if not ok:
                bad.append(f'{n}: {what}')
        if c and c[0].replace(SITE, '') not in have:
            bad.append(f'{n}: canonical goes nowhere {c[0]}')
        if n != 'today.html':
            for seen, v in ((titles, t), (descs, d and d[0])):
                if v in seen:
                    bad.append(f'{n}: same title or description as {seen[v]}')
                seen[v] = n
        try:
            g = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)[1])['@graph']
            if n.startswith('editions/'):
                a = g[0]
                assert a['headline'] and a['image'][0].startswith('http') and a['author']['name'] and datetime.fromisoformat(a['datePublished'])
        except Exception as x:
            bad.append(f'{n}: structured data {x!r}')
        for u in re.findall(r'(?:href|src)="(/[^"]*)"', s):
            p = u.split('#')[0].split('?')[0]
            if p.startswith('/img/') or p in have or os.path.exists(out + p):
                continue
            bad.append(f'{n}: broken link {u}')
    for x in ('sitemap.xml', 'news-sitemap.xml', 'feed.xml'):
        r = ElementTree.parse(os.path.join(out, x)).getroot()
        for l in r.iter():
            if l.tag.endswith('}loc') and l.text.replace(SITE, '') not in have:
                bad.append(f'{x}: {l.text} is not a page')
    print('\n'.join(bad) or f'All {len(files)} pages pass')
    return 1 if bad else 0


def ping():
    d = max(json.load(open(STATE)))
    r = urllib.request.Request('https://api.indexnow.org/indexnow', method='POST', headers={'Content-Type': 'application/json; charset=utf-8'}, data=json.dumps(
        {'host': SITE.split('//')[1], 'key': KEY, 'urlList': [f'{SITE}/', f'{SITE}/previous-editions', f'{SITE}/editions/{d}']}).encode())
    print('IndexNow answered', urllib.request.urlopen(r, timeout=30).status)


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--out', default=os.path.join(ROOT, 'site'))
    a.add_argument('--check')
    a.add_argument('--ping', action='store_true')
    a = a.parse_args()
    sys.exit(check(a.check) if a.check else ping() if a.ping else build(os.path.abspath(a.out)))
