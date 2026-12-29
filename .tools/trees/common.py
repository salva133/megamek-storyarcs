# building blocks of the story trees
import xml.etree.ElementTree as E, html, re, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]; OUT=ROOT/'.build'/'trees'; OUT.mkdir(parents=True,exist_ok=True)
X=lambda s:html.escape(re.sub(r'\s+',' ',s or '').strip(),quote=False)
CSS='''*{box-sizing:border-box}body{margin:0;background:#f4f1ea;color:#1d2126;font:17px/1.32 "DejaVu Sans",Arial,sans-serif}
#p{padding:44px 48px;display:inline-block}h1{font-size:44px;margin:0 0 6px}.sub{font-size:20px;color:#4a525b;margin:0 0 18px;max-width:1700px}
.leg{display:flex;gap:26px;margin:0 0 26px;font-size:17px;align-items:center;flex-wrap:wrap}.leg i{display:inline-block;width:20px;height:20px;border-radius:4px;vertical-align:-4px;margin-right:8px;border:2px solid #0002}
.cols{display:flex;gap:44px;align-items:flex-start}.col{width:470px}.act{background:#23303c;color:#fff;border-radius:8px;padding:12px 16px;margin-bottom:0}.act b{display:block;font-size:23px}.act span{font-size:16px;color:#cfd8e0}
.ar{height:30px;display:flex;justify-content:center}.ar svg{display:block}
.card{border:2px solid #59646f;border-radius:9px;background:#fff;overflow:hidden}.hd{padding:9px 14px;background:#dfe5ea}.hd small{display:block;color:#4a525b;font-size:15px}.hd b{font-size:19px}
.out{display:flex}.out>div{flex:1;padding:9px 12px;font-size:16px}.k{display:block;font-weight:bold;font-size:13.5px;letter-spacing:.4px;margin-bottom:2px}
.w{background:#e0f0e1}.w .k{color:#1d6b2b}.l{background:#f9e3dd;border-left:2px solid #59646f}.l .k{color:#9c2f16}
.ch{border-color:#a2790a}.ch .hd{background:#fbe7ad}.op{padding:9px 14px;border-top:1.5px solid #e2cd8d;font-size:16px}.op b{display:block}.op span{color:#4a525b}
.op span b{display:inline}.gift{border-color:#3a6ea8}.gift .hd{background:#d3e4f6}.tx{padding:9px 14px;font-size:16px}
.end{border-color:#6b3f8f}.end .hd{background:#e7d8f3}.note{border-color:#8b949c;background:#fafafa}
.over{border-color:#8c1d18}.over .hd{background:#f3c4bd}.jump{border-style:dashed}.go{text-align:center;font-weight:bold;padding:10px;color:#23303c;font-size:18px}
'''
AR='<div class="ar"><svg width="24" height="30"><path d="M12 0V20" stroke="#59646f" stroke-width="3"/><path d="M4 17L12 29L20 17Z" fill="#59646f"/></svg></div>'
def battle(date,title,w,l): return f'<div class="card"><div class="hd"><small>{X(date)}</small><b>{X(title)}</b></div><div class="out"><div class="w"><span class="k">VICTORY</span>{w}</div><div class="l"><span class="k">DRAW OR DEFEAT</span>{l}</div></div></div>'
def choice(date,title,ops): return f'<div class="card ch"><div class="hd"><small>{X(date)}</small><b>Decision: {X(title)}</b></div>'+''.join(f'<div class="op"><b>{X(a)}</b><span>{b}</span></div>' for a,b in ops)+'</div>'
def box(cls,small,title,text): return f'<div class="card {cls}"><div class="hd"><small>{X(small)}</small><b>{X(title)}</b></div><div class="tx">{text}</div></div>'
def col(act,span,cards): return f'<div class="col"><div class="act"><b>{X(act)}</b><span>{X(span)}</span></div>'+''.join(AR+c if c[:10]!='<div class="g' or 1 else c for c in cards)+'</div>'
def page(title,sub,leg,body): return f'<!DOCTYPE html><meta charset=utf-8><style>{CSS}</style><div id=p><h1>{X(title)}</h1><p class=sub>{sub}</p><div class=leg>{leg}</div>{body}</div>'
LEG=lambda gift=False:'<span><i style="background:#dfe5ea"></i>Battle</span><span><i style="background:#e0f0e1"></i>Any victory, a pyrrhic one included</span><span><i style="background:#f9e3dd"></i>Draw or any kind of defeat</span>'
def load(f):
    r=E.parse(f).getroot(); P=list(r.find('storyPoints')); return r,{p.get('name'):p for p in P},{p.findtext('id').strip():p.get('name') for p in P}
