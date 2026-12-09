$ErrorActionPreference = 'Stop'
$bak = 'E:\家里备份\backups\咀嚼-20261113-0336'
$new = Join-Path $bak '改后'
$v3 = 'C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run'
$py = 'C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\voice\.venv\Scripts\python.exe'
$env:PYTHONIOENCODING = 'utf-8'

New-Item -ItemType Directory -Path $new -Force | Out-Null
Copy-Item "$v3\main\main.py" "$new\main.py" -Force
Copy-Item "$v3\共用\__init__.py" "$new\共用-__init__.py" -Force
Copy-Item "$v3\共用\册\时间片.py" "$new\时间片.py" -Force
Copy-Item "$v3\共用\册\定位.py" "$new\定位.py" -Force
Copy-Item "$v3\共用\册\找相关.py" "$new\找相关.py" -Force

$code = 1
try {
    Copy-Item "$bak\main.py" "$v3\main\main.py" -Force
    Copy-Item "$bak\共用-__init__.py" "$v3\共用\__init__.py" -Force
    Copy-Item "$bak\时间片.py" "$v3\共用\册\时间片.py" -Force
    Copy-Item "$bak\定位.py" "$v3\共用\册\定位.py" -Force
    Copy-Item "$bak\找相关.py" "$v3\共用\册\找相关.py" -Force
    & $py "$PSScriptRoot\咀嚼-对账.py" --存 "$PSScriptRoot\咀嚼-基线.json"
    $code = $LASTEXITCODE
} finally {
    Copy-Item "$new\main.py" "$v3\main\main.py" -Force
    Copy-Item "$new\共用-__init__.py" "$v3\共用\__init__.py" -Force
    Copy-Item "$new\时间片.py" "$v3\共用\册\时间片.py" -Force
    Copy-Item "$new\定位.py" "$v3\共用\册\定位.py" -Force
    Copy-Item "$new\找相关.py" "$v3\共用\册\找相关.py" -Force
}
exit $code
