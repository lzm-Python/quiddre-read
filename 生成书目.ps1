param(
    [string]$Root = "C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库"
)
$ErrorActionPreference = 'Stop'

$csvPath = Join-Path $Root "中文书目录.csv"
if (-not (Test-Path $csvPath)) { throw "找不到清单: $csvPath" }

$rows = Import-Csv $csvPath
$out  = [System.Collections.Generic.List[object]]::new()
$skip = 0

foreach ($r in $rows) {
    if ($r.status -eq 'fail') { $skip++; continue }
    if (-not (Test-Path -LiteralPath $r.file)) { $skip++; continue }

    $full = (Get-Item -LiteralPath $r.file).FullName
    $rel  = $full.Substring($Root.Length).TrimStart('\').Replace('\', '/')

    # 字符数（用于排序和展示）
    $txt   = Get-Content -LiteralPath $full -Raw -Encoding UTF8
    $chars = if ($txt) { $txt.Length } else { 0 }

    # 书名清理：去掉副标题冗余、统一作者写法
    $title  = $r.title
    $author = $r.author
    if ([string]::IsNullOrWhiteSpace($author)) { $author = '' }

    $out.Add([pscustomobject]@{
        id     = [int]$r.id
        title  = $title
        author = $author
        chars  = $chars
        file   = $rel
        source = $r.source
    })
}

$json = $out | Sort-Object id | ConvertTo-Json -Depth 4 -Compress
$target = Join-Path $Root "书目.json"
[IO.File]::WriteAllText($target, $json, (New-Object System.Text.UTF8Encoding($false)))

$totalChars = ($out | Measure-Object chars -Sum).Sum
Write-Output ("收录: " + $out.Count + " 部")
Write-Output ("跳过: " + $skip)
Write-Output ("总字数: " + $totalChars)
Write-Output ("输出: " + $target)
