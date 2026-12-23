#define MyAppName "Vision RAW Finder v1.3"
#define MyAppVersion "1.3"
#define MyAppPublisher "Vision Photography"
#define MyAppExeName "Vision RAW Finder v1.3.exe"


[Setup]

AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}

DefaultDirName={autopf}\Vision RAW Finder v1.3

OutputDir=C:\visionrawfinder v1.1\Installer
OutputBaseFilename=Vision RAW Finder v1.3 Setup

Compression=lzma
SolidCompression=yes

WizardStyle=modern

SetupIconFile=C:\visionrawfinder v1.1\assets\vision_icon.ico


[Files]

Source: "C:\visionrawfinder v1.1\dist\Vision RAW Finder v1.3.exe"; DestDir: "{app}"; Flags: ignoreversion


[Icons]

Name: "{autodesktop}\Vision RAW Finder v1.3"; Filename: "{app}\Vision RAW Finder v1.3.exe"

Name: "{group}\Vision RAW Finder v1.3"; Filename: "{app}\Vision RAW Finder v1.3.exe"


[Run]

Filename: "{app}\Vision RAW Finder v1.3.exe"; Description: "Launch Vision RAW Finder v1.3"; Flags: nowait postinstall skipifsilent