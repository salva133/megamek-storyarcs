# gen.py <outdir>: writes storyArc.xml. With MEKHQ set to a MekHQ folder it also reports missing pictures and maps
import sys,uuid,re,os
from xml.sax.saxutils import escape as X
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import texts as D, prologue as Q, names as N
from late_crew import LATE
D.T.update(Q.T)
OUT=sys.argv[1]; REL=os.path.join(os.environ['MEKHQ'],'data','') if os.environ.get('MEKHQ') else None
NS=uuid.UUID('5b0c3f0e-3077-4045-8a5b-c401f0a50000')
U=lambda n:str(uuid.uuid5(NS,n))
SP='mekhq.campaign.storyArc.storypoint.'; TR='mekhq.campaign.storyArc.storytrigger.'
PNG={'mekbay','guardduty'}
P={'varga':('varga','Adept Ilse Varga, DropShip Penitent Road','Female/Vessel Pilot/','VesPilot_F_5.png'),
 'arioch':('Precentor Arioch','Commander, 45th Shadow Division','Word of Blake?',''),
 'berith':('berith','Specter Precentor Berith, 49th Shadow Division','Opacus Venatori/','Berith.jpg'),
 'reyle':('reyle','Precentor Tomas Reyle, Protectorate Militia','Male/Administrator/','Adm_HR_M_1.png'),
 'corrado':('corrado','Captain Ines Corrado, Republic Freemen','Female/MekWarrior/','MW_F_16.png')}
P['arioch']=('arioch','Precentor Arioch, 45th Shadow Division','Male/MekWarrior/','MW_M_102.png')
P['jenkins']=('jenkins','Demi-Precentor Kona Jenkins, 45th Shadow Division','Female/Battle Armor Pilot/','BAPilot_F_12.png')
P['ivona']=('mother',f"{N.MOTHER[0]} {N.MOTHER[1]}",'Female/Administrator/','Adm_HR_F_3.png')
P['brandt']=('brandt',f"Demi-Precentor {N.FIRST[0]} {N.FIRST[1]}, commander of the third Choir",'Male/MekWarrior/','MW_M_16.png')
P['berith0']=('berith0','Berith, Opacus Venatori','Opacus Venatori/','Berith.jpg')
P['voss']=('voss','Adept Nadia Voss, motor pool of the 45th','Female/MekTech/','MekTech_F_4.png')
pts=[]; ids=set()
def pt(name,cls,body,next=None,trig='',outc=''):
    assert name not in ids,name; ids.add(name)
    n=f'<nextStoryPointId>{U(next)}</nextStoryPointId>' if next else ''
    pts.append((name,next,f'<storyPoint name="{name}" type="{SP}{cls}">\n<id>{U(name)}</id>\n{body}\n{n}{trig}{outc}\n</storyPoint>'))
def setv(k,v): return f'<storyTrigger type="{TR}ChangeStringVariableStoryTrigger"><key>{k}</key><value>{X(v)}</value></storyTrigger>'
def outs(d): # {result:(next,trig)}
    return '<storyOutcomes>'+''.join(f'<storyOutcome result="{r}">'+(f'<nextStoryPointId>{U(n)}</nextStoryPointId>' if n else '')+t+'</storyOutcome>' for r,(n,t) in d.items())+'</storyOutcomes>'
def dlg(t,k=''):
    b=t['body']
    for a,v in D.FAM.items(): b=b.replace('{'+a+'}',v)
    s=f"<storySplash><category></category><filename>splash-{t['img']}.{'png' if t['img'] in PNG else 'jpg'}</filename></storySplash>" 
    who=f"<personalityId>{U('p_'+t['who'])}</personalityId>" if t['who'] and not k.startswith(('w_','l_')) else ''
    return X(b),s+who
def narr(k,next,trig=''):
    t=D.T[k]; b,s=dlg(t,k)
    pt(k,'NarrativeStoryPoint',f"<title>{X(t['title'])}</title><narrative>{b}</narrative>{s}",next,trig)
def choice(k,opts): # (id,text,next,trig)
    t=D.T[k]; b,s=dlg(t,k)
    pt(k,'ChoiceStoryPoint',f"<title>{X(t['title'])}</title><question>{b}</question>"+''.join(f'<choice id="{i}">{X(x)}</choice>' for i,x,_,_ in opts)+s,opts[0][2],outc=outs({i:(n,tr) for i,x,n,tr in opts}))
gates=[]
def when(date):
    y,m,d=date.split('-'); return f"{int(d)} {['January','February','March','April','May','June','July','August','September','October','November','December'][int(m)-1]} {y}"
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
def bot(name,fac,mult,skill,camo,pos,conv=15,ba=0,rnd=0,q=4,fw=True,aggr=5,lance=1,edge=None):
    c,f=camo.rsplit('/',1)
    return f'''<botForce><name>{X(name)}</name><team>2</team><startingPos>{pos}</startingPos><deployRound>{rnd}</deployRound><camouflage><category>{X(c)}/</category><filename>{X(f)}</filename></camouflage><behaviorSettings><name>{X(name)}</name><forcedWithdrawal>{str(fw).lower()}</forcedWithdrawal><autoFlee>false</autoFlee><selfPreservationIndex>5</selfPreservationIndex><fallShameIndex>5</fallShameIndex><hyperAggressionIndex>{aggr}</hyperAggressionIndex><destinationEdge>5</destinationEdge><retreatEdge>5</retreatEdge><herdMentalityIndex>5</herdMentalityIndex><braveryIndex>5</braveryIndex></behaviorSettings><botForceRandomizer><factionCode>{fac}</factionCode><quality>{q}</quality><skill>{skill}</skill><unitType>0</unitType><lanceSize>{lance}</lanceSize><forceMultiplier>{mult}</forceMultiplier><balancingMethod>BV</balancingMethod><percentConventional>{conv}</percentConventional><baChance>{ba}</baChance></botForceRandomizer></botForce>'''
SC=[]
def battle(k,name,desc,size,mapn,pos,bots,objs,win,loss,env,days=2,wt='',lt=''):
    light,weather,wind,fog,atm,temp,grav,sand,taint=env
    SC.append((name,mapn,size,len(bots)))
    pt(k,'ScenarioStoryPoint',f'''<missionStoryPointId>{U('mission_main')}</missionStoryPointId><days>{days}</days><scenario type="mekhq.campaign.mission.scenarios.Scenario"><name>{X(name)}</name><desc>{X(desc)}</desc><status>CURRENT</status><startingPos>{pos}</startingPos><usingFixedMap>false</usingFixedMap><boardType>0</boardType><mapSize>{size}</mapSize><map>{mapn}</map><light>{light}</light><weather>{weather}</weather><wind>{wind}</wind><fog>{fog}</fog><temperature>{temp}</temperature><atmosphere>{atm}</atmosphere>{f'<atmosphericTaint>{taint}</atmosphericTaint>' if taint else ''}<gravity>{grav}</gravity><blowingSand>{'true' if sand else 'false'}</blowingSand>{''.join(objs)}{''.join(bots)}</scenario>''',loss,lt,outs({'PYRRHIC_VICTORY':(win,wt)}))
ROUT=lambda *n,p=50:obj('ForceWithdraw',n,f'Destroy, cripple or drive off {p}% of the following force(s):',p,2)
KEEP=lambda p=50:obj('Preserve',['Player'],f'Keep at least {p}% of your own units from being destroyed',p,1)
# a break-through is won by leaving over the edge or by breaking the enemy, so that Auto Resolve can win it too
BREAK=lambda e,*n,keep=33:obj('ReachMapEdge',['Player'],f'Get at least 50% of your own units off the {e.lower()} map edge',50,2,e,wf=0)+obj('ForceWithdraw',n,'Or destroy, cripple or drive off 50% of the following force(s):',50,2,wf=0)+obj('Preserve',['Player'],f'Keep at least {keep}% of your own units from being destroyed',keep,0,wf=2)
HOLD=lambda n:obj('Preserve',['Player'],f'Hold out for {n} turns with at least 50% of your own units. You may withdraw after that turn.',50,2,limit=n)
E=lambda light=0,weather=0,wind=0,fog=0,atm=3,temp=20,grav=1.0,sand=False,taint=None:(light,weather,wind,fog,atm,temp,grav,sand,taint)
T_WIN='Any victory counts as success. A draw counts as a failure here.'
END='\n\nThe story goes on whatever the result.'
SHD='Word of Blake/Shadow Divisions/'

narr('p_intro','rules'); narr('rules','enter_benj1')
def scene(g,date,title,k,name,desc,size,mapn,pos,bots,objs,env,nxt,days=2,wt='',lt='',start=None):
    gate(g,date,title,start or 'b_'+k)
    narr('b_'+k,'s_'+k)
    battle('s_'+k,name,desc+END,size,mapn,pos,bots,objs,'w_'+k,'l_'+k,env,days,wt,lt)
    narr('w_'+k,'f_'+k); narr('l_'+k,'f_'+k); father(k,nxt)
def father(k,nxt): # the main character falls: he is back after the scene. Not by a PersonStatusStoryPoint, a status change inside a status event breaks MekHQ's event bus
    pt('f_'+k,'CheckPersonStatusStoryPoint',f'<personId>{N.FATHER_ID}</personId>',nxt,outc=outs({x:(nxt,person(N.FATHER_ID,'ACTIVE',heal=5)) for x in DEAD+GONE+AWAY}))
S='Swift death to the Frails.'
# Prologue: the first commander dies on 16 December 3072 whatever the battle brings, the two troopers in January 3073
def person(i,status=None,rank=None,unit=False,heal=0): return f'<storyTrigger type="{TR}ChangePersonStoryTrigger"><personId>{i}</personId>'+(f'<status>{status}</status>' if status else '')+f'<takeUnit>{str(unit).lower()}</takeUnit>'+(f'<healHits>{heal}</healHits>' if heal else '')+(f'<rank>{rank}</rank>' if rank else '')+'</storyTrigger>'
DEAD=['KIA','HOMICIDE','WOUNDS','DISEASE','CONTAGIOUS_DISEASE','ACCIDENTAL','NATURAL_CAUSES','OLD_AGE','MEDICAL_COMPLICATIONS','UNDETERMINED','SUICIDE']; GONE=['MIA','POW','MISSING']
AWAY=['ENEMY_BONDSMAN','BONDSREF','SEPPUKU','LEFT','RETIRED','RESIGNED','SACKED','DESERTED','DEFECTED','IMPRISONED','DISHONORABLY_DISCHARGED']
DEATH=person(N.FATHER_ID,rank=34)+person(N.FIRST_ID,'KIA',unit=True)+f'<storyTrigger type="{TR}RemoveUnitStoryTrigger"><unitId>{N.FIRST_UNIT}</unitId></storyTrigger>'
LOST=''.join(person(f[4],'KIA') for f in N.FALLEN.values())
def watch(k,i,st,trig): pt(k,'PersonStatusStoryPoint',f'<personId>{i}</personId>'+''.join(f'<statusCondition>{x}</statusCondition>' for x in st),None,trig)
watch('watch_brandt',N.FIRST_ID,DEAD+GONE+AWAY,person(N.FATHER_ID,rank=34)+setv('brandt','gone'))
pt('d_benj3','CheckStringVariableStoryPoint','<key>brandt</key>','enter_benj4',DEATH)
pt('k_brandt2','CheckStringVariableStoryPoint','<key>brandt</key>','b_benj2',outc=outs({'gone':('b_benj2',setv('brandt','told')+''.join(setv(k,Q.BRANDT_GONE[k]) for k in Q.BRANDT_GONE))}))
pt('k_brandt3','CheckStringVariableStoryPoint','<key>brandt</key>','b_benj3',outc=outs({'gone':('b_benj3',setv('brandt','told')+''.join(setv(k,Q.BRANDT_GONE[k]) for k in ('brandtWoods','brandtEnd'))+setv('brandtDrop',Q.BRANDT_LATE))}))
DCC='Draconis Combine/'
scene('benj1','3072-05-26','Guerrillas outside Deber City','benj1','Benjamin: The Killing Zone','Let the legionnaires come, then close the trap around them.','32,34','Town-farming',2,
 [bot('16th Legion of Vega','DC',0.26,'REGULAR',DCC+'Legions of Vega/16th Legion of Vega.jpg',6,conv=30,aggr=7)],[ROUT('16th Legion of Vega'),KEEP()],E(light=1,temp=22,grav=1.08),'enter_benj2',days=1)
scene('benj2','3072-11-09','The Combine wants Benjamin back','benj2','Benjamin: The Relief Force','Stand at the river between the Regulars and the legionnaires in the woods. The legionnaires arrive on turn 5.','32,36','Hills-River',2,
 [bot('15th Benjamin Regulars','DC',0.17,'REGULAR',DCC+'Benjamin Regulars/15th Benjamin Regulars.jpg',6,conv=30),bot('16th Legion of Vega','DC',0.06,'REGULAR',DCC+'Legions of Vega/16th Legion of Vega.jpg',4,conv=30,rnd=5)],[ROUT('15th Benjamin Regulars','16th Legion of Vega'),KEEP()],E(light=4,fog=1,temp=6,grav=1.08),'enter_benj3',days=1,start='k_brandt2')
scene('benj3','3072-12-16','Clan Nova Cat drops on Benjamin','benj3','Benjamin: Out of the Sky','Break through to the woods. Leave the map over the northern edge. More of the Clan lands behind you on turn 4. Destroying or driving off half of the enemy wins the battle as well.','30,46','Town-wooded',6,
 [bot('Vision Keshik','CNC',0.2,'VETERAN','Clans/Nova Cat/Clan Nova Cat.jpg',2,conv=0,ba=30),bot('Tau Galaxy','CNC',0.13,'VETERAN','Clans/Nova Cat/Clan Nova Cat.jpg',6,conv=0,ba=30,rnd=4,aggr=7)],[BREAK('NORTH','Vision Keshik','Tau Galaxy')],E(light=1,weather=2,temp=4,grav=1.08),'d_benj3',days=0,start='k_brandt3')
scene('benj4','3073-01-18','In the burned woods','benj4','Benjamin: The Clearing','Hold the southern edge of the clearing until the last DropShip is up.','32,34','Wooded-valley',2,
 [bot('2nd Benjamin Regulars','DC',0.25,'REGULAR',DCC+'Benjamin Regulars/2nd Benjamin Regulars.jpg',6,conv=35,aggr=7)],[HOLD(10),ROUT('2nd Benjamin Regulars',p=33).replace('<howMuch>2<','<howMuch>1<')],E(light=1,fog=1,temp=2,grav=1.08),'b_voss',days=0,wt=LOST,lt=LOST)
narr('b_voss','c_voss')
choice('c_voss',[(i,x,'n_voss_'+i,setv('vossLine',l)) for i,x,l in Q.CH_VOSS])
narr('n_voss_give','enter_birth'); narr('n_voss_keep','enter_birth')
gate('birth','3074-03-09','The division rebuilds on Dyev','n_birth')
join=lambda k:f'<storyTrigger type="{TR}AddPersonStoryTrigger">{LATE[k]}</storyTrigger>'
narr('n_birth','enter_recruits',join('child')+f'<storyTrigger type="{TR}ChangePersonStoryTrigger"><personId>{N.CHILD_ID}</personId><status>CAMP_FOLLOWER</status></storyTrigger>')
gate('recruits',N.RECRUIT_DATE,'Replacements for the Ember squads','n_recruits')
narr('n_recruits','enter_divorce',''.join(join(k) for k in N.RECRUITS))
gate('divorce','3074-11-18','Garrison duty on Dyev','n_divorce')
narr('n_divorce','enter_isesaki')
scene('isesaki','3075-03-17','A raid with the Opacus Venatori','isesaki','Isesaki: Borrowed Ships',"Draw the garrison to the river. Tai-sho Moran's reserves arrive on turn 5.",'30,34','City-dense',6,
 [bot('Isesaki Garrison','DC',0.14,'REGULAR',DCC+'Misc/Civilian Guidance Corps.png',2,conv=50,ba=10),bot("Moran's Reserves",'DC',0.08,'REGULAR',DCC+'Misc/Civilian Guidance Corps.png',4,conv=40,rnd=5,aggr=7)],[ROUT('Isesaki Garrison',"Moran's Reserves"),KEEP()],E(light=2,temp=25,grav=0.8),'enter_kimball',days=0)
scene('kimball','3076-01-22','Shadow Divisions gather for Kimball','kimball','Kimball III: The New Yards','Break the Legion in front of the DropShip slips.','34,34','CityHotDesert',6,
 [bot('2nd Legion of Vega','DC',0.28,'VETERAN',DCC+'Legions of Vega/2nd Legion of Vega.jpg',2,conv=25)],[ROUT('2nd Legion of Vega'),KEEP()],E(wind=1,temp=43,sand=True),'enter_dyev',days=1)
gate('dyev','3076-12-28','The Twenty-eighth goes to Dyev','n_dyev')
narr('n_dyev','enter_scour')
gate('scour','3077-01-10','Waiting for orders','intro')
narr('intro','enter_towne1')
scene('towne1','3077-02-12','Operation SCOUR','towne1','Towne: The Yard',"Drive the recon company of the Fox's Teeth out of the hills before it reaches the DropShip yard.",'32,34','Wooded-hills',6,
 [bot("Fox's Teeth",'FS',0.32,'VETERAN',"Federated Suns/Crucis Lancers/McKinnon's Raiders (Field Camo).jpg",2,conv=0)],[ROUT("Fox's Teeth"),KEEP()],E(temp=12,grav=0.97,fog=1),'enter_towne2',days=1)
scene('towne2','3077-04-14','The yard on Towne is being evacuated','towne2','Towne: The Last Hulls','Keep the cavalry off the slips until the second hull has lifted.','32,34','Town-concrete',2,
 [bot('Federated Suns Armored Cavalry','FS',0.25,'REGULAR','Federated Suns/Federated Suns Armored Cavalry/1st Federated Suns Armoured Cavalry.jpg',6,conv=40)],[ROUT('Federated Suns Armored Cavalry'),KEEP()],E(light=2,weather=1,temp=9,grav=0.97),'enter_quentin1',days=1)
scene('quentin1','3077-05-26','With the relief fleet to Quentin','quentin1','Quentin: Reinforcements','Overrun the regimental command post on the ridge during the night. The air is tainted.','32,34','Hills',6,
 [bot('3rd Dieron Regulars','DC',0.3,'REGULAR','Draconis Combine/Dieron Regulars/3rd Dieron Regulars.jpg',2,conv=25)],[ROUT('3rd Dieron Regulars',p=60),KEEP()],E(light=4,temp=14,grav=0.74,taint='TAINTED_POISON'),'enter_quentin2',days=1)
scene('quentin2','3077-07-20','Quentin is falling','quentin2','Quentin: The Stragglers','Stand in the riverbed and stop the pursuers of the 47th Shadow Division. A second group arrives on turn 5.','30,40','Hills-River',2,
 [bot('1st Sword of Light','DC',0.18,'VETERAN','Draconis Combine/Sword of Light/Sword of Light.jpg',6,conv=0),bot('Tau Galaxy','CNC',0.11,'VETERAN','Clans/Nova Cat/Clan Nova Cat.jpg',4,conv=0,rnd=5)],[ROUT('1st Sword of Light','Tau Galaxy'),KEEP()],E(temp=26,grav=0.74,taint='TAINTED_POISON'),'enter_dieron',days=1)
scene('dieron','3077-10-20','The WarShips over Dieron','dieron','Dieron: The Relay','Break into the relay station and destroy it while the Ghost Bears try to take it intact.','32,34','Mountain-medium',6,
 [bot('Clan Ghost Bear','CGB',0.38,'VETERAN','Clans/Ghost Bear/Rho Galaxy/Rho Galaxy.jpg',2,conv=0,ba=30)],[ROUT('Clan Ghost Bear'),KEEP()],E(weather=6,temp=-4,grav=1.02),'enter_epsilon',days=1)
scene('epsilon','3078-02-22','The front moves towards Terra','epsilon','Epsilon Indi: Dry Ground','Stop the Sword of Light on the seabed until the tankers are aboard.','36,34','Dust-bowl',2,
 [bot('1st Sword of Light','DC',0.29,'VETERAN','Draconis Combine/Sword of Light/Sword of Light.jpg',6,conv=20)],[ROUT('1st Sword of Light'),KEEP()],E(light=3,wind=1,temp=41,grav=1.0,sand=True),'enter_nh1',days=1)
# Act 2
scene('nh1','3078-04-12','The division assembles for New Home','nh1','New Home: The Northern Gate',"Break through Stone's Lament at the northern gate of the old Star League base.",'34,34','Town-ruin',2,
 [bot("Stone's Lament",'Stone',0.22,'VETERAN',"Republic of the Sphere/Stone's Brigade/Stone's Lament.jpg",10,conv=10,ba=20)],[ROUT("Stone's Lament"),KEEP()],E(weather=1,temp=15,grav=0.99),'enter_nh2',days=1)
scene('nh2','3078-04-26',"The siege of Stone's base",'nh2','New Home: 26 April',"Hold the motor pool against Stone's counterattack. You face more than you can beat. A second force arrives on turn 5.",'34,34','Rubble-mountain',10,
 [bot("Stone's Lament",'Stone',1.1,'VETERAN',"Republic of the Sphere/Stone's Brigade/Stone's Lament.jpg",6,conv=10,ba=20,fw=False,aggr=7),bot('Sigma Galaxy','CNC',0.7,'VETERAN','Clans/Nova Cat/Sigma Galaxy.jpg',4,conv=0,rnd=5)],[HOLD(12),ROUT("Stone's Lament",'Sigma Galaxy',p=33).replace('<howMuch>2<','<howMuch>1<')],E(light=1,wind=2,fog=1,temp=24,grav=0.99),'enter_nh3',days=0)
scene('nh3','3078-04-27','Between the housing blocks','nh3','New Home: The Field','Break through to the DropShip. Leave the map over the northern edge. Pursuers arrive behind you on turn 4. Destroying or driving off half of the enemy wins the battle as well.','28,48','City-dense',6,
 [bot('2nd FedSuns Armored Cavalry','FS',0.12,'REGULAR','Federated Suns/Federated Suns Armored Cavalry/2nd Federated Suns Armoured Cavalry.jpg',10,conv=40),bot('Ryuken-roku','DC',0.06,'VETERAN','Draconis Combine/Ryuken/Ryuken-roku.jpg',2,conv=0),bot("Stone's Lament",'Stone',0.07,'VETERAN',"Republic of the Sphere/Stone's Brigade/Stone's Lament.jpg",6,conv=0,rnd=4,aggr=7)],[BREAK('NORTH','2nd FedSuns Armored Cavalry','Ryuken-roku',"Stone's Lament")],E(light=2,fog=1,wind=1,temp=18,grav=0.99),'n_ship',days=0)
narr('n_ship','b_name',f'<storyTrigger type="{TR}AddUnitStoryTrigger"><entityName>Union (3055)</entityName></storyTrigger>'+''.join(f'<storyTrigger type="{TR}AddPersonStoryTrigger">{l.replace('</person>','<immortal>true</immortal></person>')}</storyTrigger>' for l in open(H+'/crew_out.txt',encoding='utf-8').read().split('\n')))
narr('b_name','c_name')
choice('c_name',[(i,x,'n_named',setv('unitName',n)) for i,x,n in D.CH_NAME])
narr('n_named','enter_militia')
gate('militia','3078-06-10','In transit','b_militia')
narr('b_militia','c_militia')
choice('c_militia',[('stay',D.CH_MIL[0][1],'n_mil_stay',setv('militiaLine',"Reyle's men have barricaded the lower gallery and held it all day.")+setv('militiaNow',D.CH_MIL[0][2])),
 ('port',D.CH_MIL[1][1],'n_mil_port',setv('militiaLine','With nobody else to guard the lower gallery, Varga sat there herself all day with a shotgun.')+setv('militiaNow',D.CH_MIL[1][2]))])
narr('n_mil_stay','enter_molokai'); narr('n_mil_port','enter_molokai')
RH='Free Worlds League/Regulan Hussars/'
scene('molokai','3078-09-16','A stop on the way to Gibson','molokai','Molokai: Spare Parts','Break the escort of the supply column.','36,30','Convoy',4,
 [bot('Regulan Hussars','PR',0.26,'REGULAR',RH+'Regulan Hussars.jpg',8,conv=40)],[ROUT('Regulan Hussars'),KEEP()],E(temp=37,grav=1.2),'enter_gibson1',days=1)
scene('gibson1','3079-01-05','Under the Regulan fleet','gibson1','Gibson: The Plain','Slow the first wave down on the plain. A second regiment arrives on turn 4. The Regulans take no prisoners.','36,36','Heavy-craters',2,
 [bot('1st Regulan Hussars','PR',0.16,'VETERAN',RH+'1st Regulan Hussars.jpg',6,conv=20,fw=False,aggr=7),bot('4th Regulan Hussars','PR',0.06,'REGULAR',RH+'4th Regulan Hussars.jpg',4,conv=50,rnd=4)],[ROUT('1st Regulan Hussars','4th Regulan Hussars',p=40),KEEP()],E(wind=1,fog=1,temp=8),'enter_gibson2',days=1)
scene('gibson2','3079-01-26','Gibson is burning','gibson2','Gibson: Outside Portent','Get out along the suburbs to the quarry. Leave the map over the northern edge. Pursuers arrive behind you on turn 3. Destroying or driving off half of the enemy wins the battle as well.','28,50','Hills-Residential',6,
 [bot('9th Regulan Hussars','PR',0.16,'VETERAN',RH+'9th Regulan Hussars.jpg',2,conv=20,fw=False),bot('1st Regulan Hussars','PR',0.1,'VETERAN',RH+'1st Regulan Hussars.jpg',6,conv=20,rnd=3,fw=False,aggr=8)],[BREAK('NORTH','9th Regulan Hussars','1st Regulan Hussars')],E(light=1,fog=1,weather=1,temp=6),'enter_halles',days=0)
scene('halles','3079-03-14','A signal from the fleet','halles','Les Halles: Under Orders','Raid the depot of the Fusiliers.','32,34','PlainsOutpost',6,
 [bot('Fusiliers of Oriente','DO',0.22,'VETERAN','Free Worlds League/Fusiliers of Oriente/Fusiliers of Oriente.jpg',10,conv=30)],[ROUT('Fusiliers of Oriente'),KEEP()],E(atm=2,temp=16,grav=0.85),'enter_bounty',days=1)
scene('bounty','3079-11-10','In hiding','bounty','A Price on the Door','Beat off the hunters. A second company arrives on turn 4.','32,34','Town-mining',10,
 [bot('Bounty Hunters','MERC',0.17,'VETERAN','Mercs/Crater Cobras.jpg',6,conv=15),bot('The Second Company','MERC',0.1,'REGULAR','Mercs/Black Outlaws.jpg',2,conv=30,rnd=4)],[ROUT('Bounty Hunters','The Second Company'),KEEP()],E(light=1,weather=6,temp=-6),'enter_border',days=1)
scene('border','3080-06-26','A year without orders','border','The Wrong Colours','Open the ring around the ammunition works.','34,34','Hills-RiverRoad',6,
 [bot('Lyran Regulars','LA',0.25,'VETERAN','Lyran Commonwealth/Lyran Regulars/Lyran Regulars.jpg',10,conv=25)],[ROUT('Lyran Regulars'),KEEP()],E(light=2,temp=17),'enter_andiron',days=1)
gate('andiron','3080-11-30','Towards Circinus','b_andiron')
narr('b_andiron','c_andiron')
choice('c_andiron',[('open',D.CH_AND[0][1],'b_andiron_open',setv('andironPast',D.CH_AND[0][2])+setv('andironBerith','There was traffic on the road. I saw it from up here. We will speak about it.')),
 ('closed',D.CH_AND[1][1],'b_andiron_closed',setv('andironPast',D.CH_AND[1][2])+setv('andironBerith','The road was closed. I saw that as well.'))])
narr('b_andiron_open','s_andiron'); narr('b_andiron_closed','s_andiron')
battle('s_andiron','Andiron: The Spaceport','Take the spaceport from the Black Warriors before the bombardment starts.'+END,'34,34','PlainsTown',2,
 [bot('Black Warriors','CIR',0.28,'VETERAN','Circinus Federation/Black Warriors.jpg',6,conv=20,fw=False)],[ROUT('Black Warriors',p=60),KEEP()],'w_andiron','l_andiron',E(atm=2,wind=1,temp=12,grav=1.05),0)
narr('w_andiron','f_andiron'); narr('l_andiron','f_andiron'); father('andiron','enter_bryant')
scene('bryant','3081-09-16','After Circinus','bryant','Bryant: The City of the Sacredot','Push the Republic troops back from the quarter of the man with the papers. Reinforcements arrive on turn 5.','32,32','City-high',6,
 [bot('Republic Standing Guard','ROS',0.17,'VETERAN','Republic of the Sphere/Republic Standing Guard.jpg',2,conv=20,ba=20),bot('Principes Guards','ROS',0.07,'VETERAN','Republic of the Sphere/Principes Guards.jpg',4,conv=0,rnd=5)],[ROUT('Republic Standing Guard','Principes Guards'),KEEP()],E(light=1,weather=5,wind=3,temp=29,grav=0.98),'enter_rock',days=0)
gate('rock','3081-10-31',"The way to Devil's Rock",'n_rock')
narr('n_rock','n_berith'); narr('n_berith','n_corrado'); narr('n_corrado','c_rock')
choice('c_rock',[(i,x,'b_'+i,'') for i,x,_ in D.CH_ROCK])
fin={'stand':("Devil's Rock: The Mouth of the Canyon","Hold the mouth of the canyon against Stone's Revenants until the 49th is out. Gannon's Cannons arrive on turn 4.",'34,34','Rocky-valley',2,
  [bot("Stone's Revenants",'ROS',0.19,'ELITE',"Republic of the Sphere/Stone's Brigade/Stone's Revenants.jpg",6,conv=0,ba=25,q=5,aggr=7),bot("Gannon's Cannons",'MERC',0.07,'VETERAN',"Mercs/Gannon's Cannons.jpg",4,conv=10,rnd=4)],
  [HOLD(12),ROUT("Stone's Revenants","Gannon's Cannons",p=33).replace('<howMuch>2<','<howMuch>1<')]),
 'ground':("Devil's Rock: The Port Road",'Break through the picket of the Freemen. Leave the map over the eastern edge. The rest of the Freemen turn around on turn 4. Destroying or driving off half of the enemy wins the battle as well.','50,28','Rocky-valley',8,
  [bot('Republic Freemen','ROS',0.14,'VETERAN','Republic of the Sphere/Republic Auxiliaries.jpg',10,conv=20,q=5),bot('Freemen Reserve','ROS',0.11,'VETERAN','Republic of the Sphere/Republic Auxiliaries.jpg',2,conv=0,rnd=4,q=5,aggr=8)],
  [BREAK('EAST','Republic Freemen','Freemen Reserve')]),
 'renounce':("Devil's Rock: Radios Open",'Reach the Republic lines in the east. The Opacus Venatori and the 49th Shadow Division hunt you. Destroying or driving off half of the enemy wins the battle as well.','50,28','Rocky-valley',8,
  [bot('Opacus Venatori','WOB',0.14,'ELITE','Word of Blake/Special Forces/Opacus.jpg',2,conv=0,q=5,fw=False,aggr=8),bot('49th Shadow Division','WOB',0.11,'ELITE',SHD+'49th Shadow Division.jpg',8,conv=0,ba=25,rnd=3,q=5,fw=False,aggr=8)],
  [BREAK('EAST','Opacus Venatori','49th Shadow Division')])}
def done(st): return f'<storyTrigger type="{TR}CompleteMissionStoryTrigger"><missionStoryPointId>{U("mission_main")}</missionStoryPointId><missionStatus>{st}</missionStatus></storyTrigger><storyTrigger type="{TR}EndArcStoryTrigger"/>'
for k,(n,d,size,m,pos,b,o) in fin.items():
    narr('b_'+k,'s_'+k)
    battle('s_'+k,n,d+'\n\nThis is the last battle of the story.',size,m,pos,b,o,'w_'+k,'l_'+k,E(light=2,wind=1,temp=27,grav=1.0,sand=True),0)
    narr('w_'+k,None,done('SUCCESS')); narr('l_'+k,None,done('PARTIAL'))
# date points: each opens its own gate and all earlier ones
for i,(g,d) in enumerate(gates):
    pt('date_'+g,'CheckDateReachedStoryPoint',f'<date>{d}</date>','hit_'+g,''.join(setv('gate_'+h,'open') for h,_ in gates[:i+1]))
contract=f'''<contract type="mekhq.campaign.mission.contract.ShellContract"><contractId>{U('contract')}</contractId><contractName>Choir of Ash</contractName><description>{X("The orders of a Manei Domini Choir from May 3072 to October 3081. This contract holds every battle of the story. Leave it open, because the story completes it at the end.")}</description><scale>1.0</scale><missionStatus>ACTIVE</missionStatus>
<employerData><type>LOCAL_SYSTEM_OWNER</type><factionCode>WOB</factionCode><anchorFactionCode>WOB</anchorFactionCode><displayName>Word of Blake</displayName><forceSkill>ELITE</forceSkill><equipmentRating>5</equipmentRating><color>BLUE</color></employerData>
<enemyData><factionCode>Stone</factionCode><displayName>Stone's Coalition</displayName><forceSkill>VETERAN</forceSkill><equipmentRating>4</equipmentRating><color>RED</color><batchallAccepted>true</batchallAccepted></enemyData>
<contractTerms><payRate>STEP_SEVEN</payRate><support>STEP_ONE</support><transport>STEP_ONE</transport><salvageRights>STEP_THIRTEEN</salvageRights><commandRights>STEP_THIRTEEN</commandRights></contractTerms>
<objectiveData><playerObjectiveType>DIVERSIONARY_RAID</playerObjectiveType><opposingObjectiveType>GARRISON_DUTY</opposingObjectiveType></objectiveData>
<contractFinanceData><transport>0 CSB</transport><monthlyPay>700000 CSB</monthlyPay><combatPay>0 CSB</combatPay></contractFinanceData>
<scheduleData><startDate>'''+N.START+'''</startDate><lengthInMonths>0</lengthInMonths></scheduleData>
<systemsTargetData><systemId>New Home</systemId><planetId>New Home</planetId></systemsTargetData>
<rentedFacilitiesData><hospitalBeds>0</hospitalBeds><kitchens>0</kitchens><holdingCells>0</holdingCells></rentedFacilitiesData></contract>'''
mission=f'<storyPoint name="mission_main" type="{SP}MissionStoryPoint"><id>{U("mission_main")}</id>{contract}<scenarioStoryPointId>{U("p_intro")}</scenarioStoryPointId></storyPoint>'
ids.add('mission_main')
for n,nx,_ in pts: assert nx is None or nx in ids,(n,nx)
allu={U(i):i for i in ids}; refs=set(re.findall(r'<(?:nextStoryPointId|missionStoryPointId)>([^<]+)<',''.join(p[2] for p in pts)))
assert refs<=set(allu),refs-set(allu)
targets={U('watch_brandt')}|refs|{U('p_intro'),U('mission_main')}|{U('date_'+g) for g,_ in gates}
print('unreached',[allu[u] for u in allu if u not in targets])
pers=''.join(f'<personality name="{X(n)}"><id>{U("p_"+k)}</id><title>{X(t)}</title><portrait><category>{X(c)}</category><filename>{X(f)}</filename></portrait></personality>' for k,(n,t,c,f) in P.items())
V={'unitName':'Third Choir','childName':N.CHILD[0],'motherName':N.MOTHER[0],'fatherName':N.FATHER[0],'fatherSurname':N.FATHER[1],'brandt':'here',**Q.BRANDT,'childPet':N.CHILD_PET,'civilianName':N.CIVILIAN,'vossLine':'-','militiaLine':'-','militiaNow':'-','andironPast':'-','andironBerith':'-'}; V.update({'gate_'+g:'closed' for g,_ in gates}); V.update({'at_'+g:'no' for g,_ in gates})
var=''.join(f'<customStringVariable><key>{k}</key><value>{X(v)}</value></customStringVariable>' for k,v in V.items())
details='Story start: 12 May 3072\nForce: a Manei Domini Choir of seven BattleMechs and six squads of battle armour\nLength: 24 battles, until October 3081'
descr='''May 3072. The 45th Shadow Division has conquered Benjamin. Demi-Precentor Kona Jenkins sets up the third of her Choirs, one Level II of 'Mechs and one Level II of battle armour that fight as a single unit. You are Adept Ignaty Pepelyaev, second in command to Demi-Precentor Halvard Brandt.

The story follows the Choir through the fall of Benjamin and the years in which the 45th is rebuilt, then from the first weeks of Operation SCOUR over New Home and Gibson to Devil's Rock, where you decide what becomes of it. A lost battle changes the story but never ends it. There are three endings, each in two versions.

The campaigns, dates and commanders of the Jihad come from the published sourcebooks. Your part in the raids on Isesaki and Kimball III, your missions before New Home, the crew of the Penitent Road, Demi-Precentor Brandt, Adept Voss and Captain Corrado are invented.'''
xml=f'''<?xml version="1.0" encoding="UTF-8"?>
<storyArc version="0.51.01">
<title>Choir of Ash</title>
<details>{X(details)}</details>
<description>{X(descr)}</description>
<storyLoadingType>START_NEW</storyLoadingType>
<startingPointId>{U('mission_main')}</startingPointId>
<storyPoints>
{mission}
{chr(10).join(p[2] for p in pts)}
</storyPoints>
<personalities>{pers}</personalities>
<customStringVariables>{var}</customStringVariables>
</storyArc>
'''
import xml.dom.minidom as M
M.parseString(xml.encode())
os.makedirs(OUT,exist_ok=True); open(OUT+'/storyArc.xml','w',encoding='utf-8',newline='\n').write(xml)
print(len(pts)+1,'points',len(SC),'battles',len(xml),'bytes'); 
import collections
camos=set(re.findall(r'<category>([^<]+)</category><filename>([^<]+)</filename>',xml)) if REL else (); from html import unescape
for c,f in sorted(camos):
    p=[b+unescape(c)+unescape(f) for b in(REL+'images/camo/',REL+'images/portraits/')]
    if not any(os.path.exists(q) for q in p): print('MISSING',c,f)
for m in {s[1] for s in SC} if REL else ():
    if not os.path.exists(REL+f'mapgen/{m}.xml'): print('NOMAP',m)
