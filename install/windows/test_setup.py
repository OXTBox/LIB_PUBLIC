#!/usr/bin/env python3
"""test_setup.py: try Vibecode3D-Setup on the real Windows, from WSL.

    python3 -I test_setup.py SETUP.exe WORKFOLDER       WORKFOLDER: a new folder on a Windows drive (a few hundred MB); left there

Everything goes into WORKFOLDER; shortcuts too, and the registry entry under HKCU\\Software\\Vibecode3D_Setup_Test (/test).
"""
import subprocess, sys, time, zipfile
from pathlib import Path

setup, work = Path(sys.argv[1]), Path(sys.argv[2])
if work.exists():
    sys.exit("STOP: %s is there already" % work)
work.mkdir(parents=True)
bad = 0


def ck(what, got, want=True):
    global bad
    ok = got == want
    bad += not ok
    print("PASS" if ok else "FAIL", what, "" if ok else "got %r want %r" % (got, want))


def win(p):
    return subprocess.run(["wslpath", "-w", str(p)], capture_output=True, text=True).stdout.strip()


def ps(code):
    return subprocess.run(["powershell.exe", "-NoProfile", "-Command", code], capture_output=True, text=True, cwd="/mnt/c").stdout.replace("\r", "").strip()


def run(exe, *args):
    # through Start-Process -Wait: the exit code, and no window
    a = ",".join("'\"%s\"'" % x if not x.startswith("/") else "'%s'" % x for x in args)
    return ps("(Start-Process -FilePath '%s' -ArgumentList %s -Wait -PassThru).ExitCode" % (win(exe), a))


def wait(cond, sec=60):
    t = time.time()
    while time.time() - t < sec and not cond():
        time.sleep(0.5)
    return cond()


TEST = win(work / "test")
KEY = r"HKCU:\Software\Vibecode3D_Setup_Test"
start, desk = work / "test/StartMenu/Vibecode3D", work / "test/Desktop"
to = work / "a b (x86)/Vibecode3D"      # spaces and brackets, as in Program Files (x86)
game = "vibeapps/common/Bat Duel/Vibecode3D_Play_BatDuel.livecodescript"


def install(folder, *more):
    return run(setup, "/quiet", "/test", TEST, "/folder", win(folder), *more)


def files(d):
    return {f.relative_to(d).as_posix() for f in d.rglob("*") if f.is_file()} if d.exists() else set()


ck("no old test entry in the registry", ps("Test-Path '%s'" % KEY), "False")
ck("installs", install(to), "0")
first = files(to)
ck("the program, the uninstaller, the licence", {"Vibecode3D.exe", "Uninstall.exe", "LICENSE.txt", "START_HERE.txt"} <= first)
ck("67 titles", len(list(to.glob("vibeapps/common/*/game.txt"))) - 1, 67)
ck("the log names every file", {x.split("\t")[0].replace("\\", "/") for x in (to / "uninstall.log").read_text(encoding="utf-8").splitlines() if x[0] != "#"} == first)
ck("Start Menu and Desktop", sorted(f.name for f in [*start.iterdir(), *desk.iterdir()]), ["Uninstall Vibecode3D.lnk", "Vibecode3D.lnk", "Vibecode3D.lnk"])
ck("the shortcut points to it", ps("(New-Object -ComObject WScript.Shell).CreateShortcut('%s').TargetPath" % win(desk / "Vibecode3D.lnk")), win(to / "Vibecode3D.exe"))
ck("the registry entry", ps("(Get-ItemProperty '%s').InstallLocation" % KEY), win(to))

other = work / "other"
other.mkdir()
(other / "my letter.txt").write_text("mine")
ck("a folder with other things: refused", install(other), "1")
ck("  and nothing touched", files(other), {"my letter.txt"})
ck("a whole drive: refused", run(setup, "/quiet", "/test", TEST, "/folder", "V:/"), "1")
ck("no full folder: refused", run(setup, "/quiet", "/test", TEST, "/folder", "games"), "1")
ck("an unknown word: refused", run(setup, "/quiet", "/what"), "2")

plain = (to / game).read_bytes()
(to / game).write_bytes(plain + b"\n-- mine\n")
(to / "vibeapps/common/Bat Duel/my level.txt").write_text("my level")
log = to / "uninstall.log"
log.write_text(log.read_text(encoding="utf-8") + "vibeapps\\common\\Gone Game\\old.txt\t\n", encoding="utf-8")
(to / "vibeapps/common/Gone Game").mkdir()
(to / "vibeapps/common/Gone Game/old.txt").write_text("from the last version")
ck("installs over itself", install(to, "/nodesktop"), "0")
ck("  the game is new again", (to / game).read_bytes() == plain)
ck("  the changed one is kept beside it", (to / (game + ".yours")).read_bytes() == plain + b"\n-- mine\n")
ck("  a title that is no more is gone, folder too", (to / "vibeapps/common/Gone Game").exists(), False)
ck("  nothing else is different", files(to) ^ first, {game + ".yours", "vibeapps/common/Bat Duel/my level.txt"})

with open(log, "a", encoding="utf-8") as f:
    f.write("..\\..\\other\\my letter.txt\t\n")
run(to / "Uninstall.exe", "/quiet", "/test", TEST)
time.sleep(6)
ck("a log that points outside: the file outside stays", (other / "my letter.txt").exists())
ck("  and the rest was removed", wait(lambda: not log.exists()))
(to / game).parent.mkdir(parents=True, exist_ok=True)
(to / game).write_bytes(b"left from before")
ck("installs where only the person's own files are left", install(to), "0")
ck("  a file of theirs under our name is kept", (to / (game + ".yours2")).read_bytes(), b"left from before")
(to / game).write_bytes(plain + b"\n-- mine again\n")
ck("uninstall starts", run(to / "Uninstall.exe", "/quiet", "/test", TEST), "0")
ck("the program goes", wait(lambda: not (to / "uninstall.log").exists()))
ck("only what is the person's own stays", files(to), {game, game + ".yours", game + ".yours2", "vibeapps/common/Bat Duel/my level.txt"})
ck("shortcuts are gone", start.exists() or bool(list(desk.iterdir())), False)
ck("the registry entry is gone", ps("Test-Path '%s'" % KEY), "False")

old = work / "old/Vibecode3D"      # as vibeinstall.py leaves it: full paths in the log, some outside the folder
ck("a place for the old kind", install(old), "0")
names = [x.split("\t")[0] for x in (old / "uninstall.log").read_text(encoding="utf-8").splitlines() if x[0] != "#"]
(old / "data_root.txt").write_text("x")
(old / "uninstall.log").write_text("\r\n".join(win(old) + "\\" + n for n in names + ["data_root.txt"]) + "\r\n" + win(other / "my letter.txt") + "\r\n", encoding="utf-8")
ck("installs over the old kind", install(old), "0")
ck("  every file is there, the old extra one is gone", files(old), first)
ck("  the file outside stays", (other / "my letter.txt").exists())
run(old / "Uninstall.exe", "/quiet", "/test", TEST)
ck("  and it uninstalls whole", wait(lambda: not old.exists()))

two = work / "clean/Vibecode3D"
ck("a second place", install(two), "0")
run(two / "Uninstall.exe", "/quiet", "/test", TEST)
ck("nothing changed: the whole folder goes", wait(lambda: not two.exists()))
ck("the uninstaller's own copy goes", wait(lambda: ps("@(Get-ChildItem $env:TEMP -Directory -Filter 'Vibecode3D_*' | ? { Test-Path ($_.FullName + '\\Uninstall.exe') }).Count") == "0", 15))
print("%d failed" % bad)
sys.exit(bool(bad))
