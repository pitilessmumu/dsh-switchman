# -*- coding: utf-8 -*-
# 2026-12-08 20:35 二夏：FlClash 配置修正（三处开关）+ 重启 + 自检，失败自动回滚
#   ① 模式 global → rule（国内直连，只有外网走节点；国内流量不再绕道，节点压力小）
#   ② log-level error → info（现在日志等于全关，出问题什么都看不见）
#   ③ external-controller 127.0.0.1:9090（开一条本机 API，之后能脚本化验节点、切节点）
# 只改这三处，其余一个字不动；动之前先备份 %APPDATA% 那份 prefs 到 E 盘。
$ErrorActionPreference = "Stop"
$prefs = Join-Path $env:APPDATA "com.follow\clash\shared_preferences.json"
$exe = "C:\Program Files\FlClash\FlClash.exe"
$bakDir = "E:\家里备份\backups"
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$bak = Join-Path $bakDir "FlClash-prefs-$stamp.json"

if (-not (Test-Path $prefs)) { Write-Output "找不到 prefs：$prefs"; exit 2 }
New-Item -ItemType Directory -Path $bakDir -Force | Out-Null
Copy-Item $prefs $bak -Force
Write-Output "备份：$bak"

# 1. 停：只关 GUI。核心 FlClashCore 是被服务拉起的（权限是 SYSTEM，停不掉），
#    GUI 一退它会跟着自己退——2026-12-08 20:28 实测过一次，这样停不需要管理员。
Get-Process FlClash -ErrorAction SilentlyContinue | Stop-Process -Force
for ($i = 0; $i -lt 15; $i++) {
  Start-Sleep -Seconds 1
  if (-not (Get-Process FlClash, FlClashCore -ErrorAction SilentlyContinue)) { break }
}
$still = Get-Process FlClash, FlClashCore -ErrorAction SilentlyContinue
if ($still) {
  Write-Output ("没停干净（还活着：" + (($still | ForEach-Object { $_.ProcessName }) -join '、') + "），不动配置，把 GUI 起回来")
  if (-not (Get-Process FlClash -ErrorAction SilentlyContinue)) { Start-Process -FilePath $exe -WorkingDirectory (Split-Path $exe) | Out-Null }
  exit 3
}

# 2. 改（只做字面替换，不重排 JSON）
$raw = [System.IO.File]::ReadAllText($prefs, [System.Text.Encoding]::UTF8)
$pairs = @(
  @('\"mode\":\"global\"', '\"mode\":\"rule\"'),
  @('\"log-level\":\"error\"', '\"log-level\":\"info\"'),
  @('\"external-controller\":\"\"', '\"external-controller\":\"127.0.0.1:9090\"')
)
$new = $raw
foreach ($p in $pairs) {
  if ($new.Contains($p[0])) {
    $new = $new.Replace($p[0], $p[1])
    Write-Output ("改：{0} → {1}" -f $p[0], $p[1])
  } else {
    Write-Output ("跳过（原文里没有）：{0}" -f $p[0])
  }
}
if ($new -eq $raw) { Write-Output "一处也没改成，放弃"; exit 4 }
$utf8 = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText($prefs, $new, $utf8)
Write-Output "prefs 已写回（无 BOM，$(($new.Length)) 字符）"

# 3. 起
Start-Process -FilePath $exe -WorkingDirectory (Split-Path $exe) | Out-Null
$ok = $false
for ($i = 0; $i -lt 20; $i++) {
  Start-Sleep -Seconds 1
  $listen = Get-NetTCPConnection -State Listen -LocalPort 7890 -ErrorAction SilentlyContinue
  $api = $null
  try { $api = Invoke-RestMethod -Uri "http://127.0.0.1:9090/version" -TimeoutSec 2 } catch { $api = $null }
  if ($listen -and $api) { $ok = $true; break }
}
if (-not $ok) {
  Write-Output "起了但没验过（7890 或 9090 没应答）——回滚 prefs 并再起一次"
  Copy-Item $bak $prefs -Force
  Get-Process FlClash, FlClashCore -ErrorAction SilentlyContinue | Stop-Process -Force
  Start-Sleep -Seconds 2
  Start-Process -FilePath $exe -WorkingDirectory (Split-Path $exe) | Out-Null
  Start-Sleep -Seconds 10
  exit 5
}
$v = $api.version
if (-not $v) { $v = $api.Version }
Write-Output ("起来了：7890 在听，API 9090 应答 version={0}" -f $v)
exit 0
