$short='C:\Projects\TRNTHI~1\WORKSP~1'
$bin=$pgbin.Replace($root,$short)
$pg="$short\pg202416568"
$check=New-Object Net.Sockets.TcpClient
try{$check.Connect("127.0.0.1",56568)} catch {}
if($check.Connected){$check.Close();throw 'port active'}
if(Test-Path "$pg\postmaster.pid"){
 $data=Get-Content "$pg\postmaster.pid"
 if($data[1].Replace('/','\') -ne $pg -or $data[3] -ne '56568'){throw 'foreign'}
 if((Get-Process -Id $data[0] -ErrorAction SilentlyContinue).ProcessName -eq 'postgres'){throw 'PG alive'}
 Rename-Item "$pg\postmaster.pid" "postmaster.$($data[2]).stale"
}
$p=Start-Process -FilePath "$bin\pg_ctl.exe" -ArgumentList @('-D',$pg,'-l',"$short\AUDIT\postgres.log",'-o','"-p 56568 -h 127.0.0.1 -c cluster_name=se02_202416568 -c max_connections=40 -c timezone=UTC"','-w','start') -WorkingDirectory $short -WindowStyle Hidden -PassThru -RedirectStandardError "$root\AUDIT\pgrestart.err" -RedirectStandardOutput "$root\AUDIT\pgrestart.out"
$p.WaitForExit(25000)
if($p.ExitCode -ne 0){throw 'PG start error'}
"Postgres 56568 PID $(Get-Content pg202416568/postmaster.pid -First 1) AUDIT/postgres.log $(Get-Date -Format o)" | Tee-Object AUDIT/services.txt -Append
& $venv -c "import psycopg,os;print([ (db, psycopg.connect(host='127.0.0.1',port=56568,dbname=db,user=os.environ['POSTGRES_USER'],password=os.environ['POSTGRES_PASSWORD']).execute('select count(*) from pg_tables where schemaname=current_schema()').fetchone()) for db in ['ur202416568','urtest202416568','dr202416568','fix202416568'] ])"

