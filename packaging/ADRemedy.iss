; Installateur Windows d'ADRemedy (Inno Setup 6).
; Construit par packaging\Construire-Application.ps1 après PyInstaller :
;   ISCC.exe /DVersion=0.5.0 packaging\ADRemedy.iss
; Résultat : dist\ADRemedy-<version>-installation.exe
;
; Installation PAR UTILISATEUR (sans droits administrateur) dans
; %LOCALAPPDATA%\Programs\ADRemedy, comme la plupart des applications modernes.

#ifndef Version
  #define Version "0.0.0"
#endif

[Setup]
AppId={{96378D29-CB29-4FB7-914E-DA9B242B045D}
AppName=ADRemedy
AppVersion={#Version}
AppVerName=ADRemedy {#Version}
AppPublisher=Projet étudiant — Oteria Cyber School
AppComments=Génère un plan de remédiation Active Directory et des scripts PowerShell à partir d'un rapport PingCastle.
VersionInfoVersion={#Version}
VersionInfoDescription=Installation d'ADRemedy
DefaultDirName={localappdata}\Programs\ADRemedy
DefaultGroupName=ADRemedy
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=..\dist
OutputBaseFilename=ADRemedy-{#Version}-installation
SetupIconFile=adremedy.ico
UninstallDisplayIcon={app}\ADRemedy.exe
UninstallDisplayName=ADRemedy {#Version}
WizardStyle=modern
Compression=lzma2/max
SolidCompression=yes
CloseApplications=yes
RestartApplications=no

[Languages]
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"

[Tasks]
Name: "bureau"; Description: "Créer un raccourci sur le Bureau"; GroupDescription: "Raccourcis :"

[Files]
Source: "..\dist\ADRemedy\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\docs\guides\guide-utilisateur.pdf"; DestDir: "{app}\Documentation"; Flags: ignoreversion
Source: "..\scripts\Test-PrerequisAD.ps1"; DestDir: "{app}\Outils"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\ADRemedy\ADRemedy"; Filename: "{app}\ADRemedy.exe"; Comment: "Plan de remédiation Active Directory"
Name: "{autoprograms}\ADRemedy\Guide d'utilisation"; Filename: "{app}\Documentation\guide-utilisateur.pdf"
Name: "{autoprograms}\ADRemedy\Vérifier le poste d'administration"; Filename: "{sys}\WindowsPowerShell\v1.0\powershell.exe"; Parameters: "-NoProfile -NoExit -ExecutionPolicy Bypass -File ""{app}\Outils\Test-PrerequisAD.ps1"""; Comment: "Vérifie les outils RSAT, les droits et l'accès aux contrôleurs de domaine"
Name: "{autoprograms}\ADRemedy\Désinstaller ADRemedy"; Filename: "{uninstallexe}"
Name: "{autodesktop}\ADRemedy"; Filename: "{app}\ADRemedy.exe"; Tasks: bureau

[Run]
Filename: "{app}\ADRemedy.exe"; Description: "Lancer ADRemedy"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
; Données locales de l'application : profil de la fenêtre (WebView2) et journal technique.
Type: filesandordirs; Name: "{localappdata}\ADRemedy"

[Code]
const
  CleWebView2 = 'Microsoft\EdgeUpdate\Clients\{F3017226-FE2A-4295-8BDF-00C3A9A7E4C5}';

function VersionValide(Racine: Integer; Cle: String): Boolean;
var
  Version: String;
begin
  Result := RegQueryStringValue(Racine, Cle, 'pv', Version) and (Version <> '') and (Version <> '0.0.0.0');
end;

function WebView2Installe(): Boolean;
begin
  Result := VersionValide(HKLM, 'SOFTWARE\WOW6432Node\' + CleWebView2)
         or VersionValide(HKLM, 'SOFTWARE\' + CleWebView2)
         or VersionValide(HKCU, 'Software\' + CleWebView2);
end;

function InitializeSetup(): Boolean;
begin
  Result := True;
  if not WebView2Installe() then
    MsgBox('Le composant Microsoft Edge WebView2 n''a pas été détecté.' + #13#10#13#10 +
           'ADRemedy fonctionnera quand même et s''ouvrira dans votre navigateur. ' +
           'Pour l''ouvrir dans sa propre fenêtre, installez le composant gratuit « Evergreen Runtime » : ' +
           'https://developer.microsoft.com/microsoft-edge/webview2/', mbInformation, MB_OK);
end;
