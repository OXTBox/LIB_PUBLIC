#!/usr/bin/env python3
"""vibeinstall: lay out a Steam-style install of Vibecode3D and its games on a drive, and check it.

The drive (default V:, /mnt/v in WSL) is treated as an ordinary Windows PC. This program does
what an installer would do, writes down every file it made (uninstall.log, like NSIS), and
models the lookups the launcher and each game make, so escape_sim.py can break the install the
way real people do and see what still works.

  python3 -I vibeinstall.py install   [--drive /mnt/v] [--user NAME] [--include-held]
  python3 -I vibeinstall.py verify    [--drive /mnt/v] [--user NAME]
  python3 -I vibeinstall.py status    [--drive /mnt/v]
  python3 -I vibeinstall.py uninstall [--drive /mnt/v] [--purge]
  python3 -I vibeinstall.py manifests [--drive /mnt/v]    (rebuild appmanifests from each game.txt)
  python3 -I vibeinstall.py catalog                       (rebuild catalog.tsv from LIB_GAMES)
  python3 -I vibeinstall.py promote --games KEY[,KEY]     (the owner approved a beta: out of BETAS,
                                                           catalog, installed game.txt, manifests)
  python3 -I vibeinstall.py comfygames [--drive /mnt/v]   (the Comfy Games app on its own, apart from
                                                           the Library: LIB_COMFY/PLAN_STANDALONE.md)

The public games come from LIB_GAMES branch install-findfile (the games' Game.FindFile, LAYOUT
5.1) while it exists, else from main. Library paths on the exe's own drive are written relative
to the exe; portable.txt beside the exe keeps settings, cache and the Data folder beside it.

--user NAME: a persona from LIB_USERS/personas/personas.tsv, whose profile is V:\\Users\\NAME.
Without it the profile is the drive root itself (V:\\AppData, V:\\Documents), as the owner set up.
Nothing is written to the real Windows registry; what would be is in _simulated_registry.reg.
"""
import argparse, csv, datetime, io, os, re, shutil, subprocess, sys, tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECTS = os.environ.get("VIBE_PROJECTS") or os.path.abspath(os.path.join(HERE, "..", ".."))
GAMES_REPO = os.path.join(PROJECTS, "LIB_GAMES")
ENGINE_BUILD = os.path.join(PROJECTS, "Vibecode3D", "standalone", "VibeCode3D", "Windows x86-64")
PERSONAS = os.path.join(PROJECTS, "LIB_USERS", "personas", "personas.tsv")
CATALOG = os.path.join(HERE, "catalog.tsv")

PRODUCT = "Vibecode3D"
VERSION = "0.1.0-sim"
APPS_DIR = "vibeapps"                       # Steam: steamapps
COMMON_ID = 1000                            # Steam: 228980 "Steamworks Common Redistributables"
DEV_PREFIX = "LIB_GAMES/Vibecode3D_Games/"  # where the games' FindFile looks today
REPO_PREFIX = "Vibecode3D_Games/"         # the same folder inside the LIB_GAMES repo
OWNER_ONLY = "//wsl$/Ubuntu/home/igame3d/projects/"   # their last fallback: the owner's PC only
PUBLIC_REF = "install-findfile"   # merged into main on 16 Nov: gone, so src_ref() uses main

# ---------------------------------------------------------------- paths


class Machine:
    """A Windows PC whose system drive is a folder in WSL (default /mnt/v = V:)."""

    def __init__(self, drive="/mnt/v", user=None, letter=None, exe_dir=None):
        self.drive = drive.rstrip("/")
        self.exe_dir = exe_dir            # where the exe runs from (default: install_dir)
        self.letter = letter or ("V" if self.drive == "/mnt/v" else "V")
        self.user = user
        self.drives = {self.letter: self.drive}     # other letters: add_drive
        self.persona = load_persona(user) if user else {}
        home = self.drive if not user else os.path.join(self.drive, "Users", user)
        self.home = home
        self.roaming = os.path.join(home, "AppData", "Roaming")
        self.local = os.path.join(home, "AppData", "Local")
        self.locallow = os.path.join(home, "AppData", "LocalLow")
        redirect = self.persona.get("documents", "")
        self.documents = os.path.join(home, *redirect.split("\\")) if redirect else os.path.join(home, "Documents")
        self.desktop = os.path.join(home, "Desktop")
        self.public_desktop = os.path.join(self.drive, "Users", "Public", "Desktop")   # every account
        self.downloads = os.path.join(home, "Downloads")
        self.program_files = os.path.join(self.drive, "Program Files (x86)")
        self.start_menu = os.path.join(self.drive, "ProgramData", "Microsoft", "Windows", "Start Menu", "Programs")

    # where things go
    @property
    def install_dir(self):
        return os.path.join(self.program_files, PRODUCT)

    @property
    def library(self):
        return os.path.join(self.install_dir, APPS_DIR)

    @property
    def exe_folder(self):
        return self.exe_dir or self.install_dir

    @property
    def portable(self):               # portable.txt beside the exe: everything stays beside it
        return os.path.isfile(os.path.join(self.exe_folder, "portable.txt"))

    @property
    def settings_dir(self):           # per-user settings, roams with the profile
        if self.portable:
            return os.path.join(self.exe_folder, "Settings")
        return os.path.join(self.roaming, PRODUCT)

    @property
    def cache_dir(self):              # this machine only: logs, crash dumps, cache
        if self.portable:
            return os.path.join(self.exe_folder, "Cache")
        return os.path.join(self.local, PRODUCT)

    @property
    def data_root_default(self):      # LIB_DATA: Documents/Data (portable: Data beside the exe)
        if self.portable:
            return os.path.join(self.exe_folder, "Data")
        return os.path.join(self.documents, "Data")

    def add_drive(self, letter, path):
        os.makedirs(path, exist_ok=True)
        self.drives[letter.upper()] = path.rstrip("/")

    def win(self, path):
        """WSL path -> Windows path, on whichever simulated drive holds it."""
        for letter, root in sorted(self.drives.items(), key=lambda kv: -len(kv[1])):
            if path == root or path.startswith(root + "/"):
                rel = os.path.relpath(path, root)
                return letter + ":\\" + ("" if rel == "." else rel.replace("/", "\\"))
        return path

    def drive_of(self, path):
        """The letter of the simulated drive that holds a WSL path."""
        for letter, root in sorted(self.drives.items(), key=lambda kv: -len(kv[1])):
            if path == root or path.startswith(root + "/"):
                return letter
        return None

    def lib_path(self, folder, exe_dir=None):
        """How a library folder is written down: relative to the exe when on the same drive
        (a USB stick that comes up as another letter still works), else with its letter."""
        exe_dir = exe_dir or self.exe_folder
        if self.drive_of(folder) and self.drive_of(folder) == self.drive_of(exe_dir):
            return os.path.relpath(folder, exe_dir).replace("/", "\\")
        return self.win(folder)

    def lib_resolve(self, written, exe_dir=None):
        """A library path as written (relative to the exe, or with a letter) -> WSL path."""
        if re.match(r"^[A-Za-z]:", written) or written.startswith("\\\\"):
            return self.wsl(written)
        return os.path.normpath(os.path.join(exe_dir or self.exe_folder, written.replace("\\", "/")))

    def wsl(self, winpath):
        p = winpath.replace("\\", "/")
        root = self.drive
        if re.match(r"^[A-Za-z]:", p):
            root = self.drives.get(p[0].upper(), "/nonexistent-drive-" + p[0].upper())
            p = p[2:]
        return root + "/" + p.lstrip("/")


def load_persona(name):
    if not os.path.exists(PERSONAS):
        return {}
    with open(PERSONAS, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["username"] == name or row["id"] == name:
                return row
    return {}          # someone not in the list: an ordinary profile


# ---------------------------------------------------------------- the catalog

TOOLS = {"Simple_Test1", "Simple_Test2", "Ig3dEditor", "Face", "demo", "uDead_CullTest"}
# what the games load from other LIBs, shipped in Vibecode3D Common as <LIB>/<path>
# (LIB_MOCAP/library holds Animazoo-derived clips: rights unsettled, fine on this drive, a
#  release blocker for a public build)
COMMON_LIBS = [("LIB_BIT", "main", "livecode"), ("LIB_BIT", "main", "editor/maps/amazing_couple_mazes"), ("LIB_MAP", "main", "livecode"),
               ("LIB_MOCAP", "main", "library"), ("LIB_MOCAP", "main", "livecode"),
               ("LIB_GENERICA", "main", "sets"), ("LIB_MCP", "main", "assets")]
DATA_DIRS = {"Antack": ["Antack"], "BatDuel": ["BatDuel"], "RockField": ["RockField"],
             "CityShield": ["CityShield"], "CrossTraffic": ["CrossTraffic"], "DeepDive": ["DeepDive"], "LongWorm": ["LongWorm"], "SkyRaiders": ["SkyRaiders"],
             "SoftLanding": ["SoftLanding"], "StackDown": ["StackDown"], "VineRun": ["VineRun"], "WallBreaker": ["WallBreaker"],
             "Thrmnlra": ["Thrmnlra"], "uDead": ["uDead"], "uDead_CullTest": ["uDead"],
             "VectorToss": ["VectorToss", "Animations", "PromptGlaze"], "PhotonBall": ["PhotonBall", "Animations", "PromptGlaze"]}
REFS = ["main"]      # every branch was merged on 16 Nov (owner: merge everything): all games are on main
# still betas (the Library's Betas list) until the owner promotes them. 18 Nov 2026 the owner
# approved the rest of the road trip games and Vector Toss (GAME_NOTES); these three keep open notes
BETAS = {"DeadDays", "GridSprint", "InterceptorRun", "PhotonBall"}
# betas that so far live only on their own LIB_GAMES branch (not on main): key -> branch.
# PhotonBall: Vector Toss made dangerous (20 Nov 2026, branch photon-ball, waiting for the owner)
BETA_BRANCHES = {}                  # PhotonBall is on main (27 Dec: the row still took the older branch copy)
# held back from shipping (still in catalog.tsv, never installed). Ig3dEditor: owner, 16 Nov:
# it ships as the standalone edition (LIB_EDITOR main; the earlier one is tag edition/known-works)
HOLD = {"Ig3dEditor"}
# listed after every other title in the Library (game.txt "listed last"): p1-26, 23 Nov
LAST = {"DotMaze"}
# titles whose home moved out of LIB_GAMES (owner, 16 Nov): key -> (repo, ref, folder of the script)
HOMES = {"GeneticAnomaly": ("LIB_GAD", "main", "GeneticAnomaly/", []),
         "Ig3dEditor": ("LIB_EDITOR", "main", "iGame3D_XT/", ["Tools", "Data", "Help_2008"])}
# iGame3D XT's model tools, shared in Vibecode3D Common/Tools (DeadDays builds its city with them)
COMMON_TOOLS = ("LIB_EDITOR", "main", "iGame3D_XT/Tools")


def git(*args, cwd=GAMES_REPO, binary=False):
    out = subprocess.run(["git", *args], cwd=cwd, capture_output=True, check=True)
    return out.stdout if binary else out.stdout.decode("utf-8")


def pretty(key):
    special = {"uDead": "uDead", "Ig3dEditor": "iGame3D XT", "VectorPong3D": "Vector Pong 3D",   # iGame3D XT: owner, 16 Nov
               # p1-26 (23 Nov): the fast lean Dot Maze (30 fps) takes the name, the slow original moves to the end
               "DotMazeLean": "Dot Maze", "DotMaze": "Dot Maze Original",
               "ConeProbe3D": "Cone Probe 3D", "LanternLadders": "Lantern and Ladders", "uDead_CullTest": "uDead Hiding Test"}
    if key in special:
        return special[key]
    s = key.replace("_", " ")
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", s)
    return s[:1].upper() + s[1:]


_SRC = {}


def src_ref(ref):
    """Where a public game is installed from: PUBLIC_REF (the Game.FindFile branch) while it
    exists, else main. Betas come from their own branch."""
    if ref != "main":
        try:
            git("rev-parse", "--verify", "-q", ref)
            return ref
        except subprocess.CalledProcessError:
            pass                       # a fresh download has only main (tg-13, 27 Dec)
    if "main" not in _SRC:
        try:
            git("rev-parse", "--verify", "-q", PUBLIC_REF)
            _SRC["main"] = PUBLIC_REF
        except subprocess.CalledProcessError:
            _SRC["main"] = "main"
    return _SRC["main"]


def blob_id(ref, path):
    return git("rev-parse", f"{ref}:{path}").strip()


def build_catalog():
    old = {}
    if os.path.exists(CATALOG):
        with open(CATALOG, encoding="utf-8") as f:
            old = {r["key"]: r for r in csv.DictReader(f, delimiter="\t")}
    found = {}
    for ref in REFS:
        for name in git("ls-tree", "--name-only", ref, REPO_PREFIX).split():
            m = re.match(r".*/Vibecode3D_Play_(.+)\.livecodescript$", name)
            if m:
                found.setdefault(m.group(1), []).append((ref, blob_id(ref, name)))
    for key, ref in BETA_BRANCHES.items():
        if key in found:
            continue
        try:
            found[key] = [(ref, blob_id(ref, f"{REPO_PREFIX}Vibecode3D_Play_{key}.livecodescript"))]
        except subprocess.CalledProcessError:
            pass                       # the branch is gone (merged or deleted): nothing to list
    # titles that live in another repository (HOMES) are listed whether or not LIB_GAMES still has
    # a copy (16 Nov: once the old branches were merged, GeneticAnomaly and iGame3D XT vanished)
    for key in HOMES:
        found.setdefault(key, [("main", "home:" + HOMES[key][0])])
    rows, next_id = [], max([int(r["appid"]) for r in old.values()] + [COMMON_ID]) + 10
    for key in sorted(found, key=str.lower):
        main_blob = dict(found[key]).get("main")
        refs = [r for r, b in found[key] if r == "main" or b != main_blob]   # a beta only if it differs
        if key in old:
            appid = old[key]["appid"]
        else:
            appid, next_id = str(next_id), next_id + 10
        rows.append({"appid": appid, "key": key, "name": pretty(key),
                     "kind": "tool" if key in TOOLS else "game",
                     "branch": "beta" if key in BETAS else ("public" if ("main" in refs or key in HOMES) else "beta"),
                     "ref": HOMES[key][1] if key in HOMES else ("main" if "main" in refs else refs[0]),
                     "betas": "" if key in HOMES else ",".join(r for r in refs if r != "main"),
                     "data": ",".join(DATA_DIRS.get(key, []))})
    with open(CATALOG, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return rows


def read_catalog():
    if not os.path.exists(CATALOG):
        return build_catalog()
    with open(CATALOG, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


# ---------------------------------------------------------------- install


class Log:
    def __init__(self, m):
        self.m, self.lines = m, []

    def made(self, path):
        self.lines.append(self.m.win(path))
        return path


def write(log, path, text, newline="\r\n"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline=newline) as f:
        f.write(text)
    log.made(path)


def kv(d):
    """Valve's KeyValues look, kept simple: "key"<TAB><TAB>"value"."""
    return "".join(f'\t"{k}"\t\t"{v}"\n' for k, v in d.items())


def write_libraryfolders(m, library, folders, log=None, exe_dir=None):
    """libraryfolders.txt in a library: the OTHER libraries (the one beside the exe is always
    first and implied). Each path relative to the exe when on its drive, else with its letter."""
    body = '"libraryfolders"\n{\n'
    for i, f in enumerate(folders):
        body += f'\t"{i}"\n\t{{\n' + kv({"path": m.lib_path(f, exe_dir)}).replace("\t\"", "\t\t\"") + "\t}\n"
    body += "}\n"
    path = os.path.join(library, "libraryfolders.txt")
    if log:
        write(log, path, body)
    else:
        os.makedirs(library, exist_ok=True)
        open(path, "w", encoding="utf-8").write(body)


def extract(ref, gitpath, dest, log, repo=GAMES_REPO):
    """Copy a folder of a LIB repo at ref into dest (no checkout, the owner's copy untouched)."""
    data = git("archive", "--format=tar", ref, gitpath, binary=True, cwd=repo)
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        for mem in t.getmembers():
            if not mem.isfile():
                continue
            rel = mem.name[len(gitpath):].lstrip("/")
            out = os.path.join(dest, rel)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as f:
                f.write(t.extractfile(mem).read())
            log.made(out)


# what the launcher loads to play a game, from the owner's projects (working copies)
ENGINE_FILES = [
    ("xt3D_Raylib_Livecode_Bridge/testbench/vibe_engine_xt3d.livecodescript", "vibe_engine_xt3d.livecodescript"),
    ("LIB_DEV/livecode/game_player.livecodescript", "game_player.livecodescript"),
    ("LIB_GAMES/tools/GameNotes.livecodescript", "GameNotes.livecodescript"),
]
# the libraries the game player finds beside the game (Player.FindLib looks in Vibecode3D Common too, 29 Nov
# 2026): the loading screen, the pause screen + ... > Options (LIB_SCREENS), the saved options (LIB_CONFIG).
# From the working copies, as the engine files: Vibecode3D Common/<LIB>/<path>
PLAYER_LIBS = ["LIB_LOADING_SCREEN/livecode/lib_loading.livecodescript",
               "LIB_SCREENS/default/lib_screens.livecodescript",
               "LIB_SCREENS/default/script_errors.txt",          # s1-14: a menu script's mistakes in words
               "LIB_SCREENS/Data/GUI/Menus/default_pause.txt",   # s1-16: the pause screen is a menu file
               # s1-18: the ready-made screens a menu can open
               "LIB_SCREENS/Data/GUI/Menus/default_game_over.txt",
               "LIB_SCREENS/Data/GUI/Menus/default_levels.txt",
               "LIB_SCREENS/Data/GUI/Menus/default_characters.txt",
               "LIB_SCREENS/Data/GUI/Menus/default_difficulty.txt",
               "LIB_SCREENS/Data/GUI/Menus/default_load_game.txt",
               "LIB_SCREENS/Data/GUI/Menus/default_save_game.txt",
               "LIB_SCREENS/Data/GUI/Menus/default_high_scores.txt",
               "LIB_SCREENS/Data/GUI/Menus/default_how_to_play.txt",
               "LIB_SCREENS/Data/GUI/Menus/default_credits.txt",
               "LIB_SCREENS/Data/GUI/Menus/uDead_pause.txt",     # s1-25: uDead's own pause screen (its robot run's lists)
               "LIB_SCREENS/Data/GUI/Screen_Options/default_screen_options_page.txt",   # s1-17: the Screen page
               "LIB_EDITOR/entity_editor/entity_editor.livecodescript",                 # ef-01: EFFECTS opens it beside the game
               "LIB_SCREENS/Data/GUI/Sound_Options/default_sound_options_page.txt",     # s1-17: the Sound page
               "LIB_SCREENS/Data/GUI/Keybind_Editor/default_keybind_editor_page.txt",   # s1-26: the Controls page
               "LIB_CONFIG/livecode/lib_config.livecodescript",
               "LIB_RAYCAST/livecode/lib_raycast.livecodescript",        # Corridor Lab draws with it (27 Dec: all games ship)
               "LIB_POWERBAR/livecode/lib_powerbar.livecodescript",      # Cone Probe 3D's power bar
               "LIB_EMITTERS/livecode/lib_emitters.livecodescript",      # Meadow Marsh's spells (and powers/ below)
               "LIB_BIT/editor/livecode/lib_cellmap.livecodescript",     # Amazing Couple's mazes (tg-13, 27 Dec: it did not start)
               "LIB_BIT/editor/data/tags_default.txt",
               "LIB_FONT/Data/Scripts/GUI/Text/letters.txt",     # fo-03: the line letters of the games, menus and the Sequencer
               # a game's own keys (LIB_INPUT, owner 16 Dec 2026: CONTROLS was grey in installed copies): the library, its
               # key names and presets, the keys window (LIB_GUI + LIB_THEME draw it), LIB_DATA where the keys are kept
               "LIB_INPUT/livecode/lib_input.livecodescript",
               "LIB_INPUT/Input/Default/names.txt",
               "LIB_INPUT/Input/Default/keybind_keys.txt",
               "LIB_INPUT/gui/input_app.gui",
               "LIB_INPUT/gui/input_dev.gui",
               "LIB_GUI/livecode/lib_gui.livecodescript",
               "LIB_THEME/livecode/lib_theme.livecodescript",
               "LIB_DATA/livecode/lib_data.livecodescript"]
# whole folders of small text files the libraries above read (every file in them)
PLAYER_LIB_FOLDERS = ["LIB_INPUT/Input/Default/Presets", "LIB_THEME/themes", "LIB_EMITTERS/powers"]
# the launcher standalone, saved by OXT-Beyond (LIB_PUBLIC/launcher/README.md)
# 64-bit only, so OXT-Beyond writes no "Windows x86-64" folder (owner, 23 Nov: 32-bit is never coming back)
LAUNCHER_DIR = os.path.join(PROJECTS, "LIB_PUBLIC", "launcher", "build", "Vibecode3D Library")
# the player logs to the owner's inbox; installed, it logs to the uErrorFile the launcher sets
PLAYER_LOG_OLD = 'GL.Projects() & "/LIB_LLMIN/LIB_DEV/GAME_PLAYER_ERRORS.txt"'
PLAYER_LOG_NEW = 'the uErrorFile of me'


TEXT_FILES = (".livecodescript", ".txt", ".tsv", ".gui", ".json", ".md", ".xml")


def file_bytes(path):
    """A project file as it goes into the install. Git on Windows hands text files out with Windows line ends,
    and the libraries read them raw, so every name got an invisible character at its end (27 Dec 2026: Meadow
    Marsh found no spells). Text goes in with plain line ends, as our own copies have them."""
    with open(path, "rb") as f:
        data = f.read()
    return data.replace(b"\r\n", b"\n") if path.lower().endswith(TEXT_FILES) else data


def copy_clean(src, dst):
    with open(dst, "wb") as f:
        f.write(file_bytes(src))


def install_player_libs(redist, log, say=print):
    rels = list(PLAYER_LIBS)
    for folder in PLAYER_LIB_FOLDERS:
        src_dir = os.path.join(PROJECTS, folder)
        if os.path.isdir(src_dir):
            rels += [folder + "/" + n for n in sorted(os.listdir(src_dir)) if os.path.isfile(os.path.join(src_dir, n))]
        else:
            say(f"  (Common: no {folder})")
    for rel in rels:
        src = os.path.join(PROJECTS, rel)
        if not os.path.isfile(src):
            say(f"  (Common: no {rel})")
            continue
        dst = os.path.join(redist, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        copy_clean(src, dst)
        log.made(dst)


def install_engine_files(dest, log, say=print):
    os.makedirs(dest, exist_ok=True)
    for rel, name in ENGINE_FILES:
        src = os.path.join(PROJECTS, rel)
        if not os.path.exists(src):
            say(f"  (Engine: no {rel})")
            continue
        text = open(src, encoding="utf-8").read()
        if name == "game_player.livecodescript":
            if PLAYER_LOG_OLD not in text:
                say("  (Engine: game_player's error log line changed; errors go to the owner's inbox)")
            text = text.replace(PLAYER_LOG_OLD, PLAYER_LOG_NEW)
        dst = os.path.join(dest, name)
        open(dst, "w", encoding="utf-8", newline="").write(text)
        log.made(dst)


# AUDIO (LIB_AUDIO: the mixer, Sounds... window, sound editor), LIB_SFX (the editor's sound maker:
# lib_sfx + the built xtsfx extension, Windows only) and the shared kit (LIB_SFX/kit: 42 sounds, 5 songs).
AUDIO_TEXT = [("LIB_AUDIO/livecode/lib_audio.livecodescript", "lib_audio.livecodescript"),
              ("LIB_AUDIO/livecode/lib_sound_edit.livecodescript", "lib_sound_edit.livecodescript"),
              ("LIB_SFX/livecode/lib_sfx.livecodescript", "lib_sfx.livecodescript")]
AUDIO_BIN = [("LIB_AUDIO/livecode/AUDIO.livecode", "AUDIO.livecode"),
             ("LIB_SFX/c/RFXGEN_LICENSE.txt", "xtsfx/RFXGEN_LICENSE.txt")]
XTSFX_EXT = os.environ.get("XTSFX_EXT", "/mnt/c/xtsfx/extension")   # made by LIB_SFX/build.bat
KIT = os.path.join(PROJECTS, "LIB_SFX", "kit")


def install_audio_files(engine_dir, base, log, say=print):
    """engine_dir gets lib_audio, lib_sound_edit, lib_sfx, AUDIO.livecode and xtsfx/ (the extension);
    base gets Sounds/<Category>/*.wav + KIT_RECIPE.txt (= LIB_SFX/kit/kit.txt) and Music/ (the engine finds them there, and AUDIO
    copies them once into the player's own Sounds folder)."""
    os.makedirs(engine_dir, exist_ok=True)
    for rel, name in AUDIO_TEXT + AUDIO_BIN:
        src = os.path.join(PROJECTS, rel)
        if not os.path.isfile(src):
            say(f"  (audio: no {rel})")
            continue
        dst = os.path.join(engine_dir, name)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        copy_clean(src, dst)
        log.made(dst)
    if os.path.isfile(os.path.join(XTSFX_EXT, "module.lcm")):
        for root, _dirs, files in os.walk(XTSFX_EXT):
            for fn in files:
                rel = os.path.relpath(os.path.join(root, fn), XTSFX_EXT)
                if not (fn.endswith((".lcm", ".lci", ".xml", ".dll"))):
                    continue
                dst = os.path.join(engine_dir, "xtsfx", rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                copy_unless_same(os.path.join(root, fn), dst, say)
                log.made(dst)
    else:
        say(f"  (audio: no built xtsfx extension in {XTSFX_EXT}: the sound editor says so; run LIB_SFX/build.bat)")
    n = 0
    for sub in ("Sounds", "Music"):
        src_dir = os.path.join(KIT, sub)
        if not os.path.isdir(src_dir):
            say(f"  (audio: no kit folder {src_dir})")
            continue
        for root, _dirs, files in os.walk(src_dir):
            for fn in files:
                src = os.path.join(root, fn)
                dst = os.path.join(base, sub, os.path.relpath(src, src_dir))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                if src.lower().endswith(TEXT_FILES):
                    copy_clean(src, dst)
                else:
                    copy_unless_same(src, dst, say)
                log.made(dst)
                n += 1
    if os.path.isfile(os.path.join(KIT, "kit.txt")):
        dst = os.path.join(base, "Sounds", "KIT_RECIPE.txt")   # not kit.txt: Windows sees KIT.txt as the same file
        copy_clean(os.path.join(KIT, "kit.txt"), dst)
        log.made(dst)
    return n


def play_cmd(game_dir_name):
    """Play <Game>.cmd: start this game without the launcher. Robust on purpose: no ( ) blocks,
    since "Program Files (x86)" closes them (the naive version is tried in escape_sim)."""
    return (
        "@echo off\r\n"
        "rem Play this game without the launcher. The engine is three folders up when installed;\r\n"
        "rem otherwise the path the launcher remembered in %APPDATA%\\Vibecode3D\\engine_path.txt.\r\n"
        "setlocal\r\n"
        "set \"GAME=%~dp0\"\r\n"
        "set \"ENGINE=%~dp0..\\..\\..\\Vibecode3D.exe\"\r\n"
        "if exist \"%ENGINE%\" goto run\r\n"
        "set \"ENGINE=\"\r\n"
        "rem engine_path.txt is UTF-8: without this, an accented or kanji path is not found\r\n"
        "chcp 65001 >nul\r\n"
        "if exist \"%APPDATA%\\Vibecode3D\\engine_path.txt\" set /p ENGINE=<\"%APPDATA%\\Vibecode3D\\engine_path.txt\"\r\n"
        "if not defined ENGINE goto none\r\n"
        "if exist \"%ENGINE%\" goto run\r\n"
        ":none\r\n"
        "echo Vibecode3D is not installed on this PC, or was moved.\r\n"
        "echo Get it from the Vibecode3D page, then run this file again.\r\n"
        "exit /b 2\r\n"
        ":run\r\n"
        "if defined VIBE_DRYRUN echo RUN \"%ENGINE%\" -game \"%GAME%\"& exit /b 0\r\n"
        "start \"\" \"%ENGINE%\" -game \"%GAME%\"\r\n")


def copy_unless_same(src, dst, say=print):
    """Copy a program file, unless the same one is there already. A running program is locked
    by Windows: then say so instead of stopping the install."""
    if os.path.isfile(dst) and os.path.getsize(dst) == os.path.getsize(src):
        with open(src, "rb") as a, open(dst, "rb") as b:
            if a.read() == b.read():
                return
    try:
        shutil.copy2(src, dst)
    except PermissionError:
        say(f"  {os.path.basename(dst)} is running (Windows locks it): close it, then install "
            "again. The rest is installed.")


def install(m, games=None, with_engine=True, quiet=False, include_held=False):
    log = Log(m)
    old_logf = os.path.join(m.install_dir, "uninstall.log")
    old_log = open(old_logf, encoding="utf-8").read().splitlines() if os.path.exists(old_logf) else []
    cat = [g for g in read_catalog() if (not games or g["key"] in games) and (include_held or g["key"] not in HOLD)]
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    say = (lambda *a: None) if quiet else print

    # 1. the program (read-only after install, like any Program Files app)
    os.makedirs(m.install_dir, exist_ok=True)
    if with_engine and os.path.isdir(ENGINE_BUILD):
        for root, _dirs, files in os.walk(ENGINE_BUILD):
            for fn in files:
                if fn.lower() == "vibecode3d.exe" and os.path.isfile(os.path.join(LAUNCHER_DIR, "Vibecode3D Library.exe")):
                    continue      # the old app: the Library program takes its place (below)
                src = os.path.join(root, fn)
                rel = os.path.relpath(src, ENGINE_BUILD)
                dst = os.path.join(m.install_dir, rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                if not (os.path.exists(dst) and os.path.getsize(dst) == os.path.getsize(src)):
                    shutil.copy2(src, dst)
                log.made(dst)
        exe = os.path.join(m.install_dir, "VibeCode3D.exe")
        if os.path.exists(exe) and m.win(exe) in log.lines:     # copied above (no Library build)
            os.replace(exe, os.path.join(m.install_dir, "Vibecode3D.exe"))
            log.lines[log.lines.index(m.win(exe))] = m.win(os.path.join(m.install_dir, "Vibecode3D.exe"))
    write(log, os.path.join(m.install_dir, "install.txt"),
          f"product\t{PRODUCT}\nversion\t{VERSION}\ninstalled\t{now}\n"
          f"library\t{m.win(m.library)}\n", "\r\n")
    write(log, os.path.join(m.install_dir, "_simulated_registry.reg"),
          "Windows Registry Editor Version 5.00\r\n\r\n"
          "; what a real installer writes; this simulation never imports it\r\n"
          "[HKEY_LOCAL_MACHINE\\SOFTWARE\\WOW6432Node\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\Vibecode3D]\r\n"
          f"\"DisplayName\"=\"{PRODUCT}\"\r\n\"DisplayVersion\"=\"{VERSION}\"\r\n"
          f"\"InstallLocation\"=\"{m.win(m.install_dir).replace(chr(92), chr(92) * 2)}\"\r\n"
          "\"UninstallString\"=\"(simulated: vibeinstall.py uninstall)\"\r\n\r\n"
          "[HKEY_CLASSES_ROOT\\vibecode3d]\r\n\"URL Protocol\"=\"\"\r\n"
          "; vibecode3d://run/<appid> starts a game, as steam://rungameid/<id> does\r\n")

    # 2. the library: vibeapps\common\<Game>, one appmanifest each (Steam's steamapps)
    common = os.path.join(m.library, "common")
    for sub in ("downloading", "temp", os.path.join("workshop", "content")):
        os.makedirs(os.path.join(m.library, sub), exist_ok=True)
    write_libraryfolders(m, m.library, [], log)
    # shared scripts every game may load: Steam's Common Redistributables
    redist = os.path.join(common, "Vibecode3D Common")
    extract(src_ref("main"), REPO_PREFIX + "Sequencer", os.path.join(redist, "Sequencer"), log)
    for repo, ref, sub in COMMON_LIBS:
        if not os.path.isdir(os.path.join(PROJECTS, repo)):     # not every project is public (tg-13, 27 Dec)
            say(f"  (Common: no {repo} project)")
            continue
        try:
            extract(ref, sub, os.path.join(redist, repo, sub), log, repo=os.path.join(PROJECTS, repo))
        except subprocess.CalledProcessError:
            say(f"  (Common: no {repo}/{sub} on {ref})")
    try:
        repo, ref, sub = COMMON_TOOLS
        extract(ref, sub, os.path.join(redist, "Tools"), log, repo=os.path.join(PROJECTS, repo))
    except subprocess.CalledProcessError:
        say("  (Common: no iGame3D XT tools)")
    # the engine the launcher plays games with (LIB_PUBLIC/launcher): Vibecode3D Common\Engine
    install_engine_files(os.path.join(redist, "Engine"), log, say)
    install_audio_files(os.path.join(redist, "Engine"), redist, log, say)
    install_player_libs(redist, log, say)
    if with_engine and os.path.isdir(LAUNCHER_DIR):        # the exe and its Externals, beside Vibecode3D.exe
        for root, _dirs, files in os.walk(LAUNCHER_DIR):
            for fn in files:
                if fn.lower().endswith(".lnk"):
                    continue                    # the owner's own shortcuts in the build folder
                src = os.path.join(root, fn)
                dst = os.path.join(m.install_dir, os.path.relpath(src, LAUNCHER_DIR))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                copy_unless_same(src, dst, say)
                log.made(dst)
        # the Library is the program now: Vibecode3D.exe (the Start Menu, the Desktop, every
        # "Play <Game>.cmd", engine_path.txt) is the same program, so no way in opens the old
        # Vibecode3D app, whose game list reads the owner's projects (16 Nov: it opened instead)
        lib_exe = os.path.join(LAUNCHER_DIR, "Vibecode3D Library.exe")
        if os.path.isfile(lib_exe):
            dst = os.path.join(m.install_dir, "Vibecode3D.exe")
            copy_unless_same(lib_exe, dst, say)
            log.made(dst)
    write(log, os.path.join(redist, "game.txt"),
          f"appid\t{COMMON_ID}\nname\tVibecode3D Common\nkind\tredist\nscript\t\n")
    write(log, os.path.join(m.library, f"appmanifest_{COMMON_ID}.txt"),
          '"AppState"\n{\n' + kv({"appid": COMMON_ID, "name": "Vibecode3D Common", "installdir": "Vibecode3D Common",
                                  "StateFlags": 4, "LastUpdated": now}) + "}\n")
    for g in cat:
        folder = os.path.join(common, g["name"])
        script = f"Vibecode3D_Play_{g['key']}.livecodescript"
        if g["key"] in HOMES:
            repo, ref_from, sub, _datas = HOMES[g["key"]]
            blob = git("show", f"{ref_from}:{sub}{script}", binary=True, cwd=os.path.join(PROJECTS, repo))
            ref_from = f"{repo} {ref_from}"
        else:
            ref_from = src_ref(g["ref"])
            blob = git("show", f"{ref_from}:{REPO_PREFIX}{script}", binary=True)
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, script), "wb") as f:
            f.write(blob)
        log.made(os.path.join(folder, script))
        # the game's own keys (LIB_INPUT actions file) beside its script: CONTROLS and its page need it (16 Dec 2026)
        keys = script[:-len(".livecodescript")] + ".input.txt"
        try:
            if g["key"] in HOMES:
                kblob = git("show", f"{HOMES[g['key']][1]}:{HOMES[g['key']][2]}{keys}", binary=True,
                            cwd=os.path.join(PROJECTS, HOMES[g["key"]][0]))
            else:
                kblob = git("show", f"{ref_from}:{REPO_PREFIX}{keys}", binary=True)
            with open(os.path.join(folder, keys), "wb") as f:
                f.write(kblob)
            log.made(os.path.join(folder, keys))
        except subprocess.CalledProcessError:
            pass                                    # most games have none
        if g["key"] in HOMES:
            repo, href, sub, datas = HOMES[g["key"]]
            for d in datas:
                try:
                    extract(href, sub + d, os.path.join(folder, d), log, repo=os.path.join(PROJECTS, repo))
                except subprocess.CalledProcessError:
                    say(f"  ({g['name']}: no {d} in {repo} {href})")
        for d in filter(None, g["data"].split(",")):
            ref = ref_from if REPO_PREFIX + d in git("ls-tree", "--name-only", ref_from, REPO_PREFIX).split() \
                else src_ref(g["betas"].split(",")[0] or "main")
            try:
                extract(ref, REPO_PREFIX + d, os.path.join(folder, d), log)
            except subprocess.CalledProcessError:
                say(f"  ({g['name']}: no {d} on {ref})")
        # self-describing: a loose copy of this folder still says what it is
        write(log, os.path.join(folder, "game.txt"),
              f"appid\t{g['appid']}\nname\t{g['name']}\nkind\t{g['kind']}\nscript\t{script}\n"
              f"data\t{g['data']}\nbranch\t{g['branch']}\nref\t{ref_from}\nengine\t{VERSION}\n"
              + ("listed\tlast\n" if g["key"] in LAST else ""))
        write(log, os.path.join(folder, f"Play {g['name']}.cmd"), play_cmd(g["name"]), "")
        write(log, os.path.join(m.library, f"appmanifest_{g['appid']}.txt"),
              '"AppState"\n{\n' + kv({"appid": g["appid"], "name": g["name"], "installdir": g["name"],
                                      "StateFlags": 4, "LastUpdated": now, "SizeOnDisk": len(blob),
                                      "BetaKey": g["betas"] if g["branch"] == "beta" else ""}) + "}\n")

    # 3. per-user: settings (Roaming), machine cache and logs (Local), the Data folder (Documents)
    # config.txt keeps the library's full path: it is how an exe copied out of its folder (or run
    # from a zip) still finds the library, so it can't be relative to the exe
    write(log, os.path.join(m.settings_dir, "config.txt"),
          f"user\t{m.user or 'default'}\nlibrary\t{m.win(m.library)}\nlanguage\tenglish\n"
          + ("portable\ttrue\n" if m.portable else ""))
    write(log, os.path.join(m.settings_dir, "engine_path.txt"), m.win(os.path.join(m.install_dir, "Vibecode3D.exe")), "")
    os.makedirs(os.path.join(m.cache_dir, "logs"), exist_ok=True)
    os.makedirs(os.path.join(m.cache_dir, "crashdumps"), exist_ok=True)
    write(log, os.path.join(m.cache_dir, "logs", "install.log"), f"{now} installed {len(cat)} titles\n")
    data = m.data_root_default
    if not os.path.exists(os.path.join(data, "ROOT.md")):
        write(log, os.path.join(data, "ROOT.md"),
              "# The Data folder\n\nWhere Vibecode3D keeps what you make and your saves "
              "(LIB_DATA). Saves: Users/<you>/Saves/<Game>/. Work/ is safe to empty.\n")
    for g in cat:
        os.makedirs(os.path.join(data, "Users", m.user or "default", "Saves", g["name"]), exist_ok=True)
        # tells: what the player asks the AI for, from the note box (` or F2) in the game
        # (GameNotes.livecodescript writes Games/<key>/LIB_LLM/tell_<YYYY-MM-DD_HHMMSS>.txt)
        os.makedirs(os.path.join(data, "Games", g["key"], "LIB_LLM"), exist_ok=True)
    if m.drive == "/mnt/" + m.letter.lower():
        # the simulated PC: the engine runs on the real Windows, whose Documents is not this
        # drive's, so point the install at this drive's Data folder (GameNotes reads it)
        write(log, os.path.join(m.install_dir, "data_root.txt"), m.win(data), "")

    # 4. shortcuts (real .lnk files when PowerShell is there): the Public Desktop and the shared
    # Start Menu, so every Windows account on the PC sees them
    shortcut(m, log, os.path.join(m.public_desktop, "Vibecode3D.lnk"), os.path.join(m.install_dir, "Vibecode3D.exe"))
    shortcut(m, log, os.path.join(m.start_menu, "Vibecode3D", "Vibecode3D.lnk"), os.path.join(m.install_dir, "Vibecode3D.exe"))

    # an update: what the last install made and this one didn't (an old shortcut place, a title
    # gone from the catalog) goes, as an updater would; settings and the Data folder never
    # (only on a whole install: a one-game repair keeps the rest)
    pruned = 0
    if not games:
        now_made = set(log.lines)
        for line in old_log:
            p = m.wsl(line)
            if not line or line in now_made or p.startswith((m.roaming, m.documents, m.local)):
                continue
            if os.path.isfile(p):
                os.remove(p)
                pruned += 1
                d = os.path.dirname(p)          # and folders left empty (a title held back)
                while d.startswith(m.library + "/") and os.path.isdir(d) and not os.listdir(d):
                    os.rmdir(d)
                    d = os.path.dirname(d)
    else:
        now_made = set(log.lines)
        log.lines += [ln for ln in old_log if ln and ln not in now_made]
    write(log, os.path.join(m.install_dir, "uninstall.log"), "\r\n".join(log.lines) + "\r\n", "")
    if pruned:
        say(f"  removed {pruned} files the last install made and this one doesn't")
    if with_engine and not os.path.isfile(os.path.join(m.install_dir, "Vibecode3D.exe")):
        say(f"  NO PROGRAM: there is no {os.path.join(LAUNCHER_DIR, 'Vibecode3D Library.exe')}; the games are "
            "installed, but nothing can start them")
    say(f"installed {len(cat)} titles + common into {m.win(m.install_dir)}; {len(log.lines)} files logged")
    return log


def shortcut(m, log, lnk, target):
    os.makedirs(os.path.dirname(lnk), exist_ok=True)
    ps = shutil.which("powershell.exe")
    if ps and m.drive == "/mnt/" + m.letter.lower():     # a real drive letter: a real .lnk
        cmd = (f"$s=(New-Object -ComObject WScript.Shell).CreateShortcut('{m.win(lnk)}');"
               f"$s.TargetPath='{m.win(target)}';$s.WorkingDirectory='{m.win(os.path.dirname(target))}';$s.Save()")
        r = subprocess.run([ps, "-NoProfile", "-Command", cmd], capture_output=True)
        if r.returncode == 0 and os.path.exists(lnk):
            log.made(lnk)
            return
    write(log, lnk[:-4] + ".url", f"[InternetShortcut]\r\nURL=file:///{m.win(target)}\r\n", "")


def kept_game_folders(m, installed):
    """Game folders in the library that hold a file the installer did not put there (a mod, a
    level the player made, a save): the uninstaller leaves the whole folder and its manifest."""
    keep = []
    common = os.path.join(m.library, "common")
    for name in safe_dirs(common):
        folder = os.path.join(common, name)
        for root, _d, files in os.walk(folder):
            if any(os.path.join(root, fn) not in installed for fn in files):
                keep.append(folder)
                break
    return keep


def safe_dirs(d):
    try:
        return sorted(x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x)))
    except OSError:
        return []


def uninstall(m, purge=False, say=print):
    """Do what real uninstallers do: remove the files in uninstall.log and empty folders, and
    leave settings, saves and anything added later (mods, logs) unless --purge. A game folder
    that holds a file the installer didn't put there is left whole, with its appmanifest
    (uninstall.kept lists them after a run)."""
    logf = os.path.join(m.install_dir, "uninstall.log")
    left, gone = [], 0
    uninstall.kept = []
    if os.path.exists(logf):
        with open(logf, encoding="utf-8") as f:
            logged = [ln for ln in f.read().splitlines() if ln]
        installed = {m.wsl(ln) for ln in logged}
        kept = [] if purge else kept_game_folders(m, installed)
        kept_ids = set()
        for k in kept:
            try:
                kept_ids.add(read_game_txt(k).get("appid", ""))
            except OSError:
                pass
        uninstall.kept = kept
        for line in logged:
            p = m.wsl(line)
            keep = not purge and (p.startswith(m.roaming) or p.startswith(m.documents) or p.startswith(m.local))
            keep = keep or any(p.startswith(k + "/") for k in kept)
            mf = re.match(r"appmanifest_(\d+)\.txt$", os.path.basename(p))
            keep = keep or bool(mf and mf.group(1) in kept_ids)
            if keep:
                left.append(line)
            elif os.path.exists(p):
                os.remove(p)
                gone += 1
        if os.path.exists(logf):
            os.remove(logf)
        if kept:
            # what is left is still a library: write down what it holds
            with open(os.path.join(m.library, "KEPT_BY_UNINSTALL.txt"), "w", encoding="utf-8") as f:
                f.write("These game folders held files Vibecode3D did not install, so they were kept:\n"
                        + "".join(m.win(k) + "\n" for k in kept))
            say(f"kept {len(kept)} game folder(s) holding your own files: "
                + ", ".join(os.path.basename(k) for k in kept))
    for top in (m.install_dir, os.path.join(m.start_menu, "Vibecode3D")) + ((m.settings_dir, m.cache_dir) if purge else ()):
        for root, dirs, files in os.walk(top, topdown=False):
            if not os.listdir(root):
                os.rmdir(root)
    stray = []
    for top in (m.install_dir, m.settings_dir, m.cache_dir, m.data_root_default):
        for root, _d, files in os.walk(top):
            stray += [m.win(os.path.join(root, fn)) for fn in files]
    say(f"removed {gone} files; left behind {len(stray)} (settings, saves, logs, anything added later)")
    return stray


# ---------------------------------------------------------------- the model: what the launcher and games find

# every quoted path into a LIB (no spaces: messages are not paths), e.g. "LIB_MAP/livecode/lib_map.livecodescript"
ASKS = re.compile(r'"(?:[^" ]*/)?(LIB_[A-Z]+/[^" ]*)"')


def game_folders(m, libraries=None):
    """Every game folder the launcher would list: each library's common\\*\\game.txt
    (self-describing, so a folder without its appmanifest is still found)."""
    out = []
    for lib in libraries or library_list(m):
        common = os.path.join(lib, "common")
        if not os.path.isdir(common):
            continue
        for name in sorted(os.listdir(common)):
            gt = os.path.join(common, name, "game.txt")
            if os.path.isfile(gt):
                out.append(os.path.join(common, name))
    return out


def library_list(m, exe_dir=None):
    """The library beside the exe, then those in its libraryfolders.txt (relative to the exe
    or with a drive letter)."""
    exe_dir = exe_dir or m.exe_folder
    first = os.path.join(exe_dir, APPS_DIR)
    libs = [first] if os.path.isdir(first) else []
    lf = os.path.join(first, "libraryfolders.txt")
    if os.path.exists(lf):
        for p in re.findall(r'"path"\s+"([^"]+)"', open(lf, encoding="utf-8").read()):
            lib = os.path.join(m.lib_resolve(p.replace("\\\\", "\\"), exe_dir), APPS_DIR)
            if lib not in libs and os.path.isdir(lib):
                libs.append(lib)
    return libs


def rebuild_manifests(m, libraries=None, now=None):
    """Manifests are a cache: game.txt in each folder is the truth. In every library, write an
    appmanifest for each game folder and remove the ones whose folder is gone.
    Returns (written, removed)."""
    now = now or datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    written = removed = 0
    for lib in libraries or library_list(m):
        common = os.path.join(lib, "common")
        have = {}
        for folder in game_folders(m, [lib]):
            g = read_game_txt(folder)
            if not g.get("appid"):
                continue
            script = os.path.join(folder, g.get("script", ""))
            size = os.path.getsize(script) if g.get("script") and os.path.isfile(script) else 0
            name = os.path.basename(folder)
            have[g["appid"]] = name
            with open(os.path.join(lib, f"appmanifest_{g['appid']}.txt"), "w", encoding="utf-8") as f:
                f.write('"AppState"\n{\n' + kv({"appid": g["appid"], "name": g.get("name", name), "installdir": name,
                                                  "StateFlags": 4, "LastUpdated": now, "SizeOnDisk": size,
                                                  "BetaKey": g.get("ref", "") if g.get("branch") == "beta" else ""}) + "}\n")
            written += 1
        for fn in os.listdir(lib) if os.path.isdir(lib) else []:
            mm = re.match(r"appmanifest_(\d+)\.txt$", fn)
            if mm and mm.group(1) not in have:
                os.remove(os.path.join(lib, fn))
                removed += 1
        del common
    return written, removed


def read_game_txt(folder):
    d = {}
    with open(os.path.join(folder, "game.txt"), encoding="utf-8") as f:
        for line in f:
            if "\t" in line:
                k, v = line.rstrip("\r\n").split("\t", 1)
                d[k] = v
    return d


def find_today(engine_file, rel, m, owner_pc):
    """FindFile as the games have it now: up to six folders up from the engine stack's file,
    then the owner's WSL projects folder (which exists on the owner's PC only)."""
    p = engine_file
    for _ in range(6):
        p = os.path.dirname(p)
        if not p or p == os.path.dirname(p):
            break
        if os.path.exists(os.path.join(p, rel)):
            return "found"
    if owner_pc and os.path.exists(os.path.join(PROJECTS, rel)):
        return "owner-pc-only"
    return "missing"


def find_proposed(game_dir, rel, libraries):
    """Proposed Game.FindFile: the game's own folder first (LIB_GAMES/Vibecode3D_Games/X -> X),
    then Vibecode3D Common in each library."""
    short = rel[len(DEV_PREFIX):] if rel.startswith(DEV_PREFIX) else rel
    if rel.startswith("LIB_EDITOR/iGame3D_XT/"):          # iGame3D XT carries its Data and Tools
        short = rel[len("LIB_EDITOR/iGame3D_XT/"):]
    if os.path.exists(os.path.join(game_dir, short)):
        return "found"
    for lib in libraries:
        c = os.path.join(lib, "common", "Vibecode3D Common")
        if os.path.exists(os.path.join(c, rel)) or os.path.exists(os.path.join(c, short)):
            return "found"
        # iGame3D XT's tools: LIB_EDITOR/iGame3D_XT/Tools/... is Vibecode3D Common/Tools/...
        if rel.startswith("LIB_EDITOR/iGame3D_XT/Tools") and os.path.exists(os.path.join(c, "Tools", rel[len("LIB_EDITOR/iGame3D_XT/Tools"):].lstrip("/"))):
            return "found"
    return "missing"


def verify(m, engine=None, libraries=None, owner_pc=True, quiet=False):
    """One row per game: can it start, and does each file it asks for get found, today and with
    the proposed lookup. Returns (rows, problems)."""
    engine = engine or os.path.join(m.install_dir, "Vibecode3D.exe")
    libs = libraries if libraries is not None else library_list(m)
    rows = []
    for folder in game_folders(m, libs):
        g = read_game_txt(folder)
        if g.get("kind") == "redist":
            continue
        script = os.path.join(folder, g.get("script", ""))
        row = {"game": g.get("name", os.path.basename(folder)), "start": "ok", "today": "ok",
               "proposed": "ok", "needs": ""}
        if not os.path.isfile(script):
            row["start"] = "no script"
        elif not os.path.isfile(engine):
            row["start"] = "no engine"
        else:
            txt = open(script, encoding="utf-8", errors="replace").read()
            asks = sorted(set(a for hit in ASKS.findall(txt) for a in hit.split(",") if a.startswith("LIB_")))
            # today = what the installed script does: Game.FindFile (it reads uScriptFile) looks in
            # its own folder and Vibecode3D Common first, then walks up, then the owner's PC
            new_lookup = "uScriptFile" in txt
            t = [(r, "found" if new_lookup and find_proposed(folder, r, libs) == "found"
                  else find_today(engine, r, m, owner_pc)) for r in asks]
            p = [(r, find_proposed(folder, r, libs)) for r in asks]
            if any(s == "missing" for _r, s in t):
                row["today"] = "MISSING " + str(sum(s == "missing" for _r, s in t))
            elif any(s == "owner-pc-only" for _r, s in t):
                row["today"] = "owner PC only"
            if any(s == "missing" for _r, s in p):
                row["proposed"] = "MISSING " + str(sum(s == "missing" for _r, s in p))
            row["needs"] = ", ".join(r.split("/")[0] for r, s in p if s == "missing" and not r.startswith(DEV_PREFIX))
        rows.append(row)
    problems = [r for r in rows if r["start"] != "ok" or r["today"] != "ok"]
    if not quiet:
        print(f"{len(rows)} titles in {len(libs)} libraries; engine {'found' if os.path.isfile(engine) else 'MISSING'}")
        for r in rows:
            if r["start"] != "ok" or r["today"] != "ok" or r["proposed"] != "ok":
                print(f"  {r['game']:<24} start {r['start']:<10} data today: {r['today']:<14} proposed: {r['proposed']}"
                      + (f"  (needs {r['needs']})" if r["needs"] else ""))
    return rows, problems


# ---------------------------------------------------------------- the Data folder (LIB_DATA's rules)

MOVED = "Moved to: "       # LIB_DATA's forwarding line in the default Data folder's ROOT.md


def set_data_root(m, folder):
    """Data.SetRoot: data_root.txt in the settings, and a forwarding line in the default
    Documents\\Data\\ROOT.md (LIB_DATA branch data-forwarding)."""
    os.makedirs(folder, exist_ok=True)
    os.makedirs(m.settings_dir, exist_ok=True)
    with open(os.path.join(m.settings_dir, "data_root.txt"), "w", encoding="utf-8") as f:
        f.write(m.win(folder).replace("\\", "/"))
    root_md = os.path.join(m.data_root_default, "ROOT.md")
    os.makedirs(m.data_root_default, exist_ok=True)
    keep = [ln for ln in (open(root_md, encoding="utf-8").read().splitlines() if os.path.exists(root_md) else ["# Data"])
            if not ln.startswith(MOVED) and not ln.startswith("The Data folder moved")]
    with open(root_md, "w", encoding="utf-8") as f:
        f.write("\n".join(keep).rstrip("\n") + "\n\nThe Data folder moved (Data.SetRoot). Every tool follows "
                "the line below when its saved choice is lost:\n" + MOVED + m.win(folder).replace("\\", "/") + "\n")


def data_root(m):
    """Data.Root: the saved choice, else the forwarding line in Documents\\Data\\ROOT.md when its
    folder is there, else Documents\\Data. Returns (folder, how)."""
    f = os.path.join(m.settings_dir, "data_root.txt")
    if os.path.exists(f):
        return m.wsl(open(f, encoding="utf-8").read().strip()), "data_root.txt"
    root_md = os.path.join(m.data_root_default, "ROOT.md")
    if os.path.exists(root_md):
        for ln in open(root_md, encoding="utf-8").read().splitlines():
            if ln.startswith(MOVED) and os.path.isdir(m.wsl(ln[len(MOVED):].strip())):
                return m.wsl(ln[len(MOVED):].strip()), "ROOT.md forwarding line"
    return m.data_root_default, "the default"


def status(m):
    for label, p in (("program", m.install_dir), ("library", m.library), ("settings", m.settings_dir),
                     ("cache/logs", m.cache_dir), ("Data", m.data_root_default)):
        n = sum(len(f) for _r, _d, f in os.walk(p)) if os.path.isdir(p) else 0
        print(f"  {label:<11} {m.win(p):<55} {n} files" if n else f"  {label:<11} {m.win(p):<55} (none)")


def promote(m, keys):
    """the owner approved these betas (a GAME_NOTES note): take them out of BETAS in this file,
    rebuild catalog.tsv, mark their installed game.txt public, rebuild the manifests"""
    global BETAS
    src = open(__file__, encoding="utf-8").read()
    line = re.search(r"^BETAS = \{.*?\}$", src, re.M | re.S)
    left = sorted(BETAS - set(keys))
    src = src[:line.start()] + "BETAS = {" + ", ".join('"%s"' % k for k in left) + "}" + src[line.end():]
    open(__file__, "w", encoding="utf-8", newline="\n").write(src)
    BETAS = set(left)
    rows = build_catalog()
    ids = {r["appid"] for r in rows if r["key"] in keys}
    done = []
    for folder in game_folders(m, library_list(m)):
        p = os.path.join(folder, "game.txt")
        txt = open(p, encoding="utf-8", newline="").read()
        if re.search(r"^appid\t(\d+)", txt, re.M) and re.search(r"^appid\t(\d+)", txt, re.M).group(1) in ids:
            new = re.sub(r"^branch\tbeta(\r?)$", r"branch\tpublic\1", txt, flags=re.M)
            if new != txt:
                open(p, "w", encoding="utf-8", newline="").write(new)
                done.append(os.path.basename(folder))
    w, _r = rebuild_manifests(m)
    print(f"promoted {', '.join(sorted(keys))}; installed now public: {', '.join(done) or 'none'}; "
          f"still beta: {', '.join(left) or 'none'}; {w} appmanifests")



# ---------------------------------------------------------------- Comfy Games (LIB_COMFY/Player)
# Its own program and folder, never in the Library (owner, 18 Nov: Comfy games stay apart from the
# hand-made ones). The folder keeps LIB_COMFY's shape, so the app, tools/make_game.py and Game.FindFile
# find everything the way they do on the owner's PC:
#   Program Files (x86)\Comfy Games\LIB_COMFY\Player\ComfyGames.exe   (+ Player\Engine\)
#                                    LIB_COMFY\games, parts, ComfyUI-Vibecode3D, tools, workflows, genres.tsv
#                                    LIB_GAMES\Vibecode3D_Games\  the two games the remix genres rewrite (+ their data)
#                                    LIB_MOCAP\                    the clips Vector Toss's heroes move with
COMFY_REPO = os.path.join(PROJECTS, "LIB_COMFY")
COMFY_REF = os.environ.get("COMFY_REF", "main")   # comfy-games-app was merged 20 Nov
COMFY_PRODUCT = "Comfy Games"
COMFY_TRACKED = ["games", "parts", "ComfyUI-Vibecode3D", "workflows", "genres.tsv", "tools/make_game.py",
                 "tools/kit_chains.py", "Player/README.md"]
COMFY_EXE_DIR = os.path.join(COMFY_REPO, "Player", "build", "ComfyGames", "Windows x86-64")
if not os.path.isdir(COMFY_EXE_DIR):     # OXT-Beyond builds 64-bit only: no "Windows x86-64" folder (24 Nov)
    COMFY_EXE_DIR = os.path.join(COMFY_REPO, "Player", "build", "ComfyGames")
COMFY_REMIX = ["Vibecode3D_Games/Vibecode3D_Play_SquadBuggy.livecodescript",
               "Vibecode3D_Games/Vibecode3D_Play_VectorToss.livecodescript",
               "Vibecode3D_Games/VectorToss/banter.txt", "Vibecode3D_Games/Animations/VectorToss.anims.txt",
               # Photon Ball (remix kit since 20 Nov): its script and hand-made walls
               "Vibecode3D_Games/Vibecode3D_Play_PhotonBall.livecodescript",
               "Vibecode3D_Games/PhotonBall/walls.cellmap", "Vibecode3D_Games/PhotonBall/banter.txt",
               "Vibecode3D_Games/Animations/PhotonBall.anims.txt"]
COMFY_MOCAP = ["livecode/anim_list.livecodescript"]


def install_comfygames(m, say=print):
    """Lay out Comfy Games on the drive: the program, the engine copy beside it, the shipped games
    (the ones in git at COMFY_REF, never the owner's untracked builds), the kits for Make a new one."""
    log = Log(m)
    dest = os.path.join(m.program_files, COMFY_PRODUCT)
    comfy = os.path.join(dest, "LIB_COMFY")
    for path in COMFY_TRACKED:
        data = git("archive", "--format=tar", COMFY_REF, path, binary=True, cwd=COMFY_REPO)
        with tarfile.open(fileobj=io.BytesIO(data)) as t:
            for mem in t.getmembers():
                if mem.isfile() and "__pycache__" not in mem.name:
                    out = os.path.join(comfy, mem.name)
                    os.makedirs(os.path.dirname(out), exist_ok=True)
                    with open(out, "wb") as f:
                        f.write(t.extractfile(mem).read())
                    log.made(out)
    player = os.path.join(comfy, "Player")
    if os.path.isdir(COMFY_EXE_DIR):
        for root, _dirs, files in os.walk(COMFY_EXE_DIR):
            for fn in files:
                src = os.path.join(root, fn)
                dst = os.path.join(player, os.path.relpath(src, COMFY_EXE_DIR))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                copy_unless_same(src, dst, say)
                log.made(dst)
    else:
        say(f"  (no ComfyGames build in {COMFY_EXE_DIR}: build it in OXT-Beyond, LIB_COMFY/Player/README.md)")
    install_engine_files(os.path.join(player, "Engine"), log, say)
    install_audio_files(os.path.join(player, "Engine"), player, log, say)
    lib_data = os.path.join(PROJECTS, "LIB_DATA", "livecode", "lib_data.livecodescript")
    if os.path.isfile(lib_data):
        shutil.copy2(lib_data, os.path.join(player, "Engine", "lib_data.livecodescript"))
        log.made(os.path.join(player, "Engine", "lib_data.livecodescript"))
    for rel in COMFY_REMIX:
        out = os.path.join(dest, "LIB_GAMES", rel)
        write(log, out, git("show", "main:" + rel), "")
    anims = git("show", "main:Vibecode3D_Games/Animations/VectorToss.anims.txt") + "\n" + \
        git("show", "main:Vibecode3D_Games/Animations/PhotonBall.anims.txt")
    clips = sorted({ln.split("\t")[1] for ln in anims.splitlines() if ln and not ln.startswith("#") and "\t" in ln})
    mocap = os.path.join(PROJECTS, "LIB_MOCAP")
    for rel in COMFY_MOCAP + [f"library/{c}/{c}_stick.txt" for c in clips]:
        src = os.path.join(mocap, rel)
        if os.path.isfile(src):
            out = os.path.join(dest, "LIB_MOCAP", rel)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            shutil.copy2(src, out)
            log.made(out)
        else:
            say(f"  (LIB_MOCAP: no {rel}: Vector Toss remixes stand still)")
    exe = os.path.join(player, "ComfyGames.exe")
    shortcut(m, log, os.path.join(m.public_desktop, COMFY_PRODUCT + ".lnk"), exe)
    shortcut(m, log, os.path.join(m.start_menu, COMFY_PRODUCT, COMFY_PRODUCT + ".lnk"), exe)
    write(log, os.path.join(dest, "uninstall.log"), "\r\n".join(log.lines) + "\r\n", "")
    games = len([f for f in os.listdir(os.path.join(comfy, "games")) if f.endswith(".livecodescript")])
    say(f"installed {COMFY_PRODUCT} ({COMFY_REF}) into {m.win(dest)}: {games} games, {len(log.lines)} files logged")
    return dest


def verify_comfygames(m, say=print):
    """What the app needs, checked on the installed copy: the program, the engine, the genres, and
    Make a new one (tools/make_game.py run from the installed copy into a throwaway folder)."""
    import tempfile
    comfy = os.path.join(m.program_files, COMFY_PRODUCT, "LIB_COMFY")
    bad = 0
    for rel in ["Player/ComfyGames.exe", "Player/Engine/vibe_engine_xt3d.livecodescript",
                "Player/Engine/game_player.livecodescript", "Player/Engine/lib_data.livecodescript",
                "Player/Engine/lib_audio.livecodescript", "Player/Engine/lib_sound_edit.livecodescript",
                "Player/Engine/lib_sfx.livecodescript", "Player/Engine/xtsfx/module.lcm",
                "Player/Sounds/Explode/Explode_42.wav", "Player/Sounds/KIT_RECIPE.txt", "genres.tsv",
                "tools/make_game.py", "../LIB_GAMES/Vibecode3D_Games/Vibecode3D_Play_SquadBuggy.livecodescript"]:
        ok = os.path.isfile(os.path.join(comfy, rel))
        bad += not ok
        say(("  ok    " if ok else "  MISS  ") + rel)
    genres = [ln.split("\t")[0] for ln in open(os.path.join(comfy, "genres.tsv"), encoding="utf-8")
              if ln.strip() and not ln.startswith("#")]
    with tempfile.TemporaryDirectory() as tmp:
        for g in genres:
            r = subprocess.run([sys.executable, "-I", os.path.join(comfy, "tools", "make_game.py"), g, "--seed", "3",
                                "--out", tmp], capture_output=True, text=True)
            last = (r.stdout.strip().splitlines() or ["(nothing)"])[-1]
            ok = last.startswith("OK ")
            bad += not ok
            say(("  ok    make " if ok else "  FAIL  make ") + g + ("" if ok else ": " + last + r.stderr[-300:]))
    say(f"{COMFY_PRODUCT}: {'all there' if not bad else str(bad) + ' problems'}")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["install", "verify", "status", "uninstall", "manifests", "catalog", "promote",
                                    "comfygames", "comfyverify"])
    ap.add_argument("--drive", default="/mnt/v")
    ap.add_argument("--user")
    ap.add_argument("--purge", action="store_true")
    ap.add_argument("--games", help="comma-separated keys (default: all)")
    ap.add_argument("--include-held", action="store_true",
                    help="also the titles held back from shipping (HOLD), to try them on this PC")
    a = ap.parse_args()
    if a.cmd == "catalog":
        rows = build_catalog()
        print(f"{len(rows)} titles in catalog.tsv")
        return
    m = Machine(a.drive, a.user)
    if a.cmd == "install":
        install(m, a.games.split(",") if a.games else None, include_held=a.include_held)
    elif a.cmd == "verify":
        verify(m)
    elif a.cmd == "status":
        status(m)
    elif a.cmd == "uninstall":
        uninstall(m, a.purge)
    elif a.cmd == "promote":
        if not a.games:
            ap.error("promote needs --games KEY[,KEY]")
        promote(m, a.games.split(","))
    elif a.cmd == "comfygames":
        install_comfygames(m)
        sys.exit(1 if verify_comfygames(m) else 0)
    elif a.cmd == "comfyverify":
        sys.exit(1 if verify_comfygames(m) else 0)
    elif a.cmd == "manifests":
        w, r = rebuild_manifests(m)
        print(f"wrote {w} appmanifests from game.txt, removed {r} that pointed at nothing")


if __name__ == "__main__":
    main()
