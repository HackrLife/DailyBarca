from load import *
import math
b=[p for n,p in PL.items() if p['side']=='away']
xa=sum(p.get('expectedAssists',0) for p in b); kp=sum(p.get('keyPass',0) for p in b)
print('team xA',xa,'share',(PL['Karim Adeyemi']['expectedAssists']+PL['Gerard Martín']['expectedAssists'])/xa,'KP',kp)
sm=SMF['shotmap']
print('keys',list(sm[0].keys()))
for s in sorted(sm,key=lambda s:(s['time'],s.get('timeSeconds',0))):
    pc=s['playerCoordinates']; d=math.hypot(pc['x']*1.05,(pc['y']-50)*0.68)
    print(s['time'],s.get('addedTime'),s.get('timeSeconds'),'M' if s['isHome'] else 'B',s['player']['name'],s['shotType'],s.get('situation'),s.get('bodyPart'),round(s.get('xg',0),4),s.get('xgot'),s.get('goalMouthLocation'),pc,round(d,1))
m=[s for s in sm if s['isHome']]
print('Mal n',len(m),'xg',sum(s['xg'] for s in m))
w=[s for s in m if 63<=s['time']<=78]; print('63-78',sum(s['xg'] for s in w),len(w))
print('fast',[s['time'] for s in m if s.get('situation')=='fast-break'])
bb=[s for s in sm if not s['isHome']]; print('B n',len(bb),sum(s['xg'] for s in bb))
