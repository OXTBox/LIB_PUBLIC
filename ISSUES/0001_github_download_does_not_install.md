# 0001: a download from GitHub does not become a working install

**Status**: open (part fixed on the branch install-from-github)

**What we saw** (27 Dec 2026): the installer stopped twice, Amazing Couple did not start, and there is no program on GitHub to start anything with.
**Cause**: the installer was only ever run beside our own projects, where private projects, local branches and built programs are all at hand.
**Fix**: the stops and the missing files are fixed on the branch. Open: a release with the program; LIB_GENERICA in get_everything.bat; its "Done" after failures; xtsfx; a way to install without WSL; one script for all steps.
**Discoveries**: `install/GITHUB_INSTALL_RESULTS.md`.

**Log**
- 27 Dec 2026: opened (Opus).
