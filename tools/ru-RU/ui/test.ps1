param(
    [Parameter(Mandatory=$true)][string]$Game,
    [string]$Dictionaries = (Split-Path -Parent $PSScriptRoot)
)
$ErrorActionPreference = 'Stop'
$managed = (Resolve-Path -LiteralPath (Join-Path $Game 'BattleTech_Data\Managed')).Path
$source = (Resolve-Path -LiteralPath $Dictionaries).Path
$compiler = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
if (-not (Test-Path -LiteralPath $compiler -PathType Leaf)) {
    $compiler = Join-Path $env:WINDIR 'Microsoft.NET\Framework\v4.0.30319\csc.exe'
}
$out = Join-Path $PSScriptRoot 'out'
[void][System.IO.Directory]::CreateDirectory($out)
$runner = Join-Path $out 'RussianUiTest.exe'
& $compiler /nologo /codepage:65001 /warnaserror+ /optimize+ /target:exe "/out:$runner" "/reference:$managed\Assembly-CSharp.dll" "$PSScriptRoot\RussianUi.cs" "$PSScriptRoot\OfflineTest.cs"
if ($LASTEXITCODE -ne 0) { throw 'Offline test did not compile.' }
& $runner $managed $source
if ($LASTEXITCODE -ne 0) { throw 'Offline test failed.' }
