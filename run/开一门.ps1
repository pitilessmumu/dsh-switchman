# 开一扇门：在某一天的天目录里放一个快捷方式，点开落到另一天的某一段轴上。
# 门牌只写这一天的说法（如「11-03 的 A」），不写目标段的号，也不写「正文」。
# 用法：开一门.ps1 -天 2026-11-03 -名 "11-03 的 A" -目标天 2026-11-02 -段 M -小类 "11-03 凌晨"
param(
  [Parameter(Mandatory=$true)][string]$天,
  [Parameter(Mandatory=$true)][string]$名,
  [Parameter(Mandatory=$true)][string]$目标天,
  [Parameter(Mandatory=$true)][string]$段,
  [string]$小类 = ""
)
$ErrorActionPreference = 'Stop'
$w = 'C:\Users\user\Documents\deepseek-harness\default-workspace'
$pyw = 'C:\Users\user\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\pythonw.exe'
$脚本 = Join-Path $w '.dsh-switchman\run\看一段轴.py'
if (-not (Test-Path $pyw)) { throw "pythonw 不在：$pyw" }
if (-not (Test-Path $脚本)) { throw "看一段轴.py 不在：$脚本" }
$目录 = Join-Path $w "记忆\$天"
if (-not (Test-Path $目录)) { New-Item -ItemType Directory -Path $目录 | Out-Null; "建了天目录 $天" }
$lnk = Join-Path $目录 ("$名.lnk")
$shell = New-Object -ComObject WScript.Shell
$快捷 = $shell.CreateShortcut($lnk)
$快捷.TargetPath = $pyw
$参 = '"{0}" {1} {2}' -f $脚本, $目标天, $段
if ($小类 -ne "") { $参 = $参 + ' "' + $小类 + '"' }
$快捷.Arguments = $参
$快捷.WorkingDirectory = $w
if ($小类 -ne "") {
  $快捷.Description = "这一天的这一段，在 $目标天 那一天里"
} else {
  $快捷.Description = "这一天的内容在 $目标天 的 $段 那一段里"
}
$快捷.IconLocation = "$pyw,0"
$快捷.Save()
if (Test-Path $lnk) {
  "好了：$lnk"
  "  指向：$pyw"
  "  参数：$参"
} else {
  throw "没写出来：$lnk"
}
