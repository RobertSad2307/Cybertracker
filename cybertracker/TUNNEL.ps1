# CyberTracker — удалённый доступ. Рекомендую Tailscale (см. REMOTE.md).
# Если хочешь Cloudflare named-туннель с доменом:
#   1) cloudflared tunnel login
#   2) cloudflared tunnel create cybertracker
#   3) cloudflared tunnel route dns cybertracker трекер.твойдомен.ru
#   4) cloudflared tunnel run --url http://localhost:8010 cybertracker
$cf = (Get-Command cloudflared -ErrorAction SilentlyContinue).Source
if (-not $cf) {
  foreach ($p in @("C:\Program Files (x86)\cloudflared\cloudflared.exe",
                   "C:\Program Files\cloudflared\cloudflared.exe",
                   "$env:LOCALAPPDATA\cloudflared\cloudflared.exe")) {
    if (Test-Path $p) { $cf = $p; break }
  }
}
if (-not $cf) { Write-Host "cloudflared не найден. Установи: winget install Cloudflare.cloudflared" -ForegroundColor Red; exit 1 }
Write-Host "Запускаю named-туннель 'cybertracker' на http://localhost:8010 ..." -ForegroundColor Green
Write-Host "Если ещё не настроен вход — выполни cloudflared tunnel login (см. REMOTE.md)." -ForegroundColor Yellow
& $cf tunnel --no-autoupdate run --url http://localhost:8010 cybertracker
