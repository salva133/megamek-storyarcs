# story tree of young_wolves
from common import *
r,_,ID=load(ROOT/'young_wolves'/'storyArc.xml'); PL=list(r.find('storyPoints')); I={p.findtext('id').strip():p for p in PL}
P={}
for p in PL: P.setdefault(p.get('name'),[]).append(p)
one=lambda n:P[n.split('#')[0]][int(n.split('#')[1]) if '#' in n else 0]
def nx(p):
    e=[c for c in p if c.tag.lower()=='nextstorypointid']; return I[e[-1].text.strip()].get('name') if e else None
def oc(p): return {o.get('result'):(I[o.findtext('nextStoryPointId').strip()].get('name') if o.findtext('nextStoryPointId') else None) for o in p.findall('storyOutcomes/storyOutcome')}
import collections
G={n:set() for n in P}
for p in PL:
    for c in p.iter():
        t=(c.text or '').strip()
        if t in I and c.tag not in('id','missionStoryPointId'): G[p.get('name')].add(I[t].get('name'))
    # a finished mission continues at the mission point
    for t in p.iter('storyTrigger'):
        if 'CompleteMission' in t.get('type'): G[p.get('name')].add(I[t.findtext('missionStoryPointId').strip()].get('name')+'>')
def reach(a,stop=()):
    s=set(); q=[a]
    while q:
        n=q.pop()
        if n in s or n in stop: continue
        s.add(n)
        for m in G.get(n.rstrip('>'),()):
            q.append(m)
    return s
used=[]
DATES={'scenario_colmar_cutting_teeth': '24 September 3057', 'scenario_baker3_diversion': '23 October 3057', 'scenario_baker3_hide_seek_success': '23 October 3057', 'scenario_devin_into_storm': '5 November 3057', 'scenario_denizli_full': '13 November 3057', 'scenario_twycross_blood_sand': '9 December 3057', 'scenario_trial_refusal_glacier': '3 January 3058', 'scenario_morges_save_phelan': '14 February 3058', 'scenario_morges_destroy_convoy': '17 February 3058', 'scenario_bloodname1': '26 February to 1 March 3058', 'scenario_wotan_initial': '25 January 3058', 'scenario_wotan_final': '25 January 3058', 'scenario_trial_refusal': '29 January 3058'}
def C(n,small,title,ops,note=''):
    used.append(n); k=len(list(one(n).iter('choice'))); want=sum(o[2] if len(o)>2 else 1 for o in ops); assert k==want,(n,k,want)
    h=choice(small,title,[(o[0],o[1]) for o in ops]); return h.replace('</div></div>','</div></div>',1) if not note else h[:-6]+f'<div class="op" style="background:#fdf6e0">{note}</div></div>'
def BT(n,small,w,l,wn=None,ln=None,title=None):
    used.append(n); p=one(n); o=oc(p)
    if wn or ln:
        go=lambda res: o.get(res) if res else nx(p)
        assert (go('PYRRHIC_VICTORY') if 'PYRRHIC_VICTORY' in o else go(None))==wn,(n,go('PYRRHIC_VICTORY')); assert go(None)==ln,(n,go(None))
    small=DATES[n]+', '+small
    return battle(small,title or p.findtext('scenario/name'),w,l)
def over(n,small,text): assert 'GameOver' in one(n).find('storyTrigger').get('type'); return box('over',small,'Game over',text)
GO='<b style="color:#8c1d18">GAME OVER.</b> '
note=lambda s,t,x:box('note',s,t,x)
f=oc(one('check_trial_location'))
assert set(f.values())=={'scenario_trial_refusal_glacier','scenario_trial_refusal_swamp','scenario_trial_refusal_moon'}
# column 1
c1=[C('choice_natasha_greet','Colmar',"A Khan's Greeting",[('No, My Khan. I consider it a great honor.',''),('I will do my duty.',''),('Your khanship is a farce.','<b>Remembered.</b> Opens a question on Butler that can take away a later choice.')]),
BT('scenario_colmar_cutting_teeth','Colmar','The campaign goes on.','The same scene follows.','narr_colmar_debrief1','narr_colmar_debrief1'),
C('choice_natasha_heritage','Colmar','Why do you have no bloodname?',[('Five lost trials, a wound, or no need for honors','Only the reply changes.',3)]),
C('choice_natasha_heritage#1','Colmar','To which bloodname house do you belong?',[('Ward, Radick, Carns or Vickers','<b>Remembered.</b> This is the name you can win at the end.',4)]),
C('choice_mathius_disgrace','Sudeten, only if Mathius is active','A Disgrace?',[('Defend Natasha (two answers)','Mathius is angry.',2),('I could not agree more.','Mathius is pleased.')],'The answer is stored, but nothing reads it later.')]
used+=['choice_tayyiba_tukayyid','choice_tayyiba_thirteenth','choice_tayyiba_family']
assert nx(one('scenario_baker3_diversion'))=='scenario_baker3_hide_seek_failure' and oc(one('scenario_baker3_diversion'))=={'PYRRHIC_VICTORY':'scenario_baker3_hide_seek_success'}
used+=['scenario_baker3_hide_seek_failure']
c2=[C('choice_tayyiba_warden',"Baker 3, only if Tayyiba is active","Tayyiba's Concern",[('Warden, undecided or Crusader','Three more questions follow: your unit on Tukayyid, Natasha (only for the 13th Wolf Guards) and a family.',3)],'Only the replies change. Your politics are stored, but nothing reads them later.'),
BT('scenario_baker3_diversion','Baker 3','The feint works. The next battle meets a token garrison.','The feint fails. The next battle meets a full Nova.'),
BT('scenario_baker3_hide_seek_success','Baker 3, one of the two versions','Natasha is pleased.','Natasha expected better.','narr_baker3_debrief_success','narr_baker3_debrief_failure'),
C('choice_trothkin_div_ella','5 days after Baker 3, only if Felipe and Ella are active','Trothkin Divided',[('No. The trial is denied.','<b>Remembered.</b> Three warriors leave after Butler.'),('Yes, to the death if need be.','A die picks the winner. A second die decides if the loser is knocked out or dies. Nobody leaves after Butler.'),('Yes, but unaugmented.','A die picks the winner. The loser has 1 wound. <b>Remembered:</b> one warrior leaves after Butler.')])]
assert oc(one('check_fight_warden'))=={'disallow':'choice_butler_mutiny','fists':'choice_butler_ella_desert'} and oc(one('check_fight_crusader'))=={'disallow':'choice_butler_parting_group','fists':'choice_butler_parting_solo'}
c3=[BT('scenario_devin_into_storm','Devin','Natasha praises you.','A DropShip of the Third Battle Cluster is lost.','narr_devin_debrief_success','narr_devin_debrief_failure'),
C('choice_tobias_batchall','Denizli','Batchall: your greeting',[('The proper form, or an insult','Only the reply changes.',2)]),
C('choice_tobias_honor','Denizli','Batchall: your first bid',[('The full trinary, or a binary','Tobias offers nine duels instead. Your final bid is still open.',2)]),
C('choice_tobias_alternate_all','Denizli','Batchall: your final bid',[('The full trinary','One battle with a clear advantage.'),('A binary','One battle with equal forces.'),('Nine warriors','Nine single duels, Trial 1 to Trial 9.')],'The closing words, polite or rude, change nothing.')]
used+=['choice_tobias_insult','choice_tobias_alternate_equal','choice_tobias_end_batchall','scenario_denizli_equal']+[f'scenario_denizli_single{i}' for i in range(1,10)]
for a,b in(('choice_tobias_alternate_all','choice_tobias_honor'),('choice_tobias_alternate_equal','choice_tobias_insult')): assert set(oc(one(a)).values())=={'choice_tobias_end_batchall'}
assert oc(one('check_tobias_final_bid'))=={'all':'scenario_denizli_full','equal':'scenario_denizli_equal'}
assert set(oc(one('duelcheck')))>={'5','9'} and '4' not in oc(one('duelcheck'))
for k in('full','equal','single'): assert nx(one(f'narr_denizli_debrief_{k}_succ'))=='choice_tobias_bondsman' and nx(one(f'narr_denizli_debrief_{k}_fail'))=='narr_denizli_liftoff'
c4=[BT('scenario_denizli_full','Denizli, as bid','Tobias asks to join you. With nine duels you need five wins.','Tobias does not ask. You fly on.','narr_denizli_debrief_full_succ','narr_denizli_debrief_full_fail','Trial of Possession'),
C('choice_tobias_bondsman','Denizli, only after a victory',"Tobias asks to join",[('As a warrior, or as a bondsman','Tobias joins the unit.',2),('Stay here.','He stays behind.')]),
BT('scenario_twycross_blood_sand','Twycross','The withdrawal goes on.','The same scene follows.','choice_natasha_twycross','choice_natasha_twycross'),
C('choice_natasha_twycross','Twycross','Natasha stays behind',[('Four answers','Only the reply changes. Natasha dies in every case.',4)]),
C('choice_vlad_black_widow_dead','Butler',"Vlad's Question",[('A warrior, or an arrogant fool','Only the reply changes.',2)])]
c5=[C('choice_ulric_natasha_view','Butler, only if you called the khanship a farce',"Ulric: how did Natasha die?",[("A warrior's death.",'You may choose between Wotan and Morges.'),('She failed.','<b>No choice.</b> Ulric takes you to Wotan.')]),
C('choice_ulric_final_battle','Butler','An Important Decision',[('Fight by your side on Wotan.','<b>Continues with the Wotan path.</b>'),('Join Khan Ward.','<b>Continues with the Morges path.</b>')]),
box('over','At any time','Game over','Your own character is killed or missing in action.')]
assert oc(one('check_ulric_intro'))=={'farce':'choice_ulric_natasha_view'} and nx(one('check_ulric_intro'))=='choice_ulric_final_battle' and nx(one('narr_ulric_natasha_failure'))=='check_tayyiba_active2'
# Morges
used+=['choice_mathius_trial','scenario_trial_refusal_swamp','scenario_trial_refusal_moon','scenario_trial_refusal_plains','choice_butler_ella_desert']
for k in('swamp','moon','plains'): assert oc(one('scenario_trial_refusal_'+k))=={'PYRRHIC_VICTORY':'check_mathius_active3'} and nx(one('scenario_trial_refusal_'+k))=='narr_trial_game_over'
m1=[note('Butler','Is Mathius active?','If not, there is no trial and nobody leaves. You fly straight to Morges.'),
C('choice_trial_location','Butler, Mathius demands a Trial of Refusal','Where do you meet him?',[('Glacier, swamp, moon or plains','Each place has its own battle. Your answer to his demand changes nothing.',4)]),
BT('scenario_trial_refusal_glacier','Butler, one of the four versions','If Mathius survived, you decide his fate.',GO+'Mathius kills you.','check_mathius_active3','narr_trial_game_over')]
m2=[C('choice_mathius_death_mercy','Butler, only if Mathius survived','Mercy or Death?',[('Death','Mathius dies.'),('Mercy','Mathius kills himself.'),('Exile','Mathius leaves the unit.')]),
C('choice_butler_mutiny','Butler, only if Ella is active','Who leaves?',[('The fight was denied','Ella and two others take their \'Mechs and leave.',2),('The fight was unaugmented','Ella leaves with her \'Mech.',0),('Otherwise','Nobody leaves.',0)],'Your two answers change nothing.')]
m3=[BT('scenario_morges_save_phelan','Morges','Phelan thanks you. One of three answers follows, without effect.',GO+'Khan Phelan Ward falls.','choice_phelan_rescue','narr_phelan_killed'),
BT('scenario_morges_destroy_convoy','Morges','The Falcons run dry.','The Falcons fight on for a while.','narr_morges_convoy_debrief_success','narr_morges_convoy_debrief_failure'),
C('choice_phelan_broken_hope','Morges','Broken Hope',[('Three answers','Only the reply changes. The war is won in every case.',3)])]
used+=['choice_phelan_rescue']
m4=[C('choice_phelan_bloodname','Morges','Earn a Bloodname?',[('Yes','Four duels follow, one a day.'),('No','No trial. Continues with the final Kurultai.')]),
C('choice_tayyiba_final','2 days later, only if Tayyiba is active',"Tayyiba's Question",[('Two answers','Only the reply changes.',2)]),
BT('scenario_bloodname1','Morges, rounds 2 to 5','All four won: you earn the bloodname and become Star Colonel.','One lost: no bloodname. The trial is over.',None,None,'Trial of Bloodright')]
for i in(1,2,3,4):
    p=one(f'scenario_bloodname{i}'); used.append(f'scenario_bloodname{i}') if i>1 else 0
    assert nx(p)=='narr_phelan_bloodname_fail' and (oc(p)['PYRRHIC_VICTORY']==(f'wait_morges_trial_bloodname{i+1}' if i<4 else 'narr_phelan_bloodname_success')),(i,nx(p),oc(p))
m5=[box('end','Morges, after either result','Ending: Final Kurultai','Khan Phelan speaks to the Clan. The Wolves will defend the Inner Sphere. The words are the same with or without a bloodname.')]
assert nx(one('narr_phelan_kurultai7'))=='narr_game_end' and nx(one('narr_wotan_khan_nomination3'))=='narr_game_end'
# Wotan
used+=['choice_butler_parting_solo','choice_vlad_leader2']
w1=[C('choice_tayyiba_farewell','Before the jump, only if Tayyiba is active',"Tayyiba's Farewell",[('A blessing, or an insult','Tayyiba leaves in either case.',2)]),
C('choice_butler_parting_group','Before the jump, only if Felipe is active','Who leaves?',[('The fight was denied','Felipe and two others take their \'Mechs and leave.',2),('The fight was unaugmented','Felipe leaves with his \'Mech.',0),('Otherwise','Nobody leaves.',0)],'Your two answers change nothing.')]
w2=[C('choice_vlad_leader1','Wotan','Vlad Takes Charge',[('Object, or follow him','Only the replies change. If you object, he asks again.',2)]),
BT('scenario_wotan_initial','Wotan','Ulric reaches the Circle of Equals. It is a trap and he dies.',GO+'Khan Ulric falls.','narr_vlad_post_battle','narr_ulric_killed'),
BT('scenario_wotan_final','Wotan','The Falcons offer you surrender. Both answers end with a blackout.','Your \'Mech is shot down.','choice_wotan_ambush_success','narr_wotan_ambush_failure')]
used+=['choice_wotan_ambush_success','choice_vlad_wake_up','choice_vlad_medbay_alive','choice_vlad_medbay_review3','choice_crichell_khan_meeting1']
assert nx(one('narr_wotan_black_out'))==nx(one('narr_wotan_ambush_failure'))=='choice_vlad_wake_up'
w3=[note('Medbay','You awaken','You have 3 wounds and <b>all your \'Mechs are gone</b>. Four short dialogues with Vlad and the Khans follow, without effect.'),
C('choice_vlad_meeting_khans4','Meeting with the Khans','Who fights Chistu?',[('You, or Vlad','You fight in either case.',2)]),
C('choice_trial_mek','Before the trial','Which \'Mech?',[('Warhawk, Timber Wolf or Stormcrow','Each as Prime, A, B, C or D. You get this one.',15)])]
w4=[BT('scenario_trial_refusal','Wotan','You win against saKhan Chistu.',GO+'Chistu kills you.','choice_vandervahn_end','narr_trial_chistu_death'),
C('choice_vandervahn_end','After the victory',"Vandervahn's Fate",[('Kill him, or make him a bondsman','Only the scene changes.',2)])]
used+=['choice_vlad_victory','choice_crichell_kurultai']
w5=[box('end','Wotan','Ending: You Lead, but to Where?','Clan Wolf is restored. You earn the bloodname without a fight. Vladimir Ward becomes Khan and you become saKhan. The answers after the victory and before the Kurultai change nothing.')]
allc=collections.Counter(p.get('name') for p in PL if p.get('type').endswith(('ChoiceStoryPoint','ScenarioStoryPoint'))); u=collections.Counter(x.split('#')[0] for x in used)
assert allc==u,(allc-u,u-allc)
go=lambda t:f'<div class=go>{t}</div>'; N=go('Continues in the next column')
row=lambda *c:'<div class=cols>'+''.join(c)+'</div>'
bar=lambda t,s:f'<div class="act" style="margin:36px 0 0"><b>{X(t)}</b><span>{X(s)}</span></div>'
def pc(cards,last=False,first=False): return '<div class="col">'+''.join((AR if i or first else '<div class=ar></div>')+c for i,c in enumerate(cards))+('' if last else N)+'</div>'
body=row(col('Colmar and Sudeten','The campaign begins',c1+[N]),col('Baker 3','',c2+[N]),col('Devin and Denizli','',c3+[N]),col('Denizli to Butler','',c4+[N]),col('Butler','The fork',c5[:2])[:-6]+'<div style="height:30px"></div>'+c5[2]+'</div>')
body+=bar('Morges path','You join Khan Phelan Ward and the Wardens')+row(pc(m1,0,1),pc(m2),pc(m3),pc(m4),pc(m5,1))
body+=bar('Wotan path','You follow Ulric Kerensky')+row(pc(w1,0,1),pc(w2),pc(w3),pc(w4),pc(w5,1))
open(OUT/'young_wolves.html','w',encoding='utf-8').write(page('Young Wolves: decision tree','Many answers only change the next reply. The cards say so. Three things change the path: your first words to Natasha, your answer to the quarrel after Baker 3 and the choice between Wotan and Morges. The dates of the battles follow from the travel times. A lost battle ends the story only where the card says GAME OVER.',LEG()+'<span><i style="background:#fbe7ad"></i>Your decision, or its later effect</span><span><i style="background:#fafafa"></i>Scene or check</span><span><i style="background:#f3c4bd"></i>Game over</span>'+'<span><i style="background:#e7d8f3"></i>Ending</span>',body))
