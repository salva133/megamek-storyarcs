# Writing story arcs for MekHQ 0.51.01.17

## How MekHQ finds an arc

MekHQ looks through the folders directly below `data/storyarcs` and `userdata/storyarcs`. A folder without `storyArc.xml` is skipped. An arc that lies in both places appears twice on the start screen.

`storyArc.xml` holds the story, `initCampaign.cpnx.gz` the start campaign. A running campaign keeps the version of the story it was started with.

## Traps

- `<mission type="mekhq.campaign.mission.Mission">` is no longer read, so an arc that uses it stops working. All arcs here hold their battles in one `ShellContract` instead.
- Contracts that the arc adds later do not reliably survive saving and loading. The contract therefore exists from the start.
- Changing the status of a person inside a `PersonStatusStoryPoint` crashes MekHQ. Use a `CheckPersonStatusStoryPoint` in the chain.
- A person without a home planet (`planetId`) cannot be recruited. MekHQ throws a NullPointerException and the story stops.
- Story triggers cannot set family ties, the commander flag or the Manei Domini rank. They cannot hand over a damaged ship or assign a crew either.
- If the commander falls, the person flagged as second in command takes over.
- A squad of battle armour with an empty suit cannot deploy.
- The skill is now called `Tactics/Any`.
- `<immortal>true</immortal>` on a person prevents random deaths between the scenes. Death in battle stays possible.
- Random opponents are drawn again at each battle and may be slow. Units that must arrive on a certain turn are fixed `<entities>` of the bot force. The arrival turn is 25 divided by the slowest speed.
- Person ids change whenever a start campaign is built with `Builder.java`. Run the generator afterwards, because it reads the ids from the campaign.
