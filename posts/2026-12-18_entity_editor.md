# OXTBox: the Entity Editor, a window beside the running game (18 Dec 2026)

Every visual element of a Vibecode3D game can now have its own glow, shadow or color, from a script or by hand, and the game shows
each change at once.

![The Entity Editor with Bat Duel's ball picked: a cyan outer glow, and the script line that does the same](../screens/EntityEditor_12182026.png)

**The Entity Editor**
- In a game: Escape > EFFECTS, or the ... menu > Entities... . The window opens beside the game, and the game stands still behind it
  without its menu. Play lets it run while you edit.
- The list has all objects, each kind (its mesh), each single object, and the words, shots and particles. One object wins over its kind, a
  kind over all objects.
- Effects: outer glow, inner glow, color overlay, inner shadow, drop shadow, see-through. Each has its own color, opacity, blend, filter,
  size, spread, distance and angle, with sliders.
- What you set is kept for that game and is there the next time you play it.
- The Action and Shape tabs show facts about the object for now; nothing there can be changed yet.

**The same from a script**
- `Entity.SetEffect "kind:Rock", "outerGlow", "size=14;color=70,235,255"`. The editor does nothing else: it shows the line it used, with a Copy
  button, ready for your game's script.
- With it come `Entity.GetEffect`, `Entity.ShownEffect` (what counts after kind and all objects) and `Entity.ClearEffects`.
- They are in the engine contract, so both engines know them. The xTalk engine draws them; xRay only remembers them.

**Fixed and changed on the way**
- The Screen page's Glow setting never reached the drawn lines. Now it does, so a glow you turned on long ago may suddenly show: it is on
  Escape > SCREEN.
- The Screen page's particles line is now called Particles.
- A first version of all this was a page in the pause menu. It was too bulky for so many settings, and it is gone again.
- The installer puts the editor beside the Game Player.

**Tests**
- 67 new checks for the editor and the calls, passing in both headless engines.
- Four older tests (t33 to t36) fail because their stand-ins lack newer call names: cause and fix are written down in ISSUES 0065. t85 fails
  because one older library file doesn't compile; not looked into yet.

**Next**
- An Object tab: line size, dashes, arrows, markers and the other line properties of the same objects.
