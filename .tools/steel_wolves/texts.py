# Story texts of "The Road to Belgorod". British English. The player is Anastasia Kerensky.
T = {}
def t(k, title, img, body): T[k] = dict(title=title, img=img, body=body.strip())

t('intro', 'Tigress, 10 May 3133', 'circlefight', """
*Steel Wolf Headquarters, the Four Cities, Tigress.*

This morning you walked in on a batchall for Small World. You bid yourself alone against Kal Radick, with his rank and his Wolves as the stake. Star Colonel Marks cleared the floor because you happened to be standing next to him.

Now Radick lies dead on the tiles. Your left hand has a broken bone in it, while your right arm will not lift above the waist. The officers who have voted with him for years are still standing in the ring.

"Our target is no longer Small World," you tell them. "It is Northwind."

Marks looks across at Star Colonel Ulan before he salutes.
""")
t('rules', 'How the campaign runs', 'mekbay', """
You play Galaxy Commander Anastasia Kerensky, who pilots the *Ryoken II* of the Command Star. Should she be killed or captured, the story returns her to duty, because it cannot go on without her.

Your Trinary comes from the Crusaders Cluster. Beside the Command Star it has converted IndustrialMechs, battle armour and tanks. Hire, buy and reorganise as you like.

The Steel Wolf fleet carries you from world to world between the scenes, so you need neither a DropShip nor a jump route. Advance the days until the next briefing opens. Some waits last months.

One open contract holds every battle of the story and pays a monthly sum. Leave it open, because the story completes it at the end.

Assign your units in the Briefing Room when a battle appears there. The enemy is generated when the game starts, from the battle value of the units you deploy. Ten machines on your side make a battle for one evening.

A lost battle changes the story but never ends it.
""")
t('n_rescue', 'Back on Her Feet', 'rescue', """
A recovery vehicle reached Anastasia Kerensky before the Highlanders or anybody else could make use of her. The medics had her in their care for the rest of the day.

She has told them she is leaving. They have learned to step aside.

Check her cockpit in the Personnel tab before the next battle. If somebody else has become the commander there, give the command back to her.
""")

# ---- Act 1: Northwind 3133
t('b_liddis', 'Northwind: Liddisdale', 'convoy', """
*Northwind, 8 June 3133.*

Your DropShips stand on the salt flats of New Lanark. From there the road to the capital climbs through farming country towards the mountains. Star Colonel Nicholas Darwin has the lead with his tanks.

He calls back from a village named Liddisdale, where a missile has torn the skirt of his Condor.

"The Highlanders have a battery in one of the farmhouses. We put two shells through the roof. They carried the launcher to the next window."

"You knocked too politely," you say. "Pull back to the ford. I am bringing the MiningMechs."

Darwin laughs. He has shared your quarters since Tigress, which Marks mentions to anyone who will listen.
""")
t('w_liddis', 'Liddisdale: The House Comes Down', 'demolition', """
One of the MiningMechs takes the front wall off the farmhouse with its rock cutter. The battery surrenders in what is left of the kitchen.

The woman who owns the place is standing on the road with two suitcases.

"Elliot," Darwin says. "The son is with their scouts. She told me so twice."

"Then he will hear about it."

By noon the first tanks are on the mountain road. Red Ledge Pass is a day and a half away, longer if the rain gets worse.
""")
t('l_liddis', 'Liddisdale: The Battery Leaves', 'postbattle', """
The battery fires until its racks are empty. Then the crew pushes the launcher through the orchard behind the house and drives off with it.

"They held us for a day," says Darwin. "With one launcher and a farmhouse."

"What will Griffin do with a day?"

He unfolds the map on the hull of his Condor. Colonel Michael Griffin commands the Highlanders in the mountains. Between him and you lies Red Ledge Pass, which has one road.
""")
t('b_pass', 'Northwind: Red Ledge Pass', 'convoy', """
*Northwind, 11 June 3133.*

It has rained since yesterday. The Highlanders have blasted a cliff down onto the road, so your column stood for two hours while a MiningMech cleared a lane as wide as one tank.

Now it is moving again, one vehicle behind the other, with rock on the left and a drop on the right. Colonel Griffin sits somewhere above the road in a Koshi. He has infantry on the ledges and artillery behind the ridge.

"He keeps his radios off," says Darwin. "I would very much like to know why."

"Because he can hear your engines from up there. Do not stop to shoot at him. We are going through."

The way out of the pass is in the north.
""")
t('w_pass', 'Red Ledge Pass: Through', 'liftoff', """
The head of the column rolls out of the pass while the tail is still under fire. Griffin gives up the ridge as soon as he sees tanks on the plain behind him. His Koshi is the last machine to leave it.

"He will be in Tara before us," Darwin says.

"Let him. I want them all in one place."

You halt at the foot of the mountains because the crews have been in their seats since before dawn. The rain has turned the fields on both sides of the road to soup. Shortly before midnight a hovercar with a white flag comes up from the capital.
""")
t('l_pass', 'Red Ledge Pass: The Long Night', 'demolition', """
Griffin stops you at the second bend. You pull the column back below the rockfall, wait for dark and send it through without lights. By then his guns have run short of shells.

You lose vehicles that never fire a shot. One slides off the road in the dark with its crew aboard.

"He bought the capital a day," says Darwin when the last tank reaches the plain.

The rain has turned the fields on both sides of the road to soup. Shortly before midnight a hovercar with a white flag comes up from Tara.
""")
t('c_truce', 'A White Flag', 'ceremony', """
Two people get out. The small one with the platinum hair is Tara Campbell, Countess of Northwind. The man beside her wears the uniform of a Paladin of the Sphere. His name is Ezekiel Crow.

"There's a storm coming in," says Campbell. "A bad one, even for us. I'm offering thirty-six hours of ceasefire. My people get out of the wet and so do yours."

"You want thirty-six hours for your reinforcements."

"I want nobody drowning in a ditch before we've even started."

Crow has been studying your *Ryoken II*. Lightning runs along the hills behind him.
""")
CH_TRUCE = [('refuse', 'Refuse. Attack into the storm before their fighters can fly.'), ('accept', 'Accept. Wait for solid ground and let the Highlanders gather.')]
t('b_tara_storm', 'Northwind: The Plains of Tara', 'fight', """
*Northwind, 12 June 3133.*

"No ceasefire," you told her. Campbell nodded, shook the rain out of her hair and drove back to her lines.

You attack at first light, or what passes for it. Water stands in the furrows. The forward tanks report that they can no longer see their own guns.

Then the Highlanders open every frequency at once. They are singing.

"What is that?" somebody asks on the command channel.

"It is supposed to frighten us," you say. "Find me the Countess. She drives a *Hatchetman*. The Paladin has a *Blade*."
""")
t('b_tara_clear', 'Northwind: The Plains of Tara', 'fight', """
*Northwind, 13 June 3133.*

The storm has gone out over the sea. For a day and a half your crews have slept and welded armour. The Highlanders have done the same with three times as many hands.

Star Colonel Marks studies their pennants through his field glasses. "They were half this number when she offered you the ceasefire."

"Then we have a better fight than the one I turned down, quiaff?"

"Aff, Galaxy Commander." He makes it sound like a question.

Tara Campbell stands in the middle of her line in a *Hatchetman*. The *Blade* next to her belongs to the Paladin.
""")
t('w_tara', 'The Plains of Tara: A Field You Cannot Keep', 'postbattle', """
The Highlander line breaks. Your forward tanks can see the towers of Tara when the first fighters come down through the cloud.

They are from Halidon, a full wing with bombs under the fuselage. You have nothing left in orbit that could stop them.

"One more hour," says Darwin. "The gates are open."

"In an hour we will have no road back." You turn the *Ryoken II* around in front of an open city. The Wolves walk back to the salt flats in good order with their wounded on the tanks.

Campbell keeps Northwind because of the weather report from another continent. You intend to collect the rest later.
""")
t('l_tara_storm', 'The Plains of Tara: Lightning', 'repairs', """
The *Blade* lets you see it, backs away and lets you see it again. You follow it over a crest. For a moment the *Ryoken II* is the tallest thing on the plain.

The lightning goes in through the left shoulder. When the screens come back, the Paladin has gone. Your reactor is shutting itself down.

"Crow picked that hill," you tell Darwin on the way back to the salt flats. "He looked at my 'Mech last night. He was measuring it."

Fighters from Halidon follow the column until dark. The DropShips lift with their ramps still caked in mud.
""")
t('l_tara_clear', 'The Plains of Tara: Solid Ground', 'repairs', """
On dry ground the Highlanders need only half the time to bring up their reserves. They had thirty-six hours to put them in the right places.

You break off when fighters from Halidon appear over the plain. The Wolves fall back to the salt flats with Campbell's hovercraft on both flanks.

Marks reports the losses at the foot of the ramp. He leaves out that he had advised against the ceasefire.

"Say it," you tell him.

"I have made my report, Galaxy Commander."

The DropShips lift an hour after midnight.
""")

# ---- Act 2: Between the campaigns
t('b_ruchbah', 'Ruchbah: The Spirit Cats', 'guard', """
*Ruchbah, 30 June 3133.*

The fleet has stopped at Ruchbah for water and spare parts. The Spirit Cats have come for the same depot. They follow a mystic named Kev Rosse and his visions, but their Elementals are as solid as anyone's.

Their Star Captain sends a batchall. He is polite about it and bids low.

"He has heard about Northwind," says Darwin. "He thinks we are limping."

"We are." You flex the left hand, which came out of its splint this morning. "Tell him the depot is the stake. The loser walks away with what he can carry."
""")
t('w_ruchbah', 'Ruchbah: The Depot', 'ceremony', """
The Star Captain of the Cats bows from the open cockpit and pulls his people out before sunset. He leaves the depot swept and the inventory on the table.

"Kev Rosse saw a wolf under water," he says in parting. "He did not know what to make of it."

You do. Ships that nobody can find have to lie somewhere. Darwin has already marked a drilling platform on the charts of Northwind, far out on the northern sea.
""")
t('l_ruchbah', 'Ruchbah: Empty Hands', 'convoy', """
The Cats keep the depot. Their Star Captain sends over ten containers of spare parts, because the terms allowed you what you could carry. He has counted generously.

"Do we send them back?" Darwin asks.

"We install them."

Your ships cannot take another open battle this year. They need a berth where nobody looks for DropShips. Darwin has marked a drilling platform on the charts of Northwind, far out on the northern sea.
""")
t('b_bannson', 'Fort Barrett', 'guardduty', """
*Northwind, 14 November 3133.*

Your DropShips lie on the seabed below an oil platform, Balfour-Douglas Number 47. The Wolves have lived there since the autumn. Ian Murchison, who was the medic on the platform, now wears your bondcord and complains about your blood pressure.

You have come ashore to Fort Barrett in a fisherman's coat to meet a man in a bar. He represents Jacob Bannson, who owns a good part of the freight in the Republic.

"Artillery," says the envoy. "Battle armour. 'Mechs with people to drive them. Mr Bannson admires initiative."

"What does he admire it for?"

"He'd like to be on friendly terms with whoever holds Terra." He slides a data chip across the table under a beer mat.
""")
CH_BANN = [('refuse', 'Push the chip back. The Wolves do not take wages.'), ('accept', 'Take the chip. You need the guns.')]
t('n_bann_refuse', 'Fort Barrett: No Wages', 'guardduty', """
The chip goes back across the table.

"He'll be disappointed," says the envoy. He finishes his beer without hurry. "A piece of advice, then, free of charge. Clean up your own house. Mr Bannson hears a lot about what goes on under that platform. He doesn't hear it from the fish."

You think about that on the boat, all the way back.
""")
t('n_bann_accept', 'Fort Barrett: Bannson\'s Guns', 'convoy', """
A coaster delivers two machines to the platform within the week. The missile carrier is new. The *Mad Cat III* has had its serial numbers ground off.

Both are in your hangar now but still need crews. Bannson's own people stay ashore. Their commander calls himself One-Eyed Jack Farrell and asks a great many questions about how your DropShips land.

"One more thing," the envoy said before he left. "Clean up your own house. You're not the only Wolf Mr Bannson talks to."
""")
t('n_darwin', 'Balfour-Douglas Number 47', 'circlefight', """
*Northwind, 16 January 3134.*

It took you two months to be certain. Someone has been sending weekly reports to Jacob Bannson from the officers' deck. The transmitter was in a shaving kit.

Nicholas Darwin does not deny it. He stands on the drilling deck with the sleet blowing in sideways. "He paid me before I knew you, Anastasia."

"And after?"

He has to think about that for too long.

You do it yourself, with a knife. Then you cut one strand from the bondcord on Murchison's wrist, since he was the one who found the transmitter.

"Report to the sick bay as our medic," you tell him. "The Wolves have two doctors for the whole Trinary."

Ian Murchison has joined your personnel.
""")

# ---- Act 3: Northwind 3134 and Saffel
t('b_dropport', 'Northwind: Tara DropPort', 'liftoff', """
*Northwind, 17 February 3134.*

The DropShips have come up from the seabed. They skipped across the ocean under the radar and drop onto the port of Tara three hours before sunrise. It is freezing hard.

"The Highlanders are looking at the sky for a fleet from outside," says Star Colonel Ulan. For once he sounds pleased with you. "We were already in the house."

The guards are awake now. There are bunkers along the northern taxiway. Power-armoured infantry is running for them in nightshirts and helmets.

"I want the field by sunrise," you say. "Leave the civilian ships alone, but put a squad aboard each one."
""")
t('w_dropport', 'Tara DropPort: Sunrise', 'postbattle', """
You have the port before the sun is up. A fuel tank burns by the northern fence. The civilian captains have opened their cargo doors to show that they want no trouble.

One of them lifts off anyway. The squad aboard does not answer its radio. An hour later you learn who was on that ship. Paladin Ezekiel Crow walked his *Blade* across the field, shot a Star Captain and left the planet in the middle of the battle.

"He ran?" says Ulan.

"He left her standing there." You look at the smoke over the suburbs. "I would like to know what he is afraid of."
""")
t('l_dropport', 'Tara DropPort: Noon', 'demolition', """
The bunkers hold until noon. You have the port in the end, together with a good many holes in it. The Highlanders use the morning to dig in along the suburbs.

One civilian ship lifts off in the confusion. The squad aboard does not answer its radio. An hour later you learn who was on it. Paladin Ezekiel Crow walked his *Blade* across the field, shot a Star Captain and left the planet in the middle of the battle.

"He ran?" says Ulan.

"He left her standing there. I would like to know what he is afraid of."
""")
t('b_factory', 'Tara: The \'Mech Factory', 'fight', """
*Northwind, 18 February 3134.*

The right wing of the Highlanders rests on the Tyson and Varney 'Mech factory in Fairfield, a suburb of long low halls and frozen ground. Their mortars have the street measured. They have already knocked out a Schmitt there.

"There is another force north of the city," Ulan reports. "Mercenaries, with a *Jupiter*. They landed yesterday and have sat down to breakfast."

"Whose side are they on?"

"They are waiting for somebody to tell them. The Highlanders call them on every channel."

You start the *Ryoken II*. "Then we will take the factory while they are still eating."
""")
t('w_factory', 'Tara: Fairfield Falls', 'mekbay', """
The Highlanders fall back through the workers' canteen. By noon you are standing in the assembly hall between half-finished machines.

The mercenaries have packed up their tents and marched off. Someone says that the Paladin gave them the order before he left.

In the afternoon Tara Campbell asks for a parley by tri-vid. She offers you free passage. You offer her a quiet life in her castle.

"No," she says.

"Then I will take your pretty stone castle and make it the stronghold of Clan Wolf on Northwind."

The picture goes dark. You send for a map of the Rockspire Mountains.
""")
t('l_factory', 'Tara: Fairfield Holds', 'demolition', """
The Highlanders hold the assembly hall until dark. Then they leave it to you with the roof on fire.

The mercenaries have packed up their tents and marched off. Someone says that the Paladin gave them the order before he left.

In the evening Tara Campbell asks for a parley by tri-vid. She looks as tired as you are. She offers you free passage. You offer her a quiet life in her castle.

"No," she says.

"Then I will take your pretty stone castle and make it the stronghold of Clan Wolf on Northwind."

The picture goes dark. You send for a map of the Rockspire Mountains.
""")
t('b_castle', 'Castle Northwind', 'guard', """
*Northwind, 20 February 3134.*

One road leads up to Castle Northwind. The snow on both sides of it is higher than a tank. Star Colonel Ulan wanted to lead this column. You let him ride in front, but you have come yourself, because you want to be there when the flag goes down.

"Three platoons," he says. "Perhaps four. The Countess has kept her army in the city."

"Why would she do that?"

"She has given the place up."

The windows of the great hall are lit. Somebody up there has a fire going. Light flashes once on the cliff above the road, as if from the lens of a telescope.
""")
t('w_castle', 'Castle Northwind: The Stones Fly', 'demolition', """
The defenders leave through a kitchen door and climb into the snow. Ulan drives up to the gate with the hatch open. The shot comes from the cliff. He folds over the rim of the turret.

A minute later the castle goes up.

They had wired everything from the cellars to the cliffs along the road. The walls come down on the forward vehicles. The noise brings down the snow. When it is quiet again, there are avalanches across the road above you and below you.

"Galaxy Commander?" says a voice on the radio. "Do we still hold the objective?"

You hold a hole in the ground. It takes a day and a night to dig the column out.
""")
t('l_castle', 'Castle Northwind: The Road Is Gone', 'rescue', """
You are still below the last bend when Ulan's vehicle stops. He has been hanging out of the hatch for a while before anyone notices the bullet hole.

Then the castle goes up. They had wired everything from the cellars to the cliffs along the road. The noise brings down the snow. When it is quiet again, there are avalanches across the road above you and below you.

The defenders wave from the ridge before they disappear behind it.

It takes a day and a night to dig the column out. Two of the crews had only the air inside their tanks.
""")
t('c_burn', 'The City of Tara', 'ceremony', """
*Northwind, 22 February 3134.*

You are back at the DropPort with frost in your gloves. Star Captain Greer has the casualty list. Ulan is the first name on it.

"The Countess is out of the city," he says. "Her army is dispersing into the hills. We could hunt them until summer."

"She wants us to. Terra has never been as empty as it is this month." You look over at the city. Most of the lights are on. "She blew up her own house to hurt me."

"What are your orders for Tara, Galaxy Commander?"
""")
CH_BURN = [('burn', 'Burn it. The Highlanders will be fighting fires while you fly.'), ('spare', 'Leave it standing. The Highlanders may follow you if they want.')]
t('n_burn', 'Tara Burns', 'demolition', """
Greer repeats the order to be sure that he has understood it. Then his Elementals go down the main avenue with flamers.

From the ramp you can see the old quarter behind the Fort. The fire has reached the roofs.

On the way up Murchison bandages a gunner with burned hands. He was born two hundred kilometres from here. He works without looking at you.

"Say it, Bondsman."

"She'll come after you now with whatever she can still put on its feet," he says. "And she won't stop when you've had enough."
""")
t('n_spare', 'The Lights Stay On', 'liftoff', """
Greer looks relieved and hides it badly.

"Star Colonel Marks will call it softness," he says.

"Marks may stay behind and hold the city by himself."

The DropShips lift in the evening. From the ramp you can see the lit streets of Tara and the first Highlander scouts, who are already coming back along the northern road. They will find their hangars untouched. The Countess can have her regiment on its feet in a week.
""")
t('n_saffel', 'Saffel: The Solar Sail', 'circlefight', """
*Saffel Space Station Three, 28 February 3134.*

The JumpShip *Akela* needs a week to recharge by sail, which is a week too long. So you had her drift towards the station with the sail in shreds, as if she were in distress. The station opened its locks. Now it is yours.

Star Colonel Dorn has a grievance. He tells you so in the control room, over the bodies.

"You risked the *Akela* for a trick," he says. "On Northwind you threw away good warriors for a castle."

An hour later the two of you stand in the circle in a cargo hold. Dorn is the best unarmed fighter among your Star Colonels. He is not clever enough to have thought of this himself. Marks is watching from the front row.

It ends with Dorn on his knees and a silk scarf around his neck. You are holding both ends.
""")
t('c_dorn', 'Saffel: The Scarf', 'circlefight', """
Dorn has stopped pulling at the silk. His hand is flat on the deck. He could be reaching for your ankle. He could also be giving up.

"Whoever put you up to this would have killed you the day after," you say into his ear.

He makes a sound that may be a yes.
""")
CH_DORN = [('kill', 'Finish it. A grievance ends with one of you.'), ('spare', 'Let go. Dorn owes you his life and his warriors.')]
t('n_dorn_kill', 'Saffel: The Knife', 'rescue', """
You do not hurry. When you let go of the scarf, Dorn stays where he is.

You have barely turned round when Marks steps into the ring. He has a knife in his hand, which no custom of the Clans allows him.

"Are you no longer ready to play?" he asks.

The blade opens your stomach from one side to the other before you get him to the floor. Then you lean on his hand until the knife is inside him.

"Anyone else?" you shout at the Star Colonels.

Murchison is the only one who comes forward. "You can fall down now," he says. He sews you up in the *Fenrir*. In twelve days, he says, you may stand. He does not recommend cockpits.
""")
t('n_dorn_spare', 'Saffel: The Knife', 'rescue', """
You let go. Dorn falls forward on his hands and coughs.

Marks is in the ring before you have straightened up. He has a knife, which no custom of the Clans allows him. The blade opens your stomach from one side to the other. He has pulled back for the second cut when Dorn gets hold of his ankle.

It is enough. You fall on Marks with your whole weight and the knife between you.

"Anyone else?" you shout at the Star Colonels.

"Neg," says Dorn from the floor, in what is left of his voice.

Murchison sews you up in the *Fenrir*. In twelve days, he says, you may stand. He does not recommend cockpits.
""")

# ---- Act 4: Belgorod
t('b_mud', 'Terra: Belgorod', 'liftoff', """
*Belgorod, Terra, 5 April 3134.*

"People of Terra," you said on all frequencies. "We are the Steel Wolves. We have come to take back what should have been ours."

Tara Campbell answered within the minute. She offered you a duel on the plain outside the DropPort. You told her to bring her army.

This morning she has already fought one duel. Ezekiel Crow was waiting for her on the field in his *Blade*. She took it apart with the axe.

{burnMud}

The ground was hard at sunrise. Now the frost is coming out of it. "Tracks and wheels are bogging down," reports Greer.

"Then send the hovers round the flanks. The 'Mechs go straight ahead."
""")
t('w_mud', 'Belgorod: The Line Moves', 'fight', """
The Highlanders have the same mud under their tracks as you. Their tanks stand in it like fence posts, while your hovercraft meet behind them.

You have not been this happy since you left Arc-Royal. The *Ryoken II* pulls each foot out of the ground with a noise you can hear through the cockpit glass.

"Unknown DropShips landing in the south," says Greer. "They are neither ours nor theirs."

"How many?"

"Enough for a battalion. They have a *Jupiter* with them."

You have seen a *Jupiter* before, north of Tara, at breakfast.
""")
t('l_mud', 'Belgorod: The Line Stands', 'demolition', """
The attack stops where the frost has come out of the ground. The Highlanders have found the only dry ridge on the plain and put their guns on it. Each hour brings them another company from Belgorod.

Under the bandage your stomach is wet. You keep that to yourself.

"Unknown DropShips landing in the south," says Greer. "They are neither ours nor theirs."

"How many?"

"Enough for a battalion. They have a *Jupiter* with them."

You have seen a *Jupiter* before, north of Tara, at breakfast.
""")
t('b_ships', 'Belgorod: The DropShips', 'guard', """
*Belgorod, noon.*

The *Jupiter* belongs to One-Eyed Jack Farrell. On Northwind he stood aside because Crow told him to. Today his contract says something else. His hovercraft are not heading for the front. They have turned towards your DropShips.

{bannShips}

{dornShips}

"If he gets among the ships, we walk home," says Greer.

You turn the *Ryoken II* round. The stitches pull. "Command Star to me. Everyone who can still move, back to the landing field."
""")
t('w_ships', 'Belgorod: Farrell Goes Home', 'postbattle', """
Farrell calls you on an open channel. In the background somebody is shouting about a coolant line.

"I was paid to try, ma'am," he says. "I've tried."

His hovercraft pull back to the south. The ships have scorch marks on their hulls, but every engine starts.

Murchison climbs up the ladder of your 'Mech with a bag over his shoulder. He puts six new stitches in while you sit in the hatch.

"This is where I'm supposed to say you're done for the day," he says.

"The Countess is still out there."

"Aye. So I brought the strong thread."
""")
t('l_ships', 'Belgorod: Fire on the Landing Field', 'demolition', """
Farrell's hovercraft drive between the landing legs and shoot at whatever is open. One DropShip burns. The others close their ramps, with half their ground crews outside.

"He is not leaving," says Greer. "He is waiting for the Countess to come to him."

Murchison climbs up the ladder of your 'Mech with a bag over his shoulder. The bandage has soaked through. He puts in new stitches while you sit in the hatch.

"You've a pint less in you than you should have," he says. "I'm telling you that as your medic."

"What do you tell me as a Northwinder?"

He ties off the thread. "That she's coming over that rise with everything she's got."
""")
t('b_countess', 'Belgorod: The Countess of Northwind', 'fight', """
*Belgorod, late afternoon.*

It has begun to drizzle. The *Hatchetman* comes over the rise with a *Pack Hunter* at its side. That is Captain Tara Bishop, who has been shooting your tank destroyers all day.

"Galaxy Commander," says Tara Campbell. "You wanted my army. You've had most of it."

"I wanted you, Countess."

{burnCountess}

{shipsCountess}

Behind her the road runs west to Geneva. It is empty.
""")
t('w_end', 'The Road to Geneva', 'ceremony', """
*Belgorod, the evening of 5 April 3134.*

The *Hatchetman* lies on its side in the mud. Tara Campbell has climbed out by herself. She hands you her pistol with the grip first.

"It's still a long way to Geneva," she says.

"The road is open."

A shuttle sets down between the wrecks. The man who gets out of it wears the grey of Clan Wolf. He has been in the Republic since the HPG network failed, with an authority from Khan Seth Ward in his coat.

"The Khan will hear of this day in a few weeks," he says. "I may speak for him until then. You were born among the Abjured, on Arc-Royal. That is why Clan Wolf had no place for you."

"I know where I was born."

"You have beaten the defenders of Terra in open battle, by batchall. The Khan will count that as your Trial. Clan Wolf recognises you, Anastasia Kerensky. You are a Wolf of the Clan. Your Bloodname stands."

He salutes you. Behind him Greer's crews are hosing the mud off the *Ryoken II*.
""")
t('l_end', 'Safe Passage', 'rescue', """
*Belgorod, the evening of 5 April 3134.*

The wound opens for the last time when you climb down from the *Ryoken II*. You get as far as the map table. Murchison catches you before your head hits the edge.

When you come round, he has both hands in your stomach. "Lie still. I've decided you're going to live."

"Did I ask you?"

"No, ma'am."

Outside, somebody is reading a message aloud. Tara Campbell offers the Steel Wolves safe passage off Terra. They may take their wounded and their ships. Greer wants to know what he should answer.

You look at the cord on Murchison's wrist and ask for a knife. "Cut it. You are a Wolf Lancer now, if you want that." Then you turn to Greer. "Tell the Countess that we accept."

The last DropShip leaves Belgorod before midnight. Tara Campbell stands at the edge of the field until it is out of sight.
""")
V={
 'burnMud':{'burn':'She came to Terra with what she could pull out of the ashes of Tara. It is fewer than you expected. Some of their tanks still smell of the fire.','spare':'Her regiment is complete. You left the hangars standing on Northwind, so she had something to bring.'},
 'bannShips':{'refuse':'"Bannson offered me those guns in November," you say. "Now I know where they went."','accept':'"He asked me how we land," you say. "In Fort Barrett, over a beer. I told him."'},
 'dornShips':{'kill':'Two companies of tired infantry are guarding the field.','spare':'Star Colonel Dorn is guarding the field. His voice never came back, so he taps his microphone twice to show that he has heard you.'},
 'burnCountess':{'burn':'"You burned my city," she says. "I\'m not taking your surrender today."','spare':'"You left my city standing," she says. "I\'ll remember that when you ask for terms."'},
 'shipsCountess':{'win':'Your DropShips are safe behind you. Farrell has gone.','loss':'In the south, Farrell\'s *Jupiter* has turned towards the sound of the guns. His hovercraft are far ahead of it.'}}
