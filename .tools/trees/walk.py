# follows the calendar of the three arcs that are edited by hand and checks every date in a title
import xml.etree.ElementTree as E,datetime,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
START={'canopus_restoration':'3025-01-05','smoke_jaguar':'3050-03-01','taurian_lancers':'2578-04-15'}
def walk(a,D=ROOT):
  r=E.parse(f'{D}/{a}/storyArc.xml').getroot(); P={p.findtext('id'):p for p in r.iter('storyPoint')}; N={p.get('name'):p for p in P.values()}
  p=N['narr_intro']; dates={n for n in N if n.startswith('wait_')}; cur=datetime.date.fromisoformat(START[a]); seq=[]; used=set()
  while p is not None:
    n=p.get('name')
    if n in dates:
      cur+=datetime.timedelta(int(p.findtext('days'))); used.add(n); t=p.findtext('title').split('advance to ')[1]; assert f"{cur.day} {cur:%B %Y}"==t,(n,cur,t); p=P[p.findtext('nextStoryPointId')]; continue
    if not n.startswith(('count','check','mission')): seq.append((n,cur.isoformat()))
    if n=='check_tukayyid': x=N['narr_tukayyid_won']
    elif n=='check_final_score': x=N['narr_end_alt']
    elif n.startswith('scenario'): x=P[p.find('.//storyOutcome/nextStoryPointId').text]
    else: e=p.findtext('nextStoryPointId'); x=P[e] if e else None
    p=x
  assert used==set(dates),set(dates)-used
  return seq
if __name__=='__main__':
  for a in ['canopus_restoration','smoke_jaguar','taurian_lancers']: print(a,' '.join(f"{n.replace('narr_','')}@{d}" for n,d in walk(a) if 'win' not in n))
