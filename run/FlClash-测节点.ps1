# -*- coding: utf-8 -*-
# 2026-12-08 20:33 二夏：挨个切节点，量出口国家 / 延迟 / Google 那一层认不认
#   切的是「一元机场.PLUS」这个 Selector（MATCH 走它），测完还原成原来那个。
$ErrorActionPreference = "Stop"
$api = "http://127.0.0.1:9090"
$proxy = "http://127.0.0.1:7890"
$cfgPath = Join-Path $env:APPDATA "com.follow\clash\config.yaml"
$cfg = Get-Content $cfgPath -Raw -Encoding UTF8
$secret = ([regex]::Match($cfg, '(?m)^secret:\s*"?([^"\r\n]*)"?')).Groups[1].Value
if (-not $secret) { Write-Output "没读到 secret，停"; exit 2 }
$h = @{ Authorization = "Bearer $secret" }

function Get-Json($url) {
  $w = Invoke-WebRequest $url -Headers $h -UseBasicParsing -TimeoutSec 8
  return [System.Text.Encoding]::UTF8.GetString($w.RawContentStream.ToArray()) | ConvertFrom-Json
}
function Set-Node($group, $node) {
  $body = (@{ name = $node } | ConvertTo-Json -Compress)
  $bytes = [System.Text.Encoding]::UTF8.GetBytes($body)
  Invoke-RestMethod -Method Put "$api/proxies/$([uri]::EscapeDataString($group))" -Headers $h -Body $bytes -ContentType "application/json" -TimeoutSec 8 | Out-Null
}

$p = Get-Json "$api/proxies"
$all = @($p.proxies.PSObject.Properties)
$group = ($all | Where-Object { $_.Value.type -eq "Selector" -and $_.Name -match "PLUS" } | Select-Object -First 1).Name
if (-not $group) { Write-Output "找不到 PLUS 这个组，停"; exit 3 }
$orig = ($all | Where-Object { $_.Name -eq $group }).Value.now
Write-Output ("组「{0}」原来选的是：{1}" -f $group, $orig)

$names = $all | ForEach-Object { $_.Name }
$want = @("美国洛杉矶RN", "美国圣何塞HG", "美国纽约RN", "日本Y", "韩国Y", "新加坡HOST", "新加坡HD", "美国弗吉尼亚川DZ")
$cands = @()
foreach ($w in $want) {
  $hit = $names | Where-Object { $_ -like "*$w*" } | Select-Object -First 1
  if ($hit) { $cands += $hit } else { Write-Output ("没有叫「{0}」的节点" -f $w) }
}
Write-Output ("要测 {0} 条：{1}" -f $cands.Count, ($cands -join " / "))
Write-Output ""

$rows = @()
foreach ($n in $cands) {
  try { Set-Node $group $n } catch { $rows += ("{0} | 切不过去：{1}" -f $n, $_.Exception.Message.Split("`n")[0]); continue }
  Start-Sleep -Milliseconds 1500
  $sw = [Diagnostics.Stopwatch]::StartNew()
  $line = ""
  try {
    $t = Invoke-WebRequest "https://www.cloudflare.com/cdn-cgi/trace" -Proxy $proxy -TimeoutSec 12 -UseBasicParsing
    $ip = ([regex]::Match($t.Content, 'ip=([0-9\.]+)')).Groups[1].Value
    $loc = ([regex]::Match($t.Content, 'loc=([A-Z]{2})')).Groups[1].Value
    $line = "{0} | {1} | {2} ms" -f $ip, $loc, $sw.ElapsedMilliseconds
  } catch {
    $line = "trace 失败 | {0} ms" -f $sw.ElapsedMilliseconds
  }
  $cc = ""
  try {
    Invoke-WebRequest "https://cloudcode-pa.googleapis.com/v1internal:generateContent" -Method POST -Body "{}" -ContentType "application/json" -Proxy $proxy -TimeoutSec 15 -UseBasicParsing -ErrorAction Stop | Out-Null
    $cc = "200"
  } catch {
    $resp = $_.Exception.Response
    if ($resp) {
      $code = [int]$resp.StatusCode
      $sr = New-Object System.IO.StreamReader($resp.GetResponseStream())
      $b = $sr.ReadToEnd()
      if ($b -match "location is not supported") { $cc = "$code 地区不支持" } else { $cc = "$code" }
    } else { $cc = "连不上" }
  }
  $rows += ("{0} | {1} | Google 那层：{2}" -f $n, $line, $cc)
  Write-Output $rows[-1]
}

Write-Output ""
try { Set-Node $group $orig; Write-Output ("还原成：{0}" -f $orig) } catch { Write-Output ("还原失败，手动在小窗里选回「{0}」" -f $orig) }
