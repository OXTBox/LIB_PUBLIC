# 0001: a download from GitHub does not become a working install

**Status**: open (part fixed)

**What we saw** (27 Dec 2026): the installer stopped twice, Amazing Couple did not start, and there is no program on GitHub to start anything with.
**Cause**: the installer was only ever run beside our own projects, where private projects, local branches and built programs are all at hand.
**Fix**: the stops and the missing files are fixed; LIB_GENERICA is public again; the 15 newer games are in the list. `Vibecode3D-Setup` (install/windows) holds the program, the games and xtsfx, and needs no WSL; get_everything.bat names what failed and keeps plain line ends. Open: put it on GitHub as a release, then try that download.
**Discoveries**: Git on Windows changes the line ends of text files; read raw, every name then ends in an invisible character. `install/GITHUB_INSTALL_RESULTS.md`.

**Log**
- 27 Dec 2026: opened (Opus).
- 27 Dec 2026, evening: LIB_GENERICA public, 15 games added, merged (Opus).
- 27 Dec 2026, late: Windows installer, program and xtsfx built; all 69 titles played from it (Opus).
- 28 Dec 2026: the owner downloaded the installer on a Windows 11 laptop: it works. Not public yet: first compare what is in it with Vibecode3D-0.9.1.zip, then build again.
