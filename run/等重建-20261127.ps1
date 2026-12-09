# 等自动重建跑完，报一句话（2026-11-27 20:2x）
# 只用来看结果，不动任何东西：锁文件没了就看 自动重建.json 的「上次果」。
$ErrorActionPreference = "Stop"
$状态 = ".dsh-switchman\sandbox-v3\state\自动重建.json"
$锁 = ".dsh-switchman\sandbox-v3\state\.auto-rebuild.lock"
$上限 = (Get-Date).AddMinutes(20)
while ((Get-Date) -lt $上限) {
    if (-not (Test-Path $锁)) {
        $j = Get-Content $状态 -Encoding UTF8 -Raw | ConvertFrom-Json
        "重建收场：$($j.上次果)（码 $($j.上次码)，用时 $($j.用时秒)s）"
        "分步：$($j.上次步)"
        if ($j.上次果 -eq "成") { exit 0 } else { exit 1 }
    }
    Start-Sleep -Seconds 20
}
"等了 20 分钟锁还在，重建没跑完（或者卡住了）：" + (Get-Content $锁 -Encoding UTF8 -Raw)
exit 1
