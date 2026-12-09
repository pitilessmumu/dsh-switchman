# 贴给 ChatGPT 桌面版：激活窗口、截图、点一下、贴文本、贴文件、回车。
# 分两步用，先看不做：
#   pwsh -File .dsh-switchman\run\贴给ChatGPT.ps1 -动作 图
#   pwsh -File .dsh-switchman\run\贴给ChatGPT.ps1 -动作 贴 -X 800 -Y 700 -文 "开场话" -文件 "C:\...\补件.md" [-发送]
param(
    [ValidateSet('图', '贴')][string]$动作 = '图',
    [int]$X = 0,
    [int]$Y = 0,
    [string]$文 = '',
    [string]$文件 = '',
    [switch]$发送,
    [int]$进程 = 451568
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName UIAutomationClient

$u = @'
using System;
using System.Runtime.InteropServices;
public class W32 {
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
  [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint x, uint y, uint d, IntPtr e);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern int GetWindowTextLength(IntPtr h);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr h, System.Text.StringBuilder s, int n);
  public struct RECT { public int Left, Top, Right, Bottom; }
  public const uint LEFTDOWN = 0x0002, LEFTUP = 0x0004;
}
'@
Add-Type -TypeDefinition $u

[void][W32]::SetProcessDPIAware()
$p = Get-Process -Id $进程
$h = $p.MainWindowHandle
if ($h -eq [IntPtr]::Zero) { throw '这个进程没有主窗口' }

if ($动作 -eq '图') {
    if ([W32]::IsIconic($h)) { [void][W32]::ShowWindow($h, 9) }   # SW_RESTORE
    [void][W32]::SetForegroundWindow($h)
    Start-Sleep -Milliseconds 700
    $r = New-Object W32+RECT
    [void][W32]::GetWindowRect($h, [ref]$r)
    $前 = [W32]::GetForegroundWindow()
    $名 = New-Object System.Text.StringBuilder 512
    [void][W32]::GetWindowText($前, $名, 512)
    "窗口标题=$($p.MainWindowTitle)"
    "矩形=左$($r.Left) 上$($r.Top) 右$($r.Right) 下$($r.Bottom)  宽$($r.Right-$r.Left) 高$($r.Bottom-$r.Top)"
    "前台=$($名.ToString())"
    $v = [System.Windows.Forms.SystemInformation]::VirtualScreen
    $bmp = New-Object System.Drawing.Bitmap($v.Width, $v.Height)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.CopyFromScreen($v.X, $v.Y, 0, 0, $bmp.Size)
    $g.Dispose()
    $路 = Join-Path $PSScriptRoot '..\tmp\chatgpt-窗.png'
    $路 = [System.IO.Path]::GetFullPath($路)
    New-Item -ItemType Directory -Force -Path (Split-Path $路) | Out-Null
    $bmp.Save($路, [System.Drawing.Imaging.ImageFormat]::Png)
    $bmp.Dispose()
    "截图=$路"
    return
}

# ---- 贴 ----
if ([W32]::IsIconic($h)) { [void][W32]::ShowWindow($h, 9) }
[void][W32]::SetForegroundWindow($h)
Start-Sleep -Milliseconds 600
# 点一下输入框
[void][W32]::SetCursorPos($X, $Y)
Start-Sleep -Milliseconds 150
[W32]::mouse_event([W32]::LEFTDOWN, 0, 0, 0, [IntPtr]::Zero)
[W32]::mouse_event([W32]::LEFTUP, 0, 0, 0, [IntPtr]::Zero)
Start-Sleep -Milliseconds 350
$前 = [W32]::GetForegroundWindow()
if ($前 -ne $h) { throw "点了之后前台不是 ChatGPT 了，停手" }

if ($文) {
    Set-Clipboard -Value $文
    Start-Sleep -Milliseconds 250
    [System.Windows.Forms.SendKeys]::SendWait('^v')
    Start-Sleep -Milliseconds 700
    "贴了开场话（$($文.Length) 字）"
}

if ($文件) {
    if (-not (Test-Path -LiteralPath $文件)) { throw "找不到文件：$文件" }
    Set-Clipboard -Path $文件
    Start-Sleep -Milliseconds 250
    [System.Windows.Forms.SendKeys]::SendWait('^v')
    "贴了文件：$文件"
    Start-Sleep -Seconds 4
}

if ($发送) {
    [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')
    "按了回车"
}
