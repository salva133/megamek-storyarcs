# Story texts. fam() lines depend on the owner's decision about the relatives.
T = {}
def t(k, title, who, img, body): T[k] = dict(title=title, who=who, img=img, body=body.strip())

t('intro', 'January 3077', 'varga', 'liftoff', """
*Aboard the DropShip Penitent Road, 10 January 3077.*

The Coalition crossed the borders of the Blake Protectorate today. The 45th Shadow Division hears of it at half strength, because four years after Benjamin there are still more bunks than people.

A Choir has no DropShip of its own, so the division has lent you the *Penitent Road* together with her crew. Adept Ilse Varga, who has flown her for eleven years, meets you at the ramp with a fuel slip in her hand.

"Sign here. It says you'll give her back the way you got her. You're on the small jobs, the ones the division can't send a division to. I land you and pick up what's left. If I say the engines are hot, you've got ten minutes."
""")
# ---- Act 1
t('b_towne1', 'Towne: The Yard', 'varga', 'convoy', """
*Towne, 12 February 3077.*

Davion recon 'Mechs have come down in the hills above Port Howard. They are heading for a yard the Protectorate denies having, where DropShips are being rebuilt with capital missiles in their cargo bays.

Precentor Arioch speaks from a recording.

"Third Choir. The enemy company on Towne is called the Fox's Teeth, a detached command with permission to improvise. I want them away from the yard before they can photograph it. If they have photographed it, I want the camera."

Varga switches the recording off. "Towne militia says a lance, maybe two. They said the same about the last raid. I was refuelling under fire that day."
""")
t('w_towne1', 'Towne: The Hills Are Clear', 'arioch', 'postbattle', """
The Teeth break off towards the coast and leave two wrecks on the slope. One of the pilots is found with a camera whose memory core has been burned out with a laser pistol.

"They saw enough," says the Precentor over the link from orbit. "Their transmitter was working for four minutes before you reached it. The yard will be moved. Your ship is to stay on Towne until the last hull is gone."

That will take the yard two months.
""")
t('l_towne1', 'Towne: The Teeth Get Through', 'arioch', 'demolition', """
The Fox's Teeth run straight past you into the valley. They photograph the slipways and set fire to the crane on the way out. By the next morning the pictures are on their way to Robinson.

"I have read your report," says the Precentor over the link from orbit. "The yard has to be moved. You will stay on Towne and cover the work, which would have been unnecessary. I do not intend to mention it again."

The yard needs two months to load its hulls.
""")
t('b_towne2', 'Towne: The Last Hulls', 'varga', 'guard', """
*Towne, 14 April 3077.*

The Davion fleet has been shelling Castle Brian for a week. Two Pocket WarShips still stand on their slips in the valley with their drives half connected. The yard crew has asked for one more night.

"They can have till five," says Varga. "I've got forty welders in my 'Mech bay sleeping on ammunition. The Armored Cavalry's coming up the coast road. They've stopped sending scouts, so they know where we are. You keep them off the slips. Once both hulls are up, I come down on the beacon and pick you up."
""")
t('w_towne2', 'Towne: Both Hulls Away', 'varga', 'liftoff', """
The second hull lifts at twenty to five on three of its four drives while your 'Mechs are still trading shots across the coast road. Varga lands in the smoke it leaves behind.

"Get in, get in. Watch the ramp, it's wet."

Towne surrenders three days later. The Fox's Teeth leave the planet on the same day. By then the story of their raid has been in every newspaper of the Federated Suns.
""")
t('l_towne2', 'Towne: One Hull Burns', 'varga', 'demolition', """
The cavalry reaches the slips at half past three. The first hull gets away. The second is still chained down when a gauss slug goes through its propellant tank and burns out the valley from one end to the other.

Varga picks you up from a gravel pit nine kilometres to the west.

"I've got twelve welders," she says and pulls the ramp lever. "Strap in."

Towne surrenders three days later.
""")
t('b_quentin1', 'Quentin: Reinforcements', 'arioch', 'liftoff', """
*Quentin, 26 May 3077.*

The fleet that brings fresh Level IIs to the 47th Shadow Division also carries the *Penitent Road*. Kanrei Minamoto's troops have been stuck on Quentin since spring. They hold the cities by day.

"The 47th is commanded well and is not mine," says the Precentor. "I am lending you until the fleet goes home. A Combine regimental command post stands on a ridge outside the capital, protected by troops who have been told the Manei Domini are all on the other continent. The post is yours. You leave with the fleet, because I need you elsewhere in the autumn."

The air on Quentin burns in the lungs. Your troopers check each other's seals before the ramp goes down.
""")
t('w_quentin1', 'Quentin: The Ridge', 'varga', 'fight', """
By midnight the command post is a row of burning trucks. A tai-sa of the Dieron Regulars surrenders in his undershirt and a breathing mask. He asks your troopers to let the cooks go, which they do.

"Officers from the 47th want to know who you are," Varga says when you are back aboard. "I told them third Choir of the 45th. They said there isn't a 45th."

The Combine needs three weeks to set up a new command post, this time in a cellar.
""")
t('l_quentin1', 'Quentin: They Were Waiting', 'varga', 'postbattle', """
The trucks on the ridge turn out to be empty. The Regulars have dug in behind them, because a prisoner from the 47th talked the week before.

"Forty minutes," says Varga, who has kept the engines warm through all of it. "I've done shorter."

The 47th sends its regrets by courier and asks whether you could try again on Thursday. The Precentor answers for you.
""")
t('b_quentin2', 'Quentin: The Stragglers', 'varga', 'rescue', """
*Quentin, 20 July 3077.*

Clan Nova Cat's Tau Galaxy and the First Sword of Light have closed the pincers around the 47th outside the capital. A WarShip has fought its way into orbit to take off whoever can still reach a landing zone.

"We were six hours from the jump point," says Varga. "Then the Precentor calls. He says turn round. The 47th has maybe a Level III still walking, coming down a dry riverbed with the Sword right behind. You're to stand in the riverbed."

She has written the lift-off window on the back of her glove.
""")
t('w_quentin2', 'Quentin: Up from the Riverbed', 'arioch', 'rescue', """
The 'Mechs of the 47th come up the riverbed between your positions, one behind the other. Most of them are missing something. The last is carrying a squad of battle armour whose suits have run out of power, two men on each shoulder.

"Their commander has asked me to thank you," says the Precentor. "The 47th will be rebuilt."

The Combine declares victory on Quentin.
""")
t('l_quentin2', 'Quentin: The Riverbed Is Cut', 'arioch', 'postbattle', """
The Sword of Light comes over the eastern bank instead of along the bed. That splits the column. Seven 'Mechs of the 47th reach the landing zone. The others turn around to give those seven the time.

"Seven are enough to rebuild on," says the Precentor. "Their commander has asked me who stood in the riverbed. I gave him your name."

The Combine declares victory on Quentin.
""")
t('b_dieron', 'Dieron: The Relay', 'arioch', 'guardduty', """
*Dieron, 20 October 3077.*

Two WarShips of Clan Ghost Bear jumped in on the eighth together with the Combine fleet. Since then several divisions of the Militia have been losing the planet street by street.

"There is a relay station in the mountains that holds the movement orders of every division between here and Terra," says the Precentor. "Its garrison has stopped answering. I assume it is dead. The Bears are on the way there. They want the building whole. Blow it up and come out on the northern side."
""")
t('w_dieron', 'Dieron: Nothing Left to Read', 'varga', 'demolition', """
The relay goes up in two stages, first the generator hall and then the archive. A Ghost Bear star captain opens a channel afterwards to ask for the name of your unit, since he would like to record who burned a perfectly good prize.

"You gave it to him?" asks Varga. "Well. He'll be looking for us then."

Dieron falls before Christmas.
""")
t('l_dieron', 'Dieron: The Bears Take the Relay', 'varga', 'postbattle', """
The Bears hold the building with a point of Elementals in every stairwell. Your charges bring down the generator hall, but the archive stands behind a second wall that was missing from the plans.

"So now they can read our mail," says Varga. "Every division, where it goes and when. He'll want to hear that from you and not from me."

The Precentor passes it on. Within the week eleven divisions have new orders. Dieron falls before Christmas.
""")
t('b_epsilon', 'Epsilon Indi: Dry Ground', 'varga', 'convoy', """
*Epsilon Indi, 22 February 3078.*

The First Sword of Light landed three days ago. Epsilon Indi is a desert with empty seabeds and pre-Star League ruins, where every town lives on what the purification plants pump up. The largest plant lies between you and the enemy.

"I've got the division's reserve fuel down here in six tankers," says Varga. "I need till dark to get them aboard. The Sword's coming across the seabed. You stop them short of the plant, or behind it, I don't care. No. I do care, there's a town on that pipe. Short of it, if you can."
""")
t('w_epsilon', 'Epsilon Indi: Six Tankers', 'varga', 'convoy', """
The Sword of Light halts at the edge of the seabed and goes around the plant during the night. By then the tankers are aboard.

Two days later artillery hits the same plant from the other side. The chemicals in its basins drain into the only aquifer on the continent. Varga reads the report out in the galley and puts it into the recycler.

"New Home next," she says. "The whole division. He's coming himself."
""")
t('l_epsilon', 'Epsilon Indi: Three Tankers', 'varga', 'demolition', """
The fighting rolls over the plant within the hour. A basin breaks and runs into the aquifer. Three tankers make it up the ramp. Varga leaves the other three standing with the keys in them, so that the town can at least drive away.

"That's their water," she says.

There is a message from the Precentor on the console when you get to the bridge. The whole division is gathering for New Home.
""")

# ---- Act 2
t('b_nh1', 'New Home: The Northern Gate', 'arioch', 'liftoff', """
*Above New Home, 12 April 3078.*

The JumpShips come out so close to the planet that two of them break apart. The 43rd has been fighting Devlin Stone down there for a month. The 45th and the 47th now land behind him.

For the first time in five years Precentor Arioch speaks to the whole division at once. The Archangel stands in the next bay with its canopy open.

"Stone is sitting in the ruins of an old Star League base with the regiment he calls his Lament. He came here for one weakened division, but he has got three. Third Choir, you have the northern gate. I will be at the southern one. Whoever reaches him first may keep his hat."
""")
t('w_nh1', 'New Home: Inside the Wall', 'arioch', 'fight', """
You break through the northern gate and get as far as the old motor pool. The Lament pulls back into the bunkers underneath. From then on both sides fight over stairs.

The siege lasts for more than a week. You sleep in shifts under your machines. Once the Precentor walks past your position on foot, with an officer of the 47th, and stops to look at the holes in your lead 'Mech.

"Have that welded before Sunday. We are nearly through."
""")
t('l_nh1', 'New Home: Outside the Wall', 'arioch', 'postbattle', """
The gate is standing open when you get there, because the Lament has mined the road behind it. You end the day in the drainage ditch where you started.

The Precentor breaks in from the south that evening. For more than a week from then on both sides fight in the bunkers, over stairs.

"You held their reserve at the gate," the Precentor tells you afterwards. "I would have preferred the gate. Have your machines welded before Sunday. We are nearly through."
""")
t('b_nh2', 'New Home: 26 April', 'varga', 'demolition', """
*New Home, 26 April 3078.*

Shortly after dawn the Nova Cat WarShip *Promise* lets our *Lioness* tear her open so that she can stay over the battlefield. She empties her naval batteries into the 47th Shadow Division. Where its camp was, the ground is still too bright to look at.

"Are you there? Is anybody," says Varga on the open channel, then finds yours. "Good. The 47th is gone. The Precentor's channel is dead, I've tried it on all of them. Stone's coming out of the bunkers with everything he has. There's more landing from the east. Hold the motor pool until I've found a place to put down. I'm not leaving you in there. I've got a planet full of people who want to shoot me down, so give me some hours."
""")
t('w_nh2', 'New Home: The Motor Pool Holds', 'varga', 'fight', """
The Lament comes across the parade ground four times. In the pauses your troopers drag power cells out of dead suits and plug them into the living ones.

After dark they find a headless Archangel by the southern gate. The left arm carries the marks of the Precentor's command Level II. The cockpit is gone.

"I've got a field," says Varga at two in the morning. "Fourteen kilometres north, past the housing blocks. It's bad. It's all I've got."
""")
t('l_nh2', 'New Home: Pushed Out', 'varga', 'postbattle', """
The Lament takes the motor pool before noon. You go through the wall of the ration store and fight on from one housing block to the next, with whoever joins you from the 43rd and out of the ruins of the division staff.

Someone from that staff saw the Precentor's Archangel fall at the southern gate. Someone else saw it get up.

"I've got a field," says Varga at two in the morning. "You're halfway there already, if that helps. North, past the housing blocks. It's bad. It's all I've got."
""")
t('b_nh3', 'New Home: The Field', 'varga', 'rescue', """
*New Home, 27 April 3078.*

People will later call it the Week of Fire, although the worst of it takes twenty-nine hours. You are somewhere in the last of them. Between your position and the landing field stand the Second FedSuns Armored Cavalry and what is left of the Ryuken-roku.

"I'm down," says Varga. "I've got people at the ramp with stretchers. {FAM_NH3}You only have to come north. Don't stop for the wrecks or for me if I'm shouting, just come."

A transport full of wounded from all three divisions follows you with its lights off.
""")
t('w_nh3', 'New Home: Lift-off', 'varga', 'liftoff', """
The *Penitent Road* takes off with the ramp still closing and loses half of her landing gear to a missile above the housing blocks. On the way up the cabin crew lay the wounded down in the corridors and between the feet of your 'Mechs.

{FAM_OUT}Behind you the 43rd, the 45th and the 47th have ceased to exist as divisions. Some holdouts go into the Great Spine Mountains and will fight there for almost another year. Ten Militia soldiers of the New Home garrison are aboard as well. Their Precentor is a stout man called Tomas Reyle, who apologises to everyone he has to climb over.
""")
t('l_nh3', 'New Home: Those Who Made It', 'varga', 'liftoff', """
Varga waits eleven minutes longer than she can afford. The transport with the wounded burns out on the last crossroads before the field. Whoever could walk is pulled aboard over the edge of the ramp, while the Ryuken shoot the landing gear to pieces under the hull.

{FAM_OUT}Behind you the 43rd, the 45th and the 47th have ceased to exist as divisions. Some holdouts go into the Great Spine Mountains and will fight there for almost another year. Ten Militia soldiers of the New Home garrison are aboard as well. Their Precentor is a stout man called Tomas Reyle, who has burned both hands on the transport's door.
""")
t('n_ship', "Whose Ship Is This", 'varga', 'repairs', """
Varga comes into the galley with the fuel slip you signed in January of last year and lays it on the table next to the teapot.

"I've got a problem with this. It says you'll give her back to the division, but there's no division to give her to. So I suppose she's yours. I'd have washed her first. Half the landing gear is gone. Bay seven has a hole you could put a dog through. The port drive runs when it feels like it, I've stopped arguing with it. She'll fly. I just wouldn't invite anybody."

The nine people of her crew have already voted. They are staying with the ship.

(The *Penitent Road* now stands in your hangar as a Union (3055). Varga and her crew are in your personnel list, so you can assign them to the ship there. MekHQ can only hand a ship over intact, which is why her damage exists in the story alone. She may also stay in the hangar uncrewed, because no battle needs her.)
""")
t('b_name', 'What Is Left', 'varga', 'repairs', """
At the jump point somebody has painted over the 45th's emblem on the 'Mech bay door. The paint is still wet. The survivors stand in front of it with bowls of rice. Since New Home the number means only the people in this bay.

"I need something for the port log," says Varga. "Third Choir of what?"

There are several suggestions.
""")
t('c_name', 'The Name on the Door', None, 'repairs', """
*Which name goes on the door?*
""")
CH_NAME = [('ash', 'The Choir of Ash. It has been on the locker door since Benjamin, so it may as well go on the big one.', 'Choir of Ash'),
           ('remnant', "Arioch's Remnant. Until somebody shows us a body, the Precentor is still in command.", 'Remnant'),
           ('spine', 'The Choir of the Spine, after the mountains where the others are still fighting.', 'Choir of the Spine'),
           ('hour', 'The Twenty-Ninth Hour. That is when the ship lifted.', 'Twenty-Ninth Hour'),
           ('third', 'We are the Third Choir. Paint the number back on.', 'Third Choir')]
t('n_named', 'The Port Log', 'varga', 'repairs', """
"The {unitName}," Varga repeats and writes it down. "They never read it anyway."

She has plotted a course for Gibson. The Word has held that planet for ten years. Two Shadow Divisions are stationed there, along with the Master's own staff. Varga has heard about warm showers. The trip takes until autumn, since three of the recharge stations on the way have changed hands. She will not use the other two.

(From here on the story uses the name you picked. MekHQ cannot rename a unit from inside a story, so change the campaign name and the names in the TO&E yourself if you want them to match.)
""")

# ---- Act 3
t('b_militia', 'Reyle Asks', 'reyle', 'guardduty', """
*Aboard the Penitent Road, June 3078.*

Precentor Reyle has shaved for the occasion. His ten men are waiting outside the door and pretend that they are not.

"I wanted to ask what happens to us. We're no Domini, we know that. I ran a customs post before the war. But we can carry a rifle. Lenz can cook. And going home isn't, well, it's New Home, isn't it. So if there's room. If there isn't, there's a League port in three weeks. We'd need a letter saying we were never here."
""")
t('c_militia', "Reyle's Men", 'reyle', 'guardduty', """
Reyle is waiting for your answer. *What happens to his men?*
""")
CH_MIL = [('stay', 'Keep them aboard as ship guards.', "Reyle's men guard the ramp."),
          ('port', 'Put them ashore at the League port, with papers and a month of pay.', "Two of your troopers guard the ramp, as they have since Reyle's men went ashore.")]
t('n_mil_stay', 'Eleven More for Breakfast', 'reyle', 'guardduty', """
"Thank you," says Reyle. "Really. We'll stay out of the way. Where is the way?"

They get the forward hold and the watch at the ramp. They will not appear in your personnel list. If you want infantry of your own on the field, hire it through the campaign as usual.

Lenz turns out to know four dishes, all of them with beans.
""")
t('n_mil_port', 'A Letter', 'reyle', 'convoy', """
Varga writes eleven discharge papers from a shipping company that went bankrupt in 3069. Reyle reads his twice. Then he shakes hands with everybody in the corridor, including two troopers in full battle armour.

"If anybody asks, I've been in tractors," he says. "I do know a bit about tractors."

They walk down the ramp at the League port one behind the other, ten paces apart, as they have agreed. Lenz has left his recipe for beans in the galley.
""")
t('b_molokai', 'Molokai: Spare Parts', 'varga', 'convoy', """
*Molokai, 16 September 3078.*

Molokai was ours until May. When the Principality of Regulus landed, the local commanders opened the gates for it.

"We're out of armour plate," says Varga. "I've got you standing down there with ship's hull welded on, it's embarrassing. Now. Regulus runs a supply column from the port to its garrison every Tuesday. Myomer and plate, all of it stolen from our own depot. The escort's Regulan Hussars, who've had a quiet summer. We need about a third of it to get to Gibson in one piece."
""")
t('w_molokai', 'Molokai: Crates in the Corridor', 'varga', 'repairs', """
The Hussars had parked half their escort in the shade. By evening the crates are stacked in the corridors so high that everybody has to walk sideways.

In one of them, between two shoulder actuators, lies a sheaf of Regulan loading orders. They list shipping space for four regiments, extra hull shielding and an unusual number of naval warheads. The destination has been blacked out with a marker pen. Varga holds the sheet against the lamp until the letters show.

It says Gibson. The loading date is in November.
""")
t('l_molokai', 'Molokai: An Expensive Tuesday', 'varga', 'postbattle', """
The Hussars have not had a quiet summer after all. Your troopers get away with two trucks. One is full of tents.

In the other, between boxes of field rations, lies a sheaf of Regulan loading orders. They list shipping space for four regiments, extra hull shielding and an unusual number of naval warheads. The destination has been blacked out with a marker pen. Varga holds the sheet against the lamp until the letters show.

It says Gibson. The loading date is in November.
""")
t('b_gibson1', 'Gibson: The Plain', 'varga', 'demolition', """
*Gibson, 5 January 3079.*

You have been here for three months. The showers were warm. Precentor Apollyon's staff thanked you for the loading orders and asked how reliable Varga's lamp was.

The Regulan fleet has been overhead since 21 December. On Christmas Day it started with the cities. According to an intercepted order its regiments, who landed this morning, are to take no prisoners.

"I've got the ship in a quarry under camouflage nets. One of the nets is on fire," says Varga. "Gibson's staff wants the {unitName} on the plain to slow the first wave. I'd do it, honestly. I can't start while they've got a landing zone right under my flight path."
""")
t('w_gibson1', 'Gibson: Two Days', 'varga', 'fight', """
The first wave digs in where it landed and waits for the second. That gives the 52nd Shadow Division two days to pull out of the burning suburbs.

On the second day a Regulan company reads out names on the open channel. They belong to the people of a town the Word occupied in 3071. It takes all morning.

"I can turn that off," says Varga.
""")
t('l_gibson1', 'Gibson: The Plain Is Lost', 'varga', 'postbattle', """
The Hussars go through the plain by midday. They shoot everything that wears a Broadsword, including the machines that have already shut down.

At night one of their companies reads out names on the open channel. They belong to the people of a town the Word occupied in 3071. It takes until morning.

"I can turn that off," says Varga.
""")
t('b_gibson2', 'Gibson: Outside Portent', 'varga', 'rescue', """
*Gibson, 26 January 3079.*

The 41st and the 52nd are dying north of Portent. On the radio they say that the Master has left the planet. The staff bunker where Apollyon had his quarters has been answering with a dial tone since Friday.

"We go today," says Varga. "Half the city's on the road already. I've got the quarry gate open. You come out along the suburbs and keep going until you see me. {FAM_GIB}There's Hussars in front of you and behind you. The ones behind are slower, I think. They were slower yesterday."
""")
t('w_gibson2', 'Gibson: Above the Smoke', 'varga', 'liftoff', """
Varga flies the first forty kilometres below the ridge line, so low that the ship brings down a power line. Two freighters with survivors of the 52nd follow her out. One of them reaches the jump point.

Resistance on Gibson ends on 23 February. The Regulans announce that Apollyon is dead. They have a jawbone.

"He talked to me once," says Varga. "Asked me if I'd ever thought about having the hands done. I said I need them for the ship."
""")
t('l_gibson2', 'Gibson: Out Through the Smoke', 'varga', 'demolition', """
Varga does not wait for you in the quarry. She comes to get you, lands across a four-lane road and takes two hits in the starboard landing gear. The hatch of the forward hold will never close properly again.

Resistance on Gibson ends on 23 February. The Regulans announce that Apollyon is dead. They have a jawbone.

"He talked to me once," says Varga. "Asked me if I'd ever thought about having the hands done. I said I need them for the ship."
""")

# ---- Interlude
t('b_halles', 'Les Halles: Under Orders', 'varga', 'fight', """
*Les Halles, 14 March 3079.*

What is left of the Word's fleet has crippled the only WarShip Oriente owns. Now it is raiding three worlds of the Duchy at once. Someone on one of the flagships still has a list with your transponder code on it.

"I've been told to report," says Varga. "By a Precentor I've never heard of. They want the {unitName} to go through a Fusilier depot here while two divisions do the same on Jouques. In return we get to fill the tanks. I'd listen to him, only this once. We've got fuel for one jump. I'd like it to be somewhere nice."
""")
t('w_halles', 'Les Halles: Full Tanks', 'varga', 'convoy', """
The depot yields plate, two fusion engines and a pallet of Oriente brandy, which vanishes between the hangar and the ramp.

A week later the pictures from Jouques arrive. The two divisions have covered their withdrawal with nuclear weapons on three cities. Varga's unknown Precentor calls again to announce the next target.

She lets him finish. Then she pulls the transponder out of its rack and puts it into the airlock.
""")
t('l_halles', 'Les Halles: Half a Tank', 'varga', 'postbattle', """
The Fusiliers have been expecting somebody. You burn two hangars and leave under fire with a single tanker.

A week later the pictures from Jouques arrive. The two divisions there have covered their withdrawal with nuclear weapons on three cities. Varga's unknown Precentor calls again to announce the next target and to complain about Les Halles.

She lets him finish. Then she pulls the transponder out of its rack and puts it into the airlock.
""")
t('b_bounty', 'A Price on the Door', 'varga', 'guardduty', """
*An abandoned mine near the old League border, November 3079.*

You have been hiding here since the summer. In the village below they think you are surveyors. {vossLine}

"Somebody in the village can read," says Varga. She has a printed notice with her, folded into eight. The Coalition offers money for each member of the Manei Domini. A 'Mech pilot is worth as much as a farm. "There are four DropShips parked behind the hill since this morning, no colours. They've sent a boy up to ask if we'd come out quietly. I gave him some chocolate. He says there's a lot of them."
""")
t('w_bounty', 'The Mine', 'varga', 'postbattle', """
The hunters came from three different companies who had not agreed on how to divide the money. When the first of them falls back, the second takes his place in the line. The third drives home.

{militiaLine} The boy comes up again in the evening to ask whether there is any more chocolate. He has also been told to ask, politely, when you are leaving.

You leave the same night.
""")
t('l_bounty', 'Out the Back', 'varga', 'convoy', """
The hunters collapse the main gallery. You get out through the ventilation shaft of the eastern field, 'Mechs first, with the coolant from the ruptured lines freezing on the steps.

{militiaLine} Varga has lifted the ship over the hill in the dark and put it down in a beet field. The farmer stands beside it with a lamp and wants compensation. She gives him the fuel money for the week.

You are gone before it gets light.
""")
t('b_border', 'The Wrong Colours', 'varga', 'guard', """
*The Lyran border, 26 June 3080.*

All along the frontier between the Lyran Alliance and the old League, raiders in the colours of the 30th Division have come down in the same night. Their officers do not know who gave the order either. One of them has recognised the ship and asks for help over the radio, a Militia captain with a cold.

"He's got two hundred men in an ammunition works with Lyran Regulars all round," says Varga. "He says they were promised a WarShip. I've heard that one. We could open the ring for an hour. Or we were never here, but you've already got your gloves on, I see."
""")
t('w_border', 'An Hour', 'varga', 'rescue', """
The ring stays open for seventy minutes. The 30th comes out in delivery vans, on bicycles and in one captured Lyran ambulance whose crew they send back afterwards with the wounded of the other side.

The captain with the cold shakes your hand. He asks where the Master is now. You have heard Circinus. He has heard Circinus as well, from somebody who had it from you.
""")
t('l_border', 'Twenty Minutes', 'varga', 'demolition', """
The Regulars close the ring again after twenty minutes. A few dozen men of the 30th get out through the gap. The captain with the cold is not among them. He stays on the radio until the works blow up and gives the positions of the Lyran guns, one after the other.

A sergeant asks you where the Master is now. You have heard Circinus.
""")
t('b_andiron', 'Andiron', 'berith', 'ceremony', """
*Above Andiron, Circinus Federation, 30 November 3080.*

The rumours were right about Circinus. The 49th Shadow Division has taken you in and painted its number over your door. Specter Precentor Berith commands it, the last of the Domini leaders whose voice everybody knows. He gives his orders standing.

"The capital, the spaceport and the water purifiers. From orbit, all three. I will not discuss reasons with you, filii, they are not mine to give. The {unitName} lands at the spaceport beforehand and keeps the federation's garrison from evacuating its machines. The road from the city runs through your position. There will be Frails on it. The road is to be closed."

He waits for your answer, which few commanders of the 49th have ever seen him do.
""")
t('c_andiron', 'The Road from the City', 'berith', 'ceremony', """
Berith is waiting. *What do you do about the road?*
""")
CH_AND = [('open', 'Let the people pass.', 'You opened a road at Andiron that I had ordered closed. I have not forgotten it. I am asking you all the same.'),
          ('closed', 'Close it, as ordered.', 'You closed the road at Andiron when I ordered it. That is why I am asking you.')]
t('b_andiron_open', 'Andiron: The Road Stays Open', 'varga', 'convoy', """
"He'll know," says Varga when you tell her. "He's got a processor next to his heart, he's probably known since breakfast. All right. I'll leave my running lights on over the road, so they can see where it goes."

The garrison of the spaceport consists of Black Warriors who have been told that the ships in orbit are on their side. They find out about it when you land.
""")
t('b_andiron_closed', 'Andiron: The Road Is Closed', 'varga', 'convoy', """
Varga confirms the landing vector. Then she keeps silent until you are down.

The garrison of the spaceport consists of Black Warriors who have been told that the ships in orbit are on their side. They find out about it when you land. The first buses from the city are already standing in front of the barrier.
""")
t('w_andiron', 'Andiron: From Orbit', 'berith', 'demolition', """
The garrison is broken when the first shots come down on the capital. You take off through a sky full of dust.

"The machines are destroyed," Berith says in the hangar of the flagship. "Good. {andironBerith}"

The Black Warriors were allies of the Word until this morning. Varga has a cousin who married on Andiron. In December she turns off the ship's beacon in the middle of a refuelling stop and leaves the 49th.
""")
t('l_andiron', 'Andiron: Too Early', 'berith', 'demolition', """
The garrison is still fighting for the spaceport when the first shots come down on the capital. You run for the port side by side with the Black Warriors, who have understood by now.

"Eleven of their machines got away," Berith says in the hangar of the flagship. "{andironBerith}"

The Black Warriors were allies of the Word until this morning. Varga has a cousin who married on Andiron. In December she turns off the ship's beacon in the middle of a refuelling stop and leaves the 49th.
""")
t('b_bryant', 'Bryant: The City of the Sacredot', 'varga', 'guardduty', """
*Bryant, 16 September 3081.*

Circinus has been a cinder since April. The new Republic of the Sphere says that the Jihad is over, although it has published a list.

A man on Bryant sends fugitives on with new faces and clean papers. The last stage of the way is called Devil's Rock.

"I've found him," says Varga. "I've also found a company of Republic troops two streets further on. They're after Berith. Some agent called Damocles has sold them this city, so they'll search every cellar in it. If they get the man with the papers, that's it for everybody behind us. I'd say one good shove and then quickly to the port."
""")
t('w_bryant', 'Bryant: The Man with the Papers', 'varga', 'convoy', """
The Republic troops withdraw across the storm walls. The man with the papers turns out to be a dentist. He has fourteen people in his cellar and takes only cash.

"Devil's Rock, end of October," he says to you. "A ship will be waiting at a pirate point. I can put every one of yours on it, but no 'Mechs. Precentor Berith will be there too. He's paid for the ship, you see. He has something planned for the gentleman who sold me."
""")
t('l_bryant', 'Bryant: What the Dentist Knew', 'varga', 'postbattle', """
The Republic troops search the street house by house. Your troopers carry the man with the papers out through the sewer in a cargo net. He turns out to be a dentist. He had fourteen people in his cellar. Six are with him.

"Devil's Rock, end of October," he says to you when he can speak again. "A ship will be waiting at a pirate point. I can put every one of yours on it, but no 'Mechs. Precentor Berith will be there too. He's paid for the ship, you see. He has something planned for the gentleman who sold me."
""")

# ---- Act 4
t('n_rock', "Devil's Rock", 'varga', 'liftoff', """
*Devil's Rock, 31 October 3081.*

Outside the capital, which is called Charon, a chasm runs through the wastes. The people here have named it the Gateway to Hades. Varga has landed eight kilometres away in a dry lake. {militiaNow}

{FAM_ROCK}Two messages have come in since the landing. The first is from Berith. The second has been sent in the clear, on an old frequency of the 45th, by a captain of the Republic.

"You'd better hear both," says Varga. "I've got fuel for one more start. Where it goes to is up to you. I'm fifty-three, I don't mind which it is. I'd just like to know before dinner."
""")
t('n_berith', 'The First Message', 'berith', 'ceremony', """
Berith is standing in front of his Archangel. The canyon wall behind him glows red.

"Damocles believes that I am here to flee. He is bringing Stone's Trackers and a company of mercenaries. He hates me, so he will come all the way down. The Opacus are lying in the rocks on both sides. I want the {unitName} at the mouth of the canyon to close it behind him.

Afterwards my ship leaves. There is a place in the deep Periphery that is on no Republic map. I offer it to you. {andironPast}"
""")
t('n_corrado', 'The Second Message', 'corrado', 'guard', """
The captain is perhaps twenty-five. She wears the badge of the Republic Freemen and keeps looking at something beside the camera.

"This is Captain Ines Corrado for the unit that used to be the 45th. I'm not authorised to do this, so I'll be quick. I was on New Home. I was in one of the housing blocks, on the wrong side. One of your people, in a black suit, carried my brother down four floors. I still don't know why.

There's a paragraph in the amnesty for those who lay down the Word and testify. It means prison, but no firing squad. If you come out towards our lines with your radios open, I can hold my fire. I can't stop the 49th from shooting at you."
""")
t('c_rock', 'The Gateway to Hades', None, 'mekbay', """
Berith's ambush closes at sunset. The ship at the pirate point leaves at midnight. Corrado's channel stays open until one of the two sides jams it.

The {unitName} is standing in the dry lake with its engines running. *What do you order?*
""")
CH_ROCK = [('stand', 'We stand with Berith at the mouth of the canyon.', None),
           ('ground', 'We leave the machines, take the clean papers and disappear. Break through to the ship.', None),
           ('renounce', 'We lay down the Word. Radios open, towards the Republic lines.', None)]
t('b_stand', 'The Mouth of the Canyon', 'berith', 'guard', """
"Good," says Berith.

Stone's Trackers go down into the canyon at a quarter past five, with Damocles in the lead machine. He is shouting on every channel. The Opacus wait until he is at the bottom.

Stone's Revenants landed an hour ago on the far side of the wastes, along with the Freemen and a battalion of Gannon's Cannons. They are heading for the mouth of the canyon and for you.
""")
t('w_stand', 'Midnight', 'berith', 'liftoff', """
Down in the canyon three machines of the Opacus fire at once. Damocles is dead before his 'Mech hits the ground. You hold the mouth of the canyon until the last of the 49th has passed, in good order and with their wounded.

Berith comes last. He stops his Archangel beside your position.

"I said there was room for you."

Varga follows his ship to the pirate point. Behind it lie seven jumps through systems that have only numbers, after which she writes a planet into the log that is on no Republic map. In the column for the unit she enters the {unitName}. {FAM_STAND_W}
""")
t('l_stand', 'The Canyon Closes', 'berith', 'postbattle', """
Down in the canyon Damocles is already dead when the Revenants break through at its mouth. The 49th withdraws up the northern wall in good order. It no longer comes past you.

"Get to your ship," says Berith over the radio. "That is an order, the last one. I will not repeat it."

Whoever is still able to move reaches the dry lake after midnight. The ship at the pirate point has not waited. Varga takes the {unitName} into the deep Periphery by herself, on half a tank, following a course that Berith's navigator has read to her twice over a bad line. {FAM_STAND_L}
""")
t('b_ground', 'Without the Machines', 'varga', 'convoy', """
"Then we need the port road," says Varga. "The shuttle's on the far side. Twenty seats, so it flies four times. The ship up there takes whoever is on the dentist's list, never mind who paid for it. You take the 'Mechs as far as the fence, get out and walk away from them. I know. I've got to leave my ship standing there as well."

The Republic Freemen have a picket on the road. They came for the battle in the canyon and look in the wrong direction.

"Go through them quick," she says. "Before anybody gets a good look at your faces."
""")
t('w_ground', 'Clean Papers', 'varga', 'convoy', """
The 'Mechs stay behind at the fence with their reactors shut down. Someone has hung the {unitName}'s door panel around the neck of the first one. The shuttle flies four times.

In February 3082 a shipping agency opens on a world of the Republic that is too small for a garrison. The owner is called Ilse Kramer. She has a bad temper and knows a great deal about landing gear. Her employees wear long sleeves in summer. {FAM_GROUND_W}

The dentist sends a bill. It is paid on time.
""")
t('l_ground', 'One Trip', 'varga', 'postbattle', """
The picket turns around too early. The shuttle flies once, with everybody in it who has reached the fence, sitting on each other's knees.

The others go to ground in the wastes. Some of them are found over the following winter by the hunters of the Republic, while others find a way off Devil's Rock on their own. For years afterwards small advertisements appear in the shipping papers of the former Protectorate. They look for members of a choir and give a post-office box.

Ilse Kramer, who owns the box, goes there every Monday. {FAM_GROUND_L}
""")
t('b_renounce', 'Radios Open', 'corrado', 'guard', """
"I hear you," says Corrado. Her voice slips a little. "All right. All right. Come east out of the lake, I'm behind the second ridge. Weapons down when you see my lights."

You have been on the open channel for less than a minute when Berith joins it.

"I heard that, filii."

He sounds almost friendly. The Opacus leave their rocks on the northern side, together with a Level II of the 49th that was meant for the Republic.
""")
t('w_renounce', 'The Second Ridge', 'corrado', 'rescue', """
Behind the second ridge there really are lights. Corrado's company fires over your heads at the machines that follow you.

She wants to know which one of you it was in the housing block. That night there were several of them.

The {unitName} testifies on Terra for five weeks. The names of the cities on Andiron and Jouques are read into the record from your logs. Prison follows, with an end date. Varga gets eighteen months for a forged port log and asks for a cell with a window. {FAM_REN_W}
""")
t('l_renounce', 'Halfway', 'corrado', 'postbattle', """
Most of you die between the lake and the first ridge. The 49th walks through the wrecks afterwards and makes sure. Then Corrado comes over the ridge against her orders with six machines, which makes the 49th withdraw.

She has the survivors carried into her own hospital tent. The guard in front of it faces outwards.

There is a trial on Terra. The witnesses of the {unitName} are heard from their beds. The court gives them prison with an end date. Corrado loses a rank. She visits in the spring and brings her brother along. {FAM_REN_L}
""")

FAM = dict(
  FAM_NH3="{childName}'s up here with me, strapped in, he wants to know which one is you. {civilianName}'s hauling plasma bags. ",
  FAM_OUT="{childName}, who turned four last month, sleeps on the bridge under Varga's jacket. {civilianName} carries water to the wounded until morning. ",
  FAM_GIB="{childName}'s been aboard since last night. {civilianName}'s got him. ",
  FAM_ROCK="{childName} is seven now and has set the table in the galley. Last night he dreamt of a man on fire who gave him a coat. He tells you about it with the forks still in his hand. {civilianName} is burning papers in a bucket on the ramp. ",
  FAM_STAND_W="{childName} wants to know if there are other children there. \"We'll see, {childPet},\" you tell him.",
  FAM_STAND_L="{childName} and {civilianName} are aboard, because Varga had not let either of them off the ship all day.",
  FAM_GROUND_W="{childName} goes to the local school under a new name. {civilianName} does the books.",
  FAM_GROUND_L="{childName} usually goes with her.",
  FAM_REN_W="{civilianName} takes {childName} in. They live two streets from the prison and come on every visiting day.",
  FAM_REN_L="{civilianName} and {childName} got through to the ridge with Varga. They have a room near the hospital.")
