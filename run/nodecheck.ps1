$js = Join-Path $env:USERPROFILE '.dsh\profiles\desktop\node_modules\dsh-switchman\host\context-watch.js'
$node = (Get-Command node -ErrorAction SilentlyContinue).Source
if (-not $node) {
    $cand = @()
    foreach ($base in @('D:\新建文件夹', 'C:\Program Files\nodejs', "$env:LOCALAPPDATA\Programs")) {
        if (Test-Path $base) {
            $cand += Get-ChildItem -Path $base -Recurse -Filter 'node.exe' -ErrorAction SilentlyContinue | Select-Object -First 4 -ExpandProperty FullName
        }
    }
    $node = ($cand | Select-Object -Unique | Select-Object -First 1)
}
if (-not $node) { 'NO NODE'; exit 9 }
"node=$node"
& $node --check $js
"nodecheck=$LASTEXITCODE"
