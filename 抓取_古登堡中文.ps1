$ErrorActionPreference = 'Continue'
$src  = "C:\Users\Administrator\AppData\Local\Temp\pgcat\pg.csv"
$dest = "C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\中文\古登堡"
New-Item -ItemType Directory -Force -Path $dest | Out-Null

$ids = (Import-Csv $src | Where-Object { $_.Language -match 'zh' -and $_.Type -eq 'Text' }).'Text#'
Write-Output ("待处理: " + $ids.Count)

$ids | ForEach-Object -Parallel {
    $id  = $_
    $dir = $using:dest
    $f   = Join-Path $dir ("{0}.txt" -f $id)
    if (Test-Path $f) { $sz = (Get-Item $f).Length; if ($sz -gt 100) { return } else { Remove-Item $f -Force } }
    $ok = $false
    foreach ($base in @('https://www.gutenberg.org/cache/epub/{0}/pg{1}.txt', 'https://aleph.gutenberg.org/cache/epub/{0}/pg{1}.txt')) {
        $u = $base -f $id, $id
        try {
            Invoke-WebRequest -Uri $u -OutFile $f -TimeoutSec 60 -UserAgent "pd-library/1.0" | Out-Null
            if ((Get-Item $f).Length -gt 100) { $ok = $true; break }
        } catch { if (Test-Path $f) { Remove-Item $f -Force } }
    }
    if (-not $ok) { Write-Output ("FAIL " + $id) }
} -ThrottleLimit 12

$f = Get-ChildItem $dest -Filter *.txt
Write-Output ("完成, 文件数: " + $f.Count + " 总MB: " + [math]::Round((($f | Measure-Object Length -Sum).Sum)/1MB, 2))
