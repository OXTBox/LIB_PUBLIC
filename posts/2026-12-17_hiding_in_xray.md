# OXTBox: Hiding on xRay's Screen page, and the Game Browser finds a closed bench (17 Dec 2026)

Two small fixes. Next on the list is a review of how every game with buildings uses hidden-line removal.

**xRay: Hiding works from the pause screen**
- xRay already had Hiding (with it on, closed solids are filled in the background colour so the lines behind them don't show).
  But the Screen page's Hiding line was always grey there, so nobody could turn it on.
- Now Escape > SCREEN > Hiding steps Off / Back Faces / Whole Objects / Hidden Lines, and the picture changes at once. In xRay
  every mode but Off draws the same way. The choice is kept and used again when the next game starts, as in the Game Player.
- Test: `tests/hiding_menu_bench_headless.txt` (24 checks in both engines).

**Game Browser: the xt3d bench again after its window was closed**
- Closing the bench window leaves the bench program running, so the browser asked a closed window to play and got
  "can't find handler xbListGames". It now opens the bench window again from its file first.

**Next on the tube: a Hiding review of every game with buildings**
- First look: the modes made a visible difference only in SimpleTest1. Hiding only works behind closed solids, and most of our
  buildings are drawn as lines, open shells or separate walls, so nothing is behind them to hide.
- Each game with buildings or a map gets checked in both engines and changed to closed solids, or the engines get a rule for
  open shells.
