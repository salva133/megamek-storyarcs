# start campaign of the arc with the prologue: python3 prep_pro.py <in.cpnx.gz> <out.cpnx.gz>
# writes late_crew.py beside it: the people who join during the story (the son at his birth, three recruits at 18)
import sys,gzip,re,datetime,os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from names import *
s=gzip.open(sys.argv[1],'rb').read().decode('utf-8'); assert '\0' not in s
# market: applicants and offers belong to 3077, the game makes new ones
s=re.sub(r'(<currentApplicants>).*?(\s*</currentApplicants>)',r'\1\2',s,flags=re.S)
s,n=re.subn(r'(<unitMarket>).*?(\s*</unitMarket>)',lambda m:re.sub(r'\s*<offer>.*?</offer>','',m[0],flags=re.S),s,flags=re.S); assert n==1
s,n=re.subn(r'(<dailyReportLog>).*?(\s*</dailyReportLog>)',r'\1\2',s,flags=re.S); assert n==1
def sub1(p,a,b,n=1):
    assert p.count(a)==n,(a,p.count(a)); return p.replace(a,b)
PR=re.compile(r'\s*<person id="([^"]+)" type="[^"]+">.*?</person>',re.S)
def person(i): return next(m[0] for m in PR.finditer(s) if m[1]==i)
def pid(g,l): return next(m[1] for m in PR.finditer(s) if f'<givenName>{g}</givenName>' in m[0] and f'<surname>{l}</surname>' in m[0])
LOG=r'\s*<logEntry>\s*<date><!\[CDATA\[%s\]\]></date>\s*<desc><!\[CDATA\[%s\]\]></desc>.*?</logEntry>'
def droplog(p,date,desc='[^]]*',n=1):
    p,k=re.subn(LOG%(date,desc),'',p,flags=re.S); assert k==n,(date,desc,k); return p
F,Mo=pid(*OLD_FATHER),pid(*OLD_MOTHER)
# parents: married in 3072, no child, no divorce yet
for i,o,name in ((F,Mo,OLD_MOTHER),(Mo,F,OLD_FATHER)):
    p=q=person(i)
    p,k=re.subn(r'<genealogy>.*?</genealogy>',f'<genealogy>\n\t\t\t\t\t<spouse>{o}</spouse>\n\t\t\t\t</genealogy>',p,flags=re.S); assert k==1
    p=droplog(p,'3071-03-01','Changed [^]]*'); p=re.sub(r'(<desc><!\[CDATA\[Married )[^]]*',lambda m:m[1]+' '.join(name),p)
    for d in ('3073-06-18','3074-03-11','3074-11-18'): p=droplog(p,d)
    p=re.sub(r'\s*<medicalLog>\s*</medicalLog>','',p)
    p=sub1(p,'<divorceable>true<','<divorceable>true<'); p=sub1(p,'<wantsChildren>true<','<wantsChildren>false<')
    s=sub1(s,q,p)
# two events of 3076 move before the start of the story
s=sub1(s,'3076-02-02','3070-02-02',3); s=sub1(s,'3076-09-13','3070-09-13',4)
# the ones who come later leave the start campaign
late={}
for k,i in [('child',CHILD_ID)]+list(RECRUITS.items()):
    p=person(i); s=sub1(s,p,''); late[k]=p.strip()
    if k!='child':
        s=re.sub(rf'\s*<(driverId|gunnerId)>{i}</\1>','',s); s=re.sub(rf'\s*<trooperSlot>\s*<slot>\d+</slot>\s*<personId>{i}</personId>\s*</trooperSlot>','',s)
    assert i not in s,(k,s[s.index(i)-200:s.index(i)+50] if i in s else '')
def names(s):
    a,b=OLD_FATHER; c,d=OLD_CHILD
    for o,x in ((d,CHILD[1]),(OLD_MOTHER[1],MOTHER[1]),(b,FATHER[1]),(a,FATHER[0]),(c,CHILD[0]),(OLD_MOTHER[0],MOTHER[0])): s=re.sub(rf'\b{o}\b',x,s)
    for w in OLD_FATHER+OLD_CHILD+OLD_MOTHER: assert w not in s,w
    return s
# "Prorokova" stays the mother's form, the double name of the son is replaced first
s=names(s)
s=s.replace('3077-01-10',START)
for k,p in late.items():
    p=names(p); d='3074-03-09' if k=='child' else RECRUIT_DATE; p=p.replace('3077-01-10',d)
    for t in ('unitId','personnelLog','medicalLog','assignmentLog','genealogy','planetaryInoculations'): p=re.sub(rf'\s*<{t}>.*?</{t}>','',p,flags=re.S)
    if k=='child': p=sub1(p,'<status>CAMP_FOLLOWER<','<status>CAMP_FOLLOWER<')
    late[k]=re.sub(r'>\s+<','><',p); assert '3077' not in late[k]
# the first commander, his 'Mech outside the C3i net, and the two troopers who fill the empty suits until January 3073
def strip(p,*t):
    for x in t: p=re.sub(rf'\s*<{x}>.*?</{x}>','',p,flags=re.S)
    return p
def put(p,**kw):
    for k,v in kw.items():
        p,n=re.subn(rf'<{k}>[^<]*</{k}>',f'<{k}>{v}</{k}>',p,count=1); assert n==1,k
    return p
PERS=('aggression','aggressionDescriptionIndex','ambition','ambitionDescriptionIndex','greed','greedDescriptionIndex','social','socialDescriptionIndex','personalityQuirk','personalityQuirkDescriptionIndex','personalityDescription','personalityInterviewNotes')
JOIN='<personnelLog>\n\t\t\t\t\t<logEntry>\n\t\t\t\t\t\t<date><![CDATA['+START+']]></date>\n\t\t\t\t\t\t<desc><![CDATA[Joined Choir of Ash]]></desc>\n\t\t\t\t\t\t<type><![CDATA[SERVICE]]></type>\n\t\t\t\t\t</logEntry>\n\t\t\t\t</personnelLog>'
ig=q=person(FATHER_ID)
b=strip(ig,'genealogy','medicalLog','assignmentLog',*PERS).replace(FATHER_ID,FIRST_ID)
b=re.sub(r'<personnelLog>.*?</personnelLog>',lambda m:JOIN,b,flags=re.S)
b=put(b,givenName=FIRST[0],surname=FIRST[1],unitId=FIRST_UNIT,birthday='3017-08-23'); b=sub1(b,'<commander>false<','<commander>true<') if '<commander>false<' in b else b
q=droplog(q,START,'Promoted to [^]]*'); q=put(q,rank=33,commander='false',secondInCommand='true')
b=sub1(b,'<planetId systemId="Dyev">Dyev</planetId>','<planetId systemId="Rasalhague">Rasalhague</planetId>'); b=sub1(b,'<planetaryInoculation>Dyev<','<planetaryInoculation>Rasalhague<')
add=b
for k,(g,l,sex,born,i,u) in FALLEN.items():
    t=strip(late[k],*PERS).replace(RECRUIT_DATE,START).replace(RECRUITS[k],i); t=put(t,givenName=g,surname=l,gender=sex,birthday=born,prefersMen='false',prefersWomen='false',marriageable='false',wantsChildren='false')
    t=sub1(t,'<status>',f'<unitId>{u}</unitId><status>'); t=sub1(t,'<eduHighestEducation>',JOIN+'<eduHighestEducation>')
    add+='\n\t\t\t'+t
    un=uo=next(m[0] for m in re.finditer(r'<unit id="[^"]+" type=.*?</unit>',s,re.S) if f'<unit id="{u}"' in m[0])
    n=len(re.findall('<trooperSlot>',un)); assert n==4
    un=un.replace('\n\t\t\t<gunnerId>',f'\n\t\t\t<driverId>{i}</driverId>\n\t\t\t<gunnerId>',1); un=un.replace('\n\t\t\t<trooperSlots>',f'\n\t\t\t<gunnerId>{i}</gunnerId>\n\t\t\t<trooperSlots>',1)
    un=un.replace('\t</trooperSlots>',f'\t\t<trooperSlot>\n\t\t\t\t\t<slot>5</slot>\n\t\t\t\t\t<personId>{i}</personId>\n\t\t\t\t</trooperSlot>\n\t\t\t</trooperSlots>',1); assert un.count(i)==3
    s=sub1(s,uo,un)
s=sub1(s,ig,add+q)
unit=f'''<unit id="{FIRST_UNIT}" type="mekhq.campaign.unit.Unit">
			<entity chassis="{FIRST_MECH[0]}" model="{FIRST_MECH[1]}" type="Biped" commander="false" externalId="{FIRST_UNIT}" altitude="0">
			</entity>
			<driverId>{FIRST_ID}</driverId>
			<gunnerId>{FIRST_ID}</gunnerId>
			<formationId>0</formationId>
			<maintenanceMultiplier>4</maintenanceMultiplier>
		</unit>
		'''
i=s.index('<unit id="'); s=s[:i]+unit+s[i:]
# he leads the Level III from outside the two Level II, so that nothing in them changes when he is gone
s,n=re.subn(rf'\s*<overrideFormationCommanderID>{FATHER_ID}</overrideFormationCommanderID>(\s*)<formationCommanderID>{FATHER_ID}</formationCommanderID>',lambda m:f'{m[1]}<formationCommanderID>{FIRST_ID}</formationCommanderID>{m[1]}<units>{m[1]}\t<unit id="{FIRST_UNIT}"/>{m[1]}</units>',s,count=1); assert n==1
# MekHQ's flag Immortal: nobody dies by chance between the scenes. Battle deaths and the story are not affected
FL=('<immortal>false<','<immortal>true<'); assert s.count(FL[0])==54; s=s.replace(*FL); late={k:sub1(p,*FL) for k,p in late.items()}
# a bounty on one trooper's head sends killers after him in the waiting years
s,n=re.subn(r'\s*<bloodmark>1</bloodmark>','',s); assert n==1
# campaign options: nothing outside the story adds or removes people, and the player starts without GM mode
for k in ('gmMode','useRandomDependentAddition','useRandomDependentRemoval','useRandomRetirement','useContractCompletionRandomRetirement','useRandomFounderTurnover','trackFactionStanding'): s=sub1(s,f'<{k}>true</{k}>',f'<{k}>false</{k}>')
# origin: the two commanders and Daniel come from the Word of Blake
for g,l in (FIRST,FATHER,('Daniel','Hafonstaangel')):
    q=person(pid(g,l)); s=sub1(s,q,sub1(q,'<faction>Stone</faction>','<faction>WOB</faction>'))
import xml.dom.minidom as M; M.parseString(s.encode()); [M.parseString(p.encode()) for p in late.values()]
print('later than start:',sorted({x for x in re.findall(r'(?<![\w-])30[789]\d-\d\d-\d\d',s) if x>START}))
assert CHILD[0] not in s
open(H+'/late_crew.py','w',encoding='utf-8').write('LATE='+repr(late)+'\n')
open(sys.argv[2],'wb').write(gzip.compress(s.encode('utf-8'),mtime=0))
