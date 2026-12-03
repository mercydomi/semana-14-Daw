$env:USE_SQLITE='1'; Push-Location auth-service; python manage.py test; Pop-Location; Push-Location catalog-service; python manage.py test; Pop-Location
