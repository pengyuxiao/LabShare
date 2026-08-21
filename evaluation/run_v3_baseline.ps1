param([ValidateSet('requirement','recommendation','rag-retrieval','rag-answer','redis','reservation','rabbitmq','tests','all')][string]$Module,[int]$SmokeLimit=0,[switch]$Reset)
$root=Split-Path -Parent $PSScriptRoot
try { $health=Invoke-RestMethod 'http://localhost:8080/actuator/health' -TimeoutSec 5 } catch { Write-Output 'APPLICATION_NOT_RUNNING'; exit 1 }
if($health.status -ne 'UP'){Write-Output 'APPLICATION_NOT_RUNNING';exit 1}
$py='python'; $script=Join-Path $PSScriptRoot 'scripts\v3_baseline.py'
$mods=if($Module -eq 'all'){@('requirement','recommendation','rag-retrieval','rag-answer','redis','reservation','rabbitmq','tests')}else{@($Module)}
foreach($m in $mods){ $args=@($m); if($SmokeLimit -gt 0){$args+=@('--limit',$SmokeLimit)}; if($Reset -and $m -eq 'requirement'){$args+= '--reset'}; & $py $script @args; if($LASTEXITCODE -ne 0){exit $LASTEXITCODE} }
