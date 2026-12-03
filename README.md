# Semana 14 — Microservicios Auth y Catálogo

Proyecto académico con dos servicios Django aislados y bases PostgreSQL independientes (`authdb`, `catalogdb`). No existe código ni migraciones compartidos entre servicios.

```mermaid
flowchart LR
 C[Cliente] -->|Bearer JWT / X-Request-ID| A[Auth Service :8001]
 C -->|Bearer JWT| K[Catalog Service :8002]
 K -->|GET /api/auth/validate/\n3 retries, 0.5 backoff, 3s| A
 A --> AD[(authdb)]
 K --> CD[(catalogdb)]
```

## Inicio local

Copie `.env.example` a `.env`, cambie todos los secretos y ejecute `./scripts/up.ps1`. Endpoints: `POST /api/auth/register/`, `POST /api/auth/login/`, `GET /api/auth/validate/`, `GET /api/auth/me/`, y CRUD protegido en `/api/categories/` y `/api/products/`. Las sondas son `/health/live/` y `/health/ready/`; métricas Prometheus: `/metrics/`.

Para pruebas sin Docker: `./scripts/setup.ps1` y `./scripts/test.ps1`. Docker publica Auth en 8001 y Catalog en 8002. `./scripts/down.ps1` detiene sin borrar volúmenes.

## Matriz de comunicación

|Origen|Destino|Método|Headers|Timeout/reintentos|
|---|---|---|---|---|
|Cliente|Auth|POST login/register|X-Request-ID|rate limit 30/min|
|Cliente|Catálogo|CRUD|Authorization Bearer, X-Request-ID|rate limit 120/min|
|Catálogo|Auth `/api/auth/validate/`|GET|Bearer, X-Request-ID|3, backoff 0.5, 3 s/intento|

JWT se firma con secreto de entorno, contiene usuario, rol y expiración. Auth responde 401 para token inválido/expirado. Catalog responde 503 ante indisponibilidad del proveedor. Las respuestas incluyen `X-Request-ID`; logs y métricas registran solicitud, estado y latencia. Los cuatro intentos incluyen esperas de 0, 1 y 2 segundos; cada intento está limitado a 3 segundos mediante un proceso hijo.

## Kubernetes

Validado en Minikube perfil `semana14`: ambos Jobs de migración terminaron, Auth tiene dos réplicas y Catalog tres. Para acceder por Ingress desde Windows ejecute `kubectl --context semana14 -n ingress-nginx port-forward service/ingress-nginx-controller 18080:80` y en otra terminal `python scripts/integration_client.py --auth http://auth.localtest.me:18080 --catalog http://catalog.localtest.me:18080`. El controlador Ingress recibe el tráfico a través del port-forward. La prueba `scripts/scale_test.py` registró 28 respuestas 200 durante el escalado, sin fallos observados, en 12,08 segundos (media 461 ms, máximo 781 ms). No se comprobó distribución entre pods. NetworkPolicy no se ha validado y requiere un CNI compatible.

Construya imágenes locales como `semana14/auth-service:latest` y `semana14/catalog-service:latest` y cárguelas en Minikube. Aplique, en orden, `k8s/00-namespace.yaml`, `k8s/01-config-secret.yaml` y `k8s/02-postgres.yaml`; espere a que ambas bases estén listas, aplique `k8s/02-migrations.yaml` y espere a que ambos Jobs finalicen. Finalmente aplique `k8s/03-services.yaml`. Los valores de `01-config-secret.yaml` son ejemplos públicos de desarrollo; cambie los secretos antes de otro uso. Hay rolling update, probes, recursos, PVCs e Ingress. La NetworkPolicy requiere un CNI compatible; kindnet no se ha validado para aplicarla.

## Respuestas técnicas

Un monolito se justifica con dominio pequeño, equipo reducido, entrega temprana y cuando la complejidad operativa de red/despliegues supera el beneficio de despliegue y escalado independientes. Sin `readinessProbe`, Kubernetes puede enrutar tráfico a un pod iniciado pero aún sin base de datos/migraciones; fallan primero las peticiones de usuarios. Kubernetes escala sin downtime creando pods nuevos, esperando readiness y retirando gradualmente los antiguos con `maxUnavailable: 0`.

## Evidencias y limitaciones

Estado comprobado en la tercera etapa: Compose construyó ambas imágenes y levantó dos PostgreSQL independientes. Registro, login, acceso al catálogo con JWT, rechazo sin token o con token inválido, `/health/` y `/metrics/` respondieron correctamente mediante HTTP local. Las pruebas de carga, expiración, indisponibilidad, escalado y Kubernetes siguen pendientes. La clave JWT del archivo local `.env` se generó aleatoriamente; conserve ese archivo privado. Las métricas y el limitador usan memoria local por proceso, por lo que no representan todavía un conteo global entre workers o réplicas.

Cuarta etapa: `python scripts/integration_client.py` completó registro, login, CRUD y limpieza de productos y categorías, además de 401, health, métricas y request ID. Una prueba acotada de login observó 35 respuestas 401 y luego 429. Al detener Auth, Catalog no respondió antes de 30 segundos: el log muestra bloqueo en resolución DNS y timeout del worker Gunicorn; no se validó 503. Tras restaurar Auth el cliente volvió a pasar. Minikube se instaló; su clúster y despliegue aún no están verificados.

Quinta etapa: Catalog aísla cada intento HTTP en un subproceso con límite de 3 segundos, cubriendo también la resolución DNS. Se observó 503 en 15,05 segundos al detener Auth, con cuatro intentos y esperas de 0, 1 y 2 segundos; tras restaurarlo la integración volvió a pasar. Cada solicitud ocupa un worker mientras espera y crea hasta cuatro subprocesos secuenciales: esto limita la acumulación al número de workers, pero reduce capacidad durante una caída. Falta probar por separado una aplicación resolvible que no responda. Minikube aún descarga su imagen base y no se ha validado Kubernetes.

Sexta etapa: al pausar Auth manteniendo su nombre resolvible, Catalog respondió 503 en 15,06 segundos y registró cuatro intentos y esperas de 0, 1 y 2 segundos. El cliente de integración volvió a pasar tras reanudar Auth. Las pruebas Django con SQLite aprobaron dos casos de Auth y uno de Catalog; Catalog utiliza un Auth simulado en su prueba unitaria.

`scripts/evidence.ps1` guarda salidas reales (no capturas) tras disponer de Docker/Kubernetes. El estado de ejecución exacto se informa al final de la sesión; Docker Engine y un clúster deben estar activos para validarlos. Los secretos del repositorio son sólo valores de desarrollo.
