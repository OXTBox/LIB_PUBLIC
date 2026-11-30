# OXTBox: VectorMap, a day's work as a neon city (29 Nov 2026)

![VectorMap: 29 Nov 2026 as a city of 23 buildings in 9 blocks](../screens/VectorMap_11292026.png)

What does a day of building look like? We turned one (29 Nov 2026) into a city you can fly over: every
repository is a block, and every piece of work in it is a building. It's all plain xTalk (the HyperCard family
of languages), drawn by Vibecode3D, and it lives at **github.com/OXTBox/LIB_VectorMap**.

**The city**
- **One block a repository, one building a branch of work.** The day above: 42 commits and 9 merges in
  9 repositories became 21 buildings, plus 2 empty lots for what comes next.
- **Height is effort**: more commits and more changed lines make a taller building.
- **Colour is state**, in the same colours as our Project Map: gold = merged, green = on main,
  pink = waiting for a look, red = names an open issue, white = next on the board.
- **Antennas** on a roof are the to-do items (Priority Tube bubbles) and issues its commits name.
- Outlines only, in our **Lean style** (the same clean-edge look as the Dot Maze walls), with the block's
  family (ENGINES, BLOCKS, TOOLS, SYSTEM) and name floating above it.

**Flying it**
- Arrow keys and **+ / -** fly the camera.
- **V** switches between three views: ISO (the picture above), TOP (a map) and LOW (street level).
- **L** turns the building names on and off.
- **Click a building** to see its story: the repository, the branch, its commits and the note it was made for.

**How it's made**
- A small Python tool (standard library only) reads one day of git history from every repository, plus
  the Project Map board, the Priority Tube and our issue list, and writes the day as a plain text table, one
  line a building. It even finds the names of branches that were merged without a trace, from git's own
  history log.
- The table also says which revision of the Priority Tube it saw, so you and your AI helper can tell whether
  you're looking at the same plan.
- The city itself is one Vibecode3D game card that reads the newest table. It runs in the Game Player
  (`Game_Player.exe VectorMap`), and it's tested on both of our headless xTalk engines and played hidden in
  our Python engine, with a real camera and a real click on a building.

**Where it's going**
We first imagined VectorMap as a way to sort the to-do list by distance. Seeing it changed our minds: it's not
how to organize the work, it's how to *see* it. The next step is every session we've had, side by side, as
one great game grid of adventurous passages.

**Coming soon**
- Copy `Game_Player.exe`, rename the copy `VectorMap.exe`, and it plays VectorMap from anywhere. The same
  trick for every game.

**Thanks**
- To Seth Morrow for OXT-Beyond.
