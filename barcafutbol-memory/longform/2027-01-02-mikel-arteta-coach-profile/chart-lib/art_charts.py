"""Arteta coach profile charts. Arsenal #4a7fb5, Barça #a50044, everyone else grey. Numbers from derived.json only."""
import json,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,os.path.join(ROOT,'chart-lib'))
import numpy as np
from matplotlib.patches import Rectangle
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
import fl_charts as fc
from fl_charts import *
from fl_charts import _inside,_ov
D=json.load(open(os.path.join(ROOT,'derived.json')))
A='#4a7fb5';AT='#7fb2e5';B='#a50044';BT='#e0457b';G='#6b7787';GO='#e8b000'
c=lambda n:os.path.join(ROOT,'charts',n+'.png')
j=lambda n:os.path.join(ROOT,'chart-data',n+'.json')
PL='Arsenal · Premier League 2026/27 · 18 matches, to 30 Dec 2026'
def note(f,t,y=.045): f.text(.5,y,t,ha='center',fontsize=8.8,color=DIM)
SH={'Manchester City':'Man City','Coventry City':'Coventry','SSC Napoli':'Napoli','Ipswich Town':'Ipswich','Brighton & Hove Albion':'Brighton','Leeds United':'Leeds','LOSC Lille':'Lille','Nottingham Forest':'Forest','FC Bayern München':'Bayern','Fleetwood Town':'Fleetwood','Liverpool FC':'Liverpool','SK Slavia Praha':'Slavia Prague','Hull City':'Hull','Newcastle United':'Newcastle','Borussia Dortmund':'Dortmund','Tottenham Hotspur':'Tottenham','Manchester United':'Man United'}
def c01():
    R=D['results'];f=new_fig(14,8.2);t=header(f,'TEN CLEAN SHEETS, THEN NONE','Goals scored (up) and conceded (down), every competitive match',sub='Arsenal · all competitions 2026/27 · 27 matches, 16 Aug to 30 Dec 2026')
    ax=f.add_axes([.05,.27,.93,t-.32]);style_ax(ax,None);ax.spines['bottom'].set_visible(False)
    for i,m in enumerate(R):
        ax.bar(i,m['gf'],color=A,width=.66);ax.bar(i,-m['ga'],color=G,width=.66)
        if m['gf']: ax.text(i,m['gf']+.1,str(m['gf']),ha='center',va='bottom',fontsize=10,fontweight='bold',color=AT)
        if m['ga']: ax.text(i,-m['ga']-.1,str(m['ga']),ha='center',va='top',fontsize=10,fontweight='bold',color='#b8c0ca')
        else: ax.scatter([i],[-.35],s=75,color=GO,zorder=4)
        ax.text(i,-5.05,f"{SH.get(m['opponent'],m['opponent'])} ({'N' if 'Shield' in m['competition'] else m['venue']})",rotation=90,ha='center',va='top',fontsize=8.8,color=TEXT if m['competition']=='Premier League' else AT)
    ax.axhline(0,color='#9aa5b1',lw=1);ax.axvline(16.5,color=GO,ls='--',lw=1.2,ymin=.02,ymax=.93)
    ax.text(16.3,4.75,'To 7 November: 10 clean sheets in 17',ha='right',fontsize=11,fontweight='bold',color=GO);ax.text(16.7,4.75,'Since 21 November: 0 in 10',ha='left',fontsize=11,fontweight='bold',color=GO)
    ax.set_xlim(-.7,26.7);ax.set_ylim(-4.8,5.3);ax.set_xticks([]);ax.set_yticks([])
    lg=f.add_axes([.1,.06,.8,.03]);lg.axis('off');lg.legend(handles=[Line2D([],[],marker='s',ls='',color=A,label='Scored'),Line2D([],[],marker='s',ls='',color=G,label='Conceded'),Line2D([],[],marker='o',ls='',color=GO,label='Clean sheet')],loc='center',ncol=3,fontsize=9.5,facecolor=CARD_BG,edgecolor=BORDER,labelcolor=TEXT)
    note(f,'White names: Premier League. Blue names: cups, Champions League and Community Shield. Shoot-outs not counted',.035);footer(f);save(f,c('01-clean-sheets'),R,j('01-clean-sheets'))
def c02():
    S=D['seasons'];f=new_fig(13,8);t=header(f,'FROM EIGHTH TO CHAMPIONS',"Arsenal's league goals scored and conceded per match, by season",sub='Premier League 2019/20 to 2026/27 · 2026/27 after 18 matches')
    ax=f.add_axes([.06,.17,.91,t-.23]);style_ax(ax,'y');x=range(8)
    ax.plot(x,[s['gfpm'] for s in S],'o-',color=A,lw=2.6,ms=9);ax.plot(x,[s['gapm'] for s in S],'o-',color=G,lw=2.6,ms=9)
    for i,s in enumerate(S):
        ax.text(i-(.12 if i==2 else 0),s['gfpm']+.09,hu('{:.2f}',s['gfpm']),ha='center',fontsize=11,fontweight='bold',color=AT);ax.text(i,s['gapm']-.17,hu('{:.2f}',s['gapm']),ha='center',fontsize=11,fontweight='bold',color='#b8c0ca')
        p={1:'1st',2:'2nd',5:'5th',8:'8th'}[s['pos']];ax.text(i,2.86,p,ha='center',fontsize=13,fontweight='bold',color=GO if s['pos']==1 else TEXT)
    ax.set_xticks(list(x));ax.set_xticklabels([s['season'] for s in S],fontsize=10.5,color=TEXT);ax.set_xlim(-.5,7.5);ax.set_ylim(.3,3.1);ax.set_yticks([.5,1,1.5,2,2.5])
    l=f.add_axes([.1,.075,.8,.03]);l.axis('off');legend(l,[('Scored per match',A),('Conceded per match',G)],loc='center',ncol=2)
    note(f,'Top row: league position. 2019/20 is the whole club season, which Arteta joined in December',.04);footer(f);save(f,c('02-seasons'),S,j('02-seasons'))
def c03():
    M={m['event_id']:m for m in D['matches']};f=new_fig(12.5,10.4);t=header(f,'THE SAME SHAPE AT TWO HEIGHTS','Average positions of the starting eleven',sub='Liverpool 0-1 Arsenal, 1 Nov 2026 · Arsenal 2-4 Real Madrid, 9 Dec 2026 · listed 4-2-3-1 in both')
    out={}
    for k,(e,ti) in enumerate(((16363907,'At Anfield, holding a lead'),(16938805,'Real Madrid at home, pressing'))):
        pl_=[];m=M[e];ax=f.add_axes([.03+.49*k,.085,.46,t-.14]);ax.set_facecolor(BG_A);pitch_v(ax,pad=4);it=[]
        for p in m['xi']:
            X,Y=(100-p['y'])*W/100,p['x']*L/100
            for qx,qy in pl_:
                if abs(X-qx)<5 and abs(Y-qy)<4: X=qx+(5.2 if X>=qx else -5.2)
            pl_.append((X,Y));ax.scatter([X],[Y],s=430,color=A,edgecolor='white',lw=1.3,zorder=8);ax.text(X,Y,p['shirt'],ha='center',va='center',fontsize=8.5,fontweight='bold',color=TEXT,zorder=9);it.append((X,Y,p['name'].split()[-1].replace('Magalhães','Gabriel')))
        h=m['mean_x']*L/100;ax.plot([0,W],[h,h],color=GO,lw=1.6,ls='--',zorder=3)
        if k==1:
            q=next(i for i in it if i[2]=='Lewis-Skelly');it.remove(q);ax.text(q[0]+1.2,q[1]+3.9,'Lewis-Skelly',ha='right',va='center',fontsize=8.8,fontweight='bold',color=TEXT,zorder=12,bbox=dict(boxstyle='round,pad=.12',fc=BG_A,ec='none'))
        place_labels(ax,it,fontsize=8.8,avoid_pts=[(a,b) for a,b,_ in it],r_px=f.dpi*.14,bg=BG_A)
        ax.text(W/2,L+5,ti,ha='center',fontsize=12.5,fontweight='bold',color=AT);ax.set_ylim(-4,L+10);out[ti]=m['xi']+[{'mean_x':m['mean_x']}]
    note(f,'Gold line: average height of the ten outfield starters. Positions come from actions on the ball; overlapping markers are nudged sideways',.055);note(f,'Against Madrid, Konsa and Lewis-Skelly played the first half only',.035);footer(f);save(f,c('03-two-heights'),out,j('03-two-heights'))
def c04():
    f=new_fig(13,9.4);t=header(f,'MORE OF CALAFIORI\'S WORK IS IN THE FINAL THIRD','Where Calafiori and Rice are on the ball',sub='Premier League 2026/27 · to 30 Dec 2026')
    for k,n in enumerate(('Calafiori','Rice')):
        h=D['heat'][n];x0=.03+.5*k;ax=f.add_axes([x0,.1,.3,t-.16]);ax.set_facecolor(BG_A);gx,gy=np.mgrid[0:W:120j,0:L:186j];z=0
        for p in h['pts']: z=z+p['count']*np.exp(-((gx-(100-p['y'])*W/100)**2+(gy-p['x']*L/100)**2)/50)
        ax.contourf(gx,gy,z/z.max(),levels=14,cmap=LinearSegmentedColormap.from_list('t',[BG_A,A,'#fff6e0']),zorder=1);pitch_v(ax,lc='#4a5870',pad=3);ax.text(W+1.5,L/2,'attack ↑',rotation=90,va='center',fontsize=8.5,color=DIM);ax.set_xlim(-3,W+5)
        f.text(x0+.15,t-.012,n,ha='center',va='top',fontsize=14,fontweight='bold',color=AT);s=f.add_axes([x0+.315,.25,.135,t-.37]);s.axis('off');y=.98
        for l,v in (('By third',None),('Final',h['thirds'][2]),('Middle',h['thirds'][1]),('Own',h['thirds'][0]),('',None),('By lane',None),('Left',h['lanes'][0]),('Centre',h['lanes'][1]),('Right',h['lanes'][2])):
            if v is None: s.text(0,y,l,fontsize=10.5,fontweight='bold',color=TEXT,va='top')
            else: s.text(0,y,l,fontsize=10,color=DIM,va='top');s.text(1,y,hu('{:.1f}',v)+'%',ha='right',fontsize=11,fontweight='bold',color=AT,va='top')
            y-=.085
        s.set_xlim(0,1);s.set_ylim(0,1)
    note(f,'Shares of recorded actions. Brighter means more');footer(f);save(f,c('04-calafiori-rice'),{n:{k:v for k,v in D['heat'][n].items()} for n in D['heat']},j('04-calafiori-rice'))
def c05():
    K=[('Expected assists','expectedAssists'),('Distance covered','kilometersCovered'),('Possession','averageBallPossession'),('Completed passes','accuratePasses'),('Big chances','bigChances'),('Expected goals','expectedGoals'),('Goals','goalsScored'),('Corners','corners'),('Shots','shots'),('Completed dribbles','successfulDribbles'),('Accurate long balls','accurateLongBalls'),('Interceptions','interceptions'),('Tackles','tackles')]
    f=new_fig(12,8.8);t=header(f,'WHERE ARSENAL RANK','League position for each season total',sub=PL);ax=f.add_axes([.2,.13,.76,t-.19]);style_ax(ax,'x');n=len(K);out={}
    for i,(l,k) in enumerate(K):
        r=D['ranks'][k];y=n-i;out[l]=r;ax.plot([1,20],[y,y],color='#26303f',lw=5,solid_capstyle='round');ax.scatter([r],[y],s=430,color=A if r<=6 else G,zorder=4,edgecolor='white',lw=1);ax.text(r,y,str(r),ha='center',va='center',fontsize=10.5,fontweight='bold',color=TEXT,zorder=5);ax.text(.1,y,l,ha='right',va='center',fontsize=11,color=TEXT)
    ax.set_xlim(.4,20.6);ax.set_ylim(.3,n+.7);ax.set_yticks([]);ax.set_xticks([1,5,10,15,20]);ax.set_xlabel('Rank among 20 clubs (1 = most)',fontsize=10,color=DIM)
    note(f,'Season totals; Leeds and Everton have played 19 matches, the rest 18. Blue: top six. Few tackles and interceptions also follow from having the ball',.035);footer(f);save(f,c('05-league-ranks'),out,j('05-league-ranks'))
def c06():
    P=D['players'];f=new_fig(11.5,9);t=header(f,'WHO MAKES THE CHANCES','Key passes and expected assists per 90 minutes',sub='Arsenal outfield players with 450+ minutes · Premier League 2026/27, to 30 Dec 2026');ax=f.add_axes([.09,.12,.87,t-.17]);style_ax(ax,'both');ax.spines['left'].set_visible(True);ax.spines['left'].set_color(BORDER);top={'Ødegaard','Madueke','Rice','White','Tzolis','Saka'};it=[]
    for p in P:
        n=p['name'].split()[-1];n='Gabriel' if n=='Magalhães' else n;on=n in top;ax.scatter([p['kp90']],[p['xa90']],s=190 if on else 80,color=A if on else G,edgecolor='white' if on else 'none',zorder=5);it.append((p['kp90'],p['xa90'],n,TEXT if on else DIM))
    ax.set_xlim(-.05,2.75);ax.set_ylim(-.015,.31)
    for n_,dx,dy,ha in(('Guimarães',.05,0,'left'),('Hincapié',.05,-.007,'left'),('Timber',-.05,0,'right')):
        q=next(i for i in it if i[2]==n_);it.remove(q);ax.text(q[0]+dx,q[1]+dy,n_,ha=ha,va='center' if dy==0 else 'top',fontsize=9.5,fontweight='bold',color=DIM)
    place_labels(ax,it,fontsize=9.5,avoid_pts=[(a,b) for a,b,*_ in it],r_px=f.dpi*.07,offsets=[(0,.008),(0,-.008),(.05,0),(-.05,0),(.05,.01),(-.05,.01),(.05,-.01),(-.05,-.01)])
    ax.set_xlabel('Key passes per 90',fontsize=11,color=DIM);ax.set_ylabel('Expected assists per 90',fontsize=11,color=DIM);note(f,'Blue: the six highest for expected assists per 90. Saka has played 598 minutes',.035);footer(f);save(f,c('06-creators'),P,j('06-creators'))
def c07():
    S=D['seasons'];f=new_fig(12.5,7.8);t=header(f,'FEWER GOALS WITH THE HEAD','Share of league goals scored with the head',sub='Arsenal · Premier League 2019/20 to 2026/27 · 2026/27 after 18 matches');ax=f.add_axes([.05,.15,.92,t-.21]);style_ax(ax,None)
    for i,s in enumerate(S):
        ax.bar(i,s['headed_pct'],width=.66,color=GO if i==7 else A);ax.text(i,s['headed_pct']+.5,hu('{:.1f}',s['headed_pct'])+'%',ha='center',fontsize=12.5,fontweight='bold',color=GO if i==7 else AT);ax.text(i,1,f"{s['headed']} of {s['GF']}",ha='center',fontsize=10,fontweight='bold',color='#111111' if i==7 else TEXT)
    ax.set_xticks(range(8));ax.set_xticklabels([s['season'] for s in S],fontsize=10.5,color=TEXT);ax.set_yticks([]);ax.set_ylim(0,26);note(f,'A header is a clue to set pieces, not a count of them: some come from open play');footer(f);save(f,c('07-headers'),S,j('07-headers'))
def c08():
    T=D['table'];f=new_fig(11.5,9.4);t=header(f,'THE BEST BALANCE IN ENGLAND','Expected goals for and against, per match',sub='Premier League 2026/27 · 20 clubs, table of 1 Jan 2027');ax=f.add_axes([.09,.12,.87,t-.17]);style_ax(ax,'both');ax.spines['left'].set_visible(True);ax.spines['left'].set_color(BORDER);it=[]
    N={**SH,'Newcastle United':'Newcastle','Crystal Palace':'Palace','Aston Villa':'Villa'}
    for r in T:
        a=r['team']=='Arsenal';ax.scatter([r['xGpm']],[r['xGApm']],s=230 if a else 90,color=A if a else G,edgecolor='white' if a else 'none',zorder=5);it.append((r['xGpm'],r['xGApm'],N.get(r['team'],r['team']),AT if a else '#c2c9d2'))
    ax.set_xlim(.95,2.15);ax.set_ylim(2.2,.98);it.sort(key=lambda q:q[2]!='Arsenal')
    place_labels(ax,it,fontsize=9.2,avoid_pts=[(a,b) for a,b,*_ in it],r_px=f.dpi*.07,offsets=[(0,.025),(0,-.025),(.018,0),(-.018,0),(.018,.03),(-.018,.03),(.018,-.03),(-.018,-.03)])
    ax.set_xlabel('Expected goals for, per match',fontsize=11,color=DIM);ax.set_ylabel('Expected goals against, per match (fewer is higher)',fontsize=11,color=DIM);footer(f);save(f,c('08-xg-balance'),T,j('08-xg-balance'))
def c09():
    M=D['matches'];f=new_fig(13,8.4);t=header(f,'EIGHT MATCHES, GOOD AND BAD','Expected goals for and against',sub='Arsenal · eight selected matches, Premier League and Champions League 2026/27');ax=f.add_axes([.27,.12,.69,t-.17]);style_ax(ax,None);ax.spines['bottom'].set_visible(False);n=8;out=[]
    for i,m in enumerate(M):
        y=n-i;a,b=m['stats']['ALL']['expectedGoals'];ax.barh(y+.19,a,height=.35,color=A);ax.barh(y-.19,b,height=.35,color=G);ax.text(a+.04,y+.19,hu('{:.2f}',a),va='center',fontsize=11,fontweight='bold',color=AT);ax.text(b+.04,y-.19,hu('{:.2f}',b),va='center',fontsize=11,fontweight='bold',color='#b8c0ca')
        l=m['match'].replace('Brighton & Hove Albion','Brighton').replace('LOSC ','').replace('FC Bayern München','Bayern').replace('Liverpool FC','Liverpool').replace('Manchester City','Man City');ax.text(-.06,y+.12,l,ha='right',va='center',fontsize=11,fontweight='bold',color=TEXT);d=m['date'][8:10].lstrip('0')+' '+{'09':'Sep','10':'Oct','11':'Nov','12':'Dec'}[m['date'][5:7]];ax.text(-.06,y-.22,d+(' · UCL' if 'UEFA' in m['comp'] else ' · PL'),ha='right',va='center',fontsize=8.8,color=DIM);out.append([l,a,b])
    ax.set_xlim(0,4.1);ax.set_ylim(.4,8.7);ax.set_yticks([]);ax.set_xticks([]);legend(ax,[('Arsenal',A),('Opponent',G)],loc='upper right');note(f,'Two of the biggest wins, both defeats, three more elite opponents and the latest match. Not a season average');footer(f);save(f,c('09-eight-matches'),out,j('09-eight-matches'))
def c10():
    f=new_fig(14,10.6);t=header(f,'FOUR GOALS IN ONE HALF',"The build-up to each Real Madrid goal",sub='Arsenal 2-4 Real Madrid · Champions League · 9 Dec 2026')
    pos=[(.02,.5),(.51,.5),(.02,.065),(.51,.065)];hh=(t-.075)/2-.045
    for g,(x0,y0) in zip(D['madrid'],pos):
        ax=f.add_axes([x0,y0,.47,hh]);ax.set_facecolor(BG_A);pitch_h(ax);P_=lambda q:((100-q['x'])*L/100,(100-q['y'])*W/100)
        it=[];seq=g['seq'];last=None
        for a in seq:
            s=P_(a['playerCoordinates']);e=a.get('passEndCoordinates');ty=a['eventType']
            if last and ty!='goal' and np.hypot(s[0]-last[0],s[1]-last[1])>2: ax.plot([last[0],s[0]],[last[1],s[1]],color=DIM,ls=':',lw=1.4)
            if ty=='pass': e=P_(e);ax.annotate('',e,s,arrowprops=dict(arrowstyle='->',color=AT if a.get('isAssist') else TEXT,lw=2));last=e
            elif ty=='goal':
                if last and np.hypot(s[0]-last[0],s[1]-last[1])>2: ax.plot([last[0],s[0]],[last[1],s[1]],color=DIM,ls=':',lw=1.6)
                ax.annotate('',(L,(100-a['goalShotCoordinates']['y'])*W/100),s,arrowprops=dict(arrowstyle='->',color=GO,lw=2.4))
            else: last=s
            ax.scatter([s[0]],[s[1]],s=60,color=GO if ty=='goal' else '#d9dee5',zorder=6);nm=a['player']['name'].split()[-1] if isinstance(a['player'],dict) else a['player'].split()[-1]
            if nm not in [i[2] for i in it] or (nm=='Güler'): it.append((s[0],s[1],nm,GO if ty=='goal' else TEXT))
        OFF={2:[(-2,0,'right','center'),(-2,0,'right','center'),(-1.5,1.2,'right','bottom'),(1.5,1.5,'center','bottom'),(-1,-2.2,'right','top')],4:[(0,2,'center','bottom'),(0,2,'center','bottom'),(-2,0,'right','center'),(2,-1,'left','top'),(0,2,'center','bottom')],19:[(0,-2,'center','top'),(0,-2,'center','top')],45:[(-2.5,0,'right','center')]}[g['minute']]
        assert len(OFF)==len(it),(g['minute'],[q[2] for q in it])
        for (x_,y_,n_,c_),(dx,dy,ha,va) in zip(it,OFF): ax.text(x_+dx,y_+dy,n_,ha=ha,va=va,fontsize=8.8,fontweight='bold',color=c_,zorder=12)
        mn=f"{g['minute']}'" if not g['added'] else f"{g['minute']}+{g['added']}'";ax.set_title(f"{mn}  {g['scorer']}  {g['score'][0]}-{g['score'][1]}   xG {hu('{:.2f}',seq[-1]['xg'])}",fontsize=12,fontweight='bold',color=TEXT,pad=3)
    note(f,'Real Madrid attack to the right. White: pass. Blue: assist. Dotted: run or carry. Gold: shot. The fourth came from a corner with no build-up recorded',.035);footer(f);save(f,c('10-madrid-goals'),D['madrid'],j('10-madrid-goals'))
def c11():
    p=D['periods'];f=new_fig(12,7.6);t=header(f,'THE HALF HOUR AROUND THE BREAK','League goals by period of the match',sub=PL);ax=f.add_axes([.05,.16,.92,t-.22]);style_ax(ax,None)
    for i,(k,l) in enumerate(zip(('1','16','31','46','61','76'),("1-15","16-30","31-45","46-60","61-75","76-90"))):
        a,b=p[k];ax.bar(i-.2,a,width=.37,color=A);ax.bar(i+.2,b,width=.37,color=GO if k in('31','46') else G)
        ax.text(i-.2,a+.12,str(a),ha='center',fontsize=13,fontweight='bold',color=AT);ax.text(i+.2,b+.12,str(b),ha='center',fontsize=13,fontweight='bold',color=GO if k in('31','46') else '#b8c0ca')
    ax.set_xticks(range(6));ax.set_xticklabels(["1-15'","16-30'","31-45'","46-60'","61-75'","76-90'"],fontsize=11,color=TEXT);ax.set_yticks([]);ax.set_ylim(0,8.8);legend(ax,[('Scored',A),('Conceded',G),('Conceded, 31st to 60th minute',GO)],loc='upper left',ncol=3);note(f,'31 scored, 16 conceded. Eleven of the 16 came between the 31st and 60th minutes');footer(f);save(f,c('11-goal-periods'),p,j('11-goal-periods'))
def c12():
    m=next(m for m in D['matches'] if m['event_id']==16938807);f=new_fig(13,6);t=header(f,'THREE ON, TWO GOALS','How the substitutes finished Lille',sub='Arsenal 3-0 Lille · Champions League · 13 Oct 2026');ax=f.add_axes([.05,.14,.9,t-.2]);ax.set_facecolor(BG_A);ax.axis('off');ax.plot([0,90],[0,0],color='#4a5870',lw=3)
    for x in(0,15,30,45,60,75,90): ax.plot([x,x],[-.08,.08],color='#9aa5b1');ax.text(x,-.22,f"{x}'",ha='center',va='top',fontsize=9.5,color=DIM)
    for mi,tx,x in((64,"64'  Timber\nfrom Madueke",50),(67,"67'  Eze\nfrom Saka",67.5),(71,"71'  Saka\nfrom Havertz",84)):
        ax.plot([mi,x],[0,1],color=A,lw=1.4);ax.scatter([mi],[0],s=150,color=A,edgecolor='white',zorder=5);ax.text(x,1.05,tx,ha='center',va='bottom',fontsize=12,fontweight='bold',color=AT,bbox=dict(boxstyle='round,pad=.4',fc=CARD_BG,ec=A))
    ax.plot([65,65],[0,-.75],color=GO,lw=1.6);ax.scatter([65],[0],s=90,marker='D',color=GO,zorder=6);ax.text(65,-.8,"65'  Saka, Havertz and Ødegaard\non for Madueke, Gyökeres and Merino",ha='center',va='top',fontsize=11.5,fontweight='bold',color=GO,bbox=dict(boxstyle='round,pad=.4',fc=CARD_BG,ec=GO))
    ax.set_xlim(-2,97);ax.set_ylim(-1.7,1.9);note(f,'Blue: Arsenal goals. Gold: the triple substitution');footer(f);save(f,c('12-lille-finishers'),{'goals':m['goals'],'subs':m['subs']},j('12-lille-finishers'))
def pair(n,l1,l2,rows,nt):
    f=new_fig(13,9);t=header(f,l1,l2,sub='2026/27 · league after 18 matches, Champions League after 6');a_,b_=D['cmp'],None;out=[]
    for k,(ti,x,y_) in enumerate((('Champions League','ars_ucl','fcb_ucl'),('Own league','ars_pl','fcb_ll'))):
        ax=f.add_axes([.21+.4*k,.14,.34,t-.23]);style_ax(ax,None);ax.spines['bottom'].set_visible(False);ax.set_title(ti,fontsize=13,fontweight='bold',color=TEXT,pad=8)
        for i,(l,key,fm) in enumerate(rows):
            y=len(rows)-i;a,b=D['cmp'][x][key],D['cmp'][y_][key];mx=max(a,b);ax.barh(y+.19,a/mx*100,height=.34,color=A);ax.barh(y-.19,b/mx*100,height=.34,color=B);ax.text(a/mx*100+2,y+.19,hu(fm,a),va='center',fontsize=10.5,fontweight='bold',color=AT);ax.text(b/mx*100+2,y-.19,hu(fm,b),va='center',fontsize=10.5,fontweight='bold',color=BT);out.append([ti,l,a,b])
            if k==0: ax.text(-4,y,l,ha='right',va='center',fontsize=10.8,color=TEXT)
        ax.set_xlim(0,122);ax.set_ylim(.4,len(rows)+.6);ax.set_xticks([]);ax.set_yticks([])
    l=f.add_axes([.1,.085,.8,.03]);l.axis('off');legend(l,[('Arsenal',A),('Barcelona',B)],loc='center',ncol=2);note(f,nt,.042);footer(f);save(f,c(n),out,j(n))
def c13(): pair('13-with-the-ball','WITH THE BALL','Arsenal and Barça per match',[('Possession (%)','possession','{:.1f}'),('Goals','goalsScored','{:.2f}'),('Expected goals','expectedGoals','{:.2f}'),('Shots','shots','{:.1f}'),('Big chances','bigChances','{:.2f}'),('Completed dribbles','successfulDribbles','{:.1f}'),('Crosses','totalCrosses','{:.1f}')],'Bar length: share of the higher value in each row. Different leagues, so the left panel is the fairer one')
def c14(): pair('14-without-the-ball','WITHOUT THE BALL','Arsenal and Barça per match',[('Goals conceded','goalsConceded','{:.2f}'),('Shots faced','shotsAgainst','{:.1f}'),('Big chances faced','bigChancesAgainst','{:.2f}'),('Passes faced in own third','totalFinalThirdPassesAgainst','{:.1f}'),('Ball recoveries','ballRecovery','{:.1f}'),('Opponents caught offside','offsidesAgainst','{:.2f}')],'Bar length: share of the higher value in each row. Different leagues, so the left panel is the fairer one')
if __name__=='__main__':
    for k in (sys.argv[1:] or [f'{i:02d}' for i in range(1,15)]):
        try: globals()['c'+k]();print(k,'ok')
        except Exception as e: print(k,'FAIL',type(e).__name__,str(e)[:600])
