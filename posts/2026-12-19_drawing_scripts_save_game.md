# OXTBox: change what a game's objects look like, and save it as your own game (19 Dec 2026)

A Vibecode3D game can now be given other shapes while it runs, and saved under a name of your own. Two games keep their drawing in small
scripts apart from their rules, so their looks can be changed without touching the game.

![Rock Field in the Python window: the ship and each rock are made by a small script of their own](../screens/RockField_DrawingScripts_12192026.png)

**Click to pick**
- With the Entity Editor open and the game standing still, a click on an object in the game picks it. The same place again: the next one there.
- From a script: `Scene.ObjectsAt(x, y)`, the objects under a point, the one most likely meant first.

**The Shape tab of the Entity Editor**
- Draws a whole kind with another shape: a ready-made model from iGame3D XT's tools (cars, trees, robots, buildings), a box, prism, pyramid or
  sphere, or a script of your own.
- The new shape is as big as the game's own, so the object moves and is hit as before.
- Some games swap shapes themselves while they play. Once a game has done so, those kinds are marked `~` and their controls are locked.
- From a script: `Entity.SetShape "kind:Rock", "gen:Vehicles/car"`, with `Entity.GetShape` and `Entity.ClearShape`.

**Drawing scripts**
- Bat Duel and Rock Field are the first. The game says only how big a thing is; a text file says what it looks like:
  `Data/Scripts/Wireframe/Duel_Bat/bat_001.txt`. The highest number is used, older ones can stay.
- In the game: `Mesh.Define "Duel.Bat", Mesh.Drawn("Duel.Bat", 14, 120, 14)`. A missing or broken script gives a plain box, and the game plays on.
- The Game Player looks for your own drawing scripts for any game, over the game's. Putting a file in your folder is enough.

**Save game, Save game as...**
- In the game's ... menu. Save game keeps your drawing scripts, a new number each time one changes. Effects, line looks, models and simple
  shapes are kept as you set them.
- Save game as... goes on as a game with your own name. The first game's files stay as they are. Saved games, in the same menu, goes from one to
  the other, and GAME_Browser lists them.
- They are in `Documents/Vibecode3D/Data/Games/<Game>`. Copy that folder to another computer with the same game, and the whole look comes along
  (`look.txt`). Settings and logs stay in `Documents/My Games`.

**Also changed**
- The installer takes the two games' drawing folders along. The install plan now says which folder is for what.
- xtalk_py: `dispatch function` gives back an array, as both xTalk engines do. Without it the Python window drew boxes.
- The engine library for both engines was made again, the contract and its word lists have the new calls, and the headless stand-ins know them.

**Good to know**
- A drawing script you saved runs at every start of that game. One that never ends hangs it: delete its file.
- Your own shapes are looked for in the Game Player only, not yet in xRay or the Python window. The xRay bench was not run with any of this.
- A saved game has no copy of the game's rules; it uses the first game's script.
- More lines, slower: 60 cars took about three times the script time of 60 boxes.

**Tests**
- New checks for picking, shapes, saving and the two games, passing in both headless engines; ten real games were played with every kind
  given another shape. The six older test files that failed before still fail, for the same reasons. All of xtalk_py's tests pass.

**Next**
- Drawing scripts for nine more small games: Wall Breaker, Long Worm, Sky Raiders, Vine Run, Cross Traffic, Stack Down, Soft Landing, City
  Shield and Deep Dive.
