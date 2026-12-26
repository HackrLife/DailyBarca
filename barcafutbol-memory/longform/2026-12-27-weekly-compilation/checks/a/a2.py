import json,glob
M='../../matches/2026-27/'
fs=glob.glob('../2026-12-16-rodri-vs-marc-bernal/raw/lineups/*.json')+glob.glob(M+'*/raw/lineups.json')+glob.glob(M+'*/raw/review/*lineups*.json')+glob.glob(M+'*/raw/fresh-match-lineups.json')
def f(o,pid,path=''):
    if isinstance(o,dict):
        i=o.get('id')==pid or o.get('playerId')==pid or (isinstance(o.get('player'),dict) and o['player'].get('id')==pid)
        if i and ('statistics' in o or 'substitute' in o): yield path,o
        else:
            for k,v in o.items(): yield from f(v,pid,path+'/'+k)
    elif isinstance(o,list):
        for k,v in enumerate(o): yield from f(v,pid,path+f'/{k}')
K=['minutesPlayed','duelWon','duelLost','aerialWon','aerialLost','accuratePass','totalPass','ballRecovery','totalTackle','interceptionWon']
for p in fs:
    j=json.load(open(p))
    for q,o in f(j,827606): 
        s=o.get('statistics') or {}
        print(p[-75:],q,o.get('substitute'),{k:s.get(k) for k in K})
