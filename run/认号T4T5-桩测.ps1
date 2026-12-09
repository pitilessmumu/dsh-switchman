param([string]$Tag = '前')
# 认号改造 T4/T5 桩测跑一遍（改前/改后各一次）。只跑、不改任何生产文件。
$root = 'C:\Users\user\Documents\deepseek-harness\default-workspace'
Set-Location $root
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$env:PYTHONPATH = "$root\.dsh-switchman\v3;$root\.dsh-switchman\v3\run"
$py = "$root\.dsh-switchman\voice\.venv\Scripts\python.exe"
$out = "$root\.dsh-switchman\work\认号改造单-1119\桩测-$Tag.txt"
if (Test-Path $out) { Remove-Item -LiteralPath $out -Force }

$tests = [ordered]@{
    '测试_段表'   = '.dsh-switchman\v3\run\共用\册\测试_段表.py'
    '测认段'      = '.dsh-switchman\work\认段号-1111\测认段.py'
    '写轴测试'    = '.dsh-switchman\v3\run\模块\写轴\测试.py'
    '切页测试'    = '.dsh-switchman\v3\run\模块\切页\测试.py'
    '钟索引测试'  = '.dsh-switchman\v3\run\模块\写轴\钟索引测试.py'
    '钟段测试'    = '.dsh-switchman\v3\run\模块\写轴\钟段测试.py'
}

foreach ($k in $tests.Keys) {
    $o = & $py -B $tests[$k] 2>&1 | Out-String
    $code = $LASTEXITCODE
    ("=== {0} exit={1} ===" -f $k, $code) | Out-File -FilePath $out -Append -Encoding utf8
    $o | Out-File -FilePath $out -Append -Encoding utf8
    $tail = ($o -split "`r?`n" | Where-Object { $_.Trim() -ne '' } | Select-Object -Last 2) -join ' | '
    ("{0} exit={1} :: {2}" -f $k, $code, $tail)
}
"--- 落盘: $out"
