# Cold Fold · HYDROGENESIS bootstrap (Windows). Runs bootstrap.py.
$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command py -ErrorAction SilentlyContinue }
if (-not $py) { Write-Error "Python 3 not found. Install it from python.org, then rerun."; exit 1 }
& $py.Source "$PSScriptRoot\bootstrap.py" @args
exit $LASTEXITCODE
