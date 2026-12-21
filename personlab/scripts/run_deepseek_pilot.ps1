$ErrorActionPreference = "Stop"

# Run from the repository root. This pilot makes exactly 10 API requests:
# G2 + G3, task E10 (5 turns per condition). No retries are enabled.
$required = @(
    "personlab/scripts/run_experiment.py",
    "personlab/configs/conditions.json",
    "personlab/configs/persona.json",
    "personlab/data/tasks.json"
)
foreach ($path in $required) {
    if (-not (Test-Path $path)) {
        throw "Missing $path. Run this script from the repository root."
    }
}

Write-Host "DeepSeek low-cost pilot: G2 vs G3, task E10, exactly 10 planned requests."
Write-Host "Model: deepseek-flash; thinking disabled; temperature 0.2; max output 384 tokens/request; retries 0."
$confirm = Read-Host 'To authorize these paid API requests, type YES'
if ($confirm -cne "YES") {
    Write-Host "Cancelled. No API request was sent."
    exit 0
}

$secureKey = Read-Host "Enter your DeepSeek API key (input hidden)" -AsSecureString
$bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureKey)
$exitCode = 1
try {
    $env:PERSONALAB_BASE_URL = "https://api.deepseek.com"
    $env:PERSONALAB_API_KEY = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr)
    $stamp = Get-Date -Format "yyyyMMdd_HHmmss"
    $out = "runs/pilot_deepseek_E10_$stamp"

    & python personlab/scripts/run_experiment.py `
        --conditions personlab/configs/conditions.json `
        --tasks personlab/data/tasks.json `
        --persona personlab/configs/persona.json `
        --out $out `
        --mode live `
        --confirm-live `
        --max-calls 10 `
        --condition-ids G2,G3 `
        --task-ids E10 `
        --model deepseek-flash `
        --temperature 0.2 `
        --max-output-tokens 384 `
        --max-retries 0

    $exitCode = $LASTEXITCODE
    Write-Host "Output directory: $out"
}
finally {
    Remove-Item Env:PERSONALAB_API_KEY -ErrorAction SilentlyContinue
    Remove-Item Env:PERSONALAB_BASE_URL -ErrorAction SilentlyContinue
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
}
exit $exitCode
