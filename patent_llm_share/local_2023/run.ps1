# Writes the reference texts of two 2023 models with Ollama on this PC. Safe to stop and restart.
param([int]$Limit = 0, [string]$Url = 'http://127.0.0.1:11434')
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$enc = New-Object System.Text.UTF8Encoding($false)
$outFile = Join-Path $here 'results.jsonl'
$tags = @{
  'mistralai/Mistral-7B-Instruct-v0.1' = 'hf.co/TheBloke/Mistral-7B-Instruct-v0.1-GGUF:Q4_K_M'
  'meta-llama/Llama-2-7b-chat-hf'      = 'hf.co/TheBloke/Llama-2-7B-Chat-GGUF:Q4_K_M'
}
try { $v = (Invoke-RestMethod -Uri "$Url/api/version" -TimeoutSec 10).version }
catch { Write-Host 'Ollama is not running. Start Ollama from the Start menu, then run this again.'; exit 1 }
Write-Host "Ollama $v"

$have = @((Invoke-RestMethod -Uri "$Url/api/tags").models | ForEach-Object { $_.name })
foreach ($t in $tags.Values) {
  if ($have -notcontains $t) {
    Write-Host "Downloading $t (about 4 GB) ..."
    & ollama pull $t
    if ($LASTEXITCODE -ne 0) { Write-Host 'Download failed. Run this again to continue.'; exit 1 }
  }
}

$done = @{}
if (Test-Path $outFile) {
  foreach ($l in [IO.File]::ReadAllLines($outFile, $enc)) {
    try { $r = $l | ConvertFrom-Json; if ($r) { $done["$($r.source)|$($r.model)|$($r.mode)"] = 1 } } catch { }
  }
  # end a line that was cut short by an interruption
  $b = [IO.File]::ReadAllBytes($outFile)
  if ($b.Length -gt 0 -and $b[$b.Length - 1] -ne 10) { [IO.File]::AppendAllText($outFile, "`n", $enc) }
}
$jobs = @([IO.File]::ReadAllLines((Join-Path $here 'prompts.jsonl'), $enc) | Where-Object { $_ } | ForEach-Object { $_ | ConvertFrom-Json } |
  Where-Object { -not $done.ContainsKey("$($_.source)|$($_.model)|$($_.mode)") })
if ($Limit -gt 0) { $jobs = @($jobs | Select-Object -First $Limit) }
$n = $jobs.Count
Write-Host "$($done.Count) finished before, $n to do"
$t0 = Get-Date; $i = 0; $bad = 0
foreach ($j in $jobs) {
  # These models stop early, so a draft shorter than 700 words is continued, at most three times.
  $text = "[INST] $($j.prompt) [/INST]"; $parts = @(); $tin = 0; $tout = 0; $ns = 0; $fail = $false
  $next = 'Continue the same detailed description from where you stopped, with further technical detail on components not yet covered. Do not repeat, introduce or conclude. Return only the text.'
  $turn = if ($j.model -like '*Llama*') { ' </s><s>[INST] ' } else { '</s> [INST] ' }
  while ($true) {
  $body = @{ model = $tags[$j.model]; prompt = $text; raw = $true; stream = $false; keep_alive = '30m'
             options = @{ temperature = 0.7; num_ctx = 4096; num_predict = 1800 } } | ConvertTo-Json -Depth 5
  try {
    $w = Invoke-WebRequest -UseBasicParsing -Method Post -Uri "$Url/api/generate" -ContentType 'application/json; charset=utf-8' -Body $enc.GetBytes($body) -TimeoutSec 1800
    $a = $enc.GetString($w.RawContentStream.ToArray()) | ConvertFrom-Json
  } catch {
    $bad++; Write-Host "  error: $($_.Exception.Message)"
    if ($bad -ge 5) { Write-Host 'Five errors in a row. Stopped; run this again to continue.'; exit 1 }
    Start-Sleep -Seconds 5; $fail = $true; break
  }
  $parts += $a.response.Trim(); $tin += $a.prompt_eval_count; $tout += $a.eval_count; $ns += $a.eval_duration
  $words = @(($parts -join ' ') -split '\s+' | Where-Object { $_ }).Count
  if ($j.mode -like 'polish*' -or $words -ge 700 -or $parts.Count -ge 4 -or $a.prompt_eval_count + $a.eval_count -gt 2900) { break }
  $text += ' ' + $a.response.Trim() + $turn + $next + ' [/INST]'
  }
  if ($fail) { continue }
  $bad = 0; $i++
  $row = @{ source = $j.source; model = $j.model; mode = $j.mode; served = $a.model; output = ($parts -join "`n`n"); rounds = $parts.Count; finish = $a.done_reason
            tokens_in = $tin; tokens_out = $tout; ollama = $v
            time = (Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ') } | ConvertTo-Json -Compress
  [IO.File]::AppendAllText($outFile, $row + "`n", $enc)
  $left = [TimeSpan]::FromSeconds(((Get-Date) - $t0).TotalSeconds / $i * ($n - $i))
  Write-Host ("{0}/{1}  {2} {3}  {4} words  {5:N0} tokens/s  about {6:N1} h left" -f $i, $n, ($j.model -split '/')[1], $j.mode, $words, ($tout / ($ns / 1e9)), $left.TotalHours)
}
Write-Host "Finished. Upload this file: $outFile"
