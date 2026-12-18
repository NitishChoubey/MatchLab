$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if (!(Test-Path $python)) {
    python -m venv .venv
    if ($LASTEXITCODE) { throw 'Virtual environment setup failed' }
    & $python -m pip install -r requirements-dev.txt
    if ($LASTEXITCODE) { throw 'Installation failed. Retry pip install -r requirements-dev.txt in .venv' }
}
& $python -c "from matchlab.encoder import encoder; encoder()"
if ($LASTEXITCODE) {
    $env:MATCHLAB_DOWNLOAD='1'
    & $python -c "from matchlab.encoder import encoder; encoder()"
    if ($LASTEXITCODE) { throw 'Unable to load MiniLM. Check network and dependencies.' }
    $env:MATCHLAB_DOWNLOAD='0'
}
& $python -m uvicorn app:app --port 8000 --host 127.0.0.1
