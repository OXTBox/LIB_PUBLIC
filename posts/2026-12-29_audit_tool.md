# Audit: what a test PC can tell us, in one file (29 Dec 2026)

When something went wrong on a second PC, we could only guess: a long message was cut off in the window, and the logs stayed on that machine. The coming installer, Setup 0.9.4, gets a small tool for that: **Audit**, in the Tools of the Vibecode3D Library.

**What it does.** Two lists side by side. What you move into the Collect List is collected when you press Collect: the program's logs, processor, graphics, memory, screen, folders, and the state of the AI port. You choose where the file is saved, a plain text file called `audit_<date>.md`. It sends nothing. Your user name and the computer's name are taken out, but a name inside a longer word can stay: read the file before you give it to anybody.

**You can change it.** Each line is one small xTalk script in a text file. "Edit" in the menu opens it in your text editor, "New..." makes one of your own, and a changed script counts the next time you press Collect. One that fails says why, and the others go on. Such a script can do whatever a program can, so only use ones you trust.

**The AI port.** The Library now writes in its log when the port goes on or off, and the whole reason when it does not start, such as a number that another program uses. Audit says whether the port is on, who listens there and whether it answers. It does not use or show the password.

**Tried** on one PC with Windows 10: every property, the port on, off and with its number taken, saving and cancelling. The second PC comes next. There is still no installer to download.

**Changed**
- [LIB_DEV](https://github.com/OXTBox/LIB_DEV/tree/main/Audit): the Audit tool with its nine scripts and its test; the Game Browser lists it; the Priority Tube follows.
- [LIB_INSTALLER](https://github.com/OXTBox/LIB_INSTALLER): Audit is packed, and the installer's test checks for it; START_HERE and the plan say so.
- [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC): the Library's log lines for the AI port, the change list of Setup 0.9.4, and a check of the downloads that skips tools a download does not have.
