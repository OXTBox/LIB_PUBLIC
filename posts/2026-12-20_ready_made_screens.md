# OXTBox: ready-made menu screens for your game (20 Dec 2026)

The Menu Screen Maker can now start from a finished screen. **File > Start from** has nine new ones, and the pause screen:

- **When a game ends:** Game over
- **To choose:** Levels, Characters, Difficulty, Load game, Save game
- **To read:** High scores, How to play, Credits

**Using them**
- A screen you start from is a new menu. Save suggests its own name, and the original stays as it is.
- A menu item can open one: pick it under **Does**. It opens over the menu, in that menu's look, and Escape goes back.
- They are text files in `LIB_SCREENS/Data/GUI/Menus`. A game can have its own (`<Game>_levels.txt`), and the player's copy in
  `Documents/Data/GUI/Menus` is used first.
- Save game asks for a new name, or asks "Are you sure?" before it goes over an old one. Play again starts without a question.

**For people who make games**
- A game gives its scores, characters and saved games as plain lists, and hears which line was picked. The table is in
  [the folder's MANIFEST](https://github.com/OXTBox/LIB_SCREENS/blob/main/Data/GUI/Menus/MANIFEST.md). Levels and the game's keys come from the Game Player.
- `Screens.ReadyMenu("game_over")` gives a screen to show by itself.
- `text: yes` makes a line only words: never lit, never picked. In the Maker: **Does > Only words, never lit**. The arrow and Page keys scroll such a page.
- "And is a line for each" has two more lists: the score and the game's keys.

**Also changed**
- A Back line with nothing behind it goes on with a paused game; otherwise the game is told.
- A page file's own line height was ignored; it counts now. The Maker's "Choose a file..." takes menu text files as pages.
- The installer takes the new screens along.
- The project's status, issue list, handoff and Priority Tube are up to date.

**Good to know**
- No game of ours fills in scores, characters or saved games yet, and the Game Player does not show Game over by itself yet.
- A screen saved by the Maker keeps its own look when another menu opens it.
- Going back from a page with nothing to pick, such as Credits, needs the Escape key.
- Not tried yet: the xRay bench, the Python window, and an installed copy.

**Tests**
- Every menu test ran in both headless engines, 2259 checks with none failing. After the last small change, the five test files nearest to it ran again and pass.

**Next**
- The same menu screens in the Python window.
