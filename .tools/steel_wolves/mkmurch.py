# mkmurch.py <campaign.cpnx.gz> <murchison.xml>: turns the doctor of a campaign into Ian Murchison
import gzip,re,uuid,sys
t=gzip.open(sys.argv[1],'rt',encoding='utf-8').read()
P=re.findall(r'<person id="[^"]+".*?</person>',t,re.S); d=[p for p in P if '<primaryRole>DOCTOR<' in p][0]
i=str(uuid.uuid5(uuid.UUID('5b0c3f0e-3134-4045-8a5b-c401f0a50000'),'murchison'))
import xml.etree.ElementTree as E
r=E.fromstring(d); keep='id givenName surname primaryRole faction planetId xp totalXPEarnings gender bloodGroup rank rankLevel status atowAttributes birthday recruitment joinedCampaign skill connections wealth fame reputation unlucky biography'.split()
for c in list(r):
    if c.tag not in keep: r.remove(c)
def s(k,v):
    e=r.find(k)
    if e is None: e=E.SubElement(r,k)
    e.text=v
r.set('id',i); 
for k,v in dict(id=i,givenName='Ian',surname='Murchison',gender='MALE',faction='ROS',birthday='3098-03-02',recruitment='3134-01-16',joinedCampaign='3134-01-16',rank='4',biography='Medic of the oil platform Balfour-Douglas Number 47 on Northwind. The Steel Wolves took him as a bondsman when they seized the platform in the autumn of 3133.').items(): s(k,v)
[r.remove(k) for k in r.findall('skill') if k.findtext('type') in('Gunnery/Aircraft','Tech/Civilian')]
p=r.find('planetId'); p.set('systemId','Northwind'); p.text='Northwind'
open(sys.argv[2],'w',encoding='utf-8').write(re.sub(r'>\s+<','><',E.tostring(r,encoding='unicode')))
