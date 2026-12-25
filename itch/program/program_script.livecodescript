######################################################################################
## STACK SCRIPT: "Itch_Program"  (LIB_PUBLIC/itch, 25 Dec 2026, Claude Opus; tube sc-01)
## The program in our itch.io downloads. One build serves them all; make_itch.py names the copies.
## It opens ONE script, and which one is written here (Program.Known), never taken from the program's own
## name: a renamed copy opens the same script. It opens no file it is given: not on the command line, not dropped on it.
## What it takes on the command line (our browser starts a second copy of the program for each game or tool):
##   play|bench|comfy <Name> [port]     a name: letters, digits, _ and -
##   tool <stack file> [port]           a path below the projects folder: no "..", no drive, no \
## Checked here for its form, before anything is opened; the script it opens then checks the name against its own lists
## (launcher.livecodescript, Kit.Allowed). Anything else: a message, and it ends.
## The words go on in the global gVibeKit: "what", "who", "port".
## It hides itself, and quits when the last window has closed (as LIB_DEV's Script_Launcher).
## Built in OXT-Beyond from Itch_Program.livecode, which holds this script (README.md): change both.
######################################################################################

global gVibeKit

local sSelf       -- the long id of this stack

-- once in front, every stack's openStack passes through here: act only on this stack's own first one
on openStack
   if sSelf is empty then
      put the long id of me into sSelf
      if Program.IsExe() then send "Program.Go" to me in 10 milliseconds      -- in the IDE it only shows, so it can be built
   end if
   pass openStack
end openStack

function Program.IsExe
   return the environment is "standalone application"
end Program.IsExe

-- the scripts it can open, and the first words each may be started with
function Program.Known
   return "Vibecode3D.livecodescript:play,tool,comfy" & return & \
         "raylib-xtalk-games.livecodescript:play,bench,tool,comfy" & return & \
         "Energy_Editor.livecodescript:" & return & \
         "raylib-xtalk-examples.livecodescript:"
end Program.Known

command Program.Go
   local tLine, tWords, tWhy, tErr, tArgs
   hide me
   Program.Dialogs
   put Program.Script(Program.Folder()) into tLine
   if tLine is empty then
      answer "The files that belong to this program are not beside it." & return & \
            "Unzip everything first (right-click the zip, Extract All), then start it from the new folder."
      quit
      exit Program.Go
   end if
   set the itemDelimiter to ":"
   put item 2 of tLine into tWords
   put item 1 of tLine into tLine
   try
      put $1 into tArgs[1]
      put $2 into tArgs[2]
      put $3 into tArgs[3]
      put $4 into tArgs[4]
   catch tErr      -- fewer words than that
   end try
   put Program.Wrong(tWords, tArgs[1], tArgs[2], tArgs[3], tArgs[4]) into tWhy
   if tWhy is not empty then
      answer tWhy & return & return & "Start the program by itself, with nothing dropped on it."
      quit
      exit Program.Go
   end if
   put tArgs[1] into gVibeKit["what"]
   put tArgs[2] into gVibeKit["who"]
   put tArgs[3] into gVibeKit["port"]
   try
      open stack (Program.Folder() & "/" & tLine)
      put the result into tWhy
   catch tErr
      put "error:" && line 1 to 3 of tErr into tWhy
   end try
   if tWhy is not empty then
      answer tLine && "could not be opened:" & return & tWhy
      quit
      exit Program.Go
   end if
   insert the script of me into front      -- its closeStack below hears every window that closes
   send "Program.QuitIfAlone" to me in 2 seconds
end Program.Go

-- the one script beside the program that is ours: "file:words"; empty: none
function Program.Script pFolder
   local tLine
   set the itemDelimiter to ":"
   repeat for each line tLine in Program.Known()
      if there is a file (pFolder & "/" & item 1 of tLine) then return tLine
   end repeat
   return empty
end Program.Script

-- why these words are refused; empty: their form is right
function Program.Wrong pWords, pWhat, pWho, pPort, pMore
   if pWhat is empty and pWho is empty and pPort is empty and pMore is empty then return empty
   if pWords is empty then return "This program does not open files or take words."
   if not matchText(pWhat, "\A[a-z]+\z") or pWhat is not among the items of pWords then return "This program does not open files or take other words."
   if pWhat is "tool" and (pWho contains ".." or not matchText(pWho, "\A[A-Za-z0-9_][A-Za-z0-9_ ./-]*\z")) then return "That is not one of its tools."
   if pWhat is not "tool" and not matchText(pWho, "\A[A-Za-z0-9_][A-Za-z0-9_-]*\z") then return "That is not the name of a game."
   if the number of chars of pWho > 120 then return "That name is too long."
   if pPort is not empty then
      if not matchText(pPort, "\A[0-9]{4,5}\z") then return "That is not a port number."
      if pPort < 1024 or pPort > 65535 then return "That is not a port number."
   end if
   if pMore is not empty then return "Too many words."
   return empty
end Program.Wrong

-- a program built in OXT-Beyond starts with its dialogs marked as open, and then "answer" comes back at once, unseen (ISSUES 0109)
command Program.Dialogs
   local tName
   repeat for each item tName in "Answer Dialog,Ask Dialog"
      if there is a stack tName then
         if the mode of stack tName is not 0 then
            lock messages
            close stack tName
            unlock messages
         end if
      end if
   end repeat
end Program.Dialogs

function Program.Folder
   local tPath
   put the effective filename of me into tPath
   replace "\" with "/" in tPath
   set the itemDelimiter to "/"
   return item 1 to -2 of tPath
end Program.Folder

-- in front: any window closing may have been the last. Later, not in here: quitting inside a closing window crashes (ISSUES 0110)
on closeStack
   if sSelf is not empty and Program.IsExe() then send "Program.QuitIfAlone" to sSelf in 300 milliseconds
   pass closeStack
end closeStack

command Program.QuitIfAlone
   if Program.IsExe() and Program.OtherWindows() is 0 then quit
end Program.QuitIfAlone

-- how many visible stacks are open besides this one
function Program.OtherWindows
   local tStack, tCount
   put 0 into tCount
   repeat for each line tStack in the openStacks
      if the long id of stack tStack is the long id of me then next repeat
      if the visible of stack tStack then add 1 to tCount
   end repeat
   return tCount
end Program.OtherWindows
