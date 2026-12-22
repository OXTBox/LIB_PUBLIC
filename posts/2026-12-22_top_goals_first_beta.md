# The plan for the first beta (22 Dec 2026)

No new code today: a plan. Before anything goes to beta testers and developers, this pass makes the two other engines and every
part work as well as they can, then installs everything as a stranger would get it: from GitHub, one part at a time.

## The steps (Priority Tube, "TOP GOALS" tg-01 to tg-20)
- **Measure first:** one table of every game, app and raylib example in all three engines (Vibecode3D in xTalk, xRay through
  raylib-xtalk, and the Python runtime), because what we know of xRay and Python is weeks old.
- **Make it work:** every test set passing; xRay plays every game in its bench; the Python runtime plays the games, our apps and
  the 227 raylib examples; the open tickets of both.
- **Every part alone:** each repo downloaded fresh from GitHub, with no projects folder behind it, and its README followed word for
  word; a first page for strangers in every repo.
- **Install from GitHub only,** onto a test drive set up like an ordinary PC, then tried by hand by someone who doesn't know where
  anything is.
- **Pictures and pages:** screenshot sessions of our own windows (never the whole screen), getting-started pages, a "Start here" page.

## The first products, in order
1. The Game Player kit (the renameable game player launcher and the scripts it is built of), inside the next two installs
2. Vibecode3D Library, the games (betas shown)
3. raylib-xtalk 0.2
4. The Energy Editor
5. xtalk_py, for developers
6. The Menu Screen Maker with LIB_SCREENS
7. Comfy Games
8. XTJSON, with a window of its own first

Everything else is 0.9 "early access". The scripts and stacks always ship too, so players and developers get the same thing. The programs aren't
signed, so Windows will warn about them, and the download pages will say so. Testers send notes from inside the games (F2) and
developers use GitHub issues.

Plan: LIB_DEV/PresentationTube/PLAN.md; what a release must not forget: LIB_DEV/PresentationTube/RELEASE_DETAILS.md.
Also on main: a correction to the lag test post (discussion 43).
