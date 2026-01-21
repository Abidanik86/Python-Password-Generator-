# PowerShell script to create a desktop shortcut
$TargetFile = "D:\404\Projects\Python\Password Generator\dist\PasswordGenerator.exe"
$ShortcutFile = "$env:USERPROFILE\Desktop\Password Generator.lnk"
$WScriptShell = New-Object -ComObject WScript.Shell
$Shortcut = $WScriptShell.CreateShortcut($ShortcutFile)
$Shortcut.TargetPath = $TargetFile
$Shortcut.IconLocation = $TargetFile
$Shortcut.Description = "Secure Password Generator - Create strong passwords instantly"
$Shortcut.WorkingDirectory = "D:\404\Projects\Python\Password Generator\dist"
$Shortcut.Save()

Write-Host "✅ Desktop shortcut created: Password Generator.lnk"
Write-Host "🎯 You can now:"
Write-Host "   1. Pin the shortcut to taskbar"
Write-Host "   2. Pin the .exe file directly to taskbar"
Write-Host "   3. Add to Start Menu"