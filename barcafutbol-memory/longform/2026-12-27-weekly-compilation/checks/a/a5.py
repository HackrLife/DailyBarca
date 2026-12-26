import json,re
f=json.load(open('raw/fresh-statistics-3-matches-TRANSCRIBED.json'))['matches']
at=json.load(open('raw/match-16462558-statistics-TRANSCRIBED.json'))['statistics_ALL']
o=[{k:m['statistics_ALL'][k][m['opponentSide']] for k in('expectedGoals','bigChanceCreated','totalShotsOnGoal')} for m in f]
o.append({k:at[k]['away'] for k in o[0]})
T=dict(expectedGoals=18.70,bigChanceCreated=43,totalShotsOnGoal=134)
for k in T:
    s=sum(x[k] for x in o); a,b=(T[k]-s)/14,s/4; print(k,round(s,2),'first14',a,'last4',b,'chg%',(b/a-1)*100)
# 2-dp inputs put xG on a rounding edge (0.965). Bound it with the season total and exact player sums.
first14,atl,mal=14.8524,0.5734,1.1063
lo=max(18.695-first14-atl-mal,1.235+0.935); hi=min(18.705-first14-atl-mal,1.245+0.945)
print('Celta+RSoc bounds',lo,hi,'-> last4 xG/match',(atl+mal+lo)/4,(atl+mal+hi)/4)
d=open('draft.md').read(); c=open('clean.md').read()
t=re.sub(r'<!--.*?-->','',d,flags=re.S); n=lambda s:re.sub(r'\s+([.,)])',r'\1',re.sub(r'\s+',' ',s)).strip()
print('clean.md matches draft:',n(t)==n(c)); print('dashes',re.findall('[—–]',t),'provider',re.findall('(?i)sofascore|according to|opta',t),'space-before-stop in clean',re.findall(r'\w+ [.,]',c))
# Rodri: LaLiga home rows, incl. current Real Sociedad and Celta, against season home split
print('Rodri home passes',23+84+123+63+119+55+31+76+104,26+96+129+65+124+61+31+80+108,'want 678 720')
