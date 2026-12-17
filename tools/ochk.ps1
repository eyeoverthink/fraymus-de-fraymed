Write-Output '=== status probe:'
try { $r = Invoke-RestMethod -Uri 'http://localhost:8080/api/status' -TimeoutSec 8; Write-Output ('STATUS OK gen=' + $r.generation) } catch { Write-Output ('STATUS FAIL: ' + $_.Exception.Message) }
Write-Output '=== remembered dir:'
Write-Output ('TEST-PATH: ' + (Test-Path 'F:\FRAYNIX-DREAMER-120B\remembered'))
if (Test-Path 'F:\FRAYNIX-DREAMER-120B\remembered') { Get-ChildItem 'F:\FRAYNIX-DREAMER-120B\remembered' | ForEach-Object { $_.Name + ' ' + $_.Length + 'B' } }
Write-Output '=== CEL tail:'
Get-Content 'F:\FRAYNIX-DREAMER-120B\CognitiveEventLedger.jsonl' -Tail 3
Write-Output '=== git remote + helper:'
git -C 'F:\FRAYNIX-DREAMER-120B' remote -v
git -C 'F:\FRAYNIX-DREAMER-120B' config credential.helper
Write-Output '=== java threads stuck?:'
$pr = Get-CimInstance Win32_Process -Filter "ProcessId=12496" -ErrorAction SilentlyContinue
if ($pr) { 'java alive, cpu ' + $pr.KernelModeTime + ' mem ' + [Math]::Round($pr.WorkingSetSize/1MB,0) + 'MB' } else { 'daemon process gone' }