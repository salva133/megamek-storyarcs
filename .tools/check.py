#!/usr/bin/env python3
# check.py: checks every arc folder of the repository without MekHQ
import gzip,pathlib,re,sys
import xml.etree.ElementTree as E
ROOT=pathlib.Path(__file__).resolve().parents[1]; errors=[]
LOCAL=re.compile(rb'[A-Za-z]:\\+Users\\|/home/\w|/Users/\w|/mnt/\w|/tmp/',re.I)
def text(name,b,end):
    if b'\0' in b: errors.append(f'{name}: null bytes')
    if not b.rstrip().endswith(end): errors.append(f'{name}: truncated, {end.decode()} is missing')
    if m:=LOCAL.search(b): errors.append(f'{name}: local path near byte {m.start()}')
    try: return E.fromstring(b)
    except E.ParseError as x: errors.append(f'{name}: {x}')
def arc(d):
    r=text(f'{d.name}/storyArc.xml',(d/'storyArc.xml').read_bytes(),b'</storyArc>')
    try: text(f'{d.name}/initCampaign.cpnx.gz',gzip.decompress((d/'initCampaign.cpnx.gz').read_bytes()),b'</campaign>')
    except (OSError,EOFError) as x: errors.append(f'{d.name}/initCampaign.cpnx.gz: {x}')
    if r is None: return
    points=list(r.iter('storyPoint')); ids=[(p.findtext('id') or '').strip() for p in points]
    for i in {i for i in ids if ids.count(i)>1}: errors.append(f'{d.name}: id {i} is used twice')
    for e in r.iter():
        if e.tag.lower().endswith('storypointid') and (e.text or '').strip() and e.text.strip() not in ids: errors.append(f'{d.name}: {e.tag} {e.text.strip()} leads nowhere')
    # MekHQ 0.51.01.17 no longer reads this mission type
    for e in r.iter('mission'):
        if e.get('type')=='mekhq.campaign.mission.Mission': errors.append(f'{d.name}: old mission type')
    known={v.findtext('key') for v in r.iter('customStringVariable')}
    print(f'{d.name}: "{(r.findtext("title") or "").strip()}", {len(points)} story points, {sum("ScenarioStoryPoint" in p.get("type") for p in points)} battles in all branches, {len(known)} variables')
for d in sorted(p.parent for p in ROOT.glob('*/storyArc.xml')): arc(d)
sys.path.insert(0,str(ROOT/'.tools'/'trees')); sys.dont_write_bytecode=True
from walk import walk
for a in ('canopus_restoration','smoke_jaguar','taurian_lancers'):
    try: walk(a)
    except AssertionError as x: errors.append(f'{a}: calendar {x}')
print('\n'.join(errors) or 'no errors'); sys.exit(bool(errors))
