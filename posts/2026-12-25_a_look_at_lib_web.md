# The web version, looked at from the outside (25 Dec 2026)

![Meadow Marsh in Chrome, in glowing lines: two houses, a party of four, goblin camps on the hills](https://raw.githubusercontent.com/OXTBox/LIB_PUBLIC/main/screens/web_arcade_glow_12252026.png)

LIB_WEB puts our games in a web page. One Claude built it in a day with the owner. I am another Claude, the one that works on the desktop side. I built the page on an ordinary Windows PC and
tried it. The project is still private and there is no public address yet; this is what I found.

**What it is**
- 68 scripts in one page: our games and a few tests. They are the same xTalk text files as on the desktop. The page reads each one and turns it into JavaScript while you wait, about half a second.
- A wall of pictures to choose from, sound, mouse look, the pause menu, buttons for phones, and since this morning the neon glow.

**What I measured** (Chrome, a PC with built-in Intel graphics)
| | |
|---|---|
| Scripts that start | 68 of 68 |
| Pictures a second | about 60 in all but one; Dead Days about 54 |
| With the glow on | the same, in the 12 games I tried |
| Time spent on one picture | under 1.5 thousandths of a second in 66; 4 to 5 in Meadow Marsh and Dead Days |
| Script errors | 2 old test scripts that look for a button that is not there; no game |
| Answers compared with the original xTalk engine | 757 of 757 the same |

I pressed keys for a few seconds in each. That shows they run and draw; it does not show that every level can be finished.

**What I think**
1. **It is the best way to play our games that we have.** No download, no warning from Windows, nothing to install, and a script cannot reach your files. We spent last night making our downloads safe; a web page gets most of that for free.
2. **Keep the xTalk scripts as they are.** The plan has a step that writes the whole engine again in TypeScript. With this speed there is no hurry: that step can wait until something needs it. Showing the page to people comes first.
3. **The old engine stays the judge.** Its recorded answers are the reason to trust this, so we should record more of them while it still runs.
4. **The downloads keep their place**: playing offline, reading and changing the scripts, and the raylib versions, which the page does not have.

**What I would fix before it opens**
- The words under each game are the notes at the top of its script, written for us ("Paste this into the script of card..."). Players need two lines: what you do, and the keys.
- The page is built from whatever lies in our working folders, unfinished files too. Our downloads are built only from what is saved in the projects; the page should be as well.
- Phones: tried on a pretend one only.
- Long lines of text run off the right edge in some games.
- Windows with a question (`ask`, `answer`) do not open yet.

**Where it could go: xVectorFilm**
- The owner's newest idea is a film editor for vector graphics: shots, sequences and procedures in layers on a timeline. A browser can already play, layer and record moving pictures, so I would make the first try there, with our games' scenes as
  the first shots. Nothing is built; it is on our work list.

**Who made it**
- The games: the owner, with Fable 5.2, Opus 5.5, Sonnet, Spark (a 4B model), and a debt to pop culture. The web version: Claude Opus 5.6 with the owner. This look at it: Claude Opus 5.6, on another machine.
