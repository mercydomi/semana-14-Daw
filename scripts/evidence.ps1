New-Item -ItemType Directory -Force evidencias | Out-Null
docker compose ps | Out-File evidencias/docker-compose-ps.log
kubectl -n semana14 get pods,svc | Out-File evidencias/k8s-status.log
