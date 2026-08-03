Option Explicit

Dim shell, fso, link
Set shell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
link = shell.SpecialFolders("Startup") & "\IRTools.lnk"
If fso.FileExists(link) Then
    fso.DeleteFile link, True
    MsgBox "IRTools 开机自启动已关闭。", 64, "IRTools"
Else
    MsgBox "当前没有发现 IRTools 开机自启动项。", 48, "IRTools"
End If
