Write-Output '=== skills dir:'
Get-ChildItem F:\FRAYNIX-DREAMER-120B\skills -Recurse -File | ForEach-Object { $_.FullName.Replace('F:\FRAYNIX-DREAMER-120B\','') + ' ' + $_.Length + 'B' }
Write-Output '=== tiers:'
Get-ChildItem F:\FRAYNIX-DREAMER-120B\tiers -File | ForEach-Object { $_.Name }
Write-Output '=== tools names:'
(Get-ChildItem F:\FRAYNIX-DREAMER-120B\tools -File | ForEach-Object { $_.Name }) -join ', '
Write-Output '=== ouro dir:'
(Get-ChildItem F:\FRAYNIX-DREAMER-120B\ouro -File | ForEach-Object { $_.Name }) -join ', '