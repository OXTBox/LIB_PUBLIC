# OXTBox: the GAMES list in xRay, drawn by raylib (15 Dec 2026)

The GAMES list (yesterday's post) now also runs in xRay, the raylib engine: the same menu file, the same scrolling, lit line, keys and
pictures, but every pixel drawn by raylib, the lit game's GIF stepped frame by frame as a texture. Pick a game and it plays in the
same view; leave it and the list is back, lit on that game. The tool's owner tried it by hand: "looks awesome".

**LIB_SCREENS: a menu its host paints itself**
- One menu library for both engines. In xTalk (XT) the menu is made of controls as before. A host that draws everything itself
  turns on `Screens.MenuPainted true`: the menu is built as always (places, scrolling, the lit line, the pictures it should show),
  its controls stay hidden and no picture is read.
- `Screens.MenuScene()` says what is on the screen, one line a thing, back to front: `rect` (the veil, the scroll bar), `lines`
  (vector letters: width, colour, shadow, glow, points), `text` (letters of a font), `picture` (file, see-through, shadow, glow,
  playing or not). The host draws that its own way, every frame.
- `Screens.MenuControlAt(x, y)` finds the menu's control under the mouse for such a host, so hover and click work as in XT.
- The GAMES list knows its engine: in xRay it asks for a painted menu inside the 3D view and hands a pick to the bench.
- The Menu Screen Maker checks for the newest library (an older copy still in memory is replaced).
- New test t102 (24 checks on both engines); every menu test still passes (t90 to t101, 62 games still play under a menu).

**xt3D bridge: the games bench**
- A **Game list** button. The menu is painted inside the render pass, before the shrink, so the neon glow lies over it too:
  rectangles for the veil and bar, `DrawLineEx` for the vector letters (the lit glow as wider see-through strokes), textures for the
  pictures, the lit GIF moved on at each picture's own time.
- A pick plays the game in the bench; the game ending, EXIT on the pause screen, Stop game in the ... menu, a restart then EXIT,
  or a game that fails to start: all bring the list back.
- The bench now tells a game its own script file (`uScriptFile`, `uGame`) as the Game Player does, so games find files beside them
  the same way in both engines.
- Seen: 62 games, 24 to 28 frames a second; textures are freed after every round trip.

**A crash found on the way (LIB_SYSTEM ISSUES 0061)**
- raylib's GIF reader (`xt3d_LoadImageAnim`) closes the whole program on some optimized GIFs: one of ours did it from its tenth
  picture on. A small made-up GIF with the same kind of pictures did not, so there is no small repro yet. This is in the C part,
  also in raylib-xtalk v0.1.0; a real fix needs a rebuild and is not done.
- Worked round: `LIB_GIF/python/small_gifs.py --xray` (and every new set) writes a copy of each GIF with every picture whole,
  plus a text file of its picture times. All 71 load safely. The bench gives raylib only such copies; any other GIF keeps its still.
- One recording with 372 pictures takes about 3 s to unpack when its line is first lit (the same from a local disk).

**Also:** the session maps of 15 Dec in LIB_VectorMap; a handoff with the traps met (starting Windows programs from the Linux
side asks the user "Run?" each time; reading a big GIF's bytes with `byteOffset` closed the bench).

Next on the list: menu pages with Back, and "Are you sure?".
