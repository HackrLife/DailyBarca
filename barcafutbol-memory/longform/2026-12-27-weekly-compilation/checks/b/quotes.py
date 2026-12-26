import glob,re,json,os
fs=glob.glob('/root/.claude/projects/-home-user-DailyBarca/**/*.jsonl',recursive=True)
pages={}
def walk(o):
    if isinstance(o,str):
        if '"actorName":"apify/web-fetch"' in o:
            try:
                b=json.loads(json.loads(o)['body']); pages[b['url']]=b['text']
            except Exception as e: pass
    elif isinstance(o,dict): [walk(v) for v in o.values()]
    elif isinstance(o,list): [walk(v) for v in o]
for f in fs:
    for l in open(f):
        if 'web-fetch' in l:
            try: walk(json.loads(l))
            except Exception: pass
d=open('clean.md').read()
secs=re.split(r'\n## ',d)[1:]
for s in secs:
    u=re.search(r'https://\S+',s).group(0); t=re.sub(r'\s+',' ',pages.get(u,''))
    print('\n',u,len(t))
    for q in re.findall(r'"([^"]+)"',s.split('**The Barca')[0])+re.findall(r'"([^"]+)"',s.split('**The Barca')[1]): print(q in t,'|',q[:110])
