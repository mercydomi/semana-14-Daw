# Auditoría de la rúbrica

| Criterio y requisito | Implementación | Comprobación y evidencia | Estado |
|---|---|---|---|
| Arquitectura y bases aisladas (20 %) | `docker-compose.yml`, proyectos independientes | `docker compose ps`; bases authdb y catalogdb | Validado en Compose |
| Contenedores non-root (25 %) | Dockerfiles | `docker compose exec auth-service id` y equivalente de catalog | Validado en Compose |
| Kubernetes, Ingress y migraciones (25 %) | `k8s/` | Minikube Ready, Jobs completos, cliente HTTP a través de Ingress | Validado parcialmente; NetworkPolicy pendiente |
| JWT y comunicación HTTP (20 %) | `accounts/views.py`, `catalog/client.py` | `python scripts/integration_client.py`, `python manage.py test accounts` | Validación parcial; SQLite y HTTP Compose |
| Reintentos y 503 (20 %) | `catalog/client.py`, `request_worker.py` | `evidencias/seguridad/reintentos.txt` | Caída DNS y aplicación pausada validadas; recuperación comprobada |
| Health, métricas y escalado (20 %) | `views.py`, `k8s/03-services.yaml` | `scripts/integration_client.py`, `scripts/scale_test.py` | Escalado 2 a 3 validado con 28 HTTP 200; distribución por pod pendiente |
| Documentación y reflexión (15 %) | `README.md`, `docs/GUIA_CAPTURAS.md` | Revisión documental | Parcial; Kubernetes pendiente |

Las métricas y los límites se almacenan por proceso, no son globales entre workers ni réplicas. Los resultados anteriores no prueban continuidad durante un escalado.
