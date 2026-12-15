# OXTBox: the owner's first menus made with the Menu Screen Maker (14 Dec 2026)

The Menu Screen Maker's owner designed a set of menus with it, and they now ship as examples in
`LIB_SCREENS/Data/Default/MyGame/Screens`. Open any of them in the Maker to see how it is made.

**List examples: each one is a list that fills itself**
- `Levels_List_Example.txt`: Back, and a line for each level ("No levels" when there are none).
- `Character_List_Menu_Example.txt`: a line for each character.
- `Saved_Game_Menu_Example.txt`: a line for each saved game.
- `High_Score_Menu_Example.txt`: a line for each high score.
- `Games_List_Menu_Example.txt`: a line for each game.
- In each one, Back needs a saved game, so a new player sees it grey. Use Preview Init and Active in the Maker to see both.

**Main menus**
- `Phlorescent_Main_Menu.txt`, `Stencil_Main_Menu.txt`: two looks for Continue, Screen, Sound, Controls, Restart, Exit.
- `Scrolling_2_Lines_Main_Menu.txt`: the same menu showing two lines at a time, to try the scrolling.
- `Example.txt`, re-saved in vector letters.

**Next:** these list menus will be tried on a real game. The game uDead plays itself through its 30 maps, so the lists get real levels,
characters and high scores.
