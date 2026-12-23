# Our own apps in the Python window: a first look (23 Dec 2026)

Step 9 of the first-beta plan (TOP GOALS tg-09). Six of our own xTalk apps now open and run in xtalk_py, our Python engine for xTalk: the
Vibecode3D Library, the Menu Screen Maker, the Project Map, the Priority Tube, Comfy Games and BitEditor.

**They have been looked over once, and they are not ready to ship.** Not every game and button has been tried by a person yet.

## How it was checked
- A test opens all six, presses their main buttons, and compares every control with the real xTalk engine after each of 69 steps. They match,
  but for a few small differences the test lists with their reasons.
- Then the owner tried them by hand, and found what the test had not.

## New in the Python engine
- `group` and `ungroup`, tabbed buttons, `save` (it says it can't; it never touches a stack file), `the enabled`, `type`.
- `textChanged` when you type; `the selectedLine`, `the selectedChunk` and `the selectedField`; `the long owner`; `the number of` a control counts its own kind.
- `the target` is the very object that was clicked, also when another one has the same name.
- A script that sets the `menuHistory` sends `menuPick`, as in xTalk.
- `markerPoints` are drawn: the menus' snow and sparkles. Stars and other signs come from a symbol font.
- Lines and polygons have the right rect for their thickness, `lockLoc` counts when resizing, and arrays are copied about four times faster.
- Script errors are saved to a file as they happen.

All measured first in OXT-Beyond and in a second xTalk engine; the facts are in `xtalk_py/docs/LIVECODE_FACTS.md`.

## The Menu Screen Maker, in every engine
- The menu list is a list to pick from. **A right click makes it a field to type in**, and another one makes it a list again.
- Three overlay examples are in the folder that Load... opens.

## Smaller
- `open_python_app.bat` (LIB_BAT) opens any of the six.
- Comfy Games: "Make a new one" works from the Python window.
- LIB_ig3d: a small fix in the core script (ticket 0076). Vibecode3D: an old test retired (0072).

## Known, and open
- **BitEditor is too slow to use in Python**: about 3 seconds after each click on the map (ticket 0094).
- No color picker yet.
- In games in the Python window: the glow panel changes nothing, full screen does not fill the screen, one game had no sound (0095), and the Entity
  Editor takes over the game's window (0096).
- Python can't save a stack file.

## Checked
The whole test run: 285 of 287 parts pass, and the other two have tickets (0074, 0075). All 67 games started and played in Python without a
person: 65 without an error, and the other two (`demo` and `Simple_Test2`) stop on a fault in their own scripts that was known before.

Next: tg-10, every part followed from its first page on a fresh computer.
