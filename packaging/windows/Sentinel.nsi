Unicode true
RequestExecutionLevel user
Name "Sentinel 0.3.0"
OutFile "Sentinel-Setup.exe"
InstallDir "$LOCALAPPDATA\Programs\Sentinel"
!include MUI2.nsh
!include x64.nsh
!define KEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\SentinelCLI"
!define MUI_WELCOMEPAGE_TITLE "Sentinel 0.3.0 • Windows x64"
!define MUI_WELCOMEPAGE_TEXT "Майстер встановить Sentinel для вашого облікового запису та створить ярлики на робочому столі й у меню «Пуск».$\r$\n$\r$\nПісля запуску введіть /demo для демонстрації або /help для довідки."
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_INSTFILES
!define MUI_FINISHPAGE_RUN "$INSTDIR\sentinel.exe"
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "Ukrainian"
Function .onInit
  IfFileExists "$WINDIR\SysWOW64\cmd.exe" +3
  MessageBox MB_OK "Потрібна 64-бітна Windows."
  Abort
FunctionEnd
Section
  SetOutPath "$INSTDIR"
  File LICENSE
  File sentinel.exe
  nsExec::ExecToLog '"$INSTDIR\sentinel.exe" version'
  Pop $0
  StrCmp $0 "0" +3
  MessageBox MB_OK "Не вдалося запустити Sentinel. Код $0" /SD IDOK
  Abort
  nsExec::ExecToLog '"$INSTDIR\sentinel.exe" --install-path'
  Pop $0
  StrCmp $0 "0" +2
  MessageBox MB_OK "Не вдалося оновити PATH. Скористайтеся ярликом." /SD IDOK
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  CreateShortcut "$DESKTOP\Sentinel.lnk" "$INSTDIR\sentinel.exe"
  CreateShortcut "$SMPROGRAMS\Sentinel.lnk" "$INSTDIR\sentinel.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\SentinelCLI" "DisplayName" "Sentinel CLI"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\SentinelCLI" "DisplayVersion" "0.3.0"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\SentinelCLI" "UninstallString" '"$INSTDIR\Uninstall.exe"'
SectionEnd
Section Uninstall
  nsExec::ExecToLog '"$INSTDIR\sentinel.exe" --remove-path'
  Pop $0
  Delete "$DESKTOP\Sentinel.lnk"
  Delete "$SMPROGRAMS\Sentinel.lnk"
  Delete "$INSTDIR\sentinel.exe"
  Delete "$INSTDIR\LICENSE"
  Delete "$INSTDIR\Uninstall.exe"
  RMDir "$INSTDIR"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\SentinelCLI"
SectionEnd
