# Prologue May 3072 to December 3076, added to the texts of the arc
T={}
def t(k,title,who,img,body): T[k]=dict(title=title,who=who,img=img,body=body.strip())

t('p_intro','Benjamin, May 3072','jenkins','liftoff',"""
*Benjamin, 12 May 3072.*

Twenty mirrors used to hang over Benjamin, because its own sun gives too little light. Nine of them went out this morning. Since then it has been dusk at noon in Deber City. The Sixth Ghost Regiment has surrendered to the Twenty-eighth Division on the lawn of the Political Park.

Demi-Precentor Kona Jenkins of the 45th Shadow Division is sitting on the ramp of a DropShip with the helmet of her battle suit between her knees.

"You've got the third Choir, Brandt," she says. "One Level II in 'Mechs and one in suits, all under you. There were officers who told me it wouldn't work. I've asked them to come and watch."

Demi-Precentor Halvard Brandt is fifty-four and has turned down an OmniMech twice, because he knows his old Grand Crusader.

"Adept {fatherSurname} here leads the 'Mechs," he says. "If I'm not there, he leads the rest of it as well."

One of the squads wears Tengu prototypes without serial numbers, which Jenkins has borrowed from the workshop.
""")
t('rules','How the campaign runs',None,'mekbay',"""
You are {fatherName} {fatherSurname}, second in command to Demi-Precentor Brandt. Brandt is in your personnel list like everybody else. You deploy his 'Mech together with your own. If {fatherName} is killed in a battle, he is back in service after the next scene, because the story needs him. If somebody else has the command by then, right-click him in the Personnel tab and choose Flags, Commander.

The division carries you from world to world between the scenes, so you need not buy a DropShip or plot a jump.

The campaign calendar follows the story. After each battle an objective in the Command Center names the date of the next scene. Repair and heal, then advance to that day. The waits in the early years last up to fourteen months, for which MekHQ has the button Advance Multiple Days.

One open contract with the Word of Blake holds every battle of the story and pays a monthly stipend. Leave it open, because the story completes it by itself at the end.

Assign your units in the Briefing Room when a battle appears there. The enemy is generated when the game starts, from the battle value of the units you deploy. Later enemies bring more than you do.

A lost battle never ends the story. Withdraw when you have to, resolve the battle with the result you got and read on.
""")
t('b_benj1','Benjamin: The Killing Zone','jenkins','guard',"""
*Benjamin, 26 May 3072.*

What is left of the Sixteenth Legion of Vega has gone into the farmland outside Deber City. It comes out at night in groups of four or five to shoot at the supply convoys and is gone before the 'Mechs arrive.

"So we don't send the 'Mechs," Jenkins tells Brandt. "Not first. Your suits go in ahead and lie down in the irrigation ditches. Your 'Mechs walk up the road until they're shot at, then back off like they've had enough. The Legion follows, because it always does. Then your suits stand up behind them."

She draws it in the mud with a screwdriver, in four lines. Brandt gives you the road and the 'Mechs of Ash.
""")
t('w_benj1','Benjamin: Four Lines in the Mud','jenkins','postbattle',"""
The legionnaires follow your 'Mechs for eight hundred metres. When the suits rise out of the ditches behind them, half of them stop shooting and put their hands on the canopy glass.

Jenkins walks along the row of prisoners. A woman of the Legion asks her what that was supposed to be.

"I call it a Choir," says Jenkins.

Precentor Arioch gives her a Level III for it before the summer is over.
""")
t('l_benj1','Benjamin: Out of the Ditch','jenkins','demolition',"""
A farmer has seen the suits in the ditches and lit a lamp in his attic. The Legion comes across the fields instead of along the road. Your 'Mechs are already backing away when the first missiles land among the troopers in the ditches.

"The drawing was right," says Jenkins that evening. She has a bandage around one hand. "I forgot about the attic. You'll do it again next week with somebody sitting in every attic."

You do it again the week after and go on doing it until August. Precentor Arioch gives her a Level III for it.
""")
t('b_benj2','Benjamin: The Relief Force','arioch','convoy',"""
*Benjamin, 9 November 3072.*

The Combine has thrown three WarShips against the blockade in order to land a single relief force. All three are burning, but so are ours. The Twenty-eighth Division left in October to raid the neighbouring systems. It has left one Level III behind.

"The Fifteenth Benjamin Regulars were born here," says Precentor Arioch over the link. "They are marching on the capital in the dark, on roads they learned to drive on. The legionnaires in the woods are coming down to meet them. Third Choir, you will stand at the river and keep the two apart."

{brandtRiver}
""")
t('w_benj2','Benjamin: The River','arioch','fight',"""
The Regulars reach the river at four in the morning. At six they are looking for another crossing. The Legion's last company goes back into the woods alone.

"The planet is ours again," says the Precentor. "I have asked for the Twenty-eighth to be sent back. I have been told that we did very well without it."

The engineers expect the division to be fit to fight by the end of January.
""")
t('l_benj2','Benjamin: Across the River','arioch','postbattle',"""
The Regulars force the crossing before it gets light. They are inside the capital for half a day until the Precentor's own Level II takes the Political Park back building by building.

"The planet is ours again," he says. "I have asked for the Twenty-eighth to be sent back. I have been told that it is busy."

The engineers expect the division to be fit to fight by the end of January.
""")
t('b_benj3','Benjamin: Out of the Sky','jenkins','demolition',"""
*Benjamin, 16 December 3072.*

Clan Nova Cat drops its Tau Galaxy straight out of orbit onto the headquarters of the 45th, without a batchall. The first 'Mechs come down on Jenkins's command post.

She is on the channel for less than a minute.

"They're Clan. They've read about it, they've sent their own infantry with them on the 'Mechs. It's a, listen, it's the same thing. It's a Choir. That's really very…" Something heavy falls over. "Third Choir, you're nearest to the woods. Don't come here. Take everybody you meet and go north. Leave the…"

{brandtDrop}
""")
t('w_benj3','Benjamin: The Woods','arioch','rescue',"""
You break through to the woods with strangers hanging on to your 'Mechs, cooks and drivers among them. Behind you two flashes stand on the horizon where the Legion's last company had been marching to meet the Clan.

{brandtWoods}

The trees died in the summer for want of light. Now they burn. For three days you walk through falling ash.

On the fourth day an Archangel with one arm is standing on a forest road. Around it stands what is left of the division, one Level III.

"Jenkins?" asks the Precentor.

{brandtEnd}
""")
t('l_benj3','Benjamin: Into the Fire','arioch','postbattle',"""
The Nova Cats catch you on the open fields. Whoever reaches the woods reaches them alone or in pairs, with the Clan's searchlights moving along the edge of the trees.

{brandtWoods}

The trees died in the summer for want of light. Now they burn. For three days your people find each other by coughing.

On the fourth day an Archangel with one arm is standing on a forest road. Around it stands what is left of the division, one Level III.

"Jenkins?" asks the Precentor.

{brandtEnd}
""")
t('b_benj4','Benjamin: The Clearing','arioch','rescue',"""
*Benjamin, 18 January 3073.*

The Clan has moved on. The people who hunt you now are the Second Benjamin Regulars, who were raised on this planet.

"Precentor Baughman has turned the Twenty-eighth around without asking for permission," says Arioch. "His DropShips can put down in a clearing forty kilometres north of the city, one at a time. Each needs about ten minutes. The Regulars will see the first one from the city wall. I want your Choir at the southern edge until the last one is loading. Then you go aboard."
""")
t('w_benj4','Benjamin: The Manifest','arioch','liftoff',"""
The Regulars stop at the edge of the clearing when the third DropShip opens fire on them from the ground. You go up the ramp of the last one backwards. Ilkka Rehn and Sorina Dabo of the Ember squads have stayed at the tree line. Nobody reaches them on the radio.

The loadmaster of the Twenty-eighth needs a name for his manifest. He looks at the row of suits in front of him, all of them grey by now, and writes "Choir of Ash". Then he shows them the showers.

In the division's papers you remain the third Choir, but your troopers paint the name on the inside of a locker door.
""")
t('l_benj4','Benjamin: The Last Ramp','arioch','demolition',"""
The Regulars break into the clearing while the last DropShip is still loading. She takes off with her ramp down. Your suits hang on to the edge of it by their claws until somebody finds a winch. Ilkka Rehn and Sorina Dabo are not among them.

The loadmaster of the Twenty-eighth needs a name for his manifest. He looks at the row of suits in front of him, all of them grey by now, and writes "Choir of Ash". Then he asks who needs the doctor first.

In the division's papers you remain the third Choir, but your troopers paint the name on the inside of a locker door.
""")
t('b_voss','The Ones Who Stay','voss','guardduty',"""
In orbit a recorded message arrives from the ground. It comes from Adept Nadia Voss, who used to run the division's motor pool. She stands in a cellar with the others who did not come to the clearing.

"We've talked it over. Somebody should stay and be a nuisance. The Precentor knows. He said he can't order it, so he hasn't heard me." She looks at a piece of paper. "There's a freighter captain who will drop one container for us on his way out. You've still got demolition charges, I signed for them myself. We could use those. I'd understand if you need them, though. I've seen what you've got left."
""")
t('c_voss','One Container','voss','guardduty',"""
The freighter leaves in an hour. *What goes into the container?*
""")
CH_VOSS=[('give','The demolition charges, all of them.',"The radio says that the last of Voss's people on Benjamin were caught this year. The charges they had left still carried your lot numbers."),
 ('keep','Blankets and medicine. We need the charges ourselves.',"The radio says that the last of Voss's people on Benjamin were caught this year. They had been cooking their charges out of fertiliser.")]
t('n_voss_give','The Container','arioch','convoy',"""
Two of your troopers load the container and put a bottle on top. The freighter captain reports that it has come down in the right field.

"I have a hole in the inventory of the third Choir," says the Precentor some days later. "I have written that it fell into the river."

He is on his way to Dyev, where the 45th Shadow Division is to be rebuilt from one Level III.
""")
t('n_voss_keep','The Container','arioch','convoy',"""
The freighter captain reports that the container has come down in the right field. Voss sends one line back, thanking you for the socks.

"You have kept your charges," says the Precentor some days later. "I would have done the same."

He is on his way to Dyev, where the 45th Shadow Division is to be rebuilt from one Level III.
""")
t('n_birth','A Son on Dyev','ivona','mekbay',"""
*Dyev, 9 March 3074.*

The division has been rebuilding on Dyev for a year. You grew up here, two valleys from the barracks, although the orchard is a fuel depot now. {motherName} has been your wife for three years. She comes from Terra and leads the prayers of the Choir.

She is sitting upright in the bed of the field hospital with a slate on her knees. The boy lies in an ammunition crate that your technicians have sanded down and lined.

"{childName}," she says. "I've already filled it in, because you were late. It's after Elisha, who picks up the mantle when Elijah has gone up in the fire. We came out of the fire on Benjamin. He's going to pick something up too." She holds the slate out to you. "You have to sign as well. Down there, where it says father."

"{childPet}," you tell the crate. {motherName} says that this is not what she has written.

"He weighs three and a half kilos," you say. "Let him pick up a spoon first."

A trooper of the Ember squads knocks and asks when they can have the crate back.

({childName} is now in your personnel list as a camp follower. MekHQ cannot enter a family from inside a story. Right-click {fatherName} in the Personnel tab and choose Adopt, which makes the boy the son of both parents.)
""")
t('n_recruits','Three from the School','arioch','mekbay',"""
*Dyev, 3 September 3074.*

Three people are standing at the foot of the ramp with their transfer papers. Yun-qi Cuan and Eduardo Castillo come straight from the school of the Manei Domini. The scars of their implants are still red. Ratna Thiagarajan is for the office. The division takes them at eighteen, which the youngest of them has been since July.

"You have had two empty places in the Ember squads since Benjamin," says Precentor Arioch. "Castillo failed the climbing wall nine times and passed on the tenth. Cuan's instructor writes that he gives orders to people who outrank him. I would put them in different squads."

(All three are now in your personnel list. Right-click the two troopers in the Personnel tab to assign them. Yun-qi Cuan belongs in the Asura squad with a free place and Eduardo Castillo in the Se'irim squad with a free place.)
""")
t('n_divorce','Eight Months','ivona','liftoff',"""
*Dyev, 18 November 3074.*

{motherName} has put the papers next to your plate. She has left the box for the reason empty.

"On Sunday I held him up in front of the Choir," she says. "They went quiet, all of them. You took him off my arm in the middle of the reading."

"He was hungry."

"He's been given something to do. I don't know what it is. You won't even let me ask."

You tell her that he is eight months old.

She pushes the pen across. "The Word has called me to Terra. The ship leaves on Thursday. {childName} stays here, because he has to grow up with a Shadow Division. That's how it's meant."

You ask whether she wants to have him with her until Thursday.

"I've got the evening reading," she says.

{civilianName} is standing in the corridor with the boy on his arm. He is married to one of your troopers and has minded half the children in the barracks this year.

"He's asleep," he says. "I can walk up and down here a bit longer."

(To enter the divorce in MekHQ, right-click {fatherName} in the Personnel tab and choose Family, Remove Spouse, Both keep married surnames.)
""")
t('b_isesaki','Isesaki: Borrowed Ships','berith','convoy',"""
*Isesaki, 17 March 3075.*

The freighters belong to Isesaki Shipping. So do the captains, who have been told to answer the tower in their usual voices. In the holds your Choir is standing next to ten people in black who have kept silent since the jump point.

Their commander has a camera where his left eye was.

"I am Berith. These are the Opacus Venatori. The company's headquarters stands in the commercial district of Ukonsoi. I will be inside it for twenty minutes. You will draw the city's garrison to the river and hold it there. Arioch tells me that an order need not be repeated to the 45th."
""")
t('w_isesaki','Isesaki: Twenty Minutes','berith','fight',"""
You hold the garrison at the Black River for almost half an hour before Tai-sho Moran brings up the reserves. Then you fall back to the ships street by street. The 'Mechs that stay behind are on loan from Berith for this day only. Their reactors have been rigged to blow.

They go off when the militia is standing around them. The headquarters falls, together with the streets on both sides of it.

Ten people in black went into that building. Five come up the ramp. Berith is the last of them.

"Take off," he says. Your pilot asks about the others.

"Take off."
""")
t('l_isesaki','Isesaki: The Wrong Side of the River','berith','demolition',"""
Tai-sho Moran crosses the river at once. His reserves drive you back through the commercial district and into the freighters. The 'Mechs you leave behind are on loan from Berith for this day only. Their reactors have been rigged to blow.

They go off when the militia is standing around them. The headquarters falls, together with the streets on both sides of it.

Ten people in black went into that building. Five come up the ramp. Berith is the last of them.

"You held for eleven minutes," he says. "I needed twenty. I had five who could do the rest."
""")
t('b_kimball','Kimball III: The New Yards','arioch','guard',"""
*Kimball III, 22 January 3076.*

The Combine has built DropShip yards in a desert that is on few maps. There are new Overlords and Achilles on the slips. The Second Legion of Vega arrived at New Year to guard them. Several Shadow Divisions have sent detachments, among them the 45th, for the first time under its own number since Benjamin.

"You know the Legion," says Precentor Arioch. "You had its sister regiment in the ditches. This one has been told what happened to the others, so do not expect it to walk after you. The hulls are to be taken whole. If that fails, look for something else that is worth the fuel."
""")
t('w_kimball','Kimball III: Something Else','arioch','convoy',"""
Your part of the line breaks through to the slips. The Legion's last battalion parks its own 'Mechs between the hulls and fights there until the detachment on your left has nothing to fire with. No DropShip leaves Kimball III in our hands.

One of your troopers falls through the floor of a shed on the way back. Underneath lies a warehouse of the Star League with the lights still on.

"Myomer, plate and coffee," reads the Precentor. "The coffee is three hundred years old. Bring it." It takes two days to carry everything out. Afterwards the fleet jumps.
""")
t('l_kimball','Kimball III: The Shed','arioch','postbattle',"""
The Legion stands between the hulls and lets you come. By evening every detachment has been thrown back into the dunes. No DropShip leaves Kimball III in our hands.

Your rear guard digs in behind a shed until the ground gives way. Underneath lies a warehouse of the Star League with the lights still on.

"Myomer, plate and coffee," reads the Precentor. "The coffee is three hundred years old. Bring it." It takes two days to carry everything out, under fire on the second. Afterwards the fleet jumps.
""")
t('n_dyev','News from Dyev','arioch','postbattle',"""
*28 December 3076.*

Clan Ghost Bear landed on Dyev in July. Two weeks ago the Twenty-eighth Division was sent there to relieve the garrison. Today its last transmitter has gone off the air.

"Baughman's people came for us on Benjamin," says Precentor Arioch. "I asked for permission to go to Dyev. I was told that the 45th is needed elsewhere."

The families from the barracks came out of Dyev in July, those of them who reached a transport. {civilianName} and {childName} have been in a transit camp since then. Today they arrive with two suitcases. {childName} is almost three and wants to know where the crate is. He means his bed.

"We'll build you another one, {childPet}," you tell him.

In one of the suitcases lies a letter from {motherName} on Terra, written after the landing on Dyev. She wants to know what the boy says in his sleep. You have not answered it yet.

{civilianName} has saved the locker door with the name on it. Your troopers hang it up in the new bay.
""")

_N='Pepelyaev'
BRANDT={
 'brandtRiver':"Brandt takes the ford and leaves the bridge to you.",
 'brandtDrop':f"\"You heard her,\" says Brandt on the Choir's own channel. \"{_N}, you go first with the 'Mechs. The suits ride. I'm the slowest, I'll come last.\"",
 'brandtWoods':"Brandt does not reach the trees. His Grand Crusader has stopped on the last field and is firing at everything that comes down the road. An hour later his transponder goes silent.",
 'brandtEnd':"You tell him about her, then about Brandt.\n\n\"You are next in rank,\" he says. \"The third Choir is yours, Demi-Precentor.\""}
BRANDT_GONE={
 'brandtRiver':"Brandt did not come back from the fighting outside Deber City. You were next in rank. Arioch has made you a Demi-Precentor and given you the Choir.",
 'brandtDrop':"You give the order to march.",
 'brandtWoods':"The Nova Cats stop at the last field and do not come in after you.",
 'brandtEnd':"You tell him what you heard on the channel."}
BRANDT_LATE="Brandt did not come back from the river. You were next in rank, so the Choir and the order to march are yours."
