# The Priority Tube no longer freezes on a comment

31 December 2026

The Priority Tube shows our to-do list as bubbles in a glass tube. This week it froze when a comment was left on a bubble: the question window it opened locked the Tube and could not be answered.

**What changed**
- **LIB_DEV:** comments are now typed in a box inside the Tube's own window. Return saves, Shift+Return starts a new line, Esc cancels. While you type, the Tube's single-key commands (R, T, U, Delete) belong to your text. After saving, the Tube reads the file back; if the comment is not there, your words stay on screen.
- **LIB_SYSTEM:** ticket 0122 tells what happened, and how to see what a stuck program is waiting for.
- The Tube's list has two new entries and its newest notes.

**Tested:** 67 checks on each of two xTalk engines, a look at the box in OXT-Beyond, and the full test set: 293 of 296 parts pass, and the other three have older tickets.

**Not fixed yet:** the Project Map, On Git or Not, the Status Browser and the Game Browser still use the old question window. They are on the list.
