"""Extra derived figures used in the copy. Formula beside each; inputs raw/ and data.json."""
import json,statistics as st
D=json.load(open('data.json'));R=D['baas_league_role_log'];o={}
ALL=D['pool_eredivisie']+D['pool_ger_fra']+D['pool_other_feeders']; ids={p['id'] for p in ALL}
prof={x['id']:x for f in('feeder-cb-profiles-89.json','ger-fra-cb-profiles-93.json','pool-cb-profiles-142.json') for x in json.load(open('raw/'+f))['items']}
o['foot_checked_inside_pool']=len(ids&set(prof)); o['pool']=len(ids); o['prof']=len(prof)
L=[m for m in R if m['role']=='LCB']; v=sorted([m['stats']['accurateOppositionHalfPasses'] for m in L],reverse=True)
o['lcb_opp']=v; o['lcb_total']=sum(v); o['top3']=sum(v[:3]); o['top3_share_lcb_%']=100*sum(v[:3])/sum(v); o['rest8_avg']=sum(v[3:])/8
o['pool_median_opp']=st.median(p['oppHalfPasses_p90'] for p in ALL); o['ere_median_opp']=st.median(p['oppHalfPasses_p90'] for p in D['pool_eredivisie'])
o['feye']=[m['stats'] for m in L if m['opponent']=='Feyenoord'][0]
for i in(1000228,1094827):
    p=json.load(open(f'raw/player-{i}-seasonHeatmap.json'))['items'][0]['seasonHeatmap']['points']; n=sum(q['count'] for q in p); o[f'heat_{i}']={'n':n,'opp_half_%':100*sum(q['count'] for q in p if q['x']>50)/n,'final_third_%':100*sum(q['count'] for q in p if q['x']>66.7)/n}
t=json.load(open('raw/team-2817-playerStatistics-matches.json'))['items'][0]['playerStatistics']
o['campos']=[(p['player']['name'],p['statistics']['minutesPlayed']) for p in t if p['player']['id'] in(1926117,)]
o['kp_lcb']=[(m['opponent'],m['stats'].get('keyPass')) for m in L]; o['lcb_kp_total']=sum(m['stats'].get('keyPass') or 0 for m in L)
o['kp_total']=sum(m['stats'].get('keyPass') or 0 for m in R)
o['lcb_ga']=sum(int(m['score'].split('-')[1 if m['venue']=='home' else 0]) for m in L)
json.dump(o,open('derived.json','w'),ensure_ascii=False,indent=1)
print({k:x for k,x in o.items() if k!='feye'}); print(o['feye'])
