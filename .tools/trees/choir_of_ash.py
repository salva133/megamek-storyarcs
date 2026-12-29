# story tree of choir_of_ash
from common import *
import datetime
r,P,ID=load(ROOT/'choir_of_ash'/'storyArc.xml'); T=lambda n:X(P[n].findtext('title'))
vals={v.findtext('key'):v.findtext('value') for v in r.iter('customStringVariable')}
def D(k): 
    d=datetime.date.fromisoformat(P['date_'+k].findtext('date')); return f"{d.day} {d:%B %Y}"
used=[]
def B(k,date=None):
    p=P['s_'+k]; o=p.findall('storyOutcomes/storyOutcome'); assert len(o)==1 and o[0].get('result')=='PYRRHIC_VICTORY'
    w=ID[o[0].findtext('nextStoryPointId').strip()]; l=ID[p.findtext('nextStoryPointId').strip()]; used.append(k)
    s=lambda n:X(re.sub(r'^[^:]+: ','',P[n].findtext('title')))
    return battle(date or 'From '+D(k),p.findtext('scenario/name'),s(w),s(l))
def ops(n):
    p=P[n]; ch=[c.text for c in p.iter('choice')]; ou=p.findall('storyOutcomes/storyOutcome'); assert len(ch)==len(ou); return ch,ou
ch,ou=ops('c_name'); names=[next(t for t in o.iter('storyTrigger')) for o in ou]
nm=[[c.text for c in t if c.tag not in('key',)][-1] for t in names]
name=choice('27 April 3078',P['c_name'].findtext('title'),[(n,'The chosen name appears in the later scenes.' if i==0 else '') for i,n in enumerate(nm)])
A1=['towne1','towne2','quentin1','quentin2','dieron','epsilon']
def one(k): return B(k,D(k))
p1=[box('note','12 May 3072',P['p_intro'].findtext('title'),'Demi-Precentor Halvard Brandt gets the third Choir. You are Adept Ignaty Pepelyaev, his second in command.')]+[one(k) for k in('benj1','benj2','benj3')]+[box('gift','16 December 3072','You take command','Brandt dies on Benjamin, whatever the result of the battle. You are next in rank and become Demi-Precentor.')]+[one('benj4')]
p2=[choice('18 January 3073',P['b_voss'].findtext('title'),[('Send them the demolition charges.','A radio report of 3079 remembers it.'),('Send blankets and medicine.','The same report changes accordingly.')]),box('gift',D('birth'),P['n_birth'].findtext('title'),f"{vals['childName']} is born and joins the personnel list. His parents disagree about what he is meant for."),box('gift',D('recruits'),P['n_recruits'].findtext('title'),'Yun-qi Cuan, Eduardo Castillo and Ratna Thiagarajan join at the age of eighteen.'),box('note',D('divorce'),P['n_divorce'].findtext('title'),f"The Word calls {vals['motherName']} to Terra. She leaves the boy with you."),one('isesaki'),one('kimball'),box('note',D('dyev'),P['n_dyev'].findtext('title'),'The Twenty-eighth Division dies on Dyev. The families got out in July.')]
c1=[box('note','10 January 3077','January 3077','The division lends you the DropShip <i>Penitent Road</i>.')]+[B(k) for k in A1]
c2=[B(k) for k in('nh1','nh2','nh3')]+[box('gift','27 April 3078',P['n_ship'].findtext('title'),'The <i>Penitent Road</i> becomes yours, whatever the result of the battles: one Union (3055) and ten crew members.'),name]
c3=[choice('From '+D('militia'),P['c_militia'].findtext('title'),[('Keep them aboard as ship guards.','They stay with the ship. Two later scenes mention them.'),('Put them ashore with papers and a month of pay.','They leave. The same two scenes change accordingly.')])]+[B(k) for k in('molokai','gibson1','gibson2','halles')]
c4=[B(k) for k in('bounty','border')]+[choice('From '+D('andiron'),P['c_andiron'].findtext('title'),[('Let the people pass.','Berith and the last chapter remember it.'),('Close it, as ordered.','Berith and the last chapter remember it.')]),B('andiron','30 November 3080, after either decision'),B('bryant')]
E1={'stand':('Fight on',"You hold the canyon until the 49th is out. Damocles is dead. You follow Berith's ship into the deep Periphery.","The Revenants break through. Varga takes the survivors into the deep Periphery without the 49th."),
'ground':('Go to ground',"The shuttle flies twice. The unit lives on under clean papers, as a shipping agency on a small Republic world.","The shuttle flies once. The others are left on Devil's Rock and scatter."),
'renounce':('Lay down the Word',"You reach the Republic lines, testify on Terra and go to prison with an end date.","Most of you die on the way. Corrado saves the survivors, who testify from their beds and go to prison.")}
ch,ou=ops('c_rock'); cols=''
for t,o in zip(ch,ou):
    k=o.get('result'); a,w,l=E1[k]; wn,ln=T('w_'+k),T('l_'+k); used.append(k)
    st=lambda n:next(x.findtext('missionStatus') for x in P[n].iter('storyTrigger') if x.findtext('missionStatus'))
    assert st('w_'+k)=='SUCCESS' and st('l_'+k)=='PARTIAL'
    cols+=f'<div class="col" style="width:985px"><div class="card ch"><div class="hd"><small>Option</small><b>{X(t)}</b></div></div>'+AR+battle('31 October 3081',P['s_'+k].findtext('scenario/name'),f'<b>Ending: {wn}</b><br>{w}<br><i>Contract: success</i>',f'<b>Ending: {ln}</b><br>{l}<br><i>Contract: partial success</i>').replace('class="card"','class="card end"')+'</div>'
assert len(used)==26 and len(set(used))==26 and set('s_'+u for u in used)=={n for n in P if n.startswith('s_')},used
body='<div class=cols>'+col('Prologue: Benjamin','May 3072 to January 3073',p1+['<div class=go>Continues in the next column</div>'])+col('Prologue: The Quiet Years','January 3073 to December 3076',p2+['<div class=go>Continues with Act 1</div>'])+col('Act 1: The Bleeding Division','February 3077 to February 3078',c1+['<div class=go>Continues with Act 2</div>'])+col('Act 2: New Home','April 3078',c2+['<div class=go>Continues with Act 3</div>'])+col('Act 3: On the Run (1 of 2)','June 3078 to March 3079',c3+['<div class=go>Continues in the next column</div>'])+col("Act 3: On the Run (2 of 2)",'November 3079 to September 3081',c4+["<div class=go>Continues with Act 4</div>"])+'</div>'
body+=f'<div class="act" style="margin-top:34px"><b>Act 4: Devil\'s Rock. Final decision: {T("c_rock")}</b><span>{D("rock")}. All three options are always open.</span></div><div class=cols style="gap:43px;margin-top:22px">{cols}</div>'
open(OUT/'choir_of_ash.html','w',encoding='utf-8').write(page('Choir of Ash: decision tree','A battle never ends the story early. Victory and defeat each open their own scene, then both paths lead to the next battle. A playthrough has 24 battles.',LEG()+'<span><i style="background:#fbe7ad"></i>Your decision</span><span><i style="background:#d3e4f6"></i>Reward</span><span><i style="background:#e7d8f3"></i>Final battle with ending</span>',body))
