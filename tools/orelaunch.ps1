# relaunch the dreamer daemon with env parsed from the vbs (values never printed)
$vbs = Get-Content 'F:\FRAYNIX-DREAMER-120B\boot_daemon.vbs' -Raw
foreach ($line in ($vbs -split "`n")) {
  if ($line -match 'sh\.Environment\("PROCESS"\)\("([A-Z_]+)"\)\s*=\s*"(.*)"') {
    Set-Item -Path ("Env:\" + $Matches[1]) -Value $Matches[2]
  }
}
$port = Get-NetTCPConnection -LocalPort 8080 -State Listen -ErrorAction SilentlyContinue | Select-Object -First 1
if ($port) {
  Write-Output ('ALREADY LISTENING pid ' + $port.OwningProcess + ' — not starting a second')
} else {
  Start-Process -FilePath 'C:\Program Files\Eclipse Adoptium\jdk-25.0.1.8-hotspot\bin\java.exe' `
    -ArgumentList '-cp','F:\FRAYNIX-DREAMER-120B\src','FraymusDreamer120BDaemon','F:\FRAYNIX-DREAMER-120B' `
    -WorkingDirectory 'F:\FRAYNIX-DREAMER-120B' `
    -RedirectStandardOutput 'F:\FRAYNIX-DREAMER-120B\daemon_stdout.log' `
    -RedirectStandardError 'F:\FRAYNIX-DREAMER-120B\daemon_stderr.log' `
    -WindowStyle Hidden
  Start-Sleep 9
  $p = Get-NetTCPConnection -LocalPort 8080 -State Listen -ErrorAction SilentlyContinue | Select-Object -First 1
  if ($p) { Write-Output ('LISTENING pid ' + $p.OwningProcess) } else {
    Write-Output 'NOT LISTENING — stderr tail:'
    Get-Content 'F:\FRAYNIX-DREAMER-120B\daemon_stderr.log' -Tail 10 -ErrorAction SilentlyContinue
  }
}