# OXTBox: nine more games keep their drawing in scripts of their own (19 Dec 2026)

Wall Breaker, Long Worm, Sky Raiders, Vine Run, Cross Traffic, Stack Down, Soft Landing, City Shield and Deep Dive now work like Bat Duel and
Rock Field: the game's rules say how big a thing is, a small text file says what it looks like. They look and play as before.

![The nine games in the Python window, every shape made by a small script](../screens/NineGames_DrawingScripts_12192026.png)

**The games**
- 34 drawing scripts, one for each kind of object, in `<Game>/Data/Scripts/Wireframe/<Kind_Name>/`, for example `Wall_Bat/bat_001.txt`.
- In the nine games every `Mesh.Define` now asks for its shape with `Mesh.Drawn`. Nothing else in their rules changed.

**Numbered objects share one script**
- Vine Run's pits and floors and Soft Landing's rocks are numbered (`Land.Rock1`, `Land.Rock2` ...), each with its own size. One script,
  in the folder without the number (`Land_Rock`), draws them all.
- A numbered object with a script of its own uses that one first.
- The rule is in the shared library (`Shape.Drawing`), in the engine contract, and in the xRay engine file, which was made again from it.

**Also changed**
- The installer takes the nine games' drawing folders along, and the game catalog lists them.
- The Entity Editor's notes name the games and the rule for numbered objects.
- The project's status, handoff and Priority Tube are up to date. A new issue, 0066: the Python window keeps one hidden stack in memory for
  each drawing script. The pictures are right.

**Good to know**
- The Shape tab changes one pit or one rock at a time, not all of them together. From reading the code, a file of your own in the shared
  folder (`Vine_Pit`) is not used, and nothing says so.
- Soft Landing's levels start in 4 ms; it was 3 ms.
- The xRay bench was not run with the nine games.

**Tests**
- Each shape was compared with the old one in both headless engines: the same. New checks: every object of levels 1 to 5 finds its script,
  Wall Breaker's bat still gets narrower by level, and the rule for numbered objects.
- 84 older test files give the same results before and after. 17 of them fail, and failed before this work.
- All nine run in the Python window, and a few games were played in the Game Player.

**Next**
- A catalogue of our ways of making fonts (LIB_FONT).
