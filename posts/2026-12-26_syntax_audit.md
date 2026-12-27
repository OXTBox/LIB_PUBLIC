# What are our games made of? We counted. (26 Dec 2026)

How much xTalk does it take to write 60 or so games, a 3D engine and all the tools around them? Now there is a program that answers that, and a small window to run it from.

| What | Number |
|---|---|
| Scripts read | 580, about 220,000 lines |
| xTalk words used | 480 different: 59 commands, 98 functions, 173 properties, and 150 others |
| Vibecode3D functions and commands | 436; the games use 87 |
| raylib functions used | 400 of the 564 xTalk can call; 84 when the raylib examples are left out |
| Libraries to install for the same in Python | 3: raylib, imgui-bundle, numpy |

The command used most is `put`: 45,000 times.

**Would a physics engine help?** We went through the games for that too. 7 would gain a lot (Nine Ball, Bank Shot Bounce, Photon Ball, Vector Toss, Squad Buggy, Wreck Ring, Hunter), 40 a little, and 14 nothing. For most of it, 2D is enough. This part is an AI's judgement, not a count: only the biggest pieces of code were read from start to end.

**Try it:** in [LIB_DEV](https://github.com/OXTBox/LIB_DEV), open `Syntax_Audit/SyntaxAudit_Launcher.livecode`. Change the list, click GET IT DONE. It needs Python and the other projects beside it.

**Under the hood** (all in LIB_DEV)
- **`Syntax_Audit/`:** the window, the editable list, the counting program, and two tables written by hand: every xTalk word in plain Python, and what a physics engine would replace. [README](https://github.com/OXTBox/LIB_DEV/blob/main/Syntax_Audit/README.md)
- **How it counts:** with the xTalk reader of xtalk_py, not a text search, so comments and quotes do not count. Copies, generated files and test scripts are left out. About a dozen handlers could not be read; the report names them.
- **A line of the kind `ask`** is a question in words, handed to an AI together with the counts.
- **Results:** [the report](https://github.com/OXTBox/LIB_DEV/blob/main/Syntax_Audit_2026-12-26.txt) in plain text, and tables for any spreadsheet beside it.
- **Tests:** 18 checks of the window, the same in OXT-Beyond's engine and in the older one.
- **README of LIB_DEV:** a part about the audit.

Which game would you give real physics first?
