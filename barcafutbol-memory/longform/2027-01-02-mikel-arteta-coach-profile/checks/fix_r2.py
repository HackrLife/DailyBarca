import re
t=open('draft.md').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
w=" On the other side Ben White has five league assists in 816 minutes."
r(w,"")
r("He does most of it from the left, so he is an extra attacker more than an extra midfielder, and the centre-back behind him has to live with the consequences.","Calafiori does most of it from the left, so he is an extra attacker more than an extra midfielder, and the centre-back behind him has to live with the consequences."+w)
r("## From eighth to champions, defence first","## From eighth to champions in six and a half years")
r("It took him six and a half years, and the defence came good before anything else.","It was a slow climb, and the goals arrived before the defence did.")
r("The club liked where he was going: in October it gave him a contract to June 2030.","In October he signed a contract to June 2030.")
r("What keeps them top is that everybody else is worse.","By the standards of this league they are still very good.")
r("They are no longer a stingy one.","They are just less stingy than they were.")
r("It is a strange way to praise a footballer, and after watching Rice drag Arsenal through December I know exactly what he means.","It is a strange way to praise a footballer, and a clear one.")
r("This one still wins that way, eight times out of 12, which is why the change is unfinished, and a manager who waits until that stops working has waited too long.","This one still wins by a single goal, eight times out of 12, so the change is unfinished. But a manager who waits for the old way to stop working has waited too long.")
r(", but it is still a long way for one team to travel in five weeks.",".")
r("It would be a natural lesson to take from it, and you could understand a man who had finished second three times holding on to it.","The natural lesson was that defence wins titles, and you could understand a man who had finished second three times holding on to it.")
r("Arsenal prefer a few good chances to a lot of hopeful ones.","Arsenal get by on a few good chances rather than a lot of hopeful ones.")
r("In January last year Arteta asked","In January last year he asked")
r("In Europe both have conceded eight goals in six matches,","Both have conceded eight goals in six Champions League matches,")
open('draft.md','w').write(t)
p='chart-lib/art_charts.py';t=open(p).read();r("CALAFIORI REACHES THE FINAL THIRD MORE OFTEN","MORE OF CALAFIORI'S WORK IS IN THE FINAL THIRD".replace("'","\\'"));open(p,'w').write(t)
