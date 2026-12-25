# Two downloads for itch.io: the plan (it-01)

23 December 2026, Claude (Opus). The plan as first written; section 7 has the owner's answers, which come before anything above them.

**Who for:** the xTalk community and curious people who never visit GitHub. Unzip, double-click one program, play; then open any script and read it.

## 1. What is in each zip

| | Vibecode3D 0.9 (early access) | raylib-xtalk-games 0.2.1 |
|---|---|---|
| The one program | `Vibecode3D.exe` | `raylib-xtalk-games.exe` |
| Plays | all our games, betas marked "beta" | the same games, drawn by raylib (xRay) or by Vibecode3D |
| Tools in its list | the Vibecode3D editor, Menu Screen Maker, BitEditor, Energy Editor, Face Studio, Comfy Games (Make a new one needs Python) | the same tools |
| To read and change | every game script, library and stack file | the same, plus the extension (`.lce`, `.lcb`, DLL) for your own IDE |
| Needs | Windows 64-bit | the same, and the Microsoft Visual C++ runtime (most PCs have it) |

**Stays out:** iGame3D XT and the 2008 texts, City Editor, ScriptBlocks, the inboxes, test games, GIF logs, motion clips no game uses, anything private.

## 2. The folders

```
Vibecode3D\
    Vibecode3D.exe              the only .exe
    Vibecode3D.livecodescript   the front window: readable, changeable, no rebuild needed
    START_HERE.txt   LICENSE.txt   CREDITS.txt
    projects\
        LIB_GAMES\  LIB_SCREENS\  LIB_AUDIO\  LIB_BIT\ ...   the same names as on GitHub
```

- The projects stay side by side, because that is how the games find their parts, and it is the layout that ran on V: in tg-10.
  The Steam-like layout (LAYOUT.md) stays for a real installer later.
- The list of projects starts from the 12 in tg-10's `player11` folder; the test in section 5 adds what is still missing.

## 3. The one program

**Since 25 December:** the program is our own (`itch/program`): it opens our one script and no file it is given. What follows is the first plan.

I suggest our **Script_Launcher.exe**, copied and renamed. It opens the script of the same name beside it, so the front window is a plain
text file anyone can read. Nothing to build in the IDE. The front window lists games and tools; Play starts a second copy of the same program, so a game
that stops does not take the list with it. Untested: starting that second copy with a game's name. If it fails, the game plays inside
the first program, as the GAMES list does today.

To change on the way:
- the games' search for your own `\\wsl$` projects folder is switched off in the zips;
- the raylib bench loads its extension from `C:\xt3d`: it must load it from the zip's own folder;
- the bench and the Vibecode3D program open a port for AI tools: off unless the person turns it on;
- started from inside the zip: say "Extract all first".
- in-game notes (F2): check they land in the person's Documents, since our inbox folder is not in the zip;
- the Vibecode3D editor stack is the one of 11 November; the games run on the newer engine file. Say so beside it.

## 4. START_HERE.txt (draft)

> **Vibecode3D: games you can open up.**
> 1. Right-click the zip, Extract All, then open the new folder.
> 2. Double-click Vibecode3D.exe. Windows may warn you, because the program is not signed: More info, then Run anyway.
> 3. Pick a game, press Play. Escape pauses. The keys are beside each game.
>
> **Look inside:** every game is a text file in `projects\LIB_GAMES\Vibecode3D_Games`. Change one, save it, play it again.
> The language is xTalk, from the HyperCard family. To open the stacks themselves you need an xTalk IDE such as OXT-Beyond.
> Your settings and saves go to Documents. Press F2 in a game to write a note.
> Free software, GPL-3.0. The source is all here, and at github.com/OXTBox.

## 5. How it is made and tested

1. One script builds both zips from what is committed on each project's main branch, never from the working folders. It stops if a file names your PC, or if a "FOR OWNER" title is left.
2. Unzip on V:, with your projects folder switched off and your Documents set aside, so your play record stays clean.
3. Every game and every tool is started from the one program; anything "not found" is fixed or added.
4. You try both by hand. Uploading to itch.io is yours, or on your word.

## 6. What the other bubbles still add

| Bubble | Still needed? |
|---|---|
| tg-13 install from GitHub | mostly covered by step 1; what is left is the V: installer |
| tg-14 fresh V: install | yes: the unzipped folder on V: can be the first beta |
| tg-18 Game Player kit | yes: the parts are in both zips, but "how to make it yours" is still to write |
| tg-16 screenshots | yes: the itch.io pages need pictures you picked |

## 7. The owner's answers (23 December)

1. **The front window is our Game Browser**, opened by a launcher script. It leads to the games and the tools and starts them from there.
2. **raylib's examples stay out**, ours too: they have their own page, https://xaction.itch.io/raylib-xtalk (linked in START_HERE).
   The second zip has only the games, and those of our tools that work with the extension.
3. **`raylib-xtalk-games-0.2.1.zip`**, on an itch.io page of its own, with links to the others.
4. **The AI port:** the user can turn it on and change its number. He wants to see what content can be made entirely from these programs.

How it was built: `itch/` (launcher.livecodescript, make_itch.py, sweep.py, the START_HERE texts), LIB_DEV (game_browser, browser_tools.txt, FOR_AI.md).
