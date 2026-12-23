' CyberTracker: автозапуск при входе Windows (скрытое окно)
Set sh = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
batPath = fso.GetParentFolderName(scriptDir) & "\scripts\START_TRACKER.bat"
sh.Run """" & batPath & """", 0, False