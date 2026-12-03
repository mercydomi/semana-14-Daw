python -m venv .venv
& .\.venv\Scripts\Activate.ps1
pip install -r auth-service\requirements.txt -r catalog-service\requirements.txt
$env:USE_SQLITE='1'; Push-Location auth-service; python manage.py migrate; Pop-Location; Push-Location catalog-service; python manage.py migrate; python manage.py seed_demo; Pop-Location
