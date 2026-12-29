#!/usr/bin/env python3
# build.py [--check] [arc ...]: writes the generated arcs again. --check only compares them with the files in the arc folders
import gzip,pathlib,shutil,subprocess,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]; TOOLS=ROOT/'.tools'; ARCS=['choir_of_ash','steel_wolves']
check='--check' in sys.argv; names=[a for a in sys.argv[1:] if a!='--check'] or ARCS; bad=0
def run(*a): subprocess.run([sys.executable,'-B',*map(str,a)],check=True)
for a in names:
    if a not in ARCS: sys.exit(f'{a} has no generator')
    out=ROOT/'.build'/a; out.mkdir(parents=True,exist_ok=True); start=out/'initCampaign.cpnx.gz'
    if a=='choir_of_ash': run(TOOLS/a/'prep_pro.py',TOOLS/a/'base_campaign.cpnx.gz',start)
    else: shutil.copyfile(ROOT/a/start.name,start) # built by MekHQ: .tools/harness/run.sh --build
    run(TOOLS/a/'gen.py',out)
    for f in (start,out/'storyArc.xml'):
        old=ROOT/a/f.name; read=(lambda p:gzip.decompress(p.read_bytes())) if f.suffix=='.gz' else (lambda p:p.read_bytes())
        same=old.exists() and read(old)==read(f)
        print(a,f.name,'unchanged' if same else 'different' if check else 'written')
        if not same:
            bad=1
            if not check: shutil.copyfile(f,old)
sys.exit(1 if check and bad else 0)
