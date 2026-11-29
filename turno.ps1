$ErrorActionPreference = 'Stop'
$scriptPath = Join-Path $PSScriptRoot 'turno.py'

if (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 $scriptPath @args
    exit $LASTEXITCODE
}

& python $scriptPath @args
exit $LASTEXITCODE
