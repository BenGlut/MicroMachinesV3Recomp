# Graphics card test: ten made-up pictures through two versions of the Real-ESRGAN program. See READ-ME.txt. Everything stays in this folder.
$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path; $work = Join-Path $here 'work'; $send = Join-Path $work 'result'; $report = New-Object System.Collections.ArrayList
function Say($t) { Write-Host $t; [void]$report.Add($t) }
$OLD = @{ name = 'old'; url = 'https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesrgan-ncnn-vulkan-20220424-windows.zip'; sha = 'abc02804e17982a3be33675e4d471e91ea374e65b70167abc09e31acb412802d'; exe = 'realesrgan-ncnn-vulkan.exe'; more = @('-n', 'realesr-animevideov3', '-s', '2', '-f', 'png') }
$NEW = @{ name = 'new'; url = 'https://github.com/upscayl/upscayl-ncnn/releases/download/20251207-174704/upscayl-bin-20251207-174704-windows.zip'; sha = '1f0f65c5d2ade866555e2ac467d35952c35a47080a4060fe56a1ab028f67258a'; exe = 'upscayl-bin.exe'; more = @('-n', 'realesr-animevideov3', '-s', '2', '-z', '2', '-f', 'png') }

function Fetch($p) {
    $zip = Join-Path $work ($p.name + '.zip'); $to = Join-Path $work $p.name
    if (-not (Test-Path -LiteralPath $zip) -or (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $p.sha) {
        Write-Host ('Downloading the ' + $p.name + ' program from its own page...')
        & curl.exe -fsSL --retry 2 --connect-timeout 20 -o $zip $p.url
        if ($LASTEXITCODE -ne 0) { throw ('The ' + $p.name + ' program could not be downloaded. Is the connection on?') }
        if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $p.sha) { throw ('The download of the ' + $p.name + ' program is not the expected file. Nothing was started.') }
    }
    if (-not (Test-Path -LiteralPath $to)) { Add-Type -AssemblyName System.IO.Compression.FileSystem; $half = $to + '-half'; if (Test-Path -LiteralPath $half) { Remove-Item -LiteralPath $half -Recurse -Force }; [IO.Compression.ZipFile]::ExtractToDirectory($zip, $half); Rename-Item -LiteralPath $half $p.name }
    $f = Get-ChildItem -LiteralPath $to -Recurse -Filter $p.exe | Select-Object -First 1; if (-not $f) { throw ($p.exe + ' is not in the download.') }; $p.path = $f.FullName
}
function Run($p, $in, $out, $card, $limit = 120) {      # a picture or a folder; stopped at the time limit, or as soon as the card is lost
    $a = @('-i', $in, '-o', $out, '-m', $script:models) + $p.more; if ($null -ne $card) { $a += @('-g', "$card") }
    $i = New-Object Diagnostics.ProcessStartInfo; $i.FileName = $p.path; $i.WorkingDirectory = Split-Path -Parent $p.path; $i.UseShellExecute = $false; $i.CreateNoWindow = $true; $i.RedirectStandardError = $true
    $i.Arguments = ($a | ForEach-Object { '"' + $_ + '"' }) -join ' '
    $t = [Diagnostics.Stopwatch]::StartNew(); $r = [Diagnostics.Process]::Start($i); $lines = New-Object System.Collections.ArrayList; $lost = $false; $late = $false; $next = $r.StandardError.ReadLineAsync()
    while ($true) {
        if ($next.Wait(200)) { $l = $next.Result; if ($null -eq $l) { break }; [void]$lines.Add($l); if ($l -match 'failed -4') { $lost = $true; break }; $next = $r.StandardError.ReadLineAsync() }
        elseif ($t.Elapsed.TotalSeconds -gt $limit) { $late = $true; break }
    }
    if (($lost -or $late) -and -not $r.HasExited) { try { $r.Kill() } catch {} }; [void]$r.WaitForExit(10000)
    @{ seconds = $t.Elapsed.TotalSeconds; code = $r.ExitCode; lost = $lost; late = $late; lines = $lines }
}
function Clean($l) { foreach ($d in @($here, $env:USERPROFILE, $env:TEMP)) { if ($d) { $l = $l.Replace($d, '...') } }; if ($env:USERNAME) { $l = $l.Replace($env:USERNAME, '...') }; $l }

try {
    New-Item -ItemType Directory -Force -Path $work | Out-Null; if (Test-Path -LiteralPath $send) { Remove-Item -LiteralPath $send -Recurse -Force }; New-Item -ItemType Directory -Force -Path $send | Out-Null
    Say 'Graphics card test, version 1'; Say ('Windows ' + [Environment]::OSVersion.Version)
    foreach ($v in Get-CimInstance Win32_VideoController) { Say ('Card: ' + $v.Name + ', driver ' + $v.DriverVersion) }
    Add-Type -Path (Join-Path $here 'Check.cs') -ReferencedAssemblies System.Drawing
    Fetch $OLD; Fetch $NEW; $script:models = Join-Path (Split-Path -Parent $OLD.path) 'models'; $pics = Get-ChildItem -LiteralPath (Join-Path $here 'pictures') -Filter *.png | Sort-Object Name
    foreach ($p in @($OLD, $NEW)) {
        Say ''; Say ('== ' + $p.name + ' program: ' + $p.exe); $o = Join-Path $send $p.name; New-Item -ItemType Directory -Force -Path $o | Out-Null; $card = $null; $lost = 0; $good = 0
        foreach ($f in $pics) {
            $out = Join-Path $o $f.Name; $r = Run $p $f.FullName $out $card
            if ($f -eq $pics[0]) {
                $found = @($r.lines | Select-String '^\[(\d+) (.+?)\]\s+queueC' | ForEach-Object { $_.Matches[0] })
                foreach ($c in $found) { Say ('  sees card ' + $c.Groups[1].Value + ': ' + $c.Groups[2].Value) }
                $nv = $found | Where-Object { $_.Groups[2].Value -match 'NVIDIA|GeForce|RTX' } | Select-Object -First 1
                if (-not $found) { Say '  sees no graphics card. Is the NVIDIA driver installed? (Vulkan comes with it)'; foreach ($l in $r.lines | Select-Object -First 5) { Say ('    ' + (Clean $l)) }; Say ('  exit code ' + $r.code); break }
                if ($nv) { $card = [int]$nv.Groups[1].Value; $r = Run $p $f.FullName $out $card } else { Say '  no NVIDIA card: the first card is used' }
            }
            $what = if ($r.lost) { 'CARD LOST (Vulkan error -4)' } elseif ($r.late) { 'stopped after 2 minutes' } elseif (-not (Test-Path -LiteralPath $out)) { 'no picture, exit code ' + $r.code } else { try { [Check]::Look($f.FullName, $out) } catch { 'cannot be read' } }
            Say ('  {0,-15} {1,5:0.0} s  {2}' -f $f.BaseName, $r.seconds, $what); if ($what -like 'good*') { $good++ }
            foreach ($l in $r.lines) { if ($l -match 'failed|error|invalid') { Say ('      ' + (Clean $l)) } }
            if ($r.lost) { $lost++; Start-Sleep -Seconds 8; if ($lost -ge 2) { Say '  the card was lost twice: this program gets no more pictures'; break } }
        }
        Say ("  $good of " + $pics.Count + ' good')
        if ($good -eq $pics.Count) {      # one picture may pass where a whole pack loses the card: 200 in a row, as a pack does it
            Write-Host '  now 200 pictures in a row...'; $many = Join-Path $work 'many'; $done = Join-Path $work ('many-' + $p.name)
            foreach ($d in @($many, $done)) { if (Test-Path -LiteralPath $d) { Remove-Item -LiteralPath $d -Recurse -Force }; New-Item -ItemType Directory -Force -Path $d | Out-Null }
            foreach ($k in 1..20) { foreach ($f in $pics) { Copy-Item -LiteralPath $f.FullName -Destination (Join-Path $many ('{0:00}-{1}' -f $k, $f.Name)) } }
            $r = Run $p $many $done $card 420; $ok = 0; $bad = 0; $kept = $false
            foreach ($f in Get-ChildItem -LiteralPath $done -Filter *.png | Sort-Object Name) {
                $v = try { [Check]::Look((Join-Path $many $f.Name), $f.FullName) } catch { 'cannot be read' }
                if ($v -like 'good*') { $ok++ } else { $bad++; if (-not $kept) { $kept = $true; Copy-Item -LiteralPath $f.FullName -Destination (Join-Path $o ('row-' + $f.Name)) } }
            }
            $end = if ($r.lost) { ', CARD LOST (Vulkan error -4)' } elseif ($r.late) { ', stopped after 7 minutes' } else { '' }
            Say ('  200 in a row: {0:0.0} s, {1} good, {2} damaged, {3} missing{4}' -f $r.seconds, $ok, $bad, (200 - $ok - $bad), $end)
        }
        Start-Sleep -Seconds 3
    }
    Say ''; Say 'Finished.'
} catch { Say ''; Say ('STOPPED: ' + (Clean $_.Exception.Message)) }
$report | Out-File -LiteralPath (Join-Path $send 'report.txt') -Encoding utf8; $zip = Join-Path $here 'SEND-THIS.zip'; if (Test-Path -LiteralPath $zip) { Remove-Item -LiteralPath $zip }
Add-Type -AssemblyName System.IO.Compression.FileSystem; [IO.Compression.ZipFile]::CreateFromDirectory($send, $zip)
Write-Host ''; Write-Host 'Please send back the file SEND-THIS.zip, in this folder. Thank you!'
