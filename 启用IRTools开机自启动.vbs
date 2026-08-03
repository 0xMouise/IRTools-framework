Option Explicit

Dim shell, fso, root, startup, link, shortcut, launcher
Set shell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
root = fso.GetParentFolderName(WScript.ScriptFullName)
launcher = root & "\FoxTools\启动IRTools+IRSearch.vbs"
startup = shell.SpecialFolders("Startup")
link = startup & "\IRTools.lnk"

Set shortcut = shell.CreateShortcut(link)
shortcut.TargetPath = shell.ExpandEnvironmentStrings("%SystemRoot%\System32\wscript.exe")
shortcut.Arguments = """" & launcher & """"
shortcut.WorkingDirectory = root
shortcut.WindowStyle = 7
If fso.FileExists(root & "\config\irtools-avatar.ico") Then
    shortcut.IconLocation = root & "\config\irtools-avatar.ico,0"
End If
shortcut.Description = "IRTools 与 IRSearch 开机启动"
shortcut.Save
MsgBox "IRTools 开机自启动已启用。", 64, "IRTools"
