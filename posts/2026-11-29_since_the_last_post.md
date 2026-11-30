# OXTBox: what's new since our last post (24 - 29 Nov 2026)

Six days, about 580 commits across 20 repositories. Everything here is plain xTalk (the HyperCard family
of languages), running in OXT-Beyond, and it all lives at github.com/OXTBox. Time flies.

**Released: raylib-xtalk 0.1.0**
- Our raylib bridge for xTalk (xt3d) has a proper name and its first release:
  **github.com/OXTBox/raylib-xtalk**, with a zip you can unpack and run.
- **132 of raylib's 227 examples**, rewritten in xTalk, all in one **Examples browser**. You can run
  each one in the raylib window, or in our Python engine (below).
- That includes **all 16 shader examples** that need no extra hardware: Julia set, raymarching,
  Mandelbrot, post-processing in all 12 looks, and more.
- raylib's own GUI controls (raygui), written in xTalk: buttons, sliders, spinners, check boxes, a
  dropdown, scroll panels and toggle groups.
- We've asked raylib to list it among its language bindings (raylib pull request #6456).

**xTalk, translated to Python (xtalk_py)**
- **The translator**: xTalk scripts become Python. All 335 of our test cases give the same answers both
  ways, and stacks now run as Python by default. The Raycasting demo went from about 100 ms a step to
  12 ms.
- **Real windows**: your stacks open in a Python window, drawn with raylib. Fields you can type into,
  list fields, menus and popups, answer/ask dialogs, sliders, styled text, background groups, script
  behaviors, and the graphic effects (glow, drop shadows) drawn to match OXT-Beyond's pixels.
- **xt3d games play in Python**: the raylib bridge runs on Python's raylib, and uDead plays through the
  same host script, unchanged. Drawing on the graphics card is 2 to 4 times faster.
- **Export a game as a Python program** you can play without the editor.
- **Measured, not guessed**: every rule the Python engine follows was checked against the real xTalk
  engine. We tried 3,719 words as variable names; the 1,269 the engine refuses, Python refuses too.
- **Our own apps in Python windows**: the Vibecode3D Library (it plays the installed games) and the
  Project Map run as real Windows apps.
- **Quiet when idle**: a window with nothing happening now uses 0% of the processor (it was 205%).
- **xtpy**: hidden stacks and games an AI helper can open, play, click, type into and take pictures of.

**Sound, in every game**
- **LIB_AUDIO** (new, public): sound and music are back in the Game Player, and 55 games now make
  sounds at their own events.
- The **AUDIO** window: hear a game's sound words, swap in another sound from the kit, and save the
  choice for one game or for a whole family of games.
- A **sound editor** for shaping the sounds themselves.
- Separate **music and effects volumes**.

**Pause and options, in every game**
- **LIB_SCREENS** (new, public): **Escape** pauses any game with a RESUME / EXIT screen over the dimmed
  game.
- The **...** menu in the corner now has **Options**: full screen (letterboxed), window sizes that fit
  your screen, and music and effects volume.
- **LIB_CONFIG** (new, public): your options are remembered between runs, for every game.
- It works the same in the Game Player and the raylib games bench.

**Faces**
- **LIB_FACE** (new, public): procedural faces drawn with lines. **Face Studio** puts every face
  method next to every look.
- Methods: a library of faces, a face maker, faces from depth, and pareidolia (eight things that seem
  to have faces).
- **Looks**: eleven of them, among them a **mesh** that draws the skin as a clean grid, plus blocks,
  lean, smooth, halftone, hatch and ridges.
- Face controls (chin, eye size and slant, lips) and presets, so a game can ask for a face in one line.

**Shaders**
- **LIB_SHADERS** (new, MIT): blur, glow and inner-effect shaders, plus a survey of raylib's 63 shaders.

**Games**
- **uDead**: red target dots at people's feet, and a cap on blood marks.
- **Thrmnlra**: the note box types again.
- **Dot Maze**: 62 fps in the Python engine.
- **Squad Buggy**: faster in the Python engine (its slow spells were found and fixed).

**Tools**
- **Priority Tube**: our "what to do next" tube reloads itself while it runs. Every change now carries a
  revision number and a short hash, so you and your AI helper can check at a glance that you're looking
  at the same list.

**In the workshop (not on GitHub yet)**
- **VectorMap**: a day's work becomes a small neon city. One block per project, one tower per piece of
  work, its height the work that went into it, its colour where it stands (done, in progress, waiting
  for a look). You can fly around it, switch views and click a tower to read its story. Next: every session a city, all of them joined into one big grid of
  passages to fly through.

**Thanks**
- To Seth Morrow for OXT-Beyond.
- To raylib (Ramon Santamaria and everyone who contributes), whose examples taught us a lot this week.
