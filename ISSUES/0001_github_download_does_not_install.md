# 0001: a download from GitHub does not become a working install

**Status**: open (part fixed)

**What we saw** (27 Dec 2026): the installer stopped twice, Amazing Couple did not start, and there is no program on GitHub to start anything with.
**Cause**: the installer was only ever run beside our own projects, where private projects, local branches and built programs are all at hand.
**Fix**: the stops and the missing files are fixed; LIB_GENERICA is public again; the 15 newer games are in the list. Open: a release with the program; get_everything.bat says "Done" after failures and lets Git change the line ends; xtsfx; a way to install without WSL; one script for all steps.
**Discoveries**: Git on Windows changes the line ends of text files; read raw, every name then ends in an invisible character. `install/GITHUB_INSTALL_RESULTS.md`.

**Log**
- 27 Dec 2026: opened (Opus).
- 27 Dec 2026, evening: LIB_GENERICA public, 15 games added, merged (Opus).
