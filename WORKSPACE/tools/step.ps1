param([string]$name,[string]$next,[scriptblock]$task)
$homeDir=(Resolve-Path "$PSScriptRoot/..").Path
$log=Join-Path $homeDir "AUDIT/$name.log"
if(Test-Path $log){throw "Check existing $log before new operation"}
$st="$PSScriptRoot/state.ps1"
$block="Nhóm 2 chưa cho ghi. V1/V2 cần xét căn cứ. Xem AUDIT/EXECUTION_LOG.md."
$marker=Join-Path $homeDir "AUDIT/$name.running"
Set-Content $marker "PID $PID • $log"
& $st "Bắt đầu $name" $next ((Get-Content "$homeDir/AUDIT/*.running") -join ', ') $block
$task.ToString() | Add-Content "$homeDir/AUDIT/commands.txt"
$exitCode=0
try{
 $ErrorActionPreference='Stop'
 & $task *> $log
 if($LASTEXITCODE){$exitCode=$LASTEXITCODE}
}catch{$_ | Out-String | Add-Content $log;$exitCode=1}
finally{
 Set-Location $homeDir
 Rename-Item $marker "$name.finished"
 $live=((Get-ChildItem "$homeDir/AUDIT/*.running" | Get-Content) -join ', ')
 if(!$live){$live='Không có lệnh dài, xem PID dịch vụ trong AUDIT/services.txt'}
 & $st "Đã chạy $name, exit $exitCode, AUDIT/$name.log" $next $live $block
 Get-Content $log -Tail 7
}
