param([string]$which,[string]$tag)
$env:POSTGRES_DB=if($which -eq 'fix08'){'fixvn202416568'}else{'drvn202416568'}
$env:CORS_ORIGINS='["http://localhost:5500","http://127.0.0.1:5500"]'
if($env:POSTGRES_PORT -ne '56568' -or $env:POSTGRES_HOST -ne '127.0.0.1'){throw 'DB isolation'}
& ./tools/step.ps1 "frontend-$tag" 'Chạy backend pytest' {Set-Location "$which/frontend";npm.cmd run test:posts}
& ./tools/step.ps1 "pytest-$tag" 'Chạy system tests' {Set-Location "$which/backend"; & $venv -m pytest -p no:cacheprovider -v --tb=short}
& ./tools/step.ps1 "system-$tag" 'So kết quả khai báo và kiểm tra luồng độc lập' { & $venv tools/suite.py $which $tag }

