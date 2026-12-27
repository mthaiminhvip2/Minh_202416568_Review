param([ValidateSet('acquire','release','check')]$action)
$base='C:\Projects\_SE02_COORDINATION'
[IO.Directory]::CreateDirectory($base) | Out-Null
$p=Join-Path $base 'GUI.lock'
$id='202416568:01a2b421-314a-7c91-9dbb-2d9db6abcbce'
if($action -eq 'acquire'){
 try{$s=[IO.File]::Open($p,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)}catch{'BUSY';return}
 try{$b=[Text.Encoding]::UTF8.GetBytes("$id $(Get-Date -Format o)");$s.Write($b,0,$b.Length)}finally{$s.Dispose()}
 'OWNED'
}elseif([IO.File]::Exists($p)){
 if([IO.File]::ReadAllText($p).StartsWith("$id ")){
  if($action -eq 'release'){Remove-Item -LiteralPath $p; 'RELEASED'}else{'OWNED'}
 }else{'BUSY'}
}else{'FREE'}
