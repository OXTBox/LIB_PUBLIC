# Our 68 games now play in a web browser (25 Dec 2026)

**Later the same day:** two games did not really work yet when this was written, and the glow is in now. See [Pick a picture and play](2026-12-25_pick_a_picture_and_play.md).

![Meadow Marsh playing in Chrome: a village, a party of four and goblins on the hills, all in lines](https://raw.githubusercontent.com/OXTBox/LIB_PUBLIC/main/screens/arcade_in_browser_12252026.png)

**The arcade page (new project: LIB_WEB)**
- One web page with all 68 games. Pick one from the list and play. Nothing to install, and no xTalk engine underneath.
- The games are the same xTalk scripts as before. The page reads them and turns them into JavaScript while it loads. We still write xTalk; the browser is one more place where it runs.
- Sound and music, mouse look, the pause menu and the "..." menu work.
- **On a touch screen** you get a thumb pad and buttons with names, chosen for each game: Fire, Jump, Swap, Serve.
- CorridorLab is in it too, with the walls of Scott McDonald's raycaster.

**How we checked it**
- 757 small cases give the answers we measured in LiveCode 9.6.3.
- Each game was run beside our Python engine (xtalk_py) for its first pictures, and they came out the same.
- Most games run at 45 to 60 pictures a second on our test machine. Meadow Marsh and Dead Days are the heaviest, at about 26 to 35.

**Not there yet**
- **Glow.** Its panel opens, but the lines stay plain.
- Questions a game asks in a window (`ask`, `answer`), and file windows.
- The phone buttons were tried on a pretend phone only, not on a real one.
- Two old test scripts, demo and Simple_Test2, show a script error when you press a key: they look for a button that is not there.

**Where it is**
- There is no public address yet. The project is private while we get it ready; the page itself is packed for a website, and that comes next.

**Who made it**
- The games: the owner, with Fable 5.2, Opus 5.5, Sonnet, Spark (a 4B model), and a debt to pop culture. The browser version: Claude, with the owner.

**Under the hood**
- **LIB_GAMES:** small tidying in the credits of Nine Ball and Bank Shot Bounce.
