script "@NAME@_Launcher_Script"
######################################################################################
## @NAME@: the launcher script. @EXE@ opens this file, because it has the same name and sits beside it.
## Change anything here or in the projects folder and start @EXE@ again: nothing has to be built.
## It opens projects/LIB_EMITTERS/energy_editor.livecodescript, and the program ends when that window is closed.
######################################################################################

constant kEditor = "energy_editor"

on openStack
   if the long id of the target is not the long id of this card of me and the long id of the target is not the long id of me then pass openStack
   send "Kit.Go" to me in 10 milliseconds
end openStack

command Kit.Go
   local tRoot, tFile, tErr
   hide me
   put the effective filename of me into tRoot
   set the itemDelimiter to "/"
   delete the last item of tRoot
   put tRoot & "/projects/LIB_EMITTERS/energy_editor.livecodescript" into tFile
   if there is not a file tFile then
      answer "The projects folder is not beside this program." & return & "Unzip everything first (right-click the zip, Extract All), then start it from the new folder."
      quit
   end if
   Kit.AskWindow tRoot & "/projects"
   try
      go stack tFile
   catch tErr
      answer "The Energy Editor could not open:" & return & line 1 to 3 of tErr
      quit
   end try
   Kit.Fit
   show stack kEditor      -- a script opened from this program starts hidden, and the program ends when no window is left to see
end Kit.Go

-- the program was built without the window behind "ask": take ours (projects/ask_dialog.livecodescript)
command Kit.AskWindow pProjects
   if there is a stack "Ask Dialog" then exit Kit.AskWindow
   if there is not a file (pProjects & "/ask_dialog.livecodescript") then exit Kit.AskWindow
   set the visible of stack (pProjects & "/ask_dialog.livecodescript") to true      -- loaded, not opened; hidden (as it starts here), "ask" would not wait for it
end Kit.AskWindow

-- on a small screen: move the window to the left and up until it fits
command Kit.Fit
   local tScreen, tDX, tDY
   set the itemDelimiter to comma
   put the working screenRect into tScreen
   put max(0, item 3 of the rect of stack kEditor - item 3 of tScreen) into tDX
   put max(0, item 4 of the rect of stack kEditor - item 4 of tScreen) into tDY
   set the left of stack kEditor to max(item 1 of tScreen, the left of stack kEditor - tDX)
   set the top of stack kEditor to max(item 2 of tScreen, the top of stack kEditor - tDY)
end Kit.Fit
