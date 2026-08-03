@echo off
setlocal
title IRTools 快捷方式
set "Root=%~dp0"
set "Target=%Root%启动IRTools.vbs"
set "Icon=%Root%config\irtools-avatar.ico"
if not exist "%Target%" (
  echo 找不到启动文件：%Target%
  pause
  exit /b 1
)
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$shell=New-Object -ComObject WScript.Shell; $link=$shell.CreateShortcut([Environment]::GetFolderPath('Desktop') + '\\IRTools.lnk'); $link.TargetPath='wscript.exe'; $link.Arguments='""%Target%""'; $link.WorkingDirectory='%Root%'; $link.Description='IRTools 工具箱'; $link.IconLocation='%Icon%,0'; $link.Save()"
echo 已创建桌面快捷方式：IRTools.lnk
pause
