# Guía de capturas

Ejecute los comandos desde la raíz del proyecto en PowerShell. Capture cada ventana con la herramienta de recortes de Windows; no incluya el contenido de `.env` ni tokens.

1. **Estructura** — `tree /F` — muestra archivos del proyecto; guardar `01-estructura.png`.
2. **Docker** — `docker compose ps` — cuatro servicios healthy; `02-docker.png`.
3. **Logs** — `docker compose logs --tail=20 auth-service catalog-service` — Gunicorn y solicitudes; `03-logs.png`.
4. **JWT y catálogo** — `python scripts/integration_client.py` — registro, login, CRUD, 401, health y métricas sin mostrar JWT; `04-integracion.png`.
5. **Bases** — `docker compose exec auth-db psql -U appuser -d authdb -c 'select current_database()'; docker compose exec catalog-db psql -U appuser -d catalogdb -c 'select current_database()'` — bases independientes; `05-bases.png`.
6. **429 y 503** — `python scripts/integration_client.py --outage-compose --rate-limit` — pausa temporalmente Auth, comprueba 503 y recuperación y solicita hasta obtener 429; `06-errores.png`.
7. **Minikube** — `& 'C:\Program Files\Kubernetes\Minikube\minikube.exe' status -p semana14` — host, kubelet y API activos; `07-minikube.png`.
8. **Nodo** — `kubectl --context semana14 get nodes -o wide` — nodo Ready; `08-nodo.png`.
9. **Pods** — `kubectl --context semana14 -n semana14 get pods -o wide` — Auth 2 y Catalog 3 listos; `09-pods.png`.
10. **Services** — `kubectl --context semana14 -n semana14 get svc` — servicios internos; `10-services.png`.
11. **Ingress** — `kubectl --context semana14 -n semana14 get ingress` — rutas y controlador; `11-ingress.png`.
12. **Deployments, PVC y Jobs** — `kubectl --context semana14 -n semana14 get deploy,pvc,jobs` — réplicas, almacenamiento y migraciones; `12-recursos.png`.
13. **Escalado y continuidad** — `Get-Content evidencias\escalado\continuidad.txt` — resultados reales y estados inicial y final; `13-escalado.png`.
14. **Integración por Ingress** — en una primera terminal ejecute `kubectl --context semana14 -n ingress-nginx port-forward service/ingress-nginx-controller 18080:80`. En una segunda terminal ejecute `python scripts/integration_client.py --auth http://auth.localtest.me:18080 --catalog http://catalog.localtest.me:18080` — tráfico a través del controlador; `14-ingress-http.png`.
15. **Health y métricas** — `curl.exe http://localhost:8001/health/; curl.exe http://localhost:8002/health/; curl.exe http://localhost:8001/metrics/` — estado y exposición de métricas; `15-monitoreo.png`.

Los archivos PNG deben capturarse manualmente. Para volver a generar el ZIP tras añadirlos ejecute `powershell -ExecutionPolicy Bypass -File scripts/package.ps1`.
