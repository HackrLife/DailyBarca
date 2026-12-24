import re
f=lambda p:[b.strip() for b in re.sub(r' *<!--.*?-->','',open(p).read()).split('\n\n') if b.strip()]
u,s=f('checks/verified.md'),f('final.md');print(len(u),len(s))
for i,(a,b) in enumerate(zip(u,s)):
    print(f'#{i}','SAME '+b[:60000] if a==b else 'V: '+a+'\nF: '+b);print()
