script "Ask Dialog"
######################################################################################
## The window behind xTalk's "ask" command. The engine opens a stack of this name whenever a script says
## ask "New name:" with "my power". The program these downloads run on was built without one, and then "ask" shows nothing
## and hands its own raw request back as the answer. The launcher script loads this file when there is no other Ask Dialog.
## The engine passes the request in the dialogData, five parts with a null between them:
##   ask plain (or ask password, ask clear), title, question, the text to start with, a flag
## and takes the answer from the dialogData; "cancel" comes back in the result.
######################################################################################

constant kW = 440

on preOpenStack
   local tAsk, tH
   put the dialogData into tAsk
   set the itemDelimiter to null
   if there is not a field "Answer" of me then Ask.Build
   set the title of me to item 2 of tAsk
   set the text of field "Question" of me to item 3 of tAsk
   set the text of field "Answer" of me to item 4 of tAsk
   set the itemDelimiter to comma
   put max(20, the formattedHeight of field "Question" of me) into tH
   set the rect of me to Ask.Place(kW, tH + 104)
   set the rect of field "Question" of me to 16, 14, kW - 16, 14 + tH
   set the rect of field "Answer" of me to 16, tH + 24, kW - 16, tH + 50
   set the rect of button "Cancel" of me to kW - 196, tH + 64, kW - 110, tH + 90
   set the rect of button "OK" of me to kW - 102, tH + 64, kW - 16, tH + 90
end preOpenStack

on openStack
   select text of field "Answer" of me
end openStack

-- in the middle of the window that asks, and never off the screen
function Ask.Place pW, pH
   local tScreen, tX, tY, tErr
   put the working screenRect into tScreen
   put (item 1 of tScreen + item 3 of tScreen) div 2 into tX
   put (item 2 of tScreen + item 4 of tScreen) div 2 into tY
   try
      if the visible of the topStack and the short name of the topStack is not "Ask Dialog" then
         put item 1 of the loc of the topStack into tX
         put item 2 of the loc of the topStack into tY
      end if
   catch tErr
   end try
   put max(item 1 of tScreen, min(tX - pW div 2, item 3 of tScreen - pW)) into tX
   put max(item 2 of tScreen + 32, min(tY - pH div 2, item 4 of tScreen - pH)) into tY
   return tX, tY, tX + pW, tY + pH
end Ask.Place

command Ask.Build
   local tName
   set the defaultStack to the short name of me
   set the resizable of me to false
   set the backgroundColor of me to "34,34,42"
   repeat for each item tName in "Question,Answer"
      reset the templateField
      set the textSize of the templateField to 13
      set the foregroundColor of the templateField to "230,230,234"
      set the backgroundColor of the templateField to "18,18,24"
      set the borderColor of the templateField to "90,90,110"
      set the threeD of the templateField to false
      if tName is "Question" then
         set the lockText of the templateField to true
         set the traversalOn of the templateField to false
         set the opaque of the templateField to false
         set the showBorder of the templateField to false
      else
         set the margins of the templateField to "6,8,6,2"
         set the dontWrap of the templateField to true
      end if
      create field tName
   end repeat
   set the width of field "Question" to kW - 32
   reset the templateField
   repeat for each item tName in "Cancel,OK"
      reset the templateButton
      set the style of the templateButton to "rectangle"
      set the threeD of the templateButton to false
      set the borderColor of the templateButton to "90,90,110"
      set the foregroundColor of the templateButton to "230,230,234"
      set the backgroundColor of the templateButton to "52,52,66"
      set the textSize of the templateButton to 13
      create button tName
   end repeat
   reset the templateButton
end Ask.Build

command Ask.Done pText, pCancelled
   if pCancelled then
      set the dialogData to empty
   else
      set the dialogData to pText
   end if
   close me
   if pCancelled then return "Cancel"
   return empty
end Ask.Done

on mouseUp
   if the short name of the target is "OK" then Ask.Done the text of field "Answer" of me, false
   if the short name of the target is "Cancel" then Ask.Done empty, true
end mouseUp

on returnInField
   Ask.Done the text of field "Answer" of me, false
end returnInField

on enterInField
   Ask.Done the text of field "Answer" of me, false
end enterInField

on returnKey
   Ask.Done the text of field "Answer" of me, false
end returnKey

on escapeKey
   Ask.Done empty, true
end escapeKey

on closeStackRequest
   Ask.Done empty, true
end closeStackRequest
