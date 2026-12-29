# story tree of steel_wolves, written by hand: change it together with the story
from common import *
def bt(date,title,foe,w,l): 
    return f'<div class="card"><div class="hd"><small>{X(date)}</small><b>{X(title)}</b></div><div class="tx"><b>Enemy:</b> {foe}</div><div class="out" style="border-top:1.5px solid #c5ccd3"><div class="w"><span class="k">VICTORY</span>{w}</div><div class="l"><span class="k">DRAW OR DEFEAT</span>{l}</div></div></div>'
a1=col('Act 1: Northwind','May to June 3133',[
 box('note','10 May 3133','Tigress','Anastasia has won the Steel Wolves from Kal Radick in a Trial.'),
 bt('8 June','Liddisdale','Highlander garrison','The road into the hills is open','The Wolves pass the village under fire'),
 bt('11 June','Red Ledge Pass','Highlanders under Michael Griffin','The Wolves break through early','The Wolves get through late'),
 choice('11 June','Campbell offers a ceasefire',[('Refuse','Battle on 12 June in a thunderstorm. A weaker Highlander line.'),('Accept','Battle on 13 June in clear weather. A stronger line with a larger reserve.')]),
 bt('12 or 13 June','The Plains of Tara','Tara Campbell, Ezekiel Crow and the Highlanders','You win the field but cannot keep it','You withdraw from the field')])
a2=col('Act 2: In Hiding','June 3133 to January 3134',[
 bt('30 June 3133','Ruchbah: The Depot','Spirit Cats','The depot is yours','The Cats let you leave with spare parts'),
 choice('14 November 3133','Bannson\'s offer in Fort Barrett',[('Refuse','Farrell\'s mercenaries at Belgorod keep their normal strength.'),('Accept','You receive a Mad Cat III and a JES II. Farrell\'s force at Belgorod is larger.')]),
 box('gift','16 January 3134','The oil platform','You find a traitor. The medic Ian Murchison joins your force.')])
a3=col('Act 3: Back to Northwind','February 3134',[
 bt('17 February','Tara DropPort','Port guard','The port falls before sunrise','The port falls at noon'),
 bt('18 February','The \'Mech Factory','Highlanders in Fairfield, relief on turn 5','The factory falls by noon','The Highlanders hold until dark'),
 bt('20 February','Castle Northwind','Highlander rearguard in the snow','You reach the gate before the castle explodes','The castle explodes before you reach it'),
 choice('22 February','The city of Tara',[('Burn it','Fewer Highlanders in the first battle at Belgorod. In the last one they are elite troops and never withdraw.'),('Leave it standing','The full regiment meets you at Belgorod. It withdraws when beaten.')]),
 choice('28 February','Dorn in the circle at Saffel',[('Kill him','Nothing changes in the battle for the DropShips.'),('Let him live','Dorn guards your DropShips. Farrell\'s force is smaller.')])])
end=lambda k,t,x: f'<div class="{k}"><span class="k">{"VICTORY" if k=="w" else "DRAW OR DEFEAT"}</span><b>{t}</b><br>{x}</div>'
def big(date,title,foe,w,l,cls=''): return f'<div class="card {cls}" style="width:860px"><div class="hd"><small>{X(date)}</small><b>{X(title)}</b></div><div class="tx"><b>Enemy:</b> {foe}</div><div class="out" style="border-top:1.5px solid #c5ccd3">{w}{l}</div></div>'
act4=f'''<div class="act" style="margin-top:44px"><b>Act 4: Belgorod</b><span>5 April 3134. Three battles on one day, without time for full repairs.</span></div>
<div style="display:flex;flex-direction:column;align-items:center">{AR}
{big('Morning','The Mud','Northwind Highlanders',end('w','The line moves','No reserve in the last battle.'),end('l','The line stands','A Highlander reserve joins the last battle on turn 4.'))}{AR}
{big('Noon','The DropShips',"Jack Farrell's mercenaries",end('w','Farrell goes home',"He is missing from the last battle."),end('l','Fire on the landing field',"Farrell's hovercraft join the last battle on turn 3, his Jupiter on turn 8."))}{AR}
{big('Late afternoon','The Countess of Northwind','Tara Campbell and Tara Bishop with their Highlanders',end('w','Alternative ending: The Road to Geneva','Campbell surrenders. The road to Geneva is open. Clan Wolf recognises Anastasia as a Wolf of the Clan.'),end('l','Historical ending: Safe Passage','Anastasia collapses at the map table. The Wolves accept safe passage and leave Terra.'),'end')}</div>'''
leg=LEG()+'<span><i style="background:#fbe7ad"></i>Your decision</span><span><i style="background:#d3e4f6"></i>New person</span><span><i style="background:#e7d8f3"></i>Final battle with ending</span>'
open(OUT/'steel_wolves.html','w',encoding='utf-8').write(page('The Road to Belgorod','You play Anastasia Kerensky and her Steel Wolves, May 3133 to April 3134. 10 battles, 4 decisions. A lost battle never ends the story early.',leg,f'<div class="cols">{a1}{a2}{a3}</div>{act4}').replace('.col{width:470px}','.col{width:500px}'))
