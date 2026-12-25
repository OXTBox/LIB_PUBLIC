# The Face Studio runs in Python, and BitEditor gets help pages before a ground-up rework (24 Dec 2026)

**The Face Studio in the Python window (xtalk_py)**
- The same xTalk script, unchanged, now also runs in our Python engine: the library of faces, the maker, the things, the presets and the depth face, with all twelve looks. It is the
  eighth of our own apps there.
- We compared it with the xTalk engine, control by control and line by line, over 71 steps, with no difference.
- **It asks less than half as much of the processor.** While in use, the window sent about 3,500 small lines one at a time in every frame. Now each drawing goes out in one batch: a
  frame takes 10 ms of processor time instead of 23, and the picture is the same to the pixel.
- **Still slow:** while you drag a slider, the face follows in steps.
- To try it on our setup: `tools/open_app.sh face_studio`, or number 7 in `open_python_app.bat` (LIB_BAT).

**BitEditor (LIB_BIT), our editor for 1-bit maps and their 3D levels**
- **Painting is quicker.** A painted cell rebuilds only the 3D near it: 160 ms became 22 in LiveCode 9.6.3, and 548 became 56 in the Python window. It opens sooner too.
- **A Help menu**, with 34 pages, an index and a Find box. There is a page for every menu word.
- **An AI port** (Help > AI port): an AI on your own computer can draw, paint and open maps while you watch, and you can undo what it painted. It is off until you turn it on. It is not in the
  Python window.
- The Pack window, which was invisible in every engine, now shows.

**What is next for BitEditor: a ground-up rework**
- We tried it again today, and it is not where we want it. In the Python window, painting works only now and then. The preview of the glyph you are about to paint is missing. Raised blocks have
  no bottom, so hiding the hidden lines hides too much.
- So we will not patch it piece by piece. A **3DBitEditor Ground-Up Rework Plan** is on our list, for later.
- The idea so far: choose an area in the overview, and see only that part in 3D. Draw, paint, raise and slope it there. Save it as a "mesh", and place it on the full map.
- The plan is not written yet, and there is no date. If you have made levels in an editor you loved, tell us what it got right.

**New project: LIB_HELP**
- The help window from BitEditor, for any xTalk program: an index, links between pages, Back, and Find. The pages are plain text and stay with the program they explain.

**Better for every game and app in the Python window**
- A list that a script only reads is no longer copied, which makes many scripts faster.
- Graphics with many lines are drawn in one batch.
- Clicks in a field tell the script which line and word was clicked (`the clickLine`, `the clickText`), and a field shows new text from its top.
- Floating windows (`palette`) work.
- `set the text of line 3 of field X`, `the value of x`, the effective colors, `the hilitedText` and the `linkColor` work as they should. What we measured is in `docs/LIVECODE_FACTS.md`.

**Under the hood**
- **LIB_SYSTEM:** tickets 0102 to 0107 (two fixed for BitEditor, one for the Face Studio, three open for the rework), an update to 0094, the state of things and the last test run.
- **LIB_PORTS:** 8774 is BitEditor's AI port.
- **LIB_ARRAY and LIB_BAT:** "get everything" now fetches LIB_HELP too, and the Python apps menu has the Face Studio.
- **LIB_DEV:** our work list and the hand-offs.
