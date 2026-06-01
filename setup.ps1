# Instalação Automática — IA para Devs (Módulo 2)
# CESAR School 2026.1 | Stack: Python 3.12+, pytest, mutmut, Ruff, Ollama, gemma3:1b
# Execute como: powershell -ExecutionPolicy Bypass -File setup.ps1

$ErrorActionPreference = "Stop"

function Test-Command {
    param([string]$cmd)
    return [bool](Get-Command $cmd -ErrorAction SilentlyContinue)
}

function Write-Step {
    param([string]$msg)
    Write-Host "`n[$(Get-Date -Format 'HH:mm:ss')] >>> $msg" -ForegroundColor Cyan
}

function Write-Ok {
    param([string]$msg)
    Write-Host "[OK] $msg" -ForegroundColor Green
}

function Write-Warn {
    param([string]$msg)
    Write-Host "[AVISO] $msg" -ForegroundColor Yellow
}

# =============================================================================
Write-Step "Verificando Python 3.12+"
# =============================================================================
if (-not (Test-Command "python")) {
    Write-Warn "Python não encontrado. Baixando e instalando Python 3.12..."
    $pyUrl = "https://www.python.org/ftp/python/3.12.5/python-3.12.5-amd64.exe"
    $pyInstaller = "$env:TEMP\python-3.12.5-amd64.exe"
    Invoke-WebRequest -Uri $pyUrl -OutFile $pyInstaller -UseBasicParsing
    Start-Process -Wait -FilePath $pyInstaller -ArgumentList "/quiet", "InstallAllUsers=0", "PrependPath=1", "Include_pip=1"
    Remove-Item $pyInstaller
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "User") + ";" + [Environment]::GetEnvironmentVariable("Path", "Machine")
}

$pyVersion = python --version 2>&1
if ($pyVersion -notmatch "3\.1[2-9]|3\.[2-9][0-9]") {
    Write-Error "Python 3.12+ é obrigatório. Versão encontrada: $pyVersion"
}
Write-Ok "Python detectado: $pyVersion"

# =============================================================================
Write-Step "Criando ambiente virtual (.venv)"
# =============================================================================
$venvPath = Join-Path $PSScriptRoot ".venv"
if (-not (Test-Path $venvPath)) {
    python -m venv $venvPath
    Write-Ok "Ambiente virtual criado em $venvPath"
} else {
    Write-Ok "Ambiente virtual já existe"
}

# Ativa o venv para esta sessão
$activateScript = Join-Path $venvPath "Scripts\Activate.ps1"
if (Test-Path $activateScript) {
    . $activateScript
    Write-Ok "Ambiente virtual ativado"
} else {
    Write-Error "Não foi possível ativar o ambiente virtual"
}

# =============================================================================
Write-Step "Instalando dependências Python"
# =============================================================================
python -m pip install --upgrade pip
pip install pytest pytest-cov mutmut ruff radon
Write-Ok "pytest, pytest-cov, mutmut, ruff e radon instalados"

# =============================================================================
Write-Step "Verificando Git"
# =============================================================================
if (-not (Test-Command "git")) {
    Write-Warn "Git não encontrado. Por favor, instale o Git para Windows em https://git-scm.com/download/win"
    Write-Warn "O curso funciona sem Git, mas o projeto prático exige controle de versão."
} else {
    $gitVersion = git --version
    Write-Ok "Git detectado: $gitVersion"
}

# =============================================================================
Write-Step "Verificando / Instalando Ollama"
# =============================================================================
if (-not (Test-Command "ollama")) {
    Write-Warn "Ollama não encontrado. Baixando instalador..."
    $ollamaUrl = "https://ollama.com/download/OllamaSetup.exe"
    $ollamaInstaller = "$env:TEMP\OllamaSetup.exe"
    Invoke-WebRequest -Uri $ollamaUrl -OutFile $ollamaInstaller -UseBasicParsing
    Write-Host "Executando instalador do Ollama... (clique em 'Next' nas telas de instalação)"
    Start-Process -Wait -FilePath $ollamaInstaller
    Remove-Item $ollamaInstaller
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "User") + ";" + [Environment]::GetEnvironmentVariable("Path", "Machine")

    if (-not (Test-Command "ollama")) {
        Write-Error "Ollama ainda não está no PATH. Feche e reabra o terminal, ou reinicie o computador."
    }
}
Write-Ok "Ollama detectado"

# =============================================================================
Write-Step "Baixando modelo gemma3:1b (~800 MB)"
# =============================================================================
Write-Host "Isso pode levar alguns minutos dependendo da conexão..." -ForegroundColor DarkGray
ollama pull gemma3:1b
Write-Ok "Modelo gemma3:1b pronto"

# =============================================================================
Write-Step "Testando inferência local"
# =============================================================================
$testResponse = ollama run gemma3:1b "Responda apenas com a palavra 'funcionando'" 2>$null
if ($testResponse -match "funcionando") {
    Write-Ok "Inferência local testada com sucesso"
} else {
    Write-Warn "Teste de inferência retornou resultado inesperado. O serviço Ollama pode estar iniciando..."
}

# =============================================================================
Write-Step "Resumo da instalação"
# =============================================================================
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  SETUP CONCLUÍDO" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Ambiente:     $venvPath"
Write-Host "Python:       $(python --version)"
Write-Host "pytest:       $(pytest --version)"
Write-Host "Ruff:         $(ruff --version)"
Write-Host "mutmut:       $(mutmut --version)"
Write-Host "radon:        $(radon --version)"
Write-Host "Ollama:       $(ollama --version)"
Write-Host "Modelo:       gemma3:1b"
Write-Host ""
Write-Host "Para ativar o ambiente em novos terminais:"
Write-Host "   .venv\Scripts\Activate.ps1" -ForegroundColor Cyan
Write-Host ""
Write-Host "Para chamar a IA local:"
Write-Host "   ollama run gemma3:1b 'seu prompt aqui'" -ForegroundColor Cyan
Write-Host "   python ia_helper.py 'seu prompt aqui'" -ForegroundColor Cyan
Write-Host ""
