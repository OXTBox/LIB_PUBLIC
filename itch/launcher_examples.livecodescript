script "@NAME@_Launcher_Script"
######################################################################################
## @NAME@: the launcher script. @EXE@ opens this file, beside it, and no other.
## It loads the raylib extension from this download's own folder (extension), then opens the list of examples:
## examples_xt/ExamplesBrowser.livecodescript. The program ends when the last window is closed.
######################################################################################

constant kBrowser = "ExamplesBrowser"

on openStack
   if the long id of the target is not the long id of this card of me and the long id of the target is not the long id of me then pass openStack
   send "Kit.Go" to me in 10 milliseconds
end openStack

command Kit.Go
   local tRoot, tErr, tSaid
   hide me
   put the effective filename of me into tRoot
   set the itemDelimiter to "/"
   delete the last item of tRoot
   if there is not a file (tRoot & "/examples_xt/ExamplesBrowser.livecodescript") or there is not a file (tRoot & "/extension/module.2.lcm") then
      answer "The examples are not beside this program." & return & "Unzip everything first (right-click the zip, Extract All), then start it from the new folder."
      quit
      exit Kit.Go
   end if
   -- each example would look for the extension in its authors' folder; it is loaded already, so none does
   try
      set the revLibraryMapping["xt3d"] to tRoot & "/extension/code/x86_64-win32/xt3d.dll"
      load extension from file (tRoot & "/extension/module.2.lcm") with resource path (tRoot & "/extension")
      put the result into tSaid
      put value("xt3d_Version()") into tSaid
   catch tErr
      put empty into tSaid
   end try
   if not (tSaid begins with "xt3d") then
      answer "raylib could not be started." & return & "It needs Microsoft's Visual C++ runtime (x64), which most PCs have:" & return & "https://aka.ms/vs/17/release/vc_redist.x64.exe"
   end if
   try
      go stack (tRoot & "/examples_xt/ExamplesBrowser.livecodescript")
   catch tErr
      answer "The list of examples could not open:" & return & line 1 to 3 of tErr
      quit
      exit Kit.Go
   end try
   set the title of stack kBrowser to "raylib examples in xTalk | pick one, then Run in xt3d"
   show stack kBrowser
end Kit.Go
