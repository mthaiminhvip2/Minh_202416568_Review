param([string]$group)
function Start-MinhService([string]$name,[int]$port,[string]$bin,[string]$dir,[string]$arguments){
 $sock=[Net.Sockets.TcpListener]::new([Net.IPAddress]::Loopback,$port);try{$sock.Start()}finally{$sock.Stop()}
 $log="$root\AUDIT\$name-$(Get-Date -Format HHmmss)"
 $proc=Start-Process -FilePath $bin -ArgumentList $arguments -WorkingDirectory "$root\$dir" -WindowStyle Hidden -PassThru -RedirectStandardError "$log.err" -RedirectStandardOutput "$log.out"
 "$name $port PID $($proc.Id) $log $arguments" | Tee-Object "$root\AUDIT\services.txt" -Append
}
if ($group -eq 'ur'){
 Start-MinhService ur202416568 46568 (Get-Command node.exe).Source run15 'node_modules/next/dist/bin/next dev --webpack -H 127.0.0.1 -p 46568'
}else{
 if($group -eq 'dr'){$port=46569;$dir='run08';$env:POSTGRES_DB='drvn202416568'}elseif($group -eq 'fix'){$port=46571;$dir='fix08';$env:POSTGRES_DB='fixvn202416568'}else{throw 'group'}
 Start-MinhService "api-$group-202416568" $port $venv "$dir\backend" "-m uvicorn app.main:app --host 127.0.0.1 --port $port"
 Start-MinhService "web-$group-202416568" ($port+1) $venv "$dir\frontend" "-u ..\..\tools\static08.py $($port+1)"
}
