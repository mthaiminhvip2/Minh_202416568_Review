$pgbin="$root\runtime\node_modules\@embedded-postgres\windows-x64\native\bin"
$env:POSTGRES_USER='review202416568'
$env:POSTGRES_HOST='127.0.0.1'
$env:POSTGRES_PORT='56568'
$env:POSTGRES_DB='dr202416568'
$env:POSTGRES_SSLMODE='disable'
$env:CORS_ORIGINS='["http://127.0.0.1:46570","http://127.0.0.1:46572"]'
$env:PYTHONDONTWRITEBYTECODE=1
$venv="$root\venv08\Scripts\python.exe"
foreach($key in 'POSTGRES_PASSWORD','JWT_SECRET'){
 $file="$root\tmp202416568\$key.private"
 if(!(Test-Path $file)){[IO.File]::WriteAllText($file,[Convert]::ToHexString([Security.Cryptography.RandomNumberGenerator]::GetBytes(32)))}
 [Environment]::SetEnvironmentVariable($key,[IO.File]::ReadAllText($file),'Process')
}
$env:DATABASE_URL="postgresql://review202416568:$($env:POSTGRES_PASSWORD)@127.0.0.1:56568/ur202416568?schema=public"
$env:JWT_EXPIRES_IN='1d'
$env:CHECKPOINT_DISABLE='1'
$env:PRISMA_HIDE_UPDATE_MESSAGE='1'
