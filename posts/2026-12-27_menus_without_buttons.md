# Tab belongs to the game again: menus without buttons (27 Dec 2026)

In Generica, our turn-based space strategy game, Tab should jump to the next piece of news. Instead it walked through the menus. A real play test found it, and the fix went into the library that builds our windows, so every window made with it gains.

**What changed for a player of Generica**
- **Tab goes to the next item of the news.** In a text field, or while a question is open, it still goes from part to part.
- **New Game, Open, Save and Rename work from the menus in OXT-Beyond.** They did nothing there: the three dots at the end of their names were read wrongly.
- **"Save first?" names your game** and wraps when it is long.
- **The Down key** marks a ship again after a click in the lower list.

**What changed for people who build windows** ([LIB_GUI](https://github.com/OXTBox/LIB_GUI))
- **Menus and choices are drawn as graphics now.** The one popup button of the window is made, with its text, when you click. Nothing for Tab to land on.
- **A pick arrives in a handler you name yourself:** `menuPick.File pPick` for one menu, or `menuPick.MyStack pMenu, pPick` with a `switch` for all of them. Windows that use `guiDo` go on working.
- **New: `Gui.SetItems`** gives a menu or choice new items. Setting the text of the old button no longer works.
- **Words that are too wide for their box** get slightly smaller letters, or a second line where there is room.

**A small lesson:** we first opened the list on mouseDown. It closed again the moment the button was let go, so it opens on mouseUp.

**Under the hood**
- **[LIB_GENERICA](https://github.com/OXTBox/LIB_GENERICA):** the Tab handler, `menuPick.Generica`, word files read as UTF-8, room for the heading of a question window, 15 more checks in a test, notes.
- **[LIB_INPUT](https://github.com/OXTBox/LIB_INPUT):** the Controls window fills its list of layouts through `Gui.SetItems`. Update it together with LIB_GUI.
- **Tested** in OXT-Beyond, with a real mouse and keyboard too (the last step, from mouseDown to mouseUp, with scripts only), in the older engine without a window, and in our Python window.

How should a menu behave in a game: open on the press, or on the release?
