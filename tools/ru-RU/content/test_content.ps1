param(
    [Parameter(Mandatory=$true)][string]$Game,
    [string]$Python = 'python'
)
$ErrorActionPreference = 'Stop'
& $Python -B (Join-Path $PSScriptRoot 'generate_content.py') --check --fixture
if ($LASTEXITCODE) { throw 'Generated content is out of date.' }
$managed = (Resolve-Path -LiteralPath (Join-Path $Game 'BattleTech_Data\Managed')).Path
$csc = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
if (!(Test-Path -LiteralPath $csc)) { $csc = Join-Path $env:WINDIR 'Microsoft.NET\Framework\v4.0.30319\csc.exe' }
$runner = Join-Path $PSScriptRoot 'out\ContentTests.exe'
& $csc /nologo /codepage:65001 /warnaserror+ /optimize+ "/out:$runner" "/r:$managed\Assembly-CSharp.dll" "$PSScriptRoot\RussianContent.cs" "$PSScriptRoot\ContentTests.cs"
if ($LASTEXITCODE) { throw 'Could not compile offline content tests.' }
& $runner $managed (Join-Path $PSScriptRoot 'out\content.tsv')
if ($LASTEXITCODE) { throw 'Content checks failed.' }
