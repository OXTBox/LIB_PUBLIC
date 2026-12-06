# OXTBox push notes: the Sequential Runner and user keybinds are online, and every push is now a post (6 Dec 2026)

From today every push to OXTBox comes with a post like this one, listing what changed, project by project, as you
would for a team that has to keep up. This push has six projects in it. The story behind most of it is in the
3 Dec post; its code goes online today, so this one lists the details that post left out.

**LIB_GIF: the Sequential Runner**
- **New:** the Sequential Runner itself. Open `livecode/SequentialRunner_Launcher.livecode`. It was called the
  Sequence Launcher for its first day, so older notes may use that name.
- **Correction to the 3 Dec post:** keys and clicks are logged only while an F11 recording is on, not all the time.
- A held Shift (run, in many games) no longer blocks F11 and F12.
- F11 in a raylib example is refused, with a message in the runner's bar, because the runner can't see into that
  window yet.
- A GIF plays at the speed its pictures were really taken, not at an assumed 10 a second.
- If ffmpeg fails, its error is kept in a text file beside the recording.
- GIF logs: every card shows the size of its GIF, and a new page lists the 30 biggest.

**LIB_INPUT: user keybinds**
- **New:** `livecode/lib_user_keybinds.livecodescript`, with 86 key names in `Input/Default/keybind_keys.txt`, a plan
  and an example file in `keybinds/`.
- `keybinds/CATALOGUE.md` lists the scripts that still have keys written into their code. Those are the ones to move
  over later, one at a time.
- **Fixed:** `Input.Profiles` lists profiles in alphabetical order with Default first. It used the disk's own order.

**LIB_BAT: posts**
- **New:** `forum_post.py`. It lists every change not online yet, and copies a post from LIB_PUBLIC to the right
  forum, once.

**LIB_PUBLIC: the post library**
- `posts/` stays the full library of posts. The new `posts/POSTED.tsv` says which forum each one went to.
- **raylib-xtalk has its own forum now**, at https://github.com/OXTBox/raylib-xtalk/discussions, with the six raylib
  posts from 30 Nov to 2 Dec. News about several projects stays in the OXTBox forum.

**LIB_SYSTEM: status and issues**
- Issue 0052, opened and closed: the profile order above, and a walking test that passed or failed by luck. The lesson:
  a test that steps a game by hand must let real time pass between steps.
- The status page and the list of libraries are up to date to 3 Dec.

**LIB_DEV: the work list**
- Handoff notes for 3 Dec, and the finished tasks marked done.
- New tasks: F11 and F12 inside raylib windows, and tools whose window doesn't show when the runner opens them.

**Known problems**
- The BitEditor and the Audio window don't show when the runner opens them.
- The runner's fixed GIF step hasn't been seen working in a real run yet.

**Next**
- Find out why those tools don't show.
- LIB_MENU: tell which xTalk program it's running in, and give popup buttons text that stands out.
- F11 and F12 in the raylib examples.
