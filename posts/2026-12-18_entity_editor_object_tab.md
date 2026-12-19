# OXTBox: the Entity Editor's Object tab: line size, dashes, names, markers (18 Dec 2026)

The Entity Editor, the window beside a running Vibecode3D game, has a new tab. After glow and shadow it now changes how an object's lines
themselves are drawn, and the game shows it at once.

![The Object tab with Bat Duel's ball picked: thicker lines, its name, diamond markers on the corners](../screens/EntityEditor_Object_12182026.png)

**The Object tab**
- In a game: Escape > EFFECTS, then Object. For all objects, a kind, one object, or the words, shots and particles.
- Label and Show name, Visible, Disabled, Antialiased, Line size, Dashes, Start arrow and End arrow.
- Markers on every corner: filled or not, their line, their size, and a shape: square, diamond, triangle, circle, cross, or points of your
  own. With Line size 0 only the markers are left.
- Name and Points are shown but locked: the game makes them.
- An x beside a property means it is set on this one; a click takes it off. What you set is kept for that game.
- A message in the window, such as "copied", now stays for three seconds. It was gone before you could read it.

**The same from a script**
- `Entity.SetGraphic "kind:Rock", "dashes", "8,4"`, with `Entity.GetGraphic`, `Entity.ShownGraphic` and `Entity.ClearGraphic`. The window shows
  the lines for everything you set, with a Copy button.
- They are in the engine contract. The xTalk engine draws them; xRay only remembers them.
- `opaque` works from a script only: it fills an object's outline so it hides what is behind it. It is not in the window for now, because
  it also covers nearer objects that are not opaque.

**Good to know**
- Visible only hides: the object still moves and can still be hit.
- Arrows sit at the first and last point of the whole object, not on every line.
- With nothing set, script time for a frame is the same as before. Painting on the screen was not measured.

**Tests**
- 61 new checks, passing in both headless engines. The six older test files that failed before still fail, for the same reasons.

**An idea for later**
- Many objects in one graphic: a list of places, and one marker shape drawn at each. 300 triangles in one graphic came out right in a first
  try. It would suit balls, dots, stars and sparks.
