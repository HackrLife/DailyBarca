"""Checker A (data) - independent recomputation of every claim in clean.md from raw files."""
import json, re, datetime as dt
from zoneinfo import ZoneInfo
ROOT='/home/user/DailyBarca/barcafutbol-memory/'
B=ROOT+'matches/2026-27/'
C=B+'2026-12-08_barcelona-vs-manchester-city_16938782/raw/'
M=B+'2026-12-12_malaga-vs-barcelona_16462535/raw/review/'
W=ROOT+'longform/2026-12-13-weekly-compilation/'
L=lambda p: json.load(open(p))['items'][0]
clean=open(W+'clean.md',encoding='utf-8').read()
sweep=open(W+'sweep.md',encoding='utf-8').read()
results=[]
def chk(n,claim,ok,got,src):
    results.append((n,claim,'PASS' if ok else 'FAIL',got,src))
def intext(s): return s in clean

cmeta=L(C+'meta.json'); mmeta=L(M+'meta.json')
cst=L(C+'statistics.json'); clu=L(C+'lineups.json')['lineups']; cinc=L(C+'incidents.json')['incidents']; csh=L(C+'shotmap.json')['shotmap']
msil=L(M+'statistics-incidents-lineups.json'); msh=L(M+'shotmap-momentum-averagePositions-bestPlayers.json')['shotmap']
team=L(M+'team-2817-postmatch-noSquad.json')
def S(st,per,key):
    for p in st:
        if p['period']==per:
            for g in p['groups']:
                for i in g['statisticsItems']:
                    if i['key']==key: return i
def P(lus,side,name):
    for p in lus[side]['players']:
        if p['player']['name']==name: return p
def st(p,k): return (p.get('statistics') or {}).get(k) or 0
SYD=ZoneInfo('Australia/Sydney'); CET=ZoneInfo('Europe/Madrid')
def T(ts,tz=dt.timezone.utc): return dt.datetime.fromtimestamp(ts,dt.timezone.utc).astimezone(tz)

# 0. post-match file sanity
chk(0,'City lineups used are post-match: statistics.json lineups == lineups.json (review pull)', cst['lineups']==clu, 'equal' if cst['lineups']==clu else 'DIFFER', C+'statistics.json vs lineups.json; runs-review.md')
fresh=L(C+'fresh-match-lineups.json')['lineups']
chk(0,'fresh-match-lineups.json is the PRE-match (7 Dec) file, not used', fresh!=clu, 'differs from post-match lineups (preview file)', C+'runs.md')
chk(0,'City meta is finished match', cmeta['statusType']=='finished', cmeta['statusType'], C+'meta.json')
chk(0,'Málaga meta is finished match', mmeta['statusType']=='finished', mmeta['statusType'], M+'meta.json')
chk(0,'Barça played Málaga as away team', mmeta['awayTeam']=='FC Barcelona', mmeta['awayTeam'], M+'meta.json')

lm={m['id']:m for m in team['lastMatches']}
def sc(m): return m['homeScore']['current'] if isinstance(m['homeScore'],dict) else m['homeScore'], m['awayScore']['current'] if isinstance(m['awayScore'],dict) else m['awayScore']
def nm(t): return t['name'] if isinstance(t,dict) else t
# Intro
psg=lm[16938793]; rm=lm[16421080]
h,a=sc(psg); chk(1,'Lost 4-2 to PSG, in October (PSG home => Paris)', nm(psg['homeTeam'])=='Paris Saint-Germain' and (h,a)==(4,2) and T(psg['startTimestamp']).month==10, f"{nm(psg['homeTeam'])} {h}-{a} {nm(psg['awayTeam'])} {T(psg['startTimestamp']).date()}", M+'team-2817-postmatch-noSquad.json lastMatches[16938793]')
d=(T(rm['startTimestamp'],CET).date()-T(psg['startTimestamp'],CET).date()).days
chk(2,'five days later', d==5, f'{d} days (20 Oct -> 25 Oct)', 'same, lastMatches 16938793/16421080')
h,a=sc(rm); chk(3,'Real Madrid won 2-1 at our place', nm(rm['homeTeam'])=='FC Barcelona' and (h,a)==(1,2), f"{nm(rm['homeTeam'])} {h}-{a} {nm(rm['awayTeam'])}", 'same, lastMatches[16421080]')
miss=[(x['player']['name'],x['type']) for x in clu['home']['missingPlayers']]
ok=all((n,'missing') in miss for n in ['Lamine Yamal','Pedri','Frenkie de Jong'])
chk(4,'No Lamine, no Pedri, no De Jong v City', ok, str([m for m in miss if m[0] in('Lamine Yamal','Pedri','Frenkie de Jong')]), C+'lineups.json home.missingPlayers')
chk(5,'Barça won 2-1 v City', (cmeta['homeTeam'],cmeta['homeScore'],cmeta['awayScore'])==('FC Barcelona',2,1), f"{cmeta['homeScore']}-{cmeta['awayScore']}", C+'meta.json')
cxi=sorted(p['player']['name'] for p in clu['home']['players'] if not p.get('substitute'))
mxi=sorted(p['player']['name'] for p in msil['lineups']['away']['players'] if not p.get('substitute'))
chk(6,'Same eleven at Málaga (11/11)', cxi==mxi and len(cxi)==11, f'overlap {len(set(cxi)&set(mxi))}/11', C+'lineups.json + '+M+'statistics-incidents-lineups.json')
chk(7,'La Rosaleda', mmeta['venue']=='La Rosaleda', mmeta['venue'], M+'meta.json')
chk(8,'Won 6-0 at Málaga', (mmeta['homeScore'],mmeta['awayScore'])==(0,6), f"{mmeta['homeScore']}-{mmeta['awayScore']}", M+'meta.json')
mlu=msil['lineups']; minc=msil['incidents']
mg=[i for i in minc if i.get('incidentType')=='goal']
def gs(name): return sorted([i for i in mg if i['player']['name']==name],key=lambda i:(i['time'],i.get('addedTime') or 0))
chk(9,'Fermín scored two at Málaga', len(gs('Fermín López'))==2 and st(P(mlu,'away','Fermín López'),'goals')==2, f"{len(gs('Fermín López'))} goals", M+'statistics-incidents-lineups.json incidents/lineups')
j=P(mlu,'away','Gabriel Jesus')
chk(10,'Jesus came off the bench and scored two', j['substitute'] and len(gs('Gabriel Jesus'))==2, f"substitute={j['substitute']}, goals={len(gs('Gabriel Jesus'))}", 'same')
# ESPN section
elite_ids=[16938793,16421080,16421101,16462558,16938782]
el=[m for m in team['lastMatches'] if any(k in nm(m['homeTeam'])+nm(m['awayTeam']) for k in ['Paris Saint-Germain','Real Madrid','Atlético Madrid','Manchester City']) and m['startTimestamp']>=T(0).timestamp()+0 and T(m['startTimestamp']).date()>=dt.date(2026,7,1)]
chk(11,'Played the four elite opponents 5 times this season', len(el)==5 and sorted(m['id'] for m in el)==sorted(elite_ids), f"{len(el)}: {[ (nm(m['homeTeam']),sc(m),nm(m['awayTeam'])) for m in el]}", M+'team-2817-postmatch-noSquad.json lastMatches (season from Jul 2026)')
gf=ga=w=l=0; margins=[]
for m in el:
    h,a=sc(m); home=nm(m['homeTeam'])=='FC Barcelona'
    f,g=(h,a) if home else (a,h); gf+=f; ga+=g
    if f>g: w+=1; margins.append(f-g)
    elif f<g: l+=1
chk(12,'Won 3, lost 2', (w,l)==(3,2), f'W{w} L{l}', 'derived, same 5')
chk(13,'9 scored, 9 conceded', (gf,ga)==(9,9), f'{gf}-{ga}', 'derived')
chk(14,'All three wins by a single goal', margins==[1,1,1], str(margins), 'derived')
x=S(cst['statistics'],'ALL','expectedGoals'); chk(15,'xG 1.34 v 0.82', (x['homeValue'],x['awayValue'])==(1.34,0.82), f"{x['home']}/{x['away']}", C+'statistics.json ALL expectedGoals')
x=S(cst['statistics'],'ALL','totalShotsOnGoal'); chk(16,'16 shots to 8', (x['homeValue'],x['awayValue'])==(16,8), f"{x['home']}/{x['away']}", C+'statistics.json ALL totalShotsOnGoal')
x=S(cst['statistics'],'ALL','hitWoodwork'); chk(17,'City hit the woodwork twice', x['awayValue']==2, x['away'], C+'statistics.json ALL hitWoodwork')
chk(18,'"On Tuesday" = City match day', T(cmeta['startTimestamp'],CET).strftime('%A')=='Tuesday', T(cmeta['startTimestamp'],CET).strftime('%A %d %b %H:%M CET'), C+'meta.json startTimestamp')
chk(19,'Goal difference of zero against the best', gf-ga==0, gf-ga, 'derived')
chk(20,'ESPN piece "on the day of the City match" (8 Dec)', '8 Dec 2026, 08:33' in sweep and cmeta['date']=='2026-12-08', 'sweep #1 date 8 Dec 2026; match 2026-12-08', 'sweep.md #1 + meta.json')
# GOAL section
x=S(cst['statistics'],'ALL','groundDuelsPercentage'); chk(21,'Ground duels 44 of 85', (x['homeValue'],x['homeTotal'])==(44,85), x['home'], C+'statistics.json ALL groundDuelsPercentage')
x=S(cst['statistics'],'ALL','aerialDuelsPercentage'); chk(22,'Aerial duels 2 of 10', (x['homeValue'],x['homeTotal'])==(2,10), x['home'], C+'statistics.json ALL aerialDuelsPercentage')
gm=P(clu,'home','Gerard Martín')
chk(23,'Martín 0 key passes v City', st(gm,'keyPass')==0, st(gm,'keyPass'), C+'lineups.json home Gerard Martín keyPass (absent)')
chk(24,'Martín 0 crosses attempted v City', st(gm,'totalCross')==0, st(gm,'totalCross'), 'same, totalCross')
chk(25,'Martín won 8 duels v City', st(gm,'duelWon')==8, st(gm,'duelWon'), 'same, duelWon')
chk(26,'"Four days later" (8 Dec -> 12 Dec)', (T(mmeta['startTimestamp'],CET).date()-T(cmeta['startTimestamp'],CET).date()).days==4, '4 calendar days (3d 21.5h)', 'both meta.json')
gmm=P(mlu,'away','Gerard Martín')
allkp=[(p['player']['name'],st(p,'keyPass')) for s in('home','away') for p in mlu[s]['players']]
mx=max(k for _,k in allkp)
chk(27,'Martín 6 key passes at Málaga', st(gmm,'keyPass')==6, st(gmm,'keyPass'), M+'statistics-incidents-lineups.json lineups.away Gerard Martín')
chk(28,'... the most on the pitch', mx==6 and [n for n,k in allkp if k==6]==['Gerard Martín'], f"max {mx}; next {sorted(allkp,key=lambda t:-t[1])[1]}", 'same, both teams')
g33=[i for i in mg if i['player']['name']=='Fermín López' and i['time']==33][0]
s33=[s for s in msh if s['player']['name']=='Fermín López' and s['shotType']=='goal' and s['time']==33][0]
chk(29,"Martín set up Fermín's headed second goal", g33['assist1']['name']=='Gerard Martín' and s33['bodyPart']=='head' and g33['awayScore']==2, f"33' assist {g33['assist1']['name']}, bodyPart {s33['bodyPart']}, 0-{g33['awayScore']}", M+'incidents + shotmap')
# Polo section
cg=[i for i in cinc if i.get('incidentType')=='goal' and i['isHome']]
fl=P(clu,'home','Fermín López'); ol=P(clu,'home','Dani Olmo')
chk(30,'v City: Fermín scored the first', cg and sorted(cg,key=lambda i:i['time'])[0]['player']['name']=='Fermín López', [(i['time'],i['player']['name'],(i.get('assist1') or {}).get('name')) for i in cg], C+'incidents.json')
chk(31,'Fermín 3 key passes v City', st(fl,'keyPass')==3, st(fl,'keyPass'), C+'lineups.json Fermín keyPass')
w78=[i for i in cg if i['time']==78][0]
chk(32,"Olmo laid on Raphinha's winner", w78['player']['name']=='Raphinha' and w78['assist1']['name']=='Dani Olmo' and (w78['homeScore'],w78['awayScore'])==(2,1), f"78' {w78['player']['name']} assist {w78['assist1']['name']}", C+'incidents.json')
chk(33,'Olmo 2 big chances created v City', st(ol,'bigChanceCreated')==2, st(ol,'bigChanceCreated'), C+'lineups.json Olmo bigChanceCreated')
chk(34,'"pairing produced both goals" (Fermín goal + Olmo assist)', len(cg)==2, f'{len(cg)} Barça goals', C+'incidents.json')
fm=P(mlu,'away','Fermín López'); om=P(mlu,'away','Dani Olmo')
chk(35,'Started all 11 again', cxi==mxi, '11/11', 'see #6')
chk(36,'Fermín 58 minutes at Málaga', st(fm,'minutesPlayed')==58, st(fm,'minutesPlayed'), M+'lineups.away Fermín')
fs=[s for s in msh if s['player']['name']=='Fermín López']
chk(37,'Fermín 5 shots', st(fm,'totalShots')==5 and len(fs)==5, f"lineup {st(fm,'totalShots')}, shotmap {len(fs)}", 'lineups + shotmap')
chk(38,'Fermín 1.22 xG', round(st(fm,'expectedGoals'),2)==1.22 and round(sum(s['xg'] for s in fs),2)==1.22, f"{st(fm,'expectedGoals')} / shotmap sum {sum(s['xg'] for s in fs):.4f}", 'same')
allt=[(p['player']['name'],st(p,'touches')) for s in('home','away') for p in mlu[s]['players']]
chk(39,'Olmo 141 touches', st(om,'touches')==141, st(om,'touches'), M+'lineups.away Olmo touches')
chk(40,'... more than anyone on the pitch', max(t for _,t in allt)==141 and sum(1 for _,t in allt if t==141)==1, f"next {sorted(allt,key=lambda t:-t[1])[1]}", 'both teams')
chk(41,'Olmo 113 of 116 passes', (st(om,'accuratePass'),st(om,'totalPass'))==(113,116), f"{st(om,'accuratePass')}/{st(om,'totalPass')}", 'same')
rows={r['team']['name']:r for r in team['standings']['tables'][0]['rows']}
mal=rows['Málaga CF']
chk(42,'Málaga bottom of the table', mal['position']==len(rows)==20, f"pos {mal['position']} of {len(rows)}", M+'team-2817-postmatch-noSquad.json standings.tables[0]')
chk(43,'Málaga without a league win after 16 games', mal['wins']==0 and mal['matches']==16, f"P{mal['matches']} W{mal['wins']} D{mal['draws']} L{mal['losses']}", 'same')
chk(44,'standings are post-Málaga (Barça P17 incl. 6-0)', rows['FC Barcelona']['matches']==17, rows['FC Barcelona']['matches'], 'same')
gv=P(mlu,'away','Gavi'); sub=[i for i in minc if i.get('incidentType')=='substitution' and i['playerIn']['name']=='Gavi'][0]
chk(45,'Gavi 16 minutes at Málaga', st(gv,'minutesPlayed')==16, st(gv,'minutesPlayed'), M+'lineups.away Gavi')
chk(46,'Gavi came on for Raphinha', sub['playerOut']['name']=='Raphinha', f"{sub['time']}' for {sub['playerOut']['name']}", M+'incidents substitution')
# Shah section
bar=rows['FC Barcelona']; rmr=rows['Real Madrid']; ath=rows['Athletic Club']; esp=rows['Espanyol']
chk(47,'Barça conceded 18 in 17 league games', (bar['scoresAgainst'],bar['matches'])==(18,17), f"{bar['scoresAgainst']} in {bar['matches']}", 'standings')
chk(48,'Real Madrid conceded 14', rmr['scoresAgainst']==14, f"{rmr['scoresAgainst']} in {rmr['matches']}", 'standings')
chk(49,'Athletic and Espanyol 16 each', ath['scoresAgainst']==esp['scoresAgainst']==16, f"Ath {ath['scoresAgainst']} in {ath['matches']}, Esp {esp['scoresAgainst']} in {esp['matches']}", 'standings')
chk(50,'"all having played fewer matches"', all(r['matches']<17 for r in(rmr,ath,esp)), f"{rmr['matches']},{ath['matches']},{esp['matches']}", 'standings')
fewer=[(n,r['scoresAgainst'],r['matches']) for n,r in rows.items() if r['scoresAgainst']<18]
chk(51,'Only those three teams have conceded fewer than 18 in total', sorted(n for n,_,_ in fewer)==sorted(['Real Madrid','Athletic Club','Espanyol']), str(fewer), 'standings')
pg=sorted(((r['scoresAgainst']/r['matches']),n) for n,r in rows.items())
rank=[n for _,n in pg].index('FC Barcelona')+1
chk(52,'"just over one a game" (18/17)', 1<18/17<1.1, f"{18/17:.3f}", 'standings, derived')
chk(52.1,'"Second-best in the league" (goals against per game)', rank==2, f"rank {rank}; top3 per game {[(n,round(v,3)) for v,n in pg[:4]]}", 'standings, derived')
chk(52.2,'"level with Athletic Club and Espanyol (16 in 15)" per game', abs(18/17-16/15)<0.01, f"Barça {18/17:.3f} v {16/15:.3f} (Barça marginally better; level to 2 dp: {18/17:.2f} v {16/15:.2f})", 'standings, derived')
chk(52.3,'"well behind Real Madrid (14 in 16)"', (rmr['scoresAgainst'],rmr['matches'])==(14,16), f"{rmr['scoresAgainst']} in {rmr['matches']} = {14/16:.3f}", 'standings')
chk(52.4,'Athletic and Espanyol "16 in 15"', (ath['matches'],esp['matches'])==(15,15), f"{ath['matches']},{esp['matches']}", 'standings')
x=S(msil['statistics'],'ALL','bigChanceCreated'); chk(53,'Málaga 3 big chances', x['homeValue']==3, x['home'], M+'statistics ALL bigChanceCreated')
x=S(msil['statistics'],'ALL','bigChanceMissed'); y=S(msil['statistics'],'ALL','bigChanceScored'); chk(54,'missed all 3', x['homeValue']==3 and y['homeValue']==0, f"missed {x['home']}, scored {y['home']}", 'bigChanceMissed/Scored')
x=S(msil['statistics'],'ALL','hitWoodwork'); chk(55,'Málaga hit the woodwork once', x['homeValue']==1, x['home'], 'hitWoodwork')
x=S(msil['statistics'],'ALL','expectedGoals'); chk(56,'Málaga 1.00 xG', x['home']=='1.00', x['home'], 'expectedGoals')
chk(57,'Clean sheet', mmeta['homeScore']==0, mmeta['homeScore'], M+'meta.json')
subs=[(i['time'],i['playerOut']['name'],i['playerIn']['name']) for i in minc if i.get('incidentType')=='substitution' and not i['isHome']]
chk(58,'Rodri off at half-time', (46,'Rodri','Marc Bernal') in subs and st(P(mlu,'away','Rodri'),'minutesPlayed')==45, str([s for s in subs if s[1]=='Rodri']), M+'incidents substitutions')
s58={s[1] for s in subs if s[0]==58}
chk(59,'Fermín, Gordon and Eric García off just before the hour (58\')', s58=={'Fermín López','Anthony Gordon','Eric García'}, str(sorted(s58)), 'same')
chk(60,"Cancelo set up Jesus's first goal", [(i['time'],i['assist1']['name']) for i in gs('Gabriel Jesus')][0][1]=='João Cancelo', str([(i['time'],i['assist1']['name']) for i in gs('Gabriel Jesus')]), M+'incidents goals')
chk(61,'Adeyemi set up his second', [i['assist1']['name'] for i in gs('Gabriel Jesus')][1]=='Karim Adeyemi', 'see above', 'same')
six=[i for i in mg if i['awayScore']==6][0]
chk(62,'Balde found Adeyemi for the sixth', six['player']['name']=='Karim Adeyemi' and six['assist1']['name']=='Alejandro Balde', f"{six['time']}' {six['player']['name']} assist {six['assist1']['name']}", 'same')
chk(63,'"four days after City" (same eleven)', True, 'see #26', '')
# Esteemed Kompany section
for n,(per,key,side,exp,claim) in enumerate([
    ('1ST','totalShotsOnGoal','home',10,'1st half Barça 10 shots'),('1ST','totalShotsOnGoal','away',2,"City 2"),
    ('1ST','expectedGoals','home',0.79,'1st half xG 0.79'),('1ST','expectedGoals','away',0.13,'v 0.13'),
    ('2ND','totalShotsOnGoal','home',6,'2nd half shots 6 each (home)'),('2ND','totalShotsOnGoal','away',6,'(away)'),
    ('2ND','expectedGoals','away',0.69,'City 2nd-half xG 0.69'),('2ND','expectedGoals','home',0.55,'Barça 0.55'),
    ('2ND','duelWonPercent','away',54,'City won 54% of 2nd-half duels'),
    ('1ST','ballPossession','home',58,'possession 58% before break'),('2ND','ballPossession','home',57,'57% after')]):
    x=S(cst['statistics'],per,key); v=x[side+'Value']
    chk(64+n,claim,v==exp,f"{per} {key} {side}={x[side]}",C+f'statistics.json {per} {key}')
chk(75,'Rodri, Olmo, Fermín midfield v City (all started)', all(n in cxi for n in['Rodri','Dani Olmo','Fermín López']), 'all in XI', C+'lineups.json')
chk(76,'Decisive moment belonged to Olmo and Raphinha (78\' winner)', True, 'see #32', C+'incidents.json')
# Close
last5=sorted(el,key=lambda m:m['startTimestamp'])[-3:]
res=[]
for m in last5:
    h,a=sc(m); home=nm(m['homeTeam'])=='FC Barcelona'; f,g=(h,a) if home else (a,h); res.append(f>g)
chk(77,'Five games v the best, level on goals, last three won', len(el)==5 and gf==ga and all(res), f"last3 {[T(m['startTimestamp']).date().isoformat() for m in last5]} won={res}", 'derived')
mm=[(x['player']['name'],x['type']) for x in mlu['away']['missingPlayers']]
chk(78,'Lamine is still out (Málaga)', ('Lamine Yamal','missing') in mm, 'missing', M+'lineups.away.missingPlayers')
nx=team['nextMatches'][0]; u=T(nx['startTimestamp'])
tn=nx['tournament']['name'] if isinstance(nx['tournament'],dict) else nx['tournament']
chk(79,'Next: Real Zaragoza v Barça, Copa del Rey', nm(nx['homeTeam'])=='Real Zaragoza' and nm(nx['awayTeam'])=='FC Barcelona' and tn=='Copa del Rey', f"{nm(nx['homeTeam'])} v {nm(nx['awayTeam'])} ({tn})", M+'team-2817-postmatch-noSquad.json nextMatches[0]')
chk(80,'Tuesday night (CET)', T(nx['startTimestamp'],CET).strftime('%A %H:%M')=='Tuesday 21:00', T(nx['startTimestamp'],CET).strftime('%a %d %b %H:%M CET'), 'same startTimestamp')
chk(81,'Wednesday morning in Sydney', T(nx['startTimestamp'],SYD).strftime('%A %H:%M')=='Wednesday 07:00', T(nx['startTimestamp'],SYD).strftime('%a %d %b %H:%M AEDT'), 'same')
chk(82,'"Saturday" = Málaga match day', T(mmeta['startTimestamp'],CET).strftime('%A')=='Saturday', T(mmeta['startTimestamp'],CET).strftime('%a %d %b %H:%M CET')+' / '+T(mmeta['startTimestamp'],SYD).strftime('%a %H:%M Syd'), M+'meta.json')

# --- checks added for clean.md revision of 23:50Z ---
jg=P(clu,'home','Joan García')
chk(83,'Joan García had to make 5 saves v City', st(jg,'saves')==5 and S(cst['statistics'],'ALL','goalkeeperSaves')['homeValue']==5, f"player saves {st(jg,'saves')}, team {S(cst['statistics'],'ALL','goalkeeperSaves')['home']}", C+'lineups.json Joan García saves; statistics.json goalkeeperSaves')
ap=L(C+'averagePositions.json')['averagePositions']['home']; apd={p['player']['name']:p for p in ap}
chk(84,"Martín's average position higher than Koundé's", apd['Gerard Martín']['averageX']>apd['Jules Koundé']['averageX'], f"Martín X {apd['Gerard Martín']['averageX']:.1f} v Koundé X {apd['Jules Koundé']['averageX']:.1f}", C+'averagePositions.json home')
csubs=sorted((i['time'],i['playerOut']['name'],i['playerIn']['name']) for i in cinc if i.get('incidentType')=='substitution' and not i['isHome'])
chk(85,'"improved once Maresca changed things at half-time"', csubs[0][0]<=46, f"City subs: {csubs} (none at half-time; first at 50')", C+'incidents.json substitutions (away)')
hl=[i for i in cinc if i.get('incidentType')=='goal' and not i['isHome']][0]
hs=[s for s in csh if s['shotType']=='goal' and not s['isHome']][0]
chk(86,'City equaliser from a set piece (consistent with Elgammal)', hs['situation']=='set-piece', f"{hl['time']}' {hl['player']['name']} {hs['bodyPart']} {hs['situation']}", C+'shotmap.json')
chk(87,'"García there is the goalkeeper, Joan" (Barça GK = Joan García)', P(clu,'home','Joan García')['position']=='G', 'G', C+'lineups.json')
x=S(cst['statistics'],'2ND','expectedGoals'); y=S(cst['statistics'],'2ND','duelWonPercent')
chk(88,'"City had the better of the second half"', x['awayValue']>x['homeValue'] and y['awayValue']>y['homeValue'], f"2nd xG {x['home']}-{x['away']}, duels {y['home']}-{y['away']}", C+'statistics.json 2ND')
chk(89,'"against a weaker side" (Málaga bottom)', mal['position']==20, '20th', 'standings')
chk(90,'"Rodri, a former City midfielder" - in raw data?', False, 'NOT IN RAW (only sweep #2 ESPN headline "Rodri reminds Man City what they lost"); general knowledge true', 'sweep.md #2 (not a pick)')
chk(91,'"Balde, from La Masia" - in raw data?', False, 'NOT IN RAW; general knowledge true', '-')

# text binding: phrases checked above must still be present in clean.md
phr=["4-2 to PSG","five days later","2-1 at our place","No Lamine, no Pedri, no De Jong","same eleven again at La Rosaleda","won 6-0","Fermín scored two","played them 5 times","won 3 and lost 2","9 scored, 9 conceded","All three wins were by a single goal","1.34 expected goals to City's 0.82 and 16 shots to 8","woodwork twice","5 saves","44 of 85 duels","2 of 10","0 key passes and attempted 0 crosses","won 8 duels","higher than Koundé's","6 key passes, the most on the pitch","headed second goal","3 key passes","2 big chances","all 11 again","twice in 58 minutes from 5 shots worth 1.22 expected goals","141 touches","113 of 116 passes","after 16 games","16 minutes at Málaga, coming on for Raphinha","18 goals in 17 league games","(16 in 15)","(14 in 16)","Second-best in the league","3 big chances, missed all 3","woodwork once","1.00 expected goals","Rodri off at half-time","Fermín, Gordon and Eric García off just before the hour","Cancelo set up Jesus's first goal, Adeyemi his second","found Adeyemi for the sixth","10 shots to City's 2","0.79 expected goals to 0.13","level at 6 each","0.69 to 0.55","54% of the duels","58% before the break and 57% after","Real Zaragoza v Barça, Copa del Rey, Tuesday night","Wednesday morning in Sydney","changed things at half-time"]
for p in phr:
    if p not in clean: print('PHRASE NOT IN CURRENT clean.md:',p)

# Quotes
quotes=re.findall(r'"([^"]+)"',clean)
q_expected={
 "outplayed":1,
}
qi=100
for q in quotes:
    qq=q.strip()
    if qq.startswith('Drawbacks') or qq.startswith('Barcelona vs Manchester City: The tactics') or qq.startswith('Fermín y Olmo') or qq.startswith('Barcelona under Hansi') or qq.startswith('What this Manchester'):
        ok=qq in sweep; chk(qi,f'Title exact in sweep: {qq[:60]}',ok,'found' if ok else 'NOT FOUND','sweep.md'); qi+=1; continue
    ok=qq in sweep
    chk(qi,f'Quote substring of sweep: "{qq[:70]}"',ok,'found' if ok else 'NOT FOUND','sweep.md'); qi+=1

# attribution: each quote within its candidate block
blocks={1:"### 1.",3:"### 3.",4:"### 4.",6:"### 6.",13:"### 13."}
def block(n):
    s=sweep.index(f"### {n}. "); e=sweep.find("\n### ",s+5); return sweep[s:e]
attrib=[(1,"Ryan O'Hanlon","ESPN","https://www.espn.co.uk/football/story/_/id/50717378/champions-league-arsenal-barcelona-madrid-psg-bayern",["outplayed","The trade-offs certainly seem worth it when you're the better team, but it's less clear once the talent starts to even out.","Were those matches just a blip or a sign of an inherent weakness to Barça's lopsided approach?"],"8 Dec 2026"),
 (3,"Moataz Elgammal","GOAL","https://www.goal.com/en/news/barcelona-vs-manchester-city-the-tactics-board-flick-s-left-side-plan-and-raphinha-s-strike-sink-maresca/blt5038e2be7b353bdc",["were the better team for long spells despite missing three key players, and García's saves outweighed his part in the equaliser.","Barcelona won the ground battle and City won the air."],None),
 (4,"Fernando Polo","Mundo Deportivo","https://www.mundodeportivo.com/futbol/fc-barcelona/20261209/1004260821/fermin-olmo-dan-razon-flick.html",["todos los jugadores de calidad, y a estos dos les sobra, son importantes cuando la exigencia es total","Conclusión final: Olmo y Fermín son compatibles juntos y Flick la clavó al ponerlo en práctica."],"09/12/2026"),
 (6,"Aaditya Shah","Barca Blaugranes","https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/140221/hansi-flick-europes-most-exciting-attack-and-a-defence-still-in-progress",["I think Barca under Flick are still good in defence, but not excellent, which is what we should be striving for.","Barcelona should have signed a left-footed center-back in the summer when the Julian Alvarez deal didn’t go ahead."],"9 Dec 2026"),
 (13,"Esteemed Kompany","Esteemed Kompany","https://sports.yahoo.com/soccer/articles/manchester-city-side-isn-t-060000631.html",["This City squad isn't built for that."],"10 Dec 2026")]
for n,auth,outlet,url,qs,date in attrib:
    b=block(n)
    chk(qi,f'#{n} author/outlet/URL match sweep ({auth}, {outlet})', auth in b and outlet in b and url in b and url in clean and auth in clean, 'ok', f'sweep.md ### {n}'); qi+=1
    if date: chk(qi,f'#{n} date ({date}) in sweep block', date in b, 'ok', f'sweep.md ### {n}'); qi+=1
    for q in qs:
        chk(qi,f'#{n} quote in correct block and in clean: {q[:50]}', q in b and q in clean, 'ok' if q in b and q in clean else f'in block={q in b} in clean={q in clean}', f'sweep.md ### {n}'); qi+=1
# banned
for w in ['sofascore','dkostanjsak','nealgardner','robypoto']:
    chk(qi,f'No mention of {w}', w not in clean.lower(), 'absent' if w not in clean.lower() else 'PRESENT', 'clean.md'); qi+=1

with open('check_a_out.txt','w') as f:
    for r in results: f.write(' | '.join(str(x) for x in r)+'\n')
print(len(results),'checks;',sum(r[2]=='FAIL' for r in results),'FAIL')
for r in results:
    if r[2]=='FAIL': print(r)
