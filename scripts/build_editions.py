#!/usr/bin/env python3
"""Build the edition pages, the homepage's previous-edition cards and the archive.

Reads content/editions/DATE.md. A day that has only the older data/DATE.json
(the format the morning push still uses) is rendered from that file instead,
so a new morning edition never breaks the site.

content/editions/DATE.md, one block per "## " line:

  title: Headline of the edition, with *the last part* in colour
  brief: One or two plain sentences for its row on the homepage   (optional, the first two headlines are used without it)
  ## lead | BarcaFutbol slug | Headline | Short name | image | image caption   (image and caption optional)
  ## match | BarcaFutbol review slug | Headline | Short name                    (a match review when the lead is about something else)
  ## story | Tag | Short name | Headline | Italic line | source url            (its title and outlet are looked up)
  ## quick
  - La Masia watch: text with [links](https://...)
  ## chart | BarcaFutbol slug | chart number in that piece | Headline | How to read it
  ## tweet | post id | Headline
  ## poll | Question | option | option | option
  ## next is filled in from content/fixtures.json

Since 2 January 2027 an edition has "format: 2" and "source: URL" under its brief. Its
headline is the headline story and links to that source. The blocks, in this order:
  ## main | Short name            (the headline story; on match days a 300-word preview with two charts)
  ## story | | Short name | Headline | | source url      (2 or 3 of these make The Buzz; the headline is the link)
  ## know | Headline              (Did you know?, with its chart as an "img:" line)
  ## quick, ## tweet | post id |, ## poll       (as below)
  ## more | BarcaFutbol slug | Title             (the block with "Read the full article", last)
Charts drawn for an edition go in img/charts/DATE-1.png and are shown with "img: /img/charts/DATE-1.png | caption".

Paragraphs follow each block. "x: ID" embeds a post, "img: path | caption" a
photo, "> quote | who" a pull quote, "yt: ID | title" a video.

The edition after a match carries a brief match review linked to the full one on
barcafutbol.com. Put this line first under its ## lead or ## match (og = own goal):
  score: LaLiga, 8 Nov | Home | 1-2 | Away | Scorer 10; Scorer 45, 66 (pen) | Scorer 80
When the edition is already out, or is only a data/DATE.json, put the ## match block
alone in content/matches/DATE.md (DATE = the edition's day) and it is added on top.
"""
import glob, html, json, os, re, sys
from datetime import date, datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'design/preview')
BF = 'https://www.barcafutbol.com/'
IMG = '/design/preview/img/bf/'
E = lambda s: html.escape(s, quote=True)
POSTS = json.load(open(os.path.join(ROOT, 'content/posts.json')))
PIECES = json.load(open(os.path.join(ROOT, 'content/barcafutbol.json')))
FIX = sorted(json.load(open(os.path.join(ROOT, 'content/fixtures.json'))), key=lambda f: f['date_utc'])
# The source reports' own headlines, by address. An address that isn't here shows "Read the report".
TITLES = json.load(open(os.path.join(ROOT, 'content/source-titles.json')))
OUTLET = {'mundodeportivo.com': 'Mundo Deportivo', 'sport.es': 'SPORT', 'barcablaugranes.com': 'Barca Blaugranes', 'fcbarcelona.com': 'FC Barcelona', 'fcbarcelona.es': 'FC Barcelona',
          'marca.com': 'Marca', 'si.com': 'Sports Illustrated', 'lavanguardia.com': 'La Vanguardia', 'barcauniversal.com': 'Barça Universal', 'as.com': 'AS', 'en.as.com': 'AS',
          'cadenaser.com': 'Cadena SER', 'reuters.com': 'Reuters', 'everythingbarca.com': 'Everything Barça', 'espn.com': 'ESPN', 'espn.co.uk': 'ESPN', 'espn.com.sg': 'ESPN',
          'elpais.com': 'El País', 'elnacional.cat': 'El Nacional', 'nytimes.com': 'The Athletic', 'infobae.com': 'Infobae', 'football365.com': 'Football365', 'europapress.es': 'Europa Press',
          'cronicaglobal.elespanol.com': 'Crónica Global', 'elperiodico.com': 'El Periódico', 'eldesmarque.com': 'El Desmarque', 'sportsmole.co.uk': 'Sports Mole', 'aljazeera.com': 'Al Jazeera',
          'beinsports.com': 'beIN Sports', 'rtve.es': 'RTVE', 'goal.com': 'Goal', 'theguardian.com': 'The Guardian', 'cope.es': 'COPE', 'skysports.com': 'Sky Sports', 'bbc.com': 'BBC Sport',
          'laliga.com': 'LaLiga', 'uefa.com': 'UEFA', 'realmadrid.com': 'Real Madrid', 'mancity.com': 'Manchester City', 'ara.cat': 'Ara', 'apnews.com': 'AP', 'efe.com': 'EFE', 'football-espana.net': 'Football España',
          'estadiodeportivo.com': 'Estadio Deportivo', 'futbolfantasy.com': 'FútbolFantasy', 'elespanol.com': 'El Español', 'elconfidencial.com': 'El Confidencial', 'gazzetta.it': 'La Gazzetta dello Sport',
          'elcorreo.com': 'El Correo', 'sportaragon.com': 'SportAragón', 'cbssports.com': 'CBS Sports', 'sportstar.thehindu.com': 'Sportstar', 'fcbarcelonanoticias.com': 'FCBarcelonaNoticias', 'nbcsports.com': 'NBC Sports',
          'planetfootball.com': 'Planet Football', 'worldsoccertalk.com': 'World Soccer Talk', 'dpa-international.com': 'dpa', 'en.atleticodemadrid.com': 'Atlético de Madrid', 'barcafutbol.com': 'BarcaFutbol'}


# The menu, the icons beside it, the "More from BarcaFutbol" block and the footer are the same on every page.
ICON = {'substack': 'M22.539 8.242H1.46V5.406h21.08v2.836zM1.46 10.812V24L12 18.11 22.54 24V10.812H1.46zM22.54 0H1.46v2.836h21.08V0z', 'x': 'M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z', 'youtube': 'M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z', 'spotify': 'M12 0C5.4 0 0 5.4 0 12s5.4 12 12 12 12-5.4 12-12S18.66 0 12 0zm5.521 17.34c-.24.359-.66.48-1.021.24-2.82-1.74-6.36-2.101-10.561-1.141-.418.122-.779-.179-.899-.539-.12-.421.18-.78.54-.9 4.56-1.021 8.52-.6 11.64 1.32.42.18.479.659.301 1.02zm1.44-3.3c-.301.42-.841.6-1.262.3-3.239-1.98-8.159-2.58-11.939-1.38-.479.12-1.02-.12-1.14-.6-.12-.48.12-1.021.6-1.141C9.6 9.9 15 10.561 18.72 12.84c.361.181.54.78.241 1.2zm.12-3.36C15.24 8.4 8.82 8.16 5.16 9.301c-.6.179-1.2-.181-1.38-.721-.18-.601.18-1.2.72-1.381 4.26-1.26 11.28-1.02 15.721 1.621.539.3.719 1.02.419 1.56-.299.421-1.02.599-1.559.3z'}
svg = lambda k: f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{ICON[k]}"/></svg>'
LOGO = '<img src="barcafutbol-logo.png" width="122" height="106" alt="">'
ELSEWHERE = [('BarcaFutbol', BF, LOGO, 'The long reads, match reviews and charts'),
             ('Substack', 'https://barcafutbol.substack.com/', svg('substack'), 'BarcaFutbol in your inbox'),
             ('X', 'https://x.com/BarcaFutbolLive', svg('x'), '@BarcaFutbolLive'),
             ('YouTube', 'https://www.youtube.com/@BarcaFutbolLive', svg('youtube'), '@BarcaFutbolLive'),
             ('Podcast', 'https://open.spotify.com/show/6tmqdQBlKJP5Nl9NDin6Sf', svg('spotify'), 'Listen on Spotify')]
MENU = [('Home', './'), ('About', 'about.html'), ('Today', 'today.html'), ('Previous editions', 'previous-editions.html')]
NEW = 'target="_blank" rel="noopener"'
MODE = '<button class="mode" type="button" aria-label="Switch to dark mode"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/></svg></button>'
FOOTER = '<footer><div class="fg"><div class="fb"><a class="logo" href="./"><b>daily</b><span>barca</span></a><p>Every Barça story that matters, five minutes, every morning.</p></div>\n<div><h4>Read</h4><a href="about.html">About dailybarca</a><a href="today.html">Today</a><a href="previous-editions.html">Previous editions</a><a target="_blank" rel="noopener" href="https://www.barcafutbol.com/">BarcaFutbol</a><a target="_blank" rel="noopener" href="https://barcafutbol.substack.com/">Substack</a></div>\n<div><h4>Watch and listen</h4><a target="_blank" rel="noopener" href="https://www.youtube.com/@BarcaFutbolLive">YouTube</a><a target="_blank" rel="noopener" href="https://open.spotify.com/show/6tmqdQBlKJP5Nl9NDin6Sf">Podcast on Spotify</a><a target="_blank" rel="noopener" href="https://podcasts.apple.com/gb/podcast/fullback/id1717616011">Podcast on Apple</a><a target="_blank" rel="noopener" href="https://x.com/BarcaFutbolLive">X</a><a target="_blank" rel="noopener" href="https://www.instagram.com/barcafutbolsocial/">Instagram</a><a target="_blank" rel="noopener" href="https://www.tiktok.com/@barcafutbollive">TikTok</a></div>\n<div><h4>Apps</h4><p>Coming soon</p></div>\n<div><h4>Data analytics</h4><a target="_blank" rel="noopener" href="https://www.barcafutbol.com/analytics-course/">Free Analytics Course</a><a target="_blank" rel="noopener" href="https://github.com/HackrLife/FootBall-Analytics-Course">Course notebooks on GitHub</a></div></div><div class="fl">Photos: FC Barcelona. Charts: BarcaFutbol</div></footer>'
MORE = ('<section class="more5"><h4>More from BarcaFutbol</h4><div class="m5">'
        + ''.join(f'<a {NEW} href="{u}"><span class="mi">{s}</span><b>{n} ↗</b><small>{t}</small></a>' for n, u, s, t in ELSEWHERE) + '</div></section>\n')


def nav(on):
    return ('<nav><a class="logo" href="./" aria-label="dailybarca home"><b>daily</b><span>barca</span></a><div class="navr">'
            + ''.join(f'<a href="{u}"{" aria-current=page" if n == on else ""}>{n}</a>' for n, u in MENU) + '</div><div class="ics">'
            + ''.join(f'<a {NEW} href="{u}" title="{n}" aria-label="{n}, opens in a new tab">{s}</a>' for n, u, s, _ in ELSEWHERE)
            + f'</div><a class="btn" href="{"./" if on == "Previous editions" else ""}#subscribe">Subscribe free</a>' + MODE + '</nav>')


def frame(page, on):
    """Put the shared menu, block and footer into a page."""
    page = re.sub(r'<nav>.*?</nav>', lambda m: nav(on), page, count=1, flags=re.S)
    page = re.sub(r'<footer>.*?</footer>', lambda m: FOOTER, page, count=1, flags=re.S)
    page = re.sub(r'<section class="more5">.*?</section>\n', '', page, flags=re.S)
    return page.replace('<div class="pn">', MORE + '<div class="pn">', 1)


def outlet(u):
    h = re.sub(r'^www\.', '', re.sub(r'^https?://([^/]+).*', r'\1', u))
    return OUTLET.get(h, h)


def next_match(d):
    f = next((f for f in FIX if f['date_utc'][:10] >= d), None)
    if not f:
        return None
    t = datetime.fromisoformat(f['date_utc'].replace('Z', '+00:00')).astimezone(ZoneInfo('Europe/Madrid'))
    r = f['round']
    comp = f['comp'].replace('UEFA ', '') + (f', Matchday {r}' if isinstance(r, int) and 'Super' not in f['comp'] else f', {r}' if isinstance(r, str) else '')
    n = lambda x: x.replace('FC Barcelona', 'Barcelona')
    day = 'Today' if t.date().isoformat() == d else f'{t:%A} {t.day} {t:%B}'
    return {'k': 'next', 'f': [f'{n(f["home"])} vs {n(f["away"])}', comp, f'{t:%a} {t.day} {t:%b} · {t:%H:%M}', f'{day}, {t:%H:%M} Barcelona time'], 'b': []}


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', lambda m: f'<a href="{m[2]}">{m[1]}</a>', s)
    return re.sub(r'\*([^*]+)\*', r'<em>\1</em>', s)


def photo(p):
    return p if p.startswith(('/', 'http')) else IMG + ('size/w1000/' if 'size/' not in p else '') + p


def post(i):
    h = POSTS[i]['h']
    return (f'<div class="em x"><blockquote class="twitter-tweet" data-dnt="true" data-theme="light" data-align="center">'
            f'<a href="https://twitter.com/{h}/status/{i}">Post by @{h} on X</a></blockquote></div>')


def body(lines):
    out = []
    for l in lines:
        l = l.strip()
        if not l:
            continue
        if l.startswith('x: '):
            out.append(post(l[3:].strip()))
        elif l.startswith('img: '):
            p, c = [x.strip() for x in l[5:].split('|', 1)]
            out.append(f'<figure{" class=ch" if p.startswith("/img/charts/") else ""}><img loading="lazy" src="{E(photo(p))}" alt="{E(c)}"><figcaption>{inline(c)}</figcaption></figure>')
        elif l.startswith('yt: '):
            v, t = [x.strip() for x in l[4:].split('|', 1)]
            out.append(f'<div class="em vid"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{v}" title="{E(t)}" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe><div class="cap">{inline(t)}</div></div>')
        elif l.startswith('> '):
            q, w = [x.strip() for x in l[2:].rsplit('|', 1)]
            out.append(f'<blockquote class="q">"{inline(q)}"<cite>{inline(w)}</cite></blockquote>')
        else:
            out.append(f'<p>{inline(l)}</p>')
    return '\n'.join(out)


def number(d):
    return NUM[d]


def parse(d, folder='editions'):
    ed = {'date': d, 'blocks': []}
    cur = None
    for l in open(os.path.join(ROOT, f'content/{folder}/{d}.md')).read().split('\n'):
        if l.startswith('## '):
            f = [x.strip() for x in l[3:].split('|')]
            cur = {'k': f[0], 'f': f[1:], 'b': []}
            ed['blocks'].append(cur)
        elif cur is None:
            if l.startswith('title: '):
                ed['title'] = l[7:].strip()
            elif l.startswith('brief: '):
                ed['brief'] = l[7:].strip()
            elif l.startswith(('format: ', 'source: ')):
                ed[l[:6]] = l[8:].strip()
        else:
            cur['b'].append(l)
    return ed


def legacy(d):
    try:
        j = json.JSONDecoder().raw_decode(open(os.path.join(ROOT, f'data/{d}.json')).read())[0]
        assert j.get('stories') or j.get('cards')
    except Exception:
        return None
    en = lambda x: (x.get('en') if isinstance(x, dict) else x) or ''
    ed = {'date': d, 'title': en(j.get('title')) or en((j.get('stories') or j['cards'])[0]['headline']), 'blocks': []}
    for s in j.get('stories') or j.get('cards') or []:
        src = next((x for x in s.get('sources') or [] if x.get('url')), None)
        b = [en(s.get('summary'))] + [p for p in en(s.get('body')).split('\n') if p.strip()]
        ids = [str(t['id']) for t in s.get('tweets') or [] if str(t.get('id', '')).isdigit()]
        for t in (s.get('tweets') or []):
            POSTS.setdefault(str(t.get('id')), {'h': (t.get('handle') or 'i').lstrip('@')})
        if ids:
            b.insert(1, 'x: ' + ids[0])
        h = en(s['headline'])
        ed['blocks'].append({'k': 'story', 'f': [en(s.get('kicker')) or 'News', ' '.join(h.split()[:3]), h, '',
                             src['url'] if src else '', 'Read the source report' if src else '', (src.get('label') or src.get('name') or '') if src else ''], 'b': b})
    return ed


def full(slug, small):
    p = PIECES[slug]
    return (f'<a class="full" href="{BF}{slug}/"><span><small>{small}, by Dev Das</small>{E(p["t"])}</span><b>Read it on BarcaFutbol →</b></a>')


def split_score(lines):
    s = next((l for l in lines if l.startswith('score: ')), None)
    return s, [l for l in lines if l is not s]


def scoreboard(s):
    comp, home, res, away, hs, as_ = [x.strip() for x in s[7:].split('|')]
    x, y = res.split('-')
    li = lambda z: ''.join(f'<li>{E(re.sub(r"([0-9]+(?:[+][0-9]+)?)", r"\1" + chr(8242), g.strip()))}</li>' for g in z.split(';') if g.strip())
    return (f'<div class="score"><div class="sc">{E(comp)}</div><div class="sh"><b>{E(home)}</b><ul>{li(hs)}</ul></div>'
            f'<div class="sr2" aria-label="{E(home)} {x}, {E(away)} {y}">{x}<i>-</i>{y}</div><div class="sa"><b>{E(away)}</b><ul>{li(as_)}</ul></div></div>')


FORM = lambda n, t='Subscribe': f'<form><label class="sr" for="e{n}">Email address</label><input id="e{n}" type="email" placeholder="you@email.com"><button class="btn">{t}</button></form>'
SUB = '<div class="sub"><div><h4>Like this? Get it every morning.</h4><p>One email. Five minutes. Free.</p></div>' + FORM(1) + '</div>'
TAGC = {'lead': '', 'chart': ' g', 'tweet': ' k', 'story': ' b', 'next': ' b'}


def parts2(ed):
    """The sections of a "format: 2" edition."""
    out, n = [], 0
    sect = lambda t: f'<h3 class="sect">{t}</h3>\n'
    for b in ed['blocks']:
        k, f, t = b['k'], b['f'], body(b['b'])
        if k == 'main':
            out.append(f'<section class="sec v2" id="main">{t}</section>')
        elif k == 'match':
            score, lines = split_score(b['b'])
            slug, h = f[:2]
            out.append(f'<section class="sec v2" id="match"><h2><a href="{BF}{slug}/">{inline(h)}</a></h2>\n{scoreboard(score) if score else ""}\n{body(lines)}</section>')
        elif k == 'story':
            n += 1
            _, short, h, _, url = (f + [''] * 5)[:5]
            out.append(f'<section class="sec v2" id="s{n}">{sect("The Buzz") if n == 1 else ""}<h2><a href="{E(url)}">{inline(h)}</a></h2>\n{t}</section>')
        elif k == 'know':
            out.append(f'<section class="sec v2" id="chart">{sect("Did you know?")}<h2>{inline(f[0])}</h2>\n{t}</section>')
        elif k == 'quick':
            li = [l[2:].split(': ', 1) for l in b['b'] if l.startswith('- ')]
            out.append('<section class="sec v2" id="quick"><div class="qd"><h3>Quick Hits</h3>\n' + '\n'.join(f'<p><b>{E(a)}.</b> {inline(z)}</p>' for a, z in li) + '</div></section>')
        elif k == 'tweet':
            out.append(f'<section class="sec v2" id="tweet">{sect("Tweet of the day")}{post(f[0])}\n{t}</section>')
        elif k == 'poll':
            op = ''.join(f'<button type="button">{inline(o)}</button>' for o in f[1:])
            out.append(f'<section class="sec v2" id="poll">{sect("Your call")}<div class="poll" data-poll="closed"><h2>{inline(f[0])}</h2>\n<div class="opts">{op}</div>\n<p class="pnote" aria-live="polite">Pick the one you agree with.</p></div></section>')
        elif k == 'more':
            slug, h = f[:2]
            out.append(f'<section class="sec v2" id="more"><div class="fa"><img loading="lazy" src="{E(photo(PIECES[slug]["img"]))}" alt=""><div><p>{inline(h)}</p><a class="fb2" href="{BF}{slug}/">Read the full article</a></div></div></section>')
        else:
            raise SystemExit(f'{ed["date"]}: a format 2 edition has no "{k}" block')
    return out, n


def render(ed):
    d = ed['date']
    v2 = ed.get('format') == '2'
    if not v2 and not any(b['k'] == 'next' for b in ed['blocks']) and next_match(d):
        ed['blocks'].append(next_match(d))
    toc, out, n = [], [], 0
    if v2:
        out, n = parts2(ed)
    for b in [] if v2 else ed['blocks']:
        score, lines = split_score(b['b'])
        k, f, t = b['k'], b['f'], body(lines)
        if k in ('lead', 'match'):
            slug, h, short, im, cap = (f + [''] * 5)[:5]
            im = im or PIECES[slug]['img']
            cap = cap or PIECES[slug]['t']
            toc.append((k, 'Match review' if score else short))
            fig = f'<figure><img src="{E(photo(im))}" alt="{E(cap)}"><figcaption>{inline(cap)}. Image: BarcaFutbol</figcaption></figure>' if im else ''
            out.append(f'<section class="sec" id="{k}"><span class="tag">{"Match review" if score else "From BarcaFutbol"}</span><h2>{inline(h)}</h2>\n{scoreboard(score) if score else ""}{fig}\n{t}\n{full(slug, "The full match review" if score else "The full piece")}</section>' + (f'\n\n{SUB}' if k == 'lead' else ''))
        elif k == 'story':
            n += 1
            tag, short, h, dek, url, st, out_ = (f + [''] * 7)[:7]
            st, out_ = st or TITLES.get(url, 'Read the report'), out_ or (outlet(url) if url else '')
            toc.append((f's{n}', short))
            src = f'<p class="srcl"><span aria-hidden="true">🔗</span> <a href="{E(url)}">{inline(st)}</a> <b>{E(out_)}</b></p>' if url else ''
            dk = f'<p class="dek">{inline(dek)}</p>' if dek else ''
            out.append(f'<section class="sec lb" id="s{n}"><span class="tag b">{E(tag)}</span><h2>{inline(h)}</h2>{dk}{src}\n{t}</section>')
        elif k == 'quick':
            toc.append(('quick', 'Quick Hits'))
            li = []
            for l in b['b']:
                if l.startswith('- '):
                    a, z = l[2:].split(': ', 1)
                    li.append(f'<li><b>{E(a)}</b><span>{inline(z)}</span></li>')
            out.append('<section class="sec" id="quick"><div class="qh"><h2>Quick Hits</h2><ul>\n' + '\n'.join(li) + '</ul></div></section>')
        elif k == 'chart':
            slug, num, h, how = f[:4]
            im, alt = PIECES[slug]['figs'][int(num) - 1]
            toc.append(('chart', 'Chart of the day'))
            out.append(f'<section class="sec" id="chart"><span class="tag g">Chart of the day</span><h2>{inline(h)}</h2>\n<figure class="ch"><a href="{BF}{slug}/"><img loading="lazy" src="{E(im if im.startswith("http") else IMG + im)}" alt="{E(alt)}"></a><figcaption>{E(alt)}. Chart: Dev Das, BarcaFutbol{"" if im.startswith("http") else ". Data: Sofascore"}</figcaption></figure>\n<div class="how"><b>How to read it</b><p>{inline(how)}</p></div>\n{t}\n{full(slug, "More charts")}</section>')
        elif k == 'tweet':
            toc.append(('tweet', 'Tweet of the day'))
            out.append(f'<section class="sec" id="tweet"><span class="tag k">Tweet of the day</span><h2>{inline(f[1])}</h2>\n{post(f[0])}\n{t}</section>')
        elif k == 'poll':
            toc.append(('poll', 'Poll'))
            op = ''.join(f'<button type="button">{inline(o)}</button>' for o in f[1:])
            out.append(f'<section class="sec" id="poll"><div class="poll" data-poll="closed"><span class="tag">The poll</span><h2>{inline(f[0])}</h2>\n<div class="opts">{op}</div>\n<p class="pnote" aria-live="polite">Pick the one you agree with.</p></div></section>')
        elif k == 'next':
            toc.append(('next', 'Next match'))
            m, c, ko, note = (f + [''] * 4)[:4]
            out.append(f'<section class="sec" id="next"><span class="tag b">Next match</span><div class="next"><div><div class="m">{inline(m)}</div><div class="s">{inline(c)}{"<br>" + inline(note) if note else ""}</div></div><div class="k">{E(ko)}</div></div></section>')
    y = date.fromisoformat(d)
    i = DATES.index(d)
    link = lambda j: ('../edition-352' if DATES[j] == '2026-12-30' else DATES[j]) + '.html'
    pv = f'<a href="{link(i-1)}"><small>← Previous</small><b>{strip(EDS[DATES[i-1]]["title"])}</b></a>' if i else '<span></span>'
    nx = f'<a style="text-align:right" href="{link(i+1)}"><small>Next →</small><b>{strip(EDS[DATES[i+1]]["title"])}</b></a>' if i + 1 < len(DATES) else '<span></span>'
    cnt = n + sum(b['k'] in ('lead', 'main', 'match') for b in ed['blocks'])
    page = (HEAD.replace("Today's edition | dailybarca, 30 December 2026", f'{strip(ed["title"])} | dailybarca, {y.day} {y:%B %Y}')
            + f'''<header class="hero"><div><a class="back" href="../previous-editions.html">← Previous editions</a><div class="kick">Free · Every morning</div><div class="meta"><b>{y:%a} {y.day} {y:%b %Y}</b> · Edition #{number(d)} · {cnt} stories</div>
<h1>{f'<a href="{E(ed["source"])}">{inline(ed["title"])}</a>' if ed.get("source") else inline(ed["title"])}</h1>
''' + HERO + '\n<div class="wrap">' + ('<div class="toc">' + ''.join(f'<a href="#{a}">{E(z)}</a>' for a, z in toc) + '</div>' if toc else '') + '\n\n' + '\n\n'.join(out)
            + '\n\n' + END + f'<div class="pn">{pv}{nx}</div></div>\n' + FOOT)
    return page


strip = lambda s: E(s.replace('*', ''))
T = frame(open(os.path.join(OUT, 'edition-352.html')).read(), 'Previous editions')
rel = lambda s: re.sub(r'(href|src)="(?!https?:|/|#|\.\./)(\./)?([^"]*)"', r'\1="../\3"', s)
HEAD = rel(T[:T.index('<header class="hero">')])
HERO = T[T.index('<p class="lead">'):T.index('<div class="wrap">')]
END = rel(T[T.index('<div class="end" id="subscribe">'):T.index('<div class="pn">')])
FOOT = rel(T[T.index('<footer>'):])

DATES, EDS = [], {}
for p in sorted(glob.glob(os.path.join(ROOT, 'data/20??-??-??.json')) + glob.glob(os.path.join(ROOT, 'content/editions/*.md'))):
    d = os.path.basename(p).split('.')[0]
    if d in EDS:
        continue
    if os.path.exists(os.path.join(ROOT, f'content/editions/{d}.md')):
        EDS[d] = parse(d)
    elif d == '2026-12-30':
        EDS[d] = {'date': d, 'title': re.sub('<.*?>', '', re.search('<h1>(.*?)</h1>', T, re.S)[1]), 'own': 1, 'count': 7,
                  'img': '/design/preview/img/fcb/2026/12/29/71378e33-fa5b-4116-b46a-3001080eadce/_MGA9586.jpg?width=1600&height=1000',
                  'blocks': [{'k': 'story', 'f': ['', '', h], 'b': []} for h in ("Yamal is fit again, and I'd still start him on the bench.", "Joan García's mask needs more than four days.",
                             'Flick has fixed the defence with the players he had.')] + [{'k': 'quote', 'f': [], 'b': ['> Barcelona will never sell him. | Jorge Mendes on Lamine Yamal · via ESPN', 'img: /design/preview/img/fcb/2026/12/29/71378e33-fa5b-4116-b46a-3001080eadce/_MGA9586.jpg?width=640&height=400 |']}]}
    elif '--legacy' in sys.argv or d > '2026-12-30':
        old = legacy(d)
        if not old:
            print('skipped, no readable stories:', d)
            continue
        EDS[d] = old
    else:
        continue
# content/matches/DATE.md: a match review written after that day's edition. It goes at the top, unless the edition already has one.
for p in glob.glob(os.path.join(ROOT, 'content/matches/*.md')):
    d = os.path.basename(p)[:10]
    if d not in EDS or EDS[d].get('own'):
        print('match review waiting for an edition:', d)
    elif not any(l.startswith('score: ') for b in EDS[d]['blocks'] for l in b['b']):
        at = 1 if EDS[d]['blocks'][0]['k'] in ('lead', 'main') else 0
        EDS[d]['blocks'][at:at] = parse(d, 'matches')['blocks']
DATES = sorted(EDS)
# The first edition in the archive, 28 August, is number 240 and every edition day after it adds one.
ALL = sorted({os.path.basename(p)[:10] for p in glob.glob(os.path.join(ROOT, 'data/20??-??-??.json'))} | set(DATES))
NUM = {d: 240 + i for i, d in enumerate(ALL)}
# 29 and 30 November were both sent out as 323, so every number after that is one lower than the count.
NUM = {d: n - (d >= '2026-11-30') for d, n in NUM.items()}


def thumb(ed):
    for b in ed['blocks']:
        if b.get('k') in ('lead', 'match'):
            return photo((b['f'] + [''] * 4)[3] or PIECES[b['f'][0]]['img']).replace('w1000', 'w600')
        for l in b['b']:
            if l.startswith('img: '):
                return photo(l[5:].split('|')[0].strip())
    return ''


def card(d):
    ed = EDS[d]
    y = date.fromisoformat(d)
    if ed.get('own'):
        return re.search(r'<a class="card" href="edition-352.html">.*?</div></div></a>', ARCH, re.S)[0]
    st = [b for b in ed['blocks'] if b['k'] == 'story']
    lis = ''.join(f'<li>{inline(b["f"][2])}</li>' for b in st[:2])
    c = len(st) + sum(b['k'] in ('lead', 'main', 'match') for b in ed['blocks'])
    im = thumb(ed)
    im = f'<img loading="lazy" src="{E(im)}" alt="">' if im else ''
    return (f'<a class="card" href="editions/{d}.html">{im}<div class="cb"><div class="cd"><b>{y:%a} {y.day} {y:%b}</b><span>#{number(d)}</span></div>'
            f'<h3>{strip(ed["title"])}</h3><ul>{lis}</ul><div class="go">Read all {c} stories →</div></div></a>')


def rows():
    out = []
    for d in DATES[-5:-1][::-1]:
        ed, y = EDS[d], date.fromisoformat(d)
        im = thumb(ed)
        st = [b['f'][2].rstrip('.?!') + '.' for b in ed['blocks'] if b['k'] == 'story'][:2]
        u = 'edition-352.html' if ed.get('own') else f'editions/{d}.html'
        im = f'<img src="{E(im)}" alt="">' if im else ''
        out.append(f'<a class="row" href="{u}"><div class="im">{im}</div><div class="tx"><h3>{strip(ed["title"])}</h3><p>{inline(ed.get("brief") or " ".join(st))}</p></div>'
                   f'<div class="dt"><b>{y:%a}</b><strong>{y.day}</strong><i>{y:%b}</i></div></a>')
    return '\n'.join(out)


def feature():
    d = DATES[-1]
    ed, y = EDS[d], date.fromisoformat(d)
    st = [b['f'][2] for b in ed['blocks'] if b['k'] == 'story']
    c = ed.get('count') or len(st) + sum(b['k'] in ('lead', 'main', 'match') for b in ed['blocks'])
    q = next((l[2:].rsplit('|', 1) for b in ed['blocks'] for l in b['b'] if l.startswith('> ')), None)
    q = f'<div class="q1">"{inline(q[0].strip())}"</div><div class="who1">{inline(q[1].strip())}</div>' if q else ''
    im = ed.get('img') or thumb(ed).replace('w600', 'w1000')
    im = f'<img src="{E(im)}" alt="">' if im else ''
    return (f'<div class="feat"><div class="bar1"></div><a class="fi" href="today.html" aria-label="Read today\'s edition">{im}</a><div class="fx"><div class="meta"><b>{y:%a} {y.day} {y:%b}</b> · Edition #{number(d)} · {c} stories</div>'
            f'<h2><a href="today.html">{strip(ed["title"])}</a></h2><ul>' + ''.join(f'<li>{inline(s)}</li>' for s in st[:3])
            + f'</ul></div><div class="fside"><div>{q}</div><a class="read" href="today.html">Read today\'s edition →</a></div></div>')


ARCH = open(os.path.join(OUT, 'previous-editions.html')).read()

if __name__ == '__main__':
    os.makedirs(os.path.join(OUT, 'editions'), exist_ok=True)
    for d in DATES:
        if not EDS[d].get('own'):
            open(os.path.join(OUT, f'editions/{d}.html'), 'w').write(render(EDS[d]))
    cards, months = '', []
    for d in reversed(DATES):
        m = f'{date.fromisoformat(d):%B %Y}'
        if m not in months:
            cards += ('</div>' if months else '') + f'<div class="mon">{m}</div><div class="cards four">\n'
            months.append(m)
        cards += card(d) + '\n'
    save = lambda f, t: open(os.path.join(OUT, f), 'w').write(t)
    load = lambda f: open(os.path.join(OUT, f)).read()
    save('previous-editions.html', frame(ARCH[:ARCH.index('<div class="mon">')] + cards + '</div></main>\n' + ARCH[ARCH.index('<footer>'):], 'Previous editions'))
    save('about.html', frame(load('about.html'), 'About'))
    i = DATES.index('2026-12-30')
    ed352 = re.sub(r'(<div class="pn"><a href=")[^"]*("[^>]*><small>← Previous</small><b>).*?</b>', lambda m: f'{m[1]}editions/{DATES[i-1]}.html{m[2]}{strip(EDS[DATES[i-1]]["title"])}</b>', T, flags=re.S)
    if i + 1 < len(DATES):
        ed352 = re.sub(r'<(div|a) style="text-align:right"[^>]*><small>Next →</small><b>.*?</b></\1>', lambda m: f'<a style="text-align:right" href="editions/{DATES[i+1]}.html"><small>Next →</small><b>{strip(EDS[DATES[i+1]]["title"])}</b></a>', ed352, flags=re.S)
    save('edition-352.html', ed352)
    # Today is the newest edition, at an address that never changes.
    if DATES[-1] == '2026-12-30':
        today = ed352
    else:
        today = re.sub(r'href="(\d{4}-\d\d-\d\d\.html)"', r'href="editions/\1"', load(f'editions/{DATES[-1]}.html')).replace('="../', '="')
    save('today.html', frame(today, 'Today'))
    home = re.sub(r'(<!-- today -->).*?(<!-- /today -->)', lambda m: m[1] + feature() + m[2], load('index.html'), flags=re.S)
    home = re.sub(r'(<!-- rows -->).*?(<!-- /rows -->)', lambda m: m[1] + rows() + m[2], home, flags=re.S)
    save('index.html', frame(home, 'Home'))
    print(len(DATES), 'editions built')
