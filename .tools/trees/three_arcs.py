# story trees of canopus_restoration, smoke_jaguar and taurian_lancers
import datetime
from walk import walk
from common import *
P=None;ID=None;used=None;DT=None;START={'canopus_restoration':'3025-01-05','smoke_jaguar':'3050-03-01','taurian_lancers':'2578-04-15'}
def nx(p,tag='nextStoryPointId'):
    e=p.findall(tag); return col1(ID[e[-1].text.strip()]) if e else None
def col1(n): # a date gate leads to the scene behind it
    return ID[P[n].findtext('nextStoryPointId')] if n and n.startswith('wait_') else n
def out(p): return {o.get('result'):(col1(ID[o.findtext('nextStoryPointId').strip()]) if o.findtext('nextStoryPointId') else None) for o in p.findall('storyOutcomes/storyOutcome')}
def fd(d): d=datetime.date.fromisoformat(d); return f"{d.day} {d:%B %Y}"
def date(b):
    t=re.match(r'\s*\*([^*]+)\*',P[b].findtext('narrative')).group(1).rstrip('.'); pl=t.rsplit(', ',1)[0] if ', ' in t else P[b].findtext('title')
    return pl+', '+fd(DT[b])
# B: checks brief -> mission -> scenario, win/loss nodes, counter and merge
def B(k,w,l,nxt,counter=None,maxw=None,small=None,endw=None,endl=None):
    m=P['scenario_'+k]; assert nx(P['narr_brief_'+k])=='scenario_'+k and DT['narr_brief_'+k]==DT['scenario_'+k]
    W=endw or 'narr_win_'+k; L=endl or 'narr_loss_'+k
    assert out(m)=={'PYRRHIC_VICTORY':W} and nx(m)==L; used.append(k)
    if not endw:
        assert nx(P[L])==nxt
        if counter:
            c=P[nx(P[W])]; assert c.findtext('key')==counter and nx(c)==nxt
            o={x.get('result'):[y.text for y in x.find('storyTrigger')] for x in c.findall('storyOutcomes/storyOutcome')}
            assert all(int(a)+1==int([v for v in b if v and v.strip().isdigit()][-1]) for a,b in o.items()) and set(out(c).values())=={nxt} and len(o)==maxw
            w+=' <b style="white-space:nowrap">+1 win</b>'
        else: assert nx(P[W])==nxt
    h=battle(small or date('narr_brief_'+k),P['scenario_'+k].findtext('scenario/name'),w,l)
    return h
def arc(a):
    global P,ID,used,DT; r,P,ID=load(ROOT/a/'storyArc.xml'); used=[]; DT=dict(walk(a)); return r
def fin(): assert set(used)=={n[9:] for n in P if n.startswith('scenario_')} and len(used)==len(set(used)); 
def endc(t,cond,text): return box('end',cond,'Ending: '+t,text)
def save(a,h): open(OUT/f'{a}.html','w',encoding='utf-8').write(h)
END='<span><i style="background:#e7d8f3"></i>Ending</span>'
CT={'canopus_restoration':('A victory at the palace always opens the good ending. If the palace is lost, the number of won battles before it decides.','Palace won, or 6 to 9 of the other battles won','Palace lost and 0 to 5 of the other battles won'),'taurian_lancers':('Only the number of won battles decides. It does not matter which ones you win, and the last battle counts no more than the first.','6 to 10 battles won','0 to 5 battles won')}
def ten(a,title,sub,acts,texts,ends,inter={}):
    arc(a); ks=[k for _,_,l in acts for k in l]; o=[]; c=0; cols=''
    for i,(at,sp,l) in enumerate(acts):
        cards=[]
        for k in l:
            j=ks.index(k); n=ks[j+1] if j+1<len(ks) else None
            nxt='narr_brief_'+n if n else 'check_final_score'
            if n in inter: 
                it,txt=inter[n]; assert nx(P[it])==nxt; nxt=it
            if k in inter: cards.append(box('note',fd(DT[inter[k][0]]),'Scene: '+P[inter[k][0]].findtext('title'),inter[k][1]))
            if a[0]=='c' and not n:
                assert nx(P['narr_win_'+k])=='narr_end_alt' and nx(P['narr_loss_'+k])=='check_final_score'
                cards.append(B(k,*texts[k],nxt,endw='narr_win_'+k,endl='narr_loss_'+k))
            else: cards.append(B(k,*texts[k],nxt,'wins',j+1))
        cols+=col(at,sp,cards+[f'<div class=go>{"Continues in the next column" if i<len(acts)-1 else ("Continues below" if a[0]=="c" else "Continues with the count")}</div>'])
    f=P['check_final_score']; assert out(f)=={str(x):'narr_end_alt' for x in range(6,11)} and nx(f)=='narr_end_canon'; fin()
    w=470*len(acts)+44*(len(acts)-1); h=(w-44)//2
    body=f'<div class=cols>{cols}</div><div class="act" style="margin-top:34px"><b>{'The end' if a[0]=='c' else 'The count after the tenth battle'}</b><span>{CT[a][0]}</span></div><div class=cols style="margin-top:0">'
    for n,cond,t in(('narr_end_alt',CT[a][1],ends[0]),('narr_end_canon',CT[a][2],ends[1])):
        assert P[n].find('storyTrigger') is not None
        body+=f'<div class=col style="width:{h}px">{AR}{endc(P[n].findtext("title"),cond,t)}</div>'
    save(a,page(title+': decision tree','<span style="display:block;max-width:1490px">'+sub+'</span>',LEG()+('<span><i style="background:#fafafa"></i>Scene without a battle</span>' if inter else '')+END,body+'</div>'))
SUB='The arc has no dialogue decisions. The ten battles always come in this order. Victory and defeat each open their own scene, then both paths lead to the next battle.'
ten('canopus_restoration','The Unlisted Company',SUB+' Every victory in the first nine battles adds 1 to a hidden count. The game calendar follows the story: after each battle you advance to the date of the next one.',[('Part 1','January to April 3025',['weldry','smithon_depot','smithon_road','itrom']),('Part 2','May to July 3025',['artru','panzyr','tyrlon']),('Part 3','July to August 3025',['new_abilene','coromodir_line','coromodir_palace'])],{
'weldry':('The Marauders free the prisoners from the Icebox.','The Marauders get out with half the prisoners. The rest are shot.'),
'smithon_depot':('The depot is taken intact.','The garrison holds the depot. The Restoration takes the field a day later.'),
'smithon_road':('Smithon stays with the Restoration. Volunteers arrive.','The Marauders hold the field at a high price.'),
'itrom':('The supply base burns.','The Marauders take the base two weeks later. Most stores are gone.'),
'artru':('The courier Brandt is freed.','Brandt appears on a holovid. Canopus disowns him.'),
'panzyr':('The eastern half of the grain belt is saved.','The fields burn. Panzyr starves through the winter.'),
'tyrlon':('The Taurian heavies leave. Taurus recalls its contingent.','The Taurians hold the heights until Taurus recalls them.'),
'new_abilene':("Victoria's raid fails.",'The raiders reach the council chamber. Two councillors die.'),
'coromodir_line':('The Restoration is in the city by nightfall.','The outer line costs a day and a night.'),
'coromodir_palace':('The company holds the gate for Kamea.','Kamea goes through with only the Marauders.')},
('Victoria Espinosa is dead and Santiago surrenders. Kamea Arano rules the Aurigan Coalition. The company returns to Canopus in secret.','The Restoration breaks on Coromodir. Kamea goes into exile and Canopus disowns the company.'))
ten('taurian_lancers',"The Lancers' War",SUB+' Every victory adds 1 to a hidden count. The game calendar follows the story: after each battle you advance to the date of the next one.',[('Part 1','May 2578 to November 2580',['ridgebrook','keuterville','maia','lothair']),('Part 2','July 2581 to June 2583',['robsart','pierce','firgrove']),('Part 3','February 2585 to October 2595',['lost_valley','new_vandenberg','hyades'])],{
'ridgebrook':('Ridgebrook holds until September.','The pass is lost. Ridgebrook falls in September too.'),
'keuterville':('III Corps is driven off Keuterville.','Other regiments drive III Corps off.'),
'maia':('The convoy burns. The Diomedes leave with half their \'Mechs.','The convoy gets through. The 28th keeps the spaceport.'),
'lothair':('The ford holds. Lothair becomes a stalemate.','The ford is lost. The stalemate comes on worse ground.'),
'robsart':('The district holds for a week. Robsart falls after three months.','The district falls. Robsart falls after three months.'),
'pierce':('The 107th Light Cavalry leaves Pierce.','The Cavalry breaks out, with heavy losses.'),
'firgrove':('The commandos escape. Kincaid is dead.','Two commandos die. Kincaid is dead all the same.'),
'lost_valley':('III Corps breaks. The Hancock destroys the Red Hand.','The attack stalls. The Hancock destroys the Red Hand.'),
'new_vandenberg':('The flank holds until the nuclear strikes.','The flank gives way. The nuclear strikes follow.'),
'hyades':('The Star Guard falls back into the nebula.','The line breaks. The way to Taurus is open.')},
('First Lord Cameron agrees to an armistice. The Concordat survives as an independent rump behind the nebula. The Lancers keep their colours.','The Protector surrenders and takes her own life. The Concordat becomes a Territorial State. The Lancers hand in their colours.'),
{'new_vandenberg':('interlude_2588','Mitchell Calderon has died. His daughter Marantha takes the oath.'),'hyades':('interlude_2590','Four years of fighting among the asteroids.')})
# smoke jaguar
arc('smoke_jaguar')
c1=[B('richmond','The pass falls as bid.','A second Trinary has to finish the job. Richmond falls.','narr_brief_garstedt'),
B('garstedt','The regiment breaks. Garstedt surrenders.','The regiment fights on for weeks. Garstedt falls later.','narr_brief_wolcott'),
B('wolcott','The Trinary gets out intact. The Combine holds Wolcott.','Two OmniMechs are lost. The Combine holds Wolcott.','narr_radstadt')]
assert nx(P['narr_radstadt'])=='narr_brief_labrea' and nx(P['narr_tukayyid'])=='narr_brief_tuk_drop'
c2=[box('note','Radstadt, '+fd(DT['narr_radstadt']),'Scene: Radstadt','ilKhan Showers is dead. The invasion stops for a year.'),
B('labrea','Labrea falls in eight days.','Labrea takes longer, then falls.','narr_brief_luthien'),
B('luthien','The survivors of the 145th escape. Luthien is lost.','The 145th dies in the valley. Luthien is lost.','narr_tukayyid'),'<div class=go>These five do not change the path.<br>Continues with Tukayyid</div>']
c3=[B('tuk_drop','The 50th Division breaks.','The drop zone is taken late.','narr_brief_tuk_pass','tukayyidWins',1),
B('tuk_pass','A lane out of the pass is open.','The pass becomes a killing ground.','narr_brief_tuk_delta','tukayyidWins',2),
B('tuk_delta','saKhan Weaver is reached alive.','saKhan Weaver and her Command Star die.','check_tukayyid','tukayyidWins',3)]
ct=P['check_tukayyid']; assert out(ct)=={'3':'narr_tukayyid_won'} and nx(ct)=='narr_end_truce' and nx(P['narr_tukayyid_won'])=='narr_brief_vega'
fork=f'<div class="card"><div class="hd"><small>After the third battle, whatever its result</small><b>How many of the three were won?</b></div><div class="out"><div class="w"><span class="k">ALL THREE</span>No truce. Continues in the next column.</div><div class="l"><span class="k">TWO OR FEWER</span>The arc ends here:</div></div></div>'
c3+=[fork,endc(P['narr_end_truce'].findtext('title'),'Two or fewer victories on Tukayyid','Fifteen years of truce. The Jaguars go home to their occupation zone.')]
c4=[B('vega','Vega falls in a month.','Vega falls after two months.','narr_brief_dieron'),B('dieron','The capital surrenders.','Dieron falls in the spring. Terra is ready.','narr_brief_terra'),
B('terra',f'<b>Ending: {X(P["narr_end_terra_won"].findtext("title"))}</b><br>Focht surrenders to Khan Osis. The Grand Council meets on Terra.',f'<b>Ending: {X(P["narr_end_terra_lost"].findtext("title"))}</b><br>The assault fails. The Jaguars withdraw to Dieron.',None,endw='narr_end_terra_won',endl='narr_end_terra_lost').replace('class="card"','class="card end"'),
]
fin()
save('smoke_jaguar',page("The Jaguar's Bid: decision tree",'The arc has no dialogue decisions. Victory and defeat each open their own scene. Tukayyid is the only fork: 8 battles if you lose there, 11 if you win all three. The game calendar follows the story: after each battle you advance to the date of the next one.',LEG()+'<span><i style="background:#fafafa"></i>Scene without a battle</span>'+END,'<div class=cols>'+col('REVIVAL (1 of 2)','March to October 3050',c1+['<div class=go>Continues in the next column</div>'])+col('REVIVAL (2 of 2)','October 3050 to January 3052',c2)+col('Tukayyid','May 3052. All three have to be won.',c3)+col('The Road to Terra','July 3052 to June 3053. Vega and Dieron do not change the ending.',c4)+'</div>'))
