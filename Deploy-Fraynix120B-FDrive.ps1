# Deploy-Fraynix120B-FDrive.ps1
# Architect: Vaughn D. Scott (EYEOVERTHINK® / ephless llc)
# Purpose: Binds gpt-oss-120b on F:\ drive, initializes Auto-Git + 2-Bit DNA + WASM Portal

$ErrorActionPreference = "Continue"
$Root = if (Test-Path "F:\") { "F:\FRAYNIX-DREAMER-120B" } else { "$PWD\FRAYNIX-DREAMER-120B" }
New-Item -ItemType Directory -Force -Path "$Root\wasm", "$Root\src", "$Root\fossilArchive" | Out-Null
Set-Location $Root

Write-Host "=== [1/5] SCANNING F:\ DRIVE FOR GPT-OSS-120B WEIGHTS ===" -ForegroundColor Cyan
$ModelFileFound = Get-ChildItem -Path "F:\" -Recurse -ErrorAction SilentlyContinue |
    Where-Object { $_.Name -match "gpt-oss.*120b" -and ($_.Extension -in ".gguf", ".bin", ".safetensors") } |
    Select-Object -First 1

$FromDirective = "FROM gpt-oss:120b"
if ($ModelFileFound) {
    Write-Host "Found raw 120B weights on F:\ -> $($ModelFileFound.FullName)" -ForegroundColor Green
    $FromDirective = "FROM $($ModelFileFound.FullName)"
} else {
    # Check if Ollama models directory is on F:\
    if (Test-Path "F:\ollama\models") {
        $env:OLLAMA_MODELS = "F:\ollama\models"
        Write-Host "Bound OLLAMA_MODELS to F:\ollama\models" -ForegroundColor Green
    }
}

Write-Host "=== [2/5] BUILDING FRAYNIX-DREAMER-ULTIMATE:120B IN OLLAMA ===" -ForegroundColor Cyan
if (Test-Path ".\FRAYNIX-DREAMER-120B.Modelfile") {
    (Get-Content ".\FRAYNIX-DREAMER-120B.Modelfile") -replace "^FROM .*", $FromDirective |
        Set-Content ".\FRAYNIX-DREAMER-120B.Modelfile" -Encoding UTF8
    ollama create fraynix-dreamer-ultimate:120b -f .\FRAYNIX-DREAMER-120B.Modelfile
}

Write-Host "=== [3/5] INITIALIZING GIT AUTO-SAVE REPOSITORY (eyeoverthink) ===" -ForegroundColor Cyan
if (-not (Test-Path "$Root\.git")) {
    git init
    git branch -M main
    git config user.name "Vaughn D. Scott"
}
git add -A
git commit -m "[FRAYNIX-120B GENESIS] Bound gpt-oss-120b on F: drive + Auto-Git + 2-Bit DNA + WASM Portal"
git push -u origin main 2>$null

Write-Host "=== [4/5] COMPILING & STARTING SELF-HEALING JAVA DNA/GIT DAEMON ===" -ForegroundColor Cyan
if (Test-Path ".\src\FraymusDreamer120BDaemon.java") {
    javac .\src\FraymusDreamer120BDaemon.java
    Start-Process java -ArgumentList "-cp .\src FraymusDreamer120BDaemon `"$Root`"" -WindowStyle Minimized
}

Write-Host "=== [5/5] LAUNCHING OUROBOROS WASM CONTAINER & 120B PORTAL ===" -ForegroundColor Cyan
if (Test-Path ".\Fraymus_Ouroboros_120B_Portal.html") {
    Start-Process ".\Fraymus_Ouroboros_120B_Portal.html"
}
Write-Host "✅ FRAYNIX-DREAMER ULTIMATE 120B ONLINE FOR VAUGHN D. SCOTT." -ForegroundColor Green