# 숏폼 공장 사전 점검 (Windows PowerShell)
# 사용: powershell -ExecutionPolicy Bypass -File data\shorts_factory\scripts\check_env.ps1
# 실패해도 exit 0 — 무엇이 없는지만 알려준다.

$ErrorActionPreference = 'SilentlyContinue'

function Ok   ($name, $detail) { Write-Host ("  OK    {0,-14} {1}" -f $name, $detail) -ForegroundColor Green }
function Miss ($name, $detail) { Write-Host ("  MISS  {0,-14} {1}" -f $name, $detail) -ForegroundColor Red }
function Warn ($name, $detail) { Write-Host ("  WARN  {0,-14} {1}" -f $name, $detail) -ForegroundColor Yellow }
function Ver  ($exe, [string[]]$argList = @('--version')) {
    if (-not (Get-Command $exe -ErrorAction SilentlyContinue)) { return $null }
    try { return (& $exe @argList 2>&1 | Select-Object -First 1) } catch { return 'present' }
}

Write-Host "== 숏폼 공장 환경 점검 (Windows) =="
Write-Host ("  host: {0}  |  {1}" -f $env:COMPUTERNAME, (Get-Date -Format 'yyyy-MM-dd HH:mm'))
Write-Host ""

Write-Host "[필수]"
$g = Ver 'git'
if ($g) { Ok 'git' $g } else { Miss 'git' 'https://git-scm.com/download/win' }

if (Get-Command docker -ErrorAction SilentlyContinue) {
    Ok 'docker' (Ver 'docker' '--version')
    & docker info *> $null
    if ($LASTEXITCODE -eq 0) { Ok 'docker daemon' 'running' } else { Warn 'docker daemon' 'Docker Desktop 실행 필요 (WSL2 백엔드)' }
    & docker compose version *> $null
    if ($LASTEXITCODE -eq 0) { Ok 'compose' (Ver 'docker' @('compose','version','--short')) } else { Miss 'compose' 'docker compose 플러그인 없음' }
} else {
    Miss 'docker' 'https://www.docker.com/products/docker-desktop/ (WSL2 백엔드)'
}

$o = Ver 'openssl'
if ($o) { Ok 'openssl' $o } else { Warn 'openssl' 'Git Bash에서 실행하면 포함되어 있음 (PowerShell에서는 없을 수 있음)' }

Write-Host ""
Write-Host "[수집 확장 — MediaCrawler]"
$u = Ver 'uv'
if ($u) { Ok 'uv' $u } else { Miss 'uv' 'powershell -c "irm https://astral.sh/uv/install.ps1 | iex"' }

$n = Ver 'node'
if ($n) {
    $major = 0
    if ($n -match 'v(\d+)') { $major = [int]$Matches[1] }
    if ($major -ge 16) { Ok 'node' $n } else { Warn 'node' "$n (16 이상 필요)" }
} else { Miss 'node' 'https://nodejs.org' }

$f = Ver 'ffmpeg' @('-version')
if ($f) { Ok 'ffmpeg' $f } else { Warn 'ffmpeg' '선택: winget install Gyan.FFmpeg' }

$chromePaths = @(
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
    "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
    "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
)
$chrome = $chromePaths | Where-Object { Test-Path $_ } | Select-Object -First 1
if ($chrome) {
    $cv = (Get-Item $chrome).VersionInfo.ProductVersion
    $cmaj = 0
    if ($cv -match '^(\d+)') { $cmaj = [int]$Matches[1] }
    if ($cmaj -ge 144) { Ok 'Chrome' "$cv (CDP 모드 사용 가능)" } else { Warn 'Chrome' "$cv — 144 이상 필요(CDP 모드)" }
} else { Warn 'Chrome' '미설치 — MediaCrawler CDP 모드 사용 불가' }

Write-Host ""
Write-Host "[재가공 — OpenCreator]"
$oc = @("$env:LOCALAPPDATA\Programs\OpenCreator", "$env:ProgramFiles\OpenCreator") | Where-Object { Test-Path $_ } | Select-Object -First 1
if ($oc) { Ok 'OpenCreator' "설치됨 ($oc)" } else { Warn 'OpenCreator' 'releases/latest → Windows x64 설치 파일' }
$c = Ver 'codex'
if ($c) { Ok 'codex' $c } else { Warn 'codex' 'Desktop에 번들 포함 — 소스 빌드 시에만 필요' }

Write-Host ""
Write-Host "[자원]"
$cs = Get-CimInstance Win32_ComputerSystem
if ($cs) {
    $ramGB = [math]::Round($cs.TotalPhysicalMemory / 1GB)
    $cores = (Get-CimInstance Win32_Processor | Measure-Object -Property NumberOfLogicalProcessors -Sum).Sum
    if ($ramGB -lt 8) { Warn 'RAM' "$ramGB GB / ${cores} threads — DTK 브라우저 프로필(8 GB) 불가, 코어만" }
    else { Ok 'RAM' "$ramGB GB / ${cores} threads (DTK 브라우저 프로필 포함 8 GB 권장)" }
}
$d = Get-PSDrive -Name ((Get-Location).Drive.Name)
if ($d) {
    $free = [math]::Round($d.Free / 1GB, 1)
    if ($free -lt 15) { Warn 'disk' "$free GB 여유 — DTK 이미지+볼륨 15 GB 권장" } else { Ok 'disk' "$free GB 여유" }
}
if (Get-Command wsl -ErrorAction SilentlyContinue) { Ok 'WSL' 'wsl 존재 (Docker Desktop → Settings → Resources → WSL integration 확인)' } else { Warn 'WSL' 'Docker Desktop → Settings → Resources → WSL integration' }

Write-Host ""
Write-Host "점검이 끝났습니다. MISS/WARN 은 data\shorts_factory\setup-windows.md 해당 절을 보세요."
exit 0
