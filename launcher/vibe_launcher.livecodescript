script "Vibecode3D_Launcher"
######################################################################################
## STACK SCRIPT: "Vibecode3D_Launcher"  (LIB_PUBLIC/launcher, 15 Nov 2026, Opus)
## The Vibecode3D library app for an installed PC (the V: simulation, LIB_INSTALLER/
## LAYOUT.md): Steam's library window, made in OXT-Beyond and saved as a standalone that sits
## beside Vibecode3D.exe in  Program Files (x86)\Vibecode3D\.
##
## Started with no arguments   the library: every title in every library folder, Play,
##                             Show Folder, Verify Files.
## Started with a game folder  that game in its own window (one game per program: the engine
##   ( -game <folder>  or       keeps its state in globals). Play starts a second copy of this
##     just <folder> )          program this way, so closing the library leaves games running.
## Started with  -mine <name>  the same for a game of the user's own (below), by its name.
## Started with  tool <file>   a tool of browser_tools.txt (Vibecode3D Common/LIB_DEV/livecode), and only one of those
## Started with  comfy <name>  one of Comfy Games' games: its window starts this program so
##   a number after those      the AI port that copy listens on; it counts only while the user has the AI port on.
##
## THE USER'S OWN GAMES: Documents\Vibecode3D\Data\Games\<name>\ (LIB_CONFIG, Config.GamesFolder). Its game.txt says
##   base <tab> <Game>         a game kept with "Save game as...": the script of that game, its own look, or
##   script <tab> <file>       a whole game, made by the user or by an AI. The program's own folder may not be writable.
##   Being there makes a game one of the library's: it plays without the question a game from elsewhere gets.
## THE AI PORT (LIB_MCP, in Vibecode3D Common): the button at the top right. Off until the user turns it on.
##
## Where things are (all found from the program's own folder, never from one PC's paths):
##   <install>\vibeapps\                     the default library; more in libraryfolders.txt
##   <library>\common\<Game>\game.txt        what the folder holds (the truth; manifests are a cache)
##   <library>\appmanifest_<appid>.txt       last updated, size
##   <library>\common\Vibecode3D Common\Engine\   vibe_engine_xt3d, game_player, GameNotes
## Game errors go to %LOCALAPPDATA%\Vibecode3D\logs\game_errors.txt.
## The UI is made by VL.BuildUI the first time the stack opens, so the stack is just this script.
######################################################################################

constant kW = 960
constant kH = 600
constant kListW = 300
constant kCommonRel = "Vibecode3D Common/Engine"
constant kPort = 8771          -- LIB_PORTS/ports.tsv: the AI port of the downloads; a game takes the next one up

local sRoot, sGames, sOrder, sFilter, sSel, sTestRoot

global gVibeKit        -- tells a tool that this program opened it, as the itch.io launcher does: ["exe"] ["projects"] ["name"] ["game"]

-------------------------------------------------------------------- start

on openStack
   -- only for this stack (game windows have their own scripts)
   if the short name of the owner of the target is not the short name of me then pass openStack
   VL.Start
end openStack

on closeStackRequest
   set the destroyStack of me to true
   -- the program ends with its window. With the AI port on it stayed, unseen, its port open (28 Dec 2026)
   if the environment is "standalone application" then send "VL.Quit" to me in 10 milliseconds
   pass closeStackRequest
end closeStackRequest

-- the setting stays: a port left on is on again next time
command VL.Quit
   if VL.PortOn() then
      DevServer.Stop
      VL.Log "the AI port closed with its window"
   end if
   quit
end VL.Quit

command VL.Start
   local tFolder, tWhy, tPort
   put VL.GameArg() into tFolder
   put VL.PortArg() into tPort
   if the environment is "standalone application" then VL.Log "started:" && $# && "arguments: [" & $1 & "] [" & $2 & "] game folder: [" & tFolder & "]"
   if tFolder is empty and VL.ToolArg() is not empty then
      hide me
      VL.StartTool $1, $2, tPort
      exit VL.Start
   end if
   if tFolder is not empty then
      hide me
      -- a game that is not in a library folder: somebody else may have made it, so ask first (27 Dec 2026)
      if the environment is "standalone application" and not VL.InLibrary(tFolder) then
         answer warning "This game is not in your Vibecode3D library:" & return & VL.WinPath(tFolder) & return & return & \
               "A game can do whatever a program can. Play it only if you know where it comes from." with "Play it" or "Cancel"
         if it is not "Play it" then
            quit
            exit VL.Start
         end if
      end if
      put VL.Play(tFolder, true) into tWhy
      if tWhy is not empty then
         VL.Log "could not start" && tFolder & ":" && tWhy
         if the environment is "standalone application" then
            answer "Vibecode3D could not start this game:" & return & tWhy
            quit
         end if
      else if tPort is not empty then
         VL.GamePort tPort
      end if
      -- this copy only plays the game: once its window is open, the library stack goes
      -- (destroyStack true); if no game window opened, this copy closes and quits
      if the environment is "standalone application" then send "VL.CloseSelf" to me in 3 seconds
      exit VL.Start
   end if
   VL.BuildUI
   VL.Refresh
   VL.PortStart
end VL.Start

-- the game folder from the command line: -game <folder>, or a folder holding game.txt
function VL.GameArg
   local tA, tB, tErr
   try
      put $1 into tA
      put $2 into tB
   catch tErr
      return empty
   end try
   if tA is "-game" then return tB
   if tA is "-mine" then
      -- a name only, never a path
      if tB is empty or tB contains "/" or tB contains "\" or tB contains ".." then return empty
      if VL.MineFolder() is empty then return empty
      return VL.MineFolder() & "/" & tB
   end if
   if tA is not empty and there is a file (tA & "/game.txt") then return tA
   return empty
end VL.GameArg

-- "tool" or "comfy" with a name after it; empty: neither
function VL.ToolArg
   local tErr
   try
      if ($1 is "tool" or $1 is "comfy") and $2 is not empty then return $1
   catch tErr
   end try
   return empty
end VL.ToolArg

-- the number after -game <folder> or -mine <name>: never on the word of a command line alone
function VL.PortArg
   local tPort, tErr
   try
      if $1 is not among the items of "-game,-mine,tool,comfy" then return empty
      put $3 into tPort
   catch tErr
      return empty
   end try
   if not VL.PortValid(tPort) then return empty
   if not VL.UseConfig() then return empty
   if Config.Get("ai_port_library", "on", false) is not true then return empty
   return tPort
end VL.PortArg

-- is this folder one of the library folders' own games? (directly in <library>/common, no ".." in it)
function VL.InLibrary pFolder
   local tLib, tDir
   replace "\" with "/" in pFolder
   repeat while char -1 of pFolder is "/"
      delete char -1 of pFolder
   end repeat
   set the itemDelimiter to "/"
   put item -1 of pFolder into tDir
   if tDir is empty or tDir is "." or tDir is ".." then return false
   repeat for each line tLib in VL.Libraries()
      if toLower(item 1 to -2 of pFolder) is toLower(tLib & "/common") then return true
   end repeat
   if VL.MineFolder() is not empty and toLower(item 1 to -2 of pFolder) is toLower(VL.MineFolder()) then return true
   return false
end VL.InLibrary

-- the install folder: beside the program (standalone), else the simulated PC's V: drive
function VL.Root
   if sTestRoot is not empty then return sTestRoot
   if sRoot is not empty then return sRoot
   if the environment is "standalone application" then
      put specialFolderPath("engine") into sRoot
   else
      put "V:/Program Files (x86)/Vibecode3D" into sRoot
   end if
   replace "\" with "/" in sRoot
   return sRoot
end VL.Root

-- the first library's shared folder: the engine and the LIBs, for games that have none beside them
function VL.Common
   return VL.Root() & "/vibeapps/common/Vibecode3D Common"
end VL.Common

function VL.UseConfig
   local tFile, tErr
   if "LIB_CONFIG" is among the lines of the stacksInUse then return true
   put VL.Common() & "/LIB_CONFIG/livecode/lib_config.livecodescript" into tFile
   if there is not a file tFile then return false
   try
      start using stack tFile
   catch tErr
      return false
   end try
   return true
end VL.UseConfig

-- where the user's own games are; empty: not known
function VL.MineFolder
   local tPath
   if not VL.UseConfig() then return empty
   put Config.GamesFolder() into tPath
   replace "\" with "/" in tPath
   return tPath
end VL.MineFolder

-------------------------------------------------------------------- reading the libraries

function VL.ReadText pPath
   local tText
   if there is not a file pPath then return empty
   put textDecode(URL ("binfile:" & pPath), "UTF-8") into tText
   replace numToChar(13) & numToChar(10) with return in tText
   replace numToChar(13) with return in tText
   return tText
end VL.ReadText

-- game.txt: key TAB value lines
function VL.ReadKV pPath
   local tA, tLine
   set the itemDelimiter to tab
   repeat for each line tLine in VL.ReadText(pPath)
      if tLine is empty or char 1 of tLine is "#" then next repeat
      put item 2 to -1 of tLine into tA[item 1 of tLine]
   end repeat
   return tA
end VL.ReadKV

-- an appmanifest: "Key"   "Value" lines (Steam's KeyValues look)
function VL.ReadManifest pPath
   local tA, tLine, tParts
   repeat for each line tLine in VL.ReadText(pPath)
      put empty into tParts
      if matchText(tLine, "^\s*" & quote & "([^" & quote & "]+)" & quote & "\s+" & quote & "([^" & quote & "]*)" & quote, tParts["k"], tParts["v"]) then
         put tParts["v"] into tA[tParts["k"]]
      end if
   end repeat
   return tA
end VL.ReadManifest

-- every library's vibeapps folder: beside the program first, then the others in its
-- libraryfolders.txt (relative to the program, or with a drive letter)
function VL.Libraries
   local tList, tLine, tPath, tParts, tSeen
   put VL.Root() & "/vibeapps" into tList
   put true into tSeen[toLower(tList)]
   repeat for each line tLine in VL.ReadText(VL.Root() & "/vibeapps/libraryfolders.txt")
      put empty into tParts
      if not matchText(tLine, "(?i)" & quote & "path" & quote & "\s+" & quote & "([^" & quote & "]+)" & quote, tParts) then next repeat
      put tParts into tPath
      replace "\\" with "/" in tPath
      replace "\" with "/" in tPath
      -- on the program's own drive a library is written relative to it (a USB stick that
      -- comes up as another letter still works)
      if not (matchText(tPath, "^[A-Za-z]:") or tPath begins with "/") then put VL.Root() & "/" & tPath into tPath
      put tPath & "/vibeapps" into tPath
      if tSeen[toLower(tPath)] is true then next repeat
      put true into tSeen[toLower(tPath)]
      if there is a folder tPath then put return & tPath after tList
   end repeat
   return tList
end VL.Libraries

-- read every game folder into sGames[id]
command VL.Scan
   local tLib, tDir, tG, tM, tId, tFolders
   put empty into sGames
   repeat for each line tLib in VL.Libraries()
      if there is not a folder (tLib & "/common") then next repeat
      put folders(tLib & "/common") into tFolders
      repeat for each line tDir in tFolders
         if tDir is "." or tDir is ".." or tDir is empty then next repeat
         put VL.ReadKV(tLib & "/common/" & tDir & "/game.txt") into tG
         if tG["name"] is empty then next repeat
         if tG["kind"] is "redist" then next repeat
         put tG["appid"] into tId
         if tId is empty then put tDir into tId
         if sGames[tId]["name"] is not empty then next repeat   -- the first library wins
         put tG into sGames[tId]
         put tLib & "/common/" & tDir into sGames[tId]["folder"]
         put tLib into sGames[tId]["library"]
         put VL.ReadManifest(tLib & "/appmanifest_" & tId & ".txt") into tM
         put tM["LastUpdated"] into sGames[tId]["updated"]
         put tM["SizeOnDisk"] into sGames[tId]["size"]
         put (tM["installdir"] is not empty) into sGames[tId]["manifest"]
      end repeat
   end repeat
   VL.ScanMine
   VL.ScanTools
end VL.Scan

-- the user's own games: saved with "Save game as...", or whole ones
command VL.ScanMine
   local tDir, tG, tId
   if VL.MineFolder() is empty or there is not a folder VL.MineFolder() then exit VL.ScanMine
   repeat for each line tDir in folders(VL.MineFolder())
      if char 1 of tDir is "." or tDir is empty then next repeat
      put VL.ReadKV(VL.MineFolder() & "/" & tDir & "/game.txt") into tG
      if tG["base"] is empty and tG["script"] is empty then next repeat      -- only the user's changes to a game
      if tG["base"] is not empty and VL.BaseFile(tG["base"]) is empty then next repeat     -- the game it is made from is not here
      put "mine:" & tDir into tId
      put tG into sGames[tId]
      if tG["name"] is empty then put tDir into sGames[tId]["name"]
      put "game" into sGames[tId]["kind"]
      put "mine" into sGames[tId]["branch"]
      put tDir into sGames[tId]["mine"]
      put VL.MineFolder() & "/" & tDir into sGames[tId]["folder"]
      put true into sGames[tId]["manifest"]
   end repeat
end VL.ScanMine

-- the title whose script is Vibecode3D_Play_<key>; empty: none
function VL.IdOfKey pKey
   local tId
   repeat for each key tId in sGames
      if sGames[tId]["script"] is "Vibecode3D_Play_" & pKey & ".livecodescript" and sGames[tId]["mine"] is empty then return tId
   end repeat
   return empty
end VL.IdOfKey

-- the script file of a game by its key: one of the titles, or one of Comfy Games'; empty: not here
function VL.BaseFile pKey
   local tId, tFile
   if pKey contains "/" or pKey contains "\" or pKey contains ".." then return empty
   put VL.IdOfKey(pKey) into tId
   if tId is not empty then return sGames[tId]["folder"] & "/" & sGames[tId]["script"]
   put VL.Common() & "/LIB_COMFY/games/Vibecode3D_Play_" & pKey & ".livecodescript" into tFile
   if there is a file tFile then return tFile
   return empty
end VL.BaseFile

-- the tools: name <tab> file, from Vibecode3D Common <tab> what it is. Only those that are there
command VL.ScanTools
   local tLine, tId
   repeat for each line tLine in VL.ReadText(VL.Common() & "/LIB_DEV/livecode/browser_tools.txt")
      if tLine is empty or char 1 of tLine is "#" then next repeat
      set the itemDelimiter to tab
      if there is not a file (VL.Common() & "/" & item 2 of tLine) then next repeat
      put "tool:" & item 2 of tLine into tId
      put item 1 of tLine into sGames[tId]["name"]
      put "tool" into sGames[tId]["kind"]
      put item 2 of tLine into sGames[tId]["tool"]
      put item 3 of tLine into sGames[tId]["about"]
      set the itemDelimiter to "/"
      put VL.Common() & "/" & item 1 to -2 of (item 1 to -1 of sGames[tId]["tool"]) into sGames[tId]["folder"]
      put true into sGames[tId]["manifest"]
   end repeat
end VL.ScanTools

-- a title's script file: a saved game has the one of the game it is made from
function VL.ScriptOf pId
   if sGames[pId]["base"] is not empty then return VL.BaseFile(sGames[pId]["base"])
   return sGames[pId]["folder"] & "/" & sGames[pId]["script"]
end VL.ScriptOf

-- the ids shown for the filter (All, Games, My games, Betas, Tools), by name
function VL.Ordered pFilter
   local tId, tOut
   repeat for each key tId in sGames
      if pFilter is "Games" and sGames[tId]["kind"] is not "game" then next repeat
      if pFilter is "Tools" and sGames[tId]["kind"] is not "tool" then next repeat
      if pFilter is "My games" and sGames[tId]["mine"] is empty then next repeat
      if pFilter is "Betas" and sGames[tId]["branch"] is not "beta" then next repeat
      -- a title marked "listed last" in its game.txt goes after the rest (p1-26: the old Dot Maze)
      if sGames[tId]["listed"] is "last" then put "2" after tOut else put "1" after tOut
      put sGames[tId]["name"] & tab & tId & return after tOut
   end repeat
   delete last char of tOut
   sort lines of tOut by item 1 of each
   set the itemDelimiter to tab
   put empty into sOrder
   repeat for each line tId in tOut
      put item 2 of tId & return after sOrder
   end repeat
   delete last char of sOrder
   return sOrder
end VL.Ordered

-- what a game's script header says (as LIB_DEV's GL.Info): about, keys, rules
function VL.Info pId
   local tScript, tInfo, tLine, tText, tMode
   put VL.ReadText(VL.ScriptOf(pId)) into tScript
   repeat for each line tLine in line 1 to 30 of tScript
      if not (tLine begins with "##") then
         if tLine is not empty then exit repeat
         next repeat
      end if
      if char 3 to 5 of tLine is "###" or tLine is "##" then next repeat
      put char 4 to -1 of tLine into tText
      if word 1 of tText is "CARD" and word 2 of tText is "SCRIPT:" then next repeat
      if word 1 of tText is "CONTROLS" then
         put "keys" into tMode
         delete word 1 of tText
      else if word 1 of tText is "RULES" then
         put "rules" into tMode
         delete word 1 of tText
      end if
      if tMode is empty then put "about" into tMode
      put word 1 to -1 of tText & return after tInfo[tMode]
   end repeat
   return tInfo
end VL.Info

-- what is wrong with a game's folder (empty: nothing)
function VL.Check pId
   local tOut, tF, tD
   put sGames[pId]["folder"] into tF
   if sGames[pId]["tool"] is not empty then return empty      -- listed only when its file is there
   if there is not a file (tF & "/game.txt") then put "no game.txt" & return after tOut
   if sGames[pId]["script"] is empty and sGames[pId]["base"] is empty then
      put "game.txt names no script" & return after tOut
   else if VL.ReadText(VL.ScriptOf(pId)) is empty then
      put "missing: " & sGames[pId]["script"] & return after tOut
   end if
   set the itemDelimiter to comma
   repeat for each item tD in sGames[pId]["data"]
      if tD is not empty and there is not a folder (tF & "/" & tD) then put "missing data folder: " & tD & return after tOut
   end repeat
   if sGames[pId]["manifest"] is not true then put "no appmanifest (the library will rebuild it)" & return after tOut
   if VL.EngineFile(tF, "vibe_engine_xt3d.livecodescript") is empty then put "Vibecode3D Common has no engine" & return after tOut
   delete last char of tOut
   return tOut
end VL.Check

-- a file of the engine, from the Vibecode3D Common beside the game's folder
function VL.EngineFile pFolder, pName
   local tPath
   put pFolder into tPath
   replace "\" with "/" in tPath
   set the itemDelimiter to "/"
   if item -1 of tPath is empty then delete item -1 of tPath
   delete item -1 of tPath
   put tPath & "/" & kCommonRel & "/" & pName into tPath
   if there is a file tPath then return tPath
   put VL.Common() & "/Engine/" & pName into tPath      -- a game of the user's own has no Common beside it
   if there is a file tPath then return tPath
   return empty
end VL.EngineFile

-- the hidden AUDIO stack (LIB_AUDIO in Vibecode3D Common/Engine), as LIB_DEV's GL.Audio: the
-- game's sounds fill one per tick and ... > Sounds... chooses them (and Edit... makes new ones).
-- The kit in Vibecode3D Common/Sounds goes into the player's Sounds folder the first time.
-- No lib_audio there (an older install): the engine's own sound kit, as before.
command VL.Audio pFolder, pName, pFile
   global bNoAudio
   local tLib, tErr, tCommon
   if bNoAudio is true then exit VL.Audio
   put VL.EngineFile(pFolder, "lib_audio.livecodescript") into tLib
   if tLib is empty then exit VL.Audio
   set the itemDelimiter to "/"
   put item 1 to -3 of tLib into tCommon
   set the itemDelimiter to comma
   try
      if not ("lib_audio" is among the lines of the stacksInUse) then start using stack tLib
      if not Audio.IsOpen() then
         Audio.Open
         Audio.Seed tCommon & "/Sounds", tCommon & "/Music"
      end if
      set the itemDelimiter to "/"
      Audio.Refresh item 1 to -2 of pFile
      set the itemDelimiter to comma
      Audio.Select pName, pFile
   catch tErr
   end try
end VL.Audio

-------------------------------------------------------------------- the window

command VL.BuildUI
   local tObj
   set the title of me to "Vibecode3D"
   set the resizable of me to false
   set the backgroundColor of me to "18,20,28"
   set the foregroundColor of me to "220,226,240"
   set the textFont of me to "Arial"
   set the textSize of me to 13
   set the width of me to kW
   set the height of me to kH
   if there is not a field "Header" of me then
      create field "Header" in card 1 of me
      set the lockText of it to true
      set the opaque of it to false
      set the showBorder of it to false
      set the textSize of it to 20
      set the textStyle of it to "bold"
      set the rect of it to 16, 10, 400, 44
   end if
   put "VIBECODE3D  LIBRARY" into field "Header" of me
   if there is not a button "Filter" of me then
      create button "Filter" in card 1 of me
      set the style of it to "menu"
      set the menuMode of it to "option"
      set the text of it to "All titles" & return & "Games" & return & "My games" & return & "Betas" & return & "Tools"
      set the label of it to "All titles"
      set the rect of it to 16, 52, kListW, 76
   end if
   if there is not a field "Games" of me then
      create field "Games" in card 1 of me
      set the listBehavior of it to true
      set the dontWrap of it to true
      set the lockText of it to true
      set the vScrollbar of it to true
      set the backgroundColor of it to "28,31,42"
      set the hiliteColor of it to "60,110,200"
      set the borderWidth of it to 0
      set the textSize of it to 14
      set the rect of it to 16, 84, kListW, kH - 40
   end if
   if there is not a field "Title" of me then
      create field "Title" in card 1 of me
      set the lockText of it to true
      set the opaque of it to false
      set the showBorder of it to false
      set the textSize of it to 26
      set the textStyle of it to "bold"
      set the rect of it to kListW + 24, 48, kW - 16, 88
   end if
   repeat for each item tObj in "Play,Folder,Verify"
      if there is not a button tObj of me then
         create button tObj in card 1 of me
         set the style of it to "standard"
      end if
   end repeat
   set the label of button "Play" of me to "PLAY"
   set the textStyle of button "Play" of me to "bold"
   set the backgroundColor of button "Play" of me to "70,160,90"
   set the rect of button "Play" of me to kListW + 24, 96, kListW + 144, 128
   set the label of button "Folder" of me to "Show Folder"
   set the rect of button "Folder" of me to kListW + 156, 96, kListW + 276, 128
   set the label of button "Verify" of me to "Verify Files"
   set the rect of button "Verify" of me to kListW + 288, 96, kListW + 408, 128
   -- the AI port: its button at the top right, and its page's own controls, in the place of the three above
   repeat for each item tObj in "AIPort,PortSwitch,PortCopy,PortLM,PortChange"
      if there is not a button tObj of me then
         create button tObj in card 1 of me
         set the style of it to "standard"
      end if
   end repeat
   set the rect of button "AIPort" of me to kW - 196, 12, kW - 16, 40
   set the rect of button "PortSwitch" of me to kListW + 24, 96, kListW + 144, 128
   set the label of button "PortCopy" of me to "Copy How to Connect"
   set the rect of button "PortCopy" of me to kListW + 152, 96, kListW + 312, 128
   set the label of button "PortLM" of me to "Copy for LM Studio"
   set the rect of button "PortLM" of me to kListW + 320, 96, kListW + 470, 128
   set the label of button "PortChange" of me to "Set Number"
   set the rect of button "PortChange" of me to kListW + 536, 96, kListW + 626, 128
   if there is not a field "PortNumber" of me then
      create field "PortNumber" in card 1 of me
      set the backgroundColor of it to "28,31,42"
      set the textSize of it to 16
      set the autoTab of it to true
      set the rect of it to kListW + 478, 98, kListW + 532, 126
   end if
   VL.PortPage false
   if there is not a field "Details" of me then
      create field "Details" in card 1 of me
      set the lockText of it to true
      set the vScrollbar of it to true
      set the backgroundColor of it to "28,31,42"
      set the borderWidth of it to 0
      set the rect of it to kListW + 24, 140, kW - 16, kH - 40
   end if
   -- locked, and its text can be selected and copied
   set the traversalOn of field "Details" of me to true
   set the autoHilite of field "Details" of me to true
   if there is not a field "Status" of me then
      create field "Status" in card 1 of me
      set the lockText of it to true
      set the opaque of it to false
      set the showBorder of it to false
      set the textSize of it to 11
      set the rect of it to 16, kH - 32, kW - 16, kH - 8
   end if
end VL.BuildUI

command VL.Refresh
   local tList, tId, tSel, tN
   VL.Scan
   if sFilter is empty then put "All titles" into sFilter
   -- p1-07 (23 Nov): a number left of each name, so a tester can say "game 21", not "Thrmnlra"
   set the tabStops of field "Games" of me to 36
   put 0 into tN
   repeat for each line tId in VL.Ordered(sFilter)
      add 1 to tN
      put tN & tab & sGames[tId]["name"] into tSel
      if sGames[tId]["branch"] is "beta" then put "   (beta)" after tSel
      if sGames[tId]["branch"] is "mine" then put "   (yours)" after tSel
      if sGames[tId]["tool"] is not empty then put "   (tool)" after tSel
      put tSel & return after tList
   end repeat
   delete last char of tList
   put tList into field "Games" of me
   if sOrder is empty then
      put empty into field "Title" of me
      put "No titles found in" && VL.Root() & "/vibeapps" into field "Details" of me
      VL.Say "0 titles"
      exit VL.Refresh
   end if
   set the wholeMatches to true
   put lineOffset(sSel, sOrder) into tSel
   if sSel is empty or tSel is 0 then put 1 into tSel
   VL.Select tSel
   VL.Say the number of lines of sOrder && "titles  |  " & the number of lines of VL.Libraries() && "library folder(s)  |  " & VL.Root()
end VL.Refresh

command VL.Select pLine
   local tId, tInfo, tText, tSel
   put line pLine of sOrder into tId
   if tId is empty then exit VL.Select
   put tId into sSel
   VL.PortPage false
   set the hilitedLine of field "Games" of me to pLine
   put pLine & "  " & sGames[tId]["name"] into field "Title" of me
   set the label of button "Play" of me to "PLAY"
   if sGames[tId]["tool"] is not empty then
      set the label of button "Play" of me to "OPEN"
      put sGames[tId]["about"] & return & return & VL.WinPath(VL.Common() & "/" & sGames[tId]["tool"]) into field "Details" of me
      set the enabled of button "Play" of me to true
      exit VL.Select
   end if
   put VL.Info(tId) into tInfo
   if tInfo["about"] is not empty then put tInfo["about"] & return after tText
   if tInfo["keys"] is not empty then put "CONTROLS" & return & tInfo["keys"] & return after tText
   if tInfo["rules"] is not empty then put "RULES" & return & tInfo["rules"] & return after tText
   put "----" & return after tText
   if sGames[tId]["mine"] is empty then
      put "App" && tId && "|" && sGames[tId]["kind"] after tText
   else if sGames[tId]["base"] is not empty then
      put VL.IdOfKey(sGames[tId]["base"]) into tSel
      if tSel is empty then put sGames[tId]["base"] into tSel else put sGames[tSel]["name"] into tSel
      put "Your own, saved from" && tSel after tText
   else
      put "Your own game" after tText
   end if
   if sGames[tId]["branch"] is "beta" then put "  |  beta (" & sGames[tId]["ref"] & ")" after tText
   put return after tText
   if sGames[tId]["updated"] is not empty then put "Updated" && sGames[tId]["updated"] & return after tText
   if sGames[tId]["size"] is not empty then put "Size" && VL.Size(sGames[tId]["size"]) & return after tText
   put VL.WinPath(sGames[tId]["folder"]) after tText
   put tText into field "Details" of me
   set the enabled of button "Play" of me to (sGames[tId]["script"] is not empty or sGames[tId]["base"] is not empty)
end VL.Select

function VL.Size pBytes
   if pBytes is not a number then return pBytes
   if pBytes < 1024 then return pBytes && "bytes"
   if pBytes < 1048576 then return round(pBytes / 1024) && "KB"
   return round(pBytes / 1048576, 1) && "MB"
end VL.Size

function VL.WinPath pPath
   if the platform is "Win32" then replace "/" with "\" in pPath
   return pPath
end VL.WinPath

command VL.Say pText
   if there is a field "Status" of me then put pText into field "Status" of me
end VL.Say

on mouseUp
   local tName
   put the short name of the target into tName
   switch tName
      case "Games"
         if the hilitedLine of field "Games" of me is a number then VL.Select the hilitedLine of field "Games" of me
         break
      case "Play"
         VL.PlaySelected
         break
      case "Folder"
         VL.ShowFolder
         break
      case "Verify"
         VL.VerifyAll
         break
      case "AIPort"
         VL.PortPage true
         break
      case "PortSwitch"
         VL.PortSwitch (not VL.PortOn())
         break
      case "PortCopy"
         set the clipboardData["text"] to VL.PortHowTo()
         VL.Say "Copied. Paste it to your AI."
         break
      case "PortLM"
         set the clipboardData["text"] to VL.LMStudio()
         put VL.LMStudioText() into field "Details" of me
         VL.Say "Copied. Paste it into LM Studio's mcp.json: the steps are above."
         break
      case "PortChange"
         VL.PortSet word 1 of field "PortNumber" of me
         break
   end switch
end mouseUp

on mouseDoubleUp
   if the short name of the target is "Games" then VL.PlaySelected
end mouseDoubleUp

-- Control-C on selected text: the program copies nothing by itself (seen 29 Dec 2026: this message came, the clipboard stayed as it was)
on copyKey
   if the selectedText is empty then pass copyKey
   set the clipboardData["text"] to the selectedText
   VL.Say "Copied."
end copyKey

-- the list moves its own line on an arrow key while it has the focus: the title beside it, and what Return plays, go along
on selectionChanged
   if the short name of the target is not "Games" then pass selectionChanged
   if the hilitedLine of field "Games" of me is a number then VL.Select the hilitedLine of field "Games" of me
end selectionChanged

on arrowKey pDir
   local tL
   if the selectedField is not empty then pass arrowKey
   put the hilitedLine of field "Games" of me into tL
   if tL is not a number then put 0 into tL
   if pDir is "down" and tL < the number of lines of sOrder then VL.Select tL + 1
   if pDir is "up" and tL > 1 then VL.Select tL - 1
   if pDir is not "down" and pDir is not "up" then pass arrowKey
end arrowKey

-- Return and Enter play the chosen title. A field that has the focus (the list has it from the start, the text after a click in it)
-- gets returnInField or enterInField instead of returnKey or enterKey, so all four are here (29 Dec 2026: only returnKey was).
on returnKey
   if not VL.KeyPlays() then pass returnKey
end returnKey

on enterKey
   if not VL.KeyPlays() then pass enterKey
end enterKey

on returnInField
   if not VL.KeyPlays() then pass returnInField
end returnInField

on enterInField
   if not VL.KeyPlays() then pass enterInField
end enterInField

-- not in the port's number, nor on the port's page, where no title is chosen
function VL.KeyPlays
   if the short name of the target is "PortNumber" then return false
   if there is not a button "Play" of me or not the visible of button "Play" of me then return false
   VL.PlaySelected
   return true
end VL.KeyPlays

on menuPick pItem
   if the short name of the target is not "Filter" then pass menuPick
   put pItem into sFilter
   if sFilter is "All titles" then put "All titles" into sFilter
   VL.Refresh
end menuPick

-------------------------------------------------------------------- buttons

-- Play: a second copy of this program plays the game (one game per program)
command VL.PlaySelected
   local tWhy
   if sSel is empty then exit VL.PlaySelected
   if sGames[sSel]["tool"] is not empty then
      if the environment is "standalone application" then
         put VL.LaunchCopy(empty, empty, sGames[sSel]["tool"]) into tWhy
      else
         put "tools open from the program" into tWhy
      end if
      if tWhy is empty then VL.Say "Opening" && sGames[sSel]["name"] else VL.Say "Could not open" && sGames[sSel]["name"] & ":" && tWhy
      exit VL.PlaySelected
   end if
   if the environment is "standalone application" then
      put VL.LaunchCopy(sGames[sSel]["folder"], sGames[sSel]["mine"]) into tWhy
   else
      put VL.Play(sGames[sSel]["folder"], false) into tWhy
   end if
   if tWhy is empty then
      VL.Say "Started" && sGames[sSel]["name"]
   else
      VL.Say "Could not start" && sGames[sSel]["name"] & ":" && tWhy
   end if
end VL.PlaySelected

-- the copy is started with Windows' start command (start "" "<exe>" -game "<folder>"), which
-- returns at once: this library is then free to answer the copy's relaunch message (a new copy
-- waits for that answer). 'launch ... with' kept the library busy, and the first Play only
-- opened another library (16 Nov).
-- pMine: a game of the user's own goes by its name (its path may hold letters the command line loses)
function VL.LaunchCopy pFolder, pMine, pTool
   local tExe, tErr, tCmd, tOut
   put the effective filename of me into tExe
   if tExe is empty then return "this program's own file is unknown"
   replace "\" with "/" in pFolder
   if char -1 of pFolder is "/" then delete char -1 of pFolder
   if the platform is not "Win32" then
      try
         launch VL.WinPath(pFolder) with VL.WinPath(tExe)
      catch tErr
         return line 1 of tErr
      end try
      return empty
   end if
   put "start " & quote & quote & space & quote & VL.WinPath(tExe) & quote into tCmd
   if pTool is not empty then
      put " tool " & quote & pTool & quote after tCmd
   else if pMine is empty then
      put " -game " & quote & VL.WinPath(pFolder) & quote after tCmd
   else
      put " -mine " & quote & pMine & quote after tCmd
   end if
   if VL.PortOn() then put " " & VL.Port() + 1 after tCmd
   VL.Log "play:" && tCmd
   set the hideConsoleWindows to true
   try
      put shell(tCmd) into tOut
   catch tErr
      return line 1 of tErr
   end try
   if the result is not empty and the result is not 0 then return "start said:" && the result && tOut
   return empty
end VL.LaunchCopy

-- a game copy, 3 seconds after its start: the library stack closes (destroyStack true). When
-- no game window is open, the copy did nothing (owner, 16 Nov: the first Play's copy never
-- opened its game): it says so in the log and quits instead of lingering
command VL.CloseSelf
   local tStack, tOpen
   put false into tOpen
   repeat for each line tStack in the openStacks
      if tStack begins with "Play " and the visible of stack tStack then put true into tOpen
   end repeat
   if not tOpen then
      VL.Log "no game window 3 seconds after the start: this copy quits"
      set the destroyStack of me to true
      quit
   end if
   set the destroyStack of me to true
   close me
end VL.CloseSelf

-- a second copy of this program was started: let it run (it is a game, or another library)
on relaunch
   pass relaunch
end relaunch

command VL.ShowFolder
   local tErr
   if sSel is empty then exit VL.ShowFolder
   try
      launch document VL.WinPath(sGames[sSel]["folder"])
   catch tErr
      VL.Say "Could not open the folder:" && line 1 of tErr
   end try
end VL.ShowFolder

command VL.VerifyAll
   local tId, tBad, tN, tOut, tWhy
   VL.Scan
   put 0 into tN
   put 0 into tBad
   repeat for each key tId in sGames
      add 1 to tN
      put VL.Check(tId) into tWhy
      if tWhy is empty then next repeat
      add 1 to tBad
      replace return with "; " in tWhy
      put sGames[tId]["name"] & ":" && tWhy & return after tOut
   end repeat
   sort lines of tOut
   put "Verify Files" into field "Title" of me
   if tBad is 0 then
      put tN && "titles checked: every folder is complete." into field "Details" of me
   else
      put tN && "titles checked," && tBad && "with problems:" & return & return & tOut into field "Details" of me
   end if
   VL.Say "Verified" && tN && "titles," && tBad && "with problems"
end VL.VerifyAll

-------------------------------------------------------------------- playing

-- a game's folder in its own window (as LIB_DEV's GL.Open, from the install's own files).
-- pQuitOnClose: closing the window ends the program. Returns empty, or why it could not.
function VL.Play pFolder, pQuitOnClose
   local tVersion, tG, tFile, tScript, tEngine, tPlayer, tNotes, tName, tStack, tInfo, tErr, tLevels, tAt
   global gV3DSkin
   replace "\" with "/" in pFolder
   if char -1 of pFolder is "/" then delete char -1 of pFolder
   put VL.ReadKV(pFolder & "/game.txt") into tG
   if tG["base"] is not empty then
      -- saved with "Save game as...": the script of the game it is made from, under its own name
      set the itemDelimiter to "/"
      put item -1 of pFolder into tVersion
      set the itemDelimiter to comma
      if sGames is empty then VL.Scan
      put VL.BaseFile(tG["base"]) into tAt
      if tAt is empty then return "the game it is made from is not here:" && tG["base"]
      set the itemDelimiter to "/"
      put item 1 to -2 of tAt into pFolder
      put item -1 of tAt into tG["script"]
      set the itemDelimiter to comma
   end if
   if tG["script"] is empty then return "not a game folder (no game.txt):" && pFolder
   if tG["script"] contains "/" or tG["script"] contains "\" then return "game.txt: the script is a file beside it, without a folder"
   put pFolder & "/" & tG["script"] into tFile
   put VL.ReadText(tFile) into tScript
   if tScript is empty then return "no game script:" && tFile
   put VL.EngineFile(pFolder, "vibe_engine_xt3d.livecodescript") into tEngine
   if tEngine is empty then return "Vibecode3D Common has no engine (Engine/vibe_engine_xt3d.livecodescript)"
   put VL.ReadText(VL.EngineFile(pFolder, "game_player.livecodescript")) into tPlayer
   if tPlayer is empty then return "Vibecode3D Common has no game player (Engine/game_player.livecodescript)"
   try
      if not ("VibeEngineXt3d" is among the lines of the stacksInUse) then start using stack tEngine
   catch tErr
      return "the engine did not load:" && line 1 of tErr
   end try
   put VL.EngineFile(pFolder, "GameNotes.livecodescript") into tNotes
   if tNotes is not empty and not ("GameNotes" is among the lines of the frontScripts) then
      try
         start using stack tNotes
         insert script of stack "GameNotes" into front
      catch tErr
      end try
   end if
   put empty into gV3DSkin
   -- Vibecode3D_Play_<Name>.livecodescript: the card is "Play.<Name>"
   put tG["script"] into tName
   if tName begins with "Vibecode3D_Play_" then delete char 1 to 16 of tName
   set the itemDelimiter to "."
   put item 1 of tName into tName
   VL.Audio pFolder, tName, tFile
   put "Play" && tName into tStack
   if tVersion is not empty then put "Play" && tVersion into tStack
   if there is a stack tStack then close stack tStack
   lock messages
   create invisible stack tStack
   unlock messages
   set the defaultStack to tStack
   set the script of stack tStack to tPlayer
   if the result is not empty then
      put the result into tErr
      delete stack tStack
      return "the game player does not compile:" && tErr
   end if
   set the name of card 1 of stack tStack to "Play." & tName
   set the script of card 1 of stack tStack to tScript
   if the result is not empty then
      put the result into tErr
      delete stack tStack
      return tName && "does not compile:" && tErr
   end if
   -- the level menu: <Prefix>.StartLevel, 5 levels unless the header says otherwise
   put 0 into tLevels
   repeat for each line tAt in tScript
      if word 1 of tAt is "on" and word 2 of tAt ends with ".StartLevel" then
         set the uPrefix of stack tStack to char 1 to -12 of word 2 of tAt
         put 5 into tLevels
         exit repeat
      end if
   end repeat
   if tLevels > 0 and matchText(line 1 to 30 of tScript, "(?i)\b([0-9]+) levels", tAt) then
      if tAt is an integer and tAt > 0 and tAt < 100 then put tAt into tLevels
   end if
   set the uGame of stack tStack to tName
   if tVersion is not empty then
      set the uBase of stack tStack to tName
      set the uGame of stack tStack to tVersion
   end if
   set the uScriptFile of stack tStack to tFile
   set the uLibs of stack tStack to VL.Common()
   set the uLevels of stack tStack to tLevels
   set the uQuitOnClose of stack tStack to (pQuitOnClose is true)
   set the uErrorFile of stack tStack to VL.ErrorFile()
   set the backgroundColor of stack tStack to "0,0,0"
   set the resizable of stack tStack to false
   set the destroyStack of stack tStack to true
   if tG["name"] is not empty then put tG["name"] into tName
   set the title of stack tStack to tName && "|  Vibecode3D  |  Escape pauses, ... top right: Reset, Levels, Quit"
   set the rect of stack tStack to VL.WindowRect()
   try
      show stack tStack
      go stack tStack
   catch tErr
      return "the window did not open:" && line 1 of tErr
   end try
   send "Player.Start" to stack tStack in 50 milliseconds
   return empty
end VL.Play

function VL.WindowRect
   local tL, tT
   put max(0, (item 3 of the screenRect - 900) div 2) into tL
   put max(30, (item 4 of the screenRect - 600) div 2) into tT
   return tL, tT, tL + 900, tT + 600
end VL.WindowRect

-- %LOCALAPPDATA%\Vibecode3D\logs\ (this machine only, safe to lose), else the temporary folder
function VL.LogFolder
   local tDir, tErr
   put $LOCALAPPDATA into tDir
   if tDir is empty then
      put specialFolderPath("temporary") into tDir
   else
      replace "\" with "/" in tDir
      put "/Vibecode3D" after tDir
      try
         if there is not a folder tDir then create folder tDir
         put "/logs" after tDir
         if there is not a folder tDir then create folder tDir
      catch tErr
         put specialFolderPath("temporary") into tDir
      end try
   end if
   return tDir
end VL.LogFolder

function VL.ErrorFile
   return VL.LogFolder() & "/game_errors.txt"
end VL.ErrorFile

command VL.Log pText
   local tFile, tText, tErr
   try
      put VL.LogFolder() & "/launcher.txt" into tFile
      put VL.ReadText(tFile) into tText
      put the short date && the long time & tab & pText & return after tText
      put textEncode(tText, "UTF-8") into URL ("binfile:" & tFile)
   catch tErr
   end try
end VL.Log

function VL.OneLine pText
   replace return with " / " in pText
   if pText is empty then return "it said nothing"
   return pText
end VL.OneLine

-------------------------------------------------------------------- the tools (as LIB_PUBLIC/itch/launcher.livecodescript opens them)

-- this copy is for one tool: pWhat tool (pName: its file, one of the list) or comfy (pName: one of Comfy Games' games)
command VL.StartTool pWhat, pName, pPort
   local tWhy, tErr, tTool
   put pName into tTool
   if pWhat is "comfy" then put "LIB_COMFY/Player/ComfyGames.livecode" into tTool
   VL.ScanTools
   if sGames["tool:" & tTool]["tool"] is empty then
      answer "Vibecode3D has no" && pWhat && quote & pName & quote & "." & return & "Start it by itself and choose from its list."
      quit
      exit VL.StartTool
   end if
   put the effective filename of me into gVibeKit["exe"]
   put VL.Common() into gVibeKit["projects"]
   put "Vibecode3D" into gVibeKit["name"]
   put false into gVibeKit["bench"]
   -- the program was built without the window behind "ask"
   if there is not a stack "Ask Dialog" and there is a file (VL.Common() & "/ask_dialog.livecodescript") then
      set the visible of stack (VL.Common() & "/ask_dialog.livecodescript") to true
   end if
   try
      if tTool contains "ComfyGames" then
         if pWhat is "tool" then put empty into pName
         put VL.OpenComfy(pName) into tWhy
      else
         go stack (VL.Common() & "/" & tTool)
         put the short name of stack (VL.Common() & "/" & tTool) into gVibeKit["window"]
         show stack gVibeKit["window"]
      end if
   catch tErr
      put "error:" && line 1 to 3 of tErr into tWhy
   end try
   if tWhy is not empty then
      VL.Log "could not open" && pName & ":" && tWhy
      answer "Vibecode3D could not open" && pName & ":" & return & tWhy
      quit
      exit VL.StartTool
   end if
   if pPort is not empty and there is a file VL.PortLib() then
      start using stack VL.PortLib()
      DevServer.Start pPort, gVibeKit["window"]
      VL.Log "the tool's AI port:" && VL.OneLine(the result)
   end if
   send "VL.ToolWatch" to me in 4 seconds
end VL.StartTool

-- Comfy Games, or one of its games; its script read from the text file beside it
function VL.OpenComfy pGame
   local tFile, tText
   put empty into gVibeKit["game"]
   put VL.Common() & "/LIB_COMFY/Player/" into tFile
   lock messages
   go invisible stack (tFile & "ComfyGames.livecode")
   unlock messages
   put VL.ReadText(tFile & "comfy_games.livecodescript") into tText
   if line 1 of tText begins with "script " then put empty into line 1 of tText
   set the script of stack "ComfyGames" to tText
   if the result is not empty then return "comfy_games.livecodescript does not compile:" && the result
   if pGame is empty then
      show stack "ComfyGames"
   else
      dispatch function "CG.FileOf" to stack "ComfyGames" with pGame
      put the result into gVibeKit["game"]
      if gVibeKit["game"] is empty then return "it is not in Comfy Games' list."
   end if
   put "ComfyGames" into gVibeKit["window"]
   if pGame is not empty then put "Play" && pGame into gVibeKit["window"]      -- its list closes itself
   dispatch "CG.Start" to stack "ComfyGames"
   return empty
end VL.OpenComfy

-- the program ends with the tool's last window, its AI port with it
command VL.ToolWatch
   local tStack
   repeat for each line tStack in the openStacks
      if tStack is not the short name of me and the visible of stack tStack then
         send "VL.ToolWatch" to me in 500 milliseconds
         exit VL.ToolWatch
      end if
   end repeat
   VL.Quit
end VL.ToolWatch

-------------------------------------------------------------------- the AI port (LIB_MCP), as in LIB_DEV's Game Browser

function VL.PortValid pPort
   return pPort is an integer and pPort >= 1024 and pPort <= 65534
end VL.PortValid

function VL.PortOn
   local tErr
   try
      return DevServer.Running()
   catch tErr
      return false
   end try
end VL.PortOn

function VL.Port
   local tPort
   put kPort into tPort
   if VL.UseConfig() then put Config.Get("ai_port_library", "port", kPort) into tPort
   if not VL.PortValid(tPort) then return kPort
   return tPort
end VL.Port

function VL.PortLib
   return VL.Common() & "/LIB_MCP/livecode/lib_mcp.livecodescript"
end VL.PortLib

-- its button says at all times whether it is on
command VL.PortShow
   if there is not a button "AIPort" of me then exit VL.PortShow
   if VL.PortOn() then
      set the label of button "AIPort" of me to "AI port: ON (" & VL.Port() & ")"
      set the backgroundColor of button "AIPort" of me to "255,190,60"
      set the foregroundColor of button "AIPort" of me to "20,16,0"
      set the label of button "PortSwitch" of me to "TURN OFF"
   else
      set the label of button "AIPort" of me to "AI port: off"
      set the backgroundColor of button "AIPort" of me to "44,49,66"
      set the foregroundColor of button "AIPort" of me to "220,226,240"
      set the label of button "PortSwitch" of me to "TURN ON"
   end if
end VL.PortShow

-- pOn: the port's page in the place of a game's; false: its controls away, the game's back
command VL.PortPage pOn
   local tObj
   repeat for each item tObj in "Play,Folder,Verify"
      set the visible of button tObj of me to not pOn
   end repeat
   repeat for each item tObj in "PortSwitch,PortCopy,PortLM,PortChange"
      set the visible of button tObj of me to pOn
   end repeat
   set the visible of field "PortNumber" of me to pOn
   VL.PortShow
   if not pOn then exit VL.PortPage
   set the hilitedLine of field "Games" of me to empty
   put "AI port" into field "Title" of me
   put VL.Port() into field "PortNumber" of me
   put VL.PortText() into field "Details" of me
end VL.PortPage

-- remembered: a library closed with the port on opens with it on
command VL.PortSwitch pOn
   local tSaid
   if pOn then
      if there is not a file VL.PortLib() then
         VL.Log "the Library's AI port: not on, not found:" && VL.PortLib()
         VL.Say "Not found:" && VL.WinPath(VL.PortLib())
         exit VL.PortSwitch
      end if
      if "LIB_MCP" is not among the lines of the stacksInUse then start using stack VL.PortLib()
      DevServer.Start VL.Port(), the short name of me
      put the result into tSaid
      -- why a port did not start is in the log: the line in the window cuts a long message off (28 Dec, the laptop)
      VL.Log "the Library's AI port:" && VL.OneLine(tSaid)
      if VL.PortOn() then
         put "The AI port is on, number" && VL.Port() & ". This computer only." into tSaid
      end if
   else if VL.PortOn() then
      DevServer.Stop
      VL.Log "the Library's AI port: off"
      put "The AI port is closed. A game already open keeps its own until you close it." into tSaid
   end if
   if VL.UseConfig() then
      Config.Set "ai_port_library", "on", VL.PortOn()
      Config.Set "ai_port_library", "install", VL.InstallMark()
   end if
   VL.PortShow
   if the visible of button "PortSwitch" of me then put VL.PortText() into field "Details" of me
   VL.Say tSaid
end VL.PortSwitch

command VL.PortSet pPort
   if not VL.PortValid(pPort) then
      VL.Say "A port is a whole number from 1024 to 65534."
      put VL.Port() into field "PortNumber" of me
      exit VL.PortSet
   end if
   if not VL.UseConfig() then exit VL.PortSet
   Config.Set "ai_port_library", "port", pPort
   if VL.PortOn() then VL.PortSwitch true
   VL.PortPage true
   VL.Say "The AI port's number is" && pPort & "."
end VL.PortSet

command VL.PortStart
   if not VL.UseConfig() or Config.Get("ai_port_library", "on", false) is not true then exit VL.PortStart
   if Config.Get("ai_port_library", "install", empty) is VL.InstallMark() then
      VL.PortSwitch true
      exit VL.PortStart
   end if
   -- the setting is in Documents and outlives an uninstall: a new install, or an update, starts with the port off (owner, 29 Dec 2026)
   Config.Set "ai_port_library", "on", false
   VL.Log "the Library's AI port: off, this is a new install or an update"
   VL.Say "The AI port was on before this install. It is off now: AI port, Turn on."
end VL.PortStart

-- which install this is: the version and the minute, from the installer's install.txt; empty: not installed by it
function VL.InstallMark
   local tLine, tMark
   repeat for each line tLine in VL.ReadText(VL.Root() & "/install.txt")
      if word 1 of tLine is among the items of "version,installed" then put word 2 to -1 of tLine & space after tMark
   end repeat
   return word 1 to -1 of tMark
end VL.InstallMark

-- the copy that plays a game: its own port, for as long as its window is open
command VL.GamePort pPort
   local tLine
   if there is not a file VL.PortLib() then exit VL.GamePort
   repeat for each line tLine in the openStacks
      if tLine begins with "Play " then
         start using stack VL.PortLib()
         DevServer.Start pPort, tLine
         VL.Log "the game's AI port:" && VL.OneLine(the result)
         exit repeat
      end if
   end repeat
end VL.GamePort

function VL.PortText
   local tOn
   put "off" into tOn
   if VL.PortOn() then put "ON" into tOn
   return "The AI port is" && tOn & ". Its number:" && VL.Port() & return & return & \
         "It lets an AI on this computer make and change games: write one, start it, look at it and read the errors." & return & return & \
         "BEFORE YOU TURN IT ON" & return & \
         "A program that uses it can run any script with the same rights as you: read, change and delete files." && \
         "It answers this computer only, and only with the password in its token file (new each time). Turn it off when you are done." & return & return & \
         "WHICH AI CAN USE IT" & return & \
         "One that can run commands on this computer, such as Claude Code: Copy How to Connect, and paste that to it." & return & \
         "One in LM Studio: Copy for LM Studio, once. The steps then stand here." & return & \
         "A plain chat cannot use it, however good the AI is: it can only write text." & return & return & \
         "A game started while the port is on listens on the next number up." & return & \
         "Left on, it is on again the next time you open Vibecode3D. After an update or a new install it is off." & return & return & \
         "Games made by you or your AI are in" & return & VL.WinPath(VL.MineFolder())
end VL.PortText

function VL.PortHowTo
   return "This is for an AI that can run commands on this computer. Do the work yourself; nothing here is broken." & return & \
         "If you have tools called list_games and open_game, use those and skip the rest of this." & return & \
         "If you cannot run commands, say so in one sentence and stop: give no steps to the user." & return & \
         "Vibecode3D is running on this computer and listens on http://127.0.0.1:" & VL.Port() & return & \
         "Every request needs the header X-Token: line 1 of C:\LIB_MCP\devtoken_" & VL.Port() & ".txt" & return & \
         "A game started from it listens on" && VL.Port() + 1 && "(its own token file, the same way)." & return & \
         "Read this first:" && VL.WinPath(VL.Common() & "/LIB_PUBLIC/launcher/FOR_AI.md") & return & \
         "New games go in" && VL.WinPath(VL.MineFolder())
end VL.PortHowTo

-- the tools for LM Studio (LIB_MCP/python): their entry for its file mcp.json, without the braces around it
function VL.LMStudio
   local tFile
   put VL.WinPath(VL.Common() & "/LIB_MCP/python/lib_mcp/vibecode3d_mcp.py") into tFile
   replace "\" with "\\" in tFile
   return quote & "vibecode3d" & quote & ": {" & return & \
         "  " & quote & "command" & quote & ": " & quote & "py" & quote & "," & return & \
         "  " & quote & "args" & quote & ": [" & quote & "-3" & quote & ", " & quote & tFile & quote & ", " & \
         quote & "--port" & quote & ", " & quote & VL.Port() & quote & "]" & return & "}"
end VL.LMStudio

function VL.LMStudioText
   return "FOR LM STUDIO: copied. You do this once." & return & return & \
         "1. You need Python 3 (python.org), LM Studio 0.3.17 or newer, and a model that can use tools." & return & \
         "2. In LM Studio: the Program tab in the right hand sidebar, Install > Edit mcp.json." & return & \
         "3. Paste it between the two inner braces, after " & quote & "mcpServers" & quote & ": {   If something stands there already, put a comma between the two. Save." & return & \
         "4. See that vibecode3d is switched on for your chat." & return & \
         "5. Turn the AI port on here, and ask in the chat: Open Simple Test1   Nothing else needs to be pasted there." & return & return & \
         "The tools list, open, close, copy and change games. They write only in your own games folder; a game that came with Vibecode3D is copied first." && \
         "Each change must compile, and the script before it is kept beside it." & return & return & \
         "If you change the port's number here, copy this again. Click AI port to go back."
end VL.LMStudioText

-- what an AI needs of the library: the titles, and play one by its name
function VL.Titles
   return field "Games" of me
end VL.Titles

function VL.PlayNamed pName
   local tId, tN
   put "All titles" into sFilter
   set the label of button "Filter" of me to sFilter
   VL.Refresh
   repeat for each line tId in sOrder
      add 1 to tN
      if sGames[tId]["name"] is pName or (sGames[tId]["mine"] is not empty and sGames[tId]["mine"] is pName) then
         VL.Select tN
         VL.PlaySelected
         return field "Status" of me
      end if
   end repeat
   return "not in the library:" && pName
end VL.PlayNamed

-- the port's /run and /eval land here, so they can use this stack's own handlers
on DevServer.Exec pCode
   local tErr
   try
      do pCode
      return the result
   catch tErr
      return "ERROR:" & return & tErr
   end try
end DevServer.Exec

function DevServer.Eval pCode
   return value(pCode)
end DevServer.Eval

-------------------------------------------------------------------- test hooks

command VL.TestRoot pPath
   put pPath into sTestRoot
end VL.TestRoot

function VL.Count
   return the number of lines of sOrder
end VL.Count

function VL.NameOf pId
   return sGames[pId]["name"]
end VL.NameOf

function VL.Field pName
   return field pName of me
end VL.Field

function VL.SelId
   return sSel
end VL.SelId

function VL.FolderOf pName
   local tId
   repeat for each key tId in sGames
      if sGames[tId]["name"] is pName then return sGames[tId]["folder"]
   end repeat
   return empty
end VL.FolderOf
