# Take a stack apart and build it again; a small game to start from (27 Dec 2026)

Two new things to try today: a window that turns an xTalk stack into plain text files and back, and a starter game of 80 lines.

## Stacks as text, and back: [LIB_XTJSON](https://github.com/OXTBox/LIB_XTJSON)

A stack file is closed to everything but an xTalk engine. The new window opens it up.

**Try it:** open `LIB_XTJSON/livecode/XTJSON_Window_Launcher.livecode` in OXT-Beyond and choose a stack.
- **Take apart** writes a folder beside the stack: the cards and controls as JSON, every script as a file of its own, the pictures, and a README that says what is what. You can search it, compare it or hand it to an AI.
- **Build again** makes a new stack from those files alone, and compares it with the first. You see every difference. Your original file is not touched.
- The new stack keeps the names of the old one, so its scripts find each other. The window asks before a stack of the same name leaves memory.

**How good is it?** The Priority Tube, the four stacks of our TTRPG Studio, and a stack full of hard cases came back without a difference. A real font editor with 7 stacks and 560 controls came back with 8 small ones, such as a line height and a step of a scroll bar. We have not looked into those yet. Not kept: groups that stand on no card, and binary data deep inside array properties.

**Fixed on the way:** names inside nested arrays were lost (ticket 0112). If you took a stack apart with an older copy and its array properties matter, take it apart again. Hidden objects stay hidden now, and shared groups come back on every card.

## A small game to start from: [LIB_DEV](https://github.com/OXTBox/LIB_DEV)

A starter game: fly a ship, touch the gems, three levels. It is about 80 lines of xTalk, with comments, and meant to be changed.

**Try it**
- Copy `LIB_DEV/Game_Player_Kit/Vibecode3D_Play_MyGame.livecodescript` into `LIB_GAMES/Vibecode3D_Games`. Give the file a name of your own in place of `MyGame`, and change the word `MyGame` inside it to the same name.
- Refresh the Game Browser and pick it in the list.
- Change something, `"cyan"` to `"red"` for example, save, and start it again.

**What else changed in LIB_DEV**
- **A new test plays the starter from the first gem to level 2,** in a folder that holds only the opener, the window, the engine and the game. It shows how little a game needs. It passes in OXT-Beyond and in the older engine, without a window.
- **Messages you can read.** A player program built in OXT-Beyond closed without a word when something was missing. The launcher script now shows the message first. A program you built before needs a new build to get this. The stack it was built from is in the folder too.
- **The Game Browser** names the right stack to build when there is no player program yet.
- **The Priority Tube** (our task list) is up to date.

## Our tests got more honest

- **[LIB_MCP](https://github.com/OXTBox/LIB_MCP):** the first test after a cold start ran an empty script and reported that all was well. Windows programs, called while the test engine started, had swallowed the code. The code is read first now, and empty code is refused.
- **[LIB_SYSTEM](https://github.com/OXTBox/LIB_SYSTEM):** the test runner counts a test that prints nothing as failed, in every group. Ticket 0111 tells the story; 0109, 0110 and 0112 are closed.
- **[LIB_CITY](https://github.com/OXTBox/LIB_CITY):** the City Editor's test removes the city it saves, and leaves yours alone.

Which stack would you like to see as text first?
