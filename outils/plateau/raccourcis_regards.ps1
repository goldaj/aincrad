# Windows PowerShell 5.1. Raccourcis locaux de la copie de visite, hors du jeu public.
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$ProjetVisite,
    [Parameter(Mandatory = $true)][string]$Windows
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$racine = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..\..')).Path
$dossier = (Resolve-Path -LiteralPath $Windows).Path
$atelier = (Resolve-Path -LiteralPath $ProjetVisite).Path
foreach ($chemin in @($atelier, $dossier)) {
    if ($chemin -eq $racine -or $chemin.StartsWith("$racine\", [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Choisir une copie de visite et un export hors du projet.'
    }
}
$marque = Get-Content -LiteralPath (Join-Path $atelier 'atelier.txt') -Encoding UTF8 -Raw
if (-not $marque.Trim().EndsWith('atelier de visite du 001')) {
    throw 'La copie de visite du 001 est requise.'
}
$exe = Join-Path $dossier 'Aincrad.exe'
foreach ($fichier in @($exe, (Join-Path $dossier 'Aincrad.pck'))) {
    if (-not (Test-Path -LiteralPath $fichier -PathType Leaf)) { throw "Absent : $fichier" }
}
$points = Join-Path $dossier 'Points de vue'
$entree = Join-Path $dossier 'Visiter le 001.lnk'
if ((Test-Path -LiteralPath $points) -or (Test-Path -LiteralPath $entree)) {
    throw 'Raccourcis existants. Choisir un export neuf.'
}
$stations = Get-Content -LiteralPath (Join-Path $atelier 'jeu\monde\regards.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$commande = '-- --jouer --regards'
$liens = @([pscustomobject]@{Fichier=$entree; Options=$commande; Nom='Aincrad - Visiter le 001'})
$ordre = 0
foreach ($station in $stations) {
    $ordre += 1
    if ($station.id -cnotmatch '^[a-zA-Z0-9_]+$') { throw 'Identifiant de station incorrect.' }
    $titre = ($station.titre -replace '[\\/:*?"<>|\x00-\x1f]', ' ').Trim().TrimEnd('.')
    if (-not $titre) { throw 'Titre vide.' }
    $nom = '{0:D2} - {1}' -f $ordre, $titre
    $cible = Join-Path $points "$nom.lnk"
    if ($cible.Length -ge 260) { throw "Chemin trop long : $cible" }
    $liens += [pscustomobject]@{
        Fichier = $cible
        Options = "$commande --regard=$($station.id)"
        Nom = "$($station.quartier) - $titre"
    }
}
if ($ordre -eq 0) { throw 'Aucune station.' }
$service = New-Object -ComObject WScript.Shell
New-Item -ItemType Directory -Path $points | Out-Null
foreach ($lien in $liens) {
    $r = $service.CreateShortcut($lien.Fichier)
    $r.TargetPath = $exe
    $r.Arguments = $lien.Options
    $r.WorkingDirectory = $dossier
    $r.Description = $lien.Nom
    $r.IconLocation = "$exe,0"
    $r.Save()
    $verif = $service.CreateShortcut($lien.Fichier)
    if ($verif.TargetPath -ne $exe -or $verif.Arguments -cne $lien.Options -or $verif.WorkingDirectory -ne $dossier) {
        throw ("Raccourci incorrect : " + $lien.Fichier)
    }
}
Write-Output ("Aincrad - {0} raccourcis locaux, dont {1} vues." -f $liens.Count,$ordre)
