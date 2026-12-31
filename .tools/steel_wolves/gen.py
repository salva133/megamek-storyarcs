# gen.py <outdir> : writes storyArc.xml of "The Road to Belgorod". <outdir> must hold initCampaign.cpnx.gz.
# With MEKHQ set to a MekHQ folder it also reports missing pictures and maps
import sys,uuid,re,os,gzip,itertools
from xml.sax.saxutils import escape as X
import xml.dom.minidom as M
from html import unescape
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import texts as D
OUT=sys.argv[1]; REL=os.path.join(os.environ['MEKHQ'],'data','') if os.environ.get('MEKHQ') else None
NS=uuid.UUID('5b0c3f0e-3134-4045-8a5b-c401f0a50000'); U=lambda n:str(uuid.uuid5(NS,n))
SP='mekhq.campaign.storyArc.storypoint.'; TR='mekhq.campaign.storyArc.storytrigger.'
PNG={'mekbay','guardduty'}
camp=gzip.open(OUT+'/initCampaign.cpnx.gz','rt',encoding='utf-8').read()
ANA=re.search(r'<person id="([^"]+)"[^>]*>(?:(?!</person>).)*?<givenName>Anastasia<',camp,re.S)[1]
pts=[]; ids=set(); gates=[]; SC=[]
def pt(name,cls,body,next=None,trig='',outc=''):
    assert name not in ids,name; ids.add(name)
    n=f'<nextStoryPointId>{U(next)}</nextStoryPointId>' if next else ''
    pts.append((name,next,f'<storyPoint name="{name}" type="{SP}{cls}">\n<id>{U(name)}</id>\n{body}\n{n}{trig}{outc}\n</storyPoint>'))
def setv(k,v): return f'<storyTrigger type="{TR}ChangeStringVariableStoryTrigger"><key>{k}</key><value>{X(v)}</value></storyTrigger>'
def outs(d): return '<storyOutcomes>'+''.join(f'<storyOutcome result="{r}">'+(f'<nextStoryPointId>{U(n)}</nextStoryPointId>' if n else '')+t+'</storyOutcome>' for r,(n,t) in d.items())+'</storyOutcomes>'
used=set()
def dlg(k):
    t=D.T[k]; used.add(k); f=f"splash-{t['img']}.{'png' if t['img'] in PNG else 'jpg'}"
    assert not REL or os.path.exists(REL+'images/storysplash/'+f),f
    return X(t['title']),X(t['body']),f'<storySplash><category></category><filename>{f}</filename></storySplash>'
def narr(k,next,trig=''):
    a,b,s=dlg(k); pt(k,'NarrativeStoryPoint',f"<title>{a}</title><narrative>{b}</narrative>{s}",next,trig)
def choice(k,opts,nxt): # opts (id,text), nxt {id:(next,trig)}
    a,b,s=dlg(k); pt(k,'ChoiceStoryPoint',f"<title>{a}</title><question>{b}</question>"+''.join(f'<choice id="{i}">{X(x)}</choice>' for i,x in opts)+s,nxt[opts[0][0]][0],outc=outs(nxt))
def when(d):
    y,m,dd=d.split('-'); return f"{int(dd)} {['January','February','March','April','May','June','July','August','September','October','November','December'][int(m)-1]} {y}"
def gate(g,date,title,next):
    # the date point opens the scene on its day; the weekly wait only shows the objective and catches a late start
    go=(next,setv('at_'+g,'done'))
    pt('enter_'+g,'CheckStringVariableStoryPoint',f'<key>gate_{g}</key>','wait_'+g,setv('at_'+g,'yes'),outs({'open':go}))
    pt('wait_'+g,'WaitStoryPoint',f'<title>{X(title)}: advance to {when(date)}</title><days>7</days>','poll_'+g)
    pt('poll_'+g,'CheckStringVariableStoryPoint',f'<key>at_{g}</key>',None,outc=outs({'yes':('late_'+g,''),'done':(None,'')}))
    pt('late_'+g,'CheckStringVariableStoryPoint',f'<key>gate_{g}</key>','wait_'+g,outc=outs({'open':go}))
    pt('hit_'+g,'CheckStringVariableStoryPoint',f'<key>at_{g}</key>',None,outc=outs({'yes':go}))
    gates.append((g,date))
def eff(tag,typ,n): return f'<{tag}Effects><{tag}Effect><effectType>{typ}</effectType><effectScaling>Fixed</effectScaling><howMuch>{n}</howMuch></{tag}Effect></{tag}Effects>'
def obj(crit,force,desc,pct,w,edge='NONE',limit=0,wf=None):
    wf=w if wf is None else wf
    return f'''<scenarioObjective><associatedForceNames>{''.join(f'<associatedForceName>{X(f)}</associatedForceName>' for f in force)}</associatedForceNames>{eff('success','ScenarioVictory',w) if w else ''}{eff('failure','ScenarioDefeat',wf) if wf else ''}<additionalDetails/><description>{X(desc)}</description><destinationEdge>{edge}</destinationEdge><objectiveCriterion>{crit}</objectiveCriterion><percentage>{pct}</percentage><timeLimit>{limit}</timeLimit><timeLimitAtMost>{'false' if limit else 'true'}</timeLimitAtMost><timeLimitType>{'Fixed' if limit else 'None'}</timeLimitType></scenarioObjective>'''
def ace(ch,mo,name,g,p):
    return f'<entity chassis="{ch}" model="{mo}" type="Biped" commander="false" offboard="false" hidden="false" deployment="0" deploymentZone="-1" neverDeployed="true" externalId="{U("ace_"+name)}"><pilot size="1" name="{name}" nick="" gender="{"FEMALE" if name.split()[0] in ("Tara","Moira") else "MALE"}" gunnery="{g}" piloting="{p}" hits="0" ejected="false"/></entity>'
CAMPBELL=ace('Hatchetman','HCT-7S','Tara Campbell',3,3); CROW=ace('Blade','BLD-7R','Ezekiel Crow',2,3); GRIFFIN=ace('Koshi (Standard)','','Michael Griffin',3,4)
BISHOP=ace('Pack Hunter','','Tara Bishop',3,3); FARRELL=ace('Jupiter','','Jack Farrell',3,4)
# fixed hovercraft: the random generator also draws slow units, which cannot arrive on turn 3
def hover(ch,mo,name): return ace(ch,mo,name,3,4).replace('type="Biped"','type="Hover"')
HOVERS=hover('Regulator II Hovertank','','Moira Teague')+hover('Drillson Heavy Hover Tank','(Streak)','Dale Ostrow')+hover('Pegasus Scout Hover Tank','(3058 Upgrade)','Pim Castellan')
def bot(name,fac,mult,skill,camo,pos,conv=15,ba=0,rnd=0,q=4,fw=True,aggr=5,lance=1,aces=''):
    c,f=camo.rsplit('/',1)
    return f'''<botForce><name>{X(name)}</name><team>2</team><startingPos>{pos}</startingPos><deployRound>{rnd}</deployRound><camouflage><category>{X(c)}/</category><filename>{X(f)}</filename></camouflage>{f'<entities>{aces}</entities>' if aces else ''}<behaviorSettings><name>{X(name)}</name><forcedWithdrawal>{str(fw).lower()}</forcedWithdrawal><autoFlee>false</autoFlee><selfPreservationIndex>5</selfPreservationIndex><fallShameIndex>5</fallShameIndex><hyperAggressionIndex>{aggr}</hyperAggressionIndex><destinationEdge>5</destinationEdge><retreatEdge>5</retreatEdge><herdMentalityIndex>5</herdMentalityIndex><braveryIndex>5</braveryIndex></behaviorSettings>{'' if mult is None else f'''<botForceRandomizer><factionCode>{fac}</factionCode><quality>{q}</quality><skill>{skill}</skill><unitType>0</unitType><lanceSize>{lance}</lanceSize><forceMultiplier>{mult:.2f}</forceMultiplier><balancingMethod>BV</balancingMethod><percentConventional>{conv}</percentConventional><baChance>{ba}</baChance></botForceRandomizer>'''}</botForce>'''
END='\n\nThe story goes on whatever the result.'
def battle(k,name,desc,size,mapn,pos,bots,objs,win,loss,env,days=0,wt='',lt='',last=False):
    light,weather,wind,fog,atm,temp,grav=env; SC.append((k,name,mapn))
    desc+='\n\nThis is the last battle of the story.' if last else END
    pt(k,'ScenarioStoryPoint',f'''<missionStoryPointId>{U('mission_main')}</missionStoryPointId><days>{days}</days><scenario type="mekhq.campaign.mission.scenarios.Scenario"><name>{X(name)}</name><desc>{X(desc)}</desc><status>CURRENT</status><startingPos>{pos}</startingPos><usingFixedMap>false</usingFixedMap><boardType>0</boardType><mapSize>{size}</mapSize><map>{mapn}</map><light>{light}</light><weather>{weather}</weather><wind>{wind}</wind><fog>{fog}</fog><temperature>{temp}</temperature><atmosphere>{atm}</atmosphere><gravity>{grav}</gravity><blowingSand>false</blowingSand>{''.join(objs)}{''.join(bots)}</scenario>''',loss,lt,outs({'PYRRHIC_VICTORY':(win,wt)}))
ROUT=lambda *n,p=50:obj('ForceWithdraw',n,f'Destroy, cripple or drive off {p}% of the following force(s):',p,2)
KEEP=lambda p=50:obj('Preserve',['Player'],f'Keep at least {p}% of your own units from being destroyed',p,1)
# a break-through is won by leaving over the edge or by breaking the enemy, so that Auto Resolve can win it too
BREAK=lambda e,*n,keep=33:obj('ReachMapEdge',['Player'],f'Get at least 50% of your own units off the {e.lower()} map edge',50,2,e,wf=0)+obj('ForceWithdraw',n,'Or destroy, cripple or drive off 50% of the following force(s):',50,2,wf=0)+obj('Preserve',['Player'],f'Keep at least {keep}% of your own units from being destroyed',keep,0,wf=2)
NW=lambda light=0,weather=0,wind=0,fog=0,temp=11:(light,weather,wind,fog,2,temp,1.01) # Northwind: thin air
TE=lambda light=0,weather=0,wind=0,fog=0,temp=4:(light,weather,wind,fog,3,temp,1.0)
HL='Republic of the Sphere/Highlanders.jpg'; HA='Mercs/Northwind Highlanders/Northwind Highlanders (Arctic).png'; HT='Mercs/Northwind Highlanders/Northwind Highlanders.png'
SCAT='Dark Age Splinter Groups/Spirit Cats.jpg'; FA='Mercs/Black Outlaws.jpg'
def fork(k,var,d,default): # routes by a story variable
    pt(k,'CheckStringVariableStoryPoint',f'<key>{var}</key>',d[default],outc=outs({v:(n,'') for v,n in d.items()}))
def person(status): return f'<storyTrigger type="{TR}ChangePersonStoryTrigger"><personId>{ANA}</personId><status>{status}</status><healHits>5</healHits></storyTrigger>'
def addunit(n): return f'<storyTrigger type="{TR}AddUnitStoryTrigger"><entityName>{n}</entityName></storyTrigger>'

# the heroine cannot be lost
LOST='MIA POW LEFT RETIRED RESIGNED DESERTED DEFECTED MISSING KIA HOMICIDE WOUNDS DISEASE CONTAGIOUS_DISEASE ACCIDENTAL NATURAL_CAUSES MEDICAL_COMPLICATIONS UNDETERMINED ENEMY_BONDSMAN IMPRISONED'.split()
pt('watch_ana','PersonStatusStoryPoint',f'<personId>{ANA}</personId>'+''.join(f'<statusCondition>{s}</statusCondition>' for s in LOST),'n_rescue',person('ACTIVE'))
narr('n_rescue',None)

narr('intro','rules'); narr('rules','enter_liddis')
def scene(g,date,title,name,desc,size,mapn,pos,bots,objs,env,nxt):
    gate(g,date,title,'b_'+g); narr('b_'+g,'s_'+g)
    battle('s_'+g,name,desc,size,mapn,pos,bots,objs,'w_'+g,'l_'+g,env)
    narr('w_'+g,nxt); narr('l_'+g,nxt)
# Act 1
scene('liddis','3133-06-08','The landing on Northwind','Northwind: Liddisdale','Clear the village and silence the missile battery.','32,32','Town-farming',6,
 [bot('Highlander Garrison','ROS',0.55,'REGULAR',HL,2,conv=60,q=3)],[ROUT('Highlander Garrison'),KEEP()],NW(weather=1),'enter_pass')
scene('pass','3133-06-11','The road into the mountains','Northwind: Red Ledge Pass','Force the pass. Leave the map over the northern edge. Destroying or driving off half of the enemy wins the battle as well.','28,46','Mountain-medium',6,
 [bot('Griffin\'s Highlanders','ROS',0.45,'VETERAN',HL,10,conv=45,ba=15,q=3,aces=GRIFFIN)],[BREAK('NORTH','Griffin\'s Highlanders',keep=50)],NW(light=1,weather=2,wind=1,temp=8),'c_truce')
choice('c_truce',D.CH_TRUCE,{'refuse':('enter_storm',''),'accept':('enter_clear','')})
gate('storm','3133-06-12','The attack on Tara','b_tara_storm'); gate('clear','3133-06-13','The ceasefire','b_tara_clear')
def tara(v,mult,res,env,d):
    narr('b_tara_'+v,'s_tara_'+v)
    battle('s_tara_'+v,'Northwind: The Plains of Tara',d,'36,36','Hills-pastoral',8,
     [bot('Northwind Highlanders','ROS',mult,'VETERAN',HL,4,conv=35,ba=10,aces=CAMPBELL+CROW),bot('Highlander Reserve','ROS',res,'VETERAN',HL,2,conv=40,rnd=6)],
     [ROUT('Northwind Highlanders','Highlander Reserve'),KEEP()],'w_tara','l_tara_'+v,env)
    narr('l_tara_'+v,'enter_ruchbah')
tara('storm',0.35,0.08,NW(light=1,weather=14,wind=2,temp=9),'Break the Highlander line in front of the capital. A thunderstorm hangs over the plain. A small reserve arrives from the north on turn 6.')
tara('clear',0.42,0.15,NW(temp=14),'Break the Highlander line in front of the capital. The ground is dry, but the Highlanders had time to gather. Their reserve arrives from the north on turn 6.')
narr('w_tara','enter_ruchbah')
# Act 2
scene('ruchbah','3133-06-30','A stop on Ruchbah','Ruchbah: The Depot','Drive the Spirit Cats from the depot.','32,34','Savannah',6,
 [bot('Spirit Cats','CNC',0.56,'VETERAN',SCAT,2,conv=0,ba=25)],[ROUT('Spirit Cats'),KEEP()],(0,0,0,0,3,25,1.1),'enter_bannson')
gate('bannson','3133-11-14','Hiding under the sea','b_bannson'); narr('b_bannson','c_bannson')
D.T['c_bannson']=dict(title='Fort Barrett: The Offer',img='guardduty',body='The data chip lies between the glasses. The envoy studies the football results above the bar and gives you time.')
choice('c_bannson',D.CH_BANN,{k:('n_bann_'+k,setv('bann',k)+setv('bannShips',D.V['bannShips'][k])) for k in('refuse','accept')})
narr('n_bann_refuse','enter_darwin'); narr('n_bann_accept','enter_darwin',addunit('Mad Cat III')+addunit('JES II Strategic Missile Carrier'))
gate('darwin','3134-01-16','The leak on the platform','n_darwin')
narr('n_darwin','enter_dropport',f'<storyTrigger type="{TR}AddPersonStoryTrigger">{open(HERE+"/murchison.xml",encoding="utf-8").read().strip()}</storyTrigger>')
# Act 3
scene('dropport','3134-02-17','Back to the capital','Northwind: Tara DropPort','Take the DropPort before sunrise.','32,32','Town-concrete',6,
 [bot('Port Guard','ROS',0.55,'REGULAR',HA,2,conv=30,ba=25,q=3)],[ROUT('Port Guard'),KEEP()],NW(light=2,temp=-9),'enter_factory')
scene('factory','3134-02-18','The suburbs of Tara','Tara: The \'Mech Factory','Take the Tyson and Varney works. Highlander reinforcements arrive on turn 5.','32,34','CityCold',4,
 [bot('Fairfield Defenders','ROS',0.41,'VETERAN',HA,8,conv=35,ba=20),bot('Highlander Relief','ROS',0.14,'REGULAR',HA,2,conv=30,rnd=5)],[ROUT('Fairfield Defenders','Highlander Relief'),KEEP()],NW(light=1,temp=-12),'enter_castle')
scene('castle','3134-02-20','The road to Castle Northwind','Castle Northwind','Break the rearguard in front of the castle.','28,40','Mountain-high-snow',6,
 [bot('Castle Rearguard','ROS',0.56,'ELITE',HA,2,conv=20,ba=35)],[ROUT('Castle Rearguard'),KEEP()],NW(weather=8,wind=1,temp=-15),'enter_city')
gate('city','3134-02-22','Digging out','c_burn')
choice('c_burn',D.CH_BURN,{k:('n_'+k,setv('burn',k)+setv('burnMud',D.V['burnMud'][k])+setv('burnCountess',D.V['burnCountess'][k])) for k in('burn','spare')})
narr('n_burn','enter_saffel'); narr('n_spare','enter_saffel')
gate('saffel','3134-02-28','On the way to Terra','n_saffel'); narr('n_saffel','c_dorn')
choice('c_dorn',D.CH_DORN,{k:('n_dorn_'+k,setv('dorn',k)+setv('dornShips',D.V['dornShips'][k])) for k in('kill','spare')})
narr('n_dorn_kill','enter_mud'); narr('n_dorn_spare','enter_mud')
# Act 4
gate('mud','3134-04-05','Terra','b_mud'); narr('b_mud','f_mud'); fork('f_mud','burn',{'burn':'s_mud_burn','spare':'s_mud_spare'},'burn')
for v,m in(('burn',0.47),('spare',0.56)):
    battle('s_mud_'+v,'Belgorod: The Mud','Push the Highlander line back across the thawing plain.','36,34','Muddy-swamp',8,
     [bot('Northwind Highlanders','ROS',m,'VETERAN',HT,4,conv=40,ba=10)],[ROUT('Northwind Highlanders'),KEEP()],'w_mud','l_mud',TE(fog=1))
narr('w_mud','b_ships',setv('mud','win')); narr('l_mud','b_ships',setv('mud','loss'))
narr('b_ships','f_ships'); fork('f_ships','bann',{'refuse':'f_ships_refuse','accept':'f_ships_accept'},'refuse')
for b,bm in(('refuse',0.0),('accept',0.09)):
    fork('f_ships_'+b,'dorn',{d:f's_ships_{b}_{d}' for d in('kill','spare')},'kill')
    for d,dm in(('kill',0.0),('spare',-0.09)):
        battle(f's_ships_{b}_{d}','Belgorod: The DropShips','Drive Farrell\'s mercenaries away from the landing field.','34,32','PlainsOutpost',10,
         [bot('Farrell\'s Mercenaries','MERC',round(0.47+bm+dm,2),'VETERAN',FA,6,conv=45,q=4,aggr=6,aces=FARRELL)],[ROUT('Farrell\'s Mercenaries'),KEEP()],'w_ships','l_ships',TE(temp=6))
narr('w_ships','b_countess',setv('ships','win')+setv('shipsCountess',D.V['shipsCountess']['win'])); narr('l_ships','b_countess',setv('ships','loss')+setv('shipsCountess',D.V['shipsCountess']['loss']))
narr('b_countess','f_c'); fork('f_c','mud',{r:'f_c_'+r for r in('win','loss')},'win')
for mu in('win','loss'):
    fork('f_c_'+mu,'ships',{r:f'f_c_{mu}_{r}' for r in('win','loss')},'win')
    for sh in('win','loss'):
        fork(f'f_c_{mu}_{sh}','burn',{r:f's_countess_{mu}_{sh}_{r}' for r in('burn','spare')},'burn')
        for bu in('burn','spare'):
            guard="The Countess's Guard"; bots=[bot(guard,'ROS',0.35,'ELITE' if bu=='burn' else 'VETERAN',HT,4,conv=20,ba=10,q=5,fw=bu!='burn',aggr=8 if bu=='burn' else 5,aces=CAMPBELL+BISHOP)]; names=[guard]; d='Defeat Tara Campbell in front of the road to Geneva.'
            if bu=='burn': d+=' Her Highlanders will not withdraw.'
            if mu=='loss': bots.append(bot('Highlander Reserve','ROS',0.09,'VETERAN',HT,2,conv=40,rnd=4)); names.append('Highlander Reserve'); d+=' Fresh Highlanders arrive from the north on turn 4.'
            if sh=='loss':
                # arrival turn = 25 / slowest speed in the group: hovercraft 9, Jupiter 3
                bots+=[bot('Farrell\'s Hovercraft','MERC',None,'VETERAN',FA,6,rnd=3,aces=HOVERS),bot('Jack Farrell','MERC',None,'VETERAN',FA,6,rnd=8,aces=FARRELL)]; names+=['Farrell\'s Hovercraft','Jack Farrell']
                d+=' Farrell\'s hovercraft arrive from the south on turn 3. His Jupiter follows on turn 8.'
            battle(f's_countess_{mu}_{sh}_{bu}','Belgorod: The Countess of Northwind',d,'34,34','Muddy-swamp',8,bots,[ROUT(*names),KEEP(33)],'w_end','l_end',TE(light=1,weather=1,temp=5),last=True)
def done(st): return f'<storyTrigger type="{TR}CompleteMissionStoryTrigger"><missionStoryPointId>{U("mission_main")}</missionStoryPointId><missionStatus>{st}</missionStatus></storyTrigger><storyTrigger type="{TR}EndArcStoryTrigger"/>'
narr('w_end',None,done('SUCCESS')); narr('l_end',None,done('FAILED'))
gates.sort(key=lambda g:g[1])
for i,(g,d) in enumerate(gates): pt('date_'+g,'CheckDateReachedStoryPoint',f'<date>{d}</date>','hit_'+g,''.join(setv('gate_'+h,'open') for h,_ in gates[:i+1]))
contract=f'''<contract type="mekhq.campaign.mission.contract.ShellContract"><contractId>{U('contract')}</contractId><contractName>The Road to Belgorod</contractName><description>{X("The campaign of the Steel Wolves from May 3133 to April 3134. This contract holds every battle of the story. Leave it open, because the story completes it at the end.")}</description><scale>1.0</scale><missionStatus>ACTIVE</missionStatus>
<employerData><type>LOCAL_SYSTEM_OWNER</type><factionCode>CW</factionCode><anchorFactionCode>CW</anchorFactionCode><displayName>Steel Wolves</displayName><forceSkill>VETERAN</forceSkill><equipmentRating>4</equipmentRating><color>GOLD</color></employerData>
<enemyData><factionCode>ROS</factionCode><displayName>Northwind Highlanders</displayName><forceSkill>VETERAN</forceSkill><equipmentRating>4</equipmentRating><color>BLUE</color><batchallAccepted>true</batchallAccepted></enemyData>
<contractTerms><payRate>STEP_SEVEN</payRate><support>STEP_ONE</support><transport>STEP_ONE</transport><salvageRights>STEP_THIRTEEN</salvageRights><commandRights>STEP_THIRTEEN</commandRights></contractTerms>
<objectiveData><playerObjectiveType>PLANETARY_ASSAULT</playerObjectiveType><opposingObjectiveType>GARRISON_DUTY</opposingObjectiveType></objectiveData>
<contractFinanceData><transport>0 CSB</transport><monthlyPay>1500000 CSB</monthlyPay><combatPay>0 CSB</combatPay></contractFinanceData>
<scheduleData><startDate>3133-05-10</startDate><lengthInMonths>0</lengthInMonths></scheduleData>
<systemsTargetData><systemId>Northwind</systemId><planetId>Northwind</planetId></systemsTargetData>
<rentedFacilitiesData><hospitalBeds>0</hospitalBeds><kitchens>0</kitchens><holdingCells>0</holdingCells></rentedFacilitiesData></contract>'''
mission=f'<storyPoint name="mission_main" type="{SP}MissionStoryPoint"><id>{U("mission_main")}</id>{contract}<scenarioStoryPointId>{U("intro")}</scenarioStoryPointId></storyPoint>'
ids.add('mission_main')
for n,nx,_ in pts: assert nx is None or nx in ids,(n,nx)
body=''.join(p[2] for p in pts); allu={U(i):i for i in ids}; refs=set(re.findall(r'<(?:nextStoryPointId|missionStoryPointId)>([^<]+)<',body)); assert refs<=set(allu)
print('unreached',[allu[u] for u in allu if u not in refs|{U('intro'),U('mission_main'),U('watch_ana')}|{U('date_'+g) for g,_ in gates}],'unused texts',set(D.T)-used)
V={'bann':'refuse','burn':'burn','dorn':'kill','mud':'win','ships':'win'}; V.update({k:'-' for k in D.V}); V.update({'gate_'+g:'closed' for g,_ in gates}); V.update({'at_'+g:'no' for g,_ in gates})
var=''.join(f'<customStringVariable><key>{k}</key><value>{v}</value></customStringVariable>' for k,v in V.items())
for tok in re.findall(r'\{(\w+)\}',body): assert tok in V,tok
details='Story start: 10 May 3133\nForce: a Trinary of the Steel Wolves with ten \'Mechs, five Points of Elementals and five tanks\nLength: 10 battles and 4 decisions, until April 3134'
descr='''Kal Radick is dead and the Steel Wolves are yours. You play Anastasia Kerensky, who wants Terra and finds the Northwind Highlanders of Countess Tara Campbell in her way.

The story follows the Wolves from Tigress over both attacks on Northwind to the battle of Belgorod on Terra. A lost battle changes the story but never ends it. If you lose at Belgorod, history takes its course. If you win, the road to Geneva is open.

The campaigns, dates and commanders come from the Dark Age novels and sourcebooks. The battle on Ruchbah is only a line in the sources, so its course is invented. Anastasia's place at the head of the castle column, the alternatives to her historical decisions and the ending after a victory are invented as well.'''
xml=f'''<?xml version="1.0" encoding="UTF-8"?>
<storyArc version="0.51.01">
<title>The Road to Belgorod</title>
<details>{X(details)}</details>
<description>{X(descr)}</description>
<storyLoadingType>START_NEW</storyLoadingType>
<startingPointId>{U('mission_main')}</startingPointId>
<storyPoints>
{mission}
{chr(10).join(p[2] for p in pts)}
</storyPoints>
<personalities></personalities>
<customStringVariables>{var}</customStringVariables>
</storyArc>
'''
M.parseString(xml.encode()); open(OUT+'/storyArc.xml','w',encoding='utf-8',newline='\n').write(xml)
for c,f in sorted(set(re.findall(r'<camouflage><category>([^<]+)</category><filename>([^<]+)</filename>',xml))):
    if REL and not os.path.exists(REL+'images/camo/'+unescape(c)+unescape(f)): print('MISSING',c,f)
for m in {s[2] for s in SC}:
    if REL and not os.path.exists(REL+f'mapgen/{m}.xml'): print('NOMAP',m)
print(len(pts)+1,'points',len({s[1] for s in SC}),'battles in',len(SC),'variants',len(xml),'bytes')
