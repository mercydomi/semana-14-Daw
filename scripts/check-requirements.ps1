$ErrorActionPreference='Continue'
foreach($tool in 'python','pip','git','docker','kubectl','minikube','wsl'){ $c=Get-Command $tool -ErrorAction SilentlyContinue; if($c){ "${tool}: $($c.Source)"; if($tool -eq 'kubectl'){kubectl version --client}else{& $tool --version} }else{"${tool}: NO INSTALADO"} }
docker info --format '{{.ServerVersion}}'
