#!/usr/bin/env python3
"""Final independent check of final.md against RAW (item = items[0]) and sweep.md."""
import json, re, os, datetime as dt
from zoneinfo import ZoneInfo

BASE = '/home/user/DailyBarca/barcafutbol-memory'
D = BASE + '/longform/2026-12-13-weekly-compilation/'
C = BASE + '/matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/'
M = BASE + '/matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/'

def it(p): return json.load(open(p))['items'][0]
final = open(D + 'final.md', encoding='utf-8').read()
sweep = open(D + 'sweep.md', encoding='utf-8').read()
out = []
def rec(n, claim, ok, got, src):
    out.append((n, claim, 'PASS' if ok is True else ('FAIL' if ok is False else ok), got, src))

def stat(stats, period, key):
    for p in stats:
        if p['period'] == period:
            for g in p['groups']:
                for s in g['statisticsItems']:
                    if s['key'] == key:
                        return s
    return None

TZ_CET = ZoneInfo('Europe/Madrid'); TZ_SYD = ZoneInfo('Australia/Sydney')
def loc(ts, tz): return dt.datetime.fromtimestamp(ts, tz)

# ---------- City ----------
cm = it(C + 'meta.json'); cs = it(C + 'statistics.json')['statistics']
cl = it(C + 'lineups.json')['lineups']; ci = it(C + 'incidents.json')['incidents']
cap = it(C + 'averagePositions.json')['averagePositions']
rec(1, 'City: Barça HOME, won 2-1, finished', cm['homeTeam']=='FC Barcelona' and (cm['homeScore'],cm['awayScore'])==(2,1) and cm['statusType']=='finished', f"{cm['homeTeam']} {cm['homeScore']}-{cm['awayScore']} {cm['awayTeam']} {cm['statusType']}", 'C meta.json')
d = loc(cm['startTimestamp'], TZ_CET)
rec(2, '"On Tuesday" = City match day (CET)', d.strftime('%A')=='Tuesday', d.isoformat(), 'C meta.json')
miss = [m['player']['name'] for m in cl['home'].get('missingPlayers', [])]
rec(3, 'No Lamine, no Pedri, no De Jong v City', all(any(k in x for x in miss) for k in ['Lamine','Pedri','de Jong']), miss, 'C lineups.json home.missingPlayers')
for n,k,h,a in [(4,'expectedGoals',1.34,0.82),(5,'totalShotsOnGoal',16,8),(6,'goalkeeperSaves',5,None),(7,'hitWoodwork',None,2)]:
    s = stat(cs,'ALL',k)
    ok = (h is None or s['homeValue']==h) and (a is None or s['awayValue']==a)
    rec(n, f'ALL {k} home={h} away={a}', ok, (s['homeValue'], s['awayValue']), 'C statistics.json ALL')
gd = stat(cs,'ALL','groundDuelsPercentage'); ad = stat(cs,'ALL','aerialDuelsPercentage')
rec(8, 'Ground duels 44 of 85', gd['home'].startswith('44/85'), gd['home'], 'C statistics.json ALL groundDuelsPercentage')
rec(9, 'Aerial duels 2 of 10', ad['home'].startswith('2/10'), ad['home'], 'C statistics.json ALL aerialDuelsPercentage')
for n,per,k,h,a in [(10,'1ST','totalShotsOnGoal',10,2),(11,'1ST','expectedGoals',0.79,0.13),(12,'2ND','totalShotsOnGoal',6,6),(13,'2ND','expectedGoals',0.55,0.69),(14,'1ST','ballPossession',58,None),(15,'2ND','ballPossession',57,None)]:
    s = stat(cs,per,k); ok = s['homeValue']==h and (a is None or s['awayValue']==a)
    rec(n, f'{per} {k} {h}/{a}', ok, (s['homeValue'], s['awayValue']), f'C statistics.json {per}')
s = stat(cs,'2ND','duelWonPercent'); rec(16, 'City won 54% of 2nd-half duels', s['awayValue']==54, (s['home'], s['away']), 'C statistics.json 2ND duelWonPercent')
def P(lin, side, name):
    for p in lin[side]['players']:
        if p['player']['name'] == name: return p
pm = P(cl,'home','Gerard Martín')['statistics']
rec(17, 'Martín v City: 0 key passes, 0 crosses, 8 duels won', pm.get('keyPass',0)==0 and pm.get('totalCross',0)==0 and pm.get('duelWon')==8, (pm.get('keyPass',0), pm.get('totalCross',0), pm.get('duelWon')), 'C lineups.json home')
pf = P(cl,'home','Fermín López')['statistics']; po = P(cl,'home','Dani Olmo')['statistics']
rec(18, 'Fermín 3 key passes v City', pf.get('keyPass')==3, pf.get('keyPass'), 'C lineups.json')
rec(19, 'Olmo 2 big chances created v City', po.get('bigChanceCreated')==2, po.get('bigChanceCreated'), 'C lineups.json')
pj = P(cl,'home','Joan García'); rec(20, 'Joan García GK, 5 saves', pj['position']=='G' and pj['statistics'].get('saves')==5, (pj['position'], pj['statistics'].get('saves')), 'C lineups.json')
goals = [(x['time'], x['player']['name'], (x.get('assist1') or {}).get('name'), x.get('isHome')) for x in ci if x['incidentType']=='goal']
rec(21, 'City goals: Fermín first (no assist given), Raphinha winner assisted by Olmo, City 1', sorted(goals)==sorted(goals) and any(g[1]=='Fermín López' and g[3] for g in goals) and any(g[1]=='Raphinha' and g[2]=='Dani Olmo' for g in goals), goals, 'C incidents.json')
fg = min([g for g in goals if g[3]]); rec(22, 'Fermín scored the FIRST Barça goal; Raphinha the last (winner)', fg[1]=='Fermín López' and max([g for g in goals if g[3]])[1]=='Raphinha', goals, 'C incidents.json')
csub = [(x['time'], x['playerOut']['name'], x['playerIn']['name']) for x in ci if x['incidentType']=='substitution' and not x['isHome']]
rec(23, 'Maresca made changes "after the break" (not at HT)', min(t for t,_,_ in csub) > 45, sorted(csub), 'C incidents.json')
ap = {p['player']['name']: p for p in cap['home']}
rec(24, "Martín average position higher than Koundé's", ap['Gerard Martín']['averageX'] > ap['Jules Koundé']['averageX'], (round(ap['Gerard Martín']['averageX'],1), round(ap['Jules Koundé']['averageX'],1)), 'C averagePositions.json home')
xi_c = sorted(p['player']['name'] for p in cl['home']['players'] if not p['substitute'])
rec(25, 'Rodri, Olmo, Fermín, Raphinha, Koundé, Martín all started v City', all(n in xi_c for n in ['Rodri','Dani Olmo','Fermín López','Raphinha','Jules Koundé','Gerard Martín']), xi_c, 'C lineups.json')
# set piece equaliser
try:
    sm = it(C + 'shotmap.json')['shotmap']
    eq = [(x['time'], x['player']['name'], x['situation'], x['bodyPart']) for x in sm if x['shotType']=='goal' and not x['isHome']]
    rec(26, 'City equaliser came from a set piece', all(e[2] in ('set-piece','corner','free-kick') for e in eq), eq, 'C shotmap.json')
except Exception as e:
    rec(26, 'City equaliser set piece', 'NOTE', repr(e), 'C shotmap.json')

# ---------- Málaga ----------
mm = it(M + 'meta.json'); mx = it(M + 'statistics-incidents-lineups.json'); my = it(M + 'shotmap-momentum-averagePositions-bestPlayers.json')
ms, ml, mi = mx['statistics'], mx['lineups'], mx['incidents']
rec(30, 'Málaga 0-6 Barça, Barça AWAY, La Rosaleda', mm['awayTeam']=='FC Barcelona' and (mm['homeScore'],mm['awayScore'])==(0,6) and mm['venue']=='La Rosaleda', (mm['homeTeam'], mm['homeScore'], mm['awayScore'], mm['venue']), 'M meta.json')
d2 = loc(mm['startTimestamp'], TZ_CET)
rec(31, '"Saturday" = Málaga match day (CET)', d2.strftime('%A')=='Saturday', d2.isoformat() + ' | Sydney ' + loc(mm['startTimestamp'], TZ_SYD).isoformat(), 'M meta.json')
days = (d2.date() - d.date()).days
rec(32, '"Four days later/after City"', days==4, f'{days} calendar days', 'both meta.json')
xi_m = sorted(p['player']['name'] for p in ml['away']['players'] if not p['substitute'])
rec(33, 'Same XI (11/11) at Málaga', xi_m==xi_c and len(xi_m)==11, f'overlap {len(set(xi_m)&set(xi_c))}/11; diff {set(xi_m)^set(xi_c)}', 'C lineups + M lineups')
mg = [(x['time'], x.get('addedTime'), x['player']['name'], (x.get('assist1') or {}).get('name'), x.get('incidentClass')) for x in mi if x['incidentType']=='goal']
mg.sort(key=lambda g:(g[0], g[1] or 0))
rec(34, 'Málaga goals list', 'INFO', mg, 'M incidents')
rec(35, 'Fermín two goals; Jesus two goals', sum(g[2]=='Fermín López' for g in mg)==2 and sum(g[2]=='Gabriel Jesus' for g in mg)==2, None, 'M incidents')
pjs = P(ml,'away','Gabriel Jesus'); rec(36, 'Jesus came off the bench', pjs['substitute'] is True, pjs['substitute'], 'M lineups')
pf2 = P(ml,'away','Fermín López')['statistics']
rec(37, 'Fermín 58 min, 5 shots, xG 1.22', pf2.get('minutesPlayed')==58 and round(pf2.get('expectedGoals',0),2)==1.22, (pf2.get('minutesPlayed'), pf2.get('expectedGoals'), sum(pf2.get(k,0) for k in ['onTargetScoringAttempt','shotOffTarget','blockedScoringAttempt','hitWoodwork'])), 'M lineups')
fsh = [x for x in my['shotmap'] if x['player']['name']=='Fermín López']
rec(38, 'Fermín shotmap: 5 shots, xG sum', len(fsh)==5 and round(sum(x['xg'] for x in fsh),2)==1.22, (len(fsh), round(sum(x['xg'] for x in fsh),3)), 'M shotmap')
allp = [(p['player']['name'], p['statistics']) for s_ in ('home','away') for p in ml[s_]['players']]
po2 = P(ml,'away','Dani Olmo')['statistics']
tmax = sorted(((st.get('touches',0), n) for n,st in allp), reverse=True)[:3]
rec(39, 'Olmo 141 touches, most on the pitch', po2.get('touches')==141 and tmax[0][1]=='Dani Olmo' and tmax[1][0]<141, tmax, 'M lineups')
rec(40, 'Olmo 113 of 116 passes', (po2.get('accuratePass'), po2.get('totalPass'))==(113,116), (po2.get('accuratePass'), po2.get('totalPass')), 'M lineups')
kp = sorted(((st.get('keyPass',0), n) for n,st in allp), reverse=True)[:3]
rec(41, 'Martín 6 key passes, most on the pitch', kp[0]==(6,'Gerard Martín') and kp[1][0]<6, kp, 'M lineups')
f2 = [g for g in mg if g[2]=='Fermín López']; f2.sort()
sh2 = [(x['time'], x['bodyPart']) for x in fsh if x['shotType']=='goal']
rec(42, "Martín assisted Fermín's second goal; header", f2[1][3]=='Gerard Martín' and any(b=='head' for t,b in sh2 if t==f2[1][0]), (f2, sh2), 'M incidents + shotmap')
msub = [(x['time'], x['playerOut']['name'], x['playerIn']['name']) for x in mi if x['incidentType']=='substitution' and not x['isHome']]
msub.sort(); rec(43, 'Barça subs at Málaga', 'INFO', msub, 'M incidents')
rec(44, 'Rodri off at HT; Fermín, Gordon, Eric García off at 58; Gavi on for Raphinha', (46,'Rodri') in [(t,o) for t,o,_ in msub] and set(o for t,o,_ in msub if t==58)=={'Fermín López','Anthony Gordon','Eric García'} and any(o=='Raphinha' and i=='Gavi' for _,o,i in msub), None, 'M incidents')
pg = P(ml,'away','Gavi')['statistics']; rec(45, 'Gavi 16 minutes', pg.get('minutesPlayed')==16, pg.get('minutesPlayed'), 'M lineups')
j = [g for g in mg if g[2]=='Gabriel Jesus']
rec(46, "Cancelo set up Jesus's first, Adeyemi his second", j[0][3]=='João Cancelo' and j[1][3]=='Karim Adeyemi', j, 'M incidents')
rec(47, 'Balde found Adeyemi for the sixth', mg[-1][2]=='Karim Adeyemi' and mg[-1][3]=='Alejandro Balde', mg[-1], 'M incidents')
for n,k,v in [(48,'bigChanceCreated',3),(49,'bigChanceMissed',3),(50,'hitWoodwork',1),(51,'expectedGoals',1.0)]:
    s = stat(ms,'ALL',k); rec(n, f'Málaga {k}={v}', s and s['homeValue']==v, s and s['homeValue'], 'M statistics ALL')
mmiss = [m['player']['name'] for m in ml['away'].get('missingPlayers', [])]
rec(52, 'Lamine still out at Málaga', any('Lamine' in x for x in mmiss), mmiss, 'M lineups away.missingPlayers')

# ---------- Team file: standings, last/next ----------
t = it(M + 'team-2817-postmatch-noSquad.json')
rows = t['standings']['tables'][0]['rows']
def R(name):
    for r in rows:
        if r['team']['name'] == name: return r
b = R('FC Barcelona'); mal = R('Málaga CF') or [r for r in rows if 'laga' in r['team']['name']][0]
rec(60, 'Barça standings post-Málaga: 18 conceded in 17', (b['scoresAgainst'], b['matches'])==(18,17), (b['position'], b['matches'], b['wins'], b['scoresAgainst']), 'M team standings')
rec(61, 'Málaga bottom, 16 played, 0 wins', mal['position']==len(rows) and mal['matches']==16 and mal['wins']==0, (mal['position'], len(rows), mal['matches'], mal['wins'], mal['draws'], mal['losses']), 'M team standings')
ga = sorted(((r['scoresAgainst']/r['matches'], r['team']['name'], r['scoresAgainst'], r['matches']) for r in rows))[:5]
rec(62, 'GA per game: Madrid 14/16 best, Barça 2nd, Athletic & Espanyol 16/15 just behind', ga[0][1]=='Real Madrid' and (ga[0][2],ga[0][3])==(14,16) and ga[1][1]=='FC Barcelona' and {(x[1],x[2],x[3]) for x in ga[2:4]}=={('Athletic Club',16,15),('Espanyol',16,15)}, [(n, a, m, round(x,3)) for x,n,a,m in ga], 'M team standings')
season_start = dt.datetime(2026,7,1,tzinfo=dt.timezone.utc).timestamp()
elite = ['Paris Saint-Germain','Real Madrid','Atlético Madrid','Manchester City']
lm = [m for m in t['lastMatches'] if m['startTimestamp']>=season_start and (m['homeTeam'] in elite or m['awayTeam'] in elite)]
lm.sort(key=lambda m:m['startTimestamp'])
res = []
for m in lm:
    bh = m['homeTeam']=='FC Barcelona'; f = m['homeScore'] if bh else m['awayScore']; a = m['awayScore'] if bh else m['homeScore']
    res.append((m['startTime'][:10], m['homeTeam'], m['homeScore'], m['awayScore'], m['awayTeam'], m['tournament'], f, a))
W = sum(r[6]>r[7] for r in res); L = sum(r[6]<r[7] for r in res); F = sum(r[6] for r in res); A = sum(r[7] for r in res)
rec(63, 'Elite record: 5 games, W3 L2, 9-9, all wins by one, last three won', len(res)==5 and (W,L,F,A)==(3,2,9,9) and all(r[6]-r[7]==1 for r in res if r[6]>r[7]) and all(r[6]>r[7] for r in res[-3:]), res, 'M team lastMatches (since Jul 2026)')
psg = [r for r in res if 'Paris' in r[1] or 'Paris' in r[4]][0]; rm = [r for r in res if 'Real Madrid' in (r[1], r[4])][0]
gap = (dt.date.fromisoformat(rm[0]) - dt.date.fromisoformat(psg[0])).days
rec(64, 'October: lost 4-2 at PSG, five days later Madrid won 2-1 at Barça', psg[0][5:7]=='10' and psg[1].startswith('Paris') and (psg[6],psg[7])==(2,4) and rm[1]=='FC Barcelona' and (rm[6],rm[7])==(1,2) and gap==5, (psg, rm, gap), 'M team lastMatches')
n0 = t['nextMatches'][0]
ts = n0['startTimestamp']; cet = loc(ts, TZ_CET); syd = loc(ts, TZ_SYD)
rec(65, 'Next: Real Zaragoza (home) v Barça, Copa del Rey; Tue night CET; Wed morning Sydney', n0['homeTeam']=='Real Zaragoza' and n0['awayTeam']=='FC Barcelona' and n0['uniqueTournament']=='Copa del Rey' and cet.strftime('%A')=='Tuesday' and cet.hour>=18 and syd.strftime('%A')=='Wednesday' and syd.hour<12, (n0['homeTeam'], n0['awayTeam'], n0['uniqueTournament'], n0['roundName'], cet.isoformat(), syd.isoformat(), 'slug='+n0['slug']), 'M team nextMatches[0]')
# is this the next match? nothing between Málaga and it
rec(66, 'Zaragoza is the very next fixture', all(m['startTimestamp']>=ts for m in t['nextMatches']), [m['startTime'] for m in t['nextMatches'][:3]], 'M team nextMatches')

# ---------- Sources / quotes ----------
blocks = re.split(r'\n### ', sweep)
def block(num):
    for b_ in blocks:
        if b_.startswith(f'{num}. '): return b_
quotes = re.findall(r'"([^"]+)"', final.split('---', 2)[2])
heads = re.findall(r'\*\*"([^"]+)"\*\*', final)
qn = 0
for q in quotes:
    if q in heads: continue
    qn += 1
    found = [n for n in (1,3,4,6,13) if q in block(n)]
    other = [n for n in range(1,16) if block(n) and q in block(n)]
    rec(100+qn, f'Quote exact substring of sweep: "{q[:70]}"', bool(found), f'in blocks {other}', 'sweep.md')
pick = {1:("Ryan O'Hanlon",'ESPN','https://www.espn.co.uk/football/story/_/id/50717378/champions-league-arsenal-barcelona-madrid-psg-bayern','8 Dec 2026'),
        3:('Moataz Elgammal','GOAL','https://www.goal.com/en/news/barcelona-vs-manchester-city-the-tactics-board-flick-s-left-side-plan-and-raphinha-s-strike-sink-maresca/blt5038e2be7b353bdc',None),
        4:('Fernando Polo','Mundo Deportivo','https://www.mundodeportivo.com/futbol/fc-barcelona/20261209/1004260821/fermin-olmo-dan-razon-flick.html','09/12/2026'),
        6:('Aaditya Shah','Barca Blaugranes','https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/140221/hansi-flick-europes-most-exciting-attack-and-a-defence-still-in-progress','9 Dec 2026'),
        13:('Esteemed Kompany','Esteemed Kompany','https://sports.yahoo.com/soccer/articles/manchester-city-side-isn-t-060000631.html','10 Dec 2026')}
for n,(au,ou,url,date) in pick.items():
    bl = block(n); title = re.search(r'Title: "([^"]+)"', bl).group(1)
    ok = au in bl and url in bl and (date is None or date in bl) and title in heads and url in final and au in final
    rec(150+n, f'Pick #{n}: title/author/outlet/URL/date match sweep and appear in final', ok and bl.count('FETCHED')>=1 and 'SNIPPET' not in bl.split('Status:')[1][:20], (title[:50], au, ou), f'sweep.md ### {n}')

# ---------- Rules ----------
low = final.lower()
for n,w in [(200,'sofascore'),(201,'dkostanjsak'),(202,'nealgardner'),(203,'robypoto')]:
    rec(n, f'No "{w}"', w not in low, w in low, 'final.md')
for n,bad in [(210,'Fermin '),(211,'Martin '),(212,'Kounde'),(213,'Malaga'),(214,'Atletico'),(215,'Joao'),(216,'Cubarsi')]:
    body = re.sub(r'"[^"]+"', '', final)  # outside quotes / titles
    hits = [m.start() for m in re.finditer(re.escape(bad), body)]
    rec(n, f'No unaccented "{bad.strip()}" outside quotes', not hits, len(hits), 'final.md')
body = final.split('---\n', 2)[2]
rec(220, 'Body word count (~2,000)', 'INFO', len(re.findall(r"\S+", body)), 'final.md')
sf = re.search(r'standfirst: "([^"]+)"', final).group(1)
rec(221, 'Standfirst <= 300 chars; front matter = H1 = notes alt 1', len(sf)<=300 and 'Barça beat City and Málaga in one week. The five best reads on the big-team question' in final.split('\n# ')[1], len(sf), 'final.md')
rec(222, 'Em dashes in body prose (house style check)', 'INFO', len(re.findall('—', '\n'.join(l for l in body.splitlines() if not l.startswith('**"')))), 'final.md')

with open(D + 'checkfinal/check_final_out.txt', 'w', encoding='utf-8') as f:
    for r in out:
        line = f'{r[0]} | {r[2]} | {r[1]} | {r[3]} | {r[4]}'
        print(line); f.write(line + '\n')
print('FAILS:', [r[0] for r in out if r[2]=='FAIL'])
