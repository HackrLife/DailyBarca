import json,glob,shutil,os
P='/root/.claude/projects/-home-user-DailyBarca/'
TR=P+'1c917a81-cfe8-54c8-ad23-707cfd607604/tool-results/'
for f in glob.glob(TR+'*.txt'):
    t=open(f).read()
    if '"lineups"' in t[:200]:
        d=json.loads(t); assert len(d['items'])==1
        i=d['items'][0]; open(f"raw/lineups-2026/{i['startTime'][:10]}-{i['id']}.json",'w').write(t)
    elif '"incidents"' in t[:200]:
        d=json.loads(t); open(f"raw/incidents/RZswx7SIxmeegcrFP-offset{d['offset']:02d}.json",'w').write(t)
    elif '"playerStatistics"' in t[:100]: open('raw/barca-squad-laliga-2627.json','w').write(t)
# inline results from the transcript
want={'h4YwPgVZySjflx1mF':'raw/player-matches-index.json','mECdfx52MorJOdYOa':'raw/barca-matches-index.json','Eib3CJxztMUBvt7w5':'raw/laliga-standings.json','H1TBbYIUaNj8RoJwj':'raw/barca-fixtures.json'}
for line in open(glob.glob(P+'1c917a81*.jsonl')[0]):
    if 'tool_result' not in line: continue
    o=json.loads(line)
    c=o.get('message',{}).get('content')
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')!='tool_result': continue
        x=b['content']; ts=[x] if isinstance(x,str) else [y.get('text','') for y in x if isinstance(y,dict)]
        for t in ts:
            if t.startswith('{"datasetId":"RZswx7SIxmeegcrFP"') and '"shotmap"' in t[:200]: open('raw/newcastle-15631368-shotmap.json','w').write(t)
            for k,p in want.items():
                if t.startswith('{"datasetId":"'+k+'"') and '"lineups"' not in t[:300]: json.loads(t); open(p,'w').write(t)
