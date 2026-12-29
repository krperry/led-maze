; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{EA773DA2-CB10-51CA-B511-82F50D3F6030}
AppName=LED Maze
AppVersion={#AppVersion}
AppVerName=LED Maze {#AppVersion}
DefaultDirName={autopf}\LED Maze
DefaultGroupName=LED Maze
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDMazeSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDMaze.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDMaze\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Maze"; Filename: "{app}\LEDMaze.exe"
Name: "{autodesktop}\LED Maze"; Filename: "{app}\LEDMaze.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDMaze.exe"; Description: "&Play LED Maze now"; Flags: nowait postinstall skipifsilent
