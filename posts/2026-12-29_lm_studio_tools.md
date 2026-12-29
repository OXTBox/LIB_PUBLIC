# Vibecode3D as tools for LM Studio (29 Dec 2026)

The Vibecode3D Library has an AI port: an AI on your computer can make games, start them and read their errors. The first try with a small model in LM Studio went nowhere: in a plain chat, a model can only write text. It got the connection note, took it for a fault report and gave repair advice. Two things came out of it.

**Tools.** `vibecode3d_mcp.py` turns the port into eleven tools for any program that speaks MCP: list, open, close, read, copy, change and write games, a short guide, errors, a picture, status. It needs Python 3 and nothing else. The Library has a new button, **Copy for LM Studio**, that copies the entry for LM Studio's `mcp.json` with the right path in it, and shows the steps.
- A game that came with Vibecode3D is never changed, only a copy in your own games folder.
- A script is saved only when it compiles, and the one before is kept.
- "simpletest1" finds Simple Test1, and each answer says what to do next. That is for small models.

**The note says who it is for:** an AI that can run commands. The page says that a plain chat cannot use the port.

**Tried** on one PC with Windows 10, in an installed trial, with a 4B model (spark-x2.6-4b) through LM Studio's local server: it opened a game, made a copy with a red cube, and wrote a small new game twice. In one of the two, the pyramid that should turn stood still; the guide now warns about that. With the long note pasted in as well, the same model got lost: with the tools, just ask. Not tried yet: the LM Studio window itself, and other models. There is still no installer to download.

**Changed**
- [LIB_MCP](https://github.com/OXTBox/LIB_MCP): `vibecode3d_mcp.py`, `vibecode3d_guide.md`, tests; text sent to its MCP servers on Windows is read as UTF-8; no black windows at each call.
- [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC): the Library's AI port page and note, `launcher/FOR_AI.md`, the change list.
- [LIB_INSTALLER](https://github.com/OXTBox/LIB_INSTALLER): START_HERE; a trial build can take a branch of the shared libraries too.
- [LIB_PORTS](https://github.com/OXTBox/LIB_PORTS): the list of ports names the new tools.
- [LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM): the last run of all tests.
