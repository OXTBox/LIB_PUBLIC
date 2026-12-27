# A test that reads the list instead of remembering it (27 Dec 2026)

A small one today: one test changed, no program did.

The Energy Editor went from 17 ready powers to 40 at Christmas. Its test in the Python window still expected "fire ball" on key 3. The list is in alphabetical order, so key 3 now picks "candle light", and ten checks failed although the editor was right.

**What changed, in [xtalk_py](https://github.com/OXTBox/xtalk_py)**
- **`tests/test_own_apps.py`:** the test asks the editor for the names in its list, and picks the ball and the beam by name. New powers can not break it any more.
- **Result:** 45 of 45 checks for the Energy Editor, and the other seven apps in the same test pass too.

**Good to know if you use the editor:** keys 1 to 9 pick the first nine names of the list, so they move when powers are added.
