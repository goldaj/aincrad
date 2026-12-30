#requires -Version 5.1
<#
.SYNOPSIS
  Liste les anciennes distributions Windows. Seul -Appliquer permet leur retrait.
.DESCRIPTION
  La version conservee doit etre la plus recente. Les deux ZIP et leurs sommes
  doivent etre intacts. Aucun autre fichier, lien ou dossier de travail ne peut
  faire partie du lot. Aucun nettoyage de clone, source, tag ou depot distant.
#>
[CmdletBinding(SupportsShouldProcess=$true)]
param(
    [Parameter(Mandatory=$true)]
    [ValidatePattern('^\d+\.\d+\.\d+$')]
    [string] $Version,
    [string] $Racine = 'D:\Codex\outputs\Aincrad',
    [switch] $Appliquer
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-AincradChemin([string] $Chemin) {
    $reel = (Resolve-Path -LiteralPath $Chemin).ProviderPath
    if ($reel -ine [IO.Path]::GetFullPath($Chemin) -or
        !$reel.StartsWith($base + '\', [StringComparison]::OrdinalIgnoreCase)) {
        throw "Chemin inattendu $Chemin"
    }
    $item = Get-Item -LiteralPath $reel -Force
    $parent = $item
    while ($null -ne $parent) {
        if ($parent.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw "Lien interdit $($parent.FullName)"
        }
        if ($parent.FullName -ieq $base) { return $item }
        $parent = if ($parent -is [IO.DirectoryInfo]) { $parent.Parent } else { $parent.Directory }
    }
    throw "Hors des exports $Chemin"
}

function Get-AincradContenu([string] $Dossier) {
    foreach ($item in Get-ChildItem -LiteralPath $Dossier -Force) {
        $element = Get-AincradChemin $item.FullName
        if ($element.PSIsContainer) { Get-AincradContenu $element.FullName }
        $element
    }
}

$base = (Resolve-Path -LiteralPath $Racine).ProviderPath.TrimEnd('\')
if ($base -notmatch '^D:\\Codex\\(outputs|tmp)\\(.+\\)?Aincrad$' -or
    $base -ine [IO.Path]::GetFullPath($Racine).TrimEnd('\')) { throw 'Dossier Aincrad attendu sous D:\Codex\outputs ou D:\Codex\tmp' }
$dir = Get-Item -LiteralPath $base -Force
while ($dir) {
    if ($dir.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw "Jonction $($dir.FullName)" }
    $dir = $dir.Parent
}

$actuel = (Get-AincradChemin (Join-Path $base $Version)).FullName
$anciens = @()
foreach ($v in Get-ChildItem -LiteralPath $base -Directory -Force) {
    if ($v.Name -notmatch '^\d+\.\d+\.\d+$' -or $v.Name -eq $Version) { continue }
    if ([version]$v.Name -ge [version]$Version) { throw "Version plus recente ou equivalente $($v.Name)" }
    $anciens += Get-AincradChemin $v.FullName
}

foreach ($nom in 'Aincrad\Aincrad.exe','Aincrad\Aincrad.pck','Aincrad.zip','Aincrad-Portable.zip') {
    $f = Get-AincradChemin (Join-Path $actuel $nom)
    if ($f.PSIsContainer -or $f.Length -eq 0) { throw "Distribution incomplete $nom" }
    if (!$nom.EndsWith('.zip')) { continue }
    $controle = Get-AincradChemin ($f.FullName + '.sha256')
    $somme = (Get-Content -LiteralPath $controle.FullName -Raw).Trim() -split '\s+', 2
    if ($somme.Count -ne 2 -or $somme[1].TrimStart('*') -cne $nom -or $somme[0] -notmatch '^[a-f0-9]{64}$') {
        throw "Somme illisible $nom"
    }
    if ($Appliquer -and $anciens.Count -gt 0 -and
        (Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash -ine $somme[0]) {
        throw "Empreinte invalide $nom"
    }
}

# Inventaire integral avant le premier retrait. Un ajout dans une ancienne
# distribution (capture personnelle, source, sauvegarde) suspend tout le lot.
$livrable = '^Aincrad(-Portable)?\.zip(\.sha256)?$|^Aincrad\\(Aincrad\.(exe|pck)|Lire-moi\.txt|Licences\\(Aincrad|Godot|CormorantGaramond-OFL|Manrope-OFL|PolyHaven)\.txt|Options\\(Leger|Mesure-(Equilibre|Max|Ultra)|Quest-1|Rift-CV1)\.cmd)$'
$lot = @()
foreach ($v in $anciens) {
    $fichiers = @(Get-AincradContenu $v.FullName)
    foreach ($p in $fichiers) {
        $nom = $p.FullName.Substring($v.FullName.Length+1)
        if (($p.PSIsContainer -and $nom -notin 'Aincrad','Aincrad\Licences','Aincrad\Options') -or
            (!$p.PSIsContainer -and $nom -notmatch $livrable)) {
            throw "Element a examiner $($p.FullName)"
        }
    }
    $lot += $fichiers
    $lot += $v
}
$taille = [long]0
foreach ($p in $lot) { if (!$p.PSIsContainer) { $taille += $p.Length } }
Write-Output ("Conserver {0} / anciennes versions [{1}] / {2:N2} Gio" -f $Version, (($anciens | ForEach-Object { $_.Name }) -join ', '), ($taille / 1GB))
if (!$Appliquer -or !$lot.Count) { return }
if (!$PSCmdlet.ShouldProcess($base, "Retirer les anciennes distributions verifiees")) { return }
foreach ($p in $lot) {
    $maintenant = Get-AincradChemin $p.FullName
    $versionLocale = $p.FullName.Substring($base.Length+1).Split('\')[0]
    if ($versionLocale -notmatch '^\d+\.\d+\.\d+$' -or [version]$versionLocale -ge [version]$Version -or
        $p.PSIsContainer -ne $maintenant.PSIsContainer) { throw "Cible inattendue $p" }
    if ($p.PSIsContainer) {
        if (Get-ChildItem -LiteralPath $p.FullName -Force | Select-Object -First 1) { throw "Dossier non vide $p" }
    } elseif ($p.Length -ne $maintenant.Length -or $p.LastWriteTimeUtc -ne $maintenant.LastWriteTimeUtc) {
        throw "Fichier change $p"
    }
    Remove-Item -LiteralPath $maintenant.FullName
}
