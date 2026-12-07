import json,re,os
B=os.path.join(os.path.dirname(__file__),'..','..')
u=json.load(open(f'{B}/raw/players-seasonStatistics-ucl-96518.json'))['items']
for it in u:
    if it['id'] in (1153270,974505):
        st=it['seasonStatistics']['statistics']; print(it['name'],'possLost',st['possessionLost'],round(st['possessionLost']/st['minutesPlayed']*90,2),'rec',st['ballRecovery'])
t=open(f'{B}/preview/thread.md').read()
posts=re.split(r'^## Post (\d)/5 · (\d+) chars.*$',t,flags=re.M)
for i in range(1,len(posts),3):
    body=posts[i+2].strip('\n')
    print('post',posts[i],'claimed',posts[i+1],'len',len(body.strip()))
