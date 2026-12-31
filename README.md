# MekHQ Story Arcs

Story arcs for [MekHQ](https://megamek.org), the campaign manager of MegaMek. Each arc brings its own start campaign with a finished force. The arcs are made for MekHQ 0.51.01.17.

| Folder | Title | You play | Time | Battles |
|---|---|---|---|---|
| `taurian_lancers` | The Lancers' War | the 1st Taurian Lancers in the Reunification War | 2578-2595 | 10 |
| `canopus_restoration` | The Unlisted Company | a Canopian company in the Arano Restoration | 3025 | 10 |
| `smoke_jaguar` | The Jaguar's Bid | a Smoke Jaguar Trinary in Operation REVIVAL | 3050-3053 | 8 or 11 |
| `young_wolves` | Young Wolves | a Clan Wolf Trinary in the Refusal War | 3057 | depends on your choices |
| `choir_of_ash` | Choir of Ash | a Manei Domini unit of the 45th Shadow Division in the Jihad | 3072-3081 | 24 |
| `the_burned_name` | The Burned Name | the mercenaries of Solheim's Lanterns in the Republic of the Sphere | 3092-3099 | 12 |
| `steel_wolves` | The Road to Belgorod | Anastasia Kerensky and the Steel Wolves | 3133-3134 | 10 |

The Burned Name follows Choir of Ash. You can play it without knowing the first one.

Young Wolves is the arc that ships with MekHQ. This repository holds a repaired version (see Credits).

## Installation

1. Download the repository with Code, Download ZIP.
2. Copy the folders of the arcs you want into `userdata/storyarcs` of your MekHQ folder. Create `storyarcs` if it is missing.
3. Start MekHQ and choose the story arc on the start screen.

MekHQ already has Young Wolves in `data/storyarcs`. To use the repaired version, replace that folder. A MekHQ update brings the original back.

You can also clone the repository as `data/storyarcs`. MekHQ ignores the folders without a story. Keep each arc in one of the two places, otherwise the start screen lists it twice.

A running campaign keeps the version of the story it was started with. An update takes effect in a new campaign.

## Difficulty

The battles are meant to be won comfortably. Random opponents are sized from the Battle Value of the units you deploy, so a weakened force meets fewer of them. A breakthrough battle also counts as won when half of the opponents are destroyed or driven off. Auto Resolve can therefore win it.

## Story trees and lore

`.docs/<arc>/decision_tree.png` shows the battles and decisions of an arc. The trees give away the plot. `lore_notes.md` beside them names the sources and lists what is invented.

The trees are stored with [Git LFS](https://git-lfs.com). If a clone was made without it, the PNG files are short text files until you run `git lfs install` and `git lfs pull`. The arcs work without Git LFS.

`.docs/mekhq_notes.md` collects what to watch for when writing an arc for this version of MekHQ.

## Development

| Arc | Edit |
|---|---|
| `choir_of_ash` | `texts.py`, `prologue.py`, `names.py` and `gen.py` in `.tools/choir_of_ash` |
| `steel_wolves` | `texts.py` and `gen.py` in `.tools/steel_wolves` |
| all others | `storyArc.xml` in the folder of the arc |

`storyArc.xml` of the two generated arcs is overwritten by the next build, so changes made there by hand are lost.

| Command | Effect |
|---|---|
| `python3 .tools/build.py` | writes the generated arcs again (`--check` only compares) |
| `python3 .tools/check.py` | checks all arcs for damaged files, links that lead nowhere, local paths and wrong calendar dates |
| `.tools/trees/build.sh` | draws the story trees again (needs Node.js with Playwright) |
| `.tools/harness/run.sh <arc> default=VICTORY` | plays an arc through in MekHQ without a player |
| `.tools/harness/run.sh --build steel_wolves <file>` | builds the start campaign of the Steel Wolves |

Install Git LFS before you commit a redrawn tree. The tree of The Burned Name is a finished picture and is not drawn by the script. The text of the Steel Wolves tree stands in `.tools/trees/steel_wolves.py` and has to be changed together with the story.

The generators need Python 3.12. `run.sh` needs JDK 21, `xvfb-run` and the environment variable `MEKHQ` with the path of a MekHQ folder, which it only reads. With `MEKHQ` set, the generators also report pictures and maps that MekHQ does not have.

`default` takes a scenario status of MekHQ (`VICTORY`, `DEFEAT`, `PYRRHIC_VICTORY` and so on) or `RANDOM`. `"<battle>=<status>"` sets a single battle, `"choice:<title>=<number>"` the answer to a decision, counted from 0. Useful properties are `-Dfast=true` (no window updates), `-Dreload=1` (save and load before every battle), `-Dseed=<n>` and `-Dtext=true` (print the dialogs).

## License

The story arcs, their story trees and the notes in `.docs` are licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The full text is in [LICENSE](LICENSE). You may share and change them for noncommercial purposes if you credit salva133, link to this repository, state your changes and keep the same license.

The scripts in `.tools` are licensed under the [MIT License](.tools/LICENSE). Story text and campaign data in that folder belong to the arcs and stay under CC BY-NC-SA 4.0.

Neither license covers Young Wolves and its story tree, the material from MegaMek or BattleTech itself. Credits says where these come from.

## Credits

MekHQ, its unit data and its pictures come from [The MegaMek Team](https://megamek.org). MegaMek's game data is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

Young Wolves was written by the MekHQ developers. Changed here: the battles are held in one contract that MekHQ 0.51.01.17 can read, Tobias has a home planet and one skill carries its current name. The opponents are weaker than in the original. The plot is the original one. `.docs/young_wolves/decision_tree.png` shows that plot.

BattleTech is the property of its respective owners. This is a free fan work.
