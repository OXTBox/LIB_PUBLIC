script "@NAME@_Launcher_Script"
######################################################################################
## @NAME@: the launcher script. @EXE@ opens this file, because it has the same name and sits beside it.
## Change anything here or in the projects folder and start @EXE@ again: nothing has to be built.
##
##   @EXE@                                the Game Browser: every game, the tools, the AI port
## The browser starts everything else as a second copy of the same program:
##   @EXE@ <this file> play  <Game>       the game in its own window
##   @EXE@ <this file> bench <Game>       the game drawn by raylib (raylib-xtalk only)
##   @EXE@ <this file> tool  <stack file> a tool, its path from the projects folder
##   @EXE@ <this file> comfy <game file>  a game Comfy Games made
##   a number after that: the AI port that copy listens on (only while the user has the AI port on)
######################################################################################

global gVibeKit, gXt3dFolder, gXbNoServer

on openStack
   if the long id of the target is not the long id of this card of me and the long id of the target is not the long id of me then pass openStack
   send "Kit.Go" to me in 10 milliseconds
end openStack

command Kit.Go
   local tRoot, tWhat, tName, tPort, tWhy, tErr
   hide me
   put the effective filename of me into gVibeKit["front"]
   put gVibeKit["front"] into tRoot
   set the itemDelimiter to "/"
   delete the last item of tRoot
   put tRoot & "/@EXE@" into gVibeKit["exe"]
   put @BENCH@ into gVibeKit["bench"]
   put "@NAME@" into gVibeKit["name"]
   put tRoot & "/projects" into gVibeKit["projects"]
   if there is not a file (gVibeKit["projects"] & "/LIB_DEV/livecode/game_launch.livecodescript") then
      answer "The projects folder is not beside this program." & return & "Unzip everything first (right-click the zip, Extract All), then start it from the new folder."
      quit
   end if
   Kit.AskWindow gVibeKit["projects"]
   try
      put $2 into tWhat
      put $3 into tName
      put $4 into tPort
   catch tErr
   end try
   replace quote with empty in tName
   try
      switch tWhat
         case "play"
            put Kit.Play(tName) into tWhy
            break
         case "bench"
            put Kit.Bench(tName) into tWhy
            break
         case "tool"
            if tName contains "ComfyGames" then
               put Kit.Comfy(empty) into tWhy
            else
               put Kit.Tool(tName) into tWhy
            end if
            break
         case "comfy"
            put Kit.Comfy(tName) into tWhy
            break
         default
            put Kit.Browser() into tWhy
      end switch
   catch tErr
      put "error:" && line 1 to 3 of tErr into tWhy
   end try
   if tWhy is not empty then
      answer "@NAME@ could not open" && tName & ":" & return & tWhy
      quit
   end if
   if tPort is an integer then Kit.Port tPort, gVibeKit["window"]
end Kit.Go

-- the program was built without the window behind "ask": take ours (projects/ask_dialog.livecodescript)
command Kit.AskWindow pProjects
   if there is a stack "Ask Dialog" then exit Kit.AskWindow
   if there is not a file (pProjects & "/ask_dialog.livecodescript") then exit Kit.AskWindow
   set the visible of stack (pProjects & "/ask_dialog.livecodescript") to true      -- loaded, not opened; hidden (as it starts here), "ask" would not wait for it
end Kit.AskWindow

-- the Game Browser's window, with its script read from the text file beside it
function Kit.Browser
   local tFolder
   put gVibeKit["projects"] & "/LIB_DEV/livecode/" into tFolder
   lock messages
   go invisible stack (tFolder & "GAME_Browser.livecode")
   unlock messages
   set the script of stack "GAME_Browser" to Kit.Text(tFolder & "game_browser.livecodescript")
   if the result is not empty then return "game_browser.livecodescript does not compile:" && the result
   set the title of stack "GAME_Browser" to "@NAME@ | double-click a game to play it, right-click for more"
   set the defaultStack to "GAME_Browser"
   dispatch "GB.Layout" to stack "GAME_Browser"
   if there is a button "xt3dCheck" of stack "GAME_Browser" then
      set the visible of button "xt3dCheck" of stack "GAME_Browser" to gVibeKit["bench"]
      set the hilite of button "xt3dCheck" of stack "GAME_Browser" to gVibeKit["bench"]
      set the hilite of button "VibeCheck" of stack "GAME_Browser" to not gVibeKit["bench"]
   end if
   set the destroyStack of stack "GAME_Browser" to true
   set the topLeft of stack "GAME_Browser" to 200, 32
   show stack "GAME_Browser"
   set the defaultStack to "GAME_Browser"
   dispatch "GB.Refresh" to stack "GAME_Browser"
   dispatch "GB.PortStart" to stack "GAME_Browser"
   focus on field "Games_List" of stack "GAME_Browser"
   return empty
end Kit.Browser

function Kit.Play pName
   start using stack (gVibeKit["projects"] & "/LIB_DEV/livecode/game_launch.livecodescript")
   put "Play" && pName into gVibeKit["window"]
   return GL.Open(gVibeKit["projects"], pName, true)
end Kit.Play

function Kit.Bench pName
   local tDir
   put gVibeKit["projects"] & "/xt3D_Raylib_Livecode_Bridge" into tDir
   put tDir & "/extension" into gXt3dFolder
   put true into gXbNoServer
   go stack (tDir & "/testbench/xt3d_testBench_lib_mcp.livecodescript")
   put the short name of the topStack into gVibeKit["window"]
   wait 500 milliseconds with messages      -- raylib's view is up
   dispatch "xbListGames" to stack gVibeKit["window"]
   if pName is not empty then dispatch "xbPlayGame" to stack gVibeKit["window"] with pName
   return empty
end Kit.Bench

function Kit.Tool pPath
   local tFile
   put gVibeKit["projects"] & "/" & pPath into tFile
   if there is not a file tFile then return "not found:" && tFile
   go stack tFile
   put the short name of stack tFile into gVibeKit["window"]
   show stack gVibeKit["window"]
   return empty
end Kit.Tool

-- Comfy Games, or one of its games (pGame: the game's file); its script read from the text file beside it
function Kit.Comfy pGame
   local tFile
   put pGame into gVibeKit["game"]
   put gVibeKit["projects"] & "/LIB_COMFY/Player/ComfyGames" into tFile
   lock messages
   go invisible stack (tFile & ".livecode")
   unlock messages
   set the script of stack "ComfyGames" to Kit.Text(gVibeKit["projects"] & "/LIB_COMFY/Player/comfy_games.livecodescript")
   if the result is not empty then return "comfy_games.livecodescript does not compile:" && the result
   if pGame is empty then show stack "ComfyGames"
   put "ComfyGames" into gVibeKit["window"]
   dispatch "CG.Start" to stack "ComfyGames"
   return empty
end Kit.Comfy

command Kit.Port pPort, pStack
   start using stack (gVibeKit["projects"] & "/LIB_MCP/livecode/lib_mcp.livecodescript")
   DevServer.Start pPort, pStack
end Kit.Port

function Kit.Text pFile
   local tText
   put textDecode(URL ("binfile:" & pFile), "UTF-8") into tText
   replace numToChar(13) & numToChar(10) with return in tText
   if line 1 of tText begins with "script " then put empty into line 1 of tText   -- a stack file's own first line
   return tText
end Kit.Text
