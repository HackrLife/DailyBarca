import json,os
R=os.path.join(os.path.dirname(__file__),'..','..','raw')
dom=json.load(open(f'{R}/players-profile-attributes-characteristics-seasonStatistics.json'))['items']
ucl=json.load(open(f'{R}/players-seasonStatistics-ucl-96518.json'))['items']
keys=['appearances','matchesStarted','minutesPlayed','goals','assists','expectedGoals','expectedAssists','penaltyGoals','headedGoals','bigChancesMissed','bigChancesCreated','totalShots','shotsOnTarget','touchesInOppBox','keyPasses','accurateFinalThirdPasses','accuratePassesPercentage','successfulDribbles','tackles','interceptions','clearances','ballRecovery','defensiveContributions','aerialDuelsWon','aerialLost','aerialDuelsWonPercentage']
def show(items,label):
    for it in items:
        ss=it['seasonStatistics']; st=ss['statistics']
        print('==',label,it['id'],it['name'],ss.get('season'),'age',it.get('age'),'team',(it.get('team') or {}).get('name') if isinstance(it.get('team'),dict) else it.get('team'))
        m=st.get('minutesPlayed') or 0
        out=[]
        for k in keys:
            v=st.get(k)
            p90 = round(v/m*90,3) if isinstance(v,(int,float)) and m and k not in ('appearances','matchesStarted','minutesPlayed','accuratePassesPercentage','aerialDuelsWonPercentage') else ''
            out.append(f'{k}={v}{" ("+str(p90)+"/90)" if p90!="" else ""}')
        print('   '+'; '.join(out))
show(dom,'DOM'); show(ucl,'UCL')
