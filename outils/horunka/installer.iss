; Aincrad · une confirmation en français et un lancement sur écran.
; Le constructeur n'inclut que les fichiers contrôlés de la version portable.
[Setup]
AppId=Aincrad.PremierPlateau
AppName=Aincrad
AppVersion={#VersionJeu}
AppVerName=Aincrad {#VersionJeu}
AppPublisher=Projet Aincrad
AppPublisherURL=https://github.com/goldaj/aincrad
AppUpdatesURL=https://github.com/goldaj/aincrad/releases/latest
DefaultDirName={localappdata}\Programs\Aincrad
DisableDirPage=yes
DisableProgramGroupPage=yes
DisableWelcomePage=yes
DisableReadyPage=no
DisableFinishedPage=yes
ShowLanguageDialog=no
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
WizardStyle=modern
UninstallDisplayIcon={app}\Aincrad.exe
UninstallDisplayName=Aincrad
OutputBaseFilename=Installer-Aincrad
VersionInfoCompany=Projet Aincrad
VersionInfoVersion={#VersionJeu}.0
VersionInfoDescription=Installation d'Aincrad pour Windows
Compression=zip/2
SolidCompression=no
CloseApplications=no
RestartApplications=no
CreateUninstallRegKey=not VerificationLocale

[Languages]
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"

[Messages]
ButtonInstall=&Installer et jouer
ReadyLabel1=Aincrad {#VersionJeu} sera installé dans votre session Windows. Vous pourrez le rouvrir depuis le menu Démarrer.
ReadyLabel2b=Choisissez « Installer et jouer » pour lancer la visite de la Cité du Départ.
ReadyLabel2a=Choisissez « Installer et jouer » pour lancer la visite de la Cité du Départ.

[Files]
#include ListeFichiers

[Icons]
Name: "{userprograms}\Aincrad"; Filename: "{app}\Aincrad.exe"; Parameters: "--xr-mode off"; WorkingDir: "{app}"; Check: not VerificationLocale
Name: "{userdesktop}\Aincrad"; Filename: "{app}\Aincrad.exe"; Parameters: "--xr-mode off"; WorkingDir: "{app}"; Check: AjouterRaccourci

[Run]
Filename: "{app}\Aincrad.exe"; Parameters: "--xr-mode off"; WorkingDir: "{app}"; Flags: nowait skipifsilent

[Code]
function VerificationLocale: Boolean;
begin
  Result := WizardSilent and (ExpandConstant('{param:Verification|0}') = '1');
end;

function AjouterRaccourci: Boolean;
begin
  Result := not VerificationLocale and
    not FileExists(ExpandConstant('{userdesktop}\Aincrad.lnk')) and
    not FileExists(ExpandConstant('{commondesktop}\Aincrad.lnk'));
end;
