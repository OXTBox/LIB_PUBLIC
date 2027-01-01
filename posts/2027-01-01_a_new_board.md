# A new board says what comes first

1 January 2027

The Priority Tube, our own list of what to work on next, has retired. **OpenBoard**, a task board that runs on the owner's own computer, takes its place. The Tube and its files stay as a keepsake.

**What changed**
- **[LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM):** the rules, the start of each session, the status page and the to-do list now point at the board. Work in progress comes first, then the owner's priorities. Claude never changes those.
- **[LIB_DEV](https://github.com/OXTBox/LIB_DEV):** `tools/for_review.py feedback` prints the board instead of the old Tube's order. The Tube's own files got one last item, the planning of [LIB_DEE](https://github.com/OXTBox/LIB_DEE).

**A bug found, not fixed yet:** the sample game in the Game Player kit sometimes starts with a gem already taken, so its test fails now and then. The likely cause is that a gem can land on the ship. It is [ticket 0123](https://github.com/OXTBox/LIB_SYSTEM/blob/main/ISSUES/0123_game_player_kit_gem_on_the_ship.md).
