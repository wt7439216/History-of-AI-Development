param(
 [string]$Music = (Join-Path $HOME 'Downloads\bilibili_BV1WNsVz9EhB_1_%E9%9F%B3%E9%A2%91.mp4')
)
$ErrorActionPreference='Stop'
$env:PYTHONUTF8='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
if (!(Test-Path -LiteralPath $Music -PathType Leaf)) {
 throw "找不到音乐文件：$Music`n请使用 ./rebuild.ps1 -Music `"你的音乐文件路径`" 指定原曲音轨。"
}
$Music=(Resolve-Path -LiteralPath $Music).Path
$Src=Join-Path $PSScriptRoot 'src'
$Cache=Join-Path $PSScriptRoot 'cache'
$Dest=Join-Path $PSScriptRoot 'output'
New-Item -ItemType Directory -Force -Path $Cache,$Dest | Out-Null
function Invoke-FilmCommand([string]$Exe, [string[]]$Options) {
 & $Exe @Options
 if ($LASTEXITCODE -ne 0) { throw "$Exe failed ($LASTEXITCODE)" }
}
Invoke-FilmCommand 'python' @("$Src\make.py",'--cover','--out',"$Dest\AI发展史_封面.png")
Copy-Item -LiteralPath "$Dest\AI发展史_封面.png" -Destination "$Dest\AI发展史_封面_16x9.png" -Force
Invoke-FilmCommand 'python' @("$Src\mix.py",'--music',$Music,'--out',"$Cache\score.wav")
Invoke-FilmCommand 'ffmpeg' @('-v','error','-y','-i',"$Cache\score.wav",'-c:a','aac','-aac_coder','twoloop','-b:a','320k','-movflags','faststart',"$Cache\score.m4a")
Invoke-FilmCommand 'python' @("$Src\make.py",'--width','3840','--fps','60','--out',"$Cache\master.mp4")
Invoke-FilmCommand 'python' @("$Src\export.py",$Cache,$Dest)
Remove-Item -LiteralPath $Cache -Recurse -Force
Write-Output "渲染完成，成品目录：$Dest"
