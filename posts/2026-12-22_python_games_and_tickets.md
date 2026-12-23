# Python plays the games, and eight of its tickets are answered (22 Dec 2026)

Steps 6 and 7 of the first-beta plan (TOP GOALS tg-06, tg-07). Most of it is in xtalk_py, our Python engine for xTalk, the language of
the HyperCard family.

## Every game, measured again (tg-06)
- **65 of 67 games** play clean in the Python engine, both in the survey and through the Game Player. The other two, Simple_Test2 and demo,
  are test pieces with one button that fails; they stay as they are.
- **Nine Ball and Bank Shot Bounce** were slow in every engine whenever the mouse was off the table: about 20 ms a step, now 0.5. The table's
  four corners answer the question that a search used to. Both were played afterwards and are fine.
- **Three gaps closed**: the file name of a stack made by a script, `$NAME` at the start of a command's arguments, and no focus in a stack
  that is not shown. The Games bench's own tests now pass in Python too, and run with all the others.
- **Speeds**: the slow games were timed one at a time. On the graphics card the slowest are Meadow Marsh (20 frames a second), Dead Days (25)
  and Vector Toss (28). Some are slower than in November because the neon glow is drawn now. The engine table in LIB_DEV has the new numbers.
- Still a riddle (ticket 0057): now and then a whole survey draws some games darker. It is not the code.

## The open Python tickets (tg-07)
We asked the real engines first, then made Python answer the same.
- **Clicks in fields** (0028): a click in a list sends selectionChanged, on the release, before mouseUp. An unlocked field gets no mouseDown or
  mouseUp from a left click, but does from a right click.
- **Where a click hits** (0058): an unfilled graphic is hit only on its line, so clicks go through the middle. A disabled control lets
  the click through to what lies behind. 73 measured answers are now a test, and `controlAtLoc` is new.
- **Constants** (0035): the cursor names, `infinity`, `none` and others have their values.
- **Script locals** (0037): a handler above the line `local sName` has a variable of its own by that name, as in the real engines.
- **Colours** (0051): the Vibecode3D Library, Comfy Games, BitEditor and the sound window have their dark fields back. Python missed one of the names
  the colour is saved under. Stacks made for OXT-Beyond get its dark scrollbars; plain buttons elsewhere are the measured grey.
- **Project Map is faster** (0046): 53 to 34 ms a frame standing still, 122 to 75 while panning. Names and properties are
  remembered until something changes.
- **GIFs** (0045) were already moving; now a test says so. Hidden runs of the examples show a steady 60 FPS.
- **The sound editor** (0050) needs a small Windows extension, so it stays out of Python. The README says so, and no longer says "nothing runs yet".

## Found on the way (ticket 0086, open)
A polygon's rect is a few pixels too small in Python, `group` is not built, the rating stars in Comfy Games draw as "?", and the
game drawing runs its slower version, because the script it copies has changed since.

## Checked
The whole test run: 282 of 284 parts pass, and the other two have tickets (0074, 0075). All 227 raylib examples run clean, hidden.

Next: those 227 examples played by hand in the Python window, about 20 at a time.
