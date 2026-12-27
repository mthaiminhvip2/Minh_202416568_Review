$root=(Resolve-Path "$PSScriptRoot/..").Path
$env:TEMP="$root\tmp202416568";$env:TMP=$env:TEMP
$env:UV_CACHE_DIR="$root\tmp202416568\uv";$env:npm_config_cache="$root\tmp202416568\npm";$env:PLAYWRIGHT_BROWSERS_PATH="$root\tmp202416568\pw"
$env:COMPOSE_PROJECT_NAME='se02_202416568';$env:PYTHONUTF8=1;$env:NEXT_TELEMETRY_DISABLED=1
$env:GIT_TERMINAL_PROMPT=0
[IO.Directory]::CreateDirectory($env:TEMP) | Out-Null
