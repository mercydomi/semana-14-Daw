docker compose exec auth-service python manage.py migrate --noinput
docker compose exec catalog-service python manage.py migrate --noinput
